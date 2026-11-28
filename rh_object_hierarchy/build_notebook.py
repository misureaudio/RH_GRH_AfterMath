"""Assemble RH_Lean_Object_Hierarchy_Notebook_v0.ipynb from the section modules."""
import importlib
import pathlib
import sys

import nbformat as nbf

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from sections import SECTION_ORDER  # noqa: E402

OUT = HERE / "RH_Lean_Object_Hierarchy_Notebook_v0.ipynb"


def build() -> pathlib.Path:
    nb = nbf.v4.new_notebook()
    nb.metadata.update({
        "kernelspec": {"display_name": "Python (rhnb .venv)", "language": "python", "name": "rhnb"},
        "language_info": {"name": "python", "version": "3.11"},
    })
    cells = []
    n_code = 0
    for name in SECTION_ORDER:
        mod = importlib.import_module(f"sections.{name}")
        cells.append(nbf.v4.new_markdown_cell(f"# {mod.TITLE}"))
        for kind, text in mod.CELLS:
            if kind == "md":
                cells.append(nbf.v4.new_markdown_cell(text))
            elif kind == "code":
                cells.append(nbf.v4.new_code_cell(text))
                n_code += 1
            else:
                raise ValueError(f"{name}: bad cell kind {kind!r}")
    nb.cells = cells
    nbf.validate(nb)
    nbf.write(nb, str(OUT))
    print(f"wrote {OUT.name}: {len(cells)} cells ({n_code} code)")
    return OUT


if __name__ == "__main__":
    build()
