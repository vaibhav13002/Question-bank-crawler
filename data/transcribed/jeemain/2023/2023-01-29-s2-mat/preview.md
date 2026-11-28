# 29 Jan 2023 Shift 2 · Maths

30 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-01-29-s2/resonance_Mathematics.pdf`


---

## Q61 · Integrals · OK · PDF page 2

The value of the integral $\int_{\frac{1}{2}}^{2} \frac{\tan^{-1} x}{x}\,dx$ is equal to

- **(A)** $\pi \log_e 2$
- **(B)** $\frac{1}{2}\log_e 2$
- **(C)** $\frac{\pi}{2}\log_e 2$ ✅
- **(D)** $\frac{\pi}{4}\log_e 2$

**Answer:** C

**Solution:**

Let $I = \int_{\frac{1}{2}}^{2} \frac{\tan^{-1} x}{x}\,dx$ \_\_\_\_(1)

replace $x$ by $\frac{1}{x}$

$I = \int_{2}^{\frac{1}{2}} x\left(\tan^{-1}\frac{1}{x}\right)\left(-\frac{1}{x^2}\,dx\right)$

$I = \int_{\frac{1}{2}}^{2} \frac{1}{x}\tan^{-1}\frac{1}{x}\,dx$ \_\_\_\_(2)

Adding (1) & (2)

$2I = \int_{\frac{1}{2}}^{2} \frac{1}{x}\left(\tan^{-1} x + \tan^{-1}\frac{1}{x}\right)dx$

$2I = \frac{\pi}{2}\int_{\frac{1}{2}}^{2} \frac{1}{x}\,dx$

$2I = \frac{\pi}{2}\left(\ln x\right)_{\frac{1}{2}}^{2}$

$I = \frac{\pi}{2}\ln 2$


---

## Q62 · Binomial Theorem · OK · PDF page 2

Let K be the sum of the coefficients of the odd powers of x in the expansion of $(1 + x)^{99}$. Let a be the middle term in the expansion of $\left(2 + \frac{1}{\sqrt{2}}\right)^{200}$. If $\frac{{}^{200}C_{99}K}{a} = \frac{2^l m}{n}$, where m and n are odd numbers, then the ordered pair (l, n) is equal to

- **(A)** (51, 99)
- **(B)** (50, 101) ✅
- **(C)** (50, 51)
- **(D)** (51, 101)

**Answer:** B

**Solution:**

Sum of odd coeff. of $x = \frac{2^{99} - 0}{2} = k$

$k = 2^{98}$

Middle term $\alpha = T_{101} = {}^{200}C_{100}\frac{(2)^{100}}{2^{50}}$

$= {}^{200}C_{100}\,2^{50}$

Now $\frac{{}^{200}C_{99} \times k}{\alpha} = \frac{200!}{100!\,99!} \times \frac{2^{98}}{{}^{200}C_{100} \times 2^{50}}$

$= \frac{100}{101} \times 2^{48}$

$= \frac{25}{101} \times 2^{50}$


---

## Q63 · Probability · OK · PDF page 3

Let $S = \lbrace w_1, w_2, \ldots\rbrace$ be the sample space associated to a random experiment. Let $p(w_n) = \frac{p(w_{n-1})}{2}$, $n \ge 2$. Let $A = \lbrace 2k + 3l : k, l \in \mathbb{N}\rbrace$ and $B = \lbrace w_n : n \in A\rbrace$. Then P (B) is equal to

- **(A)** $\frac{1}{16}$
- **(B)** $\frac{3}{64}$ ✅
- **(C)** $\frac{3}{32}$
- **(D)** $\frac{1}{32}$

**Answer:** B

**Solution:**

$P(w_n) = \frac{P(w_{n-1})}{2}$

$A = \lbrace 2k + 3l : k, l \in \mathbb{N}\rbrace$

$A = \lbrace 5, 7, 8, 9, 10, \ldots\rbrace$

$\frac{P(w_2)}{P(w_1)} = \frac{1}{2}$

$\frac{P(w_3)}{P(w_2)} = \frac{1}{2}$

$\vdots$

$\frac{P(w_{n+1})}{P(w_n)} = \frac{1}{2}$

$P(w_n) = \frac{1}{2^{n-1}}P(w_1)$

$P(B) = P(w_5) + P(w_7) + P(w_8) + P(w_9) + \ldots$

$= \frac{1}{2^4}P(w_1) + P(w_1)\left[\frac{1}{2^6} + \frac{1}{2^7} + \frac{1}{2^8} + \ldots\right]$

$= \frac{1}{2^4}P(w_1) + P(w_1) \times \frac{\frac{1}{2^6}}{1 - \frac{1}{2}}$

$= P(w_1)\left[\frac{1}{2^4} + \frac{1}{2^5}\right]$

$= P(w_1)\left(\frac{1}{16} + \frac{1}{32}\right)$

$= P(w_1) \cdot \frac{3}{32}$

$\Rightarrow P(w_1)\left(1 + \frac{1}{2} + \frac{1}{2^2} + \ldots\right) = 1$

$\Rightarrow P(w_1) \cdot 2 = 1$

$\Rightarrow P(w_1) = \frac{1}{2}$

$\Rightarrow P(B) = \frac{1}{2} \times \frac{3}{32} = \frac{3}{64}$


---

## Q64 · Trigonometric Functions · OK · PDF page 4

The set of all values of $\lambda$ for which the equation $\cos^2 2x - 2\sin^4 x - 2\cos^2 x = \lambda$ has a real solution x, is

- **(A)** $\left[-1, -\frac{1}{2}\right]$
- **(B)** $\left[-2, -\frac{3}{2}\right]$
- **(C)** $[-2, -1]$
- **(D)** $\left[-\frac{3}{2}, -1\right]$ ✅

**Answer:** D

**Solution:**

Let $f(x) = \cos^2 2x - 2\sin^4 x - 2\cos^2 x$

$= \cos^2 2x - 2\left(\frac{1 - \cos 2x}{2}\right)^2 - (1 + \cos 2x)$

$= \cos^2 2x - \frac{1}{2}(1 - 2\cos 2x + \cos^2 2x) - (1 + \cos 2x)$

$= \frac{1}{2}\cos^2 2x - \frac{3}{2}$

$\therefore \cos^2 2x \in [0, 1]$

$\Rightarrow \frac{1}{2}\cos^2 2x \in \left[0, \frac{1}{2}\right]$

$\Rightarrow \frac{1}{2}\cos^2 2x - \frac{3}{2} \in \left[-\frac{3}{2}, -1\right]$


---

## Q65 · Three Dimensional Geometry · OK · PDF page 4

The plane $2x - y + z = 4$ intersects the line segment joining the points A $(a, -2, 4)$ and B $(2, b, -3)$ at the point C in the ratio 2 : 1 and the distance of the point C from the origin is $\sqrt{5}$. If $ab \lt 0$ and P is the point $(a - b, b, 2b - a)$ then $CP^2$ is equal to

- **(A)** $\frac{73}{3}$
- **(B)** $\frac{97}{3}$
- **(C)** $\frac{16}{3}$
- **(D)** $\frac{17}{3}$ ✅

**Answer:** D

**Solution:**

$C \equiv \left(\frac{4 + a}{3}, \frac{2b - 2}{3}, \frac{-2}{3}\right)$

also lies on plane

$\Rightarrow 2\left(\frac{4 + a}{3}\right) - \left(\frac{2b - 2}{3}\right) + \left(\frac{-2}{3}\right) = 4$

$\Rightarrow a + 4 - (b - 1) - 1 = 6$

$\Rightarrow a - b = 2$ ...(1)

$\because OC = \sqrt{5} \Rightarrow \left(\frac{a + 4}{3}\right)^2 + \left(\frac{2b - 2}{3}\right)^2 + \frac{4}{9} = 5$

$\Rightarrow a^2 + 8a + 16 + 4b^2 - 8b + 4 + 4 = 45$

$\Rightarrow a^2 + 4b^2 + 8a - 8b = 21$

$\Rightarrow (b + 2)^2 + 4b^2 + 8(2) = 21$

$\Rightarrow 5b^2 + 4b - 1 = 0 \Rightarrow b = -1$ or $\frac{1}{5}$

$\Rightarrow a = 1$ or $\frac{11}{5}$

$\because ab \lt 0 \Rightarrow a = 1, b = -1$

$P \equiv (2, -1, -3)$ & $C \equiv \left(\frac{5}{3}, \frac{-4}{3}, \frac{-2}{3}\right)$

$CP^2 = \left(2 - \frac{5}{3}\right)^2 + \left(\frac{4}{3} - 1\right)^2 + \left(3 - \frac{2}{3}\right)^2$

$= \frac{1}{9} + \frac{1}{9} + \frac{49}{9} = \frac{51}{9} = \frac{17}{3}$


---

## Q66 · Relations and Functions · OK · PDF page 5

Let R be a relation defined on N as a R b if $2a + 3b$ is a multiple of 5, $a, b \in \mathbb{N}$. Then R is

- **(A)** transitive but not symmetric
- **(B)** an equivalence relation ✅
- **(C)** symmetric but not transitive
- **(D)** not reflexive

**Answer:** B

**Solution:**

For $(a, a) \Rightarrow 2a + 3b = 2a + 3a = 5a \Rightarrow$ divisible by 5

$\Rightarrow (a, a) \in R\ \forall\ a \in \mathbb{N} \Rightarrow$ reflexive

Let $(a, b) \in R \Rightarrow 2a + 3b = 5k_1$

and $5a + 5b = 5k_2$ then

$5a + 5b - 2a - 3b = 5(k_2 - k_1) \Rightarrow 2b + 3a = 5k$

$\Rightarrow (b, a) \in R \Rightarrow$ symmetric

Let $(a, b)$ & $(b, c)$ both belong to R

$\Rightarrow 2a + 3b = 5k_1$ & $2b + 3c = 5k_2$

then $2a + 3b + 2b + 3c = 5(k_1 + k_2) \Rightarrow 2a + 3c = 5k - 5b = 5\lambda$

$\Rightarrow (a, c) \in R \Rightarrow$ transitive


---

## Q67 · Sets · NEEDS_REVIEW · PDF page 5

The statement $B \Rightarrow ((\sim A) \vee B)$ is equivalent to :

- **(A)** $A \Rightarrow (A \Leftrightarrow B)$ ✅
- **(B)** $B \Rightarrow (A \Rightarrow B)$
- **(C)** $B \Rightarrow ((\sim A) \Rightarrow B)$
- **(D)** $A \Rightarrow ((\sim A) \Rightarrow B)$

**Answer:** A

> ⚠️ The source prints NTA's answer as option (1) and its own answer as option (2) or (3) or (4). The statement is a tautology, as are options (2), (3) and (4); option (1) is not, so NTA's key looks wrong. Check against NTA's official key.

**Solution:**

$B \rightarrow (\sim A \vee B) = B \rightarrow (A \rightarrow B) = \sim B \vee (\sim A \vee B) = t$

Similarly $B \Rightarrow ((\sim A) \Rightarrow B) = t$ and $A \Rightarrow ((\sim A) \Rightarrow B) = t$


---

## Q68 · Three Dimensional Geometry · OK · PDF page 6

If the lines $\frac{x - 1}{1} = \frac{y - 2}{2} = \frac{z + 3}{1}$ and $\frac{x - a}{2} = \frac{y + 2}{3} = \frac{z - 3}{1}$ intersect at the point P, then the distance of the point P from the plane $z = a$ is :

- **(A)** 22
- **(B)** 10
- **(C)** 28 ✅
- **(D)** 16

**Answer:** C

**Solution:**

$\frac{x - 1}{1} = \frac{y - 2}{2} = \frac{z + 3}{1} = \lambda$

a point on line $\equiv (\lambda + 1, 2\lambda + 2, \lambda - 3)$

$\frac{x - a}{2} = \frac{y + 2}{3} = \frac{z - 3}{1} = \mu$

a point on line $\equiv (2\mu + a, 3\mu - 2, \mu + 3)$

For point of intersection

$2\lambda + 2 = 3\mu - 2$ & $\lambda - 3 = \mu + 3$

$\Rightarrow 2\lambda - 3\mu = -4$ ....(1) $\quad$ $\lambda - \mu = 6$ ... (2)

Solving (1) & (2) $\Rightarrow \mu = 16, \lambda = 22$

and $2\mu + a = \lambda + 1$

$\Rightarrow 32 + a = 22 + 1 \Rightarrow a = -9$

$P \equiv (23, 46, 19)$

Distance of P from plane $z = -9$ is equal to $19 - (-9) = 28$


---

## Q69 · Three Dimensional Geometry · OK · PDF page 6

The shortest distance between the lines $\frac{x - 1}{2} = \frac{y + 8}{-7} = \frac{z - 4}{5}$ and $\frac{x - 1}{2} = \frac{y - 2}{1} = \frac{z - 6}{-3}$ is

- **(A)** $2\sqrt{3}$
- **(B)** $5\sqrt{3}$
- **(C)** $4\sqrt{3}$ ✅
- **(D)** $3\sqrt{3}$

**Answer:** C

**Solution:**

$L_1 : \frac{x - 1}{2} = \frac{y + 8}{-7} = \frac{z - 4}{5}$

$A \rightarrow \vec{a} = \hat{i} - 8\hat{j} + 4\hat{k},\ \vec{b} = 2\hat{i} - 7\hat{j} + 5\hat{k}$

$L_2 : \frac{x - 1}{2} = \frac{y - 2}{1} = \frac{z - 6}{-3}$

$C \rightarrow \vec{c} = \hat{i} + 2\hat{j} + 6\hat{k},\ \vec{d} = 2\hat{i} + \hat{j} - 3\hat{k}$

$\vec{b} \times \vec{d} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -7 & 5 \\ 2 & 1 & -3 \end{vmatrix} = 16\hat{i} + 16\hat{j} + 16\hat{k} \Rightarrow \hat{i} + \hat{j} + \hat{k}$

$S.D. = \left|\frac{\overrightarrow{AC} \cdot (\vec{b} \times \vec{d})}{|\vec{b} \times \vec{d}|}\right| = \left|\frac{(10\hat{j} + 2\hat{k}) \cdot (\hat{i} + \hat{j} + \hat{k})}{|\vec{b} \times \vec{d}|}\right|$

$S.D. = \frac{12}{\sqrt{3}} = 4\sqrt{3}$


---

## Q70 · Determinants · OK · PDF page 7

The set of all values of $t \in \mathbb{R}$, for which the matrix $\begin{bmatrix} e^t & e^{-t}(\sin t - 2\cos t) & e^{-t}(-2\sin t - \cos t) \\ e^t & e^{-t}(2\sin t + \cos t) & e^{-t}(\sin t - 2\cos t) \\ e^t & e^{-t}\cos t & e^{-t}\sin t \end{bmatrix}$ is invertible, is

- **(A)** $\mathbb{R}$ ✅
- **(B)** $\left\lbrace(2k + 1)\frac{\pi}{2}, k \in \mathbb{Z}\right\rbrace$
- **(C)** $\lbrace k\pi, k \in \mathbb{Z}\rbrace$
- **(D)** $\left\lbrace k\pi + \frac{\pi}{4}, k \in \mathbb{Z}\right\rbrace$

**Answer:** A

**Solution:**

$|A| = \begin{vmatrix} e^t & e^{-t}(\sin t - 2\cos t) & e^{-t}(-2\sin t - \cos t) \\ e^t & e^{-t}(2\sin t + \cos t) & e^{-t}(\sin t - 2\cos t) \\ e^t & e^{-t}\cos t & e^{-t}\sin t \end{vmatrix}$

$= e^t \cdot e^{-t} \cdot e^{-t}\begin{vmatrix} 1 & \sin t - 2\cos t & -2\sin t - \cos t \\ 1 & 2\sin t + \cos t & \sin t - 2\cos t \\ 1 & \cos t & \sin t \end{vmatrix}$

$R_1 \rightarrow R_1 - R_3,\ R_2 \rightarrow R_2 - R_3$

$|A| = e^{-t}\begin{vmatrix} 0 & \sin t - 3\cos t & -3\sin t - \cos t \\ 0 & 2\sin t & -2\cos t \\ 1 & \cos t & \sin t \end{vmatrix}$

$= e^{-t}\left(-2\cos t(\sin t - 3\cos t) + 2\sin t(3\sin t + \cos t)\right)$

$= e^{-t}(6\cos^2 t + 6\sin^2 t) = 6e^{-t}$

$|A| \ne 0\ \forall\ t \in \mathbb{R}$


---

## Q71 · Sequences and Series · OK · PDF page 7

Consider a function $f : \mathbb{N} \rightarrow \mathbb{R}$, satisfying

$f(1) + 2f(2) + 3f(3) + \ldots + xf(x) = x(x + 1)f(x) : x \ge 2$ with $f(1) = 1$. Then $\frac{1}{f(2022)} + \frac{1}{f(2028)}$ is equal to

- **(A)** 8400
- **(B)** 8100 ✅
- **(C)** 8200
- **(D)** 8000

**Answer:** B

**Solution:**

$f(1) + 2f(2) + 3f(3) \ldots\ldots\ldots nf(n) = n(n + 1)f(n)$ ...........(1)

replace n by $n + 1$

$f(1) + 2f(2) + 3f(3) \ldots\ldots\ldots nf(n) + (n + 1)f(n + 1) = (n + 1)(n + 2)f(n + 1)$ ..........(2)

Subtracting (1) from (2)

$(n + 1)f(n + 1) = (n + 1)(n + 2)f(n + 1) - n(n + 1)f(n)$ or $(n + 1)f(n + 1) - nf(n) = 0$ ..........(3)

put $n = 2, 3, 4 \ldots\ldots\ldots n + 1$ in eq. (3)

$3f(3) - 2f(2) = 0$

$4f(4) - 3f(3) = 0$

$\vdots$

$(n + 1)f(n + 1) - nf(n) = 0$

Add $\Rightarrow (n + 1)f(n + 1) = 2f(2)$

$\Rightarrow f(n + 1) = \frac{2f(2)}{n + 1}$ ............(4)

again put $n = 2$ in eq. (1)

$f(1) + 2f(2) = 6f(2)$

$\Rightarrow 1 = 4f(2) \Rightarrow f(2) = \frac{1}{4}$

Now by (4) $f(n) = \frac{1}{2n}$

$\Rightarrow \frac{1}{f(2022)} + \frac{1}{f(2028)} = 4044 + 4056 = 8100$


---

## Q72 · Permutations and Combinations · OK · PDF page 8

The letters of the word OUGHT are written in all possible ways and these words are arranged as in a dictionary, in a series. Then the serial number of the word TOUGH is

- **(A)** 79
- **(B)** 89 ✅
- **(C)** 86
- **(D)** 84

**Answer:** B

**Solution:**

G, H, O, T, U

No. of words starting from G $= 4! = 24$

No. of words starting from H $= 4! = 24$

No. of words starting from O $= 4! = 24$

No. of words starting from TG $= 3! = 6$

No. of words starting from TH $= 3! = 6$

No. of words starting from TOG $= 2! = 2$

No. of words starting from TOH $= 2! = 2$

Next \"TOUGH\" $= 1$

Rank of \"TOUGH\" $= 24 + 24 + 24 + 6 + 6 + 2 + 2 + 1 = 89$ Ans.


---

## Q73 · Continuity and Differentiability · OK · PDF page 8

Let f and g be twice differentiable functions on R such that

$f''(x) = g''(x) + 6x$

$f'(1) = 4g'(1) - 3 = 9$

$f(2) = 3g(2) = 12$.

Then which of the following is NOT true ?

- **(A)** $|f'(x) - g'(x)| \lt 6 \Rightarrow -1 \lt x \lt 1$
- **(B)** If $-1 \lt x \lt 2$, then $|f(x) - g(x)| \lt 8$ ✅
- **(C)** There exists $x_0 \in (1, 3/2)$ such that $f(x_0) = g(x_0)$
- **(D)** $g(-2) - f(-2) = 20$

**Answer:** B

> ⚠️ The printed working says h(x) = 0 has no solution and that h(x) lies in (-8, 8). In fact h is increasing with h(-1) = -10 and h(2) = 8, and h(1) = -2, h(3/2) = 15/8, so h has a root in (1, 3/2). The key (option 2) still holds, since h(-1) = -10 gives |h| ≥ 8 somewhere in (-1, 2).

**Solution:**

$f''(x) = g''(x) + 6x$

$\Rightarrow \int f''(x)\,dx = \int g''(x)\,dx + \int 6x\,dx + C$

$\Rightarrow f'(x) = g'(x) + 3x^2 + C$ \_\_\_\_(1)

$x = 1 \Rightarrow f'(1) = g'(1) + 3 + C$

$\Rightarrow 9 = 3 + 3 + C \Rightarrow C = 3$

from (1) $\int f'(x)\,dx = \int g'(x)\,dx + \int 3x^2\,dx + \int 3\,dx + K$

$\Rightarrow f(x) = g(x) + x^3 + 3x + K$

$x = 2 \Rightarrow f(2) = g(2) + 8 + 6 + K$

$\Rightarrow 12 = 4 + 8 + 6 + K$

$\Rightarrow K = -6$

$\Rightarrow f(x) = g(x) + x^3 + 3x - 6$

Let $h(x) = f(x) - g(x) = x^3 + 3x - 6$

$\Rightarrow h'(x) = f'(x) - g'(x) = 3x^2 + 3 \gt 0\ \forall\ x$

$\Rightarrow h'(x)$ is S.I. $\Rightarrow h(x) = 0$ has no solution

$\Rightarrow h(x) \in (h(-1), h(2)) \Rightarrow h(x) \in (-8, 8)$

$|f'(x) - g'(x)| \lt 6 \Rightarrow |3x^2 + 3| \lt 6 \Rightarrow 3x^2 + 3 \lt 6$

$\Rightarrow x^2 - 1 \lt 0 \Rightarrow x \in (-1, 1)$

$h(-2) = f(-2) - g(-2) = -20$


---

## Q74 · Integrals · OK · PDF page 9

The value of the integral $\int_{1}^{2}\left(\frac{t^4 + 1}{t^6 + 1}\right)dt$ is

- **(A)** $\tan^{-1}\frac{1}{2} + \frac{1}{3}\tan^{-1} 8 - \frac{\pi}{3}$
- **(B)** $\tan^{-1}\frac{1}{2} - \frac{1}{3}\tan^{-1} 8 + \frac{\pi}{3}$
- **(C)** $\tan^{-1} 2 - \frac{1}{3}\tan^{-1} 8 + \frac{\pi}{3}$
- **(D)** $\tan^{-1} 2 + \frac{1}{3}\tan^{-1} 8 - \frac{\pi}{3}$ ✅

**Answer:** D

**Solution:**

$= \int_1^2 \frac{(t^4 + 1)}{(t^6 + 1)}\frac{(t^2 + 1)}{(t^2 + 1)}\,dt$

$= \int_1^2 \frac{t^6 + t^4 + t^2 + 1}{(t^6 + 1)(t^2 + 1)}\,dt$

$= \int_1^2 \frac{t^6 + 1}{(t^6 + 1)(t^2 + 1)}\,dt + \int_1^2 \frac{t^4 + t^2}{(t^6 + 1)(t^2 + 1)}\,dt$

$= \int_1^2 \frac{1}{t^2 + 1}\,dt + \int_1^2 \frac{t^2}{t^6 + 1}\,dt,$

$I = \left[\tan^{-1} t\right]_1^2 + I_1$

$= \tan^{-1} 2 - \frac{\pi}{4} + I_1$

$I_1 = \int_1^2 \frac{t^2}{t^6 + 1}\,dt$

put $t^3 = \theta$. $3t^2\,dt = d\theta$

$t = 1$ then $\theta = 1$

$t = 2$ then $\theta = 8$

$= \frac{1}{3}\int_1^8 \frac{d\theta}{\theta^2 + 1}$

$= \frac{1}{3}\left[\tan^{-1}(\theta)\right]_1^8$

$= \frac{1}{3}\left[\tan^{-1} 8 - \frac{\pi}{4}\right]$


---

## Q75 · Differential Equations · OK · PDF page 10

Let $y = y(x)$ be the solution of the differential equation $x\log_e x\,\frac{dy}{dx} + y = x^2\log_e x\ (x \gt 1)$. If $y(2) = 2$, then $y(e)$ is equal to

- **(A)** $\frac{4 + e^2}{4}$ ✅
- **(B)** $\frac{1 + e^2}{2}$
- **(C)** $\frac{2 + e^2}{2}$
- **(D)** $\frac{1 + e^2}{4}$

**Answer:** A

**Solution:**

$x\ln x\,\frac{dy}{dx} + y = x^2\ln x$

$\frac{dy}{dx} + \frac{y}{x\ln x} = x$

I.F. $= e^{\int \frac{dx}{x\ln x}} = e^{\ln(\ln x)} = \ln x$

now solution is

$y\ln x = \int x\ln x\,dx$

$y\ln x = (\ln x)\frac{x^2}{2} - \frac{x^2}{4} + c$

$y = \frac{x^2}{2} - \frac{x^2}{4\ln x} + \frac{c}{\ln x}$

$y(2) = \frac{4}{2} - \frac{4}{4\ln 2} + \frac{c}{\ln 2}$

$2 = 2 - \frac{1}{\ln 2} + \frac{c}{\ln 2}$

$c = 1$

$y = \frac{x^2}{2} - \frac{x^2}{4\ln x} + \frac{1}{\ln x}$

$y(e) = \frac{e^2}{2} - \frac{e^2}{4} + 1$

$y(e) = \frac{e^2}{4} + 1$


---

## Q76 · Vector Algebra · OK · PDF page 10

If $\vec{a} = \hat{i} + 2\hat{k}, \vec{b} = \hat{i} + \hat{j} + \hat{k}, \vec{c} = 7\hat{i} - 3\hat{j} + 4\hat{k}, \vec{r} \times \vec{b} + \vec{b} \times \vec{c} = \vec{0}$ and $\vec{r} \cdot \vec{a} = 0$. Then $\vec{r} \cdot \vec{c}$ is equal to

- **(A)** 30
- **(B)** 36
- **(C)** 32
- **(D)** 34 ✅

**Answer:** D

**Solution:**

$\vec{r} \times \vec{b} + \vec{b} \times \vec{c} = 0$

$\Rightarrow \vec{r} \times \vec{b} - \vec{c} \times \vec{b} = 0$

$\Rightarrow (\vec{r} - \vec{c}) \times \vec{b} = 0$

$\Rightarrow \vec{r} - \vec{c} \parallel \vec{b} \Rightarrow \vec{r} - \vec{c} = \lambda\vec{b}$

$\Rightarrow \vec{r} = \vec{c} + \lambda\vec{b}$

$\because \vec{r} \cdot \vec{a} = 0 \Rightarrow \vec{a} \cdot (\vec{c} + \lambda\vec{b}) = 0$

$\Rightarrow \vec{a} \cdot \vec{c} + \lambda(\vec{a} \cdot \vec{b}) = 0$

$\lambda = -\frac{\vec{a} \cdot \vec{c}}{\vec{a} \cdot \vec{b}} = \frac{-15}{3} = -5$

$\vec{r} \cdot \vec{c} = (\vec{c} + \lambda\vec{b}) \cdot \vec{c} = |\vec{c}|^2 + \lambda(\vec{b} \cdot \vec{c})$

$= 74 - 5(8) = 34$


---

## Q77 · Conic Sections · OK · PDF page 11

If the tangent at a point P on the parabola $y^2 = 3x$ is parallel to the line $x + 2y = 1$ and the tangents at the points Q and R on the ellipse $\frac{x^2}{4} + \frac{y^2}{1} = 1$ are perpendicular to the line $x - y = 2$, then the area of the triangle PQR is :

- **(A)** $3\sqrt{5}$ ✅
- **(B)** $\frac{9}{\sqrt{5}}$
- **(C)** $\frac{3}{2}\sqrt{5}$
- **(D)** $5\sqrt{3}$

**Answer:** A

> ⚠️ The printed working writes the points of contact as (4/5, 1/5) and (-4/5, -1/5) with 5 in place of √5 (they should be (±4/√5, ±1/√5)) and its determinant line does not evaluate to 3√5 as typed. With the correct points the area is 3√5, matching the key.

**Solution:**

Slope of tangent at $P\left(\frac{\alpha^2}{3}, \alpha\right)$

$\Rightarrow \frac{dy}{dx} = \frac{3}{2y} = \frac{3}{2\alpha} = -\frac{1}{2}$

$\Rightarrow \alpha = -3 \Rightarrow P(3, -3)$

slope of tangent to ellipse $= -1$

point of contacts $= \left(\pm\frac{a^2 m}{\sqrt{a^2 m^2 + b^2}}, \mp\frac{b^2}{\sqrt{a^2 m^2 + b^2}}\right)$

$\Rightarrow \left(\pm\frac{(-4)}{\sqrt{5}}, \mp\frac{1}{\sqrt{5}}\right)$

$\Rightarrow Q\left(-\frac{4}{5}, -\frac{1}{5}\right)\ R\left(\frac{4}{5}, \frac{1}{5}\right)$

$\Delta PQR = \frac{1}{2}\begin{vmatrix} 3 & -3 & 1 \\ -\frac{4}{5} & -\frac{1}{5} & 1 \\ \frac{4}{5} & \frac{1}{5} & 1 \end{vmatrix} = \frac{1}{2}\left[-\frac{6}{5} - \frac{8}{5}(3) + 0\right]$

$= 3\sqrt{5}$


---

## Q78 · Permutations and Combinations · OK · PDF page 12

The number of 3 digit numbers, that are divisible by either 3 or 4 but not divisible by 48, is

- **(A)** 400
- **(B)** 472
- **(C)** 432 ✅
- **(D)** 507

**Answer:** C

**Solution:**

no. divisible by 3 $= 102, 105, \ldots\ldots, 999$

$= 300$

no. divisible by 4 $= 100, 104, \ldots., 996$

$= 225$

now no. divisible by 12

$= 75$

So numbers divisible by 3 or 4

$= 300 + 225 - 75 = 450$

now numbers divisible by 48 are $= 18$

So total numbers $= 450 - 18$

$= 432$


---

## Q79 · Vector Algebra · OK · PDF page 12

Let $\vec{a} = 4\hat{i} + 3\hat{j}$ and $\vec{b} = 3\hat{i} - 4\hat{j} + 5\hat{k}$. If $\vec{c}$ is a vector such that $\vec{c} \cdot (\vec{a} \times \vec{b}) + 25 = 0, \vec{c} \cdot (\hat{i} + \hat{j} + \hat{k}) = 4$, and projection of $\vec{c}$ on $\vec{a}$ is 1, then the projection of $\vec{c}$ on $\vec{b}$ equals

- **(A)** $\frac{5}{\sqrt{2}}$ ✅
- **(B)** $\frac{1}{\sqrt{2}}$
- **(C)** $\frac{1}{5}$
- **(D)** $\frac{3}{\sqrt{2}}$

**Answer:** A

**Solution:**

Let $\vec{c} = x\hat{i} + y\hat{j} + z\hat{k}$

$\therefore (x\hat{i} + y\hat{j} + z\hat{k}) \cdot (\hat{i} + \hat{j} + \hat{k}) = 4$

$\Rightarrow x + y + z = 4$ ... (1)

Projection of $\vec{c}$ on $\vec{a} = \vec{c} \cdot \hat{a} = 1$

$\Rightarrow 4x + 3y = 5$ ... (2)

$\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 4 & 3 & 0 \\ 3 & -4 & 5 \end{vmatrix} = 15\hat{i} - 20\hat{j} - 25\hat{k}$

$\vec{c} \cdot (\vec{a} \times \vec{b}) = 15x - 20y - 25z$

$\therefore \vec{c} \cdot (\vec{a} \times \vec{b}) + 25 = 0$

$\Rightarrow 3x - 4y - 5z = -5$ ... (3)

$5 \times (1) + (3) \Rightarrow 8x + y = 15$ ... (4)

$(4) - 2 \times (2) \Rightarrow -5y = 5 \Rightarrow y = -1 \Rightarrow x = 2 \Rightarrow z = 3$

$\vec{c} = 2\hat{i} - \hat{j} + 3\hat{k}$

Projection of $\vec{c}$ on $\vec{b} = \vec{c} \cdot \hat{b} = \frac{\vec{c} \cdot \vec{b}}{|\vec{b}|}$

$= \frac{6 + 4 + 15}{5\sqrt{2}} = \frac{5}{\sqrt{2}}$


---

## Q80 · Application of Integrals · OK · PDF page 13

The area of the region $A = \left\lbrace(x, y) : |\cos x - \sin x| \le y \le \sin x,\ 0 \le x \le \frac{\pi}{2}\right\rbrace$ is

- **(A)** $\sqrt{5} - 2\sqrt{2} + 1$ ✅
- **(B)** $1 - \frac{3}{\sqrt{2}} + \frac{4}{\sqrt{5}}$
- **(C)** $\frac{3}{\sqrt{5}} - \frac{3}{\sqrt{2}} + 1$
- **(D)** $\sqrt{5} + 2\sqrt{2} - 4.5$

**Answer:** A

**Solution:**

$y = \begin{cases} \cos x - \sin x & : 0 \le x \le \frac{\pi}{4} \\ \sin x - \cos x & : \frac{\pi}{4} \lt x \le \frac{\pi}{2} \end{cases}$

$y' = \begin{cases} -\sin x - \cos x & : 0 \le x \le \frac{\pi}{4} \\ \cos x + \sin x & : \frac{\pi}{4} \lt x \le \frac{\pi}{2} \end{cases}$

For pt. A

$\cos x - \sin x = \sin x$

$\tan x = \frac{1}{2}$

<img src="images/jeemain-2023-01-29-s2-mat-q80/1.png" alt="Graphs of y = |cos x - sin x| and y = sin x on [0, pi/2], meeting at the point A with x = tan^-1(1/2)">

Let $x = \tan^{-1}\frac{1}{2}$

Area $= \int_{\tan^{-1}\frac{1}{2}}^{\pi/4}(\sin x - (\cos x - \sin x))\,dx + \int_{\pi/4}^{\pi/2}(\sin x - \sin x + \cos x)\,dx$

$= (-2\cos x - \sin x)_x^{\pi/4} + (\sin x)_{\pi/4}^{\pi/2}$

$= \left(\frac{-2}{\sqrt{2}} - \frac{1}{\sqrt{2}}\right) - (-2\cos x - \sin x) + \left(1 - \frac{1}{\sqrt{2}}\right)$

$= -\sqrt{2} - \frac{1}{\sqrt{2}} + 2\cos x + \sin x + 1 - \frac{1}{\sqrt{2}} = -2\sqrt{2} + 1 + \frac{2 \times 2}{\sqrt{5}} + \frac{1}{\sqrt{5}}$

$= \sqrt{5} + 1 - 2\sqrt{2}$


---

## Q81 · Sequences and Series · OK · PDF page 14

Let $a_1 = b_1 = 1$ and $a_n = a_{n-1} + (n - 1),\ b_n = b_{n-1} + a_{n-1},\ \forall n \ge 2$. If $S = \sum_{n=1}^{10}\frac{b_n}{2^n}$ and $T = \sum_{n=1}^{8}\frac{n}{2^{n-1}}$, then $2^7(2S - T)$ is equal to .........


**Answer:** 461 (± 0)

**Solution:**

$S = \frac{b_1}{2} + \frac{b_2}{2^2} + \frac{b_3}{2^3} + \ldots\ldots\ldots + \frac{b_{10}}{2^{10}}$ $\quad$ (1)

$\frac{S}{2} = \frac{b_1}{2^2} + \frac{b_2}{2^3} + \frac{b_3}{2^4} + \ldots\ldots\ldots + \frac{b_{10}}{2^{11}}$ $\quad$ (2)

(1) $-$ (2) $\Rightarrow \frac{S}{2} = \frac{b_1}{2} + \frac{a_1}{2^2} + \frac{a_2}{2^3} + \ldots\ldots\ldots + \frac{a_9}{2^{10}} - \frac{b_{10}}{2^{11}}$

$\Rightarrow S = b_1 + \frac{a_1}{2} + \frac{a_2}{2^2} + \ldots\ldots\ldots + \frac{a_9}{2^9} - \frac{b_{10}}{2^{10}}$ $\quad$ (3)

$\Rightarrow \frac{S}{2} = \frac{b_1}{2} + \frac{a_1}{2^2} + \ldots\ldots\ldots + \frac{a_9}{2^{10}} - \frac{b_{10}}{2^{11}}$ $\quad$ (4)

(3) $-$ (4) $\Rightarrow \frac{S}{2} = \frac{b_1}{2} + \frac{a_1}{2} + \frac{1}{2^2} + \frac{2}{2^3} + \ldots\ldots\ldots + \frac{8}{2^9} - \frac{a_9}{2^{10}} - \frac{b_{10}}{2^{11}}$

$\Rightarrow \frac{S}{2} = \frac{1}{2} + \frac{1}{2} + \frac{1}{2^2}\left(\frac{1}{1} + \frac{2}{2} + \ldots + \frac{8}{2^7}\right) - \frac{a_9}{2^{10}} - \frac{b_{10}}{2^{11}}$

$\Rightarrow \frac{S}{2} = 1 + \frac{1}{4}(T) - \frac{a_9}{2^{10}} - \frac{b_{10}}{2^{11}}$

$\Rightarrow 2S = 4 + T - \frac{a_9}{2^8} - \frac{b_{10}}{2^9}$

$\Rightarrow 2S - T = 4 - \frac{a_9}{2^8} - \frac{b_{10}}{2^9}$

$\Rightarrow 2^7(2S - T) = 2^9 - \frac{37}{2} - \frac{130}{2^2}$

$= 461$


---

## Q82 · Permutations and Combinations · OK · PDF page 14

The total number of 4-digit numbers whose greatest common divisor with 54 is 2, is ................ .


**Answer:** 3000 (± 0)

**Solution:**

Four digit numbers which are divisible by 2 $\Rightarrow 1000$ to $9998 \Rightarrow 4500$

Four digit numbers divisible by 6

$\Rightarrow 1002$ to $9996 \Rightarrow 1500$

Four digit integer divisible by 2 but not divisible by 3 $\Rightarrow 4500 - 1500 = 3000$


---

## Q83 · Matrices · NEEDS_REVIEW · PDF page 15

Let A be a symmetric matrix such that $|A| = 2$ and $\begin{bmatrix} 2 & 1 \\ 3 & \frac{1}{2} \end{bmatrix}A = \begin{bmatrix} 1 & 2 \\ \alpha & \beta \end{bmatrix}$. If the sum of the diagonal elements of A is s, then $\frac{\beta s}{\alpha^2}$ is equal to


**Answer:** 5 (± 0)

> ⚠️ As printed, the question's first matrix has 1/2 in its last entry, but the printed working uses 3/2 (and only 3/2 gives the key 5; with 1/2 the same steps give alpha = 2, beta = 0 and the value 0). The question text is kept as printed. Check against NTA's official paper.

**Solution:**

$A^T = A \Rightarrow$ So $A = \begin{bmatrix} a & b \\ b & d \end{bmatrix}$

now $ad - b^2 = 2$ ..................(1)

also $BA = \begin{bmatrix} 2 & 1 \\ 3 & 3/2 \end{bmatrix}\begin{bmatrix} a & b \\ b & d \end{bmatrix}$

$\Rightarrow 2a + b = 1$ .........(2)

$3a + \frac{3b}{2} = \alpha$ ..............(3)

$3b + \frac{3d}{2} = \beta$ ............(4)

$2b + d = 2$ ...................(5)

Solving equations

$a = \frac{3}{4},\ \alpha = \frac{3}{2},\ b = -\frac{1}{2}$

$d = 3,\ \beta = 3$

So $\frac{\beta \times S}{\alpha^2} = 5$


---

## Q84 · Conic Sections · OK · PDF page 15

A triangle is formed by the tangents at the point (2, 2) on the curves $y^2 = 2x$ and $x^2 + y^2 = 4x$, and the line $x + y + 2 = 0$. If r is the radius of its circumcircle, then $r^2$ is equal to............. .


**Answer:** 10 (± 0)

**Solution:**

Tangent to parabola $= T = 0$

$\Rightarrow 2y = \frac{2(x + 2)}{2} \Rightarrow x - 2y + 2 = 0$ ... (1)

Tangent to circle $\Rightarrow T = 0$

$\Rightarrow 2x + 2y = 4\left(\frac{x + 2}{2}\right) \Rightarrow y = 2$ ... (2)

Line $x + y + 2 = 0$ $\quad$ ... (3)

<img src="images/jeemain-2023-01-29-s2-mat-q84/1.png" alt="The three lines form triangle ABC with A(-4, 2), B(2, 2), C(-2, 0); P and Q are the midpoints of AB and BC and O is the circumcentre">

$P = (-1, 2)$

Perpendicular bisector of $AB \Rightarrow x = -1$

$Q = (0, 1)$, Slope of $BC = \frac{1}{2}$

Perpendicular bisector of $BC \Rightarrow y - 1 = -2(x - 0)$

$\Rightarrow 2x + y = 1$

$\Rightarrow$ Circumcenter $\Rightarrow O(-1, 3)$

Circum radius $\Rightarrow r = OC = \sqrt{10}$ $\quad$ $r^2 = 10$


---

## Q85 · Statistics · OK · PDF page 16

Let $X = \lbrace 11, 12, 13, \ldots, 40, 41\rbrace$ and $Y = \lbrace 61, 62, 63, \ldots 90, 91\rbrace$ be the two sets of observations. If $\bar{x}$ and $\bar{y}$ are their respective means and $\sigma^2$ is the variance of all the observations in $X \cup Y$, then $\left|\bar{x} + \bar{y} - \sigma^2\right|$ is equal to .......... .


**Answer:** 603 (± 0)

> ⚠️ The printed working has (76 - 16)^2 in the between-sets term where it should be (76 - 26)^2 (the two means are 26 and 76); the value 2500/4 and the answer 603 use the correct difference.

**Solution:**

Mean of observations $1, 2, 3, \ldots. 31 = \frac{1 + 2 + \ldots. + 31}{31} = \frac{\left(\frac{31(32)}{2}\right)}{31} = 16$

$\bar{x} = 16 + 10 = 26,\quad \bar{y} = 16 + 60 = 76$

Variance of observation $1, 2, \ldots. 31$

$= \frac{1^2 + 2^2 + \ldots. 31^2}{31} - (16)^2 = \frac{\left(\frac{31(32)(63)}{6}\right)}{31} - 256 = (16)(21) - 256 = 80$

Variance of the two given sets $= 80$

$\sigma^2 = \frac{31(80) + 31(80)}{31 + 31} + \frac{31.31}{(31 + 31)^2}(76 - 26)^2$

$= 80 + \frac{2500}{4} = 705$

$\left|\bar{x} + \bar{y} - \sigma^2\right| = |76 + 26 - 705| = 603$


---

## Q86 · Application of Derivatives · OK · PDF page 16

If the equation of the normal to the curve $y = \frac{x - a}{(x + b)(x - 2)}$ at the point (1, -3) is $x - 4y = 13$, then the value of $a + b$ is equal to .......... .


**Answer:** 4 (± 0)

**Solution:**

$(1, -3)$ lies on curve

$\Rightarrow -3 = \frac{1 - a}{(1 + b)(1 - 2)} \Rightarrow 3(1 + b) = 1 - a$

$\Rightarrow a + 3b = -2$ .... (1)

$\therefore y = \frac{x - a}{x^2 + (b - 2)x - 2b}$

$\frac{dy}{dx} = \frac{\left(x^2 + (b - 2)x - 2b\right) - (x - a)(2x + b - 2)}{\left(x^2 + (b - 2)x - 2b\right)^2}$

$\therefore$ Slope of tangent at $(1, -3) = -4$

$\Rightarrow \frac{1 + b - 2 - 2b - (1 - a)(2 + b - 2)}{(1 + b - 2 - 2b)^2} = -4$

$\Rightarrow -b - 1 - b(1 + 3b + 2) = -4(-1 - b)^2$

$\Rightarrow -3b^2 - 4b - 1 = -4(1 + 2b + b^2)$

$\Rightarrow b^2 + 4b + 3 = 0 \Rightarrow b = -1$ or $-3$

$\Rightarrow a = 1$ or $7$

$\therefore b \ne -1$ for $(1, -3)$

So $a + b = 7 + (-3) = 4$


---

## Q87 · Complex Numbers and Quadratic Equations · OK · PDF page 17

Let $\alpha = 8 - 14i,\ A = \left\lbrace z \in \mathbb{C} : \frac{\alpha z - \overline{\alpha z}}{z^2 - (\bar{z})^2 - 112i} = 1\right\rbrace$ and $B = \lbrace z \in \mathbb{C} : |z + 3i| = 4\rbrace$.

The $\sum_{z \in A \cap B}(\text{Re}\,z - \text{Im}\,z)$ is equal to ............. .


**Answer:** 14 (± 0)

**Solution:**

Let $z = x + iy$

$A :\ \frac{(8 - 14i)(x + iy) - (8 + 14i)(x - iy)}{(x + iy)^2 - (x - iy)^2 - 112i} = 1$

$\Rightarrow (-28x + 16y)i = 4ixy - 112i$

$\Rightarrow -28x + 16y = 4xy - 112$

$\Rightarrow -7x + 4y = xy - 28$

$\Rightarrow 7x - 4y + xy - 28 = 0$

$\Rightarrow (x - 4)(y + 7) = 0$

$\Rightarrow x = 4$ or $y = -7$

$B :\ |z + 3i| = 4$

$\Rightarrow x^2 + (y + 3)^2 = 4^2$

For $x = 4 \Rightarrow y = -3 \Rightarrow A(4, -3)$

For $y = -7 \Rightarrow x = 0 \Rightarrow B(0, -7)$

$\sum_{z \in A \cap B}(\text{Re}\,z - \text{Im}\,z) = (4 - (-3)) + (0 - (-7))$

$= 14$


---

## Q88 · Sequences and Series · OK · PDF page 17

Let $\lbrace a_k\rbrace$ and $\lbrace b_k\rbrace$, $k \in \mathbb{N}$, be two G.P.s with common ratios $r_1$ and $r_2$ respectively such that $a_1 = b_1 = 4$ and $r_1 \lt r_2$. Let $c_k = a_k + b_k,\ k \in \mathbb{N}$. If $c_2 = 5$ and $c_3 = \frac{13}{4}$ then $\sum_{k=1}^{\infty}c_k - (12a_6 + 8b_4)$ is equal to


**Answer:** 9 (± 0)

**Solution:**

$a = b = 4$

$c_2 = a_2 + b_2 = 5$

$\Rightarrow ar_1 + br_2 = 5$

$\Rightarrow 4r_1 + 4r_2 = 5 \Rightarrow r_1 + r_2 = \frac{5}{4}$

$c_3 = a_3 + b_3 = \frac{13}{4} \Rightarrow ar_1^2 + br_2^2 = \frac{13}{4}$

$\Rightarrow 4r_1^2 + 4r_2^2 = \frac{13}{4}$

$\Rightarrow 4\left(\frac{5}{4} - r_2\right)^2 + 4r_2^2 = \frac{13}{4}$

$\Rightarrow 16\left(\frac{25}{16} - \frac{5}{2}r_2 + r_2^2\right) + 16r_2^2 = 13$

$\Rightarrow 25 - 40r_2 + 16r_2^2 + 16r_2^2 - 13 = 0$

$\Rightarrow 32r_2^2 - 40r_2 + 12 = 0$

$\Rightarrow 8r_2^2 - 10r_2 + 3 = 0$

$\Rightarrow (4r_2 - 3)(2r_2 - 1) = 0$

$\Rightarrow r_2 = \frac{3}{4}$ or $\frac{1}{2}$

$r_1 = \frac{1}{2}$ or $\frac{3}{4}$

$r_1 \lt r_2 \Rightarrow r_1 = \frac{1}{2},\ r_2 = \frac{3}{4}$

$\sum_{k=1}^{\infty}c_k = \sum a_k + \sum b_k = \frac{a}{1 - r_1} + \frac{b}{1 - r_2} = \frac{4}{1 - \frac{1}{2}} + \frac{4}{1 - \frac{3}{4}}$

$= 8 + 16 = 24$

$\sum_{k=1}^{\infty}c_k - 12a_6 - 8b_4 = 24 - 12\left(4\left(\frac{1}{2}\right)^5\right) - 8.4.\left(\frac{3}{4}\right)^3$

$= 24 - \frac{3}{2} - \frac{27}{2} = 9$


---

## Q89 · Conic Sections · OK · PDF page 18

A circle with centre (2, 3) and radius 4 intersects the line $x + y = 3$ at the points P and Q. If the tangents at P and Q intersect at the point $S(\alpha, \beta)$, then $4\alpha - 7\beta$ is equal to


**Answer:** 11 (± 0)

> ⚠️ The printed working writes the last ratio as (2α - 3β - 3)/(-3), whereas the chord of contact gives (-2α - 3β - 3)/(-3) = (2α + 3β + 3)/3; the next printed line uses the correct form.

**Solution:**

Circle $(x - 2)^2 + (y - 3)^2 = 4^2$

$\Rightarrow x^2 + y^2 - 4x - 6y - 3 = 0$

Equation of PQ

$\Rightarrow x + y - 3 = 0$ ....(1)

<img src="images/jeemain-2023-01-29-s2-mat-q89/1.png" alt="Circle with the tangents from the external point S touching it at P and Q; PQ is the chord of contact">

$\because PQ$ is also the chord of contact w.r.t. S

Equation of chord of contact $\Rightarrow T = 0$

$\Rightarrow x\alpha + y\beta - 4\left(\frac{x + \alpha}{2}\right) - 6\left(\frac{y + \beta}{2}\right) - 3 = 0$

$\Rightarrow (\alpha - 2)x + (\beta - 3)y - 2\alpha - 3\beta - 3 = 0$ .....(2)

Comparing (1) and (2)

$\Rightarrow \frac{\alpha - 2}{1} = \frac{\beta - 3}{1} = \frac{2\alpha - 3\beta - 3}{-3}$

$\Rightarrow \alpha - 2 = \beta - 3 \Rightarrow \beta = \alpha + 1$

and $\alpha - 2 = \frac{2\alpha + 3\beta + 3}{3}$

$\Rightarrow 3\alpha - 6 = 2\alpha + 3(\alpha + 1) + 3$

$\Rightarrow \alpha = -6 \Rightarrow \beta = -5$

$4\alpha - 7\beta = -24 + 35 = 11$


---

## Q90 · Complex Numbers and Quadratic Equations · OK · PDF page 19

Let $\alpha_1, \alpha_2, \ldots\ldots\ldots\ \alpha_7$ be the roots of the equation $x^7 + 3x^5 - 13x^3 - 15x = 0$ and $|\alpha_1| \ge |\alpha_2| \ge \ldots\ldots \ge |\alpha_7|$. Then $\alpha_1\alpha_2 - \alpha_3\alpha_4 + \alpha_5\alpha_6$ is equal to.............. .


**Answer:** 9 (± 0)

**Solution:**

$x^7 + 3x^5 - 13x^3 - 15x = 0$

$\Rightarrow x = 0,\ x^6 + 3x^4 - 13x^2 - 15 = 0$

Let $x^2 = t$

Equation $\quad t^3 + 3t^2 - 13t - 15 = 0$

$\Rightarrow (t - 3)(t^2 + 6t + 5) = 0$

$\Rightarrow t = 3,\ t^2 + 6t + 5 = 0$

$\Rightarrow t = -1, -5$

$x^2 = 3 \Rightarrow x = \sqrt{3}, -\sqrt{3}$

$x^2 = -1 \Rightarrow x = i, -i$

$x^2 = -5 \Rightarrow x = -\sqrt{5}i, \sqrt{5}i$

$\alpha_1\alpha_2 - \alpha_3\alpha_4 + \alpha_5\alpha_6$

$= (\sqrt{5}i)(-\sqrt{5}i) - (\sqrt{3})(-\sqrt{3}) + (i)(-i)$

$= 5 + 3 + 1 = 9$
