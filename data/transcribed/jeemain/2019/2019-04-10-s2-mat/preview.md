# 10 Apr 2019 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-10-s2/careerpoint_que_1733380860.pdf`


---

## Q1 · Limits and Derivatives · OK · PDF page 23

If $\displaystyle\lim_{x \to 1} \frac{x^2 - ax + b}{x - 1} = 5$, then $a + b$ is equal to :

- **(A)** 1
- **(B)** -4
- **(C)** -7 ✅
- **(D)** 5

**Answer:** C

**Solution:**

$\displaystyle\lim_{x \to 1} \frac{x^2 - ax + b}{x - 1} = 5$

$(1)^2 - a(1) + b = 0$

$1 - a + b = 0$

$a - b = 1 \quad \ldots(1)$

Now, L'hospital rule

$2x - a = 5$

$2 - a = 5$ ($\because x = 1$)

$a = -3 \quad \ldots(2)$

Put in (1)

$\therefore b = -4$

$a + b = -7$


---

## Q2 · Conic Sections · OK · PDF page 23

The locus of the centres of the circles, which touch the circle, $x^2 + y^2 = 1$ externally, also touch the y-axis and lie in the first quadrant, is

- **(A)** $x = \sqrt{1 + 2y},\ y \ge 0$
- **(B)** $y = \sqrt{1 + 2x},\ x \ge 0$ ✅
- **(C)** $y = \sqrt{1 + 4x},\ x \ge 0$
- **(D)** $x = \sqrt{1 + 4y},\ y \ge 0$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-10-s2-mat-q2/1.png" alt="unit circle centred at the origin (0, 0) and a dashed circle with centre (h, k) in the first quadrant touching the y-axis and touching the unit circle externally; the distance from the centre to the y-axis is |h| and the distance from the origin to the centre is 1 + |h|">

$\sqrt{h^2 + k^2} = 1 + |h|$

$h^2 + k^2 = 1 + h^2 + 2|h|$

$k^2 = 1 + 2|h|$

$y^2 = 1 + 2x$


---

## Q3 · Complex Numbers and Quadratic Equations · OK · PDF page 24

The number of real roots of the equation $5 + |2^x - 1| = 2^x(2^x - 2)$ is

- **(A)** 2
- **(B)** 1 ✅
- **(C)** 3
- **(D)** 4

**Answer:** B

**Solution:**

Case $2^x \ge 1$:

$5 + 2^x - 1 = 2^x(2^x - 2)$

Let $2^x = t$

$5 + t - 1 = t(t - 2)$

$t = 4, -1$ (rejected)

$2^x = 4$

$x = 2$

only 1 solution

Case $2^x \lt 1$:

$5 + 1 - 2^x = 2^x(2^x - 2)$

$2^x = t$

$5 + 1 - t = t(t - 2)$

$0 = t^2 - t - 6$

$0 = (t - 3)(t - 2)$

$t = 3, -2$

$2^x = 3,\ 2^x = -2$ (rejected)


---

## Q4 · Application of Derivatives · OK · PDF page 24

A spherical iron ball of radius 10 cm is coated with a layer of ice of uniform thickness that melts at a rate of $50\ \text{cm}^3/\text{min}$. When the thickness of the ice is 5 cm, then the rate at which the thickness (in cm/min) of the ice decreases, is :

- **(A)** $\frac{5}{6\pi}$
- **(B)** $\frac{1}{9\pi}$
- **(C)** $\frac{1}{36\pi}$
- **(D)** $\frac{1}{18\pi}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-04-10-s2-mat-q4/1.png" alt="iron ball of radius 10 shown as the inner circle, surrounded by a concentric outer circle; the gap between them is the ice layer of thickness h, marked with arrows">

$V = \frac{4}{3}\pi\left((10 + h)^3 - 10^3\right)$

$\frac{dV}{dt} = 4\pi(10 + h)^2 \frac{dh}{dt}$

$-50 = 4\pi(10 + 5)^2 \frac{dh}{dt}$

$\Rightarrow \frac{dh}{dt} = \frac{-1}{18\pi}\ \frac{\text{cm}}{\text{min}}$


---

## Q5 · Sequences and Series · OK · PDF page 24

The sum $1 + \frac{1^3 + 2^3}{1 + 2} + \frac{1^3 + 2^3 + 3^3}{1 + 2 + 3} + \ldots + \frac{1^3 + 2^3 + 3^3 + \ldots + 15^3}{1 + 2 + 3 + \ldots + 15} - \frac{1}{2}(1 + 2 + 3 + \ldots + 15)$ is equal to :

- **(A)** 620 ✅
- **(B)** 1240
- **(C)** 1860
- **(D)** 660

**Answer:** A

**Solution:**

Sum $= \displaystyle\sum_{n=1}^{15} \frac{1^3 + 2^3 + \ldots + n^3}{1 + 2 + \ldots + n} - \frac{1}{2}\cdot\frac{15 \times 16}{2}$

$= \displaystyle\sum_{n=1}^{15} \frac{n(n + 1)}{2} - 60$

$= \frac{1}{2}\displaystyle\sum_{n=1}^{15} n^2 + \frac{1}{2}\sum_{n=1}^{15} n - 60$

$= \frac{1}{2} \times \frac{15 \times 16 \times 31}{6} + \frac{1}{2} \times \frac{15 \times 16}{2} - 60$

$= 620$


---

## Q6 · Three Dimensional Geometry · OK · PDF page 25

If the plane $2x - y + 2z + 3 = 0$ has the distances $\frac{1}{3}$ and $\frac{2}{3}$ units from the planes $4x - 2y + 4z + \lambda = 0$ and $2x - y + 2z + \mu = 0$, respectively, then the maximum value of $\lambda + \mu$ is equal to :

- **(A)** 13 ✅
- **(B)** 9
- **(C)** 5
- **(D)** 15

**Answer:** A

**Solution:**

Distance formula

(i) $\frac{|\lambda - 6|}{\sqrt{16 + 4 + 16}} = \left|\frac{\lambda - 6}{6}\right| = \frac{1}{3}$

$|\lambda - 6| = 2$

$\lambda = 8, 4$

(ii) $\frac{|\mu - 3|}{\sqrt{4 + 4 + 1}} = \frac{2}{3}$

$|\mu - 3| = 2$

$\mu = 5, 1$

$\therefore (\mu + \lambda)_{\max} = 13$


---

## Q7 · Continuity and Differentiability · BONUS · PDF page 25

Let $f(x) = \log_e(\sin x),\ (0 \lt x \lt \pi)$ and $g(x) = \sin^{-1}(e^{-x}),\ (x \ge 0)$. If $\alpha$ is a positive real number such that $a = (f\circ g)'(\alpha)$ and $b = (f\circ g)(\alpha)$, then :

- **(A)** $a\alpha^2 + b\alpha - a = -2\alpha^2$ ✅
- **(B)** $a\alpha^2 + b\alpha + a = 0$ ✅
- **(C)** $a\alpha^2 - b\alpha - a = 0$ ✅
- **(D)** $a\alpha^2 + b\alpha - a = 1$ ✅

**Answer:** A, B, C, D

> ⚠️ With a = -1 and b = -alpha, a alpha^2 + b alpha - a = 1 - 2 alpha^2, a alpha^2 + b alpha + a = -2 alpha^2 - 1 and a alpha^2 - b alpha - a = 1, so none of the four printed options holds for a positive alpha (option 4 needs alpha = 0). The true relation a alpha^2 - b alpha - a = 1 is not among the options as printed; a line saying so was added to the solution.

**Solution:**

$f(g(x)) = -x \Rightarrow (f(g(x)))' = -1$

$f(g(\alpha)) = -\alpha = b \Rightarrow (f(g(\alpha)))' = -1 = a$

$\therefore b = -\alpha$

$a = -1$

Now check from options

$a\alpha^2 + b\alpha - a = 1 - 2\alpha^2$, $a\alpha^2 + b\alpha + a = -2\alpha^2 - 1$ and $a\alpha^2 - b\alpha - a = 1$, so none of the options holds for $\alpha \gt 0$


---

## Q8 · Trigonometric Functions · OK · PDF page 25

The angles A, B and C of a triangle ABC are in A.P. and $a : b = 1 : \sqrt{3}$. If $c = 4$ cm, then the area (in sq. cm) of this triangle is :

- **(A)** $2\sqrt{3}$ ✅
- **(B)** $4\sqrt{3}$
- **(C)** $\frac{4}{\sqrt{3}}$
- **(D)** $\frac{2}{\sqrt{3}}$

**Answer:** A

**Solution:**

$\because 2B = A + C$

$\&\ A + B + C = \pi$

$3B = \pi$

$B = \frac{\pi}{3}$

$\therefore A + C = \frac{2\pi}{3}$

$\frac{a}{b} = \frac{1}{\sqrt{3}}$

$\frac{2R\sin A}{2R\sin B} = \frac{1}{\sqrt{3}}$

$\sin A = \frac{1}{2}$

$\therefore A = 30^\circ$

$\therefore a = 2,\ b = 2\sqrt{3},\ c = 4$

$\Delta = \frac{1}{2} \times 2\sqrt{3} \times 2 = 2\sqrt{3}$


---

## Q9 · Probability · OK · PDF page 26

Minimum number of times a fair coin must be tossed so that the probability of getting at least one head is more than 99% is :

- **(A)** 6
- **(B)** 7 ✅
- **(C)** 8
- **(D)** 5

**Answer:** B

**Solution:**

$1 - \left(\frac{1}{2}\right)^n > \frac{99}{100}$

$\left(\frac{1}{2}\right)^n \lt \frac{1}{100}$

$\Rightarrow n = 7$


---

## Q10 · Determinants · OK · PDF page 26

Let $\lambda$ be a real number for which the system of linear equations $x + y + z = 6,\ 4x + \lambda y - \lambda z = \lambda - 2,\ 3x + 2y - 4z = -5$ has infinitely many solutions. Then $\lambda$ is a root of the quadratic equation:

- **(A)** $\lambda^2 + \lambda - 6 = 0$
- **(B)** $\lambda^2 - \lambda - 6 = 0$ ✅
- **(C)** $\lambda^2 - 3\lambda - 4 = 0$
- **(D)** $\lambda^2 + 3\lambda - 4 = 0$

**Answer:** B

**Solution:**

$\Delta = 0$

$\begin{vmatrix} 1 & 1 & 1 \\ 4 & \lambda & -\lambda \\ 3 & 2 & -4 \end{vmatrix} = 0$

On solving we get $\lambda = 3$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 26

If z and w are two complex numbers such that $|zw| = 1$ and $\arg(z) - \arg(w) = \frac{\pi}{2}$, then:

- **(A)** $z\bar{w} = \frac{1 - i}{\sqrt{2}}$
- **(B)** $\bar{z}w = i$
- **(C)** $\bar{z}w = -i$ ✅
- **(D)** $z\bar{w} = \frac{-1 + i}{\sqrt{2}}$

**Answer:** C

**Solution:**

$|zw| = 1$

$|z||w| = 1$

Let $w = \frac{1}{r}e^{i\theta}$

then $z = re^{i\left(\theta + \frac{\pi}{2}\right)}$

$\bar{z}w = e^{-i\left(\theta + \frac{\pi}{2}\right)} \cdot e^{i\theta} = e^{-i(\pi/2)} = -i$

$\&\ z\bar{w} = e^{i\left(\theta + \frac{\pi}{2}\right)} \cdot e^{-i\theta} = e^{i\pi/2} = i$


---

## Q12 · Binomial Theorem · OK · PDF page 27

The smallest natural number n, such that the coefficient of x in the expansion of $\left(x^2 + \frac{1}{x^3}\right)^n$ is ${}^nC_{23}$, is:

- **(A)** 23
- **(B)** 58
- **(C)** 38 ✅
- **(D)** 35

**Answer:** C

**Solution:**

General term

$T_{r+1} = {}^nC_r\, x^{2n - 2r} \cdot x^{-3r}$

$\because 2n - 5r = 1 \Rightarrow 2n = 5r + 1$

$\therefore r = \frac{2n - 1}{5}$

$\therefore$ Coeff. of $x = {}^nC_{\left(\frac{2n - 1}{5}\right)} = {}^nC_{23}$

$\therefore \frac{2n - 1}{5} = 23$ or $n - \left(\frac{2n - 1}{5}\right) = 23$

$2n - 1 = 115$, $n = 38$

$n = 58$

$\therefore$ smallest $n = 38$


---

## Q13 · Determinants · OK · PDF page 27

The sum of the real roots of the equation $\begin{vmatrix} x & -6 & -1 \\ 2 & -3x & x - 3 \\ -3 & 2x & x + 2 \end{vmatrix} = 0$, is equal to :

- **(A)** -4
- **(B)** 0 ✅
- **(C)** 1
- **(D)** 6

**Answer:** B

**Solution:**

Expand

$x(-3x \times (x + 2) - 2x(x - 3)) + (-6)(2(x + 2) + 3(x - 3)) + (-1)(4x + 3(-3x))$

$\Rightarrow -5x^3 + 30x - 30 + 5x = 0$

$x^3 - 7x + 6 = 0$

Sum of roots $= 0$


---

## Q14 · Conic Sections · OK · PDF page 27

If $5x + 9 = 0$ is the directrix of the hyperbola $16x^2 - 9y^2 = 144$, then its corresponding focus is :

- **(A)** $\left(\frac{5}{3}, 0\right)$
- **(B)** $(5, 0)$
- **(C)** $(-5, 0)$ ✅
- **(D)** $\left(-\frac{5}{3}, 0\right)$

**Answer:** C

**Solution:**

$\frac{x^2}{9} - \frac{y^2}{16} = 1$

$a = 3$

$b = 4$

$e^2 = 1 + \frac{b^2}{a^2}$

$e^2 = 1 + \frac{16}{9}$

$e = \frac{5}{3}$

$\therefore$ focus is $(-ae, 0) = (-5, 0)$


---

## Q15 · Application of Integrals · OK · PDF page 28

The area (in sq.units) of the region bounded by the curves $y = 2^x$ and $y = |x + 1|$, in the first quadrant is :

- **(A)** $\frac{1}{2}$
- **(B)** $\frac{3}{2} - \frac{1}{\log_e 2}$ ✅
- **(C)** $\frac{3}{2}$
- **(D)** $\log_e 2 + \frac{3}{2}$

**Answer:** B

**Solution:**

$y = 2^x$; $y = |x + 1|$

<img src="images/jeemain-2019-04-10-s2-mat-q15/1.png" alt="graphs of y = |x + 1| (a V-shape with vertex at (-1, 0)) and the dashed exponential curve y = 2^x, which meet at (0, 1) and (1, 2); the thin region between them for x from 0 to 1 is shaded">

Required Area $= \displaystyle\int_0^1 ((x + 1) - 2^x)\,dx$

$= \left(\frac{x^2}{2} + x - \frac{2^x}{\log_e 2}\right)_0^1$

$= \frac{3}{2} - \frac{1}{\log_e 2}$


---

## Q16 · Conic Sections · OK · PDF page 28

If the line $ax + y = c$, touches both the curves $x^2 + y^2 = 1$ and $y^2 = 4\sqrt{2}x$, then $|c|$ is equal to :

- **(A)** $\frac{1}{\sqrt{2}}$
- **(B)** 2
- **(C)** $\sqrt{2}$ ✅
- **(D)** $\frac{1}{2}$

**Answer:** C

**Solution:**

Tangent to the curve $y^2 = 4\sqrt{2}x$ is $y = mx + \frac{\sqrt{2}}{m}$

It is tangent to the circle $x^2 + y^2 = 1$

$\therefore \left|\frac{\sqrt{2}/m}{\sqrt{1 + m^2}}\right| = 1 \Rightarrow m = \pm 1$

$\therefore$ tangent are $y = x + \sqrt{2}\ \&\ y = -x - \sqrt{2}$

Compare with $y = -ax + c$

$\Rightarrow a = \pm 1\ \&\ c = \pm\sqrt{2}$


---

## Q17 · Integrals · OK · PDF page 29

The integral $\displaystyle\int_{\pi/6}^{\pi/3} \sec^{2/3}x\ \text{cosec}^{4/3}x\,dx$ is equal to :

- **(A)** $3^{\frac{5}{3}} - 3^{\frac{1}{3}}$
- **(B)** $3^{\frac{5}{6}} - 3^{\frac{2}{3}}$
- **(C)** $3^{\frac{4}{3}} - 3^{\frac{1}{3}}$
- **(D)** $3^{\frac{7}{6}} - 3^{\frac{5}{6}}$ ✅

**Answer:** D

**Solution:**

$\displaystyle\int_{\pi/6}^{\pi/3} \sec^{2/3}x\ \text{cosec}^{4/3}x\,dx$

$= \displaystyle\int \frac{\sec^2 x}{\tan^{4/3}x}dx$

Let $\tan x = t,\ \sec^2 x\,dx = dt$

$= \displaystyle\int \frac{dt}{t^{4/3}}$

$I = -3\left(t^{-1/3}\right)$

$= \left(-3(\tan x)^{-\frac{1}{3}}\right)_{\pi/6}^{\pi/3}$

$= 3\left(3^{\frac{1}{3}} - \frac{1}{3^{\frac{1}{6}}}\right)$

$= 3^{7/6} - 3^{5/6}$


---

## Q18 · Permutations and Combinations · OK · PDF page 29

Suppose that 20 pillars of the same height have been erected along the boundary of a circular stadium. If the top of each pillar has been connected by beams with the top of all its non-adjacent pillars, then the total number of beams is :

- **(A)** 180
- **(B)** 170 ✅
- **(C)** 190
- **(D)** 210

**Answer:** B

**Solution:**

$\frac{{}^{20}C_1 \times {}^{17}C_1}{2} = 170$


---

## Q19 · Sequences and Series · OK · PDF page 29

Let a, b and c be in G.P. with common ratio r, where $a \ne 0$ and $0 \lt r \le \frac{1}{2}$. If 3a, 7b and 15c are the first three terms of an A.P., then the $4^{\text{th}}$ term of this A.P. is :

- **(A)** a ✅
- **(B)** $\frac{7}{3}a$
- **(C)** $\frac{2}{3}a$
- **(D)** 5a

**Answer:** A

**Solution:**

$a = a$

$b = ar$

$c = ar^2$

3a, 7b, 15c $\longrightarrow$ A.P.

$14b = 3a + 15c$

$14(ar) = 3a + 15(ar^2)$

$15r^2 - 14r + 3 = 0$

$\Rightarrow r = \frac{1}{3}, \frac{3}{5}$ (rejected)

Common difference $= 7b - 3a = 7ar - 3a = \frac{7a}{3} - 3a = -\frac{2}{3}a$

$4^{\text{th}}$ term is $\Rightarrow 15c - \frac{2}{3}a = \frac{15}{9}a - \frac{2}{3}a = a$


---

## Q20 · Integrals · OK · PDF page 30

If $\displaystyle\int x^5 e^{-x^2}dx = g(x)e^{-x^2} + c$, where c is a constant of integration, then $g(-1)$ is equal to :

- **(A)** -1
- **(B)** $-\frac{5}{2}$ ✅
- **(C)** 1
- **(D)** $-\frac{1}{2}$

**Answer:** B

**Solution:**

Let $x^2 = t$

$\Rightarrow \frac{1}{2}\displaystyle\int t^2 e^{-t}dt$

$= \frac{1}{2}\left[-t^2 e^{-t} + \displaystyle\int 2te^{-t}dt\right]$

$= \frac{-t^2 e^{-t}}{2} - te^{-t} - e^{-t}$

$= \left(-\frac{x^4}{2} - x^2 - 1\right)e^{-x^2} + c$

$g(x) = -\frac{x^4}{2} - x^2 - 1$

$g(-1) = -\frac{1}{2} - 1 - 1 = -\frac{5}{2}$


---

## Q21 · Differential Equations · OK · PDF page 30

Let $y = y(x)$ be the solution of the differential equation, $\frac{dy}{dx} + y\tan x = 2x + x^2\tan x,\ x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, such that $y(0) = 1$. Then :

- **(A)** $y\left(\frac{\pi}{4}\right) - y\left(-\frac{\pi}{4}\right) = \sqrt{2}$
- **(B)** $y'\left(\frac{\pi}{4}\right) - y'\left(-\frac{\pi}{4}\right) = \pi - \sqrt{2}$ ✅
- **(C)** $y\left(\frac{\pi}{4}\right) + y\left(-\frac{\pi}{4}\right) = \frac{\pi^2}{2} + 2$
- **(D)** $y'\left(\frac{\pi}{4}\right) + y'\left(-\frac{\pi}{4}\right) = -\sqrt{2}$

**Answer:** B

**Solution:**

$\frac{dy}{dx} + y(\tan x) = 2x + x^2\tan x$

I.F. $= e^{\int \tan x\,dx} = e^{\ln\sec x} = \sec x$

$y\sec x = \displaystyle\int(2x + x^2\tan x)\sec x\,dx$

$y\sec x = x^2\sec x + \lambda$

$\Rightarrow y = x^2 + \lambda\cos x$

$y(0) = 0 + \lambda = 1 \Rightarrow \lambda = 1$

$y = x^2 + \cos x$

$y' = 2x - \sin x$

$y'\left(\frac{\pi}{4}\right) = \frac{\pi}{2} - \frac{1}{\sqrt{2}}$

$y'\left(-\frac{\pi}{4}\right) = -\frac{\pi}{2} + \frac{1}{\sqrt{2}}$


---

## Q22 · Application of Derivatives · OK · PDF page 31

The tangent and normal to the ellipse $3x^2 + 5y^2 = 32$ at the point P(2, 2) meet the x-axis at Q and R, respectively. Then the area (in sq. units) of the triangle PQR is :

- **(A)** $\frac{14}{3}$
- **(B)** $\frac{16}{3}$
- **(C)** $\frac{68}{15}$ ✅
- **(D)** $\frac{34}{15}$

**Answer:** C

**Solution:**

$3x^2 + 5y^2 = 32$

$6x + 10yy' = 0$

$y' = \frac{-3x}{5y}$

$y'_{(2,2)} = -\frac{3}{5}$

Tangent $(y - 2) = -\frac{3}{5}(x - 2) \Rightarrow Q\left(\frac{16}{3}, 0\right)$

Normal $(y - 2) = \frac{5}{3}(x - 2) \Rightarrow R\left(\frac{4}{5}, 0\right)$

Area $= \frac{1}{2}(QR) \times 2 = QR = \frac{68}{15}$


---

## Q23 · Application of Derivatives · OK · PDF page 31

If the tangent to the curve $y = \frac{x}{x^2 - 3},\ x \in \mathbb{R},\ (x \ne \pm\sqrt{3})$, at a point $(\alpha, \beta) \ne (0, 0)$ on it is parallel to the line $2x + 6y - 11 = 0$, then :

- **(A)** $|6\alpha + 2\beta| = 9$
- **(B)** $|2\alpha + 6\beta| = 11$
- **(C)** $|2\alpha + 6\beta| = 19$
- **(D)** $|6\alpha + 2\beta| = 19$ ✅

**Answer:** D

**Solution:**

$\left.\frac{dy}{dx}\right|_{(\alpha,\beta)} = \frac{-\alpha^2 - 3}{(\alpha^2 - 3)^2}$

Given

$\frac{-\alpha^2 - 3}{(\alpha^2 - 3)^2} = -\frac{1}{3}$

$\Rightarrow \alpha = 0, \pm 3\ (\alpha \ne 0)$


---

## Q24 · Straight Lines · OK · PDF page 32

Lines are drawn parallel to the line $4x - 3y + 2 = 0$, at a distance $\frac{3}{5}$ from the origin. Then which one of the following points lies on any of these lines ?

- **(A)** $\left(\frac{1}{4}, -\frac{1}{3}\right)$
- **(B)** $\left(-\frac{1}{4}, \frac{2}{3}\right)$ ✅
- **(C)** $\left(\frac{1}{4}, \frac{1}{3}\right)$
- **(D)** $\left(-\frac{1}{4}, -\frac{2}{3}\right)$

**Answer:** B

**Solution:**

Line parallel to $4x - 3y + 2 = 0$ is given as $4x - 3y + \lambda = 0$

distance from origin is $\left|\frac{\lambda}{5}\right| = \frac{3}{5}$

$\lambda = \pm 3$

$\therefore$ required lines are $4x - 3y + 3 = 0\ \&\ 4x - 3y - 3 = 0$

Now check options


---

## Q25 · Sets · OK · PDF page 32

The negation of the Boolean expression $\sim s \vee (\sim r \wedge s)$ is equivalent to :

- **(A)** $\sim s \wedge \sim r$
- **(B)** $r$
- **(C)** $s \wedge r$ ✅
- **(D)** $s \vee r$

**Answer:** C

**Solution:**

$\sim(\sim s \vee (\sim r \wedge s))$

$s \wedge (r \vee \sim s)$

$(s \wedge r) \vee (s \wedge \sim s)$

$(s \wedge r) \wedge (s)$

$(s \wedge r)$


---

## Q26 · Statistics · OK · PDF page 32

If both the mean and the standard deviation of 50 observations $x_1, x_2, \ldots, x_{50}$ are equal to 16, then the mean of $(x_1 - 4)^2, (x_2 - 4)^2, \ldots, (x_{50} - 4)^2$ is :

- **(A)** 400 ✅
- **(B)** 480
- **(C)** 380
- **(D)** 525

**Answer:** A

**Solution:**

Mean $(\mu) = \frac{\sum x_i}{50} = 16$

$\therefore \sum x_i = 16 \times 50$

S.D. $(\sigma) = \sqrt{\frac{\sum x_i^2}{50} - (\mu)^2} = 16$

$\Rightarrow \frac{\sum x_i^2}{50} = 256 \times 2$

Required mean $= \frac{\sum(x_i - 4)^2}{50}$

$= \frac{\sum x_i^2 + 16 \times 50 - 8\sum x_i}{50}$

$= 256 \times 2 + 16 - 8 \times 16$

$= 400$


---

## Q27 · Application of Derivatives · OK · PDF page 33

Let $a_1, a_2, a_3, \ldots$ be an A.P. with $a_6 = 2$. Then the common difference of this A.P., which maximises the product $a_1 a_4 a_5$, is :

- **(A)** $\frac{3}{2}$
- **(B)** $\frac{6}{5}$
- **(C)** $\frac{8}{5}$ ✅
- **(D)** $\frac{2}{3}$

**Answer:** C

**Solution:**

first term $= a$

Common difference $= d$

$\therefore a + 5d = 2$

$a_1 \cdot a_4 \cdot a_5 = a(a + 3d)(a + 4d)$

$f(d) = (2 - 5d)(2 - 2d)(2 - d)$

$f'(d) = 0 \Rightarrow d = \frac{2}{3}, \frac{8}{5}$

$f''(d) \lt 0$ at $d = \frac{8}{5}$

$\Rightarrow d = \frac{8}{5}$


---

## Q28 · Vector Algebra · OK · PDF page 33

The distance of the point having position vector $-\hat{i} + 2\hat{j} + 6\hat{k}$ from the straight line passing through the point $(2, 3, -4)$ and parallel to the vector, $6\hat{i} + 3\hat{j} - 4\hat{k}$ is :

- **(A)** 6
- **(B)** 7 ✅
- **(C)** $2\sqrt{13}$
- **(D)** $4\sqrt{3}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-10-s2-mat-q28/1.png" alt="point P(-1, 2, 6) above a horizontal line through A(2, 3, -4) with direction vector n = 6i + 3j - 4k; a dashed perpendicular drops from P to the foot D on the line, and AP is joined">

$AD = \left|\frac{\overrightarrow{AP}\cdot\vec{n}}{|\vec{n}|}\right| = \sqrt{61}$

$PD = \sqrt{AP^2 - AD^2}$

$= \sqrt{110 - 61}$

$= 7$


---

## Q29 · Inverse Trigonometric Functions · OK · PDF page 34

If $\cos^{-1}x - \cos^{-1}\frac{y}{2} = \alpha$, where $-1 \le x \le 1,\ -2 \le y \le 2,\ x \le \frac{y}{2}$, then for all x, y, $4x^2 - 4xy\cos\alpha + y^2$ is equal to :

- **(A)** $4\sin^2\alpha$ ✅
- **(B)** $2\sin^2\alpha$
- **(C)** $4\sin^2\alpha - 2x^2y^2$
- **(D)** $4\cos^2\alpha + 2x^2y^2$

**Answer:** A

**Solution:**

$\cos^{-1}x - \cos^{-1}\frac{y}{2} = \alpha$

$\cos\left(\cos^{-1}x - \cos^{-1}\left(\frac{y}{2}\right)\right) = \cos\alpha$

$x\frac{y}{2} + \sqrt{1 - x^2}\sqrt{1 - \frac{y^2}{4}} = \cos\alpha$

$\left(\cos\alpha - \frac{xy}{2}\right) = \sqrt{1 - x^2}\sqrt{1 - \frac{y^2}{4}}$

Squaring both sides

$x^2 + \frac{y^2}{4} - xy\cos\alpha = 1 - \cos^2\alpha = \sin^2\alpha$


---

## Q30 · Three Dimensional Geometry · OK · PDF page 34

A perpendicular is drawn from a point on the line $\frac{x - 1}{2} = \frac{y + 1}{-1} = \frac{z}{1}$ to the plane $x + y + z = 3$ such that the foot of the perpendicular Q also lies on the plane $x - y + z = 3$. Then the co-ordinates of Q are :

- **(A)** (4, 0, -1)
- **(B)** (2, 0, 1) ✅
- **(C)** (1, 0, 2)
- **(D)** (-1, 0, 4)

**Answer:** B

**Solution:**

$\frac{x - 1}{2} = \frac{y + 1}{-1} = \frac{z}{1} = \lambda$

Let a point P on the line is $(2\lambda + 1, -\lambda - 1, \lambda)$

Foot of $\perp^r$ Q is given by

$\frac{x - 2\lambda - 1}{1} = \frac{y + \lambda + 1}{1} = \frac{z - \lambda}{1} = -\frac{(2\lambda - 3)}{3}$

$\because$ Q lies on $x + y + z = 3$ $\&$ $x - y + z = 3$

$\Rightarrow x + z = 3\ \&\ y = 0$

$\therefore y = 0 \Rightarrow \lambda + 1 = \frac{-2\lambda + 3}{3} \Rightarrow \lambda = 0$

$\therefore$ Q is $(2, 0, 1)$
