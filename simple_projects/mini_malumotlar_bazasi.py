def foydalanuvchi_qoshish():
    pass

def asosiy_menyu():
    print("""
1.Yangi foydalanuvchi qo'shish
2.Barcha foydalanuvchilari ko'rsatish
3.Dasturni yakunlash
    """)
    tanlov = int(input("Tanlovni kiriting: "))
    if tanlov==1:
        foydalanuvchi_qoshish()
asosiy_menyu()