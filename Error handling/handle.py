try:
  x = int(input("Enter number: "))
  result = (10/x)

except ZeroDivisionError:
  print("you cannot divide with zero")

except ValueError:
  print("Provide right value")

except TypeError:
  print("You cannot divide with zero ")

else:
  print("Result: ", result)  