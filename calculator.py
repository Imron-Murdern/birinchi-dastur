print("=" * 16)
print("oddiy kalkulyator")
print("—" * 16)

# birinchi son

son1 = float(input("birinchi sonni kiriting: "))

# amal tanlash:

print("\nQaysi amalni bajarmoqchisiz? ")
print("1. Qo'shish (+)")
print("2. Ayirish (-)")
print("3. Ko'paytirish (*)")
print("4. Bo'lish (/)")

amal = input("\nRaqamini kiriting! (1/2/3/4): ")

# 2-son

son2 = float(input("ikkinchi sonni kiriting: "))

# Hisoblash 

if amal == "1":
    natija = son1 + son2
    print(f"\n Natija: {son1} + {son2} = {natija} ")
elif amal == "2":
    natija = son1 - son2
    print(f"\n✅ Natija: {son1} - {son2} = {natija}")
elif amal == "3":
    natija = son1 * son2
    print(f"\n✅ Natija: {son1} × {son2} = {natija}")
elif amal == "4":
    if son2 != 0:
        natija = son1 / son2
        print(f"\n✅ Natija: {son1} ÷ {son2} = {natija}")
    else:
        print("\n❌ Xato! 0ga bo'lish mumkin emas")
else:
    print("\n❌ Noto'g'ri amal tanlandi!")

