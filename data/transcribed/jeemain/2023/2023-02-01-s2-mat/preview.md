# 1 Feb 2023 Shift 2 · Maths

30 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-02-01-s2/resonance_Mathematics.pdf`


---

## Q61 · Relations and Functions · OK · PDF page 2

Let $P(S)$ denote the power set of $S = \{1, 2, 3, \ldots, 10\}$. Define the relation $R_1$ and $R_2$ on $P(S)$ as $A R_1 B$ if $(A \cap B^c) \cup (B \cap A^c) = \phi$ and $A R_2 B$ if $A \cup B^c = B \cup A^c$, $\forall A, B \in P(S)$. Then

- **(A)** both $R_1$ and $R_2$ are not equivalence relations
- **(B)** only $R_2$ is an equivalence relation
- **(C)** only $R_1$ is an equivalence relation
- **(D)** both $R_1$ and $R_2$ are equivalence relations ✅

**Answer:** D

**Solution:**

$A R_1 B \Rightarrow (A \cap B') \cup (B \cap A') = \phi$

$\Rightarrow A \cap B' = \phi$ & $B \cap A' = \phi$

$\Rightarrow A = B$

$\therefore A R_1 B$ is equivalence relation

$A R_2 B \Rightarrow A \cup B' = B \cup A'$

$\Rightarrow A = B$

$\therefore A R_2 B$ is equivalence relation


---

## Q62 · Sequences and Series · OK · PDF page 2

The sum $\sum_{n=1}^{\infty} \frac{2n^2 + 3n + 4}{(2n)!}$ is equal to

- **(A)** $\frac{11e}{2} + \frac{7}{2e} - 4$
- **(B)** $\frac{11e}{2} + \frac{7}{2e}$
- **(C)** $\frac{13e}{4} + \frac{5}{4e} - 4$ ✅
- **(D)** $\frac{13e}{4} + \frac{5}{4e}$

**Answer:** C

**Solution:**

$\sum_{n=1}^{\infty} \frac{2n^2 + 3n + 4}{2n!}$

$= \frac{1}{2}\sum_{n=1}^{\infty} \frac{2n(2n - 1) + 8n + 8}{2n!}$

$= \frac{1}{2}\sum_{n=1}^{\infty} \left\{\frac{1}{(2n - 2)!} + \frac{4}{(2n - 1)!} + \frac{8}{2n!}\right\}$

$= \frac{1}{2}\left\{\left(\frac{e + e^{-1}}{2}\right) + 4\left(\frac{e - e^{-1}}{2}\right) + 8\left(\frac{e + e^{-1}}{2} - 1\right)\right\}$

$= \frac{1}{4}\left(13e + 5e^{-1} - 16\right)$

$= \frac{13}{4}e + \frac{5}{4e} - 4$


---

## Q63 · Continuity and Differentiability · OK · PDF page 2

If $y(x) = x^x$, $x > 0$ then $y''(2) - 2y'(2)$ is equal to

- **(A)** $4(\log_e 2)^2 - 2$ ✅
- **(B)** $8\log_e 2 - 2$
- **(C)** $4(\log_e 2)^2 + 2$
- **(D)** $4\log_e 2 + 2$

**Answer:** A

**Solution:**

$y = x^x$

$\ln y = x \ln x$

$\frac{1}{y}y' = 1 + \ln x$

$y' = y(1 + \ln x)$ ..................(1)

$y' = x^x(1 + \ln x)$

at $x = 2$ we have $y = 4$

So $y'(2) = 4(1 + \ln 2)$ ..................(2)

and $y'' = y'(1 + \ln x) + \frac{y}{x}$

$y''(2) = y'(1 + \ln 2) + 2$

$y''(2) - y'(2) = y'(\ln 2) + 2$

$y''(2) - 2y'(2) = (\ln 2 - 1)y'(2) + 2$

$= 4(\ln 2 - 1)(\ln 2 + 1) + 2$

$= 4(\ln 2)^2 - 2$


---

## Q64 · Vector Algebra · OK · PDF page 3

Let $\vec{a} = 2\hat{i} - 7\hat{j} + 5\hat{k}$, $\vec{b} = \hat{i} + \hat{k}$ and $\vec{c} = \hat{i} + 2\hat{j} - 3\hat{k}$ be three given vectors. If $\vec{r}$ is a vector such that $\vec{r} \times \vec{a} = \vec{c} \times \vec{a}$ and $\vec{r} \cdot \vec{b} = 0$, then $|\vec{r}|$ is

- **(A)** $\frac{11}{7}\sqrt{2}$ ✅
- **(B)** $\frac{11}{7}$
- **(C)** $\frac{\sqrt{914}}{7}$
- **(D)** $\frac{11}{5}\sqrt{2}$

**Answer:** A

**Solution:**

$\vec{r} \times \vec{a} = \vec{c} \times \vec{a}$

$\Rightarrow (\vec{r} - \vec{c}) \times \vec{a} = 0$

$\Rightarrow (\vec{r} - \vec{c}) = \lambda\vec{a}$

$\Rightarrow \vec{r} = \vec{c} + \lambda\vec{a}$

$\Rightarrow \vec{r} \cdot \vec{b} = \vec{c} \cdot \vec{b} + \lambda\vec{a} \cdot \vec{b}$

$\Rightarrow 0 = (1 - 3) + \lambda(2 + 5)$

$2 = 7\lambda \Rightarrow \lambda = \frac{2}{7}$

$\vec{r} = \vec{c} + \frac{2}{7}\vec{a}$

$= \hat{i} + 2\hat{j} - 3\hat{k} + \frac{2}{7}(2\hat{i} - 7\hat{j} + 5\hat{k})$

$\vec{r} = \frac{11\hat{i} - 11\hat{k}}{7}$

$|\vec{r}| = \frac{\sqrt{121 + 121}}{7}$

$|\vec{r}| = \frac{11\sqrt{2}}{7}$


---

## Q65 · Inverse Trigonometric Functions · OK · PDF page 4

Let $S = \left\lbrace x \in R,\ 0 \lt x \lt 1 \text{ and } 2\tan^{-1}\left(\frac{1 - x}{1 + x}\right) = \cos^{-1}\left(\frac{1 - x^2}{1 + x^2}\right)\right\}$. If $n(S)$ denotes the number of elements in S then

- **(A)** $n(S) = 2$ and only one element in S is less than $\frac{1}{2}$.
- **(B)** $n(S) = 1$ and the element in S is less than $\frac{1}{2}$. ✅
- **(C)** $n(S) = 1$ and the element in S is more than $\frac{1}{2}$.
- **(D)** $n(S) = 0$

**Answer:** B

**Solution:**

Put $x = \tan\theta$, $\theta \in \left(0, \frac{\pi}{4}\right)$

$2\tan^{-1}\left(\frac{1 - \tan\theta}{1 + \tan\theta}\right) = \cos^{-1}\left(\frac{1 - \tan^2\theta}{1 + \tan^2\theta}\right)$

$2\tan^{-1}\left[\tan\left(\frac{\pi}{4} - \theta\right)\right] = \cos^{-1}[\cos(2\theta)]$

$\Rightarrow 2\left(\frac{\pi}{4} - \theta\right) = 2\theta \Rightarrow \theta = \frac{\pi}{8}$

$\Rightarrow x = \tan\frac{\pi}{8} = \sqrt{2} - 1 \lt \frac{1}{2}$


---

## Q66 · Determinants · OK · PDF page 4

For the system of linear equations $\alpha x + y + z = 1$, $x + \alpha y + z = 1$, $x + y + \alpha z = \beta$ which one of the following statements is NOT correct ?

- **(A)** It has infinitely many solutions if $\alpha = 2$ and $\beta = -1$ ✅
- **(B)** $x + y + z = \frac{3}{4}$ if $\alpha = 2$ and $\beta = 1$
- **(C)** It has infinitely many solutions if $\alpha = 1$ and $\beta = 1$
- **(D)** It has no solution if $\alpha = -2$ and $\beta = 1$

**Answer:** A

> ⚠️ The printed working concludes 'No solution' for alpha = 2, beta = -1, but the determinant is 4, not 0, so the system has a unique solution; the statement is still not correct, so the answer (1) stands.

**Solution:**

$\begin{vmatrix} \alpha & 1 & 1 \\ 1 & \alpha & 1 \\ 1 & 1 & \alpha \end{vmatrix} = \alpha(\alpha^2 - 1) - (\alpha - 1) + (1 - \alpha) = \alpha^3 - 3\alpha + 2 = (\alpha - 1)(\alpha^2 + \alpha - 2)$

$(\alpha - 1)(\alpha - 1)(\alpha + 2)$

for $\alpha = 1$ system of equations is

$x + y + z = 1$

$x + y + z = 1$

$x + y + z = \beta \Rightarrow \beta = 1$ then infinitely many solutions

If $\alpha = 2$, $\beta = -1$ then

$2x + y + z = 1$

$x + 2y + z = 1$

$x + y + 2z = -1$ No solution


---

## Q67 · Complex Numbers and Quadratic Equations · OK · PDF page 5

The number of integral values of k, for which one root of the equation $2x^2 - 8x + k = 0$ lies in the interval $(1, 2)$ and its other root lies in the interval $(2, 3)$ is

- **(A)** 2
- **(B)** 0
- **(C)** 1 ✅
- **(D)** 3

**Answer:** C

**Solution:**

Let $f(x) = 2x^2 - 8x + k = 0$

$f(1) > 0$

$f(2) < 0$

$f(3) > 0$

$f(1) > 0 \Rightarrow 2 - 8 + k > 0 \Rightarrow k > 6$ (1)

$f(2) < 0 \Rightarrow 8 - 16 + k < 0 \Rightarrow k < 8$ (2)

$f(3) > 0 \Rightarrow 18 - 24 + k > 0 \Rightarrow k > 6$ (3)

$k \in (6, 8)$ $\therefore$ integral $k = 7$


---

## Q68 · Matrices · OK · PDF page 5

If $A = \frac{1}{2}\begin{bmatrix} 1 & \sqrt{3} \\ -\sqrt{3} & 1 \end{bmatrix}$, then

- **(A)** $A^{30} - A^{25} = 2I$
- **(B)** $A^{30} = A^{25}$
- **(C)** $A^{30} + A^{25} - A = I$ ✅
- **(D)** $A^{30} + A^{25} + A = I$

**Answer:** C

**Solution:**

$A = \begin{bmatrix} \frac{1}{2} & \frac{\sqrt{3}}{2} \\ -\frac{\sqrt{3}}{2} & \frac{1}{2} \end{bmatrix} = \begin{bmatrix} \cos 60^\circ & \sin 60^\circ \\ -\sin 60^\circ & \cos 60^\circ \end{bmatrix}$ ............(1)

$\because A(\alpha) \cdot A(\beta) = A(\alpha + \beta)$

So by above,

$A^{30}\left(\frac{\pi}{3}\right) = \begin{bmatrix} \cos 30\left(\frac{\pi}{3}\right) & \sin 30\left(\frac{\pi}{3}\right) \\ -\sin 30\left(\frac{\pi}{3}\right) & \cos 30\left(\frac{\pi}{3}\right) \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I$

$A^{25}\left(\frac{\pi}{3}\right) = \begin{bmatrix} \cos 25\left(\frac{\pi}{3}\right) & \sin 25\left(\frac{\pi}{3}\right) \\ -\sin 25\left(\frac{\pi}{3}\right) & \cos 25\left(\frac{\pi}{3}\right) \end{bmatrix} = \begin{bmatrix} \frac{1}{2} & +\frac{\sqrt{3}}{2} \\ -\frac{\sqrt{3}}{2} & \frac{1}{2} \end{bmatrix} = A$

$A^{30} + A^{25} - A = I$


---

## Q69 · Vector Algebra · BONUS · PDF page 5

Let $\vec{a} = 5\hat{i} - \hat{j} - 3\hat{k}$ and $\vec{b} = \hat{i} + 3\hat{j} + 5\hat{k}$ be two vectors. Then which one of the following statements is TRUE ?

- **(A)** Projection of $\vec{a}$ on $\vec{b}$ is $\frac{17}{\sqrt{35}}$ and the direction of the projection vector is same as of $\vec{b}$. ✅
- **(B)** Projection of $\vec{a}$ on $\vec{b}$ is $\frac{17}{\sqrt{35}}$ and the direction of the projection vector is opposite to the direction of $\vec{b}$. ✅
- **(C)** Projection of $\vec{a}$ on $\vec{b}$ is $\frac{-17}{\sqrt{35}}$ and the direction of the projection vector is same as of $\vec{b}$. ✅
- **(D)** Projection of $\vec{a}$ on $\vec{b}$ is $\frac{-17}{\sqrt{35}}$ and the direction of the projection vector is opposite to the direction of $\vec{b}$. ✅

**Answer:** A, B, C, D

> ⚠️ Resonance marks this Bonus. The projection works out to -13/sqrt(35), which matches none of the options. All four options are listed as accepted.

**Solution:**

$\vec{a} = 5\hat{i} - \hat{j} - 3\hat{k}$, $\vec{b} = \hat{i} + 3\hat{j} + 5\hat{k}$

Projection of $\vec{a}$ on $\vec{b} = \vec{a} \cdot \hat{b} = \frac{(5 - 3 - 15)}{\sqrt{1 + 9 + 25}} = \frac{-13}{\sqrt{35}}$


---

## Q70 · Sets · OK · PDF page 6

Which of the following statements is a tautology

- **(A)** $p \vee (p \wedge q)$
- **(B)** $(p \wedge (p \rightarrow q)) \rightarrow \sim q$
- **(C)** $(p \wedge q) \rightarrow (\sim p \rightarrow q)$ ✅
- **(D)** $p \rightarrow (p \wedge (p \rightarrow q))$

**Answer:** C

**Solution:**

(1) $p \vee (p \wedge q) \neq t$

(2) $p \wedge (\sim p \vee q) \rightarrow \sim q$

$\equiv ((p \wedge \sim p) \vee (p \wedge q)) \rightarrow \sim q$

$\equiv (p \wedge q) \rightarrow \sim q$

$\equiv \sim(p \wedge q) \vee \sim q$

$\equiv \sim p \vee \sim q \vee \sim q$

$\equiv \sim p \vee \sim q \neq t$

(3) $(p \wedge q) \rightarrow ((\sim p) \rightarrow q)$

$(p \wedge q) \rightarrow (p \vee q)$

$\sim(p \wedge q) \vee (p \vee q)$

$(\sim p \vee \sim q) \vee (p \vee q) \equiv t$

(4) $\sim p \vee (p \wedge (\sim p \vee q))$

$\equiv \sim p \vee (p \wedge q) \equiv t \wedge (\sim p \vee q) \equiv \sim p \vee q \neq t$


---

## Q71 · Application of Integrals · OK · PDF page 6

The area of the region given by $\{(x, y) : xy \le 8,\ 1 \le y \le x^2\}$ is

- **(A)** $16\log_e 2 - \frac{14}{3}$ ✅
- **(B)** $8\log_e 2 - \frac{13}{3}$
- **(C)** $8\log_e 2 + \frac{7}{6}$
- **(D)** $16\log_e 2 + \frac{7}{3}$

**Answer:** A

**Solution:**

$A = \int_1^4 \left(\frac{8}{y} - \sqrt{y}\right)dy$

<img src="images/jeemain-2023-02-01-s2-mat-q71/1.png" alt="Curves y = x^2 and xy = 8 meeting at (2, 4), with the horizontal lines y = 1 and y = 4 and the region between them marked by dashed lines">

$= \left[8\ln y - \frac{y^{3/2}}{3/2}\right]_1^4 = 8(\ln 4 - \ln 1) - \frac{2}{3}(4^{3/2} - 1)$

$= 8\ln 4 - \frac{16}{3} + \frac{2}{3} = 8\ln 4 - \frac{14}{3}$


---

## Q72 · Differential Equations · OK · PDF page 7

Let $\alpha x = \exp(x^\beta y^\gamma)$ be the solution of differential equation $2x^2 y\,dy - (1 - xy^2)dx = 0$, $x > 0$, $y(2) = \sqrt{\log_e 2}$. Then $\alpha + \beta - \gamma$ equals

- **(A)** 0
- **(B)** -1
- **(C)** 1 ✅
- **(D)** 3

**Answer:** C

**Solution:**

$2x^2 y\,dy = (1 - xy^2)dx$

$2x^2 y\frac{dy}{dx} = 1 - xy^2$

$2y\frac{dy}{dx} + \frac{1}{x}y^2 = \frac{1}{x^2}$

Let $y^2 = t$ $\therefore 2y\frac{dy}{dx} = \frac{dt}{dx}$ $\therefore \frac{dt}{dx} + \frac{1}{x}t = \frac{1}{x^2}$ Linear in t

$\therefore$ I.F solution is $= e^{\int \frac{dx}{x}} = e^{\ln x} = x$

$t \cdot x = \int \frac{1}{x^2}x\,dx + c$

$y^2 x = \ln x + c$

$\because y(2) = \sqrt{\ln 2}$ $\therefore \ln 2 \cdot 2 = \ln 2 + c$ $c = \ln 2$

$\therefore$ solution is $xy^2 = \ln x + \ln 2$

$xy^2 = \ln 2x \Rightarrow 2x = e^{xy^2}$

given solution is $\alpha x = e^{x^\beta y^\gamma}$

$\therefore \alpha = 2, \beta = 1, \gamma = 2$

$\therefore \alpha + \beta - \gamma = 1$


---

## Q73 · Complex Numbers and Quadratic Equations · BONUS · PDF page 7

Let a, b be two real numbers such that $ab < 0$. If the complex number $\frac{1 + ai}{b + i}$ is unit modulus and $a + ib$ lies on the circle $|z - 1| = |2z|$, then a possible value of $\frac{1 + [a]}{4b}$, where $[t]$ is greatest integer function, is

- **(A)** $\frac{1}{2}$ ✅
- **(B)** $-\frac{1}{2}$ ✅
- **(C)** 1 ✅
- **(D)** -1 ✅

**Answer:** A, B, C, D

> ⚠️ Both NTA and Resonance mark this Bonus; the working finds no option correct (the value is 0 or 1/(4b)). All four options are listed as accepted.

**Solution:**

$ab < 0$, $\left|\frac{1 + ai}{b + i}\right| = 1 \Rightarrow a = \pm b$ \_\_\_(1)

$a + ib$ lies on $|z - 1| = |2z|$

$\Rightarrow |a + ib - 1| = |2a + 2ib|$

$\Rightarrow a^2 - 2a + 1 + b^2 = 4a^2 + 4b^2$

$\Rightarrow 3a^2 + 3b^2 + 2a - 1 = 0$ \_\_\_\_\_\_ (2)

by (1) & (2) $6a^2 + 2a - 1 = 0$

$a = \frac{-1 \pm \sqrt{7}}{6} \left\langle \begin{matrix} \frac{-1 + \sqrt{7}}{6} \\ \frac{-1 - \sqrt{7}}{6} \end{matrix}\right.$

$[a] = 0$ or $-1$

$b = -a$

$\frac{1 + [a]}{4b} = 0$ or $\frac{+1}{4b}$ No option is correct


---

## Q74 · Application of Derivatives · OK · PDF page 8

The sum of the absolute maximum and minimum values of the function $f(x) = |x^2 - 5x + 6| - 3x + 2$ in the interval $[-1, 3]$ is equal to

- **(A)** 12
- **(B)** 10 ✅
- **(C)** 24
- **(D)** 13

**Answer:** B

**Solution:**

$f(x) = \begin{cases} x^2 - 5x + 6 - 3x + 2 & , \ x \in (-\infty, 2) \cup [3, \infty) \\ -(x^2 - 5x + 6) - 3x + 2 & , \ x \in [2, 3] \end{cases}$

$\Rightarrow f(x) = \begin{cases} x^2 - 8x + 8 & , \ x \in (-\infty, 2) \cup [3, \infty) \\ -x^2 + 2x - 4 & , \ x \in [2, 3] \end{cases}$

<img src="images/jeemain-2023-02-01-s2-mat-q74/1.png" alt="Graph of f(x): a curve through the origin region falling from the upper left, with the vertical guide lines at x = 2, 3 and 4, the minimum near x = 4, then rising to the right; the y-intercept (0, 8) and the point -1 on the x-axis are marked">

absolute maximum $= f(-1) = (-1)^2 - 8(-1) + 8 = 17$

absolute minimum $= f(3) = -7$

sum $= 17 - 7 = 10$


---

## Q75 · Statistics · OK · PDF page 8

Let $9 = x_1 \lt x_2 \lt \ldots \lt x_7$ in an A.P. with common difference d. If the standard deviation of $x_1, x_2, \ldots, x_7$ is 4 and the mean is $\bar{x}$, then $\bar{x} + x_6$ is equal to

- **(A)** $18\left(1 + \frac{1}{\sqrt{3}}\right)$
- **(B)** $2\left(9 + \frac{8}{\sqrt{7}}\right)$
- **(C)** 34 ✅
- **(D)** 25

**Answer:** C

**Solution:**

Mean $\Rightarrow \bar{x} = \frac{\sum_{i=1}^{7} x_i}{7} = \frac{\frac{7}{2}[2a + 6d]}{7} = a + 3d = x_4$

Variance $= \frac{\sum_{i=1}^{7}(x_i - \bar{x})^2}{7} = (4)^2 \Rightarrow \frac{\sum_{i=1}^{7}(x_i - x_4)^2}{7} = 16$

$\Rightarrow \frac{(3d)^2 + (2d)^2 + d^2 + 0 + d^2 + (2d)^2 + (3d)^2}{7} = 16$

$= 4d^2 = 16 \Rightarrow d = 2$

$\Rightarrow \bar{x} = 9 + 3(2) = 15$

& $x_6 = a + 5d = 9 + 5(2) = 19 \Rightarrow \bar{x} + x_6 = 34$


---

## Q76 · Integrals · OK · PDF page 9

The value of the integral $\int_{-\pi/4}^{\pi/4} \frac{x + \frac{\pi}{4}}{2 - \cos 2x}dx$ is

- **(A)** $\frac{\pi^2}{12\sqrt{3}}$
- **(B)** $\frac{\pi^2}{6}$
- **(C)** $\frac{\pi^2}{3\sqrt{3}}$
- **(D)** $\frac{\pi^2}{6\sqrt{3}}$ ✅

**Answer:** D

**Solution:**

$I = \int_{-\pi/4}^{\pi/4} \frac{x + \frac{\pi}{4}}{2 - \cos 2x}dx$ ...................(1)

replacing x by −x

$\Rightarrow I = \int_{-\pi/4}^{\pi/4} \frac{-x + \frac{\pi}{4}}{2 - \cos 2x}dx$ ...................(2)

(1) + (2) $\Rightarrow 2I = \int_{-\pi/4}^{\pi/4} \frac{\frac{\pi}{2}}{2 - \cos 2x}dx$

$I = \frac{\pi}{4}\int_{-\pi/4}^{\pi/4} \frac{dx}{2 - \cos 2x}$

$= \frac{\pi}{4} \cdot 2\int_0^{\pi/4} \frac{dx}{2 - \cos 2x} = \frac{\pi}{2}\int_0^{\pi/4} \frac{dx}{2 - \frac{1 - \tan^2 x}{1 + \tan^2 x}}$

$I = \frac{\pi}{2}\int_0^{\pi/4} \frac{\sec^2 x}{1 + 3\tan^2 x}dx$ Let $\tan x = t$ $\Rightarrow \sec^2 x\,dx = dt$

$= \frac{\pi}{2}\int_0^1 \frac{dt}{1 + 3t^2}$

$= \frac{\pi}{2} \cdot \frac{1}{\sqrt{3}}\left(\tan^{-1}\sqrt{3}t\right)_0^1 = \frac{\pi}{2\sqrt{3}}\left(\tan^{-1}\sqrt{3} - \tan^{-1}0\right)$

$I = \frac{\pi^2}{6\sqrt{3}}$


---

## Q77 · Conic Sections · OK · PDF page 9

Let $P(x_0, y_0)$ be the point on the hyperbola $3x^2 - 4y^2 = 36$ which is nearest to line $3x + 2y = 1$. Then $\sqrt{2}(y_0 - x_0)$ is equal to

- **(A)** -9 ✅
- **(B)** 3
- **(C)** 9
- **(D)** -3

**Answer:** A

**Solution:**

Equation of tangent at $(x_0, y_0)$ is $T = 0$

$\Rightarrow 3xx_0 - 4yy_0 = 36$

it should be parallel to $3x + 2y = 1$

$\frac{3x_0}{4y_0} = \frac{-3}{2} \Rightarrow x_0 = -2y_0$

$\because (x_0, y_0)$ lies on curve $\Rightarrow 3x_0^2 - 4y_0^2 = 36$

$\Rightarrow 3(-2y_0)^2 - 4y_0^2 = 36$

$\Rightarrow y_0^2 = \frac{9}{2} \Rightarrow y_0 = \pm\frac{3}{\sqrt{2}} \Rightarrow x_0 = \mp 3\sqrt{2}$

Point $\Rightarrow \left(3\sqrt{2}, -\frac{3}{\sqrt{2}}\right)$ or $\left(-3\sqrt{2}, \frac{3}{\sqrt{2}}\right)$

Nearest point is $\left(3\sqrt{2}, -\frac{3}{\sqrt{2}}\right)$

$\Rightarrow \sqrt{2}(y_0 - x_0) = \sqrt{2}\left(\left(-\frac{3}{\sqrt{2}}\right) - 3\sqrt{2}\right) = -9$


---

## Q78 · Probability · OK · PDF page 10

Two dice are thrown independently. Let A be the event that the number appeared on the first die is less than the number appeared on the second die, B be the event that the number appeared on first die is even and that on the second die is odd and C be the event that the number appeared on the first die is odd and that on second is even. Then

- **(A)** A and B are mutually exclusive
- **(B)** the number of favourable cases of the events A, B and C are 15, 6 and 6 respectively
- **(C)** B and C are independent
- **(D)** the number of favourable cases of the event $(A \cup B) \cap C$ is 6 ✅

**Answer:** D

**Solution:**

A (I &lt; II) &nbsp; B (EO) &nbsp; C (OE)

$n(A) = 15$, $n(B) = 9$, $n(C) = 9$

$n(A \cap B) = 3$, $n(A \cap C) = 6$, $n(B \cap C) = 0$

$n(A \cap B \cap C) = 0$

$n((A \cup B) \cap C) = n(A \cap C) + n(B \cap C) - n(A \cap B \cap C) = 6$


---

## Q79 · Relations and Functions · OK · PDF page 10

Let $f : R - \{0, 1\} \rightarrow R$ be a function such that $f(x) + f\left(\frac{1}{1 - x}\right) = 1 + x$. then $f(2)$ is equal to

- **(A)** $\frac{7}{3}$
- **(B)** $\frac{9}{2}$
- **(C)** $\frac{9}{4}$ ✅
- **(D)** $\frac{7}{4}$

**Answer:** C

**Solution:**

$x = 2 \Rightarrow f(2) + f(-1) = 3$ ..............(1)

$x = \frac{1}{2} \Rightarrow f\left(\frac{1}{2}\right) + f(2) = \frac{3}{2}$ ..............(2)

$x = -1 \Rightarrow f(-1) + f\left(\frac{1}{2}\right) = 0$ ..............(3)

(2) $-$ (3) $\Rightarrow f(2) - f(-1) = \frac{3}{2}$ ..............(4)

(1) + (4) $\Rightarrow 2f(2) = \frac{9}{2} \Rightarrow f(2) = \frac{9}{4}$


---

## Q80 · Three Dimensional Geometry · OK · PDF page 11

Let the plane P pass through the intersection of the planes $2x + 3y - z = 2$ and $x + 2y + 3z = 6$, and be perpendicular to the plane $2x + y - z + 1 = 0$. If d is the distance of P from the point $(-7, 1, 1)$, then $d^2$ is equal to

- **(A)** $\frac{25}{83}$
- **(B)** $\frac{250}{83}$ ✅
- **(C)** $\frac{15}{53}$
- **(D)** $\frac{250}{82}$

**Answer:** B

**Solution:**

A plane through intersection of $2x + 3y - z = 2$ & $x + 2y + 3z = 6$ is

$2x + 3y - z - 2 + \lambda(x + 2y + 3z - 6) = 0$

$\Rightarrow (2 + \lambda)x + (3 + 2\lambda)y + (3\lambda - 1)z - (2 + 6\lambda) = 0$

Plane is $\perp$ to $2x + y - z + 1 = 0$

$\therefore 2(2 + \lambda) + 1(3 + 2\lambda) - (3\lambda - 1) = 0$

$4 + 2\lambda + 3 + 2\lambda - 3\lambda + 1 = 0$

$\lambda = -8$

$\therefore$ plane is $6x + 13y + 25z - 46 = 0$

$\therefore d = \frac{|-42 + 13 + 25 - 46|}{\sqrt{36 + 169 + 625}} = \frac{50}{\sqrt{830}}$

$\therefore d^2 = \frac{50 \times 50}{830} = \frac{250}{83}$


---

## Q81 · Permutations and Combinations · OK · PDF page 11

The total number of six digit numbers, formed using the digits 4, 5, 9 only and divisible by 6, is


**Answer:** 81 (± 0)

**Solution:**

Unit digit must be 4 since number should be divisible by 2.

Four out of remaining five places, each has 3 options and remaining one place will have only one option

so total number of six digit numbers $= 3 \cdot 3 \cdot 3 \cdot 3 \cdot 1 = 81$


---

## Q82 · Permutations and Combinations · OK · PDF page 11

Number of integral solutions to the equation $x + y + z = 21$ where $x \ge 1, y \ge 3, z \ge 4$, is equal to


**Answer:** 105 (± 0)

**Solution:**

$x \ge 1, y \ge 3, z \ge 4 \Rightarrow x - 1 \ge 0, y - 3 \ge 0, z - 4 \ge 0$

Let $x - 1 = X, y - 3 = Y, z - 4 = Z$

So $x + y + z = 21$

$X + 1 + Y + 3 + Z + 4 = 21$

$X + Y + Z = 13$, $X \ge 0, Y \ge 0, Z \ge 0$

No. of integral solution $= {}^{13 + 3 - 1}C_2 = {}^{15}C_2 = \frac{15 \times 14}{2} = 105$


---

## Q83 · Binomial Theorem · OK · PDF page 11

Let the sixth term in the binomial expansion of $\left(\sqrt{2^{\log_2(10 - 3^x)}} + \sqrt[5]{2^{(x - 2)\log_2 3}}\right)^m$, in the increasing powers of $2^{(x - 2)\log_2 3}$, be 21. If the binomial coefficients of the second, third and fourth terms in the expansion are respectively the first, third and fifth terms of an A.P., then the sum of the squares of all possible values of x is


**Answer:** 4 (± 0)

> ⚠️ The PDF prints no options for this question (answer printed as (4), which is the value of the sum of squares), so it is entered as a numerical question.

**Solution:**

$t_1 = {}^mC_1$, $t_3 = {}^mC_2$, $t_5 = {}^mC_3$

$\Rightarrow 2\,{}^mC_2 = {}^mC_1 + {}^mC_3$

$\Rightarrow 2 = \frac{{}^mC_1}{{}^mC_2} + \frac{{}^mC_3}{{}^mC_2}$

$\Rightarrow 2 = \frac{1}{\frac{m - 2 + 1}{2}} + \frac{m - 3 + 1}{3}$

$\Rightarrow 2 = \frac{2}{m - 1} + \frac{m - 2}{3}$

$\Rightarrow 6m - 6 = 6 + m^2 - 3m + 2$

$\Rightarrow m^2 - 9m + 14 = 0$

$\Rightarrow (m - 2)(m - 7) = 0$

$\Rightarrow m = 2$ & $m = 7$

$\therefore m = 7$ $(m \ne 2)$

Now $\left(\sqrt{10 - 3^x} + \sqrt[5]{3^{(x - 2)}}\right)^7$

$t_6 = {}^7C_5 \cdot \left(\sqrt{(10 - 3^x)}\right)^2 \cdot 3^{x - 2} = 21$

$(10 - 3^x) \cdot \frac{3^x}{9} = 1$

$10 \cdot 3^x - (3^x)^2 = 9$

$t^2 - 10t + 9 = 0$

$(t - 1)(t - 9) = 0$

$t = 1, \ t = 9$

$3^x = 1, \ 3^x = 3^2$

$x = 0, \ x = 2$

$\therefore$ sum of squares $= 0^2 + 2^2 = 4$


---

## Q84 · Binomial Theorem · OK · PDF page 12

If the term without x in the expansion of $\left(x^{\frac{2}{3}} + \frac{\alpha}{x^3}\right)^{22}$ is 7315, then $|\alpha|$ is equal to


**Answer:** 1 (± 0)

**Solution:**

$T_{r+1} = {}^{22}C_r \left(\frac{\alpha}{x^3}\right)^r \cdot \left(x^{\frac{2}{3}}\right)^{22 - r}$

$= {}^{22}C_r \cdot \alpha^r \cdot x^{\frac{44 - 11r}{3}}$

for $x^0 \Rightarrow r = 4$

coefficient of $x^0 = {}^{22}C_4 \cdot \alpha^4 = 7315$

$\Rightarrow \frac{22 \cdot 21 \cdot 20 \cdot 19}{4 \cdot 3 \cdot 2}\alpha^4 = 7315$

$\Rightarrow (11 \times 7 \times 5 \times 19)\alpha^4 = 7315$

$\Rightarrow \alpha^4 = 1$

$\Rightarrow |\alpha| = 1$


---

## Q85 · Three Dimensional Geometry · OK · PDF page 13

The point of intersection C of the plane $8x + y + 2z = 0$ and the line joining the points $A(-3, -6, 1)$ and $B(2, 4, -3)$ divides the line segment AB internally in the ration k : 1. If a, b, c ($|a|, |b|, |c|$ are co-prime) are the direction ratios of the perpendicular from the point C on the line $\frac{1 - x}{1} = \frac{y + 4}{2} = \frac{z + 2}{3}$ then $|a + b + c|$ is equal to


**Answer:** 10 (± 0)

> ⚠️ The working ends '(-1 - 26 + 17) = 10'; the sum is -10, so |a + b + c| = 10 as the question asks and the answer is unaffected.

**Solution:**

$C\left(\frac{2k - 3}{k + 1}, \frac{4k - 6}{k + 1}, \frac{-3k + 1}{k + 1}\right)$

C lies on $8x + y + 2z = 0$

$\therefore 8(2k - 3) + (4k - 6) + 2(-3k + 1) = 0$

$16k - 24 + 4k - 6 - 6k + 2 = 0$

$14k = 28 \Rightarrow k = 2$

$\therefore C$ is $\left(\frac{1}{3}, \frac{2}{3}, \frac{-5}{3}\right)$

Any point on line $\frac{x - 1}{-1} = \frac{y + 4}{2} = \frac{z + 2}{3}$ is $D(1 - \lambda, -4 + 2\lambda, -2 + 3\lambda)$

Drs of $CD = 1 - \lambda - \frac{1}{3}, -4 + 2\lambda - \frac{2}{3}, -2 + 3\lambda + \frac{5}{3}$

$= \frac{2 - 3\lambda}{3}, \frac{-14 + 6\lambda}{3}, \frac{-1 + 9\lambda}{3}$

CD $\perp$ to line : $-1(2 - 3\lambda) + 2(6\lambda - 14) + 3(9\lambda - 1) = 0$

$\Rightarrow -2 + 3\lambda + 12\lambda - 28 + 27\lambda - 3 = 0$

$42\lambda = 33 \Rightarrow \lambda = \frac{33}{42} = \frac{11}{14}$

$\therefore$ drs of $CD = \frac{2 - \frac{33}{14}}{3}, \frac{-14 + \frac{66}{14}}{3}, \frac{-1 + \frac{99}{14}}{3}$

$= -5, -130, 85$

$= -1, -26, 17$

$\therefore (-1 - 26 + 17) = 10$


---

## Q86 · Sequences and Series · OK · PDF page 13

The sum of common terms of the following three arithmetic progressions.

3, 7, 11, 15, ………, 399

2, 5, 8, 11, ………, 359 and

2, 7, 12, 17, ………, 197

is equal to


**Answer:** 321 (± 0)

> ⚠️ The sets in the printed working are garbled (labels, and S\_2 ends at 239 instead of 399); the common terms 47, 107, 167 and the sum 321 are correct.

**Solution:**

$S_1 = \{2, 5, 8, 11, 14, \_\_\_\_\_, 359\}$

$S_2 = \{3, 7, 11, 15, \_\_\_\_\_, 239\}$

$S_3 = \{7, 12, 17, 22, \_\_\_\_\_, 197\}$

common AP

$S = \{47, 107, 167\}$

Hence sum of common AP = 321


---

## Q87 · Integrals · OK · PDF page 14

If $\int_0^{\pi} \frac{5^{\cos x}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)}{1 + 5^{\cos x}}dx = \frac{k\pi}{16}$, then k is equal to


**Answer:** 13 (± 0)

> ⚠️ The printed working ended with k = 26 because it lost the factor 1/2 from the x -> pi - x step; that step and the following lines were corrected. Direct evaluation gives I = 13pi/16, so k = 13, the printed key.

**Solution:**

$I = \int_0^{\pi} \frac{5^{\cos x}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)}{1 + 5^{\cos x}}dx$

Using $x \to \pi - x$ and adding: $2I = \int_0^{\pi}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)dx = 2\int_0^{\pi/2}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)dx$

$\Rightarrow I = \int_0^{\pi/2}\left(1 + \cos x \cos 3x + \cos^2 x + \cos^3 x \cos 3x\right)dx$

$= \frac{1}{2}\int_0^{\pi/2}\left(2 + \cos 4x + \cos 2x + 1 + \cos 2x + 2\cos 3x\left(\frac{\cos 3x + 3\cos x}{4}\right)\right)dx$

$= \frac{1}{2}\int_0^{\pi/2} 3\,dx + 0 + 0 + 0 + \frac{1}{4}\int_0^{\pi/2}(\cos^2 3x + 3\cos x \cos 3x)dx$

$= \frac{3\pi}{4} + \frac{1}{8}\int_0^{\pi/2}(1 + \cos 6x + 3(\cos 4x + \cos 2x))dx$

$= \frac{3\pi}{4} + \frac{1}{8} \cdot \frac{\pi}{2} = \frac{13\pi}{16} = \frac{k\pi}{16}$

$\Rightarrow k = 13$


---

## Q88 · Conic Sections · OK · PDF page 14

If the x-intercept of a focal chord of the parabola $y^2 = 8x + 4y + 4$ is 3, then the length of this chord is equal to


**Answer:** 16 (± 0)

**Solution:**

$y^2 = 8x + 4y + 4$

$y^2 - 4y = 8x + 4$

$(y - 2)^2 = 8(x + 1)$

$a = 2$,

focus $(a, 0)$

$x + 1 = 2, y - 2 = 0$

$x = 1, y = 2$ $\therefore$ focus is $(1, 2)$

$\therefore$ Eq. of focal chord is $y - 2 = m(x - 1)$

But $y = 0 \Rightarrow -2 = m(3 - 1) \Rightarrow m = -1$

$\therefore$ Eq. of focal chord is $y - 2 = -(x - 1)$

L. of focal chord $= 4a\csc^2\alpha$

$= 4 \cdot 2\csc^2(135^\circ)$

$= 8 \cdot (\sqrt{2})^2 = 16$


---

## Q89 · Three Dimensional Geometry · OK · PDF page 15

Let $\alpha x + \beta y + \gamma z = 1$ be the equation of a plane passing through the point $(3, -2, 5)$ and perpendicular to the line joining the points $(1, 2, 3)$ and $(-2, 3, 5)$. Then the value of $\alpha\beta\gamma$ is equal to


**Answer:** 6 (± 0)

**Solution:**

$\alpha x + \beta y + \gamma z = 1$

Drs of line $A(1, 2, 3)$ & $B(-2, 3, 5)$ is $3, -1, -2$

$\therefore \frac{\alpha}{3} = \frac{\beta}{-1} = \frac{\gamma}{-2} = \lambda$

$\Rightarrow \alpha = 3\lambda, \beta = -\lambda, \gamma = -2\lambda$

& $3\alpha - 2\beta + 5\gamma = 1$

$\therefore 9\lambda + 2\lambda - 10\lambda = 1$ $\therefore \lambda = 1$

$\therefore \alpha = 3, \beta = -1, \gamma = -2$ $\therefore \alpha \cdot \beta \cdot \gamma = 6$


---

## Q90 · Conic Sections · OK · PDF page 15

The line $x = 8$ is the directrix of the ellipse $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ with the corresponding focus $(2, 0)$. If the tangent to E at the point P in the first quadrant passes through the point $(0, 4\sqrt{3})$ and intersects the x-axis at Q, then $(3PQ)^2$ is equal to


**Answer:** 39 (± 0)

> ⚠️ The printed working has a slip: the tangent at theta = 30 degrees is written with sqrt(13)/2 where cos 30 degrees = sqrt(3)/2 should stand; the next line (sqrt(3)x/8 + y/(4 sqrt(3)) = 1) and the answer are correct.

**Solution:**

$E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$

<img src="images/jeemain-2023-02-01-s2-mat-q90/1.png" alt="Ellipse centred at O with the focus S at (2, 0), the tangent from P on the ellipse meeting the x-axis at Q, and the directrix x = 8 as a vertical line">

$ae = 2$

$\frac{a}{e} = 8$

$e = \frac{1}{2}$, $a^2 = 16$, $a = 4$

$b^2 = a^2(1 - e^2) = 16\left(1 - \frac{1}{4}\right) = 16 \times \frac{3}{4} = 12$

$\therefore$ Ellipse is $\frac{x^2}{16} + \frac{y^2}{12} = 1$

Tangent at P is $\frac{x\cos\theta}{4} + \frac{y\sin\theta}{2\sqrt{3}} = 1$

Passing through $(0, 4\sqrt{3})$

$\therefore 0 + \frac{4\sqrt{3}\sin\theta}{2\sqrt{3}} = 1$

$\sin\theta = \frac{1}{2} \Rightarrow \theta = 30^0$

$\therefore$ Tangent is $\frac{x}{4} \cdot \frac{\sqrt{13}}{2} + \frac{y}{2\sqrt{3}} \cdot \frac{1}{2} = 1$

$\frac{\sqrt{3}x}{8} + \frac{y}{4\sqrt{3}} = 1$

$Q\left(\frac{8}{\sqrt{3}}, 0\right)$ &nbsp; $P(4\cos\theta, 2\sqrt{3}\sin\theta)$

$P(2\sqrt{3}, \sqrt{3})$

$PQ = \sqrt{\left(\frac{8}{\sqrt{3}} - 2\sqrt{3}\right)^2 + 3} = \sqrt{\left(\frac{2}{\sqrt{3}}\right)^2 + 3} = \sqrt{\frac{4}{3} + 3}$

$= \sqrt{\frac{13}{3}}$

$PQ^2 = \frac{13}{3} \Rightarrow (3PQ)^2 = \frac{13}{3} \times 9 = 39$
