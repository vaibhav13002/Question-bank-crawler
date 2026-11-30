# 27 Jul 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-07-27-s1/resonance_Mathematics.pdf`


---

## Q1 · Integrals · OK · PDF page 2

The value of $\lim_{n \to \infty} \frac{1}{n}\sum_{j=1}^{n} \frac{(2j - 1) + 8n}{(2j - 1) + 4n}$ is equal to:

- **(A)** $1 + 2\log_e\left(\frac{3}{2}\right)$ ✅
- **(B)** $3 + 2\log_e\left(\frac{2}{3}\right)$
- **(C)** $2 - \log_e\left(\frac{2}{3}\right)$
- **(D)** $5 + \log_e\left(\frac{3}{2}\right)$

**Answer:** A

**Solution:**

$\lim_{n \to \infty} \frac{1}{n}\sum_{j=1}^{n} \frac{2\frac{j}{n} - \frac{1}{n} + 8}{2\frac{j}{n} - \frac{1}{n} + 4}$

$= \int_0^1 \frac{2x + 8}{2x + 4}dx$

$= \int_0^1 dx + \int_0^1 \frac{4}{2x + 4}dx$

$= 1 + 4 \cdot \frac{1}{2}\left[\ln(2x + 4)\right]_0^1$

$= 1 + 2\left[\ln 6 - \ln 4\right]$

$= 1 + 2\ln\left(\frac{3}{2}\right)$


---

## Q2 · Conic Sections · OK · PDF page 2

Let $A = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid 2x^2 + 2y^2 - 2x - 2y = 1\}$, $B = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid 4x^2 + 4y^2 - 16y + 7 = 0\}$ and $C = \{(x, y) \in \mathbb{R} \times \mathbb{R} \mid x^2 + y^2 - 4x - 2y + 5 \le r^2\}$.

Then the minimum value of $|r|$ such that $A \cup B \subseteq C$ is equal to:

- **(A)** $\frac{3 + \sqrt{10}}{2}$
- **(B)** $\frac{2 + \sqrt{10}}{2}$
- **(C)** $\frac{3 + 2\sqrt{5}}{2}$ ✅
- **(D)** $1 + \sqrt{5}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-07-27-s1-mat-q2/1.png" alt="Three circles: circle C centred at P(2, 1) enclosing circle A centred at (1, 1) and circle B centred at Q(0, 2) with radius 3/2, drawn on x and y axes, with the line from P through Q to the far point of B">

Let centre of circle $C$ is $P$

Centre of circle $B$ is $Q$

For $A \cup B \subseteq C$

$r \ge PQ + \frac{3}{2}$

$r \ge \sqrt{2^2 + 1^2} + \frac{3}{2}$

$r \ge \frac{3 + 2\sqrt{5}}{2} \Rightarrow r_{\min} = \frac{3 + 2\sqrt{5}}{2}$


---

## Q3 · Continuity and Differentiability · OK · PDF page 3

Let $f : \left(-\frac{\pi}{4}, \frac{\pi}{4}\right) \to \mathbb{R}$ be defined as

$f(x) = \begin{cases} (1 + |\sin x|)^{\frac{3a}{|\sin x|}} & , \ -\frac{\pi}{4} \lt x \lt 0 \\ b & , \ x = 0 \\ e^{\cot 4x / \cot 2x} & , \ 0 \lt x \lt \frac{\pi}{4} \end{cases}$

If $f$ is continuous at $x = 0$, then the value of $6a + b^2$ is equal to :

- **(A)** $e$
- **(B)** $1 + e$ ✅
- **(C)** $1 - e$
- **(D)** $e - 1$

**Answer:** B

**Solution:**

$\text{RHL} = f(0^+) = \lim_{x \to 0^+} e^{\cot 4x / \cot 2x} = \lim_{x \to 0^+} e^{\tan 2x / \tan 4x} = e^{\frac{1}{2}}$

$\text{LHL} = f(0^-) = \lim_{x \to 0^-} (1 - \sin x)^{\frac{3a}{-\sin x}}$

$= e^{\lim_{x \to 0^-} \frac{-3a}{\sin x}(-\sin x)} = e^{3a}$

For $f(x)$ to be continuous

$f(0^+) = f(0^-) = f(0)$

$\Rightarrow e^{\frac{1}{2}} = e^{3a} = b \Rightarrow a = \frac{1}{6}$ and $b = e^{\frac{1}{2}}$

$\Rightarrow 6a + b^2 = 1 + e$


---

## Q4 · Sets · OK · PDF page 4

The compound statement $(P \vee Q) \wedge (\sim P) \Rightarrow Q$ is equivalent to

- **(A)** $\sim(P \Rightarrow Q) \Leftrightarrow P \wedge \sim Q$ ✅
- **(B)** $\sim(P \Rightarrow Q)$
- **(C)** $P \wedge \sim Q$
- **(D)** $P \vee Q$

**Answer:** A

**Solution:**

$(P \vee Q) \wedge (\sim P) \Rightarrow Q$

<table><tr><th>$P$</th><th>$Q$</th><th>$P \vee Q$</th><th>$\sim P$</th><th>$(P \vee Q) \wedge (\sim P)$</th><th>$(P \vee Q) \wedge (\sim P) \Rightarrow Q$</th><th>$P \Rightarrow Q$</th><th>$\sim(P \Rightarrow Q)$</th><th>$\sim Q$</th><th>$P \wedge \sim Q$</th><th>$\sim(P \Rightarrow Q) \Leftrightarrow (P \wedge \sim Q)$</th></tr><tr><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td></tr><tr><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td></tr><tr><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td></tr><tr><td>F</td><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>F</td><td>T</td></tr></table>


---

## Q5 · Conic Sections · OK · PDF page 4

Let $P$ and $Q$ be two distinct points on a circle which has centre at $C(2, 3)$ and which passes through origin $O$. If $OC$ is perpendicular to both the line segments $CP$ and $CQ$, then the set $\{P, Q\}$ is equal to:

- **(A)** $\{(-1, 5), (5, 1)\}$ ✅
- **(B)** $\{(2 + 2\sqrt{2},\ 3 - \sqrt{5}),\ (2 - 2\sqrt{2},\ 3 + \sqrt{5})\}$
- **(C)** $\{(2 + 2\sqrt{2},\ 3 + \sqrt{5}),\ (2 - 2\sqrt{2},\ 3 - \sqrt{5})\}$
- **(D)** $\{(4, 0), (0, 6)\}$

**Answer:** A

**Solution:**

$(x - 2)^2 + (y - 3)^2 = 13$

<img src="images/jeemain-2021-07-27-s1-mat-q5/1.png" alt="Circle with centre C(2, 3), a diameter line through P and Q with the radius CO from the origin (0, 0) drawn dotted and meeting that diameter at a right angle at C">

Equation of line OC

$y = \frac{3}{2}x$

line perpendicular to the above line and passing through $(2, 3)$ is $3y + 2x = 13$

Coordinates of $P, Q \Rightarrow (2 \pm \sqrt{13}\cos\theta,\ 3 \pm \sqrt{13}\sin\theta)$

$\Rightarrow \left(2 \pm \sqrt{13}\left(\frac{-3}{\sqrt{13}}\right),\ 3 \pm \sqrt{13}\left(\frac{2}{\sqrt{13}}\right)\right)$

$\Rightarrow (-1, 5)$ & $(5, 1)$


---

## Q6 · Vector Algebra · OK · PDF page 5

Let $\vec{a} = \hat{i} + \hat{j} + 2\hat{k}$ and $\vec{b} = -\hat{i} + 2\hat{j} + 3\hat{k}$. Then the vector product $(\vec{a} + \vec{b}) \times \left(\left(\vec{a} \times \left((\vec{a} - \vec{b}) \times \vec{b}\right)\right) \times \vec{b}\right)$ is equal to :

- **(A)** $7(30\hat{i} - 5\hat{j} + 7\hat{k})$
- **(B)** $5(34\hat{i} - 5\hat{j} + 3\hat{k})$
- **(C)** $5(30\hat{i} - 5\hat{j} + 7\hat{k})$
- **(D)** $7(34\hat{i} - 5\hat{j} + 3\hat{k})$ ✅

**Answer:** D

**Solution:**

$\vec{a} = \hat{i} + \hat{j} + 2\hat{k},\ \vec{b} = -\hat{i} + 2\hat{j} + 3\hat{k}$

$\vec{a} + \vec{b} = 3\hat{j} + 5\hat{k},\ \vec{a} - \vec{b} = 2\hat{i} - \hat{j} - \hat{k}$

$(\vec{a} - \vec{b}) \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -1 & -1 \\ -1 & 2 & 3 \end{vmatrix} = -\hat{i} - 5\hat{j} + 3\hat{k}$

$\vec{a} \times ((\vec{a} - \vec{b}) \times \vec{b}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 2 \\ -1 & -5 & 3 \end{vmatrix} = 13\hat{i} - 5\hat{j} - 4\hat{k}$

$(\vec{a} \times ((\vec{a} - \vec{b}) \times \vec{b})) \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 13 & -5 & -4 \\ -1 & 2 & 3 \end{vmatrix} = -7\hat{i} - 35\hat{j} + 21\hat{k}$

$(\vec{a} + \vec{b}) \times ((\vec{a} \times ((\vec{a} - \vec{b}) \times \vec{b})) \times \vec{b}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 0 & 3 & 5 \\ -7 & -35 & 21 \end{vmatrix}$

$= 7\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 0 & 3 & 5 \\ -1 & -5 & 3 \end{vmatrix}$

$= 7(34\hat{i} - 5\hat{j} + 3\hat{k})$


---

## Q7 · Matrices · OK · PDF page 6

Let $A = \begin{bmatrix} 1 & 2 \\ -1 & 4 \end{bmatrix}$. If $A^{-1} = \alpha I + \beta A$, $\alpha, \beta \in \mathbb{R}$, $I$ is a $2 \times 2$ identity matrix, then $4(\alpha - \beta)$ is equal to:

- **(A)** $\frac{8}{3}$
- **(B)** 4 ✅
- **(C)** 2
- **(D)** 5

**Answer:** B

**Solution:**

$A = \begin{bmatrix} 1 & 2 \\ -1 & 4 \end{bmatrix}$

$|A - I\lambda| = 0$

$\begin{vmatrix} 1 - \lambda & 2 \\ -1 & 4 - \lambda \end{vmatrix} = 0$

$\lambda^2 - 5\lambda + 6 = 0$

$\Rightarrow A^2 - 5A + 6I = 0$

Multiply both side by $A^{-1}$

$A - 5I + 6A^{-1} = 0$

$A^{-1} = \frac{1}{6}(5I - A) = \frac{5}{6}I - \frac{1}{6}A$ ... (1)

$A^{-1} = \alpha I + \beta A$ ... (2)

comparing equation (1) and (2) we get

$\alpha = \frac{5}{6},\ \beta = -\frac{1}{6}$

$4(\alpha - \beta) = 4\left(\frac{5}{6} + \frac{1}{6}\right) = 4$


---

## Q8 · Complex Numbers and Quadratic Equations · OK · PDF page 6

Let $C$ be the set of all complex numbers. Let

$S_1 = \{z \in C \mid |z - 3 - 2i|^2 = 8\}$,

$S_2 = \{z \in C \mid \text{Re}(z) \ge 5\}$ and

$S_3 = \{z \in C \mid |z - \bar{z}| \ge 8\}$.

Then the number of elements in $S_1 \cap S_2 \cap S_3$ is equal to:

- **(A)** Infinite
- **(B)** 0
- **(C)** 1 ✅
- **(D)** 2

**Answer:** C

**Solution:**

Let $z = x + iy$

<img src="images/jeemain-2021-07-27-s1-mat-q8/1.png" alt="Argand plane with a circle centred at C(3, 2) touching the vertical line x = 5 near the point (3 + 2 root 2, 2) and passing through (5, 4) on the horizontal line y = 4; the region above y = 4 and the region to the right of x = 5 are hatched, overlapping only at (5, 4)">

$S_3 \Rightarrow |2iy| \ge 8 \Rightarrow |y| \ge 4$

$S_2 \Rightarrow x \ge 5$

$S_1 \Rightarrow |z - 3 - 2i|^2 = 8 = (x - 3)^2 + (y - 2)^2 = 8$

Is a circle with centre $(3, 2)$ and radius $= 2\sqrt{2}$

$\because$ Circle passes through $(5, 4)$

$\Rightarrow$ There is exactly one point $(5, 4)$ in $S_1 \cap S_2 \cap S_3$


---

## Q9 · Conic Sections · OK · PDF page 7

A ray of light through $(2, 1)$ is reflected at a point $P$ on the $y$-axis and then passes through the point $(5, 3)$. If this reflected ray is the directrix of an ellipse with eccentricity $\frac{1}{3}$ and the distance of the nearer focus from the directrix is $\frac{8}{\sqrt{53}}$, then the equation of the other directrix can be:

- **(A)** $2x - 7y + 29 = 0$ or $2x - 7y - 7 = 0$ ✅
- **(B)** $2x - 7y - 39 = 0$ or $2x - 7y - 7 = 0$
- **(C)** $11x - 7y - 8 = 0$ or $11x + 7y + 15 = 0$
- **(D)** $11x + 7y + 8 = 0$ or $11x + 7y - 15 = 0$

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-07-27-s1-mat-q9/1.png" alt="Axes with the point P on the y-axis; the incident ray comes from (2, 1) up to P, the reflected ray goes from P to (5, 3); the mirror image (-2, 1) of the source point is marked to the left of the y-axis, and the x-axis is marked at 5">

Equation of reflected ray

$(y - 3) = \frac{2}{7}(x - 5)$

$7y - 21 = 2x - 10$

$2x - 7y + 11 = 0$

Let equation of other directrix be $2x - 7y + \lambda = 0$

Distance of directrix from focus

$\frac{a}{e} - ae = \frac{8}{\sqrt{53}}$ $\quad\left[e = \frac{1}{3}\right]$

$3a - \frac{a}{3} = \frac{8}{\sqrt{53}}$

$a = \frac{3}{\sqrt{53}}$

Distance between two directrix $= \frac{2a}{e}$

$= 2 \times 3 \times \frac{3}{\sqrt{53}} = \frac{18}{\sqrt{53}}$

$\left|\frac{\lambda - 11}{\sqrt{53}}\right| = \frac{18}{\sqrt{53}}$

$\lambda = 29, -7$

$2x - 7y - 7 = 0$ or $2x - 7y + 29 = 0$


---

## Q10 · Application of Integrals · OK · PDF page 8

If the area of the bounded region $R = \left\{(x, y) : \max\{0, \log_e x\} \le y \le 2^x,\ \frac{1}{2} \le x \le 2\right\}$ is $\alpha(\log_e 2)^{-1} + \beta(\log_e 2) + \gamma$, then the value of $(\alpha + \beta - 2\gamma)^2$ is equal to:

- **(A)** 8
- **(B)** 1
- **(C)** 2 ✅
- **(D)** 4

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-07-27-s1-mat-q10/1.png" alt="Graphs of y = 2^x (upper curve) and y = ln x (lower curve, crossing the x-axis at 1) for x between 1/2 and 2; vertical lines are drawn at x = 1/2, x = 1 and x = 2, and the region between the curves is the bounded area">

Area bounded $= \int_{\frac{1}{2}}^{1} 2^x dx + \int_1^2 (2^x - \ell nx)dx$

$= \int_{\frac{1}{2}}^{2} 2^x dx - \int_1^2 \ell nx\,dx$

$= \left[\frac{2^x}{\ell n2}\right]_{\frac{1}{2}}^{2} - \left[x\ell nx - x\right]_1^2$

$= \left[\frac{4}{\ell n2} - \frac{\sqrt{2}}{\ell n2}\right] - \left[(2\ell n2 - 2) - (-1)\right]$

$= \frac{4 - \sqrt{2}}{\ell n2} - 2\ell n2 + 1$

On comparing with $\frac{\alpha}{\ell n2} + \beta\ell n2 + \gamma$

$\alpha = 4 - \sqrt{2},\ \beta = -2,\ \gamma = 1$

So, $(\alpha + \beta - 2\gamma)^2 = 2$


---

## Q11 · Binomial Theorem · OK · PDF page 9

If the coefficients of $x^7$ in $\left(x^2 + \frac{1}{bx}\right)^{11}$ and $x^{-7}$ in $\left(x - \frac{1}{bx^2}\right)^{11}$, $b \ne 0$, are equal then the value of $b$ is equal to:

- **(A)** 1 ✅
- **(B)** 2
- **(C)** -2
- **(D)** -1

**Answer:** A

**Solution:**

$\left(x^2 + \frac{1}{bx}\right)^{11}$

$T_{r+1} = {}^{11}C_r (x^2)^{11 - r}\left(\frac{1}{bx}\right)^r$

$= {}^{11}C_r x^{22 - 2r - r}\frac{1}{b^r}$

$= {}^{11}C_r x^{22 - 3r} \cdot \frac{1}{b^r}$

Coeff of $x^7 \Rightarrow 22 - 3r = 7$

$15 = 3r \Rightarrow r = 5$

Now, $\left(x - \frac{1}{bx^2}\right)^{11}$

$T_{r+1} = {}^{11}C_r x^{11 - r}\frac{1}{(bx^2)^r}$

$= {}^{11}C_r x^{11 - 3r}\frac{1}{b^r}$

Coeff of $x^{-7} \Rightarrow 11 - 3r = -7$

$18 = 3r \Rightarrow r = 6$

${}^{11}C_5 \frac{1}{b^5} = {}^{11}C_6 \frac{1}{b^6}$

$b^5(b - 1) = 0$

$\Rightarrow b = 1,\ b \ne 0$


---

## Q12 · Trigonometric Functions · OK · PDF page 10

If $\sin\theta + \cos\theta = \frac{1}{2}$, then $16(\sin(2\theta) + \cos(4\theta) + \sin(6\theta))$ is equal to:

- **(A)** 27
- **(B)** 23
- **(C)** -27
- **(D)** -23 ✅

**Answer:** D

**Solution:**

$(\sin\theta + \cos\theta)^2 = \frac{1}{4}$

$1 + \sin 2\theta = \frac{1}{4}$

$\sin 2\theta = \frac{-3}{4}$

$16(\sin 2\theta + \cos 4\theta + \sin 6\theta) = 16(\sin 2\theta + 1 - 2\sin^2 2\theta + 3\sin 2\theta - 4\sin^3 2\theta)$

$= 16(4\sin 2\theta + 1 - 2\sin^2 2\theta - 4\sin^3 2\theta) = -23$


---

## Q13 · Limits and Derivatives · OK · PDF page 11

Let $f : \mathbb{R} \to \mathbb{R}$ be a function such that $f(2) = 4$ and $f'(2) = 1$. Then, the value of $\lim_{x \to 2}\frac{x^2 f(2) - 4f(x)}{x - 2}$ is equal to:

- **(A)** 12 ✅
- **(B)** 8
- **(C)** 4
- **(D)** 16

**Answer:** A

**Solution:**

$\lim_{x \to 2}\frac{x^2 f(2) - 4f(x)}{x - 2} = \lim_{x \to 2}\frac{2xf(2) - 4f'(x)}{1} = 2 \cdot (2) \cdot f(2) - 4f'(2) = 16 - 4 = 12$


---

## Q14 · Probability · OK · PDF page 11

The probability that a randomly selected 2-digit number belongs to the set $\{n \in \mathbb{N} : (2^n - 2) \text{ is a multiple of } 3\}$ is equal to:

- **(A)** $\frac{1}{3}$
- **(B)** $\frac{2}{3}$
- **(C)** $\frac{1}{6}$
- **(D)** $\frac{1}{2}$ ✅

**Answer:** D

**Solution:**

Total number of cases $= {}^{90}C_1 = 90$

Now $2^n - 2 = (3 - 1)^n - 2$

$= {}^nC_0 3^n - {}^nC_1 3^{n-1} + \ldots + (-1)^{n-1}\,{}^nC_{n-1}3 + (-1)^n\,{}^nC_n - 2$

$= 3(3^{n-1} - n \cdot 3^{n-2} + \ldots + (-1)^{n-1} \cdot n) + (-1)^n - 2$

So $(2^n - 2)$ is multiple of 3 only when $n$ is odd

So number of favourable cases $= 45$, Hence required probability $= \frac{45}{90} = \frac{1}{2}$


---

## Q15 · Differential Equations · OK · PDF page 11

Let $y = y(x)$ be solution of the differential equation $\log_e\left(\frac{dy}{dx}\right) = 3x + 4y$, with $y(0) = 0$.

If $y\left(-\frac{2}{3}\log_e 2\right) = \alpha\log_e 2$, then the value of $\alpha$ is equal to:

- **(A)** 2
- **(B)** $\frac{1}{4}$
- **(C)** $-\frac{1}{4}$ ✅
- **(D)** $-\frac{1}{2}$

**Answer:** C

**Solution:**

$\log_e\left(\frac{dy}{dx}\right) = 3x + 4y,\ y(0) = 0$

$\frac{dy}{dx} = e^{3x} \cdot e^{4y}$

$\int e^{-4y}dy = \int e^{3x}dx$

$\frac{e^{-4y}}{-4} = \frac{e^{3x}}{3} + c$

$y(0) = 0$

$-\frac{1}{4} = \frac{1}{3} + C$

$C = -\frac{7}{12}$

$\frac{e^{-4y}}{-4} = \frac{e^{3x}}{3} - \frac{7}{12}$

Put $x = -\frac{2}{3}\log_e 2$

$\frac{e^{-4y}}{-4} = \frac{e^{3 \cdot \left(-\frac{2}{3}\right)\log_e 2}}{3} - \frac{7}{12}$

$= \frac{e^{\log_e \frac{1}{4}}}{3} - \frac{7}{12}$

$\frac{e^{-4y}}{-4} = \frac{1}{12} - \frac{7}{12} = -\frac{1}{2}$

$e^{-4y} = 2$

$-4y = \log_e 2$

$y = -\frac{1}{4}\log_e 2$

$\Rightarrow \alpha = -\frac{1}{4}$


---

## Q16 · Integrals · OK · PDF page 12

The value of the definite integral $\int_{-\frac{\pi}{4}}^{\frac{\pi}{4}} \frac{dx}{(1 + e^{x\cos x})(\sin^4 x + \cos^4 x)}$ is equal to:

- **(A)** $-\frac{\pi}{2}$
- **(B)** $-\frac{\pi}{4}$
- **(C)** $\frac{\pi}{\sqrt{2}}$
- **(D)** $\frac{\pi}{2\sqrt{2}}$ ✅

**Answer:** D

**Solution:**

$f(a + b - x) = f(x)$

$I = \int_{-\pi/4}^{\pi/4} \frac{e^{x\cos x}}{(1 + e^{x\cos x})(\sin^4 x + \cos^4 x)}dx$

$2I = \int_{-\pi/4}^{\pi/4} \frac{1}{\sin^4 x + \cos^4 x}dx$

$2I = \int_{-\pi/4}^{\pi/4} \frac{1}{1 - \frac{1}{2}\sin^2 2x}dx$

$2I = \int_{-\pi/4}^{\pi/4} \frac{2\sec^2 2x}{\sec^2 2x + 1}dx$ $\quad(\text{put } \tan 2x = t)$

$2I = \frac{4}{2}\int_0^\infty \frac{dt}{2 + t^2} = \left(\frac{1}{\sqrt{2}}\tan^{-1}\frac{t}{\sqrt{2}}\right)_0^\infty$

$I = \frac{\pi}{2\sqrt{2}}$


---

## Q17 · Conic Sections · OK · PDF page 13

Two tangents are drawn from the point $P(-1, 1)$ to the circle $x^2 + y^2 - 2x - 6y + 6 = 0$. If these tangents touch the circle at points $A$ and $B$, and if $D$ is a point on the circle such that length of the segments $AB$ and $AD$ are equal, then the area of the triangle $ABD$ is equal to:

- **(A)** 4 ✅
- **(B)** 2
- **(C)** $3(\sqrt{2} - 1)$
- **(D)** $3(\sqrt{2} + 2)$

**Answer:** A

> ⚠️ The printed working finds the area of triangle PAB (also 4) rather than ABD, and the answer is unaffected, since triangle ABD (right angled at A with AB = AD = 2 root 2) has area 4 as well.

**Solution:**

<img src="images/jeemain-2021-07-27-s1-mat-q17/1.png" alt="Circle with centre (1, 3) on x and y axes; the chord BD from B(-1, 3) to D passes through the centre, A(1, 1) is at the bottom of the circle, triangle ABD has AB and AD each marked 2 root 2, and P(-1, 1) lies on the left">

$\Delta PAB = \frac{1}{2} \times 4 \times 2 = 4$


---

## Q18 · Complex Numbers and Quadratic Equations · OK · PDF page 14

Let $\alpha, \beta$ be two roots of the equation $x^2 + (20)^{\frac{1}{4}}x + (5)^{\frac{1}{2}} = 0$. Then $\alpha^8 + \beta^8$ is equal to:

- **(A)** 50 ✅
- **(B)** 160
- **(C)** 10
- **(D)** 100

**Answer:** A

**Solution:**

$x^2 + (20)^{1/4}x + 5^{1/2} = 0,\quad \alpha^8 + \beta^8 = ?$

$(x^2 + \sqrt{5})^2 = \sqrt{20}x^2$

$x^4 + 5 + 2\sqrt{5}x^2 = \sqrt{20}x^2 = 2\sqrt{5}x^2$

$x^4 = -5$

$x^8 = 25$

$\alpha^8 = 25,\ \beta^8 = 25$

$\alpha^8 + \beta^8 = 50$


---

## Q19 · Three Dimensional Geometry · OK · PDF page 14

Let the plane passing through the point $(-1, 0, -2)$ and perpendicular to each of the planes $2x + y - z = 2$ and $x - y - z = 3$ be $ax + by + cz + 8 = 0$. Then the value of $a + b + c$ is equal to:

- **(A)** 5
- **(B)** 8
- **(C)** 4 ✅
- **(D)** 3

**Answer:** C

**Solution:**

Equation of plane is $ax + by + cz + 8 = 0$

As it passes through $(-1, 0, -2)$

so $-a - 2c + 8 = 0$ ... (1)

$ax + by + cz + 8 = 0$ is perpendicular to $2x + y - z = 2$ and $x - y - z = 3$

so $2a + b - c = 0$ .... (2)

$a - b - c = 0$ ... (3)

Solving (1), (2) and (3), we get

$a = 2,\ b = -1,\ c = 3$

so, $a + b + c = 4$


---

## Q20 · Statistics · OK · PDF page 14

If the mean and variance of the following data: 6, 10, 7, 13, $a$, 12, $b$, 12 are 9 and $\frac{37}{4}$ respectively, then $(a - b)^2$ is equal to:

- **(A)** 12
- **(B)** 32
- **(C)** 16 ✅
- **(D)** 24

**Answer:** C

**Solution:**

$9 = \frac{10 + 13 + 6 + 7 + a + 12 + b + 12}{8}$

$\Rightarrow a + b = 12$ ......... (i)

$\sum x_i^2 = 100 + 169 + 36 + 49 + a^2 + 144 + b^2 + 144 = a^2 + b^2 + 642$

$\sigma^2 = \frac{\sum x_i^2}{8} - (\bar{x})^2 = \frac{37}{4}$

$\frac{a^2 + b^2 + 642}{8} - 81 = \frac{37}{4}$

$\Rightarrow a^2 + b^2 = 80 \Rightarrow a^2 + (12 - a)^2 = 80 \Rightarrow a^2 - 12a + 32 = 0$

$\Rightarrow a = 4$ or $a = 8$

$b = 8$ or $b = 4$

$\Rightarrow (a - b)^2 = 16$


---

## Q21 · Continuity and Differentiability · OK · PDF page 15

Let $f : [0, 3] \to \mathbb{R}$ be defined by $f(x) = \min\{x - [x],\ 1 + [x] - x\}$

Where $[x]$ is the greatest integer less than or equal to $x$.

Let $P$ denote the set containing all $x \in [0, 3]$ where $f$ is discontinuous, and $Q$ denote the set containing all $x \in (0, 3)$ where $f$ is not differentiable. Then the sum of number of elements in $P$ and $Q$ is equal to \_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$f(x) = \min\{\{x\},\ 1 - \{x\}\}$

<img src="images/jeemain-2021-07-27-s1-mat-q21/1.png" alt="Graph of f(x) on [0, 3]: a zigzag of straight lines rising from 0 to height 1/2 at x = 1/2, falling to 0 at x = 1, rising to 1/2 at x = 3/2, falling to 0 at x = 2, rising to 1/2 at x = 5/2 and falling to 0 at x = 3, with a dashed line at height 1/2">

So, number discontinuous point $= 0$

Number of non-differentiable point $= 5$

$\left\{\frac{1}{2}, 1, \frac{3}{2}, 2, \frac{5}{2}\right\}$

So, $n(P) = 0,\ n(Q) = 5$

$n(P) + n(Q) = 5$


---

## Q22 · Integrals · OK · PDF page 16

Let the domain of the function $f(x) = \log_4(\log_5(\log_3(18x - x^2 - 77)))$ be $(a, b)$. Then the value of the integral $\int_a^b \frac{\sin^3 x}{\sin^3 x + \sin^3(a + b - x)}dx$ is equal to \_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$\log_5\log_3(18x - x^2 - 77) > 0$

$18x - x^2 - 77 > 3$

$x^2 - 18x + 80 \lt 0$

$(x - 8)(x - 10) \lt 0$

$x \in (8, 10)$

$\therefore a = 8$ and $b = 10$

$\therefore I = \int_a^b \frac{\sin^3 x\,dx}{\sin^3 x + \sin^3(a + b - x)} = \int_8^{10} \frac{\sin^3 x\,dx}{\sin^3 x + \sin^3(18 - x)}$

Using the property

$\int_a^b f(x)dx = \int_a^b f(a + b - x)dx$, we get

$2I = \int_8^{10} 1\,dx = 2$

$\therefore I = 1$


---

## Q23 · Three Dimensional Geometry · OK · PDF page 17

Let a plane $P$ pass through the point $(3, 7, -7)$ and contain the line, $\frac{x - 2}{-3} = \frac{y - 3}{2} = \frac{z + 2}{1}$. If distance of the plane $P$ from the origin is $d$, then $d^2$ is equal to \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

Equation of plane $a(x - 3) + b(y - 7) + c(z + 7) = 0$ ....... (i)

Where $a, b, c$ are the direction ratio of the normal to the plane

Given line is $\frac{x - 2}{-3} = \frac{y - 3}{2} = \frac{z + 2}{1}$ ....... (ii)

If plane (i) contains the given line then

$-3a + 2b + c = 0$ .........(iii)

Also point $(2, 3, -2)$ on line (ii) lies in plane (i)

$a(2 - 3) + b(3 - 7) + c(-2 + 7) = 0$

$-a - 4b + 5c = 0$ .........(iv)

Now solving (iii) and (iv)

We get $\frac{a}{14} = \frac{b}{14} = \frac{c}{14} = \lambda$ (say)

Substituting the values of a, b, and c in equation (i)

We get $x + y + z - 3 = 0$

This is equation of plane

Now distance of the plane p from the origin

$d = \left|\frac{-3}{\sqrt{1 + 1 + 1}}\right| = \frac{3}{\sqrt{3}} = \sqrt{3}$

$d^2 = 3$


---

## Q24 · Vector Algebra · OK · PDF page 17

Let $\vec{a} = \hat{i} + \hat{j} + \hat{k}$, $\vec{b}$ and $\vec{c} = \hat{j} - \hat{k}$ be three vectors such that $\vec{a} \times \vec{b} = \vec{c}$ and $\vec{a} \cdot \vec{b} = 1$. If the length of projection vector of the vector $\vec{b}$ on the vector $\vec{a} \times \vec{c}$ is $l$, then the value of $3l^2$ is equal to \_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$\vec{a} \times \vec{b} = \vec{c}$

Take dot product with $\vec{c}$

$(\vec{a} \times \vec{b}) \cdot \vec{c} = |\vec{c}|^2 = 2$

Length of projection of $\vec{b}$ on $(\vec{a} \times \vec{c})$ is $\ell$

$\ell = \frac{|\vec{b} \cdot (\vec{a} \times \vec{c})|}{|\vec{a} \times \vec{c}|}$

$\ell = \frac{2}{\sqrt{6}}$

$\ell^2 = \frac{4}{6}$

$3\ell^2 = 2$


---

## Q25 · Sequences and Series · OK · PDF page 18

If $\log_3 2, \log_3(2^x - 5), \log_3\left(2^x - \frac{7}{2}\right)$ are in an arithmetic progression, then the value of $x$ is equal to \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$2\log_3(2^x - 5) = \log_3 2 + \log_3\left(2^x - \frac{7}{2}\right)$

$\Rightarrow \log_3(2^x - 5)^2 = \log_3\left(2\left(2^x - \frac{7}{2}\right)\right)$

$\Rightarrow (2^x)^2 - 10(2^x) + 25 = 2(2^x) - 7$

$\Rightarrow (2^x)^2 - 12(2^x) + 32 = 0$

$\Rightarrow 2^x = 4$ or $8$

$\Rightarrow x = 2$ or $3$

For $x = 2$, $\log(2^x - 5)$ is not defined

$\Rightarrow x = 3$


---

## Q26 · Determinants · OK · PDF page 18

Let $f(x) = \begin{vmatrix} \sin^2 x & -2 + \cos^2 x & \cos 2x \\ 2 + \sin^2 x & \cos^2 x & \cos 2x \\ \sin^2 x & \cos^2 x & 1 + \cos 2x \end{vmatrix}$, $x \in [0, \pi]$

Then the maximum value of $f(x)$ is equal to \_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

$R_1 \to R_1 - R_2$

$R_2 \to R_2 - R_3$

$= \begin{vmatrix} -2 & -2 & 0 \\ 2 & 0 & -1 \\ \sin^2 x & \cos^2 x & 1 + \cos 2x \end{vmatrix}$

$= -2(\cos^2 x) + 2(2 + 2\cos 2x + \sin^2 x)$

$= -2\cos^2 x + 4 + 4\cos 2x + 2\sin^2 x$

$= -2(\cos^2 x - \sin^2 x) + 4\cos 2x + 4$

$= 4 + 2\cos 2x = 2(2 + \cos 2x)$, maximum value of $f(x) = 6$


---

## Q27 · Differential Equations · OK · PDF page 19

If $y = y(x),\ y \in \left[0, \frac{\pi}{2}\right)$ is the solution of the differential equation $\sec y\frac{dy}{dx} - \sin(x + y) - \sin(x - y) = 0$ with $y(0) = 0$, then $5y'\left(\frac{\pi}{2}\right)$ is equal to \_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$\sec y\frac{dy}{dx} = 2\sin(x)\cos(y)$ ..........(1)

$\int \sec^2 y\,dy = \int 2\sin x\,dx$

$\tan y = -2\cos x + c$

When $x = 0,\ y = 0 \Rightarrow c = 2$

$\tan y = -2\cos x + 2$ ..........(2)

$\because \sec^2 y\frac{dy}{dx} = 2\sin x$

$(1 + \tan^2 y)\frac{dy}{dx} = 2\sin x$ ..........(3)

By equation (2) & (3)

$\frac{dy}{dx} = \frac{2\sin x}{1 + (2 - 2\cos x)^2}$

$f'\left(\frac{\pi}{2}\right) = \frac{2}{1 + (2)^2} = \frac{2}{5} \Rightarrow 5f'\left(\frac{\pi}{2}\right) = 2$


---

## Q28 · Relations and Functions · OK · PDF page 19

Let $S = \{1, 2, 3, 4, 5, 6, 7\}$. Then the number of possible function $f : S \to S$ such that $f(m \cdot n) = f(m) \cdot f(n)$ for every $m, n \in S$ and $m \cdot n \in S$ is equal to \_\_\_\_\_\_.


**Answer:** 490 (± 0)

**Solution:**

$S = \{1, 2, 3, 4, 5, 6, 7\}$

$f : S \to S$ such that $f(m \cdot n) = f(m) \cdot f(n)\ \forall m, n \in S$ and $m \cdot n \in S$

Then

Case I $m = 1$, then $f(n) = f(1)f(n)$

$\Rightarrow f(n)(1 - f(1)) = 0$

$\Rightarrow f(1) = 1$

When $m = n = 2 \Rightarrow f(4) = f(2)f(2)$

$= \begin{cases} f(2) = 1 & \Rightarrow f(4) = 1 \\ f(2) = 2 & \Rightarrow f(4) = 4 \\ f(2) = 3 & \Rightarrow f(4) = 9 \notin S \end{cases}$

Hence $f(2)$ can be 1 or 2

Put $m = 2,\ n = 3$

$\Rightarrow f(6) = f(2)f(3) = \begin{cases} \text{when } f(2) = 1, & f(3) = 1, 2, 3, \ldots, 7 \\ & f(6) = 1, 2, 3, \ldots, 7 \quad f(4) = 4 \\ f(2) = 2 \quad \text{then} & f(3) = 1, 2, 3 \end{cases}$

Also $f(5)$ & $f(7)$ may take any value from $\{1, 2, 3, \ldots, 7\}$

So total number of such functions $= 1 \times 1 \times 7 \times 1 \times 7 \times 7 + 1 \times 1 \times 3 \times 1 \times 7 \times 7$

$= 49(7 + 3) = 490$


---

## Q29 · Determinants · OK · PDF page 20

For real numbers $\alpha$ and $\beta$, consider the following system of linear equations: $x + y - z = 2,\ x + 2y + \alpha z = 1,\ 2x - y + z = \beta$. If the system has infinite solutions, then $\alpha + \beta$ is equal to \_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

The system has infinite solution

$\Delta = \Delta_1 = \Delta_2 = \Delta_3 = 0$

$\Delta = \begin{vmatrix} 1 & 1 & -1 \\ 1 & 2 & \alpha \\ 2 & -1 & 1 \end{vmatrix} = 0$

$1(2 + \alpha) - 1(1 - 2\alpha) - 1(-1 - 4) = 0$

$3\alpha = -6$

$\alpha = -2$

$\Delta_3 = \begin{vmatrix} 1 & 1 & 2 \\ 1 & 2 & 1 \\ 2 & -1 & \beta \end{vmatrix} = 0$

$1(2\beta + 1) - 1(\beta - 2) + 2(-1 - 4) = 0$

$\beta = 7$

$\therefore \alpha + \beta = 5$


---

## Q30 · Integrals · OK · PDF page 21

Let $F : [3, 5] \to \mathbb{R}$ be a twice differentiable function on $(3, 5)$ such that $F(x) = e^{-x}\int_3^x (3t^2 + 2t + 4F'(t))dt$.

If $F'(4) = \frac{\alpha e^\beta - 224}{(e^\beta - 4)^2}$, then $\alpha + \beta$ is equal to \_\_\_\_\_\_.


**Answer:** 16 (± 0)

**Solution:**

Put $x = 3 \Rightarrow F(3) = 0$

$e^{-x}\left[t^3 + t^2 + 4F(t)\right]_3^x = F(x)$

$e^{-x}(x^3 + x^2 + 4F(x) - (27 + 9 + 4F(3))) = F(x)$

$\Rightarrow F(x) = e^{-x}(x^3 + x^2 - 36 + 4F(x))$

$\Rightarrow e^x F(x) = x^3 + x^2 - 36 + 4F(x)$

$F(x) = \frac{x^3 + x^2 - 36}{(e^x - 4)}$

$F'(x) = \frac{(3x^2 + 2x)(e^x - 4) - (e^x)(x^3 + x^2 - 36)}{(e^x - 4)^2}$

$F'(4) = \frac{56(e^4 - 4) - e^4(44)}{(e^4 - 4)^2}$

$F'(4) = \frac{12e^4 - 224}{(e^4 - 4)^2}$

Hence $\alpha = 12$ and $\beta = 4$

$\alpha + \beta = 16$
