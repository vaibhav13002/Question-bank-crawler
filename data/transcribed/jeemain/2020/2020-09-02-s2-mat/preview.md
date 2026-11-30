# 2 Sep 2020 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-02-s2/resonance_Mathematics.pdf`


---

## Q1 · Sequences and Series · OK · PDF page 3

Let S be the sum of the first 9 term of the series : $\{x + ka\} + \{x^2 + (k + 2)a\} + \{x^3 + (k + 4)a\} + \{x^4 + (k + 6)a\} + \ldots$ where $a \ne 0$ and $x \ne 1$.

If $S = \frac{x^{10} - x + 45a(x - 1)}{x - 1}$, then k is equal to

- **(A)** -3 ✅
- **(B)** 1
- **(C)** -5
- **(D)** 3

**Answer:** A

**Solution:**

$\frac{x(x^9 - 1)}{(x - 1)} + a \cdot \frac{9}{2}[2k + 8 \cdot 2] = \frac{x^{10} - x + 9a(k + 8)(x - 1)}{(x - 1)}$

so $45 = 9(k + 8) \Rightarrow k = -3$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 3

The imaginary part of $\left(3 + 2\sqrt{-54}\right)^{\frac{1}{2}} - \left(3 - 2\sqrt{-54}\right)^{\frac{1}{2}}$ can be

- **(A)** $\sqrt{-6}$
- **(B)** $\sqrt{6}$
- **(C)** $-2\sqrt{6}$ ✅
- **(D)** 6

**Answer:** C

**Solution:**

$\left|3 + 2\sqrt{-54}\right| = \sqrt{9 + 216} = 15$

$\Rightarrow \left(3 + 2\sqrt{-54}\right)^{1/2} = \pm\left(\sqrt{\frac{15 + 3}{2}} + i\sqrt{\frac{15 - 3}{2}}\right)$

$= \pm\left(3 + i\sqrt{6}\right)$

and $\left(3 - 2\sqrt{-54}\right)^{1/2} = \pm\left(3 - i\sqrt{6}\right)$

Hence $\left\{\left(3 + 2\sqrt{-54}\right)^{1/2} - \left(3 - 2\sqrt{-54}\right)^{1/2}\right\}$

$= \pm 2i\sqrt{6}$ or $\pm 6$

Hence imaginary part $= \pm 2\sqrt{6}$


---

## Q3 · Three Dimensional Geometry · OK · PDF page 3

A plane passing through the point $(3, 1, 1)$ contains two lines whose direction ratios are $1, -2, 2$ and $2, 3, -1$ respectively. If this plane also passes through the point $(\alpha, -3, 5)$, then $\alpha$ is equal to

- **(A)** 5 ✅
- **(B)** 10
- **(C)** -5
- **(D)** -10

**Answer:** A

**Solution:**

Plane is $a(x - 3) + b(y - 1) + c(z - 1) = 0$

dr's lines are $(1, -2, 2) + (2, 3, -1)$ $\therefore$ dr's of normal of plane $(4, -5, -7)$

$\therefore$ plane is $4x - 5y - 7z = 0$

$(\alpha, -3, 5)$ lies on plane

$\therefore \alpha = 5$


---

## Q4 · Application of Derivatives · OK · PDF page 4

The equation of the normal to the curve $y = (1 + x)^{2y} + \cos^2(\sin^{-1}x)$ at $x = 0$ is :

- **(A)** $y = 4x + 2$
- **(B)** $y + 4x = 2$
- **(C)** $x + 4y = 8$ ✅
- **(D)** $2y + x = 4$

**Answer:** C

**Solution:**

$y = (1 + x)^{2y} + \cos^2(\sin^{-1}x)$

$x = 0,\ y = 2$

$y = e^{2y\ln(1 + x)} + (1 - x^2)$

$\frac{dy}{dx} = e^{2y\ln(1 + x)}\left\{\frac{2y}{1 + x} + \ln(1 + x) \cdot 2y'\right\} - 2x$

$y' = \left(\frac{2 \times 2}{1 + 0} + 0\right)$

$y' = 4$

$y - 2 = -\frac{1}{4}(x - 0)$

$4y - 8 = -x$

$x + 4y = 8$


---

## Q5 · Limits and Derivatives · OK · PDF page 4

$\lim_{x \to 0}\left(\tan\left(\frac{\pi}{4} + x\right)\right)^{1/x}$ is equal to

- **(A)** 2
- **(B)** 1
- **(C)** e
- **(D)** $e^2$ ✅

**Answer:** D

**Solution:**

$e^{\lim_{x \to 0}\frac{1}{x}\left(\tan\left(\frac{\pi}{4} + x\right) - 1\right)} = e^{\lim_{x \to 0}\frac{1}{x}\left(\frac{1 + \tan x}{1 - \tan x} - 1\right)} \Rightarrow e^{\lim_{x \to 0}\frac{2\tan x}{x(1 - \tan x)}} = e^{\lim_{x \to 0}\left(\frac{\tan x}{x}\right)\left(\frac{2}{1 - \tan x}\right)}$

$\Rightarrow e^{(1)\left(\frac{2}{1 - 0}\right)} = e^2$


---

## Q6 · Conic Sections · OK · PDF page 4

For some $\theta \in \left(0, \frac{\pi}{2}\right)$, if the eccentricity of the hyperbola, $x^2 - y^2\sec^2\theta = 10$ is $\sqrt{5}$ times the eccentricity of the ellipse, $x^2\sec^2\theta + y^2 = 5$, then the length of the latus rectum of the ellipse, is

- **(A)** $\frac{2\sqrt{5}}{3}$
- **(B)** $2\sqrt{6}$
- **(C)** $\frac{4\sqrt{5}}{3}$ ✅
- **(D)** $\sqrt{30}$

**Answer:** C

**Solution:**

$\frac{x^2}{10} - \frac{y^2}{10\cos^2\theta} = 1 \Rightarrow e_H = \sqrt{1 + \cos^2\theta}$ and $\frac{x^2}{5\cos^2\theta} + \frac{y^2}{5} = 1 \Rightarrow e_E = \sqrt{1 - \cos^2\theta} = \sin\theta$

as given $e_H = \sqrt{5}\,e_E$

$\Rightarrow 1 + \cos^2\theta = 5\sin^2\theta \Rightarrow \cos^2\theta = 2/3$

Now length of L.R. of ellipse $= \frac{10\cos^2\theta}{\sqrt{5}} = \frac{20}{3\sqrt{5}} = \frac{4\sqrt{5}}{3}$


---

## Q7 · Sets · OK · PDF page 4

Which of the following is a tautology ?

- **(A)** $(\sim p) \wedge (p \vee q) \to q$ ✅
- **(B)** $(q \to p) \vee \sim(p \to q)$
- **(C)** $(\sim q) \vee (p \wedge q) \to q$
- **(D)** $(p \to q) \wedge (q \to p)$

**Answer:** A

**Solution:**

(i) $\sim p \wedge (p \vee q) \to q$

$(\sim p \wedge p) \vee (\sim p \wedge q) \to q$

$C \vee (\sim p \wedge q) \to q$

$(\sim p \wedge q) \to q$

$\sim(\sim p \wedge q) \vee q$

$= (p \vee \sim q) \vee q = p \vee t = t$

(iii) $(\sim q) \vee (p \wedge q) \to q$ &emsp; use $\sim(p \to q) = p \wedge \sim q \Rightarrow p \to q = \sim p \vee q$

$= (\sim q \vee p) \wedge (\sim q \vee q) \to q$

$= (\sim q \vee p) \to q$

$= (q \wedge \sim p) \vee q$

$= q$

(ii) and (iv)

<table><tr><th>p</th><th>q</th><th>p→q</th><th>q→p</th><th>~(p→q)</th><th>(p→q)∧(q→p)</th><th>(q→p)∨~(p→q)</th></tr><tr><td>T</td><td>T</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td></tr><tr><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td></tr><tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td></tr><tr><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr></table>


---

## Q8 · Probability · OK · PDF page 5

Let $E^C$ denote the complement of an event E. Let $E_1, E_2$ and $E_3$ be any pairwise independent events with $P(E_1) \gt 0$ and $P(E_1 \cap E_2 \cap E_3) = 0$ then $\left(E_2^C \cap E_3^C / E_1\right)$ is equal to

- **(A)** $P(E_3^C) - P(E_2)$ ✅
- **(B)** $P(E_3^C) - P(E_2^C)$
- **(C)** $P(E_3) - P(E_2^C)$
- **(D)** $P(E_2^C) + P(E_3)$

**Answer:** A

> ⚠️ The printed question has $E_3^C \cap E_3^C$; it is corrected to $E_2^C \cap E_3^C$, as the solution uses B and C for E2 and E3.

**Solution:**

$P((B^C \cap C^C)/A) = \frac{P(A \cap (B^C \cap C^C))}{P(A)}$

$= \frac{P(A) - \{P(A \cap B) + P(A \cap C) - P(A \cap B \cap C)\}}{P(A)}$

$= \frac{P(A) - P(A) \cdot P(B) - P(A) \cdot P(C) + 0}{P(A)}$

$= 1 - P(B) - P(C)$

$= P(C^C) - P(B)$ or $P(B^C) - P(C)$


---

## Q9 · Determinants · OK · PDF page 5

Let $A = \{x = (x, y, z)^T : PX = 0 \text{ and } x^2 + y^2 + z^2 = 1\}$, where $P = \begin{bmatrix} 1 & 2 & 1 \\ -2 & 3 & -4 \\ 1 & 9 & -1 \end{bmatrix}$ then the set A :

- **(A)** is a singleton.
- **(B)** contains more than two elements
- **(C)** contains exactly two elements ✅
- **(D)** is an empty set.

**Answer:** C

**Solution:**

$\because |P| = 0$

$\therefore$ system of equations

$x + 2y + z = 0$

$2x - 3y + 4z = 0$

$x + 9y - z = 0$ has

infinitely many solution let $z = k \in R$

then $x = -\frac{11k}{7},\ y = \frac{2k}{7},\ z = k$

but $x^2 + y^2 + z^2 = 1$

$\therefore k = \pm\frac{7}{\sqrt{174}}$

$\therefore$ two solutions only


---

## Q10 · Differential Equations · OK · PDF page 6

If a curve $y = f(x)$, passing through the point $(1, 2)$, is the solution of the differential equation, $2x^2dy = (2xy + y^2)dx$, then $f\left(\frac{1}{2}\right)$ is equal to

- **(A)** $\frac{1}{1 - \log_e 2}$
- **(B)** $1 + \log_e 2$
- **(C)** $\frac{1}{1 + \log_e 2}$ ✅
- **(D)** $\frac{-1}{1 + \log_e 2}$

**Answer:** C

**Solution:**

$\frac{dy}{dx} = \frac{y}{x} + \frac{y^2}{2x^2} \Rightarrow y^{-2}\frac{dy}{dx} - \frac{1}{y} \cdot \frac{1}{x} = \frac{1}{2x^2}$

Put $-\frac{1}{y} = t \Rightarrow \frac{1}{y^2}\frac{dy}{dx} = \frac{dt}{dx} \Rightarrow \frac{dt}{dx} + \left(\frac{1}{x}\right)t = \frac{1}{2x^2}$

Linear differential equation

I.F. $e^{\int\frac{1}{x}dx} = e^{\ln x} = x$

so solution of the linear differential equation is

$tx = \int\frac{1}{2x^2} \cdot x\,dx + C \Rightarrow -\frac{x}{y} = \frac{1}{2}\ln x + C$

The curve passes through $(1, 2)$

$\Rightarrow \frac{1}{2} = \frac{1}{2}\ln 1 + C \Rightarrow C = -\frac{1}{2}$

Hence $-\frac{x}{y} = \frac{1}{2}\ln x - \frac{1}{2}$

or $\frac{x}{y} = \frac{1 - \ln x}{2} \Rightarrow y = \frac{2x}{1 - \ln x}$

$\Rightarrow f\left(\frac{1}{2}\right) = \frac{2x\frac{1}{2}}{1 - \ln\frac{1}{2}} = \frac{1}{1 + \ln 2}$


---

## Q11 · Matrices · OK · PDF page 6

Let a, b, $c \in R$ be all non-zero satisfy $a^3 + b^3 + c^3 = 2$. If the matrix $A = \begin{bmatrix} a & b & c \\ b & c & a \\ c & a & b \end{bmatrix}$ satisfies $A^TA = I$, then a value of abc can be :

- **(A)** $\frac{1}{3}$ ✅
- **(B)** $-\frac{1}{3}$
- **(C)** 3
- **(D)** $\frac{2}{3}$

**Answer:** A

**Solution:**

$A^TA = \begin{bmatrix} a & b & c \\ b & c & a \\ c & a & b \end{bmatrix}\begin{bmatrix} a & b & c \\ b & c & a \\ c & a & b \end{bmatrix} = \begin{bmatrix} a^2 + b^2 + c^2 & ab + bc + ac & ab + bc + ac \\ ab + bc + ac & a^2 + b^2 + c^2 & ab + bc + ac \\ ab + bc + ac & ab + bc + ac & a^2 + b^2 + c^2 \end{bmatrix} = I$

So $\Sigma a^2 = 1$ and $\Sigma ab = 0$

$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ac)$

$= (a + b + c) \cdot 1$

$= \sqrt{\Sigma a^2 + 2\Sigma ab}$

$= \sqrt{1 + 0}$

$\Rightarrow 2 - 3abc = 1$

$\Rightarrow 3abc = 1 \Rightarrow abc = \frac{1}{3}$


---

## Q12 · Trigonometric Functions · OK · PDF page 7

If the equation $\cos^4\theta + \sin^4\theta + \lambda = 0$ has real solutions for $\theta$, then $\lambda$ lies in interval :

- **(A)** $\left(-\frac{5}{4}, -1\right)$
- **(B)** $\left[-1, -\frac{1}{2}\right]$ ✅
- **(C)** $\left(-\frac{1}{2}, -\frac{1}{4}\right]$
- **(D)** $\left[-\frac{3}{2}, -\frac{5}{4}\right]$

**Answer:** B

**Solution:**

$-\lambda = \sin^4\theta + \cos^4\theta$

$= (\sin^2\theta + \cos^2\theta)^2 - 2\sin^2\theta\cos^2\theta$

$= 1 - \frac{4\sin^2\theta\cos^2\theta}{2}$

$= 1 - \frac{\sin^2 2\theta}{2}$

$\lambda = \frac{\sin^2 2\theta}{2} - 1$

$\lambda \in \left[-1, -\frac{1}{2}\right]$


---

## Q13 · Application of Integrals · OK · PDF page 7

Consider a region $R = \{(x, y) \in R^2 : x^2 \le y \le 2x\}$. If a line $y = \alpha$ divides the area of region R into two equal parts, then which of the following is true ?

- **(A)** $3\alpha^2 - 8\alpha + 8 = 0$
- **(B)** $\alpha^3 - 6\alpha^{3/2} - 16 = 0$
- **(C)** $\alpha^3 - 6\alpha^2 + 16 = 0$
- **(D)** $3\alpha^2 - 8\alpha^{3/2} + 8 = 0$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2020-09-02-s2-mat-q13/1.png" alt="The parabola y = x^2 and the line y = 2x meet at the origin and at (2, 4); the region between them is shaded, and the horizontal line y = alpha cuts through the region.">

$\int_0^4\left(\sqrt{y} - \frac{y}{2}\right)dy = 2\int_0^{\alpha}\left(\sqrt{y} - \frac{y}{2}\right)dy$

$\Rightarrow \left(\frac{2y^{3/2}}{3} - \frac{y^2}{4}\right)\Big|_0^4 = 2\left(\frac{2y^{3/2}}{3} - \frac{y^2}{4}\right)\Big|_0^{\alpha} \Rightarrow \frac{16}{3} - 4 = 2\left(\frac{2}{3}\alpha^{3/2} - \frac{\alpha^2}{4}\right)$

$\Rightarrow \frac{4}{3} = 2\left(\frac{2}{3}\alpha^{3/2} - \frac{\alpha^2}{4}\right) \Rightarrow \frac{2}{3} = \frac{8\alpha^{3/2} - 3\alpha^2}{12}$

$\Rightarrow 8\alpha^{3/2} - 3\alpha^2 = 8$


---

## Q14 · Straight Lines · OK · PDF page 8

The set of all possible values of $\theta$ in the interval $(0, \pi)$ for which the points $(1, 2)$ and $(\sin\theta, \cos\theta)$ lie on the same side of the line $x + y = 1$ is

- **(A)** $\left(0, \frac{\pi}{2}\right)$ ✅
- **(B)** $\left(0, \frac{\pi}{4}\right)$
- **(C)** $\left(\frac{\pi}{4}, \frac{3\pi}{4}\right)$
- **(D)** $\left(0, \frac{3\pi}{4}\right)$

**Answer:** A

**Solution:**

L : $x + y - 1 = 0$, A $(1, 2)$, B $(\sin\theta, \cos\theta)$

A & B are on same side

$\therefore (1 + 2 - 1)(\sin\theta + \cos\theta - 1) \gt 0$

$\Rightarrow \sin\theta + \cos\theta \gt 1$

$\Rightarrow \sin\left(\theta + \frac{\pi}{4}\right) \gt \frac{1}{2}$

$\Rightarrow \theta \in \left(0, \frac{\pi}{2}\right)$


---

## Q15 · Complex Numbers and Quadratic Equations · OK · PDF page 8

Let $f(x)$ be a quadratic polynomial such that $f(-1) + f(2) = 0$. If one of the roots of $f(x) = 0$ is 3, then its other root lies in :

- **(A)** $(1, 3)$
- **(B)** $(-1, 0)$ ✅
- **(C)** $(-3, -1)$
- **(D)** $(0, 1)$

**Answer:** B

**Solution:**

Let $f(x) = ax^2 + bx + c$

$f(2) + f(-1) = 0 \Rightarrow 5a + b + 2c = 0$

and $f(3) = 0 \Rightarrow 9a + 3b + c = 0 \Rightarrow \frac{a}{-5} = \frac{b}{13} = \frac{c}{6}$

Product of roots $\alpha\beta = \frac{c}{a} = -\frac{6}{5}$

and $\alpha = 3 \Rightarrow \beta = -\frac{2}{5} \in (-1, 0)$


---

## Q16 · Conic Sections · OK · PDF page 8

The area (in sq. units) of an equilateral triangle inscribed in the parabola $y^2 = 8x$, with one of its vertices on the vertex of this parabola is :

- **(A)** $64\sqrt{3}$
- **(B)** $192\sqrt{3}$ ✅
- **(C)** $128\sqrt{3}$
- **(D)** $256\sqrt{3}$

**Answer:** B

> ⚠️ The printed working has a stray minus sign: $8t^3 = -8(2\sqrt{3})^3$; the sign is dropped here.

**Solution:**

<img src="images/jeemain-2020-09-02-s2-mat-q16/1.png" alt="Parabola y^2 = 8x with an equilateral triangle OAB inscribed, O at the vertex, A (2t^2, 4t) above the axis and B below it; M is the foot of the perpendicular from A on the axis, and angle AOM is 30 degrees.">

$y^2 = 8x,\ a = 2$

$A \equiv (2t^2,\ 2(2)t) \equiv (2t^2,\ 4t)$

$\tan 30^\circ = \frac{4t}{2t^2} = \frac{2}{t} = \frac{1}{\sqrt{3}}$

$t = 2\sqrt{3}$

Area of $\triangle OAB = 2 \cdot \triangle OMA = 2 \cdot \frac{1}{2}(2t^2)(4t) = 8t^3 = 8(2\sqrt{3})^3 = 192\sqrt{3}$


---

## Q17 · Relations and Functions · OK · PDF page 9

Let $f : R \to R$ be a function which satisfies $f(x + y) = f(x) + f(y)\ \forall\ x, y \in R$. If $f(1) = 2$ and $g(n) = \sum_{k=1}^{(n-1)} f(k)$, $n \in N$ then the value of n, for which $g(n) = 20$, is

- **(A)** 9
- **(B)** 20
- **(C)** 5 ✅
- **(D)** 4

**Answer:** C

**Solution:**

$\because f(x + y) = f(x) + f(y)$

$\therefore f(x) = kx\ \forall\ x \in R$

Now $f(1) = 2\ \therefore k = 2$

$\therefore f(x) = 2x\ \forall\ x \in R$

$g(n) = f(1) + f(2) + \ldots + f(n - 1)$

$= 2[1 + 2 + 3 + \ldots + (n - 1)]$

$= 2 \cdot \frac{(n - 1)}{2} \cdot n = 20$

$\Rightarrow n^2 - n - 20 = 0$

$\Rightarrow n = 5$


---

## Q18 · Sequences and Series · OK · PDF page 9

If the sum of first 11 terms of an A.P., $a_1, a_2, a_3 \ldots$ is 0 $(a_1 \ne 0)$, then the sum of the A.P., $a_1, a_3, a_5, \ldots a_{23}$ is $ka_1$, where k is equal to :

- **(A)** $\frac{121}{10}$
- **(B)** $-\frac{121}{10}$
- **(C)** $-\frac{72}{5}$ ✅
- **(D)** $\frac{72}{5}$

**Answer:** C

> ⚠️ The printed working ends with $-\frac{75}{5}$; $-\frac{72}{5}$ is correct and matches option (3).

**Solution:**

$\therefore S_{11} = 0\ \therefore a + 5d = 0$

Now

$a_1 + a_3 + a_5 + \ldots + a_{23} = \frac{12}{2}(2a + (12 - 1)2d)$

$= 12(a + 11d)$

$= 12(-5d + 11d)$

$= 72d$

$= -\frac{72}{5}a_1$


---

## Q19 · Permutations and Combinations · OK · PDF page 9

Let $n \gt 2$ be an integer. Suppose that there are n Metro stations in a city located around a circular path. Each pair of nearest stations is connected by a straight track only. Further, each pair of nearest station is connected by blue line, whereas all remaining pairs of stations are connected by red line. If number of red lines is 99 times the number of blue lines, then the value of n is

- **(A)** 199
- **(B)** 101
- **(C)** 201 ✅
- **(D)** 200

**Answer:** C

**Solution:**

Two consecutive stations = n

Two non consecutive stations $= {}^nC_2 - n$

${}^nC_2 - n = 99n \Rightarrow \frac{n(n - 1)}{2} - n = 99n$

$\Rightarrow \frac{n^2 - n}{2} = 100n \Rightarrow n^2 = 201n \Rightarrow n = 201$


---

## Q20 · Application of Derivatives · OK · PDF page 10

Let $f : (-1, \infty) \to R$ be defined by $f(0) = 1$ and $f(x) = \frac{1}{x}\log_e(1 + x),\ x \ne 0$. Then the function f :

- **(A)** increases in $(-1, 0)$ and decreases in $(0, \infty)$.
- **(B)** decreases in $(-1, \infty)$. ✅
- **(C)** decreases in $(-1, 0)$ and increases in $(0, \infty)$.
- **(D)** increases in $(-1, \infty)$.

**Answer:** B

**Solution:**

$f'(x) = \frac{\frac{x}{1 + x} - \ln(1 + x)}{x^2} = \frac{x - (1 + x)\ln(1 + x)}{x^2(1 + x)}$

Let $g(x) = x - (1 + x)\ln(1 + x)$

$\Rightarrow g'(x) = 1 - 1 - \ln(1 + x)$

$= -\ln(1 + x) \Rightarrow g'(x) = \begin{cases} \gt 0 & \forall\ x \in (-1, 0) \\ \lt 0 & \forall\ x \in (0, \infty) \end{cases}$

$g_{max}$ at $x = 0 \Rightarrow g(0) = 0$

$g(x) \lt 0\ \forall\ x \in (-1, \infty) \Rightarrow f'(x) \lt 0\ \forall\ x \in (-1, \infty)$

$f(x)$ decreasing $\forall\ x \in (-1, \infty)$


---

## Q21 · Vector Algebra · OK · PDF page 11

Let the position vectors of points 'A' and 'B' be $\hat{i} + \hat{j} + \hat{k}$ and $2\hat{i} + \hat{j} + 3\hat{k}$, respectively. A point 'P' divides the line segment AB internally in the ratio $\lambda : 1$ $(\lambda \gt 0)$. If O is the origin and $\overrightarrow{OB} \cdot \overrightarrow{OP} - 3\left|\overrightarrow{OA} \times \overrightarrow{OP}\right|^2 = 6$, then $\lambda$ is equal to


**Answer:** 0.8 (± 0)

**Solution:**

P.V. of P is $\overrightarrow{OP} = \frac{\vec{a} + \lambda\vec{b}}{\lambda + 1}$

$\because \overrightarrow{OB} \cdot \overrightarrow{OP} - 3\left|\overrightarrow{OA} \times \overrightarrow{OP}\right|^2 = 6$

$\Rightarrow \vec{b} \cdot \left(\frac{\vec{a} + \lambda\vec{b}}{\lambda + 1}\right) - 3\left|\vec{a} \times \left(\frac{\vec{a} + \lambda\vec{b}}{\lambda + 1}\right)\right|^2 = 6 \Rightarrow \frac{\vec{a} \cdot \vec{b} + \lambda|\vec{b}|^2}{\lambda + 1} - \frac{3\lambda^2}{(\lambda + 1)^2}\left|\vec{a} \times \vec{b}\right|^2 = 6$

$\Rightarrow \frac{6 + \lambda \cdot 14}{\lambda + 1} - \frac{3\lambda^2}{(\lambda + 1)^2} \cdot 6 = 6 \Rightarrow \frac{18\lambda^2}{(\lambda + 1)^2} + 6 = 6 + \frac{8\lambda}{\lambda + 1}$

$\Rightarrow 18\left(\frac{\lambda}{\lambda + 1}\right)^2 - \frac{8\lambda}{\lambda + 1} = 0$ &emsp; $\left(\frac{\lambda}{\lambda + 1} \ne 0\right)$

$\Rightarrow 10\lambda = 8 \Rightarrow \lambda = 0.8$


---

## Q22 · Integrals · OK · PDF page 11

Let [t] denote the greatest integer less than or equal to t. Then the value of $\int_1^2 |2x - [3x]|\,dx$ is


**Answer:** 1 (± 0)

**Solution:**

$\int_1^2 |(3x - [3x]) - x|\,dx \Rightarrow \int_1^2 |\{3x\} - x|\,dx = \int_1^2 (x - \{3x\})\,dx \Rightarrow \int_1^2 x\,dx - \int_1^2 \{3x\}\,dx$

$\Rightarrow \left(\frac{x^2}{2}\right)_1^2 - 3 \cdot \int_0^{1/3} 3x\,dx = \left(\frac{4}{2} - \frac{1}{2}\right) - 9\left(\frac{x^2}{2}\right)_0^{1/3} \Rightarrow \frac{3}{2} - \frac{9}{2}(1/3)^2 - 0^2 = 1$


---

## Q23 · Binomial Theorem · OK · PDF page 11

For a positive integer n, $\left(1 + \frac{1}{x}\right)^n$ is expanded in increasing powers of x. If three consecutive coefficients in this expansion are in the ratio, 2 : 5 : 12, then n is equal to \_\_\_\_\_\_


**Answer:** 118 (± 0)

**Solution:**

${}^nC_{r-1} : {}^nC_r : {}^nC_{r+1} = 2 : 5 : 12$

$\Rightarrow \frac{{}^nC_r}{{}^nC_{r-1}} = \frac{5}{2}$ and $\frac{{}^nC_{r+1}}{{}^nC_r} = \frac{12}{5}$

$\Rightarrow \frac{n - r + 1}{r} = \frac{5}{2}$ and $\frac{n - r}{r + 1} = \frac{12}{5}$

$\Rightarrow 2n - 7r + 2 = 0$ and $5n - 17r - 12 = 0$

on solving $n = 118$ and $r = 34$


---

## Q24 · Continuity and Differentiability · OK · PDF page 11

If $y = \sum_{k=1}^{6} k\cos^{-1}\left\{\frac{3}{5}\cos kx - \frac{4}{5}\sin kx\right\}$ then $\frac{dy}{dx}$ at $x = 0$ is


**Answer:** 91 (± 0)

**Solution:**

$y = \sum_{k=1}^{6} K\cos^{-1}(\cos kx \cdot \cos\alpha - \sin kx \cdot \sin\alpha)$

$= \Sigma k \cdot \cos^{-1}\cos(kx + \alpha)$

$= \Sigma K(kx + \alpha) = \Sigma(k^2x + k\alpha)$

$\frac{dy}{dx} = \sum_{k=1}^{6} k^2 = \frac{6(7)(13)}{6} = 91$


---

## Q25 · Statistics · OK · PDF page 12

If the variance of the terms in an increasing A.P. $b_1, b_2, b_3, \ldots\ldots, b_{11}$ is 90, then the common difference of this A.P. is


**Answer:** 3 (± 0)

> ⚠️ The printed working has $\frac{d^2}{10}$ in the first term; $\frac{d^2}{11}$ is what gives $35d^2$.

**Solution:**

Given $b_1, b_2, b_3, \ldots, b_{11}$, are in A.P.

$\therefore$ variance of $(b_1, b_2, \ldots, b_{11})$ = variance of $(0, d, 2d, \ldots, 10d) = 90$

$\Rightarrow \frac{\sum_{i=1}^{11} b_i^2}{11} - \left(\frac{\sum_{i=1}^{11} b_i}{11}\right)^2 = 90$

$\Rightarrow \frac{d^2}{11} \cdot \frac{10 \cdot 11 \cdot 21}{6} - d^2 \cdot \frac{55}{11} \cdot \frac{55}{11} = 90$

$\Rightarrow 35d^2 - 25d^2 = 90$

$\Rightarrow d^2 = 9$

$\Rightarrow d = 3$
