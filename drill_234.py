class Employee:
    def __init__(self, name, _salary, __employee_id):
        self.name = name
        self._salary = _salary
        self.__employee_id = __employee_id
    def display_details(self):
        print(self.name)
        print(self._salary)
        print(self.__employee_id)
    def get_employee_id(self):
        return self.__employee_id
    
class Manager(Employee):
    def __init__(self, name, _salary, __employee_id, _department):
        super().__init__(name, _salary, __employee_id)
        self._department = _department
    def display_manager_details(self):
        print(self.name)
        print(self._salary)
        print(self.get_employee_id())
        print(self._department)


m = Manager("Jay", 75000, 101, "Engineering")

m.display_details()
m.display_manager_details()


















