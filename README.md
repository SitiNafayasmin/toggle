# Toggle VPN Airdrop Code Bot 🤖

Bot automation untuk claim Toggle VPN airdrop codes dengan dukungan multi-threading dan fresh browser instances.

## Fitur

✅ **Fresh Browser Per Klaim**: Setiap klaim menggunakan fresh browser instance (anti-detection)
✅ **Pure Code Output**: Hanya simpan code tanpa metadata
✅ **Multi-threading**: Jalankan beberapa browser sekaligus untuk efisiensi maksimal
✅ **Headless Mode**: Bisa jalan tanpa display atau dengan display
✅ **CSV Export**: Semua codes disimpan ke file CSV sederhana
✅ **Error Handling**: Robust error handling dan logging
✅ **Async/Await**: Menggunakan Playwright async untuk performa optimal
✅ **Production Ready**: Code yang clean, scalable, dan maintainable

## Requirements

- Python 3.8+
- pip

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Install Playwright Browsers

```bash
playwright install chromium
```

## Usage

### Cara 1: Simple (Gunakan default settings)

```bash
python bot_toggle.py
```

### Cara 2: Custom Configuration

Edit file `bot_toggle.py`, ubah bagian bawah:

```python
if __name__ == "__main__":
    num_threads = 5      # Ubah jumlah threads
    total_codes = 50     # Ubah total codes yang ingin di-claim
    headless = True      # False untuk lihat browser
    
    bot = ToggleCodeClaimer(headless=headless)
    bot.run(num_threads=num_threads, total_codes=total_codes)
```

### Cara 3: Dari Script Lain

```python
from bot_toggle import ToggleCodeClaimer

bot = ToggleCodeClaimer(headless=True)
bot.run(num_threads=5, total_codes=20)
```

## Configuration

Edit `config.py` untuk mengubah pengaturan:

- `HEADLESS`: True/False - tampilkan browser atau tidak
- `NUM_THREADS`: Jumlah browser concurrent (rekomendasi: 3-5)
- `TOTAL_CODES`: Berapa banyak codes yang ingin di-claim
- `CODE_GENERATION_WAIT_TIME`: Waktu tunggu code (default: 7 detik)
- `OUTPUT_FILE`: Nama file output

## Output

Semua codes disimpan di `toggle_codes.csv` dengan format sederhana:

```
Code
2215 · 2572 · 5457 · 1071
1234 · 5678 · 9012 · 3456
4567 · 8901 · 2345 · 6789
```

Format: **Pure code only** - tanpa nomor urutan, timestamp, atau metadata

## Logging

- Console output untuk melihat progress real-time
- File `bot_toggle.log` untuk detailed logging

## Performa Tips

1. **Optimal Threads**: Mulai dengan 3-5 threads, sesuaikan dengan kemampuan PC
2. **RAM Usage**: Setiap thread menggunakan ~100-150MB, pastikan cukup RAM
3. **Network**: Pastikan koneksi internet stabil
4. **Headless Mode**: Aktifkan headless untuk menghemat resources

## Troubleshooting

### Error: "Could not extract code from page"
- Website mungkin berubah structure
- Buka https://toggle.org/airdrop di browser, check element selector-nya
- Update selector di code

### Error: "Timeout"
- Koneksi internet lambat
- Naikkan timeout value di code atau config
- Coba kurangi jumlah threads

### Error: "Browser crash"
- Kurangi jumlah threads
- Cek memory availability
- Restart script

## Advanced

### Menggunakan Firefox/Safari

Ubah di `bot_toggle.py` line ~180:

```python
# Ubah ini:
browser = await p.chromium.launch(headless=self.headless)

# Menjadi:
browser = await p.firefox.launch(headless=self.headless)
# atau
browser = await p.webkit.launch(headless=self.headless)
```

### Running dalam Background (Windows)

Buat file `run_bot.bat`:

```batch
@echo off
python bot_toggle.py
pause
```

Double-click file untuk jalankan.

## License

MIT License - Feel free to use dan modify

## Support

Jika ada masalah, cek:
1. `bot_toggle.log` untuk error details
2. Screenshots di folder (jika ada debug enabled)
3. Website https://toggle.org/airdrop masih aktif atau tidak
