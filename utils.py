"""
Utility functions untuk Toggle Bot
"""

import csv
import os
from pathlib import Path
from datetime import datetime
import json
from typing import List, Dict


class CodeManager:
    """Manager untuk handle code operations"""
    
    @staticmethod
    def read_codes(filename: str = "toggle_codes.csv") -> List[Dict]:
        """Read semua codes dari CSV"""
        codes = []
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    codes.append(row)
            return codes
        except FileNotFoundError:
            return []
    
    @staticmethod
    def get_unique_codes(filename: str = "toggle_codes.csv") -> List[str]:
        """Get unique codes"""
        codes = CodeManager.read_codes(filename)
        unique = list(set([c['Code'] for c in codes]))
        return unique
    
    @staticmethod
    def export_to_json(csv_file: str = "toggle_codes.csv", json_file: str = "toggle_codes.json"):
        """Export CSV ke JSON"""
        codes = CodeManager.read_codes(csv_file)
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(codes, f, indent=2, ensure_ascii=False)
        print(f"Exported to {json_file}")
    
    @staticmethod
    def print_stats(filename: str = "toggle_codes.csv"):
        """Print statistics"""
        codes = CodeManager.read_codes(filename)
        
        print("\n" + "="*50)
        print("CODE STATISTICS")
        print("="*50)
        print(f"Total codes: {len(codes)}")
        print(f"Unique codes: {len(set([c.get('Code') for c in codes if c]))}")
        print("="*50 + "\n")
    
    @staticmethod
    def clean_duplicates(filename: str = "toggle_codes.csv") -> int:
        """Remove duplicate codes, keep yang terbaru"""
        codes = CodeManager.read_codes(filename)
        seen = {}
        unique_codes = []
        
        for code in reversed(codes):  # dari yang terbaru
            if code['Code'] not in seen:
                seen[code['Code']] = True
                unique_codes.append(code)
        
        unique_codes.reverse()  # balik ke urutan original
        
        # Overwrite file
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=codes[0].keys())
            writer.writeheader()
            writer.writerows(unique_codes)
        
        removed = len(codes) - len(unique_codes)
        print(f"Removed {removed} duplicate codes")
        return removed


class WebsiteAnalyzer:
    """Tools untuk analyze website structure (debug)"""
    
    @staticmethod
    async def get_page_structure(url: str):
        """Analyze struktur page untuk debugging"""
        from playwright.async_api import async_playwright
        
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            
            await page.goto(url)
            
            # Get all buttons
            buttons = await page.query_selector_all("button")
            print(f"Found {len(buttons)} buttons:")
            for i, button in enumerate(buttons):
                text = await button.text_content()
                cls = await button.get_attribute("class")
                print(f"  {i}: {text.strip()} (class: {cls})")
            
            # Get code-like elements
            print("\nSearching for code elements:")
            elements = await page.query_selector_all("*")
            for elem in elements[:20]:
                text = await elem.text_content()
                if text and any(char.isdigit() for char in text):
                    print(f"  - {text[:50]}")
            
            await browser.close()


def print_help():
    """Print help message"""
    help_text = """
    ╔════════════════════════════════════════════════════════════╗
    ║          Toggle VPN Airdrop Bot - Panduan Penggunaan       ║
    ╚════════════════════════════════════════════════════════════╝
    
    📌 CARA MENGGUNAKAN:
    
    1. INSTALL DEPENDENCIES
       $ pip install -r requirements.txt
       $ playwright install chromium
    
    2. JALANKAN BOT
       $ python bot_toggle.py           # Default settings
       $ python advanced_bot.py          # Dengan anti-detection
    
    3. KONFIGURASI
       Edit konfigurasi di bagian bawah file:
       - num_threads: Jumlah browser concurrent
       - total_codes: Total codes yang ingin di-claim
       - headless: True/False
    
    4. CEK HASIL
       Buka file "toggle_codes.csv" atau "toggle_codes_advanced.csv"
    
    ⚙️  KONFIGURASI LANJUTAN:
    
    - Jika website structure berubah: Update selector di code
    - Jika butuh proxy: Tambah parameter "use_proxy" di bot
    - Jika butuh jitter: Gunakan advanced_bot.py
    - Untuk debugging: Set headless=False
    
    💡 TIPS:
    
    - Optimal threads: 3-5 (tergantung PC spec)
    - Headless mode lebih cepat
    - Advanced bot lebih aman (anti-detection)
    - Cek log file untuk troubleshooting
    
    🔧 UTILITY COMMANDS:
    
    $ python -c "from utils import CodeManager; CodeManager.print_stats()"
    $ python -c "from utils import CodeManager; CodeManager.clean_duplicates()"
    $ python -c "from utils import CodeManager; CodeManager.export_to_json()"
    
    """
    print(help_text)


if __name__ == "__main__":
    print_help()
