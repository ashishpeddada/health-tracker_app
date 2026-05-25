def user_profile():
    print("\n--- Welcome to your Health tracker ---")
    print("Kindly provide necessary details in order to continue.")
    
    username = input("Please enter your name: ").strip()
    
    while True:
        try:
            weight_in_kg = float(input("Enter your weight in kg (e.g., 75.5): ").strip())
            height_in_cm = float(input("Enter your height in cm (e.g., 175): ").strip())
            age_in_years = int(input("Enter your age in years (e.g., 27): ").strip())
            
            gender = input("Enter your gender (male/female): ").strip().lower()
            if gender not in ['male', 'female']:
                print("\n[INPUT ERROR] Please enter exactly 'male' or 'female'.\n")
                continue 
                
            break
            
        except ValueError:
            print("\n[INPUT ERROR] Invalid entry. Please enter numbers only (e.g., 80 or 182.5).\n")
            print("Let's try collecting your metrics again:")

    return username, weight_in_kg, height_in_cm, age_in_years, gender


    
def BMI(weight_in_kg, height_in_cm):
    height_in_meters = height_in_cm / 100
    bmi_value = weight_in_kg / (height_in_meters)**2
   
    if bmi_value < 18.5:
        return f"Your BMI is {bmi_value:.2f}. You're running a bit light. Time to ramp up the calories and focus on building up some muscle mass."

    elif 18.5 <= bmi_value < 25.0:
        return f"Your BMI is {bmi_value:.2f}. Spot on. You're in the ideal weight range."
        
    elif 25.0 <= bmi_value < 30.0:
        return f"Your BMI is {bmi_value:.2f}. You're carrying a bit of extra weight. Might be a good time to tighten up the diet or step up the activity."

    else:
        return f"Your BMI is {bmi_value:.2f}. Weight is getting into the high risk zone. It's time to prioritize your health, get active, and fix the nutrition."



def BMR(weight_in_kg, height_in_cm,age_in_years) :
    bmr_value= ((10 * weight_in_kg) + (6.25 * height_in_cm) - (5 * age_in_years) + 5)
    return bmr_value


def TDEE(bmr_value) :
    print("\nKindly let us know how would you categorize your activity level:\n")
    print("1. Sedentary (i.e., Little to no exercise, desk job lifestyle)")
    print("2. Lightly Active (i.e., Light exercise or sports 1–3 days a week)")
    print("3. Moderately Active (i.e., Moderate exercise or sports 3–5 days a week)")
    print("4. Very Active (i.e., Hard exercise or intense sports 6–7 days a week)")
    print("5. Extra Active (i.e., Very hard daily exercise, physical labor job, or twice-a-day training blocks)")
    
    activity_level = input("\nChoose from above (1-5): ").strip()
    
    match activity_level:
        case "1":
            multiplier = 1.2
        case "2":
            multiplier = 1.375
        case "3":
            multiplier = 1.55
        case "4":
            multiplier = 1.725
        case "5":
            multiplier = 1.9
        case _:
            print("\n[INPUT ERROR] Invalid choice selected. Defaulting to Sedentary (1.2).")
            multiplier = 1.2
            
    tdee_value = bmr_value * multiplier
    
    return f"\nYour estimated Total Daily Energy Expenditure (TDEE) is {tdee_value:.2f} calories per day. This is your baseline maintenance target."
            
        
def main() :
    user_data = None
    
    while True:
        print("\n==============================")
        print("      HEALTH TRACKER MENU     ")
        print("==============================")
        print("1. Set Up / Update User Profile")
        print("2. Calculate Current BMI")
        print("3. Calculate BMR and TDEE")
        print("0. Exit Application")
        print("==============================")
        
        choice = input("Select an option (0-3): ").strip()
        
        if choice == "1":
            name, weight, height, age, gender = user_profile()
            user_data = {"name": name, "weight": weight, "height": height, "age": age, "gender": gender}
            print(f"\n[SUCCESS] Profile logged for {name}! Ready to calculate metrics.")
            
        elif choice == "2":
            if user_data is None:
                print("\n[🔒 LOCKED] Please configure Option 1 (User Profile) before running analytics.")
            else:
                bmi_result = BMI(user_data["weight"], user_data["height"])
                print(f"\n{bmi_result}")
                
        elif choice == "3":
            if user_data is None:
                print("\n[🔒 LOCKED] Please configure Option 1 (User Profile) before running analytics.")
            else:
                bmr_calc = BMR(user_data["weight"], user_data["height"], user_data["age"])
                print(f"\nYour raw Base Metabolic Rate (BMR) is: {bmr_calc:.2f} calories/day.")
                
                tdee_result = TDEE(bmr_calc)
                print(tdee_result)
                
        elif choice == "0":
            print(f"\nClosing application. Keep attacking your targets, champion!")
            break
            
        else:
            print("\n[INPUT ERROR] Invalid selection. Please choose an option from 0 to 3.")

# Standard Python idiom to ensure code runs execution exclusively when launched directly
if __name__ == "__main__":
    main()







    