# 🎬 Movie Recommendation System

A Python-based movie recommendation web application that helps users discover movies based on recommendation logic built using the **MovieLens dataset**.

The project processes movie metadata, user ratings, and related dataset information to generate movie recommendations through an easy-to-use web application.

The application is structured with separate recommendation logic and web application components and includes deployment configurations for **Railway** and **Render**.

---

## 📌 Project Overview

With thousands of movies available across different platforms, finding movies that match a user's interests can be difficult.

The **Movie Recommendation System** is designed to simplify movie discovery by analyzing information from the MovieLens dataset and generating relevant movie suggestions.

The project demonstrates practical concepts related to:

- Recommendation systems
- Data processing
- Python application development
- Movie dataset analysis
- User-rating data
- Web application development
- Cloud deployment

The recommendation engine is separated from the main application logic, making the project easier to maintain and extend.

---

## 🎯 Objectives

The main objectives of this project are:

- Build a movie recommendation application using Python
- Work with a real-world movie recommendation dataset
- Process movie metadata and user-rating information
- Generate relevant movie recommendations
- Provide recommendations through a web interface
- Separate recommendation logic from application logic
- Handle movie and rating datasets efficiently
- Deploy the application to cloud platforms
- Build a foundation for more advanced recommendation algorithms

---

## ✨ Key Features

### 🎬 Movie Recommendations

The application provides movie recommendations using information available in the MovieLens dataset.

The general recommendation workflow is:

```text
User
  │
  ▼
Movie Recommendation Application
  │
  ▼
Recommendation Engine
  │
  ▼
MovieLens Dataset
  │
  ├── Movie Information
  ├── User Ratings
  ├── Tags
  └── External Movie IDs
  │
  ▼
Recommendation Results
```

---

### 🔍 Movie Discovery

The system helps users discover movies from a dataset containing thousands of titles across multiple genres.

Movie genres in the dataset include:

- Action
- Adventure
- Animation
- Comedy
- Crime
- Documentary
- Drama
- Fantasy
- Film-Noir
- Horror
- Musical
- Mystery
- Romance
- Sci-Fi
- Thriller
- War
- Western

---

### 📊 MovieLens Dataset Integration

The project uses the **MovieLens `ml-latest-small` dataset**.

The dataset contains:

- **9,742 movies**
- **100,836 ratings**
- **3,683 tag applications**
- **610 users**

The dataset includes ratings collected between March 1996 and September 2018.

> These figures describe the version of `ml-latest-small` documented in the dataset README included with this repository.

---

### ⭐ User Rating Data

The `ratings.csv` dataset contains user-generated movie ratings.

Each rating contains:

```text
userId
movieId
rating
timestamp
```

Ratings use a 5-star scale with half-star increments:

```text
0.5 ⭐ → 5.0 ⭐
```

This information provides the foundation for analyzing user preferences and building recommendation algorithms.

---

### 🏷️ Movie Tags

The `tags.csv` file contains user-generated metadata associated with movies.

Each record contains:

```text
userId
movieId
tag
timestamp
```

Tags provide additional contextual information about movies.

---

### 🎞️ Movie Metadata

The `movies.csv` file contains:

```text
movieId
title
genres
```

Each movie is associated with a unique MovieLens ID, title, and one or more genres.

---

### 🔗 External Movie Identifiers

The `links.csv` file provides identifiers that can be used to connect MovieLens movie records with external movie databases.

It contains:

```text
movieId
imdbId
tmdbId
```

These identifiers can support future integrations with external movie information services.

---

### ☁️ Cloud Deployment Support

The repository contains configuration files for deployment using:

- Railway
- Render

This allows the application to be deployed and accessed as an online web service.

---

## 🏗️ System Architecture

```text
                       User
                         │
                         ▼
                  Web Application
                     app.py
                         │
                         ▼
              Recommendation Engine
                recommendation.py
                         │
             ┌───────────┼───────────┐
             │           │           │
             ▼           ▼           ▼
         movies.csv  ratings.csv  tags.csv
             │           │           │
             └───────────┼───────────┘
                         │
                         ▼
                  Data Processing
                         │
                         ▼
              Recommendation Logic
                         │
                         ▼
                Recommended Movies
                         │
                         ▼
                   User Interface
```

---

## 🔄 Application Workflow

### Step 1 – Load Dataset

The application loads the required MovieLens dataset files.

```text
movies.csv
ratings.csv
tags.csv
links.csv
```

### Step 2 – Process Movie Data

Movie information and relevant recommendation data are processed by the application.

### Step 3 – User Interaction

The user interacts with the web application to request or explore movie recommendations.

### Step 4 – Recommendation Processing

The recommendation logic in:

```text
recommendation.py
```

processes the relevant data to determine movie recommendations.

### Step 5 – Display Results

The recommended movies are returned and displayed to the user through the application interface.

---

## 🛠️ Tech Stack

### Programming Language

- Python

### Data Processing

- CSV-based data processing
- MovieLens dataset

### Recommendation System

- Python-based recommendation logic

### Web Application

- Python web application

### Deployment

- Railway
- Render

### Server Configuration

- WSGI
- Procfile

### Version Control

- Git
- GitHub

---

## 📁 Project Structure

```text
Movie_Recommendation/
│
├── __pycache__/
│
├── app.py
├── recommendation.py
├── wsgi.py
│
├── movies.csv
├── ratings.csv
├── tags.csv
├── links.csv
│
├── requirements.txt
├── runtime.txt
│
├── Procfile
├── railway.toml
├── render.yaml
│
├── README.txt
└── README.md
```

---

## 📄 File Descriptions

| File | Description |
|---|---|
| `app.py` | Main web application |
| `recommendation.py` | Contains the movie recommendation logic |
| `wsgi.py` | WSGI entry point for application deployment |
| `movies.csv` | Contains movie titles and genres |
| `ratings.csv` | Contains user ratings for movies |
| `tags.csv` | Contains user-generated movie tags |
| `links.csv` | Maps MovieLens IDs to IMDb and TMDb IDs |
| `requirements.txt` | Python dependencies |
| `runtime.txt` | Specifies the Python runtime version |
| `Procfile` | Application process configuration |
| `railway.toml` | Railway deployment configuration |
| `render.yaml` | Render deployment configuration |
| `README.txt` | Original MovieLens dataset documentation |

---

## 📊 Dataset

This project uses the **MovieLens `ml-latest-small` dataset**.

MovieLens datasets are provided by **GroupLens Research** at the University of Minnesota.

### Dataset Files

#### `movies.csv`

Contains movie information:

```text
movieId,title,genres
```

Example structure:

```text
1,Toy Story (1995),Adventure|Animation|Children|Comedy|Fantasy
```

---

#### `ratings.csv`

Contains user movie ratings:

```text
userId,movieId,rating,timestamp
```

Ratings range from:

```text
0.5 to 5.0
```

---

#### `tags.csv`

Contains user-generated movie tags:

```text
userId,movieId,tag,timestamp
```

---

#### `links.csv`

Contains external movie database identifiers:

```text
movieId,imdbId,tmdbId
```

These identifiers can be used to connect movies with services such as IMDb and TMDb, subject to those services' terms and API requirements.

---

## 🚀 Getting Started

### Prerequisites

Before running the application, make sure you have:

- Python 3.12+
- pip
- Git

---

## 📥 Clone the Repository

Clone the repository:

```bash
git clone https://github.com/sandeepreddy0485/Movie_Recommendation.git
```

Navigate to the project directory:

```bash
cd Movie_Recommendation
```

---

## 🐍 Create a Virtual Environment

Create a Python virtual environment:

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### macOS/Linux

```bash
source .venv/bin/activate
```

---

## 📦 Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Run the main application:

```bash
python app.py
```

The application will start using the configuration defined in the project.

Open the local URL displayed in your terminal to access the application.

---

## ☁️ Deployment

The repository contains deployment configurations for both Railway and Render.

### 🚂 Railway

The project includes:

```text
railway.toml
```

and:

```text
Procfile
```

for Railway deployment configuration.

The runtime is configured for Python according to:

```text
runtime.txt
```

---

### ☁️ Render

The project also includes:

```text
render.yaml
```

which can be used for deployment configuration on Render.

---

## 🧠 Recommendation System Concepts

Recommendation systems are generally designed to help users discover items they may find relevant.

Movie recommendation systems commonly use approaches such as:

### Content-Based Filtering

Recommends movies based on similarities between movie attributes, such as genres, tags, or other metadata.

```text
Selected Movie
      │
      ▼
Movie Features
      │
      ▼
Similarity Calculation
      │
      ▼
Similar Movies
```

### Collaborative Filtering

Uses patterns in user ratings to identify similarities between users or movies.

```text
User Ratings
     │
     ▼
Preference Patterns
     │
     ▼
User / Item Similarities
     │
     ▼
Movie Recommendations
```

### Hybrid Recommendation

Combines multiple recommendation strategies to improve recommendation quality.

> The exact recommendation approach used by this repository should be documented according to the implementation in `recommendation.py`.

---

## 💡 Potential Use Cases

The project can be used as a learning foundation for:

### 🎬 Movie Discovery

Helping users discover movies they may be interested in.

### 📚 Recommendation System Learning

Understanding the basic concepts behind recommender systems.

### 📊 Data Analysis

Exploring user ratings, movie genres, and tags.

### 🤖 Machine Learning Projects

Serving as a foundation for implementing advanced recommendation algorithms.

### 🌐 Web Application Development

Demonstrating how recommendation logic can be integrated into a Python web application.

---

## 🔮 Future Improvements

Potential future enhancements include:

- 🎯 Personalized recommendations
- ⭐ User-based collaborative filtering
- 🎬 Item-based collaborative filtering
- 🧠 Content-based recommendation
- 🔀 Hybrid recommendation algorithms
- 📊 Recommendation accuracy evaluation
- 🔍 Movie search functionality
- 🏷️ Genre-based filtering
- ⭐ User rating input
- ❤️ Favorite movie lists
- 🔥 Trending movie recommendations
- 🎞️ Movie posters and metadata integration
- 🔗 TMDb API integration
- 📊 Recommendation analytics
- 👤 User authentication
- 💾 Database integration
- 🧠 Deep learning-based recommendation models
- 🔢 Matrix factorization
- ⚡ Recommendation caching
- 📱 Improved mobile responsiveness

---

## ⚠️ Current Project Scope

The current project is a Python-based movie recommendation application using the MovieLens dataset.

The repository contains separate recommendation logic in `recommendation.py`, a main application in `app.py`, and deployment configurations for Railway and Render.

Advanced techniques listed in the **Future Improvements** section should only be considered planned enhancements unless they are already implemented in the current recommendation engine.

---

## 📚 Dataset Acknowledgment

This project uses the **MovieLens `ml-latest-small` dataset** provided by GroupLens Research.

If this dataset is used in academic publications, the dataset documentation recommends citing:

> F. Maxwell Harper and Joseph A. Konstan.  
> *The MovieLens Datasets: History and Context.*  
> ACM Transactions on Interactive Intelligent Systems (TiiS), 2015.

Please refer to the original MovieLens dataset documentation included in `README.txt` for complete dataset usage and licensing conditions.

---

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes.

Movie recommendations generated by the system are based on the implemented recommendation logic and available dataset information. Recommendations do not represent endorsements by MovieLens, GroupLens, the University of Minnesota, IMDb, or TMDb.

---

## 👨‍💻 Developer

**Sandeep Reddy Yaramala**

B.Tech Computer Science & Engineering Student

Interested in:

- Software Engineering
- Artificial Intelligence
- Machine Learning
- Recommendation Systems
- Full-Stack Development

### GitHub

@sandeepreddy0485

---

## 🤝 Contributing

Contributions and suggestions are welcome.

To contribute:

1. Fork the repository.

2. Create a feature branch:

```bash
git checkout -b feature/your-feature-name
```

3. Make your changes.

4. Commit your changes:

```bash
git commit -m "Add new feature"
```

5. Push your branch:

```bash
git push origin feature/your-feature-name
```

6. Open a Pull Request.

---

## ⭐ Support

If you find this project interesting or useful, consider giving the repository a ⭐.

---

## 📄 License

The application source code is intended for educational and personal development purposes.

The included MovieLens dataset is subject to the licensing and usage conditions specified by GroupLens Research. Refer to `README.txt` for the complete dataset terms.

---

### 🎬 Movie Recommendation System

**A Python-based recommendation application for exploring and discovering movies using the MovieLens dataset.**
