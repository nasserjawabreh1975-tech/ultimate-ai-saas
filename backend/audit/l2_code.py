import os
from audit.core import run_check

def run():
    py_files = []
    for root,_,files in os.walk("."):
        for f in files:
            if f.endswith(".py"):
                py_files.append(f)
    return run_check("code_files", len(py_files)>5, min(len(py_files),10))
