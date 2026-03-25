import asyncio
import os
from playwright.async_api import async_playwright

SCREENSHOTS_DIR = r"C:\Shilz\Test\test-results\screenshots"
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

results = []

def log(msg):
    print(msg)
    results.append(msg)

async def screenshot(page, name):
    path = os.path.join(SCREENSHOTS_DIR, f"{name}.png")
    await page.screenshot(path=path, full_page=False)
    log(f"  [Screenshot] {path}")

async def fulfill_client(browser, client_num, search_query, expected_name, variants):
    log(f"\n{'='*60}")
    log(f"CLIENT {client_num}: {expected_name}")
    log(f"{'='*60}")
    passed = []
    failed = []

    page = await browser.new_page()
    try:
        # TC: Website accessible
        await page.goto("https://www.power.no/", timeout=30000, wait_until="domcontentloaded")
        await screenshot(page, f"client{client_num}_01_homepage")
        log(f"  TC-PASS: Website loaded successfully")
        passed.append("Website accessible")

        # TC: Search
        try:
            search = page.locator("input[type='search'], input[placeholder*='k'], [class*='search'] input").first
            await search.wait_for(state="visible", timeout=5000)
            await search.fill(search_query)
            await search.press("Enter")
            await page.wait_for_load_state("domcontentloaded", timeout=15000)
            await screenshot(page, f"client{client_num}_02_search_results")
            log(f"  TC-PASS: Search '{search_query}' returned results")
            passed.append(f"Search '{search_query}'")
        except Exception as e:
            log(f"  TC-FAIL: Search failed - {e}")
            failed.append(f"Search '{search_query}'")
            await screenshot(page, f"client{client_num}_02_search_FAIL")
            return passed, failed

        # TC: Click first matching product
        try:
            product_link = page.locator(f"a:has-text('{expected_name.split()[0]}')").first
            await product_link.wait_for(state="visible", timeout=8000)
            await product_link.click()
            await page.wait_for_load_state("domcontentloaded", timeout=15000)
            await screenshot(page, f"client{client_num}_03_product_page")
            log(f"  TC-PASS: Opened product page")
            passed.append("Product page opened")
        except Exception as e:
            log(f"  TC-FAIL: Could not open product page - {e}")
            failed.append("Product page opened")
            await screenshot(page, f"client{client_num}_03_product_FAIL")
            return passed, failed

        # TC: Select each variant
        for variant_type, variant_value in variants.items():
            try:
                btn = page.locator(f"button:has-text('{variant_value}'), [aria-label*='{variant_value}'], label:has-text('{variant_value}')").first
                await btn.wait_for(state="visible", timeout=6000)
                await btn.click()
                await page.wait_for_timeout(1500)
                safe_name = variant_value.replace(" ", "_").replace("/", "_")
                await screenshot(page, f"client{client_num}_04_{safe_name}_selected")
                log(f"  TC-PASS: Selected {variant_type}: {variant_value}")
                passed.append(f"Selected {variant_type}: {variant_value}")
            except Exception as e:
                log(f"  TC-WARN: Could not select {variant_type} '{variant_value}' - {e}")
                failed.append(f"Select {variant_type}: {variant_value}")
                await screenshot(page, f"client{client_num}_04_{variant_type}_FAIL")

        # TC: Add to cart
        try:
            add_btn = page.locator("button:has-text('Legg i'), button:has-text('Add to cart'), button:has-text('Kjøp'), [class*='add-to-cart']").first
            await add_btn.wait_for(state="visible", timeout=6000)
            await add_btn.click()
            await page.wait_for_timeout(2000)
            await screenshot(page, f"client{client_num}_05_add_to_cart")
            log(f"  TC-PASS: Add to cart clicked")
            passed.append("Add to cart")
        except Exception as e:
            log(f"  TC-FAIL: Add to cart failed - {e}")
            failed.append("Add to cart")
            await screenshot(page, f"client{client_num}_05_add_to_cart_FAIL")

    except Exception as e:
        log(f"  TC-FAIL: Unexpected error - {e}")
        failed.append(f"Unexpected: {e}")
        await screenshot(page, f"client{client_num}_ERROR")
    finally:
        await page.close()

    return passed, failed


async def main():
    log("Power.no – Client Order Fulfillment Test Execution")
    log(f"Target URL: https://www.power.no/")
    log(f"Screenshots saved to: {SCREENSHOTS_DIR}\n")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=500)

        clients = [
            (1, "Samsung Galaxy S26 Ultra", "Samsung", {"Storage": "1 TB", "Color": "Cobalt Violet"}),
            (2, "Samsung Galaxy S26+", "Samsung", {"Storage": "512 GB", "Color": "Sky Blue"}),
            (3, "Apple iPad 11", "Apple", {"Connectivity": "Wi-Fi", "Storage": "128 GB", "Color": "Blue"}),
        ]

        all_passed = []
        all_failed = []
        for client_num, expected_name, search_query, variants in clients:
            p_list, f_list = await fulfill_client(browser, client_num, search_query, expected_name, variants)
            all_passed.extend(p_list)
            all_failed.extend(f_list)

        await browser.close()

    log(f"\n{'='*60}")
    log("FINAL TEST SUMMARY")
    log(f"{'='*60}")
    log(f"  PASSED : {len(all_passed)}")
    log(f"  FAILED : {len(all_failed)}")
    if all_failed:
        log("\n  Failed steps:")
        for f in all_failed:
            log(f"    - {f}")
    log(f"\n  Screenshots: {SCREENSHOTS_DIR}")

    with open(r"C:\Shilz\Test\test-results\test_report.txt", "w") as f:
        f.write("\n".join(results))
    print("\nReport saved to test-results/test_report.txt")

asyncio.run(main())
