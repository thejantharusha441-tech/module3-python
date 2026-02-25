biological_gender = input("Enter biological gender (male/female):").lower()
if biological_gender == "male":
    hemoglobin_value = float(input(" Enter hemoglobin value (g/l): "))
    if hemoglobin_value < 167 and hemoglobin_value > 134:
        print("Your hemoglobin is normal.")
    elif hemoglobin_value < 134:
        print("Your hemoglobin is low.")
    else:
        print("Your hemoglobin is high.")
elif biological_gender == "female":
    hemoglobin_value = float(input(" Enter hemoglobin value (g/l): "))
    if hemoglobin_value < 155 and hemoglobin_value > 117:
        print("Your hemoglobin is normal.")
    elif hemoglobin_value < 117:
        print("Your hemoglobin is low.")
    else:
        print("Your hemoglobin is high.")
else:
    hemoglobin_value = float(input(" Enter hemoglobin value (g/l): "))
    print("Invalid gender.")