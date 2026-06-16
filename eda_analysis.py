import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_titles.csv")

genre_count = df['listed_in'].value_counts().head(10)

genre_count.plot(kind='barh')

plt.title("Top 10 Genres on Netflix")
plt.xlabel("Count")
plt.ylabel("Genre")

plt.tight_layout()

plt.savefig("genres.png")
print("Graph Saved Successfully")