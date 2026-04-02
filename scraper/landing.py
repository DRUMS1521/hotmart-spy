# scraper/landing.py
# Módulo 4: Landing Page Scraper
# Extrae información detallada del producto ganador (precio, promesa, bonos, etc)

import asyncio
from playwright.async_api import async_playwright
import pandas as pd
from datetime import date

async def scrapear_landing(url_producto):
    """
    Scraping de la landing page de un producto Hotmart
    Extrae: título, promesa, precio, bonos, garantía, programa de afiliados
    """
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page(
                user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
            )

            print(f"  → Scrapeando landing: {url_producto[:60]}...")
            await page.goto(url_producto, wait_until="networkidle", timeout=30000)
            await page.wait_for_timeout(2000)

            # Extraer datos de la landing
            datos = await page.evaluate("""
                () => {
                    const extraer_texto = (selector) => {
                        const el = document.querySelector(selector);
                        return el ? el.innerText.trim() : '';
                    };

                    const extraer_todos = (selector) => {
                        const els = document.querySelectorAll(selector);
                        return Array.from(els).map(el => el.innerText.trim()).filter(t => t);
                    };

                    return {
                        titulo_principal: extraer_texto('h1, [class*="title"]'),
                        subtitulo: extraer_texto('h2, [class*="subtitle"]'),
                        precio: extraer_texto('[class*="price"], span[data-price]'),
                        descripcion: extraer_texto('[class*="description"], p'),
                        bonos: extraer_todos('[class*="bonus"], [class*="bono"], li'),
                        garantia: extraer_texto('[class*="guarantee"], [class*="garantia"]'),
                        autor: extraer_texto('[class*="author"], [class*="profesor"]'),
                        total_estudiantes: extraer_texto('[class*="students"], [class*="alumnos"]'),
                        rating: extraer_texto('[class*="rating"], [class*="stars"]'),
                        tiene_afiliados: document.body.innerText.includes('afiliado') || document.body.innerText.includes('comisión')
                    };
                }
            """)

            await browser.close()
            return datos

    except Exception as e:
        print(f"  ✗ Error scrapeando landing: {e}")
        return None

async def procesar_producto_ganador(producto_ganador):
    """
    Procesa el producto ganador:
    1. Toma el link del producto
    2. Scraping de su landing page
    3. Retorna ficha completa
    """
    if not producto_ganador or 'link' not in producto_ganador:
        return None

    url = producto_ganador['link']
    datos_landing = await scrapear_landing(url)

    if not datos_landing:
        return None

    # Combinar datos del producto + landing
    ficha_completa = {
        **producto_ganador,
        'titulo_principal': datos_landing.get('titulo_principal', ''),
        'subtitulo': datos_landing.get('subtitulo', ''),
        'precio_landing': datos_landing.get('precio', ''),
        'descripcion': datos_landing.get('descripcion', ''),
        'bonos': datos_landing.get('bonos', []),
        'garantia': datos_landing.get('garantia', ''),
        'autor': datos_landing.get('autor', ''),
        'total_estudiantes': datos_landing.get('total_estudiantes', ''),
        'rating_landing': datos_landing.get('rating', ''),
        'tiene_programa_afiliados': datos_landing.get('tiene_afiliados', False),
        'fecha_procesamiento': str(date.today())
    }

    print(f"  ✓ Landing procesada correctamente")
    return ficha_completa

if __name__ == "__main__":
    # Test
    producto_test = {
        'nombre': 'Test Producto',
        'link': 'https://hotmart.com/es/marketplace/products/test'
    }

    ficha = asyncio.run(procesar_producto_ganador(producto_test))
    if ficha:
        print("\nFicha procesada:")
        for k, v in ficha.items():
            print(f"  {k}: {str(v)[:80]}")
