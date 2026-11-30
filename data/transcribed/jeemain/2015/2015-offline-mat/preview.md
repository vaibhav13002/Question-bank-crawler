# 2015 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2015/undated/careerpoint_que_1733380618.pdf`


---

## Q61 · Permutations and Combinations · OK · PDF page 26

Let A and B be two sets containing four and two elements respectively. Then the number of subsets of the set $A \times B$, each having at least three elements is :

- **(A)** 219 ✅
- **(B)** 256
- **(C)** 275
- **(D)** 510

**Answer:** A

**Solution:**

If $n(A) = 4$ elements and $n(B) = 2$ elements then $n(A \times B) = 4 \times 2 = 8$ elements

So, No. of subsets of $A \times B$ having 3 or more than 3 elements

$= {}^8C_3 + {}^8C_4 + \ldots + {}^8C_8$

$= 2^8 - {}^8C_0 - {}^8C_1 - {}^8C_2$

$= 256 - 1 - 8 - 28$

$= 219$


---

## Q62 · Complex Numbers and Quadratic Equations · OK · PDF page 26

A complex number z is said to be unimodular if $|z| = 1$. Suppose $z_1$ and $z_2$ are complex numbers such that $\frac{z_1 - 2z_2}{2 - z_1\overline{z_2}}$ is unimodular and $z_2$ is not unimodular. Then the point $z_1$ lies on a :

- **(A)** straight line parallel to x-axis
- **(B)** straight line parallel to y-axis
- **(C)** circle of radius 2 ✅
- **(D)** circle of radius $\sqrt{2}$

**Answer:** C

**Solution:**

$|z_2| \neq 1$ (given)

$\left|\frac{z_1 - 2z_2}{2 - z_1\overline{z_2}}\right| = 1$ (given)

$\Rightarrow |z_1 - 2z_2| = |2 - z_1\overline{z_2}|$

$\Rightarrow |z_1 - 2z_2|^2 = |2 - z_1\overline{z_2}|^2$ (squaring both the sides)

$\Rightarrow (z_1 - 2z_2)(\overline{z_1} - 2\overline{z_2}) = (2 - z_1\overline{z_2})(2 - \overline{z_1}z_2)$

$\Rightarrow z_1\overline{z_1} + 4z_2\overline{z_2} - 2z_2\overline{z_1} - 2z_1\overline{z_2} = 4 + z_1\overline{z_1}z_2\overline{z_2} - 2\overline{z_1}z_2 - 2z_1\overline{z_2}$

$|z_1|^2 + 4|z_2|^2 = 4 + |z_1|^2|z_2|^2$

$\Rightarrow |z_1|^2(|z_2|^2 - 1) = 4(|z_2|^2 - 1)$

$\Rightarrow |z_1|^2 = 4$ ($\because |z_2| \neq 1$)

$\Rightarrow |z_1| = 2$

$\Rightarrow z_1$ lies on circle centred at origin and radius $= 2$


---

## Q63 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let $\alpha$ and $\beta$ be the roots of equation $x^2 - 6x - 2 = 0$. If $a_n = \alpha^n - \beta^n$, for $n \geq 1$, then the value of $\frac{a_{10} - 2a_8}{2a_9}$ is equal to :

- **(A)** 6
- **(B)** $-6$
- **(C)** 3 ✅
- **(D)** $-3$

**Answer:** C

**Solution:**

Let $\alpha$ and $\beta$ be the roots of given equation $x^2 - 6x - 2 = 0$

$\alpha + \beta = 6$ $\ldots(1)$

$\alpha\beta = -2$ $\ldots(2)$

$a_n = \alpha^n - \beta^n$ (given)

$\frac{a_{10} - 2a_8}{2a_9} = \frac{(\alpha^{10} - \beta^{10}) + \alpha\beta(\alpha^8 - \beta^8)}{2(\alpha^9 - \beta^9)}$

$= \frac{\alpha(\alpha^9 - \beta^9) + \beta(\alpha^9 - \beta^9)}{2(\alpha^9 - \beta^9)}$

$= \frac{\alpha + \beta}{2}$

$= \frac{6}{2}$

$= 3$


---

## Q64 · Matrices · OK · PDF page 27

If $A = \begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ a & 2 & b \end{bmatrix}$ is a matrix satisfying the equation $AA^T = 9I$, where I is $3 \times 3$ identity matrix, then the ordered pair (a, b) is equal to :

- **(A)** $(2, -1)$
- **(B)** $(-2, 1)$
- **(C)** $(2, 1)$
- **(D)** $(-2, -1)$ ✅

**Answer:** D

**Solution:**

$A = \begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ a & 2 & b \end{bmatrix}$ (given)

$AA^T = 9I$ (given)

$\Rightarrow \begin{bmatrix} 1 & 2 & 2 \\ 2 & 1 & -2 \\ a & 2 & b \end{bmatrix}\begin{bmatrix} 1 & 2 & a \\ 2 & 1 & 2 \\ 2 & -2 & b \end{bmatrix} = \begin{bmatrix} 9 & 0 & 0 \\ 0 & 9 & 0 \\ 0 & 0 & 9 \end{bmatrix}$

$\Rightarrow \begin{bmatrix} 9 & 0 & a + 4 + 2b \\ 0 & 9 & 2a + 2 - 2b \\ a + 4 + 2b & 2a + 2 - 2b & a^2 + 4 + b^2 \end{bmatrix} = \begin{bmatrix} 9 & 0 & 0 \\ 0 & 9 & 0 \\ 0 & 0 & 9 \end{bmatrix}$

$\Rightarrow a + 2b = -4$ $\ldots(1)$

and $2a - 2b = -2$ $\ldots(2)$

Adding, $3a = -6$

$a = -2$

$b = -1$


---

## Q65 · Determinants · OK · PDF page 27

The set of all values of $\lambda$ for which the system of linear equations :

$2x_1 - 2x_2 + x_3 = \lambda x_1$

$2x_1 - 3x_2 + 2x_3 = \lambda x_2$

$-x_1 + 2x_2 = \lambda x_3$

has a non-trivial solution,

- **(A)** is an empty set
- **(B)** is a singleton
- **(C)** contains two elements ✅
- **(D)** contains more than two elements

**Answer:** C

**Solution:**

$2x_1 - 2x_2 + x_3 = \lambda x_1$, $2x_1 - 3x_2 + 2x_3 = \lambda x_2$, $-x_1 + 2x_2 = \lambda x_3$ (given system of equation)

On simplification

$\Rightarrow x_1(2 - \lambda) - 2x_2 + x_3 = 0$ $\ldots(1)$

$2x_1 - (3 + \lambda)x_2 + 2x_3 = 0$ $\ldots(2)$

$x_1 - 2x_2 + \lambda x_3 = 0$ $\ldots(3)$

Homogenous system of equation have nontrivial solution iff $\Delta = 0$

$\Delta = \begin{vmatrix} 2 - \lambda & -2 & 1 \\ 2 & -(3 + \lambda) & 2 \\ 1 & -2 & \lambda \end{vmatrix} = 0$

$C_1 \to C_1 + C_2 + C_3$

$\Delta = \begin{vmatrix} 1 - \lambda & -2 & 1 \\ 1 - \lambda & -(3 + \lambda) & 2 \\ -(1 - \lambda) & -2 & \lambda \end{vmatrix} = 0$

$\Rightarrow (1 - \lambda)\begin{vmatrix} 1 & -2 & 1 \\ 1 & -(3 + \lambda) & 2 \\ -1 & -2 & \lambda \end{vmatrix} = 0$

$(1 - \lambda)[\{1(-3\lambda - \lambda^2) + 4\} + 2\{(\lambda + 2)\} + 1\{-2 - (3 + \lambda)\}] = 0$

$(1 - \lambda)[-3\lambda - \lambda^2 + 4 + 2\lambda + 4 - 2 - 3 - \lambda] = 0$

$(1 - \lambda)(-\lambda^2 - 2\lambda + 3) = 0$

$(\lambda - 1)(\lambda^2 + 2\lambda - 3) = 0$

$(\lambda - 1)(\lambda - 1)(\lambda + 3) = 0$

$\lambda = 1, 1, -3$

$\lambda = \{1, -3\}$

So, 2 values of $\lambda$


---

## Q66 · Permutations and Combinations · OK · PDF page 28

The number of integers greater than 6,000 that can be formed, using the digits 3, 5, 6, 7 and 8, without repetition, is :

- **(A)** 216
- **(B)** 192 ✅
- **(C)** 120
- **(D)** 72

**Answer:** B

**Solution:**

Using digits $\to 3, 5, 6, 7, 8$

Case-I : four digit numbers greater than 6000

$\underset{\text{TH}}{3} \times \underset{\text{H}}{4} \times \underset{\text{T}}{3} \times \underset{\text{U}}{2} = 72$

Case-II : five digit numbers

$\underset{\text{TTH}}{5} \times \underset{\text{TH}}{4} \times \underset{\text{H}}{3} \times \underset{\text{T}}{2} \times \underset{\text{U}}{1} = 120$

So, total numbers $=$ Case-I $+$ Case-II

$= 72 + 120$

$= 192$


---

## Q67 · Binomial Theorem · OK · PDF page 28

The sum of coefficients of integral powers of x in the binomial expansion of $(1 - 2\sqrt{x})^{50}$ is :

- **(A)** $\frac{1}{2}(3^{50} + 1)$ ✅
- **(B)** $\frac{1}{2}(3^{50})$
- **(C)** $\frac{1}{2}(3^{50} - 1)$
- **(D)** $\frac{1}{2}(2^{50} + 1)$

**Answer:** A

**Solution:**

$[1 - 2\sqrt{x}\,]^{50} = {}^{50}C_0 - {}^{50}C_1(2\sqrt{x}) + {}^{50}C_2(2\sqrt{x})^2 - \ldots + {}^{50}C_{50}(2\sqrt{x})^{50}$ $\ldots(1)$

$[1 + 2\sqrt{x}\,]^{50} = {}^{50}C_0 + {}^{50}C_1(2\sqrt{x}) + {}^{50}C_2(2\sqrt{x})^2 + \ldots + {}^{50}C_{50}(2\sqrt{x})^{50}$ $\ldots(2)$

Both adding (1) and (2)

$(1 - 2\sqrt{x})^{50} + (1 + 2\sqrt{x})^{50} = 2[{}^{50}C_0 + {}^{50}C_2(2\sqrt{x})^2 + {}^{50}C_4(2\sqrt{x})^4 + \ldots + {}^{50}C_{50}(2\sqrt{x})^{50}]$

Put $x = 1$

$(1 - 2)^{50} + (1 + 2)^{50} = 2[\text{sum of coeff. of integral powers of } x]$

$\frac{1 + 3^{50}}{2} = S$


---

## Q68 · Sequences and Series · OK · PDF page 28

If m is the A.M. of two distinct real numbers $\ell$ and n ($\ell, n > 1$) and $G_1$, $G_2$ and $G_3$ are three geometric means between $\ell$ and n, then $G_1^4 + 2G_2^4 + G_3^4$ equals.

- **(A)** $4\ell^2mn$
- **(B)** $4\ell m^2n$ ✅
- **(C)** $4\ell mn^2$
- **(D)** $4\ell^2m^2n^2$

**Answer:** B

**Solution:**

A.M. $= m = \frac{\ell + n}{2}$ $\ldots(1)$ ($\ell, n > 1$)

$\ell, G_1, G_2, G_3, n$ are in G.P. (By definition)

$G_1 = \ell r$, $G_2 = \ell r^2$, $G_3 = \ell r^3$, $n = \ell r^4$, where (c.r.) $= r = \left(\frac{n}{\ell}\right)^{1/4} \Rightarrow r^4 = \frac{n}{\ell}$

$\Rightarrow G_1^4 + 2G_2^4 + G_3^4$

$= (\ell r)^4 + 2(\ell r^2)^4 + (\ell r^3)^4$

$= \ell^4r^4(1 + 2r^4 + r^8)$

$= \ell^4\cdot\left(\frac{n}{\ell}\right)\left(1 + \frac{2n}{\ell} + \frac{n^2}{\ell^2}\right)$

$= \ell^4\cdot\left(\frac{n}{\ell}\right)\left(1 + \frac{n}{\ell}\right)^2$

$= \ell\cdot n\cdot(\ell + n)^2$

$= \ell n\cdot(2m)^2$

$= 4\ell nm^2$

Alter : check for 1, 2, 4, 8, 16


---

## Q69 · Sequences and Series · OK · PDF page 29

The sum of first 9 terms of the series

$\frac{1^3}{1} + \frac{1^3 + 2^3}{1 + 3} + \frac{1^3 + 2^3 + 3^3}{1 + 3 + 5} + \ldots$ is :

- **(A)** 71
- **(B)** 96 ✅
- **(C)** 142
- **(D)** 192

**Answer:** B

**Solution:**

General Term $(T_r) = \frac{1^3 + 2^3 + \ldots + r^3}{1 + 3 + 5 + \ldots + (2r - 1)}$

$T_r = \frac{\left(\frac{r(r + 1)}{2}\right)^2}{r^2} = \frac{(r + 1)^2}{4}$

$S_n = \displaystyle\sum_{r=1}^{n} T_r$

$S_9 = \frac{1}{4}\displaystyle\sum_{r=1}^{9}(r + 1)^2$

$= \frac{1}{4}[2^2 + 3^2 + \ldots + 10^2]$

$= \frac{1}{4}[1^2 + 2^2 + \ldots + 10^2 - 1^2]$

$= \frac{1}{4}\left[\frac{10 \times 11 \times 21}{6} - 1\right]$

$= \frac{1}{4}[385 - 1] = \frac{1}{4} \times 384$

$= 96$


---

## Q70 · Limits and Derivatives · OK · PDF page 29

$\displaystyle\lim_{x \to 0}\frac{(1 - \cos 2x)(3 + \cos x)}{x\tan 4x}$ is equal to :

- **(A)** 4
- **(B)** 3
- **(C)** 2 ✅
- **(D)** $\frac{1}{2}$

**Answer:** C

**Solution:**

$\displaystyle\lim_{x \to 0}\frac{(1 - \cos 2x)(3 + \cos x)}{x\tan 4x}$

$= \displaystyle\lim_{x \to 0}\frac{2\sin^2 x}{x^2} \times \frac{4x}{\tan 4x} \times \frac{1}{4} \times (3 + \cos x)$

$= 2 \times 1 \times \frac{1}{4} \times 4 = 2$


---

## Q71 · Continuity and Differentiability · OK · PDF page 29

If the function $g(x) = \begin{cases} k\sqrt{x + 1}, & 0 \leq x \leq 3 \\ mx + 2, & 3 \lt x \leq 5 \end{cases}$ is differentiable, then the value of $k + m$ is :

- **(A)** 2 ✅
- **(B)** $\frac{16}{5}$
- **(C)** $\frac{10}{3}$
- **(D)** 4

**Answer:** A

**Solution:**

Since function is differentiable at $x = 3$ it must be continuous at $x = 3$, also

$f(3) = f(3 + h) = f(3 - h)$

$k\sqrt{3 + 1} = \displaystyle\lim_{h \to 0} m(3 + h) + 2 = \lim_{h \to 0} k\sqrt{3 - h + 1}$

$2k = 3m + 2 = 2k$ $\ldots(1)$

Now differentiable at $x = 3$

$f'(3 + h) = m$

$f'(3 - h) = \frac{d}{dx}(k\sqrt{x + 1}) = k\frac{1}{2\sqrt{x + 1}}$

at $x = 3$, $\frac{k}{4}$

hence $m = \frac{k}{4}$

$k = 4m$ $\ldots(2)$

Solving (1) and (2) we get

$m = \frac{2}{5}$, $k = \frac{8}{5}$

$k + m = \frac{2}{5} + \frac{8}{5} = 2$


---

## Q72 · Application of Derivatives · OK · PDF page 30

The normal to the curve, $x^2 + 2xy - 3y^2 = 0$, at (1, 1) :

- **(A)** does not meet the curve again
- **(B)** meets the curve again in the second quadrant
- **(C)** meets the curve again in the third quadrant
- **(D)** meets the curve again in the fourth quadrant ✅

**Answer:** D

**Solution:**

Given curve $x^2 + 2xy - 3y^2 = 0$ is a pair of straight lines.

Lines are $x - y = 0$ &amp; $x + 3y = 0$, normal at $P(1, 1)$ will be perpendicular to line $x - y = 0$

$\therefore N : x + y = 2$

It will intersect the curve again at $x + 3y = 0$

$\therefore$ intersection point is obtained by solving $x + y = 2$ &amp; $x + 3y = 0$

i.e., $Q(3, -1)$ in fourth quadrant.

<img src="images/jeemain-2015-offline-mat-q72/1.png" alt="The lines x minus y equals 0 and x plus 3y equals 0 crossing at the origin, with the point P(1, 1) on the first line and the normal from P meeting the second line at Q(3, minus 1) in the fourth quadrant">


---

## Q73 · Application of Derivatives · OK · PDF page 30

Let f(x) be a polynomial of degree four having extreme values at $x = 1$ and $x = 2$. If $\displaystyle\lim_{x \to 0}\left[1 + \frac{f(x)}{x^2}\right] = 3$, then f(2) is equal to :

- **(A)** $-8$
- **(B)** $-4$
- **(C)** 0 ✅
- **(D)** 4

**Answer:** C

**Solution:**

f(x) is poly. of degree 4 so let $f(x) = a + bx + cx^2 + dx^3 + ex^4$

so $\displaystyle\lim_{x \to 0}\frac{a + bx + cx^2 + dx^3 + ex^4}{x^2} = 2$

$a = 0, b = 0, c = 2$

so $f(x) = 2x^2 + dx^3 + ex^4$ $\ldots(1)$

As f(x) is extremum at $x = 1, 2$

so, $f'(x) = 4x + 3dx^2 + 4ex^3$

$f'(1) = 4 + 3d + 4e = 0$ $\ldots(2)$

$f'(2) = 8 + 12d + 32e = 0$

$\Rightarrow 2 + 3d + 8e = 0$ $\ldots(3)$

Subtracting, $2 - 4e = 0 \Rightarrow e = \frac{1}{2}$

$2 + 3d + 4 = 0 \Rightarrow d = -2$

From (1) $f(x) = 2x^2 - 2x^3 + \frac{1}{2}x^4$

$f(2) = 8 - 16 + 8 = 0$


---

## Q74 · Integrals · OK · PDF page 31

The integral $\displaystyle\int\frac{dx}{x^2(x^4 + 1)^{3/4}}$ equals :

- **(A)** $\left(\frac{x^4 + 1}{x^4}\right)^{\frac{1}{4}} + c$
- **(B)** $(x^4 + 1)^{\frac{1}{4}} + c$
- **(C)** $-(x^4 + 1)^{\frac{1}{4}} + c$
- **(D)** $-\left(\frac{x^4 + 1}{x^4}\right)^{\frac{1}{4}} + c$ ✅

**Answer:** D

**Solution:**

$\displaystyle\int\frac{dx}{x^2(x^4 + 1)^{3/4}} = \int\frac{dx}{x^2\cdot x^3(1 + x^{-4})^{3/4}}$

Put $1 + x^{-4} = t^4$, so $-4x^{-5}dx = 4t^3dt$, $dx = -\frac{t^3dt}{x^{-5}}$

$\displaystyle\int\frac{dx}{x^5(t^4)^{3/4}}\left(\frac{-t^3dt}{x^{-5}}\right) = -\int 1\,dt$

$= -t + C$

$= -(1 + x^{-4})^{1/4} + C$

$= -\frac{(x^4 + 1)^{1/4}}{x} + C$


---

## Q75 · Integrals · OK · PDF page 31

The integral $\displaystyle\int_2^4\frac{\log x^2}{\log x^2 + \log(36 - 12x + x^2)}\,dx$ is equal to :

- **(A)** 2
- **(B)** 4
- **(C)** 1 ✅
- **(D)** 6

**Answer:** C

**Solution:**

$I = \displaystyle\int_2^4\frac{\log x^2\,dx}{\log x^2 + \log(6 - x)^2}$

Now by using the property $\displaystyle\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx$

$I = \displaystyle\int_2^4\frac{\log(2 + 4 - x)^2\,dx}{\log(2 + 4 - x)^2 + \log(6 - (2 + 4 - x))^2}$

$2I = \displaystyle\int_2^4\frac{\log x^2}{\log x^2 + \log(6 - x)^2} + \frac{\log(6 - x)^2}{\log(6 - x)^2 + \log x^2}\,dx$

$= \displaystyle\int_2^4 1\,dx = (x)_2^4$

$I = \frac{4 - 2}{2} = 1$


---

## Q76 · Application of Integrals · OK · PDF page 31

The area (in sq. units) of the region described by $\{(x, y) : y^2 \leq 2x \text{ and } y \geq 4x - 1\}$ is :

- **(A)** $\frac{7}{32}$
- **(B)** $\frac{5}{64}$
- **(C)** $\frac{15}{64}$
- **(D)** $\frac{9}{32}$ ✅

**Answer:** D

**Solution:**

We have $y^2 \leq 2x$, $y \geq 4x - 1$

<img src="images/jeemain-2015-offline-mat-q76/1.png" alt="The parabola y squared equals 2x opening to the right and the line y equals 4x minus 1 through (1/4, 0) and (0, minus 1), meeting the parabola at the points with y equal to minus 1/2 and y equal to 1; the region between the line and the parabola is shaded">

by solving $y^2 = 2x$, $y = 4x - 1$

$(4x - 1)^2 = 2x$

$16x^2 - 8x + 1 = 2x$

$16x^2 - 10x + 1 = 0$

$16x^2 - 8x - 2x + 1 = 0$

$8x(2x - 1) - 1(2x - 1) = 0$

$(2x - 1)(8x - 1) = 0$

$x = \frac{1}{2}, \frac{1}{8}$

at $x = \frac{1}{2}$, $y = 1$

at $x = \frac{1}{8}$, $y = -\frac{1}{2}$

Required area = area of line with y axis $-$ area of parabola with y axis

$= \displaystyle\int_{-1/2}^{1}\left(\left(\frac{y + 1}{4}\right) - \frac{y^2}{2}\right)dy$

$= \frac{1}{4}\left(\frac{y^2}{2} + y\right)_{-1/2}^{1} - \frac{1}{2 \times 3}\cdot(y^3)_{-1/2}^{1}$

$= \frac{1}{4}\left[\left(\frac{1}{2} + 1\right) - \left(\frac{1}{8} - \frac{1}{2}\right)\right] - \frac{1}{6}\left[\left(1 + \frac{1}{8}\right)\right]$

$= \frac{1}{4}\left(\frac{15}{8}\right) - \frac{1}{6} \times \frac{9}{8}$

$= \frac{15}{32} - \frac{3}{16} = \frac{9}{32}$


---

## Q77 · Differential Equations · OK · PDF page 32

Let y(x) be the solution of the differential equation :

$(x\log x)\dfrac{dy}{dx} + y = 2x\log x$, $(x \geq 1)$.

Then y(e) is equal to :

- **(A)** e
- **(B)** 0
- **(C)** 2 ✅
- **(D)** 2e

**Answer:** C

> ⚠️ The source calls the question flawed because the equation is divided by x log x, which vanishes at x = 1. But putting x = 1 in the equation itself forces y(1) = 0, which fixes C = 2 in y log x = 2(x log x - x) + C, so y(e) = 2 uniquely, option 3.

**Solution:**

In this question the condition $x \geq 1$ is wrong because when we divide by $x\log x$ then x can not be equal to 1, so the question is logically wrong.

$x\log x\dfrac{dy}{dx} + y = 2x\log x$ $\ldots(1)$

divide by $x\log x$

$\dfrac{dy}{dx} + \dfrac{y}{x\log x} = 2$

above equation is linear differential equation

Now I.F. $= e^{\int\frac{dx}{x\log x}} = e^{\log(\log x)} = \log x$

$y\cdot\log x = \displaystyle\int 2\cdot\log x\,dx$

$y\log x = 2(x\log x - x) + C$ $\ldots(2)$

From given equation (1), $x\log x\dfrac{dy}{dx} + y = 2\log x$

at $x = 1$, $0 + y = 0$

$y = 0$

from equation (2) at $x = 1$, $y = 0$, we get $C = 2$

again at $x = e$, $y\log e = 2(e\log e - e) + 2$

$y = 2$


---

## Q78 · Straight Lines · OK · PDF page 33

The number of points, having both co-ordinates as integers, that lie in the interior of the triangle with vertices (0, 0), (0, 41) and (41, 0) is :

- **(A)** 901
- **(B)** 861
- **(C)** 820
- **(D)** 780 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2015-offline-mat-q78/1.png" alt="Triangle OAB with O(0, 0), A(41, 0) and B(0, 41) on the axes; the integer points inside it are marked row by row, such as (1, 1), (1, 39), (1, 40), (39, 1) and (40, 1)">

Total number of integral points lie interior of the triangle are

$\Rightarrow 39 + 38 + 37 + \ldots + 3 + 2 + 1$

$\Rightarrow 1 + 2 + 3 + \ldots + 39$ (it's a A.P.)

$\therefore$ Sum of n terms in A.P.

$\Rightarrow S_n = \frac{n}{2}(a + \ell) = \frac{39}{2}(1 + 39)$

$= 39 \times 20 = 780$

Alter : positive integral solutions of $x + y \lt 41$

$= {}^{40}C_2$

$= \frac{40 \times 39}{2} = 780$


---

## Q79 · Straight Lines · OK · PDF page 33

Locus of the image of the point (2, 3) in the line $(2x - 3y + 4) + k(x - 2y + 3) = 0$, $k \in R$, is a :

- **(A)** Straight line parallel to x-axis
- **(B)** Straight line parallel to y-axis
- **(C)** Circle of radius $\sqrt{2}$ ✅
- **(D)** Circle of radius $\sqrt{3}$

**Answer:** C

**Solution:**

Line $(2x - 3y + 4) + k(x - 2y + 3) = 0$, i.e. $L_1 + kL_2 = 0$

$\therefore L_1 : 2x - 3y + 4 = 0$ $\ldots(1)$

$L_2 : x - 2y + 3 = 0$ $\ldots(2)$

Solve (1) &amp; (2) $\Rightarrow P(1, 2)$

<img src="images/jeemain-2015-offline-mat-q79/1.png" alt="The point Q(2, 3) and its image R(h, k) in the line L1 plus k L2 equals 0 passing through P(1, 2), with PQ and PR marked equal and QR perpendicular to the line">

$\therefore$ Locus of point R is $PQ = PR$

$\Rightarrow \sqrt{(2 - 1)^2 + (3 - 2)^2} = \sqrt{(h - 1)^2 + (k - 2)^2}$

$\Rightarrow 1 + 1 = h^2 + 1 - 2h + k^2 + 4 - 4k$

$\Rightarrow x^2 + y^2 - 2x - 4y + 3 = 0$

$\therefore$ radius of the circle is $\sqrt{1 + 4 - 3} = \sqrt{2}$


---

## Q80 · Conic Sections · OK · PDF page 33

The number of common tangents to the circles $x^2 + y^2 - 4x - 6y - 12 = 0$ and $x^2 + y^2 + 6x + 18y + 26 = 0$, is :

- **(A)** 1
- **(B)** 2
- **(C)** 3 ✅
- **(D)** 4

**Answer:** C

**Solution:**

$x^2 + y^2 - 4x - 6y - 12 = 0$ $\ldots(1)$

Centre $C_1(2, 3)$ &amp; radius $(r_1) = \sqrt{4 + 9 + 12} = 5$

&amp; $x^2 + y^2 + 6x + 18y + 26 = 0$ $\ldots(2)$

centre $C_2(-3, -9)$ &amp; radius $(r_2) = \sqrt{9 + 81 - 26} = 8$

<img src="images/jeemain-2015-offline-mat-q80/1.png" alt="Two circles with centres C1 and C2 and radii r1 and r2 touching each other externally; the three common tangents are marked 1, 2 and 3, where 3 passes through the point of contact">

$\therefore C_1C_2 = \sqrt{(2 + 3)^2 + (3 + 9)^2} = \sqrt{25 + 144} = 13$

&amp; $r_1 + r_2 = 5 + 8 = 13$

i.e. $C_1C_2 = (r_1 + r_2)$

So, Both circle touches each other externally

$\therefore$ Total number of common tangents are equal to 3


---

## Q81 · Conic Sections · OK · PDF page 34

The area (in sq. units) of the quadrilateral formed by the tangents at the end points of the latera recta to the ellipse $\frac{x^2}{9} + \frac{y^2}{5} = 1$, is :

- **(A)** $\frac{27}{4}$
- **(B)** 18
- **(C)** $\frac{27}{2}$
- **(D)** 27 ✅

**Answer:** D

**Solution:**

$\frac{x^2}{9} + \frac{y^2}{5} = 1$

$\because a^2 = 9$; $b^2 = 5$

$\therefore$ eccentricity $e = \sqrt{1 - \frac{b^2}{a^2}} = \sqrt{1 - \frac{5}{9}} = \frac{2}{3}$

$\therefore L_1\left(ae, \frac{b^2}{a}\right) = \left(2, \frac{5}{3}\right)$

<img src="images/jeemain-2015-offline-mat-q81/1.png" alt="The ellipse x squared over 9 plus y squared over 5 equals 1 with its latera recta L1L1' and L2L2' drawn; the tangents at their end points form the quadrilateral PQRT, with P on the positive x-axis, Q on the positive y-axis, R on the negative x-axis and T on the negative y-axis; the triangle PCQ in the first quadrant is shaded">

Equation of tangent at point $L_1$ is

$\Rightarrow \frac{x(2)}{9} + \frac{y(5/3)}{5} = 1$

$\Rightarrow \frac{2x}{9} + \frac{y}{3} = 1$

$\Rightarrow 2x + 3y = 9$

$\therefore$ coordinates of the points P &amp; Q are $\left(\frac{9}{2}, 0\right)$ &amp; $(0, 3)$ respectively

$\therefore$ (Area of quadrilateral PQRT) $= 4(\text{Area of } \triangle PCQ)$

$= 4\left\{\frac{1}{2}(CP)(CQ)\right\}$

$= 2\left(\frac{9}{2}\right)(3) = 27$


---

## Q82 · Conic Sections · OK · PDF page 35

Let O be the vertex and Q be any point on the parabola, $x^2 = 8y$. If the point P divides the line segment OQ internally in the ratio 1 : 3, then the locus of P is :

- **(A)** $x^2 = y$
- **(B)** $y^2 = x$
- **(C)** $y^2 = 2x$
- **(D)** $x^2 = 2y$ ✅

**Answer:** D

**Solution:**

$x^2 = 8y$ $\ldots(1)$

given $\frac{OP}{PQ} = \frac{1}{3}$

Let $P(h, k) \Rightarrow$ locus ?

<img src="images/jeemain-2015-offline-mat-q82/1.png" alt="The parabola x squared equals 8y opening upward with vertex O(0, 0); a line from O meets the parabola at Q(2at, at squared) equal to (4t, 2t squared), with the point P on the segment OQ">

By (1) $4a = 8 \Rightarrow a = 2$

$\therefore$ By section formula

$h = \frac{1(4t) + 3(0)}{1 + 3} = t$ $\ldots(2)$

$k = \frac{1(2t^2) + 3(0)}{1 + 3} = \frac{t^2}{2}$ $\ldots(3)$

From (2) &amp; (3)

$k = \frac{h^2}{2}$

$\therefore$ Required locus is $x^2 = 2y$


---

## Q83 · Three Dimensional Geometry · OK · PDF page 35

The distance of the point (1, 0, 2) from the point of intersection of the line $\frac{x - 2}{3} = \frac{y + 1}{4} = \frac{z - 2}{12}$ and the plane $x - y + z = 16$, is :

- **(A)** $2\sqrt{14}$
- **(B)** 8
- **(C)** $3\sqrt{21}$
- **(D)** 13 ✅

**Answer:** D

**Solution:**

$P(1, 0, 2)$

$\frac{x - 2}{3} = \frac{y + 1}{4} = \frac{z - 2}{12} = \lambda$ (let) $\ldots(1)$

$x - y + z = 16$ $\ldots(2)$

<img src="images/jeemain-2015-offline-mat-q83/1.png" alt="A line, marked 1, piercing a plane, marked 2, at the point Q">

let, any point lies on the line is $Q(3\lambda + 2, 4\lambda - 1, 12\lambda + 2)$

$\because$ Point Q lies on the plane, then by (2)

$\Rightarrow (3\lambda + 2) - (4\lambda - 1) + (12\lambda + 2) = 16$

$\Rightarrow 11\lambda + 5 = 16$

$\Rightarrow \lambda = 1$

$\therefore Q(5, 3, 14)$

$\therefore$ Distance between the points P &amp; Q is

$PQ = \sqrt{(5 - 1)^2 + (3 - 0)^2 + (14 - 2)^2} = \sqrt{16 + 9 + 144} = 13$


---

## Q84 · Three Dimensional Geometry · OK · PDF page 35

The equation of the plane containing the line $2x - 5y + z = 3$; $x + y + 4z = 5$ and parallel to the plane, $x + 3y + 6z = 1$, is :

- **(A)** $2x + 6y + 12z = 13$
- **(B)** $x + 3y + 6z = -7$
- **(C)** $x + 3y + 6z = 7$ ✅
- **(D)** $2x + 6y + 12z = -13$

**Answer:** C

**Solution:**

Equation of the plane which containing the line $2x - 5y + z = 3$; $x + y + 4z = 5$ is

$\Rightarrow (2x - 5y + z - 3) + \lambda(x + y + 4z - 5) = 0$ $\ldots(1)$

$\because$ Plane (1) is parallel to the plane $x + 3y + 6z = 1$ $\ldots(2)$

$\therefore \frac{(2 + \lambda)}{1} = \frac{(\lambda - 5)}{3} = \frac{(4\lambda + 1)}{6}$

by (1) &amp; (2)

$\Rightarrow 6 + 3\lambda = \lambda - 5$

$\Rightarrow 2\lambda = -11$

$\Rightarrow \lambda = -\frac{11}{2}$

Put in (1)

$\Rightarrow (2x - 5y + z - 3) - \frac{11}{2}(x + y + 4z - 5) = 0$

$\Rightarrow 4x - 10y + 2z - 6 - 11x - 11y - 44z + 55 = 0$

$\Rightarrow -7x - 21y - 42z + 49 = 0$

$\Rightarrow x + 3y + 6z = 7$


---

## Q85 · Vector Algebra · OK · PDF page 36

Let $\vec{a}$, $\vec{b}$ and $\vec{c}$ be three non-zero vectors such that no two of them are collinear and $(\vec{a} \times \vec{b}) \times \vec{c} = \frac{1}{3}|\vec{b}||\vec{c}|\vec{a}$. If $\theta$ is the angle between vectors $\vec{b}$ and $\vec{c}$, then a value of $\sin\theta$ is :

- **(A)** $\frac{2\sqrt{2}}{3}$ ✅
- **(B)** $\frac{-\sqrt{2}}{3}$
- **(C)** $\frac{2}{3}$
- **(D)** $\frac{-2\sqrt{3}}{3}$

**Answer:** A

**Solution:**

$\because (\vec{a} \times \vec{b}) \times \vec{c} = \frac{1}{3}|\vec{b}||\vec{c}|\vec{a}$

$\Rightarrow -\vec{c} \times (\vec{a} \times \vec{b}) = \frac{1}{3}|\vec{b}||\vec{c}|\vec{a}$

$\Rightarrow -\{\vec{a}(\vec{c}\cdot\vec{b}) - \vec{b}(\vec{c}\cdot\vec{a})\} = \frac{1}{3}|\vec{b}||\vec{c}|\vec{a}$

$\Rightarrow \vec{b}(\vec{c}\cdot\vec{a}) - \vec{a}(\vec{c}\cdot\vec{b}) = \frac{1}{3}|\vec{b}||\vec{c}|\vec{a}$

$\Rightarrow \vec{b}(\vec{c}\cdot\vec{a}) - \vec{a}\left\{\vec{c}\cdot\vec{b} + \frac{1}{3}|\vec{b}||\vec{c}|\right\} = \vec{0}$

$\because \vec{a}$ &amp; $\vec{b}$ are two non-zero non collinear vectors, then

$\Rightarrow \vec{c}\cdot\vec{a} = 0$ (so $\vec{c} \perp \vec{a}$) and $\vec{c}\cdot\vec{b} + \frac{1}{3}|\vec{b}||\vec{c}| = 0$

$\Rightarrow |\vec{c}||\vec{b}|\cos\theta = -\frac{1}{3}|\vec{b}||\vec{c}|$

$\cos\theta = \frac{-1}{3}$

<img src="images/jeemain-2015-offline-mat-q85/1.png" alt="A right-angled triangle with hypotenuse 3, base 1 and height the square root of 8, equal to 2 root 2, and angle theta between the hypotenuse and the base">

$\therefore \sin\theta = \frac{2\sqrt{2}}{3}$


---

## Q86 · Probability · OK · PDF page 36

If 12 identical balls are to be placed in 3 identical boxes, then the probability that one of the boxes contains exactly 3 balls is :

- **(A)** $\frac{55}{3}\left(\frac{2}{3}\right)^{11}$ ✅
- **(B)** $55\left(\frac{2}{3}\right)^{10}$
- **(C)** $220\left(\frac{1}{3}\right)^{12}$
- **(D)** $22\left(\frac{1}{3}\right)^{11}$

**Answer:** A

> ⚠️ The source calls the question conceptually flawed (identical balls and boxes). Read as intended, each ball goes independently into one of the 3 boxes and a given box must hold exactly 3 balls: 12C3 x 2^9 / 3^12 = (55/3)(2/3)^11, option 1, the official answer; no other option fits any reading.

**Solution:**

Conceptual mistake in question due to two reasons

1. Examiner has assumed that one particular bag will have exactly 3 balls.

2. Answer will come if bags and balls are considered as different.

Total ways $= (3)^{12}$

Fav. ways $= {}^{12}C_3 \times (2)^9$

$\therefore$ Prob. $= \frac{{}^{12}C_3 \times (2)^9}{(3)^{12}}$

$= \frac{\frac{12 \times 11 \times 10}{6} \times (2)^9}{(3)^{12}}$

$= \frac{55 \times (2)^{11}}{(3)^{12}}$

$= \frac{55}{3}\left(\frac{2}{3}\right)^{11}$


---

## Q87 · Statistics · OK · PDF page 37

The mean of the data set comprising of 16 observations is 16. If one of the observation valued 16 is deleted and three new observations valued 3, 4 and 5 are added to the data, then the mean of the resultant data, is

- **(A)** 16.8
- **(B)** 16.0
- **(C)** 15.8
- **(D)** 14.0 ✅

**Answer:** D

**Solution:**

given that $\overline{x} = 16$ and $n = 16$

$\because \overline{x} = \frac{\sum_{n=1}^{16} x}{n}$

$\Rightarrow \displaystyle\sum_{n=1}^{16} x = 256$

One observation 16 is deleted and three new observations 3, 4, 5 are added

$\therefore$ Sum of new observations $\sum X = 256 - 16 + (3 + 4 + 5) = 252$

New mean $\overline{X} = \frac{\sum X}{n}$

$\overline{X} = \frac{252}{18} = 14$


---

## Q88 · Trigonometric Functions · OK · PDF page 37

If the angles of elevation of the top of a tower from three collinear points A, B and C, on a line leading to the foot of the tower, are $30^\circ$, $45^\circ$ and $60^\circ$ respectively, then the ratio, AB : BC, is :

- **(A)** $\sqrt{3} : 1$ ✅
- **(B)** $\sqrt{3} : \sqrt{2}$
- **(C)** $1 : \sqrt{3}$
- **(D)** $2 : 3$

**Answer:** A

**Solution:**

<img src="images/jeemain-2015-offline-mat-q88/1.png" alt="A tower DE of height h with collinear points C, B and A on the ground to the right of its foot D; the angles of elevation of the top E are 60 degrees at C, 45 degrees at B and 30 degrees at A, with DC equal to z, CB equal to y and BA equal to x">

Let height of the tower is h

In $\triangle EDC$, $\tan 60^\circ = \frac{h}{z} \Rightarrow z = \frac{h}{\sqrt{3}}$

and in $\triangle EDB$, $\tan 45^\circ = \frac{h}{y + z}$

$\Rightarrow h = y + z$

$\Rightarrow y = h - \frac{h}{\sqrt{3}} = \left(\frac{\sqrt{3} - 1}{\sqrt{3}}\right)h$

In $\triangle EDA$, $\tan 30^\circ = \frac{h}{x + y + z} \Rightarrow x + y + z = \sqrt{3}h$

$\Rightarrow x = \sqrt{3}h - \frac{h}{\sqrt{3}} - h + \frac{h}{\sqrt{3}}$

$x = (\sqrt{3} - 1)h$

$\therefore \frac{x}{y} = \frac{\sqrt{3}}{1}$


---

## Q89 · Inverse Trigonometric Functions · OK · PDF page 38

Let $\tan^{-1}y = \tan^{-1}x + \tan^{-1}\left(\frac{2x}{1 - x^2}\right)$, where $|x| \lt \frac{1}{\sqrt{3}}$, then a value of y is :

- **(A)** $\frac{3x - x^3}{1 - 3x^2}$ ✅
- **(B)** $\frac{3x + x^3}{1 - 3x^2}$
- **(C)** $\frac{3x - x^3}{1 + 3x^2}$
- **(D)** $\frac{3x + x^3}{1 + 3x^2}$

**Answer:** A

**Solution:**

$\tan^{-1}y = \tan^{-1}x + \tan^{-1}\left(\frac{2x}{1 - x^2}\right)$

$\Rightarrow \tan^{-1}y = \tan^{-1}x + 2\tan^{-1}x$ ($\because |x| \lt \frac{1}{\sqrt{3}}$)

$\Rightarrow \tan^{-1}y = 3\tan^{-1}x$

$\Rightarrow \tan^{-1}y = \tan^{-1}\left(\frac{3x - x^3}{1 - 3x^2}\right)$

$y = \frac{3x - x^3}{1 - 3x^2}$


---

## Q90 · Sets · OK · PDF page 38

The negation of $\sim s \vee (\sim r \wedge s)$ is equivalent to :

- **(A)** $s \wedge \sim r$
- **(B)** $s \wedge (r \wedge \sim s)$
- **(C)** $s \vee (r \vee \sim s)$
- **(D)** $s \wedge r$ ✅

**Answer:** D

> ⚠️ The taxonomy has no Mathematical Reasoning chapter, so this question is filed under Sets.

**Solution:**

$\Rightarrow \sim(\sim s \vee (\sim r \wedge s))$

$= s \wedge \sim(\sim r \wedge s)$

$= s \wedge (r \vee \sim s)$

$= (s \wedge r) \vee (s \wedge \sim s)$

$= (s \wedge r) \vee c$

$= s \wedge r$
