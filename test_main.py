import unittest
from main import organizationalHierarchy



class TestOrganizationalHierarchy(unittest.TestCase):
    def setUp(self):
        self.org = organizationalHierarchy("employees.json")

    def test_ceo_level(self):
        self.assertEqual(self.org.calculate_levels()[1],0)

    def test_employee_level(self):
        self.assertEqual(self.org.calculate_levels()[7],3)

    def test_sarah_subordinates(self):
        self.assertEqual(
            self.org.get_subordinates(2),
            [4,7,8,5,9,10]
        )

    def test_ceo_subordinates(self):
        self.assertEqual(len(self.org.get_subordinates(1)),11)

    def test_employee_without_subordinates(self):
        self.assertEqual(self.org.get_subordinates(7),[])

if __name__ == "__main__":
    unittest.main()