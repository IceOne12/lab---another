SIG = 30
MAX_EXP = 5

def remove_trailing_zeros(s: str) -> str:
    """Убрать хвостовые незначащие нули."""
    i = len(s) - 1
    while i >= 0 and s[i] == '0':
        i -= 1
    return s[:i+1] if i >= 0 else '0'

def adjust_exponent(exponent: int) -> int:
    """Проверяет и корректирует экспоненту, чтобы она была в пределах MAX_EXP цифр."""
    if len(str(abs(exponent))) > MAX_EXP:
        max_val = 10**MAX_EXP - 1
        if exponent > 0:
            return max_val
        else:
            return -max_val
    return exponent

def multiply_strings(a: str, b: str, verbose: bool = False) -> str:
    """Умножение двух больших чисел в виде строк."""
    if verbose:
        print(f"  УМНОЖЕНИЕ МАНТИСС: '{a}' × '{b}'")
    
    if a == "0" or b == "0":
        if verbose:
            print(f"  Один из множителей равен 0 → результат 0")
        return "0"
    
    digits1 = [int(d) for d in a]
    digits2 = [int(d) for d in b]
    
    if verbose:
        print(f"  Цифры первого числа: {digits1}")
        print(f"  Цифры второго числа: {digits2}")
    
    result = [0] * (len(digits1) + len(digits2))
    
    # Умножение в столбик
    for i in range(len(digits1)-1, -1, -1):
        carry = 0
        for j in range(len(digits2)-1, -1, -1):
            pos = i + j + 1
            product = digits1[i] * digits2[j] + result[pos] + carry
            result[pos] = product % 10
            carry = product // 10
        
        if carry > 0:
            result[i] += carry
    
    result_str = ''.join(str(d) for d in result)
    result_str_clean = result_str.lstrip('0')
    final_result = result_str_clean if result_str_clean else '0'
    
    if verbose:
        print(f"  Результат умножения (с ведущими нулями): {result_str}")
        print(f"  После удаления ведущих нулей: {final_result}")
        print(f"  Длина результата: {len(final_result)} цифр")
    
    return final_result

def round_mantissa(mantissa: str, sig: int, verbose: bool = False) -> tuple:
    """Округление мантиссы до sig значащих цифр."""
    if len(mantissa) <= sig:
        if verbose:
            print(f"  Длина мантиссы ({len(mantissa)}) ≤ {sig} → округление не требуется")
        return mantissa, 0
    
    if verbose:
        print(f"  ОКРУГЛЕНИЕ: мантисса {mantissa} (длина {len(mantissa)}) > {sig}")
    
    head = mantissa[:sig]
    next_digit = int(mantissa[sig])
    tail = mantissa[sig+1:]
    
    if verbose:
        print(f"  Первые {sig} цифр: {head}")
        print(f"  Следующая цифра (позиция {sig}): {next_digit}")
        print(f"  Остальные цифры: {tail}")
    
    if next_digit < 5:
        if verbose:
            print(f"  Следующая цифра {next_digit} < 5 → просто отбрасываем")
        return head, 0
    elif next_digit > 5:
        if verbose:
            print(f"  Следующая цифра {next_digit} > 5 → округляем вверх")
        # Округление вверх
        lst = list(head)
        i = len(lst) - 1
        carry = 1
        while i >= 0 and carry:
            d = int(lst[i]) + carry
            if d == 10:
                lst[i] = '0'
                carry = 1
            else:
                lst[i] = str(d)
                carry = 0
            i -= 1
        
        if carry:
            rounded = '1' + ''.join(lst)
            if verbose:
                print(f"  Произошло переполнение: {head} + 1 = {rounded}")
            if len(rounded) > len(head):
                if verbose:
                    print(f"  Длина увеличилась → смещаем порядок на +1")
                return rounded[1:], 1
        rounded_str = ''.join(lst)
        if verbose:
            print(f"  Округленный результат: {rounded_str}")
        return rounded_str, 0
    else:
        # next_digit == 5
        if any(ch != '0' for ch in tail):
            if verbose:
                print(f"  Следующая цифра = 5, после нее есть ненулевые цифры → округляем вверх")
            lst = list(head)
            i = len(lst) - 1
            carry = 1
            while i >= 0 and carry:
                d = int(lst[i]) + carry
                if d == 10:
                    lst[i] = '0'
                    carry = 1
                else:
                    lst[i] = str(d)
                    carry = 0
                i -= 1
            
            if carry:
                rounded = '1' + ''.join(lst)
                if verbose:
                    print(f"  Произошло переполнение: {head} + 1 = {rounded}")
                if len(rounded) > len(head):
                    if verbose:
                        print(f"  Длина увеличилась → смещаем порядок на +1")
                    return rounded[1:], 1
            rounded_str = ''.join(lst)
            if verbose:
                print(f"  Округленный результат: {rounded_str}")
            return rounded_str, 0
        else:
            last_digit = int(head[-1])
            if last_digit % 2 == 1:
                if verbose:
                    print(f"  Следующая цифра = 5, после нее только нули, последняя цифра {last_digit} нечетная → округляем вверх")
                lst = list(head)
                i = len(lst) - 1
                carry = 1
                while i >= 0 and carry:
                    d = int(lst[i]) + carry
                    if d == 10:
                        lst[i] = '0'
                        carry = 1
                    else:
                        lst[i] = str(d)
                        carry = 0
                    i -= 1
                
                if carry:
                    rounded = '1' + ''.join(lst)
                    if verbose:
                        print(f"  Произошло переполнение: {head} + 1 = {rounded}")
                    if len(rounded) > len(head):
                        if verbose:
                            print(f"  Длина увеличилась → смещаем порядок на +1")
                        return rounded[1:], 1
                rounded_str = ''.join(lst)
                if verbose:
                    print(f"  Округленный результат: {rounded_str}")
                return rounded_str, 0
            else:
                if verbose:
                    print(f"  Следующая цифра = 5, после нее только нули, последняя цифра {last_digit} четная → не округляем")
                return head, 0

def parse_real_number(num_str: str, verbose: bool = False) -> tuple:
    """Парсит действительное число в формате (zn)m.n Е N."""
    if verbose:
        print(f"\nРАЗБОР ДЕЙСТВИТЕЛЬНОГО ЧИСЛА: '{num_str}'")
    
    num_str = num_str.strip().replace('Е', 'E').replace('е', 'E')
    
    sign = 1
    if num_str.startswith('-'):
        sign = -1
        num_str = num_str[1:]
        if verbose:
            print(f"  Знак: отрицательный (-)")
    elif num_str.startswith('+'):
        num_str = num_str[1:]
        if verbose:
            print(f"  Знак: положительный (+) - по умолчанию")
    else:
        if verbose:
            print(f"  Знак: положительный (+) - не указан")
    
    if 'E' in num_str:
        mantissa_part, exp_part = num_str.split('E', 1)
        mantissa_part = mantissa_part.strip()
        exp_part = exp_part.strip()
        if verbose:
            print(f"  Найдена экспонента: мантисса='{mantissa_part}', порядок='{exp_part}'")
    else:
        mantissa_part = num_str.strip()
        exp_part = '0'
        if verbose:
            print(f"  Экспонента не указана → порядок = 0")
    
    exp_sign = 1
    if exp_part.startswith('-'):
        exp_sign = -1
        exp_part = exp_part[1:]
        if verbose:
            print(f"  Знак порядка: отрицательный")
    elif exp_part.startswith('+'):
        exp_part = exp_part[1:]
        if verbose:
            print(f"  Знак порядка: положительный")
    else:
        if verbose:
            print(f"  Знак порядка: положительный - не указан")
    
    if not exp_part.replace('-', '').replace('+', '').isdigit():
        raise ValueError("Некорректный формат экспоненты")
    
    exponent = int(exp_part) * exp_sign
    
    if verbose:
        print(f"  Числовое значение порядка: {exponent}")
    
    if len(str(abs(exponent))) > MAX_EXP:
        raise ValueError(f"Экспонента слишком длинная (максимум {MAX_EXP} цифр)")
    
    mantissa_part = mantissa_part.replace(',', '.')
    
    if '.' in mantissa_part:
        integer_part, fractional_part = mantissa_part.split('.', 1)
        if verbose:
            print(f"  Мантисса с точкой: целая часть='{integer_part}', дробная='{fractional_part}'")
        
        if not ((integer_part.isdigit() or integer_part == '') and fractional_part.isdigit()):
            raise ValueError("Некорректный формат мантиссы")
        
        mantissa = (integer_part + fractional_part)
        if verbose:
            print(f"  Объединенная мантисса: '{mantissa}'")
        
        exponent -= len(fractional_part)
        if verbose:
            print(f"  Корректировка порядка: {exponent + len(fractional_part)} - {len(fractional_part)} = {exponent}")
    else:
        if not mantissa_part.isdigit() and mantissa_part != '':
            raise ValueError("Некорректный формат мантиссы")
        
        mantissa = mantissa_part
        if verbose:
            print(f"  Мантисса без точки: '{mantissa}'")
    
    mantissa = mantissa.lstrip('0')
    if not mantissa:
        mantissa = '0'
    
    if verbose:
        print(f"  Мантисса без ведущих нулей: '{mantissa}'")
        print(f"  Длина мантиссы: {len(mantissa)} цифр")
    
    if len(mantissa) > SIG:
        raise ValueError(f"Мантисса слишком длинная (максимум {SIG} значащих цифр)")
    
    if verbose:
        print(f"  ИТОГ разбора: знак={sign}, мантисса='{mantissa}', порядок={exponent}")
    
    return sign, mantissa, exponent

def parse_integer(num_str: str, verbose: bool = False) -> tuple:
    """Парсит целое число длиной до 30 цифр."""
    if verbose:
        print(f"\nРАЗБОР ЦЕЛОГО ЧИСЛА: '{num_str}'")
    
    num_str = num_str.strip()
    
    sign = 1
    if num_str.startswith('-'):
        sign = -1
        num_str = num_str[1:]
        if verbose:
            print(f"  Знак: отрицательный (-)")
    elif num_str.startswith('+'):
        num_str = num_str[1:]
        if verbose:
            print(f"  Знак: положительный (+) - указан")
    else:
        if verbose:
            print(f"  Знак: положительный (+) - не указан")
    
    if not num_str.isdigit():
        raise ValueError("Целое число должно содержать только цифры")
    
    if verbose:
        print(f"  Число состоит только из цифр: OK")
    
    if len(num_str) > SIG:
        raise ValueError(f"Целое число слишком длинное (максимум {SIG} цифр)")
    
    if verbose:
        print(f"  Длина числа ({len(num_str)}) ≤ {SIG}: OK")
    
    mantissa = num_str.lstrip('0')
    if not mantissa:
        mantissa = '0'
    
    if verbose:
        print(f"  Мантисса без ведущих нулей: '{mantissa}'")
        print(f"  ИТОГ разбора: знак={sign}, мантисса='{mantissa}'")
    
    return sign, mantissa

def multiply_real_by_integer(real_num_str: str, int_num_str: str, verbose: bool = True) -> str:
    """Умножает действительное число на целое."""
    if verbose:
        print("=" * 70)
        print("НАЧАЛО ВЫЧИСЛЕНИЙ")
        print("=" * 70)
    
    # Шаг 1: Разбор входных данных
    if verbose:
        print("\nШаг 1: РАЗБОР ВХОДНЫХ ДАННЫХ")
    
    real_sign, real_mantissa, real_exponent = parse_real_number(real_num_str, verbose)
    int_sign, int_mantissa = parse_integer(int_num_str, verbose)
    
    # Шаг 2: Определение знака результата
    if verbose:
        print("\nШаг 2: ОПРЕДЕЛЕНИЕ ЗНАКА РЕЗУЛЬТАТА")
        print(f"  Знак действительного числа: {real_sign} ({'+' if real_sign > 0 else '-'})")
        print(f"  Знак целого числа: {int_sign} ({'+' if int_sign > 0 else '-'})")
    
    result_sign = '-' if real_sign * int_sign < 0 else '+'
    
    if verbose:
        print(f"  Знак результата: {result_sign} ({real_sign} × {int_sign} = {real_sign * int_sign})")
    
    # Шаг 3: Проверка на ноль
    if verbose:
        print("\nШаг 3: ПРОВЕРКА НА НУЛЬ")
        print(f"  Мантисса действительного числа: '{real_mantissa}'")
        print(f"  Мантисса целого числа: '{int_mantissa}'")
    
    if real_mantissa == '0' or int_mantissa == '0':
        if verbose:
            print(f"  Один из множителей равен 0 → результат 0")
            print("\nИТОГ: +0.0E+0")
        return f"+0.0E+0"
    
    if verbose:
        print(f"  Оба множителя ненулевые → продолжаем вычисления")
    
    # Шаг 4: Умножение мантисс
    if verbose:
        print("\nШаг 4: УМНОЖЕНИЕ МАНТИСС")
        print(f"  Исходный порядок действительного числа: {real_exponent}")
    
    result_mantissa = multiply_strings(real_mantissa, int_mantissa, verbose)
    result_exponent = real_exponent
    
    if verbose:
        print(f"  Результат умножения мантисс: '{result_mantissa}'")
        print(f"  Промежуточный порядок: {result_exponent}")
    
    # Шаг 5: Нормализация
    if verbose:
        print("\nШаг 5: НОРМАЛИЗАЦИЯ")
        print(f"  Текущая форма: {result_mantissa} × 10^{result_exponent}")
    
    if result_mantissa != '0':
        old_exponent = result_exponent
        result_exponent += len(result_mantissa)
        if verbose:
            print(f"  Нормализация к виду 0.xxx:")
            print(f"  Длина мантиссы: {len(result_mantissa)}")
            print(f"  Новый порядок: {old_exponent} + {len(result_mantissa)} = {result_exponent}")
            print(f"  Нормализованная форма: 0.{result_mantissa} × 10^{result_exponent}")
    
    # Шаг 6: Округление если нужно
    if verbose:
        print("\nШаг 6: ПРОВЕРКА НА ОКРУГЛЕНИЕ")
        print(f"  Длина мантиссы: {len(result_mantissa)} цифр")
        print(f"  Максимальная длина: {SIG} цифр")
    
    if len(result_mantissa) > SIG:
        if verbose:
            print(f"  Требуется округление до {SIG} значащих цифр")
        rounded_mantissa, exponent_shift = round_mantissa(result_mantissa, SIG, verbose)
        result_mantissa = rounded_mantissa
        result_exponent += exponent_shift
        if verbose:
            print(f"  Округленная мантисса: '{result_mantissa}'")
            if exponent_shift != 0:
                print(f"  Смещение порядка из-за округления: +{exponent_shift}")
                print(f"  Новый порядок: {result_exponent - exponent_shift} + {exponent_shift} = {result_exponent}")
    else:
        if verbose:
            print(f"  Округление не требуется (длина ≤ {SIG})")
    
    # Шаг 7: Уборка незначащих нулей
    if verbose:
        print("\nШаг 7: УДАЛЕНИЕ НЕЗНАЧАЩИХ НУЛЕЙ")
        print(f"  Мантисса до очистки: '{result_mantissa}'")
    
    result_mantissa = remove_trailing_zeros(result_mantissa)
    
    if verbose:
        print(f"  Мантисса после очистки: '{result_mantissa}'")
    
    # Шаг 8: Корректировка экспоненты
    if verbose:
        print("\nШаг 8: КОРРЕКТИРОВКА ЭКСПОНЕНТЫ")
        print(f"  Текущий порядок: {result_exponent}")
        print(f"  Количество цифр в порядке: {len(str(abs(result_exponent)))}")
        print(f"  Максимум: {MAX_EXP} цифр")
    
    old_exp = result_exponent
    result_exponent = adjust_exponent(result_exponent)
    
    if verbose and old_exp != result_exponent:
        print(f"  Порядок скорректирован: {old_exp} → {result_exponent}")
    elif verbose:
        print(f"  Корректировка не требуется")
    
    # Шаг 9: Форматирование результата
    if verbose:
        print("\nШаг 9: ФОРМАТИРОВАНИЕ РЕЗУЛЬТАТА")
    
    if result_exponent >= 0:
        exp_sign = '+'
    else:
        exp_sign = ''
    
    final_result = f"{result_sign}0.{result_mantissa}E{exp_sign}{result_exponent}"
    
    if verbose:
        print(f"  Знак результата: {result_sign}")
        print(f"  Мантисса: {result_mantissa}")
        print(f"  Порядок: {exp_sign}{result_exponent}")
        print(f"\n{'='*70}")
        print(f"ФИНАЛЬНЫЙ РЕЗУЛЬТАТ: {final_result}")
        print(f"{'='*70}")
    
    return final_result

def nastnum_input():
    """Основная функция для ввода и умножения."""
    print("=" * 70)
    print("УМНОЖЕНИЕ ДЕЙСТВИТЕЛЬНОГО ЧИСЛА НА ЦЕЛОЕ")
    print("=" * 70)
    print("Формат действительного числа: (zn)m.n Е N")
    print("  где: zn - знак (+ или -), m.n - мантисса,")
    print("        Е - разделитель, N - порядок")
    print(f"  Ограничения: мантисса до {SIG} значащих цифр,")
    print(f"               порядок до {MAX_EXP} цифр")
    print(f"Целое число: до {SIG} цифр")
    print("=" * 70)
    
    try:
        # Ввод действительного числа
        real_input = input("\nВведите действительное число: ")
        
        # Ввод целого числа
        int_input = input("Введите целое число: ")
        
        result = multiply_real_by_integer(real_input, int_input, verbose=True)
        
    except ValueError as e:
        print(f"\n❌ ОШИБКА ВАЛИДАЦИИ: {e}")
    except Exception as e:
        print(f"\n❌ НЕИЗВЕСТНАЯ ОШИБКА: {e}")

if __name__ == "__main__":
    nastnum_input()
