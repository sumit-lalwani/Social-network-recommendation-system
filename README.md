# Social Network Recommendation System

A Python project that simulates basic social media recommendation features using JSON data. It demonstrates data loading, data cleaning, friend recommendations, and page recommendations.

## Features

- Load user and page data from JSON files
- Clean messy datasets by removing invalid and duplicate data
- Recommend **People You May Know** based on mutual friends
- Recommend **Pages You Might Like** based on shared interests

## Project Structure

```
Social-Network-Recommendation-System/
│
├── 01_load_data.py
├── 02_clean_data.py
├── 03_people_you_may_know.py
├── 04_pages_you_might_like.py
├── data.json
├── cleaned_data.json
├── massive_data.json
└── README.md
```

## Technologies Used

- Python
- JSON

## Concepts Used

- Functions
- Dictionaries
- Sets
- List Comprehensions
- Lambda Functions
- JSON Handling
- Data Cleaning
- Recommendation Logic

## How to Run

Clone the repository:

```bash
git clone https://github.com/your-username/social-network-recommendation-system.git
```

Go to the project folder:

```bash
cd social-network-recommendation-system
```

Run the scripts:

```bash
python 01_load_data.py
python 02_clean_data.py
python 03_people_you_may_know.py
python 04_pages_you_might_like.py
```

## Sample Dataset

```json
{
    "id": 1,
    "name": "Amit",
    "friends": [2, 3],
    "liked_pages": [101, 102]
}
```

## Future Improvements

- Display names instead of IDs
- Add recommendation scores
- Build a Streamlit or Flask interface
- Store data in a database
- Use machine learning for smarter recommendations

## Author

**Sumit Lalwani**

Aspiring Data Analyst | Python Developer | Machine Learning Enthusiast