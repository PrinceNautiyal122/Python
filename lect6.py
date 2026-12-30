# def cal_sum(a,b):
#     return a+b
# print(cal_sum(4,6))

cities=["delhi","guragaon","nodia","mumbai","chennai"]
def print_len(list):
    print(len(list))
print_len(cities)    

def print_list(list):
    for item in list:
        print(item,end=" ")

print_list(cities)

def cal_fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)
    
cal_fact(8)       

#RECURSION
def cal_sum(n):
    if(n==0):
        return 0
    return n + cal_sum(n-1)

sum=cal_sum(5)
print(sum)    

def print_list(list, idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)    
fruits=["mango","litchi","apple","banana"]
print_list(fruits)    