
# ui.py
# Moduł interfejsu konsolowego gry Mastermind
# Autor: Wojciech Karalus

# Kody ANSI do wyświetlania kolorów w terminalu
ANSI_COLORS = {
    "RED": "\033[91m",
    "GREEN": "\033[92m",
    "BLUE": "\033[94m",
    "YELLOW": "\033[93m",
    "CYAN": "\033[96m",
    "MAGENTA": "\033[95m",
    "WHITE": "\033[97m",
    "ORANGE": "\033[38;5;208m",
}

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"


# Skróty kolorów wyświetlane graczowi
COLOR_SHORTCUTS = {
    "RED": "R",
    "GREEN": "G",
    "BLUE": "B",
    "YELLOW": "Y",
    "CYAN": "C",
    "MAGENTA": "M",
    "WHITE": "W",
    "ORANGE": "O",
}


def color_text(color, text=None):
    """
    Zwraca tekst pokolorowany kodem ANSI.

    Można wywołać:
    color_text("RED", "Tekst")
    lub:
    color_text("RED") -> zwraca kolorowy symbol
    """
    ansi = ANSI_COLORS.get(color.upper(), "")
    if text is None:
        text = color.upper()

    return f"{ansi}{text}{RESET}"


def color_peg(color):
    """
    Zwraca kolorowy pionek reprezentujący kolor.
    """
    ansi = ANSI_COLORS.get(color.upper(), "")
    return f"{ansi}●{RESET}"


def format_code(code):
    """
    Formatuje listę kolorów jako kolorowe pionki.

    Przykład:
    ["RED", "BLUE", "GREEN", "WHITE"]
    -> kolorowe ● ● ● ●
    """
    return " ".join(color_peg(color) for color in code)


def render_palette(available_colors):
    """
    Wyświetla dostępne kolory wraz z numerami i skrótami.

    Parametry:
        available_colors (list[str]): lista dostępnych kolorów

    Zwraca:
        None
    """
    print("\n" + "=" * 50)
    print(f"{BOLD}PALETA DOSTĘPNYCH KOLORÓW{RESET}")
    print("=" * 50)

    for index, color in enumerate(available_colors, start=1):
        shortcut = COLOR_SHORTCUTS.get(color.upper(), color[0].upper())

        print(
            f"[{index}] "
            f"{color_peg(color)} "
            f"{color_text(color, color)} "
            f"(skrót: {shortcut})"
        )

    print("=" * 50)
    print("Wpisz 4 kolory, używając nazw, skrótów lub numerów.")
    print()


def render_board(history, remaining_attempts):
    """
    Wyświetla planszę z dotychczasowymi próbami.

    history może zawierać:
        - krotki: (player_guess, eval_result)
        - słowniki: {"guess": ..., "evaluation": ...}

    Parametry:
        history: lista dotychczasowych prób
        remaining_attempts (int): liczba pozostałych prób

    Zwraca:
        None
    """
    print("\n" + "=" * 60)
    print(f"{BOLD}             MASTERMIND - PLANSZA GRY{RESET}")
    print("=" * 60)

    print(f"Pozostałe próby: {BOLD}{remaining_attempts}{RESET}")
    print("-" * 60)

    if not history:
        print("Nie wykonano jeszcze żadnej próby.")
    else:
        print(f"{'Nr':<5} {'Twój kod':<25} {'Informacja zwrotna'}")
        print("-" * 60)

        for attempt_number, entry in enumerate(history, start=1):

            # Obsługa historii w formie krotki
            if isinstance(entry, (tuple, list)):
                guess = entry[0]
                evaluation = entry[1] if len(entry) > 1 else {}

            # Obsługa historii w formie słownika
            elif isinstance(entry, dict):
                guess = entry.get("guess", [])
                evaluation = entry.get("evaluation", entry.get("eval_result", {}))

            else:
                continue

            colored_guess = format_code(guess)

            exact_count = evaluation.get("exact_count", 0)
            misplaced_count = evaluation.get("misplaced_count", 0)

            feedback = (
                f"Dokładne: {exact_count} | "
                f"Nie na miejscu: {misplaced_count}"
            )

            print(f"{attempt_number:<5} {colored_guess:<25} {feedback}")

    print("=" * 60)


def render_feedback(eval_result):
    """
    Wyświetla wynik porównania szyfru z próbą gracza.

    Wymagane dane:
        exact_count
        exact_positions
        misplaced_count
        misplaced_colors

    Parametry:
        eval_result (dict): wynik funkcji evaluate_guess()

    Zwraca:
        None
    """
    exact_count = eval_result.get("exact_count", 0)
    exact_positions = eval_result.get("exact_positions", [])
    misplaced_count = eval_result.get("misplaced_count", 0)
    misplaced_colors = eval_result.get("misplaced_colors", [])

    # Zamiana indeksów 0-based na pozycje 1-based
    positions = [position + 1 for position in exact_positions]

    if positions:
        positions_text = ", ".join(map(str, positions))
    else:
        positions_text = "brak"

    if misplaced_colors:
        colors_text = ", ".join(
            color_text(color, color)
            for color in misplaced_colors
        )
    else:
        colors_text = "brak"

    print("\n" + "-" * 50)
    print(f"{BOLD}INFORMACJA ZWROTNA{RESET}")
    print("-" * 50)

    print(
        f"Dokładnie trafione miejsca: "
        f"{BOLD}{exact_count}{RESET}"
    )

    print(f"Pozycje: {positions_text}")

    print(
        f"Kolory na złych pozycjach: "
        f"{BOLD}{misplaced_count}{RESET}"
    )

    print(f"Kolory: {colors_text}")

    print("-" * 50)


def render_game_over(is_won, secret_code, score, attempts_used):
    """
    Wyświetla ekran końcowy gry.

    Parametry:
        is_won (bool): czy gracz wygrał
        secret_code (list[str]): tajny szyfr
        score (int): wynik punktowy
        attempts_used (int): liczba wykorzystanych prób

    Zwraca:
        None
    """
    print("\n" + "=" * 60)

    if is_won:
        print(f"{BOLD}           GRATULACJE! WYGRAŁEŚ!{RESET}")
        print("Udało Ci się odgadnąć tajny szyfr!")
    else:
        print(f"{BOLD}              KONIEC GRY!{RESET}")
        print("Niestety, nie udało się odgadnąć szyfru.")

    print("-" * 60)

    print(f"Tajny szyfr: {format_code(secret_code)}")

    print(f"Liczba wykorzystanych prób: {attempts_used}")
    print(f"Zdobyte punkty: {BOLD}{score}{RESET}")

    print("=" * 60)
    print()


# Test modułu - uruchamia się wyłącznie po bezpośrednim
# uruchomieniu ui.py, nie przy importowaniu modułu do main.py
if __name__ == "__main__":

    test_colors = [
        "RED", "GREEN", "BLUE", "YELLOW",
        "CYAN", "MAGENTA", "WHITE", "ORANGE"
    ]

    test_history = [
        (
            ["RED", "BLUE", "GREEN", "WHITE"],
            {
                "exact_count": 2,
                "exact_positions": [0, 2],
                "misplaced_count": 1,
                "misplaced_colors": ["BLUE"]
            }
        ),
        (
            ["YELLOW", "RED", "BLUE", "ORANGE"],
            {
                "exact_count": 1,
                "exact_positions": [3],
                "misplaced_count": 2,
                "misplaced_colors": ["RED", "BLUE"]
            }
        )
    ]

    test_result = {
        "exact_count": 2,
        "exact_positions": [0, 2],
        "misplaced_count": 1,
        "misplaced_colors": ["BLUE"]
    }

    render_palette(test_colors)
    render_board(test_history, 8)
    render_feedback(test_result)
    render_game_over(
        is_won=True,
        secret_code=["RED", "BLUE", "GREEN", "WHITE"],
        score=850,
        attempts_used=2
    )
