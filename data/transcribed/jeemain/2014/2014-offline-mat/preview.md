# 2014 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2014/undated/careerpoint_que_1733380606.pdf`


---

## Q31 · Limits and Derivatives · OK · PDF page 12

$\displaystyle\lim_{x\to 0}\frac{\sin(\pi\cos^2 x)}{x^2}$ is equal to

- **(A)** $\pi$ ✅
- **(B)** $\frac{\pi}{2}$
- **(C)** $1$
- **(D)** $-\pi$

**Answer:** A

**Solution:**

$\displaystyle\lim_{x\to 0}\frac{\sin(\pi\cos^2 x)}{x^2} = \lim_{x\to 0}\frac{\sin(\pi(1-\sin^2 x))}{x^2}$

$= \displaystyle\lim_{x\to 0}\frac{\sin(\pi - \pi\sin^2 x)}{x^2}$

$= \displaystyle\lim_{x\to 0}\frac{\sin(\pi\sin^2 x)}{x^2}$

$= \displaystyle\lim_{x\to 0}\frac{\sin(\pi\sin^2 x)}{\pi\sin^2 x}\times\frac{\pi\sin^2 x}{x^2}$

$= 1\times\pi\times 1 = \pi$


---

## Q32 · Differential Equations · OK · PDF page 12

Let the population of rabbits surviving at a time $t$ be governed by the differential equation $\frac{dp(t)}{dt} = \frac{1}{2}p(t) - 200$. If $p(0) = 100$, then $p(t)$ equals :

- **(A)** $400 - 300e^{-t/2}$
- **(B)** $400 - 300e^{t/2}$ ✅
- **(C)** $300 - 200e^{-t/2}$
- **(D)** $600 - 500e^{t/2}$

**Answer:** B

> ⚠️ The printed working writes $\ln|\ldots| = e^{t/2}$ where it should be $\frac{t}{2}$ (exponentiating gives $e^{t/2}$); the answer is unaffected.

**Solution:**

$\frac{d}{dt}(p(t)) = \frac{1}{2}(p(t)) - 200$

$2\,dp(t) = (p(t) - 400)\,dt$

$\Rightarrow 2\displaystyle\int\frac{dp(t)}{p(t) - 400} = \int dt$

$2\ln|p(t) - 400| = t + c$ $\ldots(1)$

at $t = 0$

$\Rightarrow 2\ln|100 - 400| = c$

hence from equation (1)

$2\ln|p(t) - 400| - 2\ln|-300| = t$

$\Rightarrow t = 2\ln\left|\frac{p(t) - 400}{-300}\right|$

$\Rightarrow \ln\left|\frac{p(t) - 400}{-300}\right| = e^{t/2}$

$\Rightarrow \frac{400 - p(t)}{300} = e^{t/2}$

$\Rightarrow 300e^{t/2} = 400 - p(t)$

$\Rightarrow p(t) = 400 - 300e^{t/2}$


---

## Q33 · Sets · OK · PDF page 13

The statement $\sim(p \leftrightarrow \sim q)$ is

- **(A)** a fallacy
- **(B)** equivalent to $p \leftrightarrow q$ ✅
- **(C)** equivalent to $\sim p \leftrightarrow q$
- **(D)** a tautology

**Answer:** B

> ⚠️ The taxonomy has no Mathematical Reasoning chapter; filed under Sets.

**Solution:**

Truth table (columns $p,\ q,\ \sim q,\ p\leftrightarrow\sim q,\ \sim(p\leftrightarrow\sim q),\ p\leftrightarrow q$):

T, T, F, F, T, T

T, F, T, T, F, F

F, T, F, T, F, F

F, F, T, F, T, T

$\therefore \sim(p \leftrightarrow \sim q) = p \leftrightarrow q$


---

## Q34 · Complex Numbers and Quadratic Equations · OK · PDF page 13

Let $\alpha$ and $\beta$ be the roots of equation $px^2 + qx + r = 0$, $p \neq 0$. If $p, q, r$ are in A.P. and $\frac{1}{\alpha} + \frac{1}{\beta} = 4$, then the value of $|\alpha - \beta|$ is

- **(A)** $\frac{2\sqrt{13}}{9}$ ✅
- **(B)** $\frac{\sqrt{61}}{9}$
- **(C)** $\frac{2\sqrt{17}}{9}$
- **(D)** $\frac{\sqrt{34}}{9}$

**Answer:** A

**Solution:**

$\alpha + \beta = -\frac{q}{p}$; $\alpha\beta = \frac{r}{p}$

$2q = p + r$ $\ldots(1)$ (given)

$\frac{\alpha + \beta}{\alpha\beta} = 4$ (given)

So, $\frac{-q}{r} = 4$

$\Rightarrow 2(-4r) = p + r \Rightarrow p = -9r$ (from eq. (1))

Since $|\alpha - \beta| = \frac{\sqrt{D}}{|p|} = \frac{\sqrt{q^2 - 4pr}}{|p|} = \frac{\sqrt{16r^2 - 4pr}}{|p|}$

$= \frac{\sqrt{52r^2}}{|p|} = \frac{2|r|\sqrt{13}}{9|r|} = \frac{2\sqrt{13}}{9}$


---

## Q35 · Straight Lines · OK · PDF page 13

Let PS be the median of the triangle with vertices $P(2, 2)$, $Q(6, -1)$ and $R(7, 3)$. The equation of the line passing through $(1, -1)$ and parallel to PS is

- **(A)** $2x - 9y - 11 = 0$
- **(B)** $4x - 7y - 11 = 0$
- **(C)** $2x + 9y + 7 = 0$ ✅
- **(D)** $4x + 7y + 3 = 0$

**Answer:** C

**Solution:**

<img src="images/jeemain-2014-offline-mat-q35/1.png" alt="triangle with P(2, 2) at the top, Q(6, -1) at the lower left and R(7, 3) at the lower right; PS is drawn from P to S, the midpoint of QR, with equal tick marks on QS and SR">

$\because$ S is the mid point of QR

$\therefore S\left\{\frac{7 + 6}{2}, \frac{-1 + 3}{2}\right\} = \left(\frac{13}{2}, 1\right)$

$M =$ slope of $PS = \frac{2 - 1}{2 - \frac{13}{2}} = \frac{1}{-9/2} = -\frac{2}{9}$

$=$ slope of the line parallel to PS

$\therefore$ Equation of the line which is parallel to line PS and passing through the point $(1, -1)$ is

$\Rightarrow y - (-1) = -\frac{2}{9}(x - 1)$

$\Rightarrow 9y + 9 = -2x + 2$

$\Rightarrow 2x + 9y + 7 = 0$


---

## Q36 · Application of Integrals · OK · PDF page 14

The area of the region described by $A = \{(x, y) : x^2 + y^2 \le 1 \text{ and } y^2 \le 1 - x\}$ is :

- **(A)** $\frac{\pi}{2} + \frac{2}{3}$
- **(B)** $\frac{\pi}{2} + \frac{4}{3}$ ✅
- **(C)** $\frac{\pi}{2} - \frac{4}{3}$
- **(D)** $\frac{\pi}{2} - \frac{2}{3}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2014-offline-mat-q36/1.png" alt="unit circle centred at O with the parabola y squared equals 1 minus x passing through A(0, -1), B(1, 0) and C(0, 1); with D on the negative x-axis; the region inside both curves is hatched">

Area of ABCDA $=$ area of semi circle $+ 2\times$ area of OBCO

$= \frac{1}{2}\times\pi\times 1 + 2\displaystyle\int_0^1\sqrt{1 - x}\,dx$

$= \frac{\pi}{2} - 2\times\frac{2}{3}\left[(1 - x)^{3/2}\right]_0^1$

$= \frac{\pi}{2} - \frac{4}{3}[0 - (1)]$

$= \frac{\pi}{2} + \frac{4}{3}$


---

## Q37 · Matrices · OK · PDF page 14

If $A$ is an $3\times 3$ non-singular matrix such that $AA' = A'A$ and $B = A^{-1}A'$, then $BB'$ equals :

- **(A)** $(B^{-1})'$
- **(B)** $I + B$
- **(C)** $I$ ✅
- **(D)** $B^{-1}$

**Answer:** C

**Solution:**

$|A| \neq 0$, $A.A' = A'.A$ (given), $B = A^{-1}.A'$

$\Rightarrow B' = ((A^{-1}).A')'$

$\Rightarrow B' = (A')'.(A^{-1})'$

$\Rightarrow B' = A.(A^{-1})'$

$\Rightarrow B.B' = (A^{-1}.A')A.(A^{-1})'$

$= A^{-1}.(AA')(A^{-1})'$

$= I.A'(A^{-1})'$

$= A'.(A^{-1})'$

$= (A^{-1}.A)'$

$= I' = I$


---

## Q38 · Three Dimensional Geometry · OK · PDF page 15

The image of the line $\frac{x - 1}{3} = \frac{y - 3}{1} = \frac{z - 4}{-5}$ in the plane $2x - y + z + 3 = 0$ is the line :

- **(A)** $\frac{x - 3}{-3} = \frac{y + 5}{-1} = \frac{z - 2}{5}$
- **(B)** $\frac{x + 3}{3} = \frac{y - 5}{1} = \frac{z - 2}{-5}$ ✅
- **(C)** $\frac{x + 3}{-3} = \frac{y - 5}{-1} = \frac{z + 2}{5}$
- **(D)** $\frac{x - 3}{3} = \frac{y + 5}{1} = \frac{z - 2}{-5}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2014-offline-mat-q38/1.png" alt="an ellipse representing the plane; the given line through A(1, 3, 4) and B(4, 4, -1) crosses the plane, and its image, a dashed line through B' and A', lies on the other side of the plane">

Given line is $\frac{x - 1}{3} = \frac{y - 3}{1} = \frac{z - 4}{-5} = \lambda$

by taking $\lambda = 0$ and 1 we will have the points $A(1, 3, 4)$ and $B(4, 4, -1)$ on the line.

Image of A in the plane mirror $2x - y + z + 3 = 0$ is

$\frac{x - 1}{2} = \frac{y - 3}{-1} = \frac{z - 4}{1} = \frac{-2(2 - 3 + 4 + 3)}{4 + 1 + 1}$

hence image of A is $A'(-3, 5, 2)$

similarly image of B is $B'(0, 6, -3)$

So the line joining $A', B'$ is

$\frac{x + 3}{3} = \frac{y - 5}{1} = \frac{z - 2}{-5}$


---

## Q39 · Application of Derivatives · OK · PDF page 15

If $x = -1$ and $x = 2$ are extreme points of $f(x) = \alpha\log|x| + \beta x^2 + x$ then :

- **(A)** $\alpha = 2, \beta = \frac{1}{2}$
- **(B)** $\alpha = -6, \beta = \frac{1}{2}$
- **(C)** $\alpha = -6, \beta = -\frac{1}{2}$
- **(D)** $\alpha = 2, \beta = -\frac{1}{2}$ ✅

**Answer:** D

**Solution:**

$f(x) = \alpha\ln|x| + \beta x^2 + x$

$f'(x) = \frac{\alpha}{x} + 2\beta x + 1$

at point of extreme $f'(x) = 0$

so $f'(2) = 0$ \& $f'(-1) = 0$

$\Rightarrow \frac{\alpha}{2} + 4\beta + 1 = 0$ \& $-\alpha - 2\beta + 1 = 0$

$\Rightarrow \alpha + 8\beta + 2 = 0$ \& $\alpha + 2\beta - 1 = 0$

$\Rightarrow \alpha + 8\beta = -2$ $\ldots(1)$ \& $\alpha + 2\beta = 1$ $\ldots(2)$

by solving equation (1) \& (2)

$\beta = -\frac{1}{2}$ and $\alpha = 2$


---

## Q40 · Complex Numbers and Quadratic Equations · OK · PDF page 15

If $a \in R$ and the equation

$-3(x - [x])^2 + 2(x - [x]) + a^2 = 0$ (where $[x]$ denotes the greatest integer $\le x$) has no integral solution, then all possible values of $a$ lie in the interval :

- **(A)** $(-\infty, -2) \cup (2, \infty)$
- **(B)** $(-1, 0) \cup (0, 1)$ ✅
- **(C)** $(1, 2)$
- **(D)** $(-2, -1)$

**Answer:** B

> ⚠️ The question says the equation has no integral solution, while the working takes the equation to have a solution in (0, 1) (non-integral); the answer key (option 2) agrees with the working.

**Solution:**

$-3(x - [x])^2 + 2(x - [x]) + a^2 = 0$

$\Rightarrow 3\{x\}^2 - 2\{x\} - a^2 = 0$

let $\{x\} = t$ $\forall\ t \in (0, 1)$

since $x$ cannot be integer.

Let $f(t) = 3t^2 - 2t - a^2$

since equation has at least one solution in $(0, 1)$

So, $f(0)f(1) \lt 0$

$-a^2(1 - a^2) \lt 0$

$a^2(a^2 - 1) \lt 0$

$\Rightarrow -1 \lt a \lt 1$ and $a \neq 0$

$\Rightarrow a \in (-1, 0) \cup (0, 1)$


---

## Q41 · Conic Sections · OK · PDF page 16

Let $C$ be the circle with centre at $(1, 1)$ and radius $= 1$. If $T$ is the circle centred at $(0, y)$, passing through origin and touching the circle $C$ externally, then the radius of $T$ is equal to

- **(A)** $\frac{1}{4}$ ✅
- **(B)** $\frac{\sqrt{3}}{\sqrt{2}}$
- **(C)** $\frac{\sqrt{3}}{2}$
- **(D)** $\frac{1}{2}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2014-offline-mat-q41/1.png" alt="coordinate axes with the circle C of centre C1(1, 1) and radius r1 = 1 touching the x-axis, and a small circle with centre C2(0, y) on the y-axis passing through the origin O(0, 0) and touching the larger circle; the line C1C2 is drawn">

$C_2(0, y)$, $r_2 = y = ?$

$\because$ Both circles touch each other externally then

$C_1C_2 = (r_1 + r_2)$

$\Rightarrow \sqrt{(1 - 0)^2 + (1 - y)^2} = y + 1$

$\Rightarrow 1 + 1 + y^2 - 2y = y^2 + 1 + 2y$

$\Rightarrow 4y = 1$

$\Rightarrow y = \frac{1}{4} = r_2$


---

## Q42 · Binomial Theorem · OK · PDF page 16

If the coefficients of $x^3$ and $x^4$ in the expansion of $(1 + ax + bx^2)(1 - 2x)^{18}$ in powers of $x$ are both zero, then $(a, b)$ is equal to :

- **(A)** $\left(16, \frac{272}{3}\right)$ ✅
- **(B)** $\left(16, \frac{251}{3}\right)$
- **(C)** $\left(14, \frac{251}{3}\right)$
- **(D)** $\left(14, \frac{272}{3}\right)$

**Answer:** A

**Solution:**

$(1 + ax + bx^2)(1 - 2x)^{18}$

coefficient of $x^3$

$= -{}^{18}C_3(2)^3 + a\cdot{}^{18}C_2(2)^2 - b\cdot{}^{18}C_1(2) = 0$

$\Rightarrow -\frac{{}^{18}C_3}{{}^{18}C_2}\cdot 8 + 4a - b\cdot\frac{{}^{18}C_1}{{}^{18}C_2}(2) = 0$

$\Rightarrow -\left(\frac{16}{3}\right)\cdot 4 + 2a - b\cdot\frac{2}{17} = 0$

$\Rightarrow 51a - 3b = 544$ $\ldots(1)$

coefficient of $x^4$

$= {}^{18}C_4(2)^4 - {}^{18}C_3(2)^3\cdot a + {}^{18}C_2(2)^2 b = 0$

$\Rightarrow \frac{{}^{18}C_4}{{}^{18}C_3}\cdot(2)^2 - (2)a + \frac{{}^{18}C_2}{{}^{18}C_3}\cdot b = 0$

$\Rightarrow 15 - 2a + \frac{3}{16}b = 0$

$\Rightarrow 32a - 3b = 240$ $\ldots(2)$

from equation (1) \& (2)

$a = 16$

$b = \frac{272}{3}$


---

## Q43 · Complex Numbers and Quadratic Equations · OK · PDF page 17

If $z$ is a complex number such that $|z| \ge 2$, then the minimum value of $\left|z + \frac{1}{2}\right|$ :

- **(A)** is strictly greater than $\frac{3}{2}$ but less than $\frac{5}{2}$
- **(B)** is equal to $\frac{5}{2}$
- **(C)** lies in the interval $(1, 2)$ ✅
- **(D)** is strictly greater than $\frac{5}{2}$

**Answer:** C

**Solution:**

$|z| \ge 2$

It represents exterior of a circle having radius 2 and centre $(0, 0)$

$\left|z + \frac{1}{2}\right|_{min} = \left|z - \left(-\frac{1}{2}\right)\right|_{min}$ = minimum distance between $z$ and $-\frac{1}{2}$ $= AB = \frac{3}{2}$

<img src="images/jeemain-2014-offline-mat-q43/1.png" alt="circle of radius 2 centred at the origin O on the real axis, with the region outside it hatched; the real axis is marked at -2, -1/2 and 2, with A at the left edge of the circle and B at -1/2, and AB is drawn thick along the axis">

lies between $(1, 2)$


---

## Q44 · Integrals · OK · PDF page 17

The integral $\displaystyle\int\left(1 + x - \frac{1}{x}\right)e^{x + \frac{1}{x}}\,dx$ is equal to

- **(A)** $-x\,e^{x + \frac{1}{x}} + c$
- **(B)** $(x - 1)e^{x + \frac{1}{x}} + c$
- **(C)** $x\,e^{x + \frac{1}{x}} + c$ ✅
- **(D)** $(x + 1)e^{x + \frac{1}{x}} + c$

**Answer:** C

**Solution:**

$\displaystyle\int e^{x + \frac{1}{x}}\left(1 + x - \frac{1}{x}\right)dx$

$= \displaystyle\int e^{x + \frac{1}{x}}dx + \int\left(x - \frac{1}{x}\right)e^{x + \frac{1}{x}}dx$

$= \displaystyle\int e^{x + \frac{1}{x}}\cdot 1\,dx + \int\left(x - \frac{1}{x}\right)e^{x + \frac{1}{x}}dx$

$= xe^{x + \frac{1}{x}} - \displaystyle\int e^{x + \frac{1}{x}}\cdot x\left(1 - \frac{1}{x^2}\right)dx + \int\left(x - \frac{1}{x}\right)e^{x + \frac{1}{x}}dx + c$

$= xe^{x + \frac{1}{x}} - \displaystyle\int e^{x + \frac{1}{x}}\left(x - \frac{1}{x}\right)dx + \int e^{x + \frac{1}{x}}\left(x - \frac{1}{x}\right)dx + c$

$= xe^{x + \frac{1}{x}} + c$


---

## Q45 · Conic Sections · OK · PDF page 17

The slope of the line touching both the parabolas $y^2 = 4x$ and $x^2 = -32y$ is

- **(A)** $\frac{2}{3}$
- **(B)** $\frac{1}{2}$ ✅
- **(C)** $\frac{3}{2}$
- **(D)** $\frac{1}{8}$

**Answer:** B

**Solution:**

Equation of tangent to the parabola $y^2 = 4x$ is

$y = mx + \frac{1}{m}$ $\ldots$ (i)

Equation of tangent to the parabola $x^2 = -32y$ is

$y = mx + 8m^2$ $\ldots$(ii)

Comparing (i) \& (ii)

$8m^2 = \frac{1}{m} \Rightarrow m^3 = \frac{1}{8} \Rightarrow m = \frac{1}{2}$


---

## Q46 · Trigonometric Functions · OK · PDF page 18

Let $f_k(x) = \frac{1}{k}(\sin^k x + \cos^k x)$ where $x \in R$ and $k \ge 1$. Then $f_4(x) - f_6(x)$ equals :

- **(A)** $\frac{1}{12}$ ✅
- **(B)** $\frac{1}{6}$
- **(C)** $\frac{1}{3}$
- **(D)** $\frac{1}{4}$

**Answer:** A

**Solution:**

$f_4(x) - f_6(x)$

$= \frac{1}{4}(\sin^4 x + \cos^4 x) - \frac{1}{6}(\sin^6 x + \cos^6 x)$

$= \frac{1}{4}[(\sin^2 x + \cos^2 x)^2 - 2\sin^2 x\cos^2 x] - \frac{1}{6}[(\sin^2 x + \cos^2 x)^3 - 3\sin^2 x\cos^2 x(\sin^2 x + \cos^2 x)]$

$= \frac{1}{4}[1 - 2\sin^2 x\cos^2 x] - \frac{1}{6}[1 - 3\sin^2 x\cos^2 x]$

$= \frac{1}{4} - \frac{1}{6} = \frac{1}{12}$


---

## Q47 · Trigonometric Functions · OK · PDF page 18

A bird is sitting on the top of a vertical pole 20 m high and its elevation from a point O on the ground is $45^\circ$. It flies off horizontally straight away from the point O. After one second, the elevation of the bird from O is reduced to $30^\circ$. Then the speed (in m/s) of the bird is :

- **(A)** $20(\sqrt{3} - 1)$ ✅
- **(B)** $40(\sqrt{2} - 1)$
- **(C)** $40(\sqrt{3} - \sqrt{2})$
- **(D)** $20\sqrt{2}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2014-offline-mat-q47/1.png" alt="right triangle with O and the foot B of the pole 20 m apart on the ground, the bird at A on top of the pole (20 m high, OA = 20 root 2, angle 45 degrees at O); the bird flies horizontally a distance x to P, with Q below P on the ground and the angle POQ equal to 30 degrees">

$\tan 30^\circ = \frac{20}{20 + x}$

$\frac{1}{\sqrt{3}} = \frac{20}{20 + x}$

$x = 20(\sqrt{3} - 1)$

Velocity $= \frac{x}{1}$ m/sec $= 20(\sqrt{3} - 1)$ m/sec


---

## Q48 · Vector Algebra · OK · PDF page 19

If $\left[\vec{a}\times\vec{b}\quad \vec{b}\times\vec{c}\quad \vec{c}\times\vec{a}\right] = \lambda\left[\vec{a}\ \vec{b}\ \vec{c}\right]^2$ then $\lambda$ is equal to :

- **(A)** $1$ ✅
- **(B)** $2$
- **(C)** $3$
- **(D)** $0$

**Answer:** A

**Solution:**

$\left[\vec{a}\times\vec{b}\quad \vec{b}\times\vec{c}\quad \vec{c}\times\vec{a}\right]$

Let $\vec{a}\times\vec{b} = \vec{p}$, $\vec{b}\times\vec{c} = \vec{q}$, $\vec{c}\times\vec{a} = \vec{r}$

$\Rightarrow [\vec{p}\ \vec{q}\ \vec{r}] = \vec{p}\cdot(\vec{q}\times\vec{r})$

$= \vec{p}\cdot\{\vec{q}\times(\vec{c}\times\vec{a})\}$

$= \vec{p}\cdot\{\vec{c}(\vec{q}\cdot\vec{a}) - \vec{a}(\vec{q}\cdot\vec{c})\}$

$= (\vec{p}\cdot\vec{c})(\vec{q}\cdot\vec{a}) - (\vec{p}\cdot\vec{a})(\vec{q}\cdot\vec{c})$

$= \{(\vec{a}\times\vec{b})\cdot\vec{c}\}\{(\vec{b}\times\vec{c})\cdot\vec{a}\} - \{(\vec{a}\times\vec{b})\cdot\vec{a}\}\{(\vec{b}\times\vec{c})\cdot\vec{c}\}$

$= [\vec{a}\ \vec{b}\ \vec{c}]^2 \Rightarrow \lambda = 1$ $\{\text{as } [\vec{a}\ \vec{b}\ \vec{a}] = 0\}$


---

## Q49 · Probability · OK · PDF page 19

Let $A$ and $B$ be two events such that $P(\overline{A\cup B}) = \frac{1}{6}$, $P(A\cap B) = \frac{1}{4}$ and $P(\overline{A}) = \frac{1}{4}$, where $\overline{A}$ stands for the complement of the event $A$. Then the events $A$ and $B$ are :

- **(A)** independent and equally likely
- **(B)** mutually exclusive and independent
- **(C)** equally likely but not independent
- **(D)** independent but not equally likely ✅

**Answer:** D

**Solution:**

From given information

$P(A\cup B) = \frac{5}{6}$

$P(A\cap B) = \frac{1}{4}$

$P(A) = \frac{3}{4}$

Since $P(A\cup B) = P(A) + P(B) - P(A\cap B)$

$\frac{5}{6} = \frac{3}{4} + P(B) - \frac{1}{4}$

$P(B) = \frac{5}{6} + \frac{1}{4} - \frac{3}{4} = \frac{10 + 3 - 9}{12} = \frac{4}{12} = \frac{1}{3}$

$P(A\cap B) = \frac{1}{4}$

$P(A).P(B) = \frac{3}{4}\cdot\frac{1}{3} = \frac{1}{4}$

$\Rightarrow P(A\cap B) = P(A)\times P(B)$

$P(A) \neq P(B)$

$\therefore$ Independent but not equally likely.


---

## Q50 · Conic Sections · OK · PDF page 20

The locus of the foot of perpendicular drawn from the centre of the ellipse $x^2 + 3y^2 = 6$ on any tangent to it is :

- **(A)** $(x^2 + y^2)^2 = 6x^2 - 2y^2$
- **(B)** $(x^2 - y^2)^2 = 6x^2 + 2y^2$
- **(C)** $(x^2 - y^2)^2 = 6x^2 - 2y^2$
- **(D)** $(x^2 + y^2)^2 = 6x^2 + 2y^2$ ✅

**Answer:** D

**Solution:**

$\frac{x^2}{6} + \frac{y^2}{2} = 1$ $\ldots(1)$

Point M is the foot of the perpendicular which is drawn from the centre of the ellipse on any tangent.

<img src="images/jeemain-2014-offline-mat-q50/1.png" alt="ellipse centred at C(0, 0) with a tangent line touching it at P and meeting the y-axis at B and the x-axis at A; M(h, k) is the foot of the perpendicular from C to the tangent">

$\because m_1 =$ slope of line $CM = \frac{k}{h}$

$m_2 =$ slope of line $PM = \frac{-1}{m_1} = \frac{-h}{k}$

Equation of line PM is

$y - k = \frac{-h}{k}(x - h)$

$y = \left(\frac{-h}{k}\right)x + \frac{h^2}{k} + k$ $\ldots(2)$

Now, line (2) touches the ellipse (1), then $c^2 = a^2m_2^2 + b^2$

$\left(\frac{h^2 + k^2}{k}\right)^2 = 6\left(\frac{-h}{k}\right)^2 + 2$

$\because a^2 = 6, b^2 = 2$

$\therefore$ Locus of point M is $(x^2 + y^2)^2 = 6x^2 + 2y^2$


---

## Q51 · Continuity and Differentiability · OK · PDF page 20

If $f$ and $g$ are differentiable functions in $[0, 1]$ satisfying $f(0) = 2 = g(1)$, $g(0) = 0$ and $f(1) = 6$, then for some $c \in\ ]0, 1[$ :

- **(A)** $f'(c) = 2g'(c)$ ✅
- **(B)** $2f'(c) = g'(c)$
- **(C)** $2f'(c) = 3g'(c)$
- **(D)** $f'(c) = g'(c)$

**Answer:** A

**Solution:**

Let $f'(x) = k\,g'(x)$ $\ldots(1)$

Integrate it $f(x) = k\,g(x) + c$ $\ldots(2)$

at $x = 0$, $f(0) = 2$ and $g(0) = 0$

from (2) $f(0) = k\,g(0) + c$

$2 = 0 + c \Rightarrow c = 2$

from (2) $f(x) = k\,g(x) + 2$

at $x = 1$, $f(1) = k\,g(1) + 2$

$6 = k\cdot 2 + 2 \Rightarrow 2k = 4$, $k = 2$

Now from equation (1), $f'(x) = 2g'(x)$

Correct answer is (1)

Note : This question can be solved by the application of LMVT.

Consider the function $\phi(x) = f(x) - 2g(x)$, for $x \in [0, 1]$

since $f$ and $g$ are differentiable functions in $[0, 1]$, hence $\phi(x)$ is also differentiable.

According to LMVT

$\phi'(c) = \frac{\phi(1) - \phi(0)}{1 - 0}$

$f'(c) - 2g'(c) = \frac{(f(1) - 2g(1)) - (f(0) - 2g(0))}{1 - 0}$

$f'(c) - 2g'(c) = \frac{(6 - 2\times 2) - (2 - 0)}{1 - 0}$

$f'(c) - 2g'(c) = 0$

$f'(c) = 2g'(c)$


---

## Q52 · Sequences and Series · OK · PDF page 21

Three positive numbers form an increasing G.P. If the middle term in this G.P. is doubled, the new numbers are in A.P. Then the common ratio of the G.P. is :

- **(A)** $2 + \sqrt{3}$ ✅
- **(B)** $\sqrt{2} + \sqrt{3}$
- **(C)** $3 + \sqrt{2}$
- **(D)** $2 - \sqrt{3}$

**Answer:** A

**Solution:**

Let the three numbers are $a, ar, ar^2$ are in G.P. where $a > 0$ and $r > 1$

($\because$ no.'s are positive and in increasing G.P.)

Now $a, 2ar, ar^2$ are in A.P. (given)

So $4ar = a + ar^2$

$\Rightarrow r^2 - 4r + 1 = 0$

$\Rightarrow r = \frac{4 \pm \sqrt{12}}{2}$

$\Rightarrow r = 2 \pm \sqrt{3}$

Since $r > 1$

So $r = 2 + \sqrt{3}$


---

## Q53 · Continuity and Differentiability · OK · PDF page 21

If $g$ is the inverse of a function $f$ and $f'(x) = \frac{1}{1 + x^5}$, then $g'(x)$ is equal to :

- **(A)** $1 + \{g(x)\}^5$ ✅
- **(B)** $1 + x^5$
- **(C)** $5x^4$
- **(D)** $\frac{1}{1 + \{g(x)\}^5}$

**Answer:** A

**Solution:**

$g(x) = f^{-1}(x)$

$f\{g(x)\} = x$

$f'\{g(x)\}\,g'(x) = 1$

$g'(x) = \frac{1}{f'\{g(x)\}}$

as $f'(x) = \frac{1}{1 + x^5}$

So $g'(x) = 1 + \{g(x)\}^5$


---

## Q54 · Straight Lines · OK · PDF page 22

Let $a, b, c$ and $d$ be non-zero numbers. If the point of intersection of the lines $4ax + 2ay + c = 0$ and $5bx + 2by + d = 0$ lies in the fourth quadrant and is equidistant from the two axes then :

- **(A)** $3bc + 2ad = 0$
- **(B)** $2bc - 3ad = 0$
- **(C)** $2bc + 3ad = 0$
- **(D)** $3bc - 2ad = 0$ ✅

**Answer:** D

**Solution:**

$4ax + 2ay + c = 0$

$5bx + 2by + d = 0$

Point of intersection of these lines is

$(x, y) \equiv \left(\frac{2(ad - bc)}{-2ab}, \frac{5bc - 4ad}{-2ab}\right)$

Since point lies in $4^{th}$ quadrant and also equidistant from both the axes. So $x = -y$

$\frac{ad - bc}{-ab} = \frac{5bc - 4ad}{2ab}$

$\Rightarrow 2ad - 2bc = -5bc + 4ad$

$\Rightarrow 3bc - 2ad = 0$


---

## Q55 · Determinants · OK · PDF page 22

If $\alpha, \beta \neq 0$, and $f(n) = \alpha^n + \beta^n$ and

$\begin{vmatrix} 3 & 1 + f(1) & 1 + f(2) \\ 1 + f(1) & 1 + f(2) & 1 + f(3) \\ 1 + f(2) & 1 + f(3) & 1 + f(4) \end{vmatrix} = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2$, then $K$ is equal to -

- **(A)** $-1$
- **(B)** $\alpha\beta$
- **(C)** $\frac{1}{\alpha\beta}$
- **(D)** $1$ ✅

**Answer:** D

**Solution:**

$f(n) = \alpha^n + \beta^n$

$\begin{vmatrix} 3 & 1 + \alpha + \beta & 1 + \alpha^2 + \beta^2 \\ 1 + \alpha + \beta & 1 + \alpha^2 + \beta^2 & 1 + \alpha^3 + \beta^3 \\ 1 + \alpha^2 + \beta^2 & 1 + \alpha^3 + \beta^3 & 1 + \alpha^4 + \beta^4 \end{vmatrix} = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2$

$\begin{vmatrix} 1 & 1 & 1 \\ 1 & \alpha & \beta \\ 1 & \alpha^2 & \beta^2 \end{vmatrix}\cdot\begin{vmatrix} 1 & 1 & 1 \\ 1 & \alpha & \alpha^2 \\ 1 & \beta & \beta^2 \end{vmatrix} = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2$

$\begin{vmatrix} 0 & 0 & 1 \\ 1 - \alpha & \alpha - \beta & \beta \\ 1 - \alpha^2 & \alpha^2 - \beta^2 & \beta^2 \end{vmatrix}^2 = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2$

$(1 - \alpha)^2(\alpha - \beta)^2\begin{vmatrix} 1 & 1 \\ 1 + \alpha & \alpha + \beta \end{vmatrix}^2 = K(1 - \alpha)^2(1 - \beta)^2(\alpha - \beta)^2$

$(\beta - 1)^2 = K(1 - \beta)^2 \Rightarrow K = 1$


---

## Q56 · Integrals · OK · PDF page 22

The integral

$\displaystyle\int_0^\pi\sqrt{1 + 4\sin^2\frac{x}{2} - 4\sin\frac{x}{2}}\,dx$ equals :

- **(A)** $4\sqrt{3} - 4 - \frac{\pi}{3}$ ✅
- **(B)** $\pi - 4$
- **(C)** $\frac{2\pi}{3} - 4 - 4\sqrt{3}$
- **(D)** $4\sqrt{3} - 4$

**Answer:** A

**Solution:**

$I = \displaystyle\int_0^\pi\sqrt{1 + 4\sin^2\frac{x}{2} - 4\sin\frac{x}{2}}\,dx$

$= \displaystyle\int_0^\pi\sqrt{\left(2\sin\frac{x}{2} - 1\right)^2}\,dx = \int_0^\pi\left|2\sin\frac{x}{2} - 1\right|dx$

Let $\frac{x}{2} = t$

$\therefore dx = 2\,dt$

So $I = 2\displaystyle\int_0^{\pi/2}|2\sin t - 1|\,dt$

$= 2\left[\displaystyle\int_0^{\pi/6}(1 - 2\sin t)\,dt + \int_{\pi/6}^{\pi/2}(2\sin t - 1)\,dt\right]$

$= 2\left[(t + 2\cos t)_0^{\pi/6} + (-2\cos t - t)_{\pi/6}^{\pi/2}\right]$

$= 2\left[\frac{\pi}{6} + \sqrt{3} - 0 - 2 + 0 - \frac{\pi}{2} + \sqrt{3} + \frac{\pi}{6}\right]$

$= 2\left[2\sqrt{3} - 2 - \frac{\pi}{6}\right]$

$= 4\sqrt{3} - 4 - \frac{\pi}{3}$


---

## Q57 · Sequences and Series · OK · PDF page 22

If $(10)^9 + 2(11)^1(10)^8 + 3(11)^2(10)^7 + \ldots + 10(11)^9 = k(10)^9$, then $k$ is equal to :

- **(A)** $110$
- **(B)** $\frac{121}{10}$
- **(C)** $\frac{441}{100}$
- **(D)** $100$ ✅

**Answer:** D

**Solution:**

$S = 10^9 + 2(11)(10)^8 + 3(11)^2(10)^7 + \ldots + 10(11)^9$

$\frac{11}{10}S = (11)(10)^8 + 2(11)^2(10)^7 + \ldots + 9(11)^9 + (11)^{10}$

Subtracting,

$-\frac{S}{10} = \left[10^9 + (11)(10)^8 + (11)^2(10)^7 + \ldots + (11)^9\right] - (11)^{10}$

G.P. (10 terms)

$-\frac{S}{10} = \frac{10^9\left[1 - \left(\frac{11}{10}\right)^{10}\right]}{1 - \frac{11}{10}} - (11)^{10}$

$-\frac{S}{10} = \left[-(10)^{10} + (11)^{10}\right] - (11)^{10}$

$S = 10^{11} = k\cdot 10^9$

$\Rightarrow k = 100$


---

## Q58 · Three Dimensional Geometry · OK · PDF page 23

The angle between the lines whose direction cosines satisfy the equations $\ell + m + n = 0$ and $\ell^2 = m^2 + n^2$ is -

- **(A)** $\frac{\pi}{2}$
- **(B)** $\frac{\pi}{3}$ ✅
- **(C)** $\frac{\pi}{4}$
- **(D)** $\frac{\pi}{6}$

**Answer:** B

**Solution:**

Given

$\ell + m + n = 0$ $\ldots(1)$

$\ell^2 = m^2 + n^2$ $\ldots(2)$

Using (1) in (2), we get $(m + n)^2 = m^2 + n^2$

$2mn = 0 \Rightarrow mn = 0$

If $m = 0$, $\ell + n = 0 \Rightarrow \ell = -n$; DR's be $\langle 1, 0, -1\rangle$

Again if $n = 0$, $\ell + m = 0 \Rightarrow \ell = -m$; DR's be $\langle 1, -1, 0\rangle$

Required angle, $\cos\theta = \frac{1}{2}$

$\theta = \frac{\pi}{3}$


---

## Q59 · Statistics · OK · PDF page 23

The variance of first 50 even natural numbers is:

- **(A)** $\frac{437}{4}$
- **(B)** $\frac{833}{4}$
- **(C)** $833$ ✅
- **(D)** $437$

**Answer:** C

**Solution:**

$\bar{x} = \frac{2 + 4 + 6 + \ldots + 100}{50} = \frac{2\times 50\times 51}{2\times 50} = 51$

$\sigma^2 = \frac{1}{n}\sum x_i^2 - (\bar{x})^2$

$\sigma^2 = \frac{1}{50}(2^2 + 4^2 + 6^2 + \ldots + 100^2) - (51)^2$

$\sigma^2 = \frac{1}{50}\times 4(1^2 + 2^2 + \ldots + 50^2) - (51)^2$

$\sigma^2 = \frac{1}{50}\times 4\times\frac{50\times 51\times 101}{6} - (51)^2$

$\sigma^2 = 17\times 202 - 2601$

$= 833$


---

## Q60 · Sets · OK · PDF page 24

If $X = \{4^n - 3n - 1 : n \in N\}$ and $Y = \{9(n - 1) : n \in N\}$, where $N$ is the set of natural numbers, then $X \cup Y$ is equal to :

- **(A)** $Y$ ✅
- **(B)** $N$
- **(C)** $Y - X$
- **(D)** $X$

**Answer:** A

**Solution:**

$X = \{4^n - 3n - 1 : n \in N\}$

$X = \{(1 + 3)^n - 3n - 1 : n \in N\}$

$X = \{(1 + 3n + {}^nC_2(3)^2 + {}^nC_3(3)^3 + \ldots) - 3n - 1 : n \in N\}$

$X = \{9.k : k \text{ is some natural no.}\}$

$X$ is set of multiple of 9 (but not all)

$Y = \{9(n - 1) : n \in N\}$

$Y = \{0, 9, 18, \ldots\}$

$Y$ is set of whole no. multiple of 9

$\Rightarrow X\cup Y = Y$ ($\because X$ is subset of $Y$)
