"""
Configuration file untuk Toggle Bot
Ubah nilai di sini untuk customize bot
"""

# Browser settings
HEADLESS = True  # True = tidak ada display, False = tampilkan browser
BROWSER_TIMEOUT = 30000  # ms

# Airdrop settings
AIRDROP_URL = "https://toggle.org/airdrop"
CODE_GENERATION_WAIT_TIME = 7  # detik (waktu tunggu code di-generate)

# Multi-threading settings
NUM_THREADS = 4  # Jumlah threads concurrent yang berjalan
TOTAL_CODES = 100  # Total codes yang ingin di-claim

# Output settings
OUTPUT_FILE = "toggle_codes.csv"  # File untuk save codes

# Logging settings
LOG_FILE = "bot_toggle.log"
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR

# Retry settings
MAX_RETRIES = 3  # Maksimal retry jika error
RETRY_DELAY = 2  # Detik
