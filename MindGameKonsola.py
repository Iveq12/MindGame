"""Interfejs konsolowy do gry Mastermind.

Uruchomienie:  python konsola.py
"""

from MindGameSilnik import Gra


def normalizuj(tekst):
    """Pozwala wpisać '1234', '1 2 3 4' albo '1,2,3,4'."""
    return "".join(z for z in tekst if not z.isspace() and z != ",")


def pokaz_zasady(gra):
    print("=== MASTERMIND ===")
    print(f"Zgadnij kod z {gra.dlugosc} symboli ze zbioru {gra.symbole}.")
    print("Symbole mogą się powtarzać.")
    print(f"Masz {gra.limit_prob} prób.")
    print("Po każdym strzale dostajesz:")
    print("  ● trafienia na pozycji (dobry symbol, dobre miejsce)")
    print("  ○ trafienia poza pozycją (dobry symbol, złe miejsce)")
    print("Komendy: 'h' historia, 'q' wyjście.\n")


def pokaz_historie(gra):
    if not gra.historia:
        print("Brak ruchów.")
        return
    for nr, (strzal, (czarne, biale)) in enumerate(gra.historia, 1):
        print(f"{nr:>2}. {strzal}   {'●' * czarne}{'○' * biale}"
              f"   ({czarne} na pozycji, {biale} poza)")


def pobierz_strzal(gra):
    """Pyta, aż dostanie poprawny strzał. Zwraca None przy wyjściu."""
    while True:
        try:
            tekst = input(f"Próba {len(gra.historia) + 1}/{gra.limit_prob}: ")
        except (EOFError, KeyboardInterrupt):
            print()
            return None

        tekst = normalizuj(tekst).lower()
        if tekst == "q":
            return None
        if tekst == "h":
            pokaz_historie(gra)
            continue

        blad = gra.sprawdz_poprawnosc(tekst)
        if blad:
            print("  " + blad)
            continue
        return tekst


def graj():
    gra = Gra()
    pokaz_zasady(gra)

    while not gra.koniec:
        strzal = pobierz_strzal(gra)
        if strzal is None:
            print(f"Koniec. Kod to był: {gra.kod}")
            return
        czarne, biale = gra.zgadnij(strzal)
        print(f"  {'●' * czarne}{'○' * biale}"
              f"  {czarne} na pozycji, {biale} poza pozycją")

    if gra.wygrana:
        print(f"\nWygrana w {len(gra.historia)} próbach!")
    else:
        print(f"\nKoniec prób. Kod to był: {gra.kod}")


def main():
    while True:
        graj()
        if input("\nJeszcze raz? (t/n): ").strip().lower() != "t":
            break


if __name__ == "__main__":
    main()
