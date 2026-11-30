# 11 Jan 2019 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-01-11-s1/careerpoint_que_1733380757.pdf`


---

## Q1 · Integrals · OK · PDF page 26

The value of the integral $\displaystyle\int_{-2}^{2} \frac{\sin^2 x}{\left[\frac{x}{\pi}\right] + \frac{1}{2}}\,dx$ (where $[x]$ denotes the greatest integer less than or equal to $x$) is

- **(A)** 0 ✅
- **(B)** 4
- **(C)** $4 - \sin 4$
- **(D)** $\sin 4$

**Answer:** A

**Solution:**

$I = \displaystyle\int_{-2}^{2} \frac{\sin^2 x}{\left[\frac{x}{\pi}\right] + \frac{1}{2}}\,dx$

$I = \displaystyle\int_0^2 \left(\frac{\sin^2 x}{\left[\frac{x}{\pi}\right] + \frac{1}{2}} + \frac{\sin^2(-x)}{\left[-\frac{x}{\pi}\right] + \frac{1}{2}}\right)dx$

$\left[\frac{x}{\pi}\right] + \left[\frac{-x}{\pi}\right] = -1$ as $x \ne n\pi$

$I = \displaystyle\int_0^2 \left(\frac{\sin^2 x}{\left[\frac{x}{\pi}\right] + \frac{1}{2}} + \frac{\sin^2 x}{-1 - \left[\frac{x}{\pi}\right] + \frac{1}{2}}\right)dx = 0$


---

## Q2 · Trigonometric Functions · OK · PDF page 26

In a triangle, the sum of lengths of two sides is $x$ and the product of the lengths of the same two sides is $y$. If $x^2 - c^2 = y$, where $c$ is the length of the third side of the triangle, then the circumradius of the triangle is :

- **(A)** $\frac{y}{\sqrt{3}}$
- **(B)** $\frac{c}{3}$
- **(C)** $\frac{c}{\sqrt{3}}$ ✅
- **(D)** $\frac{3}{2}y$

**Answer:** C

**Solution:**

$a + b = x$ and $ab = y$

$x^2 - c^2 = y \Rightarrow (a + b)^2 - c^2 = ab$

$\Rightarrow a^2 + b^2 - c^2 = -ab$

$\Rightarrow \frac{a^2 + b^2 - c^2}{2ab} = -\frac{1}{2}$

$\cos C = -\frac{1}{2}$

$\angle C = \frac{2\pi}{3}$

$R = \frac{c}{2\sin C} = \frac{c}{\sqrt{3}}$


---

## Q3 · Continuity and Differentiability · OK · PDF page 27

Let $f(x) = \begin{cases} -1, & -2 \le x \lt 0 \\ x^2 - 1, & 0 \le x \le 2 \end{cases}$ and $g(x) = |f(x)| + f(|x|)$. Then, in the interval $(-2, 2)$, $g$ is :

- **(A)** non continuous
- **(B)** differentiable at all points
- **(C)** not differentiable at two points
- **(D)** not differentiable at one point ✅

**Answer:** D

**Solution:**

$|f(x)| = \begin{cases} 1 & -2 \le x \lt 0 \\ 1 - x^2 & 0 \le x \lt 1 \\ x^2 - 1 & 1 \le x \le 2 \end{cases}$

$f(|x|) = x^2 - 1, \quad x \in [-2, 2]$

$g(x) = \begin{cases} x^2 & x \in [-2, 0) \\ 0 & x \in [0, 1) \\ 2(x^2 - 1) & x \in [1, 2] \end{cases}$

not differentiable at $x = 1$


---

## Q4 · Sequences and Series · OK · PDF page 27

The sum of an infinite geometric series with positive terms is 3 and the sum of the cubes of its terms is $\frac{27}{19}$. Then the common ratio of this series is :

- **(A)** $\frac{4}{9}$
- **(B)** $\frac{1}{3}$
- **(C)** $\frac{2}{3}$ ✅
- **(D)** $\frac{2}{9}$

**Answer:** C

**Solution:**

$\frac{a}{1 - r} = 3$

$\frac{a^3}{1 - r^3} = \frac{27}{19}$

$\frac{27(1 - r)^3}{1 - r^3} = \frac{27}{19}$

$6r^2 - 13r + 6 = 0$

$r = 2/3$ as $|r| \lt 1$


---

## Q5 · Binomial Theorem · OK · PDF page 27

The value of $r$ for which ${}^{20}C_r\,{}^{20}C_0 + {}^{20}C_{r-1}\,{}^{20}C_1 + {}^{20}C_{r-2}\,{}^{20}C_2 + \ldots + {}^{20}C_0\,{}^{20}C_r$ is maximum, is

- **(A)** 20 ✅
- **(B)** 15
- **(C)** 10
- **(D)** 11

**Answer:** A

**Solution:**

Given : sum = coefficient of $x^r$ in the expansion of $(1 + x)^{20}(1 + x)^{20}$ which is equal to ${}^{40}C_r$. It is maximum when

$r = 20$


---

## Q6 · Conic Sections · OK · PDF page 28

Equation of a common tangent to the parabola $y^2 = 4x$ and the hyperbola $xy = 2$ is

- **(A)** $x + y + 1 = 0$
- **(B)** $4x + 2y + 1 = 0$
- **(C)** $x - 2y + 4 = 0$
- **(D)** $x + 2y + 4 = 0$ ✅

**Answer:** D

**Solution:**

Equation of tangent to the parabola $y^2 = 4x$ is $y = mx + \frac{1}{m}$. Also tangent to the hyperbola $xy = 2$ is

$x\left(mx + \frac{1}{m}\right) = 2$

$x^2 m + \frac{x}{m} - 2 = 0$

$D = 0$ ; $m = \frac{1}{2}$

equation of tangent is $2y + x + 4 = 0$


---

## Q7 · Determinants · OK · PDF page 28

If the system of linear equations

$2x + 2y + 3z = a$

$3x - y + 5z = b$

$x - 3y + 2z = c$

where $a, b, c$ are non zero real numbers, has more than one solution, then :

- **(A)** $b - c - a = 0$ ✅
- **(B)** $a + b + c = 0$
- **(C)** $b - c + a = 0$
- **(D)** $b + c - a = 0$

**Answer:** A

**Solution:**

$p_1 : 2x + 2y + 3z = a$

$p_2 : 3x - y + 5z = b$

$p_3 : x - 3y + 2z = c$

we find $p_1 + p_3 = p_2$

$a + c = b$


---

## Q8 · Integrals · OK · PDF page 28

If $\displaystyle\int \frac{\sqrt{1 - x^2}}{x^4}\,dx = A(x)\left(\sqrt{1 - x^2}\right)^m + c$, for a suitable chosen integer $m$ and a function $A(x)$, where $C$ is a constant of integration, then $(A(x))^m$ equals :

- **(A)** $\frac{1}{27x^6}$
- **(B)** $\frac{-1}{27x^9}$ ✅
- **(C)** $\frac{1}{9x^4}$
- **(D)** $\frac{1}{3x^3}$

**Answer:** B

**Solution:**

$\displaystyle\int \frac{\sqrt{1 - x^2}}{x^4}\,dx$

$\displaystyle\int \frac{x\sqrt{\frac{1}{x^2} - 1}}{x^4}\,dx$

$\frac{1}{x^2} - 1 = t$

$\left(\frac{-2}{x^3}\right)dx = dt$

$\displaystyle\int \sqrt{t}\left(-\frac{1}{2}\right)dt$

$= -\frac{2}{2}\frac{(t)^{3/2}}{3} + c$

$= -\frac{1}{3}\left(\frac{1}{x^2} - 1\right)^{3/2} + c$

$= -\frac{1}{3}\left(\frac{1 - x^2}{x^2}\right)^{3/2} + c$

$= -\frac{1}{3x^3}\sqrt{1 - x^2}\,(1 - x^2) + c$

$= -\frac{1}{3x^3}\left(\sqrt{1 - x^2}\right)^3 + c$

$A(x) = \frac{-1}{3x^3}, \quad m = 3$

$(A(x))^m = \left(\frac{-1}{3x^3}\right)^3 = \frac{-1}{27x^9}$


---

## Q9 · Binomial Theorem · OK · PDF page 29

The sum of the real values of $x$ for which the middle term in the binomial expansion of $\left(\frac{x^3}{3} + \frac{3}{x}\right)^8$ equals 5670 is :

- **(A)** 0 ✅
- **(B)** 8
- **(C)** 6
- **(D)** 4

**Answer:** A

**Solution:**

$n = 8$

$T_{\text{middle term}} = \left(\frac{n}{2} + 1\right)^{\text{th}} = (5^{\text{th}})$

${}^8C_4\left(\frac{x^3}{3}\right)^4\left(\frac{3}{x}\right)^4 = 5670$

${}^8C_4 \times \frac{x^{12}}{3^4} \times \frac{3^4}{x^4} = 5670$

$x = \pm\sqrt{3}$

sum $= 0$


---

## Q10 · Vector Algebra · OK · PDF page 29

Let $\vec{a} = \hat{i} + 2\hat{j} + 4\hat{k}$, $\vec{b} = \hat{i} + \lambda\hat{j} + 4\hat{k}$ and $\vec{c} = 2\hat{i} + 4\hat{j} + (\lambda^2 - 1)\hat{k}$ be coplanar vectors. Then the non-zero vector $\vec{a} \times \vec{c}$ is :

- **(A)** $-10\hat{i} - 5\hat{j}$
- **(B)** $-10\hat{i} + 5\hat{j}$ ✅
- **(C)** $-14\hat{i} + 5\hat{j}$
- **(D)** $-14\hat{i} - 5\hat{j}$

**Answer:** B

**Solution:**

$\begin{vmatrix} 1 & 2 & 4 \\ 1 & \lambda & 4 \\ 2 & 4 & \lambda^2 - 1 \end{vmatrix} = 0$

$[(\lambda^3 - \lambda) - 16] - 2(\lambda^2 - 1 - 8) + 4(4 - 2\lambda) = 0$

$(\lambda^3 - \lambda - 16) - 2\lambda^2 + 18 + 16 - 8\lambda = 0$

$\lambda^3 - 2\lambda^2 - 9\lambda + 18 = 0$

$\lambda = 2, 3, -3$

$\lambda = 2$ is only option (4) $\lambda = \pm 3$

$\vec{a}$ is $\parallel \vec{c}$

$\vec{a} \times \vec{c} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & 4 \\ 2 & 4 & 3 \end{vmatrix} = -10\hat{i} + 5\hat{j}$


---

## Q11 · Three Dimensional Geometry · OK · PDF page 30

The plane containing the line $\frac{x - 3}{2} = \frac{y + 2}{-1} = \frac{z - 1}{3}$ and also containing its projection on the plane $2x + 3y - z = 5$, contains which one of the following points ?

- **(A)** $(-2, 2, 2)$
- **(B)** $(2, 2, 0)$
- **(C)** $(2, 0, -2)$ ✅
- **(D)** $(0, -2, 2)$

**Answer:** C

**Solution:**

normal of required plane $(2\hat{i} - \hat{j} + 3\hat{k}) \times (2\hat{i} + 3\hat{j} - \hat{k}) = -8\hat{i} + 8\hat{j} + 8\hat{k}$

required plane whose d.r. of normal is $(-1, 1, 1)$ is

$-(x - 3) + (y + 2) + (z - 1) = 0$

$-x + y + z + 4 = 0$

satisfied by $(2, 0, -2)$


---

## Q12 · Application of Derivatives · OK · PDF page 30

The maximum value of the function $f(x) = 3x^3 - 18x^2 + 27x - 40$ on the set $S = \{x \in R : x^2 + 30 \le 11x\}$ is :

- **(A)** $-222$
- **(B)** $-122$
- **(C)** 122 ✅
- **(D)** 222

**Answer:** C

**Solution:**

$S : x^2 - 11x + 30 \le 0$

$(x - 6)(x - 5) \le 0$

$5 \le x \le 6$

$f'(x) = 3 \cdot 3x^2 - 18 \cdot 2x + 27$

$= 9x^2 - 36x + 27$

$= 9(x^2 - 4x + 3)$

for maximum and minimum $f'(x) = 0$ at $x = 1, x = 3$

But in $[5, 6]$ $f'(x) \gt 0$

So $f(x)$ is an increasing function

maximum at $x = 6$

$3(6)^3 - 18(6)^2 + 27(6) - 40 = 122$


---

## Q13 · Sets · OK · PDF page 30

If $q$ is false and $p \wedge q \leftrightarrow r$ is true, then which one of the following statements is a tautology ?

- **(A)** $p \wedge r$
- **(B)** $(p \vee r) \rightarrow (p \wedge r)$
- **(C)** $p \vee r$
- **(D)** $(p \wedge r) \rightarrow (p \vee r)$ ✅

**Answer:** D

**Solution:**

If $q$ is false, $p \wedge q \leftrightarrow r$ is true

Truth table of $p, q, r, p \wedge q, p \wedge q \leftrightarrow r$, with $q$ false :

T, F, T, F, F

T, F, F, F, T

F, F, T, F, F

F, F, F, F, T

check option $(p \wedge r) \rightarrow (p \vee r)$

If $p \wedge q \leftrightarrow r$ is true then (columns $p, q, r, p \wedge r, p \vee r, (p \wedge r) \rightarrow (p \vee r)$) :

T, F, F, F, T, T

F, F, F, F, F, T


---

## Q14 · Statistics · OK · PDF page 31

The outcome of each of 30 items was observed; 10 items gave an outcome $\frac{1}{2} - d$ each, 10 items gave outcome $\frac{1}{2}$ each and the remaining 10 items gave outcome $\frac{1}{2} + d$ each. If the variance of this outcome data is $\frac{4}{3}$ then $|d|$ equals :

- **(A)** $\frac{2}{3}$
- **(B)** $\frac{\sqrt{5}}{2}$
- **(C)** $\sqrt{2}$ ✅
- **(D)** 2

**Answer:** C

**Solution:**

Variance is independent of origin, we shift data by $\frac{1}{2}$

$\frac{10d^2 + 10 \times (0)^2 + 10(d)^2}{30} - (0)^2 = \frac{4}{3}$

$\Rightarrow d^2 = 2 \Rightarrow |d| = \sqrt{2}$


---

## Q15 · Conic Sections · OK · PDF page 31

The straight line $x + 2y = 1$ meets the coordinate axes at A and B. A circle is drawn through A, B and the origin. Then the sum of perpendicular distances from A and B on the tangent to the circle at the origin is

- **(A)** $4\sqrt{5}$
- **(B)** $\frac{\sqrt{5}}{2}$ ✅
- **(C)** $2\sqrt{5}$
- **(D)** $\frac{\sqrt{5}}{4}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-01-11-s1-mat-q15/1.png" alt="the line x + 2y = 1 meeting the y-axis at B(0, 1/2) and the x-axis at A(1, 0), with the circle through A, B and the origin (0, 0)">

equation of circle

$(x - 1)(x) + (y - 0)\left(y - \frac{1}{2}\right) = 0$

$x^2 - x + y^2 - \frac{y}{2} = 0$

equation of tangent at $(0, 0)$

$x(0) - \frac{1}{2}(x + 0) + y(0) - \frac{1}{4}(y + 0) = 0$

$-\frac{x}{2} - \frac{y}{4} = 0$

$\frac{x}{2} + \frac{y}{4} = 0$

$2x + y = 0$

Sum of $\perp$ distance

$= \frac{|2|}{\sqrt{5}} + \frac{\left|\frac{1}{2}\right|}{\sqrt{5}} = \frac{2}{\sqrt{5}} + \frac{1}{2\sqrt{5}} = \frac{4 + 1}{2\sqrt{5}} = \frac{5}{2\sqrt{5}} = \frac{\sqrt{5}}{2}$


---

## Q16 · Complex Numbers and Quadratic Equations · OK · PDF page 32

If one real root of the quadratic equation $81x^2 + kx + 256 = 0$ is cube of the other root, then a value of $k$ is :

- **(A)** $-81$
- **(B)** $-300$ ✅
- **(C)** 100
- **(D)** 144

**Answer:** B

**Solution:**

Roots $\alpha, \alpha^3$

$\alpha + \alpha^3 = \frac{-k}{81}$

$\alpha \cdot \alpha^3 = \frac{256}{81}$

$\alpha^4 = \frac{256}{81} = \frac{4^4}{3^4}$

$\alpha = \frac{4}{3}$

$\frac{4}{3} + \frac{64}{27} = \frac{-k}{81}$

$\frac{36 + 64}{27} = \frac{-k}{81}$

$\Rightarrow k = -300$


---

## Q17 · Conic Sections · OK · PDF page 33

A square is inscribed in the circle $x^2 + y^2 - 6x + 8y - 103 = 0$ with its sides parallel to the coordinate axes. Then the distance of the vertex of this square which is nearest to the origin is :

- **(A)** $\sqrt{137}$
- **(B)** 6
- **(C)** $\sqrt{41}$ ✅
- **(D)** 13

**Answer:** C

**Solution:**

$R = \sqrt{9 + 16 + 103} = 8\sqrt{2}$

<img src="images/jeemain-2019-01-11-s1-mat-q17/1.png" alt="a square ABCD inscribed in a circle with sides parallel to the axes, with vertices A(-5, -12), B(11, -12), C(11, 4) and D(-5, 4)">

$OA = 13$

$OB = \sqrt{265}$

$OC = \sqrt{137}$

$OD = \sqrt{41}$


---

## Q18 · Differential Equations · OK · PDF page 33

If $y(x)$ is the solution of the differential equation $\frac{dy}{dx} + \left(\frac{2x + 1}{x}\right)y = e^{-2x}$, $x \gt 0$, where $y(1) = \frac{1}{2}e^{-2}$, then :

- **(A)** $y(\log_e 2) = \log_e 4$
- **(B)** $y(x)$ is decreasing in $(0, 1)$
- **(C)** $y(\log_e 2) = \frac{\log_e 2}{4}$
- **(D)** $y(x)$ is decreasing in $\left(\frac{1}{2}, 1\right)$ ✅

**Answer:** D

**Solution:**

$\frac{dy}{dx} + \left(\frac{2x + 1}{x}\right)y = e^{-2x}$, $(x \gt 0)$

I.F. $= e^{\int \frac{2x + 1}{x}dx} = e^{\int \left(2 + \frac{1}{x}\right)dx} = e^{2x + \ln x} = e^{2x} \cdot e^{\ln x} = xe^{2x}$

Sol. given by

$y \cdot (xe^{2x}) = \displaystyle\int e^{-2x} \cdot x \cdot e^{2x}\,dx + c$

$yxe^{2x} = \frac{x^2}{2} + c$

at $x = 1$

$\frac{1}{2}e^{-2} \times 1 \times e^2 = \frac{1}{2} + c$

$c = 0$

$yxe^{2x} = \frac{x^2}{2}$

$y = \frac{xe^{-2x}}{2}$

$\frac{dy}{dx} = \frac{1}{2}e^{-2x}(-2x + 1)$

$f(x)$ is decreasing in $\left(\frac{1}{2}, 1\right)$


---

## Q19 · Limits and Derivatives · OK · PDF page 34

Let $[x]$ denote the greatest integer less than or equal to $x$. Then $\displaystyle\lim_{x \to 0} \frac{\tan(\pi\sin^2 x) + (|x| - \sin(x[x]))^2}{x^2}$

- **(A)** equals $\pi + 1$
- **(B)** equals 0
- **(C)** does not exist ✅
- **(D)** equals $\pi$

**Answer:** C

**Solution:**

$\displaystyle\lim_{x \to 0} \frac{\tan(\pi\sin^2 x) + (|x| - \sin(x[x]))^2}{x^2}$

RHL :

$\displaystyle\lim_{x \to 0^+} \frac{\tan(\pi\sin^2 x) + (x)^2}{x^2}$

$= \displaystyle\lim_{x \to 0^+} 1 + \frac{\tan(\pi\sin^2 x)}{x^2 \pi\sin^2 x} \times \pi\sin^2 x$

$= 1 + \displaystyle\lim_{x \to 0^+} \pi\frac{\sin^2 x}{x^2}$

$= 1 + \pi$

LHL :

$\displaystyle\lim_{x \to 0^-} \frac{\tan(\pi\sin^2 x) + (x - \sin(x))^2}{x^2}$

$= \displaystyle\lim_{x \to 0^-} \frac{\tan(\pi\sin^2 x) + (x - \sin x)^2}{x^2}$

$= \displaystyle\lim_{x \to 0^-} \frac{\tan(\pi\sin^2 x) + (x^2 + \sin^2 x - 2x\sin x)}{x^2}$

$= 1 + \displaystyle\lim_{x \to 0^-}\left(\frac{\tan\pi(\sin^2 x)}{x^2} + \frac{\sin^2 x}{x^2} - \frac{2\sin x}{x}\right)$

$= 1 + (\pi + 1 - 2) = \pi$

RHL $\ne$ LHL

limit does not exist


---

## Q20 · Three Dimensional Geometry · OK · PDF page 34

The direction ratios of normal to the plane through the points $(0, -1, 0)$ and $(0, 0, 1)$ and making an angle $\frac{\pi}{4}$ with the plane $y - z + 5 = 0$ are :

- **(A)** $2, -1, 1$
- **(B)** $2\sqrt{3}, 1, -1$
- **(C)** $\sqrt{2}, 1, -1$ ✅
- **(D)** $2, \sqrt{2}, -\sqrt{2}$

**Answer:** C

**Solution:**

Plane passing through the points $(0, -1, 0)$ and $(0, 0, 1)$

$a(x - 0) + b(y + 1) + c(z - 0) = 0$

where $(a, b, c)$ are d.r. of normal to plane, also passes through $(0, 0, 1)$

$a(0) + b(1) + c(1) = 0$

$b + c = 0 \quad \ldots(1)$

also making an $\pi/4$ angle with $y - z + 5 = 0$

$\cos\left(\frac{\pi}{4}\right) = \frac{|a \cdot (0) + b(1) + c(-1)|}{\sqrt{a^2 + b^2 + c^2}\sqrt{1 + 1}}$

$a^2 + b^2 + c^2 = (b - c)^2$

put $b = -c$

$a^2 + c^2 + c^2 = (-2c)^2$

$a^2 + 2c^2 = 4c^2$

$a^2 = 2c^2$

$a = \pm\sqrt{2}\,c$

$\pm\sqrt{2}\,c, -c, c$

$(\pm\sqrt{2}, -1, 1)$

$(\sqrt{2}, -1, 1)$ or $(-\sqrt{2}, -1, 1)$

$(\sqrt{2}, -1, 1)$ or $(\sqrt{2}, 1, -1)$

Both can be possible


---

## Q21 · Matrices · OK · PDF page 35

Let $A = \begin{pmatrix} 0 & 2q & r \\ p & q & -r \\ p & -q & r \end{pmatrix}$. If $AA^T = I_3$, then $|p|$ is

- **(A)** $\frac{1}{\sqrt{2}}$ ✅
- **(B)** $\frac{1}{\sqrt{5}}$
- **(C)** $\frac{1}{\sqrt{6}}$
- **(D)** $\frac{1}{\sqrt{3}}$

**Answer:** A

**Solution:**

$AA^T = I_3$

$\begin{pmatrix} 0 & 2q & r \\ p & q & -r \\ p & -q & r \end{pmatrix}\begin{pmatrix} 0 & p & p \\ 2q & q & -q \\ r & -r & r \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$

$\begin{pmatrix} 4q^2 + r^2 & 2q^2 - r^2 & -2q^2 + r^2 \\ 2q^2 - r^2 & p^2 + q^2 + r^2 & p^2 - q^2 - r^2 \\ -2q^2 + r^2 & p^2 - q^2 - r^2 & p^2 + q^2 + r^2 \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$

Compare

$p^2 + q^2 + r^2 = 1$

$4q^2 + r^2 = 1$

$2q^2 = r^2$

$r^2 = 2p^2$

$p^2 = q^2 + r^2$

$p^2 = \frac{r^2}{2} + r^2$

$p^2 = \frac{3r^2}{2}$

$p^2 + \frac{3r^2}{2} = 1$

$p^2 + p^2 = 1$

$2p^2 = 1$

$p^2 = \frac{1}{2}$

$|p| = \frac{1}{\sqrt{2}}$


---

## Q22 · Conic Sections · OK · PDF page 35

If tangents are drawn to the ellipse $x^2 + 2y^2 = 2$ at all points on the ellipse other than its four vertices then the mid points of the tangents intercepted between the coordinate axes lie on the curve :

- **(A)** $\frac{x^2}{2} + \frac{y^2}{4} = 1$
- **(B)** $\frac{1}{2x^2} + \frac{1}{4y^2} = 1$ ✅
- **(C)** $\frac{1}{4x^2} + \frac{1}{2y^2} = 1$
- **(D)** $\frac{x^2}{4} + \frac{y^2}{2} = 1$

**Answer:** B

**Solution:**

equation of tangent $\frac{x}{a\sec\theta} + \frac{y}{b\,\mathrm{cosec}\,\theta} = 1$

$a = \sqrt{2}, \; b = 1$

$\frac{x}{\sqrt{2}\sec\theta} + \frac{y}{\mathrm{cosec}\,\theta} = 1$

mid point $(h, k)$

$h = \frac{\sqrt{2}\sec\theta}{2} \Rightarrow \cos\theta = \frac{1}{\sqrt{2}h}$

similarly $\sin\theta = \frac{1}{2k}$

square and add

$\frac{1}{2x^2} + \frac{1}{4y^2} = 1$


---

## Q23 · Continuity and Differentiability · OK · PDF page 36

If $x\log_e(\log_e x) - x^2 + y^2 = 4$ $(y \gt 0)$, then $\frac{dy}{dx}$ at $x = e$ is equal to :

- **(A)** $\frac{(1 + 2e)}{2\sqrt{4 + e^2}}$
- **(B)** $\frac{(1 + 2e)}{\sqrt{4 + e^2}}$
- **(C)** $\frac{(2e - 1)}{2\sqrt{4 + e^2}}$ ✅
- **(D)** $\frac{e}{\sqrt{4 + e^2}}$

**Answer:** C

**Solution:**

$x\log_e(\log_e x) - x^2 + y^2 = 4$ $(y \gt 0)$

$\log_e(\log_e x) + x\left[\frac{1}{\log_e x} \times \frac{1}{x}\right] - 2x + 2y\frac{dy}{dx} = 0$

at $x = e$

$e\log_e(\log_e e) - e^2 + y^2 = 4$

$y^2 = 4 + e^2$

$y = \sqrt{4 + e^2}$

at $x = e$

$0 + \left[\frac{1}{\log_e e}\right] - 2e + 2\sqrt{4 + e^2}\frac{dy}{dx} = 0$

$1 - 2e = -2\sqrt{4 + e^2}\frac{dy}{dx}$

$2e - 1 = 2\sqrt{4 + e^2}\frac{dy}{dx}$

$\frac{2e - 1}{2\sqrt{4 + e^2}} = \frac{dy}{dx}$


---

## Q24 · Application of Integrals · OK · PDF page 37

The area (in sq. units) of the region bounded by the curve $x^2 = 4y$ and the straight line $x = 4y - 2$ is :

- **(A)** $\frac{3}{4}$
- **(B)** $\frac{5}{4}$
- **(C)** $\frac{7}{8}$
- **(D)** $\frac{9}{8}$ ✅

**Answer:** D

**Solution:**

$x^2 = 4y$

and $x = 4y - 2$

<img src="images/jeemain-2019-01-11-s1-mat-q24/1.png" alt="the upward parabola x squared equals 4y and the straight line x = 4y - 2 crossing it at x = -1 and x = 2, with the region between the line and the parabola shaded">

$x + 2 = 4y \quad \ldots(1)$

$y = \frac{x + 2}{4}$

$(4y - 2)^2 = 4y$

$16y^2 + 4 - 16y = 4y$

$16y^2 - 20y + 4 = 0$

$4y^2 - 5y + 1 = 0$

$4y^2 - 4y - y + 1 = 0$

$4y(y - 1) - 1(y - 1) = 0$

$y = 1$ or $y = \frac{1}{4}$

Put in (1)

$x = 2$ or $x = -1$

calculate $= \frac{9}{8}$


---

## Q25 · Relations and Functions · OK · PDF page 37

Let $f : R \to R$ be defined by $f(x) = \frac{x}{1 + x^2}$, $x \in R$. Then the range of $f$ is

- **(A)** $\left[-\frac{1}{2}, \frac{1}{2}\right]$ ✅
- **(B)** $R - \left[-\frac{1}{2}, \frac{1}{2}\right]$
- **(C)** $(-1, 1) - \{0\}$
- **(D)** $R - [-1, 1]$

**Answer:** A

**Solution:**

$f(x) = \frac{x}{1 + x^2}$ ; $x \in R$

Range

$y = \frac{x}{1 + x^2}$

$y + yx^2 = x$

$yx^2 - x + y = 0$

$D \ge 0$

$1 - 4y^2 \ge 0$

$4y^2 - 1 \le 0$

$y \in \left[-\frac{1}{2}, \frac{1}{2}\right]$


---

## Q26 · Sequences and Series · OK · PDF page 38

Let $a_1, a_2, \ldots, a_{10}$ be a G.P. If $\frac{a_3}{a_1} = 25$, then $\frac{a_9}{a_5}$ equals

- **(A)** $5^3$
- **(B)** $2(5^2)$
- **(C)** $4(5^2)$
- **(D)** $5^4$ ✅

**Answer:** D

**Solution:**

$\frac{ar^2}{a} = 25$

$\frac{a_9}{a_5} = \frac{a \cdot r^8}{a \cdot r^4} = r^4 = (25)^2 = 5^4$


---

## Q27 · Trigonometric Functions · OK · PDF page 38

Let $f_k(x) = \frac{1}{k}(\sin^k x + \cos^k x)$ for $k = 1, 2, 3, \ldots$. Then for all $x \in R$, the value of $f_4(x) - f_6(x)$ is equal to

- **(A)** $\frac{1}{4}$
- **(B)** $\frac{5}{12}$
- **(C)** $\frac{-1}{12}$
- **(D)** $\frac{1}{12}$ ✅

**Answer:** D

**Solution:**

$f_k(x) = \frac{1}{k}(\sin^k x + \cos^k x)$

$f_4(x) - f_6(x)$

$f_4(x) - f_6(x) = \frac{1}{4}(\sin^4 x + \cos^4 x) - \frac{1}{6}(\sin^6 x + \cos^6 x)$

$= \frac{1}{4}(1 - 2\sin^2 x\cos^2 x) - \frac{1}{6}(1 - 3\sin^2 x\cos^2 x)$

$= \frac{1}{4} - \frac{1}{6} = \frac{1}{12}$


---

## Q28 · Complex Numbers and Quadratic Equations · OK · PDF page 38

Let $\left(-2 - \frac{1}{3}i\right)^3 = \frac{x + iy}{27}$ ($i = \sqrt{-1}$), where $x$ and $y$ are real numbers, then $y - x$ equals :

- **(A)** $-85$
- **(B)** 85
- **(C)** $-91$
- **(D)** 91 ✅

**Answer:** D

**Solution:**

$\left(-2 - \frac{i}{3}\right)^3 = \frac{x + iy}{27}$

$-1\left(2 + \frac{i}{3}\right)^3 = \frac{x + iy}{27}$

$-\left[8 + \frac{i^3}{27} + 3 \cdot 2 \cdot \frac{i}{3}\left(2 + \frac{i}{3}\right)\right] = \frac{x + iy}{27}$

$-\left[8 - \frac{i}{27} + 4i - \frac{2}{3}\right] = \frac{x + iy}{27}$

$-\frac{22}{3} - \frac{107i}{27} = \frac{x + iy}{27}$

$\frac{x}{27} = -\frac{22}{3}$

$x = -198$

$-\frac{107}{27} = \frac{y}{27}$

$y = -107$

$y - x = 91$


---

## Q29 · Probability · OK · PDF page 39

Two integers are selected at random from the set $\{1, 2, \ldots, 11\}$. Given that the sum of selected numbers is even, the conditional probability that both the numbers are even is :

- **(A)** $\frac{2}{5}$ ✅
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{7}{10}$
- **(D)** $\frac{3}{5}$

**Answer:** A

**Solution:**

Sum is even = Both are even + Both are odd

$= {}^5C_2 + {}^6C_2$

$= 10 + 15$

$= 25$

conditional probability that both are even $= \frac{10}{25} = \frac{2}{5}$


---

## Q30 · Conic Sections · OK · PDF page 39

Two circles with equal radii are intersecting at the points $(0, 1)$ and $(0, -1)$. The tangent at the point $(0, 1)$ to one of the circles passes through the centre of the other circle. Then the distance between the centres of these circles is :

- **(A)** $2\sqrt{2}$
- **(B)** $\sqrt{2}$
- **(C)** 2 ✅
- **(D)** 1

**Answer:** C

**Solution:**

$r^2 + r^2 = d^2$

<img src="images/jeemain-2019-01-11-s1-mat-q30/1.png" alt="two circles of equal radius r with centres C1 and C2 on the x-axis a distance d apart, intersecting at M(0, 1) and (0, -1), with O the midpoint of the common chord and the lines C1M and C2M drawn">

In $\Delta C_1MO$

$\left(\frac{\sqrt{2}\,r}{2}\right)^2 + 1^2 = r^2$

$r = \sqrt{2}$

distance between centre

$d^2 = 2(2)$

$d^2 = 4$

$d = 2$
