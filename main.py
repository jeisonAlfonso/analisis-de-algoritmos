import sys
import time

def calculate_avg_std_iter(numbers):
    """
    Calcula el promedio y la desviación estándar de una lista de números
    El promedio se calcula como la suma de los números dividido por la cantidad de números
    La desviación estándar se calcula como la raíz cuadrada de la suma de la diferencia de cada número
        con el promedio al cuadrado dividido por la cantidad de números
    """
    # TODO: implementar la función, ** sirve en python para elevar a una potencia
    if not numbers:
        raise ValueError("La lista de números no puede estar vacía")

    n = len(numbers)
    S = 0
    Q = 0

    for number in numbers:
        S += number
        Q += number * number

    avg = S / n
    std = ((Q / n) - (avg * avg)) ** 0.5
    return avg, std


def calculate_avg_std_DYV(numbers):
    # Recuerde que en pseudocódigo los indices irian de 1 a |numbers|
    if not numbers:
        raise ValueError("La lista de números no puede estar vacía")

    n, S, Q = calculate_avg_std_DYV_aux(numbers, 0, len(numbers)-1)
    avg = S / n
    std = ((Q / n) - (avg * avg)) ** 0.5
    return avg, std

def calculate_avg_std_DYV_aux(numbers, b, e):
    # TODO: implementar la función
    # Debe retornar los 3 valores n, S, Q
    # n: cantidad de números
    # S: suma de los números
    # Q: suma de los números al cuadrado

    if b == e:
        value = numbers[b]
        return 1, value, value * value

    middle = (b + e) // 2
    n_left, S_left, Q_left = calculate_avg_std_DYV_aux(numbers, b, middle)
    n_right, S_right, Q_right = calculate_avg_std_DYV_aux(numbers, middle + 1, e)

    n = n_left + n_right
    S = S_left + S_right
    Q = Q_left + Q_right

    return n, S, Q


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python main.py <input_file>")
        sys.exit(1)

    file = sys.argv[1]

    with open(file, 'r') as f:
        # file should be a one line of numbers separated by space to convert to list
        numbers = list(map(int, f.readline().split()))
        print(f'Cantidad de números: {len(numbers)}')
        # start time useing perf_counter
        start = time.perf_counter()
        avg, std = calculate_avg_std_iter(numbers)
        end = time.perf_counter()
        print(f'tiempo de ejecución: {end - start}')
        print(f'Promedio: {avg} desviación estándar: {std} ')
        start_dyv = time.perf_counter()
        avg_dyv, std_dyv = calculate_avg_std_DYV(numbers)
        end_dyv = time.perf_counter()
        print(f'tiempo de ejecución DYV: {end_dyv - start_dyv}')
        print(f'Promedio dyv: {avg_dyv} desviación estándar: {std_dyv} ')
