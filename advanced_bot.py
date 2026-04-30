"""
Advanced Toggle Bot dengan fitur tambahan:
- Proxy support
- User-agent rotation
- Jitter/delay untuk menghindari detection
- Screenshot on error
- Database support
"""

import asyncio
import csv
import os
import random
import logging
from datetime import datetime
from pathlib import Path
from typing import Optional, List
import json

from playwright.async_api import async_playwright, Page, Browser

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('advanced_bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class AdvancedToggleBot:
    """Advanced bot dengan fitur anti-detection dan monitoring"""
    
    USER_AGENTS = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36",
    ]
    
    def __init__(
        self,
        output_file: str = "toggle_codes.csv",
        headless: bool = True,
        use_proxy: Optional[str] = None,
        screenshot_on_error: bool = True,
        min_delay: float = 1,
        max_delay: float = 3
    ):
        self.output_file = output_file
        self.headless = headless
        self.proxy = use_proxy
        self.screenshot_on_error = screenshot_on_error
        self.min_delay = min_delay
        self.max_delay = max_delay
        self.url = "https://toggle.org/airdrop"
        self.stats = {
            "success": 0,
            "failed": 0,
            "total_time": 0,
            "errors": []
        }
        
        self._init_csv()
    
    def _init_csv(self):
        """Initialize CSV file - Pure code only"""
        if not Path(self.output_file).exists():
            with open(self.output_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Code'])  # Pure code only
            logger.info(f"Created CSV: {self.output_file}")
    
    def _random_delay(self):
        """Random delay untuk menghindari detection"""
        delay = random.uniform(self.min_delay, self.max_delay)
        return delay
    
    def _get_random_user_agent(self) -> str:
        """Get random user agent"""
        return random.choice(self.USER_AGENTS)
    
    async def _save_code(self, code: str, thread_id: int, duration: float, status: str = "SUCCESS"):
        """Save pure code ke CSV"""
        try:
            with open(self.output_file, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([code])  # Pure code only
            
            self.stats["success"] += 1
            logger.info(f"[Thread {thread_id}] ✓ Code saved: {code} ({duration:.2f}s)")
        
        except Exception as e:
            logger.error(f"[Thread {thread_id}] Error saving: {e}")
            self.stats["failed"] += 1
            self.stats["errors"].append(str(e))
    
    async def _take_screenshot(self, page: Page, thread_id: int, error_type: str):
        """Take screenshot on error"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"error_screenshot_thread{thread_id}_{timestamp}.png"
            await page.screenshot(path=screenshot_path)
            logger.warning(f"[Thread {thread_id}] Screenshot saved: {screenshot_path}")
        except Exception as e:
            logger.error(f"[Thread {thread_id}] Failed to save screenshot: {e}")
    
    async def claim_code(self, browser: Browser, thread_id: int) -> Optional[str]:
        """Claim code dengan anti-detection measures"""
        page = None
        start_time = datetime.now()
        
        try:
            # Create page dengan custom user agent
            page = await browser.new_page(
                user_agent=self._get_random_user_agent(),
                viewport={"width": 1920, "height": 1080}
            )
            
            # Random delay sebelum start
            await asyncio.sleep(self._random_delay())
            
            logger.info(f"[Thread {thread_id}] Opening page...")
            await page.goto(self.url, wait_until="networkidle", timeout=30000)
            
            # Random delay setelah page load
            await asyncio.sleep(self._random_delay())
            
            logger.info(f"[Thread {thread_id}] Clicking 'Generate my code'...")
            await page.click("button:has-text('Generate my code')", timeout=10000)
            
            logger.info(f"[Thread {thread_id}] Waiting for code generation...")
            await asyncio.sleep(7)  # Tunggu code di-generate
            
            # Extract code
            logger.info(f"[Thread {thread_id}] Extracting code...")
            
            try:
                await page.wait_for_selector("text=Your code is ready", timeout=15000)
            except:
                if self.screenshot_on_error:
                    await self._take_screenshot(page, thread_id, "code_not_ready")
            
            # Try multiple selectors
            code_text = None
            selectors = [
                ".text-sm.font-mono",
                "[class*='code']",
                "p:has-text('·')",
                "text=/[0-9]{4}.*[0-9]{4}.*[0-9]{4}.*[0-9]{4}/"
            ]
            
            for selector in selectors:
                try:
                    code_element = await page.query_selector(selector)
                    if code_element:
                        code_text = await code_element.text_content()
                        if code_text and len(code_text.strip()) > 10:
                            break
                except:
                    continue
            
            if code_text:
                code = code_text.strip().replace('\n', '')
                duration = (datetime.now() - start_time).total_seconds()
                
                logger.info(f"[Thread {thread_id}] Code found: {code}")
                await self._save_code(code, thread_id, duration)
                
                return code
            else:
                logger.warning(f"[Thread {thread_id}] Code extraction failed")
                if self.screenshot_on_error:
                    await self._take_screenshot(page, thread_id, "extraction_failed")
                return None
        
        except asyncio.TimeoutError:
            logger.error(f"[Thread {thread_id}] Timeout error")
            self.stats["failed"] += 1
            if page and self.screenshot_on_error:
                await self._take_screenshot(page, thread_id, "timeout")
            return None
        
        except Exception as e:
            logger.error(f"[Thread {thread_id}] Error: {str(e)}")
            self.stats["failed"] += 1
            self.stats["errors"].append(f"Thread {thread_id}: {str(e)}")
            if page and self.screenshot_on_error:
                await self._take_screenshot(page, thread_id, "general_error")
            return None
        
        finally:
            if page:
                await page.close()
    
    async def run_multi_thread(self, num_threads: int = 3, total_codes: int = 10):
        """Run dengan multiple threads"""
        logger.info(f"Starting advanced bot: {num_threads} threads, {total_codes} codes")
        logger.info(f"Proxy: {'Yes' if self.proxy else 'No'}")
        logger.info(f"Headless: {self.headless}")
        
        async with async_playwright() as p:
            launch_args = {"headless": self.headless}
            if self.proxy:
                launch_args["proxy"] = {"server": self.proxy}
            
            browser = await p.chromium.launch(**launch_args)
            
            try:
                tasks = []
                claimed_count = 0 - setiap thread membuat fresh browser"""
        logger.info(f"Starting advanced bot: {num_threads} threads, {total_codes} codes")
        logger.info(f"Each claim uses fresh browser (anti-detection)")
        logger.info(f"Proxy: {'Yes' if self.proxy else 'No'}")
        logger.info(f"Headless: {self.headless}")
        
        async with async_playwright() as p:
            try:
                tasks = []
                claimed_count = 0
                thread_id = 1
                
                while claimed_count < total_codes:
                    while len(tasks) < num_threads and claimed_count < total_codes:
                        # Setiap thread membuat fresh browser-nya
                        task = asyncio.create_task(
                            self._claim_with_fresh_browser(p, thread_id)
                        )
                        tasks.append(task)
                        thread_id += 1
                    
                    done, pending = await asyncio.wait(
                        tasks,
                        return_when=asyncio.FIRST_COMPLETED
                    )
                    
                    for task in done:
                        result = await task
                        if result:
                            claimed_count += 1
                        tasks.remove(task)
                
                if tasks:
                    await asyncio.gather(*tasks)
                
                self._print_stats()
            
            except Exception as e:
                logger.error(f"Error: {e}")
    
    async def _claim_with_fresh_browser(self, playwright, thread_id: int) -> Optional[str]:
        """Claim dengan fresh browser instance untuk setiap claim"""
        browser = None
        try:
            # Create fresh browser dengan custom settings
            launch_args = {"headless": self.headless}
            if self.proxy:
                launch_args["proxy"] = {"server": self.proxy}
            
            browser = await playwright.chromium.launch(**launch_args)
            result = await self.claim_code(browser, thread_id)
            return result
        except Exception as e:
            logger.error(f"[Thread {thread_id}] Fresh browser error: {e}")
            return None
        finally:
            if browser:
                try:
                    await browser.close()
                except:
                    passutput_file}")
        logger.info("="*50 + "\n")
    
    def run(self, num_threads: int = 3, total_codes: int = 10):
        """Entry point"""
        try:
            asyncio.run(self.run_multi_thread(num_threads, total_codes))
        except KeyboardInterrupt:
            logger.info("Bot stopped by user")
            self._print_stats()
        except Exception as e:
            logger.error(f"Fatal error: {e}")


if __name__ == "__main__":
    print("""
    ===============================================
       Advanced Toggle Bot [BOT]
       - Multi-threading
       - Anti-detection
       - Error screenshot
    ===============================================
    """)
    
    # Configuration
    bot = AdvancedToggleBot(
        output_file="toggle_codes_advanced.csv",
        headless=True,
        use_proxy=None,  # "http://proxy:port" jika perlu proxy
        screenshot_on_error=True,
        min_delay=1,
        max_delay=3
    )
    
    # Run
    asyncio.run(bot.run_multi_thread(num_threads=4, total_codes=20))
