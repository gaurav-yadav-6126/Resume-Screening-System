from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load model only once
model = SentenceTransformer("all-MiniLM-L6-v2")


def get_embedding(text):
    """
    Generate embedding for text
    """

    embedding = model.encode(
        text,
        convert_to_numpy=True
    )

    return embedding


def semantic_score(resume_text, jd_text):
    """
    Calculate semantic similarity between
    Resume and Job Description
    """

    resume_embedding = get_embedding(resume_text)

    jd_embedding = get_embedding(jd_text)

    similarity = cosine_similarity(
        [resume_embedding],
        [jd_embedding]
    )[0][0]

    return round(similarity * 100, 2)


def batch_embeddings(text_list):
    """
    Generate embeddings for multiple texts
    """

    embeddings = model.encode(
        text_list,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    return embeddings