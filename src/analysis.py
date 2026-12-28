import pandas as pd
import os

#Load employee dataset
file_path=os.path.join(os.path.dirname(__file__),"..","data","employees.csv")
df=pd.read_csv(file_path)

#Display employee details
print("Employee Data:")
print(df)

#Department-wise employee count
print("\nDepartment-wise Employee Count:")
print(df["department"].value_counts())

#Department-wise average salary
print("\nDepartment-wise Average Salary:")
print(df.groupby("department")["salary"].mean())

#Highest paid employee
print("\nHighest Paid Employee:")
print(df.loc[df["salary"].idxmax()])

#Department-wise maximum salary
print("\nDepartment-wise Maximum Salary:")
print(df.groupby("department")["salary"].max())

#Total Salary by department
print("\nDepartment-wise Total Salary:")
print(df.groupby("department")["salary"].sum())

import matplotlib.pyplot as plt
#Department-wise employee count chart
department_count=df["department"].value_counts()
plt.bar(department_count.index,department_count.values)
plt.title("Employees count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.show()
plt.savefig("reports/department_employee_count.png")