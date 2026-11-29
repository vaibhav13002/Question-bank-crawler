# 29 Jun 2022 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-06-29-s1/resonance_Mathematics.pdf`


---

## Q1 · Probability · OK · PDF page 2

The probability that a randomly chosen $2 \times 2$ matrix with all the entries from the set of first 10 primes, is singular, is equal to:

- **(A)** $\frac{133}{10^4}$
- **(B)** $\frac{18}{10^3}$
- **(C)** $\frac{19}{10^3}$ ✅
- **(D)** $\frac{271}{10^4}$

**Answer:** C

**Solution:**

Let $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ where a, b, c, d are prime.

Total number of matrices A formed $= 10^4$

Let S be a matrix from set of matrices A such that S is singular.

For singular matrix $|S| = ad - bc = 0 \Rightarrow ad = bc$

Case I $a \ne d$

then number of matrices $= (10 \times 9) \times 2! = 180$

Case II $a = d$

then number of matrices $= 10 \times 1 = 10$

So required probability $= \frac{10 \times 9 \times 2! + 10}{10^4} = \frac{19}{1000} = 0.019$


---

## Q2 · Differential Equations · OK · PDF page 2

Let the solution curve of the differential equation $x\frac{dy}{dx} - y = \sqrt{y^2 + 16x^2}$, $y(1) = 3$ be $y = y(x)$. Then $y(2)$ is equal to :

- **(A)** 15 ✅
- **(B)** 11
- **(C)** 13
- **(D)** 17

**Answer:** A

**Solution:**

$\frac{dy}{dx} = \frac{y + \sqrt{y^2 + 16x^2}}{x}$

Let $y = vx$

$\frac{dy}{dx} = v + x\frac{dv}{dx}$

$v + x\frac{dv}{dx} = \frac{vx + \sqrt{v^2x^2 + 16x^2}}{x} = v + \sqrt{v^2 + 16}$

$\int \frac{dv}{\sqrt{v^2 + 16}} = \int \frac{dx}{x}$

$\ln\left|v + \sqrt{v^2 + 16}\right| = \ln x + \ln c$

$\frac{y}{x} + \frac{\sqrt{y^2 + 16x^2}}{x} = cx$

$y + \sqrt{y^2 + 16x^2} = cx^2$

$y(1) = 3 \Rightarrow c = 8$

at $x = 2$, $y + \sqrt{y^2 + 64} = 32$

$y^2 + 64 = (32 - y)^2$

$64(1 + y) = 32 \times 32$

$y = 15$


---

## Q3 · Three Dimensional Geometry · OK · PDF page 3

If the mirror image of the point $(2, 4, 7)$ in the plane $3x - y + 4z = 2$ is $(a, b, c)$, then $2a + b + 2c$ is equal to :

- **(A)** 54
- **(B)** 50
- **(C)** -6 ✅
- **(D)** -42

**Answer:** C

**Solution:**

The equation of plane is $3x - y + 4z = 2$

the mirror image of point $(2, 4, 7)$ in given plane is $(a, b, c)$ then

$\frac{a - 2}{3} = \frac{b - 4}{-1} = \frac{c - 7}{4} = -\frac{2(6 - 4 + 28 - 2)}{(9 + 1 + 16)}$

$\frac{a - 2}{3} = \frac{b - 4}{-1} = \frac{c - 7}{4} = -\frac{28}{13}$

$\frac{a - 2}{3} = -\frac{28}{13} \Rightarrow a = \frac{-28 \times 3}{13} + 2 = \frac{-58}{13}$

$\frac{b - 4}{-1} = \frac{-28}{13} \Rightarrow b = \frac{28}{13} + 4 = \frac{80}{13}$

$\frac{c - 7}{4} = \frac{-28}{13} \Rightarrow c = \frac{-28 \times 4}{13} + 7 = -\frac{21}{13}$

the mirror image of point $(2, 4, 7)$ in given plane is $\left(-\frac{58}{13}, \frac{80}{13}, -\frac{21}{13}\right)$

Hence the value of $(2a + b + 2c) = \frac{-116 + 80 - 42}{13} = -\frac{78}{13} = -6$


---

## Q4 · Continuity and Differentiability · OK · PDF page 4

Let $f : \mathbf{R} \to \mathbf{R}$ be a function defined by :

$f(x) = \begin{cases} \max_{t \le x}\{t^3 - 3t\} & ; \ x \le 2 \\ x^2 + 2x - 6 & ; \ 2 \lt x \lt 3 \\ [x - 3] + 9 & ; \ 3 \le x \le 5 \\ 2x + 1 & ; \ x \gt 5 \end{cases}$

where $[t]$ is the greatest integer less than or equal to t. Let m be the number of points where f is not differentiable and $I = \int_{-2}^{2} f(x)\,dx$. Then the ordered pair $(m, I)$ is equal to :

- **(A)** $\left(3, \frac{27}{4}\right)$
- **(B)** $\left(3, \frac{23}{4}\right)$
- **(C)** $\left(4, \frac{27}{4}\right)$ ✅
- **(D)** $\left(4, \frac{23}{4}\right)$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q5 · Vector Algebra · OK · PDF page 4

Let $\vec{a} = \alpha\hat{i} + 3\hat{j} - \hat{k}$, $\vec{b} = 3\hat{i} - \beta\hat{j} + 4\hat{k}$ and $\vec{c} = \hat{i} + 2\hat{j} - 2\hat{k}$ where $\alpha, \beta \in \mathbf{R}$, be three vectors. If the projection of $\vec{a}$ on $\vec{c}$ is $\frac{10}{3}$ and $\vec{b} \times \vec{c} = -6\hat{i} + 10\hat{j} + 7\hat{k}$, then the value of $\alpha + \beta$ is equal to :

- **(A)** 3 ✅
- **(B)** 4
- **(C)** 5
- **(D)** 6

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q6 · Application of Integrals · OK · PDF page 4

The area enclosed by $y^2 = 8x$ and $y = \sqrt{2}\,x$ that lies outside the triangle formed by $y = \sqrt{2}\,x$, $x = 1$, $y = 2\sqrt{2}$, is equal to :

- **(A)** $\frac{16\sqrt{2}}{6}$
- **(B)** $\frac{11\sqrt{2}}{6}$
- **(C)** $\frac{13\sqrt{2}}{6}$ ✅
- **(D)** $\frac{5\sqrt{2}}{6}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2022-06-29-s1-mat-q6/1.png" alt="Parabola y^2 = 8x and line y = sqrt(2) x meeting at the origin and at A(4, 4 sqrt(2)); the vertical line x = 1 and horizontal line y = 2 sqrt(2) form a triangle BCD with B(1, 2 sqrt(2)), C(1, sqrt(2)) and D(2, 2 sqrt(2)), shaded">

area of $\Delta BCD = \frac{1}{2}(\sqrt{2})(1) = \frac{1}{\sqrt{2}}$

area between curves $= \int_0^4 (2\sqrt{2}x^{1/2} - \sqrt{2}x)dx$

$= \left(\frac{2\sqrt{2}x^{3/2}}{\frac{3}{2}} - \frac{x^2}{\sqrt{2}}\right)\Big|_0^4 = \left(\frac{4}{3}\sqrt{2}x^{3/2} - \frac{1}{\sqrt{2}}x^2\right)\Big|_0^4$

$= \frac{32\sqrt{2}}{3} - 8\sqrt{2} = \frac{8\sqrt{2}}{3}$

Required area $= \left(\frac{8\sqrt{2}}{3} - \frac{1}{\sqrt{2}}\right) = \left(\frac{8\sqrt{2}}{3} - \frac{\sqrt{2}}{2}\right) = \frac{13\sqrt{2}}{6}$


---

## Q7 · Determinants · OK · PDF page 5

If the system of linear equations

$2x + y - z = 7$

$x - 3y + 2z = 1$

$x + 4y + \delta z = k$, where $\delta, k \in \mathbf{R}$

has infinitely many solutions, then $\delta + k$ is equal to :

- **(A)** -3
- **(B)** 3 ✅
- **(C)** 6
- **(D)** 9

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q8 · Complex Numbers and Quadratic Equations · OK · PDF page 5

Let $\alpha$ and $\beta$ be the roots of the equation $x^2 + (2i - 1) = 0$. Then, the value of $|\alpha^8 + \beta^8|$ is equal to :

- **(A)** 50 ✅
- **(B)** 250
- **(C)** 1250
- **(D)** 1500

**Answer:** A

**Solution:**

$x^2 + (2i - 1) = 0$ has roots $\alpha, \beta$

$\Rightarrow \alpha^2 = 1 - 2i$ and $\beta^2 = 1 - 2i$

$\Rightarrow \alpha^2 = \beta^2 = 1 - 2i$

$\Rightarrow \alpha^8 = \beta^8$

Hence $|\alpha^8 + \beta^8| = 2|\alpha^2|^4 = 2\left(\sqrt{1 + 4}\right)^4 = 50$


---

## Q9 · Sets · OK · PDF page 6

Let $\Delta \in \{\wedge, \vee, \Rightarrow, \Leftrightarrow\}$ be such that $(p \wedge q)\ \Delta\ ((p \vee q) \Rightarrow q)$ is a tautology. Then $\Delta$ is equal to :

- **(A)** $\wedge$
- **(B)** $\vee$
- **(C)** $\Rightarrow$ ✅
- **(D)** $\Leftrightarrow$

**Answer:** C

> ⚠️ The taxonomy has no Mathematical Reasoning chapter, so this question is filed under Sets.

**Solution:**

Truth table of $p \wedge q$ and $(p \vee q) \Rightarrow q$:

p = T, q = T: $p \wedge q$ = T, $(p \vee q) \Rightarrow q$ = T

p = T, q = F: $p \wedge q$ = F, $(p \vee q) \Rightarrow q$ = F

p = F, q = T: $p \wedge q$ = F, $(p \vee q) \Rightarrow q$ = T

p = F, q = F: $p \wedge q$ = F, $(p \vee q) \Rightarrow q$ = T


---

## Q10 · Matrices · OK · PDF page 6

Let $A = [a_{ij}]$ be a square matrix of order 3 such that $a_{ij} = 2^{j - i}$, for all $i, j = 1, 2, 3$. Then, the matrix $A^2 + A^3 + \ldots + A^{10}$ is equal to :

- **(A)** $\left(\frac{3^{10} - 3}{2}\right)A$ ✅
- **(B)** $\left(\frac{3^{10} - 1}{2}\right)A$
- **(C)** $\left(\frac{3^{10} + 1}{2}\right)A$
- **(D)** $\left(\frac{3^{10} + 3}{2}\right)A$

**Answer:** A

**Solution:**

$A = \begin{bmatrix} 1 & 2 & 2^2 \\ 2^{-1} & 1 & 2 \\ 2^{-2} & 2^{-1} & 1 \end{bmatrix} \Rightarrow A^2 = 3A,\ A^3 = 3^2A,\ \ldots\ldots,\ A^{10} = 3^9A$

Now,

$A^2 + A^3 + \ldots + A^{10}$

$= 3A + 3^2A + \ldots\ldots + 3^9A$

$= (3 + 3^2 + 3^3 + \ldots\ldots + 3^9)A$

$= \frac{3(3^9 - 1)}{2}A = \left(\frac{3^{10} - 3}{2}\right)A$


---

## Q11 · Relations and Functions · OK · PDF page 6

Let a set $A = A_1 \cup A_2 \cup \ldots \cup A_k$, where $A_i \cap A_j = \phi$ for $i \ne j$, $1 \le i, j \le k$. Define the relation R from A to A by $R = \{(x, y) : y \in A_i$ if and only if $x \in A_i,\ 1 \le i \le k\}$. Then, R is :

- **(A)** reflexive, symmetric but not transitive
- **(B)** reflexive, transitive but not symmetric
- **(C)** reflexive but not symmetric and transitive
- **(D)** an equivalence relation ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q12 · Sequences and Series · OK · PDF page 7

Let $\{a_n\}_{n=0}^{\infty}$ be a sequence such that $a_0 = a_1 = 0$ and $a_{n+2} = 2a_{n+1} - a_n + 1$ for all $n \ge 0$. Then, $\sum_{n=2}^{\infty} \frac{a_n}{7^n}$ is equal to :

- **(A)** $\frac{6}{343}$
- **(B)** $\frac{7}{216}$
- **(C)** $\frac{8}{343}$
- **(D)** $\frac{49}{216}$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q13 · Straight Lines · OK · PDF page 7

The distance between the two points A and A' which lie on $y = 2$ such that both the line segments AB and A'B (where B is the point $(2, 3)$) subtend angle $\frac{\pi}{4}$ at the origin, is equal to :

- **(A)** 10
- **(B)** $\frac{48}{5}$
- **(C)** $\frac{52}{5}$ ✅
- **(D)** 3

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q14 · Application of Derivatives · OK · PDF page 7

A wire of length 22 m is to be cut into two pieces. One of the pieces is to be made into a square and the other into an equilateral triangle. Then, the length of the side of the equilateral triangle, so that the combined area of the square and the equilateral triangle is minimum, is :

- **(A)** $\frac{22}{9 + 4\sqrt{3}}$
- **(B)** $\frac{66}{9 + 4\sqrt{3}}$ ✅
- **(C)** $\frac{22}{4 + 9\sqrt{3}}$
- **(D)** $\frac{66}{4 + 9\sqrt{3}}$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q15 · Inverse Trigonometric Functions · OK · PDF page 8

The domain of the function $\cos^{-1}\left(\frac{2\sin^{-1}\left(\frac{1}{4x^2 - 1}\right)}{\pi}\right)$ is :

- **(A)** $\mathbf{R} - \left\{-\frac{1}{2}, \frac{1}{2}\right\}$
- **(B)** $(-\infty, -1] \cup [1, \infty) \cup \{0\}$
- **(C)** $\left(-\infty, \frac{-1}{2}\right) \cup \left(\frac{1}{2}, \infty\right) \cup \{0\}$
- **(D)** $\left(-\infty, \frac{-1}{\sqrt{2}}\right] \cup \left[\frac{1}{\sqrt{2}}, \infty\right) \cup \{0\}$ ✅

**Answer:** D

**Solution:**

$-1 \le \frac{2\sin^{-1}\left(\frac{1}{4x^2 - 1}\right)}{\pi} \le 1$

$\Rightarrow -\frac{\pi}{2} \le \sin^{-1}\left(\frac{1}{4x^2 - 1}\right) \le \frac{\pi}{2}$

$\Rightarrow -1 \le \frac{1}{4x^2 - 1} \le 1$

$\Rightarrow 0 \le \frac{x^2}{(2x - 1)(2x + 1)}$ and $\frac{(\sqrt{2}x - 1)(\sqrt{2}x - 1)}{(2x - 1)(2x + 1)} \ge 0$

<img src="images/jeemain-2022-06-29-s1-mat-q15/1.png" alt="Two number lines. First: open circles at -1/2 and 1/2 with a filled point at 0; the regions left of -1/2 and right of 1/2 are shaded. Second: filled points at -1/sqrt(2) and 1/sqrt(2), open circles at -1/2 and 1/2; the regions left of -1/sqrt(2), between -1/2 and 1/2, and right of 1/sqrt(2) are shaded">

Domain $\left(-\infty, -\frac{1}{\sqrt{2}}\right] \cup \{0\} \cup \left[\frac{1}{\sqrt{2}}, \infty\right)$


---

## Q16 · Binomial Theorem · OK · PDF page 8

If the constant term in the expansion of $\left(3x^3 - 2x^2 + \frac{5}{x^5}\right)^{10}$ is $2^k \cdot l$, where l is an odd integer, then the value of k is equal to :

- **(A)** 6
- **(B)** 7
- **(C)** 8
- **(D)** 9 ✅

**Answer:** D

**Solution:**

$\left(3x^3 - 2x^2 + \frac{5}{x^5}\right)^{10} = x^{-50}(3x^8 - 2x^7 + 5)^{10}$

constant term in $x^{-50}(3x^8 - 2x^7 + 5)^{10}$

coefficient of $x^{50}$ in $(3x^8 - 2x^7 + 5)^{10}$

coefficient of $x^{50}$ in $\sum \frac{10!}{r_1!\,r_2!\,r_3!}(3)^{r_1}(-2)^{r_2}(5)^{r_3} \cdot x^{8r_1 + 7r_2}$

such that $r_1 + r_2 + r_3 = 10$ and $8r_1 + 7r_2 = 50$

$\Rightarrow r_1 = 1;\ r_2 = 6$ and $r_3 = 3$

Hence constant term is $= \frac{10!}{1!\,6!\,3!}(3)(-2)^6(5)^3 = \frac{10!}{6!\,3!}(3)(2)^6(5)^3 = 2^9 \times 5^4 \times 21$

Hence $k = 9$


---

## Q17 · Integrals · OK · PDF page 9

$\int_0^5 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx$, where $[t]$ denotes greatest integer less than or equal to t, is equal to :

- **(A)** -3
- **(B)** -2
- **(C)** 2
- **(D)** 0 ✅

**Answer:** D

**Solution:**

$\int_0^5 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx$

$= \int_0^2 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx + \int_2^4 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx + \int_4^5 \cos\left(\pi\left(x - \left[\frac{x}{2}\right]\right)\right)dx$

$= \int_0^2 \cos(\pi x - 0)dx + \int_2^4 \cos(\pi x - \pi)dx + \int_4^5 \cos(\pi x - 2\pi)dx$

$= \left[\frac{\sin\pi x}{\pi}\right]_0^2 - \left[\frac{\sin\pi x}{\pi}\right]_2^4 + \left[\frac{\sin\pi x}{\pi}\right]_4^5$

$= 0$


---

## Q18 · Conic Sections · OK · PDF page 10

Let PQ be a focal chord of the parabola $y^2 = 4x$ such that it subtends an angle of $\frac{\pi}{2}$ at the point $(3, 0)$. Let the line segment PQ be also a focal chord of the ellipse $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $a^2 \gt b^2$. If e is the eccentricity of the ellipse E, then the value of $\frac{1}{e^2}$ is equal to :

- **(A)** $1 + \sqrt{2}$
- **(B)** $3 + 2\sqrt{2}$ ✅
- **(C)** $1 + 2\sqrt{3}$
- **(D)** $4 + 5\sqrt{3}$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q19 · Conic Sections · OK · PDF page 10

Let the tangent to the circle $C_1 : x^2 + y^2 = 2$ at the point $M(-1, 1)$ intersect the circle $C_2 : (x - 3)^2 + (y - 2)^2 = 5$, at two distinct points A and B. If the tangents to $C_2$ at the points A and B intersect at N, then the area of the triangle ANB is equal to :

- **(A)** $\frac{1}{2}$
- **(B)** $\frac{2}{3}$
- **(C)** $\frac{1}{6}$ ✅
- **(D)** $\frac{5}{3}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2022-06-29-s1-mat-q19/1.png" alt="The circle C1: x^2 + y^2 = 2 with centre (0, 0) and the point P(-1, 1) on it; the tangent line at P cuts the circle C2: x^2 + y^2 - 6x - 4y + 8 = 0 with centre (3, 2) at points A and B; the tangents to C2 at A and B meet at N above the line">

Equation of tangent to circle $x^2 + y^2 = 2$ at point $P(-1, 1)$ is

$T = 0$

$x(-1) + y(1) = 2$

$-x + y = 2$

$x - y + 2 = 0$ $\ldots(1)$

Let point $N(h, k)$

Equation of chord of contact of circle (2) drawn from point $N(h, k)$ is

$T = 0$

$hx + ky - 3(x + h) - 2(y + k) + 8 = 0$

$(h - 3)x + (k - 2)y - 3h - 2k + 8 = 0$ $\ldots(2)$

by comparing (1) and (2)

$\frac{h - 3}{1} = \frac{k - 2}{-1} = \frac{3h + 2k - 8}{-2}$

$-h + 3 = k - 2$ and $-2h + 6 = 3h + 2k - 8$

$h + k = 5$ $\quad 5h + 2k = 14$

So, $N\left(\frac{4}{3}, \frac{11}{3}\right)$

Point of intersection of chord AB and circle (2)

$(x - 3)^2 + x^2 = 5$

$2x^2 - 6x + 4 = 0$

$x^2 - 3x + 2 = 0$

$\Rightarrow x = 1, 2$

So, $A(1, 3)$ and $B(2, 4)$

Now area of $\Delta ANB = \frac{1}{2}\begin{vmatrix} 1 & 3 & 1 \\ 2 & 4 & 1 \\ \frac{4}{3} & \frac{11}{3} & 1 \end{vmatrix} = \frac{1}{2}\left[1\left(4 - \frac{11}{3}\right) - 3\left(2 - \frac{4}{3}\right) + 1\left(\frac{22}{3} - \frac{16}{3}\right)\right]$

$= \frac{1}{2}\left[\frac{1}{3} - \frac{6}{3} + \frac{6}{3}\right] = \frac{1}{6}$ square unit.


---

## Q20 · Statistics · OK · PDF page 10

Let the mean and the variance of 5 observations $x_1, x_2, x_3, x_4, x_5$ be $\frac{24}{5}$ and $\frac{194}{25}$ respectively. If the mean and variance of the first 4 observation are $\frac{7}{2}$ and a respectively, then $(4a + x_5)$ is equal to :

- **(A)** 13
- **(B)** 15 ✅
- **(C)** 17
- **(D)** 18

**Answer:** B

**Solution:**

$\frac{x_1 + x_2 + x_3 + x_4 + x_5}{5} = \frac{24}{5}$

$\Rightarrow x_1 + x_2 + x_3 + x_4 + x_5 = 24$ $\ldots(1)$

and $\frac{x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2}{5} - \left(\frac{24}{5}\right)^2 = \frac{194}{25}$

$\frac{x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2}{5} = \frac{194}{25} + \frac{576}{25} = \frac{770}{25}$

$x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 = 154$ $\ldots\ldots(2)$

Now $\frac{x_1 + x_2 + x_3 + x_4}{4} = \frac{7}{2}$

$\Rightarrow x_1 + x_2 + x_3 + x_4 = 14$ $\ldots\ldots(3)$

$\Rightarrow \frac{x_1^2 + x_2^2 + x_3^2 + x_4^2}{4} - \left(\frac{7}{2}\right)^2 = a$

$\frac{154 - x_5^2}{4} - \frac{49}{4} = a$

$\frac{154}{4} - \frac{49}{4} - \frac{x_5^2}{4} = a$

$4a + x_5^2 = 105$

from equation (1) and (3)

$x_5 = 10,\ 4a = 5$

$\Rightarrow 4a + x_5 = 5 + 10 = 15$


---

## Q21 · Complex Numbers and Quadratic Equations · OK · PDF page 12

Let $S = \{z \in \mathbf{C} : |z - 2| \le 1,\ z(1 + i) + \bar{z}(1 - i) \le 2\}$. Let $|z - 4i|$ attains minimum and maximum values, respectively, at $z_1 \in S$ and $z_2 \in S$. If $5(|z_1|^2 + |z_2|^2) = \alpha + \beta\sqrt{5}$, where $\alpha$ and $\beta$ are integers, then the value of $\alpha + \beta$ is equal to \_\_\_\_\_\_\_.


**Answer:** 26 (± 0)

**Solution:**

*No solution in the source.*


---

## Q22 · Differential Equations · OK · PDF page 12

Let $y = y(x)$ be the solution of the differential equation

$\frac{dy}{dx} + \frac{\sqrt{2}y}{2\cos^4 x - \cos 2x} = xe^{\tan^{-1}(\sqrt{2}\cot 2x)}$, $0 \lt x \lt \frac{\pi}{2}$ with $y\left(\frac{\pi}{4}\right) = \frac{\pi^2}{32}$.

If $y\left(\frac{\pi}{3}\right) = \frac{\pi^2}{18}e^{-\tan^{-1}(\alpha)}$, then the value of $3\alpha^2$ is equal to \_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

*No solution in the source.*


---

## Q23 · Three Dimensional Geometry · OK · PDF page 12

Let d be the distance between the foot of perpendiculars of the points $P(1, 2, -1)$ and $Q(2, -1, 3)$ on the plane $-x + y + z = 1$. Then $d^2$ is equal to \_\_\_\_\_\_\_.


**Answer:** 26 (± 0)

**Solution:**

*No solution in the source.*


---

## Q24 · Trigonometric Functions · OK · PDF page 13

The number of elements in the set $S = \{\theta \in [-4\pi, 4\pi] : 3\cos^2 2\theta + 6\cos 2\theta - 10\cos^2\theta + 5 = 0\}$ is \_\_\_\_\_\_\_.


**Answer:** 32 (± 0)

**Solution:**

*No solution in the source.*


---

## Q25 · Trigonometric Functions · OK · PDF page 13

The number of solutions of the equation $2\theta - \cos^2\theta + \sqrt{2} = 0$ in $\mathbf{R}$ is equal to \_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$4\theta - (1 + \cos 2\theta) + 2\sqrt{2} = 0$

$1 + \cos 2\theta = 4\theta + 2\sqrt{2}$

<img src="images/jeemain-2022-06-29-s1-mat-q25/1.png" alt="Graphs of y = 1 + cos 2x, a wave between 0 and 2 through (pi/4, 1), and the steep straight line y = 4x + 2 sqrt(2) with y-intercept 2 sqrt(2) and x-intercept near -0.7; the line meets the curve only once, near the left of the y-axis">

by graph clearly only one solution


---

## Q26 · Inverse Trigonometric Functions · OK · PDF page 13

$50\tan\left(3\tan^{-1}\left(\frac{1}{2}\right) + 2\cos^{-1}\left(\frac{1}{\sqrt{5}}\right)\right) + 4\sqrt{2}\tan\left(\frac{1}{2}\tan^{-1}(2\sqrt{2})\right)$ is equal to \_\_\_\_\_\_\_.


**Answer:** 29 (± 0)

**Solution:**

*No solution in the source.*


---

## Q27 · Relations and Functions · OK · PDF page 13

Let $c, k \in \mathbf{R}$. If $f(x) = (c + 1)x^2 + (1 - c^2)x + 2k$ and $f(x + y) = f(x) + f(y) - xy$, for all $x, y \in \mathbf{R}$, then the value of $|2(f(1) + f(2) + f(3) + \ldots\ldots + f(20))|$ is equal to \_\_\_\_\_\_\_.


**Answer:** 3395 (± 0)

**Solution:**

*No solution in the source.*


---

## Q28 · Conic Sections · OK · PDF page 14

Let $H : \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$, $a \gt 0, b \gt 0$, be a hyperbola such that the sum of lengths of the transverse and the conjugate axes is $4(2\sqrt{2} + \sqrt{14})$. If the eccentricity H is $\frac{\sqrt{11}}{2}$, then the value of $a^2 + b^2$ is equal to \_\_\_\_\_\_\_.


**Answer:** 88 (± 0)

**Solution:**

$e^2 = 1 + \frac{b^2}{a^2} \Rightarrow \frac{11}{4} = 1 + \frac{b^2}{a^2}$

$\Rightarrow 7a^2 = 4b^2$

$\Rightarrow b^2 = \frac{7}{4}a^2$ $\ldots\ldots\ldots(1)$

So hyperbola is $\frac{x^2}{a^2} - \frac{y^2}{\left(\frac{7}{4}a^2\right)} = 1$

Sum of lengths of transverse axis and conjugate axis

$\Rightarrow 2a + \sqrt{7}\,a = \left(2\sqrt{2} + \sqrt{14}\right)4$

$(2 + \sqrt{7})a = 4\sqrt{2}(2 + \sqrt{7})$

$\Rightarrow a = 4\sqrt{2}$

and $b^2 = 56$

Hence $a^2 + b^2 = 32 + 56 = 88$


---

## Q29 · Three Dimensional Geometry · OK · PDF page 14

Let $P_1 : \vec{r} \cdot (2\hat{i} + \hat{j} - 3\hat{k}) = 4$ be a plane. Let $P_2$ be another plane which passes through the points $(2, -3, 2)$, $(2, -2, -3)$ and $(1, -4, 2)$. If the direction ratios of the line of intersection of $P_1$ and $P_2$ be $16, \alpha, \beta$, then the value of $\alpha + \beta$ is equal to \_\_\_\_\_\_\_.


**Answer:** 28 (± 0)

**Solution:**

*No solution in the source.*


---

## Q30 · Permutations and Combinations · OK · PDF page 14

Let $b_1b_2b_3b_4$ be a 4-element permutation with $b_i \in \{1, 2, 3, \ldots\ldots, 100\}$ for $1 \le i \le 4$ and $b_i \ne b_j$ for $i \ne j$, such that either $b_1, b_2, b_3$ are consecutive integers or $b_2, b_3, b_4$ are consecutive integers. Then the number of such permutations $b_1b_2b_3b_4$ is equal to \_\_\_\_\_\_\_.


**Answer:** 18915 (± 0)

**Solution:**

*No solution in the source.*
