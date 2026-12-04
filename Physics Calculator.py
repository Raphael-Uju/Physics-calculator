#Physics calculator
print("WELCOME TO MY PHYSICS CALCULATOR") 


#The different operations the calculator can perform
print("1. Calculate Force")
print("2. Calculate Average speed")
print("3. Calculate Kinetic energy")


#Ask the user to choose an operation
operation = int(input("Enter your choice(1,2,3):"))


#Operation 1 : Calculation of force in Newtons
if operation == 1:
    mass = float(input("Enter the value of mass: "))
    acceleration = float(input("Enter the value of acceleration:"))

    #Applying Newton's second law of motion : F = ma 
    force = mass * acceleration
    print(f"Force = {round(force, 2)} N")


#Operation 2 : Calculation of average speed: distance/time in m/s
elif operation == 2:
    distance = float(input("Enter the value of distance:"))
    time = float(input("Enter the value of time:"))

     #If a user inputs time as zero
    while time == 0:
       print("Time cannot be zero. Check your input")
       time = float(input("Enter the value of time:"))
    speed = distance / time
    print(f"Speed = {round(speed, 2)} m/s")


#Calculation of kinetic energy: 1/2 x mass x velocity squared in Joules
elif operation == 3:
    mass = float(input("Enter the value of mass:"))
    velocity = float(input("Enter the value of velocity:"))
    kinetic_energy = 1/2 * mass * velocity ** 2
    print(f"Kinetic energy = {round(kinetic_energy, 2)} J")

#For invalid operations    
else:
    print("Invalid operation")
