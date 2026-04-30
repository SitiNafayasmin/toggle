"""
Advanced Toggle Bot dengan fitur tambahan:
- Proxy support
- User-agent rotation
- Jitter/delay untuk menghindari detection
- Screenshot on error
"""

import asyncio
import csv
import logging
import random
import re
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Set

from playwright.async_api import Browser, Page, async_playwright

from config import (
    AIRDROP_URL,
    BROWSER_TIMEOUT,
    CODE_GENERATION_WAIT_TIME,
    HEADLESS,
    LOG_LEVEL,
    MAX_RETRIES,
    NUM_THREADS,
    OUTPUT_FILE,
    RETRY_DELAY,
    TOTAL_CODES,
)

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL.upper(), logging.INFO),
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("advanced_bot.log"),
        logging.StreamHandler(),
    ],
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
        output_file: str = OUTPUT_FILE,
        headless: bool = HEADLESS,
        use_proxy: Optional[str] = None,
        screenshot_on_error: bool = True,
        min_delay: float = 1,
        max_delay: float = 3,
        url: str = AIRDROP_URL,
        browser_timeout: int = BROWSER_TIMEOUT,
        code_wait_time: int = CODE_GENERATION_WAIT_TIME,
        max_retries: int = MAX_RETRIES,
        retry_delay: int = RETRY_DELAY,
    ):
        self.output_file = output_file
        self.headless = headless
        self.proxy = use_proxy
        self.screenshot_on_error = screenshot_on_error
        self.min_delay = min_delay
        self.max_delay = max_delay
        self.url = url
        self.browser_timeout = browser_timeout
        self.code_wait_time = code_wait_time
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.codes: List[str] = []
        self.saved_codes: Set[str] = set()
        self._state_lock: Optional[asyncio.Lock] = None
        self._claimed_count = 0

        self.stats = {
            "success": 0,
            "failed": 0,
            "total_time": 0.0,
            "errors": [],
        }

        self._init_csv()
        self._load_existing_codes()

    def _init_csv(self):
        if not Path(self.output_file).exists():
            with open(self.output_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Code"])
            logger.info(f"Created CSV: {self.output_file}")

    def _load_existing_codes(self) -> None:
        if not Path(self.output_file).exists():
            return

        try:
            with open(self.output_file, "r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    code = (row.get("Code") or "").strip()
                    if code:
                        self.saved_codes.add(code)
        except Exception as e:
            logger.warning(f"Could not load existing codes: {e}")

    def _save_code(self, code: str) -> bool:
        normalized = code.strip()
        if not normalized or normalized in self.saved_codes:
            return False

        try:
            with open(self.output_file, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([normalized])

            self.codes.append(normalized)
            self.saved_codes.add(normalized)
            self.stats["success"] += 1
            logger.info(f"Code saved: {normalized}")
            return True
        except Exception as e:
            logger.error(f"Error saving code: {e}")
            self.stats["failed"] += 1
            self.stats["errors"].append(str(e))
            return False

    def _random_delay(self) -> float:
        return random.uniform(self.min_delay, self.max_delay)

    def _get_random_user_agent(self) -> str:
        return random.choice(self.USER_AGENTS)

    async def _take_screenshot(self, page: Page, thread_id: int, error_type: str):
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"error_screenshot_thread{thread_id}_{timestamp}_{error_type}.png"
            await page.screenshot(path=screenshot_path)
            logger.warning(f"[Thread {thread_id}] Screenshot saved: {screenshot_path}")
        except Exception as e:
            logger.error(f"[Thread {thread_id}] Failed to save screenshot: {e}")

    async def _click_generate_button(self, page: Page, thread_id: int) -> None:
        selectors = [
            'button:has-text("Generate my code")',
            'button:has-text("Generate")',
            '[class*="generate"]',
        ]

        last_error: Optional[Exception] = None
        for selector in selectors:
            locator = page.locator(selector).first
            try:
                await locator.wait_for(state="visible", timeout=10000)
                await locator.click(timeout=10000)
                logger.info(f"[Thread {thread_id}] Clicking 'Generate my code'...")
                return
            except Exception as e:
                last_error = e

        raise RuntimeError(f"Generate button not found: {last_error}")

    async def _extract_code(self, page: Page, thread_id: int) -> Optional[str]:
        try:
            visible_text = await page.locator("body").inner_text(timeout=5000)
        except Exception:
            visible_text = ""

        try:
            content = await page.content()
        except Exception:
            content = ""

        text_sources = [visible_text, content]
        patterns = [
            re.compile(r"\b[A-Z0-9]{2,}(?:\s*[·\-]\s*[A-Z0-9]{2,}){2,}\b", re.IGNORECASE),
            re.compile(r"\b[A-Z0-9]{6,}(?:\s+[A-Z0-9]{6,})+\b", re.IGNORECASE),
        ]

        for source in text_sources:
            if not source:
                continue

            for pattern in patterns:
                match = pattern.search(source)
                if match:
                    return re.sub(r"\s*·\s*", " · ", match.group(0)).strip()

            for line in source.splitlines():
                cleaned = re.sub(r"\s+", " ", line).strip()
                if "·" in cleaned and len(cleaned) >= 8:
                    return re.sub(r"\s*·\s*", " · ", cleaned)

        logger.debug(f"[Thread {thread_id}] Code extraction failed")
        return None

    async def claim_code(self, browser: Browser, thread_id: int) -> Optional[str]:
        page = None
        start_time = datetime.now()

        for attempt in range(1, self.max_retries + 1):
            try:
                page = await browser.new_page(
                    user_agent=self._get_random_user_agent(),
                    viewport={"width": 1920, "height": 1080},
                )

                await asyncio.sleep(self._random_delay())

                logger.info(f"[Thread {thread_id}] Opening page...")
                await page.goto(self.url, wait_until="domcontentloaded", timeout=self.browser_timeout)
                await page.wait_for_load_state("load", timeout=self.browser_timeout)

                await asyncio.sleep(self._random_delay())

                await self._click_generate_button(page, thread_id)
                await asyncio.sleep(self.code_wait_time)

                try:
                    await page.wait_for_selector("text=Your code is ready", timeout=15000)
                except Exception:
                    pass

                code_text = await self._extract_code(page, thread_id)
                if code_text:
                    duration = (datetime.now() - start_time).total_seconds()
                    logger.info(f"[Thread {thread_id}] Code found: {code_text}")
                    self.stats["total_time"] += duration
                    self._save_code(code_text)
                    return code_text

                logger.warning(f"[Thread {thread_id}] Code extraction failed (attempt {attempt})")

            except asyncio.TimeoutError:
                logger.error(f"[Thread {thread_id}] Timeout error (attempt {attempt})")
                self.stats["failed"] += 1
                self.stats["errors"].append(f"Thread {thread_id}: timeout")
                if page and self.screenshot_on_error:
                    await self._take_screenshot(page, thread_id, "timeout")

            except Exception as e:
                logger.error(f"[Thread {thread_id}] Error: {str(e)}")
                self.stats["failed"] += 1
                self.stats["errors"].append(f"Thread {thread_id}: {str(e)}")
                if page and self.screenshot_on_error:
                    await self._take_screenshot(page, thread_id, "general_error")

            finally:
                if page:
                    try:
                        await page.close()
                    except Exception:
                        pass

            if attempt < self.max_retries:
                await asyncio.sleep(self.retry_delay)

        return None

    async def _worker(self, playwright, worker_id: int, total_codes: int) -> None:
        browser = None
        launch_args = {"headless": self.headless}
        if self.proxy:
            launch_args["proxy"] = {"server": self.proxy}

        try:
            browser = await playwright.chromium.launch(**launch_args)
            while True:
                async with self._state_lock:
                    if self._claimed_count >= total_codes:
                        return

                code = await self.claim_code(browser, worker_id)
                if not code:
                    await asyncio.sleep(self.retry_delay)
                    continue

                async with self._state_lock:
                    if self._claimed_count >= total_codes:
                        return

                    if code in self.saved_codes:
                        logger.info(f"[Thread {worker_id}] Duplicate code skipped")
                        continue

                    if self._save_code(code):
                        self._claimed_count += 1
                        logger.info(
                            f"[Thread {worker_id}] Progress: {self._claimed_count}/{total_codes} codes claimed"
                        )
        finally:
            if browser:
                try:
                    await browser.close()
                except Exception:
                    pass

    def _print_stats(self):
        logger.info("=" * 50)
        logger.info("ADVANCED BOT STATS")
        logger.info("=" * 50)
        logger.info(f"Success: {self.stats['success']}")
        logger.info(f"Failed: {self.stats['failed']}")
        logger.info(f"Total time: {self.stats['total_time']:.2f}s")
        logger.info(f"Output file: {self.output_file}")
        logger.info("=" * 50 + "\n")

    async def run_multi_thread(self, num_threads: int = NUM_THREADS, total_codes: int = TOTAL_CODES):
        logger.info(f"Starting advanced bot: {num_threads} workers, {total_codes} codes")
        logger.info(f"Proxy: {'Yes' if self.proxy else 'No'}")
        logger.info(f"Headless: {self.headless}")
        logger.info("Using domcontentloaded instead of networkidle to avoid timeout on long-polling pages")

        self._state_lock = asyncio.Lock()
        self._claimed_count = len(self.saved_codes)

        async with async_playwright() as playwright:
            workers = [
                asyncio.create_task(self._worker(playwright, worker_id, total_codes))
                for worker_id in range(1, num_threads + 1)
            ]

            try:
                await asyncio.gather(*workers)
            except Exception as e:
                logger.error(f"Error: {e}")
            finally:
                for worker in workers:
                    if not worker.done():
                        worker.cancel()

        self._print_stats()

    def run(self, num_threads: int = NUM_THREADS, total_codes: int = TOTAL_CODES):
        """Entry point"""
        try:
            asyncio.run(self.run_multi_thread(num_threads, total_codes))
        except KeyboardInterrupt:
            logger.info("Bot stopped by user")
            self._print_stats()
        except Exception as e:
            logger.error(f"Fatal error: {e}")


if __name__ == "__main__":
    print(
        """
    ===============================================
       Advanced Toggle Bot [BOT]
       - Multi-threading
       - Anti-detection
       - Error screenshot
    ===============================================
    """
    )

    bot = AdvancedToggleBot(
        output_file="toggle_codes_advanced.csv",
        headless=True,
        use_proxy=None,
        screenshot_on_error=True,
        min_delay=1,
        max_delay=3,
    )

    asyncio.run(bot.run_multi_thread(num_threads=4, total_codes=20))