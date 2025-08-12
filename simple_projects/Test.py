# Habib Mustafoqulov
# +998770937007
# Toq 10:00 12:00

users = {}

def userni_tekshirish():
    login = input("Loginni kiriting: ")
    password = input("Parolni kiriting: ")

    if login in users:
        if password == users[login]:
            todo_menu()
        else:
            print("Parol noto‘g‘ri!")
            asosiy_menu()
    else:
        print("Login yoki parol noto'g'ri")
        asosiy_menu()

royhat=[]
def todo_menu():
    print("<===============ToDo Menyu=======================>")
    print("""
1.Ro'yhatni ko'rish.
2.Vazifa qo'shish.
3.Vazifani o'chirish.
4.Chiqish.
    """)
    tanlov=int(input("Tanlov qiling[1-4]: "))
    if tanlov==1:
        print("Sizning vazifalaringiz:")
        if len(royhat)==0:
            print("Hozircha vazifalar yo'q.")
        else:
            for i in range(len(royhat)):
                print(f" {royhat[i]}")
        todo_menu()
    elif tanlov==2:
        royhat.append(input("Yangi vazifani kiriting: "))
        print("Vazifa qo'shildi!")
        todo_menu()
    elif tanlov==3:
        for i in range(len(royhat)):
            print(royhat[i])
        a=int(input("Qaysi birini o'chirmoqchisiz(son)?: "))
        royhat.remove(royhat[a-1])
        print("Vazifa o'chirildi!")
        todo_menu()
    elif tanlov==4:
        asosiy_menu()
    else:
        print("Bunday qiymat mavjud emas!")
        todo_menu()

def registration():
    print("<======================Ro'yhatdan o'tish====================>")
    new_login = input("Yangi loginni kiriting: ")
    new_password = input("Yangi parolni kiriting: ")
    password_2=input("Parolni qayta kiriting: ")
    if new_password==password_2:
        users.setdefault(new_login, new_password)
        print("Siz ro'yhatdan o'tdingiz!")
        asosiy_menu()
    else:
        print("Parolni qayta kiritishda xato bor")
        asosiy_menu()


def asosiy_menu():
    print("<====================Asosiy Menu================>")
    print("""
1. Ro'yhatdan o'tish.
2. Kirish.
3. Chiqish.
    """)
    tanlov = int(input("Tanlovni kiriting (1-3): "))
    if tanlov == 1:
        registration()
        asosiy_menu()
    elif tanlov == 2:
        userni_tekshirish()
        todo_menu()
        asosiy_menu()
    elif tanlov == 3:
        print("Siz dasturdan chiqdingiz!")
        exit()
    else:
        print("Bunday qiymat mavjud emas!")
        asosiy_menu()

asosiy_menu()





















































































