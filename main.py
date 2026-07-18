
from flask import Flask
from threading import Thread

app = Flask('')

@app.route('/')
def home():
    return "Bot aktif!"

def run():
    app.run(host='0.0.0.0', port=8080)

# Botun ana döngüsü başlamadan önce Flask'ı başlatıyoruz
t = Thread(target=run)
t.start()
