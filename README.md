# 🪢 Math Tug of War — Django + WebSockets

Real-time multiplayer IB math game. Players on **different PCs** join the same room and compete live!

---

## ⚡ Setup & Run

### Windows
```
Double-click start.bat
```
Or manually:
```cmd
pip install -r requirements.txt
daphne -b 172.20.10.7 -p 8000 tugofwar.asgi:application
```

### Mac / Linux
```bash
chmod +x start.sh
./start.sh
```
Or manually:
```bash
pip install -r requirements.txt
daphne -b 0.0.0.0 -p 8000 tugofwar.asgi:application
```

---

## ⚠️ IMPORTANT — Must use Daphne, NOT manage.py

| ❌ Wrong (HTTP only, no WebSockets) | ✅ Correct |
|---|---|
| `python manage.py runserver` | `daphne -b 0.0.0.0 -p 8000 tugofwar.asgi:application` |

`manage.py runserver` is HTTP-only and does NOT support WebSockets. Always use Daphne.

---

## 🎮 How to Play

1. **Host** → http://localhost:8000 → Host a Game → choose settings → Create Room
2. A **4-letter code** appears (e.g. `WXYZ`)
3. **Friends** on the same WiFi go to http://YOUR_IP:8000 → Join a Game → enter code
4. Everyone picks avatar + team, host clicks **Start Game**
5. Answer math questions faster than the other team — correct answers pull the rope! 🪢

---

## 🌐 Play Over the Internet

```bash
# Install ngrok from https://ngrok.com, then:
ngrok http 8000
# Share the https://xxxx.ngrok.io URL with friends anywhere
```

---

## 📚 Curriculum

| Level | Grade | Topics |
|-------|-------|--------|
| MYP 1 | Grade 6  | Arithmetic, Fractions, Basic Geometry |
| MYP 2 | Grade 7  | Algebra, Rate, Probability |
| MYP 3 | Grade 8  | Quadratics, Trig, Simultaneous Equations |
| MYP 4 | Grade 9  | Logs, Indices, Functions |
| MYP 5 | Grade 10 | Calculus intro, Vectors, 3D Geometry |
| DP 1  | Grade 11 | Differentiation, Integration, Series, Matrices |
| DP 2  | Grade 12 | Advanced Calculus, Statistics, Diff. Equations |

---

## 📁 Structure

```
tugofwar/
├── start.bat / start.sh     ← Run these!
├── requirements.txt
├── manage.py
├── tugofwar/
│   ├── asgi.py              ← WebSocket + HTTP routing
│   └── settings.py
└── game/
    ├── consumers.py         ← All game logic (WebSocket)
    ├── routing.py           ← WS URL patterns
    ├── views.py             ← HTTP views
    ├── templates/game/
    │   ├── home.html        ← Home / join / host
    │   └── room.html        ← Lobby + game + win
    └── static/game/
        ├── css/style.css
        └── js/avatars.js
```
