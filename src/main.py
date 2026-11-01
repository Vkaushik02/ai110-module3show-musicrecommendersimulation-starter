"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs


PROFILES = {
    "High-Energy Pop": {"genre": "pop", "mood": "happy", "energy": 0.9, "likes_acoustic": False},
    "Chill Lofi": {"genre": "lofi", "mood": "chill", "energy": 0.35, "likes_acoustic": True},
    "Deep Intense Rock": {"genre": "rock", "mood": "intense", "energy": 0.92, "likes_acoustic": False},
}

# Profiles designed to probe the scoring logic for tricks and surprises
ADVERSARIAL_PROFILES = {
    "Conflicted: Sad but Hyper": {"genre": "pop", "mood": "sad", "energy": 0.9},
    "Conflicted: Acoustic Metalhead": {"genre": "metal", "mood": "aggressive", "energy": 0.95, "likes_acoustic": True},
    "Case Mismatch": {"genre": "Pop", "mood": "Happy", "energy": 0.8},
    "Unknown Genre/Mood": {"genre": "k-pop", "mood": "dreamy", "energy": 0.6},
    "Out-of-Range Energy": {"genre": "edm", "mood": "euphoric", "energy": 1.8},
    "Dead Center Energy": {"energy": 0.5},
    "Empty Profile": {},
}


def print_recommendations(name: str, user_prefs: dict, songs: list, k: int = 5) -> None:
    recommendations = recommend_songs(user_prefs, songs, k=k)

    width = 56
    print()
    print("=" * width)
    print(f"{name.upper():^{width}}")
    print("=" * width)
    print(
        f"Profile: genre={user_prefs.get('genre')}, "
        f"mood={user_prefs.get('mood')}, energy={user_prefs.get('energy')}, "
        f"likes_acoustic={user_prefs.get('likes_acoustic')}"
    )
    print("-" * width)

    for rank, (song, score, explanation) in enumerate(recommendations, start=1):
        print(f"#{rank}  {song['title']}  by {song['artist']}")
        print(f"    Score: {score:.2f} / 5.00")
        print("    Reasons:")
        for reason in explanation.split(", "):
            print(f"      {reason}")
        print("-" * width)


def main() -> None:
    songs = load_songs("data/songs.csv")
    for name, user_prefs in {**PROFILES, **ADVERSARIAL_PROFILES}.items():
        print_recommendations(name, user_prefs, songs)


if __name__ == "__main__":
    main()
