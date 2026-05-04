from datetime import date, timedelta
from config import FILE_NAME

def view_stats():
    total_hours = 0
    count = 0

    with open(FILE_NAME,"r") as file:
        next(file)

        for line in file:
            data = line.strip().split(",")

            hours = float(data[2])
            total_hours += hours
            count += 1

    print("Total Entries: ",count)
    print("Total Hours: ",total_hours)
    print("Average: ",total_hours / count if count !=0 else 0)


def daily_summary():

    today = str(date.today())
    total = 0

    with open(FILE_NAME,"r") as file:
        next(file)

        for line in file:
            data = line.strip().split(",")

            if data[0] == today:
                total += float(data[2])

    print("Today's Study Hours: ",total)


def daily_target():
    target = float(input("Enter Daily Target Hours: "))
    today = str(date.today())

    total = 0

    with open(FILE_NAME,"r") as file:
        next(file)

        for line in file:
            data = line.strip().split(",")

            if data[0] == today:
                total += float(data[2])

    print("Target: ",target)
    print("Done: ",total)

    if total >= target:
        print("Target Achieved..!")
    else:
        print("Target Not Achieved.,")


def weekly_summary():
    
    today = date.today()
    week_ago = today - timedelta(days=7)

    total = 0

    with open(FILE_NAME,"r") as file:
        next(file)

        for line in file:
            data = line.strip().split(",")

            entry_date = date.fromisoformat(data[0])

            if week_ago <= entry_date <= today:
                total += float(data[2])

    print("Weekly Studied Hours: ",total)


def show_all_data():
    with open(FILE_NAME, "r") as file:
        lines = file.readlines()

    print("\n{:<15} {:<15} {:<10}".format("Date", "Subject", "Hours"))
    print("-" * 40)

    for line in lines[1:]:  # skip header
        data = line.strip().split(",")

        print("{:<15} {:<15} {:<10}".format(data[0], data[1], data[2]))