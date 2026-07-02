aniqlash = lambda son: "Musbat" if son > 0  else "Manfiy" if son < 0  else "Nol"

son = int(input("Sonni kiriting: "))

print(aniqlash(son))