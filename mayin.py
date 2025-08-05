#Birinchi
a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))

if a > b:
    print(f"{a} katta")
elif a < b:
    print(f"{b} katta")
else:
    print("Ikkala son teng")


#ikkinchi
yosh = int(input("Yoshingizni kiriting: "))
if yosh >= 18:
    print("Balog'at yoshiga yetgansiz")
else:
    print("Balog'at yoshiga yetmagansiz")


#uchinchi
a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))

if a > 0 and b > 0:
    print(True)
else:
    print(False)


#tortinchi
ism = input("Ismingizni kiriting: ")
yosh = int(input("Yoshingizni kiriting: "))

if ism == "asad bek" and yosh > 18:
    print("Xush kelibsiz, asad bek")
else:
    print("Siz asadbek emassiz yoki yoshingiz yetarli emas.")

    
#beshinchi
a = float(input("1-sonni kiriting: "))
b = float(input("2-sonni kiriting: "))
c = float(input("3-sonni kiriting: "))

ortalama = (a + b + c) / 3
print("O'rtacha qiymat:", ortalama)