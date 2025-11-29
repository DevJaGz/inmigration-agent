from uvicorn import run
from src.api import app
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    run(app, host="127.0.0.1", port=8000)
