# 2 Apr 2025 Shift 1 · Maths

25 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-04-02-s1/resonance_Mathematics-v1.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 2

Let A be the set of all functions $f : \mathbb{Z} \rightarrow \mathbb{Z}$ and R be a relation on A such that $R = \left\lbrace (f, g) : f(0) = g(1) \text{ and } f(1) = g(0) \right\rbrace$. Then R is :

- **(A)** Symmetric and transitive but not reflexive
- **(B)** Transitive but neither reflexive nor symmetric
- **(C)** Reflexive but neither symmetric nor transitive
- **(D)** Symmetric but neither reflexive nor transitive ✅

**Answer:** D

**Solution:**

$(f, g) \in R \Rightarrow f(0) = g(1), f(1) = g(0)$

$(g, f) \in R \Rightarrow g(0) = f(1), g(1) = f(0)$

$\therefore (f, g) \in R \Rightarrow (g, f) \in R$

$\therefore$ R is symmetric

$(f, f) \in R \Rightarrow f(0) = f(1)$ not true

$\therefore$ not reflexive similarly not transitive.


---

## Q2 · Vector Algebra · OK · PDF page 2

If $\vec{a}$ is a nonzero vector such that its projections on the vectors $2\hat{i} - \hat{j} + 2\hat{k}$, $\hat{i} + 2\hat{j} - 2\hat{k}$ and $\hat{k}$ are equal, then a unit vector along $\vec{a}$ is:

- **(A)** $\frac{1}{\sqrt{155}}(-7\hat{i} + 9\hat{j} + 5\hat{k})$
- **(B)** $\frac{1}{\sqrt{155}}(7\hat{i} + 9\hat{j} + 5\hat{k})$ ✅
- **(C)** $\frac{1}{\sqrt{155}}(-7\hat{i} + 9\hat{j} - 5\hat{k})$
- **(D)** $\frac{1}{\sqrt{155}}(7\hat{i} + 9\hat{j} - 5\hat{k})$

**Answer:** B

**Solution:**

$\vec{a} = a_1\hat{i} + a_2\hat{j} + a_3\hat{k}$

$\vec{a} \cdot \frac{(2\hat{i} - \hat{j} + 2\hat{k})}{3} = \vec{a} \cdot \frac{(\hat{i} + 2\hat{j} - 2\hat{k})}{3} = \vec{a} \cdot \hat{k}$

$\frac{2a_1 - a_2 + 2a_3}{3} = \frac{a_1 + 2a_2 - 2a_3}{3} = a_3$

$2a_1 - a_2 - a_3 = 0$

$a_1 + 2a_2 - 5a_3 = 0$

$\therefore \frac{a_1}{5 + 2} = \frac{a_2}{-1 + 10} = \frac{a_3}{4 + 1} = \lambda$

$a_1 = 7\lambda, a_2 = 9\lambda, a_3 = 5\lambda$

$\therefore \vec{a} = \lambda(7\hat{i} + 9\hat{j} + 5\hat{k})$

$\therefore \hat{a} = \frac{7\hat{i} + 9\hat{j} + 5\hat{k}}{\sqrt{155}}$


---

## Q3 · Application of Derivatives · OK · PDF page 3

If the function $f(x) = 2x^3 - 9ax^2 + 12a^2x + 1$, where $a \gt 0$, attains its local maximum and local minimum values at p and q, respectively, such that $p^2 = q$, then f(3) is equal to:

- **(A)** 55
- **(B)** 23
- **(C)** 37 ✅
- **(D)** 10

**Answer:** C

**Solution:**

$f(x) = 2x^3 - 9ax^2 + 12a^2x + 1$

$f'(x) = 6x^2 - 18ax + 12a^2$

$f'(x) = 6(x^2 - 3ax + 2a^2) = 6(x - a)(x - 2a)$

Sign of $f'(x)$: + before a, − between a and 2a, + after 2a

$\therefore x = p = a$ and $x = q = 2a$

Given $p^2 = q$

$\therefore a^2 = 2a \Rightarrow a = 0$ or 2 $\Rightarrow a = 2 \; (a \neq 0)$

$\therefore f(3) = 37$


---

## Q4 · Conic Sections · OK · PDF page 3

If S and S' are the foci of the ellipse $\frac{x^2}{18} + \frac{y^2}{9} = 1$ and P be a point on the ellipse, then $\min(SP \cdot S'P) + \max(SP \cdot S'P)$ is equal to:

- **(A)** 9
- **(B)** 27 ✅
- **(C)** $3(1 + \sqrt{2})$
- **(D)** $3(6 + \sqrt{2})$

**Answer:** B

**Solution:**

Let $P(3\sqrt{2}\cos\theta, 3\sin\theta)$

$(SP)(S'P) = (a - ex_1)(a + ex_1) = a^2 - e^2x_1^2$

$= 18 - \frac{1}{2} \times (18\cos^2\theta)$

$= 18 - 9\cos^2\theta$

So maximum & minimum values are 18 & 9

sum = 18 + 9 = 27


---

## Q5 · Continuity and Differentiability · OK · PDF page 3

Let $f : \mathbb{R} \rightarrow \mathbb{R}$ be a twice differentiable function such that $(\sin x \cos y)(f(2x + 2y) - f(2x - 2y)) = (\cos x \sin y)(f(2x + 2y) + f(2x - 2y))$, for all $x, y \in \mathbb{R}$. If $f'(0) = \frac{1}{2}$, then the value of $24f''\left(\frac{5\pi}{3}\right)$ is:

- **(A)** 3
- **(B)** 2
- **(C)** −3 ✅
- **(D)** −2

**Answer:** C

**Solution:**

$\frac{\sin x \cos y}{\cos x \sin y} = \frac{f(2x + 2y) + f(2x - 2y)}{f(2x + 2y) - f(2x - 2y)}$

$\frac{\sin(x + y)}{\sin(x - y)} = \frac{f(2x + 2y)}{f(2x - 2y)}$ (by C − D rule)

$\Rightarrow f(x) = \lambda \sin\frac{x}{2}$ $\because f'(0) = \frac{1}{2}$

$f'(x) = \lambda \cos\frac{x}{2} \cdot \frac{1}{2}$

$\Rightarrow \lambda = 1 \quad \therefore f(x) = \sin\frac{x}{2}$

$\therefore f'(x) = \frac{1}{2}\cos\frac{x}{2} \quad \therefore f''(x) = -\frac{1}{4}\sin\left(\frac{x}{2}\right)$

$\therefore f''\left(\frac{5\pi}{3}\right) = -\frac{1}{4}\sin\left(\frac{5\pi}{6}\right) = -\frac{1}{4} \cdot \frac{1}{2} = -\frac{1}{8}$

$\therefore 24f''\left(\frac{5\pi}{3}\right) = -3$


---

## Q6 · Determinants · OK · PDF page 4

If the system of linear equations

$3x + y + \beta z = 3$

$2x + \alpha y - z = -3$

$x + 2y + z = 4$

has infinitely many solutions, then the value of $22\beta - 9\alpha$ is:

- **(A)** 37
- **(B)** 31 ✅
- **(C)** 49
- **(D)** 43

**Answer:** B

**Solution:**

For infinite solution $D = D_1 = D_2 = D_3 = 0$

$D_2 = \begin{vmatrix} 3 & 3 & \beta \\ 2 & -3 & -1 \\ 1 & 4 & 1 \end{vmatrix} = 0$

$\Rightarrow 3(-3 + 4) - 3(2 + 1) + \beta(8 + 3) = 0$

$\Rightarrow 3 - 9 + 11\beta = 0 \Rightarrow \beta = \frac{6}{11}$

$D_3 = \begin{vmatrix} 3 & 1 & 3 \\ 2 & \alpha & -3 \\ 1 & 2 & 4 \end{vmatrix} = 0$

$\Rightarrow -2(4 - 6) + \alpha(12 - 3) + 3(6 - 1) = 0$

$\Rightarrow 4 + 9\alpha + 15 = 0$

$\Rightarrow \alpha = -\frac{19}{9}$

$\therefore 22\beta - 9\alpha = 12 + 19 = 31$


---

## Q7 · Determinants · OK · PDF page 5

Let $a \in \mathbb{R}$ and A be a matrix of order 3 × 3 such that $\det(A) = -4$ and $A + I = \begin{bmatrix} 1 & a & 1 \\ 2 & 1 & 0 \\ a & 1 & 2 \end{bmatrix}$, where I is the identity matrix of order 3 × 3. If $\det((a + 1)\operatorname{adj}((a - 1)A))$ is $2^m3^n$, $m, n \in \left\lbrace 0, 1, 2, \ldots, 20 \right\rbrace$, then m + n is equal to:

- **(A)** 16 ✅
- **(B)** 14
- **(C)** 15
- **(D)** 17

**Answer:** A

**Solution:**

$A = \begin{bmatrix} 0 & a & 1 \\ 2 & 0 & 0 \\ a & 1 & 1 \end{bmatrix}$

$\therefore |A| = -2(a - 1) = -4 \Rightarrow a - 1 = 2 \Rightarrow a = 3$

$\therefore |(a + 1)\operatorname{adj}((a - 1)A)|$

$= |4\operatorname{adj}(2A)|$

$= 4^3|\operatorname{adj}(2A)|$

$= 4^3|2A|^2$

$= 2^6 \cdot 2^6|A|^2 = 2^6 \cdot 2^6 \cdot 2^4 = 2^{16} \cdot 3^0$

$\therefore m + n = 16$


---

## Q8 · Three Dimensional Geometry · OK · PDF page 5

Let the vertices Q and R of the triangle PQR lie on the line $\frac{x + 3}{5} = \frac{y - 1}{2} = \frac{z + 4}{3}$, QR = 5 and the coordinates of the point P be (0, 2, 3). If the area of the triangle PQR is $\frac{m}{n}$, then:

- **(A)** $m - 5\sqrt{21}n = 0$
- **(B)** $2m - 5\sqrt{21}n = 0$ ✅
- **(C)** $5m - 2\sqrt{21}n = 0$
- **(D)** $5m - 21\sqrt{2}n = 0$

**Answer:** B

**Solution:**

Let foot of $\perp$ from P(0, 2, 3) on $L : \frac{x + 3}{5} = \frac{y - 1}{2} = \frac{z + 4}{3}$ is $A(-3 + 5\lambda, 1 + 2\lambda, -4 + 3\lambda)$

$\therefore$ dr's of AP : $5\lambda - 3, 2\lambda - 1, 3\lambda - 7$

$AP \perp L \therefore 5(5\lambda - 3) + 2(2\lambda - 1) + 3(3\lambda - 7) = 0$

$\Rightarrow 38\lambda - 38 = 0 \therefore \lambda = 1$

$\therefore$ A is (2, 3, −1)

$\therefore AP = \sqrt{(2 - 0)^2 + (3 - 2)^2 + (-1 - 3)^2} = \sqrt{21}$

area of triangle PQR $= \frac{1}{2} QR \cdot AP = \frac{1}{2} \cdot 5\sqrt{21} = \frac{5\sqrt{21}}{2} = \frac{m}{n}$

$m = 5\sqrt{21}, n = 2, 2m - 5\sqrt{21}n = 0$


---

## Q9 · Permutations and Combinations · OK · PDF page 6

The number of sequences of ten terms, whose terms are either 0 or 1 or 2, that contain exactly five 1s and exactly three 2s, is equal to:

- **(A)** 360
- **(B)** 45
- **(C)** 1820
- **(D)** 2520 ✅

**Answer:** D

**Solution:**

1, 1, 1, 1, 1, 2, 2, 2, 0, 0

$\frac{10!}{5!\,3!\,2!} = 2520$


---

## Q10 · Complex Numbers and Quadratic Equations · OK · PDF page 6

Let z be a complex number such that |z| = 1. If $\frac{2 + k^2z}{k + \bar{z}} = kz$, $k \in \mathbb{R}$, then the maximum distance of $k + ik^2$ from the circle $|z - (1 + 2i)| = 1$ is:

- **(A)** 3
- **(B)** $\sqrt{3} + 1$
- **(C)** $\sqrt{5} + 1$ ✅
- **(D)** 2

**Answer:** C

> ⚠️ Checked: source prints 'Ans. (4)' but marks option 3 and its solution gives √5 + 1; k = 2, distance of 2 + 4i from centre (1, 2) is √5, so √5 + 1.

**Solution:**

$2 + k^2z = k|z|^2 + k^2z$

<img src="images/jeemain-2025-04-02-s1-mat-q10/1.png" alt="circle with centre C(1, 2) and radius 1, point P(2, 4) outside it">

k = 2

$\therefore k + ik^2 = 2 + 4i$

$\therefore$ Maximum Distance = PC + r $= \sqrt{1 + 4} + 1 = \sqrt{5} + 1$


---

## Q11 · Binomial Theorem · OK · PDF page 6

The term independent of x in the expansion of $\left(\frac{(x + 1)}{(x^{2/3} + 1 - x^{1/3})} - \frac{(x - 1)}{(x - x^{1/2})}\right)^{10}$, $x \gt 1$, is:

- **(A)** 210 ✅
- **(B)** 150
- **(C)** 240
- **(D)** 120

**Answer:** A

**Solution:**

$\left((x^{1/3} + 1) - \left(\frac{\sqrt{x} + 1}{\sqrt{x}}\right)\right)^{10}$

$= \left(x^{1/3} - \frac{1}{x^{1/2}}\right)^{10}$

$T_{r+1} = {}^{10}C_r \cdot (x^{1/3})^{(10 - r)}\left(-\frac{1}{x^{1/2}}\right)^r$

$\frac{10 - r}{3} - \frac{r}{2} = 0 \Rightarrow r = 4$

$\therefore$ Term independent of x is $= {}^{10}C_6 = {}^{10}C_4 = 210$


---

## Q12 · Sequences and Series · OK · PDF page 7

Let $a_1, a_2, a_3, \ldots$ be in an A.P. such that $\sum_{k=1}^{12} a_{2k-1} = -\frac{72}{5}a_1$, $a_1 \neq 0$. If $\sum_{k=1}^{n} a_k = 0$, then n is:

- **(A)** 10
- **(B)** 18
- **(C)** 17
- **(D)** 11 ✅

**Answer:** D

**Solution:**

$\sum_{k=1}^{12} a_{2k-1} = -\frac{72}{5}a_1$

$\frac{12}{2}[2a_1 + 11(2d)] = -\frac{72}{5}a_1$

$12a_1 + 132d = -\frac{72}{5}a_1$

$60a_1 + 660d = -72a_1$

$132a_1 + 660d = 0$

$2a_1 + 10d = 0 \Rightarrow a_1 + 5d = 0$

$\sum_{k=1}^{n} a_k = 0 \Rightarrow \frac{n}{2}[2a_1 + (n - 1)d] = 0$

$2a_1 + (n - 1)d = 0$

$-10d + (n - 1)d = 0$

$-10 + n - 1 = 0 \Rightarrow n = 11$


---

## Q13 · Permutations and Combinations · OK · PDF page 7

The largest $n \in \mathbb{N}$ such that $3^n$ divides 50! is:

- **(A)** 23
- **(B)** 21
- **(C)** 20
- **(D)** 22 ✅

**Answer:** D

**Solution:**

$E(3) = \left[\frac{50}{3}\right] + \left[\frac{50}{3^2}\right] + \left[\frac{50}{3^3}\right] = 16 + 5 + 1 = 22$

$\therefore$ Exponent of 3 in 50! = 22.

$\therefore 50! = 3^{22} \cdot \lambda \quad \therefore n = 22$.


---

## Q14 · Limits and Derivatives · OK · PDF page 8

For $\alpha, \beta, \gamma \in \mathbb{R}$, if $\lim_{x \rightarrow 0} \frac{x^2 \sin\alpha x + (\gamma - 1)e^{x^2}}{\sin 2x - \beta x} = 3$, then $\beta + \gamma - \alpha$ is equal to:

- **(A)** 4
- **(B)** 6
- **(C)** 7 ✅
- **(D)** −1

**Answer:** C

**Solution:**

$\lim_{x \rightarrow 0} \frac{x^2\left(\alpha x - \frac{\alpha^3x^3}{3!} + \ldots\right) + (\gamma - 1)\left[1 + x^2 + \frac{x^4}{2!} + \ldots\right]}{2x - \frac{(2x)^3}{3!} + \ldots - \beta x}$

$\lim_{x \rightarrow 0} \frac{(\gamma - 1) + (\gamma - 1)x^2 + \alpha x^3 + \frac{(\gamma - 1)}{2!}x^4 + \ldots}{(2 - \beta)x - \frac{8}{6}x^3 + \ldots} = 3$

$\gamma = 1, \beta = 2, \frac{\alpha}{-4/3} = 3, \alpha = -4$

$\beta + \gamma - \alpha = 2 + 1 - (-4) = 7$


---

## Q15 · Vector Algebra · OK · PDF page 8

Let ABCD be a tetrahedron such that the edges AB, AC and AD are mutually perpendicular. Let the areas of the triangles ABC, ACD and ADB be 5, 6 and 7 square units respectively. Then the area (in square units) of the $\Delta BCD$ is equal to:

- **(A)** 12
- **(B)** $\sqrt{110}$ ✅
- **(C)** $\sqrt{340}$
- **(D)** $7\sqrt{3}$

**Answer:** B

**Solution:**

Let Consider A at origin and B, C, D at x, y & z axes

<img src="images/jeemain-2025-04-02-s1-mat-q15/1.png" alt="tetrahedron with A at origin, B(b i) on x-axis, C(c j) on y-axis, D(d k) on z-axis">

now area of $\Delta ABC = \left|\frac{1}{2}bc\right| = 5$

area of $\Delta ABD = \left|\frac{1}{2}bd\right| = 7$

area of $\Delta ACD = \left|\frac{1}{2}cd\right| = 6$

Now area of $\Delta BCD = \frac{1}{2}|\overrightarrow{BC} \times \overrightarrow{BD}|$

$\because \overrightarrow{BC} \times \overrightarrow{BD} = (c\hat{j} - b\hat{i}) \times (d\hat{k} - b\hat{i}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -b & c & 0 \\ -b & 0 & d \end{vmatrix}$

$= \hat{i}(cd) - \hat{j}(-bd) + \hat{k}(bc)$

$\therefore$ Area of $\Delta BCD = \frac{1}{2}|\overrightarrow{BC} \times \overrightarrow{BD}| = \frac{1}{2}\sqrt{(cd)^2 + (bd)^2 + (bc)^2}$

$= \frac{1}{2}\sqrt{100 + 196 + 144} = \frac{1}{2}\sqrt{440} = \sqrt{110}$


---

## Q16 · Conic Sections · OK · PDF page 9

Let one focus of the hyperbola $H : \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ be at $(\sqrt{10}, 0)$ and the corresponding directrix be $x = \frac{9}{\sqrt{10}}$. If e and $\ell$ respectively are the eccentricity and the length of the latus rectum of H, then $9(e^2 + \ell)$ is equal to:

- **(A)** 16 ✅
- **(B)** 14
- **(C)** 12
- **(D)** 15

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-04-02-s1-mat-q16/1.png" alt="hyperbola with centre C, directrix Z and focus S on the x-axis">

$ae = \sqrt{10}$ ...(i)

$x = \frac{a}{e} = \frac{9}{\sqrt{10}}$ ...(ii)

by (i) and (ii)

$\frac{ae}{a/e} = \frac{10}{9}$

$e^2 = \frac{10}{9}$ and a = 3

$b^2 = a^2(e^2 - 1) = a^2 \cdot \frac{1}{9}$

$b^2 = 1$

L.R. $= \frac{2b^2}{a} = \frac{2}{3}$

$\therefore 9(e^2 + \ell) = 9\left(\frac{10}{9} + \frac{2}{3}\right) = 16$.


---

## Q17 · Complex Numbers and Quadratic Equations · OK · PDF page 10

Let $P_n = \alpha^n + \beta^n$, $n \in \mathbb{N}$. If $P_{10} = 123$, $P_9 = 76$, $P_8 = 47$ and $P_1 = 1$, then the quadratic equation having roots $\frac{1}{\alpha}$ and $\frac{1}{\beta}$ is:

- **(A)** $x^2 - x - 1 = 0$
- **(B)** $x^2 - x + 1 = 0$
- **(C)** $x^2 + x - 1 = 0$ ✅
- **(D)** $x^2 + x + 1 = 0$

**Answer:** C

**Solution:**

$P(x) = ax^2 + bx + c$, $P_1 = 1 \Rightarrow \alpha + \beta = 1 \Rightarrow -\frac{b}{a} = 1 \Rightarrow a = -b$

$aP_{10} + bP_9 + cP_8 = 0$

$123a + 76b + 47c = 0$

$47a + 47c = 0$

$a = -c = -b$

So, equation $x^2 - x - 1 = 0$.

$\alpha + \beta = 1, \alpha\beta = -1$

Sum $= \frac{1}{-1}$ and Product $= \frac{1}{-1}$

$x^2 - (-1)x + (-1) = x^2 + x - 1 = 0$.


---

## Q18 · Matrices · OK · PDF page 10

Let $A = \begin{bmatrix} \alpha & -1 \\ 6 & \beta \end{bmatrix}$, $\alpha \gt 0$, such that $\det(A) = 0$ and $\alpha + \beta = 1$. If I denotes 2 × 2 identity matrix, then the matrix $(I + A)^8$ is :

- **(A)** $\begin{bmatrix} 257 & -64 \\ 514 & -127 \end{bmatrix}$
- **(B)** $\begin{bmatrix} 766 & -255 \\ 1530 & -509 \end{bmatrix}$ ✅
- **(C)** $\begin{bmatrix} 4 & -1 \\ 6 & -1 \end{bmatrix}$
- **(D)** $\begin{bmatrix} 1025 & -511 \\ 2024 & -1024 \end{bmatrix}$

**Answer:** B

**Solution:**

$|A| = \alpha\beta + 6 = 0$

$\alpha\beta = -6, \alpha + \beta = 1$

$\therefore$ equation $x^2 - x - 6 = 0$

$(x - 3)(x + 2) = 0$

$\therefore \alpha = 3, \beta = -2$

$\therefore A = \begin{bmatrix} 3 & -1 \\ 6 & -2 \end{bmatrix} \quad \therefore A + I = \begin{bmatrix} 4 & -1 \\ 6 & -1 \end{bmatrix}$

$\therefore (A + I)^2 = \begin{bmatrix} 4 & -1 \\ 6 & -1 \end{bmatrix}\begin{bmatrix} 4 & -1 \\ 6 & -1 \end{bmatrix} = \begin{bmatrix} 10 & -3 \\ 18 & -5 \end{bmatrix}$

$\therefore (A + I)^4 = \begin{bmatrix} 10 & -3 \\ 18 & -5 \end{bmatrix}\begin{bmatrix} 10 & -3 \\ 18 & -5 \end{bmatrix} = \begin{bmatrix} 46 & -15 \\ 90 & -29 \end{bmatrix}$

$\therefore (A + I)^8 = \begin{bmatrix} 46 & -15 \\ 90 & -29 \end{bmatrix}\begin{bmatrix} 46 & -15 \\ 90 & -29 \end{bmatrix} = \begin{bmatrix} 766 & -255 \\ 1530 & -509 \end{bmatrix}$


---

## Q19 · Conic Sections · OK · PDF page 11

Let the focal chord PQ of the parabola $y^2 = 4x$ make an angle of 60° with the positive x-axis, where P lies in the first quadrant. If the circle, whose one diameter is PS, S being the focus of the parabola, touches the y-axis at the point $(0, \alpha)$, then $5\alpha^2$ is equal to:

- **(A)** 25
- **(B)** 30
- **(C)** 15 ✅
- **(D)** 20

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-04-02-s1-mat-q19/1.png" alt="parabola with focal chord PQ through S(1, 0) at 60°, circle on PS as diameter touching the y-axis at R(0, α)">

Let $P(t^2, 2t)$

$m_{SP} = \frac{2t - 0}{t^2 - 1} = \tan 60^\circ$

$\Rightarrow \sqrt{3}t^2 - 2t - \sqrt{3} = 0$

$\Rightarrow (\sqrt{3}t + 1)(t - \sqrt{3}) = 0$

$\Rightarrow t = \sqrt{3}$

$\therefore$ Point P is $(3, 2\sqrt{3})$

$\therefore$ tangent at P is $2\sqrt{3}y = 2(x + 3)$

Put x = 0 to get R

$\therefore \alpha = \sqrt{3}$

$\therefore \alpha^2 = 3$

$\therefore 5\alpha^2 = 15$


---

## Q20 · Trigonometric Functions · OK · PDF page 11

If $\theta \in [-2\pi, 2\pi]$, then the number of solutions of $2\sqrt{2}\cos^2\theta + (2 - \sqrt{6})\cos\theta - \sqrt{3} = 0$, is equal to:

- **(A)** 8 ✅
- **(B)** 12
- **(C)** 10
- **(D)** 6

**Answer:** A

**Solution:**

$2\sqrt{2}\cos^2\theta + 2\cos\theta - \sqrt{6}\cos\theta - \sqrt{3} = 0$

$2\cos\theta(\sqrt{2}\cos\theta + 1) - \sqrt{3}(\sqrt{2}\cos\theta + 1) = 0$

$(\sqrt{2}\cos\theta + 1)(2\cos\theta - \sqrt{3}) = 0$

$\cos\theta = -\frac{1}{\sqrt{2}}$ or $\cos\theta = \frac{\sqrt{3}}{2}$

<img src="images/jeemain-2025-04-02-s1-mat-q20/1.png" alt="graph of y = cos θ on [−2π, 2π] cut by the lines y = √3/2 and y = −1/√2 at 8 points">

$\therefore$ Total 8 solutions.


---

## Q21 · Integrals · OK · PDF page 12

Let [.] denote the greatest integer function. If $\int_0^{e^3}\left[\frac{1}{e^{x-1}}\right]dx = \alpha - \log_e 2$, then $\alpha^3$ is equal to\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

<img src="images/jeemain-2025-04-02-s1-mat-q21/1.png" alt="graph of y = e^(1−x) for x ≥ 0 with marks at 1 − ln2, 1 and e^3">

$\int_0^{e^3}\left[\frac{1}{e^{x-1}}\right]dx = \int_0^{1-\ln 2}(2)dx + \int_{1-\ln 2}^{1}(1)dx + \int_1^{e^3}(0)dx$

$= (2x)_0^{1-\ln 2} + (x)_{1-\ln 2}^{1} + 0$

$= 2 - 2\ln 2 + 1 - (1 - \ln 2)$

$= 2 - \ln 2 = \alpha - \ln 2$

So, $\alpha = 2$

$\therefore \alpha^3 = 8$


---

## Q22 · Probability · NEEDS_REVIEW · PDF page 12

Three distinct numbers are selected randomly from the set {1, 2, 3, …, 40}. If the probability, that the selected numbers are in an increasing G.P., is $\frac{m}{n}$, $\gcd(m, n) = 1$, then m + n is equal to\_\_\_\_\_\_\_.


**Answer:** 4949 (± 0)

> ⚠️ Own working gives 2477: increasing G.P. triples (kp², kpq, kq²) with kq² ≤ 40 number 10 + 4 + 4 + 2 + 2 + 4 + 2 = 28; 28/C(40,3) = 28/9880 = 7/2470, so m + n = 2477, not NTA's 4949.

**Solution:**

A = {1, 2, 3, 4, …, 40}

a, b, c in G.P. $\therefore b^2 = ac \quad \therefore c = \frac{b^2}{a}$

$b^2$ = 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400, 441, 484, 529, 576, 625, 676, 729, 784, 841, 900

a = 1 then c = 4, 9, 16, 25, 36

a = 2 then c = 8, 18, 32

a = 3 then c = 12, 27

a = 4 then c = 9, 16, 25, 36

a = 5 then c = 20

a = 6 then c = 24

a = 7 then c = 28

a = 8 then c = 18, 32

a = 9 then c = 16, 25, 36

a = 10 then c = 40

a = 12 then c = 27

a = 16 then c = 25, 36

a = 18 then c = 32

a = 25 then c = 36

$\therefore$ total n(A) = 28

$n(S) = {}^{40}C_3 = \frac{40 \times 39 \times 38}{3 \times 2 \times 1} = 9880$

$\therefore P(A) = \frac{n(A)}{n(S)} = \frac{28}{9880} = \frac{7}{2470}$

$\therefore m + n = 7 + 2470 = 2477$


---

## Q23 · Differential Equations · OK · PDF page 13

Let $f : \mathbb{R} \rightarrow \mathbb{R}$ be a thrice differentiable odd function satisfying $f'(x) \geq 0$, $f''(x) = f(x)$, $f(0) = 0$, $f'(0) = 3$. Then $9f(\log_e 3)$ is equal to\_\_\_\_\_\_\_\_\_\_.


**Answer:** 36 (± 0)

**Solution:**

$\frac{d^2y}{dx^2} = y$

$y = c_1e^x + c_2e^{-x}$

$y(0) = 0 \therefore c_1 + c_2 = 0$

$f'(0) = 3 \therefore 3 = c_1 - c_2$

$2c_1 = 3 \therefore c_1 = \frac{3}{2}, c_2 = -\frac{3}{2}$

$\therefore f(x) = \frac{3}{2}e^x - \frac{3}{2}e^{-x}$

$\therefore f(\ln 3) = \frac{3}{2}e^{\ln 3} - \frac{3}{2}e^{-\ln 3} = \frac{9}{2} - \frac{1}{2} = 4$

$\therefore 9f(\ln 3) = 36$


---

## Q24 · Conic Sections · OK · PDF page 13

The absolute difference between the squares of the radii of the two circles passing through the point (−9, 4) and touching the lines x + y = 3 and x − y = 3, is equal to\_\_\_\_\_\_\_\_.


**Answer:** 768 (± 0)

**Solution:**

<img src="images/jeemain-2025-04-02-s1-mat-q24/1.png" alt="circle through (−9, 4) with centre C(−α, 0) touching the lines x − y − 3 = 0 and x + y − 3 = 0">

Both circle touches lines x + y = 3 and x − y = 3

so centre lies on x-axis. Let centre be $(-\alpha, 0)$ and radius = r

$(x + \alpha)^2 + y^2 = r^2$

it passes through (−9, 4)

$(\alpha - 9)^2 + 16 = r^2$ ...(1)

also it touches x + y = 3

so $\left|\frac{-\alpha + 0 - 3}{\sqrt{2}}\right| = r$

$\alpha + 3 = \sqrt{2}r$

$\alpha = \sqrt{2}r - 3$

put in (1)

$(\sqrt{2}r - 3 - 9)^2 + 16 = r^2$

$r^2 - 24\sqrt{2}r + 160 = 0$ (roots $r_1, r_2$) $\Rightarrow r_1 + r_2 = 24\sqrt{2}$ and $r_1 \times r_2 = 160$

$\therefore |r_1^2 - r_2^2| = (r_1 + r_2)\sqrt{(r_1 + r_2)^2 - 4r_1r_2} = 24\sqrt{2}\sqrt{1152 - 640} = 24\sqrt{2} \cdot 16\sqrt{2} = 768$


---

## Q25 · Application of Integrals · OK · PDF page 13

If the area of the region $\left\lbrace (x, y) : |4 - x^2| \leq y \leq x^2, y \leq 4, x \geq 0 \right\rbrace$ is $\left(\frac{80\sqrt{2}}{\alpha} - \beta\right)$, $\alpha, \beta \in \mathbb{N}$, then $\alpha + \beta$ is equal to\_\_\_\_\_\_\_\_.


**Answer:** 22 (± 0)

**Solution:**

Solving $4 - x^2 = x^2$

$x = \pm\sqrt{2}$

Required region is as $x \geq 0$

$= \int_{\sqrt{2}}^{2}(x^2 - (4 - x^2))dx + \int_2^{2\sqrt{2}}(4 - (x^2 - 4))dx$

$= \int_{\sqrt{2}}^{2}(2x^2 - 4)dx + \int_2^{2\sqrt{2}}(8 - x^2)dx$

$= \left[\frac{2x^3}{3} - 4x\right]_{\sqrt{2}}^{2} + \left[8x - \frac{x^3}{3}\right]_2^{2\sqrt{2}}$

$= \left[\left(\frac{16}{3} - 8\right) - \left(\frac{4\sqrt{2}}{3} - 4\sqrt{2}\right)\right] + \left[\left(16\sqrt{2} - \frac{16\sqrt{2}}{3}\right) - \left(16 - \frac{8}{3}\right)\right]$

$= \left[-\frac{8}{3} + \frac{8}{3}\sqrt{2}\right] + \left[\frac{32\sqrt{2}}{3} - \frac{40}{3}\right]$

$= \frac{1}{3}\left[8\sqrt{2} - 8 + 32\sqrt{2} - 40\right]$

$= \frac{1}{3}\left[40\sqrt{2} - 48\right] = \frac{40\sqrt{2}}{3} - 16 = \frac{80\sqrt{2}}{6} - 16 \Rightarrow \alpha = 6, \beta = 16 \Rightarrow \alpha + \beta = 22$

<img src="images/jeemain-2025-04-02-s1-mat-q25/1.png" alt="curves y = x², y = |4 − x²| and line y = 4 with the region between x = √2 and 2√2 shaded">
