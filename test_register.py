import csv
import json
import os
import tempfile
import unittest

from customer_register import CustomerRegister
from models import BusinessCustomer, DuplicateCustomerID, PrivateCustomer


class TestCustomerRegister(unittest.TestCase):
    def setUp(self) -> None:
        self.register = CustomerRegister()
        self.c1 = PrivateCustomer(
            "C001", "Anna Holm", "anna@exempel.se", "Malmö", "19900101-0001"
        )
        self.c2 = BusinessCustomer(
            "C002", "Nordform AB", "info@nordform.se", "Lund", "556000-0001"
        )
        self.c3 = PrivateCustomer(
            "C003", "Erik Lind", "erik@exempel.se", "Stockholm", "19850412-1122"
        )

    def test_add_and_list_all_returns_copy(self):
        self.register.add_customer(self.c1)
        self.register.add_customer(self.c2)

        customers = self.register.list_all()
        self.assertEqual(customers, [self.c1, self.c2])

        # Ändringar i den returnerade listan ska inte påverka registret
        customers.clear()
        self.assertEqual(len(self.register.list_all()), 2)

    def test_add_duplicate_customer_id_raises_error(self):
        self.register.add_customer(self.c1)
        duplicate = PrivateCustomer(
            "C001", "Annan Person", "annan@exempel.se", "Göteborg", "19920202-0002"
        )
        with self.assertRaises(DuplicateCustomerID) as ctx:
            self.register.add_customer(duplicate)
        self.assertEqual(ctx.exception.customer_id, "C001")

    def test_remove_customer_existing_and_missing(self):
        self.register.add_customer(self.c1)
        self.register.add_customer(self.c2)

        self.assertTrue(self.register.remove_customer("  C001  "))
        self.assertEqual(self.register.list_all(), [self.c2])
        self.assertFalse(self.register.remove_customer("C999"))

    def test_search_by_name_case_insensitive_and_blank(self):
        self.register.add_customer(self.c1)
        self.register.add_customer(self.c2)
        self.register.add_customer(self.c3)

        self.assertEqual(self.register.search_by_name("  anna "), [self.c1])
        self.assertEqual(self.register.search_by_name("FORM"), [self.c2])
        self.assertEqual(self.register.search_by_name(""), [])
        self.assertEqual(self.register.search_by_name("   "), [])

    def test_filter_customers_by_city_and_type(self):
        self.register.add_customer(self.c1)
        self.register.add_customer(self.c2)
        self.register.add_customer(self.c3)

        self.assertEqual(
            self.register.filter_customers(city=" malmö "), [self.c1]
        )
        self.assertEqual(
            self.register.filter_customers(customer_type="PRIVATE"),
            [self.c1, self.c3],
        )
        self.assertEqual(
            self.register.filter_customers(city="lund", customer_type="business"),
            [self.c2],
        )
        self.assertEqual(
            self.register.filter_customers(), [self.c1, self.c2, self.c3]
        )

    def test_save_and_load_csv_roundtrip(self):
        self.register.add_customer(self.c1)
        self.register.add_customer(self.c2)

        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "customers.csv")
            self.register.save_to_csv(path)

            loaded_register = CustomerRegister()
            loaded_register.load_from_csv(path)

            loaded = loaded_register.list_all()
            self.assertEqual(len(loaded), 2)
            self.assertIsInstance(loaded[0], PrivateCustomer)
            self.assertEqual(loaded[0].customer_id, "C001")
            self.assertEqual(loaded[0].personal_id, "19900101-0001")
            self.assertIsInstance(loaded[1], BusinessCustomer)
            self.assertEqual(loaded[1].customer_id, "C002")
            self.assertEqual(loaded[1].org_number, "556000-0001")

    def test_load_csv_errors(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            missing_path = os.path.join(tmpdir, "missing.csv")
            with self.assertRaises(FileNotFoundError):
                self.register.load_from_csv(missing_path)

            bad_type_path = os.path.join(tmpdir, "bad_type.csv")
            with open(bad_type_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(
                    ["customer_type", "customer_id", "name", "email", "city", "personal_id", "org_number"]
                )
                writer.writerow(["vip", "C001", "Anna", "anna@exempel.se", "Malmö", "", ""])

            with self.assertRaises(ValueError):
                self.register.load_from_csv(bad_type_path)

            dup_path = os.path.join(tmpdir, "dup.csv")
            with open(dup_path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(
                    ["customer_type", "customer_id", "name", "email", "city", "personal_id", "org_number"]
                )
                writer.writerow(["private", "C001", "Anna", "anna@exempel.se", "Malmö", "123", ""])
                writer.writerow(["private", "C001", "Erik", "erik@exempel.se", "Lund", "456", ""])

            with self.assertRaises(DuplicateCustomerID):
                self.register.load_from_csv(dup_path)

    def test_save_and_load_json_roundtrip(self):
        self.register.add_customer(self.c1)
        self.register.add_customer(self.c2)

        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "customers.json")
            self.register.save_to_json(path)

            loaded_register = CustomerRegister()
            loaded_register.load_from_json(path)

            loaded = loaded_register.list_all()
            self.assertEqual(len(loaded), 2)
            self.assertIsInstance(loaded[0], PrivateCustomer)
            self.assertEqual(loaded[0].personal_id, "19900101-0001")
            self.assertIsInstance(loaded[1], BusinessCustomer)
            self.assertEqual(loaded[1].org_number, "556000-0001")

    def test_load_json_errors(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            missing_path = os.path.join(tmpdir, "missing.json")
            with self.assertRaises(FileNotFoundError):
                self.register.load_from_json(missing_path)

            invalid_json_path = os.path.join(tmpdir, "broken.json")
            with open(invalid_json_path, "w", encoding="utf-8") as f:
                f.write("{not valid json")
            with self.assertRaises(ValueError):
                self.register.load_from_json(invalid_json_path)

            not_list_path = os.path.join(tmpdir, "dict.json")
            with open(not_list_path, "w", encoding="utf-8") as f:
                json.dump({"customer_id": "C001"}, f)
            with self.assertRaises(ValueError):
                self.register.load_from_json(not_list_path)

            dup_json_path = os.path.join(tmpdir, "dup.json")
            with open(dup_json_path, "w", encoding="utf-8") as f:
                json.dump(
                    [
                        {
                            "customer_type": "private",
                            "customer_id": "C001",
                            "name": "Anna",
                            "email": "anna@exempel.se",
                            "city": "Malmö",
                            "personal_id": "123",
                        },
                        {
                            "customer_type": "business",
                            "customer_id": "C001",
                            "name": "Bolag AB",
                            "email": "info@bolag.se",
                            "city": "Lund",
                            "org_number": "556000-0001",
                        },
                    ],
                    f,
                )
            with self.assertRaises(DuplicateCustomerID):
                self.register.load_from_json(dup_json_path)


if __name__ == "__main__":
    unittest.main()
# python3 -m unittest test_register.py -v