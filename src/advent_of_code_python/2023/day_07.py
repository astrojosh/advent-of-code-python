"""Module for implementing the solution to the problem set on day 7."""


def card_to_value(card: str, jokers: bool) -> int:
    if card.isdigit():
        return int(card)
    if jokers and card == "J":
        return 1
    card_values = {"T": 10, "J": 11, "Q": 12, "K": 13, "A": 14}
    return card_values[card]


def calculate_highest_card_combo(values: list[int]) -> int:
    if len(values) == 0:
        return 0
    return max(values.count(value) for value in values)


def score_hand_type(values: list[int]) -> int:
    num_cards = len(values)
    num_unique_cards = len(set(values))
    highest_card_combo = calculate_highest_card_combo(values)

    five_of_a_kind = num_unique_cards in [0, 1]
    if five_of_a_kind:
        return 7

    four_of_a_kind = num_unique_cards == 2 and highest_card_combo == num_cards - 1
    if four_of_a_kind:
        return 6

    full_house = num_unique_cards == 2 and highest_card_combo == num_cards - 2
    if full_house:
        return 5

    three_of_a_kind = num_unique_cards == 3 and highest_card_combo == num_cards - 2
    if three_of_a_kind:
        return 4

    two_of_a_kind = num_unique_cards == 3 and highest_card_combo == num_cards - 3
    if two_of_a_kind:
        return 3

    one_pair = num_unique_cards == 4
    if one_pair:
        return 2

    high_card = num_unique_cards == 5
    if high_card:
        return 1

    raise ValueError("Unknown hand type")


def score_hand(hand: str, jokers: bool) -> list[int]:
    card_values = [card_to_value(card, jokers) for card in hand]

    if jokers:
        non_joker_cards = [value for value in card_values if value != 1]
        hand_type_score = score_hand_type(non_joker_cards)
    else:
        hand_type_score = score_hand_type(card_values)

    return [hand_type_score, *card_values]


def total_winnings(input_data: str, jokers: bool = False) -> int:
    hands, bids = zip(*[line.split(" ") for line in input_data.splitlines()])
    scores = [score_hand(hand, jokers) for hand in hands]
    ordered_bids = [int(bid) for _, bid in sorted(zip(scores, bids))]
    return sum((rank + 1) * bid for rank, bid in enumerate(ordered_bids))


def part_1_answer(input_data: str) -> int:
    return total_winnings(input_data)


def part_2_answer(input_data: str) -> int:
    return total_winnings(input_data, jokers=True)
