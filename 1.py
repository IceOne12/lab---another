SIG = 30  # максимальное количество значащих цифр в результирующей мантиссе

def normalize(s):
    """Убрать ведущие нули, вернуть '0' если всё нулевое."""
    i = 0
    while i < len(s) and s[i] == '0':
        i += 1
    return s[i:] if i < len(s) else '0'

def compare_decimal_strings(a, b):
    """Сравнить две неотрицательные строки-целые. Вернуть 1 если a>b, 0 если =, -1 если a<b."""
    a = normalize(a)
    b = normalize(b)
    if len(a) > len(b):
        return 1
    if len(a) < len(b):
        return -1
    if a > b:
        return 1
    if a < b:
        return -1
    return 0

def add_decimal_strings(a, b):
    """Сложение двух неотрицательных целых, возвращает строку без ведущих нулей."""
    a = normalize(a)
    b = normalize(b)
    if len(a) < len(b):
        a, b = b, a
    la, lb = len(a), len(b)
    carry = 0
    res = []
    for i in range(1, la+1):
        da = ord(a[-i]) - 48
        db = ord(b[-i]) - 48 if i <= lb else 0
        s = da + db + carry
        res.append(chr(48 + (s % 10)))
        carry = s // 10
    if carry:
        res.append(chr(48 + carry))
    res_str = ''.join(reversed(res))
    return normalize(res_str)

def sub_decimal_strings(a, b):
    """Вычитание a - b для неотрицательных a, b (строки). Предполагается a >= b."""
    a = normalize(a)
    b = normalize(b)
    if compare_decimal_strings(a, b) < 0:
        raise ValueError("sub_decimal_strings: a < b")
    la, lb = len(a), len(b)
    borrow = 0
    res = []
    for i in range(1, la+1):
        da = ord(a[-i]) - 48
        db = ord(b[-i]) - 48 if i <= lb else 0
        diff = da - db - borrow
        if diff < 0:
            diff += 10
            borrow = 1
        else:
            borrow = 0
        res.append(chr(48 + diff))
    res_str = ''.join(reversed(res))
    return normalize(res_str)

def string_divide_by_2(a):
    """Деление неотрицательной целой строки a на 2. Возвращает (quotient_str, remainder_int)."""
    a = normalize(a)
    if a == '0':
        return '0', 0
    q_digits = []
    carry = 0
    for ch in a:
        cur = carry * 10 + (ord(ch) - 48)
        q_digits.append(chr(48 + (cur // 2)))
        carry = cur % 2
    q = normalize(''.join(q_digits))
    return q, carry

def multiply_decimal_string_by_small(a, m):
    """Умножение неотрицательной целой строки a на малое целое m (m >= 0)."""
    a = normalize(a)
    if a == '0' or m == 0:
        return '0'
    carry = 0
    res = []
    for ch in reversed(a):
        prod = (ord(ch) - 48) * m + carry
        res.append(chr(48 + (prod % 10)))
        carry = prod // 10
    while carry:
        res.append(chr(48 + (carry % 10)))
        carry //= 10
    return ''.join(reversed(res))

def round_half_up_str(num_str, keep):
    """Округление строковой неотрицательной целой num_str до keep значащих цифр (round-half-up)."""
    num_str = normalize(num_str)
    if len(num_str) <= keep:
        return num_str, False
    head = num_str[:keep]
    next_digit = ord(num_str[keep]) - 48
    tail = num_str[keep+1:] if keep+1 < len(num_str) else ''
    round_up = False
    if next_digit > 5:
        round_up = True
    elif next_digit < 5:
        round_up = False
    else:
        if any(ch != '0' for ch in tail):
            round_up = True
        else:
            round_up = True
    if not round_up:
        return head, False
    lst = list(head)
    i = keep - 1
    carry = 1
    while i >= 0 and carry:
        d = ord(lst[i]) - 48
        d += 1
        if d >= 10:
            lst[i] = '0'
            carry = 1
        else:
            lst[i] = chr(48 + d)
            carry = 0
        i -= 1
    rounded = ''.join(lst)
    if carry:
        newfull = '1' + rounded
        return newfull[:keep], True
    return rounded, False

def parse_number(s):
    """Парсит число в формате (zn)m.n E N и возвращает (знак, мантисса, показатель)."""
    s = s.strip().replace(' ', '')
    if s == '':
        raise ValueError("empty string")

    sign = 1
    if s[0] == '+':
        s = s[1:]
    elif s[0] == '-':
        sign = -1
        s = s[1:]

    e_index = -1
    for i, char in enumerate(s):
        if char == 'e' or char == 'E':
            e_index = i
            break

    if e_index != -1:
        mantissa_str = s[:e_index]
        exponent_str = s[e_index+1:]
    else:
        mantissa_str = s
        exponent_str = '0'

    exp_sign = 1
    if exponent_str.startswith('+'):
        exponent_str = exponent_str[1:]
    elif exponent_str.startswith('-'):
        exp_sign = -1
        exponent_str = exponent_str[1:]
    
    exponent = int(exponent_str) * exp_sign if exponent_str else 0

    if '.' in mantissa_str:
        parts = mantissa_str.split('.')
        integer_part = parts[0]
        fractional_part = parts[1]
        mantissa = integer_part + fractional_part
        frac_digits = len(fractional_part)
    else:
        mantissa = mantissa_str
        frac_digits = 0

    mantissa = mantissa.lstrip('0') or '0'
    if mantissa == '0':
        return sign, '0', 0

    actual_exponent = exponent - frac_digits
    return sign, mantissa, actual_exponent

def add_numbers(s1, m1, e1, s2, m2, e2):
    """Сложение двух чисел. Возвращает (знак, мантисса, показатель)."""
    e_min = min(e1, e2)
    e_max = max(e1, e2)
    
    # Если разница показателей больше SIG, меньшее число не влияет на результат
    if e_max - e_min > SIG:
        if e1 > e2:
            return s1, m1, e1
        else:
            return s2, m2, e2

    shift1 = e1 - e_min
    shift2 = e2 - e_min

    shifted_m1 = m1 + '0' * shift1
    shifted_m2 = m2 + '0' * shift2

    if s1 == s2:
        total = add_decimal_strings(shifted_m1, shifted_m2)
        return s1, total, e_min
    else:
        cmp = compare_decimal_strings(shifted_m1, shifted_m2)
        if cmp == 0:
            return 1, '0', 0
        elif cmp > 0:
            diff = sub_decimal_strings(shifted_m1, shifted_m2)
            return s1, diff, e_min
        else:
            diff = sub_decimal_strings(shifted_m2, shifted_m1)
            return s2, diff, e_min

def divide_by_2(sign, mantissa, exp):
    """Деление числа на 2. Возвращает (знак, мантисса, показатель)."""
    if mantissa == '0':
        return sign, '0', exp
    q, r = string_divide_by_2(mantissa)
    if r == 0:
        return sign, q, exp
    else:
        new_m = multiply_decimal_string_by_small(mantissa, 5)
        new_e = exp - 1
        return sign, new_m, new_e

def main():
    """Основная функция для ввода чисел и вывода среднего арифметического."""
    print("Ввод чисел в форматах:")
    print(" целое (12345, +12345 или -12345) или")
    print(" экспоненциальная нотация (+0.25E+1 или -1.234e-3)\n")

    try:
        a_str = input("Введите первое число: ")
        b_str = input("Введите второе число: ")

        s1, m1, e1 = parse_number(a_str)
        s2, m2, e2 = parse_number(b_str)

        s_sum, m_sum, e_sum = add_numbers(s1, m1, e1, s2, m2, e2)
        s_avg, m_avg, e_avg = divide_by_2(s_sum, m_sum, e_sum)

        # Округление до SIG значащих цифр при необходимости
        if len(m_avg) > SIG:
            m_rounded, carry = round_half_up_str(m_avg, SIG)
            if carry:
                e_avg += 1
            m_output = m_rounded
        else:
            m_output = m_avg

        # Удаление незначащих нулей
        m_output = m_output.rstrip('0') or '0'
        
        # Вычисление итогового порядка
        N = e_avg + len(m_output)
        
        # Определение знака для вывода
        sign_char = '+' if s_avg == 1 else '-'
        
        print(f"\nСреднее арифметическое:")
        print(f"{sign_char}0.{m_output}E{N}")

    except Exception as e:
        print("Ошибка при обработке ввода:", e)

if __name__ == "__main__":
    main()