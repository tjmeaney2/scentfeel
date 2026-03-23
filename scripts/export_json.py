#!/usr/bin/env python3
"""Export perfumes.db to JSON with logic-tree path mapping."""

import sqlite3
import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'perfumes.db')
OUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'src', 'data')

# ── Logic Tree Definition ──────────────────────────────────────

TREE = {
    "moods": {
        "warm": {
            "label": "Warm & Cozy",
            "subtitle": "nostalgic, comforting, healing",
            "gradient": "from-amber-900/40 to-orange-800/30",
            "occasions": {
                "rainy-sunday":  {"label": "Rainy Sunday In",  "subtitle": "tea, blankets, nowhere to be"},
                "date-night":    {"label": "Date Night",       "subtitle": "intimate, close, intentional"},
                "daily-comfort": {"label": "Daily Comfort",    "subtitle": "your everyday armor"},
                "travel-memory": {"label": "Travel Memory",    "subtitle": "a place you've been or dream of"},
            }
        },
        "fresh": {
            "label": "Fresh & Clean",
            "subtitle": "dewy, light, calm, natural",
            "gradient": "from-sky-200/40 to-emerald-200/30",
            "occasions": {
                "daily-comfort": {"label": "Daily Comfort",    "subtitle": "effortless, everyday clean"},
                "travel-memory": {"label": "Travel Memory",    "subtitle": "coastal air, foreign gardens"},
                "rainy-sunday":  {"label": "Quiet Morning",    "subtitle": "gentle, unhurried, soft"},
                "quiet-power":   {"label": "Quiet Confidence", "subtitle": "clean but magnetic"},
            }
        },
        "dark": {
            "label": "Dark & Mysterious",
            "subtitle": "wild, enchanting, sophisticated",
            "gradient": "from-slate-900/50 to-purple-900/30",
            "occasions": {
                "main-character-energy": {"label": "Main Character Energy", "subtitle": "you are the plot twist"},
                "night-out":             {"label": "Night Out",             "subtitle": "dark rooms, loud music, eye contact"},
                "quiet-power":           {"label": "Quiet Power",           "subtitle": "presence without volume"},
                "forest-witch":          {"label": "Forest Witch",          "subtitle": "moss, mystery, old magic"},
            }
        },
        "bright": {
            "label": "Bright & Playful",
            "subtitle": "mischievous, joyful, whimsical",
            "gradient": "from-rose-300/30 to-fuchsia-300/20",
            "occasions": {
                "daily-comfort":         {"label": "Everyday Joy",          "subtitle": "happiness you can wear"},
                "date-night":            {"label": "Date Night",            "subtitle": "flirty, fun, magnetic"},
                "night-out":             {"label": "Night Out",             "subtitle": "the life of everywhere"},
                "main-character-energy": {"label": "Main Character Energy", "subtitle": "spotlight loves you"},
            }
        }
    },
    "intensities": [
        {"id": "whisper",   "label": "Whisper",   "subtitle": "subtle, close-to-skin, just for you"},
        {"id": "presence",  "label": "Presence",  "subtitle": "noticeable, confident, your signature"},
        {"id": "statement", "label": "Statement", "subtitle": "bold, fills the room, unforgettable"},
    ]
}

# ── Emotion → Mood mapping ──────────────────────────────────────

EMOTION_TO_MOOD = {
    "nostalgic": "warm", "comforting": "warm", "warm": "warm", "cozy": "warm",
    "confident": "warm", "relaxed": "warm", "smoky": "warm", "familiar": "warm",
    "opulent": "warm", "enveloping": "warm", "bold": "warm", "indulgent": "warm",
    "contemplative": "warm", "intellectual": "warm", "melancholic": "warm",
    "grounded": "warm", "peaceful": "warm", "seductive": "warm",

    "fresh": "fresh", "dewy": "fresh", "light": "fresh", "joyful": "fresh",
    "bright": "fresh", "carefree": "fresh", "clean": "fresh", "effortless": "fresh",
    "casual": "fresh", "youthful": "fresh", "free": "fresh", "sophisticated": "fresh",
    "natural": "fresh", "windswept": "fresh", "whimsical": "fresh", "green": "fresh",
    "dreamy": "fresh", "cool": "fresh",

    "dark": "dark", "sensual": "dark", "powerful": "dark", "mysterious": "dark",
    "intimate": "dark", "magnetic": "dark", "rich": "dark", "earthy": "dark",
    "wild": "dark", "untamed": "dark", "primal": "dark", "mystical": "dark",
    "enchanting": "dark", "provocative": "dark", "raw": "dark", "rebellious": "dark",
    "edgy": "dark", "dramatic": "dark", "romantic": "dark", "vibrant": "dark",

    "mischievous": "bright", "sneaky": "bright", "playful": "bright",
    "sweet": "bright", "floating": "bright", "flirty": "bright",
    "passionate": "bright", "fun": "bright", "ethereal": "bright",
    "otherworldly": "bright", "minimal": "bright", "skin-like": "bright",
    "ineffable": "bright", "personal": "bright",
}

# ── Occasion tag normalization ──────────────────────────────────

OCCASION_NORMALIZE = {
    "rainy sunday": "rainy-sunday",
    "date night": "date-night",
    "daily comfort": "daily-comfort",
    "travel memory": "travel-memory",
    "night out": "night-out",
    "main character energy": "main-character-energy",
    "quiet power": "quiet-power",
    "forest witch": "forest-witch",
}

# ── Intensity assignment (by notes and character) ───────────────

# Light/airy ingredients → whisper; heavy/dense → statement; middle → presence
WHISPER_NOTES = {"musk", "skin", "ambrette", "cetalox", "white musk", "clean", "cotton", "linen", "water"}
STATEMENT_NOTES = {"oud", "leather", "patchouli", "incense", "castoreum", "civet", "truffle", "saffron", "labdanum"}

def assign_intensity(perfume):
    """Assign intensity based on notes and general character."""
    all_notes = f"{perfume.get('notes_top','')} {perfume.get('notes_mid','')} {perfume.get('notes_base','')}".lower()

    whisper_count = sum(1 for n in WHISPER_NOTES if n in all_notes)
    statement_count = sum(1 for n in STATEMENT_NOTES if n in all_notes)

    if statement_count >= 2:
        return ["statement", "presence"]
    elif whisper_count >= 2:
        return ["whisper", "presence"]
    elif statement_count >= 1:
        return ["presence", "statement"]
    elif whisper_count >= 1:
        return ["whisper", "presence"]
    else:
        return ["presence", "whisper"]

def map_perfume(perfume, vibe):
    """Map a perfume+vibe to tree paths."""
    # Determine moods from emotions
    emotions = [e.strip().lower() for e in vibe['emotion'].split(',')]
    moods = set()
    for em in emotions:
        if em in EMOTION_TO_MOOD:
            moods.add(EMOTION_TO_MOOD[em])
    if not moods:
        moods.add("warm")  # fallback

    # Determine occasions
    occasions = set()
    for occ_raw in vibe['occasion'].split(','):
        occ = occ_raw.strip().lower()
        if occ in OCCASION_NORMALIZE:
            occasions.add(OCCASION_NORMALIZE[occ])
    if not occasions:
        occasions.add("daily-comfort")  # fallback

    # Determine intensities
    intensities = assign_intensity(perfume)

    # Determine seasons
    seasons = [s.strip().lower() for s in vibe.get('season', 'all seasons').split(',')]

    return {
        "id": perfume['id'],
        "name": perfume['name'],
        "brand": perfume['brand'],
        "notes": {
            "top": perfume.get('notes_top', ''),
            "mid": perfume.get('notes_mid', ''),
            "base": perfume.get('notes_base', ''),
        },
        "priceRange": perfume.get('price_range', '$$'),
        "genderLean": perfume.get('gender_lean', 'unisex'),
        "emotion": vibe['emotion'],
        "aesthetic": vibe.get('aesthetic', ''),
        "colors": vibe.get('colors', ''),
        "description": vibe.get('description', ''),
        "vibeText": vibe.get('vibe_text', ''),
        "seasons": seasons,
        "moods": list(moods),
        "occasions": list(occasions),
        "intensities": intensities,
    }


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    # Join perfumes + vibes
    cur.execute('''
        SELECT p.*, v.emotion, v.aesthetic, v.colors, v.season, v.occasion,
               v.description, v.vibe_text
        FROM perfumes p
        JOIN vibes v ON v.perfume_id = p.id
    ''')

    perfumes = []
    for row in cur.fetchall():
        p = dict(row)
        mapped = map_perfume(p, p)
        perfumes.append(mapped)

    conn.close()

    os.makedirs(OUT_DIR, exist_ok=True)

    # Write perfumes.json
    with open(os.path.join(OUT_DIR, 'perfumes.json'), 'w') as f:
        json.dump(perfumes, f, indent=2)

    # Write tree.json (the tree definition for the UI)
    with open(os.path.join(OUT_DIR, 'tree.json'), 'w') as f:
        json.dump(TREE, f, indent=2)

    # Generate path coverage report
    print(f"\nExported {len(perfumes)} perfumes to src/data/perfumes.json")
    print(f"Tree definition → src/data/tree.json\n")

    print("── Path Coverage ──")
    for mood_id, mood in TREE['moods'].items():
        print(f"\n{mood['label']}:")
        for occ_id, occ in mood['occasions'].items():
            for intensity in TREE['intensities']:
                matches = [p for p in perfumes
                          if mood_id in p['moods']
                          and occ_id in p['occasions']
                          and intensity['id'] in p['intensities']]
                count = len(matches)
                names = ', '.join(p['name'] for p in matches[:3])
                status = "✓" if count > 0 else "✗"
                print(f"  {status} {occ['label']} / {intensity['label']}: {count} ({names})")


if __name__ == '__main__':
    main()
