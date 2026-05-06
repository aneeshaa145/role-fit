def map_similarity_to_score(similarity):
    similarity = max(0.0, min(1.0, similarity))

    if similarity > 0.85:
        return round(90 + ((similarity - 0.85) / 0.15) * 10, 2)
    if similarity > 0.70:
        return round(75 + ((similarity - 0.70) / 0.15) * 15, 2)
    if similarity > 0.50:
        return round(60 + ((similarity - 0.50) / 0.20) * 15, 2)
    if similarity > 0.30:
        return round(40 + ((similarity - 0.30) / 0.20) * 20, 2)

    return round(20 + (similarity / 0.30) * 20, 2)
