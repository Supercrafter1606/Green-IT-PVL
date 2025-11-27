import asyncio
import os
from time import time_ns
from playwright.async_api import async_playwright


async def execute_user_scenario(page):
    log_note('Laden der Startseite')
    await page.goto('https://www.hft-stuttgart.de/')

    # Warten bis das Cookie-Banner zu sehen ist
    await page.locator('#uc-main-dialog').wait_for(state='visible')

    log_note('Warten 5s nach Laden der Startseite')
    await page.wait_for_timeout(5000)

    log_note('Cookies akzeptieren')
    await page.get_by_role('button', name='Alles Akzeptieren').click()
    await page.locator('#uc-main-dialog').wait_for(state='hidden')

    log_note('Warten 5s nach Cookie-Akzeptierung')
    await page.wait_for_timeout(5000)

    log_note('Langsam nach unten scrollen')
    await scroll_to_bottom_slowly(page)

    log_note('Zurück nach oben scrollen')
    await page.evaluate("window.scrollTo(0, 0)")
    await page.wait_for_timeout(1000)

    log_note('Suche öffnen')
    # TODO

    log_note('Suche nach "Green IT"')
    # TODO

    log_note('Suche abschicken')
    # TODO

    log_note('Scrollen zu "Bachelor Informatik"')
    # TODO

    log_note('Gehe zur Seite "Bachelor Informatik"')
    # TODO

    log_note('Jetzt bewerben')
    # TODO

    log_note('Jetzt direkt bewerben -> Hochschulportal')
    # TODO


async def scroll_to_bottom_slowly(page) -> None:
    # Get page height for scroll calculation
    page_height = await page.evaluate("document.body.scrollHeight")
    viewport_height = await page.evaluate("window.innerHeight")
    
    print(f"Page height: {page_height}px, Viewport: {viewport_height}px")
    
    # Scroll parameters for realistic human-like scrolling
    scroll_step = viewport_height
    scroll_delay = 0.5  # 500ms between scrolls
    current_position = 0
    
    log_note("Start scrolling")
    
    while current_position < page_height - viewport_height:
        # Smooth scroll to next position
        next_position = min(current_position + scroll_step, page_height - viewport_height)
        
        await page.evaluate(f"""
            window.scrollTo({{
                top: {next_position},
                behavior: 'smooth'
            }});
        """)
        
        current_position = next_position
        print(f"Scrolled to position: {current_position}px")
        
        # Wait between scrolls (realistic reading time)
        await asyncio.sleep(scroll_delay)
    
    log_note("Reached bottom of page")
    
    # Stay at bottom for a moment
    await asyncio.sleep(2)


def log_note(message: str) -> None:
    timestamp = str(time_ns())[:16]
    print(f"{timestamp} {message}")


async def prepare_browser():
    async with async_playwright() as playwright:
        log_note("Launch browser Chromium")

        proxy_server_url = os.getenv("PROXY_SERVER")
        headless = os.getenv("HEADLESS", "true").lower() in ("true", "1", "yes")

        log_note(f"Headless mode: {headless}")
        if proxy_server_url:
            log_note(f"Using proxy server: {proxy_server_url}")
            browser = await playwright.chromium.launch(headless=headless, proxy={"server": proxy_server_url}, slow_mo=2500)
        else:
            log_note("No proxy server configured")
            browser = await playwright.chromium.launch(headless=headless, slow_mo=2500)

        log_note("Browser is ready")

        try:
            context = await browser.new_context(ignore_https_errors=True, viewport={"width": 1280, "height": 720})
            page = await context.new_page()

            page.set_default_timeout(60000)             # 1 minute 
            page.set_default_navigation_timeout(60000)  # 1 minute

            await execute_user_scenario(page)

            await page.close()
            await context.close()

            log_note('Closing browser')
            await browser.close()

        except Exception as e:
            if hasattr(e, 'message'):
                log_note(f"Exception occurred: {e.message}")
            log_note("Page content was:")
            log_note(await page.content())
            await context.close()
            await browser.close()
            raise e


if __name__ == "__main__":
    asyncio.run(prepare_browser())
