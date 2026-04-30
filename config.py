"""
Configuration file untuk Toggle Bot
Ubah nilai di sini untuk customize bot
"""

# Browser settings
HEADLESS = True  # True = tidak ada display, False = tampilkan browser
BROWSER_TIMEOUT = 45000  # ms

# Airdrop settings
AIRDROP_URL = "https://toggle.org/airdrop"
CODE_GENERATION_WAIT_TIME = 10  # detik (waktu tunggu code di-generate)

# Multi-threading settings
NUM_THREADS = 3  # Jumlah threads concurrent yang berjalan
TOTAL_CODES = 100  # Total codes yang ingin di-claim
INFINITE_MODE = False  # True = jalan terus sampai dihentikan manual

# Worker pacing
POST_CLAIM_DELAY = 2  # Detik jeda setelah sukses
FAILURE_BACKOFF = 5  # Detik jeda setelah gagal

# Output settings
OUTPUT_FILE = "toggle_codes.csv"  # File untuk save codes

# Logging settings
LOG_FILE = "bot_toggle.log"
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR

# Retry settings
MAX_RETRIES = 4  # Maksimal retry jika error
RETRY_DELAY = 3  # Detik
