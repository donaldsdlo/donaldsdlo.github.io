---
title: "ACM 队列：先进先出的线性结构与 BFS 基础"
author: ["Donald Lo"]
date: 2026-12-23
lastmod: 2026-12-24T11:44:34+08:00
tags: ["ACM", "数据结构", "队列", "BFS"]
draft: false
---

<div class="ox-hugo-toc toc">

<div class="heading">Table of Contents</div>

- [队列：先进先出的线性结构与 BFS 基础](#队列-先进先出的线性结构与-bfs-基础)
    - [引言：为什么需要队列](#引言-为什么需要队列)
        - [生活化类比：排队买票与打印任务](#生活化类比-排队买票与打印任务)
        - [队列的核心特性：FIFO（先进先出）](#队列的核心特性-fifo-先进先出)
        - [与线性表、栈的关系](#与线性表-栈的关系)
        - [ACM 中的典型出现场景](#acm-中的典型出现场景)
    - [队列的抽象数据类型（ADT）](#队列的抽象数据类型-adt)
        - [基本操作](#基本操作)
        - [时间复杂度要求](#时间复杂度要求)
        - [与栈的对比](#与栈的对比)
    - [顺序存储实现：循环数组队列](#顺序存储实现-循环数组队列)
        - [普通数组的问题](#普通数组的问题)
        - [循环数组：首尾相连](#循环数组-首尾相连)
        - [空与满的判断](#空与满的判断)
        - [C++ 代码框架（手写循环队列）](#c-plus-plus-代码框架-手写循环队列)
    - [链式存储实现：链式队列](#链式存储实现-链式队列)
        - [头尾指针](#头尾指针)
        - [虚拟头节点的讨论](#虚拟头节点的讨论)
        - [边界情况](#边界情况)
        - [C++ 代码框架](#c-plus-plus-代码框架)
    - [STL 容器：std::queue 与 std::deque](#stl-容器-std-queue-与-std-deque)
        - [std::queue 是容器适配器](#std-queue-是容器适配器)
        - [std::priority_queue（优先队列）切勿混淆](#std-priority-queue-优先队列-切勿混淆)
        - [容器选型建议表](#容器选型建议表)
    - [典型应用：BFS 与模拟](#典型应用-bfs-与模拟)
        - [图的广度优先搜索：队列是 BFS 的“心脏”](#图的广度优先搜索-队列是-bfs-的-心脏)
        - [二叉树的层序遍历](#二叉树的层序遍历)
        - [任务调度与打印队列模拟](#任务调度与打印队列模拟)
    - [动手题](#动手题)
        - [题目 1：手写循环数组队列](#题目-1-手写循环数组队列)
        - [题目 2：链式队列实现](#题目-2-链式队列实现)
        - [题目 3：图的广度优先搜索](#题目-3-图的广度优先搜索)
        - [题目 4：二叉树层序遍历](#题目-4-二叉树层序遍历)
        - [题目 5：滑动窗口最大值](#题目-5-滑动窗口最大值)
        - [题目 6：用两个栈模拟队列](#题目-6-用两个栈模拟队列)
        - [题目 7：用两个队列模拟栈](#题目-7-用两个队列模拟栈)
        - [题目 8：打印任务调度模拟](#题目-8-打印任务调度模拟)
        - [题目 9：热土豆游戏（约瑟夫变体）](#题目-9-热土豆游戏-约瑟夫变体)
        - [题目 10：优先任务调度（FIFO 与优先队列对比）](#题目-10-优先任务调度-fifo-与优先队列对比)
    - [一点收尾](#一点收尾)
- [相关链接](#相关链接)

</div>
<!--endtoc-->



## 队列：先进先出的线性结构与 BFS 基础 {#队列-先进先出的线性结构与-bfs-基础}


### 引言：为什么需要队列 {#引言-为什么需要队列}


#### 生活化类比：排队买票与打印任务 {#生活化类比-排队买票与打印任务}

在食堂打饭时，先到窗口的人先拿到饭，后来的人排在后面依次取餐。打印机接收多个打印任务时，也是先提交的先打印，后提交的后打印。这类“先来先服务”的场景，在计算机中用一种特殊的线性结构来描述——队列。


#### 队列的核心特性：FIFO（先进先出） {#队列的核心特性-fifo-先进先出}

队列是一种**先进先出**（First In, First Out, FIFO）的线性表。它只允许在一端进行插入操作（称为队尾，rear），在另一端进行删除操作（称为队首，front）。除了队尾入队和队首出队，不允许在队列中间任意位置插入或删除元素。


#### 与线性表、栈的关系 {#与线性表-栈的关系}

在 0013 线性表中，我们学习了可以在任意位置插入和删除元素的线性表。队列可以看作是在线性表基础上增加了严格访问限制后的受限结构：

-   线性表：任意位置可插入、删除、访问；
-   栈（LIFO）：只在一端操作（后进先出）；
-   队列（FIFO）：一端入队、另一端出队（先进先出）。

因此，掌握线性表是学习队列的前提，而队列又是图搜索、任务调度等更高级算法的基础。


#### ACM 中的典型出现场景 {#acm-中的典型出现场景}

队列在算法竞赛中无处不在，以下是几类最常见的应用：

1.  **图的广度优先搜索（BFS）**：BFS 逐层扩展，需要用队列保存“已发现但尚未展开”的节点，保证按层次顺序访问；
2.  **任务调度与模拟**：操作系统进程调度、打印队列、缓冲区管理；
3.  **滑动窗口问题**：维护一个固定长度或变长的窗口，元素按进入顺序依次离开；
4.  **二叉树层序遍历**：与 BFS 思想一致，按层访问树节点。


### 队列的抽象数据类型（ADT） {#队列的抽象数据类型-adt}


#### 基本操作 {#基本操作}

无论底层如何实现，队列都应提供以下基本操作，且时间复杂度应均为 O(1)：

| 操作    | 含义 | 说明       |
|-------|----|----------|
| push(x) | 入队 | 将元素 x 插入队尾 |
| pop()   | 出队 | 删除并返回队首元素 |
| front() | 取队首 | 返回队首元素，不删除 |
| back()  | 取队尾 | 返回队尾元素，不删除 |
| empty() | 判空 | 队列是否为空 |
| size()  | 长度 | 当前元素个数 |


#### 时间复杂度要求 {#时间复杂度要求}

入队和出队都是常数时间操作。如果某个实现使入队或出队需要 O(n) 时间（例如用普通数组且出队时前移所有元素），那么该实现不适合用于频繁操作的竞赛场景。


#### 与栈的对比 {#与栈的对比}

| 特性 | 队列 (Queue)  | 栈 (Stack)    |
|----|-------------|--------------|
| 访问原则 | FIFO（先进先出） | LIFO（后进先出） |
| 插入位置 | 队尾          | 栈顶          |
| 删除位置 | 队首          | 栈顶          |
| 典型应用 | BFS、任务调度、滑动窗口 | DFS、递归模拟、括号匹配 |


### 顺序存储实现：循环数组队列 {#顺序存储实现-循环数组队列}


#### 普通数组的问题 {#普通数组的问题}

如果用一个普通数组存储队列，并用 \`front\` 和 \`rear\` 两个下标分别指向队首和队尾，出队时每次都要将 \`front\` 之后的所有元素向前移动一位，时间复杂度为 O(n)。在元素较多或操作频繁时，这会导致超时。


#### 循环数组：首尾相连 {#循环数组-首尾相连}

将数组看作首尾相连的环形结构。\`front\` 和 \`rear\` 每次移动后取模：

```cpp
int next(int i, int capacity) {
    return (i + 1) % capacity;
}
```

入队时 \`rear = next(rear, capacity)\`，出队时 \`front = next(front, capacity)\`。这样避免了元素前移，入队出队均为 O(1)。


#### 空与满的判断 {#空与满的判断}

循环数组中，\`front == rear\` 既可能表示“队列为空”，也可能表示“队列已满”（当 rear 绕回 front 时）。常见有两种区分方法：

1.  **计数器法**：额外维护一个 \`size\` 变量记录当前元素个数。\`size ``= 0` 为空，`size =`` capacity\` 为满。实现最直观，推荐优先使用。
2.  **空一个单元法**：永不填满数组最后一个位置。当 \`(rear + 1) % capacity == front\` 时判定为队满。这样牺牲一个存储单元，但无需额外变量。

在 ACM 竞赛中，数据规模通常已知且不大，计数器法代码更少出错，推荐默认使用。


#### C++ 代码框架（手写循环队列） {#c-plus-plus-代码框架-手写循环队列}

下面给出一个基于固定容量数组的循环队列模板，适合元素类型已知且最大规模可预估的场景：

```cpp
#include <cstdio>
#include <stdexcept>

template <typename T, int CAPACITY>
class CircularQueue {
private:
    T data[CAPACITY];
    int front_;   // 队首下标
    int rear_;    // 队尾下标（指向下一个可插入位置）
    int size_;    // 当前元素个数

public:
    CircularQueue() : front_(0), rear_(0), size_(0) {}

    bool empty() const { return size_ == 0; }
    int size() const { return size_; }

    void push(const T& x) {
        if (size_ == CAPACITY) {
            throw std::overflow_error("queue is full");
        }
        data[rear_] = x;
        rear_ = (rear_ + 1) % CAPACITY;
        ++size_;
    }

    void pop() {
        if (size_ == 0) {
            throw std::underflow_error("queue is empty");
        }
        front_ = (front_ + 1) % CAPACITY;
        --size_;
    }

    T& front() {
        if (size_ == 0) {
            throw std::underflow_error("queue is empty");
        }
        return data[front_];
    }

    T& back() {
        if (size_ == 0) {
            throw std::underflow_error("queue is empty");
        }
        return data[(rear_ - 1 + CAPACITY) % CAPACITY];
    }
};
```


### 链式存储实现：链式队列 {#链式存储实现-链式队列}


#### 头尾指针 {#头尾指针}

链式队列不需要预先分配固定容量，元素按需动态分配。维护两个指针：

-   \`front\`：指向队首节点，出队时使用；
-   \`rear\`：指向队尾节点，入队时使用。

入队时在 \`rear\` 之后插入新节点并更新 \`rear\`；出队时删除 \`front\` 指向的节点并更新 \`front\`。两端操作均为 O(1)。


#### 虚拟头节点的讨论 {#虚拟头节点的讨论}

引入虚拟头节点可以统一处理空队列和单元素队列的边界情况，避免 \`front\` 或 \`rear\` 为空指针时的特殊判断。但在 ACM 竞赛中，如果数据规模较小且不介意少量边界判断，不带虚拟头节点的代码更简洁，也更容易在现场快速写对。


#### 边界情况 {#边界情况}

链式队列需要特别处理以下边界：

1.  空队列出队：应报错或返回错误标志，不能访问空指针；
2.  单元素出队：出队后 \`front\` 和 \`rear\` 都应置为空；
3.  内存管理：出队的节点应及时释放（或交给容器管理），避免内存泄漏。在竞赛环境中，程序结束后操作系统会回收内存，通常不必手动 \`delete\`，但养成良好习惯有助于避免长时运行的误判。


#### C++ 代码框架 {#c-plus-plus-代码框架}

```cpp
#include <cstdio>
#include <stdexcept>

template <typename T>
struct Node {
    T data;
    Node* next;
    Node(const T& x) : data(x), next(nullptr) {}
};

template <typename T>
class LinkedQueue {
private:
    Node<T>* front_;
    Node<T>* rear_;
    int size_;

public:
    LinkedQueue() : front_(nullptr), rear_(nullptr), size_(0) {}

    ~LinkedQueue() {
        while (!empty()) pop();
    }

    bool empty() const { return size_ == 0; }
    int size() const { return size_; }

    void push(const T& x) {
        Node<T>* node = new Node<T>(x);
        if (rear_ == nullptr) {
            front_ = rear_ = node;
        } else {
            rear_->next = node;
            rear_ = node;
        }
        ++size_;
    }

    void pop() {
        if (size_ == 0) {
            throw std::underflow_error("queue is empty");
        }
        Node<T>* tmp = front_;
        front_ = front_->next;
        if (front_ == nullptr) rear_ = nullptr;  // 队列变空
        delete tmp;
        --size_;
    }

    T& front() {
        if (size_ == 0) throw std::underflow_error("queue is empty");
        return front_->data;
    }

    T& back() {
        if (size_ == 0) throw std::underflow_error("queue is empty");
        return rear_->data;
    }
};
```


### STL 容器：std::queue 与 std::deque {#stl-容器-std-queue-与-std-deque}


#### std::queue 是容器适配器 {#std-queue-是容器适配器}

C++ 标准库提供了 \`std::queue&lt;T&gt;\`，它本身不是一个独立的容器，而是一个**容器适配器**（container adapter）。默认情况下，它基于 \`std::deque&lt;T&gt;\` 底层实现，只暴露入队、出队、取队首/队尾、判空、取长度等接口，不提供随机访问和遍历。

```cpp
#include <queue>
#include <cstdio>

int main() {
    std::queue<int> q;
    q.push(1);
    q.push(2);
    q.push(3);

    while (!q.empty()) {
        printf("%d\n", q.front());
        q.pop();
    }
    return 0;
}
```


#### std::priority_queue（优先队列）切勿混淆 {#std-priority-queue-优先队列-切勿混淆}

\`std::priority_queue\` 名字里虽然有“queue”，但它是基于堆实现的**优先队列**，每次弹出的是当前最大（或最小）元素，而不是最先进入的元素。它不是 FIFO 队列，在需要严格先进先出的场景（如 BFS）中不能使用。


#### 容器选型建议表 {#容器选型建议表}

| 场景                | 推荐容器              | 理由                 |
|-------------------|-------------------|--------------------|
| 严格 FIFO，只需两端操作 | `std::queue`          | 接口最简洁，语义明确 |
| 需要在两端都插入删除（如滑动窗口） | `std::deque`          | 支持头尾双端 O(1) 操作，可随机访问 |
| 需要每次取最大/最小元素 | `std::priority_queue` | 堆实现，O(log n) 插入删除 |
| 手写循环队列（固定容量，追求极致常数） | 原生数组 + 模运算     | 无动态分配，常数最小，适合规模已知场景 |


### 典型应用：BFS 与模拟 {#典型应用-bfs-与模拟}


#### 图的广度优先搜索：队列是 BFS 的“心脏” {#图的广度优先搜索-队列是-bfs-的-心脏}

BFS 从起点开始，逐层访问图中的节点。每访问一个节点，就将它的所有未访问邻居入队；每处理一个节点，就从队首出队。队列保证了节点按“发现顺序”被处理，从而保证了 BFS 的分层性质。

下面给出一个基于邻接表的无向图 BFS 框架：

```cpp
#include <vector>
#include <queue>
#include <cstdio>

const int MAXN = 100005;
std::vector<int> adj[MAXN];
bool visited[MAXN];

void bfs(int start, int n) {
    std::queue<int> q;
    q.push(start);
    visited[start] = true;

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        printf("%d ", u);

        for (int v : adj[u]) {
            if (!visited[v]) {
                visited[v] = true;
                q.push(v);
            }
        }
    }
}
```

如果把 \`std::queue\` 换成 \`std::stack\`，上面的代码就变成了 DFS（深度优先搜索），这正好体现了“同一套框架，不同容器产生不同搜索策略”的关键区别。


#### 二叉树的层序遍历 {#二叉树的层序遍历}

二叉树层序遍历与图 BFS 思想完全一致：从根节点入队，每次出队一个节点，访问它，然后将它的左右子节点入队。队列保证了按层从左到右的访问顺序。


#### 任务调度与打印队列模拟 {#任务调度与打印队列模拟}

在模拟题中，队列常用于表示一系列按到达顺序处理的任务。每个任务有到达时间和处理时长，用队列维护待处理任务，按 FIFO 顺序出队执行，即可模拟单服务器排队系统。


### 动手题 {#动手题}

下面 10 道题目按难度递增排列，覆盖队列的手写实现、STL 调用、BFS 搜索、单调队列、容器适配器和模拟类应用。题目描述、解题思路和代码均为原创，不直接摘录任何在线评测平台的页面内容。每题末尾给出可在 Luogu 上搜索的关键词，帮你找到对应的官方原题提交。


#### 题目 1：手写循环数组队列 {#题目-1-手写循环数组队列}

题目描述：实现一个基于固定容量数组的循环队列，容量为 N（题目给定）。支持以下操作：

-   \`PUSH x\`：将 x 入队；
-   \`POP\`：出队，若队列为空输出 \`EMPTY\`；
-   \`FRONT\`：输出队首元素，若队列为空输出 \`EMPTY\`；
-   \`BACK\`：输出队尾元素，若队列为空输出 \`EMPTY\`；
-   \`SIZE\`：输出当前元素个数；
-   \`CLEAR\`：清空队列。

输入第一行包含两个整数 N 和 M，分别表示容量和操作数。接下来 M 行每行一条操作。

解题思路：用数组 \`data[N]\` 存储元素，维护 \`front\`、\`rear\` 两个下标和一个 \`size\` 计数器。入队时 \`rear = (rear + 1) % N\`，出队时 \`front = (front + 1) % N\`。用 \`size\` 区分“队空”和“队满”，避免循环数组中首尾重合的歧义。所有操作均为 O(1)。

Luogu 搜索关键词：循环队列、队列模拟、模拟

```cpp
#include <cstdio>
#include <cstring>

int main() {
    int N, M;
    if (scanf("%d %d", &N, &M) != 2) return 0;

    int* data = new int[N];
    int front = 0, rear = 0, size = 0;

    char op[16];
    while (M--) {
        scanf("%s", op);
        if (strcmp(op, "PUSH") == 0) {
            int x;
            scanf("%d", &x);
            if (size == N) continue; // 队列满，竞赛中可按需扩展报错
            data[rear] = x;
            rear = (rear + 1) % N;
            ++size;
        } else if (strcmp(op, "POP") == 0) {
            if (size == 0) {
                printf("EMPTY\n");
            } else {
                printf("%d\n", data[front]);
                front = (front + 1) % N;
                --size;
            }
        } else if (strcmp(op, "FRONT") == 0) {
            if (size == 0) {
                printf("EMPTY\n");
            } else {
                printf("%d\n", data[front]);
            }
        } else if (strcmp(op, "BACK") == 0) {
            if (size == 0) {
                printf("EMPTY\n");
            } else {
                printf("%d\n", data[(rear - 1 + N) % N]);
            }
        } else if (strcmp(op, "SIZE") == 0) {
            printf("%d\n", size);
        } else if (strcmp(op, "CLEAR") == 0) {
            front = 0;
            rear = 0;
            size = 0;
        }
    }

    delete[] data;
    return 0;
}
```


#### 题目 2：链式队列实现 {#题目-2-链式队列实现}

题目描述：不用 STL 容器，自己用链表实现一个整数队列。支持 \`PUSH x\`、\`POP\`、\`FRONT\`、\`SIZE\` 操作。输入第一行是操作数 M，接下来 M 行是操作。每次 \`POP\` 输出出队元素，若队列为空输出 \`NULL\`；每次 \`FRONT\` 输出队首元素，若为空输出 \`NULL\`。

解题思路：维护 \`head\`（队首）和 \`tail\`（队尾）两个指针。入队时在 \`tail\` 之后新建节点并更新 \`tail\`；出队时删除 \`head\` 指向的节点并更新 \`head\`。出队后若队列变空，需同时将 \`tail\` 置为空。注意释放出队节点的内存（或在竞赛中让程序结束时由操作系统回收）。

Luogu 搜索关键词：链表、队列、链式存储

```cpp
#include <cstdio>
#include <cstring>

struct Node {
    int data;
    Node* next;
    Node(int x) : data(x), next(nullptr) {}
};

int main() {
    int M;
    scanf("%d", &M);

    Node* head = nullptr;
    Node* tail = nullptr;
    int size = 0;

    char op[16];
    while (M--) {
        scanf("%s", op);
        if (strcmp(op, "PUSH") == 0) {
            int x;
            scanf("%d", &x);
            Node* node = new Node(x);
            if (tail == nullptr) {
                head = tail = node;
            } else {
                tail->next = node;
                tail = node;
            }
            ++size;
        } else if (strcmp(op, "POP") == 0) {
            if (size == 0) {
                printf("NULL\n");
            } else {
                printf("%d\n", head->data);
                Node* tmp = head;
                head = head->next;
                if (head == nullptr) tail = nullptr;
                delete tmp;
                --size;
            }
        } else if (strcmp(op, "FRONT") == 0) {
            if (size == 0) {
                printf("NULL\n");
            } else {
                printf("%d\n", head->data);
            }
        } else if (strcmp(op, "SIZE") == 0) {
            printf("%d\n", size);
        }
    }

    while (head != nullptr) {
        Node* tmp = head;
        head = head->next;
        delete tmp;
    }

    return 0;
}
```


#### 题目 3：图的广度优先搜索 {#题目-3-图的广度优先搜索}

题目描述：给定一个包含 n 个点、m 条无向边的图，顶点编号从 1 到 n。给定起点 s，从 s 开始进行广度优先搜索，输出节点被访问的顺序。若图不连通，只输出起点所在连通分量的访问顺序。

输入格式：第一行 n、m、s；接下来 m 行每行两个整数 u、v，表示一条无向边。

解题思路：用 \`std::queue&lt;int&gt;\` 维护“已发现但尚未展开”的节点。起点入队并标记访问。每次出队一个节点 u，遍历 u 的所有邻居 v，若 v 未访问则标记并入队。队列的 FIFO 特性保证了按层次访问，即 BFS 的核心。

Luogu 搜索关键词：BFS、广度优先搜索、图遍历

```cpp
#include <cstdio>
#include <vector>
#include <queue>

const int MAXN = 100005;
std::vector<int> adj[MAXN];
bool visited[MAXN];

int main() {
    int n, m, s;
    scanf("%d %d %d", &n, &m, &s);

    for (int i = 0; i < m; ++i) {
        int u, v;
        scanf("%d %d", &u, &v);
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    std::queue<int> q;
    q.push(s);
    visited[s] = true;

    bool first = true;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        if (!first) printf(" ");
        printf("%d", u);
        first = false;

        for (int v : adj[u]) {
            if (!visited[v]) {
                visited[v] = true;
                q.push(v);
            }
        }
    }
    printf("\n");
    return 0;
}
```


#### 题目 4：二叉树层序遍历 {#题目-4-二叉树层序遍历}

题目描述：给定一个有 n 个节点的二叉树，节点编号从 1 到 n。输入每个节点的左右子节点编号（0 表示无子节点）。从根节点 1 开始，输出层序遍历序列（从上到下、同层从左到右）。

解题思路：层序遍历与图 BFS 思想完全一致。根节点入队，每次出队一个节点，访问它，然后将它的左子和右子（若存在）依次入队。队列保证了同层节点按从左到右的顺序被处理。

Luogu 搜索关键词：二叉树、层序遍历、BFS

```cpp
#include <cstdio>
#include <queue>
#include <vector>

int main() {
    int n;
    scanf("%d", &n);

    std::vector<int> left(n + 1), right(n + 1);
    for (int i = 1; i <= n; ++i) {
        scanf("%d %d", &left[i], &right[i]);
    }

    std::queue<int> q;
    q.push(1);

    bool first = true;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        if (!first) printf(" ");
        printf("%d", u);
        first = false;

        if (left[u] != 0) q.push(left[u]);
        if (right[u] != 0) q.push(right[u]);
    }
    printf("\n");
    return 0;
}
```


#### 题目 5：滑动窗口最大值 {#题目-5-滑动窗口最大值}

题目描述：给定一个长度为 n 的整数数组和窗口大小 k。窗口从数组最左侧开始向右滑动，每次向右移动一位。每次滑动后，输出当前窗口内所有元素的最大值。

输入格式：第一行 n 和 k；第二行 n 个整数表示数组。

解题思路：普通 \`std::queue\` 只能在两端操作，无法在窗口滑动时从队尾删除“不再可能成为最大值”的旧元素。应使用 \`std::deque\` 维护一个单调递减队列：新元素入队前，从队尾弹出所有比它小的元素；队头始终是当前窗口的最大值；当队头元素的下标超出窗口左边界时，从队头弹出。每个元素最多入队一次、出队一次，总时间 O(n)。

Luogu 搜索关键词：滑动窗口、单调队列、deque

```cpp
#include <cstdio>
#include <deque>
#include <vector>

int main() {
    int n, k;
    scanf("%d %d", &n, &k);

    std::vector<int> a(n);
    for (int i = 0; i < n; ++i) {
        scanf("%d", &a[i]);
    }

    std::deque<int> dq; // 存下标，维护单调递减
    bool first = true;

    for (int i = 0; i < n; ++i) {
        while (!dq.empty() && a[dq.back()] <= a[i]) {
            dq.pop_back();
        }
        dq.push_back(i);

        while (!dq.empty() && dq.front() <= i - k) {
            dq.pop_front();
        }

        if (i >= k - 1) {
            if (!first) printf(" ");
            printf("%d", a[dq.front()]);
            first = false;
        }
    }
    printf("\n");
    return 0;
}
```


#### 题目 6：用两个栈模拟队列 {#题目-6-用两个栈模拟队列}

题目描述：不使用队列容器，只用两个 \`std::stack&lt;int&gt;\` 实现一个支持 \`PUSH\` 和 \`POP\` 的队列。输入一系列操作，每次 \`POP\` 输出出队元素。

解题思路：维护栈 A（入栈）和栈 B（出栈）。\`PUSH\` 时直接压入栈 A。\`POP\` 时，若栈 B 非空则从栈 B 弹出；若栈 B 为空，则将栈 A 的所有元素依次弹出并压入栈 B，再从栈 B 弹出栈顶。这样每个元素最多被压栈和弹栈各两次，摊销时间 O(1)。

Luogu 搜索关键词：栈模拟队列、两个栈、适配器

```cpp
#include <cstdio>
#include <cstring>
#include <stack>

int main() {
    int M;
    if (scanf("%d", &M) != 1) return 0;

    std::stack<int> stkA, stkB;

    char op[16];
    while (M--) {
        scanf("%s", op);
        if (strcmp(op, "PUSH") == 0) {
            int x;
            scanf("%d", &x);
            stkA.push(x);
        } else if (strcmp(op, "POP") == 0) {
            if (stkB.empty()) {
                while (!stkA.empty()) {
                    stkB.push(stkA.top());
                    stkA.pop();
                }
            }
            if (!stkB.empty()) {
                printf("%d\n", stkB.top());
                stkB.pop();
            } else {
                printf("EMPTY\n");
            }
        }
    }
    return 0;
}
```


#### 题目 7：用两个队列模拟栈 {#题目-7-用两个队列模拟栈}

题目描述：不使用栈容器，只用两个 \`std::queue&lt;int&gt;\` 实现一个支持 \`PUSH\` 和 \`POP\` 的栈（后进先出）。输入一系列操作，每次 \`POP\` 输出出栈元素。

解题思路：维护主队列 Q1 和辅助队列 Q2。\`PUSH\` 时将新元素压入非空的那个队列。\`POP\` 时，将非空队列的前 n-1 个元素依次移到另一个队列，剩下的最后一个元素即为栈顶，将其弹出并输出。交换两个队列的角色，继续下一轮。

Luogu 搜索关键词：队列模拟栈、两个队列、适配器

```cpp
#include <cstdio>
#include <cstring>
#include <queue>

int main() {
    int M;
    if (scanf("%d", &M) != 1) return 0;

    std::queue<int> Q1, Q2;

    char op[16];
    while (M--) {
        scanf("%s", op);
        if (strcmp(op, "PUSH") == 0) {
            int x;
            scanf("%d", &x);
            if (!Q1.empty()) Q1.push(x);
            else if (!Q2.empty()) Q2.push(x);
            else Q1.push(x);
        } else if (strcmp(op, "POP") == 0) {
            std::queue<int>* mainQ = !Q1.empty() ? &Q1 : &Q2;
            std::queue<int>* auxQ = !Q1.empty() ? &Q2 : &Q1;

            while (mainQ->size() > 1) {
                auxQ->push(mainQ->front());
                mainQ->pop();
            }

            if (!mainQ->empty()) {
                printf("%d\n", mainQ->front());
                mainQ->pop();
            } else {
                printf("EMPTY\n");
            }
        }
    }
    return 0;
}
```


#### 题目 8：打印任务调度模拟 {#题目-8-打印任务调度模拟}

题目描述：一台打印机每秒可以打印一页。有 n 个打印任务按到达顺序排队，第 i 个任务在时间 t_i 到达，需要 p_i 页打印。若多个任务在同一时刻到达，按输入顺序排队。打印机始终处理队首任务，处理完一个再处理下一个。求每个任务完成打印的时刻。

输入格式：第一行 n；接下来 n 行每行 t_i 和 p_i。

解题思路：用 \`std::queue\` 维护待处理任务队列。维护当前时间 \`now\`。每次从队首取出任务，若 \`now &lt; t_i\`，则打印机空闲等待，\`now\` 跳到 \`t_i\`；任务处理耗时 p_i 秒，完成时刻为 \`now + p_i\`，更新 \`now\`。按 FIFO 顺序处理所有任务即可。

Luogu 搜索关键词：模拟、队列调度、打印机

```cpp
#include <cstdio>
#include <queue>

struct Task {
    int arrive, pages, id;
};

int main() {
    int n;
    scanf("%d", &n);

    std::queue<Task> q;
    for (int i = 0; i < n; ++i) {
        int t, p;
        scanf("%d %d", &t, &p);
        q.push({t, p, i});
    }

    long long now = 0;
    std::vector<long long> finish(n);

    while (!q.empty()) {
        Task task = q.front();
        q.pop();
        if (now < task.arrive) now = task.arrive;
        now += task.pages;
        finish[task.id] = now;
    }

    for (int i = 0; i < n; ++i) {
        printf("%lld\n", finish[i]);
    }
    return 0;
}
```


#### 题目 9：热土豆游戏（约瑟夫变体） {#题目-9-热土豆游戏-约瑟夫变体}

题目描述：n 个孩子围成一个圈，编号 1 到 n。从 1 号开始传递一个“热土豆”，每传递 k 次，当前持有土豆的孩子出局，土豆交给下一个孩子继续传递。重复此过程直到所有人出局。输出出局顺序。

解题思路：用队列模拟圆环。将 1 到 n 依次入队。每次出队 k-1 个孩子后立即重新入队（表示土豆继续传递），第 k 个孩子出队并输出（表示出局）。重复直到队列为空。队列的先进先出天然适合模拟圆环传递。

Luogu 搜索关键词：约瑟夫环、队列模拟、热土豆

```cpp
#include <cstdio>
#include <queue>

int main() {
    int n, k;
    scanf("%d %d", &n, &k);

    std::queue<int> q;
    for (int i = 1; i <= n; ++i) {
        q.push(i);
    }

    bool first = true;
    while (!q.empty()) {
        for (int i = 0; i < k - 1; ++i) {
            int x = q.front();
            q.pop();
            q.push(x);
        }
        int out = q.front();
        q.pop();
        if (!first) printf(" ");
        printf("%d", out);
        first = false;
    }
    printf("\n");
    return 0;
}
```


#### 题目 10：优先任务调度（FIFO 与优先队列对比） {#题目-10-优先任务调度-fifo-与优先队列对比}

题目描述：有 n 个任务，每个任务有到达时间 t_i、处理时长 p_i 和优先级 w_i（数值越大优先级越高）。有两种调度策略：

-   策略 A（FIFO）：严格按到达时间顺序处理，用普通队列；
-   策略 B（优先）：每次从所有已到达尚未处理的任务中选优先级最高的处理，用优先队列。

求两种策略下所有任务完成的总时间（makespan），并输出两者之差。

解题思路：策略 A 直接用 \`std::queue\` 按到达顺序模拟。策略 B 用 \`std::priority_queue\`，元素包含优先级、到达时间、处理时长；每次从已到达任务中弹出优先级最高的处理。若当前没有已到达任务，时间跳转到下一个任务的到达时刻。对比两种策略的总耗时，体会 FIFO 与优先队列的语义差异。

Luogu 搜索关键词：优先队列、任务调度、priority_queue

```cpp
#include <cstdio>
#include <queue>
#include <vector>
#include <algorithm>

struct Task {
    int t, p, w, id;
};

int main() {
    int n;
    scanf("%d", &n);

    std::vector<Task> tasks(n);
    for (int i = 0; i < n; ++i) {
        scanf("%d %d %d", &tasks[i].t, &tasks[i].p, &tasks[i].w);
        tasks[i].id = i;
    }

    // 按到达时间排序，便于逐步加入就绪队列
    std::sort(tasks.begin(), tasks.end(), [](const Task& a, const Task& b) {
        return a.t < b.t;
    });

    // 策略 A：FIFO，严格按到达顺序处理
    long long nowA = 0;
    for (int i = 0; i < n; ++i) {
        if (nowA < tasks[i].t) nowA = tasks[i].t;
        nowA += tasks[i].p;
    }
    long long makespanA = nowA;

    // 策略 B：优先队列，每次从已到达任务中选优先级最高的处理
    // 数值越大优先级越高；同优先级时先到达的先处理
    auto cmp = [](const Task& a, const Task& b) {
        if (a.w != b.w) return a.w < b.w;
        return a.t > b.t;
    };
    std::priority_queue<Task, std::vector<Task>, decltype(cmp)> pq(cmp);

    long long nowB = 0;
    int idx = 0;

    // 加载时间 0 已到达的任务
    while (idx < n && tasks[idx].t <= nowB) {
        pq.push(tasks[idx]);
        ++idx;
    }

    while (!pq.empty() || idx < n) {
        if (pq.empty()) {
            // 没有可处理任务，跳到下一个到达时刻
            nowB = tasks[idx].t;
            while (idx < n && tasks[idx].t <= nowB) {
                pq.push(tasks[idx]);
                ++idx;
            }
        } else {
            Task cur = pq.top();
            pq.pop();
            nowB += cur.p;
            // 处理期间新到达的任务加入就绪队列
            while (idx < n && tasks[idx].t <= nowB) {
                pq.push(tasks[idx]);
                ++idx;
            }
        }
    }
    long long makespanB = nowB;

    // 输出两种策略总时间之差（A - B）
    printf("%lld\n", makespanA - makespanB);
    return 0;
}
```


### 一点收尾 {#一点收尾}

队列是学习完线性表后的自然下一站，它的核心思想——只在两端操作、先进先出——看似简单，却是图搜索、任务调度、滑动窗口等大量算法的基石。

掌握队列后，建议将注意力转向以下方向之一：

1.  **树与图论基础**：BFS 是图论入门的必备工具，二叉树、最短路径等都会频繁出现队列；
2.  **DFS 与回溯搜索**：把栈作为队列的对照组，理解搜索策略的差异；
3.  **优先队列与堆**：在 \`std::priority_queue\` 的基础上，学习 Dijkstra 最短路径等贪心算法。

带着“什么时候该用 FIFO 队列，什么时候该用优先队列，什么时候该用栈”这个问题继续前进，下一站的路会更清晰。


## 相关链接 {#相关链接}

-   [std::queue - cppreference](https://en.cppreference.com/w/cpp/container/queue)
-   [std::priority_queue - cppreference](https://en.cppreference.com/w/cpp/container/priority_queue)
