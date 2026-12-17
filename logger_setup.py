import logging
import os
 
os.makedirs("logs", exist_ok=True)
 
logging.basicConfig(
    filename="logs/inventory.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)
 
 
def log_info(message):
    logging.info(message)
 
 
def log_warning(message):
    logging.warning(message)
 
 
def log_error(message):
    logging.error(message)