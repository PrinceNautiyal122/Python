try:
  a = int(input("Enter an integer"))
  b = 7/a
  print(b)

except ValueError as e :
  print("This is wrong input : ",e)

except ZeroDivisionError as e :
  print("This is wrong input : ",e)

except Exception as e :
  print("This is wrong input : ",e)

except ModuleNotFoundError as e :
  print("This is wrong input : ",e)

finally :
  print("This will be executed always")

