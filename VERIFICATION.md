# ✅ VERIFICATION & TESTING GUIDE

Panduan untuk verifikasi bahwa semua files terinstall dengan benar dan testing bot.

---

## 📋 File Verification Checklist

Pastikan semua 15 files ada:

### Core Scripts (3 files)
- [ ] `bot_toggle.py` (280+ lines)
- [ ] `advanced_bot.py` (350+ lines)
- [ ] `dashboard.py` (200+ lines)

### Configuration & Utils (4 files)
- [ ] `config.py`
- [ ] `utils.py` (200+ lines)
- [ ] `requirements.txt`
- [ ] `launcher.bat`

### Setup Scripts (2 files)
- [ ] `setup.bat` (Windows)
- [ ] `setup.sh` (Linux/Mac)

### Documentation (6 files)
- [ ] `README.md`
- [ ] `QUICKSTART.md`
- [ ] `EXAMPLES.md`
- [ ] `TROUBLESHOOTING.md`
- [ ] `INDEX.md`
- [ ] `SETUP_COMPLETE.md`

### Verification
- [ ] This file: `VERIFICATION.md`

**Total: 15 files** ✅

---

## 🔧 Installation Verification

### Step 1: Verify Python
```bash
python --version
# Should show: Python 3.8+
```

### Step 2: Verify pip
```bash
pip --version
# Should show version number
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
# Should show success
```

### Step 4: Verify Playwright
```bash
playwright install chromium
# Should download browser
```

### Step 5: Verify Python Modules
```bash
python -c "import playwright; import csv; import asyncio; print('✓ All modules OK')"
# Should show: ✓ All modules OK
```

---

## 🧪 Testing Phases

### Phase 1: Quick Test (5 minutes)

**Purpose:** Verify bot can start and basic flow works

**Steps:**
```bash
# 1. Edit bot_toggle.py, change:
#    num_threads = 1
#    total_codes = 1
#    headless = False   (IMPORTANT - see browser)

# 2. Run bot
python bot_toggle.py

# 3. Check output
#    - Should see browser open
#    - Should see "Clicking Generate my code"
#    - Should wait 7 seconds
#    - Should extract code
#    - Should save to toggle_codes.csv
```

**Expected Output:**
```
2024-01-15 10:30:45 - __main__ - INFO - Starting bot with 1 threads to claim 1 codes
2024-01-15 10:30:46 - __main__ - INFO - [Thread 1] Opening page...
2024-01-15 10:30:48 - __main__ - INFO - [Thread 1] Page loaded
2024-01-15 10:30:48 - __main__ - INFO - [Thread 1] Clicking 'Generate my code' button...
2024-01-15 10:30:54 - __main__ - INFO - [Thread 1] ✓ Code saved: 2215 · 2572 · 5457 · 1071
```

**Success Criteria:**
- ✅ Browser opens
- ✅ Button clicked
- ✅ 7 second wait
- ✅ Code extracted
- ✅ CSV file created/updated
- ✅ No errors in log

---

### Phase 2: Multi-Threading Test (10 minutes)

**Purpose:** Verify multi-threading works correctly

**Steps:**
```bash
# 1. Edit bot_toggle.py, change:
#    num_threads = 3
#    total_codes = 5
#    headless = True   (faster)

# 2. Run bot
python bot_toggle.py

# 3. Monitor
#    - Should see "[Thread 1]", "[Thread 2]", "[Thread 3]"
#    - Should see concurrent execution
#    - Should be faster than single thread
```

**Expected Output:**
```
[Thread 1] Opening page...
[Thread 2] Opening page...
[Thread 3] Opening page...
[Thread 1] ✓ Code saved: ...
[Thread 2] ✓ Code saved: ...
[Thread 3] ✓ Code saved: ...
```

**Success Criteria:**
- ✅ Multiple threads running simultaneously
- ✅ No thread conflicts
- ✅ 5 codes saved
- ✅ Faster than Phase 1

---

### Phase 3: Data Validation Test (5 minutes)

**Purpose:** Verify output data is correct

**Steps:**
```bash
# 1. Open toggle_codes.csv
#    - Should have header row
#    - Should have 5-6 data rows (from Phase 1 + 2)
#    - Format: No, Code, Timestamp, Status

# 2. Check CSV content
cat toggle_codes.csv
# or open in Excel/Google Sheets

# 3. Run statistics
python -c "from utils import CodeManager; CodeManager.print_stats()"

# 4. Expected output
#    Total codes: 6
#    Unique codes: 6 (or less if duplicates)
#    Success rate: 100%
```

**Expected CSV Format:**
```
No,Code,Timestamp,Status
1,2215 · 2572 · 5457 · 1071,2024-01-15 10:30:45,SUCCESS
2,1234 · 5678 · 9012 · 3456,2024-01-15 10:31:52,SUCCESS
3,4567 · 8901 · 2345 · 6789,2024-01-15 10:32:58,SUCCESS
...
```

**Success Criteria:**
- ✅ CSV file exists
- ✅ Correct format
- ✅ All rows have status SUCCESS
- ✅ No duplicate codes

---

### Phase 4: Dashboard Test (5 minutes)

**Purpose:** Verify monitoring dashboard works

**Steps:**
```bash
# 1. In a new terminal, run:
python dashboard.py live 5

# 2. Dashboard should show
#    - Total codes
#    - Success rate
#    - Last 5 codes
#    - Last updated time

# 3. Press Ctrl+C to stop
```

**Expected Output:**
```
╔════════════════════════════════════════════════════════╗
║      Toggle VPN Airdrop Bot - Live Dashboard           ║
╚════════════════════════════════════════════════════════╝

📊 STATISTICS:
├─ Total Codes:        6
├─ ✓ Success:          6
├─ ✗ Failed:           0
├─ Success Rate:       100.0%
...
```

**Success Criteria:**
- ✅ Dashboard displays correctly
- ✅ Shows accurate statistics
- ✅ Auto-refreshes every 5 seconds
- ✅ Can stop with Ctrl+C

---

### Phase 5: Production Test (20-30 minutes)

**Purpose:** Verify bot works at scale

**Steps:**
```bash
# 1. Edit bot_toggle.py:
#    num_threads = 5
#    total_codes = 50
#    headless = True

# 2. Optional: Open new terminal for dashboard
python dashboard.py live 5

# 3. In main terminal, run bot
python bot_toggle.py

# 4. Monitor:
#    - Progress in dashboard
#    - Log file for errors
#    - CPU/RAM usage
```

**Expected Output:**
```
Starting bot with 5 threads to claim 50 codes
Progress: 1/50 codes claimed
Progress: 2/50 codes claimed
...
Progress: 50/50 codes claimed

✓ Completed! Total codes claimed: 50
Codes saved to: toggle_codes.csv
```

**Success Criteria:**
- ✅ 50 codes collected
- ✅ No major errors
- ✅ Reasonable time (5-10 minutes)
- ✅ CSV file has all 50 codes
- ✅ No memory leaks

---

## 🔍 Detailed Test Cases

### Test 1: Code Extraction
```bash
# Purpose: Verify code is correctly extracted

python -c "
from bot_toggle import ToggleCodeClaimer
import asyncio

bot = ToggleCodeClaimer()
asyncio.run(bot.run_multi_thread(1, 1))

# Check output
import csv
with open('toggle_codes.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f'Code: {row[\"Code\"]}')
        # Should print: Code: XXXX · XXXX · XXXX · XXXX
"
```

### Test 2: CSV Export
```bash
# Purpose: Verify CSV is correctly formatted

python -c "
import csv
with open('toggle_codes.csv') as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    print(f'Total rows: {len(rows)}')
    for row in rows[:3]:
        print(f'  - {row}')
"
```

### Test 3: Duplicate Detection
```bash
# Purpose: Verify duplicates are detected

python -c "
from utils import CodeManager
unique = CodeManager.get_unique_codes()
print(f'Total codes: {len(CodeManager.read_codes())}')
print(f'Unique codes: {len(unique)}')
print(f'Duplicates: {len(CodeManager.read_codes()) - len(unique)}')
"
```

### Test 4: Dashboard Refresh
```bash
# Purpose: Verify dashboard auto-refresh works

python dashboard.py live 3
# Should refresh every 3 seconds
```

### Test 5: Error Handling
```bash
# Purpose: Verify error handling

# Edit bot_toggle.py:
# Change URL to invalid: "https://invalid-url-12345.com"
# Run bot
python bot_toggle.py
# Should handle gracefully and log error
```

---

## 📊 Test Report Template

Gunakan template ini untuk report hasil testing:

```markdown
# Test Report - Toggle Bot

**Date:** [Date]
**Tester:** [Name]
**System:** [OS, Python version, etc.]

## System Requirements
- [ ] Python 3.8+ installed
- [ ] pip available
- [ ] 4GB+ RAM
- [ ] Internet connection

## Installation
- [ ] All 15 files present
- [ ] requirements.txt dependencies installed
- [ ] Playwright installed
- [ ] No import errors

## Phase 1: Quick Test
- [ ] Browser opens
- [ ] Button clicked
- [ ] Code extracted
- [ ] CSV created

## Phase 2: Multi-Threading
- [ ] Multiple threads work
- [ ] Concurrent execution
- [ ] No conflicts
- [ ] Faster than Phase 1

## Phase 3: Data Validation
- [ ] CSV format correct
- [ ] All rows with SUCCESS
- [ ] No obvious duplicates
- [ ] Statistics accurate

## Phase 4: Dashboard
- [ ] Dashboard displays
- [ ] Statistics correct
- [ ] Auto-refresh works
- [ ] Can stop cleanly

## Phase 5: Production
- [ ] 50+ codes collected
- [ ] Reasonable time
- [ ] No major errors
- [ ] Stable throughout

## Issues Found
(List any issues)

## Recommendations
(Any improvements)

## Overall Status
[ ] PASS - Ready for use
[ ] CONDITIONAL PASS - Works with notes
[ ] FAIL - Not ready
```

---

## ⚡ Quick Verification Commands

```bash
# 1. Check all files exist
dir  # Windows
ls -la  # Linux/Mac

# 2. Verify imports work
python -c "from bot_toggle import ToggleCodeClaimer; print('✓')"
python -c "from advanced_bot import AdvancedToggleBot; print('✓')"
python -c "from utils import CodeManager; print('✓')"

# 3. Test CSV operations
python -c "from utils import CodeManager; CodeManager.print_stats()"

# 4. Start bot (quick test)
# Edit bot_toggle.py: num_threads=1, total_codes=1, headless=False
python bot_toggle.py

# 5. Check output
cat toggle_codes.csv
```

---

## 🎯 Success Criteria

Bot is ready when:

✅ **Installation**
- All 15 files present
- Dependencies installed
- No import errors

✅ **Functionality**
- Bot can extract codes
- Multi-threading works
- CSV output correct
- Dashboard displays

✅ **Stability**
- No crashes on repeated runs
- Handles errors gracefully
- Logs are informative
- Memory usage reasonable

✅ **Performance**
- Codes extracted in expected time
- Multi-threading provides speed boost
- Headless mode faster than visual
- Can run 50+ codes without issues

---

## 📞 Troubleshooting During Testing

| Issue | Solution |
|-------|----------|
| Import error | Run: `pip install -r requirements.txt` |
| Browser not found | Run: `playwright install chromium` |
| Timeout | Reduce threads or check internet |
| CSV not created | Check write permissions |
| Dashboard not showing | Run in new terminal |
| Code not extracted | See TROUBLESHOOTING.md |

---

## ✅ Final Checklist

Before considering setup complete:

- [ ] All 15 files present
- [ ] Python 3.8+ installed
- [ ] Dependencies installed
- [ ] Phase 1 test passed
- [ ] Phase 2 test passed
- [ ] Phase 3 test passed
- [ ] Phase 4 test passed
- [ ] bot_toggle.log created
- [ ] toggle_codes.csv created
- [ ] No critical errors

---

## 🎉 Ready!

When all tests pass, you're ready to:
```bash
python bot_toggle.py
```

**Good luck! 🚀**

---

**Next:** 
- Run Phase 1 test
- Check QUICKSTART.md
- Read README.md for advanced features
