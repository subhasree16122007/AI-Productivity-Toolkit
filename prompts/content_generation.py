
# Content Generation Demonstration

def generate_email(name, purpose):
    email = f"""
Subject: {purpose}

Dear {name},

I hope you are doing well.

I am writing this email regarding {purpose}.
Thank you for your time and consideration.

Best Regards,
Subhasree
"""
    return email


# Generate a sample email
result = generate_email(
    "Sir/Madam",
    "requesting permission to attend an AI workshop"
)

print("GENERATED EMAIL")
print("----------------")
print(result)
