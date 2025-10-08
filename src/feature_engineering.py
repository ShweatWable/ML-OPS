import pandas as pd
import os
import logging
import yaml

log_dir="logs"
os.makedirs(log_dir, exist_ok=True)

logger=logging.getLogger('feature_engineering')
logger.setLevel('DEBUG')

formatter=logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

console_handler=logging.StreamHandler()
console_handler.setLevel("DEBUG")
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

log_file_path=os.path.join(log_dir,"feature_engineering.log")
file_handler=logging.FileHandler(log_file_path)
file_handler.setLevel('DEBUG')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)
