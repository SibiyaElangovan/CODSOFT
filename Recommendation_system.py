import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import tkinter as tk
from tkinter import messagebox

# ---------- Load CSV ----------
try:
    df = pd.read_csv("C:\\Users\\sibiy\OneDrive\\Desktop\cbya\\recommendation.py\\movies.csv", encoding='utf-8')  # Make sure movies.csv is in same folder
except FileNotFoundError:
    print("❌ Error: movies.csv not found. Place it in the same folder as this script.")
    exit()

# Drop rows with missing genres
df = df.dropna(subset=["genres"])

# ---------- Build Recommendation System ----------
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df["genres"])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

def recommend_movie(title, top_n=5):
    if title not in df["title"].values:
        return [f"Movie '{title}' not found in the dataset."]
    idx = df[df["title"] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1]  # skip the movie itself
    movie_indices = [i[0] for i in sim_scores]
    return df["title"].iloc[movie_indices].tolist()

# ---------- GUI ----------
def show_recommendations():
    movie_name = entry.get()
    recommendations = recommend_movie(movie_name, top_n=5)
    text = "\n".join(recommendations)
    messagebox.showinfo("Recommended Movies", text)

root = tk.Tk()
root.title("Movie Recommendation System")
root.geometry("500x300")
root.configure(bg="#34495e")

label = tk.Label(root, text="Enter Movie Name:", font=("Arial", 14), fg="white", bg="#34495e")
label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 14), width=30)
entry.pack(pady=10)

button = tk.Button(root, text="Get Recommendations", font=("Arial", 14), bg="#318554", fg="white", command=show_recommendations)
button.pack(pady=20)

root.mainloop()
