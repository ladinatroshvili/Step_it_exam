class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def name(self):
        return self._name
   

    @name.setter
    def name(self, value):
        value = value.strip()
        if not value:
            raise ValueError("გთხოვთ შეავსოთ სახელის ველი.")
        if not value.replace(" ", "").isalpha():
            raise ValueError("სახელის ველი  უნდა შეიცავდეს აუცილებლად მხოლოდ ასოებს.")
        self._name = value
    
    
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int):
            raise TypeError("ასაკი უნდა იყოს მთელი რიცხვი.")
        if value < 0:
            raise ValueError("ასაკი არ შეიძლება იყოს უარყოფითი.")
        if value > 60:
            raise ValueError("ასაკი არ შეიძლება იყოს 60-ზე მეტი.")
        if value < 18:
            raise ValueError("ასაკი არ შეიძლება იყოს 18-ზე ნაკლები.")
        self._age = value

    def display_info(self):
        return f"სახელი: {self.name}, ასაკი: {self.age}"


class Student(Person):
    MIN_GPA = 1.0
    MAX_GPA = 4.0

    def __init__(self, name, age, roll_number, gpa):
        super().__init__(name, age)
        self.roll_number = roll_number
        self.gpa = gpa

    @property
    def roll_number(self):
        return self._roll_number

    @roll_number.setter
    def roll_number(self, value):
        if not isinstance(value, int):
            raise TypeError("სიის ნომერი უნდა იყოს მთელი რიცხვი.")
        if value <= 0:
            raise ValueError("სიის ნომერი უნდა იყოს 0 ზე მეტი .")
        self._roll_number = value

    @property
    def gpa(self):
        return self._gpa

    @gpa.setter
    def gpa(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("GPA უნდა იყოს აუცილებლად მხოლოდ რიცხვი.")
        if value < self.MIN_GPA or value > self.MAX_GPA:
            raise ValueError(f"GPA უნდა იყოს {self.MIN_GPA} და {self.MAX_GPA} შორის.")
        self._gpa = float(value)


    def display_info(self):
        base_info = super().display_info()
        return f"{base_info}, სიის ნომერი: {self.roll_number}, GPA: {self.gpa}"

class StudentManager:
    def __init__(self):
        self._students = [Student("ლადი", 30, 1, 3.5), Student("თამუნა", 22, 2, 3.8), Student("გიორგი", 19, 3, 3.2)]


    def find_by_roll(self, roll_number):
        for student in self._students:
            if student.roll_number == roll_number:
                return student
        return None

    def add_student(self, student):
        if self.find_by_roll(student.roll_number):
            raise ValueError("ამ სიის ნომრით სტუდენტი უკვე არსებობს.")
        self._students.append(student)

    def get_all_students(self):
        return list(self._students) 

    def update_gpa(self, roll_number, new_gpa):
        student = self.find_by_roll(roll_number)
        if  student is None:
            raise ValueError("ამ ნომრით სტუდენტი ვერ მოიძებნა.")
        student.gpa = new_gpa

def read_int(question):
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("გთხოვთ შეიყვანოთ მთელი რიცხვი.")


def read_float(question):
    while True:
        try:
            return float(input(question))
        except ValueError:
            print("გთხოვთ შეიყვანოთ ზუსტი რიცხვი.(მაგალითად 3.5)")


def add_student_menu(manager):
    name = input("შეიყვანეთ სახელი: ").strip()
    age = read_int("შეიყვანეთ ასაკი: ")
    roll_number = read_int("შეიყვანეთ სიის ნომერი: ")
    gpa = read_float("შეიყვანეთ GPA: ")

    try:
        student = Student(name, age, roll_number, gpa)
        manager.add_student(student)
        print("სტუდენტი წარმატებით დაემატა.")
    except (ValueError, TypeError) as e:
        print(f"შეცდომა: {e}")

def view_students_menu(manager):
    students = manager.get_all_students()
    if not students:
        print("სტუდენტი არ მოიძებნა.")
        return
    for student in students:
        print(student.display_info())

def update_gpa_menu(manager):
    roll_number = read_int("შეიყვანეთ სიის ნომერი GPA განახლებისთვის:")
    student = manager.find_by_roll(roll_number)  
    if not manager.find_by_roll(roll_number):
        print("სტუდენტი ვერ მოიძებნა.")
        return
    new_gpa = read_float(f"შეიყვანეთ ახალი GPA,მიმდინარე GPA არის {student.gpa}: ")

    try:
        manager.update_gpa(roll_number, new_gpa)
        print("GPA წარმატებით განახლდა.")
    except ValueError as e:
        print(f"შეცდომა: {e}")

def search_student_menu(manager):
    roll_number = read_int("შეიყვანეთ სიის ნომერი სტუდენტის საპოვნელად: ")
    student = manager.find_by_roll(roll_number)
    if student:
        print(student.display_info())
    else:
        print("სტუდენტი ვერ მოიძებნა.")

def main():
    manager = StudentManager()
    while True:
        print("\nსტუდენტების მართვის სისტემა")
        print("1. სტუდენტის დამატება")
        print("2. სტუდენტების ნახვა")
        print("3. GPA განახლება")
        print("4. სტუდენტის ძებნა სიის ნომრით")
        print("5. გასვლა")

        choice = input("აირჩიეთ რიცხვი: ").strip()

        if choice == "1":
            add_student_menu(manager)
        elif choice == "2":
            view_students_menu(manager)
        elif choice == "3":
            update_gpa_menu(manager)
        elif choice == "4":
            search_student_menu(manager)
        elif choice == "5":
            print("გამოსვლა...")
            break
        else:
            print("არასწორი არჩევანი, სცადეთ თავიდან.")

main()