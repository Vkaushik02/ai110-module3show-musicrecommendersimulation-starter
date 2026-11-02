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

## How Real-World Recommenders Work

Apps like Spotify and YouTube combine several kinds of data to decide what to play next. Input data is what the system knows about each item and each user. For songs, that includes content features such as genre, mood, tempo, energy and danceability, and for YouTube it also includes titles and video metadata. For users, it includes behavior such as songs played, skipped, saved or replayed, watch time, searches and likes. User preferences are what the system infers from that data, for example "this listener plays upbeat pop in the morning and skips slow songs." They are stored as a taste profile instead of a list of what the user said they like. Ranking and selection then score a huge pool of candidate items against that profile, sort them, and show the top few, often adjusting for variety and freshness.

Two main approaches feed this process. Content-based filtering recommends items whose features are close to what the user already likes. Collaborative filtering recommends items that similar users enjoyed, even when the item's own features look different. Real systems blend both and add signals like popularity and context. My project is a simplified content-based version. It uses a hand-written taste profile in place of learned preferences and a weighted formula in place of a trained ranking model, and it has no user history or other users.

---

## How The System Works

My recommender is a content-based system, which means it never looks at other users and only compares each song's attributes to one listener's taste profile. Each `Song` is described by its genre, mood, energy, valence, and acousticness. The `UserProfile` stores the listener's favorite genre and mood along with target values for energy, valence, and acousticness. To score a song, the `Recommender` rewards closeness rather than size so a song near the user's target earns almost the full reward, and for genre and mood it adds a fixed bonus only when the song matches exactly. These pieces are combined in a weighted sum, with energy and mood weighted most heavily because they best capture what someone wants to hear right now, valence and acousticness in the middle, and genre lowest. The recommender scores every song this way, sorts them from highest to lowest, and returns the top k along with a short explanation of which features contributed most. The main limitations are that the catalog is very small and that energy, acousticness, tempo, and danceability are correlated, so they partly count the same signal more than once.

---

## Getting Started

### Setup

1. Create a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows
   ```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python src/main.py
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Output from `python src/main.py` for three distinct profiles:

```
========================================================
                    HIGH-ENERGY POP
========================================================
Profile: genre=pop, mood=happy, energy=0.9, likes_acoustic=False
--------------------------------------------------------
#1  Sunrise City  by Neon Echo
    Score: 4.66 / 5.00
    Reasons:
      +1.84 energy closeness
      +1.50 mood match
      +0.82 acousticness fit
      +0.50 genre match
--------------------------------------------------------
#2  Rooftop Lights  by Indigo Parade
    Score: 3.87 / 5.00
    Reasons:
      +1.72 energy closeness
      +1.50 mood match
      +0.65 acousticness fit
--------------------------------------------------------
#3  Gym Hero  by Max Pulse
    Score: 3.39 / 5.00
    Reasons:
      +1.94 energy closeness
      +0.95 acousticness fit
      +0.50 genre match
--------------------------------------------------------
#4  Storm Runner  by Voltline
    Score: 2.88 / 5.00
    Reasons:
      +1.98 energy closeness
      +0.90 acousticness fit
--------------------------------------------------------
#5  Strobe Cathedral  by Pulse Theory
    Score: 2.87 / 5.00
    Reasons:
      +1.90 energy closeness
      +0.97 acousticness fit
--------------------------------------------------------

========================================================
                       CHILL LOFI
========================================================
Profile: genre=lofi, mood=chill, energy=0.35, likes_acoustic=True
--------------------------------------------------------
#1  Library Rain  by Paper Lanterns
    Score: 4.86 / 5.00
    Reasons:
      +2.00 energy closeness
      +1.50 mood match
      +0.86 acousticness fit
      +0.50 genre match
--------------------------------------------------------
#2  Midnight Coding  by LoRoom
    Score: 4.57 / 5.00
    Reasons:
      +1.86 energy closeness
      +1.50 mood match
      +0.71 acousticness fit
      +0.50 genre match
--------------------------------------------------------
#3  Spacewalk Thoughts  by Orbit Bloom
    Score: 4.28 / 5.00
    Reasons:
      +1.86 energy closeness
      +1.50 mood match
      +0.92 acousticness fit
--------------------------------------------------------
#4  Focus Flow  by LoRoom
    Score: 3.18 / 5.00
    Reasons:
      +1.90 energy closeness
      +0.78 acousticness fit
      +0.50 genre match
--------------------------------------------------------
#5  Coffee Shop Stories  by Slow Stereo
    Score: 2.85 / 5.00
    Reasons:
      +1.96 energy closeness
      +0.89 acousticness fit
--------------------------------------------------------

========================================================
                   DEEP INTENSE ROCK
========================================================
Profile: genre=rock, mood=intense, energy=0.92, likes_acoustic=False
--------------------------------------------------------
#1  Storm Runner  by Voltline
    Score: 4.88 / 5.00
    Reasons:
      +1.98 energy closeness
      +1.50 mood match
      +0.90 acousticness fit
      +0.50 genre match
--------------------------------------------------------
#2  Gym Hero  by Max Pulse
    Score: 4.43 / 5.00
    Reasons:
      +1.98 energy closeness
      +1.50 mood match
      +0.95 acousticness fit
--------------------------------------------------------
#3  Strobe Cathedral  by Pulse Theory
    Score: 2.91 / 5.00
    Reasons:
      +1.94 energy closeness
      +0.97 acousticness fit
--------------------------------------------------------
#4  Iron Requiem  by Black Cathedral
    Score: 2.86 / 5.00
    Reasons:
      +1.90 energy closeness
      +0.96 acousticness fit
--------------------------------------------------------
#5  Sunrise City  by Neon Echo
    Score: 2.62 / 5.00
    Reasons:
      +1.80 energy closeness
      +0.82 acousticness fit
--------------------------------------------------------
```

How the outputs differ: The High-Energy Pop profile wants energy near 0.9, so the top songs are loud and danceable. Chill Lofi shifts to energy near 0.35 with a preference for acoustic sound, so the top songs are quiet and acoustic. Deep Intense Rock also wants high energy, but its mood and genre matches pull Storm Runner and Gym Hero to the top, and the rest of its list is high-energy songs from other genres. The pop and rock lists overlap because energy closeness is worth up to 2.0 points while a genre match is worth only 0.5. The lofi list has no overlap with the other two.

### Why these songs were recommended

- Sunrise City, number 1 for High-Energy Pop: It is the only song that matches on genre and mood and also has energy close to 0.9 and low acousticness. That earned 1.84 for energy, 1.50 for mood, 0.82 for acousticness and 0.50 for genre, 4.66 in total.
- Library Rain, number 1 for Chill Lofi: Its energy of 0.35 is exactly the target, so it gets the full 2.00 energy points. It also matches the lofi genre and chill mood and is very acoustic, for a score of 4.86, the highest of any song in these runs.
- Storm Runner, number 1 for Deep Intense Rock: It matches rock and intense, its energy of 0.91 is almost exactly the 0.92 target, and it is not acoustic. That adds up to 4.88.
- Gym Hero, number 2 for Deep Intense Rock: It is a pop song, so it gets no genre bonus, but its intense mood match and 0.93 energy still put it above every other song. This shows mood outweighing genre.

Screenshot or video: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

I ran three experiments. First, I tested three distinct profiles, and each produced a clearly different top 5. Rock songs did appear for pop fans, and pop songs for rock fans, because energy closeness outweighs the 0.5 genre bonus.

Second, I wrote seven adversarial profiles to try to trick the scoring, and they exposed several weaknesses. A mood no song has was silently ignored. A contradictory acoustic preference was overridden by exact genre and mood matches. Matching is case-sensitive, so "Pop" and "Happy" earned no bonus.

Third, I doubled the energy weight from 2.0 to 4.0 as a sensitivity check. Only one of ten profiles changed, and that change was a swap between two nearly tied songs plus one new song at #5. The ranking is therefore stable with respect to the energy weight on this small catalog. The change did not make results more accurate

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

[Model Card](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



