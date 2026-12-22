"""veri.csv dosyasını üretir. DİKKAT: Bu veri UYDURMADIR, gerçek ilan verisi değildir."""
import csv
import random

random.seed(42)
with open("veri.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["m2", "fiyat"])
    for _ in range(300):
        m2 = random.randint(50, 250)
        fiyat = 500_000 + m2 * 28_000 + random.gauss(0, 300_000)
        w.writerow([m2, round(fiyat, -3)])
