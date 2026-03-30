from flask import Flask
import random

memes = [
    "https://i.imgflip.com/1ur9b0.jpg",
    "https://i.imgflip.com/30b1gx.jpg",
    "https://i.imgflip.com/1g8my4.jpg"
]

facts_list=[
    "2019'da yapılan bir araştırmaya göre, insanların %60'ından fazlası akıllı telefonlarındaki iş mesajlarına işten ayrıldıktan sonraki 15 dakika içinde yanıt veriyor.",
    "Sosyal ağların olumlu ve olumsuz yanları vardır ve bu platformları kullanırken her ikisinin de farkında olmalıyız.",
    "Elon Musk ayrıca sosyal ağların düzenlenmesini ve kullanıcıların kişisel verilerinin korunmasını savunmaktadır. Sosyal ağların hakkımızda büyük miktarda bilgi topladığını ve bu bilgilerin daha sonra düşüncelerimizi ve davranışlarımızı manipüle etmek için kullanılabileceğini iddia ediyor.",
    "Elon Musk, sosyal ağların içeriği görüntülemek için mümkün olduğunca fazla zaman harcamamız için bizi platformun içinde tutmak üzere tasarlandığını iddia ediyor.",
    "2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50'den fazlası kendilerini akıllı telefonlarına bağımlı olarak görüyor.",
    "Teknolojik bağımlılıktan mustarip olan çoğu kişi, kendilerini şebeke kapsama alanı dışında bulduklarında veya cihazlarını kullanamadıkları zaman yoğun stres yaşarlar."
]

app = Flask(__name__)
@app.route("/")
def home():
    return '''
    <h1>Ana Sayfa</h1>
    <p>Mini web siteme hoş geldin!</p>
    <a href="/random_fact">Rastgele bir gerçeği görüntüle!</a>
    <a href="/meme">🎨 Rastgele Meme Gör</a>
    '''

@app.route("/derin")
def derin():
    return '<h1>ben derin 12 yaşım var (acun abi almanyadan geldim beatbox yapcam)</h1>'

@app.route("/random_fact")
def random_fact():
    return f"<p>{random.choice(facts_list)}</p>"

@app.route("/meme")
def meme():
    random_meme = random.choice(memes)
    return f'''
    <h1>Rastgele Meme</h1>
    <img src="{random_meme}" width="400">
    <br><br>
    <a href="/">Ana Sayfaya Dön</a>
    '''

app.run(debug=True)