# Grade Classification

marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade A+")
elif marks >= 75:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")


# Traffic Signal

signal = input("\nEnter signal color: ").lower()

if signal == "red":
    print("STOP")
elif signal == "yellow":
    print("READY")
elif signal == "green":
    print("GO")
else:
    print("Invalid Signal")


# Weather Recommendation

weather = input("\nEnter weather: ").lower()

if weather == "sunny":
    print("Wear sunglasses")
elif weather == "rainy":
    print("Carry an umbrella")
elif weather == "cold":
    print("Wear a jacket")
else:
    print("Weather unknown")