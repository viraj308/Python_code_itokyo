equipment_codes = {"MIC01", "CAM02", "TRP03"}

for code in equipment_codes:
    print(code)

equipment_codes.add("LGT04")
equipment_codes.update(["CAM05", "BAT06"])
equipment_codes.remove("CAM02")
# equipment_codes.discard("MIX07")
print()
print("Updated equipment codes:")


for code in equipment_codes:
    print(code)