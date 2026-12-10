# JC1001 Assessment 2 配套练习

模仿 assessment 2 的出题风格编写。每题的英文题干写法、marks、e.g. 例子都与真实作业一致。

**用法建议：**
1. 先只看题目和【思路】，自己动手写
2. 写不出来时再看【思路】里的关键步骤提示
3. 全部做完后再打开 `PRACTICE_solutions.md` 对答案

**重点：Part A 坐标专项。** 这是作业里最容易卡住的地方，题目按"建立概念 → 编号与坐标互转 → 组合应用"的顺序排列。

---

## Part A – Coordinates（坐标专项，重点）

### A1. allCoords (2 marks)

Write a function named `allCoords` which receives no parameters. The function should return a list of all 9 coordinates of a 3x3 board, where each coordinate is a tuple `(row, column)`.

The board coordinates start from `(0,0)` at the top-left corner.

e.g. the first three items should be `[(0,0), (0,1), (0,2), ...]`

**【思路】**
- 这题是帮你建立"坐标 = (行, 列) 两个数"的概念，行和列都从 0 开始。
- 第一步：想想棋盘有几行、几列？都是 3，所以用 `range(3)`。
- 第二步：需要"每一行里的每一列"，这是两层循环 —— 外层遍历行，内层遍历列。
- 第三步：每循环一次就产生一个 `(行, 列)` 元组，把它加进列表。
- 列表推导式的写法更短：`[(r, c) for r in ... for c in ...]`。

---

### A2. coordToInt (4 marks)

Write a function named `coordToInt` which receives a tuple representing a coordinate `(row, column)` of a 3x3 board. The function should return the square number (1 to 9) at that coordinate.

e.g. `coordToInt((0,0))` should return `1`, and `coordToInt((2,2))` should return `9`.

**【思路】**
- 这是作业 Q13 `intToBoard` 的**逆运算**，做这题能帮你真正理解坐标公式。
- 棋盘编号按行排列：
  ```
  1 2 3
  4 5 6
  7 8 9
  ```
- 第 0 行前面的格子数是 0，第 1 行前面有 3 个，第 2 行前面有 6 个 —— 发现规律了吗？**前面格子数 = 行号 × 3**。
- 所以编号 = 行号 × 3 + 列号 + 1。最后的 +1 是因为编号从 1 开始。
- 元组取值用 `t[0]` 拿行、`t[1]` 拿列。

---

### A3. intToCoords (4 marks)

Write a function named `intToCoords` which receives an integer `n` (1 to 9) representing a square number on a 3x3 board. The function should return a tuple containing the (row, column) coordinates of that square.

e.g. `intToCoords(1)` should return `(0,0)`, and `intToCoords(9)` should return `(2,2)`.

**【思路】**
- 这就是作业 Q13 的原型，务必弄懂。
- 关键：编号从 1 开始，但坐标从 0 开始，所以**第一步一定要 `n - 1`**。
- 第二步：把 `n-1` 按每行 3 个格子拆开。商是行号，余数是列号 —— Python 里 `divmod(数, 3)` 正好一次性返回 `(商, 余数)`。
- `n=5` → `5-1=4` → `divmod(4,3)=(1,1)` → 坐标 `(1,1)`。
- 用 `//` 和 `%` 分别算行、列也可以：`((n-1)//3, (n-1)%3)`。

---

### A4. getSquare (6 marks)

Write a function named `getSquare` which receives a board (a list of 3 lists) and an integer `n` (1 to 9). The function should return the value stored at square `n` on the board.

e.g. if the board is `[["X","_","_"],["_","O","_"],["_","_","_"]]`, then `getSquare(board, 5)` should return `"O"`.

**【思路】**
- 这题练习"把两个函数组合起来"——作业 Q14 就需要这种能力。
- 用户给的是**编号 n**，但棋盘 `board` 只能用**坐标**访问，即 `board[行][列]`。
- 第一步：用 A3 的方法把编号 n 转成 `(行, 列)`。
- 第二步：用得到的行、列去取 `board[row][col]`。
- 注意 `board[row][col]` 是两个方括号连写，不是 `board[row, col]`（后者是 NumPy 的写法，Python 列表不支持）。

---

### A5. isValidCoord (4 marks)

Write a function named `isValidCoord` which receives a tuple `(row, column)`. The function should return `True` if both the row and column are valid coordinates on a 3x3 board (i.e. between 0 and 2 inclusive), otherwise return `False`.

e.g. `isValidCoord((1,2))` should return `True`, `isValidCoord((3,0))` should return `False`.

**【思路】**
- 合法坐标的范围是 0、1、2 —— 注意包含 0 和 2，所以要用 `<=` 而不是 `<`。
- 两个条件必须**同时**成立，用 `and` 连接。
- Python 支持链式比较：`0 <= r <= 2` 等价于 `r >= 0 and r <= 2`，更简洁。
- 这题的思路可以直接用在 Q12 `getMove` 判断输入范围的优化上。

---

### A6. sameDiagonal (6 marks)

Write a function named `sameDiagonal` which receives two integers `n1` and `n2` (both 1 to 9). The function should return `True` if both squares lie on the same diagonal of the board, otherwise `False`.

e.g. `sameDiagonal(1, 5)` should return `True` (both on the main diagonal), `sameDiagonal(3, 7)` should also return `True` (both on the other diagonal).

**【思路】**
- 先把两个编号都转成坐标 `(r1,c1)`、`(r2,c2)`。
- 棋盘有两条对角线，判断方法不同：
  - 主对角线（1,5,9）：行号 = 列号，即 `r == c`
  - 副对角线（3,5,7）：行号 + 列号 = 2，即 `r + c == 2`
- 两个点在同一条对角线 = 它们都满足主对角线条件，**或**都满足副对角线条件。
- 用 `or` 连接这两种情况。

---

## Part B – Lists & Strings（列表与字符串）

### B1. csvToFloats (2 marks)

Write a function named `csvToFloats` which receives a string of numbers separated by commas and returns a list of floats.

e.g. `csvToFloats("1.5,2.0,3.5")` should return `[1.5, 2.0, 3.5]`.

**【思路】** 和 Q1 `stringToNum` 几乎一样，只是把 `int` 换成 `float`。

---

### B2. everyOther (2 marks)

Write a function named `everyOther` which receives a list and returns a new list containing only the elements at even indices (index 0, 2, 4, ...).

e.g. `everyOther([1,2,3,4,5])` should return `[1,3,5]`.

**【思路】** 用切片 `lst[::2]`，含义是从头到尾、步长为 2。

---

### B3. removeDuplicates (4 marks)

Write a function named `removeDuplicates` which receives a list and returns a new list with all duplicate values removed, keeping the original order.

e.g. `removeDuplicates([3,1,3,2,1])` should return `[3,1,2]`.

**【思路】**
- 方法 1：建一个空结果列表，遍历原列表，如果元素不在结果里就加进去（用 `in` 判断）。
- 方法 2（更短）：`list(dict.fromkeys(lst))` —— 字典的键天然不重复，且 Python 3.7+ 保持插入顺序。

---

## Part C – Dictionary（字典）

### C1. wordFreq (6 marks)

Write a function named `wordFreq` which receives a string of words separated by spaces and returns a dictionary where each key is a word and its value is the number of times that word appears.

e.g. `wordFreq("cat dog cat")` should return `{"cat": 2, "dog": 1}`.

**【思路】**
- 先用 `split()` 把句子拆成单词列表（不加参数时按空白字符拆分）。
- 遍历单词，用字典记录次数：如果单词已在字典中就 `+1`，否则新增并设为 1。
- 有个方便的写法：`d[w] = d.get(w, 0) + 1` —— `get(w, 0)` 表示"找不到时返回 0"。

---

## Part D – Board Review（棋盘综合）

### D1. countSymbol (4 marks)

Write a function named `countSymbol` which receives a board (list of 3 lists) and a symbol (a string such as `"X"` or `"O"`). The function should return the number of times that symbol appears on the board.

e.g. if the board is `[["X","O","X"],["_","O","X"],["_","_","_"]]`, `countSymbol(board, "X")` should return `3`.

**【思路】**
- 棋盘是"列表的列表"，每层列表都有 `count` 方法。
- 对每一行统计后求和：`sum(row.count(symbol) for row in board)`。
- 或者用两层循环手动数。

---

### D2. winnerSymbol (8 marks)

Write a function named `winnerSymbol` which receives a board (list of 3 lists). The function should return the symbol (`"X"` or `"O"`) of the winner if there is one, otherwise return `False`.

**【思路】**
- 这是 Q16 `checkWin` 的升级版：不仅要判断有没有赢，还要告诉你是谁赢了。
- 第一步：把 8 条可能的连线（3 行 + 3 列 + 2 对角线）全部收集到一个列表里。
- 第二步：逐条检查，如果一条线上的 3 个格子相同**且不是 `"_"`**，就返回那个符号。
- 提醒：你作业里 `checkWin` 的 bug 就是忘了排除 `"_"` —— 空棋盘上三个下划线相等会误判为赢。这题务必加上 `!= "_"`。

---

做完后打开 `PRACTICE_solutions.md` 对答案。
