number = int(input("Enter a number to check if it's a palindrome: "))
orignal_number = number
reversed_number = 0
while number > 0:
    digit = number % 10
    reversed_number = (reversed_number * 10) + digit
    number = number // 10
if  orignal_number == reversed_number:
    print(f"{orignal_number} is a palindrome.")
else:
    print(f"{orignal_number} is not a palindrome.")


numberlargest = int(input("Enter a number to check if it's the largest palindrome: "))
numbersmallest = int(input("Enter a number to check if it's the smallest palindrome: "))
while(numbersmallest):
    numberstore = numbersmallest
    numbersmallest = numberlargest % numbersmallest
    numberlargest = numberstore
print("HCF is the largest palindrome number:", numberlargest)    