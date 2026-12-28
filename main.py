"""
CardioC AI Arrest - v0.1 prototype
By Sachin Rajagopal, B.Tech AI & Data Science, RIT Chennai.

Rule-based cardiac emergency awareness checker.
This is NOT a trained ML model and NOT a medical device.
If someone has chest pain, breathlessness, collapse, or no pulse,
call 108 / 112 immediately.
"""


def ask_yes_no(question):
    while True:
        answer = input(question + " (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please type yes or no.")


def ask_number(question, minimum, maximum):
    while True:
        try:
            value = int(input(question + ": ").strip())
        except ValueError:
            print("Please type a number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Please enter a value between {minimum} and {maximum}.")


def calculate_risk(age, chest_pain, breathless, sweating, pulse):
    """Simple hand-written rules. Returns (score, level)."""
    score = 0
    if chest_pain:
        score += 3
    if breathless:
        score += 3
    if sweating:
        score += 2
    if age >= 60:
        score += 2
    elif age >= 45:
        score += 1
    if pulse == 0:
        score += 5
    elif pulse < 40 or pulse > 130:
        score += 3
    elif pulse < 50 or pulse > 110:
        score += 1

    if score >= 6:
        level = "High"
    elif score >= 3:
        level = "Medium"
    else:
        level = "Low"
    return score, level


def main():
    print("=" * 55)
    print("CardioC AI Arrest - Risk Awareness Prototype v0.1")
    print("NOT a medical device. NOT for diagnosis.")
    print("Emergency? Call 108 / 112 now.")
    print("=" * 55)

    age = ask_number("Age in years", 0, 120)
    chest_pain = ask_yes_no("Chest pain or pressure?")
    breathless = ask_yes_no("Breathlessness / difficulty breathing?")
    sweating = ask_yes_no("Cold sweating?")
    pulse = ask_number("Pulse rate per minute (0 if no pulse)", 0, 250)

    score, level = calculate_risk(age, chest_pain, breathless, sweating, pulse)

    print("\n--- Result ---")
    print(f"Risk score: {score}")
    print(f"Risk level: {level}")

    if level == "High":
        print("\n⚠️ HIGH RISK signs. Call 108 / 112 immediately.")
        print("Keep the person seated/resting. If no pulse and not breathing,")
        print("start CPR if you are trained, until help arrives.")
    elif level == "Medium":
        print("\nSome warning signs. Please see a doctor / hospital soon.")
        print("If symptoms increase, call 108 / 112.")
    else:
        print("\nNo strong warning signs from these answers.")
        print("This is not a medical check. See a doctor if you feel unwell.")


if __name__ == "__main__":
    main()
