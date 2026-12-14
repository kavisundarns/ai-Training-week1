#!/usr/bin/env python
# coding: utf-8

# # Task 3 - Terminal, VS Code and Jupyter
# 
# ## Performance Comparison
# List Comprehension vs For Loop

# %timeit [i*i for i in range(1000)]

# 

# In[1]:


get_ipython().run_cell_magic('timeit', '', 'result = []\nfor i in range(1000):\n    result.append(i*i)\n')


# ## Grep Command Explanation
# 
# The grep command searches for Chennai in employees.csv.
# The -i option makes the search case-insensitive.
# It returns three matching employee records.
# 
# ## Performance Comparison
# 
# The timeit command measures the execution time of Python code.
# List comprehension and for loop perform the same calculation.
# The measured execution times help compare their performance.
# 
# ## Jupyter Notebook vs Python File
# 
# 1. Jupyter Notebook is useful for interactive data analysis.
# 2. Notebooks support code, documentation and visualizations.
# 3. Python files are suitable for application development.
# 4. Python files are preferred for automation and reusable scripts.

# 
