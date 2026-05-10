"""Validator for the generated backend and frontend.

Checks that all required files exist and that the FastAPI app can be
imported without errors.
"""

import importlib
import sys
import os

# Backend validation
backend_path = "/home/yutw/project/md_templates/results/singlehousemanagement/backend"
frontend_path = "/home/yutw/project/md_templates/results/singlehousemanagement/frontend"

# Ensure backend package can be imported
sys.path.insert(0, backend_path)
try:
    import main as backend_main
    print("Backend import succeeded.")
except Exception as e:
    print("Backend import failed:", e)

# Ensure frontend files exist (just check a few key files)
required_frontend_files = [
    "src/main.ts",
    "src/App.vue",
    "src/components/ContractCreate.vue",
    "vite.config.ts",
    "package.json",
]
for f in required_frontend_files:
    path = os.path.join(frontend_path, f)
    if not os.path.exists(path):
        print(f"Missing frontend file: {path}")
    else:
        print(f"Found frontend file: {path}")

print("Validation complete.")
