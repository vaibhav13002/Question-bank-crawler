# 15 Apr 2018 Shift 1 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2018/2018-04-15-s1/careerpoint_que_1733380671.pdf`


---

## Q61 · Straight Lines · OK · PDF page 21

In a triangle ABC, coordinates of A are $(1, 2)$ and the equations of the medians through B and C are $x + y = 5$ and $x = 4$ respectively. Then area of $\triangle ABC$ (in sq. units) is

- **(A)** 5
- **(B)** 9 ✅
- **(C)** 12
- **(D)** 4

**Answer:** B

**Solution:**

Median through C is $x = 4$.

So the x coordinate of C is 4. Let $C \equiv (4, y)$, then the midpoint of A $(1, 2)$ and C $(4, y)$ is D which lies on the median through B.

<img src="images/jeemain-2018-04-15-s1-mat-q61/1.png" alt="triangle ABC with the median from A to the midpoint D of AC marked, and the medians from B and C meeting at the centroid G">

$\therefore D \equiv \left(\frac{1 + 4}{2}, \frac{2 + y}{2}\right)$

Now, $\frac{1 + 4 + 2 + y}{2} = 5 \Rightarrow y = 3$.

So, $C \equiv (4, 3)$

The centroid of the triangle is the intersection of the medians. Here the medians $x = 4$ and $x + y = 5$ intersect at $G(4, 1)$.

The area of triangle $\triangle ABC = 3 \times \triangle AGC$

$= 3 \times \frac{1}{2}\left[1(1 - 3) + 4(3 - 2) + 4(2 - 1)\right] = 9$.


---

## Q62 · Sequences and Series · OK · PDF page 21

If b is the first term of an infinite G.P. whose sum is five, then b lies in the interval

- **(A)** $(-\infty, -10)$
- **(B)** $(10, \infty)$
- **(C)** $(0, 10)$ ✅
- **(D)** $(-10, 0)$

**Answer:** C

**Solution:**

First term $= b$ and common ratio $= r$

For infinite series, Sum $= \frac{b}{1 - r} = 5$

$\Rightarrow b = 5(1 - r)$

So, interval of $b = (0, 10)$ as, $-1 \lt r \lt 1$ for infinite GP.


---

## Q63 · Three Dimensional Geometry · OK · PDF page 21

A variable plane passes through a fixed point $(3, 2, 1)$ and meets x, y and z axes at A, B and C respectively. A plane is drawn parallel to yz-plane through A, a second plane is drawn parallel zx-plane through B and a third plane is drawn parallel to xy-plane through C. Then the locus of the point of intersection of these three planes, is

- **(A)** $x + y + z = 6$
- **(B)** $\frac{x}{3} + \frac{y}{2} + \frac{z}{1} = 1$
- **(C)** $\frac{3}{x} + \frac{2}{y} + \frac{1}{z} = 1$ ✅
- **(D)** $\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = \frac{11}{6}$

**Answer:** C

**Solution:**

If a, b, c are the intercepts of the variable plane on the x, y, z axes respectively, then the equation of the plane is $\frac{x}{a} + \frac{y}{b} + \frac{z}{c} = 1$.

And the point of intersection of the planes parallel to the xy, yz and zx planes is $(a, b, c)$.

As the point $(3, 2, 1)$ lies on the variable plane, so $\frac{3}{a} + \frac{2}{b} + \frac{1}{c} = 1$

Therefore, the required locus is $\frac{3}{x} + \frac{2}{y} + \frac{1}{z} = 1$


---

## Q64 · Integrals · OK · PDF page 22

If $f\left(\frac{x - 4}{x + 2}\right) = 2x + 1$, $(x \in R - \{1, -2\})$, then $\int f(x)\,dx$ is equal to (where C is a constant of integration)

- **(A)** $12\log_e|1 - x| - 3x + c$
- **(B)** $-12\log_e|1 - x| - 3x + c$ ✅
- **(C)** $-12\log_e|1 - x| + 3x + c$
- **(D)** $12\log_e|1 - x| + 3x + c$

**Answer:** B

**Solution:**

Suppose, $\frac{x - 4}{x + 2} = y$

$\Rightarrow x - 4 = y(x + 2)$

$\Rightarrow x(1 - y) = 2y + 4$

$\Rightarrow x = \frac{2y + 4}{1 - y}$

So, $f(y) = 2\left(\frac{2y + 4}{1 - y}\right) + 1$

Now, $f(x) = 2\left(\frac{2x + 4}{1 - x}\right) + 1 = \frac{3x + 9}{1 - x}$

$= \frac{3(x + 3)}{1 - x} = \frac{3(x - 1 + 4)}{1 - x} = -3 + \frac{12}{1 - x}$

$\therefore \int f(x)\,dx = -12\log_e|1 - x| - 3x + c$


---

## Q65 · Complex Numbers and Quadratic Equations · OK · PDF page 22

If $\lambda \in R$ is such that the sum of the cubes of the roots of the equation, $x^2 + (2 - \lambda)x + (10 - \lambda) = 0$ is minimum, then the magnitude of the difference of the roots of this equation is

- **(A)** 20
- **(B)** $2\sqrt{5}$ ✅
- **(C)** $2\sqrt{7}$
- **(D)** $4\sqrt{2}$

**Answer:** B

> ⚠️ Restored the misprint: the source prints the equation ending '= 10', for which the sum of cubes has no minimum; it now ends '= 0', as the solution uses. Then alpha^3 + beta^3 = (lambda - 2)(lambda^2 - lambda - 26) has its minimum at lambda = 4, where the discriminant lambda^2 - 36 = -20, so |alpha - beta| = 2 sqrt5, option 2.

**Solution:**

Let, the roots of the equation, $x^2 + (2 - \lambda)x + (10 - \lambda) = 0$ are $\alpha$ and $\beta$.

Also roots of the given equation are

$\frac{\lambda - 2 \pm \sqrt{4 - 4\lambda + \lambda^2 - 40 + 4\lambda}}{2} = \frac{\lambda - 2 \pm \sqrt{\lambda^2 - 36}}{2}$

The magnitude of the difference of the roots is $\left|\sqrt{\lambda^2 - 36}\right|$

So, $\alpha^3 + \beta^3 = \frac{(\lambda - 2)^3}{4} + \frac{3(\lambda - 2)(\lambda^2 - 36)}{4}$

$= \frac{(\lambda - 2)(4\lambda^2 - 4\lambda - 104)}{4}$

$= (\lambda - 2)(\lambda^2 - \lambda - 26) = f(\lambda)$

As $f(\lambda)$ attains its minimum value at $\lambda = 4$.

Therefore, the magnitude of the difference of the roots is $\left|i\sqrt{20}\right| = 2\sqrt{5}$


---

## Q66 · Relations and Functions · OK · PDF page 22

Consider the following two binary relations on the set $A = \{a, b, c\}$ : $R_1 = \{(c, a), (b, b), (a, c), (c, c), (b, c), (a, a)\}$ and $R_2 = \{(a, b), (b, a), (c, c), (c, a), (a, a), (b, b), (a, c)\}$. Then

- **(A)** $R_2$ is symmetric but it is not transitive ✅
- **(B)** Both $R_1$ and $R_2$ are transitive
- **(C)** Both $R_1$ and $R_2$ are not symmetric
- **(D)** $R_1$ is not symmetric but it is transitive

**Answer:** A

> ⚠️ The solution says both R1 and R2 are symmetric, but R1 is not symmetric ((b, c) is in R1 and (c, b) is not). The answer (A) is unaffected.

**Solution:**

Both $R_1$ and $R_2$ are symmetric as

For any $(x, y) \in R_1$, we have $(y, x) \in R_1$ and similarly for $R_2$

Now, for $R_2$, $(b, a) \in R_2$, $(a, c) \in R_2$ but $(b, c) \notin R_2$.

Similarly, for $R_1$, $(b, c) \in R_1$, $(c, a) \in R_1$ but $(b, a) \notin R_1$.

Therefore, neither $R_1$ nor $R_2$ is transitive.


---

## Q67 · Continuity and Differentiability · OK · PDF page 22

If $x^2 + y^2 + \sin y = 4$, then the value of $\dfrac{d^2y}{dx^2}$ at the point $(-2, 0)$ is

- **(A)** $-34$ ✅
- **(B)** $-32$
- **(C)** $-2$
- **(D)** 4

**Answer:** A

**Solution:**

Given, $x^2 + y^2 + \sin y = 4$

After differentiating the above equation w.r.t. x we get

$2x + 2y\dfrac{dy}{dx} + \cos y\dfrac{dy}{dx} = 0$ $\quad\ldots(1)$

$\Rightarrow 2x + (2y + \cos y)\dfrac{dy}{dx} = 0$

$\Rightarrow \dfrac{dy}{dx} = \dfrac{-2x}{2y + \cos y}$

At $(-2, 0)$, $\left(\dfrac{dy}{dx}\right)_{(-2, 0)} = \dfrac{4}{0 + 1}$

$\Rightarrow \left(\dfrac{dy}{dx}\right)_{(-2, 0)} = 4$ $\quad\ldots(2)$

Again differentiating equation (1) w.r.t. x, we get

$2 + 2\left(\dfrac{dy}{dx}\right)^2 + 2y\dfrac{d^2y}{dx^2} - \sin y\left(\dfrac{dy}{dx}\right)^2 + \cos y\dfrac{d^2y}{dx^2} = 0$

$\Rightarrow 2 + (2 - \sin y)\left(\dfrac{dy}{dx}\right)^2 + (2y + \cos y)\dfrac{d^2y}{dx^2} = 0$

$\Rightarrow \dfrac{d^2y}{dx^2} = \dfrac{-2 - (2 - \sin y)\left(\dfrac{dy}{dx}\right)^2}{2y + \cos y}$

So, at $(-2, 0)$,

$\dfrac{d^2y}{dx^2} = \dfrac{-2 - (2 - 0) \times 4^2}{0 + 1} = -2 - 2 \times 16$

$\Rightarrow \dfrac{d^2y}{dx^2} = -34$


---

## Q68 · Conic Sections · OK · PDF page 22

A circle passes through the points $(2, 3)$ and $(4, 5)$. If its centre lies on the line, $y - 4x + 3 = 0$, then its radius is equal to

- **(A)** $\sqrt{5}$
- **(B)** 1
- **(C)** $\sqrt{2}$
- **(D)** 2 ✅

**Answer:** D

> ⚠️ The printed solution took the midpoint (3, 4) of the chord as the centre and got sqrt2 (the key, option 3). The centre is where the perpendicular bisector x + y = 7 meets y - 4x + 3 = 0, i.e. (2, 5), so the radius is 2, option 4; the last two steps of the solution were corrected.

**Solution:**

Equation of the line passing through the points $(2, 3)$ and $(4, 5)$ is

$y - 3 = \left(\frac{5 - 3}{4 - 2}\right)(x - 2) \Rightarrow x - y + 1 = 0$ $\quad\ldots(1)$

Equation of the perpendicular line passing through the midpoint $(3, 4)$ is

$x + y - 7 = 0$ $\quad\ldots(2)$

The centre lies on (2) and on $y - 4x + 3 = 0$. Solving $x + y = 7$ and $y = 4x - 3$: $5x = 10$, so the centre is $(2, 5)$

Therefore, the radius is $\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} = \sqrt{(2 - 2)^2 + (3 - 5)^2} = 2$ units


---

## Q69 · Conic Sections · OK · PDF page 23

If the tangent drawn to the hyperbola $4y^2 = x^2 + 1$ intersect the co-ordinate axes at the distinct points A and B, then the locus of the mid point of AB is

- **(A)** $x^2 - 4y^2 + 16x^2y^2 = 0$
- **(B)** $4x^2 - y^2 + 16x^2y^2 = 0$
- **(C)** $4x^2 - y^2 - 16x^2y^2 = 0$
- **(D)** $x^2 - 4y^2 - 16x^2y^2 = 0$ ✅

**Answer:** D

**Solution:**

Equation of hyperbola is : $4y^2 = x^2 + 1 \Rightarrow -x^2 + 4y^2 = 1$

$\Rightarrow -\frac{x^2}{1^2} + \frac{y^2}{\left(\frac{1}{2}\right)^2} = 1$

$\therefore a = 1, b = \frac{1}{2}$

Now, tangent to the curve at point $(x_1, y_1)$ is given by.

$4 \times 2y_1\frac{dy}{dx} = 2x_1 \Rightarrow \frac{dy}{dx} = \frac{2x_1}{8y_1} = \frac{x_1}{4y_1}$

Equation of tangent at $(x_1, y_1)$ is $y = mx + c$

$\Rightarrow y = \frac{x_1}{4y_1}\cdot x + c$

As tangent passes through $(x_1, y_1)$

$\therefore y_1 = \frac{x_1 x_1}{4y_1} + c \Rightarrow c = \frac{4y_1^2 - x_1^2}{4y_1} = \frac{1}{4y_1}$

Therefore, $y = \frac{x_1}{4y_1}x + \frac{1}{4y_1} \Rightarrow 4y_1 y = x_1 x + 1$

which intersects x-axis at $A\left(\frac{-1}{x_1}, 0\right)$ and y-axis at $B\left(0, \frac{1}{4y_1}\right)$

Let midpoint of AB is $(h, k)$

$\therefore h = \frac{-1}{2x_1} \Rightarrow x_1 = \frac{-1}{2h}$ & $y_1 = \frac{1}{8k}$

Thus, $4\left(\frac{1}{8k}\right)^2 = \left(\frac{-1}{2h}\right)^2 + 1$

$\Rightarrow \frac{1}{16k^2} = \frac{1}{4h^2} + 1$

$\Rightarrow 1 = \frac{16k^2}{4h^2} + 16k^2$

$\Rightarrow h^2 = 4k^2 + 16h^2k^2$.

So, required equation is $x^2 - 4y^2 - 16x^2y^2 = 0$


---

## Q70 · Matrices · OK · PDF page 23

Let A be a matrix such that $A \cdot \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ is a scalar matrix and $|3A| = 108$. Then $A^2$ equals

- **(A)** $\begin{bmatrix} 4 & -32 \\ 0 & 36 \end{bmatrix}$
- **(B)** $\begin{bmatrix} 4 & 0 \\ -32 & 36 \end{bmatrix}$
- **(C)** $\begin{bmatrix} 36 & 0 \\ -32 & 4 \end{bmatrix}$
- **(D)** $\begin{bmatrix} 36 & -32 \\ 0 & 4 \end{bmatrix}$ ✅

**Answer:** D

**Solution:**

Since $A \cdot \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ is a scalar matrix and $|3A| = 108$

suppose the scalar matrix is $\begin{bmatrix} k & 0 \\ 0 & k \end{bmatrix}$

$\therefore A \cdot \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix} = \begin{bmatrix} k & 0 \\ 0 & k \end{bmatrix}$

$\Rightarrow A = \begin{bmatrix} k & 0 \\ 0 & k \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}^{-1}$

[$\because AB = C \Rightarrow ABB^{-1} = CB^{-1} \Rightarrow A = CB^{-1}$]

$\Rightarrow A = \frac{1}{3}\begin{bmatrix} k & 0 \\ 0 & k \end{bmatrix}\begin{bmatrix} 3 & -2 \\ 0 & 1 \end{bmatrix}$

$\Rightarrow A = \begin{bmatrix} k & 0 \\ 0 & k \end{bmatrix}\begin{bmatrix} 1 & -\frac{2}{3} \\ 0 & \frac{1}{3} \end{bmatrix}$

$\Rightarrow A = \begin{bmatrix} k & -\frac{2}{3}k \\ 0 & \frac{k}{3} \end{bmatrix}$ $\quad\ldots(i)$

$\because |3A| = 108 \Rightarrow 108 = \begin{vmatrix} 3k & -2k \\ 0 & k \end{vmatrix}$

$\Rightarrow 3k^2 = 108 \Rightarrow k^2 = 36 \Rightarrow k = \pm 6$

For $k = 6$, $A = \begin{bmatrix} 6 & -4 \\ 0 & 2 \end{bmatrix}$ (from (i)) $\Rightarrow A^2 = \begin{bmatrix} 36 & -32 \\ 0 & 4 \end{bmatrix}$

For $k = -6$, $A = \begin{bmatrix} -6 & 4 \\ 0 & -2 \end{bmatrix}$ (from (i)) $\Rightarrow A^2 = \begin{bmatrix} 36 & -32 \\ 0 & 4 \end{bmatrix}$


---

## Q71 · Determinants · OK · PDF page 23

If $f(x) = \begin{vmatrix} \cos x & x & 1 \\ 2\sin x & x^2 & 2x \\ \tan x & x & 1 \end{vmatrix}$, then $\displaystyle\lim_{x \to 0}\frac{f'(x)}{x}$

- **(A)** exists and is equal to $-2$ ✅
- **(B)** does not exist
- **(C)** exist and is equal to 0
- **(D)** exists and is equal to 2

**Answer:** A

**Solution:**

$f(x) = \begin{vmatrix} \cos x & x & 1 \\ 2\sin x & x^2 & 2x \\ \tan x & x & 1 \end{vmatrix}$

$= \cos x(x^2 - 2x^2) - x(2\sin x - 2x\tan x) + 1(2x\sin x - x^2\tan x)$

$= -x^2\cos x - 2x\sin x + 2x^2\tan x + 2x\sin x - x^2\tan x$

$= -x^2\cos x + x^2\tan x = x^2(\tan x - \cos x)$

$\Rightarrow f'(x) = 2x(\tan x - \cos x) + x^2(\sec^2 x + \sin x)$

$\therefore \displaystyle\lim_{x \to 0}\frac{f'(x)}{x} = \lim_{x \to 0}\frac{2x(\tan x - \cos x) + x^2(\sec^2 x + \sin x)}{x}$

$= \displaystyle\lim_{x \to 0}\,(\tan x - \cos x) + x(\sec^2 x + \sin x)$

$= 2(0 - 1) + 0 = -2$

So, $\displaystyle\lim_{x \to 0}\frac{f'(x)}{x} = -2$


---

## Q72 · Sequences and Series · OK · PDF page 24

If $x_1, x_2, \ldots\ldots\ldots, x_n$ and $\frac{1}{h_1}, \frac{1}{h_2}, \ldots\ldots, \frac{1}{h_n}$ are two A.P's such that $x_3 = h_2 = 8$ and $x_8 = h_7 = 20$, then $x_5 \cdot h_{10}$ equals

- **(A)** 2560 ✅
- **(B)** 2650
- **(C)** 3200
- **(D)** 1600

**Answer:** A

**Solution:**

Suppose $d_1$ is the common difference of the A.P. $x_1, x_2, \ldots\ldots\ldots x_n$ then

$\because x_8 - x_3 = 5d_1 = 12 \Rightarrow d_1 = \frac{12}{5} = 2.4$

$\Rightarrow x_5 = x_3 + 2d_1 = 8 + 2 \times \frac{12}{5} = 12.8$

Suppose $d_2$ is the common difference of the A.P. $\frac{1}{h_1}, \frac{1}{h_2}, \ldots\ldots\frac{1}{h_n}$ then

$5d_2 = \frac{1}{20} - \frac{1}{8} = \frac{-3}{40} \Rightarrow d_2 = \frac{-3}{200}$

$\because \frac{1}{h_{10}} = \frac{1}{h_7} + 3d_2 = \frac{1}{200} \Rightarrow h_{10} = 200$

$\Rightarrow x_5 \cdot h_{10} = 12.8 \times 200 = 2560$


---

## Q73 · Statistics · OK · PDF page 24

The mean of a set of 30 observations is 75. If each other observation is multiplied by a non-zero number $\lambda$ and then each of them is decreased by 25, their mean remains the same. Then $\lambda$ is equal to

- **(A)** $\frac{10}{3}$
- **(B)** $\frac{4}{3}$ ✅
- **(C)** $\frac{1}{3}$
- **(D)** $\frac{2}{3}$

**Answer:** B

**Solution:**

As mean is a linear operation, so if each observation is multiplied by $\lambda$ and decreased by 25 then the mean becomes $75\lambda - 25$.

According to the question,

$75\lambda - 25 = 75 \Rightarrow \lambda = \frac{4}{3}$


---

## Q74 · Binomial Theorem · BONUS · PDF page 24

If n is the degree of the polynomial.

$\left[\dfrac{1}{\sqrt{5x^3 + 1} - \sqrt{5x^3 - 1}}\right]^8 + \left[\dfrac{1}{\sqrt{5x^3 + 1} + \sqrt{5x^3 - 1}}\right]^8$

and m is the coefficient of $x^n$ in it, then the ordered pair $(n, m)$ is equal to

- **(A)** $(12, (20)^4)$ ✅
- **(B)** $(8, 5(10)^4)$ ✅
- **(C)** $(24, (10)^8)$ ✅
- **(D)** $(12, 8(10)^4)$ ✅

**Answer:** A, B, C, D

> ⚠️ Rationalising gives ((a + b)^8 + (a - b)^8)/2^8 with a = sqrt(5x^3 + 1), b = sqrt(5x^3 - 1), a polynomial of degree 12 whose x^12 coefficient is 2 x 2^7 x 5^4 / 2^8 = 625, so (n, m) = (12, 625), which is not an option. The printed working reached 8(10)^4 by dropping the factors 2 and 1/2^8; the solution was corrected.

**Solution:**

After rationalise the polynomial we get

$\left[\dfrac{1}{\sqrt{5x^3 + 1} - \sqrt{5x^3 - 1}} \times \dfrac{\sqrt{5x^3 + 1} + \sqrt{5x^3 - 1}}{\sqrt{5x^3 + 1} + \sqrt{5x^3 - 1}}\right]^8 + \left[\dfrac{1}{\sqrt{5x^3 + 1} + \sqrt{5x^3 - 1}} \times \dfrac{\sqrt{5x^3 + 1} - \sqrt{5x^3 - 1}}{\sqrt{5x^3 + 1} - \sqrt{5x^3 - 1}}\right]^8$

$= \left[\dfrac{\sqrt{5x^3 + 1} + \sqrt{5x^3 - 1}}{(5x^3 + 1) - (5x^3 - 1)}\right]^8 + \left[\dfrac{\sqrt{5x^3 + 1} - \sqrt{5x^3 - 1}}{(5x^3 + 1) - (5x^3 - 1)}\right]^8$

$= \dfrac{1}{2^8}\left[\left(\sqrt{5x^3 + 1} + \sqrt{5x^3 - 1}\right)^8 + \left(\sqrt{5x^3 + 1} - \sqrt{5x^3 - 1}\right)^8\right]$

$= \dfrac{2}{2^8}\left[{}^8C_0\left(\sqrt{5x^3 + 1}\right)^8 + {}^8C_2\left(\sqrt{5x^3 + 1}\right)^6\left(\sqrt{5x^3 - 1}\right)^2 + {}^8C_4\left(\sqrt{5x^3 + 1}\right)^4\left(\sqrt{5x^3 - 1}\right)^4 + {}^8C_6\left(\sqrt{5x^3 + 1}\right)^2\left(\sqrt{5x^3 - 1}\right)^6 + {}^8C_8\left(\sqrt{5x^3 - 1}\right)^8\right]$

$= \dfrac{2}{2^8}\left[{}^8C_0(5x^3 + 1)^4 + {}^8C_2(5x^3 + 1)^3(5x^3 - 1) + {}^8C_4(5x^3 + 1)^2(5x^3 - 1)^2 + {}^8C_6(5x^3 + 1)(5x^3 - 1)^3 + {}^8C_8(5x^3 - 1)^4\right]$

So, the degree of polynomial is 12,

Now, coefficient of $x^{12} = \dfrac{2}{2^8}\left[{}^8C_0 5^4 + {}^8C_2 5^4 + {}^8C_4 5^4 + {}^8C_6 5^4 + {}^8C_8 5^4\right]$

$= \dfrac{2}{2^8} \times 5^4 \times 2^7 = 5^4 = 625$

So $(n, m) = (12, 625)$, which is not among the options.


---

## Q75 · Determinants · OK · PDF page 24

Let S be the set of all real values of k for which the system of linear equations

$x + y + z = 2$

$2x + y - z = 3$

$3x + 2y + kz = 4$

has a unique solution. Then S is

- **(A)** an empty set
- **(B)** equal to $R - \{0\}$ ✅
- **(C)** equal to $\{0\}$
- **(D)** equal to R

**Answer:** B

**Solution:**

The system of linear equations is :

$x + y + z = 2$

$2x + y - z = 3$

$3x + 2y + kz = 4$

As, system has unique solution.

So, $\begin{vmatrix} 1 & 1 & 1 \\ 2 & 1 & -1 \\ 3 & 2 & k \end{vmatrix} \neq 0$

$\Rightarrow k + 2 - (2k + 3) + 1 \neq 0$

$\Rightarrow k \neq 0$

Hence, $k \in R - \{0\} \equiv S$


---

## Q76 · Integrals · OK · PDF page 24

The value of the integral

$\displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \sin^4 x\left(1 + \log\left(\frac{2 + \sin x}{2 - \sin x}\right)\right)dx$ is

- **(A)** $\frac{3}{16}\pi$
- **(B)** 0
- **(C)** $\frac{3}{8}\pi$ ✅
- **(D)** $\frac{3}{4}$

**Answer:** C

> ⚠️ In the last step the printed fraction (3/2 × 1/2 × π)/(2 × 2) equals 3π/16, so the factor 2 in front of the integral is dropped; the value 3π/8 is correct.

**Solution:**

Let $I = \displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \sin^4 x\left(1 + \log\left(\frac{2 + \sin x}{2 - \sin x}\right)\right)dx$ $\quad\ldots(1)$

$\Rightarrow I = \displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \sin^4(-x)\left(1 + \log\left(\frac{2 + \sin(-x)}{2 - \sin(-x)}\right)\right)dx$

[$\because \int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx$]

$= \displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} (\sin^4 x)\left(1 + \log\left(\frac{2 - \sin x}{2 + \sin x}\right)\right)dx$

$= \displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \sin^4 x\left(1 - \log\left(\frac{2 + \sin x}{2 - \sin x}\right)\right)dx$ $\quad\ldots(2)$

After adding equation (1) and (2) we get,

$2I = 2\displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \sin^4 x\,dx$

$2I = 4\displaystyle\int_0^{\frac{\pi}{2}} \sin^4 x\,dx$

$I = 2\displaystyle\int_0^{\frac{\pi}{2}} \sin^4 x\,dx = \frac{\frac{3}{2} \times \frac{1}{2} \times \pi}{2 \times 2} = \frac{3\pi}{8}$

[By Gamma function]


---

## Q77 · Three Dimensional Geometry · OK · PDF page 25

An angle between the plane $x + y + z = 5$ and the line of intersection of the planes, $3x + 4y + z - 1 = 0$ and $5x + 8y + 2z + 14 = 0$, is

- **(A)** $\cos^{-1}\left(\frac{3}{\sqrt{17}}\right)$
- **(B)** $\cos^{-1}\left(\sqrt{\frac{3}{17}}\right)$
- **(C)** $\sin^{-1}\left(\frac{3}{\sqrt{17}}\right)$
- **(D)** $\sin^{-1}\left(\sqrt{\frac{3}{17}}\right)$ ✅

**Answer:** D

**Solution:**

Normal to $3x + 4y + z = 1$ is $3\hat{i} + 4\hat{j} + \hat{k}$.

Normal to $5x + 8y + 2z = -14$ is $5\hat{i} + 8\hat{j} + 2\hat{k}$

The line of intersection of the planes is perpendicular to both normals, so, direction ratios of the intersection line are directly proportional to the cross product of the normal vectors.

Therefore the direction ratios of the line is $-\hat{j} + 4\hat{k}$

Hence the angle between the plane $x + y + z + 5 = 0$ and the intersection line is

$\sin^{-1}\left(\frac{-1 + 4}{\sqrt{17}\sqrt{3}}\right) = \sin^{-1}\left(\sqrt{\frac{3}{17}}\right)$


---

## Q78 · Application of Derivatives · OK · PDF page 25

If a right circular cone having maximum volume, is inscribed in a sphere of radius 3 cm, then the curved surface area (in $\text{cm}^2$) of this cone is

- **(A)** $8\sqrt{3}\,\pi$ ✅
- **(B)** $6\sqrt{2}\,\pi$
- **(C)** $6\sqrt{3}\,\pi$
- **(D)** $8\sqrt{2}\,\pi$

**Answer:** A

**Solution:**

Sphere of radius $r = 3$ cm

Let b, h be base radius and height of cone respectively.

So, volume of cone $= \frac{1}{3}\pi b^2 h$

<img src="images/jeemain-2018-04-15-s1-mat-q78/1.png" alt="a cone inscribed in a sphere, with its apex at the top of the sphere; the cone's height is h, the distance from the sphere's centre to the base plane is h minus r, the sphere's radius r runs from the centre to the rim of the base, and the base radius is b">

In right angled $\triangle ABC$ by Pythagoras Theorem $(h - r)^2 + b^2 = r^2$ $\quad\ldots(1)$

$\Rightarrow b^2 = r^2 - (h - r)^2 = r^2 - (h^2 - 2hr + r^2) = 2hr - h^2$

$\therefore$ Volume $(v) = \frac{1}{3}\pi h\left[2hr - h^2\right] = \frac{1}{3}\pi(2rh^2 - h^3)$

$\frac{dv}{dh} = \frac{1}{3}(4hr - 3h^2) = 0 \Rightarrow h(4r - 3h) = 0$

$\frac{d^2v}{dh^2} = \frac{1}{3}\left[4r - 6h\right]$

At $h = \frac{4r}{3}$, $\frac{d^2v}{dh^2} = \frac{1}{3}\left[4r - \frac{4r}{3} \times 6\right] = \frac{1}{3}\left[4r - 8r\right] \lt 0$

$\Rightarrow$ maximum volume occurs at $h = \frac{4r}{3} = \frac{4}{3} \times 3 = 4$ cm

As from (1), $(h - r)^2 + b^2 = r^2 \Rightarrow b^2 = 2hr - h^2$

$= 2\cdot\frac{4r}{3}r - \frac{16r^2}{9} = \frac{8r^2}{3} - \frac{16r^2}{9} = \frac{(24 - 16)r^2}{9} = \frac{8r^2}{9}$

$\Rightarrow b = \frac{2\sqrt{2}}{3}r = 2\sqrt{2}$ cm

Therefore curved surface area $= \pi b l = \pi b\sqrt{h^2 + r^2}$

$= \pi \cdot 2\sqrt{2}\,\sqrt{4^2 + 8} = 8\sqrt{3}\,\pi\ \text{cm}^2$


---

## Q79 · Trigonometric Functions · OK · PDF page 25

If $\tan A$ and $\tan B$ are the roots of the quadratic equation, $3x^2 - 10x - 25 = 0$ then the value of $3\sin^2(A + B) - 10\sin(A + B)\cdot\cos(A + B) - 25\cos^2(A + B)$ is

- **(A)** 25
- **(B)** $-25$ ✅
- **(C)** $-10$
- **(D)** 10

**Answer:** B

> ⚠️ Restored the misprint: the source prints the equation as 3x^2 - 10x - 25 = 10; it now reads = 0, as the solution uses (with = 10 the value is not an option). Then tan(A + B) = 5/14, cos^2(A + B) = 196/221 and the expression equals -25, option 2.

**Solution:**

As $\tan A$ and $\tan B$ are the roots of $3x^2 - 10x - 25 = 0$,

So, $\tan(A + B) = \frac{\tan A + \tan B}{1 - \tan A\tan B} = \frac{\frac{10}{3}}{1 + \frac{25}{3}}$

$= \frac{10/3}{28/3} = \frac{5}{14}$

Now, $\cos^2(A + B) = -1 + 2\cos^2(A + B) = \frac{1 - \tan^2(A + B)}{1 + \tan^2(A + B)} \Rightarrow \cos^2(A + B) = \frac{196}{221}$

$\therefore 3\sin^2(A + B) - 10\sin(A + B)\cos(A + B) - 25\cos^2(A + B)$

$= \cos^2(A + B)\left[3\tan^2(A + B) - 10\tan(A + B) - 25\right]$

$= \frac{75 - 700 - 4900}{196} \times \frac{196}{221} = -\frac{5525}{196} \times \frac{196}{221}$

$= -25$


---

## Q80 · Conic Sections · OK · PDF page 26

Two parabolas with a common vertex and with axes along x-axis and y-axis, respectively, intersect each other in the first quadrant. If the length of the latus rectum of each parabola is 3, then the equation of the common tangent to the two parabolas is

- **(A)** $3(x + y) + 4 = 0$
- **(B)** $8(2x + y) + 3 = 0$
- **(C)** $4(x + y) + 3 = 0$ ✅
- **(D)** $x + 2y + 3 = 0$

**Answer:** C

**Solution:**

As origin is the only common point to x-axis and y-axis, so, origin is the common vertex. Let the equation of two of parabolas be $y^2 = 4ax$ and $x^2 = 4by$

Now latus rectum of both parabolas is 3

$\therefore 4a = 4b = 3 \Rightarrow a = b = \frac{3}{4}$

$\therefore$ Two parabolas are $y^2 = 3x$ and $x^2 = 3y$

Suppose $y = mx + c$ is the common tangent.

$\therefore y^2 = 3x \Rightarrow (mx + c)^2 = 3x \Rightarrow m^2x^2 + (2mc - 3)x + c^2 = 0$

As, the tangent touches at one point only, $b^2 - 4ac = 0$

$\Rightarrow (2mc - 3)^2 - 4m^2c^2 = 0$

$\Rightarrow 4m^2c^2 + 9 - 12mc - 4m^2c^2 = 0$

$\Rightarrow c = \frac{9}{12m} = \frac{3}{4m}$ $\quad\ldots(i)$

$\therefore x^2 = 3y \Rightarrow x^2 = 3(mx + c) \Rightarrow x^2 - 3mx - 3c = 0$

Again, $b^2 - 4ac = 0 \Rightarrow 9m^2 - 4(1)(-3c) = 0 \Rightarrow 9m^2 = -12c$ $\quad\ldots(ii)$

From (i) and (ii)

$m^2 = \frac{-4c}{3} = \frac{-4}{3}\left(\frac{3}{4m}\right) \Rightarrow m^3 = -1 \Rightarrow m = -1 \Rightarrow c = \frac{-3}{4}$

Hence, $y = mx + c = -x - \frac{3}{4} \Rightarrow 4(x + y) + 3 = 0$


---

## Q81 · Differential Equations · OK · PDF page 26

Let $y = y(x)$ be the solution of the differential equation $\dfrac{dy}{dx} + 2y = f(x)$, where $f(x) = \begin{cases} 1, & x \in [0, 1] \\ 0, & \text{otherwise} \end{cases}$

If $y(0) = 0$, then $y\left(\frac{3}{2}\right)$ is

- **(A)** $\frac{e^2 - 1}{2e^3}$ ✅
- **(B)** $\frac{e^2 - 1}{e^3}$
- **(C)** $\frac{1}{2e}$
- **(D)** $\frac{e^2 + 1}{2e^4}$

**Answer:** A

**Solution:**

When $x \in [0, 1]$, then $\frac{dy}{dx} + 2y = 1$

$\Rightarrow y = \frac{1}{2} + C_1 e^{-2x}$

$\because y(0) = 0 \Rightarrow y(x) = \frac{1}{2} - \frac{1}{2}e^{-2x}$

Here, $y(1) = \frac{1}{2} - \frac{1}{2}e^{-2} = \frac{e^2 - 1}{2e^2}$

When $x \notin [0, 1]$, then $\frac{dy}{dx} + 2y = 0 \Rightarrow y = c_2 e^{-2x}$

$\because y(1) = \frac{e^2 - 1}{2e^2} \Rightarrow \frac{e^2 - 1}{2} = c_2 e^{-2}$

$\Rightarrow c_2 = \frac{e^2 - 1}{2}$

$\therefore y(x) = \left(\frac{e^2 - 1}{2}\right)e^{-2x}$

$\Rightarrow y\left(\frac{3}{2}\right) = \frac{e^2 - 1}{2e^3}$


---

## Q82 · Application of Integrals · OK · PDF page 26

The area (in sq. units) of the region $\{x \in R : x \ge 0, y \ge 0, y \ge x - 2 \text{ and } y \le \sqrt{x}\}$, is

- **(A)** $\frac{13}{3}$
- **(B)** $\frac{10}{3}$ ✅
- **(C)** $\frac{5}{3}$
- **(D)** $\frac{8}{3}$

**Answer:** B

**Solution:**

The intersection point of $y = x - 2$ and $y = \sqrt{x}$ is $(4, 2)$.

The required area

$= \displaystyle\int_0^4 \sqrt{x}\,dx - \frac{1}{2} \times 2 \times 2 = \frac{16}{3} - 2 = \frac{10}{3}$

<img src="images/jeemain-2018-04-15-s1-mat-q82/1.png" alt="graph of y = root x rising from the origin to the point (4, 2), and the line y = x - 2 meeting the x-axis at (2, 0) and the curve at (4, 2); a dashed vertical line from (4, 2) down to the x-axis; the region between the curve and the line is the required area">


---

## Q83 · Conic Sections · OK · PDF page 26

If $\beta$ is one of the angles between the normals to the ellipse, $x^2 + 3y^2 = 9$ at the points $(3\cos\theta, \sqrt{3}\sin\theta)$ and $(-3\sin\theta, \sqrt{3}\cos\theta)$; $\theta \in \left(0, \frac{\pi}{2}\right)$; then $\frac{2\cot\beta}{\sin 2\theta}$ is equal to

- **(A)** $\sqrt{2}$
- **(B)** $\frac{2}{\sqrt{3}}$ ✅
- **(C)** $\frac{1}{\sqrt{3}}$
- **(D)** $\frac{\sqrt{3}}{4}$

**Answer:** B

**Solution:**

Since $x^2 + 3y^2 = 9$

$\Rightarrow 2x + 6y\frac{dy}{dx} = 0 \Rightarrow \frac{dy}{dx} = \frac{-x}{3y}$

Slope of normal is $-\frac{dx}{dy} = \frac{3y}{x}$

$\Rightarrow \left(-\frac{dx}{dy}\right)_{(3\cos\theta, \sqrt{3}\sin\theta)} = \frac{3\sqrt{3}\sin\theta}{3\cos\theta} = \sqrt{3}\tan\theta = m_1$

& $\left(-\frac{dx}{dy}\right)_{(-3\sin\theta, \sqrt{3}\cos\theta)} = \frac{3\sqrt{3}\cos\theta}{-3\sin\theta} = -\sqrt{3}\cot\theta = m_2$

As, $\beta$ is the angle between the normals to the given ellipse then

$\tan\beta = \left|\frac{m_1 - m_2}{1 + m_1 m_2}\right| = \left|\frac{\sqrt{3}\tan\theta + \sqrt{3}\cot\theta}{1 - 3\tan\theta\cot\theta}\right|$

$= \left|\frac{\sqrt{3}\tan\theta + \sqrt{3}\cot\theta}{1 - 3}\right|$

So, $\tan\beta = \frac{\sqrt{3}}{2}|\tan\theta + \cot\theta|$

$\Rightarrow \frac{1}{\cot\beta} = \frac{\sqrt{3}}{2}\left|\frac{\sin\theta}{\cos\theta} + \frac{\cos\theta}{\sin\theta}\right|$

$\Rightarrow \frac{1}{\cot\beta} = \frac{\sqrt{3}}{2}\left|\frac{1}{\sin\theta\cos\theta}\right|$

$\Rightarrow \frac{1}{\cot\beta} = \frac{\sqrt{3}}{\sin 2\theta} \Rightarrow \frac{2\cot\beta}{\sin 2\theta} = \frac{2}{\sqrt{3}}$


---

## Q84 · Sets · OK · PDF page 27

If $(p \wedge \sim q) \wedge (p \wedge r) \rightarrow \sim p \vee q$ is false, then the truth values of p, q and r are respectively

- **(A)** F, T, F
- **(B)** T, F, T ✅
- **(C)** F, F, F
- **(D)** T, T, T

**Answer:** B

> ⚠️ The printed working writes the antecedent as (p ∧ ~q) ∨ (p ∧ r) in the sentence and (p ∨ ~q) ∧ (p ∧ r) in the table heading; the question itself has (p ∧ ~q) ∧ (p ∧ r), and the table values are for that. The answer (T, F, T) is correct.

**Solution:**

As the truth table for the $(p \wedge \sim q) \vee (p \wedge r) \rightarrow \sim p \vee q$ is false, then only possible values of $(p, q, r)$ is $(T, F, T)$

<img src="images/jeemain-2018-04-15-s1-mat-q84/1.png" alt="two truth tables. The first has columns p, q, r, ~q, p ^ ~q, p ^ r, ~p, ~p v q for the eight rows TTT, TFT, TTF, FTT, FFT, FTF, TFF, FFF; the second has columns (p ^ ~q) ^ (p ^ r) and the full statement: the statement is true in every row except the second (p true, q false, r true), where it is false">


---

## Q85 · Complex Numbers and Quadratic Equations · OK · PDF page 27

The set of all $\alpha \in R$, for which $w = \dfrac{1 + (1 - 8\alpha)z}{1 - z}$ is a purely imaginary number, for all $z \in C$ satisfying $|z| = 1$ and $\text{Re}(z) \ne 1$, is

- **(A)** $\{0\}$ ✅
- **(B)** an empty set
- **(C)** $\left\{0, \frac{1}{4}, -\frac{1}{4}\right\}$
- **(D)** equal to R

**Answer:** A

**Solution:**

$\because |z| = 1$ & $\text{Re}\,z \ne 1$

Suppose $z = x + iy \Rightarrow x^2 + y^2 = 1$ $\quad\ldots(i)$

Now, $w = \frac{1 + (1 - 8\alpha)z}{1 - z}$

$\Rightarrow w = \frac{1 + (1 - 8\alpha)(x + iy)}{1 - (x + iy)}$

$\Rightarrow w = \frac{1 + (1 - 8\alpha)(x + iy)((1 - x) + iy)}{1 - (x + iy)((1 - x) + iy)}$

$\Rightarrow w = \frac{\left[(1 + x(1 - 8\alpha))(1 - x) - (1 - 8\alpha)y^2\right]}{(1 - x)^2 + y^2} + i\,\frac{\left[(1 + x(1 - 8\alpha))y - (1 - 8\alpha)y(1 - x)\right]}{(1 - x)^2 + y^2}$

If w is purely imaginary. So,

$\text{Re}\,w = \frac{\left[(1 + x(1 - 8\alpha))(1 - x) - (1 - 8\alpha)y^2\right]}{(1 - x)^2 + y^2} = 0$

$\Rightarrow (1 - x) + x(1 - 8\alpha)(1 - x) = (1 - 8\alpha)y^2$

$\Rightarrow (1 - x) + x(1 - 8\alpha) - x^2(1 - 8\alpha) = (1 - 8\alpha)y^2$

$\Rightarrow (1 - x) + x(1 - 8\alpha) = 1 - 8\alpha$ [From (i), $x^2 + y^2 = 1$]

$\Rightarrow 1 - 8\alpha = 1 \Rightarrow \alpha = 0$

$\therefore \alpha \in \{0\}$


---

## Q86 · Vector Algebra · OK · PDF page 27

If $\vec{a}, \vec{b}$ and $\vec{c}$ are unit vectors such that $\vec{a} + 2\vec{b} + 2\vec{c} = \vec{0}$, then $|\vec{a} \times \vec{c}|$ is equal to

- **(A)** $\frac{1}{4}$
- **(B)** $\frac{\sqrt{15}}{4}$ ✅
- **(C)** $\frac{15}{16}$
- **(D)** $\frac{\sqrt{15}}{16}$

**Answer:** B

**Solution:**

$\because \vec{a} + 2\vec{b} + 2\vec{c} = \vec{0}$ [Given]

$\Rightarrow \vec{a} + 2\vec{c} = -2\vec{b}$

$\Rightarrow (\vec{a} + 2\vec{c})\cdot(\vec{a} + 2\vec{c}) = (-2\vec{b})\cdot(-2\vec{b})$

$\Rightarrow \vec{a}\cdot\vec{a} + 4\vec{c}\cdot\vec{c} + 4\vec{a}\cdot\vec{c} = 4\vec{b}\cdot\vec{b}$

$\Rightarrow 1 + 4 + 4\vec{a}\cdot\vec{c} = 4$

$\Rightarrow \vec{a}\cdot\vec{c} = \frac{-1}{4}$

$\because |\vec{a}\cdot\vec{c}|^2 + |\vec{a} \times \vec{c}|^2 = 1$ ($\vec{a}$ is unit vector)

$\frac{1}{16} + |\vec{a} \times \vec{c}|^2 = 1$

$|\vec{a} \times \vec{c}|^2 = \frac{15}{16}$

$|\vec{a} \times \vec{c}| = \frac{\sqrt{15}}{4}$


---

## Q87 · Trigonometric Functions · OK · PDF page 27

An aeroplane flying at a constant speed, parallel to the horizontal ground, $\sqrt{3}$ km above it, is observed at an elevation of $60^\circ$ from a point on the ground. If, after five seconds, its elevation from the same point, is $30^\circ$, then the speed (in km/hr) of the aeroplane is

- **(A)** 1500
- **(B)** 750
- **(C)** 720
- **(D)** 1440 ✅

**Answer:** D

**Solution:**

For $\triangle OA_1A$, $OA_1 = \frac{\sqrt{3}}{\tan 60^\circ} = 1$ km.

<img src="images/jeemain-2018-04-15-s1-mat-q87/1.png" alt="the aeroplane at A at height root 3 above the ground and later at B at the same height; O is the observation point on the ground, with A1 and B1 the feet of the verticals from A and B; the line OA makes 60 degrees and the line OB makes 30 degrees with the ground">

For $\triangle OB_1B$, $OB_1 = \frac{\sqrt{3}}{\tan 30^\circ} = 3$ km.

As, a distance of $3 - 1 = 2$ km is covered in 5 seconds. Therefore the speed of the plane is $\frac{2 \times 3600}{5} = 1440$ km/hr


---

## Q88 · Continuity and Differentiability · OK · PDF page 28

Let $S = \{(\lambda, \mu) \in R \times R : f(t) = (|\lambda|e^{|t|} - \mu)\cdot\sin(2|t|),\ t \in R$, is a differentiable function$\}$. Then S is a subset of

- **(A)** $R \times [0, \infty)$ ✅
- **(B)** $(-\infty, 0) \times R$
- **(C)** $[0, \infty) \times R$
- **(D)** $R \times (-\infty, 0)$

**Answer:** A

**Solution:**

$S = \{(\lambda, \mu) \in R \times R :$

$f(t) = (|\lambda|e^{|t|} - \mu)\sin(2|t|),\ t \in R$

$f(t) = \begin{cases} (|\lambda|e^t - \mu)\sin 2t, & t \gt 0 \\ (|\lambda|e^{-t} - \mu)(-\sin 2t), & t \lt 0 \end{cases}$

$f'(t) = \begin{cases} |\lambda|e^t\sin 2t + (|\lambda|e^t - \mu)(2\cos 2t), & t \gt 0 \\ |\lambda|e^{-t}\sin 2t + (|\lambda|e^{-t} - \mu)(-2\cos 2t), & t \lt 0 \end{cases}$

As, $f(t)$ is differentiable $\therefore$ LHD = RHD at $t = 0$

$|\lambda|\sin 2(0) + (|\lambda|e^0 - \mu)2\cos(0) = |\lambda|e^{-0}\sin 2(0) - 2\cos(0)(|\lambda|e^{-0} - \mu)$

$\Rightarrow 0 + (|\lambda| - \mu)2 = 0 - 2(|\lambda| - \mu)$

$\Rightarrow 4(|\lambda| - \mu) = 0$

$\Rightarrow |\lambda| = \mu$

So, $S \equiv (\lambda, \mu) = \{\lambda \in R \ \&\ \mu \in [0, \infty)\}$

Therefore set S is subset of $R \times [0, \infty)$


---

## Q89 · Permutations and Combinations · OK · PDF page 28

n-digit numbers are formed using only three digits 2, 5 and 7. The smallest value of n for which 900 such distinct numbers can be formed, is

- **(A)** 6
- **(B)** 8
- **(C)** 9
- **(D)** 7 ✅

**Answer:** D

**Solution:**

Required n digit numbers is $3^n$ as each place can be filled by 2, 5, 7.

So smallest value of n such that $3^n \gt 900$.

Therefore $n = 7$.


---

## Q90 · Probability · OK · PDF page 28

A box 'A' contains 2 white, 3 red and 2 black balls. Another box 'B' contains 4 white, 2 red and 3 black balls. If two balls are drawn at random, without replacement, from a randomly selected box and one ball turns out to be white while the other ball turns out to be red, then the probability that both balls are drawn from box 'B' is

- **(A)** $\frac{7}{16}$ ✅
- **(B)** $\frac{9}{32}$
- **(C)** $\frac{7}{8}$
- **(D)** $\frac{9}{16}$

**Answer:** A

**Solution:**

Probability of drawing a white ball and then a red ball from bag B is given by $\frac{{}^4C_1 \times {}^2C_1}{{}^9C_2} = \frac{2}{9}$

Probability of drawing a white ball and then a red ball from bag A is given by $\frac{{}^2C_1 \times {}^3C_1}{{}^7C_2} = \frac{2}{7}$

Hence, the probability of drawing a white ball and then a red ball from bag B

$= \frac{\frac{2}{9}}{\frac{2}{7} + \frac{2}{9}} = \frac{2 \times 7}{18 + 14} = \frac{7}{16}$.
