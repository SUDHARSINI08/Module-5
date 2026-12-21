class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department

    def getEmployeeDetails(self):
        print("Name:", self.getName())
        print("Age:", self.getAge())
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print("Name:", self.getName())
        print("Age:", self.getAge())
        print("Patient ID:", self.patient_id)
        print("Disease:", self.disease)

print("Enter Employee Details")
e_name = input("Enter name: ")
e_age = int(input("Enter age: "))
e_id = input("Enter employee ID: ")
e_dept = input("Enter department: ")

print("\nEnter Patient Details")
p_name = input("Enter name: ")
p_age = int(input("Enter age: "))
p_id = input("Enter patient ID: ")
p_dis = input("Enter disease: ")

emp = Employee(e_name, e_age, e_id, e_dept)
pat = Patient(p_name, p_age, p_id, p_dis)

print("\n--- Employee Details ---")
emp.getEmployeeDetails()
print("\n--- Patient Details ---")
pat.getPatientDetails()
