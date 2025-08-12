kartalar = {}

def bankomat_menu(parol):
    print("""
    === BANKOMAT ===
1. Balansni ko'rish
2. Balansni to'ldirish
3. Pul yechish
4. Ortga (Asosiy menyu)""")
    tanlov = int(input("Tanlovingizni kiriting (1-4): "))
    if tanlov==1:
        print(f"Sizning hisobingizdagi balance: {kartalar[parol]}")
        bankomat_menu(parol)
    elif tanlov==2:
        money = int(input("Qancha pul qo'shmoqchisiz? "))
        kartalar[parol] += money
        print("Balans to‘ldirildi.")
        bankomat_menu(parol)
    elif tanlov==3:
        money = int(input("Qancha pul yechmoqchisiz?"))
        kartalar[parol] -= money
        print("Pul yechildi.")
        bankomat_menu(parol)
    elif tanlov==4:
        asosiy_menu()


def bankomatga_kirish():
    parol =input("Karta parolingizni kiriting: ")
    if parol in kartalar:
        print("Karta topildi!")
        bankomat_menu(parol)
    else:
        print("Bunday karta mavjud emas!")
        asosiy_menu()

def bankka_kirish():
    print("""
    === BANK MENYUSI ===
1.✍️ Parolni qo'lda kiritib karta ochish.
2.🔐 Avtomatik parol bilan karta ochish.""")
    tanlov = int(input("Tanlang (1-2):"))
    if tanlov==1:
        new_parol = input("Yangi karta parolini kiriting: ")
        kartalar.setdefault(new_parol, 0)
        print(f"Yangi karta yaratildi! Parol: {new_parol}")
        asosiy_menu()
    elif tanlov==2:
        import random
        new_parol = str(random.randint(1000, 9999))
        kartalar.setdefault(new_parol, 0)
        print(f"Siz yangi karta yaratdingiz! Parol: {new_parol}")
        asosiy_menu()


def asosiy_menu():
    print("=== ASOSIY MENYU ===")
    print("1. 🏧 Bankomat")
    print("2. 🏦 Bank ")
    print("3. ❌ Dasturdan chiqish ")
    tanlov = int(input("Tanlang (1-3): "))

    if tanlov==1:
        bankomatga_kirish()
    elif tanlov==2:
        bankka_kirish()
    elif tanlov==3:
        print("Siz dasturdan chiqdingiz!")
        exit()

asosiy_menu()