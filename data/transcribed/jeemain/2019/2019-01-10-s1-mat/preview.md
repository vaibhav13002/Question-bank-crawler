# 10 Jan 2019 Shift 1 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-01-10-s1/careerpoint_que_1733380740.pdf`


---

## Q1 · Sets · OK · PDF page 30

In a class of 140 students numbered 1 to 140, all even numbered students opted Mathematics course, those whose number is divisible by 3 opted Physics course and those whose number is divisible by 5 opted Chemistry course. Then the number of students who did not opt for any of the three courses is :

- **(A)** 42
- **(B)** 102
- **(C)** 1
- **(D)** 38 ✅

**Answer:** D

**Solution:**

Maths $= \{2, 4, 6, 8, \ldots, 138, 140\} \Rightarrow n(M) = 70$

Physics $= \{3, 6, 9, \ldots, 138\} \Rightarrow n(P) = 46$

Maths & physics $= \{6, 12, 18, \ldots, 138\} \Rightarrow n(M \cap P) = 23$

Chem. $= \{5, 10, 15, 20, \ldots, 140\} \Rightarrow n(C) = 28$

Maths & Chem $= \{10, 20, \ldots, 140\} \Rightarrow n(M \cap C) = 14$

Phy & Chem $= \{15, 30, \ldots, 135\} \Rightarrow n(P \cap C) = 9$

All three subject $= \{30, 60, \ldots, 120\} = 4 \Rightarrow n(P \cap C \cap M) = 4 = n(\cup) - n(P \cup C \cup M)$

Number of students without any subject opted $= 140 - (70) - 46 - 28 + 23 + 14 + 9 - 4 = 0 = 42 - 4 = 38$


---

## Q2 · Vector Algebra · OK · PDF page 30

Let $\vec{a} = 2\hat{i} + \lambda_1\hat{j} + 3\hat{k}$, $\vec{b} = 4\hat{i} + (3 - \lambda_2)\hat{j} + 6\hat{k}$, and $\vec{c} = 3\hat{i} + 6\hat{j} + (\lambda_3 - 1)\hat{k}$ be three vectors such that $\vec{b} = 2\vec{a}$ and $\vec{a}$ is perpendicular to $\vec{c}$. Then a possible value of $(\lambda_1, \lambda_2, \lambda_3)$ is -

- **(A)** $(1, 5, 1)$
- **(B)** $(1, 3, 1)$
- **(C)** $\left(-\frac{1}{2}, 4, 0\right)$ ✅
- **(D)** $\left(\frac{1}{2}, 4, -2\right)$

**Answer:** C

**Solution:**

$\vec{a} \cdot \vec{c} = 0 \Rightarrow 6 + 6\lambda_1 + 3(\lambda_3 - 1) = 0$

$\Rightarrow \lambda_3 = -2\lambda_1 - 1$

$\vec{b} = 2\vec{a} \Rightarrow 3 - \lambda_2 = 2\lambda_1$

$\Rightarrow \lambda_2 = 3 - 2\lambda_1$

Let $\lambda_1 = 1$ ; $\lambda_2 = 1$ ; $\lambda_3 = -3$

$\lambda_1 = -\frac{1}{2}$ ; $\lambda_2 = 4$ ; $\lambda_3 = 0$

$\lambda_1 = \frac{1}{2}$ ; $\lambda_2 = 2$ ; $\lambda_3 = -2$


---

## Q3 · Principle of Mathematical Induction · OK · PDF page 31

Consider the statement : \"$P(n) : n^2 - n + 41$ is prime\". Then which one of the following is true ?

- **(A)** $P(5)$ is false but $P(3)$ is true
- **(B)** Both $P(3)$ and $P(5)$ are true ✅
- **(C)** $P(3)$ is false but $P(5)$ is true
- **(D)** Both $P(3)$ and $P(5)$ are false

**Answer:** B

**Solution:**

$P(n) = n^2 - n + 41$

$P(5) = 25 - 5 + 41 = 61$

$P(3) = 9 - 3 + 41 = 47$

Both true


---

## Q4 · Conic Sections · OK · PDF page 31

If a circle C passing through the point $(4, 0)$ touches the circle $x^2 + y^2 + 4x - 6y = 12$ externally at the point $(1, -1)$, then the radius of C is -

- **(A)** $5$ ✅
- **(B)** $2\sqrt{5}$
- **(C)** $4$
- **(D)** $\sqrt{57}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-01-10-s1-mat-q4/1.png" alt="two circles touching externally at the point (1, -1): the small circle C on the left, with S2 marked inside it, and the larger circle S1 on the right">

Circle C $\quad S_1 + \lambda S_2 = 0$

$x^2 + y^2 + 4x - 6y - 12 + \lambda\left((x - 1)^2 + (y + 1)^2\right) = 0$

it passes through $(4, 0)$

$16 + 0 + 16 - 0 - 12 + \lambda(9 + 1) = 0$

$\lambda = -2$

$x^2 + y^2 + 4x - 6y - 12 - 2(x^2 + y^2 - 2x + 2y + 2) = 0$

$x^2 + y^2 - 8x + 10y + 16 = 0$

$r = \sqrt{16 + 25 - 16} = 5$


---

## Q5 · Conic Sections · OK · PDF page 31

If the parabolas $y^2 = 4b(x - c)$ and $y^2 = 8ax$ have a common normal, then which one of the following is a valid choice for the ordered triad $(a, b, c)$ ?

- **(A)** $(1, 1, 3)$ ✅
- **(B)** $(1, 1, 0)$
- **(C)** $\left(\frac{1}{2}, 2, 0\right)$
- **(D)** $\left(\frac{1}{2}, 2, 3\right)$

**Answer:** A

> ⚠️ The x-axis is a common normal for every option, so the question must mean a common normal other than the x-axis: m^2 = (2b + c - 4a)/(2a - b) > 0 holds only for (1, 1, 3) (values 1, -2, -2, -5). Option 1 is a valid choice under either reading.

**Solution:**

$y^2 = 8ax$ Normal $y = mx - 4am - 2am^3$ $\quad\ldots..(1)$

$y^2 = 4b(x - c)$ Normal $y = m'(x - c) - 2bm' - bm'^3$

$y = m'x - m'c - 2bm' - bm'^3$ $\quad\ldots..(2)$

For common normal ; compare eq.(1) & eq.(2)

$\frac{1}{1} = \frac{m}{m'} = \frac{4am + 2am^3}{m'c + 2bm' + bm'^3}$

$m = m'$ ; $m'c + 2bm' + bm'^3 = 4am + 2am^3$

$m\left(m^2(2a - b) + 4a - 2b - c\right) = 0$

Case(I) $m = 0$

x-axis is common normal of both curve

All option are correct $(1), (2), (3), (4)$

Case (II) $m \ne 0$

$m^2 = \frac{2b + c - 4a}{2a - b} \gt 0$

$= \frac{c}{2a - b} - 2 \gt 0$

Only option $(1)$, $(1, 1, 3)$ satisfy it


---

## Q6 · Three Dimensional Geometry · OK · PDF page 32

The plane passing through the point $(4, -1, 2)$ and parallel to the lines $\frac{x + 2}{3} = \frac{y - 2}{-1} = \frac{z + 1}{2}$ and $\frac{x - 2}{1} = \frac{y - 3}{2} = \frac{z - 4}{3}$ also passes through the point -

- **(A)** $(1, 1, -1)$
- **(B)** $(1, 1, 1)$ ✅
- **(C)** $(-1, -1, -1)$
- **(D)** $(-1, -1, 1)$

**Answer:** B

**Solution:**

Normal of plane $= \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & -1 & 2 \\ 1 & 2 & 3 \end{vmatrix} = \hat{i}(-3 - 4) - \hat{j}(9 - 2) + \hat{k}(6 + 1)$

$= -7\hat{i} - 7\hat{j} + 7\hat{k}$

D.r.s. of normal of plane $= 1, 1, -1$

Eq. of plane $1(x - 4) + 1(y + 1) - 1(z - 2) = 0$

$x + y - z - 1 = 0$

Option (2) point $(1, 1, 1)$ satisfy it


---

## Q7 · Integrals · OK · PDF page 32

Let $n \ge 2$ be a natural number and $0 \lt \theta \lt \frac{\pi}{2}$. Then $\displaystyle\int \frac{(\sin^n\theta - \sin\theta)^{1/n}\cos\theta}{\sin^{n+1}\theta}\, d\theta$ is equal to -

(where C is a constant of integration)

- **(A)** $\frac{n}{n^2 - 1}\left(1 + \frac{1}{\sin^{n-1}\theta}\right)^{\frac{n+1}{n}} + C$
- **(B)** $\frac{n}{n^2 - 1}\left(1 - \frac{1}{\sin^{n+1}\theta}\right)^{\frac{n+1}{n}} + C$
- **(C)** $\frac{n}{n^2 - 1}\left(1 - \frac{1}{\sin^{n-1}\theta}\right)^{\frac{n+1}{n}} + C$ ✅
- **(D)** $\frac{n}{n^2 + 1}\left(1 - \frac{1}{\sin^{n-1}\theta}\right)^{\frac{n+1}{n}} + C$

**Answer:** C

**Solution:**

put $\sin\theta = t \Rightarrow \cos\theta\, d\theta = dt$

$I = \displaystyle\int \frac{(t^n - t)^{1/n}}{t^{n+1}}\, dt = \int \frac{\left(1 - \frac{1}{t^{n-1}}\right)^{1/n}}{t^n}\, dt$

$= \displaystyle\int x^{1/n} \frac{dx}{(n - 1)}$ $\qquad$ put $1 - \frac{1}{t^{n-1}} = x$

$\Rightarrow (n - 1)t^{-(n-1)-1}\, dt = dx \Rightarrow (n - 1)\frac{dt}{t^n} = dx$

$= \frac{1}{(n - 1)} \frac{x^{\frac{1}{n} + 1}}{\frac{1}{n} + 1} + C$

$= \frac{n}{n^2 - 1}\left(1 - \frac{1}{\sin^{n-1}\theta}\right)^{\frac{n+1}{n}} + C$


---

## Q8 · Statistics · OK · PDF page 33

The mean of five observations is 5 and their variance is 9.20. If three of the given five observations are 1, 3 and 8, then a ratio of other two observations is -

- **(A)** $6 : 7$
- **(B)** $10 : 3$
- **(C)** $4 : 9$ ✅
- **(D)** $5 : 8$

**Answer:** C

**Solution:**

$\mu = 5$; variance $= 9.20$

$\mu = \frac{1 + 3 + 8 + x_1 + x_2}{5} = 5 \Rightarrow x_1 + x_2 = 13$

$9.20 = \frac{1}{n}\Sigma x_i^2 - \mu^2 \Rightarrow \Sigma x_i^2 = (9.20 + 25)5$

$1 + 9 + 64 + x_1^2 + x_2^2 = 171$

$x_1^2 + x_2^2 = 97 \Rightarrow x_1^2 + (13 - x_1)^2 = 97$

$(x_1 - 9)(x_1 - 4) = 0$

$x_1 = 9$ ; $x_2 = 4$

$x_1 = 4$ ; $x_2 = 9$

$x_1 : x_2 = 4 : 9$ or $9 : 4$


---

## Q9 · Determinants · OK · PDF page 33

If the system of equations

$x + y + z = 5$

$x + 2y + 3z = 9$

$x + 3y + \alpha z = \beta$

has infinitely many solutions, then $\beta - \alpha$ equals -

- **(A)** $8$ ✅
- **(B)** $21$
- **(C)** $18$
- **(D)** $5$

**Answer:** A

**Solution:**

$\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & \alpha \end{vmatrix} = 2\alpha + 3 + 3 - 2 - 9 - \alpha = 0$

$\Rightarrow \alpha = 5$

Here $P_1 + P_3 = 2P_2$

For $\infty$ solution

$\frac{5 + \beta}{2} = 9 \Rightarrow \beta = 13$ $\quad\therefore \beta - \alpha = 8$


---

## Q10 · Complex Numbers and Quadratic Equations · OK · PDF page 34

If $5, 5r, 5r^2$ are the lengths of the sides of a triangle, then r cannot be equal to -

- **(A)** $\frac{7}{4}$ ✅
- **(B)** $\frac{5}{4}$
- **(C)** $\frac{3}{4}$
- **(D)** $\frac{3}{2}$

**Answer:** A

**Solution:**

Sum of two sides $\gt$ third side

$5 + 5r \gt 5r^2 \Rightarrow r^2 - r - 1 \lt 0$

$\left(r - \frac{1}{2}\right)^2 - \frac{5}{4} \lt 0$

$\left(r - \frac{1}{2} + \frac{\sqrt{5}}{2}\right)\left(r - \frac{1}{2} - \frac{\sqrt{5}}{2}\right) \lt 0$

$\frac{1 - \sqrt{5}}{2} \lt r \lt \frac{1 + \sqrt{5}}{2} \approx 1.618$

$\frac{7}{4} \gt \frac{1 + \sqrt{5}}{2}$


---

## Q11 · Probability · OK · PDF page 34

An unbiased coin is tossed. If the outcome is a head then a pair of unbiased dice is rolled and the sum of the numbers obtained on them is noted. If the toss of the coin results in tail then a card from a well-shuffled pack of nine cards numbered 1, 2, 3, $\ldots$, 9 is randomly picked and the number on the card is noted. The probability that the noted number is either 7 or 8 is -

- **(A)** $\frac{19}{36}$
- **(B)** $\frac{15}{72}$
- **(C)** $\frac{13}{36}$
- **(D)** $\frac{19}{72}$ ✅

**Answer:** D

**Solution:**

Sum of number of dice is 7

$(1, 6)$, $(2, 5)$, $(3, 4)$

$(6, 1)$, $(5, 2)$, $(4, 3)$

Sum of number of dice is 8

$(2, 6)$, $(3, 5)$, $(4, 4)$, $(6, 2)$, $(5, 3)$

$P(\text{sum } 7 \text{ or } 8) = \frac{11}{36}$

(Head + dice sum 7 or 8) $\qquad$ (tail 1 + 7 or 8 appear)

$P(A) = \frac{1}{2}\left(\frac{11}{36}\right) + \frac{1}{2}\left(\frac{2}{9}\right)$

$= \frac{11}{72} + \frac{1}{9} = \frac{19}{72}$


---

## Q12 · Continuity and Differentiability · OK · PDF page 34

Let $f : R \to R$ be a function such that $f(x) = x^3 + x^2 f'(1) + x f''(2) + f'''(3)$, $x \in R$. Then $f(2)$ equals -

- **(A)** $30$
- **(B)** $-2$ ✅
- **(C)** $-4$
- **(D)** $8$

**Answer:** B

**Solution:**

$f(x) = x^3 + x^2 f'(1) + x f''(2) + f'''(3)$, $x \in R$

$f'(x) = 3x^2 + 2x f'(1) + f''(2) \Rightarrow f'(1) = 3 + 2f'(1) + f''(2)$

$\Rightarrow f'(1) + f''(2) + 3 = 0$

$f''(x) = 6x + 2f'(1) \Rightarrow f''(2) = 12 + 2f'(1)$

$\Rightarrow -f'(1) - 3 = 12 + 2f'(1)$

$\Rightarrow f'(1) = -5$ ; $f''(2) = 2$

$f'''(x) = 6 \Rightarrow f'''(3) = 6$

$f(x) = x^3 - 5x^2 + 2x + 6$

$f(2) = 8 - 20 + 4 + 6 = -2$


---

## Q13 · Conic Sections · OK · PDF page 35

The equation of a tangent to the hyperbola $4x^2 - 5y^2 = 20$ parallel to the line $x - y = 2$ is -

- **(A)** $x - y + 9 = 0$
- **(B)** $x - y - 3 = 0$
- **(C)** $x - y + 1 = 0$ ✅
- **(D)** $x - y + 7 = 0$

**Answer:** C

**Solution:**

$\frac{x^2}{5} - \frac{y^2}{4} = 1$ $\qquad$ $x - y = 2$

$y = mx \pm \sqrt{a^2m^2 - b^2}$ $\qquad$ $m = 1$

$y = x \pm \sqrt{5 - 4}$

$x - y \pm 1 = 0$


---

## Q14 · Differential Equations · OK · PDF page 35

If $\frac{dy}{dx} + \frac{3}{\cos^2 x}\,y = \frac{1}{\cos^2 x}$, $x \in \left(\frac{-\pi}{3}, \frac{\pi}{3}\right)$ and $y\left(\frac{\pi}{4}\right) = \frac{4}{3}$, then $y\left(-\frac{\pi}{4}\right)$ equals -

- **(A)** $\frac{1}{3} + e^6$ ✅
- **(B)** $\frac{1}{3}$
- **(C)** $\frac{1}{3} + e^3$
- **(D)** $-\frac{4}{3}$

**Answer:** A

**Solution:**

$\frac{dy}{dx} + 3\sec^2 x\, y = \sec^2 x$ $\qquad$ $x \in \left(-\frac{\pi}{3}, \frac{\pi}{3}\right)$

$IF = e^{\int 3\sec^2 x\, dx} = e^{3\tan x}$

$y e^{3\tan x} = \displaystyle\int e^{3\tan x}\sec^2 x\, dx$

$y e^{3\tan x} = \displaystyle\int e^t \frac{dt}{3}$ $\qquad$ put $3\tan x = t \Rightarrow 3\sec^2 x\, dx = dt$

$y e^{3\tan x} = \frac{e^t}{3} + C = \frac{e^{3\tan x}}{3} + C$

$y\left(\frac{\pi}{4}\right) = \frac{4}{3} \Rightarrow \frac{4}{3}e^3 = \frac{e^3}{3} + C \Rightarrow C = e^3$

$y\left(\frac{-\pi}{4}\right)e^{-3} = \frac{e^{-3}}{3} + e^3 \Rightarrow y\left(\frac{-\pi}{4}\right) = \frac{1}{3} + e^6$


---

## Q15 · Straight Lines · OK · PDF page 36

A point P moves on the line $2x - 3y + 4 = 0$. If $Q(1, 4)$ and $R(3, -2)$ are fixed points, then the locus of the centroid of $\Delta PQR$ is a line -

- **(A)** parallel to y-axis
- **(B)** with slope $\frac{2}{3}$ ✅
- **(C)** parallel to x-axis
- **(D)** with slope $\frac{3}{2}$

**Answer:** B

**Solution:**

$P\left(h, \frac{2h + 4}{3}\right)$

$Q(1, 4)$ $R(3, -2)$

Centroid $G(\alpha, \beta) \equiv \left(\frac{h + 4}{3}, \frac{2h + 4 + 12 - 6}{9}\right)$

$\alpha = \frac{h + 4}{3}$ ; $\beta = \frac{2h + 10}{9}$ ; $\beta = \frac{2(3\alpha - 4) + 10}{9}$ ; $9\beta = 6\alpha + 2$

Locus $\alpha = x$ ; $\beta = y$ ; $y = \frac{2}{3}x + \frac{2}{9}$ ; Slope $= \frac{2}{3}$


---

## Q16 · Sequences and Series · OK · PDF page 36

The sum of all two digit positive numbers which when divided by 7 yield 2 or 5 as remainder is -

- **(A)** $1356$ ✅
- **(B)** $1256$
- **(C)** $1365$
- **(D)** $1465$

**Answer:** A

**Solution:**

Remainder is 2 $\{16, 23, \ldots\ldots, 93\}$ $\quad$ 12 terms

Remainder is 5 $\{12, 19, \ldots\ldots, 96\}$ $\quad$ 13 terms

Sum $= 6(16 + 93) + \frac{13}{2}(12 + 96)$

$= 1356$


---

## Q17 · Binomial Theorem · OK · PDF page 36

If $\displaystyle\sum_{i=1}^{20}\left(\frac{{}^{20}C_{i-1}}{{}^{20}C_i + {}^{20}C_{i-1}}\right)^3 = \frac{k}{21}$ then k is equal to

- **(A)** $100$ ✅
- **(B)** $200$
- **(C)** $50$
- **(D)** $400$

**Answer:** A

**Solution:**

$\displaystyle\sum_{i=1}^{20}\left(\frac{{}^{20}C_{i-1}}{{}^{21}C_i}\right)^3 = \sum_{i=1}^{20}\left(\frac{i}{21}\right)^3 = \frac{1}{(21)^3}\left(\frac{20 \cdot 21}{2}\right)^2$

$\frac{100}{21} = \frac{k}{21}$

$\therefore k = 100$


---

## Q18 · Complex Numbers and Quadratic Equations · OK · PDF page 36

Consider the quadratic equation $(c - 5)x^2 - 2cx + (c - 4) = 0$, $c \ne 5$. Let S be the set of all integral values of c for which one root of the equation lies in the interval $(0, 2)$ and its other root lies in the interval $(2, 3)$. Then the number of elements in S is -

- **(A)** $12$
- **(B)** $18$
- **(C)** $10$
- **(D)** $11$ ✅

**Answer:** D

**Solution:**

$f(x) = (c - 5)x^2 - 2cx + (c - 4) = 0$, $c \ne 5$

$f(0)\,f(2) \lt 0$

$\Rightarrow (c - 4)(c - 24) \lt 0$

$\Rightarrow c \in (4, 24)$ $\quad\ldots\ldots.(i)$

$f(2)\,f(3) \lt 0$

$\Rightarrow (c - 24)(4c - 49) \lt 0$

$\Rightarrow \frac{49}{4} \lt c \lt 24$ $\quad\ldots\ldots.(ii)$

Eq.(i) $\cap$ (ii)

$\frac{49}{4} \lt c \lt 24$

$c \in \{13, 14, \ldots\ldots, 23\}$ $\quad$ 11 elements


---

## Q19 · Application of Integrals · OK · PDF page 37

If the area enclosed between the curves $y = kx^2$ and $x = ky^2$, $(k \gt 0)$, is 1 square unit. Then k is -

- **(A)** $\sqrt{3}$
- **(B)** $\frac{\sqrt{3}}{2}$
- **(C)** $\frac{2}{\sqrt{3}}$
- **(D)** $\frac{1}{\sqrt{3}}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-01-10-s1-mat-q19/1.png" alt="an upward parabola y = kx^2 and a sideways parabola x = ky^2 both through the origin O, with the region between them in the first quadrant shaded and the point 1/k marked on the x-axis">

$y = kx^2$

$x = ky^2 \Rightarrow x = k(kx^2)^2 \Rightarrow x = k^3x^4 \Rightarrow x = 0$

$x = \frac{1}{k}$

Area $= \displaystyle\int_0^{1/k} \sqrt{\frac{x}{k}} - kx^2\, dx$

$= \left.\frac{1}{\sqrt{k}}\frac{x^{3/2}}{3/2} - k\frac{x^3}{3}\right|_0^{1/k} = 1 \Rightarrow \frac{2}{3k^2} - \frac{1}{3k^2} = 1$

$k^2 = \frac{1}{3} \Rightarrow k = \frac{1}{\sqrt{3}}$


---

## Q20 · Trigonometric Functions · OK · PDF page 37

Consider a triangular plot ABC with sides $AB = 7$ m, $BC = 5$ m and $CA = 6$ m. A vertical lamp-post at the mid point D of AC subtends an angle $30^\circ$ at B. The height (in m) of the lamp-post is -

- **(A)** $2\sqrt{21}$
- **(B)** $\frac{3}{2}\sqrt{21}$
- **(C)** $7\sqrt{3}$
- **(D)** $\frac{2}{3}\sqrt{21}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-01-10-s1-mat-q20/1.png" alt="triangle ABC with AB = 7, BC = 5, AC = 6 split at its midpoint D into segments of 3 each; the vertical lamp-post of height h rises from D and the line from B to its top makes a 30 degree angle with BD">

Median $m_B = \frac{1}{2}\sqrt{2a^2 + 2c^2 - b^2}$

$= \frac{1}{2}\sqrt{2(49) + 2(25) - 36} = \sqrt{28}$

$\tan 30^\circ = \frac{h}{BD} = \frac{1}{\sqrt{3}} \Rightarrow h = \frac{\sqrt{28}}{\sqrt{3}} = \frac{2\sqrt{21}}{3}$ cm


---

## Q21 · Application of Derivatives · OK · PDF page 38

The shortest distance between the point $\left(\frac{3}{2}, 0\right)$ and the curve $y = \sqrt{x}$, $(x \gt 0)$, is -

- **(A)** $\frac{\sqrt{3}}{2}$
- **(B)** $\frac{5}{4}$
- **(C)** $\frac{3}{2}$
- **(D)** $\frac{\sqrt{5}}{2}$ ✅

**Answer:** D

**Solution:**

$(t, \sqrt{t})$ $\left(\frac{3}{2}, 0\right)$

$(\text{distance})^2 = \left(\frac{3}{2} - t\right)^2 + (\sqrt{t})^2 = (t - 1)^2 + \frac{5}{4}$

square of minimum (distance) $= \frac{5}{4}$ at $(1, 1)$

minimum distance $= \frac{\sqrt{5}}{2}$


---

## Q22 · Integrals · OK · PDF page 38

Let $I = \displaystyle\int_a^b (x^4 - 2x^2)\, dx$. If I is minimum then the ordered pair $(a, b)$ is -

- **(A)** $(\sqrt{2}, -\sqrt{2})$
- **(B)** $(0, \sqrt{2})$
- **(C)** $(-\sqrt{2}, \sqrt{2})$ ✅
- **(D)** $(-\sqrt{2}, 0)$

**Answer:** C

**Solution:**

$I = \displaystyle\int_a^b (x^4 - 2x^2)\, dx$

$f(x) = x^4 - 2x^2 = x^2(x - \sqrt{2})(x + \sqrt{2})$

<img src="images/jeemain-2019-01-10-s1-mat-q22/1.png" alt="graph of f(x) = x^4 - 2x^2 with a double hump below the x-axis: it touches the x-axis at the origin O and crosses it at -sqrt(2) and sqrt(2); the area between the curve and the axis from -sqrt(2) to sqrt(2) is shaded">

$-\sqrt{2} \le x \le \sqrt{2}$ integration will be greatest negative

so for minimum value of I $\quad a = -\sqrt{2}$, $b = \sqrt{2}$


---

## Q23 · Limits and Derivatives · OK · PDF page 39

For each $t \in R$, let $[t]$ be the greatest integer less than or equal to t.

Then $\displaystyle\lim_{x \to 1^+} \frac{(1 - |x| + \sin|1 - x|)\sin\left(\frac{\pi}{2}[1 - x]\right)}{|1 - x|\,[1 - x]}$

- **(A)** equals $-1$
- **(B)** equals $1$
- **(C)** equals $0$ ✅
- **(D)** does not exist

**Answer:** C

**Solution:**

$\displaystyle\lim_{x \to 1^+} \frac{(1 - |x| + \sin|1 - x|)\sin\left(\frac{\pi}{2}[1 - x]\right)}{|1 - x|\,[1 - x]}$

$x = 1 + h$

$= \displaystyle\lim_{h \to 0} \frac{(1 - 1 - h + \sin h)\sin\left(\frac{\pi}{2}(-1)\right)}{h(-1)}$

$= \displaystyle\lim_{h \to 0}\left(\frac{\sin h - h}{-h}\right)(-1) = \lim_{h \to 0} \frac{\sin h}{h} - 1 = 1 - 1 = 0$


---

## Q24 · Complex Numbers and Quadratic Equations · BONUS · PDF page 39

Let $z_1$ and $z_2$ be any two non-zero complex numbers such that $3|z_1| = 4|z_2|$. If $z = \frac{3z_1}{2z_2} + \frac{2z_2}{3z_1}$ then -

- **(A)** $\text{Im}(z) = 0$ ✅
- **(B)** $|z| = \sqrt{\frac{5}{2}}$ ✅
- **(C)** $|z| = \frac{1}{2}\sqrt{\frac{17}{2}}$ ✅
- **(D)** $\text{Re}(z) = 0$ ✅

**Answer:** A, B, C, D

> ⚠️ The source marks the answer as Bonus; its solution gets |z| = √(17/2), which matches none of the options. Recorded as BONUS with all four options accepted.

**Solution:**

$3|z_1| = 4|z_2|$

$\Rightarrow 9|z_1|^2 = 16|z_2|^2$

$\Rightarrow 9z_1\bar{z}_1 = 16z_2\bar{z}_2$

$\Rightarrow \frac{3z_1}{2z_2} = \frac{8}{3}\left(\frac{\bar{z}_2}{\bar{z}_1}\right)$ $\qquad$ let $\frac{3z_1}{2z_2} = re^{i\theta}$

$re^{i\theta} = \frac{8}{3}\overline{\left(\frac{1}{\frac{2}{3}re^{i\theta}}\right)}$

$\Rightarrow re^{i\theta} = \frac{4}{r}e^{+i\theta}$

$\Rightarrow r^2 = 4 \Rightarrow r = 2$

$z = \frac{3z_1}{2z_2} + \frac{2z_2}{3z_1} = re^{i\theta} + \frac{1}{re^{i\theta}}$

$z = 2e^{i\theta} + \frac{1}{2}e^{-i\theta}$

$z = \frac{5}{2}\cos\theta + i\frac{3}{2}\sin\theta$

$|z| = \sqrt{\frac{25}{4} + \frac{9}{4}} = \sqrt{\frac{17}{2}}$

$\therefore$ No option are matched


---

## Q25 · Straight Lines · OK · PDF page 40

If the line $3x + 4y - 24 = 0$ intersects the x-axis at the point A and the y-axis at the point B, then the incentre of the triangle OAB, where O is the origin, is -

- **(A)** $(3, 4)$
- **(B)** $(2, 2)$ ✅
- **(C)** $(4, 4)$
- **(D)** $(4, 3)$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-01-10-s1-mat-q25/1.png" alt="the line 3x + 4y - 24 = 0 cutting the y-axis at B(0, 6) and the x-axis at A(8, 0); a circle with centre C is drawn inside triangle OAB touching the line at the point P">

Circle $C(r, r)$, radius r, $3x + 4y - 24 = 0$ tangent

$p = r$

$\left|\frac{3r + 4r - 24}{5}\right| = r$

$|7r - 24| = 5r$

$7r - 24 = \pm 5r$ ; $r = 6$ (not possible) ; $r = 2$ centre $(2, 2)$


---

## Q26 · Trigonometric Functions · OK · PDF page 40

The sum of all values of $\theta \in \left(0, \frac{\pi}{2}\right)$ satisfying $\sin^2 2\theta + \cos^4 2\theta = \frac{3}{4}$ is -

- **(A)** $\frac{5\pi}{4}$
- **(B)** $\frac{\pi}{2}$ ✅
- **(C)** $\pi$
- **(D)** $\frac{3\pi}{8}$

**Answer:** B

**Solution:**

$1 - \cos^2 2\theta + \cos^4 2\theta = \frac{3}{4}$

$\Rightarrow \cos^4 2\theta - \cos^2 2\theta + \frac{1}{4} = 0$

$\Rightarrow \left(\cos^2 2\theta - \frac{1}{2}\right)^2 = 0$

$\cos^2 2\theta = \frac{1}{2} = \cos^2\frac{\pi}{4}$

$2\theta = n\pi + \frac{\pi}{4}$

$\theta = \frac{n\pi}{2} + \frac{\pi}{8}$ $\qquad$ $\theta \in \left(0, \frac{\pi}{2}\right)$

$n = 0$ $\quad\theta = \frac{\pi}{8}$ $\checkmark$

$n = 1$ $\quad\theta = \frac{\pi}{2} + \frac{\pi}{8} = \frac{5\pi}{8}$ $\times$

$\theta = \frac{\pi}{2} - \frac{\pi}{8} = \frac{3\pi}{8}$ $\checkmark$

Sum of angles $= \frac{\pi}{8} + \frac{3\pi}{8} = \frac{\pi}{2}$


---

## Q27 · Three Dimensional Geometry · OK · PDF page 41

Let A be a point on the line $\vec{r} = (1 - 3\mu)\hat{i} + (\mu - 1)\hat{j} + (2 + 5\mu)\hat{k}$ and $B(3, 2, 6)$ be a point in the space. Then the value of $\mu$ for which the vector $\overrightarrow{AB}$ is parallel to the plane $x - 4y + 3z = 1$ is -

- **(A)** $\frac{1}{8}$
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{1}{4}$ ✅
- **(D)** $-\frac{1}{4}$

**Answer:** C

**Solution:**

$\overrightarrow{AB} = (3 - 1 + 3\mu)\hat{i} + (2 - \mu + 1)\hat{j} + (6 - 2 - 5\mu)\hat{k}$

$= (2 + 3\mu)\hat{i} + (3 - \mu)\hat{j} + (4 - 5\mu)\hat{k}$

$\overrightarrow{AB} \perp$ normal of plane

$(2 + 3\mu)(1) + (3 - \mu)(-4) + (4 - 5\mu)(3) = 0$

$2 - 8\mu = 0 \Rightarrow \mu = \frac{1}{4}$


---

## Q28 · Determinants · OK · PDF page 41

Let $d \in R$, and $A = \begin{bmatrix} -2 & 4 + d & (\sin\theta) - 2 \\ 1 & (\sin\theta) + 2 & d \\ 5 & (2\sin\theta) - d & (-\sin\theta) + 2 + 2d \end{bmatrix}$, $\theta \in [0, 2\pi]$. If the minimum value of $\det(A)$ is 8, then a value of d is -

- **(A)** $-7$
- **(B)** $2(\sqrt{2} + 2)$
- **(C)** $-5$ ✅
- **(D)** $2(\sqrt{2} + 1)$

**Answer:** C

**Solution:**

$R_3 \to R_3 + R_1 - 2R_2$

$\det(A) = \begin{vmatrix} -2 & 4 + d & \sin\theta - 2 \\ 1 & 2 + \sin\theta & d \\ 1 & 0 & 0 \end{vmatrix}$

$= d^2 + 4d + 4 - \sin^2\theta$

$\det(A) = (d + 2)^2 - \sin^2\theta$

min of $\det(A) = 8 = (d + 2)^2 - 1$

$(d + 2)^2 = 9 \Rightarrow d + 2 = \pm 3$

$(+)$, $d = 1$ ; $(-)$ $d = -5$


---

## Q29 · Continuity and Differentiability · OK · PDF page 42

Let $f(x) = \begin{cases} \max\{|x|, x^2\} & |x| \le 2 \\ 8 - 2|x| & 2 \lt |x| \le 4 \end{cases}$

Let S be the set of points in the interval $(-4, 4)$ at which f is not differentiable. Then S

- **(A)** equals $\{-2, -1, 1, 2\}$
- **(B)** equals $\{-2, -1, 0, 1, 2\}$ ✅
- **(C)** equals $\{-2, 2\}$
- **(D)** is an empty set

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-01-10-s1-mat-q29/1.png" alt="graph of f(x), symmetric about the y-axis: it is 0 at the origin, follows the parabola x^2 between -1 and 1 and the lines y = |x| beyond, rises to a peak of 4 at x = -2 and x = 2 (dashed verticals), then falls in straight lines to zero at x = -4 and x = 4">

not differentiable at $x = \pm 2, \pm 1, 0$


---

## Q30 · Binomial Theorem · OK · PDF page 42

If the third term in the binomial expansion of $\left(1 + x^{\log_2 x}\right)^5$ equals 2560, then a possible value of x is -

- **(A)** $2\sqrt{2}$
- **(B)** $4\sqrt{2}$
- **(C)** $\frac{1}{8}$
- **(D)** $\frac{1}{4}$ ✅

**Answer:** D

**Solution:**

$\left(1 + x^{\log_2 x}\right)^5$

$T_3 = {}^5C_2\left(x^{\log_2 x}\right)^2 = 2560$

$x^{\log_2 x} = 16$

$\log_2 x \cdot \log_2 x = \log_2 16 = 4$

$\log_2 x = \pm 2$

$\Rightarrow x = 2^2 = 4$ $x = 2^{-2} = \frac{1}{4}$
