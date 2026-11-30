# 12 Jan 2019 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-01-12-s1/careerpoint_que_1733380775.pdf`


---

## Q1 · Application of Derivatives · OK · PDF page 29

The maximum area (in sq. units) of a rectangle having its base on the x-axis and its other two vertices on the parabola, $y = 12 - x^2$ such that the rectangle lies inside the parabola, is :

- **(A)** 36
- **(B)** $20\sqrt{2}$
- **(C)** $18\sqrt{3}$
- **(D)** 32 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-01-12-s1-mat-q1/1.png" alt="the downward parabola y = 12 - x squared with vertex (0, 12); a rectangle ABCD stands on the x-axis with A(-x1, 0), B(x1, 0), C(x1, 12 - x1 squared) and D on the parabola">

$AB = 2x_1$

$BC = 12 - x_1^2$

Area $A = 2x_1(12 - x_1^2)$

Area $A = 24x_1 - 2x_1^3$

for max & min $\dfrac{dA}{dx} = 0 \Rightarrow x_1 = 2$

$(\text{Area})_{\max} = 2(2)(12 - 4) = 32$


---

## Q2 · Probability · OK · PDF page 29

In a random experiment, a fair die is rolled until two fours are obtained in succession. The probability that the experiment will end in the fifth throw of the die is equal to :

- **(A)** $\frac{200}{6^5}$
- **(B)** $\frac{225}{6^5}$
- **(C)** $\frac{150}{6^5}$
- **(D)** $\frac{175}{6^5}$ ✅

**Answer:** D

**Solution:**

$= \dfrac{1 \times 5 \times 5 + 5 \times 1 \times 5 + 5 \times 5 \times 5}{6^5} = \dfrac{125 + 50}{6^5} = \dfrac{175}{6^5}$

OR

$= \dfrac{1}{6^2}\left(\dfrac{5^3}{6^3} + \dfrac{{}^{2}C_1\,5^2}{6^3}\right) = \dfrac{175}{6^5}$


---

## Q3 · Sets · OK · PDF page 30

Let $S = \{1, 2, 3, \ldots, 100\}$. The number of non-empty subsets A of S such that the product of elements in A is even is :

- **(A)** $2^{50} - 1$
- **(B)** $2^{50}(2^{50} - 1)$ ✅
- **(C)** $2^{100} - 1$
- **(D)** $2^{50} + 1$

**Answer:** B

> ⚠️ The printed working is garbled in places in the PDF; the working is typed as the intended reading (total subsets 2^100, all-odd subsets 2^50, both including the null set).

**Solution:**

Total $= 2^{100}$ (includes the null set)

Subsets with all elements odd $= 2^{50}$ (includes the null set)

Required $= 2^{100} - 2^{50}$

$= 2^{50}(2^{50} - 1)$


---

## Q4 · Complex Numbers and Quadratic Equations · OK · PDF page 30

If $\dfrac{z - \alpha}{z + \alpha}$ $(\alpha \in \mathbb{R})$ is a purely imaginary number and $|z| = 2$, then a value of $\alpha$ is :

- **(A)** $\frac{1}{2}$
- **(B)** $\sqrt{2}$
- **(C)** 2 ✅
- **(D)** 1

**Answer:** C

**Solution:**

If $\dfrac{z - \alpha}{z + \alpha}$ is purely imaginary

then $\dfrac{z - \alpha}{z + \alpha} + \overline{\left(\dfrac{z - \alpha}{z + \alpha}\right)} = 0$

$\dfrac{z - \alpha}{z + \alpha} + \dfrac{\bar{z} - \alpha}{\bar{z} + \alpha} = 0$

$z\bar{z} + z\alpha - \bar{z}\alpha - \alpha^2 + z\bar{z} - \alpha z + \alpha\bar{z} - \alpha^2 = 0$

$2|z|^2 - 2\alpha^2 = 0$

$|z|^2 = \alpha^2$

$4 = \alpha^2$

$\alpha = \pm 2$

According to option $\alpha = 2$


---

## Q5 · Integrals · OK · PDF page 30

Let f and g be continuous functions on $[0, a]$ such that $f(x) = f(a - x)$ and $g(x) + g(a - x) = 4$, then $\displaystyle\int_0^a f(x)\,g(x)\,dx$ is equal to :

- **(A)** $4\displaystyle\int_0^a f(x)\,dx$
- **(B)** $-3\displaystyle\int_0^a f(x)\,dx$
- **(C)** $\displaystyle\int_0^a f(x)\,dx$
- **(D)** $2\displaystyle\int_0^a f(x)\,dx$ ✅

**Answer:** D

**Solution:**

$I = \displaystyle\int_0^a f(x)g(x)\,dx$ ---------- (1)

$I = \displaystyle\int_0^a f(a - x)g(a - x)\,dx$

$I = \displaystyle\int_0^a f(x)\{4 - g(x)\}\,dx$

$I = \displaystyle\int_0^a 4f(x)\,dx - \int_0^a f(x)g(x)\,dx$

$I = 4\displaystyle\int_0^a f(x)\,dx - I$

$\Rightarrow 2I = 4\displaystyle\int_0^a f(x)\,dx$

$I = 2\displaystyle\int_0^a f(x)\,dx$


---

## Q6 · Vector Algebra · OK · PDF page 31

The sum of the distinct real values of $\mu$, for which the vectors, $\mu\hat{i} + \hat{j} + \hat{k},\ \hat{i} + \mu\hat{j} + \hat{k},\ \hat{i} + \hat{j} + \mu\hat{k}$ are co-planar, is :

- **(A)** 2
- **(B)** $-1$ ✅
- **(C)** 0
- **(D)** 1

**Answer:** B

**Solution:**

$\begin{vmatrix} \mu & 1 & 1 \\ 1 & \mu & 1 \\ 1 & 1 & \mu \end{vmatrix} = 0$

$\mu(\mu^2 - 1) - 1(\mu - 1) + 1(1 - \mu) = 0$

$\mu^3 - \mu - \mu + 1 + 1 - \mu = 0$

$\mu^3 - 3\mu + 2 = 0$

at $\mu = 1,\ 1 - 3 + 2 = 0$

Dividing $\mu^3 - 3\mu + 2$ by $(\mu - 1)$ gives the quotient $\mu^2 + \mu - 2$

$(\mu - 1)(\mu^2 + \mu - 2) = 0$

$(\mu - 1)(\mu - 1)(\mu + 2) = 0$

$\mu = 1, 1$ $\mu = -2$

Sum of distinct roots $= 1 + (-2) = -1$


---

## Q7 · Binomial Theorem · OK · PDF page 31

A ratio of the $5^{\text{th}}$ term from the beginning to the $5^{\text{th}}$ term from the end in the binomial expansion of $\left(2^{1/3} + \dfrac{1}{2(3)^{1/3}}\right)^{10}$ is :

- **(A)** $1 : 2(6)^{1/3}$
- **(B)** $1 : 4(16)^{1/3}$
- **(C)** $2(36)^{1/3} : 1$
- **(D)** $4(36)^{1/3} : 1$ ✅

**Answer:** D

**Solution:**

$\dfrac{(T_5)_{\text{start}}}{(T_5)_{\text{end}}} = \dfrac{{}^{10}C_4(2^{1/3})^4\left(\dfrac{1}{2 \cdot 3^{1/3}}\right)^4}{{}^{10}C_4(2^{1/3})^4\left(\dfrac{1}{2 \cdot 3^{1/3}}\right)^6}$

$= (2^{1/3})^2 \times (2 \cdot 3^{1/3})^2$

$= 2^{2/3 + 2} \cdot 3^{2/3}$

$= 2^{8/3} \cdot 3^{2/3}$

$= (2^8 \cdot 3^2)^{1/3}$

$= (2^2 \cdot 3^2)^{1/3} \cdot 2^2$

$= (36)^{1/3} \cdot 4 : 1$


---

## Q8 · Conic Sections · OK · PDF page 32

If the vertices of a hyperbola be at $(-2, 0)$ and $(2, 0)$ and one of its foci be at $(-3, 0)$, then which one of the following points does not lie on this hyperbola ?

- **(A)** $\left(6, 5\sqrt{2}\right)$ ✅
- **(B)** $\left(2\sqrt{6}, 5\right)$
- **(C)** $\left(-6, 2\sqrt{10}\right)$
- **(D)** $\left(4, \sqrt{15}\right)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-01-12-s1-mat-q8/1.png" alt="the two branches of a hyperbola opening left and right, with vertices (-2, 0) and (2, 0) on the x-axis and the y-axis through the centre O">

$2a = 4$

$a = 2$

$\pm ae = \pm 3$

$ae = 3$

$2e = 3$

$e = \dfrac{3}{2}$

$b^2 = a^2(e^2 - 1)$

$b^2 = 4\left(\dfrac{9}{4} - 1\right) = 4\left(\dfrac{5}{4}\right)$

Eq. of hyperbola

$\dfrac{x^2}{4} - \dfrac{y^2}{5} = 1$

$\left(6, 5\sqrt{2}\right)$ does not satisfy the curve.


---

## Q9 · Statistics · OK · PDF page 32

If the sum of the deviations of 50 observations from 30 is 50, then the mean of these observations is :

- **(A)** 31 ✅
- **(B)** 50
- **(C)** 51
- **(D)** 30

**Answer:** A

**Solution:**

By the given condition

$\displaystyle\sum_{i=1}^{50}(x_i - 30) = 50$

$\displaystyle\sum_{i=1}^{50} x_i = 1500 + 50$

$(\bar{x}) = \dfrac{1550}{50} = 31$


---

## Q10 · Sequences and Series · OK · PDF page 33

Let $S_k = \dfrac{1 + 2 + 3 + \ldots + k}{k}$. If $S_1^2 + S_2^2 + \ldots + S_{10}^2 = \dfrac{5}{12}A$, then A is equal to :

- **(A)** 283
- **(B)** 156
- **(C)** 301
- **(D)** 303 ✅

**Answer:** D

**Solution:**

$S_k = \dfrac{k(k + 1)}{2k} = \left(\dfrac{k + 1}{2}\right)$

$s_1^2 + s_2^2 + \ldots + s_{10}^2 = \displaystyle\sum_{k=1}^{10}\dfrac{1}{4}(k + 1)^2$

$= \dfrac{1}{4}\left\{2^2 + 3^2 + \ldots + (11)^2\right\}$

$= \dfrac{1}{4}\left[(1^2 + 2^2 + \ldots + 11^2) - 1^2\right] = \dfrac{505}{4} = \dfrac{5}{12}A$

$\Rightarrow A = 303$


---

## Q11 · Conic Sections · OK · PDF page 33

If a variable line, $3x + 4y - \lambda = 0$ is such that the two circles $x^2 + y^2 - 2x - 2y + 1 = 0$ and $x^2 + y^2 - 18x - 2y + 78 = 0$ are on its opposite sides, then the set of all values of $\lambda$ is the interval :

- **(A)** $(23, 31)$
- **(B)** $(2, 17)$
- **(C)** $[13, 23]$
- **(D)** $[12, 21]$ ✅

**Answer:** D

**Solution:**

Centres of the circles are on opposite sides of the line

$(3 + 4 - \lambda)\cdot(27 + 4 - \lambda) \lt 0$

$(\lambda - 7)(\lambda - 31) \lt 0$

$\lambda \in (7, 31)$

distance from $S_1$

$\left|\dfrac{3 + 4 - \lambda}{5}\right| \geq 1$

$\lambda \in (-\infty, 2] \cup [12, \infty)$

Distance from $S_2$

$\left|\dfrac{27 + 4 - \lambda}{5}\right| \geq 2$

$\lambda \in (-\infty, 21] \cup [41, \infty)$

So, $\lambda \in [12, 21]$


---

## Q12 · Differential Equations · OK · PDF page 33

Let $y = y(x)$ be the solution of the differential equation, $x\dfrac{dy}{dx} + y = x\log_e x,\ (x > 1)$. If $2y(2) = \log_e 4 - 1$, then $y(e)$ is equal to :

- **(A)** $-\frac{e}{2}$
- **(B)** $-\frac{e^2}{2}$
- **(C)** $\frac{e^2}{4}$
- **(D)** $\frac{e}{4}$ ✅

**Answer:** D

**Solution:**

$xy = \displaystyle\int \ln x \cdot x\,dx + C$

$xy = \ln x \cdot \dfrac{x^2}{2} - \displaystyle\int \dfrac{1}{x}\cdot\dfrac{x^2}{2}\,dx + C$

$= \ln x \cdot \dfrac{x^2}{2} - \dfrac{1}{2}\cdot\dfrac{x^2}{2} + C$

$xy = \ln x \cdot \dfrac{x^2}{2} - \dfrac{x^2}{4} + C$

at $x = 2,\quad y = \dfrac{\ln 4 - 1}{2}$

$2\,\dfrac{(\ln 4 - 1)}{2} = \ln 2 \times \dfrac{4}{2} - \dfrac{1}{4} \times 4 + C$

$\ln 4 - 1 = 2\ln 2 - 1 + C$

$\ln 4 - 1 = \ln 4 - 1 + C$

$xy = \ln x \cdot \dfrac{x^2}{2} - \dfrac{x^2}{4}$

$ey = \dfrac{e^2}{2} - \dfrac{e^2}{4}$

$y = \dfrac{e}{2} - \dfrac{e}{4}$

$y = \dfrac{e}{4}$


---

## Q13 · Inverse Trigonometric Functions · OK · PDF page 34

Considering only the principal values of inverse functions, the set $A = \left\lbrace x \geq 0 : \tan^{-1}(2x) + \tan^{-1}(3x) = \dfrac{\pi}{4}\right\rbrace$

- **(A)** contains two elements
- **(B)** contains more than two elements
- **(C)** is an empty set
- **(D)** is a singleton ✅

**Answer:** D

**Solution:**

$\tan^{-1}\left(\dfrac{2x + 3x}{1 - 6x^2}\right) = \dfrac{\pi}{4}$

$\dfrac{5x}{1 - 6x^2} = 1$

$5x = 1 - 6x^2$

$6x^2 + 5x - 1 = 0$

$6x^2 + 6x - x - 1 = 0$

$6x(x + 1) - 1(x + 1) = 0$

$(x + 1)(6x - 1) = 0$

$x = -1, \dfrac{1}{6}$

$x \geq 0$ hence $x = \dfrac{1}{6}$


---

## Q14 · Sequences and Series · OK · PDF page 34

The product of three consecutive terms of a G.P. is 512. If 4 is added to each of the first and the second of these terms, the three terms now form an A.P. Then the sum of the original three terms of the given G.P. is :

- **(A)** 36
- **(B)** 28 ✅
- **(C)** 32
- **(D)** 24

**Answer:** B

**Solution:**

$\dfrac{a}{r},\ a,\ ar$

$\dfrac{a}{r} \times a \times ar = 512$

$a = 8$

$\dfrac{a}{r} + 4,\ a + 4,\ ar$

$2(a + 4) = \left(\dfrac{a}{r} + 4\right) + ar$

$2(12) = \left(\dfrac{8}{r} + 4 + 8r\right)$

$20 = \dfrac{8}{r} + 8r$

$5 = \dfrac{2}{r} + 2r$

$5 = \dfrac{2 + 2r^2}{r}$

$5r = 2 + 2r^2$

$2r^2 - 5r + 2 = 0$

$2r^2 - 4r - r + 2 = 0$

$2r(r - 2) - (r - 2) = 0$

$r = 2$ $\quad r = \dfrac{1}{2}$

So terms will be 4, 8, 16


---

## Q15 · Continuity and Differentiability · OK · PDF page 35

For $x > 1$, if $(2x)^{2y} = 4e^{2x - 2y}$, then $(1 + \log_e 2x)^2\dfrac{dy}{dx}$ is equal to :

- **(A)** $\frac{x\log_e 2x - \log_e 2}{x}$ ✅
- **(B)** $\log_e 2x$
- **(C)** $x\log_e 2x$
- **(D)** $\frac{x\log_e 2x + \log_e 2}{x}$

**Answer:** A

**Solution:**

$x > 1$

taking log on both sides

$2y\ln 2x = \ln 4 + 2x - 2y$

$y = \dfrac{x + \log 2}{1 + \log 2x}$

$y^1 = \dfrac{(1 + \ln 2x) - (x + \ln 2)\dfrac{1}{x}}{(1 + \ln 2x)^2}$

$y^1(1 + \ln 2x)^2 = \left(\dfrac{x\ln 2x - \ln 2}{x}\right)$


---

## Q16 · Three Dimensional Geometry · OK · PDF page 35

The perpendicular distance from the origin to the plane containing the two lines, $\dfrac{x + 2}{3} = \dfrac{y - 2}{5} = \dfrac{z + 5}{7}$ and $\dfrac{x - 1}{1} = \dfrac{y - 4}{4} = \dfrac{z + 4}{7}$, is :

- **(A)** $6\sqrt{11}$
- **(B)** $\frac{11}{\sqrt{6}}$ ✅
- **(C)** 11
- **(D)** $11\sqrt{6}$

**Answer:** B

**Solution:**

normal vector of plane is

$\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 5 & 7 \\ 1 & 4 & 7 \end{vmatrix}$

$= \hat{i}(35 - 28) - \hat{j}(21 - 7) + \hat{k}(12 - 5)$

$= 7\hat{i} - 14\hat{j} + 7\hat{k}$

$= 7(\hat{i} - 2\hat{j} + \hat{k})$

Now, equation of plane

$7(x + 2) - 14(y - 2) + 7(z + 5) = 0$

$x - 2y + z + 11 = 0$

$\dfrac{x - 2y + z}{\sqrt{6}} = \dfrac{-11}{\sqrt{6}}$

Perpendicular distance from origin is $\dfrac{11}{\sqrt{6}}$


---

## Q17 · Straight Lines · OK · PDF page 36

If the straight line, $2x - 3y + 17 = 0$ is perpendicular to the line passing through the points $(7, 17)$ and $(15, \beta)$, then $\beta$ equals :

- **(A)** $\frac{35}{3}$
- **(B)** $-5$
- **(C)** $-\frac{35}{3}$
- **(D)** 5 ✅

**Answer:** D

**Solution:**

$\therefore\ m_1 m_2 = -1$

$\left(\dfrac{17 - \beta}{-8}\right) \times \left(\dfrac{2}{3}\right) = -1$

$\beta = 5$


---

## Q18 · Sets · OK · PDF page 36

The Boolean expression $((p \wedge q) \vee (p \vee \sim q)) \wedge (\sim p \wedge \sim q)$ is equivalent to :

- **(A)** $p \wedge q$
- **(B)** $p \wedge (\sim q)$
- **(C)** $p \vee (\sim q)$
- **(D)** $(\sim p) \wedge (\sim q)$ ✅

**Answer:** D

**Solution:**

Check by truth table

<table><tr><td>$p$</td><td>$\sim p$</td><td>$q$</td><td>$\sim q$</td><td>$(p \wedge q)$</td><td>$(p \vee \sim q)$</td><td>$(\sim p \wedge \sim q)$</td><td>$[(p \wedge q) \vee (p \vee \sim q)]$</td><td>$[(p \wedge q) \vee (p \vee \sim q)] \wedge [(\sim p \wedge \sim q)]$</td></tr><tr><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>F</td></tr><tr><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td></tr><tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td><td>F</td><td>F</td></tr><tr><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td></tr></table>


---

## Q19 · Application of Integrals · OK · PDF page 37

The area (in sq. units) of the region bounded by the parabola, $y = x^2 + 2$ and the lines, $y = x + 1,\ x = 0$ and $x = 3$, is

- **(A)** $\frac{15}{4}$
- **(B)** $\frac{15}{2}$ ✅
- **(C)** $\frac{21}{2}$
- **(D)** $\frac{17}{4}$

**Answer:** B

**Solution:**

$(y - 2) = x^2$ & $y = x + 1$

<img src="images/jeemain-2019-01-12-s1-mat-q19/1.png" alt="the upward parabola y = x squared + 2 and the straight line y = x + 1 with the region between them, from x = 0 to the dashed vertical line x = 3, shaded">

$\displaystyle\int_0^3 ((x^2 + 2) - (x + 1))\,dx$

$= \displaystyle\int_0^3 (x^2 - x + 1)\,dx$

$= \left.\dfrac{x^3}{3} - \dfrac{x^2}{2} + x\right|_0^3$

$= \dfrac{9}{2} + 3$

$= \dfrac{15}{2}$


---

## Q20 · Conic Sections · OK · PDF page 37

Let $C_1$ and $C_2$ be the centres of the circles $x^2 + y^2 - 2x - 2y - 2 = 0$ and $x^2 + y^2 - 6x - 6y + 14 = 0$ respectively. If P and Q are the points of intersection of these circles, then the area (in sq. units) of the quadrilateral $PC_1QC_2$ is:

- **(A)** 4 ✅
- **(B)** 6
- **(C)** 9
- **(D)** 8

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-01-12-s1-mat-q20/1.png" alt="two intersecting circles with centres C1(1, 1) and C2(3, 3) meeting at P (top) and Q (bottom); the quadrilateral P C1 Q C2 has all four sides marked 2, and m is the midpoint of PQ on C1C2">

Equation of PQ

$(x - 1)^2 - (x - 3)^2 + (y - 1)^2 - (y - 3)^2 = 0$

$(x - 1 - x + 3)(x - 1 + x - 3) + (y - 1 - y + 3)(y - 1 + y - 3) = 0$

$(2)(2x - 4) + (2)(2y - 4) = 0$

$2x - 4 + 2y - 4 = 0$

$x + y - 4 = 0$

$PM = \dfrac{|1 + 1 - 4|}{\sqrt{2}} = \dfrac{(-2)}{\sqrt{2}} = \sqrt{2}$

$PM = \sqrt{4 - 2} = \sqrt{2}$

$PQ = 2\sqrt{2}$

Area of $PC_1QC_2 = 4$


---

## Q21 · Limits and Derivatives · OK · PDF page 38

$\displaystyle\lim_{x \to \pi/4}\dfrac{\cot^3 x - \tan x}{\cos\left(x + \frac{\pi}{4}\right)}$ is :

- **(A)** $8\sqrt{2}$
- **(B)** 4
- **(C)** $4\sqrt{2}$
- **(D)** 8 ✅

**Answer:** D

**Solution:**

$\displaystyle\lim_{x \to \frac{\pi}{4}}\dfrac{\dfrac{\cos^3 x}{\sin^3 x} - \dfrac{\sin x}{\cos x}}{\cos\left(x + \frac{\pi}{4}\right)} = \lim_{x \to \frac{\pi}{4}}\dfrac{\cos^4 x - \sin^4 x}{\sin^3 x\cos x\cos\left(x + \frac{\pi}{4}\right)}$

$\displaystyle\lim_{x \to \frac{\pi}{4}}\dfrac{(\cos^2 x - \sin^2 x)}{\sin^3 x\cos x\cos\left(x + \frac{\pi}{4}\right)}$

$\displaystyle\lim_{x \to \frac{\pi}{4}}\dfrac{\cos 2x}{\sin^3 x \cdot \cos x \cdot \cos\left(x + \frac{\pi}{4}\right)}$

$\displaystyle\lim_{h \to 0}\dfrac{\cos 2\left(\frac{\pi}{4} + h\right)}{\left(\dfrac{1}{\sqrt{2}}\right)^3 \cdot \dfrac{1}{\sqrt{2}}\cos\left(\frac{\pi}{4} + h + \frac{\pi}{4}\right)}$

$\displaystyle\lim_{h \to 0}\dfrac{\cos\left(\frac{\pi}{2} + 2h\right) \times 2\sqrt{2} \cdot \sqrt{2}}{-\sin h}$

$\displaystyle\lim_{h \to 0}\dfrac{-\sin 2h}{-\sin h \times 2h} \times h \times 2$

$= 8$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 38

A tetrahedron has vertices $P(1, 2, 1),\ Q(2, 1, 3),\ R(-1, 1, 2)$ and $O(0, 0, 0)$. The angle between the faces OPQ and PQR is :

- **(A)** $\cos^{-1}\left(\frac{17}{31}\right)$
- **(B)** $\cos^{-1}\left(\frac{9}{35}\right)$
- **(C)** $\cos^{-1}\left(\frac{19}{35}\right)$ ✅
- **(D)** $\cos^{-1}\left(\frac{7}{31}\right)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2019-01-12-s1-mat-q22/1.png" alt="a sketch of the tetrahedron with O(0, 0, 0) at the top, P(1, 2, 1) on the left, R(-1, 1, 2) on the right and Q(2, 1, 3) at the bottom, with the edges drawn">

$\overrightarrow{PQ} \times \overrightarrow{PR} = (\hat{i} - \hat{j} + 2\hat{k}) \times (-2\hat{i} - \hat{j} + \hat{k})$

$= \hat{i} - 5\hat{j} - 3\hat{k}$

$\cos\theta = \dfrac{5 + 5 + 9}{\left(\sqrt{25 + 9 + 1}\right)^2} = \dfrac{19}{35}$


---

## Q23 · Continuity and Differentiability · OK · PDF page 39

Let S be the set of all points in $(-\pi, \pi)$ at which the function, $f(x) = \min\{\sin x, \cos x\}$ is not differentiable. Then S is a subset of which of the following ?

- **(A)** $\left\{-\frac{\pi}{2}, -\frac{\pi}{4}, \frac{\pi}{4}, \frac{\pi}{2}\right\}$
- **(B)** $\left\{-\frac{3\pi}{4}, -\frac{\pi}{2}, \frac{\pi}{2}, \frac{3\pi}{4}\right\}$
- **(C)** $\left\{-\frac{\pi}{4}, 0, \frac{\pi}{4}\right\}$
- **(D)** $\left\{-\frac{3\pi}{4}, -\frac{\pi}{4}, \frac{3\pi}{4}, \frac{\pi}{4}\right\}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-01-12-s1-mat-q23/1.png" alt="graphs of sin x and cos x on (-pi, pi) crossing at x = -3pi/4 and x = pi/4, with the lower of the two curves (the graph of min{sin x, cos x}) drawn thick">

non diff. at $x = \pi/4$

on $x = -3\pi/4$


---

## Q24 · Integrals · OK · PDF page 39

The integral $\displaystyle\int \cos(\log_e x)\,dx$ is equal to : (where C is a constant of integration)

- **(A)** $\frac{x}{2}\left[\sin(\log_e x) - \cos(\log_e x)\right] + C$
- **(B)** $x\left[\cos(\log_e x) + \sin(\log_e x)\right] + C$
- **(C)** $\frac{x}{2}\left[\cos(\log_e x) + \sin(\log_e x)\right] + C$ ✅
- **(D)** $x\left[\cos(\log_e x) - \sin(\log_e x)\right] + C$

**Answer:** C

**Solution:**

$I = x\cos(\ln x) + \displaystyle\int x \cdot \sin(\ln x)\dfrac{dx}{x}$

$I = x\cos(\ln x) + x\sin(\ln x) - \displaystyle\int \cos\ln x\,dx$

$2I = x\cos(\ln x) + x\sin(\ln x)$

$I = \dfrac{x}{2}(\cos(\ln x) + \sin(\ln x)) + c$


---

## Q25 · Trigonometric Functions · OK · PDF page 40

The maximum value of $3\cos\theta + 5\sin\left(\theta - \dfrac{\pi}{6}\right)$ for any real value of $\theta$ is :

- **(A)** $\sqrt{34}$
- **(B)** $\sqrt{31}$
- **(C)** $\sqrt{19}$ ✅
- **(D)** $\frac{\sqrt{79}}{2}$

**Answer:** C

**Solution:**

$f(\theta) = 3\cos\theta + 5\left[\sin\theta\cos\dfrac{\pi}{6} - \cos\theta\sin\dfrac{\pi}{6}\right]$

$f(\theta) = 3\cos\theta + 5\left[\sin\theta \cdot \dfrac{\sqrt{3}}{2} - \cos\theta \times \dfrac{1}{2}\right]$

$f(\theta) = \left(3 - \dfrac{5}{2}\right)\cos\theta + \dfrac{5\sqrt{3}}{2}\sin\theta$

$f(\theta) = \dfrac{1}{2}\cos\theta + \dfrac{5\sqrt{3}}{2}\sin\theta$

maximum $= \sqrt{\dfrac{1}{4} + \dfrac{25 \times 3}{4}} = \sqrt{\dfrac{76}{4}} = \sqrt{19}$


---

## Q26 · Determinants · OK · PDF page 40

An ordered pair $(\alpha, \beta)$ for which the system of linear equations

$(1 + \alpha)x + \beta y + z = 2$

$\alpha x + (1 + \beta)y + z = 3$

$\alpha x + \beta y + 2z = 2$

has a unique solution, is :

- **(A)** $(-3, 1)$
- **(B)** $(1, -3)$
- **(C)** $(-4, 2)$
- **(D)** $(2, 4)$ ✅

**Answer:** D

**Solution:**

An ordered pair $(\alpha, \beta)$

$(1 + \alpha)x + \beta y + z = 2$

$\alpha x + (1 + \beta)y + z = 3$

$\alpha x + \beta y + 2z = 2$

has unique solution if $\Delta \neq 0$

$\begin{vmatrix} 1 + \alpha & \beta & 1 \\ \alpha & 1 + \beta & 1 \\ \alpha & \beta & 2 \end{vmatrix} \neq 0$

$\Rightarrow \alpha + \beta \neq -2$

option (4) is correct.


---

## Q27 · Matrices · OK · PDF page 41

Let $P = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 9 & 3 & 1 \end{bmatrix}$ and $Q = [q_{ij}]$ be two $3 \times 3$ matrices such that $Q - P^5 = I_3$. Then $\dfrac{q_{21} + q_{31}}{q_{32}}$ is equal to :

- **(A)** 15
- **(B)** 9
- **(C)** 135
- **(D)** 10 ✅

**Answer:** D

**Solution:**

$P^2 = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 9 & 3 & 1 \end{bmatrix} \cdot \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 9 & 3 & 1 \end{bmatrix}$

$P^2 = \begin{bmatrix} 1 & 0 & 0 \\ 6 & 1 & 0 \\ 27 & 3 & 1 \end{bmatrix}$

Similarly $P^5 = \begin{bmatrix} 1 & 0 & 0 \\ 15 & 1 & 0 \\ 135 & 15 & 1 \end{bmatrix}$

$a_{21} = 15,\ a_{31} = 135,\ a_{32} = 15$

So, $\dfrac{15 + 135}{15} = 10$


---

## Q28 · Complex Numbers and Quadratic Equations · OK · PDF page 41

If $\lambda$ be the ratio of the roots of the quadratic equation in x, $3m^2x^2 + m(m - 4)x + 2 = 0$, then the least value of m for which $\lambda + \dfrac{1}{\lambda} = 1$, is

- **(A)** $-2 + \sqrt{2}$
- **(B)** $4 - 3\sqrt{2}$ ✅
- **(C)** $2 - \sqrt{3}$
- **(D)** $4 - 2\sqrt{3}$

**Answer:** B

**Solution:**

$3m^2x^2 + m(m - 4)x + 2 = 0$

$\lambda + \dfrac{1}{\lambda} = 1$ ($\lambda$ is ratio of roots $= \alpha/\beta$)

$\dfrac{\alpha}{\beta} + \dfrac{\beta}{\alpha} = 1$

$\alpha^2 + \beta^2 = \alpha\beta$

$(\alpha + \beta)^2 = 3\alpha\beta$

$\left(-\dfrac{m(m - 4)}{3m^2}\right)^2 = \dfrac{3 \times 2}{3m^2}$

$\dfrac{(m - 4)^2}{9m^2} = \dfrac{6}{3m}$

$(m - 4)^2 = 18$

$m = 4 \pm \sqrt{8}$

$= 4 \pm 3\sqrt{2}$


---

## Q29 · Application of Derivatives · OK · PDF page 42

Let $P(4, -4)$ and $Q(9, 6)$ be two points on the parabola, $y^2 = 4x$ and let X be any point on the arc POQ of this parabola, where O is the vertex of this parabola, such that the area of $\Delta PXQ$ is maximum. Then this maximum area (in sq. units) is :

- **(A)** $\frac{625}{4}$
- **(B)** $\frac{125}{4}$ ✅
- **(C)** $\frac{75}{2}$
- **(D)** $\frac{125}{2}$

**Answer:** B

**Solution:**

(Area) $= \dfrac{1}{2}\begin{vmatrix} 4 & -4 & 1 \\ 9 & 6 & 1 \\ t^2 & 2t & 1 \end{vmatrix}$

$= \dfrac{1}{2}\left[4(6 - 2t) + 4(9 - t^2) + 1(18t - 6t^2)\right]$

$A = \dfrac{1}{2}\left[24 - 8t + 36 - 4t^2 + 18t - 6t^2\right]$

$= \dfrac{1}{2}\left[-10t^2 + 10t + 60\right]$

$= \left[-5t^2 + 5t + 30\right]$

for maximum & minimum $\dfrac{dA}{dt} = -10t + 5 = 0$

$10t = 5$

$t = \dfrac{1}{2}$

$A = \left|\left(-5 \times \dfrac{1}{4} + \dfrac{5}{2} + 30\right)\right|$

$= \left|\left(-\dfrac{5}{4} + \dfrac{5}{2} + 30\right)\right|$

$= \dfrac{5}{4} + 30 = \left(\dfrac{125}{4}\right)$


---

## Q30 · Permutations and Combinations · OK · PDF page 42

Consider three boxes, each containing, 10 balls labelled 1, 2, $\ldots$, 10. Suppose one ball is randomly drawn from each of the boxes. Denote by $n_i$, the label of the ball drawn from the $i^{\text{th}}$ box, $(i = 1, 2, 3)$. Then, the number of ways in which the balls can be chosen such that $n_1 \lt n_2 \lt n_3$ is :

- **(A)** 164
- **(B)** 240
- **(C)** 82
- **(D)** 120 ✅

**Answer:** D

**Solution:**

Total case

$(1 + 2 + \ldots + 8) + (1 + 2 + \ldots + 7) + (1 + 2 + \ldots + 6) + (1 + 2 + \ldots + 5) + (1 + 2 + \ldots + 4) + (1 + 2 + 3) + (1 + 2) + 1$

$= 36 + 28 + 21 + 15 + 10 + 6 + 3 + 1$

$= 120$
