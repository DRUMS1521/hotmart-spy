# config.py
# Configuración centralizada del proyecto

# Meta Ad Library API Token
# Obtén el tuyo en: https://developers.facebook.com/tools/explorer/
META_ACCESS_TOKEN = "EAFztywngoKQBRO9y1od80dVgdr11sfGAzX2IcZCFxSG3krN0EBP4JKZB0c0J46ZBsPtNKet5FAcgGcbu2d8Ga6o0cWTeg88hDpZBXKZB2TrX2qECWxTa41nXzFnVjsF9mAKGGA4AZC5raFZAnIcgXWSmKvRtwwWK8UbJBp5cc4j6V6QR3xsCoppt15NaFRDQSbuS3ylQrkyxXVe0zaC66ZBH8F3sTm8iZAlYD7XRT4DZBWe2ZAbtrFWVTpxywiUAoBuyxwZAlpxZBvhUALnQSr47hs4PWM7J0aqkZCpRZBHa8ogtgZDZD"

# Rutas
DB_PATH = "datos/hotmart.db"
SHEETS_CREDENTIALS = "credentials.json"  # Para exportar a Google Sheets

# Hotmart
HOTMART_BASE_URL = "https://hotmart.com/es/marketplace"
HOTMART_CATEGORIAS = [
    "negocios-y-emprendimiento",
    "salud-y-deporte",
    "educacion",
    "finanzas-e-inversiones",
    "moda-y-belleza",
    "desarrollo-personal",
    "marketing-digital",
    "tecnologia-y-software",
]

# Meta Ads
META_ADS_SEARCH_TERMS = [
    "Hotmart",
    "curso online",
    "programa de afiliados",
    "ganar dinero online"
]

# Dashboard
STREAMLIT_PORT = 8501
