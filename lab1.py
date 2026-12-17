import struct
import math

def float_to_bits(x: float) -> str:
    return ''.join(f'{b:08b}' for b in struct.pack('>d', x))

def parse_float(x: float):
    bits = struct.unpack('>Q', struct.pack('>d', x))[0]
    sign = (bits >> 63) & 1
    exponent = (bits >> 52) & 0x7FF
    mantissa = bits & 0xFFFFFFFFFFFFF
    return sign, exponent, mantissa

def reconstruct(sign: int, exponent: int, mantissa: int) -> float:
    if exponent == 0:
        if mantissa == 0:
            value = 0.0
        else:
            value = mantissa * (2.0 ** -1074)
    elif exponent == 0x7FF:
        return float('inf') if mantissa == 0 else float('nan')
    else:
        value = (1.0 + mantissa / (2.0 ** 52)) * (2.0 ** (exponent - 1023))
    return -value if sign else value

def print_info(x: float, label: str):
    sign, exp, mant = parse_float(x)
    bits = float_to_bits(x)
    restored = reconstruct(sign, exp, mant)
    real_exp = exp - 1023 if exp != 0 else -1022
    print(f"{label}")
    print(f"  значение      : {x!r}")
    print(f"  биты          : {bits}")
    print(f"  знак          : {sign}")
    print(f"  экспонента    : {exp} (смещённая), {real_exp} (реальная)")
    print(f"  мантисса      : {mant} (0x{mant:013x})")
    print(f"  восстановлено : {restored!r}")
    print(f"  равно исходному: {restored == x}")
    print()

#Последовательность 1: 1 + 1/(10^n)
print("=" * 70)
print("Последовательность 1: 1 + 1/(10^n)")
print("=" * 70)
n = 0
while True:
    value = 1.0 + 1.0 / (10 ** n)
    print_info(value, f"n = {n}")
    if value == 1.0:
        print(f"*** Остановка: при n = {n} результат равен 1 ***\n")
        break
    n += 1

#Последовательность 2: 1 + 1/(2^k)
print("=" * 70)
print("Последовательность 2: 1 + 1/(2^k)")
print("=" * 70)
k = 0
while True:
    value = 1.0 + 1.0 / (2 ** k)
    print_info(value, f"k = {k}")
    if value == 1.0:
        print(f"*** Остановка: при k = {k} результат равен 1 ***\n")
        break
    k += 1
