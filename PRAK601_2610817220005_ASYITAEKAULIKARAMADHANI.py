def main():
    baris, kolom = map(int, input().split())
    antrean = []
    total = baris * kolom
    while len(antrean) < total:
        antrean.extend(input().split())
    matriks = []
    indeks = 0
    for i in range(baris):
        baris_data = []
        for j in range(kolom):
            baris_data.append(int(antrean[indeks]))
            indeks += 1
        matriks.append(baris_data)
    for i in range(baris):
        print(" ".join(str(x) for x in matriks[i]))

if __name__ == "__main__":
    main()