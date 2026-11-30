# 13 Apr 2023 Shift 1 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-04-13-s1/resonance_mathematics-v1.pdf`


---

## Q1 · Differential Equations · OK · PDF page 2

Let $y = y_1(x)$ and $y = y_2(x)$ be the solution curves of the differential equation $\frac{dy}{dx} = y + 7$ with initial conditions $y_1(0) = 0$ and $y_2(0) = 1$ respectively. Then the curves $y = y_1(x)$ and $y = y_2(x)$ intersect at

- **(A)** one point
- **(B)** no point ✅
- **(C)** infinite number of points
- **(D)** two points

**Answer:** B

**Solution:**

$\frac{dy}{y + 7} = dx$

$\ell n(y + 7) = x + c$

$\Rightarrow y + 7 = e^{x+c}$

$\Rightarrow y = \lambda e^x - 7$

Let $y_1(x) = \lambda_1 e^x - 7$ &amp; $y_2(x) = \lambda_2 e^x - 7$

As $y_1(0) = 0 \Rightarrow \lambda = 7$ &amp; $y_2(0) = 1 \Rightarrow \lambda_2 = 8$

$\Rightarrow y_1(x) = 7e^x - 7$ &amp; $y_2(x) = 8e^x - 7$

Hence point of intersection of both curves, by solving

$7e^x - 7 = 8e^x - 7$

$\Rightarrow e^x = 0$ &nbsp; $\Rightarrow$ No solution


---

## Q2 · Conic Sections · OK · PDF page 2

Let the tangent and normal at the point $(3\sqrt{3}, 1)$ on the ellipse $\frac{x^2}{36} + \frac{y^2}{4} = 1$ meet the y-axis at the points A and B respectively. Let the circle C be drawn taking AB as a diameter and the line $x = 2\sqrt{5}$ intersect C at the points P and Q. If the tangents at the points P and Q on the circle intersect at the point $(\alpha, \beta)$, then $\alpha^2 - \beta^2$ is equal to

- **(A)** 60
- **(B)** $\frac{304}{5}$ ✅
- **(C)** $\frac{314}{5}$
- **(D)** 61

**Answer:** B

**Solution:**

$\frac{x^2}{36} + \frac{y^2}{4} = 1$

equation of tangent at point $(3\sqrt{3}, 1)$ is

$\frac{x \cdot 3\sqrt{3}}{36} + \frac{y \cdot 1}{4} = 1$

Point of intersection with y-axis is A (0, 4)

Equation of normal at point $(3\sqrt{3}, 1)$ is

$\frac{x \cdot 36}{3\sqrt{3}} - \frac{y \cdot 4}{1} = 36 - 4 = 32$

point of intersection with y-axis is B (0, -8)

So, A(0, 4) and B(0, -8) are end points of diameter of circle C. Equation of circle C is

$(x - 0)(x - 0) + (y - 4)(y + 8) = 0$

$\Rightarrow x^2 + y^2 + 4y - 32 = 0$

<img src="images/jeemain-2023-04-13-s1-mat-q2/1.png" alt="Circle with the horizontal line x = 2 root 5 cutting it at P on the left and Q on the right; tangents drawn at P and Q slope down and meet at the point (alpha, beta) below the circle">

Equation of chord of contact of circle C with respect to point $(\alpha, \beta)$ is

$\alpha x + \beta y + 2(y + \beta) - 32 = 0$

$\Rightarrow \alpha x + (\beta + 2)y + 2\beta - 32 = 0$

it is same as $x = 2\sqrt{5}$

So $\beta + 2 = 0$ &amp; $\frac{32 - 2\beta}{\alpha} = 2\sqrt{5} \Rightarrow \alpha = \frac{18}{\sqrt{5}}$

So, $(\alpha^2 - \beta^2) = \left(\frac{324}{5} - 4\right) = \frac{304}{5}$


---

## Q3 · Sets · OK · PDF page 3

The negation of the statement $((A \wedge (B \vee C)) \Rightarrow (A \vee B)) \Rightarrow A$ is

- **(A)** a fallacy
- **(B)** equivalent to $B \vee \sim C$
- **(C)** equivalent to $\sim C$
- **(D)** equivalent to $\sim A$ ✅

**Answer:** D

**Solution:**

Given statement

$p : ((A \wedge (B \vee C)) \Rightarrow (A \vee B)) \Rightarrow A$

$\equiv (\sim(A \wedge (B \vee C)) \vee (A \vee B)) \Rightarrow A$

$\equiv ((A \wedge (B \vee C)) \wedge \sim(A \vee B)) \vee A$

$\equiv (f \vee A)$

$\equiv A$

Now $\sim p \equiv \sim A$


---

## Q4 · Determinants · OK · PDF page 4

For the system of linear equations

$2x + 4y + 2az = b$

$x + 2y + 3z = 4$

$2x - 5y + 2z = 8$

Which of following is NOT correct?

- **(A)** It has unique solution if $a = b = 6$
- **(B)** It has infinitely many solutions if $a = 3,\ b = 8$
- **(C)** It has unique solution if $a = b = 8$
- **(D)** It has infinitely many solutions if $a = 3,\ b = 6$ ✅

**Answer:** D

**Solution:**

$D = \begin{vmatrix} 2 & 4 & 2a \\ 1 & 2 & 3 \\ 2 & -5 & 2 \end{vmatrix}$

$= 2(4 + 15) - 4(2 - 6) + 2a(-5 - 4)$

$= 38 + 16 - 18a = 54 - 18a = 18(3 - a)$

$D_1 = \begin{vmatrix} b & 4 & 2a \\ 4 & 2 & 3 \\ 8 & -5 & 2 \end{vmatrix}$

$= b(4 + 15) - 4(8 - 24) + 2a(-20 - 16)$

$= 19b + 64 - 72a$

$= 19b - 72a + 64$

$D_2 = \begin{vmatrix} 2 & b & 2a \\ 1 & 4 & 3 \\ 2 & 8 & 2 \end{vmatrix}$

$= 2(8 - 24) - b(2 - 6) + 2a(8 - 8)$

$= -32 + 4b = 4(b - 8)$

$D_3 = \begin{vmatrix} 2 & 4 & b \\ 1 & 2 & 4 \\ 2 & -5 & 8 \end{vmatrix}$

$= 2(16 + 20) - 4(8 - 8) + b(-5 - 4)$

$= 72 - 9b = 9(8 - b)$

Now when $a \ne 3,\ b \in R$ system have unique solution.

when $a = 3,\ b \ne 8$, system have no solution

when $a = 3,\ b = 8$, system have infinitely many solutions.


---

## Q5 · Three Dimensional Geometry · OK · PDF page 4

The distance of the point $(-1, 2, 3)$ from the plane $\vec{r} \cdot (\hat{i} - 2\hat{j} + 3\hat{k}) = 10$ parallel to the line of the shortest distance between the lines $\vec{r} = (\hat{i} - \hat{j}) + \lambda(2\hat{i} + \hat{k})$ and $\vec{r} = (2\hat{i} - \hat{j}) + \mu(\hat{i} - \hat{j} + \hat{k})$ is

- **(A)** $3\sqrt{6}$
- **(B)** $3\sqrt{5}$
- **(C)** $2\sqrt{5}$
- **(D)** $2\sqrt{6}$ ✅

**Answer:** D

**Solution:**

Let DR's of line of shortest distance between given lines $L_1$ and $L_2$ are $a, b, c$

then $a\hat{i} + b\hat{j} + c\hat{k} = t\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 0 & 1 \\ 1 & -1 & 1 \end{vmatrix} = t(\hat{i} - \hat{j} - 2\hat{k})$

Now equation of line passes through A $(-1, 2, 3)$ and DR's are $(1, -1, -2)$

$\vec{r} = (-\hat{i} + 2\hat{j} + 3\hat{k}) + \lambda(\hat{i} - \hat{j} - 2\hat{k})$

$\vec{r} = (\lambda - 1)\hat{i} + (2 - \lambda)\hat{j} + (3 - 2\lambda)\hat{k}$ ............. (1)

point of intersection of line (1) and plane $\vec{r} \cdot (\hat{i} - 2\hat{j} + 3\hat{k}) = 10$ ............. (2)

$(\lambda - 1) - 2(2 - \lambda) + 3(3 - 2\lambda) = 10$

$\Rightarrow 4 - 3\lambda = 10$

$\Rightarrow \lambda = -2$

So, B $(-3, 4, 7)$

Distance $AB = \sqrt{4 + 4 + 16} = \sqrt{24} = 2\sqrt{6}$


---

## Q6 · Integrals · OK · PDF page 5

Among

(S1): $\lim_{n \to \infty} \frac{1}{n^2}(2 + 4 + 6 + \ldots\ldots + 2n) = 1$

(S2): $\lim_{n \to \infty} \frac{1}{n^{16}}(1^{15} + 2^{15} + 3^{15} + \ldots\ldots + n^{15}) = \frac{1}{16}$

- **(A)** Both (S1) and (S2) are false
- **(B)** Only (S2) is true
- **(C)** Both (S1) and (S2) are true ✅
- **(D)** Only (S1) is true

**Answer:** C

**Solution:**

S-1 &nbsp; $\lim_{n \to \infty} \frac{1}{n^2}(2 + 4 + 6 + \ldots\ldots + 2n)$

$\lim_{n \to \infty} \frac{n(n + 1)}{n^2} = \lim_{n \to \infty}\left(1 + \frac{1}{n}\right) = 1$

So Statement-1 is true

S-2 &nbsp; $\lim_{n \to \infty} \frac{1}{n}\left(\frac{1^{15} + 2^{15} + \ldots\ldots + n^{15}}{n^{15}}\right)$

$= \lim_{n \to \infty} \sum_{r=1}^{n}\left(\frac{r}{n}\right)^{15} \cdot \frac{1}{n}$

$= \int_0^1 x^{15}\,dx = \left.\frac{x^{16}}{16}\right|_0^1 = \frac{1}{16}$

So Statement-2 is also true


---

## Q7 · Probability · OK · PDF page 6

A coin is biased so that the head is 3 times as likely to occur as tail. This coin is tossed until a head or three tails occur. If X denotes the number of tosses of the coin, then the mean of X is

- **(A)** $\frac{81}{64}$
- **(B)** $\frac{15}{16}$
- **(C)** $\frac{37}{16}$
- **(D)** $\frac{21}{16}$ ✅

**Answer:** D

**Solution:**

Clearly $P(H) = \frac{3}{4}$, $P(T) = \frac{1}{4}$

Since coin is tossed until a head or three tails occur. So process will be end in the maximum 3 thrown so probability distribution is

<table><tr><td>$x_i$</td><td>1</td><td>2</td><td>3</td></tr><tr><td>$p_i$</td><td>$\frac{3}{4}$</td><td>$\frac{1}{4} \cdot \frac{3}{4}$</td><td>$\frac{1}{4} \cdot \frac{1}{4} \cdot \frac{3}{4} + \frac{1}{4} \cdot \frac{1}{4} \cdot \frac{1}{4}$</td></tr></table>

Hence mean $= \sum p_i x_i = 1\left(\frac{3}{4}\right) + 2\left(\frac{3}{16}\right) + 3\left(\frac{1}{16}\right) = \frac{12 + 6 + 3}{16} = \frac{21}{16}$


---

## Q8 · Matrices · OK · PDF page 6

Let $B = \begin{bmatrix} 1 & 3 & \alpha \\ 1 & 2 & 3 \\ \alpha & \alpha & 4 \end{bmatrix}$, $\alpha \gt 2$ be the adjoint of a matrix A and $|A| = 2$. Then $\begin{bmatrix} \alpha & -2\alpha & \alpha \end{bmatrix} B \begin{bmatrix} \alpha \\ -2\alpha \\ \alpha \end{bmatrix}$ is equal to

- **(A)** 16
- **(B)** 0
- **(C)** -16 ✅
- **(D)** 32

**Answer:** C

**Solution:**

$|B| = |\text{adj}\,A| = |A|^{3-1} = |A|^2 = 4$

$1(8 - 3\alpha) - 3(4 - 3\alpha) + \alpha(\alpha - 2\alpha) = 4$

$\Rightarrow 8 - 3\alpha - 12 + 9\alpha - \alpha^2 = 4$

$\Rightarrow \alpha^2 - 6\alpha + 8 = 0$

$\Rightarrow \alpha = 2, 4$

$\Rightarrow \alpha = 4$ &nbsp; ($\because \alpha \gt 2$)

Now

$\begin{bmatrix} 4 & -8 & 4 \end{bmatrix}\begin{bmatrix} 1 & 3 & 4 \\ 1 & 2 & 3 \\ 4 & 4 & 4 \end{bmatrix}\begin{bmatrix} 4 \\ -8 \\ 4 \end{bmatrix}$

$= 16\begin{bmatrix} 1 & -2 & 1 \end{bmatrix}\begin{bmatrix} 1 & 3 & 4 \\ 1 & 2 & 3 \\ 4 & 4 & 4 \end{bmatrix}\begin{bmatrix} 1 \\ -2 \\ 1 \end{bmatrix}$

$= 16\begin{bmatrix} 1 - 2 + 4 & 3 - 4 + 4 & 4 - 6 + 4 \end{bmatrix}\begin{bmatrix} 1 \\ -2 \\ 1 \end{bmatrix}$

$= 16[3 - 6 + 2]$

$= 16[-1] = [-16]$


---

## Q9 · Relations and Functions · OK · PDF page 7

The set of all $\alpha \in R$ for which the equation $x|x - 1| + |x + 2| + \alpha = 0$ has exactly one real root, is

- **(A)** $(-\infty, \infty)$ ✅
- **(B)** $(-6, -3)$
- **(C)** $(-6, \infty)$
- **(D)** $(-\infty, -3)$

**Answer:** A

**Solution:**

$x|x - 1| + |x + 2| + \alpha = 0$

$x|x - 1| + |x + 2| = -\alpha$

$y = x|x - 1| + |x + 2| = \begin{cases} -x^2 - 2 & x \lt -2 \\ -x^2 + 2x + 2 & -2 \le x \lt 1 \\ x^2 + 2 & x \ge 1 \end{cases}$

<img src="images/jeemain-2023-04-13-s1-mat-q9/1.png" alt="Graph of y = x|x - 1| + |x + 2|: a curve rising steadily from far below the x-axis on the left (value -6 at x = -2) through (0, 2) and (1, 3) and on upward to the right, with the points -2, -1, 1, 2 marked on the x-axis and -6, -3, -1, 2 marked on the y-axis">

so by graph, for exactly one real root $\alpha$ can be $(-\infty, \infty)$


---

## Q10 · Integrals · OK · PDF page 7

$\int_0^\infty \frac{6}{e^{3x} + 6e^{2x} + 11e^x + 6}\,dx =$

- **(A)** $\log_e\left(\frac{256}{81}\right)$
- **(B)** $\log_e\left(\frac{64}{27}\right)$
- **(C)** $\log_e\left(\frac{512}{81}\right)$
- **(D)** $\log_e\left(\frac{32}{27}\right)$ ✅

**Answer:** D

**Solution:**

Let $e^x = t \Rightarrow e^x dx = dt$

$I = \int_1^\infty \frac{6}{t(t + 1)(t + 2)(t + 3)}\,dt$

$\Rightarrow I = 6\int_1^\infty \left\lbrace \frac{A}{t} + \frac{B}{t + 1} + \frac{C}{t + 2} + \frac{D}{t + 3}\right\rbrace dt$

$\Rightarrow I = 6\int_1^\infty \left(\frac{1}{6t} + \frac{1}{(-2)(t + 1)} + \frac{1}{2(t + 2)} - \frac{1}{6(t + 3)}\right)dt$

$\Rightarrow I = \left[\ell nt - 3\ell n(t + 1) + 3\ell n(t + 2) - \ell n(t + 3)\right]_1^\infty$

$\Rightarrow I = \left[\ell n\frac{t(t + 2)^3}{(t + 1)^3(t + 3)}\right]_1^\infty$

$\Rightarrow I = 0 - \ell n\frac{3^3}{2^3 \cdot 4} = \ell n\frac{32}{27}$


---

## Q11 · Relations and Functions · BONUS · PDF page 8

For $x \in R$, two real valued functions $f(x)$ and $g(x)$ are such that, $g(x) = \sqrt{x} + 1$ and $fog(x) = x + 3 - \sqrt{x}$. Then $f(0)$ is equal to

- **(A)** 1 ✅
- **(B)** 0 ✅
- **(C)** 5 ✅
- **(D)** -3 ✅

**Answer:** A, B, C, D

> ⚠️ g(x) = sqrt(x) + 1 only takes values >= 1, so fog fixes f only on [1, infinity) and f(0) is not determined: writing f(t) = (t - 1)^2 - |t - 1| + 3 gives f(0) = 3, writing (t - 1)^2 - (t - 1) + 3 gives 5 (NTA's key). The question is flawed, as Resonance says.

**Solution:**

$f(g(x)) = x - \sqrt{x} + 3$

$f(\sqrt{x} + 1) = x - \sqrt{x} + 3$ ............. (1)

Let $\sqrt{x} + 1 = t,\ x \in R$, so $t \ge 1$

$x = (t - 1)^2$

So $f(t) = (t - 1)^2 - \sqrt{(t - 1)^2} + 3$

$f(t) = (t - 1)^2 - (t - 1) + 3$ ............. (2)

$f(0) = 1 + 1 + 3 = 5$

But here $t \ge 1$, So $f(0)$ is not defined.


---

## Q12 · Application of Integrals · OK · PDF page 8

The area of the region enclosed by the curve $f(x) = \max\{\sin x, \cos x\},\ -\pi \le x \le \pi$ and the x-axis is

- **(A)** $2(\sqrt{2} + 1)$
- **(B)** $4(\sqrt{2})$
- **(C)** 4 ✅
- **(D)** $2\sqrt{2}(\sqrt{2} + 1)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2023-04-13-s1-mat-q12/1.png" alt="Graphs of y = sin x and y = cos x on [-pi, pi]; the region between the x-axis and the upper of the two curves is shaded, with the shaded areas marked Delta 1 (near pi/4 to pi) and Delta 2 (near -pi to -3 pi/4), and the points -pi, -3 pi/4, -pi/2, pi/4, pi/2, pi marked on the x-axis; below the figure it is noted that Delta 1 = Delta 2">

$\int_0^{\pi/2} \sin x\,dx = 1$

Required area $= 2 + 1 + 1 + \Delta_1 - \Delta_2 = 4$


---

## Q13 · Conic Sections · OK · PDF page 8

Let PQ be a focal chord of the parabola $y^2 = 36x$ of length 100, making an acute angle with the positive x-axis. Let the ordinate of P be positive and M be the point on the line segment PQ such that PM : MQ = 3 : 1. Then which of the following points does NOT lie on the line passing through M and perpendicular to the line PQ?

- **(A)** $(3, 33)$
- **(B)** $(6, 29)$
- **(C)** $(-3, 43)$ ✅
- **(D)** $(-6, 45)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2023-04-13-s1-mat-q13/1.png" alt="Parabola y squared = 36x opening to the right with focus S(9, 0); a focal chord passes through S from P(t1 = 3) in the upper half to Q(t2 = -1/3) in the lower half, with the point M on the chord between S and Q">

Length of focal chord $PQ = 9\left(t_1 + \frac{1}{t_1}\right)^2 = 100$

$t_1 + \frac{1}{t_1} = \pm\frac{10}{3}$

$t_1 = 3$ or $\frac{1}{3}$

$P(81, 54)$ &nbsp; $\xrightarrow{\ \ 3\ \ }$ &nbsp; M &nbsp; $\xleftarrow{\ \ 1\ \ }$ &nbsp; $Q(1, -6)$

$M = (21, 9)$

Equation of line passing through M and perpendicular to line PQ is

$y - 9 = -\frac{80}{60}(x - 21)$ &nbsp; $\Rightarrow 4x + 3y = 111$

point $(-3, 43)$ does not satisfy this line


---

## Q14 · Binomial Theorem · OK · PDF page 9

Fractional part of the number $\frac{4^{2022}}{15}$ is equal to

- **(A)** $\frac{4}{15}$
- **(B)** $\frac{1}{15}$ ✅
- **(C)** $\frac{14}{15}$
- **(D)** $\frac{8}{15}$

**Answer:** B

**Solution:**

$\frac{4^{2022}}{15} = \frac{16^{1011}}{15} = \frac{(15 + 1)^{1011}}{15} = \left(\frac{15\lambda + 1}{15}\right)$

Hence fractional part is $\frac{1}{15}$


---

## Q15 · Three Dimensional Geometry · OK · PDF page 9

Let the equation of plane passing through the line of intersection of the planes $x + 2y + az = 2$ and $x - y + z = 3$ be $5x - 11y + bz = 6a - 1$. For $c \in Z$, if the distance of this plane from the point $(a, -c, c)$ is $\frac{2}{\sqrt{a}}$ then $\frac{a + b}{c}$ is equal to

- **(A)** 4
- **(B)** -4 ✅
- **(C)** 2
- **(D)** -2

**Answer:** B

**Solution:**

Equation of plane passing through line of intersection of the planes 1 and 2 is

$x + 2y + az - 2 + \lambda(x - y + z - 3) = 0$

$(1 + \lambda)x + (2 - \lambda)y + (a + \lambda)z - (2 + 3\lambda) = 0$ ............. (1)

$5x - 11y + bz - (6a - 1) = 0$ ............. (2)

comparing (1) and (2)

$\frac{1 + \lambda}{5} = \frac{2 - \lambda}{-11} = \frac{a + \lambda}{b} = \frac{2 + 3\lambda}{6a - 1}$

$-11 - 11\lambda = 10 - 5\lambda$

$6\lambda = -21$

$\lambda = -\frac{7}{2}$

$\frac{1 - \frac{7}{2}}{5} = \frac{a - \frac{7}{2}}{b} = \frac{2 - \frac{21}{2}}{6a - 1}$

$-\frac{1}{2} = \frac{2a - 7}{2b} = \frac{-17}{2(6a - 1)}$

$\therefore a = 3,\ b = 1$

equation of plane is $5x - 11y + z - 17 = 0$

Distance of point $(3, -c, c)$ from above plane is

$\left|\frac{15 + 11c + c - 17}{\sqrt{25 + 121 + 1}}\right| = \frac{2}{\sqrt{3}}$

$\left|\frac{12c - 2}{\sqrt{147}}\right| = \frac{2}{\sqrt{3}}$

$(6c - 1)^2 = \frac{147}{3}$

$(6c - 1)^2 = 49$

$6c - 1 = \pm 7$

$c = \frac{4}{3}, -1$ &nbsp; ($\because c \in Z$)

So $c = -1$

Now $\frac{a + b}{c} = \frac{3 + 1}{-1} = -4$


---

## Q16 · Relations and Functions · OK · PDF page 10

For the differentiable function $f : R - \{0\} \to R$, let $3f(x) + 2f\left(\frac{1}{x}\right) = \frac{1}{x} - 10$ then $\left|f(3) + f'\left(\frac{1}{4}\right)\right|$ is equal to

- **(A)** 13 ✅
- **(B)** 7
- **(C)** $\frac{29}{5}$
- **(D)** $\frac{33}{5}$

**Answer:** A

**Solution:**

$3f(x) + 2f\left(\frac{1}{x}\right) = \frac{1}{x} - 10$

Replace x by $\frac{1}{x}$

$3f\left(\frac{1}{x}\right) + 2f(x) = x - 10$

Now &nbsp; $9f(x) + 6f\left(\frac{1}{x}\right) = \frac{3}{x} - 30$

$4f(x) + 6f\left(\frac{1}{x}\right) = 2x - 20$

$5f(x) = \frac{3}{x} - 2x - 10$

$f(x) = \frac{3}{5x} - \frac{2x}{5} - 2$

$f'(x) = -\frac{3}{5x^2} - \frac{2}{5}$

$f(3) = \frac{1}{5} - \frac{6}{5} - 2 = -3$

$f'\left(\frac{1}{4}\right) = \frac{-48}{5} - \frac{2}{5} = -10$

$\left|f(3) + f'\left(\frac{1}{4}\right)\right| = 13$


---

## Q17 · Sequences and Series · OK · PDF page 11

Let $s_1, s_2, s_3, \ldots\ldots, s_{10}$ respectively be the sum to 12 terms of 10 A.P.s whose first terms are 1, 2, 3, $\ldots\ldots$, 10 and the common differences are 1, 3, 5, $\ldots\ldots$, 19 respectively. Then $\sum_{i=1}^{10} s_i$ is equal to

- **(A)** 7360
- **(B)** 7380
- **(C)** 7260 ✅
- **(D)** 7220

**Answer:** C

**Solution:**

$1 \le r \le 10$

$S_r = \frac{12}{2}\left[2r + (12 - 1)(2r - 1)\right] = 6(2r + 22r - 11)$

$= 6(24r - 11)$

$\sum_{r=1}^{10} S_r = 6\sum_{r=1}^{10}(24r - 11) = 6 \times \frac{10}{2}\left[24 - 11 + 240 - 11\right]$

$= 30[242] = 7260$


---

## Q18 · Vector Algebra · OK · PDF page 11

Let $\vec{a} = \hat{i} + 4\hat{j} + 2\hat{k}$, $\vec{b} = 3\hat{i} - 2\hat{j} + 7\hat{k}$ and $\vec{c} = 2\hat{i} - \hat{j} + 4\hat{k}$. If a vector $\vec{d}$ satisfies $\vec{d} \times \vec{b} = \vec{c} \times \vec{b}$ and $\vec{d} \cdot \vec{a} = 24$ then $|\vec{d}|^2$ is equal to

- **(A)** 323
- **(B)** 423
- **(C)** 313
- **(D)** 413 ✅

**Answer:** D

> ⚠️ The printed working writes c as 2i - 4j + 4k in one line; c = 2i - j + 4k, and the sum d = 8i - 5j + 18k that follows is correct.

**Solution:**

$\vec{d} \times \vec{b} - \vec{c} \times \vec{b} = \vec{0} \Rightarrow (\vec{d} - \vec{c}) \times \vec{b} = \vec{0}$

So $\vec{d} - \vec{c} = \lambda\vec{b} \Rightarrow \vec{d} = \vec{c} + \lambda\vec{b}$

$\Rightarrow \vec{a} \cdot \vec{d} = \vec{a} \cdot \vec{c} + \lambda\vec{a} \cdot \vec{b}$

$\Rightarrow 24 = (2 - 4 + 8) + \lambda(3 - 8 + 14)$

$\Rightarrow 24 = 6 + 9\lambda \Rightarrow 9\lambda = 18 \Rightarrow \lambda = 2$

So $\vec{d} = \vec{c} + 2\vec{b}$

$\Rightarrow \vec{d} = (2\hat{i} - 4\hat{j} + 4\hat{k}) + 6\hat{i} - 4\hat{j} + 14\hat{k}$

$\Rightarrow \vec{d} = 8\hat{i} - 5\hat{j} + 18\hat{k}$

So $|\vec{d}|^2 = 64 + 25 + 324 = 413$


---

## Q19 · Matrices · OK · PDF page 12

The number of symmetric matrices of order 3, with all the entries from the set $\{0, 1, 2, 3, 4, 5, 6, 7, 8, 9\}$, is

- **(A)** $6^{10}$
- **(B)** $10^9$
- **(C)** $10^6$ ✅
- **(D)** $9^{10}$

**Answer:** C

**Solution:**

$A = \begin{bmatrix} a & \alpha & \beta \\ \alpha & b & \gamma \\ \beta & \gamma & c \end{bmatrix}$

$a, b, c, \alpha, \beta, \gamma$ each has 10 options

So number of symmetric matrices $= 10 \times 10 \times 10 \times 10 \times 10 \times 10 = 10^6$


---

## Q20 · Application of Derivatives · OK · PDF page 12

$\max_{0 \le x \le \pi}\left\lbrace x - 2\sin x\cos x + \frac{1}{3}\sin 3x\right\rbrace  =$

- **(A)** $\pi$
- **(B)** $\frac{5\pi + 2 + 3\sqrt{3}}{6}$ ✅
- **(C)** $\frac{\pi + 2 - 3\sqrt{3}}{6}$
- **(D)** 0

**Answer:** B

> ⚠️ The printed working writes the factorisation steps with cos^3 x in two places where cos^2 x is meant (4cos^3 x - 4cos^2 x - 3cos x + 3 = 0, then 4cos^2 x (cos x - 1) - 3 (cos x - 1) = 0); these are typed in corrected form.

**Solution:**

$f(x) = x - 2\sin x\cos x + \frac{1}{3}\sin 3x$

$f'(x) = 1 - 2\cos 2x + \cos 3x$

$f''(x) = 4\sin 2x - 3\sin 3x$

$f'(x) = 0$

$1 - 2\cos 2x + \cos 3x = 0$

$1 - 2(2\cos^2 x - 1) + 4\cos^3 x - 3\cos x = 0$

$4\cos^3 x - 4\cos^2 x - 3\cos x + 3 = 0$

$4\cos^2 x(\cos x - 1) - 3(\cos x - 1) = 0$

$(2\cos x + \sqrt{3})(2\cos x - \sqrt{3})(\cos x - 1) = 0$

$\cos x = -\frac{\sqrt{3}}{2},\ \frac{\sqrt{3}}{2},\ 1$

$x = \frac{5\pi}{6}, \frac{\pi}{6}, 0$

$f''\left(\frac{5\pi}{6}\right) = 4\sin\frac{5\pi}{3} - 3\sin\frac{5\pi}{2} = -2\sqrt{3} - 3 \lt 0$

$f''\left(\frac{\pi}{6}\right) = 4\sin\frac{\pi}{3} - 3\sin\frac{\pi}{2} = 2\sqrt{3} - 3 \gt 0$

$f''(0) = 0$

So $x = \frac{5\pi}{6}$ is a local maxima point

Maximum value of $f(x)$ is $f\left(\frac{5\pi}{6}\right) = \frac{5\pi}{6} + \frac{\sqrt{3}}{2} + \frac{1}{3} = \frac{5\pi + 2 + 3\sqrt{3}}{6}$


---

## Q21 · Integrals · OK · PDF page 13

Let for $x \in R$, $S_0(x) = x$, $S_k(x) = C_k x + k\int_0^x S_{k-1}(t)\,dt$, where $C_0 = 1$, $C_k = 1 - \int_0^1 S_{k-1}(x)\,dx$, $k = 1, 2, 3, \ldots\ldots$ then $S_2(3) + 6C_3$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 18 (± 0)

**Solution:**

$C_0 = 1$

$C_1 = 1 - \int_0^1 S_0(x)\,dx = 1 - \int_0^1 x\,dx = 1 - \frac{1}{2} = \frac{1}{2}$

$S_1(x) = C_1 x + \int_0^x t\,dt$

$= \frac{1}{2}x + \frac{x^2}{2} = \frac{x + x^2}{2}$

$C_2 = 1 - \int_0^1\left(\frac{x + x^2}{2}\right)dx = 1 - \frac{1}{2}\left(\frac{1}{2} + \frac{1}{3}\right) = 1 - \frac{5}{12} = \frac{7}{12}$

$S_2(x) = C_2 x + 2\int_0^x\left(\frac{t + t^2}{2}\right)dt = \frac{7}{12}x + \left(\frac{x^2}{2} + \frac{x^3}{3}\right) = \frac{7x + 6x^2 + 4x^3}{12}$

$S_2(3) = \frac{21 + 54 + 108}{12} = \frac{183}{12} = \frac{61}{4}$

$C_3 = 1 - \int_0^1\left(\frac{7x + 6x^2 + 4x^3}{12}\right)dx$

$= 1 - \frac{1}{12}\left[\frac{7}{2} + \frac{6}{3} + \frac{4}{4}\right]$

$= 1 - \frac{1}{12}\left(\frac{7}{2} + 3\right) = \frac{24 - 7 - 6}{24} = \frac{11}{24}$

Now $S_2(3) + 6C_3 = \frac{61}{4} + \frac{11}{4} = \frac{72}{4} = 18$


---

## Q22 · Conic Sections · OK · PDF page 14

Let $m_1$ and $m_2$ be the slopes of the tangents drawn from the point $P(4, 1)$ to the hyperbola $H : \frac{y^2}{25} - \frac{x^2}{16} = 1$. If Q is the point from which the tangents drawn to H have slopes $|m_1|$ and $|m_2|$ and they make positive intercepts $\alpha$ and $\beta$ on the x-axis, then $\frac{(PQ)^2}{\alpha\beta}$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

Let equation of tangent to the hyperbola $\frac{y^2}{25} - \frac{x^2}{16} = 1$ is

$y = mx \pm \sqrt{25 - 16m^2}$ ............. (1)

It passes through $P(4, 1)$, so

$1 = 4m \pm \sqrt{25 - 16m^2}$

$\Rightarrow (1 - 4m)^2 = 25 - 16m^2$

$\Rightarrow 32m^2 - 8m - 24 = 0$

$\Rightarrow 4m^2 - m - 3 = 0$

$\Rightarrow m = 1, -\frac{3}{4}$

Now equation of tangents with slope 1 and $\frac{3}{4}$ with positive intercepts on x-axis, are

$y = x - \sqrt{25 - 16}$

$\Rightarrow y = x - 3$ ............. (2)

$y = \frac{3}{4}x - \sqrt{25 - 9}$

$\Rightarrow 4y = 3x - 16$ ............. (3)

solving (2) and (3), $Q(-4, -7)$

$PQ^2 = (4 + 4)^2 + (1 + 7)^2 = 64 + 64 = 128$

now $\alpha = 3$ and $\beta = \frac{16}{3}$

So $\frac{PQ^2}{\alpha\beta} = \frac{128}{3 \times \frac{16}{3}} = 8$


---

## Q23 · Sequences and Series · OK · PDF page 14

The sum to 20 terms of the series $2 \cdot 2^2 - 3^2 + 2 \cdot 4^2 - 5^2 + 2 \cdot 6^2 - \ldots\ldots$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 1310 (± 0)

**Solution:**

$2 \cdot 2^2 - 3^2 + 2 \cdot 4^2 - 5^2 + 2 \cdot 6^2 - 7^2 + \cdots\cdots + 2 \cdot (20)^2 - (21)^2$

$3(2^2 + 4^2 + 6^2 + \cdots\cdots + (20)^2) - (2^2 + 3^2 + 4^2 + \cdots\cdots + (21)^2)$

$12(1^2 + 2^2 + 3^2 + \cdots\cdots + (10)^2) - (2^2 + 3^2 + 4^2 + \cdots\cdots + 21^2)$

$= 12\left(\frac{10 \times 11 \times 21}{6}\right) - \left(\frac{21 \times 22 \times 43}{6} - 1\right) = 2(2310) - (7 \times 11 \times 43 - 1) = 4620 - 3310 = 1310$


---

## Q24 · Inverse Trigonometric Functions · OK · PDF page 15

If $S = \left\lbrace x \in R : \sin^{-1}\left(\frac{x + 1}{\sqrt{x^2 + 2x + 2}}\right) - \sin^{-1}\left(\frac{x}{\sqrt{x^2 + 1}}\right) = \frac{\pi}{4}\right\rbrace$, then $\sum_{x \in S}\left(\sin\left((x^2 + x + 5)\frac{\pi}{2}\right) - \cos\left((x^2 + x + 5)\pi\right)\right)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$\sin^{-1}\left(\frac{x + 1}{\sqrt{x^2 + 2x + 2}}\right) - \sin^{-1}\left(\frac{x}{\sqrt{x^2 + 1}}\right) = \frac{\pi}{4}$

$\tan^{-1}(x + 1) - \tan^{-1}x = \frac{\pi}{4} \Rightarrow \tan^{-1}\left(\frac{(x + 1) - x}{1 + (x + 1)x}\right) = \frac{\pi}{4}$

$\tan^{-1}\left(\frac{1}{1 + x^2 + x}\right) = \frac{\pi}{4} \Rightarrow \frac{1}{1 + x^2 + x} = 1$

$x^2 + x + 1 = 1 \Rightarrow x^2 + x = 0$

$\Rightarrow x = 0, -1 \Rightarrow S = \{0, -1\}$

Now $\sum_{x \in S}\left(\sin\left((x^2 + x + 5)\frac{\pi}{2}\right) - \cos\left((x^2 + x + 5)\pi\right)\right)$

$= \left(\sin\frac{5\pi}{2} - \cos 5\pi\right) + \left(\sin\frac{5\pi}{2} - \cos 5\pi\right) = (1 + 1) + (1 + 1) = 4$


---

## Q25 · Vector Algebra · OK · PDF page 15

Let $\vec{a} = 3\hat{i} + \hat{j} - \hat{k}$ and $\vec{c} = 2\hat{i} - 3\hat{j} + 3\hat{k}$. If $\vec{b}$ is a vector such that $\vec{a} = \vec{b} \times \vec{c}$ and $|\vec{b}|^2 = 50$, then $\left|72 - |\vec{b} + \vec{c}|^2\right|$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 66 (± 0)

**Solution:**

$\vec{a} = \vec{b} \times \vec{c}$

$\Rightarrow |\vec{a}|^2 = |\vec{b} \times \vec{c}|^2$

$\Rightarrow |\vec{a}|^2 = |\vec{b}|^2|\vec{c}|^2\sin^2\theta$

$\Rightarrow 11 = (50)(22)\sin^2\theta$

$\Rightarrow \sin^2\theta = \frac{1}{100} \Rightarrow \cos^2\theta = 1 - \frac{1}{100} = \frac{99}{100}$

Now $\left|72 - |\vec{b} + \vec{c}|^2\right| = \left|72 - \left(50 + 22 + 2\sqrt{50}\sqrt{22}\cos\theta\right)\right|$

$= \left|72 - 72 - 2\sqrt{50}\sqrt{22} \cdot \frac{\sqrt{99}}{10}\right|$

$= \left|\frac{-2 \times 5\sqrt{2} \times 3 \times 11\sqrt{2}}{10}\right|$

$= 66$


---

## Q26 · Permutations and Combinations · OK · PDF page 16

The number of seven digit positive integers formed using the digits 1, 2, 3 and 4 only and sum of the digits equal to 12 is \_\_\_\_\_\_\_\_.


**Answer:** 413 (± 0)

**Solution:**

$x_1 + x_2 + x_3 + x_4 + x_5 + x_6 + x_7 = 12$ where $x_i \in \{1, 2, 3, 4\}$

Number of solution $=$ coefficient of $x^{12}$ in $(x^1 + x^2 + x^3 + x^4)^7$

$=$ coefficient of $x^5$ in $(1 + x + x^2 + x^3)^7$

$=$ coefficient of $x^5$ in $\frac{(1 - x^4)^7}{(1 - x)^7}$

$=$ coefficient of $x^5$ in $(1 - 7x^4)(1 - x)^{-7}$

$=$ coefficient of $x^5$ in $(1 - 7x^4)\sum_{r=0}^{\infty}{}^{7+r-1}C_r\,x^r$

$= {}^{11}C_5 - 7 \times {}^7C_1$

$= 462 - 49 = 413$

Alternate : &nbsp; $x_1 + x_2 + x_3 + x_4 + x_5 + x_6 + x_7 = 12$

<table><tr><td>Case-I</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>3</td><td>4</td></tr><tr><td>Case-II</td><td>1</td><td>1</td><td>1</td><td>1</td><td>2</td><td>2</td><td>4</td></tr><tr><td>Case-III</td><td>1</td><td>1</td><td>2</td><td>2</td><td>2</td><td>2</td><td>2</td></tr><tr><td>Case-IV</td><td>1</td><td>1</td><td>1</td><td>2</td><td>2</td><td>2</td><td>3</td></tr><tr><td>Case-V</td><td>1</td><td>1</td><td>1</td><td>1</td><td>2</td><td>3</td><td>3</td></tr></table>

$\frac{7!}{5!} + \frac{7!}{4!\,2!} + \frac{7!}{2!\,5!} + \frac{7!}{3!\,3!} + \frac{7!}{4!\,2!}$

$= 42 + 105 \times 2 + \frac{7 \times 6}{2} + \frac{7 \times 6 \times 5 \times 4}{3 \times 2}$

$= 42 + 210 + 21 + 140$

$= 413$


---

## Q27 · Three Dimensional Geometry · OK · PDF page 16

Let the image of the point $\left(\frac{5}{3}, \frac{5}{3}, \frac{8}{3}\right)$ in the plane $x - 2y + z - 2 = 0$ be P. If the distance of the point $Q(6, -2, \alpha)$, $\alpha \gt 0$, from P is 13, then $\alpha$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 15 (± 0)

**Solution:**

Image of $\left(\frac{5}{3}, \frac{5}{3}, \frac{8}{3}\right)$ in plane $x - 2y + z - 2 = 0$

$\frac{x - \frac{5}{3}}{1} = \frac{y - \frac{5}{3}}{-2} = \frac{z - \frac{8}{3}}{1} = -2\left(\frac{\frac{5}{3} - \frac{10}{3} + \frac{8}{3} - 2}{1 + 4 + 1}\right)$

$\frac{x - \frac{5}{3}}{1} = \frac{y - \frac{5}{3}}{-2} = \frac{z - \frac{8}{3}}{1} = \frac{1}{3}$

$\therefore P(2, 1, 3)$

$PQ = \sqrt{16 + 9 + (\alpha - 3)^2} = 13$

$\Rightarrow 25 + (\alpha - 3)^2 = 169$

$\Rightarrow (\alpha - 3)^2 = 144$

$\Rightarrow \alpha - 3 = \pm 12$

$\Rightarrow \alpha = 15, -9$ &nbsp; ($\alpha \gt 0$)

$\Rightarrow \alpha = 15$


---

## Q28 · Complex Numbers and Quadratic Equations · OK · PDF page 17

Let $w = z\bar{z} + k_1 z + k_2 iz + \lambda(1 + i)$, $k_1, k_2 \in R$. Let $\text{Re}(w) = 0$ be the circle C of radius 1 in the first quadrant touching the line $y = 1$ and the y-axis. If the curve $\text{Im}(w) = 0$ intersects C at A and B, then $30(AB)^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 24 (± 0)

**Solution:**

$w = x^2 + y^2 + k_1(x + iy) + k_2(ix - y) + \lambda(1 + i)$

$\text{Re}(w) = 0$

$x^2 + y^2 + k_1 x - k_2 y + \lambda = 0$ ............. (i)

<img src="images/jeemain-2023-04-13-s1-mat-q28/1.png" alt="A circle of radius 1 centred at (1, 2) in the first quadrant, touching the y-axis and the horizontal line y = 1; a slanted straight line through (-1, 0) and (0, 2) cuts the circle at A (near the y-axis) and B (upper right)">

Circle $C : (x - 1)^2 + (y - 2)^2 = 1$

$x^2 + y^2 - 2x - 4y + 4 = 0$ ............. (ii)

compare (i) &amp; (ii), $k_1 = -2,\ k_2 = 4$ and $\lambda = 4$

also $\text{Im}(w) = 0$

$\Rightarrow k_1 y + k_2 x + \lambda = 0$

$\Rightarrow 4x - 2y + 4 = 0$

$\Rightarrow 2x - y + 2 = 0$ ............. (iii)

length of chord $AB = 2\sqrt{r^2 - p^2}$

$\Rightarrow AB = 2\sqrt{1 - \left(\frac{2 - 2 + 2}{\sqrt{4 + 1}}\right)^2}$

$\Rightarrow AB = 2\sqrt{1 - \frac{4}{5}}$

$\Rightarrow AB^2 = \frac{4}{5}$

$\Rightarrow 30AB^2 = 24$


---

## Q29 · Statistics · OK · PDF page 18

Let the mean of the data

<table><tr><td>x</td><td>1</td><td>3</td><td>5</td><td>7</td><td>9</td></tr><tr><td>Frequency (f)</td><td>4</td><td>24</td><td>28</td><td>$\alpha$</td><td>8</td></tr></table>

be 5. If m and $\sigma^2$ are respectively the mean deviation about the mean and the variance of the data, then $\frac{3\alpha}{m + \sigma^2}$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

$\frac{4 + 72 + 28 \times 5 + 7\alpha + 72}{56 + 8 + \alpha} = 5 \Rightarrow \alpha = 16$

$\sum f_i = 80$

M.D. $= \frac{\sum f_i|x_i - 5|}{\sum f_i} = \frac{4 \times 4 + 24 \times 2 + 0 + 16 \times 2 + 8 \times 4}{80} = \frac{16}{10}$

$\sigma^2 = \frac{\sum f_i(x_i - 5)^2}{\sum f_i} = \frac{4 \times 16 + 24 \times 4 + 0 + 16 \times 4 + 8 \times 16}{80} = \frac{44}{10}$

$\frac{3\alpha}{m + \sigma^2} = \frac{3 \times 16}{\frac{16}{10} + \frac{44}{10}} = \frac{3 \times 16 \times 10}{60} = 8$


---

## Q30 · Binomial Theorem · OK · PDF page 18

Let $\alpha$ be the constant term in the binomial expansion of $\left(\sqrt{x} - \frac{6}{x^{3/2}}\right)^n$, $n \le 15$. If the sum of the coefficients of the remaining terms in the expansion is 649 and the coefficient of $x^{-n}$ is $\lambda\alpha$, then $\lambda$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 36 (± 0)

**Solution:**

General term $= T_{r+1} = {}^nC_r(\sqrt{x})^{n-r}\left(-\frac{6}{x^{3/2}}\right)^r = {}^nC_r(-6)^r \cdot x^{\frac{n}{2} - \frac{r}{2} - \frac{3r}{2}} = {}^nC_r(-6)^r \cdot x^{\frac{n}{2} - 2r}$

For constant term $\frac{n}{2} - 2r = 0$

$r = \frac{n}{4}$

Now ${}^nC_{n/4}(-6)^{n/4} = \alpha$ ............. (1)

Sum of coefficients of remaining terms in the expansion = 649

$\left(1 - \frac{6}{1}\right)^n - \alpha = 649$

$(-5)^n - \alpha = 649$

$\alpha = (-5)^n - 649$ ............. (2)

${}^nC_{n/4}(-6)^{n/4} = (-5)^n - 649$

here n will be multiple of 4

Let $n = 4 \Rightarrow {}^nC_1(-6)^1 = (-5)^4 - 649$ which is true

So value of n is 4

for coefficient of $x^{-4}$, &nbsp; $\frac{4}{2} - 2r = -4 \Rightarrow 2r = 6 \Rightarrow r = 3$

coefficient of $x^{-4} = {}^4C_3(-6)^3 = 4(-216) = \lambda\alpha \Rightarrow \lambda = -\frac{864}{\alpha}$

and $\alpha = (-5)^4 - 649 = 625 - 649 = -24$

$\therefore \lambda = \frac{864}{24} = 36$
