
import json
# Create data
test_cases = [
    {"id": "TC_001",
    "title": "verify login success",
    "preconditions": "Chrome Browser",
    "Steps": "Open-click-insert-check",
    "expected": "Login Success"},
    {"id": "TC_001",
        "title": "verify login success",
        "preconditions": "Chrome Browser",
        "Steps": "Open-click-insert-check",
        "expected": "Login Success"},
   {"id": "TC_002",  
        "title": "verify login failure",
        "preconditions": "Chrome Browser",
        "Steps": "Open-click-insert-invalid-check",
        "expected": "Error Message Shown"
    }

]
# Save data into JSON file
with open("test.json", "w") as f:
    json.dump(test_cases, f, indent=4)
print("Data saved!")
# Load data from JSON file
with open("test.json", "r") as f:
    data = json.load(f)
# print("Loaded Data:")
# print(data)
# print("Id:",data["id"])
# print("Title:",data["title"])
# display all the data.
#display specific fields and record
print("ID : ", data[0]["id"])
print("Title : ", data[0]["title"])
print("COmplete : ", data[2])
#to display all the records
for tc in data:
    print(tc)