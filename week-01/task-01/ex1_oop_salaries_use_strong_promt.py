from abc import ABC, abstractmethod


class Employee(ABC):
    """الكلاس المجرد الأساسي الذي يحدد العقد البرمجي لجميع أنواع الموظفين."""

    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def calculate_salary(self) -> float:
        """دالة مجردة يجب على كل كلاس ابن تنفيذها لحساب الراتب."""
        pass


class FullTimeEmployee(Employee):
    HOURLY_RATE = 25
    FIXED_BONUS = 500

    def __init__(self, name: str, hours: float) -> None:
        super().__init__(name)
        self.hours = hours

    def calculate_salary(self) -> float:
        return (self.hours * self.HOURLY_RATE) + self.FIXED_BONUS


class PartTimeEmployee(Employee):
    HOURLY_RATE = 20

    def __init__(self, name: str, hours: float) -> None:
        super().__init__(name)
        self.hours = hours

    def calculate_salary(self) -> float:
        return self.hours * self.HOURLY_RATE


class FreelanceEmployee(Employee):
    """نوع جديد أُضيف دون تعديل الكلاسات السابقة أو منطق حساب الرواتب."""

    def __init__(self, name: str, projects_completed: int, rate_per_project: float) -> None:
        super().__init__(name)
        self.projects_completed = projects_completed
        self.rate_per_project = rate_per_project

    def calculate_salary(self) -> float:
        return self.projects_completed * self.rate_per_project


def print_salaries(employees: list[Employee]) -> None:
    """تطبق مبدأ Polymorphism لحساب وطباعة الرواتب دون الحاجة لجمل if/else."""
    for emp in employees:
        print(f"{emp.name}: {emp.calculate_salary()}")


if __name__ == "__main__":
    employees: list[Employee] = [
        FullTimeEmployee("Ahmad", hours=160),
        PartTimeEmployee("Sarah", hours=80),
        FullTimeEmployee("Omar", hours=150),
        FreelanceEmployee("Khaled", projects_completed=3, rate_per_project=1200),
    ]

    print_salaries(employees)