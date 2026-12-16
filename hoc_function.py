def dem_pass(results):
    passed = 0
    for result in results:
        if result == "PASS":
            passed = passed + 1
    return passed

so_pass = dem_pass(["PASS", "FAIL", "SKIP", "PASS", "FAIL", "SKIP"])
print(f"số case PASS : {so_pass}")

def dem_ket_qua(results, trang_thai):
    count = 0

    for result in results:
        if result == trang_thai:
            count = count + 1
    return count

with open("ket_qua.txt", encoding="utf-8") as file:
    du_lieu = file.read().splitlines()
print("Dữ liệu trong file ket_qua.txt:", du_lieu)
so_fail = dem_ket_qua(du_lieu, "FAIL")

print(f"số case FAIL: {so_fail}")

