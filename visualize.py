import matplotlib.pyplot as plt
from config import FILE_NAME

def daily_graph():

    data_map = {}

    with open(FILE_NAME,"r") as file:
        next(file)

        for line in file:
            data = line.strip().split(",")

            date = data[0]
            hours = float(data[2])

            if date in data_map:
                data_map[date] += hours
            else:
                data_map[date] = hours

    dates = list(data_map.keys())
    hours = list(data_map.values())

    plt.plot(dates, hours, marker="o")
    plt.title("Daily Studied Hours")
    plt.xlabel("Date")
    plt.ylabel("Hours")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def subject_pie_chart():
    
    data_map = {}

    with open(FILE_NAME,"r") as file:
        next(file)

        for line in file:
            data = line.strip().split(",")

            subject = data[1]
            hours = float(data[2])

            if subject in data_map:
                data_map[subject] += hours
            else:
                data_map[subject] = hours

    labels = list(data_map.keys())
    sizes = list(data_map.values())

    plt.pie(sizes,labels=labels, autopct='%1.1f%%')
    plt.title("Study Dsitribution By Subject")
    plt.show()