# 23 Jan 2025 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-01-23-s2/resonance_Mathematics-v1.pdf`


---

## Q1 · Straight Lines · OK · PDF page 2

A rod of length eight units moves such that its ends A and B always lie on the lines $x - y + 2 = 0$ and $y + 2 = 0$, respectively. If the locus of the point P, that divides the rod AB internally in the ratio 2 : 1 is $9(x^2 + \alpha y^2 + \beta xy + \gamma x + 28y) - 76 = 0$, then $\alpha - \beta - \gamma$ is equal to :

- **(A)** 22
- **(B)** 23 ✅
- **(C)** 21
- **(D)** 24

**Answer:** B

**Solution:**

<img src="images/jeemain-2025-01-23-s2-mat-q1/1.png" alt="A(α, α+2) on x − y + 2 = 0, B(β, −2) on y + 2 = 0, and P(h, k) dividing AB in the ratio 2 : 1">

$P(h, k) = \left(\frac{2\beta + \alpha}{3}, \frac{-4 + \alpha + 2}{3}\right)$

$\Rightarrow \alpha = 3k + 2 \Rightarrow \alpha + 4 = 3k + 6$ ...(i)

also $3h - \alpha = 2\beta$

$\alpha - \beta = \alpha - \frac{(3h - \alpha)}{2} = \frac{3\alpha - 3h}{2} = \frac{9k - 3h + 6}{2}$ ...(ii)

Given $(\alpha - \beta)^2 + (\alpha + 4)^2 = 64$

From (i) and (ii)

$\frac{(9y - 3x + 6)^2}{4} + (3y + 6)^2 = 64$

$9\left\lbrace (x - 3y - 2)^2 + 4(y + 2)^2 \right\rbrace = 256$

$9(x^2 + 13y^2 - 6xy - 4x + 28y) - 76 = 0$

$\alpha - \beta - \gamma = 13 + 6 + 4 = 23$.


---

## Q2 · Integrals · OK · PDF page 2

If $I = \int_0^{\pi/2} \frac{\sin^{3/2} x}{\sin^{3/2} x + \cos^{3/2} x}\,dx$, then $\int_0^{2I} \frac{x \sin x \cos x}{\sin^4 x + \cos^4 x}\,dx$ equals:

- **(A)** $\frac{\pi^2}{16}$ ✅
- **(B)** $\frac{\pi^2}{4}$
- **(C)** $\frac{\pi^2}{8}$
- **(D)** $\frac{\pi^2}{12}$

**Answer:** A

> ⚠️ Option 1 is printed as π/16; the solution's value is π²/16 and the other options are all multiples of π², so it is typed as π²/16.

**Solution:**

$I = \int_0^{\pi/2} \frac{\sin^{3/2} x}{\sin^{3/2} x + \cos^{3/2} x}\,dx$ .........(1)

$I = \int_0^{\pi/2} \frac{\cos^{3/2} x}{\cos^{3/2} x + \sin^{3/2} x}\,dx$ .........(2)

(1) + (2) $\Rightarrow 2I = \frac{\pi}{2}$

$\alpha = \int_0^{\pi/2} \frac{x \sin x \cos x}{\sin^4 x + \cos^4 x}\,dx$ (Put $\tan^2 x = t$; $dt = 2\tan x \sec^2 x\,dx$)

$\alpha = \frac{\pi}{2}\int_0^{\pi/2} \frac{\sin x \cos x}{\sin^4 x + \cos^4 x}\,dx - \alpha$

$2\alpha = \frac{\pi}{2}\int_0^{\pi/2} \frac{\tan x \sec^2 x}{(\tan^2 x)^2 + 1}\,dx = \frac{\pi}{4}\int_0^{\infty} \frac{dt}{1 + t^2} = \frac{\pi}{4}\left\lbrace \frac{\pi}{2} - 0 \right\rbrace$

$\alpha = \frac{\pi^2}{16}$


---

## Q3 · Application of Integrals · OK · PDF page 3

If the area of the region $\left\lbrace (x, y) : -1 \le x \le 1, 0 \le y \le a + e^{|x|} - e^{-x}, a > 0 \right\rbrace$ is $\frac{e^2 + 8e + 1}{e}$, then the value of a is :

- **(A)** 7
- **(B)** 5 ✅
- **(C)** 8
- **(D)** 6

**Answer:** B

**Solution:**

<img src="images/jeemain-2025-01-23-s2-mat-q3/1.png" alt="region under y = a for −1 ≤ x ≤ 0 and under the rising curve y = a + e^x − e^(−x) for 0 ≤ x ≤ 1, shaded">

$y = \begin{cases} a + e^x - e^{-x} & x > 0 \\ a + e^{-x} - e^{-x} & x \lt 0 \end{cases}$

$\Rightarrow y' = e^x + e^{-x}$, So, $y \uparrow$

$A = a + \int_0^1 (a + e^x - e^{-x})\,dx = a + \left[ax + e^x + e^{-x}\right]_0^1$

$= a + \left\lbrace a + e + e^{-1} - 2 \right\rbrace = 2a + e + \frac{1}{e} - 2 = e + 8 + \frac{1}{e}$

$\Rightarrow 2a - 2 = 8 \Rightarrow a = 5$.


---

## Q4 · Integrals · OK · PDF page 3

Let $\int x^3 \sin x\,dx = g(x) + C$, where C is the constant of integration. If $8\left(g\left(\frac{\pi}{2}\right) + g'\left(\frac{\pi}{2}\right)\right) = \alpha\pi^3 + \beta\pi^2 + \gamma$, $\alpha, \beta, \gamma \in \mathbb{Z}$, then $\alpha + \beta - \gamma$ equals :

- **(A)** 55 ✅
- **(B)** 47
- **(C)** 62
- **(D)** 48

**Answer:** A

**Solution:**

$I = -x^3 \cos x + 3\int x^2 \cos x\,dx = -x^3 \cos x + 3\left\lbrace x^2 \sin x - \int 2x \sin x\,dx \right\rbrace$

$= -x^3 \cos x + 3x^2 \sin x - 6\left\lbrace -x \cos x + \int \cos x\,dx \right\rbrace$

$= \underbrace{-x^3 \cos x + 3x^2 \sin x + 6x \cos x - 6 \sin x}_{g(x)} + C$

$g\left(\frac{\pi}{2}\right) = \frac{3\pi^2}{4} - 6$. Also $x^3 \sin x = g'(x) \Rightarrow g'\left(\frac{\pi}{2}\right) = \frac{\pi^3}{8}$

$8\left(g\left(\frac{\pi}{2}\right) + g'\left(\frac{\pi}{2}\right)\right) = 8\left(\frac{3\pi^2}{4} - 6 + \frac{\pi^3}{8}\right) = \pi^3 + 6\pi^2 - 48$

So, $\alpha + \beta - \gamma = 1 + 6 + 48 = 55$.


---

## Q5 · Trigonometric Functions · OK · PDF page 4

Let the range of the function $f(x) = 6 + 16\cos x \cdot \cos\left(\frac{\pi}{3} - x\right) \cdot \cos\left(\frac{\pi}{3} + x\right) \cdot \sin 3x \cdot \cos 6x$, $x \in \mathbb{R}$ be $[\alpha, \beta]$. Then the distance of the point $(\alpha, \beta)$ from the line $3x + 4y + 12 = 0$ is :

- **(A)** 9
- **(B)** 11 ✅
- **(C)** 10
- **(D)** 8

**Answer:** B

**Solution:**

$f(x) = 6 + 4\cos 3x \cdot \sin 3x \cdot \cos 6x$

$= 6 + \sin 12x$

Range: [5, 7]

Perpendicular distance $= \frac{|15 + 28 + 12|}{5} = 11$.


---

## Q6 · Three Dimensional Geometry · OK · PDF page 4

If the square of the shortest distance between the lines $\frac{x - 2}{1} = \frac{y - 1}{2} = \frac{z + 3}{-3}$ and $\frac{x + 1}{2} = \frac{y + 3}{4} = \frac{z + 5}{-5}$ is $\frac{m}{n}$, where m, n are co-prime numbers, then m + n is equal to :

- **(A)** 6
- **(B)** 14
- **(C)** 21
- **(D)** 9 ✅

**Answer:** D

**Solution:**

$A(2, 1, -3)$, $B(-1, -3, -5)$

$\vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & -3 \\ 2 & 4 & -5 \end{vmatrix} = \hat{i}(-10 + 12) - \hat{j}(-5 + 6) + \hat{k}(0) = 2\hat{i} - \hat{j}$

$\overrightarrow{AB} = -3\hat{i} - 4\hat{j} - 2\hat{k}$

S.D. $= \left|\overrightarrow{AB} \cdot \frac{\vec{p} \times \vec{q}}{|\vec{p} \times \vec{q}|}\right|$

$d = \frac{|-6 + 4|}{\sqrt{5}}$

$d^2 = \frac{4}{5} = \frac{m}{n} \Rightarrow m + n = 9$.


---

## Q7 · Application of Derivatives · OK · PDF page 4

A spherical chocolate ball has a layer of ice-cream of uniform thickness around it. When the thickness of the ice-cream layer is 1 cm, the ice-cream melts at the rate of 81 cm$^3$/min and the thickness of the ice-cream layer decreases at the rate of $\frac{1}{4\pi}$ cm/min. The surface area (in cm$^2$) of the chocolate ball (without the ice-cream layer) is :

- **(A)** $256\pi$ ✅
- **(B)** $128\pi$
- **(C)** $225\pi$
- **(D)** $196\pi$

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-01-23-s2-mat-q7/1.png" alt="chocolate ball inside a concentric ice-cream layer of thickness 1, outer radius r">

$\frac{dv}{dt} = -81$ cm$^3$/min

$\frac{dr}{dt} = \frac{-1}{4\pi}$ cm/min

$v = \frac{4}{3}\pi r^3$

$\frac{dv}{dt} = 4\pi r^2 \frac{dr}{dt}$

$81 = 4\pi r^2 \cdot \frac{1}{4\pi}$

$r = 9$.

Surface area of chocolate ball

$= 4\pi(r - 1)^2 = 4\pi(9 - 1)^2 = 64 \times 4\pi = 256\pi$.


---

## Q8 · Three Dimensional Geometry · OK · PDF page 5

The distance of the line $\frac{x - 2}{2} = \frac{y - 6}{3} = \frac{z - 3}{4}$ from the point $(1, 4, 0)$ along the line $\frac{x}{1} = \frac{y - 2}{2} = \frac{z + 3}{3}$ is :

- **(A)** $\sqrt{14}$ ✅
- **(B)** $\sqrt{13}$
- **(C)** $\sqrt{15}$
- **(D)** $\sqrt{17}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-01-23-s2-mat-q8/1.png" alt="line through P(1, 4, 0) with direction (1, 2, 3) meeting the given line at Q(λ, 2 + 2λ, −3 + 3λ)">

Q lies on $\frac{x - 2}{2} = \frac{y - 6}{3} = \frac{z - 3}{4}$

$\Rightarrow \frac{\lambda - 2}{2} = \frac{2\lambda - 4}{3} = \frac{3\lambda - 6}{4}$

$\Rightarrow 3\lambda - 6 = 4\lambda - 8 \Rightarrow \lambda = 2$

So, Q(2, 6, 3)

$PQ = \sqrt{1 + 4 + 9} = \sqrt{14}$.


---

## Q9 · Vector Algebra · OK · PDF page 6

Let the point A divide the line segment joining the points $P(-1, -1, 2)$ and $Q(5, 5, 10)$ internally in the ratio r : 1 (r > 0). If O is the origin and $(\overrightarrow{OQ} \cdot \overrightarrow{OA}) - \frac{1}{5}\left|\overrightarrow{OP} \times \overrightarrow{OA}\right|^2 = 10$, then the value of r is :

- **(A)** 7 ✅
- **(B)** 3
- **(C)** $\sqrt{7}$
- **(D)** 14

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-01-23-s2-mat-q9/1.png" alt="A dividing PQ in the ratio r : 1, with P(−1, −1, 2) and Q(5, 5, 10)">

$\overrightarrow{OA} = \frac{r\overrightarrow{OQ} + \overrightarrow{OP}}{r + 1}$

$\overrightarrow{OP} \times \overrightarrow{OA} = r\frac{\overrightarrow{OP} \times \overrightarrow{OQ}}{r + 1}$

$\overrightarrow{PA} = \frac{r}{r + 1}\overrightarrow{PQ}$

$\overrightarrow{PQ} = 6\hat{i} + 6\hat{j} + 8\hat{k}$

$\overrightarrow{OQ} = 5\hat{i} + 5\hat{j} + 10\hat{k}$

$\left|\overrightarrow{OP} \times \overrightarrow{OQ}\right|^2 = |\overrightarrow{OP}|^2|\overrightarrow{OQ}|^2 - (\overrightarrow{OP} \cdot \overrightarrow{OQ})^2 = 6 \times 150 - 100 = 800$

$\overrightarrow{OP} \cdot \overrightarrow{OQ} = 10$

$\overrightarrow{OQ} \cdot \overrightarrow{OA} - \frac{1}{5}|\overrightarrow{OP} \times \overrightarrow{OA}|^2 = \overrightarrow{OP} \cdot \overrightarrow{OQ}$

$\overrightarrow{OQ} \cdot (\overrightarrow{OA} - \overrightarrow{OP}) = \frac{1}{5}|\overrightarrow{OP} \times \overrightarrow{OA}|^2$

$5\,\overrightarrow{OQ} \cdot \overrightarrow{PA} = |\overrightarrow{OP} \times \overrightarrow{OA}|^2$

$5\,\overrightarrow{OQ} \cdot \frac{r}{r + 1}\overrightarrow{PQ} = \frac{r^2}{(r + 1)^2}|\overrightarrow{OP} \times \overrightarrow{OQ}|^2$

$5(30 + 30 + 80) = \frac{r}{r + 1} \times 800$

$5 \times 140 = \frac{r}{r + 1} \times 800$

$7 = \frac{r}{r + 1} \times 8$

$\Rightarrow r = 7$.


---

## Q10 · Complex Numbers and Quadratic Equations · OK · PDF page 7

The number of complex numbers z, satisfying $|z| = 1$ and $\left|\frac{z}{\bar{z}} + \frac{\bar{z}}{z}\right| = 1$, is :

- **(A)** 4
- **(B)** 10
- **(C)** 8 ✅
- **(D)** 6

**Answer:** C

**Solution:**

$|z| = 1 \Rightarrow z\bar{z} = 1$

$\left|\frac{z}{\bar{z}} + \frac{\bar{z}}{z}\right| = 1 \Rightarrow |z^2 + \bar{z}^2| = 1$. Let $z = x + iy$

$\Rightarrow |x^2 - y^2 + 2ixy + x^2 - y^2 - 2ixy| = 1$

$\Rightarrow 2|x^2 - y^2| = 1$

$x^2 - y^2 = \pm\frac{1}{2}$ & $x^2 + y^2 = 1$

<strong>Case-I:</strong> $x^2 - y^2 = \frac{1}{2}$, $x^2 + y^2 = 1$

$2x^2 = \frac{3}{2}$ & $2y^2 = \frac{1}{2}$

$x = \pm\frac{\sqrt{3}}{2}$, $y = \pm\frac{1}{2} \Rightarrow$ 4 solutions

<strong>Case-II:</strong> $x^2 - y^2 = -\frac{1}{2}$, $x^2 + y^2 = 1$

$2x^2 = \frac{1}{2}$ & $2y^2 = \frac{3}{2}$

$x = \pm\frac{1}{2}$, $y = \pm\frac{\sqrt{3}}{2}$ 4 solutions

Ans. 8


---

## Q11 · Probability · OK · PDF page 7

A board has 16 squares as shown in the figure :

<img src="images/jeemain-2025-01-23-s2-mat-q11/1.png" alt="4 × 4 board of 16 squares">

Out of these 16 squares, two squares are chosen at random. The probability that they have no side in common is :

- **(A)** $\frac{3}{5}$
- **(B)** $\frac{23}{30}$
- **(C)** $\frac{4}{5}$ ✅
- **(D)** $\frac{7}{10}$

**Answer:** C

**Solution:**

Probability that side is common $= \frac{12 + 12}{{}^{16}C_2} = \frac{24 \times 2}{16 \times 15} = \frac{6 \times 2}{24 \times 15} = \frac{1}{5}$

Probability that no side common $= 1 - \frac{1}{5} = \frac{4}{5}$.


---

## Q12 · Binomial Theorem · OK · PDF page 8

If in the expansion of $(1 + x)^p(1 - x)^q$, the coefficients of x and $x^2$ are 1 and $-2$, respectively, then $p^2 + q^2$ is equal to

- **(A)** 13 ✅
- **(B)** 8
- **(C)** 20
- **(D)** 18

**Answer:** A

**Solution:**

$\left\lbrace 1 + px + \frac{p(p - 1)}{2}x^2 + \ldots \right\rbrace \left\lbrace 1 - qx + \frac{q(q - 1)}{2}x^2 - \ldots \right\rbrace$

Coefficient of $x = p - q = 1$ ......(1)

Coefficient of $x^2 = \frac{p(p - 1)}{2} - pq + \frac{q(q - 1)}{2} = -2$ ......(2)

(2) $\Rightarrow p^2 + q^2 - 2pq - (p + q) = -4$

$(p - q)^2 - (p + q) = -4$

$p + q = 5$ ......(3)

From (1) & (3)

$p = 3$, $q = 2$

$p^2 + q^2 = 9 + 4 = 13$.


---

## Q13 · Conic Sections · OK · PDF page 8

The length of the chord of the ellipse $\frac{x^2}{4} + \frac{y^2}{2} = 1$, whose mid-point is $\left(1, \frac{1}{2}\right)$, is :

- **(A)** $\frac{1}{3}\sqrt{5}$
- **(B)** $\frac{2}{3}\sqrt{15}$ ✅
- **(C)** $\frac{5}{3}\sqrt{15}$
- **(D)** $\sqrt{15}$

**Answer:** B

**Solution:**

$x^2 + 2y^2 = 4$

$T = S_1 \Rightarrow x \cdot 1 + 2y \cdot \frac{1}{2} = 1 + 2 \times \frac{1}{4} \Rightarrow x + y = \frac{3}{2}$

$x_1 + y_1 = \frac{3}{2}$, $x_2 + y_2 = \frac{3}{2}$

$\Rightarrow x_1 - x_2 + (y_1 - y_2) = 0$

$y_1 - y_2 = -(x_1 - x_2)$

$x^2 + 2\left(\frac{3}{2} - x\right)^2 = 4 \Rightarrow 2x^2 + (3 - 2x)^2 - 8 = 0$

$\Rightarrow 6x^2 - 12x + 1 = 0$

$PQ = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2} = \sqrt{2}\sqrt{(x_1 - x_2)^2} = \sqrt{2}\sqrt{(x_1 + x_2)^2 - 4x_1x_2}$

$= \sqrt{2}\sqrt{4 - 4 \times \frac{1}{6}} = \sqrt{2} \cdot 2 \cdot \frac{\sqrt{5}}{\sqrt{3} \cdot \sqrt{2}} = \frac{2}{3}\sqrt{15}$.


---

## Q14 · Sets · OK · PDF page 9

Let $A = \left\lbrace (x, y) \in \mathbb{R} \times \mathbb{R} : |x + y| \ge 3 \right\rbrace$ and $B = \left\lbrace (x, y) \in \mathbb{R} \times \mathbb{R} : |x| + |y| \le 3 \right\rbrace$. If $C = \left\lbrace (x, y) \in A \cap B : x = 0 \text{ or } y = 0 \right\rbrace$, then $\sum_{(x, y) \in C} |x + y|$ is :

- **(A)** 15
- **(B)** 24
- **(C)** 18
- **(D)** 12 ✅

**Answer:** D

**Solution:**

<strong>Case-I:</strong> If $x = 0$, $|y| \ge 3$ & $|y| \le 3 \Rightarrow y = \pm 3$

$(x, y) = (0, 3), (0, -3) \Rightarrow \Sigma|x + y| = 6$

<strong>Case-II:</strong> If $y = 0$, $|x| \ge 3$ & $|x| \le 3 \Rightarrow x = \pm 3$

$(x, y) = (3, 0), (-3, 0) \Rightarrow \Sigma|x + y| = 6$

So, $\sum_{(x, y) \in C} |x + y| = 6 + 6 = 12$.


---

## Q15 · Conic Sections · OK · PDF page 9

Let the shortest distance from $(a, 0)$, $a > 0$, to the parabola $y^2 = 4x$ be 4. Then the equation of the circle passing through the point $(a, 0)$ and the focus of the parabola and having its centre on the axis of the parabola is :

- **(A)** $x^2 + y^2 - 6x + 5 = 0$ ✅
- **(B)** $x^2 + y^2 - 8x + 7 = 0$
- **(C)** $x^2 + y^2 - 10x + 9 = 0$
- **(D)** $x^2 + y^2 - 4x + 3 = 0$

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-01-23-s2-mat-q15/1.png" alt="parabola y² = 4x with focus S(1, 0), point A(a, 0) and the foot of the normal P(t², 2t)">

Normal at 'P'

$y = -tx + 2t + t^3$

$0 = -ta + 2t + t^3$

$t^2 = a - 2$

$AP = \sqrt{(t^2 - a)^2 + 4t^2} = 4$

$4 + 4(a - 2) = 16$

$a = 5$

So, SA is diameter

$(x - 1)(x - 5) + (y - 0)(y - 0) = 0$

$x^2 + y^2 - 6x + 5 = 0$.


---

## Q16 · Differential Equations · OK · PDF page 9

Let $x = x(y)$ be the solution of the differential equation $y = \left(x - y\frac{dx}{dy}\right)\sin\left(\frac{x}{y}\right)$, $y > 0$ and $x(1) = \frac{\pi}{2}$. Then $\cos(x(2))$ is equal to :

- **(A)** $1 - 2(\log_e 2)^2$
- **(B)** $1 - 2(\log_e 2)$
- **(C)** $2(\log_e 2) - 1$
- **(D)** $2(\log_e 2)^2 - 1$ ✅

**Answer:** D

**Solution:**

$1 = \left(\frac{x}{y} - \frac{dx}{dy}\right)\sin\left(\frac{x}{y}\right)$

Let $x = ty$

So, $1 = \left\lbrace t - \left(t + y\frac{dt}{dy}\right) \right\rbrace \sin t$

$-1 = y \sin t \frac{dt}{dy} \Rightarrow \int -\frac{1}{y}\,dy = \int \sin t\,dt$

$-\ln y = -\cos t - c \Rightarrow y = e^c \cdot e^{\cos(x/y)}$

$x(1) = \frac{\pi}{2} \Rightarrow 1 = e^c \cdot e^{\cos(\pi/2)} \Rightarrow e^c = 1$

So, $y = e^{\cos(x/y)}$

$\ln y = \cos\left(\frac{x}{y}\right)$

$\Rightarrow \frac{x}{y} = \cos^{-1}(\ln y) \Rightarrow x = y\cos^{-1}(\ln y)$

$\cos x = \cos(y\cos^{-1}(\ln y))$

$\cos(x(2)) = \cos(2\cos^{-1}\ln 2) = 2(\ln 2)^2 - 1$.


---

## Q17 · Determinants · OK · PDF page 10

The system of equations

$x + y + z = 6,$

$x + 2y + 5z = 9,$

$x + 5y + \lambda z = \mu,$

has no solution if

- **(A)** $\lambda = 17, \mu = 18$
- **(B)** $\lambda = 17, \mu \ne 18$ ✅
- **(C)** $\lambda = 15, \mu \ne 17$
- **(D)** $\lambda \ne 17, \mu \ne 18$

**Answer:** B

**Solution:**

$D = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 5 \\ 1 & 5 & \lambda \end{vmatrix} = \begin{vmatrix} 1 & 0 & 0 \\ 1 & 1 & 4 \\ 1 & 4 & \lambda - 1 \end{vmatrix} = \lambda - 17 = 0 \Rightarrow \lambda = 17$

$D_x = \begin{vmatrix} 6 & 1 & 1 \\ 9 & 2 & 5 \\ \mu & 5 & 17 \end{vmatrix} = \begin{vmatrix} 0 & 1 & 0 \\ -3 & 2 & 3 \\ \mu - 30 & 5 & 12 \end{vmatrix} = (-1)(3)\left\lbrace -12 - \mu + 30 \right\rbrace = 3(\mu - 18)$

$D_y = \begin{vmatrix} 1 & 6 & 1 \\ 1 & 9 & 5 \\ 1 & \mu & 17 \end{vmatrix} = \begin{vmatrix} 1 & 6 & 1 \\ 0 & 3 & 4 \\ 0 & \mu - 9 & 12 \end{vmatrix} = 4\left\lbrace 9 - \mu + 9 \right\rbrace = -4(\mu - 18)$

$D_z = \begin{vmatrix} 1 & 1 & 6 \\ 1 & 2 & 9 \\ 1 & 5 & \mu \end{vmatrix} = \begin{vmatrix} 1 & 1 & 6 \\ 0 & 1 & 3 \\ 0 & 3 & \mu - 9 \end{vmatrix} = \mu - 9 - 9 = (\mu - 18)$

So, $\mu - 18 \ne 0 \Rightarrow \mu \ne 18$

i.e. $\lambda = 17$ & $\mu \ne 18$

If $\lambda = 17$ & $\mu = 18$ then system will have infinitely many solutions.


---

## Q18 · Matrices · OK · PDF page 11

Let $A = [a_{ij}]$ be $3 \times 3$ matrix such that $A\begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$, $A\begin{bmatrix} 4 \\ 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}$ and $A\begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$, then $a_{23}$ equals :

- **(A)** 1
- **(B)** 2
- **(C)** −1 ✅
- **(D)** 0

**Answer:** C

**Solution:**

$A\begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$ ......(1)

$A\begin{bmatrix} 4 \\ 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}$ ......(2)

$A\begin{bmatrix} 2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$ ......(3)

Let (1) + (2) $\Rightarrow A\begin{bmatrix} 4 \\ 2 \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}$ ......(4)

Now, (4) $-$ 2(3) $\Rightarrow A\begin{bmatrix} 0 \\ 0 \\ -1 \end{bmatrix} = \begin{bmatrix} -2 \\ 1 \\ 1 \end{bmatrix}$

$\begin{bmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{bmatrix}\begin{bmatrix} 0 \\ 0 \\ -1 \end{bmatrix} = \begin{bmatrix} -2 \\ 1 \\ 1 \end{bmatrix}$

$\Rightarrow -a_{13} = -2$, $-a_{23} = 1$, $-a_{33} = 1$

So, $a_{23} = -1$.


---

## Q19 · Relations and Functions · OK · PDF page 11

Let $X = \mathbb{R} \times \mathbb{R}$. Define a relation R on X as :

$(a_1, b_1)\,R\,(a_2, b_2) \Leftrightarrow b_1 = b_2$

<strong>Statement-1:</strong> R is an equivalence relation.

<strong>Statement-2:</strong> For some $(a, b) \in X$, the set $S = \left\lbrace (x, y) \in X : (x, y)\,R\,(a, b) \right\rbrace$ represents a line parallel to $y = x$

In the light of the above statements, choose the correct answer from the options given below :

- **(A)** Both Statement-I and Statement-II are false
- **(B)** Statement-I is false but Statement-II is true
- **(C)** Both Statement-I and Statement-II are true
- **(D)** Statement-I is true but Statement-II is false ✅

**Answer:** D

> ⚠️ The working calls y = b a line parallel to the y-axis; it is parallel to the x-axis. Either way it is not parallel to y = x, so the answer is unchanged.

**Solution:**

<strong>Statement-I:</strong>

Ref. : $(a_1, b_1)\,R\,(a_1, b_1) \in R\ \forall\ (a_1, b_1) \in X \Rightarrow b_1 = b_1$. So, ref.

Sym. : iff $(a_1, b_1)\,R\,(a_2, b_2) \Rightarrow (a_2, b_2)\,R\,(a_1, b_1)$; $b_1 = b_2 \Rightarrow b_2 = b_1$. So, sym.

Trans. : iff $(a_1, b_1)\,R\,(a_2, b_2)$ & $(a_2, b_2)\,R\,(a_3, b_3) \Rightarrow (a_1, b_1)\,R\,(a_3, b_3)$; $b_1 = b_2$ & $b_2 = b_3 \Rightarrow b_1 = b_3$. So, trans.

Hence, equivalence $\Rightarrow$ St. $-$ 1 is true.

<strong>Statement-II:</strong> $S = \left\lbrace (x, y) \in X : (x, y)\,R\,(a, b) \right\rbrace$

$\Rightarrow y = b$ which is line parallel to y-axis not parallel to $y = x$. So, statement-II is false.


---

## Q20 · Limits and Derivatives · OK · PDF page 12

$\lim_{x \to \infty} \frac{(2x^2 - 3x + 5)(3x - 1)^{x/2}}{(3x^2 + 5x + 4)\sqrt{(3x + 2)^x}}$ is equal to :

- **(A)** $\frac{2}{\sqrt{3e}}$
- **(B)** $\frac{2e}{\sqrt{3}}$
- **(C)** $\frac{2e}{3}$
- **(D)** $\frac{2}{3\sqrt{e}}$ ✅

**Answer:** D

**Solution:**

$\lim_{x \to \infty} \frac{2}{3} \times \left\lbrace \frac{3x - 1}{3x + 2} \right\rbrace^{x/2}$

$\lim_{x \to \infty} \frac{2}{3} e^{\left\lbrace \frac{3x - 1}{3x + 2} - 1 \right\rbrace \cdot \frac{x}{2}}$

$\lim_{x \to \infty} \frac{2}{3} e^{-\frac{3x}{2(3x + 2)}} = \frac{2}{3} \cdot e^{-\frac{3}{2 \times 3}}$

$= \frac{2}{3} \times \frac{1}{\sqrt{e}}$.


---

## Q21 · Permutations and Combinations · OK · PDF page 12

The number of ways, 5 boys and 4 girls can sit in a row so that either all the boys sit together or no two boys sit together, is \_\_\_\_\_\_


**Answer:** 17280 (± 0)

**Solution:**

All boys sit together + no two boys sit together

$= 5! \times 5! + 4!\,{}^5C_5 \cdot 5!$

$= 5!(5! + 4!) = 5!\,4!(5 + 1)$

$= 6!\,4! = 17280$.


---

## Q22 · Statistics · OK · PDF page 12

The variance of the numbers 8, 21, 34, 47, ......, 320 is \_\_\_\_\_\_


**Answer:** 8788 (± 0)

**Solution:**

$8, 8 + 13, 8 + 2 \times 13, \ldots, 8 + 24 \times 13$

$\sigma^2$ of $1, 2, 3, \ldots, n$ is $\frac{n^2 - 1}{12}$

$\sigma^2$ of $1, 2, 3, \ldots, 25$ is 52

$\sigma^2$ of $0, 1, 2, \ldots, 24$ is 52

$\sigma^2$ of $0, 1 \times 13, 2 \times 13, \ldots, 24 \times 13$ is $13^2 \times 52$

$\sigma^2$ of $8, 8 + 13, 8 + 2 \times 13, \ldots, 8 + 24 \times 13$ is $169 \times 52 = 8788$.


---

## Q23 · Conic Sections · OK · PDF page 13

The focus of the parabola $y^2 = 4x + 16$ is the centre of the circle C of radius 5. If the values of $\lambda$, for which C passes through the point of intersection of the lines $3x - y = 0$ and $x + \lambda y = 4$, are $\lambda_1$ and $\lambda_2$, $\lambda_1 \lt \lambda_2$, then $12\lambda_1 + 29\lambda_2$ is equal to \_\_\_\_\_\_


**Answer:** 15 (± 0)

**Solution:**

$y^2 = 4(x + 4) \Rightarrow$ focus $S(-3, 0)$

$3x - y = 0$ & $x + \lambda y = 4$

$\Rightarrow x + 3\lambda x = 4$

$\Rightarrow P\left(\frac{4}{3\lambda + 1}, \frac{12}{3\lambda + 1}\right)$

Now, $SP = 5 \Rightarrow \left\lbrace \frac{4}{3\lambda + 1} + 3 \right\rbrace^2 + \left(\frac{12}{3\lambda + 1}\right)^2 = 25 \Rightarrow \lambda = 1, -\frac{7}{6}$

So $\lambda_1 = -\frac{7}{6}$, $\lambda_2 = 1$

$\Rightarrow 12\lambda_1 + 29\lambda_2 = -14 + 29 = 15$.


---

## Q24 · Complex Numbers and Quadratic Equations · OK · PDF page 13

Let $\alpha, \beta$ be the roots of the equation $x^2 - ax - b = 0$ with $\text{Im}(\alpha) \lt \text{Im}(\beta)$. Let $P_n = \alpha^n - \beta^n$. If $P_3 = -5\sqrt{7}\,i$, $P_4 = -3\sqrt{7}\,i$, $P_5 = 11\sqrt{7}\,i$ and $P_6 = 45\sqrt{7}\,i$, then $|\alpha^4 + \beta^4|$ is equal to \_\_\_\_\_\_


**Answer:** 31 (± 0)

**Solution:**

$P_{n+2} = aP_{n+1} + bP_n$

$n = 3 \Rightarrow P_5 = aP_4 + bP_3 \Rightarrow 11 = -3a - 5b$

$n = 4 \Rightarrow P_6 = aP_5 + bP_4 \Rightarrow 45 = 11a - 3b$

$\Rightarrow a = 3$, $b = -4$

Now $x^2 - 3x + 4 = 0$

So $\alpha^2 + \beta^2 = 9 - 8 = 1$

$|\alpha^4 + \beta^4| = |(\alpha^2 + \beta^2)^2 - 2\alpha^2\beta^2| = |1 - 2 \times 16| = 31$.


---

## Q25 · Sequences and Series · OK · PDF page 13

The roots of the quadratic equation $3x^2 - px + q = 0$ are $10^{th}$ and $11^{th}$ terms of an arithmetic progression with common difference $\frac{3}{2}$. If the sum of the first 11 terms of this arithmetic progression is 88, then $q - 2p$ is equal to \_\_\_\_\_\_


**Answer:** 474 (± 0)

**Solution:**

$(a + 9d) + (a + 10d) = p/3$ .......(1)

$(a + 9d)(a + 10d) = q/3$ .......(2)

$S_{11} = \frac{11}{2}[2a + 10d] = 88$ .......(3)

$\Rightarrow a + 5d = 8 \Rightarrow a = 8 - \frac{15}{2} = \frac{1}{2}$

Now (1) $\Rightarrow p = 3\left\lbrace 2a + 19d \right\rbrace = 3\left(1 + \frac{19 \times 3}{2}\right) = 3\left(\frac{59}{2}\right)$

(2) $\Rightarrow q = 3\left(\frac{1}{2} + \frac{27}{2}\right)\left(\frac{1}{2} + \frac{30}{2}\right) = 3 \times 14 \times \frac{31}{2} = 3 \times 7 \times 31$

So $q - 2p = 3 \times 7 \times 31 - 3 \times 59 = 3(217 - 59) = 3 \times 158 = 474$.
