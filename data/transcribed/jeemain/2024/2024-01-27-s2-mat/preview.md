# 27 Jan 2024 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-01-27-s2/careerpoint_que_1733316040.pdf`


---

## Q61 · Conic Sections · OK · PDF page 16

Let $e_1$ be the eccentricity of the hyperbola $\frac{x^2}{16} - \frac{y^2}{9} = 1$ and $e_2$ be the eccentricity of the ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $a \gt b$, which passes through the foci of the hyperbola. If $e_1 e_2 = 1$, then the length of the chord of the ellipse parallel to the x-axis and passing through $(0, 2)$ is:

- **(A)** $\frac{10\sqrt{5}}{3}$ ✅
- **(B)** $3\sqrt{5}$
- **(C)** $4\sqrt{5}$
- **(D)** $\frac{8\sqrt{5}}{3}$

**Answer:** A

**Solution:**

$\frac{x^2}{16} - \frac{y^2}{9} = 1$

$e_1 = \frac{\sqrt{16 + 9}}{4} = \frac{5}{4}$

foci $(\pm 5, 0)$

$e_1 e_2 = 1$

$\therefore e_2 = \frac{4}{5}$

$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ passes through $(\pm 5, 0)$

$\therefore \frac{25}{a^2} = 1 \Rightarrow a^2 = 25$

$e_2 = \frac{\sqrt{a^2 - b^2}}{a}$

$\frac{4}{5} = \frac{\sqrt{25 - b^2}}{5}$

$\Rightarrow b = 3$

$\frac{x^2}{25} + \frac{y^2}{9} = 1$

For $y = 2$: $\frac{x^2}{25} + \frac{4}{9} = 1$

$\Rightarrow \frac{x^2}{25} = 1 - \frac{4}{9} = \frac{5}{9}$

$\Rightarrow x^2 = \frac{25 \times 5}{9} \Rightarrow x = \frac{5\sqrt{5}}{3}$

$\therefore$ Length of chord $= 2 \times \frac{5\sqrt{5}}{3} = \frac{10\sqrt{5}}{3}$

<img src="images/jeemain-2024-01-27-s2-mat-q61/1.png" alt="Ellipse x^2/25 + y^2/9 = 1 with vertices (±5, 0), (0, ±3) and the horizontal chord through (0, 2)">


---

## Q62 · Determinants · OK · PDF page 17

The values of $\alpha$, for which $\begin{vmatrix} 1 & \frac{3}{2} & \alpha + \frac{3}{2} \\ 1 & \frac{1}{3} & \alpha + \frac{1}{3} \\ 2\alpha + 3 & 3\alpha + 1 & 0 \end{vmatrix} = 0$, lie in the interval

- **(A)** $(-2, 1)$
- **(B)** $(0, 3)$
- **(C)** $(-3, 0)$ ✅
- **(D)** $\left(-\frac{3}{2}, \frac{3}{2}\right)$

**Answer:** C

**Solution:**


$$
\begin{vmatrix} 1 & \frac{3}{2} & \alpha + \frac{3}{2} \\ 1 & \frac{1}{3} & \alpha + \frac{1}{3} \\ 2\alpha + 3 & 3\alpha + 1 & 0 \end{vmatrix} = 0
$$


$C_3 \rightarrow C_3 - (\alpha C_1 + C_2)$


$$
\begin{vmatrix} 1 & \frac{3}{2} & 0 \\ 1 & \frac{1}{3} & 0 \\ 2\alpha + 3 & 3\alpha + 1 & -(2\alpha^2 + 6\alpha + 1) \end{vmatrix} = 0
$$


$\Rightarrow 2\alpha^2 + 6\alpha + 1 = 0$

$\alpha = \frac{-3 + \sqrt{7}}{2}, \frac{-3 - \sqrt{7}}{2}$


---

## Q63 · Straight Lines · OK · PDF page 18

Let R be the interior region between the lines $3x - y + 1 = 0$ and $x + 2y - 5 = 0$ containing the origin. The set of all values of a, for which the points $(a^2, a + 1)$ lie in R, is:

- **(A)** $(-3, 0) \cup \left(\frac{2}{3}, 1\right)$
- **(B)** $(-3, -1) \cup \left(\frac{1}{3}, 1\right)$
- **(C)** $(-3, -1) \cup \left(\frac{1}{3}, 1\right)$
- **(D)** $(-3, 0) \cup \left(\frac{1}{3}, 1\right)$ ✅

**Answer:** D

**Solution:**

$(a^2, a + 1)$ and $(0, 0)$ lie on the same side of $3x - y + 1 = 0$ and $x + 2y - 5 = 0$

$\Rightarrow 3a^2 - (a + 1) + 1 \gt 0$ and $a^2 + 2a + 2 - 5 \lt 0$

$\Rightarrow a(3a - 1) \gt 0$ and $a^2 + 2a - 3 \lt 0$

$\Rightarrow a(3a - 1) \gt 0$ and $(a + 3)(a - 1) \lt 0$

$\Rightarrow a \in (-\infty, 0) \cup \left(\frac{1}{3}, \infty\right)$ and $a \in (-3, 1)$

$\Rightarrow a \in (-3, 0) \cup \left(\frac{1}{3}, 1\right)$

So, option (4) is correct.


---

## Q64 · Integrals · OK · PDF page 18

The integral $\displaystyle\int \frac{(x^8 - x^2)\,dx}{(x^{12} + 3x^6 + 1)\tan^{-1}\left(x^3 + \frac{1}{x^3}\right)}$ is equal to:

- **(A)** $\log_e\left(\left|\tan^{-1}\left(x^3 + \frac{1}{x^3}\right)\right|\right) + C$
- **(B)** $\log_e\left(\left|\tan^{-1}\left(x^3 + \frac{1}{x^3}\right)\right|\right)^3 + C$
- **(C)** $\log_e\left(\left|\tan^{-1}\left(x^3 + \frac{1}{x^3}\right)\right|\right)^{1/3} + C$ ✅
- **(D)** $\log_e\left(\left|\tan^{-1}\left(x^3 + \frac{1}{x^3}\right)\right|\right)^{1/2} + C$

**Answer:** C

**Solution:**

Let $\tan^{-1}\left(x^3 + \frac{1}{x^3}\right) = t$

$\Rightarrow \frac{3}{1 + \left(x^3 + \frac{1}{x^3}\right)^2}\left(x^2 - \frac{1}{x^4}\right)dx = dt$

$\Rightarrow \frac{3(x^8 - x^2)}{x^{12} + 3x^6 + 1}\,dx = dt$

$\displaystyle\int \frac{1}{3}\frac{dt}{t} = \frac{1}{3}\ln|t| + C$

$= \frac{1}{3}\ln\left|\tan^{-1}\left(x^3 + \frac{1}{x^3}\right)\right| + C$

$= \log_e\left(\left|\tan^{-1}\left(x^3 + \frac{1}{x^3}\right)\right|\right)^{1/3} + C$

Hence, option (3) is correct.


---

## Q65 · Complex Numbers and Quadratic Equations · OK · PDF page 19

If $\alpha, \beta$ are the roots of the equation $x^2 - x - 1 = 0$ and $S_n = 2023\alpha^n + 2024\beta^n$, then:

- **(A)** $S_{11} = S_{10} + S_{12}$
- **(B)** $2S_{11} = S_{12} + S_{10}$
- **(C)** $2S_{12} = S_{11} + S_{10}$
- **(D)** $S_{12} = S_{11} + S_{10}$ ✅

**Answer:** D

**Solution:**

We have $x^2 - x - 1 = 0$

By Newton's method

$S_n - S_{n-1} - S_{n-2} = 0$

$\therefore S_n = S_{n-1} + S_{n-2}$

$\therefore S_{12} = S_{11} + S_{10}$


---

## Q66 · Continuity and Differentiability · OK · PDF page 19

Consider the function $f : (0, 2) \rightarrow \mathbb{R}$ defined by $f(x) = \frac{x}{2} + \frac{2}{x}$ and the function g(x) defined by $g(x) = \begin{cases} \min\left\lbrace f(t) \right\rbrace, & 0 \lt t \le x \text{ and } 0 \lt x \le 1 \\ \frac{3}{2} + x, & 1 \lt x \lt 2 \end{cases}$. Then,

- **(A)** g is not continuous for all $x \in (0, 2)$
- **(B)** g is continuous and differentiable for all $x \in (0, 2)$
- **(C)** g is continuous but not differentiable at $x = 1$ ✅
- **(D)** g is neither continuous nor differentiable at $x = 1$

**Answer:** C

**Solution:**

$f(x) = \frac{x}{2} + \frac{2}{x}$

$\Rightarrow f'(x) = \frac{1}{2} - \frac{2}{x^2} = \frac{x^2 - 4}{2x^2}$ for $x \in (0, 2)$

$\Rightarrow f'(x) \lt 0 \Rightarrow f(x)$ is decreasing

Since f(x) is decreasing, f(t) is minimum for t = x in $t \in (0, x]$ $\Rightarrow \min\left\lbrace f(t) \right\rbrace = f(x)$

$\Rightarrow g(x) = \begin{cases} f(x), & x \in (0, 1] \\ \frac{3}{2} + x, & 1 \lt x \lt 2 \end{cases}$

$\Rightarrow g(1) = \frac{1}{2} + \frac{2}{1} = \frac{5}{2}$, also $g(1^+) = \frac{3}{2} + 1 = \frac{5}{2}$

$\Rightarrow g(x)$ is continuous in $(0, 2)$

$g'(x) = \begin{cases} f'(x), & x \in (0, 1] \\ 1, & x \in (1, 2) \end{cases}$

$g'(1) = f'(1) = \frac{1 - 4}{2} = \frac{-3}{2}$

$\Rightarrow g'(1^-) \ne g'(1^+) \Rightarrow$ not differentiable at $x = 1$


---

## Q67 · Relations and Functions · OK · PDF page 20

Let $f : \mathbb{R} - \left\lbrace \frac{-1}{2} \right\rbrace \rightarrow \mathbb{R}$ and $g : \mathbb{R} - \left\lbrace \frac{-5}{2} \right\rbrace \rightarrow \mathbb{R}$ be defined as $f(x) = \frac{2x + 3}{2x + 1}$ and $g(x) = \frac{|x| + 1}{2x + 5}$. Then, the domain of the function fog is :

- **(A)** $\mathbb{R}$
- **(B)** $\mathbb{R} - \left\lbrace \frac{-5}{2} \right\rbrace$ ✅
- **(C)** $\mathbb{R} - \left\lbrace \frac{-7}{4} \right\rbrace$
- **(D)** $\mathbb{R} - \left\lbrace \frac{-5}{2}, -\frac{7}{4} \right\rbrace$

**Answer:** B

**Solution:**

$f(g(x))$

$\Rightarrow g(x) \ne -\frac{1}{2}$

$\frac{|x| + 1}{2x + 5} \ne -\frac{1}{2}$

<strong>Case I :</strong> $x \ge 0$

$\frac{x + 1}{2x + 5} = \frac{-1}{2}$

$2x + 2 = -2x - 5$

$4x = -7$

$x = -\frac{7}{4}$ (Rejected)

<strong>Case II:</strong> $x \lt 0$

$\frac{-x + 1}{2x + 5} = \frac{-1}{2}$

$-2x + 2 = -2x - 5$

$2 = -5$ (Not possible)

$\Rightarrow$ Domain of f(g(x)) = domain of g(x)

$D_{fog} = \mathbb{R} - \left\lbrace \frac{-5}{2} \right\rbrace$


---

## Q68 · Integrals · OK · PDF page 20

For $0 \lt a \lt 1$, the value of the integral $\displaystyle\int_0^{\pi} \frac{dx}{1 - 2a\cos x + a^2}$ is:

- **(A)** $\frac{\pi}{\pi + a^2}$
- **(B)** $\frac{\pi}{1 + a^2}$
- **(C)** $\frac{\pi}{1 - a^2}$ ✅
- **(D)** $\frac{\pi^2}{\pi - a^2}$

**Answer:** C

**Solution:**

Let $I = \displaystyle\int_0^{\pi} \frac{dx}{1 + a^2 - 2a\cos x}$

$I = \frac{1}{2a}\displaystyle\int_0^{\pi} \frac{dx}{\frac{1 + a^2}{2a} - \cos x}$

Let $\alpha = \frac{1 + a^2}{2a}$

$I = \frac{1}{2a}\displaystyle\int_0^{\pi} \frac{dx}{\alpha - \cos x}$

$= \frac{1}{2a}\displaystyle\int_0^{\pi} \frac{dx}{\alpha - \left(\frac{1 - \tan^2\frac{x}{2}}{1 + \tan^2\frac{x}{2}}\right)}$

$= \frac{1}{2a}\displaystyle\int_0^{\pi} \frac{\sec^2\frac{x}{2}\,dx}{(\alpha - 1) + (\alpha + 1)\tan^2\frac{x}{2}}$

Let $\tan\frac{x}{2} = t \Rightarrow \frac{1}{2}\sec^2\frac{x}{2}\,dx = dt$

$I = \frac{1}{a}\displaystyle\int_0^{\infty} \frac{dt}{(\alpha - 1) + (\alpha + 1)t^2}$

$= \frac{1}{a(\alpha + 1)}\displaystyle\int_0^{\infty} \frac{dt}{\left(\frac{\alpha - 1}{\alpha + 1}\right) + t^2}$

$= \frac{1}{a(\alpha + 1)} \cdot \frac{1}{\sqrt{\frac{\alpha - 1}{\alpha + 1}}}\left[\tan^{-1}\left(\frac{t}{\sqrt{\frac{\alpha - 1}{\alpha + 1}}}\right)\right]_0^{\infty}$

$= \frac{1}{a\sqrt{\alpha^2 - 1}}\left[\tan^{-1}\infty - \tan^{-1}0\right]$

$= \frac{\pi}{2a\sqrt{\alpha^2 - 1}} = \frac{\pi}{2a\sqrt{\left(\frac{1 + a^2}{2a}\right)^2 - 1}} = \frac{\pi}{\sqrt{(1 - a^2)^2}} = \frac{\pi}{(1 - a^2)} = \frac{\pi}{1 - a^2}$


---

## Q69 · Three Dimensional Geometry · OK · PDF page 21

Let the image of the point $(1, 0, 7)$ in the line $\frac{x}{1} = \frac{y - 1}{2} = \frac{z - 2}{3}$ be the point $(\alpha, \beta, \gamma)$. Then which one of the following points lies on the line passing through $(\alpha, \beta, \gamma)$ and making angles $\frac{2\pi}{3}$ and $\frac{3\pi}{4}$ with y-axis and z-axis respectively and an acute angle with x-axis?

- **(A)** $(3, 4, 3 - 2\sqrt{2})$ ✅
- **(B)** $(1, 2, 1 - \sqrt{2})$
- **(C)** $(3, -4, 3 + 2\sqrt{2})$
- **(D)** $(1, -2, 1 + \sqrt{2})$

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-01-27-s2-mat-q69/1.png" alt="Point A(1, 0, 7), its foot M(K, 2K + 1, 3K + 2) on the line and image A'">

$\frac{x}{1} = \frac{y - 1}{2} = \frac{z - 2}{3} = K$

$\overrightarrow{AM} = (K - 1)\hat{i} + (2K + 1)\hat{j} + (3K - 5)\hat{k}$

$\overrightarrow{AM} \perp (\hat{i} + 2\hat{j} + 3\hat{k})$

$\Rightarrow (K - 1) + 2(2K + 1) + 3(3K - 5) = 0$

$K + 4K + 9K - 1 + 2 - 15 = 0$

$14K = 14 \Rightarrow K = 1$

$A' \equiv (1, 6, 3)$

Line passing through $(1, 6, 3)$ and angle $\left(\frac{2\pi}{3}, \frac{3\pi}{4}, \theta\right)$, $\theta \in \left(0, \frac{\pi}{2}\right)$

$\Rightarrow \cos^2\left(\frac{2\pi}{3}\right) + \cos^2\left(\frac{3\pi}{4}\right) + \cos^2\theta = 1$

$\Rightarrow \frac{1}{4} + \frac{1}{2} + \cos^2\theta = 1$

$\Rightarrow \cos^2\theta = \frac{1}{4} \Rightarrow \cos\theta = \frac{1}{2}$

$\Rightarrow \frac{x - 1}{\frac{1}{2}} = \frac{y - 6}{-\frac{1}{2}} = \frac{z - 3}{-\frac{1}{\sqrt{2}}}$


---

## Q70 · Sequences and Series · OK · PDF page 22

The 20<sup>th</sup> term from the end of the progression $20, 19\frac{1}{4}, 18\frac{1}{2}, 17\frac{3}{4}, \ldots, -129\frac{1}{4}$ is:

- **(A)** $-118$
- **(B)** $-100$
- **(C)** $-115$ ✅
- **(D)** $-110$

**Answer:** C

**Solution:**

Given $20, 19\frac{1}{4}, 18\frac{1}{2}, 17\frac{3}{4}, \ldots, -129\frac{1}{4}$

$-\frac{517}{4} = 20 + (n - 1)\left(-\frac{3}{4}\right)$

$\Rightarrow -517 = 80 + (-3n + 3)$

$\Rightarrow -597 = -3n + 3$

$\Rightarrow -600 = -3n$

$\Rightarrow n = 200$

r<sup>th</sup> term from end is (n - r + 1)<sup>th</sup> term

$\therefore 200 - 20 + 1 = 181$<sup>st</sup> term

$a_{181} = 20 + (181 - 1)\left(-\frac{3}{4}\right)$

$a_{181} = 20 - 135$

$a_{181} = -115$


---

## Q71 · Application of Derivatives · OK · PDF page 22

Let $g(x) = 3f\left(\frac{x}{3}\right) + f(3 - x)$ and $f''(x) \gt 0$ for all $x \in (0, 3)$. If g is decreasing in $(0, \alpha)$ and increasing in $(\alpha, 3)$, then $8\alpha$ is:

- **(A)** 24
- **(B)** 18 ✅
- **(C)** 20
- **(D)** 0

**Answer:** B

**Solution:**

$g(x) = 3f\left(\frac{x}{3}\right) + f(3 - x)$

$g'(x) = f'\left(\frac{x}{3}\right) + f'(3 - x)(-1)$

Putting $g'(x) = 0$

$f'\left(\frac{x}{3}\right) = f'(3 - x)$

$\left(\frac{x}{3}\right) = 3 - x$

$\Rightarrow x = 9 - 3x$

$\Rightarrow 4x = 9$

$\Rightarrow x = \frac{9}{4}$

As g is decreasing in $(0, \alpha)$: $f'\left(\frac{x}{3}\right) \lt f'(3 - x)$ in $(0, \alpha)$

g is increasing in $(\alpha, 3)$: $f'\left(\frac{x}{3}\right) \gt f'(3 - x)$ in $(\alpha, 3)$

$\Rightarrow \alpha = \frac{9}{4}$

$8\alpha = 8 \times \frac{9}{4} = 18$


---

## Q72 · Vector Algebra · OK · PDF page 23

The position vectors of the vertices A, B and C of a triangle are $2\hat{i} - 3\hat{j} + 3\hat{k}$, $2\hat{i} + 2\hat{j} + 3\hat{k}$ and $-\hat{i} + \hat{j} + 3\hat{k}$, respectively. Let $\ell$ denotes the length of the angle bisector AD of $\angle BAC$ where D is on the line segment BC, then $2\ell^2$ equals:

- **(A)** 42
- **(B)** 50
- **(C)** 45 ✅
- **(D)** 49

**Answer:** C

**Solution:**

Position vectors are

$A(2, -3, 3), B(2, 2, 3), C(-1, 1, 3)$

$\overrightarrow{AB} = \vec{B} - \vec{A} = (2\hat{i} + 2\hat{j} + 3\hat{k}) - (2\hat{i} - 3\hat{j} + 3\hat{k}) = 5\hat{j}$

$\overrightarrow{AC} = \vec{C} - \vec{A} = (-\hat{i} + \hat{j} + 3\hat{k}) - (2\hat{i} - 3\hat{j} + 3\hat{k}) = -3\hat{i} + 4\hat{j}$

$|\overrightarrow{AB}| = 5$

$|\overrightarrow{AC}| = 5$

Bisector of angle A meets $\overrightarrow{BC}$ at D, so $\overrightarrow{AD}$ divides $\overrightarrow{BC}$ in the ratio $|\overrightarrow{AB}| : |\overrightarrow{AC}|$

Position vector of D

$= \frac{|\overrightarrow{AC}|(2\hat{i} + 2\hat{j} + 3\hat{k}) + |\overrightarrow{AB}|(-\hat{i} + \hat{j} + 3\hat{k})}{|\overrightarrow{AB}| + |\overrightarrow{AC}|}$

$= \frac{5(2\hat{i} + 2\hat{j} + 3\hat{k}) + 5(-\hat{i} + \hat{j} + 3\hat{k})}{5 + 5}$

$= \frac{10\hat{i} + 10\hat{j} + 15\hat{k} - 5\hat{i} + 5\hat{j} + 15\hat{k}}{10}$

$= \frac{5\hat{i} + 15\hat{j} + 30\hat{k}}{10}$

So,

$\overrightarrow{AD} = \overrightarrow{OD} - \overrightarrow{OA} = \frac{5\hat{i} + 15\hat{j} + 30\hat{k}}{10} - (2\hat{i} - 3\hat{j} + 3\hat{k})$

$= \frac{5\hat{i} + 15\hat{j} + 30\hat{k} - 20\hat{i} + 30\hat{j} - 30\hat{k}}{10}$

$= \frac{-15\hat{i} + 45\hat{j}}{10}$

$2\ell^2 = \frac{4500}{100}$

$2\ell^2 = 45$


---

## Q73 · Limits and Derivatives · OK · PDF page 24

If $\displaystyle\lim_{x \to 0} \frac{3 + \alpha\sin x + \beta\cos x + \log_e(1 - x)}{3\tan^2 x} = \frac{1}{3}$, then $2\alpha - \beta$ is equal to:

- **(A)** 7
- **(B)** 2
- **(C)** 1
- **(D)** 5 ✅

**Answer:** D

**Solution:**

$\displaystyle\lim_{x \to 0} \frac{3 + \alpha\sin x + \beta\cos x + \log_e(1 - x)}{3\tan^2 x} = \frac{1}{3}$

As the limit is finite when $x \to 0$, denominator $3\tan^2 x \to 0$, so numerator has to be zero when $x \to 0$ to become $\frac{0}{0}$ form.

So, when $x \to 0$

$3 + \alpha\sin 0 + \beta\cos 0 + \log_e(1 - 0) = 0$

$3 + \beta = 0$

$\beta = -3$

As this is $\frac{0}{0}$ form, we apply L'Hospital rule here,

So, $\displaystyle\lim_{x \to 0} \frac{\alpha\cos x - \beta\sin x + \frac{1(-1)}{1 - x}}{6\tan x\sec^2 x} = \frac{1}{3}$

Again when $x \to 0$, denominator $6\tan x\sec^2 x \to 0$

So, numerator has to be zero

So, when $x \to 0$

$\alpha\cos 0 - \beta\sin 0 - \frac{1}{1 - 0} = 0$

$\Rightarrow \alpha - 1 = 0$

$\Rightarrow \alpha = 1$

Now,

$2\alpha - \beta = 2(1) - (-3) = 2 + 3 = 5$


---

## Q74 · Sets · OK · PDF page 25

Let A and B be two finite sets with m and n elements respectively. The total number of subsets of the set A is 56 more than the total number of subsets of B. Then the distance of the point P(m, n) from the point Q(-2, -3) is:

- **(A)** 6
- **(B)** 4
- **(C)** 10 ✅
- **(D)** 8

**Answer:** C

**Solution:**

As given, $2^m - 2^n = 56$

$\Rightarrow m = 6, n = 3$

P(6, 3) and Q(-2, -3)

Distance $PQ = \sqrt{(6 + 2)^2 + (3 + 3)^2} = 10$


---

## Q75 · Inverse Trigonometric Functions · OK · PDF page 25

Considering only the principal values of inverse trigonometric functions, the number of positive real values of x satisfying $\tan^{-1}(x) + \tan^{-1}(2x) = \frac{\pi}{4}$ is :

- **(A)** More than 2
- **(B)** 1 ✅
- **(C)** 0
- **(D)** 2

**Answer:** B

**Solution:**

$f(x) = \tan^{-1}x + \tan^{-1}2x$

$f'(x) = \frac{1}{1 + x^2} + \frac{2}{1 + 4x^2} \gt 0 \;\forall\; x \in \mathbb{R}$

$\displaystyle\lim_{x \to \infty} f(x) = \pi$

$\displaystyle\lim_{x \to -\infty} f(x) = -\pi$

Hence, f(x) is monotonically increasing function for all $x \in \mathbb{R}$ and range is $(-\pi, \pi)$.

Hence, $f(x) = \frac{\pi}{4}$ has exactly one solution for $x \gt 0$.


---

## Q76 · Vector Algebra · OK · PDF page 25

Let the position vectors of the vertices A, B and C of a triangle be $2\hat{i} + 2\hat{j} + \hat{k}$, $\hat{i} + 2\hat{j} + 2\hat{k}$ and $2\hat{i} + \hat{j} + 2\hat{k}$ respectively. Let $\ell_1$, $\ell_2$ and $\ell_3$ be the length of perpendicular drawn from the ortho center of the triangle on the sides AB, BC and CA respectively, then $\ell_1^2 + \ell_2^2 + \ell_3^2$ equals :

- **(A)** $\frac{1}{2}$ ✅
- **(B)** $\frac{1}{3}$
- **(C)** $\frac{1}{4}$
- **(D)** $\frac{1}{5}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-01-27-s2-mat-q76/1.png" alt="Triangle A(2, 2, 1), B(1, 2, 2), C(2, 1, 2) with orthocentre O on the median AM, AO : OM = 2 : 1">

$|AB| = \sqrt{1^2 + 0^2 + (-1)^2} = \sqrt{2} = BC = CA$

$\Rightarrow$ ABC is an equilateral triangle.

$\Rightarrow$ Orthocentre $\equiv$ centroid $\equiv$ circumcentre

Centroid $= \left(\frac{5}{3}, \frac{5}{3}, \frac{5}{3}\right) \equiv O$

And $M = \left(\frac{3}{2}, \frac{3}{2}, 2\right)$ (Mid-point of BC)

$|OM| = \sqrt{\left(\frac{5}{3} - \frac{3}{2}\right)^2 + \left(\frac{5}{3} - \frac{3}{2}\right)^2 + \left(\frac{5}{3} - 2\right)^2}$

$= \sqrt{\frac{1}{36} + \frac{1}{36} + \frac{1}{9}} = \sqrt{\frac{6}{36}} = \frac{1}{\sqrt{6}} = \ell$

$\ell_1 = \ell_2 = \ell_3 = \ell$

$\Rightarrow \ell_1^2 + \ell_2^2 + \ell_3^2 = 3\ell^2 = 3 \times \frac{1}{6} = \frac{1}{2}$


---

## Q77 · Differential Equations · OK · PDF page 26

If $y = y(x)$ is the solution curve of the differential equation $(x^2 - 4)dy - (y^2 - 3y)dx = 0$, $x \gt 2$, $y(4) = \frac{3}{2}$ and the slope of the curve is never zero, then the value of y(10) equals :

- **(A)** $\frac{3}{1 + (8)^{\frac{1}{4}}}$ ✅
- **(B)** $\frac{3}{1 + 2\sqrt{2}}$
- **(C)** $\frac{3}{1 - (8)^{\frac{1}{4}}}$
- **(D)** $\frac{3}{1 - 2\sqrt{2}}$

**Answer:** A

**Solution:**

$(x^2 - 4)dy - (y^2 - 3y)dx = 0$, $x \gt 2$, $y(4) = \frac{3}{2}$

$\frac{dy}{y^2 - 3y} = \frac{dx}{x^2 - 4}$

$\Rightarrow \frac{\ln|y - 3|}{3} - \frac{\ln|y|}{3} = \frac{\ln|x - 2|}{4} - \frac{\ln|x + 2|}{4} + C$

$\Rightarrow \frac{1}{3}\ln\left|\frac{y - 3}{y}\right| = \frac{1}{4}\ln\left|\frac{x - 2}{x + 2}\right| + \ln C, \; C \gt 0$

$\Rightarrow \left|\frac{y - 3}{y}\right|^{\frac{1}{3}}\left|\frac{x + 2}{x - 2}\right|^{\frac{1}{4}} = K$

$y(4) = \frac{3}{2} \Rightarrow \left|\frac{\frac{3}{2} - 3}{\frac{3}{2}}\right|^{\frac{1}{3}}\left|\frac{6}{2}\right|^{\frac{1}{4}} = K \Rightarrow K = 3^{\frac{1}{4}}$

$\Rightarrow \left|\frac{y - 3}{y}\right|^{\frac{1}{3}}\left|\frac{x + 2}{x - 2}\right|^{\frac{1}{4}} = 3^{\frac{1}{4}}$

At $x = 10$, $\left|\frac{y - 3}{y}\right|^{\frac{1}{3}}\left(\frac{12}{8}\right)^{\frac{1}{4}} = 3^{\frac{1}{4}}$

$\Rightarrow \left|\frac{y - 3}{y}\right|^{\frac{1}{3}} = 2^{\frac{1}{4}}$

$\Rightarrow \left|\frac{y - 3}{y}\right| = 2^{\frac{3}{4}} = 8^{\frac{1}{4}} \Rightarrow \frac{3 - y}{y} = 8^{\frac{1}{4}}$

$\Rightarrow y(10) = \frac{3}{1 + 8^{\frac{1}{4}}}$


---

## Q78 · Trigonometric Functions · OK · PDF page 27

If $2\tan^2\theta - 5\sec\theta = 1$ has exactly 7 solutions in the interval $\left[0, \frac{n\pi}{2}\right]$, for the least value of $n \in \mathbb{N}$, then $\displaystyle\sum_{k=1}^{n} \frac{k}{2^k}$ is equal to:

- **(A)** $1 - \frac{15}{2^{13}}$
- **(B)** $\frac{1}{2^{13}}(2^{14} - 15)$ ✅
- **(C)** $\frac{1}{2^{14}}(2^{15} - 15)$
- **(D)** $\frac{1}{2^{15}}(2^{14} - 14)$

**Answer:** B

**Solution:**

$2\tan^2\theta - 5\sec\theta - 1 = 0$

$\Rightarrow 2(\sec^2\theta - 1) - 5\sec\theta - 1 = 0$, $\sec\theta \in (-\infty, -1] \cup [1, \infty)$

$\Rightarrow 2\sec^2\theta - 5\sec\theta - 3 = 0$

$2\sec^2\theta - 6\sec\theta + \sec\theta - 3 = 0$

$2\sec\theta(\sec\theta - 3) + 1(\sec\theta - 3) = 0$

$\Rightarrow \sec\theta = \frac{-1}{2}$ or $\sec\theta = 3$

But $\sec\theta \in (-\infty, -1] \cup [1, \infty)$

$\Rightarrow \sec\theta = 3$

$\Rightarrow \cos\theta = \frac{1}{3}$

<img src="images/jeemain-2024-01-27-s2-mat-q78/1.png" alt="Graph of cos θ from 0 to 7π cut by the line cos θ = 1/3; the 7th intersection lies before 13π/2">

$\Rightarrow$ Least value of n = 13

$\Rightarrow \displaystyle\sum_{k=1}^{13} \frac{k}{2^k}$

$\Rightarrow$ A. G. P. $\Rightarrow S = \frac{1}{2} + \frac{2}{2^2} + \frac{3}{2^3} + \ldots + \frac{13}{2^{13}}$

$\Rightarrow \frac{S}{2} = \frac{1}{2^2} + \frac{2}{2^3} + \ldots + \frac{12}{2^{13}} + \frac{13}{2^{14}}$

$\Rightarrow S - \frac{S}{2} = \frac{1}{2} + \frac{1}{2^2} + \ldots + \frac{1}{2^{13}} - \frac{13}{2^{14}}$

$\Rightarrow \frac{S}{2} = \frac{\frac{1}{2}\left(1 - \left(\frac{1}{2}\right)^{13}\right)}{\left(1 - \frac{1}{2}\right)} - \frac{13}{2^{14}} = 1 - \frac{1}{2^{13}} - \frac{13}{2^{14}}$

$\Rightarrow S = 2 - \frac{1}{2^{12}} - \frac{13}{2^{13}} = \frac{2^{14} - 2 - 13}{2^{13}} = \frac{2^{14} - 15}{2^{13}}$


---

## Q79 · Permutations and Combinations · OK · PDF page 27

Let $\alpha = \frac{(4!)!}{(4!)^{3!}}$ and $\beta = \frac{(5!)!}{(5!)^{4!}}$. Then:

- **(A)** $\alpha \in \mathbb{N}$ and $\beta \in \mathbb{N}$ ✅
- **(B)** $\alpha \notin \mathbb{N}$ and $\beta \in \mathbb{N}$
- **(C)** $\alpha \in \mathbb{N}$ and $\beta \notin \mathbb{N}$
- **(D)** $\alpha \notin \mathbb{N}$ and $\beta \notin \mathbb{N}$

**Answer:** A

**Solution:**

$\alpha = \frac{(4!)!}{(4!)^{3!}}$ and $\beta = \frac{(5!)!}{(5!)^{4!}}$

$4! = 24$

$\Rightarrow$ Divide 24 different objects into 6 persons of 4 each

$\Rightarrow$ Number of ways of grouping $= \frac{24!}{4!\,4!\,4! \ldots 4!} = \frac{24!}{(4!)^6} = \frac{(4!)!}{(4!)^6}$

$\Rightarrow \alpha \in \mathbb{N}$

$5! = 120$

$\Rightarrow$ Divide 120 different objects into 24 persons of 5 each

$\Rightarrow$ Number of ways of grouping $= \frac{(5!)!}{(5!)^{24}} \Rightarrow \beta \in \mathbb{N}$

$\Rightarrow \alpha, \beta$ both are natural numbers as they represent number of ways to group objects.


---

## Q80 · Probability · OK · PDF page 28

An urn contains 6 white and 9 black balls. Two successive draws of 4 balls are made without replacement. The probability, that the first draw gives all white balls and the second draw gives all black balls, is:

- **(A)** $\frac{5}{256}$
- **(B)** $\frac{5}{715}$
- **(C)** $\frac{3}{715}$ ✅
- **(D)** $\frac{3}{256}$

**Answer:** C

**Solution:**

6 white, 9 black balls

First draw of 4 balls

$\Rightarrow$ Number of ways to get only white $= {}^{6}C_4$

Second draw of 4 balls

$\Rightarrow$ Number of ways to get only black $= {}^{9}C_4$

Total cases $\Rightarrow$ First 4 balls out of 15 and then 4 balls out of remaining 11 balls

$\Rightarrow {}^{15}C_4 \times {}^{11}C_4$

$\Rightarrow$ Probability $= \frac{{}^{6}C_4 \times {}^{9}C_4}{{}^{11}C_4 \cdot {}^{15}C_4} = \frac{3}{715}$


---

## Q81 · Application of Integrals · OK · PDF page 28

If the area of the region $\left\lbrace (x, y) : 0 \le y \le \min\left\lbrace 2x, 6x - x^2 \right\rbrace \right\rbrace$ is A, then 12A is equal to


**Answer:** 304 (± 0)

**Solution:**

$\left\lbrace (x, y) : 0 \le y \le \min\left\lbrace 2x, 6x - x^2 \right\rbrace \right\rbrace$

<img src="images/jeemain-2024-01-27-s2-mat-q81/1.png" alt="Parabola y = 6x - x^2 and line y = 2x meeting at (0, 0) and (4, 8); region under the lower curve above the x-axis shaded">

Shaded region is required area.

Solving $y = 2x$ and $y = 6x - x^2$

We will get $(0, 0)$ or $(4, 8)$

$\therefore A = \frac{1}{2} \times 4 \times 8 + \displaystyle\int_4^6 (6x - x^2)\,dx$

$= 16 + \left(3x^2 - \frac{x^3}{3}\right)_4^6$

$= 16 + \frac{28}{3}$

$\therefore 12A = 304$


---

## Q82 · Integrals · OK · PDF page 29

Let $f(x) = \displaystyle\int_0^x g(t)\log_e\left(\frac{1 - t}{1 + t}\right)dt$, where g is a continuous odd function.

If $\displaystyle\int_{-\pi/2}^{\pi/2} \left(f(x) + \frac{x^2\cos x}{1 + e^x}\right)dx = \left(\frac{\pi}{\alpha}\right)^2 - \alpha$, then $\alpha$ is equal to \_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$f(x) = \displaystyle\int_0^x g(t)\log_e\left(\frac{1 - t}{1 + t}\right)dt$ is odd.

Now, $\displaystyle\int_{-\pi/2}^{\pi/2} \left(f(x) + \frac{x^2\cos x}{1 + e^x}\right)dx$

$= \displaystyle\int_0^{\pi/2} \frac{(x^2\cos x)(1 + e^x)}{(1 + e^x)}\,dx$

$= \displaystyle\int_0^{\pi/2} x^2\cos x\,dx = \left[x^2\sin x\right]_0^{\pi/2} - 2\int_0^{\pi/2} x\sin x\,dx$

$= \frac{\pi^2}{4} - 2 \times 1 = \frac{\pi^2}{4} - 2$

$\Rightarrow \alpha = 2$


---

## Q83 · Complex Numbers and Quadratic Equations · NEEDS_REVIEW · PDF page 29

Let the complex number $\alpha$ and $\frac{1}{\alpha}$ lie on the circles $|z - z_0|^2 = 4$ and $|z - z_0|^2 = 16$ respectively, where $z_0 = 1 + i$. Then, the value of $100|\alpha|^2$ is \_\_\_\_\_\_.


**Answer:** 20 (± 0)

> ⚠️ Key 20 (Career Point) comes from a conjugate slip: for z = 1/α the cross term is 2Re(α z0)/|α|², not 2Re(α z̄0)/|α|². With α = a + ib the two conditions are (a-1)²+(b-1)²=4 and a²+b²+(a-b)/7=1/14 (radius 2/7, centre distance ≈1.42 < 2-2/7), so the circles never meet and no α exists; question has no valid answer (source also notes this). Possible bonus.

**Solution:**

$|z - z_0|^2 = 4$ and $|z_0|^2 = 2$

$\Rightarrow (z - z_0)(\bar{z} - \bar{z}_0) = 4$

$\Rightarrow z\bar{z} - z\bar{z}_0 - z_0\bar{z} + z_0\bar{z}_0 = 4$

$\Rightarrow |z|^2 - z\bar{z}_0 - z_0\bar{z} + 2 = 4$

$\alpha$ lies on it

$\Rightarrow |\alpha|^2 - \alpha\bar{z}_0 - z_0\bar{\alpha} - 2 = 0$ .....(1)

Similarly

$|z|^2 - z\bar{z}_0 - z_0\bar{z} - 14 = 0$

$\left[\because \left(\frac{1}{\bar{\alpha}}\right) = \frac{\alpha}{|\alpha|^2}\right]$

$\frac{1}{\alpha}$ lies on it

$\Rightarrow \frac{1}{|\alpha|^2} - \frac{\alpha}{|\alpha|^2} \cdot \bar{z}_0 - z_0\frac{\bar{\alpha}}{|\alpha|^2} - 14 = 0$

$\Rightarrow 1 - \alpha\bar{z}_0 - z_0\bar{\alpha} - 14|\alpha|^2 = 0$ .....(2)

Using (1) and (2)

$\Rightarrow |\alpha|^2 - 2 = 1 - 14|\alpha|^2$

$\Rightarrow 15|\alpha|^2 = 3 \Rightarrow |\alpha|^2 = \frac{1}{5}$

$\Rightarrow 100|\alpha|^2 = 20$

* <strong>Note :</strong> There is no such complex number $\alpha$ satisfy both circles.


---

## Q84 · Straight Lines · OK · PDF page 30

If the sum of squares of all real values of $\alpha$, for which the lines $2x - y + 3 = 0$, $6x + 3y + 1 = 0$ and $\alpha x + 2y - 2 = 0$ do not form a triangle is p, then the greatest integer less than or equal to p is \_\_\_\_\_.


**Answer:** 32 (± 0)

**Solution:**

$2x - y + 3 = 0$ ....(1)

$6x + 3y + 1 = 0$ ....(2)

$\alpha x + 2y - 2 = 0$ ....(3)

Triangle will not form if either at least two lines are parallel or lines are concurrent.

<strong>Case I</strong>

if two lines are parallel

$\frac{2}{\alpha} = \frac{-1}{2} \Rightarrow \alpha = -4$

or

$\frac{6}{\alpha} = \frac{3}{2} \Rightarrow \alpha = 4$

<strong>Case II</strong>

If lines are concurrent


$$
\begin{vmatrix} 2 & -1 & 3 \\ 6 & 3 & 1 \\ \alpha & 2 & -2 \end{vmatrix} = 0
$$


$\Rightarrow 8 - 10\alpha = 0$

$\Rightarrow \alpha = \frac{4}{5}$

$\Rightarrow \alpha_1^2 + \alpha_2^2 + \alpha_3^2 = p = 16 + 16 + \frac{16}{25}$

Greatest integer less than or equal to p is 32


---

## Q85 · Binomial Theorem · OK · PDF page 31

The coefficient of $x^{2012}$ in the expansion of $(1 - x)^{2008}(1 + x + x^2)^{2007}$ is equal to \_\_\_\_\_.


**Answer:** 0 (± 0)

**Solution:**

coefficient of $x^{2012}$ in $(1 - x)^{2008}(1 + x + x^2)^{2007}$

$(1 - x)^{2008}(1 + x + x^2)^{2007}$

$= (1 - x)(1 - x^3)^{2007}$

$= (1 - x)\displaystyle\sum_{r=0}^{2007} {}^{2007}C_r(-x^3)^r$

$3r = 2012$ or $3r + 1 = 2012$

$r \notin W$ in both cases

$\therefore$ No term contains $x^{2012}$

$\Rightarrow$ Coefficient of $x^{2012} = 0$


---

## Q86 · Three Dimensional Geometry · OK · PDF page 31

The lines $\frac{x - 2}{2} = \frac{y}{-2} = \frac{z - 7}{16}$ and $\frac{x + 3}{4} = \frac{y + 2}{3} = \frac{z + 2}{1}$ intersect at the point P. If the distance of P from the line $\frac{x + 1}{2} = \frac{y - 1}{3} = \frac{z - 1}{1}$ is $\ell$, then $14\ell^2$ is equal to \_\_\_\_\_.


**Answer:** 108 (± 0)

**Solution:**

<img src="images/jeemain-2024-01-27-s2-mat-q86/1.png" alt="The two lines with parameters λ and t meeting at P(2λ + 2, -2λ, 16λ + 7) = (4t - 3, 3t - 2, t - 2)">

$\Rightarrow 2\lambda + 2 = 4t - 3, \; -2\lambda = 3t - 2, \; 16\lambda + 7 = t - 2$

$\Rightarrow \lambda = -\frac{1}{2}, t = 1$

$\Rightarrow P(1, 1, -1)$

<img src="images/jeemain-2024-01-27-s2-mat-q86/2.png" alt="Point P(1, 1, -1), foot M of the perpendicular on the line (x + 1)/2 = (y - 1)/3 = (z - 1)/1 through A(-1, 1, 1)">

$\overrightarrow{AP} = 2\hat{i} - 2\hat{k}$, $\vec{b} = 2\hat{i} + 3\hat{j} + \hat{k}$

$AP^2 = 4 + 4 = 8$

$AM = |\overrightarrow{AP} \cdot \hat{b}| = \frac{2}{\sqrt{14}} \Rightarrow AM^2 = \frac{4}{14} = \frac{2}{7}$

$\Rightarrow PM = \sqrt{8 - \frac{2}{7}} = \sqrt{\frac{54}{7}} = \ell$

$\Rightarrow \frac{54}{7} = \ell^2 \Rightarrow 14\ell^2 = 108$


---

## Q87 · Statistics · OK · PDF page 32

The mean and standard deviation of 15 observations were found to be 12 and 3 respectively. On rechecking it was found that an observation was read as 10 in place of 12. If $\mu$ and $\sigma^2$ denote the mean and variance of the correct observations respectively, then $15(\mu + \mu^2 + \sigma^2)$ is equal to \_\_\_\_\_\_.


**Answer:** 2521 (± 0)

**Solution:**

Let the incorrect mean be $\mu'$ and standard deviation be $\sigma'$

$\mu' = \frac{\sum x_i}{15} = 12 \Rightarrow \sum x_i = 180$

As per given information correct

$\sum x_i = 180 - 10 + 12$

$\mu = \frac{182}{15}$ (correct mean)

Also

$\sigma' = \sqrt{\frac{\sum x_i^2}{15} - 144} = 3 \Rightarrow \sum x_i^2 = 2295$

Correct

$\sum x_i^2 = 2295 - 100 + 144 = 2339$

$\sigma^2$ (correct variance) $= \frac{2339}{15} - \mu^2$

Required value

$15\left(\mu + \mu^2 + \frac{2339}{15} - \mu^2\right)$

$15\left(\frac{182}{15} + \frac{2339}{15}\right) = 2521$


---

## Q88 · Matrices · OK · PDF page 32

Let A be a $2 \times 2$ real matrix and I be the identity matrix of order 2. If the roots of the equation $|A - xI| = 0$ be $-1$ and 3, then the sum of the diagonal elements of the matrix $A^2$ is \_\_\_\_\_\_.


**Answer:** 10 (± 0)

**Solution:**

Let $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$

$|A - xI| = 0 \Rightarrow \begin{vmatrix} a - x & b \\ c & d - x \end{vmatrix} = 0$

$(a - x)(d - x) - bc = 0$

$x^2 - (a + d)x + ad - bc = 0$

$\Rightarrow a + d = 2, \; ad - bc = -3$

$A^2 = \begin{bmatrix} a^2 + bc & ab + bd \\ ac + cd & bc + d^2 \end{bmatrix}$

$\Rightarrow$ Sum $= a^2 + d^2 + 2bc = (a + d)^2 - 2ad + 2bc = 4 - 2(-3) = 10$


---

## Q89 · Conic Sections · OK · PDF page 32

Consider a circle $(x - \alpha)^2 + (y - \beta)^2 = 50$, where $\alpha, \beta \gt 0$. If the circle touches the line $y + x = 0$ at the point P, whose distance from the origin is $4\sqrt{2}$, then $(\alpha + \beta)^2$ is equal to \_\_\_\_\_\_.


**Answer:** 100 (± 0)

**Solution:**

Let $P(\alpha + 5\sqrt{2}\cos\theta, \beta + 5\sqrt{2}\sin\theta)$

Equation of tangent to circle $(x - \alpha)^2 + (y - \beta)^2 = 50$ at point P is

$(x - \alpha)\cos\theta + (y - \beta)\sin\theta = 5\sqrt{2}$

$\Rightarrow x\cos\theta + y\sin\theta = \alpha\cos\theta + \beta\sin\theta + 5\sqrt{2}$

$x + y = 0$

$\Rightarrow \frac{\cos\theta}{1} = \frac{\sin\theta}{1} = \frac{\alpha\cos\theta + \beta\sin\theta + 5\sqrt{2}}{0}$

$\Rightarrow \tan\theta = 1, \; \alpha\cos\theta + \beta\sin\theta + 5\sqrt{2} = 0$

$\tan\theta = 1 \Rightarrow \sin\theta = \frac{1}{\sqrt{2}}, \cos\theta = \frac{1}{\sqrt{2}}$

or $\sin\theta = \cos\theta = -\frac{1}{\sqrt{2}}$

$\Rightarrow (\alpha + \beta) = \pm 10$

$\Rightarrow (\alpha + \beta)^2 = 100$


---

## Q90 · Differential Equations · OK · PDF page 33

If the solution curve, of the differential equation $\frac{dy}{dx} = \frac{x + y - 2}{x - y}$ passing through the point (2, 1) is $\tan^{-1}\left(\frac{y - 1}{x - 1}\right) - \frac{1}{\beta}\log_e\left(\alpha + \left(\frac{y - 1}{x - 1}\right)^2\right) = \log_e|x - 1|$, then $5\beta + \alpha$ is equal to \_\_\_\_\_\_.


**Answer:** 11 (± 0)

**Solution:**

$\frac{dy}{dx} = \frac{x + y - 2}{x - y}$

$x + y - 2 = 0$ and $x - y = 0$ intersect at (1, 1)

$x = X + 1, \; y = Y + 1$

$\Rightarrow \frac{dY}{dX} = \frac{X + Y}{X - Y}$

Put $Y = tX \rightarrow \frac{dY}{dX} = t + X\frac{dt}{dX}$

$\Rightarrow t + X\frac{dt}{dX} = \frac{1 + t}{1 - t}$

$X\frac{dt}{dX} = \frac{1 + t^2}{1 - t}$

$\Rightarrow \frac{dX}{X} = \frac{1 - t}{1 + t^2}\,dt$

$\ln|X| = \tan^{-1}t - \frac{1}{2}\ln|1 + t^2|$

$\ln|x - 1| = \tan^{-1}\left(\frac{y - 1}{x - 1}\right) - \frac{1}{2}\ln\left|1 + \left(\frac{y - 1}{x - 1}\right)^2\right| + C$

Passes through (2, 1) $\Rightarrow C = 0$

$\Rightarrow \tan^{-1}\left(\frac{y - 1}{x - 1}\right) - \frac{1}{2}\ln\left(1 + \left(\frac{y - 1}{x - 1}\right)^2\right) = \ln|x - 1|$

$\Rightarrow 5\beta + \alpha = 11$
