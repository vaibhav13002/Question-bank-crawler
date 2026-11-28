# 10 Apr 2023 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-04-10-s1/resonance_mathematics-v1.pdf`


---

## Q1 · Matrices · OK · PDF page 2

For the system of linear equation

$2x - y + 3z = 5$

$3x + 2y - z = 7$

$4x + 5y + \alpha z = \beta$,

which of the following is NOT correct?

- **(A)** The system has infinitely many solutions for $\alpha = -6$ and $\beta = 9$ ✅
- **(B)** The system is inconsistent for $\alpha = -5$ and $\beta = 8$
- **(C)** The system has infinitely many solutions for $\alpha = -5$ and $\beta = 9$
- **(D)** The system has a unique solution for $\alpha \ne 5$ and $\beta = 8$

**Answer:** A

**Solution:**

For infinite solution

$\lambda_1 P_1 + \lambda_2 P_2 = P_3$

$\lambda_1(2x - y + 3z - 5) + (3x + 2y - z - 7)\lambda_2 = (4x + 5y + \alpha z - \beta)$

$2\lambda_1 + 3\lambda_2 = 4$ and $-\lambda_1 + 2\lambda_2 = 5$, so $\lambda_1 = -1,\ \lambda_2 = 2$

$3\lambda_1 - \lambda_2 = \alpha \rightarrow \alpha = -5$

$-5\lambda_1 - 7\lambda_2 = -\beta \rightarrow \beta = 9$


---

## Q2 · Sequences and Series · OK · PDF page 2

Let the first term a and the common ratio r of a geometric progression be positive integers. If the sum of squares of its first three terms is 33033, then the sum of these three terms is equal to

- **(A)** 241
- **(B)** 220
- **(C)** 210
- **(D)** 231 ✅

**Answer:** D

**Solution:**

$a_1^2 + a_2^2 + a_3^2 = 33033$

$a^2(1 + r^2 + r^4) = 33033 = 11^2 \times 3 \times 7 \times 13$

$a^2(1 + r^2(1 + r^2)) = 11^2 \cdot 273$

$a^2(1 + r^2 + r^4) = 11^2 \cdot (16(16 + 1) + 1)$

$\therefore a = 11$ and $r = 4$

$a_1 + a_2 + a_3 = a + ar + ar^2 = 11(1 + 4 + 16) = 231$


---

## Q3 · Straight Lines · OK · PDF page 2

A line segment AB of length $\lambda$ moves such that the points A and B remain on the periphery of a circle of radius $\lambda$. Then the locus of the point, that divides the line segment AB in the ratio 2:3, is a circle of radius

- **(A)** $\frac{\sqrt{19}}{7}\lambda$
- **(B)** $\frac{2}{3}\lambda$
- **(C)** $\frac{\sqrt{19}}{5}\lambda$ ✅
- **(D)** $\frac{3}{5}\lambda$

**Answer:** C

> ⚠️ The printed working writes h^2 + k^2 = 19 lambda^2 / 5 where 19 lambda^2 / 25 is meant; the radius sqrt(19) lambda / 5 and the answer are unaffected.

**Solution:**

$A\left(\frac{\lambda}{\sqrt{2}}\sin\theta, \frac{-\lambda}{\sqrt{2}}\cos\theta\right)$; $B\left(\frac{\lambda}{\sqrt{2}}\cos\theta, \frac{\lambda}{\sqrt{2}}\sin\theta\right)$

<img src="images/jeemain-2023-04-10-s1-mat-q3/1.png" alt="Circle with a chord AB; the point P(h, k) lies on AB, with the part AP marked 3 and the part PB marked 2">

$h = \frac{2 \cdot \frac{\lambda}{\sqrt{2}}\sin\theta + 3 \cdot \frac{\lambda}{\sqrt{2}}\cos\theta}{5}$

$k = \frac{-2 \cdot \frac{\lambda}{\sqrt{2}}\cos\theta + 3 \cdot \frac{\lambda}{\sqrt{2}}\sin\theta}{5}$

$h^2 + k^2 = \frac{19\lambda^2}{25}$

Radius $= \frac{\sqrt{19}\lambda}{5}$


---

## Q4 · Three Dimensional Geometry · OK · PDF page 3

Let two vertices of a triangle ABC be $(2, 4, 6)$ and $(0, -2, -5)$, and its centroid be $(2, 1, -1)$. If the image of the third vertex in the plane $x + 2y + 4z = 11$ is $(\alpha, \beta, \gamma)$, then $\alpha\beta + \beta\gamma + \gamma\alpha$ is equal to

- **(A)** 72
- **(B)** 76
- **(C)** 74 ✅
- **(D)** 70

**Answer:** C

**Solution:**

$A(2, 4, 6),\ B(0, -2, -5),\ G(2, 1, -1)$

Let $C(x, y, z)$

$G \equiv (2, 1, -1) \equiv \left(\frac{x + 2 + 0}{3}, \frac{y + 4 - 2}{3}, \frac{z + 6 - 5}{3}\right) \Rightarrow x = 4,\ y = 1,\ z = -4$

image of C in plane

$\frac{\alpha - 4}{1} = \frac{\beta - 1}{2} = \frac{\gamma + 4}{4} = \frac{-2(4 + 2 - 16 - 11)}{21}$

$\alpha = 6,\ \beta = 5,\ \gamma = 4$

$\alpha\beta + \beta\gamma + \gamma\alpha = 74$


---

## Q5 · Probability · OK · PDF page 3

Let N denote the sum of the numbers obtained when two dice are rolled. If the probability that $2^N \lt N!$ is $\frac{m}{n}$, where m and n are co-prime, then $4m - 3n$ is equal to

- **(A)** 8 ✅
- **(B)** 6
- **(C)** 12
- **(D)** 10

**Answer:** A

**Solution:**

<table><tr><td>Sum</td><td>No. of Cases</td></tr><tr><td>2</td><td>1</td></tr><tr><td>3</td><td>2</td></tr><tr><td>4</td><td>3</td></tr><tr><td>5</td><td>4</td></tr><tr><td>6</td><td>5</td></tr><tr><td>7</td><td>6</td></tr><tr><td>8</td><td>5</td></tr><tr><td>9</td><td>4</td></tr><tr><td>10</td><td>3</td></tr><tr><td>11</td><td>2</td></tr><tr><td>12</td><td>1</td></tr></table>

favourable cases : sum 4 to 12

So probability $= \frac{33}{36} = \frac{11}{12} = \frac{m}{n}$

Now $4m - 3n = 44 - 36 = 8$


---

## Q6 · Relations and Functions · OK · PDF page 3

If $f(x) = \frac{(\tan 1^\circ)x + \log_e(123)}{x\log_e(1234) - (\tan 1^\circ)},\ x \gt 0$, then the least value of $f(f(x)) + f\left(f\left(\frac{4}{x}\right)\right)$ is

- **(A)** 8
- **(B)** 2
- **(C)** 4 ✅
- **(D)** 0

**Answer:** C

**Solution:**

$f(x) = \frac{ax + b}{cx + d}$ and $d + a = 0$ $\therefore f(f(x)) = x$

hence $f(f(x)) + f(f(4/x)) = x + \frac{4}{x} \ge 4$ (by use of AM $\ge$ GM)


---

## Q7 · Differential Equations · OK · PDF page 3

Let f be a differentiable function such that $x^2 f(x) - x = 4\int_0^x t f(t)\,dt,\ f(1) = \frac{2}{3}$. Then $18 f(3)$ is equal to

- **(A)** 210
- **(B)** 160 ✅
- **(C)** 180
- **(D)** 150

**Answer:** B

**Solution:**

Diff. w.r.t. x

$2xf(x) + x^2 f'(x) - 1 = 4xf(x) \cdot 1 - 0$

$\frac{dy}{dx} - \frac{2y}{x} = \frac{1}{x^2}$

I.F. $= e^{\int -\frac{2}{x}dx} = e^{-2\ell nx} = \frac{1}{x^2}$

So $y \cdot \frac{1}{x^2} = \int \frac{1}{x^4}dx$

$\frac{y}{x^2} = -\frac{1}{3x^3} + c$

$y = -\frac{1}{3x} + cx^2$ $\therefore f(1) = \frac{2}{3} \Rightarrow \frac{2}{3} = -\frac{1}{3} + c \cdot 1 \Rightarrow c = 1$

$f(x) = x^2 - \frac{1}{3x} \Rightarrow f(3) = 9 - \frac{1}{9} = \frac{80}{9}$

$18f(3) = 160$


---

## Q8 · Three Dimensional Geometry · OK · PDF page 5

The shortest distance between the lines $\frac{x + 2}{1} = \frac{y}{-2} = \frac{z - 5}{2}$ and $\frac{x - 4}{1} = \frac{y - 1}{2} = \frac{z + 3}{0}$ is

- **(A)** 7
- **(B)** 6
- **(C)** 9 ✅
- **(D)** 8

**Answer:** C

> ⚠️ The printed working has (6i + j - k) for the vector a2 - a1; it should be (6i + j - 8k), which is what gives 9.

**Solution:**

S.D. $= \left|\frac{(\vec{a}_2 - \vec{a}_1) \cdot (\vec{b} \times \vec{d})}{|\vec{b} \times \vec{d}|}\right|$ where $\vec{b} \times \vec{d} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -2 & 2 \\ 1 & 2 & 0 \end{vmatrix} = -4\hat{i} + 2\hat{j} + 4\hat{k}$

$= \left|\frac{(6\hat{i} + \hat{j} - 8\hat{k}) \cdot (-4\hat{i} + 2\hat{j} + 4\hat{k})}{\sqrt{16 + 4 + 16}}\right|$

$= 9$


---

## Q9 · Conic Sections · OK · PDF page 5

Let the ellipse E: $x^2 + 9y^2 = 9$ intersect the positive x- and y-axes at the points A and B respectively. Let the major axis of E be a diameter of the circle C. Let the line passing through A and B meet the circle C at the point P. If the area of the triangle with vertices A, P and the origin O is $\frac{m}{n}$, where m and n are co-prime, then $m - n$ is equal to

- **(A)** 15
- **(B)** 18
- **(C)** 16
- **(D)** 17 ✅

**Answer:** D

> ⚠️ The first lines of the printed working (A(-3, 0), B(3, 0), maximum area 9) do not match the question, where A = (3, 0) and B = (0, 1); the later working (line AB: x + 3y = 3, area 27/10) is the one that gives the answer 17.

**Solution:**

A(-3, 0) & B(3, 0)

For maximum area P must lie on y-axis so Area of $\Delta PAB = \frac{1}{2} \times 6 \times 3 = 9$ sq units

<img src="images/jeemain-2023-04-10-s1-mat-q9/1.png" alt="Ellipse x squared + 9y squared = 9 inside the circle on its major axis as diameter; A is the right end of the major axis, B the top of the ellipse on the y-axis, O the origin, and P a point on the circle above-left, joined to A through B and to O; the label Max is at the top">

line AB : $x + 3y = 3$; circle $x^2 + y^2 = 9$

$(3 - 3y)^2 + y^2 = 9 \Rightarrow y = 0,\ \frac{9}{5}$

Area $= \frac{1}{2} \times 3 \times \frac{9}{5} = \frac{27}{10}$

$m - n = 27 - 10 = 17$


---

## Q10 · Determinants · OK · PDF page 6

If A is a $3 \times 3$ matrix and $|A| = 2$, then $3\operatorname{adj}(|3A|A^2)$ is equal to

- **(A)** $3^{11} \cdot 6^{10}$ ✅
- **(B)** $3^{12} \cdot 6^{11}$
- **(C)** $3^{12} \cdot 6^{10}$
- **(D)** $3^{10} \cdot 6^{11}$

**Answer:** A

> ⚠️ The question has no modulus signs, but the working (and the answer) is for the determinant |3 adj(|3A|A^2)|.

**Solution:**

Given $|A_{3 \times 3}| = 2$

Now $|3\operatorname{adj}(|3A|A^2)|$

$= 3^3\left|\operatorname{adj}(|3A|A^2)\right| = 3^3\left||3A|A^2\right|^2$

$= 3^3\left(|3A|^3|A^2|\right)^2 = 3^3\left(3^9|A|^3 \cdot |A|^2\right)^2$

$= 3^3 \cdot 3^{18}|A|^{10} = 3^{21}2^{10} = 3^{11} \times 6^{10}$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 6

Let the complex number $z = x + iy$ be such that $\frac{2z - 3i}{2z + i}$ is purely imaginary. If $x + y^2 = 0$, then $y^4 + y^2 - y$ is equal to :

- **(A)** $\frac{2}{3}$
- **(B)** $\frac{3}{2}$
- **(C)** $\frac{4}{3}$
- **(D)** $\frac{3}{4}$ ✅

**Answer:** D

**Solution:**

$\frac{2z - 3i}{2z + i} + \frac{2\bar{z} + 3i}{2\bar{z} - i} = 0$

put $z = x + iy$, equation becomes

$4x^2 + 4y^2 - 4y - 3 = 0$

$4(-y^2)^2 + 4y^2 - 4y - 3 = 0$

$y^4 + y^2 - y = \frac{3}{4}$


---

## Q12 · Trigonometric Functions · OK · PDF page 6

$96\cos\frac{\pi}{33}\cos\frac{2\pi}{33}\cos\frac{4\pi}{33}\cos\frac{8\pi}{33}\cos\frac{16\pi}{33}$ is equal to

- **(A)** 3 ✅
- **(B)** 1
- **(C)** 2
- **(D)** 4

**Answer:** A

**Solution:**

Let $\frac{\pi}{33} = A$

$96\cos A\cos 2A\cos 2^2A\cos 2^3A\cos 2^4A$

$= 96\,\frac{\sin 2^5A}{2^5\sin A} = \frac{96\sin\frac{32\pi}{33}}{32\sin\frac{\pi}{33}} = \frac{96\sin\left(\pi - \frac{\pi}{33}\right)}{32\sin\frac{\pi}{33}} = \frac{96\sin\frac{\pi}{33}}{32\sin\frac{\pi}{33}} = 3$


---

## Q13 · Integrals · OK · PDF page 6

If $I(x) = \int e^{\sin^2 x}(\cos x\sin 2x - \sin x)\,dx$ and $I(0) = 1$, then $I\left(\frac{\pi}{3}\right)$ is equal to

- **(A)** $e^{3/4}$
- **(B)** $-e^{3/4}$
- **(C)** $-\frac{1}{2}e^{3/4}$
- **(D)** $\frac{1}{2}e^{3/4}$ ✅

**Answer:** D

**Solution:**

$\because I = \int e^{f(x)}\left(g'(x) + f'(x)g(x)\right)dx = e^{f(x)} \cdot g(x)$

$\therefore I = e^{\sin^2 x} \cdot \cos x + c$

but $I(0) = 1 \Rightarrow c = 0$

$I = e^{\sin^2 x}\cos x$

$I\left(\frac{\pi}{3}\right) = \frac{1}{2}e^{3/4}$


---

## Q14 · Application of Derivatives · OK · PDF page 7

A square piece of tin of side 30 cm is to be made into a box without top by cutting a square from each corner and folding up the flaps to form a box. If the volume of the box is maximum, then its surface area (in cm$^2$) is equal to

- **(A)** 800 ✅
- **(B)** 1025
- **(C)** 675
- **(D)** 900

**Answer:** A

**Solution:**

<img src="images/jeemain-2023-04-10-s1-mat-q14/1.png" alt="Square sheet with a small square of side x cut from each of the four corners; the remaining length along one side between the cut corners is marked 30 - 2x">

$V = (30 - 2x)^2 x$

$\frac{dV}{dx} = (2x - 30)(6x - 30)$

<img src="images/jeemain-2023-04-10-s1-mat-q14/2.png" alt="Sign line of dV/dx: plus to the left of 5, minus between 5 and 15, plus to the right of 15; 5 is a maximum and 15 a minimum">

Now T.S.A. $= (30 - 2x)^2 + 4x(30 - 2x) = 400 + 400 = 800\ \text{cm}^2$


---

## Q15 · Sets · OK · PDF page 7

The negation of the statement $(p \vee q) \wedge (q \vee (\sim r))$ is

- **(A)** $((\sim p) \vee r) \wedge (\sim q)$ ✅
- **(B)** $((\sim p) \vee (\sim q)) \vee (\sim r)$
- **(C)** $(p \vee r) \wedge (\sim q)$
- **(D)** $((\sim p) \vee (\sim q)) \wedge (\sim r)$

**Answer:** A

**Solution:**

$\sim((p \vee q) \wedge (q \vee (\sim r)))$

$= \sim(p \vee q) \vee \sim(q \vee (\sim r))$

$= (\sim p \wedge \sim q) \vee (\sim q \wedge r)$

$= (\sim p \vee (\sim q \wedge r)) \wedge (\sim q \vee (\sim q \wedge r))$

$= (\sim p \vee (\sim q \wedge r)) \wedge \sim q$

$= (\sim p \vee \sim q) \wedge (\sim p \vee r) \wedge (\sim q)$

$= (\sim p \vee r) \wedge (\sim q)$


---

## Q16 · Vector Algebra · OK · PDF page 8

An arc PQ of a circle subtends a right angle at its centre O. The mid-point of the arc PQ is R. If $\overrightarrow{OP} = \vec{u},\ \overrightarrow{OR} = \vec{v}$ and $\overrightarrow{OQ} = \alpha\vec{u} + \beta\vec{v}$, then $\alpha,\ \beta^2$ are the roots of the equation

- **(A)** $3x^2 + 2x - 1 = 0$
- **(B)** $x^2 + x - 2 = 0$
- **(C)** $3x^2 - 2x - 1 = 0$
- **(D)** $x^2 - x - 2 = 0$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2023-04-10-s1-mat-q16/1.png" alt="Circle with centre O; P(u) at the lower right, R(v) at the right on the horizontal through O, and Q(alpha u + beta v) at the upper right; vectors OP, OR and OQ are drawn from O">

$|\vec{u}| = |\vec{v}| = |\alpha\vec{u} + \beta\vec{v}| = r$

Given $\overrightarrow{OP} \cdot \overrightarrow{OQ} = 0$

$\alpha|u|^2 + \beta(\vec{u} \cdot \vec{v}) = 0$

$\alpha r^2 + \beta r \cdot r\cos 45^\circ = 0 \Rightarrow \alpha + \frac{\beta}{\sqrt{2}} = 0$ ..... (1)

Again $|\vec{u}| = |\alpha\vec{u} + \beta\vec{v}|$ $\Rightarrow r^2 = \alpha^2r^2 + \beta^2r^2 + 2\alpha\beta\frac{r^2}{\sqrt{2}}$

$1 = \alpha^2 + \beta^2 + \sqrt{2}\alpha\beta$

$\Rightarrow 1 = \frac{\beta^2}{2} + \beta^2 - \beta^2 \Rightarrow \beta^2 = 2$

equations (1) $\alpha = 1, -1$

equation whose roots are $1, 2 \rightarrow x^2 - 3x + 2 = 0$

equation whose roots are $-1, 2 \rightarrow x^2 - x - 2 = 0$


---

## Q17 · Differential Equations · OK · PDF page 8

The slope of tangent at any point $(x, y)$ on a curve $y = y(x)$ is $\frac{x^2 + y^2}{2xy},\ x \gt 0$. If $y(2) = 0$, then a value of $y(8)$ is

- **(A)** $4\sqrt{3}$ ✅
- **(B)** $2\sqrt{3}$
- **(C)** $-4\sqrt{2}$
- **(D)** $-2\sqrt{3}$

**Answer:** A

**Solution:**

$\frac{dy}{dx} = \frac{x^2 + y^2}{2xy}$

Let $y = vx$ $\therefore \frac{dy}{dx} = v + x\frac{dv}{dx}$ $\therefore v + x\frac{dv}{dx} = \frac{x^2 + v^2x^2}{2 \cdot vx \cdot x}$

$x\frac{dv}{dx} = \frac{1 + v^2}{2v} - v = \frac{1 - v^2}{2v} \Rightarrow \frac{2v}{1 - v^2}dv = \frac{dx}{x} \Rightarrow \int\frac{2v\,dv}{v^2 - 1} + \int\frac{dx}{x} = 0$

$\Rightarrow \ell n(v^2 - 1) + \ell nx = \ell nc \Rightarrow x(v^2 - 1) = c \Rightarrow x\,\frac{y^2 - x^2}{x^2} = c \Rightarrow y^2 - x^2 = cx$

Now $f(2) = 0$ $\therefore c = -2$

$\therefore y^2 - x^2 = -2x$  $\therefore x = 8$ then $y^2 - 64 = -16$

$y^2 = 48$

$y = f(8) = 4\sqrt{3}$


---

## Q18 · Vector Algebra · OK · PDF page 9

Let O be the origin and the position vector of the point P be $-\hat{i} - 2\hat{j} + 3\hat{k}$. If the position vectors of the points A, B and C are $-2\hat{i} + \hat{j} - 3\hat{k}$, $2\hat{i} + 4\hat{j} - 2\hat{k}$ and $-4\hat{i} + 2\hat{j} - \hat{k}$ respectively, then the projection of the vector $\overrightarrow{OP}$ on a vector perpendicular to the vectors $\overrightarrow{AB}$ and $\overrightarrow{AC}$ is

- **(A)** $\frac{8}{3}$
- **(B)** $\frac{10}{3}$
- **(C)** 3 ✅
- **(D)** $\frac{7}{3}$

**Answer:** C

**Solution:**

$\overrightarrow{AB} \times \overrightarrow{AC} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 4 & 3 & 1 \\ -2 & 1 & -3 \end{vmatrix} = 5(\hat{i} - 2\hat{j} + 2\hat{k})$

Projection $= \frac{\overrightarrow{OP} \cdot (\overrightarrow{AB} \times \overrightarrow{AC})}{|\overrightarrow{AB} \times \overrightarrow{AC}|} = \frac{5(-1 + 4 + 6)}{5\sqrt{1 + 4 + 4}} = \frac{9}{3} = 3$


---

## Q19 · Binomial Theorem · OK · PDF page 9

If the coefficient of $x^7$ in $\left(ax - \frac{1}{bx^2}\right)^{13}$ and the coefficient of $x^{-5}$ in $\left(ax + \frac{1}{bx^2}\right)^{13}$ are equal, then $a^4b^4$ is equal to :

- **(A)** 44
- **(B)** 11
- **(C)** 33
- **(D)** 22 ✅

**Answer:** D

> ⚠️ In the printed working the first expression is written with bx^3 in the denominator instead of bx^2; the rest of the working uses bx^2.

**Solution:**

$\left(ax - \frac{1}{bx^2}\right)^{13}$   $T_{r+1} = {}^{13}C_r(ax)^{13-r}\left(-\frac{1}{bx^2}\right)^r$

$T_{r+1} = {}^{13}C_r\,a^{13-r}\left(-\frac{1}{b}\right)^r x^{13-3r}$

$13 - 3r = 7,\ 3r = 6,\ r = 2$

coeff. of $x^7 = {}^{13}C_2\,a^{11}\left(-\frac{1}{b}\right)^2$

$\left(ax + \frac{1}{bx^2}\right)^{13}$   $T_{r+1} = {}^{13}C_r(ax)^{13-r}\left(\frac{1}{bx^2}\right)^r$

$T_{r+1} = {}^{13}C_r\,a^{13-r}\left(\frac{1}{b}\right)^r x^{13-3r}$

$13 - 3r = -5,\ 3r = 18,\ r = 6$

coeff. of $x^{-5} = {}^{13}C_6\,a^7\left(\frac{1}{b}\right)^6$

Now ${}^{13}C_6\,a^7\left(\frac{1}{b}\right)^6 = {}^{13}C_2\,a^{11}\left(-\frac{1}{b}\right)^2$

$a^4b^4 = \frac{{}^{13}C_6}{{}^{13}C_2} = \frac{13!}{6!\,7!} \times \frac{2!\,11!}{13!}$

$a^4b^4 = 22$


---

## Q20 · Three Dimensional Geometry · OK · PDF page 10

Let P be the point of intersection of the line $\frac{x + 3}{3} = \frac{y + 2}{1} = \frac{1 - z}{2}$ and the plane $x + y + z = 2$. If the distance of the point P from the plane $3x - 4y + 12z = 32$ is q, then q and 2q are the roots of the equation

- **(A)** $x^2 - 18x - 72 = 0$
- **(B)** $x^2 + 18x + 72 = 0$
- **(C)** $x^2 + 18x - 72 = 0$
- **(D)** $x^2 - 18x + 72 = 0$ ✅

**Answer:** D

**Solution:**

Let point on line is $P(3\lambda - 3,\ \lambda - 2,\ -2\lambda + 1)$

Now it also lies on plane

$x + y + z = 2$

$3\lambda - 3 + \lambda - 2 - 2\lambda + 1 = 2$

$\lambda = 3$

$P(6, 1, -5)$

so distance from plane $3x - 4y + 12z = 32$ is

$\Rightarrow \left|\frac{18 - 4 - 60 - 32}{\sqrt{9 + 16 + 144}}\right| = 6$

$\therefore q = 6,\ 2q = 12$

and equation $x^2 - 18x + 72 = 0$


---

## Q21 · Statistics · OK · PDF page 10

If the mean of the frequency distribution

<table><tr><td>Class :</td><td>0-10</td><td>10-20</td><td>20-30</td><td>30-40</td><td>40-50</td></tr><tr><td>Frequency :</td><td>2</td><td>3</td><td>$x$</td><td>5</td><td>4</td></tr></table>

is 28, then its variance is


**Answer:** 151 (± 0)

> ⚠️ The printed working has 2(25) for the first class, where 2(5)^2 = 50 is meant, and 4(45)^5 for 4(45)^2; the numerical values used (50, 8100) and the answer are correct.

**Solution:**

Mean $= 28 = \frac{5 \times 2 + 15 \times 3 + 25 \times x + 35 \times 5 + 45 \times 4}{14 + x}$

$392 + 28x = 410 + 25x$

$3x = 18$

$x = 6$

Now variance

$= \frac{\sum f_i(x_i)^2}{\sum f_i} - (\bar{x})^2$

$= \frac{2(25) + 3(15)^2 + 6(25)^2 + 5(35)^2 + 4(45)^2}{20} - 28^2$

$= \frac{50 + 675 + 3750 + 6125 + 8100}{20} - 784$

$= \frac{18700}{20} - 784 = 935 - 784$

$= 151$


---

## Q22 · Permutations and Combinations · OK · PDF page 11

The number of permutations, of the digits 1, 2, 3, ..., 7 without repetition, which neither contain the string 153 nor the string 2467, is \_\_\_\_\_\_\_\_.


**Answer:** 4898 (± 0)

**Solution:**

$n(\bar{A} \cap \bar{B}) = n(U) - n(A \cup B)$

$n(A) = 5!$ ; [153], 2, 4, 6, 7

$n(B) = 4!$ ; [2467], 1, 3, 5

$7! - (5! + 4! - 2!) = 4898$


---

## Q23 · Binomial Theorem · OK · PDF page 11

The coefficient of $x^7$ in $(1 - x + 2x^3)^{10}$ is \_\_\_\_\_\_\_\_.


**Answer:** 960 (± 0)

**Solution:**

General term $= \frac{10!}{r_1!\,r_2!\,r_3!}(-1)^{r_2}2^{r_3} \cdot x^{r_2 + 3r_3}$ : $r_1 + r_2 + r_3 = 10$

for coefficient of $x^7$ : $r_2 + 3r_3 = 7$ ; $r_1 + r_2 + r_3 = 10$

<table><tr><td>$r_3$</td><td>$r_2$</td><td>$r_1$</td></tr><tr><td>0</td><td>7</td><td>3</td></tr><tr><td>1</td><td>4</td><td>5</td></tr><tr><td>2</td><td>1</td><td>7</td></tr></table>

Required coefficient $= \frac{10!}{0!\,7!\,3!}(-1)^7(2)^0 + \frac{10!}{1!\,4!\,5!}(-1)^4(2)^1 + \frac{10!\,(-1)^1(2)^2}{2!\,1!\,7!}$

$= -120 + 2520 - 1440 = 960$


---

## Q24 · Sets · OK · PDF page 11

The number of elements in the set $\{n \in Z : |n^2 - 10n + 19| \lt 6\}$ is \_\_\_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

$|n^2 - 10n + 19| \lt 6$

$-6 \lt n^2 - 10n + 19 \lt 6$

$0 \lt (n - 5)^2 \lt 12$

$0 \lt n - 5 \lt \sqrt{12}$, so $5 \lt n \lt 8.5$, $\{6, 7, 8\}$

$-\sqrt{12} \lt n - 5 \lt 0$, so $1.5 \lt n \lt 5$, $n \in \{2, 3, 4\}$

number of values of $n = 6$


---

## Q25 · Permutations and Combinations · OK · PDF page 11

Some couples participated in a mixed doubles badminton tournament. If the number of matches played, so that no couple played in a match, is 840, then the total numbers of persons, who participated in the tournament, is \_\_\_\_\_\_\_\_.


**Answer:** 16 (± 0)

**Solution:**

Let number of couples is n

${}^nC_2 \cdot {}^{n-2}C_2 \cdot 2 = 840$

${}^nC_2 \cdot {}^{n-2}C_2 = 420$

$\frac{n(n - 1)}{2} \cdot \frac{(n - 2)(n - 3)}{2} = 420$

$n(n - 1)(n - 2)(n - 3) = 1680 = 8 \cdot 7 \cdot 6 \cdot 5 \Rightarrow n = 8$

number of persons $= 2 \times 8 = 16$


---

## Q26 · Application of Integrals · OK · PDF page 12

Let $y = p(x)$ be the parabola passing through the points $(-1, 0)$, $(0, 1)$ and $(1, 0)$. If the area of the region $\{(x, y) : (x + 1)^2 + (y - 1)^2 \le 1,\ y \le p(x)\}$ is A, then $12(\pi - 4A)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 16 (± 0)

**Solution:**

Let $y = ax^2 + bx + c$

Pass $(-1, 0)$ : $a - b + c = 0$; Pass $(0, 1)$ : $c = 1$; Pass $(1, 0)$ : $a + b + c = 0$

$2(a + c) = 0,\ a = -1,\ b = 0$

$y = -x^2 + 1$

<img src="images/jeemain-2023-04-10-s1-mat-q26/1.png" alt="Downward parabola y = 1 - x squared through (-1, 0), (0, 1) and (1, 0), with the circle of radius 1 centred at (-1, 1) drawn to its left; the circle's centre is marked and the region inside the circle below the parabola is the area A">

$A = \left(\frac{1}{2} \cdot 1^2 \cdot \frac{\pi}{2} - \left(1 - \frac{2}{3}\right)\right) = \frac{\pi}{4} - \frac{1}{3}$

Now $12(\pi - 4A) = 12\left(\pi - \pi + \frac{4}{3}\right) = 16$


---

## Q27 · Conic Sections · OK · PDF page 12

Let a common tangent to the curves $y^2 = 4x$ and $(x - 4)^2 + y^2 = 16$ touch the curves at the points P and Q. Then $(PQ)^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 32 (± 0)

**Solution:**

Tangent of parabola $y = mx + \frac{1}{m}$ ......... (1)

touches circle : $\left|\frac{4m + \frac{1}{m} - 0}{\sqrt{1 + m^2}}\right| = 4$

$16m^2 + 8 + \frac{1}{m^2} = 16m^2 + 16$

$m^2 = \frac{1}{8} \Rightarrow m = \pm\frac{1}{\sqrt{32}}$

Point of contact on parabola $P(8, 4\sqrt{2})$

Length of tangent $PQ = \sqrt{(8 - 4)^2 + (4\sqrt{2})^2 - 16} = \sqrt{32} \Rightarrow (PQ)^2 = 32$


---

## Q28 · Continuity and Differentiability · OK · PDF page 13

Let $f : (-2, 2) \to \mathbb{R}$ be defined by $f(x) = \begin{cases} x[x], & -2 \lt x \lt 0 \\ (x - 1)[x], & 0 \le x \lt 2 \end{cases}$

where [x] denotes the greatest integer function. If m and n respectively are the number of points in $(-2, 2)$ at which $y = |f(x)|$ is not continuous and not differentiable, then $m + n$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$|f(x)| = \begin{cases} -2x & : -2 \lt x \lt -1 \\ -x & : -1 \le x \lt 0 \\ 0 & : 0 \le x \le 1 \\ x - 1 & : 1 \le x \lt 2 \end{cases}$

point of discontinuity $\rightarrow -1$

point of non-differentiability $\rightarrow -1, 0, 1$

<img src="images/jeemain-2023-04-10-s1-mat-q28/1.png" alt="Graph of y = |f(x)| on (-2, 2): an open-ended segment falling from (-2, 4) to an open circle at (-1, 2), then a closed circle at (-1, 1) with a segment falling to (0, 0), zero from 0 to 1, then a segment rising from (1, 0) to an open circle at (2, 1)">


---

## Q29 · Limits and Derivatives · OK · PDF page 13

Let a, b, c be three distinct positive real number such that $(2a)^{\log_e a} = (bc)^{\log_e b}$ and $b^{\log_e 2} = a^{\log_e c}$. Then $6a + 5bc$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

$(2a)^{\ell na} = (bc)^{\ell nb}$  and  $b^{\ell n2} = a^{\ell nc}$

$\ell na(\ell n2 + \ell na) = \ell nb(\ell nb + \ell nc)$ ...... (1)

$\ell n2 \cdot \ell nb = \ell nc \cdot \ell na$ ........ (2)

$(\ell na)^2 - (\ell nb)^2 = \frac{\ell nb \cdot \ell nb \cdot \ell n2}{\ell na} - \ell n2\,\ell na$

$(\ell na)^2 - (\ell nb)^2\left(1 + \frac{\ell n2}{\ell na}\right) = 0$

$1 + \frac{\ell n2}{\ell na} = 0$

$a = \frac{1}{2}$

equation (2) $\ell n2 \cdot \ell nb = \ell nc \cdot (-\ell n2)$

$\ell nb = -\ell nc$

$bc = 1$

$\therefore 6a + 5bc = 3 + 5 = 8$


---

## Q30 · Sequences and Series · OK · PDF page 14

The sum of all those terms, of the arithmetic progression 3, 8, 13, ........ 373, which are not divisible by 3, is equal to \_\_\_\_\_\_\_\_.


**Answer:** 9525 (± 0)

**Solution:**

3, 8, 13, ..... 373

$t_n = 3 + (n - 1)5 = 373$

$(n - 1) = \frac{370}{5} = 74$

$n = 75$

sum $= \frac{75}{2}(3 + 373) = 14100$

Terms divisible by 3 : 3, 18, 33 .......

$t_n = 3 + (n - 1)15 \le 373$

$\Rightarrow n - 1 \le \frac{370}{15} \Rightarrow n \le 25.66$

$n = 25$

Sum $= \frac{25}{2}[2 \cdot 3 + (25 - 1)15] = \frac{25}{2}(6 + 24 \times 15) = 4575$

$\therefore$ Required sum $= 14100 - 4575 = 9525$
