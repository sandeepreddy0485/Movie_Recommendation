from functools import lru_cache
from pathlib import Path
from typing import Dict, List

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from tensorflow.keras.layers import Dense, Input
from tensorflow.keras.models import Model


BASE_DIR = Path(__file__).resolve().parent
RATINGS_PATH = BASE_DIR / "ratings.csv"
MOVIES_PATH = BASE_DIR / "movies.csv"


@lru_cache(maxsize=1)
def get_recommendation_model():
    ratings = pd.read_csv(RATINGS_PATH)
    movies = pd.read_csv(MOVIES_PATH)

    user_movie_matrix = ratings.pivot(
        index="userId",
        columns="movieId",
        values="rating",
    ).fillna(0)

    X = user_movie_matrix.values
    X_train, X_test = train_test_split(X, test_size=0.2, random_state=42)

    input_dim = X.shape[1]
    input_layer = Input(shape=(input_dim,))

    encoded = Dense(256, activation="relu")(input_layer)
    encoded = Dense(128, activation="relu")(encoded)
    encoded = Dense(64, activation="relu")(encoded)

    decoded = Dense(128, activation="relu")(encoded)
    decoded = Dense(256, activation="relu")(decoded)
    decoded = Dense(input_dim, activation="linear")(decoded)

    autoencoder = Model(inputs=input_layer, outputs=decoded)
    autoencoder.compile(optimizer="adam", loss="mse")

    history = autoencoder.fit(
        X_train,
        X_train,
        epochs=10,
        batch_size=64,
        validation_data=(X_test, X_test),
        shuffle=True,
        verbose=0,
    )

    predicted_ratings = autoencoder.predict(X, verbose=0)
    predicted_df = pd.DataFrame(
        predicted_ratings,
        index=user_movie_matrix.index,
        columns=user_movie_matrix.columns,
    )

    return ratings, movies, user_movie_matrix, predicted_df, history.history


def get_recommendations(user_id: int, num_recommendations: int = 5) -> List[Dict]:
    _, movies, user_movie_matrix, predicted_df, _ = get_recommendation_model()

    if user_id not in user_movie_matrix.index:
        raise ValueError(f"User ID {user_id} was not found in the dataset.")

    user_ratings = user_movie_matrix.loc[user_id]
    predicted_user_ratings = predicted_df.loc[user_id]
    unseen_movies = user_ratings[user_ratings == 0].index

    if len(unseen_movies) == 0:
        return []

    recommendations = predicted_user_ratings[unseen_movies].sort_values(ascending=False)
    top_recommendations = recommendations.head(num_recommendations)

    recommended_movies = movies[movies["movieId"].isin(top_recommendations.index)]
    recommended_movies = recommended_movies.set_index("movieId")

    results = []
    for movie_id, row in recommended_movies.loc[top_recommendations.index].iterrows():
        results.append(
            {
                "movieId": int(movie_id),
                "title": row["title"],
                "genres": row["genres"],
                "predicted_rating": round(float(top_recommendations[movie_id]), 2),
            }
        )

    return results


def plot_training_history():
    _, _, _, _, history = get_recommendation_model()
    plt.figure()
    plt.plot(history["loss"], label="Training Loss")
    plt.plot(history["val_loss"], label="Validation Loss")
    plt.title("Training vs Validation Loss")
    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.legend()
    plt.show()


def recommend_movies_cli(user_id: int, num_recommendations: int = 5):
    recommendations = get_recommendations(user_id=user_id, num_recommendations=num_recommendations)
    print(f"\nRecommended Movies for User {user_id}")
    print("----------------------------------")

    if not recommendations:
        print("No unseen movies available for this user.")
        return

    for movie in recommendations:
        print(f"{movie['title']} ({movie['genres']}) - {movie['predicted_rating']}")


if __name__ == "__main__":
    user_id = int(input("\nEnter User ID (1-610): "))
    recommend_movies_cli(user_id=user_id, num_recommendations=5)