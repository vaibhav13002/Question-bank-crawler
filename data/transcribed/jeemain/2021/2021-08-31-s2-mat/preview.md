# 31 Aug 2021 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-08-31-s2/resonance_Mathematics.pdf`


---

## Q1 · Conic Sections · OK · PDF page 2

The locus of mid-points of the line segments joining $(-3, -5)$ and the points on the ellipse $\frac{x^2}{4} + \frac{y^2}{9} = 1$ is

- **(A)** $9x^2 + 4y^2 + 18x + 8y + 145 = 0$
- **(B)** $36x^2 + 16y^2 + 108x + 80y + 145 = 0$ ✅
- **(C)** $36x^2 + 16y^2 + 90x + 56y + 145 = 0$
- **(D)** $36x^2 + 16y^2 + 72x + 32y + 145 = 0$

**Answer:** B

**Solution:**

Let points on the ellipse be $(2\sin\theta, 3\cos\theta)$ and the mid point of the line segment joining $(-3, -5)$ and $(2\sin\theta, 3\cos\theta)$ be $(h, k)$

then $\frac{2\sin\theta - 3}{2} = h$, $\frac{3\cos\theta - 5}{2} = k$

$2\sin\theta = 2h + 3$, $3\cos\theta = 2k + 5$

$\sin\theta = \frac{2h + 3}{2}$, $\cos\theta = \frac{2k + 5}{3}$

$\therefore \sin^2\theta + \cos^2\theta = 1$

$\Rightarrow \left(\frac{2h + 3}{2}\right)^2 + \left(\frac{2k + 5}{3}\right)^2 = 1$

$\Rightarrow \frac{1}{4}[4h^2 + 9 + 12h] + \frac{1}{9}[4k^2 + 25 + 20k] = 1$

$\Rightarrow 36h^2 + 16k^2 + 108h + 80k + 145 = 0$

So, locus will be

$36x^2 + 16y^2 + 108x + 80y + 145 = 0$


---

## Q2 · Sequences and Series · OK · PDF page 2

Let $a_1, a_2, a_3, \ldots$ be an A.P. If $\frac{a_1 + a_2 + \ldots + a_{10}}{a_1 + a_2 + \ldots + a_p} = \frac{100}{p^2}$, $p \ne 10$, then $\frac{a_{11}}{a_{10}}$ is equal to

- **(A)** $\frac{21}{19}$ ✅
- **(B)** $\frac{100}{121}$
- **(C)** $\frac{19}{21}$
- **(D)** $\frac{121}{100}$

**Answer:** A

**Solution:**

$\frac{S_{10}}{S_p} = \frac{100}{p^2} \Rightarrow S_p = \frac{S_{10} \cdot p^2}{100}$

$\frac{a_{11}}{a_{10}} = \frac{S_{11} - S_{10}}{S_{10} - S_9} = \frac{S_{10} \cdot \frac{121}{100} - S_{10}}{S_{10} - \frac{S_{10} \cdot 81}{100}} = \frac{21}{19}$


---

## Q3 · Differential Equations · OK · PDF page 3

If $y\frac{dy}{dx} = x\left[\frac{y^2}{x^2} + \frac{\phi\left(\frac{y^2}{x^2}\right)}{\phi'\left(\frac{y^2}{x^2}\right)}\right]$, $x \gt 0$, $\phi \gt 0$ and $y(1) = -1$, then $\phi\left(\frac{y^2}{4}\right)$ is equal to

- **(A)** $4\phi(1)$ ✅
- **(B)** $4\phi(2)$
- **(C)** $2\phi(1)$
- **(D)** $\phi(1)$

**Answer:** A

> ⚠️ The working's last step says x = 3 where it should be x = 2 (so that x^2 = 4 gives y^2/4); the answer is unaffected.

**Solution:**

$\frac{y}{x}\frac{dy}{dx} = \left[\frac{y^2}{x^2} + \frac{\phi\left(\frac{y^2}{x^2}\right)}{\phi'\left(\frac{y^2}{x^2}\right)}\right]$, Let $\frac{y}{x} = t$

$y = xt$

$\frac{dy}{dx} = t + x\frac{dt}{dx}$

$t\left(t + x\frac{dt}{dx}\right) = \left(t^2 + \frac{\phi(t^2)}{\phi'(t^2)}\right)$

$xt\frac{dt}{dx} = \frac{\phi(t^2)}{\phi'(t^2)}$

$\Rightarrow \frac{t \cdot \phi'(t^2)}{\phi(t^2)}dt = \frac{1}{x}dx$

Integrating both sides

$\int\frac{t \cdot \phi'(t^2)}{\phi(t^2)}dt = \int\frac{1}{x}dx$

Let $\phi(t^2) = p$

$\phi'(t^2) \cdot 2t\,dt = dp$

$\Rightarrow \frac{1}{2}\int\frac{1}{p}dp = \int\frac{1}{x}dx \Rightarrow \frac{1}{2}\ln p = \ln x + C$

$\frac{1}{2}\ln\phi(t^2) = \ln x + C \Rightarrow \frac{1}{2}\ln\left(\phi\left(\frac{y^2}{x^2}\right)\right) = \ln x + C$

If $x = 1,\ y = -1$ then $C = \frac{1}{2}\ln(\phi(1)) \Rightarrow \frac{1}{2}\ln\left(\phi\left(\frac{y^2}{x^2}\right)\right) = \ln x + \frac{1}{2}\ln(\phi(1))$

If $x = 3$ then $\ln\left(\phi\left(\frac{y^2}{4}\right)\right) = \ln 4 + \ln(\phi(1))$

So, $\phi\left(\frac{y^2}{4}\right) = 4\phi(1)$


---

## Q4 · Sets · OK · PDF page 4

Negation of the statement $(p \vee r) \Rightarrow (q \vee r)$ is

- **(A)** $p \wedge {\sim}q \wedge {\sim}r$ ✅
- **(B)** ${\sim}p \wedge q \wedge r$
- **(C)** $p \wedge q \wedge r$
- **(D)** ${\sim}p \wedge q \wedge {\sim}r$

**Answer:** A

**Solution:**

$\equiv {\sim}((p \vee r) \to (q \vee r))$

$\equiv (p \vee r) \wedge ({\sim}(q \vee r))$

$\equiv (p \vee r) \wedge ({\sim}q \wedge {\sim}r)$

$\equiv ((p \vee r) \wedge {\sim}r) \wedge ({\sim}q)$

$\equiv ((p \wedge {\sim}r) \vee (r \wedge {\sim}r)) \wedge ({\sim}q)$

$\equiv ((p \wedge {\sim}r) \vee f) \wedge ({\sim}q)$

$\equiv (p \wedge {\sim}r) \wedge ({\sim}q)$

$\equiv p \wedge {\sim}q \wedge {\sim}r$


---

## Q5 · Statistics · OK · PDF page 4

The mean and variance of 7 observations are 8 and 16 respectively. If two observations are 6 and 8, then the variance of the remaining 5 observations is

- **(A)** $\frac{134}{5}$
- **(B)** $\frac{112}{5}$
- **(C)** $\frac{536}{25}$ ✅
- **(D)** $\frac{92}{5}$

**Answer:** C

**Solution:**

Let a, b, c, d, e be 5 unknown observations.

$n = 7$, Mean $= 8$, Variance $= 16$

$\therefore$ sum of observations $= 7 \times 8 = 56$

$\Rightarrow$ Mean of 5 remaining observations $= \frac{56 - 8 - 6}{5} = \frac{42}{5}$

$16 = \frac{\Sigma x_i^2}{7} - 64$

$\Rightarrow \Sigma x_i^2 = 560$

$\Rightarrow a^2 + b^2 + c^2 + d^2 + e^2 + 64 + 36 = 560$

$\Rightarrow a^2 + b^2 + c^2 + d^2 + e^2 = 460$

$\therefore$ Variance of remaining 5 observations $= \frac{460}{5} - \left(\frac{42}{5}\right)^2 = \frac{536}{25}$


---

## Q6 · Determinants · OK · PDF page 4

If $\alpha + \beta + \gamma = 2\pi$, then the system of equations

$x + (\cos\gamma)y + (\cos\beta)z = 0$

$(\cos\gamma)x + y + (\cos\alpha)z = 0$

$(\cos\beta)x + (\cos\alpha)y + z = 0$

has

- **(A)** a unique solution
- **(B)** no solution
- **(C)** infinitely many solutions ✅
- **(D)** exactly two solutions

**Answer:** C

**Solution:**

$\alpha + \beta + \gamma = 2\pi$ (given)

$\Delta = \begin{vmatrix} 1 & \cos\gamma & \cos\beta \\ \cos\gamma & 1 & \cos\alpha \\ \cos\beta & \cos\alpha & 1 \end{vmatrix}$

$= 1 - \cos^2\alpha - \cos^2\beta - \cos^2\gamma + 2\cos\alpha\cos\beta\cos\gamma$

$= \sin^2\alpha - \cos^2\beta - \cos\gamma(\cos\gamma - 2\cos\alpha\cos\beta)$

$= -\cos(\alpha + \beta)\cos(\alpha - \beta) - \cos\gamma(\cos(2\pi - (\alpha + \beta)) - 2\cos\alpha\cos\beta)$

$= -\cos(2\pi - \gamma)\cos(\alpha - \beta) - \cos\gamma(\cos(\alpha + \beta) - 2\cos\alpha\cos\beta)$

$= -\cos\gamma\cos(\alpha - \beta) + \cos\gamma\cos(\alpha - \beta)$

$= 0$

So, system of equation has infinitely many solutions


---

## Q7 · Vector Algebra · OK · PDF page 5

Let $\vec{a}, \vec{b}, \vec{c}$ be three vector mutually perpendicular to each other and have same magnitude. If a vector $\vec{r}$ satisfies $\vec{a} \times [(\vec{r} - \vec{b}) \times \vec{a}] + \vec{b} \times [(\vec{r} - \vec{c}) \times \vec{b}] + \vec{c} \times [(\vec{r} - \vec{a}) \times \vec{c}] = \vec{0}$ then $\vec{r}$ is equal to

- **(A)** $\frac{1}{2}(\vec{a} + \vec{b} + 2\vec{c})$
- **(B)** $\frac{1}{3}(\vec{a} + \vec{b} + \vec{c})$
- **(C)** $\frac{1}{2}(\vec{a} + \vec{b} + \vec{c})$ ✅
- **(D)** $\frac{1}{3}(2\vec{a} + \vec{b} - \vec{c})$

**Answer:** C

**Solution:**

$(\vec{a} \cdot \vec{a})(\vec{r} - \vec{b}) - (\vec{a} \cdot (\vec{r} - \vec{b}))\vec{a} + (\vec{b} \cdot \vec{b})(\vec{r} - \vec{c}) - (\vec{b} \cdot (\vec{r} - \vec{c}))\vec{b} + (\vec{c} \cdot \vec{c})(\vec{r} - \vec{a}) - (\vec{c} \cdot (\vec{r} - \vec{a}))\vec{c} = 0$

$\Rightarrow |\vec{a}|^2(\vec{r} - \vec{b}) - (\vec{r} \cdot \vec{a})\vec{a} + |\vec{b}|^2(\vec{r} - \vec{c}) - (\vec{r} \cdot \vec{b})\vec{b} + |\vec{c}|^2(\vec{r} - \vec{a}) - (\vec{r} \cdot \vec{c})\vec{c} = 0$

$\Rightarrow |\vec{a}|^2\left[3\vec{r} - (\vec{a} + \vec{b} + \vec{c})\right] - \left[(\vec{r} \cdot \vec{a})\vec{a} + (\vec{r} \cdot \vec{b})\vec{b} + (\vec{r} \cdot \vec{c})\vec{c}\right] = 0$ $\quad [\because |\vec{a}|^2 = |\vec{b}|^2 = |\vec{c}|^2]$

$\Rightarrow |\vec{a}|^2\left[3\vec{r} - (\vec{a} + \vec{b} + \vec{c}) - (x\vec{a} + y\vec{b} + z\vec{c})\right] = 0$ $\quad [\text{Let } \vec{r} = x\vec{a} + y\vec{b} + z\vec{c}]$

$\therefore\ 3\vec{r} - (\vec{a} + \vec{b} + \vec{c}) - \vec{r} = 0$

$\Rightarrow \vec{r} = \frac{\vec{a} + \vec{b} + \vec{c}}{2}$


---

## Q8 · Application of Derivatives · OK · PDF page 5

An angle of intersection of the curves $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ and $x^2 + y^2 = ab$, $(a \gt b)$ is

- **(A)** $\tan^{-1}\left(\frac{a + b}{\sqrt{ab}}\right)$
- **(B)** $\tan^{-1}\left(\frac{a - b}{\sqrt{ab}}\right)$ ✅
- **(C)** $\tan^{-1}\left(\frac{a - b}{2\sqrt{ab}}\right)$
- **(D)** $\tan^{-1}2\sqrt{ab}$

**Answer:** B

**Solution:**

$b^2x^2 + a^2y^2 = a^2b^2$

$b^2x^2 + a^2(ab - x^2) = a^2b^2$

$x^2 = \frac{ba^2(b - a)}{b^2 - a^2} = \frac{a^2b}{a + b}$, $y^2 = \frac{ab^2}{a + b}$

Point of intersection is $\left(\sqrt{\frac{a^2b}{a + b}}, \sqrt{\frac{ab^2}{a + b}}\right)$

$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1 \Rightarrow \frac{2x}{a^2} + \frac{2y}{b^2}\frac{dy}{dx} = 0$

$\Rightarrow m_1 = -\frac{b^2x}{a^2y}$

$x^2 + y^2 = ab \Rightarrow 2x + 2y\frac{dy}{dx} = 0 \Rightarrow m_2 = -\frac{x}{y}$

$\tan\theta = \left|\frac{m_1 - m_2}{1 + m_1m_2}\right| = \left|\frac{\frac{-b^2x}{a^2y} + \frac{x}{y}}{1 + \frac{b^2x^2}{a^2y^2}}\right| = \left|\frac{xy(a^2 - b^2)}{b^2x^2 + a^2y^2}\right| = \left|\frac{xy(a^2 - b^2)}{a^2b^2}\right| = \left|\sqrt{\frac{a^3b^3}{(a + b)^2}} \cdot \frac{(a^2 - b^2)}{a^2b^2}\right| = \frac{(a - b)}{\sqrt{ab}}$


---

## Q9 · Trigonometric Functions · OK · PDF page 6

Number of the solutions of the equation $32^{\tan^2 x} + 32^{\sec^2 x} = 81$, $0 \le x \le \frac{\pi}{4}$ is

- **(A)** 2
- **(B)** 3
- **(C)** 1 ✅
- **(D)** 0

**Answer:** C

> ⚠️ Printed as 32 (the original is probably 3 to the power 2 tan^2 x, i.e. 9^(tan^2 x)); the source's working treats it as 32. Typed as printed; the answer (one solution) holds either way. The working also drops a square root in its last line.

**Solution:**

$32^{\tan^2 x} + 32^{1 + \tan^2 x} = 81$

$33 \times 32^{\tan^2 x} = 81$

$32^{\tan^2 x} = \frac{27}{11}$

$\tan^2 x = \ell n_{32}\left(\frac{27}{11}\right)$

$\tan^2 x = \sqrt{\ell n_{32}\left(\frac{27}{11}\right)} \in (0, 1)$

one solution in $\left[0, \frac{\pi}{4}\right]$


---

## Q10 · Complex Numbers and Quadratic Equations · OK · PDF page 6

The sum of the roots of the equation, $x + 1 - 2\log_2(3 + 2^x) + 2\log_4(10 - 2^{-x}) = 0$ is

- **(A)** $\log_2 14$
- **(B)** $\log_2 12$
- **(C)** $\log_2 13$
- **(D)** $\log_2 11$ ✅

**Answer:** D

**Solution:**

$\Rightarrow x + 1 - 2\log_2(3 + 2^x) + 2\log_4(10 - 2^{-x}) = 0$

$\Rightarrow x + 1 + \log_2\left[\frac{10 \cdot 2^x - 1}{(3 + 2^x)^2}\right] - x = 0$

$\Rightarrow 1 + \log_2\left[\frac{10 \cdot 2^x - 1}{(3 + 2^x)^2}\right] = 0$

$\Rightarrow \frac{10 \cdot 2^x - 1}{9 + (2^x)^2 + 6 \cdot 2^x} = \frac{1}{2} \Rightarrow (2^x)^2 - 14 \cdot 2^x + 11 = 0$

Let $2^x = y$

$\Rightarrow y^2 - 14y + 11 = 0$

$y = \frac{14 \pm \sqrt{152}}{2} = 7 \pm \frac{\sqrt{152}}{2}$

$y_1 = 7 + \frac{\sqrt{152}}{2},\ y_2 = 7 - \frac{\sqrt{152}}{2}$

$2^{x_1} = 7 + \frac{\sqrt{152}}{2},\ 2^{x_2} = 7 - \frac{\sqrt{152}}{2}$

$x_1 = \log_2\left(7 + \frac{\sqrt{152}}{2}\right),\ x_2 = \log_2\left(7 - \frac{\sqrt{152}}{2}\right)$

$x_1 + x_2 = \log_2\left(49 - \frac{152}{4}\right)$

$[x_1 + x_2 = \log_2 11]$


---

## Q11 · Straight Lines · OK · PDF page 7

Let A be the set of all points $(\alpha, \beta)$ such that the area of triangle formed by the points $(5, 6)$, $(3, 2)$ and $(\alpha, \beta)$ is 12 square units. Then the least possible length of a line segment joining the origin to a point in A, is

- **(A)** $\frac{4}{\sqrt{5}}$
- **(B)** $\frac{12}{\sqrt{5}}$
- **(C)** $\frac{16}{\sqrt{5}}$
- **(D)** $\frac{8}{\sqrt{5}}$ ✅

**Answer:** D

**Solution:**

If area is 12 square units then

$\begin{vmatrix} \alpha & \beta & 1 \\ 5 & 6 & 1 \\ 3 & 2 & 1 \end{vmatrix} = \pm 24$

$4\alpha - 2\beta - 8 = \pm 24$

$4\alpha - 2\beta = 32$, $4\alpha - 2\beta + 16 = 0$

$2\alpha - \beta - 16 = 0$, $2\alpha - \beta + 8 = 0$

Distance from origin

$D = \sqrt{\alpha^2 + (2\alpha + 8)^2} = \sqrt{5\alpha^2 + 32\alpha + 64}$ $(\because \beta = 2\alpha + 8)$

$D^2 = 5\alpha^2 + 32\alpha + 64$

$\frac{d(D^2)}{d\alpha} = 10\alpha + 32 = 0$

$\Rightarrow \alpha = -\frac{16}{5}$

$\beta = \frac{-32}{5} + 8 = \frac{8}{5}$

$D = \sqrt{\left(-\frac{16}{5}\right)^2 + \left(\frac{8}{5}\right)^2} = \frac{8}{5}\sqrt{5} = \frac{8}{\sqrt{5}}$

Similarly if $\beta = 2\alpha - 16$, $D = \frac{16}{\sqrt{5}}$,

So, least possible length of line segment is $\frac{8}{\sqrt{5}}$


---

## Q12 · Complex Numbers and Quadratic Equations · OK · PDF page 8

If z is a complex number such that $\frac{z - i}{z - 1}$ is purely imaginary, then the minimum value of $|z - (3 + 3i)|$ is

- **(A)** $2\sqrt{2}$ ✅
- **(B)** $6\sqrt{2}$
- **(C)** $2\sqrt{2} - 1$
- **(D)** $3\sqrt{2}$

**Answer:** A

> ⚠️ The working's first line has the denominator misprinted, and it takes the circle's radius as the distance OA = sqrt 2, but the circle has diameter from (1,0) to (0,1), so the radius is 1/sqrt 2 and the distance from its centre to P is 5/sqrt 2; the minimum distance is still 2 sqrt 2, the printed answer.

**Solution:**

$\frac{z - i}{z - 1}$

<img src="images/jeemain-2021-08-31-s2-mat-q12/1.png" alt="A circle through the origin O with the points (0,1) and (1,0) on it, and the point P(3,3) outside it; A is the point where the line from P to the centre meets the circle nearest P.">

Minimum distance is $AP = OP - OA$

$= 3\sqrt{2} - \sqrt{2}$

$= 2\sqrt{2}$


---

## Q13 · Probability · OK · PDF page 8

Let $S = \{1, 2, 3, 4, 5, 6\}$. Then the probability that a randomly chosen onto function g from S to S satisfies $g(3) = 2g(1)$ is

- **(A)** $\frac{1}{15}$
- **(B)** $\frac{1}{10}$ ✅
- **(C)** $\frac{1}{5}$
- **(D)** $\frac{1}{30}$

**Answer:** B

> ⚠️ The source shows the three pairs as a table of arrows (1 to 2, 2 to 4, 3 to 6) and writes g(3) = 2g(1) as 9(3) = 2g(1); the pairs are typed as a sentence.

**Solution:**

Total onto functions $= 6!$

$g(3) = 2g(1)$ holds for the pairs $(g(1), g(3)) = (1, 2), (2, 4), (3, 6)$

onto functions for which $g(3) = 2g(1)$ $= 4! + 4! + 4!$

$= \frac{3 \times 4!}{30 \times 4!} = \frac{1}{10}$


---

## Q14 · Relations and Functions · OK · PDF page 9

Let $f : N \to N$ be a function such that $f(m + n) = f(m) + f(n)$ for every $m, n \in N$. If $f(6) = 18$ then $f(2) \cdot f(3)$ is equal to:

- **(A)** 18
- **(B)** 36
- **(C)** 6
- **(D)** 54 ✅

**Answer:** D

**Solution:**

$f(3 + 3) = f(3) + f(3) \Rightarrow f(3) = 9$

$f(3) = f(2 + 1) = f(2) + f(1)$

$= f(1 + 1) + f(1)$

$= f(1) + f(1) + f(1)$

$9 = 3f(1) \Rightarrow f(1) = 3$

$f(2) = f(1 + 1) = f(1) + f(1) = 6$

$f(2) \cdot f(3) = (6)(9) = 54$


---

## Q15 · Continuity and Differentiability · OK · PDF page 9

Let f be any continuous function on $[0, 2]$ and twice differentiable on $(0, 2)$. If $f(0) = 0$, $f(1) = 1$ and $f(2) = 2$, then

- **(A)** $f''(x) = 0$ for some $x \in (0, 2)$ ✅
- **(B)** $f''(x) = 0$ for all $x \in (0, 2)$
- **(C)** $f'(x) = 0$ for some $x \in [0, 2]$
- **(D)** $f''(x) \gt 0$ for all $x \in (0, 2)$

**Answer:** A

**Solution:**

$f(0) = 0$, $f(1) = 1$ and $f(2) = 2$

Let $h(x) = f(x) - x$

clearly $h(x)$ will be continuous and twice differentiable on $(0, 2)$

$h(0) = h(1) = h(2) = 0$

By Rolle's mean value theorem in $[0, 1]$

$h'(C_1) = 0$

$f'(C_1) - 1 = 0 \Rightarrow f'(C_1) = 1$ where $C_1 \in (0, 1)$

Also on the interval $[1, 2]$

$h'(c_2) = 0$

$f'(C_2) - 1 = 0 \Rightarrow f'(C_2) = 1$ where $C_2 \in (1, 2)$

Now use Rolle's theorem on $[C_1, C_2]$ for $f'(x)$

we have $f''(C) = 0$

$\Rightarrow f''(C) = 0$ where $C \in (C_1, C_2)$

Hence $f''(x) = 0$ for some $x \in (0, 2)$

(A) correct


---

## Q16 · Inverse Trigonometric Functions · OK · PDF page 10

The domain of the function $f(x) = \sin^{-1}\left(\frac{3x^2 + x - 1}{(x - 1)^2}\right) + \cos^{-1}\left(\frac{x - 1}{x + 1}\right)$ is :

- **(A)** $\left[0, \frac{1}{2}\right]$
- **(B)** $\left[\frac{1}{4}, \frac{1}{2}\right] \cup \{0\}$ ✅
- **(C)** $\left[-2, 0\right] \cup \left(\frac{1}{4}, \frac{1}{2}\right)$
- **(D)** $\left[0, \frac{1}{4}\right]$

**Answer:** B

**Solution:**

$-1 \le \frac{x - 1}{x + 1} \le 1 \Rightarrow -1 \le 1 - \frac{2}{x + 1} \le 1 \Rightarrow -2 \le \frac{-2}{x + 1} \le 0 \Rightarrow 0 \le \frac{1}{x + 1} \le 1 \Rightarrow x + 1 \in [1, \infty)$

$\Rightarrow x \in [0, \infty)$ ....... (i)

and $-1 \le \frac{3x^2 + x - 1}{(x - 1)^2} \le 1 \Rightarrow -(x - 1)^2 \le 3x^2 + x - 1 \le (x - 1)^2,\ x \ne 1$

$\Rightarrow -(x^2 - 2x + 1) \le 3x^2 + x - 1$ and $3x^2 + x - 1 \le x^2 - 2x + 1$

$\Rightarrow 4x^2 - x \ge 0$ $\qquad\qquad\qquad$ $\Rightarrow 2x^2 + 3x - 2 \le 0$

$\Rightarrow x(4x - 1) \ge 0$ $\qquad\qquad\qquad$ $\Rightarrow (x + 2)(2x - 1) \le 0$

$\Rightarrow x \in (-\infty, 0] \cup \left[\frac{1}{4}, \infty\right)$ $\qquad$ $\Rightarrow x \in \left[-2, \frac{1}{2}\right]$

$\Rightarrow x \in [-2, 0] \cup \left[\frac{1}{4}, \frac{1}{2}\right]$ ............ (ii)

(i) $\cap$ (ii) we get $x \in \{0\} \cup \left[\frac{1}{4}, \frac{1}{2}\right]$


---

## Q17 · Differential Equations · OK · PDF page 10

If $\frac{dy}{dx} = \frac{2^x y + 2^y \cdot 2^x}{2^x + 2^{x + y}\log_e 2}$, $y(0) = 0$, then for $y = 1$, the value of x lies in the interval:

- **(A)** $(2, 3)$
- **(B)** $(1, 2)$ ✅
- **(C)** $\left(0, \frac{1}{2}\right]$
- **(D)** $\left(\frac{1}{2}, 1\right]$

**Answer:** B

**Solution:**

$\frac{dy}{dx} = \frac{2^x \cdot y + 2^y \cdot 2^x}{2^x + 2^{x + y}\log_e 2}$

$\frac{dy}{dx} = \frac{2^x(y + 2^y)}{2^x(1 + 2^y\log_e 2)}$

$\Rightarrow \int\frac{1 + 2^y\log_e 2}{y + 2^y}dy = \int dx$

$\Rightarrow \ell n|y + 2^y| = x + C$

Now $y(0) = 0 \Rightarrow C = 0$

$\ell n|y + 2^y| = x$

Now for $y = 1$ we have

$x = \ell n(1 + 2) = \ell n 3 \in (1, 2)$


---

## Q18 · Limits and Derivatives · OK · PDF page 11

Let $\alpha = \lim_{x \to \pi/4}\frac{\tan^3 x - \tan x}{\cos\left(x + \frac{\pi}{4}\right)}$ and $\beta = \lim_{x \to 0}(\cos x)^{\cot x}$ are the roots of equation $ax^2 + bx - 4 = 0$, then the ordered pair $(a, b)$ is:

- **(A)** $(1, -3)$
- **(B)** $(-1, 3)$
- **(C)** $(1, 3)$ ✅
- **(D)** $(-1, -3)$

**Answer:** C

**Solution:**

$\beta = \lim_{x \to 0}(\cos x)^{\cot x}$

$= e^{\lim_{x \to 0}\frac{\cos x - 1}{\tan x}}$

$= e^{\lim_{x \to 0}\frac{-\sin x}{\sec^2 x}} = e^0 = 1$

$\alpha = \lim_{x \to \pi/4}\frac{\tan^3 x - \tan x}{\cos\left(x + \frac{\pi}{4}\right)}$

$= \lim_{x \to \pi/4}\frac{\tan x(\tan x + 1)(\tan x - 1)}{\cos\left(x + \frac{\pi}{4}\right)}$

$= 2\lim_{x \to \pi/4}\frac{\tan x - 1}{\cos\left(x + \frac{\pi}{4}\right)} = 2\lim_{x \to \pi/4}\frac{\sec^2 x}{-\sin\left(x + \frac{\pi}{4}\right)} = \frac{2 \times 2}{-1} = -4$

equation whose roots are $\alpha$ and $\beta$ is

$x^2 + 3x - 4 = 0$

$\therefore a = 1,\ b = 3$


---

## Q19 · Integrals · OK · PDF page 12

If $[x]$ is the greatest integer $\le x$, then $\pi^2\int_0^2 \sin\left(\frac{\pi x}{2}\right)(x - [x])^{[x]}dx$ is equal to:

- **(A)** $4(\pi + 1)$
- **(B)** $2(\pi + 1)$
- **(C)** $4(\pi - 1)$ ✅
- **(D)** $2(\pi - 1)$

**Answer:** C

**Solution:**

$I = \pi^2\int_0^2 \sin\left(\frac{\pi x}{2}\right)(x - [x])^{[x]}dx$

$I = \pi^2\int_0^1 \sin\left(\frac{\pi x}{2}\right)x^0dx + \pi^2\int_1^2 \sin\left(\frac{\pi x}{2}\right)(x - 1)^1dx$

$I = \pi^2\int_0^1 \sin\left(\frac{\pi x}{2}\right)dx + \pi^2\int_1^2 \sin\left(\frac{\pi x}{2}\right)(x - 1)dx$

$I = \pi^2\left[-\frac{2}{\pi}\cos\left(\frac{\pi x}{2}\right)\right]_0^1 + \pi^2\left[(x - 1)\frac{2}{\pi}\left(-\cos\left(\frac{\pi x}{2}\right)\right)\Big|_1^2 - \int_1^2\frac{2}{\pi}\left(-\cos\frac{\pi x}{2}\right)dx\right]$

$I = \pi^2\left(\frac{2}{\pi}\right) + \frac{2\pi^2}{\pi}[1 - 0] + 2\pi \times \frac{2}{\pi}\left(\sin\frac{\pi x}{2}\right)\Big|_1^2$

$I = 2\pi + 2\pi + 4(0 - 1)$

$I = 4\pi - 4$


---

## Q20 · Three Dimensional Geometry · OK · PDF page 12

Distance of point $(-1, 2, -2)$ from the line of intersection of the planes $2x + 3y + 2z = 0$ and $x - 2y + z = 0$ is:

- **(A)** $\frac{1}{\sqrt{2}}$
- **(B)** $\frac{\sqrt{42}}{2}$
- **(C)** $\frac{\sqrt{34}}{2}$ ✅
- **(D)** $\frac{5}{2}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-08-31-s2-mat-q20/1.png" alt="A right triangle PQA: P(-1, 2, -2) is the apex, Q(0, 0, 0) is on the line L, and A is the foot of the perpendicular from P to the line L.">

Equation of the intersection line.

$\frac{x - 0}{1} = \frac{y - 0}{0} = \frac{z - 0}{-1}$

$AP^2 = PQ^2 - QA^2$

$QA$ = Projection of $PQ$ on line L

$QA = \left|\frac{1 \times (0 + 1) + 0 \times (0 - 2) - 1 \times (0 + 2)}{\sqrt{1 + 1}}\right| = \frac{1}{\sqrt{2}}$

$PQ = \sqrt{1 + 4 + 4} = 3$

$AP^2 = PQ^2 - QA^2 = 9 - \frac{1}{2}$

$AP = \frac{\sqrt{17}}{\sqrt{2}} = \frac{\sqrt{34}}{2}$


---

## Q21 · Integrals · OK · PDF page 13

If $\int\frac{\sin x}{\sin^3 x + \cos^3 x}dx = \alpha\log_e|1 + \tan x| + \beta\log_e|1 - \tan x + \tan^2 x| + \gamma\tan^{-1}\left(\frac{2\tan x - 1}{\sqrt{3}}\right) + C$, when C is constant of integration, then the value of $18(\alpha + \beta + \gamma^2)$ is


**Answer:** 3 (± 0)

> ⚠️ The PDF numbers this question 1 in Section B; numbered 21 here so that it does not clash with Section A.

**Solution:**

$\int\frac{\sin x}{\sin^3 x + \cos^3 x}dx$

$I = \int\frac{\tan x\sec^2 x}{\tan^3 + 1}dx$

Put $\tan x = t \Rightarrow \sec^2 x\,dx = dt$

$= \int\frac{t\,dt}{t^3 + 1} = \int\frac{t}{(t + 1)(t^2 - t + 1)}dt$

Now $\frac{t}{(t + 1)(t^2 - t + 1)} = \frac{A}{t + 1} + \frac{Bt + C}{t^2 - t + 1}$

$\Rightarrow t = A(t^2 - t + 1) + (Bt + C)(t + 1)$

$\Rightarrow A = -\frac{1}{3},\ B = \frac{1}{3} = C$

Hence $I = \int\{\frac{-\frac{1}{3}}{t + 1} + \frac{1}{3}\left(\frac{t + 1}{t^2 - t + 1}\right)\}dt$

$= -\frac{1}{3}\ln(t + 1) + \frac{1}{3}\int\frac{\frac{1}{2}(2t - 1) + \frac{3}{2}}{t^2 - t + 1}dt$

$= -\frac{1}{3}\ln(t + 1) + \frac{1}{6}\ln(t^2 - t + 1) + \frac{1}{2}\int\frac{dt}{\left(t - \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2}$

$= -\frac{1}{3}\ln(t + 1) + \frac{1}{6}\ln(t^2 - t + 1) + \frac{1}{2} \cdot \frac{2}{\sqrt{3}}\tan^{-1}\left(\frac{2t - 1}{\sqrt{3}}\right) + C$

$= -\frac{1}{3}\ln(\tan x + 1) + \frac{1}{6}\ln(\tan^2 x - \tan x + 1) + \frac{1}{\sqrt{3}}\tan^{-1}\left(\frac{2\tan x - 1}{\sqrt{3}}\right) + C$

$\Rightarrow \alpha = -\frac{1}{3},\ \beta = \frac{1}{6}$ and $\gamma = \frac{1}{\sqrt{3}}$

So $18(\alpha + \beta + \gamma^2) = 18\left(-\frac{1}{3} + \frac{1}{6} + \frac{1}{3}\right) = 3$


---

## Q22 · Conic Sections · OK · PDF page 14

A tangent line L is drawn at the point $(2, -4)$ on the parabola $y^2 = 8x$. If the line L is also tangent to the circle $x^2 + y^2 = a$, then 'a' is equal to


**Answer:** 2 (± 0)

> ⚠️ The PDF numbers this question 2 in Section B; numbered 22 here so that it does not clash with Section A.

**Solution:**

Equation of tangent to parabola $y^2 = 8x$ at $(2, -4)$ is $-4y = 4(x + 2)$

$\Rightarrow$ i.e. $x + y + 2 = 0$

<img src="images/jeemain-2021-08-31-s2-mat-q22/1.png" alt="A circle centred at O(0,0) of radius sqrt a, with the line x + y + 2 = 0 touching it at A below the centre; OA = sqrt a is the perpendicular from O to the line.">

$OA = \sqrt{a}$

$\Rightarrow \left|\frac{0 + 0 + 2}{\sqrt{2}}\right| = \sqrt{a}$

$\Rightarrow \sqrt{2} = \sqrt{a}$

$\Rightarrow a = 2$


---

## Q23 · Sequences and Series · OK · PDF page 14

If $S = \frac{7}{5} + \frac{9}{5^2} + \frac{13}{5^3} + \frac{19}{5^4} + \ldots$, then 160S is equal to


**Answer:** 305 (± 0)

> ⚠️ The PDF numbers this question 3 in Section B; numbered 23 here so that it does not clash with Section A.

**Solution:**

$S = \frac{7}{5} + \frac{9}{5^2} + \frac{13}{5^3} + \frac{19}{5^4} + \ldots\infty$ ........(1)

$\frac{S}{5} = \frac{7}{5^2} + \frac{9}{5^3} + \frac{13}{5^4} + \frac{19}{5^5} + \ldots\infty$ ........(2)

equation (1) – (2)

$\frac{4S}{5} = \frac{7}{5} + \frac{2}{5^2} + \frac{4}{5^3} + \frac{6}{5^4} + \frac{8}{5^5} + \ldots\infty$

$\left(\frac{4S}{5} - \frac{7}{5}\right) = k = \frac{2}{5^2} + \frac{4}{5^3} + \frac{6}{5^4} + \frac{8}{5^5} + \ldots\infty$

$\frac{k}{5} = \frac{2}{5^3} + \frac{4}{5^4} + \frac{6}{5^5} + \frac{8}{5^6} + \ldots\infty$

$\frac{4k}{5} = \frac{2}{5^2} + \frac{2}{5^3} + \frac{2}{5^4} + \frac{2}{5^5} + \ldots\infty$

$\frac{4k}{5} = \frac{2}{25}\{\frac{1}{1 - \frac{1}{5}}\} = \frac{1}{10} \Rightarrow k = \frac{1}{8}$

Now $\frac{4S}{5} - \frac{7}{5} = \frac{1}{8} \Rightarrow \frac{4S}{5} = \frac{7}{5} + \frac{1}{8}$

$S = \frac{61}{32} \Rightarrow 160S = 160 \times \frac{61}{32} = 305$


---

## Q24 · Three Dimensional Geometry · OK · PDF page 15

Suppose the line $\frac{x - 2}{\alpha} = \frac{y - 2}{-5} = \frac{z + 2}{2}$ lies on the plane $x + 3y - 2z + \beta = 0$. Then $(\alpha + \beta)$ is equal to


**Answer:** 7 (± 0)

> ⚠️ The PDF numbers this question 4 in Section B; numbered 24 here so that it does not clash with Section A.

**Solution:**

$(2, 2, -2)$ lies in plane

$\Rightarrow 2 + 6 + 4 + \beta = 0 \Rightarrow \beta = -12$

$\because$ line is perpendicular to normal

$\Rightarrow \alpha(1) - 5(3) + 2(-2) = 0 \Rightarrow \alpha = 19$

So $\alpha + \beta = 7$


---

## Q25 · Conic Sections · OK · PDF page 15

Let B be the centre of the circle $x^2 + y^2 - 2x + 4y + 1 = 0$. Let the tangents at two points P and Q on the circle intersect at the point $A(3, 1)$. Then $8 \cdot \left(\frac{\text{area}\,\triangle APQ}{\text{area}\,\triangle BPQ}\right)$ is equal to


**Answer:** 18 (± 0)

> ⚠️ The PDF numbers this question 5 in Section B; numbered 25 here so that it does not clash with Section A.

**Solution:**

$AP = \sqrt{9 + 1 - 6 + 4 + 1}$

$AP = 3 = AQ$

$r = \sqrt{1 + 4 - 1} = 2$

$\tan\theta = \frac{3}{2} = \frac{\text{Area}(\triangle APQ)}{\text{Area}(\triangle BPQ)} = \frac{AR}{RB} = \frac{3\sin\theta}{2\cos\theta} = \frac{9}{4} \Rightarrow 8\left(\frac{\text{Area}(\triangle APQ)}{\text{Area}(\triangle BPQ)}\right) = 18$

<img src="images/jeemain-2021-08-31-s2-mat-q25/1.png" alt="A circle with centre B(1,-2) and the point Q(1,0) on it; tangents from A(3,1) touch the circle at Q and P; R is where AB meets PQ, and the angle theta is marked at A and at B.">


---

## Q26 · Binomial Theorem · OK · PDF page 16

If the coefficient of $a^7b^8$ in the expansion of $(a + 2b + 4ab)^{10}$ is $k \cdot 2^{16}$, then K is equal to


**Answer:** 315 (± 0)

> ⚠️ The PDF numbers this question 6 in Section B; numbered 26 here so that it does not clash with Section A.

**Solution:**

$a^{10} \cdot b^{10}\left(\frac{1}{b} + \frac{2}{a} + 4\right)^{10}$

$a^{10} \cdot b^{10}\,\frac{10!\left(\frac{1}{b}\right)^{r_1}\left(\frac{2}{a}\right)^{r_2}4^{10 - r_1 - r_2}}{r_1!\,r_2!\,(10 - r_1 - r_2)!}$

So, $r_1 = 2$, $r_2 = 3$

Coefficient of $a^7b^8$ is $\frac{10!\,2^3 \cdot 4^{10 - 2 - 3}}{2!\,3!\,5!} = \frac{2^{13} \cdot 10!}{2!\,3!\,5!} = 2^{16} \cdot 315$

$k = 315$


---

## Q27 · Matrices · OK · PDF page 16

The number of elements in the set $\{A = \begin{pmatrix} a & b \\ 0 & d \end{pmatrix} : a, b, d \in [-1, 0, 1]\text{ and }(I - A)^3 = I - A^3\}$, where I is $2 \times 2$ identity matrix, is


**Answer:** 8 (± 0)

> ⚠️ The PDF numbers this question 7 in Section B; numbered 27 here so that it does not clash with Section A.

**Solution:**

$I - A^3 - 3A + 3A^2 = I - A^3$

$\Rightarrow 3A^2 - 3A = 0 \Rightarrow 3A(A - I) = 0$

$\Rightarrow A^2 = A$

$\begin{bmatrix} a^2 & ab + bd \\ 0 & d^2 \end{bmatrix} = \begin{bmatrix} a & b \\ 0 & d \end{bmatrix}$

$\Rightarrow a^2 = a \Rightarrow a = 0, 1$

$d^2 = d \Rightarrow d = 0, 1$

$b(a + d) = b \Rightarrow b = 0,\ a + d = 1$

Case I: $b = 0 \Rightarrow (a, d) \equiv (0, 1), (0, 0), (1, 1) \to 4$ ways

Case II: $a + d = 1 \Rightarrow (1, 0), (0, 1)$ and $b = \pm 1 \to 4$ ways

Total = 8 ways


---

## Q28 · Permutations and Combinations · OK · PDF page 16

The number of 4-digit numbers which are neither multiple of 7 nor multiple of 3 is


**Answer:** 5143 (± 0)

> ⚠️ The PDF numbers this question 8 in Section B; numbered 28 here so that it does not clash with Section A.

**Solution:**

Total 4 digit number $= 9 \times 10 \times 10 \times 10 = 9000$

4 digit numbers divisible 7 ($n_7$)

1001, 1008, \ldots, 9996

$9996 = 1001 + (n_7 - 1)7$

$n_7 = 1286$

4 digit number divisible by 3 ($n_3$)

1002, 1005, \ldots, 9999

$9999 = 1002 + (n_3 - 1)3$

$n_3 = 3000$

4 digit numbers divisible by 21 ($n_{21}$)

1008, 1031, \ldots, 9996

$9996 = 1008 + (n_{21} - 1)21$

$n_{21} = 429$

so, 4 digit numbers neither divisible by 7 nor 3

$= 9000 - 1286 - 3000 + 429$

$= 5143$


---

## Q29 · Application of Integrals · OK · PDF page 17

If the line $y = mx$ bisects the area enclosed by the line $x = 0$, $y = 0$, $x = \frac{3}{2}$ and the curve $y = 1 + 4x - x^2$, then 12m is equal to


**Answer:** 26 (± 0)

> ⚠️ The PDF numbers this question 9 in Section B; numbered 29 here so that it does not clash with Section A.

**Solution:**

<img src="images/jeemain-2021-08-31-s2-mat-q29/1.png" alt="A downward parabola with its vertex at (2, 5) and the line y = mx rising through the origin; the region between the parabola, the axes and the vertical line x = 3/2 is shaded.">

$\frac{1}{2}\int_0^{3/2}(1 + 4x - x^2)dx = \int_0^{3/2}mx\,dx$

$\Rightarrow \frac{1}{2}\left[x + 2x^2 - \frac{x^3}{3}\right]_0^{3/2} = \frac{m}{2}\left[x^2\right]_0^{3/2}$

$\Rightarrow \left(\frac{3}{2} + \frac{9}{2} - \frac{9}{8}\right) = \frac{9m}{4}$

$\Rightarrow \frac{39}{8} = \frac{9m}{4}$

$m = \frac{39}{18} \Rightarrow 12m = \frac{39}{18} \times 12$

$12m = 26$


---

## Q30 · Application of Derivatives · OK · PDF page 18

Let $f(x)$ be a cubic polynomial with $f(1) = -10$, $f(-1) = 6$ and has a local minima at $x = 1$, and $f'(x)$ has a local minima at $x = -1$. Then $f(3)$ is equal to


**Answer:** 22 (± 0)

> ⚠️ The PDF numbers this question 10 in Section B; numbered 30 here so that it does not clash with Section A.

**Solution:**

$f(x) = ax^3 + bx^2 + cx + d$

$f'(x) = 3ax^2 + 2bx + c$

$f''(x) = 6ax + 2b$

$f''(-1) = 0 \Rightarrow -6a + 2b = 0 \Rightarrow b = 3a$

$f'(1) = 0 \Rightarrow 3a + 6a + c = 0 \Rightarrow c = -9a$

$f(1) = -10 \Rightarrow -5a + d = -10$ ........(i)

$f(-1) = 6 \Rightarrow 11a + d = 6$ ........(ii)

(i)–(ii) we get $a = 1,\ d = -5,\ b = 3,\ c = -9$

Then $f(x) = x^3 + 3x^2 - 9x - 5$

So, $f(3) = 27 + 27 - 27 - 5 = 22$
