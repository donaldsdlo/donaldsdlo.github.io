---
title: "在分界线上折半——二分查找"
author: ["Donald Lo"]
date: 2026-12-21
lastmod: 2026-12-21T13:29:38+08:00
tags: ["ACM", "C++", "二分查找", "lower_bound", "边界", "单调性", "循环不变式"]
draft: false
---

<div class="ox-hugo-toc toc">

<div class="heading">Table of Contents</div>

- [写在前面](#写在前面)
- [为什么二分查找总写错](#为什么二分查找总写错)
    - [区间语义不统一](#区间语义不统一)
    - [边界陷阱清单](#边界陷阱清单)
    - [循环不变式：一句不变的话](#循环不变式-一句不变的话)
- [第一套模板：闭区间 [left, right]，找一个数](#第一套模板-闭区间-left-right-找一个数)
    - [区间定义](#区间定义)
    - [循环条件](#循环条件)
    - [更新规则](#更新规则)
    - [终止与返回](#终止与返回)
    - [完整代码桩](#完整代码桩)
    - [逐步走through：在 [1, 3, 5, 7, 9, 11] 中查找 7](#逐步走through-在-1-3-5-7-9-11-中查找-7)
    - [一个细节：为什么 else if 比 else 更安全](#一个细节-为什么-else-if-比-else-更安全)
- [第二套模板：左闭右开 [left, right)，找分界线](#第二套模板-左闭右开-left-right-找分界线)
    - [为什么还要一套](#为什么还要一套)
    - [区间定义](#区间定义)
    - [循环条件](#循环条件)
    - [更新规则（以 lower_bound 为例，找第一个 ≥ x）](#更新规则-以-lower-bound-为例-找第一个-x)
    - [终止与返回](#终止与返回)
    - [完整代码桩](#完整代码桩)
    - [逐步走through：在 [2, 2, 2, 3, 3, 4] 中求 lower_bound(3)](#逐步走through-在-2-2-2-3-3-4-中求-lower-bound--3)
    - [lower_bound 与 upper_bound 的对照](#lower-bound-与-upper-bound-的对照)
    - [递归写法](#递归写法)
        - [闭区间 [left, right]，找一个数](#闭区间-left-right-找一个数)
        - [左闭右开 [left, right)，找第一个 ≥ x](#左闭右开-left-right-找第一个-x)
        - [复杂度说明](#复杂度说明)
- [核心本质：不是找数，是在单调谓词上找分界线](#核心本质-不是找数-是在单调谓词上找分界线)
    - [写二分时只问两句](#写二分时只问两句)
    - [数组不必存在：二分答案简例](#数组不必存在-二分答案简例)
- [常见变体](#常见变体)
    - [lower_bound：第一个 ≥ x](#lower-bound-第一个-x)
    - [upper_bound：第一个 &gt; x](#upper-bound-第一个-x)
    - [二分答案：没有数组的二分](#二分答案-没有数组的二分)
    - [旋转数组与山峰数组（简述）](#旋转数组与山峰数组-简述)
- [细节与防御](#细节与防御)
    - [防止整数溢出](#防止整数溢出)
    - [用 else if 而非 else](#用-else-if-而非-else)
    - [重复元素时的命中与插入](#重复元素时的命中与插入)
    - [错误对照表](#错误对照表)
- [STL 标准库](#stl-标准库)
    - [STL 使用实例](#stl-使用实例)
    - [C 风格数组示例](#c-风格数组示例)
    - [结构体排序与二分查找示例](#结构体排序与二分查找示例)
    - [注意事项](#注意事项)
    - [复杂度](#复杂度)
- [动手题](#动手题)
- [一点收尾](#一点收尾)
- [题单习题（二分查找与二分答案）](#题单习题-二分查找与二分答案)
    - [P2249 查找](#p2249-查找)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P1102 A-B 数对](#p1102-a-b-数对)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P1873 砍树](#p1873-砍树)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P1024 一元三次方程求解](#p1024-一元三次方程求解)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P1678 烦恼的高考志愿](#p1678-烦恼的高考志愿)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P2440 木材加工](#p2440-木材加工)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P2678 跳石头](#p2678-跳石头)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P3853 路标设置](#p3853-路标设置)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P1182 数列分段](#p1182-数列分段)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P1163 银行贷款](#p1163-银行贷款)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
    - [P3743 小鸟的设备](#p3743-小鸟的设备)
        - [题意](#题意)
        - [思路](#思路)
        - [代码](#代码)
- [一点收尾](#一点收尾)

</div>
<!--endtoc-->



## 写在前面 {#写在前面}

排序篇（0011）收尾时说：下一篇该把「查找」捡起来。二分查找是查找的第一站，也是最多人写错的一站。教科书把它讲成「在有序数组里找一个数」，可换个边界要求——比如「第一个大于等于 x 的位置」——很多人的代码就开始猜 `<` 还是 <kbd>&lt;=</kbd>，猜 `mid` 还是 `mid - 1`，最后陷进死循环。

排序的世界里，数据先被整齐地摆好；查找的世界里，数据已经摆好了，你要做的只是在正确的地方停下。二分查找的思想极简单：每次砍掉一半不可能包含答案的区间，直到只剩一个点。可简单的思想不代表简单的代码。边界处理是这篇要反复啃的骨头。

这篇不打算背八种模板。它沿着一条线往下走：先讲为什么会错，再统一成一套「在单调谓词上找分界点」的视角，最后落到 `lower_bound` / `upper_bound` 和二分答案。全篇代码用 C++，注释保持英文。每个模板都按同一个节奏讲：区间怎么定、循环条件为什么这么写、边界怎么收、什么时候会炸。中间会穿插具体数组走through，让你亲眼看一轮一轮是怎么收缩的。

读完这篇，你应该能做到：看到一道二分题，不先猜模板，先问自己「我的 P 是什么？它真的单调吗？」


## 为什么二分查找总写错 {#为什么二分查找总写错}


### 区间语义不统一 {#区间语义不统一}

闭区间 [left, right] 和左闭右开 [left, right) 看起来只差一个括号，却导致三处全部不同：

-   循环条件：闭区间用 <kbd>left &lt;= right</kbd>，因为 <kbd>left==right</kbd> 时区间 [left, left] 仍有一个元素，必须再比较一次；左闭右开用 `left < right`，因为 <kbd>left == right</kbd> 时区间为空，分界线已经确定。
-   中点更新：闭区间里 `nums[mid]` 已经比较过了，不是答案就要排除，所以 <kbd>right = mid - 1</kbd> 或 <kbd>left = mid + 1</kbd>；左闭右开里 `right` 本身不参与搜索，`mid` 仍可能是答案，所以 <kbd>right = mid</kbd> 而非 <kbd>right = mid - 1</kbd>。
-   终止后返回：闭区间循环结束时 `left > right`，区间为空，未找到返回 -1；左闭右开循环结束时 <kbd>left==right</kbd>，直接返回 `left` 作为分界线下标。

两套语义混在一起写，bug 就进来了。最常见的混用是：区间定义成左闭右开，循环条件却写成 &lt;=；或者区间定义成闭区间，更新时却写 <kbd>right = mid</kbd>，导致区间不收缩，程序陷进死循环。

下面这张表可以贴在显示器边上，写二分前先对号入座：

| 项目                             | 闭区间 [left, right]            | 左闭右开 [left, right)          |
|--------------------------------|------------------------------|-----------------------------|
| 初始值                           | left = 0, right = n - 1         | left = 0, right = n             |
| 循环条件                         | left &lt;= right                | left &lt; right                 |
| 中点                             | mid = left + (right - left) / 2 | mid = left + (right - left) / 2 |
| 命中                             | return mid                      | 无「命中」概念，只找分界线      |
| nums[mid] &lt; target            | left = mid + 1                  | left = mid + 1                  |
| nums[mid] &gt; target（或 &gt;= x） | right = mid - 1                 | right = mid                     |
| 终止状态                         | left &gt; right，返回 -1        | left == right，返回 left        |
| 右端含义                         | right 是最后一个可能的下标      | right 是越界哨兵，不参与搜索    |


### 边界陷阱清单 {#边界陷阱清单}

写二分查找时，下面这些陷阱比算法思想本身更容易致命：

1.  **整数溢出**。<kbd>mid = (left + right) / 2</kbd> 当 `left` 和 `right` 都很大时会溢出，应写成 `left + (right - left) / 2`。这两个表达式在数学上相等，但前者在极端输入下会产生负数下标。
2.  **else 混淆三种情况**。把 <kbd>nums[mid] == target</kbd>、<kbd>nums[mid] &lt; target</kbd>、<kbd>nums[mid] &gt; target</kbd> 压进两个分支里，等于和大于会混进同一个分支，边界就错位了。应拆成 <kbd>else if</kbd>，三种情况显式写出。
3.  **区间不收缩导致死循环**。在左闭右开区间里，若 <kbd>l = r - 1</kbd> 且 <kbd>mid = l</kbd>（因为整数除法向下取整），执行 <kbd>l = mid</kbd> 时区间大小不变，程序永远不退出。这时必须改写更新规则或换用 <kbd>mid = l + (r - l + 1) / 2</kbd> 向上取整。
4.  **重复元素时的命中与插入**。<kbd>binary_search</kbd> 命中任意一个相等元素即可返回；但 <kbd>lower_bound</kbd> 要求第一个 ≥ x，<kbd>upper_bound</kbd> 要求第一个 &gt; x，两者即使未命中也要返回合法的插入位置，调用方必须自行校验下标范围和元素值。


### 循环不变式：一句不变的话 {#循环不变式-一句不变的话}

不管用哪种区间，循环内始终保持一个断言：「如果 target 存在，它一定在当前区间里。」

初始化时区间是全数组，断言显然成立。每一轮都把一半不可能包含 target 的区间砍掉，断言依然成立。终止时区间为空或收敛到一个点，答案就在不变式的承诺里。

循环不变式不是证明工具，它是写代码时的锚。每写一行更新规则，先问自己：这行代码执行后，「如果 target 存在，它一定还在新区间里」这句话还成立吗？如果不成立，这行代码就是错的。


## 第一套模板：闭区间 [left, right]，找一个数 {#第一套模板-闭区间-left-right-找一个数}


### 区间定义 {#区间定义}

[left, right] 两端都闭，即两端下标都可能是答案。初始 <kbd>left = 0</kbd>，<kbd>right = n - 1</kbd>。这个定义最直观：左右两端都在搜索范围内，不存在越界的哨兵。


### 循环条件 {#循环条件}

<kbd>while (left &lt;= right)</kbd>。<kbd>left==right</kbd> 时区间 [left, left] 仍有一个元素，必须再比较一次，不能提前退出。


### 更新规则 {#更新规则}

拿 <kbd>nums[mid]</kbd> 和 <kbd>target</kbd> 比较，只有三种情况：

-   <kbd>nums[mid] == target</kbd>：正好撞上，返回 <kbd>mid</kbd>。
-   <kbd>nums[mid] &lt; target</kbd>：因为数组升序，<kbd>mid</kbd> 及其左侧所有元素都小于 target，target 只可能在右侧，令 <kbd>left = mid + 1</kbd>。
-   <kbd>nums[mid] &gt; target</kbd>：<kbd>mid</kbd> 及其右侧所有元素都大于 target，target 只可能在左侧，令 <kbd>right = mid - 1</kbd>。

注意用 <kbd>else if</kbd> 把三种情况分开，不要让 <kbd>else</kbd> 捕捉掉「等于」或「大于」。


### 终止与返回 {#终止与返回}

循环结束时 <kbd>left &gt; right</kbd>，区间为空，说明 target 不存在，返回 -1。


### 完整代码桩 {#完整代码桩}

```cpp
#include <vector>
using std::vector;

// 在有序数组 nums 中查找 target，存在返回下标，不存在返回 -1
// 区间语义：闭区间 [left, right]
int binary_search(const vector<int>& nums, int target) {
    int left = 0, right = static_cast<int>(nums.size()) - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;  // 防止 (left + right) 溢出
        if (nums[mid] == target) {
            return mid;
        } else if (nums[mid] < target) {
            left = mid + 1;
        } else {
            right = mid - 1;
        }
    }
    return -1;
}
```


### 逐步走through：在 [1, 3, 5, 7, 9, 11] 中查找 7 {#逐步走through-在-1-3-5-7-9-11-中查找-7}

下标：0  1  2  3  4  5
数值：1  3  5  7  9  11

初始：<kbd>left = 0, right = 5</kbd>

-   第 1 轮：<kbd>mid = 0 + (5 - 0) / 2 = 2，nums[2] = 5 &lt; 7</kbd>，去右侧，<kbd>left = 3</kbd>。区间变为 [3, 5]。
-   第 2 轮：<kbd>mid = 3 + (5 - 3) / 2 = 4，nums[4] = 9 &gt; 7</kbd>，去左侧，<kbd>right = 3</kbd>。区间变为 [3, 3]。
-   第 3 轮：<kbd>mid = 3 + (3 - 3) / 2 = 3，nums[3] = 7 == 7</kbd>，返回 3。

再看查找 6（不存在）：

-   第 1 轮：<kbd>mid = 2，nums[2] = 5 &lt; 6</kbd>，<kbd>left  = 3</kbd>。区间 [3, 5]。
-   第 2 轮：<kbd>mid = 4，nums[4] = 9 &gt; 6</kbd>，<kbd>right = 3</kbd>。区间 [3, 3]。
-   第 3 轮：<kbd>mid = 3，nums[3] = 7 &gt; 6</kbd>，<kbd>right = 2</kbd>。区间 [3, 2]，left &gt; right，循环结束，返回 -1。

区间收缩过程可以画成这样：

{{< figure src="/images/acm/0012-binary-search/closed-interval-shrink.svg" caption="<span class=\"figure-number\">Figure 1: </span>闭区间 [0, 5] 查找 7 的区间收缩过程" width="90%" >}}


### 一个细节：为什么 else if 比 else 更安全 {#一个细节-为什么-else-if-比-else-更安全}

如果把代码写成：

```cpp
if (nums[mid] == target) return mid;
else if (nums[mid] < target) left = mid + 1;
else right = mid - 1;
```

那么 `else` 分支同时承担了「大于」和「等于但未返回」的情况——但实际上等于已经在第一个分支返回了，所以这里的 `else` 只剩下「大于」。这看起来无害，可一旦你修改代码，把第一个分支改成不直接返回而是记录下标继续查找，`else` 就会把「等于」错误地归入「大于」分支，边界就乱了。显式写出 `else if (nums[mid] > target)`，哪怕代码稍长，也能避免这类维护陷阱。


## 第二套模板：左闭右开 [left, right)，找分界线 {#第二套模板-左闭右开-left-right-找分界线}


### 为什么还要一套 {#为什么还要一套}

闭区间找「一个数」很直观，但面对「第一个 ≥ x」或插入位置时，闭区间的 -1 返回和 `mid ± 1` 更新会让边界处理变得繁琐。左闭右开区间 [left, right) 天然适合 `lower_bound` 风格：`right` 是越界的哨兵，表示「全都比 x 小，答案可能在 n」。它把「找不到」和「找到第一个 ≥ x」统一成同一个返回值 `left`，无需特判 -1。


### 区间定义 {#区间定义}

[left, right) 左闭右开，<kbd>left</kbd> 参与搜索，<kbd>right</kbd> 不参与。初始 <kbd>left = 0</kbd>，<kbd>right = n</kbd>。<kbd>right = n</kbd> 意味着如果所有元素都小于 x，分界线就落在 n，即数组越界一位，表示「插入到末尾」。


### 循环条件 {#循环条件}

<kbd>while (left &lt; right)</kbd>。<kbd>left == right</kbd> 时区间为空，分界线已确定，即为 <kbd>left</kbd>。此时不需要再比较，因为 <kbd>left</kbd> 指向的就是第一个 ≥ x 的位置（或 n）。


### 更新规则（以 lower_bound 为例，找第一个 ≥ x） {#更新规则-以-lower-bound-为例-找第一个-x}

-   <kbd>nums[mid] &lt; x</kbd>：mid 在左段，分界线在 mid 右边，令 <kbd>left = mid + 1</kbd>。
-   <kbd>nums[mid] &gt;= x</kbd>：mid 本身可能是第一个 ≥ x，保留它，令 <kbd>right = mid</kbd>。

注意 <kbd>right ~ mid</kbd> 而非 <kbd>right = mid - 1</kbd>，因为 mid 本身仍在候选范围内。


### 终止与返回 {#终止与返回}

<kbd>left==right</kbd>，返回 <kbd>left</kbd>。若所有元素都 &lt; x，返回 <kbd>n</kbd>；否则返回第一个 ≥ x 的下标。调用方可检查 <kbd>left &lt; n &amp;&amp; nums[left] == x</kbd> 来判断是否真正命中。


### 完整代码桩 {#完整代码桩}

```cpp
#include <vector>
using std::vector;

// 返回第一个 >= x 的下标；若所有元素都小于 x，返回 nums.size()
// 区间语义：左闭右开 [left, right)
int lower_bound(const vector<int>& nums, int x) {
    int left = 0, right = static_cast<int>(nums.size());
    while (left < right) {
        int mid = left + (right - left) / 2;
        if (nums[mid] < x) {
            left = mid + 1;
        } else {
            right = mid;
        }
    }
    return left;
}

// 返回第一个 > x 的下标；若所有元素都小于等于 x，返回 nums.size()
int upper_bound(const vector<int>& nums, int x) {
    int left = 0, right = static_cast<int>(nums.size());
    while (left < right) {
        int mid = left + (right - left) / 2;
        if (nums[mid] <= x) {
            left = mid + 1;
        } else {
            right = mid;
        }
    }
    return left;
}
```


### 逐步走through：在 [2, 2, 2, 3, 3, 4] 中求 lower_bound(3) {#逐步走through-在-2-2-2-3-3-4-中求-lower-bound--3}

下标：0  1  2  3  4  5
数值：2  2  2  3  3  4

初始：<kbd>left = 0, right = 6</kbd>

-   第 1 轮：<kbd>mid = 3，nums[3] = 3 &gt;= 3</kbd>，<kbd>right = 3</kbd>。区间 [0, 3)。
-   第 2 轮：<kbd>mid = 1，nums[1] = 2 &lt; 3</kbd>， <kbd>left =  2</kbd>。区间 [2, 3)。
-   第 3 轮：<kbd>mid = 2，nums[2] = 2 &lt; 3</kbd>， <kbd>left =  3</kbd>。区间 [3, 3)，<kbd>left == right</kbd>，返回 3。

再求 upper_bound(3)：

-   第 1 轮：<kbd>mid = 3，nums[3] = 3 &lt;= 3</kbd>，left = 4。区间 [4, 6)。
-   第 2 轮：<kbd>mid = 5，nums[5] = 4 &gt; 3</kbd>，right = 5。区间 [4, 5)。
-   第 3 轮：<kbd>mid = 4，nums[4] = 3 &lt;= 3</kbd>，left = 5。区间 [5, 5)，返回 5。

最后一个 ≤ 3 的下标是 <kbd>upper_bound(3) - 1 = 4</kbd>，即数值 3 的最后一个出现位置。第一个 &gt; 3 的下标是 5，数值 4。

{{< figure src="/images/acm/0012-binary-search/left-open-interval-shrink.svg" caption="<span class=\"figure-number\">Figure 2: </span>左闭右开 [0, 6) 求 lower_bound(3) 的区间收缩过程" width="90%" >}}


### lower_bound 与 upper_bound 的对照 {#lower-bound-与-upper-bound-的对照}

两者只差一个比较符号：

| 函数        | 含义       | 条件                                                         | 返回范围 |
|-----------|----------|------------------------------------------------------------|------|
| lower_bound | 第一个 ≥ x | <kbd>nums[mid] &lt; x → left = mid + 1</kbd>，否则 right = mid | [0, n] |
| upper_bound | 第一个 &gt; x | <kbd>nums[mid] &lt;= x → left = mid + 1</kbd>，否则 right = mid | [0, n] |

最后一个 ≤ x 的下标是 `upper_bound(x) - 1`；第一个 &gt; x 的下标即 `upper_bound(x)`。这两个函数即使未命中，也返回合法的插入位置，因此配合 `std::sort` 后的有序数组，可以直接用于区间统计、重复元素计数等场景。


### 递归写法 {#递归写法}

闭区间和左闭右开两种模板都可以用递归实现，基准情况是区间为空。递归版本更贴近「分治」的直觉，但每层递归都会消耗栈空间，比赛中通常优先迭代。


#### 闭区间 [left, right]，找一个数 {#闭区间-left-right-找一个数}

```cpp
#include <vector>
using std::vector;

// 在有序数组 nums 中查找 target，存在返回下标，不存在返回 -1
// 区间语义：闭区间 [left, right]
int binary_search_recursive(const vector<int>& nums, int target,
                            int left, int right) {
    if (left > right) return -1;                    // 基准情况：区间为空
    int mid = left + (right - left) / 2;            // 防溢出
    if (nums[mid] == target) return mid;            // 找到
    else if (nums[mid] < target)                    // 去右半段
        return binary_search_recursive(nums, target, mid + 1, right);
    else                                            // 去左半段
        return binary_search_recursive(nums, target, left, mid - 1);
}
// 调用：binary_search_recursive(nums, target, 0, n - 1)
```


#### 左闭右开 [left, right)，找第一个 ≥ x {#左闭右开-left-right-找第一个-x}

```cpp
#include <vector>
using std::vector;

// 返回第一个 >= x 的下标；若所有元素都小于 x，返回 nums.size()
// 区间语义：左闭右开 [left, right)
int lower_bound_recursive(const vector<int>& nums, int x,
                          int left, int right) {
    if (left == right) return left;                 // 基准情况：区间为空，返回分界线
    int mid = left + (right - left) / 2;
    if (nums[mid] < x) return lower_bound_recursive(nums, x, mid + 1, right);
    else return lower_bound_recursive(nums, x, left, mid);
}
// 调用：lower_bound_recursive(nums, x, 0, n)
```


#### 复杂度说明 {#复杂度说明}

递归版本的时间复杂度仍为 O(log n)，空间复杂度为 O(log n) 栈空间（递归深度）。对于 n = 10⁶ 约 20 层递归，栈溢出风险很小；但若区间极大或栈受限，迭代写法（O(1) 空间）更稳妥。


## 核心本质：不是找数，是在单调谓词上找分界线 {#核心本质-不是找数-是在单调谓词上找分界线}

把二分查找窄化为「在有序数组里找 target」太窄了。那只是谓词 <kbd>P(i) = (nums[i] &gt;= target)</kbd> 的一个特例。

更广义的视角：在区间 [lo, hi) 上有一个单调布尔谓词 `P`，存在一个分界点，分界点之前全假、之后全真。用 O(log n) 次求值找到第一个使 `P` 为真的下标。

数组不必存在，答案不必是下标。二分答案、二分查找的变体，都没有「排好序的目标值」，但各自构造出了单调谓词。


### 写二分时只问两句 {#写二分时只问两句}

1.  我的 P 是什么？
2.  它真的单调吗？

证不出单调性，就不要硬套二分。

单调性是二分查找的前提。如果谓词在区间里乱跳（比如无序数组里直接二分找 target），任何一半都可能藏着答案，砍掉一半就是砍掉答案本身。只有在能证明「满足条件的元素形成一个后缀（或前缀）」时，二分才成立。


### 数组不必存在：二分答案简例 {#数组不必存在-二分答案简例}

假设有一根长度为 L 的木棒，要切成 k+1 段，求最长一段的最小可能长度。答案本身具有单调性：允许的最长长度越大，越容易切完；允许的最长长度越小，越可能切不完。于是对「最长长度」这个答案二分，用 `check(mid)` 判断「以 mid 为上限，能否切成 k+1 段」，再收缩答案区间。这里没有数组，只有对答案值的单调可行性判断。


## 常见变体 {#常见变体}


### lower_bound：第一个 ≥ x {#lower-bound-第一个-x}

见上一节。返回下标范围 [0, n]，调用方需检查 <kbd>left &lt; n &amp;&amp; nums[left] == x</kbd> 来判断是否真正命中。


### upper_bound：第一个 &gt; x {#upper-bound-第一个-x}

与 lower_bound 近似，判断改成 <kbd>nums[mid] &gt; x</kbd> 时 <kbd>right = mid</kbd>，否则 <kbd>left = mid + 1</kbd>。返回第一个严格大于 x 的下标；最后一个 ≤ x 的下标是 <kbd>upper_bound(x) - 1</kbd>。


### 二分答案：没有数组的二分 {#二分答案-没有数组的二分}

当「可行性」单调时，答案本身可以二分。例如「把书分给 k 个人，每人最多读多少页才能最小化最大页数」：页数多了总能分完，页数少了可能分不完。对「页数」这个答案二分，用 <kbd>check(mid)</kbd> 判断可行性，再收缩答案区间。


### 旋转数组与山峰数组（简述） {#旋转数组与山峰数组-简述}

有序数组旋转后，局部仍有单调性，可在其中一侧判断 target 落在哪一段。山峰数组先增后减，可二分找峰值。两者都属于「构造单调谓词」的变体，不在这里展开细节。


## 细节与防御 {#细节与防御}


### 防止整数溢出 {#防止整数溢出}

永远用 <kbd>left + (right - left) / 2</kbd>，不要用 <kbd>(left + right) / 2</kbd>。前两者在数学上相等，但后者在 <kbd>left</kbd> 和 <kbd>right</kbd> 都接近 INT_MAX 时会溢出，导致 <kbd>mid</kbd> 为负数，下标越界。


### 用 else if 而非 else {#用-else-if-而非-else}

把「等于 / 小于 / 大于」三种情况显式写出，避免把「大于」和「等于」混进同一个分支导致边界错位。前文已举例说明。


### 重复元素时的命中与插入 {#重复元素时的命中与插入}

<kbd>binary_search</kbd> 命中任意一个即可返回；`lower_bound` / `upper_bound` 即使未命中，也返回合法的插入位置，调用方必须自行校验下标范围和元素值。不要假设返回的下标一定指向等于 x 的元素。


### 错误对照表 {#错误对照表}

| 错误写法                                 | 后果       | 正确写法                                  |
|--------------------------------------|----------|---------------------------------------|
| mid = (left + right) / 2                 | 大数相加溢出 | left + (right - left) / 2                 |
| while (left &lt;= right) 配 [left, right) | 多比较一次，可能越界 | while (left &lt; right)                   |
| right = mid - 1 配 [left, right)         | 可能排除正确答案 | right = mid                               |
| else 代替 else if (nums[mid] &gt; target) | 等于被误归入大于分支 | 显式三分支                                |
| 直接返回 lower_bound 结果                | 未命中时下标可能越界 | 检查 left &lt; n &amp;&amp; nums[left] == x |


## STL 标准库 {#stl-标准库}

-   std::binary_search：只判断是否存在，返回 bool。
-   std::lower_bound：第一个 ≥ x，返回迭代器。
-   std::upper_bound：第一个 &gt; x，返回迭代器。
-   std::equal_range：返回 [lower_bound, upper_bound) 的迭代器对。

工作里直接用标准库；面试或比赛手写时，用上面两套模板推导即可。标准库的实现和上述左闭右开模板在逻辑上一致，理解了手写版，读标准库源码时也能看懂「递归深度超限切堆排」那段 introsort 与二分查找的交界。


### STL 使用实例 {#stl-使用实例}

```cpp
#include <algorithm>
#include <iostream>
#include <vector>
using std::vector;
using std::cout;
using std::endl;

int main() {
    vector<int> nums = {1, 2, 2, 2, 3, 3, 4};
    int target = 2;

    // 1. binary_search：只判断是否存在
    if (std::binary_search(nums.begin(), nums.end(), target)) {
        cout << target << " 存在于数组中" << endl;
    } else {
        cout << target << " 不存在于数组中" << endl;
    }

    // 2. lower_bound：第一个 >= target
    auto lb = std::lower_bound(nums.begin(), nums.end(), target);
    cout << "lower_bound 下标: " << (lb - nums.begin()) << endl;

    // 3. upper_bound：第一个 > target
    auto ub = std::upper_bound(nums.begin(), nums.end(), target);
    cout << "upper_bound 下标: " << (ub - nums.begin()) << endl;

    // 4. 计算 target 出现的次数：upper_bound - lower_bound
    cout << target << " 出现次数: " << (ub - lb) << endl;

    // 5. equal_range：一次性得到 [lb, ub)
    auto range = std::equal_range(nums.begin(), nums.end(), target);
    cout << "equal_range: [" << (range.first - nums.begin()) << ", "
         << (range.second - nums.begin()) << ")" << endl;

    // 6. 插入位置：保持有序插入
    int x = 3;
    auto insert_pos = std::lower_bound(nums.begin(), nums.end(), x);
    nums.insert(insert_pos, x);
    cout << "插入 " << x << " 后，lower_bound(3) 下标: "
         << (std::lower_bound(nums.begin(), nums.end(), 3) - nums.begin()) << endl;

    return 0;
}
```


### C 风格数组示例 {#c-风格数组示例}

标准库算法对原生数组同样适用，只需传入指针而非迭代器：

```cpp
#include <algorithm>
#include <iostream>
using std::cout;
using std::endl;

int main() {
    int arr[] = {1, 2, 2, 2, 3, 3, 4};
    int n = sizeof(arr) / sizeof(arr[0]);
    int target = 2;

    // binary_search：判断是否存在
    bool exists = std::binary_search(arr, arr + n, target);
    cout << target << (exists ? " 存在" : " 不存在") << endl;

    // lower_bound：第一个 >= target，返回指针，减去 arr 得下标
    int* lb = std::lower_bound(arr, arr + n, target);
    cout << "lower_bound 下标: " << (lb - arr) << endl;

    // upper_bound：第一个 > target
    int* ub = std::upper_bound(arr, arr + n, target);
    cout << "upper_bound 下标: " << (ub - arr) << endl;

    // 重复元素次数
    cout << target << " 出现次数: " << (ub - lb) << endl;

    return 0;
}
```


### 结构体排序与二分查找示例 {#结构体排序与二分查找示例}

对结构体数组排序后，可按某个字段二分查找。需自定义比较器，使排序顺序与查找谓词一致：

```cpp
#include <algorithm>
#include <iostream>
#include <vector>
#include <string>
using std::vector;
using std::string;
using std::cout;
using std::endl;

struct Student {
    string name;
    int score;
};

// 按 score 升序排序，分数相同按 name 字典序
bool cmp(const Student& a, const Student& b) {
    if (a.score != b.score) return a.score < b.score;
    return a.name < b.name;
}

// 查找第一个 score >= target 的学生
int lower_bound_score(const vector<Student>& students, int target) {
    int left = 0, right = (int)students.size();
    while (left < right) {
        int mid = left + (right - left) / 2;
        if (students[mid].score < target) left = mid + 1;
        else right = mid;
    }
    return left;
}

int main() {
    vector<Student> students = {
        {"Alice", 85}, {"Bob", 92}, {"Charlie", 78},
        {"David", 85}, {"Eve", 90}
    };

    // 排序：按 score 升序
    std::sort(students.begin(), students.end(), cmp);

    // 手写 lower_bound：第一个 score >= 85
    int idx = lower_bound_score(students, 85);
    if (idx < (int)students.size() && students[idx].score == 85) {
        cout << "第一个 score>=85 的学生: " << students[idx].name
             << ", 分数: " << students[idx].score << endl;
    } else {
        cout << "未找到 score>=85 的学生" << endl;
    }

    // std::lower_bound 配合自定义比较器
    Student dummy{"", 85};
    auto it = std::lower_bound(students.begin(), students.end(), dummy,
                               [](const Student& s, const Student& d) {
                                   return s.score < d.score;
                               });
    if (it != students.end() && it->score == 85) {
        cout << "std::lower_bound 找到: " << it->name
             << ", 分数: " << it->score << endl;
    }

    return 0;
}
```


### 注意事项 {#注意事项}

-   标准库函数要求范围已经有序（升序），否则行为未定义。
-   lower_bound / upper_bound 返回的是迭代器，需减去 `begin()` 才得到下标。
-   即使未命中，lower_bound / upper_bound 也返回合法的插入位置，调用方需自行校验 `it !` nums.end() &amp;&amp; \*it `= target` 来判断是否真正命中。
-   计算重复元素次数时，直接用 `upper_bound - lower_bound`，无需遍历数组。


### 复杂度 {#复杂度}

时间复杂度：每轮区间长度减半，最多 O(log n) 轮，每轮 O(1) 操作，总计 O(log n)。
空间复杂度：迭代写法 O(1)；递归写法 O(log n) 栈空间，比赛中优先迭代。


## 动手题 {#动手题}

1.  **边界辨析**：对数组 [2, 2, 2, 3, 3, 4] 分别运行 lower_bound(2) 和 upper_bound(2)，写出返回下标，并解释两者差一个位置的原因来自哪一条更新规则。
2.  **死循环复现**：写一个故意错误的左闭右开模板，令 `right = mid - 1` 而保持 while (left &lt; right)，输入 [1, 3] 查找 2，观察是否死循环，再改成 `right = mid` 修复。
3.  **二分答案**：给定一根长度为 L 的木棒和 k 次切割，求将木棒切成 k+1 段后，最长一段的最小可能长度。写出 check(mid) 的谓词，并说明它为什么单调。
4.  **STL 对照**：用 std::lower_bound 和手写 lower_bound 对同一组含重复元素的数组进行比对，确认返回迭代器与下标的一一对应。
5.  **旋转数组**：在旋转排序数组 [4, 5, 6, 7, 0, 1, 2] 中查找 0，说明如何在两段局部有序的区间里判断 target 落在哪一侧。
6.  **重复元素计数**：给定有序数组 [1, 2, 2, 2, 3, 3, 4] 和目标值 2，用 lower_bound 和 upper_bound 计算 2 出现的次数，不要遍历数组。


## 一点收尾 {#一点收尾}

二分查找是学算法的第二个收费站，紧跟排序之后。它不难在「每次砍掉一半」，难在「区间怎么定、边界怎么收、谓词是否单调」。把这三个问题想透，后面学的二分答案、分治、甚至搜索剪枝，都会有共同的底层：在单调性里找分界线。

排序篇收尾时说：带着这几个问题去学后面的查找、图论、动态规划，路子是通的。这篇就是查找的第一站，下一站可以是 DFS/BFS，也可以是图论基础。无论走哪条，二分查找里养成的「先定区间，再问单调」的习惯，都会一直跟着你。


## 题单习题（二分查找与二分答案） {#题单习题-二分查找与二分答案}

下面是配套习题，按难度从易到难排列。每题都给出题意、核心思路和可直接提交的 C++ 代码。


### P2249 查找 {#p2249-查找}


#### 题意 {#题意}

给定一个单调不减的整数数组，进行若干次询问，每次给出一个整数，要求输出该整数在数组中第一次出现的下标（从 1 开始编号），如果不存在则输出 -1。


#### 思路 {#思路}

数组有序，直接用 lower_bound 找第一个 &gt;= 目标值的位置。如果该位置上的值等于目标值，则返回下标；否则返回 -1。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;

const int MAXN = 1000005;
int a[MAXN];

int main() {
    int n, m;
    scanf("%d %d", &n, &m);
    for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
    while (m--) {
        int q;
        scanf("%d", &q);
        int* p = lower_bound(a + 1, a + n + 1, q);
        if (p != a + n + 1 && *p == q) {
            printf("%d ", (int)(p - a));
        } else {
            printf("-1 ");
        }
    }
    printf("\n");
    return 0;
}
```


### P1102 A-B 数对 {#p1102-a-b-数对}


#### 题意 {#题意}

给定 n 个整数和一个整数 C，求有多少个数对 (A, B) 满足 A - B = C。


#### 思路 {#思路}

将等式变形为 A = B + C。对数组排序后，对每个元素 B，用二分查找统计 B + C 出现的次数，累加即可。也可用 upper_bound - lower_bound 计算重复元素个数。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;

const int MAXN = 2000005;
int a[MAXN];

int main() {
    int n, c;
    scanf("%d %d", &n, &c);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    sort(a, a + n);
    long long ans = 0;
    for (int i = 0; i < n; i++) {
        int target = a[i] + c;
        int* lb = lower_bound(a, a + n, target);
        int* ub = upper_bound(a, a + n, target);
        ans += (ub - lb);
    }
    printf("%lld\n", ans);
    return 0;
}
```


### P1873 砍树 {#p1873-砍树}


#### 题意 {#题意}

给定 n 棵树的高度，想要砍下至少 m 单位木材。可以选一个高度 H，所有高度大于 H 的树都被砍到 H，砍下的部分作为木材。求最大的 H，使得砍下的木材总量 &gt;= m。


#### 思路 {#思路}

对答案 H 二分。check(mid) 计算所有树高大于 mid 的部分之和，若 &gt;= m 说明 mid 可行，尝试更大的 H；否则尝试更小的 H。答案具有单调性：H 越大，砍下的木材越少。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;

const int MAXN = 1000005;
int a[MAXN];

long long check(int mid, int n) {
    long long sum = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] > mid) sum += a[i] - mid;
    }
    return sum;
}

int main() {
    int n;
    long long m;
    scanf("%d %lld", &n, &m);
    int maxh = 0;
    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
        if (a[i] > maxh) maxh = a[i];
    }
    int l = 0, r = maxh, ans = 0;
    while (l <= r) {
        int mid = l + (r - l) / 2;
        if (check(mid, n) >= m) {
            ans = mid;
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }
    printf("%d\n", ans);
    return 0;
}
```


### P1024 一元三次方程求解 {#p1024-一元三次方程求解}


#### 题意 {#题意}

给定一元三次方程 f(x) = ax³ + bx² + cx + d，已知方程在 [0, 100] 范围内有且仅有一个实数根，且相邻两根之差 &gt;= 1。求这个根，精确到小数点后两位。


#### 思路 {#思路}

实数域二分。由于 f(x) 在 [0, 100] 单调（或通过检查端点符号确定），每次取 mid，若 f(mid) 与 f(0) 异号，说明根在 [0, mid]；否则在 [mid, 100]。二分直到区间长度足够小，输出 mid 保留两位小数。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <cmath>
using namespace std;

double a, b, c, d;

double f(double x) {
    return a * x * x * x + b * x * x + c * x + d;
}

int main() {
    scanf("%lf %lf %lf %lf", &a, &b, &c, &d);
    double l = 0.0, r = 100.0;
    while (r - l > 0.001) {
        double mid = (l + r) / 2;
        if (f(mid) * f(0.0) <= 0) {
            r = mid;
        } else {
            l = mid;
        }
    }
    printf("%.2f\n", l);
    return 0;
}
```


### P1678 烦恼的高考志愿 {#p1678-烦恼的高考志愿}


#### 题意 {#题意}

给定 n 名同学的成绩（已排序），有 m 个查询，每次给出两个分数 L 和 R，要求找出成绩在 [L, R] 范围内的同学人数。


#### 思路 {#思路}

对每个查询，用 lower_bound 找第一个 &gt;= L 的位置，用 upper_bound 找第一个 &gt; R 的位置，两者相减即为在范围内的人数。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;

const int MAXN = 100005;
int a[MAXN];

int main() {
    int n, m;
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    sort(a, a + n);
    while (m--) {
        int L, R;
        scanf("%d %d", &L, &R);
        int* lb = lower_bound(a, a + n, L);
        int* ub = upper_bound(a, a + n, R);
        printf("%d\n", (int)(ub - lb));
    }
    return 0;
}
```


### P2440 木材加工 {#p2440-木材加工}


#### 题意 {#题意}

给定 n 根木头的长度，想要切出至少 k 段长度相同的木头。求每段木头的最大可能长度。


#### 思路 {#思路}

对每段长度 x 二分。check(x) 计算所有木头按长度 x 切分后的总段数，若 &gt;= k 说明 x 可行，尝试更大的 x。答案具有单调性：x 越大，能切出的段数越少。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;

const int MAXN = 100005;
int a[MAXN];

long long check(int x, int n) {
    long long cnt = 0;
    for (int i = 0; i < n; i++) cnt += a[i] / x;
    return cnt;
}

int main() {
    int n, k;
    scanf("%d %d", &n, &k);
    int maxl = 0;
    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
        if (a[i] > maxl) maxl = a[i];
    }
    int l = 1, r = maxl, ans = 0;
    while (l <= r) {
        int mid = l + (r - l) / 2;
        if (check(mid, n) >= k) {
            ans = mid;
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }
    printf("%d\n", ans);
    return 0;
}
```


### P2678 跳石头 {#p2678-跳石头}


#### 题意 {#题意}

河里有 n 块石头，起点和终点各有一块。可以移除最多 m 块石头（不包括起点和终点），求移除后相邻石头间最小距离的最大可能值。


#### 思路 {#思路}

对答案（最小距离）二分。check(mid) 贪心遍历：只要两块保留石头间距离 &lt; mid，就移除中间石头；统计移除数量，若 &lt;= m 说明 mid 可行。答案具有单调性：最小距离要求越高，需要移除的石头越多。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;

const int MAXN = 50005;
int a[MAXN];

bool check(int mid, int L, int n, int m) {
    int removed = 0, prev = 0;
    for (int i = 1; i <= n; i++) {
        if (a[i] - prev < mid) {
            removed++;
        } else {
            prev = a[i];
        }
    }
    if (L - prev < mid) removed++;
    return removed <= m;
}

int main() {
    int L, n, m;
    scanf("%d %d %d", &L, &n, &m);
    for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
    sort(a + 1, a + n + 1);
    int l = 0, r = L, ans = 0;
    while (l <= r) {
        int mid = l + (r - l) / 2;
        if (check(mid, L, n, m)) {
            ans = mid;
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }
    printf("%d\n", ans);
    return 0;
}
```


### P3853 路标设置 {#p3853-路标设置}


#### 题意 {#题意}

高速公路上有 n 个路标（除起点和终点外），可以移除最多 m 个。求移除后相邻路标间最大距离的最小可能值。


#### 思路 {#思路}

对答案（最大间距）二分。check(mid) 贪心保留：只要当前保留路标到下一个路标的距离 &lt;= mid，就保留；否则移除。统计移除数量，若 &lt;= m 说明 mid 可行。答案具有单调性：允许的最大间距越小，需要移除的路标越多。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;

const int MAXN = 50005;
int a[MAXN];

bool check(int mid, int L, int n, int m) {
    int removed = 0, prev = 0;
    for (int i = 1; i <= n; i++) {
        if (a[i] - prev > mid) {
            removed++;
        } else {
            prev = a[i];
        }
    }
    if (L - prev > mid) removed++;
    return removed <= m;
}

int main() {
    int L, n, m;
    scanf("%d %d %d", &L, &n, &m);
    for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
    sort(a + 1, a + n + 1);
    int l = 0, r = L, ans = L;
    while (l <= r) {
        int mid = l + (r - l) / 2;
        if (check(mid, L, n, m)) {
            ans = mid;
            r = mid - 1;
        } else {
            l = mid + 1;
        }
    }
    printf("%d\n", ans);
    return 0;
}
```


### P1182 数列分段 {#p1182-数列分段}


#### 题意 {#题意}

给定 n 个正整数，将它们分成 m 段连续子段，求所有段中最大段和的最小可能值。


#### 思路 {#思路}

对答案（最大段和）二分。check(mid) 贪心分段：尽可能让每段和不超过 mid，统计需要的段数，若 &lt;= m 说明 mid 可行。答案具有单调性：允许的最大段和越小，需要的段数越多。


#### 代码 {#代码}

```cpp
#include <cstdio>
using namespace std;

const int MAXN = 100005;
int a[MAXN];

bool check(long long mid, int n, int m) {
    int cnt = 1;
    long long sum = 0;
    for (int i = 0; i < n; i++) {
        if (sum + a[i] > mid) {
            cnt++;
            sum = a[i];
        } else {
            sum += a[i];
        }
    }
    return cnt <= m;
}

int main() {
    int n, m;
    scanf("%d %d", &n, &m);
    long long sum = 0, maxv = 0;
    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
        sum += a[i];
        if (a[i] > maxv) maxv = a[i];
    }
    long long l = maxv, r = sum, ans = sum;
    while (l <= r) {
        long long mid = l + (r - l) / 2;
        if (check(mid, n, m)) {
            ans = mid;
            r = mid - 1;
        } else {
            l = mid + 1;
        }
    }
    printf("%lld\n", ans);
    return 0;
}
```


### P1163 银行贷款 {#p1163-银行贷款}


#### 题意 {#题意}

给定 n 个项目的收益，需要选出至少 F 个连续项目，使得选出项目的平均收益最大。输出最大平均收益，保留整数（乘以 1000 后取整）。


#### 思路 {#思路}

对答案（平均收益）实数二分。check(mid) 将每个收益减去 mid，求长度 &gt;= F 的连续子段最大和是否 &gt;= 0。若存在，说明平均收益 &gt;= mid 可行。用前缀和和维护前 F 个位置的最小前缀和，可在 O(n) 内完成检查。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;

const int MAXN = 100005;
int a[MAXN];
double prefix[MAXN];

bool check(double mid, int n, int f) {
    for (int i = 1; i <= n; i++) {
        prefix[i] = prefix[i - 1] + a[i] - mid;
    }
    double min_prefix = 0;
    for (int i = f; i <= n; i++) {
        if (prefix[i] - min_prefix >= 0) return true;
        min_prefix = min(min_prefix, prefix[i - f + 1]);
    }
    return false;
}

int main() {
    int n, f;
    scanf("%d %d", &n, &f);
    for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
    double l = 0, r = 10000, ans = 0;
    while (r - l > 1e-4) {
        double mid = (l + r) / 2;
        if (check(mid, n, f)) {
            ans = mid;
            l = mid;
        } else {
            r = mid;
        }
    }
    printf("%d\n", (int)(ans * 1000));
    return 0;
}
```


### P3743 小鸟的设备 {#p3743-小鸟的设备}


#### 题意 {#题意}

n 个设备，第 i 个设备每秒消耗 a_i 能量，初始存有 b_i 能量。一个充电宝每秒可提供 p 能量，可在任意设备间切换。求所有设备能一起使用的最长时间，若可无限使用则输出 -1。


#### 思路 {#思路}

对使用时间 t 实数二分。check(t) 计算所有设备在 t 秒内的能量缺口总和（max(0, a_i \* t - b_i)），若缺口总和 &lt;= p \* t 说明 t 秒可行。特判：若所有设备总消耗速度 &lt;= p，则可无限使用，输出 -1。


#### 代码 {#代码}

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;

const int MAXN = 100005;
int a[MAXN], b[MAXN];

bool check(double t, int n, double p) {
    double need = 0;
    for (int i = 0; i < n; i++) {
        double consume = a[i] * t;
        if (consume > b[i]) need += consume - b[i];
    }
    return need <= p * t;
}

int main() {
    int n;
    double p;
    scanf("%d %lf", &n, &p);
    long long total_consume = 0;
    for (int i = 0; i < n; i++) {
        scanf("%d %d", &a[i], &b[i]);
        total_consume += a[i];
    }
    if ((double)total_consume <= p) {
        printf("-1\n");
        return 0;
    }
    double l = 0, r = 1e10;
    while (r - l > 1e-6) {
        double mid = (l + r) / 2;
        if (check(mid, n, p)) {
            l = mid;
        } else {
            r = mid;
        }
    }
    printf("%.6f\n", l);
    return 0;
}
```


## 一点收尾 {#一点收尾}

排序篇收尾时说：带着这几个问题去学后面的查找、图论、动态规划，路子是通的。这篇就是查找的第一站，下一站可以是 DFS/BFS，也可以是图论基础。无论走哪条，二分查找里养成的「先定区间，再问单调」的习惯，都会一直跟着你。
