#!/usr/bin/env python
# coding: utf-8

# #Employee Data Analysis
# ## Week 1 Assessment - Task 4

# #Load the employee dataset

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv("../data/employees.csv")
print("Employee Dataset:")
print(df)


# #Explore the Dataset

# In[2]:


print("Dataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nDepartment-wise Employee Count:")
print(df["department"].value_counts())


# ##Department-wise Salary analysis

# In[3]:


department_analysis=df.groupby("department").agg(employee_count=("id","count"),
                                                 average_salary=("salary","mean"),
                                                 maximum_salary=("salary","max"))
print(department_analysis)


# #Measure execution time using %timeit

# In[4]:


get_ipython().run_line_magic('timeit', 'df.groupby("department")["salary"].mean()')


# ##Key Findings
# 1. The dataset contains 8 employees across 4 departments.
# 2. IT has the highest employee count with 3 employees.
# 3. Finance has the highest average salary of 90,000.
# 4, Sales has the lowest average salary of 41,000.
# 5. Department-wise average salary calculatin takes approximately 328 microseconds.
