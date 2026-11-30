# 6 Apr 2023 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-04-06-s2/resonance_mathematics-v1.pdf`


---

## Q1 · Matrices · OK · PDF page 2

Let $P$ be a square matrix such that $P^2 = I - P$. For $\alpha, \beta, \gamma, \delta \in N$, if $P^{\alpha} + P^{\beta} = \gamma I - 29P$ and $P^{\alpha} - P^{\beta} = \delta I - 13P$, then $\alpha + \beta + \gamma - \delta$ is equal to

- **(A)** 40
- **(B)** 24 ✅
- **(C)** 18
- **(D)** 22

**Answer:** B

**Solution:**

$P^{\alpha} + P^{\beta} = \gamma I - 29P$ ....... (1)

$P^{\alpha} - P^{\beta} = \delta I - 13P$ ....... (2)

(1) + (2) $\Rightarrow P^{\alpha} = \frac{\gamma + \delta}{2}I - 21P$ ....... (3)

(1) $-$ (2) $\Rightarrow P^{\beta} = \frac{\gamma - \delta}{2}I - 8P$ .........(4)

$P^2 = I - P$

$P^3 = P - P^2 = P - (I - P) = 2P - I$

$P^4 = 2P^2 - P = 2(I - P) - P = 2I - 3P$

$P^5 = 2P - 3(I - P) = 5P - 3I$

$P^6 = 5(I - P) - 3P = 5I - 8P$ .............. (5)

$P^7 = 5P - 8(I - P) = 13P - 8I$

$P^8 = 13(I - P) - 8P = 13I - 21P$ ............... (6)

from (3) & (6)

$\alpha = 8, \gamma + \delta = 26$

from (4) & (5)

$\beta = 6, \gamma - \delta = 10$

So $\alpha + \beta + \gamma - \delta = 14 + 10 = 24$


---

## Q2 · Relations and Functions · OK · PDF page 2

Let the sets $A$ and $B$ denote the domain and range respectively of the function $f(x) = \frac{1}{\sqrt{\lceil x \rceil - x}}$, where $\lceil x \rceil$ denotes the smallest integer greater than or equal to $x$. Then among the statements

(S1) : $A \cap B = (1, \infty) - N$ and

(S2) : $A \cup B = (1, \infty)$

- **(A)** both (S1) and (S2) are true
- **(B)** only (S2) is true
- **(C)** only (S1) is true ✅
- **(D)** neither (S1) nor (S2) is true

**Answer:** C

**Solution:**

$\lceil x \rceil - x > 0 \Rightarrow \lceil x \rceil > x$

$\Rightarrow x \notin I$ So $A = R - I$

Also $0 \lt \lceil x \rceil - x \lt 1$ when $x \notin I$

So $f(x) \in (1, \infty) \Rightarrow B = (1, \infty)$

$A \cap B = (1, \infty) - N$

& $A \cup B = (1, \infty) \cup \{R - I\}$

So $S_1$ is true & $S_2$ is false


---

## Q3 · Binomial Theorem · OK · PDF page 3

If the coefficient of $x^7$ in $\left(ax^2 + \frac{1}{2bx}\right)^{11}$ and $x^{-7}$ in $\left(ax - \frac{1}{3bx^2}\right)^{11}$ are equal. Then

- **(A)** 729ab = 32 ✅
- **(B)** 64ab = 243
- **(C)** 32ab = 729
- **(D)** 243ab = 64

**Answer:** A

**Solution:**

$T_r = {}^{11}C_r (ax^2)^{11-r}\left(\frac{1}{2bx}\right)^r$

$22 - 2r - r = 7 \Rightarrow 3r = 15 \Rightarrow r = 5$

So coefficients of $x^7 = {}^{11}C_5 \frac{a^6}{2^5 \cdot b^5}$ ...... (1)

$T_r = {}^{11}C_r (ax)^{11-r}\left(-\frac{1}{3bx^2}\right)^r$

$11 - r - 2r = -7 \Rightarrow 3r = 18 \Rightarrow r = 6$

So coefficients of $x^{-7} \Rightarrow {}^{11}C_6 a^5 \frac{1}{3^6 \cdot b^6}$ ...... (2)

from (1) & (2)

${}^{11}C_5 \cdot \frac{a^6}{2^5 \cdot b^5} = {}^{11}C_6 \frac{a^5}{3^6 \cdot b^6}$

$\frac{a}{32} = \frac{1}{729b}$

$729ab = 32$


---

## Q4 · Application of Integrals · OK · PDF page 3

The area bounded by the curves $y = |x - 1| + |x - 2|$ and $y = 3$ is equal to

- **(A)** 3
- **(B)** 5
- **(C)** 4 ✅
- **(D)** 6

**Answer:** C

**Solution:**

<img src="images/jeemain-2023-04-06-s2-mat-q4/1.png" alt="Graph of y = |x - 1| + |x - 2|: the line y = -2x + 3 for x below 1, a horizontal segment y = 1 between x = 1 and x = 2, and the line y = 2x - 3 for x above 2, meeting the line y = 3 at x = 0 and x = 3; the region between the curve and y = 3 is shaded">

area $= \frac{1}{2} \times (1 + 3) \times 2 = 4$


---

## Q5 · Permutations and Combinations · OK · PDF page 3

All the letters of the word PUBLIC are written in all possible orders and these words are written as in a dictionary with serial number. The serial number of the word PUBLIC is

- **(A)** 578
- **(B)** 576
- **(C)** 582 ✅
- **(D)** 580

**Answer:** C

> ⚠️ The printed working shows the terms 4!5 + 4!4 + 0 + 2!2 + 0 + 2!2 + 1!1 + 1 and then the sum 480 + 96 + 4 1 + 1 = 582 (partly garbled); correct count is 480 + 96 + 0 + 4 + 1 + 0 + 1 = 582, which matches the key.

**Solution:**

'PUBLIC'

561432

$4!5 + 4!4 + 0 + 2!2 + 0 + 2!2 + 1!1 + 1$

$= 480 + 96 + 4 + 1 + 1 = 582$


---

## Q6 · Integrals · OK · PDF page 4

Let $f(x)$ be a function satisfying $f(x) + f(\pi - x) = \pi^2, \ \forall x \in R$. Then $\int_0^{\pi} f(x)\sin x\, dx$ is equal to

- **(A)** $\frac{\pi^2}{2}$
- **(B)** $\pi^2$ ✅
- **(C)** $\frac{\pi^2}{4}$
- **(D)** $2\pi^2$

**Answer:** B

**Solution:**

Let $I = \int_0^{\pi} f(x)\sin(x)dx$ ................ (1)

$I = \int_0^{\pi} f(\pi - x)\sin(x)dx$ ................ (2)

(1) + (2) $\Rightarrow 2I = \int_0^{\pi} \pi^2 \sin(x)dx = 2\pi^2 \Rightarrow I = \pi^2$


---

## Q7 · Binomial Theorem · OK · PDF page 4

Among the statements:

(S1) : $2023^{2022} - 1999^{2022}$ is divisible by 8

(S2) : $13(13)^n - 11n - 13$ is divisible by 144 for infinitely many $n \in N$

- **(A)** only (S2) is correct
- **(B)** only (S1) is correct
- **(C)** both (S1) and (S2) are incorrect
- **(D)** both (S1) and (S2) are correct ✅

**Answer:** D

**Solution:**

Statement - 1 : $x^{2022} - y^{2022}$ is divisible by $(x - y)$

Hence $(2023)^{2022} - (1999)^{2022}$ is divisible by $2023 - 1999 = 24$

$\Rightarrow$ statement : 1 is correct

Statement - 2 : $13(13)^n - 11n - 13$

$= 13(12 + 1)^n - 11n - 13$

$= 13\left[12^n + n(12)^{n-1} + \frac{n(n-1)}{2}(12)^{n-2} + \ldots\ldots + {}^nC_n\right] - 11n - 13$

$= 13\left[12^n + n(12)^{n-1} + {}^nC_2(12)^{n-2} + \ldots + {}^nC_{n-2}(12)^2\right] - 11n - 13$

$= 13\left[12^n + n(12)^{n-1} + {}^nC_2(12)^{n-2} + \ldots + {}^nC_{n-2}(12) + 1\right] + 156n - 11n$

$= 13\left[12^n + n \cdot 12^{n-1} + {}^nC_2(12)^{n-2} + \ldots + {}^nC_{n-2}(12)^2\right] + 145n$

Which is not divisible by 144 for all $n \in N$ but divisible by 144 for infinitely many values of $n$ if $n = 144m$ where $m \in N$.


---

## Q8 · Limits and Derivatives · OK · PDF page 4

$\lim_{n \to \infty}\left\lbrace\left(2^{\frac{1}{2}} - 2^{\frac{1}{3}}\right)\left(2^{\frac{1}{2}} - 2^{\frac{1}{5}}\right)\ldots\ldots\left(2^{\frac{1}{2}} - 2^{\frac{1}{2n+1}}\right)\right\rbrace$ is equal to

- **(A)** 0 ✅
- **(B)** $\frac{1}{\sqrt{2}}$
- **(C)** $\sqrt{2}$
- **(D)** 1

**Answer:** A

> ⚠️ The upper bound in the printed working is written with exponent 1/(2n-1) in its second line and 1/(2n+1) in its first; kept as printed.

**Solution:**

$\left(2^{\frac{1}{2}} - 2^{\frac{1}{3}}\right)^n \lt \left(2^{\frac{1}{2}} - 2^{\frac{1}{3}}\right)\ldots\ldots\left(2^{\frac{1}{2}} - 2^{\frac{1}{2n-1}}\right) \lt \left(2^{\frac{1}{2}} - 2^{\frac{1}{2n+1}}\right)^n$

$\Rightarrow \lim_{n \to \infty}\left(2^{\frac{1}{2}} - 2^{\frac{1}{3}}\right)^n \lt L \lt \lim_{n \to \infty}\left(2^{\frac{1}{2}} - 2^{\frac{1}{2n-1}}\right)^n$

$\Rightarrow L = 0$


---

## Q9 · Conic Sections · OK · PDF page 5

In a group of 100 persons 75 speak English and 40 speak Hindi. Each person speaks at least one of the two languages. If number of persons, who speak only English is $\alpha$ and the number of persons who speak only Hindi is $\beta$, then the eccentricity of the ellipse $25\left(\beta^2x^2 + \alpha^2y^2\right) = \alpha^2\beta^2$ is

- **(A)** $\frac{\sqrt{117}}{12}$
- **(B)** $\frac{\sqrt{129}}{12}$
- **(C)** $\frac{\sqrt{119}}{12}$ ✅
- **(D)** $\frac{3\sqrt{15}}{12}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2023-04-06-s2-mat-q9/1.png" alt="Venn diagram of two overlapping circles labelled E and H inside a rectangle">

$n(E \cup H) = 100$

$n(E) + n(H) - n(E \cap H) = 100$

$75 + 40 - n(E \cap H) = 100$

$n(E \cap H) = 15$

$n(\text{only English}) = 75 - 15 = 60 = \alpha$

$n(\text{only Hindi}) = 40 - 15 = 25 = \beta$

Now ellipse $25(25^2x^2 + 60^2y^2) = (60)^2 \times (25)^2$

$\frac{x^2}{\frac{(60)^2}{25}} + \frac{y^2}{\frac{(25)^2}{25}} = 1$

eccentricity $= e = \sqrt{1 - \frac{(25)^2}{(60)^2}} = \sqrt{\frac{(85)(35)}{(60)^2}} = \frac{5}{60}\sqrt{17 \times 7} = \frac{\sqrt{119}}{12}$


---

## Q10 · Vector Algebra · OK · PDF page 5

The Sum of all values of $\alpha$ for which the points whose position vectors are $\hat{i} - 2\hat{j} + 3\hat{k}$, $2\hat{i} - 3\hat{j} + 4\hat{k}$, $(\alpha + 1)\hat{i} + 2\hat{k}$ and $9\hat{i} + (\alpha - 8)\hat{j} + 6\hat{k}$ are coplanar, is equal to

- **(A)** 6
- **(B)** -2
- **(C)** 4
- **(D)** 2 ✅

**Answer:** D

**Solution:**

Let $A(\hat{i} - 2\hat{j} + 3\hat{k})$, $B(2\hat{i} - 3\hat{j} + 4\hat{k})$, $C((\alpha + 1)\hat{i} + 2\hat{k})$ and $D(9\hat{i} + (\alpha - 8)\hat{j} + 6\hat{k})$

$\Rightarrow$ Now A, B, C, D are coplanar iff $[\overrightarrow{AB}\ \overrightarrow{AC}\ \overrightarrow{AD}] = 0$

$\Rightarrow \begin{vmatrix} 1 & -1 & 1 \\ \alpha & 2 & -1 \\ 8 & \alpha - 6 & 3 \end{vmatrix} = 0$

$\Rightarrow 1(6 + \alpha - 6) + 1(3\alpha + 8) + 1(\alpha^2 - 6\alpha - 16) = 0$

$\Rightarrow \alpha + 3\alpha + 8 + \alpha^2 - 6\alpha - 16 = 0$

$\Rightarrow \alpha^2 - 2\alpha - 8 = 0$

$\Rightarrow (\alpha - 4)(\alpha + 2) = 0$

$\Rightarrow \alpha = 4, -2$


---

## Q11 · Sequences and Series · OK · PDF page 6

If $\gcd(m, n) = 1$ and $1^2 - 2^2 + 3^2 - 4^2 + \ldots + (2021)^2 - (2022)^2 + (2023)^2 = 1012\,m^2 n$ then $m^2 - n^2$ is equal to

- **(A)** 200
- **(B)** 180
- **(C)** 240 ✅
- **(D)** 220

**Answer:** C

> ⚠️ The question prints 'then the m^2 - n' (typed here as 'then m^2 - n^2'); the working computes m^2 - n^2 = 240, the key.

**Solution:**

$1^2 + (3 - 2)(3 + 2) + (5 - 4)(5 + 4) + \ldots\ldots\ldots(2023 - 2022)(2023 + 2022)$

$= 1 + 2 + 3 + 4 + 5 + \ldots + 2022 + 2023$

$= \frac{2023 \times (2023 + 1)}{2} = \frac{2024 \times 2023}{2}$

$= 1012 \times 2023 = 1012 \times (17)^2 \times 7$

$m = 17, n = 7$

$m^2 - n^2 = (m + n)(m - n) = (17 + 7)(17 - 7) = 24 \times 10 = 240$


---

## Q12 · Vector Algebra · OK · PDF page 6

Let the vectors $\vec{a}, \vec{b}, \vec{c}$ represent three coterminous edges of a parallelepiped of volume $V$. Then the volume of the parallelepiped, whose coterminous edges are represented by $\vec{a}, \vec{b} + \vec{c}$ and $\vec{a} + 2\vec{b} + 3\vec{c}$ is equal to:

- **(A)** 2V
- **(B)** 6V
- **(C)** 3V
- **(D)** V ✅

**Answer:** D

**Solution:**

Since $V = [\vec{a}\ \vec{b}\ \vec{c}]$

Now new volume is $= [\vec{a}\ \ \vec{b} + \vec{c}\ \ \vec{a} + 2\vec{b} + 3\vec{c}] = \begin{vmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 1 & 2 & 3 \end{vmatrix}[\vec{a}, \vec{b}, \vec{c}] = V$


---

## Q13 · Differential Equations · OK · PDF page 6

If the solution curve $f(x, y) = 0$ of the differential equation $\left(1 + \log_e x\right)\frac{dx}{dy} - x\log_e x = e^y, x > 0$, passes through the points $(1, 0)$ and $(\alpha, 2)$, then $\alpha^{\alpha}$ is equal to

- **(A)** $e^{2e^{\sqrt{2}}}$
- **(B)** $e^{2e^2}$ ✅
- **(C)** $e^{e^2}$
- **(D)** $e^{\sqrt{2}e^2}$

**Answer:** B

**Solution:**

$(1 + \ln x)\frac{dx}{dy} - x\ln x = e^y$

Let $x\ln x = t$

$\left(x\frac{1}{x} + \ln x\right)\frac{dx}{dy} = \frac{dt}{dy}$

$(1 + \ln x)\frac{dx}{dy} = \frac{dt}{dy}$

$\frac{dt}{dy} - t = e^y$

I.F. $= e^{\int -dy} = e^{-y}$

Complete solution is

$t \cdot e^{-y} = \int e^{-y} \cdot e^y dy$

$x\ln x\, e^{-y} = y + c$

$x\ln x = e^y(y + c)$

$(1, 0)$: $x = 1, y = 0$

$0 = 1 \cdot (0 + c) \Rightarrow c = 0$

$(\alpha, 2)$: $x = \alpha, y = 2$

$\alpha\ln\alpha = e^2(2 + 0)$

$\ln\alpha^{\alpha} = 2e^2$

$\alpha^{\alpha} = e^{2e^2}$


---

## Q14 · Determinants · OK · PDF page 7

For the system of equations

$x + y + z = 6$

$x + 2y + \alpha z = 10$

$x + 3y + 5z = \beta$, which one of the following is Not true?

- **(A)** System has a unique solution for $\alpha = -3, \beta = 14$.
- **(B)** System has infinitely many solutions for $\alpha = 3, \beta = 14$.
- **(C)** System has a unique solution for $\alpha = 3, \beta \ne 14$. ✅
- **(D)** System has no solution for $\alpha = 3, \beta = 24$.

**Answer:** C

> ⚠️ The printed working writes D\_z = beta - 10 - 4 = beta = 14 and uses D\_x in options 3 and 4; it should read D\_z = beta - 14, and D\_z (not D\_x) is non-zero when beta is not 14. Typed with these corrections; the answer is unchanged.

**Solution:**

$D = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & \alpha \\ 1 & 3 & 5 \end{vmatrix} = \begin{vmatrix} 1 & 0 & 0 \\ 1 & 1 & \alpha - 1 \\ 1 & 2 & 4 \end{vmatrix} = 4 - 2(\alpha - 1) = 6 - 2\alpha$

$D_x = \begin{vmatrix} 6 & 1 & 1 \\ 10 & 2 & \alpha \\ \beta & 3 & 5 \end{vmatrix} = \begin{vmatrix} 0 & 1 & 0 \\ 10 - 12 & 1 & \alpha - 2 \\ \beta - 18 & 3 & 2 \end{vmatrix} = -1 \cdot (-4 - (\beta - 18)(\alpha - 2)) = (\alpha - 2)(\beta - 18) + 4$

$D_y = \begin{vmatrix} 1 & 6 & 1 \\ 1 & 10 & \alpha \\ 1 & \beta & 5 \end{vmatrix} = \begin{vmatrix} 1 & 6 & 1 \\ 0 & 4 & \alpha - 1 \\ 0 & \beta - 6 & 4 \end{vmatrix} = 16 - (\alpha - 1)(\beta - 6)$

$D_z = \begin{vmatrix} 1 & 1 & 6 \\ 1 & 2 & 10 \\ 1 & 3 & \beta \end{vmatrix} = \begin{vmatrix} 1 & 1 & 6 \\ 0 & 1 & 4 \\ 0 & 1 & \beta - 10 \end{vmatrix} = \beta - 10 - 4 = \beta - 14$

Option 1 : If $\alpha = -3 \Rightarrow D = 6 + 6 = 12 \ne 0$. So unique solution

Option 2 : If $\alpha = 3$ & $\beta = 14 \Rightarrow D = 0, D_x = 1 + (-4) + 4 = 0, D_y = 16 - 2 \times 8 = 0, D_z = 0$

Eq$^n$ : $x + y + z = 6$; $x + 2y + 3z = 10$, $y + 2z = 4$; $x + 3y + 5z = 14$, $y + 2z = 4$. So infinite no of solutions

Option 3 : $\alpha = 3, \beta \ne 14 \Rightarrow D = 0, D_z \ne 0$. So no solution

Option 4 : $\alpha = 3, \beta = 24 \Rightarrow D = 0, D_z \ne 0$. So no solution


---

## Q15 · Sets · OK · PDF page 8

Among the statements

(S1) : $(p \Rightarrow q) \vee ((\sim p) \wedge q)$ is a tautology

(S2) : $(q \Rightarrow p) \Rightarrow ((\sim p) \wedge q)$ is a contradiction

- **(A)** only (S2) is True
- **(B)** neither (S1) nor (S2) is True ✅
- **(C)** Both (S1) and (S2) are True
- **(D)** only (S1) is True

**Answer:** B

**Solution:**

S1 : $(p \to q) \vee ((\sim p) \wedge q)$

$\equiv (\sim p \vee q) \vee (\sim p \wedge q)$

$= \sim p \vee (q \vee (\sim p \wedge q))$

$= \sim p \vee q \ne t$

S2 : $(q \to p) \to (\sim p \wedge q)$

$= (q \to p) \to \sim(p \vee \sim q)$

$= (q \to p) \to \sim(q \to p)$ (Let $q \to p = s$)

$= s \to \sim s$

$= (\sim s) \vee (\sim s) = \sim s = \sim(q \to p) = \sim(\sim q \vee p)$

$= q \wedge \sim p \ne c$


---

## Q16 · Three Dimensional Geometry · OK · PDF page 8

Let the line $L$ pass through the point $(0, 1, 2)$, intersect the line $\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}$ and be parallel to the plane $2x + y - 3z = 4$. Then the distance of the point $P(1, -9, 2)$ from the line $L$ is.

- **(A)** $\sqrt{74}$ ✅
- **(B)** $\sqrt{69}$
- **(C)** $\sqrt{54}$
- **(D)** 9

**Answer:** A

**Solution:**

$\overrightarrow{AQ}$ is parallel to $2x + y - 3z = 4$

so $\overrightarrow{AQ} \cdot (2\hat{i} + \hat{j} - 3\hat{k}) = 0$

$\Rightarrow 2(2\lambda + 1) + (3\lambda + 1) - 3(4\lambda + 1) = 0$

$\Rightarrow \lambda = 0$

<img src="images/jeemain-2023-04-06-s2-mat-q16/1.png" alt="Diagram of point A(0, 1, 2) joined to point Q(2λ+1, 3λ+2, 4λ+3) lying on the line (x-1)/2 = (y-2)/3 = (z-3)/4 = λ">

so $\overrightarrow{AQ} = \hat{i} + \hat{j} + \hat{k}$

Line L is $\frac{x}{1} = \frac{y - 1}{1} = \frac{z - 2}{1} = \mu$

<img src="images/jeemain-2023-04-06-s2-mat-q16/2.png" alt="Point P(1, -9, 2) above the line L, with the foot of the perpendicular F(μ, μ+1, μ+2) on L and direction i + j + k marked by an arrow">

$\overrightarrow{PF} \cdot (\hat{i} + \hat{j} + \hat{k}) = 0$

$\Rightarrow \mu - 1 + \mu + 10 + \mu = 0 \Rightarrow \mu = -3$

$F(-3, -2, -1)$

So $PF = \sqrt{16 + 49 + 9} = \sqrt{74}$


---

## Q17 · Probability · OK · PDF page 9

Three dice are rolled. If the probability of getting different numbers on the three dice is $\frac{p}{q}$, where $p$ and $q$ are co-prime, then $q - p$ is equal to

- **(A)** 4 ✅
- **(B)** 2
- **(C)** 3
- **(D)** 1

**Answer:** A

**Solution:**

Total number of outcomes $= 6 \times 6 \times 6$

Total number of favourable outcomes $= 6 \times 5 \times 4$

So probability $= \frac{5}{9} = \frac{p}{q}$


---

## Q18 · Three Dimensional Geometry · OK · PDF page 9

A plane P contains the line of intersection of planes $\vec{r} \cdot (\hat{i} + \hat{j} + \hat{k}) = 6$ and $\vec{r} \cdot (2\hat{i} + 3\hat{j} + 4\hat{k}) = -5$. If P passes through the point $(0, 2, -2)$, then square of distance of point $(12, 12, 18)$ from the plane P is

- **(A)** 310
- **(B)** 1240
- **(C)** 620 ✅
- **(D)** 155

**Answer:** C

**Solution:**

Given planes

$P_1 : x + y + z - 6 = 0$

$P_2 : 2x + 3y + 4z + 5 = 0$

Equation of plane passing through line of intersection of $P_1 = 0$ & $P_2 = 0$ is $P_1 + \lambda P_2 = 0$

$(1 + 2\lambda)x + (1 + 3\lambda)y + (1 + 4\lambda)z + (5\lambda - 6) = 0$

It passes through $(0, 2, -2)$

$2(1 + 3\lambda) + (1 + 4\lambda)(-2) + 5\lambda - 6 = 0$

$2 + 6\lambda - 2 - 8\lambda + 5\lambda - 6 = 0$

$3\lambda - 6 = 0, \lambda = 2$

So plane : $5x + 7y + 9z + 4 = 0$

distance of $(12, 12, 18) = \frac{5 \times 12 + 7 \times 12 + 9 \times 18 + 4}{\sqrt{25 + 49 + 81}}$

$d = \frac{310}{\sqrt{155}} = 2\sqrt{155}$

$d^2 = 4 \times 155 = 620$


---

## Q19 · Complex Numbers and Quadratic Equations · OK · PDF page 10

Let $a \ne b$ be two non-zero real numbers. Then the number of elements in the set $X = \{z \in C : \text{Re}(az^2 + bz) = a \text{ and } \text{Re}(bz^2 + az) = b\}$ is equal to

- **(A)** 2
- **(B)** 0 ✅
- **(C)** 1
- **(D)** 3

**Answer:** B

> ⚠️ For a = -b the set is infinite, but that is not an option; for every other pair a ≠ b the set is empty, so the intended answer is 0 (option 2). A closing line saying this has been added to the working.

**Solution:**

Let $z = x + iy$

So $\text{Re}(az^2 + bz) = a$

$\Rightarrow a(x^2 - y^2) + bx = a$

$\Rightarrow x^2 - y^2 + \frac{b}{a}x = 1$ ....... (1)

& $\text{Re}(bz^2 + az) = b$

$\Rightarrow b(x^2 - y^2) + ax = b$

$\Rightarrow x^2 - y^2 + \frac{a}{b}x = 1$ ....... (2)

(1) $-$ (2) $\Rightarrow \left(\frac{b}{a} - \frac{a}{b}\right)x = 0 \Rightarrow x = 0$ or $a = -b$ (as $a \ne b$)

Case-I. If $x = 0$

From (1) $\Rightarrow x^2 - y^2 + \frac{b}{a}x = 1 \Rightarrow -y^2 = 1 \Rightarrow y^2 = -1 \Rightarrow y \in \phi$

so $z \in \phi$.

Case-II. if $a = -b$

then from (1) $\Rightarrow x^2 - y^2 - x = 1$ has infinite solutions

Infinitely many is not among the options, so the question intends $a \ne -b$; then only Case-I applies and X is empty: the number of elements is 0.


---

## Q20 · Conic Sections · OK · PDF page 10

If the tangents at the points P and Q on the circle $x^2 + y^2 - 2x + y = 5$ meet at the point $R\left(\frac{9}{4}, 2\right)$, then the area of the triangle PQR is:

- **(A)** $\frac{5}{4}$
- **(B)** $\frac{5}{8}$ ✅
- **(C)** $\frac{13}{8}$
- **(D)** $\frac{13}{4}$

**Answer:** B

**Solution:**

Length of tangent from R on circle $= \sqrt{\frac{81}{16} + 4 - \frac{9}{2} + 2 - 5}$

$L = \sqrt{\frac{81 - 72 + 16}{16}} = \left(\frac{5}{4}\right)$

Radius of circle is $\Rightarrow r = \sqrt{1 + \frac{1}{4} + 5}$

$= \sqrt{\frac{25}{4}} = \frac{5}{2}$

Hence area of $\Delta PQR$ is $= \frac{L^3 r}{L^2 + r^2} = \frac{\frac{125}{64} \cdot \frac{5}{2}}{\frac{25}{16} + \frac{25}{4}} = \frac{625}{128} \times \frac{16}{125} = \frac{5}{8}$


---

## Q21 · Integrals · OK · PDF page 11

Let $f(x) = \frac{x}{\left(1 + x^n\right)^{\frac{1}{n}}}, x \in R - \{-1\}, n \in N, n > 2$.

If $f^n(x) = (f \circ f \circ f \ldots$ upto $n$ times$)(x)$, then $\lim_{n \to \infty}\int_0^1 x^{n-2}\left(f^n(x)\right)dx$ is equal to \_\_\_\_\_\_.


**Answer:** 0 (± 0)

> ⚠️ The source printed f(x) = x/(1 + x^2)^(1/n); restored to x/(1 + x^n)^(1/n), whose n-fold composition is the x/(1 + nx^n)^(1/n) used in the working (the substitution there is also corrected to 1 + nx^n = t^n). The answer is 0 either way, since 0 ≤ f^n(x) ≤ x on [0, 1] makes the integral at most 1/n.

**Solution:**

$f^n(x) = \frac{x}{\left(1 + nx^n\right)^{\frac{1}{n}}}$

$\lim_{n \to \infty}\int_0^1 x^{n-2}\left(f^n(x)\right)dx = \lim_{n \to \infty}\int_0^1 \frac{x^{n-1}}{\left(1 + nx^n\right)^{\frac{1}{n}}}dx$ $\quad (1 + nx^n = t^n \Rightarrow n^2 \cdot x^{n-1}dx = nt^{n-1}dt)$

$= \int_1^{(n+1)^{\frac{1}{n}}} \frac{t^{n-1}}{n \cdot t}dt = \left[\frac{t^{n-1}}{n(n-1)}\right]_1^{(n+1)^{\frac{1}{n}}}$ $\quad = \lim_{n \to \infty}\frac{(n+1)^{\frac{n-1}{n}} - 1}{n(n-1)}$

$\lim_{n \to \infty}\frac{\frac{(n+1)}{(n+1)^{\frac{1}{n}}} - 1}{n(n-1)} = 0$


---

## Q22 · Statistics · OK · PDF page 11

If the mean and variance of the frequency distribution

<table><tr><th>$x_i$</th><td>2</td><td>4</td><td>6</td><td>8</td><td>10</td><td>12</td><td>14</td><td>16</td></tr><tr><th>$f_i$</th><td>4</td><td>4</td><td>$\alpha$</td><td>15</td><td>8</td><td>$\beta$</td><td>4</td><td>5</td></tr></table>

are 9 and 15.08 respectively, then the value of $\alpha^2 + \beta^2 - \alpha\beta$ is \_\_\_\_\_\_.


**Answer:** 25 (± 0)

**Solution:**

Subtract 9 in all obs.

<table><tr><th>$x_i$</th><td>-7</td><td>-5</td><td>-3</td><td>-1</td><td>1</td><td>3</td><td>5</td><td>7</td></tr><tr><th>$f_i$</th><td>4</td><td>4</td><td>$\alpha$</td><td>15</td><td>8</td><td>$\beta$</td><td>4</td><td>5</td></tr></table>

has $\bar{x} = 0$ & $\sigma^2 = 15.08$

$\bar{x} = 0 \Rightarrow -28 - 20 - 3\alpha - 15 + 8 + 3\beta + 20 + 35 = 0 \Rightarrow \alpha = \beta$

Now $\sigma^2 = 15.08 \Rightarrow \frac{\sum f_ix_i^2}{\sum f_i} - \bar{x}^2 = 15.08$

$\Rightarrow \frac{4 \times 49 + 4 \times 25 + \alpha \cdot 9 + 15 \times 1 + 8 \times 1 + \beta \times 9 + 4 \times 25 + 5 \times 49}{40 + 2\alpha} = 15.08$

$\Rightarrow \alpha = 5 \Rightarrow \alpha^2 = 25$

Now $\alpha^2 + \beta^2 - \alpha\beta = \alpha^2 + \alpha^2 - \alpha^2 = \alpha^2 = 25$


---

## Q23 · Sequences and Series · OK · PDF page 12

If $(20)^{19} + 2(21)(20)^{18} + 3(21)^2(20)^{17} + \ldots + 20(21)^{19} = k(20)^{19}$, then $k$ is equal to \_\_\_\_\_\_.


**Answer:** 400 (± 0)

**Solution:**

$k = 1 + 2\left(\frac{21}{20}\right) + 3\left(\frac{21}{20}\right)^2 + \ldots\ldots + 20\left(\frac{21}{20}\right)^{19}$

$k = 1 + 2r + 3r^2 + 4r^3 + \ldots\ldots 20r^{19}$ where $r = \frac{21}{20}$ ............ (1)

$kr = r + 2r^2 + 3r^3 + \ldots\ldots + 20r^{20}$ ..............(2)

by (1) $-$ (2)

$(1 - r)k = 1 + r + r^2 + \ldots\ldots + r^{19} - 20r^{20}$

$-\frac{1}{20}k = 1\frac{(r^{20} - 1)}{r - 1} - 20r^{20}$

$-\frac{1}{20}k = \frac{\left(\frac{21}{20}\right)^{20} - 1}{\left(\frac{21}{20} - 1\right)} - 20\left(\frac{21}{20}\right)^{20}$

$-\frac{1}{20}k = 20\left(\frac{21}{20}\right)^{20} - 20 - 20\left(\frac{21}{20}\right)^{20}$

$k = 400$


---

## Q24 · Conic Sections · OK · PDF page 12

Let the eccentricity of an ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ is reciprocal to that of the hyperbola $2x^2 - 2y^2 = 1$. If the ellipse intersects the hyperbola at right angles, then square of length of the latus-rectum of the ellipse is .......


**Answer:** 2 (± 0)

**Solution:**

Let $e_1$ be eccentricity of ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$

Let $e_2$ be eccentricity of hyperbola $2x^2 - 2y^2 = 1$

$e_2 = \sqrt{2} \Rightarrow e_1 = \frac{1}{\sqrt{2}}$

focus of ellipse $S_1 \equiv (ae_1, 0)$

focus of hyperbola $S_2 = \left(\frac{1}{\sqrt{2}} \cdot \sqrt{2}, 0\right) \equiv (1, 0)$

since both are orthogonal so $S_1$ & $S_2$ are coincident

$ae_1 = 1 \Rightarrow a = \sqrt{2}$

$b^2 = a^2\left(1 - \frac{1}{2}\right) = 2 \times \frac{1}{2} = 1$

$LL'$ = length of latus rectum $= \frac{2b^2}{a} = \frac{2}{\sqrt{2}} = \sqrt{2}$

$(LL')^2 = 2$


---

## Q25 · Complex Numbers and Quadratic Equations · OK · PDF page 13

For $\alpha, \beta, z \in C$ and $\lambda > 1$, if $\sqrt{\lambda - 1}$ is the radius of the circle $|z - \alpha|^2 + |z - \beta|^2 = 2\lambda$, then $|\alpha - \beta|$ is equal to \_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$|z|^2 + |\alpha|^2 - 2\text{Re}(z\bar{\alpha}) + |z|^2 + |\beta|^2 - 2\text{Re}(z\bar{\beta}) = 2\lambda$

$\Rightarrow |z|^2 - \frac{\overline{\alpha + \beta}}{2}z - \frac{\alpha + \beta}{2}\bar{z} + \frac{|\alpha|^2 + |\beta|^2}{2} - \lambda = 0$

radius $= \sqrt{\left|\frac{\alpha + \beta}{2}\right|^2 - \left(\frac{|\alpha|^2 + |\beta|^2}{2} - \lambda\right)} = \sqrt{\lambda - 1}$

$\Rightarrow \left|\frac{\alpha - \beta}{2}\right|^2 = 1 \Rightarrow |\alpha - \beta|^2 = 4$

$\Rightarrow |\alpha - \beta| = 2$


---

## Q26 · Three Dimensional Geometry · OK · PDF page 13

If the lines $\frac{x - 1}{2} = \frac{2 - y}{-3} = \frac{z - 3}{\alpha}$ and $\frac{x - 4}{5} = \frac{y - 1}{2} = \frac{z}{\beta}$ intersect, then the magnitude of the minimum value of $8\alpha\beta$ is \_\_\_\_\_\_.


**Answer:** 18 (± 0)

**Solution:**

Let $\frac{x - 1}{2} = \frac{2 - y}{-3} = \frac{z - 3}{\alpha} = \lambda$

$\frac{x - 4}{5} = \frac{y - 1}{2} = \frac{z}{\beta} = \mu$

So $(1 + 2\lambda, 2 + 3\lambda, 3 + \alpha\lambda) = (4 + 5\mu, 1 + 2\mu, \beta\mu)$

$1 + 2\lambda = 4 + 5\mu \Rightarrow \left(\frac{3 + 5\mu}{2} = \frac{2\mu - 1}{3} \Rightarrow 9 + 15\mu = 4\mu - 2 \Rightarrow \mu = -1\right)$

$2 + 3\lambda = 1 + 2\mu \Rightarrow (2 + 3\lambda = 1 - 2 \Rightarrow \lambda = -1)$

$3 + \alpha\lambda = \beta\mu$

$3 - \alpha = -\beta$

$\Rightarrow \beta = \alpha - 3$

Now $8\alpha\beta = 8\alpha(\alpha - 3) = 8(\alpha^2 - 3\alpha)$

$\ge 8\left(-\frac{D}{4a}\right) = 8 \times \left(-\frac{9}{4}\right) = -18$. Ans. 18


---

## Q27 · Application of Derivatives · OK · PDF page 13

The number of points, where the curve $y = x^5 - 20x^3 + 50x + 2$ crosses the x-axis, is \_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$y = x^5 - 20x^3 + 50x + 2$

$y' = 5x^4 - 60x^2 + 50$

$= 5(x^4 - 12x^2 + 10) = 0$

$= 5((x^2 - 6)^2 - 26) = 0$

$= 5(x^2 - 6 - \sqrt{26})(x^2 - 6 + \sqrt{26})$

$= 5\left(x - \sqrt{6 + \sqrt{26}}\right)\left(x + \sqrt{6 + \sqrt{26}}\right)\left(x - \sqrt{6 - \sqrt{26}}\right)\left(x + \sqrt{6 - \sqrt{26}}\right)$

<img src="images/jeemain-2023-04-06-s2-mat-q27/1.png" alt="Graph of the quintic y = x^5 - 20x^3 + 50x + 2 against the x-axis, with turning points at x = -sqrt(6+sqrt26), -sqrt(6-sqrt26), sqrt(6-sqrt26), sqrt(6+sqrt26), crossing the axis five times">

For values of $x$ where $y' = 0$ i.e. $x^4 - 12x^2 + 10 = 0$

$y = x(x^4 - 20x^2 + 50) + 2$

$= x(-8x^2 + 40) + 2$

$= -8x(x^2 - 5) + 2$

$x^2 - 6 = \pm\sqrt{26}$

for $x^2 = 6 - \sqrt{26}$

$y = -8x(1 - \sqrt{26}) + 2$

For $x^2 = 6 + \sqrt{26}$

$y = -8x(1 + \sqrt{26}) + 2$

For $x = -\sqrt{6 + \sqrt{26}}$ $y$ is positive; & for $x = \sqrt{6 + \sqrt{26}}$ $y$ is negative

for $x = -\sqrt{6 - \sqrt{26}}$ $y$ is negative; for $x = \sqrt{6 - \sqrt{26}}$ $y$ is positive


---

## Q28 · Trigonometric Functions · OK · PDF page 14

The value of $\tan 9^{\circ} - \tan 27^{\circ} - \tan 63^{\circ} + \tan 81^{\circ}$ is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$\tan 9^{\circ} - \tan 27^{\circ} - \cot 27^{\circ} + \cot 9^{\circ}$

$(\tan 9^{\circ} + \cot 9^{\circ}) - (\tan 27^{\circ} + \cot 27^{\circ})$

$\frac{\sin^2 9^{\circ} + \cos^2 9^{\circ}}{\sin 9^{\circ}\cos 9^{\circ}} - \frac{\sin^2 27^{\circ} + \cos^2 27^{\circ}}{\cos 27^{\circ}\sin 27^{\circ}}$

$\frac{2}{\sin 18^{\circ}} - \frac{2}{\sin 54^{\circ}} = \frac{8}{\sqrt{5} - 1} - \frac{8}{\sqrt{5} + 1} = \frac{8(\sqrt{5} + 1 - \sqrt{5} + 1)}{5 - 1} = \frac{16}{4} = 4$


---

## Q29 · Differential Equations · OK · PDF page 14

Let a curve $y = f(x), x \in (0, \infty)$ pass through the points $P\left(1, \frac{3}{2}\right)$ and $Q\left(\alpha, \frac{1}{2}\right)$. If the tangent at any point $R(b, f(b))$ to the given curve cuts the y-axis at the point $S(0, c)$ such that $bc = 3$, then $(PQ)^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

Equation of tangent at $R(b, f(b))$

$y - f(b) = f'(b)(x - b)$

passes through $(0, c)$ so

$c - f(b) = f'(b)(-b)$

$bf'(b) - f(b) = -c$

$bf'(b) - f(b) = -\frac{3}{b}$

$\Rightarrow \frac{bf'(b) - f(b)}{b^2} = -\frac{3}{b^3}$

$\Rightarrow \frac{f(b)}{b} = +\frac{3}{2b^2} + \lambda$

it passes through $P\left(1, \frac{3}{2}\right)$

$\Rightarrow \frac{3}{2} = +\frac{3}{2} + \lambda \Rightarrow \lambda = 0$

So, $f(b) = \frac{3}{2b}$

it passes through $\left(\alpha, \frac{1}{2}\right)$

So, $\frac{1}{2} = \frac{3}{2\alpha} \Rightarrow \alpha = 3$

So, $P\left(1, \frac{3}{2}\right)$ and $Q\left(3, \frac{1}{2}\right)$

So, $PQ^2 = 4 + 1 = 5$


---

## Q30 · Permutations and Combinations · OK · PDF page 15

The number of 4-letter words, with or without meaning, each consisting of 2 vowels and 2 consonants, which can be formed from the letters of the word UNIVERSE without repetition is \_\_\_\_\_\_.


**Answer:** 432 (± 0)

**Solution:**

Vowels : UIEE

Consonants : NVRS

All different $= {}^3C_2 \cdot {}^4C_2 \times 4! = 432$
