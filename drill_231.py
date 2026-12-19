class Employee:
    name = "Jay"
    _salary = 50000
    __employee_id = 202

    def display_details(self):
        print(self.name)
        print(self._salary)
        print(self.__employee_id)

e = Employee()
e.display_details()















