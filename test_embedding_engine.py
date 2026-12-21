
import numpy as np

from embeddings.embedding_engine import (
    get_embedding_model,
    generate_embeddings,
    generate_query_embedding
)

print("\n===== GIET EMBEDDING ENGINE TEST =====")

# Test sentences
texts = [
    "আমি প্রায় ৯ বছর ধরে শিক্ষকতা করছি।",
    "I have around 9 years of teaching experience.",
    "বাংলাদেশের রাজধানী ঢাকা।"
]

# Generate document embeddings
vectors = generate_embeddings(texts)

print("\n1. Embedding Generation")

for index, vector in enumerate(vectors, start=1):
    print(f"Text {index}: Dimension = {len(vector)}")

# Check normalization
print("\n2. Normalization Test")

for index, vector in enumerate(vectors, start=1):
    norm = np.linalg.norm(vector)
    print(f"Vector {index} Norm = {norm:.6f}")

# Query embedding test
print("\n3. Query Embedding Test")

query = "How many years of teaching experience?"
query_vector = generate_query_embedding(query)

print("Query Dimension:", len(query_vector))

# Cross-language semantic similarity
print("\n4. Cross-language Similarity Test")

similarity = np.dot(
    np.array(vectors[0]),
    np.array(vectors[1])
)

print("Bangla-English Similarity:", round(float(similarity), 4))

# Model caching test
print("\n5. Model Caching Test")

model_1 = get_embedding_model()
model_2 = get_embedding_model()

print("Same Model Instance:", model_1 is model_2)

print("\n===== TEST COMPLETED =====")
