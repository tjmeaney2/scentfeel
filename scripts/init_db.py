#!/usr/bin/env python3
"""Initialize the ScentFeel perfume database with sample data."""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'perfumes.db')

def create_tables(cur):
    cur.execute('''
        CREATE TABLE IF NOT EXISTS perfumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            brand TEXT NOT NULL,
            notes_top TEXT,
            notes_mid TEXT,
            notes_base TEXT,
            price_range TEXT,
            gender_lean TEXT
        )
    ''')
    cur.execute('''
        CREATE TABLE IF NOT EXISTS vibes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            perfume_id INTEGER NOT NULL,
            emotion TEXT,
            aesthetic TEXT,
            colors TEXT,
            season TEXT,
            occasion TEXT,
            description TEXT,
            vibe_text TEXT,
            FOREIGN KEY (perfume_id) REFERENCES perfumes(id)
        )
    ''')

PERFUMES = [
    # (name, brand, notes_top, notes_mid, notes_base, price_range, gender_lean)
    # WARM & COZY
    ("By the Fireplace", "Maison Margiela Replica", "pink pepper, orange, clove", "chestnut, guaiac wood", "vanilla, cashmeran, peru balsam", "$$$", "unisex"),
    ("Jazz Club", "Maison Margiela Replica", "pink pepper, lemon, neroli", "rum, java vetiver, clary sage", "tobacco leaf, vanilla, styrax", "$$$", "masculine"),
    ("Coffee Break", "Maison Margiela Replica", "coffee, lavender", "milk mousse", "cedar, tonka bean, musk", "$$$", "unisex"),
    ("Grand Soir", "Maison Francis Kurkdjian", "amber, labdanum", "tonka bean, benzoin", "vanilla, amber", "$$$$", "unisex"),
    ("Tobacco Vanille", "Tom Ford", "tobacco leaf, spices", "tonka bean, tobacco blossom, vanilla, cacao", "dried fruits, wood sap", "$$$$", "unisex"),
    ("Whispers in the Library", "Maison Margiela Replica", "pepper elemi, essence of aldehydes", "cedar, essence of tolu balm", "benzoin, vanilla, musk", "$$$", "unisex"),
    ("Autumn Vibes", "Maison Margiela Replica", "styrax, psychedelic water, patchouli heart", "cedar, mate, musk", "woody ambers, cashmere, skin musk", "$$$", "unisex"),
    ("Lost Cherry", "Tom Ford", "black cherry, cherry liqueur, almond", "turkish rose, jasmine sambac", "peru balsam, roasted tonka, sandalwood", "$$$$", "unisex"),

    # FRESH & CLEAN
    ("Beach Walk", "Maison Margiela Replica", "bergamot, lemon, pink pepper", "coconut milk, ylang ylang, heliotrope", "musk, cedar, benzoin", "$$$", "unisex"),
    ("Kai", "Kai", "gardenia, white exotic flowers", "tuberose, jasmine", "white musk", "$$", "feminine"),
    ("Santal 33", "Le Labo", "violet, cardamom", "iris, ambrox, papyrus", "cedarwood, leather, sandalwood, musk", "$$$$", "unisex"),
    ("Light Blue", "Dolce & Gabbana", "sicilian lemon, apple, cedar, bellflower", "bamboo, white rose, jasmine", "cedar, musk, amber", "$$", "feminine"),
    ("Acqua di Gio", "Giorgio Armani", "lime, lemon, bergamot, jasmine", "calone, peach, freesia, rosemary", "cedar, patchouli, musk, amber", "$$", "masculine"),
    ("CK One", "Calvin Klein", "bergamot, cardamom, pineapple, papaya", "jasmine, violet, rose, nutmeg", "musk, cedar, sandalwood, amber", "$", "unisex"),
    ("Neroli Portofino", "Tom Ford", "bergamot, mandarin, lemon, lavender", "neroli, african orange flower, jasmine", "amber, ambrette, angelica, musk", "$$$$", "unisex"),
    ("Wood Sage & Sea Salt", "Jo Malone", "ambrette seeds", "sea salt, sage", "grapefruit, red algae", "$$$", "unisex"),
    ("Un Jardin sur le Nil", "Hermès", "green mango, lotus, grapefruit", "peony, orange, calamus", "incense, iris, labdanum, musk", "$$$", "unisex"),

    # DARK & MYSTERIOUS
    ("Black Orchid", "Tom Ford", "truffle, gardenia, black currant, lemon, bergamot", "orchid, spicy notes, fruity notes, lotus wood", "patchouli, incense, vanilla, vetiver, balsam", "$$$$", "unisex"),
    ("Oud Wood", "Tom Ford", "rosewood, cardamom, chinese pepper", "oud, sandalwood, vetiver", "tonka bean, amber", "$$$$", "unisex"),
    ("La Nuit de L'Homme", "Yves Saint Laurent", "cardamom, bergamot, lavender", "cedar, coumarin, virginia cedar", "vetiver, cardomom", "$$$", "masculine"),
    ("Noir de Noir", "Tom Ford", "saffron, black rose", "black truffle, vanilla, oud", "patchouli, tree moss, earth", "$$$$", "unisex"),
    ("Hyrax", "Zoologist", "oud, labdanum, castoreum", "ambergris, civet, musk", "sandalwood, frankincense, myrrh", "$$$$", "unisex"),
    ("Devil's Millhopper", "Solstice Scents", "oakmoss, fern, wet stones", "earth, mushroom, decaying leaves", "moss, ancient trees, mist", "$$$", "unisex"),
    ("Tuscan Leather", "Tom Ford", "raspberry, saffron, thyme", "olibanum, night-blooming jasmine", "leather, amber, woody notes, suede", "$$$$", "masculine"),
    ("Dark Rebel", "John Varvatos", "clary sage, java plum", "saffron, leather", "oud, woody notes, tonka bean", "$$", "masculine"),
    ("Portrait of a Lady", "Frédéric Malle", "turkish rose, blackcurrant", "clove, cinnamon, musk, sandalwood", "patchouli, benzoin, frankincense, amber", "$$$$", "feminine"),
    ("Bal d'Afrique", "Byredo", "bergamot, lemon, neroli, african marigold", "violet, jasmine, cyclamen", "vetiver, amber, musk, cedarwood", "$$$$", "unisex"),

    # BRIGHT & PLAYFUL
    ("Mod Noir", "Marc Jacobs", "bergamot, orange blossom", "jasmine, gardenia, heliotrope", "cedar, musk, benzoin", "$$$", "feminine"),
    ("Cloud", "Ariana Grande", "lavender blossom, pear, bergamot", "coconut, praline, vanilla orchid", "creamy musks, blonde woods, cashmere", "$$", "feminine"),
    ("Delina", "Parfums de Marly", "litchi, rhubarb, bergamot, nutmeg", "turkish rose, peony, vanilla", "cashmeran, cedar, musk, incense", "$$$$", "feminine"),
    ("Mon Paris", "Yves Saint Laurent", "strawberry, raspberry, pear", "datura, jasmine, peony, white flowers", "patchouli, white musk, amber", "$$$", "feminine"),
    ("Good Girl", "Carolina Herrera", "almond, coffee", "tuberose, jasmine, cocoa", "tonka bean, sandalwood", "$$$", "feminine"),
    ("Baccarat Rouge 540", "Maison Francis Kurkdjian", "saffron, jasmine", "amberwood, ambergris", "fir resin, cedar", "$$$$", "unisex"),
    ("JHAG Not a Perfume", "Juliette Has a Gun", "cetalox/ambroxan", "cetalox", "cetalox, skin musk", "$$$", "unisex"),
    ("Lolita Lempicka", "Lolita Lempicka", "ivy, anise", "violet, iris, wild rose", "tonka bean, vanilla, musk, praline", "$$", "feminine"),
    ("I Don't Know What", "D.S. & Durga", "bergamot", "ambrette, mastic, ambroxan", "white musk, cashmeran, iso e super", "$$$", "unisex"),
    ("Glossier You", "Glossier", "pink pepper, iris root", "ambrette, ambrox", "musk, woody amber", "$$", "unisex"),
]

VIBES = [
    # (perfume_name, emotion, aesthetic, colors, season, occasion, description, vibe_text)
    # WARM & COZY perfumes
    ("By the Fireplace", "nostalgic, comforting, warm", "cabin, fireplace, winter evening", "amber, orange, deep brown", "fall, winter", "rainy sunday, daily comfort",
     "crackling logs and marshmallow smoke on a wool sweater", "The room smells like someone you love just built a fire"),
    ("Jazz Club", "confident, relaxed, smoky", "speakeasy, leather booth, dim lights", "burgundy, mahogany, gold", "fall, winter", "date night, night out",
     "leather seats and old cocktails in a room full of stories", "Saturday night in a place that doesn't need a sign"),
    ("Coffee Break", "comforting, cozy, familiar", "morning kitchen, cafe, lazy weekend", "cream, espresso, soft brown", "all seasons", "daily comfort, rainy sunday",
     "your favorite mug and nowhere to be", "The scent of permission to slow down"),
    ("Grand Soir", "opulent, warm, enveloping", "grand hotel lobby, velvet, candlelight", "gold, deep amber, burgundy", "fall, winter", "date night, travel memory",
     "pure liquid amber that wraps around you like cashmere", "You've checked into the most beautiful hotel you've ever seen"),
    ("Tobacco Vanille", "bold, indulgent, nostalgic", "gentleman's study, old books, whiskey", "tobacco brown, cream, gold", "fall, winter", "date night, quiet power",
     "a leather armchair and a secret you'll never tell", "Main character in someone else's memory"),
    ("Whispers in the Library", "contemplative, warm, intellectual", "old library, wooden shelves, afternoon light", "amber, parchment, warm gray", "fall, winter", "daily comfort, rainy sunday",
     "dust motes in golden light between ancient shelves", "That feeling when you open a book and forget the world"),
    ("Autumn Vibes", "melancholic, grounded, peaceful", "forest walk, fallen leaves, misty morning", "rust, forest green, brown", "fall", "daily comfort, travel memory",
     "wet earth and the last warm day before everything changes", "October wrapped in a scarf"),
    ("Lost Cherry", "seductive, playful, indulgent", "cherry orchard, midnight, velvet", "deep red, black, rose gold", "fall, winter", "date night, night out",
     "the most sophisticated thing that ever happened to a cherry", "A love letter written in dark fruit and smoke"),

    # FRESH & CLEAN perfumes
    ("Beach Walk", "nostalgic, relaxing, euphoric", "tropical vacation, midnight arrival, sun-bleached", "sand, sky blue, white", "spring, summer", "daily comfort, travel memory",
     "pure essence of vacation with silken humidity", "Salt on your skin and nowhere to be until tomorrow"),
    ("Kai", "fresh, dewy, light", "clean, simple, tropical garden", "white, pale green, soft pink", "spring, summer", "daily comfort, rainy sunday",
     "gardenias after a warm rain", "The simplest, most beautiful version of clean"),
    ("Santal 33", "cool, mysterious, magnetic", "brooklyn loft, gallery opening, worn leather", "cream, sandalwood, smoke gray", "all seasons", "daily comfort, quiet power",
     "the scent that made strangers ask 'what are you wearing'", "You walk into a room and the room notices"),
    ("Light Blue", "joyful, bright, carefree", "mediterranean coast, lemon groves, white linen", "cerulean, lemon, white", "spring, summer", "daily comfort, travel memory",
     "italian summer in a bottle", "Lemon trees and someone calling you from the balcony"),
    ("Acqua di Gio", "clean, effortless, fresh", "coastal morning, sea breeze, open window", "ocean blue, white, silver", "spring, summer", "daily comfort, travel memory",
     "the ocean at 7am before anyone else wakes up", "Effortlessly clean in a way that looks like you didn't try"),
    ("CK One", "casual, youthful, free", "90s nostalgia, shared bottle, spontaneous", "white, clean gray, pale blue", "spring, summer", "daily comfort, rainy sunday",
     "the scent of not overthinking anything", "Borrowed from someone's bathroom and never gave it back"),
    ("Neroli Portofino", "sophisticated, bright, luxurious", "italian riviera, yacht deck, white flowers", "aqua, white, pale gold", "spring, summer", "travel memory, date night",
     "citrus and white flowers on the most expensive balcony in italy", "Wealthy enough to be casual about it"),
    ("Wood Sage & Sea Salt", "natural, windswept, grounded", "coastal cliff walk, wild herbs, driftwood", "sage green, sand, storm gray", "spring, fall", "daily comfort, travel memory",
     "hiking trail that ends at the ocean", "The English coast in a single breath"),
    ("Un Jardin sur le Nil", "whimsical, green, dreamy", "botanical garden, river bank, exotic fruits", "pale green, mango, soft gold", "spring, summer", "travel memory, daily comfort",
     "a garden that only exists in a watercolor painting", "Somewhere between a memory and a daydream"),

    # DARK & MYSTERIOUS perfumes
    ("Black Orchid", "dark, sensual, powerful", "midnight garden, velvet curtain, dark glamour", "black, deep purple, gold", "fall, winter", "night out, main character energy",
     "a greenhouse at midnight where forbidden flowers bloom", "The villain origin story, but make it fashion"),
    ("Oud Wood", "sophisticated, smoky, mysterious", "incense shop, ancient wood, temple", "dark wood, smoke, amber", "fall, winter", "quiet power, main character energy",
     "a door to a room that only opens for you", "Power so quiet it doesn't need to announce itself"),
    ("La Nuit de L'Homme", "seductive, intimate, magnetic", "candlelit bedroom, silk sheets, whispered secrets", "midnight blue, silver, lavender", "fall, winter", "date night, night out",
     "the cologne equivalent of eye contact across a dark room", "They'll remember how you smelled for years"),
    ("Noir de Noir", "dark, rich, earthy", "old rose garden at dusk, damp earth, decay and beauty", "black, dark rose, earth brown", "fall, winter", "night out, forest witch",
     "roses growing through the floor of an abandoned cathedral", "Beauty and darkness are the same thing"),
    ("Hyrax", "wild, untamed, primal", "feral, barnyard, agricultural", "raw umber, animal brown, golden straw", "fall", "forest witch, main character energy",
     "an animal you'll never see but always sense watching", "Not for the faint of heart. Not for the tame."),
    ("Devil's Millhopper", "whimsical, mystical, enchanting", "cottagecore, forest witch, ancient sinkhole", "moss green, foggy gray, earth brown", "fall, winter", "forest witch, rainy sunday",
     "the entrance to the fairy realm hidden in a Florida sinkhole", "Moss, mystery, and a door that wasn't there yesterday"),
    ("Tuscan Leather", "bold, provocative, raw", "italian tannery, motorcycle jacket, red dust", "oxblood, smoke, amber", "fall, winter", "main character energy, night out",
     "a leather jacket worn by someone who's lived in it", "You don't wear this. This wears you."),
    ("Dark Rebel", "rebellious, raw, edgy", "back alley, motorcycle, rain-slicked streets", "charcoal, black, dark blue", "fall, winter", "night out, main character energy",
     "trouble that smells incredible", "The best bad decision you ever made"),
    ("Portrait of a Lady", "dramatic, romantic, powerful", "opera house, red velvet, old money", "deep red, black, gold", "fall, winter", "main character energy, date night",
     "the woman they wrote the novel about", "She enters rooms and rewrites the story"),
    ("Bal d'Afrique", "vibrant, warm, magnetic", "african sunset, celebration, dance", "saffron, violet, warm gold", "spring, fall", "date night, travel memory",
     "a festival in a country you've never been to but miss", "Joy distilled into something you can wear"),

    # BRIGHT & PLAYFUL perfumes
    ("Mod Noir", "mischievous, sneaky, playful", "burglar chic, gaming nostalgia, midnight gardens", "neon green, black, electric blue", "spring, summer", "daily comfort, night out",
     "the fragrance equivalent of a wink", "You're up to something and everyone can tell"),
    ("Cloud", "dreamy, sweet, floating", "cotton candy skies, pillow fort, daydream", "lavender, baby pink, white", "spring, summer", "daily comfort, rainy sunday",
     "what clouds would smell like if clouds had opinions", "Soft enough to fall asleep in"),
    ("Delina", "romantic, flirty, joyful", "rose garden party, champagne toast, blush pink", "rose pink, cream, soft gold", "spring, summer", "date night, daily comfort",
     "the romantic comedy where everything works out", "Main character energy, but the sunshine version"),
    ("Mon Paris", "passionate, sweet, bold", "paris balcony, love letters, red lipstick", "hot pink, red, berry", "spring, fall", "date night, night out",
     "falling in love on purpose", "Every street in Paris was designed for this moment"),
    ("Good Girl", "confident, sexy, fun", "stiletto energy, late night, power move", "black, red, electric", "fall, winter", "night out, main character energy",
     "the perfume that matches the shoes", "Good? Maybe. Unforgettable? Absolutely."),
    ("Baccarat Rouge 540", "ethereal, magnetic, otherworldly", "crystal palace, alien beauty, modern luxury", "rose gold, amber, translucent", "all seasons", "main character energy, date night",
     "a fragrance from a dimension where everything is more beautiful", "People will stop you on the street. Every time."),
    ("JHAG Not a Perfume", "minimal, clean, skin-like", "your-skin-but-better, invisible luxury", "nude, blush, transparent", "all seasons", "daily comfort, quiet power",
     "the scent of a secret only the closest people will know", "The fragrance for people who say they don't wear fragrance"),
    ("Lolita Lempicka", "enchanting, sweet, mysterious", "fairy tale, enchanted forest, magic potion", "deep purple, forest green, gold", "fall, winter", "night out, forest witch",
     "a spell disguised as a perfume", "Once upon a time, but make it dangerous"),
    ("I Don't Know What", "ineffable, magnetic, warm", "deja vu, universal attraction, clean warmth", "warm gray, soft amber, skin tone", "all seasons", "daily comfort, quiet power",
     "the scent everyone loves but nobody can name", "Like deja vu in cologne form"),
    ("Glossier You", "intimate, warm, personal", "your best self, morning after, natural beauty", "blush pink, warm nude, soft", "all seasons", "daily comfort, date night",
     "your skin on the best day of your life", "Smells like you, if you were always this perfect"),
]

def populate(cur):
    # Insert perfumes
    for p in PERFUMES:
        cur.execute('''
            INSERT INTO perfumes (name, brand, notes_top, notes_mid, notes_base, price_range, gender_lean)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', p)

    # Insert vibes (lookup perfume_id by name)
    for v in VIBES:
        perfume_name = v[0]
        cur.execute('SELECT id FROM perfumes WHERE name = ?', (perfume_name,))
        row = cur.fetchone()
        if row:
            cur.execute('''
                INSERT INTO vibes (perfume_id, emotion, aesthetic, colors, season, occasion, description, vibe_text)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (row[0], v[1], v[2], v[3], v[4], v[5], v[6], v[7]))
        else:
            print(f"Warning: perfume '{perfume_name}' not found")

def main():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    create_tables(cur)
    populate(cur)
    conn.commit()
    print(f"Created {DB_PATH}")
    cur.execute('SELECT COUNT(*) FROM perfumes')
    print(f"  Perfumes: {cur.fetchone()[0]}")
    cur.execute('SELECT COUNT(*) FROM vibes')
    print(f"  Vibes: {cur.fetchone()[0]}")
    conn.close()

if __name__ == '__main__':
    main()
