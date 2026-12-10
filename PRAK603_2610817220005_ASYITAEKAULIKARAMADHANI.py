def main():
    n1, n2 = map(int, input().split())
    if n1 != n2:
        print("Jumlah tidak sama")
        return
    baris1 = []
    while len(baris1) < n1:
        baris1.extend(map(int, input().split()))
    baris2 = []
    while len(baris2) < n2:
        baris2.extend(map(int, input().split()))
    hasil = []
    for i in range(n1):
        hasil.append(baris1[i] * baris2[i])
    print(" ".join(str(x) for x in hasil))

if __name__ == "__main__":
    main()