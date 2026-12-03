import os
import base64
import json

WORK_DIR = r"C:\Users\NERIO\.gemini\antigravity\scratch\mision_direccion"
CARDS_DIR = os.path.join(WORK_DIR, "assets", "cards")

CARDS_META = [
    ("01", "Motivación", "card_01.webp"),
    ("02", "Supervisión operativa", "card_02.webp"),
    ("03", "Coordinación", "card_03.webp"),
    ("04", "Toma de decisiones", "card_04.webp"),
    ("05", "Dirección y estándares", "card_05.webp"),
    ("06", "Reconocimiento", "card_06.webp"),
    ("07", "Comunicación", "card_07.webp"),
    ("08", "Guía y acompañamiento", "card_08.webp"),
    ("09", "Trabajo en equipo", "card_09.webp"),
    ("10", "Resolución de conflictos", "card_10.webp"),
]

def load_card_data_uris():
    items = []
    for cid, label, fname in CARDS_META:
        fpath = os.path.join(CARDS_DIR, fname)
        with open(fpath, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("ascii")
        data_uri = f"data:image/webp;base64,{b64}"
        items.append({
            "id": cid,
            "label": label,
            "imgSrc": data_uri
        })
    return items

def write_concepts_js(items):
    js_content = (
        "// Visual memory deck for Misión Dirección (10 visual pairs / 20 cards total)\n"
        "// Pure illustration cards with embedded WebP Data URIs inspired by corporate operational art.\n\n"
        f"const CONCEPTS_DATA_10 = {json.dumps(items, ensure_ascii=False, indent=2)};\n"
    )
    out_path = os.path.join(WORK_DIR, "concepts.js")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(js_content)
    print(f"Written concepts.js ({os.path.getsize(out_path)/1024:.1f} KB)")

def write_index_html(items):
    # Pick 5 hero preview images: Signpost (04), Walkie-Talkies (07), Rocket Center (01), Red Star Medal (06), Teamwork (09)
    hero_imgs = {
        "signpost": items[3]["imgSrc"],
        "walkie": items[6]["imgSrc"],
        "rocket": items[0]["imgSrc"],
        "medal": items[5]["imgSrc"],
        "team": items[8]["imgSrc"],
    }

    concepts_json = json.dumps(items, ensure_ascii=False)

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>Misión Dirección — Juego de Memoria y Estrategia</title>
  <style>
    :root {{
      --navy-deep: #071930;
      --navy-main: #0b2545;
      --navy-mid: #133660;
      --slate-suit: #2b3642;
      --cyan-main: #00a8e8;
      --cyan-bright: #00b4e6;
      --cyan-light: #e0f7fe;
      --cyan-glow: rgba(0, 178, 227, 0.45);
      --red-main: #e31e24;
      --red-dark: #c8102e;
      --red-light: #fee2e2;
      --red-glow: rgba(227, 30, 36, 0.45);
      --team-a: #009fe3;
      --team-a-light: #e0f7fe;
      --team-a-glow: rgba(0, 159, 227, 0.48);
      --team-b: #e31e24;
      --team-b-light: #fee2e2;
      --team-b-glow: rgba(227, 30, 36, 0.48);
      --amber: #ffb703;
      --amber-dark: #fb8500;
      --surface-white: #ffffff;
      --text-dark: #0b2545;
      --font-family: system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      user-select: none;
      -webkit-user-select: none;
      -webkit-tap-highlight-color: transparent;
    }}

    html, body {{
      width: 100%;
      max-width: 100%;
      overflow-x: hidden;
    }}

    body {{
      font-family: var(--font-family);
      background: radial-gradient(circle at 50% 15%, #164880 0%, #0b2545 55%, #061428 100%);
      color: var(--text-dark);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      position: relative;
    }}

    /* Ambient energetic executive pattern background */
    .bg-network {{
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      pointer-events: none;
      z-index: 0;
      opacity: 0.22;
      background-image:
        radial-gradient(rgba(0, 180, 230, 0.55) 2px, transparent 2px),
        radial-gradient(rgba(227, 30, 36, 0.45) 1.5px, transparent 1.5px);
      background-size: 52px 52px;
      background-position: 0 0, 26px 26px;
    }}

    .bg-glow-top {{
      position: fixed;
      top: -120px;
      left: 50%;
      transform: translateX(-50%);
      width: 100%;
      max-width: 900px;
      height: 360px;
      background: radial-gradient(ellipse at center, rgba(0, 180, 230, 0.22) 0%, transparent 70%);
      pointer-events: none;
      z-index: 0;
    }}

    #confetti-canvas {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 1000;
    }}

    /* Top Floating Sound Control (only on Start / Victory screens) */
    .top-controls {{
      position: fixed;
      top: 16px;
      right: 18px;
      display: flex;
      gap: 10px;
      z-index: 900;
    }}

    body.in-game .top-controls {{
      display: none;
    }}

    .icon-btn {{
      background: rgba(255, 255, 255, 0.96);
      border: 2px solid var(--cyan-bright);
      border-radius: 50%;
      width: 44px;
      height: 44px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      box-shadow: 0 6px 16px rgba(0, 0, 0, 0.28);
      transition: transform 0.2s ease, box-shadow 0.2s ease;
      font-size: 1.2rem;
    }}

    .icon-btn:hover {{
      transform: scale(1.08);
      background: #ffffff;
      box-shadow: 0 8px 20px rgba(0, 180, 230, 0.4);
    }}

    /* SCREENS CONTAINER */
    .screen {{
      position: relative;
      z-index: 10;
      width: 100%;
      max-width: 100%;
      overflow-x: hidden;
      min-height: 100vh;
      min-height: 100dvh;
      display: none;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 16px;
    }}

    .screen.active {{
      display: flex;
    }}

    /* =========================================
       1. START SCREEN
       ========================================= */
    #screen-start {{
      justify-content: center;
      padding: 18px 16px;
    }}

    .hero-card {{
      background: rgba(255, 255, 255, 0.98);
      border-radius: 30px;
      padding: 28px 36px 28px 36px;
      max-width: 960px;
      width: 100%;
      box-shadow: 0 28px 65px rgba(0, 12, 30, 0.55);
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      border: 2px solid rgba(255, 255, 255, 0.9);
      animation: fadeInScale 0.45s cubic-bezier(0.22, 1, 0.36, 1);
      position: relative;
      overflow: hidden;
    }}

    .hero-card::before {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 8px;
      background: linear-gradient(90deg, var(--cyan-bright) 0%, var(--navy-main) 50%, var(--red-main) 100%);
    }}

    @keyframes fadeInScale {{
      from {{ opacity: 0; transform: scale(0.95) translateY(14px); }}
      to {{ opacity: 1; transform: scale(1) translateY(0); }}
    }}

    .game-badge {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--navy-main);
      color: #ffffff;
      font-weight: 800;
      font-size: 0.85rem;
      padding: 7px 18px;
      border-radius: 50px;
      margin-bottom: 10px;
      border: 2px solid var(--cyan-bright);
      text-transform: uppercase;
      letter-spacing: 0.8px;
      box-shadow: 0 4px 12px rgba(11, 37, 69, 0.2);
    }}

    .badge-dot {{
      color: var(--cyan-bright);
    }}

    .hero-title {{
      font-size: 2.75rem;
      font-weight: 900;
      color: var(--navy-main);
      letter-spacing: -0.6px;
      margin-bottom: 4px;
      line-height: 1.12;
    }}

    .hero-title span {{
      color: var(--red-main);
      position: relative;
    }}

    .hero-subtitle {{
      font-size: 1.12rem;
      color: #475569;
      font-weight: 600;
      margin-bottom: 16px;
    }}

    /* Hero Showcase Banner matching uploaded illustration style */
    .hero-art-container {{
      width: 100%;
      max-width: 780px;
      height: 190px;
      position: relative;
      margin-bottom: 18px;
      border-radius: 22px;
      background: linear-gradient(135deg, #f0faff 0%, #ffffff 50%, #fff1f2 100%);
      border: 2.5px solid #cbd5e1;
      overflow: hidden;
      display: flex;
      align-items: center;
      justify-content: space-evenly;
      padding: 12px 18px;
      box-shadow: inset 0 2px 10px rgba(11, 37, 69, 0.06), 0 8px 22px rgba(11, 37, 69, 0.12);
    }}

    .hero-spark-decor {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      opacity: 0.9;
    }}

    .hero-showcase-item {{
      position: relative;
      z-index: 2;
      background: #ffffff;
      border-radius: 18px;
      padding: 8px;
      box-shadow: 0 8px 20px rgba(11, 37, 69, 0.12);
      display: flex;
      align-items: center;
      justify-content: center;
      border: 2.5px solid #e2e8f0;
      transition: transform 0.3s ease;
    }}

    .hero-showcase-item img {{
      width: 100%;
      height: 100%;
      object-fit: contain;
      display: block;
    }}

    .hero-showcase-item.side-sm {{
      width: 96px;
      height: 96px;
      border-color: #bae6fd;
      animation: floatGentle 4.2s ease-in-out infinite;
    }}

    .hero-showcase-item.side-md {{
      width: 118px;
      height: 118px;
      border-color: #fecaca;
      animation: floatGentle 3.8s ease-in-out infinite reverse;
    }}

    .hero-showcase-item.center-lg {{
      width: 146px;
      height: 146px;
      border: 3px solid var(--cyan-bright);
      box-shadow: 0 12px 28px rgba(0, 178, 227, 0.25);
      animation: floatCenter 3.2s ease-in-out infinite;
    }}

    @keyframes floatGentle {{
      0%, 100% {{ transform: translateY(0px) rotate(-2deg); }}
      50% {{ transform: translateY(-6px) rotate(2deg); }}
    }}

    @keyframes floatCenter {{
      0%, 100% {{ transform: translateY(0px) scale(1); }}
      50% {{ transform: translateY(-8px) scale(1.03); }}
    }}

    .rules-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
      width: 100%;
      margin-bottom: 20px;
    }}

    .rule-box {{
      background: #f8fafc;
      border: 2px solid #e2e8f0;
      border-radius: 16px;
      padding: 12px 10px;
      display: flex;
      flex-direction: column;
      align-items: center;
      min-width: 0;
      transition: transform 0.2s ease, border-color 0.2s ease;
    }}

    .rule-box:hover {{
      transform: translateY(-2px);
      background: #f0faff;
      border-color: var(--cyan-bright);
    }}

    .rule-icon {{
      font-size: 1.65rem;
      margin-bottom: 5px;
    }}

    .rule-title {{
      font-weight: 800;
      font-size: 0.92rem;
      color: var(--navy-main);
      margin-bottom: 4px;
    }}

    .rule-desc {{
      font-size: 0.78rem;
      color: #475569;
      line-height: 1.35;
    }}

    .btn-primary {{
      background: linear-gradient(135deg, var(--red-main) 0%, var(--red-dark) 100%);
      color: #ffffff;
      font-weight: 800;
      font-size: 1.25rem;
      padding: 15px 46px;
      border: none;
      border-radius: 50px;
      cursor: pointer;
      box-shadow: 0 10px 26px rgba(227, 30, 36, 0.42);
      transition: all 0.2s ease;
      display: inline-flex;
      align-items: center;
      gap: 10px;
      letter-spacing: 0.3px;
    }}

    .btn-primary:hover {{
      transform: translateY(-2px) scale(1.03);
      box-shadow: 0 14px 32px rgba(227, 30, 36, 0.56);
    }}

    /* =========================================
       2. GAME BOARD SCREEN
       ========================================= */
    #screen-game {{
      padding: 12px 18px 16px 18px;
      justify-content: flex-start;
      gap: 10px;
      max-width: 1440px;
      margin: 0 auto;
      height: 100vh;
      height: 100dvh;
      box-sizing: border-box;
    }}

    /* Top HUD Dashboard */
    .game-dashboard {{
      width: 100%;
      background: rgba(255, 255, 255, 0.98);
      border-radius: 20px;
      padding: 8px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      box-shadow: 0 12px 30px rgba(0, 10, 28, 0.32);
      border: 2px solid var(--cyan-bright);
      gap: 14px;
      flex-shrink: 0;
    }}

    .team-badge {{
      display: flex;
      align-items: center;
      gap: 11px;
      padding: 6px 14px;
      border-radius: 14px;
      background: #f8fafc;
      border: 2px solid #e2e8f0;
      transition: all 0.25s ease;
    }}

    .team-badge.team-a-active {{
      background: var(--team-a-light);
      border-color: var(--team-a);
      box-shadow: 0 0 18px var(--team-a-glow);
      transform: scale(1.04);
    }}

    .team-badge.team-b-active {{
      background: var(--team-b-light);
      border-color: var(--team-b);
      box-shadow: 0 0 18px var(--team-b-glow);
      transform: scale(1.04);
    }}

    .team-avatar {{
      width: 38px;
      height: 38px;
      border-radius: 11px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.3rem;
      font-weight: 900;
      color: #ffffff;
    }}

    .team-a-avatar {{ background: linear-gradient(135deg, #00b4e6 0%, #0077b6 100%); }}
    .team-b-avatar {{ background: linear-gradient(135deg, #e31e24 0%, #b91c1c 100%); }}

    .team-info {{
      display: flex;
      flex-direction: column;
    }}

    .team-name {{
      font-size: 0.82rem;
      font-weight: 800;
      color: #334155;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}

    .team-score {{
      font-size: 1.45rem;
      font-weight: 900;
      line-height: 1;
      color: var(--navy-main);
    }}

    .turn-tag {{
      font-size: 0.65rem;
      font-weight: 800;
      padding: 2px 7px;
      border-radius: 12px;
      color: #fff;
      display: none;
      text-align: center;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-top: 2px;
    }}

    .team-a-active .turn-tag {{
      display: inline-block;
      background: var(--team-a);
    }}

    .team-b-active .turn-tag {{
      display: inline-block;
      background: var(--team-b);
    }}

    /* Central Timer Hub */
    .center-timer-hub {{
      display: flex;
      flex-direction: column;
      align-items: center;
      flex: 1;
      max-width: 440px;
    }}

    .timer-action-msg {{
      font-size: 0.94rem;
      font-weight: 800;
      color: var(--navy-main);
      margin-bottom: 4px;
      display: flex;
      align-items: center;
      gap: 6px;
      text-align: center;
    }}

    .timer-bar-wrap {{
      width: 100%;
      height: 11px;
      background: #e2e8f0;
      border-radius: 20px;
      overflow: hidden;
      position: relative;
      border: 1px solid #cbd5e1;
    }}

    .timer-bar-fill {{
      height: 100%;
      width: 100%;
      background: linear-gradient(90deg, var(--cyan-bright) 0%, #0284c7 100%);
      border-radius: 20px;
      transition: width 0.1s linear;
    }}

    .timer-bar-fill.urgent {{
      background: linear-gradient(90deg, var(--amber) 0%, var(--red-main) 100%);
      animation: pulseUrgent 0.55s infinite alternate;
    }}

    @keyframes pulseUrgent {{
      from {{ opacity: 0.82; }}
      to {{ opacity: 1; filter: brightness(1.15); }}
    }}

    .timer-footer {{
      display: flex;
      justify-content: space-between;
      width: 100%;
      margin-top: 3px;
      font-size: 0.78rem;
      font-weight: 700;
      color: #475569;
    }}

    .dashboard-actions {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .btn-hud-sound {{
      background: #f1f5f9;
      border: 2px solid #cbd5e1;
      color: var(--navy-main);
      width: 40px;
      height: 40px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.1rem;
      cursor: pointer;
      transition: all 0.2s ease;
    }}

    .btn-hud-sound:hover {{
      border-color: var(--cyan-bright);
      background: var(--cyan-light);
    }}

    .btn-shuffle {{
      background: linear-gradient(135deg, var(--navy-main) 0%, var(--navy-mid) 100%);
      color: #ffffff;
      font-weight: 700;
      font-size: 0.9rem;
      padding: 9px 15px;
      border: 2px solid var(--cyan-bright);
      border-radius: 12px;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
      box-shadow: 0 4px 12px rgba(11, 37, 69, 0.25);
      transition: all 0.2s ease;
    }}

    .btn-shuffle:hover:not(:disabled) {{
      transform: translateY(-2px);
      background: linear-gradient(135deg, var(--cyan-main) 0%, #0284c7 100%);
    }}

    .btn-shuffle:disabled {{
      opacity: 0.5;
      cursor: not-allowed;
    }}

    .game-toast {{
      position: absolute;
      top: 76px;
      left: 50%;
      transform: translateX(-50%) translateY(-20px);
      background: rgba(11, 37, 69, 0.96);
      color: #ffffff;
      padding: 9px 24px;
      border-radius: 50px;
      font-size: 0.95rem;
      font-weight: 700;
      display: flex;
      align-items: center;
      gap: 8px;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.4);
      opacity: 0;
      pointer-events: none;
      transition: all 0.25s ease;
      z-index: 500;
      border: 2px solid var(--cyan-bright);
    }}

    .game-toast.show {{
      transform: translateX(-50%) translateY(0);
      opacity: 1;
    }}

    /* =========================================
       BOARD GRID: 20 CARDS (5 COLUMNS x 4 ROWS)
       ========================================= */
    .board-container {{
      width: 100%;
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
      min-height: 0;
    }}

    .cards-grid {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      grid-template-rows: repeat(4, 1fr);
      gap: 14px;
      width: 100%;
      max-width: 1360px;
      height: 100%;
      max-height: calc(100vh - 100px);
      max-height: calc(100dvh - 100px);
      min-height: 0;
    }}

    /* MEMORY CARD 3D FLIP CONTAINER */
    .card-wrap {{
      position: relative;
      width: 100%;
      height: 100%;
      perspective: 1200px;
      cursor: pointer;
      outline: none;
    }}

    .card-inner {{
      position: relative;
      width: 100%;
      height: 100%;
      transform-style: preserve-3d;
      -webkit-transform-style: preserve-3d;
      transition: transform 0.38s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.2s ease;
      border-radius: 18px;
      box-shadow: 0 8px 20px rgba(0, 10, 26, 0.35);
    }}

    .card-wrap:hover:not(.flipped):not(.matched) .card-inner {{
      transform: translateY(-4px) scale(1.025);
      box-shadow: 0 14px 28px rgba(0, 180, 230, 0.32);
    }}

    .card-wrap:focus-visible .card-inner {{
      outline: 4px solid var(--amber);
      outline-offset: 3px;
    }}

    .card-wrap.flipped .card-inner,
    .card-wrap.matched .card-inner {{
      transform: rotateY(180deg);
    }}

    /* CARD FACES */
    .card-face {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      border-radius: 18px;
      backface-visibility: hidden;
      -webkit-backface-visibility: hidden;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
    }}

    /* CARD BACK (Navy + Cyan + Red Star Badge) */
    .card-back {{
      background: linear-gradient(155deg, #133b6a 0%, #091e38 100%);
      border: 3.5px solid var(--cyan-bright);
      color: #ffffff;
      transform: rotateY(0deg);
      z-index: 2;
      padding: 8px;
      box-shadow: inset 0 0 18px rgba(0, 180, 230, 0.16);
    }}

    .card-back-pattern {{
      position: absolute;
      top: 6px;
      left: 6px;
      right: 6px;
      bottom: 6px;
      border-radius: 11px;
      border: 1.5px dashed rgba(0, 180, 230, 0.38);
      background-image:
        radial-gradient(rgba(255, 255, 255, 0.12) 1.5px, transparent 1.5px),
        radial-gradient(rgba(0, 180, 230, 0.16) 1.5px, transparent 1.5px);
      background-size: 16px 16px;
      background-position: 0 0, 8px 8px;
      pointer-events: none;
    }}

    .card-back-emblem {{
      width: 64px;
      height: 64px;
      z-index: 2;
      filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.45));
      transition: transform 0.3s ease;
    }}

    .card-wrap:hover .card-back-emblem {{
      transform: scale(1.08) rotate(-4deg);
    }}

    .card-back-text {{
      margin-top: 6px;
      font-size: 0.78rem;
      font-weight: 800;
      letter-spacing: 0.9px;
      text-transform: uppercase;
      color: #e0f7fe;
      z-index: 2;
      text-align: center;
      text-shadow: 0 2px 6px rgba(0, 0, 0, 0.55);
    }}

    /* CARD FRONT (ONLY IMAGE — ZERO TEXT!) */
    .card-front {{
      background: #ffffff;
      border: 3.5px solid #cbd5e1;
      transform: rotateY(180deg);
      z-index: 1;
      padding: 6px;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
      box-shadow: inset 0 2px 6px rgba(11, 37, 69, 0.06);
    }}

    .card-wrap.flipped .card-front,
    .card-wrap.matched .card-front {{
      z-index: 5;
      opacity: 1;
    }}

    .card-wrap.flipped .card-back,
    .card-wrap.matched .card-back {{
      opacity: 0;
      pointer-events: none;
    }}

    .card-illustration-wrap {{
      width: 100%;
      height: 100%;
      display: flex;
      align-items: center;
      justify-content: center;
      min-height: 0;
      min-width: 0;
    }}

    .card-illustration-img {{
      width: 100%;
      height: 100%;
      max-width: 100%;
      max-height: 100%;
      object-fit: contain;
      display: block;
      pointer-events: none;
      filter: drop-shadow(0 3px 6px rgba(11, 37, 69, 0.1));
    }}

    /* MATCHED CARDS STYLING (Color-coded Cyan/Red border + non-text checkmark badge) */
    .card-wrap.matched-team-a .card-front {{
      border: 4px solid var(--team-a);
      background: linear-gradient(180deg, #ffffff 78%, #e0f7fe 100%);
      box-shadow: 0 0 18px rgba(0, 159, 227, 0.45);
    }}

    .card-wrap.matched-team-b .card-front {{
      border: 4px solid var(--team-b);
      background: linear-gradient(180deg, #ffffff 78%, #fee2e2 100%);
      box-shadow: 0 0 18px rgba(227, 30, 36, 0.45);
    }}

    .match-owner-seal {{
      position: absolute;
      top: 6px;
      right: 6px;
      width: 24px;
      height: 24px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.3);
      border: 2px solid #ffffff;
      z-index: 10;
    }}

    .matched-team-a .match-owner-seal {{ background: var(--team-a); }}
    .matched-team-b .match-owner-seal {{ background: var(--team-b); }}

    /* =========================================
       SHUFFLE ANIMATION OVERLAY
       ========================================= */
    .shuffle-overlay {{
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: rgba(7, 25, 48, 0.85);
      backdrop-filter: blur(8px);
      z-index: 600;
      display: none;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      border-radius: 20px;
      border: 2px solid rgba(0, 180, 230, 0.4);
    }}

    .shuffle-overlay.active {{ display: flex; }}

    .shuffle-stage {{
      width: 220px;
      height: 200px;
      position: relative;
      perspective: 800px;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .shuffle-card-ghost {{
      position: absolute;
      width: 92px;
      height: 124px;
      background: linear-gradient(155deg, #133b6a 0%, #091e38 100%);
      border: 3px solid var(--cyan-bright);
      border-radius: 14px;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.6);
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .shuffle-card-ghost::after {{
      content: '★';
      color: var(--red-main);
      font-size: 2rem;
      filter: drop-shadow(0 0 6px rgba(227, 30, 36, 0.6));
    }}

    .shuffle-card-ghost.g1 {{ animation: riffleLeft 0.8s ease-in-out infinite alternate; }}
    .shuffle-card-ghost.g2 {{ animation: riffleRight 0.8s ease-in-out infinite alternate; }}
    .shuffle-card-ghost.g3 {{ animation: riffleCenter 0.8s ease-in-out infinite alternate; }}

    @keyframes riffleLeft {{
      from {{ transform: rotate(-16deg) translate(-34px, -6px); }}
      to {{ transform: rotate(-4deg) translate(16px, 4px); }}
    }}

    @keyframes riffleRight {{
      from {{ transform: rotate(16deg) translate(34px, 6px); }}
      to {{ transform: rotate(4deg) translate(-16px, -4px); }}
    }}

    @keyframes riffleCenter {{
      from {{ transform: scale(1) translateY(0); }}
      to {{ transform: scale(1.06) translateY(-10px); }}
    }}

    .shuffle-text {{
      color: #ffffff;
      font-size: 1.35rem;
      font-weight: 800;
      margin-top: 18px;
      text-shadow: 0 2px 10px rgba(0, 0, 0, 0.55);
      text-align: center;
      padding: 0 16px;
    }}

    /* =========================================
       MODAL: MOMENTO RETO (ONLY "MOMENTO RETO")
       ========================================= */
    .modal-backdrop {{
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: rgba(7, 25, 48, 0.88);
      backdrop-filter: blur(12px);
      z-index: 1200;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }}

    .modal-backdrop.active {{ display: flex; }}

    .reto-dialog {{
      background: #ffffff;
      border-radius: 32px;
      max-width: 520px;
      width: 100%;
      padding: 52px 36px 42px 36px;
      box-shadow: 0 30px 80px rgba(0, 0, 0, 0.6);
      border: 4px solid var(--amber);
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      position: relative;
      animation: bounceIn 0.45s cubic-bezier(0.22, 1, 0.36, 1);
    }}

    @keyframes bounceIn {{
      from {{ opacity: 0; transform: scale(0.85) translateY(30px); }}
      to {{ opacity: 1; transform: scale(1) translateY(0); }}
    }}

    .reto-star-badge {{
      width: 92px;
      height: 92px;
      border-radius: 50%;
      background: linear-gradient(135deg, var(--red-main) 0%, #b91c1c 100%);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 3rem;
      box-shadow: 0 10px 26px rgba(227, 30, 36, 0.5);
      margin-top: -96px;
      margin-bottom: 24px;
      border: 4px solid var(--amber);
      animation: pulseStar 1.8s infinite ease-in-out;
    }}

    @keyframes pulseStar {{
      0%, 100% {{ transform: scale(1); }}
      50% {{ transform: scale(1.08) rotate(5deg); }}
    }}

    /* MANDATED TITLE: ONLY "MOMENTO RETO" IN BIG */
    .reto-header-title {{
      font-size: 3.4rem;
      font-weight: 900;
      color: var(--navy-main);
      letter-spacing: 0.5px;
      margin-bottom: 32px;
      text-transform: uppercase;
      line-height: 1.05;
      text-shadow: 0 3px 12px rgba(11, 37, 69, 0.14);
    }}

    .btn-reto-continue {{
      background: linear-gradient(135deg, var(--cyan-bright) 0%, #0284c7 100%);
      color: #ffffff;
      font-size: 1.32rem;
      font-weight: 800;
      padding: 16px 50px;
      border: none;
      border-radius: 50px;
      cursor: pointer;
      box-shadow: 0 10px 25px rgba(0, 178, 227, 0.45);
      transition: all 0.2s ease;
      display: inline-flex;
      align-items: center;
      gap: 12px;
    }}

    .btn-reto-continue:hover {{
      transform: translateY(-2px) scale(1.03);
      box-shadow: 0 14px 32px rgba(0, 178, 227, 0.6);
    }}

    .btn-reto-continue:focus {{
      outline: none;
    }}

    .btn-reto-continue:focus-visible {{
      outline: none;
      box-shadow: 0 0 0 4px rgba(0, 178, 227, 0.45), 0 10px 25px rgba(0, 178, 227, 0.45);
    }}

    /* CONFIRM SHUFFLE DIALOG */
    .confirm-dialog {{
      background: #ffffff;
      border-radius: 24px;
      max-width: 460px;
      width: 100%;
      padding: 30px 32px;
      box-shadow: 0 25px 60px rgba(0, 0, 0, 0.45);
      border: 3px solid var(--cyan-bright);
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
    }}

    .confirm-icon {{ font-size: 2.8rem; margin-bottom: 10px; }}
    .confirm-title {{ font-size: 1.45rem; font-weight: 800; color: var(--navy-main); margin-bottom: 8px; }}
    .confirm-desc {{ font-size: 0.95rem; color: #64748b; margin-bottom: 22px; line-height: 1.45; }}
    .confirm-btn-row {{ display: flex; gap: 12px; width: 100%; }}

    .btn-modal-cancel {{
      flex: 1;
      padding: 12px;
      border: 2px solid #cbd5e1;
      background: #f8fafc;
      color: #475569;
      font-weight: 700;
      border-radius: 12px;
      cursor: pointer;
      font-size: 1rem;
    }}

    .btn-modal-cancel:hover {{ background: #f1f5f9; }}

    .btn-modal-confirm {{
      flex: 1.2;
      padding: 12px;
      border: none;
      background: linear-gradient(135deg, var(--red-main) 0%, var(--red-dark) 100%);
      color: #ffffff;
      font-weight: 800;
      border-radius: 12px;
      cursor: pointer;
      font-size: 1rem;
      box-shadow: 0 6px 18px rgba(227, 30, 36, 0.35);
    }}

    /* =========================================
       3. FINAL VICTORY SCREEN
       ========================================= */
    #screen-victory {{ padding: 28px 18px; }}

    .victory-card {{
      background: rgba(255, 255, 255, 0.98);
      border-radius: 30px;
      padding: 38px 42px;
      max-width: 760px;
      width: 100%;
      box-shadow: 0 30px 80px rgba(0, 0, 0, 0.5);
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      border: 3.5px solid var(--amber);
    }}

    .victory-trophy {{ font-size: 4.2rem; margin-bottom: 8px; }}
    .victory-title {{ font-size: 2.45rem; font-weight: 900; color: var(--navy-main); margin-bottom: 8px; }}

    .winner-announcement {{
      font-size: 1.65rem;
      font-weight: 900;
      margin-bottom: 20px;
      padding: 10px 26px;
      border-radius: 50px;
      display: inline-block;
    }}

    .winner-announcement.winner-a {{
      color: #0077b6;
      background: var(--team-a-light);
      border: 2px solid var(--team-a);
    }}

    .winner-announcement.winner-b {{
      color: var(--red-dark);
      background: var(--team-b-light);
      border: 2px solid var(--team-b);
    }}

    .winner-announcement.winner-tie {{
      color: var(--navy-main);
      background: #f1f5f9;
      border: 2px solid var(--navy-main);
    }}

    .final-challenge-card {{
      margin-bottom: 24px;
      background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
      border: 3px dashed var(--amber-dark);
      border-radius: 20px;
      padding: 16px 28px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
      font-size: 1.42rem;
      font-weight: 900;
      color: #92400e;
      box-shadow: 0 6px 20px rgba(251, 133, 0, 0.22);
      animation: pulseChallenge 1.5s infinite alternate ease-in-out;
    }}

    @keyframes pulseChallenge {{
      from {{ transform: scale(1); }}
      to {{ transform: scale(1.025); box-shadow: 0 10px 28px rgba(251, 133, 0, 0.36); }}
    }}

    .final-scoreboards {{
      display: flex;
      gap: 20px;
      width: 100%;
      margin-bottom: 22px;
    }}

    .final-team-card {{
      flex: 1;
      padding: 20px;
      border-radius: 18px;
      display: flex;
      flex-direction: column;
      align-items: center;
      border: 2.5px solid transparent;
    }}

    .final-team-card.team-a {{ background: var(--team-a-light); border-color: var(--team-a); }}
    .final-team-card.team-b {{ background: var(--team-b-light); border-color: var(--team-b); }}

    .final-team-name {{ font-size: 1.15rem; font-weight: 800; margin-bottom: 6px; }}
    .final-team-points {{ font-size: 3.2rem; font-weight: 900; line-height: 1; margin-bottom: 4px; color: var(--navy-main); }}
    .final-team-sub {{ font-size: 0.85rem; color: #475569; font-weight: 600; }}
    .victory-total-note {{ font-size: 1.02rem; font-weight: 700; color: #475569; margin-bottom: 24px; }}

    /* =========================================
       RESPONSIVE DESIGN (TABLET & MOBILE READY)
       ========================================= */
    @media (max-width: 900px) {{
      .cards-grid {{
        grid-template-columns: repeat(4, 1fr);
        grid-template-rows: repeat(5, 1fr);
        gap: 10px;
      }}
      .rules-grid {{ grid-template-columns: repeat(2, 1fr); }}
      .hero-showcase-item.side-sm {{ display: none; }}
    }}

    @media (max-width: 650px) {{
      .screen {{ padding: 8px 8px; }}
      #screen-game {{ padding: 8px 8px 10px 8px; gap: 8px; }}

      /* 2-Row Clean Mobile HUD (Fits 320px-650px with zero overflow) */
      .game-dashboard {{
        display: grid;
        grid-template-columns: 1fr auto 1fr;
        grid-template-rows: auto auto;
        padding: 7px 10px;
        gap: 6px 8px;
        border-radius: 14px;
        margin-bottom: 0;
        width: 100%;
      }}

      #hud-team-a {{ grid-column: 1; grid-row: 1; justify-self: start; width: 100%; max-width: 138px; }}
      .dashboard-actions {{ grid-column: 2; grid-row: 1; justify-self: center; gap: 5px; }}
      #hud-team-b {{ grid-column: 3; grid-row: 1; justify-self: end; width: 100%; max-width: 138px; }}

      .team-badge {{
        padding: 4px 7px;
        gap: 6px;
        border-radius: 10px;
        border-width: 1.5px;
      }}

      .team-avatar {{
        width: 26px;
        height: 26px;
        font-size: 0.9rem;
        border-radius: 7px;
        flex-shrink: 0;
      }}

      .team-name {{ font-size: 0.58rem; }}
      .team-score {{ font-size: 1.05rem; }}
      .turn-tag {{ font-size: 0.48rem; padding: 1px 4px; margin-top: 1px; }}

      .center-timer-hub {{
        grid-column: 1 / -1;
        grid-row: 2;
        max-width: 100%;
        width: 100%;
        padding: 0;
      }}

      .timer-action-msg {{
        font-size: 0.72rem;
        margin-bottom: 2px;
      }}

      .timer-bar-wrap {{ height: 7px; }}
      .timer-footer {{ font-size: 0.62rem; margin-top: 2px; }}

      .btn-hud-sound {{
        width: 32px;
        height: 32px;
        font-size: 0.9rem;
        border-radius: 9px;
      }}

      .btn-shuffle {{
        padding: 6px 9px;
        font-size: 0.82rem;
        border-radius: 9px;
        height: 32px;
      }}
      .btn-shuffle span:last-child {{
        display: none;
      }}

      /* 4 COLUMNS x 5 ROWS: All 20 cards fit cleanly on portrait phones */
      .cards-grid {{
        grid-template-columns: repeat(4, 1fr);
        grid-template-rows: repeat(5, 1fr);
        gap: 6px;
        width: 100%;
        height: 100%;
        max-height: calc(100vh - 108px);
        max-height: calc(100dvh - 108px);
        min-height: 0;
      }}

      .card-inner,
      .card-face {{
        border-radius: 10px;
      }}

      .card-back {{
        border-width: 2.5px;
        padding: 3px;
      }}

      .card-back-pattern {{
        top: 3px;
        left: 3px;
        right: 3px;
        bottom: 3px;
        border-radius: 6px;
      }}

      .card-back-emblem {{
        width: 32px;
        height: 32px;
      }}

      .card-back-text {{
        font-size: 0.50rem;
        letter-spacing: 0.2px;
        margin-top: 2px;
      }}

      .card-front {{
        border-width: 2px;
        padding: 3px;
      }}

      .card-wrap.matched-team-a .card-front,
      .card-wrap.matched-team-b .card-front {{
        border-width: 3px;
      }}

      .match-owner-seal {{
        width: 17px;
        height: 17px;
        top: 3px;
        right: 3px;
        border-width: 1.5px;
      }}

      /* Start Screen Mobile */
      #screen-start {{
        padding: 12px 10px;
      }}

      .hero-card {{
        padding: 18px 12px 20px 12px;
        max-height: 98vh;
        max-height: 98dvh;
        overflow-y: auto;
        border-radius: 22px;
        width: 100%;
      }}

      .game-badge {{
        font-size: 0.68rem;
        padding: 5px 12px;
        max-width: 100%;
        flex-wrap: wrap;
        justify-content: center;
      }}
      .hero-title {{ font-size: 1.85rem; }}
      .hero-subtitle {{ font-size: 0.84rem; margin-bottom: 10px; padding: 0 4px; }}

      .hero-art-container {{
        height: 112px;
        margin-bottom: 12px;
        padding: 6px 8px;
        gap: 8px;
        justify-content: center;
      }}

      .hero-showcase-item {{
        padding: 5px;
        border-radius: 13px;
      }}

      .hero-showcase-item.side-md {{ width: 72px; height: 72px; }}
      .hero-showcase-item.center-lg {{ width: 92px; height: 92px; }}

      .rules-grid {{
        grid-template-columns: repeat(2, 1fr);
        gap: 8px;
        margin-bottom: 14px;
      }}

      .rule-box {{ padding: 9px 7px; border-radius: 12px; min-width: 0; }}
      .rule-icon {{ font-size: 1.25rem; margin-bottom: 3px; }}
      .rule-title {{ font-size: 0.78rem; }}
      .rule-desc {{ font-size: 0.66rem; word-break: break-word; }}

      .btn-primary {{ padding: 13px 32px; font-size: 1.05rem; max-width: 100%; }}

      /* Modals Mobile */
      .reto-dialog {{ padding: 36px 20px 28px 20px; max-width: 92vw; }}
      .reto-star-badge {{ width: 74px; height: 74px; font-size: 2.3rem; margin-top: -72px; margin-bottom: 16px; }}
      .reto-header-title {{ font-size: clamp(2rem, 9.5vw, 3rem); margin-bottom: 22px; }}
      .btn-reto-continue {{ padding: 13px 36px; font-size: 1.1rem; }}

      /* Victory Screen Mobile */
      .victory-card {{ padding: 24px 16px; max-width: 94vw; }}
      .victory-title {{ font-size: 1.7rem; }}
      .winner-announcement {{ font-size: 1.05rem; padding: 8px 14px; }}
      .final-challenge-card {{ font-size: 0.95rem; padding: 12px 14px; }}
      .final-scoreboards {{ gap: 10px; margin-bottom: 16px; }}
      .final-team-card {{ padding: 12px 8px; }}
      .final-team-points {{ font-size: 2.2rem; }}
    }}

    /* Landscape mode for smartphones */
    @media (max-height: 520px) and (orientation: landscape) {{
      .screen {{ padding: 4px 10px; }}
      #screen-game {{ padding: 4px 10px 6px 10px; gap: 6px; }}
      .game-dashboard {{ min-height: 40px; padding: 3px 10px; margin-bottom: 0; gap: 10px; }}
      .team-badge {{ padding: 2px 8px; gap: 6px; }}
      .team-avatar {{ width: 26px; height: 26px; font-size: 0.95rem; border-radius: 7px; }}
      .team-name {{ font-size: 0.65rem; }}
      .team-score {{ font-size: 1.05rem; }}
      .turn-tag {{ display: none !important; }}
      .timer-action-msg {{ font-size: 0.72rem; margin-bottom: 2px; }}
      .timer-bar-wrap {{ height: 7px; }}
      .timer-footer {{ font-size: 0.64rem; }}
      .btn-hud-sound {{ width: 32px; height: 32px; font-size: 0.9rem; }}
      .btn-shuffle {{ padding: 5px 10px; font-size: 0.76rem; }}
      .cards-grid {{
        grid-template-columns: repeat(5, 1fr);
        grid-template-rows: repeat(4, 1fr);
        gap: 6px;
        min-height: 0;
        height: 100%;
        max-height: calc(100vh - 60px);
        max-height: calc(100dvh - 60px);
      }}
      .card-front {{ padding: 2px; border-width: 2px; border-radius: 10px; }}
      .card-back {{ padding: 3px; border-width: 2px; border-radius: 10px; }}
      .card-inner, .card-face {{ border-radius: 10px; }}
      .card-back-text {{ display: none; }}
      .card-back-emblem {{ width: 28px; height: 28px; }}
      .match-owner-seal {{ width: 16px; height: 16px; top: 3px; right: 3px; }}
      .hero-card {{ padding: 12px 20px; }}
      .hero-art-container {{ display: none; }}
      .rules-grid {{ grid-template-columns: repeat(4, 1fr); gap: 6px; margin-bottom: 10px; }}
    }}
  </style>
</head>
<body>
  <div class="bg-network"></div>
  <div class="bg-glow-top"></div>
  <canvas id="confetti-canvas"></canvas>

  <!-- Sound Toggle (Start & Victory screens) -->
  <div class="top-controls">
    <button class="icon-btn" id="btn-toggle-sound" title="Activar/Silenciar Sonido" aria-label="Sonido">
      <span class="sound-icon-glyph">🔊</span>
    </button>
  </div>

  <!-- =========================================
       SCREEN 1: START SCREEN (20 BARAJAS / 10 PAREJAS)
       ========================================= -->
  <section class="screen active" id="screen-start">
    <div class="hero-card">
      <div class="game-badge">
        <span>⚡ Teoría Administrativa</span>
        <span class="badge-dot">•</span>
        <span>20 Barajas Visuales</span>
      </div>
      <h1 class="hero-title">Misión <span>Dirección</span></h1>
      <p class="hero-subtitle">Conecta conceptos. Dirige tu equipo. Supera el reto.</p>

      <!-- Hero Showcase styled directly from the 10 visual illustration cards -->
      <div class="hero-art-container">
        <svg class="hero-spark-decor" viewBox="0 0 780 190" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
          <!-- Connecting Strategy Arcs -->
          <path d="M 90 95 Q 240 25 390 95 Q 540 165 690 95" fill="none" stroke="rgba(0, 178, 227, 0.35)" stroke-width="3" stroke-dasharray="7,7"/>
          <path d="M 90 95 Q 240 165 390 95 Q 540 25 690 95" fill="none" stroke="rgba(227, 30, 36, 0.28)" stroke-width="3" stroke-dasharray="7,7"/>
          <!-- Signature 3-dash Cyan & Navy Comic Sparks -->
          <g stroke="#00b2e3" stroke-width="3.5" stroke-linecap="round">
            <line x1="335" y1="22" x2="345" y2="34"/>
            <line x1="390" y1="12" x2="390" y2="26"/>
            <line x1="445" y1="22" x2="435" y2="34"/>
          </g>
        </svg>

        <div class="hero-showcase-item side-sm">
          <img id="hero-img-0" src="" alt="" draggable="false" />
        </div>
        <div class="hero-showcase-item side-md">
          <img id="hero-img-1" src="" alt="" draggable="false" />
        </div>
        <div class="hero-showcase-item center-lg">
          <img id="hero-img-2" src="" alt="" draggable="false" />
        </div>
        <div class="hero-showcase-item side-md">
          <img id="hero-img-3" src="" alt="" draggable="false" />
        </div>
        <div class="hero-showcase-item side-sm">
          <img id="hero-img-4" src="" alt="" draggable="false" />
        </div>
      </div>

      <!-- Quick Rules Summary (4 boxes) -->
      <div class="rules-grid">
        <div class="rule-box">
          <div class="rule-icon">🎴</div>
          <div class="rule-title">20 Barajas</div>
          <div class="rule-desc">10 parejas idénticas con ilustraciones puras, sin textos en las cartas.</div>
        </div>
        <div class="rule-box">
          <div class="rule-icon">⏱️</div>
          <div class="rule-title">10s y 5s</div>
          <div class="rule-desc">10 segundos para la primera carta y 5 segundos para su pareja.</div>
        </div>
        <div class="rule-box">
          <div class="rule-icon">🏆</div>
          <div class="rule-title">Momento Reto</div>
          <div class="rule-desc">Cada pareja encontrada suma 1 punto y activa el reto presencial.</div>
        </div>
        <div class="rule-box">
          <div class="rule-icon">🔥</div>
          <div class="rule-title">Equipo A vs B</div>
          <div class="rule-desc">Quien acierta conserva turno. Al final, el ganador reta al perdedor.</div>
        </div>
      </div>

      <button class="btn-primary" id="btn-start-game">
        <span>Comenzar partida</span>
        <span>➔</span>
      </button>
    </div>
  </section>

  <!-- =========================================
       SCREEN 2: GAME BOARD SCREEN
       ========================================= -->
  <section class="screen" id="screen-game">
    <!-- Top HUD Dashboard -->
    <header class="game-dashboard">
      <!-- Team A Scoreboard (Cyan) -->
      <div class="team-badge" id="hud-team-a">
        <div class="team-avatar team-a-avatar">A</div>
        <div class="team-info">
          <span class="team-name">Equipo A</span>
          <span class="team-score" id="score-team-a">0</span>
          <span class="turn-tag">En Turno</span>
        </div>
      </div>

      <!-- Center Countdown & Status -->
      <div class="center-timer-hub">
        <div class="timer-action-msg" id="timer-instruction">
          <span id="timer-action-icon">⏳</span>
          <span id="timer-action-text">Abre tu primera carta — 10 s</span>
        </div>
        <div class="timer-bar-wrap">
          <div class="timer-bar-fill" id="timer-bar-fill"></div>
        </div>
        <div class="timer-footer">
          <span id="timer-sec-count">10.0 s</span>
          <span id="hud-progress-pairs">Parejas: 0 / 10</span>
        </div>
      </div>

      <!-- Team B Scoreboard (Red) -->
      <div class="team-badge" id="hud-team-b">
        <div class="team-avatar team-b-avatar">B</div>
        <div class="team-info">
          <span class="team-name">Equipo B</span>
          <span class="team-score" id="score-team-b">0</span>
          <span class="turn-tag">En Turno</span>
        </div>
      </div>

      <!-- Actions -->
      <div class="dashboard-actions">
        <button class="btn-hud-sound" id="btn-game-sound" title="Activar/Silenciar Sonido" aria-label="Sonido">
          <span class="sound-icon-glyph">🔊</span>
        </button>
        <button class="btn-shuffle" id="btn-shuffle-board" title="Barajear e iniciar nueva partida">
          <span>🔀</span>
          <span>Barajear</span>
        </button>
      </div>
    </header>

    <!-- Floating status toast notification -->
    <div class="game-toast" id="game-toast">
      <span id="toast-icon">ℹ️</span>
      <span id="toast-text">Mensaje</span>
    </div>

    <!-- 20 Cards Grid Container (5 columns x 4 rows) -->
    <main class="board-container">
      <div class="cards-grid" id="cards-grid" role="region" aria-label="Tablero de 20 cartas"></div>

      <!-- Animated Shuffle Overlay -->
      <div class="shuffle-overlay" id="shuffle-overlay">
        <div class="shuffle-stage">
          <div class="shuffle-card-ghost g1"></div>
          <div class="shuffle-card-ghost g2"></div>
          <div class="shuffle-card-ghost g3"></div>
        </div>
        <div class="shuffle-text">Barajeando las 20 cartas…</div>
      </div>
    </main>
  </section>

  <!-- =========================================
       MODAL 1: MOMENTO RETO (ONLY "MOMENTO RETO" EN GRANDE)
       ========================================= -->
  <div class="modal-backdrop" id="modal-reto" role="dialog" aria-modal="true" aria-labelledby="reto-title">
    <div class="reto-dialog">
      <div class="reto-star-badge">🏆</div>
      <h2 class="reto-header-title" id="reto-title">MOMENTO RETO</h2>

      <button class="btn-reto-continue" id="btn-reto-continue">
        <span>Continuar partida</span>
        <span>➔</span>
      </button>
    </div>
  </div>

  <!-- =========================================
       MODAL 2: CONFIRM SHUFFLE / RESTART
       ========================================= -->
  <div class="modal-backdrop" id="modal-confirm-shuffle" role="dialog" aria-modal="true">
    <div class="confirm-dialog">
      <div class="confirm-icon">🔀</div>
      <h3 class="confirm-title">¿Barajear e iniciar una nueva partida?</h3>
      <p class="confirm-desc">Se reiniciarán los puntos y las 10 parejas de barajas.</p>
      <div class="confirm-btn-row">
        <button class="btn-modal-cancel" id="btn-cancel-shuffle">Cancelar</button>
        <button class="btn-modal-confirm" id="btn-confirm-shuffle">Barajear y reiniciar</button>
      </div>
    </div>
  </div>

  <!-- =========================================
       SCREEN 3: FINAL VICTORY SCREEN
       ========================================= -->
  <section class="screen" id="screen-victory">
    <div class="victory-card">
      <div class="victory-trophy">🏆</div>
      <h2 class="victory-title">¡Partida completada!</h2>
      <div class="winner-announcement" id="winner-announcement">¡El Equipo A gana Misión Dirección!</div>

      <div class="final-challenge-card" id="final-challenge-card">
        <span style="font-size: 1.8rem;">🔥</span>
        <span id="final-challenge-text">¡El Equipo A pondrá un reto al Equipo B!</span>
      </div>

      <div class="final-scoreboards">
        <div class="final-team-card team-a">
          <div class="final-team-name" style="color: #0077b6;">Equipo A</div>
          <div class="final-team-points" id="final-score-a">0</div>
          <div class="final-team-sub">parejas encontradas</div>
        </div>
        <div class="final-team-card team-b">
          <div class="final-team-name" style="color: #c8102e;">Equipo B</div>
          <div class="final-team-points" id="final-score-b">0</div>
          <div class="final-team-sub">parejas encontradas</div>
        </div>
      </div>

      <p class="victory-total-note">Total: 10 parejas encontradas</p>

      <button class="btn-primary" id="btn-play-again">
        <span>Jugar de nuevo</span>
        <span>🔄</span>
      </button>
    </div>
  </section>

  <!-- =========================================
       SCRIPTS: GAME ENGINE & CUSTOM ART DECK
       ========================================= -->
  <script>
    /* =========================================================
       1. DATA SPECIFICATION: 10 VISUAL PAIRS (20 CARDS TOTAL)
       ========================================================= */
    const CONCEPTS_DATA_10 = {concepts_json};

    /* Card Back SVG Emblem (Deep Navy + Cyan Ribbon/Ring + Crimson Star Medal + Sparks) */
    const CARD_BACK_EMBLEM_SVG = `
      <svg viewBox="0 0 80 80" class="card-back-emblem" xmlns="http://www.w3.org/2000/svg">
        <circle cx="40" cy="40" r="36" fill="none" stroke="rgba(0,180,230,0.45)" stroke-width="2" stroke-dasharray="4,4"/>
        <circle cx="40" cy="40" r="30" fill="#071930" stroke="#00b2e3" stroke-width="2.5"/>
        <!-- Cyan top ribbon -->
        <polygon points="29,12 51,12 45,30 35,30" fill="#00b2e3"/>
        <polygon points="35,12 45,12 42,30 38,30" fill="#071930"/>
        <!-- Gold ring clasp -->
        <circle cx="40" cy="30" r="5" fill="none" stroke="#ffb703" stroke-width="2.5"/>
        <!-- Crimson Star -->
        <polygon points="40,32 43.8,41.5 54,42.2 46.2,48.8 48.8,59 40,53.2 31.2,59 33.8,48.8 26,42.2 36.2,41.5" fill="#e31e24"/>
        <!-- Signature Cyan Sparks -->
        <line x1="16" y1="28" x2="23" y2="33" stroke="#00b2e3" stroke-width="2.5" stroke-linecap="round"/>
        <line x1="14" y1="38" x2="21" y2="39" stroke="#00b2e3" stroke-width="2.5" stroke-linecap="round"/>
        <line x1="64" y1="28" x2="57" y2="33" stroke="#00b2e3" stroke-width="2.5" stroke-linecap="round"/>
        <line x1="66" y1="38" x2="59" y2="39" stroke="#00b2e3" stroke-width="2.5" stroke-linecap="round"/>
      </svg>
    `;

    /* Non-text white checkmark SVG icon for matched cards */
    const CHECKMARK_SVG = `
      <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" xmlns="http://www.w3.org/2000/svg">
        <polyline points="20 6 9 17 4 12"></polyline>
      </svg>
    `;

    /* =========================================================
       2. SYNTHESIZED WEB AUDIO API SYSTEM
       ========================================================= */
    class SoundEngine {{
      constructor() {{
        this.ctx = null;
        this.muted = false;
      }}

      init() {{
        if (!this.ctx) {{
          try {{
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            this.ctx = new AudioCtx();
          }} catch (e) {{}}
        }}
        if (this.ctx && this.ctx.state === 'suspended') {{
          this.ctx.resume();
        }}
      }}

      playFlip() {{
        if (this.muted) return;
        this.init();
        if (!this.ctx) return;
        try {{
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = 'sine';
          osc.frequency.setValueAtTime(440, this.ctx.currentTime);
          osc.frequency.exponentialRampToValueAtTime(880, this.ctx.currentTime + 0.08);
          gain.gain.setValueAtTime(0.12, this.ctx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.01, this.ctx.currentTime + 0.08);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start();
          osc.stop(this.ctx.currentTime + 0.09);
        }} catch (e) {{}}
      }}

      playMatch() {{
        if (this.muted) return;
        this.init();
        if (!this.ctx) return;
        try {{
          const now = this.ctx.currentTime;
          [523.25, 659.25, 783.99, 1046.50].forEach((freq, i) => {{
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            osc.type = 'triangle';
            osc.frequency.value = freq;
            gain.gain.setValueAtTime(0, now + i * 0.07);
            gain.gain.linearRampToValueAtTime(0.2, now + i * 0.07 + 0.03);
            gain.gain.exponentialRampToValueAtTime(0.001, now + i * 0.07 + 0.35);
            osc.connect(gain);
            gain.connect(this.ctx.destination);
            osc.start(now + i * 0.07);
            osc.stop(now + i * 0.07 + 0.36);
          }});
        }} catch (e) {{}}
      }}

      playMismatch() {{
        if (this.muted) return;
        this.init();
        if (!this.ctx) return;
        try {{
          const now = this.ctx.currentTime;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = 'sawtooth';
          osc.frequency.setValueAtTime(260, now);
          osc.frequency.linearRampToValueAtTime(180, now + 0.22);
          gain.gain.setValueAtTime(0.15, now);
          gain.gain.exponentialRampToValueAtTime(0.01, now + 0.22);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start();
          osc.stop(now + 0.23);
        }} catch (e) {{}}
      }}

      playTick() {{
        if (this.muted) return;
        this.init();
        if (!this.ctx) return;
        try {{
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = 'sine';
          osc.frequency.value = 800;
          gain.gain.setValueAtTime(0.1, this.ctx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + 0.04);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start();
          osc.stop(this.ctx.currentTime + 0.05);
        }} catch (e) {{}}
      }}

      playTimeout() {{
        if (this.muted) return;
        this.init();
        if (!this.ctx) return;
        try {{
          const now = this.ctx.currentTime;
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = 'square';
          osc.frequency.setValueAtTime(220, now);
          osc.frequency.setValueAtTime(160, now + 0.15);
          gain.gain.setValueAtTime(0.16, now);
          gain.gain.exponentialRampToValueAtTime(0.01, now + 0.35);
          osc.connect(gain);
          gain.connect(this.ctx.destination);
          osc.start();
          osc.stop(now + 0.36);
        }} catch (e) {{}}
      }}

      playVictory() {{
        if (this.muted) return;
        this.init();
        if (!this.ctx) return;
        try {{
          const notes = [
            {{ f: 523.25, d: 0.15 }},
            {{ f: 659.25, d: 0.15 }},
            {{ f: 783.99, d: 0.15 }},
            {{ f: 1046.50, d: 0.45 }}
          ];
          let cur = this.ctx.currentTime;
          notes.forEach(n => {{
            const osc = this.ctx.createOscillator();
            const gain = this.ctx.createGain();
            osc.type = 'triangle';
            osc.frequency.value = n.f;
            gain.gain.setValueAtTime(0.25, cur);
            gain.gain.exponentialRampToValueAtTime(0.001, cur + n.d);
            osc.connect(gain);
            gain.connect(this.ctx.destination);
            osc.start(cur);
            osc.stop(cur + n.d);
            cur += n.d;
          }});
        }} catch (e) {{}}
      }}
    }}

    const sound = new SoundEngine();

    /* =========================================================
       3. CONFETTI & PARTICLES ENGINE (BRAND PALETTE)
       ========================================================= */
    const canvas = document.getElementById('confetti-canvas');
    const ctx = canvas.getContext('2d');
    let particles = [];
    let animationFrame = null;

    function resizeCanvas() {{
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    }}
    window.addEventListener('resize', resizeCanvas);
    resizeCanvas();

    function spawnConfetti(count = 60) {{
      const colors = ['#00b2e3', '#e31e24', '#ffb703', '#ffffff', '#38bdf8', '#0b2545'];
      for (let i = 0; i < count; i++) {{
        particles.push({{
          x: canvas.width / 2 + (Math.random() - 0.5) * 350,
          y: canvas.height / 3 + (Math.random() - 0.5) * 120,
          w: Math.random() * 11 + 6,
          h: Math.random() * 8 + 4,
          color: colors[Math.floor(Math.random() * colors.length)],
          vx: (Math.random() - 0.5) * 14,
          vy: Math.random() * -12 - 4,
          rot: Math.random() * 360,
          rotSpeed: (Math.random() - 0.5) * 12,
          opacity: 1,
          decay: Math.random() * 0.015 + 0.008
        }});
      }}
      if (!animationFrame) runParticles();
    }}

    function runParticles() {{
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      for (let i = particles.length - 1; i >= 0; i--) {{
        const p = particles[i];
        p.x += p.vx;
        p.y += p.vy;
        p.vy += 0.35;
        p.rot += p.rotSpeed;
        p.opacity -= p.decay;

        if (p.opacity <= 0 || p.y > canvas.height) {{
          particles.splice(i, 1);
          continue;
        }}

        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate((p.rot * Math.PI) / 180);
        ctx.fillStyle = p.color;
        ctx.globalAlpha = p.opacity;
        ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
        ctx.restore();
      }}

      if (particles.length > 0) {{
        animationFrame = requestAnimationFrame(runParticles);
      }} else {{
        animationFrame = null;
      }}
    }}

    /* =========================================================
       4. GAME STATE (20 CARDS = 10 VISUAL PAIRS)
       ========================================================= */
    const TOTAL_PAIRS = 10;
    const State = {{
      PHASE: 'INIT',
      currentTeam: 'A',
      scoreA: 0,
      scoreB: 0,
      pairsFound: 0,
      cards: [],
      firstPick: null,
      secondPick: null,
      timerTotal: 10,
      timerRemaining: 10,
      timerStartTimestamp: null,
      timerAnimationId: null,
      lastTickSec: -1,
      isPausedForModal: false
    }};

    /* Synchronized Sound Toggle Buttons */
    function toggleSoundMute() {{
      sound.muted = !sound.muted;
      const glyph = sound.muted ? '🔇' : '🔊';
      document.querySelectorAll('.sound-icon-glyph').forEach(el => {{
        el.textContent = glyph;
      }});
    }}

    document.getElementById('btn-toggle-sound').addEventListener('click', toggleSoundMute);
    document.getElementById('btn-game-sound').addEventListener('click', toggleSoundMute);

    /* Screens */
    const screenStart = document.getElementById('screen-start');
    const screenGame = document.getElementById('screen-game');
    const screenVictory = document.getElementById('screen-victory');

    function showScreen(name) {{
      screenStart.classList.remove('active');
      screenGame.classList.remove('active');
      screenVictory.classList.remove('active');
      document.body.classList.toggle('in-game', name === 'game');
      if (name === 'start') screenStart.classList.add('active');
      if (name === 'game') screenGame.classList.add('active');
      if (name === 'victory') screenVictory.classList.add('active');
    }}

    /* UI Elements */
    const cardsGrid = document.getElementById('cards-grid');
    const scoreTeamA = document.getElementById('score-team-a');
    const scoreTeamB = document.getElementById('score-team-b');
    const hudTeamA = document.getElementById('hud-team-a');
    const hudTeamB = document.getElementById('hud-team-b');
    const timerActionText = document.getElementById('timer-action-text');
    const timerBarFill = document.getElementById('timer-bar-fill');
    const timerSecCount = document.getElementById('timer-sec-count');
    const hudProgressPairs = document.getElementById('hud-progress-pairs');
    const shuffleOverlay = document.getElementById('shuffle-overlay');
    const gameToast = document.getElementById('game-toast');
    const toastText = document.getElementById('toast-text');

    /* Toast Notification */
    let toastTimeout = null;
    function showToast(msg, duration = 1800) {{
      toastText.textContent = msg;
      gameToast.classList.add('show');
      if (toastTimeout) clearTimeout(toastTimeout);
      toastTimeout = setTimeout(() => {{
        gameToast.classList.remove('show');
      }}, duration);
    }}

    /* Build 20 Cards (10 Identical Visual Pairs) */
    function buildDeck20() {{
      const deck = [];
      CONCEPTS_DATA_10.forEach((item) => {{
        for (let copy = 1; copy <= 2; copy++) {{
          deck.push({{
            uid: `${{item.id}}-${{copy}}`,
            pairId: item.id,
            imgSrc: item.imgSrc,
            isFlipped: false,
            isMatched: false,
            owner: null,
            domElement: null
          }});
        }}
      }});
      return deck;
    }}

    function shuffleArray(array) {{
      const arr = [...array];
      for (let i = arr.length - 1; i > 0; i--) {{
        const j = Math.floor(Math.random() * (i + 1));
        [arr[i], arr[j]] = [arr[j], arr[i]];
      }}
      return arr;
    }}

    function updateHUD() {{
      scoreTeamA.textContent = State.scoreA;
      scoreTeamB.textContent = State.scoreB;
      hudProgressPairs.textContent = `Parejas: ${{State.pairsFound}} / ${{TOTAL_PAIRS}}`;

      if (State.currentTeam === 'A') {{
        hudTeamA.classList.add('team-a-active');
        hudTeamB.classList.remove('team-b-active');
      }} else {{
        hudTeamB.classList.add('team-b-active');
        hudTeamA.classList.remove('team-a-active');
      }}
    }}

    /* Render 20 Cards into DOM Grid: PURE IMAGE ON FRONT, ZERO TEXT */
    function renderBoardDOM() {{
      cardsGrid.innerHTML = '';
      State.cards.forEach((card, index) => {{
        const wrap = document.createElement('div');
        wrap.className = 'card-wrap';
        wrap.setAttribute('tabindex', '0');
        wrap.setAttribute('role', 'button');
        wrap.setAttribute('aria-label', `Baraja número ${{index + 1}}`);

        wrap.innerHTML = `
          <div class="card-inner">
            <div class="card-face card-back">
              <div class="card-back-pattern"></div>
              ${{CARD_BACK_EMBLEM_SVG}}
              <div class="card-back-text">Misión Dirección</div>
            </div>
            <div class="card-face card-front">
              <div class="card-illustration-wrap">
                <img src="${{card.imgSrc}}" class="card-illustration-img" alt="" draggable="false" decoding="sync" />
              </div>
            </div>
          </div>
        `;

        wrap.addEventListener('click', () => handleCardSelection(card));
        wrap.addEventListener('keydown', (e) => {{
          if (e.key === 'Enter' || e.key === ' ') {{
            e.preventDefault();
            handleCardSelection(card);
          }}
        }});

        card.domElement = wrap;
        cardsGrid.appendChild(wrap);
      }});
    }}

    /* High Precision Timer with RequestAnimationFrame */
    function runTimerLoop() {{
      function tick(now) {{
        if (State.isPausedForModal) {{
          State.timerAnimationId = requestAnimationFrame(tick);
          return;
        }}

        const elapsed = (now - State.timerStartTimestamp) / 1000;
        State.timerRemaining = Math.max(0, State.timerTotal - elapsed);

        const pct = (State.timerRemaining / State.timerTotal) * 100;
        timerBarFill.style.width = `${{pct}}%`;
        timerSecCount.textContent = `${{State.timerRemaining.toFixed(1)}} s`;

        if (State.timerRemaining <= 3.0) {{
          timerBarFill.classList.add('urgent');
          const wholeSec = Math.ceil(State.timerRemaining);
          if (wholeSec !== State.lastTickSec && wholeSec > 0) {{
            State.lastTickSec = wholeSec;
            sound.playTick();
          }}
        }}

        if (State.timerRemaining <= 0) {{
          stopTimer();
          handleTimeout();
        }} else {{
          State.timerAnimationId = requestAnimationFrame(tick);
        }}
      }}

      State.timerAnimationId = requestAnimationFrame(tick);
    }}

    function startTimer(seconds, phaseLabel) {{
      stopTimer();
      State.timerTotal = seconds;
      State.timerRemaining = seconds;
      State.timerStartTimestamp = performance.now();
      State.lastTickSec = Math.ceil(seconds);

      timerActionText.textContent = `${{phaseLabel}} — ${{seconds}} s`;
      timerSecCount.textContent = `${{seconds.toFixed(1)}} s`;
      timerBarFill.style.width = '100%';
      timerBarFill.classList.remove('urgent');

      runTimerLoop();
    }}

    function stopTimer() {{
      if (State.timerAnimationId) {{
        cancelAnimationFrame(State.timerAnimationId);
        State.timerAnimationId = null;
      }}
    }}

    function pauseTimer() {{
      stopTimer();
    }}

    function resumeTimer() {{
      if (State.timerRemaining > 0) {{
        State.timerStartTimestamp = performance.now() - (State.timerTotal - State.timerRemaining) * 1000;
        runTimerLoop();
      }}
    }}

    function handleTimeout() {{
      sound.playTimeout();
      const nextTeam = State.currentTeam === 'A' ? 'B' : 'A';

      if (State.PHASE === 'PICK_1') {{
        showToast(`Tiempo agotado. Turno del Equipo ${{nextTeam}}`);
        switchTurn(nextTeam);
      }} else if (State.PHASE === 'PICK_2') {{
        showToast(`Tiempo agotado. Turno del Equipo ${{nextTeam}}`);
        if (State.firstPick) {{
          State.firstPick.isFlipped = false;
          State.firstPick.domElement.classList.remove('flipped');
          State.firstPick = null;
        }}
        switchTurn(nextTeam);
      }}
    }}

    function switchTurn(team) {{
      State.currentTeam = team;
      updateHUD();
      State.firstPick = null;
      State.secondPick = null;
      State.PHASE = 'PICK_1';
      startTimer(10, "Abre tu primera carta");
    }}

    /* Handle Card Selection with Guaranteed Flip Visuals */
    function handleCardSelection(card) {{
      if (card.isMatched || card.isFlipped) return;
      if (State.PHASE !== 'PICK_1' && State.PHASE !== 'PICK_2') return;
      if (State.timerRemaining <= 0) return;

      if (State.PHASE === 'PICK_1') {{
        stopTimer();
        State.PHASE = 'FLIPPING_1';
        card.isFlipped = true;
        card.domElement.classList.add('flipped');
        sound.playFlip();
        State.firstPick = card;

        setTimeout(() => {{
          if (State.PHASE === 'FLIPPING_1') {{
            State.PHASE = 'PICK_2';
            startTimer(5, "Encuentra su pareja");
          }}
        }}, 260);

      }} else if (State.PHASE === 'PICK_2') {{
        stopTimer();
        State.PHASE = 'COMPARING';
        card.isFlipped = true;
        card.domElement.classList.add('flipped');
        sound.playFlip();
        State.secondPick = card;

        setTimeout(() => {{
          checkPairMatch();
        }}, 320);
      }}
    }}

    function checkPairMatch() {{
      const card1 = State.firstPick;
      const card2 = State.secondPick;
      if (!card1 || !card2) return;

      if (card1.pairId === card2.pairId) {{
        sound.playMatch();
        spawnConfetti(50);

        card1.isMatched = true;
        card2.isMatched = true;
        card1.owner = State.currentTeam;
        card2.owner = State.currentTeam;

        const ownerClass = State.currentTeam === 'A' ? 'matched-team-a' : 'matched-team-b';
        card1.domElement.classList.add('matched', ownerClass);
        card2.domElement.classList.add('matched', ownerClass);

        const seal1 = document.createElement('div');
        seal1.className = 'match-owner-seal';
        seal1.innerHTML = CHECKMARK_SVG;
        card1.domElement.querySelector('.card-front').appendChild(seal1);

        const seal2 = document.createElement('div');
        seal2.className = 'match-owner-seal';
        seal2.innerHTML = CHECKMARK_SVG;
        card2.domElement.querySelector('.card-front').appendChild(seal2);

        if (State.currentTeam === 'A') {{
          State.scoreA += 1;
        }} else {{
          State.scoreB += 1;
        }}
        State.pairsFound += 1;
        updateHUD();

        State.firstPick = null;
        State.secondPick = null;

        openRetoModal();

      }} else {{
        sound.playMismatch();
        showToast("No coinciden. Observa y recuerda.", 1300);

        setTimeout(() => {{
          card1.isFlipped = false;
          card2.isFlipped = false;
          card1.domElement.classList.remove('flipped');
          card2.domElement.classList.remove('flipped');

          const nextTeam = State.currentTeam === 'A' ? 'B' : 'A';
          switchTurn(nextTeam);
        }}, 1300);
      }}
    }}

    /* =========================================================
       5. MOMENTO RETO MODAL (STRICTLY ONLY "MOMENTO RETO")
       ========================================================= */
    const modalReto = document.getElementById('modal-reto');
    const btnRetoContinue = document.getElementById('btn-reto-continue');

    function openRetoModal() {{
      State.PHASE = 'RETO';
      stopTimer();
      document.getElementById('btn-shuffle-board').disabled = true;

      modalReto.classList.add('active');
      btnRetoContinue.focus();
    }}

    btnRetoContinue.addEventListener('click', () => {{
      modalReto.classList.remove('active');
      document.getElementById('btn-shuffle-board').disabled = false;

      if (State.pairsFound === TOTAL_PAIRS) {{
        showVictoryScreen();
      }} else {{
        State.PHASE = 'PICK_1';
        startTimer(10, "Abre tu primera carta");
      }}
    }});

    /* =========================================================
       6. SHUFFLE & RESTART SYSTEM
       ========================================================= */
    const btnShuffleBoard = document.getElementById('btn-shuffle-board');
    const modalConfirmShuffle = document.getElementById('modal-confirm-shuffle');
    const btnCancelShuffle = document.getElementById('btn-cancel-shuffle');
    const btnConfirmShuffle = document.getElementById('btn-confirm-shuffle');

    btnShuffleBoard.addEventListener('click', () => {{
      if (State.PHASE !== 'PICK_1' && State.PHASE !== 'PICK_2') return;
      State.isPausedForModal = true;
      pauseTimer();
      modalConfirmShuffle.classList.add('active');
    }});

    btnCancelShuffle.addEventListener('click', () => {{
      modalConfirmShuffle.classList.remove('active');
      State.isPausedForModal = false;
      resumeTimer();
    }});

    btnConfirmShuffle.addEventListener('click', () => {{
      modalConfirmShuffle.classList.remove('active');
      State.isPausedForModal = false;
      startNewGame();
    }});

    /* Start New Game: 20 cards (10 visual pairs) */
    function startNewGame() {{
      canvas.style.zIndex = '1000';
      stopTimer();
      State.scoreA = 0;
      State.scoreB = 0;
      State.pairsFound = 0;
      State.currentTeam = 'A';
      State.firstPick = null;
      State.secondPick = null;
      updateHUD();

      showScreen('game');
      document.getElementById('btn-shuffle-board').disabled = true;

      State.cards = shuffleArray(buildDeck20());
      renderBoardDOM();

      State.PHASE = 'SHUFFLE';
      shuffleOverlay.classList.add('active');
      sound.playFlip();

      setTimeout(() => {{
        shuffleOverlay.classList.remove('active');
        document.getElementById('btn-shuffle-board').disabled = false;
        State.PHASE = 'PICK_1';
        startTimer(10, "Abre tu primera carta");
      }}, 2100);
    }}

    /* =========================================================
       7. FINAL VICTORY SCREEN
       ========================================================= */
    const winnerAnnouncement = document.getElementById('winner-announcement');
    const finalScoreA = document.getElementById('final-score-a');
    const finalScoreB = document.getElementById('final-score-b');
    const btnPlayAgain = document.getElementById('btn-play-again');

    function showVictoryScreen() {{
      State.PHASE = 'VICTORY';
      sound.playVictory();
      canvas.style.zIndex = '5';
      spawnConfetti(140);

      finalScoreA.textContent = State.scoreA;
      finalScoreB.textContent = State.scoreB;

      const finalChallengeText = document.getElementById('final-challenge-text');

      if (State.scoreA > State.scoreB) {{
        winnerAnnouncement.textContent = "¡El Equipo A gana Misión Dirección!";
        winnerAnnouncement.className = "winner-announcement winner-a";
        finalChallengeText.textContent = "¡El Equipo A pondrá un reto al Equipo B!";
      }} else if (State.scoreB > State.scoreA) {{
        winnerAnnouncement.textContent = "¡El Equipo B gana Misión Dirección!";
        winnerAnnouncement.className = "winner-announcement winner-b";
        finalChallengeText.textContent = "¡El Equipo B pondrá un reto al Equipo A!";
      }} else {{
        winnerAnnouncement.textContent = "¡Empate en Misión Dirección!";
        winnerAnnouncement.className = "winner-announcement winner-tie";
        finalChallengeText.textContent = "¡Ambos equipos se pondrán un reto mutuo!";
      }}

      showScreen('victory');
    }}

    btnPlayAgain.addEventListener('click', () => {{
      startNewGame();
    }});

    document.getElementById('btn-start-game').addEventListener('click', () => {{
      sound.init();
      startNewGame();
    }});

    /* Hydrate Start Screen Hero Showcase cleanly from CONCEPTS_DATA_10 without duplicating data URIs */
    (function populateHeroShowcase() {{
      const indices = [3, 6, 0, 5, 8];
      indices.forEach((conceptIdx, slotIdx) => {{
        const imgEl = document.getElementById(`hero-img-${{slotIdx}}`);
        if (imgEl && CONCEPTS_DATA_10[conceptIdx]) {{
          imgEl.src = CONCEPTS_DATA_10[conceptIdx].imgSrc;
        }}
      }});
    }})();
  </script>
</body>
</html>
"""

    out_html = os.path.join(WORK_DIR, "index.html")
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Written index.html ({os.path.getsize(out_html)/1024:.1f} KB)")

if __name__ == "__main__":
    items = load_card_data_uris()
    write_concepts_js(items)
    write_index_html(items)
