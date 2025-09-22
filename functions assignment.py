def areaOfCircle(pi, radius):
    area = pi * (radius ** 2)
    return area

def totalDue(money, taxRate):
    total = money + (money * taxRate)
    return total

def fahrenheitToCelsius(fahrenheit):
    celsius = (fahrenheit - 32) * (5/9)
    return celsius

radius = float(input("Enter the radius of the circle: "))
circleArea = areaOfCircle(3.1416, radius)
print("The area of the circle is {:.2f}".format(circleArea))

money = float(input("Enter the money amount: "))
taxRate = float(input("Enter the tax rate (as a percent): ")) / 100
due = totalDue(money, taxRate)
print("The total due is {:.2f}".format(due))

fahrenheit = float(input("Enter temperature in Fahrenheit: "))
celsius = fahrenheitToCelsius(fahrenheit)
print("The Celsius value is {:.5f}".format(celsius))