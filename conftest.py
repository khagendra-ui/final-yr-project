# Ignore legacy script-style integration tests that require a running backend
pytest_collect_ignore = [
    "backend_test.py",
    "access_control_test.py",
    "detailed_test.py",
]
