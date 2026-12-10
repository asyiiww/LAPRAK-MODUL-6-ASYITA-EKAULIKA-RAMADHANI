n = int(input())
print("Matriks A")
A = []
for i in range(n):
    baris = list(map(int, input().split()))
    A.append(baris)
print("Matriks B")
B = []
for i in range(n):
    baris = list(map(int, input().split()))
    B.append(baris)
C = [[0 for j in range(n)] for i in range(n)]
for i in range(n):
    for j in range(n):
        for k in range(n):
            C[i][j] += A[i][k] * B[k][j]
print("Matriks AXB")
for i in range(n):
    print(*C[i])