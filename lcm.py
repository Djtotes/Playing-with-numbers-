# Function to find LCM
def find_lcm(a, b):
    largest = max(a, b)
    
    while True:
        if largest % a == 0 and largest % b == 0:
            return largest
        largest += 1


# Taking input
num1 = int(input("Enter Largest number: "))
num2 = int(input("Enter Smallest number: "))

# Calculating LCM
lcm = find_lcm(num1, num2)

# Display result
print("Lcm is:", lcm)
