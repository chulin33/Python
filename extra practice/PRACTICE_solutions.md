# JC1001 Assessment 2 配套练习 - 参考答案

先自己做完再看。每题给出代码和关键点讲解。

---

## Part A – Coordinates

### A1. allCoords

```python
def allCoords():
    return [(r, c) for r in range(3) for c in range(3)]
```

**讲解**：列表推导式里有两个 `for`，顺序是从外到内。等价于：

```python
def allCoords():
    result = []
    for r in range(3):
        for c in range(3):
            result.append((r, c))
    return result
```

---

### A2. coordToInt

```python
def coordToInt(coord):
    row = coord[0]
    col = coord[1]
    return row * 3 + col + 1
```

**讲解**：每行 3 个格子，所以第 `row` 行之前已经排了 `row*3` 个编号，再加上列号 `col` 和起始偏移 1。

- `(0,0)` → 0×3+0+1 = 1
- `(1,2)` → 1×3+2+1 = 6
- `(2,2)` → 2×3+2+1 = 9

**和 A3 对照记**：这两个互为逆运算。记住 `编号 = 行×3 + 列 + 1` 和 `divmod(编号-1, 3) = (行, 列)`，坐标就不会乱。

---

### A3. intToCoords

```python
def intToCoords(n):
    return divmod(n - 1, 3)
```

**讲解**：`divmod(a, b)` 返回 `(a // b, a % b)`，即 `(商, 余数)`。

- `n=5` → `divmod(4,3)` → `(1,1)` → 第 1 行第 1 列
- `n=3` → `divmod(2,3)` → `(0,2)` → 第 0 行第 2 列
- `n=9` → `divmod(8,3)` → `(2,2)` → 第 2 行第 2 列

**为什么必须减 1**：编号是 1–9，坐标是 0–8。不减 1 的话，`n=3` 会算出 `(1,0)`，跑到第二行去了 —— 这正是作业 Q13 的错误。

不用 `divmod` 的等价写法：

```python
def intToCoords(n):
    return ((n - 1) // 3, (n - 1) % 3)
```

---

### A4. getSquare

```python
def getSquare(board, n):
    row, col = divmod(n - 1, 3)
    return board[row][col]
```

**讲解**：分两步。

1. `row, col = divmod(n - 1, 3)` —— 用 A3 的方法把编号转成坐标。这里用到了**元组解包**：`divmod` 返回两个值，可以同时赋给两个变量。
2. `board[row][col]` —— 先取第 `row` 行（一个子列表），再取该行的第 `col` 个元素。

注意写法是 `board[row][col]`，两个方括号。作业 Q14 `insertToBoard` 里给格子赋值也是同样写法：`board[row][col] = "X"`。

---

### A5. isValidCoord

```python
def isValidCoord(coord):
    row = coord[0]
    col = coord[1]
    return 0 <= row <= 2 and 0 <= col <= 2
```

**讲解**：链式比较 `0 <= row <= 2` 同时判断下界和上界，且包含边界（0 和 2 都合法）。两个条件用 `and` 连接，必须同时满足。

---

### A6. sameDiagonal

```python
def sameDiagonal(n1, n2):
    r1, c1 = divmod(n1 - 1, 3)
    r2, c2 = divmod(n2 - 1, 3)
    main = (r1 == c1) and (r2 == c2)
    other = (r1 + c1 == 2) and (r2 + c2 == 2)
    return main or other
```

**讲解**：

- 主对角线（1、5、9）上的格子，行号等于列号：`r == c`
- 副对角线（3、5、7）上的格子，行号加列号等于 2：`r + c == 2`（因为最大下标是 2）
- 两个点在同一条线上 = 都在主对角线 **或** 都在副对角线

`main or other` 里的 `or` 就是"或"。

---

## Part B – Lists & Strings

### B1. csvToFloats

```python
def csvToFloats(s):
    return [float(x) for x in s.split(",")]
```

或：

```python
def csvToFloats(s):
    return list(map(float, s.split(",")))
```

---

### B2. everyOther

```python
def everyOther(lst):
    return lst[::2]
```

**讲解**：切片 `[start:stop:step]`，省略 start/stop 表示从头到尾，step=2 表示每隔一个取一个。

---

### B3. removeDuplicates

```python
def removeDuplicates(lst):
    result = []
    for x in lst:
        if x not in result:
            result.append(x)
    return result
```

或一行版：

```python
def removeDuplicates(lst):
    return list(dict.fromkeys(lst))
```

**讲解**：字典的键不重复，且 Python 3.7 以上字典保持插入顺序，所以 `dict.fromkeys` 能去重且保序。

---

## Part C – Dictionary

### C1. wordFreq

```python
def wordFreq(sentence):
    freq = {}
    for word in sentence.split():
        freq[word] = freq.get(word, 0) + 1
    return freq
```

**讲解**：`freq.get(word, 0)` 的意思是"如果 `word` 这个键存在就返回它的值，不存在就返回 0"。这样第一次出现时 `0+1=1`，之后再出现就在原值上 +1。

---

## Part D – Board Review

### D1. countSymbol

```python
def countSymbol(board, symbol):
    return sum(row.count(symbol) for row in board)
```

**讲解**：`row.count(symbol)` 统计一行里该符号出现的次数，用 `sum` 把三行的结果加起来。

---

### D2. winnerSymbol

```python
def winnerSymbol(board):
    lines = []
    for i in range(3):
        lines.append(board[i])                                  # 3 行
        lines.append([board[0][i], board[1][i], board[2][i]])   # 3 列
    lines.append([board[0][0], board[1][1], board[2][2]])       # 主对角线
    lines.append([board[0][2], board[1][1], board[2][0]])       # 副对角线

    for line in lines:
        if line[0] == line[1] == line[2] and line[0] != "_":
            return line[0]
    return False
```

**讲解**：

1. 先构造 8 条连线：3 行、3 列、2 条对角线。
   - 第 `i` 行就是 `board[i]`
   - 第 `i` 列要把三个子列表的第 `i` 个元素拿出来：`[board[0][i], board[1][i], board[2][i]]`
2. 逐条判断：三个格子相同，且不是 `"_"`（**这一步不能少**，否则空棋盘会误判）。
3. 找到就返回符号，全部没找到返回 `False`。

这个 `!= "_"` 的判断正是作业 Q16 `checkWin` 丢分的地方，可以在理解后自己决定要不要改回去。
