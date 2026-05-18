# 🚀 CosmoTrack - Space Database Manager

CosmoTrack is a desktop application built with Python and MongoDB that allows users to manage and explore a comprehensive space exploration database. It features a sleek dark-themed GUI inspired by the cosmos.

---

## 🌌 Features

- **CRUD Operations** — Create, Read, Update, and Delete documents across all collections
- **Advanced Search** — Filter documents by any field using conditions like equals, greater than, less than, regex, and more
- **Query Reports** — Run pre-built analytical queries on space data
- **Database Statistics** — View real-time stats and quick insights about the database

---

## 🗄️ Collections

| Collection | Description |
|---|---|
| Astronauts | Records of astronauts and their details |
| Missions | Space missions and their information |
| Spacecrafts | Spacecraft used in missions |
| SpaceStations | Orbital and planned space stations |
| Planets | Planets tracked in the solar system |
| Agencies | Space agencies around the world |

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **GUI:** Tkinter
- **Database:** MongoDB Atlas (Cloud)
- **Driver:** PyMongo

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/Hashim-Nabi/CosmoTrack.git
cd CosmoTrack
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

Create a `.env` file in the root directory:
```
MONGO_URI=your_mongodb_connection_string_here
```

> ⚠️ Never share your `.env` file or commit it to GitHub.

### 4. Run the application
```bash
python CosmoTrackMongo.py
```

---

## 📦 Requirements

```
pymongo
python-dotenv
```

---

## 📁 Project Structure

```
CosmoTrack/
│
├── CosmoTrackMongo.py   # Main application file
├── requirements.txt     # Python dependencies
├── .gitignore           # Files ignored by Git
├── .env                 # Your MongoDB URI (not uploaded)
└── README.md            # Project documentation
```

---

## 👨‍💻 Authors

- Hashim Nabi
- Shayan

---

## 📄 License

This project is for educational purposes as part of a university semester project.
