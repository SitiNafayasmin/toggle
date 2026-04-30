"""
Toggle VPN Airdrop Code Automation Bot
Mengclaim code dari https://toggle.org/airdrop dengan multi-threading support
"""

import asyncio
import csv
import os
from datetime import datetime
from pathlib import Path
from typing import Optional, List
import logging

from playwright.async_api import async_playwright, Page, Browser

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot_toggle.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class ToggleCodeClaimer:
    """Main class untuk claim toggle codes"""
    
    def __init__(self, output_file: str = "toggle_codes.csv", headless: bool = True):
        self.output_file = output_file
        self.headless = headless
        self.url = "https://toggle.org/airdrop"
        self.codes: List[str] = []
        
        # Initialize CSV jika belum ada
        self._init_csv()
    
    def _init_csv(self):
        """Initialize CSV file dengan header - Pure code only"""
        if not Path(self.output_file).exists():
            with open(self.output_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Code'])  # Pure code only
            logger.info(f"Created new CSV file: {self.output_file}")
    
    def _save_code(self, code: str) -> None:
        """Save pure code ke CSV"""
        try:
            with open(self.output_file, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([code])  # Pure code only
            self.codes.append(code)
            logger.info(f"Code saved: {code}")
        except Exception as e:
            logger.error(f"Error saving code: {e}")
    
    async def claim_code(self, browser: Browser, thread_id: int) -> Optional[str]:
        """
        Claim satu code dari toggle.org/airdrop
        
        Workflow:
        1. Open page
        2. Click "Generate my code" button
        3. Wait 7 seconds
        4. Extract code
        5. Return code
        """
        page = None
        try:
            # Open page
            page = await browser.new_page()
            await page.goto(self.url, wait_until="networkidle", timeout=30000)
            logger.info(f"[Thread {thread_id}] Page loaded")
            
            # Click "Generate my code" button
            button_selector = 'button:has-text("Generate my code")'
            try:
                await page.click(button_selector, timeout=10000)
                logger.info(f"[Thread {thread_id}] Generate button clicked")
            except:
                # Try alternative selectors
                try:
                    await page.click('button:has-text("Generate")', timeout=10000)
                except:
                    await page.click('[class*="generate"]', timeout=10000)
                logger.info(f"[Thread {thread_id}] Generate button clicked (alternative selector)")
            
            # Wait 7 seconds for code generation
            await asyncio.sleep(7)
            logger.info(f"[Thread {thread_id}] Waited 7 seconds")
            
            # Extract code from page
            code = await self._extract_code(page, thread_id)
            
            if code:
                logger.info(f"[Thread {thread_id}] Code extracted: {code}")
                return code
            else:
                logger.warning(f"[Thread {thread_id}] Could not extract code")
                return None
                
        except Exception as e:
            logger.error(f"[Thread {thread_id}] Error during claim: {e}")
            return None
        finally:
            if page:
                try:
                    await page.close()
                except:
                    pass
    
    async def _extract_code(self, page: Page, thread_id: int) -> Optional[str]:
        """Extract code dari page"""
        try:
            # Try various selectors to find the code
            selectors = [
                ".text-sm.font-mono",      # Original
                "span:contains('·')",      # Contains separator
                "p:contains('·')",         # Paragraph with separator
                "[class*='code']",         # Any class with "code"
                "div.font-mono",           # Mono font div
            ]
            
            for selector in selectors:
                try:
                    code = await page.locator(selector).first.text_content()
                    if code and '·' in code:  # Code format has dots
                        return code.strip()
                except:
                    continue
            
            # If selectors fail, try getting all text
            content = await page.content()
            if '·' in content:
                logger.debug(f"[Thread {thread_id}] Found code markers in page content")
            
            return None
        except Exception as e:
            logger.error(f"[Thread {thread_id}] Error extracting code: {e}")
            return None
    
    async def _claim_with_fresh_browser(self, playwright, thread_id: int) -> Optional[str]:
        """
        Claim code dengan fresh browser instance
        Browser dibuat baru untuk setiap claim (anti-detection)
        """
        browser = None
        try:
            # Create fresh browser instance untuk setiap claim
            browser = await playwright.chromium.launch(headless=self.headless)
            result = await self.claim_code(browser, thread_id)
            return result
        except Exception as e:
            logger.error(f"[Thread {thread_id}] Error with fresh browser: {e}")
            return None
        finally:
            if browser:
                try:
                    await browser.close()
                except:
                    pass
    
    async def run_multi_thread(self, num_threads: int = 3, total_codes: int = 10):
        """
        Jalankan bot dengan multi-threading
        Setiap thread membuat browser baru untuk setiap claim (fresh instance)
        
        Args:
            num_threads: Jumlah threads concurrent
            total_codes: Total codes yang ingin di-claim
        """
        logger.info(f"Starting bot with {num_threads} threads to claim {total_codes} codes")
        logger.info("Each claim uses a fresh browser instance (anti-detection)")
        
        async with async_playwright() as p:
            try:
                # Buat list untuk tracking progress
                tasks = []
                claimed_count = 0
                thread_id = 1
                
                # Process codes dalam batches
                while claimed_count < total_codes:
                    # Create tasks untuk thread pool
                    batch_size = min(num_threads, total_codes - claimed_count)
                    
                    for i in range(batch_size):
                        task = asyncio.create_task(
                            self._claim_with_fresh_browser(p, thread_id)
                        )
                        tasks.append(task)
                        thread_id += 1
                    
                    # Wait untuk tasks selesai
                    done, _ = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
                    
                    # Process results
                    for task in done:
                        code = await task
                        if code:
                            self._save_code(code)
                            claimed_count += 1
                            logger.info(f"Progress: {claimed_count}/{total_codes} codes claimed")
                        tasks.remove(task)
                
                logger.info(f"\nCompleted! Total codes claimed: {len(self.codes)}")
                logger.info(f"Pure codes saved to: {self.output_file}")
            
            except Exception as e:
                logger.error(f"Error in run_multi_thread: {e}")


if __name__ == "__main__":
    # Jalankan bot
    print("""
    ===============================================
       Toggle VPN Airdrop Code Bot [BOT]
    ===============================================
    """)
    
    # Setting konfigurasi
    num_threads = 3  # Bisa diubah sesuai kebutuhan
    total_codes = 10  # Bisa diubah sesuai kebutuhan
    headless = True  # Set False untuk melihat browser
    
    bot = ToggleCodeClaimer(headless=headless)
    asyncio.run(bot.run_multi_thread(num_threads=num_threads, total_codes=total_codes))
