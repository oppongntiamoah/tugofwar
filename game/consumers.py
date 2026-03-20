import json
import random
import asyncio
from channels.generic.websocket import AsyncWebsocketConsumer

# ─────────────────────────────────────────────
#  QUESTION BANK
# ─────────────────────────────────────────────
QUESTIONS = {
    "MYP5": [
        {"q": "What is 15 + 28?", "opts": ["43","42","44","41"], "ans": 0, "topic": "Arithmetic"},
        {"q": "A rectangle has length 8 cm, width 5 cm. Area = ?", "opts": ["40 cm²","26 cm²","13 cm²","45 cm²"], "ans": 0, "topic": "Geometry"},
        {"q": "Solve: x + 7 = 15", "opts": ["x = 8","x = 7","x = 22","x = 9"], "ans": 0, "topic": "Algebra"},
        {"q": "What is 20% of 80?", "opts": ["16","20","14","18"], "ans": 0, "topic": "Percentages"},
        {"q": "Simplify: 12/18", "opts": ["2/3","3/4","1/2","4/6"], "ans": 0, "topic": "Fractions"},
        {"q": "Perimeter of a square with side 6 m?", "opts": ["24 m","12 m","36 m","18 m"], "ans": 0, "topic": "Geometry"},
        {"q": "Evaluate: 3³", "opts": ["27","9","21","18"], "ans": 0, "topic": "Powers"},
        {"q": "LCM of 4 and 6?", "opts": ["12","8","24","6"], "ans": 0, "topic": "Number Theory"},
        {"q": "Solve: 3x = 21", "opts": ["x = 7","x = 6","x = 8","x = 63"], "ans": 0, "topic": "Algebra"},
        {"q": "Convert 0.75 to simplest fraction", "opts": ["3/4","1/2","4/5","2/3"], "ans": 0, "topic": "Fractions"},
        {"q": "What is 7 × 8?", "opts": ["56","54","48","63"], "ans": 0, "topic": "Arithmetic"},
        {"q": "What is 100 ÷ 4?", "opts": ["25","20","30","40"], "ans": 0, "topic": "Arithmetic"},
        {"q": "What is the value of 5²?", "opts": ["25","10","15","20"], "ans": 0, "topic": "Powers"},
        {"q": "What is the next prime after 7?", "opts": ["11","9","10","13"], "ans": 0, "topic": "Number Theory"},
        {"q": "Solve: 2x + 3 = 11", "opts": ["x = 4","x = 5","x = 3","x = 7"], "ans": 0, "topic": "Algebra"},
        {"q": "Expand: 3(x + 5)", "opts": ["3x + 15","3x + 5","x + 15","3x + 8"], "ans": 0, "topic": "Algebra"},
        {"q": "Train travels 180 km in 3 hours. Speed?", "opts": ["60 km/h","45 km/h","90 km/h","70 km/h"], "ans": 0, "topic": "Rate"},
        {"q": "Value of π to 2 decimal places?", "opts": ["3.14","3.41","3.12","3.16"], "ans": 0, "topic": "Constants"},
        {"q": "Solve: 2x - 5 = 11", "opts": ["x = 8","x = 6","x = 3","x = 13"], "ans": 0, "topic": "Algebra"},
        {"q": "Bag: 5 red, 3 blue balls. P(red) = ?", "opts": ["5/8","3/8","5/3","1/2"], "ans": 0, "topic": "Probability"},
        {"q": "Area of triangle: base=10cm, height=6cm", "opts": ["30 cm²","60 cm²","16 cm²","50 cm²"], "ans": 0, "topic": "Geometry"},
        {"q": "What is 35% of 200?", "opts": ["70","65","35","80"], "ans": 0, "topic": "Percentages"},
        {"q": "Simplify: 4x + 3y - x + 2y", "opts": ["3x + 5y","5x + 5y","3x + y","4x + 5y"], "ans": 0, "topic": "Algebra"},
        {"q": "HCF of 24 and 36?", "opts": ["12","6","18","24"], "ans": 0, "topic": "Number Theory"},
        {"q": "Slope of y = 3x - 2?", "opts": ["3","-2","2","−3"], "ans": 0, "topic": "Linear Functions"},
        {"q": "What is 15% of 60?", "opts": ["9","6","12","15"], "ans": 0, "topic": "Percentages"},
        {"q": "Simplify: 5(2x - 3)", "opts": ["10x - 15","10x - 3","5x - 15","10x + 15"], "ans": 0, "topic": "Algebra"},
        {"q": "What is the ratio 12:8 in simplest form?", "opts": ["3:2","4:3","6:4","2:3"], "ans": 0, "topic": "Ratio"},
        {"q": "Solve: x/4 = 5", "opts": ["x = 20","x = 1.25","x = 9","x = 15"], "ans": 0, "topic": "Algebra"},
        {"q": "P(rolling an even number on a die)?", "opts": ["1/2","1/3","2/3","1/6"], "ans": 0, "topic": "Probability"},
        {"q": "Solve: x² = 49", "opts": ["±7","7","±4","14"], "ans": 0, "topic": "Quadratics"},
        {"q": "Circumference of a circle?", "opts": ["2πr","πr²","πd²","4πr"], "ans": 0, "topic": "Geometry"},
        {"q": "Factorise: x² + 5x + 6", "opts": ["(x+2)(x+3)","(x+1)(x+6)","(x-2)(x-3)","(x+6)(x-1)"], "ans": 0, "topic": "Algebra"},
        {"q": "If sin θ = 0.5, find θ (0°≤θ≤90°)", "opts": ["30°","45°","60°","25°"], "ans": 0, "topic": "Trigonometry"},
        {"q": "x+y=10, x-y=4. Find x.", "opts": ["7","6","8","4"], "ans": 0, "topic": "Simultaneous Equations"},
        {"q": "Gradient between (1,2) and (3,8)?", "opts": ["3","2","4","6"], "ans": 0, "topic": "Coordinate Geometry"},
        {"q": "Expand: (x+3)²", "opts": ["x²+6x+9","x²+9","x²+3x+9","x²+6x+3"], "ans": 0, "topic": "Algebra"},
        {"q": "Cylinder r=4cm, h=10cm. Volume?", "opts": ["160π cm³","80π cm³","40π cm³","320π cm³"], "ans": 0, "topic": "3D Geometry"},
        {"q": "Convert 45° to radians", "opts": ["π/4","π/3","π/2","π/6"], "ans": 0, "topic": "Trigonometry"},
        {"q": "What is 2⁻³?", "opts": ["1/8","-8","1/6","-1/8"], "ans": 0, "topic": "Powers"},
        {"q": "Factorise: x² - 9", "opts": ["(x+3)(x-3)","(x-3)²","(x+9)(x-1)","x(x-9)"], "ans": 0, "topic": "Algebra"},
        {"q": "Solve: x² - 5x + 6 = 0, smaller root?", "opts": ["2","3","1","6"], "ans": 0, "topic": "Quadratics"},
        {"q": "tan(45°) = ?", "opts": ["1","0","√2","1/2"], "ans": 0, "topic": "Trigonometry"},
        {"q": "Interior angle of a regular hexagon?", "opts": ["120°","108°","90°","135°"], "ans": 0, "topic": "Geometry"},
        {"q": "Solve: 2x + y = 8, x = 3. Find y.", "opts": ["2","1","5","3"], "ans": 0, "topic": "Simultaneous Equations"},
        {"q": "2x²-5x-3=0: larger root?", "opts": ["3","1/2","-1/2","-3"], "ans": 0, "topic": "Quadratics"},
        {"q": "log₂(32) = ?", "opts": ["5","4","6","3"], "ans": 0, "topic": "Logarithms"},
        {"q": "Sum of interior angles of hexagon?", "opts": ["720°","540°","360°","900°"], "ans": 0, "topic": "Geometry"},
        {"q": "Simplify: (3x²y³)²", "opts": ["9x⁴y⁶","6x⁴y⁶","9x²y⁶","3x⁴y⁶"], "ans": 0, "topic": "Algebra"},
        {"q": "P(rolling 6 twice in a row)?", "opts": ["1/36","1/6","2/6","1/12"], "ans": 0, "topic": "Probability"},
        {"q": "Evaluate: 16^(3/4)", "opts": ["8","4","12","6"], "ans": 0, "topic": "Indices"},
        {"q": "f(x)=2x+1. Find f⁻¹(x)", "opts": ["(x-1)/2","(x+1)/2","2x-1","x/2-1"], "ans": 0, "topic": "Functions"},
        {"q": "Discriminant of x²-4x+4=0?", "opts": ["0","16","-16","4"], "ans": 0, "topic": "Quadratics"},
        {"q": "sin²θ + cos²θ = ?", "opts": ["1","0","2","sin(2θ)"], "ans": 0, "topic": "Trigonometry"},
        {"q": "nth term of 3,7,11,15…?", "opts": ["4n-1","4n+3","3n+1","n+4"], "ans": 0, "topic": "Sequences"},
        {"q": "log₁₀(1000) = ?", "opts": ["3","2","4","10"], "ans": 0, "topic": "Logarithms"},
        {"q": "Simplify: x⁰ (x ≠ 0)", "opts": ["1","0","x","undefined"], "ans": 0, "topic": "Indices"},
        {"q": "Solve: 2^x = 16", "opts": ["4","3","8","2"], "ans": 0, "topic": "Logarithms"},
        {"q": "f(x)=x², g(x)=x+1. Find f(g(2)).", "opts": ["9","5","4","8"], "ans": 0, "topic": "Functions"},
        {"q": "Sum of first 10 natural numbers?", "opts": ["55","45","50","60"], "ans": 0, "topic": "Sequences"},
        {"q": "Solve: 3x² - 12 = 0", "opts": ["x = ±2","x = ±4","x = 2","x = ±√12"], "ans": 0, "topic": "Quadratics"},
        {"q": "Derivative of x³?", "opts": ["3x²","x⁴/4","3x","x²"], "ans": 0, "topic": "Calculus (Intro)"},
        {"q": "Exact value of cos 60°?", "opts": ["1/2","√3/2","√2/2","1"], "ans": 0, "topic": "Trigonometry"},
        {"q": "Expand: (2x-3)(x+4)", "opts": ["2x²+5x-12","2x²-5x-12","2x²+5x+12","2x²+11x-12"], "ans": 0, "topic": "Algebra"},
        {"q": "Range of f(x) = x² + 1?", "opts": ["y ≥ 1","y ≥ 0","All reals","y > 1"], "ans": 0, "topic": "Functions"},
        {"q": "Volume of sphere r=3 cm?", "opts": ["36π cm³","9π cm³","108π cm³","12π cm³"], "ans": 0, "topic": "3D Geometry"},
        {"q": "Solve: log₃(x) = 4", "opts": ["x = 81","x = 12","x = 64","x = 27"], "ans": 0, "topic": "Logarithms"},
        {"q": "Vector from A(1,2) to B(4,6)?", "opts": ["(3,4)","(-3,-4)","(5,8)","(3,-4)"], "ans": 0, "topic": "Vectors"},
        {"q": "0! (zero factorial) = ?", "opts": ["1","0","Undefined","∞"], "ans": 0, "topic": "Combinatorics"},
        {"q": "Simplify: (x²-9)/(x+3)", "opts": ["x-3","x+3","x²-3","(x-3)(x+3)"], "ans": 0, "topic": "Algebra"},
        {"q": "Derivative of 5x² - 3x + 2?", "opts": ["10x - 3","5x - 3","10x + 2","10x²- 3"], "ans": 0, "topic": "Calculus (Intro)"},
        {"q": "What is |−7|?", "opts": ["7","-7","0","49"], "ans": 0, "topic": "Algebra"},
        {"q": "sin(90°) = ?", "opts": ["1","0","−1","1/2"], "ans": 0, "topic": "Trigonometry"},
        {"q": "Magnitude of vector (3, 4)?", "opts": ["5","7","1","√7"], "ans": 0, "topic": "Vectors"},
        {"q": "Solve: eˣ = 1", "opts": ["x = 0","x = 1","x = e","x = −1"], "ans": 0, "topic": "Logarithms"},
    ],
    "DP1": [
        {"q": "Differentiate: f(x) = x⁴ - 3x² + 2", "opts": ["4x³-6x","4x³-6","x⁴-6x","4x³-3"], "ans": 0, "topic": "Calculus"},
        {"q": "∫2x dx = ?", "opts": ["x²+C","2x²+C","x²","2+C"], "ans": 0, "topic": "Calculus"},
        {"q": "Circle centred (2,-1) r=3: equation?", "opts": ["(x-2)²+(y+1)²=9","(x+2)²+(y-1)²=9","x²+y²=9","(x-2)²+(y-1)²=9"], "ans": 0, "topic": "Coordinate Geometry"},
        {"q": "Ways to arrange 5 people in a line?", "opts": ["120","60","24","25"], "ans": 0, "topic": "Combinatorics"},
        {"q": "Sum of GP: 2+6+18+… (6 terms)?", "opts": ["728","364","1456","126"], "ans": 0, "topic": "Series"},
        {"q": "lim(x→0) sin(x)/x = ?", "opts": ["1","0","∞","Undefined"], "ans": 0, "topic": "Calculus"},
        {"q": "P(A)=0.3, P(B)=0.5 (independent). P(A∩B)?", "opts": ["0.15","0.8","0.2","0.35"], "ans": 0, "topic": "Probability"},
        {"q": "Solve: eˣ = 7. x = ?", "opts": ["ln 7","log 7","7","e⁷"], "ans": 0, "topic": "Logarithms"},
        {"q": "det([1 2; 3 4]) = ?", "opts": ["-2","2","10","-10"], "ans": 0, "topic": "Matrices"},
        {"q": "C(7,3) = ?", "opts": ["35","21","42","70"], "ans": 0, "topic": "Combinatorics"},
        {"q": "Differentiate: y = sin(x)", "opts": ["cos(x)","-cos(x)","-sin(x)","tan(x)"], "ans": 0, "topic": "Calculus"},
        {"q": "∫cos(x) dx = ?", "opts": ["sin(x)+C","-sin(x)+C","cos(x)+C","-cos(x)+C"], "ans": 0, "topic": "Calculus"},
        {"q": "nth term of AP: 5, 9, 13, 17…?", "opts": ["4n+1","4n-1","5n","3n+2"], "ans": 0, "topic": "Series"},
        {"q": "P(7,3) (permutations) = ?", "opts": ["210","35","42","840"], "ans": 0, "topic": "Combinatorics"},
        {"q": "Inverse of matrix [2 0; 0 3]?", "opts": ["[1/2 0; 0 1/3]","[3 0; 0 2]","[2 0; 0 3]","[0 2; 3 0]"], "ans": 0, "topic": "Matrices"},
    ],
    "DP2": [
        {"q": "Differentiate: y = ln(3x²)", "opts": ["2/x","1/(3x²)","6x","2x"], "ans": 0, "topic": "Calculus"},
        {"q": "∫₀^π sin(x) dx = ?", "opts": ["2","0","1","-2"], "ans": 0, "topic": "Calculus"},
        {"q": "Maclaurin series for eˣ (3 terms)?", "opts": ["1+x+x²/2","1+x+x²","x+x²/2+x³/6","1+x+x³/6"], "ans": 0, "topic": "Series"},
        {"q": "Standardising X~N(μ,σ²): Z = ?", "opts": ["(X-μ)/σ","(X+μ)/σ","(X-μ)/σ²","σ(X-μ)"], "ans": 0, "topic": "Statistics"},
        {"q": "(1,2,3)·(4,-1,2) = ?", "opts": ["8","9","11","6"], "ans": 0, "topic": "Vectors"},
        {"q": "d/dx[arctan(x)] = ?", "opts": ["1/(1+x²)","1/(1-x²)","arcsin(x)","1/√(1-x²)"], "ans": 0, "topic": "Calculus"},
        {"q": "dy/dx = 2y. General solution?", "opts": ["y=Ce^(2x)","y=2Ce^x","y=e^(2x)+C","y=C+2x"], "ans": 0, "topic": "Differential Equations"},
        {"q": "∑(k=1→∞) (1/2)^k = ?", "opts": ["1","2","1/2","∞"], "ans": 0, "topic": "Series"},
        {"q": "i × j = ?", "opts": ["k","-k","0","j"], "ans": 0, "topic": "Vectors"},
        {"q": "P(Z < 1.96) for standard normal ≈ ?", "opts": ["0.975","0.95","0.99","0.90"], "ans": 0, "topic": "Statistics"},
        {"q": "Differentiate: y = x·eˣ", "opts": ["eˣ(x+1)","xeˣ","eˣ","x²eˣ"], "ans": 0, "topic": "Calculus"},
        {"q": "∫ x·eˣ dx = ?", "opts": ["eˣ(x-1)+C","xeˣ+C","eˣ+C","x²eˣ/2+C"], "ans": 0, "topic": "Calculus"},
        {"q": "d/dx[arcsin(x)] = ?", "opts": ["1/√(1-x²)","1/(1+x²)","-1/√(1-x²)","√(1-x²)"], "ans": 0, "topic": "Calculus"},
        {"q": "For X~N(50,16), P(X<50) = ?", "opts": ["0.5","0.25","0.75","1"], "ans": 0, "topic": "Statistics"},
        {"q": "Cross product of (1,0,0)×(0,1,0)?", "opts": ["(0,0,1)","(1,1,0)","(0,0,-1)","(1,0,1)"], "ans": 0, "topic": "Vectors"},
    ],
}

# ─────────────────────────────────────────────
#  In-memory room store
# ─────────────────────────────────────────────
ROOMS = {}

def make_room(curriculum, win_points, timer):
    return {
        "curriculum": curriculum,
        "win_points": int(win_points),
        "timer": int(timer),
        "phase": "lobby",
        "players": {},           # channel_name -> player dict
        "scores": {"blue": 0, "red": 0},
        "rope_pos": 0.0,
        "round": 0,
        "winner": "",
    }

def pick_question_for_player(curriculum, used_set):
    """Pick a random question not yet used by this specific player."""
    pool = QUESTIONS.get(curriculum, QUESTIONS["MYP5"])
    available = [i for i in range(len(pool)) if i not in used_set]
    if not available:
        used_set.clear()
        available = list(range(len(pool)))
    idx = random.choice(available)
    used_set.add(idx)
    q = dict(pool[idx])
    q["id"] = idx
    return q


# ─────────────────────────────────────────────
#  CONSUMER
# ─────────────────────────────────────────────
class GameConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        self.room_code = self.scope["url_route"]["kwargs"]["room_code"]
        self.group_name = f"room_{self.room_code}"
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, code):
        room = ROOMS.get(self.room_code)
        if room and self.channel_name in room["players"]:
            player = room["players"].pop(self.channel_name)
            # Cancel their personal timer task if running
            task = player.get("timer_task")
            if task:
                task.cancel()
            await self.broadcast({
                "type": "player_left",
                "name": player["name"],
                "players": self._players_list(room),
            })
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        action = data.get("action")
        if action == "join":        await self.handle_join(data)
        elif action == "ready":     await self.handle_ready()
        elif action == "start_game":await self.handle_start()
        elif action == "answer":    await self.handle_answer(data)
        elif action == "play_again":await self.handle_play_again()

    # ── JOIN ──────────────────────────────────
    async def handle_join(self, data):
        code = self.room_code
        is_host = data.get("is_host", False)

        if code not in ROOMS:
            if not is_host:
                await self.send_json({"type": "error", "msg": "Room not found!"})
                return
            ROOMS[code] = make_room(
                data.get("curriculum", "MYP5"),
                data.get("win_points", 5),
                data.get("timer", 20),
            )

        room = ROOMS[code]
        if room["phase"] == "playing":
            await self.send_json({"type": "error", "msg": "Game already in progress!"})
            return

        room["players"][self.channel_name] = {
            "name": data["name"],
            "avatar": data["avatar"],
            "team": data["team"],
            "is_host": is_host,
            "ready": is_host,
            # Per-player question state
            "current_q": None,
            "used_q": set(),
            "answered": False,
            "timer_task": None,
        }

        await self.broadcast({
            "type": "lobby_update",
            "players": self._players_list(room),
            "curriculum": room["curriculum"],
            "win_points": room["win_points"],
            "timer": room["timer"],
            "room_code": code,
        })

    # ── READY ─────────────────────────────────
    async def handle_ready(self):
        room = ROOMS.get(self.room_code)
        if not room or self.channel_name not in room["players"]: return
        room["players"][self.channel_name]["ready"] = True
        await self.broadcast({
            "type": "lobby_update",
            "players": self._players_list(room),
            "curriculum": room["curriculum"],
            "win_points": room["win_points"],
            "timer": room["timer"],
            "room_code": self.room_code,
        })

    # ── START ─────────────────────────────────
    async def handle_start(self):
        room = ROOMS.get(self.room_code)
        if not room: return
        player = room["players"].get(self.channel_name, {})
        if not player.get("is_host"): return

        teams = [p["team"] for p in room["players"].values()]
        if "blue" not in teams or "red" not in teams:
            await self.send_json({"type": "error", "msg": "Need at least one player per team!"})
            return

        room["phase"] = "playing"
        room["scores"] = {"blue": 0, "red": 0}
        room["rope_pos"] = 0.0
        room["round"] = 1

        # Reset per-player state and give each player their own question
        for ch, p in room["players"].items():
            p["used_q"] = set()
            p["answered"] = False
            p["current_q"] = pick_question_for_player(room["curriculum"], p["used_q"])
            p["timer_task"] = None

        # Tell everyone game has started (scores, rope, player list)
        await self.broadcast({
            "type": "game_start",
            "scores": room["scores"],
            "rope_pos": room["rope_pos"],
            "round": room["round"],
            "players": self._players_list(room),
        })

        # Send each player THEIR OWN question privately
        for ch, p in room["players"].items():
            await self._send_question_to(ch, p["current_q"], room["timer"])

        # Start a personal countdown timer for each player
        for ch, p in room["players"].items():
            task = asyncio.ensure_future(
                self._player_timer(room, ch, p["current_q"]["id"])
            )
            p["timer_task"] = task

    # ── ANSWER ────────────────────────────────
    async def handle_answer(self, data):
        room = ROOMS.get(self.room_code)
        if not room or room["phase"] != "playing": return

        player = room["players"].get(self.channel_name)
        if not player or player["answered"]: return   # already answered

        player["answered"] = True

        # Cancel their personal timer
        if player["timer_task"]:
            player["timer_task"].cancel()
            player["timer_task"] = None

        q = player["current_q"]
        if not q: return

        chosen = data.get("choice")
        correct = (chosen == q["ans"])
        team = player["team"]

        if correct:
            room["scores"][team] = room["scores"].get(team, 0) + 1
            delta = -0.2 if team == "blue" else 0.2
            room["rope_pos"] = max(-1.0, min(1.0, room["rope_pos"] + delta))

        # Tell THIS player their result (with correct answer revealed)
        await self.send_json({
            "type": "your_answer_result",
            "correct": correct,
            "correct_idx": q["ans"],
            "chosen_idx": chosen,
        })

        # Broadcast the scoring event to ALL players (no answer spoiler)
        await self.broadcast({
            "type": "score_update",
            "player_name": player["name"],
            "player_avatar": player["avatar"],
            "team": team,
            "correct": correct,
            "scores": room["scores"],
            "rope_pos": room["rope_pos"],
        })

        # Check win condition
        if room["scores"][team] >= room["win_points"]:
            room["phase"] = "won"
            room["winner"] = team
            # Cancel all remaining timers
            for p in room["players"].values():
                if p.get("timer_task"):
                    p["timer_task"].cancel()
                    p["timer_task"] = None
            await self.broadcast({
                "type": "game_won",
                "winner": team,
                "scores": room["scores"],
            })
            return

        # After a short delay, give this player a fresh question
        await asyncio.sleep(1.8)
        await self._give_next_question(room, self.channel_name, player)

    # ── PERSONAL TIMER ────────────────────────
    async def _player_timer(self, room, channel_name, q_id):
        """Counts down for one player. On expiry, reveals answer & gives next question."""
        await asyncio.sleep(room["timer"])

        player = room["players"].get(channel_name)
        if not player: return
        if player["answered"]: return                    # already answered, ignore
        if not player["current_q"]: return
        if player["current_q"]["id"] != q_id: return    # already moved on

        player["answered"] = True

        # Tell just this player time is up
        await self.channel_layer.send(channel_name, {
            "type": "game_message",
            "data": {
                "type": "your_time_up",
                "correct_idx": player["current_q"]["ans"],
            }
        })

        # Broadcast a "missed" feed event to everyone
        await self.broadcast({
            "type": "score_update",
            "player_name": player["name"],
            "player_avatar": player["avatar"],
            "team": player["team"],
            "correct": False,
            "scores": room["scores"],
            "rope_pos": room["rope_pos"],
        })

        await asyncio.sleep(2)
        await self._give_next_question(room, channel_name, player)

    # ── GIVE NEXT QUESTION ────────────────────
    async def _give_next_question(self, room, channel_name, player):
        if room["phase"] != "playing": return
        room["round"] += 1
        player["answered"] = False
        player["current_q"] = pick_question_for_player(room["curriculum"], player["used_q"])

        await self._send_question_to(channel_name, player["current_q"], room["timer"])

        task = asyncio.ensure_future(
            self._player_timer(room, channel_name, player["current_q"]["id"])
        )
        player["timer_task"] = task

    # ── PLAY AGAIN ────────────────────────────
    async def handle_play_again(self):
        room = ROOMS.get(self.room_code)
        if not room: return
        player = room["players"].get(self.channel_name, {})
        if not player.get("is_host"): return

        # Cancel all timers
        for p in room["players"].values():
            if p.get("timer_task"):
                p["timer_task"].cancel()
                p["timer_task"] = None

        room["phase"] = "playing"
        room["scores"] = {"blue": 0, "red": 0}
        room["rope_pos"] = 0.0
        room["round"] = 1
        room["winner"] = ""

        for ch, p in room["players"].items():
            p["used_q"] = set()
            p["answered"] = False
            p["current_q"] = pick_question_for_player(room["curriculum"], p["used_q"])
            p["timer_task"] = None

        await self.broadcast({
            "type": "game_start",
            "scores": room["scores"],
            "rope_pos": room["rope_pos"],
            "round": room["round"],
            "players": self._players_list(room),
        })

        for ch, p in room["players"].items():
            await self._send_question_to(ch, p["current_q"], room["timer"])

        for ch, p in room["players"].items():
            task = asyncio.ensure_future(
                self._player_timer(room, ch, p["current_q"]["id"])
            )
            p["timer_task"] = task

    # ── HELPERS ───────────────────────────────
    async def _send_question_to(self, channel_name, q, timer_secs):
        """Send a question privately to one player (no answer index)."""
        safe_q = {k: v for k, v in q.items() if k != "ans"}
        safe_q["timer"] = timer_secs
        await self.channel_layer.send(channel_name, {
            "type": "game_message",
            "data": {"type": "your_question", "question": safe_q}
        })

    def _players_list(self, room):
        return [
            {
                "name": p["name"], "avatar": p["avatar"],
                "team": p["team"], "is_host": p["is_host"],
                "ready": p.get("ready", False),
            }
            for p in room["players"].values()
        ]

    async def broadcast(self, data):
        await self.channel_layer.group_send(
            self.group_name,
            {"type": "game_message", "data": data}
        )

    async def game_message(self, event):
        await self.send(text_data=json.dumps(event["data"]))

    async def send_json(self, data):
        await self.send(text_data=json.dumps(data))
