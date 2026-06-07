from typing import Dict, Tuple, Set, List


class MultiTapeTuringMachine:
    def __init__(
            self,
            num_tapes: int,
            states: Set[str],
            alphabet: Set[str],
            blank_symbol: str,
            initial_state: str,
            final_states: Set[str],
            transitions: Dict[Tuple[str, Tuple[str, ...]], Tuple[str, Tuple[str, ...], Tuple[str, ...]]]
    ):
        self.num_tapes = num_tapes
        self.states = states
        self.alphabet = alphabet
        self.blank_symbol = blank_symbol
        self.initial_state = initial_state
        self.final_states = final_states
        self.transitions = transitions

    def run(self, input_tapes: List[str]) -> List[str]:
        tapes = [{i: char for i, char in enumerate(tape)} for tape in input_tapes]
        while len(tapes) < self.num_tapes:
            tapes.append({})

        heads = [0] * self.num_tapes
        state = self.initial_state

        while state not in self.final_states:
            symbols = tuple(tapes[i].get(heads[i], self.blank_symbol) for i in range(self.num_tapes))

            if (state, symbols) not in self.transitions:
                raise ValueError(f"Нет перехода для состояния '{state}' и символов {symbols}")

            new_state, new_symbols, directions = self.transitions[(state, symbols)]

            for i in range(self.num_tapes):
                tapes[i][heads[i]] = new_symbols[i]
                if directions[i] == 'R':
                    heads[i] += 1
                elif directions[i] == 'L':
                    heads[i] -= 1

            state = new_state

        results = []
        for tape in tapes:
            if not tape:
                results.append("")
                continue
            min_idx, max_idx = min(tape.keys()), max(tape.keys())
            res = "".join(tape.get(i, self.blank_symbol) for i in range(min_idx, max_idx + 1))
            results.append(res.strip(self.blank_symbol))

        return results