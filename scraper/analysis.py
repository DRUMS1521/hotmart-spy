# scraper/analysis.py
# Módulo 3: Cruce de datos y análisis
# Combina popularidad orgánica (Hotmart) + pauta pagada (Meta) para identificar nichos "calientes"

import pandas as pd
from datetime import date

def calcular_score_nicho(df_hotmart, df_meta_ads):
    """
    Calcula un score por nicho basado en:
    - Cantidad de productos en Hotmart (popularidad orgánica)
    - Cantidad de anuncios en Meta (pauta pagada)

    Score = (productos * 0.4) + (anuncios_normalized * 0.6)

    Esto identifica nichos que son:
    1. Populares orgánicamente (muchos productos)
    2. Muy pautados (muchos anuncios pagados)
    """
    # Contar productos por categoría
    productos_por_categoria = df_hotmart.groupby('categoria').size().reset_index(name='productos')

    # Combinar con datos de anuncios
    df_merged = df_meta_ads[['categoria', 'cantidad_anuncios']].merge(
        productos_por_categoria,
        on='categoria',
        how='left'
    )
    df_merged['productos'] = df_merged['productos'].fillna(0)

    # Normalizar valores para que el score tenga sentido
    max_productos = df_merged['productos'].max()
    max_anuncios = df_merged['cantidad_anuncios'].max()

    df_merged['productos_norm'] = df_merged['productos'] / max_productos if max_productos > 0 else 0
    df_merged['anuncios_norm'] = df_merged['cantidad_anuncios'] / max_anuncios if max_anuncios > 0 else 0

    # Score final: 40% productos (oferta) + 60% anuncios (demanda)
    df_merged['score_final'] = (df_merged['productos_norm'] * 0.4) + (df_merged['anuncios_norm'] * 0.6)

    # Ordenar por score
    df_merged = df_merged.sort_values('score_final', ascending=False)

    return df_merged[['categoria', 'productos', 'cantidad_anuncios', 'score_final']]

def identificar_ganador(df_hotmart, df_meta_ads):
    """
    Identifica el producto ganador del día:
    1. Encuentra el nicho #1 (con mayor score)
    2. Dentro de ese nicho, toma el producto #1 (por rating/posición)

    Retorna: dict con info del ganador
    """
    # Calcular scores por nicho
    df_nichos = calcular_score_nicho(df_hotmart, df_meta_ads)

    nicho_ganador = df_nichos.iloc[0]['categoria']

    # Encontrar el mejor producto del nicho ganador
    productos_nicho = df_hotmart[df_hotmart['categoria'] == nicho_ganador].copy()

    # Ordenar por posición (1 = mejor)
    productos_nicho = productos_nicho.sort_values('posicion')

    if len(productos_nicho) > 0:
        ganador = productos_nicho.iloc[0].to_dict()
        ganador['nicho'] = nicho_ganador
        ganador['rank_nicho'] = 1
        ganador['fecha'] = str(date.today())
        return ganador
    else:
        return None

def obtener_top_5_productos(df_hotmart, df_meta_ads):
    """
    Obtiene los Top 5 productos ganadores del día
    Basado en: rating, posición en categoría y actividad de anuncios
    """
    df_nichos = calcular_score_nicho(df_hotmart, df_meta_ads)

    # Crear scoring por producto
    df_productos = df_hotmart.copy()

    # Mapear el score del nicho a cada producto
    df_productos = df_productos.merge(
        df_nichos[['categoria', 'score_final']],
        on='categoria',
        how='left'
    )

    # Score final del producto = score del nicho + rating del producto
    # Normalizar rating (puede estar en diferentes formatos)
    def extraer_numero_rating(rating_str):
        """Extrae el número de una calificación"""
        if pd.isna(rating_str):
            return 0
        rating_str = str(rating_str).replace(',', '.').strip()
        try:
            # Obtener el primer número encontrado
            import re
            match = re.search(r'(\d+\.?\d*)', rating_str)
            if match:
                return float(match.group(1)) / 5.0  # Normalizar a 0-1
            return 0
        except:
            return 0

    df_productos['rating_num'] = df_productos['rating'].apply(extraer_numero_rating)
    df_productos['score_producto'] = (df_productos['score_final'] * 0.6) + (df_productos['rating_num'] * 0.4)

    # Ordenar y obtener top 5
    top_5 = df_productos.nlargest(5, 'score_producto')[
        ['nombre', 'precio', 'rating', 'vendedor', 'link', 'categoria', 'score_producto', 'posicion']
    ].reset_index(drop=True)

    # Agregar ranking
    top_5.insert(0, 'ranking', range(1, len(top_5) + 1))

    return top_5

def generar_reporte_diario(df_hotmart, df_meta_ads):
    """
    Genera un reporte completo del día:
    - Top 5 nichos
    - Top 5 productos ganadores
    - Producto ganador #1
    - Estadísticas generales
    """
    df_nichos = calcular_score_nicho(df_hotmart, df_meta_ads)
    ganador = identificar_ganador(df_hotmart, df_meta_ads)
    top_5_productos = obtener_top_5_productos(df_hotmart, df_meta_ads)

    reporte = {
        'fecha': str(date.today()),
        'top_5_nichos': df_nichos.head(5).to_dict('records'),
        'top_5_productos': top_5_productos.to_dict('records'),
        'producto_ganador': ganador,
        'total_productos': len(df_hotmart),
        'total_anuncios': df_meta_ads['cantidad_anuncios'].sum(),
        'total_anunciantes': df_meta_ads['cantidad_anunciantes'].sum(),
        'total_categorias': len(df_meta_ads)
    }

    return reporte, df_nichos

if __name__ == "__main__":
    # Test: cargar datos de ambos módulos
    import sys
    sys.path.insert(0, '..')

    from scraper.hotmart import scrapear_hotmart
    from scraper.meta_ads import scrapear_meta_ads
    import asyncio

    # Obtener datos
    df_hotmart = asyncio.run(scrapear_hotmart())
    df_meta_ads = scrapear_meta_ads()

    # Generar reporte
    reporte, df_nichos = generar_reporte_diario(df_hotmart, df_meta_ads)

    print("\n" + "="*70)
    print("REPORTE DIARIO - HOTMART SPY")
    print("="*70)
    print(f"\nFecha: {reporte['fecha']}")
    print(f"Total productos scrappeados: {reporte['total_productos']}")
    print(f"Total anuncios encontrados: {reporte['total_anuncios']}")
    print(f"Total anunciantes: {reporte['total_anunciantes']}")

    print("\n" + "-"*70)
    print("TOP 5 NICHOS MÁS CALIENTES:")
    print("-"*70)
    print(df_nichos.head(5).to_string(index=False))

    print("\n" + "-"*70)
    print("🏆 PRODUCTO GANADOR DEL DÍA:")
    print("-"*70)
    if reporte['producto_ganador']:
        ganador = reporte['producto_ganador']
        print(f"Nicho: {ganador.get('nicho', 'N/A')}")
        print(f"Producto: {ganador.get('nombre', 'N/A')}")
        print(f"Precio: {ganador.get('precio', 'N/A')}")
        print(f"Rating: {ganador.get('rating', 'N/A')}")
        print(f"Vendedor: {ganador.get('vendedor', 'N/A')}")
        print(f"Link: {ganador.get('link', 'N/A')}")
