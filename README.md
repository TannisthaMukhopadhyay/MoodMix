# Mood Pacifier CLI

A lightweight Python command-line application that helps users narrow down their current emotional state, reflect briefly, and receive a curated quote alongside one English, one Hindi, and one Bengali song recommendation.

## How It Works
1. Displays 10 emotions and prompts the user to select **3 distinct numbers**.
2. Groups and displays only the reasons mapped to those 3 emotions.
3. The user picks **1 closest reason**, which determines the matching emotion.
4. Prompts for a brief personal reflection to let the thought out.
5. Outputs a pacifying quote by a famous author and a multilingual song trio (English, Hindi, Bengali).

## Privacy
User reflections are **never saved, logged, or transmitted**. Everything runs locally and clears once the terminal closes.

## Project Structure
```text
mood-pacifier-cli/
├── data/
│   └── moods.json
├── src/
│   └── main.py
├── .gitignore
└── README.md
