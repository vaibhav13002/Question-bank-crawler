# 8 Apr 2018 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2018/2018-04-08/careerpoint_que_1733380659.pdf`


---

## Q61 · Sets · OK · PDF page 41

Two sets A and B are as under:

$A = \{(a, b) \in \mathbf{R} \times \mathbf{R} : |a - 5| \lt 1 \text{ and } |b - 5| \lt 1\}$;

$B = \{(a, b) \in \mathbf{R} \times \mathbf{R} : 4(a - 6)^2 + 9(b - 5)^2 \le 36\}$. Then

- **(A)** $B \subset A$
- **(B)** $A \subset B$ ✅
- **(C)** $A \cap B = \phi$ (an empty set)
- **(D)** neither $A \subset B$ nor $B \subset A$

**Answer:** B

**Solution:**

From set A

$|a - 5| \lt 1$ gives $-1 \lt a - 5 \lt 1$, so $4 \lt a \lt 6$; $|b - 5| \lt 1$ gives $-1 \lt b - 5 \lt 1$, so $4 \lt b \lt 6$

$A = \{4 \lt a \lt 6,\ 4 \lt b \lt 6\}$

From set B

$\frac{(a - 6)^2}{9} + \frac{(b - 5)^2}{4} \le 1$

<img src="images/jeemain-2018-04-08-mat-q61/1.png" alt="ellipse with centre (6, 5); its vertices are marked (3, 5), (9, 5), (6, 7) and (6, 3), with the horizontal and vertical axes drawn through the centre">

$B = \{3 \lt a \lt 9,\ 3 \lt b \lt 7\}$

$A \subset B$


---

## Q62 · Complex Numbers and Quadratic Equations · OK · PDF page 41

Let $S = \{x \in \mathbf{R} : x \ge 0 \text{ and } 2|\sqrt{x} - 3| + \sqrt{x}(\sqrt{x} - 6) + 6 = 0\}$. Then S :

- **(A)** is an empty set
- **(B)** contains exactly one element
- **(C)** contains exactly two elements ✅
- **(D)** contains exactly four elements

**Answer:** C

**Solution:**

$2|\sqrt{x} - 3| + \sqrt{x}(\sqrt{x} - 6) + 6 = 0$

Let $\sqrt{x} = t$

$2|t - 3| + t^2 - 6t + 6 = 0$

case (i) $t \lt 3$ ...(1)

$-2t + 6 + t^2 - 6t + 6 = 0$

$t^2 - 8t + 12 = 0$

$t = 2, 6$

Since $t \lt 3$, hence $t = 2$

$\sqrt{x} = 2$, $x = 4$

case (ii) $t \ge 3$

$2t - 6 + t^2 - 6t + 6 = 0$

$t^2 - 4t = 0$

$t = 4, 0$

Since $t \ge 3$, hence $t = 4$

$\sqrt{x} = 4$, $x = 16$


---

## Q63 · Complex Numbers and Quadratic Equations · OK · PDF page 42

If $\alpha, \beta \in \mathbf{C}$ are the distinct roots, of the equation $x^2 - x + 1 = 0$, then $\alpha^{101} + \beta^{107}$ is equal to

- **(A)** $-1$
- **(B)** $0$
- **(C)** $1$ ✅
- **(D)** $2$

**Answer:** C

**Solution:**

We have, $x^2 - x + 1 = 0$

$\alpha, \beta = \frac{1 \pm \sqrt{1 - 4}}{2} = \frac{1 \pm i\sqrt{3}}{2}$

$\alpha = \frac{1 + i\sqrt{3}}{2} = -\omega^2$

and $\beta = \frac{1 - i\sqrt{3}}{2} = -\omega$

$\alpha^{101} + \beta^{107} = (-\omega^2)^{101} + (-\omega)^{107}$

$= -\omega^{202} - \omega^{107}$

$= -\omega - \omega^2$

$= -(\omega + \omega^2)$

$= 1$


---

## Q64 · Determinants · OK · PDF page 43

If $\begin{vmatrix} x - 4 & 2x & 2x \\ 2x & x - 4 & 2x \\ 2x & 2x & x - 4 \end{vmatrix} = (A + Bx)(x - A)^2$, then the ordered pair $(A, B)$ is equal to :

- **(A)** $(-4, -5)$
- **(B)** $(-4, 3)$
- **(C)** $(-4, 5)$ ✅
- **(D)** $(4, 5)$

**Answer:** C

**Solution:**

$\begin{vmatrix} x - 4 & 2x & 2x \\ 2x & x - 4 & 2x \\ 2x & 2x & x - 4 \end{vmatrix} = (A + Bx)(x - A)^2$

Put $x = 0$ both side, we get

$\begin{vmatrix} -4 & 0 & 0 \\ 0 & -4 & 0 \\ 0 & 0 & -4 \end{vmatrix} = (A + 0)(0 - A)^2$

$-4^3 = A^3$

$A = -4$

Put $x = 1$ both side, we get

$\begin{vmatrix} -3 & 2 & 2 \\ 2 & -3 & 2 \\ 2 & 2 & -3 \end{vmatrix} = (A + B)(1 - A)^2$

$-3(9 - 4) - 2(-6 - 4) + 2(4 + 6) = (-4 + B)(1 + 4)^2$

$-15 + 20 + 20 = (-4 + B) \cdot 5^2$

$25 = (-4 + B) \cdot 25$

$-4 + B = 1$

$B = 5$


---

## Q65 · Determinants · OK · PDF page 43

If the system of linear equations

$x + ky + 3z = 0$

$3x + ky - 2z = 0$

$2x + 4y - 3z = 0$

has a non-zero solution $(x, y, z)$ then $\frac{xz}{y^2}$ is equal to

- **(A)** $-10$
- **(B)** $10$ ✅
- **(C)** $-30$
- **(D)** $30$

**Answer:** B

**Solution:**

Linear equation has non zero solution

Hence $\begin{vmatrix} 1 & k & 3 \\ 3 & k & -2 \\ 2 & 4 & -3 \end{vmatrix} = 0$

$1(-3k + 8) - k(-9 + 4) + 3(12 - 2k) = 0$

$-3k + 8 + 9k - 4k + 36 - 6k = 0$

$-4k = -44$

$k = 11$

Hence equations are

$x + 11y + 3z = 0$ ...(1)

$3x + 11y - 2z = 0$ ...(2)

$2x + 4y - 3z = 0$ ...(3)

add (1) and (3)

$3x + 15y = 0$

$x = -5y$

from (3) $2x + 4y - 3z = 0$

$\because x = -5y$

$-10y + 4y - 3z = 0$

$-6y - 3z = 0$

$z = -2y$

consider $\frac{xz}{y^2} = \frac{(-5y)(-2y)}{y^2} = 10$


---

## Q66 · Permutations and Combinations · OK · PDF page 44

From 6 different novels and 3 different dictionaries, 4 novels and 1 dictionary are to be selected and arranged in a row on a shelf so that the dictionary is always in the middle. The number of such arrangements is :

- **(A)** at least 1000 ✅
- **(B)** less than 500
- **(C)** at least 500 but less than 750
- **(D)** at least 750 but less than 1000

**Answer:** A

**Solution:**

${}^6C_4 \times {}^3C_1 \times 4!$

$= 45 \times 24$

$= 1080$


---

## Q67 · Binomial Theorem · OK · PDF page 45

The sum of the co-efficients of all odd degree terms in the expansion of $\left(x + \sqrt{x^3 - 1}\right)^5 + \left(x - \sqrt{x^3 - 1}\right)^5$, $(x \gt 1)$ is

- **(A)** $-1$
- **(B)** $0$
- **(C)** $1$
- **(D)** $2$ ✅

**Answer:** D

**Solution:**

$\left(x + \sqrt{x^3 - 1}\right)^5 + \left(x - \sqrt{x^3 - 1}\right)^5$

$= 2\left[{}^5C_0 (x)^5 + {}^5C_2 (x)^3 \left(\sqrt{x^3 - 1}\right)^2 + {}^5C_4 (x)^1 \left(\sqrt{x^3 - 1}\right)^4\right]$

$= 2[x^5 + 10x^3(x^3 - 1) + 5x(x^3 - 1)^2]$

$= 2[x^5 + 10x^6 - 10x^3 + 5x(x^6 - 2x^3 + 1)]$

$= 2[x^5 + 10x^6 - 10x^3 + 5x^7 - 10x^4 + 5x]$

$= 2[1 - 10 + 5 + 5]$

$= 2$


---

## Q68 · Sequences and Series · OK · PDF page 45

Let $a_1, a_2, a_3, \ldots, a_{49}$ be in A.P. such that $\displaystyle\sum_{k=0}^{12} a_{4k+1} = 416$ and $a_9 + a_{43} = 66$.

If $a_1^2 + a_2^2 + \ldots + a_{17}^2 = 140\,m$, then m is equal to :

- **(A)** $66$
- **(B)** $68$
- **(C)** $34$ ✅
- **(D)** $33$

**Answer:** C

**Solution:**

If $a_1 + a_5 + a_9 + a_{13} + \ldots + a_{49} = 416$

$6(a_1 + a_{49}) + a_{25} = 416$

$6(a_1 + a_1 + 48d) + (a_1 + 24d) = 416$

$12(a_1 + 24d) + (a_1 + 24d) = 416$

$13(a_1 + 24d) = 416$

$a_1 + 24d = 32$ ...(1)

and $a_9 + a_{43} = 66$

$a_1 + 8d + a_1 + 42d = 66$

$2a_1 + 50d = 66$

$(a_1 + 25d) = 33$ ...(2)

By (1) and (2) $d = 1$, $a_1 = 8$

$(a_1^2 + a_2^2 + \ldots + a_{17}^2) = 140\,m$

$a_1^2 + (a_1 + 1)^2 + (a_1 + 2)^2 + \ldots + (a_1 + 16)^2 = 140\,m$

$17a_1^2 + 2a_1(1 + 2 + 3 + \ldots + 16) + (1^2 + 2^2 + \ldots + 16^2) = 140\,m$

$17 \times 64 + 2 \times 8\left(\frac{16 \times 17}{2}\right) + \frac{16 \times 33 \times 17}{6} = 140\,m$

$1088 + 2176 + 1496 = 140\,m$

$4760 = 140\,m$

$34 = m$


---

## Q69 · Sequences and Series · OK · PDF page 46

Let A be the sum of the first 20 terms and B be the sum of the first 40 terms of the series

$1^2 + 2 \cdot 2^2 + 3^2 + 2 \cdot 4^2 + 5^2 + 2 \cdot 6^2 + \ldots$. If $B - 2A = 100\lambda$, then $\lambda$ is equal to :

- **(A)** $232$
- **(B)** $248$ ✅
- **(C)** $464$
- **(D)** $496$

**Answer:** B

**Solution:**

Sum of first 20 terms

$A = (1^2 + 3^2 + \ldots + 19^2) + 2(2^2 + 4^2 + \ldots + 20^2)$

$A = (1^2 + 2^2 + 3^2 + \ldots + 19^2 + 20^2) + (2^2 + 4^2 + \ldots + 20^2)$

$A = \frac{20 \times 41 \times 21}{6} + 2^2(1^2 + 2^2 + \ldots + 10^2)$

$A = 2870 + 4 \times \frac{10 \times 11 \times 21}{6}$

$A = 2870 + 1540$

$A = 4410$

Now, sum of first 40 terms

$B = (1^2 + 2^2 + \ldots + 40^2) + (2^2 + 4^2 + \ldots + 40^2)$

$= \frac{40 \times 41 \times 81}{6} + 2^2(1^2 + 2^2 + \ldots + 20^2)$

$= \frac{40 \times 41 \times 81}{6} + 4\left(\frac{20 \times 21 \times 41}{6}\right)$

$= 22140 + 11480$

$= 33620$

So, $B - 2A = 100\lambda$

$33620 - 8820 = 100\lambda$

$24800 = 100\lambda$

$\lambda = 248$


---

## Q70 · Limits and Derivatives · OK · PDF page 47

For each $t \in \mathbf{R}$, let $[t]$ be the greatest integer less than or equal to t.

Then $\displaystyle\lim_{x \to 0^+} x\left(\left[\frac{1}{x}\right] + \left[\frac{2}{x}\right] + \ldots + \left[\frac{15}{x}\right]\right)$

- **(A)** is equal to 0.
- **(B)** is equal to 15.
- **(C)** is equal to 120. ✅
- **(D)** does not exist (in $\mathbf{R}$)

**Answer:** C

**Solution:**

$\displaystyle\lim_{x \to 0^+} x\left(\left[\frac{1}{x}\right] + \left[\frac{2}{x}\right] + \ldots + \left[\frac{15}{x}\right]\right)$

$= \displaystyle\lim_{x \to 0^+} x\left\{\left(\frac{1}{x} + \frac{2}{x} + \ldots + \frac{15}{x}\right) - \left(\left\{\frac{1}{x}\right\} + \left\{\frac{2}{x}\right\} + \ldots + \left\{\frac{15}{x}\right\}\right)\right\}$

where $\{\ \}$ denotes fractional part of x

$\displaystyle\lim_{x \to 0^+} x\left(\frac{1}{x} + \frac{2}{x} + \ldots + \frac{15}{x} - 0\right)$

$= 1 + 2 + \ldots + 15$

$= \frac{15(15 + 1)}{2}$

$= 15 \times 8$

$= 120$


---

## Q71 · Continuity and Differentiability · OK · PDF page 47

Let $S = \{t \in \mathbf{R} : f(x) = |x - \pi| \cdot (e^{|x|} - 1)\sin|x| \text{ is not differentiable at } t\}$. Then the set S is equal to :

- **(A)** $\phi$ (an empty set) ✅
- **(B)** $\{0\}$
- **(C)** $\{\pi\}$
- **(D)** $\{0, \pi\}$

**Answer:** A

**Solution:**

$S = \{t \in \mathbf{R},\ f(x) = |x - \pi| \cdot (e^{|x|} - 1) \cdot \sin|x|\}$

Doubtful points, $x = 0, \pi$

At $x = \pi$

$f(x) = |x - \pi|(e^x - 1)\sin x = \begin{cases} (x - \pi)(e^x - 1)\sin x & x \gt \pi \\ -(x - \pi)(e^x - 1)\sin x & x \lt \pi \end{cases}$

$f'(\pi + h) = (x - \pi)(e^x - 1)\cos x + (x - \pi)\sin x \cdot e^x + (e^x - 1)\sin x \cdot 1$

at $x = \pi$, $= 0 + 0 + 0$

similarly $f'(\pi - h) = 0$

hence at $x = \pi$, differentiable

at $x = 0$

$f(x) = \begin{cases} -(x - \pi)(e^x - 1)\sin x & x \gt 0 \\ +(x - \pi)(e^{-x} - 1)\sin x & x \lt 0 \end{cases}$

$f'(0 + h) = -\{(x - \pi)(e^x - 1)\cos x + (e^x - 1)\sin x \cdot 1 + (x - \pi)\sin x \cdot e^x\}$

at $x = 0$, $= -\{(-\pi) \cdot 0 + 0 + 0\}$

similarly $f'(0 - h) = 0$

hence differentiable at $x = 0$ also differentiable every where


---

## Q72 · Application of Derivatives · OK · PDF page 48

If the curves $y^2 = 6x$, $9x^2 + by^2 = 16$ intersect each other at right angles, then the value of b is :

- **(A)** $6$
- **(B)** $\frac{7}{2}$
- **(C)** $4$
- **(D)** $\frac{9}{2}$ ✅

**Answer:** D

**Solution:**

$y^2 = 6x$ ...(1)

and $9x^2 + by^2 = 16$ ...(2)

slope of tangent of first curve

$2y \cdot \frac{dy}{dx} = 6$

$m_1 = \frac{dy}{dx} = \frac{6}{2y}$ ...(3)

slope of tangent of second curve

$18x + 2by\frac{dy}{dx} = 0$

$m_2 = \frac{dy}{dx} = \frac{-18x}{2by} = \frac{-9x}{by}$ ...(4)

Since curve intersect at right angle

$\therefore m_1 m_2 = -1$

$\Rightarrow \left(\frac{6}{2y}\right)\left(-\frac{9x}{by}\right) = -1$

$\Rightarrow -27x = -by^2$

$\Rightarrow -27x = -b(6x)$ (from (1))

$\Rightarrow b = \frac{27}{6} = \frac{9}{2}$


---

## Q73 · Application of Derivatives · OK · PDF page 49

Let $f(x) = x^2 + \frac{1}{x^2}$ and $g(x) = x - \frac{1}{x}$, $x \in \mathbf{R} - \{-1, 0, 1\}$. If $h(x) = \frac{f(x)}{g(x)}$, then the local minimum value of $h(x)$ is

- **(A)** $3$
- **(B)** $-3$
- **(C)** $-2\sqrt{2}$
- **(D)** $2\sqrt{2}$ ✅

**Answer:** D

**Solution:**

$f(x) = x^2 + \frac{1}{x^2}$, $g(x) = x - \frac{1}{x}$

$h(x) = \frac{x^2 + \frac{1}{x^2}}{x - \frac{1}{x}} = \frac{\left(x - \frac{1}{x}\right)^2 + 2}{x - \frac{1}{x}}$

$h(x) = x - \frac{1}{x} + \frac{2}{x - \frac{1}{x}}$

Differentiate both side

$h'(x) = 1 + \frac{1}{x^2} - \frac{2}{\left(x - \frac{1}{x}\right)^2}\left(1 + \frac{1}{x^2}\right)$

$= \left(1 + \frac{1}{x^2}\right)\left[\frac{\left(x - \frac{1}{x}\right)^2 - 2}{\left(x - \frac{1}{x}\right)^2}\right]$

$= \frac{\left(1 + \frac{1}{x^2}\right)}{\left(x - \frac{1}{x}\right)^2}\left[\frac{(x^2 - 1)^2 - 2x^2}{x^2}\right]$

$= \frac{(1 + x^2)}{\left(x - \frac{1}{x}\right)^2 x^4}[x^4 + 1 - 4x^2] = 0$

$= (x^2 - 2)^2 - 3 = 0$

$= x^2 = 2 \pm \sqrt{3}$

$= x^2 = \frac{(\sqrt{3} \pm 1)^2}{2}$

$= x = \pm\left(\frac{\sqrt{3} \pm 1}{\sqrt{2}}\right)$

<img src="images/jeemain-2018-04-08-mat-q73/1.png" alt="sign scheme of the derivative on the number line, with the points -(root 3 + 1)/2, -1, -(root 3 - 1)/2, 0, (root 3 - 1)/2, 1 and (root 3 + 1)/2 marked; the signs of the derivative from left to right are minus, plus, minus, minus, plus (as printed in the source)">

$x = \frac{\sqrt{3} + 1}{\sqrt{2}}$

$\frac{1}{x} = \frac{\sqrt{2}}{\sqrt{3} + 1} \cdot \frac{\sqrt{3} - 1}{\sqrt{3} - 1} = \frac{\sqrt{3} - 1}{\sqrt{2}}$

$x - \frac{1}{x} = \frac{2}{\sqrt{2}} = \sqrt{2}$

$\sqrt{2} + \frac{2}{\sqrt{2}} = 2\sqrt{2}$


---

## Q74 · Integrals · OK · PDF page 50

The integral $\displaystyle\int \frac{\sin^2 x \cos^2 x}{(\sin^5 x + \cos^3 x \sin^2 x + \sin^3 x \cos^2 x + \cos^5 x)^2}\,dx$ is equal to

(where C is a constant of integration)

- **(A)** $\frac{1}{3(1 + \tan^3 x)} + C$
- **(B)** $\frac{-1}{3(1 + \tan^3 x)} + C$ ✅
- **(C)** $\frac{1}{1 + \cot^3 x} + C$
- **(D)** $\frac{-1}{1 + \cot^3 x} + C$

**Answer:** B

**Solution:**

$\displaystyle\int \frac{\sin^2 x \cos^2 x\,dx}{(\sin^5 x + \cos^3 x \sin^2 x + \sin^3 x \cos^2 x + \cos^5 x)^2}$

$= \displaystyle\int \frac{\sin^2 x \cdot \cos^2 x\,dx}{\{(\sin^2 x(\sin^3 x + \cos^3 x) + \cos^2 x(\sin^3 x + \cos^3 x)\}^2}$

$= \displaystyle\int \frac{\sin^2 x \cdot \cos^2 x\,dx}{\{(\sin^2 x + \cos^2 x)(\sin^3 x + \cos^3 x)\}^2}$

$= \displaystyle\int \frac{\sin^2 x \cos^2 x\,dx}{(\sin^3 x + \cos^3 x)^2}$

divide by $\cos^3 x$ in nominator and denominator we get

$= \displaystyle\int \frac{\sec^2 x \cdot \tan^2 x}{(\tan^3 x + 1)^2}\,dx$

Let $1 + \tan^3 x = t$

$3\tan^2 x \sec^2 x\,dx = dt$

$= \frac{1}{3}\displaystyle\int \frac{dt}{t^2} = -\frac{1}{3}\frac{1}{t} + C$

$= -\frac{1}{3(1 + \tan^3 x)} + C$


---

## Q75 · Integrals · OK · PDF page 51

The value of $\displaystyle\int_{-\pi/2}^{\pi/2} \frac{\sin^2 x}{1 + 2^x}\,dx$ is :

- **(A)** $\frac{\pi}{8}$
- **(B)** $\frac{\pi}{2}$
- **(C)** $4\pi$
- **(D)** $\frac{\pi}{4}$ ✅

**Answer:** D

**Solution:**

$I = \displaystyle\int_{-\pi/2}^{\pi/2} \frac{\sin^2 x\,dx}{1 + 2^x}$

$I = \displaystyle\int_{-\pi/2}^{\pi/2} \frac{\sin^2(0 - x)}{1 + 2^{0 - x}}\,dx$ $\left[\text{Use } \displaystyle\int_a^b f(x)\,dx = \displaystyle\int_a^b f(a + b - x)\,dx\right]$

$2I = \displaystyle\int_{-\pi/2}^{\pi/2} \left(\frac{\sin^2 x}{1 + 2^x} + \frac{2^x \cdot \sin^2 x}{2^x + 1}\right)dx$

$2I = \displaystyle\int_{-\pi/2}^{\pi/2} \frac{\sin^2 x}{1 + 2^x}(1 + 2^x)\,dx$

$= \displaystyle\int_{-\pi/2}^{\pi/2} \sin^2 x\,dx$ [by using property $\displaystyle\int_{-a}^{a} f(x)\,dx = 2\displaystyle\int_0^a f(x)\,dx$, when $f(x)$ is even]

$2I = 2\displaystyle\int_0^{\pi/2} \sin^2 x\,dx$

$= \frac{\pi}{4}$


---

## Q76 · Application of Integrals · OK · PDF page 52

Let $g(x) = \cos x^2$, $f(x) = \sqrt{x}$, and $\alpha, \beta\ (\alpha \lt \beta)$ be the roots of the quadratic equation $18x^2 - 9\pi x + \pi^2 = 0$. Then the area (in sq. units) bounded by the curve $y = (g \circ f)(x)$ and the lines $x = \alpha$, $x = \beta$ and $y = 0$, is:

- **(A)** $\frac{1}{2}(\sqrt{3} - 1)$ ✅
- **(B)** $\frac{1}{2}(\sqrt{3} + 1)$
- **(C)** $\frac{1}{2}(\sqrt{3} - \sqrt{2})$
- **(D)** $\frac{1}{2}(\sqrt{2} - 1)$

**Answer:** A

**Solution:**

$18x^2 - 9\pi x + \pi^2 = 0$

$18x^2 - 3\pi x - 6\pi x + \pi^2 = 0$

$3x(6x - \pi) - \pi(6x - \pi) = 0$

$(6x - \pi)(3x - \pi) = 0$

$x = \frac{\pi}{6}, \frac{\pi}{3}$

$\alpha \lt \beta$, so $\alpha = \frac{\pi}{6}$, $\beta = \frac{\pi}{3}$

Now $y = g \circ f(x)$

$g(f(x)) = g(\sqrt{x}) = \cos x$

<img src="images/jeemain-2018-04-08-mat-q76/1.png" alt="graph of y = cos x for x from 0, falling through zero and dipping below the x-axis; the region under the curve between x = pi/6 and x = pi/3, above the x-axis, is shaded">

Area $= \displaystyle\int_{\pi/6}^{\pi/3} \cos x\,dx = (\sin x)_{\pi/6}^{\pi/3}$

$= \frac{\sqrt{3}}{2} - \frac{1}{2}$


---

## Q77 · Differential Equations · OK · PDF page 53

Let $y = y(x)$ be the solution of the differential equation $\sin x\dfrac{dy}{dx} + y\cos x = 4x$, $x \in (0, \pi)$. If $y\left(\frac{\pi}{2}\right) = 0$, then $y\left(\frac{\pi}{6}\right)$ is equal to:

- **(A)** $\frac{4}{9\sqrt{3}}\pi^2$
- **(B)** $\frac{-8}{9\sqrt{3}}\pi^2$
- **(C)** $-\frac{8}{9}\pi^2$ ✅
- **(D)** $-\frac{4}{9}\pi^2$

**Answer:** C

**Solution:**

$\sin x\dfrac{dy}{dx} + y \cdot \cos x = 4x$

Divide by $\sin x$

$\Rightarrow \dfrac{dy}{dx} + y \cdot \cot x = \dfrac{4x}{\sin x}$, $x \ne 0$

Now integrating factor

I.F. $= e^{\int \cot x\,dx} = e^{\log \sin x} = \sin x$

$\therefore$ solution

$y \cdot \sin x = \displaystyle\int \frac{4x}{\sin x} \cdot \sin x\,dx$

$y \cdot \sin x = \displaystyle\int 4x\,dx$

$y \cdot \sin x = 2x^2 + c$ ....(1)

at $x = \frac{\pi}{2}$, $y = 0$

$\therefore c = -\frac{\pi^2}{2}$

From (1)

$\Rightarrow y \cdot \sin x = 2x^2 - \frac{\pi^2}{2}$

at $x = \frac{\pi}{6}$

$y \cdot \frac{1}{2} = 2 \times \frac{\pi^2}{36} - \frac{\pi^2}{2}$

$y = \frac{\pi^2}{9} - \pi^2$

$= -\frac{8\pi^2}{9}$


---

## Q78 · Straight Lines · OK · PDF page 54

A straight line through a fixed point $(2, 3)$ intersects the coordinate axes at distinct points P and Q. If O is the origin and the rectangle OPRQ is completed, then the locus of R is:

- **(A)** $3x + 2y = 6$
- **(B)** $2x + 3y = xy$
- **(C)** $3x + 2y = xy$ ✅
- **(D)** $3x + 2y = 6xy$

**Answer:** C

**Solution:**

<img src="images/jeemain-2018-04-08-mat-q78/1.png" alt="a straight line through the point (2, 3) cutting the y-axis at Q and the x-axis at P; O is the origin and the rectangle OPRQ is completed with R(h, k), shown by dashed lines">

Let R be $(h, k)$

$\therefore$ equation of line PQ $\frac{x}{h} + \frac{y}{k} = 1$

It passes through $(2, 3)$

$\therefore \frac{2}{h} + \frac{3}{k} = 1$

$\therefore$ locus $\frac{2}{x} + \frac{3}{y} = 1$

$2y + 3x = xy$


---

## Q79 · Straight Lines · OK · PDF page 54

Let the orthocenter and centroid of a triangle be $A(-3, 5)$ and $B(3, 3)$ respectively. If C is the circumcentre of this triangle, then the radius of the circle having line segment AC as diameter, is:

- **(A)** $\sqrt{10}$
- **(B)** $2\sqrt{10}$
- **(C)** $3\sqrt{\frac{5}{2}}$ ✅
- **(D)** $\frac{3\sqrt{5}}{2}$

**Answer:** C

**Solution:**

orthocentre $A(-3, 5)$

Centroid $B(3, 3)$

The centroid B divides the line from the orthocentre A to the circumcentre $(h, k)$ in the ratio $2 : 1$.

By section formula

$\frac{2h + (-3)}{3} = 3$, $2h - 3 = 9$, $h = 6$

$\frac{2k + 5}{3} = 3$, $2k + 5 = 9$, $k = 2$

$C(6, 2)$

$A(-3, 5)$

diameter $AC = \sqrt{9^2 + 3^2} = 3\sqrt{9 + 1} = 3\sqrt{10}$

Radius $= \frac{3\sqrt{10}}{2} = 3\sqrt{\frac{5}{2}}$


---

## Q80 · Conic Sections · OK · PDF page 55

If the tangent at $(1, 7)$ to the curve $x^2 = y - 6$ touches the circle $x^2 + y^2 + 16x + 12y + c = 0$ then the value of c is:

- **(A)** $195$
- **(B)** $185$
- **(C)** $85$
- **(D)** $95$ ✅

**Answer:** D

**Solution:**

Curve $x^2 = y - 6$

$\Rightarrow 2x = \frac{dy}{dx} - 0$

$\Rightarrow \left(\frac{dy}{dx}\right)_{(1, 7)} = 2$

Equation of tangent at $(1, 7)$

$y - 7 = 2(x - 1)$

$\Rightarrow 2x - y + 5 = 0$ ....(1)

Line (1) touches the circle $x^2 + y^2 + 16x + 12y + c = 0$

$\therefore p = r$

$\left|\frac{2(-8) - (-6) + 5}{\sqrt{4 + 1}}\right| = \sqrt{64 + 36 - c}$

$\Rightarrow \frac{25}{5} = 100 - c$

$\Rightarrow 5 = 100 - c$

$\Rightarrow c = 95$


---

## Q81 · Conic Sections · OK · PDF page 56

Tangent and normal are drawn at $P(16, 16)$ on the parabola $y^2 = 16x$, which intersect the axis of the parabola at A and B, respectively. If C is the centre of the circle through the points P, A and B and $\angle CPB = \theta$, then a value of $\tan\theta$ is:

- **(A)** $\frac{1}{2}$
- **(B)** $2$ ✅
- **(C)** $3$
- **(D)** $\frac{4}{3}$

**Answer:** B

**Solution:**

$y^2 = 16x$

Slope of tangent $\frac{dy}{dx} = \frac{16}{2y} = \frac{8}{y}$

$\left(\frac{dy}{dx}\right)_{(16, 16)} = \frac{1}{2}$

Equation of tangent

$y - 16 = \frac{1}{2}(x - 16)$

$\Rightarrow 2y - 32 = x - 16$

$\Rightarrow x - 2y + 16 = 0$ ....(1)

Equation of normal

$y - 16 = -2(x - 16)$

$2x + y - 48 = 0$ ....(2)

Tangent and normal intersect the axis of parabola

$\therefore A(-16, 0)$, $B(24, 0)$

<img src="images/jeemain-2018-04-08-mat-q81/1.png" alt="circle through P(16, 16), A(-16, 0) and B(24, 0), with A and B on the x-axis; chords AP and PB are drawn, the centre C(4, 0) lies on the x-axis, and the angle theta between the dashed line PC and the chord PB at P is marked">

(slope of AP)(slope of PB)

$\Rightarrow \left(\frac{16 - 0}{16 + 16}\right)\left(\frac{16 - 0}{16 - 24}\right) = -1$

$\therefore$ AB is diameter of circle i.e. centre $C(4, 0)$

$m_{PC} = \frac{16 - 0}{16 - 4} = \frac{4}{3}$

$m_{PB} = \frac{16 - 0}{16 - 24} = -2$

$\tan\theta = \left|\frac{\frac{4}{3} - (-2)}{1 + \left(\frac{4}{3}\right)(-2)}\right| = 2$


---

## Q82 · Conic Sections · OK · PDF page 57

Tangents are drawn to the hyperbola $4x^2 - y^2 = 36$ at the points P and Q. If these tangents intersect at the point $T(0, 3)$ then the area (in sq. units) of $\triangle PTQ$ is :

- **(A)** $45\sqrt{5}$ ✅
- **(B)** $54\sqrt{3}$
- **(C)** $60\sqrt{3}$
- **(D)** $36\sqrt{5}$

**Answer:** A

**Solution:**

Hyperbola $\frac{x^2}{9} - \frac{y^2}{36} = 1$

PQ is a chord of contact w.r.t $T(0, 3)$

Eq. of PQ: $T = 0$

$\Rightarrow \frac{x(0)}{9} - \frac{y(3)}{36} = 1$

$y = -12$

$y = -12$ intersect the hyperbola at P & Q

<img src="images/jeemain-2018-04-08-mat-q82/1.png" alt="the two branches of a hyperbola with the x- and y-axes; tangents from T(0, 3) on the y-axis touch the left branch at P and the right branch at Q, both below the x-axis, and the chord PQ is drawn horizontally">

$\therefore P(-\sqrt{45}, -12)$, $Q(\sqrt{45}, -12)$

Area of $\triangle PTQ = \frac{1}{2}\begin{vmatrix} -\sqrt{45} & -12 & 1 \\ 0 & 3 & 1 \\ \sqrt{45} & -12 & 1 \end{vmatrix} = 45\sqrt{5}$


---

## Q83 · Three Dimensional Geometry · OK · PDF page 58

If $L_1$ is the line of intersection of the planes $2x - 2y + 3z - 2 = 0$, $x - y + z + 1 = 0$ and $L_2$ is the line of intersection of the planes $x + 2y - z - 3 = 0$, $3x - y + 2z - 1 = 0$, then the distance of the origin from the plane, containing the lines $L_1$ and $L_2$, is:

- **(A)** $\frac{1}{4\sqrt{2}}$
- **(B)** $\frac{1}{3\sqrt{2}}$ ✅
- **(C)** $\frac{1}{2\sqrt{2}}$
- **(D)** $\frac{1}{\sqrt{2}}$

**Answer:** B

**Solution:**

Eq. of line $L_1$ is

$\frac{x + 5}{1} = \frac{y - 0}{1} = \frac{z - 4}{0}$

Eq. of line $L_2$ is

$\frac{x - \frac{5}{7}}{3} = \frac{y - \frac{8}{7}}{-5} = \frac{z - 0}{-7}$

Eq. of plane contain line $L_1$ & $L_2$ given by

$-7(x + 5) + 7(y - 0) - 8(z - 4) = 0$

Where $(-7, 7, -8)$ are Dr's of normal of plane obtained by

$\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 0 \\ 3 & -5 & -7 \end{vmatrix}$

So eq. of plane is $-7x + 7y - 8z - 3 = 0$

Perpendicular distance from origin is $\frac{1}{3\sqrt{2}}$


---

## Q84 · Three Dimensional Geometry · OK · PDF page 58

The length of the projection of the line segment joining the points $(5, -1, 4)$ and $(4, -1, 3)$ on the plane, $x + y + z = 7$ is:

- **(A)** $\frac{2}{\sqrt{3}}$
- **(B)** $\frac{2}{3}$
- **(C)** $\frac{1}{3}$
- **(D)** $\sqrt{\frac{2}{3}}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2018-04-08-mat-q84/1.png" alt="the segment from (5, -1, 4) to (4, -1, 3) making angle theta with the vertical line through (5, -1, 4) normal to the plane drawn below it, with dashed perpendiculars from both end points down to the plane">

$1, 0, 1 \to$ dr's of line

$\cos\theta = \frac{1 + 0 + 1}{\sqrt{2}\sqrt{3}} = \sqrt{\frac{2}{3}}$

$AB = \sqrt{1 + 1} = \sqrt{2}$

Projection $= AB\sin\theta = \sqrt{2}\sqrt{1 - \frac{2}{3}}$

$= \sqrt{2}\sqrt{\frac{1}{3}} = \sqrt{\frac{2}{3}}$


---

## Q85 · Vector Algebra · OK · PDF page 59

Let $\vec{u}$ be a vector coplanar with the vectors $\vec{a} = 2\hat{i} + 3\hat{j} - \hat{k}$ and $\vec{b} = \hat{j} + \hat{k}$. If $\vec{u}$ is perpendicular to $\vec{a}$ and $\vec{u} \cdot \vec{b} = 24$, then $|\vec{u}|^2$ is equal to:

- **(A)** $336$ ✅
- **(B)** $315$
- **(C)** $256$
- **(D)** $84$

**Answer:** A

**Solution:**

Let $\vec{u} = a_1\hat{i} + b_1\hat{j} + c_1\hat{k}$

$\vec{u}$ is coplanar with vectors $\vec{a}$ & $\vec{b}$

$\therefore \begin{vmatrix} a_1 & b_1 & c_1 \\ 2 & 3 & -1 \\ 0 & 1 & 1 \end{vmatrix} = 0$

$\Rightarrow a_1(4) - b_1(2) + c_1(2) = 0$

$\Rightarrow 4a_1 - 2b_1 + 2c_1 = 0$ ....(1)

$\vec{u}$ is perpendicular to $\vec{a}$

$\therefore \vec{u} \cdot \vec{a} = 0$

$\Rightarrow 2a_1 + 3b_1 - c_1 = 0$ ....(2)

and $\vec{u} \cdot \vec{b} = 24$

$\Rightarrow b_1 + c_1 = 24$ ....(3)

Solving (1), (2) & (3) we get

$a_1 = -4$, $b_1 = 8$, $c_1 = 16$

$\vec{u} = -4\hat{i} + 8\hat{j} + 16\hat{k}$

$|\vec{u}|^2 = 16 + 64 + 256$

$|\vec{u}|^2 = 336$


---

## Q86 · Probability · OK · PDF page 60

A bag contains 4 red and 6 black balls. A ball is drawn at random from the bag, its colour is observed and this ball along with two additional balls of the same colour are returned to the bag. If now a ball is drawn at random from the bag, then the probability that this drawn ball is red, is :

- **(A)** $\frac{3}{10}$
- **(B)** $\frac{2}{5}$ ✅
- **(C)** $\frac{1}{5}$
- **(D)** $\frac{3}{4}$

**Answer:** B

**Solution:**

If Red ball is drawn & finally Black ball is drawn $= \frac{4}{10} \times \frac{6}{12} = \frac{24}{120}$

If Black ball is drawn & finally Red ball is drawn $= \frac{6}{10} \times \frac{4}{12} = \frac{24}{120}$

$P(A) = \frac{24}{120} + \frac{24}{120} = 2 \times \frac{24}{120} = \frac{2}{5}$


---

## Q87 · Statistics · OK · PDF page 60

If $\displaystyle\sum_{i=1}^{9} (x_i - 5) = 9$ and $\displaystyle\sum_{i=1}^{9} (x_i - 5)^2 = 45$, then the standard deviation of the 9 items $x_1, x_2, \ldots, x_9$ is :

- **(A)** $9$
- **(B)** $4$
- **(C)** $2$ ✅
- **(D)** $3$

**Answer:** C

**Solution:**

$Var(x) = \frac{1}{n}\sum d_i^2 - \left(\frac{1}{n}\sum d_i\right)^2$ where $d_i$ = deviation; $d_i = (x_i - A)$

$= \frac{1}{9}(45) - \left(\frac{1}{9} \times 9\right)^2$

$= 5 - 1$

$Var(x) = 4$

Stand. dev. $(\sigma) = 2$


---

## Q88 · Trigonometric Functions · OK · PDF page 61

If sum of all the solutions of the equation $8\cos x \cdot \left(\cos\left(\frac{\pi}{6} + x\right) \cdot \cos\left(\frac{\pi}{6} - x\right) - \frac{1}{2}\right) = 1$ in $[0, \pi]$ is $k\pi$, then $k$ is equal to :

- **(A)** $\frac{2}{3}$
- **(B)** $\frac{13}{9}$ ✅
- **(C)** $\frac{8}{9}$
- **(D)** $\frac{20}{9}$

**Answer:** B

**Solution:**

$8\cos x\left\{\cos\left(\frac{\pi}{6} + x\right) \cdot \cos\left(\frac{\pi}{6} - x\right) - \frac{1}{2}\right\} = 1$

$\Rightarrow 4\cos x\left\{2\cos\left(\frac{\pi}{6} + x\right)\cos\left(\frac{\pi}{6} - x\right) - 1\right\} = 1$

$\Rightarrow 4\cos x\left\{\cos 2x + \cos\frac{\pi}{3} - 1\right\} = 1$

$\Rightarrow 4\cos x\left\{\cos 2x - \frac{1}{2}\right\} = 1$

$\Rightarrow 4\cos x\left\{2\cos^2 x - 1 - \frac{1}{2}\right\} = 1$

$\Rightarrow 8\cos^3 x - 6\cos x = 1$

$\Rightarrow 2(4\cos^3 x - 3\cos x) = 1$

$\cos 3x = \frac{1}{2}$

$\cos 3x = \cos 60^\circ, \cos 300^\circ, \cos 420^\circ$

$x = 20^\circ, 100^\circ, 140^\circ$

$20^\circ + 100^\circ + 140^\circ = k\pi$.

$\Rightarrow 260^\circ = k(180^\circ)$

$\Rightarrow k = \frac{260^\circ}{180^\circ} = \frac{13}{9}$


---

## Q89 · Trigonometric Functions · OK · PDF page 61

PQR is a triangular park with $PQ = PR = 200\ m$. A T.V. tower stands at the mid-point of QR. If the angles of elevation of the top of the tower at P, Q and R are respectively $45^\circ$, $30^\circ$ and $30^\circ$, then the height of the tower (in m) is :

- **(A)** $100$ ✅
- **(B)** $50$
- **(C)** $100\sqrt{3}$
- **(D)** $50\sqrt{2}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2018-04-08-mat-q89/1.png" alt="isosceles triangle PQR with PQ = PR = 200 m; the perpendicular from P to the mid-point M of QR is drawn dashed and labelled h, with QM = x and MR = k marked">

<img src="images/jeemain-2018-04-08-mat-q89/2.png" alt="two right triangles: on the left PMT with the right angle at M, angle 45 degrees at P and the tower MT of height h; on the right QMT with the right angle at M, angle 30 degrees at Q, QM = x and the tower MT of height h drawn dashed from Q to T">

$\therefore PM = h$, $\tan 30^\circ = \frac{h}{x}$

$x = \sqrt{3}\,h$

Now In $\triangle POM$

$(200)^2 = h^2 + 3h^2$

$4h^2 = 4 \times (100)^2$

$h = 100$ meter


---

## Q90 · Sets · OK · PDF page 62

The Boolean expression $\sim (p \vee q) \vee (\sim p \wedge q)$ is equivalent to :

- **(A)** $\sim p$ ✅
- **(B)** $p$
- **(C)** $q$
- **(D)** $\sim q$

**Answer:** A

**Solution:**

By Truth Table

<table><tr><th>$p$</th><th>$q$</th><th>$p \vee q$</th><th>$\sim (p \vee q)$</th><th>$\sim p$</th><th>$\sim p \wedge q$</th><th>$\sim (p \vee q) \vee (\sim p \wedge q)$</th></tr><tr><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td></tr><tr><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td></tr><tr><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td></tr><tr><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td></tr></table>
