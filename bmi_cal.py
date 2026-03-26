weight, height =map(float, input("enter the weight and height").split())
bmi=weight/(height**2)
if bmi < 18.5:
    print("under weight")
elif 18.5<bmi<25:
    print("normal")
elif bmi<30:
    print("over weight")
else:
    print("obese")