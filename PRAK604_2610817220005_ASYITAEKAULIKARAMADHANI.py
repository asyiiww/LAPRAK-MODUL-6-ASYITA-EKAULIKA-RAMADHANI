def main():
    pesan_asli = input()
    pesan_diterima = input()
    if len(pesan_asli) != len(pesan_diterima):
        print("Panjang kalimat berbeda, pesan palsu")
        return
    hasil = ""
    bintang = 0
    pagar = 0
    for i in range(len(pesan_asli)):
        if pesan_asli[i] == pesan_diterima[i]:
            if pesan_asli[i] == " ":
                hasil += " "
            else:
                hasil += "*"
                bintang += 1
        else:
            hasil += "#"
            pagar += 1
    print(hasil)
    print("* =", bintang)
    print("# =", pagar)
    if bintang >= pagar:
        print("Pesan Asli")
    else:
        print("Pesan Palsu")
main()