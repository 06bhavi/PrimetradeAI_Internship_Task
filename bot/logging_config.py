import logging
import sys
from colorama import init, Fore, Style

# Initialize colorama for Windows/cross-platform color support
init(autoreset=True)

class ConsoleFormatter(logging.Formatter):
    """Custom formatter for console output with colors"""
    
    COLORS = {
        logging.WARNING: Fore.YELLOW,
        logging.ERROR: Fore.RED,
        logging.CRITICAL: Fore.RED + Style.BRIGHT
    }

    def format(self, record):
        # Console output gets a very concise format, just the message
        log_fmt = '%(levelname)s: %(message)s'
        color = self.COLORS.get(record.levelno)
        if color:
             log_fmt = f"{color}{log_fmt}{Style.RESET_ALL}"
             
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record)

def setup_logger(name="trading_bot"):
    """
    Sets up the logger with file and console handlers.
    Logs detailed information to trading_bot.log (API Requests/Responses)
    and concise warnings/errors to the console.
    """
    logger = logging.getLogger(name)
    # Set the base level to DEBUG so it catches everything
    logger.setLevel(logging.DEBUG)
    
    # Prevent duplicate handlers if setup multiple times
    if logger.hasHandlers():
        logger.handlers.clear()

    # --- 1. File Handler (Detailed) ---
    # Logs everything from DEBUG and above, great for API requests/responses
    file_handler = logging.FileHandler('trading_bot.log', encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        fmt='%(asctime)s | %(levelname)-8s | %(name)s | %(module)s.%(funcName)s | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_formatter)

    # --- 2. Console Handler (Concise, Warnings/Errors only) ---
    # Only outputs WARNING, ERROR, and CRITICAL to the console
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.WARNING)
    console_handler.setFormatter(ConsoleFormatter())

    # Add both handlers to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger

# Single instance to be imported across the project
logger = setup_logger()
