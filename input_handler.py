# input_handler.py
import re


def _build_color_lookup(available_colors: list[str]) -> tuple[dict[str, str], set[str], set[str]]:
    """
    Buduje mapę wszystkich akceptowanych aliasów (pełna nazwa, numer 1..N, skrót 1-literowy)
    na kanoniczną nazwę koloru z listy available_colors.
    """
    lookup: dict[str, str] = {}
    full_names: set[str] = set()
    short_aliases: set[str] = set()

    # Zliczamy pierwsze litery, aby używać skrótów 1-literowych tylko gdy są jednoznaczne
    first_letters = [color[0].upper() for color in available_colors if color]

    for idx, color in enumerate(available_colors, start=1):
        canonical = color.upper()
        full_names.add(canonical)
        lookup[canonical] = canonical

        num_alias = str(idx)
        lookup[num_alias] = canonical
        short_aliases.add(num_alias)

        first_letter = canonical[0]
        if first_letters.count(first_letter) == 1:
            lookup[first_letter] = canonical
            short_aliases.add(first_letter)

    return lookup, full_names, short_aliases


def parse_and_validate_guess(
    raw_input: str,
    available_colors: list[str],
    expected_length: int,
) -> tuple[bool, list[str] | str]:
    """
    Normalizuje i waliduje tekst wpisany przez gracza.

    Zwraca:
        (True, ["RED", "BLUE", ...]) gdy dane są poprawne
        (False, "Komunikat błędu")   gdy dane są niepoprawne
    """
    cleaned = raw_input.strip().upper()
    if not cleaned:
        return False, "Nie wpisano żadnego szyfru. Podaj 4 kolory."

    lookup, full_names, short_aliases = _build_color_lookup(available_colors)

    # Rozdzielamy po spacjach, przecinkach lub średnikach
    tokens = [t for t in re.split(r"[\s,;]+", cleaned) if t]

    # Obsługa zapisu zwartego bez spacji, np. "RGBY" lub "1234"
    if (
        len(tokens) == 1
        and len(tokens[0]) == expected_length
        and tokens[0] not in full_names
        and all(ch in short_aliases for ch in tokens[0])
    ):
        tokens = list(tokens[0])

    if len(tokens) != expected_length:
        return (
            False,
            f"Nieprawidłowa liczba elementów: podano {len(tokens)}, a wymagane jest {expected_length}.",
        )

    parsed_colors: list[str] = []
    invalid_tokens: list[str] = []

    for token in tokens:
        if token in lookup:
            parsed_colors.append(lookup[token])
        else:
            invalid_tokens.append(token)

    if invalid_tokens:
        bad_str = ", ".join(invalid_tokens)
        return (
            False,
            f"Nieznany kolor lub skrót: {bad_str}. Użyj nazw, pierwszych liter lub numerów 1-{len(available_colors)}.",
        )

    return True, parsed_colors


def get_valid_guess(available_colors: list[str], expected_length: int) -> list[str]:
    """
    Pobiera w pętli ruch od gracza aż do podania poprawnego szyfru.
    """
    while True:
        raw = input(f"Podaj szyfr ({expected_length} kolory): ")
        is_valid, result = parse_and_validate_guess(raw, available_colors, expected_length)
        if is_valid:
            assert isinstance(result, list)
            return result
        print(f"[BŁĄD] {result}")


def ask_play_again() -> bool:
    """
    Pyta gracza po zakończeniu rundy, czy chce zagrać ponownie.
    """
    yes_answers = {"T", "TAK", "Y", "YES", "1"}
    no_answers = {"N", "NIE", "NO", "0"}

    while True:
        answer = input("Czy chcesz zagrać ponownie? (T/N): ").strip().upper()
        if answer in yes_answers:
            return True
        if answer in no_answers:
            return False
        print("[BŁĄD] Wpisz T (tak) lub N (nie).")


# --- Lokalne testy do uruchomienia samodzielnie przez Osobę 3 ---
if __name__ == "__main__":
    TEST_COLORS = ["RED", "GREEN", "BLUE", "YELLOW", "CYAN", "MAGENTA", "WHITE", "ORANGE"]
    TEST_LEN = 4

    # 1. Szybkie testy automatyczne (asercje)
    assert parse_and_validate_guess("red blue green yellow", TEST_COLORS, TEST_LEN) == (
        True,
        ["RED", "BLUE", "GREEN", "YELLOW"],
    )
    assert parse_and_validate_guess("r b g y", TEST_COLORS, TEST_LEN) == (
        True,
        ["RED", "BLUE", "GREEN", "YELLOW"],
    )
    assert parse_and_validate_guess("1 3 2 4", TEST_COLORS, TEST_LEN) == (
        True,
        ["RED", "BLUE", "GREEN", "YELLOW"],
    )
    assert parse_and_validate_guess("RGBY", TEST_COLORS, TEST_LEN) == (
        True,
        ["RED", "BLUE", "GREEN", "YELLOW"],
    )
    assert parse_and_validate_guess("1234", TEST_COLORS, TEST_LEN) == (
        True,
        ["RED", "BLUE", "GREEN", "YELLOW"],
    )
    assert parse_and_validate_guess("RED BLUE", TEST_COLORS, TEST_LEN)[0] is False
    assert parse_and_validate_guess("RED BLUE PINK YELLOW", TEST_COLORS, TEST_LEN)[0] is False
    assert parse_and_validate_guess("", TEST_COLORS, TEST_LEN)[0] is False
    print("Wszystkie testy automatyczne zaliczone!\n")

    # 2. Test interaktywny w konsoli
    print("Dostępne kolory:", ", ".join(f"{i+1}:{c}" for i, c in enumerate(TEST_COLORS)))
    guess = get_valid_guess(TEST_COLORS, TEST_LEN)
    print("Zwrócono do silnika gry:", guess)
    again = ask_play_again()
    print("Zagrać ponownie:", again)