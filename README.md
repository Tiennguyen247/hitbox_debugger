# 2D Hitbox & Collision Debugger

An interactive 2D hitbox and collision debugger built with **Python** and **pygame-ce** to visualize object bodies, rectangular hitboxes, and manual Axis-Aligned Bounding Box (AABB) overlap detection.

## Features

- **Separated Visual Body & Hitbox:** Each entity has a visible body plus a configurable hitbox (`offset_x`, `offset_y`, `width`, `height`) so hitboxes can be smaller, larger, or offset from visual art.
- **Manual AABB Collision Detection:** Implements axis overlap checks directly from rectangle bounds without relying on built-in engine collision helpers.
- **Boundary-Accurate Overlap Rules:** Uses strict inequalities so rectangles that merely touch along an edge or corner are not treated as colliding.
- **Live Interaction & Debug HUD:** Select entities by clicking, drag with the mouse or move with `WASD` / `Arrow` keys, highlight active overlaps, and inspect live collision pairs in a debug panel.

## Project Structure

```text
hitbox_debugger/
├── .gitignore
├── README.md
├── main.py
├── entities.py
├── collision.py
├── renderer.py
└── test_collision.py
```
