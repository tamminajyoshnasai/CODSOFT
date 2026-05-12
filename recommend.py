movies = {
    "action": ["Avengers", "Batman", "John Wick"],
    "comedy": ["Mr Bean", "Jumanji", "The Mask"],
    "romance": ["Titanic", "The Notebook", "La La Land"],
    "horror": ["Conjuring", "Annabelle", "Insidious"]
}

print("Movie Recommendation System")
print("Available genres:")
print("- action")
print("- comedy")
print("- romance")
print("- horror")

genre = input("Enter your favorite genre: ").lower()

if genre in movies:

    print("\nRecommended Movies:")

    for movie in movies[genre]:
        print("-", movie)

else:
    print("Sorry! Genre not found.")