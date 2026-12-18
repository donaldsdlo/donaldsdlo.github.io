# ACM C++ 函数篇——素材来源清单

> 用途：0007《赛场方言》写作前收集的参考文章。只取事实与思路，不取句子——成文不许露出这些文章的影子。知乎 54 篇 + 站外 5 篇，共 59 篇。

## 知乎（54 篇）

### STL 与容器（12）
1. [信息学竞赛重难点|STL入门(一)：vector 存数据，sort 定顺序](https://zhuanlan.zhihu.com/p/2113707413463359778) —— STL=容器+算法；vector/sort/结构体多关键字排序
2. [STL入门(二)：set 自动去重，map 按名字查](https://zhuanlan.zhihu.com/p/2114767798773798078) —— map 的 [] 查询副作用（键不存在会插入默认条目）
3. [C++ 常用函数与容器速查手册](https://zhuanlan.zhihu.com/p/2065858094685480493) —— 全景目录：IO优化/容器/算法/位运算/宏/字符串/内存
4. [算竞常用 C++ STL 用法](https://zhuanlan.zhihu.com/p/2072132374184341725) —— STL=运行时间换编程效率，权衡靠经验
5. [数据结构STL，从入门到精通](https://zhuanlan.zhihu.com/p/2015528666453520969) —— 六大组件；vector/string/set 基本盘
6. [C++ STL 具体怎么用？（全小鱼）](https://www.zhihu.com/question/13937910646/answer/2104670933336302687) —— 容器-迭代器-算法三层分离二十多年没变
7. [竞赛常用STL](https://zhuanlan.zhihu.com/p/683824183) —— 评论区金矿：multiset 的 erase(x) 全删 vs erase(find(x)) 删一个
8. [C++ STL 具体怎么用？（kimmking）](https://www.zhihu.com/question/13937910646/answer/2105713670764471043) —— 容器决策表；比较函数严格弱序，写 <= 会崩溃
9. [c++常用STL库及常用函数(机试)](https://zhuanlan.zhihu.com/p/615021867) —— unordered 前缀=哈希；无前缀=红黑树有序
10. [C++ STL 是什么，有什么用？](https://www.zhihu.com/question/647967701/answer/3426819719) —— 四组件：算法/容器/仿函数/迭代器
11. [总结刷题中的常用函数](https://zhuanlan.zhihu.com/p/621563864) —— cin 的缓冲与 >> 过滤空白字符行为
12. [算法竞赛入门经典第5章 C++与STL入门 知识梳理](https://zhuanlan.zhihu.com/p/539684571) —— 紫书第五章：while(scanf(...)==2) 多组输入、引用代替指针

### 输入输出与卡常（9）
13. [2026CSP-J/S第二轮防爆0避坑指南](https://zhuanlan.zhihu.com/p/2099536239854610225) —— __int128 不能用 scanf/cin 读写，必须手写快读
14. [浅论 OI 中的卡常技巧](https://zhuanlan.zhihu.com/p/608989466) —— inline 的本职是放宽 ODR、提高内联阈值 30→200；register C++17 除名
15. [C++ 加速 cin 与 cout 的3种办法 + 开 O2](https://zhuanlan.zhihu.com/p/528769208) —— 三件套/scanf 替代/手写 read-print 板子
16. [c++学习(划除)摆烂之旅——快读&快写](https://zhuanlan.zhihu.com/p/616168957) —— fread 缓冲池双指针 nc() 宏；x=(x<<3)+(x<<1)+(c^48)
17. [算法：快速读入/快速输出的实现](https://zhuanlan.zhihu.com/p/545199696) —— 快读三境界的定位：数据量大才显威力
18. [算法比赛中常用的快读](https://zhuanlan.zhihu.com/p/2435791921) —— 快读原理：减少系统调用、缓冲区、逐字符解析
19. [输入输出：效率与灵活的博弈](https://zhuanlan.zhihu.com/p/2004558777433748805) —— 开同步关闭后严禁混用 scanf/printf，顺序不再保证
20. [IO中输入输出那些事](https://zhuanlan.zhihu.com/p/2019341400567739104) —— 格式说明符大全；cin.tie(nullptr) 一行两用
21. [C++ 快读到底有啥用？](https://www.zhihu.com/question/511521487/answer/2310683811) —— 快读是比赛专用，实际软件没用（瓶颈不在输入流）

### 位运算与 C++20（10）
22. [算法竞赛中可能用得到的C++20新特性介绍](https://zhuanlan.zhihu.com/p/600061993) —— ranges::sort；<bit> 与 __builtin_popcount 告别
23. [位运算有什么奇技淫巧？](https://www.zhihu.com/question/38206659/answer/2000164842074562733) —— 对齐到 2 的幂 (x+n-1)&~(n-1)；位反转分治
24. [有哪些看似简单其实非常精妙的代码？](https://www.zhihu.com/question/58864210/answer/2078841062773240262) —— K&R popcount（循环次数=1的个数）；懂老算法是为了看懂硬件指令
25. [C++20的这些新特性，你都知道吗？](https://zhuanlan.zhihu.com/p/591585189) —— <bit> 全家桶函数清单
26. [C++20位操作函数：用法和原理详解](https://zhuanlan.zhihu.com/p/707514999) —— std::popcount 编译成 tzcnt/POPCNT 单指令的汇编证据
27. [C/C++ __builtin 超实用位运算函数总结](https://zhuanlan.zhihu.com/p/583866513) —— ctz/clz/popcount/parity 四件套
28. [简述C++20：14个语言特性，12个库特性](https://zhuanlan.zhihu.com/p/415516809) —— span、osyncstream 等（外围）
29. [C++的位运算函数](https://zhuanlan.zhihu.com/p/475453957) —— 选手模板生态：chmax/chmin、rep/per 宏、dmp 调试宏、#pragma Ofast
30. [位运算：进阶技巧(上)](https://zhuanlan.zhihu.com/p/70950198) —— word-RAM 模型里的 clz/ctz/popcount（理论深水区）
31. [leetcode 338 比特位计数](https://zhuanlan.zhihu.com/p/354290115) —— 有符号右移是算术右移：负数右移到最后都是 -1；除法向零取整

### 常用函数与速查（7）
32. [比赛/刷题时C++常用函数](https://zhuanlan.zhihu.com/p/680487928) —— stoi 的 pos/base 参数（进制转换+停止位置）
33. [csp信奥赛C++第19课：ceil、floor、round、max、min](https://zhuanlan.zhihu.com/p/2001737265253226318) —— cmath 取整三兄弟入门讲法
34. [信赛通编程 C++ 第 02 阶段](https://zhuanlan.zhihu.com/p/2064513585821307245) —— 数学库函数汇总（sqrt/fabs/取整/幂）
35. [2026蓝桥杯C++A组个人分享](https://zhuanlan.zhihu.com/p/2026310961661789953) —— #define int long long + signed main 实战；*max_element；lambda check
36. [C++ 常用函数与容器速查手册（正文细节）](https://zhuanlan.zhihu.com/p/2065858094685480493) —— __gcd 双下划线非标准；lcm= a/gcd*b 先除后乘防溢出
37. [算法竞赛 #pragma 与编译优化讨论](https://www.zhihu.com/question/474623699/answer/2017661051) —— SIMD 在竞赛的局限；popcount/ctz/clz 是例外的高频刚需

### 比赛生态与踩坑（16）
38. [请教为何现在青少年编程竞赛都用C++而不是Python?](https://www.zhihu.com/question/1985860555408446997/answer/1986103638318413461) —— 1s/128MB 下 C++ 二重循环 ~5e7 次 vs Python 3 秒起步
39. [在算法竞赛(ACM,CSP)中C++,Java,Python各有什么优劣?](https://www.zhihu.com/question/342370465/answer/812748994) —— C++ "听话"：每步操作大致知道发生了什么
40. [大一新生该如何准备ACM?](https://www.zhihu.com/question/641047626/answer/3375518756) —— 训练路径（外围）
41. [武汉工程大学第六届ACM(同步赛)](https://zhuanlan.zhihu.com/p/695289428) —— 题解里的 i64 习惯、" \n"[i==n-1] 输出技巧
42. [广州大学第十九届ACM H](https://zhuanlan.zhihu.com/p/1890050179387859147) —— 选手宏定义生态（rep/lep/yes/no）
43. [2026级ACM新生训练赛(1) 题解](https://zhuanlan.zhihu.com/p/2088331885072102584) —— "上面3行可以加速输入输出，一定程度上避免超时"
44. [2026级ACM新生训练赛(2) 题解](https://zhuanlan.zhihu.com/p/2095599695783532105) —— sort vs 冒泡的选型意识
45. [2026级ACM新生训练赛(3) 题解](https://zhuanlan.zhihu.com/p/2102104730751210594) —— "小卡了一下时间，不要用 endl"
46. [第十一届"图灵杯"NEUQ-ACM](https://zhuanlan.zhihu.com/p/686401958) —— fixed<<setprecision 的标准用法
47. [你在编程竞赛中曾经犯过哪些令人窒息的错误？（yeVegetable，423赞）](https://www.zhihu.com/question/462635818/answer/24339549375) —— 区域赛惨案：快读与 cin 混用 + sync_with_stdio(false)，三题打铁
48. [你在编程竞赛中曾经犯过哪些令人窒息的错误？（lsh 22条清单，171赞）](https://www.zhihu.com/question/462635818/answer/2157824849) —— 赛前 22 条自检：sort 左闭右开、min/max 写混、堆判空、i/j 写反
49. [初赛出分了！CSP-J 晋级只是开始](https://zhuanlan.zhihu.com/p/2088571536563237859) —— 复赛丢分大头不是难题是细节陷阱（外围）
50. [学习C++的同学可以参加的比赛：赛制和坑点](https://zhuanlan.zhihu.com/p/681473355) —— 赛制生态（外围）
51. [写给第一次进编程赛场的"小白"](https://zhuanlan.zhihu.com/p/620672938) —— 10^6 与 ^ 的异或混淆（外围但有趣）
52. [如何提高C/C++项目能力？](https://www.zhihu.com/question/1903763812512957464/answer/2073847035304981111) —— 竞赛思维 vs 工程思维对照表（本篇"方言论"的骨架）
53. [CSP-J/S初赛通过率不足30%？阅卷视角](https://zhuanlan.zhihu.com/p/2012606311821517924) —— a<<1+2 是 a<<3：加法优先级高于移位
54. [C++如何自学？（速成路线）](https://www.zhihu.com/question/1931679056128094835/answer/1940544177017454835) —— "C++是武器不是目的"（外围）

## 站外（5 篇，均 Codeforces）

55. [C++ Tricks（HosseinYousefi，+971）](https://codeforces.com/blog/entry/15643) —— p={3,4} 初始化赋值；what_is 宏；error() 可变参调试宏；" \n"[j==m]；tie/ignore；emplace_back 快于 push_back 的原因
56. [C++ tips and tricks（Golovanov399，+756）](https://codeforces.com/blog/entry/74684) —— all 宏与 1+all；unique+resize 去重；nxt()/generate 读入；iota/fill/rotate/merge；set(all(v))；count 判存在；binary_search/partition_point；!!；min({a,b,c,d})；C++17 if 初始化
57. [Essential C++ Tricks（rithvik_1709）](https://codeforces.com/blog/entry/146480) —— 快 IO 与常见 TLE 成因（外围）
58. [Advanced C++ Tricks Part 1（Mr.Bangal）](https://codeforces.com/blog/entry/154861) —— C++17/20 标准库替代手写（外围）
59. [Useful C++ Tricks](https://codeforces.com/blog/entry/87283) —— emplace_back 与 push_back 的构造差异（外围）
