import os
from dotenv import load_dotenv

load_dotenv()   # reads .env into environment variables

BASE_URL = os.getenv("BASE_URL", "https://parabank.parasoft.com/parabank")
DEFAULT_PASSWORD = os.getenv("DEFAULT_PASSWORD", "Test@123")