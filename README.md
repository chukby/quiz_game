# Quiz Game

A command-line quiz application built with Python that tests your knowledge with multiple-choice questions.

## Features

- **Interactive Quiz Interface**: User-friendly command-line interface with clear question formatting
- **Multiple Choice Questions**: Answer questions with A, B, C, or D options
- **Score Tracking**: Real-time score calculation and percentage display
- **Input Validation**: Prevents invalid answers and prompts for correct input
- **Performance Feedback**: Custom messages based on your final score
- **Visual Indicators**: Emojis and symbols for correct/incorrect answers

## Requirements

- Python 3.11 or higher
- `uv` package manager

## Installation

1. Clone or download this project to your local machine:
   ```bash
   cd quiz_game
   ```

2. The project was initialized with `uv init`. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

Run the quiz game with:
```bash
uv run main.py
```

Or activate the virtual environment and run directly:
```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
python main.py
```

Then follow the on-screen prompts:
1. Read each question carefully
2. Enter the letter (A, B, C, or D) corresponding to your answer
3. Receive instant feedback on your answer
4. View your final score and performance rating at the end

## Scoring

- **5 points** per correct answer
- **0 points** per incorrect answer
- Performance ratings:
  - 🎉 100% - Perfect score! Outstanding!
  - 🌟 80-99% - Great job!
  - 👍 60-79% - Good effort!
  - 📚 Below 60% - Keep practicing!

## Project Structure

```
quiz_game/
├── main.py              # Main quiz application
├── README.md            # Project documentation
├── pyproject.toml       # Project metadata and dependencies
├── uv.lock              # Dependency lock file
└── .venv/               # Virtual environment (auto-created by uv)
```

## Development

To add new dependencies:
```bash
uv add <package_name>
```

To update dependencies:
```bash
uv sync
```

## Future Enhancements

- Add more questions to the quiz
- Implement difficulty levels
- Add a timed mode
- Create a question bank with categories
- Save scores to a file
- Add replay functionality

## License

This project is open source and available for personal and educational use.