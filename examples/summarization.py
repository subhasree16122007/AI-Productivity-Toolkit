
# Text Summarization Demonstration

text = """
Generative AI is a technology that can create new content.
It can generate text, images, code, and other types of content.
It is used in education, healthcare, business, and software development.
Prompt engineering helps users get better results from AI tools.
"""

# Simple demonstration: select the first two sentences
sentences = text.strip().split(".")

summary = ". ".join(
    sentence.strip() for sentence in sentences[:2] if sentence.strip()
)

print("ORIGINAL TEXT:")
print(text)

print("\nSUMMARY:")
print(summary + ".")
