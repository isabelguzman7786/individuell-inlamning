import models
from customer_register import CustomerRegister

DEFAULT_CSV = "customers.csv"
DEFAULT_JSON = "customers.json"


def print_customers(customers: list) -> None:
    if not customers:
        print("No customers to display.")
        return
    for customer in customers:
        print(customer)


def handle_add_customer(register: CustomerRegister) -> None:
    customer_type = input("Customer type (private/business): ").strip().lower()
    customer_id = input("Customer ID: ").strip()
    name = input("Name: ")
    email = input("Email: ")
    city = input("City: ")

    if customer_type == "private":
        personal_id = input("Personal ID: ")
        customer = models.PrivateCustomer(customer_id, name, email, city, personal_id)
    elif customer_type == "business":
        org_number = input("Organization number: ")
        customer = models.BusinessCustomer(customer_id, name, email, city, org_number)
    else:
        print("Invalid customer type. Please choose 'private' or 'business'.")
        return

    register.add_customer(customer)
    print(f"Customer '{customer.name}' ({customer.customer_id}) added.")


def main() -> None:
    register = CustomerRegister()

    while True:
        print("\n--- CUSTOMER REGISTER ---")
        print("1. Add customer")
        print("2. Remove customer (by ID)")
        print("3. Search customer by name")
        print("4. List all customers")
        print("5. Filter customers (city + customer type)")
        print("6. Save to CSV")
        print("7. Load from CSV")
        print("8. Save to JSON")
        print("9. Load from JSON")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                handle_add_customer(register)
            elif choice == "2":
                customer_id = input("Enter customer ID to remove: ").strip()
                if register.remove_customer(customer_id):
                    print(f"Customer with ID '{customer_id}' removed.")
                else:
                    print(f"No customer found with ID '{customer_id}'.")
            elif choice == "3":
                name_query = input("Enter name to search: ")
                results = register.search_by_name(name_query)
                print_customers(results)
            elif choice == "4":
                print_customers(register.list_all())
            elif choice == "5":
                city = input("Filter by city (leave blank for no filter): ")
                customer_type = input(
                    "Filter by customer type (private/business, leave blank for no filter): "
                )
                results = register.filter_customers(city, customer_type)
                print_customers(results)
            elif choice == "6":
                filename = (
                    input(f"Enter CSV filename (default: {DEFAULT_CSV}): ").strip()
                    or DEFAULT_CSV
                )
                register.save_to_csv(filename)
                print(f"Customers saved to '{filename}'.")
            elif choice == "7":
                filename = (
                    input(f"Enter CSV filename to load (default: {DEFAULT_CSV}): ").strip()
                    or DEFAULT_CSV
                )
                register.load_from_csv(filename)
                print(f"Customers loaded from '{filename}'.")
            elif choice == "8":
                filename = (
                    input(f"Enter JSON filename (default: {DEFAULT_JSON}): ").strip()
                    or DEFAULT_JSON
                )
                register.save_to_json(filename)
                print(f"Customers saved to '{filename}'.")
            elif choice == "9":
                filename = (
                    input(f"Enter JSON filename to load (default: {DEFAULT_JSON}): ").strip()
                    or DEFAULT_JSON
                )
                register.load_from_json(filename)
                print(f"Customers loaded from '{filename}'.")
            elif choice == "0":
                print("Exiting the program.")
                break
            else:
                print("Invalid option. Please choose a valid number.")
        except models.DuplicateCustomerID as e:
            print(f"Duplicate ID error: {e}")
        except (ValueError, FileNotFoundError, OSError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()