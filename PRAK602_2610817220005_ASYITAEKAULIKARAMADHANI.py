def main():
    n = int(input())
    zetsu = []
    while len(zetsu) < n:
        zetsu.extend(map(int, input().split()))
    hasil = []
    for i in range(n):
        hasil.append(zetsu[i] * (i + 1))
    print(" ".join(str(x) for x in hasil))

if __name__ == "__main__":
    main()