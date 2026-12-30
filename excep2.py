try:
  num1=int(input('enter number 1 '))
  num2=int(input('Enter a number 2'))
  try:
    result=num1/num2
    print(f'Result: {result}')
  except ZeroDivisionError:
    print('You cannot divide with zero')

except ValueError:
  print('You must provide a valid input')      