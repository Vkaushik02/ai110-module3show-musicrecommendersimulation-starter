"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs


def main() -> None:
    songs = load_songs("data/songs.csv") 

    # Starter example profile
    user_prefs = {"genre": "pop", "mood": "happy", "energy": 0.8}

    recommendations = recommend_songs(user_prefs, songs, k=5)

    width = 56
    print()
    print("=" * width)
    print(f"{'TOP RECOMMENDATIONS':^{width}}")
    print("=" * width)
    print(
        f"Profile: genre={user_prefs.get('genre')}, "
        f"mood={user_prefs.get('mood')}, energy={user_prefs.get('energy')}"
    )
    print("-" * width)

    for rank, (song, score, explanation) in enumerate(recommendations, start=1):
        print(f"#{rank}  {song['title']}  by {song['artist']}")
        print(f"    Score: {score:.2f} / 5.00")
        print("    Reasons:")
        for reason in explanation.split(", "):
            print(f"      {reason}")
        print("-" * width)


if __name__ == "__main__":
    main()
