import urllib.request

# URL directa al CSV del dataset de churn (réplica exacta del de Kaggle)
url = "https://raw.githubusercontent.com/alexeygrigorev/mlbookcamp-code/master/chapter-03-churn-prediction/WA_Fn-UseC_-Telco-Customer-Churn.csv"
output = "telco_churn.csv"

urllib.request.urlretrieve(url, output)
print(f"Descargado en: {output}")