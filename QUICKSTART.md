# 🚀 QUICK START - Toggle VPN Airdrop Bot

Panduan singkat untuk langsung menjalankan bot.

## ⚡ Setup (5 menit)

### Step 1: Buka Terminal/PowerShell di folder project

```
cd d:\bot create\toggle
```

### Step 2: Run setup script

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
bash setup.sh
```

Atau manual:
```bash
pip install -r requirements.txt
playwright install chromium
```

## ▶️ Menjalankan Bot

### Default Settings (3 threads, 10 codes)

**Fitur Baru:**
- ✅ Fresh browser untuk setiap klaim (anti-detection)
- ✅ Pure code output (tanpa angka urutan)
- ✅ Format CSV sederhana hanya `Code`

```bash
python bot_toggle.py
```

### Custom: Ubah jumlah threads dan codes

Edit `bot_toggle.py` line ~270:

```python
if __name__ == "__main__":
    num_threads = 5      # Ubah ini (recommended: 3-5)
    total_codes = 50     # Ubah ini (berapa codes yang mau di-claim)
    headless = True      # False untuk lihat browser running
    
    bot = ToggleCodeClaimer(headless=headless)
    bot.run(num_threads=num_threads, total_codes=total_codes)
```

Lalu jalankan:

```bash
python bot_toggle.py
```

### Advanced Bot (dengan anti-detection)

```bash
python advanced_bot.py
```

## 📊 Monitor Progress

### Live Dashboard

Buka terminal baru, jalankan:

```bash
python dashboard.py live 5
```

Parameter: `5` = refresh setiap 5 detik

### Cek hasil

Buka file: `toggle_codes.csv`

Format (Pure Code):
```
Code
2215·2572·5457·1071
1234·5678·9012·3456
4567·8901·2345·6789
```

## ⚙️ Konfigurasi

### Perubahan populer:

**1. Tampilkan browser saat running**
```python
headless = False
```

**2. Lebih banyak threads untuk speed up**
```python
num_threads = 10  # Tapi cek memory PC
```

**3. Jalankan lebih lama**
```python
total_codes = 100  # Claim 100 codes
```

**4. Gunakan proxy**

Di `advanced_bot.py` line ~280:

```python
bot = AdvancedToggleBot(
    output_file="toggle_codes_advanced.csv",
    headless=True,
    use_proxy="http://127.0.0.1:8080",  # Tambah proxy
    screenshot_on_error=True,
)
```

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| Browser crash | Kurangi `num_threads` (coba 2-3) |
| Timeout error | Naikkan nilai timeout di code atau cek internet |
| Code tidak ter-extract | Website structure berubah, buka di browser dan check element selector |
| Memory full | Headless mode + kurangi threads |
| Proxy error | Pastikan proxy URL benar |

## 📈 Tips Optimal

1. **Start small**: Test dengan 1-2 threads dulu
2. **Monitor**: Buka dashboard untuk lihat progress
3. **Headless mode**: Lebih cepat dan hemat resources
4. **Advanced bot**: Lebih aman dari website anti-bot detection
5. **Check logs**: `bot_toggle.log` untuk debugging

## 🎯 Contoh Skenario

### Scenario 1: Cepat tapi tidak terlalu banyak
```python
num_threads = 3
total_codes = 20
headless = True
```

### Scenario 2: Maximum speed
```python
num_threads = 8
total_codes = 100
headless = True
```
*(Butuh PC dengan RAM decent)*

### Scenario 3: Aman dari detection
```python
# Gunakan advanced_bot.py
# dan set min_delay = 2, max_delay = 5
```

### Scenario 4: Debug mode
```python
num_threads = 1
total_codes = 3
headless = False  # Lihat browser
```

## 📁 File Structure

```
toggle/
├── bot_toggle.py          # Bot utama (recommended)
├── advanced_bot.py        # Bot advanced (anti-detection)
├── dashboard.py           # Live monitor
├── utils.py               # Utility functions
├── config.py              # Configuration
├── requirements.txt       # Dependencies
├── setup.bat              # Setup script (Windows)
├── setup.sh               # Setup script (Linux/Mac)
├── README.md              # Full documentation
├── QUICKSTART.md          # File ini
├── toggle_codes.csv       # Output (generated)
└── bot_toggle.log         # Log file (generated)
```

## ❓ FAQ

**Q: Berapa threads yang optimal?**
A: Mulai 3-5. Lebih banyak threads = lebih cepat tapi lebih banyak resource. Adjust sesuai PC.

**Q: Kenapa codes tidak terekstract?**
A: Website mungkin berubah. Buka di browser, inspect element untuk cek selector baru.

**Q: Apakah aman?**
A: Gunakan advanced_bot.py untuk anti-detection measures. Jangan set threads terlalu tinggi.

**Q: Bisa headless mode?**
A: Yes, default udah headless. Set `headless = False` jika mau lihat browser.

**Q: Berapa lama per code?**
A: ~10-15 detik per code (7 detik wait + load time)

## 💬 Support

Jika ada error:
1. Check `bot_toggle.log` file
2. Coba dengan `headless=False` untuk lihat apa yang salah
3. Reduce threads dan coba lagi
4. Pastikan internet connection stabil

---

**Siap? Jalankan bot sekarang:**

```bash
python bot_toggle.py
```

Atau untuk advanced:
```bash
python advanced_bot.py
```

Good luck! 🎉
