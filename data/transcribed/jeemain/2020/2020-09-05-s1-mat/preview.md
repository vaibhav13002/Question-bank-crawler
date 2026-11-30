# 5 Sep 2020 Shift 1 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-05-s1/resonance_Mathematics.pdf`


---

## Q1 · Sets · OK · PDF page 3

A survey shows that 73% of the persons working in an office like coffee, whereas 65% like tea. If x denotes the percentage of them, who like both coffee and tea, then x cannot be :

- **(A)** 36 ✅
- **(B)** 63
- **(C)** 38
- **(D)** 54

**Answer:** A

**Solution:**

$n(C) = 73,\ n(T) = 65,\ n(C \cap T) = x$

$n(C \cup T) \le 100$

$\Rightarrow n(C) + n(T) - n(C \cap T) \le 100$

$\Rightarrow x \ge 38$

$n(C \cap T) \le \min(n(C), n(T)) \Rightarrow x \le 65$

$\Rightarrow 38 \le x \le 65$


---

## Q2 · Continuity and Differentiability · OK · PDF page 3

If the function $f(x) = \begin{cases} k_1(x - \pi)^2 - 1, & x \le \pi \\ k_2 \cos x, & x \gt \pi \end{cases}$ is twice differentiable, then the ordered pair $(k_1, k_2)$ is equal to :

- **(A)** $\left(\frac{1}{2}, -1\right)$
- **(B)** $\left(\frac{1}{2}, 1\right)$ ✅
- **(C)** $(1, 0)$
- **(D)** $(1, 1)$

**Answer:** B

**Solution:**

$f(x)$ is differentiable, so it is also continuous

then $f(\pi) = -1,\ f(\pi^+) = -k_2$

$k_2 = 1$

Now $f'(x) = \begin{cases} 2k_1(x - \pi), & x \le \pi \\ -k_2 \sin x, & x \gt \pi \end{cases}$

then $f'(\pi^-) = f'(\pi^+) = 0$

$f''(x) = \begin{cases} 2k_1, & x \le \pi \\ -k_2 \cos x, & x \gt \pi \end{cases}$

then $2k_1 = k_2$

$k_1 = \frac{1}{2}$


---

## Q3 · Sequences and Series · OK · PDF page 3

If $3^{2\sin 2\alpha - 1}$, 14 and $3^{4 - 2\sin 2\alpha}$ are the first three terms of an A.P. for some $\alpha$, then the sixth term of this A.P. is

- **(A)** 81
- **(B)** 65
- **(C)** 66 ✅
- **(D)** 78

**Answer:** C

**Solution:**

a, b, c are in AP then

$2b = a + c$

$28 = 3^{2\sin 2\theta - 1} + 3^{4 - 2\sin 2\theta}$

Put $3^{2\sin 2\theta} = x$

$28 = \frac{x}{3} + \frac{81}{x} \Rightarrow x^2 - 84x + 243 = 0$

$(x - 3)(x - 81) = 0$

$3^{2\sin 2\theta} = 3$ or $3^4$

$2\sin 2\theta = 1$ or 4

$\sin 2\theta = \frac{1}{2}$

terms are 1, 14, 27, ..... then $T_6 = 1 + 5(13)$

$= 66$


---

## Q4 · Inverse Trigonometric Functions · OK · PDF page 4

If S is the sum of the first 10 terms of the series $\tan^{-1}\left(\frac{1}{3}\right) + \tan^{-1}\left(\frac{1}{7}\right) + \tan^{-1}\left(\frac{1}{13}\right) + \tan^{-1}\left(\frac{1}{21}\right) + \ldots$, then $\tan(S)$ is equal to :

- **(A)** $-\frac{6}{5}$
- **(B)** $\frac{5}{11}$
- **(C)** $\frac{5}{6}$ ✅
- **(D)** $\frac{10}{11}$

**Answer:** C

**Solution:**

$S = \tan^{-1}\frac{1}{3} + \tan^{-1}\frac{1}{7} + \tan^{-1}\frac{1}{13} + \ldots$ up to 10 terms

$S = \tan^{-1}\left(\frac{2 - 1}{1 + 1 \cdot 2}\right) + \tan^{-1}\left(\frac{3 - 2}{1 + 2 \cdot 3}\right) + \tan^{-1}\left(\frac{4 - 3}{1 + 3 \cdot 4}\right) + \ldots + \tan^{-1}\left(\frac{11 - 10}{1 + 11 \cdot 10}\right)$

$S = (\tan^{-1}2 - \tan^{-1}1) + (\tan^{-1}3 - \tan^{-1}2) + \ldots + (\tan^{-1}11 - \tan^{-1}10)$

$S = \tan^{-1}11 - \tan^{-1}1$

$S = \tan^{-1}(11) - \frac{\pi}{4}$

$\tan(S) = \frac{5}{6}$


---

## Q5 · Binomial Theorem · OK · PDF page 4

If $2^{10} + 2^9 \cdot 3^1 + 2^8 \cdot 3^2 + \ldots + 2 \cdot 3^9 + 3^{10} = S - 2^{11}$ then S is equal to

- **(A)** $3^{11}$ ✅
- **(B)** $2 \cdot 3^{11}$
- **(C)** $\frac{3^{11}}{2} + 2^{10}$
- **(D)** $3^{11} - 2^{12}$

**Answer:** A

**Solution:**

$S' = 2^{10} + 2^9 \cdot 3 + 2^8 \cdot 3^2 + \ldots + 2 \cdot 3^9 + 3^{10}$

G.P. $\rightarrow a = 2^{10},\ r = \frac{3}{2},\ n = 11$

$S' = 2^{10} \cdot \frac{\left(\frac{3}{2}\right)^{11} - 1}{\frac{3}{2} - 1} = 2^{11}\left(\frac{3^{11}}{2^{11}} - 1\right)$

$= 3^{11} - 2^{11}$


---

## Q6 · Conic Sections · OK · PDF page 4

If the common tangent to the parabolas, $y^2 = 4x$ and $x^2 = 4y$ also touches the circle, $x^2 + y^2 = c^2$, then c is equal to :

- **(A)** $\frac{1}{\sqrt{2}}$ ✅
- **(B)** $\frac{1}{2\sqrt{2}}$
- **(C)** $\frac{1}{2}$
- **(D)** $\frac{1}{4}$

**Answer:** A

> ⚠️ The printed working ends with c^2 = 1/2 (so c = 1/sqrt 2), which matches the answer option 1.

**Solution:**

$y^2 = 4x$ & $x^2 = 4y$

any tangent of $y^2 = 4x$ is $y = mx + \frac{1}{m}$

it also tangent for $x^2 = 4y$

$\therefore \frac{1}{m} = -m^2 \Rightarrow m = -1$

$\therefore$ common tangent is $y = -x - 1$, it also touches $x^2 + y^2 = c^2$

$\therefore 1 = c^2 \cdot (1 + 1) \Rightarrow c^2 = \frac{1}{2}$


---

## Q7 · Differential Equations · OK · PDF page 5

If $y = y(x)$ is the solution of the differential equation $\frac{5 + e^x}{2 + y}\frac{dy}{dx} + e^x = 0$ satisfying $y(0) = 1$, then a value of $y(\log_e 13)$ is :

- **(A)** -1 ✅
- **(B)** 0
- **(C)** 2
- **(D)** 1

**Answer:** A

**Solution:**

Given $\frac{dy}{2 + y} = \frac{-e^x dx}{5 + e^x}$

$\ell n(2 + y) = -\ell n(5 + e^x) + \ell nC$

$y = \frac{C}{5 + e^x} - 2$

$y(0) = 1\ \therefore C = 18$

$y = \frac{18}{5 + e^x} - 2$

$\therefore y(\log_e 13) = -1$


---

## Q8 · Integrals · OK · PDF page 5

If $\int (e^{2x} + 2e^x - e^{-x} - 1)e^{(e^x + e^{-x})}dx = g(x)e^{(e^x + e^{-x})} + c$, where c is a constant of integration, then g(0) is equal to :

- **(A)** 1
- **(B)** e
- **(C)** $e^2$
- **(D)** 2 ✅

**Answer:** D

**Solution:**

$I = \int (e^{2x} + 2e^x - e^{-x} - 1)e^{(e^x + e^{-x})}dx$

$I = \int (e^{2x} + e^x - 1)e^{(e^x + e^{-x})}dx + \int (e^x - e^{-x})e^{e^x + e^{-x}}dx$

$I = \int (e^x + 1 - e^{-x})e^{e^x + e^{-x} + x}dx + e^{e^x + e^{-x}}$

$e^x + e^{-x} + x = u$

$(e^x - e^{-x} + 1)dx = du$

$I = e^{e^x + e^{-x} + x} + e^{e^x + e^{-x}} = e^{e^x + e^{-x}}(e^x + 1)$

then $g(x) = e^x + 1$

$g(0) = 2$


---

## Q9 · Limits and Derivatives · OK · PDF page 5

If $\alpha$ is the positive root of the equation, $p(x) = x^2 - x - 2 = 0$, then $\lim_{x \to \alpha^+} \frac{\sqrt{1 - \cos(p(x))}}{x + \alpha - 4}$ is equal to :

- **(A)** $\frac{3}{2}$
- **(B)** $\frac{3}{\sqrt{2}}$ ✅
- **(C)** $\frac{1}{\sqrt{2}}$
- **(D)** $\frac{1}{2}$

**Answer:** B

**Solution:**

$P(x) = 0$

$x^2 - x - 2 = 0$

$(x - 2)(x + 1) = 0$

$x = 2, -1\ \therefore \alpha = 2$

Now $\lim_{x \to 2^+} \frac{\sqrt{1 - \cos(x^2 - x - 2)}}{x - 2} \Rightarrow \lim_{x \to 2^+} \frac{\sqrt{2\sin^2\left(\frac{x^2 - x - 2}{2}\right)}}{x - 2}$

$\Rightarrow \lim_{x \to 2^+} \frac{\sqrt{2}\left|\sin\left(\frac{x^2 - x - 2}{2}\right)\right|}{x - 2}$

for $x \to 2^+$, $\frac{x^2 - x - 2}{2} \to 0^+$

$\lim_{x \to 2^+} \frac{\sqrt{2}\sin\left(\frac{x^2 - x - 2}{2}\right)}{\left(\frac{x^2 - x - 2}{2}\right)} \cdot \frac{\frac{x^2 - x - 2}{2}}{(x - 2)} \Rightarrow \lim_{x \to 2^+} \frac{1}{\sqrt{2}} \cdot \frac{(x - 2)(x + 1)}{(x - 2)} = \frac{3}{\sqrt{2}}$


---

## Q10 · Conic Sections · OK · PDF page 6

If the co-ordinates of two points A and B are $(\sqrt{7}, 0)$ and $(-\sqrt{7}, 0)$ respectively and P is any point on the conic, $9x^2 + 16y^2 = 144$, then PA + PB is equal to :

- **(A)** 8 ✅
- **(B)** 16
- **(C)** 9
- **(D)** 6

**Answer:** A

**Solution:**

For ellipse $\frac{x^2}{16} + \frac{y^2}{9} = 1$, $a = 4,\ b = 3,\ e = \sqrt{1 - \frac{9}{16}} = \frac{\sqrt{7}}{4}$

A and B are foci

then $PA + PB = 2a = 2(4) = 8$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 6

The product of the roots of the equation $9x^2 - 18|x| + 5 = 0$ is :

- **(A)** $\frac{25}{81}$ ✅
- **(B)** $\frac{5}{27}$
- **(C)** $\frac{25}{9}$
- **(D)** $\frac{5}{9}$

**Answer:** A

**Solution:**

$\therefore x^2 = |x|^2 = t$ let

$9t^2 - 18t + 5 = 0$

$(3t - 1)(3t - 5) = 0$

$|x| = \frac{1}{3}, \frac{5}{3}$

product of roots $= \frac{1}{3}\left(-\frac{1}{3}\right)\left(\frac{5}{3}\right)\left(\frac{-5}{3}\right) = \frac{25}{81}$


---

## Q12 · Vector Algebra · OK · PDF page 6

If the volume of a parallelopiped, whose conterminous edges are given by the vectors $\vec{a} = \hat{i} + \hat{j} + n\hat{k}$, $\vec{b} = 2\hat{i} + 4\hat{j} - n\hat{k}$ and $\vec{c} = \hat{i} + n\hat{j} + 3\hat{k}$ $(n \ge 0)$, is 158 cu-units, then :

- **(A)** $n = 7$
- **(B)** $n = 9$
- **(C)** $\vec{b} \cdot \vec{c} = 10$ ✅
- **(D)** $\vec{a} \cdot \vec{c} = 17$

**Answer:** C

**Solution:**

Volume of parallelepiped $v = |[\vec{a}\ \vec{b}\ \vec{c}]|$

$v = \begin{vmatrix} 1 & 1 & n \\ 2 & 4 & -n \\ 1 & n & 3 \end{vmatrix} = \pm 158$

$1(12 + n^2) - 1(6 + n) + n(2n - 4) = \pm 158$

$3n^2 - 5n - 152 = 0$ or $3n^2 - 5n + 164 = 0$ ($D \lt 0$, no real roots)

$n = 8, -\frac{19}{3} \Rightarrow n = 8$

then $\vec{b} \cdot \vec{c} = 2 + 4n - 3n = 10$

$\vec{a} \cdot \vec{c} = 1 + n + 3n = 33$


---

## Q13 · Application of Derivatives · OK · PDF page 7

If the point P on the curve, $4x^2 + 5y^2 = 20$ is farthest from the point Q(0, -4), then $PQ^2$ is equal to :

- **(A)** 29
- **(B)** 48
- **(C)** 21
- **(D)** 36 ✅

**Answer:** D

**Solution:**

Equation $\frac{x^2}{5} + \frac{y^2}{4} = 1$ then $P(\sqrt{5}\cos\theta, 2\sin\theta)$

$(PQ)^2 = 5\cos^2\theta + 4(\sin\theta + 2)^2 = \cos^2\theta + 16\sin\theta + 20 = -\sin^2\theta + 16\sin\theta + 21$

$= 85 - (\sin\theta - 8)^2$

$= (PQ)^2_{\max} = 85 - 49 = 36$, $\because (\sin\theta - 8)^2 \in [49, 81]$


---

## Q14 · Three Dimensional Geometry · OK · PDF page 7

If (a, b, c) is the image of the point (1, 2, -3) in the line, $\frac{x + 1}{2} = \frac{y - 3}{-2} = \frac{z}{-1}$, then a + b + c is equal to :

- **(A)** 3
- **(B)** -1
- **(C)** 2 ✅
- **(D)** 1

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-09-05-s1-mat-q14/1.png" alt="Point P(1, 2, -3) with the perpendicular from P meeting the line (x + 1)/2 = (y - 3)/(-2) = z/(-1) = r at the foot R, extended to the image point Q(a, b, c)">

$R(-1 + 2r,\ 3 - 2r,\ -r)$

dr's of PR are $(2 - 2r,\ -1 + 2r,\ -3 + r)$

Then $2(2 - 2r) + 2(1 - 2r) + 1(3 - r) = 0$

$9 - 9r = 0 \Rightarrow r = 1$

$R(1, 1, -1)$

then $a + 1 = 2,\ b + 2 = 2,\ c - 3 = -2$

$a = 1,\ b = 0,\ c = 1$

$\therefore a + b + c = 2$


---

## Q15 · Complex Numbers and Quadratic Equations · OK · PDF page 7

If the four complex numbers $z, \bar{z}, \bar{z} - 2\mathrm{Re}(\bar{z})$ and $z - 2\mathrm{Re}(z)$ represent the vertices of a square of side 4 units in the Argand plane, then $|z|$ is equal to :

- **(A)** 4
- **(B)** 2
- **(C)** $4\sqrt{2}$
- **(D)** $2\sqrt{2}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2020-09-05-s1-mat-q15/1.png" alt="Square ABCD in the Argand plane with A(z) bottom left, B(z conjugate) bottom right, C(z conjugate minus 2Re(z conjugate)) top right and D(z minus 2Re(z)) top left">

let $z = x + iy$

$\therefore$ length of side = 4

then $|z - \bar{z}| = 4$

$|2iy| = 4$

$|y| = 2$

also $|z - (z - 2\mathrm{Re}(z))| = 4$

$|2x| = 4 \Rightarrow |x| = 2$

$|z| = \sqrt{x^2 + y^2} = 2\sqrt{2}$


---

## Q16 · Determinants · OK · PDF page 8

If the minimum and the maximum values of the function $f : \left[\frac{\pi}{4}, \frac{\pi}{2}\right] \to \mathbb{R}$, defined by $f(\theta) = \begin{vmatrix} -\sin^2\theta & -1 - \sin^2\theta & 1 \\ -\cos^2\theta & -1 - \cos^2\theta & 1 \\ 12 & 10 & -2 \end{vmatrix}$ are m and M respectively, then the ordered pair (m, M) is equal to :

- **(A)** $(-4, 4)$
- **(B)** $(0, 2\sqrt{2})$
- **(C)** $(-4, 0)$ ✅
- **(D)** $(0, 4)$

**Answer:** C

**Solution:**

$C_2 \to C_2 - C_1$

$f(\theta) = \begin{vmatrix} -\sin^2\theta & -1 & 1 \\ -\cos^2\theta & -1 & 1 \\ 12 & -2 & -2 \end{vmatrix} = 4(\cos^2\theta - \sin^2\theta) = 4\cos 2\theta,\ \theta \in \left[\frac{\pi}{4}, \frac{\pi}{2}\right]$

$f(\theta)_{\max} = M = 0$

$f(\theta)_{\min} = m = -4$


---

## Q17 · Sets · OK · PDF page 8

The negation of the Boolean expression $x \leftrightarrow \sim y$ is equivalent to :

- **(A)** $(\sim x \wedge y) \vee (\sim x \wedge \sim y)$
- **(B)** $(x \wedge y) \vee (\sim x \wedge \sim y)$ ✅
- **(C)** $(x \wedge \sim y) \vee (\sim x \wedge y)$
- **(D)** $(x \wedge y) \wedge (\sim x \vee \sim y)$

**Answer:** B

> ⚠️ Chapter 'Mathematical Reasoning' is not in the taxonomy; filed under Sets.

**Solution:**

Negation of $x \leftrightarrow \sim y$

$\equiv \sim(x \leftrightarrow \sim y)$

$\equiv x \leftrightarrow \sim(\sim y)$

$\equiv x \leftrightarrow y$

$\equiv (x \wedge y) \vee (\sim x \wedge \sim y)$


---

## Q18 · Matrices · OK · PDF page 9

Let $\lambda \in R$. The system of linear equations

$2x_1 - 4x_2 + \lambda x_3 = 1$

$x_1 - 6x_2 + x_3 = 2$

$\lambda x_1 - 10x_2 + 4x_3 = 3$

is inconsistent for :

- **(A)** every value of $\lambda$
- **(B)** exactly two values of $\lambda$
- **(C)** exactly one positive value of $\lambda$
- **(D)** exactly one negative value of $\lambda$ ✅

**Answer:** D

**Solution:**

Here $D = \begin{vmatrix} 2 & -4 & \lambda \\ 1 & -6 & 1 \\ \lambda & -10 & 4 \end{vmatrix} = (\lambda - 3)(3\lambda + 2)$

$D = 0 \Rightarrow \lambda = 3, -\frac{2}{3}$

$D_1 = \begin{vmatrix} 1 & -4 & \lambda \\ 2 & -6 & 1 \\ 3 & -10 & 4 \end{vmatrix} = 2(3 - \lambda)$

For $\lambda = -\frac{2}{3}$, $D_1 \ne 0$


---

## Q19 · Statistics · OK · PDF page 9

The mean and variance of 7 observations are 8 and 16, respectively. If five observation are 2, 4, 10, 12, 14 then the absolute difference of the remaining two observations is :

- **(A)** 1
- **(B)** 2 ✅
- **(C)** 3
- **(D)** 4

**Answer:** B

**Solution:**

$\bar{x} = \frac{2 + 4 + 10 + 12 + 14 + x + y}{7} = 8 \Rightarrow 42 + x + y = 56 \Rightarrow x + y = 14$

$\sigma^2 = \frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2$

$16 = \frac{4 + 16 + 100 + 144 + 196 + x^2 + y^2}{7} - (8)^2$

$\Rightarrow 16 + 64 = \frac{460 + x^2 + y^2}{7}$

$\Rightarrow 560 = 460 + x^2 + y^2 \Rightarrow x^2 + y^2 = 100$ .....(2) $\Rightarrow xy = 48$

$(x - y)^2 = (x + y)^2 - 4xy = 4$

$|x - y| = 2$


---

## Q20 · Integrals · OK · PDF page 10

The value of $\int_{-\pi/2}^{\pi/2} \frac{1}{1 + e^{\sin x}}dx$ is :

- **(A)** $\frac{\pi}{4}$
- **(B)** $\frac{\pi}{2}$ ✅
- **(C)** $\frac{3\pi}{2}$
- **(D)** $\pi$

**Answer:** B

> ⚠️ The printed working writes the replacement as x -> (a + b + x) and the limits of the property as a to c; both are typos for a + b - x and a to b.

**Solution:**

$I = \int_{-\pi/2}^{\pi/2} \frac{1}{1 + e^{\sin x}}dx$

$I = \int_{-\pi/2}^{\pi/2} \frac{e^{\sin x}}{1 + e^{\sin x}}dx$  (replace $x \to (a + b - x)$, using $\int_a^b f(x)dx = \int_a^b f(a + b - x)dx$)

$2I = \int_{-\pi/2}^{\pi/2} 1\,dx \Rightarrow I = \frac{1}{2}\int_{-\pi/2}^{\pi/2} dx$

$I = \frac{1}{2}[x]_{-\pi/2}^{\pi/2} \Rightarrow I = \frac{\pi}{2}$


---

## Q21 · Permutations and Combinations · OK · PDF page 10

The number of words, with or without meaning, that can be formed by taking 4 letters at a time from the letters of the word 'SYLLABUS' such that two letters are distinct and two letters are alike, is \_\_\_\_\_\_\_\_.


**Answer:** 240 (± 0)

**Solution:**

SYLLABUS

S-2, L-2, A, B, Y, U

Required $= {}^2C_1 \cdot {}^5C_2 \cdot \frac{4!}{2!} = 2 \cdot 10 \cdot \frac{24}{2} = 240$


---

## Q22 · Binomial Theorem · OK · PDF page 11

The natural number m, for which the coefficient of x in the binomial expansion of $\left(x^m + \frac{1}{x^2}\right)^{22}$ is 1540, is \_\_\_\_\_\_\_\_.


**Answer:** 13 (± 0)

> ⚠️ The printed working says 20Cr = 1540; the coefficient is 22Cr (22C19 = 1540 for m = 13). The answer is unaffected.

**Solution:**

$T_{r+1} = {}^{22}C_r (x^m)^{22 - r} x^{-2r}$

$T_{r+1} = {}^{22}C_r\, x^{m(22 - r) - 2r}$

$22m - mr - 2r = 1$

$22m - 1 = r(m + 2)$

$r = \frac{22m - 1}{m + 2}$

$r = \frac{22m + 44 - 45}{m + 2}$

$r = 22 - \frac{3 \cdot 3 \cdot 5}{m + 2}$

so possible value of m = 1, 3, 7, 13, 43

but ${}^{20}C_r = 1540$

only possible condition is m = 13


---

## Q23 · Straight Lines · OK · PDF page 11

If the line, $2x - y + 3 = 0$ is at a distance $\frac{1}{\sqrt{5}}$ and $\frac{2}{\sqrt{5}}$ from the lines $4x - 2y + \alpha = 0$ and $6x - 3y + \beta = 0$, respectively, then the sum of all possible values of $\alpha$ and $\beta$ is \_\_\_\_\_\_\_\_.


**Answer:** 30 (± 0)

**Solution:**

$2x - y + 3 = 0$ .....(i)

$4x - 2y + \alpha = 0 \Rightarrow 2x - y + \frac{\alpha}{2} = 0$ ...... (ii)

$6x - 3y + \beta = 0 \Rightarrow 2x - y + \frac{\beta}{3} = 0$ ...... (iii)

$d_1 = \frac{\left|\frac{\alpha}{2} - 3\right|}{\sqrt{2^2 + 1^2}} = \frac{1}{\sqrt{5}} \Rightarrow |\alpha - 6| = 2 \Rightarrow \alpha - 6 = 2, -2 \Rightarrow \alpha = 8, 4$

$d_2 = \frac{\left|\frac{\beta}{3} - 3\right|}{\sqrt{2^2 + 1^2}} = \frac{2}{\sqrt{5}} \Rightarrow |\beta - 9| = 6 \Rightarrow \beta - 9 = 6, -6 \Rightarrow \beta = 15, 3$

Sum of all values of $\alpha$ and $\beta$ = 30.


---

## Q24 · Continuity and Differentiability · OK · PDF page 11

Let $f(x) = x \cdot \left[\frac{x}{2}\right]$, for $-10 \lt x \lt 10$, where [t] denotes the greatest integer function. Then the number of points of discontinuity of f is equal to \_\_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

$-5 \lt \frac{x}{2} \lt 5$

$\Rightarrow \left[\frac{x}{2}\right] = -5, -4, -3, -2, -1, 0, 1, 2, 3, 4$

Hence, function is discontinues at $= -4, -3, -2, -1, 1, 2, 3, 4$

Number of values is 8.


---

## Q25 · Probability · OK · PDF page 12

Four fair dice are thrown independently 27 times. Then the expected number of times, at least two dice show up a three or a five, is \_\_\_\_\_\_\_\_.


**Answer:** 11 (± 0)

**Solution:**

P(at least 2 show 3 or 5) $= {}^4C_2 \left(\frac{2}{6}\right)^2\left(\frac{4}{6}\right)^2 + {}^4C_3\left(\frac{2}{6}\right)^3\left(\frac{4}{6}\right) + {}^4C_4\left(\frac{2}{6}\right)^4$

$= \frac{384 + 128 + 16}{6^4} = \frac{11}{27}$

$n = 27$

$\therefore$ expectation of number of times $= np$

$= 27 \cdot \frac{11}{27} = 11$
