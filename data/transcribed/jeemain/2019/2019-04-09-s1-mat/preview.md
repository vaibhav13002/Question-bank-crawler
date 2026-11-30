# 9 Apr 2019 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-09-s1/careerpoint_que_1733380835.pdf`


---

## Q1 · Vector Algebra · OK · PDF page 21

Let $\vec{\alpha} = 3\hat{i} + \hat{j}$ and $\vec{\beta} = 2\hat{i} - \hat{j} + 3\hat{k}$. If $\vec{\beta} = \vec{\beta}_1 - \vec{\beta}_2$, where $\vec{\beta}_1$ is parallel to $\vec{\alpha}$ and $\vec{\beta}_2$ is perpendicular to $\vec{\alpha}$, then $\vec{\beta}_1 \times \vec{\beta}_2$ is equal to :

- **(A)** $-3\hat{i} + 9\hat{j} + 5\hat{k}$
- **(B)** $\frac{1}{2}(-3\hat{i} + 9\hat{j} + 5\hat{k})$ ✅
- **(C)** $3\hat{i} - 9\hat{j} - 5\hat{k}$
- **(D)** $\frac{1}{2}(3\hat{i} - 9\hat{j} + 5\hat{k})$

**Answer:** B

**Solution:**

$\vec{\beta}_1$ is parallel to $\vec{\alpha}$

$\therefore \vec{\beta}_1 = \lambda\vec{\alpha}$

$\Rightarrow \vec{\beta}_1 = \lambda(3\hat{i} + \hat{j})$

Given that $\vec{\beta} = \vec{\beta}_1 - \vec{\beta}_2$

$\Rightarrow \vec{\beta}_2 = \vec{\beta}_1 - \vec{\beta}$

$\Rightarrow \vec{\beta}_2 = \lambda(3\hat{i} + \hat{j}) - (2\hat{i} - \hat{j} + 3\hat{k})$

$\Rightarrow \vec{\beta}_2 = \hat{i}(3\lambda - 2) + \hat{j}(\lambda + 1) - 3\hat{k}$

Also given that $\vec{\beta}_2$ is perpendicular to $\vec{\alpha}$

$\therefore \vec{\beta}_2 \cdot \vec{\alpha} = 0$

$\Rightarrow 3(3\lambda - 2) + (\lambda + 1) = 0$

$\Rightarrow \lambda = \frac{1}{2}$

So, $\vec{\beta}_1 = \frac{3}{2}\hat{i} + \frac{1}{2}\hat{j}$ and $\vec{\beta}_2 = \frac{-1}{2}\hat{i} + \frac{3}{2}\hat{j} - 3\hat{k}$

$\vec{\beta}_1 \times \vec{\beta}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3/2 & 1/2 & 0 \\ 1/2 & 3/2 & -3 \end{vmatrix} = \frac{1}{2}(-3\hat{i} + 9\hat{j} + 5\hat{k})$


---

## Q2 · Application of Derivatives · OK · PDF page 21

Let S be the set of all values of x for which the tangent to the curve $y = f(x) = x^3 - x^2 - 2x$ at $(x, y)$ is parallel to the line segment joining the points $(1, f(1))$ and $(-1, f(-1))$, then S is equal to :

- **(A)** $\left\{\frac{1}{3}, 1\right\}$
- **(B)** $\left\{\frac{1}{3}, -1\right\}$
- **(C)** $\left\{-\frac{1}{3}, -1\right\}$
- **(D)** $\left\{-\frac{1}{3}, 1\right\}$ ✅

**Answer:** D

**Solution:**

$y = f(x) = x^3 - x^2 - 2x$

slope of tangent $\frac{dy}{dx} = f'(x) = 3x^2 - 2x - 2$

This tangent is parallel to line segment joining points $(1, f(1))$ and $(-1, f(-1))$

$\therefore m_1 = m_2$

$\Rightarrow 3x^2 - 2x - 2 = \frac{f(-1) - f(1)}{-1 - 1}$

$\Rightarrow 3x^2 - 2x - 2 = \frac{(-1 - 1 + 2) - (1 - 1 - 2)}{-2}$

$\Rightarrow 3x^2 - 2x - 2 = -1$

$\Rightarrow 3x^2 - 2x - 1 = 0$

$\Rightarrow (3x + 1)(x - 1) = 0$

$\Rightarrow x = -\frac{1}{3}, 1$


---

## Q3 · Trigonometric Functions · OK · PDF page 22

Let $S = \{\theta \in [-2\pi, 2\pi] : 2\cos^2\theta + 3\sin\theta = 0\}$. Then the sum of the elements of S is :

- **(A)** $\pi$
- **(B)** $\frac{13\pi}{6}$
- **(C)** $2\pi$ ✅
- **(D)** $\frac{5\pi}{3}$

**Answer:** C

**Solution:**

$2\cos^2\theta + 3\sin\theta = 0$

$\Rightarrow 2(1 - \sin^2\theta) + 3\sin\theta = 0$

$\Rightarrow 2\sin^2\theta - 3\sin\theta - 2 = 0$

$\Rightarrow (2\sin\theta + 1)(\sin\theta - 2) = 0$

$\Rightarrow \sin\theta = -\frac{1}{2}$

<img src="images/jeemain-2019-04-09-s1-mat-q3/1.png" alt="graph of y equals sine theta with the axes Y and X; it cuts the line sine theta equals minus one half at theta equal to minus 5 pi over 6, minus pi over 6, 7 pi over 6 and 11 pi over 6, marked by dotted lines from the troughs to the axis">

in $\theta \in [-2\pi, 2\pi]$

$\Rightarrow \theta = -\frac{5\pi}{6}, \frac{-\pi}{6}, \frac{7\pi}{6}, \frac{11\pi}{6}$

Sum of all roots $= \frac{-5\pi - \pi + 7\pi + 11\pi}{6} = 2\pi$


---

## Q4 · Sets · OK · PDF page 22

For any two statements p and q, the negation of the expression $p \vee (\sim p \wedge q)$ is :

- **(A)** $\sim p \vee \sim q$
- **(B)** $p \leftrightarrow q$
- **(C)** $p \wedge q$
- **(D)** $\sim p \wedge \sim q$ ✅

**Answer:** D

> ⚠️ The question is on mathematical logic (statements, negation); the taxonomy has no separate chapter for it, so it is filed under Sets.

**Solution:**

$\sim (p \vee (\sim p \wedge q))$

$= \sim p \wedge (p \vee \sim q)$

$= (\sim p \wedge p) \vee (\sim p \wedge \sim q)$

$= c \vee (\sim p \wedge \sim q)$

$= \sim p \wedge \sim q$


---

## Q5 · Differential Equations · OK · PDF page 23

The solution of the differential equation $x\frac{dy}{dx} + 2y = x^2$ $(x \neq 0)$ with $y(1) = 1$, is :

- **(A)** $y = \frac{x^3}{5} + \frac{1}{5x^2}$
- **(B)** $y = \frac{4}{5}x^3 + \frac{1}{5x^2}$
- **(C)** $y = \frac{3}{4}x^2 + \frac{1}{4x^2}$
- **(D)** $y = \frac{x^2}{4} + \frac{3}{4x^2}$ ✅

**Answer:** D

**Solution:**

$x\frac{dy}{dx} + 2y = x^2$ $(x \neq 0)$

$\Rightarrow \frac{dy}{dx} + \frac{2y}{x} = x$

I.F. $= e^{\int \frac{2}{x}dx} = e^{\log_e x^2} = x^2$

$\therefore$ Solution is

$\Rightarrow yx^2 = \int x^2 \cdot x\,dx$

$\Rightarrow yx^2 = \frac{x^4}{4} + C$

at $y(1) = 1 \Rightarrow 1 = \frac{1}{4} + C$

$\Rightarrow C = \frac{3}{4}$

$\Rightarrow yx^2 = \frac{x^4}{4} + \frac{3}{4}$

$\Rightarrow y = \frac{x^2}{4} + \frac{3}{4x^2}$


---

## Q6 · Conic Sections · OK · PDF page 23

If a tangent to the circle $x^2 + y^2 = 1$ intersects the coordinate axes at distinct points P and Q, then the locus of the mid-point of PQ is :

- **(A)** $x^2 + y^2 - 2x^2y^2 = 0$
- **(B)** $x^2 + y^2 - 4x^2y^2 = 0$ ✅
- **(C)** $x^2 + y^2 - 16x^2y^2 = 0$
- **(D)** $x^2 + y^2 - 2xy = 0$

**Answer:** B

**Solution:**

Let the equation of tangent is $x\cos\theta + y\sin\theta = 1$

co-ordinates of P and Q are

$P\left(\frac{1}{\cos\theta}, 0\right)$ and $Q\left(0, \frac{1}{\sin\theta}\right)$

<img src="images/jeemain-2019-04-09-s1-mat-q6/1.png" alt="unit circle centred at the origin with the tangent at the point (cos theta, sin theta) cutting the y-axis at Q and the x-axis at P">

Let mid point of P and Q is $(h, k)$

so, $h = \frac{\frac{1}{\cos\theta} + 0}{2}$ and $k = \frac{0 + \frac{1}{\sin\theta}}{2}$

$\Rightarrow \cos\theta = \frac{1}{2h}$ and $\sin\theta = \frac{1}{2k}$

squaring and adding we get

$\frac{1}{4h^2} + \frac{1}{4k^2} = 1$

$\therefore$ locus $\frac{1}{4x^2} + \frac{1}{4y^2} = 1$

$\Rightarrow x^2 + y^2 - 4x^2y^2 = 0$


---

## Q7 · Straight Lines · OK · PDF page 24

Slope of a line passing through $P(2, 3)$ and intersecting the line, $x + y = 7$ at a distance of 4 units from P, is :

- **(A)** $\frac{\sqrt{5} - 1}{\sqrt{5} + 1}$
- **(B)** $\frac{\sqrt{7} - 1}{\sqrt{7} + 1}$
- **(C)** $\frac{1 - \sqrt{7}}{1 + \sqrt{7}}$ ✅
- **(D)** $\frac{1 - \sqrt{5}}{1 + \sqrt{5}}$

**Answer:** C

**Solution:**

Let any point on the line is $P(2 \pm 4\cos\theta, 3 \pm 4\sin\theta)$

it also lie on line $x + y = 7$

<img src="images/jeemain-2019-04-09-s1-mat-q7/1.png" alt="the line x plus y equals 7 and a second line through P(2, 3) at angle theta to the x-axis; the second line meets x plus y equals 7 at the point (2 plus 4 cos theta, 3 plus 4 sin theta), at distance 4 from P">

$\therefore (2 \pm 4\cos\theta) + (3 \pm 4\sin\theta) = 7$

$\Rightarrow (\sin\theta + \cos\theta) = \pm\frac{1}{2}$

$\Rightarrow (\sin\theta + \cos\theta)^2 = \frac{1}{4}$

$\Rightarrow 1 + \sin 2\theta = \frac{1}{4}$

$\Rightarrow \sin 2\theta = -\frac{3}{4}$

$\Rightarrow \frac{2\tan\theta}{1 + \tan^2\theta} = -\frac{3}{4}$

$\Rightarrow 3\tan^2\theta + 8\tan\theta + 3 = 0$

$\Rightarrow \tan\theta = \frac{-8 \pm 2\sqrt{7}}{6} = \frac{8 - 2\sqrt{7}}{6} = \frac{(1 - \sqrt{7})^2}{1 - 7} = \frac{1 - \sqrt{7}}{1 + \sqrt{7}}$


---

## Q8 · Application of Derivatives · OK · PDF page 25

If $f(x)$ is a non-zero polynomial of degree four, having local extreme points at $x = -1, 0, 1$; then the set $S = \{x \in R : f(x) = f(0)\}$ contains exactly :

- **(A)** four rational numbers.
- **(B)** two irrational and two rational numbers.
- **(C)** two irrational and one rational number. ✅
- **(D)** four irrational numbers.

**Answer:** C

**Solution:**

Four degree polynomial function $f(x)$ have local extreme points at $x = -1, 0, 1$

$\therefore f'(x) = \lambda(x + 1)(x - 0)(x - 1) = \lambda(x^3 - x)$

$\Rightarrow f(x) = \lambda\left(\frac{x^4}{4} - \frac{x^2}{2}\right) + K$

Now, $f(x) = f(0)$

$\Rightarrow \lambda\left(\frac{x^4}{4} - \frac{x^2}{2}\right) + K = K$

$\Rightarrow \frac{x^4}{4} - \frac{x^2}{2} = 0$

$\Rightarrow x = 0, \pm\sqrt{2}$

Two irrational and one rational number.


---

## Q9 · Permutations and Combinations · OK · PDF page 25

A committee of 11 members is to be formed from 8 males and 5 females. If m is the number of ways the committee is formed with at least 6 males and n is the number of ways the committee is formed with at least 3 females, then :

- **(A)** $m + n = 68$
- **(B)** $m = n = 78$ ✅
- **(C)** $m = n = 68$
- **(D)** $n = m - 8$

**Answer:** B

**Solution:**

Given : (8 males, 5 females)

Committee to be selected = 11 members

m = no. of ways the committee is formed with at least 6 males.

$\Rightarrow (6M, 5F)$ or $(7M, 4F)$ or $(8M, 3F)$

$= {}^8C_6 \times {}^5C_5 + {}^8C_7 \times {}^5C_4 + {}^8C_8 \times {}^5C_3 = 78$

n = no. of ways the committee is formed with atleast 3 female

$\Rightarrow (8M, 3F)$ or $(7M, 4F)$ or $(6M, 5F)$

$= {}^8C_8 \times {}^5C_3 + {}^8C_7 \times {}^5C_4 + {}^8C_6 \times {}^5C_5$

$= 10 + 40 + 28 = 78$

$\Rightarrow m = n = 78$


---

## Q10 · Integrals · OK · PDF page 25

The integral $\int \sec^{2/3}x\,\mathrm{cosec}^{4/3}x\,dx$ is equal to : (Here C is a constant of integration)

- **(A)** $-3\tan^{-1/3}x + C$ ✅
- **(B)** $-\frac{3}{4}\tan^{-4/3}x + C$
- **(C)** $3\tan^{-1/3}x + C$
- **(D)** $-3\cot^{-1/3}x + C$

**Answer:** A

**Solution:**

$I = \int \sec^{2/3}x\,\mathrm{cosec}^{4/3}x\,dx$

$I = \int \frac{dx}{(\sin x)^{4/3}(\cos x)^{2/3}}dx$

$I = \int \frac{dx}{\left(\frac{\sin x}{\cos x}\right)^{4/3} \cdot \cos^2 x}$

$I = \int \frac{\sec^2 x\,dx}{(\tan x)^{4/3}}$

put $\tan x = t \Rightarrow \sec^2 x\,dx = dt$

$I = \int \frac{dt}{t^{4/3}} = \frac{t^{-1/3}}{(-1/3)} + C$

$I = \frac{-3}{(\tan x)^{1/3}} + C$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let $p, q \in R$. If $2 - \sqrt{3}$ is a root of the quadratic equation, $x^2 + px + q = 0$, then :

- **(A)** $p^2 - 4q + 12 = 0$
- **(B)** $q^2 - 4p - 16 = 0$
- **(C)** $q^2 + 4p + 14 = 0$
- **(D)** $p^2 - 4q - 12 = 0$ ✅

**Answer:** D

**Solution:**

If one root of equation $x^2 + px + q = 0$ is $2 - \sqrt{3}$

then other root will be $2 + \sqrt{3}$

$\therefore$ equation $x^2 - 4x + 1 = 0$

$\Rightarrow p = -4$ and $q = 1$

$\Rightarrow p^2 - 4q - 12 = 0$


---

## Q12 · Continuity and Differentiability · OK · PDF page 26

Let $f(x) = 15 - |x - 10|$; $x \in R$. Then the set of all values of x, at which the function, $g(x) = f(f(x))$ is not differentiable, is :

- **(A)** $\{10, 15\}$
- **(B)** $\{5, 10, 15\}$ ✅
- **(C)** $\{10\}$
- **(D)** $\{5, 10, 15, 20\}$

**Answer:** B

**Solution:**

$f(x) = 15 - |x - 10|$

$g(x) = f[f(x)] = 15 - |f(x) - 10|$

$= 15 - |15 - |x - 10| - 10|$

$= 15 - |5 - |x - 10||$

<img src="images/jeemain-2019-04-09-s1-mat-q12/1.png" alt="graph of g(x): a W-shaped broken line with peaks at (5, 15) and (15, 15), a valley at (10, 10), and the x-axis crossings at (5, 0) and (15, 0)">

$\therefore g(x)$ is not differentiable at $x = 5, 10, 15$


---

## Q13 · Relations and Functions · OK · PDF page 26

Let $\sum_{k=1}^{10} f(a + k) = 16(2^{10} - 1)$, where the function f satisfies $f(x + y) = f(x)f(y)$ for all natural numbers x, y and $f(1) = 2$. Then the natural number 'a' is :

- **(A)** 2
- **(B)** 3 ✅
- **(C)** 16
- **(D)** 4

**Answer:** B

**Solution:**

Given $f(1) = 2$ and $f(x + y) = f(x) \cdot f(y)$

at $x = 1, y = 1 \Rightarrow f(2) = f(1) \cdot f(1) = 2^2$

$x = 2, y = 1 \Rightarrow f(3) = f(2) \cdot f(1) = 2^3$

$\ldots$

$\ldots$

$f(n) = 2^n$

Now $\sum_{k=1}^{10} f(a + k) = 16(2^{10} - 1)$

$\Rightarrow f(a + 1) + f(a + 2) + \ldots + f(a + 10) = 16(2^{10} - 1)$

$\Rightarrow 2^{a+1} + 2^{a+2} + \ldots + 2^{a+10} = 16(2^{10} - 1)$

$\Rightarrow 2^a[2^1 + 2^2 + \ldots + 2^{10}] = 16(2^{10} - 1)$

$\Rightarrow 2^a\left[\frac{2(2^{10} - 1)}{2 - 1}\right] = 16(2^{10} - 1)$

$\Rightarrow 2^{a+1} = 16$

$\Rightarrow a = 3$


---

## Q14 · Statistics · OK · PDF page 27

If the standard deviation of the numbers $-1, 0, 1, k$ is $\sqrt{5}$ where $k \gt 0$, then k is equal to :

- **(A)** $\sqrt{6}$
- **(B)** $2\sqrt{\frac{10}{3}}$
- **(C)** $4\sqrt{\frac{5}{3}}$
- **(D)** $2\sqrt{6}$ ✅

**Answer:** D

**Solution:**

$S.D. = \sqrt{\frac{1}{n}\sum x_i^2 - (\bar{x})^2}$

Now mean $\bar{x} = \frac{-1 + 0 + 1 + k}{4} = \frac{k}{4}$

Given that $S.D. = \sqrt{5}$

$\Rightarrow \sqrt{5} = \sqrt{\frac{1}{4}(1 + 0 + 1 + k^2) - \frac{k^2}{16}}$

$\Rightarrow 5 = \frac{2 + k^2}{4} - \frac{k^2}{16}$

$\Rightarrow 80 = 8 + 4k^2 - k^2$

$\Rightarrow 3k^2 = 72 \Rightarrow k^2 = 24$

$\Rightarrow k = \pm 2\sqrt{6}$

$k = 2\sqrt{6}$ ($\because k \gt 0$)


---

## Q15 · Conic Sections · OK · PDF page 27

If the line $y = mx + 7\sqrt{3}$ is normal to the hyperbola $\frac{x^2}{24} - \frac{y^2}{18} = 1$, then a value of m is :

- **(A)** $\frac{3}{\sqrt{5}}$
- **(B)** $\frac{2}{\sqrt{5}}$ ✅
- **(C)** $\frac{\sqrt{5}}{2}$
- **(D)** $\frac{\sqrt{15}}{2}$

**Answer:** B

**Solution:**

Equation of normal of hyperbola in slope form is $y = mx \pm \frac{m(a^2 + b^2)}{\sqrt{a^2 - b^2m^2}}$

$\therefore 7\sqrt{3} = \frac{42m}{\sqrt{24 - 18m^2}}$

$\Rightarrow 72 - 54m^2 = 36m^2$

$\Rightarrow 72 = 90m^2$

$\Rightarrow m^2 = \frac{72}{90} = \frac{4}{5}$

$\Rightarrow m = \pm\frac{2}{\sqrt{5}}$

$m = \frac{2}{\sqrt{5}}$


---

## Q16 · Matrices · OK · PDF page 28

If $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix} \cdots \begin{bmatrix} 1 & n-1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 78 \\ 0 & 1 \end{bmatrix}$, then the inverse of $\begin{bmatrix} 1 & n \\ 0 & 1 \end{bmatrix}$ is :

- **(A)** $\begin{bmatrix} 1 & 0 \\ 12 & 1 \end{bmatrix}$
- **(B)** $\begin{bmatrix} 1 & 2 \\ 13 & 1 \end{bmatrix}$
- **(C)** $\begin{bmatrix} 1 & -12 \\ 0 & 1 \end{bmatrix}$
- **(D)** $\begin{bmatrix} 1 & -13 \\ 0 & 1 \end{bmatrix}$ ✅

**Answer:** D

**Solution:**

$\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix} \cdots \begin{bmatrix} 1 & n-1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 78 \\ 0 & 1 \end{bmatrix}$

$\Rightarrow \begin{bmatrix} 1 & 1 + 2 + 3 + \ldots + n - 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 78 \\ 0 & 1 \end{bmatrix}$

$\Rightarrow 1 + 2 + 3 + \ldots + (n - 1) = 78$

$\Rightarrow \frac{n(n - 1)}{2} = 78$

$\Rightarrow n = 13$

Now inverse of $\begin{bmatrix} 1 & n \\ 0 & 1 \end{bmatrix}$ i.e. $\begin{bmatrix} 1 & 13 \\ 0 & 1 \end{bmatrix}$ is $\begin{bmatrix} 1 & -13 \\ 0 & 1 \end{bmatrix}$


---

## Q17 · Continuity and Differentiability · OK · PDF page 28

If the function f defined on $\left(\frac{\pi}{6}, \frac{\pi}{3}\right)$ by $f(x) = \begin{cases} \frac{\sqrt{2}\cos x - 1}{\cot x - 1}, & x \neq \frac{\pi}{4} \\ k, & x = \frac{\pi}{4} \end{cases}$ is continuous, then k is equal to :

- **(A)** $\frac{1}{\sqrt{2}}$
- **(B)** 1
- **(C)** $\frac{1}{2}$ ✅
- **(D)** 2

**Answer:** C

**Solution:**

$\lim_{x \to \frac{\pi}{4}}\left(\frac{\sqrt{2}\cos x - 1}{\cot x - 1}\right) = f\left(\frac{\pi}{4}\right)$

$\Rightarrow \lim_{x \to \frac{\pi}{4}} \frac{\sqrt{2}\cos x - 1}{\cot x - 1} = k$

using L-Hospital Rule

$\Rightarrow \lim_{x \to \frac{\pi}{4}} \frac{\sqrt{2}(-\sin x)}{-\mathrm{cosec}^2 x} = k$

$\Rightarrow \sqrt{2}\left(\frac{1}{\sqrt{2}}\right)^3 = k$

$\Rightarrow k = \frac{1}{2}$


---

## Q18 · Probability · OK · PDF page 29

Four persons can hit a target correctly with probabilities $\frac{1}{2}, \frac{1}{3}, \frac{1}{4}$ and $\frac{1}{8}$ respectively. If all hit at the target independently, then the probability that the target would be hit, is :

- **(A)** $\frac{25}{192}$
- **(B)** $\frac{25}{32}$ ✅
- **(C)** $\frac{7}{32}$
- **(D)** $\frac{1}{192}$

**Answer:** B

**Solution:**

Let four persons are A, B, C, D.

Probability of Hitting target = 1 $-$ (None of four person Hit the target)

$= 1 - P(\overline{A}) \cdot P(\overline{B}) \cdot P(\overline{C}) \cdot P(\overline{D})$

$= 1 - \frac{1}{2} \cdot \frac{2}{3} \cdot \frac{3}{4} \cdot \frac{7}{8}$

$= \frac{25}{32}$


---

## Q19 · Conic Sections · OK · PDF page 29

If one end of a focal chord of the parabola, $y^2 = 16x$ is at $(1, 4)$, then the length of this focal chord is :

- **(A)** 24
- **(B)** 20
- **(C)** 25 ✅
- **(D)** 22

**Answer:** C

**Solution:**

Parabola $y^2 = 16x$

$\{4a = 16 \Rightarrow a = 4\}$

<img src="images/jeemain-2019-04-09-s1-mat-q19/1.png" alt="the parabola y squared equals 16x opening to the right, with the focal chord from P(1, 4) equal to (a t squared, 2 a t) through the focus S(4, 0) to the other end below the x-axis">

One end $(at^2, 2at) = (1, 4)$

$\Rightarrow 2at = 4$

$\Rightarrow 2(4)t = 4$

$\Rightarrow t = 1/2$

Length of focal chord $= a\left(t + \frac{1}{t}\right)^2 = 4\left(\frac{1}{2} + 2\right)^2 = 25$


---

## Q20 · Determinants · OK · PDF page 29

Let $\alpha$ and $\beta$ be the roots of the equation $x^2 + x + 1 = 0$. Then for $y \neq 0$ in R, $\begin{vmatrix} y + 1 & \alpha & \beta \\ \alpha & y + \beta & 1 \\ \beta & 1 & y + \alpha \end{vmatrix}$ is equal to :

- **(A)** $y(y^2 - 3)$
- **(B)** $y^3$ ✅
- **(C)** $y(y^2 - 1)$
- **(D)** $y^3 - 1$

**Answer:** B

**Solution:**

Roots of eq<sup>n</sup>. $x^2 + x + 1 = 0$ are $\alpha$ and $\beta$

$\alpha, \beta = \frac{-1 \pm \sqrt{1 - 4}}{2} = \frac{-1 \pm i\sqrt{3}}{2}$

$\Rightarrow \alpha = \omega, \beta = \omega^2$ (complex cube root of unity)

$\Delta = \begin{vmatrix} y + 1 & \omega & \omega^2 \\ \omega & y + \omega^2 & 1 \\ \omega^2 & 1 & y + \omega \end{vmatrix}$

$R_1 \to R_1 + R_2 + R_3$

$\Rightarrow \Delta = \begin{vmatrix} y & y & y \\ \omega & y + \omega^2 & 1 \\ \omega^2 & 1 & y + \omega \end{vmatrix}$ ($\because 1 + \omega + \omega^2 = 0$)

$\Rightarrow \Delta = y\begin{vmatrix} 1 & 1 & 1 \\ \omega & y + \omega^2 & 1 \\ \omega^2 & 1 & y + \omega \end{vmatrix}$

$\Delta = y(y^2)$

$\Delta = y^3$


---

## Q21 · Complex Numbers and Quadratic Equations · OK · PDF page 30

All the points in the set $S = \left\{\frac{\alpha + i}{\alpha - i} : \alpha \in R\right\}$ ($i = \sqrt{-1}$) lie on a :

- **(A)** circle whose radius is 1. ✅
- **(B)** straight line whose slope is 1.
- **(C)** straight line whose slope is $-1$.
- **(D)** circle whose radius is $\sqrt{2}$.

**Answer:** A

**Solution:**

Let $\frac{\alpha + i}{\alpha - i} = z$

$\Rightarrow \left|\frac{\alpha + i}{\alpha - i}\right| = |z|$

$\Rightarrow |z| = 1$

$\Rightarrow$ Circle of radius = 1


---

## Q22 · Integrals · OK · PDF page 30

The value of $\int_0^{\pi/2} \frac{\sin^3 x}{\sin x + \cos x}dx$ is :

- **(A)** $\frac{\pi - 2}{8}$
- **(B)** $\frac{\pi - 1}{2}$
- **(C)** $\frac{\pi - 1}{4}$ ✅
- **(D)** $\frac{\pi - 2}{4}$

**Answer:** C

**Solution:**

$I = \int_0^{\pi/2} \frac{\sin^3 x}{\sin x + \cos x}dx$ $\ldots(1)$

$I = \int_0^{\pi/2} \frac{\sin^3\left(\frac{\pi}{2} - x\right)}{\sin\left(\frac{\pi}{2} - x\right) + \cos\left(\frac{\pi}{2} - x\right)}dx$

$I = \int_0^{\pi/2} \frac{\cos^3 x}{\cos x + \sin x}dx$ $\ldots(2)$

Adding (1) &amp; (2) we get

$\Rightarrow 2I = \int_0^{\pi/2}\left(\frac{\sin^3 x + \cos^3 x}{\sin x + \cos x}\right)dx$

$\Rightarrow 2I = \int_0^{\pi/2} \frac{(\sin x + \cos x)(\sin^2 x + \cos^2 x - \sin x\cos x)}{(\sin x + \cos x)}dx$

$\Rightarrow 2I = \int_0^{\pi/2}(1 - \sin x\cos x)dx$

$\Rightarrow 2I = \int_0^{\pi/2}\left(1 - \frac{1}{2}\sin 2x\right)dx$

$\Rightarrow 2I = \left(x + \frac{\cos 2x}{4}\right)_0^{\pi/2}$

$\Rightarrow 2I = \left(\frac{\pi}{2} - \frac{1}{4}\right) - \left(\frac{1}{4}\right) = \frac{\pi}{2} - \frac{1}{2}$

$\Rightarrow I = \left(\frac{\pi - 1}{4}\right)$


---

## Q23 · Trigonometric Functions · OK · PDF page 31

The value of $\cos^2 10^\circ - \cos 10^\circ \cos 50^\circ + \cos^2 50^\circ$ is :

- **(A)** $\frac{3}{2}(1 + \cos 20^\circ)$
- **(B)** $3/2$
- **(C)** $3/4$ ✅
- **(D)** $\frac{3}{4} + \cos 20^\circ$

**Answer:** C

**Solution:**

$\cos^2 10^\circ - \cos 10^\circ \cos 50^\circ + \cos^2 50^\circ$

$= \frac{1}{2}[2\cos^2 10^\circ - 2\cos 10^\circ \cos 50^\circ + 2\cos^2 50^\circ]$

$= \frac{1}{2}[(1 + \cos 20^\circ) - (\cos 60^\circ + \cos 40^\circ) + (1 + \cos 100^\circ)]$

$= \frac{1}{2}[2 - \cos 60^\circ + \cos 20^\circ + (\cos 100^\circ - \cos 40^\circ)]$

$= \frac{1}{2}\left[2 - \frac{1}{2} + \cos 20^\circ + 2\sin 70^\circ \sin(-30^\circ)\right]$

$= \frac{1}{2}\left[\frac{3}{2} + \cos 20^\circ - \sin 70^\circ\right]$

$= \frac{1}{2}\left[\frac{3}{2} + \cos 20^\circ - \sin(90^\circ - 20^\circ)\right]$

$= \frac{3}{4}$


---

## Q24 · Sequences and Series · OK · PDF page 31

Let the sum of the first n terms of a non-constant A.P., $a_1, a_2, a_3, \ldots$ be $50n + \frac{n(n - 7)}{2}A$, where A is a constant. If d is the common difference of this A.P., then the ordered pair $(d, a_{50})$ is equal to :

- **(A)** $(50, 50 + 46A)$
- **(B)** $(50, 50 + 45A)$
- **(C)** $(A, 50 + 45A)$
- **(D)** $(A, 50 + 46A)$ ✅

**Answer:** D

**Solution:**

$S_n = 50n + \frac{n(n - 7)}{2}A$

$T_n = S_n - S_{n-1}$

$T_n = 50n + \left(\frac{n(n - 7)}{2}\right)A - 50(n - 1) - \left(\frac{(n - 1)(n - 8)}{2}\right)A$

$= 50 + \frac{A}{2}[n^2 - 7n - n^2 + 9n - 8]$

$= 50 + A(n - 4)$

Now, $d = T_n - T_{n-1}$

$= 50 + A(n - 4) - 50 - A(n - 5)$

$= A$

and $T_{50} = 50 + 46A$

$(d, A_{50}) = (A, 50 + 46A)$


---

## Q25 · Three Dimensional Geometry · OK · PDF page 32

If the line, $\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 2}{4}$ meets the plane, $x + 2y + 3z = 15$ at a point P, then the distance of P from the origin is :

- **(A)** $\sqrt{5}/2$
- **(B)** $7/2$
- **(C)** $2\sqrt{5}$
- **(D)** $9/2$ ✅

**Answer:** D

**Solution:**

Line $\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 2}{4} = k$ (say)

any point on this line $P(2k + 1, 3k - 1, 4k + 2)$

This point P lies on plane $x + 2y + 3z = 15$

$\therefore (2k + 1) + 2(3k - 1) + 3(4k + 2) = 15$

$\Rightarrow 20k + 5 = 15$

$\Rightarrow 20k = 10$

$\Rightarrow k = 1/2$ $\therefore P\left(2, \frac{1}{2}, 4\right)$

Distance of P from origin is

$= \sqrt{4 + \frac{1}{4} + 16} = \frac{9}{2}$


---

## Q26 · Three Dimensional Geometry · OK · PDF page 32

A plane passing through the points $(0, -1, 0)$ and $(0, 0, 1)$ and making an angle $\frac{\pi}{4}$ with the plane $y - z + 5 = 0$, also passes through the point :

- **(A)** $(\sqrt{2}, -1, 4)$
- **(B)** $(-\sqrt{2}, 1, -4)$
- **(C)** $(-\sqrt{2}, -1, -4)$
- **(D)** $(\sqrt{2}, 1, 4)$ ✅

**Answer:** D

**Solution:**

Let $ax + by + cz = 1$ be the eq<sup>n</sup>. of plane

it passed through $(0, -1, 0)$ and $(0, 0, 1)$

$\Rightarrow b = -1$ and $c = 1$

other plane is $y - z + 5 = 0$

Given that angle b/w them is $\frac{\pi}{4}$

$\cos\theta = \left|\frac{\vec{a} \cdot \vec{b}}{|\vec{a}||\vec{b}|}\right|$

$\Rightarrow \frac{1}{\sqrt{2}} = \frac{|0 - 1 - 1|}{\sqrt{a^2 + 1 + 1}\sqrt{0 + 1 + 1}}$

$\Rightarrow a^2 + 2 = 4$

$\Rightarrow a = \pm\sqrt{2}$

$\therefore$ eq<sup>n</sup>. of plane $\pm\sqrt{2}x - y + z = 1$

Now for $-$ve sign

$-\sqrt{2}(\sqrt{2}) - 1 + 4 = 1$

$\therefore (\sqrt{2}, 1, 4)$ satisfy the eq<sup>n</sup>. of plane.


---

## Q27 · Application of Derivatives · OK · PDF page 33

If the tangent to the curve, $y = x^3 + ax - b$ at the point $(1, -5)$ is perpendicular to the line, $-x + y + 4 = 0$, then which one of the following points lies on the curve?

- **(A)** $(2, -2)$ ✅
- **(B)** $(-2, 2)$
- **(C)** $(-2, 1)$
- **(D)** $(2, -1)$

**Answer:** A

**Solution:**

$y = x^3 + ax - b$

$(1, -5)$ lies on curve

$\therefore -5 = 1 + a - b$

$\Rightarrow a - b = -6$ $\ldots(1)$

$\frac{dy}{dx} = 3x^2 + a$

Slope of tangent at $(1, -5)$

$\Rightarrow \frac{dy}{dx} = 3 + a$

This tangent is perpendicular to $-x + y + 4 = 0$

$\therefore (3 + a)(1) = -1$

$\Rightarrow a = -4$ $\ldots(2)$

By (1) &amp; (2) $a = -4, b = 2$

So, eq<sup>n</sup>. of curve $y = x^3 - 4x - 2$

$(2, -2)$ lies on this curve


---

## Q28 · Binomial Theorem · OK · PDF page 33

If the fourth term in the Binomial expansion of $\left(\frac{2}{x} + x^{\log_8 x}\right)^6$ $(x \gt 0)$ is $20 \times 8^7$, then a value of x is :

- **(A)** $8^2$ ✅
- **(B)** $8^3$
- **(C)** 8
- **(D)** $8^{-2}$

**Answer:** A

**Solution:**

$\left(\frac{2}{x} + x^{\log_8 x}\right)^6$ $(x \gt 0)$

$\Rightarrow T_4 = 20 \times 8^7$

$\Rightarrow {}^6C_3\left(\frac{2}{x}\right)^3\left(x^{\log_8 x}\right)^3 = 20 \times 8^7$

$\Rightarrow \frac{160}{x^3}x^{3\log_8 x} = 20 \times 8^7$

$\Rightarrow x^{3\log_8 x - 3} = 8^6$

$\Rightarrow x^{\log_2 x - 3} = 8^6 = 2^{18}$

$\Rightarrow \log_2\left(x^{\log_2 x - 3}\right) = \log_2 2^{18}$

$\Rightarrow (\log_2 x - 3)(\log_2 x) = 18$

Let $\log_2 x = t$

$\Rightarrow t^2 - 3t - 18 = 0$

$\Rightarrow t = 6, -3$

$\Rightarrow \log_2 x = 6$ $\Rightarrow x = 2^6 = 8^2$

$\Rightarrow \log_2 x = -3$ $\Rightarrow x = 2^{-3} = 1/8$


---

## Q29 · Application of Integrals · OK · PDF page 33

The area (in sq. units) of the region $A = \{(x, y) : x^2 \leq y \leq x + 2\}$ is :

- **(A)** $\frac{9}{2}$ ✅
- **(B)** $\frac{31}{6}$
- **(C)** $\frac{10}{3}$
- **(D)** $\frac{13}{6}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-04-09-s1-mat-q29/1.png" alt="the parabola y equals x squared and the line y equals x plus 2 meeting at x equal to minus 1 and x equal to 2; the region between the parabola and the line is shaded">

$x^2 \leq y \leq x + 2$

$x^2 = y;\ y = x + 2$

$\Rightarrow x^2 = x + 2$

$\Rightarrow x = 2, -1$

So, area $= \int_{-1}^{2}\{(x + 2) - x^2\}dx = \frac{9}{2}$


---

## Q30 · Relations and Functions · OK · PDF page 34

If the function $f : R - \{1, -1\} \to A$ defined by $f(x) = \frac{x^2}{1 - x^2}$, is surjective, then A is equal to :

- **(A)** $R - \{-1\}$
- **(B)** $R - [-1, 0)$ ✅
- **(C)** $R - (-1, 0)$
- **(D)** $[0, \infty)$

**Answer:** B

**Solution:**

$y = \frac{x^2}{1 - x^2}$

$\Rightarrow y - x^2y = x^2$

$\Rightarrow x^2 = \frac{y}{1 + y}$

$\Rightarrow x = \sqrt{\frac{y}{1 + y}}$ $\Rightarrow \frac{y}{1 + y} \geq 0$

$\Rightarrow$ the sign scheme of $\frac{y}{1 + y}$ is $+$ for $y \lt -1$, $-$ for $-1 \lt y \lt 0$ and $+$ for $y \gt 0$

Range of y is $R - [-1, 0)$

For surjective function codomain = Range

$\therefore$ A is $R - [-1, 0)$
