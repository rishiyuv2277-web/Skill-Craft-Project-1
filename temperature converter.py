'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''
print("==== Temperature Converter ====")
print("1.Celsius to Fahrenheit")
print("2.Celsius to Kelvin")
print("3.Fahrenheit to Celsius")
print("4.Fahrenheit to Kelvin")
print("5.Kelvin to Celsius")
print("6.Kelvin to Fahrenheit")
ch=int(input("Enter your choice(1-6):"))
if(ch==1):
    c=int(input("Enter the temperature in Celsius:"))
    r=(9/5)*c+32
    print(f"{c}°C = {r:.2f}°F")
elif(ch==2):
    c=int(input("Enter the temperature in Celsius:"))
    r=c+273.15
    print(f"{c}°C = {r:.2f}°K")
elif(ch==3):
    f=int(input("Enter the temperature in Fahrenheit"))
    r=(5/9)*(f-32)
    print(f"{f}°F = {r:.2f}°C")
elif(ch==4):
    f=int(input("Enter the temperature in Fahrenheit"))
    r=(5/9)*(f-32)+273.15
    print(f"{f}°F = {r:.2f}°K")
elif(ch==5):
    k=int(input("Enter the temperature in Kelvin"))
    r=k-273.15
    print(f"{k}°K = {r:.2f}°C")
elif(ch==6):
    k=int(input("Enter the temperature in Kelvin"))
    r=(9/5)*(k-32)+32
    print(f"{k}°K = {r:.2f}°F")
else:
    print("Invalid Choice.Please enter a number between 1 to 6.")
    
    
    
     
    
    
    


    
    
