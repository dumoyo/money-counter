# Creating a program for counting my cash!
import os

# Path to the config file that remembers the user's save location.
CONFIG_FILE = os.path.expanduser("~/.cash_cow_config.txt")


# -----


def main():
    keep_going = 'y'
    while keep_going == 'y':
        welcome_message()
        print(input("Press Enter to get started!"))

        cash_amounts_dict = get_cash_amounts()
        total = calculate_sum(cash_amounts_dict)
        display_total(total)

        show_table = ask_yes_no("Would you like to display a table showing how much of each bill size we counted? Enter 'Y' for yes and 'N' for no: ")
        if show_table == 'y':
            display_details(cash_amounts_dict, total)

        save_count = ask_yes_no("Would you like to save your count? Enter 'Y' for yes and 'N' for no: ")
        if save_count == 'y':
            date = input("What is today's date? MM/DD/YYYY format: ").strip()

            # Check if user already has a save file set up.
            saved_path = get_saved_path()

            if saved_path:
                print(f"\nYour counts are currently being saved to: {saved_path}")
                change = ask_yes_no("Would you like to change this? Enter 'Y' for yes and 'N' for no: ")
                if change == 'y':
                    saved_path = ask_for_save_location()
                    save_path_to_config(saved_path)
                    print(f"Save location updated to: {saved_path}")
            else:
                print("\nLet's set up where you'd like to save your counts.")
                saved_path = ask_for_save_location()
                save_path_to_config(saved_path)

            write_count(cash_amounts_dict, total, date, saved_path)

        print()
        keep_going = ask_yes_no("Would you like to calculate another amount? Enter 'Y' for yes and 'N' for no: ")

    print("Ending program. Goodbye!")


# -----


# A welcome message for the user.
def welcome_message():
    print("Let's count some money!")


# Function to ask a yes/no question and keep asking until a valid answer is given.
def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ('y', 'n'):
            return answer
        print("Invalid input. Please enter 'Y' for yes or 'N' for no.")


# Function to get each bill amount from the user.
def get_cash_amounts():
    bill_denominations = [100, 50, 20, 10, 5, 1]
    cash_counts = {}
    for bill in bill_denominations:
        while True:
            try:
                count = int(input(f"How many ${bill}s do you have? "))
                if count < 0:
                    print("Please enter a positive number.")
                else:
                    cash_counts[bill] = count
                    break
            except ValueError:
                print("Invalid input. Please enter a whole number.")
    return cash_counts


# Function to calculate the total amount of money.
def calculate_sum(cash_count):
    total = 0
    for bill, count in cash_count.items():
        total += bill * count
    return total


# Function to display a message of the total to the user.
def display_total(total):
    print()
    print("------------------------------------")
    print(f"Your total comes out to ${total}!")
    print("------------------------------------")


# Function to optionally display how much of each bill the user had.
def display_details(cash_count, total):
    print("\n--- Bill Details ---")
    print(f"{'Bill Size':<10} | {'Count':>5}")
    print("------------------")
    for bill, count in sorted(cash_count.items(), reverse=True):
        print(f"${bill:<9} | {count:>5}")
    print("------------------")
    print(f"{'Total':<10} | {total:>5}")
    print("------------------")


# Function to check if a config file exists and return the saved path if so.
def get_saved_path():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            path = f.read().strip()
            if path:
                return path
    return None


# Function to save the user's chosen file path to the config file.
def save_path_to_config(full_path):
    with open(CONFIG_FILE, "w") as f:
        f.write(full_path)


# Function to ask the user where they want to save their file and what to name it.
def ask_for_save_location():
    print("\nWhere would you like to save your counts file?")
    print("1 - Desktop")
    print("2 - Documents")
    print("3 - Custom path")

    while True:
        location_choice = input("Enter 1, 2, or 3: ").strip()
        if location_choice == '1':
            save_dir = os.path.expanduser("~/Desktop")
            break
        elif location_choice == '2':
            save_dir = os.path.expanduser("~/Documents")
            break
        elif location_choice == '3':
            save_dir = input("Enter the full folder path where you'd like to save: ").strip()
            if os.path.isdir(save_dir):
                break
            else:
                print("That folder path doesn't exist. Please try again.")
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

    while True:
        file_name = input("What would you like to name the file? (no need to add .txt): ").strip()
        if file_name:
            file_name = file_name + ".txt"
            break
        else:
            print("File name cannot be empty. Please enter a name.")

    return os.path.join(save_dir, file_name)


# Function to save cash count to file.
def write_count(cash_amounts_dict, total, date, full_path):
    with open(full_path, "a") as file:
        file.write(f"\n--- Cash Cow Count ---\n")
        file.write(f"--- {date} ---\n")
        file.write(f"{'Bill Size':<10} | {'Count':>5}\n")
        file.write("------------------\n")
        for bill, count in sorted(cash_amounts_dict.items(), reverse=True):
            file.write(f"${bill:<9} | {count:>5}\n")
        file.write("------------------\n")
        file.write(f"{'Total':<10} | {total:>5}\n")
        file.write("------------------\n")
    print(f"\nFile saved to: {full_path}")


main()
