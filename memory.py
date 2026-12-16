import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

FILE_PATH = Path(__file__).with_name("incident_data.json")


def load_incidents():
    if not FILE_PATH.exists():
        return []

    with open(FILE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def save_incident(record):
    incidents = load_incidents()

    record["id"] = max(
        [item.get("id", 0) for item in incidents],
        default=0
    ) + 1

    incidents.append(record)

    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(incidents, file, indent=4)

    return record


def search_similar_incidents(incident, top_k=3):
    incidents = load_incidents()

    if not incidents:
        return []

    documents = [
        str(item.get("incident", "")) + " " +
        str(item.get("root_cause", "")) + " " +
        str(item.get("resolution", ""))
        for item in incidents
    ]

    try:
        vectorizer = TfidfVectorizer()
        vectors = vectorizer.fit_transform(documents + [incident])

        scores = cosine_similarity(
            vectors[-1],
            vectors[:-1]
        ).flatten()

        ranked_indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:
            if scores[index] > 0:
                result = incidents[index].copy()
                result["similarity_score"] = round(
                    float(scores[index]), 3
                )
                results.append(result)

        return results

    except ValueError:
        return []