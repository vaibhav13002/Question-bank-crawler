# 24 Jan 2026 Shift 1 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2026/2026-01-24-s1/careerpoint_que_1771399556.pdf`


---

## Q1 · Continuity and Differentiability · OK · PDF page 1

If the function $f(x) = \frac{e^x\left(e^{\tan x - x} - 1\right) + \log_e(\sec x + \tan x) - x}{\tan x - x}$ is Continuous at $x = 0$, then the value of $f(0)$ is equal to

- **(A)** 2
- **(B)** $\frac{2}{3}$
- **(C)** $\frac{1}{2}$
- **(D)** $\frac{3}{2}$ ✅

**Answer:** D

**Solution:**

$f(0) = \lim_{x \to 0} \frac{e^{\tan x} - e^x + \ln(\sec x + \tan x) - x}{\tan x - x}$

Applying L' hospital rule

$\Rightarrow f(0) = \lim_{x \to 0} \frac{e^{\tan x} \cdot \sec^2 x - e^x + \sec x - 1}{\sec^2 x - 1}$

$\Rightarrow f(0) = \lim_{x \to 0} \frac{e^{\tan x}(\sec^2 x - 1) + (e^{\tan x} - e^x) + \sec x - 1}{\tan^2 x}$

$\Rightarrow f(0) = \lim_{x \to 0} \left(e^{\tan x} + \frac{e^x(e^{\tan x - x} - 1)}{\tan^2 x} + \frac{1}{\sec x + 1}\right)$

$\Rightarrow f(0) = 1 + 0 + \frac{1}{2} = \frac{3}{2}$


---

## Q2 · Conic Sections · OK · PDF page 1

Let a circle of radius 4 pass through the origin O, the points $A\left(-\sqrt{3}a, 0\right)$ and $B\left(0, -\sqrt{2}b\right)$, where a and b are real parameters and $ab \ne 0$. Then the locus of the centroid of $\Delta OAB$ is a circle of radius

- **(A)** $\frac{5}{3}$
- **(B)** $\frac{7}{3}$
- **(C)** $\frac{8}{3}$ ✅
- **(D)** $\frac{11}{3}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2026-01-24-s1-mat-q2/1.png" alt="axes with A(−√3a, 0) on the x-axis, B(0, −√2b) on the y-axis, the line AB and the centroid G(h, k)">

$AB = 8$

$3a^2 + 2b^2 = 64$

Centroid $G(h, k)$

$h = -\frac{\sqrt{3}a}{3}, k = -\frac{\sqrt{2}b}{3}$

$a = -\sqrt{3}h, b = \frac{-3}{\sqrt{2}}k$

$9h^2 + 9k^2 = 64$

$x^2 + y^2 = \frac{64}{9}$

$r = \frac{8}{3}$


---

## Q3 · Three Dimensional Geometry · OK · PDF page 2

Let the lines $L_1 : \vec{r} = \hat{i} + 2\hat{j} + 3\hat{k} + \lambda\left(2\hat{i} + 3\hat{j} + 4\hat{k}\right), \lambda \in \mathbb{R}$ and $L_2 : \vec{r} = \left(4\hat{i} + \hat{j}\right) + \mu\left(5\hat{i} + 2\hat{j} + \hat{k}\right), \mu \in \mathbb{R}$, intersect at the point R. Let P and Q be the points lying on lines $L_1$ and $L_2$, respectively, such that $\left|\overrightarrow{PR}\right| = \sqrt{29}$ and $\left|\overrightarrow{PQ}\right| = \sqrt{\frac{47}{3}}$. If the point P lies in the first octant, then $27(QR)^2$ is equal to

- **(A)** 340
- **(B)** 360 ✅
- **(C)** 320
- **(D)** 348

**Answer:** B

**Solution:**

For POI

$2\lambda + 1 = 5\mu + 4$; $3\lambda + 2 = 2\mu + 1$; $4\lambda + 3 = \mu$

$\Rightarrow \lambda = \mu = -1$

$R(-1, -1, -1)$ $\quad P(2\lambda + 1, 3\lambda + 2, 4\lambda + 3)$

$PR^2 = 29 \Rightarrow (2\lambda + 2)^2 + (3\lambda + 3)^2 + (4\lambda + 4)^2 = 29$

$\Rightarrow \lambda = 0$ or $\lambda = -2$ (Reject)

$\Rightarrow P(1, 2, 3)$

$Q(5\mu + 4, 2\mu + 1, \mu)$

$|PQ| = \sqrt{\frac{47}{3}} \Rightarrow PQ^2 = \frac{47}{3}$

$\Rightarrow (5\mu + 3)^2 + (2\mu - 1)^2 + (\mu - 3)^2 = \frac{47}{3}$

$\Rightarrow \mu = -\frac{1}{3}$

$Q = \left(\frac{7}{3}, \frac{1}{3}, -\frac{1}{3}\right)$

$(QR)^2 = \left(\frac{7}{3} + 1\right)^2 + \left(\frac{1}{3} + 1\right)^2 + \left(-\frac{1}{3} + 1\right)^2$

$= \frac{100 + 16 + 4}{9} = \frac{120}{9}$

$\Rightarrow 27 \times (QR)^2 = 27 \times \frac{120}{9} = 360$


---

## Q4 · Sequences and Series · OK · PDF page 3

Let $729, 81, 9, 1, \ldots$ be a sequence and $P_n$ denote the product of the first n terms of this sequence. If $2\sum_{n=1}^{40} (P_n)^{\frac{1}{n}} = \frac{3^\alpha - 1}{3^\beta}$ and $\gcd(\alpha, \beta) = 1$, then $\alpha + \beta$ is equal to

- **(A)** 73 ✅
- **(B)** 74
- **(C)** 75
- **(D)** 76

**Answer:** A

**Solution:**

$P_n = 729 \cdot 81 \cdot 9 \ldots$ ( n terms)

$= 3^6 \cdot 3^4 \cdot 3^2 \ldots \cdot 3^{-2n+8}$

$P_n = 3^{6+4+2+\ldots+(-2n+8)} = 3^{n(7-n)}$

$P_n^{1/n} = 3^{7-n}$

$\Rightarrow \sum_{n=1}^{40} (P_n)^{\frac{1}{n}} = 3^6 + 3^5 + \ldots + (40 \text{ terms})$

$= 3^6\left[\frac{1 - \left(\frac{1}{3}\right)^{40}}{1 - \frac{1}{3}}\right]$

$= \frac{3^6\left[3^{40} - 1\right] \times 3^1}{3^{40} \times 2}$

$\sum (P_n)^{\frac{1}{n}} = \frac{\left(3^{40} - 1\right)}{2 \times 3^{33}}, \alpha = 40, \beta = 33$

$\alpha + \beta = 73$


---

## Q5 · Vector Algebra · OK · PDF page 3

Let $\vec{a} = 2\hat{i} + \hat{j} - 2\hat{k}, \vec{b} = \hat{i} + \hat{j}$ and $\vec{c} = \vec{a} \times \vec{b}$. Let $\vec{d}$ be a vector such that $\left|\vec{d} - \vec{a}\right| = \sqrt{11}, \left|\vec{c} \times \vec{d}\right| = 3$ and the angle between $\vec{c}$ and $\vec{d}$ is $\frac{\pi}{4}$. Then $\vec{a} \cdot \vec{d}$ is equal to

- **(A)** 11
- **(B)** 3
- **(C)** 0 ✅
- **(D)** 1

**Answer:** C

**Solution:**

$\vec{c} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -2 \\ 1 & 1 & 0 \end{vmatrix}$

$\vec{c} = 2\hat{i} - 2\hat{j} + \hat{k}, |\vec{c}| = 3$

$\left|\vec{c} \times \vec{d}\right| = 3$

$|\vec{c}||\vec{d}|\sin\frac{\pi}{4} = 3 \Rightarrow |\vec{d}| = \sqrt{2}$

$\left|\vec{d} - \vec{a}\right| = \sqrt{11}$

$\Rightarrow |\vec{a}|^2 + |\vec{d}|^2 - 2\vec{a} \cdot \vec{d} = 11$

$9 + 2 - 2\vec{a} \cdot \vec{d} = 11$

$\vec{a} \cdot \vec{d} = 0$


---

## Q6 · Relations and Functions · OK · PDF page 4

If the domain of the function $f(x) = \log_{\left(10x^2 - 17x + 7\right)}\left(18x^2 - 11x + 1\right)$ is $(-\infty, a) \cup (b, c) \cup (d, \infty) - \{e\}$, then $90(a + b + c + d + e)$ equals:

- **(A)** 170
- **(B)** 177
- **(C)** 307
- **(D)** 316 ✅

**Answer:** D

**Solution:**

$18x^2 - 11x + 1 > 0$

$(2x - 1)(9x - 1) > 0$

$x < \frac{1}{9}$ or $x > \frac{1}{2}$

Also $10x^2 - 17x + 7 > 0$

$(x - 1)(10x - 7) > 0$

$x < \frac{7}{10}$ or $x > 1$

& $10x^2 - 17x + 7 \ne 1$

$x \in \left(-\infty, \frac{1}{9}\right) \cup \left(\frac{1}{2}, \frac{7}{10}\right) \cup (1, \infty) - \left\{\frac{6}{5}\right\}$

$90(a + b + c + d + e) = 90\left(\frac{1}{9} + \frac{1}{2} + \frac{7}{10} + 1 + \frac{6}{5}\right)$

$= 10 + 45 + 63 + 90 + 108 = 316$


---

## Q7 · Conic Sections · OK · PDF page 4

Let each of the two ellipses $E_1 : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1, (a > b)$ and $E_2 : \frac{x^2}{A^2} + \frac{y^2}{B^2} = 1, (A < B)$ have eccentricity $\frac{4}{5}$. Let the lengths of the latus rectum of $E_1$ and $E_2$ be $\ell_1$ and $\ell_2$, respectively, such that $2\ell_1^2 = 9\ell_2$. If the distance between the foci of $E_1$ is 8, then the distance between the foci of $E_2$ is

- **(A)** $\frac{96}{5}$
- **(B)** $\frac{32}{5}$ ✅
- **(C)** $\frac{16}{5}$
- **(D)** $\frac{8}{5}$

**Answer:** B

**Solution:**

$2ae = 8 \Rightarrow a = 5$

$b^2 = a^2\left(1 - e^2\right)$

$b^2 = a^2 \times \frac{9}{25}$ $\quad b^2 = 9$

$E_1 : \frac{x^2}{25} + \frac{y^2}{9} = 1$

$\ell_1 : \frac{2b^2}{a} = \frac{2 \times 9}{5} = \frac{18}{5}$

$A^2 = B^2\left(1 - e^2\right) \Rightarrow A^2 = \frac{9}{25}B^2 \Rightarrow A = \frac{3}{5}B$

$2\ell_1^2 = 9\ell_2 \Rightarrow 2\left(\frac{18}{5}\right)^2 = 9\ell_2 \Rightarrow \ell_2 = \frac{4 \times 18}{25}$

$\frac{2A^2}{B} = \frac{72}{25} \Rightarrow A^2 = \frac{36}{25}B$

$\frac{9}{25}B^2 = \frac{36B}{25} \Rightarrow B = 4$,

Distance between focii $2Be = 2 \times \frac{4}{5} \times 4 = \frac{32}{5}$


---

## Q8 · Trigonometric Functions · OK · PDF page 5

The value of $\frac{\sqrt{3}\,\text{cosec}\,20^\circ - \sec 20^\circ}{\cos 20^\circ \cos 40^\circ \cos 60^\circ \cos 80^\circ}$ is equal to

- **(A)** 32
- **(B)** 16
- **(C)** 64 ✅
- **(D)** 12

**Answer:** C

**Solution:**

$E = \frac{\frac{\sqrt{3}}{\sin 20^\circ} - \frac{1}{\cos 20^\circ}}{\frac{1}{2} \cdot \frac{1}{4} \cdot \cos 60^\circ}$

$= \frac{\left(\sqrt{3}\cos 20^\circ - \sin 20^\circ\right)}{\cos 20^\circ \cdot \sin 20^\circ}16$

$= \frac{\left(\frac{\sqrt{3}}{2}\cos 20^\circ - \frac{1}{2}\sin 20^\circ\right)32 \times 2}{2\cos 20^\circ \cdot \sin 20^\circ}$

$= \frac{\sin 40^\circ}{\sin 40^\circ} \times 64 = 64$


---

## Q9 · Complex Numbers and Quadratic Equations · OK · PDF page 5

Let $S = \{z \in \mathbb{C} \mid \left|\frac{z - 6i}{z - 2i}\right| = 1 \text{ and } \left|\frac{z - 8 + 2i}{z + 2i}\right| = \frac{3}{5}\}$.

Then $\sum_{z \in S} |z|^2$ is equal to

- **(A)** 398
- **(B)** 413
- **(C)** 423
- **(D)** 385 ✅

**Answer:** D

**Solution:**

Solving $\left|\frac{z - 6i}{z - 2i}\right| = 1 \Rightarrow y = 4$ $\quad$....(1)

(where $z = x + iy$)

Now solving $\left|\frac{z - 8 + 2i}{z + 2i}\right| = \frac{3}{5}$

$\Rightarrow x^2 + y^2 - 25x + 4y + 104 = 0$ $\quad$....(2)

Solving (1) & (2) $\Rightarrow z = 17 + 4i$ & $8 + 4i$

$\Rightarrow \Sigma|z|^2 = (17)^2 + (4)^2 + (8)^2 + (4)^2 = 385$


---

## Q10 · Trigonometric Functions · OK · PDF page 5

If $\cot x = \frac{5}{12}$ for some $x \in \left(\pi, \frac{3\pi}{2}\right)$, then $\sin 7x\left(\cos\frac{13x}{2} + \sin\frac{13x}{2}\right) + \cos 7x\left(\cos\frac{13x}{2} - \sin\frac{13x}{2}\right)$ is equal to

- **(A)** $\frac{4}{\sqrt{26}}$
- **(B)** $\frac{6}{\sqrt{26}}$
- **(C)** $\frac{1}{\sqrt{13}}$ ✅
- **(D)** $\frac{5}{\sqrt{13}}$

**Answer:** C

**Solution:**

$\cot x = \frac{5}{12} \Rightarrow \cos x = \frac{-5}{13} = 2\cos^2\frac{x}{2} - 1$

$\cos\left(\frac{x}{2}\right) = -\frac{2}{\sqrt{13}}$ or $\frac{2}{\sqrt{13}}$ ( rejected )

$\left\{\because \frac{x}{2} \in \left(\frac{\pi}{2}, \frac{3\pi}{4}\right)\right\}$

$\Rightarrow \left(\sin 7x \sin\frac{13x}{2} + \cos 7x \cos\frac{13x}{2}\right) + \left(\sin 7x \cos\frac{13x}{2} - \cos 7x \sin\frac{13x}{2}\right)$

$\Rightarrow \cos\left(7x - \frac{13x}{2}\right) + \sin\left(7x - \frac{13x}{2}\right)$

$\Rightarrow \cos\left(\frac{x}{2}\right) + \sin\left(\frac{x}{2}\right)$

$\Rightarrow \frac{3}{\sqrt{13}} - \frac{2}{\sqrt{13}} = \frac{1}{\sqrt{13}}$


---

## Q11 · Integrals · OK · PDF page 6

Let $f(t) = \int\left(\frac{1 - \sin(\log_e t)}{1 - \cos(\log_e t)}\right)dt, t > 1$. If $f\left(e^{\pi/2}\right) = -e^{\pi/2}$ and $f\left(e^{\pi/4}\right) = \alpha e^{\pi/4}$, then $\alpha$ equals

- **(A)** $-1 - \sqrt{2}$ ✅
- **(B)** $-1 - 2\sqrt{2}$
- **(C)** $1 + \sqrt{2}$
- **(D)** $-1 + \sqrt{2}$

**Answer:** A

**Solution:**

$f(t) = \int \frac{1 - \sin(\ln t)}{1 - \cos(\ln t)}dt$

Let $\ln t = x \Rightarrow t = e^x \Rightarrow dt = e^x dx$

$= \frac{1}{2}\int\left(\text{cosec}^2\frac{x}{2} - 2\cot\frac{x}{2}\right)e^x dx = -e^x \cdot \cot\left(\frac{x}{2}\right) + C$ $\quad\left(\because \int\left(f(x) + f'(x)\right)e^x dx = f(x) \cdot e^x + c\right)$

$= -t \cdot \cot\left(\frac{\ln t}{2}\right) + C$

Now $f\left(e^{\pi/2}\right) = -e^{\pi/2}\cot\left(\frac{\pi}{4}\right) + C = -e^{\frac{\pi}{2}}$ (given)

$\Rightarrow C = 0$

Now $f\left(e^{\pi/4}\right) = -e^{\pi/4}\cot\left(\frac{\pi}{8}\right) = -e^{\frac{\pi}{4}}\left(\sqrt{2} + 1\right)$


---

## Q12 · Relations and Functions · OK · PDF page 6

Let R be a relation defined on the set $\{1, 2, 3, 4\} \times \{1, 2, 3, 4\}$ by $R = \left\{\left((a, b), (c, d)\right) : 2a + 3b = 3c + 4d\right\}$. Then the number of elements in R is

- **(A)** 6
- **(B)** 18
- **(C)** 12 ✅
- **(D)** 15

**Answer:** C

**Solution:**

<table><tr><th>(a, b)</th><th>(c, d)</th></tr><tr><td>(1,1)</td><td>x</td></tr><tr><td>(1,2)</td><td>x</td></tr><tr><td>(1,3)</td><td>(1,2)</td></tr><tr><td>(1,4)</td><td>(2,2)</td></tr><tr><td>(2,1)</td><td>(1,1)</td></tr><tr><td>(2,2)</td><td>(2,1)</td></tr><tr><td>(2,3)</td><td>(3,1)</td></tr><tr><td>(2,4)</td><td>(4,1)</td></tr><tr><td>(3,1)</td><td>x</td></tr><tr><td>(3,2)</td><td>x</td></tr><tr><td>(3,3)</td><td>(1,3)</td></tr><tr><td>(3,4)</td><td>(2,3)</td></tr><tr><td>(4,1)</td><td>(1,2)</td></tr><tr><td>(4,2)</td><td>(2,2)</td></tr><tr><td>(4,3)</td><td>(3,2)</td></tr><tr><td>(4,4)</td><td>(4,2)</td></tr></table>


---

## Q13 · Straight Lines · OK · PDF page 7

Let $A(1, 0), B(2, -1)$ and $C\left(\frac{7}{3}, \frac{4}{3}\right)$ be three points. If the equation of the bisector of the angle ABC is $\alpha x + \beta y = 5$, then the value of $\alpha^2 + \beta^2$ is

- **(A)** 8
- **(B)** 5
- **(C)** 13
- **(D)** 10 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2026-01-24-s1-mat-q13/1.png" alt="triangle with apex B(2, −1), base A(1, 0) to C(7/3, 4/3), and the bisector BD meeting AC at D">

$\frac{AD}{DC} = \frac{AB}{BC} = \frac{\sqrt{2} \times 3}{5\sqrt{2}} = \frac{3}{5}$

$D = \left(\frac{12}{8}, \frac{4}{8}\right) = \left(\frac{3}{2}, \frac{1}{2}\right)$

Slope of $BD = \frac{-3/2}{\frac{1}{2}} = -3$

$3x + y = 5$

$\alpha = 3, \beta = 1; \alpha^2 + \beta^2 = 10$


---

## Q14 · Binomial Theorem · OK · PDF page 7

Let $S = \frac{1}{25!} + \frac{1}{3!23!} + \frac{1}{5!21!} + \ldots$ up to 13 terms. If $13S = \frac{2^k}{n!}, k \in \mathbb{N}$, then $n + k$ is equal to

- **(A)** 51
- **(B)** 52
- **(C)** 49 ✅
- **(D)** 50

**Answer:** C

**Solution:**

$\frac{1}{26!}\left(\frac{26!}{25!1!} + \frac{26!}{3!23!} + \frac{26!}{5!21!} + \ldots + 13 \text{ terms}\right)$

$\frac{1}{26!}\left({}^{26}C_1 + {}^{26}C_3 + {}^{26}C_5 + \ldots + 13 \text{ terms}\right)$

$\frac{1}{26!}\left({}^{26}C_1 + {}^{26}C_3 + \ldots + {}^{26}C_{25}\right)$

$\Rightarrow S = \frac{1}{26!} \times 2^{25}$

$\Rightarrow 13S = \frac{2^{24}}{25!}$

so $n + k = 25 + 24 = 49$


---

## Q15 · Sequences and Series · OK · PDF page 8

Consider an A.P.: $a_1, a_2, \ldots, a_n; a_1 > 0$. If $a_2 - a_1 = \frac{-3}{4}, a_n = \frac{1}{4}a_1$, and $\sum_{i=1}^{n} a_i = \frac{525}{2}$, then $\sum_{i=1}^{17} a_i$ is equal to

- **(A)** 476
- **(B)** 952
- **(C)** 238 ✅
- **(D)** 136

**Answer:** C

**Solution:**

$S_n = \frac{n}{2}[a_1 + a_n] = \frac{525}{2}, d = \frac{-3}{4}$

$\frac{n}{2}\left[a_1 + \frac{a_1}{4}\right] = \frac{525}{2}$

$\frac{5a_1n}{4} = 525$

$a_1n = 420$

$a_n = a_1 + (n - 1)\left(\frac{-3}{4}\right)$

$\Rightarrow \frac{-3}{4}a_1 = \left(\frac{-3}{4}\right)(n - 1) \Rightarrow a_1 = n - 1$

$n(n - 1) = 420$

$n^2 - n - 420 = 0$

$(n - 21)(n + 20) = 0$

$n = 21, a_1 = 20$

$\sum_{i=1}^{17} a_i = \frac{17}{2}[2a_1 + 16d]$

$= \frac{17}{2}\left[40 + 16\left(\frac{-3}{4}\right)\right]$

$= \frac{17}{2}[40 - 12]$

$= 17 \times 14 = 238$


---

## Q16 · Continuity and Differentiability · OK · PDF page 8

Let $\alpha, \beta \in \mathbb{R}$ be such that the function


$$
f(x) = \begin{cases} 2\alpha\left(x^2 - 2\right) + 2\beta x & , x < 1 \\ (\alpha + 3)x + (\alpha - \beta) & , x \ge 1 \end{cases}
$$


be differentiable at all $x \in \mathbb{R}$. Then $34(\alpha + \beta)$ is equal to

- **(A)** 84
- **(B)** 48 ✅
- **(C)** 36
- **(D)** 24

**Answer:** B

**Solution:**

$f(x) = \begin{cases} 2\alpha x^2 + 2\beta x - 4\alpha; & x < 1 \\ (\alpha + 3)x + \alpha - \beta; & x \ge 1 \end{cases}$

$f(1) = 2\alpha - \beta + 3, f\left(1^-\right) = -2\alpha + 2\beta$

$2\alpha - \beta + 3 = 2\beta - 2\alpha \Rightarrow 4\alpha - 3\beta + 3 = 0$ $\quad$....(1)

$f'\left(1^-\right) = 4\alpha + 2\beta, f'\left(1^+\right) = \alpha + 3$

$4\alpha + 2\beta = \alpha + 3 \Rightarrow 3\alpha + 2\beta - 3 = 0$ $\quad$....(2)

Solving (1) & (2)

We get $\alpha = \frac{3}{17}, \beta = \frac{21}{17}$

$\Rightarrow 34(\alpha + \beta) = 34 \times \frac{24}{17} = 48$


---

## Q17 · Probability · OK · PDF page 9

From a lot containing 10 defective and 90 non-defective bulbs, 8 bulbs are selected one by one with replacement. Then the probability of getting at least 7 defective bulbs is :-

- **(A)** $\frac{7}{10^7}$
- **(B)** $\frac{81}{10^8}$
- **(C)** $\frac{67}{10^8}$
- **(D)** $\frac{73}{10^8}$ ✅

**Answer:** D

**Solution:**

10 defective & 90 non-defective

Req. probability = (7 def 1 fair) or (8 defective)

Req. probability $= \frac{\left(10^7 \times 90\right) \times 8 + 10^8}{100^8}$

$= \frac{72 \times 10^8 + 10^8}{100^8} = \frac{73}{10^8}$


---

## Q18 · Statistics · OK · PDF page 9

The mean and variance of a data of 10 observations are 10 and 2, respectively. If an observation $\alpha$ in this data is replaced by $\beta$, then the mean and variance become 10.1 and 1.99, respectively. Then $\alpha + \beta$ equals.

- **(A)** 10
- **(B)** 15
- **(C)** 5
- **(D)** 20 ✅

**Answer:** D

**Solution:**

Let first 10 numbers are $x_1, x_2, \ldots, x_9, \alpha$

$\Rightarrow \alpha + \sum_{i=1}^{9} x_i = 100 \Rightarrow \sum_{i=1}^{9} x_i = 100 - \alpha$

Variance $= \left(\frac{\sum x_i^2}{n}\right) - \left(\frac{\sum x_i}{n}\right)^2$

$\Rightarrow \frac{\sum x_i^2}{n} = 102$

$\Rightarrow x_1^2 + x_2^2 + \ldots + x_9^2 + \alpha^2 = 1020 \Rightarrow \sum_{i=1}^{9} x_i^2 = 1020 - \alpha^2$

In second case, let number are

$x_1, x_2, \ldots, x_9, \beta$

$100 - \alpha + \beta = 101 \Rightarrow \beta - \alpha = 1$

$\frac{\sum x_i^2 + \beta^2}{10} - (10.1)^2 = 1.99$

$\beta^2 - \alpha^2 = 20 \Rightarrow \beta + \alpha = 20$


---

## Q19 · Application of Integrals · OK · PDF page 10

Let $A_1$ be the bounded area enclosed by the curves $y = x^2 + 2, x + y = 8$ and y-axis that lies in the first quadrant. Let $A_2$ be the bounded area enclosed by the curves $y = x^2 + 2, y^2 = x, x = 2$, and y-axis that lies in the first quadrant. Then $A_1 - A_2$ is equal to

- **(A)** $\frac{2}{3}\left(2\sqrt{2} + 1\right)$ ✅
- **(B)** $\frac{2}{3}\left(4\sqrt{2} + 1\right)$
- **(C)** $\frac{2}{3}\left(\sqrt{2} + 1\right)$
- **(D)** $\frac{2}{3}\left(3\sqrt{2} + 1\right)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2026-01-24-s1-mat-q19/1.png" alt="region between the y-axis, the parabola y = x² + 2 from (0, 2) and the line x + y = 8 from (0, 8), meeting at (2, 6); the line meets the x-axis at (8, 0)">

$A_1 = \int_0^2\left((8 - x) - \left(x^2 + 2\right)\right)dx$

$A_1 = \int_0^2\left(6 - x - x^2\right)dx$

$A_1 = \left(6x - \frac{x^2}{2} - \frac{x^3}{3}\right)_0^2 = 12 - 2 - \frac{8}{3} = 10 - \frac{8}{3} = \frac{22}{3}$

<img src="images/jeemain-2026-01-24-s1-mat-q19/2.png" alt="region between the parabola y = x² + 2 from (0, 2) to (2, 6) and the curve y² = x up to (2, √2), bounded by the y-axis and x = 2">

$A_2 = \int_0^2\left(x^2 + 2\right)dx - \frac{2}{3}\left(2\sqrt{2}\right)$

$A_2 = \left(\frac{x^3}{3} + 2x\right)_0^2 - \frac{4\sqrt{2}}{3}$

$A_2 = \frac{8}{3} + 4 - \frac{4\sqrt{2}}{3} = \frac{20}{3} - \frac{4\sqrt{2}}{3}$

$A_1 - A_2 = \frac{2}{3} + \frac{4\sqrt{2}}{3}$


---

## Q20 · Complex Numbers and Quadratic Equations · OK · PDF page 10

The number of the real solutions of the equation : $x|x + 3| + |x - 1| - 2 = 0$ is

- **(A)** 3 ✅
- **(B)** 2
- **(C)** 5
- **(D)** 4

**Answer:** A

**Solution:**

Regions on the number line: III $(x < -3)$, II $(-3 \le x < 1)$, I $(x \ge 1)$

<b>(I)</b> $x^2 + 3x + x - 1 - 2 = 0$

$x^2 + 4x - 3 = 0$

$x = -2 + \sqrt{7}$ (rejected), $-2 - \sqrt{7}$ (rejected)

<b>(II)</b>

$x^2 + 3x + 1 - x - 2 = 0$

$x^2 + 2x - 1 = 0$

$x = -1 + \sqrt{2}, -1 - \sqrt{2}$

<b>(III)</b>

$-x^2 - 3x + 1 - x - 2 = 0$

$x^2 + 4x + 1 = 0$

$x = -2 - \sqrt{3}, -2 + \sqrt{3}$ (rejected)


---

## Q21 · Differential Equations · OK · PDF page 11

Let a differentiable function f satisfy the equation $\int_0^{36} f\left(\frac{tx}{36}\right)dt = 4\alpha f(x)$. If $y = f(x)$ is a standard parabola passing through the points $(2, 1)$ and $(-4, \beta)$, Then $\beta^\alpha$ is equal to \_\_\_\_ .


**Answer:** 64 (± 0)

**Solution:**

$\int_0^{36} f\left(\frac{tx}{36}\right)dt = 4\alpha f(x)$, Put $\frac{tx}{36} = y$

$\frac{dy}{dt} = \frac{x}{36}$

$\int_0^x \frac{f(y)36dy}{x} = 4\alpha f(x)$

$\int_0^x f(y)dy = \frac{\alpha f(x)x}{9}$

$f(x) = \frac{\alpha}{9}\left(f(x) + xf'(x)\right)$

$\left(1 - \frac{\alpha}{9}\right)f(x) = \frac{\alpha x}{9}f'(x) \Rightarrow (9 - \alpha)f(x) = \alpha xf'(x)$

$\frac{f'(x)}{f(x)} = \left(\frac{9}{\alpha} - 1\right)\frac{1}{x}$

$\log_e f(x) = \left(\frac{9}{\alpha} - 1\right)\log_e x + \log_e c$

$f(x) = cx^{\left(\frac{9}{\alpha} - 1\right)}$ for standard parabola

$\frac{9}{\alpha} - 1 = 2$

$\alpha = 3$

$f(x) = cx^2$

passing through $(2, 1)$

$1 = 4c \Rightarrow c = 1/4$

$y = \frac{x^2}{4}$ passing through $(-4, \beta)$

$\beta = 4$

$\beta^\alpha = 4^3 = 64$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 12

Let a line L passing through the point $P(1, 1, 1)$ be perpendicular to the lines $\frac{x - 4}{4} = \frac{y - 1}{1} = \frac{z - 1}{1}$ and $\frac{x - 17}{1} = \frac{y - 71}{1} = \frac{z}{0}$. Let the line L intersect the yz-plane at the point Q. Another line parallel to L and passing through the point $S(1, 0, -1)$ intersects the yz-plane at the point R. Then the square of the area of the parallelogram PQRS is equal to \_\_\_\_ .


**Answer:** 6 (± 0)

**Solution:**

$d_1 = \langle 4, 1, 1 \rangle$ and $d_2 = \langle 1, 1, 0 \rangle$

$d_L = d_1 \times d_2 = \begin{vmatrix} i & j & k \\ 4 & 1 & 1 \\ 1 & 1 & 0 \end{vmatrix} = \langle -1, 1, 3 \rangle$

Line L passes through $P\langle 1, 1, 1 \rangle$ with $d_L = \langle -1, 1, 3 \rangle$

$r(t) = \langle 1, 1, 1 \rangle + t\langle -1, 1, 3 \rangle$

$= \langle 1 - t, 1 + t, 1 + 3t \rangle$

For point Q; $x = 0$

$\Rightarrow t = 1$

$Q = \langle 0, 2, 4 \rangle$

Another

Line parallel to L passes through $S\langle 1, 0, -1 \rangle$

with $d_L = \langle -1, 1, 3 \rangle$

$r'(u) = \langle 1, 0, -1 \rangle + \mu\langle -1, 1, 3 \rangle$

$= \langle 1 - \mu, \mu, -1 + 3\mu \rangle$

for point R, $x = 0$

$\Rightarrow \mu = 1$

$R\langle 0, 1, 2 \rangle$

Area of parallelogram with adjacent vectors $\overrightarrow{PQ}$ and $\overrightarrow{PS}$

$\overrightarrow{PQ} = \langle -1, 1, 3 \rangle$

$\overrightarrow{PS} = \langle 0, -1, -2 \rangle$

Area of parallelogram

$\overrightarrow{PQ} \times \overrightarrow{PS} = \begin{vmatrix} i & j & k \\ -1 & 1 & 3 \\ 0 & -1 & -2 \end{vmatrix} = \langle 1, -2, 1 \rangle$

Area $= \sqrt{1^2 + (-2)^2 + 1^2} = \sqrt{6}$


---

## Q23 · Permutations and Combinations · OK · PDF page 13

The number of numbers greater than 5000, less than 9000 and divisible by 3, that can be formed using the digits 0, 1, 2, 5, 9, if the repetition of the digits is allowed, is \_\_\_\_


**Answer:** 42 (± 0)

**Solution:**

(1) all different

$5, 0, 1, 9 \Rightarrow 3! = 6$ ways

(2) 2 alike, 2 different

$5, 0, 0, 1 \Rightarrow 3$ ways

$5, 1, 1, 2 \Rightarrow 3$ ways

$5, 2, 2, 0 \Rightarrow 3$ ways

$5, 2, 2, 9 \Rightarrow 3$ ways

$5, 5, 0, 2 \Rightarrow 6$ ways

$5, 5, 2, 9 \Rightarrow 6$ ways

$5, 1, 9, 9 \Rightarrow 3$ ways

(3) 3 alike, 1 different

$5, 5, 5, 0 \Rightarrow 3$ ways

$5, 5, 5, 9 \Rightarrow 3$ ways

(4) 2 alike, 2 other alike

$5, 5, 1, 1 \Rightarrow 3$ ways

Total ways $= 42$


---

## Q24 · Application of Derivatives · OK · PDF page 13

Let $(2\alpha, \alpha)$ be the largest interval in which the function $f(t) = \frac{|t + 1|}{t^2}, t < 0$, is strictly decreasing. Then the local maximum value of the function $g(x) = 2\log_e(x - 2) + \alpha x^2 + 4x - \alpha, x > 2$, is \_\_\_\_


**Answer:** 4 (± 0)

**Solution:**

Drawing graph of $f(t)$ for $t < 0$

<img src="images/jeemain-2026-01-24-s1-mat-q24/1.png" alt="graph of f(t) for t < 0: rising to a local maximum at t = −2, falling to zero at t = −1, then rising steeply towards t = 0; f(t) is decreasing in (−2, −1) ⇒ α = −1">

$g(x) = 2\log_e(x - 2) - x^2 + 4x + 1; x > 2$

$g'(x) = \frac{2}{x - 2} - 2(x - 2); x > 2$

$g'(x) = 2\frac{1 - (x - 2)^2}{(x - 2)} = 2\frac{-(x - 3)(x - 1)}{(x - 2)}$

Sign of $g'(x)$: + on (2, 3), − after 3, as $x > 2$

maxima occur at $x = 3$

$g(3) = 2\log_e 1 - 9 + 12 + 1 = 4$


---

## Q25 · Matrices · OK · PDF page 14

The number of $3 \times 2$ matrices A, which can be formed using the elements of the set $\{-2, -1, 0, 1, 2\}$ such that the sum of all the diagonal elements of $A^TA$ is 5, is \_\_\_\_


**Answer:** 312 (± 0)

**Solution:**

$\begin{pmatrix} a_1 & b_1 \\ a_2 & b_2 \\ a_3 & b_3 \end{pmatrix}_{3 \times 2}$

$A^TA = \begin{pmatrix} a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \end{pmatrix}_{2 \times 3}\begin{pmatrix} a_1 & b_1 \\ a_2 & b_2 \\ a_3 & b_3 \end{pmatrix}_{3 \times 2}$

$= \begin{pmatrix} a_1^2 + a_2^2 + a_3^2 & \_\_\_ \\ \_\_\_ & b_1^2 + b_2^2 + b_3^2 \end{pmatrix}$

$\text{Tr}\left(A^TA\right) = a_1^2 + a_2^2 + a_3^2 + b_1^2 + b_2^2 + b_3^2 = 5$

$\{2, 1, 0, 0, 0, 0\}$

$\{2, -1, 0, 0, 0, 0\}$

$\{-2, 1, 0, 0, 0, 0\}$

$\{-2, -1, 0, 0, 0, 0\}$

$\{1, 1, 1, 1, 1, 0\}$

$\{-1, -1, -1, -1, -1, 0\}$

$\{1, 1, 1, 1, -1, 0\}$

$\{-1, -1, -1, -1, 1, 0\}$

$\{1, 1, 1, -1, -1, 0\}$

$\{-1, -1, -1, 1, 1, 0\}$

No. of ways $= \frac{6!}{4!} \times 4 + 2 \times \frac{6!}{5!} + 2 \times \frac{6!}{4!} + 2 \times \frac{6!}{3!2!}$

$= \frac{6!}{3!} + 2 \times 6 + \frac{6!}{3!}\left(\frac{1}{2} + 1\right)$

$= 120 + 120 + 12 + 60 = 312$
