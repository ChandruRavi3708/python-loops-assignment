# Name: Chandrasekar R
# Roll Number: iitp_aimltn_2602171 
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
max=temperatures[0]
min=temperatures[0]
for i in range(len(temperatures)):
    if temperatures[i]>max:
        max=temperatures[i]
    if temperatures[i]<min:
        min=temperatures[i]
print(f"Highest Temperature: {max}\nLowest Temperature: {min}")



print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
count = 0
for i in range(len(temperatures)):
    if temperatures[i]>30:
        count+=1
print(f"Hoot Days (>30°C): {count}")


print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
count = 0
for i in range(len(temperatures)):
    if temperatures[i]>=40:
        break
    if temperatures[i]>=30:
        count+=1
print(f"Hot Days before alert: {count}\nAllert! Extreme temperature 40°C detected on Day {i+1}.")


