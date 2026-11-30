# 25 Jul 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-07-25-s1/resonance_Mathematics.pdf`


---

## Q1 · Application of Integrals · OK · PDF page 2

The area (in sq. units) of the region, given by the set $\{(x, y) \in R \times R \mid x \ge 0,\ 2x^2 \le y \le 4 - 2x\}$ is:

- **(A)** $\frac{7}{3}$ ✅
- **(B)** $\frac{17}{3}$
- **(C)** $\frac{8}{3}$
- **(D)** $\frac{13}{3}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-07-25-s1-mat-q1/1.png" alt="Parabola y = 2x^2 and the line y = 4 - 2x meeting at (-2, 8) and (1, 2); the shaded region lies in the first quadrant between the y-axis, the parabola and the line, with the points (0, 4), (1, 2), (-2, 0), O and (1, 0) marked">

$2x^2 = 4 - 2x$

$x^2 + x - 2 = 0$

$(x + 2)(x - 1) = 0$

$x = -2,\ x = 1$

Required area $= \frac{1}{2}(2 + 4) \times 1 - \int_0^1 2x^2\,dx = 3 - \frac{2}{3} = \frac{7}{3}$ square units


---

## Q2 · Conic Sections · OK · PDF page 2

The locus of the centroid of the triangle formed by any point P on the hyperbola $16x^2 - 9y^2 + 32x + 36y - 164 = 0$ and its foci is:

- **(A)** $16x^2 - 9y^2 + 32x + 36y - 36 = 0$ ✅
- **(B)** $9x^2 - 16y^2 + 36x + 32y - 36 = 0$
- **(C)** $16x^2 - 9y^2 + 32x + 36y - 144 = 0$
- **(D)** $9x^2 - 16y^2 + 36x + 32y - 144 = 0$

**Answer:** A

**Solution:**

Given $\frac{(x + 1)^2}{9} - \frac{(y - 2)^2}{16} = 1$

Let $x + 1 = X$, $y - 2 = Y$

$\frac{X^2}{9} - \frac{Y^2}{16} = 1$

$a = 3,\ b = 4$

$b^2 = a^2(e^2 - 1) \Rightarrow e = \frac{5}{3}$

Focus $(\pm ae, 0) \Rightarrow X = \pm ae,\ Y = 0$

$x + 1 = \pm 5,\ y - 2 = 0$

$x = -6, 4,\ y = 2$

Hence focus $S(-6, 2),\ S'(4, 2)$

Let any point on the hyperbola $x + 1 = 3\sec\theta,\ y - 2 = 4\tan\theta \Rightarrow P(-1 + 3\sec\theta,\ 2 + 4\tan\theta)$

<img src="images/jeemain-2021-07-25-s1-mat-q2/1.png" alt="Hyperbola with two branches on either side of the vertical line x = -1, centre C(-1, 2) on the horizontal dashed line y = 2">

Hence centroid is $\equiv \left(\frac{-6 + 4 - 1 + 3\sec\theta}{3},\ \frac{2 + 2 + 2 + 4\tan\theta}{3}\right)$

$h = \frac{-3 + 3\sec\theta}{3} \Rightarrow \sec\theta = \frac{3h + 3}{3}$

$\Rightarrow \tan\theta = \frac{3k - 6}{4}$

$\sec^2\theta - \tan^2\theta = 1$

$\left(\frac{3h + 3}{3}\right)^2 - \frac{(3k - 6)^2}{16} = 1$

Locus is $\frac{9(x + 1)^2}{9} - \frac{9(y - 2)^2}{16} = 1$

$\Rightarrow 16x^2 - 9y^2 + 32x + 36y - 36 = 0$


---

## Q3 · Sequences and Series · OK · PDF page 3

Let $S_n$ be the sum of the first n terms of an arithmetic progression. If $S_{3n} = 3S_{2n}$, then the value of $\frac{S_{4n}}{S_{2n}}$ is:

- **(A)** 6 ✅
- **(B)** 8
- **(C)** 4
- **(D)** 2

**Answer:** A

**Solution:**

$\frac{S_{3n}}{S_{2n}} = \frac{\frac{3n}{2}[2a + (3n - 1)d]}{\frac{2n}{2}[2a + (2n - 1)d]} = 3$

$\Rightarrow 2a + (3n - 1)d = 2[2a + (2n - 1)d]$

$\Rightarrow 2a + (n - 1)d = 0$ ......(1)

Now $\frac{S_{4n}}{S_{2n}} = \frac{\frac{4n}{2}[2a + (4n - 1)d]}{\frac{2n}{2}[2a + (2n - 1)d]}$

$= \frac{2[2a + (4n - 1)d]}{[2a + (2n - 1)d]}$

Put $2a = -(n - 1)d$, we have $\frac{S_{4n}}{S_{2n}} = \frac{2[3nd]}{nd} = 6$


---

## Q4 · Probability · OK · PDF page 4

Let 9 distinct balls distributed among 4 boxes, $B_1, B_2, B_3$ and $B_4$. If the probability that $B_3$ contains exactly 3 balls is $k\left(\frac{3}{4}\right)^9$ then k lies in the set:

- **(A)** $\{x \in R : |x - 1| \lt 1\}$
- **(B)** $\{x \in R : |x - 2| \le 1\}$
- **(C)** $\{x \in R : |x - 3| \lt 1\}$ ✅
- **(D)** $\{x \in R : |x - 5| \le 1\}$

**Answer:** C

**Solution:**

The number of ways of distributing 9 distinct balls in 4 boxes $B_1, B_2, B_3$ and $B_4$ is $= 4^9$

When box $B_3$ contains exactly 3 balls then the number of ways $= {}^9C_3 \times (3)^6$

Probability $= {}^9C_3 \times \frac{3^6}{4^9} = \frac{28}{9}\left(\frac{3}{4}\right)^9$

Hence $k = \frac{28}{9} = 3\frac{1}{9}$

Clearly $2 \lt k \lt 4 \Rightarrow k \in \{x \in R : |x - 3| \lt 1\}$


---

## Q5 · Trigonometric Functions · OK · PDF page 4

A spherical gas balloon of radius 16 meter subtends an angle $60^\circ$ at the eye of the observer A while the angle of elevation of its center from the eyes of A is $75^\circ$. Then the height (in meter) of the top most point of the balloon from the level of the observer's eye is:

- **(A)** $8(\sqrt{2} + 2 + \sqrt{3})$
- **(B)** $8(\sqrt{6} + \sqrt{2} + 2)$ ✅
- **(C)** $8(2 + 2\sqrt{3} + \sqrt{2})$
- **(D)** $8(\sqrt{6} - \sqrt{2} + 2)$

**Answer:** B

**Solution:**

In triangle EOD

<img src="images/jeemain-2021-07-25-s1-mat-q5/1.png" alt="A circle of radius 16 with centre O seen from point D on the ground; the two tangent lines from D make an angle of 60 degrees (30 degrees each side of DO), the line DF to the point of tangency F makes 45 degrees with the ground; lengths 16, 16 root 3 and 8 root 6 are marked, with feet of perpendiculars C and C'">

$ED = \frac{16}{\tan 30^\circ} = 16\sqrt{3}$

$DF = 16\sqrt{3}$

Now in $\triangle DFC'$

$C'F = 16\sqrt{3}\sin 45^\circ = 16\sqrt{3} \cdot \frac{1}{\sqrt{2}} = 8\sqrt{6}$

$CB = 8\sqrt{6}$

In $\Delta^{le}$ OBF

$OB = 16\cos 45^\circ = \frac{16}{\sqrt{2}} = 8\sqrt{2}$

Height of top most point $= 8\sqrt{6} + 8\sqrt{2} + 16 = 8(\sqrt{6} + \sqrt{2} + 2)$


---

## Q6 · Determinants · OK · PDF page 5

The values of a and b, for which the system of equations

$2x + 3y + 6z = 8$

$x + 2y + az = 5$

$3x + 5y + 9z = b$

has no solution, are:

- **(A)** $a = 3,\ b = 13$
- **(B)** $a = 3,\ b \ne 13$ ✅
- **(C)** $a \ne 3,\ b = 3$
- **(D)** $a \ne 3,\ b \ne 13$

**Answer:** B

**Solution:**

$\Delta = 0$ and any one of $\Delta_1, \Delta_2$ and $\Delta_3$ should not be equal to zero

$\Delta = \begin{vmatrix} 2 & 3 & 6 \\ 1 & 2 & a \\ 3 & 5 & 9 \end{vmatrix} = 0$

$\Delta = 2[18 - 5a] - 3[9 - 3a] + 6[5 - 6]$

$\Delta = 3 - a = 0$

$a = 3$

$\Delta_1 = \begin{vmatrix} 8 & 3 & 6 \\ 5 & 2 & 3 \\ b & 5 & 9 \end{vmatrix} = 8[18 - 15] - 3[45 - 3b] + 6[25 - 2b] = 3(13 - b)$

$\Delta_2 = \begin{vmatrix} 2 & 8 & 6 \\ 1 & 5 & 3 \\ 3 & b & 9 \end{vmatrix} = 3\begin{vmatrix} 2 & 8 & 2 \\ 1 & 5 & 1 \\ 3 & b & 3 \end{vmatrix} = 0$

$\Delta_3 = \begin{vmatrix} 2 & 3 & 8 \\ 1 & 2 & 5 \\ 3 & 5 & b \end{vmatrix} = 2[2b - 25] - 3[b - 15] + 8[5 - 6] = b - 13$

If $b = 13$, then $\Delta_1, \Delta_2$, and $\Delta_3$ all will be zero.

$\therefore b \ne 13$


---

## Q7 · Continuity and Differentiability · OK · PDF page 6

Let $f : R \to R$ be defined as

$f(x) = \begin{cases} \dfrac{\lambda|x^2 - 5x + 6|}{\mu(5x - x^2 - 6)} & , \ x \lt 2 \\ e^{\frac{\tan(x - 2)}{x - [x]}} & , \ x \gt 2 \\ \mu & , \ x = 2 \end{cases}$

where [x] is the greatest integer less than or equal to x. If f is continuous at $x = 2$, then $\lambda + \mu$ is equal to :

- **(A)** $e(e - 2)$
- **(B)** $2e - 1$
- **(C)** 1
- **(D)** $e(-e + 1)$ ✅

**Answer:** D

**Solution:**

RHL $= \lim_{x \to 2^+} e^{\frac{\tan(x - 2)}{x - [x]}} = \lim_{x \to 2^+} e^{\frac{\tan(x - 2)}{(x - 2)}} = e$

LHL $= \lim_{x \to 2^-} \frac{\lambda}{\mu}\frac{|x^2 - 5x + 6|}{5x - 6 - x^2}$

For $x \lt 2,\ |x^2 - 5x + 6| = x^2 - 5x + 6$

$\therefore$ LHL $= \lim_{x \to 2^-} \frac{\lambda}{\mu}\frac{|x^2 - 5x + 6|}{(5x - 6 - x^2)} = \frac{-\lambda}{\mu}$

Also, $f(2) = \mu$

For $f(x)$ to be continuous at $x = 2$,

RHL = LHL = $f(2)$

$\therefore e = \frac{-\lambda}{\mu} = \mu$

$\Rightarrow \mu = e$ and $\lambda = -e^2$

$\therefore \lambda + \mu = e - e^2$


---

## Q8 · Conic Sections · OK · PDF page 7

Let a parabola P be such that its vertex and focus lie on the positive x-axis at a distance 2 and 4 units from the origin, respectively. If tangents are drawn from O(0,0) to the parabola P which meet P at S and R, then the area (in sq. units) of $\Delta SOR$ is equal to:

- **(A)** $8\sqrt{2}$
- **(B)** 32
- **(C)** 16 ✅
- **(D)** $16\sqrt{2}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-07-25-s1-mat-q8/1.png" alt="Parabola opening to the right with vertex (2, 0) and focus Q(4, 0) on the x-axis; tangents from the origin O touch it at S above and R below the axis, SR is the vertical chord through Q, the angle at O is marked pi/2, and the line x = 0 is the y-axis">

Equation of parabola

$(y - 0)^2 = 4(2)(x - 2)$

origin lies on the directrix $x = 0$

so $\Delta SOR$ is a right angle triangle.

Equation of chord of contact SR is

$T = 0$

$x = 4$

It is latus rectum of parabola

so area of SOR $= \frac{1}{2} \times 4 \times 8 = 16$ square units


---

## Q9 · Trigonometric Functions · OK · PDF page 8

The sum of all values of x in $[0, 2\pi]$, for which $\sin x + \sin 2x + \sin 3x + \sin 4x = 0$, is equal to :

- **(A)** $12\pi$
- **(B)** $8\pi$
- **(C)** $11\pi$
- **(D)** $9\pi$ ✅

**Answer:** D

**Solution:**

$(\sin x + \sin 4x) + (\sin 2x + \sin 3x) = 0$

$\Rightarrow 2\sin\frac{5x}{2}\cos\frac{3x}{2} + 2\sin\frac{5x}{2}\cos\frac{x}{2} = 0$

$\Rightarrow 2\sin\frac{5x}{2}\left(\cos\frac{3x}{2} + \cos\frac{x}{2}\right) = 0$

$\Rightarrow 4\sin\frac{5x}{2}\cos x\cos\frac{x}{2} = 0$

$\Rightarrow \sin\frac{5x}{2} = 0$ or $\cos x = 0$ or $\cos\frac{x}{2} = 0$

$\Rightarrow \frac{5x}{2} = 0, \pi, 2\pi, 3\pi, 4\pi, 5\pi$ or $x = \frac{\pi}{2}, \frac{3\pi}{2}$ or $\frac{x}{2} = \frac{\pi}{2}$

$\Rightarrow x = 0, \frac{2\pi}{5}, \frac{4\pi}{5}, \frac{6\pi}{5}, \frac{8\pi}{5}, \frac{10\pi}{5}$ or $x = \frac{\pi}{2}, \frac{3\pi}{2}$ or $x = \pi$

$\Rightarrow x = 0, \frac{2\pi}{5}, \frac{4\pi}{5}, \frac{6\pi}{5}, \frac{8\pi}{5}, 2\pi, \frac{\pi}{2}, \frac{3\pi}{2}, \pi$

Hence sum of all solutions $= 9\pi$


---

## Q10 · Integrals · OK · PDF page 8

The value of the definite integral $\int_{\pi/24}^{5\pi/24} \frac{dx}{1 + \sqrt[3]{\tan 2x}}$ is :

- **(A)** $\frac{\pi}{12}$ ✅
- **(B)** $\frac{\pi}{6}$
- **(C)** $\frac{\pi}{3}$
- **(D)** $\frac{\pi}{18}$

**Answer:** A

**Solution:**

$\int_a^b f(x)dx = \int_a^b f(a + b - x)dx$

$I = \int_{\pi/24}^{5\pi/24} \frac{dx}{1 + \sqrt[3]{\tan 2x}}$ ......(1)

By property

$I = \int_{\pi/24}^{5\pi/24} \frac{dx}{1 + \sqrt[3]{\cot 2x}}$

$I = \int_{\pi/24}^{5\pi/24} \frac{\sqrt[3]{\tan 2x}\,dx}{1 + \sqrt[3]{\tan 2x}}$ ......(2)

By adding (1) & (2)

$2I = \int_{\pi/24}^{5\pi/24} \frac{(1 + \sqrt[3]{\tan 2x})\,dx}{1 + \sqrt[3]{\tan 2x}}$

$2I = \int_{\pi/24}^{5\pi/24} dx = \frac{\pi}{6}$

$\therefore I = \frac{\pi}{12}$


---

## Q11 · Vector Algebra · OK · PDF page 9

Let the vectors $(2 + a + b)\hat{i} + (a + 2b + c)\hat{j} - (b + c)\hat{k}$, $(1 + b)\hat{i} + 2b\hat{j} - b\hat{k}$ and $(2 + b)\hat{i} + 2b\hat{j} + (1 - b)\hat{k}$, $a, b, c \in R$ be co-planar, Then which of the following is true ?

- **(A)** $3c = a + b$
- **(B)** $2b = a + c$ ✅
- **(C)** $a = b + 2c$
- **(D)** $2a = b + c$

**Answer:** B

**Solution:**

Three vectors are coplanar

$\Rightarrow \begin{vmatrix} 2 + a + b & a + 2b + c & -(b + c) \\ 1 + b & 2b & -b \\ 2 + b & 2b & 1 - b \end{vmatrix} = 0$

Apply $C_2 \to C_2 + C_3$

$\Rightarrow \begin{vmatrix} 2 + a + b & a + b & -(b + c) \\ 1 + b & b & -b \\ 2 + b & 1 + b & 1 - b \end{vmatrix} = 0$

Apply $C_1 \to C_1 - C_2$

$\Rightarrow \begin{vmatrix} 2 & a + b & -(b + c) \\ 1 & b & -b \\ 1 & 1 + b & 1 - b \end{vmatrix} = 0$

$\Rightarrow 2[b - b^2 + b + b^2] - (a + b)(1 - b + b) - (b + c)(1 + b - b) = 0$

$\Rightarrow 2b = a + c$ Ans.


---

## Q12 · Relations and Functions · OK · PDF page 10

Let $g : N \to N$ defined as

$g(3n + 1) = 3n + 2,$

$g(3n + 2) = 3n + 3,$

$g(3n + 3) = 3n + 1$, for all $n \ge 0$.

Then which of the following statements is ture ?

- **(A)** $gogog = g$
- **(B)** There exists a function $f : N \to N$ such that $gof = f$
- **(C)** There exists a one-one function $f : N \to N$ such that $fog = f$
- **(D)** There exists an onto function $f : N \to N$ such that $fog = f$ ✅

**Answer:** D

**Solution:**

$g(3n + 1) = 3n + 2$

$g(3n + 2) = 3n + 3$

$g(3n + 3) = 3n + 1,\ n \ge 0$

For $x = 3n + 1$

(1) $gogog(3n + 1) = gog(3n + 2) = g(3n + 3) = 3n + 1$

Similarly

$gogog(3n + 2) = 3n + 2$

$gogog(3n + 3) = 3n + 3$

So $gogog(x) = x$ $\forall\ x \in N$

(2) As $f : N \to N,\ f = 3n + 1$

$= 3n + 2$

$= 3n + 3$

So, $g(3n + 1) = 3n + 2,\ g(3n + 2) = 3n + 3,\ g(3n + 3) = 3n + 1$

So $g(f(x)) \ne f(x)$

(3) If $f : N \to N$ and f is a one-one function such that $f(g(x)) = f(x)$ then $g(x) = x$

but $g(x) \ne x$

(4) If $f : N \to N$ and f is an onto function such that $f(g(x)) = f(x)$ then

One of its possibilities is by taking f(x) as onto function

$f(x) = \begin{cases} a & x = 3n + 1 \\ a & x = 3n + 2,\ \ a \in N \\ a & x = 3n + 3 \end{cases}$

$\Rightarrow f(g(x)) = f(x)\ \ \forall\ x \in N$


---

## Q13 · Conic Sections · OK · PDF page 11

Let ellipse $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1,\ a^2 \gt b^2$ passes through $\left(\sqrt{\frac{3}{2}}, 1\right)$ and the has eccentricity $\frac{1}{\sqrt{3}}$. If a circle, centered at focus $F(\alpha, 0),\ \alpha \gt 0$ of E and radius $\frac{2}{\sqrt{3}}$, intersects E at two points P and Q, then $PQ^2$ is equal to :

- **(A)** 3
- **(B)** $\frac{16}{3}$ ✅
- **(C)** $\frac{8}{3}$
- **(D)** $\frac{4}{3}$

**Answer:** B

**Solution:**

Let equation of ellipse is $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\ (a \gt b)$

it passes through $\left(\sqrt{\frac{3}{2}}, 1\right) \Rightarrow \frac{3}{2a^2} + \frac{1}{b^2} = 1$ ....(1)

Given $e = \frac{1}{\sqrt{3}} \Rightarrow b^2 = a^2(1 - e^2) = \frac{2}{3}a^2$ .......(2)

Solve (1) & (2) we get $a^2 = 3,\ b^2 = 2$

$\therefore$ Ellipse is $\frac{x^2}{3} + \frac{y^2}{2} = 1$ ....... (3)

Focus $(\pm ae, 0) \equiv \left(\pm\sqrt{3}\cdot\frac{1}{\sqrt{3}}, 0\right) \equiv (\pm 1, 0)$

Hence circle is $(x - 1)^2 + y^2 = \left(\frac{2}{\sqrt{3}}\right)^2 = \frac{4}{3}$ .......(4)

Solve (3) & (4)

$2x^2 + 3\left(\frac{4}{3} - (x - 1)^2\right) = 6$

$2x^2 + 4 - 3(x^2 + 1 - 2x) = 6$

$-x^2 + 6x - 5 = 0$

$x = 1, 5$

When $x = 1 \Rightarrow \frac{1}{3} + \frac{y^2}{2} = 1 \Rightarrow y^2 = \frac{4}{3} \Rightarrow y = \pm\frac{2}{\sqrt{3}}$

Hence $P\left(1, \frac{2}{\sqrt{3}}\right),\ Q\left(1, -\frac{2}{\sqrt{3}}\right) \Rightarrow PQ^2 = \frac{16}{3}$

When $x = 5 \Rightarrow \frac{y^2}{2} = 1 - \frac{25}{3} = -\frac{22}{3} \Rightarrow$ not possible

$PQ^2 = \frac{16}{3}$


---

## Q14 · Continuity and Differentiability · OK · PDF page 12

Let $f : [0, \infty) \to [0, \infty)$ be defined as

$f(x) = \int_0^x [y]\,dy$

where [x] is the greatest integer less than or equal to x. which of the following is true ?

- **(A)** f is continuous at every point in $[0, \infty)$ and differentiable except at the integer points ✅
- **(B)** f is differentiable at every point in $[0, \infty)$.
- **(C)** f is continuous everywhere except at the integer points in $[0, \infty)$
- **(D)** f is both continuous and differentiable except at the integer points in $[0, \infty)$.

**Answer:** A

**Solution:**

$f(x) = \int_0^x [y]\,dy$

Let $n \le x \lt n + 1,\ n \in I$

$= \int_0^1 (0)\,dy + \int_1^2 (1)\,dy + \int_2^3 (2)\,dy + \ldots + \int_{n-1}^n (n - 1)\,dy + \int_n^x (n)\,dy$

$= 0 + 1 + 2 + 3 + \ldots + (n - 1) + n(x - n)$

$= \frac{n(n - 1)}{2} - n^2 + nx$

$\Rightarrow f(x) = \frac{-n - n^2}{2} + nx = nx - \frac{n(n + 1)}{2} \Rightarrow f(x) = n\left(x - \frac{n + 1}{2}\right)$

$\Rightarrow f(x) = \begin{cases} x\left(\dfrac{x - 1}{2}\right) & ;\ x = n\ \text{(Integer)} \\ [x]\left(\dfrac{2x - [x] - 1}{2}\right) & ;\ x \notin \text{Integer} \end{cases}$

Since $\lim_{x \to n} f(x) = \frac{n(n - 1)}{2} = f(n)$

Hence f(x) is continuous at all integers.

But $f'(x) = [x]$ is discontinuous at integers.

So, f(x) is non derivable at $x \in$ integers.


---

## Q15 · Application of Derivatives · OK · PDF page 13

Let $f(x) = 3\sin^4 x + 10\sin^3 x + 6\sin^2 x - 3,\ x \in \left[-\frac{\pi}{6}, \frac{\pi}{2}\right]$. Then, f is :

- **(A)** increasing in $\left(-\frac{\pi}{6}, \frac{\pi}{2}\right)$
- **(B)** decreasing in $\left(-\frac{\pi}{6}, 0\right)$ ✅
- **(C)** increasing in $\left(-\frac{\pi}{6}, 0\right)$
- **(D)** decreasing in $\left(0, \frac{\pi}{6}\right)$

**Answer:** B

**Solution:**

$f(x) = 3\sin^4 x + 10\sin^3 x + 6\sin^2 x - 3$

$f'(x) = 12\sin^3 x\cos x + 30\sin^2 x\cos x + 12\sin x\cos x$

$f'(x) = 0$

$\Rightarrow 6\sin x\cos x(2\sin^2 x + 5\sin x + 2) = 0$

$\sin 2x = 0$ or $2\sin^2 x + 5\sin x + 2 = 0$

$x = 0$ $\qquad (2\sin x + 1)(\sin x + 2) = 0$ [$\sin x + 2 = 0$ is not possible]

$\sin x = \frac{-1}{2}$

$x = \frac{-\pi}{6}$ $\qquad x \in \left(\frac{-\pi}{6}, \frac{\pi}{2}\right)$

Sign of $f'(x)$: $+$ before $-\frac{\pi}{6}$, $-$ between $-\frac{\pi}{6}$ and $0$, $+$ after $0$

Decreasing in $x \in \left(\frac{-\pi}{6}, 0\right)$


---

## Q16 · Complex Numbers and Quadratic Equations · OK · PDF page 13

The number of real roots of the equation $e^{6x} - e^{4x} - 2e^{3x} - 12e^{2x} + e^x + 1 = 0$ is

- **(A)** 2 ✅
- **(B)** 1
- **(C)** 6
- **(D)** 4

**Answer:** A

**Solution:**

$e^{6x} - e^{4x} - 2e^{3x} - 12e^{2x} + e^x + 1 = 0$

$\Rightarrow (e^{3x} - 1)^2 - e^x(e^{3x} - 1) - 12e^{2x} = 0$

$\Rightarrow m^2 - mn - 12n^2 = 0$ where $m = e^{3x} - 1,\ n = e^x$

$\Rightarrow (m - 4n)(m + 3n) = 0$

$\Rightarrow m = 4n$ or $m + 3n = 0$

$\Rightarrow e^{3x} - 1 = 4e^x$ or $(e^{3x} - 1) \cdot e^x = 0$

Case-I $e^{3x} - 1 = 4e^x$

<img src="images/jeemain-2021-07-25-s1-mat-q16/1.png" alt="Graphs of y = e^(3x) - 1 and y = 4e^x on x and y axes; the steeper curve y = e^(3x) - 1 passes through the origin and crosses y = 4e^x once, to the right of the y-axis; the points (0, 4) and (0, 0) are marked">

One solution

Case-II $(e^{3x} - 1)e^x = 0$

$\Rightarrow e^{3x} = 1$

$\Rightarrow x = 0$ (one solution)

$\therefore$ Total 2 roots


---

## Q17 · Differential Equations · OK · PDF page 14

Let $y = y(x)$ be the solution of the differential equation $\frac{dy}{dx} = 1 + xe^{y - x},\ -\sqrt{2} \lt x \lt \sqrt{2},\ y(0) = 0$ then, the minimum value of $y(x),\ x \in (-\sqrt{2}, \sqrt{2})$ is equal to

- **(A)** $(2 - \sqrt{3}) - \log_e 2$
- **(B)** $(1 - \sqrt{3}) - \log_e(\sqrt{3} - 1)$ ✅
- **(C)** $(1 + \sqrt{3}) - \log_e(\sqrt{3} - 1)$
- **(D)** $(2 + \sqrt{3}) + \log_e 2$

**Answer:** B

**Solution:**

$\frac{dy}{dx} = 1 + xe^{y - x}$ .........(1)

$e^{-y}\frac{dy}{dx} = e^{-y} + xe^{-x}$

Put $e^{-y} = t \Rightarrow e^{-y}\frac{dy}{dx} = -\frac{dt}{dx}$

$-\frac{dt}{dx} = t + xe^{-x}$

$\frac{dt}{dx} + t = -xe^{-x}$ ........(2)

I.F. $= e^{\int 1.dx} = e^x$

Solution of equation (2) is

$te^x = \int(-xe^{-x}) \cdot e^x\,dx + c$

$te^x = -\frac{x^2}{2} + c$

$e^{x - y} = -\frac{x^2}{2} + c$ ..........(3)

$\therefore y(0) = 0 \Rightarrow 1 = c \Rightarrow e^{x - y} = \left(\frac{2 - x^2}{2}\right)$

$x - y = \ell n\left(\frac{2 - x^2}{2}\right)$

$y = x - \ell n\left(\frac{2 - x^2}{2}\right)$

Now, $\frac{dy}{dx} = 1 + x\left(\frac{2}{2 - x^2}\right)$

$\Rightarrow \left(\frac{2 - x^2 + 2x}{2 - x^2}\right) = 0$

$\Rightarrow -\left(\frac{x^2 - 2x - 2}{2 - x^2}\right) = 0$

$x = 1 \pm \sqrt{3}$

Sign of $\frac{dy}{dx}$: $-$ before $1 - \sqrt{3}$, $+$ between $1 - \sqrt{3}$ and $1 + \sqrt{3}$, $-$ after $1 + \sqrt{3}$

$\Rightarrow y_{min}$ at $x = 1 - \sqrt{3}\ \Rightarrow y_{min} = (1 - \sqrt{3}) - \ell n(\sqrt{3} - 1)$


---

## Q18 · Binomial Theorem · OK · PDF page 15

If b is very small as compared to the value of a, so that the cube and other higher powers of $\frac{b}{a}$ can be neglected in the identity

$\frac{1}{a - b} + \frac{1}{a - 2b} + \frac{1}{a - 3b} + \ldots\ldots + \frac{1}{a - nb} = \alpha n + \beta n^2 + \gamma n^3$

then the value of $\gamma$ is :

- **(A)** $\frac{a + b}{3a^2}$
- **(B)** $\frac{a^2 + b}{3a^3}$
- **(C)** $\frac{b^2}{3a^3}$ ✅
- **(D)** $\frac{a + b^2}{3a^3}$

**Answer:** C

**Solution:**

$\frac{1}{a - b} + \frac{1}{a - 2b} + \frac{1}{a - 3b} + \ldots\ldots + \frac{1}{a - nb}$

$= \frac{1}{a}\left[\left(1 - \frac{b}{a}\right)^{-1} + \left(1 - \frac{2b}{a}\right)^{-1} + \left(1 - \frac{3b}{a}\right)^{-1} + \ldots\ldots + \left(1 - \frac{nb}{a}\right)^{-1}\right]$

$= \frac{1}{a}\left[\left\{1 + \left(\frac{b}{a}\right) + \left(\frac{b}{a}\right)^2 + \ldots\ldots\right\} + \left\{1 + \left(\frac{2b}{a}\right) + \left(\frac{2b}{a}\right)^2 + \ldots\ldots\right\} + \ldots + \left\{1 + \left(\frac{nb}{a}\right) + \left(\frac{nb}{a}\right)^2 + \ldots\ldots\right\}\right]$

$= \frac{1}{a}\left[n + \frac{b}{a}(1 + 2 + \ldots\ldots + n) + \frac{b^2}{a^2}(1^2 + 2^2 + \ldots\ldots n^2)\right]$

$= \frac{1}{a}\left[n + \frac{n(n + 1)}{2}\frac{b}{a} + \frac{n(n + 1)(2n + 1)}{6}\frac{b^2}{a^2}\right]$

$= \frac{1}{a}\left[n + \frac{n^2}{2}\frac{b}{a} + \frac{n}{2}\frac{b}{a} + \frac{2n^3 + 3n^2 + n}{6}\left(\frac{b^2}{a^2}\right)\right]$

$= n\left(\frac{1}{a} + \frac{b}{2a^2} + \frac{b^2}{6a^3}\right) + \left(\frac{b}{2a^2} + \frac{b^2}{2a^3}\right)n^2 + \frac{b^2}{3a^3}n^3$

by comparing this result to $\alpha n + \beta n^2 + \gamma n^3$

we get $\gamma = \frac{b^2}{3a^3}$


---

## Q19 · Sets · OK · PDF page 15

The Boolean expression $(p \Rightarrow q) \wedge (q \Rightarrow \sim p)$ is equivalent to :

- **(A)** $\sim p$ ✅
- **(B)** $p$
- **(C)** $\sim q$
- **(D)** $q$

**Answer:** A

**Solution:**

$= (p \to q) \wedge (p \to \sim q)$

$= (\sim p \vee q) \wedge (\sim p \vee \sim q)$

$= \sim p \vee (q \wedge \sim q)$

$= \sim p \vee f$

$= \sim p$


---

## Q20 · Three Dimensional Geometry · OK · PDF page 15

Let the foot of perpendicular from a point $P(1, 2, -1)$ to the straight line $L : \frac{x}{1} = \frac{y}{0} = \frac{z}{-1}$ be N. Let a line be drawn from P parallel to the plane $x + y + 2z = 0$ which meets L at point Q. If $\alpha$ is the acute angle between the lines PN and PQ, then $\cos\alpha$ is equal to \_\_\_\_\_\_\_\_

- **(A)** $\frac{\sqrt{3}}{2}$
- **(B)** $\frac{1}{\sqrt{3}}$ ✅
- **(C)** $\frac{1}{2\sqrt{3}}$
- **(D)** $\frac{1}{\sqrt{5}}$

**Answer:** B

**Solution:**

Let foot of $\perp$ from $P(1, 2, -1)$ on line $\frac{x}{1} = \frac{y}{0} = \frac{z}{-1}$ is $N(\lambda, 0, -\lambda)$

$\Rightarrow 1(\lambda - 1) + 0(0 - 2) - 1(-\lambda + 1) = 0$

$\Rightarrow \lambda = 1$

$\Rightarrow N(1, 0, -1)$

Now equation of line passes through $P(1, 2, -1)$ is

$\frac{x - 1}{a} = \frac{y - 2}{b} = \frac{z + 1}{c}$ ...... (1)

This line is parallel to plane $x + y + 2z = 0$

$\Rightarrow a + b + 2c = 0$ ...... (2)

Any point on the line $L : \frac{x}{1} = \frac{y}{0} = \frac{z}{-1}$ is $Q(r, 0, -r)$ lies on line (1)

$\Rightarrow \frac{r - 1}{a} = \frac{0 - 2}{b} = \frac{1 - r}{c}$

$\Rightarrow c = -a$

By (2) we have $b = a$

Hence $a : b : c = a : a : -a$

So, line PQ is $\frac{x - 1}{a} = \frac{y - 2}{a} = \frac{z + 1}{-a}$

And directions line PN is $(0, 2, 0)$

Acute angle between PQ and PN is '$\alpha$' then

$\cos\alpha = \left|\frac{0 + 2a + 0}{\sqrt{3}a \cdot 2}\right| = \frac{1}{\sqrt{3}}$


---

## Q21 · Sequences and Series · OK · PDF page 16

If the value $\left(1 + \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots\ldots \text{upto}\infty\right)^{\log_{(0.25)}\left(\frac{1}{3} + \frac{1}{3^2} + \frac{1}{3^3} + \ldots\ldots\ \text{upto}\ \infty\right)}$ is $\ell$, then $\ell^2$ is equal to \_\_\_\_\_\_\_\_


**Answer:** 3 (± 0)

**Solution:**

$\left(1 + \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots\right)^{\log_{0.25}\left(\frac{\frac{1}{3}}{1 - \frac{1}{3}}\right)} = \ell$

$\left(1 + \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots\right)^{\log_{\frac{1}{4}}\frac{1}{2}} = \ell$

Let $1 + \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots = x$

$(x - 1) = \frac{2}{3} + \frac{6}{3^2} + \frac{10}{3^3} + \ldots$ .... (1)

$\frac{1}{3}(x - 1) = \frac{2}{3^2} + \frac{6}{3^3} + \ldots$ .... (2)

From (1) - (2), we get

$\frac{2}{3}(x - 1) = \frac{2}{3} + \frac{4}{3^2} + \frac{4}{3^3} + \ldots$

$\frac{2}{3}(x - 1) = \frac{2}{3} + \frac{4}{3^2}\left(\frac{1}{1 - \frac{1}{3}}\right)$

$\frac{2}{3}(x - 1) = \frac{2}{3} + \frac{4}{3^2}\cdot\frac{3}{2}$

$\frac{2}{3}(x - 1) = \frac{2}{3} + \frac{2}{3}$

$x - 1 = 2$ & $x = 3$

So, $3^{\log_{\frac{1}{4}}\frac{1}{2}} = \ell$

$3^{\frac{1}{2}} = \ell$

$\ell^2 = 3$


---

## Q22 · Permutations and Combinations · OK · PDF page 17

There are 5 students in class 10, 6 students in class 11 and 8 students in class 12. If the number of ways, in which 10 students can be selected from them so as to include at least 2 students from each class and at most 5 students from the total 11 students of class 10 and 11 is 100 k, then k is equal to \_\_\_\_\_\_\_\_


**Answer:** 238 (± 0)

**Solution:**

Total students $\quad (5)\ \text{Class } 10^{th},\ (6)\ \text{Class } 11^{th},\ (8)\ \text{Class } 12^{th}$

$2,\ 2,\ 6 \to {}^5C_2 \times {}^6C_2 \times {}^8C_6$

$2,\ 3,\ 5 \to {}^5C_2 \times {}^6C_3 \times {}^8C_5$

$3,\ 2,\ 5 \to {}^5C_3 \times {}^6C_2 \times {}^8C_5$

Total number of ways $= {}^5C_2 \times {}^8C_3({}^6C_3 + {}^6C_2) + {}^5C_2 \times {}^6C_2 \times {}^8C_6$

$= 23800$


---

## Q23 · Complex Numbers and Quadratic Equations · OK · PDF page 17

If $\alpha, \beta$ are roots of the equation $x^2 + 5\sqrt{2}x + 10 = 0$, $\alpha \gt \beta$ and $P_n = \alpha^n - \beta^n$ for each positive integer n, then the value of $\left(\frac{P_{17}P_{20} + 5\sqrt{2}P_{17}P_{19}}{P_{18}P_{19} + 5\sqrt{2}P_{18}^2}\right)$ is equal to \_\_\_\_\_\_


**Answer:** 1 (± 0)

**Solution:**

$x^2 + 5\sqrt{2}x + 10 = 0$ ; $\alpha \gt \beta$

$P_n = \alpha^n - \beta^n$

$P_{17} = \alpha^{17} - \beta^{17},\ P_{18} = \alpha^{18} - \beta^{18}$

$\alpha^2 + 10 = -5\sqrt{2}\alpha$ ... (1)

$\beta^2 + 10 = -5\sqrt{2}\beta$ ... (2)

$\Rightarrow \frac{P_{17}\left((\alpha^{20} - \beta^{20}) + 5\sqrt{2}(\alpha^{19} - \beta^{19})\right)}{P_{18}\left((\alpha^{19} - \beta^{19}) + 5\sqrt{2}(\alpha^{18} - \beta^{18})\right)} = \frac{P_{17}\left(\alpha^{18}(\alpha^2 + 5\sqrt{2}\alpha) - \beta^{18}(\beta^2 + 5\sqrt{2}\beta)\right)}{P_{18}\left(\alpha^{17}(\alpha^2 + 5\sqrt{2}\alpha) - \beta^{17}(\beta^2 + 5\sqrt{2}\beta)\right)}$

using eq (1) & (2) $= \frac{P_{17} \cdot P_{18}(-10)}{P_{18} \cdot P_{17}(-10)} = 1$


---

## Q24 · Differential Equations · OK · PDF page 18

Let $y = y(x)$ be solution of the following differential equation $e^y\frac{dy}{dx} - 2e^y\sin x + \sin x\cos^2 x = 0,\ y\left(\frac{\pi}{2}\right) = 0$. If $y(0) = \log_e(\alpha + \beta e^{-2})$, then $4(\alpha + \beta)$ is equal to \_\_\_\_\_\_


**Answer:** 4 (± 0)

**Solution:**

$e^y\frac{dy}{dx} - 2e^y\sin x = -\sin x\cos^2 x$

Put $e^y = t$

$e^y\frac{dy}{dx} = \frac{dt}{dx}$

$\frac{dt}{dx} - 2t\sin x = -\sin x\cos^2 x$

I.F. $= e^{-\int 2\sin x\,dx} = e^{2\cos x}$

$e^y \cdot e^{2\cos x} = \int e^{2\cos x}(-\sin x\cos^2 x)\,dx$

$\cos x = z$

$= \int e^{2z}z^2\,dz$

$\frac{e^{2z}}{2}z^2 - \int e^{2z}z\,dz$

$= \frac{e^{2z}}{2}z^2 - \left[\frac{e^{2z}}{2}z - \frac{e^{2z}}{4}\right] + c$

$\Rightarrow e^y e^{2\cos x} = \frac{e^{2z}}{4}(2z^2 - 2z + 1) + c$

$\Rightarrow e^y e^{2\cos x} = \frac{e^{2\cos x}}{4}(2\cos^2 x - 2\cos x + 1) + c$

$\Rightarrow e^y = \frac{1}{4}(2\cos^2 x - 2\cos x + 1) + c\ (e^{-2\cos x})$

At $x = \frac{\pi}{2}$, $y = 0$,

$\Rightarrow 1 = \frac{1}{4} + c \Rightarrow c = \frac{3}{4}$

$\Rightarrow e^y = \frac{1}{4}(2\cos^2 x - 2\cos x + 1) + \frac{3}{4}e^{-2\cos x}$

$\Rightarrow y(0) = \ell n\left(\frac{1}{4} + \frac{3}{4}e^{-2}\right)$

$\Rightarrow y(0) = \ell n(\alpha + \beta e^{-2})$

$\Rightarrow \alpha = \frac{1}{4},\ \beta = \frac{3}{4}$

$\Rightarrow 4(\alpha + \beta) = 4$


---

## Q25 · Vector Algebra · OK · PDF page 19

Let $\vec{p} = 2\hat{i} + 3\hat{j} + \hat{k}$ and $\vec{q} = \hat{i} + 2\hat{j} + \hat{k}$ be two vectors. If a vector $\vec{r} = (\alpha\hat{i} + \beta\hat{j} + \gamma\hat{k})$ is perpendicular to each of the vectors $(\vec{p} + \vec{q})$ and $(\vec{p} - \vec{q})$, and $|\vec{r}| = \sqrt{3}$, then $|\alpha| + |\beta| + |\gamma|$ is equal to\_\_\_\_\_\_\_


**Answer:** 3 (± 0)

**Solution:**

$(\vec{p} + \vec{q}) \times (\vec{p} - \vec{q}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 5 & 2 \\ 1 & 1 & 0 \end{vmatrix} = -2\hat{i} + 2\hat{j} - 2\hat{k}$

$\vec{r} = \pm\sqrt{3}\,\frac{(\vec{p} + \vec{q}) \times (\vec{p} - \vec{q})}{|(\vec{p} + \vec{q}) \times (\vec{p} - \vec{q})|}$

$= \pm\left(-\hat{i} + \hat{j} - \hat{k}\right)$

so $|\alpha| = 1,\ |\beta| = 1,\ |\gamma| = 1$

$|\alpha| + |\beta| + |\gamma| = 3$


---

## Q26 · Matrices · OK · PDF page 19

Let $S = \{n \in N \mid \begin{pmatrix} 0 & i \\ 1 & 0 \end{pmatrix}^n \begin{pmatrix} a & b \\ c & d \end{pmatrix} = \begin{pmatrix} a & b \\ c & d \end{pmatrix}\ \forall\ a, b, c, d \in R\}$, where $i = \sqrt{-1}$. then the numbers of 2-digit number in the set S is \_\_\_\_\_\_\_\_


**Answer:** 11 (± 0)

**Solution:**

Let $A = \begin{bmatrix} 0 & i \\ 1 & 0 \end{bmatrix}^n$ and $B = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$

$AB = IB$

$(A - I)B = 0$

$A = I$

$\begin{bmatrix} 0 & i \\ 1 & 0 \end{bmatrix}^n = I$

$A^8 = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$

$n$ = multiple of 8

Number of two digit numbers is $S = 11$ $\quad (16, 24, \ldots\ldots, 96)$


---

## Q27 · Binomial Theorem · OK · PDF page 20

The ratio of the coefficient of the middle term in the expansion of $(1 + x)^{20}$ and the sum of the coefficients of two middle terms in expansion of $(1 + x)^{19}$ is \_\_\_\_\_\_\_\_\_\_\_\_\_\_


**Answer:** 1 (± 0)

**Solution:**

$\frac{{}^{20}C_{10}}{{}^{19}C_9 + {}^{19}C_{10}} = \frac{{}^{20}C_{10}}{{}^{20}C_{10}} = 1$


---

## Q28 · Binomial Theorem · OK · PDF page 20

The term independent of 'x' in the expansion of $\left(\frac{x + 1}{x^{2/3} - x^{1/3} + 1} - \frac{x - 1}{x - x^{1/2}}\right)^{10}$, where $x \ne 0, 1$ is equal to \_\_\_\_\_\_


**Answer:** 210 (± 0)

**Solution:**

$\left((x^{1/3} + 1) - \left(\frac{\sqrt{x} + 1}{\sqrt{x}}\right)\right)^{10}$

$(x^{1/3} - x^{-1/2})^{10}$

$T_{r+1} = {}^{10}C_r\,(x^{1/3})^{10 - r}(-x^{-1/2})^r$

$\frac{10 - r}{3} - \frac{r}{2} = 0 \Rightarrow 20 - 2r - 3r = 0$

$\Rightarrow r = 4$

$T_5 = {}^{10}C_4 = \frac{10 \times 9 \times 8 \times 7}{4 \times 3 \times 2 \times 1} = 210$


---

## Q29 · Determinants · OK · PDF page 20

Let $M = \{A = \begin{pmatrix} a & b \\ c & d \end{pmatrix} : a, b, c, d \in \{\pm 3, \pm 2, \pm 1, 0\}\}$. Define $f : M \to Z$, as $f(A) = \det(A)$, for all $A \in M$, where Z is set of all integers. Then the number of $A \in M$ such that $f(A) = 15$ is equal to \_\_\_\_\_\_\_\_


**Answer:** 16 (± 0)

**Solution:**

$|A| = (ad - bc) = 15$

where $a, b, c, d \in \{\pm 1, \pm 2, \pm 3\}$

Case - I $\quad ad = 9$ & $bc = -6$

$ad \equiv (3, 3)$ or $(-3, -3)$ $\quad bc \equiv (2, -3),\ (-2, 3),\ (-3, 2),\ (3, -2)$

Total $= 2 \times 4 = 8$ matrix

Case - II $\quad ad = 6$ and $bc = -9$

Similarly, Total $= 4 \times 2 = 8$ matrix

Total such matrix $= 8 + 8 = 16$ matrix


---

## Q30 · Statistics · OK · PDF page 21

Consider the following frequency distribution<table><tr><td>Class :</td><td>10-20</td><td>20-30</td><td>30-40</td><td>40-50</td><td>50-60</td></tr><tr><td>Frequency</td><td>$\alpha$</td><td>110</td><td>54</td><td>30</td><td>$\beta$</td></tr></table>If the sum of all frequencies is 584 and median is 45, then $|\alpha - \beta|$ is equal to \_\_\_\_\_\_\_\_


**Answer:** 164 (± 0)

**Solution:**

<table><tr><th>Class</th><th>Frequency</th><th>C.F</th></tr><tr><td>10-20</td><td>$\alpha$</td><td>$\alpha$</td></tr><tr><td>20-30</td><td>110</td><td>$\alpha + 110$</td></tr><tr><td>30-40</td><td>54</td><td>$\alpha + 164$</td></tr><tr><td>40-50</td><td>30</td><td>$\alpha + 194$</td></tr><tr><td>50-60</td><td>$\beta$</td><td>$\alpha + \beta + 194 = 584$</td></tr></table>$N = \sum f = 584$

$\alpha + \beta = 390$

Median $(m) = \ell + \left[\frac{\frac{N}{2} - c}{f}\right] \times h$

$\frac{N}{2} = \frac{584}{2} = 292$

$m = 45 = 40 + \left[\frac{292 - (\alpha + 164)}{30}\right] \times 10$

$45 = 40 + \left(\frac{128 - \alpha}{3}\right)$

$5 = \frac{128 - \alpha}{3}$

$15 = 128 - \alpha$

$\alpha = 113$

$\beta = 277$

$|\alpha - \beta| = |113 - 277| = 164$
