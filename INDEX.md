# 📚 Toggle VPN Airdrop Bot - Complete Documentation

**Version:** 1.0  
**Updated:** 2024  
**Author:** AI Assistant

---

## 🚀 START HERE

Baru mulai? Ikuti urutan ini:

1. **[QUICKSTART.md](QUICKSTART.md)** - 5 menit setup (RECOMMENDED FIRST)
2. **[bot_toggle.py](bot_toggle.py)** - Main script
3. **[README.md](README.md)** - Full documentation

---

## 📂 Project Structure

```
toggle/
│
├── 🤖 MAIN SCRIPTS
│   ├── bot_toggle.py              # Standard bot (RECOMMENDED)
│   ├── advanced_bot.py            # Bot dengan anti-detection
│   └── dashboard.py               # Live monitoring dashboard
│
├── ⚙️  CONFIGURATION
│   ├── config.py                  # Settings
│   ├── utils.py                   # Utility functions
│   └── requirements.txt            # Python dependencies
│
├── 🚀 LAUNCHER & SETUP
│   ├── launcher.bat                # Interactive menu (Windows)
│   ├── setup.bat                   # Setup script (Windows)
│   └── setup.sh                    # Setup script (Linux/Mac)
│
├── 📖 DOCUMENTATION
│   ├── README.md                   # Full guide
│   ├── QUICKSTART.md              # Quick start (START HERE!)
│   ├── EXAMPLES.md                 # Configuration examples
│   ├── TROUBLESHOOTING.md          # Problem solving
│   └── INDEX.md                    # File ini
│
└── 📊 OUTPUT (Auto-generated)
    ├── toggle_codes.csv            # Results
    ├── toggle_codes_advanced.csv   # Advanced results
    ├── bot_toggle.log              # Detailed logs
    └── debug_screenshot_*.png      # Error screenshots
```

---

## 🎯 Quick Reference

### Installation & Setup

```bash
# Windows
setup.bat

# Linux / Mac
bash setup.sh
```

### Running Bot

```bash
# Standard (3 threads, 10 codes)
python bot_toggle.py

# Advanced (anti-detection)
python advanced_bot.py

# Interactive launcher
launcher.bat  # Windows only
```

### Dashboard & Monitoring

```bash
# Live dashboard
python dashboard.py live 5

# Statistics
python -c "from utils import CodeManager; CodeManager.print_stats()"

# Clean duplicates
python -c "from utils import CodeManager; CodeManager.clean_duplicates()"

# Export to JSON
python -c "from utils import CodeManager; CodeManager.export_to_json()"
```

---

## 📖 Documentation Files Guide

| File | Purpose | Read If |
|------|---------|---------|
| **QUICKSTART.md** | 5-min quick start | You're new & in a hurry |
| **README.md** | Complete documentation | You want full details |
| **EXAMPLES.md** | Config examples | You need specific setup |
| **TROUBLESHOOTING.md** | Problem solving | Something goes wrong |
| **config.py** | Settings reference | You want to customize |

---

## 🔧 Configuration Guide

### Three Ways to Configure:

**Option 1: Edit bot file directly (EASIEST)**
```python
# bot_toggle.py, line ~270:
if __name__ == "__main__":
    num_threads = 4       # ← Change this
    total_codes = 50      # ← Change this
    headless = True       # ← Change this
```

**Option 2: Use config.py**
```python
# config.py has all settings
# Update values there, then import in bot
```

**Option 3: Command line (ADVANCED)**
```bash
python -c "from bot_toggle import ToggleCodeClaimer; ToggleCodeClaimer().run(5, 50)"
```

---

## 🎮 Common Use Cases

### Use Case 1: Quick Test
```bash
# Just wanna try it
# Settings: 2 threads, 5 codes
python bot_toggle.py
# (edit file to change to num_threads=2, total_codes=5)
```

### Use Case 2: Daily Harvesting
```bash
# Collect codes every day
# Settings: 4 threads, 100 codes
# Edit bot_toggle.py: num_threads=4, total_codes=100
python bot_toggle.py
```

### Use Case 3: Maximum Speed
```bash
# Need codes ASAP
# Settings: 8 threads, 200 codes
# Edit bot_toggle.py: num_threads=8, total_codes=200
python bot_toggle.py
```

### Use Case 4: Safe Mode
```bash
# Worried about detection
# Use advanced_bot.py with anti-detection
python advanced_bot.py
```

### Use Case 5: Monitor Progress
```bash
# Terminal 1: Run bot
python bot_toggle.py

# Terminal 2: Watch live
python dashboard.py live 5
```

---

## 💡 Performance Tips

| Tip | Impact | Difficulty |
|-----|--------|-----------|
| Use headless mode | +30% speed | Easy |
| Reduce threads | Stability | Easy |
| Use advanced_bot | Safer | Easy |
| Optimize selectors | Debug | Medium |
| Use proxy | Access | Hard |

---

## 🆘 Troubleshooting Quick Reference

| Problem | Solution |
|---------|----------|
| **Installation fails** | See TROUBLESHOOTING.md → Installation Issues |
| **Codes not extracted** | See TROUBLESHOOTING.md → Website Structure Changes |
| **Browser crash** | Reduce num_threads to 2 |
| **Timeout error** | Check internet connection |
| **Out of memory** | Close other apps or reduce threads |
| **Duplicate codes** | Run `CodeManager.clean_duplicates()` |

**For detailed troubleshooting:** See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

## 📊 Monitoring & Logs

### Log Files
- `bot_toggle.log` - Detailed execution log (default: INFO level)
- `advanced_bot.log` - Advanced bot log

### Output Files
- `toggle_codes.csv` - Main output (CSV format)
- `toggle_codes_advanced.csv` - Advanced bot output
- `toggle_codes.json` - JSON export (if exported)

### Check Status
```bash
# View latest codes
tail -f bot_toggle.log

# Dashboard
python dashboard.py live 5

# Statistics
python -c "from utils import CodeManager; CodeManager.print_stats()"
```

---

## 🔒 Safety & Best Practices

✅ **DO:**
- Start with low thread count
- Monitor first run
- Check logs for errors
- Use advanced_bot for production
- Clean duplicates regularly

❌ **DON'T:**
- Set threads > 10 without testing
- Run on shared PC without monitoring
- Disable all error handling
- Save sensitive data unencrypted
- Run 24/7 without monitoring

---

## 🔄 Advanced Features

### Multi-Threading
- Concurrent execution using asyncio
- Configurable thread count
- Automatic thread management

### Anti-Detection (Advanced Bot)
- Random user agents
- Random delays (jitter)
- Custom proxy support
- Error screenshots
- Behavioral simulation

### Monitoring
- Real-time dashboard
- Performance metrics
- Error tracking
- Log aggregation

### Data Management
- CSV export
- JSON export
- Duplicate detection
- Statistics tracking

---

## 🛠️ Development

### Project Stack
- **Language:** Python 3.8+
- **Framework:** Playwright
- **Architecture:** Async/Await
- **Logging:** Built-in logging module
- **Data:** CSV/JSON

### File Purposes
| File | Purpose |
|------|---------|
| bot_toggle.py | Main bot with standard features |
| advanced_bot.py | Bot with anti-detection measures |
| dashboard.py | Live monitoring UI |
| utils.py | Helper functions & CodeManager |
| config.py | Centralized settings |

### Extending the Bot

**Add new feature:**
```python
# In bot_toggle.py, add method:
async def my_feature(self):
    # Your code here
    pass
```

**Add new selector pattern:**
```python
# In claim_code(), update selectors:
selectors = [
    "existing_selector",
    "new_selector",  # Add here
]
```

---

## 📚 Resources

### Official Docs
- [Playwright Documentation](https://playwright.dev/python/)
- [Python Documentation](https://docs.python.org/3/)
- [CSV Module](https://docs.python.org/3/library/csv.html)

### Related
- [Toggle VPN](https://toggle.org/)
- [Asyncio Docs](https://docs.python.org/3/library/asyncio.html)

---

## ❓ FAQ

**Q: Is it safe?**
A: Yes, just automates clicking. Use advanced_bot for extra safety.

**Q: How many threads?**
A: Start with 3-5, adjust based on your PC.

**Q: How fast is it?**
A: ~10-15 seconds per code including waits.

**Q: Can I use proxy?**
A: Yes, advanced_bot supports proxy.

**Q: What if website changes?**
A: Update selectors in the code (see TROUBLESHOOTING.md).

**Q: Can I run it headless?**
A: Yes, default is headless (faster).

**Q: Where are my codes?**
A: In `toggle_codes.csv` or `toggle_codes_advanced.csv`

---

## 📞 Support

### Before asking for help:
1. Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
2. Review `bot_toggle.log` file
3. Run in debug mode (headless=False)
4. Check system resources (RAM, CPU)

### Provide when reporting issues:
- Error message (exact)
- Log excerpt
- Your configuration
- System specs
- Steps to reproduce

---

## 📝 Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2024 | Initial release |

---

## 📄 License

MIT License - Use freely, modify as needed.

---

## 🎉 Getting Started

**Ready to start?**

1. **Quickest:** `python bot_toggle.py`
2. **Interactive:** `launcher.bat` (Windows)
3. **Guided:** Read [QUICKSTART.md](QUICKSTART.md)
4. **Detailed:** Read [README.md](README.md)

---

**Last Updated:** 2024  
**Questions?** Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) or read the relevant documentation file.

---

### Navigation
- [← Back to README](README.md)
- [← Back to QUICKSTART](QUICKSTART.md)
- [Go to TROUBLESHOOTING →](TROUBLESHOOTING.md)
- [Go to EXAMPLES →](EXAMPLES.md)
