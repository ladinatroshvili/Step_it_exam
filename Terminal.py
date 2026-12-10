loan = 5000.0  # წინასწარ დამტკიცებული სესხის ოდენობა
def read_users(): # ფუნქცია რომელიც კითხულობს მომხმარებლების ინფორმაციას ფაილიდან და აბრუნებს მას ლისტის სახით
    users = []
    try:
        with open("users.txt", "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line != "":
                    parts = line.split(",")
                    if len(parts) > 3:          
                        debt = float(parts[3])
                    else:
                        debt = 0.0
                    users.append([parts[0], parts[1], float(parts[2]), debt])
    except FileNotFoundError:
        pass
    return users


def write_users(users): # ფუნქცია რომელიც წერს მომხმარებლების ინფორმაციას ფაილში ლისტის სახით
    with open("users.txt", "w", encoding="utf-8") as file:
        for user in users:
            file.write(user[0] + "," + user[1] + "," + str(user[2]) + "," + str(user[3]) + "\n")


def register(users): # ფუნქცია რომელიც არეგისტრირებს მომხმარებლებს, ამოწმებს სწორია თუ არა მონაცემები და წერს სიაში
    name = input("შეიყვანეთ სახელი: ").strip()
    password = input("შეიყვანეთ პაროლი: ").strip()

    if name == "" or password == "" or "," in name or "," in password or len(password) < 6 or password == name or "." in password or "." in name:
        print("სახელი და პაროლი არ უნდა იყოს ცარიელი და არ უნდა შეიცავდეს მძიმეს ან წერტილს. პაროლი უნდა იყოს მინიმუმ 6 სიმბოლო  და არ უნდა ემთხვეოდეს სახელს.")
        return

    for user in users:
        if user[0] == name:
            print("ასეთი მომხმარებელი უკვე არსებობს.")
            return

    users.append([name, password, 0.0, 0.0])  # მეოთხე 0.0 = დავალიანება. თუ ყველაფერი რიგზეა ამატებს სიაში  მომხმარებელს, პაროლს და ბალანსს.
    write_users(users)
    print("რეგისტრაცია დასრულდა.")


def login(users): # ფუნქცია რომელსაც შეყავს მომხმარებელი სისტემაში.
    name = input("სახელი: ").strip()
    password = input("პაროლი: ").strip()

    for user in users:
        if user[0] == name and user[1] == password:
            print("კეთილი იყოს თქვენი მობრძანება, " + name + "!")
            return user

    print("სახელი ან პაროლი არასწორია.")
    return None


def account_menu(users, user): # მენიუს ფუნქციონალი
    while True:
        print("\n1. ბალანსის შემოწმება")
        print("2. თანხის შეტანა")
        print("3. თანხის გატანა")
        print('4. წინასწარ დამტკიცებული სესხის აღება')
        print('5. სესხის  გადახდა')
        print("6. პაროლის შეცვლა")
        print("0. გასვლა")
        choice = input("არჩევანი: ")

        if choice == "1":
            
            print("თქვენი ბალანსია:", user[2])
        elif choice == "2":
            try:
                amount = float(input("რამდენის შეტანა გსურთ: "))
                if amount > 0:
                    user[2] = user[2] + amount
                    write_users(users)  # ცვლილებას ფაილში ვინახავ
                    print("თანხა შეტანილია. ბალანსი:", user[2])
                else:
                    print("თანხა უნდა იყოს 0-ზე მეტი.")
            except ValueError:
                print("შეიყვანეთ რიცხვი.")

        elif choice == "3":
            try:
                print(f'თქვენი ბალანსია {user[2]}')
                amount = float(input("რამდენის გატანა გსურთ: "))
                commission = amount * 0.01
                total = amount + commission

                if amount <= 0:
                    print("\n" + "თანხა უნდა იყოს 0-ზე მეტი.")
                elif total > user[2]:                     # ვამოწმებთ თანხას + საკომისიოს
                    print("ბალანსი არ გყოფნით.")
                else:
                    user[2] = user[2] - total             # ერთხელ ვაკლებთ ორივეს
                    write_users(users)
                    print("თანხა გატანილია. ბალანსი:", user[2])
            except ValueError:
                print("შეიყვანეთ რიცხვი.")

        elif choice == "4":
            try:

                input_exit = input("გსურთ სესხის აღება? (კი/არა): ").strip().lower()
                if input_exit == "არა":
                    print("სესხის აღება შეჩერებულია.")
                    continue
                if input_exit != "კი":
                    continue
                available = loan - user[3]  # ამ მომხმარებლის დარჩენილი ლიმიტი
                amount = float(input(f"თქვენ გაქვთ წინასწარ დამტკიცებული სესხი:{available} რამდენის აღება გსურთ: "))

                # 1. ჯერ ვამოწმებთ, ლიმიტი ხომ არ ამოიწურა
                if available <= 0:
                    print("თქვენი სესხის ლიმიტი ამოწურულია.")
                # 2. შემდეგ ვამოწმებთ, ზედმეტს ხომ არ ითხოვს
                elif amount > available:
                    print(f"თქვენ შეგიძლიათ გაიაქტიუროთ მაქსიმუმ {available}.")
                # 3. თანხა 0-ზე მეტი უნდა იყოს
                elif amount <= 0:
                    print("თანხა უნდა იყოს 0-ზე მეტი.")
                # 4. თუ ყველაფერი რიგზეა, მხოლოდ მაშინ ვაძლევთ სესხს
                else:
                    user[3] = user[3] + amount  # დავალიანება იზრდება
                    user[2] = user[2] + amount
                    write_users(users)
                    print("სესხი აღებულია. ბალანსი:", user[2])
                    print(f"დარჩენილი სესხის ლიმიტი: {loan - user[3]}")
            except ValueError:
                print("შეიყვანეთ რიცხვი.")

        elif choice == "5":
            try:
                debt = user[3]  # ამ მომხმარებლის დავალიანება

                if debt <= 0:
                    print("თქვენ სესხი არ გაქვთ.")
                else:
                    amount = float(input(f"თქვენი დავალიანებაა: {debt}. რამდენის გადახდა გსურთ: "))

                    if amount <= 0:
                        print("თანხა უნდა იყოს 0-ზე მეტი.")
                    elif amount > debt:
                        print(f"ბალანსზე არასაკმარისი თანხაა. ბალანსი:{user[2]} გადასახდელი თანხა: {debt}")
                    elif amount > user[2]:
                        print("არ გაქვთ საკმარისი ბალანსი.")
                    else:
                        user[2] = user[2] - amount
                        user[3] = user[3] - amount  # დავალიანება მცირდება
                        write_users(users)
                        print("სესხი გადახდილია. ბალანსი:", user[2])
                        print(f"დარჩენილი დავალიანება: {user[3]}")
            except ValueError:
                print("შეიყვანეთ რიცხვი.")

        elif choice == "6":
            try:
                verify_password = input("გთხოვთ შეიყვანოთ თქვენი მიმდინარე პაროლი: ").strip()
                if verify_password != user[1]:
                    print("პაროლი არასწორია.")
                    continue  # ვბრუნდებით მენიუში
                new_password = input("შეიყვანეთ ახალი პაროლი: ").strip()

                while new_password == "":
                    print("პაროლი არ უნდა იყოს ცარიელი.")
                    new_password = input("შეიყვანეთ ახალი პაროლი: ").strip()
                if new_password == user[1]:
                    print("ახალი პაროლი არ უნდა ემთხვეოდეს ძველს.")
                elif len(new_password) < 6:
                    print("პაროლი უნდა იყოს მინიმუმ 6 სიმბოლდისგან შემდგარი.")
                elif ',' in new_password:
                    print("პაროლი არ უნდა შეიცავდეს მძიმეს.")
                else:
                    user[1] = new_password
                    write_users(users)
                    print("პაროლი შეცვლილია.")
            except Exception as e:
                print("შეცდომა პაროლის შეცვლისას:", e)
        elif choice == '0':
            print("გასვლა...")
            break

        else:
            print("არასწორი არჩევანი.")


def main():
    
    users = read_users()

    while True:
        print("\n===== ბანკომატი =====")
        print("1. რეგისტრაცია")
        print("2. შესვლა")
        print("0. გასვლა")
        choice = input("არჩევანი: ")

        if choice == "1":
            register(users)
        elif choice == "2":
            user = login(users)
            if user is not None:
                account_menu(users, user)
        elif choice == "0":
            print("ნახვამდის!")
            break
        else:
            print("არასწორი არჩევანი.")

main()
