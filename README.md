# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Explain your design in plain language.

Some prompts to answer:

- What features does each `Song` use in your system
  - For example: genre, mood, energy, tempo
- What information does your `UserProfile` store
- How does your `Recommender` compute a score for each song
- How do you choose which songs to recommend

You can include a simple diagram or bullet list if helpful.

My recommender is a content-based system, which means it never looks at other users and only compares each song's attributes to one listener's taste profile. Each `Song` is described by its genre, mood, energy, valence, and acousticness (tempo and danceability are in the data too, but I give them little weight because they mostly move with energy). The `UserProfile` stores the listener's favorite genre and mood along with target values for energy, valence, and acousticness. To score a song, the `Recommender` rewards closeness rather than size so a song near the user's target earns almost the full reward, and for genre and mood it adds a fixed bonus only when the song matches exactly. These pieces are combined in a weighted sum, with energy and mood weighted most heavily because they best capture what someone wants to hear right now, valence and acousticness in the middle, and genre lowest. The recommender scores every song this way, sorts them from highest to lowest, and returns the top k along with a short explanation of which features contributed most. The main limitations are that the catalog is very small and that energy, acousticness, tempo, and danceability are correlated, so they partly count the same signal more than once.

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

========================================================
                  TOP RECOMMENDATIONS                   
========================================================
Profile: genre=pop, mood=happy, energy=0.8
--------------------------------------------------------
#1  Sunrise City  by Neon Echo
    Score: 3.96 / 5.00
    Reasons:
      +1.96 energy closeness
      +1.50 mood match
      +0.50 genre match
--------------------------------------------------------
#2  Rooftop Lights  by Indigo Parade
    Score: 3.42 / 5.00
    Reasons:
      +1.92 energy closeness
      +1.50 mood match
--------------------------------------------------------
#3  Gym Hero  by Max Pulse
    Score: 2.24 / 5.00
    Reasons:
      +1.74 energy closeness
      +0.50 genre match
--------------------------------------------------------
#4  Concrete Crown  by Kid Meridian
    Score: 1.96 / 5.00
    Reasons:
      +1.96 energy closeness
--------------------------------------------------------
#5  Night Drive Loop  by Neon Echo
    Score: 1.90 / 5.00
    Reasons:
      +1.90 energy closeness
--------------------------------------------------------

========================================================
                  OUT-OF-RANGE ENERGY                   
========================================================
Profile: genre=edm, mood=euphoric, energy=1.8, likes_acoustic=None
--------------------------------------------------------
#1  Strobe Cathedral  by Pulse Theory
    Score: 2.30 / 5.00
    Reasons:
      +0.30 energy closeness
      +1.50 mood match
      +0.50 genre match
--------------------------------------------------------
#2  Iron Requiem  by Black Cathedral
    Score: 0.34 / 5.00
    Reasons:
      +0.34 energy closeness
--------------------------------------------------------
#3  Gym Hero  by Max Pulse
    Score: 0.26 / 5.00
    Reasons:
      +0.26 energy closeness
--------------------------------------------------------
#4  Storm Runner  by Voltline
    Score: 0.22 / 5.00
    Reasons:
      +0.22 energy closeness
--------------------------------------------------------
#5  Sunrise City  by Neon Echo
    Score: 0.04 / 5.00
    Reasons:
      +0.04 energy closeness
--------------------------------------------------------

```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

I ran three experiments. First, I tested three distinct profiles (High-Energy Pop, Chill Lofi and Deep Intense Rock), and each produced a clearly different top 5. Rock songs did appear for pop fans, and pop songs for rock fans, because energy closeness (up to 2.0 points) outweighs the 0.5 genre bonus. 

Second, I wrote seven adversarial profiles to try to trick the scoring, and they exposed several weaknesses. A mood no song has ("sad") was silently ignored. A contradictory acoustic preference was overridden by exact genre and mood matches. Matching is case-sensitive, so "Pop" and "Happy" earned no bonus. 

Third, I doubled the energy weight from 2.0 to 4.0 as a sensitivity check. Only one of ten profiles changed, and that change was a swap between two nearly tied songs (2.01 vs 2.02) plus one new song at #5. The ranking is therefore stable with respect to the energy weight on this small catalog. The change did not make results more accurate

---

## Limitations and Risks

- It only works on a tiny catalog of 18 songs, so most genres and moods have just one example.
- It does not understand lyrics, language, or artists, and it has no listening history.
- It can over-favor mood and acousticness. Doubling the energy weight did not change any rankings, so the fixed bonuses decide most results.
- It only matches exact words for genre and mood. "Pop" and "indie pop" count as completely different, and a mood the catalog doesn't have gets no bonus.
- It does not handle bad input well. An empty profile scores every song 0, so it just returns the first five songs in the file.
- Results can feel repetitive because nothing keeps the top 5 varied.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



