# 4 Sep 2020 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-04-s2/resonance_Mathematics.pdf`


---

## Q1 · Differential Equations · OK · PDF page 3

Let $f : (0, \infty) \to (0, \infty)$ be a differentiable function such that $f(1) = e$ and $\lim_{t \to x}\frac{t^2 f^2(x) - x^2 f^2(t)}{t - x} = 0$. If $f(x) = 1$, then $x$ is equal to :

- **(A)** $\frac{1}{e}$ ✅
- **(B)** $2e$
- **(C)** $\frac{1}{2e}$
- **(D)** $e$

**Answer:** A

**Solution:**

$\lim_{t \to x}\frac{t^2 f^2(x) - x^2 f^2(t)}{t - x} = 0$

using L'Hospital

$\lim_{t \to x}\frac{2t f^2(x) - x^2\, 2f(t) f'(t)}{1} = 0$

$x^2\, 2f(x) f'(x) - 2x f^2(x) = 0$

$2x f(x)[x f'(x) - f(x)] = 0$

$f(x) \ne 0$ so $x f'(x) = f(x)$

$x\frac{dy}{dx} = y$

$\frac{1}{y}dy = \frac{1}{x}dx$

Integration $\ell n\, y = \ell n\, x + \ell n\, c$

$y = cx \Rightarrow f(x) = cx$

Now $f(1) = c = e$

so $f(x) = ex$

now $f(x) = 1$

$ex = 1 \Rightarrow x = \frac{1}{e}$


---

## Q2 · Sets · OK · PDF page 3

Contrapositive of the statement :

'If a function f is differentiable at a, then it is also continuous at a', is :

- **(A)** If a function f is not continuous at a, then it is not differentiable at a. ✅
- **(B)** If a function f is continuous at a, then it is differentiable at a.
- **(C)** If a function f is not continuous at a. then it is differentiable at a.
- **(D)** If a function f is continuous at a, then it is not differentiable at a.

**Answer:** A

**Solution:**

Contrapositive of $p \Rightarrow q$ is $\sim q \Rightarrow \sim p$


---

## Q3 · Differential Equations · OK · PDF page 4

The solution of the differential equation $\frac{dy}{dx} - \frac{y + 3x}{\log_e(y + 3x)} + 3 = 0$ is

(where C is a constant of integration)

- **(A)** $x - 2\log_e(y + 3x) = C$
- **(B)** $x - \log_e(y + 3x) = C$
- **(C)** $y + 3x - \frac{1}{2}(\log_e x)^2 = C$
- **(D)** $y - \frac{1}{2}(\log_e(y + 3x))^2 = C$ ✅

**Answer:** D

> ⚠️ The printed option (4) has y where the working gives x (the working leads to x - (1/2)(log\_e(y + 3x))^2 = C), and option (3) has log\_e x; the answer key is option (4).

**Solution:**

$\frac{dy}{dx} - \frac{y + 3x}{\ln(y + 3x)} + 3 = 0$

$\frac{dy}{dx} + 3 = \frac{y + 3x}{\ln(y + 3x)}$

$\frac{d}{dx}(y + 3x) = \frac{y + 3x}{\ln(y + 3x)}$

$\int\frac{\ell n(y + 3x)}{(y + 3x)}d(y + 3x) = \int dx$

Let $\ln(y + 3x) = t$

$\frac{1}{(y + 3x)}d(y + 3x) = dt$

$\int t\,dt = \int dx$

$\frac{t^2}{2} = x + c$

$\frac{(\ell n(y + 3x))^2}{2} = x + c$


---

## Q4 · Binomial Theorem · OK · PDF page 4

If for some positive integer $n$, the coefficients of three consecutive terms in the binomial expansion of $(1 + x)^{n+5}$ are in the ratio $5 : 10 : 14$, then the largest coefficient in the expansion is :

- **(A)** 330
- **(B)** 252
- **(C)** 792
- **(D)** 462 ✅

**Answer:** D

**Solution:**

Let three consecutive terms be $T_r,\ T_{r+1},\ T_{r+2}$

Hence $\frac{T_r}{T_{r+1}} = \frac{5}{10}$ and $\frac{T_{r+1}}{T_{r+2}} = \frac{10}{14}$

$\frac{T_{r+1}}{T_r} = 2$ and $\frac{{}^{n+5}C_r}{{}^{n+5}C_{r+1}} = \frac{5}{7}$

$\frac{{}^{n+5}C_r}{{}^{n+5}C_{r-1}} = 2$ and $\frac{{}^{n+5}C_{r+1}}{{}^{n+5}C_r} = \frac{7}{5}$

$\frac{(n + 5) - r + 1}{r} = 2$ and $\frac{(n + 5) - (r + 1) + 1}{r + 1} = \frac{7}{5}$

$n - r + 6 = 2r$ and $\frac{n - r + 5}{r + 1} = \frac{7}{5}$

$n - 3r + 6 = 0$ ....... (i)

$5n - 5r + 25 = 7r + 7$

$5n - 12r + 18 = 0$ .... (ii)

Multiply equation (i) by 5

$5n - 15r + 30 = 0$

$5n - 12r + 18 = 0$

Subtracting, $-3r + 12 = 0 \Rightarrow r = 4,\ n = 6$

hence greatest coefficient will be of middle term $= {}^{n+5}C_5 = {}^{11}C_5 = 462$


---

## Q5 · Conic Sections · OK · PDF page 5

The circle passing through the intersection of the circles, $x^2 + y^2 - 6x = 0$ and $x^2 + y^2 - 4y = 0$, having its centre on the line, $2x - 3y + 12 = 0$, also passes through the point :

- **(A)** $(1, -3)$
- **(B)** $(-1, 3)$
- **(C)** $(-3, 6)$ ✅
- **(D)** $(-3, 1)$

**Answer:** C

**Solution:**

By family of circle, passing through intersection of given circle will be member of

$S_1 + \lambda S_2 = 0$ family $(\lambda \ne 1)$

$(x^2 + y^2 - 6x) + \lambda(x^2 + y^2 - 4y) = 0$

$(\lambda + 1)x^2 + (\lambda + 1)y^2 - 6x - 4\lambda y = 0$

$x^2 + y^2 - \frac{6}{\lambda + 1}x - \frac{4\lambda}{\lambda + 1}y = 0$

Centre $\left(\frac{3}{\lambda + 1}, \frac{2\lambda}{\lambda + 1}\right)$

centre lies on $2x - 3y + 12 = 0$

$2\left(\frac{3}{\lambda + 1}\right) - 3\left(\frac{2\lambda}{\lambda + 1}\right) + 12 = 0$

$6\lambda + 18 = 0$

$\lambda = -3$

Circle $x^2 + y^2 + 3x - 6y = 0$


---

## Q6 · Probability · OK · PDF page 5

In a game two players A and B take turns in throwing a pair of fair dice starting with player A and total of scores on the two dice, in each throw is noted. A wins the game if he throws a total of 6 before B throws a total of 7 and B wins the game if he throws a total of 7 before A throws a total of six. The game stops as soon as either of the players wins. The probability of A winning the game is :

- **(A)** $\frac{30}{61}$ ✅
- **(B)** $\frac{5}{6}$
- **(C)** $\frac{5}{31}$
- **(D)** $\frac{31}{61}$

**Answer:** A

**Solution:**

sum $6 \to (1, 5), (5, 1), (3, 3), (2, 4), (4, 2)$

sum $4 \to (1, 6), (6, 1), (5, 2), (2, 5), (3, 4), (4, 3)$

$P(A\text{ wins}) = P(A) + P(\bar{A})\cdot P(\bar{B})\cdot P(A) + P(\bar{A})P(\bar{B})\cdot P(\bar{A})\cdot P(\bar{B})\cdot P(A) + \ldots$

this is infinite G.P. with common ratio $P(\bar{A}) \times P(\bar{B})$

Probability A wins $= \frac{P(A)}{1 - P(\bar{A})P(\bar{B})}$

$= \frac{\frac{5}{36}}{1 - \frac{31}{36}\cdot\frac{30}{36}} = \frac{30}{61}$


---

## Q7 · Trigonometric Functions · OK · PDF page 6

The angle of elevation of a cloud C from a point P, 200 m above a still lake is $30^\circ$. If the angle of depression of the image of C in the lake from the point P is $60^\circ$, then PC (in m) is equal to

- **(A)** 100
- **(B)** $400\sqrt{3}$
- **(C)** $200\sqrt{3}$
- **(D)** 400 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2020-09-04-s2-mat-q7/1.png" alt="Diagram: point P is 200 m above the lake surface (Q is the point of the lake directly below P). Cloud C is at height x above the horizontal line PE through P, with E on the vertical through C, PE = y. The angle of elevation of C from P is 30 degrees. The image D of C in the lake is at depth x + 200 below the lake surface, and the angle of depression of D from P is 60 degrees.">

$\tan 30^\circ = \frac{x}{y} = \frac{1}{\sqrt{3}} \Rightarrow y = \sqrt{3}x$ and $\tan 60^\circ = \frac{x + 400}{y}$

$x + 400 = 3x$

$2x = 400,\ x = 200$

$\sin 30^\circ = \frac{200}{PC} \Rightarrow PC = 400$


---

## Q8 · Continuity and Differentiability · OK · PDF page 6

The function $f(x) = \begin{cases}\frac{\pi}{4} + \tan^{-1}x, & |x| \le 1 \\ \frac{1}{2}(|x| - 1), & |x| \gt 1\end{cases}$ is :

- **(A)** continuous on $R - \{-1\}$ and differentiable on $R - \{-1, 1\}$.
- **(B)** both continuous and differentiable on $R - \{-1\}$.
- **(C)** both continuous and differentiable on $R - \{1\}$
- **(D)** continuous on $R - \{1\}$ and differentiable on $R - \{-1, 1\}$. ✅

**Answer:** D

**Solution:**

$f(x) = \begin{cases}\frac{\pi}{4} + \tan^{-1}x, & |x| \le 1 \\ \frac{1}{2}(|x| - 1), & |x| \gt 1\end{cases}$

Graph of f(x) is

<img src="images/jeemain-2020-09-04-s2-mat-q8/1.png" alt="Graph of f(x): for x less than -1 a falling straight line reaches the x-axis at the point (-1, 0), drawn as a solid dot. From there an S-shaped curve rises through the y-axis at pi/4 to a solid dot at x = 1 at height pi/2. Beyond x = 1 a rising straight line starts from an open circle at (1, 0).">

$f(x)$ is continuous on $R - \{1\}$

$f(x)$ is differentiable on $R - \{-1, 1\}$


---

## Q9 · Determinants · OK · PDF page 7

Suppose the vectors $x_1, x_2$ and $x_3$ are the solutions of the system of linear equations, $Ax = b$ when the vector $b$ on the right side is equal to $b_1, b_2$ and $b_3$ respectively. If

$x_1 = \begin{bmatrix}1\\1\\1\end{bmatrix},\ x_2 = \begin{bmatrix}0\\2\\1\end{bmatrix},\ x_3 = \begin{bmatrix}0\\0\\1\end{bmatrix},\ b_1 = \begin{bmatrix}1\\0\\0\end{bmatrix},\ b_2 = \begin{bmatrix}0\\2\\0\end{bmatrix}$ and $b_3 = \begin{bmatrix}0\\0\\2\end{bmatrix}$, then the determinant of A is equal to :

- **(A)** $\frac{3}{2}$
- **(B)** 4
- **(C)** $\frac{1}{2}$
- **(D)** 2 ✅

**Answer:** D

**Solution:**

Let $A = \begin{bmatrix}\alpha_1 & \alpha_2 & \alpha_3\\ \beta_1 & \beta_2 & \beta_3\\ \gamma_1 & \gamma_2 & \gamma_3\end{bmatrix}$

$Ax_1 = b_1 \Rightarrow \begin{bmatrix}\alpha_1 & \alpha_2 & \alpha_3\\ \beta_1 & \beta_2 & \beta_3\\ \gamma_1 & \gamma_2 & \gamma_3\end{bmatrix}\begin{bmatrix}1\\1\\1\end{bmatrix} = \begin{bmatrix}1\\0\\0\end{bmatrix}$

$\alpha_1 + \alpha_2 + \alpha_3 = 1$

$\beta_1 + \beta_2 + \beta_3 = 0$

$\gamma_1 + \gamma_2 + \gamma_3 = 0$

similar $2\alpha_2 + \alpha_3 = 0$ and $\alpha_3 = 0$

$2\beta_2 + \beta_3 = 2$ and $\beta_3 = 0$

$2\gamma_2 + \gamma_3 = 0$ and $\gamma_3 = 2$

$\therefore\ \alpha_2 = 0,\ \beta_2 = 1,\ \gamma_2 = -1$,

$\alpha_1 = 1,\ \beta_1 = -1,\ \gamma_1 = -1$

$A = \begin{vmatrix}1 & 0 & 0\\ -1 & 1 & 0\\ -1 & -1 & 2\end{vmatrix}\ \therefore\ |A| = 2$


---

## Q10 · Sequences and Series · OK · PDF page 8

Let $a_1, a_2, \ldots a_n$ be a given A.P. whose common difference is an integer and $S_n = a_1 + a_2 + \ldots + a_n$. If $a_1 = 1,\ a_n = 300$ and $15 \le n \le 50$, then the ordered pair $(S_{n-4}, a_{n-4})$ is equal to :

- **(A)** (2490, 248) ✅
- **(B)** (2490, 249)
- **(C)** (2480, 249)
- **(D)** (2480, 248)

**Answer:** A

**Solution:**

$a_n = a_1 + (n - 1)d \Rightarrow 300 = 1 + (n - 1)d$

$\Rightarrow d = \frac{299}{(n - 1)} = \frac{13 \times 23}{(n - 1)} = \text{integer}$

so $n - 1 = \pm 13, \pm 23, \pm 299, \pm 1$

$\Rightarrow n = 14, -12, 24, -22, 300, -298, 2, 0$

But $n \in [15, 50] \Rightarrow n = 24 \Rightarrow d = 13$

Hence $S_{n-4} = S_{20} = \frac{20}{2}[2(1) + (20 - 1)(13)] = 10[2 + 247] = 2490$

$a_{n-4} = a_{20} = a_1 + 19d = 1 + 19 \times 13 = 1 + 247 = 248$


---

## Q11 · Sets · OK · PDF page 8

Let $\bigcup_{i=1}^{50} X_i = \bigcup_{i=1}^{n} Y_i = T$, where each $X_i$ contains 10 elements and each $Y_i$ contains 5 elements. If each element of the set T is an element of exactly 20 of sets $X_i$'s and exactly 6 of sets $Y_i$'s then n is equal to :

- **(A)** 45
- **(B)** 15
- **(C)** 30 ✅
- **(D)** 50

**Answer:** C

**Solution:**

$\bigcup_{i=1}^{50} X_i = \bigcup_{i=1}^{n} Y_i = Z$

$\therefore\ \frac{10 \times 50}{20} = \frac{5n}{6} \Rightarrow n = 30$


---

## Q12 · Application of Derivatives · OK · PDF page 8

The area (in sq. units) of the largest rectangle ABCD whose vertices A and B lie on the x-axis and vertices C and D lie on the parabola, $y = x^2 - 1$ below the x-axis, is :

- **(A)** $\frac{1}{3\sqrt{3}}$
- **(B)** $\frac{4}{3}$
- **(C)** $\frac{4}{3\sqrt{3}}$ ✅
- **(D)** $\frac{2}{3\sqrt{3}}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-09-04-s2-mat-q12/1.png" alt="Diagram: an upward-opening parabola with its vertex below the x-axis and the y-axis through it. A rectangle has its top side AB on the x-axis (B on the left, A on the right) and its bottom corners C (left) and D (right) on the parabola.">

$A(\alpha, 0),\ B(-\alpha, 0)$

$\Rightarrow D(\alpha, \alpha^2 - 1)$

Area (ABCD) $= (AB)(AD)$

$\Rightarrow S = (2\alpha)(1 - \alpha^2) = 2\alpha - 2\alpha^3$

$\frac{ds}{d\alpha} = 2 - 6\alpha^2 = 0 \Rightarrow \alpha^2 = \frac{1}{3} \Rightarrow \alpha = \frac{1}{\sqrt{3}}$

Area $= 2\alpha - 2\alpha^3 = \frac{2}{\sqrt{3}} - \frac{2}{3\sqrt{3}} = \frac{4}{3\sqrt{3}}$


---

## Q13 · Conic Sections · OK · PDF page 9

Let $x = 4$ be a directrix to an ellipse whose centre is at the origin and its eccentricity is $\frac{1}{2}$. If $P(1, \beta),\ \beta \gt 0$ is a point on this ellipse, then the equation of the normal to it at P is

- **(A)** $7x - 4y = 1$
- **(B)** $4x - 2y = 1$ ✅
- **(C)** $8x - 2y = 5$
- **(D)** $4x - 3y = 2$

**Answer:** B

**Solution:**

$\frac{a}{e} = 4 \Rightarrow a = 4e \Rightarrow a = 2$

$b^2 = a^2(1 - e^2) = 3$

$(1, \beta)$ lies on $\frac{x^2}{4} + \frac{y^2}{3} = 1 \Rightarrow \frac{1}{4} + \frac{\beta^2}{3} = 1 \Rightarrow \beta^2 = \frac{9}{4} \Rightarrow \beta = \frac{3}{2}\ (\because \beta \gt 0)$

Normal at $(1, \beta) \Rightarrow \frac{a^2 x}{1} - \frac{b^2 y}{\beta} = a^2 - b^2 \Rightarrow 4x - \frac{3y}{\beta} = 1$

so equation of normal is $4x - 2y = 1$


---

## Q14 · Three Dimensional Geometry · OK · PDF page 9

The distance of the point $(1, -2, 3)$ from the plane $x - y + z = 5$ measured parallel to the line $\frac{x}{2} = \frac{y}{3} = \frac{z}{-6}$ is :

- **(A)** $\frac{1}{7}$
- **(B)** 7
- **(C)** 1 ✅
- **(D)** $\frac{7}{5}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-09-04-s2-mat-q14/1.png" alt="Diagram: a horizontal line representing the plane, with a slanted line for x/2 = y/3 = z/(-6) crossing it. The point P(1, -2, 3) lies above the plane; a line from P parallel to the given line meets the plane at Q.">

Equation PQ

$\frac{x - 1}{2} = \frac{y + 2}{3} = \frac{z - 3}{-6} = \lambda$

Let $Q \equiv (2\lambda + 1,\ 3\lambda - 2,\ -6\lambda + 3)$

Q lies on $x - y + z = 5$

$\Rightarrow (2\lambda + 1) - (3\lambda - 2) + (-6\lambda + 3) = 5 \Rightarrow \lambda = \frac{1}{7} \Rightarrow Q \equiv \left(\frac{9}{7}, -\frac{11}{7}, \frac{15}{7}\right)$

$PQ = \sqrt{\left(1 - \frac{9}{7}\right)^2 + \left(-2 + \frac{11}{7}\right)^2 + \left(3 - \frac{15}{7}\right)^2} = 1$


---

## Q15 · Straight Lines · OK · PDF page 10

If the perpendicular bisector of the line segment joining the points $P(1, 4)$ and $Q(k, 3)$ has y-intercept equal to $-4$, then a value of k is :

- **(A)** $\sqrt{15}$
- **(B)** $-4$ ✅
- **(C)** $-2$
- **(D)** $\sqrt{14}$

**Answer:** B

> ⚠️ The working ends with k = 4, but k^2 = 16 gives k = +4 or -4 and only -4 is among the options; the answer key is option (2), -4.

**Solution:**

Mid point PQ $\left(\frac{k + 1}{2}, \frac{7}{2}\right)$

and slope of PQ $= \frac{1}{1 - k}$

so equation of perpendicular bisector of PQ

$y - \frac{7}{2} = (k - 1)\left(x - \frac{k + 1}{2}\right)$ .........(1)

Now it's y intercept $= -4$

so equation (1) satisfy $(0, -4)$

$\Rightarrow -\frac{15}{2} = -\left(\frac{k^2 - 1}{2}\right)$

$k^2 = 16 \Rightarrow k = 4$


---

## Q16 · Integrals · OK · PDF page 10

The integral $\int_{\pi/6}^{\pi/3}\tan^3 x \cdot \sin^2 3x\,(2\sec^2 x \sin^2 3x + 3\tan x \sin 6x)\,dx$ is equal to :

- **(A)** $-\frac{1}{9}$
- **(B)** $\frac{9}{2}$
- **(C)** $-\frac{1}{18}$ ✅
- **(D)** $\frac{7}{18}$

**Answer:** C

**Solution:**

$\int_{\pi/6}^{\pi/3}\left(\frac{\frac{d}{dx}(\tan^4 x)}{2}\sin^4 3x + \tan^4 x \cdot \frac{\frac{d}{dx}(\sin^4 3x)}{2}\right)dx = \frac{1}{2}\int_{\pi/6}^{\pi/3}\frac{d}{dx}(\tan^4 x \cdot \sin^4 3x)\,dx$

$= \frac{1}{2}\left[\tan^4 x \cdot \sin^4 3x\right]_{\pi/6}^{\pi/3} = \frac{1}{2}\left[(\sqrt{3})^4 \times 0 - \frac{1}{(\sqrt{3})^4}\right] = -\frac{1}{2} \times \frac{1}{9} = -\frac{1}{18}$


---

## Q17 · Trigonometric Functions · OK · PDF page 10

The minimum value of $2^{\sin x} + 2^{\cos x}$ is :

- **(A)** $2^{-1 + \frac{1}{\sqrt{2}}}$
- **(B)** $2^{-1 + \sqrt{2}}$
- **(C)** $2^{1 - \sqrt{2}}$
- **(D)** $2^{1 - \frac{1}{\sqrt{2}}}$ ✅

**Answer:** D

**Solution:**

Using A.M. $\ge$ G.M.

$\frac{2^{\sin x} + 2^{\cos x}}{2} \ge \sqrt{2^{\sin x} \cdot 2^{\cos x}}$

$\frac{2^{\sin x} + 2^{\cos x}}{2} \ge 2^{\frac{\sin x + \cos x}{2}}$ ...(i)

Now $-\sqrt{2} \le \sin x + \cos x \le \sqrt{2}$

so $-\frac{1}{\sqrt{2}} \le \frac{\sin x + \cos x}{2} \le \frac{1}{\sqrt{2}}$

minimum value of $2^{\frac{\sin x + \cos x}{2}} = 2^{-\frac{1}{\sqrt{2}}}$

so by (i)

minimum value of $\frac{2^{\sin x} + 2^{\cos x}}{2} = 2^{-\frac{1}{\sqrt{2}}}$

minimum value of $2^{\sin x} + 2^{\cos x} = 2^1 \cdot 2^{-\frac{1}{\sqrt{2}}} = 2^{1 - \frac{1}{\sqrt{2}}}$


---

## Q18 · Complex Numbers and Quadratic Equations · OK · PDF page 11

If a and b are real numbers such that $(2 + \alpha)^4 = a + b\alpha$, where $\alpha = \frac{-1 + i\sqrt{3}}{2}$ then $a + b$ is equal to :

- **(A)** 33
- **(B)** 24
- **(C)** 9 ✅
- **(D)** 57

**Answer:** C

**Solution:**

$(2 + \alpha)^4 = a + b\alpha$

$(4 + \alpha^2 + 4\alpha)^2 = a + b\alpha\ \ \because\ 1 + \alpha = -\alpha^2$

$9\alpha^4 = a + b\alpha$

$9\alpha = a + b\alpha \Rightarrow a = 0,\ b = 9 \Rightarrow a + b = 9$


---

## Q19 · Complex Numbers and Quadratic Equations · OK · PDF page 11

Let $\lambda \ne 0$ be in R. If $\alpha$ and $\beta$ are the roots of the equation, $x^2 - x + 2\lambda = 0$ and $\alpha$ and $\gamma$ are the roots of the equation, $3x^2 - 10x + 27\lambda = 0$, then $\frac{\beta\gamma}{\lambda}$ is equal to :

- **(A)** 27
- **(B)** 36
- **(C)** 9
- **(D)** 18 ✅

**Answer:** D

**Solution:**

Given $3\alpha^2 - 10\alpha + 27\lambda = 0$ ....(i)

$3\alpha^2 - 3\alpha + 6\lambda = 0$ ....(ii)

subtract $-7\alpha + 21\lambda = 0$

$3\lambda = \alpha$

by (ii) $9\lambda^2 - 3\lambda + 2\lambda = 0$

$\Rightarrow \lambda = 0, \frac{1}{9}$

$\therefore$ given equation are $x^2 - x + \frac{2}{9} = 0$ and $3x^2 - 10x + 3 = 0$

$\therefore\ \alpha = \frac{1}{3},\ \beta = \frac{2}{3},\ \alpha = \frac{1}{3},\ \gamma = 3$

$\therefore\ \frac{\beta\gamma}{\lambda} = \frac{\frac{2}{3} \cdot 3}{\frac{1}{9}} = 18$


---

## Q20 · Determinants · OK · PDF page 12

If the system of equations

$x + y + z = 2$

$2x + 4y - z = 6$

$3x + 2y + \lambda z = \mu$

has infinitely many solutions, then :

- **(A)** $\lambda + 2\mu = 14$
- **(B)** $2\lambda - \mu = 5$
- **(C)** $2\lambda + \mu = 14$ ✅
- **(D)** $\lambda - 2\mu = -5$

**Answer:** C

> ⚠️ The printed question stops after the three equations; the missing condition 'has infinitely many solutions, then :' is restored, as the working (D = 0, D3 = 0) and key require. D = 2 lambda - 9 = 0 and D3 = 2 mu - 10 = 0 give lambda = 9/2, mu = 5, so 2 lambda + mu = 14.

**Solution:**

$D = 0 \Rightarrow \begin{vmatrix}1 & 1 & 1\\ 2 & 4 & -1\\ 3 & 2 & \lambda\end{vmatrix} = 0 \Rightarrow \lambda = \frac{9}{2}$

$D_3 = 0 \Rightarrow \begin{vmatrix}1 & 1 & 2\\ 2 & 4 & 6\\ 3 & 2 & \mu\end{vmatrix} = 0 \Rightarrow \mu = 5$


---

## Q21 · Straight Lines · OK · PDF page 12

Let PQ be a diameter of the circle $x^2 + y^2 = 9$. If $\alpha$ and $\beta$ are the lengths of the perpendiculars from P and Q on the straight line, $x + y = 2$ respectively, then the maximum value of $\alpha\beta$ is ......


**Answer:** 7 (± 0)

**Solution:**

Let $P(3\cos\theta, 3\sin\theta)\ \therefore\ Q(-3\cos\theta, -3\sin\theta)$

given line $x + y - 2 = 0$

$\therefore\ \alpha = \frac{|3\cos\theta + 3\sin\theta - 2|}{\sqrt{2}}$

$\beta = \frac{|-3\cos\theta - 3\sin\theta - 2|}{\sqrt{2}}$

$\therefore\ \alpha\beta = \left|\frac{(3\cos\theta + 3\sin\theta - 2)\cdot(3\cos\theta + 3\sin\theta + 2)}{2}\right| = \left|\frac{9(1 + \sin 2\theta) - 4}{2}\right|$

$\therefore$ maximum $\alpha\beta = 7$


---

## Q22 · Statistics · OK · PDF page 13

If the variance of the following frequency distribution :

Class : 10-20, 20-30, 30-40

Frequency : 2, x, 2

is 50, then x is equal to .....


**Answer:** 4 (± 0)

**Solution:**

$x_i$: 15, 25, 35 and $f_i$: 2, $x$, 2

$\bar{x} = \frac{\Sigma f_i x_i}{\Sigma f_i} = \frac{30 + 25x + 70}{4 + x} = 25$

$\sigma^2 = 50 = \frac{\Sigma f_i x_i^2}{\Sigma f_i} - (\bar{x})^2$

$50 = \frac{450 + 625x + 2450}{4 + x} - (25)^2$

$50 = \frac{2900 + 625x}{4 + x} - 625 \Rightarrow 675(4 + x) = 2900 + 625x \Rightarrow 50x = 200 \Rightarrow x = 4$


---

## Q23 · Permutations and Combinations · OK · PDF page 13

A test consists of 6 multiple choice questions, each having 4 alternative answers of which only one is correct. The number of ways, in which a candidate answers all six questions such that exactly four of the answers are correct, is ......


**Answer:** 135 (± 0)

**Solution:**

No. of ways of giving wrong answer $= 3$

required no. of ways $= {}^6C_4\,(1)^4 \times (3)^2$

$= 15(9) = 135$


---

## Q24 · Integrals · OK · PDF page 13

Let $\{x\}$ and $[x]$ denote the fractional part of x and the greatest integer $\le x$ respectively of a real number x. If $\int_0^n \{x\}dx,\ \int_0^n [x]dx$ and $10(n^2 - n)$, $(n \in N,\ n \gt 1)$ are three consecutive terms of a G.P. then n is equal to ......


**Answer:** 21 (± 0)

**Solution:**

$\int_0^n \{x\}dx = n\int_0^1 x\,dx = n\left(\frac{x^2}{2}\right)_0^1 = \frac{n}{2}$

and $\int_0^n [x]dx = \int_0^n (x - \{x\})dx = \left(\frac{x^2}{2}\right)_0^n - \int_0^n \{x\}dx = \frac{n^2}{2} - \frac{n}{2}$

now $\frac{n}{2}, \frac{n^2 - n}{2}$ and $10(n^2 - n)$ are in Geometric progression

$\Rightarrow \left(\frac{n^2 - n}{2}\right)^2 = \frac{n}{2} \cdot 10(n^2 - n)$

$\Rightarrow \frac{n^2(n - 1)^2}{4} = 5n^2(n - 1)$

$\Rightarrow n - 1 = 20 \Rightarrow n = 21$


---

## Q25 · Vector Algebra · OK · PDF page 14

If $\vec{a} = 2\hat{i} + \hat{j} + 2\hat{k}$, then the value of $|\hat{i} \times (\vec{a} \times \hat{i})|^2 + |\hat{j} \times (\vec{a} \times \hat{j})|^2 + |\hat{k} \times (\vec{a} \times \hat{k})|^2$ is equal to :


**Answer:** 18 (± 0)

**Solution:**

Let $\vec{a} = x\hat{i} + y\hat{j} + z\hat{k}$

$\hat{i} \times (\vec{a} \times \hat{i}) = (\hat{i} \cdot \hat{i})\vec{a} - (\vec{a} \cdot \hat{i})\hat{i} = y\hat{j} + z\hat{k}$

similarly $\hat{j} \times (\vec{a} \times \hat{j}) = x\hat{i} + z\hat{k}$ and $\hat{k} \times (\vec{a} \times \hat{k}) = x\hat{i} + y\hat{j}$

$|\hat{i} \times (\vec{a} \times \hat{i})|^2 + |\hat{j} \times (\vec{a} \times \hat{j})|^2 + |\hat{k} \times (\vec{a} \times \hat{k})|^2$

$|y\hat{j} + z\hat{k}|^2 + |x\hat{i} + z\hat{k}|^2 + |x\hat{i} + y\hat{j}|^2 = 2|\vec{a}|^2 = 2(9) = 18$
