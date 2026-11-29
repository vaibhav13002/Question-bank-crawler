# 9 Apr 2024 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-04-09-s1/careerpoint_que_1733316004.pdf`


---

## Q61 · Three Dimensional Geometry · OK · PDF page 21

Let the line L intersect the lines $x - 2 = -y = z - 1$, $2(x + 1) = 2(y - 1) = z + 1$ and be parallel to the line $\frac{x - 2}{3} = \frac{y - 1}{1} = \frac{z - 2}{2}$. Then which of the following points lies on L?

- **(A)** $\left(-\frac{1}{3}, 1, 1\right)$
- **(B)** $\left(-\frac{1}{3}, 1, -1\right)$ ✅
- **(C)** $\left(-\frac{1}{3}, -1, -1\right)$
- **(D)** $\left(-\frac{1}{3}, -1, 1\right)$

**Answer:** B

**Solution:**

$L_1 : \frac{x - 2}{1} = \frac{y}{-1} = \frac{z - 1}{1} = \lambda$

$L_2 : \frac{x + 1}{1/2} = \frac{y - 1}{1/2} = \frac{z + 1}{1} = \mu$

Let L meet $L_1$ at $M(2 + \lambda, -\lambda, 1 + \lambda)$ and $L_2$ at $N\left(-1 + \frac{\mu}{2}, 1 + \frac{\mu}{2}, -1 + \mu\right)$; the direction ratios of L are $3, 1, 2$.

d.r. of line MN will be $\left\langle 3 + \lambda - \frac{\mu}{2}, -1 - \lambda - \frac{\mu}{2}, 2 + \lambda - \mu \right\rangle$ and it will be proportional to $\langle 3, 1, 2 \rangle$

$\therefore \frac{3 + \lambda - \frac{\mu}{2}}{3} = \frac{-1 - \lambda - \frac{\mu}{2}}{1} = \frac{2 + \lambda - \mu}{2}$

$4\lambda + \mu = -6$ and $4 + 3\lambda = 0$

$\Rightarrow \lambda = -\frac{4}{3}$ and $\mu = -\frac{2}{3}$

$\therefore$ Coordinate of M will be $\left\langle \frac{2}{3}, \frac{4}{3}, -\frac{1}{3} \right\rangle$ and equation of required line will be

$\frac{x - \frac{2}{3}}{3} = \frac{y - \frac{4}{3}}{1} = \frac{z + \frac{1}{3}}{2} = k$

So any point on this line will be $\left(\frac{2}{3} + 3k, \frac{4}{3} + k, -\frac{1}{3} + 2k\right)$

$\because \frac{2}{3} + 3k = -\frac{1}{3} \Rightarrow k = -\frac{1}{3}$

$\therefore$ Point lie on the line for $k = -\frac{1}{3}$ is $\left(-\frac{1}{3}, 1, -1\right)$


---

## Q62 · Application of Integrals · OK · PDF page 22

The parabola $y^2 = 4x$ divides the area of the circle $x^2 + y^2 = 5$ in two parts. The area of the smaller part is equal to

- **(A)** $\frac{2}{3} + 5\sin^{-1}\left(\frac{2}{\sqrt{5}}\right)$ ✅
- **(B)** $\frac{1}{3} + 5\sin^{-1}\left(\frac{2}{\sqrt{5}}\right)$
- **(C)** $\frac{1}{3} + \sqrt{5}\sin^{-1}\left(\frac{2}{\sqrt{5}}\right)$
- **(D)** $\frac{2}{3} + \sqrt{5}\sin^{-1}\left(\frac{2}{\sqrt{5}}\right)$

**Answer:** A

**Solution:**

$y^2 = 4x$

$x^2 + y^2 = 5$

$\therefore$ Area of shaded region as shown in the figure will be

<img src="images/jeemain-2024-04-09-s1-mat-q62/1.png" alt="circle x squared plus y squared equals 5 centred at the origin and the parabola y squared equals 4x opening to the right, meeting at A(1, 2) and B(1, -2); the circle meets the positive x-axis at C(root 5, 0); the region inside the parabola in the first quadrant, up to the circle, is shaded">

$A_1 = \displaystyle\int_0^1 \sqrt{4x}\,dx + \int_1^{\sqrt{5}} \sqrt{5 - x^2}\,dx$

$= \frac{4}{3}\left[x^{3/2}\right]_0^1 + \left[\frac{x}{2}\sqrt{5 - x^2} + \frac{5}{2}\sin^{-1}\frac{x}{\sqrt{5}}\right]_1^{\sqrt{5}}$

$= \frac{1}{3} + \frac{5\pi}{4} - \frac{5}{2}\sin^{-1}\left(\frac{1}{\sqrt{5}}\right)$

$\therefore$ Required area $= 2A_1$

$= \frac{2}{3} + \frac{5\pi}{2} - 5\sin^{-1}\left(\frac{1}{\sqrt{5}}\right)$

$= \frac{2}{3} + 5\left(\frac{\pi}{2} - \sin^{-1}\frac{1}{\sqrt{5}}\right)$

$= \frac{2}{3} + 5\cos^{-1}\frac{1}{\sqrt{5}}$

$= \frac{2}{3} + 5\sin^{-1}\left(\frac{2}{\sqrt{5}}\right)$


---

## Q63 · Differential Equations · OK · PDF page 23

The solution curve, of the differential equation $2y\dfrac{dy}{dx} + 3 = 5\dfrac{dy}{dx}$, passing through the point (0, 1) is a conic, whose vertex lies on the line :

- **(A)** $2x + 3y = 9$ ✅
- **(B)** $2x + 3y = -9$
- **(C)** $2x + 3y = -6$
- **(D)** $2x + 3y = 6$

**Answer:** A

**Solution:**

$(2y - 5)\dfrac{dy}{dx} = -3$

$(2y - 5)\,dy = -3\,dx$

$2\cdot\dfrac{y^2}{2} - 5y = -3x + \lambda$

$\because$ Curve passes through (0, 1)

$\Rightarrow \lambda = -4$

$\because$ Curve will be

$\left(y - \frac{5}{2}\right)^2 = 3\left(x - \frac{3}{4}\right)$

$\therefore$ Vertex of parabola will be $\left(\frac{3}{4}, \frac{5}{2}\right)$

$\because 2x + 3y = 9$


---

## Q64 · Straight Lines · OK · PDF page 23

A ray of light coming from the point P(1, 2) gets reflected from the point Q on the x-axis and then passes through the point R(4, 3). If the point S(h, k) is such that PQRS is a parallelogram, then $hk^2$ is equal to

- **(A)** 80
- **(B)** 90
- **(C)** 60
- **(D)** 70 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-04-09-s1-mat-q64/1.png" alt="ray from P(1, 2) down to Q on the x-axis and up to R(4, 3); S(h, k) completes the parallelogram PQRS above; dotted line from P down to P'(1, -2), the image of P in the x-axis, and from P' to Q">

Image of P wrt x-axis will be $P'(1, -2)$; equation of line joining $P'R$ will be

$y - 3 = \frac{5}{3}(x - 4)$

Above line will meet x-axis at Q where

$y = 0 \Rightarrow x = \frac{11}{5}$

$\therefore Q\left(\frac{11}{5}, 0\right)$

$\because$ PQRS is parallelogram so their diagonals will bisect each other

$\Rightarrow \frac{4 + 1}{2} = \frac{\frac{11}{5} + h}{2}$ and $\frac{2 + 3}{2} = \frac{k + 0}{2}$

$\Rightarrow h = \frac{14}{5}$ and $k = 5$

$\therefore hk^2 = \frac{14}{5} \times 5^2 = 70$


---

## Q65 · Determinants · OK · PDF page 24

Let $\lambda, \mu \in \mathbb{R}$. If the system of equations

$3x + 5y + \lambda z = 3$

$7x + 11y - 9z = 2$

$97x + 155y - 189z = \mu$

has infinitely many solutions, then $\mu + 2\lambda$ is equal to

- **(A)** 25 ✅
- **(B)** 24
- **(C)** 27
- **(D)** 22

**Answer:** A

**Solution:**

$3x + 5y + \lambda z = 3$

$7x + 11y - 9z = 2$

$97x + 155y - 189z = \mu$

$93x + 155y + 31\lambda z = 93$

Subtracting: $-4x + (31\lambda + 189)z = 93 - \mu$

$1085x + 1705y - 1395z = 310$

$1067x + 1705y - 2079z = 11\mu$

Subtracting: $18x + 684z = 310 - 11\mu$

$-36x + 9(31\lambda + 189)z = 9(93 - \mu)$

$36x + 1368z = 2(310 - 11\mu)$

$(279\lambda + 3069)z = 1457 - 31\mu$

for infinite solutions

$\lambda = \frac{-3069}{279} = \frac{-341}{31}$

$\mu = \frac{1457}{31}$

$\mu + 2\lambda = \frac{1457 - 682}{31} = \frac{775}{31} = 25$


---

## Q66 · Binomial Theorem · OK · PDF page 24

The coefficient of $x^{70}$ in $x^2(1 + x)^{98} + x^3(1 + x)^{97} + x^4(1 + x)^{96} + \ldots + x^{54}(1 + x)^{46}$ is $^{99}C_p - {}^{46}C_q$. Then a possible value of p + q is

- **(A)** 55
- **(B)** 61
- **(C)** 68
- **(D)** 83 ✅

**Answer:** D

**Solution:**

$x^2(1 + x)^{98} + x^3(1 + x)^{97} + x^4(1 + x)^{96} + \ldots + x^{54}(1 + x)^{46}$

Coeff. of $x^{70}$: $^{98}C_{68} + {}^{97}C_{67} + {}^{96}C_{66} + \ldots + {}^{47}C_{17} + {}^{46}C_{16}$

$= {}^{46}C_{30} + {}^{47}C_{30} + \ldots + {}^{98}C_{30}$

$= ({}^{46}C_{31} + {}^{46}C_{30}) + {}^{47}C_{30} + \ldots + {}^{98}C_{30} - {}^{46}C_{31}$

$= {}^{47}C_{31} + {}^{47}C_{30} + \ldots + {}^{98}C_{30} - {}^{46}C_{31}$

$= {}^{99}C_{31} - {}^{46}C_{31} = {}^{99}C_p - {}^{46}C_q$

Possible values of $(p + q)$ are 62, 83, 99, 46

$\Rightarrow p + q = 83$


---

## Q67 · Integrals · OK · PDF page 25

Let $\displaystyle\int \frac{2 - \tan x}{3 + \tan x}\,dx = \frac{1}{2}(\alpha x + \log_e|\beta\sin x + \gamma\cos x|) + C$, where C is the constant of integration. Then $\alpha + \frac{\gamma}{\beta}$ is equal to

- **(A)** 3
- **(B)** 1
- **(C)** 4 ✅
- **(D)** 7

**Answer:** C

**Solution:**

$\displaystyle\int \frac{2 - \tan x}{3 + \tan x}\,dx = \int \frac{2\cos x - \sin x}{3\cos x + \sin x}\,dx$

$2\cos x - \sin x = A(3\cos x + \sin x) + B(\cos x - 3\sin x)$

$3A + B = 2$

$A - 3B = -1$

$\Rightarrow A = \frac{1}{2},\ B = \frac{1}{2}$

$\therefore \displaystyle\int \frac{2\cos x - \sin x}{3\cos x + \sin x}\,dx = \frac{x}{2} + \frac{1}{2}\ln|3\cos x + \sin x| + C$

$= \frac{1}{2}(x + \ln|3\cos x + \sin x|) + C$

$= \frac{1}{2}(\alpha x + \ln|\beta\sin x + \gamma\cos x|) + C$

$\alpha = 1,\ \beta = 1,\ \gamma = 3$

$\therefore \alpha + \frac{\gamma}{\beta} = 1 + \frac{3}{1} = 4$


---

## Q68 · Application of Derivatives · OK · PDF page 25

A variable line L passes through the point (3, 5) and intersects the positive coordinate axes at the points A and B. The minimum area of the triangle OAB, where O is the origin, is :

- **(A)** 30 ✅
- **(B)** 25
- **(C)** 40
- **(D)** 35

**Answer:** A

**Solution:**

$\frac{x}{a} + \frac{y}{b} = 1$

$\frac{3}{a} + \frac{5}{b} = 1 \Rightarrow b = \frac{5a}{a - 3},\ a \gt 3$

<img src="images/jeemain-2024-04-09-s1-mat-q68/1.png" alt="a line through the point (3, 5) meeting the y-axis at B(0, b) and the x-axis at A(a, 0), with O the origin">

$A = \frac{1}{2}ab = \frac{1}{2}a\,\frac{5a}{(a - 3)} = \frac{5}{2}\cdot\frac{a^2}{a - 3}$

$= \frac{5}{2}\left(\frac{a^2 - 9 + 9}{a - 3}\right)$

$= \frac{5}{2}\left(a + 3 + \frac{9}{a - 3}\right)$

$= \frac{5}{2}\left(a + 3 + \frac{9}{a - 3} + 6\right) \geq 30$


---

## Q69 · Trigonometric Functions · OK · PDF page 26

Let $\left|\cos\theta\cos(60 - \theta)\cos(60 + \theta)\right| \leq \frac{1}{8},\ \theta \in [0, 2\pi]$

Then, the sum of all $\theta \in [0, 2\pi]$, where $\cos 3\theta$ attains its maximum value, is

- **(A)** $9\pi$
- **(B)** $18\pi$
- **(C)** $6\pi$ ✅
- **(D)** $15\pi$

**Answer:** C

**Solution:**

We know that

$(\cos\theta)(\cos(60° - \theta))(\cos(60° + \theta)) = \frac{1}{4}\cos 3\theta$

So equation reduces to $\left|\frac{1}{4}\cos 3\theta\right| \leq \frac{1}{8}$

$\Rightarrow |\cos 3\theta| \leq \frac{1}{2}$

$\Rightarrow -\frac{1}{2} \leq \cos 3\theta \leq \frac{1}{2}$

$\Rightarrow$ maximum value of $\cos 3\theta = \frac{1}{2}$, here

$\Rightarrow 3\theta = 2n\pi \pm \frac{\pi}{3}$

$\theta = \frac{2n\pi}{3} \pm \frac{\pi}{9}$

As $\theta \in [0, 2\pi]$ possible values are

$\theta = \left\{\frac{\pi}{9}, \frac{5\pi}{9}, \frac{7\pi}{9}, \frac{11\pi}{9}, \frac{13\pi}{9}, \frac{17\pi}{9}\right\}$

Whose sum is

$\frac{\pi}{9} + \frac{5\pi}{9} + \frac{7\pi}{9} + \frac{11\pi}{9} + \frac{13\pi}{9} + \frac{17\pi}{9} = \frac{54\pi}{9} = 6\pi$


---

## Q70 · Vector Algebra · OK · PDF page 27

Let $\overrightarrow{OA} = 2\vec{a}$, $\overrightarrow{OB} = 6\vec{a} + 5\vec{b}$ and $\overrightarrow{OC} = 3\vec{b}$, where O is the origin. If the area of the parallelogram with adjacent sides $\overrightarrow{OA}$ and $\overrightarrow{OC}$ is 15 sq. units, then the area (in sq. unit) of the quadrilateral OABC is equal to

- **(A)** 38
- **(B)** 40
- **(C)** 32
- **(D)** 35 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-04-09-s1-mat-q70/1.png" alt="quadrilateral OABC with O at the bottom left, A (2a) at the bottom right, B (6a + 5b) at the top right and C (3b) at the top left, with both diagonals OB and AC drawn">

Area of parallelogram having sides $\overrightarrow{OA}$ & $\overrightarrow{OC} = \left|\overrightarrow{OA} \times \overrightarrow{OC}\right| = \left|2\vec{a} \times 3\vec{b}\right| = 15$

$6\left|\vec{a} \times \vec{b}\right| = 15$

$\Rightarrow \left|\vec{a} \times \vec{b}\right| = \frac{5}{2}$ ...(1)

Area of quadrilateral OABC $= \frac{1}{2}\left|\vec{d}_1 \times \vec{d}_2\right|$

$= \frac{1}{2}\left|\overrightarrow{AC} \times \overrightarrow{OB}\right| = \frac{1}{2}\left|(3\vec{b} - 2\vec{a}) \times (6\vec{a} + 5\vec{b})\right|$

$= \frac{1}{2}\left|18\vec{b} \times \vec{a} - 10\vec{a} \times \vec{b}\right| = \frac{1}{2}\left|\vec{a} \times \vec{b}\right| \cdot 28 = 14 \times \frac{5}{2} = 35$


---

## Q71 · Inverse Trigonometric Functions · OK · PDF page 27

If the domain of the function $f(x) = \sin^{-1}\left(\frac{x - 1}{2x + 3}\right)$ is $\mathbb{R} - (\alpha, \beta)$ then $12\alpha\beta$ is equal to

- **(A)** 36
- **(B)** 24
- **(C)** 40
- **(D)** 32 ✅

**Answer:** D

**Solution:**

Domain of $f(x) = \sin^{-1}\left(\frac{x - 1}{2x + 3}\right)$ is

$2x + 3 \neq 0$ &amp; $x \neq \frac{-3}{2}$ and $\left|\frac{x - 1}{2x + 3}\right| \leq 1$

$|x - 1| \leq |2x + 3|$

<img src="images/jeemain-2024-04-09-s1-mat-q71/1.png" alt="graphs of y = |2x + 3| (a V with vertex at x = -3/2) and y = |x - 1| (a V with vertex at x = 1) on the same axes; they cross at x = -4 and at x = -2/3, marked by dotted lines">

For $|2x + 3| \geq |x - 1|$

$x \in (-\infty, -4] \cup \left(-\frac{2}{3}, \infty\right)$

$\alpha = -4$ &amp; $\beta = -\frac{2}{3}$ : $12\alpha\beta = 32$


---

## Q72 · Sequences and Series · OK · PDF page 28

If the sum of series $\frac{1}{1\cdot(1 + d)} + \frac{1}{(1 + d)(1 + 2d)} + \ldots + \frac{1}{(1 + 9d)(1 + 10d)}$ is equal to 5, then 50d is equal to

- **(A)** 20
- **(B)** 5 ✅
- **(C)** 15
- **(D)** 10

**Answer:** B

**Solution:**

$\frac{1}{1\cdot(1 + d)} + \frac{1}{(1 + d)(1 + 2d)} + \ldots + \frac{1}{(1 + 9d)(1 + 10d)} = 5$

$\frac{1}{d}\left[\frac{(1 + d) - 1}{1\cdot(1 + d)} + \frac{(1 + 2d) - (1 + d)}{(1 + d)(1 + 2d)} + \ldots + \frac{(1 + 10d) - (1 + 9d)}{(1 + 9d)(1 + 10d)}\right] = 5$

$\frac{1}{d}\left[\left(1 - \frac{1}{1 + d}\right) + \left(\frac{1}{1 + d} - \frac{1}{1 + 2d}\right) + \ldots + \left(\frac{1}{1 + 9d} - \frac{1}{1 + 10d}\right)\right] = 5$

$\frac{1}{d}\left[1 - \frac{1}{1 + 10d}\right] = 5$

$\frac{10d}{1 + 10d} = 5d$

$50d = 5$


---

## Q73 · Continuity and Differentiability · OK · PDF page 28

Let $f(x) = ax^3 + bx^2 + cx + 41$ be such that $f(1) = 40$, $f'(1) = 2$ and $f''(1) = 4$. Then $a^2 + b^2 + c^2$ is equal to

- **(A)** 62
- **(B)** 73
- **(C)** 54
- **(D)** 51 ✅

**Answer:** D

**Solution:**

$f(x) = ax^3 + bx^2 + cx + 41$

$f'(x) = 3ax^2 + 2bx + c$

$\Rightarrow f'(1) = 3a + 2b + c = 2$ ...(1)

$f''(x) = 6ax + 2b$

$\Rightarrow f''(1) = 6a + 2b = 4$

$3a + b = 2$ ...(2)

(1) $-$ (2)

$b + c = 0$ ....(3)

$f(1) = 40$

$a + b + c + 41 = 40$

use (3)

$a + 41 = 40$

by (2)

$-3 + b = 2 \Rightarrow b = 5$ &amp; $c = -5$

$a^2 + b^2 + c^2 = 1 + 25 + 25 = 51$


---

## Q74 · Conic Sections · OK · PDF page 28

Let a circle passing through (2, 0) have its centre at the point (h, k). Let $(x_c, y_c)$ be the point of intersection of the lines $3x + 5y = 1$ and $(2 + c)x + 5c^2y = 1$. If $h = \lim_{c \to 1} x_c$ and $k = \lim_{c \to 1} y_c$, then the equation of the circle is :

- **(A)** $25x^2 + 25y^2 - 20x + 2y - 60 = 0$ ✅
- **(B)** $5x^2 + 5y^2 - 4x - 2y - 12 = 0$
- **(C)** $25x^2 + 25y^2 - 2x + 2y - 60 = 0$
- **(D)** $5x^2 + 5y^2 - 4x + 2y - 12 = 0$

**Answer:** A

> ⚠️ The printed working has slips in the centre and radius (2/25 for 2/5, and a radius of sqrt(161)/25); they are corrected here. The final equation, option 1, is as printed.

**Solution:**

$(2 + c)x + 5c^2\left(\frac{1 - 3x}{5}\right) = 1$

$x = \frac{1 - c^2}{2 + c - 3c^2},\ y = \frac{1 - 3x}{5} = \frac{c - 1}{5(2 + c - 3c^2)}$

$h = \lim_{c \to 1}\frac{(1 - c)(1 + c)}{(1 - c)(2 + 3c)} = \frac{2}{5}$

$k = \lim_{c \to 1}\frac{c - 1}{-5(c - 1)(3c + 2)} = -\frac{1}{25}$

Centre $\left(\frac{2}{5}, -\frac{1}{25}\right)$,

$r = \sqrt{\left(2 - \frac{2}{5}\right)^2 + \left(0 + \frac{1}{25}\right)^2} = \sqrt{\frac{1600}{625} + \frac{1}{625}}$

$r = \frac{\sqrt{1601}}{25}$

$\left(x - \frac{2}{5}\right)^2 + \left(y + \frac{1}{25}\right)^2 = \frac{1601}{625}$

$\Rightarrow 25x^2 + 25y^2 - 20x + 2y - 60 = 0$


---

## Q75 · Three Dimensional Geometry · OK · PDF page 29

The shortest distance between the line $\frac{x - 3}{4} = \frac{y + 7}{-11} = \frac{z - 1}{5}$ and $\frac{x - 5}{3} = \frac{y - 9}{-6} = \frac{z + 2}{1}$ is

- **(A)** $\frac{187}{\sqrt{563}}$ ✅
- **(B)** $\frac{178}{\sqrt{563}}$
- **(C)** $\frac{185}{\sqrt{563}}$
- **(D)** $\frac{179}{\sqrt{563}}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-04-09-s1-mat-q75/1.png" alt="two skew lines: the upper through A(3, -7, 1) with direction p = 4i - 11j + 5k, the lower through B(5, 9, -2) with direction q = 3i - 6j + k, and the common perpendicular n meeting them at M and N">

$\vec{n} = \vec{p} \times \vec{q}$

$\vec{n} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 4 & -11 & 5 \\ 3 & -6 & 1 \end{vmatrix} = 19\hat{i} + 11\hat{j} + 9\hat{k}$

S.d $=$ projection of $\overrightarrow{AB}$ on $\vec{n}$

$= \left|\frac{\overrightarrow{AB}\cdot\vec{n}}{|\vec{n}|}\right| = \left|\frac{(2\hat{i} + 16\hat{j} - 3\hat{k})\cdot(19\hat{i} + 11\hat{j} + 9\hat{k})}{\sqrt{361 + 121 + 81}}\right|$

$= \frac{38 + 176 - 27}{\sqrt{563}}$

S.d. $= \frac{187}{\sqrt{563}}$


---

## Q76 · Statistics · OK · PDF page 30

The frequency distribution of the age of students in a class of 40 students is given below.

<table><tr><th>Age</th><td>15</td><td>16</td><td>17</td><td>18</td><td>19</td><td>20</td></tr><tr><th>No. of Student</th><td>5</td><td>8</td><td>5</td><td>12</td><td>$x$</td><td>$y$</td></tr></table>

If the mean deviation about the median is 1.25, then $4x + 5y$ is equal to

- **(A)** 43
- **(B)** 44 ✅
- **(C)** 47
- **(D)** 46

**Answer:** B

**Solution:**

$x + y = 10$ ...(1)

Median $= 18 = M$

M.D. $= \frac{\sum f_i|x_i - M|}{\sum f_i}$

$1.25 = \frac{36 + x + 2y}{40}$

$x + 2y = 14$ ...(2)

by (1) &amp; (2)

$x = 6,\ y = 4$

$\Rightarrow 4x + 5y = 24 + 20 = 44$

<table><tr><th>Age ($x_i$)</th><th>$f$</th><th>$|x_i - M|$</th><th>$f_i|x_i - M|$</th></tr><tr><td>15</td><td>5</td><td>3</td><td>15</td></tr><tr><td>16</td><td>8</td><td>2</td><td>16</td></tr><tr><td>17</td><td>5</td><td>1</td><td>5</td></tr><tr><td>18</td><td>12</td><td>0</td><td>0</td></tr><tr><td>19</td><td>$x$</td><td>1</td><td>$x$</td></tr><tr><td>20</td><td>$y$</td><td>2</td><td>$2y$</td></tr></table>


---

## Q77 · Differential Equations · OK · PDF page 30

The solution of the differential equation $(x^2 + y^2)dx - 5xy\,dy = 0$, $y(1) = 0$ is :

- **(A)** $|x^2 - 4y^2|^5 = x^2$ ✅
- **(B)** $|x^2 - 2y^2|^6 = x$
- **(C)** $|x^2 - 4y^2|^6 = x$
- **(D)** $|x^2 - 2y^2|^5 = x^2$

**Answer:** A

**Solution:**

$(x^2 + y^2)dx = 5xy\,dy$

$\Rightarrow \frac{dy}{dx} = \frac{x^2 + y^2}{5xy}$

Put $y = Vx$

$\Rightarrow V + x\frac{dV}{dx} = \frac{1 + V^2}{5V}$

$\Rightarrow x\frac{dV}{dx} = \frac{1 - 4V^2}{5V}$

$\Rightarrow \displaystyle\int \frac{V}{1 - 4V^2}\,dV = \int \frac{dx}{5x}$

Let $1 - 4V^2 = t$

$\Rightarrow -8V\,dV = dt$

$\Rightarrow \displaystyle\int \frac{dt}{(-8)(t)} = \int \frac{dx}{5x}$

$\Rightarrow \frac{-1}{8}\ln|t| = \frac{1}{5}\ln|x| + \ln C$

$\Rightarrow -5\ln|t| = 8\ln|x| + \ln K$

$\Rightarrow \ln x^8 + \ln|t|^5 + \ln K = 0$

$\Rightarrow x^8|t|^5 = C$

$\Rightarrow x^8|1 - 4V^2|^5 = C$

$\Rightarrow x^8\left|\frac{x^2 - 4y^2}{x^2}\right|^5 = C$

$\Rightarrow |x^2 - 4y^2|^5 = Cx^2$

given $y(1) = 0$

$\Rightarrow |1|^5 = C \Rightarrow C = 1$

$\Rightarrow |x^2 - 4y^2|^5 = x^2$


---

## Q78 · Vector Algebra · OK · PDF page 31

Let three vectors $\vec{a} = \alpha\hat{i} + 4\hat{j} + 2\hat{k}$, $\vec{b} = 5\hat{i} + 3\hat{j} + 4\hat{k}$, $\vec{c} = x\hat{i} + y\hat{j} + z\hat{k}$ form a triangle such that $\vec{c} = \vec{a} - \vec{b}$ and the area of the triangle is $5\sqrt{6}$. If $\alpha$ is a positive real number, then $|\vec{c}|^2$ is

- **(A)** 16
- **(B)** 14 ✅
- **(C)** 12
- **(D)** 10

**Answer:** B

**Solution:**

$\vec{c} = \vec{a} - \vec{b}$

$\Rightarrow (x, y, z) = (\alpha - 5, 1, -2)$

$\Rightarrow x = \alpha - 5,\ y = 1,\ z = -2$ ....(1)

<img src="images/jeemain-2024-04-09-s1-mat-q78/1.png" alt="triangle with vector a along the slanted side, vector b along the vertical side, both arrowheads pointing up and to the right, and vector c along the horizontal base pointing right">

Area of $\Delta = 5\sqrt{6}$ (given)

$\frac{1}{2}|\vec{a} \times \vec{c}| = 5\sqrt{6}$

$\left|\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ \alpha & 4 & 2 \\ x & 1 & -2 \end{vmatrix}\right| = 10\sqrt{6}$

$\Rightarrow \left|-10\hat{i} - \hat{j}(-2\alpha - 2x) + \hat{k}(\alpha - 4x)\right| = 10\sqrt{6}$

$\Rightarrow (2\alpha + 2\alpha - 10)^2 + (\alpha - 4\alpha + 20)^2 = 500$

$\Rightarrow (4\alpha - 10)^2 + (20 - 3\alpha)^2 = 500$

$\Rightarrow 25\alpha^2 - 80\alpha - 120\alpha = 0$

$\Rightarrow \alpha(25\alpha - 200) = 0$

$\Rightarrow \alpha = 8$ (given $\alpha$ is +ve number)

$\Rightarrow x = \alpha - 5 = 3$

$|\vec{c}|^2 = x^2 + y^2 + z^2$

$= 9 + 1 + 4$

$= 14$


---

## Q79 · Complex Numbers and Quadratic Equations · OK · PDF page 32

Let $\alpha, \beta$ be the roots of the equation $x^2 + 2\sqrt{2}\,x - 1 = 0$. The quadratic equation, whose roots are $\alpha^4 + \beta^4$ and $\frac{1}{10}(\alpha^6 + \beta^6)$, is

- **(A)** $x^2 - 190x + 9466 = 0$
- **(B)** $x^2 - 195x + 9466 = 0$
- **(C)** $x^2 - 195x + 9506 = 0$ ✅
- **(D)** $x^2 - 180x + 9506 = 0$

**Answer:** C

**Solution:**

$x^2 + 2\sqrt{2}\,x - 1 = 0$

$\alpha + \beta = -2\sqrt{2}$

$\alpha\beta = -1$

$\alpha^4 + \beta^4 = (\alpha^2 + \beta^2)^2 - 2\alpha^2\beta^2$

$= ((\alpha + \beta)^2 - 2\alpha\beta)^2 - 2(\alpha\beta)^2$

$= (8 + 2)^2 - 2(-1)^2$

$= 100 - 2 = 98$

$\alpha^6 + \beta^6 = (\alpha^3 + \beta^3)^2 - 2\alpha^3\beta^3$

$= ((\alpha + \beta)((\alpha + \beta)^2 - 3\alpha\beta))^2 - 2(\alpha\beta)^3$

$= (-2\sqrt{2}(8 + 3))^2 + 2$

$= (8)(121) + 2 = 970$

$\frac{1}{10}(\alpha^6 + \beta^6) = 97$

$x^2 - (98 + 97)x + (98)(97) = 0$

$\Rightarrow x^2 - 195x + 9506 = 0$


---

## Q80 · Conic Sections · OK · PDF page 32

Let $f(x) = x^2 + 9$, $g(x) = \frac{x}{x - 9}$ and $a = f\circ g(10)$, $b = g\circ f(3)$. If e and $\ell$ denote the eccentricity and the length of the latus rectum of the ellipse $\frac{x^2}{a} + \frac{y^2}{b} = 1$, then $8e^2 + \ell^2$ is equal to

- **(A)** 16
- **(B)** 8 ✅
- **(C)** 6
- **(D)** 12

**Answer:** B

**Solution:**

$f(x) = x^2 + 9,\ g(x) = \frac{x}{x - 9}$

$a = f(g(10)) = f\left(\frac{10}{10 - 9}\right)$

$= f(10) = 109$

$b = g(f(3)) = g(9 + 9)$

$= g(18) = \frac{18}{9} = 2$

E : $\frac{x^2}{109} + \frac{y^2}{2} = 1$

$e^2 = 1 - \frac{2}{109} = \frac{107}{109}$

$\ell = \frac{2(2)}{\sqrt{109}} = \frac{4}{\sqrt{109}}$

$8e^2 + \ell^2 = \frac{8(107)}{109} + \frac{16}{109} = 8$


---

## Q81 · Probability · OK · PDF page 33

Let a, b and c denote the outcome of three independent rolls of a fair tetrahedral die, whose four faces are marked 1, 2, 3, 4. If the probability that $ax^2 + bx + c = 0$ has all real roots is m/n, gcd(m, n) = 1, then m + n is equal to .........


**Answer:** 19 (± 0)

> ⚠️ The printed working writes '16 - ac >= 0' for b = 4 (it should be 16 - 4ac >= 0); the cases listed are correct.

**Solution:**

$a, b, c \in \{1, 2, 3, 4\}$

<img src="images/jeemain-2024-04-09-s1-mat-q81/1.png" alt="a tetrahedral die drawn as a triangle with its three visible faces marked 1, 2 and 3 and the bottom face marked 4">

Tetrahedral dice

$ax^2 + bx + c = 0$

has all real roots

$\Rightarrow D \geq 0$

$\Rightarrow b^2 - 4ac \geq 0$

Let $b = 1 \Rightarrow 1 - 4ac \geq 0$ (Not feasible)

$b = 2 \Rightarrow 4 - 4ac \geq 0$

$1 \geq ac \Rightarrow a = 1,\ c = 1$

$b = 3 \Rightarrow 9 - 4ac \geq 0$

$\frac{9}{4} \geq ac$

$\Rightarrow a = 1,\ c = 1$

$\Rightarrow a = 1,\ c = 2$

$\Rightarrow a = 2,\ c = 1$

$b = 4 \Rightarrow 16 - ac \geq 0$

$4 \geq ac$

$\Rightarrow a = 1,\ c = 1$

$\Rightarrow a = 1,\ c = 2$ $\Rightarrow a = 2,\ c = 1$

$\Rightarrow a = 1,\ c = 3$ $\Rightarrow a = 3,\ c = 1$

$\Rightarrow a = 1,\ c = 4$ $\Rightarrow a = 4,\ c = 1$

$\Rightarrow a = 2,\ c = 2$

probability $= \frac{12}{(4)(4)(4)} = \frac{3}{16} = \frac{m}{n}$

$m + n = 19$


---

## Q82 · Complex Numbers and Quadratic Equations · OK · PDF page 33

The sum of the square of the modulus of the elements in the set $\{z = a + ib;\ a, b \in \mathbb{Z},\ z \in \mathbb{C},\ |z - 1| \leq 1,\ |z - 5| \leq |z - 5i|\}$ is ..............


**Answer:** 9 (± 0)

**Solution:**

$|z - 1| \leq 1$

$\Rightarrow |(x - 1) + iy| \leq 1$

$\Rightarrow \sqrt{(x - 1)^2 + y^2} \leq 1$

$\Rightarrow (x - 1)^2 + y^2 \leq 1$ ....(1)

Also $|z - 5| \leq |z - 5i|$

$(x - 5)^2 + y^2 \leq x^2 + (y - 5)^2$

$-10x \leq -10y$

$\Rightarrow x \geq y$ ...(2)

Solving (1) and (2)

$\Rightarrow (x - 1)^2 + x^2 = 1$

$\Rightarrow 2x^2 - 2x = 0$

$\Rightarrow x(x - 1) = 0$

$\Rightarrow x = 0$ or $x = 1$

$y = 0$ or $y = 1$

<img src="images/jeemain-2024-04-09-s1-mat-q82/1.png" alt="the circle of radius 1 centred at (1, 0), drawn dashed and meeting the x-axis at the origin and at (2, 0), with the line y = x through the origin and the point (1, 1); the part of the disc below the line y = x is shaded with vertical lines">

Given $x, y \in I$

Points (0, 0), (1, 0), (2, 0), (1, 1), (1, $-1$) to find

$|z_1|^2 + |z_2|^2 + |z_3|^2 + |z_4|^2 + |z_5|^2$

$= 0 + 1 + 4 + 1 + 1 + 1 + 1 = 9$


---

## Q83 · Application of Derivatives · OK · PDF page 34

Let the set of all positive values of $\lambda$, for which the point of local minimum of the function $(1 + x(\lambda^2 - x^2))$ satisfies $\frac{x^2 + x + 2}{x^2 + 5x + 6} \lt 0$, be $(\alpha, \beta)$. Then $\alpha^2 + \beta^2$ is equal to .......


**Answer:** 39 (± 0)

**Solution:**

$\frac{x^2 + x + 2}{x^2 + 5x + 6} \lt 0$

$\Rightarrow \frac{1}{(x + 2)(x + 3)} \lt 0$

Sign scheme: positive for $x \lt -3$, negative between $-3$ and $-2$, positive for $x \gt -2$

$x \in (-3, -2)$ ...(1)

$f(x) = 1 + x(\lambda^2 - x^2)$

Finding local minima

$f'(x) = (\lambda^2 - x^2) + (-2x)\cdot x$

Put $f'(x) = 0$

$\Rightarrow \lambda^2 = 3x^2$

$\Rightarrow x = \pm\frac{\lambda}{\sqrt{3}}$

Sign of $f'(x)$: negative for $x \lt \frac{-\lambda}{\sqrt{3}}$, positive between $\frac{-\lambda}{\sqrt{3}}$ and $\frac{\lambda}{\sqrt{3}}$, negative for $x \gt \frac{\lambda}{\sqrt{3}}$; so $x = \frac{-\lambda}{\sqrt{3}}$ is a local min and $x = \frac{\lambda}{\sqrt{3}}$ a local max

We want local min

$\Rightarrow x = \frac{-\lambda}{\sqrt{3}}$

from (1)

$x \in (-3, -2)$

$-3 \lt \frac{-\lambda}{\sqrt{3}} \lt -2$

$3\sqrt{3} \gt \lambda \gt 2\sqrt{3}$

$\alpha = 2\sqrt{3},\ \beta = 3\sqrt{3}$

$\alpha^2 + \beta^2 = 12 + 27 = 39$


---

## Q84 · Integrals · OK · PDF page 35

Let $\displaystyle\lim_{n \to \infty}\left(\frac{n}{\sqrt{n^4 + 1}} - \frac{2n}{(n^2 + 1)\sqrt{n^4 + 1}} + \frac{n}{\sqrt{n^4 + 16}} - \frac{8n}{(n^2 + 4)\sqrt{n^4 + 16}} + \ldots + \frac{n}{\sqrt{n^4 + n^4}} - \frac{2n\cdot n^2}{(n^2 + n^2)\sqrt{n^4 + n^4}}\right)$ be $\frac{\pi}{k}$, using only the principal values of the inverse trigonometric functions. Then $k^2$ is equal to .....


**Answer:** 32 (± 0)

> ⚠️ The printed working writes the upper limit of the sum as infinity; it is n, as typed here.

**Solution:**

$\displaystyle\sum_{r=1}^{n} \frac{n}{\sqrt{n^4 + r^4}} - \frac{2nr^2}{(n^2 + r^2)\sqrt{n^4 + r^4}}$

$\displaystyle\sum_{r=1}^{n} \frac{\frac{1}{n}}{\sqrt{1 + \left(\frac{r}{n}\right)^4}} - \frac{2\left(\frac{1}{n}\right)\left(\frac{r}{n}\right)^2}{\left(1 + \left(\frac{r}{n}\right)^2\right)\sqrt{1 + \left(\frac{r}{n}\right)^4}}$

$\Rightarrow \displaystyle\int_0^1 \frac{dx}{\sqrt{1 + x^4}} - \frac{2x^2\,dx}{(1 + x^2)\sqrt{1 + x^4}}$

$\Rightarrow \displaystyle\int_0^1 \frac{1 - x^2}{(1 + x^2)\sqrt{1 + x^4}}\,dx$

$\Rightarrow \displaystyle\int_0^1 \frac{\frac{1}{x^2} - 1}{\left(x + \frac{1}{x}\right)\sqrt{x^2 + \frac{1}{x^2}}}\,dx$

$\Rightarrow -\displaystyle\int_0^1 \frac{1 - \frac{1}{x^2}}{\left(x + \frac{1}{x}\right)\sqrt{\left(x + \frac{1}{x}\right)^2 - 2}}\,dx$

$x + \frac{1}{x} = t \Rightarrow \left(1 - \frac{1}{x^2}\right)dx = dt$

$\Rightarrow -\displaystyle\int_\infty^2 \frac{dt}{t\sqrt{t^2 - 2}}$

$\Rightarrow -\displaystyle\int_\infty^2 \frac{t\,dt}{t^2\sqrt{t^2 - 2}}$

take $t^2 - 2 = \alpha^2$

$t\,dt = \alpha\,d\alpha$

$\Rightarrow -\displaystyle\int_\infty^{\sqrt{2}} \frac{\alpha\,d\alpha}{(\alpha^2 + 2)\alpha}$

$\Rightarrow -\displaystyle\int_\infty^{\sqrt{2}} \frac{d\alpha}{\alpha^2 + 2}$

$\Rightarrow \frac{-1}{\sqrt{2}}\tan^{-1}\frac{\alpha}{\sqrt{2}}\Big]_\infty^{\sqrt{2}}$

$\Rightarrow \frac{-1}{\sqrt{2}}\tan^{-1}1 + \frac{1}{\sqrt{2}}\tan^{-1}\infty$

$\Rightarrow \frac{1}{\sqrt{2}}\left\{\frac{\pi}{2} - \frac{\pi}{4}\right\}$

$\Rightarrow \frac{\pi}{4\sqrt{2}} = \frac{\pi}{K}$

So, $K = 4\sqrt{2}$

$K^2 = 32$


---

## Q85 · Binomial Theorem · OK · PDF page 36

The remainder when $428^{2024}$ is divided by 21 is .........


**Answer:** 1 (± 0)

**Solution:**

$(428)^{2024} = (420 + 8)^{2024}$

$= (21 \times 20 + 8)^{2024}$

$= 21m + 8^{2024}$

Now, $8^{2024} = (8^2)^{1012}$

$= (64)^{1012}$

$= (63 + 1)^{1012}$

$= (21 \times 3 + 1)^{1012}$

$= 21n + 1$

$\Rightarrow$ Remainder is 1.


---

## Q86 · Continuity and Differentiability · OK · PDF page 36

Let $f : (0, \pi) \rightarrow \mathbb{R}$ be a function given by

$f(x) = \begin{cases} \left(\dfrac{8}{7}\right)^{\frac{\tan 8x}{\tan 7x}}, & 0 \lt x \lt \dfrac{\pi}{2} \\ a - 8, & x = \dfrac{\pi}{2} \\ (1 + |\cot x|)^{\frac{b}{a}|\tan x|}, & \dfrac{\pi}{2} \lt x \lt \pi \end{cases}$

where $a, b \in \mathbb{Z}$. If f is continuous at $x = \frac{\pi}{2}$, then $a^2 + b^2$ is equal to .........


**Answer:** 81 (± 0)

**Solution:**

LHL at $x = \frac{\pi}{2}$

$\displaystyle\lim_{x \to \frac{\pi}{2}}\left(\frac{8}{7}\right)^{\frac{\tan 8x}{\tan 7x}} = \left(\frac{8}{7}\right)^0 = 1$

RHL at $x = \frac{\pi}{2}$

$\displaystyle\lim_{x \to \frac{\pi}{2}}(1 + |\cot x|)^{\frac{b}{a}|\tan x|}$

$= e^{\lim_{x \to \frac{\pi}{2}}|\cot x|\frac{b}{a}|\tan x|} = e^{\frac{b}{a}}$

$\Rightarrow 1 = a - 8 = e^{b/a}$

$\Rightarrow a = 9,\ b = 0$

$\Rightarrow a^2 + b^2 = 81$


---

## Q87 · Determinants · OK · PDF page 37

Let A be a non-singular matrix of order 3. If $\det(3\,\mathrm{adj}(2\,\mathrm{adj}((\det A)A))) = 3^{-13}\cdot 2^{-10}$ and $\det(3\,\mathrm{adj}(2A)) = 2^m\cdot 3^n$, then $|3m + 2n|$ is equal to ........


**Answer:** 14 (± 0)

> ⚠️ The printed working writes the quantity as 2^(-m) 3^(-n) and gets m = -4, n = -1, while the question has 2^m 3^n (m = 4, n = 1); |3m + 2n| = 14 either way.

**Solution:**

$|3\,\mathrm{adj}(2\,\mathrm{adj}(|A|A))| = |3\,\mathrm{adj}(2|A|^2\,\mathrm{adj}(A))|$

$= |3\cdot 2^2|A|^4\,\mathrm{adj}(\mathrm{adj}(A))| = 2^6 3^3 |A|^{12}|A|^4$

$= 2^6 3^3 |A|^{16} = 2^{-10}3^{-13}$

$\Rightarrow |A|^{16} = 2^{-16}3^{-16} \Rightarrow |A| = 2^{-1}3^{-1}$

Now, $|3\,\mathrm{adj}(2A)| = |3\cdot 2^2\,\mathrm{adj}(A)|$

$= 2^6 3^3 |A|^2 = 2^{-m}3^{-n}$

$\Rightarrow 2^6 3^3 2^{-2}3^{-2} = 2^{-m}3^{-n}$

$\Rightarrow 2^{-m}3^{-n} = 2^4 3^1$

$\Rightarrow m = -4,\ n = -1$

$\Rightarrow |3m + 2n| = |-12 - 2| = 14$


---

## Q88 · Conic Sections · OK · PDF page 37

Let the centre of a circle, passing through the point (0, 0), (1, 0) and touching the circle $x^2 + y^2 = 9$, be (h, k). Then for all possible values of the coordinates of the centre (h, k), $4(h^2 + k^2)$ is equal to ..........


**Answer:** 9 (± 0)

**Solution:**

<img src="images/jeemain-2024-04-09-s1-mat-q88/1.png" alt="the circle x squared plus y squared equals 9 with the smaller circle inside it passing through the origin and touching it at the upper right; the smaller circle has centre C(h, k) and passes through (0, 0) and (1, 0); the larger circle meets the x-axis at (3, 0)">

$(x - h)^2 + (y - k)^2 = h^2 + k^2$

$x^2 + y^2 - 2hx - 2ky = 0$

$\because$ passes through (1, 0)

$\Rightarrow 1 + 0 - 2h = 0$

$\Rightarrow h = \frac{1}{2}$

$\therefore OC = \frac{OP}{2}$

$\sqrt{\left(\frac{1}{2}\right)^2 + k^2} = \frac{3}{2}$

$\frac{1}{4} + k^2 = \frac{9}{4}$

$k^2 = 2$

$k = \pm\sqrt{2}$

$\therefore$ Possible coordinate of $c(h, k)$ $\left(\frac{1}{2}, \sqrt{2}\right)$, $\left(\frac{1}{2}, -\sqrt{2}\right)$

$4(h^2 + k^2) = 4\left(\frac{1}{4} + 2\right) = 4\left(\frac{9}{4}\right) = 9$


---

## Q89 · Relations and Functions · OK · PDF page 38

If a function f satisfies $f(m + n) = f(m) + f(n)$ for all $m, n \in \mathbb{N}$ and $f(1) = 1$, then the largest natural number $\lambda$ such that $\displaystyle\sum_{k=1}^{2022} f(\lambda + k) \leq (2022)^2$ is equal to ........


**Answer:** 1010 (± 0)

**Solution:**

$f(m + n) = f(m) + f(n)$

$\Rightarrow f(x) = kx$

$\Rightarrow f(1) = 1$

$\Rightarrow k = 1$

$f(x) = x$

Now, $\displaystyle\sum_{k=1}^{2022} f(\lambda + k) \leq (2022)^2$

$\Rightarrow \displaystyle\sum_{k=1}^{2022}(\lambda + k) \leq (2022)^2$

$\Rightarrow 2022\lambda + \frac{2022 \times 2023}{2} \leq (2022)^2$

$\Rightarrow \lambda \leq 2022 - \frac{2023}{2}$

$\Rightarrow \lambda \leq 1010.5$

$\therefore$ largest natural no. $\lambda$ is 1010


---

## Q90 · Relations and Functions · OK · PDF page 38

Let $A = \{2, 3, 6, 7\}$ and $B = \{4, 5, 6, 8\}$. Let R be a relation defined on $A \times B$ by $(a_1, b_1)\,R\,(a_2, b_2)$ if and only if $a_1 + a_2 = b_1 + b_2$. Then the number of elements in R is .......


**Answer:** 25 (± 0)

**Solution:**

$A = \{2, 3, 6, 7\}$

$B = \{4, 5, 6, 8\}$

$(a_1, b_1)\,R\,(a_2, b_2)$

$a_1 + a_2 = b_1 + b_2$

1. (2, 4) R (6, 4) &nbsp;&nbsp; 2. (2, 4) R (7, 5)

3. (2, 5) R (7, 4) &nbsp;&nbsp; 4. (3, 4) R (6, 5)

5. (3, 5) R (6, 4) &nbsp;&nbsp; 6. (3, 5) R (7, 5)

7. (3, 6) R (7, 4) &nbsp;&nbsp; 8. (3, 4) R (7, 6)

9. (6, 5) R (7, 8) &nbsp;&nbsp; 10. (6, 8) R (7, 5)

11. (7, 8) R (7, 6) &nbsp;&nbsp; 12. (6, 8) R (6, 4)

13. (6, 6) R (6, 6)

Items 1 to 12 each count twice ($\times 2$); item 13 once.

Total $24 + 1 = 25$
