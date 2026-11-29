# 8 Apr 2024 Shift 1 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-04-08-s1/careerpoint_que_1733315982.pdf`


---

## Q61 · Integrals · OK · PDF page 21

The value of $k \in \mathbb{N}$ for which the integral $I_n = \displaystyle\int_0^1 (1 - x^k)^n\,dx$, $n \in \mathbb{N}$, satisfies $147\,I_{20} = 148\,I_{21}$ is :

- **(A)** 10
- **(B)** 8
- **(C)** 14
- **(D)** 7 ✅

**Answer:** D

**Solution:**

$I_n = \displaystyle\int_0^1 (1 - x^k)^n \cdot 1\,dx$

$I_n = \left[(1 - x^k)^n \cdot x\right]_0^1 - nk\displaystyle\int_0^1 (1 - x^k)^{n-1} \cdot x^{k-1}\,dx$

$I_n = nk\displaystyle\int_0^1 \left[(1 - x^k)^n - (1 - x^k)^{n-1}\right]dx$

$I_n = nkI_n - nkI_{n-1}$

$\frac{I_n}{I_{n-1}} = \frac{nk}{nk + 1}$

$\frac{I_{21}}{I_{20}} = \frac{21k}{1 + 21k} = \frac{147}{148}$

$\Rightarrow k = 7$


---

## Q62 · Complex Numbers and Quadratic Equations · OK · PDF page 21

The sum of all the solutions of the equation

$(8)^{2x} - 16 \cdot (8)^x + 48 = 0$ is :

- **(A)** $1 + \log_6(8)$
- **(B)** $\log_8(6)$
- **(C)** $1 + \log_8(6)$ ✅
- **(D)** $\log_8(4)$

**Answer:** C

**Solution:**

$(8)^{2x} - 16 \cdot (8)^x + 48 = 0$

Put $8^x = t$

$t^2 - 16t + 48 = 0$

$\Rightarrow t = 4$ or $t = 12$

$\Rightarrow 8^x = 4$, $8^x = 12$

$\Rightarrow x = \log_8 4$, $x = \log_8 12$

Sum of solutions $= \log_8 4 + \log_8 12$

$= \log_8 48 = \log_8(6 \cdot 8)$

$= 1 + \log_8 6$


---

## Q63 · Conic Sections · OK · PDF page 21

Let the circles $C_1 : (x - \alpha)^2 + (y - \beta)^2 = r_1^2$ and $C_2 : (x - 8)^2 + \left(y - \frac{15}{2}\right)^2 = r_2^2$ touch each other externally at the point (6, 6). If the point (6, 6) divides the line segment joining the centres of the circles $C_1$ and $C_2$ internally in the ratio 2 : 1, then $(\alpha + \beta) + 4\left(r_1^2 + r_2^2\right)$ equals

- **(A)** 110
- **(B)** 130 ✅
- **(C)** 125
- **(D)** 145

**Answer:** B

**Solution:**

<img src="images/jeemain-2024-04-08-s1-mat-q63/1.png" alt="two circles touching externally at point P; the left circle has centre C1(alpha, beta) and radius r1, the right circle has centre C2(8, 15/2) and radius r2, and P lies on the line joining the centres">

P divides $C_1C_2$ in the ratio 2 : 1, with $C_1(\alpha, \beta)$, $P(6, 6)$, $C_2\left(8, \frac{15}{2}\right)$

$\because \frac{16 + \alpha}{3} = 6$ and $\frac{15 + \beta}{3} = 6$

$\Rightarrow (\alpha, \beta) \equiv (2, 3)$

Also, $C_1C_2 = r_1 + r_2$

$\Rightarrow \sqrt{(2 - 8)^2 + \left(3 - \frac{15}{2}\right)^2} = 2r_2 + r_2$

$\Rightarrow r_2 = \frac{5}{2} \Rightarrow r_1 = 2r_2 = 5$

$\therefore (\alpha + \beta) + 4\left(r_1^2 + r_2^2\right)$

$= 5 + 4\left(\frac{25}{4} + 25\right) = 130$


---

## Q64 · Three Dimensional Geometry · OK · PDF page 22

Let P(x, y, z) be a point in the first octant, whose projection in the xy-plane is the point Q. Let $OP = \gamma$; the angle between OQ and the positive x-axis be $\theta$; and the angle between OP and the positive z-axis be $\phi$, where O is the origin. Then the distance of P from the x-axis is :

- **(A)** $\gamma\sqrt{1 - \sin^2\phi\cos^2\theta}$ ✅
- **(B)** $\gamma\sqrt{1 + \cos^2\theta\sin^2\phi}$
- **(C)** $\gamma\sqrt{1 - \sin^2\theta\cos^2\phi}$
- **(D)** $\gamma\sqrt{1 + \cos^2\phi\sin^2\theta}$

**Answer:** A

**Solution:**

P(x, y, z), Q(x, y, 0); $x^2 + y^2 + z^2 = \gamma^2$

$\overrightarrow{OQ} = x\hat{i} + y\hat{j}$

$\cos\theta = \frac{x}{\sqrt{x^2 + y^2}}$

$\cos\phi = \frac{z}{\sqrt{x^2 + y^2 + z^2}}$

$\Rightarrow \sin^2\phi = \frac{x^2 + y^2}{x^2 + y^2 + z^2}$

Distance of P from x-axis $= \sqrt{y^2 + z^2}$

$\Rightarrow \sqrt{\gamma^2 - x^2} \Rightarrow \gamma\sqrt{1 - \frac{x^2}{\gamma^2}}$

$= \gamma\sqrt{1 - \cos^2\theta\sin^2\phi}$


---

## Q65 · Application of Derivatives · OK · PDF page 23

The number of critical points of the function $f(x) = (x - 2)^{2/3}(2x + 1)$ is :

- **(A)** 2 ✅
- **(B)** 0
- **(C)** 1
- **(D)** 3

**Answer:** A

**Solution:**

$f(x) = (x - 2)^{2/3}(2x + 1)$

$f'(x) = \frac{2}{3}(x - 2)^{-1/3}(2x + 1) + (x - 2)^{2/3}(2)$

$f'(x) = 2 \times \frac{(2x + 1) + (x - 2)}{3(x - 2)^{1/3}}$

$\frac{3x - 1}{(x - 2)^{1/3}} = 0$

Critical points $x = \frac{1}{3}$ and $x = 2$


---

## Q66 · Differential Equations · OK · PDF page 23

Let $f(x)$ be a positive function such that the area bounded by $y = f(x)$, $y = 0$ from $x = 0$ to $x = a \gt 0$ is $e^{-a} + 4a^2 + a - 1$. Then the differential equation, whose general solution is $y = c_1 f(x) + c_2$, where $c_1$ and $c_2$ are arbitrary constants, is :

- **(A)** $(8e^x - 1)\frac{d^2y}{dx^2} + \frac{dy}{dx} = 0$
- **(B)** $(8e^x + 1)\frac{d^2y}{dx^2} - \frac{dy}{dx} = 0$
- **(C)** $(8e^x + 1)\frac{d^2y}{dx^2} + \frac{dy}{dx} = 0$ ✅
- **(D)** $(8e^x - 1)\frac{d^2y}{dx^2} - \frac{dy}{dx} = 0$

**Answer:** C

**Solution:**

$\displaystyle\int_0^a f(x)\,dx = e^{-a} + 4a^2 + a - 1$

$f(a) = -e^{-a} + 8a + 1$

$f(x) = -e^{-x} + 8x + 1$

Now $y = C_1 f(x) + C_2$

$\frac{dy}{dx} = C_1 f'(x) = C_1\left(e^{-x} + 8\right)$ .....(1)

$\frac{d^2y}{dx^2} = -C_1 e^{-x} \Rightarrow -e^x\frac{d^2y}{dx^2} = C_1$

Put in equation (1)

$\frac{dy}{dx} = -e^x\frac{d^2y}{dx^2}\left(e^{-x} + 8\right)$

$(8e^x + 1)\frac{d^2y}{dx^2} + \frac{dy}{dx} = 0$


---

## Q67 · Application of Derivatives · OK · PDF page 23

Let $f(x) = 4\cos^3 x + 3\sqrt{3}\cos^2 x - 10$. The number of points of local maxima of f in interval $(0, 2\pi)$ is :

- **(A)** 1
- **(B)** 2 ✅
- **(C)** 3
- **(D)** 4

**Answer:** B

**Solution:**

$f(x) = 4\cos^3(x) + 3\sqrt{3}\cos^2(x) - 10$; $x \in (0, 2\pi)$

$\Rightarrow f'(x) = 12\cos^2 x[-\sin(x)] + 3\sqrt{3}(2\cos(x))[-\sin(x)]$

$\Rightarrow f'(x) = -6\sin(x)\cos(x)\left[2\cos(x) + \sqrt{3}\right]$

<img src="images/jeemain-2024-04-08-s1-mat-q67/1.png" alt="sign scheme of f'(x) on the number line from 0 to 2 pi, with sign changes at pi/2, 5 pi/6, pi, 7 pi/6 and 3 pi/2; the signs run minus, plus, minus, plus, minus, plus, minus">

Local maxima at $x = \frac{5\pi}{6}, \frac{7\pi}{6}$


---

## Q68 · Matrices · OK · PDF page 24

Let $A = \begin{bmatrix} 2 & a & 0 \\ 1 & 3 & 1 \\ 0 & 5 & b \end{bmatrix}$. If $A^3 = 4A^2 - A - 21I$, where I is the identity matrix of order $3 \times 3$, then $2a + 3b$ is equal to :

- **(A)** $-10$
- **(B)** $-13$ ✅
- **(C)** $-9$
- **(D)** $-12$

**Answer:** B

**Solution:**

$A^3 - 4A^2 + A + 21I = 0$

$\text{tr}(A) = 4 = 5 + b \Rightarrow b = -1$

$|A| = -21$

$-16 + a = -21 \Rightarrow a = -5$

$2a + 3b = -13$


---

## Q69 · Three Dimensional Geometry · OK · PDF page 24

If the shortest distance between the lines

$L_1 : \vec{r} = (2 + \lambda)\hat{i} + (1 - 3\lambda)\hat{j} + (3 + 4\lambda)\hat{k}$, $\lambda \in \mathbb{R}$

$L_2 : \vec{r} = 2(1 + \mu)\hat{i} + 3(1 + \mu)\hat{j} + (5 + \mu)\hat{k}$, $\mu \in \mathbb{R}$

is $\frac{m}{\sqrt{n}}$, where $\gcd(m, n) = 1$, then the value of $m + n$ equals.

- **(A)** 384
- **(B)** 387 ✅
- **(C)** 377
- **(D)** 390

**Answer:** B

> ⚠️ In the printed figure p × q is written as −15i + 7k; the working below it gives the correct −15i + 7j + 9k.

**Solution:**

<img src="images/jeemain-2024-04-08-s1-mat-q69/1.png" alt="two skew lines, the upper through A(2i+j+3k) with direction p = i - 3j + 4k and the lower through B(2i+3j+5k) with direction q = 2i + 3j + k, joined by their common perpendicular CD, with p x q worked out as -15i + 7j + 9k">

$\vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -3 & 4 \\ 2 & 3 & 1 \end{vmatrix} = -15\hat{i} + 7\hat{j} + 9\hat{k}$

Shortest distance $(CD) = \left|\frac{\overrightarrow{AB} \cdot \vec{p} \times \vec{q}}{|\vec{p} \times \vec{q}|}\right|$

$= \left|\frac{(0\hat{i} + 2\hat{j} + 2\hat{k}) \cdot (-15\hat{i} + 7\hat{j} + 9\hat{k})}{\sqrt{355}}\right|$

$= \frac{0 + 14 + 18}{\sqrt{355}} = \frac{32}{\sqrt{355}}$

$\therefore m + n = 32 + 355 = 387$


---

## Q70 · Probability · OK · PDF page 25

Let the sum of two positive integers be 24. If the probability, that their product is not less than $\frac{3}{4}$ times their greatest positive product, is $\frac{m}{n}$, where $\gcd(m, n) = 1$, then $n - m$ equals :

- **(A)** 9
- **(B)** 11
- **(C)** 8
- **(D)** 10 ✅

**Answer:** D

**Solution:**

$x + y = 24$, $x, y \in N$

AM $\geq$ GM $\Rightarrow xy \leq 144$

$xy \geq 108$

Favourable pairs of $(x, y)$ are

(13, 11), (12, 12), (14, 10), (15, 9), (16, 8), (17, 7), (18, 6), (6, 18), (7, 17), (8, 16), (9, 15), (10, 14), (11, 13)

i.e. 13 cases

Total choices for $x + y = 24$ is 23

Probability $= \frac{13}{23} = \frac{m}{n}$

$n - m = 10$


---

## Q71 · Trigonometric Functions · OK · PDF page 25

If $\sin x = -\frac{3}{5}$, where $\pi \lt x \lt \frac{3\pi}{2}$, then $80(\tan^2 x - \cos x)$ is equal to :

- **(A)** 109 ✅
- **(B)** 108
- **(C)** 18
- **(D)** 19

**Answer:** A

**Solution:**

$\sin x = \frac{-3}{5}$, $\pi \lt x \lt \frac{3\pi}{2}$

$\tan x = \frac{3}{4}$, $\cos x = -\frac{4}{5}$

$80(\tan^2 x - \cos x)$

$= 80\left(\frac{9}{16} + \frac{4}{5}\right) = 45 + 64 = 109$


---

## Q72 · Integrals · OK · PDF page 25

Let $I(x) = \displaystyle\int \frac{6}{\sin^2 x\,(1 - \cot x)^2}\,dx$. If $I(0) = 3$, then $I\left(\frac{\pi}{12}\right)$ is equal to :

- **(A)** $\sqrt{3}$
- **(B)** $3\sqrt{3}$ ✅
- **(C)** $6\sqrt{3}$
- **(D)** $2\sqrt{3}$

**Answer:** B

**Solution:**

$I(x) = \displaystyle\int \frac{6\,dx}{\sin^2 x\,(1 - \cot x)^2} = \displaystyle\int \frac{6\,\text{cosec}^2 x\,dx}{(1 - \cot x)^2}$

Put $1 - \cot x = t$

$\text{cosec}^2 x\,dx = dt$

$I = \displaystyle\int \frac{6\,dt}{t^2} = \frac{-6}{t} + c$

$I(x) = \frac{-6}{1 - \cot x} + c$, $c = 3$

$I(x) = 3 - \frac{6}{1 - \cot x}$, $I\left(\frac{\pi}{12}\right) = 3 - \frac{6}{1 - (2 + \sqrt{3})}$

$I\left(\frac{\pi}{12}\right) = 3 + \frac{6}{\sqrt{3} + 1} = 3 + \frac{6(\sqrt{3} - 1)}{2} = 3\sqrt{3}$


---

## Q73 · Straight Lines · OK · PDF page 26

The equations of two sides AB and AC of a triangle ABC are $4x + y = 14$ and $3x - 2y = 5$, respectively. The point $\left(2, -\frac{4}{3}\right)$ divides the third side BC internally in the ratio 2 : 1. The equation of the side BC is :

- **(A)** $x - 6y - 10 = 0$
- **(B)** $x - 3y - 6 = 0$
- **(C)** $x + 3y + 2 = 0$ ✅
- **(D)** $x + 6y + 6 = 0$

**Answer:** C

**Solution:**

<img src="images/jeemain-2024-04-08-s1-mat-q73/1.png" alt="triangle ABC with A at the top, side AB on the line 4x + y = 14, side AC on the line 3x - 2y = 5, B(x1, 14 - 4x1) at the bottom left, C(x2, (3x2 - 5)/2) at the bottom right, and the point P(2, -4/3) on BC dividing it in the ratio 2 : 1">

$\frac{2x_2 + x_1}{3} = 2$, $\frac{2\left(\frac{3x_2 - 5}{2}\right) + (14 - 4x_1)}{3} = \frac{-4}{3}$

$2x_2 + x_1 = 6$, $3x_2 - 4x_1 = -13$

$x_2 = 1$, $x_1 = 4$

So, $C(1, -1)$, $B(4, -2)$

$m = \frac{-1}{3}$

Equation of BC : $y + 1 = \frac{-1}{3}(x - 1)$

$3y + 3 = -x + 1$

$x + 3y + 2 = 0$


---

## Q74 · Relations and Functions · OK · PDF page 26

Let [t] be the greatest integer less than or equal to t. Let A be the set of all prime factors of 2310 and $f : A \to \mathbb{Z}$ be the function $f(x) = \left[\log_2\left(x^2 + \left[\frac{x^3}{5}\right]\right)\right]$. The number of one to one functions from A to the range of f is :

- **(A)** 20
- **(B)** 120 ✅
- **(C)** 25
- **(D)** 24

**Answer:** B

**Solution:**

$N = 2310 = 231 \times 10$

$= 3 \times 11 \times 7 \times 2 \times 5$

$A = \{2, 3, 5, 7, 11\}$

$f(x) = \left[\log_2\left(x^2 + \left[\frac{x^3}{5}\right]\right)\right]$

$f(2) = [\log_2(5)] = 2$

$f(3) = [\log_2(14)] = 3$

$f(5) = [\log_2(25 + 25)] = 5$

$f(7) = [\log_2(117)] = 6$

$f(11) = [\log_2(387)] = 8$

Range of $f : B = \{2, 3, 5, 6, 8\}$

No. of one-one functions $= 5! = 120$


---

## Q75 · Complex Numbers and Quadratic Equations · OK · PDF page 27

Let z be a complex number such that $|z + 2| = 1$ and $\text{Im}\left(\frac{z + 1}{z + 2}\right) = \frac{1}{5}$. Then the value of $\left|\text{Re}\left(\overline{z + 2}\right)\right|$ is :

- **(A)** $\frac{\sqrt{6}}{5}$
- **(B)** $\frac{1 + \sqrt{6}}{5}$
- **(C)** $\frac{24}{5}$
- **(D)** $\frac{2\sqrt{6}}{5}$ ✅

**Answer:** D

**Solution:**

$|z + 2| = 1$, $\text{Im}\left(\frac{z + 1}{z + 2}\right) = \frac{1}{5}$

Let $z + 2 = \cos\theta + i\sin\theta$

$\frac{1}{z + 2} = \cos\theta - i\sin\theta$

$\Rightarrow \frac{z + 1}{z + 2} = 1 - \frac{1}{z + 2} = 1 - (\cos\theta - i\sin\theta)$

$= (1 - \cos\theta) + i\sin\theta$

$\text{Im}\left(\frac{z + 1}{z + 2}\right) = \sin\theta$, $\sin\theta = \frac{1}{5}$

$\cos\theta = \pm\sqrt{1 - \frac{1}{25}} = \pm\frac{2\sqrt{6}}{5}$

$\left|\text{Re}\left(\overline{z + 2}\right)\right| = \frac{2\sqrt{6}}{5}$


---

## Q76 · Complex Numbers and Quadratic Equations · NEEDS_REVIEW · PDF page 27

If the set $R = \{(a, b) ; a + 5b = 42,\ a, b \in \mathbb{N}\}$ has m elements and $\displaystyle\sum_{n=1}^{m}\left(1 + i^{n!}\right) = x + iy$, where $i = \sqrt{-1}$, then the value of $m + x + y$ is :

- **(A)** 8
- **(B)** 12 ✅
- **(C)** 4
- **(D)** 5

**Answer:** B

> ⚠️ The question has $1 + i^{n!}$ but the solution works with $1 - i^{n!}$, and the printed working has slips too. With the sign as printed in the question the sum is 11 + i and m + x + y = 20, which is not an option; the key (B, 12) matches only the solution's sign.

**Solution:**

$a + 5b = 42$, $a, b \in \mathbb{N}$

$a = 42 - 5b$, $b = 1, a = 37$

$b = 2, a = 32$

$b = 3, a = 27$

$\vdots$

$b = 8, a = 2$

R has \"8\" elements $\Rightarrow m = 8$

$\displaystyle\sum_{n=1}^{m}\left(1 - i^{n!}\right) = x + iy$

for $n \geq 4$, $i^{n!} = 1$

$\Rightarrow (1 - i) + \left(1 - i^{2!}\right) + \left(1 - i^{3!}\right)$

$= 1 - i + 2 + 1 + 1$

$= 5 - i = x + iy$

$m + x + y = 8 + 5 - 1 = 12$


---

## Q77 · Application of Derivatives · OK · PDF page 28

For the function $f(x) = (\cos x) - x + 1$, $x \in \mathbb{R}$, between the following two statements

(S1) $f(x) = 0$ for only one value of x in $[0, \pi]$.

(S2) $f(x)$ is decreasing in $\left[0, \frac{\pi}{2}\right]$ and increasing in $\left[\frac{\pi}{2}, \pi\right]$.

- **(A)** Both (S1) and (S2) are correct
- **(B)** Only (S1) is correct ✅
- **(C)** Both (S1) and (S2) are incorrect
- **(D)** Only (S2) is correct

**Answer:** B

**Solution:**

$f(x) = \cos x - x + 1$

$f'(x) = -\sin x - 1$

f is decreasing $\forall\, x \in \mathbb{R}$

$f(x) = 0$

$f(0) = 2$, $f(\pi) = -\pi$

f is strictly decreasing in $[0, \pi]$ and $f(0) \cdot f(\pi) \lt 0$

$\Rightarrow$ only one solution of $f(x) = 0$

$S_1$ is correct and $S_2$ is incorrect.


---

## Q78 · Vector Algebra · OK · PDF page 28

The set of all $\alpha$, for which the vector $\vec{a} = \alpha t\hat{i} + 6\hat{j} - 3\hat{k}$ and $\vec{b} = t\hat{i} - 2\hat{j} - 2\alpha t\hat{k}$ are inclined at an obtuse angle for all $t \in \mathbb{R}$ is :

- **(A)** $[0, 1)$
- **(B)** $(-2, 0]$
- **(C)** $\left(-\frac{4}{3}, 0\right]$ ✅
- **(D)** $\left(-\frac{4}{3}, 1\right)$

**Answer:** C

**Solution:**

$\vec{a} = \alpha t\hat{i} + 6\hat{j} - 3\hat{k}$

$\vec{b} = t\hat{i} - 2\hat{j} - 2\alpha t\hat{k}$

so $\vec{a} \cdot \vec{b} \lt 0$, $\forall\, t \in \mathbb{R}$

$\alpha t^2 - 12 + 6\alpha t \lt 0$

$\alpha t^2 + 6\alpha t - 12 \lt 0$, $\forall\, t \in \mathbb{R}$

$\alpha \lt 0$, and $D \lt 0$

$36\alpha^2 + 48\alpha \lt 0$

$12\alpha(3\alpha + 4) \lt 0$

$\frac{-4}{3} \lt \alpha \lt 0$

also for $\alpha = 0$, $\vec{a} \cdot \vec{b} \lt 0$

Hence $\alpha \in \left(\frac{-4}{3}, 0\right]$


---

## Q79 · Differential Equations · OK · PDF page 28

Let $y = y(x)$ be the solution of the differential equation $\left(1 + y^2\right)e^{\tan x}\,dx + \cos^2 x\left(1 + e^{2\tan x}\right)dy = 0$, $y(0) = 1$. Then $y\left(\frac{\pi}{4}\right)$ is equal to :

- **(A)** $\frac{2}{e}$
- **(B)** $\frac{1}{e^2}$
- **(C)** $\frac{1}{e}$ ✅
- **(D)** $\frac{2}{e^2}$

**Answer:** C

**Solution:**

$\left(1 + y^2\right)e^{\tan x}\,dx + \cos^2 x\left(1 + e^{2\tan x}\right)dy = 0$

$\displaystyle\int \frac{\sec^2 x\,e^{\tan x}}{1 + e^{2\tan x}}\,dx + \int \frac{dy}{1 + y^2} = C$

$\Rightarrow \tan^{-1}\left(e^{\tan x}\right) + \tan^{-1} y = C$

for $x = 0, y = 1$, $\tan^{-1}(1) + \tan^{-1} 1 = C$

$C = \frac{\pi}{2}$

$\tan^{-1}\left(e^{\tan x}\right) + \tan^{-1} y = \frac{\pi}{2}$

Put $x = \frac{\pi}{4}$, $\tan^{-1} e + \tan^{-1} y = \frac{\pi}{2}$

$\tan^{-1} y = \cot^{-1} e$

$y = \frac{1}{e}$


---

## Q80 · Conic Sections · OK · PDF page 29

Let $H : \frac{-x^2}{a^2} + \frac{y^2}{b^2} = 1$ be the hyperbola, whose eccentricity is $\sqrt{3}$ and the length of the latus rectum is $4\sqrt{3}$. Suppose the point $(\alpha, 6)$, $\alpha \gt 0$ lies on H. If $\beta$ is the product of the focal distances of the point $(\alpha, 6)$, then $\alpha^2 + \beta$ is equal to :

- **(A)** 170
- **(B)** 171 ✅
- **(C)** 169
- **(D)** 172

**Answer:** B

**Solution:**

$H : \frac{y^2}{b^2} - \frac{x^2}{a^2} = 1$, $e = \sqrt{3}$

$e = \sqrt{1 + \frac{a^2}{b^2}} = \sqrt{3} \Rightarrow \frac{a^2}{b^2} = 2$

$a^2 = 2b^2$

length of L.R. $= \frac{2a^2}{b} = 4\sqrt{3}$

$a = \sqrt{6}$

$P(\alpha, 6)$ lie on $\frac{y^2}{3} - \frac{x^2}{6} = 1$

$12 - \frac{\alpha^2}{6} = 1 \Rightarrow \alpha^2 = 66$

Foci $= (0, \pm be) = (0, 3)$ and $(0, -3)$

Let $d_1$ and $d_2$ be focal distances of $P(\alpha, 6)$

$d_1 = \sqrt{\alpha^2 + (6 + be)^2}$, $d_2 = \sqrt{\alpha^2 + (6 - be)^2}$

$d_1 = \sqrt{66 + 81}$, $d_2 = \sqrt{66 + 9}$

$\beta = d_1 d_2 = \sqrt{147 \times 75} = 105$

$\alpha^2 + \beta = 66 + 105 = 171$


---

## Q81 · Matrices · OK · PDF page 30

Let $A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}$. If the sum of the diagonal elements of $A^{13}$ is $3^n$, then n is equal to \_\_\_\_\_\_.


**Answer:** 7 (± 0)

> ⚠️ The printed working computes powers only up to $A^7$ (and writes its last matrix as $\begin{bmatrix} 3^6 \times 2 & -27^2 \\ 27^2 & 3^6 \end{bmatrix}$) and then reads off $3^7$; it never reaches $A^{13}$. The key n = 7 is nevertheless correct.

**Solution:**

$A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}$

$A^2 = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}\begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 3 & -3 \\ 3 & 0 \end{bmatrix}$

$A^3 = \begin{bmatrix} 3 & -3 \\ 3 & 0 \end{bmatrix}\begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 3 & -6 \\ 6 & -3 \end{bmatrix}$

$A^4 = \begin{bmatrix} 3 & -6 \\ 6 & -3 \end{bmatrix}\begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -9 \\ 9 & -9 \end{bmatrix}$

$A^5 = \begin{bmatrix} 0 & -9 \\ 9 & -9 \end{bmatrix}\begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} -9 & -9 \\ 9 & -18 \end{bmatrix}$

$A^6 = \begin{bmatrix} -9 & -9 \\ 9 & -18 \end{bmatrix}\begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} -27 & 0 \\ 0 & -27 \end{bmatrix}$

$A^7 = \begin{bmatrix} -27 & 0 \\ 0 & -27 \end{bmatrix}\begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} -54 & 27 \\ -27 & -27 \end{bmatrix}$

$3^7 = 3^n \Rightarrow n = 7$


---

## Q82 · Straight Lines · OK · PDF page 30

If the orthocentre of the triangle formed by the lines $2x + 3y - 1 = 0$, $x + 2y - 1 = 0$ and $ax + by - 1 = 0$, is the centroid of another triangle, whose circumcentre and orthocentre respectively are (3, 4) and $(-6, -8)$, then the value of $|a - b|$ is \_\_\_\_\_\_.


**Answer:** 16 (± 0)

> ⚠️ The printed working is sketchy: it jumps from the altitude condition to the third vertex without stating the step (the vertex of the first triangle lies on the line through the centroid and the given vertex), and the figure labels G as (6, 6) where the working has (0, 0). The key 16 agrees with the printed final values a = −8, b = 8.

**Solution:**

$2x + 3y - 1 = 0$

$x + 2y - 1 = 0$

$ax + by - 1 = 0$

The centroid G divides the line joining the orthocentre $H(-6, -8)$ and the circumcentre $O(3, 4)$ in the ratio 2 : 1

$G = \left(\frac{6 - 6}{3}, \frac{8 - 8}{3}\right) = (0, 0)$

The lines $2x + 3y - 1 = 0$ and $x + 2y - 1 = 0$ meet at $(-1, 1)$, and the orthocentre $(0, 0)$ lies on the altitude from $(-1, 1)$; the side $x + 2y - 1 = 0$ has $m = -\frac{1}{2}$

$ax + by - 1 = 0$

$\left(\frac{1 - 0}{-1 - 0}\right)\left(\frac{-a}{b}\right) = -1$

$\Rightarrow -a = b$

$\Rightarrow ax - ay - 1 = 0$

$ax - a\left(1 - \frac{2x}{3}\right) - 1$

$x\left(a + \frac{2a}{3}\right) = \frac{a}{3}$

$x = \frac{a + 3}{5a}$

$2\left(\frac{a + 3}{5a}\right) + 3y - 1 = 0$

$y = \frac{1 - \frac{2a + 6}{5a}}{3} = \frac{3a - 6}{3 \times 5a}$

$y = \frac{a - 2}{5a}$

$\frac{\left(\frac{a - 2}{5a}\right)}{\left(\frac{a + 3}{5a}\right)} = 2 \Rightarrow a - 2 = 2a + 6$

$a = -8$

$b = 8$

$-8x + 8y - 1 = 0$

$|a - b| = 16$


---

## Q83 · Probability · OK · PDF page 31

Three balls are drawn at random from a bag containing 5 blue and 4 yellow balls. Let the random variables X and Y respectively denote the number of blue and yellow balls. If $\bar{X}$ and $\bar{Y}$ are the means of X and Y respectively, then $7\bar{X} + 4\bar{Y}$ is equal to \_\_\_\_\_\_.


**Answer:** 17 (± 0)

> ⚠️ The printed working stops at 35/3 and 16/3; their sum is 17, the key. The printed table for X lists the numerators correctly but the arithmetic is abbreviated.

**Solution:**

For X (blue balls), the probabilities are

$P(X = 0) = \frac{{}^5C_0 \cdot {}^4C_3}{{}^9C_3}$, $P(X = 1) = \frac{{}^5C_1 \cdot {}^4C_2}{{}^9C_3}$, $P(X = 2) = \frac{{}^5C_2 \cdot {}^4C_1}{{}^9C_3}$, $P(X = 3) = \frac{{}^5C_3 \cdot {}^4C_0}{{}^9C_3}$, and $P(X = 4) = P(X = 5) = 0$

$7\bar{X} = \frac{{}^5C_1\,{}^4C_2 + {}^5C_2 \cdot {}^4C_1 \times 2 + {}^5C_3 \cdot {}^4C_0 \times 3}{{}^9C_3} \times 7$

$= \frac{30 + 80 + 30}{84} \times 7$

$= \frac{140}{12} = \frac{70}{6} = \frac{35}{3}$

For Y (yellow balls), the numerators are ${}^5C_2\,{}^4C_1$ for 1, ${}^5C_1\,{}^4C_2$ for 2, ${}^5C_0\,{}^4C_3$ for 3, and 0 for 4

$4\bar{Y} = \frac{40 + 60 + 12}{84} \times 4 = \frac{112}{21} = \frac{16}{3}$


---

## Q84 · Permutations and Combinations · OK · PDF page 32

The number of 3-digit numbers, formed using the digits 2, 3, 4, 5 and 7, when the repetition of digits is not allowed, and which are not divisible by 3, is equal to \_\_\_\_\_\_.


**Answer:** 36 (± 0)

**Solution:**

2, 3, 4, 5, 7

total number of three digit numbers not divisible by 3 will be formed by using the digits

(4, 5, 7)

(3, 4, 7)

(2, 5, 7)

(2, 4, 7)

(2, 4, 5)

(2, 3, 5)

number of ways $= 6 \times 3! = 36$


---

## Q85 · Sequences and Series · OK · PDF page 32

Let the positive integers be written in the form :

<img src="images/jeemain-2024-04-08-s1-mat-q85/1.png" alt="positive integers arranged in a triangle: 1 in the first row, 2 3 in the second, 4 5 6 in the third, 7 8 9 10 in the fourth, continuing with dots">

If the $k^{th}$ row contains exactly k numbers for every natural number k, then the row in which the number 5310 will be, is \_\_\_\_\_\_.


**Answer:** 103 (± 0)

> ⚠️ The printed working (the first number of each row, $T_n = 1 + \frac{n(n-1)}{2}$, with the “1 +” written twice in one line) is loosely written; it shows 5310 lies between the first numbers of rows 103 (5254) and 104 (5357), so the row is 103, as keyed.

**Solution:**

$S = 1 + 2 + 4 + 7 + \ldots + T_n$

$S = 1 + 2 + 4 + \ldots$

$T_n = 1 + 1 + 2 + 3 + \ldots + (T_n - T_{n-1})$

$T_n = 1 + \left(\frac{n - 1}{2}\right)[2 + (n - 2) \times 1]$

$T_n = 1 + 1 + \frac{n(n - 1)}{2}$

$n = 100$: $T_n = 1 + \frac{100 \times 99}{2} = 4950 + 1$

$n = 101$: $T_n = 1 + \frac{101 \times 100}{2} = 5050 + 1 = 5051$

$n = 102$: $T_n = 1 + \frac{102 \times 101}{2} = 5151 + 1 = 5152$

$n = 103$: $T_n = 1 + \frac{103 \times 102}{2} = 5254$

$n = 104$: $T_n = 1 + \frac{104 \times 103}{2} = 5357$


---

## Q86 · Trigonometric Functions · OK · PDF page 32

If the range of $f(\theta) = \frac{\sin^4\theta + 3\cos^2\theta}{\sin^4\theta + \cos^2\theta}$, $\theta \in \mathbb{R}$ is $[\alpha, \beta]$, then the sum of the infinite G.P., whose first term is 64 and the common ratio is $\frac{\alpha}{\beta}$, is equal to \_\_\_\_\_\_.


**Answer:** 96 (± 0)

**Solution:**

$f(\theta) = \frac{\sin^4\theta + 3\cos^2\theta}{\sin^4\theta + \cos^2\theta}$

$f(\theta) = 1 + \frac{2\cos^2\theta}{\sin^4\theta + \cos^2\theta}$

$f(\theta) = \frac{2\cos^2\theta}{\cos^4\theta - \cos^2\theta + 1} + 1$

$f(\theta) = \frac{2}{\cos^2\theta + \sec^2\theta - 1} + 1$

$f(\theta)|_{\min.} = 1$

$f(\theta)|_{\max.} = 3$

$S = \frac{64}{1 - 1/3} = 96$


---

## Q87 · Binomial Theorem · OK · PDF page 33

Let $\alpha = \displaystyle\sum_{r=0}^{n}\left(4r^2 + 2r + 1\right){}^nC_r$ and $\beta = \left(\displaystyle\sum_{r=0}^{n}\frac{{}^nC_r}{r + 1}\right) + \frac{1}{n + 1}$. If $140 \lt \frac{2\alpha}{\beta} \lt 281$, then the value of n is \_\_\_\_\_\_.


**Answer:** 5 (± 0)

> ⚠️ The printed working is abbreviated and has some slips in the intermediate sums (for example $\alpha = 2n(n+1)^2$ is stated without the factor $2^{n-2}$ being simplified); the final key n = 5 is consistent with $2\alpha/\beta = (n+1)^3$.

**Solution:**

$\alpha = \displaystyle\sum_{r=0}^{n}\left(4r^2 + 2r + 1\right) \cdot {}^nC_r$

$\alpha = 4\displaystyle\sum_{r=0}^{n} r^2 \cdot \frac{n}{r} \cdot {}^{n-1}C_{r-1} + 2\sum_{r=0}^{n} r \cdot \frac{n}{r} \cdot {}^{n-1}C_{r-1} + \sum_{r=0}^{n} {}^nC_r = 4n\sum_{r=0}^{n} {}^{n-1}C_{r-1} + 2n\sum_{r=0}^{n} {}^{n-1}C_{r-1} + \sum_{r=0}^{n} {}^nC_r$

$\alpha = 4n(n - 1) \cdot 2^{n-2} + 4n \cdot 2^{n-1} + 2n \cdot 2^{n-1} + 2^n$

$\alpha = 2^{n-2}[4n(n - 1) + 8n + 4n + 4]$

$\alpha = 2^{n-2}\left[4n^2 + 8n + 4\right]$

$\alpha = 2n(n + 1)^2$

$\beta = \displaystyle\sum_{r=0}^{n}\frac{{}^nC_r}{r + 1} + \frac{1}{n + 1}$

$= \displaystyle\sum_{r=0}^{n}\frac{{}^{n+1}C_{r+1}}{n + 1} + \frac{1}{n + 1}$

$= \frac{1}{n + 1}\left(1 + {}^{n+1}C_1 + \ldots + {}^{n+1}C_{n+1}\right)$

$= \frac{2^{n+1}}{n + 1}$

$\frac{2\alpha}{\beta} = \frac{2^{n+1}(n + 1)^2}{2^{n+1}} \cdot (n + 1) = (n + 1)^3$

$140 \lt (n + 1)^3 \lt 281$

$n = 4 \Rightarrow (n + 1)^3 = 125$

$n = 5 \Rightarrow (n + 1)^3 = 216$

$n = 6 \Rightarrow (n + 1)^3 = 343$

$\therefore n = 5$


---

## Q88 · Vector Algebra · OK · PDF page 34

Let $\vec{a} = 9\hat{i} - 13\hat{j} + 25\hat{k}$, $\vec{b} = 3\hat{i} + 7\hat{j} - 13\hat{k}$ and $\vec{c} = 17\hat{i} - 2\hat{j} + \hat{k}$ be three given vectors. If $\vec{r}$ is a vector such that $\vec{r} \times \vec{a} = (\vec{b} + \vec{c}) \times \vec{a}$ and $\vec{r} \cdot (\vec{b} - \vec{c}) = 0$, then $\frac{\left|593\vec{r} + 67\vec{a}\right|^2}{(593)^2}$ is equal to \_\_\_\_\_\_ .


**Answer:** 569 (± 0)

**Solution:**

$\vec{a} = 9\hat{i} - 13\hat{j} + 25\hat{k}$

$\vec{b} = 3\hat{i} + 7\hat{j} - 13\hat{k}$

$\vec{c} = 17\hat{i} - 2\hat{j} + \hat{k}$

$\vec{b} + \vec{c} = 20\hat{i} + 5\hat{j} - 12\hat{k}$

$\vec{b} - \vec{c} = -14\hat{i} + 9\hat{j} - 14\hat{k}$

$(\vec{r} - (\vec{b} + \vec{c})) \times \vec{a} = 0$

$\vec{r} - (\vec{b} + \vec{c}) = \lambda\vec{a}$

$\vec{r} = \lambda\vec{a} + \vec{b} + \vec{c}$

But $\vec{r} \cdot (\vec{b} - \vec{c}) = 0$

$\Rightarrow (\lambda\vec{a} + \vec{b} + \vec{c}) \cdot (\vec{b} - \vec{c}) = 0$

$\Rightarrow \lambda\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{b} + \vec{c} \cdot \vec{b} - \lambda\vec{a} \cdot \vec{c} - \vec{b} \cdot \vec{c} - \vec{c} \cdot \vec{c} = 0$

$\lambda = \frac{\vec{c} \cdot \vec{c} - \vec{b} \cdot \vec{b}}{\vec{a} \cdot \vec{b} - \vec{a} \cdot \vec{c}} = \frac{294 - 227}{-389 - 204} = \frac{67}{-593}$

$\therefore \vec{r} = \vec{b} + \vec{c} - \frac{67}{593}\vec{a}$

$\Rightarrow 593\vec{r} + 67\vec{a} = 593(\vec{b} + \vec{c})$

$\Rightarrow |\vec{b} + \vec{c}|^2 = 569$


---

## Q89 · Application of Integrals · OK · PDF page 34

Let the area of the region enclosed by the curve $y = \min\{\sin x, \cos x\}$ and the x-axis between $x = -\pi$ to $x = \pi$ be A. Then $A^2$ is equal to \_\_\_\_\_\_.


**Answer:** 16 (± 0)

> ⚠️ The printed working lists only some of the pieces of the area (it omits the pieces from $-3\pi/4$ to 0 and from $\pi/2$ to $\pi$) before stating A = 4; the key A = 4 (so $A^2 = 16$) is correct.

**Solution:**

$y = \min\{\sin x, \cos x\}$

x-axis, $x = -\pi$, $x = \pi$

<img src="images/jeemain-2024-04-08-s1-mat-q89/1.png" alt="graph of y = min{sin x, cos x} from x = -pi to x = pi, drawn with a hatched curve; the region between the curve and the x-axis is shaded and labelled (2) on the left and (1) on the right">

$\displaystyle\int_0^{\pi/4}\sin x = (\cos x)_{\pi/4}^{0} = 1 - \frac{1}{\sqrt{2}}$

$\displaystyle\int_{-\pi}^{-3\pi/4}(\sin x - \cos x) = (-\cos x - \sin x)_{-\pi}^{-3\pi/4}$

$= (\cos x + \sin x)_{-3\pi/4}^{-\pi}$

$= (-1 + 0) - \left(-\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}}\right)$

$= -1 + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}$

$\displaystyle\int_{\pi/4}^{\pi/2}\cos x\,dx = (\sin x)_{\pi/4}^{\pi/2} = 1 - \frac{1}{\sqrt{2}}$

$A = 4$

$A^2 = 16$


---

## Q90 · Limits and Derivatives · OK · PDF page 35

The value of $\displaystyle\lim_{x \to 0} 2\left(\frac{1 - \cos x\sqrt{\cos 2x}\sqrt[3]{\cos 3x}\cdots\cdots\sqrt[10]{\cos 10x}}{x^2}\right)$ is \_\_\_\_\_\_ .


**Answer:** 55 (± 0)

**Solution:**

$\displaystyle\lim_{x \to 0} 2\left(\frac{1 - \left(1 - \frac{x^2}{2!}\right)\left(1 - \frac{4x^2}{2!}\right)\left(1 - \frac{9x^2}{2!}\right)\cdots\left(1 - \frac{100x^2}{2!}\right)}{x^2}\right)$

By expansion

$\displaystyle\lim_{x \to 0} 2\left(\frac{1 - \left(1 - \frac{x^2}{2}\right)\left(1 - \frac{1}{2}\cdot\frac{4x^2}{2}\right)\left(1 - \frac{1}{3}\cdot\frac{9x^2}{2}\right)\cdots\left(1 - \frac{1}{10}\cdot\frac{100x^2}{2}\right)}{x^2}\right)$

$\displaystyle\lim_{x \to 0} 2\left(\frac{1 - \left(1 - \frac{x^2}{2}\right)\left(1 - \frac{2x^2}{2}\right)\left(1 - \frac{3x^2}{2}\right)\cdots\left(1 - \frac{10x^2}{2}\right)}{x^2}\right)$

$\displaystyle\lim_{x \to 0}\frac{2\left(1 - 1 + x^2\left(\frac{1}{2} + \frac{2}{2} + \frac{3}{2} + \cdots + \frac{10}{2}\right)\right)}{x^2}$

$2\left(\frac{1}{2} + \frac{2}{2} + \frac{3}{2} + \cdots + \frac{10}{2}\right)$

$1 + 2 + \cdots + 10 = \frac{10 \times 11}{2} = 55$
