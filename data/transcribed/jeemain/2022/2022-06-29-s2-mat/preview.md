# 29 Jun 2022 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-06-29-s2/resonance_Mathematics.pdf`


---

## Q1 · Complex Numbers and Quadratic Equations · OK · PDF page 2

Let $\alpha$ be a root of the equation $1 + x^2 + x^4 = 0$.

Then the value of $\alpha^{1011} + \alpha^{2022} - \alpha^{3033}$ is equal to:

- **(A)** 1 ✅
- **(B)** $\alpha$
- **(C)** $1 + \alpha$
- **(D)** $1 + 2\alpha$

**Answer:** A

**Solution:**

$x^4 + x^2 + 1 = 0$

$\alpha$ is a root $\therefore\ \alpha^4 + \alpha^2 + 1 = 0$

$\Rightarrow \alpha^2 = \omega$ or $\omega^2$

Now $\alpha^{1011} + \alpha^{2022} - \alpha^{3033}$

$= \alpha\cdot(\alpha^2)^{505} + (\alpha^2)^{1011} - \alpha\cdot(\alpha^2)^{1516}$

$= \alpha\cdot\omega^{505} + \omega^{1011} - \alpha\cdot\omega^{1516}$

$= \alpha\omega + 1 - \alpha\omega$

$= 1$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

Let $\arg(z)$ represent the principal argument of the complex number $z$. Then, $|z| = 3$ and $\arg(z - 1) - \arg(z + 1) = \frac{\pi}{4}$ intersect

- **(A)** exactly at one point.
- **(B)** exactly at two points.
- **(C)** nowhere. ✅
- **(D)** at infinitely many points.

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q3 · Matrices · OK · PDF page 2

Let $A = \begin{pmatrix} 2 & -1 \\ 0 & 2 \end{pmatrix}$. If $B = I - {}^5C_1(\operatorname{adj}A) + {}^5C_2(\operatorname{adj}A)^2 - \ldots - {}^5C_5(\operatorname{adj}A)^5$, then the sum of all elements of the matrix $B$ is

- **(A)** -5
- **(B)** -6
- **(C)** -7 ✅
- **(D)** -8

**Answer:** C

**Solution:**

$B = (I - \operatorname{adj}A)^5 = \left(\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} - \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}\right)^5 = \begin{pmatrix} -1 & -1 \\ 0 & -1 \end{pmatrix}^5 = C^5$

$C^2 = \begin{pmatrix} -1 & -1 \\ 0 & -1 \end{pmatrix}\begin{pmatrix} -1 & -1 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$

$C^4 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}$

$B = C^4 C = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} -1 & -1 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} -1 & -5 \\ 0 & -1 \end{pmatrix}$

Sum of elements $= (-1) + (-5) + (-1) = -7$


---

## Q4 · Sequences and Series · OK · PDF page 3

The sum of the infinite series $1 + \frac{5}{6} + \frac{12}{6^2} + \frac{22}{6^3} + \frac{35}{6^4} + \frac{51}{6^5} + \frac{70}{6^6} + \ldots$ is equal to:

- **(A)** $\frac{425}{216}$
- **(B)** $\frac{429}{216}$
- **(C)** $\frac{288}{125}$ ✅
- **(D)** $\frac{280}{125}$

**Answer:** C

**Solution:**

Let $S = 1 + \frac{5}{6} + \frac{12}{6^2} + \frac{22}{6^3} + \ldots$ ................ (1)

$\frac{S}{6} = \frac{1}{6} + \frac{5}{6^2} + \frac{12}{6^3} + \ldots$ ................ (2)

Equation (1) – (2)

$\frac{5S}{6} = 1 + \frac{4}{6} + \frac{7}{6^2} + \frac{10}{6^3} + \ldots$ ................ (3)

$\frac{5S}{36} = \frac{1}{6} + \frac{4}{6^2} + \frac{7}{6^3} + \ldots$ ................ (4)

Equation (3) – (4)

$\frac{25S}{36} = 1 + \frac{3}{6} + \frac{3}{6^2} + \frac{3}{6^3} + \ldots$

$= 1 + \frac{\frac{3}{6}}{1 - \frac{1}{6}} = 1 + \frac{3}{5}$

$\frac{25S}{36} = \frac{8}{5} \Rightarrow S = \frac{288}{125}$


---

## Q5 · Limits and Derivatives · OK · PDF page 4

The value of $\displaystyle\lim_{x \to 1} \frac{(x^2 - 1)\sin^2(\pi x)}{x^4 - 2x^3 + 2x - 1}$ is equal to:

- **(A)** $\frac{\pi^2}{6}$
- **(B)** $\frac{\pi^2}{3}$
- **(C)** $\frac{\pi^2}{2}$
- **(D)** $\pi^2$ ✅

**Answer:** D

**Solution:**

Given

$\displaystyle\lim_{x \to 1} \frac{(x^2 - 1)\sin^2 \pi x}{x^4 - 2x^3 + 2x - 1}$

$= \displaystyle\lim_{x \to 1} \frac{(x - 1)(x + 1)\sin^2 \pi x}{(x - 1)^3(x + 1)}$

Put $x = 1 + h$

$= \displaystyle\lim_{h \to 0} \frac{\sin^2 \pi(1 + h)}{(1 + h - 1)^2}$

$\displaystyle\lim_{h \to 0} \pi^2 \frac{\sin^2 \pi h}{\pi^2 h^2} = \pi^2$


---

## Q6 · Application of Derivatives · OK · PDF page 4

Let $f : \mathbf{R} \to \mathbf{R}$ be a function defined by $f(x) = (x - 3)^{n_1}(x - 5)^{n_2}$, $n_1, n_2 \in \mathbf{N}$. Then, which of the following is NOT true?

- **(A)** For $n_1 = 3,\ n_2 = 4$, there exists $\alpha \in (3, 5)$ where $f$ attains local maxima.
- **(B)** For $n_1 = 4,\ n_2 = 3$, there exists $\alpha \in (3, 5)$ where $f$ attains local minima.
- **(C)** For $n_1 = 3,\ n_2 = 5$, there exists $\alpha \in (3, 5)$ where $f$ attains local maxima. ✅
- **(D)** For $n_1 = 4,\ n_2 = 6$, there exists $\alpha \in (3, 5)$ where $f$ attains local maxima.

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q7 · Integrals · OK · PDF page 5

Let $f$ be a real valued continuous function on $[0, 1]$ and $f(x) = x + \int_0^1 (x - t)f(t)\,dt$.

Then, which of the following points $(x, y)$ lies on the curve $y = f(x)$?

- **(A)** $(2, 4)$
- **(B)** $(1, 2)$
- **(C)** $(4, 17)$
- **(D)** $(6, 8)$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q8 · Application of Integrals · OK · PDF page 5

If $\int_0^2 \left(\sqrt{2x} - \sqrt{2x - x^2}\right)dx = \int_0^1 \left(1 - \sqrt{1 - y^2} - \frac{y^2}{2}\right)dy + \int_1^2 \left(2 - \frac{y^2}{2}\right)dy + I$, then $I$ equals

- **(A)** $\int_0^1 \left(1 + \sqrt{1 - y^2}\right)dy$
- **(B)** $\int_0^1 \left(\frac{y^2}{2} - \sqrt{1 - y^2} + 1\right)dy$
- **(C)** $\int_0^1 \left(1 - \sqrt{1 - y^2}\right)dy$ ✅
- **(D)** $\int_0^1 \left(\frac{y^2}{2} + \sqrt{1 - y^2} + 1\right)dy$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q9 · Differential Equations · OK · PDF page 6

If $y = y(x)$ is the solution of the differential equation $\left(1 + e^{2x}\right)\frac{dy}{dx} + 2\left(1 + y^2\right)e^x = 0$ and $y(0) = 0$, then $6\left[y'(0) + \left(y\left(\log_e \sqrt{3}\right)\right)^2\right]$ is equal to

- **(A)** 2
- **(B)** -2
- **(C)** -4 ✅
- **(D)** -1

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q10 · Conic Sections · OK · PDF page 6

Let $P : y^2 = 4ax,\ a \gt 0$ be a parabola with focus $S$. Let the tangents to the parabola $P$ make an angle of $\frac{\pi}{4}$ with the line $y = 3x + 5$ touch the parabola $P$ at $A$ and $B$. Then the value of $a$ for which $A$, $B$ and $S$ are collinear is

- **(A)** 8 only
- **(B)** 2 only
- **(C)** $\frac{1}{4}$ only
- **(D)** any $a \gt 0$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q11 · Conic Sections · BONUS · PDF page 6

Let a triangle $ABC$ be inscribed in the circle $x^2 - \sqrt{2}(x + y) + y^2 = 0$ such that $\angle BAC = \frac{\pi}{2}$. If the length of side $AB$ is $\sqrt{2}$, then the area of the $\Delta ABC$ is equal to :

- **(A)** $\left(\sqrt{2} + \sqrt{6}\right)/3$ ✅
- **(B)** $\left(\sqrt{6} + \sqrt{3}\right)/2$ ✅
- **(C)** $\left(3 + \sqrt{3}\right)/4$ ✅
- **(D)** $\left(\sqrt{6} + 2\sqrt{3}\right)/4$ ✅

**Answer:** A, B, C, D

> ⚠️ Both NTA and Resonance give Bonus. No solution is printed. (The circle has radius 1, so $BC = 2$ and $AC = \sqrt{2}$, giving area 1, which is not among the options.)

**Solution:**

*No solution in the source.*


---

## Q12 · Three Dimensional Geometry · OK · PDF page 7

Let $\frac{x - 2}{3} = \frac{y + 1}{-2} = \frac{z + 3}{-1}$ lie on the plane $px - qy + z = 5$, for some $p, q \in \mathbf{R}$. The shortest distance of the plane from the origin is:

- **(A)** $\sqrt{\frac{3}{109}}$
- **(B)** $\sqrt{\frac{5}{142}}$ ✅
- **(C)** $\frac{5}{\sqrt{71}}$
- **(D)** $\frac{1}{\sqrt{142}}$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q13 · Straight Lines · OK · PDF page 7

The distance of the origin from the centroid of the triangle whose two sides have the equations $x - 2y + 1 = 0$ and $2x - y - 1 = 0$ and whose orthocenter is $\left(\frac{7}{3}, \frac{7}{3}\right)$ is:

- **(A)** $\sqrt{2}$
- **(B)** 2
- **(C)** $2\sqrt{2}$ ✅
- **(D)** 4

**Answer:** C

**Solution:**

The sides $2x - y - 1 = 0$ and $x - 2y + 1 = 0$ meet at $A(1, 1)$. Let the triangle be $ABC$ with $B(2, 3)$ and $C(3, 2)$ on these sides, and orthocenter $\left(\frac{7}{3}, \frac{7}{3}\right)$.

Altitude through $B$ is $2x + y + \lambda = 0$

$\Rightarrow \frac{14}{3} + \frac{7}{3} + \lambda = 0$

$\lambda = -7$

$\therefore$ altitude is $2x + y - 7 = 0$

Equation of $AB$ is $2x - y - 1 = 0$

$\therefore B(2, 3)$, similarly $C(3, 2)$

$\therefore$ centroid $G(2, 2)$

$\therefore OG = \sqrt{4 + 4} = 2\sqrt{2}$


---

## Q14 · Three Dimensional Geometry · OK · PDF page 8

Let $Q$ be the mirror image of the point $P(1, 2, 1)$ with respect to the plane $x + 2y + 2z = 16$. Let $T$ be a plane passing through the point $Q$ and contains the line $\vec{r} = -\hat{k} + \lambda(\hat{i} + \hat{j} + 2\hat{k}),\ \lambda \in \mathbf{R}$. Then, which of the following points lies on $T$?

- **(A)** $(2, 1, 0)$
- **(B)** $(1, 2, 1)$ ✅
- **(C)** $(1, 2, 2)$
- **(D)** $(1, 3, 2)$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q15 · Vector Algebra · OK · PDF page 8

Let $A, B, C$ be three points whose position vectors respectively are

$\vec{a} = \hat{i} + 4\hat{j} + 3\hat{k}$

$\vec{b} = 2\hat{i} + \alpha\hat{j} + 4\hat{k},\ \alpha \in \mathbf{R}$

$\vec{c} = 3\hat{i} - 2\hat{j} + 5\hat{k}$

If $\alpha$ is the smallest positive integer for which $\vec{a}, \vec{b}, \vec{c}$ are noncollinear, then the length of the median, in $\Delta ABC$, through $A$ is :

- **(A)** $\frac{\sqrt{82}}{2}$ ✅
- **(B)** $\frac{\sqrt{62}}{2}$
- **(C)** $\frac{\sqrt{69}}{2}$
- **(D)** $\frac{\sqrt{66}}{2}$

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q16 · Probability · OK · PDF page 9

The probability that a relation $R$ from $\{x, y\}$ to $\{x, y\}$ is both symmetric and transitive, is equal to

- **(A)** $\frac{5}{16}$ ✅
- **(B)** $\frac{9}{16}$
- **(C)** $\frac{11}{16}$
- **(D)** $\frac{13}{16}$

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q17 · Statistics · OK · PDF page 9

The number of values of $a \in \mathbf{N}$ such that the variance of $3, 7, 12, a, 43 - a$ is a natural number is:

- **(A)** 0 ✅
- **(B)** 2
- **(C)** 5
- **(D)** infinite

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q18 · Trigonometric Functions · OK · PDF page 9

From the base of a pole of height 20 meter, the angle of elevation of the top of a tower is $60^\circ$. The pole subtends an angle $30^\circ$ at the top of the tower. Then the height of the tower is:

- **(A)** $15\sqrt{3}$
- **(B)** $20\sqrt{3}$
- **(C)** $20 + 10\sqrt{3}$
- **(D)** 30 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2022-06-29-s2-mat-q18/1.png" alt="Tower AB with top A and pole CD of height 20 on level ground, BD = x; E on AB level with C, EB = 20, AE = y, AC = 20; angle ADB = 60 degrees, angle ADC = 30 degrees, and 30 degrees at A on each side of AD">

In $\Delta ABD$

$\tan 60^\circ = \frac{20 + y}{x}$ ........(1)

In $\Delta AEC$

$\cos 60^\circ = \frac{y}{20} = \frac{1}{2} \Rightarrow y = 10$ ........(2)

height of tower $= 20 + y = 30$ m


---

## Q19 · Sets · OK · PDF page 10

Negation of the Boolean statement $(p \vee q) \Rightarrow ((\sim r) \vee p)$ is equivalent to

- **(A)** $p \wedge (\sim q) \wedge r$
- **(B)** $(\sim p) \wedge (\sim q) \wedge r$
- **(C)** $(\sim p) \wedge q \wedge r$ ✅
- **(D)** $p \wedge q \wedge (\sim r)$

**Answer:** C

**Solution:**

Given $(p \vee q) \Rightarrow (\sim r) \vee p$

$\therefore$ Negation is $(p \vee q) \wedge \sim(\sim r \vee p)$

$= (p \vee q) \wedge (r \wedge \sim p)$

$= (q \wedge \sim p) \wedge r$


---

## Q20 · Binomial Theorem · OK · PDF page 11

Let $n \ge 5$ be an integer. If $9^n - 8n - 1 = 64\alpha$ and $6^n - 5n - 1 = 25\beta$, then $\alpha - \beta$ is equal to

- **(A)** $1 + {}^nC_2(8 - 5) + {}^nC_3(8^2 - 5^2) + \ldots + {}^nC_n(8^{n-1} - 5^{n-1})$
- **(B)** $1 + {}^nC_3(8 - 5) + {}^nC_4(8^2 - 5^2) + \ldots + {}^nC_n(8^{n-2} - 5^{n-2})$
- **(C)** ${}^nC_3(8 - 5) + {}^nC_4(8^2 - 5^2) + \ldots + {}^nC_n(8^{n-2} - 5^{n-2})$ ✅
- **(D)** ${}^nC_4(8 - 5) + {}^nC_5(8^2 - 5^2) + \ldots + {}^nC_n(8^{n-3} - 5^{n-3})$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q21 · Vector Algebra · OK · PDF page 11

Let $\vec{a} = \hat{i} - 2\hat{j} + 3\hat{k},\ \vec{b} = \hat{i} + \hat{j} + \hat{k}$ and $\vec{c}$ be a vector such that $\vec{a} + \left(\vec{b} \times \vec{c}\right) = \vec{0}$ and $\vec{b} \cdot \vec{c} = 5$. Then, the value of $3\left(\vec{c} \cdot \vec{a}\right)$ is equal to \_\_\_.


**Answer:** 10 (± 0)

**Solution:**

*No solution in the source.*


---

## Q22 · Differential Equations · OK · PDF page 11

Let $y = y(x),\ x \gt 1$, be the solution of the differential equation $(x - 1)\frac{dy}{dx} + 2xy = \frac{1}{x - 1}$, with $y(2) = \frac{1 + e^4}{2e^4}$. If $y(3) = \frac{e^\alpha + 1}{\beta e^\alpha}$, then the value of $\alpha + \beta$ is equal to \_\_\_.


**Answer:** 14 (± 0)

**Solution:**

*No solution in the source.*


---

## Q23 · Sequences and Series · OK · PDF page 11

Let 3, 6, 9, 12, … upto 78 terms and 5, 9, 13, 17, … upto 59 terms be two series. Then, the sum of the terms common to both the series is equal to \_\_\_.


**Answer:** 2223 (± 0)

**Solution:**

3, 6, 9 ……… upto 78th term

$t_{78} = 3 + (78 - 1)\,3 = 234$

5, 9, 13, 17 … upto 59th term

$T_{59} = 5 + (59 - 1)\,4 = 237$

Now series of common term is

9, 21, 33 …

$t_n = 9 + (n - 1)\,12 \le 234$

$12n \le 237$

$n \le 19.75 \Rightarrow n = 19$

$\therefore S_{19} = \frac{19}{2}\,[18 + (19 - 1)12] = 19 \times 117 = 2223$


---

## Q24 · Trigonometric Functions · OK · PDF page 12

The number of solutions of the equation $\sin x = \cos^2 x$ in the interval $(0, 10)$ is \_\_\_.


**Answer:** 4 (± 0)

**Solution:**

Given equation $\sin x = \cos^2 x$

$\Rightarrow \sin^2 x + \sin x - 1 = 0$

$\Rightarrow \sin x = \frac{-1 \pm \sqrt{5}}{2}$

$\Rightarrow \sin x = \frac{\sqrt{5} - 1}{2}$

<img src="images/jeemain-2022-06-29-s2-mat-q24/1.png" alt="Graph of y = sin x from 0 to 10 with the horizontal line y = (sqrt 5 - 1)/2 cutting the curve at four points">

$\therefore$ Number of solutions $= 4$


---

## Q25 · Application of Integrals · OK · PDF page 12

For real numbers $a, b\ (a \gt b \gt 0)$, let

$\text{Area}\left\{(x, y) : x^2 + y^2 \le a^2 \text{ and } \frac{x^2}{a^2} + \frac{y^2}{b^2} \ge 1\right\} = 30\pi$

and

$\text{Area}\left\{(x, y) : x^2 + y^2 \ge b^2 \text{ and } \frac{x^2}{a^2} + \frac{y^2}{b^2} \le 1\right\} = 18\pi$

Then the value of $(a - b)^2$ is equal to \_\_\_.


**Answer:** 12 (± 0)

**Solution:**

*No solution in the source.*


---

## Q26 · Application of Derivatives · OK · PDF page 13

Let $f$ and $g$ be twice differentiable even functions on $(-2, 2)$ such that $f\left(\frac{1}{4}\right) = 0,\ f\left(\frac{1}{2}\right) = 0,\ f(1) = 1$ and $g\left(\frac{3}{4}\right) = 0,\ g(1) = 2$.

Then, the minimum number of solutions of $f(x)g''(x) + f'(x)g'(x) = 0$ in $(-2, 2)$ is equal to \_\_\_.


**Answer:** 4 (± 0)

**Solution:**

*No solution in the source.*


---

## Q27 · Binomial Theorem · OK · PDF page 13

Let the coefficients of $x^{-1}$ and $x^{-3}$ in the expansion of $\left(2x^{\frac{1}{5}} - \frac{1}{x^{\frac{1}{5}}}\right)^{15},\ x \gt 0$, be $m$ and $n$ respectively. If $r$ is a positive integer such that $mn^2 = {}^{15}C_r \cdot 2^r$, then the value of $r$ is equal to \_\_\_.


**Answer:** 5 (± 0)

**Solution:**

*No solution in the source.*


---

## Q28 · Permutations and Combinations · OK · PDF page 13

The total number of four digit numbers such that each of first three digits is divisible by the last digit, is equal to \_\_\_.


**Answer:** 1086 (± 0)

**Solution:**

*No solution in the source.*


---

## Q29 · Matrices · OK · PDF page 13

Let $M = \begin{bmatrix} 0 & -\alpha \\ \alpha & 0 \end{bmatrix}$, where $\alpha$ is a non-zero real number and $N = \sum_{k=1}^{49} M^{2k}$. If $(I - M^2)N = -2I$, then the positive integral value of $\alpha$ is \_\_\_.


**Answer:** 1 (± 0)

**Solution:**

*No solution in the source.*


---

## Q30 · Relations and Functions · OK · PDF page 13

Let $f(x)$ and $g(x)$ be two real polynomials of degree 2 and 1 respectively. If $f(g(x)) = 8x^2 - 2x$, and $g(f(x)) = 4x^2 + 6x + 1$, then the value of $f(2) + g(2)$ is \_\_\_.


**Answer:** 18 (± 0)

**Solution:**

*No solution in the source.*
