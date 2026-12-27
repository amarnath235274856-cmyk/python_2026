# 1. String Introduction:
name="amarnath"
print(name)
print(type(name))

sample_1=""
print(sample_1)
print(type(sample_1))

sample_2=set()
print(sample_2)
print(type(sample_2))


# indexing
name="amarnath"
result=name[0]
print(result)
result_1=name[6]
print(result_1)

# slicing
# forward positive and negative
name="amarnath sairam"
print(len(name))
print(name[0:9])
print(name[9:17])

print(name[-6:])
print(name[-16:-7])


# backward positive and negative 
name="amarnath sairam"
print(len(name))
print(name[8:16:-1])

# print(name[16:8:-1])

# print(name[-6:])
# print(name[-16:-7])


# upper
name="amarnath"
result=name.upper()
print(result)

# lower
name="amarnath"
result=name.lower()
print(result)

# count
name="amarnath is silent boy"
result=name.count('i')
print(result)

# 3. strip()
name="     amarnath is silent boy      "
result=name.strip()
print(result)

# lstrip
name="     amarnath is silent boy      "
result=name.lstrip()
print(result)

# rstrip
name="     amarnath is silent boy      "
result=name.rstrip()
print(result)

# split
name="amarnath, is, silent, boy"
result=name.split(", ")
print(result)

# replace
original_string="amarnath is good boy"
result=original_string.replace('good','silent')
print(result)

# startswith() and endswith()
original_string="amarnath is good boy"
result=original_string.startswith("amar")
print(result)

original_string="amarnath is good boy"
result=original_string.endswith("boy")
print(result)

# find() and index()
original_string="amarnath is good boy"
result=original_string.find('i')
print(result)

original_string="amarnath is good boy"
result=original_string.index('i')
print(result)

#  capitalize()
original_string="amarnath is good boy"
result=original_string.capitalize()
print(result)

# 9. isdigit() and isalpha()
numbers="12345"
name="amarnath"
result=numbers.isdigit()
print(result)
result_1=name.isalpha()
print(result_1)

# join
original_string="amarnath, is, good, boy"
result=" ".join(original_string)
print(result)


# f-strings
name="amarnath"
print(f"name is {name}")


# Coding Exercise : 
# Problem:
# You are given a string 
# Example:
# sentence . Print the characters at even indices.
# sentence = "Python is amazing"
# # Output: "Pto saaig"
sentence = "Python is amazing"
print(sentence[::-1])

# Problem:
# You are given a string 
# s . Replace all spaces in the string with underscores (
# and print the modified string.
# Example:
# s = "Python is fun and powerful"
# # Output: "Python_is_fun_and_powerful"
s = "Python is fun and powerful"
modified_string=s.replace("Python is fun and powerful","Python_is_fun_and_powerful")
print(modified_string)


# Problem:
# You are given a string 
# s . Capitalize the first letter of each word in the string 
# and print the modified string.
# Example:
# s = "python programming is fun"
# # Output: "Python Programming Is Fun"
s = "python programming is fun"
result=s.title()
print(result)

s = "python programming is fun"
result=s.replace("python programming is fun","Python Programming Is Fun")
print(result)