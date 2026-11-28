"""Headless execution driver. Kernel 'rhnb' is pinned to D:/Source/hermes-dir/.venv.

Registers the kernel automatically if missing, executes the notebook in place
(with outputs), scans for errors, and exits nonzero on any failure.
"""
import subprocess
import sys
import time
import pathlib

import nbformat
from nbclient import NotebookClient

HERE = pathlib.Path(__file__).parent
NB = HERE / "RH_Lean_Object_Hierarchy_Notebook_v0.ipynb"
VENV_PY = r"D:/Source/hermes-dir/.venv/Scripts/python.exe"


def ensure_kernel():
    out = subprocess.run([VENV_PY, "-m", "jupyter", "kernelspec", "list"],
                         capture_output=True, text=True).stdout
    if "rhnb" not in out:
        subprocess.run([VENV_PY, "-m", "ipykernel", "install", "--name", "rhnb",
                        "--display-name", "Python (rhnb .venv)", "--user"],
                       check=True, capture_output=True, text=True)
        print("registered kernel rhnb ->", VENV_PY)


def main():
    ensure_kernel()
    nb = nbformat.read(NB, as_version=4)
    t0 = time.time()
    client = NotebookClient(nb, kernel_name="rhnb", timeout=300,
                            resources={"metadata": {"path": str(HERE)}})
    client.execute()
    dt = time.time() - t0
    nbformat.write(nb, str(NB))
    errs = []
    for i, cell in enumerate(nb.cells):
        for o in cell.get("outputs", []):
            if o.get("output_type") == "error":
                errs.append((i, o.get("ename"), o.get("evalue")))
    kname = nb.metadata.get("kernelspec", {}).get("name")
    print(f"executed {len(nb.cells)} cells in {dt:.1f}s; kernel={kname}; "
          f"errors={len(errs)}")
    for e in errs[:10]:
        print("ERROR cell", e)
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
