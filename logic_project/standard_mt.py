from typing import Dict, Tuple, Set, Optional


class StandardTuringMachine:
    def __init__(
            self,
            states: Set[str],
            alphabet: Set[str],
            blank_symbol: str,
            initial_state: str,
            final_states: Set[str],
            transitions: Dict[Tuple[str, str], Tuple[str, str, str]]
    ):
        self.states = states
        self.alphabet = alphabet
        self.blank_symbol = blank_symbol
        self.initial_state = initial_state
        self.final_states = final_states
        self.transitions = transitions

    def run(self, input_tape: str) -> str:
        tape = {i: char for i, char in enumerate(input_tape)}
        head = 0
        state = self.initial_state

        while state not in self.final_states:
            symbol = tape.get(head, self.blank_symbol)
            if (state, symbol) not in self.transitions:
                raise ValueError(f"нет перехода для состояния {state} и символа {symbol}")

            new_state, new_symbol, direction = self.transitions[(state, symbol)]

            tape[head] = new_symbol
            state = new_state

            if direction == 'R':
                head += 1
            elif direction == 'L':
                head -= 1

        if not tape:
            return ""

        min_idx = min(tape.keys())
        max_idx = max(tape.keys())
        result = "".join(tape.get(i, self.blank_symbol) for i in range(min_idx, max_idx + 1))
        return result.strip(self.blank_symbol)