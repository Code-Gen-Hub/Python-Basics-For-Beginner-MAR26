# This is comment / sticky note
# 1. variable
# variable_name = value
a = 'hello world!'
print(a) # print() show output under output panel / display output
_my123_n_ame123_ = 'Connie'

# 2. data types (4)
# a) string
sentence = '123'
# b) integer - whole number
age = 20
# c) float - number with decimal place
price = 129.9
# d) boolean - true / false
is_student = True

print(sentence, age, price, is_student)
print()

# 3. input & output
name = input('Please enter your name: ')
print(name)

# -----------------------------------------------

# Operators
# 1. arithmetic (mathematics / calculation)
print(10 + 5) # addition
print(10 - 5) # subtraction
print(10 * 5) # multiplication
print(10 / 5) # division
print(10 // 5) # floor division

# 2. comparison
print(10 == 10) # equal to
print(10 != 11) # not equal to
print(10 >= 5) # greater than / equal to
print(10 <= 5) # less than / equal to

# 3. logical (decision making)

# ------------------------------------------------

# Conditional Statement
# if, elif, else

# 1. using variable to define registered info
username = 'connie123'
password = '123456'

# 2. input login info
input_username = input('Enter your username: ')
input_password = input('Enter your password: ')

if input_username == username and input_password == password:
  print('login successful!')
else:
  print('login failed!')
