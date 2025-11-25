## 项目简介

链上闪电贷三角套利源码，Polygon 和 Arbitrum 两链，集成 Uniswap、Quickswap、Pancakeswap 等 DEX，自动发现套利路径并可调用 Aave V3 闪电贷合约进行套利操作。

## 工作原理

本项目通过连接区块链节点（如 Polygon、Arbitrum），实时获取各 DEX（Uniswap、Quickswap、Pancakeswap）上的交易对价格，自动构建代币兑换路径，计算潜在套利空间。当发现可行套利机会时，脚本会调用已部署的 Aave V3 闪电贷合约，借入资金并在不同 DEX 间进行快速兑换，最终归还贷款并获取利润。所有操作均自动化完成，支持多线程并发处理，提升套利效率。

## 主要功能

- 监控 Polygon 和 Arbitrum 网络上的 DEX 交易对价格，发现潜在套利机会
- 自动构建套利路径，计算收益
- 集成 Aave V3 闪电贷合约，支持单资产闪电贷
- 支持多种 DEX（Uniswap、Quickswap、Pancakeswap）
- 高精度浮点运算，支持多线程并发

## 依赖环境

- Python 3.8+

## 主要文件说明

- `monitor_polygon.py`：Polygon 网络套利监控主程序
- `monitor_arb.py`：Arbitrum 网络套利监控主程序
- `abi.py`：存放各类合约 ABI 及辅助函数
- `aave.sol`：Aave V3 单资产闪电贷合约源码
- `aaveabi.txt`：Aave 闪电贷合约 ABI

## 快速开始

1. 安装 Python 依赖
   ```powershell
   pip install web3
   ```

2. 部署合约
   - `aave.sol` 为 Aave V3 闪电贷合约源码

3. 运行套利监控脚本
   - 将`monitor_*.py`的私钥，RPC节点地址，合约地址替换后
   ```powershell
   python monitor_polygon.py
   # 或
   python monitor_arb.py
   ```

## 备注

- 仅供参考，不会进行维护