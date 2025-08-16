# ====== config.py (Hardcoded keys + PATCH v8) ======
FINNHUB_API_KEY   = "d2f3fq9r01qj3egr0apgd2f3fq9r01qj3egr0aq0"
ALPACA_API_KEY    = "PKXB8N50RX1YLX2N39AE"
ALPACA_API_SECRET = "3IGZrOtdWnuOCNGOVAYfGTCaccZh7h0tPDmNvFHq"

UNIVERSE_MODE = "AUTO"

# Scanner pacing (v8 tuned for free tier limits)
SCAN_BATCH_SIZE = 300            # symbols per cycle
CONCURRENCY     = 6              # simultaneous requests
BASE_SCAN_DELAY = 3.0            # seconds between cycles
TAKE_PER_SCAN   = 5
FORCE_BUY_ON_FIRST_PASS = True

# Finnhub free tier: ~60 calls/min → keep a safety margin
FINNHUB_MAX_CALLS_PER_MIN = 50

# Filters
MIN_PRICE = 1.00
MIN_DAY_PCT = -10.0
MIN_1MOMENTUM_PCT = -10.0

# Risk / sizing
DOLLARS_PER_TRADE = 75
MAX_OPEN_POSITIONS = 200
ALLOW_FRACTIONAL   = False

# Hours
USE_EXTENDED_HOURS_ENTRIES = True   # you asked for extended-hours entries
USE_EXTENDED_HOURS_EXITS   = False  # trailing/time exits are regular-hours only (Alpaca requirement)

# Orders
LIMIT_SLIPPAGE_BPS = 15
TRAIL_PERCENT      = 3.0
TIME_EXIT_MINUTES  = 7

# Startup actions
FLATTEN_ON_START = False
CANCEL_ALL_OPEN_ORDERS_ON_START = False

ALPACA_BROKER_BASE = "https://paper-api.alpaca.markets"
