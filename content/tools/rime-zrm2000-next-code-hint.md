---
title: "给自然码加上后续编码提示：拼音之后，辅助码不用再背"
author: ["Donald Lo"]
date: 2026-12-19
lastmod: 2026-12-19T17:36:53+08:00
tags: ["Rime", "输入法", "自然码", "辅助码", "Lua"]
draft: false
---

<div class="ox-hugo-toc toc">

<div class="heading">Table of Contents</div>

- [为什么需要这个提示](#为什么需要这个提示)
- [提示长什么样](#提示长什么样)
- [原理：反查词典，扣掉已输入](#原理-反查词典-扣掉已输入)
- [实现：一个 118 行的 Lua filter](#实现-一个-118-行的-lua-filter)
    - [init：建反查词典](#init-建反查词典)
    - [func：逐候选写注释](#func-逐候选写注释)
    - [组件契约](#组件契约)
- [接线：custom.yaml 一行补丁](#接线-custom-dot-yaml-一行补丁)
- [验证：把纯逻辑钉死](#验证-把纯逻辑钉死)
- [使用与边界](#使用与边界)
- [小结](#小结)

</div>
<!--endtoc-->



## 为什么需要这个提示 {#为什么需要这个提示}

自然码是 **音形结合** 的输入法：先打两键双拼（音码），同音字太多时再追加一到两键形码（辅助码）。音码靠的是拼音直觉，形码靠的是死记——「胡」是 `月(o)+古(g)` 所以 `huog` ，「湖」是 `氵(u)+古(g)` 所以 `huug` ，「蝴」是 `虫(i)+古(g)` 所以 `huig` 。年轻时这些偏旁按键是肌肉记忆，用得少了就先忘形码，再忘键位。

我现在的处境正是如此：看见「胡」知道念 `hu` ，手指却想不起后面该补 `og` 还是 `yg` 。老办法是打 `oi` 进拼音反查，查完再回来重打——思路被打断，反而更不想用自然码。

于是加了个很小的提示： **候选上直接写出「还差哪几个键没打」** 。打 `hu` ，候选「胡」旁边挂一个 `~og` ；打 `aa` ，「啊」挂 `~ka` 。不用背，瞟一眼接着打。

> 核心判断：辅助码忘的是 **映射** ，不是 **拼音** 。提示要补的正是这段映射，而且必须在候选框里给——任何需要切换模式、打开查询的动作，都会让输入中断，等于没提示。


## 提示长什么样 {#提示长什么样}

部署后候选注释出现一个 `~` 前缀的尾巴，尾巴就是「当前候选还差的输入」：

| 已输入 | 候选 | 提示      | 说明                         |
|-----|----|---------|----------------------------|
| `aa`   | 啊   | `~ka`     | 音码 `aa` 之后，剩主形码 `k` +次形码 `a` |
| `hu`   | 胡   | `~og`     | 剩 `月(o)` + `古(g)`         |
| `huo`  | 胡   | `~g`      | 已打三码，只剩 `g`           |
| `huog` | 胡   | 无        | 全码打完，不加提示           |
| `wfdh` | 文档编辑 | `~bmji`   | 词组简码，继续补全还要按的键 |
| `wf`   | 文档编辑 | `~dhbmji` | 简码更短，剩的更多           |

三个细节决定了它好不好用：

-   **只加注释，不碰候选** 。候选文本、顺序、权重一个都不改，看不看得懂全由你决定。
-   **打完就没有** 。编码已经输全的候选保持原样，不会在屏幕上留一堆无用尾巴。
-   **有旧注释就续接** 。原本带拼音或词组注释的候选，写成 `huo ge ~ka` 而不是覆盖掉原注释。


## 原理：反查词典，扣掉已输入 {#原理-反查词典-扣掉已输入}

提示的本质是一次 **集合减法** ：这个字在词典里有哪些完整编码？你已经打进去的是其中哪一段？剩下的就是提示。

数据来自编译期生成的 **反查词典** （ `build/<dict>.reverse.bin` ，含全部词条），通过 `ReverseLookup(dict)` 做「文本 → 多个完整编码」的查询。例如 `ReverseLookup("zrm2000.all"):lookup("啊")` 返回：

```text
a aa aak aaka
```

输入 `aa` 时，在四条编码里挑出「以 `aa` 开头且最长」的那条—— `aaka` ——扣掉 `aa` ，剩下 `ka` 作为注释。

{{< figure src="/images/rime-zrm2000-next-code-hint/flow.svg" caption="<span class=\"figure-number\">Figure 1: </span>后续编码提示的数据流" width="90%" >}}

为什么 **取最长** 而不是随便挑一条？因为同一个字常有多条形码路径。「胡」的词典顺序是 `huog` 在前、 `huyg` 在后，打 `hu` 时提示 `og` 而不是 `yg` ——跟词库权重一致，先看到的是最常用的那条拆法。若码长并列，取先出现的一条。

词组同理： `文档编辑` 的完整编码是 `wfdhbmji` ，打 `wfdh` 时提示 `~bmji` ，打 `wf` 时提示 `~dhbmji` 。逻辑完全一样，没有为单字和词组写两套代码。


## 实现：一个 118 行的 Lua filter {#实现-一个-118-行的-lua-filter}

模块是 `lua/next_code_hint.lua` ，只暴露三个纯逻辑函数加一对 `init/func` 组件钩子。


### init：建反查词典 {#init-建反查词典}

```lua
local dict = config:get_string( 'next_code_hint/dictionary' )
if not dict or dict == "" then
    dict = config:get_string( 'translator/dictionary' )
end
env.prefix = config:get_string( 'next_code_hint/prefix' ) or "~"
env.revdb = ReverseLookup( dict )
```

重点在 **字典名的回退顺序** ：先读 `next_code_hint/dictionary` ，没配就用 `translator/dictionary` ，再没有就用 `schema_id` 。这个回退很关键—— `zrm2000` 方案的主翻译字典是 `zrm2000.all` （全部词条汇总），而 schema_id 是 `zrm2000` （单字查询词典，码形完全不同）。写死 schema_id 会查不到词，提示全失效。


### func：逐候选写注释 {#func-逐候选写注释}

```lua
local whole_input = env.engine.context.input or ""
for cand in input:iter() do
    local seg_input = whole_input:sub( cand.start + 1, cand._end )
    local rest = M.pick_remaining( M.split_lookup( env.revdb:lookup( cand.text ) ), seg_input )
    -- ... ShadowCandidate 回退、写注释 ...
    yield( cand )
end
```

两处容易踩坑的地方：

-   **按候选自己的区间切输入** ，而不是拿整个输入去比。分音符（ `;` 或 `'` ）会把一次输入切成多段，比如 `hu;aa` 里「啊」对应的是 `aa` 这一段，拿整体 `hu;aa` 去比什么都匹配不上。
-   **ShadowCandidate 要查底层** 。简繁转换等 filter 会包一层 ShadowCandidate，外层 `cand.text` 可能不是词典原文。先试 `cand.get_genuine()` 拿到原始候选，用原文查反查词典，再把注释写回原始对象——这样排在后面的 filter 仍然认得它。

写注释时用 `pcall` 包了一层：能写的候选（如 ShadowCandidate）直接改 `target.comment` ；不能写的（如某些 `SimpleCandidate` ）退化成新建一个 `Candidate` 输出。 **任何情况下原候选都会 yield 出去** ，不会因为是句子、英文、符号（反查词典里没有）就丢字。


### 组件契约 {#组件契约}

```lua
M.filter = M
return M
```

librime-lua 以 `lua_filter@*next_code_hint*filter` 挂载时，会 `require` 这个文件再取返回表的 `[filter]` 字段。漏掉这一行，运行时直接报 `func type error expect function` ，整条过滤链挂掉。这跟 `nim_ai.lua` 的挂载结构一致。


## 接线：custom.yaml 一行补丁 {#接线-custom-dot-yaml-一行补丁}

模块放好之后，配置只有一行。打开 `zrm2000.custom.yaml` ，在 `patch` 下加：

```yaml
patch:
  # 候选后续编码提示：反查完整编码，扣掉已输入段，剩余作为注释
  engine/filters/@next: lua_filter@*next_code_hint*filter
```

`@next` 是 Rime 的补丁语法，把 filter 追加到 `engine/filters` 队列末尾。星号通配 `@*next_code_hint*` 是运行时模块加载语法，进程启动时按 `lua/<名字>.lua` 找文件。

可调参数都在 `next_code_hint/` 命名空间下，不写就是默认值：

| 参数                        | 默认值                  | 作用              |
|---------------------------|----------------------|-----------------|
| `next_code_hint/enable`     | `true`                  | `false` 整体关闭，原样透传 |
| `next_code_hint/dictionary` | `translator/dictionary` | 反查用的字典名    |
| `next_code_hint/prefix`     | `~`                     | 提示前缀，可换成 `→` 等 |

改完任何 yaml 都要重新部署：右键托盘图标 →「部署」。自然码词库大，部署要等一两分钟。回退只需把 `engine/filters/@next` 那行注释掉再部署。


## 验证：把纯逻辑钉死 {#验证-把纯逻辑钉死}

Rime 运行时很难在 CI 里跑，所以模块把不依赖环境的部分露出来做了单元测试， `tests/next_code_hint_test.lua` 。在 `D:\home\rime` 目录直接跑：

```bash
lua tests/next_code_hint_test.lua
```

测试数据抄自真实词典：单字码来自 `zrm2000.dict.yaml` ，词组码来自 `zrm2000.dicts/zrm2000.base.dict.yaml` ，断言测的是真实编码形状。覆盖的情况包括：

-   单字打完音码后提示形码（ `aa → ~ka` ）；
-   同音字挑最长的那条前缀编码（ `hu → ~og` 而不是 `~yg` ）；
-   全码打完不提示，且保留原注释（ `huog → huo ge` ）；
-   词组简码的剩余编码（ `wfdh → ~bmji` ）；
-   已有注释续接、自定义前缀、 `enable=false` 纯透传；
-   分音符切段（ `hu;aa` 只取 `aa` 这一段）；
-   ShadowCandidate 把注释写回底层原文；
-   句子、英文、符号无词典条目时原样放过；
-   组件契约： `filter` 的 `init/func` 必须是函数。

改模块第一件事就是跑它。因为反查词典依赖编译产物，真正「部署后提示是否出现」还得靠肉眼确认一次；但这套测试能把 **逻辑** 和 **接线** 的回归挡在部署之前。


## 使用与边界 {#使用与边界}

部署后正常使用即可，提示随候选框出现，不需要记任何新键。觉得碍眼就改前缀或关掉，不必删模块：

```yaml
patch:
  next_code_hint/enable: false
  # 或者换个前缀
  next_code_hint/prefix: "→"
```

三条边界值得提前知道：

-   **只提示词典里有的编码** 。自造词、用户词典里临时造的词，如果反查词典里没有对应条目，就没有提示——但候选照常出，不影响输入。
-   **多音字按词典顺序取第一条** 。像「胡」这样 `og` / `yg` 两条路都能走的字，提示只给权重靠前的那条；想看别的拆法还是得用 `oi` 反查。
-   **反查词典必须含全部词条** 。字典名配错（配成 `zrm2000` 而不是 `zrm2000.all` ）不会报错，只是所有提示静默消失——排查时先看这里。


## 小结 {#小结}

这个提示没有让输入法「变聪明」，它只是把一个原本要切换模式、翻字典才能拿到的信息，压进了候选框的一行注释里。辅助码忘的是映射，那就把映射放在你正在看的地方——打完拼音，剩下的键自己浮出来。

配置上它只有一行补丁，代码上是一个 118 行的 filter，回退只需注释一行 yaml。对记性不如从前的自然码用户来说，这是投入产出比最高的一次改造。
