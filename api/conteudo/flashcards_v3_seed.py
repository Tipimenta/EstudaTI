"""Ampliação v3 para superar 2.000 cartões na trilha Birigui."""
from .flashcards_birigui_v3 import CARDS
from .flashcards_v2_seed import install_cards

KEY = "content_birigui_flashcards_extra_v3"

def build_cards():
    assert len(CARDS) == 24
    assert sum(map(len, CARDS.values())) == 144
    for title, cards in CARDS.items():
        assert len({f.strip().casefold() for f, b in cards}) == len(cards), title
        assert all(0 < len(f) <= 120 and 0 < len(b) <= 160 for f, b in cards), title
    return CARDS

def seed_flashcards_v3_once():
    return install_cards(KEY, build_cards())
