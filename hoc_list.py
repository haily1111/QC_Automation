results = ["PASS", "FAIL", "PASS", "PASS", "FAIL"]
passed = 0

for result in results:
    if result == "PASS":
        passed = passed + 1

print(f"số case PASS: {passed}")