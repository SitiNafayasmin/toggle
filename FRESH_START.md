# 🚀 FRESH START GUIDE - Setup dari Awal di Device Baru

Panduan lengkap untuk menjalankan bot dari nol di device baru (tanpa software apapun).

**Estimasi waktu: 10-15 menit**

---

## 📋 Checklist Persiapan

- [ ] Koneksi internet stabil
- [ ] 1GB free storage
- [ ] 4GB+ RAM
- [ ] Admin access ke device

---

## Step 1️⃣: Download & Install Python

### A. Download Python

1. Buka browser, ke: https://www.python.org/downloads/
2. Klik **"Download Python 3.11"** (atau versi 3.8+)
3. Tunggu download selesai (±50MB)

### B. Install Python

**Windows:**
1. Double-click file `python-3.11.x.exe`
2. ⚠️ **PENTING:** Check box **"Add Python to PATH"**
3. Click **"Install Now"**
4. Tunggu instalasi selesai (±2 menit)
5. Close installer

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

**Mac:**
```bash
brew install python3
```

### C. Verify Python Installed

Buka Terminal/PowerShell, ketik:
```bash
python --version
```

Jika muncul versi Python → **OK!** ✅

---

## Step 2️⃣: Copy Files Bot

### A. Create Folder

Buat folder baru untuk bot:

**Windows:**
```
Buka File Explorer
Ke: D:\ atau folder favorit
Klik kanan → New → Folder
Beri nama: toggle_bot
```

**Linux/Mac:**
```bash
mkdir ~/toggle_bot
cd ~/toggle_bot
```

### B. Copy Bot Files

Ambil semua 19 files dari source dan copy ke folder `toggle_bot`:

```
toggle_bot/
├── bot_toggle.py
├── advanced_bot.py
├── dashboard.py
├── config.py
├── utils.py
├── requirements.txt
├── launcher.bat          (Windows only)
├── setup.bat             (Windows only)
├── setup.sh              (Linux/Mac only)
├── START_HERE.txt
├── QUICKSTART.md
├── README.md
├── EXAMPLES.md
├── TROUBLESHOOTING.md
├── INDEX.md
├── SETUP_COMPLETE.md
├── VERIFICATION.md
├── MANIFEST.md
├── UPDATE_v1.1.md
└── This file: FRESH_START.md
```

Pastikan **19 files** sudah ada!

---

## Step 3️⃣: Open Terminal/PowerShell

### Windows:
```
Buka folder toggle_bot
Shift + Klik kanan di folder kosong
Pilih "Open PowerShell window here"
```

Atau:
```
Windows key → ketik "powershell"
Klik "Windows PowerShell"
cd d:\toggle_bot   (atau path folder)
```

### Linux/Mac:
```bash
cd ~/toggle_bot
```

---

## Step 4️⃣: Upgrade Pip & Install Dependencies

### A. Upgrade Pip (PENTING!)

Di terminal yang sudah dibuka, ketik:

```bash
python -m pip install --upgrade pip
```

Tunggu selesai (~1 menit). Ini penting untuk menghindari greenlet build error!

### B. Install Dependencies

Setelah pip upgrade, ketik:

```bash
pip install -r requirements.txt
```

**Output expected:**
```
Collecting playwright==1.48.0
Downloading playwright-1.48.0.tar.gz
...
Successfully installed playwright-1.48.0 openpyxl-3.1.2 python-dotenv-1.0.0
```

⏱️ Tunggu ~2-3 menit

### C. Jika Ada Error

Jika melihat error "Failed building wheel for greenlet":

```bash
pip install --upgrade pip setuptools wheel
pip install --only-binary :all: -r requirements.txt
```

Atau jika masih error:

```bash
pip install playwright openpyxl python-dotenv
```

---

## Step 5️⃣: Install Playwright Browsers

Di terminal yang sama, ketik:

```bash
playwright install chromium
```

**Output expected:**
```
Downloading Chromium ...
...
Successfully installed chromium
```

⏱️ Tunggu ~3-5 menit (download ~200MB)

---

## Step 6️⃣: Test Setup

Verify semua terinstall dengan benar:

```bash
python -c "import playwright; import csv; print('✓ All good!')"
```

**Jika output: `✓ All good!`** → Setup berhasil! ✅

---

## Step 7️⃣: First Run (Test)

**Test dengan 1 browser, 1 code dulu:**

Edit file `bot_toggle.py`:
- Cari line ~270-275
- Ubah:
  ```python
  num_threads = 1      # ← Ubah ke 1
  total_codes = 1      # ← Ubah ke 1
  headless = False     # ← Ubah ke False (lihat browser)
  ```
- Save file (Ctrl+S)

Jalankan bot:
```bash
python bot_toggle.py
```

**Expected:**
- Browser akan membuka
- Akan klik tombol "Generate my code"
- Tunggu 7 detik
- Code extracted
- Disimpan ke `toggle_codes.csv`

Jika berhasil → **Semua OK!** ✅

---

## Step 8️⃣: Production Settings

Ubah konfigurasi sesuai kebutuhan di `bot_toggle.py`:

```python
# Untuk daily use (recommended):
num_threads = 3          # 3 browser concurrent
total_codes = 50         # 50 codes
headless = True          # Headless (lebih cepat)
```

Atau gunakan `advanced_bot.py` untuk extra safety:
```bash
python advanced_bot.py
```

---

## Step 9️⃣: Monitor Progress (Optional)

Buka **terminal baru** untuk monitor:

```bash
python dashboard.py live 5
```

Akan menampilkan:
- Total codes
- Latest codes
- Auto-refresh setiap 5 detik

---

## 🔟 Check Results

Setelah bot selesai, buka file `toggle_codes.csv`:

```
Code
2215·2572·5457·1071
1234·5678·9012·3456
...
```

---

## 📋 Troubleshooting Quick Fix

| Masalah | Solusi |
|---------|--------|
| **Python not found** | Reinstall Python, check "Add to PATH" |
| **pip not found** | Gunakan `python -m pip install` |
| **playwright not found** | Run `playwright install chromium` |
| **Browser crash** | Reduce `num_threads` ke 1-2 |
| **Timeout error** | Check internet connection |

---

## 🎯 Quick Reference Commands

```bash
# Setup (first time only)
pip install -r requirements.txt
playwright install chromium

# Run bot
python bot_toggle.py

# Run advanced bot (safer)
python advanced_bot.py

# Monitor dashboard
python dashboard.py live 5

# Check logs
type bot_toggle.log        # Windows
cat bot_toggle.log         # Linux/Mac
tail -f bot_toggle.log     # Watch live

# Check results
type toggle_codes.csv      # Windows
cat toggle_codes.csv       # Linux/Mac
```

---

## ✅ Success Checklist

- [ ] Python installed (python --version works)
- [ ] All 19 files copied
- [ ] Dependencies installed (pip install successful)
- [ ] Playwright installed (playwright install successful)
- [ ] Test run successful (1 code extracted)
- [ ] Results in toggle_codes.csv
- [ ] Ready for production

---

## 🎬 Full Setup Command Chain

**Windows (copy-paste semua):**
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Install Playwright
playwright install chromium

# 3. Test
python -c "import playwright; print('OK')"

# 4. Run bot
python bot_toggle.py
```

**Linux/Mac:**
```bash
# 1. Install dependencies
pip3 install -r requirements.txt

# 2. Install Playwright
playwright install chromium

# 3. Test
python3 -c "import playwright; print('OK')"

# 4. Run bot
python3 bot_toggle.py
```

---

## 🔧 Advanced: Automated Setup (Windows)

Jika punya admin access, gunakan setup script:

```bash
setup.bat
```

Script akan:
- Verify Python
- Install dependencies
- Install Playwright
- Siap untuk jalankan bot

---

## 📱 Troubleshooting by OS

### Windows Issues

**Error: "Python not recognized"**
```
Solution:
1. Uninstall Python
2. Download lagi dari python.org
3. Saat install: CHECK "Add Python to PATH"
4. Restart device
5. Try again
```

**Error: "PowerShell policy"**
```bash
# Run this first:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try again:
python bot_toggle.py
```

### Linux/Mac Issues

**Error: "Command not found"**
```bash
# Use python3 instead:
python3 bot_toggle.py

# Or create alias:
alias python=python3
python bot_toggle.py
```

**Permission denied:**
```bash
chmod +x setup.sh
./setup.sh
```

---

## 🎯 3 Main Scenarios

### Scenario 1: Just Want to Test (5 min)
```bash
1. pip install -r requirements.txt
2. playwright install chromium
3. Edit bot_toggle.py: num_threads=1, total_codes=1
4. python bot_toggle.py
5. Done!
```

### Scenario 2: Daily Use (10 min)
```bash
1. pip install -r requirements.txt
2. playwright install chromium
3. Edit bot_toggle.py: num_threads=3, total_codes=100
4. python bot_toggle.py
5. Check toggle_codes.csv
6. Use codes for VPN
```

### Scenario 3: Production (15 min)
```bash
1. pip install -r requirements.txt
2. playwright install chromium
3. Use advanced_bot.py: python advanced_bot.py
4. Monitor: python dashboard.py live 5
5. Collect codes regularly
```

---

## 📊 Timeline

| Step | Time | Action |
|------|------|--------|
| 1 | 3 min | Download & install Python |
| 2 | 2 min | Copy 19 files |
| 3 | 1 min | Open terminal |
| 4 | 2-3 min | Install dependencies |
| 5 | 3-5 min | Install Playwright |
| 6 | 1 min | Test setup |
| 7 | 2 min | Test run (1 code) |
| 8 | 1 min | Configure production |
| 9 | - | Run bot |
| **Total** | **~15 min** | **Ready!** |

---

## ✨ Konfigurasi Recommended

### Untuk Test:
```python
num_threads = 1
total_codes = 1-5
headless = False
```

### Untuk Daily:
```python
num_threads = 3
total_codes = 20-50
headless = True
```

### Untuk Heavy Production:
```python
num_threads = 5-8
total_codes = 100+
headless = True
# Use advanced_bot.py
```

---

## 🎁 Bonus: Scheduled Runs

### Windows (Task Scheduler):
```
1. Win+R → taskschd.msc
2. Create Basic Task
3. Name: Toggle Bot
4. Trigger: Daily at X time
5. Action: python d:\toggle_bot\bot_toggle.py
```

### Linux (Cron):
```bash
# Edit crontab
crontab -e

# Add: Run daily at 10 AM
0 10 * * * cd /home/user/toggle_bot && python3 bot_toggle.py
```

### Mac (LaunchAgent):
```bash
# Create plist file in ~/Library/LaunchAgents/
com.toggle.bot.plist
```

---

## 🔍 Verification After Setup

Check if everything works:

```bash
# 1. Python
python --version          # Should show 3.8+

# 2. Pip packages
pip list | grep playwright

# 3. Can import
python -c "from bot_toggle import ToggleCodeClaimer; print('OK')"

# 4. Files exist
ls toggle_codes.csv       # After first run

# 5. Logs available
cat bot_toggle.log        # After first run
```

---

## 📞 Need Help?

### Before asking:
1. Check: `bot_toggle.log`
2. Read: `TROUBLESHOOTING.md`
3. Run debug: `headless=False`
4. Try: Different `num_threads`

### Quick fixes:
- **Timeout** → Check internet
- **Not extracted** → Set `headless=False` to debug
- **Crash** → Reduce threads to 1
- **Import error** → Reinstall requirements

---

## 🎉 Final Checklist

- [ ] Python 3.8+ installed
- [ ] All 19 files copied
- [ ] `pip install -r requirements.txt` ✓
- [ ] `playwright install chromium` ✓
- [ ] Test: `python -c "import playwright"` ✓
- [ ] Test run: `python bot_toggle.py` (1 code) ✓
- [ ] Output CSV exists ✓
- [ ] Code extracted successfully ✓

**If all ✓ → READY FOR PRODUCTION!** 🚀

---

## 🚀 You're Ready!

Sekarang tinggal:

```bash
python bot_toggle.py
```

Selamat! 🎉

---

**Next Steps:**
- See [QUICKSTART.md](QUICKSTART.md) for quick reference
- See [README.md](README.md) for full documentation
- See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) if issues
