# 24 Jan 2023 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-01-24-s2/resonance_Mathematics.pdf`


---

## Q61 · Three Dimensional Geometry · OK · PDF page 2

If the foot of the perpendicular drawn from $(1, 9, 7)$ to the line passing through the point $(3, 2, 1)$ and parallel to the planes $x + 2y + z = 0$ and $3y - z = 3$ is $(\alpha, \beta, \gamma)$, the $\alpha + \beta + \gamma$ is equal to

- **(A)** -1
- **(B)** 1
- **(C)** 3
- **(D)** 5 ✅

**Answer:** D

**Solution:**

D.R's of line be $\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & 1 \\ 0 & 3 & -1 \end{vmatrix}$

$= \hat{i}(-2 - 3) - \hat{j}(-1) + \hat{k}(3) = -5\hat{i} + \hat{j} + 3\hat{k}$

Equation of line $\frac{x - 3}{-5} = \frac{y - 2}{1} = \frac{z - 1}{3} = \lambda$

$N(-5\lambda + 3, \lambda + 2, 3\lambda + 1)$

D.R's of AN : $-5\lambda + 2, \lambda - 7, 3\lambda - 6$

Now, $(-5\lambda + 2)(-5) + (\lambda - 7)(1) + (3\lambda - 6)3 = 0$

$25\lambda - 10 + \lambda - 7 + 9\lambda - 18 = 0$

$35\lambda = 35 \Rightarrow \lambda = 1$

$N(-2, 3, 4)$

$\alpha + \beta + \gamma = -2 + 3 + 4 = 5$


---

## Q62 · Complex Numbers and Quadratic Equations · OK · PDF page 2

The number of real solutions of equation $3\left(x^2 + \frac{1}{x^2}\right) - 2\left(x + \frac{1}{x}\right) + 5 = 0$, is

- **(A)** 4
- **(B)** 3
- **(C)** 2
- **(D)** 0 ✅

**Answer:** D

**Solution:**

$3\left(x^2 + \frac{1}{x^2}\right) - 2\left(x + \frac{1}{x}\right) + 5 = 0$

$3\left[\left(x + \frac{1}{x}\right)^2 - 2\right] - 2\left(x + \frac{1}{x}\right) + 5 = 0$

Let $x + \frac{1}{x} = t$; $t \in (-\infty, -2] \cup [2, \infty)$

$3t^2 - 6 - 2t + 5 = 0$

$3t^2 - 2t - 1 = 0$

$t = 1, t = \frac{-1}{3}$ But $t \in (-\infty, -2] \cup [2, \infty)$

$\Rightarrow$ No real solution


---

## Q63 · Vector Algebra · OK · PDF page 2

Let $\vec{\alpha} = 4\hat{i} + 3\hat{j} + 5\hat{k}$ and $\vec{\beta} = \hat{i} + 2\hat{j} - 4\hat{k}$. Let $\vec{\beta}_1$ be parallel to $\vec{\alpha}$ and $\vec{\beta}_2$ be perpendicular to $\vec{\alpha}$. If $\vec{\beta} = \vec{\beta}_1 + \vec{\beta}_2$, then the value of $5\vec{\beta}_2 \cdot (\hat{i} + \hat{j} + \hat{k})$ is.

- **(A)** 9
- **(B)** 11
- **(C)** 7 ✅
- **(D)** 6

**Answer:** C

**Solution:**

$\vec{B}_1 = \lambda(4\hat{i} + 3\hat{j} + 5\hat{k})$, $\vec{B}_2 \cdot \vec{\alpha} = 0$

$\vec{B} = \vec{B}_1 + \vec{B}_2$

$\vec{B} \cdot \vec{\alpha} = \vec{B}_1 \cdot \vec{\alpha} + \vec{B}_2 \cdot \vec{\alpha}$

$-10 = \lambda(50) \Rightarrow \lambda = -\frac{1}{5}$

$\vec{B}_2 = \vec{B} - \vec{B}_1 = (\hat{i} + 2\hat{j} - 4\hat{k}) + \frac{1}{5}(4\hat{i} + 3\hat{j} + 5\hat{k})$

$\vec{B}_2 = \frac{9\hat{i} + 13\hat{j} - 15\hat{k}}{5}$

Now, $5\vec{B}_2 \cdot (\hat{i} + \hat{j} + \hat{k}) = 9 + 13 - 15 = 7$


---

## Q64 · Relations and Functions · OK · PDF page 3

If $f(x) = \frac{2^{2x}}{2^{2x} + 2}$, $x \in \mathbb{R}$ then $f\left(\frac{1}{2023}\right) + f\left(\frac{2}{2023}\right) + f\left(\frac{3}{2023}\right) + \ldots + f\left(\frac{2022}{2023}\right)$ is equal to

- **(A)** 1011 ✅
- **(B)** 2010
- **(C)** 1010
- **(D)** 2011

**Answer:** A

**Solution:**

$f(x) = \frac{4^x}{4^x + 2}$

$\because f(x) + f(1 - x) = \frac{4^x}{4^x + 2} + \frac{4^{1-x}}{4^{1-x} + 2} = \frac{4^x + 2}{4^x + 2} = 1$

$f\left(\frac{1}{2023}\right) + f\left(\frac{2}{2023}\right) + f\left(\frac{3}{2023}\right) + \ldots + f\left(\frac{2022}{2023}\right) = 1 + 1 + \ldots + 1 = 1011$ (1011 times)


---

## Q65 · Complex Numbers and Quadratic Equations · OK · PDF page 3

The value of $\left(\frac{1 + \sin\frac{2\pi}{9} + i\cos\frac{2\pi}{9}}{1 + \sin\frac{2\pi}{9} - i\cos\frac{2\pi}{9}}\right)^3$ is

- **(A)** $-\frac{1}{2}\left(1 - i\sqrt{3}\right)$
- **(B)** $\frac{1}{2}\left(\sqrt{3} + i\right)$
- **(C)** $-\frac{1}{2}\left(\sqrt{3} - i\right)$ ✅
- **(D)** $\frac{1}{2}\left(1 - i\sqrt{3}\right)$

**Answer:** C

**Solution:**

$\left(\frac{1 + \sin\frac{2\pi}{9} + i\cos\frac{2\pi}{9}}{1 + \sin\frac{2\pi}{9} - i\cos\frac{2\pi}{9}}\right)^3 = \left(\frac{1 + \cos\frac{5\pi}{18} + i\sin\frac{5\pi}{18}}{1 + \cos\frac{5\pi}{18} - i\sin\frac{5\pi}{18}}\right)^3$

$= \left(\frac{2\cos^2\frac{5\pi}{36} + 2i\sin\frac{5\pi}{36}\cos\frac{5\pi}{36}}{2\cos^2\frac{5\pi}{36} - 2i\sin\frac{5\pi}{36}\cos\frac{5\pi}{36}}\right)^3$

$= \left(\frac{\cos\frac{5\pi}{36} + i\sin\frac{5\pi}{36}}{\cos\frac{5\pi}{36} - i\sin\frac{5\pi}{36}}\right)^3 = \left(\cos\frac{10\pi}{36} + i\sin\frac{10\pi}{36}\right)^3$

$= \left(\cos\frac{5\pi}{18} + i\sin\frac{5\pi}{18}\right)^3 = \left(\cos\frac{5\pi}{6} + i\sin\frac{5\pi}{6}\right)$

$= -\frac{\sqrt{3}}{2} + i\frac{1}{2}$


---

## Q66 · Integrals · OK · PDF page 4

$\int_{\frac{3\sqrt{2}}{4}}^{\frac{3\sqrt{3}}{4}} \frac{48}{\sqrt{9 - 4x^2}}\,dx$ is equal to

- **(A)** $2\pi$ ✅
- **(B)** $\frac{\pi}{6}$
- **(C)** $\frac{\pi}{3}$
- **(D)** $\frac{\pi}{2}$

**Answer:** A

**Solution:**

$\frac{48}{2}\left(\sin^{-1}\left(\frac{2x}{3}\right)\right)\Big|_{\frac{3\sqrt{2}}{4}}^{\frac{3\sqrt{3}}{4}} = 24\left(\sin^{-1}\frac{\sqrt{3}}{2} - \sin^{-1}\frac{1}{\sqrt{2}}\right)$

$= 24\left(\frac{\pi}{3} - \frac{\pi}{4}\right) = 24\left(\frac{\pi}{12}\right) = 2\pi$


---

## Q67 · Differential Equations · OK · PDF page 4

Let $y = y(x)$ be the solution of the differential equation $(x^2 - 3y^2)\,dx + 3xy\,dy = 0$, $y(1) = 1$. Then $6y^2(e)$ is equal to

- **(A)** $e^2$
- **(B)** $\frac{3}{2}e^2$
- **(C)** $3e^2$
- **(D)** $2e^2$ ✅

**Answer:** D

**Solution:**

D.E. $\rightarrow \frac{2y\,dy}{dx} - \frac{2y^2}{x} = \frac{-2x}{3}$

Let $y^2 = t \Rightarrow 2y\frac{dy}{dx} = \frac{dt}{dx}$

D.E. $\rightarrow \frac{dt}{dx} - \frac{2t}{x} = -\frac{2x}{3}$

I.F. $= e^{\int -\frac{2}{x}dx} = e^{-2\ln|x|} = e^{\ln\frac{1}{x^2}} = \frac{1}{x^2}$

solution $\Rightarrow t \cdot \frac{1}{x^2} = \int \frac{1}{x^2}\left(\frac{-2x}{3}\right)dx + c \Rightarrow \frac{y^2}{x^2} = \frac{-2}{3}\ln|x| + c$

$\therefore x = 1, y = 1 \Rightarrow 1 = 0 + c \Rightarrow c = 1$

$\Rightarrow \frac{y^2}{x^2} = -\frac{2}{3}\ln|x| + 1$

$x = e \Rightarrow \frac{y^2(e)}{e^2} = \frac{-2}{3} + 1 \Rightarrow y^2(e) = \frac{e^2}{3} \Rightarrow 6y^2(e) = 2e^2$


---

## Q68 · Sequences and Series · OK · PDF page 4

Let $f(x)$ be a function such that $f(x + y) = f(x) \cdot f(y)$ for all $x, y \in \mathbb{N}$. If $f(1) = 3$ and $\sum_{k=1}^{n} f(k) = 3279$, then the value of n is

- **(A)** 8
- **(B)** 6
- **(C)** 7 ✅
- **(D)** 9

**Answer:** C

**Solution:**

$f(x + y) = f(x)f(y)$

$f(k) = (f(1))^k = 3^k$

Now, $\sum_{k=1}^{n} f(k) = 3 + 3^2 + 3^3 + \ldots + 3^n$

$\Rightarrow \frac{3(3^n - 1)}{3 - 1} = 3279$

$\Rightarrow 3^n = 2187 = 3^7$

$\Rightarrow n = 7$


---

## Q69 · Limits and Derivatives · OK · PDF page 5

The set of all values of a for which $\lim_{x \to a}\left([x - 5] - [2x + 2]\right) = 0$ where $[\alpha]$ denotes the greatest integer less than or equal to $\alpha$ is equal to

- **(A)** $[-7.5, -6.5)$
- **(B)** $(-7.5, -6.5)$ ✅
- **(C)** $(-7.5, -6.5]$
- **(D)** $[-7.5, -6.5]$

**Answer:** B

**Solution:**

$\lim_{x \to a}\left([x - 5] - [2x + 2]\right) = 0$

$\lim_{x \to a}\left([x] - 5 - [2x] - 2\right) = 0$

$\lim_{x \to a}\left([x] - [2x]\right) = 7$

Let $a \in \left[n, n + \frac{1}{2}\right)$ then $n - 2n = 7$

$n = -7$

$\Rightarrow a \in [-7, -6.5)$

Let $a \in \left[n + \frac{1}{2}, n + 1\right)$ then

$n - (2n + 1) = 7$

$-n = 8$

$n = -8$

$a \in \left[-7\frac{1}{2}, -7\right)$

but limit does not exists at $a = -7.5$

Hence $a \in (-7.5, -6.5)$


---

## Q70 · Straight Lines · OK · PDF page 5

The equations of the sides AB and AC of a triangle ABC are $(\lambda + 1)x + \lambda y = 4$ and $\lambda x + (1 - \lambda)y + \lambda = 0$ respectively. Its vertex A is on the y-axis and its orthocentre is $(1, 2)$. The length of the tangent from the point C to the part of the parabola $y^2 = 6x$ in the first quadrant is:

- **(A)** $2\sqrt{2}$ ✅
- **(B)** 2
- **(C)** $\sqrt{6}$
- **(D)** 4

**Answer:** A

**Solution:**

equation of AB : $(\lambda + 1)x + \lambda y - 4 = 0$

equation of AC : $\lambda x + (1 - \lambda)y + \lambda = 0$

<img src="images/jeemain-2023-01-24-s2-mat-q70/1.png" alt="Triangle ABC with A(0, 2) on the y-axis and orthocentre H(1, 2)">

$x = \frac{\lambda^2 + 4(1 - \lambda)}{(\lambda + 1)(1 - \lambda) - \lambda^2} = 0$

$\Rightarrow \lambda^2 - 4\lambda + 4 = 0 \Rightarrow \lambda = 2$

equation of line AB : $3x + 2y = 4$

equation of line AC : $2x - y = -2$

$A(0, 2)$, $C(\alpha, 2\alpha + 2)$

$m_{CH} = \frac{2}{3}$

$\frac{2\alpha}{\alpha - 1} = \frac{2}{3} \Rightarrow \alpha = -\frac{1}{2}$

$C\left(-\frac{1}{2}, 1\right)$

<img src="images/jeemain-2023-01-24-s2-mat-q70/2.png" alt="Parabola y^2 = 6x with the point C(-1/2, 1) and a tangent touching it at P(3/2, 3)">

equation of tangent : $y = mx + \frac{3}{2m}$

if passes through $\left(-\frac{1}{2}, 1\right)$

$\Rightarrow m^2 + 2m - 3 = 0$

$\Rightarrow m = 1, -3$

point of contact in first quadrant $= \left(\frac{a}{m^2}, \frac{2a}{m}\right) = \left(\frac{3}{2}, 3\right)$

Length of tangent $PC = \sqrt{(3 - 1)^2 + \left(\frac{3}{2} + \frac{1}{2}\right)^2} = \sqrt{8} = 2\sqrt{2}$


---

## Q71 · Conic Sections · OK · PDF page 6

The locus of the mid point of the chords of the circle $C_1 : (x - 4)^2 + (y - 5)^2 = 4$ which subtend an angle $\theta_1$ at the centre of the circle $C_1$, is circle of radius $r_1$. If $\theta_1 = \frac{\pi}{3}$, $\theta_3 = \frac{2\pi}{3}$ and $r_1^2 = r_2^2 + r_3^2$ then $\theta_2$ is equal to

- **(A)** $\frac{\pi}{2}$ ✅
- **(B)** $\frac{\pi}{4}$
- **(C)** $\frac{\pi}{6}$
- **(D)** $\frac{3\pi}{4}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2023-01-24-s2-mat-q71/1.png" alt="Circle with centre C(4, 5) and a chord AB with mid point P(h, k)">

In $\Delta PCB$

$\cos\frac{\theta}{2} = \frac{PC}{2}$

$PC = 2\cos\frac{\theta}{2}$

$(h - 4)^2 + (k - 5)^2 = \left(2\cos\frac{\theta}{2}\right)^2$

$r_1 = 2\cos\frac{\pi}{6} = \sqrt{3}$

$r_3 = 2\cos\frac{\pi}{3} = 1$

$r_2 = 2\cos\frac{\theta_2}{2}$

Now, $r_1^2 = r_2^2 + r_3^2$

$3 = 4\cos^2\frac{\theta_2}{2} + 1$

$\cos^2\frac{\theta_2}{2} = \frac{1}{2}$

$\theta_2 = \frac{\pi}{2}$


---

## Q72 · Sets · OK · PDF page 6

Let p and q be two statements. Then $\sim(p \wedge (p \Rightarrow \sim q))$ is equivalent to-

- **(A)** $p \vee (p \wedge q)$
- **(B)** $(\sim p) \vee q$ ✅
- **(C)** $p \vee (p \wedge (\sim q))$
- **(D)** $p \vee ((\sim p) \wedge q)$

**Answer:** B

**Solution:**

$\sim p \vee \sim(p \rightarrow \sim q)$

$\Rightarrow \sim p \vee (p \wedge q)$

$\Rightarrow (\sim p \vee p) \wedge (\sim p \vee q)$

$\Rightarrow t \wedge (\sim p \vee q)$

$\Rightarrow \sim p \vee q$


---

## Q73 · Limits and Derivatives · OK · PDF page 7

If $f(x) = x^3 - x^2 f'(1) + x f''(2) - f'''(3)$, $x \in \mathbb{R}$ then

- **(A)** $2f(0) - f(1) + f(3) = f(2)$ ✅
- **(B)** $f(3) - f(2) = f(1)$
- **(C)** $3f(1) + f(2) = f(3)$
- **(D)** $f(1) + f(2) + f(3) = f(0)$

**Answer:** A

**Solution:**

$f(x) = x^3 - x^2 f'(1) + x f''(2) - f'''(3)$ ...(1)

$f'(x) = 3x^2 - 2x f'(1) + f''(2)$ ...(2)

$f''(x) = 6x - 2f'(1)$ ...(3)

$f'''(x) = 6 \Rightarrow f'''(3) = 6$

from (3) $\rightarrow f''(2) = 12 - 2f'(1)$ ...(4)

from (2) $\rightarrow f'(1) = 3(1)^2 - 2f'(1) + f''(2) \Rightarrow f''(2) = 3f'(1) - 3$ ...(5)

$\Rightarrow 12 - 2f'(1) = 3f'(1) - 3 \Rightarrow f'(1) = 3$

$f''(2) = 12 - 6 = 6$

$f(x) = x^3 - 3x^2 + 6x - 6$, $f(0) = -6$

$f(1) = -2$, $f(2) = 2$, $f(3) = 12$


---

## Q74 · Three Dimensional Geometry · OK · PDF page 7

Let the plane containing the line of intersection of the planes $P_1 : x + (\lambda + 4)y + z = 1$ and $P_2 : 2x + y + z = 2$ pass through the points $(0, 1, 0)$ and $(1, 0, 1)$. Then the distance of the point $(2\lambda, \lambda, -\lambda)$ from the plane $P_2$ is

- **(A)** $5\sqrt{6}$
- **(B)** $2\sqrt{6}$
- **(C)** $3\sqrt{6}$ ✅
- **(D)** $4\sqrt{6}$

**Answer:** C

> ⚠️ The question as printed breaks off after 'the distance of the point (2λ, λ, -λ)'; restored 'from the plane P2 is', the plane the solution uses. λ = -4 gives the point (-8, -4, 4) at distance 18/√6 = 3√6 from P2.

**Solution:**

Eq. of plane containing the line of intersection of planes is given by

$P_1 + kP_2 = 0$

$x + (\lambda + 4)y + z - 1 + k(2x + y + z - 2) = 0$

It passes through $(0, 1, 0)$ and $(1, 0, 1)$

$\lambda + 3 + k(1 - 2) = 0 \Rightarrow \lambda - k = -3$ ...(1)

And $(1 + 1 - 1) + k(2 + 1 - 2) = 0 \Rightarrow 1 + k = 0$

$\Rightarrow k = -1, \lambda = -4$

Now given point $(-8, -4, 4)$

Its distance from plane $P_2 = \left|\frac{-16 - 4 + 4 - 2}{\sqrt{6}}\right| = 3\sqrt{6}$


---

## Q75 · Statistics · OK · PDF page 7

Let the six numbers $a_1, a_2, a_3, a_4, a_5, a_6$ be in AP. and $a_1 + a_3 = 10$, If the mean of these six numbers is $\frac{19}{2}$ and their variance is $\sigma^2$, then $8\sigma^2$ is equal to .

- **(A)** 105
- **(B)** 210 ✅
- **(C)** 200
- **(D)** 220

**Answer:** B

**Solution:**

$\frac{\frac{6}{2}[2a + 5d]}{6} = \frac{19}{2}$

$2a + 5d = 19$ ...(i)

$a_1 + a_3 = 10$

$a + a + 2d = 10$

$2a + 2d = 10$ ...(ii)

from (i) & (ii)

$d = 3$

$a = 2$

Numbers are 2, 5, 8, 11, 14, 17

$\sigma^2 = \frac{2^2 + 5^2 + 8^2 + 11^2 + 14^2 + 17^2}{6} - \left(\frac{19}{2}\right)^2$

$= \frac{699}{6} - \left(\frac{19}{2}\right)^2 = \frac{233}{2} - \frac{361}{4}$

$\sigma^2 = \frac{466 - 361}{4} = \frac{105}{4}$

$\Rightarrow 8\sigma^2 = 210$


---

## Q76 · Binomial Theorem · OK · PDF page 8

If $({}^{30}C_1)^2 + 2({}^{30}C_2)^2 + 3({}^{30}C_3)^2 + \ldots\ldots + 30 \cdot ({}^{30}C_{30})^2 = \frac{\alpha\,60!}{30!\,30!}$ then $\alpha$ is equal to

- **(A)** 60
- **(B)** 10
- **(C)** 15 ✅
- **(D)** 30

**Answer:** C

**Solution:**

LHS $= \sum_{r=1}^{30} r \cdot ({}^{30}C_r)^2$

$= \sum_{r=1}^{30} r \cdot {}^{30}C_r \cdot {}^{30}C_r = \sum_{r=1}^{30} r \cdot \frac{30}{r} \cdot {}^{29}C_{r-1} \cdot {}^{30}C_r$

$= 30\sum_{r=1}^{30} {}^{29}C_{r-1} \cdot {}^{30}C_r$

$= 30 \times$ coefficient of $x^{29}$ in $(1 + x)^{59}$

$= 30 \times {}^{59}C_{29} \times \frac{60}{30} \times \frac{30}{60}$

$= \frac{900}{60} \times {}^{60}C_{30} = 15 \cdot {}^{60}C_{30}$

$\Rightarrow \alpha = 15$


---

## Q77 · Permutations and Combinations · OK · PDF page 9

The number of square matrices of order 5 with entries from the set $\lbrace 0, 1 \rbrace$, such that the sum of all the elements in each row is 1 and the sum of all the elements in each column is also 1, is

- **(A)** 225
- **(B)** 120 ✅
- **(C)** 125
- **(D)** 150

**Answer:** B

**Solution:**

Total number of matrices $= 5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 5! = 120$


---

## Q78 · Permutations and Combinations · OK · PDF page 9

The number of integers, greater than 7000 that can be formed, using the digits 3, 5, 6, 7, 8 without repetition, is

- **(A)** 168 ✅
- **(B)** 120
- **(C)** 220
- **(D)** 48

**Answer:** A

**Solution:**

Number can be 5 digits or 4 digits

5 digits numbers $= 5!$

4 digits numbers $= 2 \times 4 \times 3 \times 2 = 48$

Total numbers $= 120 + 48 = 168$


---

## Q79 · Determinants · OK · PDF page 9

Let A be a $3 \times 3$ matrix such that $|\text{adj}(\text{adj}(\text{adj}\,A))| = 12^4$. Then $|A^{-1}\,\text{adj}\,A|$ is equal to

- **(A)** 1
- **(B)** $\sqrt{6}$
- **(C)** 12
- **(D)** $2\sqrt{3}$ ✅

**Answer:** D

**Solution:**

$|\text{Adj}(\text{Adj}(\text{Adj}\,A))| = |\text{Adj}(\text{Adj}\,A)|^2 = |\text{Adj}\,A|^4$

$\Rightarrow |A|^8 = 12^4$

$\Rightarrow |A| = 12^{1/2}$

Now, $|A^{-1}\,\text{Adj}\,A| = |A^{-1}|\,|\text{Adj}\,A|$

$= \frac{1}{|A|}|A|^2 = |A| = 12^{1/2} = 2\sqrt{3}$


---

## Q80 · Determinants · OK · PDF page 9

If the system of equation

$x + 2y + 3z = 3$

$4x + 3y - 4z = 4$

$8x + 4y - \lambda z = 9 + \mu$

has infinitely many solution, then the ordered pair $(\lambda, \mu)$ is equal to:

- **(A)** $\left(\frac{72}{5}, -\frac{21}{5}\right)$ ✅
- **(B)** $\left(\frac{72}{5}, \frac{21}{5}\right)$
- **(C)** $\left(-\frac{72}{5}, -\frac{21}{5}\right)$
- **(D)** $\left(-\frac{72}{5}, \frac{21}{5}\right)$

**Answer:** A

> ⚠️ Option (1) is printed as (75/5, -21/5); restored to (72/5, -21/5), as the other options and the solution show. D = 5λ - 72 = 0 and D3 = -(5μ + 21) = 0 give λ = 72/5, μ = -21/5, and the third equation is then a combination of the first two.

**Solution:**

$D = \begin{vmatrix} 1 & 2 & 3 \\ 4 & 3 & -4 \\ 8 & 4 & -\lambda \end{vmatrix} = 0$

$\Rightarrow 5\lambda = 72 \Rightarrow \lambda = 72/5$.

and $D_3 = \begin{vmatrix} 1 & 2 & 3 \\ 4 & 3 & 4 \\ 8 & 4 & 9 + \mu \end{vmatrix} = 0$

$\Rightarrow 5\mu + 21 = 0$

$\mu = -21/5$.


---

## Q81 · Integrals · OK · PDF page 10

Let f be a differentiable function defined on $\left[0, \frac{\pi}{2}\right]$ such that $f(x) \gt 0$ and $f(x) + \int_0^x f(t)\sqrt{1 - (\log_e f(t))^2}\,dt = e$, $\forall x \in \left[0, \frac{\pi}{2}\right]$. Then $\left(6\log_e f\left(\frac{\pi}{6}\right)\right)^2$ is equal to.


**Answer:** 27 (± 0)

**Solution:**

$f(x) + \int_0^x f(t)\sqrt{1 - (\ell n f(t))^2}\,dt = e$; $\forall x \in \left[0, \frac{\pi}{2}\right]$

Differentiate on both side

$f'(x) + f(x)\sqrt{1 - (\ell n f(x))^2} = 0$

$\int \frac{f'(x)\,dx}{f(x)\sqrt{1 - (\ell n f(x))^2}} = -\int dx$

Let $\ell n f(x) = u$

$\frac{1}{f(x)} \cdot f'(x)\,dx = du$

$\int \frac{du}{\sqrt{1 - u^2}} = -\int dx$

$\sin^{-1}(\ell n f(x)) = -x + c$

put $x = 0$

$\sin^{-1}(\ell n f(0)) = 0 + c$

$\sin^{-1}(1) = c$

$c = \frac{\pi}{2}$

$\sin^{-1}(\ell n f(x)) = -x + \frac{\pi}{2}$

$\ell n(f(x)) = \sin\left(\frac{\pi}{2} - x\right) = \cos x$

$f(x) = e^{\cos x}$

$f\left(\frac{\pi}{6}\right) = e^{\frac{\sqrt{3}}{2}}$

Now $\left(6\ell n\,e^{\frac{\sqrt{3}}{2}}\right)^2 = \left(6 \times \frac{\sqrt{3}}{2}\right)^2 = 27$


---

## Q82 · Application of Integrals · OK · PDF page 11

If the area of the region bounded by the curves $y^2 - 2y = -x$, $x + y = 0$ is A, then 8A is equal to


**Answer:** 36 (± 0)

**Solution:**

<img src="images/jeemain-2023-01-24-s2-mat-q82/1.png" alt="Parabola y^2 - 2y = -x and the line y = -x meeting at the origin and at (-3, 3)">

$A = \int_0^3 \left[(2y - y^2) - (-y)\right]dy = \int_0^3 (3y - y^2)\,dy = \left[\frac{3y^2}{2} - \frac{y^3}{3}\right]_0^3$

$= \frac{3 \times 9}{2} - \frac{27}{3} = \frac{9}{2}$

So, $8A = 36$


---

## Q83 · Vector Algebra · OK · PDF page 11

Let $\vec{a} = \hat{i} + 2\hat{j} + \lambda\hat{k}$, $\vec{b} = 3\hat{i} - 5\hat{j} - \lambda\hat{k}$, $\vec{a} \cdot \vec{c} = 7$, $2\vec{b} \cdot \vec{c} + 43 = 0$, $\vec{a} \times \vec{c} = \vec{b} \times \vec{c}$. Then $|\vec{a} \cdot \vec{b}|$ is equal to


**Answer:** 8 (± 0)

**Solution:**

$\vec{a} = \hat{i} + 2\hat{j} + \lambda\hat{k}$, $\vec{b} = 3\hat{i} - 5\hat{j} - \lambda\hat{k}$, $\vec{a} \cdot \vec{c} = 7$

$2\vec{b} \cdot \vec{c} + 43 = 0$, $\vec{a} \times \vec{c} = \vec{b} \times \vec{c}$

$\vec{a} \times \vec{c} - \vec{b} \times \vec{c} = 0$

$(\vec{a} - \vec{b}) \times \vec{c} = 0$

$\Rightarrow \vec{a} - \vec{b} = \mu\vec{c}$

$\Rightarrow \vec{a} = \vec{b} + \mu\vec{c}$

Now $\vec{a} \cdot \vec{a} = \vec{a} \cdot \vec{b} + \mu\vec{a} \cdot \vec{c}$

$\Rightarrow 2\lambda^2 + 12 = 7\mu$ .....(1)

and $\vec{a} \cdot \vec{b} = \vec{b} \cdot \vec{b} + \mu\vec{b} \cdot \vec{c}$

$\frac{43\mu}{2} = 41 + 2\lambda^2$ ........(2)

From (1) and (2)

$\mu = 2, \lambda^2 = 1$

Now $\vec{a} \cdot \vec{b} = -7 - \lambda^2$

$= -7 - 1 = -8$

$|\vec{a} \cdot \vec{b}| = 8$


---

## Q84 · Relations and Functions · OK · PDF page 11

The minimum number of elements that must be added to the relation $R = \lbrace(a, b), (b, c), (b, d)\rbrace$ on the set $\lbrace a, b, c, d\rbrace$ so that it is an equivalence relation, is .


**Answer:** 13 (± 0)

**Solution:**

Reflexive : $(a, a), (b, b), (c, c), (d, d)$

Symmetric : $(b, a), (c, b), (d, b)$

Transitive : $(a, c), (a, d), (d, c)$, which need $(c, a), (d, a), (c, d)$

So 13 ordered pair


---

## Q85 · Straight Lines · OK · PDF page 12

The equation of the sides AB, BC and CA of triangle ABC are $2x + y = 0$, $x + py = 21a$, $(a \ne 0)$ and $x - y = 3$ respectively. Let $P(2, a)$ be the centroid of $\Delta ABC$. Then $(BC)^2$ is equal to


**Answer:** 122 (± 0)

**Solution:**

<img src="images/jeemain-2023-01-24-s2-mat-q85/1.png" alt="Triangle ABC with A(1, -2), B(beta, -2 beta), C(alpha, alpha - 3), centroid P(2, a)">

Now $\frac{1 + \alpha + \beta}{3} = 2$

$\alpha + \beta = 5$ ....(1)

and $\frac{-2 - 2\beta + \alpha - 3}{3} = a \Rightarrow \alpha - 2\beta = 3a + 5$ ........(2)

from (1) and (2) $\alpha = a + 5$, $\beta = -a$

$B(-a, 2a)$, $C(a + 5, a + 2)$

B and C lies on $x + py = 21a$

$-a + p(2a) = 21a \Rightarrow p = 11$

and $a + 5 + 11(a + 2) = 21a$

$\Rightarrow a = 3$

$B(-3, 6)$, $C(8, 5)$, $BC^2 = 122$


---

## Q86 · Binomial Theorem · OK · PDF page 12

Let the sum of coefficient of first three terms in the expansion of $\left(x - \frac{3}{x^2}\right)^n$, $x \ne 0$, $n \in \mathbb{N}$, be 376. Then the coefficient of $x^4$ is-


**Answer:** 405 (± 0)

**Solution:**

${}^nC_0 - {}^nC_1 \cdot 3 + {}^nC_2 \cdot 3^2 = 376$

$\Rightarrow n = 10$

Now $T_{r+1} = {}^{10}C_r \left(\frac{-3}{x^2}\right)^r (x)^{10-r}$

$= {}^{10}C_r (-3)^r x^{10-3r}$

For $x^4 \Rightarrow 10 - 3r = 4 \Rightarrow r = 2$

Coff. of $x^4 = {}^{10}C_2 (-3)^2 = 405$


---

## Q87 · Probability · OK · PDF page 12

Three urns A, B and C contain 4 Red, 6 black balls, 5 Red, 5 black and $\lambda$ red 4 black balls, respectively. One of the urns is selected at random and a ball is drawn. If the ball drawn is red and the probability that it is drawn from urn C is 0.4 then the square of the length of the side of the largest equilateral triangle, inscribed in the parabola $y^2 = \lambda x$ with one vertex at the vertex of the parabola.


**Answer:** 432 (± 0)

> ⚠️ The printed working uses 10 balls in urn C (probability terms with denominator 10), while the question prints 4 black balls in urn C. Both readings give λ = 6, so the answer is unchanged.

**Solution:**

Probability $= \frac{\frac{1}{3} \cdot \frac{\lambda}{10}}{\frac{1}{3} \cdot \frac{4}{10} + \frac{1}{3} \cdot \frac{5}{10} + \frac{1}{3} \cdot \frac{\lambda}{10}} = 0.4$

$\Rightarrow \frac{\lambda}{9 + \lambda} = \frac{2}{5} \Rightarrow 5\lambda = 18 + 2\lambda$

$\Rightarrow \lambda = 6$

Parabola $y^2 = 6x$

<img src="images/jeemain-2023-01-24-s2-mat-q87/1.png" alt="Parabola y^2 = 6x with an equilateral triangle OAB inscribed, vertex O at the origin, OA = a at 30 degrees to the axis">

Let side length of triangle be a

$\Rightarrow A(a\cos 30^\circ, a\sin 30^\circ)$ lies on $y^2 = 6x$

$\Rightarrow \left(\frac{a}{2}\right)^2 = 6\left(\frac{\sqrt{3}a}{2}\right) \Rightarrow \frac{a}{4} = 3\sqrt{3}$

$\Rightarrow a = 12\sqrt{3}$

$\Rightarrow a^2 = 432$


---

## Q88 · Three Dimensional Geometry · OK · PDF page 13

If the shortest distance between the lines $\frac{x + \sqrt{6}}{2} = \frac{y - \sqrt{6}}{3} = \frac{z - \sqrt{6}}{4}$ and $\frac{x - \lambda}{3} = \frac{y - 2\sqrt{6}}{4} = \frac{z + 2\sqrt{6}}{5}$ is 6, then the square of the sum of all possible values of $\lambda$ is


**Answer:** 384 (± 0)

> ⚠️ Restored the question to 'the shortest distance between the lines ... the square of the sum of all possible values of λ' (the source drops 'distance' and 'the sum of'); λ = 10√6 or -2√6, and (8√6)² = 384. The solution's last line said 'sum of square' and is corrected.

**Solution:**

$A(-\sqrt{6}, \sqrt{6}, \sqrt{6})$

$B(\lambda, 2\sqrt{6}, -2\sqrt{6})$

$\overrightarrow{AB} = (\lambda + \sqrt{6})\hat{i} + \sqrt{6}\hat{j} - 3\sqrt{6}\hat{k}$

$\vec{p} = 2\hat{i} + 3\hat{j} + 4\hat{k}$

$\vec{q} = 3\hat{i} + 4\hat{j} + 5\hat{k}$

$\vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 4 \\ 3 & 4 & 5 \end{vmatrix}$

$\vec{p} \times \vec{q} = -\hat{i} + 2\hat{j} - \hat{k}$

S.D. $= \left|\frac{\overrightarrow{AB} \cdot (\vec{p} \times \vec{q})}{|\vec{p} \times \vec{q}|}\right| = \frac{\left|-(\lambda + \sqrt{6}) + 2\sqrt{6} + 3\sqrt{6}\right|}{\sqrt{6}} = 6$

$\left|-\lambda + 4\sqrt{6}\right| = 6\sqrt{6}$

$\lambda - 4\sqrt{6} = \pm 6\sqrt{6}$

$\lambda = 10\sqrt{6}, -2\sqrt{6}$

Sum of all values of $\lambda = 8\sqrt{6}$

So, square of the sum of these values of $\lambda = (8\sqrt{6})^2 = 384$


---

## Q89 · Sequences and Series · OK · PDF page 14

If $\frac{1^3 + 2^3 + 3^3 + \ldots \text{up to n terms}}{1 \cdot 3 + 2 \cdot 5 + 3 \cdot 7 + \ldots\ldots \text{up to n terms}} = \frac{9}{5}$, then the value of n is


**Answer:** 5 (± 0)

**Solution:**

$= \frac{\left(\frac{n(n + 1)}{2}\right)^2}{\sum_{r=1}^{n} r(2r + 1)} = \frac{9}{5}$, $\frac{\left(\frac{n(n + 1)}{2}\right)^2}{2\sum_{r=1}^{n} r^2 + \sum_{r=1}^{n} r}$

$\Rightarrow \frac{\left(\frac{n(n + 1)}{2}\right)^2}{2\left(\frac{n(n + 1)(2n + 1)}{6}\right) + \left(\frac{n(n + 1)}{2}\right)} = \frac{9}{5}$

$\Rightarrow \frac{\left[\frac{n(n + 1)}{2}\right]^2}{\frac{n(n + 1)}{2}\left[\frac{2(2n + 1)}{3} + 1\right]} = \frac{9}{5}$

$\Rightarrow \frac{\left[\frac{n(n + 1)}{2}\right]}{\frac{4n + 5}{3}} = \frac{9}{5}$

$\Rightarrow 5n^2 - 19n - 30 = 0$

$\Rightarrow (5n + 6)(n - 5) = 0$

$\Rightarrow n = \frac{-6}{5}$, $n = 5$


---

## Q90 · Trigonometric Functions · OK · PDF page 14

Let $S = \lbrace\theta \in [0, 2\pi) : \tan(\pi\cos\theta) + \tan(\pi\sin\theta) = 0\rbrace$

Then $\sum_{\theta \in S} \sin^2\left(\theta + \frac{\pi}{4}\right)$ is equal to


**Answer:** 2 (± 0)

> ⚠️ The source prints the interval as [0, 2π) (half-open); the transcript had [0, 2π] and is corrected. S = {0, π/2, 3π/4, π, 3π/2, 7π/4}, and the sum is 4(1/2) + 2(0) = 2. No options are printed, so it is kept as a numeric question.

**Solution:**

$\tan(\pi\cos\theta) + \tan(\pi\sin\theta) = 0$

$\tan(\pi\cos\theta) = -\tan(\pi\sin\theta)$

$\tan(\pi\cos\theta) = \tan(-\pi\sin\theta)$

$\pi\cos\theta = n\pi - \pi\sin\theta$, $n \in I$

$\sin\theta + \cos\theta = n$

$\therefore \sin\theta + \cos\theta \in \left[-\sqrt{2}, \sqrt{2}\right]$

Then possible value of $n = -1, 0, 1$

Now $\sin\theta + \cos\theta = 1$: $\theta = 0, \frac{\pi}{2}$;

$\sin\theta + \cos\theta = 0$: $\tan\theta = -1$, $\theta = \frac{3\pi}{4}, \frac{7\pi}{4}$;

$\sin\theta + \cos\theta = -1$: $\theta = \frac{3\pi}{2}, \pi$

So, $\sum_{\theta \in S} \sin^2\left(\theta + \frac{\pi}{4}\right) = 4\left(\frac{1}{2}\right) + 2(0) = 2$
