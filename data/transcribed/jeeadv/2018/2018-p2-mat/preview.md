# JEE Advanced 2018 Paper 2 · Maths

18 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2018/paper2/resonance_Maths-E-v2.pdf`


---

## Q1 · Inverse Trigonometric Functions · OK · PDF page 3

For any positive integer n, define $f_n : (0, \infty) \to \mathbb{R}$ as


$$
f_n(x) = \sum_{j=1}^{n} \tan^{-1}\left(\frac{1}{1 + (x + j)(x + j - 1)}\right) \text{ for all } x \in (0, \infty).
$$


(Here, the inverse trigonometric function $\tan^{-1} x$ assumes values in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$.)

Then, which of the following statement(s) is (are) TRUE ?

- **(A)** $\sum_{j=1}^{5} \tan^2(f_j(0)) = 55$
- **(B)** $\sum_{j=1}^{10} (1 + f_j'(0)) \sec^2(f_j(0)) = 10$
- **(C)** For any fixed positive integer n, $\lim_{x \to \infty} \tan(f_n(x)) = \frac{1}{n}$
- **(D)** For any fixed positive integer n, $\lim_{x \to \infty} \sec^2(f_n(x)) = 1$ ✅

**Answer:** D

**Solution:**

$f_n(x) = \sum_{j=1}^{n} \tan^{-1}\left(\frac{1}{1 + (x + j)(x + j - 1)}\right) = \tan^{-1}(x + n) - \tan^{-1}(x)$

$\Rightarrow f_n'(x) = \frac{1}{1 + (x + n)^2} - \frac{1}{1 + x^2}$

$f_n(0) = \tan^{-1}(n) \Rightarrow \tan^2(\tan^{-1} n) = n^2$

(A) $\sum_{j=1}^{5} \tan^2(f_j(0)) = \sum_{j=1}^{5} j^2 = \frac{5 \cdot 6 \cdot 11}{6} = 55$ (since 0 is not in the domain, A and B are wrong)

(B) $f_n'(0) = \frac{1}{1 + n^2} - 1 \Rightarrow 1 + f_n'(0) = \frac{1}{1 + n^2}$

$\sec^2(f_n(0)) = \sec^2(\tan^{-1} n) = 1 + n^2$

Hence $(1 + f_n'(0)) \sec^2(f_n(0)) = \left(\frac{1}{1 + n^2}\right)(1 + n^2) = 1$

so $\sum_{i=1}^{10} (1 + f_i'(0)) \sec^2(f_i(0)) = \sum_{i=1}^{10} 1 = 10$

$\lim_{x \to \infty} f_n(x) = \lim_{x \to \infty} \tan^{-1}\left(\frac{n}{1 + x(n + x)}\right) = 0$

$\lim_{x \to \infty} \tan(f_n(x)) = 0$ and $\lim_{x \to \infty} \sec^2(f_n(x)) = 1$


---

## Q2 · Conic Sections · OK · PDF page 4

Let T be the line passing through the points P(&minus;2, 7) and Q(2, &minus;5). Let $F_1$ be the set of all pairs of circles $(S_1, S_2)$ such that T is tangent to $S_1$ at P and tangent to $S_2$ at Q, and also such that $S_1$ and $S_2$ touch each other at a point, say, M. Let $E_1$ be the set representing the locus of M as the pair $(S_1, S_2)$ varies in $F_1$. Let the set of all straight line segments joining a pair of distinct points of $E_1$ and passing through the point R(1, 1) be $F_2$. Let $E_2$ be the set of the mid-points of the line segments in the set $F_2$. Then, which of the following statement(s) is (are) TRUE

- **(A)** The point (&minus;2, 7) lies in $E_1$
- **(B)** The point $\left(\frac{4}{5}, \frac{7}{5}\right)$ does <b>NOT</b> lie in $E_2$ ✅
- **(C)** The point $\left(\frac{1}{2}, 1\right)$ lies in $E_2$
- **(D)** The point $\left(0, \frac{3}{2}\right)$ does <b>NOT</b> lie in $E_1$ ✅

**Answer:** B, D

**Solution:**

<img src="images/jeeadv-2018-p2-mat-q2/1.png" alt="two circles S1 and S2 touching at M, with the common tangent line through P(-2,7) on S1 and Q(2,-5) on S2, centres C1 and C2, and the equal angles phi and theta marked at the radii">

Let $C_1$ and $C_2$ be the centres of circle $S_1$ and $S_2$ respectively

Let $\angle C_2QM = \angle C_2MQ = \theta \Rightarrow \angle QC_2M = \pi - 2\theta$

Let $\angle C_1PM = \angle C_1MP = \phi \Rightarrow \angle PC_1M = \pi - 2\phi$

Now $\angle QC_2M + \angle PC_1M = \pi \Rightarrow \pi - 2\theta + \pi - 2\phi = \pi \Rightarrow \theta + \phi = \pi/2$

Now $\angle QMP = \pi - \angle QMC_2 - \angle PMC_1 = \pi - (\theta + \phi) = \pi - \pi/2 = \pi/2$

hence the locus equation of the variable point M is $(x + 2)(x - 2) + (y - 7)(y + 5) = 0$

but the locus of M does not contain the points P and Q, because P is included when the radius of $S_1$ is zero and circle $S_2$ becomes a straight line, which is impossible. Q is included when the radius of $S_2$ is zero and circle $S_1$ becomes a straight line, which is also impossible.

so set $E_1$ does not contain the points P(&minus;2, 7) and Q(2, &minus;5)

Locus of mid-points of chords passing through (1, 1) is $h + k - (1 + k) = h^2 + k^2 - 2k$

$\Rightarrow h^2 + k^2 - 2k - h + 1 = 0 \Rightarrow x^2 + y^2 - x - 2y + 1 = 0$

Now the equation of the line passing through P(&minus;2, 7) and R(1, 1) is $\frac{y - 1}{x - 1} = \frac{6}{-3} \Rightarrow y + 2x - 3 = 0$

Let the centre of $x^2 + y^2 - 2y - 39 = 0$ be $C_3(0, 1) \Rightarrow$ the centre of the locus of M is $C_3(0, 1)$

Now the foot of $C_3(0, 1)$ on the line $y + 2x - 3 = 0$ is $\left(\frac{4}{5}, \frac{7}{5}\right)$, which is the mid-point of chord PR of the circle $x^2 + y^2 - 2y - 39 = 0$

But if P is not a part of the locus of M then PQ is not a chord of the locus of M.

So the point $\left(\frac{4}{5}, \frac{7}{5}\right)$ does not lie in set $E_2$


---

## Q3 · Determinants · OK · PDF page 6

Let S be the set of all column matrices $\begin{bmatrix} b_1 \\ b_2 \\ b_3 \end{bmatrix}$ such that $b_1, b_2, b_3 \in \mathbb{R}$ and the system of equations (in real variables)


$$
\begin{aligned} -x + 2y + 5z &= b_1 \\ 2x - 4y + 3z &= b_2 \\ x - 2y + 2z &= b_3 \end{aligned}
$$


has at least one solution. Then, which of the following system(s) (in real variables) has (have) at least one solution for each $\begin{bmatrix} b_1 \\ b_2 \\ b_3 \end{bmatrix} \in S$ ?

- **(A)** $x + 2y + 3z = b_1,\ 4y + 5z = b_2$ and $x + 2y + 6z = b_3$ ✅
- **(B)** $x + y + 3z = b_1,\ 5x + 2y + 6z = b_2$ and $-2x - y - 3z = b_3$
- **(C)** $-x + 2y - 5z = b_1,\ 2x - 4y + 10z = b_2$ and $x - 2y + 5z = b_3$
- **(D)** $x + 2y + 5z = b_1,\ 2x + 3z = b_2$ and $x + 4y - 5z = b_3$ ✅

**Answer:** A, D

> ⚠️ The determinants in Resonance's working for option (B) do not match the coefficients printed in the option; typed as printed. The conclusion (B is wrong) agrees with the answer.

**Solution:**

$\Delta = 0$, so for at least one solution $\Delta_1 = \Delta_2 = \Delta_3 = 0 \Rightarrow b_1 + 7b_2 = 13b_3$ ..........(1)

option (A): $\Delta \neq 0 \Rightarrow$ unique solution $\Rightarrow$ option (A) is correct

option (D): $\Delta \neq 0 \Rightarrow$ unique solution $\Rightarrow$ option (D) is correct

option (C): $\Delta = 0 \Rightarrow$ the equations are $x - 2y + 5z = -b_1$, $x - 2y + 5z = \frac{b_2}{2}$, $x - 2y + 5z = b_3$

These planes are parallel so they must be coincident $\Rightarrow -b_1 = \frac{b_2}{2} = b_3$

All $b_1, b_2, b_3$ obtained from equation (1) may not satisfy this relation, so option (C) is wrong.

option (B): $\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 5 & 2 & 2 \\ 2 & 1 & 1 \end{vmatrix} = 0$. Also $\Delta_1 = 0$

For infinite solutions, $\Delta_2$ and $\Delta_3$ must be 0

$\Rightarrow \begin{vmatrix} 1 & b_1 & 1 \\ 5 & b_2 & 2 \\ 2 & b_3 & 1 \end{vmatrix} = 0$

$\Rightarrow -b_1 - b_2 + 3b_3 = 0$, which does not satisfy (1) for all $b_1, b_2, b_3$, so option (B) is wrong


---

## Q4 · Conic Sections · OK · PDF page 7

Consider two straight lines, each of which is tangent to both the circle $x^2 + y^2 = \frac{1}{2}$ and the parabola $y^2 = 4x$. Let these lines intersect at the point Q. Consider the ellipse whose center is at the origin O(0, 0) and whose semi-major axis is OQ. If the length of the minor axis of this ellipse is $\sqrt{2}$, then which of the following statement(s) is (are) TRUE ?

- **(A)** For the ellipse, the eccentricity is $\frac{1}{\sqrt{2}}$ and the length of the latus rectum is 1 ✅
- **(B)** For the ellipse, the eccentricity is $\frac{1}{2}$ and the length of the latus rectum is $\frac{1}{2}$
- **(C)** The area of the region bounded by the ellipse between the lines $x = \frac{1}{\sqrt{2}}$ and $x = 1$ is $\frac{1}{4\sqrt{2}}(\pi - 2)$ ✅
- **(D)** The area of the region bounded by the ellipse between the lines $x = \frac{1}{\sqrt{2}}$ and $x = 1$ is $\frac{1}{16}(\pi - 2)$

**Answer:** A, C

**Solution:**

<img src="images/jeeadv-2018-p2-mat-q4/1.png" alt="the circle x^2+y^2=1/2 and the parabola y^2=4x with their two common tangents meeting at Q(-1,0)">

Let the equation of a common tangent be $y = mx + \frac{1}{m}$

$\therefore \left|\frac{0 + 0 + \frac{1}{m}}{\sqrt{1 + m^2}}\right| = \frac{1}{\sqrt{2}}$

$\Rightarrow m^4 + m^2 - 2 = 0 \Rightarrow m = \pm 1$

The equations of the common tangents are $y = x + 1$ and $y = -x - 1$

point Q is $(-1, 0)$

$\therefore$ the equation of the ellipse is $\frac{x^2}{1} + \frac{y^2}{1/2} = 1$

(A) $e = \sqrt{1 - \frac{1}{2}} = \frac{1}{\sqrt{2}}$ and $LR = \frac{2b^2}{a} = 1$

(C)

<img src="images/jeeadv-2018-p2-mat-q4/2.png" alt="the ellipse x^2 + 2y^2 = 1 with vertices (-1,0) and (1,0), and the part to the right of the line x = 1/sqrt(2) shaded">

Area $= 2 \int_{1/\sqrt{2}}^{1} \frac{1}{\sqrt{2}} \sqrt{1 - x^2}\, dx$

$= \sqrt{2}\left[\frac{x}{2}\sqrt{1 - x^2} + \frac{1}{2}\sin^{-1} x\right]_{1/\sqrt{2}}^{1}$

$= \sqrt{2}\left[\frac{\pi}{4} - \left(\frac{1}{4} + \frac{\pi}{8}\right)\right] = \sqrt{2}\left(\frac{\pi}{8} - \frac{1}{4}\right) = \frac{\pi - 2}{4\sqrt{2}}$


---

## Q5 · Complex Numbers and Quadratic Equations · OK · PDF page 9

Let s, t, r be non-zero complex numbers and L be the set of solutions $z = x + iy$ ($x, y \in \mathbb{R}$, $i = \sqrt{-1}$) of the equation $sz + t\bar{z} + r = 0$, where $\bar{z} = x - iy$. Then, which of the following statement(s) is (are) TRUE ?

- **(A)** If L has exactly one element, then $|s| \neq |t|$ ✅
- **(B)** If $|s| = |t|$, then L has infinitely many elements
- **(C)** The number of elements in $L \cap \{z : |z - 1 + i| = 5\}$ is at most 2 ✅
- **(D)** If L has more than one element, then L has infinitely many elements ✅

**Answer:** A, C, D

**Solution:**

$sz + t\bar{z} + r = 0,\ \bar{z} = x - iy$

$\bar{s}\bar{z} + \bar{t}z + \bar{r} = 0$

(1) + (2)

$(t + \bar{s})\bar{z} + (s + \bar{t})z + (r + \bar{r}) = 0$

$(t - \bar{s})\bar{z} + (s - \bar{t})z + (r - \bar{r}) = 0$

For unique solution $\frac{t + \bar{s}}{t - \bar{s}} \neq \frac{s + \bar{t}}{s - \bar{t}}$

On solving the above equation we get $|t| \neq |s|$

$\therefore$ option (A) is correct

Lines overlap if $\frac{t + \bar{s}}{t - \bar{s}} = \frac{\bar{t} + s}{s - \bar{t}} = \frac{r + \bar{r}}{r - \bar{r}}$

$|t| = |s|$: $t\bar{r} - \bar{t}\bar{r} + sr - s\bar{r} = sr + s\bar{r} - \bar{t}r - t\bar{r}$

$2t\bar{r} = 2s\bar{r}$

$\bar{t}r = s\bar{r}$

$\therefore |\bar{t}||r| = |s||r|$

$\therefore |t| = |s|$

$\therefore$ if $|t| = |s|$, the lines will be parallel for sure but they may not be coincident

For option (C): if an element of set L represents a line, then this line and the given circle can have a maximum of two common points, so option (C) is correct


---

## Q6 · Application of Derivatives · OK · PDF page 9

Let $f : (0, \pi) \to \mathbb{R}$ be a twice differentiable function such that $\lim_{t \to x} \frac{f(x)\sin t - f(t)\sin x}{t - x} = \sin^2 x$ for all $x \in (0, \pi)$. If $f\left(\frac{\pi}{6}\right) = -\frac{\pi}{12}$, then which of the following statement(s) is (are) TRUE ?

- **(A)** $f\left(\frac{\pi}{4}\right) = \frac{\pi}{4\sqrt{2}}$
- **(B)** $f(x) \lt \frac{x^4}{6} - x^2$ for all $x \in (0, \pi)$ ✅
- **(C)** There exists $\alpha \in (0, \pi)$ such that $f'(\alpha) = 0$ ✅
- **(D)** $f''\left(\frac{\pi}{2}\right) + f\left(\frac{\pi}{2}\right) = 0$ ✅

**Answer:** B, C, D

> ⚠️ Resonance's working lists the parts in a different order from the options (its (A) is option D, its (B) is option A, its (D) is option B); relabelled here to match the options.

**Solution:**

$\lim_{t \to x} \frac{f(x)\sin t - f(t)\sin x}{t - x} = \sin^2 x$

$\frac{f(x)\cos x - f'(x)\sin x}{\sin^2 x} = 1$

$-d\left(\frac{f(x)}{\sin x}\right) = 1$

$\frac{f(x)}{\sin x} = -x + c$, $\because f\left(\frac{\pi}{6}\right) = -\frac{\pi}{12} \Rightarrow c = 0 \Rightarrow f(x) = -x\sin x$

(A) $f\left(\frac{\pi}{4}\right) = \left(-\frac{\pi}{4\sqrt{2}}\right)$

(B) Let $g(x) = -x\sin x + x^2 - \frac{x^4}{6}$

$g'(x) = f'(x) + 2x - \frac{2x^3}{3}$

$g''(x) = f''(x) + 2 - 2x^2$

$g'''(x) = 3\sin x + x\cos x - 4x = 3(\sin x - x) + x(\cos x - 1)$

$\Rightarrow g'''(x) \lt 0 \Rightarrow g''(x)$ is decreasing

for $x \gt 0$: $g''(x) \lt g''(0) \Rightarrow g''(x) \lt 0$

hence $g'(x)$ is decreasing

for $x \gt 0$: $g'(x) \lt g'(0) \Rightarrow g'(x) \lt 0$

hence $g(x) \lt 0$

for $x \gt 0$: $g(x) \lt g(0) \Rightarrow g(x) \lt 0$

Hence $f(x) \lt \frac{x^4}{6} - x^2\ \forall\ x \in (0, \pi)$

(C) $f(x)$ is continuous and differentiable and $f(0) = f(\pi) = 0$. Using Rolle's theorem, $f'(c) = 0$ for some $c \in (0, \pi)$

(D) $f(x) + f''(x) = -2\cos x$

$f\left(\frac{\pi}{2}\right) + f''\left(\frac{\pi}{2}\right) = 0$


---

## Q7 · Integrals · OK · PDF page 11

The value of the integral $\int_{0}^{\frac{1}{2}} \frac{1 + \sqrt{3}}{\left((x + 1)^2 (1 - x)^6\right)^{\frac{1}{4}}}\, dx$ is \_\_\_\_\_ .


**Answer:** 2 (± 0)

**Solution:**

$\int_{0}^{1/2} \frac{(1 + \sqrt{3})\, dx}{\left[(1 + x)^2 (1 - x)^6\right]^{1/4}}$

$= \int_{0}^{1/2} \frac{(1 + \sqrt{3})\, dx}{(1 + x)^2 \left[\frac{(1 - x)^6}{(1 + x)^6}\right]^{1/4}}$

put $\frac{1 - x}{1 + x} = t \Rightarrow \frac{-2\, dx}{(1 + x)^2} = dt$

$I = \int_{1}^{1/3} \frac{(1 + \sqrt{3})\, dt}{-2t^{6/4}} = \frac{-(1 + \sqrt{3})}{2} \times \left|\frac{-2}{\sqrt{t}}\right|_{1}^{1/3} = (1 + \sqrt{3})(\sqrt{3} - 1) = 2$


---

## Q8 · Determinants · OK · PDF page 11

Let P be a matrix of order $3 \times 3$ such that all the entries in P are from the set $\{-1, 0, 1\}$. Then, the maximum possible value of the determinant of P is \_\_\_\_\_ .


**Answer:** 4 (± 0)

**Solution:**

$\det(P) = \begin{vmatrix} a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \\ c_1 & c_2 & c_3 \end{vmatrix} = a_1(b_2c_3 - b_3c_2) - a_2(b_1c_3 - b_3c_1) + a_3(b_1c_2 - b_2c_1) \le 6$

value can be 6 only if $a_1 = 1, a_2 = -1, a_3 = 1, b_2c_3 = b_1c_3 = b_1c_2 = 1, b_3c_2 = b_3c_1 = b_2c_1 = -1$

$\Rightarrow (b_2c_3)(b_3c_1)(b_1c_2) = -1$ and $(b_1c_3)(b_3c_2)(b_2c_1) = 1$

i.e. $b_1b_2b_3c_1c_2c_3 = 1$ and $-1$

hence not possible

Similar contradiction occurs when $a_1 = 1, a_2 = 1, a_3 = 1, b_2c_2 = b_3c_1 = b_1c_2 = 1, b_3c_2 = b_1c_3 = b_1c_2 = -1$

Now for the value to be 5, one of the terms must be zero but that will make 2 terms zero, which means the answer cannot be 5

Now $\begin{vmatrix} 1 & 0 & 1 \\ -1 & 1 & 1 \\ -1 & -1 & 1 \end{vmatrix} = 4$. Hence max value = 4


---

## Q9 · Permutations and Combinations · OK · PDF page 12

Let X be a set with exactly 5 elements and Y be a set with exactly 7 elements. If $\alpha$ is the number of one-one functions from X to Y and $\beta$ is the number of onto functions from Y to X, then the value of $\frac{1}{5!}(\beta - \alpha)$ is \_\_\_\_\_\_\_ .


**Answer:** 119 (± 0)

**Solution:**

$n(X) = 5,\ n(Y) = 7$

$\alpha \to$ number of one-one functions $= {}^7C_5 \times 5! = 21 \times 120 = 2520$

$\beta \to$ number of onto functions from Y to X

the images of the 7 elements fall in groups of sizes 1, 1, 1, 1, 3 or 1, 1, 1, 2, 2:

$\frac{7!}{3!\,4!} \times 5! + \frac{7!}{(2!)^3\, 3!} \times 5! = ({}^7C_3 + 3 \cdot {}^7C_3)\, 5! = 4 \times {}^7C_3 \times 5!$

$\frac{\beta - \alpha}{5!} = 4 \times {}^7C_3 - {}^7C_5 = 4 \times 35 - 21 = 119$


---

## Q10 · Differential Equations · OK · PDF page 12

Let $f : \mathbb{R} \to \mathbb{R}$ be a differentiable function with $f(0) = 0$. If $y = f(x)$ satisfies the differential equation


$$
\frac{dy}{dx} = (2 + 5y)(5y - 2),
$$


then the value of $\lim_{x \to -\infty} f(x)$ is \_\_\_\_\_\_\_ .


**Answer:** 0.4 (± 0.01)

**Solution:**

$\frac{dy}{dx} = (5y + 2)(5y - 2)$

$\frac{1}{25}\int \frac{dy}{\left(y + \frac{2}{5}\right)\left(y - \frac{2}{5}\right)} = \int dx$

$\frac{1}{25} \cdot \frac{5}{4} \ln\left|\frac{y - \frac{2}{5}}{y + \frac{2}{5}}\right| = x + c$

$\frac{1}{20} \ln\left|\frac{5y - 2}{5y + 2}\right| = x + c$

at $x = 0, y = 0 \Rightarrow c = 0$

Hence $\frac{2 - 5y}{2 + 5y} = e^{20x}$

$\frac{2 - 5y}{2 + 5y} = e^{20x}$, $\lim_{x \to -\infty} e^{20x} = 0 \Rightarrow \lim_{x \to -\infty} y = \frac{2}{5} = 0.4$


---

## Q11 · Differential Equations · OK · PDF page 13

Let $f : \mathbb{R} \to \mathbb{R}$ be a differentiable function with $f(0) = 1$ and satisfying the equation


$$
f(x + y) = f(x) f'(y) + f'(x) f(y) \text{ for all } x, y \in \mathbb{R}.
$$


Then, the value of $\log_e(f(4))$ is \_\_\_\_\_\_\_ .


**Answer:** 2 (± 0)

**Solution:**

$f(x + y) = f(x) \cdot f'(y) + f'(x) \cdot f(y)$

substituting $x = y = 0$, we get

$f(0) = 2f'(0) \Rightarrow f'(0) = \frac{1}{2}$

Now substituting $y = 0$: $f(x) = f(x) \cdot f'(0) + f'(x) \cdot f(0)$

$\Rightarrow f'(x) = \frac{f(x)}{2}$

$\Rightarrow f(x) = \lambda e^{x/2} \Rightarrow f(x) = e^{x/2}$ (as $f(0) = 1$)

Now $\ln(f(x)) = \frac{x}{2} \Rightarrow \ln(f(4)) = 2$


---

## Q12 · Three Dimensional Geometry · OK · PDF page 13

Let P be a point in the first octant, whose image Q in the plane $x + y = 3$ (that is, the line segment PQ is perpendicular to the plane $x + y = 3$ and the mid-point of PQ lies in the plane $x + y = 3$) lies on the z-axis. Let the distance of P from the x-axis be 5. If R is the image of P in the xy-plane, then the length of PR is \_\_\_\_\_\_\_ .


**Answer:** 8 (± 0)

**Solution:**

$P(\alpha, \beta, \gamma)$

$R(\alpha, \beta, -\gamma)$

Q: $\frac{x - \alpha}{1} = \frac{y - \beta}{1} = \frac{z - \gamma}{0} = \frac{-2(\alpha + \beta - 3)}{2}$

$x = 3 - \beta,\ y = 3 - \alpha,\ z = \gamma$

$Q(3 - \beta, 3 - \alpha, \gamma)$ lies on the z-axis

$\therefore \beta = 3,\ \alpha = 3$

$P(3, 3, \gamma)$, distance from the x-axis is 5

$9 + \gamma^2 = 25$

$\gamma^2 = 16 \Rightarrow \gamma = 4$

$P(3, 3, 4)$ $\therefore$ $PR = 8$

$R(3, 3, -4)$


---

## Q13 · Vector Algebra · OK · PDF page 13

Consider the cube in the first octant with sides OP, OQ and OR of length 1, along the x-axis, y-axis and z-axis, respectively, where O(0, 0, 0) is the origin. Let $S\left(\frac{1}{2}, \frac{1}{2}, \frac{1}{2}\right)$ be the centre of the cube and T be the vertex of the cube opposite to the origin O such that S lies on the diagonal OT. If $\vec{p} = \overrightarrow{SP}$, $\vec{q} = \overrightarrow{SQ}$, $\vec{r} = \overrightarrow{SR}$ and $\vec{t} = \overrightarrow{ST}$, then the value of $|(\vec{p} \times \vec{q}) \times (\vec{r} \times \vec{t})|$ is \_\_\_\_\_\_\_ .


**Answer:** 0.5 (± 0.01)

**Solution:**

<img src="images/jeeadv-2018-p2-mat-q13/1.png" alt="the unit cube with O(0,0,0), P(1,0,0), Q(0,1,0), R(0,0,1) and T(1,1,1) marked">

point $S\left(\frac{1}{2}, \frac{1}{2}, \frac{1}{2}\right)$

point $T(1, 1, 1)$

$\vec{p} = \overrightarrow{SP} = \frac{\hat{i} - \hat{j} - \hat{k}}{2}$

$\vec{q} = \overrightarrow{SQ} = \frac{-\hat{i} + \hat{j} - \hat{k}}{2}$

$\vec{r} = \overrightarrow{SR} = \frac{-\hat{i} - \hat{j} + \hat{k}}{2}$

$\vec{t} = \overrightarrow{ST} = \frac{\hat{i} + \hat{j} + \hat{k}}{2}$

Now $\vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -1 & -1 \\ -1 & 1 & -1 \end{vmatrix} \times \frac{1}{4} = \frac{1}{4}(2\hat{i} + 2\hat{j}) = \frac{\hat{i} + \hat{j}}{2}$

$\vec{r} \times \vec{t} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -1 & -1 & 1 \\ 1 & 1 & 1 \end{vmatrix} \times \frac{1}{4} = \frac{-2\hat{i} + 2\hat{j}}{4} = \frac{-\hat{i} + \hat{j}}{2}$

Now $(\vec{p} \times \vec{q}) \times (\vec{r} \times \vec{t}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 0 \\ -1 & 1 & 0 \end{vmatrix} \times \frac{1}{4} = \frac{\hat{k}}{2} \Rightarrow |(\vec{p} \times \vec{q}) \times (\vec{r} \times \vec{t})| = \frac{1}{2} = 0.5$


---

## Q14 · Binomial Theorem · OK · PDF page 14

Let $X = ({}^{10}C_1)^2 + 2({}^{10}C_2)^2 + 3({}^{10}C_3)^2 + \ldots + 10({}^{10}C_{10})^2$ where ${}^{10}C_r,\ r \in \{1, 2, \ldots, 10\}$ denote binomial coefficients. Then the value of $\frac{1}{1430} X$ is \_\_\_\_\_\_\_ .


**Answer:** 646 (± 0)

**Solution:**

$X = \sum_{r=1}^{10} r \cdot {}^{10}C_r \cdot {}^{10}C_r = 10 \cdot \sum_{r=1}^{10} {}^9C_{r-1} \cdot {}^{10}C_{10-r} = 10 \cdot {}^{19}C_9$

Now $\frac{X}{1430} = \frac{10 \cdot {}^{19}C_9}{1430} = \frac{{}^{19}C_9}{143} = \frac{{}^{19}C_9}{11 \times 13} = \frac{19 \cdot 17 \cdot 16}{8} = 19 \times 34 = 646$


---

## Q15 · Relations and Functions · OK · PDF page 15

Let $E_1 = \{x \in \mathbb{R} : x \neq 1 \text{ and } \frac{x}{x - 1} \gt 0\}$ and $E_2 = \{x \in E_1 : \sin^{-1}\left(\log_e\left(\frac{x}{x - 1}\right)\right) \text{ is a real number}\}.$

(Here, the inverse trigonometric function $\sin^{-1} x$ assumes values in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$.)

Let $f : E_1 \to \mathbb{R}$ be the function defined by $f(x) = \log_e\left(\frac{x}{x - 1}\right)$ and $g : E_2 \to \mathbb{R}$ be the function defined by $g(x) = \sin^{-1}\left(\log_e\left(\frac{x}{x - 1}\right)\right)$

LIST-I

(P) The range of f is

(Q) The range of g contains

(R) The domain of f contains

(S) The domain of g is

LIST-II

(1) $\left(-\infty, \frac{1}{1 - e}\right] \cup \left[\frac{e}{e - 1}, \infty\right)$

(2) $(0, 1)$

(3) $\left[-\frac{1}{2}, \frac{1}{2}\right]$

(4) $(-\infty, 0) \cup (0, \infty)$

(5) $\left(-\infty, \frac{e}{e - 1}\right]$

(6) $(-\infty, 0) \cup \left(\frac{1}{2}, \frac{e}{e - 1}\right]$

The correct option is

- **(A)** P &rarr; 4; Q &rarr; 2; R &rarr; 1; S &rarr; 1 ✅
- **(B)** P &rarr; 3; Q &rarr; 3; R &rarr; 6; S &rarr; 5
- **(C)** P &rarr; 4; Q &rarr; 2; R &rarr; 1; S &rarr; 6
- **(D)** P &rarr; 4; Q &rarr; 3; R &rarr; 6; S &rarr; 5

**Answer:** A

**Solution:**

$E_1: \frac{x}{x - 1} \gt 0 \Rightarrow x \in (-\infty, 0) \cup (1, \infty)$

$E_2: -1 \le \ln\left(\frac{x}{x - 1}\right) \le 1 \Rightarrow \frac{1}{e} \le \frac{x}{x - 1} \le e \Rightarrow \frac{1}{e} \le 1 + \frac{1}{x - 1} \le e$

$\frac{1}{e} - 1 \le \frac{1}{x - 1} \le e - 1 \Rightarrow (x - 1) \in \left(-\infty, \frac{e}{1 - e}\right] \cup \left[\frac{1}{e - 1}, \infty\right)$

$x \in \left(-\infty, \frac{1}{e - 1}\right] \cup \left[\frac{e}{e - 1}, \infty\right)$

Now $\frac{x}{x - 1} \in (0, \infty) - \{1\}\ \forall\ x \in E_1 \Rightarrow \ln\left(\frac{x}{x - 1}\right) \in (-\infty, \infty) - \{0\}$

$\sin^{-1}\left(\ln\left(\frac{x}{x - 1}\right)\right) \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right] - \{0\}$


---

## Q16 · Permutations and Combinations · OK · PDF page 16

In a high school, a committee has to be formed from a group of 6 boys $M_1, M_2, M_3, M_4, M_5, M_6$ and 5 girls $G_1, G_2, G_3, G_4, G_5$.

(i) Let $\alpha_1$ be the total number of ways in which the committee can be formed such that the committee has 5 members, having exactly 3 boys and 2 girls.

(ii) Let $\alpha_2$ be the total number of ways in which the committee can be formed such that the committee has at least 2 members, and having an equal number of boys and girls.

(iii) Let $\alpha_3$ be the total number of ways in which the committee can be formed such that the committee has 5 members, at least 2 of them being girls.

(iv) Let $\alpha_4$ be the total number of ways in which the committee can be formed such that the committee has 4 members, having at least 2 girls and such that both $M_1$ and $G_1$ are <b>NOT</b> in the committee together.

LIST-I

(P) The value of $\alpha_1$ is

(Q) The value of $\alpha_2$ is

(R) The value of $\alpha_3$ is

(S) The value of $\alpha_4$ is

LIST-II

(1) 136

(2) 189

(3) 192

(4) 200

(5) 381

(6) 461

The correct option is

- **(A)** P &rarr; 4; Q &rarr; 6; R &rarr; 2; S &rarr; 1
- **(B)** P &rarr; 1; Q &rarr; 4; R &rarr; 2; S &rarr; 3
- **(C)** P &rarr; 4; Q &rarr; 6; R &rarr; 5; S &rarr; 2 ✅
- **(D)** P &rarr; 4; Q &rarr; 2; R &rarr; 3; S &rarr; 1

**Answer:** C

**Solution:**

6 boys and 5 girls

$\alpha_1 \to$ number of ways of selecting 3 boys and 2 girls $= {}^6C_3 \times {}^5C_2 = 200$

$\alpha_2 \to$ boys and girls are equal and members $\ge 2$

${}^6C_1 \cdot {}^5C_1 + {}^6C_2 \cdot {}^5C_2 + {}^6C_3 \cdot {}^5C_3 + {}^6C_4 \cdot {}^5C_4 + {}^6C_5 \cdot {}^5C_5 = {}^{11}C_5 - 1 = 461$

$\alpha_3 \to$ number of ways of selecting 5 having at least 2 girls $= {}^{11}C_5 - {}^6C_5 - {}^6C_4 \cdot {}^5C_1 = {}^{11}C_5 - 81 = 381$

$\alpha_4 \to$ $G_1$ is included $\to {}^4C_1 \cdot {}^5C_2 + {}^4C_2 \cdot {}^5C_1 + {}^4C_3 = 40 + 30 + 4 = 74$

$M_1$ is included $\to {}^4C_2 \cdot {}^5C_1 + {}^4C_3 = 34$

$G_1$ and $M_1$ both are excluded $\to {}^5C_4 + {}^4C_3 \cdot {}^5C_1 + {}^4C_2 \cdot {}^5C_2 = 81$

Total $= 74 + 34 + 81 = 189$


---

## Q17 · Conic Sections · OK · PDF page 17

Let $H : \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$, where $a \gt b \gt 0$, be a hyperbola in the xy-plane whose conjugate axis LM subtends an angle of $60^\circ$ at one of its vertices N. Let the area of the triangle LMN be $4\sqrt{3}$.

LIST-I

(P) The length of the conjugate axis of H is

(Q) The eccentricity of H is

(R) The distance between the foci of H is

(S) The length of the latus rectum of H is

LIST-II

(1) 8

(2) $\frac{4}{\sqrt{3}}$

(3) $\frac{2}{\sqrt{3}}$

(4) 4

The correct option is:

- **(A)** P &rarr; 4; Q &rarr; 2; R &rarr; 1; S &rarr; 3
- **(B)** P &rarr; 4; Q &rarr; 3; R &rarr; 1; S &rarr; 2 ✅
- **(C)** P &rarr; 4; Q &rarr; 1; R &rarr; 3; S &rarr; 2
- **(D)** P &rarr; 3; Q &rarr; 4; R &rarr; 2; S &rarr; 1

**Answer:** B

**Solution:**

<img src="images/jeeadv-2018-p2-mat-q17/1.png" alt="the hyperbola with centre O, vertex N on the x-axis, and the conjugate axis LM along the y-axis with OL = OM = b, the angle at N between NL and the x-axis being 30 degrees">

Area of $LMN = 4\sqrt{3}$

$\frac{1}{2}(2b)(\sqrt{3}b) = 4\sqrt{3} \Rightarrow b^2 = 4 \Rightarrow b = 2 \Rightarrow 2b = 4$

Here $\frac{a}{b} = \cot 30^\circ \Rightarrow a = \sqrt{3}b \Rightarrow a = 2\sqrt{3}$

$b^2 = a^2(e^2 - 1)$

$4 = 12(e^2 - 1)$

$e^2 = 1 + \frac{1}{3} = \frac{4}{3} \Rightarrow e = \frac{2}{\sqrt{3}}$ and $2ae = 2 \times 2\sqrt{3} \times \frac{2}{\sqrt{3}} = 8$

and length of latus rectum $= \frac{2b^2}{a} = \frac{2 \times 4}{2\sqrt{3}} = \frac{4}{\sqrt{3}}$


---

## Q18 · Continuity and Differentiability · OK · PDF page 18

Let $f_1 : \mathbb{R} \to \mathbb{R}$, $f_2 : \left(-\frac{\pi}{2}, \frac{\pi}{2}\right) \to \mathbb{R}$, $f_3 : \left(-1, e^{\frac{\pi}{2}} - 2\right) \to \mathbb{R}$ and $f_4 : \mathbb{R} \to \mathbb{R}$ be functions defined by

(i) $f_1(x) = \sin\left(\sqrt{1 - e^{-x^2}}\right)$,

(ii) $f_2(x) = \begin{cases} \frac{|\sin x|}{\tan^{-1} x} & \text{if } x \neq 0 \\ 1 & \text{if } x = 0 \end{cases}$, where the inverse trigonometric function $\tan^{-1} x$ assumes values in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$,

(iii) $f_3(x) = [\sin(\log_e(x + 2))]$, where for $t \in \mathbb{R}$, $[t]$ denotes the greatest integer less than or equal to t,

(iv) $f_4(x) = \begin{cases} x^2 \sin\left(\frac{1}{x}\right) & \text{if } x \neq 0 \\ 0 & \text{if } x = 0 \end{cases}$

LIST-I

(P) The function $f_1$ is

(Q) The function $f_2$ is

(R) The function $f_3$ is

(S) The function $f_4$ is

LIST-II

(1) <b>NOT</b> continuous at $x = 0$

(2) continuous at $x = 0$ and <b>NOT</b> differentiable at $x = 0$

(3) differentiable at $x = 0$ and its derivative is <b>NOT</b> continuous at $x = 0$

(4) differentiable at $x = 0$ and its derivative is continuous at $x = 0$

The correct option is:

- **(A)** P &rarr; 2; Q &rarr; 3; R &rarr; 1; S &rarr; 4
- **(B)** P &rarr; 4; Q &rarr; 1; R &rarr; 2; S &rarr; 3
- **(C)** P &rarr; 4; Q &rarr; 2; R &rarr; 1; S &rarr; 3
- **(D)** P &rarr; 2; Q &rarr; 1; R &rarr; 4; S &rarr; 3 ✅

**Answer:** D

**Solution:**

(i) $f_1'(0) = \lim_{h \to 0} \frac{\sin\sqrt{1 - e^{-h^2}} - 0}{h} = \lim_{h \to 0} \frac{\sin\sqrt{1 - e^{-h^2}}}{\sqrt{1 - e^{-h^2}}} \times \sqrt{\frac{1 - e^{-h^2}}{h^2}} \times \frac{|h|}{h}$

$= 1 \times 1 \times \frac{|h|}{h}$ = limit does not exist.

$\Rightarrow$ for option (P), (2) is correct.

(ii) $\lim_{x \to 0} f_2(x) = \lim_{x \to 0} \frac{|\sin x|}{\tan^{-1} x} = \lim_{x \to 0} \frac{|\sin x|}{|x|} \times \frac{x}{\tan^{-1} x} \times \frac{|x|}{x} = \lim_{x \to 0} 1 \times 1 \times \frac{|x|}{x}$

= limit does not exist $\Rightarrow$ for option Q, (1) is correct.

(iii) $\lim_{x \to 0} f_3(x) = \lim_{x \to 0} [\sin(\log_e(x + 2))]$

now as x tends to zero, $(x + 2)$ tends to 2 $\Rightarrow \log_e(x + 2)$ tends to $\ell n 2$, which is less than 1

$0 \lt \lim_{x \to 0} \sin(\log_e(x + 2)) \lt \sin 1 \Rightarrow \lim_{x \to 0} [\sin(\log_e(x + 2))] = 0$

$f_3(x) = 0$ for $x \in [-1, e^{\pi/2} - 2)$

$\Rightarrow f_3'(x) = 0\ \forall\ x \in (-1, e^{\pi/2} - 2)$

$\Rightarrow f_3''(x) = 0\ \forall\ x \in (-1, e^{\pi/2} - 2)$

Hence for (R), (4) is correct.

(iv) $\lim_{x \to 0} f_4(x) = \lim_{x \to 0} x^2 \sin\left(\frac{1}{x}\right) = 0$

$f_4'(0) = \lim_{h \to 0} \frac{h^2 \sin\left(\frac{1}{h}\right) - 0}{h} = \lim_{h \to 0} h \sin\left(\frac{1}{h}\right) = 0$

$f_4'(x) = -\cos\frac{1}{x} + x\sin\frac{1}{x},\ x \neq 0$

$f_4''(0) = \frac{-\cos\frac{1}{h} + h\sin\frac{1}{h} - 0}{h}$ $\Rightarrow$ does not exist

hence for (S), (3) is correct.
