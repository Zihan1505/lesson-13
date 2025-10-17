movies = ["Incredibles", "Minions", "Rush Hour", "Fast and Furious"]
rating = [9, 8.7, 10, 6.7]
print("==== Movie rating analyzer ====")
sorted_indices = sorted(range(len(rating)), key=lambda i: rating[i], reverse=True)
top3 = [movies[i] for i in sorted_indices[:3]]
print("Top 3 movies", top3)
first5_ratings = rating[:5]
print("Rating of first 5 movies", first5_ratings)
print("Average rating:", round(sum(first5_ratings) / len(first5_ratings), 2))
movies[2] = "War 2"
rating[2] = 10
print("Updated movie list", movies)
print("Updated rating", rating)
for i in range(len(rating)-1, -1, -1):
    if rating[1] <  8:
        movies.pop(i)
        rating.pop(i)
print("After removing low rated movies")
print("Movies", movies)
print("Ratings", rating)