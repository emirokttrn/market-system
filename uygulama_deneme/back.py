
from datetime import date

class PRODUCT:
    def __init__(self, product_name,product_price,product_code,product_category):
        self.product_name = product_name
        self.product_price = product_price
        self.product_code = product_code
        self.product_category = product_category
    def show_product(self):
        return f'Product Name: {self.product_name} product_price: {self.product_price} product_code: {self.product_code} product_category: {self.product_category}'
class Inventory:
    def __init__(self):
        self.inventory = []
    def add_product(self, product: PRODUCT ):
        self.inventory.append(product)
    def delete_product(self, code ):
        for p in self.inventory:
            if p.product_code == code:
                self.inventory.remove(p)
        return True

    def show_inventory(self):
        for p in self.inventory:
            print(p.show_product())
class department:
    def __init__(self,name,surname,address,position):
        gecmis_tarih=date.today()
        bugun=date.today()
        self.name = name
        self.surname = surname
        self.position = position
        self.address = address

        self.email=name+surname+"@gmail.com"

    def show_worker(self):
        return f"name: {self.name} surname: {self.surname} address: {self.address} position: {self.position}"
class employeer(department):
    def __init__(self, name, surname, address, position, salary, work_time):
        super().__init__(name, surname, address, position)
        self.salary = salary
        self.work_time = work_time
        self.extra_cost = 100
        self.less_cost = 100
        self.new_salary = salary

    def calculate_salary(self):
        for w_time in self.work_time:
            if w_time > 10:
                extra_hours = w_time - 10
                extra_income_salary = extra_hours * self.extra_cost
                self.new_salary = self.salary + extra_income_salary
                print(
                    f"new_salary: {self.new_salary} "
                    f"and extra_income_salary: {extra_income_salary}, extra hours {extra_hours}"
                )
            elif 8 <= w_time <= 10:
                print(f"normal {self.salary}")
                self.new_salary = self.salary
            else:
                less_hours = 10 - w_time
                self.new_salary = self.salary - (less_hours * self.less_cost)
                print(f"new_salary: {self.new_salary} and less hours {less_hours}")


class manager(department):
    def __init__(self, name, surname, address, position, salary, work_time):
        super().__init__(name, surname, address, position)
        self.salary = salary
        self.work_time = work_time
        self.extra_cost = 200
        self.less_cost = 200
        self.new_salary = salary

    def calculate_salary(self):
        for w_time in self.work_time:
            if w_time > 10:
                extra_hours = w_time - 10
                extra_income_salary = extra_hours * self.extra_cost
                self.new_salary = self.salary + extra_income_salary
                print(
                    f"new_salary: {self.new_salary} and extra_income_salary: {extra_income_salary}, extra hours {extra_hours}"
                )
            elif 8 <= w_time <= 10:
                print(f"normal {self.salary}")
                self.new_salary = self.salary
            else:
                less_hours = 10 - w_time
                self.new_salary = self.salary - (less_hours * self.less_cost)
                print(f"new_salary: {self.new_salary} and less hours {less_hours}")