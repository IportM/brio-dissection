"""Dependency checks are synthetic: no package installation or mesh import."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import probe_environment


class MeshEnvironmentTest(unittest.TestCase):
    def test_only_mesh_dependencies_are_required(self):
        packages = dict(probe_environment.PACKAGES)
        self.assertEqual(packages["mapbox_earcut"], "mapbox-earcut")
        for module in ("pymeshlab", "shapely", "networkx"):
            self.assertEqual(packages[module], module)
        for module in ("ants", "tensorflow", "antspynet", "nibabel"):
            self.assertNotIn(module, packages)

    def test_missing_earcut_is_detected_before_a_job_starts(self):
        with patch.object(probe_environment.importlib.util, "find_spec",
                          side_effect=lambda name: None if name == "mapbox_earcut" else object()):
            report = probe_environment.probe()
        missing = [entry for entry in report["checks"] if entry["status"] == "missing"]
        self.assertEqual(missing, [{"module": "mapbox_earcut", "package": "mapbox-earcut", "status": "missing"}])

    def test_broken_mesh_dependency_is_not_reported_ready(self):
        with patch.object(probe_environment.importlib.util, "find_spec", return_value=object()), \
                patch.object(probe_environment.importlib, "import_module", side_effect=ImportError("incompatible binary")):
            report = probe_environment.probe(verify=True)
        self.assertTrue(all(entry["status"] == "broken" for entry in report["checks"]))


if __name__ == "__main__":
    unittest.main()
