# AI & Machine Learning FAQ Chatbot

## Overview

This project is a simple AI & Machine Learning FAQ Chatbot developed using Python, Pandas, and Scikit-learn. The chatbot uses Natural Language Processing (NLP) techniques to match user questions with the most relevant answers from a predefined FAQ database.

## Features

* FAQ-based chatbot
* Natural Language Processing using TF-IDF
* Cosine Similarity for question matching
* Confidence score for responses
* Handles unknown questions gracefully
* Command-line interface
* Easily expandable FAQ database

## Technologies Used

* Python
* Pandas
* Scikit-learn
* TF-IDF Vectorization
* Cosine Similarity

## Project Structure

CodeAlpha_FAQ_Chatbot/

├── chatbot.py

├── faq.csv

├── requirements.txt

└── README.md

## Installation

1. Clone the repository:

git clone <repository-link>

2. Navigate to the project folder:

cd CodeAlpha_FAQ_Chatbot

3. Install dependencies:

pip install -r requirements.txt

## Running the Chatbot

Run the following command:

python chatbot.py

Example:

You: What is machine learning?

Bot: Machine Learning is a subset of AI that learns patterns from data.

## How It Works

1. FAQ data is loaded from faq.csv.
2. Questions are converted into TF-IDF vectors.
3. User input is vectorized.
4. Cosine similarity is calculated between the user query and stored questions.
5. The answer corresponding to the most similar question is returned.

## Sample Questions

* What is AI?
* What is Machine Learning?
* What is Deep Learning?
* What is NLP?
* What is Computer Vision?
* What is supervised learning?
* What is overfitting?

## Future Improvements

* Web interface using Streamlit
* Voice-based interaction
* Larger knowledge base
* Integration with Large Language Models (LLMs)
* Multi-language support

## Author

Taseen Yasir Pritam

## Internship

Developed as part of the CodeAlpha Internship Program.
