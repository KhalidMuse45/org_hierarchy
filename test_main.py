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

    def test_direct_manager(self):
        self.assertEqual(self.org.get_manager(7), 4)

    def test_ceo_manager(self):
        self.assertIsNone(self.org.get_manager(1))

    def test_direct_reports(self):
        self.assertEqual(self.org.get_direct_reports(2), [4, 5])

    def test_management_chain(self):
        self.assertEqual(
            self.org.get_management_chain(7), [7, 4, 2, 1]
        )

    def test_sister_teams(self):
        self.assertEqual(self.org.get_sister_teams(7), [5])

    def test_common_manager(self):
        self.assertEqual(self.org.get_common_manager(7, 9), 2)

    def test_distance(self):
        self.assertEqual(self.org.get_distance(7, 9), 4)

    def test_distance_same_employee(self):
        self.assertEqual(self.org.get_distance(7, 7), 0)

if __name__ == "__main__":
    unittest.main()