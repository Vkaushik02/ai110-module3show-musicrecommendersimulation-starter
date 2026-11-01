# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  
Vibe Matcher

---

## 2. Intended Use  

This recommender suggests 5 songs from a small catalog based on a user's favorite genre, favorite mood, target energy level, and whether they like acoustic music. It assumes the user can describe their taste with these four simple inputs. 

---

## 3. How the Model Works  

My recommender gives every song in the catalog a score based on how well it matches what the user likes, then returns the five highest scoring songs with a short explanation of why each was picked. The user tells it their favorite genre, favorite mood, target energy level, and whether they like acoustic music. Energy counts the most (up to 2 points), and it rewards songs close to the user's target rather than simply higher energy. A matching mood adds 1.5 points, acousticness adds up to 1 point depending on the user's preference, and a matching genre adds a small 0.5 points. Genre is weighted lightly because most genres appear only once in the catalog, so a big bonus would pin the same song to the top every time. Compared with the starter logic, which just returned the first songs in the list, this version personalizes the results and explains them.

---

## 4. Data  

The catalog has 18 songs in a CSV file, with 15 genres and 14 moods. Each song has details like energy, tempo, valence, danceability, and acousticness. I did not add or remove any songs. The catalog is very small, and most genres and moods appear only once, so many tastes are missing. There are also no lyrics, languages, artists the user likes, or listening history.


---

## 5. Strengths  

The system works well for users with clear tastes, like High-Energy Pop, Chill Lofi, and Deep Intense Rock. For these profiles, the top songs matched what I expected. For example, Chill Lofi returned Library Rain and Midnight Coding first. Scoring energy by closeness to the target, not higher is better also worked well. The short reasons shown with each song make the results easy to understand.


---

## 6. Limitations and Bias 

One weakness I found when I doubled the energy weight from 2.0 to 4.0 is that the rankings barely changed. Across all 10 test profiles, only one ("Acoustic Metalhead") came back different: Storm Runner and Gym Hero swapped places (they were nearly tied at 2.02 and 2.01), and Sunrise City replaced Rooftop Lights at #5. For the other nine, the top 5 came back in exactly the same order and only the scores went up. For example, "Chill Lofi" still returned Library Rain, Midnight Coding, and Spacewalk Thoughts in that order, and "Sad but Hyper" still returned Gym Hero first. This suggests the results are driven by the fixed mood, genre, and acousticness bonuses, with energy mostly adding a similar amount to every song.

---

## 7. Evaluation  

To check how the recommender behaved, I tested three realistic profiles: High-Energy Pop, Chill Lofi, and Deep Intense Rock. I also tested seven tricky profiles meant to break it, such as a user who wants a mood the catalog doesn't have, someone who wants acoustic music but also metal, capitalized genre and mood names, an unknown genre like k-pop, an energy value above the allowed range, and a completely empty profile. For each one I looked at whether the top 5 songs matched what I would expect, whether the reasons shown made sense, and whether the system handled strange input without crashing. The biggest surprise was that doubling the energy weight from 2.0 to 4.0 changed the order for only one of the ten profiles, and that was a swap between two nearly tied songs. For the rest, only the scores got bigger, which shows that the mood, genre, and acousticness bonuses are doing most of the work. I was also surprised that the empty profile gave every song a score of zero, so the recommendations were just the first five songs in the file. 

---

## 8. Future Work  

I would add more songs so each genre and mood has more than one example. I would also add more features, like tempo and valence, and let users pick more than one favorite genre or mood. To avoid the same kind of song repeating, I would add a rule that keeps the top 5 varied. I would also make the system give a clear message when the user's profile is empty or has a mood it doesn't know, instead of returning the first five songs in the file.


---

## 9. Personal Reflection  

I learned that a recommender is really a set of choices about what to score and how much each thing counts. The most surprising result was that doubling the energy weight  barely changed any rankings, so the small bonuses mattered more than I expected. This made me realize that apps like Spotify make many hidden choices that shape what we hear. It also made me think about how a small or biased dataset can limit what people get to discover.

