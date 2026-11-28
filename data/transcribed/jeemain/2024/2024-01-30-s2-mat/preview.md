# 30 Jan 2024 Shift 2 · Maths

30 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-01-30-s2/careerpoint_que_1733316078.pdf`


---

## Q61 · Continuity and Differentiability · OK · PDF page 19

Let $f : \mathbb{R} - \left\lbrace 0 \right\rbrace \rightarrow \mathbb{R}$ be a function satisfying $f\left(\frac{x}{y}\right) = \frac{f(x)}{f(y)}$ for all x, y, $f(y) \neq 0$. If $f'(1) = 2024$, then

- **(A)** $xf'(x) - 2024 f(x) = 0$ ✅
- **(B)** $xf'(x) - 2023 f(x) = 0$
- **(C)** $xf'(x) + 2024 f(x) = 0$
- **(D)** $xf'(x) + f(x) = 2024$

**Answer:** A

**Solution:**

$f\left(\frac{x}{y}\right) = \frac{f(x)}{f(y)}$

Put $x = y = 1$

$f(1) = 1$

Now put $x = 1$

$\Rightarrow f\left(\frac{1}{y}\right) = \frac{1}{f(y)}$

$f(y) = \pm y^n$

but $f(1) = 1 \Rightarrow f(y) = y^n$

$f'(y) = ny^{n-1}$

$f'(1) = n = 2024$

$\therefore f(x) = x^{2024}$

$f'(x) = 2024x^{2023}$

$\Rightarrow xf'(x) = 2024f(x)$

$\Rightarrow xf'(x) - 2024f(x) = 0$


---

## Q62 · Vector Algebra · OK · PDF page 19

Let $\vec{a}$ and $\vec{b}$ be two vectors such that $|\vec{b}| = 1$ and $|\vec{b} \times \vec{a}| = 2$. Then $\left|(\vec{b} \times \vec{a}) - \vec{b}\right|^2$ is equal to

- **(A)** 5 ✅
- **(B)** 1
- **(C)** 3
- **(D)** 4

**Answer:** A

**Solution:**

$|\vec{b}| = 1$ and $|\vec{b} \times \vec{a}| = 2$

Now, $\left|(\vec{b} \times \vec{a}) - \vec{b}\right|^2 = |\vec{b} \times \vec{a}|^2 + |\vec{b}|^2 - 2\vec{b} \cdot (\vec{b} \times \vec{a})$

$= (2)^2 + (1)^2 - 0 = 5$


---

## Q63 · Conic Sections · OK · PDF page 19

Let $A(\alpha, 0)$ and $B(0, \beta)$ be the points on the line $5x + 7y = 50$. Let the point P divide the line segment AB internally in the ratio 7 : 3. Let $3x - 25 = 0$ be a directrix of the ellipse $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ and the corresponding focus be S. If from S, the perpendicular on the x-axis passes through P, then the length of the latus rectum of E is equal to

- **(A)** $\frac{32}{5}$ ✅
- **(B)** $\frac{25}{3}$
- **(C)** $\frac{32}{9}$
- **(D)** $\frac{25}{9}$

**Answer:** A

**Solution:**

$5x + 7y = 50$

When $x = 0$, $y = \frac{50}{7} \Rightarrow B\left(0, \frac{50}{7}\right)$

When $y = 0$, $x = 10 \Rightarrow A(10, 0)$

$P = \left(\frac{0 + 3 \times 10}{10}, \frac{7 \times \frac{50}{7} + 0}{10}\right) = (3, 5)$

<img src="images/jeemain-2024-01-30-s2-mat-q63/1.png" alt="Ellipse with focus S on the x-axis, P(3, 5) vertically above S, and directrix x = 25/3">

$ae = 3$

$\frac{a}{e} = \frac{25}{3}$

$\Rightarrow a = 5, b = 4$

Length of latus rectum $= \frac{2b^2}{a} = \frac{32}{5}$


---

## Q64 · Integrals · OK · PDF page 20

Let $y = f(x)$ be a thrice differentiable function in $(-5, 5)$. Let the tangents to the curve $y = f(x)$ at $(1, f(1))$ and $(3, f(3))$ makes angle $\frac{\pi}{6}$ and $\frac{\pi}{4}$, respectively with positive x-axis. If $27\int_1^3 \left((f'(t))^2 + 1\right) f''(t)\,dt = \alpha + \beta\sqrt{3}$, where $\alpha, \beta$ are integers, then the value of $\alpha + \beta$ equal

- **(A)** –14
- **(B)** –16
- **(C)** 36
- **(D)** 26 ✅

**Answer:** D

**Solution:**

$f'(1) = \tan\frac{\pi}{6} = \frac{1}{\sqrt{3}}$

$f'(3) = \tan\frac{\pi}{4} = 1$

$I = 27\int_1^3 \left((f'(t))^2 + 1\right) f''(t)\,dt$

Let $f'(t) = u$

$f''(t)dt = du$

$I = 27\int_{\frac{1}{\sqrt{3}}}^{1} \left(u^2 + 1\right) du$

$= 27\left[\frac{u^3}{3} + u\right]_{1/\sqrt{3}}^{1}$

$= 27\left[\frac{1}{3} + 1 - \frac{1}{9\sqrt{3}} - \frac{1}{\sqrt{3}}\right]$

$= 27\left[\frac{4}{3} - \frac{10}{9\sqrt{3}}\right]$

$= \left[36 - \frac{30}{\sqrt{3}}\right] = 36 - 10\sqrt{3}$

$\alpha = 36, \beta = -10$

$\Rightarrow \alpha + \beta = 36 - 10 = 26$


---

## Q65 · Continuity and Differentiability · OK · PDF page 21

Let a and b be real constants such that the function f defined by $f(x) = \begin{cases} x^2 + 3x + a, & x \leq 1 \\ bx + 2, & x \gt 1 \end{cases}$ be differentiable on $\mathbb{R}$. Then, the value of $\int_{-2}^{2} f(x)\,dx$ equals

- **(A)** $\frac{15}{6}$
- **(B)** 17 ✅
- **(C)** 21
- **(D)** $\frac{19}{6}$

**Answer:** B

**Solution:**

Given function

$f(x) = \begin{cases} x^2 + 3x + a, & x \leq 1 \\ bx + 2, & x \gt 1 \end{cases}$ is differentiable on $\mathbb{R}$

$\therefore$ f(x) is continuous at $x = 1$,

$\Rightarrow f(1) = \lim_{x \to 1^+} f(x)$

$\Rightarrow a + 4 = b + 2$

$\Rightarrow -a + b = 2$ ....(1)

also, $f'(x) = \begin{cases} 2x + 3, & x \leq 1 \\ b, & x \gt 1 \end{cases}$

$\because$ f is differentiable at $x = 1$

$\Rightarrow b = 5$

$\therefore$ from equation (1), $a = 3$

$\therefore \int_{-2}^{2} f(x)\,dx = \int_{-2}^{1} (x^2 + 3x + 3)\,dx + \int_{1}^{2} (5x + 2)\,dx$

$= \left[\frac{x^3}{3} + \frac{3x^2}{2} + 3x\right]_{-2}^{1} + \left[\frac{5x^2}{2} + 2x\right]_{1}^{2}$

$= 6 + \frac{3}{2} + 12 - \frac{5}{2}$

$= 18 - 1 = 17$


---

## Q66 · Relations and Functions · OK · PDF page 21

If the domain of the function $f(x) = \log_e\left(\frac{2x + 3}{4x^2 + x - 3}\right) + \cos^{-1}\left(\frac{2x - 1}{x + 2}\right)$ is $(\alpha, \beta]$, then the value of $5\beta - 4\alpha$ is equal to

- **(A)** 10
- **(B)** 11
- **(C)** 12 ✅
- **(D)** 9

**Answer:** C

**Solution:**

Given function,

$f(x) = \log_e\left(\frac{2x + 3}{4x^2 + x - 3}\right) + \cos^{-1}\left(\frac{2x - 1}{x + 2}\right)$

Clearly, $\frac{2x + 3}{4x^2 + x - 3} \gt 0$

$\Rightarrow \frac{2x + 3}{(4x - 3)(x + 1)} \gt 0$

Sign scheme: $-$ on $\left(-\infty, -\frac{3}{2}\right)$, $+$ on $\left(-\frac{3}{2}, -1\right)$, $-$ on $\left(-1, \frac{3}{4}\right)$, $+$ on $\left(\frac{3}{4}, \infty\right)$

$\therefore x \in \left(\frac{-3}{2}, -1\right) \cup \left(\frac{3}{4}, \infty\right)$

Also, $-1 \leq \frac{2x - 1}{x + 2} \leq 1$

$\Rightarrow \frac{2x - 1}{x + 2} + 1 \geq 0 \Rightarrow \frac{3x + 1}{x + 2} \geq 0$ and $\frac{2x - 1}{x + 2} - 1 \leq 0 \Rightarrow \frac{x - 3}{x + 2} \leq 0$

Sign schemes: $\frac{3x + 1}{x + 2}$: $+$, $-$, $+$ about $-2$ and $-\frac{1}{3}$; $\frac{x - 3}{x + 2}$: $+$, $-$, $+$ about $-2$ and 3

$\therefore x \in (-\infty, -2) \cup \left[-\frac{1}{3}, \infty\right)$ and $x \in (-2, 3]$

$\therefore x \in \left(\frac{3}{4}, 3\right] \equiv (\alpha, \beta]$

$\therefore 5\beta - 4\alpha = 15 - 3 = 12$


---

## Q67 · Vector Algebra · OK · PDF page 22

Let $\vec{a} = \hat{i} + \alpha\hat{j} + \beta\hat{k}$, $\alpha, \beta \in \mathbb{R}$. Let a vector $\vec{b}$ be such that the angle between $\vec{a}$ and $\vec{b}$ is $\frac{\pi}{4}$ and $|\vec{b}|^2 = 6$. If $\vec{a} \cdot \vec{b} = 3\sqrt{2}$, then the value of $(\alpha^2 + \beta^2)\,|\vec{a} \times \vec{b}|^2$ is

- **(A)** 75
- **(B)** 85
- **(C)** 90 ✅
- **(D)** 95

**Answer:** C

**Solution:**

$\vec{a} \cdot \vec{b} = 3\sqrt{2}$

$|\vec{a}||\vec{b}|\cos\frac{\pi}{4} = 3\sqrt{2}$

$|\vec{a}|\sqrt{6} \cdot \frac{1}{\sqrt{2}} = 3\sqrt{2}$

$|\vec{a}| = \sqrt{6} = \sqrt{1 + \alpha^2 + \beta^2}$

$\alpha^2 + \beta^2 = 5$

$|\vec{a} \times \vec{b}|^2 = |\vec{a}|^2|\vec{b}|^2\sin^2\frac{\pi}{4}$

$= 6 \times 6 \times \frac{1}{2} = 18$

So, $(\alpha^2 + \beta^2)|\vec{a} \times \vec{b}|^2 = 5 \times 18 = 90$


---

## Q68 · Integrals · OK · PDF page 22

Let $f : \mathbb{R} \rightarrow \mathbb{R}$ be a function defined by $f(x) = \frac{x}{(1 + x^4)^{1/4}}$, and $g(x) = f(f(f(f(x))))$. Then $18\int_0^{\sqrt{2\sqrt{5}}} x^2 g(x)\,dx$ is equal to

- **(A)** 33
- **(B)** 39 ✅
- **(C)** 36
- **(D)** 42

**Answer:** B

**Solution:**

$f(x) = \frac{x}{(1 + x^4)^{1/4}}$

$f(f(x)) = \frac{x}{(1 + 2x^4)^{\frac{1}{4}}}$

$f(f(f(x))) = \frac{x}{(1 + 3x^4)^{\frac{1}{4}}}$

$\therefore g(x) = f(f(f(f(x)))) = \frac{x}{(1 + 4x^4)^{\frac{1}{4}}}$

$\therefore I = 18\int_0^{\sqrt{2\sqrt{5}}} x^2 g(x)\,dx = 18\int_0^{\sqrt{2\sqrt{5}}} \frac{x^3}{(1 + 4x^4)^{\frac{1}{4}}}\,dx$

Put $1 + 4x^4 = t^4$

$\Rightarrow 16x^3dx = 4t^3dt \Rightarrow 4x^3dx = t^3dt$

$\therefore I = 18\int_1^3 \frac{t^2}{4}\,dt$

$= 18\left(\frac{1}{12}(3^3 - 1^3)\right) = \frac{13}{6} \times 18 = 39$


---

## Q69 · Complex Numbers and Quadratic Equations · OK · PDF page 23

If z is a complex number, then the number of common roots of the equations $z^{1985} + z^{100} + 1 = 0$ and $z^3 + 2z^2 + 2z + 1 = 0$, is equal to

- **(A)** 2 ✅
- **(B)** 1
- **(C)** 0
- **(D)** 3

**Answer:** A

**Solution:**

Given $z^{1985} + z^{100} + 1 = 0$ and

$z^3 + 2z^2 + 2z + 1 = 0$

$(z + 1)(z^2 + z + 1) = 0$

$z = -1, \omega, \omega^2$

but '–1' not satisfies $z^{1985} + z^{100} + 1 = 0$

So the roots of $z^{1985} + z^{100} + 1 = 0$ be $\omega$ & $\omega^2$.

$\therefore \omega$ and $\omega^2$ are common solutions (where $\omega$ is cube root of unity)

$\therefore$ 2 solutions

Option (1) is correct.


---

## Q70 · Matrices · OK · PDF page 23

Let $R = \begin{pmatrix} x & 0 & 0 \\ 0 & y & 0 \\ 0 & 0 & z \end{pmatrix}$ be a non-zero 3 × 3 matrix, where $x\sin\theta = y\sin\left(\theta + \frac{2\pi}{3}\right) = z\sin\left(\theta + \frac{4\pi}{3}\right) \neq 0$, $\theta \in (0, 2\pi)$. For a square matrix M, let trace (M) denote the sum of all the diagonals entries of M. Then, among the statements:

(I) Trace (R) = 0

(II) If trace (adj(adj(R)) = 0, then R has exactly one non-zero entry.

- **(A)** Only (II) is true
- **(B)** Only (I) is true
- **(C)** Both (I) and (II) are true
- **(D)** Neither (I) nor (II) is true ✅

**Answer:** D

> ⚠️ Checked: x, y, z are all non-zero and x + y + z ≠ 0, so trace(R) ≠ 0 and trace(adj(adj R)) = xyz(x + y + z) ≠ 0; key (4) as printed.

**Solution:**

$x\sin\theta = y\sin\left(\theta + \frac{2\pi}{3}\right) = z\sin\left(\theta + \frac{4\pi}{3}\right) \neq 0$,

$\therefore y = \frac{x\sin\theta}{\sin\left(\theta + \frac{2\pi}{3}\right)}, z = \frac{x\sin\theta}{\sin\left(\theta + \frac{4\pi}{3}\right)}$

$\therefore x + y + z = \frac{-3x}{4\sin\left(\theta + \frac{2\pi}{3}\right)\sin\left(\theta + \frac{4\pi}{3}\right)} \neq 0$

$\Rightarrow$ statement 1 is wrong.

$R = \begin{bmatrix} x & 0 & 0 \\ 0 & y & 0 \\ 0 & 0 & z \end{bmatrix}$

$\text{adj}R = \begin{bmatrix} yz & 0 & 0 \\ 0 & xz & 0 \\ 0 & 0 & xy \end{bmatrix}$

$\text{adj}(\text{adj}R) = \begin{bmatrix} x^2yz & 0 & 0 \\ 0 & y^2xz & 0 \\ 0 & 0 & z^2xy \end{bmatrix}$

$\therefore$ Trace $(\text{adj}(\text{adj}R)) = xyz(x + y + z) \neq 0$

Statement (2) is wrong

$\therefore$ Option (4) is correct.


---

## Q71 · Probability · OK · PDF page 24

Bag A contains 3 white, 7 red balls and Bag B contains 3 white, 2 red balls. One bag is selected at random and a ball is drawn from it. The probability of drawing the ball from the bag A, if the ball drawn is white, is

- **(A)** $\frac{1}{3}$ ✅
- **(B)** $\frac{1}{4}$
- **(C)** $\frac{1}{9}$
- **(D)** $\frac{3}{10}$

**Answer:** A

**Solution:**

Bag A contains 3 white, 7 red balls

Bag B contains 3 white, 2 red balls

Given, drawn ball is white

So, probability that ball has drawn from bag A

$= \frac{\frac{1}{2} \times \frac{3}{10}}{\frac{1}{2} \times \frac{3}{10} + \frac{1}{2} \times \frac{3}{5}}$

$= \frac{\frac{3}{20}}{\frac{3}{20} + \frac{3}{10}} = \frac{\frac{3}{20}}{\frac{3 + 6}{20}} = \frac{3}{9} = \frac{1}{3}$


---

## Q72 · Three Dimensional Geometry · OK · PDF page 25

Let $L_1 : \vec{r} = (\hat{i} - \hat{j} + 2\hat{k}) + \lambda(\hat{i} - \hat{j} + 2\hat{k})$, $\lambda \in \mathbb{R}$,

$L_2 : \vec{r} = (\hat{j} - \hat{k}) + \mu(3\hat{i} + \hat{j} + p\hat{k})$, $\mu \in \mathbb{R}$, and

$L_3 : \vec{r} = \delta(\ell\hat{i} + m\hat{j} + n\hat{k})$, $\delta \in \mathbb{R}$ be three lines such that $L_1$ is perpendicular to $L_2$ and $L_3$ is perpendicular to both $L_1$ and $L_2$. Then the point which lies on $L_3$ is

- **(A)** (–1, 7, 4) ✅
- **(B)** (1, –7, 4)
- **(C)** (1, 7, –4)
- **(D)** (–1, –7, 4)

**Answer:** A

**Solution:**

$L_1 : \vec{r} = (\hat{i} - \hat{j} + 2\hat{k}) + \lambda(\hat{i} - \hat{j} + 2\hat{k})$

$L_2 : \vec{r} = (\hat{j} - \hat{k}) + \mu(3\hat{i} + \hat{j} + p\hat{k})$

$L_3 : \vec{r} = \delta(\ell\hat{i} + m\hat{j} + n\hat{k})$

$L_1 \perp L_2$

$3 - 1 + 2p = 0$

$\Rightarrow p = -1$

$L_3 \perp L_1 \Rightarrow \ell - m + 2n = 0$ .....(1)

$L_2 \perp L_3 \Rightarrow 3\ell + m + np = 0$

$3\ell + m - n = 0$ .....(2)

So, we need to check point which satisfy both equations

(–1, 7, 4) satisfies the line $L_3$


---

## Q73 · Determinants · OK · PDF page 25

Consider the system of linear equations

$x + y + z = 5$, $x + 2y + \lambda^2 z = 9$, $x + 3y + \lambda z = \mu$, where $\lambda, \mu \in \mathbb{R}$. Then, which of the following statement is <strong>NOT</strong> correct?

- **(A)** System has unique solution if $\lambda \neq 1$ and $\mu \neq 13$ ✅
- **(B)** System is inconsistent if $\lambda = 1$ and $\mu \neq 13$
- **(C)** System has infinite number of solutions if $\lambda = 1$ and $\mu = 13$
- **(D)** System is consistent if $\lambda \neq 1$ and $\mu = 13$

**Answer:** A

**Solution:**

Given equation: $x + y + z = 5$

$x + 2y + \lambda^2 z = 9$

$x + 3y + \lambda z = \mu$

$\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & \lambda^2 \\ 1 & 3 & \lambda \end{vmatrix}$

$= -(2\lambda + 1)(\lambda - 1)$

For $\lambda = \frac{-1}{2}$ the equation reduces to

$x + y + z = 5$ ...(i)

$4x + 8y + z = 36$ ...(ii)

$2x + 6y - z = 2\mu$ ...(iii)

Taking $z = k$ in (i) and (ii) and solving for x and y

gives $x = 1 - \frac{7k}{4}$ and $y = 4 + \frac{3k}{4}$

Putting in (iii) gives $\mu = 13$

Hence, for $\lambda = \frac{-1}{2}$ $(\lambda \neq 1)$ & $\mu \neq 13$

The system of equation has no solution.

Hence, statement given in option (1) is not correct.


---

## Q74 · Application of Derivatives · OK · PDF page 26

Let $f(x) = (x + 3)^2(x - 2)^3$, $x \in [-4, 4]$. If M and m are the maximum and minimum values of f, respectively in $[-4, 4]$, then the value of $M - m$ is

- **(A)** 108
- **(B)** 608 ✅
- **(C)** 600
- **(D)** 392

**Answer:** B

**Solution:**

$f(x) = (x + 3)^2(x - 2)^3 \ \forall x \in [-4, 4]$

$f'(x) = 5(x - 2)^2(x + 1)(x + 3)$

Sign variation of $f'(x)$ on $x \in [-4, 4]$: $+$ on $(-4, -3)$, $-$ on $(-3, -1)$, $+$ on $(-1, 2)$, $+$ on $(2, 4)$

By first derivative test

Points of local minimum are

$x = -4$ and $x = -1$

$f(-4) = -216$ and $f(-1) = -108$

Points of local maximum are

$x = -3$ and $x = 4$

$f(-3) = 0$ and $f(4) = 392$

Hence, $M = 392$ and $m = -216$

$M - m = 608$


---

## Q75 · Straight Lines · OK · PDF page 26

If $x^2 - y^2 + 2hxy + 2gx + 2fy + c = 0$ is the locus of a point, which moves such that it is always equidistant from the lines $x + 2y + 7 = 0$ and $2x - y + 8 = 0$, then the value of $g + c + h - f$ equals

- **(A)** 29
- **(B)** 8
- **(C)** 14 ✅
- **(D)** 6

**Answer:** C

**Solution:**

Locus of the point which moves equidistant from given lines $x + 2y + 7 = 0$ and $2x - y + 8 = 0$

$\left(\frac{x + 2y + 7}{\sqrt{1^2 + 2^2}}\right)^2 = \left(\frac{2x - y + 8}{\sqrt{2^2 + 1^2}}\right)^2$

On simplifying

$x^2 - y^2 + \left(-\frac{8}{3}\right)xy + \left(\frac{18}{3}\right)x + \left(\frac{-44}{3}\right)y + 5 = 0$

Given, $x^2 - y^2 + 2hxy + 2gx + 2fy + c = 0$

Hence, $h = -\frac{4}{3}, g = \frac{9}{3}, f = \frac{-22}{3}, c = 5$

$\therefore g + c + h - f = 14$


---

## Q76 · Conic Sections · OK · PDF page 26

Let P be a point on the hyperbola $H : \frac{x^2}{9} - \frac{y^2}{4} = 1$, in the first quadrant such that the area of triangle formed by P and the two foci of H is $2\sqrt{13}$. Then, the square of the distance of P from the origin is

- **(A)** 22 ✅
- **(B)** 20
- **(C)** 26
- **(D)** 18

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-01-30-s2-mat-q76/1.png" alt="Hyperbola with foci F1, F2 on the x-axis, origin O and point P(α, β) on the right branch">

$e = \sqrt{1 + \frac{4}{9}} = \frac{\sqrt{13}}{3}$

$F_1 = (\sqrt{13}, 0)$

$F_2 = (-\sqrt{13}, 0)$

Area of $\Delta PF_1F_2 = 2\sqrt{13}$

$\Rightarrow \frac{1}{2} \cdot \beta(2\sqrt{13}) = 2\sqrt{13}$

$\Rightarrow \beta = 2$

$(\alpha, \beta)$ lie on hyperbola

$\Rightarrow \frac{\alpha^2}{9} - 1 = 1 \Rightarrow \alpha = \sqrt{18} = 3\sqrt{2}$

$\Rightarrow (\alpha, \beta) = (3\sqrt{2}, 2)$

$(\text{Distance of P from origin})^2 = \left(\sqrt{18 + 4}\right)^2 = 22$


---

## Q77 · Sequences and Series · OK · PDF page 27

Let a and b be two distinct real numbers. Let 11<sup>th</sup> term of a GP, whose first term is a and third term is b, is equal to p<sup>th</sup> term of another GP, whose first term is a and fifth term is b. Then p is equal to

- **(A)** 25
- **(B)** 24
- **(C)** 21 ✅
- **(D)** 20

**Answer:** C

**Solution:**

G.P first: $T_1 = a$, $T_3 = b$

$\Rightarrow T_3 = ar^2 = b$

$\Rightarrow r = \pm\sqrt{\frac{b}{a}}$

G.P second: $T_1' = a$, $T_5' = b$

$\Rightarrow T_5' = ar_1^4 = b$

$\Rightarrow r_1 = \pm\left(\frac{b}{a}\right)^{\frac{1}{4}}$

$\Rightarrow T_{11} = ar^{10}$

$T_p' = ar_1^{p-1}$

$\Rightarrow T_{11} = T_p' \Rightarrow r^{10} = r_1^{p-1}$

$\Rightarrow \frac{b^5}{a^5} = \left(\frac{b}{a}\right)^{\frac{p-1}{4}} \Rightarrow \frac{p-1}{4} = 5 \Rightarrow p = 21$


---

## Q78 · Binomial Theorem · BONUS · PDF page 28

Suppose $2 - p, p, 2 - \alpha, \alpha$ are the coefficients of four consecutive terms in the expansion of $(1 + x)^n$. Then the value of $p^2 - \alpha^2 + 6\alpha + 2p$ equals

- **(A)** 8 ✅
- **(B)** 4 ✅
- **(C)** 10 ✅
- **(D)** 6 ✅

**Answer:** A, B, C, D

> ⚠️ Bonus: nCr + nC(r+1) = 2 forces n + 1 = 2, r = 0, but then nC(r+2) + nC(r+3) = 0 ≠ 2, so no such n exists.

**Solution:**

Let 4 consecutive terms

$\Rightarrow {}^nC_r, {}^nC_{r+1}, {}^nC_{r+2}, {}^nC_{r+3}$

$2 - p = {}^nC_r$, $p = {}^nC_{r+1}$ and $2 - \alpha = {}^nC_{r+2}$, $\alpha = {}^nC_{r+3}$

$\Rightarrow {}^nC_r + {}^nC_{r+1} = 2$

Similarly, ${}^nC_{r+2} + {}^nC_{r+3} = 2$

$\Rightarrow {}^{n+1}C_{r+1} = 2$

$\Rightarrow {}^{n+1}C_{r+3} = 2$

$\Rightarrow {}^{n+1}C_{r+1} = {}^{n+1}C_{r+3} \Rightarrow r + 1 = r + 3 \Rightarrow$ absurd

$\Rightarrow (r + 1) + (r + 3) = n + 1$

$\Rightarrow n = 2r + 3$

$\Rightarrow {}^{2r+4}C_{r+1} = 2 \Rightarrow$ no such r exists

Data inconsistent


---

## Q79 · Trigonometric Functions · BONUS · PDF page 28

For $\alpha, \beta \in \left(0, \frac{\pi}{2}\right)$, let $3\sin(\alpha + \beta) = 2\sin(\alpha - \beta)$ and a real number k be such that $\tan\alpha = k\tan\beta$. Then, the value of k is equal to

- **(A)** $\frac{2}{3}$ ✅
- **(B)** – 5 ✅
- **(C)** 5 ✅
- **(D)** $-\frac{2}{3}$ ✅

**Answer:** A, B, C, D

> ⚠️ Bonus: the identity gives tan α = −5 tan β (formally k = −5, option 2), which is impossible for α, β in (0, π/2).

**Solution:**

$3\sin(\alpha + \beta) = 2\sin(\alpha - \beta)$

$\frac{\sin(\alpha + \beta)}{\sin(\alpha - \beta)} = \frac{2}{3}$

$\frac{\sin(\alpha + \beta) + \sin(\alpha - \beta)}{\sin(\alpha + \beta) - \sin(\alpha - \beta)} = \frac{2 + 3}{2 - 3}$

$\frac{2\sin\alpha\cos\beta}{2\sin\beta\cos\alpha} = -5$

$\Rightarrow \tan\alpha = -5\tan\beta$

Not possible because $\alpha, \beta \in \left(0, \frac{\pi}{2}\right) \Rightarrow \tan\alpha, \tan\beta \gt 0$

$\Rightarrow$ Data inconsistent


---

## Q80 · Integrals · OK · PDF page 28

Let $f : \mathbb{R} \rightarrow \mathbb{R}$ be defined as $f(x) = ae^{2x} + be^x + cx$. If $f(0) = -1$, $f'(\log_e 2) = 21$ and $\int_0^{\log_e 4} (f(x) - cx)\,dx = \frac{39}{2}$, then the value of $|a + b + c|$ equals

- **(A)** 12
- **(B)** 16
- **(C)** 10
- **(D)** 8 ✅

**Answer:** D

**Solution:**

$f(x) = ae^{2x} + be^x + cx$

$f(0) = a + b = -1$ ...(1)

$f'(x) = 2ae^{2x} + be^x + c$

$f'(\ln 2) = 2ae^{\ln 4} + be^{\ln 2} + c$

$= 8a + 2b + c = 21$ ...(2)

$\Rightarrow \int_0^{\ln 4} (f(x) - cx)\,dx = \int_0^{\ln 4} (ae^{2x} + be^x)\,dx$

$= \left.\frac{ae^{2x}}{2} + be^x\right|_0^{\ln 4} = \left(\frac{a}{2}(16) + b(4)\right) - \left(\frac{a}{2} + b\right)$

$= 8a + 4b - \frac{a}{2} - b = \frac{15a}{2} + 3b = \frac{39}{2}$

$\Rightarrow 15a + 6b = 39$ ...(3)

Using (1), (2) and (3)

$a = 5, b = -6, c = -7 \Rightarrow |a + b + c| = 8$


---

## Q81 · Permutations and Combinations · OK · PDF page 29

In an examination of Mathematics paper, there are 20 questions of equal marks and the questions paper is divided into three sections: A, B and C. A student is required to attempt total 15 questions taking at least 4 questions from each section. If section A has 8 questions, section B has 6 questions and section C has 6 questions then the total number of ways a student can select 15 questions is \_\_\_\_\_\_\_\_.


**Answer:** 11376 (± 0)

**Solution:**

<table><tr><th>A</th><th>B</th><th>C</th><th>No. of ways</th><th>Total</th></tr><tr><td>4</td><td>5</td><td>6</td><td>${}^8C_4\,{}^6C_5\,{}^6C_6$</td><td>$6 \times {}^8C_4$</td></tr><tr><td>4</td><td>6</td><td>5</td><td>${}^8C_4\,{}^6C_6\,{}^6C_5$</td><td>$6 \times {}^8C_4$</td></tr><tr><td>7</td><td>4</td><td>4</td><td>${}^8C_7\,{}^6C_4\,{}^6C_4$</td><td>$8 \times (15)^2$</td></tr><tr><td>6</td><td>5</td><td>4</td><td>${}^8C_6\,{}^6C_5\,{}^6C_4$</td><td>$28 \times 6 \times 15$</td></tr><tr><td>6</td><td>4</td><td>5</td><td>${}^8C_6\,{}^6C_4\,{}^6C_5$</td><td>$28 \times 15 \times 6$</td></tr><tr><td>5</td><td>5</td><td>5</td><td>${}^8C_5\,{}^6C_5\,{}^6C_5$</td><td>${}^8C_5 \times 36$</td></tr><tr><td>5</td><td>6</td><td>4</td><td>${}^8C_5\,{}^6C_6\,{}^6C_4$</td><td>${}^8C_5 \times 15$</td></tr><tr><td>5</td><td>4</td><td>6</td><td>${}^8C_5\,{}^6C_4\,{}^6C_6$</td><td>${}^8C_5 \times 15$</td></tr></table>

Total ways of select = 11376


---

## Q82 · Complex Numbers and Quadratic Equations · OK · PDF page 29

The number of real solution of the equation $x(x^2 + 3|x| + 5|x - 1| + 6|x - 2|) = 0$ is \_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$x = 0$ and $x^2 + 3|x| + 5|x - 1| + 6|x - 2| = 0$ (all the terms are positive so no real values)

only solution $x = 0$

No. of solution = 1


---

## Q83 · Sequences and Series · OK · PDF page 29

Let $S_n$ be the sum to n-terms of an arithmetic progression 3, 7, 11, ...... If $40 \lt \left(\frac{6}{n(n + 1)}\sum_{k=1}^{n} S_k\right) \lt 42$, then n equals \_\_\_\_\_.


**Answer:** 9 (± 0)

**Solution:**

$S_k = 3 + 7 + 11 + \ldots$ up to k term

$= \frac{k}{2}[6 + (k - 1)4] = k(2k + 1)$

$\sum_{k=1}^{n}(2k^2 + k) = \frac{2n(n + 1)(2n + 1)}{6} + \frac{n(n + 1)}{2}$

$40 \lt 2(2n + 1) + 3 \lt 42$

$35 \lt 4n \lt 37$

$8.75 \lt n \lt 9.25$

$\Rightarrow n = 9$


---

## Q84 · Application of Integrals · OK · PDF page 30

The area of the region enclosed by the parabola $(y - 2)^2 = x - 1$, the line $x - 2y + 4 = 0$ and the positive coordinate axes is \_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

Solving $y - 2 = \frac{x}{2}$ and $(y - 2)^2 = x - 1$

We will get $x = 2, y = 3$

<img src="images/jeemain-2024-01-30-s2-mat-q84/1.png" alt="Shaded region bounded by the parabola, the line x − 2y + 4 = 0 and the positive axes, with (0, 2) and (0, 3) marked">

Area $= \int_0^3 (x_P - x_L)\,dy$

$= \int_0^3 ((y - 2)^2 + 1 - 2y + 4)\,dy$

$\int_0^3 (y - 3)^2\,dy = \left[\frac{(y - 3)^3}{3}\right]_0^3 = 9$

$\therefore$ Required area $= 9 - \frac{1}{2} \times 4 \times 2 = 5$


---

## Q85 · Relations and Functions · OK · PDF page 30

The number of symmetric relations defined on the set $\left\lbrace 1, 2, 3, 4 \right\rbrace$ which are not reflexive is \_\_\_\_\_\_.


**Answer:** 960 (± 0)

**Solution:**

$A = \left\lbrace 1, 2, 3, 4 \right\rbrace$

$n(A) = 4$

Number of symmetric relations $= 2^{\frac{n^2 + n}{2}} = 2^{10}$ $(\because n = 4)$

Number of reflexive and symmetric relations $= 2^{\frac{n^2 - n}{2}} = 2^6$ $(\because n = 4)$

$\therefore$ Number of relations which is symmetric but not reflexive $= 2^{10} - 2^6 = 960$


---

## Q86 · Binomial Theorem · OK · PDF page 31

Let $\alpha = \sum_{k=0}^{n}\left(\frac{({}^nC_k)^2}{k + 1}\right)$ and $\beta = \sum_{k=0}^{n-1}\left(\frac{{}^nC_k\,{}^nC_{k+1}}{k + 2}\right)$. If $5\alpha = 6\beta$, then n equals \_\_\_\_\_.


**Answer:** 10 (± 0)

**Solution:**

$\alpha = \sum_{k=0}^{n} \frac{{}^nC_k \cdot {}^nC_k}{k + 1} \times \frac{n + 1}{n + 1}$

$= \frac{1}{n + 1}\sum_{k=0}^{n} {}^{n+1}C_{k+1} \cdot {}^nC_{n-k}$ $\quad \because \left(\frac{n + 1}{k + 1} \cdot {}^nC_k = {}^{n+1}C_{k+1}\right)$

$\alpha = \frac{1}{n + 1}\,{}^{2n+1}C_{n+1}$

$\beta = \sum_{k=0}^{n-1} \frac{{}^nC_k \cdot {}^nC_{k+1}}{k + 2} \times \frac{n + 1}{n + 1}$

$= \frac{1}{n + 1}\sum_{k=0}^{n-1} {}^nC_{n-k} \cdot {}^{n+1}C_{k+2}$

$= \frac{1}{n + 1}\,{}^{2n+1}C_{n+2}$

$\Rightarrow \frac{\beta}{\alpha} = \frac{{}^{2n+1}C_{n+2}}{{}^{2n+1}C_{n+1}} = \frac{2n + 1 - (n + 2) + 1}{n + 2}$

$\frac{\beta}{\alpha} = \frac{n}{n + 2} = \frac{5}{6}$

$\Rightarrow n = 10$


---

## Q87 · Three Dimensional Geometry · OK · PDF page 31

Let a line passing through the point $(-1, 2, 3)$ intersect the lines $L_1 : \frac{x - 1}{3} = \frac{y - 2}{2} = \frac{z + 1}{-2}$ at $M(\alpha, \beta, \gamma)$ and $L_2 : \frac{x + 2}{-3} = \frac{y - 2}{-2} = \frac{z - 1}{4}$ at $N(a, b, c)$. Then the value of $\frac{(\alpha + \beta + \gamma)^2}{(a + b + c)^2}$ equals \_\_\_\_\_.


**Answer:** 196 (± 0)

**Solution:**

$M \equiv (\alpha, \beta, \gamma) \equiv (3\lambda + 1, 2\lambda + 2, -2\lambda - 1)$

$N \equiv (a, b, c) \equiv (-3t - 2, -2t + 2, 4t + 1)$

$A(-1, 2, 3)$

Direction ratios of line passing through $A(-1, 2, 3)$ are $3\lambda + 2, 2\lambda, -2\lambda - 4$ or $-3t - 1, -2t, 4t - 2$

$\Rightarrow \frac{3\lambda + 2}{-3t - 1} = \frac{2\lambda}{-2t} = \frac{-2\lambda - 4}{4t - 2}$

$\Rightarrow \lambda = 4, t = 2$

$\Rightarrow M(13, 10, -9), N(-8, -2, 9)$

$\Rightarrow \left(\frac{\alpha + \beta + \gamma}{a + b + c}\right)^2 = 196$


---

## Q88 · Statistics · OK · PDF page 32

The variance $\sigma^2$ of the data

<table><tr><th>$x_i$</th><td>0</td><td>1</td><td>5</td><td>6</td><td>10</td><td>12</td><td>17</td></tr><tr><th>$f_i$</th><td>3</td><td>2</td><td>3</td><td>2</td><td>6</td><td>3</td><td>3</td></tr></table>

is \_\_\_\_\_\_.


**Answer:** 29 (± 0)

**Solution:**

$\bar{x} = \frac{3 \times 0 + 2 \times 1 + 3 \times 5 + 2 \times 6 + 6 \times 10 + 3 \times 12 + 3 \times 17}{3 + 2 + 3 + 2 + 6 + 3 + 3}$

$= 8$

$\sigma^2 = \frac{1}{22}\left(3 \times (8 - 0)^2 + 2 \times (8 - 1)^2 + 3 \times (8 - 5)^2 + 2 \times (8 - 6)^2 + 6 \times (8 - 10)^2 + 3 \times (8 - 12)^2 + 3 \times (8 - 17)^2\right)$

$= \frac{1}{22}(640) = 29.09$


---

## Q89 · Conic Sections · OK · PDF page 32

Consider two circles $C_1 : x^2 + y^2 = 25$ and $C_2 : (x - \alpha)^2 + y^2 = 16$, where $\alpha \in (5, 9)$. Let the angle between the two radii (one to each circle) drawn from one of the intersection points of $C_1$ and $C_2$ be $\sin^{-1}\left(\frac{\sqrt{63}}{8}\right)$. If the length of common chord of $C_1$ and $C_2$ is $\beta$, then the value of $(\alpha\beta)^2$ equals \_\_\_\_\_\_.


**Answer:** 1575 (± 0)

**Solution:**

<img src="images/jeemain-2024-01-30-s2-mat-q89/1.png" alt="Circles C1 centred at A(0, 0) with radius 5 and C2 centred at B(α, 0) with radius 4, meeting at P; common chord through M">

$\because \sin\theta = \frac{\sqrt{63}}{8}$

area of $\Delta ABP = \frac{1}{2} \times \alpha \times \frac{\beta}{2} = \frac{1}{2} \times 5 \times 4 \times \sin\theta$

$\alpha\beta = 5\sqrt{63} \Rightarrow (\alpha\beta)^2 = 25 \times 63 = 1575$


---

## Q90 · Differential Equations · OK · PDF page 32

Let $Y = Y(X)$ be a curve lying in the first quadrant such that the area enclosed by the line $Y - y = Y'(x)(X - x)$ and the co-ordinate axes, where (x, y) is any point on the curve, is always $\frac{-y^2}{2Y'(x)} + 1$, $Y'(x) \neq 0$. If $Y(1) = 1$, then $12Y(2)$ equals \_\_\_\_\_.


**Answer:** 20 (± 0)

**Solution:**

<img src="images/jeemain-2024-01-30-s2-mat-q90/1.png" alt="Curve Y = Y(x) with tangent at (x, y) meeting the y-axis at (0, y − xY'(x)) and the x-axis at (x − y/Y'(x), 0)">

$\Rightarrow \frac{1}{2}(y - xY'(x))\left(x - \frac{y}{Y'(x)}\right) = -\frac{y^2}{2Y'(x)} + 1$

$(y - xY'(x))(xY'(x) - y) = -y^2 + 2Y'(x)$

$yxY'(x) - y^2 - x^2(Y'(x))^2 + xyY'(x) = -y^2 + 2Y'(x)$

$\left(y - x\frac{dy}{dx}\right)\left(x\frac{dy}{dx} - y\right) = -y^2 + 2\frac{dy}{dx}$

$-y^2 - x^2\left(\frac{dy}{dx}\right)^2 + 2xy\left(\frac{dy}{dx}\right) = -y^2 + 2\frac{dy}{dx}$

$-x^2\frac{dy}{dx} + 2xy = 2$

$\Rightarrow \frac{dy}{dx} + \left(-\frac{2}{x}\right)y = \left(-\frac{2}{x^2}\right)$

I.F. $= \frac{1}{x^2}$

$\Rightarrow$ Solution is $\frac{y}{x^2} = \frac{-2 \cdot x^{-3}}{-3} + c$, $\because y(1) = 1$

$\Rightarrow c = \frac{1}{3}$

$\frac{y}{x^2} = \frac{2}{3x^3} + \frac{1}{3}$, when $x = 2$, $y = 4\left(\frac{1}{12} + \frac{1}{3}\right) = \frac{5}{3}$

$\Rightarrow 12y(2) = 20$
