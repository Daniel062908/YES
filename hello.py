name = input("What is your name? ")
city = input("Which city do you live in? ")

with open("us_states.txt", "r", encoding="utf-8") as states_file:
    valid_states = {line.strip().lower() for line in states_file if line.strip()}

state = input("Which state do you live in? ").strip()
while state.lower() not in valid_states:
    state = input("That doesn't look like a valid U.S. state. Please spell it again: ").strip()

americas = {
    "antigua and barbuda", "argentina", "bahamas", "barbados", "belize", "bolivia", "brazil",
    "canada", "chile", "colombia", "costa rica", "cuba", "dominica", "dominican republic",
    "ecuador", "el salvador", "grenada", "guatemala", "guyana", "haiti", "honduras",
    "jamaica", "mexico", "nicaragua", "panama", "paraguay", "peru", "saint kitts and nevis",
    "saint lucia", "saint vincent and the grenadines", "suriname", "trinidad and tobago",
    "united states", "united states of america", "usa", "uruguay", "venezuela"
}

country = input("Which country do you live in? ").strip()
while country.lower() not in americas:
    country = input("That doesn't look like a North or South American country. Please spell it again: ").strip()

print(f"Welcome, {name} from {city}, {state}, {country}!")