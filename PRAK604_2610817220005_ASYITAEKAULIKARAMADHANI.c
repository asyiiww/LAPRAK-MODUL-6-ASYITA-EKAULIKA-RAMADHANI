#include <stdio.h>
#include <string.h>

int main() {
    char asli[200], kode[200], hasil[200];
    int bintang = 0, pagar = 0, i, n;
    fgets(asli, sizeof(asli), stdin);
    fgets(kode, sizeof(kode), stdin);
    asli[strcspn(asli, "\n")] = '\0';
    kode[strcspn(kode, "\n")] = '\0';
    if (strlen(asli) != strlen(kode)) {
        printf("Panjang kalimat berbeda, pesan palsu\n");
        return 0;
    }
    n = strlen(asli);
    for (i = 0; i < n; i++) {
        if (asli[i] == kode[i]) {
            if (asli[i] == ' ') {
                hasil[i] = ' ';
            } else {
                hasil[i] = '*';
                bintang++;
            }
        } else {
            hasil[i] = '#';
            pagar++;
        }
    }
    hasil[n] = '\0';
    printf("%s\n", hasil);
    printf("* = %d\n", bintang);
    printf("# = %d\n", pagar);
    if (bintang >= pagar) {
        printf("Pesan Asli\n");
    } else {
        printf("Pesan Palsu\n");
    }
    return 0;
}