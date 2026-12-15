class DuplicateCustomerID(Exception):
    """Exception raised when a duplicate customer ID is encountered."""

    def __init__(self, customer_id: str) -> None:
        self.customer_id = customer_id
        self.message = f"Duplicate customer ID found: {customer_id}"
        super().__init__(self.message)


class Customer:
    def __init__(self, customer_id: str, name: str, email: str, city: str) -> None:
        if not customer_id or not customer_id.strip():
            raise ValueError("Customer ID cannot be empty.")
        self.customer_id = customer_id.strip()
        self.name = name
        self.email = email
        self.city = city.strip()

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        cleaned = value.strip() if value else ""
        if "@" not in cleaned:
            raise ValueError("Invalid email address: must contain '@'.")
        local_part, _, domain_part = cleaned.partition("@")
        if not local_part or not domain_part:
            raise ValueError(
                "Invalid email address: must have both local and '@' domain parts."
            )
        self._email = cleaned

    def customer_type_label(self) -> str:
        return "unknown"

    def __str__(self) -> str:
        return f"[{self.customer_type_label()}] {self.customer_id} - {self.name} ({self.email}, {self.city})"

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"customer_id={self.customer_id!r}, name={self.name!r})"
        )


class PrivateCustomer(Customer):
    def __init__(
        self, customer_id: str, name: str, email: str, city: str, personal_id: str = ""
    ) -> None:
        super().__init__(customer_id, name, email, city)
        self.personal_id = personal_id.strip()

    def customer_type_label(self) -> str:
        return "private"

    def __str__(self) -> str:
        extra = f", personal ID: {self.personal_id}" if self.personal_id else ""
        return f"{super().__str__()}{extra}"


class BusinessCustomer(Customer):
    def __init__(
        self, customer_id: str, name: str, email: str, city: str, org_number: str = ""
    ) -> None:
        super().__init__(customer_id, name, email, city)
        self.org_number = org_number.strip()

    def customer_type_label(self) -> str:
        return "business"

    def __str__(self) -> str:
        extra = f", orgnr: {self.org_number}" if self.org_number else ""
        return f"{super().__str__()}{extra}"