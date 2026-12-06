import os

from flask import Flask, jsonify, render_template_string, request, session

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari, onko_peli_paattynyt


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or os.urandom(32)

SIVU = """
<!doctype html>
<html lang="fi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Kivi, paperi, sakset</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0; min-height: 100vh; display: grid; place-items: center;
      padding: 24px; color: #242a36; font: 16px/1.5 system-ui, sans-serif;
      background: linear-gradient(145deg, #f3f6ff, #e5edff);
    }
    main {
      width: min(100%, 520px); padding: 36px; text-align: center;
      background: white; border-radius: 24px; box-shadow: 0 18px 55px #263b651c;
    }
    h1 { margin: 0 0 8px; font-size: 2rem; }
    .subtle { color: #687286; }
    select, button { font: inherit; }
    select {
      margin: 14px 0 22px; padding: 10px 14px; border: 1px solid #d5dbea;
      border-radius: 10px; background: white;
    }
    .moves { display: flex; justify-content: center; gap: 12px; }
    .move {
      width: 92px; height: 92px; border: 0; border-radius: 18px;
      background: #edf2ff; cursor: pointer; font-size: 2.7rem;
      transition: transform .15s, background .15s;
    }
    .move:hover { transform: translateY(-4px); background: #dce6ff; }
    #result { min-height: 52px; margin: 22px 0 10px; font-size: 1.15rem; font-weight: 650; }
    .score { display: flex; justify-content: center; gap: 28px; margin: 20px 0; }
    .score strong { display: block; font-size: 1.5rem; }
    #reset { padding: 9px 16px; border: 1px solid #d5dbea; border-radius: 10px; background: white; cursor: pointer; }
    #confetti { position: fixed; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 1; }
    @media (max-width: 430px) { main { padding: 28px 18px; } .move { width: 78px; height: 78px; } }
  </style>
</head>
<body data-game-over="{{ 'true' if game_over else 'false' }}"
      data-player="{{ player }}" data-computer="{{ computer }}" data-ties="{{ ties }}">
  <main>
    <h1>Kivi, paperi, sakset</h1>
    <div class="subtle">Valitse siirto ja pelaa tietokonetta vastaan. Peli päättyy, kun toisella on vähintään kolme voittoa ja kahden voiton johto.</div>
    <label for="mode">Vastustaja </label>
    <select id="mode">
      <option value="easy">Tavallinen tekoäly</option>
      <option value="hard">Muistava tekoäly</option>
    </select>
    <div class="moves">
      <button class="move" data-move="k" aria-label="Kivi">✊</button>
      <button class="move" data-move="p" aria-label="Paperi">✋</button>
      <button class="move" data-move="s" aria-label="Sakset">✌️</button>
    </div>
    <div id="result" aria-live="polite">Tee ensimmäinen siirto!</div>
    <div id="moves" class="subtle"></div>
    <div class="score">
      <div>Pelaaja<strong id="player-score">0</strong></div>
      <div>Tasapelit<strong id="ties">0</strong></div>
      <div>Tietokone<strong id="computer-score">0</strong></div>
    </div>
    <button id="reset">Aloita alusta</button>
  </main>
  <canvas id="confetti" aria-hidden="true"></canvas>
  <script>
    const nimet = { k: "Kivi", p: "Paperi", s: "Sakset" };
    const tulokset = { player: "Sinä voitit!", computer: "Tietokone voitti!", tie: "Tasapeli!" };
    const tulosElementti = document.querySelector("#result");
    document.querySelector("#player-score").textContent = document.body.dataset.player;
    document.querySelector("#computer-score").textContent = document.body.dataset.computer;
    document.querySelector("#ties").textContent = document.body.dataset.ties;
    if (document.body.dataset.gameOver === "true") {
      tulosElementti.textContent = "Peli päättyi. Aloita alusta pelataksesi uudelleen.";
      document.querySelectorAll(".move").forEach((painike) => { painike.disabled = true; });
    }
    function juhliVoittoa() {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      const canvas = document.querySelector("#confetti");
      const context = canvas.getContext("2d");
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
      const varit = ["#ff6b6b", "#ffd166", "#06d6a0", "#4d96ff", "#b388eb"];
      const palat = Array.from({ length: 100 }, () => ({
        x: Math.random() * canvas.width,
        y: -Math.random() * canvas.height,
        nopeusX: Math.random() * 4 - 2,
        nopeusY: Math.random() * 4 + 2,
        vari: varit[Math.floor(Math.random() * varit.length)],
        kulma: Math.random() * Math.PI
      }));
      const alku = performance.now();
      function piirra(nyt) {
        context.clearRect(0, 0, canvas.width, canvas.height);
        palat.forEach((pala) => {
          pala.x += pala.nopeusX;
          pala.y += pala.nopeusY;
          pala.nopeusY += 0.08;
          pala.kulma += 0.08;
          context.save();
          context.translate(pala.x, pala.y);
          context.rotate(pala.kulma);
          context.fillStyle = pala.vari;
          context.fillRect(-5, -4, 10, 8);
          context.restore();
        });
        if (nyt - alku < 2200) requestAnimationFrame(piirra);
        else context.clearRect(0, 0, canvas.width, canvas.height);
      }
      requestAnimationFrame(piirra);
    }
    async function uusiPeli() {
      const vastaus = await fetch("/new", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mode: document.querySelector("#mode").value })
      });
      const peli = await vastaus.json();
      document.querySelector("#player-score").textContent = peli.player;
      document.querySelector("#computer-score").textContent = peli.computer;
      document.querySelector("#ties").textContent = peli.ties;
      document.querySelector("#moves").textContent = "";
      tulosElementti.textContent = "Tee ensimmäinen siirto!";
      document.querySelectorAll(".move").forEach((painike) => { painike.disabled = false; });
    }
    document.querySelectorAll(".move").forEach((painike) => {
      painike.addEventListener("click", async () => {
        const vastaus = await fetch("/play", {
          method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ move: painike.dataset.move })
        });
        const peli = await vastaus.json();
        if (!vastaus.ok) {
          tulosElementti.textContent = "Peli on jo päättynyt. Aloita alusta pelataksesi uudelleen.";
          document.querySelectorAll(".move").forEach((painike) => { painike.disabled = true; });
          return;
        }
        if (peli.result === "player") juhliVoittoa();
        tulosElementti.textContent = peli.game_over
          ? `${tulokset[peli.result]} Voittoehdot täyttyivät! Peli päättyi.`
          : tulokset[peli.result];
        document.querySelector("#moves").textContent = `${nimet[peli.player_move]} vastaan ${nimet[peli.computer_move]}`;
        document.querySelector("#player-score").textContent = peli.player;
        document.querySelector("#computer-score").textContent = peli.computer;
        document.querySelector("#ties").textContent = peli.ties;
        if (peli.game_over) {
          document.querySelectorAll(".move").forEach((painike) => { painike.disabled = true; });
        }
      });
    });
    document.querySelector("#mode").addEventListener("change", uusiPeli);
    document.querySelector("#reset").addEventListener("click", uusiPeli);
  </script>
</body>
</html>
"""

SIIRTOJEN_NIMET = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}


def _nollaa_peli(mode):
    session["mode"] = mode if mode in ("easy", "hard") else "easy"
    session["player"] = 0
    session["computer"] = 0
    session["ties"] = 0
    session["easy_turn"] = 0
    session["memory"] = []


@app.get("/")
def index():
    if "mode" not in session:
        _nollaa_peli("easy")
    return render_template_string(
        SIVU,
        game_over=onko_peli_paattynyt(session["player"], session["computer"]),
        player=session["player"],
        computer=session["computer"],
        ties=session["ties"],
    )


@app.post("/new")
def new_game():
    data = request.get_json(silent=True) or {}
    _nollaa_peli(data.get("mode", "easy"))
    return jsonify(player=0, computer=0, ties=0)


@app.post("/play")
def play():
    data = request.get_json(silent=True) or {}
    pelaajan_siirto = data.get("move")
    if pelaajan_siirto not in SIIRTOJEN_NIMET:
        return jsonify(error="Virheellinen siirto"), 400
    if "mode" not in session:
        _nollaa_peli("easy")
    if onko_peli_paattynyt(session["player"], session["computer"]):
        return jsonify(error="Peli on jo päättynyt"), 409

    if session["mode"] == "hard":
        tekoaly = TekoalyParannettu(10)
        for siirto in session["memory"]:
            tekoaly.aseta_siirto(siirto)
        tietokoneen_siirto = tekoaly.anna_siirto()
        tekoaly.aseta_siirto(pelaajan_siirto)
        session["memory"] = tekoaly._muisti[:tekoaly._vapaa_muisti_indeksi]
    else:
        tekoaly = Tekoaly()
        tekoaly._siirto = session["easy_turn"]
        tietokoneen_siirto = tekoaly.anna_siirto()
        session["easy_turn"] = tekoaly._siirto

    tuomari = Tuomari()
    tuomari.kirjaa_siirto(pelaajan_siirto, tietokoneen_siirto)
    if tuomari.ekan_pisteet:
        tulos = "player"
        session["player"] += 1
    elif tuomari.tokan_pisteet:
        tulos = "computer"
        session["computer"] += 1
    else:
        tulos = "tie"
        session["ties"] += 1
    session.modified = True
    peli_paattyi = onko_peli_paattynyt(session["player"], session["computer"])

    return jsonify(
        result=tulos,
        game_over=peli_paattyi,
        player_move=pelaajan_siirto,
        computer_move=tietokoneen_siirto,
        player=session["player"],
        computer=session["computer"],
        ties=session["ties"],
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5001")))
