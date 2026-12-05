import random

from flask import Flask, render_template, request

movies = [
    {"name": "Home Alone", "year": 1990, "genre": "Comedy"},
    {"name": "Jumanji", "year": 2017, "genre": "Adventure"},
    {"name": "Titanic", "year": 1997, "genre": "Romance"},
    {"name": "The Avengers", "year": 2012, "genre": "Action"},
    {"name": "The Lion King", "year": 1994, "genre": "Adventure"},
    {"name": "Mean Girls", "year": 2004, "genre": "Comedy"},
    {"name": "The Notebook", "year": 2004, "genre": "Romance"}
]

movie_images = {
    "Home Alone": "home alone.jpg",
    "Jumanji": "jumangi.jpg",
    "Titanic": "titanic.jpg",
    "The Avengers": "the avengers.jpg",
    "The Lion King": "the lion king.jpg",
    "Mean Girls": "mean girls.jpg",
    "The Notebook": "the notebook.jpg"
}

app = Flask(__name__)  # יצירת אפליקציית ווב

@app.route('/', methods=['GET', 'POST'])
def home():

    selected_movie = None
    selected_image = None

    if request.method == 'POST':
        genre = request.form['genre']
        selected_movie = get_random_movie(genre)

        if selected_movie:
            selected_image = movie_images[selected_movie]

    return render_template("index.html", selected_movie=selected_movie, selected_image=selected_image)


def get_random_movie(genre):
    same_genre_list = []

    for movie in movies:
        if genre.lower() == movie["genre"].lower():
            same_genre_list.append(movie["name"])

    if not same_genre_list:
        return None
    return random.choice(same_genre_list)




if __name__ == "__main__":
    movie = get_random_movie("Comedy")
    print(movie)

    app.run(debug=True)
