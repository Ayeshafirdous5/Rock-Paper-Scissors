# 🎮 Rock Paper Scissors Game

A simple and interactive Python CLI-based Rock Paper Scissors game where the user plays against the computer. The game follows a "First to 2 wins" rule and includes score tracking and input validation.

---

## 🚀 Features

* 🎯 User vs Computer gameplay
* ⚡ Quick input using `r`, `p`, `s`
* 📊 Score tracking system
* 🔁 Replay option
* ❌ Input validation for better user experience
* 🎮 Round-based gameplay display

---

## 🧠 Game Logic

* The user selects:

  * `r` → Rock
  * `p` → Paper
  * `s` → Scissors

* The computer randomly selects one option

* Rules:

  * Rock beats Scissors
  * Scissors beats Paper
  * Paper beats Rock

---

## 🏆 Winning Rule

* The game follows **"First to 2 wins"**
* The player who reaches 2 points first wins the game
* Maximum 3 rounds possible

---

## 📊 Score System

* Each round winner gets **+1 point**
* Score is displayed after every round

---

## ❌ Input Validation

* Invalid inputs are handled properly
* User is prompted again if input is incorrect
* Prevents program crashes


---

## 🛠️ Requirements

* Python 3.x

(No external libraries required)

---

## ▶️ How to Run

```bash
python main.py
```

---

## 📸 Example Output

```
Enter (r)ock, (p)aper, (s)cissors: r
Computer chose: s
You win this round!
Score → You: 1 | Computer: 0
```

---

## 📌 Future Improvements

* Add GUI (Tkinter or Web App)
* Add AI-based opponent
* Add game history tracking
* Add sound effects

---

## 💻 Author

Ayesha Firdous
