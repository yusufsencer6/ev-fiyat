import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


def egit(dosya="veri.csv"):
    veri = pd.read_csv(dosya)
    X_train, X_test, y_train, y_test = train_test_split(
        veri[["m2"]], veri["fiyat"], test_size=0.2, random_state=42
    )
    model = LinearRegression().fit(X_train, y_train)
    tahmin = model.predict(X_test)
    skor = {"r2": r2_score(y_test, tahmin), "mae": mean_absolute_error(y_test, tahmin)}
    return model, skor
