import csv
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        # TODO: Implement recommendation logic
        return self.songs[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        # TODO: Implement explanation logic
        return "Explanation placeholder"

def load_songs(csv_path: str) -> List[Dict]:
    """
    Loads songs from a CSV file.
    Required by src/main.py
    """
    songs: List[Dict] = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            songs.append({
                "id": int(row["id"]),
                "title": row["title"],
                "artist": row["artist"],
                "genre": row["genre"],
                "mood": row["mood"],
                "energy": float(row["energy"]),
                "tempo_bpm": float(row["tempo_bpm"]),
                "valence": float(row["valence"]),
                "danceability": float(row["danceability"]),
                "acousticness": float(row["acousticness"]),
            })
    print(f"Loaded {len(songs)} songs from {csv_path}")
    return songs

# Experiment: doubled energy weight (4.0) to test sensitivity; disabled, baseline restored
# ENERGY_WEIGHT = 4.0
ENERGY_WEIGHT = 2.0

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """
    Scores a single song against user preferences.
    Required by recommend_songs() and src/main.py
    """
    score = 0.0
    reasons: List[str] = []

    # Energy: reward closeness to the target, not "higher is better" (max ENERGY_WEIGHT)
    if "energy" in user_prefs:
        energy_sim = 1 - abs(song["energy"] - user_prefs["energy"])
        points = ENERGY_WEIGHT * energy_sim
        score += points
        reasons.append(f"+{points:.2f} energy closeness")

    # Mood: exact-match bonus (1.5)
    if song["mood"] == user_prefs.get("mood"):
        score += 1.5
        reasons.append("+1.50 mood match")

    # Acousticness: only scored if the user stated a preference (max 1.0)
    if "likes_acoustic" in user_prefs:
        acoustic_sim = (
            song["acousticness"] if user_prefs["likes_acoustic"]
            else 1 - song["acousticness"]
        )
        score += 1.0 * acoustic_sim
        reasons.append(f"+{acoustic_sim:.2f} acousticness fit")

    # Genre: small exact-match bonus (0.5), since most genres appear once
    if song["genre"] == user_prefs.get("genre"):
        score += 0.5
        reasons.append("+0.50 genre match")

    return score, reasons

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """
    Functional implementation of the recommendation logic.
    Required by src/main.py
    """
    scored = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        scored.append((song, score, ", ".join(reasons)))
    return sorted(scored, key=lambda item: item[1], reverse=True)[:k]
