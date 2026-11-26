import logging
import os

from from_root import from_root
from datetime import datetime

LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

log_dir = os.path.join(from_root(), "logs")

logs_path = os.path.join(log_dir, LOG_FILE)

os.makedirs(log_dir, exist_ok=True)


logging.basicConfig(
    filename=logs_path,
    format="[ %(asctime)s ] %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# Third-party DEBUG output includes signed request headers (AWS access key IDs,
# connection details). Keep these libraries quiet so credentials never reach the log files.
for _noisy_logger in ("botocore", "boto3", "s3transfer", "urllib3", "pymongo"):
    logging.getLogger(_noisy_logger).setLevel(logging.WARNING)
