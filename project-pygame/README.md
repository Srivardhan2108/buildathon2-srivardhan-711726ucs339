# 🚀 Star Blaster

> An arcade space shooter where you pilot a ship, blast falling asteroids, collect bonus stars, and chase your high score.

**Tool:** Pygame · **Made by:** Srivardhan (711726ucs339) · **Event:** Buildathon 2

## 🕹️ How to play
| Key | Action |
|---|---|
| ← → ↑ ↓ or W A S D | Move spaceship |
| SPACE | Shoot laser / Start or restart |

## ✨ Features
- 4-direction spaceship movement with smooth laser shooting and explosion particles
- Scaling asteroid waves (+10 pts) and bonus gold stars (+25 pts)
- 3 lives with temporary invincibility after a hit, plus persistent high score saved in `highscore.txt`

## ▶️ How to run
```powershell
# Install the library this game needs
pip install -r requirements.txt

# Start the game (a window opens)
python game.py
🧠 What I learned
Managing game states (start, playing, game_over) cleanly in a 60 FPS Pygame loop

Tracking multiple moving objects (bullets, asteroids, particles) with lists of pygame.Rect and colliderect