// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

// 导入Aave V3的核心接口
import {IPool} from "@aave/core-v3/contracts/interfaces/IPool.sol";
import {IPoolAddressesProvider} from "@aave/core-v3/contracts/interfaces/IPoolAddressesProvider.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import "@uniswap/v3-core/contracts/interfaces/IUniswapV3Pool.sol";
import "@uniswap/v3-core/contracts/interfaces/callback/IUniswapV3SwapCallback.sol";


// 单资产闪电贷合约
contract SingleAssetFlashLoan {
    // 声明事件
    event SwapBalanceLog(string step, address token0, uint256 balance0 , address token1, uint256 balance1);
    // Aave V3的地址提供者，不可更改
    IPoolAddressesProvider public immutable ADDRESSES_PROVIDER;
    // Aave V3的池合约实例，不可更改
    IPool public immutable POOL;
    // 合约创建者
    address public immutable CREATOR;

    // 构造函数，初始化Aave V3的地址提供者和池
    constructor(IPoolAddressesProvider provider) {
        ADDRESSES_PROVIDER = provider;
        POOL = IPool(provider.getPool());
        CREATOR = msg.sender;
    }

    // 结构体定义，减少栈槽位
    struct FlashLoanParams {
        address token0;
        address token1;
        address token2;
        address dex0;
        address dex1;
        address dex2;
        uint160 huadian;
    }

    // 发起单资产闪电贷的外部函数
    // asset: 需要借贷的资产地址
    // amount: 借贷的数量
    // params: 传递给回调函数的额外参数
    function flashLoan(
        address asset,
        uint256 amount,
        address token0,
        address token1,
        address token2,
        address dex0,
        address dex1,
        address dex2,
        uint160 huadian
    ) external {
        require(msg.sender == CREATOR, "Only creator can call");

        // 直接调用Aave V3池的闪电贷函数，不使用数组
        address[] memory assets = new address[](1);
        assets[0] = asset;
        uint256[] memory amounts = new uint256[](1);
        amounts[0] = amount;

        bytes memory params = abi.encode(FlashLoanParams(token0, token1, token2, dex0, dex1, dex2, huadian));

        POOL.flashLoan(
            address(this), // 接收者是本合约
            assets,        // 借贷的资产（仅一种）
            amounts,       // 借贷的数量（仅一种）
            new uint256[](1), // 模式，通常为0
            msg.sender,    // 发起者
            params,        // 自定义参数
            0              // 推荐人代码
        );
    }

    // 闪电贷回调函数，由Aave V3池调用
    function executeOperation(
        address[] calldata assets,
        uint256[] calldata amounts,
        uint256[] calldata premiums,
        address initiator,
        bytes calldata params
    ) external returns (bool) {
        // 安全性检查：确保调用者是Aave V3池
        require(msg.sender == address(POOL), unicode"must aave pool");
        // 确保只借了一种资产
        require(assets.length == 1, unicode"Only one token flash loan");

        // 在此处添加你的业务逻辑
        FlashLoanParams memory decoded = abi.decode(params, (FlashLoanParams));
        swap(decoded.dex0 ,decoded.token0, decoded.token1 , decoded.huadian);
        emit SwapBalanceLog("after swap 1", decoded.token0, IERC20(decoded.token0).balanceOf(address(this)), decoded.token1, IERC20(decoded.token1).balanceOf(address(this)));
        swap(decoded.dex1 ,decoded.token1, decoded.token2 , decoded.huadian);
        emit SwapBalanceLog("after swap 2", decoded.token1, IERC20(decoded.token1).balanceOf(address(this)), decoded.token2, IERC20(decoded.token2).balanceOf(address(this)));
        swap(decoded.dex2 ,decoded.token2, decoded.token0 , decoded.huadian);
        emit SwapBalanceLog("after swap 3", decoded.token2, IERC20(decoded.token2).balanceOf(address(this)), decoded.token0, IERC20(decoded.token0).balanceOf(address(this)));

        // 归还贷款（本金 + 费用）
        uint256 totalDebt = amounts[0] + premiums[0];
        // 确保合约有足够的资产来偿还贷款 <- 先检查再还钱！！！！！！！！
        require(IERC20(assets[0]).balanceOf(address(this)) >= totalDebt, "Insufficient balance to repay");
        IERC20(assets[0]).approve(address(POOL), totalDebt);

        uint256 currentBalance = IERC20(assets[0]).balanceOf(address(this));
        // 将剩余的token0转给合约创建者 ----> AAVE会在执行完回调函数再扣款
        uint256 remainingBalance = currentBalance > totalDebt ? currentBalance - totalDebt : 0;
        if (remainingBalance > 0) {
            IERC20(decoded.token0).transfer(CREATOR, remainingBalance);
        }

        return true;
    }

    // 交换函数：使用合约所有输入代币余额，输出到合约自身
    function swap(
        address pool, // Algebra 池地址
        address tokenIn, // 输入代币地址
        address tokenOut, // 输出代币地址
        uint160 huadian // 价格滑点百分比
    ) internal {
        // 获取合约的输入代币余额
        uint256 amountIn = IERC20(tokenIn).balanceOf(address(this));
        // 确保输入数量大于 0
        require(amountIn > 0, "No input tokens");

        // 批准池合约使用输入代币
        IERC20(tokenIn).approve(pool, amountIn);

        // 判断代币顺序，确定 zeroForOne
        bool zeroForOne = tokenIn == IUniswapV3Pool(pool).token0();

        // 获取当前价格和滑点限制 
        (uint160 sqrtPriceX96,,,,,,) = IUniswapV3Pool(pool).slot0();
        uint160 sqrtPriceLimitX96 = zeroForOne
            ? sqrtPriceX96 - (sqrtPriceX96 / huadian) // 如果传入10，10% 滑点
            : sqrtPriceX96 + (sqrtPriceX96 / huadian); 
        // 调用 Algebra / Uniswap 池的 swap 函数
        IUniswapV3Pool(pool).swap(
            address(this), // 输出代币接收到本合约
            zeroForOne, // 交易方向
            int256(amountIn), // 使用全部输入代币余额
            sqrtPriceLimitX96, // 设置价格限制 不限制会execution reverted: SPL
            "" // 回调数据
        );
    }

    // Algebra / Uniswap 回调函数：支付输入代币
    function uniswapV3SwapCallback(
        int256 amount0Delta,
        int256 amount1Delta,
        bytes calldata data
    ) external {
        // 验证调用者是 Algebra 池
        require(IUniswapV3Pool(msg.sender).token0() != address(0), "Invalid pool");

        // 支付 token0
        if (amount0Delta > 0) {
            IERC20(IUniswapV3Pool(msg.sender).token0()).transfer(msg.sender, uint256(amount0Delta));
        }
        // 支付 token1
        else if (amount1Delta > 0) {
            IERC20(IUniswapV3Pool(msg.sender).token1()).transfer(msg.sender, uint256(amount1Delta));
        }
    }
}