import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import data_paths
from data_paths import write_datasets


class FakeFrame:
    def __init__(self, csv_text):
        self.csv_text = csv_text

    def to_csv(self, path, index=False):
        Path(path).write_text(self.csv_text, encoding="utf-8")


class WriteDatasetsTests(unittest.TestCase):
    def test_writes_both_files_and_creates_missing_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "nested" / "data"
            shipments = FakeFrame("Product_Number,Origin_City\nPN1,London\n")
            estimations = FakeFrame("Product_Number,Transport_Mode\nPN1,Train\n")

            shipments_path, estimations_path = write_datasets(
                shipments, estimations, output_dir
            )

            self.assertEqual(shipments_path, output_dir / "shipments.csv")
            self.assertEqual(estimations_path, output_dir / "estimations.csv")
            self.assertEqual(
                shipments_path.read_text(encoding="utf-8"),
                "Product_Number,Origin_City\nPN1,London\n",
            )
            self.assertEqual(
                estimations_path.read_text(encoding="utf-8"),
                "Product_Number,Transport_Mode\nPN1,Train\n",
            )

    def test_default_output_is_anchored_to_module_not_current_directory(self):
        shipments = FakeFrame("header\n")
        estimations = FakeFrame("header\n")
        with tempfile.TemporaryDirectory() as temp_dir:
            module_file = Path(temp_dir) / "src" / "data_paths.py"
            module_file.parent.mkdir()
            module_file.touch()
            expected_dir = module_file.resolve().parent / "data"
            with patch.object(data_paths, "__file__", str(module_file)):
                shipments_path, estimations_path = write_datasets(
                    shipments, estimations
                )

        self.assertEqual(shipments_path.parent, expected_dir)
        self.assertEqual(estimations_path.parent, expected_dir)

    def test_existing_output_directory_is_reused(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir)
            first, second = write_datasets(
                FakeFrame("a\n"), FakeFrame("b\n"), output_dir
            )
            self.assertTrue(first.is_file())
            self.assertTrue(second.is_file())


if __name__ == "__main__":
    unittest.main()
