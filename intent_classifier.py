
import pandas as pd
import re

# Load medicine dataset
df = pd.read_csv("medicine_preprocessed.csv")

# Prepare medicine names
medicine_names = (
    df["name"]
    .dropna()
    .astype(str)
    .str.lower()
    .str.strip()
    .unique()
)

def classify_intent(query):

    text = query.lower().strip()

    # 1. Side Effects
    side_effect_words = [
        "side effect", "side effects",
        "vomiting", "nausea", "diarrhea",
        "headache", "dizziness", "pain"
    ]

    # 2. Medicine Uses
    use_words = [
        "uses", "use", "treatment",
        "infection", "fever", "disease",
        "what is it used for"
    ]

    # 3. Therapeutic Class
    class_words = [
        "therapeutic class", "drug class",
        "medicine class", "category"
    ]

    # 4. Habit Forming
    habit_words = [
        "habit forming", "addiction",
        "addictive", "dependence"
    ]

    # Check explicit intent first
    if any(word in text for word in side_effect_words):
        return "Side Effects"

    if any(word in text for word in use_words):
        return "Medicine Uses"

    if any(word in text for word in class_words):
        return "Therapeutic Class"

    if any(word in text for word in habit_words):
        return "Habit Forming"

    # 5. Medicine Name Detection
    query_words = set(re.findall(r"[a-z0-9]+", text))

    for name in medicine_names:

        name_words = set(re.findall(r"[a-z0-9]+", name))

        if query_words and query_words.issubset(name_words):
            return "Medicine Name"

    return "General Medicine Search"


# Test examples
test_queries = [
    "vomiting nausea",
    "bacterial infection",
    "therapeutic class",
    "is it habit forming",
    "augmentin 625",
    "side effects of augmentin 625"
]

for query in test_queries:

    result = classify_intent(query)

    print("Query:", query)
    print("Detected Intent:", result)
    print("---------------------------")
