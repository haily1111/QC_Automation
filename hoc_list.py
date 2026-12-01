results = ["PASS", "FAIL", "PASS", "PASS", "FAIL"]
passed = 0
failed = 0

for result in results:
    if result == "PASS":
        passed = passed + 1
    elif result == "FAIL":
        failed = failed + 1

print(f"số case PASS: {passed}")
print (f"số case FAIL: {failed}")
print(f"Tổng số case: {len(results)}")
print(f"Tỉ lệ PASS: {passed/len(results)*100}%")
