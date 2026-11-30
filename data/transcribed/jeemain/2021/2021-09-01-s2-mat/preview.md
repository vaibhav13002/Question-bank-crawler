# 1 Sep 2021 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-09-01-s2/resonance_Mathematics-v1.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 2

The range of the function $f(x) = \log_{\sqrt{5}}\left(3 + \cos\left(\frac{3\pi}{4} + x\right) + \cos\left(\frac{\pi}{4} + x\right) + \cos\left(\frac{\pi}{4} - x\right) - \cos\left(\frac{3\pi}{4} - x\right)\right)$ is

- **(A)** $\left[\frac{1}{\sqrt{5}}, \sqrt{5}\right]$
- **(B)** $(0, \sqrt{5})$
- **(C)** $[0, 2]$ ✅
- **(D)** $[-2, 2]$

**Answer:** C

**Solution:**

$f(x) = \log_{\sqrt{5}}\left(3 - \sqrt{2}\sin x + \sqrt{2}\cos x\right)$

$-2 \le \left(-\sqrt{2}\sin x + \sqrt{2}\cos x\right) \le 2$

$\Rightarrow 1 \le \left(3 - \sqrt{2}\sin x + \sqrt{2}\cos x\right) \le 5$

$\Rightarrow \log_{\sqrt{5}} 1 \le f(x) \le \log_{\sqrt{5}} 5$

$\Rightarrow 0 \le f(x) \le 2$


---

## Q2 · Application of Derivatives · OK · PDF page 2

The function $f(x) = x^3 - 6x^2 + ax + b$ is such that $f(2) = f(4) = 0$. Consider two statements.

$(S_1)$ : there exists $x_1, x_2 \in (2, 4)$, $x_1 \lt x_2$, such that $f'(x_1) = -1$ and $f'(x_2) = 0$.

$(S_2)$ : there exists $x_3, x_4 \in (2, 4)$, $x_3 \lt x_4$, such that $f$ is decreasing in $(2, x_4)$, increasing in $(x_4, 4)$ and $2f'(x_3) = \sqrt{3}f(x_4)$ then

- **(A)** $(S_1)$ is true and $(S_2)$ is false
- **(B)** both $(S_1)$ and $(S_2)$ are false
- **(C)** both $(S_1)$ and $(S_2)$ are true ✅
- **(D)** $(S_1)$ is false and $(S_2)$ is true

**Answer:** C

**Solution:**

$f(2) = 0 \Rightarrow 2a + b = 16$

$f(4) = 0 \Rightarrow 4a + b = 32$

$\Rightarrow a = 8,\ b = 0$

$f(x) = x^3 - 6x^2 + 8x = x(x - 2)(x - 4)$

<img src="images/jeemain-2021-09-01-s2-mat-q2/1.png" alt="Graph of y = f(x), a cubic crossing the x-axis at 0, 2 and 4, with a local maximum between 0 and 2 and a local minimum at x = 2 + 2/sqrt(3)">

$f'(x) = 3x^2 - 12x + 8$

$f'(x) = 0 \Rightarrow x = 2 \pm \frac{2}{\sqrt{3}}$

$\Rightarrow x_2 = 2 + \frac{2}{\sqrt{3}} \in (2, 4)$

Now $f'(x_1) = -1 \Rightarrow 3x_1^2 - 12x_1 + 9 = 0 \Rightarrow x_1 = 1, 3$ but $x_1 \in (2, 4) \Rightarrow x = 3$ ($S_1$ is true)

Also $f(x)$ is decreasing in $(2, x_4)$ and increasing in $(x_4, 4)$

$\Rightarrow f'(x_4) = 0$

$\Rightarrow x_4 = 2 + \frac{2}{\sqrt{3}}$ and $2f'(x_3) = \sqrt{3}f(x_4)$

So, $2(3x_3^2 - 12x_3 + 8) = \sqrt{3}\left(2 + \frac{2}{\sqrt{3}}\right)\left(\frac{2}{\sqrt{3}}\right)\left(\frac{2}{\sqrt{3}} - 2\right)$

$x_3 = \frac{8}{3}, \frac{4}{3}$ ($S_2$ is true)

But $2 \lt x_3 \lt x_4$ so $x_3 = \frac{8}{3}$


---

## Q3 · Three Dimensional Geometry · OK · PDF page 3

The distance of line $3y - 2z - 1 = 0 = 3x - z + 4$ from the point $(2, -1, 6)$ is :

- **(A)** $2\sqrt{5}$
- **(B)** $2\sqrt{6}$ ✅
- **(C)** $4\sqrt{2}$
- **(D)** $\sqrt{26}$

**Answer:** B

**Solution:**

Equation of the line

$\frac{3y - 1}{2} = \frac{z - 0}{1} = \frac{3x + 4}{1} \Rightarrow \frac{x + \frac{4}{3}}{\frac{1}{3}} = \frac{y - \frac{1}{3}}{\frac{2}{3}} = \frac{z - 0}{1}$

<img src="images/jeemain-2021-09-01-s2-mat-q3/1.png" alt="Line PL through P(-4/3, 1/3, 0) and the point (i/3 + 2j/3 + k) with the point Q(2, -1, 6) off the line, and R the foot of the perpendicular from Q to the line">

$PR = \left|\frac{\frac{1}{3}\left(2 + \frac{4}{3}\right) + \frac{2}{3}\left(-1 - \frac{1}{3}\right) + 1(6 - 0)}{\sqrt{\frac{1}{9} + \frac{4}{9} + 1}}\right|$

$PR = 4\sqrt{\frac{14}{9}}$

$QR^2 = PQ^2 - PR^2$

$= \frac{100}{9} + \frac{16}{9} + 36 - \frac{224}{9}$

$QR = \sqrt{24} = 2\sqrt{6}$


---

## Q4 · Permutations and Combinations · OK · PDF page 4

Let $P_1, P_2, \ldots, P_{15}$ be 15 points on a circle. The number of distinct triangles formed by points $P_i, P_j, P_k$ such that $i + j + k \ne 15$, is :

- **(A)** 455
- **(B)** 443 ✅
- **(C)** 12
- **(D)** 419

**Answer:** B

**Solution:**

$i + j + k = 15$

when $i = 1,\ j + k = 14 \Rightarrow (2, 12)\ (3, 11)\ (4, 10)\ (5, 9)\ (6, 8) = 5$

$i = 2,\ j + k = 13 \Rightarrow (3, 10) \ldots\ (6, 7) = 4$

$i = 3,\ j + k = 12 \Rightarrow (4, 8)\ (5, 7) = 2$

$i = 4,\ j + k = 11 \Rightarrow (5, 6) = 1$

$\Rightarrow 12$ ways

$\therefore$ The number of possible triangles using the vertices $P_i, P_j, P_k$ such that $i + j + k \ne 15$ is equal to ${}^{15}C_3 - 12 = 455 - 12 = 443$


---

## Q5 · Complex Numbers and Quadratic Equations · OK · PDF page 4

The number of pairs $(a, b)$ of real numbers, such that whenever $\alpha$ is a root of the equation $x^2 + ax + b = 0$, $\alpha^2 - 2$ is also a root of this equation, is

- **(A)** 4
- **(B)** 6 ✅
- **(C)** 8
- **(D)** 2

**Answer:** B

**Solution:**

Consider the equation $x^2 + ax + b$

It has two roots (not necessarily real $\alpha$ and $\beta$)

Either $\alpha = \beta$ or $\alpha \ne \beta$

Case-I If $\alpha = \beta$, So $\alpha = \alpha^2 - 2 \Rightarrow \alpha = -1, 2$

When $\alpha = -1$ then $(a, b) = (2, 1)$

$\alpha = 2$ then $(a, b) = (-4, 4)$

Case-II If $\alpha \ne \beta$ then

(1) $\alpha = \alpha^2 - 2$ and $\beta = \beta^2 - 2$

Here $(\alpha, \beta) = (2, -1)$ or $(-1, 2)$

Hence $(a, b) = (-(\alpha + \beta), \alpha\beta) = (-1, -2)$

(2) $\alpha = \beta^2 - 2$ and $\beta = \alpha^2 - 2$

then $\alpha - \beta = \beta^2 - \alpha^2 = (\beta - \alpha)(\beta + \alpha)$

Since $\alpha \ne \beta$, $\alpha + \beta + 1 = 0$

Also we get $\alpha + \beta = \beta^2 + \alpha^2 - 4$

$\alpha + \beta = (\beta + \alpha)^2 - 2\alpha\beta - 4$

Thus $-1 = 1 - 2\alpha\beta - 4$ which implies

$\alpha\beta = -1$ Therefore $(a, b) = (-(\alpha + \beta), \alpha\beta) = (1, -1)$

(3) $\alpha = \alpha^2 - 2 = \beta^2 - 2$ and $\alpha \ne \beta$

$\Rightarrow \alpha = -\beta$

Thus $\alpha = 2, \beta = -2$

Or $\alpha = -1, \beta = 1$

There $(a, b) = (0, -4)$ and $(0, -1)$

(4) $\beta = \alpha^2 - 2 = \beta^2 - 2$ and $\alpha \ne \beta$ not same as (3)

Therefore we get 6 pairs of (a, b)

Which are $(2, 1), (-4, 4), (-1, -2), (1, -1), (0, -4), (0, -1)$


---

## Q6 · Trigonometric Functions · OK · PDF page 5

If n is the number of solutions of the equation $2\cos x\left(4\sin\left(\frac{\pi}{4} + x\right)\sin\left(\frac{\pi}{4} - x\right) - 1\right) = 1$, $x \in [0, \pi]$ and S is the sum of all these solutions, then the ordered pair $(n, S)$ is :

- **(A)** $\left(3, \frac{13\pi}{9}\right)$ ✅
- **(B)** $\left(3, \frac{5\pi}{3}\right)$
- **(C)** $\left(2, \frac{8\pi}{9}\right)$
- **(D)** $\left(2, \frac{2\pi}{3}\right)$

**Answer:** A

**Solution:**

$2\cos x\left(4\sin\left(\frac{\pi}{4} + x\right)\sin\left(\frac{\pi}{4} - x\right) - 1\right) = 1$

$\Rightarrow 2\cos x\,(2\cos(2x) - 2\cos(\pi/2) - 1) = 1$

$\Rightarrow 2\cos x\,(4\cos^2 x - 3) = 1 \Rightarrow \cos 3x = \frac{1}{2}$

$\Rightarrow 3x = \frac{\pi}{3}, \frac{5\pi}{3}, \frac{7\pi}{3} \Rightarrow x = \frac{\pi}{9}, \frac{5\pi}{9}, \frac{7\pi}{9}$

No. of solutions $= n = 3$

Sum of solutions $= S = \frac{13\pi}{9}$


---

## Q7 · Application of Integrals · OK · PDF page 6

The area, enclosed by the curves $y = \sin x + \cos x$ and $y = |\cos x - \sin x|$ and the lines $x = 0$, $x = \frac{\pi}{2}$, is :

- **(A)** $2(\sqrt{2} + 1)$
- **(B)** $2\sqrt{2}(\sqrt{2} + 1)$
- **(C)** $2\sqrt{2}(\sqrt{2} - 1)$ ✅
- **(D)** $4(\sqrt{2} - 1)$

**Answer:** C

**Solution:**

$A = \int_0^{\pi/2}\left((\cos x + \sin x) - |\cos x - \sin x|\right)dx$

$A = \int_0^{\pi/4}\left((\cos x + \sin x) - (\cos x - \sin x)\right)dx + \int_{\pi/4}^{\pi/2}\left((\cos x + \sin x) - (\sin x - \cos x)\right)dx$

$A = 2\int_0^{\pi/4}\sin x\,dx + 2\int_{\pi/4}^{\pi/2}\cos x\,dx$

$= 2\left(-\frac{1}{\sqrt{2}} + 1\right) + 2\left(1 - \frac{1}{\sqrt{2}}\right) = 4 - 2\sqrt{2} = 2\sqrt{2}(\sqrt{2} - 1)$


---

## Q8 · Sets · OK · PDF page 6

Which of the following is equivalent to the Boolean expression $p \wedge \sim q$ ?

- **(A)** $\sim p \to \sim q$
- **(B)** $\sim(q \to p)$
- **(C)** $\sim(p \to \sim q)$
- **(D)** $\sim(p \to q)$ ✅

**Answer:** D

**Solution:**

$\sim(p \to q)$

$\equiv \sim(\sim p \vee q)$

$\equiv (p \wedge \sim q)$


---

## Q9 · Inverse Trigonometric Functions · OK · PDF page 6

$\cos^{-1}(\cos(-5)) + \sin^{-1}(\sin(6)) - \tan^{-1}(\tan(12))$ is equal to :

(The inverse trigonometric functions take the principal values)

- **(A)** $4\pi - 9$
- **(B)** $3\pi + 1$
- **(C)** $3\pi - 11$
- **(D)** $4\pi - 11$ ✅

**Answer:** D

**Solution:**

$\cos^{-1}(\cos(-5)) + \sin^{-1}(\sin 6) - \tan^{-1}(\tan(12))$

$= 2\pi - 5 + (-2\pi + 6) - (12 - 4\pi)$

$= 4\pi - 11$


---

## Q10 · Limits and Derivatives · OK · PDF page 7

Let $f : R \to R$ be a continuous function. Then $\displaystyle\lim_{x \to \pi/4}\frac{\frac{\pi}{4}\int_2^{\sec^2 x} f(x)\,dx}{x^2 - \frac{\pi^2}{16}}$ is equal to :

- **(A)** $2f(\sqrt{2})$
- **(B)** $4f(2)$
- **(C)** $f(2)$
- **(D)** $2f(2)$ ✅

**Answer:** D

**Solution:**

Using L-Hospital's rule, $\displaystyle\lim_{x \to \frac{\pi}{4}}\frac{\frac{\pi}{4}\cdot 2\cdot\sec x\cdot\sec x\tan x\cdot f(\sec^2 x) - 0}{2x}$

$= \frac{\frac{\pi}{4}\cdot 2(\sqrt{2})^2\cdot(1)\cdot f(2)}{2\cdot\frac{\pi}{4}} = 2f(2)$


---

## Q11 · Conic Sections · OK · PDF page 7

Consider the parabola with vertex $\left(\frac{1}{2}, \frac{3}{4}\right)$ and the directrix $y = \frac{1}{2}$. Let P be the point where the parabola meets the line $x = -\frac{1}{2}$. If the normal to the parabola at P intersects the parabola again at the point Q, then $(PQ)^2$ is equal to

- **(A)** $\frac{15}{2}$
- **(B)** $\frac{125}{16}$ ✅
- **(C)** $\frac{25}{2}$
- **(D)** $\frac{75}{8}$

**Answer:** B

**Solution:**

Equation of the parabola is $\left(x - \frac{1}{2}\right)^2 = \left(y - \frac{3}{4}\right)$

Point $P\left(\frac{-1}{2}, \frac{7}{4}\right)$

equation of normal at $P\left(\frac{-1}{2}, \frac{7}{4}\right)$ is $x = 2y - 4$

Point $Q(2, 3)$

$(PQ)^2 = \left(2 + \frac{1}{2}\right)^2 + \left(3 - \frac{7}{4}\right)^2$

$= \frac{25}{4} + \frac{25}{16} = \frac{125}{16}$


---

## Q12 · Sequences and Series · OK · PDF page 8

Let $S_n = 1\cdot(n - 1) + 2\cdot(n - 2) + 3\cdot(n - 3) + \ldots + (n - 1)\cdot 1$, $n \ge 4$.

The sum $\displaystyle\sum_{n=4}^{\infty}\left(\frac{2S_n}{n!} - \frac{1}{(n - 2)!}\right)$ is equal to :

- **(A)** $\frac{e}{3}$
- **(B)** $\frac{e}{6}$
- **(C)** $\frac{e - 2}{6}$
- **(D)** $\frac{e - 1}{3}$ ✅

**Answer:** D

**Solution:**

$S_n = \sum_{r=1}^{n-1} r(n - r) = \frac{n(n^2 - 1)}{6}$

$\frac{2S_n}{n!} = \frac{(n + 1)}{3(n - 2)!}$

$\Rightarrow \sum_{n=4}^{\infty}\left(\frac{2S_n}{n!} - \frac{1}{(n - 2)!}\right) = \sum_{n=4}^{\infty}\frac{(n - 2)}{3(n - 2)!} = \frac{1}{3}\sum_{n=4}^{\infty}\frac{1}{(n - 3)!}$

$= \frac{1}{3}\left(\frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \ldots\right) = \frac{e - 1}{3}$


---

## Q13 · Probability · OK · PDF page 8

Two square are chosen at random on a chessboard (see figure). The probability that they have a side in common is :

<img src="images/jeemain-2021-09-01-s2-mat-q13/1.png" alt="An 8 by 8 chessboard grid, labelled 64 squares">

- **(A)** $\frac{1}{18}$ ✅
- **(B)** $\frac{2}{7}$
- **(C)** $\frac{1}{7}$
- **(D)** $\frac{1}{9}$

**Answer:** A

**Solution:**

Total ways $= {}^{64}C_2 = 32 \times 63$

Fav. ways = a rectangle is chosen of size $2 \times 1$ or $1 \times 2 = 2(7 \times 8)$

Probability $= \frac{2 \times 7 \times 8}{32 \times 63} = \frac{1}{18}$


---

## Q14 · Matrices · OK · PDF page 9

Let $J_{n,m} = \int_0^{1/2}\frac{x^n}{x^m - 1}dx,\ \forall n \gt m$ and $n, m \in N$, consider a matrix $A = [a_{ij}]_{3 \times 3}$ where

$a_{ij} = \begin{cases} J_{6+i,3} - J_{i+3,3}, & i \le j \\ 0, & i \gt j \end{cases}$. Then $|\operatorname{adj} A^{-1}|$ is :

- **(A)** $(105)^2 \times 2^{38}$ ✅
- **(B)** $(15)^2 \times 2^{42}$
- **(C)** $(105)^2 \times 2^{36}$
- **(D)** $(15)^2 \times 2^{34}$

**Answer:** A

**Solution:**

$\because A = \begin{bmatrix} a_{11} & a_{12} & a_{13} \\ 0 & a_{22} & a_{23} \\ 0 & 0 & a_{33} \end{bmatrix} \Rightarrow |A| = a_{11}a_{22}a_{33}$

$\Rightarrow |A| = (J_{7,3} - J_{4,3})\cdot(J_{8,3} - J_{5,3})\cdot(J_{9,3} - J_{6,3})$

$= \int_0^{1/2}\left(\frac{x^7 - x^4}{x^3 - 1}\right)dx\cdot\int_0^{1/2}\left(\frac{x^8 - x^5}{x^3 - 1}\right)dx\cdot\int_0^{1/2}\left(\frac{x^9 - x^6}{x^3 - 1}\right)dx$

$= \int_0^{1/2}x^4\,dx\cdot\int_0^{1/2}x^5\,dx\cdot\int_0^{1/2}x^6\,dx$

$= \left.\frac{x^5}{5}\right|_0^{1/2}\left.\frac{x^6}{6}\right|_0^{1/2}\left.\frac{x^7}{7}\right|_0^{1/2} = \frac{1}{(210)\cdot(2)^{18}}$

Now $|\operatorname{adj}A^{-1}| = |A^{-1}|^2 = \frac{1}{|A|^2} = ((210)\cdot(2^{18}))^2 = (105)^2\cdot(2)^{38}$


---

## Q15 · Three Dimensional Geometry · OK · PDF page 9

Let the acute angle bisector of the two planes $x - 2y - 2z + 1 = 0$ and $2x - 3y - 6z + 1 = 0$ be the plane P. Then which of the following points lies on P ?

- **(A)** $\left(-2, 0, -\frac{1}{2}\right)$ ✅
- **(B)** $\left(3, 1, -\frac{1}{2}\right)$
- **(C)** $(4, 0, -2)$
- **(D)** $(0, 2, -4)$

**Answer:** A

**Solution:**

Angle bisectors

$\frac{x - 2y - 2z + 1}{\sqrt{1 + 4 + 4}} = \pm\frac{2x - 3y - 6z + 1}{\sqrt{4 + 9 + 36}}$

$\Rightarrow x - 5y + 4z + 4 = 0$ and $13x - 23y - 32z + 10 = 0$

Let $\theta$ be the angle between the planes $x - 5y + 4z + 4 = 0$ and $x - 2y - 2z + 1 = 0$, we have

$\cos\theta = \frac{1 + 10 - 8}{\sqrt{1 + 4 + 4}\cdot\sqrt{1 + 25 + 16}} = \frac{1}{\sqrt{42}} \Rightarrow \tan\theta = \sqrt{41} \gt 1$

$\Rightarrow \theta \gt 45^\circ$

Then acute angle bisector is plane $P : 13x - 23y - 32z + 10 = 0$

Point $\left(-2, 0, -\frac{1}{2}\right)$ lies on the plane P


---

## Q16 · Determinants · OK · PDF page 10

Consider the system of linear equations

$-x + y + 2z = 0$

$3x - ay + 5z = 1$

$2x - 2y - az = 7$

Let $S_1$ be the set of all $a \in R$ for which the system is inconsistent and $S_2$ be the set of all $a \in R$ for which the system has infinitely many solutions. If $n(S_1)$ and $n(S_2)$ denote the number of elements in $S_1$ and $S_2$ respectively, then

- **(A)** $n(S_1) = 2,\ n(S_2) = 2$
- **(B)** $n(S_1) = 2,\ n(S_2) = 0$ ✅
- **(C)** $n(S_1) = 0,\ n(S_2) = 2$
- **(D)** $n(S_1) = 1,\ n(S_2) = 0$

**Answer:** B

**Solution:**

For system inconsistent $D = \begin{vmatrix} -1 & 1 & 2 \\ 3 & -a & 5 \\ 2 & -2 & -a \end{vmatrix} = 0$

$\Rightarrow a^2 - 7a + 12 = 0 \Rightarrow a = 3, 4$

$D_x = \begin{vmatrix} 0 & 1 & 2 \\ 1 & -a & 5 \\ 7 & -2 & -a \end{vmatrix} = 15a + 31$

$D_x \ne 0$ for $a = 3, 4 \Rightarrow n(S_1) = 2$

Now for infinitely many solutions

$D = 0$ also $D_x = D_y = D_z = 0$ which is not possible value of any real of $a \Rightarrow n(S_2) = 0$


---

## Q17 · Integrals · OK · PDF page 10

The function $f(x)$, that satisfies the condition $f(x) = x + \int_0^{\pi/2}\sin x\cdot\cos y\,f(y)\,dy$, is

- **(A)** $x + \frac{\pi}{2}\sin x$
- **(B)** $x + (\pi + 2)\sin x$
- **(C)** $x + \frac{2}{3}(\pi - 2)\sin x$
- **(D)** $x + (\pi - 2)\sin x$ ✅

**Answer:** D

**Solution:**

$f(x) = x + \int_0^{\pi/2}\sin x\cdot\cos y\,f(y)\,dy$

$f(x) = x + k\sin x$, where $k = \int_0^{\pi/2}\cos y\cdot f(y)\,dy$ .....(1)

$\Rightarrow f(x) = x + \int_0^{\pi/2}\sin x\cos y\,(y + k\sin y)\,dy$

$f(x) = x + \sin x\int_0^{\pi/2}y\cos y\,dy + \frac{k}{2}\sin x\int_0^{\pi/2}\sin 2y\,dy$

$f(x) = x + \frac{(\pi - 2)\sin x}{2} + \frac{k\sin x}{2}$ ......(2)

from (1) & (2)

$k = \frac{\pi}{2} - 1 + \frac{k}{2} \Rightarrow k = \pi - 2$

So $f(x) = x + (\pi - 2)\sin x$


---

## Q18 · Sequences and Series · OK · PDF page 11

Let $a_1, a_2, \ldots, a_{21}$ be an AP such that $\displaystyle\sum_{n=1}^{20}\frac{1}{a_n a_{n+1}} = \frac{4}{9}$. If the sum of this AP is 189, then $a_6 a_{16}$ is equal to

- **(A)** 57
- **(B)** 48
- **(C)** 72 ✅
- **(D)** 36

**Answer:** C

**Solution:**

$\sum_{n=1}^{20}\frac{1}{a_n a_{n+1}} = \frac{4}{9}$ [let common difference of AP is $d = a_{n+1} - a_n$]

$= \frac{1}{d}\sum_{n=1}^{20}\left(\frac{1}{a_n} - \frac{1}{a_{n+1}}\right) \Rightarrow \frac{1}{d}\left[\left(\frac{1}{a_1} - \frac{1}{a_2}\right) + \left(\frac{1}{a_2} - \frac{1}{a_3}\right) + \ldots + \left(\frac{1}{a_{20}} - \frac{1}{a_{21}}\right)\right] = \frac{4}{9}$

$\Rightarrow \frac{1}{d}\left(\frac{1}{a_1} - \frac{1}{a_{21}}\right) = \frac{4}{9}$

$\Rightarrow \frac{1}{d}\left(\frac{a_{21} - a_1}{a_1 a_{21}}\right) = \frac{4}{9} \Rightarrow \frac{20d}{d(a_1 a_{21})} = \frac{4}{9} \Rightarrow a_1 a_{21} = 45$

$a_1(a_1 + 20d) = 45$ .........(1)

Now sum of first 21 terms $= \frac{21}{2}(2a_1 + 20d) = 189 \Rightarrow a_1 + 10d = 9$ ........(2)

by using equation (1) and (2) we get $a_1 = 3,\ d = \frac{3}{5}$ otherwise $a_1 = 15,\ d = -\frac{3}{5}$

So,

$a_6 a_{16} = (a_1 + 5d)(a_1 + 15d) = 72$


---

## Q19 · Differential Equations · OK · PDF page 12

If $y = y(x)$ is the solution curve of the differential equation $x^2\,dy + \left(y - \frac{1}{x}\right)dx = 0$; $x \gt 0$, and $y(1) = 1$, then $y\left(\frac{1}{2}\right)$ is equal to

- **(A)** $\frac{3}{2} - \frac{1}{\sqrt{e}}$
- **(B)** $3 + e$
- **(C)** $3 + \frac{1}{\sqrt{e}}$
- **(D)** $3 - e$ ✅

**Answer:** D

**Solution:**

$x^2\,dy + y\,dx = \frac{dx}{x}$

$\Rightarrow \frac{dy}{dx} + \frac{y}{x^2} = \frac{1}{x^3}$

I.F. $= e^{\int\frac{1}{x^2}dx} = e^{-\frac{1}{x}}$

$\Rightarrow y\cdot e^{-\frac{1}{x}} = \int e^{-\frac{1}{x}}\cdot\frac{1}{x^3}\,dx + C$

Let $\frac{-1}{x} = t \Rightarrow \frac{1}{x^2}dx = dt$

$\Rightarrow y\cdot e^{-\frac{1}{x}} = \int -te^t\,dt + C$

$= -[te^t - e^t] + C$

$\Rightarrow y\cdot e^{-\frac{1}{x}} = \frac{1}{x}e^{-\frac{1}{x}} + e^{-\frac{1}{x}} + C$

Put $x = 1$

$\Rightarrow (1)\cdot e^{-1} = \frac{e^{-1}}{1} + e^{-1} + C$

$\Rightarrow C = -e^{-1}$

Equation is $y\cdot e^{-\frac{1}{x}} = \frac{1}{x}e^{-\frac{1}{x}} + e^{-\frac{1}{x}} - e^{-1}$

$\Rightarrow y = \frac{1}{x} + 1 - \frac{e^{\frac{1}{x}}}{e}$

At $x = \frac{1}{2} \Rightarrow y\left(\frac{1}{2}\right) = 2 + 1 - \frac{e^2}{e} \Rightarrow y = 3 - e$


---

## Q20 · Conic Sections · OK · PDF page 13

Let $\theta$ be the acute angle between the tangents to the ellipse $\frac{x^2}{9} + \frac{y^2}{1} = 1$ and the circle $x^2 + y^2 = 3$ at their point of intersection in the first quadrant. Then $\tan\theta$ is equal to :

- **(A)** $\frac{5}{2\sqrt{3}}$
- **(B)** $\frac{4}{\sqrt{3}}$
- **(C)** $\frac{2}{\sqrt{3}}$ ✅
- **(D)** 2

**Answer:** C

**Solution:**

The point of intersection of the curves $\frac{x^2}{9} + \frac{y^2}{1} = 1$ and $x^2 + y^2 = 3$ in the first quadrant is $\left(\frac{3}{2}, \frac{\sqrt{3}}{2}\right)$

Now slope of tangent to the ellipse $\frac{x^2}{9} + \frac{y^2}{1} = 1$ at $\left(\frac{3}{2}, \frac{\sqrt{3}}{2}\right)$ is $m_1 = -\frac{1}{3\sqrt{3}}$

and slope of tangent to the circle $x^2 + y^2 = 3$ at $\left(\frac{3}{2}, \frac{\sqrt{3}}{2}\right)$ is $m_2 = -\sqrt{3}$

So, if acute angle between both curves is $\theta$ then $\tan\theta = \left|\frac{m_1 - m_2}{1 + m_1 m_2}\right| = \left|\frac{-\frac{1}{3\sqrt{3}} + \sqrt{3}}{1 + \left(-\frac{1}{3\sqrt{3}}\right)\left(-\sqrt{3}\right)}\right| = \left(\frac{2}{\sqrt{3}}\right)$


---

## Q21 · Complex Numbers and Quadratic Equations · OK · PDF page 13

Let $f(x)$ be a polynomial of degree 3 such that $f(k) = -\frac{2}{k}$ for $k = 2, 3, 4, 5$. Then the value of $52 - 10f(10)$ is equal to :


**Answer:** 26 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 21 here (printed 1) so that numbers stay unique.

**Solution:**

Let $kf(k) + 2 = a(k - 2)(k - 3)(k - 4)(k - 5)$ ....(i)

Put $k = 0$

$2 = a(-2)(-3)(-4)(-5)$

$a = \frac{1}{60}$

Put $a = \frac{1}{60}$ in (i), we get

$kf(k) + 2 = \frac{1}{60}(k - 2)(k - 3)(k - 4)(k - 5)$

Now, put $k = 10$

$10f(10) + 2 = \frac{1}{60} \times 8 \times 7 \times 6 \times 5$

$10f(10) = 26$

So, $52 - 10f(10) = 26$


---

## Q22 · Probability · OK · PDF page 14

Let X be a random variable with distribution :

<table><tr><th>$x$</th><td>$-2$</td><td>$-1$</td><td>$3$</td><td>$4$</td><td>$6$</td></tr><tr><th>$P(X = x)$</th><td>$\frac{1}{5}$</td><td>$a$</td><td>$\frac{1}{3}$</td><td>$\frac{1}{5}$</td><td>$b$</td></tr></table>

If the mean of x is 2.3 and variance of X is $\sigma^2$ then $100\sigma^2$ is equal to


**Answer:** 781 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 22 here (printed 2) so that numbers stay unique.

**Solution:**

Given mean is $\mu = \sum p_i x_i = 2.3$

$\Rightarrow \frac{-2}{5} - a + 1 + \frac{4}{5} + 6b = 2.3$

$\Rightarrow 6b - a = 0.9$ .....(1)

Also $\sum p_i = 1$

$\Rightarrow \frac{1}{5} + a + \frac{1}{3} + \frac{1}{5} + b = 1 \Rightarrow a + b = \frac{4}{15}$ .....(2)

Solving, we get $a = \frac{1}{10};\ b = \frac{1}{6}$

Variance is $\sigma^2 = \sum p_i x_i^2 - \mu^2$

$\Rightarrow \sigma^2 = \frac{1}{5}(4) + \frac{1}{10}(1) + \frac{1}{3}(9) + \frac{1}{5}(16) + \frac{1}{6}(36) - 5.29$

$\Rightarrow \sigma^2 = 7.81$

$\Rightarrow 100\sigma^2 = 781$


---

## Q23 · Binomial Theorem · OK · PDF page 14

If the sum of the coefficients in the expansion of $(x + y)^n$ is 4096, then the greatest coefficient in the expansion is :


**Answer:** 924 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 23 here (printed 3) so that numbers stay unique.

**Solution:**

Sum of coefficients of the expression $(x + y)^n$ is $2^n = 4096 = 2^{12} \Rightarrow n = 12$

now greatest binomial coefficient of the expression $(x + y)^n$ is ${}^nC_6 = {}^{12}C_6 = 924$


---

## Q24 · Permutations and Combinations · OK · PDF page 14

All the arrangements, with or without meaning, of the word FARMER are written excluding any word that has two R appearing together. The arrangements are listed serially in the alphabetic order as in the English dictionary. Then the serial number of the word FARMER in this list is :


**Answer:** 77 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 24 here (printed 4) so that numbers stay unique.

**Solution:**

Number of such words start with A $\to \frac{5!}{2!} - 4! = 36$

Number of such words start with E $\to \frac{5!}{2!} - 4! = 36$

Number of such words start with FAE $\to \frac{3!}{2!} - 2 = 1$

Number of such words start with FAM $\to \frac{3!}{2!} - 2 = 1$

Number of such words start with FARE $\to 2! = 2$

Number of such words start with FARMER $\to 1$

Total = 77


---

## Q25 · Continuity and Differentiability · OK · PDF page 15

Let $[t]$ denote the greatest integer $\le t$. The number of points where the function $f(x) = [x]\,|x^2 - 1| + \sin\left(\frac{\pi}{[x] + 3}\right) - [x + 1]$, $x \in (-2, 2)$ is not continuous is :


**Answer:** 2 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 25 here (printed 5) so that numbers stay unique.

**Solution:**

As $[\cdot]$ is discontinuous at integers so check at $x = -1, 0, 1$ only

at $x = -1$ we have LHL $= (-2)\cdot(0) + \sin(\pi) + 1 = 1$

RHL $= (-1)\cdot(0) + \sin\left(\frac{\pi}{2}\right) - 0 = 1$

$f(-1) = 1 \Rightarrow$ continuous

again at $x = 0$

LHL $= (-1)\cdot(1) + \sin\left(\frac{\pi}{2}\right) - 0 = 0$

RHL $= 0 + \sin\left(\frac{\pi}{3}\right) - 1 \ne$ LHL Hence discontinuous

at $x = 1$ we have

LHL $= 0 + \sin\left(\frac{\pi}{3}\right) - 1$

RHL $= 0 + \sin\left(\frac{\pi}{4}\right) - 2 \ne$ LHL Hence discontinuous

Hence discontinuous at exactly 2 points


---

## Q26 · Straight Lines · OK · PDF page 15

Let the points of intersections of the lines $x - y + 1 = 0$, $x - 2y + 3 = 0$ and $2x - 5y + 11 = 0$ are the mid points of the sides of a triangle ABC. Then the area of the triangle ABC is


**Answer:** 6 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 26 here (printed 6) so that numbers stay unique.

**Solution:**

If P, Q, R are mid points of sides of $\triangle ABC$ then

$4\cdot$Area$(\triangle PQR)$ = area$(\triangle ABC)$

Area of $(\triangle ABC) = \left|\frac{4}{2C_1C_2C_3}\begin{vmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{vmatrix}^2\right|$ where $C_1, C_2, C_3$ are co-factors of $c_1, c_2, c_3$

$\left|\frac{2}{(-1)(3)(-1)}\begin{vmatrix} 1 & -1 & 1 \\ 1 & -2 & 3 \\ 2 & -5 & 11 \end{vmatrix}^2\right| = 6$


---

## Q27 · Limits and Derivatives · OK · PDF page 16

Let $f(x) = x^6 + 2x^4 + x^3 + 2x + 3$, $x \in R$. Then the natural number n for which $\displaystyle\lim_{x \to 1}\frac{x^n f(1) - f(x)}{x - 1} = 44$ is


**Answer:** 7 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 27 here (printed 7) so that numbers stay unique.

**Solution:**

Given $\displaystyle\lim_{x \to 1}\frac{9x^n - x^6 - 2x^4 - x^3 - 2x - 3}{x - 1} = 44$

$\Rightarrow \displaystyle\lim_{x \to 1} 9\left(\frac{x^n - 1}{x - 1}\right) - \left(\frac{x^6 - 1}{x - 1}\right) - 2\left(\frac{x^4 - 1}{x - 1}\right) - \left(\frac{x^3 - 1}{x - 1}\right) - 2\left(\frac{x - 1}{x - 1}\right) = 44$

$\Rightarrow 9n - 6 - 8 - 3 - 2 = 44$

$\Rightarrow n = 7$


---

## Q28 · Straight Lines · OK · PDF page 16

A man starts walking from the point $P(-3, 4)$, touches the x-axis at R, and then turns to reach at the point $Q(0, 2)$. The man is walking at a constant speed. If the man reaches the point Q in the minimum time, then $50((PR)^2 + (RQ)^2)$ is equal to :


**Answer:** 1250 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 28 here (printed 8) so that numbers stay unique.

**Solution:**

<img src="images/jeemain-2021-09-01-s2-mat-q28/1.png" alt="Path from P(-3, 4) down to a point R on the x-axis and then up to Q(0, 2)">

For minimum value of $PR + RQ$

R lies on $PQ'$ (where $Q'$ is image of Q in x-axis)

$\Rightarrow$ Equation of $PQ'$ is $2x + y + 2 = 0 \Rightarrow R(-1, 0) \Rightarrow 50((PR)^2 + (RQ)^2) = 50(20 + 5) = 1250$


---

## Q29 · Vector Algebra · OK · PDF page 17

Let $\vec{a} = 2\hat{i} - \hat{j} + 2\hat{k}$ and $\vec{b} = \hat{i} + 2\hat{j} - \hat{k}$. Let a vector $\vec{v}$ be in the plane containing $\vec{a}$ and $\vec{b}$. If $\vec{v}$ is perpendicular to the vector $3\hat{i} + 2\hat{j} - \hat{k}$ and its projection on $\vec{a}$ is 19 units, then $|2\vec{v}|^2$ is equal to :


**Answer:** 1494 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 29 here (printed 9) so that numbers stay unique.

**Solution:**

$\vec{v} = \lambda\vec{a} + \mu\vec{b}$

$\vec{v} = (2\lambda + \mu)\hat{i} + (2\mu - \lambda)\hat{j} + (2\lambda - \mu)\hat{k}$

given $\vec{v}\cdot(3\hat{i} + 2\hat{j} - \hat{k}) = 0$

$\Rightarrow \lambda = -4\mu$ .......(1)

and also $\vec{v}\cdot\hat{a} = 19 \Rightarrow 9\lambda - 2\mu = 57$ ......(2)

solving (1) and (2) we get

$\lambda = 6,\ \mu = -\frac{3}{2}$

$\Rightarrow 2\vec{v} = 21\hat{i} - 18\hat{j} + 27\hat{k}$

$\Rightarrow |2\vec{v}|^2 = 441 + 324 + 729$

$= 1494$


---

## Q30 · Complex Numbers and Quadratic Equations · OK · PDF page 17

If for the complex number z satisfying $|z - 2 - 2i| \le 1$, the maximum value of $|3iz + 6|$ is attained at $a + ib$, then $a + b$ is equal to :


**Answer:** 5 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 30 here (printed 10) so that numbers stay unique.

**Solution:**

$|3iz + 6| = 3|z - 2i|$ is maximum at $z = 3 + 2i$

<img src="images/jeemain-2021-09-01-s2-mat-q30/1.png" alt="Argand diagram of the circle with centre (2, 2) and radius 1, with the points (0, 2) and (3, 2) marked and 1, 2, 3 marked on the x-axis">

$\Rightarrow a + b = 5$
