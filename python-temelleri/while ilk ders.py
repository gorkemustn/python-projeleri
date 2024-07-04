def çarpma(a):
    if a == 1:
        return 1
    else:
          return a * çarpma(a-1)
sonuç = çarpma(54)
print(sonuç)