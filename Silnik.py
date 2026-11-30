import random
from config import AVAILABLE_COLORS, CODE_LENGTH


#Zwraca listę 4 wylosowanych kolorów, np. ['YELLOW', 'CYAN', 'CYAN', 'RED'].
def generate_secret_code(
    available_colors: list[str] = AVAILABLE_COLORS,
    length: int = CODE_LENGTH,
    allow_duplicates: bool = True,
) -> list[str]:
    if allow_duplicates:
        return random.choices(available_colors, k=length)
    return random.sample(available_colors, k=length)


class EvaluationResult:
    def __init__(self):
        self.exact_count = 0
        self.exact_positions = set()
        self.misplaced_count = 0
        self.misplaced_colors = []

"""
Zwraca obiekt z atrybutami:
   - wynik.exact_count (int)        -> liczba trafień idealnych
   - wynik.exact_positions (set)    -> indeksy 0..3 (do wyświetlenia graczowi użyjcie: [i + 1 for i in sorted(wynik.exact_positions)])
   - wynik.misplaced_count (int)    -> liczba dobrych kolorów na złych miejscach
   - wynik.misplaced_colors (list)  -> nazwy tych kolorów
"""
def evaluate_guess(secret_code: list[str], player_guess: list[str]) -> EvaluationResult:
    evaluation_result = EvaluationResult()
    remaining_secret = []

    for i in range(len(secret_code)):
        if secret_code[i] == player_guess[i]:
            evaluation_result.exact_count += 1
            evaluation_result.exact_positions.add(i)
        else:
            remaining_secret.append(secret_code[i])

    for i in range(len(player_guess)):
        if i not in evaluation_result.exact_positions and player_guess[i] in remaining_secret:
            evaluation_result.misplaced_count += 1
            evaluation_result.misplaced_colors.append(player_guess[i])
            remaining_secret.remove(player_guess[i])

    return evaluation_result