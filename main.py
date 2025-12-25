n = int(input("Son kiriting: "))

for i in range(1, n + 1):
    bo_shliq = " " * (n - i)
    raqamlar = " ".join([str(i)] * i)
    print(bo_shliq + raqamlar)
