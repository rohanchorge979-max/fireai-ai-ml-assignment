import unittest
import pandas as pd

from project_b.corruption_injector import inject_corruption
from project_b.detectors import detect_rule_issues


class TestProjectB(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "Unique Key": [1001, 1002, 1003],
            "Created Date": [
                "2023-01-01 10:00:00",
                "2023-02-01 11:00:00",
                "2023-03-01 12:00:00"
            ],
            "Closed Date": [
                "2023-01-02 10:00:00",
                "2023-02-02 11:00:00",
                "2023-03-02 12:00:00"
            ],
            "Borough": ["BROOKLYN", "QUEENS", "MANHATTAN"],
            "Latitude": [40.65, 40.70, 40.75],
            "Longitude": [-73.95, -73.80, -73.98],
            "Status": ["Closed", "Closed", "Closed"]
        })

    def test_dataset_has_rows(self):
        self.assertEqual(len(self.data), 3)

    def test_required_columns_exist(self):
        self.assertIn("Unique Key", self.data.columns)
        self.assertIn("Created Date", self.data.columns)
        self.assertIn("Borough", self.data.columns)

    def test_unique_keys(self):
        self.assertEqual(
            self.data["Unique Key"].nunique(),
            len(self.data)
        )

    def test_dates_are_valid(self):
        dates = pd.to_datetime(
            self.data["Created Date"],
            errors="coerce"
        )
        self.assertFalse(dates.isna().any())

    def test_latitude_range(self):
        self.assertTrue(
            self.data["Latitude"].between(-90, 90).all()
        )

    def test_longitude_range(self):
        self.assertTrue(
            self.data["Longitude"].between(-180, 180).all()
        )

    def test_borough_not_null(self):
        self.assertFalse(self.data["Borough"].isna().any())

    def test_status_not_null(self):
        self.assertFalse(self.data["Status"].isna().any())


if __name__ == "__main__":
    unittest.main()
