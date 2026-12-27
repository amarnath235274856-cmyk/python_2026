# file handling
result=open("filehandling.txt",mode="r")
read_data=result.read()
print(read_data)
result.close()

result=open("filehandling.txt",mode="r")
read_data=result.readline()
print(read_data)
result.close()

result=open("filehandling.txt",mode="r")
read_data=result.readlines()
print(read_data)
result.close()

result=open("filehandling.txt",mode="a")
read_data=result.write("\n hello every one this is your amar !")
# print(read_data)
result.close()

result=open("filehandling1.txt",mode="a")
read_data=result.writelines("\n hello every one this is your amar !")
result.close()

# rename
import os
oldname="filehandling1.txt"
replace_name="filehandling_one.txt"
os.rename(oldname,replace_name)

# tell and seek
