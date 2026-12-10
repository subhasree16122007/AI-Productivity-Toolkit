
import json

# Student information
student = {
    "name": "Subhasree",
    "department": "Artificial Intelligence and Data Science",
    "year": "Second Year",
    "skills": ["Python", "Java", "C++"]
}

# Convert information into JSON format
structured_output = json.dumps(student, indent=4)

print("STRUCTURED AI OUTPUT")
print("--------------------")
print(structured_output)
