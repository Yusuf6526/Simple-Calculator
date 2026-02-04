def toplama(x, y):
    return x + y


def çıkarma(x, y):
    return x - y


def çarpma(x, y):
    return x * y


def bölme(x, y):
    return x / y


print("İşleminizi seçin")
print("1.Toplama")
print("2.Çıkarma")
print("3.Çarpma")
print("4.Bölme")

while 1:
    islem = input('İşleminizi seçin: ')

    if islem in ('1', '2', '3', '4'):
        try:
            num1 = float(input("1. sayıyı girin:"))
            num2 = float(input("2.Sayıyı girin:"))
        except ValueError:
            print("Hatalı giriş. Lütfen doğru sayı giriniz.")
            continue

        if islem == '1':
            print(num1, "+", num2, "=", toplama(num1, num2))
        elif islem == '2':
            print(num1, "-", num2, "=", çıkarma(num1, num2))
        elif islem == '3':
            print(num1, "*", num2, "=", çarpma(num1, num2))
        elif islem == '4':
            print(num1, "/", num2, "=", bölme(num1, num2))
        devam = input("Bitirmek istiyorsanız ÇIK yazın, eğer devam edecekseniz rastgele bir şey yazın: ")
        if devam == "ÇIK":
            break






