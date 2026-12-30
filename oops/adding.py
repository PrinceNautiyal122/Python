class car:
  #method
  def set_details(self,brand,color):
    self.brand=brand
    self.color=color

  def show_Details(self):
    print(f'This car is a {self.color} {self.brand}')


car1=car()
car1.set_details('Tesla','Red')

car1.show_Details()