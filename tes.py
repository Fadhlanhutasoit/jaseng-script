def faktorial(n):
    if (n <= 1):
        return 1
    return (n * faktorial((n - 1)))
print("Mimiti uji coba JasengScript...")
hasil = faktorial(5)
print("Faktorial 5 yaiku:")
print(hasil)
for i in range(3):
    print(i)
