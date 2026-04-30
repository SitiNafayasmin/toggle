"""
Example configurations untuk berbagai use case
"""

# ============================================
# EXAMPLE 1: BASIC - Fast & Simple
# ============================================
# Gunakan ini untuk quick test
# Edit bot_toggle.py line ~270:

EXAMPLE_1_BASIC = """
if __name__ == "__main__":
    num_threads = 2           # Cuman 2 browser sekaligus
    total_codes = 5           # Test dengan 5 codes
    headless = True           # Headless untuk cepat
    
    bot = ToggleCodeClaimer(headless=headless)
    bot.run(num_threads=num_threads, total_codes=total_codes)
"""

# ============================================
# EXAMPLE 2: PRODUCTION - Balanced
# ============================================
# Untuk production use
# Balancing antara speed dan stability

EXAMPLE_2_PRODUCTION = """
if __name__ == "__main__":
    num_threads = 4           # 4 threads = good balance
    total_codes = 100         # Claim 100 codes
    headless = True           # Headless
    
    bot = ToggleCodeClaimer(headless=headless)
    bot.run(num_threads=num_threads, total_codes=total_codes)
"""

# ============================================
# EXAMPLE 3: HIGH PERFORMANCE
# ============================================
# Untuk speed maksimal (require good PC)

EXAMPLE_3_HIGH_PERFORMANCE = """
if __name__ == "__main__":
    num_threads = 8           # 8 concurrent browser
    total_codes = 500         # Banyak codes
    headless = True           # Headless untuk resource efficiency
    
    bot = ToggleCodeClaimer(headless=headless)
    bot.run(num_threads=num_threads, total_codes=total_codes)
"""

# ============================================
# EXAMPLE 4: DEBUG MODE
# ============================================
# Untuk troubleshooting

EXAMPLE_4_DEBUG = """
if __name__ == "__main__":
    num_threads = 1           # Single thread saja
    total_codes = 2           # 2 test codes
    headless = False          # IMPORTANT: Lihat browser!
    
    bot = ToggleCodeClaimer(headless=headless)
    bot.run(num_threads=num_threads, total_codes=total_codes)
"""

# ============================================
# EXAMPLE 5: SAFE MODE (Anti-Detection)
# ============================================
# Untuk website yang strict/anti-bot

EXAMPLE_5_SAFE_MODE = """
# Gunakan advanced_bot.py dengan konfigurasi:

if __name__ == "__main__":
    bot = AdvancedToggleBot(
        output_file="toggle_codes_safe.csv",
        headless=True,
        use_proxy=None,               # Tambah proxy jika perlu
        screenshot_on_error=True,     # Screenshot jika error
        min_delay=2,                  # 2-3 detik delay random
        max_delay=3
    )
    
    bot.run(num_threads=3, total_codes=50)
"""

# ============================================
# EXAMPLE 6: WITH PROXY
# ============================================
# Untuk bypass IP restrictions

EXAMPLE_6_WITH_PROXY = """
if __name__ == "__main__":
    bot = AdvancedToggleBot(
        output_file="toggle_codes_proxy.csv",
        headless=True,
        use_proxy="http://proxy_ip:port",     # Proxy URL
        screenshot_on_error=True,
    )
    
    bot.run(num_threads=4, total_codes=100)
"""

# ============================================
# PC SPECIFICATION RECOMMENDATIONS
# ============================================

SPECS = """
🖥️  MINIMUM PC SPECS:
├─ CPU: Intel i3 / AMD Ryzen 3
├─ RAM: 4GB (3GB untuk OS, 1GB untuk bot)
├─ Storage: 500MB free
└─ Rekomendasi threads: 1-2

🖥️  RECOMMENDED PC SPECS:
├─ CPU: Intel i5/i7 / AMD Ryzen 5
├─ RAM: 8GB (4GB untuk OS, 4GB untuk bot)
├─ Storage: 1GB free
└─ Rekomendasi threads: 4-6

🖥️  HIGH-END PC SPECS:
├─ CPU: Intel i9 / AMD Ryzen 9 / RTX GPU
├─ RAM: 16GB+
├─ Storage: 2GB+ free
└─ Rekomendasi threads: 8-12

FORMULA:
Available_RAM_GB / 0.15 = Recommended_Threads
(Setiap thread pake ~150MB RAM)
"""

# ============================================
# MONITORING & MAINTENANCE
# ============================================

MONITORING_CHECKLIST = """
✅ PRE-RUN CHECKLIST:
├─ [ ] Internet connection OK
├─ [ ] Website https://toggle.org/airdrop accessible
├─ [ ] Cukup free space di disk
├─ [ ] RAM available
└─ [ ] No firewall blocking

✅ DURING RUN:
├─ [ ] Monitor bot_toggle.log
├─ [ ] Check dashboard.py
├─ [ ] Monitor CPU/RAM usage
└─ [ ] Check output CSV

✅ AFTER RUN:
├─ [ ] Verify CSV output
├─ [ ] Check for duplicates: python -c "from utils import CodeManager; CodeManager.clean_duplicates()"
├─ [ ] Export to JSON: python -c "from utils import CodeManager; CodeManager.export_to_json()"
└─ [ ] Archive logs
"""

# ============================================
# QUICK START GUIDE (COPY-PASTE READY)
# ============================================

QUICK_START = """
# Windows - Setup & Run (Copy-paste di PowerShell):
cd "d:\bot create\toggle"
setup.bat
python bot_toggle.py

# Linux/Mac - Setup & Run (Copy-paste di Terminal):
cd ~/bot_create/toggle
bash setup.sh
python3 bot_toggle.py
"""

# ============================================
# OPTIMIZATION TIPS
# ============================================

OPTIMIZATION_TIPS = """
⚡ PERFORMANCE OPTIMIZATION:

1. USE HEADLESS MODE (Default):
   headless = True  # ~30% lebih cepat

2. DISABLE SCREENSHOT ON ERROR:
   screenshot_on_error = False  # Lebih cepat sedikit

3. INCREASE THREAD COUNT (dengan hati-hati):
   num_threads = 6  # Tapi monitor RAM usage

4. USE ADVANCED BOT (dengan jitter optimal):
   - min_delay = 1
   - max_delay = 2
   # Lebih cepat dari 2-3

5. DISABLE LOGGING (jika perlu super cepat):
   - Ubah LOG_LEVEL ke WARNING
   - Atau comment logging lines

6. BATCH PROCESSING:
   # Jalankan berkali-kali:
   for i in {1..5}; do python bot_toggle.py; done

RESULT: Dari 10 codes dalam 2 menit bisa jadi 1 menit
"""

if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║          Toggle Bot - Configuration Examples          ║
    ╚════════════════════════════════════════════════════════╝
    
    Konfigurasi ini menunjukkan best practices untuk:
    - Basic testing
    - Production use
    - High performance
    - Debugging
    - Anti-detection
    
    Copy-paste ke bot_toggle.py atau advanced_bot.py!
    """)
    
    print(SPECS)
    print(MONITORING_CHECKLIST)
    print(OPTIMIZATION_TIPS)
