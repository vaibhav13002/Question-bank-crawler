# 12 Jan 2019 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-01-12-s2/careerpoint_que_1733380784.pdf`


---

## Q1 · Limits and Derivatives · OK · PDF page 29

$\displaystyle\lim_{x \to 1^-} \frac{\sqrt{\pi} - \sqrt{2\sin^{-1}x}}{\sqrt{1 - x}}$ is equal to :

- **(A)** $\sqrt{\dfrac{2}{\pi}}$ ✅
- **(B)** $\dfrac{1}{\sqrt{2\pi}}$
- **(C)** $\sqrt{\dfrac{\pi}{2}}$
- **(D)** $\sqrt{\pi}$

**Answer:** A

**Solution:**

$\displaystyle\lim_{h \to 0} \frac{\sqrt{\pi} - \sqrt{2\sin^{-1}(1 - h)}}{\sqrt{1 - (1 - h)}}$

$= \displaystyle\lim_{h \to 0} \frac{\sqrt{\pi} - \sqrt{2\sin^{-1}(1 - h)}}{\sqrt{h}}$

$= \displaystyle\lim_{h \to 0} \frac{\sqrt{\pi} - \sqrt{2\sin^{-1}(1 - h)}}{\sqrt{h}} \times \frac{\sqrt{\pi} + \sqrt{2\sin^{-1}(1 - h)}}{\sqrt{\pi} + \sqrt{2\sin^{-1}(1 - h)}}$

$= \displaystyle\lim_{h \to 0} \frac{(\pi) - 2\sin^{-1}(1 - h)}{\sqrt{h}\left(\sqrt{\pi} + \sqrt{2\sin^{-1}(1 - h)}\right)}$

$= 2\displaystyle\lim_{h \to 0} \frac{\left(\frac{\pi}{2} - \sin^{-1}(1 - h)\right)}{\sqrt{h}\left(\sqrt{\pi} + \sqrt{2\sin^{-1}(1 - h)}\right)}$

$= 2\displaystyle\lim_{h \to 0} \frac{\cos^{-1}(1 - h)}{\sqrt{h}\left(\sqrt{\pi} + \sqrt{2 \cdot \frac{\pi}{2}}\right)}$

$= 2\displaystyle\lim_{h \to 0} \frac{\cos^{-1}(1 - h)}{\sqrt{h}\,(2\sqrt{\pi})}$

$= \dfrac{1}{\sqrt{\pi}} \displaystyle\lim_{h \to 0} \frac{\cos^{-1}(1 - h)}{\sqrt{h}}$

Using L' hospital rule

$= \sqrt{\dfrac{2}{\pi}}$


---

## Q2 · Sets · OK · PDF page 30

The expression $\sim (\sim p \rightarrow q)$ is logically equivalent to :

- **(A)** $p \wedge q$
- **(B)** $\sim p \wedge \sim q$ ✅
- **(C)** $p \wedge \sim q$
- **(D)** $\sim p \wedge q$

**Answer:** B

**Solution:**

<table><tr><th>p</th><th>q</th><th>$\sim p$</th><th>$\sim p \rightarrow q$</th><th>$\sim(\sim p \rightarrow q)$</th><th>$\sim p \wedge \sim q$</th></tr><tr><td>T</td><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td></tr><tr><td>F</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td></tr><tr><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td><td>F</td></tr><tr><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td></tr></table>


---

## Q3 · Conic Sections · OK · PDF page 30

The equation of a tangent to the parabola, $x^2 = 8y$, which makes an angle $\theta$ with the positive directions of x-axis, is :

- **(A)** $x = y\cot\theta - 2\tan\theta$
- **(B)** $y = x\tan\theta + 2\cot\theta$
- **(C)** $x = y\cot\theta + 2\tan\theta$ ✅
- **(D)** $y = x\tan\theta - 2\cot\theta$

**Answer:** C

**Solution:**

$x^2 = 8y$

Equation of tangent

$y = mx - am^2$

$y = \tan\theta\, x - 2\tan^2\theta$

divide by $\tan\theta$

$\cot\theta\, y = x - 2\tan\theta$

$x = y\cot\theta + 2\tan\theta$


---

## Q4 · Sequences and Series · OK · PDF page 30

If the sum of the first 15 terms of the series $\left(\frac{3}{4}\right)^3 + \left(1\frac{1}{2}\right)^3 + \left(2\frac{1}{4}\right)^3 + 3^3 + \left(3\frac{3}{4}\right)^3 + \ldots$ is equal to $225k$, then k is equal to :

- **(A)** 9
- **(B)** 108
- **(C)** 27 ✅
- **(D)** 54

**Answer:** C

**Solution:**

Given $\left(\frac{3}{4}\right)^3 + \left(\frac{6}{4}\right)^3 + \left(\frac{9}{4}\right)^3 + \ldots$ 15 terms $= 225k$

$= \left(\frac{3}{4}\right)^3 \left[1^3 + 2^3 + 3^3 + \ldots \text{ 15 terms}\right] = 225k$

$= \frac{27}{64} \times (15 \times 8)^2 = 225k \Rightarrow k = 27$


---

## Q5 · Permutations and Combinations · OK · PDF page 30

There are m men and two women participating in a chess tournament. Each participant plays two games with every other participant. If the number of games played by the men between themselves exceeds the number of games played between the men and the women by 84, then the value of m is :

- **(A)** 12 ✅
- **(B)** 9
- **(C)** 7
- **(D)** 11

**Answer:** A

**Solution:**

Let m men, 2 women

${}^mC_2 \times 2 = {}^mC_1 \cdot {}^2C_1 \cdot 2 + 84$

$m^2 - 5m - 84 = 0$

$(m - 12)(m + 7) = 0$

$m = 12$


---

## Q6 · Probability · OK · PDF page 31

In a game, a man wins Rs. 100 if he gets 5 or 6 on a throw of a fair die and loses Rs. 50 for getting any other number on the die. If he decides to throw the die either till he gets a five or a six or to a maximum of three throws, then his expected gain/loss (in rupees) is :

- **(A)** $\dfrac{400}{3}$ loss
- **(B)** 0 ✅
- **(C)** $\dfrac{400}{9}$ loss
- **(D)** $\dfrac{400}{3}$ gain

**Answer:** B

**Solution:**

<table><tr><th>x</th><td>0</td><td>50</td><td>100</td><td>$-150$</td></tr><tr><th>P(x)</th><td>$\frac{4}{27}$</td><td>$\frac{2}{9}$</td><td>$\frac{1}{3}$</td><td>$\frac{8}{27}$</td></tr></table>$\sum P(x) = \frac{4}{27} + \frac{2}{9} + \frac{1}{3} + \frac{8}{27} = \frac{4 + 6 + 9 + 8}{27}$

$\sum P(x) = 1$

Req. $E(x) = \displaystyle\sum_{i=1}^{n} x_i P(x_i)$

$= 0 + \frac{50 \times 2}{9} + \frac{100}{3} - \frac{150 \times 8}{27}$

$= 0$


---

## Q7 · Differential Equations · OK · PDF page 31

If a curve passes through the point $(1, -2)$ and has slope of the tangent at any point $(x, y)$ on it as $\frac{x^2 - 2y}{x}$, then the curve also passes through the point :

- **(A)** $(-1, 2)$
- **(B)** $(-\sqrt{2}, 1)$
- **(C)** $(\sqrt{3}, 0)$ ✅
- **(D)** $(3, 0)$

**Answer:** C

**Solution:**

$\dfrac{dy}{dx} = \dfrac{x^2 - 2y}{x}$

$\dfrac{dy}{dx} + \left(\dfrac{2}{x}\right)y = x$

I.F. $= e^{\int \frac{2}{x}dx} = e^{2\ln x} = x^2$

$y \cdot x^2 = \int x^2 \cdot x\, dx + C$

$y \cdot x^2 = \dfrac{x^4}{4} + C$ $\qquad \ldots$(i)

curve passes through $(1, -2)$

$-2 \times 1^2 = \dfrac{1}{4} + c$

$c = -2 - \dfrac{1}{4} = \dfrac{-9}{4}$

$y \cdot x^2 = \dfrac{x^4}{4} - \dfrac{9}{4}$

$4x^2 y = x^4 - 9$

which satisfy $(\sqrt{3}, 0)$


---

## Q8 · Integrals · OK · PDF page 32

The integral $\displaystyle\int_1^e \left\{\left(\frac{x}{e}\right)^{2x} - \left(\frac{e}{x}\right)^x\right\} \log_e x\, dx$ is equal to :

- **(A)** $-\dfrac{1}{2} + \dfrac{1}{e} - \dfrac{1}{2e^2}$
- **(B)** $\dfrac{3}{2} - e - \dfrac{1}{2e^2}$ ✅
- **(C)** $\dfrac{1}{2} - e - \dfrac{1}{e^2}$
- **(D)** $\dfrac{3}{2} - \dfrac{1}{e} - \dfrac{1}{2e^2}$

**Answer:** B

**Solution:**

$\displaystyle\int_1^e \left(\left(\frac{x}{e}\right)^{2x} - \left(\frac{e}{x}\right)^x\right) \log x \cdot dx$

$= \displaystyle\int_1^e \left(\frac{x}{e}\right)^{2x} \log_e x \cdot dx - \int_1^e \left(\frac{e}{x}\right)^x \log_e x \cdot dx$

put $\left(\dfrac{x}{e}\right)^{2x} = u$ ; put $\left(\dfrac{e}{x}\right)^x = v$

$= \dfrac{1}{2}\displaystyle\int_{(1/e)^2}^{1} du + \int_e^1 dv$

$= \dfrac{1}{2}(u)_{1/e^2}^{1} + (v)_e^1$

$= \dfrac{1}{2}\left(1 - \dfrac{1}{e^2}\right) + 1 - e$

$= \dfrac{3}{2} - \dfrac{1}{2e^2} - e$


---

## Q9 · Trigonometric Functions · OK · PDF page 32

If $\sin^4\alpha + 4\cos^4\beta + 2 = 4\sqrt{2}\,\sin\alpha\cos\beta$ ; $\alpha, \beta \in [0, \pi]$, then $\cos(\alpha + \beta) - \cos(\alpha - \beta)$ is equal to :

- **(A)** $-\sqrt{2}$ ✅
- **(B)** 0
- **(C)** $-1$
- **(D)** $\sqrt{2}$

**Answer:** A

**Solution:**

A.M. $\ge$ G.M.

$\dfrac{\sin^4\alpha + 4\cos^4\beta + 1 + 1}{4} \ge (\sin^4\alpha \cdot 4\cos^4\beta \cdot 1 \cdot 1)^{1/4}$

$\sin^4\alpha + 4\cos^4\beta + 2 \ge 4\sqrt{2}\,\sin\alpha\cos\beta$

Note it is given that $\sin^4\alpha + 4\cos^4\beta + 2 = 4\sqrt{2}\,\sin\alpha\cos\beta$

Hence A.M. = G.M.

Can be possible when $\sin^4\alpha = 1 = 4\cos^4\beta$

$\sin\alpha = 1$, $\alpha = \dfrac{\pi}{2}$

$\cos\beta = \pm\dfrac{1}{\sqrt{2}}$, $\sin\beta = \dfrac{1}{\sqrt{2}}$, $\beta \in [0, \pi]$

Now, $\cos(\alpha + \beta) - \cos(\alpha - \beta) = -2\sin\alpha\sin\beta$

$= -2 \times 1 \times \dfrac{1}{\sqrt{2}} = -\sqrt{2}$


---

## Q10 · Conic Sections · OK · PDF page 33

If a circle of radius R passes through the origin O and intersects the coordinates axes at A and B, then the locus of the foot of perpendicular from O on AB is :

- **(A)** $(x^2 + y^2)^2 = 4R^2x^2y^2$
- **(B)** $(x^2 + y^2)(x + y) = R^2xy$
- **(C)** $(x^2 + y^2)^2 = 4Rx^2y^2$
- **(D)** $(x^2 + y^2)^3 = 4R^2x^2y^2$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-01-12-s2-mat-q10/1.png" alt="a circle through the origin O cutting the positive x-axis at A and the positive y-axis at B; the chord AB is drawn, and P(h, k) is the foot of the perpendicular from O to AB, with a right-angle mark at P">

Equation of OP is

$y - k = -\dfrac{h}{k}(x - h)$

$hx + ky = h^2 + k^2$

$OA = \dfrac{h^2 + k^2}{h}$, $OB = \dfrac{h^2 + k^2}{k}$

Now, $OA^2 + OB^2 = AB^2$

$\dfrac{(h^2 + k^2)^2}{h^2} + \dfrac{(h^2 + k^2)^2}{k^2} = 4R^2$

$(x^2 + y^2)^3 = 4R^2x^2y^2$


---

## Q11 · Integrals · OK · PDF page 33

The integral $\displaystyle\int \frac{3x^{13} + 2x^{11}}{(2x^4 + 3x^2 + 1)^4}\,dx$ is equal to : (where C is a constant of integration)

- **(A)** $\dfrac{x^{12}}{6(2x^4 + 3x^2 + 1)^3} + C$ ✅
- **(B)** $\dfrac{x^4}{6(2x^4 + 3x^2 + 1)^3} + C$
- **(C)** $\dfrac{x^{12}}{(2x^4 + 3x^2 + 1)^3} + C$
- **(D)** $\dfrac{x^4}{(2x^4 + 3x^2 + 1)^3} + C$

**Answer:** A

**Solution:**

$\displaystyle\int \frac{3x^{13} + 2x^{11}}{(2x^4 + 3x^2 + 1)^4}\,dx$

$= \displaystyle\int \frac{(3x^{13} + 2x^{11})}{(x^4)^4\left(2 + \frac{3}{x^2} + \frac{1}{x^4}\right)^4}\,dx$

$= \displaystyle\int \frac{3x^{-3} + 2x^{-5}}{(2 + 3x^{-2} + x^{-4})^4}\,dx$

$= -\dfrac{1}{2}\displaystyle\int \frac{dt}{t^4}$ $\qquad$ Put $t = 2 + 3x^{-2} + x^{-4}$

$\dfrac{dt}{dx} = 0 - 6x^{-3} - 4x^{-5}$

$\dfrac{dt}{-2} = (3x^{-3} + 2x^{-5})\,dx$

$= -\dfrac{1}{2}\displaystyle\int t^{-4}\,dt$

$= -\dfrac{1}{2}\dfrac{t^{-3}}{-3} + C$

$= \dfrac{1}{6t^3}$

$= \dfrac{1}{6\left(2 + \frac{3}{x^2} + \frac{1}{x^4}\right)^3} + C$

$= \dfrac{x^{12}}{6(2x^4 + 3x^2 + 1)^3} + C$


---

## Q12 · Conic Sections · OK · PDF page 34

Let S and S' be the foci of an ellipse and B be any one of the extremities of its minor axis. If $\Delta S'BS$ is a right angled triangle with right angle at B and area $(\Delta S'BS) = 8$ sq. units, then the length of a latus rectum of the ellipse is :

- **(A)** 2
- **(B)** $4\sqrt{2}$
- **(C)** 4 ✅
- **(D)** $2\sqrt{2}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2019-01-12-s2-mat-q12/1.png" alt="an ellipse centred at O with foci S'(-ae, 0) and S(ae, 0) on the x-axis and the end of the minor axis B(0, b) on the y-axis; dashed lines join B to S' and S, with a right-angle mark at B">

$\because \angle SBS' = 90^\circ$

$\therefore \angle BS'O = 45^\circ$

$\tan 45^\circ = \dfrac{b}{ae}$

$b = ae$

$\therefore b^2 = a^2 - a^2e^2$

$a^2e^2 = a^2 - a^2e^2$

$e = \dfrac{1}{\sqrt{2}}$

Now area $\Delta SS'B = 8$

$\dfrac{1}{2} \times 2ae \cdot b = 8$

$(ae)^2 = 8$

$ae = 2\sqrt{2}$

$a = 4$

$\therefore b = 2\sqrt{2}$

Length of L.R. $= \dfrac{2b^2}{a} = \dfrac{2 \times 8}{4} = 4$


---

## Q13 · Sets · OK · PDF page 35

Let Z be the set of integers. If $A = \{x \in Z : 2^{(x+2)(x^2 - 5x + 6)} = 1\}$ and $B = \{x \in Z : -3 \lt 2x - 1 \lt 9\}$, then the number of subsets of the set $A \times B$, is :

- **(A)** $2^{12}$
- **(B)** $2^{18}$
- **(C)** $2^{10}$
- **(D)** $2^{15}$ ✅

**Answer:** D

**Solution:**

$A = \{x \in Z : 2^{(x+2)(x^2 - 5x + 6)} = 1\}$

$(x + 2)(x^2 - 5x + 6) = 0$

$(x + 2)(x - 2)(x - 3) = 0$

$x = -2, 2, 3$

$A = \{-2, 2, 3\}$

$B = \{x \in Z : -3 \lt 2x - 1 \lt 9\}$

$-3 \lt 2x - 1 \lt 9$

$-2 \lt 2x \lt 10$

$-1 \lt x \lt 5$

$B = \{0, 1, 2, 3, 4\}$

$A \times B$ has 15 elements so number of subset of $A \times B$ is $2^{15}$


---

## Q14 · Three Dimensional Geometry · OK · PDF page 35

Let S be the set of all real values of $\lambda$ such that a plane passing through the points $(-\lambda^2, 1, 1)$, $(1, -\lambda^2, 1)$ and $(1, 1, -\lambda^2)$ also passes through the point $(-1, -1, 1)$. Then S is equal to :

- **(A)** $\{1, -1\}$
- **(B)** $\{3, -3\}$
- **(C)** $\{\sqrt{3}\}$
- **(D)** $\{\sqrt{3}, -\sqrt{3}\}$ ✅

**Answer:** D

**Solution:**

All four points are coplanar so

$A(-\lambda^2, 1, 1)$ $\quad B(1, -\lambda^2, 1)$ $\quad C(1, 1, -\lambda^2)$ $\quad D(-1, -1, 1)$

$[\overrightarrow{AB}\ \overrightarrow{AC}\ \overrightarrow{AD}] = 0$

$\begin{vmatrix} 1 + \lambda^2 & 1 + \lambda^2 & 0 \\ 1 + \lambda^2 & 0 & -(\lambda^2 + 1) \\ \lambda^2 - 1 & -2 & 0 \end{vmatrix} = 0$

$-(1 + \lambda^2) \cdot 2(1 + \lambda^2) + (1 + \lambda^2)(\lambda^2 + 1)(\lambda^2 - 1) = 0$

$(1 + \lambda^2)^2(-2 + \lambda^2 - 1) = 0$

$(1 + \lambda^2)^2(\lambda^2 - 3) = 0$

$\lambda = \pm\sqrt{3}$


---

## Q15 · Application of Derivatives · OK · PDF page 35

If the function f given by $f(x) = x^3 - 3(a - 2)x^2 + 3ax + 7$, for some $a \in R$ is increasing in (0, 1] and decreasing in [1, 5), then a root of the equation, $\dfrac{f(x) - 14}{(x - 1)^2} = 0$ $(x \ne 1)$ is :

- **(A)** $-7$
- **(B)** 5
- **(C)** 7 ✅
- **(D)** 6

**Answer:** C

**Solution:**

$f(x) = x^3 - 3(a - 2)x^2 + 3ax + 7$

$f'(x) = 3x^2 - 6(a - 2)x + 3a \ge 0$, $x \in [0, 1]$

also $f'(x) \le 0$, $x \in [1, 5]$

hence $f'(x) = 0$ at $x = 1$

$f'(x) = 3x^2 - 6(a - 2)x + 3a$

$f'(1) = 3 - 6(a - 2) + 3a = 0$

$= 1 - 2a + 4 + a = 0$

$\Rightarrow a = 5$

at $a = 5$

$f(x) = x^3 - 9x^2 + 15x + 7$

$f(x) - 14 = x^3 - 9x^2 + 15x - 7$

$= (x - 1)^2(x - 7)$

$\dfrac{f(x) - 14}{(x - 1)^2} = x - 7$

Root of equation $x = 7$


---

## Q16 · Integrals · OK · PDF page 36

$\displaystyle\lim_{n \to \infty}\left(\frac{n}{n^2 + 1^2} + \frac{n}{n^2 + 2^2} + \frac{n}{n^2 + 3^2} + \ldots + \frac{1}{5n}\right)$ is equal to :

- **(A)** $\tan^{-1}(2)$ ✅
- **(B)** $\tan^{-1}(3)$
- **(C)** $\dfrac{\pi}{4}$
- **(D)** $\dfrac{\pi}{2}$

**Answer:** A

**Solution:**

$\displaystyle\lim_{n \to \infty} \sum_{r=1}^{2n} \frac{n}{n^2 + r^2}$

$= \displaystyle\lim_{n \to \infty} \sum_{r=1}^{2n} \frac{n}{n^2\left(1 + \frac{r^2}{n^2}\right)}$

$= \displaystyle\int_0^2 \frac{dx}{(1 + x^2)} = [\tan^{-1}x]_0^2 = \tan^{-1}2$


---

## Q17 · Probability · OK · PDF page 36

In a class of 60 students, 40 opted for NCC, 30 opted for NSS and 20 opted for both NCC and NSS. If one of these students is selected at random, then the probability that the students selected has opted neither for NCC nor for NSS is :

- **(A)** $\dfrac{1}{3}$
- **(B)** $\dfrac{1}{6}$ ✅
- **(C)** $\dfrac{2}{3}$
- **(D)** $\dfrac{5}{6}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-01-12-s2-mat-q17/1.png" alt="a Venn diagram in a rectangle with two overlapping circles A and B; the part of A alone is marked 20, the overlap is marked 20 and the part of B alone is marked 10">

A opted NCC

B opted NSS

$P(\text{neither A nor B}) = \dfrac{10}{60} = \dfrac{1}{6}$


---

## Q18 · Determinants · OK · PDF page 37

If $A = \begin{bmatrix} 1 & \sin\theta & 1 \\ -\sin\theta & 1 & \sin\theta \\ -1 & -\sin\theta & 1 \end{bmatrix}$; then for all $\theta \in \left(\frac{3\pi}{4}, \frac{5\pi}{4}\right)$, det (A) lies in the interval :

- **(A)** $\left(\dfrac{3}{2}, 3\right]$ ✅
- **(B)** $\left(0, \dfrac{3}{2}\right]$
- **(C)** $\left[\dfrac{5}{2}, 4\right)$
- **(D)** $\left(1, \dfrac{5}{2}\right]$

**Answer:** A

**Solution:**

$|A| = 2(1 + \sin^2\theta)$ ; $\theta \in \left[\dfrac{3\pi}{4}, \dfrac{5\pi}{4}\right]$

$\sin^2\theta \in \left[0, \dfrac{1}{2}\right]$

$2\left(1 + \left[0, \dfrac{1}{2}\right]\right)$

$2\left[1, \dfrac{3}{2}\right]$

$\det A \in [2, 3]$


---

## Q19 · Complex Numbers and Quadratic Equations · OK · PDF page 37

Let $z_1$ and $z_2$ be two complex numbers satisfying $|z_1| = 9$ and $|z_2 - 3 - 4i| = 4$. Then the minimum value of $|z_1 - z_2|$ is :

- **(A)** 0 ✅
- **(B)** 1
- **(C)** 2
- **(D)** $\sqrt{2}$

**Answer:** A

**Solution:**

$|z_1| = 9$

$x^2 + y^2 = 81$

$|z_2 - 3i - 4| = 4$

$(x - 3)^2 + (y - 4)^2 = 16$

$C_1C_2 = \sqrt{3^2 + 4^2} = 5$

$r_1 = 9$

$r_2 = 4$

$C_1C_2 = r_1 - r_2$

Internal touching.


---

## Q20 · Binomial Theorem · OK · PDF page 37

If ${}^nC_4$, ${}^nC_5$ and ${}^nC_6$ are in A.P., then n can be :

- **(A)** 11
- **(B)** 12
- **(C)** 9
- **(D)** 14 ✅

**Answer:** D

**Solution:**

$2\,{}^nC_5 = {}^nC_4 + {}^nC_6$

$\Rightarrow \dfrac{2 \times n!}{(n - 1)!\,5!} = \dfrac{n!}{4!\,(n - 4)!} + \dfrac{n!}{6!\,(n - 6)!}$

$\Rightarrow \dfrac{2}{5(n - 5)} = \dfrac{1}{(n - 4)(n - 5)} + \dfrac{1}{30}$

$\Rightarrow n^2 - 21n + 98 = 0$

$\Rightarrow n = 14$ and $n = 7$


---

## Q21 · Trigonometric Functions · OK · PDF page 38

If the angle of elevation of a cloud from a point P which is 25 m above a lake be $30^\circ$ and the angle of depression of reflection of the cloud in the lake from P be $60^\circ$, then the height of the cloud (in meters) from the surface of the lake is :

- **(A)** 45
- **(B)** 42
- **(C)** 50 ✅
- **(D)** 60

**Answer:** C

> ⚠️ The printed working ends at h = 25 (the height of the cloud above P's level); the height from the lake surface is h + 25 = 50 m, option (3). The printed '+ 5' in the line before '(sqrt 3)(sqrt 3 h) = h + 50' was corrected to '+ 50'.

**Solution:**

$\tan 30^\circ = \dfrac{h}{x}$

<img src="images/jeemain-2019-01-12-s2-mat-q21/1.png" alt="point P is 25 m above the lake surface, level with M on the vertical through the cloud C; the cloud is h above M, N is the foot of that vertical on the lake surface, MN is 25 m, and the reflection of the cloud lies a further h + 25 below N; the elevation of C from P is 30 degrees and the depression of the reflection from P is 60 degrees, shown by a dashed line">

$x = \sqrt{3}\,h$ $\qquad \ldots$(1)

$\tan 60^\circ = \dfrac{h + 50}{x}$

$\sqrt{3}\,x = h + 50$

$\sqrt{3}(\sqrt{3}\,h) = h + 50$

$h = 25$


---

## Q22 · Continuity and Differentiability · OK · PDF page 38

Let f be a differentiable function such that $f(1) = 2$ and $f'(x) = f(x)$ for all $x \in R$. If $h(x) = f(f(x))$, then $h'(1)$ is equal to :

- **(A)** $4e$ ✅
- **(B)** $2e^2$
- **(C)** $4e^2$
- **(D)** $2e$

**Answer:** A

**Solution:**

$f'(x) = f(x)$

$\ln(f(x)) = x + c$

$f(x) = e^{x + c}$

$f(x) = ke^x$

$f(1) = k \cdot e^1$

$2 = k \cdot e$

$k = 2/e$

$f(x) = ke^x$

$f'(x) = k \cdot e^x$

$h'(x) = f'(f(x)) \cdot f'(x)$

$h'(1) = f'(f(1)) \cdot f'(1)$

$= f'(2) \cdot \left(\dfrac{2}{e} \times e\right)$

$= \dfrac{2}{e} \cdot e^2 \cdot 2 = 4e$


---

## Q23 · Three Dimensional Geometry · OK · PDF page 39

If an angle between the line, $\dfrac{x + 1}{2} = \dfrac{y - 2}{1} = \dfrac{z - 3}{-2}$ and the plane, $x - 2y - kz = 3$ is $\cos^{-1}\left(\dfrac{2\sqrt{2}}{3}\right)$, then a value of k is :

- **(A)** $\sqrt{\dfrac{3}{5}}$
- **(B)** $-\dfrac{5}{3}$
- **(C)** $-\dfrac{3}{5}$
- **(D)** $\sqrt{\dfrac{5}{3}}$ ✅

**Answer:** D

**Solution:**

Direction ratio of line are $2, 1, -2$

Normal vector of plane is $\hat{i} - 2\hat{j} - k\hat{k}$

$\sin\alpha = \dfrac{(2\hat{i} - \hat{j} - 2\hat{k}) \cdot (\hat{i} - 2\hat{j} - k\hat{k})}{3\sqrt{1 + 4 + k^2}}$

$\sin\alpha = \dfrac{2k}{3\sqrt{k^2 + 5}}$ $\qquad \ldots$(1)

$\cos\alpha = \dfrac{2\sqrt{2}}{3}$ $\qquad \ldots$(2)

Squaring and add

$1 = \dfrac{4k^2}{9(k^2 + 5)} + \dfrac{4 \times 2}{9}$

$9k^2 + 45 = 4k^2 + 8(k^2 + 5)$

$k^2 = \dfrac{5}{3}$

$k = \sqrt{\dfrac{5}{3}}$


---

## Q24 · Straight Lines · OK · PDF page 39

If a straight line passing through the point P($-3$, 4) is such that its intercepted portion between the coordinate axes is bisected at P, then its equation is :

- **(A)** $x - y + 7 = 0$
- **(B)** $4x - 3y + 24 = 0$ ✅
- **(C)** $4x + 3y = 0$
- **(D)** $3x - 4y + 25 = 0$

**Answer:** B

**Solution:**

$a/2 = -3 \Rightarrow a = -6$

$b/2 = 4 \Rightarrow b = 8$

<img src="images/jeemain-2019-01-12-s2-mat-q24/1.png" alt="a line cutting the y-axis at (0, b) and the x-axis at (a, 0), with the point (-3, 4) marked as the midpoint of the intercepted segment, and the origin O">

$\dfrac{x}{-6} + \dfrac{y}{8} = 1$

$\dfrac{-4x + 3y}{24} = 1$

$-4x + 3y = 24$

$4x - 3y = -24$

$4x - 3y + 24 = 0$


---

## Q25 · Vector Algebra · OK · PDF page 40

Let $\vec{a}, \vec{b}$ and $\vec{c}$ be three unit vectors, out of which vectors $\vec{b}$ and $\vec{c}$ are non-parallel. If $\alpha$ and $\beta$ are the angles which vector $\vec{a}$ makes with vectors $\vec{b}$ and $\vec{c}$ respectively and $\vec{a} \times (\vec{b} \times \vec{c}) = \dfrac{1}{2}\vec{b}$, then $|\alpha - \beta|$ is equal to :

- **(A)** $90^\circ$
- **(B)** $30^\circ$ ✅
- **(C)** $45^\circ$
- **(D)** $60^\circ$

**Answer:** B

**Solution:**

$(\vec{a} \cdot \vec{c})\vec{b} - (\vec{a} \cdot \vec{b})\vec{c} = \dfrac{1}{2}\vec{b}$

$\left(\vec{a} \cdot \vec{c} - \dfrac{1}{2}\right)\vec{b} - (\vec{a} \cdot \vec{b})\vec{c} = 0$

$\vec{a} \cdot \vec{c} = \dfrac{1}{2}$

$\cos\theta = \dfrac{1}{2}$

$\theta = \pi/3$

$\vec{a} \cdot \vec{b} = 0$

$\cos\theta = 0$

$\theta = \dfrac{\pi}{2}$

$|\alpha - \beta| = \left|\dfrac{\pi}{2} - \dfrac{\pi}{3}\right| = \dfrac{\pi}{6}$


---

## Q26 · Statistics · OK · PDF page 40

The mean and the variance of five observations are 4 and 5.20, respectively. If three of the observations are 3, 4 and 4 ; then the absolute value of the difference of the other two observations, is :

- **(A)** 1
- **(B)** 7 ✅
- **(C)** 3
- **(D)** 5

**Answer:** B

**Solution:**

$\dfrac{3 + 4 + 4 + x + y}{5} = 4$

$11 + x + y = 20$

$x + y = 9$

$\dfrac{1}{5}(9 + 16 + 16 + x^2 + y^2) - 16 = 5.2$

$41 + x^2 + y^2 = 106$

$x^2 + y^2 = 65$

$(x + y)^2 - 2xy = 65$

$81 - 65 = 2xy$

$xy = 8$

$(x - y)^2 = x^2 + y^2 - 2xy$

$= 65 - 2 \times 8 = 49$

$\therefore |x - y| = 7$


---

## Q27 · Application of Derivatives · OK · PDF page 41

The tangent to the curve $y = x^2 - 5x + 5$, parallel to the line $2y = 4x + 1$, also passes through the point :

- **(A)** $\left(\dfrac{1}{4}, \dfrac{7}{2}\right)$
- **(B)** $\left(-\dfrac{1}{8}, 7\right)$
- **(C)** $\left(\dfrac{7}{2}, \dfrac{1}{4}\right)$
- **(D)** $\left(\dfrac{1}{8}, -7\right)$ ✅

**Answer:** D

**Solution:**

$\dfrac{dy}{dx} = 2x - 5\Big|_{x = x_1} = 2$

$2x_1 = 7 \Rightarrow x_1 = \dfrac{7}{2}$

$y_1 = \dfrac{49}{4} - \dfrac{35}{2} + 5$

$= \dfrac{49 - 70 + 20}{4} = -\dfrac{1}{4}$

$y + \dfrac{1}{4} = 2\left(x - \dfrac{7}{2}\right)$ $\qquad \left(\dfrac{7}{2}, -\dfrac{1}{4}\right)$

$4y + 1 = 8x - 28 \Rightarrow 8x - 4y - 29 = 0$

Now check options $x = \dfrac{1}{8}, y = -7$


---

## Q28 · Determinants · OK · PDF page 41

The set of all values of $\lambda$ for which the system of linear equations

$x - 2y - 2z = \lambda x$

$x + 2y + z = \lambda y$

$-x - y = \lambda z$

has a non-trivial solutions :

- **(A)** is an empty set
- **(B)** contains more than two elements
- **(C)** is a singleton ✅
- **(D)** contains exactly two elements

**Answer:** C

**Solution:**

$\begin{vmatrix} \lambda - 1 & 2 & 2 \\ 1 & 2 - \lambda & 1 \\ 1 & 1 & \lambda \end{vmatrix} = 0$

$(\lambda - 1)(2\lambda - \lambda^2 - 1) - 2(\lambda - 1) + 2(1 - 2 + \lambda) = 0$

$= (\lambda - 1)^3 = 0$

$\lambda = 1$ is a singleton


---

## Q29 · Complex Numbers and Quadratic Equations · OK · PDF page 42

The number of integral values of m for which the quadratic expression, $(1 + 2m)x^2 - 2(1 + 3m)x + 4(1 + m)$, $x \in R$, is always positive, is :

- **(A)** 7 ✅
- **(B)** 8
- **(C)** 3
- **(D)** 6

**Answer:** A

**Solution:**

$(1 + 2m)x^2 - 2(1 + 3m)x + 4(1 + m)$ is always positive, hence

$2m + 1 \gt 0$ and $D \lt 0$

$m \gt -1/2$

$4(1 + 3m)^2 - 4(1 + 2m)\,4(1 + m) \lt 0$

$m^2 - 6m - 3 \lt 0$

$3 - \sqrt{12} \lt m \lt 3 + \sqrt{12}$

Integral value of $m = \{0, 1, 2, 3, 4, 5, 6\}$


---

## Q30 · Binomial Theorem · OK · PDF page 42

The total number of irrational terms in the binomial expansion of $(7^{1/5} - 3^{1/10})^{60}$ is :

- **(A)** 54 ✅
- **(B)** 55
- **(C)** 49
- **(D)** 48

**Answer:** A

**Solution:**

General term $T_{r+1} = {}^{60}C_r \cdot 7^{\frac{60 - r}{5}} \cdot 3^{\frac{r}{10}}$

For rational term

$r = 0, 10, 20, 30, 40, 50, 60$

No. of rational terms = 7

Number of irrational terms = 54
