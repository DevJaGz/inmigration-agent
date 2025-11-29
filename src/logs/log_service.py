import logging
from src.config import CONFIG

# Set root logger to WARNING to suppress verbose third-party logs
logging.basicConfig(level=logging.WARNING, format=CONFIG.LOG_FORMAT_API)

# Suppress verbose DEBUG logs from ADK framework
logging.getLogger("google_adk").setLevel(logging.WARNING)

# Suppress verbose DEBUG logs from websockets
logging.getLogger("websockets").setLevel(logging.WARNING)

# Create app-specific logger (can be set to INFO or DEBUG as needed)
log_service = logging.getLogger(CONFIG.APP_NAME)
log_service.setLevel(logging.INFO)
