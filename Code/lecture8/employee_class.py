class Employee:
    def __init__(self, name, age):
        self.name, self.age = name, age

    def __repr__(self):
        class_name = self.__class__.__name__
        return f"{class_name}, name = {self.name}, age = {self.age}"


class Intern(Employee):
    def __init__(self, name, age, school, study_program):
        super().__init__(name, age)
        self.school, self.study_program = school, study_program

    def __repr__(self):
        base_repr = super().__repr__()
        return f"{base_repr}, school = {self.school}, study_program = {self.study_program}"

    def ask_about_Amys_cats(self):
        if self.school == 'BHT' and self.study_program == 'Data Engineering':
            print('Ask Amy about her cats, meow')

employee = Employee('Anna', 30)
intern = Intern('Bob', 20, 'BHT', 'Data Engineering')

print(employee)
print(intern)
intern.ask_about_Amys_cats()