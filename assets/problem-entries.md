::: {.problem-day data-date="2027-01-02"}

## 2027-01-02 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;凸性&quot;], &quot;tags&quot;: [&quot;凸函数&quot;, &quot;割线斜率&quot;, &quot;反证法&quot;], &quot;title&quot;: &quot;有上界的凸函数为什么只能是常数？&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 凸性</div>

<h3>01. 有上界的凸函数为什么只能是常数？</h3>

<div class="entry-tags">#凸函数 · #割线斜率 · #反证法</div>

```

设 $f$ 在整个实数轴上为凸函数，且存在常数 $M$，使所有 $x\in\mathbb R$ 都满足 $f(x)\le M$。证明 $f$ 为常函数。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

任取 $a<b$，记割线斜率
$$
s=\frac{f(b)-f(a)}{b-a}.
$$
只须证明 $s=0$。凸函数的三点斜率满足
$$
S(u,v)\le S(v,w)\qquad(u<v<w).
$$
这可直接由凸性不等式整理得到，不要求函数可导。

**若 $s>0$**，任取 $x>b$，由 $S(a,b)\le S(b,x)$ 得
$$
f(x)\ge f(b)+s(x-b).
$$
当 $x\to+\infty$ 时，右侧趋于 $+\infty$，与全局上界矛盾。

**若 $s<0$**，任取 $x<a$，由 $S(x,a)\le S(a,b)=s$ 得
$$
\frac{f(a)-f(x)}{a-x}\le s,
\qquad
f(x)\ge f(a)-s(a-x).
$$
当 $x\to-\infty$ 时，因为 $-s>0$，右侧也趋于 $+\infty$，同样矛盾。

因此 $s=0$，即任意 $a<b$ 都有 $f(a)=f(b)$，故 $f$ 为常函数。

**条件辨析**　定义域必须是整个实数轴。$e^{-x}$ 在 $(0,+\infty)$ 上凸且有上界，却不是常函数。上界也不能换成下界，例如 $x^2$ 在 $\mathbb R$ 上凸且有下界。

```{=html}

</div></details>

<p class="problem-source">来源：《微积分错题与类题-01合订本》第 4-4 题整理</p>

```

:::

```{=html}

<details id="discussion-2027-01-02" class="log-comments problem-discussion" data-comment-term="/problems/2027-01-02/" data-comment-date="2027-01-02" data-comment-title="每日好题 · 2027-01-02">

<summary>discussion/ <span>2027-01-02 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2027-01-01"}

## 2027-01-01 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;凸性&quot;], &quot;tags&quot;: [&quot;凸函数&quot;, &quot;不等式&quot;], &quot;title&quot;: &quot;区间重叠时，凸函数的增量还单调吗？&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 凸性</div>

<h3>01. 区间重叠时，凸函数的增量还单调吗？</h3>

<div class="entry-tags">#凸函数 · #不等式</div>

```

设 $f$ 在区间 $I$ 上为凸函数，固定 $h>0$。证明
$$
g(x)=f(x+h)-f(x)
$$
在所有满足 $x,x+h\in I$ 的点上单调不减。证明须覆盖两个长度为 $h$ 的区间重叠的情形。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

任取 $x<y$，且 $x,x+h,y,y+h\in I$，记 $d=y-x>0$。把中间的两个点都表示成外侧端点 $x$ 与 $y+h$ 的凸组合：
$$
\begin{aligned}
x+h&=\frac{d}{d+h}x+\frac{h}{d+h}(y+h),\\
y&=\frac{h}{d+h}x+\frac{d}{d+h}(y+h).
\end{aligned}
$$
由凸性，
$$
\begin{aligned}
f(x+h)&\le\frac{d}{d+h}f(x)+\frac{h}{d+h}f(y+h),\\
f(y)&\le\frac{h}{d+h}f(x)+\frac{d}{d+h}f(y+h).
\end{aligned}
$$
两式相加，系数恰好相消为 $1$，得到
$$
f(x+h)+f(y)\le f(x)+f(y+h).
$$
移项即为
$$
\boxed{f(x+h)-f(x)\le f(y+h)-f(y)}.
$$

当 $0<d<h$ 时，两个区间重叠。上面的凸组合仍然成立，故无需另外分类，也无需假设 $f$ 可导。

**复盘要点**　直接比较两条不相交割线，无法覆盖重叠情形。改用共同的外侧端点，写出两组互补权重，再相加，就能统一证明。

```{=html}

</div></details>

<p class="problem-source">来源：《微积分错题与类题-01合订本》第 2-3 题整理</p>

```

:::

```{=html}

<details id="discussion-2027-01-01" class="log-comments problem-discussion" data-comment-term="/problems/2027-01-01/" data-comment-date="2027-01-01" data-comment-title="每日好题 · 2027-01-01">

<summary>discussion/ <span>2027-01-01 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-31"}

## 2026-12-31 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;逆矩阵&quot;, &quot;行列式&quot;], &quot;title&quot;: &quot;逆矩阵等式为何迫使阶数为偶数？&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>01. 逆矩阵等式为何迫使阶数为偶数？</h3>

<div class="entry-tags">#逆矩阵 · #行列式</div>

```

设 $A,B$ 为 $n$ 阶实矩阵，且题中各逆矩阵均存在。若
$$
A^{-1}+B^{-1}=2(A+B)^{-1},
$$
证明 $n$ 为偶数，且 $\det A=\det B$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $C=A^{-1}B$，则 $B=AC$，且
$$
B^{-1}=C^{-1}A^{-1},\qquad
(A+B)^{-1}=(E+C)^{-1}A^{-1}.
$$
将题设等式右乘 $A$，得到
$$
E+C^{-1}=2(E+C)^{-1}.
$$
再右乘 $E+C$，直接展开左侧，
$$
(E+C^{-1})(E+C)=2E+C+C^{-1}=2E.
$$
故 $C+C^{-1}=O$，左乘 $C$ 即得
$$
C^2=-E.
$$

对该式取行列式，有
$$
(\det C)^2=(-1)^n.
$$
左侧为正实数，因此 $n$ 必为偶数，且 $\det C=\pm1$。

还须确定符号。由 $C^2=-E$ 得
$$
(E+C)^2=2C.
$$
由于 $E+C$ 可逆，对上式取行列式得到
$$
0<[\det(E+C)]^2=2^n\det C.
$$
所以 $\det C>0$，结合前一步可知 $\det C=1$。最后由 $B=AC$ 得
$$
\boxed{\det B=\det A\det C=\det A}.
$$

**易错点**　从 $(\det C)^2=1$ 只能推出 $\det C=\pm1$，不能直接选正号。原题的实数条件和 $E+C$ 的可逆性，使第二次行列式计算能够确定符号。

```{=html}

</div></details>

<p class="problem-source">来源：2025–2026 学年春夏学期《线性代数（甲）》期末回忆卷第 8 题</p>

```

:::

```{=html}

<details id="discussion-2026-12-31" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-31/" data-comment-date="2026-12-31" data-comment-title="每日好题 · 2026-12-31">

<summary>discussion/ <span>2026-12-31 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-30"}

## 2026-12-30 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;二次型&quot;], &quot;tags&quot;: [&quot;惯性定理&quot;, &quot;正定矩阵&quot;], &quot;title&quot;: &quot;平移后的两个矩阵何时合同？&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 二次型</div>

<h3>01. 平移后的两个矩阵何时合同？</h3>

<div class="entry-tags">#惯性定理 · #正定矩阵</div>

```

设 $A$ 为 $n$ 阶实对称矩阵，$E$ 为单位矩阵。证明 $A+E$ 与 $A-E$ 合同的充要条件是 $A^2-E$ 正定。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由实对称矩阵的谱定理，存在正交矩阵 $Q$，使
$$
Q^TAQ=\operatorname{diag}(\lambda_1,\ldots,\lambda_n).
$$
用同一个 $Q$ 对角化 $A+E$ 和 $A-E$，对应的对角元分别为 $\lambda_i+1$ 和 $\lambda_i-1$。

**必要性**　记 $p(M),q(M)$ 分别为正、负惯性指数。将特征值按重数计入，有
$$
\begin{aligned}
p(A+E)-p(A-E)&=\#\{i:-1<\lambda_i\le 1\},\\
q(A-E)-q(A+E)&=\#\{i:-1\le\lambda_i<1\}.
\end{aligned}
$$
若两矩阵合同，由惯性定理，两个差都为零。两个半开区间的并集恰为 $[-1,1]$，因此每个 $\lambda_i$ 都满足 $|\lambda_i|>1$。于是 $A^2-E$ 的特征值 $\lambda_i^2-1$ 全为正，故它正定。

**充分性**　若 $A^2-E$ 正定，则每个 $\lambda_i$ 都在 $[-1,1]$ 之外。此时 $\lambda_i+1$ 与 $\lambda_i-1$ 同号且均非零，两矩阵的正、负惯性指数分别相等，由惯性定理知它们合同。

**为什么要比较两次？** 只比较正惯性指数会漏掉 $\lambda_i=-1$。例如 $A=-E$ 时，两个矩阵分别为零矩阵和 $-2E$，正惯性指数同为零，秩却不同。

```{=html}

</div></details>

<p class="problem-source">来源：2025–2026 学年春夏学期《线性代数（甲）》期末回忆卷第 9 题</p>

```

:::

```{=html}

<details id="discussion-2026-12-30" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-30/" data-comment-date="2026-12-30" data-comment-title="每日好题 · 2026-12-30">

<summary>discussion/ <span>2026-12-30 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-29"}

## 2026-12-29 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;连续性&quot;], &quot;tags&quot;: [&quot;凸性&quot;, &quot;割线斜率&quot;, &quot;Lipschitz 连续&quot;], &quot;title&quot;: &quot;三点斜率条件，怎样控制整段区间？&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 连续性</div>

<h3>01. 三点斜率条件，怎样控制整段区间？</h3>

<div class="entry-tags">#凸性 · #割线斜率 · #Lipschitz 连续</div>

```

设 $f$ 在 $(0,1)$ 上连续，且任意 $0<x_1<x_2<x_3<1$ 均满足
$$
\frac{f(x_2)-f(x_1)}{x_2-x_1}
\le \frac{f(x_3)-f(x_2)}{x_3-x_2}.
$$
证明对任意 $[a,b]\subset(0,1)$，存在 $L>0$，使所有 $t_1,t_2\in[a,b]$ 都满足
$$
|f(t_2)-f(t_1)|\le L|t_2-t_1|.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

记 $S(u,v)=(f(v)-f(u))/(v-u)$，其中 $u<v$。题设给出 $S(u,v)\le S(v,w)$。又因为
$$
S(u,w)=\frac{v-u}{w-u}S(u,v)+\frac{w-v}{w-u}S(v,w),
$$
长割线斜率夹在两段短割线斜率之间，因此
$$
S(u,v)\le S(u,w)\le S(v,w).
$$

若 $a=b$，任取 $L=1$ 即可。以下设 $a<b$。在目标区间两侧各取一个固定点
$$
0<c<a<b<d<1.
$$
对任意 $a\le t_1<t_2\le b$，依次应用上面的三点关系，得到
$$
S(c,a)\le S(c,t_1)\le S(t_1,t_2)
\le S(t_2,d)\le S(b,d).
$$
当 $t_1=a$ 或 $t_2=b$ 时，相应的一步直接取等号。最后一步可由三点 $t_2,b,d$ 得出，因为长割线 $S(t_2,d)$ 不大于右侧短割线 $S(b,d)$。

两端都是固定的有限实数。取
$$
L=1+\max\{|S(c,a)|,|S(b,d)|\}>0,
$$
便有 $|S(t_1,t_2)|\le L$。乘以 $t_2-t_1$ 即得结论。交换 $t_1,t_2$ 或令二者相等，结论同样成立。

**关键一步** 是在 $[a,b]$ 外侧选固定点，把所有内部割线夹在两条固定割线之间。仅对每一对点应用中值定理，既需要题目未给出的可导性，也无法直接得到统一常数。

这套证明实际上未用到预先假设的连续性。三点斜率条件本身就能推出每个内闭区间上的 Lipschitz 连续性，进而推出内点连续。

```{=html}

</div></details>

<p class="problem-source">来源：《微积分错题与类题-01合订本》第 3-3 题，标注 2020·11</p>

```

:::

```{=html}

<details id="discussion-2026-12-29" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-29/" data-comment-date="2026-12-29" data-comment-title="每日好题 · 2026-12-29">

<summary>discussion/ <span>2026-12-29 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-28"}

## 2026-12-28 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;定积分&quot;], &quot;tags&quot;: [&quot;三角换元&quot;, &quot;积分限&quot;], &quot;title&quot;: &quot;换元后，积分上限还是 1 吗？&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 定积分</div>

<h3>01. 换元后，积分上限还是 1 吗？</h3>

<div class="entry-tags">#三角换元 · #积分限</div>

```

计算
$$
I=\int_0^1\frac{\arcsin\sqrt{x}}{\sqrt{x(1-x)}}\,dx.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $t=\arcsin\sqrt{x}$。先把两个端点代入这个关系，再写新积分：
$$
x=0\Rightarrow t=0,\qquad x=1\Rightarrow t=\arcsin 1=\frac{\pi}{2}.
$$

在开区间内，$x=\sin^2 t$，所以 $dx=2\sin t\cos t\,dt$，而 $\sqrt{x(1-x)}=\sin t\cos t$。先在区间内部换元，再让两端趋于原积分的端点，得到
$$
I=\int_0^{\pi/2}2t\,dt
=\left[t^2\right]_0^{\pi/2}
=\boxed{\frac{\pi^2}{4}}.
$$

若把上限写成 $t=1$，对应的 $x$ 只到 $\sin^2 1<1$，会漏掉最后一段正面积。

也可以保留原来的 $x$ 上下限验算。由链式法则，
$$
\frac{d}{dx}(\arcsin\sqrt{x})^2
=\frac{\arcsin\sqrt{x}}{\sqrt{x(1-x)}}.
$$
取两端的极限作差，同样得到 $(\arcsin 1)^2-(\arcsin 0)^2=\pi^2/4$。

```{=html}

</div></details>

<p class="problem-source">来源：2020 年考研数学二第 3 题整理</p>

```

:::

```{=html}

<details id="discussion-2026-12-28" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-28/" data-comment-date="2026-12-28" data-comment-title="每日好题 · 2026-12-28">

<summary>discussion/ <span>2026-12-28 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-27"}

## 2026-12-27 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列极限&quot;], &quot;tags&quot;: [&quot;黎曼和&quot;, &quot;半角换元&quot;], &quot;title&quot;: &quot;黎曼和里的步长藏在哪里？&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列极限</div>

<h3>01. 黎曼和里的步长藏在哪里？</h3>

<div class="entry-tags">#黎曼和 · #半角换元</div>

```

计算极限
$$
\lim_{n\to\infty}\sin\frac{\pi}{n}
\sum_{k=1}^n\frac{1}{2+\cos(k\pi/n)}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $h=\pi/n$，把原式中取极限前的量写成
$$
S_n=\frac{\sin h}{h}\left(h\sum_{k=1}^n\frac{1}{2+\cos(kh)}\right).
$$
括号里是连续函数 $f(x)=1/(2+\cos x)$ 在 $[0,\pi]$ 上的右端点黎曼和。步长 $h$ 已经包含了因子 $\pi$，所以由 $\sin h/h\to1$ 得
$$
\lim_{n\to\infty}S_n=\int_0^\pi\frac{\mathrm dx}{2+\cos x}.
$$
令 $t=\tan(x/2)$，则 $\cos x=(1-t^2)/(1+t^2)$，$\mathrm dx=2\,\mathrm dt/(1+t^2)$。当 $x\to\pi^-$ 时，$t\to+\infty$，故
$$
\int_0^\pi\frac{\mathrm dx}{2+\cos x}
=\int_0^\infty\frac{2\,\mathrm dt}{3+t^2}
=\frac{2}{\sqrt3}\lim_{R\to\infty}\arctan\frac R{\sqrt3}
=\boxed{\frac{\pi}{\sqrt3}}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：微积分习题第 2228 题整理</p>

```

:::

```{=html}

<details id="discussion-2026-12-27" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-27/" data-comment-date="2026-12-27" data-comment-title="每日好题 · 2026-12-27">

<summary>discussion/ <span>2026-12-27 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-26"}

## 2026-12-26 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列极限&quot;], &quot;tags&quot;: [&quot;夹逼定理&quot;, &quot;均值不等式&quot;], &quot;title&quot;: &quot;根式求和极限中的夹逼法&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列极限</div>

<h3>01. 根式求和极限中的夹逼法</h3>

<div class="entry-tags">#夹逼定理 · #均值不等式</div>

```

设 $x>0$ 为常数，求
$$
\lim_{n\to\infty}\frac{1}{n^2}\sum_{k=1}^n\sqrt{(nx+k)(nx+k+1)}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

记原式中取极限前的量为 $S_n$。根号里是两个相邻正数的乘积。它们的几何平均数不小于较小者，也不超过算术平均数，故对任意 $u>0$，
$$
u\le\sqrt{u(u+1)}\le u+\frac12.
$$
取 $u=nx+k$，逐项求和后除以 $n^2$，得到
$$
0\le S_n-\frac1{n^2}\sum_{k=1}^n(nx+k)\le\frac{n/2}{n^2}=\frac1{2n}.
$$
而
$$
\frac1{n^2}\sum_{k=1}^n(nx+k)=x+\frac{n+1}{2n}.
$$
因此 $x+\frac12+\frac1{2n}\le S_n\le x+\frac12+\frac1n$。由夹逼定理，
$$
\boxed{\lim_{n\to\infty}S_n=x+\frac12}.
$$
关键在于每项的误差都不超过 $1/2$。即使累加 $n$ 项，除以 $n^2$ 后总误差仍趋于零。

```{=html}

</div></details>

<p class="problem-source">来源：微积分习题第 2229 题整理</p>

```

:::

```{=html}

<details id="discussion-2026-12-26" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-26/" data-comment-date="2026-12-26" data-comment-title="每日好题 · 2026-12-26">

<summary>discussion/ <span>2026-12-26 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-25"}

## 2026-12-25 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;定积分&quot;], &quot;tags&quot;: [&quot;含参积分&quot;, &quot;反正切&quot;, &quot;半角公式&quot;], &quot;title&quot;: &quot;含参定积分：反正切主值的分支&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 定积分</div>

<h3>01. 含参定积分：反正切主值的分支</h3>

<div class="entry-tags">#含参积分 · #反正切 · #半角公式</div>

```

设 $0<\alpha<\pi$，计算
$$
I(\alpha)=\int_{-1}^{1}\frac{\mathrm dx}{x^2-2x\cos\alpha+1}.
$$
注意反正切主值的取值范围，说明如何正确计算端点差。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由于 $\sin\alpha>0$，配方得
$$
x^2-2x\cos\alpha+1=(x-\cos\alpha)^2+\sin^2\alpha>0.
$$
因此
$$
I(\alpha)=\frac1{\sin\alpha}\left[\arctan\frac{x-\cos\alpha}{\sin\alpha}\right]_{-1}^{1}.
$$
在上端点，由半角公式，
$$
\frac{1-\cos\alpha}{\sin\alpha}=\tan\frac\alpha2,
\qquad \arctan\frac{1-\cos\alpha}{\sin\alpha}=\frac\alpha2,
$$
因为 $\alpha/2\in(0,\pi/2)$。

在下端点，
$$
\frac{-1-\cos\alpha}{\sin\alpha}=-\cot\frac\alpha2
=\tan\left(\frac\alpha2-\frac\pi2\right).
$$
此时 $\alpha/2-\pi/2\in(-\pi/2,0)$，也位于反正切主值区间内，所以
$$
\arctan\frac{-1-\cos\alpha}{\sin\alpha}=\frac\alpha2-\frac\pi2.
$$
两端相减得到
$$
\boxed{I(\alpha)=\frac{\pi}{2\sin\alpha}}.
$$
反正切加减公式只确定角度模 $\pi$ 的值，使用时必须核对分支。直接辨认两个端点对应的主值角，可避免漏掉 $\pi$ 的修正。

```{=html}

</div></details>

<p class="problem-source">来源：微积分对话批改第 2212 题整理</p>

```

:::

```{=html}

<details id="discussion-2026-12-25" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-25/" data-comment-date="2026-12-25" data-comment-title="每日好题 · 2026-12-25">

<summary>discussion/ <span>2026-12-25 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-24"}

## 2026-12-24 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;定积分&quot;], &quot;tags&quot;: [&quot;反常积分&quot;, &quot;牛顿—莱布尼茨公式&quot;, &quot;间断点&quot;], &quot;title&quot;: &quot;原函数有跳跃：定积分必须分段&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 定积分</div>

<h3>01. 原函数有跳跃：定积分必须分段</h3>

<div class="entry-tags">#反常积分 · #牛顿—莱布尼茨公式 · #间断点</div>

```

计算反常积分
$$
I=\int_{-1}^{1}\frac{(\ln2)\,2^{1/x}}{x^2(1+2^{1/x})^2}\,\mathrm dx.
$$
为什么找到 $x\ne0$ 时的原函数后，不能直接用它在 $1$ 与 $-1$ 处的值相减？

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

在 $x\ne0$ 时，令
$$
F(x)=\frac1{1+2^{1/x}}.
$$
链式法则给出
$$
F'(x)=\frac{(\ln2)\,2^{1/x}}{x^2(1+2^{1/x})^2}.
$$
但原函数在零点两侧的极限不同：
$$
F(0^-)=1,\qquad F(0^+)=0.
$$
因此 $F$ 无法在整个 $[-1,1]$ 上连续延拓，不能跨过零点直接套用牛顿—莱布尼茨公式。

按反常积分定义分别取极限，
$$
\begin{aligned}
I&=\lim_{\varepsilon\to0^+}[F(-\varepsilon)-F(-1)]
+\lim_{\delta\to0^+}[F(1)-F(\delta)]\\
&=\left(1-\frac23\right)+\left(\frac13-0\right)
=\boxed{\frac23}.
\end{aligned}
$$
两段积分分别收敛，所以这里得到的是通常意义的反常积分，而无需取柯西主值。

如果直接计算 $F(1)-F(-1)$，会得到 $-1/3$，甚至与被积函数非负矛盾。遗漏的恰好是零点处大小为 $1$ 的跳跃。

此外，被积函数在 $x\to0$ 时趋于零：令 $t=(\ln2)/|x|$，其数量级为 $t^2e^{-t}$。在零点补值为零后，它成为连续函数，普通定积分也具有同一结果。

```{=html}

</div></details>

<p class="problem-source">来源：微积分对话批改第 2217 题整理</p>

```

:::

```{=html}

<details id="discussion-2026-12-24" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-24/" data-comment-date="2026-12-24" data-comment-title="每日好题 · 2026-12-24">

<summary>discussion/ <span>2026-12-24 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-23"}

## 2026-12-23 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列极限&quot;], &quot;tags&quot;: [&quot;积分比较&quot;, &quot;夹逼定理&quot;, &quot;黎曼和&quot;], &quot;title&quot;: &quot;阶乘开方极限：黎曼和中的无界端点&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列极限</div>

<h3>01. 阶乘开方极限：黎曼和中的无界端点</h3>

<div class="entry-tags">#积分比较 · #夹逼定理 · #黎曼和</div>

```

计算极限
$$
\lim_{n\to\infty}\frac{\sqrt[n]{n!}}n.
$$
若将取对数后的和式看作 $\ln x$ 在 $[0,1]$ 上的黎曼和，需要注意什么？请给出严谨证明。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

记 $a_n=\sqrt[n]{n!}/n>0$，则
$$
\ln a_n=\frac{\ln(n!)}n-\ln n
=\frac1n\sum_{k=1}^n\ln\frac kn.
$$
虽然形式上像 $\int_0^1\ln x\,\mathrm dx$ 的右端点和，但 $\ln x$ 在零点附近无界，并非 $[0,1]$ 上的黎曼可积函数，不能直接套用连续函数的黎曼和定理。相应的反常积分存在，也仍需证明这些和确实收敛到它。

利用 $\ln t$ 的单调性，对每个整数 $k\ge1$，
$$
\ln k\le\int_k^{k+1}\ln t\,\mathrm dt\le\ln(k+1).
$$
对 $k=1,\ldots,n-1$ 求和，得到
$$
\ln(n!)-\ln n\le\int_1^n\ln t\,\mathrm dt\le\ln(n!).
$$
即
$$
\int_1^n\ln t\,\mathrm dt\le\ln(n!)\le\int_1^n\ln t\,\mathrm dt+\ln n.
$$
代入 $\int_1^n\ln t\,\mathrm dt=n\ln n-n+1$，除以 $n$ 再减去 $\ln n$：
$$
-1+\frac1n\le\ln a_n\le-1+\frac{1+\ln n}{n}.
$$
两端均趋于 $-1$，由夹逼定理和指数函数连续性，
$$
\boxed{\displaystyle\lim_{n\to\infty}\frac{\sqrt[n]{n!}}n=e^{-1}=\frac1e}.
$$
该积分比较同时给出了对数误差的明确上界，无需使用 Stirling 公式。

```{=html}

</div></details>

<p class="problem-source">来源：2026-12-23 微积分对话批改，第 2225 题</p>

```

:::

```{=html}

<details id="discussion-2026-12-23" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-23/" data-comment-date="2026-12-23" data-comment-title="每日好题 · 2026-12-23">

<summary>discussion/ <span>2026-12-23 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-22"}

## 2026-12-22 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;定积分&quot;], &quot;tags&quot;: [&quot;黎曼积分&quot;, &quot;三角函数&quot;, &quot;裂项求和&quot;], &quot;title&quot;: &quot;从黎曼和出发：正弦与余弦的定积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 定积分</div>

<h3>01. 从黎曼和出发：正弦与余弦的定积分</h3>

<div class="entry-tags">#黎曼积分 · #三角函数 · #裂项求和</div>

```

设 $a<b$。仅从黎曼积分定义出发，计算
$$
\int_a^b\sin x\,\mathrm dx,\qquad \int_a^b\cos x\,\mathrm dx.
$$
要求写出等分区间的黎曼和，利用三角恒等式求和并取极限，不使用原函数或牛顿—莱布尼茨公式。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

正弦与余弦在闭区间上连续，故黎曼可积。令 $h=(b-a)/n$，取各小区间的右端点 $x_k=a+kh$。由黎曼积分定义，
$$
\int_a^b\sin x\,\mathrm dx=\lim_{n\to\infty}h\sum_{k=1}^n\sin(a+kh),
\qquad
\int_a^b\cos x\,\mathrm dx=\lim_{n\to\infty}h\sum_{k=1}^n\cos(a+kh).
$$
当 $n$ 足够大时，$0<h<2\pi$，所以 $\sin(h/2)\ne0$。用积化和差公式，
$$
2\sin\frac h2\sin(a+kh)
=\cos\left(a+(k-\tfrac12)h\right)-\cos\left(a+(k+\tfrac12)h\right),
$$
$$
2\sin\frac h2\cos(a+kh)
=\sin\left(a+(k+\tfrac12)h\right)-\sin\left(a+(k-\tfrac12)h\right).
$$
分别对 $k=1,\ldots,n$ 求和，中间项相消。利用 $nh=b-a$，得
$$
h\sum_{k=1}^n\sin(a+kh)
=\frac{h}{2\sin(h/2)}\left[\cos(a+h/2)-\cos(b+h/2)\right],
$$
$$
h\sum_{k=1}^n\cos(a+kh)
=\frac{h}{2\sin(h/2)}\left[\sin(b+h/2)-\sin(a+h/2)\right].
$$
由基本极限 $\lim_{u\to0}\sin u/u=1$ 及三角函数连续性，令 $n\to\infty$（即 $h\to0^+$），得到
$$
\boxed{\int_a^b\sin x\,\mathrm dx=\cos a-\cos b},\qquad
\boxed{\int_a^b\cos x\,\mathrm dx=\sin b-\sin a}.
$$
这里先由连续性保证积分存在，再选择等分右端点黎曼和计算其值。

例如在 $[0,\pi/2]$ 上，两者的定积分均为 $1$；在 $[0,\pi]$ 上，分别为 $2$ 与 $0$。

```{=html}

</div></details>

<p class="problem-source">来源：按用户指定主题整理</p>

```

:::

```{=html}

<details id="discussion-2026-12-22" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-22/" data-comment-date="2026-12-22" data-comment-title="每日好题 · 2026-12-22">

<summary>discussion/ <span>2026-12-22 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-21"}

## 2026-12-21 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;定积分&quot;], &quot;tags&quot;: [&quot;对称性&quot;, &quot;定积分&quot;, &quot;换元积分&quot;], &quot;title&quot;: &quot;对称换元：消去指数分母&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 定积分</div>

<h3>01. 对称换元：消去指数分母</h3>

<div class="entry-tags">#对称性 · #定积分 · #换元积分</div>

```

计算定积分
$$
I=\int_{-\pi/4}^{\pi/4}\frac{\cos x}{1+e^{-x}}\,\mathrm dx.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $x=-t$，利用 $\cos(-t)=\cos t$，得
$$
I=\int_{-\pi/4}^{\pi/4}\frac{\cos t}{1+e^t}\,\mathrm dt.
$$
注意到
$$
\frac1{1+e^{-x}}+\frac1{1+e^x}=1,
$$
将两式相加，得到
$$
2I=\int_{-\pi/4}^{\pi/4}\cos x\,\mathrm dx
=\sin\frac\pi4-\sin\left(-\frac\pi4\right)=\sqrt2.
$$
因此
$$
\boxed{I=\frac{\sqrt2}{2}}.
$$
对称区间上的换元 $x\mapsto -x$，让原本复杂的分母在相加后消去。

[查看第十二次作业归档](/posts/20261216-calculus-assignment-12-homework/)

```{=html}

</div></details>

<p class="problem-source">来源：微积分第十二次作业（W14），习题 5-3 第 2（2）题</p>

```

:::

```{=html}

<details id="discussion-2026-12-21" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-21/" data-comment-date="2026-12-21" data-comment-title="每日好题 · 2026-12-21">

<summary>discussion/ <span>2026-12-21 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-20"}

## 2026-12-20 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;线性空间&quot;], &quot;tags&quot;: [&quot;迹&quot;, &quot;矩阵单位&quot;, &quot;维数&quot;], &quot;title&quot;: &quot;交换子张成的矩阵空间&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 线性空间</div>

<h3>01. 交换子张成的矩阵空间</h3>

<div class="entry-tags">#迹 · #矩阵单位 · #维数</div>

```

设
$$
S=\operatorname{span}\{XY-YX:X,Y\in\mathbb R^{n\times n}\},\qquad
H=\{A\in\mathbb R^{n\times n}:\operatorname{tr}A=0\}.
$$
证明 $S=H$，并求它们的维数。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

首先，由迹的循环性质，
$$
\operatorname{tr}(XY-YX)=\operatorname{tr}(XY)-\operatorname{tr}(YX)=0.
$$
迹是线性函数，故这些交换子的任意线性组合仍为零迹矩阵，因此 $S\subseteq H$。

记 $E_{ij}$ 为第 $(i,j)$ 个元素为1、其余为0的矩阵。$H$ 的一组基为
$$
\mathcal B=\{E_{ij}:i\ne j\}\cup\{E_{11}-E_{kk}:2\le k\le n\}.
$$
非对角元素可由第一组表示；若 $A=(a_{ij})$ 的迹为0，其对角部分等于
$$
-\sum_{k=2}^n a_{kk}(E_{11}-E_{kk}),
$$
因为 $a_{11}=-\sum_{k=2}^na_{kk}$。所以这组矩阵张成 $H$。若它们的线性组合为0，比较非对角元素以及第 $k$ 个对角元素，所有系数都必须为0，故线性无关。因此
$$
\dim H=n(n-1)+(n-1)=n^2-1.
$$
接着使用矩阵单位的乘法公式 $E_{ij}E_{kl}=\delta_{jk}E_{il}$。当 $i\ne j$ 时，
$$
E_{ij}=E_{ii}E_{ij}-E_{ij}E_{ii};
$$
而当 $k\ge2$ 时，
$$
E_{11}-E_{kk}=E_{1k}E_{k1}-E_{k1}E_{1k}.
$$
所以 $\mathcal B$ 中每一个基向量都是交换子，均属于 $S$，从而 $H\subseteq S$。

综上，$\boxed{S=H,\quad\dim S=\dim H=n^2-1}$。当 $n=1$ 时，两空间都只有零矩阵，维数为0，也符合公式。

```{=html}

</div></details>

<p class="problem-source">来源：2025–2026 秋冬线性代数第二次小测，汪国军班周一第10节第1题</p>

```

:::

```{=html}

<details id="discussion-2026-12-20" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-20/" data-comment-date="2026-12-20" data-comment-title="每日好题 · 2026-12-20">

<summary>discussion/ <span>2026-12-20 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-19"}

## 2026-12-19 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;内积空间&quot;], &quot;tags&quot;: [&quot;正交投影&quot;, &quot;Bessel不等式&quot;], &quot;title&quot;: &quot;Bessel 不等式与等号条件&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 内积空间</div>

<h3>01. Bessel 不等式与等号条件</h3>

<div class="entry-tags">#正交投影 · #Bessel不等式</div>

```

设 $e_1,\ldots,e_k$ 是实欧氏空间中的标准正交向量组，$x$ 为任意向量。证明
$$
\sum_{i=1}^k(x,e_i)^2\le\|x\|^2,
$$
并给出等号成立的充分必要条件。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

记 $a_i=(x,e_i)$，令
$$
p=\sum_{i=1}^k a_ie_i,\qquad r=x-p.
$$
对每个 $j$，利用 $(e_i,e_j)=\delta_{ij}$，得到
$$
(r,e_j)=(x,e_j)-\sum_{i=1}^ka_i(e_i,e_j)=a_j-a_j=0.
$$
因此 $r$ 与 $p$ 正交。由勾股定理，
$$
\|x\|^2=\|p+r\|^2=\|p\|^2+\|r\|^2
=\sum_{i=1}^ka_i^2+\|r\|^2\ge\sum_{i=1}^ka_i^2.
$$
这就证明了不等式。等号成立当且仅当 $r=0$，也就是
$$
\boxed{x\in\operatorname{span}\{e_1,\ldots,e_k\}}.
$$

其中 $p$ 是 $x$ 在该子空间上的正交投影，差额 $\|x\|^2-\sum(x,e_i)^2$ 恰好是正交剩余分量的模平方。若这组向量构成整个空间的标准正交基，则任意 $x$ 都取等号。

```{=html}

</div></details>

<p class="problem-source">来源：2025–2026 秋冬线性代数第二次小测 B卷第2题补充，附等号条件</p>

```

:::

```{=html}

<details id="discussion-2026-12-19" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-19/" data-comment-date="2026-12-19" data-comment-title="每日好题 · 2026-12-19">

<summary>discussion/ <span>2026-12-19 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-18"}

## 2026-12-18 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;正交变换&quot;], &quot;tags&quot;: [&quot;Householder反射&quot;, &quot;内积&quot;], &quot;title&quot;: &quot;等长向量之间的正交变换&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 正交变换</div>

<h3>01. 等长向量之间的正交变换</h3>

<div class="entry-tags">#Householder反射 · #内积</div>

```

设 $\alpha,\beta\in\mathbb R^n$，且 $\|\alpha\|=\|\beta\|\ne0$。证明存在正交矩阵 $Q$，使得 $Q\alpha=\beta$，并给出一个显式构造。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

若 $\alpha=\beta$，取 $Q=I$ 即可。以下设 $\alpha\ne\beta$，令
$$
v=\alpha-\beta,\qquad P=\frac{vv^T}{v^Tv},\qquad Q=I-2P.
$$
由于 $P^T=P$ 且
$$
P^2=\frac{v(v^Tv)v^T}{(v^Tv)^2}=P,
$$
所以
$$
Q^TQ=(I-2P)^2=I-4P+4P^2=I.
$$
因此 $Q$ 是正交矩阵。

再利用等长条件，得到
$$
v^T\alpha=\|\alpha\|^2-\beta^T\alpha,\qquad
v^Tv=2(\|\alpha\|^2-\beta^T\alpha)=2v^T\alpha.
$$
于是
$$
Q\alpha=\alpha-2v\frac{v^T\alpha}{v^Tv}
=\alpha-v=\beta.
$$
故所求构造为
$$
\boxed{Q=I-2\frac{(\alpha-\beta)(\alpha-\beta)^T}{\|\alpha-\beta\|^2}}.
$$

几何上，$P$ 是到直线 $\operatorname{span}\{v\}$ 的正交投影。$Q$ 将沿 $v$ 的分量反向，保持 $v^\perp$ 内的分量不变，即关于超平面 $v^\perp$ 的反射。

例如 $\alpha=(1,0)^T$、$\beta=(0,1)^T$，上式给出 $Q=\begin{pmatrix}0&1\\1&0\end{pmatrix}$，恰好交换两个坐标。

```{=html}

</div></details>

<p class="problem-source">来源：2025–2026 秋冬线性代数第二次小测，汪国军班12月11日A卷第2题</p>

```

:::

```{=html}

<details id="discussion-2026-12-18" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-18/" data-comment-date="2026-12-18" data-comment-title="每日好题 · 2026-12-18">

<summary>discussion/ <span>2026-12-18 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-17"}

## 2026-12-17 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;小测&quot;], &quot;tags&quot;: [&quot;线性方程组&quot;], &quot;title&quot;: &quot;含参向量的线性表示&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 小测</div>

<h3>01. 含参向量的线性表示</h3>

<div class="entry-tags">#线性方程组</div>

```

设 $\alpha_1=(1,2,0,3)$，$\alpha_2=(2,5,1,7)$，$\alpha_3=(0,1,1,a)$，$\beta=(3,8,b,11)$。

1. $a,b$ 取何值时，$\beta$ 不能被 $\alpha_1,\alpha_2,\alpha_3$ 线性表示？
2. $a,b$ 取何值时可以表示？写出表达式。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

设 $\beta=x\alpha_1+y\alpha_2+z\alpha_3$，比较四个分量：
$$
\begin{cases}x+2y=3,\\2x+5y+z=8,\\y+z=b,\\3x+7y+az=11.\end{cases}
$$
前两式给 $x=3-2y$、$z=2-y$，所以必须 $b=2$。末式化为 $(1-a)(y-2)=0$。

- 若 $b\ne2$，无论 $a$ 为何值，都不能表示。
- 若 $b=2,a\ne1$，唯一解为 $(x,y,z)=(-1,2,0)$，因此 $\boxed{\beta=-\alpha_1+2\alpha_2}$。
- 若 $b=2,a=1$，所有表示为
  $$
  \boxed{\beta=(3-2t)\alpha_1+t\alpha_2+(2-t)\alpha_3,\quad t\in\mathbb R}.
  $$

所以能否表示只取决于 $b=2$，而 $a$ 决定表示是否唯一。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 秋冬线性代数周二班第二次小测，第九节第1题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;小测&quot;], &quot;tags&quot;: [&quot;线性无关&quot;], &quot;title&quot;: &quot;标准正交基的小扰动&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 小测</div>

<h3>02. 标准正交基的小扰动</h3>

<div class="entry-tags">#线性无关</div>

```

设 $V$ 为 $n$ 维欧氏空间，$\varepsilon_1,\ldots,\varepsilon_n$ 为标准正交基，且向量 $\alpha_1,\ldots,\alpha_n$ 满足
$$
\|\varepsilon_i-\alpha_i\|<\frac1{\sqrt n},\quad i=1,\ldots,n.
$$
证明 $\alpha_1,\ldots,\alpha_n$ 线性无关。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

反设存在不全为0的实数 $c_i$，使 $\sum c_i\alpha_i=0$。由标准正交性，
$$
\left\|\sum c_i\varepsilon_i\right\|=\sqrt{\sum c_i^2}.
$$
另一方面，
$$
\begin{aligned}
\sqrt{\sum c_i^2}
&=\left\|\sum c_i(\varepsilon_i-\alpha_i)\right\|\\
&\le\sum |c_i|\|\varepsilon_i-\alpha_i\|\\
&<\frac1{\sqrt n}\sum |c_i|\\
&\le\frac1{\sqrt n}\sqrt n\sqrt{\sum c_i^2}
=\sqrt{\sum c_i^2}.
\end{aligned}
$$
最后一步使用 Cauchy–Schwarz 不等式，矛盾。故这些向量线性无关。

严格小于不能直接改成小于等于：令 $u=\sum\varepsilon_i$，取 $\alpha_i=\varepsilon_i-u/n$，则各扰动模长恰为 $1/\sqrt n$，但 $\sum\alpha_i=0$。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 秋冬线性代数周二班第二次小测，第九节第2题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;小测&quot;], &quot;tags&quot;: [&quot;线性方程组&quot;], &quot;title&quot;: &quot;从极大无关组反构方程组&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 小测</div>

<h3>03. 从极大无关组反构方程组</h3>

<div class="entry-tags">#线性方程组</div>

```

设
$$
\begin{aligned}
\alpha_1&=(1,2,0,1,2),&\alpha_2&=(2,4,0,2,4),\\
\alpha_3&=(2,0,1,-2,1),&\alpha_4&=(0,3,1,3,4).
\end{aligned}
$$
1. 求一个极大线性无关组，并将其他向量用它线性表示。
2. 求一个以该极大线性无关组为基础解系的齐次线性方程组。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

将向量作为列排成矩阵，其行最简形为
$$
\begin{pmatrix}1&2&0&0\\0&0&1&0\\0&0&0&1\\0&0&0&0\\0&0&0&0\end{pmatrix}.
$$
主元列是第1、3、4列，故可取 $\boxed{\alpha_1,\alpha_3,\alpha_4}$，且 $\alpha_2=2\alpha_1$。

设系数行向量为 $r$，需要 $r\alpha_1^T=r\alpha_3^T=r\alpha_4^T=0$。解得这类行向量的一组基为 $(1,-1,0,1,0)$、$(0,-1,-1,0,1)$。因此可取方程组
$$
\boxed{\begin{cases}x_1-x_2+x_4=0,\\-x_2-x_3+x_5=0.\end{cases}}
$$
系数矩阵两行线性无关，秩为2，解空间维数为 $5-2=3$。三个选定向量的转置均为解且线性无关，故恰好构成基础解系。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 秋冬线性代数周二班第二次小测，第十节第1题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;小测&quot;], &quot;tags&quot;: [&quot;线性无关&quot;], &quot;title&quot;: &quot;非正互内积与线性无关性&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 小测</div>

<h3>04. 非正互内积与线性无关性</h3>

<div class="entry-tags">#线性无关</div>

```

设 $\alpha\ne0$ 为 $n$ 维欧氏空间中的向量，$\alpha_1,\ldots,\alpha_n$ 满足
$$
(\alpha_i,\alpha)>0\quad(1\le i\le n),\qquad
(\alpha_i,\alpha_j)\le0\quad(i\ne j).
$$
证明 $\alpha_1,\ldots,\alpha_n$ 线性无关。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

假设 $\sum c_i\alpha_i=0$ 为非平凡线性关系。若非零系数同号，与 $\alpha$ 取内积便得到非零同号数之和为0，矛盾。因此系数必同时有正有负。

令 $P=\{i:c_i>0\}$、$N=\{j:c_j<0\}$，移项得
$$
v=\sum_{i\in P}c_i\alpha_i=\sum_{j\in N}(-c_j)\alpha_j.
$$
两边交叉取内积，由 $i\ne j$ 时内积非正，得到
$$
\|v\|^2=\sum_{i\in P,j\in N}c_i(-c_j)(\alpha_i,\alpha_j)\le0.
$$
所以 $v=0$。但 $(v,\alpha)=\sum_{i\in P}c_i(\alpha_i,\alpha)>0$，矛盾。故不存在非平凡线性关系，向量组线性无关。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 秋冬线性代数周二班第二次小测，第十节第2题</p>

```

:::

```{=html}

<details id="discussion-2026-12-17" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-17/" data-comment-date="2026-12-17" data-comment-title="每日好题 · 2026-12-17">

<summary>discussion/ <span>2026-12-17 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-16"}

## 2026-12-16 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;图算法&quot;], &quot;tags&quot;: [&quot;Prim&quot;, &quot;Dijkstra&quot;, &quot;最小生成树&quot;], &quot;title&quot;: &quot;Prim 与 Dijkstra：两棵树为何不同&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 图算法</div>

<h3>01. Prim 与 Dijkstra：两棵树为何不同</h3>

<div class="entry-tags">#Prim · #Dijkstra · #最小生成树</div>

```

有一个无向加权图，顶点为 `S、A、B`，边为 `SA:2、SB:3、AB:2`。

1. 从 `S` 出发运行 Prim，写出最小生成树及总权重。
2. 从 `S` 出发运行 Dijkstra，写出距离和前驱边组成的最短路径树。
3. 最小生成树与最短路径树是否相同？用本图解释两个算法的优化目标为何不同。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

Prim 每次比较跨越树内、树外的单条边权：

| 已选顶点 | 下一条选边 | 累计权重 |
|---|---|---|
| S | SA，2 | 2 |
| S、A | AB，2 | 4 |

因此最小生成树为 $\{SA,AB\}$，总权重为 $\boxed4$。三棵可能的生成树权重分别为 $2+2=4$、$2+3=5$、$3+2=5$，也验证了最优性。

Dijkstra 比较从源点出发的累计距离。先从 `S` 松弛，得到 $d(A)=2,d(B)=3$。`A` 定案后，经 `A` 到 `B` 的候选距离为 $2+2=4>3$，不更新。因此
$$
\boxed{d(S)=0,\quad d(A)=2,\quad d(B)=3}.
$$
前驱为 `parent[A]=S、parent[B]=S`，最短路径树为 $\{SA,SB\}$，边权总和为5。

两棵树不同：

- 最小生成树使连通全部顶点所选边的总权重最小。在该树中，`S→A→B` 长度为4，并不是原图中 `S` 到 `B` 的最短路径。
- 最短路径树保证源点到每个顶点的树上路径都是原图最短路径；它不要求所选边权之和最小。

这里 Prim 的堆键是单条边权，Dijkstra 的堆键是源点累计距离。虽然都使用贪心和优先队列，两者维护的量不同，不能直接互换。

```{=html}

</div></details>

<p class="problem-source">来源：根据 FIP W14 图算法自编</p>

```

:::

```{=html}

<details id="discussion-2026-12-16" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-16/" data-comment-date="2026-12-16" data-comment-title="每日好题 · 2026-12-16">

<summary>discussion/ <span>2026-12-16 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-15"}

## 2026-12-15 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;图算法&quot;], &quot;tags&quot;: [&quot;Dijkstra&quot;, &quot;松弛&quot;, &quot;懒删除&quot;], &quot;title&quot;: &quot;Dijkstra：首次入堆为何不能定案&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 图算法</div>

<h3>01. Dijkstra：首次入堆为何不能定案</h3>

<div class="entry-tags">#Dijkstra · #松弛 · #懒删除</div>

```

给定非负权有向图，邻接表为：
```python
graph = {
    'S': {'A': 8, 'B': 2},
    'A': {'T': 1},
    'B': {'A': 1, 'T': 10},
    'T': {},
}
```
1. 从 `S` 出发执行 Dijkstra，写出各顶点定案顺序、最终距离及到 `T` 的最短路径。
2. 有人把顶点在第一次入堆时就标记为已访问，并拒绝后续更新。这样会得到什么错误结果？
3. 使用 `heapq` 编写允许重复入堆、跳过过时条目的最短路函数。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

初始只有 `S` 的距离为0。逐轮松弛如下：

| 弹出的有效条目 | A | B | T |
|---|---|---|---|
| `(0, 'S')` | 8 | 2 | $\infty$ |
| `(2, 'B')` | 3 | 2 | 12 |
| `(3, 'A')` | 3 | 2 | 4 |
| `(4, 'T')` | 3 | 2 | 4 |

定案顺序为 `S、B、A、T`；最终距离为 `S:0、B:2、A:3、T:4`。最短路径为 `S→B→A→T`，总权重 $2+1+1=4$。

首次入堆时，`A` 的暂定距离是8，但 `B` 随后能将其改进为3。如果第一次入堆就禁止更新，`A` 会被错误地固定为8；`T` 又会在处理 `B` 时被固定为12，后续的改进也被拒绝，最终错误返回12。

```python
import heapq

def shortest_paths(graph, start):
    dist = {u: float('inf') for u in graph}
    dist[start] = 0
    parent = {start: None}
    heap = [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        for v, w in graph[u].items():
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                parent[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, parent
```

更新距离时直接加入新记录，堆里旧的 `(8, 'A')` 和 `(12, 'T')` 不必立即删除；它们弹出时与最新 `dist` 不符，会被跳过。非负边权保证有效最小距离条目弹出时，该距离已是最短距离。

邻接表和懒删除堆实现的时间复杂度可写为 $O(|V|+|E|\log(|E|+1))$，额外空间为 $O(|V|+|E|)$。

```{=html}

</div></details>

<p class="problem-source">来源：根据 FIP W14 图算法自编</p>

```

:::

```{=html}

<details id="discussion-2026-12-15" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-15/" data-comment-date="2026-12-15" data-comment-title="每日好题 · 2026-12-15">

<summary>discussion/ <span>2026-12-15 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-14"}

## 2026-12-14 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;向量组&quot;], &quot;tags&quot;: [&quot;Gram矩阵&quot;, &quot;核空间&quot;, &quot;极大线性无关组&quot;], &quot;title&quot;: &quot;Gram 矩阵保留列向量的线性关系&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 向量组</div>

<h3>01. Gram 矩阵保留列向量的线性关系</h3>

<div class="entry-tags">#Gram矩阵 · #核空间 · #极大线性无关组</div>

```

设 $A$ 为 $n$ 阶实矩阵。证明：$A$ 的前 $r$ 列是其列向量组的一个极大线性无关组，当且仅当 $A^TA$ 的前 $r$ 列是其列向量组的一个极大线性无关组。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

记 $A=(\alpha_1,\ldots,\alpha_n)$，$A^TA=(\beta_1,\ldots,\beta_n)$。

先证明两矩阵有相同的核空间。若 $Ax=0$，显然 $A^TAx=0$；反之，若 $A^TAx=0$，则
$$
0=x^TA^TAx=\|Ax\|^2,
$$
从而 $Ax=0$。所以对任意系数 $c_1,\ldots,c_n$，
$$
\sum_{i=1}^n c_i\alpha_i=0
\quad\Longleftrightarrow\quad
\sum_{i=1}^n c_i\beta_i=0.
$$
因此两组列向量的线性关系完全相同。

1. 令 $c_{r+1}=\cdots=c_n=0$，可知前 $r$ 个 $\alpha_i$ 线性无关，当且仅当前 $r$ 个 $\beta_i$ 线性无关。
2. 对每个 $j>r$，关系 $\alpha_j=\sum_{i=1}^r d_i\alpha_i$ 等价于 $\beta_j=\sum_{i=1}^r d_i\beta_i$，且可以使用同一组系数。

于是前 $r$ 列的无关性和对其余各列的生成性同时保留，命题得证。

关键是证明 $\ker(A^TA)=\ker A$；单独使用 $r(A^TA)=r(A)$，不足以直接确定指定的前 $r$ 列是否是极大线性无关组。

```{=html}

</div></details>

<p class="problem-source">来源：2026 年春夏线性代数第二次小测，汪国军班周二、周三班第1题</p>

```

:::

```{=html}

<details id="discussion-2026-12-14" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-14/" data-comment-date="2026-12-14" data-comment-title="每日好题 · 2026-12-14">

<summary>discussion/ <span>2026-12-14 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-13"}

## 2026-12-13 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;换元积分&quot;, &quot;有理函数&quot;], &quot;title&quot;: &quot;四次分母积分：拆成两个换元&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>01. 四次分母积分：拆成两个换元</h3>

<div class="entry-tags">#换元积分 · #有理函数</div>

```

计算
$$
\int\frac{dx}{1+x^4}.
$$
提示：分别考虑分子为 $1+x^2$ 和 $1-x^2$ 的两个积分。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

记原积分为 $I$，利用 $2=(1+x^2)+(1-x^2)$，得
$$
2I=\int\frac{1+x^2}{1+x^4}\,dx+\int\frac{1-x^2}{1+x^4}\,dx.
$$
当 $x\ne0$ 时，分别令 $u=x-1/x$、$v=x+1/x$，得到
$$
\int\frac{1+x^2}{1+x^4}\,dx=\int\frac{du}{u^2+2},\qquad
\int\frac{1-x^2}{1+x^4}\,dx=-\int\frac{dv}{v^2-2}.
$$
因此在不跨越零点的区间上可得
$$
I=\frac1{2\sqrt2}\arctan\frac{x-1/x}{\sqrt2}
+\frac1{4\sqrt2}\ln\frac{x^2+\sqrt2x+1}{x^2-\sqrt2x+1}+C.
$$
将反正切项改写成在整个实轴连续的形式，得到
$$
\boxed{\begin{aligned}
I={}&\frac1{4\sqrt2}\ln\frac{x^2+\sqrt2x+1}{x^2-\sqrt2x+1}\\
&+\frac1{2\sqrt2}\left[\arctan(\sqrt2x+1)+\arctan(\sqrt2x-1)\right]+C.
\end{aligned}}
$$
两个二次式恒正，最后的表达式在整个实轴有定义。直接求导即可验证其导数为 $1/(1+x^4)$。

```{=html}

</div></details>

<p class="problem-source">来源：2025–2026 学年秋冬微积分甲 I 第二次小测，zzy班第3题</p>

```

:::

```{=html}

<details id="discussion-2026-12-13" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-13/" data-comment-date="2026-12-13" data-comment-title="每日好题 · 2026-12-13">

<summary>discussion/ <span>2026-12-13 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-12"}

## 2026-12-12 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不等式&quot;], &quot;tags&quot;: [&quot;辅助函数&quot;, &quot;单调性&quot;, &quot;极限&quot;], &quot;title&quot;: &quot;对数不等式与最佳常数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不等式</div>

<h3>01. 对数不等式与最佳常数</h3>

<div class="entry-tags">#辅助函数 · #单调性 · #极限</div>

```

证明：对任意 $x>0$，
$$
(x^2-1)\ln x\ge2(x-1)^2.
$$
并证明右侧的常数 $2$ 不能再增大。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令
$$
h(x)=\ln x-\frac{2(x-1)}{x+1}.
$$
则 $h(1)=0$，且
$$
h'(x)=\frac{(x-1)^2}{x(x+1)^2}\ge0.
$$
因此当 $x>1$ 时 $h(x)>0$，当 $0<x<1$ 时 $h(x)<0$。于是
$$
(x^2-1)h(x)\ge0,
$$
展开即得所需不等式，等号仅在 $x=1$ 成立。

若对所有 $x>0$ 都有 $(x^2-1)\ln x\ge C(x-1)^2$，则当 $x\ne1$ 时
$$
C\le\frac{(x+1)\ln x}{x-1}.
$$
令 $x\to1$，利用 $\ln x\sim x-1$ 得 $C\le2$。所以最佳常数为 $\boxed2$。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年微积分第二次小测叶兴德班B卷第5题（附最佳常数追问）</p>

```

:::

```{=html}

<details id="discussion-2026-12-12" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-12/" data-comment-date="2026-12-12" data-comment-title="每日好题 · 2026-12-12">

<summary>discussion/ <span>2026-12-12 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-11"}

## 2026-12-11 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;积分不等式&quot;], &quot;tags&quot;: [&quot;积分不等式&quot;, &quot;导数&quot;, &quot;辅助函数&quot;], &quot;title&quot;: &quot;两次构造差函数证明积分不等式&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 积分不等式</div>

<h3>01. 两次构造差函数证明积分不等式</h3>

<div class="entry-tags">#积分不等式 · #导数 · #辅助函数</div>

```

设函数 $f$ 在 $[0,1]$ 上可微，$f(0)=0$，且对任意 $x\in(0,1)$，都有 $0<f'(x)<1$。证明

$$
\left(\int_0^1 f(x)\,dx\right)^2>\int_0^1 f^3(x)\,dx.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由拉格朗日中值定理，对任意 $x\in(0,1]$，存在 $\xi\in(0,x)$，使得

$$
f(x)=f'(\xi)x>0.
$$

记 $A(x)=\int_0^x f(t)\,dt$。先比较 $2A(x)$ 与 $f^2(x)$，令

$$
H(x)=2A(x)-f^2(x).
$$

有 $H(0)=0$，且对 $0<x<1$，

$$
H'(x)=2f(x)-2f(x)f'(x)
=2f(x)\bigl(1-f'(x)\bigr)>0.
$$

因此 $H(x)>0$（$0<x\le1$）。再构造题目两边之差

$$
G(x)=A^2(x)-\int_0^x f^3(t)\,dt.
$$

由 $G(0)=0$ 以及

$$
\begin{aligned}
G'(x)
&=2A(x)f(x)-f^3(x)\\
&=f(x)\bigl(2A(x)-f^2(x)\bigr)\\
&=f(x)H(x)>0,
\end{aligned}
$$

可得 $G(1)>G(0)=0$，即

$$
\boxed{\left(\int_0^1 f(x)\,dx\right)^2>\int_0^1 f^3(x)\,dx}.
$$

关键在于先对目标差函数求导，发现还需证明 $2\int_0^x f(t)\,dt>f^2(x)$，再构造一层辅助函数，用 $0<f'(x)<1$ 确定其导数符号。

```{=html}

</div></details>

<p class="problem-source">来源：2025–2026 学年秋冬微积分甲 I 第二次小测，zzy班第5题</p>

```

:::

```{=html}

<details id="discussion-2026-12-11" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-11/" data-comment-date="2026-12-11" data-comment-title="每日好题 · 2026-12-11">

<summary>discussion/ <span>2026-12-11 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-10"}

## 2026-12-10 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;搜索&quot;], &quot;tags&quot;: [&quot;多源BFS&quot;, &quot;网格&quot;, &quot;边界扩展&quot;], &quot;title&quot;: &quot;洛谷 B3772 · 沙滩面积&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 搜索</div>

<h3>01. 洛谷 B3772 · 沙滩面积</h3>

<div class="entry-tags">#多源BFS · #网格 · #边界扩展</div>

```

给定 $n$ 行 $m$ 列网格，`#` 为水域，`.` 为陆地。与任意水域的曼哈顿距离不超过 $k$ 的陆地均属于沙滩，求沙滩格子总数。照片外全部为陆地，也要计入答案。

输入首行为 $n,m,k$，随后为网格。输出沙滩格子数。数据范围为 $1\le n,m\le100$、$1\le k\le10$。

[查看原题](https://www.luogu.com.cn/problem/B3772)

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

### 多源BFS

把所有水域同时作为距离0的起点入队，向四个方向扩展。一个格子首次被发现时，其距离就是到最近水域的最少步数。只扩展到距离 $k$，每个新发现的陆地计数一次。

照片外也可能形成沙滩，因此上下左右各补 $k$ 层陆地，原格子坐标整体平移 $k$。更远的位置与所有原水域的距离都超过 $k$，无需继续扩展。

所有水域预先标记为0，因此后续首次发现的格子全部是陆地。入队即标记，重叠沙滩只计一次；水域本身不计入。

### Python实现

```python
from collections import deque
import sys

def beach_area(grid, k):
    n, m = len(grid), len(grid[0])
    rows, cols = n + 2 * k, m + 2 * k
    distance = [[-1] * cols for _ in range(rows)]
    queue = deque()
    for r in range(n):
        for c in range(m):
            if grid[r][c] == "#":
                nr, nc = r + k, c + k
                distance[nr][nc] = 0
                queue.append((nr, nc))
    answer = 0
    while queue:
        r, c = queue.popleft()
        if distance[r][c] == k:
            continue
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and distance[nr][nc] == -1):
                distance[nr][nc] = distance[r][c] + 1
                answer += 1
                queue.append((nr, nc))
    return answer

def main():
    n, m, k = map(int, sys.stdin.buffer.readline().split())
    grid = [sys.stdin.buffer.readline().decode().strip() for _ in range(n)]
    print(beach_area(grid, k))

if __name__ == "__main__":
    main()
```

设扩展后共有 $N=(n+2k)(m+2k)$ 个格子，建表和BFS的时间为 $O(N)$，额外空间为 $O(N)$。

### 自测

```text
输入
1 1 2
#

输出
12
```

中心水域不计，距离1有4格，距离2有8格，共12格。若只在照片内部搜索，会漏掉全部沙滩。

```{=html}

</div></details>

<p class="problem-source">来源：洛谷 B3772 [信息与未来 2022] 沙滩面积</p>

```

:::

```{=html}

<details id="discussion-2026-12-10" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-10/" data-comment-date="2026-12-10" data-comment-title="每日好题 · 2026-12-10">

<summary>discussion/ <span>2026-12-10 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-09"}

## 2026-12-09 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;积分不等式&quot;], &quot;tags&quot;: [&quot;微积分基本定理&quot;, &quot;积分估计&quot;, &quot;绝对值&quot;], &quot;title&quot;: &quot;两端为零的函数与导数最大值的积分估计&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 积分不等式</div>

<h3>01. 两端为零的函数与导数最大值的积分估计</h3>

<div class="entry-tags">#微积分基本定理 · #积分估计 · #绝对值</div>

```

设 $a<b$，函数 $f$ 在 $[a,b]$ 上有连续导数，且 $f(a)=f(b)=0$。证明
$$
\max_{a\le x\le b}|f'(x)|
\ge \frac{4}{(b-a)^2}\int_a^b|f(x)|\,dx.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令
$$
M=\max_{a\le x\le b}|f'(x)|.
$$
由 $f(a)=0$ 和微积分基本定理，对任意 $x\in[a,b]$，
$$
|f(x)|=\left|\int_a^x f'(t)\,dt\right|
\le\int_a^x|f'(t)|\,dt
\le M(x-a).
$$
同理由 $f(b)=0$，
$$
|f(x)|=\left|-\int_x^b f'(t)\,dt\right|
\le\int_x^b|f'(t)|\,dt
\le M(b-x).
$$
故
$$
|f(x)|\le M\min\{x-a,b-x\}.
$$
令 $c=(a+b)/2$，在中点处分段积分，得到
$$
\begin{aligned}
\int_a^b|f(x)|\,dx
&\le M\int_a^c(x-a)\,dx
 +M\int_c^b(b-x)\,dx\\
&=\frac{M(b-a)^2}{8}+\frac{M(b-a)^2}{8}\\
&=\frac{M(b-a)^2}{4}.
\end{aligned}
$$
移项即得
$$
\boxed{\max_{a\le x\le b}|f'(x)|
\ge\frac{4}{(b-a)^2}\int_a^b|f(x)|\,dx}.
$$

两个端点条件分别控制左、右两侧，取较小的上界后，积分区域对应底为 $b-a$、高为 $M(b-a)/2$ 的三角形，其面积为 $M(b-a)^2/4$。

```{=html}

</div></details>

<p class="problem-source">来源：微积分笔记第14题</p>

```

:::

```{=html}

<details id="discussion-2026-12-09" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-09/" data-comment-date="2026-12-09" data-comment-title="每日好题 · 2026-12-09">

<summary>discussion/ <span>2026-12-09 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-08"}

## 2026-12-08 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;搜索&quot;], &quot;tags&quot;: [&quot;BFS&quot;, &quot;迷宫&quot;, &quot;程序输出&quot;], &quot;title&quot;: &quot;BFS中的最短距离与已发现格子数&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 搜索</div>

<h3>01. BFS中的最短距离与已发现格子数</h3>

<div class="entry-tags">#BFS · #迷宫 · #程序输出</div>

```

写出下面程序的全部输出，说明两个数字各自的含义，并解释为什么在入队时标记 `visited`。

```python
from collections import deque

maze = ["S..", ".#.", "..E"]
directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
queue = deque([(0, 0, 0)])
visited = {(0, 0)}

while queue:
    r, c, distance = queue.popleft()
    if maze[r][c] == "E":
        print(distance)
        print(len(visited))
        break
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if (0 <= nr < 3 and 0 <= nc < 3
                and maze[nr][nc] != "#" and (nr, nc) not in visited):
            visited.add((nr, nc))
            queue.append((nr, nc, distance + 1))
```

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

```text
4
8
```

第一行是从起点到终点的最少步数。每次移动一格且代价相同，BFS按距离递增处理格子，首次取出终点时距离为4。

第二行是终点取出时已发现的格子数，包含起点和终点。它统计的是 `visited` 中的元素，包含两侧路线上的格子，不能用来代替路径长度。

| 出队格子 | 距离 | 本轮新发现的格子 |
|---|---|---|
| `(0,0)` | 0 | `(0,1)、(1,0)` |
| `(0,1)` | 1 | `(0,2)` |
| `(1,0)` | 1 | `(2,0)` |
| `(0,2)` | 2 | `(1,2)` |
| `(2,0)` | 2 | `(2,1)` |
| `(1,2)` | 3 | `(2,2)` |
| `(2,1)` | 3 | 无 |
| `(2,2)` | 4 | 到达终点，结束 |

终点既可从 `(1,2)` 到达，也可从 `(2,1)` 到达。入队时立即标记，使后一个前驱不会再次把终点入队。每个格子最多入队一次。

若只在出队时标记，就可能把同一格子重复加入队列，还需额外处理重复状态。若要恢复具体最短路线，可在首次发现格子时记录其前驱，再从终点逆向追溯。

```{=html}

</div></details>

<p class="problem-source">来源：根据 FIP W13 搜索与回溯自编</p>

```

:::

```{=html}

<details id="discussion-2026-12-08" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-08/" data-comment-date="2026-12-08" data-comment-title="每日好题 · 2026-12-08">

<summary>discussion/ <span>2026-12-08 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-07"}

## 2026-12-07 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;堆&quot;], &quot;tags&quot;: [&quot;heapq&quot;, &quot;程序输出&quot;, &quot;Top K&quot;], &quot;title&quot;: &quot;用最小堆维护数据流中的前三大元素&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 堆</div>

<h3>01. 用最小堆维护数据流中的前三大元素</h3>

<div class="entry-tags">#heapq · #程序输出 · #Top K</div>

```

写出下面程序的全部输出，并解释为什么最后的堆中保留了最大的三个元素。

```python
import heapq

heap = []
for x in [4, 1, 7, 3, 9, 2]:
    if len(heap) < 3:
        heapq.heappush(heap, x)
    else:
        heapq.heappushpop(heap, x)
    print(heap[0])
print(sorted(heap))
```

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

```text
4
1
1
3
4
4
[4, 7, 9]
```

前三次插入后，堆包含4、1、7，堆顶为1。此后每次 `heappushpop` 都将新值与已有三个值合在一起，删除其中的最小值，继续保留最大的三个值。

| 新值 | 保留的元素（升序） | 堆顶 |
|---|---|---|
| 4 | `[4]` | 4 |
| 1 | `[1,4]` | 1 |
| 7 | `[1,4,7]` | 1 |
| 3 | `[3,4,7]` | 3 |
| 9 | `[4,7,9]` | 4 |
| 2 | `[4,7,9]` | 4 |

堆满后，堆顶是当前前三大元素中最小的一个，即第三大元素。最后的 `sorted(heap)` 返回升序列表。

`heappushpop` 会把新值也纳入最小值比较。最后读入2时，2被弹出，堆保持原有元素。若改用 `heapreplace`，则会先删除原堆顶4，再放入2，无法保持前三大元素。

推广到前 $k$ 大元素，维护大小至多为 $k$ 的小根堆，处理 $n$ 个元素的时间为 $O(n\log k)$，额外空间为 $O(k)$；重复值按出现次数保留。

```{=html}

</div></details>

<p class="problem-source">来源：根据 FIP 堆与优先队列内容自编</p>

```

:::

```{=html}

<details id="discussion-2026-12-07" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-07/" data-comment-date="2026-12-07" data-comment-title="每日好题 · 2026-12-07">

<summary>discussion/ <span>2026-12-07 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-06"}

## 2026-12-06 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;分部积分&quot;, &quot;三角代换&quot;], &quot;title&quot;: &quot;三次幂乘反余弦的积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>01. 三次幂乘反余弦的积分</h3>

<div class="entry-tags">#分部积分 · #三角代换</div>

```

计算 $\int x^3\arccos x\,dx$（$|x|<1$）。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

分部积分得
$$
I=\frac{x^4}{4}\arccos x+\frac14\int\frac{x^4}{\sqrt{1-x^2}}\,dx.
$$
令 $x=\sin t$，$t\in(-\pi/2,\pi/2)$，则后一积分成为 $\int\sin^4t\,dt$。由降幂公式
$$
\sin^4t=\frac{3-4\cos2t+\cos4t}{8},
$$
积分并代回 $t=\arcsin x$，得
$$
\boxed{I=\frac{x^4}{4}\arccos x+\frac{3}{32}\arcsin x-\frac{x(3+2x^2)\sqrt{1-x^2}}{32}+C}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《吉米多维奇数学分析习题集》第 1805 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵多项式&quot;], &quot;tags&quot;: [&quot;Krylov 子空间&quot;, &quot;最小多项式&quot;, &quot;带余除法&quot;], &quot;title&quot;: &quot;向量最小多项式的整除性质&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵多项式</div>

<h3>02. 向量最小多项式的整除性质</h3>

<div class="entry-tags">#Krylov 子空间 · #最小多项式 · #带余除法</div>

```

设 $A\in\mathbb F^{n\times n}$，$b\ne0$。记 $p_b(t)$ 为满足 $p_b(A)b=0$ 的首一非零多项式中次数最低者。证明对任意 $q(t)\in\mathbb F[t]$，有 $q(A)b=0$ 当且仅当 $p_b(t)\mid q(t)$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

若 $p_b\mid q$，写 $q=p_bh$，则 $q(A)b=h(A)p_b(A)b=0$。

反过来，若 $q(A)b=0$，对 $q$ 用多项式带余除法写成
$$q(t)=h(t)p_b(t)+r(t),\qquad r=0\ \text{或}\ \deg r<\deg p_b.$$
代入 $A$ 并作用于 $b$，得到 $r(A)b=q(A)b-h(A)p_b(A)b=0$。若 $r\ne0$，将其除以首项系数，就得到次数低于 $p_b$ 的首一零化多项式，与最小性矛盾。因此 $r=0$，即 $p_b\mid q$。

```{=html}

</div></details>

<p class="problem-source">来源：近期关于 Krylov 子空间与向量最小多项式的提问 · 自编整理</p>

```

:::

```{=html}

<details id="discussion-2026-12-06" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-06/" data-comment-date="2026-12-06" data-comment-title="每日好题 · 2026-12-06">

<summary>discussion/ <span>2026-12-06 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-05"}

## 2026-12-05 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;线性空间&quot;], &quot;tags&quot;: [&quot;Krylov 子空间&quot;, &quot;矩阵多项式&quot;], &quot;title&quot;: &quot;Krylov 子空间的多项式表示&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 线性空间</div>

<h3>01. Krylov 子空间的多项式表示</h3>

<div class="entry-tags">#Krylov 子空间 · #矩阵多项式</div>

```

设 $A\in\mathbb F^{n\times n}$、$b\in\mathbb F^n$、$m\ge1$，定义 $\mathcal K_m(A,b)=\operatorname{span}\{b,Ab,\ldots,A^{m-1}b\}$。证明：$\mathcal K_m(A,b)=\{p(A)b:p\in\mathbb F[t],\deg p<m\}$，其中零多项式也计入右边。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

任取 $v\in\mathcal K_m(A,b)$，依张成的定义，存在 $c_0,\ldots,c_{m-1}\in\mathbb F$，使
$$v=\sum_{k=0}^{m-1}c_kA^kb.$$
令 $p(t)=\sum_{k=0}^{m-1}c_kt^k$，则 $\deg p<m$（零多项式按约定计入），且 $v=p(A)b$。这证明左边包含于右边。

反之，对任一次数小于 $m$ 的 $p(t)$，写成 $p(t)=\sum_{k=0}^{m-1}c_kt^k$，便有 $p(A)b=\sum_{k=0}^{m-1}c_kA^kb\in\mathcal K_m(A,b)$。故两集合相等。

```{=html}

</div></details>

<p class="problem-source">来源：今日关于 Krylov 子空间的提问 · 自编整理</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;线性空间&quot;], &quot;tags&quot;: [&quot;Krylov 子空间&quot;, &quot;最小多项式&quot;, &quot;维数&quot;], &quot;title&quot;: &quot;Krylov 子空间何时停止增长&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 线性空间</div>

<h3>02. Krylov 子空间何时停止增长</h3>

<div class="entry-tags">#Krylov 子空间 · #最小多项式 · #维数</div>

```

设 $b\ne0$，令 $r$ 为使 $b,Ab,\ldots,A^rb$ 线性相关的最小正整数。证明对任意 $m\ge1$，$\dim\mathcal K_m(A,b)=\min(m,r)$，并说明 $\mathcal K_r(A,b)=\mathcal K_{r+1}(A,b)$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $r$ 的最小性，$b,Ab,\ldots,A^{r-1}b$ 线性无关，故 $m\le r$ 时维数为 $m$。又有
$$A^rb=c_0b+c_1Ab+\cdots+c_{r-1}A^{r-1}b.$$
对等式两边反复作用 $A$，归纳得所有 $A^kb$（$k\ge r$）均属于 $\operatorname{span}\{b,\ldots,A^{r-1}b\}$。因此 $m\ge r$ 时 Krylov 子空间始终等于这一 $r$ 维空间，特别有 $\mathcal K_r=\mathcal K_{r+1}$。两种情形合并即得结论。

```{=html}

</div></details>

<p class="problem-source">来源：今日关于 Krylov 子空间的提问 · 自编延伸</p>

```

:::

```{=html}

<details id="discussion-2026-12-05" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-05/" data-comment-date="2026-12-05" data-comment-title="每日好题 · 2026-12-05">

<summary>discussion/ <span>2026-12-05 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-04"}

## 2026-12-04 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;分部积分&quot;, &quot;反三角函数&quot;], &quot;title&quot;: &quot;反正弦函数的分部积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>01. 反正弦函数的分部积分</h3>

<div class="entry-tags">#分部积分 · #反三角函数</div>

```

计算 $\int\arcsin x\,dx$（$|x|<1$）。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

取 $u=\arcsin x$，$dv=dx$，则
$$
\int\arcsin x\,dx=x\arcsin x-\int\frac{x}{\sqrt{1-x^2}}\,dx.
$$
令 $t=1-x^2$，后一个积分为 $-\sqrt{1-x^2}$。故
$$
\boxed{\int\arcsin x\,dx=x\arcsin x+\sqrt{1-x^2}+C}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《吉米多维奇数学分析习题集》第 1803 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;分部积分&quot;, &quot;有理函数&quot;], &quot;title&quot;: &quot;对数比值与多项式的积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>02. 对数比值与多项式的积分</h3>

<div class="entry-tags">#分部积分 · #有理函数</div>

```

计算 $\int x^2\ln\frac{1-x}{1+x}\,dx$（$-1<x<1$）。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

记 $L=\ln\frac{1-x}{1+x}$，则 $L'=-2/(1-x^2)$。分部积分得
$$
I=\frac{x^3}{3}L+\frac23\int\frac{x^3}{1-x^2}\,dx.
$$
由 $x^3/(1-x^2)=-x+x/(1-x^2)$，可得
$$
\boxed{I=\frac{x^3}{3}\ln\frac{1-x}{1+x}-\frac{x^2}{3}-\frac13\ln(1-x^2)+C}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《吉米多维奇数学分析习题集》第 1814 题</p>

```

:::

```{=html}

<details id="discussion-2026-12-04" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-04/" data-comment-date="2026-12-04" data-comment-title="每日好题 · 2026-12-04">

<summary>discussion/ <span>2026-12-04 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-03"}

## 2026-12-03 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;分部积分&quot;, &quot;反正切&quot;], &quot;title&quot;: &quot;反正切平方的分部积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>01. 反正切平方的分部积分</h3>

<div class="entry-tags">#分部积分 · #反正切</div>

```

计算 $\int x(\arctan x)^2\,dx$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $t=\arctan x$。分部积分得
$$
I=\frac{x^2}{2}t^2-\int\frac{x^2t}{1+x^2}\,dx
=\frac{x^2}{2}t^2-\int t\,dx+\int\frac{t}{1+x^2}\,dx.
$$
其中 $\int t\,dx=xt-\frac12\ln(1+x^2)$，而 $\int t(1+x^2)^{-1}dx=\frac12t^2$。故
$$
\boxed{I=\frac{1+x^2}{2}(\arctan x)^2-x\arctan x+\frac12\ln(1+x^2)+C}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《吉米多维奇数学分析习题集》第 1813 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;分部积分&quot;, &quot;根式积分&quot;], &quot;title&quot;: &quot;二次根式积分的递推化简&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>02. 二次根式积分的递推化简</h3>

<div class="entry-tags">#分部积分 · #根式积分</div>

```

设 $a>0$，计算 $\int x^2\sqrt{a^2+x^2}\,dx$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $I=\int x^2\sqrt{a^2+x^2}\,dx$。分部积分，取 $u=\sqrt{a^2+x^2}$，$dv=x^2dx$，得
$$
I=\frac{x^3}{3}\sqrt{a^2+x^2}-\frac13\int\frac{x^4}{\sqrt{a^2+x^2}}\,dx.
$$
也可用 $x^2=(a^2+x^2)-a^2$ 与根式的标准积分化简，得到
$$
\boxed{I=\frac{x(2x^2+a^2)\sqrt{a^2+x^2}}8-\frac{a^4}8\ln\!\left|x+\sqrt{a^2+x^2}\right|+C}.
$$
对右式求导即为 $x^2\sqrt{a^2+x^2}$。

```{=html}

</div></details>

<p class="problem-source">来源：《吉米多维奇数学分析习题集》第 1820 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;分部积分&quot;, &quot;三角恒等式&quot;], &quot;title&quot;: &quot;乘积积分中的原积分回代&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>03. 乘积积分中的原积分回代</h3>

<div class="entry-tags">#分部积分 · #三角恒等式</div>

```

计算 $\int x\sin^2x\,dx$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

利用 $\sin^2x=(1-\cos2x)/2$，
$$
I=\frac{x^2}{4}-\frac12\int x\cos2x\,dx.
$$
对后一个积分分部积分：$\int x\cos2x\,dx=\frac{x}{2}\sin2x+\frac14\cos2x$。因此
$$
\boxed{I=\frac{x^2}{4}-\frac{x\sin2x}{4}-\frac{\cos2x}{8}+C}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《吉米多维奇数学分析习题集》第 1821 题</p>

```

:::

```{=html}

<details id="discussion-2026-12-03" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-03/" data-comment-date="2026-12-03" data-comment-title="每日好题 · 2026-12-03">

<summary>discussion/ <span>2026-12-03 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-02"}

## 2026-12-02 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;树&quot;], &quot;tags&quot;: [&quot;生成器&quot;, &quot;中序遍历&quot;, &quot;程序输出&quot;], &quot;title&quot;: &quot;中序生成器暂停后，树的修改何时生效&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 树</div>

<h3>01. 中序生成器暂停后，树的修改何时生效</h3>

<div class="entry-tags">#生成器 · #中序遍历 · #程序输出</div>

```

用列表 `[值, 左子树, 右子树]` 表示二叉树，空树为 `None`。写出下面程序的全部输出，并解释生成器暂停期间修改树的影响。遍历规则始终是左、根、右，修改后无需保持二叉搜索树性质。

```python
def inorder(node):
    if node is None:
        return
    yield from inorder(node[1])
    yield node[0]
    yield from inorder(node[2])

left = [2, [1, None, None], [3, None, None]]
root = [4, left, [6, None, None]]
g = inorder(root)
print(next(g))
left[0] = 20
left[2][0] = 30
print(next(g))
root[2] = [5, None, [7, None, None]]
print(list(g))
print(list(g))
```

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

```text
1
20
[30, 4, 5, 7]
[]
```

第一次 `next(g)` 递归到值为1的叶子，在 `yield node[0]` 处暂停。此时生成器并未提前保存后续遍历结果。

第二次 `next(g)` 完成叶子1的遍历，返回其父结点，然后读取该结点当前的值。由于 `left[0]` 已改成20，因此产出20。

执行 `list(g)` 时，生成器继续读取该结点的右子树，得到已修改的30。接着返回根，产出4，再读取根当前的右子树，依次产出5和7。因此得到 `[30, 4, 5, 7]`。

第二次 `list(g)` 面对已耗尽的同一个生成器，得到空列表。

生成器保存的是暂停位置和局部引用，后续执行到读取操作时才取得对应值。本例的修改都发生在有关值或子树尚未被读取之前。若需要固定的遍历结果，可先用 `list(inorder(root))` 完成遍历并保存结果。

```{=html}

</div></details>

<p class="problem-source">来源：根据 FIP 第二次小测复习内容自编</p>

```

:::

```{=html}

<details id="discussion-2026-12-02" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-02/" data-comment-date="2026-12-02" data-comment-title="每日好题 · 2026-12-02">

<summary>discussion/ <span>2026-12-02 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-12-01"}

## 2026-12-01 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;树&quot;], &quot;tags&quot;: [&quot;哈夫曼树&quot;, &quot;堆&quot;, &quot;贪心&quot;], &quot;title&quot;: &quot;最优合并与哈夫曼树的带权路径长度&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 树</div>

<h3>01. 最优合并与哈夫曼树的带权路径长度</h3>

<div class="entry-tags">#哈夫曼树 · #堆 · #贪心</div>

```

有五个文件，大小分别为 $2,3,7,9,12$。每次可以选择两个文件合并，合并代价等于两者大小之和，合并后的文件大小也等于该和。求把所有文件合并成一个文件的最小总代价，并写出一组最优合并步骤。

进一步说明该问题与哈夫曼树带权路径长度的关系，并用 Python 实现函数 `min_merge_cost(sizes)`。输入为非负整数序列，空序列或仅有一个文件时返回 $0$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

每次合并当前最小的两个文件。具体步骤如下。

| 步骤 | 合并 | 当前文件大小 |
|---|---|---|
| 1 | $2+3=5$ | $5,7,9,12$ |
| 2 | $5+7=12$ | $9,12,12$ |
| 3 | $9+12=21$ | $12,21$ |
| 4 | $12+21=33$ | $33$ |

因此最小总代价为
$$
\boxed{5+12+21+33=71}.
$$

把原文件作为叶子，每次合并产生一个父结点。叶子 $i$ 的大小 $w_i$ 在它的每个祖先对应的合并中各计入一次，因此总代价为
$$
\sum_i w_i d_i,
$$
其中 $d_i$ 为叶子深度。这正是带权路径长度 WPL。

在一棵最优的满二叉合并树中，可选择最深的一对兄弟叶子。通过交换叶子位置，可把最小的两个权重放到这两个位置而不增加 WPL。将它们收缩为权重等于两者之和的一个叶子，余下问题具有相同结构，且原代价等于收缩后的代价加上两者之和。因此可反复合并最小两项，得到哈夫曼贪心算法。同权时的选择可能不同，但最小总代价相同。

```python
import heapq

def min_merge_cost(sizes):
    heap = list(sizes)
    heapq.heapify(heap)
    total = 0
    while len(heap) > 1:
        merged = heapq.heappop(heap) + heapq.heappop(heap)
        total += merged
        heapq.heappush(heap, merged)
    return total

assert min_merge_cost([2, 3, 7, 9, 12]) == 71
assert min_merge_cost([]) == 0
assert min_merge_cost([12]) == 0
assert min_merge_cost([0, 0, 1]) == 1
```

建堆为 $O(n)$，共进行 $n-1$ 次合并，每次堆操作为 $O(\log n)$，总时间为 $O(n\log n)$，额外空间为 $O(n)$。复制输入后建堆，调用者的序列不会被修改。

```{=html}

</div></details>

<p class="problem-source">来源：根据 FIP W12 树的应用自编</p>

```

:::

```{=html}

<details id="discussion-2026-12-01" class="log-comments problem-discussion" data-comment-term="/problems/2026-12-01/" data-comment-date="2026-12-01" data-comment-title="每日好题 · 2026-12-01">

<summary>discussion/ <span>2026-12-01 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-30"}

## 2026-11-30 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;三角代换&quot;, &quot;部分分式&quot;], &quot;title&quot;: &quot;含二次根式与线性因子的积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>01. 含二次根式与线性因子的积分</h3>

<div class="entry-tags">#三角代换 · #部分分式</div>

```

计算 $\displaystyle\int \frac{x\,dx}{(1+x)\sqrt{1-x-x^2}}$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

设 $t=2x+1$，则 $1-x-x^2=(5-t^2)/4$，原积分化为
$$
\int\frac{t-1}{(t+1)\sqrt{5-t^2}}\,dt
=\int\frac{dt}{\sqrt{5-t^2}}-2\int\frac{dt}{(t+1)\sqrt{5-t^2}}.
$$
令 $t=\sqrt5\sin\theta$，再令 $u=\tan(\theta/2)$，则
$$
\int\frac{dt}{(t+1)\sqrt{5-t^2}}
=\int\frac{2\,du}{u^2+2\sqrt5u+1}
=\frac12\ln\left|\frac{u+\sqrt5-2}{u+\sqrt5+2}\right|+C.
$$
其中 $u=t/(\sqrt5+\sqrt{5-t^2})$。因此在定义域的每个连通区间上，原函数为
$$
\boxed{\arcsin\frac{2x+1}{\sqrt5}-\ln\left|\frac{u+\sqrt5-2}{u+\sqrt5+2}\right|+C,\quad u=\frac{2x+1}{\sqrt5+2\sqrt{1-x-x^2}}}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《微积分》（苏德矿等编）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;分部积分&quot;, &quot;反正切代换&quot;], &quot;title&quot;: &quot;反正切指数函数与根式的积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>02. 反正切指数函数与根式的积分</h3>

<div class="entry-tags">#分部积分 · #反正切代换</div>

```

计算 $\displaystyle\int \frac{x e^{\arctan x}}{(1+x^2)^{3/2}}\,dx$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

分部积分，取 $u=e^{\arctan x}$，$dv=x(1+x^2)^{-3/2}dx$，则 $du=e^{\arctan x}(1+x^2)^{-1}dx$，$v=-(1+x^2)^{-1/2}$。故
$$
I=-\frac{e^{\arctan x}}{\sqrt{1+x^2}}+\int\frac{e^{\arctan x}}{(1+x^2)^{3/2}}\,dx.
$$
令 $t=\arctan x$，后一个积分变为 $\int e^t\cos t\,dt=\frac12e^t(\sin t+\cos t)$。代回并化简，得
$$
\boxed{I=\frac{(x-1)e^{\arctan x}}{2\sqrt{1+x^2}}+C}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《微积分》（卢兴江等编）</p>

```

:::

```{=html}

<details id="discussion-2026-11-30" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-30/" data-comment-date="2026-11-30" data-comment-title="每日好题 · 2026-11-30">

<summary>discussion/ <span>2026-11-30 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-29"}

## 2026-11-29 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;伴随矩阵&quot;, &quot;矩阵乘积&quot;], &quot;title&quot;: &quot;伴随矩阵乘积的次序&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>01. 伴随矩阵乘积的次序</h3>

<div class="entry-tags">#伴随矩阵 · #矩阵乘积</div>

```

设 $A,B$ 为同阶方阵，证明 $(AB)^*=B^*A^*$。要求证明也适用于奇异矩阵。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

先假设 $A,B$ 均可逆。由 $X^*=(\det X)X^{-1}$，有
$$
(AB)^*=\det(A)\det(B)B^{-1}A^{-1}=B^*A^*.
$$
对一般方阵，取 $A_t=A+tI$、$B_s=B+sI$。除有限多个 $t,s$ 外，两者均可逆，故已证等式对这些参数成立。两边每个元素都是 $t,s$ 的多项式，恒等式因而对所有 $t,s$ 成立。令 $t=s=0$，即得结论。

```{=html}

</div></details>

<p class="problem-source">来源：近期讨论：《高等代数习题解》（杨子胥编）第 538 题的伴随矩阵性质延伸</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;反对称矩阵&quot;, &quot;行列式&quot;, &quot;秩&quot;], &quot;title&quot;: &quot;奇数阶反对称矩阵的秩&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>02. 奇数阶反对称矩阵的秩</h3>

<div class="entry-tags">#反对称矩阵 · #行列式 · #秩</div>

```

设 $A$ 为实数域上的 $n$ 阶反对称矩阵，$n$ 为奇数。证明 $\det A=0$，并进一步证明 $\operatorname{rank}(A)$ 为偶数。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $A^T=-A$，
$$
\det A=\det A^T=\det(-A)=(-1)^n\det A=-\det A,
$$
所以 $\det A=0$。

若 $A\ne0$，选取 $a_{ij}\ne0$，将第 $i,j$ 个坐标置前。对其余坐标作适当的成对行、列初等变换，可把 $A$ 合同化为一个非零的 $2\times2$ 反对称块与一个 $n-2$ 阶反对称块的直和。合同变换不改变秩，而前一个块的秩为 $2$。对余下的反对称块重复此过程，直到剩下零矩阵。故 $\operatorname{rank}(A)$ 是若干个 $2$ 之和，为偶数。

```{=html}

</div></details>

<p class="problem-source">来源：近期讨论：奇数阶反对称矩阵与行列式</p>

```

:::

```{=html}

<details id="discussion-2026-11-29" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-29/" data-comment-date="2026-11-29" data-comment-title="每日好题 · 2026-11-29">

<summary>discussion/ <span>2026-11-29 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-28"}

## 2026-11-28 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;递推展开&quot;, &quot;Hessenberg 行列式&quot;, &quot;多项式&quot;], &quot;title&quot;: &quot;末列带参数的 Hessenberg 行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>01. 末列带参数的 Hessenberg 行列式</h3>

<div class="entry-tags">#递推展开 · #Hessenberg 行列式 · #多项式</div>

```

设 $n\ge2$，$a_1,\ldots,a_n$ 与 $\lambda$ 为实数。计算
$$
F_n=\begin{vmatrix}
\lambda&0&\cdots&0&a_n\\
-1&\lambda&\cdots&0&a_{n-1}\\
0&-1&\ddots&\vdots&a_{n-2}\\
\vdots&\ddots&\ddots&\lambda&a_2\\
0&\cdots&0&-1&\lambda+a_1
\end{vmatrix}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

沿第一行展开。左上角元素的余子式仍是同型行列式，但参数列缩短为 $a_1,\ldots,a_{n-1}$。右上角元素的余子式是对角元全为 $-1$ 的上三角行列式，其值为 $(-1)^{n-1}$；相应代数余子式的符号为 $(-1)^{n+1}$，故这一项恰为 $a_n$。因此
$$
F_n=\lambda F_{n-1}+a_n,\qquad F_1=\lambda+a_1.
$$
反复代入得到
$$
\boxed{F_n=\lambda^n+a_1\lambda^{n-1}+a_2\lambda^{n-2}+\cdots+a_{n-1}\lambda+a_n}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《高等代数学》· 1.5.1</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;矩阵分解&quot;, &quot;初等变换&quot;, &quot;行和&quot;], &quot;title&quot;: &quot;行和减去原元素的行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>02. 行和减去原元素的行列式</h3>

<div class="entry-tags">#矩阵分解 · #初等变换 · #行和</div>

```

设 $n\ge2$，$A=(a_{ij})$ 是 $n$ 阶矩阵，记第 $i$ 行元素之和为 $s_i=\sum_{k=1}^n a_{ik}$。令 $B=(b_{ij})$，其中 $b_{ij}=s_i-a_{ij}$。证明：
$$
\det B=(-1)^{n-1}(n-1)\det A.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $J$ 为所有元素均为 $1$ 的 $n$ 阶矩阵，$I$ 为单位矩阵。由于 $(AJ)_{ij}=s_i$，有 $B=A(J-I)$，故
$$
\det B=\det A\,\det(J-I).
$$
计算后一个行列式：先将第 $2$ 至第 $n$ 行各自减去第 $1$ 行，再把第 $2$ 至第 $n$ 列分别加到第 $1$ 列。所得矩阵的第一行是 $(n-1,1,\ldots,1)$；其余各行在第一列均为 $0$，右下角是对角元全为 $-1$ 的对角矩阵。因此
$$
\det(J-I)=(n-1)(-1)^{n-1},
$$
代回即得所证。

```{=html}

</div></details>

<p class="problem-source">来源：《高等代数学》· 1.5.2</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;列变换&quot;, &quot;阶乘&quot;, &quot;三角行列式&quot;], &quot;title&quot;: &quot;列倍数与逐列作差求阶乘行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>03. 列倍数与逐列作差求阶乘行列式</h3>

<div class="entry-tags">#列变换 · #阶乘 · #三角行列式</div>

```

设 $n\ge2$。计算 $n$ 阶行列式
$$
D_n=\begin{vmatrix}
1&2&3&\cdots&n\\
-1&0&3&\cdots&n\\
-1&-2&0&\cdots&n\\
\vdots&\vdots&\vdots&\ddots&\vdots\\
-1&-2&-3&\cdots&0
\end{vmatrix}.
$$
其中第 $j$ 列在主对角线上方的元素为 $j$，下方的元素为 $-j$，而左上角元素为 $1$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

从第 $j$ 列提出公因子 $j$（$j=1,\ldots,n$），得 $D_n=n!\det C$，其中 $C$ 的第一行全为 $1$；其余位置的元素在主对角线上方为 $1$，下方为 $-1$，主对角线上为 $0$。

从右向左依次进行列变换 $C_j\leftarrow C_j-C_{j-1}$（$j=n,n-1,\ldots,2$）。第一行变为 $(1,0,\ldots,0)$。删去第一行、第一列后，余下矩阵为上三角矩阵：主对角元均为 $1$，紧邻其上的元素也为 $1$，其余元素为 $0$。所以 $\det C=1$，从而
$$
\boxed{D_n=n!}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《高等代数学》· 1.5.3（2）</p>

```

:::

```{=html}

<details id="discussion-2026-11-28" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-28/" data-comment-date="2026-11-28" data-comment-title="每日好题 · 2026-11-28">

<summary>discussion/ <span>2026-11-28 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-27"}

## 2026-11-27 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;幂零矩阵&quot;, &quot;逆矩阵&quot;, &quot;行列式&quot;], &quot;title&quot;: &quot;幂零矩阵的逆与行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>01. 幂零矩阵的逆与行列式</h3>

<div class="entry-tags">#幂零矩阵 · #逆矩阵 · #行列式</div>

```

设 $A$ 为 $n$ 阶实矩阵，且 $A^3=0$。证明 $I-A$ 可逆，求其逆矩阵，并求 $\det(I-A)$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由
$$
(I-A)(I+A+A^2)=I-A^3=I
$$
可得
$$
\boxed{(I-A)^{-1}=I+A+A^2}.
$$

将 $A$ 看作复数域上的矩阵。若 $\lambda$ 是 $A$ 的特征值，取对应的非零特征向量 $v$，则
$$
0=A^3v=\lambda^3v,
$$
故 $\lambda=0$。因此 $I-A$ 的全部特征值均为 $1$，按代数重数计有 $n$ 个，从而
$$
\boxed{\det(I-A)=1}.
$$

同理，若 $A^m=0$，则 $(I-A)^{-1}=I+A+\cdots+A^{m-1}$。

```{=html}

</div></details>

<p class="problem-source">来源：自编</p>

```

:::

```{=html}

<details id="discussion-2026-11-27" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-27/" data-comment-date="2026-11-27" data-comment-title="每日好题 · 2026-11-27">

<summary>discussion/ <span>2026-11-27 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-26"}

## 2026-11-26 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;线性方程组&quot;], &quot;tags&quot;: [&quot;基础解系&quot;, &quot;非齐次方程组&quot;, &quot;解的结构&quot;], &quot;title&quot;: &quot;非齐次方程组通解的系数和表示&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 线性方程组</div>

<h3>01. 非齐次方程组通解的系数和表示</h3>

<div class="entry-tags">#基础解系 · #非齐次方程组 · #解的结构</div>

```

设 $\alpha$ 是非齐次线性方程组 $Ax=b$（$b\ne0$）的一个解，$\eta_1,\ldots,\eta_t$ 是导出齐次方程组 $Ax=0$ 的一组基础解系。令
$$
\gamma_1=\alpha,\qquad\gamma_2=\eta_1+\alpha,\quad\ldots,\quad\gamma_{t+1}=\eta_t+\alpha.
$$
证明：原方程组的任一解 $\gamma$ 可写成
$$
\gamma=u_1\gamma_1+u_2\gamma_2+\cdots+u_{t+1}\gamma_{t+1},\qquad
u_1+u_2+\cdots+u_{t+1}=1.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由非齐次方程组解的结构，任一解可写成
$$
\gamma=\alpha+u_2\eta_1+\cdots+u_{t+1}\eta_t.
$$
令 $u_1=1-u_2-\cdots-u_{t+1}$，则
$$
\begin{aligned}
\gamma
&=(u_1+u_2+\cdots+u_{t+1})\alpha+u_2\eta_1+\cdots+u_{t+1}\eta_t\\
&=u_1\alpha+u_2(\eta_1+\alpha)+\cdots+u_{t+1}(\eta_t+\alpha)\\
&=u_1\gamma_1+u_2\gamma_2+\cdots+u_{t+1}\gamma_{t+1}.
\end{aligned}
$$
且 $u_1+u_2+\cdots+u_{t+1}=1$，即得所证。

```{=html}

</div></details>

<p class="problem-source">来源：《高等代数习题解》（杨子胥编）第 460 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;线性方程组&quot;], &quot;tags&quot;: [&quot;非齐次方程组&quot;, &quot;线性组合&quot;], &quot;title&quot;: &quot;非齐次方程组解的线性组合&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 线性方程组</div>

<h3>02. 非齐次方程组解的线性组合</h3>

<div class="entry-tags">#非齐次方程组 · #线性组合</div>

```

设 $\eta_1,\ldots,\eta_t$ 都是非齐次线性方程组 $Ax=b$（$b\ne0$）的解。证明：
$$
u_1\eta_1+\cdots+u_t\eta_t
$$
仍是原方程组的解，当且仅当
$$
u_1+\cdots+u_t=1.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $A\eta_i=b$，得
$$
A(u_1\eta_1+\cdots+u_t\eta_t)
=u_1A\eta_1+\cdots+u_tA\eta_t
=(u_1+\cdots+u_t)b.
$$
若 $u_1+\cdots+u_t=1$，则上式等于 $b$，所以该线性组合仍是原方程组的解。

反之，若该线性组合是原方程组的解，则
$$
(u_1+\cdots+u_t)b=b,
$$
即 $(u_1+\cdots+u_t-1)b=0$。因 $b\ne0$，得 $u_1+\cdots+u_t=1$。

```{=html}

</div></details>

<p class="problem-source">来源：《高等代数习题解》（杨子胥编）第 459 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-26" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-26/" data-comment-date="2026-11-26" data-comment-title="每日好题 · 2026-11-26">

<summary>discussion/ <span>2026-11-26 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-25"}

## 2026-11-25 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;三角恒等变形&quot;, &quot;降次公式&quot;, &quot;积化和差&quot;], &quot;title&quot;: &quot;三角函数幂乘积的降次积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>01. 三角函数幂乘积的降次积分</h3>

<div class="entry-tags">#三角恒等变形 · #降次公式 · #积化和差</div>

```

求不定积分
$$
\int\sin^2 3x\,\sin^3 2x\,dx.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由降次公式，
$$
\sin^3 2x=\frac{3\sin2x-\sin6x}{4},\qquad
\sin^2 3x=\frac{1-\cos6x}{2}.
$$
所以
$$
\begin{aligned}
\sin^2 3x\sin^3 2x
&=\frac18\bigl[3\sin2x-\sin6x-3\sin2x\cos6x+\sin6x\cos6x\bigr]\\
&=\frac18\left[3\sin2x-\sin6x-\frac32\sin8x+\frac32\sin4x+\frac12\sin12x\right].
\end{aligned}
$$
逐项积分，得
$$
\boxed{-\frac3{16}\cos2x+\frac1{48}\cos6x+\frac3{128}\cos8x-\frac3{64}\cos4x-\frac1{192}\cos12x+C}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1753 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;拆项积分&quot;, &quot;三角函数&quot;, &quot;凑微分&quot;], &quot;title&quot;: &quot;正弦平方与余弦乘积的倒数积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>02. 正弦平方与余弦乘积的倒数积分</h3>

<div class="entry-tags">#拆项积分 · #三角函数 · #凑微分</div>

```

求不定积分
$$
\int\frac{dx}{\sin^2x\cos x}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $\sin^2x+\cos^2x=1$，
$$
\frac1{\sin^2x\cos x}=\frac1{\cos x}+\frac{\cos x}{\sin^2x}.
$$
因此
$$
\begin{aligned}
\int\frac{dx}{\sin^2x\cos x}
&=\int\sec x\,dx+\int\frac{d(\sin x)}{\sin^2x}\\
&=\boxed{\ln|\sec x+\tan x|-\frac1{\sin x}+C}.
\end{aligned}
$$
结果在 $\sin x\cos x\ne0$ 的各区间上成立。

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1755 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;换元积分&quot;, &quot;部分分式&quot;], &quot;title&quot;: &quot;四次多项式分母的有理积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>03. 四次多项式分母的有理积分</h3>

<div class="entry-tags">#换元积分 · #部分分式</div>

```

求不定积分
$$
\int\frac{x\,dx}{x^4+3x^2+2}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $x^4+3x^2+2=(x^2+1)(x^2+2)$，得
$$
\begin{aligned}
\int\frac{x\,dx}{x^4+3x^2+2}
&=\frac12\int\frac{d(x^2)}{(x^2+1)(x^2+2)}\\
&=\frac12\int\left(\frac1{x^2+1}-\frac1{x^2+2}\right)d(x^2)\\
&=\frac12\ln(x^2+1)-\frac12\ln(x^2+2)+C\\
&=\boxed{\frac12\ln\frac{x^2+1}{x^2+2}+C}.
\end{aligned}
$$

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1738 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;部分分式&quot;, &quot;参数积分&quot;], &quot;title&quot;: &quot;两个一次因子平方乘积的倒数积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>04. 两个一次因子平方乘积的倒数积分</h3>

<div class="entry-tags">#部分分式 · #参数积分</div>

```

求不定积分
$$
\int\frac{dx}{(x+a)^2(x+b)^2}\qquad(a,b\in\mathbb R,\ a\ne b).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

利用
$$
\frac1{(x+a)(x+b)}=\frac1{b-a}\left(\frac1{x+a}-\frac1{x+b}\right),
$$
将两边平方，得
$$
\frac1{(x+a)^2(x+b)^2}
=\frac1{(b-a)^2}\left[\frac1{(x+a)^2}+\frac1{(x+b)^2}-\frac2{(x+a)(x+b)}\right].
$$
再次拆分交叉项后逐项积分，得
$$
\begin{aligned}
\int\frac{dx}{(x+a)^2(x+b)^2}
&=\frac1{(b-a)^2}\left[-\frac1{x+a}-\frac1{x+b}-\frac2{b-a}\bigl(\ln|x+a|-\ln|x+b|\bigr)\right]+C\\
&=\boxed{\frac1{(b-a)^2}\left[\frac2{b-a}\ln\left|\frac{x+b}{x+a}\right|-\frac1{x+a}-\frac1{x+b}\right]+C}.
\end{aligned}
$$
结果在 $x\ne-a,-b$ 的各区间上成立。

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1739 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-25" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-25/" data-comment-date="2026-11-25" data-comment-title="每日好题 · 2026-11-25">

<summary>discussion/ <span>2026-11-25 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-24"}

## 2026-11-24 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵运算&quot;], &quot;tags&quot;: [&quot;逆矩阵&quot;, &quot;矩阵乘法&quot;], &quot;title&quot;: &quot;逆矩阵的各行元素和&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵运算</div>

<h3>01. 逆矩阵的各行元素和</h3>

<div class="entry-tags">#逆矩阵 · #矩阵乘法</div>

```

设 $n$ 阶非奇异矩阵 $A$ 的每一行元素之和均为 $c$。证明：$c\ne0$，且 $A^{-1}$ 的每一行元素之和均为 $c^{-1}$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $e=(1,1,\ldots,1)^{\mathrm T}$，则
$$
Ae=ce.
$$
若 $c=0$，则 $Ae=0$ 有非零解 $e$，与 $A$ 非奇异矛盾，故 $c\ne0$。

左乘 $A^{-1}$，得 $e=cA^{-1}e$，即
$$
A^{-1}e=c^{-1}e.
$$
左端各分量正是 $A^{-1}$ 各行元素之和，故结论成立。

```{=html}

</div></details>

<p class="problem-source">来源：《高等代数习题解》（杨子胥编）第 530 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;伴随矩阵&quot;], &quot;tags&quot;: [&quot;伴随矩阵&quot;, &quot;矩阵乘法&quot;, &quot;多项式恒等式&quot;], &quot;title&quot;: &quot;乘积矩阵的伴随矩阵&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 伴随矩阵</div>

<h3>02. 乘积矩阵的伴随矩阵</h3>

<div class="entry-tags">#伴随矩阵 · #矩阵乘法 · #多项式恒等式</div>

```

设 $A,B$ 为数域 $P$ 上任意两个 $n$ 阶矩阵，$A^*$ 表示 $A$ 的伴随矩阵。证明：
$$
(AB)^*=B^*A^*.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由伴随矩阵的基本性质，
$$
AA^*=A^*A=(\det A)E.
$$
于是
$$
\begin{aligned}
(\det A)(\det B)B^*A^*
&=(AB)^*AB(B^*A^*)\\
&=(AB)^*A(BB^*)A^*\\
&=(\det B)(AB)^*AA^*\\
&=(\det A)(\det B)(AB)^*.
\end{aligned}
$$
当 $\det A\det B\ne0$ 时，约去该非零标量，即得结论。

对一般的 $A,B$，令 $A_t=A+tE$、$B_t=B+tE$。$\det(A+tE)$、$\det(B+tE)$ 都是关于 $t$ 的首一多项式，因此除有限多个 $t\in P$ 外，$A_t,B_t$ 均可逆。由已证情形，
$$
(A_tB_t)^*=B_t^*A_t^*
$$
对无穷多个 $t$ 成立。两边每个元素都是关于 $t$ 的多项式，故恒等。令 $t=0$，得 $(AB)^*=B^*A^*$。

```{=html}

</div></details>

<p class="problem-source">来源：《高等代数习题解》（杨子胥编）第 538 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;线性方程组&quot;], &quot;tags&quot;: [&quot;基础解系&quot;, &quot;线性无关&quot;, &quot;矩阵构造&quot;], &quot;title&quot;: &quot;由线性无关向量构造齐次方程组&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 线性方程组</div>

<h3>03. 由线性无关向量构造齐次方程组</h3>

<div class="entry-tags">#基础解系 · #线性无关 · #矩阵构造</div>

```

设 $\alpha_1,\ldots,\alpha_s$ 为数域 $P$ 上 $s$ 个线性无关的 $n$ 维列向量，其中 $1\le s\le n$。证明：存在一个含 $n$ 个未知量的齐次线性方程组，以 $\alpha_1,\ldots,\alpha_s$ 为基础解系。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

将这些向量转置后作为行，组成矩阵
$$
A=\begin{pmatrix}\alpha_1^{\mathrm T}\\\vdots\\\alpha_s^{\mathrm T}\end{pmatrix}.
$$
由线性无关性，$r(A)=s$。

先设 $s<n$。取齐次方程组 $Ay=0$ 的一组基础解系 $\beta_1,\ldots,\beta_{n-s}$，并令
$$
B=\begin{pmatrix}\beta_1^{\mathrm T}\\\vdots\\\beta_{n-s}^{\mathrm T}\end{pmatrix}.
$$
这些行线性无关，所以 $r(B)=n-s$，方程组 $Bx=0$ 的基础解系含 $s$ 个向量。

又由 $A\beta_j=0$，对所有 $i,j$ 均有
$$
\alpha_i^{\mathrm T}\beta_j=0.
$$
转置后得 $\beta_j^{\mathrm T}\alpha_i=0$，所以 $B\alpha_i=0$。因此 $\alpha_1,\ldots,\alpha_s$ 是 $Bx=0$ 的 $s$ 个线性无关解，恰构成其基础解系。

若 $s=n$，取零矩阵 $B=0_{n\times n}$。此时任意 $n$ 个线性无关的 $n$ 维向量均构成 $Bx=0$ 的基础解系。

```{=html}

</div></details>

<p class="problem-source">来源：《高等代数习题解》（杨子胥编）第 438 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-24" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-24/" data-comment-date="2026-11-24" data-comment-title="每日好题 · 2026-11-24">

<summary>discussion/ <span>2026-11-24 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-23"}

## 2026-11-23 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;凑微分&quot;, &quot;三角函数&quot;], &quot;title&quot;: &quot;三角函数线性组合的积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>01. 三角函数线性组合的积分</h3>

<div class="entry-tags">#凑微分 · #三角函数</div>

```

求不定积分
$$
\int\frac{\sin x}{a\cos x+b\sin x}\,dx\qquad(a,b\in\mathbb R,\ a^2+b^2\ne0).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $u=a\cos x+b\sin x$，则
$$
bu-au'=b(a\cos x+b\sin x)-a(-a\sin x+b\cos x)=(a^2+b^2)\sin x.
$$
所以在分母不为零的区间上，
$$
\begin{aligned}
\int\frac{\sin x}{a\cos x+b\sin x}\,dx
&=\frac1{a^2+b^2}\left(\int b\,dx-a\int\frac{du}{u}\right)\\
&=\boxed{\frac{bx-a\ln|a\cos x+b\sin x|}{a^2+b^2}+C}.
\end{aligned}
$$

```{=html}

</div></details>

<p class="problem-source">来源：《微积分》（浙江大学卢兴江等主编）第五章 · 手稿第（4）题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;换元积分&quot;, &quot;半角公式&quot;], &quot;title&quot;: &quot;余割函数的不定积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>02. 余割函数的不定积分</h3>

<div class="entry-tags">#换元积分 · #半角公式</div>

```

求不定积分
$$
\int\csc x\,dx.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由半角公式，
$$
\begin{aligned}
\int\csc x\,dx
&=\int\frac{dx}{2\sin\frac x2\cos\frac x2}\\
&=\int\frac1{\tan\frac x2}\,d\left(\tan\frac x2\right)\\
&=\boxed{\ln\left|\tan\frac x2\right|+C}
=\ln|\csc x-\cot x|+C.
\end{aligned}
$$
结果在 $\sin x\ne0$ 的各区间上成立。

```{=html}

</div></details>

<p class="problem-source">来源：《微积分》（浙江大学卢兴江等主编）第五章 · 手稿第（5）题（余割）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;换元积分&quot;, &quot;三角函数&quot;], &quot;title&quot;: &quot;正割函数的不定积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>03. 正割函数的不定积分</h3>

<div class="entry-tags">#换元积分 · #三角函数</div>

```

求不定积分
$$
\int\sec x\,dx.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

利用 $\sec x=\csc(x+\frac\pi2)$，得
$$
\begin{aligned}
\int\sec x\,dx
&=\int\csc\left(x+\frac\pi2\right)\,d\left(x+\frac\pi2\right)\\
&=\ln\left|\tan\left(\frac x2+\frac\pi4\right)\right|+C\\
&=\boxed{\ln|\sec x+\tan x|+C}.
\end{aligned}
$$
结果在 $\cos x\ne0$ 的各区间上成立。

```{=html}

</div></details>

<p class="problem-source">来源：《微积分》（浙江大学卢兴江等主编）第五章 · 手稿第（6）题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;三角换元&quot;, &quot;定义区间&quot;], &quot;title&quot;: &quot;平方差根式的不定积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>04. 平方差根式的不定积分</h3>

<div class="entry-tags">#三角换元 · #定义区间</div>

```

求不定积分
$$
\int\frac{dx}{\sqrt{x^2-a^2}}\qquad(a>0,\ |x|>a).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

当 $x>a$ 时，设 $x=a\sec t$，$0<t<\frac\pi2$，则
$$
\begin{aligned}
\int\frac{dx}{\sqrt{x^2-a^2}}
&=\int\frac{a\sec t\tan t}{a\tan t}\,dt
=\int\sec t\,dt\\
&=\ln|\sec t+\tan t|+C_1\\
&=\ln\left|x+\sqrt{x^2-a^2}\right|+C_2.
\end{aligned}
$$
当 $x<-a$ 时，令 $t=-x>a$，得
$$
\begin{aligned}
\int\frac{dx}{\sqrt{x^2-a^2}}
&=-\ln\left(t+\sqrt{t^2-a^2}\right)+C_3\\
&=\ln\left(t-\sqrt{t^2-a^2}\right)+C_4\\
&=\ln\left|x+\sqrt{x^2-a^2}\right|+C_4.
\end{aligned}
$$
其中用了 $(t+\sqrt{t^2-a^2})(t-\sqrt{t^2-a^2})=a^2$。故在定义域的各区间上，
$$
\boxed{\int\frac{dx}{\sqrt{x^2-a^2}}=\ln\left|x+\sqrt{x^2-a^2}\right|+C}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《微积分》（浙江大学卢兴江等主编）第五章 · 手稿第（5）题（平方差根式）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;三角恒等变形&quot;, &quot;定义区间&quot;], &quot;title&quot;: &quot;含一加正弦的积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>05. 含一加正弦的积分</h3>

<div class="entry-tags">#三角恒等变形 · #定义区间</div>

```

求不定积分
$$
\int\frac{dx}{1+\sin x}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

在 $\cos x\ne0$ 时，
$$
\begin{aligned}
\int\frac{dx}{1+\sin x}
&=\int\frac{1-\sin x}{\cos^2x}\,dx\\
&=\int(\sec^2x-\tan x\sec x)\,dx\\
&=\tan x-\sec x+C.
\end{aligned}
$$
将结果写成
$$
\boxed{-\frac{\cos x}{1+\sin x}+C},
$$
即可覆盖原被积函数的完整定义区间 $1+\sin x\ne0$。事实上，
$$
\left(-\frac{\cos x}{1+\sin x}\right)'=\frac{\sin x(1+\sin x)+\cos^2x}{(1+\sin x)^2}=\frac1{1+\sin x}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1670 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;三角换元&quot;], &quot;title&quot;: &quot;平方和的二分之三次根式积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>06. 平方和的二分之三次根式积分</h3>

<div class="entry-tags">#三角换元</div>

```

求不定积分
$$
\int\frac{dx}{(x^2+1)^{3/2}}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $x=\tan\theta$，$-\frac\pi2<\theta<\frac\pi2$，则 $\sec\theta>0$，所以
$$
\begin{aligned}
\int\frac{dx}{(x^2+1)^{3/2}}
&=\int\frac{\sec^2\theta}{\sec^3\theta}\,d\theta\\
&=\int\cos\theta\,d\theta
=\sin\theta+C\\
&=\boxed{\frac{x}{\sqrt{x^2+1}}+C}.
\end{aligned}
$$

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1684 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不定积分&quot;], &quot;tags&quot;: [&quot;凑微分&quot;, &quot;参数分类&quot;], &quot;title&quot;: &quot;三角平方和根式的积分&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不定积分</div>

<h3>07. 三角平方和根式的积分</h3>

<div class="entry-tags">#凑微分 · #参数分类</div>

```

求不定积分
$$
\int\frac{\sin x\cos x}{\sqrt{a^2\sin^2x+b^2\cos^2x}}\,dx\qquad(a,b\in\mathbb R,\ a^2+b^2>0).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

若 $a^2\ne b^2$，由
$$
d(a^2\sin^2x+b^2\cos^2x)=2(a^2-b^2)\sin x\cos x\,dx,
$$
得
$$
\begin{aligned}
\int\frac{\sin x\cos x}{\sqrt{a^2\sin^2x+b^2\cos^2x}}\,dx
&=\frac1{2(a^2-b^2)}\int\frac{d(a^2\sin^2x+b^2\cos^2x)}{\sqrt{a^2\sin^2x+b^2\cos^2x}}\\
&=\boxed{\frac{\sqrt{a^2\sin^2x+b^2\cos^2x}}{a^2-b^2}+C}.
\end{aligned}
$$
若 $a^2=b^2\ne0$，则分母为 $|a|$，所以
$$
\boxed{\int\frac{\sin x\cos x}{|a|}\,dx=\frac{\sin^2x}{2|a|}+C}.
$$
结果均在根式分母不为零的各区间上成立。

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1700（a）题</p>

```

:::

```{=html}

<details id="discussion-2026-11-23" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-23/" data-comment-date="2026-11-23" data-comment-title="每日好题 · 2026-11-23">

<summary>discussion/ <span>2026-11-23 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-22"}

## 2026-11-22 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;极限&quot;], &quot;tags&quot;: [&quot;Taylor 公式&quot;, &quot;高阶导数&quot;, &quot;差分&quot;], &quot;title&quot;: &quot;对称差分提取四阶导数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 极限</div>

<h3>01. 对称差分提取四阶导数</h3>

<div class="entry-tags">#Taylor 公式 · #高阶导数 · #差分</div>

```

设 $f$ 在 $a$ 的某邻域内四阶连续可导，求
$$
\lim_{h\to0}\frac{f(a+2h)-4f(a+h)+6f(a)-4f(a-h)+f(a-2h)}{h^4}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由四阶 Taylor 展开，
$$
f(a+t)+f(a-t)=2f(a)+t^2f''(a)+\frac{t^4}{12}f^{(4)}(a)+o(t^4).
$$
分别令 $t=2h$、$t=h$，得到
$$
\begin{aligned}
f(a+2h)+f(a-2h)&=2f(a)+4h^2f''(a)+\frac43h^4f^{(4)}(a)+o(h^4),\\
4f(a+h)+4f(a-h)&=8f(a)+4h^2f''(a)+\frac13h^4f^{(4)}(a)+o(h^4).
\end{aligned}
$$
两式相减再加 $6f(a)$，分子为 $h^4f^{(4)}(a)+o(h^4)$。故极限为
$$
\boxed{f^{(4)}(a)}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：自编（接续对称差分与二阶导数问题）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵运算&quot;], &quot;tags&quot;: [&quot;幂等矩阵&quot;, &quot;正交矩阵&quot;, &quot;矩阵的秩&quot;], &quot;title&quot;: &quot;由对称幂等矩阵构造正交矩阵&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵运算</div>

<h3>02. 由对称幂等矩阵构造正交矩阵</h3>

<div class="entry-tags">#幂等矩阵 · #正交矩阵 · #矩阵的秩</div>

```

设 $P$ 为 $n$ 阶实矩阵，满足 $P^2=P$、$P^{\mathrm T}=P$。记 $r(P)=r$，令 $Q=E-2P$，其中 $E$ 为单位矩阵。

（1）证明 $Q$ 为正交矩阵，且 $Q^{-1}=Q$。

（2）求 $r(E-Q)$ 与 $r(E+Q)$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

（1）由 $P^{\mathrm T}=P$，有 $Q^{\mathrm T}=Q$。又
$$
Q^2=(E-2P)^2=E-4P+4P^2=E.
$$
故 $Q^{-1}=Q$，且 $Q^{\mathrm T}Q=Q^2=E$，所以 $Q$ 为正交矩阵。

（2）由 $E-Q=2P$，得
$$
\boxed{r(E-Q)=r}.
$$
由 $P(E-P)=0$ 及乘积的秩不等式，
$$
r(P)+r(E-P)\le n.
$$
又 $E=P+(E-P)$，所以
$$
n\le r(P)+r(E-P).
$$
故 $r(E-P)=n-r$。由 $E+Q=2(E-P)$，得
$$
\boxed{r(E+Q)=n-r}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：自编（结合近期幂等矩阵、中心化矩阵与正交矩阵问题）</p>

```

:::

```{=html}

<details id="discussion-2026-11-22" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-22/" data-comment-date="2026-11-22" data-comment-title="每日好题 · 2026-11-22">

<summary>discussion/ <span>2026-11-22 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-21"}

## 2026-11-21 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;导数&quot;], &quot;tags&quot;: [&quot;Taylor 公式&quot;, &quot;罗尔定理&quot;, &quot;二阶导数&quot;], &quot;title&quot;: &quot;对称差分与二阶导数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 导数</div>

<h3>01. 对称差分与二阶导数</h3>

<div class="entry-tags">#Taylor 公式 · #罗尔定理 · #二阶导数</div>

```

设 $f$ 在 $a$ 的某邻域内二阶连续可导。

（1）求
$$
\lim_{h\to0}\frac{f(a+h)-2f(a)+f(a-h)}{h^2}.
$$
（2）证明：对每个充分小的 $h>0$，存在 $\xi_h\in(a-h,a+h)$，使
$$
f(a+h)-2f(a)+f(a-h)=h^2f''(\xi_h).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

（1）在 $a$ 处作二阶 Taylor 展开：
$$
f(a\pm h)=f(a)\pm hf'(a)+\frac{h^2}{2}f''(a)+o(h^2).
$$
相加并减去 $2f(a)$，得
$$
f(a+h)-2f(a)+f(a-h)=h^2f''(a)+o(h^2).
$$
故极限为 $\boxed{f''(a)}$。

（2）记
$$
K=\frac{f(a+h)-2f(a)+f(a-h)}{h^2},\qquad
L=\frac{f(a+h)-f(a-h)}{2h},
$$
令
$$
g(t)=f(t)-f(a)-L(t-a)-\frac K2(t-a)^2.
$$
直接代入可得 $g(a-h)=g(a)=g(a+h)=0$。分别在 $[a-h,a]$、$[a,a+h]$ 上应用罗尔定理，得 $u\in(a-h,a)$、$v\in(a,a+h)$，满足 $g'(u)=g'(v)=0$。

再对 $g'$ 在 $[u,v]$ 上应用罗尔定理，存在 $\xi_h\in(u,v)$，使
$$
0=g''(\xi_h)=f''(\xi_h)-K.
$$
代入 $K$ 的定义即得结论。

```{=html}

</div></details>

<p class="problem-source">来源：自编（结合近期 Taylor 展开与中值定理问题）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵运算&quot;], &quot;tags&quot;: [&quot;正交矩阵&quot;, &quot;反对称矩阵&quot;, &quot;逆矩阵&quot;], &quot;title&quot;: &quot;由正交矩阵构造反对称矩阵&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵运算</div>

<h3>02. 由正交矩阵构造反对称矩阵</h3>

<div class="entry-tags">#正交矩阵 · #反对称矩阵 · #逆矩阵</div>

```

设 $Q$ 为 $n$ 阶实正交矩阵，且 $E+Q$ 可逆，其中 $E$ 为单位矩阵。令
$$
A=(E-Q)(E+Q)^{-1}.
$$
（1）证明 $A^{\mathrm T}=-A$。

（2）证明 $E+A$ 可逆，并用 $A$ 表示 $Q$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

（1）由 $Q^{\mathrm T}=Q^{-1}$，
$$
\begin{aligned}
A^{\mathrm T}
&=(E+Q^{\mathrm T})^{-1}(E-Q^{\mathrm T})\\
&=(E+Q^{-1})^{-1}(E-Q^{-1})\\
&=(E+Q)^{-1}Q\,Q^{-1}(Q-E)\\
&=-(E+Q)^{-1}(E-Q).
\end{aligned}
$$
又 $E-Q$ 与 $E+Q$ 可交换，因此也与 $(E+Q)^{-1}$ 可交换，故 $A^{\mathrm T}=-A$。

（2）由定义，
$$
E+A=\bigl[(E+Q)+(E-Q)\bigr](E+Q)^{-1}=2(E+Q)^{-1},
$$
所以 $E+A$ 可逆。同理，
$$
E-A=2Q(E+Q)^{-1}.
$$
因此
$$
\boxed{Q=(E-A)(E+A)^{-1}}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：自编（接续实反对称矩阵构造正交矩阵问题）</p>

```

:::

```{=html}

<details id="discussion-2026-11-21" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-21/" data-comment-date="2026-11-21" data-comment-title="每日好题 · 2026-11-21">

<summary>discussion/ <span>2026-11-21 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-20"}

## 2026-11-20 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;极限&quot;], &quot;tags&quot;: [&quot;Taylor 公式&quot;, &quot;奇函数&quot;, &quot;高阶无穷小&quot;], &quot;title&quot;: &quot;指数差与正弦的三阶抵消&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 极限</div>

<h3>01. 指数差与正弦的三阶抵消</h3>

<div class="entry-tags">#Taylor 公式 · #奇函数 · #高阶无穷小</div>

```

求极限
$$
\lim_{x\to0}\frac{e^x-e^{-x}-2\sin x}{x^3}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 Taylor 公式，
$$
\begin{aligned}
e^x&=1+x+\frac{x^2}{2}+\frac{x^3}{6}+o(x^3),\\
e^{-x}&=1-x+\frac{x^2}{2}-\frac{x^3}{6}+o(x^3),\\
2\sin x&=2x-\frac{x^3}{3}+o(x^3).
\end{aligned}
$$
所以
$$
e^x-e^{-x}-2\sin x
=\frac{2}{3}x^3+o(x^3).
$$
故所求极限为 $\boxed{\frac23}$。

```{=html}

</div></details>

<p class="problem-source">来源：自编（结合近期 Taylor 展开与高阶抵消问题）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵运算&quot;], &quot;tags&quot;: [&quot;反对称矩阵&quot;, &quot;可逆矩阵&quot;, &quot;正交矩阵&quot;], &quot;title&quot;: &quot;实反对称矩阵构造正交矩阵&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵运算</div>

<h3>02. 实反对称矩阵构造正交矩阵</h3>

<div class="entry-tags">#反对称矩阵 · #可逆矩阵 · #正交矩阵</div>

```

设 $A$ 为 $n$ 阶实矩阵，满足 $A^{\mathrm T}=-A$，$E$ 为单位矩阵。

（1）证明 $E+A$ 与 $E-A$ 均可逆。

（2）令 $Q=(E-A)(E+A)^{-1}$，证明 $Q$ 为正交矩阵。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

（1）对任意实列向量 $x$，标量 $x^{\mathrm T}Ax$ 满足
$$
x^{\mathrm T}Ax=(x^{\mathrm T}Ax)^{\mathrm T}
=x^{\mathrm T}A^{\mathrm T}x=-x^{\mathrm T}Ax,
$$
故 $x^{\mathrm T}Ax=0$。若 $(E+A)x=0$，左乘 $x^{\mathrm T}$，得
$$
x^{\mathrm T}x+x^{\mathrm T}Ax=x^{\mathrm T}x=0.
$$
所以 $x=0$，齐次方程组仅有零解，故 $E+A$ 可逆。对 $E-A$ 同理。

（2）由转置与逆矩阵的性质，
$$
Q^{\mathrm T}=(E-A)^{-1}(E+A).
$$
又 $(E+A)(E-A)=(E-A)(E+A)=E-A^2$，故
$$
\begin{aligned}
Q^{\mathrm T}Q
&=(E-A)^{-1}(E+A)(E-A)(E+A)^{-1}\\
&=(E-A)^{-1}(E-A)(E+A)(E+A)^{-1}=E.
\end{aligned}
$$
因此 $Q$ 为正交矩阵。

```{=html}

</div></details>

<p class="problem-source">来源：自编（结合近期反对称矩阵、逆矩阵与正交矩阵问题）</p>

```

:::

```{=html}

<details id="discussion-2026-11-20" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-20/" data-comment-date="2026-11-20" data-comment-title="每日好题 · 2026-11-20">

<summary>discussion/ <span>2026-11-20 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-19"}

## 2026-11-19 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;CS&quot;, &quot;PYTHON&quot;, &quot;NUMPY&quot;], &quot;tags&quot;: [&quot;矩阵运算&quot;, &quot;复习&quot;], &quot;title&quot;: &quot;布尔筛选与广播&quot;}"}

```{=html}

<div class="problem-meta">CS / PYTHON / NUMPY</div>

<h3>01. 布尔筛选与广播</h3>

<div class="entry-tags">#矩阵运算 · #复习</div>

```

给定数组：

```python
import numpy as np
A = np.array([[2, 5, 1], [6, 3, 9], [4, 7, 8]])
```

不使用循环，选出第二列大于 $4$ 的整行，再将选出各行减去各自的行均值。写出代码、结果及结果形状。该操作是否改变 `A`？

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

```python
B = A[A[:, 1] > 4]
C = B - B.mean(axis=1, keepdims=True)
```

`B` 为 `[[2, 5, 1], [4, 7, 8]]`，形状为 `(2, 3)`。行均值的形状为 `(2, 1)`，可以广播到各行，故
$$
C=\begin{pmatrix}-2/3&7/3&-5/3\\-7/3&2/3&5/3\end{pmatrix}.
$$
结果形状为 `(2, 3)`。布尔索引产生副本，减法也产生新数组，因此 `A` 不变。

```{=html}

</div></details>

<p class="problem-source">来源：自编 · FIP W10 向量与矩阵复习</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;矩阵运算&quot;, &quot;复习&quot;], &quot;title&quot;: &quot;余弦相似度矩阵&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>02. 余弦相似度矩阵</h3>

<div class="entry-tags">#矩阵运算 · #复习</div>

```

设 $U$ 为 $m\times d$ 实矩阵，每行都是长度为 $1$ 的向量，令 $S=UU^{\mathsf T}$。

（1）证明 $S$ 对称、对角元均为 $1$，且每个元素属于 $[-1,1]$。

（2）证明对任意实列向量 $z$，$z^{\mathsf T}Sz\ge0$。当 $m>d$ 时，$S$ 是否可能可逆？

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

（1）$S^{\mathsf T}=(UU^{\mathsf T})^{\mathsf T}=UU^{\mathsf T}=S$。记第 $i$ 行对应向量为 $u_i$，则
$$
S_{ij}=u_i\cdot u_j,\qquad S_{ii}=\|u_i\|^2=1.
$$
由 Cauchy–Schwarz 不等式，$|S_{ij}|\le\|u_i\|\|u_j\|=1$。

（2）
$$
z^{\mathsf T}Sz=(U^{\mathsf T}z)^{\mathsf T}(U^{\mathsf T}z)=\|U^{\mathsf T}z\|^2\ge0.
$$
又 $r(S)\le r(U)\le d$，当 $m>d$ 时，$r(S)<m$，因此 $S$ 不可逆。

```{=html}

</div></details>

<p class="problem-source">来源：自编 · FIP W10 向量与矩阵复习</p>

```

:::

```{=html}

<details id="discussion-2026-11-19" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-19/" data-comment-date="2026-11-19" data-comment-title="每日好题 · 2026-11-19">

<summary>discussion/ <span>2026-11-19 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-18"}

## 2026-11-18 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;极限&quot;], &quot;tags&quot;: [&quot;Taylor 公式&quot;, &quot;复合函数&quot;, &quot;二阶无穷小&quot;], &quot;title&quot;: &quot;指数函数商的对数极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 极限</div>

<h3>01. 指数函数商的对数极限</h3>

<div class="entry-tags">#Taylor 公式 · #复合函数 · #二阶无穷小</div>

```

求极限
$$
\lim_{x\to0}\frac{\displaystyle\ln\frac{e^x-1}{x}-\frac x2}{x^2}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

当 $x\ne0$ 时，$(e^x-1)/x>0$，对数有定义。由 Taylor 公式，
$$
\frac{e^x-1}{x}=1+\frac x2+\frac{x^2}{6}+o(x^2).
$$
令 $u=\frac x2+\frac{x^2}{6}+o(x^2)$，则 $u^2=\frac{x^2}{4}+o(x^2)$。因此
$$
\begin{aligned}
\ln\frac{e^x-1}{x}
&=u-\frac{u^2}{2}+o(u^2)\\
&=\frac x2+\left(\frac16-\frac18\right)x^2+o(x^2)\\
&=\frac x2+\frac{x^2}{24}+o(x^2).
\end{aligned}
$$
故所求极限为 $\boxed{\frac1{24}}$。

```{=html}

</div></details>

<p class="problem-source">来源：自编（结合近期 Taylor 展开题）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵的秩&quot;], &quot;tags&quot;: [&quot;矩阵乘法&quot;, &quot;幂等矩阵&quot;, &quot;数据中心化&quot;], &quot;title&quot;: &quot;按行中心化的矩阵表示&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵的秩</div>

<h3>02. 按行中心化的矩阵表示</h3>

<div class="entry-tags">#矩阵乘法 · #幂等矩阵 · #数据中心化</div>

```

设 $n\ge2$，$E$ 为 $n$ 阶单位矩阵，$J$ 为 $n$ 阶全 $1$ 矩阵，令
$$
H=E-\frac1nJ.
$$
（1）证明 $H^2=H$，并求 $r(H)$。

（2）设 $X=(x_{ij})$ 为 $m\times n$ 实矩阵，证明 $XH$ 的每个元素等于原元素减去所在行的均值，并求 $XH=X$ 的充要条件。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

（1）由 $J^2=nJ$，得
$$
H^2=E-\frac2nJ+\frac1{n^2}J^2=E-\frac1nJ=H.
$$
$H$ 每行的元素之和为零，所以各列之和为零，$r(H)\le n-1$。又由 $E=H+J/n$ 及 $r(J)=1$，
$$
n=r(E)\le r(H)+r(J/n)=r(H)+1.
$$
所以 $\boxed{r(H)=n-1}$。

（2）$XJ$ 的第 $(i,j)$ 个元素为 $\sum_{k=1}^n x_{ik}$，故
$$
(XH)_{ij}=x_{ij}-\frac1n\sum_{k=1}^n x_{ik}.
$$
这正是每行减去自己的均值。因此 $XH=X$ 当且仅当 $X$ 每行的元素之和均为零。

```{=html}

</div></details>

<p class="problem-source">来源：自编（结合近期矩阵运算与 NumPy 按行中心化问题）</p>

```

:::

```{=html}

<details id="discussion-2026-11-18" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-18/" data-comment-date="2026-11-18" data-comment-title="每日好题 · 2026-11-18">

<summary>discussion/ <span>2026-11-18 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-17"}

## 2026-11-17 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;CS&quot;, &quot;PYTHON&quot;, &quot;NUMPY&quot;, &quot;数组索引&quot;], &quot;tags&quot;: [&quot;NumPy&quot;, &quot;视图与副本&quot;], &quot;title&quot;: &quot;基本切片与布尔索引&quot;}"}

```{=html}

<div class="problem-meta">CS / PYTHON / NUMPY / 数组索引</div>

<h3>01. 基本切片与布尔索引</h3>

<div class="entry-tags">#NumPy · #视图与副本</div>

```

写出下面程序运行后 `a`、`b`、`c` 的值，并说明原因。

```python
import numpy as np

a = np.array([1, 2, 3, 4])
b = a[1:3]
c = a[a % 2 == 0]
b[0] = 20
c[0] = -1
```

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

结果为：

```text
a: [ 1 20  3  4]
b: [20  3]
c: [-1  4]
```

基本切片 `a[1:3]` 返回视图，`b[0]` 与 `a[1]` 共用数据，所以修改 `b[0]` 会改变 `a`。

布尔索引返回副本。创建 `c` 时得到 `[2, 4]`，此后修改 `a` 或 `c` 都不会影响另一方。

```{=html}

</div></details>

<p class="problem-source">来源：《程序设计与算法基础》W10 向量与矩阵课程笔记（2026-11-17），据笔记改编</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;CS&quot;, &quot;PYTHON&quot;, &quot;NUMPY&quot;, &quot;数组运算&quot;], &quot;tags&quot;: [&quot;NumPy&quot;, &quot;广播&quot;, &quot;axis&quot;], &quot;title&quot;: &quot;按行中心化与广播&quot;}"}

```{=html}

<div class="problem-meta">CS / PYTHON / NUMPY / 数组运算</div>

<h3>02. 按行中心化与广播</h3>

<div class="entry-tags">#NumPy · #广播 · #axis</div>

```

给定：

```python
import numpy as np
A = np.array([[1., 2., 3.], [4., 5., 9.]])
```

（1）执行 `A - A.mean(axis=1)` 会发生什么？

（2）不使用循环，令每行减去该行的均值，写出代码与结果。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

（1）`A.mean(axis=1)` 为 `[2., 6.]`，形状是 `(2,)`。与 `A` 的 `(2, 3)` 从末尾维度对齐时，`2` 与 `3` 不兼容，因此抛出 `ValueError`。

（2）保留被聚合的轴：

```python
centered = A - A.mean(axis=1, keepdims=True)
```

均值形状为 `(2, 1)`，沿列广播，结果为：

```text
[[-1.  0.  1.]
 [-2. -1.  3.]]
```

```{=html}

</div></details>

<p class="problem-source">来源：《程序设计与算法基础》W10 向量与矩阵课程笔记（2026-11-17），据笔记改编</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;CS&quot;, &quot;PYTHON&quot;, &quot;NUMPY&quot;, &quot;矩阵运算&quot;], &quot;tags&quot;: [&quot;NumPy&quot;, &quot;矩阵乘法&quot;, &quot;广播&quot;], &quot;title&quot;: &quot;批量仿射变换的矩阵写法&quot;}"}

```{=html}

<div class="problem-meta">CS / PYTHON / NUMPY / 矩阵运算</div>

<h3>03. 批量仿射变换的矩阵写法</h3>

<div class="entry-tags">#NumPy · #矩阵乘法 · #广播</div>

```

给定：

```python
import numpy as np
X = np.array([[1, 2, 3], [0, 1, 0]])
W = np.array([[1, 0, -1], [2, 1, 0]])
b = np.array([1, -2])
```

`X` 每行是一个样本，单个样本的列向量形式满足 $y=Wx+b$。不使用循环，求全部样本的输出矩阵 `Y`，并写出其形状和值。能否用 `X * W + b` 代替？

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

每个样本按行存放，应右乘 `W.T`：

```python
Y = X @ W.T + b
```

`X`、`W.T` 的形状分别为 `(2, 3)`、`(3, 2)`，乘积形状为 `(2, 2)`。`b` 的形状为 `(2,)`，向每一行广播，得到：

```text
[[-1  2]
 [ 1 -1]]
```

`X * W` 是逐元素乘法，未对输入分量求和，而且本例所得 `(2, 3)` 数组与 `(2,)` 的 `b` 无法广播。因此 `X * W + b` 不能代替上述计算。

```{=html}

</div></details>

<p class="problem-source">来源：《程序设计与算法基础》W10 向量与矩阵课程笔记（2026-11-17），据笔记改编</p>

```

:::

```{=html}

<details id="discussion-2026-11-17" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-17/" data-comment-date="2026-11-17" data-comment-title="每日好题 · 2026-11-17">

<summary>discussion/ <span>2026-11-17 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-16"}

## 2026-11-16 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;Taylor 公式&quot;], &quot;tags&quot;: [&quot;Taylor 公式&quot;, &quot;待定系数法&quot;], &quot;title&quot;: &quot;指数函数商的 Taylor 展开&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / Taylor 公式</div>

<h3>01. 指数函数商的 Taylor 展开</h3>

<div class="entry-tags">#Taylor 公式 · #待定系数法</div>

```

将
$$
F(x)=\frac{x}{e^x-1}
$$
按 $x$ 的非负整数次幂展开，写到 $x^4$，余项用 $o(x^4)$ 表示。在 $x=0$ 处补定义 $F(0)=1$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令
$$
G(x)=\begin{cases}(e^x-1)/x,&x\ne0,\\1,&x=0.\end{cases}
$$
它在零点附近光滑且非零，因此 $F=1/G$ 也光滑，可以作有限阶 Taylor 展开。设
$$
F(x)=c_0+c_1x+c_2x^2+c_3x^3+c_4x^4+o(x^4).
$$
由 $(e^x-1)F(x)=x$，为了比较到决定 $c_4$ 的 $x^5$ 项，写出
$$
e^x-1=x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\frac{x^5}{120}+o(x^5).
$$
因为 $e^x-1=O(x)$，乘积中的余项为 $o(x^5)$。逐次比较系数，得
$$
\begin{aligned}
c_0&=1,\\
c_1+c_0/2&=0,\\
c_2+c_1/2+c_0/6&=0,\\
c_3+c_2/2+c_1/6+c_0/24&=0,\\
c_4+c_3/2+c_2/6+c_1/24+c_0/120&=0.
\end{aligned}
$$
所以 $c_1=-1/2$、$c_2=1/12$、$c_3=0$、$c_4=-1/720$，即
$$
\boxed{\frac{x}{e^x-1}=1-\frac x2+\frac{x^2}{12}-\frac{x^4}{720}+o(x^4).}
$$

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1382 题（据用户笔记整理）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;Taylor 公式&quot;], &quot;tags&quot;: [&quot;Taylor 公式&quot;, &quot;Peano 余项&quot;, &quot;拉格朗日余项&quot;], &quot;title&quot;: &quot;Taylor 余项中值点的极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / Taylor 公式</div>

<h3>02. Taylor 余项中值点的极限</h3>

<div class="entry-tags">#Taylor 公式 · #Peano 余项 · #拉格朗日余项</div>

```

设 $n\ge1$，$f$ 在固定点 $x$ 的邻域内属于 $C^{n+1}$，且 $f^{(n+1)}(x)\ne0$。对每个充分小的非零 $h$，取某个 $\theta(h)\in(0,1)$，使
$$
f(x+h)=\sum_{k=0}^{n-1}\frac{f^{(k)}(x)}{k!}h^k+\frac{h^n}{n!}f^{(n)}(x+\theta(h)h).
$$
证明：
$$
\lim_{h\to0}\theta(h)=\frac1{n+1}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

在固定点 $x$，由 Peano 公式，
$$
f(x+h)=\sum_{k=0}^{n}\frac{f^{(k)}(x)}{k!}h^k+\frac{f^{(n+1)}(x)}{(n+1)!}h^{n+1}+o(h^{n+1}).
$$
与题给等式比较，消去低阶多项式，并除以 $h^n/n!$，得
$$
f^{(n)}(x+\theta h)-f^{(n)}(x)=\frac{h}{n+1}f^{(n+1)}(x)+o(h).\tag{1}
$$
令 $u=\theta(h)h$。因为 $0<\theta<1$，有 $u\to0$，所以
$$
f^{(n)}(x+u)-f^{(n)}(x)=f^{(n+1)}(x)u+o(u).
$$
若 $o(u)=u\varepsilon(u)$，其中 $\varepsilon(u)\to0$，则 $o(u)/h=\theta\varepsilon(u)\to0$，故
$$
f^{(n)}(x+\theta h)-f^{(n)}(x)=\theta h f^{(n+1)}(x)+o(h).\tag{2}
$$
比较（1）、（2），除以非零的 $hf^{(n+1)}(x)$，得
$$
\theta(h)=\frac1{n+1}+o(1).
$$
因此
$$
\boxed{\lim_{h\to0}\theta(h)=\frac1{n+1}.}
$$

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1393 题（据用户笔记整理）</p>

```

:::

```{=html}

<details id="discussion-2026-11-16" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-16/" data-comment-date="2026-11-16" data-comment-title="每日好题 · 2026-11-16">

<summary>discussion/ <span>2026-11-16 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-15"}

## 2026-11-15 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;证明&quot;, &quot;初等变换&quot;], &quot;title&quot;: &quot;置换矩阵的正交性&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>01. 置换矩阵的正交性</h3>

<div class="entry-tags">#证明 · #初等变换</div>

```

矩阵 $A$ 由 $n$ 阶单位矩阵 $E$ 经过若干次行、列互换得到。求 $A^{\mathsf T}A$，并证明结论。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

答案为 $E$。行、列互换保持每行、每列恰有一个 $1$、其余元素全为 $0$ 的性质。设 $A=(a_{ij})$，则
$$
(A^{\mathsf T}A)_{ij}=\sum_{k=1}^n a_{ki}a_{kj}.
$$
当 $i=j$ 时，该和为 $1$；当 $i\ne j$ 时，每行的两个元素不能同时为 $1$，该和为 $0$。故 $A^{\mathsf T}A=E$。

```{=html}

</div></details>

<p class="problem-source">来源：2025–2026 学年秋冬《线性代数（甲）》期中考试 · 第 7 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;证明&quot;, &quot;初等变换&quot;], &quot;title&quot;: &quot;非零矩阵解的存在性&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>02. 非零矩阵解的存在性</h3>

<div class="entry-tags">#证明 · #初等变换</div>

```

设 $A,B,C$ 为 $n$ 阶方阵，满足 $r(A)<r(C)\le n$，且 $BC=O$。证明存在非零矩阵 $X$，使得 $AX=BX$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由秩不等式，
$$
0=r(BC)\ge r(B)+r(C)-n,
$$
所以 $r(B)\le n-r(C)$。因此
$$
r(A-B)\le r(A)+r(B)\le r(A)+n-r(C)<n.
$$
齐次方程组 $(A-B)z=0$ 有非零列向量解 $z$。令
$$
X=(z,0,\ldots,0),
$$
则 $X\ne O$ 且 $(A-B)X=O$，即 $AX=BX$。

```{=html}

</div></details>

<p class="problem-source">来源：2025–2026 学年秋冬《线性代数（甲）》期中考试 · 第 9 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-15" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-15/" data-comment-date="2026-11-15" data-comment-title="每日好题 · 2026-11-15">

<summary>discussion/ <span>2026-11-15 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-14"}

## 2026-11-14 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;逆矩阵&quot;], &quot;tags&quot;: [&quot;矩阵运算&quot;, &quot;秩一更新&quot;], &quot;title&quot;: &quot;秩一更新的逆矩阵&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 逆矩阵</div>

<h3>01. 秩一更新的逆矩阵</h3>

<div class="entry-tags">#矩阵运算 · #秩一更新</div>

```

设 $A$ 为可逆实矩阵，$u,v$ 为相应维数的列向量。证明 $A+uv^{\mathsf T}$ 可逆当且仅当 $1+v^{\mathsf T}A^{-1}u\ne0$，并求其逆矩阵。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

记 $s=v^{\mathsf T}A^{-1}u$。若 $1+s\ne0$，令
$$
X=A^{-1}-\frac{A^{-1}uv^{\mathsf T}A^{-1}}{1+s}.
$$
直接相乘：
$$
(A+uv^{\mathsf T})X
=E+\left(1-\frac1{1+s}-\frac{s}{1+s}\right)uv^{\mathsf T}A^{-1}=E.
$$
因此
$$
(A+uv^{\mathsf T})^{-1}=A^{-1}-\frac{A^{-1}uv^{\mathsf T}A^{-1}}{1+v^{\mathsf T}A^{-1}u}.
$$
若 $1+s=0$，则 $u\ne0$，从而 $A^{-1}u\ne0$，而
$$
(A+uv^{\mathsf T})A^{-1}u=(1+s)u=0.
$$
故矩阵不可逆。

```{=html}

</div></details>

<p class="problem-source">来源：线性代数复习 · 特殊矩阵求逆与 Sherman–Morrison 公式</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;逆矩阵&quot;], &quot;tags&quot;: [&quot;矩阵运算&quot;, &quot;秩一更新&quot;], &quot;title&quot;: &quot;对角矩阵加全一矩阵&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 逆矩阵</div>

<h3>02. 对角矩阵加全一矩阵</h3>

<div class="entry-tags">#矩阵运算 · #秩一更新</div>

```

求矩阵的逆：
$$
M=\begin{pmatrix}2&1&1\\1&3&1\\1&1&4\end{pmatrix}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

写成 $M=D+ee^{\mathsf T}$，其中
$$
D=\operatorname{diag}(1,2,3),\qquad e=(1,1,1)^{\mathsf T}.
$$
有
$$
D^{-1}=\operatorname{diag}(1,\tfrac12,\tfrac13),\qquad
1+e^{\mathsf T}D^{-1}e=\frac{17}{6}.
$$
由秩一更新公式，
$$
M^{-1}=D^{-1}-\frac6{17}(D^{-1}e)(D^{-1}e)^{\mathsf T}
=\frac1{17}\begin{pmatrix}11&-3&-2\\-3&7&-1\\-2&-1&5\end{pmatrix}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：线性代数复习 · 特殊矩阵求逆与 Sherman–Morrison 公式</p>

```

:::

```{=html}

<details id="discussion-2026-11-14" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-14/" data-comment-date="2026-11-14" data-comment-title="每日好题 · 2026-11-14">

<summary>discussion/ <span>2026-11-14 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-13"}

## 2026-11-13 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;证明&quot;, &quot;矩阵运算&quot;], &quot;title&quot;: &quot;矩阵方程与行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>01. 矩阵方程与行列式</h3>

<div class="entry-tags">#证明 · #矩阵运算</div>

```

设 $A,B,C$ 为三阶实矩阵，$B$ 可逆，$C=\operatorname{diag}(1,2,-1)$，且 $2BA+CB=O$。求 $|A+3E|$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由题设，
$$
B(2A+6E)=(6E-C)B.
$$
取行列式并约去 $|B|\ne0$，得
$$
8|A+3E|=|6E-C|=5\cdot4\cdot7=140.
$$
故 $|A+3E|=\dfrac{35}{2}$。

```{=html}

</div></details>

<p class="problem-source">来源：2020–2021 学年秋冬《线性代数（甲）》期中第 2 题（等价整理）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;证明&quot;, &quot;矩阵运算&quot;], &quot;title&quot;: &quot;秩一更新的行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>02. 秩一更新的行列式</h3>

<div class="entry-tags">#证明 · #矩阵运算</div>

```

设 $A$ 为 $n$ 阶可逆矩阵，$\alpha,\beta$ 为两个 $n$ 维列向量，证明：
$$
|A+\alpha\beta^{\mathsf T}|=|A|+\beta^{\mathsf T}A^*\alpha.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令
$$
M=\begin{pmatrix}A&\alpha\\-\beta^{\mathsf T}&1\end{pmatrix}.
$$
分别作分块消元，得
$$
M\begin{pmatrix}E&O\\\beta^{\mathsf T}&1\end{pmatrix}
=\begin{pmatrix}A+\alpha\beta^{\mathsf T}&\alpha\\O&1\end{pmatrix},
$$
以及
$$
\begin{pmatrix}E&O\\\beta^{\mathsf T}A^{-1}&1\end{pmatrix}M
=\begin{pmatrix}A&\alpha\\O&1+\beta^{\mathsf T}A^{-1}\alpha\end{pmatrix}.
$$
两个消元矩阵的行列式均为 $1$，故
$$
|A+\alpha\beta^{\mathsf T}|=|M|
=|A|(1+\beta^{\mathsf T}A^{-1}\alpha)
=|A|+\beta^{\mathsf T}A^*\alpha.
$$

```{=html}

</div></details>

<p class="problem-source">来源：2019–2020 学年秋冬《线性代数（甲）》期中第 8 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-13" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-13/" data-comment-date="2026-11-13" data-comment-title="每日好题 · 2026-11-13">

<summary>discussion/ <span>2026-11-13 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-12"}

## 2026-11-12 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵的秩&quot;], &quot;tags&quot;: [&quot;证明&quot;, &quot;列空间&quot;], &quot;title&quot;: &quot;矩阵秩与右因子分解&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵的秩</div>

<h3>01. 矩阵秩与右因子分解</h3>

<div class="entry-tags">#证明 · #列空间</div>

```

设 $A,B$ 是两个 $n$ 阶实方阵，证明：$r(A)=r(AB)$ 当且仅当存在 $n$ 阶实方阵 $C$ 使得 $A=ABC$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

若 $A=ABC$，则
$$
r(A)=r(ABC)\le r(AB)\le r(A),
$$
故 $r(A)=r(AB)$。

反之，$AB$ 的每一列都是 $A$ 的列向量的线性组合，故
$$
\operatorname{Col}(AB)\subseteq\operatorname{Col}(A).
$$
由两者维数相同，得列空间相等。记 $A=(a_1,\ldots,a_n)$，对每个 $j$，存在列向量 $c_j$ 使得 $a_j=ABc_j$。取 $C=(c_1,\ldots,c_n)$，即得 $A=ABC$。

```{=html}

</div></details>

<p class="problem-source">来源：2020–2021 学年秋冬《线性代数（甲）》期中考试 · 第 7 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-12" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-12/" data-comment-date="2026-11-12" data-comment-title="每日好题 · 2026-11-12">

<summary>discussion/ <span>2026-11-12 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-11"}

## 2026-11-11 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;正交矩阵&quot;, &quot;转置&quot;, &quot;行列式乘法&quot;], &quot;title&quot;: &quot;正交矩阵之和的行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>01. 正交矩阵之和的行列式</h3>

<div class="entry-tags">#正交矩阵 · #转置 · #行列式乘法</div>

```

设 $A,B$ 为 $n$ 阶实矩阵，满足 $AA^{\mathrm T}=E$、$BB^{\mathrm T}=E$，且 $\det A+\det B=0$。求 $\det(A+B)$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $AA^{\mathrm T}=E$、$BB^{\mathrm T}=E$，知 $A,B$ 可逆，且 $A^{\mathrm T}A=B^{\mathrm T}B=E$。于是
$$
A+B=AB^{\mathrm T}B+AA^{\mathrm T}B
=A(B^{\mathrm T}+A^{\mathrm T})B=A(A+B)^{\mathrm T}B.
$$
两边取行列式，得
$$
\det(A+B)=\det A\cdot\det(A+B)\cdot\det B.
$$
又 $(\det A)^2=(\det B)^2=1$，且 $\det B=-\det A$，所以 $\det A\det B=-1$。故
$$
2\det(A+B)=0,\qquad\boxed{\det(A+B)=0}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：《线性代数习题精选精解》第 1.22 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵的秩&quot;], &quot;tags&quot;: [&quot;分块矩阵&quot;, &quot;初等变换&quot;], &quot;title&quot;: &quot;对称分块矩阵的秩&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵的秩</div>

<h3>02. 对称分块矩阵的秩</h3>

<div class="entry-tags">#分块矩阵 · #初等变换</div>

```

设 $A,B$ 为数域 $P$ 上的 $n$ 阶矩阵，
$$
M=\begin{pmatrix}A&B\\B&A\end{pmatrix}.
$$
证明：
$$
r(M)\ge r(A+B)+r(A-B).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

先将第一块行加上第二块行，再将第二块列减去第一块列，最后将第二块行加上第一块行的 $-\frac12$ 倍，得
$$
\begin{aligned}
\begin{pmatrix}A&B\\B&A\end{pmatrix}
&\longrightarrow\begin{pmatrix}A+B&A+B\\B&A\end{pmatrix}\\
&\longrightarrow\begin{pmatrix}A+B&0\\B&A-B\end{pmatrix}\\
&\longrightarrow\begin{pmatrix}A+B&0\\-\frac12(A-B)&A-B\end{pmatrix}.
\end{aligned}
$$
再将第一块列加上第二块列的 $\frac12$ 倍，得
$$
\begin{pmatrix}A+B&0\\0&A-B\end{pmatrix}.
$$
上述操作均为初等行、列变换，不改变秩。因此
$$
r(M)=r\begin{pmatrix}A+B&0\\0&A-B\end{pmatrix}
=r(A+B)+r(A-B),
$$
从而原不等式成立。

```{=html}

</div></details>

<p class="problem-source">来源：2018–2019 学年秋冬《线性代数（甲）》期中考试 · 第 7 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-11" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-11/" data-comment-date="2026-11-11" data-comment-title="每日好题 · 2026-11-11">

<summary>discussion/ <span>2026-11-11 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-10"}

## 2026-11-10 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵的秩&quot;], &quot;tags&quot;: [&quot;等价标准形&quot;, &quot;矩阵构造&quot;], &quot;title&quot;: &quot;构造指定秩的零乘积矩阵&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵的秩</div>

<h3>01. 构造指定秩的零乘积矩阵</h3>

<div class="entry-tags">#等价标准形 · #矩阵构造</div>

```

设 $A$ 为 $m\times n$ 矩阵，$r(A)=r$。证明：存在 $n\times n$ 矩阵 $B$，满足 $r(B)=n-r$，且 $AB=0$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由矩阵的等价标准形，存在可逆矩阵 $P,Q$，使
$$
PAQ=J=\begin{pmatrix}E_r&0\\0&0\end{pmatrix}_{m\times n}.
$$
令
$$
D=\operatorname{diag}(\underbrace{0,\ldots,0}_{r},\underbrace{1,\ldots,1}_{n-r}),\qquad B=QD.
$$
因为 $JD=0$，所以
$$
AB=AQD=P^{-1}JD=0.
$$
又 $Q$ 可逆，故 $r(B)=r(QD)=r(D)=n-r$。此构造也适用于 $r=0$ 或 $r=n$。

```{=html}

</div></details>

<p class="problem-source">来源：2017–2018 学年秋冬《线性代数（甲）》期中考试 · 第 4 题（历年卷合集整理：macanine）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;分块行列式&quot;, &quot;可交换矩阵&quot;, &quot;多项式恒等式&quot;], &quot;title&quot;: &quot;可交换条件下的分块行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>02. 可交换条件下的分块行列式</h3>

<div class="entry-tags">#分块行列式 · #可交换矩阵 · #多项式恒等式</div>

```

设 $A,B,C,D$ 均为 $n$ 阶实矩阵，且 $AC=CA$。证明：
$$
\begin{vmatrix}A&D\\C&B\end{vmatrix}=\det(AB-CD).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

先设 $A$ 可逆。由 $AC=CA$，
$$
\begin{pmatrix}E&0\\-C&A\end{pmatrix}
\begin{pmatrix}A&D\\C&B\end{pmatrix}
=\begin{pmatrix}A&D\\0&AB-CD\end{pmatrix}.
$$
两边取行列式，得
$$
\det A\cdot\begin{vmatrix}A&D\\C&B\end{vmatrix}
=\det A\cdot\det(AB-CD).
$$
约去非零的 $\det A$，即得结论。

对一般的 $A$，令 $A_t=A+tE$，仍有 $A_tC=CA_t$。因为 $\det(A+tE)$ 是关于 $t$ 的 $n$ 次首一多项式，除有限多个实数 $t$ 外，$A_t$ 都可逆。由已证情形，
$$
\begin{vmatrix}A+tE&D\\C&B\end{vmatrix}
=\det\bigl((A+tE)B-CD\bigr)
$$
对无穷多个实数 $t$ 成立。两边都是关于 $t$ 的多项式，故恒等。令 $t=0$，即得所证。

```{=html}

</div></details>

<p class="problem-source">来源：2017–2018 学年秋冬《线性代数（甲）》期中考试 · 第 7 题（历年卷合集整理：macanine）</p>

```

:::

```{=html}

<details id="discussion-2026-11-10" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-10/" data-comment-date="2026-11-10" data-comment-title="每日好题 · 2026-11-10">

<summary>discussion/ <span>2026-11-10 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-09"}

## 2026-11-09 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵运算&quot;], &quot;tags&quot;: [&quot;矩阵乘法&quot;, &quot;逆矩阵&quot;], &quot;title&quot;: &quot;互为逆矩阵条件下的平方和&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵运算</div>

<h3>01. 互为逆矩阵条件下的平方和</h3>

<div class="entry-tags">#矩阵乘法 · #逆矩阵</div>

```

设 $A,B,C$ 均为 $n$ 阶方阵，且 $AB=BC=CA=E$，其中 $E$ 为单位矩阵，则 $A^2+B^2+C^2=$（　）。

（A）$3E$　（B）$2E$　（C）$E$　（D）$0$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由矩阵乘法的结合律，
$$
\begin{aligned}
A^2&=A(BC)A=(AB)(CA)=E,\\
B^2&=B(CA)B=(BC)(AB)=E,\\
C^2&=C(AB)C=(CA)(BC)=E.
\end{aligned}
$$
所以 $A^2+B^2+C^2=3E$，选（A）。

```{=html}

</div></details>

<p class="problem-source">来源：《线性代数习题精选精解》第 1.4 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵运算&quot;], &quot;tags&quot;: [&quot;矩阵乘法&quot;, &quot;转置&quot;, &quot;行列式&quot;], &quot;title&quot;: &quot;矩阵运算恒等式的辨析&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵运算</div>

<h3>02. 矩阵运算恒等式的辨析</h3>

<div class="entry-tags">#矩阵乘法 · #转置 · #行列式</div>

```

已知 $A,B$ 均为 $n$ 阶方阵，$E$ 为单位矩阵，则下列结论中必然成立的是（　）。

（A）$(A+B)^2=A^2+2AB+B^2$。

（B）$(AB)^{\mathrm T}=A^{\mathrm T}B^{\mathrm T}$。

（C）$AB=0$ 时，$A=0$ 或 $B=0$。

（D）$\det(A+AB)=0\iff\det A=0$ 或 $\det(E+B)=0$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

选（D）。因为
$$
\det(A+AB)=\det\bigl(A(E+B)\bigr)=\det A\cdot\det(E+B),
$$
乘积为零当且仅当至少一个因子为零。

（A）的正确展开式为 $(A+B)^2=A^2+AB+BA+B^2$；（B）的正确公式为 $(AB)^{\mathrm T}=B^{\mathrm T}A^{\mathrm T}$。例如取
$$
A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}0&1\\0&0\end{pmatrix},
$$
则 $AB=B$、$BA=0$，可同时否定（A）、（B）。

对（C），取
$$
A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\0&1\end{pmatrix},
$$
则 $A,B$ 均非零，但 $AB=0$。

```{=html}

</div></details>

<p class="problem-source">来源：《线性代数习题精选精解》第 1.5 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵的幂&quot;], &quot;tags&quot;: [&quot;相似矩阵&quot;, &quot;分块矩阵&quot;, &quot;周期性&quot;], &quot;title&quot;: &quot;相似矩阵的高次幂&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵的幂</div>

<h3>03. 相似矩阵的高次幂</h3>

<div class="entry-tags">#相似矩阵 · #分块矩阵 · #周期性</div>

```

设
$$
A=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&-1\end{pmatrix},\qquad B=P^{-1}AP,
$$
其中 $P$ 为三阶可逆矩阵，求 $B^{2004}-2A^2$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

直接计算得
$$
A^2=\begin{pmatrix}-1&0&0\\0&-1&0\\0&0&1\end{pmatrix},\qquad A^4=E.
$$
所以 $A^{2004}=(A^4)^{501}=E$。由相似关系，
$$
B^{2004}=P^{-1}A^{2004}P=E.
$$
因此
$$
\boxed{B^{2004}-2A^2=\begin{pmatrix}3&0&0\\0&3&0\\0&0&-1\end{pmatrix}.}
$$

```{=html}

</div></details>

<p class="problem-source">来源：《线性代数习题精选精解》第 1.13 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-09" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-09/" data-comment-date="2026-11-09" data-comment-title="每日好题 · 2026-11-09">

<summary>discussion/ <span>2026-11-09 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-08"}

## 2026-11-08 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵的秩&quot;], &quot;tags&quot;: [&quot;矩阵等价&quot;, &quot;等价标准形&quot;], &quot;title&quot;: &quot;矩阵等价与秩&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵的秩</div>

<h3>01. 矩阵等价与秩</h3>

<div class="entry-tags">#矩阵等价 · #等价标准形</div>

```

设 $A,B$ 为 $m\times n$ 矩阵，证明：$A,B$ 等价的充要条件是 $r(A)=r(B)$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

必要性：若 $A,B$ 等价，则存在可逆矩阵 $P,Q$，使 $PAQ=B$。所以
$$
r(A)=r(PAQ)=r(B).
$$
充分性：设 $r(A)=r(B)=r$。由矩阵的等价标准形，存在可逆矩阵 $P_1,Q_1,P_2,Q_2$，使
$$
P_1AQ_1=P_2BQ_2=
\begin{pmatrix}
E_r&0\\
0&0
\end{pmatrix}_{m\times n}.
$$
从而
$$
B=(P_2^{-1}P_1)A(Q_1Q_2^{-1}).
$$
左右两侧的乘子均可逆，故 $A,B$ 等价。

```{=html}

</div></details>

<p class="problem-source">来源：《线性代数习题精选精解》第 4.19 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵的秩&quot;], &quot;tags&quot;: [&quot;幂等矩阵&quot;, &quot;矩阵的秩&quot;, &quot;可逆矩阵&quot;], &quot;title&quot;: &quot;两个幂等矩阵的秩相等&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵的秩</div>

<h3>02. 两个幂等矩阵的秩相等</h3>

<div class="entry-tags">#幂等矩阵 · #矩阵的秩 · #可逆矩阵</div>

```

设 $n$ 阶方阵 $A,B$ 满足 $A^2=A$、$B^2=B$，且 $E-A-B$ 可逆，其中 $E$ 为 $n$ 阶单位矩阵。证明：
$$
r(A)=r(B).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

证法一：由 $E-A-B$ 可逆，
$$
n=r(E-A-B)\le r(E-A)+r(B),
$$
所以 $r(B)\ge n-r(E-A)$。又由 $A^2=A$，得 $A(E-A)=0$，于是
$$
r(A)+r(E-A)\le n.
$$
从而
$$
r(B)\ge n-r(E-A)\ge r(A).
$$
交换 $A,B$，同理得 $r(A)\ge r(B)$，故 $r(A)=r(B)$。

证法二：由
$$
A(E-A-B)=A-A^2-AB=-AB,
$$
且 $E-A-B$ 可逆，得 $r(A)=r(AB)$。又
$$
(E-A-B)B=B-AB-B^2=-AB,
$$
故 $r(B)=r(AB)$。因此 $r(A)=r(B)$。

```{=html}

</div></details>

<p class="problem-source">来源：《线性代数习题精选精解》第 4.20 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-08" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-08/" data-comment-date="2026-11-08" data-comment-title="每日好题 · 2026-11-08">

<summary>discussion/ <span>2026-11-08 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-07"}

## 2026-11-07 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;证明题&quot;], &quot;tags&quot;: [&quot;数列极限&quot;, &quot;介值定理&quot;, &quot;单调有界&quot;], &quot;title&quot;: &quot;加权幂和方程的根与极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 证明题</div>

<h3>01. 加权幂和方程的根与极限</h3>

<div class="entry-tags">#数列极限 · #介值定理 · #单调有界</div>

```

设 $n$ 为正整数，
$$
r_n(x)=x+2x^2+\cdots+nx^n.
$$
（1）证明：存在唯一的 $x_n\in(0,1)$，使得 $r_n(x_n)=\frac12$。

（2）求 $\displaystyle\lim_{n\to\infty}x_n$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

（1）$r_n$ 在 $[0,1]$ 上连续，且
$$
r_n(0)=0<\frac12<r_n(1)=\frac{n(n+1)}2.
$$
由介值定理，根 $x_n\in(0,1)$ 存在。又
$$
r_n'(x)=1+2^2x+\cdots+n^2x^{n-1}>0\qquad(0<x<1),
$$
故根唯一。

（2）由 $r_{n+1}(x_n)=\frac12+(n+1)x_n^{n+1}>\frac12$，得 $x_{n+1}<x_n$。又 $x_1=\frac12$，所以 $0<x_n\le\frac12$，数列收敛，记极限为 $L\in[0,\frac12]$。

将有限等比和求导，得
$$
r_n(x)=\frac{x-(n+1)x^{n+1}+nx^{n+2}}{(1-x)^2}.
$$
代入 $x=x_n$。因 $0<x_n\le\frac12$，含 $nx_n^{n+1}$ 的项趋于零，令 $n\to\infty$，得
$$
\frac{L}{(1-L)^2}=\frac12,\qquad L^2-4L+1=0.
$$
由 $L\in[0,\frac12]$，得 $\boxed{L=2-\sqrt3}$。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年微积分（甲）Ⅰ期中考试（2026-11-07，用户提供题目手记）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;证明题&quot;], &quot;tags&quot;: [&quot;达布定理&quot;, &quot;导数介值性&quot;, &quot;辅助函数&quot;], &quot;title&quot;: &quot;达布定理：导数的介值性&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 证明题</div>

<h3>02. 达布定理：导数的介值性</h3>

<div class="entry-tags">#达布定理 · #导数介值性 · #辅助函数</div>

```

证明达布定理：设 $f$ 在区间 $I$ 上可导，$a,b\in I$，$a<b$。若 $\lambda$ 严格介于 $f'(a)$ 与 $f'(b)$ 之间，则存在 $\xi\in(a,b)$，使得
$$
f'(\xi)=\lambda.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

先设 $f'(a)<\lambda<f'(b)$，令 $g(x)=f(x)-\lambda x$。则 $g$ 在 $[a,b]$ 上连续，且
$$
g'(a)<0,\qquad g'(b)>0.
$$
由导数定义，对充分小的 $h>0$，有
$$
g(a+h)<g(a),\qquad g(b-h)<g(b).
$$
所以 $a,b$ 均不是 $g$ 在 $[a,b]$ 上的最小值点。由最值定理，$g$ 在某个 $\xi\in(a,b)$ 处取得最小值。由费马定理，
$$
g'(\xi)=0,\qquad f'(\xi)=\lambda.
$$
若 $f'(a)>\lambda>f'(b)$，对 $-f$ 与 $-\lambda$ 应用上述结论即可。

```{=html}

</div></details>

<p class="problem-source">来源：达布定理（用户指定）</p>

```

:::

```{=html}

<details id="discussion-2026-11-07" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-07/" data-comment-date="2026-11-07" data-comment-title="每日好题 · 2026-11-07">

<summary>discussion/ <span>2026-11-07 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-06"}

## 2026-11-06 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;极限&quot;], &quot;tags&quot;: [&quot;有理化&quot;, &quot;二阶无穷小&quot;], &quot;title&quot;: &quot;根式差的二阶极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 极限</div>

<h3>01. 根式差的二阶极限</h3>

<div class="entry-tags">#有理化 · #二阶无穷小</div>

```

求极限
$$
\lim_{x\to0}\frac{\sqrt{1+2x+3x^2}-1-x}{x^2}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

分子有理化，得
$$
\frac{\sqrt{1+2x+3x^2}-1-x}{x^2}
=\frac{2}{\sqrt{1+2x+3x^2}+1+x}\longrightarrow\boxed{1}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：错题自编</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;不等式&quot;], &quot;tags&quot;: [&quot;二项式定理&quot;, &quot;严格不等式&quot;], &quot;title&quot;: &quot;二项式幂的严格估计&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 不等式</div>

<h3>02. 二项式幂的严格估计</h3>

<div class="entry-tags">#二项式定理 · #严格不等式</div>

```

证明：
$$
2<\left(1+\frac1{100}\right)^{100}<3.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由二项式定理，
$$
\left(1+\frac1{100}\right)^{100}
=2+\sum_{k=2}^{100}\binom{100}{k}\frac1{100^k}>2.
$$
对 $2\le k\le100$，有
$$
\binom{100}{k}\frac1{100^k}
=\frac1{k!}\prod_{j=0}^{k-1}\left(1-\frac j{100}\right)<\frac1{k!}\le\frac1{2^{k-1}}.
$$
故
$$
\left(1+\frac1{100}\right)^{100}
<2+\sum_{k=2}^{100}\frac1{2^{k-1}}<3.
$$

```{=html}

</div></details>

<p class="problem-source">来源：错题自编</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;导数&quot;], &quot;tags&quot;: [&quot;参数方程&quot;, &quot;二阶导数&quot;], &quot;title&quot;: &quot;参数方程中对 y 的二阶导数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 导数</div>

<h3>03. 参数方程中对 y 的二阶导数</h3>

<div class="entry-tags">#参数方程 · #二阶导数</div>

```

设 $x=t^2+t$，$y=t^3+t$，求
$$
\left.\frac{d^2x}{dy^2}\right|_{t=0}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

因 $dy/dt=3t^2+1>0$，
$$
\frac{dx}{dy}=\frac{2t+1}{3t^2+1},\qquad
\frac{d^2x}{dy^2}=\frac1{3t^2+1}\frac d{dt}\left(\frac{2t+1}{3t^2+1}\right)
=\frac{2(3t^2+1)-6t(2t+1)}{(3t^2+1)^3}.
$$
代入 $t=0$，得 $\boxed{2}$。

```{=html}

</div></details>

<p class="problem-source">来源：错题自编</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;高阶导数&quot;], &quot;tags&quot;: [&quot;莱布尼兹公式&quot;, &quot;调和数&quot;], &quot;title&quot;: &quot;幂函数与对数乘积的 n 阶导数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 高阶导数</div>

<h3>04. 幂函数与对数乘积的 n 阶导数</h3>

<div class="entry-tags">#莱布尼兹公式 · #调和数</div>

```

设 $n$ 为正整数，$x>0$，求
$$
\frac{d^n}{dx^n}(x^n\ln x).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

记 $H_n=\sum_{k=1}^n1/k$。由莱布尼兹公式及
$$
(\ln x)^{(k)}=(-1)^{k-1}(k-1)!x^{-k}\qquad(k\ge1),
$$
得
$$
\frac{d^n}{dx^n}(x^n\ln x)
=n!\left[\ln x+\sum_{k=1}^n(-1)^{k-1}\binom nk\frac1k\right].
$$
其中
$$
\sum_{k=1}^n(-1)^{k-1}\binom nk\frac1k
=\int_0^1\frac{1-(1-t)^n}{t}\,dt
=\int_0^1\sum_{j=0}^{n-1}(1-t)^j\,dt=H_n.
$$
因此结果为 $\boxed{n!(\ln x+H_n)}$。

```{=html}

</div></details>

<p class="problem-source">来源：错题自编</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列&quot;], &quot;tags&quot;: [&quot;单调有界&quot;, &quot;递推数列&quot;], &quot;title&quot;: &quot;对数递推数列的收敛性&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列</div>

<h3>05. 对数递推数列的收敛性</h3>

<div class="entry-tags">#单调有界 · #递推数列</div>

```

设 $a_1=1$，$a_{n+1}=\ln(1+a_n)$。证明数列 $\{a_n\}$ 收敛，并求其极限。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

对任意 $u>0$，有 $0<\ln(1+u)<u$。由归纳法，
$$
0<a_{n+1}<a_n\le1.
$$
故数列单调递减且有下界，存在极限 $L\ge0$。由连续性，$L=\ln(1+L)$。若 $L>0$，则 $\ln(1+L)<L$，矛盾。因此 $\boxed{L=0}$。

```{=html}

</div></details>

<p class="problem-source">来源：错题自编</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列&quot;], &quot;tags&quot;: [&quot;Cesàro 平均&quot;, &quot;数列极限&quot;], &quot;title&quot;: &quot;收敛数列的算术平均&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列</div>

<h3>06. 收敛数列的算术平均</h3>

<div class="entry-tags">#Cesàro 平均 · #数列极限</div>

```

设 $a_n\to A$，证明
$$
\frac1n\sum_{k=1}^n a_k\longrightarrow A.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

任给 $\varepsilon>0$，取 $N$，使 $k>N$ 时 $|a_k-A|<\varepsilon/2$。令
$$
C=\sum_{k=1}^N|a_k-A|.
$$
当 $n>N$ 且 $n>2C/\varepsilon$ 时，
$$
\left|\frac1n\sum_{k=1}^n a_k-A\right|
\le\frac Cn+\frac1n\sum_{k=N+1}^n|a_k-A|
<\frac\varepsilon2+\frac\varepsilon2=\varepsilon.
$$
故结论成立。

```{=html}

</div></details>

<p class="problem-source">来源：错题自编</p>

```

:::

```{=html}

<details id="discussion-2026-11-06" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-06/" data-comment-date="2026-11-06" data-comment-title="每日好题 · 2026-11-06">

<summary>discussion/ <span>2026-11-06 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-05"}

## 2026-11-05 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;函数&quot;], &quot;tags&quot;: [&quot;Python&quot;, &quot;返回值&quot;], &quot;title&quot;: &quot;函数的返回值&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 函数</div>

<h3>01. 函数的返回值</h3>

<div class="entry-tags">#Python · #返回值</div>

```

下面的 `print` 会看到什么？

```python
def f(n):
    n = n + 1
print(f(2))
```

- A. 3
- B. 2
- C. `None`
- D. 语法错误

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**答案：C。**

函数没有执行 `return` 语句时，返回值为 `None`。`n = n + 1` 只修改函数内的局部变量，因此 `print(f(2))` 输出：

```text
None
```

```{=html}

</div></details>

<p class="problem-source">来源：FIP 期中考试 · 第 7 题</p>

```

:::

```{=html}

<details id="discussion-2026-11-05" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-05/" data-comment-date="2026-11-05" data-comment-title="每日好题 · 2026-11-05">

<summary>discussion/ <span>2026-11-05 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-04"}

## 2026-11-04 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;导数&quot;], &quot;tags&quot;: [&quot;三角多项式&quot;, &quot;系数估计&quot;], &quot;title&quot;: &quot;三角多项式的系数和估计&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 导数</div>

<h3>01. 三角多项式的系数和估计</h3>

<div class="entry-tags">#三角多项式 · #系数估计</div>

```

设 $a_1,a_2,\ldots,a_n$ 为常数，记

$$
f(x)=\sum_{k=1}^n a_k\sin kx,\qquad
g(x)=\sum_{j=1}^n a_{n-j+1}\sin jx.
$$

已知 $|f(x)|\le|\sin x|$，$|g(x)|\le|\sin x|$，求证

$$
\left|\sum_{k=1}^n a_k\right|\le\frac{2}{n+1}.
$$

提示：考虑 $f'(0),g'(0)$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $f(0)=g(0)=0$ 及题设不等式，得 $|f'(0)|\le1$，$|g'(0)|\le1$。又

$$
f'(0)=\sum_{k=1}^n ka_k,\qquad
g'(0)=\sum_{k=1}^n(n-k+1)a_k.
$$

故

$$
\left|\sum_{k=1}^n a_k\right|
=\frac{|f'(0)+g'(0)|}{n+1}
\le\frac{2}{n+1}.
$$

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年微积分（甲）Ⅰ期中模拟卷 · 第 10 题 B</p>

```

:::

```{=html}

<details id="discussion-2026-11-04" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-04/" data-comment-date="2026-11-04" data-comment-title="每日好题 · 2026-11-04">

<summary>discussion/ <span>2026-11-04 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-03"}

## 2026-11-03 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;期中复习&quot;], &quot;tags&quot;: [&quot;列表&quot;, &quot;别名&quot;], &quot;title&quot;: &quot;别名、浅拷贝与返回值&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 期中复习</div>

<h3>01. 别名、浅拷贝与返回值</h3>

<div class="entry-tags">#列表 · #别名</div>

```

写出程序的完整输出：

```python
a = [[1], [2]]
b = a[:]
b[0].append(3)
b[1] = [9]
print(a)
print(b)
print(a.reverse())
print(a)
```

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

```text
[[1, 3], [2]]
[[1, 3], [9]]
None
[[2], [1, 3]]
```

切片创建外层新列表，内层列表仍共享。`reverse()`原地修改并返回`None`。

```{=html}

</div></details>

<p class="problem-source">来源：FIP W1–W8 期中复习笔记 · 程序输出</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;期中复习&quot;], &quot;tags&quot;: [&quot;字典&quot;, &quot;程序输出&quot;], &quot;title&quot;: &quot;字典方法与插入顺序&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 期中复习</div>

<h3>02. 字典方法与插入顺序</h3>

<div class="entry-tags">#字典 · #程序输出</div>

```

写出程序的完整输出：

```python
d = {}
for x in ['b','a','b']:
    d[x] = d.get(x,0) + 1
print(d.get('c',0), 'c' in d)
print(d.setdefault('c',4))
print(list(d.items()))
```

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

```text
0 False
4
[('b', 2), ('a', 1), ('c', 4)]
```

`get`不插入键；`setdefault`在缺键时插入。字典保留键首次插入的顺序。

```{=html}

</div></details>

<p class="problem-source">来源：FIP W1–W8 期中复习笔记 · 程序输出</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;期中复习&quot;], &quot;tags&quot;: [&quot;递归&quot;, &quot;程序输出&quot;], &quot;title&quot;: &quot;递归的递进与回归&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 期中复习</div>

<h3>03. 递归的递进与回归</h3>

<div class="entry-tags">#递归 · #程序输出</div>

```

写出程序的完整输出，注意空格：

```python
def walk(n):
    if n == 0:
        return
    print(n, end=' ')
    walk(n-1)
    print(n, end=' ')
walk(3)
print()
```

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

```text
3 2 1 1 2 3 
```

递归前依次输出`3 2 1`，返回时依次输出`1 2 3`。最后一个`3`后仍有一个空格，然后换行。

```{=html}

</div></details>

<p class="problem-source">来源：FIP W1–W8 期中复习笔记 · 程序输出</p>

```

:::

```{=html}

<details id="discussion-2026-11-03" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-03/" data-comment-date="2026-11-03" data-comment-title="每日好题 · 2026-11-03">

<summary>discussion/ <span>2026-11-03 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-02"}

## 2026-11-02 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;高阶导数&quot;], &quot;tags&quot;: [&quot;莱布尼兹公式&quot;, &quot;递推关系&quot;], &quot;title&quot;: &quot;反正弦函数在原点的高阶导数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 高阶导数</div>

<h3>01. 反正弦函数在原点的高阶导数</h3>

<div class="entry-tags">#莱布尼兹公式 · #递推关系</div>

```

利用莱布尼兹公式，求函数 $y=\arcsin x$ 的 $y^{(n)}(0)$，其中 $n\ge1$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $(1-x^2)y''-xy'=0$，求 $r$ 阶导数并令 $x=0$，由莱布尼兹公式得
$$
y^{(r+2)}(0)=r^2y^{(r)}(0)\qquad(r\ge0).
$$
结合 $y(0)=0,y'(0)=1$，得
$$
\boxed{y^{(2m)}(0)=0\ (m\ge1),\qquad y^{(2m+1)}(0)=[(2m-1)!!]^2\ (m\ge0).}
$$
约定 $(-1)!!=1$。

```{=html}

</div></details>

<p class="problem-source">来源：微积分习题课</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;高阶导数&quot;], &quot;tags&quot;: [&quot;莱布尼兹公式&quot;, &quot;递推关系&quot;], &quot;title&quot;: &quot;反正切函数在原点的高阶导数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 高阶导数</div>

<h3>02. 反正切函数在原点的高阶导数</h3>

<div class="entry-tags">#莱布尼兹公式 · #递推关系</div>

```

利用莱布尼兹公式，求函数 $y=\arctan x$ 的 $y^{(n)}(0)$，其中 $n\ge1$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $(1+x^2)y'=1$，求 $r$ 阶导数并令 $x=0$，得
$$
y^{(r+1)}(0)=-r(r-1)y^{(r-1)}(0)\qquad(r\ge2).
$$
又 $y'(0)=1,y''(0)=0$，故
$$
\boxed{y^{(2m)}(0)=0\ (m\ge1),\qquad y^{(2m+1)}(0)=(-1)^m(2m)!\ (m\ge0).}
$$

```{=html}

</div></details>

<p class="problem-source">来源：微积分习题课</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;高阶导数&quot;], &quot;tags&quot;: [&quot;莱布尼兹公式&quot;, &quot;递推关系&quot;], &quot;title&quot;: &quot;根式函数在原点的高阶导数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 高阶导数</div>

<h3>03. 根式函数在原点的高阶导数</h3>

<div class="entry-tags">#莱布尼兹公式 · #递推关系</div>

```

利用莱布尼兹公式，求函数 $y=\sqrt{1-x^2}$ 的 $y^{(n)}(0)$，其中 $n\ge1$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $(1-x^2)y'+xy=0$，求 $r$ 阶导数并令 $x=0$，得
$$
y^{(r+1)}(0)=r(r-2)y^{(r-1)}(0)\qquad(r\ge1).
$$
又 $y(0)=1,y'(0)=0$，故
$$
\boxed{y^{(2m+1)}(0)=0\ (m\ge0),\qquad y^{(2m)}(0)=-(2m-1)!!(2m-3)!!\ (m\ge1).}
$$
约定 $(-1)!!=1$。

```{=html}

</div></details>

<p class="problem-source">来源：微积分习题课</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;高阶导数&quot;], &quot;tags&quot;: [&quot;莱布尼兹公式&quot;, &quot;递推关系&quot;], &quot;title&quot;: &quot;对数函数在原点的高阶导数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 高阶导数</div>

<h3>04. 对数函数在原点的高阶导数</h3>

<div class="entry-tags">#莱布尼兹公式 · #递推关系</div>

```

利用莱布尼兹公式，求函数 $y=\ln(1+x^2)$ 的 $y^{(n)}(0)$，其中 $n\ge1$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $(1+x^2)y'=2x$，求 $r$ 阶导数并令 $x=0$，当 $r\ge2$ 时有
$$
y^{(r+1)}(0)=-r(r-1)y^{(r-1)}(0).
$$
又 $y'(0)=0,y''(0)=2$，故
$$
\boxed{y^{(2m+1)}(0)=0\ (m\ge0),\qquad y^{(2m)}(0)=2(-1)^{m-1}(2m-1)!\ (m\ge1).}
$$

```{=html}

</div></details>

<p class="problem-source">来源：微积分习题课</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;高阶导数&quot;], &quot;tags&quot;: [&quot;分段函数&quot;, &quot;导数定义&quot;, &quot;振荡函数&quot;], &quot;title&quot;: &quot;振荡函数的高阶可导性&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 高阶导数</div>

<h3>05. 振荡函数的高阶可导性</h3>

<div class="entry-tags">#分段函数 · #导数定义 · #振荡函数</div>

```

设 $n$ 为正整数，证明函数
$$
f(x)=\begin{cases}x^{2n}\sin\frac1x,&x\ne0,\\0,&x=0\end{cases}
$$
在 $x=0$ 处有一直到 $n$ 阶的导数，但不存在 $n+1$ 阶导数。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

对 $x\ne0$ 反复求导，$f^{(k)}(x)$ 是若干项 $x^p\sin(1/x)$ 或 $x^p\cos(1/x)$ 的线性组合，其中最低幂次为 $2n-2k$。因而对 $0\le k\le n-1$，
$$
f^{(k)}(x)=O(x^{2n-2k}).
$$
从 $f(0)=0$ 出发，逐次用导数定义，因 $2n-2k-1\ge1$，得 $f^{(k+1)}(0)=0$，所以 $f^{(n)}(0)=0$。

第 $n$ 次求导的最低次项来自每次都对三角因子求导，故
$$
f^{(n)}(x)=(-1)^n\sin\left(\frac1x+\frac{n\pi}{2}\right)+O(x).
$$
它在零点不连续，而 $f^{(n)}(0)=0$；因此 $f^{(n)}$ 在零点不可导，即 $f^{(n+1)}(0)$ 不存在。

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1224 题（用户提供照片，第 87 页）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;高阶导数&quot;], &quot;tags&quot;: [&quot;莱布尼兹公式&quot;, &quot;勒让德多项式&quot;, &quot;微分方程&quot;], &quot;title&quot;: &quot;勒让德多项式的微分方程&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 高阶导数</div>

<h3>06. 勒让德多项式的微分方程</h3>

<div class="entry-tags">#莱布尼兹公式 · #勒让德多项式 · #微分方程</div>

```

证明：勒让德多项式
$$
P_m(x)=\frac{1}{2^m m!}\frac{d^m}{dx^m}(x^2-1)^m\qquad(m=0,1,2,\ldots)
$$
满足方程
$$
(1-x^2)P_m''(x)-2xP_m'(x)+m(m+1)P_m(x)=0.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $u=(x^2-1)^m$，则
$$
(x^2-1)u'=2mxu.
$$
两边求 $m+1$ 阶导数，利用莱布尼兹公式得
$$
(x^2-1)u^{(m+2)}+2(m+1)xu^{(m+1)}+m(m+1)u^{(m)}
=2m\bigl[xu^{(m+1)}+(m+1)u^{(m)}\bigr].
$$
移项，得
$$
(x^2-1)u^{(m+2)}+2xu^{(m+1)}-m(m+1)u^{(m)}=0.
$$
代入 $u^{(m)}=2^m m!P_m$，即得所证。

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇《数学分析习题集》第 1227 题（用户提供照片，第 87 页）</p>

```

:::

```{=html}

<details id="discussion-2026-11-02" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-02/" data-comment-date="2026-11-02" data-comment-title="每日好题 · 2026-11-02">

<summary>discussion/ <span>2026-11-02 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-11-01"}

## 2026-11-01 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;证明题&quot;], &quot;tags&quot;: [&quot;压缩映射&quot;, &quot;不动点&quot;, &quot;数列收敛&quot;], &quot;title&quot;: &quot;压缩映射与不动点&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 证明题</div>

<h3>01. 压缩映射与不动点</h3>

<div class="entry-tags">#压缩映射 · #不动点 · #数列收敛</div>

```

设函数 $f(x)$ 满足对于任意 $x\in[a,b]$，都有 $f(x)\in[a,b]$。且存在常数 $k\in(0,1)$，对于任意 $x_1,x_2\in[a,b]$，都有 $|f(x_2)-f(x_1)|\le k|x_2-x_1|$。证明：

（1）存在唯一 $\xi\in[a,b]$ 使得 $f(\xi)=\xi$。

（2）对于任意 $x_0\in[a,b]$，定义 $x_{n+1}=f(x_n)\ (n\in\mathbb N)$。证明 $\{x_n\}$ 收敛且 $\displaystyle\lim_{n\to\infty}x_n=\xi$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

（1）由 Lipschitz 条件可知 $f$ 连续。令 $F(x)=f(x)-x$，则 $F(a)\ge0,F(b)\le0$。由介值定理（含端点为零的情形），存在 $\xi\in[a,b]$ 使得 $f(\xi)=\xi$。

若另有 $f(\eta)=\eta$，则
$$
|\xi-\eta|=|f(\xi)-f(\eta)|\le k|\xi-\eta|.
$$
由 $k<1$，得 $\xi=\eta$，故不动点唯一。

（2）由 $f([a,b])\subset[a,b]$，迭代始终有定义，且
$$
|x_n-\xi|\le k|x_{n-1}-\xi|\le\cdots\le k^n|x_0-\xi|\longrightarrow0.
$$
故 $x_n\to\xi$。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年微积分（甲）Ⅰ期中模拟卷 · 杨立命题 · 第 12 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;证明题&quot;], &quot;tags&quot;: [&quot;奇函数&quot;, &quot;罗尔定理&quot;, &quot;辅助函数&quot;], &quot;title&quot;: &quot;奇函数与中值定理&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 证明题</div>

<h3>02. 奇函数与中值定理</h3>

<div class="entry-tags">#奇函数 · #罗尔定理 · #辅助函数</div>

```

设奇函数 $f(x)$ 在 $[-1,1]$ 上二阶可导，证明：存在 $\xi\in(-1,1)$ 使得 $f''(\xi)-f'(\xi)+f(1)=0$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由奇性，$f(0)=0,f(-1)=-f(1)$。分别在 $[0,1]$ 与 $[-1,0]$ 上用拉格朗日中值定理，得 $\theta_1\in(0,1)$、$\theta_2\in(-1,0)$，满足
$$
f'(\theta_1)=f'(\theta_2)=f(1).
$$
令 $F(x)=e^{-x}[f'(x)-f(1)]$，则 $F(\theta_1)=F(\theta_2)=0$。由罗尔定理，存在 $\xi\in(\theta_2,\theta_1)$，使得
$$
0=F'(\xi)=e^{-\xi}[f''(\xi)-f'(\xi)+f(1)].
$$
因此结论成立。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年微积分（甲）Ⅰ期中模拟卷 · 杨立命题 · 附加题</p>

```

:::

```{=html}

<details id="discussion-2026-11-01" class="log-comments problem-discussion" data-comment-term="/problems/2026-11-01/" data-comment-date="2026-11-01" data-comment-title="每日好题 · 2026-11-01">

<summary>discussion/ <span>2026-11-01 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-31"}

## 2026-10-31 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;范德蒙德行列式&quot;, &quot;三角函数&quot;], &quot;title&quot;: &quot;余弦行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>01. 余弦行列式</h3>

<div class="entry-tags">#范德蒙德行列式 · #三角函数</div>

```

计算 $n$ 阶行列式
$$
D_n=\begin{vmatrix}
1&1&\cdots&1\\
\cos\theta_1&\cos\theta_2&\cdots&\cos\theta_n\\
\cos2\theta_1&\cos2\theta_2&\cdots&\cos2\theta_n\\
\vdots&\vdots&&\vdots\\
\cos((n-1)\theta_1)&\cos((n-1)\theta_2)&\cdots&\cos((n-1)\theta_n)
\end{vmatrix},\qquad \theta_1,\ldots,\theta_n\in\mathbb R.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

令 $x_j=\cos\theta_j$。由
$$
\cos((k+1)\theta)=2\cos\theta\cos(k\theta)-\cos((k-1)\theta)
$$
可知 $\cos(k\theta)=T_k(\cos\theta)$，其中 $T_0(x)=1$，$T_1(x)=x$；对 $k\ge1$，$T_k$ 是首项系数为 $2^{k-1}$ 的 $k$ 次多项式。

从最后一行起，依次用前面各行消去各行多项式的低次项，再提出首项系数，得
$$
D_n=\left(\prod_{k=1}^{n-1}2^{k-1}\right)
\begin{vmatrix}
1&\cdots&1\\
x_1&\cdots&x_n\\
\vdots&&\vdots\\
x_1^{n-1}&\cdots&x_n^{n-1}
\end{vmatrix}
=\boxed{2^{(n-1)(n-2)/2}\prod_{1\le i<j\le n}(\cos\theta_j-\cos\theta_i)}.
$$
当 $n=1$ 时，空积取 $1$，结论仍成立。

```{=html}

</div></details>

<p class="problem-source">来源：云峰线性代数专题课</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;微分中值定理&quot;], &quot;tags&quot;: [&quot;罗尔定理&quot;, &quot;介值定理&quot;, &quot;辅助函数&quot;], &quot;title&quot;: &quot;导数零点与辅助函数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 微分中值定理</div>

<h3>02. 导数零点与辅助函数</h3>

<div class="entry-tags">#罗尔定理 · #介值定理 · #辅助函数</div>

```

设 $f(x)$ 在 $[0,2]$ 上连续，在 $(0,2)$ 内可导，且 $f(0)=0$，$f(1)=3$，$f(2)=-1$。证明：

1. 存在 $\xi\in(0,2)$，使得 $f'(\xi)=0$；
2. 存在 $\eta\in(0,2)$，使得 $f(\eta)+f'(\eta)=0$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $f(1)=3>0$、$f(2)=-1<0$ 及介值定理，存在 $c\in(1,2)$，使得 $f(c)=0$。

（1）在 $[0,c]$ 上，$f$ 连续、在内部可导，且 $f(0)=f(c)=0$。由罗尔定理，存在 $\xi\in(0,c)\subset(0,2)$，使得 $f'(\xi)=0$。

（2）令 $g(x)=e^xf(x)$，则 $g$ 在 $[0,c]$ 上连续、在内部可导，且 $g(0)=g(c)=0$。由罗尔定理，存在 $\eta\in(0,c)\subset(0,2)$，使得
$$
0=g'(\eta)=e^\eta\bigl(f(\eta)+f'(\eta)\bigr).
$$
由于 $e^\eta>0$，故 $f(\eta)+f'(\eta)=0$。

```{=html}

</div></details>

<p class="problem-source">来源：2022–2023 学年《微积分（甲）Ⅰ》期中 · 第 15 题</p>

```

:::

```{=html}

<details id="discussion-2026-10-31" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-31/" data-comment-date="2026-10-31" data-comment-title="每日好题 · 2026-10-31">

<summary>discussion/ <span>2026-10-31 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-30"}

## 2026-10-30 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;矩阵分解&quot;, &quot;等价标准形&quot;], &quot;title&quot;: &quot;矩阵的对称分解&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>01. 矩阵的对称分解</h3>

<div class="entry-tags">#矩阵分解 · #等价标准形</div>

```

设 $A$ 为 $n$ 阶方阵，证明：存在对称矩阵 $S$ 和可逆矩阵 $P$，使得 $A=SP$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

设 $r(A)=r$。由矩阵的等价标准形，存在可逆矩阵 $U,V$，使得
$$
UAV=D=\operatorname{diag}(I_r,0).
$$
于是
$$
A=U^{-1}DV^{-1}
=\underbrace{U^{-1}DU^{-\mathrm T}}_{S}
\underbrace{U^{\mathrm T}V^{-1}}_{P}.
$$
由 $D^{\mathrm T}=D$ 得
$$
S^{\mathrm T}=U^{-1}D^{\mathrm T}U^{-\mathrm T}=S,
$$
而 $P$ 是两个可逆矩阵的乘积，因而可逆。

```{=html}

</div></details>

<p class="problem-source">来源：2020–2021 秋冬《线性代数（甲）》期中 · 第 8 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;反对称矩阵&quot;, &quot;可逆性&quot;, &quot;二次型&quot;], &quot;title&quot;: &quot;反对称矩阵与可逆性&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>02. 反对称矩阵与可逆性</h3>

<div class="entry-tags">#反对称矩阵 · #可逆性 · #二次型</div>

```

设 $A$ 为 $4$ 阶实反对称矩阵，
$$
B=\begin{pmatrix}
0&0&0&0\\
0&0&0&0\\
0&0&1&0\\
0&0&0&2
\end{pmatrix}.
$$
证明：$E+AB$ 可逆，其中 $E$ 为 $4$ 阶单位矩阵。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

设 $(E+AB)x=0$，令 $y=Bx$，则 $x=-Ay$。由于 $A^{\mathrm T}=-A$，有
$$
y^{\mathrm T}Ay=(y^{\mathrm T}Ay)^{\mathrm T}
=y^{\mathrm T}A^{\mathrm T}y=-y^{\mathrm T}Ay,
$$
故 $y^{\mathrm T}Ay=0$，从而
$$
0=-y^{\mathrm T}Ay=y^{\mathrm T}x
=x^{\mathrm T}Bx=x_3^2+2x_4^2.
$$
由 $x_3,x_4\in\mathbb R$，得 $x_3=x_4=0$，即 $Bx=0$。再由 $x=-ABx$ 得 $x=0$。

因此 $(E+AB)x=0$ 只有零解，$E+AB$ 可逆。

```{=html}

</div></details>

<p class="problem-source">来源：2018–2019 秋冬《线性代数（甲）》期中 · 第 5 题</p>

```

:::

```{=html}

<details id="discussion-2026-10-30" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-30/" data-comment-date="2026-10-30" data-comment-title="每日好题 · 2026-10-30">

<summary>discussion/ <span>2026-10-30 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-29"}

## 2026-10-29 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;差分矩阵&quot;], &quot;tags&quot;: [&quot;中心差分&quot;, &quot;分部求和&quot;, &quot;转置&quot;], &quot;title&quot;: &quot;中心差分的分部求和&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 差分矩阵</div>

<h3>01. 中心差分的分部求和</h3>

<div class="entry-tags">#中心差分 · #分部求和 · #转置</div>

```

验证中心差分的分部求和公式：

$$\sum_{i=-\infty}^{\infty}f_i(g_{i+1}-g_{i-1})
=-\sum_{i=-\infty}^{\infty}(f_{i+1}-f_{i-1})g_i.$$

可先假设序列 $f,g$ 只有有限个非零项。说明该等式与中心差分矩阵的反对称性 $\Delta_0^{\mathsf T}=-\Delta_0$ 的关系。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

换求和下标，有

$$\sum_i f_i g_{i+1}=\sum_i f_{i-1}g_i,\qquad
\sum_i f_i g_{i-1}=\sum_i f_{i+1}g_i.$$

两式相减即得

$$\sum_i f_i(g_{i+1}-g_{i-1})
=\sum_i(f_{i-1}-f_{i+1})g_i
=-\sum_i(f_{i+1}-f_{i-1})g_i.$$

若 $(\Delta_0g)_i=g_{i+1}-g_{i-1}$，则上述等式为

$$f^{\mathsf T}\Delta_0g=-(\Delta_0f)^{\mathsf T}g
=f^{\mathsf T}(-\Delta_0^{\mathsf T})g,$$

故 $\boxed{\Delta_0^{\mathsf T}=-\Delta_0}$。它对应连续情形的分部积分公式

$$\int_{-\infty}^{\infty}f(x)g'(x)\,dx
=-\int_{-\infty}^{\infty}f'(x)g(x)\,dx,$$

其中边界项须为零。对于非有限支撑序列，也须保证级数收敛及相应边界项消失。

```{=html}

</div></details>

<p class="problem-source">来源：Introduction to Linear Algebra · §2.5 · Problem 12</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;差分矩阵&quot;], &quot;tags&quot;: [&quot;边值问题&quot;, &quot;有限差分&quot;, &quot;线性方程组&quot;], &quot;title&quot;: &quot;固定边界下的微分方程与差分解&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 差分矩阵</div>

<h3>02. 固定边界下的微分方程与差分解</h3>

<div class="entry-tags">#边值问题 · #有限差分 · #线性方程组</div>

```

求解边值问题

$$-u''(x)=\cos4\pi x,\qquad u(0)=u(1)=0.$$

分别使用 $K_4$ 和 $K_8$ 计算内部网格点的近似解，并与连续解 $u(x)$ 画在同一张图中。其中 $h=1/(n+1)$，

$$K_n=\begin{pmatrix}2&-1&&0\\-1&2&\ddots&\\&\ddots&\ddots&-1\\0&&-1&2\end{pmatrix}.$$

题图中所列差分式的符号与 $-u''=\cos4\pi x$ 不一致；本题按该微分方程取 $-u_{i-1}+2u_i-u_{i+1}=h^2\cos4\pi ih$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**连续解**

由 $u''=-\cos4\pi x$，两次积分得

$$u(x)=\frac{\cos4\pi x}{16\pi^2}+C_1x+C_2.$$

代入 $u(0)=u(1)=0$，得到

$$\boxed{u(x)=\frac{\cos4\pi x-1}{16\pi^2}.}$$

**差分解**

令 $h=1/(n+1)$，$x_i=ih$，则与 $-u''=\cos4\pi x$ 一致的差分方程为

$$-u_{i-1}+2u_i-u_{i+1}=h^2\cos4\pi ih,\qquad u_0=u_{n+1}=0.$$

即

$$K_nU=h^2\begin{pmatrix}\cos4\pi h\\\cos8\pi h\\\vdots\\\cos4\pi nh\end{pmatrix},\qquad
K_n=\begin{pmatrix}2&-1&&0\\-1&2&\ddots&\\&\ddots&\ddots&-1\\0&&-1&2\end{pmatrix}.$$

利用

$$2\cos4\pi ih-\cos4\pi(i-1)h-\cos4\pi(i+1)h
=4\sin^2(2\pi h)\cos4\pi ih,$$

可直接验证（$n=4,8$）

$$\boxed{u_i=\frac{h^2}{4\sin^2(2\pi h)}\bigl(\cos4\pi ih-1\bigr).}$$

| $n$ | $U=(u_1,\ldots,u_n)^{\mathsf T}$（按顺序列出，保留六位小数） |
| --- | --- |
| 4 | -0.020000, -0.007639, -0.007639, -0.020000 |
| 8 | -0.006173, -0.014489, -0.011205, -0.001748, -0.001748, -0.011205, -0.014489, -0.006173 |

![连续解与四点、八点差分解的比较](/assets/problems/strang-2-5/fixed-boundary.svg)

当 $h\to0$ 时，$h^2/[4\sin^2(2\pi h)]\to1/(16\pi^2)$，差分解趋近连续解。

```{=html}

</div></details>

<p class="problem-source">来源：Introduction to Linear Algebra · §2.5 · Problem 17</p>

```

:::

```{=html}

<details id="discussion-2026-10-29" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-29/" data-comment-date="2026-10-29" data-comment-title="每日好题 · 2026-10-29">

<summary>discussion/ <span>2026-10-29 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-28"}

## 2026-10-28 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;极限&quot;], &quot;tags&quot;: [&quot;因式分解&quot;, &quot;有限求和&quot;], &quot;title&quot;: &quot;幂和的差商极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 极限</div>

<h3>01. 幂和的差商极限</h3>

<div class="entry-tags">#因式分解 · #有限求和</div>

```

设 $n$ 为正整数，计算

$$\lim_{x\to1}\frac{x+x^2+\cdots+x^n-n}{x-1}.$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

由 $x\ne1$ 时

$$\frac{x^k-1}{x-1}=1+x+\cdots+x^{k-1},$$

可得

$$\begin{aligned}
\lim_{x\to1}\frac{x+x^2+\cdots+x^n-n}{x-1}
&=\sum_{k=1}^n\lim_{x\to1}\frac{x^k-1}{x-1}\\
&=\sum_{k=1}^n k
=\boxed{\frac{n(n+1)}2}.
\end{aligned}$$

```{=html}

</div></details>

<p class="problem-source">来源：《吉米多维奇数学分析习题集》· 第424题(a)</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;极限&quot;], &quot;tags&quot;: [&quot;因式分解&quot;, &quot;等比数列&quot;], &quot;title&quot;: &quot;两个幂差之比的极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 极限</div>

<h3>02. 两个幂差之比的极限</h3>

<div class="entry-tags">#因式分解 · #等比数列</div>

```

设 $m,n$ 为正整数，计算

$$\lim_{x\to1}\frac{x^m-1}{x^n-1}.$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

分解并约去公因子 $x-1$，得

$$\frac{x^m-1}{x^n-1}
=\frac{1+x+\cdots+x^{m-1}}{1+x+\cdots+x^{n-1}}.$$

分子、分母分别趋于 $m,n$，且 $n\ne0$，故

$$\boxed{\lim_{x\to1}\frac{x^m-1}{x^n-1}=\frac mn.}$$

```{=html}

</div></details>

<p class="problem-source">来源：《吉米多维奇数学分析习题集》· 第425题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;秩一矩阵&quot;, &quot;矩阵的幂&quot;, &quot;逆矩阵&quot;, &quot;行列式&quot;], &quot;title&quot;: &quot;秩一矩阵的幂、逆与行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>03. 秩一矩阵的幂、逆与行列式</h3>

<div class="entry-tags">#秩一矩阵 · #矩阵的幂 · #逆矩阵 · #行列式</div>

```

设 $\alpha,\beta$ 均为 $n$ 维列向量，且 $\beta^{\mathsf T}\alpha=2$。令 $M=\alpha\beta^{\mathsf T}$，$E$ 为 $n$ 阶单位矩阵。对任意正整数 $m$，求

$$M^m,\qquad(E+M)^{-1},\qquad\det(E+M).$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**矩阵的幂**

$$M^2=\alpha\beta^{\mathsf T}\alpha\beta^{\mathsf T}
=\alpha(\beta^{\mathsf T}\alpha)\beta^{\mathsf T}=2M.$$

递推得到

$$\boxed{M^m=2^{m-1}M=2^{m-1}\alpha\beta^{\mathsf T}.}$$

**逆矩阵**

由 $M^2=2M$，

$$(E+M)\left(E-\frac13M\right)
=E+\frac23M-\frac13M^2=E,$$

所以

$$\boxed{(E+M)^{-1}=E-\frac13M.}$$

**行列式**

考虑加边矩阵

$$B=\begin{pmatrix}1&-\beta^{\mathsf T}\\\alpha&E\end{pmatrix}.$$

将第一行的 $-\alpha_i$ 倍加到第 $i+1$ 行，得到

$$\det B=\det\begin{pmatrix}1&-\beta^{\mathsf T}\\0&E+\alpha\beta^{\mathsf T}\end{pmatrix}
=\det(E+M).$$

也可将后 $n$ 行分别乘以 $\beta_i$ 后加到第一行，得到

$$\det B=\det\begin{pmatrix}1+\beta^{\mathsf T}\alpha&0\\\alpha&E\end{pmatrix}
=1+\beta^{\mathsf T}\alpha=3.$$

故 $\boxed{\det(E+M)=3}$。

```{=html}

</div></details>

<p class="problem-source">来源：云峰学园模拟考 · 线性代数卷</p>

```

:::

```{=html}

<details id="discussion-2026-10-28" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-28/" data-comment-date="2026-10-28" data-comment-title="每日好题 · 2026-10-28">

<summary>discussion/ <span>2026-10-28 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-27"}

## 2026-10-27 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;CS&quot;, &quot;ALGORITHMS&quot;, &quot;数论&quot;], &quot;tags&quot;: [&quot;C语言&quot;, &quot;同余&quot;, &quot;斐波那契数列&quot;], &quot;title&quot;: &quot;斐波那契数的后四位&quot;}"}

```{=html}

<div class="problem-meta">CS / ALGORITHMS / 数论</div>

<h3>01. 斐波那契数的后四位</h3>

<div class="entry-tags">#C语言 · #同余 · #斐波那契数列</div>

```

斐波那契数列定义为

$$F(0)=0,\qquad F(1)=1,\qquad F(n)=F(n-1)+F(n-2)\quad(n\ge2).$$

给定 $n$，求 $F(n)\bmod10000$。

**输入**

输入包含多组数据，每行一个整数 $n$，$0\le n\le1000000000$。最后一行为 $-1$，表示输入结束，不需处理。

**输出**

对每组数据输出一行 $F(n)$ 对 $10000$ 取模的结果，不补前导零。

**样例输入**

```text
0
9
999999999
1000000000
-1
```

**样例输出**

```text
0
34
626
6875
```

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**中国剩余定理**

因为 $10000=16\cdot625$，且 $\gcd(16,625)=1$，先分别求

$$a=F(n)\bmod16,\qquad b=F(n)\bmod625.$$

令 $x=b+625t$。由 $625\equiv1\pmod{16}$，

$$t\equiv a-b\pmod{16}.$$

取 $t$ 为 $a-b$ 除以 $16$ 的最小非负余数，则 $0\le b+625t<10000$，所以

$$\boxed{F(n)\bmod10000=b+625\bigl((a-b)\bmod16\bigr).}$$

**快速倍增**

计算模 $m$ 的斐波那契数时，同时返回 $(F(k),F(k+1))$。利用

$$\begin{aligned}
F(2k)&=F(k)\bigl(2F(k+1)-F(k)\bigr),\\
F(2k+1)&=F(k)^2+F(k+1)^2,
\end{aligned}$$

每次将下标减半即可。所有运算都在模 $m$ 下进行。

```c
#include <stdio.h>

/* Return F(n) mod m and F(n + 1) mod m. */
static void fib_pair(long long n, int m, int *fn, int *next)
{
    if (n == 0) {
        *fn = 0;
        *next = 1;
        return;
    }

    int u, v;
    fib_pair(n / 2, m, &u, &v);

    int factor = (2 * v - u) % m;
    if (factor < 0) factor += m;

    int even = (int)((long long)u * factor % m);
    int odd = (int)(((long long)u * u + (long long)v * v) % m);

    if (n % 2 == 0) {
        *fn = even;
        *next = odd;
    } else {
        *fn = odd;
        *next = (even + odd) % m;
    }
}

int main(void)
{
    long long n;
    while (scanf("%lld", &n) == 1 && n != -1) {
        int a, b, unused;
        fib_pair(n, 16, &a, &unused);
        fib_pair(n, 625, &b, &unused);

        int t = (a - b) % 16;
        if (t < 0) t += 16;

        printf("%d\n", b + 625 * t);
    }
    return 0;
}
```

每组数据时间复杂度为 $O(\log(n+1))$，递归栈空间复杂度为 $O(\log(n+1))$。C 语言的余数可能为负，代码中对负余数作了归一化。

```{=html}

</div></details>

<p class="problem-source">来源：用户提供题图 · 斐波那契数的后四位</p>

```

:::

```{=html}

<details id="discussion-2026-10-27" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-27/" data-comment-date="2026-10-27" data-comment-title="每日好题 · 2026-10-27">

<summary>discussion/ <span>2026-10-27 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-26"}

## 2026-10-26 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;函数&quot;], &quot;tags&quot;: [&quot;周期函数&quot;, &quot;函数方程&quot;], &quot;title&quot;: &quot;指数因子与周期函数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 函数</div>

<h3>01. 指数因子与周期函数</h3>

<div class="entry-tags">#周期函数 · #函数方程</div>

```

设函数 $f:\mathbb R\to\mathbb R$ 满足

$$f(x+T)=kf(x),$$

其中 $k,T$ 为正常数。证明：存在正常数 $a$ 及以 $T$ 为周期的函数 $\varphi$，使

$$f(x)=a^x\varphi(x).$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

取 $a=k^{1/T}>0$，令

$$\varphi(x)=a^{-x}f(x).$$

由于 $a^T=k$，有

$$\varphi(x+T)=a^{-x-T}f(x+T)
=a^{-x-T}kf(x)=a^{-x}f(x)=\varphi(x).$$

故 $\varphi$ 以 $T$ 为周期，且 $f(x)=a^x\varphi(x)$。

```{=html}

</div></details>

<p class="problem-source">来源：《吉米多维奇数学分析习题集》第三章 · 第236题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;CS&quot;, &quot;ALGORITHMS&quot;, &quot;哈希表&quot;], &quot;tags&quot;: [&quot;哈希函数&quot;, &quot;冲突&quot;], &quot;title&quot;: &quot;哈希函数的分布&quot;}"}

```{=html}

<div class="problem-meta">CS / ALGORITHMS / 哈希表</div>

<h3>02. 哈希函数的分布</h3>

<div class="entry-tags">#哈希函数 · #冲突</div>

```

哈希表长度为 $10$，考虑以下四种字符串哈希函数：

1. 无论输入什么，都返回 $1$。
2. 返回字符串长度除以 $10$ 的余数。
3. 按首字符分配位置，首字符相同的字符串映射到同一位置。
4. 按字母顺序将字符映射到素数：$a\mapsto2,b\mapsto3,c\mapsto5,\ldots$；将字符对应的素数相加，再对 $10$ 取余。例如 `bag` 映射为 $(3+2+17)\bmod10=2$。

忽略字母大小写。对于下面两组键，分别判断哪些函数能够使它们分散存储，并说明发生冲突的情况。

- **5.5** 电话簿中的姓名：`Esther`、`Ben`、`Bob`、`Dan`。
- **5.6** 电池尺寸：`A`、`AA`、`AAA`、`AAAA`。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**5.5：函数 4。**

| 键 | 函数 1 | 函数 2 | 函数 3：首字符 | 函数 4 |
| --- | --- | --- | --- | --- |
| Esther | 1 | 6 | e | 0 |
| Ben | 1 | 3 | b | 7 |
| Bob | 1 | 3 | b | 3 |
| Dan | 1 | 3 | d | 2 |

函数 1 将所有键放在同一位置；函数 2 使 `Ben`、`Bob`、`Dan` 冲突；函数 3 使 `Ben`、`Bob` 冲突。函数 4 的计算为

$$\begin{aligned}
h(\text{Esther})&=(11+67+71+19+11+61)\bmod10=0,\\
h(\text{Ben})&=(3+11+43)\bmod10=7,\\
h(\text{Bob})&=(3+47+3)\bmod10=3,\\
h(\text{Dan})&=(7+2+43)\bmod10=2.
\end{aligned}$$

四个键落在不同位置。

**5.6：函数 2 和函数 4。**

| 键 | 函数 1 | 函数 2 | 函数 3：首字符 | 函数 4 |
| --- | --- | --- | --- | --- |
| A | 1 | 1 | a | 2 |
| AA | 1 | 2 | a | 4 |
| AAA | 1 | 3 | a | 6 |
| AAAA | 1 | 4 | a | 8 |

函数 1 和函数 3 都将四个键放在同一位置；函数 2 和函数 4 在这组键上均无冲突。

这里比较的是给定键集的分布；在这两组输入上无冲突，并不保证对其他输入也无冲突。例如函数 4 不区分字符顺序，`bag` 与 `gab` 必然冲突。

```{=html}

</div></details>

<p class="problem-source">来源：《算法图解》第5章 · 练习5.5–5.6</p>

```

:::

```{=html}

<details id="discussion-2026-10-26" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-26/" data-comment-date="2026-10-26" data-comment-title="每日好题 · 2026-10-26">

<summary>discussion/ <span>2026-10-26 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-25"}

## 2026-10-25 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;置换矩阵&quot;, &quot;矩阵的幂&quot;], &quot;title&quot;: &quot;置换矩阵的幂&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>01. 置换矩阵的幂</h3>

<div class="entry-tags">#置换矩阵 · #矩阵的幂</div>

```

为什么对任意置换矩阵 $P$，总存在正整数 $k$，使 $P^k=I$？

构造一个 $5\times5$ 置换矩阵 $P$，使得满足 $P^k=I$ 的最小正整数 $k$ 为 $6$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

一个置换可分解为互不相交的循环。若循环长度为 $\ell_1,\ldots,\ell_s$，则该置换的阶为

$$\operatorname{lcm}(\ell_1,\ldots,\ell_s),$$

因此相应置换矩阵的某个正整数次幂必为 $I$。

取置换 $(1\ 2)(3\ 4\ 5)$，令 $Pe_1=e_2,Pe_2=e_1,Pe_3=e_4,Pe_4=e_5,Pe_5=e_3$，则

$$P=\begin{pmatrix}
0&1&0&0&0\\1&0&0&0&0\\0&0&0&0&1\\0&0&1&0&0\\0&0&0&1&0
\end{pmatrix}.$$

$P^k=I$ 当且仅当 $2\mid k$ 且 $3\mid k$，故最小正整数为 $\boxed6$。

```{=html}

</div></details>

<p class="problem-source">来源：Introduction to Linear Algebra · §2.4 · Challenge Problem 28</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;转置&quot;, &quot;对称矩阵&quot;], &quot;title&quot;: &quot;对称部分与反对称部分&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>02. 对称部分与反对称部分</h3>

<div class="entry-tags">#转置 · #对称矩阵</div>

```

1. 任取一个 $3\times3$ 实矩阵 $M$，将它写成 $M=S+A$，其中 $S=S^{\mathsf T}$，$A=-A^{\mathsf T}$。
2. 对一般的实方阵 $M$，用 $M$ 与 $M^{\mathsf T}$ 表示 $S,A$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

取

$$M=\begin{pmatrix}1&2&3\\0&4&5\\-1&1&6\end{pmatrix}.$$

则

$$S=\begin{pmatrix}1&1&1\\1&4&3\\1&3&6\end{pmatrix},\qquad
A=\begin{pmatrix}0&1&2\\-1&0&2\\-2&-2&0\end{pmatrix},$$

满足 $M=S+A$，$S^{\mathsf T}=S$，$A^{\mathsf T}=-A$。

一般地，将 $M=S+A$ 转置，得 $M^{\mathsf T}=S-A$。相加、相减即得

$$\boxed{S=\frac{M+M^{\mathsf T}}2,\qquad A=\frac{M-M^{\mathsf T}}2.}$$

这也说明分解唯一。

```{=html}

</div></details>

<p class="problem-source">来源：Introduction to Linear Algebra · §2.4 · Challenge Problem 29</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;矩阵&quot;], &quot;tags&quot;: [&quot;正交矩阵&quot;, &quot;内积&quot;], &quot;title&quot;: &quot;正交矩阵的列向量&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 矩阵</div>

<h3>03. 正交矩阵的列向量</h3>

<div class="entry-tags">#正交矩阵 · #内积</div>

```

设实方阵 $Q$ 满足 $Q^{\mathsf T}=Q^{-1}$，即 $Q^{\mathsf T}Q=I$。记其列向量为 $q_1,\ldots,q_n$。

1. 证明每个列向量都是单位向量：$\lVert q_i\rVert^2=1$。
2. 证明任意两个不同的列向量互相垂直。
3. 给出一个 $2\times2$ 的例子，使其左上角元素 $q_{11}=\cos\theta$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

乘积 $Q^{\mathsf T}Q$ 的第 $(i,j)$ 个元素为 $q_i^{\mathsf T}q_j$。由于 $Q^{\mathsf T}Q=I$，

$$q_i^{\mathsf T}q_j=\begin{cases}1,&i=j,\\0,&i\ne j.\end{cases}$$

取 $i=j$，得 $\lVert q_i\rVert^2=1$；取 $i\ne j$，得 $q_i^{\mathsf T}q_j=0$，故不同列向量互相垂直。

例如旋转矩阵

$$\boxed{Q=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}}$$

满足 $Q^{\mathsf T}Q=I$，且 $q_{11}=\cos\theta$。

```{=html}

</div></details>

<p class="problem-source">来源：Introduction to Linear Algebra · §2.4 · Challenge Problem 30</p>

```

:::

```{=html}

<details id="discussion-2026-10-25" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-25/" data-comment-date="2026-10-25" data-comment-title="每日好题 · 2026-10-25">

<summary>discussion/ <span>2026-10-25 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-24"}

## 2026-10-24 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;ALGEBRA&quot;, &quot;方程与置换&quot;], &quot;tags&quot;: [&quot;拉格朗日预解式&quot;, &quot;单位根&quot;, &quot;置换&quot;], &quot;title&quot;: &quot;从 120 个排列到 24 次预解方程&quot;}"}

```{=html}

<div class="problem-meta">MATH / ALGEBRA / 方程与置换</div>

<h3>01. 从 120 个排列到 24 次预解方程</h3>

<div class="entry-tags">#拉格朗日预解式 · #单位根 · #置换</div>

```

设 $a_1,\ldots,a_5$ 为五个独立变量，$\zeta=e^{2\pi i/5}$。对 $\{1,2,3,4,5\}$ 的每个排列 $\sigma$，令

$$r_\sigma=a_{\sigma(1)}+\zeta a_{\sigma(2)}+\zeta^2a_{\sigma(3)}+\zeta^3a_{\sigma(4)}+\zeta^4a_{\sigma(5)},$$

并记

$$\Phi(X)=\prod_{\sigma\in S_5}(X-r_\sigma).$$

1. 将排列中的五个位置循环移动一次，$r_\sigma$ 如何变化？
2. 证明存在一个首一的 $24$ 次多项式 $\Psi$，使 $\Phi(X)=\Psi(X^5)$。
3. 证明 $\Psi$ 的系数是 $a_1,\ldots,a_5$ 的对称多项式。若将 $a_1,\ldots,a_5$ 换为一个五次方程的五个根，这个预解方程的次数是否低于原方程？

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**1.** 将 $(\sigma(1),\ldots,\sigma(5))$ 换为 $(\sigma(5),\sigma(1),\ldots,\sigma(4))$，对应的线性式变为

$$a_{\sigma(5)}+\zeta a_{\sigma(1)}+\cdots+\zeta^4a_{\sigma(4)}=\zeta r_\sigma.$$

连续移动得到 $r_\sigma,\zeta r_\sigma,\ldots,\zeta^4r_\sigma$。

**2.** $120$ 个排列按位置循环移动分成 $120/5=24$ 组。每组对应的五个因子之积为

$$\prod_{j=0}^4(X-\zeta^jr_\sigma)=X^5-r_\sigma^5.$$

每组取一个代表 $\sigma_k$，令

$$\Psi(T)=\prod_{k=1}^{24}(T-r_{\sigma_k}^5),$$

则 $\Psi$ 首一且次数为 $24$，并满足 $\Phi(X)=\Psi(X^5)$。代表的选择不影响 $r_{\sigma_k}^5$。

**3.** 对变量 $a_1,\ldots,a_5$ 作任意置换，只会重新排列上述 $24$ 组，故 $\Psi$ 的各项系数在变量置换下不变，都是对称多项式。由对称多项式基本定理，可用五个初等对称多项式表示，再由韦达定理用原方程的系数表示。

代入五个根后，所得 $24$ 次预解方程的次数高于原来的 $5$ 次。

```{=html}

</div></details>

<p class="problem-source">来源：据《从一元一次方程到伽罗瓦理论》§6.4 改编</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;CS&quot;, &quot;ALGORITHMS&quot;, &quot;数组&quot;], &quot;tags&quot;: [&quot;Python&quot;, &quot;数组&quot;], &quot;title&quot;: &quot;接雨水&quot;}"}

```{=html}

<div class="problem-meta">CS / ALGORITHMS / 数组</div>

<h3>02. 接雨水</h3>

<div class="entry-tags">#Python · #数组</div>

```

给定非负整数列表 `height`，其中 `height[i]` 表示第 $i$ 根柱子的高度，每根柱子的宽度为 $1$。这些柱子按顺序紧密排列。下雨后，求柱子之间最多能储存多少单位的雨水。

用 Python 实现：

```python
def trap(height: list[int]) -> int:
    ...
```

**示例 1**

```text
输入：height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
输出：6
```

**示例 2**

```text
输入：height = [4, 2, 0, 3, 2, 5]
输出：9
```

列表可以为空。要求时间复杂度为 $O(n)$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

维护一个存储下标的栈，使栈中柱高从栈底到栈顶单调不增。

遇到比栈顶更高的柱子时，弹出栈顶作为凹槽底部。若栈仍非空，新栈顶为左边界，当前柱子为右边界。这一层新增的水量为

$$(\text{right}-\text{left}-1)\bigl(\min(h_{\text{left}},h_{\text{right}})-h_{\text{bottom}}\bigr).$$

```python
def trap(height: list[int]) -> int:
    stack = []
    water = 0

    for right, h in enumerate(height):
        while stack and h > height[stack[-1]]:
            bottom = stack.pop()
            if not stack:
                break

            left = stack[-1]
            width = right - left - 1
            depth = min(height[left], h) - height[bottom]
            water += width * depth

        stack.append(right)

    return water
```

每个下标最多入栈、出栈各一次，时间复杂度为 $O(n)$，空间复杂度为 $O(n)$。

```{=html}

</div></details>

<p class="problem-source">来源：经典算法题：接雨水（Trapping Rain Water）</p>

```

:::

```{=html}

<details id="discussion-2026-10-24" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-24/" data-comment-date="2026-10-24" data-comment-title="每日好题 · 2026-10-24">

<summary>discussion/ <span>2026-10-24 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-23"}

## 2026-10-23 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;导数&quot;], &quot;tags&quot;: [&quot;导数定义&quot;, &quot;绝对值&quot;], &quot;title&quot;: &quot;绝对值与零点可导性&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 导数</div>

<h3>01. 绝对值与零点可导性</h3>

<div class="entry-tags">#导数定义 · #绝对值</div>

```

下列函数中，在 $x=0$ 处**不可导**的是（　）。

- A. $f(x)=(1-x)\sin|x|$
- B. $f(x)=\cos|x|$
- C. $f(x)=x\cos|x|$
- D. $f(x)=|x|\sin x$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**答案：A。**

A：$f(0)=0$，由导数定义，

$$\lim_{h\to0^+}\frac{(1-h)\sin|h|}{h}=1,\qquad
\lim_{h\to0^-}\frac{(1-h)\sin|h|}{h}=-1.$$

左右导数不相等，故不可导。

B、C：由 $\cos|x|=\cos x$，两者分别为 $\cos x$ 与 $x\cos x$，在 $0$ 处均可导，导数分别为 $0,1$。

D：$f(0)=0$，且

$$\lim_{h\to0}\frac{|h|\sin h}{h}
=\lim_{h\to0}|h|\frac{\sin h}{h}=0,$$

故在 $0$ 处可导。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年微积分第一次小测 · 第5题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;线性方程组&quot;], &quot;tags&quot;: [&quot;矩阵的秩&quot;, &quot;齐次方程组&quot;, &quot;解空间&quot;], &quot;title&quot;: &quot;两个齐次方程组的公共非零解&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 线性方程组</div>

<h3>02. 两个齐次方程组的公共非零解</h3>

<div class="entry-tags">#矩阵的秩 · #齐次方程组 · #解空间</div>

```

设 $A,B$ 为 $n$ 阶矩阵，且 $r(A)+r(B)<n$。证明齐次线性方程组

$$Ax=0,\qquad Bx=0$$

有公共非零解。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

将两个方程组联立，系数矩阵为

$$C=\begin{pmatrix}A\\B\end{pmatrix}.$$

由矩阵秩的不等式，

$$r(C)\le r(A)+r(B)<n.$$

因此 $Cx=0$ 有非零解。此解同时满足 $Ax=0$ 和 $Bx=0$，即为公共非零解。

公共解空间的维数还满足

$$\dim(\ker A\cap\ker B)=n-r(C)\ge n-r(A)-r(B)>0.$$

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年线性代数第一次小测 · 第3题</p>

```

:::

```{=html}

<details id="discussion-2026-10-23" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-23/" data-comment-date="2026-10-23" data-comment-title="每日好题 · 2026-10-23">

<summary>discussion/ <span>2026-10-23 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-22"}

## 2026-10-22 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;线性方程组&quot;], &quot;tags&quot;: [&quot;参数讨论&quot;, &quot;通解&quot;], &quot;title&quot;: &quot;第九节（一）：含参方程组的解&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 线性方程组</div>

<h3>01. 第九节（一）：含参方程组的解</h3>

<div class="entry-tags">#参数讨论 · #通解</div>

```

讨论方程组何时有解，并在有解时求全部解：

$$
\begin{cases}
x_1+x_2+x_3+x_4+x_5=2,\\
-x_1+x_3+3x_4+x_5=a,\\
x_1+2x_2+3x_3+5x_4+3x_5=3,\\
3x_1+2x_2+x_3-x_4+x_5=b.
\end{cases}
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

对增广矩阵依次作 $R_2\leftarrow R_2+R_1$，$R_3\leftarrow R_3-R_1$，$R_4\leftarrow R_4-3R_1$，再作 $R_3\leftarrow R_3-R_2$，$R_4\leftarrow R_4+R_2$，得

$$
\left(\begin{array}{ccccc|c}
1&1&1&1&1&2\\
0&1&2&4&2&a+2\\
0&0&0&0&0&-a-1\\
0&0&0&0&0&a+b-4
\end{array}\right).
$$

故方程组有解当且仅当 $a=-1,b=5$。此时作 $R_1\leftarrow R_1-R_2$，得

$$x_1=1+x_3+3x_4+x_5,\qquad x_2=1-2x_3-4x_4-2x_5.$$

全部解为

$$
\boxed{\begin{pmatrix}x_1\\x_2\\x_3\\x_4\\x_5\end{pmatrix}
=\begin{pmatrix}1\\1\\0\\0\\0\end{pmatrix}
+c_1\begin{pmatrix}1\\-2\\1\\0\\0\end{pmatrix}
+c_2\begin{pmatrix}3\\-4\\0\\1\\0\end{pmatrix}
+c_3\begin{pmatrix}1\\-2\\0\\0\\1\end{pmatrix},\quad c_1,c_2,c_3\in\mathbb R.}
$$

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年线性代数小测 · 第九节（一）：含参方程组的解</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;递推关系&quot;, &quot;三对角行列式&quot;], &quot;title&quot;: &quot;第九节（二）：四阶三对角行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>02. 第九节（二）：四阶三对角行列式</h3>

<div class="entry-tags">#递推关系 · #三对角行列式</div>

```

计算行列式

$$D_4=\begin{vmatrix}
x-1&x&0&0\\
-x&x^2-x&x^2&0\\
0&-x^2&x^3-x^2&x^3\\
0&0&-x^3&x^4-x^3
\end{vmatrix}.$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

从第 $2,3,4$ 列分别提取 $x,x^2,x^3$，得

$$D_4=x^6\Delta_4,\qquad
\Delta_4=\begin{vmatrix}
x-1&1&0&0\\-x&x-1&1&0\\0&-x&x-1&1\\0&0&-x&x-1
\end{vmatrix}.$$

记同型的 $k$ 阶行列式为 $\Delta_k$。按第一行展开，有

$$\Delta_k=(x-1)\Delta_{k-1}+x\Delta_{k-2},\qquad\Delta_0=1,\quad\Delta_1=x-1.$$

依次得到

$$\begin{aligned}
\Delta_2&=x^2-x+1,\\
\Delta_3&=x^3-x^2+x-1,\\
\Delta_4&=x^4-x^3+x^2-x+1.
\end{aligned}$$

因此

$$\boxed{D_4=x^6(x^4-x^3+x^2-x+1).}$$

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年线性代数小测 · 第九节（二）：四阶三对角行列式</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;线性方程组&quot;], &quot;tags&quot;: [&quot;参数讨论&quot;, &quot;矩阵的秩&quot;], &quot;title&quot;: &quot;第十节（一）：解的分类与通解&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 线性方程组</div>

<h3>03. 第十节（一）：解的分类与通解</h3>

<div class="entry-tags">#参数讨论 · #矩阵的秩</div>

```

讨论方程组有唯一解、无穷多解或无解的条件，并在有解时求解：

$$\begin{cases}
x+2y+3z=1,\\
2x+3y+az=3,\\
3x+4y+5z=b.
\end{cases}$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

对增广矩阵作 $R_2\leftarrow R_2-2R_1$，$R_3\leftarrow R_3-3R_1$，再作 $R_3\leftarrow R_3-2R_2$，$R_2\leftarrow-R_2$，得

$$\left(\begin{array}{ccc|c}
1&2&3&1\\0&1&6-a&-1\\0&0&8-2a&b-5
\end{array}\right).$$

**当 $a\ne4$ 时，有唯一解：**

$$\boxed{\begin{aligned}
z&=\frac{b-5}{8-2a},\\
y&=-1-\frac{(6-a)(b-5)}{8-2a},\\
x&=3+\frac{(9-2a)(b-5)}{8-2a}.
\end{aligned}}$$

**当 $a=4,b=5$ 时，有无穷多解：**

$$\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}
=\begin{pmatrix}3\\-1\\0\end{pmatrix}
+c\begin{pmatrix}1\\-2\\1\end{pmatrix},\quad c\in\mathbb R.}$$

**当 $a=4,b\ne5$ 时，无解。**

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年线性代数小测 · 第十节（一）：解的分类与通解</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;加边法&quot;, &quot;行列式性质&quot;], &quot;title&quot;: &quot;第十节（二）：加边法计算行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>04. 第十节（二）：加边法计算行列式</h3>

<div class="entry-tags">#加边法 · #行列式性质</div>

```

计算 $n$ 阶行列式

$$D_n=\begin{vmatrix}
1-a_1^2&-a_1a_2&\cdots&-a_1a_n\\
-a_2a_1&1-a_2^2&\cdots&-a_2a_n\\
\vdots&\vdots&\ddots&\vdots\\
-a_na_1&-a_na_2&\cdots&1-a_n^2
\end{vmatrix}.$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

在左侧加一列、上方加一行，得

$$D_n=\begin{vmatrix}
1&a_1&a_2&\cdots&a_n\\
0&1-a_1^2&-a_1a_2&\cdots&-a_1a_n\\
0&-a_2a_1&1-a_2^2&\cdots&-a_2a_n\\
\vdots&\vdots&\vdots&\ddots&\vdots\\
0&-a_na_1&-a_na_2&\cdots&1-a_n^2
\end{vmatrix}.$$

对 $i=1,\ldots,n$ 作 $R_{i+1}\leftarrow R_{i+1}+a_iR_1$，得

$$D_n=\begin{vmatrix}
1&a_1&a_2&\cdots&a_n\\
a_1&1&0&\cdots&0\\
a_2&0&1&\cdots&0\\
\vdots&\vdots&\vdots&\ddots&\vdots\\
a_n&0&0&\cdots&1
\end{vmatrix}.$$

再作 $R_1\leftarrow R_1-\sum_{i=1}^n a_iR_{i+1}$，即得

$$\boxed{D_n=1-\sum_{i=1}^n a_i^2.}$$

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年线性代数小测 · 第十节（二）：加边法计算行列式</p>

```

:::

```{=html}

<details id="discussion-2026-10-22" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-22/" data-comment-date="2026-10-22" data-comment-title="每日好题 · 2026-10-22">

<summary>discussion/ <span>2026-10-22 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-21"}

## 2026-10-21 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;连续性&quot;], &quot;tags&quot;: [&quot;反例&quot;, &quot;反函数&quot;, &quot;数列&quot;], &quot;title&quot;: &quot;反函数、连续性与数列最小项&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 连续性</div>

<h3>01. 反函数、连续性与数列最小项</h3>

<div class="entry-tags">#反例 · #反函数 · #数列</div>

```

下列陈述**错误**的是（　）。

- A. 若 $f(x)$ 在 $[a,b]$ 上存在反函数，则 $f(x)$ 在 $[a,b]$ 上严格单调。
- B. 若 $f(x)$ 在 $x_0$ 处连续，则 $f(x)$ 在 $x_0$ 的某邻域内连续。
- C. 不存在定义在 $\mathbb R$ 上只有一点连续的函数。
- D. 对实数列 $\{a_n\}$，若 $\displaystyle\lim_{n\to+\infty}a_n=+\infty$，则数列 $\{a_n\}$ 一定存在最小项。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**答案：ABC。**

A：在 $[0,1]$ 上令 $f(0)=1$，$f(1)=0$，其余点取 $f(x)=x$。此函数有反函数，但不严格单调。

B、C：令

$$
g(x)=\begin{cases}x,&x\in\mathbb Q,\\-x,&x\notin\mathbb Q.\end{cases}
$$

由 $|g(x)|=|x|$，$g$ 在 $0$ 处连续；在任意非零点，有理数列与无理数列给出不同的极限，故不连续。

D：由 $a_n\to+\infty$，可取 $N\ge2$，使 $n\ge N$ 时 $a_n>a_1$。有限集 $\{a_1,\ldots,a_{N-1}\}$ 的最小值即为数列的最小项。

```{=html}

</div></details>

<p class="problem-source">来源：2026–2027 学年微积分小测 · 第10题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;递推关系&quot;, &quot;行列式&quot;], &quot;title&quot;: &quot;三对角行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>02. 三对角行列式</h3>

<div class="entry-tags">#递推关系 · #行列式</div>

```

计算 $n$ 阶行列式

$$
D_n=\begin{vmatrix}
\alpha+\beta&\alpha\beta&0&\cdots&0\\
1&\alpha+\beta&\alpha\beta&\ddots&\vdots\\
0&1&\alpha+\beta&\ddots&0\\
\vdots&\ddots&\ddots&\ddots&\alpha\beta\\
0&\cdots&0&1&\alpha+\beta
\end{vmatrix}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

约定 $D_0=1$，则 $D_1=\alpha+\beta$。按第一行展开，得

$$D_n=(\alpha+\beta)D_{n-1}-\alpha\beta D_{n-2}.$$

因此

$$D_n-\alpha D_{n-1}=\beta(D_{n-1}-\alpha D_{n-2})=\cdots=\beta^n.$$

逐次代入 $D_n=\alpha D_{n-1}+\beta^n$，得

$$\boxed{D_n=\sum_{k=0}^{n}\alpha^{n-k}\beta^k
=\begin{cases}
\dfrac{\alpha^{n+1}-\beta^{n+1}}{\alpha-\beta},&\alpha\ne\beta,\\
(n+1)\alpha^n,&\alpha=\beta.
\end{cases}}$$

```{=html}

</div></details>

<p class="problem-source">来源：《线性代数习题精选精解》· 4.11</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;ALGEBRA&quot;, &quot;方程与置换&quot;], &quot;tags&quot;: [&quot;范德蒙德方法&quot;, &quot;单位根&quot;, &quot;置换&quot;], &quot;title&quot;: &quot;三次方程与根的置换&quot;}"}

```{=html}

<div class="problem-meta">MATH / ALGEBRA / 方程与置换</div>

<h3>03. 三次方程与根的置换</h3>

<div class="entry-tags">#范德蒙德方法 · #单位根 · #置换</div>

```

设 $a,b,c$ 是方程 $x^3-3x-1=0$ 的三个根，$\omega=e^{2\pi i/3}$。令

$$A=a+\omega b+\omega^2c,\qquad B=a+\omega^2b+\omega c,\qquad U=A^3,\quad V=B^3.$$

1. 分别将 $(a,b,c)$ 换为 $(b,c,a)$ 和 $(a,c,b)$，求 $U,V$ 的变化。
2. 求 $U+V$ 与 $UV$。
3. 用范德蒙德方法求原方程的三个根。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**1.** 由 $\omega^3=1$，循环置换 $(a,b,c)\mapsto(b,c,a)$ 给出

$$(A,B)\mapsto(\omega^2A,\omega B),\qquad(U,V)\mapsto(U,V).$$

交换 $b,c$ 则给出 $(A,B)\mapsto(B,A)$，从而 $(U,V)\mapsto(V,U)$。

**2.** 由韦达定理，

$$a+b+c=0,\qquad ab+bc+ca=-3,\qquad abc=1.$$

利用 $1+\omega+\omega^2=0$，得

$$AB=a^2+b^2+c^2-ab-bc-ca=9,$$

$$A+B=2a-b-c=3a.$$

故

$$U+V=(A+B)^3-3AB(A+B)=27(a^3-3a)=27,$$

$$UV=(AB)^3=729.$$

因此 $U,V$ 是 $t^2-27t+729=0$ 的两个根，即

$$\{U,V\}=\left\{\frac{27+27i\sqrt3}{2},\frac{27-27i\sqrt3}{2}\right\}.$$

**3.** 取 $A=3e^{i\pi/9}$，$B=3e^{-i\pi/9}$，满足 $AB=9$。三个相容的立方根组合为 $(\omega^kA,\omega^{-k}B)$，故原方程的根为

$$\boxed{x_k=\frac{\omega^kA+\omega^{-k}B}{3}
=2\cos\left(\frac\pi9+\frac{2k\pi}{3}\right),\qquad k=0,1,2.}$$

```{=html}

</div></details>

<p class="problem-source">来源：据《从一元一次方程到伽罗瓦理论》§5.2 范德蒙德方法改编</p>

```

:::

```{=html}

<details id="discussion-2026-10-21" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-21/" data-comment-date="2026-10-21" data-comment-title="每日好题 · 2026-10-21">

<summary>discussion/ <span>2026-10-21 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-20"}

## 2026-10-20 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列与极限&quot;], &quot;tags&quot;: [&quot;介值定理&quot;, &quot;单调性&quot;, &quot;隐式数列&quot;], &quot;title&quot;: &quot;隐式定义的根与指数极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列与极限</div>

<h3>01. 隐式定义的根与指数极限</h3>

<div class="entry-tags">#介值定理 · #单调性 · #隐式数列</div>

```

设 $f_n(x)=x^n+nx-2$，$x\in(0,+\infty)$，$n\in\mathbb N_+$。

1. 证明 $f_n$ 有唯一正根，记为 $x_n$。
2. 求 $\displaystyle\lim_{n\to+\infty}(1+x_n)^n$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**答案** 唯一正根存在；所求极限为 $e^2$。

**详细解析**

对固定 $n$，$x^n+nx-2$ 连续严格递增。在延拓后的端点 $f_n(0)=-2<0$，而 $f_n(2)=2^n+2n-2>0$，由介值定理至少有一个正根，再由严格递增性保证唯一。

根满足 $x_n^n+nx_n=2$，所以 $0<x_n<2/n$，进而 $x_n\to0$。对 $n\ge3$，

$$0<x_n^n<(2/n)^n\to0,$$

故 $nx_n=2-x_n^n\to2$。于是

$$n\ln(1+x_n)=nx_n\frac{\ln(1+x_n)}{x_n}\to2,$$

取指数得到 $e^2$。核心是从根方程估计 $x_n$ 的尺度，而非试图写出高次方程根式。

**知识点与易错点** 根的存在与唯一分别用介值定理和单调性；根方程给出尺度。

```{=html}

</div></details>

<p class="problem-source">来源：2023–2024 学年微积分第一次小测往年题 · 另甲-7</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;AI&quot;, &quot;FIP&quot;, &quot;递归&quot;], &quot;tags&quot;: [&quot;基准情形&quot;, &quot;递归&quot;, &quot;列表&quot;], &quot;title&quot;: &quot;FIP W06 · Quick Check 3&quot;}"}

```{=html}

<div class="problem-meta">AI / FIP / 递归</div>

<h3>02. FIP W06 · Quick Check 3</h3>

<div class="entry-tags">#基准情形 · #递归 · #列表</div>

```

已知`first(xs)`返回第一个元素，`butfirst(xs)`返回去掉首元素后的剩余列表，`isempty(xs)`判断列表是否为空。不使用循环，实现`count`、`reverse`、`find`、`iterate`和讲义中的`accumarate`（累计）。以下默认`xs`支持构造空列表、单元素列表以及列表拼接。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

```python
def count(xs):
	if isempty(xs):
		return 0
	return 1 + count(butfirst(xs))

def reverse(xs):
	if isempty(xs):
		return []
	return reverse(butfirst(xs)) + [first(xs)]

def find(xs, element):
	if isempty(xs):
		return False
	return first(xs) == element or find(butfirst(xs), element)

def iterate(xs, f):
	if isempty(xs):
		return
	f(first(xs))
	iterate(butfirst(xs), f)

def accumarate(xs, f, value):
	if isempty(xs):
		return value
	return accumarate(butfirst(xs), f, f(first(xs), value))
```


五题的**Base Case**都是空列表：数量为`0`、逆序为空列表、查找为`False`、遍历直接结束、累计则返回当前`value`；**Progress**都是递归处理`butfirst(xs)`。`reverse`必须把当前首元素放在剩余列表逆序结果的末尾；`find`借助`or`短路，找到后不再继续查；`iterate`先调用`f`再递归，保持原有顺序；`accumarate`先算`f(first(xs), value)`，再把新值交给下一层，所以`f`的两个参数顺序不能颠倒。

```{=html}

</div></details>

<p class="problem-source">来源：FIP W06 递归 · Quick Check 3</p>

```

:::

```{=html}

<details id="discussion-2026-10-20" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-20/" data-comment-date="2026-10-20" data-comment-title="每日好题 · 2026-10-20">

<summary>discussion/ <span>2026-10-20 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-19"}

## 2026-10-19 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列与极限&quot;], &quot;tags&quot;: [&quot;分段估计&quot;, &quot;夹逼定理&quot;], &quot;title&quot;: &quot;不同次根组成的变项数列和&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列与极限</div>

<h3>01. 不同次根组成的变项数列和</h3>

<div class="entry-tags">#分段估计 · #夹逼定理</div>

```

求极限

$$
\lim_{n\to+\infty}\frac{n+n^{1/2}+n^{1/3}+\cdots+n^{1/n}}{n}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

用夹逼。考虑

**① 下界**

$$
\frac1n\sum_{k=1}^{n}n^{1/k}
=1+\frac1n\sum_{k=2}^{n}n^{1/k}
\ge1+\frac1n\cdot(n-1)
=2-\frac1n.
$$

**② 上界**

我们考虑用无限项放缩。

取 $m$，$m\ge2$。则

$$
\frac1n\sum_{k=1}^{n}n^{1/k}
=\frac1n\sum_{k=1}^{m}n^{1/k}
+\frac1n\sum_{k=m+1}^{n}n^{1/k}.
$$

**前 $m$ 项**

$$
\begin{aligned}
\frac1n\sum_{k=1}^{m}n^{1/k}
&=\frac1n\left(n+\sum_{k=2}^{m}n^{1/k}\right)\\
&\le1+\frac1n\sum_{k=2}^{m}\sqrt n\\
&=1+\frac{m-1}{n}\sqrt n
=1+\frac{m-1}{\sqrt n}.
\end{aligned}
$$

**后 $(n-m)$ 项**

$\because k\ge m+1$，

$\therefore\dfrac1k\le\dfrac1{m+1}$，即 $n^{1/k}\le n^{1/(m+1)}$。

$$
\frac1n\sum_{k=m+1}^{n}n^{1/k}
\le\frac1n(n-m)\cdot n^{1/(m+1)}
=\left(1-\frac mn\right)n^{1/(m+1)}.
$$

则

$$
2-\frac1n
\le\frac1n\sum_{k=1}^{n}n^{1/k}
\le1+\frac{m-1}{\sqrt n}
+\left(1-\frac mn\right)n^{1/(m+1)}.
$$

我们不难猜出极限是 $2$，为了让右侧收敛于 $2$，要有

$$
\lim_{n\to\infty}\left[
\frac{m-1}{\sqrt n}
+\left(1-\frac mn\right)n^{1/(m+1)}
\right]=1.
$$

则当 $m\sim n^{\alpha}$，$0<\alpha<\dfrac12$ 时，

$$
\begin{aligned}
&\lim_{n\to\infty}\left[
\frac{m-1}{\sqrt n}
+\left(1-\frac mn\right)n^{1/(m+1)}
\right]\\
&=\lim_{n\to\infty}\left[0+n^{1/(m+1)}\right]\\
&=\lim_{n\to\infty}e^{\frac{\ln n}{m+1}}\\
&=e^0=1.
\end{aligned}
$$

而 $n^{\alpha}$ 阶数高于 $\ln n$，满足题意。

```{=html}

</div></details>

<p class="problem-source">来源：微积分第一次小测往年题（2023–2024 学年题目汇编）</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列与极限&quot;], &quot;tags&quot;: [&quot;有界扰动&quot;, &quot;夹逼定理&quot;], &quot;title&quot;: &quot;有界扰动的变项数列和&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列与极限</div>

<h3>02. 有界扰动的变项数列和</h3>

<div class="entry-tags">#有界扰动 · #夹逼定理</div>

```

求极限

$$
\lim_{n\to+\infty}\sum_{k=1}^{n}\frac{k+\sin k}{n^2+k}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**答案：** $\displaystyle\frac12$。

将整个和拆成主项与扰动：

$$
A_n=\sum_{k=1}^{n}\frac{k}{n^2+k},\qquad
R_n=\sum_{k=1}^{n}\frac{\sin k}{n^2+k}.
$$

当 $1\le k\le n$ 时，$n^2\le n^2+k\le n^2+n$，故

$$
\frac{\sum_{k=1}^{n}k}{n^2+n}\le A_n
\le\frac{\sum_{k=1}^{n}k}{n^2},
$$

即

$$
\frac12\le A_n\le\frac{n+1}{2n}.
$$

由夹逼定理，$A_n\to1/2$。另一方面，利用 $|\sin k|\le1$，

$$
|R_n|\le\sum_{k=1}^{n}\frac1{n^2+k}
\le\frac{n}{n^2}=\frac1n\longrightarrow0.
$$

因此原极限为 $\lim(A_n+R_n)=1/2$。

**易错点：** 不需要求 $\sin k$ 的部分和；控制每项误差后，还要计入总项数 $n$。固定每一项趋于零，并不意味着整个变项和趋于零。

参考：[2023–2024 微积分第一次小测归档，甲-2](/posts/20261018-calculus-quiz-1-2023-2024/#甲-2.-有界扰动的变项数列和)。

```{=html}

</div></details>

<p class="problem-source">来源：微积分第一次小测往年题（2023–2024 学年题目汇编）</p>

```

:::

```{=html}

<details id="discussion-2026-10-19" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-19/" data-comment-date="2026-10-19" data-comment-title="每日好题 · 2026-10-19">

<summary>discussion/ <span>2026-10-19 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-18"}

## 2026-10-18 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列与极限&quot;], &quot;tags&quot;: [&quot;夹逼定理&quot;, &quot;变项数列和&quot;], &quot;title&quot;: &quot;含根式分母的平方和极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列与极限</div>

<h3>01. 含根式分母的平方和极限</h3>

<div class="entry-tags">#夹逼定理 · #变项数列和</div>

```

计算

$$
\lim_{n\to+\infty}\left(
\frac{1^2}{\sqrt{n^6+1^2}}+
\frac{2^2}{\sqrt{n^6+2^2}}+\cdots+
\frac{n^2}{\sqrt{n^6+n^2}}
\right).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**答案：** $\displaystyle\frac13$。

记括号内的和为 $S_n$。对 $1\le k\le n$，有

$$
n^3\le\sqrt{n^6+k^2}\le\sqrt{n^6+n^2}
=n^3\sqrt{1+\frac1{n^4}}.
$$

各项分子均为正，因此

$$
\frac{\sum_{k=1}^{n}k^2}{n^3\sqrt{1+1/n^4}}
\le S_n\le
\frac{\sum_{k=1}^{n}k^2}{n^3}.
$$

利用平方和公式，

$$
\frac{\sum_{k=1}^{n}k^2}{n^3}
=\frac{n(n+1)(2n+1)}{6n^3}\longrightarrow\frac13,
\qquad
\sqrt{1+\frac1{n^4}}\longrightarrow1.
$$

由夹逼定理，$S_n\to1/3$。

**关键：** 对所有 $1\le k\le n$ 统一估计分母，再控制整个和；不能只看固定一项的极限。

```{=html}

</div></details>

<p class="problem-source">来源：微积分甲课程教师分享</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列与极限&quot;], &quot;tags&quot;: [&quot;单调有界定理&quot;, &quot;对数不等式&quot;], &quot;title&quot;: &quot;调和和减去对数的收敛性&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列与极限</div>

<h3>02. 调和和减去对数的收敛性</h3>

<div class="entry-tags">#单调有界定理 · #对数不等式</div>

```

设

$$
a_n=1+\frac12+\cdots+\frac1n-\ln n.
$$

证明数列 $\{a_n\}$ 收敛。

该数列的极限记为 $\gamma$，称为 Euler 常数（欧拉–马歇罗尼常数），$\gamma=0.5772\ldots$。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**思路：** 证明 $a_n$ 单调递减且有下界。

由于 $1/x$ 在正半轴严格递减，有

$$
\ln\frac{n+1}{n}
=\int_n^{n+1}\frac{\mathrm dx}{x}
>\frac1{n+1}.
$$

因此

$$
a_{n+1}-a_n
=\frac1{n+1}-\ln\frac{n+1}{n}<0,
$$

故 $\{a_n\}$ 严格递减。

另一方面，对每个正整数 $k$，

$$
\int_k^{k+1}\frac{\mathrm dx}{x}<\frac1k.
$$

将 $k=1,\ldots,n$ 的不等式相加，得

$$
\ln(n+1)<\sum_{k=1}^{n}\frac1k.
$$

从而

$$
a_n>\ln(n+1)-\ln n>0.
$$

数列单调递减且以 $0$ 为下界，由单调有界定理可知它收敛，其极限即为 $\gamma$。

**不使用积分的表述：** 上述估计也可由基本对数不等式

$$
\frac{t}{1+t}<\ln(1+t)<t\qquad(t>0)
$$

得到。取 $t=1/n$，左侧用于证明递减；将右侧从 $n=1$ 起累加，用于证明下界。

```{=html}

</div></details>

<p class="problem-source">来源：微积分甲课程教师分享</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列与极限&quot;], &quot;tags&quot;: [&quot;反正切&quot;, &quot;等价无穷小&quot;], &quot;title&quot;: &quot;反正切趋于四分之 π 的一阶极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列与极限</div>

<h3>03. 反正切趋于四分之 π 的一阶极限</h3>

<div class="entry-tags">#反正切 · #等价无穷小</div>

```

计算

$$
\lim_{n\to+\infty}
 n\left(\frac\pi4-\arctan\frac{n}{n+1}\right).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**答案：** $\displaystyle\frac12$。

由 $0<n/(n+1)<1$，角 $\pi/4-\arctan(n/(n+1))$ 位于 $(0,\pi/4)$。利用正切差角公式，

$$
\tan\left(\frac\pi4-\arctan\frac{n}{n+1}\right)
=\frac{1-\frac n{n+1}}{1+\frac n{n+1}}
=\frac1{2n+1}.
$$

角度在反正切的主值区间内，故

$$
\frac\pi4-\arctan\frac{n}{n+1}
=\arctan\frac1{2n+1}.
$$

再由 $\arctan t/t\to1$（$t\to0$），得到

$$
n\arctan\frac1{2n+1}
=\frac{n}{2n+1}
\frac{\arctan\frac1{2n+1}}{\frac1{2n+1}}
\longrightarrow\frac12.
$$

```{=html}

</div></details>

<p class="problem-source">来源：微积分甲课程教师分享</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列与极限&quot;], &quot;tags&quot;: [&quot;反正切&quot;, &quot;差角公式&quot;, &quot;等价无穷小&quot;], &quot;title&quot;: &quot;相邻反正切值之差的二阶极限&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列与极限</div>

<h3>04. 相邻反正切值之差的二阶极限</h3>

<div class="entry-tags">#反正切 · #差角公式 · #等价无穷小</div>

```

计算

$$
\lim_{n\to+\infty}
 n^2\left(\arctan\frac{n+1}{n+2}-\arctan\frac n{n+1}\right).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**答案：** $\displaystyle\frac12$。

记括号内的差为 $\theta_n$。由于

$$
0<\frac n{n+1}<\frac{n+1}{n+2}<1,
$$

故 $0<\theta_n<\pi/4$。由正切差角公式，

$$
\tan\theta_n
=\frac{\frac{n+1}{n+2}-\frac n{n+1}}
{1+\frac{n+1}{n+2}\frac n{n+1}}
=\frac{\frac1{(n+1)(n+2)}}{\frac{2(n+1)}{n+2}}
=\frac1{2(n+1)^2}.
$$

因此

$$
\theta_n=\arctan\frac1{2(n+1)^2}.
$$

利用 $\arctan t/t\to1$，可得

$$
n^2\theta_n
=\frac{n^2}{2(n+1)^2}
\frac{\arctan\frac1{2(n+1)^2}}{\frac1{2(n+1)^2}}
\longrightarrow\frac12.
$$

**注意：** 两个反正切值都趋于 $\pi/4$，不能分别作一阶等价替换后相减；这里先将差准确化为一个反正切，再求极限。

```{=html}

</div></details>

<p class="problem-source">来源：微积分甲课程教师分享</p>

```

:::

```{=html}

<details id="discussion-2026-10-18" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-18/" data-comment-date="2026-10-18" data-comment-title="每日好题 · 2026-10-18">

<summary>discussion/ <span>2026-10-18 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-17"}

## 2026-10-17 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列与极限&quot;], &quot;tags&quot;: [&quot;次可加性&quot;, &quot;下确界&quot;, &quot;极限&quot;], &quot;title&quot;: &quot;次可加数列与 Fekete 引理&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列与极限</div>

<h3>01. 次可加数列与 Fekete 引理</h3>

<div class="entry-tags">#次可加性 · #下确界 · #极限</div>

```

设实数数列 $\{x_n\}_{n\ge1}$ 满足：对任意正整数 $m,n$，

$$
0\le x_{m+n}\le x_m+x_n.
$$

证明 $\displaystyle\lim_{n\to\infty}\frac{x_n}{n}$ 存在，且

$$
\lim_{n\to\infty}\frac{x_n}{n}
=\inf_{k\ge1}\frac{x_k}{k}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**思路：** 固定一个分块长度 $k$，将 $n$ 写成 $qk+r$。次可加性控制完整的块，有限种余数产生的误差除以 $n$ 后趋于零。

**1. 确定下确界。** 题设直接保证 $x_n\ge0$（$n\ge2$）。同时，由 $0\le x_2\le2x_1$ 可知 $x_1\ge0$。因此

$$
\alpha=\inf_{k\ge1}\frac{x_k}{k}
$$

是有限的非负实数，且对所有 $n\ge1$，$x_n/n\ge\alpha$。

**2. 固定分块长度。** 固定正整数 $k$，对 $n\ge k$，作带余除法

$$
n=qk+r,\qquad q\ge1,\quad0\le r<k.
$$

反复使用次可加性：当 $r>0$ 时，$x_n\le qx_k+x_r$；当 $r=0$ 时，$x_n\le qx_k$。

仅为统一记号，令 $x_0=0$，再记

$$
M_k=\max\{x_0,x_1,\ldots,x_{k-1}\}.
$$

于是两种情形均给出

$$
\alpha\le\frac{x_n}{n}
\le\frac{qx_k}{n}+\frac{M_k}{n}
\le\frac{x_k}{k}+\frac{M_k}{n},
$$

其中最后一步用到了 $qk\le n$ 和 $x_k\ge0$。

**3. 用下确界收束。** 任给 $\varepsilon>0$，由下确界的定义，可选定 $k$ 使

$$
\alpha\le\frac{x_k}{k}<\alpha+\frac\varepsilon2.
$$

固定这个 $k$，再取充分大的 $n$，使 $M_k/n<\varepsilon/2$，便有

$$
0\le\frac{x_n}{n}-\alpha
\le\frac{x_k}{k}-\alpha+\frac{M_k}{n}<\varepsilon.
$$

故 $x_n/n\to\alpha$，即得结论。

这里先选 $k$，再令 $n$ 充分大；不能让分块长度随 $n$ 任意变化。

```{=html}

</div></details>

<p class="problem-source">来源：吉米多维奇数学分析习题集-137题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;换元法&quot;, &quot;多项式&quot;, &quot;三角行列式&quot;], &quot;title&quot;: &quot;换元法计算上 a 下 b 的行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>02. 换元法计算上 a 下 b 的行列式</h3>

<div class="entry-tags">#换元法 · #多项式 · #三角行列式</div>

```

设 $a\ne b$，证明

$$
D=\begin{vmatrix}
x_1&a&\cdots&a\\
b&x_2&\cdots&a\\
\vdots&\vdots&\ddots&\vdots\\
b&b&\cdots&x_n
\end{vmatrix}
=\frac{a f(b)-b f(a)}{a-b},
$$

其中

$$
f(t)=\prod_{i=1}^{n}(x_i-t).
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**思路：** 给行列式的每个元素加上同一个参数 $t$，得到一个至多一次的多项式；令 $t=-a,-b$，它分别变成下三角、上三角行列式。

令

$$
P(t)=\begin{vmatrix}
x_1+t&a+t&\cdots&a+t\\
b+t&x_2+t&\cdots&a+t\\
\vdots&\vdots&\ddots&\vdots\\
b+t&b+t&\cdots&x_n+t
\end{vmatrix}.
$$

从最后一行向第二行依次作 $R_i\leftarrow R_i-R_{i-1}$。由于按从下往上的顺序操作，减去的都是尚未改变的原行。这些操作不改变行列式，并且使第二行至第 $n$ 行中的参数 $t$ 全部消去。

所以只有第一行含 $t$，按第一行展开可知 $P(t)$ 是关于 $t$ 的至多一次多项式。又 $P(0)=D$，故可写为

$$
P(t)=ct+D.
$$

当 $t=-a$ 时，上三角区域全为零，故

$$
P(-a)=\prod_{i=1}^{n}(x_i-a)=f(a).
$$

当 $t=-b$ 时，下三角区域全为零，故

$$
P(-b)=\prod_{i=1}^{n}(x_i-b)=f(b).
$$

因此

$$
-ac+D=f(a),\qquad -bc+D=f(b).
$$

第二式乘 $a$，第一式乘 $b$，相减消去 $c$，得到

$$
(a-b)D=a f(b)-b f(a).
$$

因为 $a\ne b$，除以 $a-b$ 即得所证公式。

这里应说“至多一次”，因为某些参数下 $c$ 可以为零。

```{=html}

</div></details>

<p class="problem-source">来源：线性代数习题精选精解</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;COMBINATORICS&quot;, &quot;抽屉原理&quot;], &quot;tags&quot;: [&quot;前缀和&quot;, &quot;抽屉原理&quot;], &quot;title&quot;: &quot;A chess master and exactly 21 games&quot;}"}

```{=html}

<div class="problem-meta">MATH / COMBINATORICS / 抽屉原理</div>

<h3>03. A chess master and exactly 21 games</h3>

<div class="entry-tags">#前缀和 · #抽屉原理</div>

```

A chess master who has 11 weeks to prepare for a tournament decides to play at least one game every day, but in order not to tire himself he decides not to play more than 12 games during any one week. Show that there exists a succession of days during which the chess master will have played exactly 21 games.

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

Let $a_i$ be the total number of games played during the first $i$ days, for $1\le i\le77$.

Since at least one game is played each day,

$$
1\le a_1<a_2<\cdots<a_{77}.
$$

There are $11$ weeks, with at most $12$ games in each week, so

$$
a_{77}\le11\cdot12=132.
$$

Now consider the two lists

$$
a_1,a_2,\ldots,a_{77}
$$

and

$$
a_1+21,a_2+21,\ldots,a_{77}+21.
$$

Together they contain $154$ integer entries, all lying between $1$ and $153$. By the pigeonhole principle, two entries must be equal.

Each list is strictly increasing, so equality cannot occur between two entries from the same list. Hence there exist indices $i,j$ such that

$$
a_i=a_j+21.
$$

Since $a_i>a_j$, we have $i>j$. Consequently, the total number of games played on the consecutive days $j+1,j+2,\ldots,i$ is

$$
a_i-a_j=21,
$$

as required.

```{=html}

</div></details>

<p class="problem-source">来源：Introductory Combinatics</p>

```

:::

```{=html}

<details id="discussion-2026-10-17" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-17/" data-comment-date="2026-10-17" data-comment-title="每日好题 · 2026-10-17">

<summary>discussion/ <span>2026-10-17 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

::: {.problem-day data-date="2026-10-16"}

## 2026-10-16 {.problem-date-heading}

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;CALCULUS&quot;, &quot;数列与极限&quot;], &quot;tags&quot;: [&quot;反证法&quot;, &quot;阶乘级数&quot;], &quot;title&quot;: &quot;证明 e 是无理数&quot;}"}

```{=html}

<div class="problem-meta">MATH / CALCULUS / 数列与极限</div>

<h3>01. 证明 e 是无理数</h3>

<div class="entry-tags">#反证法 · #阶乘级数</div>

```

证明自然常数 $e$ 是无理数。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**思路：** 沿用博客《吉米多维奇刷题-数列-1》中的证明：利用阶乘级数的余项，构造一个严格介于 $0$ 与 $1$ 之间的整数。

由 $e$ 的阶乘级数展开，对任意正整数 $n$，记

$$
R_n=e-\sum_{k=0}^{n}\frac1{k!}=\sum_{k=n+1}^{\infty}\frac1{k!}.
$$

余项首项为 $1/(n+1)!$，后续相邻项的比值不超过 $1/(n+2)$，且从某项起严格小于它。因此

$$
0<R_n<\frac1{(n+1)!}\sum_{j=0}^{\infty}\frac1{(n+2)^j}
=\frac{n+2}{(n+1)^2n!}<\frac1{n\,n!}.
$$

反设 $e=p/q$，其中 $p,q$ 为正整数。取 $n=q$，两边同乘 $q!q$，得到

$$
0<q!q\,e-\sum_{k=0}^{q}\frac{q!q}{k!}<1.
$$

然而 $q!q\,e=pq!$ 为整数，且当 $0\le k\le q$ 时，$q!q/k!$ 也为整数。因此中间的数是整数，与它严格介于 $0$ 和 $1$ 之间矛盾。

故 $e$ 是无理数。

参考：[本站博客第 72、73 题](/posts/20261009-analysis-array-1/)。

```{=html}

</div></details>

<p class="problem-source">来源：本站博客《吉米多维奇刷题-数列-1》第 72、73 题</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;LINEAR-ALGEBRA&quot;, &quot;行列式&quot;], &quot;tags&quot;: [&quot;拆分法&quot;, &quot;行列式性质&quot;], &quot;title&quot;: &quot;乘积为 1 的四元行列式&quot;}"}

```{=html}

<div class="problem-meta">MATH / LINEAR-ALGEBRA / 行列式</div>

<h3>02. 乘积为 1 的四元行列式</h3>

<div class="entry-tags">#拆分法 · #行列式性质</div>

```

设 $abcd=1$，计算

$$
D=\begin{vmatrix}
a^2+\dfrac1{a^2}&a&\dfrac1a&1\\
b^2+\dfrac1{b^2}&b&\dfrac1b&1\\
c^2+\dfrac1{c^2}&c&\dfrac1c&1\\
d^2+\dfrac1{d^2}&d&\dfrac1d&1
\end{vmatrix}.
$$

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**解：** 按第一列的加法拆分，得

$$
D=
\begin{vmatrix}
a^2&a&1/a&1\\
b^2&b&1/b&1\\
c^2&c&1/c&1\\
d^2&d&1/d&1
\end{vmatrix}
+
\begin{vmatrix}
1/a^2&a&1/a&1\\
1/b^2&b&1/b&1\\
1/c^2&c&1/c&1\\
1/d^2&d&1/d&1
\end{vmatrix}.
$$

从第一个行列式的四行分别提出 $a,b,c,d$，得到

$$
D=abcd
\begin{vmatrix}
a&1&1/a^2&1/a\\
b&1&1/b^2&1/b\\
c&1&1/c^2&1/c\\
d&1&1/d^2&1/d
\end{vmatrix}
+
\begin{vmatrix}
1/a^2&a&1/a&1\\
1/b^2&b&1/b&1\\
1/c^2&c&1/c&1\\
1/d^2&d&1/d&1
\end{vmatrix}.
$$

将第二个行列式的列顺序调整为原来的第 $2,4,1,3$ 列：先交换第 $1,2$ 列，再将第 $4$ 列向左交换两次，共交换三次，因此变号。于是

$$
D=(abcd-1)
\begin{vmatrix}
a&1&1/a^2&1/a\\
b&1&1/b^2&1/b\\
c&1&1/c^2&1/c\\
d&1&1/d^2&1/d
\end{vmatrix}
=0.
$$

```{=html}

</div></details>

<p class="problem-source">来源：线性代数习题精选精解</p>

```

:::

::: {.problem-entry data-problem="{&quot;path&quot;: [&quot;MATH&quot;, &quot;COMBINATORICS&quot;, &quot;抽屉原理&quot;], &quot;tags&quot;: [&quot;同余&quot;, &quot;抽屉原理&quot;], &quot;title&quot;: &quot;52 个整数中的和或差&quot;}"}

```{=html}

<div class="problem-meta">MATH / COMBINATORICS / 抽屉原理</div>

<h3>03. 52 个整数中的和或差</h3>

<div class="entry-tags">#同余 · #抽屉原理</div>

```

证明：任给 $52$ 个整数，其中必有两个整数，它们的和或差能被 $100$ 整除。

```{=html}

<details class="problem-answer"><summary>answer/ 展开答案</summary><div class="problem-solution">

```

**思路：** 将模 $100$ 意义下互为相反数的余数放进同一个抽屉。

将模 $100$ 的 $100$ 种余数分成以下 $51$ 组：

$$
\{0\},\quad\{50\},\quad\{1,99\},\quad\{2,98\},\quad\ldots,\quad\{49,51\}.
$$

每个整数按照它除以 $100$ 的非负余数归入对应组。由于有 $52$ 个整数、只有 $51$ 个组，由抽屉原理，至少有两个整数 $u,v$ 被归入同一组。

- 如果两者的余数相同，则 $u-v\equiv0\pmod{100}$，即它们的差能被 $100$ 整除。
- 如果两者的余数不同，则该组必为 $\{r,100-r\}$，从而 $u+v\equiv0\pmod{100}$，即它们的和能被 $100$ 整除。

因此结论成立。整数允许为负数，也允许重复；这里选取的是所给 $52$ 个整数中的两个不同位置。

**补充：为什么是 52？** 取 $0,1,2,\ldots,50$ 这 $51$ 个整数，任意两个不同数的差的绝对值介于 $1$ 与 $50$ 之间，和介于 $1$ 与 $99$ 之间，都不能被 $100$ 整除。因此 $52$ 是保证结论成立的最小数量。

```{=html}

</div></details>

<p class="problem-source">来源：Introductory Combinatics</p>

```

:::

```{=html}

<details id="discussion-2026-10-16" class="log-comments problem-discussion" data-comment-term="/problems/2026-10-16/" data-comment-date="2026-10-16" data-comment-title="每日好题 · 2026-10-16">

<summary>discussion/ <span>2026-10-16 · 当日讨论</span></summary>

<div class="log-comments-body"><p class="log-comments-status" aria-live="polite">展开后加载讨论，使用 GitHub 账号分享思路、提问或勘误。</p><div class="log-comments-widget"></div></div>

</details>

```

:::

```{=html}

<script id="problem-index" type="application/json">{"builtDate": "2027-01-02", "dates": {"2027-01-02": 1, "2027-01-01": 1, "2026-12-31": 1, "2026-12-30": 1, "2026-12-29": 1, "2026-12-28": 1, "2026-12-27": 1, "2026-12-26": 1, "2026-12-25": 1, "2026-12-24": 1, "2026-12-23": 1, "2026-12-22": 1, "2026-12-21": 1, "2026-12-20": 1, "2026-12-19": 1, "2026-12-18": 1, "2026-12-17": 4, "2026-12-16": 1, "2026-12-15": 1, "2026-12-14": 1, "2026-12-13": 1, "2026-12-12": 1, "2026-12-11": 1, "2026-12-10": 1, "2026-12-09": 1, "2026-12-08": 1, "2026-12-07": 1, "2026-12-06": 2, "2026-12-05": 2, "2026-12-04": 2, "2026-12-03": 3, "2026-12-02": 1, "2026-12-01": 1, "2026-11-30": 2, "2026-11-29": 2, "2026-11-28": 3, "2026-11-27": 1, "2026-11-26": 2, "2026-11-25": 4, "2026-11-24": 3, "2026-11-23": 7, "2026-11-22": 2, "2026-11-21": 2, "2026-11-20": 2, "2026-11-19": 2, "2026-11-18": 2, "2026-11-17": 3, "2026-11-16": 2, "2026-11-15": 2, "2026-11-14": 2, "2026-11-13": 2, "2026-11-12": 1, "2026-11-11": 2, "2026-11-10": 2, "2026-11-09": 3, "2026-11-08": 2, "2026-11-07": 2, "2026-11-06": 6, "2026-11-05": 1, "2026-11-04": 1, "2026-11-03": 3, "2026-11-02": 6, "2026-11-01": 2, "2026-10-31": 2, "2026-10-30": 2, "2026-10-29": 2, "2026-10-28": 3, "2026-10-27": 1, "2026-10-26": 2, "2026-10-25": 3, "2026-10-24": 2, "2026-10-23": 2, "2026-10-22": 4, "2026-10-21": 3, "2026-10-20": 2, "2026-10-19": 2, "2026-10-18": 4, "2026-10-17": 3, "2026-10-16": 3}}</script>

```
