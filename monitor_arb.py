from web3 import Web3
from web3.providers import HTTPProvider
import time
from web3.exceptions import ContractLogicError
from eth_abi.abi import decode
import logging
from collections import defaultdict
from abi import QUOTER_V2_ABI_QuickSwap,QUOTER_V2_ABI_Uniswap,POOL_ABI,ERC20_ABI,AAVE_FLASHLOAN_ABI,quick_load_pair_infomation_with_pol,quick_load_pair_infomation,load_pair_arb
from decimal import Decimal, getcontext
import concurrent.futures
import os

sleep_time = 5
# 设置高精度浮点
getcontext().prec = 60
DEBUG_MODE = False

pair_list = [["0x6ba90b4b7e42bebca076c5e532f87064c7b839c6","pancakeswap"],
             ["0x6f38e884725a116c9c7fbf208e79fe8828a2595f","uniswap"],
             ["0x5111b229aeb52022bcabf6f14e33cb274f29d536","pancakeswap"],
             ["0x616a2a065bfe53da48e83e7d709fb428aa3c9f5b","uniswap"],
             ["0x7fcdc35463e3770c2fb992716cd070b63540b947","pancakeswap"],
             ["0x93cce474015007b38da0ecea96671ee4dc3d40ad","pancakeswap"],
             ["0x4bfc22a4da7f31f8a912a79a7e44a822398b4390","pancakeswap"],
             ["0x11d53ec50bc8f54b9357fbfe2a7de034fc00f8b3","pancakeswap"],
             ["0xeaf03f385c642b02b5c563640bba7c4fbf96c27d","pancakeswap"],
             ["0xcda53b1f66614552f834ceef361a8d12a0b8dad8","uniswap"],
             ["0x5a17cbf5f866bde11c28861a2742764fac0eba4b","pancakeswap"],
             ["0xc6962004f452be9203591991d15f6b388e09e8d0","uniswap"],
             ["0xb0f6ca40411360c03d41c5ffc5f179b8403cdcf8","uniswap"],
             ["0x9ffca51d23ac7f7df82da414865ef1055e5afcc3","pancakeswap"],
             ["0xc6f780497a95e246eb9449f5e4770916dcd6396a","uniswap"],
             ["0xd9e2a1a61b6e61b275cec326465d417e52c1b95c","pancakeswap"],
             ["0x0e4831319a50228b9e450861297ab92dee15b44f","uniswap"],
             ["0x5969efdde3cf5c0d9a88ae51e47d721096a97203","uniswap"],
             ["0xbe3ad6a5669dc0b8b12febc03608860c31e2eef6","uniswap"],
             ["0x2f5e87c9312fa29aed5c179e456625d79015299c","uniswap"],
]

w3 = Web3(HTTPProvider("这里写RPC地址"))

pairs_information = []
quoter_contracts = []

def find_profitable_paths(pairs_information, max_depth=4):
    # 构建图结构: token0_fullname -> token1_fullname -> (rate, pair)
    graph = defaultdict(dict)
    tokens = set()

    for pair in pairs_information:
        t0 = pair["token0_fullname"]
        t1 = pair["token1_fullname"]
        rate_forward = Decimal(str(pair["token0->token1"]))
        rate_backward = Decimal(str(pair["token1->token0"]))

        graph[t0][t1] = (rate_forward, pair)
        graph[t1][t0] = (rate_backward, pair)
        tokens.add(t0)
        tokens.add(t1)

    seen_paths = set()
    profitable_paths = []

    def dfs(path, steps, current_token, current_value):
        if len(path) > max_depth:
            return

        for neighbor in graph[current_token]:
            rate, pair = graph[current_token][neighbor]
            new_value = current_value * rate

            if len(path) >= 2 and neighbor == path[0]:
                full_path = path + [neighbor]
                path_key = tuple(full_path)
                if path_key not in seen_paths:
                    seen_paths.add(path_key)

                    final_value = new_value
                    profitable_paths.append({
                        "path": full_path,
                        "final_value": float(final_value),
                        "profit": float(final_value - Decimal('1')),
                        "is_profitable": final_value > Decimal('1.005'),
                        "steps": steps + [{
                            "from": current_token,
                            "to": neighbor,
                            "rate": float(rate),
                            "pair": pair
                        }]
                    })
            elif neighbor not in path:  # 避免路径完全重复
                dfs(
                    path + [neighbor],
                    steps + [{
                        "from": current_token,
                        "to": neighbor,
                        "rate": float(rate),
                        "pair": pair
                    }],
                    neighbor,
                    new_value
                )

    for token in tokens:
        dfs([token], [], token, Decimal('1'))

    return profitable_paths

def safe_call(w3, contract, fn_name, fn_abi_type, args=None):
    """
    尝试使用标准 .call() 方式调用合约函数，
    如果失败则退而用低级 eth_call 并手动解码返回数据。
    
    参数：
    - w3: Web3 实例
    - contract: 已实例化的 contract 对象
    - fn_name: 函数名，如 "token0"
    - fn_abi_type: 返回类型 ABI，如 "address", "uint256"
    - args: 参数列表，若无参数则为 None
    """
    args = args or []
    try:
        return getattr(contract.functions, fn_name)(*args).call()
    except ContractLogicError as e:
        try:
            fn_obj = getattr(contract.functions, fn_name)(*args)
            data = fn_obj.encodeABI()
            call_data = {
                "to": contract.address,
                "data": data
            }
            raw = w3.eth.call(call_data)
            return decode([fn_abi_type], raw)[0]
        except Exception as inner:
            logging.error(f"[safe_call] both call and fallback failed for {fn_name}: {inner}")
            return None


def get_quote(pair_info_index):
    global pairs_information
    """使用 quoteExactInput 获取报价"""
    """传入数据为 pairs_information[xxx] """
    #{'dexname': 'uniswap', 'pool_add': '0x86f1d8390222a3691c28938ec7404a1661e618e0', 'fee': 500, 
    # 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 
    # 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18}

    def get_amount_in(token_name):
        if token_name == "WBTC":
            return 0.01
        elif token_name == "WETH":
            return 0.33
        elif token_name == "WPOL":
            return 4762
        elif token_name == "AAVE":
            return 3.81
        elif token_name == "LINK":
            return 73
        return 1000

    #根据dexname选择quoter_contract对象
    quoter_contract = None
    for i in quoter_contracts:
        if(i[0] == pairs_information[pair_info_index]["dexname"]):
            quoter_contract = i[1]
    if(quoter_contract == None):
        raise ValueError()
    
    #用pair_info_index从pairs_information中获取池子信息
    try:
        #token0->token1 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓
        in_symbol = pairs_information[pair_info_index]["token0_name"]
        amount_in = get_amount_in(in_symbol)  # 获取初始投入金额
        token_in = Web3.to_checksum_address(pairs_information[pair_info_index]["token0_addr"])
        token_out = Web3.to_checksum_address(pairs_information[pair_info_index]["token1_addr"])
        amount_in_wei = int(amount_in * 10**pairs_information[pair_info_index]["token0_decimals"])
        out_decimals = pairs_information[pair_info_index]["token1_decimals"]
        
        if(pairs_information[pair_info_index]["dexname"] == "camelot"):
            result = quoter_contract.functions.quoteExactInputSingle(token_in, token_out, amount_in_wei, 0).call()
            amount_out = result[0]
            amount_out_formatted = amount_out / 10**out_decimals

        elif((pairs_information[pair_info_index]["dexname"] == "uniswap") or (pairs_information[pair_info_index]["dexname"] == "pancakeswap")):
            # 构造 path: tokenIn + fee + tokenOut
            path = (
                bytes.fromhex(token_in[2:])
                + pairs_information[pair_info_index]["fee"].to_bytes(3, "big")
                + bytes.fromhex(token_out[2:])
            )

            result = quoter_contract.functions.quoteExactInput(
                path, amount_in_wei
            ).call()

            amount_out = result[0]
            amount_out_formatted = amount_out / 10**out_decimals
        

        pairs_information[pair_info_index]["token0->token1"] = amount_out_formatted / amount_in

        #token1->token0 ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓
        in_symbol = pairs_information[pair_info_index]["token0_name"]
        amount_in = get_amount_in(in_symbol)  # 获取初始投入金额
        token_in = Web3.to_checksum_address(pairs_information[pair_info_index]["token1_addr"])
        token_out = Web3.to_checksum_address(pairs_information[pair_info_index]["token0_addr"])
        amount_in_wei = int(amount_in * 10**pairs_information[pair_info_index]["token1_decimals"])
        out_decimals = pairs_information[pair_info_index]["token0_decimals"]

        if(pairs_information[pair_info_index]["dexname"] == "camelot"):
            result = quoter_contract.functions.quoteExactInputSingle(token_in, token_out, amount_in_wei, 0).call()
            amount_out = result[0]
            amount_out_formatted = amount_out / 10**out_decimals

        elif((pairs_information[pair_info_index]["dexname"] == "uniswap") or (pairs_information[pair_info_index]["dexname"] == "pancakeswap")):
            # 构造 path: tokenIn + fee + tokenOut
            path = (
                bytes.fromhex(token_in[2:])
                + pairs_information[pair_info_index]["fee"].to_bytes(3, "big")
                + bytes.fromhex(token_out[2:])
            )

            result = quoter_contract.functions.quoteExactInput(
                path, amount_in_wei
            ).call()

            amount_out = result[0]
            amount_out_formatted = amount_out / 10**out_decimals
        
        pairs_information[pair_info_index]["token1->token0"] = amount_out_formatted / amount_in


    except Exception as e:
        print(f"❌ 获取报价失败: {str(e)}")
    
def load_pair_infomation():
    global pairs_information
    #先加载池子中的币种精度名字信息
    for pair in pair_list:
        pool_addr = pair[0]
        dex_name = pair[1]

        pool_contract = w3.eth.contract(
            address=Web3.to_checksum_address(pool_addr),
            abi=POOL_ABI
        )

        try:
            token0_address = pool_contract.functions.token0().call()
            token1_address = pool_contract.functions.token1().call()
            fee = pool_contract.functions.fee().call()  
            
        except:
            token0_address = safe_call(w3, pool_contract, "token0", "address")
            token1_address = safe_call(w3, pool_contract, "token1", "address")
            fee = -1

            #print(token0_address,token1_address,fee)

        # 获取代币信息 
        token0_contract = w3.eth.contract(address=token0_address, abi=ERC20_ABI)
        token1_contract = w3.eth.contract(address=token1_address, abi=ERC20_ABI)
        token0_symbol = token0_contract.functions.symbol().call()
        token0_decimals = token0_contract.functions.decimals().call()
        token0_fullname = token0_contract.functions.name().call()
                    
        token1_symbol = token1_contract.functions.symbol().call()
        token1_decimals = token1_contract.functions.decimals().call()
        token1_fullname = token1_contract.functions.name().call()

        pair_info = {
            "dexname" : dex_name,
            "pool_add" : pool_addr,
            "fee" : fee,

            "token0_name" : token0_symbol,
            "token0_addr" : token0_address,
            "token0_decimals" : token0_decimals,
            "token0_fullname" : token0_fullname,

            "token1_name" : token1_symbol,
            "token1_addr" : token1_address,
            "token1_decimals" : token1_decimals,
            "token1_fullname" : token1_fullname,

            "token0->token1" : 0,
            "token1->token0" : 0,
        }

        pairs_information.append(pair_info)
        print(pair_info)

    print("池子信息加载完成")
    print(pairs_information)

def minitor_thread():
    #加载套利合约abi
    aave_contract_flashloan = w3.eth.contract(address=Web3.to_checksum_address("这里写你部署的合约地址"), abi=AAVE_FLASHLOAN_ABI)
    # 钱包设置
    private_key = "这里写你的钱包私钥" 
    account = w3.eth.account.from_key(private_key)
    wallet_address = account.address
    gas_price = w3.eth.gas_price

    def call_get_quote(index):
        info = pairs_information[index]
        return get_quote(index)
    
    while True:
        # 多线程执行
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            results = list(executor.map(call_get_quote, range(len(pairs_information))))

        #清屏
        if(DEBUG_MODE == False):
            if os.name == 'posix':
                os.system('clear')
            else:
                os.system('cls')

        for i in pairs_information:
            print(i["token0_fullname"],"->",i["token1_fullname"],":",i["token0->token1"]," dexname:", i["dexname"])
            print(i["token1_fullname"],"->",i["token0_fullname"],":",i["token1->token0"]," dexname:", i["dexname"])
            if(DEBUG_MODE == True):
                print("pool_add:",i["pool_add"])
                print("反向价格差与1/正向价格相差:",(((1/i["token0->token1"] )/i["token1->token0"])-1)*100,"%")

        print("上次更新时间",time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))
        jb = find_profitable_paths(pairs_information, 3)
        for r in jb:
            if(r["is_profitable"] == True):
                print(r)

                token0 = ""
                token1 = ""
                token2 = ""
                dex0 = ""
                dex1 = ""
                dex2 = ""
                jieru_amount = 1000 * 10 ** 6

                print("执行路径",r["path"]," 最后理想收益",r["profit"]*100,"%")
                print("第一步")
                print(r["steps"][0]["from"],"->",r["steps"][0]["to"]," pair:",r["steps"][0]["pair"]["pool_add"])
                #获取初始token address
                if(r["steps"][0]["from"] == r["steps"][0]["pair"]["token0_fullname"]):
                    token_in = r["steps"][0]["pair"]["token0_addr"]
                    token_out = r["steps"][0]["pair"]["token1_addr"]
                else:
                    token_in = r["steps"][0]["pair"]["token1_addr"]
                    token_out = r["steps"][0]["pair"]["token0_addr"]

                dex0 = Web3.to_checksum_address(r["steps"][0]["pair"]["pool_add"])
                token0 = Web3.to_checksum_address(token_in)
                token1 = Web3.to_checksum_address(token_out)

                #判断借入数量
                if(token0 == "0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6"): # WBTC
                    jieru_amount = 0.01 * 10 ** 8
                elif(token0 == "0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619"): # WETH
                    jieru_amount = 0.33 * 10 ** 18
                elif(token0 == "0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270"): # WPOL
                    jieru_amount = 4762 * 10 ** 18
                elif(token0 == "0xD6DF932A45C0f255f85145f286eA0b292B21C90B"): # AAVE
                    jieru_amount = 3.81 * 10 ** 18 
                elif(token0 == "0x53E0bca35eC356BD5ddDFebbD1Fc0fD03FaBad39"): #LINK
                    jieru_amount = 73 * 10 ** 18

                jieru_amount = int(jieru_amount)
                print("借入数量:",jieru_amount)
                print("token_in:",token_in)
                print("token_out",token_out)

                print("第二步")
                print(r["steps"][1]["from"],"->",r["steps"][1]["to"]," pair:",r["steps"][1]["pair"]["pool_add"])
                #获取初始token address
                if(r["steps"][1]["from"] == r["steps"][1]["pair"]["token0_fullname"]):
                    token_in = r["steps"][1]["pair"]["token0_addr"]
                    token_out = r["steps"][1]["pair"]["token1_addr"]
                else:
                    token_in = r["steps"][1]["pair"]["token1_addr"]
                    token_out = r["steps"][1]["pair"]["token0_addr"]

                dex1 = Web3.to_checksum_address(r["steps"][1]["pair"]["pool_add"])
                token2 = Web3.to_checksum_address(token_out)

                print("token_in:",token_in)
                print("token_out",token_out)
                
                print("第三步")  
                print(r["steps"][2]["from"],"->",r["steps"][2]["to"]," pair:",r["steps"][2]["pair"]["pool_add"])
                #获取初始token address
                if(r["steps"][2]["from"] == r["steps"][2]["pair"]["token0_fullname"]):
                    token_in = r["steps"][2]["pair"]["token0_addr"]
                    token_out = r["steps"][2]["pair"]["token1_addr"]
                else:
                    token_in = r["steps"][2]["pair"]["token1_addr"]
                    token_out = r["steps"][2]["pair"]["token0_addr"]

                dex2 = Web3.to_checksum_address(r["steps"][2]["pair"]["pool_add"])

                print("token_in:",token_in)
                print("token_out",token_out)

                huadian = 200
                print("使用滑点",huadian)

                tx = aave_contract_flashloan.functions.flashLoan(token0,jieru_amount,token0,token1,token2,dex0,dex1,dex2,huadian).build_transaction({
                        'from': wallet_address,
                        'gas': 3000000,
                        'gasPrice': int(gas_price * 1.5),  # 使用自动获取的 gasPrice
                        'nonce': w3.eth.get_transaction_count(wallet_address),
                    })
                
                if(DEBUG_MODE == True):
                    # 获取 revert 原因
                    try:
                        # 模拟交易以捕获 revert 信息
                        w3.eth.call(
                            {
                                'from': wallet_address,
                                'to': Web3.to_checksum_address("这里写你部署的合约地址"),
                                'data': tx['data'],
                                'gas': tx['gas'],
                            },
                            block_identifier=w3.eth.block_number
                        )
                        print("[✅] Transaction is valid, no revert detected.")
                        time.sleep(5)
                    except Exception as e:
                        # 打印更清晰的报错信息
                        try:
                            revert_reason = e.args[0]['message'] if isinstance(e.args[0], dict) else str(e)
                        except:
                            revert_reason = str(e)
                        print(f"[❌] Transaction will revert. Reason: {revert_reason}")
                    #exit(0)
                else:
                    # 签名交易
                    signed_tx = w3.eth.account.sign_transaction(tx, private_key)

                    # 发送交易
                    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
                    print(f"交易已发送，交易哈希: {w3.to_hex(tx_hash)}")

                    # 等待交易确认
                    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

                    # 检查交易状态
                    if tx_receipt.status == 1:
                        print(f"Transaction successful: {w3.to_hex(tx_hash)}")
                    else:
                        print(f"Transaction failed: {w3.to_hex(tx_hash)}")
                        # 获取 revert 原因
                        try:
                            # 模拟交易以捕获 revert 信息
                            w3.eth.call(
                                {
                                    'from': wallet_address,
                                    'to': Web3.to_checksum_address("这里写你部署的合约地址"),
                                    'data': tx['data'],
                                    'gas': tx['gas'],
                                },
                                block_identifier=tx_receipt.blockNumber
                            )
                        except Exception as e:
                            print(f"Revert reason: {str(e)}")
                        exit(0)
    
        time.sleep(sleep_time)

def main():
    global sleep_time,pairs_information,quoter_contracts,DEBUG_MODE
    sleep_time = int(input("请输入轮询间隔时间(秒): "))
    DEBUG_MODE = input("是否开启DEBUG模式? (y/n): ").strip().lower() == 'y'

    #准备好quoter合约对象
    quoter_contracts.append(["uniswap",w3.eth.contract(address=Web3.to_checksum_address("0x61fFE014bA17989E743c5F6cB21bF9697530B21e"),abi=QUOTER_V2_ABI_Uniswap)])
    quoter_contracts.append(["pancakeswap",w3.eth.contract(address=Web3.to_checksum_address("0xB048Bbc1Ee6b733FFfCFb9e9CeF7375518e25997"),abi=QUOTER_V2_ABI_Uniswap)])
    quoter_contracts.append(["camelot",w3.eth.contract(address=Web3.to_checksum_address("0x9b7A7c93Db745D5f6c679eeDa7Dd15CCd638C063"),abi=QUOTER_V2_ABI_QuickSwap)])

    #load_pair_infomation() #用下面这个光速加载
    pairs_information = load_pair_arb()

    minitor_thread()
    

if __name__ in "__main__":
    main()