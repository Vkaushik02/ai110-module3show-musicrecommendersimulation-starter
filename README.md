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
```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



