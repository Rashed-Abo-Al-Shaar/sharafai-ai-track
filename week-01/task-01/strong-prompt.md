بما انك مهندس برمجيات محترف اختصاص تنظيم وتحسين جودة اكواد بايثون
استخدم مبدأ oop لتحسين الكود في الاسفل واتبع ما يلي:
انشئ abstcat class باسم Employee
وضع داخله الدالة الخاصة بحساب الرواتب باسم calculate_salary
ثم استخدم مبدأ الوراثة وانشئ كلاسين الاول باسم FullTimeEmployee والاخر باسم PartTimeEmployee اجعلهم يرثون من اكلاس المجرد Employee
واستخدم مبدأ Polymorphism لاعادة استخدام الدالة من الكلاس المجرد في الكلاسين الابناء 
واضف نوع جديد من الموظفين دون المحافظة على هيكلية الكود
# Exercise 1 — OOP & Refactoring
# Goal: write an engineered prompt (T-C-R-E-I) that refactors this code into clean OOP.

emp_names = ["Ahmad", "Sarah", "Omar"]
emp_types = ["FullTime", "PartTime", "FullTime"]
emp_hours = [160, 80, 150]

def calc_salaries():
    for i in range(len(emp_names)):
        if emp_types[i] == "FullTime":
            print(emp_names[i], emp_hours[i] * 25 + 500)
        else:
            print(emp_names[i], emp_hours[i] * 20)

calc_salaries()