import urllib.request

# URL directa (raw) al archivo CSV del dataset de Kaggle en un repositorio de GitHub
url = "https://raw.githubusercontent.com/wbparker85/Telcom-Churn-Data-Analysis/main/churn.csv"
output = "telco_churn.csv"

try:
    urllib.request.urlretrieve(url, output)
    print(f"Dataset descargado exitosamente en: {output}")
except Exception as e:
    print(f"Ocurrió un error al descargar: {e}")