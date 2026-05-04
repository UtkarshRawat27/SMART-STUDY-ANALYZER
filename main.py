import os
from analysis import view_stats, daily_summary, daily_target, weekly_summary, show_all_data
from visualize import daily_graph, subject_pie_chart
from config import FILE_NAME


def add_entry():
    date = input("Enter date (YYYY-MM-DD): ")
    subject = input("Enter subject: ")
    hours = float(input("Enter hours studied: "))

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME,"a") as file:
        if not file_exists:
            file.write("date,subject,hours\n")

        file.write(date + "," + subject + "," + str(hours) + "\n")

def main():
    
    while True:

        print("=" * 40)
        print("   SMART STUDY ANALYZER")
        print("=" * 40)
        print("1). Add Entry")
        print("2). View Stats")
        print("3). Show All Data")
        print("4). Daily Summary")
        print("5). Daily Target")
        print("6). Weekly Summary")
        print("7). Show Graph")
        print("8). Exit: ")
        print("=" * 40)

        choice = input("Enter Choice: ")

        if choice == "1":
            add_entry()
            print("\n✅ Entry Saved Successfully")
            input("\nPress Enter to continue...")
            print("")

        elif choice == "2":
            print("")
            view_stats()
            input("\nPress Enter to continue...")

        elif choice == "3":
            print("")
            show_all_data()
            input("\nPress Enter to continue...")
        
        elif choice == "4":
            print("")
            daily_summary()
            input("\nPress Enter to continue...")

        elif choice == "5":
            print("")
            daily_target()
            input("\nPress Enter to continue...")

        elif choice == "6":
            print("")
            weekly_summary()
            input("\nPress Enter to continue...")

        elif choice == "7":
            print("1. Daily Line Chart")
            print("2. Subject Pie Chart")

            graph_choice = input("Enter Choice: ")

            if graph_choice == "1":
                daily_graph()
                print("\n📊 Graph displayed successfully!")
                input("\nPress Enter to continue...")

            elif graph_choice == "2":
                subject_pie_chart()
                print("\n📊 Chart displayed successfully!")
                input("\nPress Enter to continue...")
        
        elif choice == "8":
            print("\nThankyou!")
            print("="*40)
            break

        else:
            print("\n❌ Invalid choice, try again")

        
if __name__ == "__main__":
    main()