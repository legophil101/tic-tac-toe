# CLI Tic-Tac-Toe 🎮

A clean, robust implementation of the classic Tic-Tac-Toe game playable in the command line interface (CLI). Perfect for learning Python fundamentals and showcasing modular code design.

---

## 🚀 Features
- **2-Player Local Mode**: Play against a friend on the same machine.
- **Input Validation**: Handles invalid entries and prevents overwriting occupied cells.
- **Clean Architecture**: Modular functions with type hinting and PEP 8-compliant code.
- **Win & Tie Detection**: Automatically detects game results.

---

## 🛠️ Installation & Usage

1. **Clone the repository**
```bash
git clone https://github.com/legophil101/tic-tac-toe.git
cd tic-tac-toe
````

2. **Run the game**
   Make sure Python 3.x is installed.

```bash
python tic_tac_toe.py
```

---

## 🧠 How it Works

The game uses a single list to represent the 3x3 board. The main loop:

1. Displays the current board state.
2. Prompts the current player for input and validates it.
3. Updates the board with the player’s move.
4. Checks for a win or tie condition.
5. Switches turns until the game ends.

---

## 📝 Example Gameplay

```text
 X | O | X 
---+---+---
 O | X |   
---+---+---
   |   | O 

Player O wins! 🎉
```

---

## 💡 Future Improvements

* Add **replay option** to start a new game without restarting the program.
* Implement a **single-player mode with AI**.
* Use **colors** for X and O for better console visibility.
* Create a **GUI version** using `tkinter` or `pygame`.

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork this project, improve the gameplay, or add new features like AI opponents or a graphical interface.

---

## 📂 Project Structure

```
TicTacToe/
├── main.py       # Main game script
├── README.md            # Project documentation
```