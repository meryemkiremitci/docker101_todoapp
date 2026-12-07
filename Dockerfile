# Temel imaj: içinde Python kurulu, küçük boyutlu bir Linux
FROM python:3.12-slim

# Konteynerin içinde çalışacağımız klasör
WORKDIR /app

# Önce sadece bağımlılık listesini kopyala ve kur.
# (Kod değişince bu katman yeniden kurulmaz, build hızlı olur.)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Sonra uygulama dosyalarını kopyala (app.py ve templates/)
COPY . .

# Uygulamanın dinlediği port (sadece bilgi amaçlı not)
EXPOSE 5000

# host=0.0.0.0: konteynerin DIŞINDAN (tarayıcından) erişilebilsin diye gerekli.
CMD ["flask", "--app", "app", "run", "--host=0.0.0.0", "--port=5000"]
