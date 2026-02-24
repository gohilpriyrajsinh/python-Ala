print("Internet Usage")

data = int(input("Enter data used (GB): "))

if data <= 10:
    charge = 100
elif data <= 50:
    charge = 300
else:
    charge = 500

print("Charge:", charge)

for i in range(3):
    print("Billed")

print("End")