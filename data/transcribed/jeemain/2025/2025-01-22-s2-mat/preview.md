# 22 Jan 2025 Shift 2 · Maths

25 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-01-22-s2/resonance_Mathematics-v1.pdf`


---

## Q1 · Determinants · OK · PDF page 2

If the system of linear equations:

$x + y + 2z = 6,$

$2x + 3y + az = a + 1,$

$-x - 3y + bz = 2b,$

where $a, b \in \mathbb{R}$, has infinitely many solutions, then $7a + 3b$ is equal to:

- **(A)** 16 ✅
- **(B)** 12
- **(C)** 22
- **(D)** 9

**Answer:** A

**Solution:**

For infinite solution, $\alpha P_1 + \beta P_2 = P_3$

$\alpha(x + y + 2z - 6) + \beta(2x + 3y + az - a - 1) = -x - 3y + bz - 2b$

$(\alpha + 2\beta)x + (\alpha + 3\beta)y + (2\alpha + a\beta)z - 6\alpha - (a + 1)\beta = -x - 3y + bz - 2b$

Comparing coefficient of x, y, z and constant

$\alpha + 2\beta = -1$ ...(i), $\alpha + 3\beta = -3$ ...(ii) $\Rightarrow \beta = -2$ then $\alpha = 3$

$2\alpha + a\beta = b$ ...(iii)

$-6\alpha - (a + 1)\beta = -2b$ ...(iv)

Put $\alpha, \beta$ in equation (iii) and (iv)

$2(3) - 2a = b \Rightarrow 6 = b + 2a$ ...(v)

$-6(3) - (a + 1)(-2) = -2b \Rightarrow -18 + 2a + 2 = -2b \Rightarrow 2a + 2b = 16 \Rightarrow a + b = 8$ ...(vi)

By solving (v) and (vi): $a = -2$ and $b = 10$

Then $7(-2) + 3(10) = 16$.


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

Let the curve $z(1 + i) + \bar{z}(1 - i) = 4$, $z \in \mathbb{C}$, divide the region $|z - 3| \le 1$ into two parts of areas $\alpha$ and $\beta$. Then $|\alpha - \beta|$ equals:

- **(A)** $1 + \frac{\pi}{6}$
- **(B)** $1 + \frac{\pi}{3}$
- **(C)** $1 + \frac{\pi}{4}$
- **(D)** $1 + \frac{\pi}{2}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-01-22-s2-mat-q2/1.png" alt="circle centred at O(3, 0) of radius 1 cut by the line through A(2, 0) and B(3, 1)">

Line $z(1 + i) + \bar{z}(1 - i) = 4$

$(x + iy)(1 + i) + (x - iy)(1 - i) = 4$

$x - y = 2$ ....(i)

circle: $(x - 3)^2 + y^2 \le 1$ ....(ii)

point of intersection $x = 2, 3$

$\alpha =$ area of sector AB $-$ area of $\Delta AOB = \frac{1}{2} \cdot 1^2 \cdot \frac{\pi}{2} - \frac{1}{2} \cdot 1 \cdot 1 = \frac{\pi}{4} - \frac{1}{2}$

$\beta = \pi(1)^2 - \left(\frac{\pi}{4} - \frac{1}{2}\right) = \frac{3\pi}{4} + \frac{1}{2}$

$|\alpha - \beta| = \left|\frac{\pi}{2} + 1\right| = \frac{\pi}{2} + 1$


---

## Q3 · Trigonometric Functions · OK · PDF page 3

The sum of all values of $\theta \in [0, 2\pi]$ satisfying $2\sin^2\theta = \cos 2\theta$ and $2\cos^2\theta = 3\sin\theta$ is:

- **(A)** $\frac{5\pi}{6}$
- **(B)** $\pi$ ✅
- **(C)** $\frac{\pi}{2}$
- **(D)** $4\pi$

**Answer:** B

**Solution:**

$2\sin^2\theta = \cos 2\theta$ ...(i) $\Rightarrow 2\sin^2\theta = 1 - 2\sin^2\theta \Rightarrow 4\sin^2\theta = 1 \Rightarrow \sin\theta = \pm\frac{1}{2}$

and $2\cos^2\theta = 3\sin\theta$ ...(ii) $\Rightarrow 2(1 - \sin^2\theta) = 3\sin\theta \Rightarrow 2\sin^2\theta + 3\sin\theta - 2 = 0$

$\sin\theta = \frac{1}{2} \Rightarrow \theta \in \left\{\frac{\pi}{6}, \frac{5\pi}{6}\right\}$; $\sin\theta = -2 \Rightarrow$ Not possible

From above, $\theta = \frac{\pi}{6}, \frac{5\pi}{6}$


---

## Q4 · Relations and Functions · OK · PDF page 3

Let $A = \{1, 2, 3, 4\}$ and $B = \{1, 4, 9, 16\}$. Then the number of many-one functions $f : A \rightarrow B$ such that $1 \in f(A)$ is equal to:

- **(A)** 151 ✅
- **(B)** 139
- **(C)** 163
- **(D)** 127

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-01-22-s2-mat-q4/1.png" alt="arrow diagram of f from A = {1, 2, 3, 4} to B = {1, 4, 9, 16}">

Total number of functions from $A \rightarrow B = 4 \cdot 4 \cdot 4 \cdot 4 = (4)^4 = 256$

Total number of one-one function $A \rightarrow B = 4!$

Therefore total number of many one function $A \rightarrow B$ will be $(4)^4 - 4! = 232$

Many one in which $1 \notin f(A) = 3 \cdot 3 \cdot 3 \cdot 3 = 81$

$\therefore$ required many one $= 232 - 81 = 151$.


---

## Q5 · Binomial Theorem · OK · PDF page 4

Let $\alpha, \beta, \gamma$ and $\delta$ be the coefficients of $x^7, x^5, x^3$ and $x$ respectively in the expansion of $\left(x + \sqrt{x^3 - 1}\right)^5 + \left(x - \sqrt{x^3 - 1}\right)^5$, $x > 1$. If u and v satisfy the equations

$\alpha u + \beta v = 18,$

$\gamma u + \delta v = 20,$

then u + v equals:

- **(A)** 4
- **(B)** 8
- **(C)** 5 ✅
- **(D)** 3

**Answer:** C

**Solution:**

$\left(x + \sqrt{x^3 - 1}\right)^5 + \left(x - \sqrt{x^3 - 1}\right)^5$

$= \left\lbrace x^5 + {}^5C_1x^4\sqrt{x^3 - 1} + {}^5C_2x^3(x^3 - 1) + {}^5C_3x^2\left(\sqrt{x^3 - 1}\right)^3 + {}^5C_4x\left(\sqrt{x^3 - 1}\right)^4 + {}^5C_5\left(\sqrt{x^3 - 1}\right)^5\right\rbrace$

$+ \left\lbrace x^5 - {}^5C_1x^4\sqrt{x^3 - 1} + {}^5C_2x^3(x^3 - 1) - {}^5C_3x^2\left(\sqrt{x^3 - 1}\right)^3 + {}^5C_4x\left(\sqrt{x^3 - 1}\right)^4 - {}^5C_5\left(\sqrt{x^3 - 1}\right)^5\right\rbrace$

$= 2\left(x^5 + 10x^3(x^3 - 1) + 5x(x^3 - 1)^2\right)$

$= 2(x^5 + 10x^6 - 10x^3 + 5x^7 - 10x^4 + 5x)$

$= 10x^7 + 20x^6 + 2x^5 - 20x^4 - 20x^3 + 10x$

Now, $\alpha = 10, \beta = 2, \gamma = -20, \delta = 10$

$\alpha u + \beta v = 18 \Rightarrow 10u + 2v = 18 \Rightarrow 5u + v = 9$ ...(1)

and $\gamma u + \delta v = 20 \Rightarrow -20u + 10v = 20 \Rightarrow -2u + v = 2$ ...(2)

Equation (1) $-$ (2) $\Rightarrow 7u = 7 \Rightarrow u = 1, v = 4$

$\therefore u + v = 5$.


---

## Q6 · Sequences and Series · OK · PDF page 5

Suppose that the number of terms in an A.P. is 2k, $k \in \mathbb{N}$. If the sum of all odd terms of the A.P. is 40, the sum of all even terms is 55 and the last term of the A.P. exceeds the first term by 27, then k is equal to:

- **(A)** 6
- **(B)** 4
- **(C)** 8
- **(D)** 5 ✅

**Answer:** D

**Solution:**

$a_2 + a_4 + \ldots + a_{2k} = 55$ ...(1)

$a_1 + a_3 + a_5 + \ldots + a_{2k-1} = 40$ ...(2)

equation (1) $-$ (2): $d + d + \ldots + d = 15 \Rightarrow kd = 15$

and $t_{2k} = 27 + a \Rightarrow a + (2k - 1)d = 27 + a \Rightarrow 2kd - d = 27$

$30 - d = 27 \Rightarrow d = 3$ and $k = 5$


---

## Q7 · Conic Sections · OK · PDF page 5

Let $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $a > b$ and $H : \frac{x^2}{A^2} - \frac{y^2}{B^2} = 1$. Let the distance between the foci of E and the foci of H be $2\sqrt{3}$. If $a - A = 2$, and the ratio of eccentricities of E and H is $\frac{1}{3}$, then the sum of the lengths of their latus rectums is equal to:

- **(A)** 10
- **(B)** 8 ✅
- **(C)** 9
- **(D)** 7

**Answer:** B

**Solution:**

$E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, foci $(ae, 0), (-ae, 0) \rightarrow 2ae = 2\sqrt{3}$, so $ae = \sqrt{3}$ ...(1)

$H : \frac{x^2}{A^2} - \frac{y^2}{B^2} = 1$, foci $(AE, 0), (-AE, 0) \rightarrow 2AE = 2\sqrt{3}$, so $AE = \sqrt{3}$ ...(2)

also $a - A = 2$ ...(3), $\frac{e}{E} = \frac{1}{3} \Rightarrow 3e = E$ ...(4)

$\Rightarrow 3 \times \frac{\sqrt{3}}{a} = \frac{\sqrt{3}}{A} \Rightarrow 3A = a$ ...(5)

(3) and (5): $3A - A = 2 \Rightarrow A = 1, a = 3$

eq. (1): $a^2 - b^2 = 3 \Rightarrow b^2 = 6$

eq. (2): $A^2 + B^2 = 3 \Rightarrow B^2 = 2$

Now sum of length of L.R. $= \frac{2b^2}{a} + \frac{2B^2}{A} = \frac{12}{3} + \frac{4}{1} = 8$


---

## Q8 · Application of Derivatives · OK · PDF page 6

Let $f(x) = \int_0^{x^2} \frac{t^2 - 8t + 15}{e^t}\,dt$, $x \in \mathbb{R}$. Then the numbers of local maximum and local minimum points of f, respectively, are:

- **(A)** 2 and 2
- **(B)** 2 and 3 ✅
- **(C)** 1 and 3
- **(D)** 3 and 2

**Answer:** B

**Solution:**

$f'(x) = \frac{x^4 - 8x^2 + 15}{e^{x^2}}(2x) - 0$

$f'(x) = \frac{2x(x^2 - 5)(x^2 - 3)}{e^{x^2}}$

$f'(x) = \frac{2x(x - \sqrt{3})(x - \sqrt{5})(x + \sqrt{3})(x + \sqrt{5})}{e^{x^2}}$

<img src="images/jeemain-2025-01-22-s2-mat-q8/1.png" alt="sign scheme of f'(x) with minima at −√5, 0, √5 and maxima at −√3, √3">

Number of points of minima = 3.

Number of points of maxima = 2.


---

## Q9 · Permutations and Combinations · OK · PDF page 7

In a group of 3 girls and 4 boys, there are two boys $B_1$ and $B_2$. The number of ways, in which these girls and boys can stand in a queue such that all the girls stand together, all the boys stand together, but $B_1$ and $B_2$ are not adjacent to each other, is:

- **(A)** 96
- **(B)** 144 ✅
- **(C)** 72
- **(D)** 120

**Answer:** B

**Solution:**

$(G_1G_2G_3)$ $(\_B_3\_B_4\_)$

$2!\left(3!\right)\left({}^3C_2 \cdot 2! \cdot 2!\right) = 144$


---

## Q10 · Probability · OK · PDF page 7

If A and B are two events such that $P(A \cap B) = 0.1$, and $P(A|B)$ and $P(B|A)$ are the roots of the equation $12x^2 - 7x + 1 = 0$, then the value of $\frac{P(\bar{A} \cup \bar{B})}{P(\bar{A} \cap \bar{B})}$ is:

- **(A)** $\frac{5}{3}$
- **(B)** $\frac{7}{4}$
- **(C)** $\frac{4}{3}$
- **(D)** $\frac{9}{4}$ ✅

**Answer:** D

**Solution:**

$P\left(\frac{A}{B}\right) \cdot P\left(\frac{B}{A}\right) = \frac{1}{12}$ ...(i)

$\Rightarrow \frac{P(A \cap B)}{P(B)} \cdot \frac{P(A \cap B)}{P(A)} = \frac{1}{12} \Rightarrow P(A) \cdot P(B) = \frac{12}{100}$ ...(ii)

$P\left(\frac{A}{B}\right) + P\left(\frac{B}{A}\right) = \frac{7}{12}$ ...(iii)

Now, $\frac{P(A \cap B)}{P(B)} + \frac{P(A \cap B)}{P(A)} = \frac{7}{12}$

$P(A \cap B)\left(\frac{1}{P(B)} + \frac{1}{P(A)}\right) = \frac{7}{12}$ (from ii) $\Rightarrow P(A) + P(B) = \frac{7}{10}$

Now, $P(A \cup B) = P(A) + P(B) - P(A \cap B) = \frac{7}{10} - \frac{1}{10} = \frac{6}{10}$

Now, $\frac{P(\bar{A} \cup \bar{B})}{P(\bar{A} \cap \bar{B})} = \frac{P(\overline{A \cap B})}{P(\overline{A \cup B})} = \frac{1 - P(A \cap B)}{1 - P(A \cup B)} = \frac{1 - \frac{1}{10}}{1 - \frac{6}{10}} = \frac{9}{4}$


---

## Q11 · Limits and Derivatives · OK · PDF page 8

If $\lim_{x \to \infty} \left(\left(\frac{e}{1 - e}\right)\left(\frac{1}{e} - \frac{x}{1 + x}\right)\right)^x = \alpha$, then the value of $\frac{\log_e \alpha}{1 + \log_e \alpha}$ equals:

- **(A)** $e^2$
- **(B)** $e^{-2}$
- **(C)** $e^{-1}$
- **(D)** $e$ ✅

**Answer:** D

**Solution:**

$\alpha = \lim_{x \to \infty} \left(\left(\frac{e}{1 - e}\right)\left(\frac{1}{e} - \frac{x}{1 + x}\right)\right)^x$ $(1^\infty$ form$)$

$\alpha = e^{\lim_{x \to \infty} \left(\left(\frac{e}{1 - e}\right)\left(\frac{1}{e} - \frac{x}{1 + x}\right) - 1\right)x}$

$\ln \alpha = \lim_{x \to \infty} \left(\frac{1}{1 - e} - \frac{xe}{(1 - e)(1 + x)} - 1\right)x$

$= \lim_{x \to \infty} \left(\frac{1 + x - xe - 1 - x + e + xe}{(1 - e)(1 + x)}\right)x = \lim_{x \to \infty} \frac{e}{(1 - e)\left(\frac{1}{x} + 1\right)} = \frac{e}{1 - e}$

Now, $\frac{\log_e \alpha}{1 + \log_e \alpha} = \frac{\frac{e}{1 - e}}{1 + \frac{e}{1 - e}} = e$


---

## Q12 · Three Dimensional Geometry · OK · PDF page 8

Let a line pass through two distinct points $P(-2, -1, 3)$ and Q, and be parallel to the vector $3\hat{i} + 2\hat{j} + 2\hat{k}$. If the distance of the point Q from the point $R(1, 3, 3)$ is 5, then the square of the area of $\Delta PQR$ is equal to:

- **(A)** 144
- **(B)** 136 ✅
- **(C)** 148
- **(D)** 140

**Answer:** B

**Solution:**

Equation of PQ: $\frac{x + 2}{3} = \frac{y + 1}{2} = \frac{z - 3}{2}$

$Q(3\lambda - 2, 2\lambda - 1, 2\lambda + 3)$

$\because RQ = 5 \Rightarrow (3\lambda - 2 - 1)^2 + (2\lambda - 1 - 3)^2 + (2\lambda + 3 - 3)^2 = 25$

$9\lambda^2 - 18\lambda + 9 + 4\lambda^2 - 16\lambda + 16 + 4\lambda^2 = 25$

$17\lambda^2 - 34\lambda = 0$, $\lambda = 0, 2$ $(\lambda \ne 0)$

$Q(4, 3, 7)$


$$
\Delta PQR = \frac{1}{2}\left|\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 6 & 4 & 4 \\ 3 & 4 & 0 \end{vmatrix}\right| \Rightarrow \left|-8\hat{i} + 6\hat{j} + 6\hat{k}\right|
$$


$\Delta = \sqrt{136}$

$\Delta^2 = 136$


---

## Q13 · Vector Algebra · OK · PDF page 9

Let $\vec{a}$ and $\vec{b}$ be two unit vectors such that the angle between them is $\frac{\pi}{3}$. If $\lambda\vec{a} + 2\vec{b}$ and $3\vec{a} - \lambda\vec{b}$ are perpendicular to each other, then the number of values of $\lambda$ in $[-1, 3]$ is:

- **(A)** 2
- **(B)** 3
- **(C)** 0 ✅
- **(D)** 1

**Answer:** C

**Solution:**

given $|\vec{a}| = 1$, $|\vec{b}| = 1$, angle between $\vec{a}$ and $\vec{b}$ $= \frac{\pi}{3}$

$\cos\theta = \frac{\vec{a} \cdot \vec{b}}{|\vec{a}||\vec{b}|} \Rightarrow \frac{1}{2} = \vec{a} \cdot \vec{b}$

$(\lambda\vec{a} + 2\vec{b}) \cdot (3\vec{a} - \lambda\vec{b}) = 0$

on solving, $\lambda^2 - 2\lambda - 6 = 0$

$\lambda = 1 \pm \sqrt{7}$

Number of values of $\lambda$ in $[-1, 3]$ is equal to zero.


---

## Q14 · Integrals · OK · PDF page 9

If $\int e^x\left(\frac{x\sin^{-1}x}{\sqrt{1 - x^2}} + \frac{\sin^{-1}x}{(1 - x^2)^{3/2}} + \frac{x}{1 - x^2}\right)dx = g(x) + C$, where C is the constant of integration, then $g\left(\frac{1}{2}\right)$ equals:

- **(A)** $\frac{\pi}{4}\sqrt{\frac{e}{3}}$
- **(B)** $\frac{\pi}{6}\sqrt{\frac{e}{2}}$
- **(C)** $\frac{\pi}{6}\sqrt{\frac{e}{3}}$ ✅
- **(D)** $\frac{\pi}{4}\sqrt{\frac{e}{2}}$

**Answer:** C

**Solution:**

Let: $f(x) = \frac{x}{\sqrt{1 - x^2}}\sin^{-1}x$

$f'(x) = \sin^{-1}x\left(\frac{\sqrt{1 - x^2} - \frac{x(-2x)}{2\sqrt{1 - x^2}}}{1 - x^2}\right) + \frac{x}{\sqrt{1 - x^2}} \times \frac{1}{\sqrt{1 - x^2}}$

$f'(x) = \sin^{-1}x\left(\frac{1 - x^2 + x^2}{(1 - x^2)^{3/2}}\right) + \frac{x}{1 - x^2} \Rightarrow f'(x) = \sin^{-1}x\left(\frac{1}{(1 - x^2)^{3/2}}\right) + \frac{x}{1 - x^2}$

$\therefore$ given integration is $\int e^x(f(x) + f'(x))\,dx = f(x)e^x + C$

Hence, $g(x) = e^x \cdot \frac{x\sin^{-1}x}{\sqrt{1 - x^2}}$

$g\left(\frac{1}{2}\right) = \frac{\sqrt{e} \times \frac{1}{2} \times \frac{\pi}{6}}{\frac{\sqrt{3}}{2}} = \frac{\pi}{6}\sqrt{\frac{e}{3}}$


---

## Q15 · Determinants · OK · PDF page 10

For a $3 \times 3$ matrix M, let trace (M) denote the sum of all the diagonal elements of M. Let A be a $3 \times 3$ matrix such that $|A| = \frac{1}{2}$ and trace (A) = 3. If $B = \text{adj}(\text{adj}(2A))$, then the value of $|B| + \text{trace}(B)$ equals:

- **(A)** 280 ✅
- **(B)** 132
- **(C)** 56
- **(D)** 174

**Answer:** A

**Solution:**

$\text{adj}(\text{adj}A) = |A|^{n-2} \cdot A$

$B = \text{adj}(\text{adj}\,2A) = |2A|^{(3-2)} \cdot 2A = (2^3|A|)(2A) = \left(2^3 \times \frac{1}{2}\right)(2A) = 8A$

$|B| = 8^3 \cdot |A| = 256$

$\text{tr}(B) = 8\,\text{tr}(A) = 8 \times 3 = 24$

$|B| + \text{tr}(B) = 280$


---

## Q16 · Complex Numbers and Quadratic Equations · OK · PDF page 10

Let $\alpha_\theta$ and $\beta_\theta$ be the distinct roots of $2x^2 + (\cos\theta)x - 1 = 0$, $\theta \in (0, 2\pi)$. If m and M are the minimum and the maximum values of $\alpha_\theta^4 + \beta_\theta^4$, then $16(M + m)$ equals:

- **(A)** 17
- **(B)** 27
- **(C)** 24
- **(D)** 25 ✅

**Answer:** D

**Solution:**

$2x^2 + (\cos\theta)x - 1 = 0$

$\alpha + \beta = \frac{-\cos\theta}{2}$, $\alpha\beta = -\frac{1}{2}$

$\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta = \frac{\cos^2\theta}{4} + 1$

$\alpha^4 + \beta^4 = (\alpha^2 + \beta^2)^2 - 2\alpha^2\beta^2 = \left(\frac{\cos^2\theta}{4} + 1\right)^2 - \frac{2}{4}$

$\alpha^4 + \beta^4 = \left(\frac{\cos^2\theta}{4} + 1\right)^2 - \frac{1}{2}$

Maximum when $\cos\theta = 1$: $M = \left(\frac{1}{4} + 1\right)^2 - \frac{1}{2} = \frac{17}{16}$

Minimum when $\cos\theta = 0$: $m = 1 - \frac{1}{2} = \frac{1}{2}$

$\therefore 16(M + m) = 16\left(\frac{17}{16} + \frac{1}{2}\right) = 25$.


---

## Q17 · Conic Sections · OK · PDF page 11

Let $P(4, 4\sqrt{3})$ be a point on the parabola $y^2 = 4ax$ and PQ be a focal chord of the parabola. If M and N are the foot of the perpendiculars drawn from P and Q respectively on the directrix of the parabola, then the area of quadrilateral PQMN is equal to:

- **(A)** $\frac{263\sqrt{3}}{8}$
- **(B)** $\frac{34\sqrt{3}}{3}$
- **(C)** $17\sqrt{3}$
- **(D)** $\frac{343\sqrt{3}}{8}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-01-22-s2-mat-q17/1.png" alt="parabola with focus S(3, 0), directrix x + 3 = 0, focal chord PQ with P(4, 4√3) and feet M(−3, 4√3), N(−3, −3√3)">

$y^2 = 4ax \rightarrow 48 = 4a \cdot 4 \Rightarrow a = 3$

$P(3t^2, 6t) = (4, 4\sqrt{3}) \Rightarrow t = \frac{2}{\sqrt{3}}$

$Q\left(\frac{3}{t^2}, -\frac{6}{t}\right) = \left(\frac{9}{4}, -3\sqrt{3}\right)$

$PQ = 3\left(t + \frac{1}{t}\right)^2 = \frac{49}{4}$

Area of quadrilateral PQMN = area of trapezium PQMN

$= \frac{1}{2}(PM + NQ)MN = \frac{1}{2}(PS + QS) \cdot 7\sqrt{3} = \frac{7\sqrt{3}}{2} \cdot PQ = \frac{7\sqrt{3}}{2} \cdot \frac{49}{4} = \frac{343\sqrt{3}}{8}$


---

## Q18 · Differential Equations · NEEDS_REVIEW · PDF page 11

If $x = f(y)$ is the solution of the differential equation $(1 + y^2) + \left(x - 2e^{\tan^{-1}y}\right)\frac{dy}{dx} = 0$, $y \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ with $f(0) = 1$, then $f\left(\frac{1}{\sqrt{3}}\right)$ is equal to:

- **(A)** $e^{\pi/6}$ ✅
- **(B)** $e^{\pi/6}$
- **(C)** $e^{\pi/12}$
- **(D)** $e^{\pi/4}$

**Answer:** A

> ⚠️ Options 1 and 2 are printed identically as e^(π/6) in the source; one of them is probably misprinted (e.g. e^(−π/6)). The working gives e^(π/6), option 1 in the key.

**Solution:**

$\frac{dx}{dy} + \frac{x}{1 + y^2} = \frac{2e^{\tan^{-1}y}}{1 + y^2}$

I.F. $= e^{\int \frac{1}{1 + y^2}dy} = e^{\tan^{-1}y}$

$x \cdot \left(e^{\tan^{-1}y}\right) = \int \frac{2e^{\tan^{-1}y}}{1 + y^2} \cdot e^{\tan^{-1}y}\,dy$

$x \cdot e^{\tan^{-1}y} = \int 2t\,dt$ $\left(\text{Let } e^{\tan^{-1}y} = t\right)$

$x \cdot e^{\tan^{-1}y} = 2 \cdot \frac{\left(e^{\tan^{-1}y}\right)^2}{2} + C$

$x = e^{\tan^{-1}y} + \frac{C}{e^{\tan^{-1}y}}$

at $y = 0, x = 1 \rightarrow 1 = 1 + C \Rightarrow C = 0$

$x = e^{\tan^{-1}y} = f(y)$

$f\left(\frac{1}{\sqrt{3}}\right) = e^{\tan^{-1}(1/\sqrt{3})} = e^{\pi/6}$


---

## Q19 · Three Dimensional Geometry · OK · PDF page 12

The perpendicular distance, of the line $\frac{x - 1}{2} = \frac{y + 2}{-1} = \frac{z + 3}{2}$ from the point $P(2, -10, 1)$, is:

- **(A)** $4\sqrt{3}$
- **(B)** 6
- **(C)** $5\sqrt{2}$
- **(D)** $3\sqrt{5}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-01-22-s2-mat-q19/1.png" alt="perpendicular from P(2, −10, 1) to the line with direction 2i − j + 2k, foot M(2λ + 1, −λ − 2, 2λ − 3)">

$\overrightarrow{PM} \cdot \vec{B} = 0$

$2(2\lambda - 1) - 1(-\lambda + 8) + 2(2\lambda - 4) = 0$

$\lambda = 2$

$M(5, -4, 1)$

$PM = \sqrt{(5 - 2)^2 + (-4 + 10)^2 + (1 - 1)^2}$

$PM = 3\sqrt{5}$.


---

## Q20 · Application of Integrals · OK · PDF page 13

The area of the region enclosed by the curves $y = x^2 - 4x + 4$ and $y^2 = 16 - 8x$ is:

- **(A)** 5
- **(B)** $\frac{4}{3}$
- **(C)** $\frac{8}{3}$ ✅
- **(D)** 8

**Answer:** C

**Solution:**

Point of Intersection

$y^2 = 16 - 8x \Rightarrow \left((x - 2)^2\right)^2 = 16 - 8x$

$(x - 2)^4 = -8(x - 2)$

$x = 2$; $x - 2 = -2 \Rightarrow x = 0$

<img src="images/jeemain-2025-01-22-s2-mat-q20/1.png" alt="region between y = (x − 2)² and the upper half of y² = 16 − 8x from x = 0 to x = 2">


$$
\text{Area} = \int_0^2 \left(\sqrt{16 - 8x} - (x - 2)^2\right)dx = \left(\frac{(16 - 8x)^{3/2}}{\frac{3}{2}(-8)} - \frac{(x - 2)^3}{3}\right)_0^2 = (0 - 0) - \left(\frac{16^{3/2}}{-12} + \frac{8}{3}\right) = \frac{16}{3} - \frac{8}{3} = \frac{8}{3}
$$



---

## Q21 · Relations and Functions · OK · PDF page 13

Let $A = \{1, 2, 3\}$. The number of relations on A, containing (1, 2) and (2, 3), which are reflexive and transitive but not symmetric, is \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

R is reflexive $\Rightarrow$ R have (1, 1), (2, 2), (3, 3)

R is transitive: $\because (1, 2), (2, 3) \in R \therefore (1, 3) \in R$

$\therefore R_1 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3)\}$

Clearly $R_1$ is reflexive and transitive but not symmetric

Similarly $R_2 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3), (3, 2)\}$

$R_3 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3), (2, 1)\}$

So three relations.


---

## Q22 · Straight Lines · OK · PDF page 14

Let $A(6, 8)$, $B(10\cos\alpha, -10\sin\alpha)$ and $C(-10\sin\alpha, 10\cos\alpha)$, be the vertices of a triangle. If $L(a, 9)$ and $G(h, k)$ be its orthocentre and centroid respectively, then $(5a - 3h + 6k + 100\sin 2\alpha)$ is equal to \_\_\_\_\_\_.


**Answer:** 145 (± 0)

> ⚠️ The source's ratio figure labels the orthocentre as O(a, 9); written out as text with the orthocentre named.

**Solution:**

<img src="images/jeemain-2025-01-22-s2-mat-q22/1.png" alt="triangle ABC inscribed in a circle centred at O(0, 0)">

$OA = OB = OC = 10$, so the circumcentre is $(0, 0)$.

We know that the centroid G divides the line from the orthocentre $(a, 9)$ to the circumcentre $(0, 0)$ in the ratio 2 : 1.

$G(h, k) = \left(\frac{0 + a}{3}, \frac{9 + 0}{3}\right) = \left(\frac{6 + 10\cos\alpha - 10\sin\alpha}{3}, \frac{8 - 10\sin\alpha + 10\cos\alpha}{3}\right)$

$3h = a$, $k = 3$, $10(\sin\alpha - \cos\alpha) = -1$, $a = 6 + 10(\cos\alpha - \sin\alpha) = 7$

Now, $5a - 3h + 6k + 100\sin 2\alpha = 4a + 6k + 100\sin 2\alpha = 28 + 18 + 99 = 145$.


---

## Q23 · Differential Equations · OK · PDF page 14

Let $y = f(x)$ be the solution of the differential equation $\frac{dy}{dx} + \frac{xy}{x^2 - 1} = \frac{x^6 + 4x}{\sqrt{1 - x^2}}$, $-1 \lt x \lt 1$ such that $f(0) = 0$. If $6\int_{-1/2}^{1/2} f(x)\,dx = 2\pi - \alpha$ then $\alpha^2$ is equal to \_\_\_\_\_\_.


**Answer:** 27 (± 0)

**Solution:**

I.F. $= e^{\int \frac{x}{x^2 - 1}dx} = e^{\int \frac{-x}{1 - x^2}dx} = e^{\frac{1}{2}\ln(1 - x^2)} = \sqrt{1 - x^2}$

$y\sqrt{1 - x^2} = \int \frac{x^6 + 4x}{\sqrt{1 - x^2}} \cdot \sqrt{1 - x^2}\,dx$

$y\sqrt{1 - x^2} = \frac{x^7}{7} + 2x^2 + C$ $(\because f(0) = 0 \therefore C = 0)$

$y = \frac{x^7}{7\sqrt{1 - x^2}} + \frac{2x^2}{\sqrt{1 - x^2}}$

Now, $6\int_{-1/2}^{1/2} f(x)\,dx = 6\int_{-1/2}^{1/2}\left(\frac{x^7}{7\sqrt{1 - x^2}} + \frac{2x^2}{\sqrt{1 - x^2}}\right)dx = 24\int_0^{1/2}\left(\frac{x^2}{\sqrt{1 - x^2}}\right)dx$

$6\int_{-1/2}^{1/2} f(x)\,dx = 24\int_0^{\pi/6}\left(\frac{\sin^2\theta}{\cos\theta}\right)\cos\theta\,d\theta$ (Put $x = \sin\theta$)

$= 24\int_0^{\pi/6}\frac{1 - \cos 2\theta}{2}d\theta = 12\left(\theta - \frac{\sin 2\theta}{2}\right)_0^{\pi/6}$

$= 12\left(\frac{\pi}{6} - \frac{\sqrt{3}}{4}\right) = 2\pi - 3\sqrt{3}$

$\therefore \alpha = 3\sqrt{3} \Rightarrow \alpha^2 = 27$


---

## Q24 · Straight Lines · OK · PDF page 15

Let the distance between two parallel lines be 5 units and a point P lie between the lines at a unit distance from one of them. An equilateral triangle PQR is formed such that Q lies on one of the parallel lines, while R lies on the other. Then $(QR)^2$ is equal to \_\_\_\_\_\_.


**Answer:** 28 (± 0)

**Solution:**

<img src="images/jeemain-2025-01-22-s2-mat-q24/1.png" alt="equilateral triangle PQR of side x with Q on L2 and R on L1; P is 4 from L2 and 1 from L1, with angles θ and 120° − θ to the perpendicular AB">

In $\Delta ABP$: $\cos\theta = \frac{1}{x}$

In $\Delta ACQ$: $\cos(120^\circ - \theta) = \frac{4}{x}$

$\left(-\frac{1}{2}\cos\theta + \frac{\sqrt{3}}{2}\sin\theta\right) = \frac{4}{x}$

$\left(-\frac{1}{2} \cdot \frac{1}{x} + \frac{\sqrt{3}}{2}\sqrt{1 - \frac{1}{x^2}}\right) = \frac{4}{x}$

$\Rightarrow x^2 = 28$


---

## Q25 · Binomial Theorem · OK · PDF page 16

If $\sum_{r=1}^{30} \frac{r^2\left({}^{30}C_r\right)^2}{{}^{30}C_{r-1}} = \alpha \times 2^{29}$, then $\alpha$ is equal to \_\_\_\_\_\_.


**Answer:** 465 (± 0)

**Solution:**

$\sum_{r=1}^{30} \frac{r^2\left({}^{30}C_r\right)^2}{{}^{30}C_{r-1}} = \sum_{r=1}^{30} r \cdot r\left(\frac{30}{r}\right)\frac{{}^{29}C_{r-1} \cdot {}^{30}C_r}{{}^{30}C_{r-1}}$

$= 30\sum_{r=1}^{30} {}^{29}C_{r-1} \cdot r \cdot \left(\frac{{}^{30}C_r}{{}^{30}C_{r-1}}\right)$

$= 30\sum_{r=1}^{30} {}^{29}C_{r-1} \cdot ((30 + 1) - r)$

$= 30\sum_{r=1}^{30} {}^{29}C_{r-1} \cdot (30 - (r - 1))$

$= (30)^2\sum_{r=1}^{30} {}^{29}C_{r-1} - (30)\sum_{r=1}^{30} (r - 1) \cdot {}^{29}C_{r-1}$

$= (30)^2 \cdot 2^{29} - 30(29) \cdot 2^{29-1}$

$= \left((30)^2 - 15 \cdot 29\right)2^{29} = (900 - 435)2^{29} = 465 \cdot 2^{29}$

$\therefore \alpha = 465$
