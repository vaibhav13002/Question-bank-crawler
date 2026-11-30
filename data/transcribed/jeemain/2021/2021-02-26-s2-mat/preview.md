# 26 Feb 2021 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-02-26-s2/resonance_Mathematics.pdf`


---

## Q1 · Three Dimensional Geometry · OK · PDF page 2

If the mirror image of the point $(1, 3, 5)$ with respect to the plane $4x - 5y + 2z = 8$ is $(\alpha, \beta, \gamma)$, then $5(\alpha + \beta + \gamma)$ equals :

- **(A)** 39
- **(B)** 43
- **(C)** 47 ✅
- **(D)** 41

**Answer:** C

**Solution:**

$\frac{x - 1}{4} = \frac{y - 3}{-5} = \frac{z - 5}{2} = -2\left(\frac{4 - 15 + 10 - 8}{45}\right)$

$\frac{x - 1}{4} = \frac{y - 3}{-5} = \frac{z - 5}{2} = -2 \times \frac{-9}{45} = \frac{2}{5}$

$x = \frac{8}{5} + 1 = \frac{13}{5}$

$y = \frac{-5 \times 2}{5} + 3 = 1$

$z = \frac{4}{5} + 5 = \frac{29}{5}$

$\Rightarrow 5\left(\frac{13}{5} + 1 + \frac{29}{5}\right) \Rightarrow 47$ Ans.


---

## Q2 · Probability · OK · PDF page 2

A seven digit number is formed using digits 3, 3, 4, 4, 4, 5, 5. The probability that the number so formed is divisible by 2, is

- **(A)** $\frac{3}{7}$ ✅
- **(B)** $\frac{4}{7}$
- **(C)** $\frac{6}{7}$
- **(D)** $\frac{1}{7}$

**Answer:** A

> ⚠️ The working prints the denominator as 3!\,2!\,2! for the favourable count (it should be 2!\,2!\,2!, which gives 90); the answer (1) is unaffected.

**Solution:**

Favourable outcomes : the last digit is 4, i.e. $\_\ \_\ \_\ \_\ \_\ \_\ 4$

No. of favourable number $= \frac{6!}{3!\,2!\,2!} = 90$

Total number $= \frac{7!}{3!\,2!\,2!} = 210$

$P(E) = \frac{90}{210} = \frac{3}{7}$ Ans.


---

## Q3 · Sets · OK · PDF page 3

Let $F_1(A, B, C) = (A \wedge \sim B) \vee [\sim C \wedge (A \vee B)] \vee \sim A$ and $F_2(A, B) = (A \vee B) \vee (B \to \sim A)$ be two logical expression. Then :

- **(A)** $F_1$ is a tautology but $F_2$ is not a tautology
- **(B)** both $F_1$ and $F_2$ are not tautologies
- **(C)** $F_1$ and $F_2$ both are tautologies
- **(D)** $F_1$ is not a tautology but $F_2$ is a tautology ✅

**Answer:** D

> ⚠️ The printed working has typing slips in the logical steps (for example the last lines of F1 and F2 are written loosely); the answer (4) is as printed and is correct.

**Solution:**

$F_1 = (A \wedge \sim B) \vee [\sim C \wedge (A \vee B)] \vee \sim A$

$F_2 = (A \vee B) \vee (B \to \sim A)$

$F_1 : \{(A \wedge \sim B) \vee \sim A\} \vee [(A \vee B) \wedge \sim C]$

$\equiv \{(A \vee \sim A) \wedge (\sim B \vee \sim A)\} \vee [(A \vee B) \wedge \sim C]$

$\equiv \{t \wedge (\sim A \vee \sim B)\} \vee [(A \vee B) \wedge \sim C]$

$\equiv (\sim A \vee \sim B) \vee [(A \vee B) \wedge \sim C]$

$\equiv [(\sim A \vee \sim B) \vee (A \vee B)] \wedge [(\sim A \vee \sim B) \vee \sim C]$

$\equiv \underbrace{[(\sim A \vee \sim B) \vee (A \vee B)]}_{t} \wedge [(\sim A \vee \sim B) \vee \sim C]$

$\equiv (\sim A \vee \sim B \vee \sim C) \ne t$ (tautology)

$F_2 = (A \vee B) \vee (B \to \sim A)$

$\equiv (A \vee B) \vee (\sim B \vee \sim A)$

$\equiv ((A \vee B) \vee (\sim B)) \vee ((A \vee B) \vee \sim A)$

$\equiv ((A \vee \sim B) \vee (B \vee \sim B))$

$\equiv ((A \vee \sim B) \vee t) \equiv t$

$\Rightarrow F_2$ is a tautology


---

## Q4 · Vector Algebra · OK · PDF page 3

If vectors $\vec{a}_1 = x\hat{i} - \hat{j} + \hat{k}$ and $\vec{a}_2 = \hat{i} + y\hat{j} + z\hat{k}$ are collinear, then a possible unit vector parallel to the vector $x\hat{i} + y\hat{j} + z\hat{k}$ is

- **(A)** $\frac{1}{\sqrt{2}}(-\hat{j} + \hat{k})$
- **(B)** $\frac{1}{\sqrt{3}}(\hat{i} + \hat{j} - \hat{k})$
- **(C)** $\frac{1}{\sqrt{2}}(\hat{i} - \hat{j})$
- **(D)** $\frac{1}{\sqrt{3}}(\hat{i} - \hat{j} + \hat{k})$ ✅

**Answer:** D

**Solution:**

$\hat{i} + y\hat{j} + z\hat{k}$ and $x\hat{i} - \hat{j} + \hat{k}$ parallel

so, $\frac{1}{x} = \frac{y}{-1} = \frac{z}{1}$

so, $y = -\frac{1}{x}$ and $z = \frac{1}{x}$

so, $x\hat{i} - \frac{1}{x}\hat{j} + \frac{1}{x}\hat{k}$

Put $x = 1$, we get $\hat{i} - \hat{j} + \hat{k}$

We get, unit vector parallel to $\hat{i} - \hat{j} + \hat{k}$ is $= \frac{1}{\sqrt{3}}(\hat{i} - \hat{j} + \hat{k})$


---

## Q5 · Relations and Functions · OK · PDF page 4

Let $f(x) = \sin^{-1}x$ and $g(x) = \frac{x^2 - x - 2}{2x^2 - x - 6}$. If $g(2) = \lim_{x \to 2} g(x)$, then the domain of the function $f \circ g$ is

- **(A)** $(-\infty, -2] \cup \left[-\frac{4}{3}, \infty\right)$ ✅
- **(B)** $(-\infty, -1] \cup [2, \infty]$
- **(C)** $(-\infty, -2] \cup [-1, \infty)$
- **(D)** $(-\infty, -2] \cup \left[-\frac{3}{2}, \infty\right]$

**Answer:** A

> ⚠️ The printed working excludes x = 2, but the question defines g(2) as the limit, so 2 belongs to the domain; the printed answer (1) is kept.

**Solution:**

$g(x) = \frac{x^2 - x - 2}{2x^2 - x - 6} = \frac{(x - 2)(x + 1)}{(x - 2)(2x + 3)} = \frac{x + 1}{2x + 3}$ where $x \ne 2,\ \frac{-3}{2}$

then $f \circ g(x) = \sin^{-1}(g(x))$

$-1 \le g(x) \le 1$

$-1 \le \frac{x + 1}{2x + 3} \le 1$

$0 \le \frac{2x + 3 + x + 1}{2x + 3}$ $\qquad$ and $\qquad \frac{x + 1 - 2x - 3}{2x + 3} \le 0$

$0 \le \frac{3x + 4}{2x + 3}$ $\qquad\qquad\qquad\$ $\frac{x + 2}{2x + 3} \ge 0$

$x \in \left(-\infty, \frac{-3}{2}\right) \cup \left[\frac{-4}{3}, \infty\right)$ $\qquad$ $x \in (-\infty, -2] \cup \left(\frac{-3}{2}, \infty\right) - \{2\}$

So, $x \in (-\infty, -2] \cup \left[-\frac{4}{3}, \infty\right) - \{2\}$


---

## Q6 · Limits and Derivatives · OK · PDF page 5

Let $f(x)$ be a differentiable function at $x = a$ with $f'(a) = 2$ and $f(a) = 4$. Then $\lim_{x \to a} \frac{xf(a) - af(x)}{x - a}$ equals

- **(A)** $4 - 2a$ ✅
- **(B)** $2a - 4$
- **(C)** $a + 4$
- **(D)** $2a + 4$

**Answer:** A

**Solution:**

$\lim_{x \to a} \frac{x f(a) - a f(x)}{x - a}$

$\lim_{x \to a} \frac{f(a) - a f'(x)}{1}$ (by L-H rule)

$= 4 - 2a$


---

## Q7 · Differential Equations · OK · PDF page 5

Let slope of the tangent line to a curve at any point $P(x, y)$ be given by $\frac{xy^2 + y}{x}$. If the curve intersects the line $x + 2y = 4$ at $x = -2$, then the value of y, for which the point $(3, y)$ lies on the curve is

- **(A)** $\frac{18}{35}$
- **(B)** $-\frac{18}{19}$ ✅
- **(C)** $-\frac{18}{11}$
- **(D)** $-\frac{4}{3}$

**Answer:** B

**Solution:**

$\frac{dy}{dx} = \frac{x \cdot y^2 + y}{x}$

$x\,dy = (xy^2)\,dx + y\,dx$

$-\frac{(y\,dx - x\,dy)}{y^2} = x\,dx$

$-d\left(\frac{x}{y}\right) = x\,dx$

$-\int d\left(\frac{x}{y}\right) = \int x\,dx$

$-\frac{x}{y} = \frac{x^2}{2} + c$

intersecting point $(-2, 3)$

$\frac{2}{3} = 2 + c$

$c = -\frac{4}{3}$

$-\frac{x}{y} = \frac{x^2}{2} - \frac{4}{3}$

$-\frac{3}{y} = \frac{9}{2} - \frac{4}{3} \Rightarrow \frac{27 - 8}{6} = \frac{19}{6}$

$y = \frac{-18}{19}$


---

## Q8 · Permutations and Combinations · OK · PDF page 6

A natural number has prime factorization given by $n = 2^x 3^y 5^z$, where y and z are such that $y + z = 5$ and $y^{-1} + z^{-1} = \frac{5}{6}$, $y \gt z$. Then the number of odd divisor of n, including 1, is

- **(A)** 11
- **(B)** 12 ✅
- **(C)** 6x
- **(D)** 6

**Answer:** B

> ⚠️ Option (3) is printed as '6x' in the source; kept as printed.

**Solution:**

$y + z = 5$ $\qquad$ ....(1)

$\frac{1}{y} + \frac{1}{z} = \frac{5}{6}$

$\Rightarrow \frac{y + z}{yz} = \frac{5}{6}$

$\Rightarrow \frac{5}{yz} = \frac{5}{6}$

$\Rightarrow yz = 6$ ............(ii)

Solving (i) & (ii) we get $y = 3, z = 2$ or $y = 2$ & $z = 3$

But $y \gt z \Rightarrow y = 3$ and $z = 2$

hence $n = 2^x \cdot 3^3 \cdot 5^2$

$(2^0)(3^0 + 3^1 + 3^2 + 3^3)(5^0 + 5^1 + 5^2)$

Total odd divisor $= 1 \times 4 \times 3 = 12$


---

## Q9 · Three Dimensional Geometry · OK · PDF page 6

Let L be a line obtained from the intersection of two planes $x + 2y + z = 6$ and $y + 2z = 4$. If point $P(\alpha, \beta, \gamma)$ is the foot of perpendicular from $(3, 2, 1)$ on L, then the value of $21(\alpha + \beta + \gamma)$ equals

- **(A)** 136
- **(B)** 102 ✅
- **(C)** 68
- **(D)** 142

**Answer:** B

**Solution:**

$\frac{y - 4}{-2} = z$

$x + 8 - 3z = 6$

$L = \frac{x + 2}{3} = \frac{y - 4}{-2} = \frac{z - 0}{1} = \lambda$

Direction ratio is $3, -2, 1$

Let $F = (3, 2, 1)$, and P on L be $(3\lambda - 2,\ -2\lambda + 4,\ \lambda)$; $\vec{FP}$ is perpendicular to L, whose direction ratios are $3, -2, 1$.

$\vec{FP} = (3\lambda - 5)\hat{i} + (-2\lambda + 2)\hat{j} + (\lambda - 1)\hat{k}$

$\vec{FP} \cdot \vec{L} = 0$

$9\lambda - 15 + 4\lambda - 4 + \lambda - 1 = 0$

$\lambda = \frac{10}{7}$

Point $(\alpha, \beta, \gamma)$ is $\left(\frac{16}{7}, \frac{8}{7}, \frac{10}{7}\right)$

$21\left(\frac{16}{7} + \frac{8}{7} + \frac{10}{7}\right) = 102$


---

## Q10 · Determinants · OK · PDF page 7

Consider the following system of the equations

$x + 2y - 3z = a$

$2x + 6y - 11z = b$

$x - 2y + 7z = c$,

where a, b and c are real constants. Then the system of equations

- **(A)** has no solution for all a, b and c
- **(B)** has infinite number of solutions when $5a = 2b + c$ ✅
- **(C)** has a unique solution when $5a = 2b + c$
- **(D)** has a unique solution for all a, b and c

**Answer:** B

**Solution:**

$\Delta = \begin{vmatrix} 1 & 2 & -3 \\ 2 & 6 & -11 \\ 1 & -2 & 7 \end{vmatrix}$

$= 20 - 2(25) - 3(-10)$

$\Delta = 20 - 50 + 30 = 0$

$\Delta_1 = \begin{vmatrix} a & 2 & -3 \\ b & 6 & -11 \\ c & -2 & 7 \end{vmatrix}$

$= 20a - 2(7b + 11c) - 3(-2b - 6c)$

$\Delta_1 = 4(5a - 2b - c)$

$\Delta_2 = \begin{vmatrix} 1 & a & -3 \\ 2 & b & -11 \\ 1 & c & 7 \end{vmatrix}$

$= 7b + 11c - 25a - 3(2c - b)$

$= -5(5a - 2b - c)$

$\Delta_3 = \begin{vmatrix} 1 & 2 & a \\ 2 & 6 & b \\ 1 & -2 & c \end{vmatrix}$

$= 6c + 2b - 2(2c - b) - 10a$

$= -2(5a - 2b - c)$

For infinite solution

$\Delta = \Delta_1 = \Delta_2 = \Delta_3 = 0$

$5a = 2b + c$


---

## Q11 · Sequences and Series · OK · PDF page 8

If $0 \lt a, b \lt 1$, and $\tan^{-1}a + \tan^{-1}b = \frac{\pi}{4}$, then the value of

$(a + b) - \left(\frac{a^2 + b^2}{2}\right) + \left(\frac{a^3 + b^3}{3}\right) - \left(\frac{a^4 + b^4}{4}\right) + \ldots$ is

- **(A)** $\log_e\left(\frac{e}{2}\right)$
- **(B)** $\log_e 2$ ✅
- **(C)** $e^2 - 1$
- **(D)** $e$

**Answer:** B

**Solution:**

$\left(a - \frac{a^2}{2} + \frac{a^3}{3} - \frac{a^4}{4} \ldots\right) + \left(b - \frac{b^2}{2} + \frac{b^3}{3} - \frac{b^4}{4} \ldots\right)$

$= \ln(1 + a) + \ln(1 + b)$ $\qquad$ $\because\ \ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \ldots$

$= \ln((1 + a)(1 + b))$

$= \ln(1 + a + b + ab)$ .......... (i)

given $\tan^{-1}a + \tan^{-1}b = \frac{\pi}{4}$

$\tan^{-1}\left(\frac{a + b}{1 - ab}\right) = \frac{\pi}{4}$

$\frac{a + b}{1 - ab} = 1$

$a + b + ab + 1 = 2$ ........(ii)

So value of expression is $\ln 2$


---

## Q12 · Continuity and Differentiability · OK · PDF page 9

Let $f : R \to R$ be defined as

$f(x) = \begin{cases} 2\sin\left(-\frac{\pi x}{2}\right) & \text{if } x \lt -1 \\ |ax^2 + x + b|, & \text{if } -1 \le x \le 1 \\ \sin(\pi x), & \text{if } x \gt 1 \end{cases}$

If $f(x)$ is continuous on R, then $a + b$ equals :

- **(A)** $-1$ ✅
- **(B)** 1
- **(C)** 3
- **(D)** $-3$

**Answer:** A

**Solution:**

$\lim_{x \to -1^+} f(x) = \lim_{x \to -1^-} f(x)$

$|a - 1 + b| = 2$

$a + b = -1$ and $+3$ $\qquad$ ......(1)

$\lim_{x \to 1^+} f(x) = \lim_{x \to 1^-} f(x)$

$\Rightarrow 0 = |a + b + 1|$

$\Rightarrow a + b = -1$ $\qquad$ ......(2)

from (1) and (2)

$a + b = -1$


---

## Q13 · Conic Sections · OK · PDF page 9

If the locus of the mid-point of the line segment from the point $(3, 2)$ to a point on the circle, $x^2 + y^2 = 1$ is a circle of radius r, then r is equal to :

- **(A)** $\frac{1}{4}$
- **(B)** 1
- **(C)** $\frac{1}{3}$
- **(D)** $\frac{1}{2}$ ✅

**Answer:** D

**Solution:**

Let $P(\cos\theta, \sin\theta)$ be a point on circle $x^2 + y^2 = 1$

$2h = 3 + \cos\theta$

$2k = 2 + \sin\theta$

$(2h - 3)^2 + (2k - 2)^2 = 1$

$4\left(h - \frac{3}{2}\right)^2 + 4(k - 1)^2 = 1$

$\Rightarrow \left(h - \frac{3}{2}\right)^2 + (k - 1)^2 = \frac{1}{4}$

$\therefore$ Radius $(r) = \frac{1}{2}$


---

## Q14 · Application of Derivatives · OK · PDF page 10

The triangle of maximum area that can be inscribed in a given circle of radius 'r' is :

- **(A)** A right angle triangle having two of its sides of length $2r$ and $r$.
- **(B)** An isosceles triangle with base equal to $2r$
- **(C)** An equilateral triangle having each of its side of length $\sqrt{3}r$ ✅
- **(D)** An equilateral triangle of height $\frac{2r}{3}$.

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-02-26-s2-mat-q14/1.png" alt="Equilateral triangle ABC inscribed in a circle with centre O and radius r; M is the foot of the perpendicular from O to BC, and the angle BOM is 60 degrees">

maximum area of triangle in a given curve will be equilateral triangle

$BM = r\sin(60^\circ) = r\frac{\sqrt{3}}{2}$

$2BM = \sqrt{3}r \Rightarrow BC = \sqrt{3}r$

$OM = r\cos 60^\circ = \frac{r}{2}$

$AM = \frac{3r}{2}$

$\sin 60^\circ = \frac{\frac{3r}{2}}{AB}$

$\Rightarrow AB = \sqrt{3}r$


---

## Q15 · Sequences and Series · OK · PDF page 11

The sum of the series $\sum_{n=1}^{\infty} \frac{n^2 + 6n + 10}{(2n + 1)!}$ is equal to :

- **(A)** $-\frac{41}{8}e + \frac{19}{8}e^{-1} - 10$
- **(B)** $\frac{41}{8}e + \frac{19}{8}e^{-1} - 10$
- **(C)** $\frac{41}{8}e - \frac{19}{8}e^{-1} - 10$ ✅
- **(D)** $\frac{41}{8}e + \frac{19}{8}e^{-1} + 10$

**Answer:** C

**Solution:**

Put $2n + 1 = p$ where $p = 3, 5, 7, \ldots$

$\Rightarrow n = \frac{p - 1}{2}$

$\frac{n^2 + 6n + 10}{(2n + 1)!} = \frac{\left(\frac{p - 1}{2}\right)^2 + 3p - 3 + 10}{p!} = \frac{p^2 + 10p + 29}{4(p!)}$

Now, $\sum_{p = 3, 5, 7, \ldots} \frac{p(p - 1) + 11p + 29}{4(p!)} = \frac{1}{4}\sum_{p = 3, 5, 7, \ldots}\left(\frac{1}{(p - 2)!} + \frac{11}{(p - 1)!} + \frac{29}{p!}\right)$

$= \frac{1}{4}\{\left(\frac{1}{1!} + \frac{1}{3!} + \frac{1}{5!} + \ldots\right) + 11\left(\frac{1}{2!} + \frac{1}{4!} + \frac{1}{6!} + \ldots\right) + 29\left(\frac{1}{3!} + \frac{1}{5!} + \frac{1}{7!} + \ldots\right)\}$

$= \frac{1}{4}\{\left(\frac{e - \frac{1}{e}}{2}\right) + 11\left(\frac{e + \frac{1}{e}}{2} - 2\right) + 29\left(\frac{e - \frac{1}{e}}{2} - 2\right)\}$

$= \frac{1}{8}\{e - \frac{1}{e} + 11e + \frac{11}{e} - 22 + 29e - \frac{29}{e} - 58\}$

$= \frac{1}{8}\{41e - \frac{19}{e} - 80\}$


---

## Q16 · Application of Integrals · OK · PDF page 11

Let $A_1$ be the area of the region bounded by the curves $y = \sin x$, $y = \cos x$ and y-axis in the first quadrant. Also, let $A_2$ be the area of the region bounded by the curves $y = \sin x$, $y = \cos x$, x-axis and $x = \frac{\pi}{2}$ in the first quadrant. Then,

- **(A)** $A_1 : A_2 = 1 : 2$ and $A_1 + A_2 = 1$
- **(B)** $A_1 = A_2$ and $A_1 + A_2 = \sqrt{2}$
- **(C)** $A_1 : A_2 = 1 : \sqrt{2}$ and $A_1 + A_2 = 1$ ✅
- **(D)** $2A_1 = A_2$ and $A_1 + A_2 = 1 + \sqrt{2}$

**Answer:** C

**Solution:**

$A_1$

<img src="images/jeemain-2021-02-26-s2-mat-q16/1.png" alt="Graph of y = sin x and y = cos x for x from 0 to pi/2, meeting at x = pi/4; the region between the two curves and the y-axis, from x = 0 to pi/4, is shaded">

$A_1 = \int_0^{\pi/4} (\cos x - \sin x)\,dx$

$\Rightarrow [\sin x + \cos x]_0^{\pi/4}$

$\Rightarrow \left(\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}\right) - 1$

$\Rightarrow \sqrt{2} - 1$

$A_2$

<img src="images/jeemain-2021-02-26-s2-mat-q16/2.png" alt="Graph of y = sin x and y = cos x for x from 0 to pi/2, meeting at x = pi/4; the region under the lower of the two curves, from x = 0 to pi/2, is shaded">

$A_2 = \int_0^{\pi/4} \sin x\,dx + \int_{\pi/4}^{\pi/2} \cos x\,dx$

$A_2 = [-\cos x]_0^{\pi/4} + [\sin x]_{\pi/4}^{\pi/2}$

$A_2 = -\left[\frac{1}{\sqrt{2}} - 1\right] + \left[1 - \frac{1}{\sqrt{2}}\right]$

$A_2 = 2 - \sqrt{2}$

$\frac{A_1}{A_2} = \frac{\sqrt{2} - 1}{2 - \sqrt{2}} = \frac{\sqrt{2} - 1}{\sqrt{2}(\sqrt{2} - 1)}$

$\Rightarrow = \frac{1}{\sqrt{2}}$

$A_1 + A_2 = \sqrt{2} - 1 + 2 - \sqrt{2} = 1$


---

## Q17 · Integrals · OK · PDF page 13

For $x \gt 0$, if $f(x) = \int_1^x \frac{\log_e t}{(1 + t)}\,dt$, then $f(e) + f\left(\frac{1}{e}\right)$ is equal to :

- **(A)** 0
- **(B)** $-1$
- **(C)** 1
- **(D)** $\frac{1}{2}$ ✅

**Answer:** D

**Solution:**

$f(x) = \int_1^x \frac{\log_e t}{(1 + t)}\,dt$ $\qquad$ ........(1)

$f\left(\frac{1}{x}\right) = \int_1^{1/x} \frac{\ln t}{t + 1}\,dt$

Let $t = \frac{1}{z} \Rightarrow dt = \frac{-1}{z^2}dz$

$= \int_1^x \frac{-\ln z}{(1 + z)} z\left(\frac{-1}{z^2}\right)dz$

$= \int_1^x \frac{\ln z}{z(z + 1)}\,dz$ $\qquad$ ..........(2)

From 1 & 2

$f(x) + f\left(\frac{1}{x}\right) = \int_1^x \frac{\ln x}{x + 1}\left(\frac{1}{x} + 1\right)dx$

$f(e) + f\left(\frac{1}{e}\right) = \int_1^e \frac{\ln x}{x}\,dx = \left(\frac{\ln^2 x}{2}\right)_1^e$

$= \frac{\ln^2 e}{2} = \frac{1}{2}$


---

## Q18 · Straight Lines · OK · PDF page 13

Let $A(1, 4)$ and $B(1, -5)$ be two points. Let P be a point on the circle $(x - 1)^2 + (y - 1)^2 = 1$ such that $(PA)^2 + (PB)^2$ have maximum value, then the points, P, A and B lie on :

- **(A)** a hyperbola
- **(B)** a straight line ✅
- **(C)** a parabola
- **(D)** an ellipse

**Answer:** B

**Solution:**

Let point $P(x, y)$

$PA^2 + PB^2 = (x - 1)^2 + (y - 4)^2 + (x - 1)^2 + (y + 5)^2$

$= 2(x - 1)^2 + (y - 4)^2 + (y + 5)^2$

$= 2 - 2(y - 1)^2 + (y - 4)^2 + (y + 5)^2$

$= 2 - 2y^2 + 4y - 2 + 2y^2 + 2y + 41$

$PA^2 + PB^2 = 6y + 41$

By equation of circle $-1 \le y - 1 \le 1$

$0 \le y \le 2$

$PA^2 + PB^2$ is maximum when $y = 2$

$\therefore x = 1$

So point $P(1, 2)$

So point P, A, B lies on a line $x = 1$.


---

## Q19 · Differential Equations · OK · PDF page 14

Let $f(x) = \int_0^x e^t f(t)\,dt + e^x$ be a differentiable for all $x \in R$. The $f(x)$ equals.

- **(A)** $2e^{e^x} - 1$
- **(B)** $e^{e^x} - 1$
- **(C)** $e^{(e^x - 1)}$
- **(D)** $2e^{(e^x - 1)} - 1$ ✅

**Answer:** D

**Solution:**

$f(x) = \int_0^x e^t f(t)\,dt + e^x$ $\qquad$ ....(1)

$f'(x) = e^x f(x) + e^x$

$f'(x) = (f(x) + 1)e^x$

$\frac{f'(x)}{f(x) + 1} = e^x$

$\int \frac{f'(x)}{f(x) + 1}\,dx = \int e^x\,dx$

$\ln(f(x) + 1) = e^x + c$ $\qquad$ ....(2)

when $x = 0$ then $f(x) = 1$

$\therefore \ln(1 + 1) = 1 + c$

$c = \ln 2 - 1$

$\ln(f(x) + 1) = e^x + \ln 2 - 1$

$f(x) + 1 = e^{e^x + \ln 2 - 1}$

$f(x) = e^{e^x + \ln 2 - 1} - 1$

$= 2e^{e^x - 1} - 1$


---

## Q20 · Relations and Functions · OK · PDF page 14

Let $A = \{1, 2, 3, \ldots, 10\}$ and $f : A \to A$ be defined as

$f(k) = \begin{cases} k + 1 & \text{if } k \text{ is odd} \\ k & \text{if } k \text{ is even} \end{cases}$

Then the number of possible functions $g : A \to A$ such that $g \circ f = f$ is :

- **(A)** $10^5$ ✅
- **(B)** $5!$
- **(C)** $5^5$
- **(D)** ${}^{10}C_5$

**Answer:** A

**Solution:**

Clearly $f(1) = f(2) = 2$

$f(3) = f(4) = 4$

$f(5) = f(6) = 6$

$f(7) = f(8) = 8$

$f(9) = f(10) = 10$

So we want $g(2) = 2$ & $g(4) = 4$

And $g(6) = 6$ and $g(8) = 8$

And $g(10) = 10$

But 5 elements in A can be mapped to any 10

So $10 \times 10 \times 10 \times 10 \times 10 = 10^5$


---

## Q21 · Complex Numbers and Quadratic Equations · OK · PDF page 15

Let $\alpha$ and $\beta$ be two real numbers such that $\alpha + \beta = 1$ and $\alpha\beta = -1$. Let $P_n = (\alpha)^n + (\beta)^n$, $P_{n-1} = 11$ and $P_{n+1} = 29$ for some integer $n \ge 1$. Then, the value of $P_n^2$ is \_\_\_\_\_\_\_\_.


**Answer:** 324 (± 0)

**Solution:**

$x^2 - x - 1 = 0$ with roots $\alpha, \beta$

$\alpha + \beta = 1$

$\alpha\beta = -1$

$\alpha^2 - \alpha - 1 = 0$ ......$\times\ \alpha^{n-1}$

$\beta^2 - \beta - 1 = 0$ ......$\times\ \beta^{n-1}$

$\alpha^{n+1} - \alpha^n - \alpha^{n-1} = 0$ .........(i)

$\beta^{n+1} - \beta^n - \beta^{n-1} = 0$ .........(ii)

(i) + (ii)

$P_{n+1} - P_n - P_{n-1} = 0$

$P_n = 29 - 11 = 18$

$P_n^2 = 324$


---

## Q22 · Differential Equations · OK · PDF page 15

Let the normals at all the points on a given curve pass through a fixed point $(a, b)$. If the curve passes through $(3, -3)$ and $(4, -2\sqrt{2})$, and given that $a - 2\sqrt{2}\,b = 3$, then $(a^2 + b^2 + ab)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 9 (± 0)

**Solution:**

Given that $a - 2\sqrt{2}\,b = 3$ .........(a)

$y - b = \frac{-1}{(dy/dx)}(x - a)$

$dy\,(y - b) = (a - x)\,dx$ (integrate both side)

$\frac{y^2}{2} - by = ax - \frac{x^2}{2} + c$

Passes through $(3, -3)$

$\frac{9}{2} + \frac{9}{2} - 3a + 3b = c$ .......(1) $\Rightarrow 9 - 3a + 3b = c$

passes through $(4, -2\sqrt{2})$

$8 + 4 - 4a + 2\sqrt{2}\,b = c$ ........(2) $\Rightarrow 12 - 4a + 2\sqrt{2}\,b = c$

from 1 & 2

$3 - a + 2\sqrt{2}\,b - 3b = 0$ ......(3)

From 3 & a

$b = 0,\ a = 3$

$a^2 + b^2 + ab = 9 + 0 + 0 = 9$


---

## Q23 · Matrices · OK · PDF page 16

If the matrix $A = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 3 & 0 & -1 \end{bmatrix}$ satisfies the equation $A^{20} + \alpha A^{19} + \beta A = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ for some real numbers $\alpha$ and $\beta$, then $\beta - \alpha$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$A^2 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 3 & 0 & -1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 3 & 0 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 1 \end{bmatrix}$

$A^3 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 3 & 0 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 8 & 0 \\ 3 & 0 & -1 \end{bmatrix}$

$A^4 = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 8 & 0 \\ 3 & 0 & -1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 2 & 0 \\ 3 & 0 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 16 & 0 \\ 0 & 0 & 1 \end{bmatrix}$

similarly $A^{20} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2^{20} & 0 \\ 0 & 0 & 1 \end{bmatrix}$ and $A^{19} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 2^{19} & 0 \\ 3 & 0 & -1 \end{bmatrix}$

$A^{20} + \alpha A^{19} + \beta A = \begin{bmatrix} 1 + \alpha + \beta & 0 & 0 \\ 0 & d & 0 \\ e & 0 & f \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 1 \end{bmatrix}$

where $d = 2^{20} + \alpha 2^{19} + 2\beta = 4$

$e = 0 + 3\alpha + 3\beta = 0$

$f = 1 - \alpha - \beta = 1$

$3\alpha + 3\beta = 0$

$\Rightarrow \alpha = -\beta$

$2^{20} + \alpha \cdot 2^{19} + 2\beta = 4$

$\Rightarrow 2^{19} + \alpha \cdot 2^{18} + \beta = 2$

$\Rightarrow 2^{19} + \alpha(2^{18} - 1) = 2$

$\Rightarrow 2^{19} - 2 = -\alpha\,(2^{18} - 1)$

$\Rightarrow \alpha = -2$

$\therefore \beta = 2$

$\therefore \beta - \alpha = 4$


---

## Q24 · Sequences and Series · OK · PDF page 17

If the arithmetic mean and geometric mean of the $p^{th}$ and $q^{th}$ terms of the sequence $-16, 8, -4, 2, \ldots$ satisfy the equation $4x^2 - 9x + 5 = 0$, then $p + q$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 10 (± 0)

**Solution:**

$-16, 8, -4, 2, \ldots$

$a = -16,\ r = -\frac{1}{2}$

$T_p = -16\left(-\frac{1}{2}\right)^{p-1} = -16 \times -2 \times \left(-\frac{1}{2}\right)^p = 32 \times \left(-\frac{1}{2}\right)^p$

$T_q = -16\left(-\frac{1}{2}\right)^{q-1} = 32 \times \left(-\frac{1}{2}\right)^q$

$\frac{T_p + T_q}{2} = \text{A.M.}$ and $\sqrt{T_p \times T_q} = \text{G.M.}$

A.M. and G.M. are the roots of $4x^2 - 9x + 5 = 0$

A.M. $= \frac{32 \times \left(\frac{-1}{2}\right)^p + 32 \times \left(\frac{-1}{2}\right)^q}{2} = 16\left[\left(\frac{-1}{2}\right)^p + \left(-\frac{1}{2}\right)^q\right]$

G.M. $= \sqrt{32 \times \left(\frac{-1}{2}\right)^p \times 32 \times \left(\frac{-1}{2}\right)^q} = 32\sqrt{\left(\frac{-1}{2}\right)^{p+q}}$

$4x^2 - 9x + 5 = 0$ has roots $1$ and $\frac{5}{4}$

$32\sqrt{\left(\frac{-1}{2}\right)^{p+q}} = 1$

$\left(-\frac{1}{2}\right)^{p+q} = \left(-\frac{1}{2}\right)^{10}$

$p + q = 10$


---

## Q25 · Application of Derivatives · OK · PDF page 18

Let a be an integer such that all the real roots of the polynomial $2x^5 + 5x^4 + 10x^3 + 10x^2 + 10x + 10$ lie in the interval $(a, a + 1)$. Then, $|a|$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$f(x) = x^5 + x^5 + 5x^4 + 10x^3 + 10x^2 + 5x + 1 + 5x + 9$

$f(x) = x^5 + 5x + 9 + (x + 1)^5$

$f'(x) = 5x^4 + 5 + 0 + 5(x + 1)^4 \gt 0$

$f(x)$ is increasing function

Hit and trial method

$f(-2) = -34$

$f(-1) = 3$

roots lies in $(-2, -1)$ so $a = -2$ then $|a| = 2$


---

## Q26 · Conic Sections · OK · PDF page 18

Let L be a common tangent line to the curves $4x^2 + 9y^2 = 36$ and $(2x)^2 + (2y)^2 = 31$. Then the square of the slope of the line L is \_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$\frac{x^2}{9} + \frac{y^2}{4} = 1$ ......(1)

$x^2 + y^2 = \frac{31}{4}$ ......(2)

Equation of tangent of ellipse (1)

$y = mx \pm \sqrt{9m^2 + 4}$

this is tangent of circle (2), when

$|p| = r$

$\left|\frac{\pm\sqrt{9m^2 + 4}}{\sqrt{m^2 + 1}}\right| = \sqrt{\frac{31}{4}}$

$\Rightarrow \frac{9m^2 + 4}{m^2 + 1} = \frac{31}{4}$

$\Rightarrow 36m^2 + 16 = 31m^2 + 31$

$\Rightarrow 5m^2 = 15$

$\Rightarrow m^2 = 3$


---

## Q27 · Complex Numbers and Quadratic Equations · OK · PDF page 18

Let z be those complex numbers which satisfy $|z + 5| \le 4$ and $z(1 + i) + \bar{z}(1 - i) \ge -10$, $i = \sqrt{-1}$. If the maximum value of $|z + 1|^2$ is $\alpha + \beta\sqrt{2}$, then the value of $(\alpha + \beta)$ is \_\_\_\_\_\_\_\_.


**Answer:** 48 (± 0)

> ⚠️ The printed working writes |PQ| for the squared distance; the answer 48 is as printed.

**Solution:**

$z + zi + \bar{z} - \bar{z}i \ge -10$

$(z + \bar{z}) + i(z - \bar{z}) \ge -10$

$(x + iy + x - iy) + i(x + iy - (x - iy)) \ge -10$

$2x + i(x + iy - x + iy) \ge -10$

$2x + 2yi^2 \ge -10$

$2x - 2y \ge -10$

$x - y \ge -5$

<img src="images/jeemain-2021-02-26-s2-mat-q27/1.png" alt="Circle centred at A(-5, 0) of radius 4, cut by the line x - y = -5 which passes through A; the part of the disc below the line is shaded. Q(-1, 0) is on the x-axis and P(-2 sqrt 2 - 5, -2 sqrt 2) is on the circle">

Max value of $|z + 1|^2 = \alpha + \beta\sqrt{2}$

This is represents (distance)$^2$ of z from point $(-1, 0)$ so

$|PQ| = \sqrt{(2\sqrt{2} + 4)^2 + (2\sqrt{2})^2}$

$|PQ| = 32 + 16\sqrt{2}$

$\alpha = 32,\ \beta = 16$,

$\alpha + \beta = 48$


---

## Q28 · Integrals · OK · PDF page 19

If $I_{m,n} = \int_0^1 x^{m-1}(1 - x)^{n-1}\,dx$, for $m, n \ge 1$, and $\int_0^1 \frac{x^{m-1} + x^{n-1}}{(1 + x)^{m+n}}\,dx = \alpha I_{m,n}$, $\alpha \in R$, then $\alpha$ equals \_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$I_{m,n} = \int_0^1 x^{m-1}(1 - x)^{n-1}\,dx$

$x = \frac{1}{y} \Rightarrow dx = -\frac{1}{y^2}dy$

$I_{m,n} = \int_{\infty}^1 \frac{1}{y^{m-1}}\left(1 - \frac{1}{y}\right)^{n-1}\left(\frac{-1}{y^2}\right)dy = \int_1^{\infty} \frac{(y - 1)^{n-1}}{y^{m+n}}\,dy$

$\because\ y - 1 = t \Rightarrow dy = dt$

$I_{m,n} = \int_0^{\infty} \frac{t^{n-1}}{(t + 1)^{m+n}}\,dt$

$= \int_0^1 \frac{t^{n-1}}{(t + 1)^{m+n}}\,dt + \int_1^{\infty} \frac{t^{n-1}}{(t + 1)^{m+n}}\,dt = I_1 + I_2$

$I_2 = \int_1^{\infty} \frac{t^{n-1}}{(t + 1)^{m+n}}\,dt$

$\because\ t = \frac{1}{k} \Rightarrow dt = -\frac{1}{k^2}\,dk$

$I_2 = \int_0^1 \frac{\frac{1}{k^{n-1}}}{\left(\frac{k + 1}{k}\right)^{m+n}}\left(\frac{1}{k^2}\right)dk = \int_0^1 \frac{k^{m-1}}{(k + 1)^{m+n}}\,dk$

$I_{m,n} = I_1 + I_2 = \int_0^1 \frac{x^{n-1}}{(1 + x)^{m+n}}\,dx + \int_0^1 \frac{x^{m-1}}{(1 + x)^{m+n}}\,dx = \int_0^1 \frac{x^{m-1} + x^{n-1}}{(1 + x)^{m+n}}\,dx$

$\Rightarrow \alpha = 1$


---

## Q29 · Permutations and Combinations · OK · PDF page 20

The total number of 4-digit numbers whose greatest common divisor with 18 is 3, is \_\_\_\_\_\_\_\_.


**Answer:** 1000 (± 0)

**Solution:**

Number of 4 digit numbers $= 9000$. All numbers can be written in any one of the below forms

Each of the forms $9k,\ 9k + 1,\ 9k + 2,\ 9k + 3,\ 9k + 4,\ 9k + 5,\ 9k + 6,\ 9k + 7,\ 9k + 8$ has 1000 four digit numbers.

For GCD of any numbers with 18 to be 3, following condition are required

(1) number should be odd

(2) number should be divisible by 3

(3) number should not be divisible by 9

So, number must be of the form

$9k + 3$ and $9k + 6$

Total numbers $= 1000 + 1000 = 2000$, of which 1000 are odd and 1000 are even.

Even numbers must be rejected otherwise GCD will become 6.

$\therefore$ 1000 four digit numbers are possible.


---

## Q30 · Statistics · OK · PDF page 21

Let $X_1, X_2, \ldots, X_{18}$ be eighteen observations such that $\sum_{i=1}^{18}(X_i - \alpha) = 36$ and $\sum_{i=1}^{18}(X_i - \beta)^2 = 90$, where $\alpha$ and $\beta$ are distinct real numbers. If the standard deviation of these observations is 1, then the value of $|\alpha - \beta|$ is \_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$\sum_{i=1}^{18}(x_i - \alpha) = 36$ ..................(i)

$\sum_{i=1}^{18}(x_i - \beta)^2 = 90$ ................(ii)

From (i)

$x_1 + x_2 + \ldots + x_{18} - 18\alpha = 36$

$\sum_{i=1}^{18} x_i = 36 + 18\alpha$

From (ii)

$\sum_{i=1}^{18} x_i^2 - 2x_i\beta + \beta^2 = 90$

$\sum_{i=1}^{18} x_i^2 - 2\beta\sum_{i=1}^{18} x_i + 18\beta^2 = 90$

$\sum_{i=1}^{18} x_i^2 - 2\beta(18\alpha + 36) + 18\beta^2 = 90$

$\sum x_i^2 = 90 - (18\beta^2) + 36\beta(\alpha + 2)$

$\sum x_i^2 = 90 - 18\beta^2 + 2\beta(18\alpha + 36)$

$(SD)^2 = \frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2$

$1 = 5 - \beta^2 + 2\beta(\alpha + 2) - (\alpha + 2)^2$

$1 = 5 - \beta^2 + 2\alpha\beta + 4\beta - (\alpha^2 + 4\alpha + 4)$

$\alpha^2 + \beta^2 - 2\alpha\beta + 4\alpha - 4\beta = 0$

$(\alpha - \beta)^2 + 4(\alpha - \beta) = 0$

$(\alpha - \beta)\{(\alpha - \beta) + 4\} = 0$

$\alpha = \beta$ or $\alpha - \beta = -4$

$|\alpha - \beta| = 4$
