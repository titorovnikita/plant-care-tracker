import tempfile
import unittest
from pathlib import Path
from tracker import add_plant, load_plants, water_plant


class TestPlantTracker(unittest.TestCase):
    def test_add_and_water_plant(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = Path(tmpdir) / "test_plants.json"
            add_plant(db_path, "Fern", "soil", 5, "Indirect light")

            plants = load_plants(db_path)
            self.assertEqual(len(plants), 1)
            self.assertEqual(plants[0]["name"], "Fern")
            self.assertEqual(plants[0]["interval_days"], 5)

            water_plant(db_path, "Fern")
            updated = load_plants(db_path)
            self.assertEqual(len(updated), 1)


if __name__ == "__main__":
    unittest.main()
