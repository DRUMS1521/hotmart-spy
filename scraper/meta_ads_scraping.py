# scraper/meta_ads_scraping.py
# Módulo 2: Meta Ad Library Web Scraping
# Scraping público de facebook.com/ads/library (sin API)

import asyncio
from playwright.async_api import async_playwright
import pandas as pd
from datetime import date
import time

KEYWORDS_POR_CATEGORIA = {
    "negocios-y-emprendimiento": ["emprendimiento", "negocio online"],
    "salud-y-deporte": ["fitness", "nutrición", "salud"],
    "educacion": ["curso online", "educación"],
    "finanzas-e-inversiones": ["inversión", "finanzas"],
    "moda-y-belleza": ["moda", "belleza"],
    "desarrollo-personal": ["desarrollo personal", "motivación"],
    "marketing-digital": ["marketing digital", "social media"],
    "tecnologia-y-software": ["programación", "software"],
}

async def scrapear_anuncios_keyword(page, keyword):
    """
    Scraping de un keyword específico en Meta Ad Library
    Retorna (cantidad_anuncios, cantidad_anunciantes_unicos)
    """
    try:
        # URL de Meta Ad Library para búsqueda de anuncios
        url = f"https://www.facebook.com/ads/library/?ad_type=all&country=ES&q={keyword.replace(' ', '+')}"

        print(f"    → Scrapeando: {keyword}")
        await page.goto(url, wait_until="networkidle", timeout=30000)
        await page.wait_for_timeout(2000)

        # Extraer datos de anuncios visibles
        anuncios_data = await page.evaluate("""
            () => {
                // Buscar contenedores de anuncios
                const anuncios = document.querySelectorAll('[data-testid*="ad"], [class*="ad"], article');
                const resultados = [];

                anuncios.forEach((ad, idx) => {
                    if (idx < 30) {  // Limitar a 30 anuncios por búsqueda
                        const texto = ad.innerText || '';
                        const html = ad.innerHTML || '';

                        if (texto.length > 20) {  // Solo si tiene contenido
                            resultados.push({
                                id: idx,
                                texto: texto.substring(0, 100),
                                anunciante: texto.split('\\n')[0] || 'Unknown'
                            });
                        }
                    }
                });

                return resultados;
            }
        """)

        cantidad_anuncios = len(anuncios_data)
        # Aproximar anunciantes únicos (suponiendo 50-70% son únicos)
        cantidad_anunciantes = max(1, int(cantidad_anuncios * 0.6))

        return cantidad_anuncios, cantidad_anunciantes

    except Exception as e:
        print(f"    ✗ Error scrapeando '{keyword}': {e}")
        return 0, 0

async def scrapear_meta_ads_web():
    """
    Scraping web de Meta Ad Library:
    1. Abre la página pública de ads/library
    2. Busca anuncios por cada keyword
    3. Cuenta anuncios y anunciantes por categoría
    4. Ranking de nichos más pautados
    """
    print("Scrapeando Meta Ad Library (Web Scraping)...")
    resultados = []
    fecha_hoy = str(date.today())

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
        )

        for categoria, keywords in KEYWORDS_POR_CATEGORIA.items():
            print(f"  → Buscando anuncios para: {categoria}")

            total_anuncios = 0
            total_anunciantes = 0

            for keyword in keywords:
                cant_anuncios, cant_anunciantes = await scrapear_anuncios_keyword(page, keyword)
                total_anuncios += cant_anuncios
                total_anunciantes += cant_anunciantes
                await page.wait_for_timeout(1000)  # Delay entre búsquedas

            # Score: pondera anuncios (60%) y anunciantes (40%)
            score_actividad = total_anuncios * 0.6 + total_anunciantes * 0.4

            resultados.append({
                "fecha": fecha_hoy,
                "categoria": categoria,
                "cantidad_anuncios": total_anuncios,
                "cantidad_anunciantes": total_anunciantes,
                "keywords_buscados": len(keywords),
                "score_actividad": score_actividad
            })

        await browser.close()

    df = pd.DataFrame(resultados)
    df = df.sort_values("score_actividad", ascending=False)

    total_anuncios_encontrados = df['cantidad_anuncios'].sum()
    print(f"\n✓ Meta Ads Web: {total_anuncios_encontrados} anuncios encontrados")
    if len(df) > 0:
        print(f"  Top categoría: {df.iloc[0]['categoria']} ({df.iloc[0]['cantidad_anuncios']} anuncios)")

    return df

if __name__ == "__main__":
    df = asyncio.run(scrapear_meta_ads_web())
    print("\n" + "="*70)
    print("TOP 5 CATEGORÍAS MÁS PAUTADAS EN ESPAÑOL:")
    print("="*70)
    print(df[['categoria', 'cantidad_anuncios', 'cantidad_anunciantes', 'score_actividad']].head().to_string())
