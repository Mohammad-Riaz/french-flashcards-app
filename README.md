# Flashy – French Flashcard Learning App 🇫🇷✨

Flashy is an upgraded flashcard learning application built using **Tkinter**, **Pandas**, and **CSV** data handling.
It helps users learn French vocabulary through timed flashcards that flip automatically and adapt based on progress.

---

## ✨ Features

### 📘 Flashcard System

* Shows a **French word** first
* After **3 seconds**, the card automatically flips to show the **English translation**

### 🔄 Smart Learning Logic

* If the user **does NOT know** the word → click the **red ❌ button**

  * The next flashcard appears
* If the user **knows the word** → click the **green ✔️ button**

  * The word is **removed from future practice**
  * Updated list is saved in `words_to_learn.csv`

### 📁 Data Handling

* Vocabulary stored in `data/french_words.csv`
* Learner progress saved in `data/words_to_learn.csv`
* Uses **Pandas DataFrame → to_dict(orient="records")** to manage the flashcard list
* Automatically creates `words_to_learn.csv` if missing

### 🖼️ Interface

* Built using **Tkinter Canvas**
* Smooth card transitions
* Custom images for card front, back, and buttons
* Clean and centered design

---

## 📸 Screenshots

![img.png](img.png)

---

## 📦 Project Structure

```
flash-card-project-start/
│
├── data/
│   ├── french_words.csv
│   └── words_to_learn.csv
│
├── images/
│   ├── card_front.png
│   ├── card_back.png
│   ├── right.png
│   └── wrong.png
│
└── main.py
```

---

## 🚀 How to Run

1. Make sure you have **Python 3** installed
2. Install dependencies:

   ```
   pip install pandas
   ```
3. Ensure the folder structure (data, images, main.py) is correct
4. Run the application:

   ```
   python main.py
   ```
5. Flashy will open and start showing French flashcards automatically

---

## 🛠️ Technologies Used

* Python
* Tkinter (GUI)
* Pandas
* CSV File Handling
