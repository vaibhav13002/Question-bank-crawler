# 20 Jul 2021 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-07-20-s2/resonance_Mathematics-v1.pdf`


---

## Q1 · Differential Equations · OK · PDF page 2

Let $y = y(x)$ satisfies the equation $\frac{dy}{dx} - |A| = 0$, for all $x \gt 0$, where $A = \begin{bmatrix} y & \sin x & 1 \\ 0 & -1 & 1 \\ 2 & 0 & \frac{1}{x} \end{bmatrix}$.

If $y(\pi) = \pi + 2$, then the value of $y\left(\frac{\pi}{2}\right)$ is :

- **(A)** $\frac{\pi}{2} - \frac{4}{\pi}$
- **(B)** $\frac{3\pi}{2} - \frac{1}{\pi}$
- **(C)** $\frac{\pi}{2} - \frac{1}{\pi}$
- **(D)** $\frac{\pi}{2} + \frac{4}{\pi}$ ✅

**Answer:** D

**Solution:**

$|A| = y\left(-\frac{1}{x}\right) - \sin x(-2) + 1(+2)$

$|A| = -\frac{y}{x} + 2\sin x + 2$

$\Rightarrow \frac{dy}{dx} - \left(-\frac{y}{x} + 2\sin x + 2\right) = 0$

$\Rightarrow \frac{dy}{dx} + \frac{y}{x} - 2(\sin x + 1) = 0$

I.F. $= e^{\int \frac{1}{x}dx} = x$

$yx = \int 2(\sin x + 1)x\,dx$

$\Rightarrow yx = 2\left[\int x\,dx + \int x\sin x\,dx\right]$

$\Rightarrow yx = 2\left[\frac{x^2}{2} + (-x\cos x + \sin x)\right] + c$

$\Rightarrow yx = x^2 - 2x\cos x + 2\sin x + c$

At $x = \pi,\ y = \pi + 2$

$\Rightarrow (\pi + 2)\pi = \pi^2 + 2\pi + c$

$\Rightarrow \pi^2 + 2\pi = \pi^2 + 2\pi + c$

$\Rightarrow c = 0$

At $x = \frac{\pi}{2}$

$\Rightarrow y \cdot \frac{\pi}{2} = \left(\frac{\pi}{2}\right)^2 - 0 + 2 + 0 \Rightarrow y \cdot \frac{\pi}{2} = \left(\frac{\pi}{2}\right)^2 + 2$

$\Rightarrow y = \frac{\pi}{2} + \frac{4}{\pi}$


---

## Q2 · Integrals · OK · PDF page 2

If $[x]$ denotes the greatest integer less than or equal to $x$, then the value of the integral $\int_{-\pi/2}^{\pi/2}\left[[x] - \sin x\right]dx$ is equal to :

- **(A)** $-\pi$ ✅
- **(B)** 1
- **(C)** $\pi$
- **(D)** 0

**Answer:** A

**Solution:**

$\int_{-\pi/2}^{\pi/2}\left[[x] - \sin x\right]dx$

$= \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\left([-\sin x] + [x]\right)dx \quad (\because [x + I] = [x] + I)$

Use property $\int_{-a}^{a} f(x)dx = \int_0^a (f(x) + f(-x))dx$

$= \int_0^{\frac{\pi}{2}}\left([-\sin x] + [x] + [\sin x] + [-x]\right)dx$

$= \int_0^{\frac{\pi}{2}}(-1 - 1)dx \qquad \{\because [x] + [-x] = -1,\ x \notin I\}$

$= -2(x)_0^{\frac{\pi}{2}}$

$= -\pi$


---

## Q3 · Three Dimensional Geometry · OK · PDF page 4

The lines $x = ay - 1 = z - 2$ and $x = 3y - 2 = bz - 2$, $(ab \ne 0)$ are coplanar if :

- **(A)** $a = 1,\ b \in R - \{0\}$
- **(B)** $a = 2,\ b = 3$
- **(C)** $b = 1,\ a \in R - \{0\}$ ✅
- **(D)** $a = 2,\ b = 2$

**Answer:** C

**Solution:**

$\frac{x - 0}{1} = \frac{y - \frac{1}{a}}{\frac{1}{a}} = \frac{z - 2}{1}$ .......(1)

$\frac{x - 0}{1} = \frac{y - \frac{2}{3}}{\frac{1}{3}} = \frac{z - \frac{2}{b}}{\frac{1}{b}}$ ........(2)

For coplanar :

$\begin{vmatrix} a_2 - a_1 & b_2 - b_1 & c_2 - c_1 \\ \ell_1 & m_1 & n_1 \\ \ell_2 & m_2 & n_2 \end{vmatrix} = 0$

$\begin{vmatrix} 0 & \frac{2}{3} - \frac{1}{a} & \frac{2}{b} - 2 \\ 1 & \frac{1}{a} & 1 \\ 1 & \frac{1}{3} & \frac{1}{b} \end{vmatrix} = 0$

$\Rightarrow -\left(\frac{2}{3} - \frac{1}{a}\right)\left\{\frac{1}{b} - 1\right\} + \left(\frac{2}{b} - 2\right)\left\{\frac{1}{3} - \frac{1}{a}\right\} = 0$

$\Rightarrow \left(\frac{1}{a} - \frac{2}{3}\right)\left(\frac{1}{b} - 1\right) + \left(\frac{2}{b} - 2\right)\left(\frac{1}{3} - \frac{1}{a}\right) = 0$

$\Rightarrow (3 - 2a)(1 - b) + (2 - 2b)(a - 3) = 0$

$\Rightarrow 3 - 3b - 2a + 2ab + 2a - 6 - 2ab + 6b = 0$

$\Rightarrow 3b - 3 = 0$

$\Rightarrow b = 1,\ a \in R - \{0\}$


---

## Q4 · Trigonometric Functions · OK · PDF page 4

Let in a right angled triangle, the smallest angle be $\theta$. If a triangle formed by taking the reciprocal of its sides is also a right angled triangle, then $\sin\theta$ is equal to :

- **(A)** $\frac{\sqrt{5} - 1}{4}$
- **(B)** $\frac{\sqrt{5} + 1}{4}$
- **(C)** $\frac{\sqrt{5} - 1}{2}$ ✅
- **(D)** $\frac{\sqrt{2} - 1}{2}$

**Answer:** C

**Solution:**

Let $a \gt b \gt c$

<img src="images/jeemain-2021-07-20-s2-mat-q4/1.png" alt="Right-angled triangle with hypotenuse a, vertical side b and horizontal base b as drawn; the smallest angle theta is at the lower left vertex.">

$\sin\theta = \frac{c}{a}$

$\frac{1}{a} \lt \frac{1}{b} \lt \frac{1}{c}$

$\frac{1}{c^2} = \frac{1}{a^2} + \frac{1}{b^2}$

$1 = \frac{c^2}{a^2} + \frac{c^2}{b^2}$

$1 = \frac{c^2}{a^2} + \frac{c^2}{a^2 - c^2}$ [As $a^2 = b^2 + c^2$]

$1 = \sin^2\theta + \frac{1}{\frac{a^2}{c^2} - 1} = \sin^2\theta + \frac{1}{\mathrm{cosec}^2\theta - 1}$

$1 = \frac{1 - \sin^2\theta + 1}{\mathrm{cosec}^2\theta - 1} \Rightarrow \sin^2\theta + \mathrm{cosec}^2\theta = 3$

Let $\sin^2\theta = t$

$t + \frac{1}{t} = 3$

solving above equation we get

$t = \frac{3 - \sqrt{5}}{2},\ \frac{3 + \sqrt{5}}{2}$ (rejected)

so, $\sin\theta = \sqrt{\frac{3 - \sqrt{5}}{2}} \Rightarrow \sin\theta = \frac{\sqrt{5} - 1}{2}$


---

## Q5 · Integrals · OK · PDF page 6

Let $g(t) = \int_{-\pi/2}^{\pi/2} \cos\left(\frac{\pi}{4}t + f(x)\right)dx$, where $f(x) = \log_e\left(x + \sqrt{x^2 + 1}\right)$, $x \in R$. Then which one of the following is correct ?

- **(A)** $\sqrt{2}g(1) = g(0)$ ✅
- **(B)** $g(1) + g(0) = 0$
- **(C)** $g(1) = \sqrt{2}\,g(0)$
- **(D)** $g(1) = g(0)$

**Answer:** A

**Solution:**

$g(t) = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos\left(\frac{\pi}{4}t + f(x)\right)dx,\ f(x) = \log_e\left(x + \sqrt{x^2 + 1}\right)$

Put $t = 1$ in $g(t)$, we get

$g(1) = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos\left[\frac{\pi}{4} + \log_e\left(x + \sqrt{x^2 + 1}\right)\right]dx$

Put $t = 0$ in $g(t)$, we get

$g(0) = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos\left[\log_e\left(x + \sqrt{x^2 + 1}\right)\right]dx$

$g(1) = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \left[\frac{1}{\sqrt{2}}\cos\left(\log_e\left(x + \sqrt{x^2 + 1}\right)\right) - \frac{1}{\sqrt{2}}\sin\left(\log_e\left(x + \sqrt{x^2 + 1}\right)\right)\right]dx$

since, $\sin\left(\log_e\left(x + \sqrt{x^2 + 1}\right)\right)$ is odd function

So $g(1) = \frac{1}{\sqrt{2}}\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \cos\left(\log_e\left(x + \sqrt{x^2 + 1}\right)\right)dx$

$\sqrt{2}\,g(1) = g(0)$


---

## Q6 · Conic Sections · OK · PDF page 6

Let P be a variable point on the parabola $y = 4x^2 + 1$. Then, the locus of the mid-point of the point P and the foot of the perpendicular drawn from the point P to the line $y = x$ is :

- **(A)** $2(3x - y)^2 + (x - 3y) + 2 = 0$ ✅
- **(B)** $2(x - 3y)^2 + (3x - y) + 2 = 0$
- **(C)** $(3x - y)^2 + (x - 3y) + 2 = 0$
- **(D)** $(3x - y)^2 + 2(x - 3y) + 2 = 0$

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-07-20-s2-mat-q6/1.png" alt="Parabola y = 4x^2 + 1 with the point P(t, 4t^2 + 1), the line y = x, and the foot of the perpendicular from P to the line marked Q.">

Let $P(t, 4t^2 + 1)$

foot of perpendiculars from P to $y = x$ is

$Q\left(\frac{4t^2 + t + 1}{2}, \frac{4t^2 + t + 1}{2}\right)$

$\Rightarrow$ mid point of P and Q is

$M\left(\frac{4t^2 + 3t + 1}{4}, \frac{12t^2 + t + 3}{4}\right)$

Locus of M is $2(3x - y)^2 + (x - 3y) + 2 = 0$


---

## Q7 · Inverse Trigonometric Functions · OK · PDF page 7

The value of $\tan\left(2\tan^{-1}\left(\frac{3}{5}\right) + \sin^{-1}\left(\frac{5}{13}\right)\right)$ is equal to :

- **(A)** $\frac{-181}{69}$
- **(B)** $\frac{220}{21}$ ✅
- **(C)** $\frac{151}{63}$
- **(D)** $\frac{-291}{76}$

**Answer:** B

**Solution:**

$\tan\left(\tan^{-1}\frac{\frac{6}{5}}{1 - \frac{9}{25}} + \tan^{-1}\frac{5}{12}\right)$

$\tan\left(\tan^{-1}\left(\frac{15}{8}\right) + \tan^{-1}\left(\frac{5}{12}\right)\right) = \frac{\frac{15}{8} + \frac{5}{12}}{1 - \frac{15}{8}\cdot\frac{5}{12}} = \frac{220}{21}$


---

## Q8 · Integrals · OK · PDF page 7

If $f : R \to R$ is given by $f(x) = x + 1$, then the value of

$\lim_{n \to \infty}\left[f(0) + f\left(\frac{5}{n}\right) + f\left(\frac{10}{n}\right) + \ldots\ldots + f\left(\frac{5(n - 1)}{n}\right)\right]$ is :

- **(A)** $\frac{3}{2}$
- **(B)** $\frac{7}{2}$ ✅
- **(C)** $\frac{5}{2}$
- **(D)** $\frac{1}{2}$

**Answer:** B

**Solution:**

$= \lim_{n \to \infty}\frac{1}{n}\sum_{r=0}^{n-1} f\left(\frac{5r}{n}\right) = \int_0^1 f(5x)dx = \int_0^1 (5x + 1)dx$

$= \left(\frac{5x^2}{2} + x\right)_0^1 = \frac{5}{2} + 1 = \frac{7}{2}$


---

## Q9 · Probability · OK · PDF page 8

Let A, B and C be three events such that the probability that exactly one of A and B occurs is $(1 - k)$, the probability that exactly one of B and C occurs is $(1 - 2k)$, the probability that exactly one of C and A occurs is $(1 - k)$ and the probability of all A, B and C occur simultaneously is $k^2$, where $0 \lt k \lt 1$. Then the probability that at least one of A, B and C occur is:

- **(A)** greater than $\frac{1}{2}$ ✅
- **(B)** exactly equal to $\frac{1}{2}$
- **(C)** greater than $\frac{1}{4}$ but less than $\frac{1}{2}$
- **(D)** greater than $\frac{1}{8}$ but less than $\frac{1}{4}$

**Answer:** A

**Solution:**

$P(A) + P(B) - 2P(A \cap B) = 1 - k$

$P(A) + P(C) - 2P(A \cap C) = 1 - 2k$

$P(B) + P(C) - 2P(B \cap C) = 1 - k$

$P(A \cup B \cup C) = P(A) + P(B) + P(C) - P(A \cap B) - P(B \cap C) - P(A \cap C) + P(A \cap B \cap C)$

$= \frac{3 - 4k}{2} + k^2 = \frac{2k^2 - 4k + 3}{2}$

$\because$ The value of $2k^2 - 4k + 3$ is greater than 1

$\therefore P(A \cup B \cup C) \gt \frac{1}{2}$


---

## Q10 · Conic Sections · OK · PDF page 9

Let $r_1$ and $r_2$ be the radii of the largest and smallest circles, respectively, which pass through the point $(-4, 1)$ and having their centres on the circumference of the circle $x^2 + y^2 + 2x + 4y - 4 = 0$. If $\frac{r_1}{r_2} = a + b\sqrt{2}$, then $a + b$ is equal to :

- **(A)** 7
- **(B)** 11
- **(C)** 5 ✅
- **(D)** 3

**Answer:** C

**Solution:**

$x^2 + y^2 + 2x + 4y - 4 = 0$

$(x + 1)^2 + (y + 2)^2 = 3^2$

General point on circumference $(3\cos\theta - 1,\ 3\sin\theta - 2)$

As centre of circle is $(-1, -2)$

So, $r = \sqrt{(3\cos\theta + 3)^2 + (3\sin\theta - 3)^2}$

$= 3\sqrt{\cos^2\theta + 1 + 2\cos\theta + \sin^2\theta + 1 - 2\sin\theta}$

$= 3\sqrt{3 + 2(\cos\theta - \sin\theta)}$

$r_1 = 3\sqrt{3 + 2\sqrt{2}}$

$r_2 = 3\sqrt{3 - 2\sqrt{2}}$

$\frac{r_1}{r_2} = \frac{3\sqrt{3 + 2\sqrt{2}}}{3\sqrt{3 - 2\sqrt{2}}} = 3 + 2\sqrt{2}$

On comparing with $\frac{r_1}{r_2} = a + b\sqrt{2}$

$a + b = 5$


---

## Q11 · Relations and Functions · OK · PDF page 9

Let $f : R - \left\{\frac{\alpha}{6}\right\} \to R$ be defined by $f(x) = \frac{5x + 3}{6x - \alpha}$. Then the value of $\alpha$ for which $(f \circ f)(x) = x$, for all $x \in R - \left\{\frac{\alpha}{6}\right\}$, is :

- **(A)** No such $\alpha$ exists
- **(B)** 6
- **(C)** 8
- **(D)** 5 ✅

**Answer:** D

**Solution:**

$f(x) = \frac{5x + 3}{6x - \alpha}$

$f(f(x)) = \frac{5\left(\frac{5x + 3}{6x - \alpha}\right) + 3}{6\left(\frac{5x + 3}{6x - \alpha}\right) - \alpha} = x$

$= \frac{25x + 15 + 18x - 3\alpha}{30x + 18 - 6x\alpha + \alpha^2} = x$

$\Rightarrow 25x + 15 + 18x - 3\alpha = 30x^2 + 18x - 6\alpha x^2 + \alpha^2 x$

$\Rightarrow 25x + 15 - 3\alpha = 30x^2 - 6\alpha x^2 + \alpha^2 x$

$\Rightarrow (30 - 6\alpha)x^2 + (\alpha^2 - 25)x + 3\alpha - 15 = 0$

$\Rightarrow 6(5 - \alpha)x^2 + (\alpha - 5)(\alpha + 5)x + 3(\alpha - 5) = 0$

$\Rightarrow \alpha = 5$


---

## Q12 · Application of Derivatives · OK · PDF page 10

The sum of all the local minimum values of the twice differentiable function $f : R \to R$ defined by $f(x) = x^3 - 3x^2 - \frac{3f''(2)}{2}x + f''(1)$ is :

- **(A)** -27 ✅
- **(B)** -22
- **(C)** 5
- **(D)** 0

**Answer:** A

**Solution:**

$f'(x) = 3x^2 - 6x - \frac{3}{2}f''(2)$

$f''(x) = 6x - 6$

$f''(1) = 0$ &amp; $f''(2) = 6$

Then the local minimum value $f'(x) = 0$

$\Rightarrow 3(x^2 - 2x - 3) = 0$

$x = -1$ and $x = 3$

Sign of $f'(x)$: $+$ for $x \lt -1$, $-$ for $-1 \lt x \lt 3$, $+$ for $x \gt 3$

Local minimum at $x = 3$

So local minimum value $y(3) = f(3)$

$= 3^3 - 3^3 - 3 \times \frac{6}{2} \times 3 + 0 = -27$


---

## Q13 · Statistics · OK · PDF page 11

If the mean and variance of six observations 7, 10, 11, 15, a, b are 10 and $\frac{20}{3}$, respectively, then the value of $|a - b|$ is equal to :

- **(A)** 9
- **(B)** 7
- **(C)** 11
- **(D)** 1 ✅

**Answer:** D

**Solution:**

Mean = 10

$\frac{7 + 10 + 11 + 15 + a + b}{6} = 10$

$a + b = 17$ ..............(1)

Variance $= \frac{20}{3}$

$\frac{49 + 100 + 121 + 225 + a^2 + b^2}{6} - 100 = \frac{20}{3}$

$a^2 + b^2 = 145$ ..............(2)

$(a + b)^2 = 289$

$ab = 72$

$(a - b)^2 = (a + b)^2 - 4ab$

$(a - b)^2 = 289 - 288 = 1$

$|a - b| = 1$


---

## Q14 · Vector Algebra · OK · PDF page 11

In a triangle ABC, if $|\overrightarrow{BC}| = 3,\ |\overrightarrow{CA}| = 5$ and $|\overrightarrow{BA}| = 7$, then the projection of the vector $\overrightarrow{BA}$ on $\overrightarrow{BC}$ is equal to :

- **(A)** $\frac{11}{2}$ ✅
- **(B)** $\frac{13}{2}$
- **(C)** $\frac{15}{2}$
- **(D)** $\frac{19}{2}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-07-20-s2-mat-q14/1.png" alt="Triangle ABC with AB = 7, AC = 5, BC = 3 and angle theta at B.">

Projection of $\overrightarrow{BA}$ on $\overrightarrow{BC} = 7\cos\theta$

$= 7\left[\frac{7^2 + 3^2 - 5^2}{2 \times 7 \times 3}\right] = \frac{11}{2}$


---

## Q15 · Integrals · OK · PDF page 12

If the real part of the complex number $(1 - \cos\theta + i2\sin\theta)^{-1}$ is $\frac{1}{5}$ for $\theta \in (0, \pi)$, then the value of the integral $\int_0^\theta \sin x\,dx$ is equal to :

- **(A)** 0
- **(B)** 1 ✅
- **(C)** -1
- **(D)** 2

**Answer:** B

**Solution:**

$z = (1 - \cos\theta + 2i\sin\theta)^{-1}$

$z = \frac{1}{1 - \cos\theta + i2\sin\theta} \times \frac{1 - \cos\theta - i2\sin\theta}{1 - \cos\theta - i2\sin\theta}$

$z = \frac{1 - \cos\theta - i2\sin\theta}{(1 - \cos\theta)^2 + 4\sin^2\theta}$

$\mathrm{Re}(z) = \frac{1 - \cos\theta}{(1 - \cos\theta)^2 + 4\sin^2\theta} = \frac{1}{5}$

$\Rightarrow \theta = 0, \frac{\pi}{2}$

But $\theta \in (0, \pi)$

So, $\theta = \frac{\pi}{2}$

Now, $\int_0^{\frac{\pi}{2}} \sin x\,dx = 1$.


---

## Q16 · Determinants · OK · PDF page 12

The value of $k \in R$, for which the following system of linear equations

$3x - y + 4z = 3$,

$x + 2y - 3z = -2$,

$6x + 5y + kz = -3$,

has infinitely many solutions, is :

- **(A)** 3
- **(B)** -5 ✅
- **(C)** 5
- **(D)** -3

**Answer:** B

**Solution:**

$\Delta = \begin{vmatrix} 3 & -1 & 4 \\ 1 & 2 & -3 \\ 6 & 5 & k \end{vmatrix}$

$\Delta = 3(2k + 15) + 1(k + 18) + 4(5 - 12) = 0$

$\Rightarrow 7k + 35 = 0$

$\Rightarrow k = -5$


---

## Q17 · Sequences and Series · OK · PDF page 13

If sum of the first 21 terms of the series $\log_{9^{1/2}} x + \log_{9^{1/3}} x + \log_{9^{1/4}} x + \ldots\ldots$, where $x \gt 0$ is 504, then $x$ is equal to :

- **(A)** 243
- **(B)** 7
- **(C)** 81 ✅
- **(D)** 9

**Answer:** C

**Solution:**

$2\log_9 x + 3\log_9 x + 4\log_9 x + \ldots\ldots$ 21 terms

$= (2 + 3 + 4 + 5 + \ldots\ldots + 22)\log_9 x = \frac{21}{2}(2 + 22)\log_9 x$

$= 21 \times 12\log_9 x$

$= 252\log_9 x = 504$

$\log_9 x = 2 \Rightarrow x = 81$


---

## Q18 · Binomial Theorem · OK · PDF page 13

For the natural numbers m, n, if $(1 - y)^m (1 + y)^n = 1 + a_1 y + a_2 y^2 + \ldots\ldots + a_{m+n}y^{m+n}$ and $a_1 = a_2 = 10$, then the value of $(m + n)$ is equal to :

- **(A)** 100
- **(B)** 64
- **(C)** 88
- **(D)** 80 ✅

**Answer:** D

**Solution:**

$(1 - y)^m(1 + y)^n = 1 + a_1 y + a_2 y^2 + \ldots\ldots$

$a_1$ is coefficient of $y = 1 \cdot {}^nC_1 - {}^mC_1 \cdot 1 = 10$

$\Rightarrow n - m = 10$ .........(1)

$a_2$ is coefficient of $y^2 = {}^mC_2 + {}^nC_2 - {}^mC_1\,{}^nC_1 = 10$

$\Rightarrow m(m - 1) + n(n - 1) - 2mn = 20$ .........(2)

$m^2 + n^2 - 2mn - (m + n) = 20$

$(m - n)^2 - (m + n) = 20$

$(10)^2 - (m + n) = 20$

$(m + n) = 80$


---

## Q19 · Three Dimensional Geometry · OK · PDF page 13

Consider the line L given by the equation $\frac{x - 3}{2} = \frac{y - 1}{1} = \frac{z - 2}{1}$. Let Q be the mirror image of the point $(2, 3, -1)$ with respect to L. Let a plane P be such that it passes through Q, and the line L is perpendicular to P. Then which of the following points is on the plane P ?

- **(A)** $(1, 1, 1)$
- **(B)** $(-1, 1, 2)$
- **(C)** $(1, 2, 2)$ ✅
- **(D)** $(1, 1, 2)$

**Answer:** C

> ⚠️ The printed working says the plane passes through $Q(1, -1, 5)$, but it has just found $Q(2, -2, 4)$ and uses it in the next line. It is a typo; the answer is not affected.

**Solution:**

Let A $(2, 3, -1)$

Let image of A $(2, 3, -1)$ in the line mirror $\frac{x - 3}{2} = \frac{y - 1}{1} = \frac{z - 2}{1}$ is $Q(\alpha, \beta, \gamma)$

$\Rightarrow \left(\frac{\alpha + 2}{2}, \frac{\beta + 3}{2}, \frac{\gamma - 1}{2}\right)$ lies on $\frac{x - 3}{2} = \frac{y - 1}{1} = \frac{z - 2}{1}$

$\Rightarrow \frac{\alpha - 4}{4} = \frac{\beta + 1}{2} = \frac{\gamma - 5}{2}$ .........(1)

Also $AQ \perp$ to given line (L)

$\Rightarrow 2(\alpha - 2) + (\beta - 3) + (\gamma + 1) = 0$

$\Rightarrow 2\alpha + \beta + \gamma - 6 = 0$ .........(2)

by solving (1) and (2) we get $\alpha = 2,\ \beta = -2,\ \gamma = 4$

$\Rightarrow Q(2, -2, 4)$

Now equation of plane P which passes through $Q(1, -1, 5)$ and perpendicular to the line L is

$2(x - 2) + 1(y + 2) + 1(z - 4) = 0$

$2x + y + z = 6$

Hence point $(1, 2, 2)$ lies in it


---

## Q20 · Sets · OK · PDF page 14

Consider the following three statements :

(A) If $3 + 3 = 7$ then $4 + 3 = 8$.

(B) If $5 + 3 = 8$ then earth is flat.

(C) If both (A) and (B) are true then $5 + 6 = 17$.

Then which of the following statements is correct ?

- **(A)** (A) and (C) are true while (B) is false ✅
- **(B)** (A) and (B) are false while (C) is true
- **(C)** (A) is false, but (B) and (C) is true
- **(D)** (A) is true while (B) and (C) are false

**Answer:** A

> ⚠️ The Hindi version of statement (C) in the PDF omits "(B)"; the English text is used.

**Solution:**

Truth table $p \to q$

<table><tr><th>$p$</th><th>$q$</th><th>$p \to q$</th></tr><tr><td>T</td><td>T</td><td>T</td></tr><tr><td>T</td><td>F</td><td>F</td></tr><tr><td>F</td><td>T</td><td>T</td></tr><tr><td>F</td><td>F</td><td>T</td></tr></table>

A is true, B is false, C is true.


---

## Q21 · Differential Equations · OK · PDF page 15

Let a curve $y = y(x)$ be given by the solution of the differential equation $\cos\left(\frac{1}{2}\cos^{-1}(e^{-x})\right)dx = \sqrt{e^{2x} - 1}\,dy$

If it intersects y-axis at $y = -1$, and the intersection point of the curve with x-axis is $(\alpha, 0)$, then $e^\alpha$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$\cos\left(\frac{1}{2}\cos^{-1}(e^{-x})\right)dx = \sqrt{e^{2x} - 1}\,dy$

$\int \frac{\cos\left(\frac{1}{2}\cos^{-1}(e^{-x})\right)dx}{\sqrt{e^{2x} - 1}} = \int dy$

Put $\cos^{-1}(e^{-x}) = t$

$\frac{e^{-x}}{\sqrt{1 - e^{-2x}}}dx = dt$

$\frac{dx}{\sqrt{e^{2x} - 1}} = dt$

$\int \cos\left(\frac{t}{2}\right)dt = y + c$

$2\sin\left(\frac{1}{2}\cos^{-1}(e^{-x})\right) = y + c$

At $x = 0 \Rightarrow y = -1$

$c = 1$

$y = 2\sin\left(\frac{1}{2}\cos^{-1}(e^{-x})\right)$

$y = 0$ then $x = \alpha$

$2\sin\left(\frac{1}{2}\cos^{-1}(e^{-x})\right) = 1$

$e^{-x} = \frac{1}{2} \Rightarrow x = \ln 2 = \alpha$

So, the value of $e^\alpha = 2$


---

## Q22 · Matrices · OK · PDF page 16

Let $A = \{a_{ij}\}$ be a $3 \times 3$ matrix, where

$a_{ij} = \begin{cases} (-1)^{j-i} & \text{if } i \lt j, \\ 2 & \text{if } i = j, \\ (-1)^{i+j} & \text{if } i \gt j, \end{cases}$

then $\det(3\,\mathrm{Adj}(2A^{-1}))$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 108 (± 0)

**Solution:**

$A = \begin{bmatrix} 2 & -1 & 1 \\ -1 & 2 & -1 \\ 1 & -1 & 2 \end{bmatrix}$

So, $|A| = \begin{vmatrix} 2 & -1 & 1 \\ -1 & 2 & -1 \\ 1 & -1 & 2 \end{vmatrix}$

$= 2(4 - 1) + 1(-2 + 1) + 1(1 - 2)$

$= 2(3) + 1(-1) + 1(-1)$

$= 4$

$|3\,\mathrm{Adj}(2A^{-1})| = 3^3\,|\mathrm{Adj}(2A^{-1})| = 3^3 \times |2A^{-1}|^2$

$= 3^3 \times 2^6 \times |A^{-1}|^2 = 3^3 \times 2^6 \times \frac{1}{|A|^2} = 108$


---

## Q23 · Relations and Functions · OK · PDF page 16

The number of solutions of the equation $\log_{(x+1)}(2x^2 + 7x + 5) + \log_{(2x+5)}(x + 1)^2 - 4 = 0$, $x \gt 0$, is \_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$\log_{(x+1)}((2x + 5)(x + 1)) + \log_{(2x+5)}(x + 1)^2 = 4$

$1 + \log_{(x+1)}(2x + 5) + 2\log_{(2x+5)}(x + 1) = 4$

Put $\log_{(x+1)}(2x + 5) = t$

$\therefore 1 + t + \frac{2}{t} = 4$

$t^2 + t + 2 = 4t \Rightarrow t^2 - 3t + 2 = 0$

$t = 1,\ t = 2$

For $t = 1$: $2x + 5 = x + 1 \Rightarrow x = -4$ (rejected)

For $t = 2$: $2x + 5 = (x + 1)^2$, $x = 2,\ x = -2$ (rejected)


---

## Q24 · Vector Algebra · OK · PDF page 17

For $p \gt 0$, a vector $\vec{V}_2 = 2\hat{i} + (p + 1)\hat{j}$ is obtained by rotating the vector $\vec{V}_1 = \sqrt{3}p\hat{i} + \hat{j}$ by an angle $\theta$ about origin in counter clockwise direction. If $\tan\theta = \frac{\alpha\sqrt{3} - 2}{4\sqrt{3} + 3}$, then the value of $\alpha$ is equal to \_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

<img src="images/jeemain-2021-07-20-s2-mat-q24/1.png" alt="Vector V1 (root 3 p, 1) in the first quadrant and vector V2 (2, p + 1) obtained by rotating V1 counter clockwise about the origin.">

$|\vec{v}_1| = |\vec{v}_2|$

$\Rightarrow 3p^2 + 1 = 4 + (p + 1)^2$

$\Rightarrow 2p^2 - 2p - 4 = 0$

$\Rightarrow p^2 - p - 2 = 0$

$\Rightarrow (p - 2)(p + 1) = 0$

$\Rightarrow p = -1, 2$

$\Rightarrow p = 2\ (p \gt 0)$

If angle between $\vec{v}_1$ &amp; $\vec{v}_2$ is $\theta$

$\Rightarrow \cos\theta = \frac{\vec{v}_1 \cdot \vec{v}_2}{|\vec{v}_1||\vec{v}_2|} = \frac{(2\sqrt{3}\hat{i} + \hat{j})(2\hat{i} + 3\hat{j})}{\sqrt{13}\sqrt{13}}$

$\Rightarrow \cos\theta = \frac{4\sqrt{3} + 3}{13}$

$\Rightarrow \tan\theta = \frac{\sqrt{112 - 24\sqrt{3}}}{4\sqrt{3} + 3}$

$\Rightarrow \tan\theta = \frac{2\sqrt{28 - 6\sqrt{3}}}{4\sqrt{3} + 3} = \frac{2(3\sqrt{3} - 1)}{4\sqrt{3} + 3}$

$= \frac{6\sqrt{3} - 2}{4\sqrt{3} + 3} \Rightarrow \alpha = 6$


---

## Q25 · Conic Sections · OK · PDF page 17

If the point on the curve $y^2 = 6x$, nearest to the point $\left(3, \frac{3}{2}\right)$ is $(\alpha, \beta)$, then $2(\alpha + \beta)$ is equal to \_\_\_\_\_\_.


**Answer:** 9 (± 0)

**Solution:**

<img src="images/jeemain-2021-07-20-s2-mat-q25/1.png" alt="Parabola y^2 = 6x with the point (3, 3/2) outside it, the nearest point P(alpha, beta) on the curve, the tangent at P and the line from (3, 3/2) perpendicular to the tangent.">

$y^2 = 6x$

$2yy' = 6$

$\frac{dy}{dx} = \frac{3}{\beta}$

$-\frac{\beta}{3} = \frac{\beta - 3/2}{\alpha - 3}$

$-\frac{\beta}{3} = \frac{2\beta - 3}{2\alpha - 6}$

$-\beta(2\alpha - 6) = 6\beta - 9$

$6\beta - 2\alpha\beta = 6\beta - 9$

$\alpha\beta = \frac{9}{2} \Rightarrow \beta = \frac{9}{2\alpha}$

$\therefore \beta^2 = 6\alpha$

$\frac{81}{4\alpha^2} = 6\alpha$

$\alpha^3 = \frac{27}{8}$, $\alpha = \frac{3}{2}$, $\beta^2 = 9 \Rightarrow \beta = \pm 3$

$\alpha = \frac{3}{2},\ \beta = 3$

$2(\alpha + \beta) = 9$


---

## Q26 · Sequences and Series · OK · PDF page 18

Let $\{a_n\}_{n=1}^\infty$ be a sequence such that $a_1 = 1,\ a_2 = 1$ and $a_{n+2} = 2a_{n+1} + a_n$ for all $n \ge 1$. Then the value of $47\sum_{n=1}^\infty \frac{a_n}{2^{3n}}$ is equal to \_\_\_\_\_\_.


**Answer:** 7 (± 0)

> ⚠️ In the printed working the first bracket is written $s - \frac{a_1}{8} + \frac{a_2}{64}$; it should be $s - \frac{a_1}{8} - \frac{a_2}{64}$, which is what gives $47s = 7$. The answer is not affected.

**Solution:**

Let $s = \sum_{n=1}^\infty \frac{a_n}{2^{3n}} = \sum_{n=1}^\infty \frac{a_n}{8^n} = \frac{a_1}{8^1} + \frac{a_2}{8^2} + \frac{a_3}{8^3} + \ldots$ ..(i)

and $a_{n+2} = 2a_{n+1} + a_n$

$s = \sum_{n=1}^\infty \left(\frac{a_{n+2} - 2a_{n+1}}{8^n}\right)$

$= \sum_{n=1}^\infty \left(\frac{a_{n+2}}{8^n} - \frac{2a_{n+1}}{8^n}\right)$

$= \sum_{n=1}^\infty \left(\frac{8^2 a_{n+2}}{8^{n+2}} - \frac{2 \times 8 \times a_{n+1}}{8^{n+1}}\right)$

$s = 64\sum_{n=1}^\infty \frac{a_{n+2}}{8^{n+2}} - 16\sum_{n=1}^\infty \frac{a_{n+1}}{8^{n+1}}$

$s = 64\left(\frac{a_3}{8^3} + \frac{a_4}{8^4} + \ldots\infty\right) - 16\left(\frac{a_2}{8^2} + \frac{a_3}{8^3} + \ldots\infty\right)$

$\therefore s = 64\left(s - \frac{a_1}{8} + \frac{a_2}{64}\right) - 16\left(s - \frac{a_1}{8}\right)$, from (i)

$\because a_1 = a_2 = 1$

$\Rightarrow (47)s = 7$


---

## Q27 · Binomial Theorem · OK · PDF page 19

For $k \in N$, let $\frac{1}{\alpha(\alpha + 1)(\alpha + 2)\ldots(\alpha + 20)} = \sum_{k=0}^{20} \frac{A_k}{\alpha + k}$, where $\alpha \gt 0$. Then the value of $100\left(\frac{A_{14} + A_{15}}{A_{13}}\right)^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 9 (± 0)

**Solution:**

$\frac{1}{\alpha(\alpha + 1)(\alpha + 2)\ldots(\alpha + 20)} = \sum_{k=0}^{20} \frac{A_k}{\alpha + k}$

$\Rightarrow \frac{1}{\alpha(\alpha + 1)(\alpha + 2)\ldots(\alpha + 20)} = \frac{A_0}{\alpha} + \frac{A_1}{\alpha + 1} + \frac{A_2}{\alpha + 2} + \frac{A_3}{\alpha + 3} + \ldots + \frac{A_{20}}{\alpha + 20}$

$\Rightarrow 1 = A_0(\alpha + 1)(\alpha + 2)\ldots(\alpha + 20) + A_1(\alpha)(\alpha + 2)(\alpha + 3)\ldots(\alpha + 20) + \ldots + A_{20}\alpha(\alpha + 1)(\alpha + 2)(\alpha + 2)\ldots(\alpha + 19)$

$\Rightarrow$ Put $\alpha = -14 \Rightarrow A_{14} = \frac{1}{(-14)(-13)(-12)\ldots(-1)(1)(2)\ldots(6)}$

$A_{15} = \frac{1}{(-15)(-14)(-13)\ldots(-1)(1)(2)\ldots(5)}$

$A_{13} = \frac{1}{(-13)(-12)\ldots(-1)(1)(2)\ldots(7)}$

$\Rightarrow \left(\frac{A_{15} + A_{14}}{A_{13}}\right)^2 = \left(\frac{A_{15}}{A_{13}} + \frac{A_{14}}{A_{13}}\right)^2$

$= \left(\frac{6 \cdot 7}{15 \cdot 14} - \frac{7}{14}\right)^2$

$= \left(\frac{1}{5} - \frac{1}{2}\right)^2 = \frac{9}{100}$

$\Rightarrow 100\left(\frac{A_{15} + A_{14}}{A_{13}}\right)^2 = 9$


---

## Q28 · Straight Lines · OK · PDF page 20

Consider a triangle having vertices A $(-2, 3)$, B $(1, 9)$ and C $(3, 8)$. If a line L passing through the circumcenter of triangle ABC, bisects line BC, and intersects y-axis at point $\left(0, \frac{\alpha}{2}\right)$, then the value of real number $\alpha$ is \_\_\_\_\_\_.


**Answer:** 9 (± 0)

**Solution:**

Mid point of BC is $\left(2, \frac{17}{2}\right)$ and slope of BC is $\left(-\frac{1}{2}\right)$.

Since a line passes through circumcentre of $\triangle ABC$ and bisects the side BC is perpendicular bisector of side BC.

Equation of required line is

$y - \frac{17}{2} = 2(x - 2)$

$2x - y = 4 - \frac{17}{2}$

$4x - 2y + 9 = 0$

It intersects the y-axis at $\left(0, \frac{\alpha}{2}\right)$

$\Rightarrow -\alpha + 9 = 0$

$\Rightarrow \alpha = 9$


---

## Q29 · Continuity and Differentiability · OK · PDF page 21

Let a function $g : [0, 4] \to R$ be defined as $g(x) = \begin{cases} \max\{t^3 - 6t^2 + 9t - 3\},\ 0 \le t \le x & 0 \le x \le 3 \\ 4 - x, & 3 \lt x \le 4 \end{cases}$ then the number of points in the interval $(0, 4)$ where $g(x)$ is NOT differentiable, is \_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$f(t) = t^3 - 6t^2 + 9t - 3$

$f'(t) = 3t^2 - 12t + 9 = 0$

$= t^2 - 4t + 3 = 0$

$t = 1, 3$

Sign of $f'(t)$: $+$ for $t \lt 1$, $-$ for $1 \lt t \lt 3$, $+$ for $t \gt 3$

$f(1) = 1$

$f(3) = -3$

$g(x) = \begin{cases} x^3 - 6x^2 + 9x - 3 & 0 \le x \le 1 \\ 1 & 1 \le x \le 3 \\ 4 - x & 3 \lt x \le 4 \end{cases}$

<img src="images/jeemain-2021-07-20-s2-mat-q29/1.png" alt="Graph of g(x): rises to a flat top between x = 1 and x = 3, then falls along the line 4 - x to x = 4.">

Function is non differentiable at $x = 3$


---

## Q30 · Limits and Derivatives · OK · PDF page 21

If $\lim_{x \to 0}\frac{\alpha x e^x - \beta\log_e(1 + x) + \gamma x^2 e^{-x}}{x\sin^2 x} = 10$, $\alpha, \beta, \gamma \in R$, then value of $\alpha + \beta + \gamma$ is \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$\lim_{x \to 0}\frac{\alpha x\left(1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \ldots\right) - \beta\left(x - \frac{x^2}{2} + \frac{x^3}{3} + \ldots\right) + \gamma x^2\left(1 - x + \frac{x^2}{2!} - \frac{x^3}{3!} + \ldots\right)}{x^3} = 10$

$\Rightarrow \alpha - \beta = 0 \Rightarrow \alpha = \beta$

$\Rightarrow \alpha + \frac{\beta}{2} + \gamma = 0 \Rightarrow \gamma = -\frac{3\beta}{2}$

$\Rightarrow \frac{\alpha}{2} - \frac{\beta}{3} - \gamma = 10 \Rightarrow \frac{\beta}{2} - \frac{\beta}{3} + \frac{3\beta}{2} = 10 \Rightarrow \frac{3\beta - 2\beta + 9\beta}{6} = 10$

$\because \beta = 6,\ \alpha = 6,\ \gamma = -9$

So, the value of $\alpha + \beta + \gamma = 3$
