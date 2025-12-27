import random

# Texts grouped by level (6+ per level)
LEVEL_TEXTS = {
    1: [
        "The quick brown fox jumps over the lazy dog",
        "Hello world, welcome to typing practice",
        "Typing slowly helps you learn accuracy",
        "I love reading books on sunny days",
        "Python is an easy programming language to learn",
        "Practice typing every day to improve speed"
    ],
    2: [
        "Consistent practice is the key to improving typing speed",
        "Make sure to keep your fingers on the correct home row",
        "Accuracy is more important than speed in the beginning",
        "Typing regularly builds muscle memory in your fingers",
        "Focus on the letters first, then the words come naturally",
        "Avoid looking at the keyboard when practicing"
    ],
    3: [
        "Advanced typing includes learning punctuation and numbers efficiently",
        "Try typing longer sentences without making any mistakes",
        "Reading and typing simultaneously improves your cognitive skills",
        "Challenging yourself with new words helps expand vocabulary",
        "Complex sentences require careful finger placement and timing",
        "Typing exercises can include quotes, code snippets, or instructions"
    ],
    4: [
        "Flask allows developers to quickly build web applications in Python",
        "Typing paragraphs accurately requires focus and practice",
        "Error-free typing improves professional communication and coding skills",
        "Typing tests can include varying sentence lengths and complexity",
        "Keeping a proper posture is essential for long typing sessions",
        "Advanced typists can type at high speed with minimal mistakes"
    ],
    5: [
        "Mastery of typing is achieved through consistent practice and patience",
        "Complex sentences with punctuation, numbers, and symbols increase difficulty",
        "Professional typists can maintain high speed and accuracy under pressure",
        "Typing exercises may involve multiple paragraphs and challenging vocabulary",
        "Accuracy, speed, and rhythm are essential components of expert typing",
        "Elite typists often type 120 words per minute or more without errors"
    ]
}

# Function to get a random text for a level
def get_text(level):
    if level in LEVEL_TEXTS:
        return random.choice(LEVEL_TEXTS[level])
    else:
        return "Invalid level"
