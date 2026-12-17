import json
from math import floor




def parse_line(line):
    line = line.strip()
    parts = line.split(",")

    if len(parts) != 2:
        raise ValueError ("expected 2 values")

    volunteer = parts[0].strip()
    hours = parts[1].strip()

    if not hours.isdigit():
        raise ValueError ("hours must be a whole number")

    hours = int(hours)
    
    if hours < 1 or hours > 12: 
        raise ValueError ("hours must be from 1 to 12")

    return volunteer, hours

def meals_earned(hours):
    return floor(hours/4)

def load_totals(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

totals = load_totals("totals.json")

lines = []

found = True

try:
    with open ("today.csv", "r") as file:
        file.readline()

        for line in file:
            lines.append(line)

except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_hours = 0
    errors = []

    line_number = 1


    for line in lines:
        line_number += 1

        if line.strip() == "":
            continue

        try:
            volunteer, hours = parse_line(line)

            totals[volunteer] = totals.get(volunteer, 0) + hours

            today_hours += hours
            accepted += 1

        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")

    with open ("errors.txt", "w") as file:
        for error in errors:
            file.write(error + "\n")

    with open ("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open ("history.txt", "a") as file:
        file.write(
            f"{accepted} accepted, {rejected} rejected, {today_hours} hours\n"
        ) 
    print(f"Accepted shifts: {accepted}")
    print(f"Rejected shifts: {rejected}")
    print(f"Hours today: {today_hours}")
    print(f"Free meals earned: {meals_earned(today_hours)}")

    if len(totals) == 0:
        print("Totals: none")

    else:
        print("Totals:")

        for name, hours in totals.items():
            print(f"  {name}: {hours}")

        top_volunteer = max(totals, key=totals.get)
        print(f"Top volunteer: {top_volunteer} ({totals[top_volunteer]} hours)")

        


        
        

