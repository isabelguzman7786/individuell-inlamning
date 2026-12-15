import unittest
from models import (
    BusinessCustomer,
    Customer,
    DuplicateCustomerID,
    PrivateCustomer,
)

class TestModels(unittest.TestCase):
    def test_duplicate_customer_id_exception(self):
        err = DuplicateCustomerID("C001")
        self.assertIsInstance(err, Exception)
        self.assertEqual(err.customer_id, "C001")
        self.assertEqual(err.message, "Duplicate customer ID found: C001")
        self.assertEqual(str(err), "Duplicate customer ID found: C001")

    def test_base_customer_creation_and_str_repr(self):
        customer = Customer("  C000  ", "  Test Person ", " test@example.com ", "  Stockholm  ")
        self.assertEqual(customer.customer_id, "C000")
        self.assertEqual(customer.name, "Test Person")
        self.assertEqual(customer.email, "test@example.com")
        self.assertEqual(customer.city, "Stockholm")
        self.assertEqual(customer.customer_type_label(), "unknown")
        self.assertEqual(
            str(customer),
            "[unknown] C000 - Test Person (test@example.com, Stockholm)",
        )
        self.assertEqual(
            repr(customer),
            "Customer(customer_id='C000', name='Test Person')",
        )

    def test_empty_customer_id_raises_value_error(self):
        for bad_id in ["", "   "]:
            with self.subTest(customer_id=bad_id):
                with self.assertRaises(ValueError):
                    Customer(bad_id, "Anna Holm", "anna@exempel.se", "Malmö")

    def test_name_validation_and_setter(self):
        customer = PrivateCustomer(
            "C001", "Anna Holm", "anna@exempel.se", "Malmö", "19900101-0001"
        )
        customer.name = "  Anna Lindholm  "
        self.assertEqual(customer.name, "Anna Lindholm")

        for bad_name in ["", "   "]:
            with self.subTest(name=bad_name):
                with self.assertRaises(ValueError):
                    customer.name = bad_name
                with self.assertRaises(ValueError):
                    PrivateCustomer(
                        "C001", bad_name, "anna@exempel.se", "Malmö", "19900101-0001"
                    )

    def test_email_validation_and_setter(self):
        customer = PrivateCustomer(
            "C001", "Anna Holm", "anna@exempel.se", "Malmö", "19900101-0001"
        )
        customer.email = "  new.anna@exempel.se  "
        self.assertEqual(customer.email, "new.anna@exempel.se")

        invalid_emails = ["", "   ", "no-at-symbol.se", "@missinglocal.se", "missingdomain@"]
        for bad_email in invalid_emails:
            with self.subTest(email=bad_email):
                with self.assertRaises(ValueError):
                    customer.email = bad_email
                with self.assertRaises(ValueError):
                    PrivateCustomer(
                        "C001", "Anna Holm", bad_email, "Malmö", "19900101-0001"
                    )

    def test_private_customer_with_and_without_personal_id(self):
        with_id = PrivateCustomer(
            "C001", "Anna Holm", "anna@exempel.se", "Malmö", " 19900101-0001 "
        )
        self.assertIsInstance(with_id, Customer)
        self.assertEqual(with_id.personal_id, "19900101-0001")
        self.assertEqual(with_id.customer_type_label(), "private")
        self.assertEqual(
            str(with_id),
            "[private] C001 - Anna Holm (anna@exempel.se, Malmö), personal ID: 19900101-0001",
        )

        without_id = PrivateCustomer("C002", "Ola Nord", "ola@exempel.se", "Lund")
        self.assertEqual(without_id.personal_id, "")
        self.assertEqual(
            str(without_id),
            "[private] C002 - Ola Nord (ola@exempel.se, Lund)",
        )

    def test_business_customer_with_and_without_org_number(self):
        with_org = BusinessCustomer(
            "C003", "Nordform AB", "info@nordform.se", "Lund", " 556000-0001 "
        )
        self.assertIsInstance(with_org, Customer)
        self.assertEqual(with_org.org_number, "556000-0001")
        self.assertEqual(with_org.customer_type_label(), "business")
        self.assertEqual(
            str(with_org),
            "[business] C003 - Nordform AB (info@nordform.se, Lund), orgnr: 556000-0001",
        )

        without_org = BusinessCustomer(
            "C004", "Bolag AB", "info@bolag.se", "Stockholm"
        )
        self.assertEqual(without_org.org_number, "")
        self.assertEqual(
            str(without_org),
            "[business] C004 - Bolag AB (info@bolag.se, Stockholm)",
        )


if __name__ == "__main__":
    unittest.main()
# python3 -m unittest test_models.py -v