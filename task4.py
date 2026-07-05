employees = [
{"name": "Олена", "department": "Marketing", "salary":
25000},
{"name": "Ігор", "department": "IT", "salary": 55000},
{"name": "Наталія", "department": "Marketing", "salary":
28000},
{"name": "Олег", "department": "HR", "salary": 22000},
{"name": "Андрій", "department": "IT", "salary": 48000},
{"name": "Марія", "department": "IT", "salary": 52000},
]
def get_department_stats(employee_list, target_dept):
    filtered_employee_list = []
    filtered_salaries_list = []
    for employee in employee_list:
        if employee["department"] == target_dept:
            filtered_employee_list.append(employee)
            filtered_salaries_list.append(employee["salary"])
    avg = sum(filtered_salaries_list) / len(filtered_employee_list)
    best_employee = max(filtered_salaries_list)
    best_employee_name = ""
    for employee in filtered_employee_list:
        if employee["salary"] == best_employee:
            best_employee_name = employee["name"]
    return {
        "department": target_dept,
        "average_salary": round(avg,2),
        "top_earner": best_employee_name,
        "count": len(filtered_employee_list)
    }
print(get_department_stats(employees,"IT"))
print(get_department_stats(employees,"Marketing"))
