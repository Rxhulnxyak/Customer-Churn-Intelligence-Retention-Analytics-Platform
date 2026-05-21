import json
import os

def convert_py_to_ipynb(py_path, ipynb_path):
    print(f"Converting {py_path} -> {ipynb_path}...")
    if not os.path.exists(py_path):
        print(f"Error: {py_path} does not exist!")
        return

    with open(py_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    cells = []
    current_cell_type = None
    current_source = []

    def flush_cell():
        nonlocal current_cell_type, current_source
        if current_cell_type is not None:
            # Strip trailing empty lines from source
            while current_source and current_source[-1].strip() == "":
                current_source.pop()
            
            if current_source:
                if current_cell_type == "markdown":
                    # Remove comment symbol '# ' from markdown lines if they start with it
                    cleaned_source = []
                    for line in current_source:
                        stripped = line.lstrip()
                        if stripped.startswith("# "):
                            cleaned_source.append(stripped[2:])
                        elif stripped.startswith("#"):
                            cleaned_source.append(stripped[1:])
                        else:
                            cleaned_source.append(line)
                    source_lines = cleaned_source
                else:
                    source_lines = current_source

                cell = {
                    "cell_type": current_cell_type,
                    "metadata": {},
                    "source": source_lines
                }
                if current_cell_type == "code":
                    cell["execution_count"] = None
                    cell["outputs"] = []
                cells.append(cell)
            current_source = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("# %% [markdown]"):
            flush_cell()
            current_cell_type = "markdown"
        elif stripped.startswith("# %%"):
            flush_cell()
            current_cell_type = "code"
        else:
            if current_cell_type is not None:
                current_source.append(line)

    flush_cell()

    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {
                    "name": "ipython",
                    "version": 3
                },
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.12.10"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }

    os.makedirs(os.path.dirname(ipynb_path), exist_ok=True)
    with open(ipynb_path, "w", encoding="utf-8") as f:
        json.dump(notebook, f, indent=1)
    print(f"Successfully created notebook at {ipynb_path}")

if __name__ == "__main__":
    # Test execution or list conversions
    import sys
    if len(sys.argv) == 3:
        convert_py_to_ipynb(sys.argv[1], sys.argv[2])
