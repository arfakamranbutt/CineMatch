# 🎬 CineMatch

CineMatch is a movie recommendation system built with **Python** and **Flask** to practice **Object-Oriented Programming (OOP)**, **Data Structures & Algorithms (DSA)**, and **Design & Analysis of Algorithms (DAA)**. Instead of using machine learning libraries, the current version focuses on implementing a recommendation engine using fundamental algorithms and data structures. Machine learning-based recommendations will be added in future versions.

---

## ✨ Features

* User registration and login
* Browse and search movies
* Personalized movie recommendations
* Save movies to a personal watchlist
* User profile management
* Responsive web interface built with Flask

---

## 🧠 How the Recommendation Engine Works

The current version uses a **content-based filtering** approach.

1. **Build a Taste Profile**
   The application analyzes the genres of movies a user has watched and creates a preference profile based on genre frequency.

2. **Measure Similarity**
   Every unseen movie is compared with the user's taste profile using **Cosine Similarity** to calculate how closely it matches the user's interests.

3. **Rank Recommendations**
   A **Heap (Priority Queue)** is used to efficiently retrieve the highest-scoring recommendations without sorting the entire dataset.

This implementation demonstrates practical applications of algorithms and data structures before introducing machine learning techniques.

---

## 🛠️ Technologies Used

* Python
* Flask
* HTML
* CSS
* CSV Data Processing
* Object-Oriented Programming (OOP)

---

## 📁 Project Structure

```text
CineMatch/
│
├── engine/             # Recommendation algorithms
├── models/             # Movie, User and Rating classes
├── utils/              # Data loading and validation
├── templates/          # HTML templates
├── static/             # CSS files
├── data/               # MovieLens dataset
├── main.py             # Application entry point
└── requirements.txt
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/arfakamranbutt/CineMatch.git
cd CineMatch
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

Open your browser and visit:

```
http://localhost:5000
```

---

## 📚 Algorithms & Data Structures

This project applies several core Computer Science concepts, including:

* Cosine Similarity
* Heap (Priority Queue)
* Greedy Top-K Selection
* Dictionaries (Hash Maps)
* Lists
* Object-Oriented Programming
* CSV Parsing

---

## 🔮 Future Improvements

* Collaborative filtering using user ratings
* Machine learning recommendation models
* Hybrid recommendation system
* Movie posters and metadata integration
* Advanced filtering and search
* Performance optimization for larger datasets

---

## 👩‍💻 Author

**Arfa Kamran**
BS Computer Science Student

GitHub: https://github.com/arfakamranbutt
