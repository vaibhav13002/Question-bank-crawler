# 8 Apr 2025 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-04-08-s2/resonance_Mathematics-v2.pdf`


---

## Q1 · Straight Lines · OK · PDF page 3

A line passing through the point $P(a, 0)$ makes an acute angle $\alpha$ with the positive x-axis. Let this line be rotated about the point P through an angle $\frac{\alpha}{2}$ in the clock-wise direction. If in the new position, the slope of the line is $2 - \sqrt{3}$ and its distance from the origin is $\frac{1}{\sqrt{2}}$, then the value of $3a^2 \tan^2\alpha - 2\sqrt{3}$ is

- **(A)** 8
- **(B)** 5
- **(C)** 4 ✅
- **(D)** 6

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-04-08-s2-mat-q1/1.png" alt="Line through P(a, 0) at angle alpha to the x-axis and the rotated line at angle alpha/2, with the perpendicular from the origin">

$\tan\frac{\alpha}{2} = 2 - \sqrt{3}$

$\alpha = 30^\circ$

$y - 0 = (2 - \sqrt{3})(x - a)$

$\frac{1}{\sqrt{2}} = \frac{|(2 - \sqrt{3})a|}{\sqrt{4 + 3 - 4\sqrt{3} + 1}}$

$|a|(2 - \sqrt{3}) = \frac{2}{\sqrt{2}}\sqrt{2 - \sqrt{3}} \Rightarrow a = \frac{\sqrt{2}}{\sqrt{2 - \sqrt{3}}}$

$3a^2\tan^2\alpha - 2\sqrt{3} = 3 \times 2(2 + \sqrt{3})\frac{1}{3} - 2\sqrt{3} = 4$


---

## Q2 · Inverse Trigonometric Functions · OK · PDF page 3

The value of $\cot^{-1}\left(\frac{\sqrt{1 + \tan^2(2)} - 1}{\tan(2)}\right) - \cot^{-1}\left(\frac{\sqrt{1 + \tan^2\left(\frac{1}{2}\right)} + 1}{\tan\left(\frac{1}{2}\right)}\right)$ is equal to

- **(A)** $\pi - \frac{3}{2}$
- **(B)** $\pi - \frac{5}{4}$ ✅
- **(C)** $\pi + \frac{5}{2}$
- **(D)** $\pi + \frac{3}{2}$

**Answer:** B

**Solution:**

$\cot^{-1}\left(\frac{-\sec 2 - 1}{\tan 2}\right) - \cot^{-1}\left(\frac{\sec(1/2) + 1}{\tan(1/2)}\right)$

$= \cot^{-1}\left(-\left(\frac{1 + \cos 2}{\sin 2}\right)\right) - \cot^{-1}\left(\frac{1 + \cos(1/2)}{\sin(1/2)}\right)$

$= \cot^{-1}(-\cot 1) - \cot^{-1}\left(\cot\left(\frac{1}{4}\right)\right)$

$= \pi - 1 - \frac{1}{4}$

$= \pi - \frac{5}{4}$


---

## Q3 · Permutations and Combinations · OK · PDF page 4

There are 12 points in a plane, no three of which are in the same straight line, except 5 points which are collinear. Then the total number of triangles that can be formed with the vertices at any of these 12 points is

- **(A)** 200
- **(B)** 230
- **(C)** 220
- **(D)** 210 ✅

**Answer:** D

**Solution:**

${}^{12}C_3 - {}^5C_3 = 210$


---

## Q4 · Conic Sections · OK · PDF page 4

Let the ellipse $3x^2 + py^2 = 4$ pass through the centre C of the circle $x^2 + y^2 - 2x - 4y - 11 = 0$ of radius r. Let $f_1, f_2$ be the focal distances of the point C on the ellipse. Then $6f_1f_2 - r$ is equal to

- **(A)** 70 ✅
- **(B)** 74
- **(C)** 78
- **(D)** 68

**Answer:** A

**Solution:**

Center $C(1, 2)$ $\therefore p = \frac{1}{4}$

Ellipse: $\frac{x^2}{4/3} + \frac{y^2}{16} = 1$ $(b \gt a)$

$f_1f_2 = (b - ey_1)(b + ey_1) = b^2 - e^2y_1^2 = 16 - \frac{11}{12} \times 4$

$6f_1f_2 = 96 - 22 = 74$

$6f_1f_2 - r = 74 - 4 = 70$


---

## Q5 · Integrals · OK · PDF page 4

The integral $\int_{-1}^{3/2} \left(\left|\pi^2 x \sin(\pi x)\right|\right) dx$ is equal to :

- **(A)** $1 + 3\pi$ ✅
- **(B)** $4 + \pi$
- **(C)** $3 + 2\pi$
- **(D)** $2 + 3\pi$

**Answer:** A

**Solution:**

$I = \int_{-1}^{3/2} \left|\pi^2 x \sin\pi x\right| dx = \int_{-1}^{3/2} \pi\left|\pi x \sin\pi x\right| dx$

$I = \int_{-\pi}^{3\pi/2} |t \sin t|\,dt$ &emsp; (let $\pi x = t \Rightarrow \pi\,dx = dt$)

$I = 2\int_0^{\pi} |t \sin t|\,dt + \int_{\pi}^{3\pi/2} |t \sin t|\,dt$

$I = 2\int_0^{\pi} t \sin t\,dt - \int_{\pi}^{3\pi/2} t \sin t\,dt$

$I = 2\left(\left(t(-\cos t)\right)_0^{\pi} - \int_0^{\pi} (-\cos t)\,dt\right) - \left(\left(t(-\cos t)\right)_{\pi}^{3\pi/2} - \int_{\pi}^{3\pi/2} (-\cos t)\,dt\right)$

$I = 2\left(\pi \cdot 1 + (\sin t)_0^{\pi}\right) - \left(\pi \cdot (-1) + (\sin t)_{\pi}^{3\pi/2}\right)$

$I = 2\pi + \pi + 1 = 1 + 3\pi$


---

## Q6 · Three Dimensional Geometry · OK · PDF page 5

Let the values of $\lambda$ for which the shortest distance between the lines $\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}$ and $\frac{x - \lambda}{3} = \frac{y - 4}{4} = \frac{z - 5}{5}$ is $\frac{1}{\sqrt{6}}$ be $\lambda_1$ and $\lambda_2$. Then the radius of the circle passing through the points $(0, 0)$, $(\lambda_1, \lambda_2)$ and $(\lambda_2, \lambda_1)$ is :

- **(A)** $\frac{\sqrt{2}}{3}$
- **(B)** 3
- **(C)** $\frac{5\sqrt{2}}{3}$ ✅
- **(D)** 4

**Answer:** C

**Solution:**

S.D. $= \left|\frac{\left((\lambda - 1)\hat{i} + (4 - 2)\hat{j} + (5 - 3)\hat{k}\right) \cdot (\vec{b} \times \vec{d})}{|\vec{b} \times \vec{d}|}\right|$

where $\vec{b} \times \vec{d} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 4 \\ 3 & 4 & 5 \end{vmatrix} = -\hat{i} + 2\hat{j} - \hat{k}$

Now $\frac{1}{\sqrt{6}} = \left|\frac{(-\lambda + 1) + 4 - 2}{\sqrt{6}}\right|$

$3 - \lambda = \pm 1$

$\lambda = 2, 4$

Let circle, $x^2 + y^2 + 2gx + 2fy = 0$ (through origin)

it also passes through $(2, 4)$ & $(4, 2)$

$16 + 4 + 4g + 8f = 0$

$4 + 16 + 8g + 4f = 0$

Solving $f = -\frac{5}{3}$, $g = \frac{-5}{3}$

Circle radius $= \sqrt{g^2 + f^2} = \sqrt{\frac{25}{9} \times 2} = \frac{5\sqrt{2}}{3}$


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 6

Let $A = \left\lbrace \theta \in [0, 2\pi] : 1 + 10\,\text{Re}\left(\frac{2\cos\theta + i\sin\theta}{\cos\theta - 3i\sin\theta}\right) = 0\right\rbrace$. Then $\sum_{\theta \in A} \theta^2$ is equal to :

- **(A)** $8\pi^2$
- **(B)** $\frac{21}{4}\pi^2$ ✅
- **(C)** $\frac{27}{4}\pi^2$
- **(D)** $6\pi^2$

**Answer:** B

**Solution:**

Real part of $\frac{2\cos\theta + i\sin\theta}{\cos\theta - 3i\sin\theta} = \frac{2\cos^2\theta - 3\sin^2\theta}{\cos^2\theta + 9\sin^2\theta}$

Now, $1 + 10\left(\frac{2\cos^2\theta - 3\sin^2\theta}{\cos^2\theta + 9\sin^2\theta}\right) = 0$

$\cos^2\theta + 9\sin^2\theta + 20\cos^2\theta - 30\sin^2\theta = 0$

$\tan^2\theta = 1$

$\Rightarrow \theta = \frac{\pi}{4}, \frac{3\pi}{4}, \frac{5\pi}{4}, \frac{7\pi}{4}$

$\sum_{\theta \in A} \theta^2 = \frac{\pi^2}{16} + \frac{9\pi^2}{16} + \frac{25\pi^2}{16} + \frac{49\pi^2}{16} = \frac{21\pi^2}{4}$


---

## Q8 · Determinants · OK · PDF page 6

Let $A = \begin{bmatrix} 2 & 2 + p & 2 + p + q \\ 4 & 6 + 2p & 8 + 3p + 2q \\ 6 & 12 + 3p & 20 + 6p + 3q \end{bmatrix}$. If $\det(\text{adj}(\text{adj}(3A))) = 2^m \cdot 3^n$, $m, n \in \mathbb{N}$, then $m + n$ is equal to :

- **(A)** 22
- **(B)** 20
- **(C)** 26
- **(D)** 24 ✅

**Answer:** D

**Solution:**

$|A| = \begin{vmatrix} 2 & 2 + p & 2 + p + q \\ 0 & 2 & 4 + p \\ 0 & 6 & 14 + 3p \end{vmatrix}$ &emsp; $R_2 \to R_2 - 2R_1$, $R_3 \to R_3 - 3R_1$

$|A| = 2(28 + 6p - 24 - 6p) = 8$

Now, $|\text{adj}(\text{adj}(3A))| = |3A|^{(3-1)^2} = |3A|^4 = (3^3)^4\,|A|^4 = 3^{12} \cdot 2^{12}$

$m + n = 12 + 12 = 24$


---

## Q9 · Sequences and Series · OK · PDF page 6

If $\frac{1}{1^4} + \frac{1}{2^4} + \frac{1}{3^4} + \ldots\infty = \frac{\pi^4}{90}$, $\frac{1}{1^4} + \frac{1}{3^4} + \frac{1}{5^4} + \ldots\infty = \alpha$, $\frac{1}{2^4} + \frac{1}{4^4} + \frac{1}{6^4} + \ldots\infty = \beta$, then $\frac{\alpha}{\beta}$ is equal to :

- **(A)** 23
- **(B)** 18
- **(C)** 15 ✅
- **(D)** 14

**Answer:** C

**Solution:**

$\left(\frac{1}{1^4} + \frac{1}{3^4} + \frac{1}{5^4} + \ldots\infty\right) + \frac{1}{2^4}\left(\frac{1}{1^4} + \frac{1}{2^4} + \frac{1}{3^4} + \ldots\infty\right) = \frac{\pi^4}{90}$

$\alpha + \frac{1}{2^4}\left(\frac{\pi^4}{90}\right) = \frac{\pi^4}{90}$

$\alpha = \frac{\pi^4}{90}\left(1 - \frac{1}{16}\right) = \frac{\pi^4 \cdot 15}{90 \cdot 16} = \frac{\pi^4}{6 \times 16}$

Now, $\beta = \frac{\pi^4}{90} \cdot \left(\frac{1}{2^4}\right)$

$\frac{\alpha}{\beta} = 15$


---

## Q10 · Binomial Theorem · OK · PDF page 7

The number of integral terms in the expansion of $\left(5^{\frac{1}{2}} + 7^{\frac{1}{8}}\right)^{1016}$ is :

- **(A)** 127
- **(B)** 130
- **(C)** 129
- **(D)** 128 ✅

**Answer:** D

**Solution:**

$T_{r+1} = {}^{1016}C_r \cdot 5^{\frac{1016 - r}{2}} \cdot 7^{\frac{r}{8}}$

for rational terms

$\frac{1016 - r}{2}$ $\Rightarrow$ $r = 0, 2, 4, \ldots, 1016$

and $\frac{r}{8}$ = integer $\Rightarrow$ $r = 0, 8, 16, \ldots, 1016$

Common $r = 0, 8, 16, \ldots, 1016$

$1016 = 0 + (n - 1) \times 8$

$1024 = 8n$

$n = 128$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 7

The sum of the squares of the roots of $|x - 2|^2 + |x - 2| - 2 = 0$ and the squares of the roots of $x^2 - 2|x - 3| - 5 = 0$, is

- **(A)** 24
- **(B)** 30
- **(C)** 26
- **(D)** 36 ✅

**Answer:** D

**Solution:**

$|x - 2|^2 + |x - 2| - 2 = 0$

$t^2 + t - 2 = 0$

$(t + 2)(t - 1) = 0$

$t = 1, -2$

$|x - 2| = 1, -2$

$x - 2 = \pm 1$

$x = 3, 1$

Again: $x^2 - 2|x - 3| - 5 = 0$

<table><tr><th>If $x \ge 3$ then</th><th>If $x \lt 3$ then</th></tr><tr><td>$x^2 - 2x + 6 - 5 = 0$<br>$x^2 - 2x + 1 = 0$<br>$x = 1$ rejected</td><td>$x^2 + 2x - 6 - 5 = 0$<br>$x^2 + 2x - 11 = 0$<br>$x = \frac{-2 \pm \sqrt{4 + 44}}{2}$<br>$x = -1 \pm \sqrt{12}$ Selected</td></tr></table>

Now sum of square of roots $= 3^2 + 1^2 + (-1 + \sqrt{12})^2 + (-1 - \sqrt{12})^2$

$= 10 + 12 + 1 - 2\sqrt{12} + 12 + 1 + 2\sqrt{12} = 36$


---

## Q12 · Limits and Derivatives · OK · PDF page 8

Given below are two statements :

Statement-I : $\lim_{x \to 0}\left(\frac{\tan^{-1}x + \log_e\sqrt{\frac{1 + x}{1 - x}} - 2x}{x^5}\right) = \frac{2}{5}$

Statement-II : $\lim_{x \to 1}\left(x^{\frac{2}{1 - x}}\right) = \frac{1}{e^2}$

In the light of the above statements, choose the correct answer from the options given below :

- **(A)** Both Statement I and Statement II are true ✅
- **(B)** Both Statement I and Statement II are false
- **(C)** Both Statement I is true but Statement II are false
- **(D)** Statement I is false but Statement II are true

**Answer:** A

**Solution:**

Statement-I : $\lim_{x \to 0}\left(\frac{\tan^{-1}x + \log_e\sqrt{\frac{1 + x}{1 - x}} - 2x}{x^5}\right) = \frac{2}{5}$

$\Rightarrow \lim_{x \to 0}\frac{\left(x - \frac{x^3}{3} + \frac{x^5}{5} + \ldots\right) + \frac{1}{2}\left(\left(x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \frac{x^5}{5} \ldots\right) - \left(-x - \frac{x^2}{2} - \frac{x^3}{3} - \frac{x^4}{4} - \frac{x^5}{5} \ldots\right)\right) - 2x}{x^5}$

$\lim_{x \to 0}\frac{2x^5/5}{x^5} + \ldots = \frac{2}{5}$

Statement-II : $\lim_{x \to 1}\left(x^{\frac{2}{1 - x}}\right) = e^{\lim_{x \to 1}(x - 1)\cdot\frac{2}{1 - x}} = e^{-2} = \frac{1}{e^2}$


---

## Q13 · Vector Algebra · OK · PDF page 9

Let $\vec{a} = \hat{i} + 2\hat{j} + \hat{k}$ and $\vec{b} = 2\hat{i} + \hat{j} - \hat{k}$. Let $\hat{c}$ be a unit vector in the plane of the vectors $\vec{a}$ and $\vec{b}$ and be perpendicular to $\vec{a}$, Then such a vector $\hat{c}$ is :

- **(A)** $\frac{1}{\sqrt{2}}(-\hat{i} + \hat{k})$ ✅
- **(B)** $\frac{1}{\sqrt{3}}(-\hat{i} + \hat{j} - \hat{k})$
- **(C)** $\frac{1}{\sqrt{3}}(-\hat{i} - \hat{j} + \hat{k})$
- **(D)** $\frac{1}{\sqrt{5}}(\hat{j} - 2\hat{k})$

**Answer:** A

**Solution:**

Let $\vec{c} = \alpha\vec{a} + \beta\vec{b} = (\alpha + 2\beta)\hat{i} + (2\alpha + \beta)\hat{j} + (\alpha - \beta)\hat{k}$ &emsp; ...(i)

$\because \vec{c} \cdot \vec{a} = 0$

$\Rightarrow 1(\alpha + 2\beta) + 2(2\alpha + \beta) + (\alpha - \beta) = 0$

$6\alpha + 3\beta = 0 \Rightarrow \beta = -2\alpha$

Equation (i)

$\vec{c} = -3\alpha\hat{i} + 0\cdot\hat{j} + 3\alpha\hat{k}$

Again, $|\vec{c}| = 1$

$\Rightarrow 9\alpha^2 + 9\alpha^2 = 1 \Rightarrow \alpha = \pm\frac{1}{3\sqrt{2}}$

$\because \vec{c} = \pm\frac{1}{\sqrt{2}}(-\hat{i} + \hat{k})$


---

## Q14 · Straight Lines · OK · PDF page 9

Let a be the length of a side of a square OABC with O being the origin. Its side OA makes an acute angle $\alpha$ with the positive x-axis and the equations of its diagonals are $(\sqrt{3} + 1)x + (\sqrt{3} - 1)y = 0$ and $(\sqrt{3} - 1)x - (\sqrt{3} + 1)y + 8\sqrt{3} = 0$, Then $a^2$ is equal to :

- **(A)** 32
- **(B)** 24
- **(C)** 16
- **(D)** 48 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-04-08-s2-mat-q14/1.png" alt="Square OABC with its diagonals meeting at P, side OA of length a">

Point of intersection of diagonals

$P\left(-\sqrt{3}(\sqrt{3} - 1), \sqrt{3}(\sqrt{3} + 1)\right)$

$OP = \sqrt{24}$

Now, $OA^2 = OP^2 + PA^2$

$a^2 = 24 + 24$

$a^2 = 48$


---

## Q15 · Probability · OK · PDF page 10

If A and B are two events such that $P(A) = 0.7$, $P(B) = 0.4$ and $P(A \cap \bar{B}) = 0.5$, where $\bar{B}$ denotes the complement of B, then $P(B \mid (A \cup \bar{B}))$ is equal to :

- **(A)** $\frac{1}{6}$
- **(B)** $\frac{1}{4}$ ✅
- **(C)** $\frac{1}{3}$
- **(D)** $\frac{1}{2}$

**Answer:** B

**Solution:**

$P\left(\frac{B}{A \cup \bar{B}}\right) = \frac{P\left(B \cap (A \cup \bar{B})\right)}{P(A \cup \bar{B})}$

$= \frac{P(A \cap B)}{1 - P(\bar{A} \cap B)}$

$= \frac{0.2}{1 - 0.2} = \frac{1}{4}$

$P(A \cap \bar{B}) = P(A) - P(A \cap B) \Rightarrow 0.5 = 0.7 - P(A \cap B) \Rightarrow P(A \cap B) = 0.2$


---

## Q16 · Matrices · OK · PDF page 10

Let $\alpha$ be a solution of $x^2 + x + 1 = 0$, and for some a and b in $\mathbb{R}$, $[4\;\; a\;\; b]\begin{bmatrix} 1 & 16 & 13 \\ -1 & -1 & 2 \\ -2 & -14 & -8 \end{bmatrix} = [0\;\; 0\;\; 0]$.

If $\frac{4}{\alpha^4} + \frac{m}{\alpha^a} + \frac{n}{\alpha^b} = 3$, then $m + n$ is equal to ........

- **(A)** 8
- **(B)** 7
- **(C)** 11 ✅
- **(D)** 3

**Answer:** C

**Solution:**

$4 - a - 2b = 0$, $64 - a - 14b = 0$, $52 + 2a - 8b = 0$.

$\Rightarrow a = -6, b = 5$

Now, $\frac{4}{\alpha^4} + \frac{m}{\alpha^a} + \frac{n}{\alpha^b} = 3 \Rightarrow \frac{4}{\omega^4} + \frac{m}{\omega^{-6}} + \frac{n}{\omega^5} = 3$

$4\omega^2 + m + n\omega = 3$.

$\Rightarrow \left(\frac{m - 3}{4}\right) + \left(\frac{n}{4}\right)\omega + \omega^2 = 0$

Clearly, $\frac{m - 3}{4} = 1, \frac{n}{4} = 1$ ($\because 1 + \omega + \omega^2 = 0$)

$m = 7, n = 4$


---

## Q17 · Integrals · OK · PDF page 11

Let f(x) be a positive function and $I_1 = \int_{-\frac{1}{2}}^{1} 2x\,f(2x(1 - 2x))\,dx$ and $I_2 = \int_{-1}^{2} f(x(1 - x))\,dx$. Then the value of $\frac{I_2}{I_1}$ is equal to :

- **(A)** 4 ✅
- **(B)** 6
- **(C)** 9
- **(D)** 12

**Answer:** A

**Solution:**

$I_1 = \int_{-1/2}^{1} 2x\,f(2x(1 - 2x))\,dx$

$I_1 = \int_{-1}^{2} t\,f(t(1 - t))\frac{dt}{2}$ &emsp; ...(i) &emsp; (put $2x = t$)

Use prop. V

$I_1 = \int_{-1}^{2} (1 - t)\,f((1 - t)t)\frac{dt}{2}$ &emsp; ...(ii)

Equation (1) + (2)

$2I_1 = \int_{-1}^{2} f(t(1 - t))\frac{dt}{2}$

$4I_1 = \int_{-1}^{2} f(t(1 - t))\,dt = I_2$


---

## Q18 · Relations and Functions · OK · PDF page 12

Let $A = \lbrace 0, 1, 3, 4, 5\rbrace$, Let R be relation on A defined by $(x, y) \in R$ if and only if $\max\lbrace x, y\rbrace \in \lbrace 3, 4\rbrace$, Then among the statements

(S$_1$) : The number of elements is R is 18, and

(S$_2$) : The relation R is symmetric but neither reflexive nor transitive :

- **(A)** only (S$_1$) is true
- **(B)** only (S$_2$) is true ✅
- **(C)** both are false
- **(D)** both are true

**Answer:** B

> ⚠️ The printed working lists the pairs (2,3), (3,2), (2,4), (4,2) and gets n(R) = 16, but 2 is not in the given set A = {0, 1, 3, 4, 5}; with A as printed, R has 12 elements. S1 (18 elements) is false either way and S2 is true, so the answer (2) is unaffected.

**Solution:**

$R = \lbrace(0,3), (3,0), (1,3), (3,1), (2,3), (3,2), (3,3), (4,3), (3,4), (0,4), (4,0), (1,4), (4,1), (2,4), (4,2), (4,4)\rbrace$

$n(R) = 16$.


---

## Q19 · Application of Derivatives · OK · PDF page 12

Let the function $f(x) = \frac{x}{3} + \frac{3}{x} + 3, x \ne 0$, be strictly increasing in $(-\infty, \alpha_1) \cup (\alpha_2, \infty)$ and strictly decreasing in $(\alpha_3, \alpha_4) \cup (\alpha_4, \alpha_5)$. Then $\sum_{i=1}^{5} \alpha_i^2$ is equal to :

- **(A)** 28
- **(B)** 36 ✅
- **(C)** 48
- **(D)** 40

**Answer:** B

**Solution:**

$f'(x) = \frac{-3}{x^2} + \frac{1}{3} = \frac{x^2 - 9}{3x^2} = \frac{(x + 3)(x - 3)}{3x^2}$

Sign of $f'(x)$: $+$ for $x \lt -3$, $-$ for $-3 \lt x \lt 0$, $-$ for $0 \lt x \lt 3$, $+$ for $x \gt 3$

$f(x) \uparrow$ in $x \in (-\infty, -3) \cup (3, \infty)$

$f(x) \downarrow$ in $x \in (-3, 0) \cup (0, 3)$

$\alpha_1 = -3, \alpha_2 = 3, \alpha_3 = -3, \alpha_4 = 0, \alpha_5 = 3$

$\sum_{i=1}^{5} \alpha_i^2 = 9 + 9 + 9 + 0 + 9 = 36$


---

## Q20 · Differential Equations · OK · PDF page 13

Let $f(x) = x - 1$ and $g(x) = e^x$ for $x \in \mathbb{R}$. If $\frac{dy}{dx} = \left(e^{-2\sqrt{x}}\,g(f(f(x))) - \frac{y}{\sqrt{x}}\right)$, $y(0) = 0$, then $y(1)$ is :

- **(A)** $\frac{2e - 1}{e^3}$
- **(B)** $\frac{e - 1}{e^4}$ ✅
- **(C)** $\frac{1 - e^2}{e^4}$
- **(D)** $\frac{1 - e^3}{e^4}$

**Answer:** B

**Solution:**

$f(f(x)) = (x - 1) - 1 = x - 2$

$g(f(f(x))) = e^{x-2}$

Now $\frac{dy}{dx} = e^{-2\sqrt{x}} \cdot e^{x-2} - \frac{1}{\sqrt{x}}y$

$\frac{dy}{dx} + \frac{1}{\sqrt{x}} \cdot y = e^{-2\sqrt{x} + x - 2}$ &emsp; ....(1)

I.F. $= e^{\int \frac{dx}{\sqrt{x}}} = e^{2\sqrt{x}}$

Solution of equation (1): $y \cdot e^{2\sqrt{x}} = \int e^{x-2}\,dx$

$y \cdot e^{2\sqrt{x}} = e^{x-2} + C$

$y \cdot e^{2\sqrt{x}} = e^{x-2} - e^{-2}$ &emsp; ($\because y(0) = 0$)

$y(1) = \frac{e^{-1} - e^{-2}}{e^2} = \frac{e - 1}{e^4}$


---

## Q21 · Binomial Theorem · OK · PDF page 13

The product of the last two digits of $(1919)^{1919}$ is \_\_\_\_\_\_\_\_


**Answer:** 63 (± 0)

**Solution:**

$(1920 - 1)^{1919}$

$= {}^{1919}C_0(1920)^{1919} - \ldots + {}^{1919}C_{1918}(1920) - {}^{1919}C_{1919}$

$= 100[\lambda] + 1919 \times 1920 - 1$

$= 100\lambda + 3684480 - 1$

$100\lambda + 3684479$

Product of last two digits is $= 7 \times 9 = 63$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 13

Let the area of the triangle formed by the lines $x + 2 = y - 1 = z$, $\frac{x - 3}{5} = \frac{y}{-1} = \frac{z - 1}{1}$ and $\frac{x}{-3} = \frac{y - 3}{3} = \frac{z - 2}{1}$ be A. Then $A^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 56 (± 0)

**Solution:**

<img src="images/jeemain-2025-04-08-s2-mat-q22/1.png" alt="Triangle ABC with A(-2, 1, 0), B(3, 0, 1), C(0, 3, 2) formed by the lines L1, L2, L3">

$L_1 : \frac{x + 2}{1} = \frac{y - 1}{1} = \frac{z - 0}{1}$ : $L_2 : \frac{x - 3}{5} = \frac{y}{-1} = \frac{z - 1}{1}$ : $L_3 : \frac{x - 0}{-3} = \frac{y - 3}{3} = \frac{z - 2}{1}$

$A = \frac{1}{2}|\overrightarrow{AB} \times \overrightarrow{AC}| = \left|\frac{1}{2}\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 5 & -1 & 1 \\ 2 & 2 & 2 \end{vmatrix}\right|$

$A = \frac{1}{2}\left|(-4\hat{i} - 8\hat{j} + 12\hat{k})\right|$

$A = \sqrt{4 + 16 + 36}$


---

## Q23 · Application of Integrals · OK · PDF page 14

Let the area of the bounded region $\lbrace(x, y) : 0 \le 9x \le y^2, y \ge 3x - 6\rbrace$ be A. Then 6A is equal to \_\_\_\_\_\_\_\_.


**Answer:** 15 (± 0)

**Solution:**

<img src="images/jeemain-2025-04-08-s2-mat-q23/1.png" alt="Region bounded by the y-axis, the parabola y^2 = 9x and the line y = 3x - 6, between (0, -6), (1, -3) and (0, 0), shaded">

$A = \int_{-3}^{0}\left(\frac{y^2}{9} - 0\right)dy + \frac{1}{2} \cdot 1 \cdot 3$

$A = \left(\frac{y^3}{27}\right)_{-3}^{0} + \frac{3}{2} = \frac{5}{2}$

$6A = 15$


---

## Q24 · Relations and Functions · OK · PDF page 15

Let the domain of the function $f(x) = \cos^{-1}\left(\frac{4x + 5}{3x - 7}\right)$ be $[\alpha, \beta]$ and the domain of $g(x) = \log_2(2 - 6\log_{27}(2x + 5))$ be $(\gamma, \delta)$. Then $|7(\alpha + \beta) + 4(\gamma + \delta)|$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 96 (± 0)

**Solution:**

Domain of $f(x)$: $-1 \le \frac{4x + 5}{3x - 7} \le 1$

$\frac{4x + 5}{3x - 7} + 1 \ge 0$ and $\frac{4x + 5}{3x - 7} - 1 \le 0$

$\frac{7x - 2}{3x - 7} \ge 0$ and $\frac{x + 12}{3x - 7} \le 0$

$x \in \left(-\infty, \frac{2}{7}\right] \cup \left(\frac{7}{3}, \infty\right)$ \_\_\_\_(1) &emsp; $x \in \left[-12, \frac{7}{3}\right)$ \_\_\_\_(2)

(1) & (2) &emsp; $x \in \left[-12, \frac{2}{7}\right] \equiv [\alpha, \beta]$

Domain of $g(x)$: (i) $2x + 5 \gt 0 \Rightarrow x \gt -\frac{5}{2}$ \_\_\_\_(3)

(ii) $2 - 6\log_{27}(2x + 5) \gt 0$

$(27)^{1/3} \gt 2x + 5$

$2x + 5 \lt 3 \Rightarrow x + 1 \lt 0$

$x \lt -1$ \_\_\_\_(4)

(3) & (4)

$x \in \left(-\frac{5}{2}, -1\right) \equiv (\gamma, \delta)$

Now $\left|7(\alpha + \beta) + 4(\gamma + \delta)\right| = \left|7\left(-12 + \frac{2}{7}\right) + 4\left(-1 - \frac{5}{2}\right)\right| = 96$


---

## Q25 · Conic Sections · OK · PDF page 15

Let r be the radius of the circle, which touches x-axis at point $(\alpha, 0)$, $\alpha \lt 0$ and the parabola $y^2 = 9x$ at the point $(4, 6)$. Then r is equal to \_\_\_\_\_\_\_\_.


**Answer:** 30 (± 0)

**Solution:**

<img src="images/jeemain-2025-04-08-s2-mat-q25/1.png" alt="Circle touching the x-axis on its negative side and the parabola y^2 = 9x at P(4, 6)">

Tangent at P:

$y \cdot 6 = 9\left(\frac{x + 4}{2}\right)$

$12y - 9x - 36 = 0$

$4y - 3x - 12 = 0$

Equation of circle: $(x - 4)^2 + (y - 6)^2 + \lambda(4y - 3x - 12) = 0$

$x^2 - 8x + 16 + y^2 - 12y + 36 + 4\lambda y - 3\lambda x - 12\lambda = 0$

$x^2 + y^2 - x(8 + 3\lambda) - y(12 - 4\lambda) + 52 - 12\lambda = 0$ \_\_\_\_ (1)

Touches x-axis $\therefore g^2 = c$

$\left(\frac{8 + 3\lambda}{2}\right)^2 = 52 - 12\lambda$

$64 + 9\lambda^2 + 48\lambda = 208 - 48\lambda$

$9\lambda^2 + 96\lambda - 144 = 0$

$3\lambda^2 + 32\lambda - 48 = 0$

$3\lambda^2 + 36\lambda - 4\lambda - 48 = 0$

$3\lambda(\lambda + 12) - 4(\lambda + 12) = 0$

$\lambda = -12, \frac{4}{3}$ (Rejected) ($\because \alpha \lt 0$)

equation (1): $x^2 + y^2 + 28x - 60y + 196 = 0$

$r = \sqrt{(14)^2 + (30)^2 - 196} = 30$
