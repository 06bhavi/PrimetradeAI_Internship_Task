import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

# Import our custom logger
from bot.logging_config import logger

class BinanceTestnetClient:
    def __init__(self):
        """
        Initializes the Binance Client securely loading API keys from a .env file.
        Strictly configures the client to connect to the Binance Futures Testnet.
        """
        # Load environment variables from .env file
        load_dotenv()
        
        self.api_key = os.getenv('BINANCE_API_KEY')
        self.api_secret = os.getenv('BINANCE_API_SECRET')
        
        if not self.api_key or not self.api_secret:
            logger.error("API keys are missing. Please ensure BINANCE_API_KEY and BINANCE_API_SECRET are set in your .env file.")
            raise ValueError("Missing Binance API Key or Secret.")

        try:
            logger.debug("Initializing Binance Client for Futures Testnet...")
            # Setting testnet=True configures the underlying URLs to point to the testnets
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            
            # Explicitly enforce the Futures Testnet URL as requested
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
            
            logger.info("Binance Futures Testnet Client initialized successfully.")
        except Exception as e:
            logger.error(f"Failed to initialize Binance Client: {e}")
            raise

    def ping_server(self) -> bool:
        """
        Pings the Binance Futures server to verify connectivity.
        Includes robust exception handling for network failures.
        Returns True if successful, False otherwise.
        """
        try:
            logger.debug("Pinging the Binance Futures Testnet server...")
            # futures_ping() method is used specifically for the futures API
            response = self.client.futures_ping()
            
            # response is typically an empty dictionary {} if successful
            logger.info("Successfully connected to Binance Futures Testnet server.")
            return True
            
        except BinanceAPIException as e:
            logger.error(f"Binance API Exception during ping: {e.status_code} - {e.message}")
            return False
            
        except BinanceRequestException as e:
            logger.error(f"Network error / Binance Request Exception during ping: {e}")
            return False
            
        except Exception as e:
            logger.error(f"Unexpected error while pinging the server: {e}")
            return False
