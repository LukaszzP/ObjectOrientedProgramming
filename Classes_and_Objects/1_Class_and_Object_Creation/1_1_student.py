class Student:
    def __init__(self, name, age, major):
        self.name = name
        self.age = age
        self.major = major

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}, Major: {self.major}")


def main():
    student1 = Student("Alice", 20, "Computer Science")
    student2 = Student("Bob", 21, "Mathematics")
    student3 = Student("Charlie", 19, "Physics")

    print("Students list:")
    student1.display_info()
    student2.display_info()
    student3.display_info()


if __name__ == "__main__":
    main()
