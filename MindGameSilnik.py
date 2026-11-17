"""Silnik gry Mastermind.

Nie zawiera print() ani input(). Dzięki temu ten sam silnik
da się podpiąć pod konsolę, GUI albo testy.
"""

import random
from collections import Counter
from dataclasses import dataclass, field

DLUGOSC_KODU = 4
SYMBOLE = "123456"
LIMIT_PROB = 10


# ---------- 1. Losowanie ukrytego kodu ----------

def losuj_kod(dlugosc=DLUGOSC_KODU, symbole=SYMBOLE, rng=None):
    """Zwraca losowy kod, np. '3161'. Symbole mogą się powtarzać.

    rng pozwala podać własny generator (np. random.Random(42)),
    żeby w testach wynik był powtarzalny.
    """
    rng = rng or random
    return "".join(rng.choice(symbole) for _ in range(dlugosc))


# ---------- 2. Ocena ruchu ----------

def ocen_ruch(kod, strzal):
    """Zwraca krotkę (na_pozycji, poza_pozycja).

    na_pozycji   - dobry symbol na dobrym miejscu (czarny pionek)
    poza_pozycja - dobry symbol na złym miejscu (biały pionek)
    """
    if len(kod) != len(strzal):
        raise ValueError("Kod i strzał muszą mieć tę samą długość")

    # Trafienia na pozycji: porównujemy znak po znaku.
    na_pozycji = sum(1 for k, s in zip(kod, strzal) if k == s)

    # Wszystkie wspólne symbole niezależnie od pozycji.
    # Counter("1123") -> {'1': 2, '2': 1, '3': 1}
    # & daje minimum liczności każdego symbolu w obu napisach.
    wspolne = sum((Counter(kod) & Counter(strzal)).values())

    poza_pozycja = wspolne - na_pozycji
    return na_pozycji, poza_pozycja


# ---------- 3. Stan gry ----------

@dataclass
class Gra:
    dlugosc: int = DLUGOSC_KODU
    symbole: str = SYMBOLE
    limit_prob: int = LIMIT_PROB
    kod: str = ""
    historia: list = field(default_factory=list)  # [(strzal, (czarne, biale)), ...]

    def __post_init__(self):
        if not self.kod:
            self.kod = losuj_kod(self.dlugosc, self.symbole)

    def sprawdz_poprawnosc(self, strzal):
        """Zwraca komunikat błędu albo None, jeśli strzał jest poprawny."""
        if len(strzal) != self.dlugosc:
            return f"Kod musi mieć {self.dlugosc} znaki."
        zle = sorted(set(strzal) - set(self.symbole))
        if zle:
            return f"Niedozwolone znaki: {', '.join(zle)}. Dozwolone: {self.symbole}."
        return None

    def zgadnij(self, strzal):
        """Wykonuje ruch i zwraca wynik (na_pozycji, poza_pozycja)."""
        if self.koniec:
            raise RuntimeError("Gra już się skończyła")
        blad = self.sprawdz_poprawnosc(strzal)
        if blad:
            raise ValueError(blad)
        wynik = ocen_ruch(self.kod, strzal)
        self.historia.append((strzal, wynik))
        return wynik

    @property
    def wygrana(self):
        return bool(self.historia) and self.historia[-1][1][0] == self.dlugosc

    @property
    def pozostale_proby(self):
        return self.limit_prob - len(self.historia)

    @property
    def koniec(self):
        return self.wygrana or self.pozostale_proby <= 0
