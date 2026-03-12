# Kroger API Credentials
# Copy this file to config.py and fill in your credentials.
# Get your Client ID and Secret at: https://developer.kroger.com
# NEVER commit config.py — it is listed in .gitignore

KROGER_CLIENT_ID = "your-client-id-here"
KROGER_CLIENT_SECRET = "your-client-secret-here"

KROGER_REDIRECT_URI = "http://localhost:8000"

KROGER_API_BASE_URL = "https://api.kroger.com"  # production
KROGER_AUTHORIZE_URL = f"{KROGER_API_BASE_URL}/v1/connect/oauth2/authorize"
KROGER_TOKEN_URL = f"{KROGER_API_BASE_URL}/v1/connect/oauth2/token"
KROGER_LOCATIONS_URL = f"{KROGER_API_BASE_URL}/v1/locations"
KROGER_PRODUCTS_URL = f"{KROGER_API_BASE_URL}/v1/products"
KROGER_CART_API_URL = f"{KROGER_API_BASE_URL}/v1/cart/add"

# Populated by setup_auth.py — do not set manually
KROGER_REFRESH_TOKEN = ""
