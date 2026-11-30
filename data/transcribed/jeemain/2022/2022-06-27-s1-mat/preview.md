# 27 Jun 2022 Shift 1 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-06-27-s1/careerpoint_que_1733313121.pdf`


---

## Q61 · Complex Numbers and Quadratic Equations · OK · PDF page 24

The area of the polygon, whose vertices are the non-real roots of the equation $\bar{z} = iz^2$ is :

- **(A)** $\frac{3\sqrt{3}}{4}$ ✅
- **(B)** $\frac{3\sqrt{3}}{2}$
- **(C)** $\frac{3}{2}$
- **(D)** $\frac{3}{4}$

**Answer:** A

**Solution:**

$\bar{z} = iz^2$

Let $z = x + iy$

$x - iy = i(x^2 - y^2 + 2xiy)$

$x - iy = i(x^2 - y^2) - 2xy$

$\therefore x = -2yx$ or $x^2 - y^2 = -y$

$x = 0$ or $y = -\frac{1}{2}$

Case-I

$x = 0$

$-y^2 = -y$

$y = 0, 1$

Case-II

$y = -\frac{1}{2}$

$\Rightarrow x^2 - \frac{1}{4} = \frac{1}{2} \Rightarrow x = \pm\frac{\sqrt{3}}{2}$

$z = \left\{0, i, \frac{\sqrt{3}}{2} - \frac{i}{2}, \frac{-\sqrt{3}}{2} - \frac{i}{2}\right\}$

Area of polygon $= \frac{1}{2}\left|\begin{matrix} 0 & 1 & 1 \\ \frac{\sqrt{3}}{2} & \frac{-1}{2} & 1 \\ \frac{-\sqrt{3}}{2} & \frac{-1}{2} & 1 \end{matrix}\right|$

$= \frac{1}{2}\left|-\sqrt{3} - \frac{\sqrt{3}}{2}\right| = \frac{3\sqrt{3}}{4}$


---

## Q62 · Determinants · OK · PDF page 24

Let the system of linear equations $x + 2y + z = 2$, $\alpha x + 3y - z = \alpha$, $-\alpha x + y + 2z = -\alpha$ be inconsistent. Then $\alpha$ is equal to :

- **(A)** $\frac{5}{2}$
- **(B)** $-\frac{5}{2}$
- **(C)** $\frac{7}{2}$
- **(D)** $-\frac{7}{2}$ ✅

**Answer:** D

**Solution:**

$x + 2y + z = 2$

$\alpha x + 3y - z = \alpha$

$-\alpha x + y + 2z = -\alpha$

$\Delta = \left|\begin{matrix} 1 & 2 & 1 \\ \alpha & 3 & -1 \\ -\alpha & 1 & 2 \end{matrix}\right| = 1(6 + 1) - 2(2\alpha - \alpha) + 1(\alpha + 3\alpha)$

$= 7 + 2\alpha$

$\Delta = 0 \Rightarrow \alpha = -\frac{7}{2}$

$\Delta_1 = \left|\begin{matrix} 2 & 2 & 1 \\ \alpha & 3 & -1 \\ -\alpha & 1 & 2 \end{matrix}\right| = 14 + 2\alpha \neq 0$ for $\alpha = -\frac{7}{2}$

$\therefore$ For no solution $\alpha = -\frac{7}{2}$


---

## Q63 · Sequences and Series · OK · PDF page 25

If $x = \displaystyle\sum_{n=0}^{\infty} a^n,\ y = \sum_{n=0}^{\infty} b^n,\ z = \sum_{n=0}^{\infty} c^n$, where a, b, c are in A.P. and $|a| \lt 1$, $|b| \lt 1$, $|c| \lt 1$, $abc \neq 0$, then :

- **(A)** x, y, z are in A.P.
- **(B)** x, y, z are in G.P.
- **(C)** $\frac{1}{x}, \frac{1}{y}, \frac{1}{z}$ are in A.P. ✅
- **(D)** $\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 1 - (a + b + c)$

**Answer:** C

**Solution:**

$x = \displaystyle\sum_{n=0}^{\infty} a^n = \frac{1}{1 - a};\ y = \sum_{n=0}^{\infty} b^n = \frac{1}{1 - b};\ z = \sum_{n=0}^{\infty} c^n = \frac{1}{1 - c}$

Now,

$a, b, c \to$ AP

$1 - a, 1 - b, 1 - c \to$ AP

$\frac{1}{1 - a}, \frac{1}{1 - b}, \frac{1}{1 - c} \to$ HP

$x, y, z \to$ HP

$\therefore \frac{1}{x}, \frac{1}{y}, \frac{1}{z} \to$ AP


---

## Q64 · Differential Equations · OK · PDF page 25

Let $\dfrac{dy}{dx} = \dfrac{ax - by + a}{bx + cy + a}$, where a, b, c are constants, represent a circle passing through the point (2, 5). Then the shortest distance of the point (11, 6) from this circle is

- **(A)** 10
- **(B)** 8 ✅
- **(C)** 7
- **(D)** 5

**Answer:** B

**Solution:**

$\dfrac{dy}{dx} = \dfrac{ax - by + a}{bx + cy + a}$

$\Rightarrow bx\,dy + cy\,dy + a\,dy = ax\,dx - by\,dx + a\,dx$

$\Rightarrow cy\,dy + a\,dy - ax\,dx - a\,dx + b(x\,dy + y\,dx) = 0$

$\Rightarrow c\displaystyle\int y\,dy + a\int dy - a\int x\,dx - a\int dx + b\int d(xy) = 0$

$\Rightarrow \dfrac{cy^2}{2} + ay - \dfrac{ax^2}{2} - ax + bxy = k$

$\Rightarrow ax^2 - cy^2 + 2ax - 2ay - 2bxy = k$

Above equation is circle

$\Rightarrow a = -c$ and $b = 0$

$ax^2 + ay^2 + 2ax - 2ay = k$

$\Rightarrow x^2 + y^2 + 2x - 2y = \lambda$ $\left[\lambda = \dfrac{k}{a}\right]$

Passes through (2, 5)

$4 + 25 + 4 - 10 = \lambda \Rightarrow \lambda = 23$

Circle $\equiv x^2 + y^2 + 2x - 2y - 23 = 0$

Centre $(-1, 1)$, $r = \sqrt{(-1)^2 + 1^2 + 23} = 5$

Shortest distance of (11, 6) $= \sqrt{12^2 + 5^2} - 5$

$= 13 - 5$

$= 8$


---

## Q65 · Limits and Derivatives · OK · PDF page 26

Let a be an integer such that $\displaystyle\lim_{x \to 7} \frac{18 - [1 - x]}{[x - 3a]}$ exists, where [t] is greatest integer $\leq t$. Then a is equal to :

- **(A)** -6 ✅
- **(B)** -2
- **(C)** 2
- **(D)** 6

**Answer:** A

**Solution:**

$\displaystyle\lim_{x \to 7} \frac{18 - [1 - x]}{[x - 3a]}$ exist and $a \in I$.

$= \displaystyle\lim_{x \to 7} \frac{17 - [-x]}{[x - 3a]}$ exist

RHL $= \displaystyle\lim_{x \to 7^+} \frac{17 - [-x]}{[x] - 3a} = \frac{25}{7 - 3a}$ $\left[a \neq \frac{7}{3}\right]$

LHL $= \displaystyle\lim_{x \to 7^-} \frac{17 - [-x]}{[x] - 3a} = \frac{24}{6 - 3a}$ $[a \neq 2]$

For limit to exist

LHL = RHL

$\frac{25}{7 - 3a} = \frac{24}{6 - 3a}$

$\Rightarrow \frac{25}{7 - 3a} = \frac{8}{2 - a}$

$\therefore a = -6$


---

## Q66 · Application of Derivatives · OK · PDF page 26

The number of distinct real roots of $x^4 - 4x + 1 = 0$ is :

- **(A)** 4
- **(B)** 2 ✅
- **(C)** 1
- **(D)** 0

**Answer:** B

**Solution:**

$f(x) = x^4 - 4x + 1 = 0$

$f'(x) = 4x^3 - 4$

$= 4(x - 1)(x^2 + 1 + x)$

$f(1) = -2$

<img src="images/jeemain-2022-06-27-s1-mat-q66/1.png" alt="graph of y = f(x) with a single minimum at x = 1 where y = -2; the curve cuts the x-axis at two points, one on either side of x = 1, and meets the y-axis above the origin">

$\Rightarrow$ Two solution


---

## Q67 · Application of Derivatives · OK · PDF page 27

The lengths of the sides of a triangle are $10 + x^2$, $10 + x^2$ and $20 - 2x^2$. If for $x = k$, the area of the triangle is maximum, then $3k^2$ is equal to :

- **(A)** 5
- **(B)** 8
- **(C)** 10 ✅
- **(D)** 12

**Answer:** C

**Solution:**

<img src="images/jeemain-2022-06-27-s1-mat-q67/1.png" alt="isosceles triangle ABC with equal sides AC and BC of length 10 + x squared and base AB; CD is the perpendicular from C to AB with right angle at D; AD = 10 - x squared">

$CD = \sqrt{(10 + x^2)^2 - (10 - x^2)^2} = 2\sqrt{10}\,|x|$

Area $= \frac{1}{2} \times CD \times AB = \frac{1}{2} \times 2\sqrt{10}\,|x|\,(20 - 2x^2)$

$A = \sqrt{10}\,|x|\,(10 - x^2)$

$\frac{dA}{dx} = \sqrt{10}\,\frac{|x|}{x}(10 - x^2) + \sqrt{10}\,|x|\,(-2x) = 0$

$\Rightarrow 10 - x^2 = 2x^2$

$3x^2 = 10$

$x = k$

$3k^2 = 10$


---

## Q68 · Continuity and Differentiability · OK · PDF page 28

If $\cos^{-1}\left(\frac{y}{2}\right) = \log_e\left(\frac{x}{5}\right)^5,\ |y| \lt 2$, then :

- **(A)** $x^2y'' + xy' - 25y = 0$
- **(B)** $x^2y'' - xy' - 25y = 0$
- **(C)** $x^2y'' - xy' + 25y = 0$
- **(D)** $x^2y'' + xy' + 25y = 0$ ✅

**Answer:** D

**Solution:**

$\cos^{-1}\left(\frac{y}{2}\right) = \log_e\left(\frac{x}{5}\right)^5,\ |y| \lt 2$

Differentiating on both side

$-\dfrac{1}{\sqrt{1 - \left(\frac{y}{2}\right)^2}} \times \dfrac{y'}{2} = \dfrac{5}{\frac{x}{5}} \times \dfrac{1}{5}$ $\Rightarrow \dfrac{-xy'}{2} = 5\sqrt{1 - \left(\frac{y}{2}\right)^2}$

Square on both side

$\dfrac{x^2y'^2}{4} = 25\left(\dfrac{4 - y^2}{4}\right)$

Diff on both side

$2xy'^2 + 2y'y''x^2 = -25 \times 2yy'$

$xy' + y''x^2 + 25y = 0$


---

## Q69 · Integrals · OK · PDF page 28

If $\displaystyle\int \frac{(x^2 + 1)e^x}{(x + 1)^2}\,dx = f(x)e^x + C$, where C is a constant, then $\dfrac{d^3f}{dx^3}$ at $x = 1$ is equal to :

- **(A)** $-\frac{3}{4}$
- **(B)** $\frac{3}{4}$ ✅
- **(C)** $-\frac{3}{2}$
- **(D)** $\frac{3}{2}$

**Answer:** B

**Solution:**

$I = \displaystyle\int \frac{e^x(x^2 + 1)}{(x + 1)^2}\,dx = f(x)e^x + c$

$= \displaystyle\int \frac{e^x(x^2 - 1 + 1 + 1)}{(x + 1)^2}\,dx$

$= \displaystyle\int e^x\left[\frac{x - 1}{x + 1} + \frac{2}{(x + 1)^2}\right]dx$

$= e^x\left(\frac{x - 1}{x + 1}\right) + c$

$\therefore f(x) = \frac{x - 1}{x + 1}$

$f(x) = 1 - \frac{2}{x + 1}$

$f'(x) = 2\left(\frac{1}{x + 1}\right)^2$

$f''(x) = -4\left(\frac{1}{x + 1}\right)^3$

$f'''(x) = \frac{12}{(x + 1)^4}$

for $x = 1$

$f'''(1) = \frac{12}{2^4} = \frac{12}{16} = \frac{3}{4}$


---

## Q70 · Integrals · OK · PDF page 29

The value of the integral $\displaystyle\int_{-2}^{2} \frac{|x^3 + x|}{(e^{x|x|} + 1)}\,dx$ is equal to:

- **(A)** $5e^2$
- **(B)** $3e^{-2}$
- **(C)** 4
- **(D)** 6 ✅

**Answer:** D

> ⚠️ The printed question reads e^x|x| in the denominator; the solution (and the intended integrand) is e^{x|x|}, which is how it is typed here.

**Solution:**

$I = \displaystyle\int_{-2}^{2} \left|\frac{|x^3 + x|}{e^{x|x|} + 1}\right| dx$ $\ldots$(i)

$I = \displaystyle\int_{-2}^{2} \left|\frac{|x^3 + x|}{e^{-x|x|} + 1}\right| dx$ $\ldots$(ii)

$2I = \displaystyle\int_{-2}^{2} |x^3 + x|\,dx$

$2I = 2\displaystyle\int_0^2 |x^3 + x|\,dx$

$I = \displaystyle\int_0^2 (x^3 + x)\,dx$

$= \left[\frac{x^4}{4} + \frac{x^2}{2}\right]_0^2$

$= \left(\frac{16}{4} + \frac{4}{2}\right) - 0 = 4 + 2 = 6$


---

## Q71 · Differential Equations · OK · PDF page 29

If $\dfrac{dy}{dx} + \dfrac{2^{x - y}(2^y - 1)}{2^x - 1} = 0,\ x, y \gt 0,\ y(1) = 1$, then $y(2)$ is equal to :

- **(A)** $2 + \log_2 3$
- **(B)** $2 + \log_3 2$
- **(C)** $2 - \log_3 2$
- **(D)** $2 - \log_2 3$ ✅

**Answer:** D

**Solution:**

$\dfrac{dy}{dx} + \dfrac{2^{x - y}(2^y - 1)}{2^x - 1} = 0,\ x, y \gt 0,\ y(1) = 1$

$\dfrac{dy}{dx} = -\dfrac{2^x(2^y - 1)}{2^y(2^x - 1)}$

$\displaystyle\int \frac{2^y}{2^y - 1}\,dy = -\int \frac{2^x}{2^x - 1}\,dx$

$\dfrac{\log_e(2^y - 1)}{\log_e 2} = -\dfrac{\log_e(2^x - 1)}{\log_e 2} + \dfrac{\log_e c}{\log_e 2}$

$\Rightarrow |(2^y - 1)(2^x - 1)| = c$

$\because y(1) = 1$

$\therefore c = 1$

$\Rightarrow |(2^y - 1)(2^x - 1)| = 1$

For $x = 2$

$|(2^y - 1)\,3| = 1$

$2^y - 1 = \frac{1}{3} \Rightarrow 2^y = \frac{4}{3}$

Taking log to base 2.

$\therefore y = 2 - \log_2 3$


---

## Q72 · Straight Lines · OK · PDF page 30

In an isosceles triangle ABC, the vertex A is (6, 1) and the equation of the base BC is $2x + y = 4$. Let the point B lie on the line $x + 3y = 7$. If $(\alpha, \beta)$ is the centroid of $\triangle ABC$, then $15(\alpha + \beta)$ is equal to :

- **(A)** 39
- **(B)** 41
- **(C)** 51 ✅
- **(D)** 63

**Answer:** C

**Solution:**

<img src="images/jeemain-2022-06-27-s1-mat-q72/1.png" alt="triangle ABC with vertex A(6, 1) at the top; B and C lie on the horizontal line 2x + y = 4, with B to the left of C; the line x + 3y = 7 passes through B sloping down to the right">

$\left.\begin{matrix} 2x + y = 4 \\ 2x + 6y = 14 \end{matrix}\right\}\ y = 2, x = 3$

$B(1, 2)$

Let $C(k, 4 - 2k)$

Now $AB^2 = AC^2$

$5^2 + (-1)^2 = (6 - k)^2 + (-3 + 2k)^2$

$\Rightarrow 5k^2 - 24k + 19 = 0$

$(5k - 19)(k - 1) = 0 \Rightarrow k = \frac{19}{5}$

$C\left(\frac{19}{5}, -\frac{18}{5}\right)$

Centroid $(\alpha, \beta)$

$\alpha = \dfrac{6 + 1 + \frac{19}{5}}{3} = \dfrac{18}{5}$

$\beta = \dfrac{1 + 2 - \frac{18}{5}}{3} = -\dfrac{1}{5}$

Now $15(\alpha + \beta)$

$15\left(\frac{17}{5}\right) = 51$


---

## Q73 · Conic Sections · OK · PDF page 30

Let the eccentricity of an ellipse $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1,\ a \gt b$, be $\dfrac{1}{4}$. If this ellipse passes through the point $\left(-4\sqrt{\dfrac{2}{5}}, 3\right)$, then $a^2 + b^2$ is equal to :

- **(A)** 29
- **(B)** 31 ✅
- **(C)** 32
- **(D)** 34

**Answer:** B

**Solution:**

$\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$

$\Rightarrow \dfrac{\left(-4\sqrt{\frac{2}{5}}\right)^2}{a^2} + \dfrac{9}{b^2} = 1$

$\Rightarrow \dfrac{32}{5a^2} + \dfrac{9}{b^2} = 1$ $\ldots$(i)

$a^2(1 - e^2) = b^2$

$a^2\left(1 - \dfrac{1}{16}\right) = b^2$

$15a^2 = 16b^2 \Rightarrow a^2 = \dfrac{16b^2}{15}$

From (i)

$\dfrac{6}{b^2} + \dfrac{9}{b^2} = 1 \Rightarrow b^2 = 15$ & $a^2 = 16$

$a^2 + b^2 = 15 + 16 = 31$


---

## Q74 · Three Dimensional Geometry · OK · PDF page 31

If two straight lines whose direction cosines are given by the relations $l + m - n = 0$, $3l^2 + m^2 + cnl = 0$ are parallel, then the positive value of c is :

- **(A)** 6 ✅
- **(B)** 4
- **(C)** 3
- **(D)** 2

**Answer:** A

> ⚠️ The printed working factorised c^2 - 4c - 12 as (c - 4)(c + 3) and ended at c = 4 (option 2). The correct factorisation (c - 6)(c + 2) gives c = 6, matching the key (option A); the last two steps have been corrected.

**Solution:**

$l + m - n = 0 \Rightarrow n = l + m$

$3l^2 + m^2 + cnl = 0$

$3l^2 + m^2 + cl(l + m) = 0$

$= 3l^2 + m^2 + cl(l + m) = 0$

$= (3 + c)l^2 + clm + m^2 = 0$

$= (3 + c)\left(\dfrac{l}{m}\right)^2 + c\left(\dfrac{l}{m}\right) + 1 = 0$

$\because$ Lines are parallel

$D = 0$

$c^2 - 4(3 + c) = 0$

$c^2 - 4c - 12 = 0$

$(c - 6)(c + 2) = 0$

$c = 6$ (as $c \gt 0$)


---

## Q75 · Vector Algebra · OK · PDF page 31

Let $\vec{a} = \hat{i} + \hat{j} - \hat{k}$ and $\vec{c} = 2\hat{i} - 3\hat{j} + 2\hat{k}$. then the number of vectors $\vec{b}$ such that $\vec{b} \times \vec{c} = \vec{a}$ and $|\vec{b}| \in \{1, 2, \ldots, 10\}$ is :

- **(A)** 0 ✅
- **(B)** 1
- **(C)** 2
- **(D)** 3

**Answer:** A

**Solution:**

$\vec{a} = \hat{i} + \hat{j} - \hat{k}$

$\vec{c} = 2\hat{i} - 3\hat{j} + 2\hat{k}$

Now, $\vec{b} \times \vec{c} = \vec{a}$

$\vec{c} \cdot (\vec{b} \times \vec{c}) = \vec{c} \cdot \vec{a}$

$\vec{c} \cdot \vec{a} = 0$

$\Rightarrow (\hat{i} + \hat{j} - \hat{k})(2\hat{i} - 3\hat{j} + 2\hat{k}) = 0$

$= 2 - 3 - 2 = 0$

$\Rightarrow -3 = 0$ (Not possible)

$\Rightarrow$ No possible value of $\vec{b}$ is possible.


---

## Q76 · Probability · OK · PDF page 32

Five numbers, $x_1, x_2, x_3, x_4, x_5$, are randomly selected from the numbers 1, 2, 3, $\ldots$, 18 and are arranged in the increasing order $(x_1 \lt x_2 \lt x_3 \lt x_4 \lt x_5)$. The probability that $x_2 = 7$ and $x_4 = 11$ is:

- **(A)** $\frac{1}{136}$
- **(B)** $\frac{1}{72}$
- **(C)** $\frac{1}{68}$ ✅
- **(D)** $\frac{1}{34}$

**Answer:** C

**Solution:**

Total cases $= {}^{18}C_5$

Favourable cases

${}^6C_1$ (Select $x_1$), ${}^3C_1$ (Select $x_3$), ${}^7C_1$ (Select $x_5$)

$P = \dfrac{6 \cdot 3 \cdot 7}{{}^{18}C_5} = \dfrac{1}{68}$


---

## Q77 · Probability · OK · PDF page 32

Let X be a random variable having binomial distribution B(7, p). If $P(X = 3) = 5P(X = 4)$, then the sum of the mean and the variance of X is:

- **(A)** $\frac{105}{16}$
- **(B)** $\frac{7}{16}$
- **(C)** $\frac{77}{36}$ ✅
- **(D)** $\frac{49}{16}$

**Answer:** C

**Solution:**

Given $P(X = 3) = 5P(X = 4)$ and $n = 7$

$\Rightarrow {}^7C_3\,p^3q^4 = 5 \cdot {}^7C_4\,p^4q^3$

$\Rightarrow q = 5p$ and also $p + q = 1$

$\Rightarrow p = \frac{1}{6}$ and $q = \frac{5}{6}$

Mean $= \frac{7}{6}$ and variance $= \frac{35}{36}$

Mean + Variance $= \frac{7}{6} + \frac{35}{36} = \frac{77}{36}$


---

## Q78 · Trigonometric Functions · OK · PDF page 32

The value of $\cos\left(\dfrac{2\pi}{7}\right) + \cos\left(\dfrac{4\pi}{7}\right) + \cos\left(\dfrac{6\pi}{7}\right)$ is equal to :

- **(A)** -1
- **(B)** $-\frac{1}{2}$ ✅
- **(C)** $-\frac{1}{3}$
- **(D)** $-\frac{1}{4}$

**Answer:** B

**Solution:**

$\cos\dfrac{2\pi}{7} + \cos\dfrac{4\pi}{7} + \cos\dfrac{6\pi}{7} = \dfrac{\sin 3\left(\frac{\pi}{7}\right)}{\sin\frac{\pi}{7}}\cos\left(\dfrac{\frac{2\pi}{7} + \frac{6\pi}{7}}{2}\right)$

$= \dfrac{\sin\left(\frac{3\pi}{7}\right)\cos\left(\frac{4\pi}{7}\right)}{\sin\left(\frac{\pi}{7}\right)}$

$= \dfrac{2\sin\frac{4\pi}{7}\cos\frac{4\pi}{7}}{2\sin\frac{\pi}{7}}$

$= \dfrac{\sin\left(\frac{8\pi}{7}\right)}{2\sin\frac{\pi}{7}} = \dfrac{-\sin\frac{\pi}{7}}{2\sin\frac{\pi}{7}} = \dfrac{-1}{2}$


---

## Q79 · Inverse Trigonometric Functions · OK · PDF page 33

$\sin^{-1}\left(\sin\dfrac{2\pi}{3}\right) + \cos^{-1}\left(\cos\dfrac{7\pi}{6}\right) + \tan^{-1}\left(\tan\dfrac{3\pi}{4}\right)$ is equal to :

- **(A)** $\frac{11\pi}{12}$ ✅
- **(B)** $\frac{17\pi}{12}$
- **(C)** $\frac{31\pi}{12}$
- **(D)** $-\frac{3\pi}{4}$

**Answer:** A

**Solution:**

$\sin^{-1}\left(\dfrac{\sqrt{3}}{2}\right) + \cos^{-1}\left(\dfrac{-\sqrt{3}}{2}\right) + \tan^{-1}(-1)$

$= \dfrac{\pi}{3} + \dfrac{5\pi}{6} - \dfrac{\pi}{4}$

$= \dfrac{4\pi + 10\pi - 3\pi}{12} = \dfrac{11\pi}{12}$


---

## Q80 · Sets · OK · PDF page 33

The boolean expression $(\sim(p \wedge q)) \vee q$ is equivalent to:

- **(A)** $q \to (p \wedge q)$
- **(B)** $p \to q$
- **(C)** $p \to (p \to q)$
- **(D)** $p \to (p \vee q)$ ✅

**Answer:** D

> ⚠️ In the printed truth table the first row of the column for (~(p ∧ q)) ∨ q is F, which is a slip: with p = q = T the expression is T, so the column is T, T, T, T and matches p → (p ∨ q). The header of the fourth column is printed as ~p ∧ q but holds the values of ~(p ∧ q). The key (option 4) is correct.

**Solution:**

Making truth table

<table><tr><th>p</th><th>q</th><th>$p \wedge q$</th><th>$\sim p \wedge q$</th><th>$(\sim(p \wedge q)) \vee q$</th><th>$p \vee q$</th><th>$p \to q$</th><th>$p \to (p \vee q)$</th></tr><tr><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td></tr><tr><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td><td>F</td><td>T</td></tr><tr><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr><tr><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td></tr></table>

The column $(\sim(p \wedge q)) \vee q$ and the column $p \to (p \vee q)$ are both tautology.

$\therefore (\sim(p \wedge q)) \vee q \equiv p \to (p \vee q)$


---

## Q81 · Relations and Functions · OK · PDF page 33

Let $f : R \to R$ be a function defined by $f(x) = \dfrac{2e^{2x}}{e^{2x} + e}$. Then $f\left(\dfrac{1}{100}\right) + f\left(\dfrac{2}{100}\right) + f\left(\dfrac{3}{100}\right) + \ldots + f\left(\dfrac{99}{100}\right)$ is equal to $\_\_\_\_$.


**Answer:** 99 (± 0)

> ⚠️ The solution writes the denominator as e^{2x} + e^x (and e^{1-x} for f(1-x)), but the question has e^{2x} + e; the answer 99 follows from the question's function.

**Solution:**

$f(x) = \dfrac{2e^{2x}}{e^{2x} + e^x}$ and $f(1 - x) = \dfrac{2e^{2 - 2x}}{e^{2 - 2x} + e^{1 - x}}$

$\therefore \dfrac{f(x) + f(1 - x)}{2} = 1$

i.e. $f(x) + f(1 - x) = 2$

$\therefore f\left(\dfrac{1}{100}\right) + f\left(\dfrac{2}{100}\right) + \ldots + f\left(\dfrac{99}{100}\right)$

$= \displaystyle\sum_{x=1}^{49}\left[f\left(\dfrac{x}{100}\right) + f\left(1 - \dfrac{x}{100}\right)\right] + f\left(\dfrac{1}{2}\right)$

$= 49 \times 2 + 1 = 99$


---

## Q82 · Complex Numbers and Quadratic Equations · OK · PDF page 34

If the sum of all the roots of the equation $e^{2x} - 11e^x - 45e^{-x} + \dfrac{81}{2} = 0$ is $\log_e p$, the p is equal to $\_\_\_\_$.


**Answer:** 45 (± 0)

**Solution:**

Let $e^x = t$ then equation reduces to

$t^2 - 11t - \dfrac{45}{t} + \dfrac{81}{2} = 0$

$\Rightarrow 2t^3 - 22t^2 + 81t - 90 = 0$ $\ldots$(i)

if roots of $e^{2x} - 11e^x - 45e^{-x} + \dfrac{81}{2} = 0$ are $\alpha, \beta, \gamma$ then roots of (i) will be $e^{\alpha}, e^{\beta}, e^{\gamma}$; using product of roots

$e^{\alpha_1}e^{\alpha_2}e^{\alpha_3} = 45$

$\Rightarrow \alpha_1 + \alpha_2 + \alpha_3 = \ln 45 \Rightarrow p = 45$


---

## Q83 · Matrices · OK · PDF page 34

The positive value of the determinant of the matrix A, whose $\mathrm{Adj}(\mathrm{Adj})(A) = \begin{pmatrix} 14 & 28 & -14 \\ -14 & 14 & 28 \\ 28 & -14 & 14 \end{pmatrix}$, is $\_\_\_\_$.


**Answer:** 14 (± 0)

> ⚠️ The determinant expansion in the source is garbled; the expansion typed here is the correct one and gives the same final value.

**Solution:**

$|\mathrm{adj}(\mathrm{adj})(A)| = |A|^{2^2} = |A|^4$

$\therefore |A|^4 = \left|\begin{matrix} 14 & 28 & -14 \\ -14 & 14 & 28 \\ 28 & -14 & 14 \end{matrix}\right|$

$(14)^3\left|\begin{matrix} 1 & 2 & -1 \\ -1 & 1 & 2 \\ 2 & -1 & 1 \end{matrix}\right|$

$= (14)^3\,[1(1 + 2) - 2(-1 - 4) + (-1)(1 - 2)]$

$|A|^4 = (14)^4 \Rightarrow |A| = 14$


---

## Q84 · Permutations and Combinations · OK · PDF page 34

The number of ways, 16 identical cubes, of which 11 are blue and rest are red, can be placed in a row so that between any two red cubes there should be at least 2 blue cubes, is $\_\_\_\_$.


**Answer:** 56 (± 0)

> ⚠️ The source's figure shows five red boxes with labels x\_1 ... x\_6 for the gaps and ends; it is described in words in the solution instead of being cropped. The solution's step 'x\_2 + ... + x\_5 >= 2' means each of the four inner gaps holds at least 2 blue cubes (the source's statement is loose).

**Solution:**

First we arrange 5 red cubes in a row and assume $x_1, x_2, x_3, x_4, x_5$, and $x_6$ number of blue cubes between them ($x_1$ before the first red cube, $x_2, \ldots, x_5$ in the four gaps between red cubes, $x_6$ after the last red cube).

Here, $x_1 + x_2 + x_3 + x_4 + x_5 + x_6 = 11$

and $x_2 + x_3 + x_4 + x_5 \geq 2$

So, $x_1 + x_2 + x_3 + x_4 + x_5 + x_6 = 3$

No. of solutions $= {}^8C_5 = 56$


---

## Q85 · Binomial Theorem · OK · PDF page 34

If the coefficient of $x^{10}$ in the binomial expansion of $\left(\dfrac{\sqrt{x}}{5^{\frac{1}{4}}} + \dfrac{\sqrt{5}}{x^{\frac{1}{3}}}\right)^{60}$ is $5^k \cdot l$, where $l, k \in N$ and $l$ is co-prime to 5, then k is equal to $\_\_\_\_$.


**Answer:** 5 (± 0)

**Solution:**

$T_{r+1} = {}^{60}C_r\left(x^{\frac{1}{2}}\right)^{60 - r}\left(x^{-\frac{1}{3}}\right)^r\left(5^{-\frac{1}{4}}\right)^{60 - r}\left(5^{\frac{1}{2}}\right)^r$

for $x^{10}$: $\dfrac{60 - r}{2} - \dfrac{r}{3} = 10$

$\Rightarrow 180 - 3r - 2r = 60$

$\Rightarrow r = 24$

$\therefore$ Coeff. of $x^{10} = \dfrac{{}^{60}C_{24}\,5^{12}}{5^9} = 5^k \cdot l$

as $l$ and 5 are coprime

$k = 3 +$ exponent of 5 in ${}^{60}C_{24}$

$= 3 + \left(\left[\dfrac{60}{5}\right] + \left[\dfrac{60}{5^2}\right] - \left[\dfrac{24}{5}\right] - \left[\dfrac{24}{5^2}\right] - \left[\dfrac{36}{5}\right] - \left[\dfrac{36}{5^2}\right]\right)$

$= 3 + (12 + 2 - 4 - 0 - 7 - 1)$

$= 3 + 2 = 5$


---

## Q86 · Application of Integrals · BONUS · PDF page 35

Let $A_1 = \{(x, y) : |x| \leq y^2,\ |x| + 2y \leq 8\}$ and $A_2 = \{(x, y) : |x| + |y| \leq k\}$. If $27(\text{Area } A_1) = 5(\text{Area } A_2)$, then k is equal to $\_\_\_\_$.


**Answer:** 6 (± 0)

> ⚠️ As printed, A1 is unbounded below: for negative y both |x| ≤ y^2 and |x| + 2y ≤ 8 hold over ever wider strips, so its area is infinite and no k works. Taking only the part above the x-axis, as the working does, gives area 40/3 and k = 6, which is kept as the value.

**Solution:**

<img src="images/jeemain-2022-06-27-s1-mat-q86/1.png" alt="the parabolas x = y squared and x = -y squared meeting at the origin, and the lines x + 2y = 8 and -x + 2y = 8 meeting at (0, 4); the points (-4, 2), (0, 4) and (4, 2) are marked and the region above the x-axis between the parabolas and under the two lines is shaded">

Required area (above x-axis)

$A_1 = 2\displaystyle\int_0^4 \left(\dfrac{8 - x}{2} - \sqrt{x}\right)dx$

$= 2\left(16 - \dfrac{16}{4} - \dfrac{8}{3/2}\right) = \dfrac{40}{3}$

and $A_2 = 4\left(\dfrac{1}{2}k^2\right) = 2k^2$

<img src="images/jeemain-2022-06-27-s1-mat-q86/2.png" alt="the square |x| + |y| = k, with vertices (K, 0), (0, K), (-K, 0) and (0, -K) on the axes, shaded and labelled A2">

$\therefore 27 \cdot \dfrac{40}{3} = 5(2k^2)$

$\Rightarrow k = 6$

$*\ A_1$ is

<img src="images/jeemain-2022-06-27-s1-mat-q86/3.png" alt="the region A1 without the above-x-axis restriction: between the two parabolas and below the two lines, extending downwards without bound, shaded grey">

Which tends to infinity if not mentioned above x-axis


---

## Q87 · Sequences and Series · OK · PDF page 36

If the sum of the first ten terms of the series $\dfrac{1}{5} + \dfrac{2}{65} + \dfrac{3}{325} + \dfrac{4}{1025} + \dfrac{5}{2501} + \ldots$ is $\dfrac{m}{n}$, where m and n are co-prime numbers, then $m + n$ is equal to $\_\_\_\_$.


**Answer:** 276 (± 0)

**Solution:**

$T_r = \dfrac{r}{(2r^2)^2 + 1}$

$= \dfrac{r}{(2r^2 + 1)^2 - (2r)^2}$

$= \dfrac{1}{4}\,\dfrac{4r}{(2r^2 + 2r + 1)(2r^2 - 2r + 1)}$

$S_{10} = \dfrac{1}{4}\displaystyle\sum_{r=1}^{10}\left(\dfrac{1}{2r^2 - 2r + 1} - \dfrac{1}{2r^2 + 2r + 1}\right)$

$\dfrac{1}{4}\left[1 - \dfrac{1}{5} + \dfrac{1}{5} - \dfrac{1}{13} + \ldots + \dfrac{1}{181} - \dfrac{1}{221}\right]$

$\Rightarrow S_{10} = \dfrac{1}{4} \cdot \dfrac{220}{221} = \dfrac{55}{221} = \dfrac{m}{n}$

$\therefore m + n = 276$


---

## Q88 · Conic Sections · OK · PDF page 36

A rectangle R with end points of one of its sides as (1, 2) and (3, 6) is inscribed in a circle. If the equation of a diameter of the circle is $2x - y + 4 = 0$, then the area of R is $\_\_\_\_$.


**Answer:** 16 (± 0)

**Solution:**

<img src="images/jeemain-2022-06-27-s1-mat-q88/1.png" alt="circle with a chord (side of the rectangle) of length a from (1, 2) on the left to (3, 6) on the right; the diameter y = 2x + 4 is a horizontal line below it, parallel to the chord, with the perpendicular distance b/2 marked between them">

As slope of line joining (1, 2) and (3, 6) is 2, given diameter is parallel to side

$\therefore a = \sqrt{(3 - 1)^2 + (6 - 2)^2} = \sqrt{20}$

and $b/2 = \dfrac{4}{\sqrt{5}} \Rightarrow b = \dfrac{8}{\sqrt{5}}$

Area $= ab = 2\sqrt{5} \cdot \dfrac{8}{\sqrt{5}} = 16$.


---

## Q89 · Conic Sections · OK · PDF page 37

A circle of radius 2 unit passes through the vertex and the focus of the parabola $y^2 = 2x$ and touches the parabola $y = \left(x - \dfrac{1}{4}\right)^2 + \alpha$, where $\alpha \gt 0$. Then $(4\alpha - 8)^2$ is equal to $\_\_\_\_$.


**Answer:** 63 (± 0)

**Solution:**

<img src="images/jeemain-2022-06-27-s1-mat-q89/1.png" alt="parabola y squared = 2x opening to the right with its vertex V at the origin; the focus S(1/2, 0) is marked on the x-axis">

Let the equation of circle be

$x\left(x - \dfrac{1}{2}\right) + y^2 + \lambda y = 0$

$\Rightarrow x^2 + y^2 - \dfrac{1}{2}x + \lambda y = 0$

Radius $= \sqrt{\dfrac{1}{16} + \dfrac{\lambda^2}{4}} = 2$

$\Rightarrow \lambda^2 = \dfrac{63}{4}$

$\Rightarrow \left(x - \dfrac{1}{4}\right)^2 + \left(y + \dfrac{\lambda}{2}\right)^2 = 4$

$\because$ this circle and parabola $y - \alpha = \left(x - \dfrac{1}{4}\right)^2$ touch each other, so

$\alpha = -\dfrac{\lambda}{2} + 2$

$\Rightarrow \alpha - 2 = -\dfrac{\lambda}{2}$

$\Rightarrow (\alpha - 2)^2 = \dfrac{\lambda^2}{4} = \dfrac{63}{16}$

$\Rightarrow (4\alpha - 8)^2 = 63$


---

## Q90 · Three Dimensional Geometry · OK · PDF page 37

Let the mirror image of the point $(a, b, c)$ with respect to the plane $3x - 4y + 12z + 19 = 0$ be $(a - 6, \beta, \gamma)$. If $a + b + c = 5$, then $7\beta - 9\gamma$ is equal to $\_\_\_\_$.


**Answer:** 137 (± 0)

**Solution:**

$\dfrac{x - a}{3} = \dfrac{y - b}{-4} = \dfrac{z - c}{12} = \dfrac{-2(3a - 4b + 12c + 19)}{3^2 + (-4)^2 + 12^2}$

$\dfrac{x - a}{3} = \dfrac{y - b}{-4} = \dfrac{z - c}{12} = \dfrac{-6a + 8b - 24c - 38}{169}$

$(x, y, z) \equiv (a - 6, \beta, \gamma)$

$\dfrac{(a - 6) - a}{3} = \dfrac{\beta - b}{-4} = \dfrac{\gamma - c}{12} = \dfrac{-6a + 8b - 24c - 38}{169}$

$\dfrac{\beta - b}{-4} = -2 \Rightarrow \beta = 8 + b$

$\dfrac{\gamma - c}{12} = -2 \Rightarrow \gamma = -24 + c$

$\dfrac{-6a + 8b - 24c - 38}{169} = -2$

$\Rightarrow 3a - 4b + 12c = 150$ $\ldots$(1)

$a + b + c = 5$

$3a + 3b + 3c = 15$ $\ldots$(2)

Applying (1) $-$ (2)

$-7b + 9c = 135$

$7b - 9c = -135$

$7\beta - 9\gamma = 7(8 + b) - 9(-24 + c)$

$= 56 + 216 + 7b - 9c$

$= 56 + 216 - 135 = 137$.
