
import csv
import sys
import tempfile
import unittest

from pathlib import Path

# Add src directory to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from matcher.data_gen import generate_data


class TestDataGenerator(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.output_dir = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_generate_all_datasets(self):
        generate_data(self.output_dir)

        candidates = self.output_dir / "candidates.csv"
        jobs = self.output_dir / "jobs.csv"
        applications = self.output_dir / "applications.csv"

        self.assertTrue(candidates.exists())
        self.assertTrue(jobs.exists())
        self.assertTrue(applications.exists())

    def test_record_counts(self):
        generate_data(self.output_dir)

        expected = {
            "candidates.csv": 300,
            "jobs.csv": 60,
            "applications.csv": 1200
        }

        for filename, expected_count in expected.items():

            with open(
                self.output_dir / filename,
                encoding="utf-8",
                newline=""
            ) as file:

                rows = list(csv.DictReader(file))

            self.assertEqual(len(rows), expected_count)

    def test_application_outcomes_are_binary(self):
        generate_data(self.output_dir)

        with open(
            self.output_dir / "applications.csv",
            encoding="utf-8",
            newline=""
        ) as file:

            rows = list(csv.DictReader(file))

        for row in rows:
            self.assertIn(row["shortlisted"], ["0", "1"])

    def test_application_timestamps_span_six_months(self):
        generate_data(self.output_dir)

        with open(
            self.output_dir / "applications.csv",
            encoding="utf-8",
            newline=""
        ) as file:

            rows = list(csv.DictReader(file))

        dates = [row["applied_at"] for row in rows]

        self.assertEqual(min(dates), "2025-01-01 00:00:00")
        self.assertEqual(max(dates), "2025-06-30 23:59:59")

    def test_reproducible_outputs(self):
        first_dir = self.output_dir / "first"
        second_dir = self.output_dir / "second"

        generate_data(first_dir)
        generate_data(second_dir)

        filenames = [
            "candidates.csv",
            "jobs.csv",
            "applications.csv"
        ]

        for filename in filenames:

            first_bytes = (first_dir / filename).read_bytes()
            second_bytes = (second_dir / filename).read_bytes()

            self.assertEqual(first_bytes, second_bytes)

    def test_candidate_job_pairs_are_unique(self):
        generate_data(self.output_dir)

        with open(
            self.output_dir / "applications.csv",
            encoding="utf-8",
            newline=""
        ) as file:

            rows = list(csv.DictReader(file))

        pairs = [
            (row["candidate_id"], row["job_id"])
            for row in rows
        ]

        self.assertEqual(len(pairs), len(set(pairs)))


if __name__ == "__main__":
    unittest.main()
