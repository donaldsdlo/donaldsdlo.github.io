---
title: "优先队列与堆：按优先级出队的容器与堆排序"
author: ["Donald Lo"]
date: 2026-12-25
lastmod: 2026-12-25T19:01:39+08:00
tags: ["ACM", "C++", "优先队列", "堆", "priority_queue", "堆排序"]
draft: false
---

<div class="ox-hugo-toc toc">

<div class="heading">Table of Contents</div>

- [优先队列与堆：按优先级出队的容器与堆排序](#优先队列与堆-按优先级出队的容器与堆排序)
    - [优先队列是什么：按优先级而非到达顺序出队](#优先队列是什么-按优先级而非到达顺序出队)
    - [与普通队列的对比：FIFO vs 优先级出队](#与普通队列的对比-fifo-vs-优先级出队)
    - [堆（Heap）的本质：完全二叉树的数组实现，父子节点满足堆序性质](#堆-heap-的本质-完全二叉树的数组实现-父子节点满足堆序性质)
    - [最大堆与最小堆：std::priority_queue 默认最大堆](#最大堆与最小堆-std-priority-queue-默认最大堆)
- [核心操作](#核心操作)
    - [push：入队，O(log n)](#push-入队-o--log-n)
    - [pop：出队（移除优先级最高元素），O(log n)](#pop-出队-移除优先级最高元素-o--log-n)
    - [top：取优先级最高元素，O(1)](#top-取优先级最高元素-o--1)
    - [empty / size](#empty-size)
    - [边界：空队列执行 pop / top 行为未定义](#边界-空队列执行-pop-top-行为未定义)
- [STL: std::priority_queue](#stl-std-priority-queue)
    - [容器适配器本质：底层默认 std::vector，也可指定 std::deque](#容器适配器本质-底层默认-std-vector-也可指定-std-deque)
    - [常用成员函数：push / pop / top / empty / size](#常用成员函数-push-pop-top-empty-size)
    - [自定义比较器：std::greater 实现最小堆；结构体重载 operator&lt; 或传入比较仿函数](#自定义比较器-std-greater-实现最小堆-结构体重载-operator-或传入比较仿函数)
    - [与 std::queue / std::stack 的对照表](#与-std-queue-std-stack-的对照表)
- [经典应用](#经典应用)
    - [TopK 问题：维护前 K 大/小元素](#topk-问题-维护前-k-大-小元素)
    - [合并有序链表 / 有序数组：多路归并](#合并有序链表-有序数组-多路归并)
    - [Huffman 编码：贪心选取两个最小权重节点](#huffman-编码-贪心选取两个最小权重节点)
    - [任务调度：按优先级或截止时间调度](#任务调度-按优先级或截止时间调度)
- [堆排序（Heap Sort）](#堆排序-heap-sort)
    - [原理：建大顶堆，依次将堆顶与末尾交换并重新堆化](#原理-建大顶堆-依次将堆顶与末尾交换并重新堆化)
    - [时间复杂度：O(n log n)，空间复杂度：O(1)](#时间复杂度-o--n-log-n--空间复杂度-o--1)
    - [与快速排序、归并排序的对比](#与快速排序-归并排序的对比)
- [参考代码](#参考代码)
    - [示例一：std::priority_queue 基本用法（最大堆）](#示例一-std-priority-queue-基本用法-最大堆)
    - [示例二：最小堆（std::greater）](#示例二-最小堆-std-greater)
    - [示例三：TopK 前 K 大数](#示例三-topk-前-k-大数)
    - [示例四：手写堆的向下调整与堆排序](#示例四-手写堆的向下调整与堆排序)
- [练习建议](#练习建议)
- [相关链接](#相关链接)
- [下一站](#下一站)

</div>
<!--endtoc-->



## 优先队列与堆：按优先级出队的容器与堆排序 {#优先队列与堆-按优先级出队的容器与堆排序}


### 优先队列是什么：按优先级而非到达顺序出队 {#优先队列是什么-按优先级而非到达顺序出队}

优先队列（Priority Queue）是一种特殊的队列，元素不按进入顺序出队，而是按「优先级」出队：优先级最高的元素总是最先被取出。

在 ACM 竞赛中，优先队列常用于：

-   始终取出当前「最小」或「最大」元素（如 Dijkstra 最短路、Prim 最小生成树）。
-   维护前 K 大或前 K 小元素（TopK 问题）。
-   贪心算法中反复选取当前最优元素（如 Huffman 编码）。


### 与普通队列的对比：FIFO vs 优先级出队 {#与普通队列的对比-fifo-vs-优先级出队}

下图展示普通队列与优先队列的出队顺序差异：

{{< figure src="/images/acm/0016-priority-queue/2026-12-25_queue-vs-pq.svg" caption="<span class=\"figure-number\">Figure 1: </span>图 1：普通队列与优先队列的出队顺序对比" width="90%" >}}


### 堆（Heap）的本质：完全二叉树的数组实现，父子节点满足堆序性质 {#堆-heap-的本质-完全二叉树的数组实现-父子节点满足堆序性质}

堆是一种特殊的完全二叉树，满足「堆序性质」：

-   最大堆：每个父节点的值都大于或等于其子节点的值，堆顶（根节点）是整个堆中的最大值。
-   最小堆：每个父节点的值都小于或等于其子节点的值，堆顶是整个堆中的最小值。

堆通常用数组实现：对于下标为 i 的节点，其左孩子下标为 2\*i+1，右孩子下标为 2\*i+2，父节点下标为 (i-1)/2。

下图展示最大堆的数组表示：

{{< figure src="/images/acm/0016-priority-queue/2026-12-25-heap-array.svg" caption="<span class=\"figure-number\">Figure 2: </span>图 2：最大堆的树形结构与数组下标关系" width="90%" >}}


### 最大堆与最小堆：std::priority_queue 默认最大堆 {#最大堆与最小堆-std-priority-queue-默认最大堆}

C++ 标准库 \`std::priority_queue\` 默认是最大堆：\`top()\` 返回当前优先级最大的元素。若需要最小堆，可使用 \`std::greater\` 作为比较器。


## 核心操作 {#核心操作}


### push：入队，O(log n) {#push-入队-o--log-n}

将新元素放在堆的末尾，然后「向上调整」（sift up），与父节点比较并交换，直到满足堆序性质。


### pop：出队（移除优先级最高元素），O(log n) {#pop-出队-移除优先级最高元素-o--log-n}

将堆顶元素移除，把最后一个元素移到堆顶，然后「向下调整」（sift down），与子节点比较并交换，直到满足堆序性质。


### top：取优先级最高元素，O(1) {#top-取优先级最高元素-o--1}

直接返回堆顶元素，不移除。


### empty / size {#empty-size}

判断是否为空，返回元素个数。


### 边界：空队列执行 pop / top 行为未定义 {#边界-空队列执行-pop-top-行为未定义}

ACM 中必须在调用 \`pop()\` 或 \`top()\` 之前先检查 \`empty()\`。


## STL: std::priority_queue {#stl-std-priority-queue}


### 容器适配器本质：底层默认 std::vector，也可指定 std::deque {#容器适配器本质-底层默认-std-vector-也可指定-std-deque}

\`std::priority_queue\` 是容器适配器，底层默认使用 \`std::vector\` 存储数据，通过 \`push\`/\`pop\`/\`top\` 接口暴露堆操作。


### 常用成员函数：push / pop / top / empty / size {#常用成员函数-push-pop-top-empty-size}


### 自定义比较器：std::greater 实现最小堆；结构体重载 operator&lt; 或传入比较仿函数 {#自定义比较器-std-greater-实现最小堆-结构体重载-operator-或传入比较仿函数}

\`std::priority_queue\` 有三个模板参数：元素类型、底层容器类型、比较仿函数类型。默认使用 \`std::less\`，即最大堆。若要最小堆，可传入 \`std::greater&lt;T&gt;\`。

下图展示最大堆与最小堆的出队差异：

{{< figure src="/images/acm/0016-priority-queue/2026-12-25-max-min-heap.svg" caption="<span class=\"figure-number\">Figure 3: </span>图 3：最大堆与最小堆的堆顶元素不同" width="90%" >}}


### 与 std::queue / std::stack 的对照表 {#与-std-queue-std-stack-的对照表}

| 特性   | 栈 (Stack) | 队列 (Queue) | 优先队列 (Priority Queue) |
|------|-----------|------------|-----------------------|
| 原则   | LIFO（后进先出） | FIFO（先进先出） | 优先级最高者先出      |
| 操作端 | 一端（栈顶） | 两端（队头/队尾） | 堆顶（优先级最高元素） |
| 插入复杂度 | O(1)       | O(1)       | O(log n)              |
| 删除复杂度 | O(1)       | O(1)       | O(log n)              |
| 查询复杂度 | O(1)       | O(1)       | O(1)                  |
| STL 容器 | std::stack | std::queue | std::priority_queue   |


## 经典应用 {#经典应用}


### TopK 问题：维护前 K 大/小元素 {#topk-问题-维护前-k-大-小元素}

给定 N 个数，找出其中前 K 大的数。可以用大小为 K 的最小堆维护：遍历所有数，若堆未满则入堆；若堆已满且当前数大于堆顶，则弹出堆顶并入堆当前数。遍历结束后，堆中即为前 K 大数。


### 合并有序链表 / 有序数组：多路归并 {#合并有序链表-有序数组-多路归并}

给定 K 个有序数组（或链表），将它们合并为一个有序序列。可用优先队列维护每个数组的当前最小元素，每次弹出最小值并从对应数组取下一个元素入堆，直到所有数组遍历完。时间复杂度 O(N log K)，N 为总元素个数。


### Huffman 编码：贪心选取两个最小权重节点 {#huffman-编码-贪心选取两个最小权重节点}

Huffman 编码构建时，每次从所有节点中选取权重最小的两个节点合并，生成新节点权重等于两者之和，再放回集合。重复直到只剩一个节点。优先队列可高效完成反复选取两个最小元素的操作。


### 任务调度：按优先级或截止时间调度 {#任务调度-按优先级或截止时间调度}

操作系统或调度系统中，任务带有优先级或截止时间。优先队列可快速取出当前应优先执行的任务，实现贪心调度。


## 堆排序（Heap Sort） {#堆排序-heap-sort}


### 原理：建大顶堆，依次将堆顶与末尾交换并重新堆化 {#原理-建大顶堆-依次将堆顶与末尾交换并重新堆化}

堆排序分两阶段：

1.  建堆：将无序数组调整为最大堆，时间复杂度 O(n)。
2.  排序：重复将堆顶（最大值）与当前未排序部分的末尾交换，缩小未排序范围，并对新堆顶进行向下调整，时间复杂度 O(n log n)。

下图展示堆排序的一次迭代：

{{< figure src="/images/acm/0016-priority-queue/2026-12-25-heap-sort.svg" caption="<span class=\"figure-number\">Figure 4: </span>图 4：堆排序的流程概览" width="90%" >}}


### 时间复杂度：O(n log n)，空间复杂度：O(1) {#时间复杂度-o--n-log-n--空间复杂度-o--1}

堆排序是原地排序，不需要额外的 O(n) 空间（归并排序需要），且最坏情况也是 O(n log n)（快速排序最坏 O(n^2)）。


### 与快速排序、归并排序的对比 {#与快速排序-归并排序的对比}

| 排序算法 | 平均时间   | 最坏时间   | 空间     | 稳定性 |
|------|--------|--------|--------|-----|
| 快速排序 | O(n log n) | O(n^2)     | O(log n) | 不稳定 |
| 归并排序 | O(n log n) | O(n log n) | O(n)     | 稳定 |
| 堆排序 | O(n log n) | O(n log n) | O(1)     | 不稳定 |

在 ACM 中，除非需要稳定性或原地排序，否则 \`std::sort\`（内省排序）通常足够；堆排序更多用于理解堆的性质，或在内存极度受限的场景使用。


## 参考代码 {#参考代码}


### 示例一：std::priority_queue 基本用法（最大堆） {#示例一-std-priority-queue-基本用法-最大堆}

```cpp
#include <queue>
#include <vector>
#include <iostream>

int main() {
    std::priority_queue<int> pq;  // 默认最大堆

    pq.push(30);
    pq.push(10);
    pq.push(20);
    pq.push(50);

    while (!pq.empty()) {
        std::cout << pq.top() << " ";  // 50 30 20 10
        pq.pop();
    }
    std::cout << std::endl;
    return 0;
}
```


### 示例二：最小堆（std::greater） {#示例二-最小堆-std-greater}

```cpp
#include <queue>
#include <vector>
#include <iostream>

int main() {
    std::priority_queue<int, std::vector<int>, std::greater<int>> pq;  // 最小堆

    pq.push(30);
    pq.push(10);
    pq.push(20);

    while (!pq.empty()) {
        std::cout << pq.top() << " ";  // 10 20 30
        pq.pop();
    }
    std::cout << std::endl;
    return 0;
}
```


### 示例三：TopK 前 K 大数 {#示例三-topk-前-k-大数}

```cpp
#include <queue>
#include <vector>
#include <iostream>

int main() {
    int n, k;
    std::cin >> n >> k;

    std::priority_queue<int, std::vector<int>, std::greater<int>> pq;  // 维护前 K 大的最小堆

    for (int i = 0; i < n; ++i) {
        int x;
        std::cin >> x;
        if ((int)pq.size() < k) {
            pq.push(x);
        } else if (x > pq.top()) {
            pq.pop();
            pq.push(x);
        }
    }

    std::vector<int> result;
    while (!pq.empty()) {
        result.push_back(pq.top());
        pq.pop();
    }
    // result 从小到大存储前 K 大数，逆序输出即为从大到小
    for (int i = (int)result.size() - 1; i >= 0; --i) {
        std::cout << result[i] << " ";
    }
    std::cout << std::endl;
    return 0;
}
```


### 示例四：手写堆的向下调整与堆排序 {#示例四-手写堆的向下调整与堆排序}

```cpp
#include <vector>
#include <iostream>

void siftDown(std::vector<int>& a, int n, int i) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < n && a[left] > a[largest]) largest = left;
    if (right < n && a[right] > a[largest]) largest = right;

    if (largest != i) {
        std::swap(a[i], a[largest]);
        siftDown(a, n, largest);
    }
}

void heapSort(std::vector<int>& a) {
    int n = a.size();

    // 建大顶堆：从最后一个非叶子节点开始向下调整
    for (int i = n / 2 - 1; i >= 0; --i) {
        siftDown(a, n, i);
    }

    // 依次将堆顶与末尾交换
    for (int i = n - 1; i > 0; --i) {
        std::swap(a[0], a[i]);
        siftDown(a, i, 0);
    }
}

int main() {
    std::vector<int> a = {3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5};
    heapSort(a);
    for (int x : a) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    return 0;
}
```

输出示例：
\`\`\`
1 1 2 3 3 4 5 5 5 6 9
\`\`\`


## 练习建议 {#练习建议}

1.  用 \`std::priority_queue\` 解决 TopK 类题目（如洛谷中关于前 K 大数的题）。
2.  手写一次堆的向上调整与向下调整，理解 O(log n) 的来源。
3.  用优先队列实现多路归并（如合并 K 个有序数组）。
4.  尝试用手写堆完成堆排序，并与 \`std::sort\` 对比。
5.  思考：若需要同时支持「取最大」和「取最小」，应该用什么数据结构？


## 相关链接 {#相关链接}

-   [std::priority_queue - cppreference](https://en.cppreference.com/w/cpp/container/priority_queue)
-   [ACM 队列：先进先出的线性结构与 BFS 基础](../0014-queue)
-   [堆栈：后进先出的线性结构与 DFS 基础](../0015-stack)


## 下一站 {#下一站}

堆与优先队列掌握后，建议转向二叉树与递归/DFS，或图论最短路径（Dijkstra 需优先队列）。
