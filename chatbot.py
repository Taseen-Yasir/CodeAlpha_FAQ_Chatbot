import pandas as pd
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Get path of current script
base_dir = os.path.dirname(os.path.abspath(__file__))
faq_path = os.path.join(base_dir, "faq.csv")

# Load FAQ dataset
faq = pd.read_csv(faq_path)

# Convert questions to lowercase
questions = faq["Question"].astype(str).str.lower()

# Create TF-IDF vectors
vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)

print("=" * 50)
print("      AI & Machine Learning FAQ Chatbot")
print("Type 'exit' to quit")
print("=" * 50)

while True:
    user_input = input("\nYou: ").strip().lower()

    if user_input == "exit":
        print("Bot: Goodbye!")
        break

    if user_input == "":
        print("Bot: Please enter a question.")
        continue

    # Convert user question to vector
    user_vector = vectorizer.transform([user_input])

    # Calculate similarity
    similarity_scores = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match_index = similarity_scores.argmax()
    best_score = similarity_scores.max()

    # Confidence threshold
    if best_score < 0.30:
        print("Bot: Sorry, I don't know the answer to that question.")
    else:
        answer = faq.iloc[best_match_index]["Answer"]
        print("Bot:", answer)