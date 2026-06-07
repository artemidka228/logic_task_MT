from multitape_mt import MultiTapeTuringMachine


def get_fibonacci_multitape_mt() -> MultiTapeTuringMachine:
    transitions = {}

    def add_t(state_in, t1_in, t2_in, t3_in, state_out, t1_out, t2_out, t3_out, d1, d2, d3):
        transitions[(state_in, (t1_in, t2_in, t3_in))] = (state_out, (t1_out, t2_out, t3_out), (d1, d2, d3))

    # потребляем первую 1 из n, записываем 1 на ленту 2
    add_t('q_start', '1', '_', '_', 'q_check_23', '_', '1', '_', 'R', 'R', 'N')
    add_t('q_start', '_', '_', '_', 'q_acc', '_', '_', '_', 'N', 'N', 'N')  # если n=0

    # проверка цикла, добавлять ли T2 к T3
    add_t('q_check_23', '1', '_', '_', 'q_rewind_T2', '_', '_', '_', 'R', 'N', 'N')
    add_t('q_check_23', '_', '_', '_', 'q_acc', '_', '_', '_', 'N', 'N', 'N')

    # проверка цикла, добавлять ли T3 к T2
    add_t('q_check_32', '1', '_', '_', 'q_rewind_T3', '_', '_', '_', 'R', 'N', 'N')
    add_t('q_check_32', '_', '_', '_', 'q_acc', '_', '_', '_', 'N', 'N', 'N')

    # генерация переходов для сложения
    for t1 in ('1', '_'):
        for t3 in ('1', '_'):
            # перемотка ленты 2 влево до начала числа
            add_t('q_rewind_T2', t1, '_', t3, 'q_rewind_T2_loop', t1, '_', t3, 'N', 'L', 'N')
            add_t('q_rewind_T2_loop', t1, '1', t3, 'q_rewind_T2_loop', t1, '1', t3, 'N', 'L', 'N')
            add_t('q_rewind_T2_loop', t1, '_', t3, 'q_add_23', t1, '_', t3, 'N', 'R', 'N')

        # копирование единиц с ленты 2 в конец ленты 3
        add_t('q_add_23', t1, '1', '_', 'q_add_23', t1, '1', '1', 'N', 'R', 'R')
        add_t('q_add_23', t1, '_', '_', 'q_check_32', t1, '_', '_', 'N', 'N', 'N')

        for t2 in ('1', '_'):
            # перемотка ленты 3 влево до начала числа
            add_t('q_rewind_T3', t1, t2, '_', 'q_rewind_T3_loop', t1, t2, '_', 'N', 'N', 'L')
            add_t('q_rewind_T3_loop', t1, t2, '1', 'q_rewind_T3_loop', t1, t2, '1', 'N', 'N', 'L')
            add_t('q_rewind_T3_loop', t1, t2, '_', 'q_add_32', t1, t2, '_', 'N', 'N', 'R')

        # копирование единиц с ленты 3 в конец ленты 2
        add_t('q_add_32', t1, '_', '1', 'q_add_32', t1, '1', '1', 'N', 'R', 'R')
        add_t('q_add_32', t1, '_', '_', 'q_check_23', t1, '_', '_', 'N', 'N', 'N')

    # собираем множество всех использованных состояний
    all_states = set(s for (s, _) in transitions.keys()).union({'q_acc'})

    return MultiTapeTuringMachine(
        num_tapes=3,
        states=all_states,
        alphabet={'1', '_'},
        blank_symbol='_',
        initial_state='q_start',
        final_states={'q_acc'},
        transitions=transitions
    )