from apify import Actor

async def main():
    async with Actor:
        # Read the Actor input containing the search query
        actor_input = await Actor.get_input() or {}
        search_query = actor_input.get("search_query", "coffee in international city dubai UAE")

        from playwright.async_api import async_playwright

        async with async_playwright() as p:
            # Run headless for cloud execution compatibility
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()

            # Open Google Maps
            await page.goto("https://www.google.com/maps")
            await page.wait_for_selector("#searchboxinput")

            # Search dynamically using the configured query
            await page.fill("#searchboxinput", search_query)
            await page.keyboard.press("Enter")

            # استنى النتائج
            await page.wait_for_selector(".Nv2PK")

            # هات الكروت
            results = await page.query_selector_all(".Nv2PK")
            print(f"عدد النتائج: {len(results)}")

            for r in results[:3]:  # ناخد أول 3 بس عشان السرعة
                name_el = await r.query_selector(".qBF1Pd")
                link_el = await r.query_selector("a.hfpxzc")  # اللينك بيكون في <a>

                name = await name_el.inner_text() if name_el else "N/A"
                link = await link_el.get_attribute("href") if link_el else "N/A"

                print("📍", name)
                print("🔗", link)

                # افتح صفحة المكان عشان نجيب التليفون
                if link != "N/A":
                    detail_page = await browser.new_page()
                    await detail_page.goto(link)
                    try:
                        # استنى عنصر التليفون يظهر (غالبًا ".UsdlK")
                        import re

                        content = await detail_page.inner_text("body")
                        phones = re.search(r"\+?971\s*[54\d]?\s*\d[\d\s]*", content)
                        phone = phones[0] if phones else "N/A"
                    except:
                        phone = "N/A"

                    print("📞", phone)
                    print("-" * 40)
                    await detail_page.close()

            await browser.close()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
