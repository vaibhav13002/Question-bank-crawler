# 13 Apr 2023 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-04-13-s2/resonance_mathematics.pdf`


---

## Q1 · Straight Lines · OK · PDF page 2

Let $(\alpha, \beta)$ be the centroid of the triangle formed by the lines $15x - y = 82$, $6x - 5y = -4$ and $9x + 4y = 17$. Then $\alpha + 2\beta$ and $2\alpha - \beta$ are the roots of the equation

- **(A)** $x^2 - 14x + 48 = 0$
- **(B)** $x^2 - 10x + 25 = 0$
- **(C)** $x^2 - 13x + 42 = 0$ ✅
- **(D)** $x^2 - 7x + 12 = 0$

**Answer:** C

**Solution:**

Solving pair wise given equations we get vertices of $\Delta ABC$ as

$A(6, 8), B(1, 2), C(5, -7)$

$\therefore \alpha = \frac{6 + 1 + 5}{3} = 4$

$\beta = \frac{8 + 2 - 7}{3} = 1$

$\therefore$ Centroid $G(4, 1)$

sum of roots $= \alpha + 2\beta + 2\alpha - \beta = 3\alpha + \beta = 13$

product of roots $(\alpha + 2\beta)(2\alpha - \beta) = 6 \times 7 = 42$

$\therefore$ equation is $x^2 - 13x + 42 = 0$


---

## Q2 · Matrices · OK · PDF page 2

Let for $A = \begin{bmatrix} 1 & 2 & 3 \\ \alpha & 3 & 1 \\ 1 & 1 & 2 \end{bmatrix}$, $|A| = 2$. If $|2\,\mathrm{adj}(2\,\mathrm{adj}(2A))| = 32^n$, then $3n + \alpha$ is equal to

- **(A)** 11 ✅
- **(B)** 9
- **(C)** 10
- **(D)** 12

**Answer:** A

**Solution:**

$A = \begin{bmatrix} 1 & 2 & 3 \\ \alpha & 3 & 1 \\ 1 & 1 & 2 \end{bmatrix}$, $|A| = 2$

$\Rightarrow |A| = 1(6 - 1) - \alpha(4 - 3) + 1(2 - 9) = 2$

$\Rightarrow 5 - \alpha - 7 = 2 \Rightarrow \alpha = -4$

Now $|2\,\mathrm{adj}(2\,\mathrm{adj}\,2A)| = 32^n$

$\Rightarrow 2^3 |2\,\mathrm{adj}\,2A|^2 = 32^n$

$\Rightarrow 2^3 \cdot 2^6 |2A|^4 = 2^{5n}$

$\Rightarrow 2^9 \cdot 2^{12} |A|^4 = 2^{5n}$

$\Rightarrow 2^{25} = 2^{5n} \Rightarrow n = 5$

$\therefore 3n + \alpha = 15 - 4 = 11$ Ans.


---

## Q3 · Sets · OK · PDF page 3

The statement $(p \wedge (\sim q)) \vee ((\sim p) \wedge q) \vee ((\sim p) \wedge (\sim q))$ is equivalent to \_\_\_\_\_.

- **(A)** $p \vee (\sim q)$
- **(B)** $(\sim p) \vee q$
- **(C)** $p \vee q$
- **(D)** $(\sim p) \vee (\sim q)$ ✅

**Answer:** D

**Solution:**

$(p \wedge \sim q) \vee (\sim p \wedge q) \vee (\sim p \wedge \sim q)$

$\equiv (p \wedge \sim q) \vee (\sim p \wedge (q \vee \sim q))$

$\equiv (p \wedge \sim q) \vee (\sim p \wedge t)$

$\equiv (p \wedge \sim q) \vee \sim p$

$\equiv (\sim q \vee p) \wedge (\sim p \vee \sim q)$

$\equiv t \wedge (\sim p \vee \sim q)$

$\equiv \sim p \vee \sim q$


---

## Q4 · Inverse Trigonometric Functions · OK · PDF page 3

The range of $f(x) = 4\sin^{-1}\left(\frac{x^2}{1 + x^2}\right)$ is

- **(A)** $[0, 2\pi)$ ✅
- **(B)** $[0, \pi]$
- **(C)** $[0, \pi)$
- **(D)** $[0, 2\pi]$

**Answer:** A

**Solution:**

$\frac{x^2}{1 + x^2} = 1 - \frac{1}{1 + x^2}$

$\therefore 0 \le \frac{x^2}{1 + x^2} \lt 1$

$\Rightarrow 0 \le \sin^{-1}\left(\frac{x^2}{1 + x^2}\right) \lt \frac{\pi}{2}$

$\Rightarrow 0 \le 4\sin^{-1}\left(\frac{x^2}{1 + x^2}\right) \lt 2\pi$


---

## Q5 · Probability · OK · PDF page 3

The random variable X follows binomial distribution $B(n, p)$, for which the difference of the mean and the variance is 1. If $2P(X = 2) = 3P(X = 1)$, then $n^2 P(X > 1)$ is equal to

- **(A)** 15
- **(B)** 16
- **(C)** 11 ✅
- **(D)** 12

**Answer:** C

**Solution:**

$np - npq = 1$ and

$2 \times {}^nC_2 P^2 (1 - P)^{n-2} = 3 \times {}^nC_1 P (1 - P)^{n-1}$

$\Rightarrow np^2 = 1$

$\Rightarrow p = \frac{1}{2}, n = 4$

$= n^2 (P(X > 1)) = 16\left(1 - {}^4C_0\left(\frac{1}{2}\right)^4 - {}^4C_1\left(\frac{1}{2}\right)^4\right) = 16\left(1 - \frac{5}{16}\right) = 11$


---

## Q6 · Conic Sections · OK · PDF page 4

Let the centre of a circle C be $(\alpha, \beta)$ and its radius $r \lt 8$. Let $3x + 4y = 24$ and $3x - 4y = 32$ be two tangents and $4x + 3y = 1$ be a normal to C. Then $(\alpha - \beta + r)$ is equal to

- **(A)** 9
- **(B)** 7 ✅
- **(C)** 6
- **(D)** 5

**Answer:** B

**Solution:**

$(\alpha, \beta)$ is centre &amp; $3x + 4y = 24$ &amp; $3x - 4y = 32$ are tangents

$\therefore \left|\frac{3\alpha + 4\beta - 24}{5}\right| = \left|\frac{3\alpha - 4\beta - 32}{5}\right|$

$3\alpha + 4\beta - 24 = \pm(3\alpha - 4\beta - 32)$

(+) sign: $8\beta + 8 = 0$, $\beta = -1$

($-$) sign: $6\alpha = 56$, $\alpha = \frac{28}{3}$

$\therefore 4x + 3y = 1$ is normal $\therefore 4\alpha + 3\beta = 1$

$\beta = -1$ then $\alpha = 1$ $\therefore C(1, -1)$

$\alpha = \frac{28}{3}$ then $\frac{112}{3} - 1 - 3\beta \Rightarrow \beta = -\frac{109}{9}$

$C\left(\frac{28}{3}, \frac{-109}{9}\right)$

$C(1, -1)$ then $r = \left|\frac{3 - 4 - 24}{5}\right| = 5$

$C\left(\frac{28}{3}, \frac{-109}{9}\right)$ then $r = \left|\frac{\frac{84}{3} - \frac{436}{9} - 2}{5}\right| > 5$

$\therefore C(\alpha, \beta) = C(1, -1)$, $\gamma = 5$ $\therefore \alpha - \beta + r = 7$ Ans.


---

## Q7 · Sequences and Series · OK · PDF page 4

Let $a_1, a_2, a_3 \ldots\ldots$ be a G.P. of increasing positive numbers. Let the sum of its $6^{th}$ and $8^{th}$ terms be 2 and the product of its $3^{rd}$ and $5^{th}$ terms be $\frac{1}{9}$. Then $6(a_2 + a_4)(a_4 + a_6)$ is equal to

- **(A)** $3\sqrt{3}$
- **(B)** 2
- **(C)** $2\sqrt{2}$
- **(D)** 3 ✅

**Answer:** D

**Solution:**

$a_6 + a_8 = 2 \Rightarrow ar^5 + ar^7 = 2$

&amp; $a_3 \cdot a_5 = \frac{1}{9} \Rightarrow a^2 \cdot r^2 \cdot r^4 = \frac{1}{9}$

$\Rightarrow ar^3 = \frac{1}{3}$

by (1): $\frac{1}{3}r^2 + \frac{1}{3}r^4 = 2$

$r^2 + r^4 = 6 \Rightarrow r^4 + r^2 - 6 = 0$

$\Rightarrow (r^2 + 3)(r^2 - 2) = 0$

$\Rightarrow r^2 = 2$ $\therefore ar \cdot 2 = \frac{1}{3} \Rightarrow ar = \frac{1}{6}$

Now $6(a_2 + a_4)(a_4 + a_6) = 6(ar + ar^3)(ar^3 + ar^5)$

$= 6\left(\frac{1}{6} + \frac{1}{3}\right)\left(\frac{1}{3} + \frac{1}{3} \cdot 2\right) = 6 \cdot \frac{1 + 2}{6} \cdot \frac{1 + 2}{3}$

$= 3$


---

## Q8 · Application of Integrals · OK · PDF page 5

The area of the region $\lbrace(x, y) : x^2 \le y \le |x^2 - 4|, y \le 1\rbrace$ is

- **(A)** $\frac{3}{4}(4\sqrt{2} + 1)$
- **(B)** $\frac{4}{3}(4\sqrt{2} - 1)$ ✅
- **(C)** $\frac{3}{4}(4\sqrt{2} - 1)$
- **(D)** $\frac{4}{3}(4\sqrt{2} + 1)$

**Answer:** B

**Solution:**

<img src="images/jeemain-2023-04-13-s2-mat-q8/1.png" alt="Graph of the parabola y = x^2 and the curve y = |x^2 - 4| with the line y = 1 drawn, and the points x = 1 and x = root 2 marked on the x-axis">

$A = 2\left(\int_0^1 (3 - x^2)\,dx + \int_1^{\sqrt{2}} (4 - 2x^2)\,dx\right) = 2\left(\left(3x - \frac{x^3}{3}\right)_0^1 + \left(4x - \frac{2x^3}{3}\right)_1^{\sqrt{2}}\right)$

$= 2\left(3 - \frac{1}{3} + \left(4\sqrt{2} - \frac{4\sqrt{2}}{3} - 4 + \frac{2}{3}\right)\right) = 2\left(\frac{-2}{3} + \frac{2}{3}(4\sqrt{2})\right) = \frac{4(4\sqrt{2} - 1)}{3}$


---

## Q9 · Three Dimensional Geometry · OK · PDF page 5

The line, that is coplanar to the line $\frac{x + 3}{-3} = \frac{y - 1}{1} = \frac{z - 5}{5}$ is

- **(A)** $\frac{x + 1}{-1} = \frac{y - 2}{2} = \frac{z - 5}{4}$
- **(B)** $\frac{x + 1}{-1} = \frac{y - 2}{2} = \frac{z - 5}{5}$ ✅
- **(C)** $\frac{x - 1}{-1} = \frac{y - 2}{2} = \frac{z - 5}{5}$
- **(D)** $\frac{x + 1}{1} = \frac{y - 2}{2} = \frac{z - 5}{5}$

**Answer:** B

**Solution:**

Check by option

option (2) $\Rightarrow \begin{vmatrix} -3 + 1 & 1 - 2 & 5 - 5 \\ -3 & 1 & 5 \\ -1 & 2 & 5 \end{vmatrix} = \begin{vmatrix} -2 & -1 & 0 \\ -3 & 1 & 5 \\ -1 & 2 & 5 \end{vmatrix}$

$= \begin{vmatrix} -2 & -1 & 0 \\ -2 & -1 & 0 \\ -1 & 2 & 5 \end{vmatrix} = 0$

$\therefore$ option (2) is correct


---

## Q10 · Three Dimensional Geometry · OK · PDF page 6

The plane, passing through the points $(0, -1, 2)$ and $(-1, 2, 1)$ and parallel to the line passing through $(5, 1, -7)$ and $(1, -1, -1)$, also passes through the point

- **(A)** (2, 0, 1)
- **(B)** (1, -2, 1)
- **(C)** (0, 5, -2)
- **(D)** (-2, 5, 0) ✅

**Answer:** D

**Solution:**

Any plane passing through $(0, -1, 2)$ is $a(x - 0) + b(y + 1) + c(z - 2) = 0$ ... (1)

It also passes through $(-1, 2, 1)$

$\therefore -a + 3b - c = 0$

$a - 3b + c = 0$ ... (2)

Dr's of line joining points $A(5, 1, -7)$ &amp; $B(1, -1, -1)$ are $4, 2, -6$

Plane (1) $\parallel$ to AB $\therefore 4a + 2b - 6c = 0$

$\Rightarrow 2a + b - 3c = 0$ ... (3)

$a - 3b + c = 0$ ... (2)

$\Rightarrow \frac{a}{1 - 9} = \frac{b}{-3 - 2} = \frac{c}{-6 - 1}$

$\Rightarrow \frac{a}{8} = \frac{b}{5} = \frac{c}{7}$

$\therefore$ Required plane is $8x + 5y + 7z = 9$

Clearly $(-2, 5, 0)$ satisfying the plane so Ans. (4)


---

## Q11 · Limits and Derivatives · OK · PDF page 6

If $\lim_{x \to 0} \frac{e^{ax} - \cos(bx) - \frac{cxe^{-cx}}{2}}{1 - \cos(2x)} = 17$, then $5a^2 + b^2$ is equal to

- **(A)** 72
- **(B)** 64
- **(C)** 76
- **(D)** 68 ✅

**Answer:** D

**Solution:**

$\lim_{x \to 0} \frac{e^{ax} - \cos(bx) - \frac{cxe^{-cx}}{2}}{1 - \cos(2x)} = 17$,

by L-H rule

$\lim_{x \to 0} \frac{ae^{ax} + b\sin bx - \frac{c}{2}\left(e^{-cx} - xe^{-cx} \cdot c\right)}{2\sin 2x} = 17$

$a - \frac{c}{2} = 0$

$\lim_{x \to 0} \frac{a^2 e^{ax} + b^2 \cos bx + \frac{c^2}{2}e^{-cx} + \frac{c^2}{2}\left(e^{-cx} - xce^{-cx}\right)}{4\cos 2x} = 17$

$\frac{a^2 + b^2 + \frac{c^2}{2} + \frac{c^2}{2}}{4} = 17$

$\Rightarrow a^2 + b^2 + 4a^2 = 68$

$\Rightarrow 5a^2 + b^2 = 68$


---

## Q12 · Vector Algebra · OK · PDF page 7

Let for a triangle ABC,

$\overrightarrow{AB} = -2\hat{i} + \hat{j} + 3\hat{k}$

$\overrightarrow{CB} = \alpha\hat{i} + \beta\hat{j} + \gamma\hat{k}$

$\overrightarrow{CA} = 4\hat{i} + 3\hat{j} + \delta\hat{k}$

if $\delta > 0$ and the area of the triangle ABC is $5\sqrt{6}$, then $\overrightarrow{CB} \cdot \overrightarrow{CA}$ is equal to

- **(A)** 120
- **(B)** 54
- **(C)** 60 ✅
- **(D)** 108

**Answer:** C

**Solution:**

Ar of $\Delta ABC = \frac{1}{2}\left|\overrightarrow{CB} \times \overrightarrow{CA}\right| = 5\sqrt{6}$

$\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec{O}$

$\Rightarrow -2i + j + 3k - \alpha i - \beta j - \gamma k + 4i + 3j + \delta k = \vec{O}$

$\Rightarrow -2 - \alpha + 4 = 0 \Rightarrow \alpha = 2$

$1 - \beta + 3 = 0 \Rightarrow \beta = 4$

$3 - \gamma + \delta = 0 \Rightarrow \gamma = 3 + \delta$

Now $\overrightarrow{CB} \times \overrightarrow{CA} = \begin{vmatrix} i & j & k \\ 2 & 4 & 3 + \delta \\ 4 & 3 & \delta \end{vmatrix}$

$= (\delta - 9)i + (2\delta + 12)j - 10k$

$(\delta - 9)^2 + (2\delta + 12)^2 + 100 = 600$

$\therefore 5\delta^2 + 30\delta - 275 = 0$

$\delta^2 + 6\delta - 55 = 0$

$(\delta + 11)(\delta - 5) = 0 \Rightarrow \delta = 5$

Now $\overrightarrow{CB} \cdot \overrightarrow{CA} = (2i + 4j + 8k) \cdot (4i + 3j + 5k)$

$= 8 + 12 + 40 = 60$ Ans.


---

## Q13 · Determinants · OK · PDF page 7

If the system of equations

$2x + y - z = 5$

$2x - 5y + \lambda z = \mu$

$x + 2y - 5z = 7$

has infinitely many solutions, then $(\lambda + \mu)^2 + (\lambda - \mu)^2$ is equal to

- **(A)** 912
- **(B)** 916 ✅
- **(C)** 904
- **(D)** 920

**Answer:** B

**Solution:**

$2x + y - z = 5$

$2x - 5y + \lambda z = \mu$

$x + 2y - 5z = 7$

for infinite solution $D = D_1 = D_2 = D_3 = 0$

$D = \begin{vmatrix} 2 & 1 & -1 \\ 2 & -5 & \lambda \\ 1 & 2 & -5 \end{vmatrix} = 0$

$2(25 - 2\lambda) - (-10 - \lambda) - 1(4 + 5) = 0$

$50 - 4\lambda + 10 + \lambda - 9 = 0 \Rightarrow \lambda = 17$

$D_1 = \begin{vmatrix} 5 & 1 & -1 \\ \mu & -5 & 17 \\ 7 & 2 & -5 \end{vmatrix} = 0$

$5(25 - 34) - \mu(-5 + 2) + 7(17 - 5) = 0$

$-45 + 3\mu + 84 = 0 \Rightarrow \mu = -13$

Now $(\lambda + \mu)^2 + (\lambda - \mu)^2 = (17 - 13)^2 + (17 + 13)^2$

$= 16 + 900 = 916$


---

## Q14 · Complex Numbers and Quadratic Equations · OK · PDF page 8

let $S = \lbrace z \in C : \bar{z} = i\left(z^2 + \mathrm{Re}(\bar{z})\right)\rbrace$. Then $\sum_{z \in S} |z|^2$ is equal to

- **(A)** 4 ✅
- **(B)** $\frac{7}{2}$
- **(C)** $\frac{5}{2}$
- **(D)** 3

**Answer:** A

**Solution:**

Let $Z = x + iy$

$x - iy = i(x^2 - y^2 + (2xy)i + x)$

$= (-2xy) + i(x^2 + x - y^2)$

$x = -2xy$ -------- (1)

$x(1 + 2y) = 0$

$x = 0, y = -\frac{1}{2}$

$-y = x^2 + x - y^2$ --------- (2)

If $x = 0$, $y^2 - y = x^2 + x \Rightarrow y = 0, 1$

If $y = -\frac{1}{2}$, $\frac{1}{4} + \frac{1}{2} = x^2 + x \Rightarrow x^2 + x - \frac{3}{4} = 0$

$x = \frac{1}{2}, -\frac{3}{2}$

Possible $Z = 0 + i\,0,\ 0 + i,\ \frac{1}{2} - \frac{i}{2},\ -\frac{3}{2} - \frac{i}{2}$

$|z|^2 = 0, 1, \frac{1}{2}, \frac{10}{4}$

Sum of values of $|z|^2 = 1 + \frac{1}{2} + \frac{10}{4} = 1 + 3 = 4$


---

## Q15 · Binomial Theorem · OK · PDF page 8

The coefficient of $x^5$ in the expansion of $\left(2x^3 - \frac{1}{3x^2}\right)^5$ is .

- **(A)** $\frac{26}{3}$
- **(B)** $\frac{80}{9}$ ✅
- **(C)** 8
- **(D)** 9

**Answer:** B

**Solution:**

$T_{r+1} = {}^5C_r (2x^3)^{5-r}\left(\frac{-1}{3x^2}\right)^r$

Power of $x = 15 - 3r - 2r = 5 \Rightarrow r = 2$

coefficient $= {}^5C_2 (2^3)\left(\frac{1}{9}\right) = \frac{80}{9}$


---

## Q16 · Integrals · OK · PDF page 9

The value of $\dfrac{e^{-\frac{\pi}{4}} + \displaystyle\int_0^{\frac{\pi}{4}} e^{-x}(\tan^{50} x)\,dx}{\displaystyle\int_0^{\frac{\pi}{4}} e^{-x}\left(\tan^{49} x + \tan^{51} x\right)dx}$ is

- **(A)** 25
- **(B)** 49
- **(C)** 50 ✅
- **(D)** 51

**Answer:** C

**Solution:**

$\dfrac{e^{-\pi/4} + \int_0^{\pi/4} e^{-x}(\tan^{50} x)\,dx}{\int_0^{\pi/4} e^{-x}(\tan^{49} x \sec^2 x)\,dx} = \dfrac{e^{-\pi/4} + \int_0^{\pi/4} e^{-x}(\tan^{50} x)\,dx}{\left(\frac{e^{-x}\tan^{50} x}{50}\right)_0^{\pi/4} + \int_0^{\pi/4} \frac{e^{-x}\tan^{50} x}{50}\,dx} = 50$


---

## Q17 · Three Dimensional Geometry · OK · PDF page 9

Let N be the foot of perpendicular from the point $P(1, -2, 3)$ on the line passing through the point $(4, 5, 8)$ and $(1, -7, 5)$. Then the distance of N from the plane $2x - 2y + z + 5 = 0$ is

- **(A)** 6
- **(B)** 9
- **(C)** 8
- **(D)** 7 ✅

**Answer:** D

**Solution:**

$N \equiv \left(\frac{\lambda + 4}{\lambda + 1}, \frac{-7\lambda + 5}{\lambda + 1}, \frac{5\lambda + 8}{\lambda + 1}\right)$

Dr's of $AN = \frac{3}{\lambda + 1}, \frac{-5\lambda + 7}{\lambda + 1}, \frac{2\lambda + 5}{\lambda + 1}$

Dr's of $BC = 3, 12, 3$

$\because AN \perp BC$

$\frac{9}{\lambda + 1} + \frac{12(-5\lambda + 7)}{\lambda + 1} + \frac{3(2\lambda + 5)}{\lambda + 1} = 0$

$-54\lambda + 108 = 0$

$N(2, -3, 6)$

Perpendicular distance of N from $2x - 2y + z + 5 = 0$ is

$\left|\frac{4 + 6 + 6 + 5}{\sqrt{4 + 4 + 1}}\right| = \frac{21}{3} = 7$


---

## Q18 · Vector Algebra · OK · PDF page 9

Let $|\vec{a}| = 2$, $|\vec{b}| = 3$ and the angle between the vectors $\vec{a}$ and $\vec{b}$ be $\frac{\pi}{4}$. Then $\left|(\vec{a} + 2\vec{b}) \times (2\vec{a} - 3\vec{b})\right|^2$ is equal to

- **(A)** 441
- **(B)** 882 ✅
- **(C)** 841
- **(D)** 482

**Answer:** B

**Solution:**

$|\vec{a}| = 2,\ |\vec{b}| = 3,\ \vec{a} \wedge \vec{b} = \frac{\pi}{4}$

Now $\left|(\vec{a} + 2\vec{b}) \times (2\vec{a} - 3\vec{b})\right|^2 = \left|2\vec{a} \times \vec{a} - 3\vec{a} \times \vec{b} + 4\vec{b} \times \vec{a} - 6\vec{b} \times \vec{b}\right|^2$

$\left|7(\vec{a} \times \vec{b})\right|^2 = 49|\vec{a}|^2|\vec{b}|^2 \sin^2\frac{\pi}{4} = 49 \cdot 4 \cdot 9 \cdot \frac{1}{2} = 882$


---

## Q19 · Complex Numbers and Quadratic Equations · OK · PDF page 10

Let $\alpha, \beta$ be the roots of the equation $x^2 - \sqrt{2}x + 2 = 0$. Then $\alpha^{14} + \beta^{14}$ is equal to

- **(A)** $-64$
- **(B)** $-128$ ✅
- **(C)** $-128\sqrt{2}$
- **(D)** $-64\sqrt{2}$

**Answer:** B

**Solution:**

$\therefore \alpha + \beta = \sqrt{2}$, $\alpha\beta = 2$

$\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = -2$

$\alpha^4 + \beta^4 = (\alpha^2 + \beta^2)^2 - 2(\alpha\beta)^2 = 4 - 8 = -4$

$\alpha^8 + \beta^8 = (\alpha^4 + \beta^4)^2 - 2(\alpha\beta)^4 = 16 - 2 = -16$

$\alpha^6 + \beta^6 = (\alpha^2 + \beta^2)(\alpha^4 + \beta^4) - (\alpha\beta)^2(\alpha^2 + \beta^2) = -2(-4 - 4) = 16$

$\alpha^{14} + \beta^{14} = (\alpha^8 + \beta^8)(\alpha^6 + \beta^6) - (\alpha\beta)^6(\alpha^2 + \beta^2)$

$= (-16)(16) - 2^6 \cdot (-2)$

$= -256 + 8 \cdot 16$

$= 8 \times 16 = -128$


---

## Q20 · Permutations and Combinations · OK · PDF page 10

All words, with or without meaning, are made using all the letters of the word \"MONDAY\". These words are written as in a dictionary with serial numbers. The serial number of the word \"MONDAY\" is

- **(A)** 324
- **(B)** 326
- **(C)** 327 ✅
- **(D)** 328

**Answer:** C

**Solution:**

given :- MONDAY

A, D, M, N, O, Y

A $-$ $5! = 120$

D $\quad 5! = 120$

MA $\quad 4! = 24$

MD $\quad 4! = 24$

MN $\quad 4! = 24$

MOA $\quad 3! = 6$

MOD $\quad 3! = 6$

MONA $\quad 2! = 2$

MONDAY $\quad = 1$

Total $= 327$


---

## Q21 · Binomial Theorem · OK · PDF page 10

The remainder, when $7^{103}$ is divided by 17, is


**Answer:** 12 (± 0)

**Solution:**

$7^{103} = 7 \cdot (49)^{51} = 7 \cdot (51 - 2)^{51}$

$= 7(51\lambda - 2^{51}) = 17k - 7 \cdot 5^{51}$

$= 17k - 56(17 - 1)^{12}$

$= 17k - 56(17\lambda + 1)$

$= 17m - 51 - 17 + 12$

So Remainder 12


---

## Q22 · Relations and Functions · OK · PDF page 11

Let $[\alpha]$ denote the greatest integer $\le \alpha$. Then $[\sqrt{1}] + [\sqrt{2}] + [\sqrt{3}] + \cdots + [\sqrt{120}]$ is equal to \_\_\_\_\_ .


**Answer:** 825 (± 0)

**Solution:**

If $x \in [n^2, (n + 1)^2)$ then $[\sqrt{x}] = n$

required value $= \sum_{r=1}^{10}\left((r + 1)^2 - r^2\right)r = \sum_{r=1}^{10}(2r^2 + r)$

$= 2\frac{10 \cdot 11 \cdot 21}{6} + \frac{10 \cdot 11}{2} = 770 + 55 = 825$


---

## Q23 · Statistics · OK · PDF page 11

The mean and standard deviation of the marks of 10 students were found to be 50 and 12 respectively. Later, it was observed that two marks 20 and 25 were wrongly read as 45 and 50 respectively. Then the correct variance is \_\_\_\_\_\_ .


**Answer:** 269 (± 0)

**Solution:**

$\bar{x} = \frac{\sum_{i=1}^{10} x_i}{10} = 50$

$\therefore \sum x_i = 500$

correct sum $= \sum x_i - (45 + 50) + (20 + 25) = 450$

$\sigma^2 = \frac{\sum x^2}{10} - \bar{x}^2$

$\Rightarrow 144 = \frac{\sum x^2}{10} - 2500$

$\Rightarrow \sum x^2 = 10 \times 2644 = 26440$

$\therefore$ correct $\sum x^2 = \sum x^2 - (45^2 + 50^2) + (20^2 + 25^2)$

$= 26440 - (2025 + 2500) + (400 + 625)$

$= 22940$

correct variance $= \frac{\sum x^2}{n} - \left(\frac{\sum x}{n}\right)^2$

$= \frac{22940}{10} - \left(\frac{450}{10}\right)^2$

$= 2294 - 2025$

$= 269$


---

## Q24 · Differential Equations · OK · PDF page 12

If $y = y(x)$ is the solution of the differential equation $\frac{dy}{dx} + \frac{4x}{(x^2 - 1)}y = \frac{x + 2}{(x^2 - 1)^{5/2}}$, $x > 1$ such that $y(2) = \frac{2}{9}\log_e(2 + \sqrt{3})$ and $y(\sqrt{2}) = \alpha\log_e(\sqrt{\alpha} + \beta) + \beta - \sqrt{\gamma}$, $\alpha, \beta, \gamma \in N$, then $\alpha\beta\gamma$ is equal to \_\_\_\_\_\_ .


**Answer:** 6 (± 0)

**Solution:**

$\frac{dy}{dx} + \frac{4x}{(x^2 - 1)}y = \frac{x + 2}{(x^2 - 1)^{5/2}}$, $x > 1$ which is linear in y

I.f. $e^{\int \frac{4x}{x^2 - 1}dx} = e^{2\ln(x^2 - 1)} = (x^2 - 1)^2$

Solution is $y \cdot (x^2 - 1)^2 = \int \frac{x + 2}{(x^2 - 1)^{5/2}}(x^2 - 1)^2 dx + c$

$\Rightarrow y(x^2 - 1)^2 = \int \frac{x + 2}{\sqrt{x^2 - 1}}dx + c$

$\Rightarrow y(x^2 - 1)^2 = \sqrt{x^2 - 1} + 2\ln\left(x + \sqrt{x^2 - 1}\right) + c$

$\therefore y(2) = \frac{2}{9}\ln(2 + \sqrt{3})$

$\therefore \frac{2}{9}\ln(2 + \sqrt{3}) \cdot 9 = \sqrt{3} + 2\ln(2 + \sqrt{3}) + c$

$c = -\sqrt{3}$

$\therefore y(x^2 - 1)^2 = \sqrt{x^2 - 1} + 2\ln\left(x + \sqrt{x^2 - 1}\right) - \sqrt{3}$

Put $x = \sqrt{2}$

$\therefore y(\sqrt{2}) \cdot 1 = 1 + 2\ln(\sqrt{2} + 1) - \sqrt{3}$

$y(\sqrt{2}) = 2\ln(\sqrt{2} + 1) + 1 - \sqrt{3}$

$= \alpha\ln(\sqrt{\alpha} + \beta) + \beta - \sqrt{\gamma}$

$\alpha = 2, \beta = 1, \gamma = 3$ $\therefore \alpha \cdot \beta \cdot \gamma = 6$ Ans.


---

## Q25 · Integrals · OK · PDF page 12

Let $f_n = \int_0^{\frac{\pi}{2}}\left(\sum_{k=1}^{n}\sin^{k-1}x\right)\left(\sum_{k=1}^{n}(2k - 1)\sin^{k-1}x\right)\cos x\,dx$, $n \in N$. Then $f_{21} - f_{20}$ is equal to


**Answer:** 41 (± 0)

**Solution:**

$f_n = \int_0^{\frac{\pi}{2}}\left(\sum_{k=1}^{n}\sin^{k-1}x\right)\left(\sum_{k=1}^{n}(2k - 1)\sin^{k-1}x\right)\cos x\,dx$

Let $\sin x = t$ $\therefore \cos x\,dx = dt$

$f_n = \int_0^1\left(\sum_{k=1}^{n}t^{k-1}\right)\left(\sum_{k=1}^{n}(2k - 1)t^{k-1}\right)dt$

$= 2\int_0^1\left(\sum_{k=1}^{n}t^{\frac{2k-1}{2}}\right)\left(\sum_{k=1}^{n}\frac{(2k - 1)}{2}t^{\frac{2k-3}{2}}\right)dt$

Let $\sum_{k=1}^{n}t^{\frac{2k-1}{2}} = y$ $\therefore \left(\sum_{k=1}^{n}\frac{(2k - 1)}{2}t^{\frac{2k-3}{2}}\right)dt = dy$

$= 2\int_0^n y\,dy = 2 \cdot \frac{n^2}{2} = n^2$

$\therefore f_{21} - f_{20} = 21^2 - 20^2 = 21 + 20 = 41$ Ans.


---

## Q26 · Relations and Functions · OK · PDF page 13

Let $A = \lbrace -4, -3, -2, 0, 1, 3, 4\rbrace$ and $R = \lbrace(a, b) \in A \times A : b = |a|$ or $b^2 = a + 1\rbrace$ be a relation on A. then the minimum number of elements, that must be added to the relation R so that it becomes reflexive and symmetric, is


**Answer:** 7 (± 0)

**Solution:**

$A = \lbrace -4, -3, -2, 0, 1, 3, 4\rbrace$

$R = \lbrace(a, b) \in A \times A : b = |a|$ or $b^2 = a + 1\rbrace$

$= \lbrace(-4, 4), (-3, 3), (0, 0), (1, 1), (3, 3), (4, 4), (0, 1), (3, -2)\rbrace$

For reflexive relation $(-4, -4)$, $(-3, -3)$, $(-2, -2)$ must be added

For symmetric relation $(4, -4)$, $(3, -3)$, $(1, 0)$, $(-2, 3)$ must be added

$\therefore$ Total number of elements $= 7$


---

## Q27 · Inverse Trigonometric Functions · OK · PDF page 13

For $x \in (-1, 1]$, then number of solution of the equation $\sin^{-1}x = 2\tan^{-1}x$ is equal to


**Answer:** 2 (± 0)

**Solution:**

Number of solution $= 2$

Alternate method

$\sin^{-1}x = \sin^{-1}\frac{2x}{1 + x^2}$ $\forall x \in (-1, 1]$

$x = \frac{2x}{1 + x^2}$

$x = 0, 1$


---

## Q28 · Sequences and Series · OK · PDF page 13

Let $f(x) = \sum_{k=1}^{10} k x^k$, $x \in R$. If $2f(2) + f'(2) = 119(2)^n + 1$ then n is equal to


**Answer:** 10 (± 0)

**Solution:**

$f(x) = \sum_{k=1}^{10} kx^k$, $x \in R$. $2f(2) + f'(2) = 119(2)^n + 1$

$f(x) = x + 2x^2 + 3x^3 + \ldots\ldots + 10x^{10}$ (A.G.P.)

$\Rightarrow f(x) = \frac{x(1 - x^{10})}{(1 - x)^2} - \frac{10x^{11}}{1 - x}$ ... (1)

$f'(x) = \frac{(1 - x)^2(1 - 11x^{10}) + (x - x^{11})2(1 - x)}{(1 - x)^4} - \frac{10\left((1 - x)11x^{10} + x^{11}\right)}{(1 - x)^2}$ ... (2)

$\therefore f(2) = 2(1 - 2^{10}) + 20 \cdot 2^{10}$

$f'(2) = 83 \cdot 2^{10} - 3$

$\therefore 2f(2) + f'(2) = 119 \cdot 2^{10} + 1$

$\therefore n = 10$ Ans.


---

## Q29 · Permutations and Combinations · OK · PDF page 14

Total numbers of 3-digit numbers that are divisible by 6 and can be formed by using the digits 1, 2, 3, 4, 5 with repetition, is


**Answer:** 16 (± 0)

**Solution:**

Case-1: Unit digit is 2

(i) the first two digits: 2 ways $\times$ 2 ways $= 4$

(ii) the first two digits: 2 ways $\times$ 2 ways $= 4$

Case-2: Unit digit is 4

(i) the first two digits: 2 ways $\times$ 2 ways $= 4$

(ii) the first two digits: 2 ways $\times$ 2 ways $= 4$

Total number $= 16$


---

## Q30 · Conic Sections · OK · PDF page 14

The foci of hyperbola are $(\pm 2, 0)$ and its eccentricity is $\frac{3}{2}$. A tangent, perpendicular to the line $2x + 3y = 6$, is drawn at a point in the first quadrant on the hyperbola. If the intercepts made by the tangent on the x- and y-axes are a and b respectively, then $|6a| + |5b|$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 12 (± 0)

**Solution:**

$S(\pm 2, 0)$ $\quad e = \frac{3}{2}$

$ae = 2$, $\therefore a = \frac{4}{3}$, $b^2 = a^2(e^2 - 1)$

$b^2 = \frac{16}{9}\left(\frac{9}{4} - 1\right) = \frac{16}{9} \times \frac{5}{4}$

$b^2 = \frac{20}{9}$

$\therefore$ Hyperbola is $\frac{9x^2}{16} - \frac{9y^2}{20} = 1$

Line $\perp$ to $2x + 3y = 6$ is

$3x - 2y + \lambda = 0$

$2y = 3x + \lambda \Rightarrow y = \frac{3}{2}x + \frac{\lambda}{2}$

Condition of tangency

$\frac{\lambda^2}{4} = \frac{16}{9} \cdot \frac{9}{4} - \frac{20}{9} = \frac{16}{9}$

$\lambda^2 = \frac{64}{9} = \lambda = \pm\frac{8}{3}$

$\therefore$ Tangent line is $3x - 2y \pm \frac{8}{3} = 0$

$y = 0$ then $a = \pm\frac{8}{9}$

$x = 0$ then $-b = \pm\frac{4}{3}$

Now $|6a| + |5b| = \frac{16}{3} + \frac{20}{3} = \frac{36}{3} = 12$
