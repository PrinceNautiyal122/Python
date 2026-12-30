marks=[87,64,33,95,76]
print(marks)
student=["karan",95.4,17,"Delhi"]
print(student)
print(student[0])
#list are mutable  
student[0]="arjun"
print(student)

tup=(1,2,3,4,2,2)
print(tup.count(2))

list=[1,3,3,1]
copy_list1=list.copy()
copy_list1.reverse()

if(copy_list1==list):
    print("palindrome")
else:
    print("Not a palindrome")    


    student={
        "name":"rahul kumar",
        "subjects":{
            "phy":97,
            "Chem":98,
            "math":95
        }
    }
    new_dict={"City": "delhi","age":16}
    student.update(new_dict)
    print(student)