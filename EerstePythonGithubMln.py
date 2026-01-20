
# constant outside de scope van de functie
pi = 3.14159
# function
# radis is constante in de function
def calculate_circumference(radius):


    circumference = 2 * pi * radius
    return circumference

print(calculate_circumference(2))

###

# constant outside de scope van de functie; global variable
pi = 3.14159
# function
# radis is constante in de function
def calculate_circumference(radius):
    """
    Deze functie calculates the circumference of a circle
    :param radius: radius of the circle
    :return: circumference of the circle
    """
    #print(var)
    circumference = 2 * pi * radius
    var = 'doorbell'
    print(var) # var kan worden printed, binnen de functie. local variable
    return circumference

print(calculate_circumference(2))
#print(var)



print('hello world')
