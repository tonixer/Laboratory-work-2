h = float(input("your hight in meter: "))
m = float(input("your mass:"))
ind = m/ (h * h)
if ind < 18.5:
    print("Your body mass index is:", f"{ind:.2f}, that is underweight") 
elif ind > 24.9:
    print("Your body mass index is:", f"{ind:.2f}, that is overweight") 
else:
    print("Your body mass index is:", f"{ind:.2f}, that is normal weight") 