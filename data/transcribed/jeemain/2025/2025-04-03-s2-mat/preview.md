# 3 Apr 2025 Shift 2 · Maths

25 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-04-03-s2/resonance_Mathematics-v1.pdf`


---

## Q1 · Differential Equations · OK · PDF page 2

Let $y = f(x)$ be the solution of the differential equation $\frac{dy}{dx} + 3(\tan^2 x)y + 3y = \sec^2 x$, $y(0) = \frac{1}{3} + e^3$. Then $y\left(\frac{\pi}{4}\right)$ is equal to

- **(A)** $\frac{2}{3} + e^3$
- **(B)** $\frac{4}{3} + e^3$
- **(C)** $\frac{4}{3}$ ✅
- **(D)** $\frac{2}{3}$

**Answer:** C

**Solution:**

$\frac{dy}{dx} + (3\sec^2 x)y = \sec^2 x$

I.F. $= e^{3\int \sec^2 x\,dx} = e^{3\tan x}$

$y \cdot e^{3\tan x} = \int e^{3\tan x} \sec^2 x\,dx + C$

$y e^{3\tan x} = \frac{e^{3\tan x}}{3} + C$

$x = 0$ and $y = e^3 + \frac{1}{3}$: $e^3 + \frac{1}{3} = \frac{1}{3} + C \Rightarrow C = e^3$

$y e^{3\tan x} = \frac{e^{3\tan x}}{3} + e^3$

$x = \frac{\pi}{4}$: $y e^3 = \frac{e^3}{3} + e^3 \Rightarrow y = \frac{4}{3}$


---

## Q2 · Relations and Functions · OK · PDF page 2

If f be a function such that $f(x) + 3f\left(\frac{24}{x}\right) = 4x$, $x \neq 0$, then $f(3) + f(8)$ is equal to

- **(A)** 13
- **(B)** 10
- **(C)** 12
- **(D)** 11 ✅

**Answer:** D

**Solution:**

Put $x = 3$: $f(3) + 3f(8) = 12$ ...(1)

Put $x = 8$: $f(8) + 3f(3) = 32$ ...(2)

(1) + (2): $4(f(3) + f(8)) = 44$

$f(3) + f(8) = 11$


---

## Q3 · Sequences and Series · OK · PDF page 2

The sum $1 + \frac{1+3}{2!} + \frac{1+3+5}{3!} + \frac{1+3+5+7}{4!} + \ldots$ up to $\infty$ terms, is equal to

- **(A)** 4e
- **(B)** 3e
- **(C)** 6e
- **(D)** 2e ✅

**Answer:** D

**Solution:**

$S = 1 + \frac{2^2}{2!} + \frac{3^2}{3!} + \frac{4^2}{4!} + \ldots$

$= \sum_{r=1}^{\infty} \frac{r^2}{r!} = \sum_{r=1}^{\infty} \frac{(r-1)+1}{(r-1)!}$

$= \sum_{r=2}^{\infty} \frac{1}{(r-2)!} + \sum_{r=1}^{\infty} \frac{1}{(r-1)!} = e + e = 2e$


---

## Q4 · Complex Numbers and Quadratic Equations · OK · PDF page 3

If $Z_1, Z_2$ & $Z_3 \in \mathbb{C}$ are the vertices of equilateral triangle, whose centroid is $Z_0$ then $\sum_{k=1}^{3} (Z_k - Z_0)^2$ is equal to

- **(A)** 0 ✅
- **(B)** $-i$
- **(C)** $i$
- **(D)** 1

**Answer:** A

**Solution:**

$(Z_1 - Z_0)^2 + (Z_2 - Z_0)^2 + (Z_3 - Z_0)^2 = \sum Z_1^2 - 2Z_0 \sum Z_1 + 3Z_0^2$

$Z_1 + Z_2 + Z_3 = 3Z_0$ & $\sum Z_1^2 - \sum Z_1 Z_2 = 0$ (equilateral triangle)

$\sum Z_1^2 + 2\sum Z_1 Z_2 = 9Z_0^2 \Rightarrow \sum Z_1^2 = 3Z_0^2$

now $(Z_1 - Z_0)^2 + (Z_2 - Z_0)^2 + (Z_3 - Z_0)^2 = 3Z_0^2 - 2Z_0(3Z_0) + 3Z_0^2 = 0$


---

## Q5 · Three Dimensional Geometry · OK · PDF page 3

The distance of the point (7, 10, 11) from the line $\frac{x-4}{1} = \frac{y-4}{0} = \frac{z-2}{3}$ along the line $\frac{x-9}{2} = \frac{y-13}{3} = \frac{z-17}{6}$ is

- **(A)** 14 ✅
- **(B)** 18
- **(C)** 12
- **(D)** 16

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-04-03-s2-mat-q5/1.png" alt="Point P(7, 10, 11) joined to point Q on line L1, parallel to L2">

$L_1 : \frac{x-4}{1} = \frac{y-4}{0} = \frac{z-2}{3}$, $L_2 : \frac{x-9}{2} = \frac{y-13}{3} = \frac{z-17}{6}$

$\because$ (7, 10, 11) is lying on $L_2$, $\therefore$ required distance = PQ

$\because$ Q lies on $L_1$: $Q(4 + \lambda, 4, 3\lambda + 2)$, and Q lies on $L_2$:

$\frac{4 + \lambda - 9}{2} = \frac{4 - 13}{3} = \frac{3\lambda + 2 - 17}{6}$

$\frac{\lambda - 5}{2} = -3 = \frac{3\lambda - 15}{6} \Rightarrow \lambda = -1$

$\therefore Q(3, 4, -1)$

$\therefore PQ = \sqrt{16 + 36 + 144} = \sqrt{196} = 14$


---

## Q6 · Conic Sections · OK · PDF page 4

The shortest distance between the curves $y^2 = 8x$ & $x^2 + y^2 + 12y + 35 = 0$ is

- **(A)** $3\sqrt{2} - 1$
- **(B)** $2\sqrt{2} - 1$ ✅
- **(C)** $\sqrt{2}$
- **(D)** $2\sqrt{3} - 1$

**Answer:** B

**Solution:**

Let point $P(2t^2, 4t)$ lies on parabola

<img src="images/jeemain-2025-04-03-s2-mat-q6/1.png" alt="Parabola y^2 = 8x and circle centred at (0, -6)">

normal at P is $y - 4t = -\frac{4t}{4}(x - 2t^2)$

it passes through centre of circle $(0, -6)$

$-6 - 4t = -t(-2t^2) \Rightarrow 2t^3 + 4t + 6 = 0$

$t = -1$ is one of root: $(t + 1)(2t^2 - 2t + 6) = 0 \Rightarrow t = -1$

Point $P(2, -4)$, hence

min. distance $= \sqrt{4 + 4} - 1 = 2\sqrt{2} - 1$


---

## Q7 · Conic Sections · OK · PDF page 4

If the four distinct points (4, 6), ($-1$, 5), (0, 0) and (k, 3k) lie on a circle of radius r, then $10k + r^2$ is equal to

- **(A)** 35 ✅
- **(B)** 32
- **(C)** 34
- **(D)** 33

**Answer:** A

**Solution:**

$x^2 + y^2 + 2gx + 2fy = 0$

$16 + 36 + 8g + 12f = 0 \Rightarrow 2g + 3f + 13 = 0$ ...(1)

$1 + 25 - 2g + 10f = 0 \Rightarrow 2g - 10f - 26 = 0$ ...(2)

From (1) $-$ (2): $13f + 39 = 0 \Rightarrow f = -3$

Also $2g - 9 + 13 = 0 \Rightarrow g = -2$

So circle $\Rightarrow x^2 + y^2 - 4x - 6y = 0 \Rightarrow k^2 + 9k^2 - 4k - 18k = 0$

$10k = 22$

So $10k + r^2 = 22 + 9 + 4 = 35$


---

## Q8 · Three Dimensional Geometry · OK · PDF page 5

Each of the angle $\beta$ and $\gamma$ that a given line makes with the positive y- and z-axes, respectively, is half of the angle that this line makes with the positive x-axes. Then the sum of all positive values of the angle $\beta$ is

- **(A)** $\frac{3\pi}{2}$
- **(B)** $\pi$
- **(C)** $\frac{\pi}{2}$
- **(D)** $\frac{3\pi}{4}$ ✅

**Answer:** D

**Solution:**

$\beta = \frac{\alpha}{2}$ & $\gamma = \frac{\alpha}{2}$

$\Rightarrow \cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$

$\Rightarrow \cos^2\alpha + 2\cos^2\frac{\alpha}{2} = 1 \Rightarrow \cos\alpha(\cos\alpha + 1) = 0$

$\Rightarrow \cos\alpha = 0, -1 \Rightarrow \alpha = \frac{\pi}{2}, \pi$

so $\beta = \frac{\pi}{4}, \frac{\pi}{2}$

$\sum \beta = \frac{3\pi}{4}$


---

## Q9 · Application of Integrals · OK · PDF page 5

The area of the region $\left\lbrace (x, y) : |x - y| \le y \le 4\sqrt{x} \right\rbrace$ is

- **(A)** $\frac{2048}{3}$
- **(B)** $\frac{1024}{3}$ ✅
- **(C)** 512
- **(D)** $\frac{512}{3}$

**Answer:** B

**Solution:**

<strong>Case I:</strong> When $x \ge y$, then $x - y \le y$ & $y \le 4\sqrt{x}$ $\Rightarrow x \le 2y$

<strong>Case II:</strong> When $x \le y$: $-x + y \le y \Rightarrow x \ge 0$

So common region is

<img src="images/jeemain-2025-04-03-s2-mat-q9/1.png" alt="Region between y = 4 sqrt(x) and 2y = x from the origin to (64, 32)">

Required area $= \int_0^{64} 4\sqrt{x}\,dx - \frac{1}{2}(64)(32)$

$= \left(\frac{2 \times 4}{3} x^{3/2}\right)_0^{64} - 1024$

$= \frac{1024}{3}$


---

## Q10 · Application of Derivatives · OK · PDF page 6

Let $f : \mathbb{R} \to \mathbb{R}$ be a function defined by $f(x) = \left| |x + 2| - 2|x| \right|$. If m is the number of points of local minima and n is the number of points of local maxima of f, then $(m + n)$ is

- **(A)** 4
- **(B)** 2
- **(C)** 3 ✅
- **(D)** 5

**Answer:** C

> ⚠️ Solution corrected: second branch of f was printed as |x+2|+2|x| and the graph had wrong axis labels; written as text.

**Solution:**

$f(x) = \left| |x + 2| - 2|x| \right|$

$|x + 2| - 2|x| \ge 0 \Rightarrow |x + 2| \ge 2|x| \Rightarrow (x + 2)^2 \ge 4x^2$

$\Rightarrow 3x^2 - 4x - 4 \le 0 \Rightarrow (x - 2)(3x + 2) \le 0 \Rightarrow x \in \left[-\frac{2}{3}, 2\right]$

$\therefore f(x) = \begin{cases} |x + 2| - 2|x|, & x \in \left[-\frac{2}{3}, 2\right] \\ 2|x| - |x + 2|, & x \in \left(-\infty, -\frac{2}{3}\right) \cup (2, \infty) \end{cases}$

$= \begin{cases} -x + 2, & 0 \le x \le 2 \\ 3x + 2, & -\frac{2}{3} \le x \lt 0 \\ -3x - 2, & -2 \le x \lt -\frac{2}{3} \\ -x + 2, & x \lt -2 \\ x - 2, & x \ge 2 \end{cases}$

So f decreases on $\left(-\infty, -\frac{2}{3}\right)$, increases on $\left(-\frac{2}{3}, 0\right)$, decreases on $(0, 2)$ and increases on $(2, \infty)$.

Local minima at $x = -\frac{2}{3}, 2$ and local maximum at $x = 0$.

$\therefore m = 2, n = 1 \Rightarrow m + n = 3$


---

## Q11 · Relations and Functions · OK · PDF page 6

If the domain of the function $f(x) = \log_7(1 - \log_4(x^2 - 9x + 18))$ is $(\alpha, \beta) \cup (\gamma, \delta)$, then $\alpha + \beta + \gamma + \delta$ is equal to

- **(A)** 15
- **(B)** 17
- **(C)** 16
- **(D)** 18 ✅

**Answer:** D

**Solution:**

$1 - \log_4(x^2 - 9x + 18) \gt 0$

$\Rightarrow \log_4(x^2 - 9x + 18) \lt 1$

$\Rightarrow 0 \lt x^2 - 9x + 18 \lt 4$

$x^2 - 9x + 18 \gt 0$ & $x^2 - 9x + 18 \lt 4$

$(x - 3)(x - 6) \gt 0$ & $x^2 - 9x + 14 \lt 0 \Rightarrow (x - 2)(x - 7) \lt 0$

$(\alpha, \beta) \cup (\gamma, \delta) = (2, 3) \cup (6, 7)$

So $\alpha + \beta + \gamma + \delta = 5 + 13 = 18$


---

## Q12 · Straight Lines · OK · PDF page 7

Consider the line $x(3\lambda + 1) + y(7\lambda + 2) = 17\lambda + 5$, $\lambda$ being a parameter, all passing through a point P. One of these lines (say L) is farthest from the origin. If the distance of L from the point (3, 6) is d, then the value of $d^2$ is

- **(A)** 15
- **(B)** 10
- **(C)** 20 ✅
- **(D)** 30

**Answer:** C

**Solution:**

$(x + 2y - 5) + \lambda(3x + 7y - 17) = 0$

$\Rightarrow P(1, 2)$, $Q(3, 6)$

$d^2 = PQ^2 = 4 + 16 = 20$


---

## Q13 · Integrals · OK · PDF page 7

The integral $\int_0^{\pi} \frac{8x}{4\cos^2 x + \sin^2 x}\,dx$ is equal to

- **(A)** $2\pi^2$ ✅
- **(B)** $\pi^2$
- **(C)** $\frac{3\pi^2}{2}$
- **(D)** $4\pi^2$

**Answer:** A

**Solution:**

$I = \int_0^{\pi} \frac{8x}{4\cos^2 x + \sin^2 x}\,dx$ ...(1)

$I = \int_0^{\pi} \frac{8(\pi - x)}{4\cos^2 x + \sin^2 x}\,dx$ ...(2)

(1) + (2): $2I = \int_0^{\pi} \frac{8\pi}{4\cos^2 x + \sin^2 x}\,dx$

$I = 4\pi \int_0^{\pi} \frac{1}{1 + 3\cos^2 x}\,dx = 8\pi \int_0^{\pi/2} \frac{1}{1 + 3\cos^2 x}\,dx$

$I = 8\pi \int_0^{\pi/2} \frac{\sec^2 x}{\sec^2 x + 3}\,dx = 8\pi \int_0^{\pi/2} \frac{\sec^2 x}{4 + \tan^2 x}\,dx$

Put $\tan x = t$, $\sec^2 x\,dx = dt$

$I = 8\pi \int_0^{\infty} \frac{dt}{t^2 + 2^2} = 4\pi \left(\tan^{-1}\frac{t}{2}\right)_0^{\infty} = 4\pi \times \frac{\pi}{2} = 2\pi^2$


---

## Q14 · Complex Numbers and Quadratic Equations · OK · PDF page 8

Let the equation $x(x + 2)(12 - k) = 2$ have equal roots. Then the distance of the point $\left(k, \frac{k}{2}\right)$ from the line $3x + 4y + 5 = 0$ is

- **(A)** $15\sqrt{5}$
- **(B)** $5\sqrt{3}$
- **(C)** 12
- **(D)** 15 ✅

**Answer:** D

**Solution:**

$(x^2 + 2x)(12 - k) = 2$. Let $12 - k = t$

$tx^2 + 2tx - 2 = 0$

$D = 0 \Rightarrow 4t^2 + 8t = 0$

$\Rightarrow t = 0, -2 \Rightarrow 12 - k = 0, -2$

$\Rightarrow k = 12$ or $k = 14$; $k = 12$ gives no quadratic, so $k = 14$

So $P\left(k, \frac{k}{2}\right) = (14, 7)$

Distance $= \frac{|42 + 28 + 5|}{5} = 15$


---

## Q15 · Permutations and Combinations · OK · PDF page 8

Line $L_1$ of slope 2 and line $L_2$ of slope $\frac{1}{2}$ intersect at the origin O. In the first quadrant, $P_1, P_2, \ldots, P_{12}$ are 12 points on line $L_1$ and $Q_1, Q_2, \ldots, Q_9$ are 9 points on line $L_2$. Then the total number of triangles, that can be formed having vertices at three of the 22 points $O, P_1, P_2, \ldots, P_{12}, Q_1, Q_2, \ldots, Q_9$ is:

- **(A)** 1026
- **(B)** 1080
- **(C)** 1134 ✅
- **(D)** 1188

**Answer:** C

**Solution:**

Total no. of triangles

$= {}^9C_1 \cdot {}^{12}C_2 + {}^9C_2 \cdot {}^{12}C_1 + {}^9C_1 \cdot {}^{12}C_1 \cdot {}^1C_1$

$= 594 + 432 + 108 = 1134$


---

## Q16 · Relations and Functions · OK · PDF page 8

Let $A = \left\lbrace -2, -1, 0, 1, 2, 3 \right\rbrace$. Let R be a relation on A defined by x R y if and only if $y = \max\left\lbrace x, 1 \right\rbrace$. Let $\ell$ be the number of elements in R. Let m and n be the minimum number of elements required to be added in R to make it reflexive and symmetric relations, respectively. Then $\ell + m + n$ is equal to

- **(A)** 13
- **(B)** 11
- **(C)** 14
- **(D)** 12 ✅

**Answer:** D

**Solution:**

$A = \left\lbrace -2, -1, 0, 1, 2, 3 \right\rbrace$

$R = \left\lbrace (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 2), (3, 3) \right\rbrace$

$\ell = 6$, $m = 3$, $n = 3$

$\ell + m + n = 6 + 3 + 3 = 12$


---

## Q17 · Trigonometric Functions · OK · PDF page 8

The number of solutions of the equation $(4 - \sqrt{3})\sin x - 2\sqrt{3}\cos^2 x = -\frac{4}{1 + \sqrt{3}}$, $x \in \left[-2\pi, \frac{5\pi}{2}\right]$ is

- **(A)** 6
- **(B)** 4
- **(C)** 3
- **(D)** 5 ✅

**Answer:** D

**Solution:**

$(4 - \sqrt{3})\sin x - 2\sqrt{3}(1 - \sin^2 x) = 2(1 - \sqrt{3})$

$\Rightarrow (2\sin x - 1)(\sqrt{3}\sin x + 2) = 0$

$\Rightarrow \sin x = \frac{1}{2}$

<img src="images/jeemain-2025-04-03-s2-mat-q17/1.png" alt="Graph of sin x on [-2 pi, 5 pi/2] cut by y = 1/2 at five points">

So number of solutions = 5


---

## Q18 · Conic Sections · OK · PDF page 9

Let C be the circle of minimum area enclosing the ellipse $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ with eccentricity $\frac{1}{2}$ and foci $(\pm 2, 0)$. Let PQR be a variable triangle, whose vertex P is on the circle C and the side QR of length 2a is parallel to the major axis of E and contains the point of intersection of E with the negative y-axis. Then the maximum area of triangle PQR is:

- **(A)** $8(2 + \sqrt{3})$ ✅
- **(B)** $6(3 + \sqrt{2})$
- **(C)** $6(2 + \sqrt{3})$
- **(D)** $8(3 + \sqrt{2})$

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-04-03-s2-mat-q18/1.png" alt="Ellipse inside circle C with triangle PQR, QR below the ellipse">

$ae = 2, e = \frac{1}{2} \Rightarrow a = 4, b^2 = 12$

Area $= \frac{1}{2} \times 2a \times (a\sin\theta + b)$

$A_{\max} = a(a + b) = 4(4 + 2\sqrt{3}) = 8(2 + \sqrt{3})$


---

## Q19 · Statistics · OK · PDF page 9

Let the mean and variance of five observations $x_1 = 1$, $x_2 = 3$, $x_3 = a$, $x_4 = 7$ and $x_5 = b$, $a \gt b$, be 5 and 10 respectively. Then the variance of the observation $n + x_n$, n = 1, 2, ..., 5 is

- **(A)** 16.4
- **(B)** 16 ✅
- **(C)** 17
- **(D)** 17.4

**Answer:** B

**Solution:**

$\bar{x} = \frac{\sum x_i}{n} = \frac{1 + 3 + a + 7 + b}{5} = 5 \Rightarrow a + b = 14$

$\sigma^2 = \frac{1^2 + 3^2 + a^2 + 7^2 + b^2}{5} - 25 = 10 \Rightarrow a^2 + b^2 = 116$

$\Rightarrow a = 10, b = 4$

$n + x_n$ : 2, 5, 13, 11, 9

$\sigma^2 = \frac{2^2 + 5^2 + 13^2 + 11^2 + 9^2}{5} - 8^2 = 16$


---

## Q20 · Probability · OK · PDF page 9

If the probability that the random variable X takes the value x is given by $P(X = x) = k(x + 1)3^{-x}$, x = 0, 1, 2, 3, ..., where k is a constant, then $P(X \ge 3)$ is equal to

- **(A)** $\frac{1}{9}$ ✅
- **(B)** $\frac{8}{27}$
- **(C)** $\frac{4}{9}$
- **(D)** $\frac{7}{27}$

**Answer:** A

**Solution:**

$\sum P(x) = 1 \Rightarrow 1 = k + k \cdot \frac{2}{3} + k \cdot \frac{3}{3^2} + k \cdot \frac{4}{3^3} + \ldots$

$\Rightarrow \frac{1}{k} = 1 + \frac{2}{3} + \frac{3}{3^2} + \frac{4}{3^3} + \ldots \infty$ ...(1)

$\Rightarrow \frac{1}{3k} = \frac{1}{3} + \frac{2}{3^2} + \frac{3}{3^3} + \ldots \infty$ ...(2)

(1) $-$ (2): $\frac{2}{3k} = 1 + \frac{1}{3} + \frac{1}{3^2} + \ldots = \frac{1}{1 - 1/3} = \frac{3}{2} \Rightarrow k = \frac{4}{9}$

$P(X \ge 3) = 1 - \left\lbrace P(X = 0) + P(X = 1) + P(X = 2) \right\rbrace$

$= 1 - k\left(1 + \frac{2}{3} + \frac{1}{3}\right) = 1 - \frac{4}{9} \times \frac{6}{3} = 1 - \frac{8}{9} = \frac{1}{9}$


---

## Q21 · Limits and Derivatives · OK · PDF page 10

If $\lim_{x \to 0} \left(\frac{\tan x}{x}\right)^{1/x^2} = p$, then $96 \log_e p$ is equal to


**Answer:** 32 (± 0)

**Solution:**

$p = e^{\lim_{x \to 0} \left(\frac{\tan x}{x} - 1\right)\frac{1}{x^2}} = e^{\lim_{x \to 0} \frac{x + \frac{x^3}{3} + \frac{2}{15}x^5 - x}{x^3}} = e^{1/3}$

$96 \ln e^{1/3} = 96 \times \frac{1}{3} = 32$


---

## Q22 · Binomial Theorem · OK · PDF page 10

Let $(1 + x + x^2)^{10} = a_0 + a_1 x + a_2 x^2 + \ldots + a_{20} x^{20}$. If $(a_1 + a_3 + a_5 + \ldots + a_{19}) - 11a_2 = 121k$ then k is equal to


**Answer:** 239 (± 0)

**Solution:**

$x = 1$: $a_0 + a_1 + a_2 + \ldots + a_{19} + a_{20} = 3^{10}$

$x = -1$: $a_0 - a_1 + a_2 - \ldots - a_{19} + a_{20} = 1$

$\Rightarrow 2(a_1 + a_3 + \ldots + a_{19}) = 3^{10} - 1$

diff. $10(1 + x + x^2)^9(1 + 2x) = a_1 + 2a_2 x + 3a_3 x^2 + \ldots$

diff. $90(1 + x + x^2)^8(1 + 2x)^2 + 10(1 + x + x^2)^9 \cdot 2 = 2a_2 + 6a_3 x + \ldots$

Put $x = 0 \Rightarrow 90 + 20 = 2a_2 \Rightarrow a_2 = 55$

So, $a_1 + a_3 + \ldots + a_{19} - 11a_2 = \frac{3^{10} - 1}{2} - 11 \times 55 = 121k$

$k = 239$


---

## Q23 · Conic Sections · OK · PDF page 10

If the equation of the hyperbola with foci (4, 2) and (8, 2) is $3x^2 - y^2 - \alpha x + \beta y + \gamma = 0$, then $\alpha + \beta + \gamma$ is equal to


**Answer:** 141 (± 0)

**Solution:**

Centre (6, 2), diff $6x - \alpha = 0 \Rightarrow \alpha = 36$

& $-2y + \beta = 0 \Rightarrow \beta = 4$

$2ae = 4 \Rightarrow ae = 2$

$3x^2 - 36x - y^2 + 4y + \gamma = 0$

$3\left\lbrace (x - 6)^2 - 36 \right\rbrace - \left\lbrace (y - 2)^2 - 4 \right\rbrace = -\gamma$

$3(x - 6)^2 - (y - 2)^2 = 36 \times 3 - 4 - \gamma$

$b^2 = a^2(e^2 - 1) \Rightarrow a^2 + b^2 = 4$

$\frac{36 \times 3 - 4 - \gamma}{3} + 36 \times 3 - 4 - \gamma = 4$

$\Rightarrow \gamma = 101$

So $\alpha + \beta + \gamma = 36 + 4 + 101 = 141$


---

## Q24 · Vector Algebra · OK · PDF page 10

Let $\vec{a} = \hat{i} + 2\hat{j} + \hat{k}$, $\vec{b} = 3\hat{i} - 3\hat{j} + 3\hat{k}$, $\vec{c} = 2\hat{i} - \hat{j} + 2\hat{k}$ and $\vec{d}$ be a vector such that $\vec{b} \times \vec{d} = \vec{c} \times \vec{d}$ and $\vec{a} \cdot \vec{d} = 4$. Then $|\vec{a} \times \vec{d}|^2$ is equal to


**Answer:** 128 (± 0)

**Solution:**

$(\vec{b} - \vec{c}) \times \vec{d} = 0$

$\vec{b} - \vec{c} = \lambda \vec{d}$

Now taking dot with $\vec{a}$

$\vec{a} \cdot \vec{b} - \vec{a} \cdot \vec{c} = \lambda \vec{a} \cdot \vec{d}$

$\Rightarrow 0 - 2 = 4\lambda \Rightarrow \lambda = -\frac{1}{2}$

$\vec{b} = \vec{c} + \lambda \vec{d}$

$\vec{d} = 2(\vec{c} - \vec{b}) = 2(-\hat{i} + 2\hat{j} - \hat{k})$

$\Rightarrow |\vec{d}|^2 = 4 \times 6$

$\Rightarrow |\vec{a}|^2 = 6$

$|\vec{a} \times \vec{d}|^2 = |\vec{a}|^2 |\vec{d}|^2 - (\vec{a} \cdot \vec{d})^2$

$= 4 \times 6 \times 6 - 16 = 16(9 - 1) = 16 \times 8 = 128$


---

## Q25 · Matrices · NEEDS_REVIEW · PDF page 11

Let I be the identity matrix of order $3 \times 3$ and for the matrix $A = \begin{bmatrix} \lambda & 2 & 3 \\ 4 & 5 & 6 \\ 7 & -1 & 2 \end{bmatrix}$, $|A| = -1$. Let B be the inverse of the matrix $\mathrm{adj}(A\,\mathrm{adj}(A^2))$. Then $|\lambda B + I|$ is equal to


**Answer:** 38 (± 0)

> ⚠️ Own working: lambda = 3, B = -A^{-1}, |3B + I| = |A^{-1}| |A - 3I| = (-1)(38) = -38, which differs from NTA's 38.

**Solution:**

$|A| = \begin{vmatrix} \lambda & 2 & 3 \\ 4 & 5 & 6 \\ 7 & -1 & 2 \end{vmatrix} = \lambda(10 + 6) - 2(8 - 42) + 3(-4 - 35) = -1$

$\Rightarrow 16\lambda + 68 - 117 = -1 \Rightarrow 16\lambda = 48 \Rightarrow \lambda = 3$

$B^{-1} = \mathrm{adj}(A\,\mathrm{adj}A^2)$

Let $M = A\,\mathrm{adj}A^2 \Rightarrow AM = A^2\,\mathrm{adj}A^2 = |A^2| I = I$

$\Rightarrow AM = I \Rightarrow M = A^{-1}$

$B^{-1} = \mathrm{adj}(A^{-1})$

$A^{-1} B^{-1} = A^{-1}\,\mathrm{adj}A^{-1} = |A^{-1}| I = -I$

$(BA)^{-1} = -I \Rightarrow BA = -I \Rightarrow B = -A^{-1}$

$|\lambda B + I| = |3(-A^{-1}) + I| = |-3A^{-1} + A^{-1}A|$

$= |A^{-1}(A - 3I)| = |A^{-1}|\,|A - 3I| = -|A - 3I|$

$= -\begin{vmatrix} 0 & 2 & 3 \\ 4 & 2 & 6 \\ 7 & -1 & -1 \end{vmatrix} = -\left\lbrace -2(-4 - 42) + 3(-4 - 14) \right\rbrace$

$= -\left\lbrace 92 - 54 \right\rbrace = -38$
