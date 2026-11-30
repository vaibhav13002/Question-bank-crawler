# 8 Jan 2020 Shift 2 · Maths

25 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-01-08-s2/careerpoint_que_1733310683.pdf`


---

## Q1 · Three Dimensional Geometry · OK · PDF page 23

The mirror image of the point $(1, 2, 3)$ in a plane is $\left(-\frac{7}{3}, -\frac{4}{3}, -\frac{1}{3}\right)$. Which of the following points lies on this plane?

- **(A)** $(1, -1, 1)$ ✅
- **(B)** $(-1, -1, 1)$
- **(C)** $(1, 1, 1)$
- **(D)** $(-1, -1, -1)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-01-08-s2-mat-q1/1.png" alt="A plane drawn as a slanted parallelogram. The point P lies above it and its mirror image Q lies below it, joined by a vertical line that meets the plane at right angles at the mid-point M.">

Mid point $M = \left(\frac{-2}{3}, \frac{2 - \frac{4}{3}}{2}, \frac{3 - \frac{1}{3}}{2}\right) = \left(\frac{-2}{3}, \frac{1}{3}, \frac{4}{3}\right)$

DR of $PM = \left(1 + \frac{2}{3}, 2 - \frac{1}{3}, 3 - \frac{4}{3}\right) = \left(\frac{5}{3}, \frac{5}{3}, \frac{5}{3}\right) = (1, 1, 1)$

Normal: $(\vec{r} - \vec{a}) \cdot \vec{n} = 0$

$\left(x + \frac{2}{3}\right) + \left(y - \frac{1}{3}\right) + \left(z - \frac{4}{3}\right) = 0$

$x + y + z = 1$

$(1, -1, 1)$ satisfies this plane


---

## Q2 · Binomial Theorem · OK · PDF page 23

If $\alpha$ and $\beta$ be the coefficients of $x^4$ and $x^2$ respectively in the expansion of $\left(x + \sqrt{x^2 - 1}\right)^6 + \left(x - \sqrt{x^2 - 1}\right)^6$, then:

- **(A)** $\alpha - \beta = -132$ ✅
- **(B)** $\alpha + \beta = -30$
- **(C)** $\alpha + \beta = 60$
- **(D)** $\alpha - \beta = 60$

**Answer:** A

**Solution:**

$2\left[{}^6C_0\, x^6 + {}^6C_2\, x^4 (x^2 - 1) + {}^6C_4\, x^2 (x^2 - 1)^2 + {}^6C_6 (x^2 - 1)^3\right]$

$\alpha = 2\left[-{}^6C_2 - 2\,{}^6C_4 - 3\right] = -2[15 + 30 + 3] = -96$

$\beta = 2\left[{}^6C_4 + 3\right] = 2[15 + 3] = 36$

$\alpha - \beta = -96 - 36 = -132$


---

## Q3 · Application of Integrals · OK · PDF page 24

The area (in sq. units) of the region $\{(x, y) \in \mathbb{R}^2 : x^2 \le y \le 3 - 2x\}$, is:

- **(A)** $\frac{32}{3}$ ✅
- **(B)** $\frac{29}{3}$
- **(C)** $\frac{31}{3}$
- **(D)** $\frac{34}{3}$

**Answer:** A

**Solution:**

$x^2 \le y \le -2x + 3$

$x^2 = -2x + 3$

$x^2 + 2x - 3 = 0$

$(x + 3)(x - 1) = 0$

$x = -3,\ x = 1$

<img src="images/jeemain-2020-01-08-s2-mat-q3/1.png" alt="The upward parabola y = x squared with its vertex at the origin and the straight line y = 3 minus 2x falling from left to right; they meet at x = -3 and x = 1, marked on the x-axis with dashed vertical lines, and the region between the line above and the parabola below is shaded with slanted lines.">

Area $= \displaystyle\int_{-3}^{1} (-2x + 3 - x^2)\,dx$

$= \left(-x^2 + 3x - \frac{x^3}{3}\right)_{-3}^{1}$

$= \left(-1 + 3 - \frac{1}{3} + 9 + 9 - 9\right)$

$= 11 - \frac{1}{3} = \frac{32}{3}$ sq. units


---

## Q4 · Relations and Functions · OK · PDF page 24

Let $f : (1, 3) \to \mathbb{R}$ be a function defined by $f(x) = \frac{x[x]}{1 + x^2}$, where $[x]$ denotes the greatest integer $\le x$. Then the range of $f$ is:

- **(A)** $\left(\frac{2}{5}, \frac{3}{5}\right] \cup \left(\frac{3}{4}, \frac{4}{5}\right]$
- **(B)** $\left(\frac{2}{5}, \frac{1}{2}\right) \cup \left(\frac{3}{5}, \frac{4}{5}\right]$ ✅
- **(C)** $\left(\frac{2}{5}, \frac{4}{5}\right]$
- **(D)** $\left(\frac{3}{5}, \frac{4}{5}\right)$

**Answer:** B

**Solution:**

For $1 \lt x \lt 2$: $f(x) = \frac{x}{x^2 + 1} = \frac{1}{x + \frac{1}{x}}$

For $2 \le x \lt 3$: $f(x) = \frac{2x}{x^2 + 1} = \frac{2}{x + \frac{1}{x}}$

$x + \frac{1}{x}$ is increasing for $x \in (1, \infty)$

So for $1 \lt x \lt 2$, $f(x) \in \left(\frac{2}{5}, \frac{1}{2}\right)$

For $2 \le x \lt 3$, $f(x) \in \left(\frac{6}{10}, \frac{4}{5}\right] = \left(\frac{3}{5}, \frac{4}{5}\right]$

Range $= \left(\frac{2}{5}, \frac{1}{2}\right) \cup \left(\frac{3}{5}, \frac{4}{5}\right]$


---

## Q5 · Probability · OK · PDF page 25

Let A and B be two events such that the probability that exactly one of them occurs is $\frac{2}{5}$ and the probability that A or B occurs is $\frac{1}{2}$, then the probability of both of them occur together is:

- **(A)** 0.01
- **(B)** 0.10 ✅
- **(C)** 0.02
- **(D)** 0.20

**Answer:** B

**Solution:**

$P(A) + P(B) - 2P(A \cap B) = \frac{2}{5}$ ... (1)

$P(A) + P(B) - P(A \cap B) = \frac{1}{2}$ ... (2)

eq(2) $-$ eq(1)

$P(A \cap B) = \frac{1}{2} - \frac{2}{5} = \frac{5 - 4}{10} = \frac{1}{10} = 0.10$


---

## Q6 · Conic Sections · OK · PDF page 25

If a hyperbola passes through the point $P(10, 16)$ and it has vertices at $(\pm 6, 0)$, then the equation of the normal to it at P is:

- **(A)** $2x + 5y = 100$ ✅
- **(B)** $x + 2y = 42$
- **(C)** $x + 3y = 58$
- **(D)** $3x + 4y = 94$

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-01-08-s2-mat-q6/1.png" alt="A hyperbola with two branches opening left and right, with vertices at (-6, 0) and (6, 0) on the x-axis. The point P(10, 16) lies on the right branch, and a dashed line joins P to the left vertex (-6, 0).">

$a = 6$

$\frac{100}{36} - \frac{256}{b^2} = 1 \Rightarrow \frac{100}{36} - 1 = \frac{256}{b^2}$

$\frac{256}{b^2} = \frac{64}{36}$

$b^2 = \frac{256 \times 36}{64}$

$\Rightarrow b = \frac{16 \times 6}{8} = 12$

$\frac{x^2}{36} - \frac{y^2}{144} = 1$

Equation of normal: $\frac{a^2 x}{x_1} + \frac{b^2 y}{y_1} = a^2 + b^2$

$\frac{36x}{10} + \frac{144y}{16} = 36 + 144 = 180$

$\frac{4x}{10} + y = 20$

$2x + 5y = 100$


---

## Q7 · Application of Derivatives · OK · PDF page 26

The length of the perpendicular from the origin, on the normal to the curve, $x^2 + 2xy - 3y^2 = 0$ at the point $(2, 2)$ is:

- **(A)** $2\sqrt{2}$ ✅
- **(B)** $4\sqrt{2}$
- **(C)** $2$
- **(D)** $\sqrt{2}$

**Answer:** A

**Solution:**

Differentiate the curve

$2x + 2xy' + 2y - 6yy' = 0$

$2 + 2y' + 2 - 6y' = 0$

$y' = +1$

Normal at $(2, 2)$

$y - 2 = -1(x - 2)$

$y + x = 4$

distance from $O$ is $= \frac{4}{\sqrt{2}} = 2\sqrt{2}$


---

## Q8 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let $\alpha = \frac{-1 + i\sqrt{3}}{2}$. If $a = (1 + \alpha)\displaystyle\sum_{k=0}^{100} \alpha^{2k}$ and $b = \displaystyle\sum_{k=0}^{100} \alpha^{3k}$, then a and b are the roots of the quadratic equation:

- **(A)** $x^2 + 102x + 101 = 0$
- **(B)** $x^2 - 102x + 101 = 0$ ✅
- **(C)** $x^2 - 101x + 100 = 0$
- **(D)** $x^2 + 101x + 100 = 0$

**Answer:** B

**Solution:**

$\alpha = \omega = -\frac{1}{2} + \frac{i\sqrt{3}}{2}$

$b = \displaystyle\sum_{k=0}^{100} \alpha^{3k} = \sum_{k=0}^{100} 1 = 101$

$a = (1 + \alpha)\displaystyle\sum_{k=0}^{100} \alpha^{2k}$

$= (1 + \omega)\,\frac{1 - (\omega^2)^{101}}{1 - \omega^2} = \frac{(1 + \omega)(1 - \omega)}{1 - \omega^2} = 1$

roots are $101$ and $1$

equation: $x^2 - 102x + 101 = 0$


---

## Q9 · Determinants · OK · PDF page 27

The system of linear equations

$\lambda x + 2y + 2z = 5$

$2\lambda x + 3y + 5z = 8$

$4x + \lambda y + 6z = 10$ has:

- **(A)** infinitely many solutions when $\lambda = 2$
- **(B)** no solution when $\lambda = 2$ ✅
- **(C)** No solution when $\lambda = 8$
- **(D)** a unique solution when $\lambda = -8$

**Answer:** B

**Solution:**

$\Delta = \begin{vmatrix} \lambda & 2 & 2 \\ 2\lambda & 3 & 5 \\ 4 & \lambda & 6 \end{vmatrix}$

$= \lambda(18 - 5\lambda) - 2(12\lambda - 20) + 2(2\lambda^2 - 12)$

$= 18\lambda - 5\lambda^2 - 24\lambda + 40 + 4\lambda^2 - 24$

$= -\lambda^2 - 6\lambda + 16$

If $\Delta = 0 \Rightarrow \lambda^2 + 6\lambda - 16 = 0$

$(\lambda + 8)(\lambda - 2) = 0$

$\lambda = -8$ or $\lambda = 2$

if $\lambda = 2$: $\Delta_x = \begin{vmatrix} 5 & 2 & 2 \\ 8 & 3 & 5 \\ 10 & 2 & 6 \end{vmatrix} = 5(18 - 10) - 2(48 - 50) + 2(16 - 30)$

$= 40 + 4 - 28 \ne 0$

$\Delta_y = \begin{vmatrix} 2 & 5 & 2 \\ 4 & 8 & 5 \\ 4 & 10 & 6 \end{vmatrix}$

$\Delta_z = \begin{vmatrix} 2 & 2 & 5 \\ 4 & 3 & 8 \\ 4 & 2 & 10 \end{vmatrix}$

So no solution for $\lambda = 2$


---

## Q10 · Limits and Derivatives · OK · PDF page 28

$\displaystyle\lim_{x \to 0} \frac{\int_0^x t\sin(10t)\,dt}{x}$ is equal to:

- **(A)** $-\frac{1}{5}$
- **(B)** $\frac{1}{10}$
- **(C)** $-\frac{1}{10}$
- **(D)** $0$ ✅

**Answer:** D

**Solution:**

differentiate w.r.t. x

$\displaystyle\lim_{x \to 0} \frac{x\sin(10x)}{1} = 0$


---

## Q11 · Vector Algebra · OK · PDF page 28

Let $\vec{a} = \hat{i} - 2\hat{j} + \hat{k}$ and $\vec{b} = \hat{i} - \hat{j} + \hat{k}$ be two vectors. If $\vec{c}$ is a vector such that $\vec{b} \times \vec{c} = \vec{b} \times \vec{a}$ and $\vec{c} \cdot \vec{a} = 0$, then $\vec{c} \cdot \vec{b}$ is equal to:

- **(A)** $-1$
- **(B)** $\frac{1}{2}$
- **(C)** $-\frac{1}{2}$ ✅
- **(D)** $-\frac{3}{2}$

**Answer:** C

**Solution:**

$\vec{b} \times (\vec{c} - \vec{a}) = 0$

$(\vec{c} - \vec{a}) = \lambda\vec{b}$

$\vec{c} = \vec{a} + \lambda\vec{b}$

$\vec{a} \cdot \vec{c} = 0 = 6 + 4\lambda$

$\lambda = -3/2$

So $\vec{c} = \vec{a} - \frac{3}{2}\vec{b}$

$= (\hat{i} - 2\hat{j} + \hat{k}) - \frac{3}{2}(\hat{i} - \hat{j} + \hat{k})$

$2\vec{c} = 2\vec{a} - 3\vec{b}$

$2\vec{c} = (2\hat{i} - 4\hat{j} + 2\hat{k}) - (3\hat{i} - 3\hat{j} + 3\hat{k})$

$= -\hat{i} - \hat{j} - \hat{k}$

So $\vec{c} = -\frac{1}{2}(\hat{i} + \hat{j} + \hat{k})$

So $\vec{b} \cdot \vec{c} = -\frac{1}{2}(1 - 1 + 1) = -\frac{1}{2}$


---

## Q12 · Sets · OK · PDF page 28

Which of the following statements is a tautology?

- **(A)** $p \vee (\sim q) \to p \wedge q$
- **(B)** $\sim(p \wedge \sim q) \to p \vee q$
- **(C)** $\sim(p \vee \sim q) \to p \wedge q$
- **(D)** $\sim(p \vee \sim q) \to p \vee q$ ✅

**Answer:** D

**Solution:**

<table><tr><th>$p$</th><th>$q$</th><th>$\sim p$</th><th>$\sim q$</th><th>$p \vee \sim q$</th><th>$\sim(p \vee \sim q)$</th><th>$p \vee q$</th><th>$\sim(p \vee \sim q) \to (p \vee q)$</th></tr><tr><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td></tr><tr><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td></tr><tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td></tr><tr><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td></tr></table>


---

## Q13 · Continuity and Differentiability · BONUS · PDF page 29

Let S be the set of all functions $f : [0, 1] \to \mathbb{R}$, which are continuous on $[0, 1]$ and differentiable on $(0, 1)$. Then for every f in S, there exists a $c \in (0, 1)$, depending on f, such that:

- **(A)** $\frac{f(1) - f(c)}{1 - c} = f'(c)$ ✅
- **(B)** $|f(c) - f(1)| \lt (1 - c)|f'(c)|$ ✅
- **(C)** $|f(c) - f(1)| \lt |f'(c)|$ ✅
- **(D)** $|f(c) + f(1)| \lt (1 + c)|f'(c)|$ ✅

**Answer:** A, B, C, D

> ⚠️ The source marks the answer as Bonus. Recorded as BONUS with all four options accepted.

**Solution:**

S is set of all functions

If we consider a constant function, then option 2, 3 and 4 are incorrect.

For option 1:

$\frac{f(1) - f(c)}{1 - c} = f'(c)$

This may not be true for all the function

If we apply LMVT in $(c, 1)$ then

$\exists\ c' \in (c, 1)$ such that

$\frac{f(1) - f(c)}{1 - c} = f'(c')$

None of the option are incorrect


---

## Q14 · Sequences and Series · OK · PDF page 29

If the $10^{th}$ term of an A.P is $\frac{1}{20}$ and its $20^{th}$ term is $\frac{1}{10}$, then the sum of its first 200 terms is:

- **(A)** $50\frac{1}{4}$
- **(B)** $100\frac{1}{2}$ ✅
- **(C)** $100$
- **(D)** $50$

**Answer:** B

**Solution:**

$T_{10} = \frac{1}{20} = a + 9d$

$T_{20} = \frac{1}{10} = a + 19d$

$\frac{1}{20} - \frac{1}{10} = -10d$

$-10d = \frac{1 - 2}{20} = -\frac{1}{20}$

$d = \frac{1}{200}$

So $a = \frac{1}{20} - \frac{9}{200} = \frac{10 - 9}{200} = \frac{1}{200}$

$S = \frac{200}{2}\left[\frac{2}{200} + \frac{199}{200}\right] = 100 \cdot \frac{201}{200} = \frac{201}{2}$


---

## Q15 · Matrices · OK · PDF page 29

If $A = \begin{pmatrix} 2 & 2 \\ 9 & 4 \end{pmatrix}$ and $I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$, then $10A^{-1}$ is equal to:

- **(A)** $4I - A$
- **(B)** $6I - A$
- **(C)** $A - 6I$ ✅
- **(D)** $A - 4I$

**Answer:** C

**Solution:**

$|A - xI| = 0$

$\begin{vmatrix} 2 - x & 2 \\ 9 & 4 - x \end{vmatrix} = 0$

$(2 - x)(4 - x) - 18 = 0$

$8 + x^2 - 6x - 18 = 0$

$x^2 - 6x - 10 = 0$

$[A^2 - 6A - 10I = 0] \times A^{-1}$

$A - 6I - 10A^{-1} = 0$

$10A^{-1} = A - 6I$


---

## Q16 · Complex Numbers and Quadratic Equations · OK · PDF page 30

Let S be the set of all real roots of the equation, $3^x(3^x - 1) + 2 = |3^x - 1| + |3^x - 2|$. Then S:

- **(A)** is a singleton. ✅
- **(B)** contains exactly two elements.
- **(C)** is an empty set.
- **(D)** contains at least four elements.

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-01-08-s2-mat-q16/1.png" alt="Graph in the (t, y) plane of the piecewise-linear curve C1, which falls from the y-axis to a flat stretch between t = 1 and t = 2 and then rises, together with the dashed parabola C2, which has its minimum between 1/2 and 1 and meets C1 at a single point.">

$C_1 : y = |t - 1| + |t - 2|$

$C_2 : y = t^2 - t + 2$

Let $3^x = t \gt 0$

$t(t - 1) + 2 = |t - 1| + |t - 2|$

$t^2 - t + 2 = |t - 1| + |t - 2|$

Minimum value of $C_2$

$-\frac{D}{4a} = -\frac{1 - 8}{4} = \frac{7}{4}$

Singleton solution


---

## Q17 · Integrals · OK · PDF page 30

If $I = \displaystyle\int_1^2 \frac{dx}{\sqrt{2x^3 - 9x^2 + 12x + 4}}$, then:

- **(A)** $\frac{1}{8} \lt I^2 \lt \frac{1}{4}$
- **(B)** $\frac{1}{9} \lt I^2 \lt \frac{1}{8}$ ✅
- **(C)** $\frac{1}{16} \lt I^2 \lt \frac{1}{9}$
- **(D)** $\frac{1}{6} \lt I^2 \lt \frac{1}{2}$

**Answer:** B

> ⚠️ In the source's working, the derivative and the labels f\_max and f\_min refer to the cubic under the root, not to the integrand. The bounds 1/3 and 1/sqrt(8) and the answer are unaffected.

**Solution:**

$\displaystyle\int_1^2 \frac{dx}{\sqrt{2x^3 - 9x^2 + 12x + 4}}$

Let $f(x) = \frac{1}{\sqrt{2x^3 - 9x^2 + 12x + 4}}$

$f'(x) = \frac{6x^2 - 18x + 12}{\sqrt{2x^3 - 9x^2 + 12x + 4}}$

$= \frac{6(x - 1)(x - 2)}{\sqrt{2x^3 - 9x^2 + 12x + 4}}$

Sign scheme: $+$ for $x \lt 1$, $-$ for $1 \lt x \lt 2$, $+$ for $x \gt 2$

$f_{max} = f(1)$

$f_{min} = f(2)$

$(f_1) = \frac{1}{\sqrt{2 - 9 + 12 + 4}} = \frac{1}{\sqrt{9}} = \frac{1}{3}$

$(f_2) = \frac{1}{\sqrt{16 - 36 + 24 + 4}} = \frac{1}{\sqrt{8}}$

$\frac{1}{3} \lt I \lt \frac{1}{\sqrt{8}}$

So $\frac{1}{9} \lt I^2 \lt \frac{1}{8}$


---

## Q18 · Differential Equations · OK · PDF page 31

The differential equation of the family of curves, $x^2 = 4b(y + b)$, $b \in \mathbb{R}$, is:

- **(A)** $x(y')^2 = 2yy' - x$
- **(B)** $x(y')^2 = x - 2yy'$
- **(C)** $x(y')^2 = x + 2yy'$ ✅
- **(D)** $xy'' = y'$

**Answer:** C

**Solution:**

$x^2 = 4b(y + b)$

$2x = 4by' \Rightarrow b = \frac{x}{2y'}$

$x^2 = \frac{4x}{2y'}\left(y + \frac{x}{2y'}\right)$

$x = \frac{2}{2(y')^2}(2yy' + x)$

$x(y')^2 = 2yy' + x$


---

## Q19 · Conic Sections · OK · PDF page 31

If a line, $y = mx + c$ is a tangent to the circle, $(x - 3)^2 + y^2 = 1$ and it is perpendicular to a line $L_1$, where $L_1$ is the tangent to the circle, $x^2 + y^2 = 1$ at the point $\left(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\right)$; then:

- **(A)** $c^2 + 7c + 6 = 0$
- **(B)** $c^2 + 6c + 7 = 0$ ✅
- **(C)** $c^2 - 6c + 7 = 0$
- **(D)** $c^2 - 7c + 6 = 0$

**Answer:** B

**Solution:**

tangent to $c_2$ is

$\frac{x}{\sqrt{2}} + \frac{y}{\sqrt{2}} = 1$

Slope $= -1$

So here $m = 1$

So tangent to $c_1$ is $y = x + c$

distance from $(3, 0)$ is

$\frac{|3 + c|}{\sqrt{1 + 1}} = 1$

$9 + c^2 + 6c = 2$

$c^2 + 6c + 7 = 0$


---

## Q20 · Statistics · OK · PDF page 31

The mean and variance of 20 observations are found to be 10 and 4, respectively. On rechecking, it was found that an observation 9 was incorrect and the correct observation was 11. Then the correct variance is:

- **(A)** 3.99 ✅
- **(B)** 3.98
- **(C)** 4.01
- **(D)** 4.02

**Answer:** A

**Solution:**

$\frac{\sum x_i}{20} = 10$

$\sum x_i = 200$

$\frac{\sum x_i^2}{20} - 100 = 4$

$\sum x_i^2 = 2080$

actual mean $= \frac{200 - 9 + 11}{20} = \frac{202}{20} = \frac{101}{10} = 10.1$

Variance $= \frac{2080 - 81 + 121}{20} - (10.1)^2$

$= 106 - 102.01 = 3.99$


---

## Q21 · Conic Sections · OK · PDF page 32

Let a line $y = mx$ $(m \gt 0)$ intersect the parabola, $y^2 = x$ at a point P, other than the origin. Let the tangent to it at P meet the x-axis at the point Q. If area $(\Delta OPQ) = 4$ sq. units, then m is equal to \_\_\_\_\_\_\_\_.


**Answer:** 0.5 (± 0)

**Solution:**

<img src="images/jeemain-2020-01-08-s2-mat-q21/1.png" alt="The parabola y squared equals x opening to the right with its vertex at the origin O. The point P(t squared, t) lies on its upper branch, the line from O through P is the line y = mx, and the tangent at P extends down to the left to meet the x-axis at the point Q.">

Tangent at $P \Rightarrow 2yt = x + t^2$

$Q(-t^2, 0)$

Area $\frac{t^2 \cdot t}{2} = 4 \Rightarrow t = 2 \Rightarrow P(4, 2)$

P lies on $y = mx$

So $2 = 4m$

$m = \frac{1}{2}$


---

## Q22 · Permutations and Combinations · OK · PDF page 32

The number of 4 letter words (with or without meaning) that can be formed from the eleven letters of the word 'EXAMINATION' is \_\_\_\_\_\_\_\_.


**Answer:** 2454 (± 0)

**Solution:**

2A, 2I, 2N, E, X, M, T, O

Total words = (all 4 different letters) + (2 alike & 2 different letters) + (2 alike & 2 other alike letters)

${}^8P_4 + {}^3C_1 \cdot {}^7C_2 \cdot \frac{4!}{2!} + {}^3C_2 \cdot \frac{4!}{2! \times 2!}$

$\frac{8!}{4!} + 3 \cdot \frac{7 \cdot 6}{2} \cdot \frac{4 \cdot 3 \cdot 2}{2} + 3 \cdot 6$

$= 8 \cdot 7 \cdot 6 \cdot 5 + 63 \cdot 12 + 18$

$= 1680 + 756 + 18 = 2454$


---

## Q23 · Sequences and Series · OK · PDF page 33

The sum, $\displaystyle\sum_{n=1}^{7} \frac{n(n + 1)(2n + 1)}{4}$ is equal to \_\_\_\_\_\_.


**Answer:** 504 (± 0)

**Solution:**

$\frac{1}{4}\displaystyle\sum_{n=1}^{7} (2n^3 + 3n^2 + n)$

$= \frac{1}{4}\left[2\left(\frac{7 \cdot 8}{2}\right)^2 + 3 \cdot \frac{7 \cdot 8 \cdot 15}{6} + \frac{7 \cdot 8}{2}\right]$

$= \frac{1}{4}[2 \cdot 49 \cdot 16 + 420 + 28]$

$= 98 \cdot 4 + 105 + 7$

$= 504$


---

## Q24 · Trigonometric Functions · OK · PDF page 33

If $\frac{\sqrt{2}\sin\alpha}{\sqrt{1 + \cos 2\alpha}} = \frac{1}{7}$ and $\sqrt{\frac{1 - \cos 2\beta}{2}} = \frac{1}{\sqrt{10}}$, $\alpha, \beta \in \left(0, \frac{\pi}{2}\right)$, then $\tan(\alpha + 2\beta)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$\frac{\sqrt{2}\sin\alpha}{\sqrt{2}\cos\alpha} = \frac{1}{7}$

$\tan\alpha = \frac{1}{7}$

$\tan(\alpha + 2\beta) = \frac{\frac{1}{7} + \frac{3}{4}}{1 - \frac{1}{7} \cdot \frac{3}{4}} = \frac{4 + 21}{28 - 3} = \frac{25}{25} = 1$


---

## Q25 · Application of Derivatives · OK · PDF page 33

Let $f(x)$ be a polynomial of degree 3 such that $f(-1) = 10$, $f(1) = -6$, $f(x)$ has a critical point at $x = -1$ and $f'(x)$ has a critical point at $x = 1$. Then $f(x)$ has a local minima at $x$ = \_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$f''(x) = a(x - 1)$

$f'(x) = a\frac{x^2}{2} - ax + b$

$f'(-1) = a/2 + a + b = \frac{3a}{2} + b = 0 \Rightarrow -\frac{3a}{2} = b$

so $f'(x) = a\left(\frac{x^2}{2} - x - \frac{3}{2}\right)$

$= \frac{a}{2}(x^2 - 2x - 3)$

$= \frac{a}{2}(x + 1)(x - 3)$

<img src="images/jeemain-2020-01-08-s2-mat-q25/1.png" alt="Sketch of the cubic f(x) on x and y axes, with the points x = -1, 1 and 3 marked on the x-axis and the values 10 and -6 marked on the y-axis. The curve has a local maximum at x = -1 (value 10), falls through the point (1, -6) and has a local minimum at x = 3. A dashed branch rising on the left of x = -1 is labelled 'This curvature is not possible'.">

So local minima is at $x = 3$
