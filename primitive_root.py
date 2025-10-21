"""
原始根を求めるプログラム
Primitive Root Calculator

原始根(primitive root)とは、ある整数nに対して、
その累乗がnを法とする既約剰余類をすべて生成する数のことです。
"""

import math
from typing import List, Optional


def gcd(a: int, b: int) -> int:
    """最大公約数を求める (ユークリッドの互除法)"""
    while b:
        a, b = b, a % b
    return a


def euler_totient(n: int) -> int:
    """
    オイラーのトーシェント関数 φ(n) を計算する
    φ(n) = nと互いに素な n 以下の正の整数の個数
    """
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    if n > 1:
        result -= result // n
    return result


def prime_factors(n: int) -> List[int]:
    """nの素因数を求める（重複なし）"""
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def power_mod(base: int, exp: int, mod: int) -> int:
    """
    繰り返し二乗法による累乗の mod 計算
    (base^exp) % mod を効率的に計算
    """
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp = exp >> 1
        base = (base * base) % mod
    return result


def is_primitive_root(g: int, n: int) -> bool:
    """
    g が n の原始根かどうかを判定する

    g が原始根 ⇔ g^φ(n) ≡ 1 (mod n) かつ
                  φ(n) の真の約数 d に対して g^d ≢ 1 (mod n)
    """
    if gcd(g, n) != 1:
        return False

    phi = euler_totient(n)

    # φ(n) の素因数を取得
    factors = prime_factors(phi)

    # すべての φ(n)/p (p: φ(n)の素因数) に対して g^(φ(n)/p) ≢ 1 (mod n) を確認
    for p in factors:
        if power_mod(g, phi // p, n) == 1:
            return False

    return True


def find_all_primitive_roots(n: int) -> List[int]:
    """
    n の原始根をすべて求める

    注意: 原始根が存在するのは n = 1, 2, 4, p^k, 2p^k (pは奇素数, k≥1) の場合のみ
    """
    primitive_roots = []

    for g in range(1, n):
        if is_primitive_root(g, n):
            primitive_roots.append(g)

    return primitive_roots


def find_smallest_primitive_root(n: int) -> Optional[int]:
    """n の最小の原始根を求める"""
    for g in range(1, n):
        if is_primitive_root(g, n):
            return g
    return None


def has_primitive_root(n: int) -> bool:
    """
    n が原始根を持つかどうかを判定する
    原始根が存在するのは n = 1, 2, 4, p^k, 2p^k (pは奇素数, k≥1) の場合のみ
    """
    if n == 1 or n == 2 or n == 4:
        return True

    # n が偶数の場合、n = 2p^k の形かチェック
    if n % 2 == 0:
        n //= 2
        if n % 2 == 0:  # 4で割り切れる場合は原始根なし
            return False

    # n が素数の累乗かチェック
    for p in range(2, int(n**0.5) + 1):
        if n % p == 0:
            while n % p == 0:
                n //= p
            return n == 1

    return True  # n が素数の場合


def main():
    """メイン関数 - 使用例"""
    print("=" * 60)
    print("原始根計算プログラム (Primitive Root Calculator)")
    print("=" * 60)

    # テストケース
    test_cases = [3, 5, 7, 10, 11, 14, 18, 23]

    for n in test_cases:
        print(f"\nn = {n}")
        print(f"φ({n}) = {euler_totient(n)}")

        if has_primitive_root(n):
            smallest = find_smallest_primitive_root(n)
            all_roots = find_all_primitive_roots(n)
            print(f"最小の原始根: {smallest}")
            print(f"すべての原始根: {all_roots}")
            print(f"原始根の個数: {len(all_roots)}")
        else:
            print("原始根は存在しません")

    print("\n" + "=" * 60)
    print("\n対話的モード:")
    print("特定の n について原始根を求めたい場合は、以下のように使用してください:")
    print("  roots = find_all_primitive_roots(n)")
    print("  smallest = find_smallest_primitive_root(n)")
    print("=" * 60)


if __name__ == "__main__":
    main()
