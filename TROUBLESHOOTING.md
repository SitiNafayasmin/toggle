# 🔧 TROUBLESHOOTING GUIDE - Toggle VPN Bot

Panduan lengkap untuk mengatasi berbagai masalah.

## 📋 Table of Contents
1. [Installation Issues](#installation-issues)
2. [Runtime Errors](#runtime-errors)
3. [Website Structure Changes](#website-structure-changes)
4. [Performance Issues](#performance-issues)
5. [Common Problems](#common-problems)

---

## Installation Issues

### Error: "Python is not installed"

**Problem:**
```
'python' is not recognized as an internal or external command
```

**Solution:**
1. Download Python dari https://www.python.org/downloads/
2. **PENTING: Check "Add Python to PATH" saat install**
3. Restart komputer
4. Buka terminal baru, test:
   ```bash
   python --version
   ```

### Error: "pip install failed"

**Problem:**
```
ERROR: Could not install packages due to an environment error
```

**Solution:**
```bash
# Option 1: Upgrade pip
python -m pip install --upgrade pip

# Option 2: Install dengan user flag
pip install --user -r requirements.txt

# Option 3: Gunakan pip3
pip3 install -r requirements.txt
```

### Error: "Failed building wheel for greenlet"

**Problem:**
```
ERROR: Failed building wheel for greenlet
error: Error executing cmd /u /c "...vcvarsall.bat" x86_amd64 && set
```

**Causes:**
- Visual C++ compiler tidak terinstall
- pip terlalu lama
- Greenlet dependency issue di Windows

**Solutions (Coba berurutan):**

**Solution 1: Upgrade pip & setuptools (PALING MUDAH)**
```bash
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

**Solution 2: Install hanya binary wheels**
```bash
pip install --only-binary :all: -r requirements.txt
```

**Solution 3: Install packages individual tanpa greenlet**
```bash
pip install playwright openpyxl python-dotenv
playwright install chromium
```

**Solution 4: Downgrade Python ke 3.11 (jika semua gagal)**
- Download Python 3.11 dari https://www.python.org/downloads/
- Uninstall Python 3.13
- Install Python 3.11
- Ulangi: `pip install -r requirements.txt`

**Info:** Playwright 1.48.0+ sudah compatible dengan Python 3.13 dan tidak perlu greenlet build!

### Error: "playwright command not found"

**Problem:**
```
ModuleNotFoundError: No module named 'playwright'
```

**Solution:**
```bash
# Install Playwright
pip install playwright

# Install browsers
playwright install chromium

# Atau gunakan setup script:
setup.bat  (Windows)
bash setup.sh  (Linux/Mac)
```

---

## Runtime Errors

### Error: "Timeout error"

**Problem:**
```
TimeoutError: Timeout 30000ms exceeded
```

**Causes:**
- Koneksi internet lambat
- Website sedang down
- Browser startup lambat

**Solutions:**

1. **Increase timeout value:**
   ```python
   # Di bot_toggle.py, ubah:
   await page.goto(self.url, wait_until="networkidle", timeout=60000)  # 60 seconds instead of 30
   ```

2. **Reduce thread count:**
   ```python
   num_threads = 2  # Dari 3 atau lebih
   ```

3. **Check internet connection:**
   ```bash
   ping google.com
   ```

### Error: "Could not extract code from page"

**Problem:**
```
[Thread 1] Could not extract code from page
```

**Causes:**
- Website structure berubah
- Selector tidak lagi valid
- Element tidak terrender dengan benar

**Solutions:**

1. **Debug dengan headless=False:**
   ```python
   headless = False  # Lihat apa yang terjadi
   num_threads = 1
   total_codes = 1
   ```

2. **Open developer tools di browser:**
   - Buka https://toggle.org/airdrop
   - Press F12 (Developer Tools)
   - Find element yang contain code
   - Update selector di code

3. **Try different selectors:**
   
   Buka `bot_toggle.py` dan ubah bagian selector extraction:
   ```python
   # Coba berbagai selector
   selectors = [
       ".text-sm.font-mono",      # Original
       "[class*='code']",         # Any class with "code"
       "span:contains('·')",      # Span dengan separator
       "div > p:first-child",     # First p in div
       "[data-testid='code']",    # Data attribute
   ]
   ```

4. **Check website directly:**
   ```python
   # Temporary script untuk debug
   import asyncio
   from playwright.async_api import async_playwright
   
   async def debug():
       async with async_playwright() as p:
           browser = await p.chromium.launch(headless=False)
           page = await browser.new_page()
           await page.goto("https://toggle.org/airdrop")
           
           # Click button
           await page.click("button:has-text('Generate my code')")
           await asyncio.sleep(7)
           
           # Save screenshot
           await page.screenshot(path="debug.png")
           
           # Get page content
           content = await page.content()
           print(content)
           
           await browser.close()
   
   asyncio.run(debug())
   ```

### Error: "Browser crashed"

**Problem:**
```
BrowserError: Browser is closed
```

**Causes:**
- Terlalu banyak threads
- Out of memory
- Browser crash

**Solutions:**

1. **Reduce threads:**
   ```python
   num_threads = 2  # Start dengan 2
   ```

2. **Check available memory:**
   ```bash
   # Windows - Task Manager (Ctrl+Shift+Esc)
   # Linux:
   free -h
   # Mac:
   memory_pressure
   ```

3. **Enable error screenshots untuk debug:**
   ```python
   bot = AdvancedToggleBot(
       screenshot_on_error=True  # Akan save screenshot jika error
   )
   ```

---

## Website Structure Changes

### Symptoms:
- Codes tidak terekstract
- Button tidak bisa diklik
- Page tidak load

### How to Fix:

**Step 1: Inspect Element**
```
1. Buka https://toggle.org/airdrop di browser
2. Press F12 (Developer Tools)
3. Press Ctrl+Shift+C (Inspect element)
4. Click "Generate my code" button
5. Note down class/id-nya
```

**Step 2: Update Selector**

File: `bot_toggle.py`, function `claim_code()`:

```python
# Cari bagian ini (line ~170):
await page.click("button:has-text('Generate my code')", timeout=10000)

# Jika tidak bisa, ganti dengan:
# Option 1: By CSS selector
await page.click("button.btn-primary")

# Option 2: By XPath
await page.click("xpath=//button[contains(text(), 'Generate')]")

# Option 3: By test ID (if available)
await page.click("[data-testid='generate-btn']")
```

**Step 3: Update Code Extraction Selector**

File: `bot_toggle.py`, function `claim_code()`:

```python
# Cari bagian ini (line ~190):
code_text = await page.text_content(".text-sm.font-mono, [class*='code'], p:has-text('·')")

# Tambahkan selector baru yang lebih spesifik
```

---

## Performance Issues

### Issue: Bot Running Too Slow

**Diagnosis:**
```bash
# Check available resources
Task Manager (Windows) - Look at CPU and Memory
```

**Solutions:**

1. **Enable headless mode (faster):**
   ```python
   headless = True  # Default already
   ```

2. **Reduce thread count:**
   ```python
   num_threads = 2  # Dari 4+
   ```

3. **Disable screenshots:**
   ```python
   screenshot_on_error = False  # Dalam advanced_bot
   ```

4. **Use SSD instead of HDD**
   - Not practical to change, tapi noted

### Issue: High Memory Usage

**Diagnosis:**
```
RAM usage > 80% = Problem
```

**Solution:**
```python
# Calculate optimal threads:
# Available_RAM / 0.15 = Threads
# Example: 4GB = 4000MB / 150MB = ~26 threads max
# Practical = ~4 threads (conservative)

num_threads = 3  # Conservative
```

### Issue: CPU Maxed Out

**Problem:** CPU 100%, slow system

**Solution:**
```bash
# Lower thread count
num_threads = 1  # Drastically reduce

# Or use CPU throttling
# Windows: Set process priority to Low
# Linux: use 'nice' command
```

---

## Common Problems & Quick Fixes

| Problem | Quick Fix |
|---------|-----------|
| **Timeout** | Set `headless=False`, test single thread |
| **Code not extracted** | Open dev tools, check selector, update code |
| **Browser crash** | Reduce `num_threads` |
| **Out of memory** | Close other apps, reduce threads |
| **Connection timeout** | Check internet, website might be down |
| **Duplicate codes** | Run: `python -c "from utils import CodeManager; CodeManager.clean_duplicates()"` |

---

## Debug Mode Setup

**Complete debug session:**

```python
# bot_debug.py - Temporary debug script

import asyncio
from playwright.async_api import async_playwright

async def debug():
    print("🔍 Debug Mode Active\n")
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  # HEADLESS = FALSE!
        page = await browser.new_page()
        
        print("1. Opening page...")
        await page.goto("https://toggle.org/airdrop")
        print("   ✓ Page opened")
        
        print("2. Looking for button...")
        buttons = await page.query_selector_all("button")
        print(f"   Found {len(buttons)} buttons:")
        for i, btn in enumerate(buttons):
            text = await btn.text_content()
            print(f"     {i}: {text.strip()}")
        
        print("3. Clicking button...")
        await page.click("button:has-text('Generate my code')")
        print("   ✓ Clicked")
        
        print("4. Waiting...")
        await asyncio.sleep(7)
        
        print("5. Searching for code...")
        # Try different selectors
        selectors = [
            ".text-sm.font-mono",
            "[class*='code']",
            "p:has-text('·')",
        ]
        
        for selector in selectors:
            try:
                elem = await page.query_selector(selector)
                if elem:
                    text = await elem.text_content()
                    print(f"   ✓ Found with '{selector}': {text}")
                    break
            except:
                pass
        
        print("6. Taking screenshot...")
        await page.screenshot(path="debug_screenshot.png")
        print("   ✓ Saved as debug_screenshot.png")
        
        print("7. Saving page source...")
        content = await page.content()
        with open("debug_page.html", "w", encoding="utf-8") as f:
            f.write(content)
        print("   ✓ Saved as debug_page.html")
        
        await browser.close()
        print("\n✓ Debug complete!")

if __name__ == "__main__":
    asyncio.run(debug())
```

**Run it:**
```bash
python bot_debug.py
```

---

## Getting Help

### Check these first:
1. **Log file:** `bot_toggle.log` - Contains detailed error info
2. **Screenshots:** `error_screenshot_*.png` - Visual errors
3. **Temp files:** `debug_page.html` - Website structure

### Information to provide when asking for help:
1. Error message (exact text)
2. Content dari `bot_toggle.log`
3. Your configuration (threads, codes, headless)
4. Your system specs (CPU, RAM, OS)
5. Screenshot atau output dari debug

---

## Additional Resources

- **Playwright Docs:** https://playwright.dev/python/
- **Toggle Website:** https://toggle.org/airdrop
- **Python Docs:** https://docs.python.org/3/

---

**Tips:**
- Always check `bot_toggle.log` first
- Use debug mode (headless=False) to see what's happening
- Start with low thread count, increase gradually
- Monitor system resources

Good luck! 🚀
