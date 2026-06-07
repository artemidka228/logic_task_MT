from standard_mt import StandardTuringMachine
from multitape_mt import MultiTapeTuringMachine


def get_unary_sum_standard_mt() -> StandardTuringMachine:
    return StandardTuringMachine(
        states={'q0', 'q1', 'q2', 'q3', 'q_clean', 'q_acc'},
        alphabet={'1', '+', '_'},
        blank_symbol='_',
        initial_state='q0',
        final_states={'q_acc'},
        transitions={
            ('q0', '1'): ('q0', '1', 'R'),
            ('q0', '+'): ('q1', '1', 'R'),
            ('q0', '_'): ('q_clean', '_', 'L'),

            ('q1', '1'): ('q1', '1', 'R'),
            ('q1', '+'): ('q1', '+', 'R'),
            ('q1', '_'): ('q2', '_', 'L'),

            ('q2', '1'): ('q3', '_', 'L'),

            ('q3', '1'): ('q3', '1', 'L'),
            ('q3', '+'): ('q3', '+', 'L'),
            ('q3', '_'): ('q0', '_', 'R'),

            ('q_clean', '1'): ('q_clean', '1', 'L'),
            ('q_clean', '_'): ('q_acc', '_', 'R'),
        }
    )


def get_unary_sum_multitape_mt() -> MultiTapeTuringMachine:
    return MultiTapeTuringMachine(
        num_tapes=2,
        states={'q0', 'q_acc'},
        alphabet={'1', '+', '_'},
        blank_symbol='_',
        initial_state='q0',
        final_states={'q_acc'},
        transitions={
            ('q0', ('1', '_')): ('q0', ('1', '1'), ('R', 'R')),
            ('q0', ('+', '_')): ('q0', ('+', '_'), ('R', 'N')),
            ('q0', ('_', '_')): ('q_acc', ('_', '_'), ('N', 'N'))
        }
    )