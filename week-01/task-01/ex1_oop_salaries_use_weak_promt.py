from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name: str, hours: float):
        self.name = name
        self.hours = hours

    @abstractmethod
    def calculate_salary(self) -> float:
        pass


class FullTimeEmployee(Employee):
    HOURLY_RATE = 25
    BONUS = 500

    def calculate_salary(self) -> float:
        return self.hours * self.HOURLY_RATE + self.BONUS


class PartTimeEmployee(Employee):
    HOURLY_RATE = 20

    def calculate_salary(self) -> float:
        return self.hours * self.HOURLY_RATE


class Payroll:
    def __init__(self, employees: list[Employee]):
        self.employees = employees

    def print_salaries(self) -> None:
        for employee in self.employees:
            print(employee.name, employee.calculate_salary())


if __name__ == "__main__":
    employees = [
        FullTimeEmployee("Ahmad", 160),
        PartTimeEmployee("Sarah", 80),
        FullTimeEmployee("Omar", 150),
    ]

    payroll = Payroll(employees)
    payroll.print_salaries()