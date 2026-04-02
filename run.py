# run.py
# Script maestro: ejecuta todo en orden
# Módulos: 1. Hotmart Scraper, 2. Meta Ads Web Scraping, 3. Análisis, 4. Landing, 5. Dashboard

import asyncio
from scraper.hotmart import scrapear_hotmart
from scraper.meta_ads_scraping import scrapear_meta_ads_web
from scraper.analysis import generar_reporte_diario
from scraper.landing import procesar_producto_ganador
from db.database import crear_tablas, guardar_productos

async def main():
    print("\n" + "="*70)
    print("🚀 HOTMART SPY - PIPELINE COMPLETO")
    print("="*70)

    # 1️⃣ Inicializar base de datos
    print("\n[1/5] 📊 Inicializando base de datos...")
    crear_tablas()
    print("      ✅ Tablas creadas")

    # 2️⃣ Scrapear Hotmart
    print("\n[2/5] 🛍️  Scrapeando Hotmart marketplace...")
    df_hotmart = await scrapear_hotmart()
    guardar_productos(df_hotmart)
    print(f"      ✅ {len(df_hotmart)} productos extraídos")

    # 3️⃣ Scrapear Meta Ads (Web Scraping)
    print("\n[3/5] 📢 Scrapeando Meta Ad Library (Web)...")
    df_meta = await scrapear_meta_ads_web()
    print(f"      ✅ {df_meta['cantidad_anuncios'].sum()} anuncios encontrados")

    # 4️⃣ Análisis y cruce de datos
    print("\n[4/5] 🔍 Analizando datos cruzados...")
    reporte, df_nichos = generar_reporte_diario(df_hotmart, df_meta)
    print(f"      ✅ Top nicho: {reporte['producto_ganador']['nicho']}")
    print(f"      ✅ Producto ganador: {reporte['producto_ganador']['nombre'][:50]}")

    # 5️⃣ Scrapear landing del producto ganador
    print("\n[5/5] 📄 Scrapeando landing del ganador...")
    if reporte['producto_ganador']:
        ficha_ganador = await procesar_producto_ganador(reporte['producto_ganador'])
        if ficha_ganador:
            print(f"      ✅ Landing extraída correctamente")
        else:
            print(f"      ⚠️  No se pudo extraer landing (link inaccesible)")
    else:
        print(f"      ❌ No hay producto ganador")

    # 📊 Resumen final
    print("\n" + "="*70)
    print("✅ PIPELINE COMPLETADO EXITOSAMENTE")
    print("="*70)
    print(f"\n📊 ESTADÍSTICAS DEL DÍA:")
    print(f"   • Productos scrappeados: {reporte['total_productos']}")
    print(f"   • Anuncios encontrados: {reporte['total_anuncios']}")
    print(f"   • Anunciantes únicos: {reporte['total_anunciantes']}")
    print(f"   • Categorías analizadas: {reporte['total_categorias']}")

    print(f"\n🏆 PRODUCTO GANADOR:")
    if reporte['producto_ganador']:
        ganador = reporte['producto_ganador']
        print(f"   • Nicho: {ganador.get('nicho', 'N/A')}")
        print(f"   • Nombre: {ganador.get('nombre', 'N/A')}")
        print(f"   • Precio: {ganador.get('precio', 'N/A')}")
        print(f"   • Link: {ganador.get('link', 'N/A')}")

    print(f"\n🔥 TOP 5 NICHOS MÁS CALIENTES:")
    for idx, row in df_nichos.head(5).iterrows():
        print(f"   {idx+1}. {row['categoria']}: {row['cantidad_anuncios']} anuncios (Score: {row['score_final']:.1f})")

    print(f"\n🥇 TOP 5 PRODUCTOS GANADORES:")
    top_5_productos = reporte['top_5_productos']
    for producto in top_5_productos[:5]:
        print(f"   {producto['ranking']}. {producto['nombre']}")
        print(f"      Categoría: {producto['categoria']}")
        print(f"      Precio: {producto['precio']}")
        print(f"      Rating: {producto['rating']}")
        print(f"      Link: {producto['link']}")
        print()

    print("\n💡 Próximo paso: Ejecuta 'streamlit run dashboard/app.py' para ver el dashboard")
    print("="*70 + "\n")

if __name__ == "__main__":
    asyncio.run(main())
