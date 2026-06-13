def perkalian(a,b):
    barisA = len(a)
    kolomA = len(a[0])
    kolomB = len(b[0])
    hasil = [[0]*kolomB for _ in range(barisA)]
    
    for i in range(barisA):
        for j in range(kolomB):
            for k in range(kolomA):
                hasil[i][j] += a[i][k] * b[k][j]
    return hasil

def transpose(m):
    baris = len(m)
    kolom = len(m[0])
    hasil = [[0 for _ in range(baris)] for _ in range(kolom)]

    for i in range (baris):
        for j in range(kolom):
            hasil[j][i] = m[i][j]
    return hasil