# Dungeon Gauntlet CLI

A simple turn-based text RPG written in Python where a hero fights a sequence of monsters (Goblin, Orc, and Dragon) and tries to beat the saved high score.

## Features

- Turn-based combat system built with OOP (`Character` and `Hero` classes)
- Random damage calculation with a critical hit chance (2x damage)
- Hero actions during battle:
  - `1` — Attack
  - `2` — Drink a healing potion (+30 HP, 2 potions per run)
  - `3` — Defend (+50 HP)
- Sequential boss rush: Goblin → Orc → Dragon
- High score persistence stored in `record.json`

## Requirements

- Python 3.x (uses only built-in `random` and `json` modules)

## Usage

Run the game from the terminal:

```bash
python "Dungeon Gauntlet CLI.py"


Текущий рекорд: 0
Имя героя: Alex

Появился Гоблин!
Действие: 1 - атака, 2 - зелье, 3 - защита: 1
Alex бьёт Гоблин на 12. У Гоблин осталось 28 HP
Гоблин бьёт Alex на 5. У Alex осталось 95 HP
