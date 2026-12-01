from typing import TypedDict

from config import AVAILABLE_COLORS, CODE_LENGTH, MAX_ATTEMPTS, EvaluationResult
from stubs import (
    ask_play_again,
    evaluate_guess,
    generate_secret_code,
    get_valid_guess,
    render_board,
    render_feedback,
    render_game_over,
)

TurnRecord = tuple[list[str], EvaluationResult]


class GameState(TypedDict):
    secret_code: list[str]
    max_attempts: int
    attempts_used: int
    attempts_left: int
    history: list[TurnRecord]
    status: str  # "IN_PROGRESS" | "WON" | "LOST"


def create_game_state(secret_code: list[str], max_attempts: int) -> GameState:
    return {
        "secret_code": secret_code,
        "max_attempts": max_attempts,
        "attempts_used": 0,
        "attempts_left": max_attempts,
        "history": [],
        "status": "IN_PROGRESS",
    }


def process_turn(
    state: GameState, player_guess: list[str], eval_result: EvaluationResult
) -> GameState:
    attempts_used = state["attempts_used"] + 1
    attempts_left = max(0, state["attempts_left"] - 1)
    history = [*state["history"], (player_guess, eval_result)]

    if eval_result["exact_count"] == CODE_LENGTH:
        status = "WON"
    elif attempts_left == 0:
        status = "LOST"
    else:
        status = "IN_PROGRESS"

    return {
        "secret_code": state["secret_code"],
        "max_attempts": state["max_attempts"],
        "attempts_used": attempts_used,
        "attempts_left": attempts_left,
        "history": history,
        "status": status,
    }


def calculate_score(state: GameState, max_attempts: int) -> int:
    if state["status"] != "WON":
        return 0

    partial_bonus = sum(
        ev["exact_count"] * 25 + ev["misplaced_count"] * 15
        for _, ev in state["history"]
    )
    raw_score = 1000 + state["attempts_left"] * 150 - (state["attempts_used"] - 1) * 50 + partial_bonus
    return max(100, raw_score)


def run_single_round() -> None:
    secret_code = generate_secret_code(AVAILABLE_COLORS, CODE_LENGTH, allow_duplicates=True)
    state = create_game_state(secret_code, MAX_ATTEMPTS)

    while state["status"] == "IN_PROGRESS":
        render_board(state["history"], state["attempts_left"])
        guess = get_valid_guess(AVAILABLE_COLORS, CODE_LENGTH)
        eval_result = evaluate_guess(state["secret_code"], guess)
        state = process_turn(state, guess, eval_result)
        render_feedback(eval_result)

    score = calculate_score(state, MAX_ATTEMPTS)
    render_game_over(
        is_won=(state["status"] == "WON"),
        secret_code=state["secret_code"],
        score=score,
        attempts_used=state["attempts_used"],
    )


def run_game() -> None:
    while True:
        run_single_round()
        if not ask_play_again():
            print("Dzięki za grę!")
            break


if __name__ == "__main__":
    run_game()