 # Creating a program for counting my cash!

# Display a welcome message.
# Ask user to input amount of each bill size they have.
# Add all of the bill sizes together into a total.
# Display the total amount to the user.
# Ask the user if they would like to calculate another amount.


# -----


def main(keep_going = 'y'):
    while keep_going.lower() == 'y':
        welcome_message()
        print(input("Press Enter to get started!"))

        
        cash_amounts_dict = get_cash_amounts()
        total = calculate_sum(cash_amounts_dict)
        display_total(total)

        
        show_table = input("Would you like to display a table showing how much of each bill size we counted? Enter 'Y' for yes and 'N' for no: ")
        if show_table.lower() == 'y':
            display_details(cash_amounts_dict, total)

        save_count = input("Would you like to save your count? Enter 'Y' for yes and 'N' for no: ")
        if save_count.lower() == 'y':
            date = input("What is today's date? MM/DD/YYYY format: ")
            write_count(cash_amounts_dict, total, date)

        print()
        keep_going = input("Would you like to calculate another amount? Enter 'Y' for yes and 'N' for no: ")

        print("Ending program. Goodbye!")


# -----


# A welcome message for the user.
def welcome_message():
   print("Let's count some money!")

# Function to get each bill amount from the user.
def get_cash_amounts():
    bill_denominations = [100, 50, 20, 10, 5, 1]
    cash_counts = {}
    for bill in bill_denominations:
        count = int(input(f"How many ${bill}s do you have? "))
        cash_counts[bill] = count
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

# Function to save cash count to file.
def write_count(cash_amounts_dict, total, date):
    with open("cash_cow_counts.txt", "a") as file:
        
        # Write all lines to the file using file.write()
        file.write(f"\n--- Cash Cow Count ---\n")
        file.write(f"--- {date} ---\n")
        file.write(f"{'Bill Size':<10} | {'Count':>5}\n")
        file.write("------------------\n")

        for bill, count in sorted(cash_amounts_dict.items(), reverse=True):
            file.write(f"${bill:<9} | {count:>5}\n")

        file.write("------------------\n")
        file.write(f"{'Total':<10} | {total:>5}\n")
        file.write("------------------\n")

main()



