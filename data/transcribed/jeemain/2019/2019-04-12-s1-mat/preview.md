# 12 Apr 2019 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-12-s1/careerpoint_que_1733380871.pdf`


---

## Q1 · Integrals · OK · PDF page 31

The integral $\displaystyle\int \frac{2x^3 - 1}{x^4 + x}\,dx$ is equal to :

(Here C is a constant of integration)

- **(A)** $\log_e\left|\dfrac{x^3 + 1}{x^2}\right| + C$
- **(B)** $\dfrac{1}{2}\log_e\left|\dfrac{x^3 + 1}{x^2}\right| + C$
- **(C)** $\log_e\left|\dfrac{x^3 + 1}{x}\right| + C$ ✅
- **(D)** $\dfrac{1}{2}\log_e\dfrac{(x^3 + 1)^2}{|x^3|} + C$

**Answer:** C

**Solution:**

$\displaystyle\int \frac{2x^3 - 1}{x^4 + x}\,dx$

$\Rightarrow \displaystyle\int \frac{(4x^3 + 1) - (2x^3 + 2)}{x^4 + x}\,dx$

$\Rightarrow \displaystyle\int \frac{4x^3 + 1}{x^4 + x}\,dx - 2\int \frac{1}{x}\,dx$

$x^4 + x = t \Rightarrow (4x^3 + 1)\,dx = dt$

$\Rightarrow \displaystyle\int \frac{dt}{t} - 2\int \frac{1}{x}\,dx$

$\Rightarrow \ln|t| - 2\ln x + C$

$\Rightarrow \ln\left|\dfrac{x^4 + x}{x^2}\right| + C \Rightarrow \ln\left|\dfrac{x^3 + 1}{x}\right| + C$


---

## Q2 · Relations and Functions · OK · PDF page 31

For $x \in (0, 3/2)$, let $f(x) = \sqrt{x}$, $g(x) = \tan x$ and $h(x) = \dfrac{1 - x^2}{1 + x^2}$. If $\phi(x) = ((h \circ f) \circ g)(x)$, then $\phi\left(\dfrac{\pi}{3}\right)$ is equal to :

- **(A)** $\tan\dfrac{7\pi}{12}$
- **(B)** $\tan\dfrac{11\pi}{12}$ ✅
- **(C)** $\tan\dfrac{\pi}{12}$
- **(D)** $\tan\dfrac{5\pi}{12}$

**Answer:** B

**Solution:**

$\phi(x) = [(h \circ f) \circ g](x)$

$(h \circ f)(x) = \dfrac{1 - x}{1 + x}$

$(h \circ f) \circ g(x) = \dfrac{1 - \tan x}{1 + \tan x}$

$\phi\left(\dfrac{\pi}{3}\right) = \dfrac{1 - \tan\frac{\pi}{3}}{1 + \tan\left(\frac{\pi}{3}\right)}$

$\phi\left(\dfrac{\pi}{3}\right) = \tan\left(\dfrac{\pi}{4} - \dfrac{\pi}{3}\right) = \tan\left(\dfrac{11\pi}{12}\right)$


---

## Q3 · Conic Sections · OK · PDF page 32

Let P be the point of intersection of the common tangents to the parabola $y^2 = 12x$ and the hyperbola $8x^2 - y^2 = 8$. If S and S' denote the foci of the hyperbola where S lies on the positive x-axis then P divides SS' in a ratio :

- **(A)** 14 : 13
- **(B)** 13 : 11
- **(C)** 5 : 4 ✅
- **(D)** 2 : 1

**Answer:** C

**Solution:**

$C_1 : y^2 = 12x$

$C_2 : x^2 - \dfrac{y^2}{8} = 1$

Tangent of $C_1 : y = mx + \dfrac{3}{m}$

$C_2 : y = mx \pm \sqrt{1(m^2) - 8}$

Both same $\Rightarrow \left(\dfrac{3}{m}\right)^2 = m^2 - 8$

$9 = m^2(m^2 - 8)$

let $m^2 = t$

$\Rightarrow t(t - 8) = 9$

$\Rightarrow t^2 - 8t - 9 = 0$

$\Rightarrow (t - 9)(t + 1) = 0$

$m^2 = 9$

$\Rightarrow m = -3, 3$

common tangent $y = 3x + 1$

$y = -3x - 1$

P intersection of tangents $P\left(-\dfrac{1}{3}, 0\right)$

foci of hyperbola $a = 1, b = 2\sqrt{2}$

$8 = 1(e^2 - 1) \Rightarrow e = 3$

is $S(3, 0), S'(-3, 0)$

<img src="images/jeemain-2019-04-12-s1-mat-q3/1.png" alt="the segment from S(3, 0) on the left to S'(-3, 0) on the right with the point P(-1/3, 0) between them, the part SP marked k and the part PS' marked 1">

$-\dfrac{1}{3} = \dfrac{-3k + 3}{k + 1}$

$\Rightarrow k = 5 : 4$


---

## Q4 · Integrals · OK · PDF page 33

If $\displaystyle\int_0^{\pi/2} \frac{\cot x}{\cot x + \operatorname{cosec} x}\,dx = m(\pi + n)$, then $m \cdot n$ is equal to

- **(A)** $-1$ ✅
- **(B)** 1
- **(C)** $-\dfrac{1}{2}$
- **(D)** $\dfrac{1}{2}$

**Answer:** A

**Solution:**

$I = \displaystyle\int_0^{\pi/2} \frac{\cot x}{\cot x + \operatorname{cosec} x}\,dx$

$I = \displaystyle\int_0^{\pi/2} \frac{\cos x}{1 + \cos x}\,dx = \int_0^{\pi/2} \frac{2\cos^2\frac{x}{2} - 1}{2\cos^2\frac{x}{2}}\,dx$

$I = \displaystyle\int_0^{\pi/2} \left(1 - \frac{1}{2}\sec^2\frac{x}{2}\right)dx$

$I = \left[x - \dfrac{2}{2}\tan\left(\dfrac{x}{2}\right)\right]_0^{\pi/2}$

$\Rightarrow \left(\dfrac{\pi}{2} - 1\right) = \dfrac{(\pi - 2)}{2}$

$m = \dfrac{1}{2}, n = -2$

$m \cdot n = -1$


---

## Q5 · Sequences and Series · OK · PDF page 33

If $\alpha$ and $\beta$ are the roots of the equation $375x^2 - 25x - 2 = 0$, then $\displaystyle\lim_{n \to \infty} \sum_{r=1}^{n} \alpha^r + \lim_{n \to \infty} \sum_{r=1}^{n} \beta^r$ is equal to :

- **(A)** $\dfrac{7}{116}$
- **(B)** $\dfrac{29}{358}$
- **(C)** $\dfrac{1}{12}$ ✅
- **(D)** $\dfrac{21}{346}$

**Answer:** C

**Solution:**

$\alpha + \beta = \dfrac{25}{375}$

$\alpha\beta = \dfrac{-2}{375}$

$\alpha$ & $\beta \in (-1, 1)$, then

$\displaystyle\lim_{n \to \infty} \sum_{r=1}^{n} (\alpha^r + \beta^r)$

$\Rightarrow \alpha + \alpha^2 + \ldots$ infinite $+ \beta + \beta^2 + \ldots$ infinite

$\Rightarrow \dfrac{\alpha}{1 - \alpha} + \dfrac{\beta}{1 - \beta}$

$\Rightarrow \dfrac{\alpha(1 - \beta) + \beta(1 - \alpha)}{(1 - \alpha)(1 - \beta)} = \dfrac{1}{12}$


---

## Q6 · Trigonometric Functions · OK · PDF page 34

The number of solutions of the equation $1 + \sin^4 x = \cos^2 3x$, $x \in \left[-\dfrac{5\pi}{2}, \dfrac{5\pi}{2}\right]$ is :

- **(A)** 5 ✅
- **(B)** 3
- **(C)** 7
- **(D)** 4

**Answer:** A

**Solution:**

$1 + \sin^4 x = \cos^2 3x$; $x \in \left[-\dfrac{5\pi}{2}, \dfrac{5\pi}{2}\right]$

$\Rightarrow$ L.H.S. $\geq 1$

R.H.S. $\leq 1$

Both satisfy when

L.H.S. = R.H.S. = 1

$\sin^4 x = 0$; $\cos^2 3x = 1$

$x = -2\pi, -\pi, 0, \pi, 2\pi$ total 5 solution


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 34

The equation $|z - i| = |z - 1|$, $i = \sqrt{-1}$, represents :

- **(A)** a circle of radius 1.
- **(B)** the line through the origin with slope – 1
- **(C)** a circle of radius $\dfrac{1}{2}$.
- **(D)** the line through the origin with slope 1. ✅

**Answer:** D

**Solution:**

$|z - i| = |z - 1|$

$z = x + iy$

$|x + i(y - 1)| = |(x - 1) + iy|$

$\Rightarrow x^2 + (y - 1)^2 = (x - 1)^2 + y^2$

$\Rightarrow y = x$ straight line having slope (+)ve 1, pass origin (0, 0)


---

## Q8 · Continuity and Differentiability · OK · PDF page 34

If $e^y + xy = e$, the ordered pair $\left(\dfrac{dy}{dx}, \dfrac{d^2y}{dx^2}\right)$ at $x = 0$ is equal to :

- **(A)** $\left(\dfrac{-1}{e}, \dfrac{1}{e^2}\right)$ ✅
- **(B)** $\left(\dfrac{1}{e}, -\dfrac{1}{e^2}\right)$
- **(C)** $\left(\dfrac{1}{e}, \dfrac{1}{e^2}\right)$
- **(D)** $\left(-\dfrac{1}{e}, -\dfrac{1}{e^2}\right)$

**Answer:** A

**Solution:**

$e^y + xy = e$

at $x = 0$; $e^y + 0 = e$

$y = 1$, $y(0) = 1$

diff. w.r.t. x

$e^y \cdot y_1 + xy_1 + y = 0$

$e^{(1)} \cdot y_1 + 0 + 1 = 0$

$y_1 = -1/e$ at $x = 0$

diff again w.r.t. to x

$e^y \cdot y_2 + y_1 e^y \cdot y_1 + xy_2 + y_1 + y_1 = 0$

at $x = 0$

$\Rightarrow e^{(1)}(y_2) + \left(\dfrac{-1}{e}\right)^2 e^1 + 0 \cdot y_2 + 2\left(\dfrac{-1}{e}\right) = 0$

$y_2 = 1/e^2$, $x = 0$

$\left(\dfrac{-1}{e}, \dfrac{1}{e^2}\right)$


---

## Q9 · Permutations and Combinations · OK · PDF page 35

The number of ways of choosing 10 objects out of 31 objects of which 10 are identical and the remaining 21 are distinct, is :

- **(A)** $2^{20} - 1$
- **(B)** $2^{20}$ ✅
- **(C)** $2^{21}$
- **(D)** $2^{20} + 1$

**Answer:** B

**Solution:**

total 31 $\Rightarrow$ 21 distinct & 10 identical

$S = {}^{21}C_{10} + {}^{21}C_9(1) + {}^{21}C_8(1) + {}^{21}C_7 + {}^{21}C_6 \ldots\ldots {}^{21}C_0(1)$

$S = {}^{21}C_{11} + {}^{21}C_{12} + {}^{21}C_{13} \ldots\ldots {}^{21}C_{21}$

$2S = 2^{21}$

$S = 2^{20}$


---

## Q10 · Relations and Functions · OK · PDF page 35

For $x \in R$, let $[x]$ denote the greatest integer $\leq x$, then the sum of the series

$\left[-\dfrac{1}{3}\right] + \left[-\dfrac{1}{3} - \dfrac{1}{100}\right] + \left[-\dfrac{1}{3} - \dfrac{2}{100}\right] + \ldots + \left[-\dfrac{1}{3} - \dfrac{99}{100}\right]$ is :

- **(A)** $-153$
- **(B)** $-135$
- **(C)** $-133$ ✅
- **(D)** $-131$

**Answer:** C

**Solution:**

$\left[-\dfrac{1}{3}\right] + \left[-\dfrac{1}{3} - \dfrac{1}{100}\right] + \ldots + \left[-\dfrac{1}{3} - \dfrac{66}{100}\right]$ $= -1$ (67 times)

$+ \left[-\dfrac{1}{3} - \dfrac{67}{100}\right] + \left[-\dfrac{1}{3} - \dfrac{68}{100}\right] + \ldots + \left[-\dfrac{1}{3} - \dfrac{99}{100}\right]$ $= -2$ (33 times)

$= -67 - 66 = -133$


---

## Q11 · Application of Derivatives · OK · PDF page 35

If m is the minimum value of k for which the function $f(x) = x\sqrt{kx - x^2}$ is increasing in the interval [0, 3] and M is the maximum value of f in [0, 3] when $k = m$, then the ordered pair (m, M) is equal to :

- **(A)** $(5, 3\sqrt{6})$
- **(B)** $(4, 3\sqrt{3})$ ✅
- **(C)** $(4, 3\sqrt{2})$
- **(D)** $(3, 3\sqrt{3})$

**Answer:** B

**Solution:**

$f(x)\uparrow : f'(x) \geq 0$; & $f(x_1) \leq f(x_2)$, $x \in [0, 3]$

$\Rightarrow f(0) \leq f(3)$

$0 \leq 3\sqrt{3k - 9}$

$k \geq 3$

$f'(x) = \dfrac{x(k - 2x)}{2\sqrt{kx - x^2}} + \sqrt{kx - x^2}$

$= \dfrac{x(k - 2x) + 2(kx - x^2)}{2\sqrt{kx - x^2}} \geq 0$

$= \dfrac{3kx - 4x^2}{2\sqrt{kx - x^2}} \geq 0$

& $kx - x^2 \geq 0$

$3kx - 4x^2 \geq 0$

$x(3k - 4x) \geq 0$, $x \in [0, 3]$

$x(4x - 3k) \leq 0$

$k \geq 4$

$k = 4 \Rightarrow$ minimum value of k

$m = 4$

$f(3) = M = 3\sqrt{4(3) - 9} = 3\sqrt{3}$

$M = 3\sqrt{3}$

$(m, M) = (4, 3\sqrt{3})$


---

## Q12 · Conic Sections · OK · PDF page 36

If the angle of intersection at a point where the two circles with radii 5 cm and 12 cm intersect is $90^\circ$, then the length (in cm) of their common chord is :

- **(A)** $\dfrac{13}{5}$
- **(B)** $\dfrac{60}{13}$
- **(C)** $\dfrac{120}{13}$ ✅
- **(D)** $\dfrac{13}{2}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2019-04-12-s1-mat-q12/1.png" alt="two intersecting circles with centres C1 and C2 and common chord AB meeting the line of centres at D; AC1 = 5, AC2 = 12, C1C2 = 13, and the angle at C1 in triangle AC1C2 is marked theta">

$\Delta AC_1C_2$

$\tan\theta = \dfrac{12}{5} \Rightarrow \sin\theta = \dfrac{12}{13}$ $\ldots\ldots$(i)

$\Delta ACD$:

$\sin\theta = \dfrac{AB/2}{5}$ $\ldots\ldots$(ii)

(i) & (ii)

$\Rightarrow \dfrac{AB}{2.5} = \dfrac{12}{13}$

$AB = \dfrac{120}{13}$


---

## Q13 · Binomial Theorem · OK · PDF page 36

The coefficient of $x^{18}$ in the product $(1 + x)(1 - x)^{10}(1 + x + x^2)^9$ is :

- **(A)** 126
- **(B)** $-84$
- **(C)** $-126$
- **(D)** 84 ✅

**Answer:** D

**Solution:**

coefficient of $x^{18}$

$(1 + x)(1 - x)^{10}(1 + x + x^2)^9$

$\Rightarrow (1 + x)(1 - x)(1 - x)^9(1 + x + x^2)^9$

$\Rightarrow (1 - x^2)(1 - x^3)^9$

$\Rightarrow (1 - x^2)\left[{}^9C_r(-1)^r(x^{3r})\right]$

$\Rightarrow {}^9C_r(-1)^r x^{3r} - {}^9C_r(-1)^r x^{3r+2}$

for $x^{18}$: $3r = 18$, $r = 6$; $3r + 2 = 18$, r not possible

then coefficient of $x^{18}$ is ${}^9C_6(-1)^6 = 84$


---

## Q14 · Differential Equations · OK · PDF page 37

Consider the differential equation, $y^2\,dx + \left(x - \dfrac{1}{y}\right)dy = 0$. If value of y is 1 when $x = 1$, then the value of x for which $y = 2$, is :

- **(A)** $\dfrac{3}{2} - \dfrac{1}{\sqrt{e}}$ ✅
- **(B)** $\dfrac{3}{2} - \sqrt{e}$
- **(C)** $\dfrac{1}{2} + \dfrac{1}{\sqrt{e}}$
- **(D)** $\dfrac{5}{2} + \dfrac{1}{\sqrt{e}}$

**Answer:** A

**Solution:**

$\dfrac{dx}{dy} + \dfrac{x}{y^2} = \dfrac{1}{y^3}$

I.F. $= e^{\int 1/y^2\,dy} = e^{-1/y}$

sol. $xe^{-1/y} = \displaystyle\int e^{-1/y}(1/y^3)\,dy$

$-\dfrac{1}{y} = t$

$\Rightarrow \dfrac{1}{y^2}\,dy = dt$

$xe^t = \displaystyle\int e^t(-t)\,dt$

$x \cdot e^t = -\left[t \cdot e^t - e^t\right] + c$

$x = -t + 1 + c \cdot e^{-t}$

$x = \dfrac{1}{y} + 1 + c \cdot e^{1/y}$

given $y(1) = 1$

$1 = 1 + 1 + c \cdot e^{1/1}$

$c = -e^{-1}$

$x = \dfrac{1}{y} + 1 + (-)e^{-1} \cdot e^{1/y}$

at $y = 2$

$x = \dfrac{3}{2} - \dfrac{1}{\sqrt{e}}$


---

## Q15 · Application of Integrals · OK · PDF page 38

If the area (in sq. units) of the region $\{(x, y) : y^2 \leq 4x,\ x + y \leq 1,\ x \geq 0,\ y \geq 0\}$ is $a\sqrt{2} + b$, then $a - b$ is equal to :

- **(A)** $\dfrac{8}{3}$
- **(B)** 6 ✅
- **(C)** $\dfrac{10}{3}$
- **(D)** $-\dfrac{2}{3}$

**Answer:** B

**Solution:**

$C_1 : y^2 \leq 4x$

$C_2 : x + y \leq 1$

$x \geq 0$

$y \geq 0$

<img src="images/jeemain-2019-04-12-s1-mat-q15/1.png" alt="the parabola y squared equals 4x and the line x plus y equals 1 in the first quadrant, meeting at A(2 root 2 minus 2); the line meets the y-axis at P(0, 1) and the x-axis at B(1, 0); the region under both curves is shaded">

$\Rightarrow y^2 = 4x$; $y^2 = 4(1 - y)$

$y^2 + 4y + 4 = 0$

$y = 2\sqrt{2} - 2, -2\sqrt{2} - 2$

Area : shaded region of curve OAB

$A =$ Area of $\Delta_{OBP} -$ Area of region OAP

$\Delta_{OBP} = \dfrac{1}{2} \times 1 \times 1 = \dfrac{1}{2}$

Area of OAP $= \displaystyle\int_0^{2\sqrt{2}-2} \frac{y^2}{4}\,dy + \int_{2\sqrt{2}-2}^{1} (1 - y)\,dy$

$= \dfrac{1}{12}\left[y^3\right]_0^{2\sqrt{2}-2} + \left[y - \dfrac{y^2}{2}\right]_{2\sqrt{2}-2}^{1}$

$= \dfrac{1}{12}\left[(2\sqrt{2} - 2)^3\right] + \left[\left(1 - \dfrac{1}{2}\right) - \left\{(2\sqrt{2} - 2) - \dfrac{(2\sqrt{2} - 2)^2}{2}\right\}\right]$

$= \dfrac{23}{6} - \dfrac{8}{3}\sqrt{2}$

$A = \dfrac{1}{2} - \dfrac{23}{6} + \dfrac{8\sqrt{2}}{3}$

$a = \dfrac{8}{3}, b = -\dfrac{20}{6}$

$\therefore a - b = 6$


---

## Q16 · Statistics · OK · PDF page 39

If the data $x_1, x_2, \ldots\ldots x_{10}$ is such that the mean of first four of these is 11, the mean of the remaining six is 16 and the sum of squares of all of these is 2,000 ; then the standard deviation of this data is :

- **(A)** $\sqrt{2}$
- **(B)** 2 ✅
- **(C)** $2\sqrt{2}$
- **(D)** 4

**Answer:** B

**Solution:**

$x_1 + x_2 + x_3 + x_4 = 44$

$x_5 + x_6 + \ldots\ldots + x_{10} = 96$

$\sum x_i = 140$

$\bar{x} = \dfrac{140}{10} = 14$

$\sum x_i^2 = 2000$

$SD = \sqrt{\dfrac{\sum x_i^2}{n} - \left(\dfrac{\sum x_i}{n}\right)^2}$

$= \sqrt{\dfrac{2000}{10} - \left(\dfrac{140}{10}\right)^2} = \sqrt{200 - 196} = 2$


---

## Q17 · Matrices · OK · PDF page 39

If A is a symmetric matrix and B is a skew-symmetric matrix such that $A + B = \begin{bmatrix} 2 & 3 \\ 5 & -1 \end{bmatrix}$, then AB is equal to :

- **(A)** $\begin{bmatrix} 4 & -2 \\ 1 & -4 \end{bmatrix}$
- **(B)** $\begin{bmatrix} -4 & -2 \\ -1 & 4 \end{bmatrix}$
- **(C)** $\begin{bmatrix} -4 & 2 \\ 1 & 4 \end{bmatrix}$
- **(D)** $\begin{bmatrix} 4 & -2 \\ -1 & -4 \end{bmatrix}$ ✅

**Answer:** D

**Solution:**

A is symmetric $A^T = A$

B is skew symmetry $B^T = -B$

$A + B = \begin{bmatrix} 2 & 3 \\ 5 & -1 \end{bmatrix}$ $\ldots$(i)

Transpose

$A^T + B^T = \begin{bmatrix} 2 & 5 \\ 3 & -1 \end{bmatrix}$

$A - B = \begin{bmatrix} 2 & 5 \\ 3 & -1 \end{bmatrix}$ $\ldots$(ii)

From (i) + (ii)

$A = \begin{bmatrix} 2 & 4 \\ 4 & -1 \end{bmatrix}$

From (i) – (ii)

$B = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$

then $AB = \begin{bmatrix} 4 & -2 \\ -1 & -4 \end{bmatrix}$


---

## Q18 · Conic Sections · OK · PDF page 40

If the normal to the ellipse $3x^2 + 4y^2 = 12$ at a point P on it is parallel to the line, $2x + y = 4$ and the tangent to the ellipse at P passes through Q(4, 4) then PQ is equal to :

- **(A)** $\dfrac{\sqrt{61}}{2}$
- **(B)** $\dfrac{\sqrt{221}}{2}$
- **(C)** $\dfrac{\sqrt{157}}{2}$
- **(D)** $\dfrac{5\sqrt{5}}{2}$ ✅

**Answer:** D

**Solution:**

Ellipse : $\dfrac{x^2}{4} + \dfrac{y^2}{3} = 1$

Normal at P : $(2\cos\theta, \sqrt{3}\sin\theta)$ is $2x\sec\theta - \sqrt{3}\operatorname{cosec}\theta\, y = 4 - 3 = 1$

Normal at P: $2x\sec\theta - \sqrt{3}\,y\operatorname{cosec}\theta = 1$

Slope of normal $= \dfrac{-2\sec\theta}{-\sqrt{3}\operatorname{cosec}\theta} = \dfrac{2}{\sqrt{3}}\dfrac{\sin\theta}{\cos\theta}$

Normal parallel to $2x + y = 4$

then $\dfrac{2}{\sqrt{3}}\tan\theta = -2$; $\tan\theta = -\sqrt{3}$

$\theta = \dfrac{2\pi}{3}$

Point $P\left(-1, \dfrac{3}{2}\right)$, Q(4, 4)

$PQ = \sqrt{(4 + 1)^2 + \left(4 - \dfrac{3}{2}\right)^2} = \sqrt{\dfrac{125}{4}} = \dfrac{5\sqrt{5}}{2}$


---

## Q19 · Vector Algebra · OK · PDF page 40

Let $\vec{a} = 3\hat{i} + 2\hat{j} + 2\hat{k}$ and $\vec{b} = \hat{i} + 2\hat{j} - 2\hat{k}$ be two vectors. If a vector perpendicular to both the vectors $\vec{a} + \vec{b}$ and $\vec{a} - \vec{b}$ has the magnitude 12 then one such vector is :

- **(A)** $4(2\hat{i} - 2\hat{j} - \hat{k})$ ✅
- **(B)** $4(-2\hat{i} - 2\hat{j} + \hat{k})$
- **(C)** $4(2\hat{i} + 2\hat{j} + \hat{k})$
- **(D)** $4(2\hat{i} + 2\hat{j} - \hat{k})$

**Answer:** A

**Solution:**

$\vec{a} = 3\hat{i} + 2\hat{j} + 2\hat{k}$

$\vec{b} = \hat{i} + 2\hat{j} - 2\hat{k}$

$\vec{a} + \vec{b} = 4\hat{i} + 4\hat{j}$

$\vec{a} - \vec{b} = 2\hat{i} + 4\hat{k}$

A vector $\vec{r}$ perpendicular to $(\vec{a} + \vec{b})$ & $(\vec{a} - \vec{b})$ & magnitude 12

$\vec{r} = 12 \cdot \hat{n}$

$\therefore \hat{n} = \dfrac{(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})}{|(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})|}$

$(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 4 & 4 & 0 \\ 2 & 0 & 4 \end{vmatrix}$

$= \hat{i}(16) - \hat{j}(16) + \hat{k}(-8) = 8[2\hat{i} - 2\hat{j} - \hat{k}]$

$|(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})| = 8 \cdot 3$

$\hat{n} = \dfrac{(2\hat{i} - 2\hat{j} - \hat{k})}{3}$

$\vec{r} = 4 \cdot (2\hat{i} - 2\hat{j} - \hat{k})$


---

## Q20 · Determinants · OK · PDF page 41

If $B = \begin{bmatrix} 5 & 2\alpha & 1 \\ 0 & 2 & 1 \\ \alpha & 3 & -1 \end{bmatrix}$ is the inverse of a $3 \times 3$ matrix A, then the sum of all values of $\alpha$ for which $\det(A) + 1 = 0$, is :

- **(A)** 2
- **(B)** $-1$
- **(C)** 0
- **(D)** 1 ✅

**Answer:** D

**Solution:**

If B is inverse of A then

$AB = I$

$\det(AB) = \det(I)$

$\det(A) \cdot \det(B) = 1$

Given $\det(A) = -1$

then $\det(B) = -1$

$\begin{vmatrix} 5 & 2\alpha & 1 \\ 0 & 2 & 1 \\ \alpha & 3 & -1 \end{vmatrix} = -1$

$5(-2 - 3) - 2\alpha[0 - \alpha] + 1[-2\alpha] = -1$

$2\alpha^2 - 2\alpha - 25 = -1$

$2\alpha^2 - 2\alpha - 24 = 0$

$(\alpha - 4)(\alpha + 3) = 0$; $\alpha = 4, -3$

Sum of value of $\alpha = 4 - 3 = 1$


---

## Q21 · Application of Derivatives · OK · PDF page 41

A 2 m ladder leans against a vertical wall. If the top of the ladder begins to slide down the wall at the rate 25 cm/sec, then the rate (in cm/sec.) at which the bottom of the ladder slides away from the wall on the horizontal ground when the top of the ladder is 1 m above the ground is :

- **(A)** $\dfrac{25}{3}$
- **(B)** 25
- **(C)** $25\sqrt{3}$
- **(D)** $\dfrac{25}{\sqrt{3}}$ ✅

**Answer:** D

**Solution:**

$x^2 + y^2 = 4$

Diff. w.r.t. t

$2x\dfrac{dx}{dt} + 2y\dfrac{dy}{dt} = 0$

Here the ladder is 2 m long, x is the distance of its foot from the wall, y is the height of its top, and $\dfrac{dy}{dt} = -25$ cm/s

At $y = 1$; $x = \sqrt{3}$

then $\dfrac{dx}{dt} = \dfrac{25}{\sqrt{3}}$ cm/sec


---

## Q22 · Trigonometric Functions · OK · PDF page 42

The equation $y = \sin x \sin(x + 2) - \sin^2(x + 1)$ represents a straight line lying in :

- **(A)** first, second and fourth quadrants
- **(B)** first, third and fourth quadrants
- **(C)** second and third quadrants only
- **(D)** third and fourth quadrants only ✅

**Answer:** D

**Solution:**

$y = \sin x \sin(x + 2) - \sin^2(x + 1)$

$y = \dfrac{1}{2}[2\sin x \sin(x + 2)] - \dfrac{1}{2}[2\sin^2(x + 1)]$

$y = \dfrac{1}{2}[\cos(2) - \cos(2x + 2)] - \dfrac{1}{2}[1 - \cos 2(x + 1)]$

$y = \dfrac{1}{2}[\cos 2 - 1]$

$y = (-)\dfrac{1}{2}(2)\sin^2 1$

$y = -\sin^2 1$

Graph of the line $y = -\sin^2 1$ lies in III<sup>rd</sup> & IV<sup>th</sup> quadrants


---

## Q23 · Sets · OK · PDF page 42

If the truth value of the statement $p \rightarrow (\sim q \vee r)$ is false (F), then the truth values of the statements p, q, r are respectively :

- **(A)** T, F, T
- **(B)** F, T, T
- **(C)** T, T, F ✅
- **(D)** T, F, F

**Answer:** C

**Solution:**

$p \rightarrow (\sim q \vee r)$ is false

It is true when

$p \rightarrow T$ & $(\sim q \vee r) =$ false

It will true : $\sim q$ false & r false

$\sim q \rightarrow F$ | $r \rightarrow F$

$\Rightarrow q \rightarrow T$

Truth value of p, q, r $\Rightarrow$ T, T, F


---

## Q24 · Probability · OK · PDF page 42

Let a random variable X have a binomial distribution with mean 8 and variance 4. If $P(X \leq 2) = \dfrac{k}{2^{16}}$, then k is equal to :

- **(A)** 17
- **(B)** 1
- **(C)** 137 ✅
- **(D)** 121

**Answer:** C

**Solution:**

Given : $np = 8$; $nqp = 4$

$q = \dfrac{1}{2} \Rightarrow p = \dfrac{1}{2} \Rightarrow n = 16$

$P(x \leq 2) = P(x = 0) + P(x = 1) + P(x = 2)$

$= {}^{16}C_0\left(\dfrac{1}{2}\right)^{16}\left(\dfrac{1}{2}\right)^0 + {}^{16}C_1\left(\dfrac{1}{2}\right)^{15}\left(\dfrac{1}{2}\right)^1 + {}^{16}C_2\left(\dfrac{1}{2}\right)^{14}\left(\dfrac{1}{2}\right)^2 = \left(\dfrac{1}{2}\right)^{16}[1 + 16 + 120] = \dfrac{137}{2^{16}}$

$\therefore k = 137$


---

## Q25 · Sequences and Series · OK · PDF page 43

Let $S_n$ denote the sum of the first n terms of an A.P. If $S_4 = 16$ and $S_6 = -48$, then $S_{10}$ is equal to :

- **(A)** $-320$ ✅
- **(B)** $-380$
- **(C)** $-410$
- **(D)** $-260$

**Answer:** A

> ⚠️ The printed working writes S4 = a + 3d and S6 = a + 5d (it should be S4 = 2(2a + 3d) and S6 = 3(2a + 5d), giving a = 22, d = -12); the working is kept as printed, the answer -320 is correct either way.

**Solution:**

$S_n$ = Sum of n terms of an A.P.

$S_4 = 16 = a + 3d$ $\ldots\ldots$(i)

$S_6 = -48 = a + 5d$ $\ldots\ldots$(ii)

From (i) & (ii)

$d = -32$, $a = 112$

$S_{10} = \dfrac{10}{2}[2 \cdot (112) + (10 - 1)(-32)] = 5[-64]$

$S_{10} = -320$


---

## Q26 · Limits and Derivatives · OK · PDF page 43

Let $f : R \rightarrow R$ be a continuously differentiable function such that $f(2) = 6$ and $f'(2) = \dfrac{1}{48}$. If $\displaystyle\int_6^{f(x)} 4t^3\,dt = (x - 2)g(x)$, then $\displaystyle\lim_{x \to 2} g(x)$ is equal to :

- **(A)** 18 ✅
- **(B)** 36
- **(C)** 12
- **(D)** 24

**Answer:** A

**Solution:**

$\displaystyle\int_6^{f(x)} 4t^3\,dt = (x - 2)g(x)$; $f(2) = 6$; $f'(2) = \dfrac{1}{48}$

$g(x) = \dfrac{\displaystyle\int_6^{f(x)} 4t^3\,dt}{(x - 2)}$

$\displaystyle\lim_{x \to 2} \frac{\displaystyle\int_6^{f(x)} 4t^3\,dt}{(x - 2)}$ at $x = 2$, $\dfrac{0}{0}$ form

L-hospital rule

$\displaystyle\lim_{x \to 2} \frac{4[f(x)]^3 \cdot f'(x)}{1}$

At $x = 2$, $4[f(2)]^3 \cdot f'(2)$

$\Rightarrow 4(6)^3\left(\dfrac{1}{48}\right) = 18$


---

## Q27 · Inverse Trigonometric Functions · OK · PDF page 43

The value of $\sin^{-1}\left(\dfrac{12}{13}\right) - \sin^{-1}\left(\dfrac{3}{5}\right)$ is equal to :

- **(A)** $\pi - \sin^{-1}\left(\dfrac{63}{65}\right)$
- **(B)** $\dfrac{\pi}{2} - \cos^{-1}\left(\dfrac{9}{65}\right)$
- **(C)** $\pi - \cos^{-1}\left(\dfrac{33}{65}\right)$
- **(D)** $\dfrac{\pi}{2} - \sin^{-1}\left(\dfrac{56}{65}\right)$ ✅

**Answer:** D

**Solution:**

$\sin^{-1}\left(\dfrac{12}{13}\right) - \sin^{-1}\left(\dfrac{3}{5}\right)$

$= \sin^{-1}\left[\dfrac{12}{13}\sqrt{1 - \dfrac{9}{25}} - \dfrac{3}{5}\sqrt{1 - \dfrac{144}{169}}\right]$

$= \sin^{-1}\left(\dfrac{33}{65}\right)$

$= \cos^{-1}\left(\dfrac{56}{65}\right)$

$= \dfrac{\pi}{2} - \sin^{-1}\left(\dfrac{56}{65}\right)$


---

## Q28 · Vector Algebra · OK · PDF page 44

If the volume of parallelopiped formed by the vectors $\hat{i} + \lambda\hat{j} + \hat{k}$, $\hat{j} + \lambda\hat{k}$ and $\lambda\hat{i} + \hat{k}$ is minimum, then $\lambda$ is equal to :

- **(A)** $-\dfrac{1}{\sqrt{3}}$
- **(B)** $\sqrt{3}$
- **(C)** $\dfrac{1}{\sqrt{3}}$ ✅
- **(D)** $-\sqrt{3}$

**Answer:** C

**Solution:**

Volume of parallelopiped

$\begin{vmatrix} 1 & \lambda & 1 \\ 0 & 1 & \lambda \\ \lambda & 0 & 1 \end{vmatrix} = 1[1 - 0] - \lambda[-\lambda^2] + 1[-\lambda]$

$V = |1 + \lambda^3 - \lambda|$

$\dfrac{dV}{d\lambda} = 3\lambda^2 - 1 \Rightarrow \dfrac{dV}{d\lambda} = 0 \Rightarrow \lambda = \dfrac{1}{\sqrt{3}}, -\dfrac{1}{\sqrt{3}}$

$\dfrac{d^2V}{d\lambda^2} = 6\lambda$ for minimum

$\dfrac{d^2V}{d\lambda^2} > 0$ at $\lambda = \dfrac{1}{\sqrt{3}}$


---

## Q29 · Probability · OK · PDF page 44

If three of the six vertices of a regular hexagon are chosen at random, then the probability that the triangle formed with these chosen vertices is equilateral is :

- **(A)** $\dfrac{1}{10}$ ✅
- **(B)** $\dfrac{3}{10}$
- **(C)** $\dfrac{3}{20}$
- **(D)** $\dfrac{1}{5}$

**Answer:** A

**Solution:**

Number of total triangle $= {}^6C_3$

Equilateral $\Delta = 2$

<img src="images/jeemain-2019-04-12-s1-mat-q29/1.png" alt="a regular hexagon with its two equilateral triangles drawn as dashed lines, forming a six-pointed star">

Prob. $= \dfrac{2}{{}^6C_3} = \dfrac{1}{10}$


---

## Q30 · Three Dimensional Geometry · OK · PDF page 45

If the line $\dfrac{x - 2}{3} = \dfrac{y + 1}{2} = \dfrac{z - 1}{-1}$ intersects the plane $2x + 3y - z + 13 = 0$ at a point P and the plane $3x + y + 4z = 16$ at a point Q, then PQ is equal to :

- **(A)** $2\sqrt{7}$
- **(B)** 14
- **(C)** $2\sqrt{14}$ ✅
- **(D)** $\sqrt{14}$

**Answer:** C

**Solution:**

$\dfrac{x - 2}{3} = \dfrac{y + 1}{2} = \dfrac{z - 1}{-1} = \lambda$

General point $(3\lambda + 2, 2\lambda - 1, -\lambda + 1)$ = intersect plane

$2x + 3y - z + 13 = 0$ at P then

$2(3\lambda + 2) + 3(2\lambda - 1) - (-\lambda + 1) + 13 = 0$

$\lambda = -1$

$P(-1, -3, 2)$

Line intersect plane : $3x + y + 4z = 16$ at Q then

$3(3\lambda + 2) + 2\lambda - 1 + 4(-\lambda + 1) = 16 \Rightarrow \lambda = 1$

$Q(5, 1, 0)$ then $PQ = \sqrt{(5 + 1)^2 + (1 + 3)^2 + (0 - 2)^2}$

$PQ = 2\sqrt{14}$
