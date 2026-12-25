---
title: "堆栈：后进先出的线性结构与 DFS 基础"
author: ["Donald Lo"]
date: 2026-12-24
lastmod: 2026-12-24T14:19:41+08:00
tags: ["ACM", "C++", "栈", "堆栈", "DFS", "线性表"]
draft: false
---

<div class="ox-hugo-toc toc">

<div class="heading">Table of Contents</div>

- [堆栈是什么：只在一端操作的线性表](#堆栈是什么-只在一端操作的线性表)
    - [栈的定义（数据结构教材）](#栈的定义-数据结构教材)
    - [历史小贴士：栈是怎么来的？](#历史小贴士-栈是怎么来的)
    - [LIFO 原则：后进先出](#lifo-原则-后进先出)
    - [栈顶与栈底：只有栈顶可访问，其余元素对外不可见](#栈顶与栈底-只有栈顶可访问-其余元素对外不可见)
    - [与线性表的关系：受限的线性表（0013 的延伸，只在一端插删）](#与线性表的关系-受限的线性表-0013-的延伸-只在一端插删)
- [栈的核心操作](#栈的核心操作)
    - [push：入栈，将元素压入栈顶](#push-入栈-将元素压入栈顶)
    - [pop：出栈，移除并返回栈顶元素](#pop-出栈-移除并返回栈顶元素)
    - [top / peek：取栈顶元素但不移除](#top-peek-取栈顶元素但不移除)
    - [empty：判断栈是否为空](#empty-判断栈是否为空)
    - [size：返回元素个数](#size-返回元素个数)
    - [边界：空栈执行 pop / top 的行为未定义，ACM 中必须先判空](#边界-空栈执行-pop-top-的行为未定义-acm-中必须先判空)
- [两种实现方式](#两种实现方式)
    - [顺序栈：基于 std::vector 或数组，栈顶指向末尾，入栈出栈均为 O(1)（对照 0013 顺序表）](#顺序栈-基于-std-vector-或数组-栈顶指向末尾-入栈出栈均为-o--1--对照-0013-顺序表)
    - [链式栈：基于单链表，头插头删，入栈出栈均为 O(1)（对照 0013 单链表）](#链式栈-基于单链表-头插头删-入栈出栈均为-o--1--对照-0013-单链表)
    - [两者对比：空间开销、缓存友好性、代码复杂度](#两者对比-空间开销-缓存友好性-代码复杂度)
    - [ACM 选型：除非有特殊内存限制，否则优先使用 std::stack](#acm-选型-除非有特殊内存限制-否则优先使用-std-stack)
- [STL: std::stack](#stl-std-stack)
    - [容器适配器本质：底层默认 std::deque，也可指定 std::vector 或 std::list](#容器适配器本质-底层默认-std-deque-也可指定-std-vector-或-std-list)
    - [常用成员函数：push / pop / top / empty / size](#常用成员函数-push-pop-top-empty-size)
    - [与 std::queue 的对照：同属受限容器，只操作一端 vs 两端](#与-std-queue-的对照-同属受限容器-只操作一端-vs-两端)
- [经典应用](#经典应用)
    - [括号匹配：扫描字符串，左括号入栈，遇到右括号时与栈顶匹配](#括号匹配-扫描字符串-左括号入栈-遇到右括号时与栈顶匹配)
    - [表达式求值：中缀表达式 → 后缀表达式（逆波兰表达式）→ 基于栈计算](#表达式求值-中缀表达式-后缀表达式-逆波兰表达式-基于栈计算)
    - [递归模拟：用显式栈替代系统调用栈，将递归改写为迭代（与 0014 BFS 队列对照）](#递归模拟-用显式栈替代系统调用栈-将递归改写为迭代-与-0014-bfs-队列对照)
- [实际能接触到的栈应用实例](#实际能接触到的栈应用实例)
    - [浏览器的前进与后退](#浏览器的前进与后退)
    - [撤销与重做（Undo / Redo）](#撤销与重做-undo-redo)
    - [函数调用栈与递归](#函数调用栈与递归)
    - [编译器中的括号匹配与语法检查](#编译器中的括号匹配与语法检查)
    - [深度优先搜索（DFS）与回溯](#深度优先搜索-dfs-与回溯)
    - [单调栈：找「下一个更大元素」](#单调栈-找-下一个更大元素)
- [栈在算法题中的应用样例](#栈在算法题中的应用样例)
    - [样例一：有效的括号（Valid Parentheses）](#样例一-有效的括号-valid-parentheses)
        - [题目描述](#题目描述)
        - [解题思路](#解题思路)
        - [参考代码](#参考代码)
        - [复杂度分析](#复杂度分析)
    - [样例二：逆波兰表达式求值（Evaluate Reverse Polish Notation）](#样例二-逆波兰表达式求值-evaluate-reverse-polish-notation)
        - [题目描述](#题目描述)
        - [解题思路](#解题思路)
        - [参考代码](#参考代码)
        - [复杂度分析](#复杂度分析)
    - [样例三：每日温度（Daily Temperatures）](#样例三-每日温度-daily-temperatures)
        - [题目描述](#题目描述)
        - [解题思路](#解题思路)
        - [参考代码](#参考代码)
        - [复杂度分析](#复杂度分析)
- [栈与队列的对照表](#栈与队列的对照表)
- [练习建议](#练习建议)
- [相关链接](#相关链接)
- [下一站](#下一站)

</div>
<!--endtoc-->



## 堆栈是什么：只在一端操作的线性表 {#堆栈是什么-只在一端操作的线性表}


### 栈的定义（数据结构教材） {#栈的定义-数据结构教材}

栈（Stack）是一种特殊的线性表，仅允许在表的一端进行插入和删除操作，另一端为固定端。

-   栈顶（top）：允许插入和删除操作的一端。
-   栈底（bottom）：固定的一端，不允许进行插入和删除操作。
-   后进先出（LIFO，Last In First Out）：最后插入的元素最先被删除，最先插入的元素最后被删除。
-   空栈：不含任何元素的栈。

栈的基本操作通常包括：

1.  初始化：构造一个空栈。
2.  入栈（Push）：在栈顶插入一个元素。
3.  出栈（Pop）：删除栈顶元素，并返回其值。
4.  取栈顶元素（GetTop / Peek）：读取栈顶元素的值，但不删除。
5.  判空（Empty）：判断栈是否为空。
6.  求栈长度（Size）：返回栈中元素个数。

在 ACM 竞赛中，理解这几个操作的语义，比背诵实现代码更重要。


### 历史小贴士：栈是怎么来的？ {#历史小贴士-栈是怎么来的}

栈作为数据结构并非凭空出现，它与早期计算机对「子程序调用」和「表达式求值」的需求密切相关：

-   1940s：Alan Turing 在 ACE 机设计中，提出用「埋葬与挖掘」（burial and exhumation）保存子程序返回地址，被视为调用栈（call stack）的雏形。
-   1950s：Klaus Samelson 与 Friedrich L. Bauer 为编译器中算术表达式求值，正式引入堆栈概念，并与逆波兰表示法（后缀表达式）配合使用。
-   1957：Charles Hamblin 独立提出用堆栈求值后缀表达式，进一步确立了栈在编译器中的地位。
-   1960s：Algol 60 等结构化编程语言普及后，栈成为处理递归调用与局部变量的标准机制，每个函数调用在栈上分配「栈帧」（stack frame）。

在 ACM 赛场上，当你写递归或手写 DFS 时，实际上就在复用这套几十年前的「栈」思想。


### LIFO 原则：后进先出 {#lifo-原则-后进先出}

栈只在栈顶进行插入和删除，最后进入的元素最先被移除，因此称为「后进先出」（Last-In, First-Out, LIFO）。

下图展示了一次完整的入栈 / 出栈过程：

{{< figure src="/images/acm/0015-stack/2026-12-24_lifo-process.svg" caption="<span class=\"figure-number\">Figure 1: </span>图 1：栈的 LIFO 入栈与出栈状态流转" width="90%" >}}


### 栈顶与栈底：只有栈顶可访问，其余元素对外不可见 {#栈顶与栈底-只有栈顶可访问-其余元素对外不可见}

栈的本质是受限访问的线性表：栈顶元素才是唯一可读、可写、可删除的元素，栈底以下的元素对外封闭。


### 与线性表的关系：受限的线性表（0013 的延伸，只在一端插删） {#与线性表的关系-受限的线性表-0013-的延伸-只在一端插删}

与 0013 介绍的通用线性表不同，栈放弃了随机访问和中间插删的能力，只保留一端操作。这种「以退为进」的限制，反而让栈在括号匹配、表达式求值、递归模拟等场景中更简洁、更不易出错。


## 栈的核心操作 {#栈的核心操作}


### push：入栈，将元素压入栈顶 {#push-入栈-将元素压入栈顶}


### pop：出栈，移除并返回栈顶元素 {#pop-出栈-移除并返回栈顶元素}


### top / peek：取栈顶元素但不移除 {#top-peek-取栈顶元素但不移除}


### empty：判断栈是否为空 {#empty-判断栈是否为空}


### size：返回元素个数 {#size-返回元素个数}


### 边界：空栈执行 pop / top 的行为未定义，ACM 中必须先判空 {#边界-空栈执行-pop-top-的行为未定义-acm-中必须先判空}


## 两种实现方式 {#两种实现方式}


### 顺序栈：基于 std::vector 或数组，栈顶指向末尾，入栈出栈均为 O(1)（对照 0013 顺序表） {#顺序栈-基于-std-vector-或数组-栈顶指向末尾-入栈出栈均为-o--1--对照-0013-顺序表}

```cpp
#include <vector>
#include <iostream>

int main() {
    std::vector<int> stk;

    stk.push_back(3);   // 入栈 3
    stk.push_back(5);   // 入栈 5
    stk.push_back(7);   // 入栈 7

    int top = stk.back();   // 取栈顶：7
    stk.pop_back();         // 出栈：移除 7

    bool empty = stk.empty();   // 判空
    int size = stk.size();      // 栈大小

    std::cout << top << " " << empty << " " << size << std::endl;
    return 0;
}
```


### 链式栈：基于单链表，头插头删，入栈出栈均为 O(1)（对照 0013 单链表） {#链式栈-基于单链表-头插头删-入栈出栈均为-o--1--对照-0013-单链表}

链式栈不需要连续内存，把链表头当作栈顶：入栈就是头插，出栈就是头删。ACM 中极少手写链式栈，除非题目限制内存或要求手写链表。


### 两者对比：空间开销、缓存友好性、代码复杂度 {#两者对比-空间开销-缓存友好性-代码复杂度}


### ACM 选型：除非有特殊内存限制，否则优先使用 std::stack {#acm-选型-除非有特殊内存限制-否则优先使用-std-stack}


## STL: std::stack {#stl-std-stack}


### 容器适配器本质：底层默认 std::deque，也可指定 std::vector 或 std::list {#容器适配器本质-底层默认-std-deque-也可指定-std-vector-或-std-list}


### 常用成员函数：push / pop / top / empty / size {#常用成员函数-push-pop-top-empty-size}


### 与 std::queue 的对照：同属受限容器，只操作一端 vs 两端 {#与-std-queue-的对照-同属受限容器-只操作一端-vs-两端}

```cpp
#include <stack>
#include <iostream>

int main() {
    std::stack<int> stk;
    stk.push(3);
    stk.push(5);

    int top = stk.top();   // 取栈顶，不移除
    stk.pop();             // 出栈

    if (!stk.empty()) {
        std::cout << stk.top() << std::endl;
    }
    return 0;
}
```


## 经典应用 {#经典应用}


### 括号匹配：扫描字符串，左括号入栈，遇到右括号时与栈顶匹配 {#括号匹配-扫描字符串-左括号入栈-遇到右括号时与栈顶匹配}

下图展示括号匹配的扫描过程：

{{< figure src="/images/acm/0015-stack/2026-12-24_bracket-matching.svg" caption="<span class=\"figure-number\">Figure 2: </span>图 2：括号匹配的栈扫描过程" width="90%" >}}


### 表达式求值：中缀表达式 → 后缀表达式（逆波兰表达式）→ 基于栈计算 {#表达式求值-中缀表达式-后缀表达式-逆波兰表达式-基于栈计算}

{{< figure src="/images/acm/0015-stack/2026-12-24_expression-evaluation.svg" caption="<span class=\"figure-number\">Figure 3: </span>图 3：中缀表达式到后缀表达式，再经栈计算得到结果" width="90%" >}}


### 递归模拟：用显式栈替代系统调用栈，将递归改写为迭代（与 0014 BFS 队列对照） {#递归模拟-用显式栈替代系统调用栈-将递归改写为迭代-与-0014-bfs-队列对照}


## 实际能接触到的栈应用实例 {#实际能接触到的栈应用实例}


### 浏览器的前进与后退 {#浏览器的前进与后退}

浏览器历史记录可以用两个栈实现：一个「后退栈」保存已访问页面，一个「前进栈」保存后退后可返回的页面。

访问新页面时，把当前页面压入后退栈，并清空前进栈；点击「后退」时，把当前页面压入前进栈，从后退栈弹出页面；点击「前进」时，反之。

下图展示两栈模型：

{{< figure src="/images/acm/0015-stack/2026-12-24_browser-history.svg" caption="<span class=\"figure-number\">Figure 4: </span>图 4：浏览器前进/后退的双栈模型" width="90%" >}}

```cpp
#include <stack>
#include <string>
#include <iostream>

int main() {
    std::stack<std::string> back;
    std::stack<std::string> forward;
    std::string current = "home.html";

    // 访问新页面
    auto visit = [&](const std::string& page) {
        if (!current.empty()) back.push(current);
        current = page;
        while (!forward.empty()) forward.pop();
        std::cout << "现在浏览: " << current << std::endl;
    };

    visit("a.html");
    visit("b.html");

    // 后退
    if (!back.empty()) {
        forward.push(current);
        current = back.top();
        back.pop();
        std::cout << "后退到: " << current << std::endl;
    }

    // 前进
    if (!forward.empty()) {
        back.push(current);
        current = forward.top();
        forward.pop();
        std::cout << "前进到: " << current << std::endl;
    }
    return 0;
}
```


### 撤销与重做（Undo / Redo） {#撤销与重做-undo-redo}

文本编辑器、图像软件中的 Undo/Redo 与浏览器历史原理相同：用一个栈记录用户的历史操作，Undo 时把最近操作弹出并压入重做栈；Redo 时从重做栈弹出并重新执行。新操作产生后，重做栈需要清空。


### 函数调用栈与递归 {#函数调用栈与递归}

程序运行时，每调用一个函数，系统就在调用栈上压入一个「栈帧」，保存参数、局部变量和返回地址；函数返回时，栈帧弹出。递归本质上就是不断压栈，直到遇到终止条件再逐层弹栈。

下图展示递归调用与返回的栈变化：

{{< figure src="/images/acm/0015-stack/2026-12-24_recursion-call-stack.svg" caption="<span class=\"figure-number\">Figure 5: </span>图 5：递归调用与返回的调用栈变化" width="90%" >}}

```cpp
#include <iostream>

void f(int n) {
    std::cout << "进入 f(" << n << ")" << std::endl;
    if (n > 0) {
        f(n - 1);
    }
    std::cout << "离开 f(" << n << ")" << std::endl;
}

int main() {
    f(3);
    return 0;
}
```

上面的输出会是先层层进入，再层层离开，正是 LIFO 的直观体现。


### 编译器中的括号匹配与语法检查 {#编译器中的括号匹配与语法检查}

代码编辑器在高亮括号或检查语法错误时，会扫描源码：遇到 \`(\`、\`[\`、\`{\` 入栈，遇到 \`)\`、\`]\`、\`}\` 时与栈顶比对，匹配则出栈，不匹配则报错。扫描结束后栈应为空，否则说明有未闭合的括号。

```cpp
#include <stack>
#include <string>
#include <iostream>

bool match(const std::string& s) {
    std::stack<char> stk;
    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') {
            stk.push(c);
        } else if (c == ')' || c == ']' || c == '}') {
            if (stk.empty()) return false;
            char top = stk.top();
            stk.pop();
            if ((c == ')' && top != '(') ||
                (c == ']' && top != '[') ||
                (c == '}' && top != '{')) {
                return false;
            }
        }
    }
    return stk.empty();
}

int main() {
    std::cout << match("([]){}") << std::endl;  // 1（匹配）
    std::cout << match("([)]") << std::endl;    // 0（不匹配）
    return 0;
}
```


### 深度优先搜索（DFS）与回溯 {#深度优先搜索-dfs-与回溯}

DFS 可以用递归（隐式栈）或显式 \`std::stack\` 实现。与 0014 中队列实现的 BFS 对照，DFS 总是沿着一条路径走到底，再回溯尝试其他分支，适合迷宫、N 皇后、全排列等问题。

下图展示图的 DFS 遍历顺序：

{{< figure src="/images/acm/0015-stack/2026-12-24_dfs-traversal.svg" caption="<span class=\"figure-number\">Figure 6: </span>图 6：图的 DFS 遍历结构图" width="90%" >}}

```cpp
#include <vector>
#include <stack>
#include <iostream>

int main() {
    // 图的邻接表
    std::vector<std::vector<int>> graph = {
        {1, 2},
        {0, 3},
        {0, 3},
        {1, 2}
    };
    int n = 4;
    std::vector<bool> visited(n, false);
    std::stack<int> stk;

    stk.push(0);
    visited[0] = true;
    while (!stk.empty()) {
        int u = stk.top();
        stk.pop();
        std::cout << u << " ";
        for (int v : graph[u]) {
            if (!visited[v]) {
                visited[v] = true;
                stk.push(v);
            }
        }
    }
    std::cout << std::endl;
    return 0;
}
```


### 单调栈：找「下一个更大元素」 {#单调栈-找-下一个更大元素}

给定一个数组，对每个元素找到它右边第一个比它大的数。单调栈维护一个「值从栈底到栈顶单调递减」的索引栈，遍历数组时，当遇到比栈顶元素更大的值，就依次弹出并记录答案。这是 ACM 赛场和面试中高频的栈应用。

下图展示单调栈的状态变化：

{{< figure src="/images/acm/0015-stack/2026-12-24_monotonic-stack.svg" caption="<span class=\"figure-number\">Figure 7: </span>图 7：单调栈在「下一个更大元素」问题中的状态变化" width="90%" >}}

```cpp
#include <stack>
#include <vector>
#include <iostream>

int main() {
    std::vector<int> a = {2, 1, 5, 3, 4};
    int n = a.size();
    std::vector<int> nxt(n, -1);
    std::stack<int> stk;

    for (int i = 0; i < n; ++i) {
        while (!stk.empty() && a[stk.top()] < a[i]) {
            nxt[stk.top()] = i;
            stk.pop();
        }
        stk.push(i);
    }

    for (int i = 0; i < n; ++i) {
        if (nxt[i] != -1) {
            std::cout << a[i] << " -> " << a[nxt[i]] << std::endl;
        }
    }
    return 0;
}
```


## 栈在算法题中的应用样例 {#栈在算法题中的应用样例}

下面给出三个可以直接提交的 ACM/洛谷样例，全部使用简单的 C++ 语法（不含 class、template），方便你直接复制到评测机运行。


### 样例一：有效的括号（Valid Parentheses） {#样例一-有效的括号-valid-parentheses}


#### 题目描述 {#题目描述}

给定一个只包括 '('、')'、'{'、'}'、'['、']' 的字符串 s，判断字符串是否有效。

有效字符串需满足：

1.  左括号必须用相同类型的右括号闭合。
2.  左括号必须以正确的顺序闭合。
3.  每个右括号都有一个对应的相同类型的左括号。


#### 解题思路 {#解题思路}

遍历字符串中的每个字符：

-   如果是左括号（(、{、[），将其入栈。
-   如果是右括号（)、}、]），检查栈是否为空，以及栈顶元素是否是对应的左括号。如果是，则出栈；否则返回无效。
-   遍历结束后，栈必须为空，否则说明有未闭合的左括号。


#### 参考代码 {#参考代码}

```cpp
#include <stack>
#include <string>
#include <iostream>

bool isValid(const std::string& s) {
    std::stack<char> stk;
    for (char c : s) {
        if (c == '(' || c == '{' || c == '[') {
            stk.push(c);
        } else {
            if (stk.empty()) return false;
            char top = stk.top();
            stk.pop();
            if ((c == ')' && top != '(') ||
                (c == '}' && top != '{') ||
                (c == ']' && top != '[')) {
                return false;
            }
        }
    }
    return stk.empty();
}

int main() {
    std::string s;
    std::cin >> s;
    std::cout << (isValid(s) ? "true" : "false") << std::endl;
    return 0;
}
```


#### 复杂度分析 {#复杂度分析}

-   时间复杂度：O(n)，n 为字符串长度，每个字符最多入栈出栈一次。
-   空间复杂度：O(n)，最坏情况下所有字符都是左括号，全部入栈。


### 样例二：逆波兰表达式求值（Evaluate Reverse Polish Notation） {#样例二-逆波兰表达式求值-evaluate-reverse-polish-notation}


#### 题目描述 {#题目描述}

给定一个逆波兰表达式（后缀表达式）的字符串数组 tokens，计算并返回表达式的值。

有效的运算符包括 +、-、\*、/。每个操作数可以是整数或另一个逆波兰表达式。除法向零截断。


#### 解题思路 {#解题思路}

逆波兰表达式天然适合用栈求值：

-   遍历 tokens 中的每个元素。
-   如果是数字，将其入栈。
-   如果是运算符，从栈中弹出两个数（先弹出的是右操作数，后弹出的是左操作数），进行运算，再将结果入栈。
-   遍历结束后，栈中仅剩一个元素，即为最终结果。


#### 参考代码 {#参考代码}

```cpp
#include <stack>
#include <string>
#include <vector>
#include <iostream>
#include <sstream>

int evalRPN(const std::vector<std::string>& tokens) {
    std::stack<long long> stk;
    for (const std::string& token : tokens) {
        if (token == "+" || token == "-" || token == "*" || token == "/") {
            long long b = stk.top(); stk.pop();
            long long a = stk.top(); stk.pop();
            long long res = 0;
            if (token == "+") res = a + b;
            else if (token == "-") res = a - b;
            else if (token == "*") res = a * b;
            else if (token == "/") res = a / b;
            stk.push(res);
        } else {
            stk.push(std::stoll(token));
        }
    }
    return static_cast<int>(stk.top());
}

int main() {
    std::string line;
    std::getline(std::cin, line);
    std::vector<std::string> tokens;
    std::stringstream ss(line);
    std::string token;
    while (ss >> token) {
        tokens.push_back(token);
    }
    std::cout << evalRPN(tokens) << std::endl;
    return 0;
}
```

输入示例（以空格分隔）：
\`\`\`
2 1 + 3 \*
\`\`\`
对应中缀表达式 (2 + 1) \* 3，输出 9。


#### 复杂度分析 {#复杂度分析}

-   时间复杂度：O(n)，n 为 token 的数量，每个 token 处理一次。
-   空间复杂度：O(n)，栈中最多存储约 n/2 个操作数。


### 样例三：每日温度（Daily Temperatures） {#样例三-每日温度-daily-temperatures}


#### 题目描述 {#题目描述}

给定一个整数数组 temperatures，表示每天的温度，返回一个数组 answer，使得 answer[i] 是在第 i 天后还要等多少天才能遇到更高的温度。如果在这之后都没有更高的温度，则 answer[i] = 0。


#### 解题思路 {#解题思路}

这是典型的「下一个更大元素」问题，可以用单调栈解决：

-   从数组左到右遍历，栈中存储索引，保证栈内对应的温度单调递减。
-   当遇到当前温度高于栈顶索引对应的温度时，说明找到了栈顶元素的「下一个更高温度」，弹出栈顶并记录天数差。
-   将当前索引入栈。
-   遍历结束后，栈中剩余元素没有更高温度，answer 值保持为 0。

下图展示单调栈的状态变化：

{{< figure src="/images/acm/0015-stack/2026-12-24_daily-temperatures.svg" caption="<span class=\"figure-number\">Figure 8: </span>图 8：「每日温度」问题中单调栈的状态变化" width="90%" >}}


#### 参考代码 {#参考代码}

```cpp
#include <vector>
#include <stack>
#include <iostream>

std::vector<int> dailyTemperatures(const std::vector<int>& temperatures) {
    int n = temperatures.size();
    std::vector<int> answer(n, 0);
    std::stack<int> stk; // 存储索引，对应温度单调递减

    for (int i = 0; i < n; ++i) {
        while (!stk.empty() && temperatures[i] > temperatures[stk.top()]) {
            int idx = stk.top();
            stk.pop();
            answer[idx] = i - idx;
        }
        stk.push(i);
    }
    return answer;
}

int main() {
    std::vector<int> temps = {73, 74, 75, 71, 69, 72, 76, 73};
    std::vector<int> res = dailyTemperatures(temps);
    for (int x : res) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    return 0;
}
```

输出示例：
\`\`\`
1 1 4 2 1 1 0 0
\`\`\`


#### 复杂度分析 {#复杂度分析}

-   时间复杂度：O(n)，每个索引最多入栈一次、出栈一次。
-   空间复杂度：O(n)，栈中最多存储 n 个索引，answer 数组也为 O(n)。


## 栈与队列的对照表 {#栈与队列的对照表}

| 特性   | 栈 (Stack)  | 队列 (Queue)  |
|------|------------|-------------|
| 原则   | LIFO（后进先出） | FIFO（先进先出） |
| 操作端 | 一端（栈顶） | 两端（队头入、队尾出） |
| 典型算法 | DFS、回溯、括号匹配 | BFS、滑动窗口、任务调度 |
| STL 容器 | std::stack  | std::queue    |


## 练习建议 {#练习建议}

1.  用 std::vector 手写一次顺序栈，分别测试入栈、出栈、取栈顶。
2.  用栈解决括号匹配类题目（如洛谷中关于合法括号序列的题）。
3.  尝试将一个简单的递归函数（如阶乘或斐波那契）改写为基于栈的迭代形式。
4.  与 0014 的 BFS 对照练习：同一张图，分别用队列 BFS 和栈 DFS 遍历，比较访问顺序。
5.  尝试用两个栈实现浏览器的前进/后退，或用单调栈解决「下一个更大元素」类题目。


## 相关链接 {#相关链接}

-   [std::stack - cppreference](https://en.cppreference.com/w/cpp/container/stack)
-   [ACM 线性表：定义、结构与代码框架](../0013-linear-list)
-   [ACM 队列：先进先出的线性结构与 BFS 基础](../0014-queue)


## 下一站 {#下一站}

栈掌握后，建议转向二叉树与递归/DFS，或优先队列与堆（priority_queue）。
