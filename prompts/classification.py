
# Text Classification Demonstration

def classify_text(text):
    positive_words = ["good", "great", "excellent", "happy", "useful"]
    negative_words = ["bad", "poor", "sad", "difficult", "worst"]

    text = text.lower()

    positive_count = sum(word in text for word in positive_words)
    negative_count = sum(word in text for word in negative_words)

    if positive_count > negative_count:
        return "Positive"
    elif negative_count > positive_count:
        return "Negative"
    else:
        return "Neutral"


sentences = [
    "Generative AI is very useful.",
    "Learning programming is difficult.",
    "Python is a programming language."
]

print("TEXT CLASSIFICATION")
print("-------------------")

for sentence in sentences:
    result = classify_text(sentence)
    print("Text:", sentence)
    print("Category:", result)
    print()
