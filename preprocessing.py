
import pandas as pd
import re
import nltk

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Load cleaned dataset
df = pd.read_csv("medicine_cleaned.csv")

# Initialize NLP tools
stop_words = set(stopwords.words("english"))

# Preserve important medical negation words
stop_words = stop_words - {"no", "not", "nor", "without"}

lemmatizer = WordNetLemmatizer()


# 1. Combine medicine information
df["Text"] = (
    df["Uses"].fillna("") + " " +
    df["Side Effects"].fillna("")
)


# 2. Text normalization
def normalize_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


df["Normalized_Text"] = df["Text"].apply(normalize_text)


# 3. Tokenization
df["Tokens"] = df["Normalized_Text"].apply(
    word_tokenize
)


# 4. Stopword removal
df["Filtered_Tokens"] = df["Tokens"].apply(
    lambda words: [
        word for word in words
        if word not in stop_words
    ]
)


# 5. Lemmatization
df["Lemmatized_Text"] = df["Filtered_Tokens"].apply(
    lambda words: " ".join(
        lemmatizer.lemmatize(word)
        for word in words
    )
)


# Display sample results
print("\nORIGINAL TEXT:")
print(df["Text"].iloc[0])

print("\nNORMALIZED TEXT:")
print(df["Normalized_Text"].iloc[0])

print("\nTOKENIZED WORDS:")
print(df["Tokens"].iloc[0])

print("\nAFTER STOPWORD REMOVAL:")
print(df["Filtered_Tokens"].iloc[0])

print("\nAFTER LEMMATIZATION:")
print(df["Lemmatized_Text"].iloc[0])


# Save processed dataset
df.to_csv("medicine_preprocessed.csv", index=False)

print("\nNLP PREPROCESSING COMPLETED!")
print("Final Shape:", df.shape)
print("Saved as medicine_preprocessed.csv")
