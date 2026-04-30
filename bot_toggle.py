"""
Toggle VPN Airdrop Code Automation Bot
Mengclaim code dari https://toggle.org/airdrop dengan multi-threading support
"""

import argparse
import asyncio
import csv
import logging
import random
import re
from pathlib import Path
from typing import List, Optional, Set

from playwright.async_api import BrowserContext, Page, async_playwright

from config import (
    AIRDROP_URL,
    BROWSER_TIMEOUT,
    CODE_GENERATION_WAIT_TIME,
    FAILURE_BACKOFF,
    HEADLESS,
    INFINITE_MODE,
    LOG_FILE,
    LOG_LEVEL,
    MAX_RETRIES,
    NUM_THREADS,
    OUTPUT_FILE,
    POST_CLAIM_DELAY,
    RETRY_DELAY,
    TOTAL_CODES,
)

# Setup logging
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL.upper(), logging.INFO),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)


class ToggleCodeClaimer:
    """Main class untuk claim toggle codes"""

    def __init__(
        self,
        output_file: str = OUTPUT_FILE,
        headless: bool = HEADLESS,
        url: str = AIRDROP_URL,
        browser_timeout: int = BROWSER_TIMEOUT,
        code_wait_time: int = CODE_GENERATION_WAIT_TIME,
        max_retries: int = MAX_RETRIES,
        retry_delay: int = RETRY_DELAY,
        post_claim_delay: float = POST_CLAIM_DELAY,
        failure_backoff: float = FAILURE_BACKOFF,
    ):
        self.output_file = output_file
        self.headless = headless
        self.url = url
        self.browser_timeout = browser_timeout
        self.code_wait_time = code_wait_time
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.post_claim_delay = post_claim_delay
        self.failure_backoff = failure_backoff
        self.codes: List[str] = []
        self.saved_codes: Set[str] = set()
        self._state_lock: Optional[asyncio.Lock] = None
        self._claimed_count = 0

        self._init_csv()
        self._load_existing_codes()

    def _init_csv(self):
        """Initialize CSV file dengan header - Pure code only"""
        if not Path(self.output_file).exists():
            with open(self.output_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Code"])
            logger.info(f"Created new CSV file: {self.output_file}")

    def _load_existing_codes(self) -> None:
        """Load kode yang sudah ada supaya tidak duplikat saat rerun."""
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
        """Save pure code ke CSV"""
        normalized = code.strip()
        if not normalized or normalized in self.saved_codes:
            return False

        try:
            with open(self.output_file, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([normalized])
            self.codes.append(normalized)
            self.saved_codes.add(normalized)
            logger.info(f"Code saved: {normalized}")
            return True
        except Exception as e:
            logger.error(f"Error saving code: {e}")
            return False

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
                logger.info(f"[Thread {thread_id}] Generate button clicked")
                return
            except Exception as e:
                last_error = e

        raise RuntimeError(f"Generate button not found: {last_error}")

    async def claim_code(self, context: BrowserContext, thread_id: int) -> Optional[str]:
        """
        Claim satu code dari toggle.org/airdrop

        Workflow:
        1. Open page
        2. Click "Generate my code" button
        3. Wait 7 seconds
        4. Extract code
        5. Return code
        """
        for attempt in range(1, self.max_retries + 1):
            page = None
            try:
                page = await context.new_page()
                await page.goto(self.url, wait_until="domcontentloaded", timeout=self.browser_timeout)
                await page.wait_for_load_state("load", timeout=self.browser_timeout)
                logger.info(f"[Thread {thread_id}] Page loaded (attempt {attempt})")

                await self._click_generate_button(page, thread_id)

                await asyncio.sleep(self.code_wait_time)
                logger.info(f"[Thread {thread_id}] Waited {self.code_wait_time} seconds")

                code = await self._extract_code(page, thread_id)
                if code:
                    logger.info(f"[Thread {thread_id}] Code extracted: {code}")
                    return code

                logger.warning(f"[Thread {thread_id}] Could not extract code (attempt {attempt})")
                if attempt < self.max_retries:
                    await asyncio.sleep(self.failure_backoff)

            except Exception as e:
                logger.error(f"[Thread {thread_id}] Error during claim attempt {attempt}: {e}")
                if attempt < self.max_retries:
                    await asyncio.sleep(self.failure_backoff)
            finally:
                if page:
                    try:
                        await page.close()
                    except Exception:
                        pass

        return None

    async def _extract_code(self, page: Page, thread_id: int) -> Optional[str]:
        """Extract code dari page"""
        container_selectors = [
            'div.title-medium.flex.w-full.items-center.justify-between.pl-2.lg\\:pl-6',
            'div.title-medium.flex.w-full.items-center.justify-between',
            'div:has-text("Copy code")',
        ]

        for selector in container_selectors:
            try:
                container = page.locator(selector).first
                await container.wait_for(state="visible", timeout=5000)
                spans = await container.locator("span").all_text_contents()
                digits = [text.strip() for text in spans if re.fullmatch(r"\d{4}", text.strip())]
                if len(digits) >= 4:
                    return " · ".join(digits[:4])
            except Exception:
                continue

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
            re.compile(r"Copy code\s+((?:\d{4}\s+){3}\d{4})", re.IGNORECASE | re.DOTALL),
            re.compile(r"\b((?:\d{4}\s+){3}\d{4})\b", re.DOTALL),
        ]

        for source in text_sources:
            if not source:
                continue

            for pattern in patterns:
                match = pattern.search(source)
                if match:
                    code_text = match.group(1) if match.lastindex else match.group(0)
                    return re.sub(r"\s+", " · ", code_text.strip())

            for line in source.splitlines():
                cleaned = re.sub(r"\s+", " ", line).strip()
                if re.fullmatch(r"(?:\d{4}\s+){3}\d{4}", cleaned):
                    return re.sub(r"\s+", " · ", cleaned)

        logger.debug(f"[Thread {thread_id}] Code markers not found in page text")
        return None

    async def _worker(self, playwright, worker_id: int, total_codes: Optional[int]) -> None:
        while True:
            if total_codes is not None:
                async with self._state_lock:
                    if self._claimed_count >= total_codes:
                        return

            browser = None
            try:
                # Add Chromium stealth arguments
                args = [
                    '--disable-blink-features=AutomationControlled',
                    '--disable-infobars',
                    '--no-sandbox',
                    '--disable-setuid-sandbox'
                ]
                browser = await playwright.chromium.launch(
                    headless=self.headless,
                    args=args
                )
                
                # Randomize Context
                user_agents = [
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
                    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
                ]
                
                context = await browser.new_context(
                    user_agent=random.choice(user_agents),
                    viewport={"width": random.randint(1280, 1920), "height": random.randint(720, 1080)},
                    locale=random.choice(["en-US", "en-GB", "id-ID"]),
                    timezone_id=random.choice(["Asia/Jakarta", "America/New_York", "Europe/London"])
                )
                
                # Basic stealth evasion init script
                await context.add_init_script("""
                    Object.defineProperty(navigator, 'webdriver', {
                        get: () => undefined
                    });
                """)

                code = await self.claim_code(context, worker_id)

                if not code:
                    await asyncio.sleep(self.failure_backoff)
                    continue

                async with self._state_lock:
                    if total_codes is not None and self._claimed_count >= total_codes:
                        return

                    if code in self.saved_codes:
                        logger.info(f"[Thread {worker_id}] Duplicate code skipped")
                        await asyncio.sleep(self.failure_backoff)
                        continue

                    if self._save_code(code):
                        self._claimed_count += 1
                        if total_codes is None:
                            logger.info(f"[Thread {worker_id}] Progress: {self._claimed_count} codes claimed")
                        else:
                            logger.info(f"[Thread {worker_id}] Progress: {self._claimed_count}/{total_codes} codes claimed")

                await asyncio.sleep(self.post_claim_delay)
            finally:
                if browser:
                    try:
                        await browser.close()
                    except Exception:
                        pass

    async def run_multi_thread(self, num_threads: int = NUM_THREADS, total_codes: Optional[int] = TOTAL_CODES):
        """
        Jalankan bot dengan worker concurrent.

        Setiap worker memakai browser sendiri dan terus looping sampai target tercapai.
        """
        target_text = "infinite" if total_codes is None else str(total_codes)
        logger.info(f"Starting bot with {num_threads} workers to claim {target_text} codes")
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
                logger.error(f"Error in run_multi_thread: {e}")
            finally:
                for worker in workers:
                    if not worker.done():
                        worker.cancel()

        logger.info(f"\nCompleted! Total codes claimed: {self._claimed_count}")
        logger.info(f"Pure codes saved to: {self.output_file}")

    def run(self, num_threads: int = NUM_THREADS, total_codes: Optional[int] = TOTAL_CODES):
        try:
            asyncio.run(self.run_multi_thread(num_threads=num_threads, total_codes=total_codes))
        except KeyboardInterrupt:
            logger.info("Bot stopped by user")
            logger.info(f"Pure codes saved to: {self.output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Toggle code claimer")
    parser.add_argument("--threads", type=int, default=NUM_THREADS, help="Jumlah worker concurrent")
    parser.add_argument("--total-codes", type=int, default=TOTAL_CODES, help="Target jumlah code")
    parser.add_argument("--infinite", action="store_true", default=INFINITE_MODE, help="Jalan terus sampai dihentikan manual")
    parser.add_argument("--headless", action="store_true", default=HEADLESS, help="Jalankan browser headless")
    parser.add_argument("--visible", action="store_true", help="Paksa browser tampil (non-headless)")
    args = parser.parse_args()

    # Jalankan bot
    print("""
    ===============================================
       Toggle VPN Airdrop Code Bot [BOT]
    ===============================================
    """)

    bot = ToggleCodeClaimer(headless=(False if args.visible else args.headless))
    target_codes = None if args.infinite else args.total_codes
    bot.run(num_threads=args.threads, total_codes=target_codes)
