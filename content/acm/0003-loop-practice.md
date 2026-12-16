---
title: "ACM 循环语句练习"
author: ["Donald Lo"]
date: 2026-03-03
lastmod: 2026-12-16T09:15:30+08:00
tags: ["ACM", "loop", "C++"]
draft: false
---

<div class="ox-hugo-toc toc">

<div class="heading">Table of Contents</div>

- [写在前面](#写在前面)
- [第一部分：三种循环与它们的来历](#第一部分-三种循环与它们的来历)
    - [从 `goto` 到 `for` ：一段简史](#从-goto-到-for-一段简史)
    - [执行流程：先测试与后测试](#执行流程-先测试与后测试)
    - [三种循环怎么选](#三种循环怎么选)
    - [`continue` 揭示的真实差别： `for` 与 `while` 并不等价](#continue-揭示的真实差别-for-与-while-并不等价)
    - [`++i` 还是 `i++` ？](#plus-plus-i-还是-i-plus-plus)
- [第二部分：循环的三要素与四大坑](#第二部分-循环的三要素与四大坑)
- [第三部分：break 与 continue](#第三部分-break-与-continue)
    - [语义一张图](#语义一张图)
    - [跳出多层循环的四种写法](#跳出多层循环的四种写法)
    - [一个该 Manual Simulation 的经典题](#一个该-manual-simulation-的经典题)
- [第四部分：死循环：敌人还是朋友](#第四部分-死循环-敌人还是朋友)
    - [有害的死循环](#有害的死循环)
    - [有益的死循环](#有益的死循环)
- [第五部分：嵌套循环](#第五部分-嵌套循环)
    - [次数是乘出来的](#次数是乘出来的)
    - [图案打印：先找公式，再写循环](#图案打印-先找公式-再写循环)
- [第六部分：经典例题](#第六部分-经典例题)
    - [例 1：累加与高斯公式](#例-1-累加与高斯公式)
    - [例 2：阶乘](#例-2-阶乘)
    - [例 3：斐波那契——递推 beats 递归](#例-3-斐波那契-递推-beats-递归)
    - [例 4：素数判断，O(√n) 就够](#例-4-素数判断-o--n--就够)
    - [例 5：埃氏筛——用循环标记代替反复判断](#例-5-埃氏筛-用循环标记代替反复判断)
    - [例 6：最大公约数——欧几里得与循环不变式](#例-6-最大公约数-欧几里得与循环不变式)
    - [例 7：水仙花数](#例-7-水仙花数)
    - [例 8：穷举法——鸡兔同笼与枚举三原则](#例-8-穷举法-鸡兔同笼与枚举三原则)
    - [例 9：多组数据读到 EOF](#例-9-多组数据读到-eof)
    - [例 10：冒泡排序——循环嵌套的教科书](#例-10-冒泡排序-循环嵌套的教科书)
    - [例 11：选择排序——每轮只换一次](#例-11-选择排序-每轮只换一次)
    - [例 12：插入排序——近乎有序时最快](#例-12-插入排序-近乎有序时最快)
    - [例 13：计数排序——不比较的 O(n)](#例-13-计数排序-不比较的-o--n)
    - [例 14：不用递归的快速排序——partition 是纯循环](#例-14-不用递归的快速排序-partition-是纯循环)
    - [排序算法选型表](#排序算法选型表)
    - [例 15：二分查找——只循环，不递归](#例-15-二分查找-只循环-不递归)
- [第七部分：循环即复杂度](#第七部分-循环即复杂度)
    - [循环次数就是复杂度](#循环次数就是复杂度)
    - [量级直觉：为什么三层循环很危险](#量级直觉-为什么三层循环很危险)
    - [优化循环的三个方向](#优化循环的三个方向)
- [第八部分：边界，「左闭右开」与差一错误](#第八部分-边界-左闭右开-与差一错误)
- [第九部分：递归与循环，怎么选](#第九部分-递归与循环-怎么选)
- [练习列表](#练习列表)

</div>
<!--endtoc-->



## 写在前面 {#写在前面}

打开任何一场 ACM 比赛的代码，你会看到一个朴素的事实： **绝大多数计算量都发生在循环里** 。排序要遍历，图要遍历，DP 要按阶段推，数论要枚举因子——循环是算法题目里真正干活的那只手。新手和高手的差距，往小了说往往差在「循环写得多不多、写得对不对、写得省不省」。

这篇文章按「语义 → 控制 → 陷阱 → 套路 → 复杂度」的顺序，把 C++ 循环该掌握的东西完整过一遍。

阅读时建议把每个例题都自己敲一遍：循环是肌肉记忆型知识，看懂 ≠ 会写。


## 第一部分：三种循环与它们的来历 {#第一部分-三种循环与它们的来历}

C++ 里有三种循环： `for` 、 `while` 、 `do-while` 。它们功能上高度重叠，绝大多数场合可以互相改写，但这个「重叠」本身就是历史演化的结果，也决定了它们各自最自然的适用场景。


### 从 `goto` 到 `for` ：一段简史 {#从-goto-到-for-一段简史}

1950 年代的 Fortran 用 `do i :` 1, 1, 10= 做计数循环，ALGOL 60 把它改成可读性更好的 `for i :` 1 step 1 until 10 do=；同一时期的 ALGOL 又引入了 `while` （前测试）和 `repeat ... until` （后测试）。这三种结构在此后几十年的语言里反复重组，最后在 1972 年的 C 语言里定型为我们熟悉的 `for (init; cond; iter)` 、 `while` 、 `do ... while` 。

C 的 `for` 相比 Fortran 最大的解放是： **循环变量不再限于计数** ，三个表达式可以写任意内容，于是 `for` 从「计数循环专用」变成了通用循环容器。


### 执行流程：先测试与后测试 {#执行流程-先测试与后测试}

三者的差别只在「什么时候判断条件」。

{{< figure src="/images/acm/0003-loop-practice/2026-12-15_19-29-02_loop-three-forms.png" caption="<span class=\"figure-number\">Figure 1: </span>for、while、do-while 三种循环结构的执行流程" width="90%" >}}

三种结构对比着看，结论很干净：

| 结构           | 判断时机 | 最少执行次数 | 典型场景       |
|--------------|------|--------|------------|
| `for`          | 先判断 | 0 次   | 次数已知或可用表达式推进 |
| `while`        | 先判断 | 0 次   | 只知道停止条件 |
| `do ... while` | 后判断 | 1 次   | 必须先做一次才知道要不要继续 |

最形式化的一条结论： `for` 的 INIT 和 ITER 都省略时就等于 `while` ，若 COND 也省略就是 `while (1)` ；而 `do-while` 保证循环体至少跑一次。


### 三种循环怎么选 {#三种循环怎么选}

工程上的经验法则：

1.  **次数已知** ：用 `for` 。数组下标遍历、固定层数的枚举、读入 n 个数，都是 `for (int i = 0; i < n; ++i)` 。
2.  **次数未知、只有一个停止条件** ：用 `while` 。 `while (l !` r)= 的双指针、 `while (n > 1)` 的模拟题，意图读出来就明白。
3.  **「至少执行一次」** ：用 `do-while` 。菜单、用户确认、需要先读一次再决定是否继续的交互逻辑。

ACM 里的读入模式是 `while` 的主场：

```cpp
int x;
while (scanf("%d", &x) != EOF) {   // read until end of input
    // process x
}
```


### `continue` 揭示的真实差别： `for` 与 `while` 并不等价 {#continue-揭示的真实差别-for-与-while-并不等价}

表面上 `for` 可以改写成 `while` ，但两者有一个最实质的差异： **continue 的语义** 。

-   在 `for` 里遇到 `continue` ，会先跳到 ITER（第三表达式）再回到 COND——推进动作永远被执行。
-   在 `while` 里遇到 `continue` ，直接跳回条件判断；如果推进语句写在循环体末尾，就会被跳过。

<!--listend-->

```cpp
// for version: always advances, always terminates
for (int i = 0; i < 10; ++i) {
    if (i % 2 == 0) continue;
    printf("%d ", i);            // prints odd numbers only
}

// while version: same output but the increment must sit before continue
int i = 0;
while (i < 10) {
    ++i;                          // advance first, then the body
    if (i % 2 == 0) continue;
    printf("%d ", i);
}
```

结论： `for` 把「推进」和「循环体」解耦，天然免疫这一类忘记推进的 bug；多数场合优先 `for` ， `while` 留给语义上确实是「条件循环」的场景。


### `++i` 还是 `i++` ？ {#plus-plus-i-还是-i-plus-plus}

这是个 C++ 面试高频问题。答案是： **对于 int 这类内置类型，现代编译器生成的代码完全相同** ，性能差异是都市传说。真正的差别只出现在自定义类型上—— `i++` 需要保存原值副本返回，理论上多一次拷贝；对迭代器等重载了运算符的类型， `++i` 是更稳妥的习惯。


## 第二部分：循环的三要素与四大坑 {#第二部分-循环的三要素与四大坑}

任何循环都能拆成三个部件，写循环时逐项检查：

1.  **初始化** ：循环变量从哪里出发？初值放对了吗？
2.  **条件判断** ：什么时候停？边界是 &lt;= 还是 &lt;？
3.  **推进** ：每一轮结束前，状态朝「结束」前进了多少？

新手错误几乎全部落在「推进」和「边界」上。四大经典坑：

-   **忘推进，死循环** ： `while` 体里忘了 `++i` ，或推进语句被 `continue` 跳过（上一节刚讲过）。
-   **边界差一** ：算长度用 `i <` n= 还是 `i < n` ？打印 1 到 100，循环条件到底写哪个？下一个部分专门讲这件事。
-   **嵌套时推进写错层** ：内层循环的推进被放到了外层，打印出来的图案永远不对。
-   **内外层变量同名** ：嵌套循环内外用同一个变量，循环控制立即混乱，甚至死循环。

一条实用建议：写循环时 **先写条件和退出路径，再写循环体** 。很多死循环是因为「先想清楚要干什么」被跳过了。


## 第三部分：break 与 continue {#第三部分-break-与-continue}


### 语义一张图 {#语义一张图}

{{< figure src="/images/acm/0003-loop-practice/2026-12-15_19-29-02_break-continue.png" caption="<span class=\"figure-number\">Figure 2: </span>break 与 continue 在循环中的行为对比" width="90%" >}}

两条最该记住的规则：

-   `break` 退出的是 **它所在的那一层循环** ——嵌套循环里内层的 `break` 只结束内层，外层照跑。
-   `continue` 跳过的是 **本轮循环体中它之后的语句** ，不是「结束循环」。

另需注意： `continue` 只合法存在于循环体内部，放在循环外的 `if` 里编译器直接报错。


### 跳出多层循环的四种写法 {#跳出多层循环的四种写法}

嵌套循环里想提前结束两层， `break` 做不到，常用四种办法：

```cpp
// 1. flag variable
bool found = false;
for (int i = 0; i < n && !found; ++i)
    for (int j = 0; j < n; ++j)
        if (hit(i, j)) { found = true; break; }

// 2. return from a helper function
bool search() {
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            if (hit(i, j)) return true;
    return false;
}

// 3. goto: blunt but effective, common in contest code
for (int i = 0; i < n; ++i)
    for (int j = 0; j < n; ++j)
        if (hit(i, j)) goto done;
done:;

// 4. put the nested loops in a lambda and break out via return
auto search = [&]() {
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            if (hit(i, j)) return true;
    return false;
};
```

其中 flag 变量法最常用，社区常称它为「flag 大法」；其余几种方案核心思想完全一致。ACM 代码里 `goto` 虽然名声不好，但用于「跳出多层」是被广泛接受的用法。


### 一个该 Manual Simulation 的经典题 {#一个该-manual-simulation-的经典题}

一个经典场景：一段用循环求偶数和的程序，口头模拟得到 20，实际输出却是 42。逐行分析才发现： `continue` 跳过了奇数项的累加，循环实际上加了 `2+4+6+8+10+12` ，答案就是 42；那个 20 是只加到 8 的「以为」。

这个题的价值不在答案，而在方法： **带 continue/break 的循环，必须手工模拟前几轮** ，在纸上画出每轮结束时每个变量的值。这是排查循环 bug 性价比最高的手段。


## 第四部分：死循环：敌人还是朋友 {#第四部分-死循环-敌人还是朋友}


### 有害的死循环 {#有害的死循环}

忘了推进、条件永真、该更新的状态没更新——这类死循环是 bug，表现为程序卡死、CPU 打满。这里有个量级直觉：CPU 一秒大约执行 10⁹ 条简单指令， `n` 取 1000 时三层嵌套已经是 10⁹ 量级，「哪怕循环体只有 `i++` 也要接近一秒」。

直白地说： **只要程序不遇到异常且没人打断，死循环会永远跑下去** ；操作系统本身就是一个循环，区别只是它有退出条件。


### 有益的死循环 {#有益的死循环}

`while (1)` 在工程里是 **架构模式** ，不是 bug：

```cpp
// microcontroller main loop: no OS, program must never fall off the end
int main() {
    setup();
    while (1) {
        poll_sensors();
        update_outputs();
        feed_watchdog();   // missing this => hardware reset
    }
}
```

单片机里有三种典型用法：防止程序跑飞的兜底、检测到错误后停摆等待复位、配合看门狗主动触发硬件复位。服务器的事件循环、游戏主循环、GUI 消息泵，都是同一个模式。区分「bug 型死循环」和「架构型死循环」的标准只有一条： **有没有设计好的退出条件或喂狗机制** 。


## 第五部分：嵌套循环 {#第五部分-嵌套循环}


### 次数是乘出来的 {#次数是乘出来的}

外层跑 `a` 次，内层跑 `b` 次，内层体总共执行 `a × b` 次——这就是复杂度分析的乘法法则，也是嵌套循环唯一需要记住的算式。

{{< figure src="/images/acm/0003-loop-practice/2026-12-15_19-29-02_nested-loop.png" caption="<span class=\"figure-number\">Figure 3: </span>嵌套循环：内层体总计执行 a × b 次" width="90%" >}}

嵌套循环有几条规则：内外循环变量不能同名；内层要执行的语句必须用 `{}` 括起来；不属于内循环的语句要放在内循环体之外、外层循环体之内；「与循环有关的变量赋初值的位置」是多重循环最值得注意的地方。


### 图案打印：先找公式，再写循环 {#图案打印-先找公式-再写循环}

打印图形题（三角形、乘法表、菱形）是 ACM 新手村的经典关卡。套路是 **把第 i 行该做什么用公式写出来** ，循环只是公式的执行器。

等腰三角形，第 `i` 行有 `rows - i` 个空格和 `2i - 1` 个星号：

```cpp
int rows = 5;
for (int i = 1; i <= rows; ++i) {
    for (int j = 0; j < rows - i; ++j) printf(" ");  // leading spaces
    for (int k = 0; k < 2 * i - 1; ++k) printf("*"); // stars
    printf("\n");                                     // newline belongs to the OUTER loop
}
```

输出：

```text
    *
   ***
  *****
 *******
*********
```

注意 `printf("\n")` 的位置：它在 **外层** 循环体里。把换行放错层，图案立刻糊掉——缩进（也就是语句的归属层）决定了输出的形状。

九九乘法表只需要注意列数随行变化：第 `i` 行内循环跑到 `i` 而不是 9。

```cpp
for (int i = 1; i <= 9; ++i) {
    for (int j = 1; j <= i; ++j)
        printf("%d*%d=%-4d", j, i, i * j);
    printf("\n");
}
```

「5×5 矩阵、等腰三角形、九九乘法表」这类题的共性就是「外层管行、内层管列」。


## 第六部分：经典例题 {#第六部分-经典例题}

每个例题都先给思路，再给代码。建议先自己写，再对照。


### 例 1：累加与高斯公式 {#例-1-累加与高斯公式}

```cpp
// loop version: O(n)
long long sum = 0;
for (int i = 1; i <= n; ++i) sum += i;

// closed form: O(1), the same answer
long long sum2 = (long long)n * (n + 1) / 2;
```

ACM 里 `n` 可以到 10⁶ 以上，累加必须用 `long long` ： `int` 存不下 `(10^6)²/2 ≈ 5×10^11` 。这个例子也是「算法优化」的最小演示：同一个答案，O(n) 与 O(1) 的差距随 n 线性放大。


### 例 2：阶乘 {#例-2-阶乘}

```cpp
long long fact = 1;
for (int i = 2; i <= n; ++i) fact *= i;
```

注意两点：初值 `1` 而不是 `0` ； `13!` 的值 `6227020800` 已超出 32 位 `int` 范围，20 的阶乘只有大整数能存（C++ 里需手写高精度，Python 无此烦恼）。


### 例 3：斐波那契——递推 beats 递归 {#例-3-斐波那契-递推-beats-递归}

递归版 `fib(n-1)+fib(n-2)` 的复杂度是 O(2ⁿ)，循环递推是 O(n)——这是「递归与循环」最经典的一次对决：

```cpp
// iterative DP: O(n) time, O(1) space
long long a = 0, b = 1;
for (int i = 0; i < n; ++i) {
    long long c = a + b;
    a = b;
    b = c;
}
// a is now F(n)
```

两者的对比很直接：循环不需要基准情形、更省内存、更快；递归的领地是树形结构、回溯、多子问题。至于「所有递归都能改写成循环吗」——理论上可以（图灵完备意义下），但要手动维护栈，写不好照样溢出。


### 例 4：素数判断，O(√n) 就够 {#例-4-素数判断-o--n--就够}

试除到 `n-1` 是 O(n)，试除到 `√n` 是 O(√n)。原理：若 `x` 是大于 `√n` 的因子，则 `n/x` 是小于 `√n` 的因子——大因子必然配对小因子。

```cpp
bool isPrime(int n) {
    if (n <= 1) return false;
    for (int i = 2; i * i <= n; ++i)   // note: i*i <= n, not i <= sqrt(n)
        if (n % i == 0) return false;
    return true;
}
```

代码里写 `i*i<=n` 而不是 `i<=sqrt(n)` ：前者是整数运算，无浮点误差； `n` 大时注意 `i*i` 溢出（可用 `i<=sqrt(n)` 或 64 位中间量）。若还嫌慢，可进一步用 6k±1 优化（只枚举 `6k+1` 和 `6k+5` ，砍掉 2/3 的枚举量），极大数则用 Miller-Rabin 素性测试。

{{< figure src="/images/acm/0003-loop-practice/2026-12-15_19-29-02_prime-check.png" caption="<span class=\"figure-number\">Figure 4: </span>O(√n) 素数判断的执行流程" width="90%" >}}


### 例 5：埃氏筛——用循环标记代替反复判断 {#例-5-埃氏筛-用循环标记代替反复判断}

要输出 1..n 的所有素数，逐个判断是 O(n√n)；埃拉托斯特尼筛法是 O(n log n)，欧拉筛是 O(n)。

{{< figure src="/images/acm/0003-loop-practice/2026-12-15_19-29-02_prime-sieve.png" caption="<span class=\"figure-number\">Figure 5: </span>埃拉托斯特尼筛法的工作流程" width="90%" >}}

内层循环从 `i*i` 而不是 `2*i` 起跳，因为小于 `i*i` 的合数早已被更小的素数筛掉——这是筛法最经典的优化。若嫌 O(n log n) 仍不够，欧拉筛保证每个合数只被最小素因子筛一次，可把复杂度压到 O(n)。


### 例 6：最大公约数——欧几里得与循环不变式 {#例-6-最大公约数-欧几里得与循环不变式}

```cpp
// Euclid: gcd(a, b) == gcd(b, a % b)
int gcd(int a, int b) {
    while (b != 0) {          // loop invariant: gcd(a, b) unchanged
        int r = a % b;
        a = b;
        b = r;
    }
    return a;
}
```

每次迭代 `b` 严格变小（ `a % b < b` ），所以必然终止——判断一个循环会不会死，就要找这样一个 **严格递减且有下界的量** 。

这个循环同时示范了「循环不变式」的写法： `gcd(a, b)` 在整个循环过程中保持不变，退出时 `b = 0` 于是 `gcd(a, 0) = a` 即答案。证明循环正确就两步：不变式每轮保持、退出时不变式给出结论。

{{< figure src="/images/acm/0003-loop-practice/2026-12-15_19-29-02_gcd-invariant.png" caption="<span class=\"figure-number\">Figure 6: </span>欧几里得算法与循环不变式" width="90%" >}}


### 例 7：水仙花数 {#例-7-水仙花数}

三位数 `abc` 满足 `a³+b³+c³` 恰等于 `abc` ，即各位数字立方和等于自身的三位数，经典四个：153、370、371、407。

```cpp
for (int n = 100; n < 1000; ++n) {
    int a = n / 100, b = n / 10 % 10, c = n % 10;  // split digits
    if (a*a*a + b*b*b + c*c*c == n)
        printf("%d\n", n);
}
```

拆位三连（ `/100` 、 `/10 % 10` 、 `%10` ）在 ACM 里天天用到，而 `while (x > 0) { x /` 10; }= 是不限位数的通用拆位法。


### 例 8：穷举法——鸡兔同笼与枚举三原则 {#例-8-穷举法-鸡兔同笼与枚举三原则}

「头 `h` 个，脚 `f` 只，鸡兔各几只？」直接用方程会被出题人反杀（比如动物种类变多时），穷举法才是通用解：

```cpp
for (int chickens = 0; chickens <= h; ++chickens) {
    int rabbits = h - chickens;
    if (2 * chickens + 4 * rabbits == f) {
        printf("%d %d\n", chickens, rabbits);
        break;   // one solution assumed
    }
}
```

穷举三原则： **枚举范围尽量小** （鸡最多 `h` 只，不需要枚举到 `f` ）、 **约束条件尽早剪枝** （脚数不符就提前下一轮）、 **找到解就立刻 break** 。大量 ACM 简单题的满分解法就是带剪枝的枚举，穷举法值得作为「循环结构的案例」专门训练。


### 例 9：多组数据读到 EOF {#例-9-多组数据读到-eof}

ACM 题面最常见的一句话：「输入包含多组数据，以 EOF 结束」。

```cpp
int a, b;
while (scanf("%d %d", &a, &b) != EOF)   // consume pairs until input ends
    printf("%d\n", a + b);
```

本地测试时用文件重定向： `./a.out < input.txt` 。注意 `scanf` 返回的是成功读入的项目数，!= EOF= 才是正确的循环条件；写成 `while (~scanf(...))` 是等价简写（ `~EOF !` 0=）。


### 例 10：冒泡排序——循环嵌套的教科书 {#例-10-冒泡排序-循环嵌套的教科书}

最朴素的排序，两重循环，没有任何技巧，正好用来练习「循环怎么写」：

```cpp
void bubbleSort(int a[], int n) {
    for (int i = 0; i < n - 1; ++i)            // at most n-1 rounds
        for (int j = 0; j < n - 1 - i; ++j)    // the tail is already in place
            if (a[j] > a[j + 1]) {             // strictly greater: keeps stability
                int t = a[j];
                a[j] = a[j + 1];
                a[j + 1] = t;
            }
}
```

外层每跑一轮，当前最大值就被交换「浮」到右端；内层边界随 `-i` 收缩。两层循环，比较次数 `n(n-1)/2` ，复杂度 O(n²) ；只交换相邻元素，因此 **稳定** 。

改进一： **加 flag，已有序就提前退出** 。最好的情况（输入已排好）复杂度降到 O(n) ——这正是第三部分 break 的经典用法：

```cpp
void bubbleSortFlag(int a[], int n) {
    for (int i = 0; i < n - 1; ++i) {
        bool swapped = false;                  // reset every round
        for (int j = 0; j < n - 1 - i; ++j)
            if (a[j] > a[j + 1]) {
                int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
                swapped = true;
            }
        if (!swapped) break;                   // no swap means already sorted
    }
}
```

改进二： **记录最后交换位置，收缩下一轮边界** 。内层扫描时记住最后一次发生交换的下标 `last` ，则 `last` 之后的元素全部就位，下一轮只需扫到 `last` 。外层从「数 `n-1` 轮」改成「边界收缩到 0」，只剩一重循环，部分有序的数据收益明显：

```cpp
void bubbleSortShrink(int a[], int n) {
    int end = n - 1;                           // unsorted region is [0, end]
    while (end > 0) {
        int last = 0;
        for (int j = 0; j < end; ++j)
            if (a[j] > a[j + 1]) {
                int t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
                last = j;                      // remember where the last swap was
            }
        end = last;                            // everything after last is ordered
    }
}
```

{{< figure src="/images/acm/0003-loop-practice/2026-12-15_20-37-19_bubble-shrink.png" caption="<span class=\"figure-number\">Figure 7: </span>冒泡排序改进版：用最后交换位置收缩边界，外层从计数改为 while" width="90%" >}}


### 例 11：选择排序——每轮只换一次 {#例-11-选择排序-每轮只换一次}

每轮只做 **一次** 交换，是它和冒泡的本质区别：

```cpp
void selectionSort(int a[], int n) {
    for (int i = 0; i < n - 1; ++i) {
        int min = i;                           // assume a[i] is the smallest
        for (int j = i + 1; j < n; ++j)
            if (a[j] < a[min]) min = j;
        if (min != i) {                        // skip when already in place
            int t = a[i]; a[i] = a[min]; a[min] = t;
        }
    }
}
```

比较次数仍是 O(n²) ，但交换最多 `n-1` 次：当元素是「移动代价很高的大记录」（结构体、字符串）时，写操作少就是优势。代价是 **不稳定** ——远距离交换会打乱相等元素的相对次序。

改进： **双向选择，一趟同时找最小和最大** ，未排序区间 `[lo, hi]` 每轮从两端各归位一个元素，循环轮数减半：

```cpp
void selectionSortTwoWay(int a[], int n) {
    int lo = 0, hi = n - 1;
    while (lo < hi) {
        int min = lo, max = hi;
        for (int j = lo; j <= hi; ++j) {
            if (a[j] < a[min]) min = j;
            if (a[j] > a[max]) max = j;
        }
        int t = a[min]; a[min] = a[lo]; a[lo] = t;
        if (max == lo) max = min;              // the max WAS a[lo], now moved
        t = a[max]; a[max] = a[hi]; a[hi] = t;
        ++lo; --hi;
    }
}
```

注意 `max =` lo= 的修正：最大值恰好在 `lo` 时，先前的交换已把它挪到 `min` 的新位置，不修正就会把错误元素换到右端——这是双向选择排序最经典的坑。

进阶： **堆排序——选择排序的树形化** 。不用 O(n) 时间找极值，而是维护一个大根堆，每次取堆顶。「筛选」用循环完成，全程无递归：

```cpp
void siftDown(int a[], int i, int n) {
    while (true) {                             // descend one path, not a loop over all
        int l = 2 * i + 1, r = l + 1, big = i;
        if (l < n && a[l] > a[big]) big = l;
        if (r < n && a[r] > a[big]) big = r;
        if (big == i) break;                   // heap property restored
        int t = a[i]; a[i] = a[big]; a[big] = t;
        i = big;
    }
}

void heapSort(int a[], int n) {
    for (int i = n / 2 - 1; i >= 0; --i)       // build heap bottom-up
        siftDown(a, i, n);
    for (int end = n - 1; end > 0; --end) {    // extract max repeatedly
        int t = a[0]; a[0] = a[end]; a[end] = t;
        siftDown(a, 0, end);
    }
}
```

建堆 O(n) 、每次取出 O(log n) ，总计 O(n log n) 且 **原地** ——对内存敏感的场合比需要辅助数组的归并排序友好。


### 例 12：插入排序——近乎有序时最快 {#例-12-插入排序-近乎有序时最快}

像理扑克牌：把每张新牌插入左边已经排好的部分。内层是 **while** 循环而不是 `for` ，因为不知道要往左挪多少格：

```cpp
void insertionSort(int a[], int n) {
    for (int i = 1; i < n; ++i) {
        int key = a[i], j = i - 1;
        while (j >= 0 && a[j] > key) {          // shift greater ones right
            a[j + 1] = a[j];
            --j;
        }
        a[j + 1] = key;                        // drop the card here
    }
}
```

已有序时只比较、不移动，最好 O(n) ；完全逆序时是 O(n²) 。 **稳定** ，且对「近乎有序」的数据极快——这也是 `std::sort` 在小区间（通常 `n <` 16= ）切换到插入排序的原因。

改进一： **二分插入排序** 。先用二分（还记得第八部分的左闭右开区间吗）定位插入点，比较次数降到 O(n log n) ；但元素的 **移动** 仍是 O(n²) ，所以总复杂度不变，赢在比较代价高的场景：

```cpp
void binaryInsertionSort(int a[], int n) {
    for (int i = 1; i < n; ++i) {
        int key = a[i];
        int lo = 0, hi = i;                    // first position >= key
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (a[mid] < key) lo = mid + 1;    // invariant: a[lo..hi) unplaced
            else hi = mid;
        }
        for (int j = i; j > lo; --j) a[j] = a[j - 1];  // shift right
        a[lo] = key;
    }
}
```

改进二： **希尔排序——插入排序加大跨步** 。当 `i` 远离位置（逆序数据）时，插入排序每次只挪一格是万恶之源；按增量 `gap` 先粗排、再逐步收窄，远距离元素一步到位：

```cpp
void shellSort(int a[], int n) {
    for (int gap = n / 2; gap > 0; gap /= 2)    // simple gap sequence
        for (int i = gap; i < n; ++i) {
            int key = a[i], j = i - gap;
            while (j >= 0 && a[j] > key) {      // gapped insertion sort
                a[j + gap] = a[j];
                j -= gap;
            }
            a[j + gap] = key;
        }
}
```

复杂度取决于增量序列： `n/2, n/4, ..., 1` 约 O(n^1.5) ，换更好的序列（如 Sedgewick）可接近 O(n log n) 。注意插入排序是稳定的，希尔排序 **不是** ——大步交换会跳过相等元素。


### 例 13：计数排序——不比较的 O(n) {#例-13-计数排序-不比较的-o--n}

前面所有算法都在「比较」上做文章；当键是 **小范围整数** 时，可以直接数个数：

```cpp
void countingSort(int a[], int n, int maxVal) {
    int cnt[MAXV + 1] = {0};
    for (int i = 0; i < n; ++i) cnt[a[i]]++;               // 1. count
    for (int v = 1; v <= maxVal; ++v) cnt[v] += cnt[v - 1]; // 2. prefix sum
    int tmp[N];
    for (int i = n - 1; i >= 0; --i)                       // 3. scan backward
        tmp[--cnt[a[i]]] = a[i];
    for (int i = 0; i < n; ++i) a[i] = tmp[i];             // 4. copy back
}
```

三个单层循环，复杂度 O(n + k) （k 为值域）。倒数第二步 **倒序** 扫描配合递减计数，让相等元素保持原相对次序，因此 **稳定** 。代价是吃内存（值域大时不可用）且只适用于整数键——这正是桶排序思想的线性版本。


### 例 14：不用递归的快速排序——partition 是纯循环 {#例-14-不用递归的快速排序-partition-是纯循环}

快速排序常写成递归，但「partition 一趟划分」本身就是标准的循环；把递归改成显式栈（第三部分跳出多层循环的同一思路），全程可以只用循环：

```cpp
int partition(int a[], int lo, int hi) {   // Lomuto scheme, pivot = a[hi]
    int pivot = a[hi], i = lo;
    for (int j = lo; j < hi; ++j)           // single loop over the range
        if (a[j] < pivot) {
            int t = a[i]; a[i] = a[j]; a[j] = t;
            ++i;
        }
    int t = a[i]; a[i] = a[hi]; a[hi] = t;  // park the pivot
    return i;
}

void quickSortIterative(int a[], int n) {
    int stack[N], top = -1;                 // explicit stack replaces recursion
    stack[++top] = 0; stack[++top] = n - 1;
    while (top >= 0) {
        int hi = stack[top--], lo = stack[top--];
        if (lo < hi) {
            int p = partition(a, lo, hi);
            stack[++top] = lo;  stack[++top] = p - 1;  // left subrange
            stack[++top] = p + 1; stack[++top] = hi;   // right subrange
        }
    }
}
```

平均 O(n log n) ；最坏 O(n²) ——退化场景是 pivot 恰好是极值（对已有序输入，固定取 `a[hi]` 就中招）。缓解：三数取中或随机化 pivot。这也是 `std::sort` 的底座（内省排序：快排为主、递归过深换堆排、小区间换插入排序）。


### 排序算法选型表 {#排序算法选型表}

| 算法    | 最好       | 平均       | 最坏       | 稳定 | 原地 | 循环骨架               |
|-------|----------|----------|----------|----|----|--------------------|
| 冒泡+flag | O(n)       | O(n²)      | O(n²)      | 是 | 是 | 双重循环 + break       |
| 选择（双向） | O(n²)      | O(n²)      | O(n²)      | 否 | 是 | while 收缩 + 扫描      |
| 插入    | O(n)       | O(n²)      | O(n²)      | 是 | 是 | for + while 左移       |
| 希尔    | O(n log n) | O(n^1.5)   | O(n²)      | 否 | 是 | gap 双循环 + while     |
| 堆排    | O(n log n) | O(n log n) | O(n log n) | 否 | 是 | 循环 sift-down         |
| 计数    | O(n+k)     | O(n+k)     | O(n+k)     | 是 | 否 | 三个单层循环           |
| 快排（栈版） | O(n log n) | O(n log n) | O(n²)      | 否 | 是 | partition 循环 + 栈 while |

实战结论：ACM 手写 `std::sort` 即可，但要知道 **n ≤ 5000 才敢用 O(n²)** ，要知道 **近乎有序** 数据插入排序可能反超 `std::sort` ，要知道 **值域小** 时计数排序就是 O(n) ——这些都是循环次数直接换算出来的结论。


### 例 15：二分查找——只循环，不递归 {#例-15-二分查找-只循环-不递归}

排序把无序变有序，查找则反过来吃有序的红利：线性扫描是 O(n) ，二分把区间每次砍半，O(log n) 。难点不在循环本身，而在守住两件东西： **区间怎么定义、mid 怎么排除** 。

先写最常见的 **左闭右闭** 版，返回命中下标（不存在时返回 -1 ）：

```cpp
int bsearchClosed(int a[], int n, int x) {
    int lo = 0, hi = n - 1;          // closed interval [lo, hi]
    while (lo <= hi) {
        int mid = (lo + hi) / 2;
        if (a[mid] == x) return mid;
        if (a[mid] < x) lo = mid + 1;  // rule: the tested mid leaves the range
        else hi = mid - 1;
    }
    return -1;
}
```

每轮要么命中返回，要么把 `mid` 排除后继续：区间严格变小，必然终止（又见面「严格递减且有下界就不会死」）。恰好 `log₂n` 轮—— `n` 取 10⁶ 也只要 20 轮，这就是对数的力量。

再写和第八部分左闭右开约定一致的 **插入点** 版，它对应标准库的 `lower_bound` （第一个「大于等于 x 」的元素下标）：

```cpp
int lowerBound(int a[], int n, int x) {   // first index with a[i] >= x
    int lo = 0, hi = n;                   // half-open interval: [lo, hi)
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;     // same as (lo+hi)/2, no overflow
        if (a[mid] < x) lo = mid + 1;     // mid is out, skip past it
        else hi = mid;                    // mid may be the answer, keep it
    }
    return lo;                            // equals the insertion point
}
```

{{< figure src="/images/acm/0003-loop-practice/2026-12-15_20-45-56_binary-lower-bound.png" caption="<span class=\"figure-number\">Figure 8: </span>左闭右开区间的二分：每轮 mid 要么被排除，要么成为新的右边界" width="90%" >}}

两版的差别只在 **区间约定的配套** ：右闭区间排除 mid 用 `mid - 1` 或 `mid + 1` ；左闭右开区间的右侧本来就开，只能 `lo = mid + 1` / `hi = mid` （ `hi` 绝不能再减一，否则会把可能答案挡在区间外）。把两种约定的配套写混，轻则漏解，重则死循环——这正是第八部分差一错误的重灾区。把判定里的 `a[mid] < x` 改为 `a[mid] <` x= ，就得到 `upper_bound` （第一个大于 x 的位置），标准库两个函数不过是这两行的不同填法。

ACM 里真正的杀器是 **二分答案** ：当「可行性随候选值单调」时，不在数组上二分，而在答案值域上二分判定。循环骨架原封不动，只把判定从 `a[mid]` 换成一次可行检验：

```cpp
// Minimize the maximum segment length: split the sequence into
// at most k consecutive segments, minimize the largest segment sum.
bool feasible(long long limit) {
    int parts = 1;
    long long cur = 0;
    for (int i = 0; i < n; ++i) {
        if (w[i] > limit) return false;    // a single item exceeds the limit
        if (cur + w[i] > limit) { ++parts; cur = 0; }  // start a new segment
        cur += w[i];
    }
    return parts <= k;
}

long long lo = max(w), hi = total;          // search over the answer range
while (lo < hi) {
    long long mid = lo + (hi - lo) / 2;
    if (feasible(mid)) hi = mid;            // feasible: try even smaller
    else lo = mid + 1;                      // infeasible: raise the floor
}
// lo is the minimum feasible limit
```

总代价 O(log V × O(feasible))——判定里的单层循环呼应第七部分：内层线性、外层对数。经典题型「最大最小间距」（ Aggressive cows 型： `m` 头牛进畜栏，最大化任意两头牛的最小间距）就是它：feasible(d) 按「从小到大贪心试放，间距小于 `d` 的位置跳过」统计能否放下 `m` 头，再对 `d` 二分。二分答案的本质是 **不枚举答案、只判定答案** 。

最后一类变体连显式比较都没有——利用局部单调性直接收缩，例如山脉数组找峰值：

```cpp
int peakIndex(int a[], int n) {              // strictly up then strictly down
    int lo = 0, hi = n - 1;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (a[mid] > a[mid + 1]) hi = mid;    // peak is at mid or to its left
        else lo = mid + 1;
    }
    return lo;
}
```

没有 == 判定、没有递归，一重循环、每轮区间必缩，这就是把「二分」还原成它本来的样子： **循环 + 单调性** 。

二分查找变体小结：

| 变体 | 区间约定 | 判定                             | 循环退出时得到 |
|----|------|--------------------------------|---------|
| 查找下标 | 左闭右闭 | `a[mid]` 与 x 三比较             | 命中或 -1   |
| 插入点 | 左闭右开 | `a[mid] < x ? lo=mid+1 : hi=mid` | 第一个 ≥ x 的下标 |
| 二分答案 | 答案值域 | `feasible(mid)` 单调判定         | 最小可行/最大可行 |
| 峰值 | 左闭右闭 | `a[mid] > a[mid+1]`              | 峰顶下标    |


## 第七部分：循环即复杂度 {#第七部分-循环即复杂度}


### 循环次数就是复杂度 {#循环次数就是复杂度}

复杂度分析的全部秘密： **数清每行代码被执行多少次** 。加法法则——顺序执行的代码取最大量级；乘法法则——嵌套循环取次数乘积。常见量级从低到高有 O(1)、O(log n)、O(n)、O(n log n)、O(n²)、O(2ⁿ)、O(n!)。

{{< figure src="/images/acm/0003-loop-practice/2026-12-15_19-29-02_complexity-ladder.png" caption="<span class=\"figure-number\">Figure 9: </span>常见复杂度阶梯（从 O(1) 到 O(n³)）" width="90%" >}}

几个判断要点：

-   **只关注执行次数最多的那段代码** ，常数项全部忽略—— `O(3n)` 就是 `O(n)` 。
-   两层 `for` 并列（不嵌套）还是 O(n)；两层嵌套才是 O(n²)。
-   嵌套循环执行次数若与输入规模无关（内层固定 100 次），仍是 O(n)。
-   递归用递归树数节点， `fib` 的朴素递归是 O(2ⁿ)。


### 量级直觉：为什么三层循环很危险 {#量级直觉-为什么三层循环很危险}

`while (i < n) i = i*2;` 跑 `log₂n` 次； `i = i*3;` 是 O(log₃n) = O(log n)（底数忽略）。而 `n = 1000` 时：单层 10³、两层 10⁶、三层 10⁹——每秒 10⁹ 条简单指令的 CPU，三层嵌套哪怕循环体只有 `i++` 也接近 1 秒。ACM 题目的时间限制通常是 1 秒， **n³ 算法在 n=1000 时就是 TLE** ，这个数字要背下来。


### 优化循环的三个方向 {#优化循环的三个方向}

优化的核心只有一句： **把嵌套改成并列** 。展开成三条：

1.  **降低量级** ：重新设计算法，从 O(n²) 到 O(n log n)。例如求 a+b+c=n 的勾股数，三层枚举可剪到两层（ `c` 由 `n-a-b` 直接算出），这就是剪枝。
2.  **减少内层工作量** ：循环体内提公因式、把不变量移出循环、数组访问换指针。
3.  **改善访存** ：把迭代次数多的循环放在内层、连续访问代替跳跃访问，对 cache 更友好。

优先级永远是 1 &gt; 2 &gt; 3：算法量级差一级，常数优化追不回来。


## 第八部分：边界，「左闭右开」与差一错误 {#第八部分-边界-左闭右开-与差一错误}

Python 的 `range(1, 8)` 不含 8——这个设计可以追到 Dijkstra 1982 年的手稿《Why numbering should start at zero》。Dijkstra 证明：表示 2 到 12 的序列有四种写法，只有 **2 ≤ i &lt; 13** 同时满足——

-   长度可直接由上下界相减得到，无需额外运算；
-   下界用 ≤ 可以自然表示从 0 开始的序列；
-   空序列表示为 `2 ≤ i < 2` ，语义自然。

C++ 的 STL 迭代器区间 `[begin, end)` 遵循同一约定： `end` 指向最后一个元素的下一个位置。这样做对迭代器也最友好——++ 与 != 两个操作即可完成遍历。

落到自己写代码上，三条军规：

1.  遍历 `n` 个元素，下标从 `0` 到 `n-1` ，条件写 **i &lt; n** ；写 `i<=n` 就是缓冲区越界。
2.  需要「长度」的场合（子数组、区间 DP、滑动窗口），永远优先左闭右开 `[l, r)` ，长度就是 `r - l` ，区间拼接无缝。
3.  拿不准时 **把 n=1、n=2 的边界手动模拟一遍** ——边界值测试的基本假设就是「大量缺陷发生在边界上」。


## 第九部分：递归与循环，怎么选 {#第九部分-递归与循环-怎么选}

理论结论： **可以** ，因为任何递归都是显式/隐式使用调用栈，改写成循环时手动维护这个栈即可；尾递归优化的本质更是直接把尾递归编译成循环。

工程上的选择标准更朴素：

| 维度 | 循环       | 递归             |
|----|----------|----------------|
| 时间 | 无调用开销，快 | 函数调用有开销   |
| 空间 | O(1) 常见  | 每层一帧，深了会爆栈 |
| 代码 | 冗长，要显式推进 | 短，贴近问题定义 |
| 领地 | 线性遍历、模拟、递推 | 树/图、回溯、分治、子问题 |
| 坑 | 死循环、边界 | 爆栈、重复子问题（需 memo） |

新手常见误区是「为了酷炫写递归」：阶乘、斐波那契、数组求和这类 **线性结构问题** ，循环递推永远更好；只有当问题天然是「自我相似」的（树高 = 1 + max(左右子树高)）时，递归才给出最短且最不易错的表述。


## 练习列表 {#练习列表}

按难度递增，建议按顺序刷：

1.  输入 n，输出 `1+2+...+n` 与 `n!` （注意溢出与 `long long` ）
2.  输入 n，判断素数；再输出 100 以内所有素数
3.  输入一个三位数，判断是否水仙花数
4.  输入两个正整数，输出它们的最大公约数与最小公倍数
5.  输入 n，输出斐波那契数列第 n 项（递推，非递归）
6.  用欧几里得算法做第 4 题，并口述循环不变式
7.  打印 5×5 星号方阵、等腰三角形、九九乘法表
8.  输入一串整数，以 EOF 结束，输出它们的和与平均值
9.  输入 n，反转一个整数（注意负数与末尾零）
10. 判断回文字符串（双指针 `while` 循环）
11. 用埃氏筛求 n=10⁶ 以内素数个数
12. 枚举 1..100 的所有勾股数（两层循环 + 剪枝）
13. 手写冒泡、选择、插入排序，并各自的其中一个改进版本写出来
14. 用计数排序给 10⁶ 个 0..999 的整数排序，再和 O(n²) 版本对比耗时
15. 分别用左闭右闭和左闭右开写二分查找，在 n=1、n=2、目标在两端时验证正确性
16. 用二分答案解决「最大最小间距」题，并写清楚 feasible 为什么单调

> 循环是算法的体力，边界是算法的精度，复杂度是算法的账本。三者都兑现之后，才有资格谈「聪明」。
