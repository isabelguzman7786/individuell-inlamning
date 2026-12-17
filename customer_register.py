import csv
import json

from models import (
    BusinessCustomer,
    Customer,
    DuplicateCustomerID,
    PrivateCustomer,
)

class CustomerRegister:
    """Manages customers, search, filtering, and CSV/JSON persistence."""
    def __init__(self) -> None:
        self._customers: list[Customer] = []

    def add_customer(self,customer: Customer) -> None:
        if any(
            existing.customer_id == customer.customer_id 
            for existing in self._customers
        ):
            raise DuplicateCustomerID(customer.customer_id)
        self._customers.append(customer)

    def remove_customer(self, customer_id: str) -> bool:
        target_id = customer_id.strip()
        for index, customer in enumerate(self._customers):
            if customer.customer_id == target_id:
                del self._customers[index]
                return True
        return False

    def search_by_name(self, query: str) -> list [Customer]:
        needle = query.strip().lower()
        if not needle:
            return[]
        return[
            customer
            for customer in self._customers
            if needle in customer.name.lower()
        ]
    
    def list_all(self) -> list[Customer]:
        return list(self._customers)

    def filter_customers(
            self, city: str = "", customer_type: str = ""
    ) -> list[Customer]:
        """Filters customers by city and/or customer_type ('private'/'business)."""
        city_query = city.strip().lower()
        type_query = customer_type.strip().lower()
        return[
            customer
            for customer in self._customers
            if (not city_query or customer.city.lower() == city_query)
            and(not type_query or customer.customer_type_label().lower() == type_query)
        ]

    def save_to_csv(self, filename: str) -> None:
        try:
            with open(filename, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(
                    [
                        "customer_type",
                        "customer_id",
                        "name",
                        "email",
                        "city",
                        "personal_id",
                        "org_number",
                    ]
                )
                for customer in self._customers:
                    personal_id = (
                        customer.personal_id
                        if isinstance(customer, PrivateCustomer)
                        else ""
                    )
                    org_number = (
                        customer.org_number
                        if isinstance(customer, BusinessCustomer)
                        else ""
                    )
                    writer.writerow(
                        [
                            customer.customer_type_label(),
                            customer.customer_id,
                            customer.name,
                            customer.email,
                            customer.city,
                            personal_id,
                            org_number,
                        ]
                    )
        except OSError as e:
            raise OSError(f"Could not save CSV file '{filename}': {e}") from e
        
    def load_from_csv(self, filename: str) -> None:
        try:
            with open(filename, "r", newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
        except FileNotFoundError as e:
            raise FileNotFoundError(f"CSV file '{filename}' was not found") from e

        new_list: list[Customer] = []
        for row in rows:
            customer_type = (row.get("customer_type") or "").strip().lower()
            customer_id = (row.get("customer_id") or "").strip()
            name = row.get("name") or ""
            email = row.get("email") or ""
            city = (row.get("city") or "").strip()

            if customer_type == "private":
                customer = PrivateCustomer(
                    customer_id, name, email, city, row.get("personal_id") or ""
                )
            elif customer_type == "business":
                customer = BusinessCustomer(
                    customer_id, name, email, city, row.get("org_number") or ""
                )
            else:
                raise ValueError(f"Invalid customer_type in CSV: '{customer_type}'")

            if any(
                existing.customer_id == customer.customer_id
                for existing in new_list
            ):
                raise DuplicateCustomerID(customer.customer_id)
            new_list.append(customer)

        self._customers = new_list

    def save_to_json(self, filename: str) -> None:
        data = [
            {
                "customer_type": customer.customer_type_label(),
                "customer_id": customer.customer_id,
                "name": customer.name,
                "email": customer.email,
                "city": customer.city,
                "personal_id": (
                    customer.personal_id
                    if isinstance(customer, PrivateCustomer)
                    else ""
                ),
                "org_number": (
                    customer.org_number
                    if isinstance(customer, BusinessCustomer)
                    else ""
                ),
            }
            for customer in self._customers
        ]
        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except OSError as e:
            raise OSError(f"Could not save JSON file '{filename}': {e}") from e

    def load_from_json(self, filename: str) -> None:
        try:
            with open(filename, "r", encoding="utf-8") as f:
                raw = json.load(f)
        except FileNotFoundError as e:
            raise FileNotFoundError(f"JSON file '{filename}' was not found.") from e
        except (OSError, json.JSONDecodeError) as e:
            raise ValueError(f"Invalid JSON file '{filename}': {e}") from e

        if not isinstance(raw, list):
            raise ValueError("JSON root must be a list of customers.")

        new_list: list[Customer] = []
        for item in raw:
            if not isinstance(item, dict):
                raise ValueError("Each item in the JSON list must be an object.")
            customer_type = str(item.get("customer_type") or "").strip().lower()
            customer_id = str(item.get("customer_id") or "").strip()
            name = str(item.get("name") or "")
            email = str(item.get("email") or "")
            city = str(item.get("city") or "").strip()

            if customer_type == "private":
                customer = PrivateCustomer(
                    customer_id, name, email, city, str(item.get("personal_id") or "")
                )
            elif customer_type == "business":
                customer = BusinessCustomer(
                    customer_id, name, email, city, str(item.get("org_number") or "")
                )
            else:
                raise ValueError(f"Invalid customer_type in JSON: '{customer_type}'")

            if any(
                existing.customer_id == customer.customer_id
                for existing in new_list
            ):
                raise DuplicateCustomerID(customer.customer_id)
            new_list.append(customer)

        self._customers = new_list



