"""Read-only probe for BRIO Dissection's mesh dependencies."""
import importlib
import importlib.util
import json
import struct
import sys

MESH_PACKAGES = (
    ("pymeshlab", "pymeshlab"), ("mapbox_earcut", "mapbox-earcut"),
    ("shapely", "shapely"), ("networkx", "networkx"),
)
PACKAGES = (
    ("numpy", "numpy"), ("scipy", "scipy"), ("trimesh", "trimesh"), ("PIL", "Pillow"),
) + MESH_PACKAGES


def probe(verify=False):
    checks = []
    for module, package in PACKAGES:
        entry = {"module": module, "package": package, "status": "available"}
        try:
            if importlib.util.find_spec(module) is None:
                entry["status"] = "missing"
            elif verify:
                importlib.import_module(module)
        except Exception as error:
            entry.update(status="broken", error=str(error)[-500:])
        checks.append(entry)
    return {"python": sys.executable, "version": sys.version.split()[0],
            "compatible": sys.version_info[:2] == (3, 12) and struct.calcsize("P") == 8,
            "verified": verify, "checks": checks, "resourcesMissing": []}


if __name__ == "__main__":
    print("GAMEBRAIN_ENV=" + json.dumps(probe("--verify" in sys.argv)), flush=True)
