# Creating a dictionary
student = {
    "name": "Alice",
    "age": 20,
    "grade": "A"
}

# Accessing values by key
print(student["name"])  # Alice
print(student["age"])   # 20

# Adding a new key-value pair
student["major"] = "Physics"

# Updating a value
student["grade"] = "A+"

# Deleting a key-value pair
del student["age"]

# Displaying all key-value pairs
for key, value in student.items():
    print(key, ":", value)

