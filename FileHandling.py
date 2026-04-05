##File Handling in python##
# f=open("myfile.txt","w")
# print("name of file:",f.name)
# print("file mode:",f.mode)
# print("readable:",f.readable())
# print("writeable:",f.writable())
# print("file closed :",f.closed)
# f.close()
# print("file closed:",f.closed)

##performing write operation
# f=open("myfile.txt","a")
# f.write("\n Pune is a smart city")
# f.write("\n Nagpur is a smart city")
# f.write("\n Banglore is a smart city")
# f.close()
# print("file operation is done")

##inserting list
# f=open("myfile.txt","w")
# mylist=["Harshaa  ","Siya  ","Dipali "]
# tuple=("Devyani ","Sanika ","Gauri")
# f.writelines(mylist)
# f.writelines(tuple)
# f.close()
# print("written work has done successfully")

##read file
# f=open("myfile.txt","r")
# print(f.read())
# f.close()

# with open("myfile.txt","w") as f:
#     f.write("amit\n")
#     f.write("anish\n")
#     f.write("prashant\n")
#     print("file closed:",f.closed)
# print("file closed:",f.closed)

# with open("myfile.txt","r") as f:
#     content=f.read()
#     print(content)

# f1=open("logo.jpg","rb")
# f2=open("rossom.jpg","wb")
# data=f1.read()
# f2.write(data)
# print("new image is available with the name")

##operation with csv file
# import csv
# f=open("student.csv","a",newline="")
# a=csv.writer(f)
# # a.writerow(["studentID","rollno","name","mobileNO"])
# studentID=int(input("enter student id="))
# rollno=int(input("enter roll no="))
# name=input("enter name=")
# mobileNO=int(input("enter mobile number="))
# a.writerow([studentID,rollno,name,mobileNO])
# print("Student record has save ")



# import csv
# f=open("harshaa.csv","a",newline="")
# a=csv.writer(f)
# a.writerow(["rollno","name","mobileno","p1","p2","p3","total","percentage","email","result"])
# rollno=int(input("enter roll no="))
# name=input("enter name=")
# mobileno=int(input("enter mobile number="))
# p1=int(input("enter marks1="))
# p2=int(input("enter marks2="))
# p3=int(input("enter marks3="))
# email=input("enter email=")
# total=p1+p2+p3
# percentage=total/3.0
# print("total",total)
# print("percentage",percentage)
# if p1>=40 or p2>=40 or p3>=40:
#     result="pass"
#     print("You are pass")
# else:
#     result="fail"
# a.writerow([rollno,name,mobileno,p1,p2,p3,total,percentage,email,result])
# print("Student record has save ")

