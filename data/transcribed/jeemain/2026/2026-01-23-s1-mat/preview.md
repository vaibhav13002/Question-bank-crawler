# 23 Jan 2026 Shift 1 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2026/2026-01-23-s1/careerpoint_que_1771399536.pdf`


---

## Q1 · Conic Sections · OK · PDF page 1

Let the domain of the function $f(x) = \log_3\log_5\log_7(9x - x^2 - 13)$ be the interval (m, n). Let the hyperbola $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ have eccentricity $\frac{n}{3}$ and the length of the latus rectum $\frac{8m}{3}$. Then $b^2 - a^2$ is equal to :

- **(A)** 5
- **(B)** 11
- **(C)** 9
- **(D)** 7 ✅

**Answer:** D

> ⚠️ Solution typo: x^3 - 9x + 20 < 0 should read x^2 - 9x + 20 < 0; the answer is unaffected.

**Solution:**

$\log_5\left(\log_7\left(9x - x^2 - 13\right)\right) \gt 0$

$\Rightarrow 9x - x^2 - 13 \gt 7$

$x^3 - 9x + 20 \lt 0 \Rightarrow 4 \lt x \lt 5$

m = 4, n = 5

$\Rightarrow e = \sqrt{1 + \frac{b^2}{a^2}} = \frac{5}{3} \Rightarrow \frac{b^2}{a^2} = \frac{25}{9} - 1 = \frac{16}{9}$

$\frac{b}{a} = \frac{4}{3}$

$\Rightarrow \frac{2b^2}{a} = \frac{8m}{3} \Rightarrow \frac{2b^2}{a} = \frac{32}{3}$

$\Rightarrow 2b^2 = \frac{32}{3} \times \frac{3b}{4} \Rightarrow b = 4, a = 3$

$b^2 - a^2 = 16 - 9 = 7$


---

## Q2 · Integrals · OK · PDF page 1

Let $f(x) = \int \frac{\left(2 - x^2\right) \cdot e^x}{\left(\sqrt{1 + x}\right)(1 - x)^{3/2}}dx$. If $f(0) = 0$, then $f\left(\frac{1}{2}\right)$ is equal to :

- **(A)** $\sqrt{3e} - 1$ ✅
- **(B)** $\sqrt{2e} + 1$
- **(C)** $\sqrt{2e} - 1$
- **(D)** $\sqrt{3e} + 1$

**Answer:** A

**Solution:**

$\int e^x\left(\frac{\left(1 - x^2\right) + 1}{\sqrt{1 + x} \cdot (1 - x)^{3/2}}\right)dx$

$\int e^x\left(\frac{\left(1 - x^2\right)}{\sqrt{1 + x} \cdot (1 - x)^{3/2}} + \frac{1}{\sqrt{1 + x} \cdot (1 - x)^{3/2}}\right)dx$

$\int e^x\left(\sqrt{\frac{1 + x}{1 - x}} + \frac{1}{\sqrt{1 + x} \cdot (1 - x)^{3/2}}\right)dx$

$= e^x\sqrt{\frac{1 + x}{1 - x}} + C$

$f(x) = e^x\sqrt{\frac{1 + x}{1 - x}} - 1$

$f\left(\frac{1}{2}\right) = \sqrt{3e} - 1$


---

## Q3 · Vector Algebra · OK · PDF page 2

Let $\vec{a} = -\hat{i} + \hat{j} + 2\hat{k}$, $\vec{b} = \hat{i} - \hat{j} - 3\hat{k}$, $\vec{c} = \vec{a} \times \vec{b}$ and $\vec{d} = \vec{c} \times \vec{a}$. Then $\left(\vec{a} - \vec{b}\right) \cdot \vec{d}$ is equal to :

- **(A)** 4
- **(B)** -4
- **(C)** -2 ✅
- **(D)** 2

**Answer:** C

**Solution:**

$\vec{d} = \left(\vec{a} \times \vec{b}\right) \times \vec{a}$

$\vec{d} = \left(a^2\right)\vec{b} - \left(\vec{a} \cdot \vec{b}\right)\vec{a}$

$\vec{d} = 6\vec{b} + 8\vec{a}$

$\left(\vec{a} - \vec{b}\right) \cdot \vec{d} = \left(\vec{a} - \vec{b}\right) \cdot \left(6\vec{b} + 8\vec{a}\right)$

$= 8a^2 - 6b^2 - 2\vec{a} \cdot \vec{b}$

$= 48 - 66 + 16 = -2$


---

## Q4 · Straight Lines · OK · PDF page 2

A rectangle is formed by the lines $x = 0, y = 0$, $x = 3$ and $y = 4$. Let the line L be perpendicular to $3x + y + 6 = 0$ and divide the area of the rectangle into two equal parts. Then the distance of the point $\left(\frac{1}{2}, -5\right)$ from the line L is equal to :

- **(A)** $2\sqrt{5}$
- **(B)** $3\sqrt{10}$
- **(C)** $\sqrt{10}$
- **(D)** $2\sqrt{10}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2026-01-23-s1-mat-q4/1.png" alt="rectangle bounded by the axes, x = 3 and y = 4">

Line is $y = \frac{x}{3} + C$

Line passes through $\left(\frac{3}{2}, 2\right)$

$2 = \frac{1}{2} + C \Rightarrow C = \frac{3}{2}$

$y = \frac{x}{3} + \frac{3}{2}$

$\Rightarrow 6y = 2x + 9$

Line is $2x - 6y + 9 = 0$ &amp;

Dist $= \left|\frac{1 + 30 + 9}{\sqrt{40}}\right| = \sqrt{40} = 2\sqrt{10}$


---

## Q5 · Conic Sections · OK · PDF page 3

Let the line $y - x = 1$ intersect the ellipse $\frac{x^2}{2} + \frac{y^2}{1} = 1$ at the points A and B. Then the angle made by the line segment AB at the center of the ellipse is :

- **(A)** $\pi - \tan^{-1}\left(\frac{1}{4}\right)$
- **(B)** $\frac{\pi}{2} + \tan^{-1}\left(\frac{1}{4}\right)$ ✅
- **(C)** $\frac{\pi}{2} + 2\tan^{-1}\left(\frac{1}{4}\right)$
- **(D)** $\frac{\pi}{2} - \tan^{-1}\left(\frac{1}{4}\right)$

**Answer:** B

**Solution:**

<img src="images/jeemain-2026-01-23-s1-mat-q5/1.png" alt="ellipse with the line through A(0, 1) and B, angle AOB at the centre O">

By solving line &amp; equation of ellipse we get $x = 0$ &amp; $x = -\frac{4}{3}$

$\therefore B\left(-\frac{4}{3}, -\frac{1}{3}\right)$

$m_{OB} = \tan\theta = \frac{1}{4}$

$\because \angle AOB = \frac{\pi}{2} + \theta = \frac{\pi}{2} + \tan^{-1}\frac{1}{4}$


---

## Q6 · Relations and Functions · OK · PDF page 3

Let $A = \lbrace -2, -1, 0, 1, 2, 3, 4\rbrace$. Let R be a relation on A defined by xRy if and only if $2x + y \le 2$. Let $\ell$ be the number of elements in R. Let m and n be the minimum number of elements required to be added in R to make it reflexive and symmetric relations respectively. Then $\ell + m + n$ is equal to :

- **(A)** 32
- **(B)** 34
- **(C)** 33 ✅
- **(D)** 35

**Answer:** C

**Solution:**

$R = \lbrace (-2, a), (-1, b), (0, c), (1, d), (2, e)\rbrace$

$a = \lbrace -2, -1, 0, 1, 2, 3, 4\rbrace$; $b = \lbrace -2, -1, 0, 1, 2, 3, 4\rbrace$

$c = \lbrace -2, -1, 0, 1, 2\rbrace$; $d = \lbrace -2, -1, 0\rbrace$

$e = \lbrace -2\rbrace$

$\therefore$ No. of elements in R $= 7 + 7 + 5 + 3 + 1 = 23 = \ell$

Minimum number of element to be added to make it reflexive $= m = 4 \Rightarrow \lbrace (1, 1), (2, 2), (3, 3), (4, 4)\rbrace$

minimum number of element to be added to make it symmetric $= n = 6$

for 'n'

$\Rightarrow R = \lbrace (3, -2), (4, -2), (2, -1), (2, 0), (3, -1), (4, -1)\rbrace$

$\therefore \ell + m + n = 23 + 4 + 6 = 33$


---

## Q7 · Differential Equations · OK · PDF page 4

Let $y = y(x)$ be the solution of the differential equation $x^4dy + \left(4x^3y + 2\sin x\right)dx = 0, x \gt 0, y\left(\frac{\pi}{2}\right) = 0$. Then $\pi^4y\left(\frac{\pi}{3}\right)$ is equal to :

- **(A)** 81 ✅
- **(B)** 92
- **(C)** 64
- **(D)** 72

**Answer:** A

**Solution:**

$\left(x^4dy + 4x^3ydx\right) = -2\sin x\,dx$

$\Rightarrow \int d\left(x^4y\right) = \int -2\sin x\,dx$

$\Rightarrow x^4y = 2\cos x + c$

$\Rightarrow x^4f(x) = 2\cos x + c$

As $f\left(\frac{\pi}{2}\right) = 0$

So, $c = 0$

$\left(\frac{\pi}{3}\right)^4f\left(\frac{\pi}{3}\right) = 2\cos\frac{\pi}{3}$

$\pi^4f\left(\frac{\pi}{3}\right) = 81$


---

## Q8 · Complex Numbers and Quadratic Equations · OK · PDF page 4

If $\alpha$ and $\beta(\alpha \lt \beta)$ are the roots of the equation $\left(-2 + \sqrt{3}\right)\left(\left|\sqrt{x} - 3\right|\right) + \left(x - 6\sqrt{x}\right) + \left(9 - 2\sqrt{3}\right) = 0$, $x \ge 0$, then $\sqrt{\frac{\beta}{\alpha}} + \sqrt{\alpha\beta}$ is equal to :

- **(A)** 8
- **(B)** 9
- **(C)** 10 ✅
- **(D)** 11

**Answer:** C

**Solution:**

$\left(x - 6\sqrt{x} + 9\right) - \left(2 - \sqrt{3}\right)\left|\sqrt{x} - 3\right| - 2\sqrt{3} = 0$

$\Rightarrow \left|\sqrt{x} - 3\right|^2 - \left(2 - \sqrt{3}\right)\left|\sqrt{x} - 3\right| - 2\sqrt{3} = 0$

$\Rightarrow \left|\sqrt{x} - 3\right| = 2$ or $\left|\sqrt{x} - 3\right| = -\sqrt{3}$ (not possible)

$\Rightarrow \sqrt{x} = 1$ or 5

$\Rightarrow x = 1$ or 25

$\Rightarrow \alpha = 1$ and $\beta = 25$

<b>Aliter:</b>

Let .., let $\sqrt{x} = t \Rightarrow t \ge 3$

$\left(\sqrt{3} - 2\right)(t - 3) + (t - 3)^2 - 2\sqrt{3} = 0$

Let $t - 3 = u$

$u^2 + \left(\sqrt{3} - 2\right)u - 2\sqrt{3} = 0$

$u = 2$, or $u = -\sqrt{3}$

$\Rightarrow t - 3 = 2$ or $t - 3 = -\sqrt{3}$

$\Rightarrow t = 5$ or $t = 3 - \sqrt{3}$ (rejected)

$\Rightarrow x = 25$

Now let $0 \lt x \lt 9$,

$-\left(\sqrt{3} - 2\right)(t - 3) + (t - 3)^2 - 2\sqrt{3} = 0$

let $t - 3 = u$

$u^2 - \left(\sqrt{3} - 2\right)u - 2\sqrt{3} = 0$

$\Rightarrow u = \sqrt{3}$ or $u = -2$

$\Rightarrow t = 3 + \sqrt{3}$ (rejected) or $t - 3 = -2$

$t = 1 \Rightarrow x = 1$

$\alpha = 1, \beta = 25$

Now $\sqrt{\frac{\beta}{\alpha}} + \sqrt{\alpha\beta} = \sqrt{25} + \sqrt{25} = 10$


---

## Q9 · Continuity and Differentiability · OK · PDF page 5

Let $f(x) = \begin{cases} \frac{ax^2 + 2ax + 3}{4x^2 + 4x - 3}, & x \ne -\frac{3}{2}, \frac{1}{2} \\ b & x = -\frac{3}{2}, \frac{1}{2} \end{cases}$ be continuous at $x = -\frac{3}{2}$. If $f \circ f(x) = \frac{7}{5}$, then x is equal to :

- **(A)** 2
- **(B)** 1 ✅
- **(C)** 0
- **(D)** 1.4

**Answer:** B

**Solution:**

$f(x) = \begin{cases} \frac{ax^2 + 2ax + 3}{(2x - 1)(2x + 3)} & ; x \ne \frac{-3}{2}, \frac{1}{2} \\ b & ; x = \frac{-3}{2}, \frac{1}{2} \end{cases}$

for continuous at $x = \frac{-3}{2}$

LHL = RHL = $f\left(\frac{-3}{2}\right)$

$\Rightarrow \lim_{x \to \frac{-3}{2}} \frac{\left(ax^2 + 2ax + 3\right)}{(2x - 1)(2x + 3)}$

at $x = \frac{-3}{2} \Rightarrow$ Numerator = 0

$a\left(\frac{-3}{2}\right)^2 + 2a\left(\frac{-3}{2}\right) + 3 = 0$

$\frac{9}{4}a - 3a + 3 = 0$

$\frac{3a}{4} = 3 \Rightarrow a = 4$

$\therefore f(x) = \begin{cases} \frac{4x^2 + 8x + 3}{(2x - 1)(2x + 3)} & ; x \ne \frac{-3}{2}, \frac{1}{2} \\ b & ; x = \frac{-3}{2}, \frac{1}{2} \end{cases}$

$f(x) = \begin{cases} \frac{(2x + 1)(2x + 3)}{(2x - 1)(2x + 3)} & ; x \ne \frac{-3}{2}, \frac{1}{2} \\ b & ; x = \frac{-3}{2}, \frac{1}{2} \end{cases}$

$f \circ f(x) = f\left(\frac{2x + 1}{2x - 1}\right) = \frac{2\left(\frac{2x + 1}{2x - 1}\right) + 1}{2\left(\frac{2x + 1}{2x - 1}\right) - 1}$

$= \frac{6x + 1}{2x + 3} = \frac{7}{5}$

So $x = 1$ Ans.


---

## Q10 · Integrals · OK · PDF page 6

The value of the integral $\int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} \frac{dx}{1 + \sqrt[3]{\tan 2x}}$ is :

- **(A)** $\frac{\pi}{12}$ ✅
- **(B)** $\frac{\pi}{18}$
- **(C)** $\frac{\pi}{6}$
- **(D)** $\frac{\pi}{3}$

**Answer:** A

**Solution:**

$I = \int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} \frac{dx}{1 + \sqrt[3]{\tan 2x}}$ ....(1)

Apply king

$I = \int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} \frac{dx}{1 + \sqrt[3]{\tan 2\left(\frac{\pi}{4} - x\right)}}$

$= \int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} \frac{dx}{1 + \sqrt[3]{\cot 2x}}$ ....(2)

Add (1) + (2) $\Rightarrow 2I = \int_{\frac{\pi}{24}}^{\frac{5\pi}{24}} (1)dx$

$I = \frac{1}{2}\left(\frac{\pi}{6}\right) = \frac{\pi}{12}$


---

## Q11 · Determinants · OK · PDF page 7

Among the statements :

I : If $\begin{vmatrix} 1 & \cos\alpha & \cos\beta \\ \cos\alpha & 1 & \cos\gamma \\ \cos\beta & \cos\gamma & 1 \end{vmatrix} = \begin{vmatrix} 0 & \cos\alpha & \cos\beta \\ \cos\alpha & 0 & \cos\gamma \\ \cos\beta & \cos\gamma & 0 \end{vmatrix}$, then $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = \frac{3}{2}$, and

II : If $\begin{vmatrix} x^2 + x & x + 1 & x - 2 \\ 2x^2 + 3x - 1 & 3x & 3x - 3 \\ x^2 + 2x + 3 & 2x - 1 & 2x - 1 \end{vmatrix} = px + q$, then $p^2 = 196q^2$,

- **(A)** both are false ✅
- **(B)** only II is true
- **(C)** both are true
- **(D)** only I is true

**Answer:** A

**Solution:**

Let $\cos\alpha = x$, $\cos\beta = y$, $\cos\gamma = z$

$\begin{vmatrix} 0 & x & y \\ x & 0 & z \\ y & z & 0 \end{vmatrix} = \begin{vmatrix} 1 & x & y \\ x & 1 & z \\ y & z & 1 \end{vmatrix}$

Expanding both sides, we get

$x^2 + y^2 + z^2 = 1$

i.e. $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$

Statement 1 is false

Now,

$\begin{vmatrix} x^2 + x & 1 + x & x - 2 \\ 2x^2 + 3x - 1 & 3x & 3x - 3 \\ x^2 + 2x + 3 & 2x - 1 & 2x - 1 \end{vmatrix} = px + q$

Put $x = 0$ both sides

$q = \begin{vmatrix} 0 & 1 & -2 \\ -1 & 0 & -3 \\ 3 & -1 & -1 \end{vmatrix}$

$\Rightarrow q = -12$

Now put $x = 1$ both sides

$p + q = \begin{vmatrix} 2 & 2 & -1 \\ 4 & 3 & 0 \\ 6 & 1 & 1 \end{vmatrix} = 12$

$\Rightarrow p = 24$

Now $\frac{p^2}{q^2} = \left(\frac{24}{12}\right)^2 = 4 \Rightarrow p^2 = 4q^2$

$\Rightarrow p^2 \ne 196q^2$

Statement (2) is false

Correct option (1)


---

## Q12 · Binomial Theorem · OK · PDF page 8

The value of $\frac{{}^{100}C_{50}}{51} + \frac{{}^{100}C_{51}}{52} + \ldots + \frac{{}^{100}C_{100}}{101}$ is :

- **(A)** $\frac{2^{101}}{100}$
- **(B)** $\frac{2^{100}}{100}$
- **(C)** $\frac{2^{101}}{101}$
- **(D)** $\frac{2^{100}}{101}$ ✅

**Answer:** D

**Solution:**

$S = \sum_{r=50}^{100} \frac{{}^{100}C_r}{r + 1} = \sum_{r=50}^{100} \frac{1}{r + 1} \cdot \frac{r + 1}{101} \cdot {}^{101}C_{r+1}$

$S = \frac{1}{101}\sum_{r=50}^{100} {}^{101}C_{r+1}$

$= \frac{1}{101} \times \frac{2^{101}}{2} = \frac{2^{100}}{101}$

Option (4)


---

## Q13 · Statistics · OK · PDF page 8

Let the mean and variance of 8 numbers $-10, -7, -1, x, y, 9, 2, 16$ be $\frac{7}{2}$ and $\frac{293}{4}$, respectively. Then the mean of 4 numbers $x, y, x + y + 1, |x - y|$ is:

- **(A)** 11 ✅
- **(B)** 9
- **(C)** 10
- **(D)** 12

**Answer:** A

**Solution:**

Mean $= \frac{-18 + x + y + 2 + 9 + 16}{8} = \frac{7}{2}$

$= \frac{x + y + 9}{8} = \frac{7}{2} \Rightarrow x + y + 9 = 28$ ....(1)

Variance $= \frac{\sum z_i^2}{8} - (\mu)^2 = \frac{293}{4}$

$\Rightarrow \frac{10^2 + 7^2 + 1^2 + x^2 + y^2 + 2^2 + 9^2 + 16^2}{8} - \left(\frac{7}{2}\right)^2 = \frac{293}{4}$ ....(2)

Solving (1) &amp; (2) $\Rightarrow x = 12, y = 7$

Mean of $(1 + x + y), x, y, |y - x|$ is

$\Rightarrow \frac{20 + 12 + 7 + 5}{4} = \frac{44}{4} = 11$

Option (1)


---

## Q14 · Binomial Theorem · OK · PDF page 8

The sum of all possible values of $n \in \mathbb{N}$, so that the coefficients of $x, x^2$ and $x^3$ in the expansion of $\left(1 + x^2\right)^2(1 + x)^n$, are in arithmetic progression is :

- **(A)** 3
- **(B)** 7
- **(C)** 12
- **(D)** 9 ✅

**Answer:** D

**Solution:**

$\left(x^4 + 2x^2 + 1\right)\left({}^nC_0x^0 + {}^nC_1x^1 + {}^nC_2x^2 + {}^nC_3x^3 + \ldots\right)$

Coefficient $x \Rightarrow {}^nC_1$,

coeff. of $x^2 \Rightarrow 2 + {}^nC_2$

$2 + \frac{n(n - 1)}{2}$

Coeff. of $x^3 = 2 \cdot {}^nC_1 + {}^nC_3$

$= 2n + \frac{n(n - 1)(n - 2)}{6}$ (if $n \ge 3$)

Now according to question

$n + 2n + \frac{n(n - 1)(n - 2)}{6} = 2\left[2 + \frac{n(n - 1)}{2}\right]$

$3n + \frac{n(n - 1)(n - 2)}{6} = 4 + n(n - 1)$

$\Rightarrow n^3 - 9n^2 + 26n - 24 = 0$

$\Rightarrow n = 2, 3, 4 \Rightarrow n = 3, 4$

Now checking for $n = 2$

Coeff. of x = 2, Coeff. of $x^2 = 3$, Coeff. of $x^3 = 4$ $\Rightarrow$ are in A.P.

$\Rightarrow n = 2$ is also the correct choice

Required sum of values of 'n'

$= 2 + 3 + 4 = 9$

Option (4)


---

## Q15 · Three Dimensional Geometry · OK · PDF page 9

The vertices B and C of a triangle ABC lie on the line $\frac{x}{1} = \frac{1 - y}{-2} = \frac{z - 2}{3}$. The coordinates of A and B are $(1, 6, 3)$ and $(4, 9, \alpha)$ respectively and C is at a distance of 10 units from B. The area (in sq. units) of $\Delta ABC$ is:

- **(A)** $5\sqrt{13}$ ✅
- **(B)** $15\sqrt{13}$
- **(C)** $20\sqrt{13}$
- **(D)** $10\sqrt{13}$

**Answer:** A

**Solution:**

$\frac{4}{1} = \frac{9 - 1}{2} = \frac{\alpha - 2}{3} \Rightarrow \alpha = 14$

<img src="images/jeemain-2026-01-23-s1-mat-q15/1.png" alt="triangle A(1, 6, 3), B(4, 9, 14), C with foot of perpendicular D(λ, 2λ + 1, 3λ + 2) on BC">

$\overrightarrow{AD} \cdot \left(\hat{i} + 2\hat{j} + 3\hat{k}\right) = 0$

$(\lambda - 1)\hat{i} + (2\lambda - 5)\hat{j} + (3\lambda - 1)\hat{k} = \overrightarrow{AD}$

$\Rightarrow \lambda - 1 + 4\lambda - 10 + 9\lambda - 3 = 0$

$\Rightarrow 14\lambda = 14 \Rightarrow \lambda = 1$

$D = (1, 3, 5)$

$AD = \sqrt{3^2 + 2^2} = \sqrt{13}$

$Ar(\Delta ABC) = \frac{1}{2} \times \sqrt{13} \times 10 = 5\sqrt{13}$

Option (1)


---

## Q16 · Trigonometric Functions · OK · PDF page 10

Number of solutions of $\sqrt{3}\cos 2\theta + 8\cos\theta + 3\sqrt{3} = 0, \theta \in [-3\pi, 2\pi]$ is:

- **(A)** 0
- **(B)** 5 ✅
- **(C)** 3
- **(D)** 4

**Answer:** B

**Solution:**

$\sqrt{3}\left(2\cos^2\theta - 1\right) + 8\cos\theta + 3\sqrt{3} = 0$

$2\sqrt{3}\cos^2\theta + 8\cos\theta + 2\sqrt{3} = 0$

$\left(\sqrt{3}\cos\theta + 1\right)\left(\cos\theta + \sqrt{3}\right) = 0$

$\cos\theta = -\frac{1}{\sqrt{3}}$

as $-\sqrt{3}$ (reject)

$\therefore \theta$ will have 5 value in $[-3\pi, 2\pi]$

Ans. $= 5 \Rightarrow$ option (2)


---

## Q17 · Complex Numbers and Quadratic Equations · OK · PDF page 10

Let $S = \lbrace z : 3 \le |2z - 3(1 + i)| \le 7\rbrace$ be a set of complex numbers. Then $\min_{z \in S}\left|\left(z + \frac{1}{2}(5 + 3i)\right)\right|$ is equal to :

- **(A)** $\frac{1}{2}$
- **(B)** $\frac{3}{2}$ ✅
- **(C)** 2
- **(D)** $\frac{5}{2}$

**Answer:** B

**Solution:**

$\frac{3}{2} \le \left|z - \frac{3}{2}(1 + i)\right| \le \frac{7}{2}$

<img src="images/jeemain-2026-01-23-s1-mat-q17/1.png" alt="annulus centred at C(3/2, 3/2) with outer radius 7/2; P(-5/2, -3/2) joined to C, B where PC meets the outer circle">

$\min_{z \in S}\left|z - \left(\frac{-5}{2} - \frac{3}{2}i\right)\right| = PB$

$PB = PC - \frac{7}{2} \Rightarrow 5 - \frac{7}{2} \Rightarrow \frac{3}{2}$

Option (2)


---

## Q18 · Trigonometric Functions · OK · PDF page 11

Let $\alpha$ and $\beta$ respectively be the maximum and the minimum values of the function $f(\theta) = 4\left(\sin^4\left(\frac{7\pi}{2} - \theta\right) + \sin^4(11\pi + \theta)\right) - 2\left(\sin^6\left(\frac{3\pi}{2} - \theta\right) + \sin^6(9\pi - \theta)\right), \theta \in \mathbb{R}$. Then $\alpha + 2\beta$ is equal to :

- **(A)** 4
- **(B)** 5 ✅
- **(C)** 3
- **(D)** 6

**Answer:** B

**Solution:**

$f(\theta) = 4\left(\sin^4\left(\frac{7\pi}{2} - \theta\right) + \sin^4(11\pi + \theta)\right) - 2\left(\sin^6\left(\frac{3\pi}{2} - \theta\right) + \sin^6(9\pi - \theta)\right)$

$f(\theta) = 4\left(\cos^4(\theta) + \sin^4(\theta)\right) - 2\left(\cos^6\theta + \sin^6\theta\right)$

$f(\theta) = 4\left(1 - 2\sin^2\theta\cos^2\theta\right) - 2\left(1 - 3\sin^2\theta\cos^2\theta\right)$

$f(\theta) = 2 - 2\sin^2\theta\cos^2\theta$

$f(\theta) = 2 - \frac{\sin^2(2\theta)}{2}$

$\alpha = f(\theta)_{max} = 2$

$\beta = f(\theta)_{min} = \frac{3}{2}$

$\Rightarrow \alpha + 2\beta = 5$

Ans. = 5 option (2)


---

## Q19 · Complex Numbers and Quadratic Equations · OK · PDF page 11

A building construction work can be completed by two masons A and B together in 22.5 days. Mason A alone can complete the construction work in 24 days less than mason B alone. Then mason A alone will complete the construction work in:

- **(A)** 24 days
- **(B)** 42 days
- **(C)** 30 days
- **(D)** 36 days ✅

**Answer:** D

**Solution:**

Let time taken by mason A alone to complete the work in x days so, mason B along take x + 24 days

work done by A in 1 day $= \frac{1}{x}$

work done by B in 1 day $= \frac{1}{x + 24}$

so work done by A + B in 1 day $= \frac{1}{22.5}$

So, $\frac{1}{x} + \frac{1}{x + 24} = \frac{2}{45}$

$x^2 - 21x - 540 = 0$

$x = 36$ &amp; $x = -15$ (rejected)

Ans. = 36 option (4)


---

## Q20 · Three Dimensional Geometry · OK · PDF page 12

Let the direction cosines of two lines satisfy the equations: $4\ell + m - n = 0$ and $2mn + 10n\ell + 3\ell m = 0$. Then the cosine of the acute angle between these lines is :

- **(A)** $\frac{10}{\sqrt{38}}$
- **(B)** $\frac{20}{3\sqrt{38}}$
- **(C)** $\frac{10}{7\sqrt{38}}$
- **(D)** $\frac{10}{3\sqrt{38}}$ ✅

**Answer:** D

**Solution:**

Direction cosines of two lines satisfy the equation

$\Rightarrow 4\ell + m - n = 0$ ....(1)

$2mn + 10n\ell + 3\ell m = 0$ ....(2)

&amp; we know

$\Rightarrow \ell^2 + m^2 + n^2 = 1$ ....(3)

$\Rightarrow n = 4\ell + m$ putting in eqn. (2)

$\Rightarrow n(2m + 10\ell) + 3\ell m = 0$

$\Rightarrow (4\ell + m)(2m + 10\ell) + 3\ell m = 0$

$\Rightarrow 8\ell m + 40\ell^2 + 2m^2 + 10\ell m + 3\ell m = 0$

$\Rightarrow 40\ell^2 + 21\ell m + 2m^2 = 0$

$\Rightarrow (8\ell + m)(5\ell + 2m) = 0$

<b>Case 1:</b> $8\ell + m = 0 \Rightarrow m = -8\ell$

<b>Case 2:</b> $5\ell + 2m = 0 \Rightarrow m = \frac{-5}{2}\ell$

So direction ratio of $L_1$ is $\ell, -8\ell, -4\ell$

&amp; direction ratio of $L_2$ is $\ell, \frac{-5\ell}{2}, \frac{3\ell}{2}$

$\cos\theta = \left|\frac{\ell^2 + 20\ell^2 - 6\ell^2}{\sqrt{\ell^2 + 64\ell^2 + 16\ell^2}\sqrt{\ell^2 + \frac{25\ell^2}{4} + \frac{9\ell^2}{4}}}\right|$

$= \frac{15\ell^2}{(9\ell)\frac{\sqrt{38}\ell}{2}} = \frac{10}{3\sqrt{38}}$

Ans. $= \frac{10}{3\sqrt{38}}$


---

## Q21 · Determinants · OK · PDF page 12

Let $|A| = 6$, where A is a $3 \times 3$ matrix. If $\left|\text{adj}\left(3\,\text{adj}\left(A^2 \cdot \text{adj}(2A)\right)\right)\right| = 2^m \cdot 3^n, m, n \in \mathbb{N}$, then $m + n$ is equal to \_\_\_\_ .


**Answer:** 62 (± 0)

**Solution:**

$\text{adj}\,2A = 2^2\,\text{adj}\,A \because \text{adj}\,kA = k^{n-1}(\text{adj}\,A)$

$= 4\,\text{adj}\,A$

Now $A^2(\text{adj}\,2A) = 4A^2(\text{adj}\,A) = 4A \cdot (A \cdot \text{adj}\,A)$

$= 4A|A|I_3$

$= 24A$

Now 3 adj $\left(A^2(\text{adj}\,2A)\right) = 3\,\text{adj}(24A)$

$= 3 \cdot (24)^2\,\text{adj}\,A$

Now $\left|\text{adj}\left(3\,\text{adj}\left(A^2(\text{adj}\,2A)\right)\right)\right|$

$= \left|\text{adj}\left(3 \cdot (24)^2\,\text{adj}\,A\right)\right|$

$= \left|3 \cdot (24)^2\,\text{adj}\,A\right|^2$

$= \left(\left(3 \cdot (24)^2\right)^3 \cdot |\text{adj}\,A|\right)^2$

$= \left(3 \cdot (24)^2\right)^6 \cdot \left(|A|^2\right)^2$

$= 3^6 \cdot \left(3 \cdot 2^3\right)^{12} \cdot 6^4$

$= 3^{22} \cdot 2^{40}$

$\Rightarrow m = 40, n = 22$

$m + n = 62$


---

## Q22 · Application of Integrals · OK · PDF page 13

Let the area of the region bounded by the curve $y = \max\lbrace\sin x, \cos x\rbrace$, lines $x = 0, x = \frac{3\pi}{2}$, and the x-axis be A. Then, $A + A^2$ is equal to


**Answer:** 12 (± 0)

**Solution:**

<img src="images/jeemain-2026-01-23-s1-mat-q22/1.png" alt="y = max{sin x, cos x} from 0 to 3π/2, shaded, crossing points π/4 and 5π/4">

$A = \int_0^{\pi/4} \cos x\,dx + \int_{\pi/4}^{\pi} \sin x\,dx + \int_{\pi}^{5\pi/4} -\sin x\,dx + \int_{5\pi/4}^{3\pi/2} -\cos x\,dx$

$A = (\sin x)_0^{\pi/4} + (\cos x)_{\pi}^{\pi/4} + (\cos x)_{\pi}^{5\pi/4} + (\sin x)_{3\pi/2}^{5\pi/4}$

$A = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + 1 + 1 - \frac{1}{\sqrt{2}} + 1 - \frac{1}{\sqrt{2}} = 3$

$A^2 + A = 12$


---

## Q23 · Differential Equations · OK · PDF page 13

Let f be a twice differentiable non-negative function such that $(f(x))^2 = 25 + \int_0^x \left((f(t))^2 + (f'(t))^2\right)dt$. Then the mean of $f(\log_e(1)), f(\log_e(2)), \ldots, f(\log_e(625))$ is equal to \_\_\_\_ .


**Answer:** 1565 (± 0)

**Solution:**

$2f(x)f'(x) = f^2(x) + (f'(x))^2$

$\Rightarrow (f(x) - f'(x))^2 = 0$

$\Rightarrow f(x) = f'(x)$

$\Rightarrow \ln(f(x)) = x + c \Rightarrow f(x) = c'e^x$

$f(0) = 5 \Rightarrow f(x) = 5e^x$

Mean $= \frac{f(\ln 1) + f(\ln 2) + \ldots + f(\ln 625)}{625}$

$= \frac{5[1 + 2 + \ldots + 625]}{625} = 1565$


---

## Q24 · Probability · OK · PDF page 14

From the first 100 natural numbers, two numbers first a and then b are selected randomly without replacement. If the probability that $a - b \ge 10$ is $\frac{m}{n}$, $\gcd(m, n) = 1$, then $m + n$ is equal to \_\_\_\_ .


**Answer:** 311 (± 0)

**Solution:**

$a - b \ge 10$

Total cases $= 100 \times 99$

Fav. Cases $= 1 + 2 + 3 + \ldots 90$

Req. Prob $= \frac{1 + 2 + \ldots + 90}{100 \times 99}$

$\frac{m}{n} = \frac{90\left(\frac{91}{2}\right)}{100(99)} = \frac{91}{220}$

$m + n = 311$


---

## Q25 · Permutations and Combinations · OK · PDF page 14

The number of 4-letter words, with or without meaning, which can be formed using the letters PQRPQRSTUVP, is \_\_\_\_ .


**Answer:** 1422 (± 0)

**Solution:**

$P \rightarrow 3, Q \rightarrow 2, R \rightarrow 2$, S, T, U, V

<b>Case I</b> 3 alike, 1 different

${}^1C_1 \times {}^6C_1 \times \frac{4!}{3!} = 24$

<b>Case II</b> 2 alike, 2 alike

${}^3C_2 \times \frac{4!}{2!2!} = 18$

<b>Case III</b> 2 alike, 2 different

${}^3C_1 \times {}^6C_2 \times \frac{4!}{2!} = 540$

<b>Case IV</b> All 4 different

${}^7C_4 \times 4! = 840$

Total words = 1422
