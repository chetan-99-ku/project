# Dictionary example
student = {
    "name": "Chetan",
    "cgpa": 6.53,
    "marks": [65, 74, 56, 68, 96]
}

# Update value
student["cgpa"] = 7

# Remove a key
student.pop("name")

# Access value
print("CGPA of student:", student["cgpa"])

# Copy dictionary
student2 = student.copy()

# Update copy
student2["cgpa"] = 8

# Print both dictionaries
print("Original student:", student)
print("Copied student2:", student2)
