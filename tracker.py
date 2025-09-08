# Stylish Nutrition, Oil & Calorie Tracker (with Quantity Support)

print("🍎 === Daily Nutrition, Oil & Calorie Tracker === 🍎")

# Basic details
name = input("👤 Enter your name: ")
height = float(input("📏 Enter your height in meters: "))
weight = float(input("⚖ Enter your weight in kg: "))

# BMI calculation
bmi = weight / (height ** 2)
print("\n===============================")
print(f"👋 Hello {name}, your BMI is: {bmi:.2f}")

# Recommendations based on BMI
if bmi < 18.5:
    category = "Underweight"
    oil_limit = 6
    calorie_limit = 2500
elif 18.5 <= bmi < 24.9:
    category = "Normal"
    oil_limit = 4
    calorie_limit = 2000
elif 25 <= bmi < 29.9:
    category = "Overweight"
    oil_limit = 3
    calorie_limit = 1800
elif 30 <= bmi < 34.9:
    category = "Obese"
    oil_limit = 2
    calorie_limit = 1600
else:
    category = "Extremely Obese"
    oil_limit = 1
    calorie_limit = 1400

print(f"📊 Category: {category}")
print(f"🥄 Recommended Oil: {oil_limit} teaspoons/day")
print(f"🔥 Recommended Calories: {calorie_limit} kcal/day")
print("===============================")

# Food database (per 1 unit → calories, oil in tsp)
food_data = {
    "idli": [60, 0], "dosa": [160, 1], "upma": [180, 1], "poha": [150, 1],
    "paratha": [200, 2], "omelette": [150, 1], "bread": [80, 0.5],
    "rice": [200, 1], "roti": [100, 0.5], "dal": [150, 1], "sambar": [120, 1],
    "chicken curry": [280, 2], "fish curry": [250, 1.5], "paneer curry": [300, 2],
    "biryani": [400, 3], "vegetable curry": [180, 1], "khichdi": [220, 1],
    "salad": [80, 0], "fruits": [120, 0], "fried snacks": [300, 3],
    "samosa": [200, 2], "pakora": [250, 2.5], "maggi": [350, 2],
    "milk": [120, 0], "coffee": [90, 0], "tea": [70, 0], "juice": [110, 0]
}

# Daily food tracking
total_calories = 0
total_oil = 0

print("\n🍽 Enter the foods you ate today with quantity (e.g., '2 roti').")
print("Type 'done' when finished.\n")

while True:
    food_entry = input("👉 Food: ").lower()
    if food_entry == "done":
        break

    parts = food_entry.split()
    if len(parts) == 2 and parts[0].isdigit():
        qty = int(parts[0])
        food = parts[1]
    else:
        qty = 1
        food = food_entry

    if food in food_data:
        total_calories += food_data[food][0] * qty
        total_oil += food_data[food][1] * qty
        print(f"✅ Added {qty} {food} → {food_data[food][0]*qty} kcal, {food_data[food][1]*qty} tsp oil")
    else:
        print("⚠ Food not in database, try again.")

# Final report
print("\n===============================")
print("📑 === DAILY REPORT === 📑")
print(f"🔢 Total Calories: {total_calories} kcal")
print(f"🥄 Total Oil: {total_oil:.1f} teaspoons")
print("===============================")

# Warnings with advice
if total_calories > calorie_limit:
    extra_cal = total_calories - calorie_limit
    print(f"⚠ You exceeded your calorie limit by {extra_cal} kcal.")
    print("👉 Cut down fried food, sweets & extra rice/wheat tomorrow.")
elif total_calories < calorie_limit - 300:
    print("ℹ You ate less than needed. Add nuts, milk, or protein-rich food.")

if total_oil > oil_limit:
    extra_oil = total_oil - oil_limit
    print(f"⚠ You exceeded your oil limit by {extra_oil:.1f} teaspoons.")
    print("👉 Reduce deep-fried foods, use steaming/boiling instead.")
elif total_oil < oil_limit - 1:
    print("ℹ You consumed less oil. Add healthy fats (nuts, ghee, olive oil).")

print("\n✅ Tracking complete! Stay fit and mindful of your meals 💪")
