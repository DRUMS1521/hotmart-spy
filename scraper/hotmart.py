# scraper/hotmart.py
import asyncio
from playwright.async_api import async_playwright
import pandas as pd
from datetime import date

CATEGORIAS_ES = [
    "negocios-y-emprendimiento",
    "salud-y-deporte",
    "educacion",
    "finanzas-e-inversiones",
    "moda-y-belleza",
    "desarrollo-personal",
    "marketing-digital",
    "tecnologia-y-software",
]

async def scrapear_categoria(page, categoria):
    url = f"https://hotmart.com/es/marketplace?category={categoria}&language=es"
    print(f"  → Scrapeando: {categoria}")
    await page.goto(url, wait_until="networkidle", timeout=30000)
    await page.wait_for_timeout(2500)

    productos = await page.evaluate("""
        () => {
            const cards = document.querySelectorAll('[class*="product-card"], [class*="hotmart-product"]');
            return Array.from(cards).slice(0, 20).map((card, i) => {
                const nombre  = card.querySelector('[class*="title"], h2, h3')?.innerText?.trim() || '';
                const precio  = card.querySelector('[class*="price"]')?.innerText?.trim() || '';
                const rating  = card.querySelector('[class*="rating"], [class*="stars"]')?.innerText?.trim() || '';
                const vendedor= card.querySelector('[class*="producer"], [class*="author"]')?.innerText?.trim() || '';
                const link    = card.querySelector('a')?.href || '';
                return { posicion: i + 1, nombre, precio, rating, vendedor, link };
            });
        }
    """)
    return productos

async def scrapear_hotmart():
    resultados = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
        )
        for categoria in CATEGORIAS_ES:
            try:
                productos = await scrapear_categoria(page, categoria)
                for prod in productos:
                    prod["categoria"]  = categoria
                    prod["fecha"]      = str(date.today())
                    resultados.append(prod)
            except Exception as e:
                print(f"  ✗ Error en {categoria}: {e}")
        await browser.close()

    df = pd.DataFrame(resultados)
    print(f"\n✓ Hotmart: {len(df)} productos encontrados")
    return df

# Para probar solo este módulo:
if __name__ == "__main__":
    df = asyncio.run(scrapear_hotmart())
    print(df.head(10))
