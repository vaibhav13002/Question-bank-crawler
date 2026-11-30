# 22 Jul 2021 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-07-22-s2/resonance_Mathematics.pdf`


---

## Q1 · Determinants · OK · PDF page 2

The values of $\lambda$ and $\mu$ such that the system of equations $x + y + z = 6,\ 3x + 5y + 5z = 26,\ x + 2y + \lambda z = \mu$ has no solution, are:

- **(A)** $\lambda = 3,\ \mu \ne 10$
- **(B)** $\lambda \ne 2,\ \mu = 10$
- **(C)** $\lambda = 2,\ \mu \ne 10$ ✅
- **(D)** $\lambda = 3,\ \mu = 5$

**Answer:** C

**Solution:**

For no solution $\Delta = 0$

$\begin{vmatrix} 1 & 1 & 1 \\ 3 & 5 & 5 \\ 1 & 2 & \lambda \end{vmatrix} = 0$

$\Rightarrow 1(5\lambda - 10) - 1(3\lambda - 5) + 1(6 - 5) = 0$

$\Rightarrow 2\lambda - 4 = 0$

$\Rightarrow \lambda = 2$

$\Delta_1 = \begin{vmatrix} 6 & 1 & 1 \\ 26 & 5 & 5 \\ \mu & 2 & 2 \end{vmatrix} = 0$

$\Delta_2 = \begin{vmatrix} 1 & 6 & 1 \\ 3 & 26 & 5 \\ 1 & \mu & 2 \end{vmatrix} = 1(52 - 5\mu) - 6(6 - 5) + 1(3\mu - 26)$

$= 52 - 5\mu - 6 + 3\mu - 26$

$\Delta_2 = 20 - 2\mu$

$\Delta_3 = \begin{vmatrix} 1 & 1 & 6 \\ 3 & 5 & 26 \\ 1 & 2 & \mu \end{vmatrix} = 1(5\mu - 52) - 1(3\mu - 26) + 6(6 - 5)$

$\Delta_3 = 2\mu - 20$

Case-I

$\lambda = 2,\ \mu = 10 \Rightarrow \Delta = 0,\ \Delta_1 = 0,\ \Delta_2 = 0,\ \Delta_3 = 0$

system of equations are

$x + y + z = 6$

$3x + 5y + 5z = 26$

$x + 2y + 2z = 10$ has infinite many solutions

Case-II

$\lambda = 2,\ \mu \ne 10 \Rightarrow \Delta = 0,\ \Delta_1 = 0,\ \Delta_2 \ne 0,\ \Delta_3 \ne 0$

system has no solution


---

## Q2 · Conic Sections · OK · PDF page 3

Let $E_1 : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1,\ a \gt b$. Let $E_2$ be another ellipse such that it touches the end points of major axis of $E_1$ and the foci of $E_2$ are the end points of minor axis of $E_1$. If $E_1$ and $E_2$ have same eccentricities, then its value is:

- **(A)** $\frac{-1 + \sqrt{6}}{2}$
- **(B)** $\frac{-1 + \sqrt{3}}{2}$
- **(C)** $\frac{-1 + \sqrt{5}}{2}$ ✅
- **(D)** $\frac{-1 + \sqrt{8}}{2}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-07-22-s2-mat-q2/1.png" alt="The ellipse E1 with semi-axes a and b, and the larger ellipse E2 passing through (a, 0) and (-a, 0) with its foci at (0, b) and (0, -b); E2 meets the y-axis at (0, k) and (0, -k)">

Eccentricity of $E_1$ is $e \Rightarrow e^2 = 1 - \frac{b^2}{a^2}$

Eccentricity of $E_2$ is $e \Rightarrow e^2 = 1 - \frac{a^2}{k^2}$

So, $e^2 = 1 - \frac{b^2}{a^2} = 1 - \frac{a^2}{k^2} \Rightarrow k = \frac{a^2}{b}$ .......(i)

Also $ke = b$ ........(ii)

From equation (i) and (ii) $e = \frac{b^2}{a^2}$

Since $e^2 = 1 - \frac{b^2}{a^2} \Rightarrow e^2 = 1 - e$

$\Rightarrow e^2 + e - 1 = 0$

$\Rightarrow e = \frac{\sqrt{5} - 1}{2}$


---

## Q3 · Sequences and Series · OK · PDF page 4

Let $S_n$ denote the sum of first n- terms of an arithmetic progression. If $S_{10} = 530,\ S_5 = 140$, then $S_{20} - S_6$ is equal to:

- **(A)** 1872
- **(B)** 1842
- **(C)** 1862 ✅
- **(D)** 1852

**Answer:** C

**Solution:**

$S_{10} = 530$

$\frac{10}{2}[2a + 9d] = 530$

$\Rightarrow 2a + 9d = 106$ ... (1)

$S_5 = 140$

$\Rightarrow \frac{5}{2}[2a + 4d] = 140$

$\Rightarrow 2a + 4d = 56$ ... (2)

$\Rightarrow 5d = 50$

$d = 10$

$a = 8$

Now,

$\Rightarrow S_{20} - S_6 =$

$\Rightarrow 10[2a + 19d] - 3[2a + 5d]$

$\Rightarrow 14a + 175d$

$14 \times 8 + (175)10 = 1862$


---

## Q4 · Continuity and Differentiability · OK · PDF page 4

Let $f : R \to R$ be defined as $f(x) = \begin{cases} \frac{x^3}{(1 - \cos 2x)^2}\log_e\left(\frac{1 + 2xe^{-2x}}{(1 - xe^{-x})^2}\right) & ;\ x \ne 0 \\ \alpha & ;\ x = 0 \end{cases}$. If f is continuous at $x = 0$, then $\alpha$ is equal to:

- **(A)** 2
- **(B)** 3
- **(C)** 1 ✅
- **(D)** 0

**Answer:** C

**Solution:**

$\lim_{x \to 0} \frac{x^3}{4\sin^4 x}\log_e\left(\frac{1 + 2xe^{-2x}}{(1 - xe^{-x})^2}\right)$

$\lim_{x \to 0} \frac{1}{4\left(\frac{\sin x}{x}\right)^4 x}\log_e\left(\frac{1 + 2xe^{-2x}}{(1 - xe^{-x})^2}\right)$

$\lim_{x \to 0} \frac{1}{4x}\log_e\left(\frac{1 + 2xe^{-2x}}{(1 - xe^{-x})^2}\right) \times \frac{x^4}{\sin^4 x}$

$\lim_{x \to 0} \frac{1}{4}\left[\frac{2e^{-2x}\log(1 + 2xe^{-2x})}{2xe^{-2x}} + \frac{2e^{-x}\log(1 - xe^{-x})}{-xe^{-x}}\right] \times \frac{x^4}{\sin^4 x}$

$\lim_{x \to 0} \frac{1}{4}\left[2e^{-2x} + 2e^{-x}\right] \times \frac{x^4}{\sin^4 x} = \frac{2 + 2}{4} = 1$

If f is continuous at $x = 0$ then

$f(0) = \lim_{x \to 0} f(x)$

$\alpha = 1$


---

## Q5 · Three Dimensional Geometry · OK · PDF page 5

If the shortest distance between the straight lines $3(x - 1) = 6(y - 2) = 2(z - 1)$ and $4(x - 2) = 2(y - \lambda) = (z - 3)$, $\lambda \in R$ is $\frac{1}{\sqrt{38}}$, then the integral value of $\lambda$ is equal to :

- **(A)** 2
- **(B)** 5
- **(C)** 3 ✅
- **(D)** -1

**Answer:** C

**Solution:**

Lines are $\frac{x - 1}{\frac{1}{3}} = \frac{y - 2}{\frac{1}{6}} = \frac{z - 1}{\frac{1}{2}}$ and $\frac{x - 2}{\frac{1}{4}} = \frac{y - \lambda}{\frac{1}{2}} = \frac{z - 3}{1}$

Shortest distance $= \frac{1}{\sqrt{38}}$

$\vec{a}_2 = 2\hat{i} + \lambda\hat{j} + 3\hat{k},\ \vec{a}_1 = \hat{i} + 2\hat{j} + \hat{k}$

$\vec{b}_1 = \frac{1}{3}\hat{i} + \frac{1}{6}\hat{j} + \frac{1}{2}\hat{k},\ \vec{b}_2 = \frac{1}{4}\hat{i} + \frac{1}{2}\hat{j} + \hat{k}$

$\vec{b}_1 \times \vec{b}_2 = -\frac{1}{12}\hat{i} - \frac{5}{24}\hat{j} + \frac{1}{8}\hat{k}$

$|\vec{b}_1 \times \vec{b}_2| = \frac{\sqrt{38}}{24}$

$\frac{1}{\sqrt{38}} = \left|\frac{(\vec{a}_2 - \vec{a}_1) \cdot (\vec{b}_1 \times \vec{b}_2)}{|\vec{b}_1 \times \vec{b}_2|}\right|$

$\Rightarrow \frac{1}{\sqrt{38}} = \frac{\left|(\hat{i} + (\lambda - 2)\hat{j} + 2\hat{k}) \cdot \left(-\frac{1}{12}\hat{i} - \frac{5}{24}\hat{j} + \frac{1}{8}\hat{k}\right)\right|}{\frac{\sqrt{38}}{24}}$

$\Rightarrow \frac{1}{24} = \left|-\frac{1}{12} + (\lambda - 2)\left(\frac{-5}{24}\right) + \frac{1}{4}\right|$

$\Rightarrow 1 = |14 - 5\lambda|$

$\Rightarrow \lambda = \frac{13}{5}$ (rejected)

$\Rightarrow \lambda = 3$


---

## Q6 · Application of Derivatives · OK · PDF page 6

Let $f : R \to R$ be defined as $f(x) = \begin{cases} -\frac{4}{3}x^3 + 2x^2 + 3x, & x \gt 0 \\ 3xe^x, & x \le 0 \end{cases}$. Then f is increasing function in the interval.

- **(A)** $\left(-\frac{1}{2}, 2\right)$
- **(B)** $(-3, -1)$
- **(C)** $(0, 2)$
- **(D)** $\left(-1, \frac{3}{2}\right)$ ✅

**Answer:** D

**Solution:**

$f'(x) = \begin{cases} -4x^2 + 4x + 3, & x \gt 0 \\ 3(x \cdot e^x + e^x), & x \le 0 \end{cases}$

<img src="images/jeemain-2021-07-22-s2-mat-q6/1.png" alt="Graph of f'(x): for x at most 0 the curve dips below the x-axis for x less than -1, crosses the axis at (-1, 0), rises to the origin; for x greater than 0 it starts from the open point (0, 3), rises to a maximum, and crosses the axis at (3/2, 0)">


---

## Q7 · Conic Sections · OK · PDF page 6

Let a line $L : 2x + y = k,\ k \gt 0$ be a tangent to the hyperbola $x^2 - y^2 = 3$. If L is also a tangent to the parabola $y^2 = \alpha x$, then $\alpha$ is equal to:

- **(A)** 24
- **(B)** -24 ✅
- **(C)** 12
- **(D)** -12

**Answer:** B

**Solution:**

Given slope of line $(m) = -2$

slope form of tangent to the curve $x^2 - y^2 = 3$ is $y = mx \pm \sqrt{a^2m^2 - b^2}$

$\Rightarrow y = -2x \pm 3$

On comparing, with the equation $2x + y = k,\ (k \gt 0) \Rightarrow k = 3$

Now, slope form of tangent to the parabola $y^2 = \alpha x$ is $y = mx + \frac{\alpha}{4m}$

But $m = -2$ so

$y = -2x + \frac{\alpha}{4(-2)}$

$\Rightarrow 3 = \frac{\alpha}{4 \times (-2)}$

$\alpha = -24$


---

## Q8 · Probability · OK · PDF page 7

Four dice are thrown simultaneously and the numbers shown on these dice are recorded in $2 \times 2$ matrices. The probability that such formed matrices have all different entries and are non-singular, is:

- **(A)** $\frac{22}{81}$
- **(B)** $\frac{23}{81}$
- **(C)** $\frac{45}{162}$
- **(D)** $\frac{43}{162}$ ✅

**Answer:** D

**Solution:**

Number of matrices having distinct elements $= {}^6C_4 \times 4!$

$\Rightarrow$ Number of non singular matrices having distinct elements $= {}^6C_4 \times 4!$ - Number of singular matrices having distinct elements

$X = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$

$|X| = ad - bc = 0$

$\begin{matrix} (1, 6) & (3, 2) \\ (3, 4) & (6, 2) \end{matrix}\ \Bigg\}\ 8 + 8$ possibilities

$\Rightarrow$ Number of non singular matrices having distinct elements $= {}^6C_4 \times 4! - 16 = 344$

So required probability $= \frac{344}{6^4} = \frac{43}{162}$


---

## Q9 · Vector Algebra · OK · PDF page 7

Let three vectors $\vec{a}, \vec{b}$ and $\vec{c}$ be such that $\vec{a} \times \vec{b} = \vec{c},\ \vec{b} \times \vec{c} = \vec{a}$ and $|\vec{a}| = 2$. Then which one of the following is not true?

- **(A)** Projection of $\vec{a}$ on $(\vec{b} \times \vec{c})$ is 2
- **(B)** $\left|3\vec{a} + \vec{b} - 2\vec{c}\right|^2 = 51$ ✅
- **(C)** $\left[\vec{a}\ \vec{b}\ \vec{c}\right] + \left[\vec{c}\ \vec{a}\ \vec{b}\right] = 8$
- **(D)** $\vec{a} \times \left((\vec{b} + \vec{c}) \times (\vec{b} - \vec{c})\right) = \vec{0}$

**Answer:** B

**Solution:**

$|\vec{a}| = 2$

$\vec{a} \times \vec{b} = \vec{c} \Rightarrow [\vec{a}\vec{b}\vec{c}] = |\vec{c}|^2$

$\vec{b} \times \vec{c} = \vec{a} \Rightarrow [\vec{a}\vec{b}\vec{c}] = |\vec{a}|^2$

Hence $|\vec{a}|^2 = |\vec{c}|^2 = 4$

Also $\vec{a} \cdot \vec{b} = \vec{b} \cdot \vec{c} = \vec{a} \cdot \vec{c} = 0$

1. Projection of $\vec{a}$ on $\vec{b} \times \vec{c} = \frac{\vec{a} \cdot (\vec{b} \times \vec{c})}{|\vec{b} \times \vec{c}|} = \frac{\vec{a} \cdot (\vec{b} \times \vec{c})}{|\vec{a}|} = \frac{(\vec{a} \times \vec{b}) \cdot \vec{c}}{|\vec{a}|} = \frac{|\vec{c}|^2}{|\vec{a}|} = |\vec{a}| = 2$ (correct)

2. $|3\vec{a} + \vec{b} - 2\vec{c}|^2 = 9|\vec{a}|^2 + |\vec{b}|^2 + 4|\vec{c}|^2 + 6(\vec{a} \cdot \vec{b}) - 12(\vec{a} \cdot \vec{c}) - 4(\vec{b} \cdot \vec{c})$

$= 36 + |\vec{b}|^2 + 16 + 0 + 0 + 0$

$52 + |\vec{b}|^2 \ne 51$ (Incorrect)

3. $[\vec{a}\vec{b}\vec{c}] + [\vec{c}\vec{a}\vec{b}] = |\vec{a}|^2 + |\vec{a}|^2 = 2|\vec{a}|^2 = 8$

4. $\vec{a} \times \left((\vec{b} + \vec{c}) \times (\vec{b} - \vec{c})\right) = \vec{a} \times \left(-2(\vec{b} \times \vec{c})\right) = -2\vec{a} \times (\vec{a}) = 0$ (correct)


---

## Q10 · Sets · OK · PDF page 8

Which of the following Boolean expressions is not a tautology?

- **(A)** $(\sim p \Rightarrow q) \vee (\sim q \Rightarrow p)$ ✅
- **(B)** $(p \Rightarrow \sim q) \vee (\sim q \Rightarrow p)$
- **(C)** $(q \Rightarrow p) \vee (\sim q \Rightarrow p)$
- **(D)** $(p \Rightarrow q) \vee (\sim q \Rightarrow p)$

**Answer:** A

**Solution:**

$(\sim p \Rightarrow q) \vee (\sim q \Rightarrow p)$

$\Rightarrow (p \vee q) \vee (q \vee p)$

$\Rightarrow p \vee q$

(2) $(p \Rightarrow \sim q) \vee (\sim q \Rightarrow p)$

$\Rightarrow (\sim p \vee \sim q) \vee (q \vee p)$

$\Rightarrow t$

(3) $(q \Rightarrow p) \vee (\sim q \Rightarrow p)$

$\Rightarrow (\sim q \vee p) \vee (q \vee p)$

$\Rightarrow t$

(4) $(p \Rightarrow q) \vee (\sim q \Rightarrow p)$

$\Rightarrow (\sim p \vee q) \vee (q \vee p)$

$\Rightarrow t$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 8

Let n denote the number of solutions of the equation $z^2 + 3\bar{z} = 0$, where z is a complex number. Then value of $\sum_{k=0}^{\infty} \frac{1}{n^k}$ is equal to :

- **(A)** $\frac{3}{2}$
- **(B)** 2
- **(C)** 1
- **(D)** $\frac{4}{3}$ ✅

**Answer:** D

**Solution:**

Let $z = x + iy$

$(x + iy)^2 + 3(x - iy) = 0$

$x^2 - y^2 + 2ixy + 3x - 3iy = 0$

$x^2 - y^2 + 3x = 0$ &amp; $2xy - 3y = 0$

Case-1: $y = 0$

$x^2 - y^2 + 3x = 0$

$\Rightarrow x = 0$ or $x = -3$

Solutions are $z = 0$ and $z = -3$

Case-2: $x = \frac{3}{2}$

$x^2 - y^2 + 3x = 0$

$\Rightarrow y = \frac{3\sqrt{3}}{2}$ or $y = \frac{-3\sqrt{3}}{2}$

Solutions are $z = \frac{3}{2} + i\frac{3\sqrt{3}}{2}$ and $z = \frac{3}{2} - i\frac{3\sqrt{3}}{2}$

Total number of solutions $= n = 4$

So $\sum_{k=0}^{\infty} \frac{1}{4^k} = \frac{1}{1 - \frac{1}{4}} = \frac{4}{3}$ Ans.


---

## Q12 · Matrices · OK · PDF page 9

Let $A = [a_{ij}]$ be a real matrix of order $3 \times 3$, such that $a_{i1} + a_{i2} + a_{i3} = 1$, for 1, 2, 3. Then, the sum of all the entries of the matrix $A^3$ is equal to:

- **(A)** 9
- **(B)** 1
- **(C)** 2
- **(D)** 3 ✅

**Answer:** D

**Solution:**

$A = \begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}$

$a + b + c = 1$

$d + e + f = 1$

$g + h + i = 1$

Let suppose a matrix $Y = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$

So,

$AY = \begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} a + b + c \\ d + e + f \\ g + h + i \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$

$AY = Y$ ........(1)

Substitute $Y = AY$ in equation (1)

So, $A^2Y = AY = Y$

Again substitute $Y = AY$

$\Rightarrow A^3Y = A^2Y = AY = Y$

So, $A^3Y = Y$

Let us suppose $A^3 = \begin{bmatrix} A & B & C \\ D & E & F \\ G & H & I \end{bmatrix}$

$\begin{bmatrix} A & B & C \\ D & E & F \\ G & H & I \end{bmatrix}\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$

$\begin{bmatrix} A + B + C \\ D + E + F \\ G + H + I \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$

$A + B + C = 1$

$D + E + F = 1$

$G + H + I = 1$

So, $A + B + C + D + E + F + G + H + I = 3$

Sum of elements of $A^3 = 3$


---

## Q13 · Three Dimensional Geometry · OK · PDF page 10

Let L be the line of intersection of planes $\vec{r} \cdot (\hat{i} - \hat{j} + 2\hat{k}) = 2$ and $\vec{r} \cdot (2\hat{i} + \hat{j} - \hat{k}) = 2$. If $P(\alpha, \beta, \gamma)$ is the foot of perpendicular on L from the point $(1, 2, 0)$ then the value of $35(\alpha + \beta + \gamma)$ is equal to:

- **(A)** 119 ✅
- **(B)** 134
- **(C)** 101
- **(D)** 143

**Answer:** A

**Solution:**

Given planes are

$x - y + 2z = 2$ and $2x + y - z = 2$

$z = 0$

$\Rightarrow x - y = 2$ and $2x + y = 2$

(1) and (2), $3x = 4$  $x = \frac{4}{3} \Rightarrow y = -\frac{2}{3}$

$\therefore \left(\frac{4}{3}, \frac{-2}{3}, 0\right)$ lies on line of intersection of planes

for dr's of line $\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -1 & 2 \\ 2 & 1 & -1 \end{vmatrix}$

$= \hat{i}(1 - 2) - \hat{j}(-1 - 4) + \hat{k}(1 + 2)$

$= -\hat{i} + 5\hat{j} + 3\hat{k}$

$\therefore$ line of intersection is

$\frac{x - \frac{4}{3}}{-1} = \frac{y + \frac{2}{3}}{5} = \frac{z - 0}{3} = \lambda$

<img src="images/jeemain-2021-07-22-s2-mat-q13/1.png" alt="The point (1, 2, 0) above the line L, with the perpendicular drawn to L meeting it at the foot P(alpha, beta, gamma)">

$x = \frac{4}{3} - \lambda$ and $z = 3\lambda$

$y = 5\lambda - \frac{2}{3}$

$\left(\frac{4}{3} - \lambda - 1\right)(-1) + \left(5\lambda - \frac{2}{3} - 2\right)(5) + (3\lambda)(3) = 0$

$\left(\frac{1}{3} - \lambda\right)(-1) + \left(5\lambda - \frac{8}{3}\right)(5) + 9\lambda = 0$

$\Rightarrow \lambda - \frac{1}{3} + 25\lambda - \frac{40}{3} + 9\lambda = 0$

$\Rightarrow 35\lambda = \frac{41}{3} \Rightarrow \lambda = \frac{41}{105}$

so, $\alpha = \frac{4}{3} - \frac{41}{105} = \frac{99}{105}$

$\beta = 5\left(\frac{41}{105}\right) - \frac{2}{3} = \frac{205 - 70}{105} = \frac{135}{105}$

$\gamma = \frac{123}{105}$

$\Rightarrow 35(\alpha + \beta + \gamma) = \frac{(99 + 135 + 123)}{105} \times 35 = 119$


---

## Q14 · Integrals · OK · PDF page 11

If $\int_0^{100\pi} \frac{\sin^2 x}{e^{\left(\frac{x}{\pi} - \left[\frac{x}{\pi}\right]\right)}}dx = \frac{\alpha\pi^3}{1 + 4\pi^2}$, $\alpha \in R$, where [x] is the greatest less than or equal to x, then the value of $\alpha$ is:

- **(A)** $50(e - 1)$
- **(B)** $200(1 - e^{-1})$ ✅
- **(C)** $150(e^{-1} - 1)$
- **(D)** $100(1 - e)$

**Answer:** B

**Solution:**

$\int_0^{100\pi} \frac{\sin^2 x}{e^{\left\{\frac{x}{\pi}\right\}}}dx$

$\Rightarrow 100\int_0^{\pi} \frac{\sin^2 x}{e^{x/\pi}}dx$

$\Rightarrow 50\int_0^{\pi} e^{-x/\pi}[1 - \cos 2x]dx$

$\Rightarrow 50\left[e^{-x/\pi} \times (-\pi)\right]_0^{\pi} - 50\int_0^{\pi} e^{-x/\pi}\cos 2x\,dx$

$\Rightarrow 50 \times (-\pi)(e^{-1} - 1) - \frac{50 \times \left[e^{-x/\pi}\left(\frac{-1}{\pi} \times \cos 2x + 2\sin 2x\right)\right]_0^{\pi}}{\left(\frac{1}{\pi^2} + 4\right)}$

$\Rightarrow -50\pi(e^{-1} - 1) - \frac{50\pi^2}{(1 + 4\pi^2)}\left[e^{-1}\left(\frac{-1}{\pi}\right) + \frac{1}{\pi}\right]$

$\Rightarrow \frac{200\pi^3(1 - e^{-1})}{1 + 4\pi^2}$   So $\alpha = 200(1 - e^{-1})$


---

## Q15 · Trigonometric Functions · OK · PDF page 12

The number of solution of $\sin^7 x + \cos^7 x = 1,\ x \in [0, 4\pi]$ is equal to :

- **(A)** 11
- **(B)** 9
- **(C)** 5 ✅
- **(D)** 7

**Answer:** C

**Solution:**

$\sin^2 x + \cos^2 x = 1,\ \sin^2 x \le 1$ and $\cos^2 x \le 1$

$\sin^7 x \le \sin^2 x$

$\cos^7 x \le \cos^2 x$

so, $\sin^7 x + \cos^7 x \le 1$

$\sin^7 x + \cos^7 x = 1$ when $\sin^7 x = \sin^2 x$ &amp; $\cos^7 x = \cos^2 x$

Case-1 : $\sin x = 0,\ \cos x = 1 \Rightarrow x = 0,\ 2\pi,\ 4\pi$

Case-2 : $\sin x = 1,\ \cos x = 0 \Rightarrow x = \frac{\pi}{2},\ \frac{5\pi}{2}$

Total number of solutions = 5


---

## Q16 · Conic Sections · OK · PDF page 12

Let the circle $S : 36x^2 + 36y^2 - 108x + 120y + C = 0$ be such that it neither intersects nor touches the co-ordinate axes. If the point of intersection of the lines, $x - 2y = 4$ and $2x - y = 5$ lies inside the circle S, then:

- **(A)** $\frac{25}{9} \lt C \lt \frac{13}{3}$
- **(B)** $100 \lt C \lt 165$
- **(C)** $100 \lt C \lt 156$ ✅
- **(D)** $81 \lt C \lt 156$

**Answer:** C

**Solution:**

Intersection point of $2x - y = 5$ and $x - 2y = 4$ is $(2, -1)$

So, $(2, -1)$ lies inside the circle $\Rightarrow S_1 \lt 0$

$36(2)^2 + 36(-1)^2 - 108(2) + 120(-1) + c \lt 0$

$c \lt 156$ ........(i)

$\because$ circle $36x^2 + 36y^2 - 108x + 120y + c = 0$ neither touches nor cuts the co-ordinate axis so

$g^2 - c \lt 0 \Rightarrow \left(\frac{-3}{2}\right)^2 - \frac{c}{36} \lt 0 \Rightarrow c \gt 81$ ..........(ii)

and $f^2 - c \lt 0 \Rightarrow \left(\frac{5}{3}\right)^2 - \frac{c}{36} \lt 0 \Rightarrow c \gt 100$ ....(iii)

From (i), (ii) and (iii)

$100 \lt c \lt 156$


---

## Q17 · Vector Algebra · OK · PDF page 12

Let a vector $\vec{a}$ be coplanar with vectors $\vec{b} = 2\hat{i} + \hat{j} + \hat{k}$ and $\vec{c} = \hat{i} - \hat{j} + \hat{k}$. If $\vec{a}$ is perpendicular to $\vec{d} = 3\hat{i} + 2\hat{j} + 6\hat{k}$, and $|\vec{a}| = \sqrt{10}$. Then a possible value of $[\vec{a}\ \vec{b}\ \vec{c}] + [\vec{a}\ \vec{b}\ \vec{d}] + [\vec{a}\ \vec{c}\ \vec{d}]$ is equal to :

- **(A)** -42 ✅
- **(B)** -38
- **(C)** -40
- **(D)** -29

**Answer:** A

**Solution:**

Let $\vec{a} = \vec{b} + \lambda\vec{c}$. Where $\vec{a}, \vec{b}, \vec{c}$ are coplanar.

Now $\vec{a} \perp \vec{d} \Rightarrow \vec{a} \cdot \vec{d} = 0$

$\Rightarrow \vec{b} \cdot \vec{d} + \lambda(\vec{c} \cdot \vec{d}) = 0$

$\Rightarrow (6 + 2 + 6) + \lambda(3 - 2 + 6) = 0$

$\Rightarrow 14 + 7\lambda = 0$

$\Rightarrow \lambda = -2$

$\vec{a} = \vec{b} - 2\vec{c} = 3\hat{j} - \hat{k}$

Now $[\vec{a}\ \vec{b}\ \vec{c}] + [\vec{a}\vec{b}\vec{d}] + [\vec{a}\ \vec{c}\ \vec{d}]$

$= 0 - (\vec{a} \times \vec{d}) \cdot \vec{b} - (\vec{a} \times \vec{d}) \cdot \vec{c}$

$= -(\vec{a} \times \vec{d}) \cdot (\vec{b} + \vec{c})$

$= -(\vec{a} \times \vec{d}) \cdot (3\hat{i} + 2\hat{k})$

$= -\begin{vmatrix} 0 & 3 & -1 \\ 3 & 2 & 6 \\ 3 & 0 & 2 \end{vmatrix}$

$= -42$


---

## Q18 · Relations and Functions · OK · PDF page 13

Let [x] denote the greatest integer less than or equal to x. Then, the value of $x \in R$ satisfying the equation $[e^x]^2 + [e^x + 1] - 3 = 0$ lie in the interval :

- **(A)** $[0, 1/e)$
- **(B)** $[1, e)$
- **(C)** $[\log_e 2, \log_e 3)$
- **(D)** $[0, \log_e 2)$ ✅

**Answer:** D

**Solution:**

$[e^x]^2 + [e^x + 1] - 3 = 0$

$[e^x]^2 + [e^x] - 2 = 0$

Let $[e^x] = t$

$t^2 + t - 2 = 0$

$(t + 2)(t - 1) = 0$

$t = 1, -2$

$[e^x] : 1, -2$ (-2 is not possible)

$[e^x] = 1$

$x \in [0, \ell n 2)$


---

## Q19 · Differential Equations · OK · PDF page 13

Let $y = y(x)$ be the solution of the differential equation $\operatorname{cosec}^2 x\,dy + 2dx = (1 + y\cos 2x)\operatorname{cosec}^2 x\,dx$, with $y\left(\frac{\pi}{4}\right) = 0$, then the value of $(y(0) + 1)^2$ is equal to :

- **(A)** $e^{1/2}$
- **(B)** $e^{-1}$ ✅
- **(C)** $e$
- **(D)** $e^{-1/2}$

**Answer:** B

**Solution:**

$\operatorname{cosec}^2 x\,dy + 2dx = (1 + y\cos 2x)\operatorname{cosec}^2 x\,dx$

$\frac{dy}{dx} + 2\sin^2 x = (1 + y\cos 2x)$

$\frac{dy}{dx} - y\cos 2x = 1 - 2\sin^2 x$

$\frac{dy}{dx} = \cos 2x(1 + y)$

$\int \frac{dy}{(1 + y)} = \int \cos 2x\,dx$

$\log(1 + y) = \frac{\sin 2x}{2} + c$

Given $y\left(\frac{\pi}{4}\right) = 0$

$\log\left(1 + y\left(\frac{\pi}{4}\right)\right) = \frac{\sin\frac{\pi}{2}}{2} + c$

$c = \frac{-1}{2}$

Now $\log(1 + y(0)) = \frac{\sin 0}{2} - \frac{1}{2}$

$(1 + y(0)) = e^{\frac{-1}{2}}$

$(1 + y(0))^2 = e^{-1}$


---

## Q20 · Inverse Trigonometric Functions · OK · PDF page 14

If the domain of the function $f(x) = \frac{\cos^{-1}\sqrt{x^2 - x + 1}}{\sqrt{\sin^{-1}\left(\frac{2x - 1}{2}\right)}}$ is the interval $(\alpha, \beta]$, then $\alpha + \beta$ is equal to :

- **(A)** 2
- **(B)** $\frac{3}{2}$ ✅
- **(C)** $\frac{1}{2}$
- **(D)** 1

**Answer:** B

**Solution:**

$0 \le x^2 - x + 1 \le 1$ and $0 \lt \frac{2x - 1}{2} \le 1$

$\Rightarrow x(x - 1) \le 0$ &amp; $1 \lt 2x \le 3$

$\Rightarrow x \in [0, 1] \cap x \in \left(\frac{1}{2}, \frac{3}{2}\right]$

$\Rightarrow x \in \left(\frac{1}{2}, 1\right]$

Hence $\alpha + \beta = \frac{1}{2} + 1 = \frac{3}{2}$


---

## Q21 · Relations and Functions · OK · PDF page 15

Let $A = \{0, 1, 2, 3, 4, 5, 6, 7\}$ Then the number of bijective functions $f : A \to A$ such that $f(1) + f(2) = 3 - f(3)$ is equal to -


**Answer:** 720 (± 0)

**Solution:**

$f(1) + f(2) = 3 - f(3)$

$\Rightarrow f(1) + f(2) + f(3) = 3$

$\Rightarrow \{(f(1), f(2), f(3)\} = \{(0, 1, 2)\ (0, 2, 1)\ (1, 0, 2)(1, 2, 0)(2, 1, 0)(2, 0, 1)\} = 3! = 6$

and $\{f(0), f(4), f(5), f(6), f(7)\} = 5!$

Total such function $= 5! \times 3! = 720$


---

## Q22 · Statistics · OK · PDF page 15

Consider the following frequency distribution :

<table><tr><th>Class :</th><th>0-6</th><th>6-12</th><th>12-18</th><th>18-24</th><th>24-30</th></tr><tr><th>Frequency :</th><td>a</td><td>b</td><td>12</td><td>9</td><td>5</td></tr></table>

If mean $= \frac{309}{22}$ and median $= 14$, then the value $(a - b)^2$ is equal to.


**Answer:** 4 (± 0)

**Solution:**

<table><tr><th>Midpoint</th><th>frequency</th><th>cumulative freq.</th></tr><tr><td>3</td><td>a</td><td>a</td></tr><tr><td>9</td><td>b</td><td>$a + b$</td></tr><tr><td>15</td><td>12</td><td>$a + b + 12$</td></tr><tr><td>21</td><td>9</td><td>$a + b + 21$</td></tr><tr><td>27</td><td>5</td><td>$a + b + 26$</td></tr><tr><td></td><td></td><td>$n = a + b + 26$</td></tr></table>

mean $= \frac{3a + 9b + 180 + 189 + 135}{a + b + 26} = \frac{309}{22}$

$\Rightarrow 81a + 37b = 1018$ .......(1)

median $= L + \frac{\frac{n}{2} - cf}{f} \times h$

$14 = 12 + \frac{\frac{a + b}{2} + 13 - (a + b)}{12} \times 6$

$\Rightarrow a + b = 18$ .....(2)

Solving (1) &amp; (2), we get $a = 8,\ b = 10$

$\Rightarrow (a - b)^2 = 4$


---

## Q23 · Application of Integrals · OK · PDF page 16

The area (in sq. units) of the region bounded by the curves $x^2 + 2y - 1 = 0,\ y^2 + 4x - 4 = 0$ and $y^2 - 4x - 4 = 0$, in the upper half plane is :


**Answer:** 2 (± 0)

**Solution:**

$x^2 + 2y - 1 = 0$  $y^2 + 4x - 4 = 0$  $y^2 - 4x - 4 = 0$

<img src="images/jeemain-2021-07-22-s2-mat-q23/1.png" alt="The three parabolas in the upper half plane: x^2 = -2y + 1 meeting the x-axis at (-1, 0) and (1, 0), y^2 = 4(x + 1) with its vertex at (-1, 0) crossing the y-axis at (0, 2), and y^2 = -4(x - 1) with its vertex at (1, 0); the points (-2, 0) and (2, 0) are marked">

Area of common region is

$A = 2\int_0^1 \left(\sqrt{4 - 4x} - \frac{1 - x^2}{2}\right)dx$   let $4 - 4x = t^2$

$-4dx = 2t\,dt$

$A = \left[2\int_2^0 t\left(\frac{-t}{2}\right)dt - \left[\frac{x}{2} - \frac{x^3}{6}\right]_0^1\right]$

$A = 2\int_0^2 \frac{t^2}{2}dt - 2\left(\frac{1}{2} - \frac{1}{6}\right)$

$= 2\frac{2^3}{6} - \frac{4}{6} = \frac{12}{6} = 2$


---

## Q24 · Differential Equations · OK · PDF page 16

Let $y = y(x)$ be the solution of the differential equation $\left((x + 2)e^{\left(\frac{y + 1}{x + 2}\right)} + (y + 1)\right)dx = (x + 2)\,dy,\ y(1) = 1$. If the domain of $y = y(x)$ is an open interval $(\alpha, \beta)$, then $|\alpha + \beta|$ is equal to -


**Answer:** 4 (± 0)

**Solution:**

$\left((x + 2)e^{\frac{y + 1}{x + 2}} + (y + 1)\right)dx = (x + 2)dy$

$x + 2 = X \Rightarrow dx = dX$

$y + 1 = Y \Rightarrow dy = dY$

$\left(Xe^{\frac{Y}{X}} + Y\right)dX = X\,dY$

$\frac{dY}{dX} = e^{\frac{Y}{X}} + \frac{Y}{X}$

Put $Y = tX \Rightarrow \frac{dY}{dX} = t + X\frac{dt}{dX}$

$t + X\frac{dt}{dX} = e^t + t$

$\Rightarrow e^{-t}dt = \frac{dX}{X}$

$\Rightarrow -e^{-t} = \ln|X| + \ln|c|$

$\Rightarrow \ln|cX| = -e^{-t}$

$\Rightarrow \ln(-\ln|cX|) = -t$

$y + 1 = -(x + 2)\ln(-\ln|c(x + 2)|)$

$\ln|c(x + 2)| \lt 0$

$|c(x + 2)| \lt 1 \Rightarrow -1 \lt c(x + 2) \lt 1$

Case -1  $c \gt 0$

$\frac{-1}{c} \lt x + 2 \lt \frac{1}{c}$

$\frac{-1}{c} - 2 \lt x \lt \frac{1}{c} - 2$

Domain : $\left(\frac{-1}{c} - 2, \frac{1}{c} - 2\right) = (\alpha, \beta) \Rightarrow |\alpha + \beta| = 4$

Case -2  $c \lt 0$

$\frac{1}{c} - 2 \lt x \lt \frac{-1}{c} - 2$

Domain : $\left(\frac{1}{c} - 2, \frac{-1}{c} - 2\right) = (\alpha, \beta) \Rightarrow |\alpha + \beta| = 4$

Hence $|\alpha + \beta| = 4$


---

## Q25 · Binomial Theorem · OK · PDF page 17

If the constant term, in binomial expansion of $\left(2x^r + \frac{1}{x^2}\right)^{10}$ is 180, then r is equal to -


**Answer:** 8 (± 0)

**Solution:**

$T_{k+1} = {}^{10}C_k\,(2x^r)^{10-k}\,(x)^{-2k} \Rightarrow {}^{10}C_k\,2^{(10-k)} \cdot x^{10r-rk-2k}$

Now, $10r - rk - 2k = 0 \Rightarrow r = \frac{2k}{10 - k}$

And ${}^{10}C_k\,(2)^{10-k} = 180 \Rightarrow k = 8$

$r = \frac{2 \times 8}{10 - 8} = 8$


---

## Q26 · Continuity and Differentiability · OK · PDF page 18

Let $f : R \to R$ be a function defined as $f(x) = \begin{cases} 3\left(1 - \frac{|x|}{2}\right) & \text{if } |x| \le 2 \\ 0 & \text{if } |x| \gt 2 \end{cases}$

Let $g : R \to R$ be given by $g(x) = f(x + 2) - f(x - 2)$. If n and m denote the number of points in R where g is not continuous and not differentiable, respectively, then $n + m$ is equal to :


**Answer:** 4 (± 0)

**Solution:**

$f(x) = \begin{cases} 3\left(1 - \frac{|x|}{2}\right) & \text{if } |x| \le 2 \\ 0 & \text{if } |x| \gt 2 \end{cases}$

So, $f(x + 2) = \begin{cases} 3\left(1 - \frac{|x + 2|}{2}\right) & \text{if } |x + 2| \le 2 \\ 0 & \text{if } |x + 2| \gt 2 \end{cases}$

$f(x + 2) = \begin{cases} 3\left(1 - \frac{|x + 2|}{2}\right) & \text{if } x \in [-4, 0] \\ 0 & \text{if } x \in (-\infty, -4) \cup (0, \infty) \end{cases}$

Similarly $f(x - 2) = \begin{cases} 3\left(1 - \frac{|x - 2|}{2}\right) & \text{if } x \in [0, 4] \\ 0 & \text{if } x \in (-\infty, 0) \cup (4, \infty) \end{cases}$

$g(x) = f(x + 2) - f(x - 2)$

So, $g(x) = \begin{cases} 3\left(1 - \frac{|x + 2|}{2}\right) & ;\ x \in [-4, 0] \\ -3\left(1 - \frac{|x - 2|}{2}\right) & ;\ x \in [0, 4] \\ 0 & ;\ x \in (-\infty, -4) \cup (4, \infty) \end{cases}$

<img src="images/jeemain-2021-07-22-s2-mat-q26/1.png" alt="Graph of g(x): a straight-line path from (-4, 0) up to the peak (-2, 3), down through the origin to the trough (2, -3), and back up to (4, 0)">

number of discontinuous points $(n) = 0$

Number of non-differentiable point $(m) = 4$

$n + m = 4$


---

## Q27 · Binomial Theorem · OK · PDF page 19

The number of elements in the set $\{n \in \{1, 2, 3, \ldots\ldots\ldots, 100\} \mid (11)^n \gt (10)^n + (9)^n\}$ is :


**Answer:** 96 (± 0)

**Solution:**

Let $11^n \gt 10^n + 9^n$   $n \in \{1, 2, 3, \ldots, 100\}$

$\Rightarrow 11^n - 9^n \gt 10^n$

$\Rightarrow (10 + 1)^n - (10 - 1)^n \gt 10^n$

$\Rightarrow 2\left[{}^nC_1 10^{n-1} + {}^nC_3 10^{n-3} + {}^nC_5 10^{n-5} + \ldots\right] \gt 10^n$

$\Rightarrow \frac{1}{5}\left[{}^nC_1 10^n + {}^nC_3 10^{n-2} + {}^nC_5 10^{n-4} + \ldots\right] \gt 10^n$

$\Rightarrow \frac{1}{5}\left[{}^nC_1 + {}^nC_3 10^{-2} + {}^nC_5 10^{-4} + \ldots\right] \gt 1$

Clearly the above inequality is true for $n \ge 5$

For $n = 4$ we have $\frac{1}{5}\left[4 + \frac{4}{10^2}\right] = \frac{4}{5}\left(\frac{101}{100}\right) \lt 1$,   Rejected

Hence, number of such $n \in \{1, 2, 3, \ldots, 100\}$ is equal to 96


---

## Q28 · Sets · OK · PDF page 20

The sum of all the elements in the set $\{n \in \{1, 2, \ldots\ldots\ldots, 100\} \mid$ H.C.F. of n and 2040 is 1$\}$ is equal to :


**Answer:** 1251 (± 0)

**Solution:**

$2040 = 2^3 \cdot 3^1 \cdot 5^1 \cdot 17$

Hence n cannot be multiple of 2, 3, 5 and 17

Then sum is $n(1) - (n(2) + n(3) + n(5) + n(17) - n(6) - n(10) - n(34) - n(15) - n(51) - n(85)) + n(30))$

Where $n(a)$ means the sum of all numbers belonging to the set $\{1, 2, \ldots, 100\}$ which are divisible by a

$= \frac{100 \times 101}{2} - \left(\frac{2 \times 50 \times 51}{2} + \frac{3 \times 33 \times 34}{2} + \frac{5 \times 20 \times 21}{2} + \frac{17 \times 5 \times 6}{2} - \frac{6 \times 16 \times 17}{2} - \frac{10 \times 10 \times 11}{2} - \frac{34 \times 2 \times 3}{2} - \frac{15 \times 6 \times 7}{2} - 51 - 85 + 180\right)$

$= 5050 - 2550 - 1683 - 1050 - 255 + 816 + 550 + 102 + 315 + 51 + 85 - 180$

$= 1251$


---

## Q29 · Permutations and Combinations · OK · PDF page 20

If the digits are not allowed to repeat in any number formed by using the digits 0, 2, 4, 6, 8, then the number of all numbers greater than 10,000 is equal to :


**Answer:** 96 (± 0)

**Solution:**

Total number $= 4 \times 4 \times 3 \times 2 \times 1 = 96$


---

## Q30 · Matrices · OK · PDF page 20

Let $A = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$. Then the number of $3 \times 3$ matrices B with entries from the set $\{1, 2, 3, 4, 5\}$ and satisfying $AB = BA$ is -


**Answer:** 3125 (± 0)

**Solution:**

$A = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$

Let $B = \begin{bmatrix} a & b & c \\ p & q & r \\ x & y & z \end{bmatrix}$

Now $AB = BA$

$\Rightarrow \begin{bmatrix} p & q & r \\ a & b & c \\ x & y & z \end{bmatrix} = \begin{bmatrix} b & a & c \\ q & p & r \\ y & x & z \end{bmatrix}$

$\Rightarrow p = b,\ a = q,\ r = c,\ x = y,$ &amp; $z = z$

Hence number of such matrices are $5^5 = 3125$
