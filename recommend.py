movies = {
    "action": ["Avengers", "Batman", "John Wick"],
    "comedy": ["Mr Bean", "Jumanji", "The Mask"],
    "romance": ["Titanic", "Notebook", "La La Land"]
}

genre = input("Enter genre: ").lower()

if genre in movies:
    print("Recommended Movies:")
    
    for movie in movies[genre]:
        print(movie)

else:
    print("Genre not found")