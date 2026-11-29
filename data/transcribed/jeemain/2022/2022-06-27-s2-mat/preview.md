# 27 Jun 2022 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-06-27-s2/careerpoint_que_1733313132.pdf`


---

## Q61 · Complex Numbers and Quadratic Equations · OK · PDF page 24

The number of points of intersection of $|z - (4 + 3i)| = 2$ and $|z| + |z - 4| = 6$, $z \in C$, is

- **(A)** 0
- **(B)** 1
- **(C)** 2 ✅
- **(D)** 3

**Answer:** C

> ⚠️ The working calls $2\sqrt{5}$ the semi-major axis; the semi-major axis is 3 ($\sqrt{5}$ is the semi-minor axis). The answer is unaffected.

**Solution:**

$C_1 : |z - (4 + 3i)| = 2$ and $C_2 : |z| + |z - 4| = 6,\ z \in C$

$C_1$ represents a circle with centre $(4, 3)$ and radius 2 and $C_2$ represents an ellipse with foci at $(0, 0)$ and $(4, 0)$ and length of major axis $= 6$, and length of semi-major axis $2\sqrt{5}$, and $(4, 2)$ lies inside both $C_1$ and $C_2$ and $(4, 3)$ lies outside the $C_2$

<img src="images/jeemain-2022-06-27-s2-mat-q61/1.png" alt="the circle with centre (4, 3) and the ellipse with foci (0, 0) and (4, 0) crossing the x-axis at (-1, 0) and (5, 0); the circle and the ellipse intersect at two points">

So, number of intersection points = 2


---

## Q62 · Determinants · OK · PDF page 24

Let $f(x) = \begin{vmatrix} a & -1 & 0 \\ ax & a & -1 \\ ax^2 & ax & a \end{vmatrix}$, $a \in R$. Then the sum of the square of all the values of $a$, for which $2f'(10) - f'(5) + 100 = 0$, is-

- **(A)** 117
- **(B)** 106
- **(C)** 125 ✅
- **(D)** 136

**Answer:** C

**Solution:**

$f(x) = \begin{vmatrix} a & -1 & 0 \\ ax & a & -1 \\ ax^2 & ax & a \end{vmatrix}$, $a \in R$

$f(x) = a(a^2 + ax) + 1(a^2x + ax^2)$

$= a(x + a)^2$

$f'(x) = 2a(x + a)$

Now, $2f'(10) - f'(5) + 100 = 0$

$\Rightarrow 2 \cdot 2a(10 + a) - 2a(5 + a) + 100 = 0$

$\Rightarrow a^2 + 15a + 50 = 0$

$\Rightarrow a = -10, -5$

$\therefore$ Sum of squares of values of $a = 125$.


---

## Q63 · Complex Numbers and Quadratic Equations · OK · PDF page 25

Let for some real numbers $\alpha$ and $\beta$, $a = \alpha - i\beta$. If the system of equations $4ix + (1 + i)y = 0$ and $8\left(\cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}\right)x + \bar{a}y$ has more than one solution, then $\frac{\alpha}{\beta}$ is equal to

- **(A)** $-2 + \sqrt{3}$
- **(B)** $2 - \sqrt{3}$ ✅
- **(C)** $2 + \sqrt{3}$
- **(D)** $-2 - \sqrt{3}$

**Answer:** B

> ⚠️ The question as printed has no "= 0" after the second equation ($\bar{a}y$ is left open); the solution treats it as $= 0$.

**Solution:**

Given $a = \alpha - i\beta$ and

$4ix + (1 + i)y = 0$ &nbsp;&nbsp; ...(i)

$8\left(\cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}\right)x + \bar{a}y = 0$ &nbsp;&nbsp; ...(ii)

By (i)

$\frac{x}{y} = \frac{-(1 + i)}{4i}$ &nbsp;&nbsp; ...(iii)

By (ii)

$\frac{x}{y} = \frac{-\bar{a}}{8\left(\frac{-1}{2} + \frac{\sqrt{3}\,i}{2}\right)}$ &nbsp;&nbsp; ...(iv)

Now by (iii) and (iv)

$\frac{1 + i}{4i} = \frac{\bar{a}}{4(-1 + \sqrt{3}i)}$

$\Rightarrow \bar{a} = (\sqrt{3} - 1) + (\sqrt{3} + 1)i$

$\Rightarrow \alpha + i\beta = (\sqrt{3} - 1) + (\sqrt{3} + 1)i$

$\therefore \frac{\alpha}{\beta} = \frac{\sqrt{3} - 1}{\sqrt{3} + 1} = 2 - \sqrt{3}$


---

## Q64 · Matrices · OK · PDF page 25

Let A and B be two $3 \times 3$ matrices such that $AB = I$ and $|A| = \frac{1}{8}$. Then $|\text{adj}(B\,\text{adj}(2A))|$ is equal to

- **(A)** 16
- **(B)** 32
- **(C)** 64 ✅
- **(D)** 128

**Answer:** C

**Solution:**

A and B are two matrices of order $3 \times 3$

and $AB = I$, &nbsp;&nbsp; $|A| = \frac{1}{8}$

Now, $|A||B| = 1$

$|B| = 8$

$\therefore |\text{adj}(B\,\text{adj}(2A))| = |B\,\text{adj}(2A)|^2$

$= |B|^2\,|\text{adj}(2A)|^2$

$= 2^6 |2A|^{2 \times 2}$

$= 2^6 \cdot 2^{12} \cdot \frac{1}{2^{12}} = 64$


---

## Q65 · Sequences and Series · OK · PDF page 25

Let $S = 2 + \frac{6}{7} + \frac{12}{7^2} + \frac{20}{7^3} + \frac{30}{7^4} + \ldots$. Then 4S is equal to-

- **(A)** $\left(\frac{7}{3}\right)^2$
- **(B)** $\frac{7^3}{3^2}$
- **(C)** $\left(\frac{7}{3}\right)^3$ ✅
- **(D)** $\frac{7^2}{3^3}$

**Answer:** C

**Solution:**

$S = 2 + \frac{6}{7} + \frac{12}{7^2} + \frac{20}{7^3} + \frac{30}{7^4} + \ldots$ &nbsp;&nbsp; ...(i)

$\frac{1}{7}S = \frac{2}{7} + \frac{6}{7^2} + \frac{12}{7^3} + \frac{20}{7^4} + \ldots$ &nbsp;&nbsp; ...(ii)

(i) – (ii)

$\frac{6}{7}S = 2 + \frac{4}{7} + \frac{6}{7^2} + \frac{8}{7^3} + \ldots$ &nbsp;&nbsp; ...(iii)

$\frac{6}{7^2}S = \frac{2}{7} + \frac{4}{7^2} + \frac{6}{7^3} + \ldots$ &nbsp;&nbsp; ...(iv)

(iii) – (iv)

$\left(\frac{6}{7}\right)^2 S = 2 + \frac{2}{7} + \frac{2}{7^2} + \frac{2}{7^3} + \ldots$

$= 2\left[\frac{1}{1 - \frac{1}{7}}\right] = 2\left(\frac{7}{6}\right)$

$\therefore 4S = 8\left(\frac{7}{6}\right)^3 = \left(\frac{7}{3}\right)^3$


---

## Q66 · Sequences and Series · OK · PDF page 26

If $a_1, a_2, a_3, \ldots$ and $b_1, b_2, b_3, \ldots$ are A.P., and $a_1 = 2$, $a_{10} = 3$, $a_1 b_1 = 1 = a_{10} b_{10}$, then $a_4 b_4$ is equal to-

- **(A)** $\frac{35}{27}$
- **(B)** 1
- **(C)** $\frac{27}{28}$
- **(D)** $\frac{28}{27}$ ✅

**Answer:** D

**Solution:**

$a_1, a_2, a_3, \ldots$ are in A.P. (Let common difference be $d_1$)

$b_1, b_2, b_3, \ldots$ are in A.P. (Let common difference be $d_2$)

and $a_1 = 2$, $a_{10} = 3$, $a_1 b_1 = 1 = a_{10} b_{10}$

$\because a_1 b_1 = 1 \quad \therefore b_1 = \frac{1}{2}$

$a_{10} b_{10} = 1 \quad \therefore b_{10} = \frac{1}{3}$

Now, $a_{10} = a_1 + 9d_1 \Rightarrow d_1 = \frac{1}{9}$

$b_{10} = b_1 + 9d_2 \Rightarrow d_2 = \frac{1}{9}\left[\frac{1}{3} - \frac{1}{2}\right] = -\frac{1}{54}$

Now, $a_4 = 2 + \frac{3}{9} = \frac{7}{3}$

$b_4 = \frac{1}{2} - \frac{3}{54} = \frac{4}{9}$

$\therefore a_4 b_4 = \frac{28}{27}$


---

## Q67 · Application of Derivatives · OK · PDF page 27

If m and n respectively are the number of local maximum and local minimum points of the function $f(x) = \displaystyle\int_0^{x^2} \frac{t^2 - 5t + 4}{2 + e^t}\,dt$, then the ordered pair (m, n) is equal to-

- **(A)** (3, 2)
- **(B)** (2, 3) ✅
- **(C)** (2, 2)
- **(D)** (3, 4)

**Answer:** B

**Solution:**

$f(x) = \displaystyle\int_0^{x^2} \frac{t^2 - 5t + 4}{2 + e^t}\,dt$

$f'(x) = 2x\left(\frac{x^4 - 5x^2 + 4}{2 + e^{x^2}}\right) = 0$

$x = 0$, or $(x^2 - 4)(x^2 - 1) = 0$

$x = 0,\ x = \pm 2, \pm 1$

Now, $f'(x) = \frac{2x(x + 1)(x - 1)(x + 2)(x - 2)}{(e^{x^2} + 2)}$

$f'x$ changes sign from positive to negative at $x = -1, 1$ So, number of local maximum points $= 2$

$f'x$ changes sign from negative to positive at $x = -2, 0, 2$ So, number of local minimum points $= 3$

$\therefore m = 2, n = 3$


---

## Q68 · Integrals · OK · PDF page 27

Let f be a differentiable function in $\left(0, \frac{\pi}{2}\right)$. If $\displaystyle\int_{\cos x}^{1} t^2 f(t)\,dt = \sin^3 x + \cos x$, then $\frac{1}{\sqrt{3}} f'\left(\frac{1}{\sqrt{3}}\right)$ is equal to

- **(A)** $6 - 9\sqrt{2}$
- **(B)** $6 - \frac{9}{\sqrt{2}}$ ✅
- **(C)** $\frac{9}{2} - 6\sqrt{2}$
- **(D)** $\frac{9}{\sqrt{2}} - 6$

**Answer:** B

**Solution:**

$\displaystyle\int_{\cos x}^{1} t^2 f(t)\,dt = \sin^3 x + \cos x$

$\Rightarrow \sin x \cos^2 x\, f(\cos x) = 3\sin^2 x \cos x - \sin x$

$\Rightarrow f(\cos x) = 3\tan x - \sec^2 x$

$\Rightarrow f'(\cos x)\cdot(-\sin x) = 3\sec^2 x - 2\sec^2 x \tan x$

<img src="images/jeemain-2022-06-27-s2-mat-q68/1.png" alt="right triangle with hypotenuse root 3, vertical side root 2 and base 1, with the angle x marked between the base and the hypotenuse">

Put $\cos x = \frac{1}{\sqrt{3}}$,

$\therefore f'\left(\frac{1}{\sqrt{3}}\right)\left(-\frac{\sqrt{2}}{\sqrt{3}}\right) = 9 - 6\sqrt{2}$

$\frac{1}{\sqrt{3}} f'\left(\frac{1}{\sqrt{3}}\right) = 6 - \frac{9}{\sqrt{2}}$


---

## Q69 · Integrals · OK · PDF page 28

The integral $\displaystyle\int_0^1 \frac{1}{7^{\left[\frac{1}{x}\right]}}\,dx$, where [.] denotes the greatest integer function, is equal to-

- **(A)** $1 + 6\log_e\left(\frac{6}{7}\right)$ ✅
- **(B)** $1 - 6\log_e\left(\frac{6}{7}\right)$
- **(C)** $\log_e\left(\frac{7}{6}\right)$
- **(D)** $1 - 7\log_e\left(\frac{6}{7}\right)$

**Answer:** A

**Solution:**

$\displaystyle\int_0^1 \frac{1}{7^{\left[\frac{1}{x}\right]}}\,dx$, let $\frac{1}{x} = t$

$\frac{-1}{x^2}dx = dt$

$= \displaystyle\int_\infty^1 \frac{1}{-t^2 7^{[t]}}\,dt = \int_1^\infty \frac{1}{t^2 7^{[t]}}\,dt$

$= \displaystyle\int_1^2 \frac{1}{7t^2}\,dt + \int_2^3 \frac{1}{7^2 t^2}\,dt + \ldots$

$= \frac{1}{7}\left[-\frac{1}{t}\right]_1^2 + \frac{1}{7^2}\left[\frac{-1}{t}\right]_2^3 + \frac{1}{7^3}\left[-\frac{1}{t}\right]_2^3 + \ldots$

$= \displaystyle\sum_{n=1}^{\infty} \frac{1}{7^n}\left(\frac{1}{n} - \frac{1}{n + 1}\right)$

$= \displaystyle\sum_{n=1}^{\infty} \frac{\left(\frac{1}{7^n}\right)}{n} - 7\sum_{n=1}^{\infty} \frac{\left(\frac{1}{7}\right)^{n+1}}{n + 1}$

$= -\log\left(1 - \frac{1}{7}\right) + 7\log\left(1 - \frac{1}{7}\right) + 1$

$= 1 + 6\log\frac{6}{7}$


---

## Q70 · Differential Equations · OK · PDF page 28

If the solution curve of the differential equation $((\tan^{-1} y) - x)\,dy = (1 + y^2)\,dx$ passes through the point (1, 0), then the abscissa of the point on the curve whose ordinate is $\tan(1)$, is-

- **(A)** 2e
- **(B)** $\frac{2}{e}$ ✅
- **(C)** 2
- **(D)** $\frac{1}{e}$

**Answer:** B

**Solution:**

$((\tan^{-1} y) - x)\,dy = (1 + y^2)\,dx$

$\frac{dx}{dy} + \frac{x}{1 + y^2} = \frac{\tan^{-1} y}{1 + y^2}$

I.F. $= e^{\int \frac{1}{1 + y^2}dy} = e^{\tan^{-1} y}$

$\therefore$ Solution

$x \cdot e^{\tan^{-1} y} = \displaystyle\int \frac{e^{\tan^{-1} y}\tan^{-1} y}{1 + y^2}\,dy$

Let $e^{\tan^{-1} y} = t$

$\frac{e^{\tan^{-1} y}}{1 + y^2} = dt$

$\Rightarrow x\,e^{\tan^{-1} y} = \displaystyle\int \ln t\,dt = t\ln t - t + c$

$\Rightarrow x\,e^{\tan^{-1} y} = e^{\tan^{-1} y}\tan^{-1} y - e^{\tan^{-1} y} + c$ &nbsp;&nbsp; ...(i)

$\because$ It passes through $(1, 0) \Rightarrow c = 2$

Now put $y = \tan 1$, then

$ex = e - e + 2$

$\Rightarrow x = \frac{2}{e}$


---

## Q71 · Conic Sections · OK · PDF page 29

If the equation of the parabola, whose vertex is at (5, 4) and the directrix is $3x + y - 29 = 0$, is $x^2 + ay^2 + bxy + cx + dy + k = 0$, then $a + b + c + d + k$ is equal to

- **(A)** 575
- **(B)** –575
- **(C)** 576
- **(D)** –576 ✅

**Answer:** D

**Solution:**

Given vertex is (5, 4) and directrix $3x + y - 29 = 0$

Let foot of perpendicular of (5, 4) on directrix is $(x_1, y_1)$

$\frac{x_1 - 5}{3} = \frac{y_1 - 4}{1} = \frac{-(-10)}{10}$

$\therefore (x_1, y_1) = (8, 5)$

So, focus of parabola will be S = (2, 3)

Let P(x, y) be any point on parabola, then

$(x - 2)^2 + (y - 3)^2 = \frac{(3x + y - 29)^2}{10}$

$\Rightarrow 10(x^2 + y^2 - 4x - 6y + 13) = 9x^2 + y^2 + 841 + 6xy - 58y - 174x$

$\Rightarrow x^2 + 9y^2 - 6xy + 134x - 2y - 711 = 0$

and given parabola

$x^2 + ay^2 + bxy + cx + dy + k = 0$

$\therefore a = 9, b = -6, c = 134, d = -2, k = -711$

$\therefore a + b + c + d + k = -576$


---

## Q72 · Conic Sections · OK · PDF page 29

The set of values of k, for which the circle $C : 4x^2 + 4y^2 - 12x + 8y + k = 0$ lies inside the fourth quadrant and the point $\left(1, -\frac{1}{3}\right)$ lies on or inside the circle C, is-

- **(A)** An empty set
- **(B)** $\left(6, \frac{65}{9}\right]$
- **(C)** $\left[\frac{80}{9}, 10\right)$
- **(D)** $\left(9, \frac{92}{9}\right]$ ✅

**Answer:** D

**Solution:**

$C : 4x^2 + 4y^2 - 12x + 8y + k = 0$

$\because \left(1, -\frac{1}{3}\right)$ lies on or inside the C

then $4 + \frac{4}{9} - 12 - \frac{8}{3} + k \leq 0$

$\Rightarrow k \leq \frac{92}{9}$

Now, circle lies in 4th quadrant, centre $= \left(\frac{3}{2}, -1\right)$

$\therefore r < 1 \Rightarrow \sqrt{\frac{9}{4} + 1 - \frac{k}{4}} < 1$

$\Rightarrow \frac{13}{4} - \frac{k}{4} < 1$

$\Rightarrow \frac{k}{4} > \frac{9}{4}$

$\Rightarrow k > 9$

$\therefore k \in \left(9, \frac{92}{9}\right]$


---

## Q73 · Three Dimensional Geometry · OK · PDF page 30

Let the foot of the perpendicular from the point (1, 2, 4) on the line $\frac{x + 2}{4} = \frac{y - 1}{2} = \frac{z + 1}{3}$ be P. Then the distance of P from the plane $3x + 4y + 12z + 23 = 0$ is-

- **(A)** 5 ✅
- **(B)** $\frac{50}{13}$
- **(C)** 4
- **(D)** $\frac{63}{13}$

**Answer:** A

**Solution:**

$L : \frac{x + 2}{4} = \frac{y - 1}{2} = \frac{z + 1}{3} = t$

Let $P = (4t - 2, 2t + 1, 3t - 1)$

$\because$ P is the foot of perpendicular to (1, 2, 4)

$\therefore 4(4t - 3) + 2(2t - 1) + 3(3t - 5) = 0$

$\Rightarrow 29t = 29 \Rightarrow t = 1$

$\therefore P = (2, 3, 2)$

Now, distance of P from the plane $3x + 4y + 12z + 23 = 0$, is

$\left|\frac{6 + 12 + 24 + 23}{\sqrt{9 + 16 + 144}}\right| = \frac{65}{13} = 5$


---

## Q74 · Three Dimensional Geometry · OK · PDF page 30

The shortest distance between the lines $\frac{x - 3}{2} = \frac{y - 2}{3} = \frac{z - 1}{-1}$ and $\frac{x + 3}{2} = \frac{y - 6}{1} = \frac{z - 5}{3}$, is

- **(A)** $\frac{18}{\sqrt{5}}$ ✅
- **(B)** $\frac{22}{3\sqrt{5}}$
- **(C)** $\frac{46}{3\sqrt{5}}$
- **(D)** $6\sqrt{3}$

**Answer:** A

> ⚠️ In the working $\vec{a}_2 - \vec{a}_1$ is printed as $6\hat{i} - 4\hat{j} - 4\hat{k}$ (the points are (3, 2, 1) and (-3, 6, 5), giving $-6\hat{i} + 4\hat{j} + 4\hat{k}$); only the sign differs and the modulus gives the same distance.

**Solution:**

$L_1 : \frac{x - 3}{2} = \frac{y - 2}{3} = \frac{z - 1}{-1}$

$L_2 : \frac{x + 3}{2} = \frac{y - 6}{1} = \frac{z - 5}{3}$

Now, $\vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & -1 \\ 2 & 1 & 3 \end{vmatrix} = 10\hat{i} - 8\hat{j} - 4\hat{k}$

and $\vec{a}_2 - \vec{a}_1 = 6\hat{i} - 4\hat{j} - 4\hat{k}$

$\therefore$ S.D. $= \left|\frac{60 + 32 + 16}{\sqrt{100 + 64 + 16}}\right| = \frac{108}{\sqrt{180}} = \frac{18}{\sqrt{5}}$


---

## Q75 · Vector Algebra · OK · PDF page 31

Let $\vec{a}$ and $\vec{b}$ be the vectors along the diagonals of a parallelogram having area $2\sqrt{2}$. Let the angle between $\vec{a}$ and $\vec{b}$ be acute, $|\vec{a}| = 1$, and $|\vec{a}\cdot\vec{b}| = |\vec{a} \times \vec{b}|$. If $\vec{c} = 2\sqrt{2}(\vec{a} \times \vec{b}) - 2\vec{b}$, then an angle between $\vec{b}$ and $\vec{c}$ is

- **(A)** $\frac{\pi}{4}$
- **(B)** $-\frac{\pi}{4}$
- **(C)** $\frac{5\pi}{6}$
- **(D)** $\frac{3\pi}{4}$ ✅

**Answer:** D

**Solution:**

$\because \vec{a}$ and $\vec{b}$ be the vectors along the diagonals of a parallelogram having area $2\sqrt{2}$.

$\therefore \frac{1}{2}|\vec{a} \times \vec{b}| = 2\sqrt{2}$

$|\vec{a}||\vec{b}|\sin\theta = 4\sqrt{2}$

$\Rightarrow |\vec{b}|\sin\theta = 4\sqrt{2}$ &nbsp;&nbsp; ...(i)

and $|\vec{a}\cdot\vec{b}| = |\vec{a} \times \vec{b}|$

$|\vec{a}||\vec{b}|\cos\theta = |\vec{a}||\vec{b}|\sin\theta$

$\Rightarrow \tan\theta = 1 \quad \therefore \theta = \frac{\pi}{4}$

By (i) $|\vec{b}| = 8$

Now $\vec{c} = 2\sqrt{2}(\vec{a} \times \vec{b}) - 2\vec{b}$

$\Rightarrow \vec{c}\cdot\vec{b} = -2|\vec{b}|^2 = -128$ &nbsp;&nbsp; ...(ii)

and $\vec{c}\cdot\vec{c} = 8|\vec{a} \times \vec{b}|^2 + 4|\vec{b}|^2$

$\Rightarrow |\vec{c}|^2 = 8 \cdot 32 + 4 \cdot 64$

$\Rightarrow |\vec{c}| = 16\sqrt{2}$ &nbsp;&nbsp; ...(iii)

From (ii) and (iii)

$|\vec{c}||\vec{b}|\cos\alpha = -128$

$\Rightarrow \cos\alpha = \frac{-1}{\sqrt{2}}$

$\alpha = \frac{3\pi}{4}$


---

## Q76 · Statistics · OK · PDF page 31

The mean and variance of the data 4, 5, 6, 6, 7, 8, x, y where $x \lt y$ are 6 and $\frac{9}{4}$ respectively. The $x^4 + y^2$ is equal to

- **(A)** 162
- **(B)** 320 ✅
- **(C)** 674
- **(D)** 420

**Answer:** B

**Solution:**

Mean $= \frac{4 + 5 + 6 + 6 + 7 + 8 + x + y}{8} = 6$

$\therefore x + y = 12$ &nbsp;&nbsp; ...(i)

And variance

$= \frac{2^2 + 1^2 + 0^2 + 0^2 + 1^2 + 2^2 + (x - 6)^2 + (y - 6)^2}{8}$

$= \frac{9}{4}$

$\therefore (x - 6)^2 + (y - 6)^2 = 8$ &nbsp;&nbsp; ...(ii)

From (i) and (ii)

$x = 4$ and $y = 8$

$\therefore x^4 + y^2 = 320$


---

## Q77 · Probability · OK · PDF page 32

If a point A(x, y) lies in the region bounded by the y-axis, straight lines $2y + x = 6$ and $5x - 6y = 30$, then the probability that $y \lt 1$ is-

- **(A)** $\frac{1}{6}$
- **(B)** $\frac{5}{6}$ ✅
- **(C)** $\frac{2}{3}$
- **(D)** $\frac{6}{7}$

**Answer:** B

**Solution:**

The required probability

<img src="images/jeemain-2022-06-27-s2-mat-q77/1.png" alt="the triangle ABC bounded by the y-axis with A(0, -5) and B(0, 3), and the lines x + 2y = 6 and 5x - 6y = 30 meeting at C(6, 0); the horizontal line y = 1 meets the y-axis at P and the line x + 2y = 6 at Q, and the part of the triangle below y = 1 is hatched">

$= \frac{\text{Area of Region PQCAP}}{\text{Area of Region ABCA}}$

$= \frac{\frac{1}{2} \times 8 \times 6 - \frac{1}{2} \times 2 \times 4}{\frac{1}{2} \times 8 \times 6}$

$= \frac{5}{6}$


---

## Q78 · Inverse Trigonometric Functions · OK · PDF page 32

The value of $\cot\left(\displaystyle\sum_{n=1}^{50} \tan^{-1}\left(\frac{1}{1 + n + n^2}\right)\right)$ is-

- **(A)** $\frac{26}{25}$ ✅
- **(B)** $\frac{25}{26}$
- **(C)** $\frac{50}{51}$
- **(D)** $\frac{52}{51}$

**Answer:** A

**Solution:**

$\cot\left(\displaystyle\sum_{n=1}^{50} \tan^{-1}\left(\frac{1}{1 + n + n^2}\right)\right)$

$= \cot\left(\displaystyle\sum_{n=1}^{50} \tan^{-1}\left(\frac{(n + 1) - n}{1 + (n + 1)n}\right)\right)$

$= \cot\left(\displaystyle\sum_{n=1}^{50} \left(\tan^{-1}(n + 1) - \tan^{-1}n\right)\right)$

$= \cot(\tan^{-1}51 - \tan^{-1}1)$

$= \cot\left(\tan^{-1}\left(\frac{51 - 1}{1 + 51}\right)\right)$

$= \cot\left(\cot^{-1}\left(\frac{52}{50}\right)\right)$

$= \frac{26}{25}$


---

## Q79 · Trigonometric Functions · OK · PDF page 33

$\alpha = \sin 36^\circ$ is a root of which of the following equation ?

- **(A)** $16x^4 - 10x^2 - 5 = 0$
- **(B)** $16x^4 + 20x^2 - 5 = 0$
- **(C)** $16x^4 - 20x^2 + 5 = 0$ ✅
- **(D)** $16x^4 - 10x^2 + 5 = 0$

**Answer:** C

> ⚠️ The working is garbled (it should read $(16x^2 - 10)^2 = 20$, giving $16x^4 - 20x^2 + 5 = 0$); the printed answer, option (3), is correct.

**Solution:**

$\alpha = \sin 36^\circ = x$ (say)

$\therefore x = \frac{\sqrt{10 - 2\sqrt{5}}}{4}$

$\Rightarrow 16x^2 = 10 - 2\sqrt{5}$

$\Rightarrow (8x^2 - 5)^2 = 5$

$\Rightarrow 16x^4 - 80x^2 + 20 = 0$

$\therefore 4x^4 - 20x^2 + 5 = 0$


---

## Q80 · Sets · OK · PDF page 33

Which of the following statement is a tautology ?

- **(A)** $((\sim q) \wedge p) \wedge q$
- **(B)** $((\sim q) \wedge p) \wedge (p \wedge (\sim p))$
- **(C)** $((\sim q) \wedge p) \vee (p \vee (\sim p))$ ✅
- **(D)** $(p \wedge q) \wedge (\sim (p \wedge q))$

**Answer:** C

**Solution:**

$\because ((\sim q) \wedge p) \vee (p \vee (\sim p))$

$= (\sim q \wedge p) \vee t$ &nbsp;&nbsp; (t is tautology)

$\equiv t$

$\therefore$ option (3) is correct.


---

## Q81 · Relations and Functions · OK · PDF page 34

Let $S = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 10\}$. Define $f : S \to S$ as

$f(n) = \begin{cases} 2n & \text{, if } n = 1, 2, 3, 4, 5 \\ 2n - 11 & \text{, if } n = 6, 7, 8, 9, 10 \end{cases}$

Let $g : S \to S$ be a function such that

$f \circ g(n) = \begin{cases} n + 1 & \text{, if } n \text{ is odd} \\ n - 1 & \text{, if } n \text{ is even} \end{cases}$,

Then $g(10)(g(1) + g(2) + g(3) + g(4) + g(5))$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 190 (± 0)

**Solution:**

$\because f(n) = \begin{cases} 2n & \text{, if } n = 1, 2, 3, 4, 5 \\ 2n - 11 & \text{, if } n = 6, 7, 8, 9, 10 \end{cases}$

$\therefore f(1) = 2, f(2) = 4, \ldots, f(5) = 10$

and $f(6) = 1, f(7) = 3, f(8) = 5, \ldots, f(10) = 9$

Now, $f(g(n)) = \begin{cases} n + 1 & \text{, if } n \text{ is odd} \\ n - 1 & \text{, if } n \text{ is even} \end{cases}$

$\therefore f(g(10)) = 9 \Rightarrow g(10) = 10$

$f(g(1)) = 2 \Rightarrow g(1) = 1$

$f(g(2)) = 1 \Rightarrow g(2) = 6$

$f(g(3)) = 4 \Rightarrow g(3) = 2$

$f(g(4)) = 3 \Rightarrow g(4) = 7$

$f(g(5)) = 6 \Rightarrow g(5) = 3$

$\therefore g(10)\,(g(1) + g(2) + g(3) + g(4) + g(5)) = 190$


---

## Q82 · Complex Numbers and Quadratic Equations · OK · PDF page 34

Let $\alpha, \beta$ be the roots of the equation $x^2 - 4\lambda x + 5 = 0$ and $\alpha, \gamma$ be the roots of the equation $x^2 - (3\sqrt{2} + 2\sqrt{3})x + 7 + 3\lambda\sqrt{3} = 0$, $\lambda \gt 0$. If $\beta + \gamma = 3\sqrt{2}$, then $(\alpha + 2\beta + \gamma)^2$ is equal to \_\_\_\_\_\_\_.


**Answer:** 98 (± 0)

**Solution:**

$\because \alpha, \beta$ are roots of $x^2 - 4\lambda x + 5 = 0$

$\therefore \alpha + \beta = 4\lambda$ and $\alpha\beta = 5$

Also, $\alpha, \gamma$ are roots of

$x^2 - (3\sqrt{2} + 2\sqrt{3})x + 7 + 3\sqrt{3}\lambda = 0, \lambda \gt 0$

$\therefore \alpha + \gamma = 3\sqrt{2} + 2\sqrt{3}$, $\alpha\gamma = 7 + 3\sqrt{3}\lambda$

$\because \alpha$ is common root

$\therefore \alpha^2 - 4\lambda\alpha + 5 = 0$ &nbsp;&nbsp; ...(i)

and $\alpha^2 - (3\sqrt{2} + 2\sqrt{3})\alpha + 7 + 3\sqrt{3}\lambda = 0$ &nbsp;&nbsp; ...(ii)

From (i) – (ii); we get $\alpha = \frac{2 + 3\sqrt{3}\lambda}{3\sqrt{2} + 2\sqrt{3} - 4\lambda}$

$\because \beta + \gamma = 3\sqrt{2}$

$\therefore 4\lambda + 3\sqrt{2} + 2\sqrt{3} - 2\alpha = 3\sqrt{2}$

$\Rightarrow 3\sqrt{2} = 4\lambda + 3\sqrt{2} + 2\sqrt{3} - \frac{4 + 6\sqrt{3}\lambda}{3\sqrt{2} + 2\sqrt{3} - 4\lambda}$

$\Rightarrow 8\lambda^2 + 3(\sqrt{3} - 2\sqrt{2})\lambda - 4 - 3\sqrt{6} = 0$

$\therefore \lambda = \frac{6\sqrt{2} - 3\sqrt{3} \pm \sqrt{9(11 - 4\sqrt{6}) + 32(4 + 3\sqrt{6})}}{16}$

$\therefore \lambda = \sqrt{2}$

$\therefore (\alpha + 2\beta + \gamma)^2 = (\alpha + \beta + \beta + \gamma)^2$

$= (4\sqrt{2} + 3\sqrt{2})^2$

$= (7\sqrt{2})^2$

$= 98$


---

## Q83 · Permutations and Combinations · NEEDS_REVIEW · PDF page 35

Let A be a matrix of order $2 \times 2$, whose entries are from the set $\{0, 1, 3, 4, 5\}$. If the sum of all the entries of A is a prime number p, $2 \lt p \lt 8$, then the number of such matrices A is \_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 180 (± 0)

> ⚠️ The question prints the set as {0, 1, 3, 4, 5}, but the working uses the entry 2 (for example (0, 0, 1, 2) and (0, 1, 2, 2)); the printed answer 180 is obtained only with 2 in the set, so the set is probably misprinted as {0, 1, 2, 3, 4, 5}. With the set as printed the count would differ.

**Solution:**

$\because$ Sum of all entries of matrix A must be prime p such that $2 \lt p \lt 8$ then sum of entries may be 3, 5 or 7.

If sum is 3 then possible entries are (0, 0, 0, 3), (0, 0, 1, 2) or (0, 1, 1, 1).

$\therefore$ Total number of matrices $= 4 + 4 + 12 = 20$

If sum of 5 then possible entries are

(0, 0, 0, 5), (0, 0, 1, 4), (0, 0, 2, 3), (0, 1, 1, 3), (0, 1, 2, 2) and (1, 1, 1, 2).

$\therefore$ Total number of matrices $= 4 + 12 + 12 + 12 + 12 + 4 = 56$

If sum is 7 then possible entries are

(0, 0, 2, 5), (0, 0, 3, 4), (0, 1, 1, 5), (0, 3, 3, 1), (0, 2, 2, 3), (1, 1, 1, 4), (1, 2, 2, 2), (1, 1, 2, 3) and (0, 1, 2, 4).

Total number of matrices with sum 7 = 104

$\therefore$ Total number of required matrices

$= 20 + 56 + 104$

$= 180$


---

## Q84 · Binomial Theorem · OK · PDF page 35

If the sum of the coefficients of all the positive powers of x, in the Binomial expansion of $\left(x^n + \frac{2}{x^5}\right)^7$ is 939, then the sum of all the possible integral values of n is \_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 57 (± 0)

**Solution:**

$\left(x^n + \frac{2}{x^5}\right)^7 = \displaystyle\sum_{r=0}^{7} {}^7C_r (x^n)^{7-r} \cdot \left(\frac{2}{x^5}\right)^r$

$= \displaystyle\sum_{r=0}^{7} {}^7C_r\, 2^r\, x^{7n - nr - 5r}$

$\therefore {}^7C_0 \cdot 2^0 + {}^7C_1 \cdot 2^1 + {}^7C_2 \cdot 2^2 + {}^7C_3 \cdot 2^3 + {}^7C_4 \cdot 2^4 = 939$

$\therefore r = 4$

$\because 7n - nr - 5r = 0$

and $r = 4$ then $n \gt \frac{20}{3}$

and r should not be 5

$\therefore n \lt \frac{25}{2}$

$\therefore$ Possible values of n are 7, 8, 9, 10, 11, 12

$\therefore$ Sum of integral value of $n = 57$


---

## Q85 · Limits and Derivatives · OK · PDF page 36

Let [t] denote the greatest integer $\leq t$ and $\{t\}$ denote the fractional part of t. The integral value of $\alpha$ for which the left hand limit of the function

$f(x) = [1 + x] + \frac{\alpha^{2[x] + \{x\}} + [x] - 1}{2[x] + \{x\}}$ at $x = 0$ is equal to $\alpha - \frac{4}{3}$, is \_\_\_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$f(x) = [1 + x] + \frac{\alpha^{2[x] + \{x\}} + [x] - 1}{2[x] + \{x\}}$

$\lim_{x \to 0^-} f(x) = \alpha - \frac{4}{3}$

$\Rightarrow \lim_{x \to 0^-} 1 + [x] + \frac{\alpha^{x + [x]} + [x] - 1}{x + [x]} = \alpha - \frac{4}{3}$

$\Rightarrow \lim_{h \to 0^-} 1 - 1 + \frac{\alpha^{-h-1} - 1 - 1}{-h - 1} = \alpha - \frac{4}{3}$

$\therefore \frac{\alpha^{-1} - 2}{-1} = \alpha - \frac{4}{3}$

$\Rightarrow 3\alpha^2 - 10\alpha + 3 = 0$

$\therefore \alpha = 3$ or $\frac{1}{3}$

$\because \alpha$ in integer, hence $\alpha = 3$


---

## Q86 · Continuity and Differentiability · OK · PDF page 36

If $y(x) = (x^x)^x$, $x \gt 0$, then $\frac{d^2x}{dy^2} + 20$ at $x = 1$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 16 (± 0)

> ⚠️ The working has typos (for example $\sin x$ for $\ln x$ in one line, and the intermediate derivative is not simplified correctly). At $x = 1$ the printed value $-4$ is correct: $dx/dy = 1/(x^{x^2+1}(1+2\ln x))$ gives $d^2x/dy^2 = -4$.

**Solution:**

$\because y(x) = (x^x)^x$

$\therefore y = x^{x^2}$

$\therefore \frac{dy}{dx} = x^2 \cdot x^{x^2 - 1} + x^{x^2}\ln x \cdot 2x$

$\therefore \frac{dx}{dy} = \frac{1}{x^{x^2 + 1}(1 + 2\ln x)}$ &nbsp;&nbsp; ...(i)

Now, $\frac{d^2x}{dy^2} = \frac{d}{dx}\left(\left(x^{x^2 + 1}(1 + 2\ln x)\right)^{-1}\right)\cdot\frac{dx}{dy}$

$= \frac{-x\left(x^{x^2 + 1}(1 + 2\ln x)\right)^{-2} \cdot x^{x^2}(1 + 2\ln x)(x^2 + 2x^2\ln x + 3)}{x^{x^2}(1 + 2\ln x)}$

$= \frac{-x^{x^2}(1 + 2\sin x)(x^2 + 3 + 2x^2\ln x)}{\left(x^{x^2}(1 + 2\ln x)\right)^3}$

$\frac{d^2x}{dy^2}(\text{at } x = 1) = -4$

$\therefore \frac{d^2x}{dy^2}(\text{at } x = 1) + 20 = 16$


---

## Q87 · Application of Integrals · OK · PDF page 37

If the area of the region $\left\{(x, y) : x^{2/3} + y^{2/3} \leq 1,\ x + y \geq 0,\ y \geq 0\right\}$ is A, then $\frac{256A}{\pi}$ is equal to \_\_\_\_\_\_\_.


**Answer:** 36 (± 0)

> ⚠️ Printed working is partly inconsistent (the second integral is written over $(-(1/2)^{3/2}, 0)$ after the first integral is extended to the full range, and the limits of the $\theta$ integral are not shown to match); the final value 36 is correct (area $A = \frac{9\pi}{64}$).

**Solution:**

<img src="images/jeemain-2022-06-27-s2-mat-q87/1.png" alt="the astroid x to the power 2/3 plus y to the power 2/3 equals 1 with the line x + y = 0; the region above the x-axis and to the right of the line x + y = 0, inside the astroid, is hatched; the line meets the astroid at x = -(1/2)^(3/2) in the second quadrant">

$\therefore$ Area of shaded region

$= \displaystyle\int_{-\left(\frac{1}{2}\right)^{3/2}}^{0} \left(\left(1 - x^{2/3}\right)^{3/2} + x\right)dx + \int_0^1 \left(1 - x^{2/3}\right)^{3/2}dx$

$= \displaystyle\int_{-\left(\frac{1}{2}\right)^{3/2}}^{0} \left(1 - x^{\frac{2}{3}}\right)^{3/2}dx + \int_{-\left(\frac{1}{2}\right)^{3/2}}^{0} x\,dx$

Let $x = \sin^3\theta$

$\therefore dx = 3\sin^2\theta\cos\theta\,d\theta$

$= \displaystyle\int_{-\frac{\pi}{4}}^{\frac{\pi}{2}} 3\sin^2\theta\cos^4\theta\,d\theta + \left(0 - \frac{1}{16}\right)$

$= \frac{9\pi}{64} + \frac{1}{16} - \frac{1}{16} = \frac{36\pi}{256} = A$

$\therefore \frac{256A}{\pi} = 36$


---

## Q88 · Differential Equations · OK · PDF page 37

Let $y = y(x)$ be the solution of the differential equation $(1 - x^2)dy = \left(xy + (x^3 + 2)\sqrt{1 - x^2}\right)dx$, $-1 \lt x \lt 1$, and $y(0) = 0$. If $\displaystyle\int_{-1/2}^{1/2} \sqrt{1 - x^2}\,y(x)\,dx = k$, then $k^{-1}$ is equal to \_\_\_\_\_\_.


**Answer:** 320 (± 0)

> ⚠️ The printed working writes $y(x) = \frac{x^4 + 12x}{x\sqrt{1 - x^2}}$ (a stray $x$ in place of 4 in the denominator); the next line correctly uses 4.

**Solution:**

$(1 - x^2)dy = \left(xy + (x^3 + 2)\sqrt{1 - x^2}\right)dx$

$\therefore \frac{dy}{dx} - \frac{x}{1 - x^2}y = \frac{x^3 + 3}{\sqrt{1 - x^2}}$

$\therefore$ I.F. $= e^{\int -\frac{x}{1 - x^2}dx} = \sqrt{1 - x^2}$

Solution is

$y\sqrt{1 - x^2} = \displaystyle\int (x^3 + 3)dx$

$y\sqrt{1 - x^2} = \frac{x^4}{4} + 3x + c$

$\because y(0) = 0 \Rightarrow c = 0$

$\therefore y(x) = \frac{x^4 + 12x}{4\sqrt{1 - x^2}}$

$\therefore \displaystyle\int_{-1/2}^{1/2} \sqrt{1 - x^2}\,y(x)\,dx = \int_{-1/2}^{1/2} \left(\frac{x^4 + 12x}{4}\right)dx$

$= \displaystyle\int_0^{1/2} \frac{x^4}{2}\,dx$

$\therefore k = \frac{1}{320}$

$\therefore k^{-1} = 320$


---

## Q89 · Straight Lines · OK · PDF page 38

Let a circle C of radius 5 lie below the x-axis. The line $L_1 : 4x + 3y + 2 = 0$ passes through the centre P of the circle C and intersects the line $L_2 : 3x - 4y - 11 = 0$ at Q. The line $L_2$ touches C at the point Q. Then the distance of P from the line $5x - 12y + 51 = 0$ is \_\_\_\_\_.


**Answer:** 11 (± 0)

**Solution:**

$L_1 : 4x + 3y + 2 = 0$

$L_2 : 3x - 4y - 11 = 0$

<img src="images/jeemain-2022-06-27-s2-mat-q89/1.png" alt="a circle of radius 5 with centre P; the line L1 passes through P and meets the line L2 at Q on the circle at right angles, so L2 touches the circle at Q">

Since circle C touches the line $L_2$ at Q, intersection point Q of $L_1$ and $L_2$, is $(1, -2)$

$\because$ P lies of $L_1$

$\therefore P\left(x, -\frac{1}{3}(2 + 4x)\right)$

Now, $PQ = 5 \Rightarrow (x - 1)^2 + \left(\frac{4x + 2}{3} - 2\right)^2 = 25$

$\Rightarrow (x - 1)^2\left[1 + \frac{16}{9}\right] = 25$

$\Rightarrow (x - 1)^2 = 9$

$\Rightarrow x = 4, -2$

$\because$ Circle lies below the x-axis

$\therefore y = -6$

P(4, –6)

Now distance of P from $5x - 12y + 51 = 0$

$= \left|\frac{20 + 72 + 51}{13}\right| = \frac{143}{13} = 11$


---

## Q90 · Probability · OK · PDF page 39

Let $S = \{E_1, E_2, \ldots\ldots, E_8\}$ be a sample space of a random experiment such that $P(E_n) = \frac{n}{36}$ for every $n = 1, 2, \ldots\ldots, 8$. Then the number of elements in the set $\{A \subseteq S : P(A) \geq \tfrac{4}{5}\}$ is \_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 19 (± 0)

**Solution:**

Here $P(E_n) = \frac{n}{36}$ for $n = 1, 2, 3, \ldots\ldots, 8$

Here $P(A)$

$= \frac{\text{Any possible sum of } (1, 2, 3, \ldots\ldots, 8)\,(= a \text{ say})}{36}$

$\because \frac{a}{36} \geq \frac{4}{5}$

$\therefore a \geq 29$

If one of the number from $\{1, 2, \ldots, 8\}$ is left then total $a \geq 29$ by 3 ways.

Similarly by leaving terms more 2 or 3 we get 16 more combinations.

$\therefore$ Total number of different set A possible is $16 + 3 = 19$
