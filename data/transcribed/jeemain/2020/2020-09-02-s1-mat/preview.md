# 2 Sep 2020 Shift 1 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-02-s1/resonance_Mathematics.pdf`


---

## Q1 · Sequences and Series · OK · PDF page 3

The sum of the first three terms of a G.P. is S and their product is 27. Then all such S lie in

- **(A)** $(-\infty, -3] \cup [9, \infty)$ ✅
- **(B)** $(-\infty, -9] \cup [3, \infty)$
- **(C)** $[-3, \infty)$
- **(D)** $(-\infty, 9]$

**Answer:** A

**Solution:**

Let terms are $\frac{a}{r},\ a,\ ar$

then $a^3 = 27 \Rightarrow a = 3$

Now $\frac{3}{r} + 3 + 3r = S$

$3\left(\frac{1}{r} + r\right) + 3 = S$

$r + \frac{1}{r} \ge 2$

$3\left(\frac{1}{r} + r\right) + 3 \in (-\infty, -3] \cup [9, \infty)$


---

## Q2 · Probability · OK · PDF page 3

Box I contains 30 cards numbered 1 to 30 and Box II contains 20 cards numbered 31 to 50. A box is selected at random and a card is drawn from it. The number on the card is found to be a non-prime number. The probability that the card was drawn from Box I is :

- **(A)** $\frac{2}{3}$
- **(B)** $\frac{2}{5}$
- **(C)** $\frac{8}{17}$ ✅
- **(D)** $\frac{4}{17}$

**Answer:** C

**Solution:**

$P(B_1) = \frac{1}{2} = P(B_2)$

$P(\text{Non-prime}) = P(B_1) \cdot P(N.P/B_1) + P(B_2) \cdot P(N.P/B_2)$

$= \frac{1}{2} \cdot \frac{20}{30} + \frac{1}{2} \cdot \frac{15}{20}$

$P(B_1/N.P) = \dfrac{\frac{1}{2} \cdot \frac{20}{30}}{\frac{1}{2} \cdot \frac{20}{30} + \frac{1}{2} \cdot \frac{15}{20}} = \frac{8}{17}$


---

## Q3 · Application of Integrals · OK · PDF page 3

Area (in sq. units) of the region outside $\frac{|x|}{2} + \frac{|y|}{3} = 1$ and inside the ellipse $\frac{x^2}{4} + \frac{y^2}{9} = 1$ is :

- **(A)** $3(\pi - 2)$
- **(B)** $3(4 - \pi)$
- **(C)** $6(\pi - 2)$ ✅
- **(D)** $6(4 - \pi)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-09-02-s1-mat-q3/1.png" alt="The ellipse x squared over 4 plus y squared over 9 equals 1, with the rhombus |x|/2 + |y|/3 = 1 inscribed in it. The rhombus has vertices (0, 3), (2, 0), (0, -3) and (-2, 0); the four regions between the rhombus and the ellipse are shaded.">

Area of ellipse $= \pi ab = 6\pi$

Area enclosed by $\frac{|x|}{2} + \frac{|y|}{3} = 1$ is

$= \frac{1}{2}(d_1 d_2) = \frac{1}{2}(4)(6) = 12$

so required area is $= 6\pi - 12$


---

## Q4 · Relations and Functions · OK · PDF page 4

The domain of the function $f(x) = \sin^{-1}\left(\frac{|x| + 5}{x^2 + 1}\right)$ is $(-\infty, -a] \cup [a, \infty)$, Then a is equal to :

- **(A)** $\frac{1 + \sqrt{17}}{2}$ ✅
- **(B)** $\frac{\sqrt{17} - 1}{2}$
- **(C)** $\frac{\sqrt{17}}{2}$
- **(D)** $\frac{\sqrt{17}}{2} + 1$

**Answer:** A

**Solution:**

$\left|\frac{|x| + 5}{x^2 + 1}\right| \le 1$

$|x| + 5 \le x^2 + 1$

$x^2 - |x| - 4 \ge 0$

Let $|x| = t \Rightarrow t^2 - t - 4 \ge 0$

$\left(|x| + \frac{\sqrt{17} - 1}{2}\right)\left(|x| - \frac{\sqrt{17} + 1}{2}\right) \ge 0$

$x \in \left(-\infty, -\frac{\sqrt{17} + 1}{2}\right] \cup \left[\frac{\sqrt{17} + 1}{2}, \infty\right)$

$a = \frac{1 + \sqrt{17}}{2}$


---

## Q5 · Sequences and Series · OK · PDF page 4

If $|x| \lt 1,\ |y| \lt 1$ and $x \ne y$, then the sum to infinity of the following series $(x + y) + (x^2 + xy + y^2) + (x^3 + x^2 y + xy^2 + y^3) + \ldots$ is :

- **(A)** $\frac{x + y + xy}{(1 - x)(1 - y)}$
- **(B)** $\frac{x + y - xy}{(1 - x)(1 - y)}$ ✅
- **(C)** $\frac{x + y - xy}{(1 - x)(1 + y)}$
- **(D)** $\frac{x + y + xy}{(1 + x)(1 + y)}$

**Answer:** B

**Solution:**

$(x + y) + (x^2 + xy + y^2) + (x^3 + x^2 y + xy^2 + y^3) + \ldots$

$= \frac{1}{x - y}\left(\frac{x^2}{1 - x} - \frac{y^2}{1 - y}\right)$

$= \frac{1}{x - y}\left(\frac{x^2 - x^2 y - y^2 + xy^2}{(1 - x)(1 - y)}\right)$

$= \frac{x + y - xy}{(1 - x)(1 - y)}$


---

## Q6 · Complex Numbers and Quadratic Equations · OK · PDF page 5

The value of $\left(\frac{1 + \sin\frac{2\pi}{9} + i\cos\frac{2\pi}{9}}{1 + \sin\frac{2\pi}{9} - i\cos\frac{2\pi}{9}}\right)^3$ is :

- **(A)** $-\frac{1}{2}(\sqrt{3} - i)$ ✅
- **(B)** $\frac{1}{2}(\sqrt{3} - i)$
- **(C)** $\frac{1}{2}(1 - i\sqrt{3})$
- **(D)** $-\frac{1}{2}(1 - i\sqrt{3})$

**Answer:** A

**Solution:**

$\left(\frac{1 + \cos\frac{5\pi}{18} + i\sin\frac{5\pi}{18}}{1 + \cos\frac{5\pi}{18} - i\sin\frac{5\pi}{18}}\right)^3 = \left(\frac{2\cos^2\frac{5\pi}{36} + 2i\sin\frac{5\pi}{36}\cos\frac{5\pi}{36}}{2\cos^2\frac{5\pi}{36} - 2i\sin\frac{5\pi}{36}\cos\frac{5\pi}{36}}\right)^3$

$= \left(\frac{\cos\frac{5\pi}{36} + i\sin\frac{5\pi}{36}}{\cos\frac{5\pi}{36} - i\sin\frac{5\pi}{36}}\right)^3 = \left(\cos\frac{5\pi}{36} + i\sin\frac{5\pi}{36}\right)^6$

$= \cos\left(6 \times \frac{5\pi}{36}\right) + i\sin\left(6 \times \frac{5\pi}{36}\right) = \cos\frac{5\pi}{6} + i\sin\frac{5\pi}{6}$

$\Rightarrow -\frac{\sqrt{3}}{2} + \frac{i}{2}$


---

## Q7 · Differential Equations · OK · PDF page 5

Let $y = y(x)$ be the solution of the differential equation, $\frac{2 + \sin x}{y + 1} \cdot \frac{dy}{dx} = -\cos x$, $y \gt 0$, $y(0) = 1$. If $y(\pi) = a$ and $\frac{dy}{dx}$ at $x = \pi$ is b, then the ordered pair (a, b) is equal to :

- **(A)** $\left(2, \frac{3}{2}\right)$
- **(B)** $(1, -1)$
- **(C)** $(2, 1)$
- **(D)** $(1, 1)$ ✅

**Answer:** D

**Solution:**

$\frac{dy}{1 + y} = \frac{-\cos x}{2 + \sin x}dx$

$\ln(1 + y) = -\ln(2 + \sin x) + \ln c$

$(1 + y)(2 + \sin x) = c$

$4 \cdot 1 = c \Rightarrow c = 4$

$1 + y = \frac{4}{2 + \sin x} \Rightarrow y = \frac{4}{2 + \sin x} - 1$

$y(\pi) = 2 - 1 = 1 = a$

$\frac{dy}{dx} = \frac{-4}{(2 + \sin x)^2} \cdot \cos x = 1$ at $x = \pi \Rightarrow b = 1$

$(a, b) = (1, 1)$


---

## Q8 · Three Dimensional Geometry · OK · PDF page 5

The plane passing through the points (1, 2, 1), (2, 1, 2) and parallel to the line, $2x = 3y,\ z = 1$ also passes through the point :

- **(A)** $(2, 0, -1)$
- **(B)** $(0, 6, -2)$
- **(C)** $(0, -6, 2)$
- **(D)** $(-2, 0, 1)$ ✅

**Answer:** D

**Solution:**

Plane passing through (2, 1, 2) is

$a(x - 2) + b(y - 1) + c(z - 2) = 0$

it also passes through (1, 2, 1)

$\therefore -a + b - c = 0 \Rightarrow a - b + c = 0 \quad \ldots (1)$

given line $\frac{x}{3} = \frac{y}{2} = \frac{z - 1}{0}$ is parallel to (1)

$\therefore 3a + 2b + c \cdot 0 = 0 \Rightarrow$

$\frac{a}{0 - 2} = \frac{b}{3 - 0} = \frac{c}{2 + 3}$

$\frac{a}{2} = \frac{b}{-3} = \frac{c}{2 + 3}$

$\frac{a}{2} = \frac{b}{-3} = \frac{c}{-5}$

$\therefore$ plane is $2x - 4 - 3y + 3 - 5z + 10 = 0 \Rightarrow 2x - 3y - 5z + 9 = 0$


---

## Q9 · Binomial Theorem · OK · PDF page 6

Let $\alpha \gt 0,\ \beta \gt 0$ be such that $\alpha^3 + \beta^2 = 4$. If the maximum value of the term independent of x in the binomial expansion of $\left(\alpha x^{1/9} + \beta x^{-1/6}\right)^{10}$ is 10k, then k is equal to :

- **(A)** 176
- **(B)** 336 ✅
- **(C)** 352
- **(D)** 84

**Answer:** B

**Solution:**

$T_{r+1} = {}^{10}C_r(\alpha x^{1/9})^{10-r}(\beta x^{-1/6})^r$

$T_{r+1} = {}^{10}C_r\, \alpha^{10-r} \beta^r (x)^{\frac{10-r}{9} - \frac{r}{6}}$

Term independent of x

$\frac{10 - r}{9} - \frac{r}{6} = 0 \Rightarrow r = 4$

$T_5 = {}^{10}C_4\, \alpha^6 \beta^4$

Now let $\alpha^3, \beta^2$ are 2 numbers.

A.M. $\ge$ G.M.

$\Rightarrow \frac{\alpha^3 + \beta^2}{2} \ge (\alpha^3 \beta^2)^{1/2}$

$\Rightarrow \alpha^3 \beta^2 \le 4$

$\Rightarrow \alpha^6 \beta^4 \le 16$

$\Rightarrow \frac{T_5}{{}^{10}C_4} \le 16$

$\Rightarrow T_5 \le 16 \cdot {}^{10}C_4$

$\Rightarrow T_{5\,\max} = 16 \times {}^{10}C_4 = 10k$

$\Rightarrow k = 336$


---

## Q10 · Relations and Functions · OK · PDF page 6

If $R = \{(x, y) : x, y \in Z,\ x^2 + 3y^2 \le 8\}$ is a relation on the set of integers Z, then the domain $R^{-1}$ is ;

- **(A)** $\{-1, 0, 1\}$ ✅
- **(B)** $\{-2, -1, 1, 2\}$
- **(C)** $\{0, 1\}$
- **(D)** $\{-2, -1, 0, 1, 2\}$

**Answer:** A

**Solution:**

$\frac{x^2}{8} + \frac{y^2}{8/3} \le 1$

<img src="images/jeemain-2020-09-02-s1-mat-q10/1.png" alt="The ellipse x squared over 8 plus y squared over 8/3 equals 1 drawn on axes, crossing the x-axis at (-2 root 2, 0) and (2 root 2, 0) and the y-axis at (0, root of 8/3) and (0, minus root of 8/3).">

Domain of $R^{-1} \equiv$ Range of $R \equiv$ Value of $y \equiv \{-1, 0, 1\}$


---

## Q11 · Application of Derivatives · OK · PDF page 7

If $p(x)$ be a polynomial of degree three that has a local maximum value 8 at $x = 1$ and a local minimum value 4 at $x = 2$; then $p(0)$ is equal to

- **(A)** -24
- **(B)** -12 ✅
- **(C)** 6
- **(D)** 12

**Answer:** B

**Solution:**

Clearly $P'(x) = \lambda(x - 1)(x - 2)$ where $\lambda \gt 0$

$P(x) = \lambda\left[\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right] + C$

given $P(1) = 8 \Rightarrow \lambda\left(\frac{1}{3} - \frac{3}{2} + 2\right) + C = 8 \Rightarrow \frac{5\lambda}{6} + C = 8 \quad \ldots (i)$

also $P(2) = 4 \Rightarrow \lambda\left(\frac{8}{3} - 6 + 4\right) + C = 4 \Rightarrow \frac{2}{3}\lambda + C = 4 \quad \ldots (ii)$

By (i) and (ii) $\Rightarrow C = -12$

$\Rightarrow P(0) = -12$


---

## Q12 · Conic Sections · OK · PDF page 7

A line parallel to the straight line $2x - y = 0$ is tangent to the hyperbola $\frac{x^2}{4} - \frac{y^2}{2} = 1$ at the point $(x_1, y_1)$. Then $x_1^2 + 5y_1^2$ is equal to :

- **(A)** 10
- **(B)** 5
- **(C)** 8
- **(D)** 6 ✅

**Answer:** D

**Solution:**

Tangent at $(x_1, y_1)$

$xx_1 - 2yy_1 - 4 = 0$

This is parallel to $2x - y = 0$

$\Rightarrow \frac{x_1}{2y_1} = 2$

$\Rightarrow x_1 = 4y_1 \quad \ldots (1)$

Point $(x_1, y_1)$ lie on hyperbola.

$\frac{x_1^2}{4} - \frac{y_1^2}{2} - 1 = 0 \quad \ldots (2)$

On solving eq. (1) and (2)

We get $x_1^2 + 5y_1^2 = 6$


---

## Q13 · Sets · OK · PDF page 8

The contrapositive of the statement “If I reach the station in time, then I will catch the train” is:

- **(A)** If I will catch the train, then I reach the station in time.
- **(B)** If I do not reach the station in time, then I will not catch the train.
- **(C)** If I do not reach the station in time, then I will catch the train.
- **(D)** If I will not catch the train, then I do not reach the station in time. ✅

**Answer:** D

**Solution:**

Contrapositive of $p \to q$ is $\sim q \to \sim p$


---

## Q14 · Application of Derivatives · OK · PDF page 8

Let $P(h, k)$ be a point on the curve $y = x^2 + 7x + 2$, nearest to the line, $y = 3x - 3$. Then the equation of the normal to the curve at P is :

- **(A)** $x + 3y - 62 = 0$
- **(B)** $x + 3y + 26 = 0$ ✅
- **(C)** $x - 3y - 11 = 0$
- **(D)** $x - 3y + 22 = 0$

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-09-02-s1-mat-q14/1.png" alt="A parabola opening upwards with a point P(h, k) on it. The line y = 3x - 3 lies below it. A dotted tangent at P is parallel to the line, and a dotted common normal through P is perpendicular to both.">

Tangent at $p(h, k)$ will be parallel to given line

$\left.\frac{dy}{dx}\right|_{(h,k)} = 2h + 7 = 3 \Rightarrow h = -2$

Point P lies on curve $k = (-2)^2 - 7 \times 2 + 2 = -8$

Normal at $P(-2, -8)$, normal slope $= -\frac{1}{3}$

$x + 3y + 26 = 0$


---

## Q15 · Matrices · OK · PDF page 8

Let A be a $2 \times 2$ real matrix with entries from $\{0, 1\}$ and $|A| \ne 0$. Consider the following two statements ;

(P) If $A \ne I_2$, $|A| = -1$

(Q) If $|A| = 1$, then $\text{tr}(A) = 2$

where $I_2$ denotes $2 \times 2$ identity matrix and $\text{tr}(A)$ denotes the sum of the diagonal entries of A. Then :

- **(A)** (P) is true and (Q) are false
- **(B)** Both (P) and (Q) are true ✅
- **(C)** Both (P) and (Q) are false
- **(D)** (P) is false and (Q) is true

**Answer:** B

**Solution:**

Let $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, $a, b, c, d \in \{0, 1\}$

$|A| = ad - bc \ne 0$

$\Rightarrow ad = 1,\ bc = 0$ or $ad = 0,\ bc = 1$

(P) If $A \ne I_2 \Rightarrow ad \ne 1 \Rightarrow ad = 0,\ bc = 1 \Rightarrow |A| = -1$. (P) is true.

(Q) If $A = I \Rightarrow ad = 1 \Rightarrow ad = 1,\ bc = 0 \Rightarrow \text{tr}(A) = 2$. (Q) is true.


---

## Q16 · Determinants · OK · PDF page 9

Let S be the set of all $\lambda \in R$ for which the system of linear equations

$2x - y + 2z = 2$

$x - 2y + \lambda z = -4$

$x + \lambda y + z = 4$

has no solution. then the set S

- **(A)** is a singleton
- **(B)** contains exactly two elements ✅
- **(C)** contains more than two elements
- **(D)** is an empty set

**Answer:** B

**Solution:**

For no. solution $\Delta = 0$ and at least one of $\Delta_1, \Delta_2, \Delta_3$ is non-zero.

$\Delta = \begin{vmatrix} 2 & -1 & 2 \\ 1 & -2 & \lambda \\ 1 & \lambda & 1 \end{vmatrix} = -(\lambda - 1)(2\lambda + 1)$

$\Delta_1 = \begin{vmatrix} 2 & -1 & 2 \\ -4 & -2 & \lambda \\ 4 & \lambda & 1 \end{vmatrix} = -2(\lambda^2 + 6\lambda - 4)$

$\Delta = 0 \Rightarrow \lambda = 1, -\frac{1}{2}$

Hence, $S = \left\{1, -\frac{1}{2}\right\}$


---

## Q17 · Application of Derivatives · OK · PDF page 9

If the tangent to the curve $y = x + \sin y$ at a point $(a, b)$ is parallel to the line joining $\left(0, \frac{3}{2}\right)$ and $\left(\frac{1}{2}, 2\right)$, then

- **(A)** $|b - a| = 1$ ✅
- **(B)** $b = \frac{\pi}{2} + a$
- **(C)** $|a + b| = 1$
- **(D)** $b = a$

**Answer:** A

**Solution:**

$y = x + \sin y$

$\frac{dy}{dx} = \frac{1}{1 - \cos y} = \frac{2 - \frac{3}{2}}{\frac{1}{2} - 0} = 1$

$\Rightarrow \cos y = 0 \Rightarrow y = (2n + 1)\frac{\pi}{2}$

Point lie on curve $b = a + \sin y$

$b - a = \sin y$

$|b - a| = 1$


---

## Q18 · Continuity and Differentiability · OK · PDF page 9

If a function $f(x)$ defined by

$f(x) = \begin{cases} ae^x + be^{-x}, & -1 \le x \lt 1 \\ cx^2, & 1 \le x \le 3 \\ ax^2 + 2cx, & 3 \lt x \le 4 \end{cases}$

be continuous for some $a, b, c \in R$ and $f'(0) + f'(2) = e$, then the value of a is :

- **(A)** $\frac{1}{e^2 - 3e + 13}$
- **(B)** $\frac{e}{e^2 - 3e + 13}$ ✅
- **(C)** $\frac{e}{e^2 - 3e - 13}$
- **(D)** $\frac{e}{e^2 + 3e + 13}$

**Answer:** B

**Solution:**

Continuous at $x = 1, 3$

$f(1) = f(1^+) \Rightarrow ae + be^{-1} = c \quad \ldots (1)$

$f(3) = f(3^+) \Rightarrow 9c = 9a + 6c \Rightarrow c = 3a \quad \ldots (2)$

From (1) and (2)

$b = ae(3 - e) \quad \ldots (3)$

$f'(x) = \begin{cases} ae^x - be^{-x}, & -1 \lt x \lt 1 \\ 2cx, & 1 \lt x \lt 3 \\ 2ax + 2c, & 3 \lt x \lt 4 \end{cases}$

$f'(0) = a - b,\ f'(2) = 4c$

Given $f'(0) + f'(2) = e$

$a - b + 4c = e \quad \ldots (4)$

by using eq. (1), (2), (3) & (4)

$a = \frac{e}{e^2 - 3e + 13}$


---

## Q19 · Complex Numbers and Quadratic Equations · OK · PDF page 10

Let $\alpha$ and $\beta$ be the roots of the equation, $5x^2 + 6x - 2 = 0$. If $S_n = \alpha^n + \beta^n,\ n = 1, 2, 3, \ldots$, then :

- **(A)** $6S_6 + 5S_5 = 2S_4$
- **(B)** $5S_6 + 6S_5 = 2S_4$ ✅
- **(C)** $5S_6 + 6S_5 + 2S_4 = 0$
- **(D)** $6S_6 + 5S_5 + 2S_4 = 0$

**Answer:** B

**Solution:**

$5\alpha^2 + 6\alpha = 2$

$5S_6 + 6S_5 = \alpha^4(5\alpha^2 + 6\alpha) + \beta^4(5\beta^2 + 6\beta)$

$= 2(\alpha^4 + \beta^4) = 2S_4$


---

## Q20 · Statistics · OK · PDF page 10

Let $X = \{x \in N : 1 \le x \le 17\}$ and $Y = \{ax + b : x \in X \text{ and } a, b \in R,\ a \gt 0\}$. If mean and variance of elements of Y are 17 and 216 respectively then $a + b$ is equal to :

- **(A)** 7
- **(B)** 9
- **(C)** -7 ✅
- **(D)** -27

**Answer:** C

**Solution:**

$E(\bar{x}) = a\bar{x} + b = \frac{a(1 + 2 + 3 + \ldots + 17)}{17} + b = 17$

$\frac{a \cdot (17 \cdot 18)}{17 \cdot 2} + b = 17$

$9a + b = 17 \quad \ldots (i)$

$\sigma_A^2 = \frac{\sum x^2}{n} - \left(\frac{\sum x}{n}\right)^2 = \frac{1^2 + 2^2 + \ldots + 17^2}{17} - \left(\frac{1 + 2 + \ldots + 17}{17}\right)^2$

$= \frac{17 \cdot 18 \cdot 35}{6 \cdot 17} - \left(\frac{17 \cdot 18}{2 \cdot 17}\right)^2$

$= 105 - 81 = 24$

$\therefore \sigma_B^2 = a^2 \sigma_A^2 = a^2 \cdot 24 = 216$

$a^2 = \frac{216}{24} = 9$

$a = 3 \therefore b = 17 - 27$

$b = -10$

$\therefore a + b = -7$


---

## Q21 · Vector Algebra · OK · PDF page 11

Let $\vec{a}, \vec{b}$ and $\vec{c}$ be three unit vectors such that $|\vec{a} - \vec{b}|^2 + |\vec{a} - \vec{c}|^2 = 8$. Then $|\vec{a} + 2\vec{b}|^2 + |\vec{a} + 2\vec{c}|^2$ is equal to


**Answer:** 2 (± 0)

**Solution:**

$|\vec{a}| = |\vec{b}| = |\vec{c}| = 1$

$|\vec{a} - \vec{b}|^2 + |\vec{a} - \vec{c}|^2 = 8$

$\Rightarrow \vec{a} \cdot \vec{b} + \vec{a} \cdot \vec{c} = -2$

Now $|\vec{a} + 2\vec{b}|^2 + |\vec{a} + 2\vec{c}|^2 = 2|\vec{a}|^2 + 4|\vec{b}|^2 + 4|\vec{c}|^2 + 4(\vec{a} \cdot \vec{b} + \vec{a} \cdot \vec{c}) = 2$


---

## Q22 · Limits and Derivatives · OK · PDF page 11

If $\lim_{x \to 1} \frac{x + x^2 + x^3 + \ldots + x^n - n}{x - 1} = 820$, $(n \in N)$ then the value of n is equal to $\ldots$


**Answer:** 40 (± 0)

**Solution:**

$\lim_{x \to 1} \frac{x + x^2 + x^3 + \ldots + x^n - n}{x - 1} = 820\ \left(\frac{0}{0}\right)$

$\lim_{x \to 1} \frac{1 + 2x + 3x^2 + \ldots + nx^{n-1}}{1} = 820$

$\Rightarrow 1 + 2 + 3 + \ldots + n = 820$

$\Rightarrow \frac{n(n + 1)}{2} = 820$

$\Rightarrow n^2 + n = 1640$

$\Rightarrow n^2 + n - 1640 = 0$

$\Rightarrow n = 40,\ n \in N$


---

## Q23 · Conic Sections · OK · PDF page 12

The number of integral values of k for which the line, $3x + 4y = k$ intersects the circle, $x^2 + y^2 - 2x - 4y + 4 = 0$ at two distinct points is $\ldots$


**Answer:** 9 (± 0)

**Solution:**

If line cuts circle then $p \lt r$

Centre of circle $(1, 2)$, $r = 1$

$\left|\frac{3 + 8 - k}{5}\right| \lt 1 \Rightarrow k \in (6, 16)$

$k = 7, 8, 9, 10, 11, 12, 13, 14, 15$


---

## Q24 · Permutations and Combinations · OK · PDF page 12

If the letters of the word 'MOTHER' be permuted and all the words so formed (with or without meaning) be listed as in a dictionary, then the position of the word 'MOTHER' is $\ldots$


**Answer:** 309 (± 0)

**Solution:**

M O T H E R

3 4 6 2 1 5 $\Rightarrow 2 \cdot 5! + 2 \cdot 4! + 3 \cdot 3! + 2! + 1 = 240 + 48 + 18 + 2 + 1 = 309$


---

## Q25 · Integrals · OK · PDF page 12

The integral $\int_0^2 \big||x - 1| - x\big|\,dx$ is equal to ;


**Answer:** 1.5 (± 0)

**Solution:**

$\int_0^2 \big||x - 1| - x\big|\,dx = \int_0^1 |1 - x - x|\,dx + \int_1^2 |x - 1 - x|\,dx$

$= \int_0^{1/2}(1 - 2x)\,dx + \int_{1/2}^1 (2x - 1)\,dx + \int_1^2 dx$

$= \left[x - x^2\right]_0^{1/2} + \left[x^2 - x\right]_{1/2}^1 + \left[x\right]_1^2$

$= \frac{1}{2} - \frac{1}{4} + (1 - 1) - \left(\frac{1}{4} - \frac{1}{2}\right) + 2 - 1 = \frac{1}{4} + \frac{1}{4} + 1 = \frac{3}{2}$
