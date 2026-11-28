# 24 Jan 2025 Shift 1 · Maths

25 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-01-24-s1/resonance_Mathematics.pdf`


---

## Q1 · Complex Numbers and Quadratic Equations · OK · PDF page 2

The product of all the rational roots of the equation $(x^2 - 9x + 11)^2 - (x - 4)(x - 5) = 3$, is equal to

- **(A)** 14 ✅
- **(B)** 21
- **(C)** 28
- **(D)** 7

**Answer:** A

**Solution:**

$(x^2 - 9x + 11)^2 - (x^2 - 9x + 23) = 0$

Let $x^2 - 9x + 11 = t$.

$t^2 - (t + 12) = 0 \Rightarrow (t - 4)(t + 3) = 0$

$t = 4$

$x^2 - 9x + 11 = 4$

$x^2 - 9x + 7 = 0$

$D = 81 - 28 = 53$

D is not a perfect square $\Rightarrow$ Irrational value of x.

$t = -3$

$x^2 - 9x + 11 = -3$

$x^2 - 9x + 14 = 0$

$(x - 7)(x - 2) = 0$

Product of roots $= 7 \times 2 = 14$.


---

## Q2 · Three Dimensional Geometry · OK · PDF page 2

Let the line passing through the points $(-1, 2, 1)$ and parallel to the line $\frac{x-1}{2} = \frac{y+1}{3} = \frac{z}{4}$ intersect the line $\frac{x+2}{3} = \frac{y-3}{2} = \frac{z-4}{1}$ at the point P. Then the distance of P from the point Q$(4, -5, 1)$ is

- **(A)** 5
- **(B)** $5\sqrt{5}$ ✅
- **(C)** $5\sqrt{6}$
- **(D)** 10

**Answer:** B

**Solution:**

Line is $\frac{x+1}{2} = \frac{y-2}{3} = \frac{z-1}{4} = \lambda$

any point on line is $(-1 + 2\lambda, 2 + 3\lambda, 1 + 4\lambda)$

any point on $\frac{x+2}{3} = \frac{y-3}{2} = \frac{z-4}{1} = \mu$ is $(-2 + 3\mu, 3 + 2\mu, 4 + \mu)$

at pt. of intersection we have

$-1 + 2\lambda = -2 + 3\mu$, $2 + 3\lambda = 3 + 2\mu$

$2\lambda - 3\mu + 1 = 0$

$3\lambda - 2\mu - 1 = 0$

$\Rightarrow 5\lambda - 5\mu = 0 \Rightarrow \lambda = \mu = 1$

$\therefore$ point of intersection is P$(1, 5, 5)$ Q$(4, -5, 1)$

$PQ = \sqrt{(4-1)^2 + (-5-5)^2 + (1-5)^2} = \sqrt{9 + 100 + 16} = \sqrt{125} = 5\sqrt{5}$


---

## Q3 · Application of Integrals · OK · PDF page 2

The area of region $\left\lbrace (x, y) : x^2 + 4x + 2 \le y \le |x + 2| \right\rbrace$ is equal to

- **(A)** 5
- **(B)** 7
- **(C)** $\frac{20}{3}$ ✅
- **(D)** $\frac{24}{5}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-01-24-s1-mat-q3/1.png" alt="parabola y = x² + 4x + 2 with vertex below (−2, 0) and the lines y = −x − 2 and y = x + 2 meeting it at (−4, 2) and (0, 2); the region between them is shaded">

Area of shaded region $= \int_{-4}^{0} \left(2 - (x^2 + 4x + 2)\right)dx - \frac{1}{2} \times 4 \times 2$

$= \int_{-4}^{0} (-x^2 - 4x)\,dx - 4$

$= -\int_{-4}^{0} (x^2 + 4x)\,dx - 4$

$= -\left[\frac{x^3}{3} + 2x^2\right]_{-4}^{0} - 4$

$= -\left[0 - \left(\frac{-64}{3}\right) - 32\right] - 4$

$= 32 - \frac{64}{3} - 4 = 28 - \frac{64}{3} = \frac{84 - 64}{3} = \frac{20}{3}$ sq. units


---

## Q4 · Application of Derivatives · OK · PDF page 3

Consider the region $R = \left\lbrace (x, y) : x \le y \le 9 - \frac{11}{3}x^2, x \ge 0 \right\rbrace$. The area, of the largest rectangle of sides parallel to the coordinate axes and inscribed in R, is:

- **(A)** $\frac{821}{123}$
- **(B)** $\frac{567}{121}$ ✅
- **(C)** $\frac{730}{119}$
- **(D)** $\frac{625}{111}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2025-01-24-s1-mat-q4/1.png" alt="downward parabola with vertex 9 on the y-axis and the line y = x; the rectangle has corners (0, α), (α, α) and (α, 9 − 11α²/3)">

$x \le y \le 9 - \frac{11}{3}x^2$

$y = x$ & $y = 9 - \frac{11}{3}x^2$

$x = 9 - \frac{11}{3}x^2$

$A = \alpha \times \left(9 - \frac{11\alpha^2}{3} - \alpha\right)$

$A = 9\alpha - \frac{11\alpha^3}{3} - \alpha^2$

$\frac{dA}{d\alpha} = 9 - 11\alpha^2 - 2\alpha = 0$

$\Rightarrow 11\alpha^2 + 2\alpha - 9 = 0$

$\Rightarrow 11\alpha^2 + 11\alpha - 9\alpha - 9 = 0$

$\Rightarrow (11\alpha - 9)(\alpha + 1) = 0$

$\alpha = \frac{9}{11}$

$\therefore$ Maximum Area $A = \frac{81}{11} - \frac{11}{3} \cdot \frac{9^3}{121 \cdot 11} - \frac{81}{121} = \frac{81}{11} - \frac{243}{121} - \frac{81}{121} = \frac{567}{121}$


---

## Q5 · Vector Algebra · OK · PDF page 4

Let $\vec{a} = \hat{i} + 2\hat{j} + 3\hat{k}$, $\vec{b} = 3\hat{i} + \hat{j} - \hat{k}$ and $\vec{c}$ be three vectors such that $\vec{c}$ is coplanar with $\vec{a}$ and $\vec{b}$. If the vector $\vec{c}$ is perpendicular to $\vec{b}$ and $\vec{a} \cdot \vec{c} = 5$, then $|\vec{c}|$ is equal to

- **(A)** $\frac{1}{3\sqrt{2}}$
- **(B)** $\sqrt{\frac{11}{6}}$ ✅
- **(C)** 18
- **(D)** 16

**Answer:** B

**Solution:**

Let $\vec{c} = \lambda\vec{b} \times (\vec{a} \times \vec{b})$

$= \lambda[(\vec{b} \cdot \vec{b})\vec{a} - (\vec{b} \cdot \vec{a})\vec{b}]$

$= \lambda[11\vec{a} - 2\vec{b}]$

$= \lambda[11\hat{i} + 22\hat{j} + 33\hat{k} - 6\hat{i} - 2\hat{j} + 2\hat{k}]$

$= \lambda[5\hat{i} + 20\hat{j} + 35\hat{k}]$

$\vec{c} = 5\lambda[\hat{i} + 4\hat{j} + 7\hat{k}]$

Now, $\vec{c} \cdot \vec{a} = 5$

$5\lambda[1 + 8 + 21] = 5$

$\lambda = \frac{1}{30}$

$\vec{c} = \frac{1}{6}(\hat{i} + 4\hat{j} + 7\hat{k})$

$|\vec{c}| = \frac{1}{6}\sqrt{1 + 16 + 49}$

$|\vec{c}| = \frac{\sqrt{66}}{6} = \sqrt{\frac{11}{6}}$


---

## Q6 · Three Dimensional Geometry · OK · PDF page 5

Let in a $\Delta$ ABC, the length of the side AC be 6, the vertex B be $(1, 2, 3)$ and the vertices A, C lie on the line $\frac{x-6}{3} = \frac{y-7}{2} = \frac{z-7}{-2}$. Then the area (in sq. units) of $\Delta$ ABC is :

- **(A)** 42
- **(B)** 17
- **(C)** 21 ✅
- **(D)** 56

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-01-24-s1-mat-q6/1.png" alt="triangle ABC with B(1, 2, 3) at the top and BM perpendicular to AC at M">

Let point on AC be M

$M(6 + 3\lambda, 7 + 2\lambda, 7 - 2\lambda)$

$\therefore$ dr's of BM $= 3\lambda + 5, 2\lambda + 5, 4 - 2\lambda$

$\because$ BM $\perp$ AC $\therefore 9\lambda + 15 + 4\lambda + 10 - 8 + 4\lambda = 0$

$\Rightarrow \lambda = -1$

$\therefore M(3, 5, 9)$

Now BM $= \sqrt{(3-1)^2 + (5-2)^2 + (9-3)^2} = 7$

$\Delta ABC = \frac{1}{2} \times BM \times AC = \frac{1}{2} \cdot 7 \cdot 6 = 21$


---

## Q7 · Integrals · OK · PDF page 5

If $I(m, n) = \int_0^1 x^{m-1}(1 - x)^{n-1}dx$, m, n > 0, then $I(9, 14) + I(10, 13)$ is

- **(A)** $I(9, 1)$
- **(B)** $I(1, 13)$
- **(C)** $I(19, 27)$
- **(D)** $I(9, 13)$ ✅

**Answer:** D

**Solution:**

Let $x = \sin^2\theta \Rightarrow dx = 2\sin\theta\cos\theta\,d\theta$

$\therefore I(m, n) = \int_0^{\pi/2} \sin^{2m-2}\theta\cos^{2n-2}\theta \cdot 2\sin\theta\cos\theta\,d\theta$

$= 2\int_0^{\pi/2} \sin^{2m-1}\theta\cos^{2n-1}\theta\,d\theta$

$\therefore I(9, 14) + I(10, 13) = 2\int_0^{\pi/2} \sin^{17}\theta\cos^{27}\theta\,d\theta + 2\int_0^{\pi/2} \sin^{19}\theta\cos^{25}\theta\,d\theta$

$= 2\int_0^{\pi/2} \sin^{17}\theta\cos^{25}\theta(\cos^2\theta + \sin^2\theta)\,d\theta$

$= 2\int_0^{\pi/2} \sin^{17}\theta\cos^{25}\theta\,d\theta$

$= I(9, 13)$


---

## Q8 · Limits and Derivatives · OK · PDF page 6

Let $f : \mathbb{R} - \left\lbrace 0 \right\rbrace \to \mathbb{R}$ be a function such that $f(x) - 6f\left(\frac{1}{x}\right) = \frac{35}{3x} - \frac{5}{2}$. If the $\lim_{x \to 0}\left(\frac{1}{\alpha x} + f(x)\right) = \beta$ : $\alpha, \beta \in \mathbb{R}$, then $\alpha + 2\beta$ is equal to

- **(A)** 4 ✅
- **(B)** 5
- **(C)** 6
- **(D)** 3

**Answer:** A

**Solution:**

$f(x) - 6f\left(\frac{1}{x}\right) = \frac{35}{3x} - \frac{5}{2}$ ..........(1)

Replace $x \to \frac{1}{x}$

$f\left(\frac{1}{x}\right) - 6f(x) = \frac{35x}{3} - \frac{5}{2}$ ..........(2)

from (1) and (2)

$f(x) = -2x - \frac{1}{3x} + \frac{1}{2}$

Now

$\beta = \lim_{x \to 0}\left(\frac{1}{\alpha x} - 2x - \frac{1}{3x} + \frac{1}{2}\right)$

$\Rightarrow \alpha = 3, \beta = \frac{1}{2}$

So, $\alpha + 2\beta = 3 + 1 = 4$


---

## Q9 · Conic Sections · OK · PDF page 7

Let the product of the focal distances of the point $\left(\sqrt{3}, \frac{1}{2}\right)$ on the ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $(a > b)$, be $\frac{7}{4}$. Then the absolute difference of the eccentricities of two such ellipse is

- **(A)** $\frac{1 - 2\sqrt{2}}{\sqrt{3}}$
- **(B)** $\frac{3 - 2\sqrt{2}}{2\sqrt{3}}$ ✅
- **(C)** $\frac{3 - 2\sqrt{2}}{3\sqrt{2}}$
- **(D)** $\frac{1 - \sqrt{3}}{\sqrt{2}}$

**Answer:** B

**Solution:**

$PS_1 + PS_2 = 2a$ ...... (i) $\qquad P\left(\sqrt{3}, \frac{1}{2}\right)$

$PS_1 \cdot PS_2 = \frac{7}{4}$

Squaring (i): $PS_1^2 + PS_2^2 + 2PS_1 \cdot PS_2 = 4a^2$

$(ae - \sqrt{3})^2 + \frac{1}{4} + (ae + \sqrt{3})^2 + \frac{1}{4} + 2 \cdot \frac{7}{4} = 4a^2$

$2a^2e^2 + 10 = 4a^2$

$a^2e^2 + 5 = 2a^2$ ...... (ii)

$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ satisfying $\left(\sqrt{3}, \frac{1}{2}\right)$ in the equation

$\frac{3}{a^2} + \frac{1}{4b^2} = 1 \qquad \left\lbrace a^2 - a^2e^2 = b^2 \right\rbrace$

$\frac{3}{a^2} + \frac{1}{4a^2(1 - e^2)} = 1$

$3 + \frac{1}{4(1 - e^2)} = a^2 \qquad \left\lbrace \text{from (ii) } a^2 = \frac{5}{2 - e^2} \right\rbrace$

$3 + \frac{1}{4(1 - e^2)} = \frac{5}{(2 - e^2)}$

$12(1 - e^2)(2 - e^2) + (2 - e^2) = 20(1 - e^2)$

Let $1 - e^2 = t$

$12t(1 + t) + (1 + t) = 20t$

$12t^2 + 12t + t + 1 = 20t$

$12t^2 - 7t + 1 = 0$

$(4t - 1)(3t - 1) = 0$

$t = \frac{1}{4}$ or $t = \frac{1}{3}$

$1 - e^2 = \frac{1}{4}$ or $1 - e^2 = \frac{1}{3}$

$e^2 = \frac{3}{4}$ or $e^2 = \frac{2}{3}$

$e_1 = \frac{\sqrt{3}}{2}$ or $e_2 = \sqrt{\frac{2}{3}}$

$|e_1 - e_2| = \frac{\sqrt{3}}{2} - \frac{\sqrt{2}}{\sqrt{3}} = \frac{3 - 2\sqrt{2}}{2\sqrt{3}}$


---

## Q10 · Determinants · OK · PDF page 8

If the system of equations

$2x - y + z = 4$

$5x + \lambda y + 3z = 12$

$100x - 47y + \mu z = 212,$

has infinitely many solutions, then $\mu - 2\lambda$ is equal to

- **(A)** 56
- **(B)** 57 ✅
- **(C)** 59
- **(D)** 55

**Answer:** B

**Solution:**

For infinite solution $D = D_1 = D_2 = D_3 = 0$

Now $D_3 = \begin{vmatrix} 2 & -1 & 4 \\ 5 & \lambda & 12 \\ 100 & -47 & 212 \end{vmatrix} = 0$

$\Rightarrow \lambda = -2$

& $D = \begin{vmatrix} 2 & -1 & 1 \\ 5 & \lambda & 3 \\ 100 & -47 & \mu \end{vmatrix} = \begin{vmatrix} 2 & -1 & 1 \\ 5 & -2 & 3 \\ 100 & -47 & \mu \end{vmatrix} = 0$

$\Rightarrow \mu = 53$

$\therefore \mu - 2\lambda = 57$


---

## Q11 · Statistics · OK · PDF page 8

For a statistical data $x_1, x_2, \ldots, x_{10}$ of 10 values, a student obtained the mean as 5.5 and $\sum_{i=1}^{10} x_i^2 = 371$. He later found that he had noted two values in the data incorrectly as 4 and 5, instead of the correct values 6 and 8, respectively. The variance of the corrected data is

- **(A)** 9
- **(B)** 5
- **(C)** 7 ✅
- **(D)** 4

**Answer:** C

**Solution:**

$x_1 + x_2 + \ldots + x_8 + 4 + 5 = 55$ ...........(1)

$x_1^2 + x_2^2 + \ldots + x_8^2 + 4^2 + 5^2 = 371$ ..........(2)

For corrected data mean is

$\frac{x_1 + x_2 + \ldots + x_8 + 6 + 8}{10} = \frac{55 - 9 + 6 + 8}{10} = 6$

$\sigma^2 + \bar{x}^2 = \frac{1}{n}\sum x_i^2$

$\sigma^2 + 6^2 = \frac{1}{10}(371 - 4^2 - 5^2 + 36 + 64)$

$= \frac{1}{10}(471 - 41) = \frac{430}{10}$

$\sigma^2 = 7$


---

## Q12 · Limits and Derivatives · OK · PDF page 8

$\lim_{x \to 0} \operatorname{cosec} x\left(\sqrt{2\cos^2 x + 3\cos x} - \sqrt{\cos^2 x + \sin x + 4}\right)$ is:

- **(A)** 0
- **(B)** $\frac{1}{\sqrt{15}}$
- **(C)** $\frac{1}{2\sqrt{5}}$
- **(D)** $-\frac{1}{2\sqrt{5}}$ ✅

**Answer:** D

**Solution:**

$= \lim_{x \to 0} \frac{1}{\sin x} \cdot \frac{(2\cos^2 x + 3\cos x - \cos^2 x - \sin x - 4)}{\sqrt{2\cos^2 x + 3\cos x} + \sqrt{\cos^2 x + \sin x + 4}}$

$= \frac{1}{2\sqrt{5}} \lim_{x \to 0} \frac{(\cos^2 x + 3\cos x - \sin x - 4)}{\sin x} \quad \left(\frac{0}{0}\right)$

By L' Hospital Rule

$= \frac{1}{2\sqrt{5}} \lim_{x \to 0} \frac{2\cos x \cdot (-\sin x) - 3\sin x - \cos x}{\cos x}$

$= -\frac{1}{2\sqrt{5}}$


---

## Q13 · Relations and Functions · OK · PDF page 9

Let $f(x) = \frac{2^{x+2} + 16}{2^{2x+1} + 2^{x+4} + 32}$. Then the value of $8\left(f\left(\frac{1}{15}\right) + f\left(\frac{2}{15}\right) + \ldots + f\left(\frac{59}{15}\right)\right)$ is equal to

- **(A)** 102
- **(B)** 118 ✅
- **(C)** 108
- **(D)** 92

**Answer:** B

**Solution:**

$f(x) = \frac{4(2^x + 4)}{2(2^{2x}) + 16(2^x) + 32}$

$= \frac{2(2^x + 4)}{(2^x + 4)^2} = \frac{2}{2^x + 4}$

Now $f(x) + f(4 - x) = \frac{2}{2^x + 4} + \frac{2}{2^{4-x} + 4} = \frac{2}{2^x + 4} + \frac{2 \times 2^x}{16 + 4 \times 2^x} = \frac{2}{2^x + 4} + \frac{2^x}{2(4 + 2^x)} = \frac{1}{2}$

So $f\left(\frac{1}{15}\right) + f\left(\frac{59}{15}\right) = \frac{1}{2}$

$f\left(\frac{2}{15}\right) + f\left(\frac{58}{15}\right) = \frac{1}{2}$

and $f\left(\frac{30}{15}\right) = \frac{2}{4 + 4} = \frac{1}{4}$ hence

$8\left(f\left(\frac{1}{15}\right) + f\left(\frac{2}{15}\right) + \ldots + f\left(\frac{59}{15}\right)\right) = 8\left(\frac{29}{2} + \frac{1}{4}\right) = 14.75 \times 8 = 118$


---

## Q14 · Probability · OK · PDF page 9

A and B alternately throw a pair of dice. A wins if he throws a sum of 5 before B throw a sum of 8, and B wins if he throws a sum of 8 before A throw a sum of 5. The probability, that A wins if A makes the first throw, is

- **(A)** $\frac{8}{19}$
- **(B)** $\frac{9}{19}$ ✅
- **(C)** $\frac{9}{17}$
- **(D)** $\frac{8}{17}$

**Answer:** B

**Solution:**

P (sum 5) $= \frac{4}{36}$

P (sum 8) $= \frac{5}{36}$

P( A wins the game) $= P(A) + P(\bar{A}\bar{B}A) + P(\bar{A}\bar{B}\bar{A}\bar{B}A) + \ldots \infty$

$= \frac{4}{36} + \left(\frac{32}{36}\right)\left(\frac{31}{36}\right)\left(\frac{4}{36}\right) + \ldots \infty$

$= \frac{\frac{4}{36}}{1 - \left(\frac{32}{36}\right)\left(\frac{31}{36}\right)}$

$= \frac{4}{36} \times \frac{36^2}{(1296 - 992)}$

$= \frac{144}{304} = \frac{36}{76} = \frac{9}{19}$


---

## Q15 · Differential Equations · OK · PDF page 10

Let $y = y(x)$ be the solutions of the differential equation $\left(xy - 5x^2\sqrt{1 + x^2}\right)dx + (1 + x^2)dy = 0$, $y(0) = 0$. Then $y(\sqrt{3})$ is equal to

- **(A)** $\sqrt{\frac{15}{2}}$
- **(B)** $\sqrt{\frac{14}{3}}$
- **(C)** $\frac{5\sqrt{3}}{2}$ ✅
- **(D)** $2\sqrt{2}$

**Answer:** C

**Solution:**

I.F. $= e^{\int \frac{x\,dx}{1 + x^2}} = e^{\frac{1}{2}\ln(1 + x^2)} = \sqrt{1 + x^2}$

Solution of differential equation

$y \cdot \sqrt{1 + x^2} = \int \sqrt{1 + x^2} \cdot \frac{5x^2}{\sqrt{1 + x^2}}dx + C$

$y\sqrt{1 + x^2} = \frac{5x^3}{3} + C$

when $x = 0$, $y = 0$ then $C = 0$

so $y = \frac{5x^3}{3\sqrt{1 + x^2}}$

$\therefore y(\sqrt{3}) = \frac{5 \cdot 3\sqrt{3}}{3 \cdot 2} = \frac{5\sqrt{3}}{2}$


---

## Q16 · Binomial Theorem · OK · PDF page 10

For some $n \ne 10$, let the coefficients of the 5th, 6th and 7th terms in the binomial expansion of $(1 + x)^{n+4}$ be in A.P. Then the largest coefficient in the expansion of $(1 + x)^{n+4}$ is :

- **(A)** 10
- **(B)** 70
- **(C)** 35 ✅
- **(D)** 20

**Answer:** C

> ⚠️ The source's working is muddled at the end: it says n = 3 is not possible and writes (1+x)^14, but then uses ⁷C₄. With n = 3 the expansion is (1+x)^7, whose largest coefficient is ⁷C₃ = ⁷C₄ = 35, so the answer is right.

**Solution:**

${}^{n+4}C_4, {}^{n+4}C_5, {}^{n+4}C_6$ are in A.P.

$2\,{}^{n+4}C_5 = {}^{n+4}C_4 + {}^{n+4}C_6$

$\frac{2\,(n+4)!}{(n-1)!\,5!} = \frac{(n+4)!}{n!\,4!} + \frac{(n+4)!}{(n-2)!\,6!}$

$2(6)n = (6)(5) + n(n-1)$

$12n = 30 + n^2 - n$

$n^2 - 13n + 30 = 0$

$(n-3)(n-10) = 0$

$n = 3, 10 \qquad \therefore n = 3\ (n \ne 10)$

But n = 3 is not possible.

Now in expansion of $(1+x)^{14}$, greatest binomial coefficient $= {}^7C_4 = {}^7C_3 = \frac{7 \cdot 6 \cdot 5}{3 \cdot 2 \cdot 1} = 35$


---

## Q17 · Straight Lines · OK · PDF page 11

Let the lines $3x - 4y - \alpha = 0$, $8x - 11y - 33 = 0$ and $2x - 3y + \lambda = 0$ be concurrent. If the image of the point $(1, 2)$ in the line $2x - 3y + \lambda = 0$ is $\left(\frac{57}{13}, \frac{-40}{13}\right)$, then $|\alpha\lambda|$ is equal to

- **(A)** 91 ✅
- **(B)** 101
- **(C)** 84
- **(D)** 113

**Answer:** A

**Solution:**

Mid point of $(1, 2)$ & $\left(\frac{57}{13}, \frac{-40}{13}\right)$ is $\left(\frac{70}{26}, \frac{-14}{26}\right)$

$\therefore 2 \times \frac{70}{26} + 3 \times \frac{14}{26} + \lambda = 0$

$\frac{140 + 42}{26} + \lambda = 0$

$\lambda = -7$

Line are concurrent $\begin{vmatrix} 3 & -4 & -\alpha \\ 8 & -11 & -33 \\ 2 & -3 & \lambda \end{vmatrix} = 0$

$\therefore \begin{vmatrix} 3 & -4 & -\alpha \\ 8 & -11 & -33 \\ 2 & -3 & -7 \end{vmatrix} = 0$

$\Rightarrow \begin{vmatrix} 3 & -1 & -\alpha + 12 \\ 8 & -3 & 0 \\ 2 & -1 & 2 \end{vmatrix} = 0$

$\Rightarrow (-\alpha + 12)(-8 + 6) - 0 + (2)(-9 + 8) = 0$

$2\alpha - 24 - 2 = 0$

$2\alpha = 26$

$\alpha = 13$

$\therefore |\lambda\alpha| = |-7 \times 13| = 91$


---

## Q18 · Complex Numbers and Quadratic Equations · OK · PDF page 12

If $\alpha$ and $\beta$ are the roots of the equation $2z^2 - 3z - 2i = 0$, where $i = \sqrt{-1}$, then $16\,\mathrm{Re}\left(\frac{\alpha^{19} + \beta^{19} + \alpha^{11} + \beta^{11}}{\alpha^{15} + \beta^{15}}\right) \cdot \mathrm{Im}\left(\frac{\alpha^{19} + \beta^{19} + \alpha^{11} + \beta^{11}}{\alpha^{15} + \beta^{15}}\right)$ is equal to

- **(A)** 398
- **(B)** 409
- **(C)** 441 ✅
- **(D)** 312

**Answer:** C

**Solution:**

$\alpha$ is a root of $2z^2 - 3z - 2i = 0$

$\therefore 2\alpha^2 - 3\alpha - 2i = 0$

$\Rightarrow 2\alpha^2 - 2i = 3\alpha$

$\Rightarrow \alpha - \frac{i}{\alpha} = \frac{3}{2}$

$\Rightarrow \alpha^2 - \frac{1}{\alpha^2} - 2i = \frac{9}{4}$

$\Rightarrow \alpha^2 - \frac{1}{\alpha^2} = \frac{9}{4} + 2i$

$\Rightarrow \alpha^4 + \frac{1}{\alpha^4} - 2 = \frac{81}{16} - 4 + 9i$

$\Rightarrow \alpha^4 + \frac{1}{\alpha^4} = \frac{81 - 32}{16} + 9i = \frac{49}{16} + 9i$

$\Rightarrow$ Similarly $\beta^4 + \frac{1}{\beta^4} = \frac{49}{16} + 9i$

Now $\frac{\alpha^{19} + \beta^{19} + \alpha^{11} + \beta^{11}}{\alpha^{15} + \beta^{15}} = \frac{\alpha^{15}\left(\alpha^4 + \frac{1}{\alpha^4}\right) + \beta^{15}\left(\beta^4 + \frac{1}{\beta^4}\right)}{\alpha^{15} + \beta^{15}}$

$= \frac{\left(\frac{49}{16} + 9i\right)(\alpha^{15} + \beta^{15})}{\alpha^{15} + \beta^{15}} = \frac{49}{16} + 9i$

$\therefore$ Ans. $= 16 \times \frac{49}{16} \times 9 = 441$


---

## Q19 · Conic Sections · OK · PDF page 12

Let circle C be the image of $x^2 + y^2 - 2x + 4y - 4 = 0$ in the line $2x - 3y + 5 = 0$ and A be the point on C such that OA is parallel to x-axis and A lies on the right hand side of the centre O of C. If $B(\alpha, \beta)$, with $\beta \lt 4$, lies on C such that the length of the arc AB is $\left(\frac{1}{6}\right)^{th}$ of the perimeter of C, then $\beta - \sqrt{3}\alpha$ is equal to

- **(A)** $4 - \sqrt{3}$
- **(B)** 3
- **(C)** $3 + \sqrt{3}$
- **(D)** 4 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-01-24-s1-mat-q19/1.png" alt="circle with centre O(−3, 4), A to the right of O on the horizontal through O, B below with angle AOB = 60°, (−3, 0) marked on the x-axis">

Centre $(1, -2)$, $r = \sqrt{1 + 4 + 4} = 3$

Image of $(1, -2)$ in $2x - 3y + 5 = 0$ is

$\frac{x - 1}{2} = \frac{y + 2}{-3} = \frac{-2(2 + 6 + 5)}{4 + 9}$

$\frac{x - 1}{2} = \frac{y + 2}{-3} = -2$

$x = -3$, $y = 4$

$\therefore$ Equation of C : $(x + 3)^2 + (y - 4)^2 = 9$

$A(-3 + 3\cos\theta, 4 + 3\sin\theta)$, $O(-3, 4)$

$m_{OA} = \frac{3\sin\theta}{3\cos\theta} = 0 \Rightarrow \theta = 0$

$A(0, 4)$

$P = 2\pi r = 6\pi$

L of A, $\ell = r\theta \Rightarrow \pi = 3\theta$

$\theta = \pi/3$

$B\left(-3 + \frac{3}{2}, 4 - \frac{3\sqrt{3}}{2}\right)$

$B\left(-\frac{3}{2}, 4 - \frac{3\sqrt{3}}{2}\right)$

$\therefore \beta - \sqrt{3}\alpha = 4 - \frac{3\sqrt{3}}{2} + \frac{3\sqrt{3}}{2} = 4$


---

## Q20 · Sequences and Series · NEEDS_REVIEW · PDF page 13

Let $S_n = \frac{1}{2} + \frac{1}{6} + \frac{1}{12} + \frac{1}{20} + \ldots$ upto n terms. If the sum of the first six terms of an A.P. with first term $-p$ and common difference p is $\sqrt{2026S_{2025}}$, then the absolute difference between 20th and 15th terms of the A.P. is

- **(A)** 20
- **(B)** 25 ✅
- **(C)** 90
- **(D)** 45

**Answer:** B

> ⚠️ Resonance prints the answer as option 3 (90), but its own working gives 25 (option 2), and so does a check: S₂₀₂₅ = 2025/2026, 9p = 45, p = 5, a₂₀ − a₁₅ = 5p = 25. Option 2 is used; confirm against NTA's key.

**Solution:**

$T_n$ of $\frac{1}{2} + \frac{1}{6} + \frac{1}{12} + \ldots$ is $\frac{1}{n^2 + n} = \frac{1}{n(n+1)}$

$S_{2025} = \sum_{n=1}^{2025}\left(\frac{1}{n} - \frac{1}{n+1}\right)$

$= \left(\frac{1}{1} - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \ldots + \left(\frac{1}{2025} - \frac{1}{2026}\right)$

$= 1 - \frac{1}{2026} = \frac{2025}{2026}$

Now,

$\sqrt{2026 \times \frac{2025}{2026}} = \frac{6}{2}[-2p + (6 - 1)p]$

$45 = 3(3p)$

$p = 5$

Now,

$A_{20} - A_{15} = [-5 + (19)(5)] - [-5 + (14)(5)] = 95 - 70 = 25$


---

## Q21 · Differential Equations · OK · PDF page 14

Let f be a differentiable function such that $2(x + 2)^2 f(x) - 3(x + 2)^2 = 10\int_0^x (t + 2)f(t)\,dt$, $x \ge 0$. Then f(2) is equal to \_\_\_\_\_\_.


**Answer:** 19 (± 0)

> ⚠️ The source's working has several slips (a missing factor 2 in the derivative step, dy/(y+6) and ln(y+3) for dy/(y+1) and ln(y+1), f(0) = −3/2 for +3/2, and a wrongly copied equation). The intended steps give y + 1 = c(x+2)³, f(0) = 3/2, c = 5/16 and f(2) = 19, so the answer is right.

**Solution:**

$2(x + 2)^2 f(x) - 3(x + 2)^2 = 10\int_0^x (t + 2)f(t)\,dt$

$4(x + 2)f(x) + (x + 2)^2 f'(x) - 6(x + 2) = 10(x + 2)f(x)$

$4f(x) + 2(x + 2)f'(x) - 6 = 10f(x)$

$2(x + 2)\frac{dy}{dx} = 6y + 6$

$\int \frac{dy}{y + 6} = 3\int \frac{dx}{x + 2}$

$\ln(y + 3) = -\ln(x + 2) + \ln c \Rightarrow y + 1 = c(x + 2)^3$

$(x + 2)^2 f(x) + 3(x + 2)^2 = \int_0^x (t + 2)f(t)\,dt$

put $x = 0$

$8f(0) - 12 = 0$

$f(0) = -\frac{3}{2}$ \_\_\_\_\_\_(2)

put $x = 0$ is equation (1)

$\frac{3}{2} + 1 = c \cdot 8$

$c = \frac{5}{16}$

$\therefore (y + 1) = \frac{5}{16}(x + 2)^3$

then $x = 2$

$y(2) = \frac{5}{16} \times 64 - 1 = 20 - 1 = 19$


---

## Q22 · Permutations and Combinations · OK · PDF page 14

The number of 3-digit numbers, that are divisible by 2 and 3, but not divisible by 4 and 9, is


**Answer:** 125 (± 0)

**Solution:**

Required numbers are which are divisible by 6 are 102, 108, 114, …. 996

(Total numbers are 150)

Now

Numbers which are divisible by 36 are 108, 144, …. 972

(Total numbers are 25)

Therefore, the required three digit numbers which are divisible by 6 and not by 36 are 150 − 25 = 125.


---

## Q23 · Sets · OK · PDF page 15

Let $S = \left\lbrace p_1, p_2, \ldots, p_{10} \right\rbrace$ be the of first ten prime number. Let $A = S \cup P$, where P is the set of all possible products of distinct elements of S. Then the number of all ordered pairs $(x, y)$, $x \in S$, $y \in A$ such that x divides y is


**Answer:** 5120 (± 0)

**Solution:**

$S = \left\lbrace 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 \right\rbrace$

Number of multiple of 2 in $A = {}^9C_0 + {}^9C_1 + {}^9C_2 + \ldots + {}^9C_9 = 2^9 = 512$

$\therefore$ Similarly number of multiple of each prime in A = 512

$\therefore$ total ordered pair $(x, y) : x \in S, y \in A$

$= 10 \times 512 = 5120$


---

## Q24 · Matrices · OK · PDF page 15

Let A be a $3 \times 3$ matrix such that $X^TAX = O$ for all nonzero $3 \times 1$ matrices $X = \begin{bmatrix} x \\ y \\ z \end{bmatrix}$. If $A\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 4 \\ -5 \end{bmatrix}$, $A\begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 4 \\ -8 \end{bmatrix}$, and $\det(\mathrm{adj}(2(A + I))) = 2^\alpha \cdot 3^\beta \cdot 5^\gamma$, $\alpha, \beta, \gamma \in \mathbb{N}$, then $\alpha^2 + \beta^2 + \gamma^2$ is


**Answer:** 44 (± 0)

**Solution:**

$\because x'Ax = 0 \therefore [x, y, z]\begin{bmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \end{bmatrix} = 0$

$\Rightarrow [a_1x + a_2y + a_3z \quad b_1x + b_2y + b_3z \quad c_1x + c_2y + c_3z]\begin{bmatrix} x \\ y \\ z \end{bmatrix} = 0$

$\Rightarrow x(a_1x + a_2y + a_3z) + y(b_1x + b_2y + b_3z) + z(c_1x + c_2y + c_3z) = 0$

$\Rightarrow a_1x^2 + (a_2 + b_1)xy + b_2y^2 + (b_3 + c_2)yz + c_3z^2 + (a_3 + c_1)xz = 0$

$a_1 = b_2 = c_3 = 0$, $a_2 + b_1 = 0$, $b_3 + c_2 = 0$, $a_3 + c_1 = 0$

Now $A\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 4 \\ -5 \end{bmatrix} \Rightarrow a_1 + b_1 + c_1 = 1,\ a_2 + b_2 + c_2 = 4,\ a_3 + b_3 + c_3 = -5$

& $A\begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 4 \\ -8 \end{bmatrix} \Rightarrow a_1 + 2b_1 + c_1 = 0,\ a_2 + 2b_2 + c_2 = 4,\ a_3 + 2b_3 + c_3 = -8$

$\therefore b_1 = -1$, $b_2 = 0$, $c_2 = 3$ $\quad \therefore a_2 = 1$, $b_3 = -3$, $c_1 = 2$, $a_3 = -2$

$\therefore A = \begin{bmatrix} 0 & -1 & 2 \\ 1 & 0 & 3 \\ -2 & -3 & 0 \end{bmatrix} \quad \therefore A + I = \begin{bmatrix} 1 & -1 & 2 \\ 1 & 1 & 3 \\ -2 & -3 & 1 \end{bmatrix}$

$|A + I| = 1 \cdot (1 + 9) + 1(1 + 6) + 2(-3 + 2) = 10 + 7 - 2 = 15$

$|\mathrm{adj}(2(A + I))| = |2^2\,\mathrm{adj}(A + I)|$

$= 4^3 \cdot |A + I|^2$

$= 2^6 \cdot 15^2 = 2^6 \cdot 3^2 \cdot 5^2$

$\therefore \alpha^2 + \beta^2 + \gamma^2 = 36 + 4 + 4 = 44$


---

## Q25 · Inverse Trigonometric Functions · OK · PDF page 16

If for some $\alpha, \beta$; $\alpha \le \beta$, $\alpha + \beta = 8$ and $\sec^2(\tan^{-1}\alpha) + \operatorname{cosec}^2(\cot^{-1}\beta) = 36$, then $\alpha^2 + \beta$ is \_\_\_\_\_\_.


**Answer:** 14 (± 0)

**Solution:**

$1 + \tan^2(\tan^{-1}\alpha) + 1 + \cot^2(\cot^{-1}\beta) = 36$

$2 + \alpha^2 + \beta^2 = 36$

$\alpha^2 + \beta^2 = 34$

$(\alpha + \beta)^2 - 2\alpha\beta = 34$

$8^2 - 2\alpha\beta = 34 \Rightarrow 2\alpha\beta = 30 \Rightarrow \alpha\beta = 15$

So, $\alpha + \beta = 8$ and $\alpha\beta = 15$

$\alpha = 3, \beta = 5\ (\alpha \le \beta)$

$\therefore \alpha^2 + \beta = 9 + 5 = 14$
