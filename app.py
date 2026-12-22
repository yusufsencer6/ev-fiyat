import os

import pandas as pd
from flask import Flask, render_template, request

from model import egit

app = Flask(__name__)
model, skor = egit()


@app.route("/", methods=["GET", "POST"])
def ana_sayfa():
    m2 = fiyat = hata = None
    if request.method == "POST":
        try:
            m2 = float(request.form["m2"].replace(",", "."))
            if not 50 <= m2 <= 250:
                raise ValueError
            deger = model.predict(pd.DataFrame({"m2": [m2]}))[0]
            fiyat = f"{deger:,.0f}".replace(",", ".")
        except ValueError:
            hata = "50 ile 250 arasında bir m² değeri girin."
    return render_template("index.html", m2=m2, fiyat=fiyat, hata=hata, skor=skor)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
