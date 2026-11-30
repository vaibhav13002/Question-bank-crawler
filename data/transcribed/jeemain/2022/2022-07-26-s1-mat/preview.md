# 26 Jul 2022 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-07-26-s1/resonance_Mathematics.pdf`


---

## Q1 · Continuity and Differentiability · OK · PDF page 2

Let $f : \mathbb{R} \to \mathbb{R}$ be a continuous function such that $f(3x) - f(x) = x$. If $f(8) = 7$, then $f(14)$ is equal to :

- **(A)** 4
- **(B)** 10 ✅
- **(C)** 11
- **(D)** 16

**Answer:** B

**Solution:**

$\frac{f(3x) - f(x)}{3x - x} = \frac{1}{2}$

By LMVT

$\Rightarrow f'(x) = \frac{1}{2} \Rightarrow f(x) = \frac{x}{2} + C$

$f(8) = 4 + 5 = 7 \Rightarrow C = 3$

$f(14) = 7 + 3 = 10$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

Let O be the origin and A be the point $z_1 = 1 + 2i$. If B is the point $z_2$, $\mathrm{Re}(z_2) \lt 0$, such that OAB is a right angled isosceles triangle with OB as hypotenuse, then which of the following is <b>NOT</b> true ?

- **(A)** $\arg z_2 = \pi - \tan^{-1} 3$
- **(B)** $\arg(z_1 - 2z_2) = -\tan^{-1}\frac{4}{3}$
- **(C)** $|z_2| = \sqrt{10}$
- **(D)** $|2z_1 - z_2| = 5$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q3 · Determinants · OK · PDF page 2

If the system of linear equations.

$8x + y + 4z = -2$

$x + y + z = 0$

$\lambda x - 3y = \mu$

has infinitely many solutions, then the distance of the point $\left(\lambda, \mu, -\frac{1}{2}\right)$ from the plane $8x + y + 4z + 2 = 0$ is :

- **(A)** $3\sqrt{5}$
- **(B)** 4
- **(C)** $\frac{26}{9}$
- **(D)** $\frac{10}{3}$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q4 · Matrices · OK · PDF page 3

Let A be a $2 \times 2$ matrix with $\det(A) = -1$ and $\det((A + I)(\mathrm{Adj}(A) + I)) = 4$. Then the sum of the diagonal elements of A can be :

- **(A)** -1
- **(B)** 2 ✅
- **(C)** 1
- **(D)** $-\sqrt{2}$

**Answer:** B

**Solution:**

$|(A + I)(\mathrm{adj}A + I)| = |A\,\mathrm{adj}A + A + \mathrm{adj}A + I|$

$\Rightarrow ||A|\cdot I + A + \mathrm{adj}A + I|$

$= |-I + A + \mathrm{adj}A + I| = |A + \mathrm{adj}A|$

Let $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, $|A| = ad - bc = -1$

$A + \mathrm{adj}A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} + \begin{bmatrix} d & -b \\ -c & a \end{bmatrix} = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix} = (a + d)I$

$|A + \mathrm{adj}A| = |(a + d)I| = (a + d)^2\,|I| = (a + d)^2$

$\Rightarrow (a + d)^2 = 4 \Rightarrow a + d = \pm 2$


---

## Q5 · Application of Integrals · OK · PDF page 3

The odd natural number a, such that the area of the region bounded by $y = 1$, $y = 3$, $x = 0$, $x = y^a$ is $\frac{364}{3}$, is equal to :

- **(A)** 3
- **(B)** 5 ✅
- **(C)** 7
- **(D)** 9

**Answer:** B

**Solution:**

$\text{Area} = \int_1^3 y^a\,dy$

<img src="images/jeemain-2022-07-26-s1-mat-q5/1.png" alt="Graph of the curve x = y^a for odd a, passing through the origin and the points at y = 1 and y = 3 on the y-axis, with horizontal lines drawn at y = 1 and y = 3 and the x-axis marked at 1 and 3a">

$= \left(\frac{y^{a+1}}{a + 1}\right)_1^3 = \frac{364}{3}$

$= \frac{3^{a+1} - 1}{a + 1} = \frac{364}{3}$

$= a = 5$


---

## Q6 · Sequences and Series · OK · PDF page 4

Consider two G.Ps. $2, 2^2, 2^3, \dots$ and $4, 4^2, 4^3, \dots$ of 60 and n terms respectively. If the geometric mean of all the $60 + n$ terms is $(2)^{\frac{225}{8}}$, then $\sum_{k=1}^{n} k(n - k)$ is equal to :

- **(A)** 560
- **(B)** 1540
- **(C)** 1330 ✅
- **(D)** 2600

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q7 · Continuity and Differentiability · OK · PDF page 4

If the function $f(x) = \begin{cases} \dfrac{\log_e(1 - x + x^2) + \log_e(1 + x + x^2)}{\sec x - \cos x}, & x \in \left(\dfrac{-\pi}{2}, \dfrac{\pi}{2}\right) - \{0\} \\ k, & x = 0 \end{cases}$ is continuous at $x = 0$, then k is equal to :

- **(A)** 1 ✅
- **(B)** -1
- **(C)** e
- **(D)** 0

**Answer:** A

**Solution:**

$f(0) = \lim_{x \to 0} \frac{\ell n(1 - x + x^2) + \ell n(1 + x + x^2)}{\sec x - \cos x} \Rightarrow k = \lim_{x \to 0} \frac{\ell n(1 + x^2 + x^4)}{\sin^2 x} \times \cos x$

$\Rightarrow k = \lim_{x \to 0} \frac{\ell n(1 + x^2 + x^4)}{x^2 + x^4} \times \frac{(x^2 + x^4)}{\sin^2 x} \times \cos x$

$\Rightarrow k = 1$


---

## Q8 · Continuity and Differentiability · OK · PDF page 4

If $f(x) = \begin{cases} x + a, & x \le 0 \\ |x - 4|, & x \gt 0 \end{cases}$ and $g(x) = \begin{cases} x + 1, & x \lt 0 \\ (x - 4)^2 + b, & x \ge 0 \end{cases}$ are continuous on R, then $(g \circ f)(2) + (f \circ g)(-2)$ is equal to :

- **(A)** -10
- **(B)** 10
- **(C)** 8
- **(D)** -8 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q9 · Application of Derivatives · OK · PDF page 4

Let $f(x) = \begin{cases} x^3 - x^2 + 10x - 7, & x \le 1 \\ -2x + \log_2(b^2 - 4), & x \gt 1 \end{cases}$. Then the set of all values of b, for which $f(x)$ has maximum value at $x = 1$, is :

- **(A)** $(-6, -2)$
- **(B)** $(2, 6)$
- **(C)** $[-6, -2) \cup (2, 6]$ ✅
- **(D)** $[-\sqrt{6}, -2) \cup (2, \sqrt{6}]$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q10 · Integrals · OK · PDF page 5

If $a = \lim_{n \to \infty} \sum_{k=1}^{n} \frac{2n}{n^2 + k^2}$ and $f(x) = \sqrt{\frac{1 - \cos x}{1 + \cos x}}$, $x \in (0, 1)$, then :

- **(A)** $2\sqrt{2}\,f\left(\frac{a}{2}\right) = f'\left(\frac{a}{2}\right)$
- **(B)** $f\left(\frac{a}{2}\right) f'\left(\frac{a}{2}\right) = \sqrt{2}$
- **(C)** $\sqrt{2}\,f\left(\frac{a}{2}\right) = f'\left(\frac{a}{2}\right)$ ✅
- **(D)** $f\left(\frac{a}{2}\right) = \sqrt{2}\,f'\left(\frac{a}{2}\right)$

**Answer:** C

**Solution:**

$a = \lim_{n \to \infty} \frac{1}{n}\sum_{r=1}^{n} \frac{2}{\frac{r^2}{n^2} + 1}$

$= \int_0^1 \frac{2}{1 + x^2}\,dx$

$a = 2\left[\tan^{-1}(x)\right]_0^1$

$\Rightarrow a = \frac{\pi}{2}$

now after doing rationalisation we get $F(x) = \mathrm{cosec}\,x - \cot x$

$F'(x) = -\mathrm{cosec}\,x \cot x + \mathrm{cosec}^2 x$

$F'(x) = -\mathrm{cosec}\,x \cdot \cot x + \mathrm{cosec}^2 x$

$F'(x) = \mathrm{cosec}\,x\,(\mathrm{cosec}\,x - \cot x)$

$F'(x) = \mathrm{cosec}\,x \cdot F(x)$


---

## Q11 · Differential Equations · OK · PDF page 5

If $\frac{dy}{dx} + 2y\tan x = \sin x$, $0 \lt x \lt \frac{\pi}{2}$ and $y\left(\frac{\pi}{3}\right) = 0$, then the maximum value of $y(x)$ is :

- **(A)** $\frac{1}{8}$ ✅
- **(B)** $\frac{3}{4}$
- **(C)** $\frac{1}{4}$
- **(D)** $\frac{3}{8}$

**Answer:** A

**Solution:**

$\text{I.F.} = e^{\int 2\tan x\,dx} = \sec^2 x$

$\Rightarrow y(\sec^2 x) = \int \frac{\sin x}{\cos^2 x}\,dx + C$  Let $\cos x = t$

$\Rightarrow \frac{y}{\cos^2 x} = -\int \frac{1}{t^2}\,dt + C$

$\Rightarrow \frac{y}{\cos^2 x} = \frac{1}{\cos x} + C$

$\Rightarrow y(x) = \cos x + C\cos^2 x$

$\because y\left(\frac{\pi}{3}\right) = 0$

$\Rightarrow 0 = \frac{1}{2} + \frac{C}{4} \Rightarrow C = -2$

$\Rightarrow y(x) = \cos x - 2\cos^2 x$

$\Rightarrow y(x) = -2\left(\cos^2 x - \frac{1}{2}\cos x + \frac{1}{16} - \frac{1}{16}\right)$

$\Rightarrow y(x) = \frac{1}{8} - 2\left(\cos x - \frac{1}{4}\right)^2$

$\Rightarrow y_{\max} = \frac{1}{8}$ at $\cos x = \frac{1}{4}$


---

## Q12 · Conic Sections · OK · PDF page 5

A point P moves so that the sum of squares of its distances from the points $(1, 2)$ and $(-2, 1)$ is 14. Let $f(x, y) = 0$ be the locus of P, which intersects the x-axis at the points A, B and the y-axis at the points C, D. Then the area of the quadrilateral ACBD is equal to :

- **(A)** $\frac{9}{2}$
- **(B)** $\frac{3\sqrt{17}}{2}$ ✅
- **(C)** $\frac{3\sqrt{17}}{4}$
- **(D)** 9

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q13 · Conic Sections · OK · PDF page 6

Let the tangent drawn to the parabola $y^2 = 24x$ at the point $(\alpha, \beta)$ is perpendicular to the line $2x + 2y = 5$. Then the normal to the hyperbola $\frac{x^2}{\alpha^2} - \frac{y^2}{\beta^2} = 1$ at the point $(\alpha + 4, \beta + 4)$ does <b>NOT</b> pass through the point :

- **(A)** $(25, 10)$
- **(B)** $(20, 12)$
- **(C)** $(30, 8)$
- **(D)** $(15, 13)$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q14 · Three Dimensional Geometry · OK · PDF page 6

The length of the perpendicular from the point $(1, -2, 5)$ on the line passing through $(1, 2, 4)$ and parallel to the line $x + y - z = 0 = x - 2y + 3z - 5$ is :

- **(A)** $\sqrt{\frac{21}{2}}$ ✅
- **(B)** $\sqrt{\frac{9}{2}}$
- **(C)** $\sqrt{\frac{73}{2}}$
- **(D)** 1

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q15 · Vector Algebra · OK · PDF page 6

Let $\vec{a} = \alpha\hat{i} + \hat{j} - \hat{k}$ and $\vec{b} = 2\hat{i} + \hat{j} - \alpha\hat{k}$, $\alpha \gt 0$. If the projection of $\vec{a} \times \vec{b}$ on the vector $-\hat{i} + 2\hat{j} - 2\hat{k}$ is 30, then $\alpha$ is equal to :

- **(A)** $\frac{15}{2}$
- **(B)** 8
- **(C)** $\frac{13}{2}$
- **(D)** 7 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q16 · Probability · OK · PDF page 7

The mean and variance of a binomial distribution are $\alpha$ and $\frac{\alpha}{3}$ respectively. If $P(X = 1) = \frac{4}{243}$, then $P(X = 4 \text{ or } 5)$ is equal to :

- **(A)** $\frac{5}{9}$
- **(B)** $\frac{64}{81}$
- **(C)** $\frac{16}{27}$ ✅
- **(D)** $\frac{145}{243}$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q17 · Probability · OK · PDF page 7

Let $E_1, E_2, E_3$ be three mutually exclusive events such that $P(E_1) = \frac{2 + 3p}{6}$, $P(E_2) = \frac{2 - p}{8}$ and $P(E_3) = \frac{1 - p}{2}$. If the maximum and minimum values of p are $p_1$ and $p_2$, then $(p_1 + p_2)$ is equal to :

- **(A)** $\frac{2}{3}$
- **(B)** $\frac{5}{3}$ ✅
- **(C)** $\frac{5}{4}$
- **(D)** 1

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q18 · Trigonometric Functions · OK · PDF page 7

Let $S = \{\theta \in [0, 2\pi] : 8^{2\sin^2\theta} + 8^{2\cos^2\theta} = 16\}$. Then $n(S) + \sum_{\theta \in S}\left(\sec\left(\frac{\pi}{4} + 2\theta\right)\mathrm{cosec}\left(\frac{\pi}{4} + 2\theta\right)\right)$ is equal to :

- **(A)** 0
- **(B)** -2
- **(C)** -4 ✅
- **(D)** 12

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q19 · Inverse Trigonometric Functions · OK · PDF page 8

$\tan\left(2\tan^{-1}\frac{1}{5} + \sec^{-1}\frac{\sqrt{5}}{2} + 2\tan^{-1}\frac{1}{8}\right)$ is equal to :

- **(A)** 1
- **(B)** 2 ✅
- **(C)** $\frac{1}{4}$
- **(D)** $\frac{5}{4}$

**Answer:** B

**Solution:**

$\tan\left(2\tan^{-1}\left(\frac{\frac{1}{5} + \frac{1}{8}}{1 - \frac{1}{40}}\right) + \sec^{-1}\left(\frac{\sqrt{5}}{2}\right)\right)$

$= \tan\left(2\tan^{-1}\left(\frac{1}{3}\right) + \tan^{-1}\left(\frac{1}{2}\right)\right)$

$= \tan\left(\tan^{-1}\left(\frac{3}{4}\right) + \tan^{-1}\left(\frac{1}{2}\right)\right)$

$= \tan\left(\tan^{-1}\left(\frac{\frac{3}{4} + \frac{1}{2}}{1 - \frac{3}{8}}\right)\right) = 2$


---

## Q20 · Sets · OK · PDF page 8

The statement $(\sim(p \Leftrightarrow \sim q)) \wedge q$ is :

- **(A)** a tautology
- **(B)** a contradiction
- **(C)** equivalent to $(p \Rightarrow q) \wedge q$
- **(D)** equivalent to $(p \Rightarrow q) \wedge p$ ✅

**Answer:** D

**Solution:**

$\sim(p \Leftrightarrow \sim q) \wedge q$

$= (p \Leftrightarrow q) \wedge q$

<table><tr><th>p</th><th>q</th><th>$p \leftrightarrow q$</th><th>$(p \leftrightarrow q) \wedge q$</th><th>$p \to q$</th><th>$(p \to q) \wedge q$</th><th>$(p \to q) \wedge p$</th></tr><tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr><tr><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td><td>F</td><td>F</td></tr><tr><td>F</td><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td></tr><tr><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td></tr></table>


---

## Q21 · Complex Numbers and Quadratic Equations · OK · PDF page 10

If for some $p, q, r \in \mathbb{R}$, not all have same sign, one of the roots of the equation $(p^2 + q^2)x^2 - 2q(p + r)x + q^2 + r^2 = 0$ is also a root of the equation $x^2 + 2x - 8 = 0$, then $\frac{q^2 + r^2}{p^2}$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 272 (± 0)

**Solution:**

*No solution in the source.*


---

## Q22 · Permutations and Combinations · OK · PDF page 10

The number of 5-digit natural numbers, such that the product of their digits is 36, is \_\_\_\_\_\_\_\_.


**Answer:** 180 (± 0)

**Solution:**

$abcde = 36$, $a, b, c, d, e \gt 0$

C-I $a, b, c, d, e \in \{1, 2, 2, 3, 3\}$

Total ways $= \frac{5!}{2!\,2!} = 30$

C-II $a, b, c, d, e \in \{1, 1, 4, 3, 3\}$

Total ways $= \frac{5!}{2!\,2!} = 30$

C-III $a, b, c, d, e \in \{1, 1, 6, 2, 3\}$

Number of ways $= \frac{5!}{2!} = 60$

C-IV $a, b, c, d, e \in \{1, 1, 2, 2, 9\}$

Total ways $= \frac{5!}{2!\,2!} = 30$

C-V $a, b, c, d, e \in \{1, 1, 1, 9, 4\}$

Total ways $= \frac{5!}{3!} = 20$

C-VI $a, b, c, d, e \in \{1, 1, 1, 6, 6\}$

Total ways $= \frac{5!}{3!\,2!} = 10$

Total number of integers $= 30 + 30 + 60 + 30 + 20 + 10 = 180$


---

## Q23 · Sequences and Series · OK · PDF page 10

The series of positive multiples of 3 is divided into sets : $\{3\}, \{6, 9, 12\}, \{15, 18, 21, 24, 27\}, \dots$ Then the sum of the elements in the $11^{th}$ set is equal to \_\_\_\_\_\_\_\_.


**Answer:** 6993 (± 0)

> ⚠️ Both keys are printed as 6963, but the working and a direct check give 6993: the first 10 sets hold 1 + 3 + ... + 19 = 100 terms, so the 11th set runs from 3 × 101 = 303 to 3 × 121 = 363 with 21 terms, sum 21 × 333 = 6993.

**Solution:**

Number of elements in $a_{11} = 1 + (11 - 1)2 = 21$

First term of $a_{11} = 303$

Sum of all elements of $a_{11} = \frac{21}{2}\left[2 \times 303 + (21 - 1)3\right] = 21 \times 303 + 21 \times 30$

$= 21 \times 333 = 6993$


---

## Q24 · Complex Numbers and Quadratic Equations · OK · PDF page 11

The number of distinct real roots of the equation $x^5(x^3 - x^2 - x + 1) + x(3x^3 - 4x^2 - 2x + 4) - 1 = 0$ is \_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

*No solution in the source.*


---

## Q25 · Binomial Theorem · OK · PDF page 11

If the coefficients of $x$ and $x^2$ in the expansion of $(1 + x)^p (1 - x)^q$, $p, q \le 15$, are $-3$ and $-5$ respectively, then the coefficient of $x^3$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 23 (± 0)

**Solution:**

*No solution in the source.*


---

## Q26 · Integrals · OK · PDF page 11

If $n(2n + 1)\int_0^1 (1 - x^n)^{2n}\,dx = 1177\int_0^1 (1 - x^n)^{2n+1}\,dx$, then $n \in \mathbb{N}$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 24 (± 0)

**Solution:**

*No solution in the source.*


---

## Q27 · Differential Equations · OK · PDF page 11

Let a curve $y = y(x)$ pass through the point $(3, 3)$ and the area of the region under this curve, above the x-axis and between the abscissae 3 and $x\ (\gt 3)$ be $\left(\frac{y}{x}\right)^3$. If this curve also passes through the point $(\alpha, 6\sqrt{10})$ in the first quadrant, then $\alpha$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

*No solution in the source.*


---

## Q28 · Straight Lines · OK · PDF page 11

The equations of the sides AB, BC and CA of a triangle ABC are $2x + y = 0$, $x + py = 15a$ and $x - y = 3$ respectively. If its orthocentre is $(2, a)$, $-\frac{1}{2} \lt a \lt 2$, then p is equal to \_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

*No solution in the source.*


---

## Q29 · Application of Derivatives · OK · PDF page 11

Let the function $f(x) = 2x^2 - \log_e x$, $x \gt 0$, be decreasing in $(0, a)$ and increasing in $(a, 4)$. A tangent to the parabola $y^2 = 4ax$ at a point P on it passes through the point $(8a, 8a - 1)$ but does not pass through the point $\left(-\frac{1}{a}, 0\right)$. If the equation of the normal at P is $\frac{x}{\alpha} + \frac{y}{\beta} = 1$, then $\alpha + \beta$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 45 (± 0)

**Solution:**

*No solution in the source.*


---

## Q30 · Three Dimensional Geometry · OK · PDF page 12

Let Q and R be two points on the line $\frac{x + 1}{2} = \frac{y + 2}{3} = \frac{z - 1}{2}$ at a distance $\sqrt{26}$ from the point $P(4, 2, 7)$. Then the square of the area of the triangle PQR is \_\_\_\_\_\_\_\_.


**Answer:** 153 (± 0)

**Solution:**

*No solution in the source.*
