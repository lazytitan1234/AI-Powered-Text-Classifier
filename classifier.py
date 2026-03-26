categories = {
    'engineering': ['engine', 'car', 'mechanics', 'electronics'],
    'software development': ['code', 'programming', 'software', 'web'],
    'business': ['marketing', 'finance', 'management', 'recruitment'],
    'science': ['biology', 'physics', 'chemistry', 'lab']
}

user_input = input('Enter a topic: ').lower()

best_match = 'unknown'
max_score = 0

for category, keywords in categories.items():
    score = sum(1 for keyword in keywords if keyword in user_input)
    if score > max_score:
        max_score = score
        best_match = category

print(f'Predicted category: {best_match}')