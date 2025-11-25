from collections import defaultdict
QUOTER_V2_ABI_Uniswap = [
    {
        "inputs": [
            {"internalType": "bytes", "name": "path", "type": "bytes"},
            {"internalType": "uint256", "name": "amountIn", "type": "uint256"}
        ],
        "name": "quoteExactInput",
        "outputs": [
            {"internalType": "uint256", "name": "amountOut", "type": "uint256"},
            {"internalType": "uint160[]", "name": "sqrtPriceX96AfterList", "type": "uint160[]"},
            {"internalType": "uint32[]", "name": "initializedTicksCrossedList", "type": "uint32[]"},
            {"internalType": "uint256", "name": "gasEstimate", "type": "uint256"}
        ],
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "inputs": [
            {"internalType": "address", "name": "tokenIn", "type": "address"},
            {"internalType": "address", "name": "tokenOut", "type": "address"},
            {"internalType": "uint256", "name": "amountIn", "type": "uint256"},
            {"internalType": "uint24", "name": "fee", "type": "uint24"},
            {"internalType": "uint160", "name": "sqrtPriceLimitX96", "type": "uint160"}
        ],
        "name": "quoteExactInputSingle",
        "outputs": [
            {"internalType": "uint256", "name": "amountOut", "type": "uint256"},
            {"internalType": "uint160", "name": "sqrtPriceX96After", "type": "uint160"},
            {"internalType": "uint32", "name": "initializedTicksCrossed", "type": "uint32"},
            {"internalType": "uint256", "name": "gasEstimate", "type": "uint256"}
        ],
        "stateMutability": "nonpayable",
        "type": "function"
    }
]

#Quickswap的quoter里的quoteExactInputSingle不用传fee
QUOTER_V2_ABI_QuickSwap = [
    {
        "inputs": [
            {"internalType": "address", "name": "tokenIn", "type": "address"},
            {"internalType": "address", "name": "tokenOut", "type": "address"},
            {"internalType": "uint256", "name": "amountIn", "type": "uint256"},
            {"internalType": "uint160", "name": "limitSqrtPrice", "type": "uint160"}
        ],
        "name": "quoteExactInputSingle",
        "outputs": [
            {"internalType": "uint256", "name": "amountOut", "type": "uint256"},
            {"internalType": "uint16", "name": "fee", "type": "uint16"}
        ],
        "stateMutability": "nonpayable",
        "type": "function"
    }
]


# Uniswap V3 Pool ABI (获取池子信息)
POOL_ABI = [
    {
        "inputs": [],
        "name": "token0",
        "outputs": [{"internalType": "address", "name": "", "type": "address"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "token1", 
        "outputs": [{"internalType": "address", "name": "", "type": "address"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "fee",
        "outputs": [{"internalType": "uint24", "name": "", "type": "uint24"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "slot0",
        "outputs": [
            {"internalType": "uint160", "name": "sqrtPriceX96", "type": "uint160"},
            {"internalType": "int24", "name": "tick", "type": "int24"},
            {"internalType": "uint16", "name": "observationIndex", "type": "uint16"},
            {"internalType": "uint16", "name": "observationCardinality", "type": "uint16"},
            {"internalType": "uint16", "name": "observationCardinalityNext", "type": "uint16"},
            {"internalType": "uint8", "name": "feeProtocol", "type": "uint8"},
            {"internalType": "bool", "name": "unlocked", "type": "bool"}
        ],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "liquidity",
        "outputs": [{"internalType": "uint128", "name": "", "type": "uint128"}],
        "stateMutability": "view",
        "type": "function"
    }
]

# ERC20 ABI (获取代币信息)
ERC20_ABI = [
    {
        "inputs": [],
        "name": "name",
        "outputs": [{"internalType": "string", "name": "", "type": "string"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "symbol",
        "outputs": [{"internalType": "string", "name": "", "type": "string"}],
        "stateMutability": "view",
        "type": "function"
    },
    {
        "inputs": [],
        "name": "decimals",
        "outputs": [{"internalType": "uint8", "name": "", "type": "uint8"}],
        "stateMutability": "view",
        "type": "function"
    }
]

AAVE_FLASHLOAN_ABI = [
	{
		"inputs": [
			{
				"internalType": "address",
				"name": "asset",
				"type": "address"
			},
			{
				"internalType": "uint256",
				"name": "amount",
				"type": "uint256"
			},
			{
				"internalType": "address",
				"name": "token0",
				"type": "address"
			},
			{
				"internalType": "address",
				"name": "token1",
				"type": "address"
			},
			{
				"internalType": "address",
				"name": "token2",
				"type": "address"
			},
			{
				"internalType": "address",
				"name": "dex0",
				"type": "address"
			},
			{
				"internalType": "address",
				"name": "dex1",
				"type": "address"
			},
			{
				"internalType": "address",
				"name": "dex2",
				"type": "address"
			},
			{
				"internalType": "uint160",
				"name": "huadian",
				"type": "uint160"
			}
		],
		"name": "flashLoan",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	}
]

def load_pair_arb():
    return [{'dexname': 'pancakeswap', 'pool_add': '0x6ba90b4b7e42bebca076c5e532f87064c7b839c6', 'fee': 500, 'token0_name': 'ANIME', 'token0_addr': '0x37a645648dF29205C6261289983FB04ECD70b4B3', 'token0_decimals': 18, 'token0_fullname': 'Animecoin', 'token1_name': 'WETH', 'token1_addr': '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0x6f38e884725a116c9c7fbf208e79fe8828a2595f', 'fee': 100, 'token0_name': 'WETH', 'token0_addr': '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Ether', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'pancakeswap', 'pool_add': '0x5111b229aeb52022bcabf6f14e33cb274f29d536', 'fee': 500, 'token0_name': 'ANIME', 'token0_addr': '0x37a645648dF29205C6261289983FB04ECD70b4B3', 'token0_decimals': 18, 'token0_fullname': 'Animecoin', 'token1_name': 'USD₮0', 'token1_addr': '0xFd086bC7CD5C481DCC9C85ebE478A1C0b69FCbb9', 'token1_decimals': 6, 'token1_fullname': 'USD₮0', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0x616a2a065bfe53da48e83e7d709fb428aa3c9f5b', 'fee': 100, 'token0_name': 'ARB', 'token0_addr': '0x912CE59144191C1204E64559FE8253a0e49E6548', 'token0_decimals': 18, 'token0_fullname': 'Arbitrum', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'pancakeswap', 'pool_add': '0x7fcdc35463e3770c2fb992716cd070b63540b947', 'fee': 100, 'token0_name': 'WETH', 'token0_addr': '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Ether', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'pancakeswap', 'pool_add': '0x93cce474015007b38da0ecea96671ee4dc3d40ad', 'fee': 100, 'token0_name': 'ARB', 'token0_addr': '0x912CE59144191C1204E64559FE8253a0e49E6548', 'token0_decimals': 18, 'token0_fullname': 'Arbitrum', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'pancakeswap', 'pool_add': '0x4bfc22a4da7f31f8a912a79a7e44a822398b4390', 'fee': 100, 'token0_name': 'WBTC', 'token0_addr': '0x2f2a2543B76A4166549F7aaB2e75Bef0aefC5B0f', 'token0_decimals': 8, 'token0_fullname': 'Wrapped BTC', 'token1_name': 'WETH', 'token1_addr': '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'pancakeswap', 'pool_add': '0x11d53ec50bc8f54b9357fbfe2a7de034fc00f8b3', 'fee': 100, 'token0_name': 'WETH', 'token0_addr': '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Ether', 'token1_name': 'ARB', 'token1_addr': '0x912CE59144191C1204E64559FE8253a0e49E6548', 'token1_decimals': 18, 'token1_fullname': 'Arbitrum', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'pancakeswap', 'pool_add': '0xeaf03f385c642b02b5c563640bba7c4fbf96c27d', 'fee': 100, 'token0_name': 'WBTC', 'token0_addr': '0x2f2a2543B76A4166549F7aaB2e75Bef0aefC5B0f', 'token0_decimals': 8, 'token0_fullname': 'Wrapped BTC', 'token1_name': 'USD₮0', 'token1_addr': '0xFd086bC7CD5C481DCC9C85ebE478A1C0b69FCbb9', 'token1_decimals': 6, 'token1_fullname': 'USD₮0', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0xcda53b1f66614552f834ceef361a8d12a0b8dad8', 'fee': 500, 'token0_name': 'ARB', 'token0_addr': '0x912CE59144191C1204E64559FE8253a0e49E6548', 'token0_decimals': 18, 'token0_fullname': 'Arbitrum', 'token1_name': 'USDC', 'token1_addr': '0xFF970A61A04b1cA14834A43f5dE4533eBDDB5CC8', 'token1_decimals': 6, 'token1_fullname': 'USD Coin (Arb1)', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'pancakeswap', 'pool_add': '0x5a17cbf5f866bde11c28861a2742764fac0eba4b', 'fee': 100, 'token0_name': 'WBTC', 'token0_addr': '0x2f2a2543B76A4166549F7aaB2e75Bef0aefC5B0f', 'token0_decimals': 8, 'token0_fullname': 'Wrapped BTC', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0xc6962004f452be9203591991d15f6b388e09e8d0', 'fee': 500, 'token0_name': 'WETH', 'token0_addr': '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Ether', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0xb0f6ca40411360c03d41c5ffc5f179b8403cdcf8', 'fee': 500, 'token0_name': 'ARB', 'token0_addr': '0x912CE59144191C1204E64559FE8253a0e49E6548', 'token0_decimals': 18, 'token0_fullname': 'Arbitrum', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'pancakeswap', 'pool_add': '0x9ffca51d23ac7f7df82da414865ef1055e5afcc3', 'fee': 500, 'token0_name': 'ARB', 'token0_addr': '0x912CE59144191C1204E64559FE8253a0e49E6548', 'token0_decimals': 18, 'token0_fullname': 'Arbitrum', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0xc6f780497a95e246eb9449f5e4770916dcd6396a', 'fee': 500, 'token0_name': 'WETH', 'token0_addr': '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Ether', 'token1_name': 'ARB', 'token1_addr': '0x912CE59144191C1204E64559FE8253a0e49E6548', 'token1_decimals': 18, 'token1_fullname': 'Arbitrum', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'pancakeswap', 'pool_add': '0xd9e2a1a61b6e61b275cec326465d417e52c1b95c', 'fee': 500, 'token0_name': 'WETH', 'token0_addr': '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Ether', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0x0e4831319a50228b9e450861297ab92dee15b44f', 'fee': 500, 'token0_name': 'WBTC', 'token0_addr': '0x2f2a2543B76A4166549F7aaB2e75Bef0aefC5B0f', 'token0_decimals': 8, 'token0_fullname': 'Wrapped BTC', 'token1_name': 'USDC', 'token1_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0x5969efdde3cf5c0d9a88ae51e47d721096a97203', 'fee': 500, 'token0_name': 'WBTC', 'token0_addr': '0x2f2a2543B76A4166549F7aaB2e75Bef0aefC5B0f', 'token0_decimals': 8, 'token0_fullname': 'Wrapped BTC', 'token1_name': 'USD₮0', 'token1_addr': '0xFd086bC7CD5C481DCC9C85ebE478A1C0b69FCbb9', 'token1_decimals': 6, 'token1_fullname': 'USD₮0', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0xbe3ad6a5669dc0b8b12febc03608860c31e2eef6', 'fee': 100, 'token0_name': 'USDC', 'token0_addr': '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'USD₮0', 'token1_addr': '0xFd086bC7CD5C481DCC9C85ebE478A1C0b69FCbb9', 'token1_decimals': 6, 'token1_fullname': 'USD₮0', 'token0->token1': 0, 'token1->token0': 0}, {'dexname': 'uniswap', 'pool_add': '0x2f5e87c9312fa29aed5c179e456625d79015299c', 'fee': 500, 'token0_name': 'WBTC', 'token0_addr': '0x2f2a2543B76A4166549F7aaB2e75Bef0aefC5B0f', 'token0_decimals': 8, 'token0_fullname': 'Wrapped BTC', 'token1_name': 'WETH', 'token1_addr': '0x82aF49447D8a07e3bd95BD0d56f35241523fBab1', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0, 'token1->token0': 0}]

def quick_load_pair_infomation():
    return [{'dexname': 'uniswap', 'pool_add': '0xd36ec33c8bed5a9f7b6630855f1533455b98a418', 'fee': 100, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDC', 'token1_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0xeef1a9507b3d505f0062f2be9453981255b503c8', 'fee': 500, 'token0_name': 'WBTC', 'token0_addr': '0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6', 'token0_decimals': 8, 'token0_fullname': '(PoS) Wrapped BTC', 'token1_name': 'USDC', 'token1_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token1_decimals': 6, 'token1_fullname': 'USD Coin (PoS)', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x50eaedb835021e4a108b7290636d62e9765cc6d7', 'fee': 500, 'token0_name': 'WBTC', 'token0_addr': '0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6', 'token0_decimals': 8, 'token0_fullname': '(PoS) Wrapped BTC', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0xdac8a8e6dbf8c690ec6815e0ff03491b2770255d', 'fee': 100, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xac4494e30a85369e332bdb5230d6d694d4259dbc', 'fee': -1, 'token0_name': 'WBTC', 'token0_addr': '0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6', 'token0_decimals': 8, 'token0_fullname': '(PoS) Wrapped BTC', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x0e3eb2c75bd7dd0e12249d96b1321d9570764d77', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0xa4d8c89f0c20efbe54cba9e7e7a7e509056228d9', 'fee': 500, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xa6aedf7c4ed6e821e67a6bfd56fd1702ad9a9719', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x7b925e617aefd7fb3a93abe3a701135d7a1ba710', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xe7e0eb9f6bcccfe847fdf62a3628319a092f11a2', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'DAI', 'token1_addr': '0x8f3Cf7ad23Cd3CaDbD9735AFf958023239c6A063', 'token1_decimals': 18, 'token1_fullname': '(PoS) Dai Stablecoin', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xeffa9e5e63ba18160ee26bda56b42f3368719615', 'fee': -1, 'token0_name': 'DAI', 'token0_addr': '0x8f3Cf7ad23Cd3CaDbD9735AFf958023239c6A063', 'token0_decimals': 18, 'token0_fullname': '(PoS) Dai Stablecoin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x254aa3a898071d6a2da0db11da73b02b4646078f', 'fee': 100, 'token0_name': 'DAI', 'token0_addr': '0x8f3Cf7ad23Cd3CaDbD9735AFf958023239c6A063', 'token0_decimals': 18, 'token0_fullname': '(PoS) Dai Stablecoin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x7b925e617aefd7fb3a93abe3a701135d7a1ba710', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xeecb5db986c20a8c88d8332e7e252a9671565751', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDC', 'token1_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x31083a78e11b18e450fd139f9abea98cd53181b7', 'fee': 100, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x0e3eb2c75bd7dd0e12249d96b1321d9570764d77', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xbc8f3da0bd42e1f2509cd8671ce7c7e5f7fd39c8', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'DAI', 'token1_addr': '0x8f3Cf7ad23Cd3CaDbD9735AFf958023239c6A063', 'token1_decimals': 18, 'token1_fullname': '(PoS) Dai Stablecoin', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xe43ab6540c0929ef29d216a34ab1f0eacc5c3825', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x32fae204835e08b9374493d6b4628fd1f87dd045', 'fee': 500, 'token0_name': 'WBTC', 'token0_addr': '0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6', 'token0_decimals': 8, 'token0_fullname': '(PoS) Wrapped BTC', 'token1_name': 'USDC', 'token1_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0}]

def quick_load_pair_infomation_with_pol():
    return [{'dexname': 'uniswap', 'pool_add': '0xd36ec33c8bed5a9f7b6630855f1533455b98a418', 'fee': 100, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDC', 'token1_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0xeef1a9507b3d505f0062f2be9453981255b503c8', 'fee': 500, 'token0_name': 'WBTC', 'token0_addr': '0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6', 'token0_decimals': 8, 'token0_fullname': '(PoS) Wrapped BTC', 'token1_name': 'USDC', 'token1_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token1_decimals': 6, 'token1_fullname': 'USD Coin (PoS)', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x50eaedb835021e4a108b7290636d62e9765cc6d7', 'fee': 500, 'token0_name': 'WBTC', 'token0_addr': '0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6', 'token0_decimals': 8, 'token0_fullname': '(PoS) Wrapped BTC', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0xdac8a8e6dbf8c690ec6815e0ff03491b2770255d', 'fee': 100, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xac4494e30a85369e332bdb5230d6d694d4259dbc', 'fee': -1, 'token0_name': 'WBTC', 'token0_addr': '0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6', 'token0_decimals': 8, 'token0_fullname': '(PoS) Wrapped BTC', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x0e3eb2c75bd7dd0e12249d96b1321d9570764d77', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0xa4d8c89f0c20efbe54cba9e7e7a7e509056228d9', 'fee': 500, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xa6aedf7c4ed6e821e67a6bfd56fd1702ad9a9719', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x7b925e617aefd7fb3a93abe3a701135d7a1ba710', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xe7e0eb9f6bcccfe847fdf62a3628319a092f11a2', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'DAI', 'token1_addr': '0x8f3Cf7ad23Cd3CaDbD9735AFf958023239c6A063', 'token1_decimals': 18, 'token1_fullname': '(PoS) Dai Stablecoin', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xeffa9e5e63ba18160ee26bda56b42f3368719615', 'fee': -1, 'token0_name': 'DAI', 'token0_addr': '0x8f3Cf7ad23Cd3CaDbD9735AFf958023239c6A063', 'token0_decimals': 18, 'token0_fullname': '(PoS) Dai Stablecoin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x254aa3a898071d6a2da0db11da73b02b4646078f', 'fee': 100, 'token0_name': 'DAI', 'token0_addr': '0x8f3Cf7ad23Cd3CaDbD9735AFf958023239c6A063', 'token0_decimals': 18, 'token0_fullname': '(PoS) Dai Stablecoin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x7b925e617aefd7fb3a93abe3a701135d7a1ba710', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xeecb5db986c20a8c88d8332e7e252a9671565751', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token0_decimals': 6, 'token0_fullname': 'USD Coin (PoS)', 'token1_name': 'USDC', 'token1_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x31083a78e11b18e450fd139f9abea98cd53181b7', 'fee': 100, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x0e3eb2c75bd7dd0e12249d96b1321d9570764d77', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xbc8f3da0bd42e1f2509cd8671ce7c7e5f7fd39c8', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'DAI', 'token1_addr': '0x8f3Cf7ad23Cd3CaDbD9735AFf958023239c6A063', 'token1_decimals': 18, 'token1_fullname': '(PoS) Dai Stablecoin', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xe43ab6540c0929ef29d216a34ab1f0eacc5c3825', 'fee': -1, 'token0_name': 'USDC', 'token0_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token0_decimals': 6, 'token0_fullname': 'USD Coin', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x32fae204835e08b9374493d6b4628fd1f87dd045', 'fee': 500, 'token0_name': 'WBTC', 'token0_addr': '0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6', 'token0_decimals': 8, 'token0_fullname': '(PoS) Wrapped BTC', 'token1_name': 'USDC', 'token1_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x9b08288c3be4f62bbf8d1c20ac9c5e6f9467d8b7', 'fee': 500, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x6669b4706cc152f359e947bca68e263a87c52634', 'fee': -1, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'USDC', 'token1_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x5b41eedcfc8e0ae47493d4945aa1ae4fe05430ff', 'fee': -1, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'USDT', 'token1_addr': '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', 'token1_decimals': 6, 'token1_fullname': '(PoS) Tether USD', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0xae81fac689a1b4b1e06e7ef4a2ab4cd8ac0a087d', 'fee': -1, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'USDC', 'token1_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token1_decimals': 6, 'token1_fullname': 'USD Coin (PoS)', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0xb6e57ed85c4c9dbfef2a68711e9d6f36c56e0fcb', 'fee': 500, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'USDC', 'token1_addr': '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', 'token1_decimals': 6, 'token1_fullname': 'USD Coin', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0xa374094527e1673a86de625aa59517c5de346d32', 'fee': 500, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'USDC', 'token1_addr': '0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174', 'token1_decimals': 6, 'token1_fullname': 'USD Coin (PoS)', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x0a28c2f5e0e8463e047c203f00f649812ae67e4f', 'fee': 500, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'LINK', 'token1_addr': '0x53E0bca35eC356BD5ddDFebbD1Fc0fD03FaBad39', 'token1_decimals': 18, 'token1_fullname': 'ChainLink Token', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x3dc10d7bfb94eeb009203e84a653e5764f71771d', 'fee': 500, 'token0_name': 'LINK', 'token0_addr': '0x53E0bca35eC356BD5ddDFebbD1Fc0fD03FaBad39', 'token0_decimals': 18, 'token0_fullname': 'ChainLink Token', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x6b75f2189f0e11c52e814e09e280eb1a9a8a094a', 'fee': 500, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'WBTC', 'token1_addr': '0x1BFD67037B42Cf73acF2047067bd4F2C47D9BfD6', 'token1_decimals': 8, 'token1_fullname': '(PoS) Wrapped BTC', 'token0->token1': 0}, {'dexname': 'quickswap', 'pool_add': '0x479e1b71a702a595e19b6d5932cd5c863ab57ee0', 'fee': -1, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}, {'dexname': 'uniswap', 'pool_add': '0x86f1d8390222a3691c28938ec7404a1661e618e0', 'fee': 500, 'token0_name': 'WPOL', 'token0_addr': '0x0d500B1d8E8eF31E21C99d1Db9A6444d3ADf1270', 'token0_decimals': 18, 'token0_fullname': 'Wrapped Polygon Ecosystem Token', 'token1_name': 'WETH', 'token1_addr': '0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619', 'token1_decimals': 18, 'token1_fullname': 'Wrapped Ether', 'token0->token1': 0}]

def find_profitable_paths_bak(pairs_information, max_depth=4):
    # 使用 fullname 构建汇率图
    graph = defaultdict(dict)
    tokens = set()

    for pair in pairs_information:
        t0 = pair["token0_fullname"]
        t1 = pair["token1_fullname"]
        rate_forward = pair["token0->token1"]
        rate_backward = 1 / rate_forward if rate_forward != 0 else 0

        graph[t0][t1] = rate_forward
        graph[t1][t0] = rate_backward

        tokens.add(t0)
        tokens.add(t1)

    seen_paths = set()
    profitable_paths = []

    def dfs(path, current_token, current_value):
        if len(path) > max_depth:
            return

        for neighbor in graph[current_token]:
            if len(path) >= 2 and neighbor == path[0]:
                full_path = path + [neighbor]
                path_str = " -> ".join(full_path)
                path_key = tuple(full_path)
                if path_key not in seen_paths:
                    seen_paths.add(path_key)
                    final_value = round(current_value * graph[current_token][neighbor], 10)
                    profitable_paths.append({
                        "path": full_path,
                        "path_str": path_str,
                        "final_value": final_value,
                        "profit": round(final_value - 1, 10),
                        "is_profitable": final_value > 1.001
                    })
            else:
                dfs(path + [neighbor],
                    neighbor,
                    current_value * graph[current_token][neighbor])

    for token in tokens:
        dfs([token], token, 1.0)

    return profitable_paths