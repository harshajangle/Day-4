# print('prashntjha777'.isalnum()) #True
# print('prashntjha'.isalpha()) #True
# print('777f'.isdigit())
# print('sdsdsdsd'.isllower())
# print(''.islower())
# print('PRASHNTJ'.isupper())
# print('My Name Is Prashant'.istitle())
# print(''.istitle())
# print(''.isspace())
# print("Hello".startswith("He"))
# print("Hello".endswith("lo"))

# print("siya".find("a"))
# print("siya".index("a"))
# print("siya dalvi".count("a"))


#check if a key exist in a dictionary
# mydict = {"name": "Alice" , "age": 30}
# if "age" in mydict:
#     print("Key Exists")

#count frequency of elememnt in a list using a dictionary

# list1 = [1,2,3,4,5]

# freq = {}

# for i in list1:
#     key = str(i)   # number la string madhe convert karto
#     freq[key] = freq.get(key, 0) + 1
# print(freq)



######### exception handling ############
# n1=int(input("enter first value:"))
# n2=int(input("enter second value:"))
# try:
#     print(n1/n2)
# except:
#     print("can't divide by zero")
# print("to be continue")

# try:
#    n1=int(input("enter first value:"))
#    n2=int(input("enter second value:"))
#    print(n1/n2)
# except ZeroDivisionError:
#     print("can't divide by zero")
# except ValueError:
#     print("enter only integer value")
# print("to be continue")


# try:
#    a=int(input("enter first value:"))
#    b=int(input("enter second value:"))
#    print(a/b)
# except (ValueError,ZeroDivisionError) as message:
#     print(message)

# try:
#    a=int(input("enter first value:"))
#    b=int(input("enter second value:"))
#    print(a/b)
# except (ValueError,ZeroDivisionError) as message:
#     print("Enter correct number",message)
# except:
#     print("This is default part of except block")


# try:
#    a=int(input("enter first value:"))
#    b=int(input("enter second value:"))
#    print(a/b)
# except (ValueError,ZeroDivisionError) as message:
#     print("Enter correct number",message)
# else:
#     print("Everything is ok")

# try:
#    a=int(input("enter first value:"))
#    b=int(input("enter second value:"))
#    print(a/b)
# except (ValueError,ZeroDivisionError) as message:
#     print("Enter correct number",message)
# finally:
#     print("I will always executed")

# try:
#    a=int(input("enter first value:"))
#    b=int(input("enter second value:"))
#    try:
#        print(a/b)
#    except (ZeroDivisionError) as message:
#     print(message)
# except (ValueError) as message:     
#     print(message)

# try:
#    a=int(input("enter first value:"))
#    b=int(input("enter second value:"))
#    print(a/b)
# except (ValueError,ZeroDivisionError) as message:
#     print("Enter correct number",message)
# else:
#     print("there are no error in try block")
# finally:
#     print("I will always executed")


#finding duplicates
# a=[5,7,8,3,7,8,9,2,3]
# n=[]
# for i in range(len(a)):
#     count=0
#     key=a[i]
    
#     j=i+1
#     while j<len(a):
#         if key==a[j]:
#             n.append(key)
#         j=j+1
# print(len(n))

#find second largest element
# list=[7,3,9,2,8]
# list.sort()
# print(list)
# print(list[-2])

#while loop
# i=1
# while i<=5:
#     print(i)
#     i=i+1

# usname=""
# password=""
# while usname!="admin" or password!="admin":
#     usname=input("enter username:")
#     password=input("enter password")

# name="programming"
# vowels=['a','e','i','o','u']
# cons=0
# vowel=0
# for i in name:
#     if i in vowels:
#         vowel+=1
#     else:
#         cons+=1
# print("consonent",cons)
# print("vowels",vowel)

#remove all occurences of an element in a list
# list = [1, 2, 2, 3, 4, 2]
# x = 2
# while x in list:
#     list.remove(x)
# print(list)

#calculate the product of list element
# l1=[2,3,4,5]
# product = 1
# for i in l1:
#     product *= i
# print(product)











