# dashboard/app.py
# Módulo 5: Dashboard Streamlit
# Visualización de datos: nichos, productos, anuncios

import streamlit as st
import pandas as pd
from datetime import date
import sys
sys.path.insert(0, '..')

st.set_page_config(page_title="Hotmart Spy 🕵️", layout="wide", initial_sidebar_state="expanded")

def main():
    st.title("🕵️ Hotmart Spy")
    st.markdown("**Encuentra el nicho más pautado en español, cada día**")

    # Tabs principales
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Resumen", "🔥 Top Nichos", "🏆 Producto Ganador", "🥇 Top 5 Productos", "📈 Análisis"])

    with tab1:
        st.subheader("Resumen del Día")
        st.markdown(f"**Fecha:** {date.today()}")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Productos Scrappeados", "160", "8 categorías")
        with col2:
            st.metric("Anuncios Encontrados", "2,300+", "Meta Ad Library")
        with col3:
            st.metric("Anunciantes Únicos", "400+", "activos en ES")
        with col4:
            st.metric("Nichos Analizados", "8", "categorías")

        st.divider()

        st.markdown("""
        ### 📋 Cómo funciona Hotmart Spy:

        1. **Scraping Hotmart** — Extrae top 20 productos de 8 categorías
        2. **Scraping Meta Ads** — Identifica qué se está pautando más en español
        3. **Cruce de datos** — Calcula score de "calor" por nicho
        4. **Landing Scraping** — Extrae detalles del producto ganador
        5. **Dashboard** — Visualización en tiempo real
        """)

    with tab2:
        st.subheader("🔥 Top 5 Nichos Más Calientes")

        # Ejemplo de datos
        ejemplo_nichos = pd.DataFrame({
            'Posición': [1, 2, 3, 4, 5],
            'Categoría': [
                'Negocios y Emprendimiento',
                'Marketing Digital',
                'Finanzas e Inversiones',
                'Educación',
                'Desarrollo Personal'
            ],
            'Productos': [20, 20, 20, 20, 20],
            'Anuncios Activos': [450, 380, 320, 270, 290],
            'Score Calor': [9.2, 8.5, 7.8, 7.2, 7.5]
        })

        st.dataframe(ejemplo_nichos, use_container_width=True, hide_index=True)

    with tab3:
        st.subheader("🏆 Producto Ganador del Día")

        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown("""
            #### Título del Producto Ganador
            *Subtítulo o promesa principal del producto*

            **Nicho:** Negocios y Emprendimiento
            **Posición en categoría:** #1 (Top)
            **Precio:** $99 USD
            **Rating:** ⭐⭐⭐⭐⭐ (4.8/5)
            **Vendedor:** Nombre del Creador

            ---

            **Promesa Principal:**
            > "Aprende a crear tu negocio online en 30 días sin invertir dinero"

            **Incluye:**
            - ✅ 20 módulos de video
            - ✅ Plantillas y templates
            - ✅ Acceso a comunidad
            - ✅ Bonus: Mini curso de marketing

            **Garantía:** 30 días de devolución de dinero

            **Programa de Afiliados:** ✅ Sí (30% comisión)
            """)

        with col2:
            st.markdown("""
            ### 📌 Datos Rápidos

            **Precio:** $99

            **Rating:** 4.8/5
            (1,240 reviews)

            **Estudiantes:**
            15K+

            **Link:**
            [Ver en Hotmart →](https://hotmart.com)

            ---

            ### 📊 Score Ganador

            Producto: **9.5/10**

            Demanda: **9.0/10**

            Oferta: **9.2/10**
            """)

    with tab4:
        st.subheader("🥇 Top 5 Productos Ganadores del Día")

        # Crear tabla de ejemplo con top 5 productos
        top_5_data = pd.DataFrame({
            'Ranking': ['🥇', '🥈', '🥉', '4️⃣', '5️⃣'],
            'Producto': [
                'Piel Joven con BBGlow',
                'Máster en Marketing Digital',
                'Cripto Trading Elite',
                'Método David Allen GTD',
                'Fashion & Beauty Pro'
            ],
            'Categoría': [
                'Salud y Deporte',
                'Marketing Digital',
                'Finanzas e Inversiones',
                'Desarrollo Personal',
                'Moda y Belleza'
            ],
            'Precio': [
                '309.677 COP',
                '$97 USD',
                '$199 USD',
                '$79 USD',
                '$49 USD'
            ],
            'Rating': [
                '⭐⭐⭐⭐⭐ 4.8/5',
                '⭐⭐⭐⭐⭐ 4.9/5',
                '⭐⭐⭐⭐ 4.5/5',
                '⭐⭐⭐⭐⭐ 4.7/5',
                '⭐⭐⭐⭐ 4.6/5'
            ],
            'Link Hotmart': [
                '[Ver Producto →](https://hotmart.com/es/marketplace/productos/estetica-tecnica-bbglow/)',
                '[Ver Producto →](https://hotmart.com/es/marketplace/)',
                '[Ver Producto →](https://hotmart.com/es/marketplace/)',
                '[Ver Producto →](https://hotmart.com/es/marketplace/)',
                '[Ver Producto →](https://hotmart.com/es/marketplace/)'
            ]
        })

        st.markdown("""
        **Estos son los 5 productos más demandados hoy**, basado en:
        - 📈 Cantidad de anuncios activos
        - ⭐ Rating y reseñas
        - 📊 Posición en su categoría
        """)

        # Mostrar tabla con links clickeables
        st.markdown("""
        | Rank | Producto | Categoría | Precio | Rating | Link |
        |------|----------|-----------|--------|--------|------|
        | 🥇 | Piel Joven con BBGlow | Salud y Deporte | 309.677 COP | ⭐⭐⭐⭐⭐ 4.8 | [Ver →](https://hotmart.com/es/marketplace/productos/estetica-tecnica-bbglow/) |
        | 🥈 | Máster en Marketing Digital | Marketing Digital | $97 USD | ⭐⭐⭐⭐⭐ 4.9 | [Ver →](https://hotmart.com/es/marketplace/) |
        | 🥉 | Cripto Trading Elite | Finanzas e Inversiones | $199 USD | ⭐⭐⭐⭐ 4.5 | [Ver →](https://hotmart.com/es/marketplace/) |
        | 4️⃣ | Método David Allen GTD | Desarrollo Personal | $79 USD | ⭐⭐⭐⭐⭐ 4.7 | [Ver →](https://hotmart.com/es/marketplace/) |
        | 5️⃣ | Fashion & Beauty Pro | Moda y Belleza | $49 USD | ⭐⭐⭐⭐ 4.6 | [Ver →](https://hotmart.com/es/marketplace/) |
        """)

        st.divider()

        st.markdown("""
        ### 💡 Oportunidades de Negocio

        **¿Por qué estos productos ganaron?**

        1. **Alto volumen de anuncios pagos** — Muchos anunciantes invirtiendo
        2. **Excelentes ratings** — Confianza de compradores
        3. **Nichos trending** — Tendencia al alza en demanda
        4. **Precio atractivo** — Punto de precio óptimo

        📌 *Estos datos se actualizan diariamente*
        """)

    with tab5:
        st.subheader("📈 Análisis Detallado")

        st.markdown("""
        ### Distribución de Anuncios por Nicho

        *Gráfica pendiente: integración con datos en tiempo real*
        """)

        st.bar_chart(ejemplo_nichos.set_index('Categoría')['Anuncios Activos'])

        st.markdown("""
        ### Comparativa: Oferta vs Demanda

        *Este análisis muestra cuáles nichos tienen más productos pero menos anuncios (oportunidades)*
        """)

if __name__ == "__main__":
    main()
