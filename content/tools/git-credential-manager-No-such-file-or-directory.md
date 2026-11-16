---
title: "git-credential-manager.exe: No such file or directory 的原因与修复"
author: ["Donald Lo"]
date: 2026-11-16
lastmod: 2026-11-16T09:51:42+08:00
tags: ["git", "Windows"]
draft: false
---

<div class="ox-hugo-toc toc">

<div class="heading">Table of Contents</div>

- [git 为什么去找这个程序](#git-为什么去找这个程序)
- [路径为什么会失效](#路径为什么会失效)
- [为什么推送照样显示完成](#为什么推送照样显示完成)
- [修复步骤](#修复步骤)
- [这个判断用到哪里，在哪里失效](#这个判断用到哪里-在哪里失效)

</div>
<!--endtoc-->

执行 `git push origin master`，输出这样三行：

```bash
"E:/LenovoSoftstore/Install/WorkBuddy/resources/vendor/PortableGit/mingw64/bin/git-credential-manager.exe" store: line 1: E:/LenovoSoftstore/Install/WorkBuddy/resources/vendor/PortableGit/mingw64/bin/git-credential-manager.exe: No such file or directory
Everything up-to-date
```

第一眼容易当成推送失败，或者去怀疑网络和 GitHub。值得注意的是最后一行：`Everything up-to-date` 是推送正常收尾的说法，这次操作本身已经完成。问题出在推送过程中的一次辅助动作上，把输出拆开看，每个部分都有含义：引号里是 git 尝试启动的程序，`store` 是交给它的动作，最后半句是 shell 报告这个文件不存在。


## git 为什么去找这个程序 {#git-为什么去找这个程序}

git 自己不保存账号密码，它调用外部程序来做这件事。这些程序叫凭据助手（credential helper），常见的一只是 `git-credential-manager.exe`（GCM），负责在需要时从 Windows 凭据管理器取回凭据，认证成功后顺手存回去。git 与远程仓库通信需要认证时，就按配置把助手启动起来，交给它三个动作中的一个：`get` 取凭据、`store` 存凭据、`erase` 删凭据。

启动哪个程序、按什么方式启动，由配置项 `credential.helper` 决定。它有三种写法：

-   写名字，如 `manager` 或 `manager-core`。git 到当前 Git 的安装目录和 PATH 里找对应可执行文件，安装位置变了也能找到。
-   写 `!` 加一条 shell 命令，例如 `!"D:/Scoop/apps/git/2.56.1/ucrt64/bin/git-credential-manager.exe"`。
-   直接写可执行文件的完整路径。


## 路径为什么会失效 {#路径为什么会失效}

报错里的路径属于联想 WorkBuddy 自带的 PortableGit，一份免安装的 Git，放在软件自己的 `resources/vendor/` 目录里。这类安装方式自带的助手，常被以完整路径写进配置。问题在于路径绑定的位置不稳定：软件卸载、目录移动、升级时版本号变化，任何一样发生，路径就不再指向存在的文件，配置却留在原处。

在这台机器上能直接看到这个结果：`E:/LenovoSoftstore/Install/WorkBuddy/` 整个目录已经不在了，`LenovoSoftstore` 下只剩驱动大师和 Zip 解压两个安装目录，捆绑的 PortableGit 随之消失，配置里指向它的路径就成了空引用。git 每次要调助手，都会得到一句「文件不存在」。

scoop 安装的 git 也是同样的写法，版本号写在路径里。升级后 `2.56.1` 换成新版本号，旧路径同样会断。可见这是位置引用方式本身的问题，不限于某一个软件。


## 为什么推送照样显示完成 {#为什么推送照样显示完成}

git 启动助手失败时，只向标准错误输出一条提示，并不中断后续流程：拿不到凭据就当作这次没有凭据可用，继续往下走。这次执行时本地没有任何新提交，远程内容已经最新，流程便正常收尾，输出 `Everything up-to-date`。

需要说明的是这里被掩盖的问题：一次认证故障被这条错误轻轻带过了。这次不碰认证所以无妨，下次推送新提交、必须向 GitHub 证明身份时，同一个坏路径会让操作失败，提示通常是找不到 GitHub 的用户名（`could not read Username for 'https://github.com'`）；在 VS Code 输出窗口这类无法交互输入的环境里，会直接停在这里。


## 修复步骤 {#修复步骤}

先把写坏的配置找出来，确认它属于哪一层：

```bash
git config --list --show-origin | grep credential
```

每条 `credential.helper` 前都带着来源文件，能看出它是系统配置（Git 安装目录下的 `etc/gitconfig`）、全局配置（家目录的 `.gitconfig`）还是仓库本地配置。按来源清掉那条配置，以全局配置为例：

```bash
git config --global --unset-all credential.helper
```

坏配置在系统配置里就把 `--global` 换成 `--system`，在仓库本地配置里换成 `--local`。凭据助手是多值配置，想看清当前起作用的全部值，可以用 `git config --get-all credential.helper`。

然后改成按名字引用，让 git 自己去当前安装的 Git 里找助手。Git 2.56 用 `manager` 或 `manager-core` 都可以：

```bash
git config --global credential.helper manager
```

按名字引用的好处是位置无关。以后 Git 升级、换安装目录，甚至改用 scoop 安装，这条配置依然有效，不会再次指向一个不存在的文件。

验证链路是否接通，可以用 `git credential fill` 触发一次助手调用：

```bash
printf 'protocol=https\nhost=github.com\n\n' | git credential fill
```

正常情况会返回已保存的用户名和 token，也可能弹出 GCM 的认证窗口，不再出现 No such file or directory。GitHub 从 2021 年起不再接受账号密码，助手会引导用浏览器完成 OAuth，再把 token 存进 Windows 凭据管理器。之前用错误身份提交过的话，可以在「控制面板 → 凭据管理器 → Windows 凭据」里删掉旧的 `git:https://github.com` 条目，让助手重新认证一次。


## 这个判断用到哪里，在哪里失效 {#这个判断用到哪里-在哪里失效}

判断可以概括成一句话：**配置里写死外部工具的绝对路径，软件位置一变就会失效，而 git 只在真正需要它时才抱怨一声。** 凡是把路径绑进配置的地方都有同类问题，便携版软件、CI 镜像里写死的工具路径、重装系统后失效的钩子脚本，排查思路相同：先找到配置来源，再改成按名字或按环境查找。

边界也要说清楚。远程地址用 SSH（`git@github.com:...`）时根本不经过凭据助手，这条错误不会出现，配置坏了也无从发现。反过来，助手全部失效而终端可用时，有些配置会让 git 退回逐次询问用户名密码，表面能用，实则每次都要手动输入。所以看到这条错误，即使当前操作成功，也值得按上面的步骤修掉：故障只是被推迟，没有被解决。
