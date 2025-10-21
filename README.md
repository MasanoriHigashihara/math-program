# math-program
数学に関するプログラム

## プログラム一覧

### 原始根計算プログラム (primitive_root.py)

与えられた整数 n に対する原始根を計算するプログラムです。

#### 原始根とは

原始根(primitive root)とは、ある整数 n に対して、その累乗が n を法とする既約剰余類をすべて生成する数のことです。

#### 使い方

```bash
python3 primitive_root.py
```

#### 主な機能

- オイラーのトーシェント関数 φ(n) の計算
- 原始根の判定
- すべての原始根の列挙
- 最小の原始根の検索

#### プログラムとして使用

```python
from primitive_root import find_all_primitive_roots, find_smallest_primitive_root

# すべての原始根を求める
roots = find_all_primitive_roots(7)
print(roots)  # [3, 5]

# 最小の原始根を求める
smallest = find_smallest_primitive_root(7)
print(smallest)  # 3
```

#### 実行例

```
n = 7
φ(7) = 6
最小の原始根: 3
すべての原始根: [3, 5]
原始根の個数: 2
```
