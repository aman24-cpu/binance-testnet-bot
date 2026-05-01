import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_testnet_client():
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")
    
    if not api_key or not api_secret:
        raise ValueError("API credentials not found. Please set BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET.")
        
    client = Client(api_key, api_secret, testnet=True)
    return client
