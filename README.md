# Kelime İşlemci

PyQt5 ile hazırlanmış basit bir masaüstü metin editörü. Türkçe arayüzde kelime sayacı, yazı biçimlendirme, geri alma ve PDF dışa aktarma bulunur.

## Kurulum ve çalıştırma

Python 3 ve grafik masaüstü gerekir. Depo kökünden çalıştırın.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python word/main.py
```

Windows’ta `.venv/bin/python` yerine `.venv\Scripts\python.exe` kullanın.

Uygulama [`word/main.py`](word/main.py) dosyasında yer alır. TXT açma ve kaydetme UTF-8 düz metin kullanır. Yazı biçimini çıktıda korumak için **PDF Olarak Kaydet** seçeneğini kullanın.
