# 16 Mar 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-03-16-s1/resonance_Mathematics.pdf`


---

## Q1 · Conic Sections · OK · PDF page 2

The locus of the midpoints of the chord of the circle, $x^2 + y^2 = 25$ which is tangent to the hyperbola $\frac{x^2}{9} - \frac{y^2}{16} = 1$ is :

- **(A)** $(x^2 + y^2)^2 - 16x^2 + 9y^2 = 0$
- **(B)** $(x^2 + y^2)^2 - 9x^2 + 16y^2 = 0$ ✅
- **(C)** $(x^2 + y^2)^2 - 9x^2 + 144y^2 = 0$
- **(D)** $(x^2 + y^2)^2 - 9x^2 - 16y^2 = 0$

**Answer:** B

**Solution:**

Let mid-point be $(h, k)$

Equation of chord of circle $\Rightarrow T = S_1$,

$\Rightarrow hx + ky = h^2 + k^2$

$\Rightarrow y = \left(-\frac{h}{k}\right)x + \left(\frac{h^2 + k^2}{k}\right)$

This is also a tangent to hyperbola

So, $\left(\frac{h^2 + k^2}{k}\right)^2 = 9\left(\frac{-h}{k}\right)^2 - 16$

$\Rightarrow \frac{(h^2 + k^2)^2}{k^2} = \frac{9h^2 - 16k^2}{k^2}$

$\Rightarrow (h^2 + k^2)^2 = 9h^2 - 16k^2$

Locus of $(h, k)$ is $(x^2 + y^2)^2 = 9x^2 - 16y^2$


---

## Q2 · Binomial Theorem · OK · PDF page 2

Let $[x]$ denote greatest integer less than or equal to x. If for $n \in N$, $(1 - x + x^3)^n = \sum_{j=0}^{3n} a_j x^j$, then $\sum_{j=0}^{\left[\frac{3n}{2}\right]} a_{2j} + 4\sum_{j=0}^{\left[\frac{3n-1}{2}\right]} a_{2j+1}$ is equal to :

- **(A)** 2
- **(B)** n
- **(C)** 1 ✅
- **(D)** $2^{n-1}$

**Answer:** C

**Solution:**

$\because (1 - x + x^3)^n = a_0x^0 + a_1x^1 + a_2x^2 + \ldots + a_{3n}x^{3n}$ ........(1)

Put $x = 1$, we get

$a_0 + a_1 + a_2 + a_3 + \ldots + a_{3n-1} + a_{3n} = 1$ ........(2)

put $x = -1$, in (1) we get

$a_0 - a_1 + a_2 - a_3 + \ldots + a_{3n}(-1)^{3n} = 1$ ........(3)

(2) + (3), we get

$2[a_0 + a_2 + a_4 + \ldots] = 2$

$\therefore a_0 + a_2 + a_4 + \ldots + a_{2\left[\frac{3n}{2}\right]} = 1$

$\Rightarrow \sum_{j=0}^{\left[\frac{3n}{2}\right]} a_{2j} = 1$

now (2) - (3), we get

$2[a_1 + a_3 + a_5 + \ldots] = 0$

$\Rightarrow a_1 + a_3 + a_5 + \ldots a_{\left[\frac{3n-1}{2}\right]} = 0$

$\Rightarrow \sum_{j=0}^{\left[\frac{3n-1}{2}\right]} a_{2j+1} = 0$

$\therefore \sum_{j=0}^{\left[\frac{3n}{2}\right]} a_{2j} + 4\sum_{j=0}^{\left[\frac{3n-1}{2}\right]} a_{2j+1} = 1 + 4(0) = 1$


---

## Q3 · Differential Equations · OK · PDF page 3

If $y = y(x)$ is the solution of the differential equation, $\frac{dy}{dx} + 2y\tan x = \sin x$, $y\left(\frac{\pi}{3}\right) = 0$, then the maximum value of the function $y(x)$ over R is equal to :

- **(A)** $-\frac{15}{4}$
- **(B)** $\frac{1}{8}$ ✅
- **(C)** $\frac{1}{2}$
- **(D)** 8

**Answer:** B

**Solution:**

$\frac{dy}{dx} + 2y\tan x = \sin x$

I.F. $= e^{\int 2\tan x\,dx} = e^{2\ln\sec x} = \sec^2 x$

$y(\sec^2 x) = \int \frac{\sin x}{\cos^2 x}dx$

put $\cos x = t$

$\therefore -\sin x\,dx = dt$

$y(\sec^2 x) = -\int \frac{dt}{t^2} = \frac{1}{t} + c = \frac{1}{\cos x} + c$

$y = \cos x + c\cos^2 x \Rightarrow 0 = \frac{1}{2} + c\left(\frac{1}{4}\right)$

$c = -2$

$y = \cos x - 2\cos^2 x = -2\left[\left(\cos x - \frac{1}{4}\right)^2\right] + \frac{1}{8} = \frac{1}{8} - 2\left(\cos x - \frac{1}{4}\right)^2$

$\therefore y_{max} = \frac{1}{8}$


---

## Q4 · Determinants · OK · PDF page 3

Let $A = \begin{bmatrix} i & -i \\ -i & i \end{bmatrix}$, $i = \sqrt{-1}$. Then, the system of linear equations $A^8\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 8 \\ 64 \end{bmatrix}$ has :

- **(A)** Infinitely many solutions
- **(B)** A unique solution
- **(C)** Exactly two solutions
- **(D)** No solution ✅

**Answer:** D

**Solution:**

$A^2 = \begin{bmatrix} i & -i \\ -i & i \end{bmatrix}\begin{bmatrix} i & -i \\ -i & i \end{bmatrix} = \begin{bmatrix} -1-1 & 1+1 \\ 1+1 & -1-1 \end{bmatrix} = \begin{bmatrix} -2 & 2 \\ 2 & -2 \end{bmatrix} = 2\begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}$

$A^4 = 4\begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} = 4\begin{bmatrix} 2 & -2 \\ -2 & 2 \end{bmatrix} = 8\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$

$A^8 = 64\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} = 64\begin{bmatrix} 2 & -2 \\ -2 & 2 \end{bmatrix} = 128\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$

Given, $A^8\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 8 \\ 64 \end{bmatrix}$

$\Rightarrow 128\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 8 \\ 64 \end{bmatrix} \Rightarrow 128\begin{bmatrix} x - y \\ -x + y \end{bmatrix} = \begin{bmatrix} 8 \\ 64 \end{bmatrix}$

So, $x - y = 8/128$ and $x - y = -64/128 \Rightarrow (x, y)$ has no Solution.


---

## Q5 · Application of Derivatives · OK · PDF page 4

The range of $a \in R$ for which the function $f(x) = (4a - 3)(x + \log_e 5) + 2(a - 7)\cot\left(\frac{x}{2}\right)\sin^2\left(\frac{x}{2}\right)$, $x \ne 2n\pi$, $n \in N$ has critical points, is

- **(A)** $(-3, 1)$
- **(B)** $[1, \infty)$
- **(C)** $(-\infty, -1]$
- **(D)** $\left[-\frac{4}{3}, 2\right)$ ✅

**Answer:** D

**Solution:**

$f(x) = (4a - 3)(x + \log_e 5) + 2(a - 7)\frac{\cos\left(\frac{x}{2}\right)}{\sin\left(\frac{x}{2}\right)}\sin^2\left(\frac{x}{2}\right)$

$f(x) = (4a - 3)(x + \ell n5) + (a - 7)\sin x$

$f'(x) = (4a - 3) + (a - 7)\cos x = 0$

$\cos x = \frac{-(4a - 3)}{a - 7}$

$\Rightarrow -1 \le \frac{3 - 4a}{a - 7} \lt 1$

$\frac{3 - 4a}{a - 7} \ge -1$ and $\frac{3 - 4a}{a - 7} - 1 \lt 0$

$\frac{3 - 4a + a - 7}{a - 7} \ge 0$ and $\frac{3 - 4a - a + 7}{a - 7} \lt 0$

$\frac{3a + 4}{a - 7} \le 0$ and $\frac{5a - 10}{a - 7} \gt 0$

$a \in \left[-\frac{4}{3}, 7\right)$ and $a \in (-\infty, 2) \cup (7, \infty)$

$\therefore a \in \left[-\frac{4}{3}, 2\right)$


---

## Q6 · Continuity and Differentiability · OK · PDF page 5

Let the functions $f : R \to R$ and $g : R \to R$ be defined as :

$f(x) = \begin{cases} x + 2, & x \lt 0 \\ x^2, & x \ge 0 \end{cases}$ and $g(x) = \begin{cases} x^3 & x \lt 1 \\ 3x - 2 & x \ge 1 \end{cases}$

Then the number of points in R where $(fog)(x)$ is NOT differentiable is equal to

- **(A)** 3
- **(B)** 2
- **(C)** 0
- **(D)** 1 ✅

**Answer:** D

**Solution:**

$\because f(g(x)) = \begin{cases} g(x) + 2 & ; g(x) \lt 0 \\ (g(x))^2 & ; g(x) \ge 0 \end{cases}$

$fog(x) = \begin{cases} x^3 + 2, & x \lt 0 \\ x^6, & 0 \le x \lt 1 \\ (3x - 2)^2, & x \ge 1 \end{cases}$

$\because fog(x)$ is discontinuous at $x = 0$ then non-differentiable at $x = 0$

at $x = 1$

RHD $= \lim_{h \to 0}\frac{f(1 + h) - f(1)}{h} = \lim_{h \to 0}\frac{(3(1 + h) - 2)^2 - 1}{h} = 6$

LHD $= \lim_{h \to 0}\frac{f(1 - h) - f(1)}{-h} = \lim_{h \to 0}\frac{(1 - h)^6 - 1}{-h} = 6$

number of points of non-differentiability = 1


---

## Q7 · Trigonometric Functions · OK · PDF page 5

If for $x \in \left(0, \frac{\pi}{2}\right)$, $\log_{10}\sin x + \log_{10}\cos x = -1$ and $\log_{10}(\sin x + \cos x) = \frac{1}{2}(\log_{10}n - 1)$, $n \gt 0$, then the value of n is equal to :

- **(A)** 20
- **(B)** 16
- **(C)** 9
- **(D)** 12 ✅

**Answer:** D

**Solution:**

$\log_{10}\sin x + \log_{10}\cos x = -1$ .......(1)

$\log_{10}(\sin x + \cos x) = \frac{1}{2}(\log_{10}n - 1)$ .......(2)

from (1),

$\log_{10}(\sin x \cdot \cos x) = -1 \Rightarrow \sin x \cdot \cos x = \frac{1}{10}$

from (2),

$\log_{10}(\sin x + \cos x) = \frac{1}{2}(\log_{10}n - \log_{10}10)$

$\Rightarrow \log_{10}(\sin x + \cos x)^2 = \log_{10}\frac{n}{10} \Rightarrow 1 + 2\sin x \cdot \cos x = \frac{n}{10}$

$\Rightarrow \frac{12}{10} = \frac{n}{10} \Rightarrow n = 12$


---

## Q8 · Conic Sections · OK · PDF page 6

If the three normals drawn to the parabola, $y^2 = 2x$ pass through the point $(a, 0)$ $a \ne 0$, then 'a' must be greater than :

- **(A)** $\frac{1}{2}$
- **(B)** 1 ✅
- **(C)** -1
- **(D)** $-\frac{1}{2}$

**Answer:** B

**Solution:**

Using standard result

$h \gt 2a$

$\Rightarrow a \gt 2\left(\frac{1}{2}\right) \Rightarrow a \gt 1$


---

## Q9 · Probability · OK · PDF page 6

A pack of cards has one card missing. Two cards are drawn randomly and are found to be spades. The probability that the missing card is not a spade, is :

- **(A)** $\frac{3}{4}$
- **(B)** $\frac{22}{425}$
- **(C)** $\frac{52}{867}$
- **(D)** $\frac{39}{50}$ ✅

**Answer:** D

**Solution:**

Missing card spade + Missing card not spade

$= \frac{{}^{13}C_1}{{}^{52}C_1} \cdot \frac{{}^{12}C_2}{{}^{51}C_2} + \frac{{}^{39}C_1}{{}^{52}C_1} \cdot \frac{{}^{13}C_2}{{}^{51}C_2}$

Required Probability $= \dfrac{\frac{39}{52} \times \frac{{}^{13}C_2}{{}^{51}C_2}}{\frac{13}{52} \cdot \frac{{}^{12}C_2}{{}^{51}C_2} + \frac{39}{52} \cdot \frac{{}^{13}C_2}{{}^{51}C_2}}$

$= \frac{39 \times 13 \times 12}{13 \times 12 \times 11 + 39 \times 13 \times 12} = \frac{39}{11 + 39} = \frac{39}{50}$


---

## Q10 · Vector Algebra · OK · PDF page 6

Let a vector $\alpha\hat{i} + \beta\hat{j}$ be obtained by rotating the vector $\sqrt{3}\,\hat{i} + \hat{j}$ by an angle $45^\circ$ about the origin in counterclockwise direction in the first quadrant. Then the area of triangle having vertices $(\alpha, \beta)$, $(0, \beta)$ and $(0, 0)$ is equal to :

- **(A)** 1
- **(B)** $\frac{1}{2}$ ✅
- **(C)** $2\sqrt{2}$
- **(D)** $\frac{1}{\sqrt{2}}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2021-03-16-s1-mat-q10/1.png" alt="Argand-type plane with Im and Real axes: the point (root 3, 1) at distance r = 2 and angle 30 degrees from the Real axis, the rotated point (alpha, beta) at a further 45 degrees, and the point (0, beta) on the Im axis">

$(\alpha, \beta) \equiv (2\cos75^\circ, 2\sin75^\circ)$

area $= \frac{1}{2} \times 2\cos75^\circ \times 2\sin75^\circ = \sin(150^\circ) = \frac{1}{2}$


---

## Q11 · Inverse Trigonometric Functions · OK · PDF page 7

Let $S_k = \sum_{r=1}^{k}\tan^{-1}\left(\frac{6^r}{2^{2r+1} + 3^{2r+1}}\right)$. Then $\lim_{k \to \infty} S_k$ is equal to

- **(A)** $\cot^{-1}\left(\frac{3}{2}\right)$ ✅
- **(B)** $\frac{\pi}{2}$
- **(C)** $\tan^{-1}\left(\frac{3}{2}\right)$
- **(D)** $\tan^{-1}(3)$

**Answer:** A

**Solution:**

$S_n = \sum_{r=1}^{n}\tan^{-1}\left(\frac{\frac{3^r}{2^{r+1}}}{1 + \left(\frac{3}{2}\right)^{2r+1}}\right) = \sum_{r=1}^{n}\tan^{-1}\left(\frac{\left(\frac{3}{2}\right)^{r+1} - \left(\frac{3}{2}\right)^r}{1 + \left(\frac{3}{2}\right)^{r+1} \cdot \left(\frac{3}{2}\right)^r}\right) = \sum_{r=1}^{n}\left[\tan^{-1}\left(\frac{3}{2}\right)^{r+1} - \tan^{-1}\left(\frac{3}{2}\right)^r\right]$

$= \left[\tan^{-1}\left(\frac{3}{2}\right)^2 - \tan^{-1}\frac{3}{2}\right] + \left[\tan^{-1}\left(\frac{3}{2}\right)^3 - \tan^{-1}\left(\frac{3}{2}\right)^2\right] + \ldots + \left[\tan^{-1}\left(\frac{3}{2}\right)^{n+1} - \tan^{-1}\left(\frac{3}{2}\right)^n\right]$

$= \tan^{-1}\left(\frac{3}{2}\right)^{n+1} - \tan^{-1}\frac{3}{2} \Rightarrow \lim_{n \to \infty}\frac{\pi}{2} - \tan^{-1}\frac{3}{2} = \cot^{-1}\left(\frac{3}{2}\right)$


---

## Q12 · Binomial Theorem · OK · PDF page 7

If n is the number of irrational terms in the expansion of $\left(3^{1/4} + 5^{1/8}\right)^{60}$, then $(n - 1)$ is divisible by :

- **(A)** 26 ✅
- **(B)** 7
- **(C)** 30
- **(D)** 8

**Answer:** A

**Solution:**

$T_{r+1} = {}^{60}C_r\left(3^{1/4}\right)^{60-r}\left(5^{1/8}\right)^r$

$= {}^{60}C_r\,3^{\frac{60-r}{4}}\,5^{\frac{r}{8}}$

for rational term $r = 0, 8, 16, \ldots\ldots 56$

Number of rational terms = 8

Irrational terms $= 61 - 8 = 53 = n$

So, $n - 1 = 52$ is divisible by 26


---

## Q13 · Three Dimensional Geometry · OK · PDF page 8

If for $a \gt 0$, the feet of perpendiculars from the point $A(a, -2a, 3)$ and $B(0, 4, 5)$ on the plane $\ell x + my + nz = 0$ are points $C(0, -a, -1)$ and D respectively, then the length of line segment CD is equal to :

- **(A)** $\sqrt{66}$ ✅
- **(B)** $\sqrt{31}$
- **(C)** $\sqrt{55}$
- **(D)** $\sqrt{41}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-03-16-s1-mat-q13/1.png" alt="Plane ℓx + my + nz = 0 drawn as a parallelogram, with point A(a, -2a, 3) above it and a vertical perpendicular from A meeting the plane at the foot C(0, -a, -1)">

$\because$ direction ratios of AC (i.e. normal) are $a, -a, 4$

$\therefore \ell = a,\ m = -a,\ n = 4$

$\because C(0, -a, -1)$ lies on the plane $\ell x + my + nz = 0$

$\Rightarrow -am - n = 0$

$\Rightarrow -a(-a) - 4 = 0 \Rightarrow a^2 = 4 \Rightarrow a = 2$ (as $a \gt 0$)

$\therefore \ell = 2,\ m = -2,\ n = 4$ and $C(0, -2, -1)$

$\therefore$ equation of plane : $2x - 2y + 4z = 0$

$\Rightarrow x - y + 2z = 0$

Let $D(\alpha, \beta, \gamma)$

$\therefore \frac{\alpha - 0}{1} = \frac{\beta - 4}{-1} = \frac{\gamma - 5}{2} = -\left(\frac{0 - 4 + 10}{1 + 1 + 4}\right)$

$\Rightarrow \frac{\alpha}{1} = \frac{\beta - 4}{-1} = \frac{\gamma - 5}{2} = -1$

$\therefore \alpha = -1,\ \beta = 5,\ \gamma = 3$

$\therefore D(-1, 5, 3)$ and $C(0, -2, -1)$

$\therefore CD = \sqrt{1 + 49 + 16} = \sqrt{66}$


---

## Q14 · Complex Numbers and Quadratic Equations · OK · PDF page 8

Let a complex number z, $|z| \ne 1$, satisfy $\log_{\frac{1}{\sqrt{2}}}\left(\frac{|z| + 11}{(|z| - 1)^2}\right) \le 2$. Then the largest value of $|z|$ is equal to

- **(A)** 5
- **(B)** 8
- **(C)** 6
- **(D)** 7 ✅

**Answer:** D

> ⚠️ The printed working reverses the inequality when removing the logarithm of base 1/sqrt(2), and ends with '|z| min = 7' although the question asks for the largest value. The keyed answer (4) is 7, which is the correct largest value.

**Solution:**

$\log_{\frac{1}{\sqrt{2}}}\frac{|z| + 11}{(|z| - 1)^2} \le 2$

$\Rightarrow \frac{|z| + 11}{(|z| - 1)^2} \le \frac{1}{2}$

$\Rightarrow 2|z| + 22 \le |z|^2 - 2|z| + 1$

$\Rightarrow 0 \le |z|^2 - 4|z| - 21$

$\Rightarrow 0 \le (|z| - 7)(|z| + 3)$

$\Rightarrow 0 \le (|z| - 7)$

$\therefore |z| \ge 0$

So, $|z|_{min} = 7$


---

## Q15 · Complex Numbers and Quadratic Equations · OK · PDF page 9

The number of elements in the set $\{x \in R : (|x| - 3)\,|x + 4| = 6\}$ is equal to :

- **(A)** 2 ✅
- **(B)** 1
- **(C)** 3
- **(D)** 4

**Answer:** A

**Solution:**

<b>Case-I :</b> $x \lt -4$

$(3 + x)(x + 4) = -6$

$\Rightarrow 3x + x^2 + 12 + 4x = -6 \Rightarrow x^2 + 7x + 18 = 0$

$\because D \lt 0$

$\therefore$ no solution

<b>Case-II :</b> $-4 \le x \lt 0$

$(3 + x)(x + 4) = 6$

$\Rightarrow 3x + x^2 + 12 + 4x = 6 \Rightarrow x^2 + 7x + 6 = 0$

$\Rightarrow (x + 1)(x + 6) = 0$

$x = -1,\ x = -6$ (rejected)

<b>Case-III :</b> $x \ge 0$

$(3 - x)(x + 4) = 6$

$\Rightarrow 3x - x^2 + 12 - 4x = 6$

$\Rightarrow x^2 + x - 6 = 0$

$\Rightarrow (x + 3)(x - 2) = 0$

$x = 2,\ x = -3$ (rejected)

$\therefore$ Total number of solutions are 2


---

## Q16 · Vector Algebra · OK · PDF page 9

Let the position vectors of two points P and Q be $3\hat{i} - \hat{j} + 2\hat{k}$ and $\hat{i} + 2\hat{j} - 4\hat{k}$, respectively. Let R and S be two points such that the direction ratios of lines PR and QS are $(4, -1, 2)$ and $(-2, 1, -2)$, respectively. Let lines PR and QS intersect at T. If the vector $\overrightarrow{TA}$ is perpendicular to both $\overrightarrow{PR}$ and $\overrightarrow{QS}$ and the length of vector $\overrightarrow{TA}$ is $\sqrt{5}$ units, then the modulus of a position vector of A is

- **(A)** $\sqrt{482}$
- **(B)** $\sqrt{227}$
- **(C)** $\sqrt{5}$
- **(D)** $\sqrt{171}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2021-03-16-s1-mat-q16/1.png" alt="Two lines crossing at T, one through P(3, -1, 2) and R, the other through Q(1, 2, -4) and S">

$\because$ equation of line PR : $\vec{r} = (3\hat{i} - \hat{j} + 2\hat{k}) + \lambda(4\hat{i} - \hat{j} + 2\hat{k})$

and equation of line QS : $\vec{r} = (\hat{i} + 2\hat{j} - 4\hat{k}) + \mu(-2\hat{i} + \hat{j} - 2\hat{k})$

now for the point of intersection of PR and QS

$3 + 4\lambda = 1 - 2\mu$ ; $-1 - \lambda = 2 + \mu$ ; $2 + 2\lambda = -4 - 2\mu$

$4\lambda + 2\mu + 2 = 0$ ...(1) $\quad \lambda + \mu + 3 = 0$ ...(2) $\quad \lambda + \mu + 3 = 0$ ...... (3)

solving (1) and (2) we get

$\lambda = 2$ ; $\mu = -5$

$\therefore T(11, -3, 6)$ (obtained by substituting $\lambda = 2$ in PR)

$\because$ dr's of PR are : $4, -1, 2$ $\therefore$ a vector parallel to PR is $\vec{b} = (4\hat{i} - \hat{j} + 2\hat{k})$

$\because$ dr's of QS are : $-2, 1, -2$ $\therefore$ a vector parallel to QS $\vec{a} = (-2\hat{i} + \hat{j} - 2\hat{k})$

$\because \overrightarrow{TA} \cdot \overrightarrow{PR} = 0$ and $\overrightarrow{TA} \cdot \overrightarrow{QS} = 0$

$\Rightarrow \overrightarrow{TA} \parallel (\overrightarrow{PR} \times \overrightarrow{QS})$ $\because \vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 4 & -1 & 2 \\ -2 & 1 & -2 \end{vmatrix} \Rightarrow \hat{i}(0) - \hat{j}(-4) + \hat{k}(2) = 4\hat{j} + 2\hat{k}$

$\therefore$ Let $\overrightarrow{TA} = \lambda(4\hat{j} + 2\hat{k})$

$\because |\overrightarrow{TA}| = |\lambda|\sqrt{16 + 4} = \sqrt{5}$

$\Rightarrow |\lambda|\,2\sqrt{5} = \sqrt{5} \Rightarrow |\lambda| = \frac{1}{2}$

$\therefore \overrightarrow{TA} = \pm(2\hat{j} + \hat{k})$

$\because \overrightarrow{TA} = (\text{p.v. of A}) - (\text{p.v. of T})$

$\pm(2\hat{j} + \hat{k}) = \vec{p} - (11\hat{i} - 3\hat{j} + 6\hat{k}) \Rightarrow \vec{p} = 11\hat{i} - \hat{j} + 7\hat{k}$ or $\vec{p} = 11\hat{i} - 5\hat{j} + 5\hat{k}$

$= \vec{p}$ (p.v. of A)

$\therefore |\vec{p}| = \sqrt{121 + 1 + 49} = \sqrt{171}$


---

## Q17 · Trigonometric Functions · OK · PDF page 9

The number of roots of the equation, $(81)^{\sin^2 x} + (81)^{\cos^2 x} = 30$ in the interval $[0, \pi]$ is equal to :

- **(A)** 8
- **(B)** 3
- **(C)** 2
- **(D)** 4 ✅

**Answer:** D

**Solution:**

$81^{\sin^2 x} + 81^{\cos^2 x} = 30$

Let $81^{\sin^2 x} = y$

$\therefore y + \frac{81}{y} = 30$

$\Rightarrow y^2 + 81 = 30y$

$y^2 - 30y + 81 = 0$

$y = 3,\ y = 27$

$81^{\sin^2 x} = 3,\ 27$

$3^{4\sin^2 x} = 3^1,\ 3^3$

$\therefore \sin^2 x = \frac{1}{4},\ \frac{3}{4}$

$\therefore \sin x = \frac{1}{2},\ \frac{\sqrt{3}}{2}$

4 solutions.


---

## Q18 · Sets · OK · PDF page 10

Which of the following Boolean expression is a tautology ?

- **(A)** $(p \wedge q) \wedge (p \to q)$
- **(B)** $(p \wedge q) \vee (p \vee q)$
- **(C)** $(p \wedge q) \to (p \to q)$ ✅
- **(D)** $(p \wedge q) \vee (p \to q)$

**Answer:** C

**Solution:**

Using truth table diagram,

<table><tr><th>p</th><th>q</th><th>$p \vee q$</th><th>$p \wedge q$</th><th>$p \to q$</th><th>Option(1)</th><th>Option(2)</th><th>Option(3)</th><th>Option(4)</th></tr>
<tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>
<tr><td>T</td><td>F</td><td>T</td><td>F</td><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td></tr>
<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td></tr>
<tr><td>F</td><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>F</td></tr></table>


---

## Q19 · Statistics · OK · PDF page 10

Consider three observations a, b and c such that $b = a + c$. If the standard deviation of $a + 2,\ b + 2,\ c + 2$ is d, then which of the following is true ?

- **(A)** $b^2 = 3(a^2 + c^2 + d^2)$
- **(B)** $b^2 = 3(a^2 + c^2) - 9d^2$ ✅
- **(C)** $b^2 = a^2 + c^2 + 3d^2$
- **(D)** $b^2 = 3(a^2 + c^2) + 9d^2$

**Answer:** B

**Solution:**

$\sigma^2 = \frac{a^2 + b^2 + c^2}{3} - \left(\frac{a + b + c}{3}\right)^2$

$d^2 = \frac{a^2 + b^2 + c^2}{3} - \left(\frac{2b}{3}\right)^2$

$d^2 = \frac{a^2 + b^2 + c^2}{3} - \frac{4b^2}{9}$

$d^2 = \frac{3(a^2 + b^2 + c^2) - 4b^2}{9}$

$9d^2 = 3(a^2 + c^2) - b^2$

$b^2 = 3(a^2 + c^2) - 9d^2$


---

## Q20 · Three Dimensional Geometry · OK · PDF page 11

Let P be a plane $\ell x + my + nz = 0$ containing the line $\frac{1 - x}{1} = \frac{y + 4}{2} = \frac{z + 2}{3}$. If plane P divides the line segment AB joining points $A(-3, -6, 1)$ and $B(2, 4, -3)$ in ratio $k : 1$ then the value of k is equal to :

- **(A)** 2 ✅
- **(B)** 1.5
- **(C)** 4
- **(D)** 3

**Answer:** A

**Solution:**

$\frac{x - 1}{-1} = \frac{y + 4}{2} = \frac{z + 2}{3}$ ......(1)

$\ell x + my + nz = 0$ ......(2)

$\because$ line (1) lies in the plane

$\Rightarrow \ell - 4m - 2n = 0$ (as $(1, -4, -2)$ lies on plane (2))

and $-\ell + 2m + 3n = 0$ (as line is perpendicular to plane)

$\therefore \frac{\ell}{12 + 4} = \frac{m}{2 - 3} = \frac{n}{2 - 4}$

$\Rightarrow \frac{\ell}{-8} = \frac{m}{-1} = \frac{n}{-2} \Rightarrow \frac{\ell}{8} = \frac{m}{1} = \frac{n}{2}$

$\therefore$ Equation of plane is $8x + y + 2z = 0$ : P

A and B are $(-3, -6, 1)$ and $(2, 4, -3)$; the plane meets AB at R, dividing it in the ratio $k : 1$.

$\therefore R\left(\frac{2k - 3}{k + 1},\ \frac{4k - 6}{k + 1},\ \frac{-3k + 1}{k + 1}\right)$ lies on the plane P

$\therefore \frac{8(2k - 3)}{k + 1} + \frac{4k - 6}{k + 1} + \frac{2(-3k + 1)}{k + 1} = 0$

$\Rightarrow 16k - 24 + 4k - 6 + (-6k) + 2 = 0$

$\Rightarrow 14k = 28 \Rightarrow k = 2$

Ans. 1


---

## Q21 · Integrals · OK · PDF page 11

Let $f : (0, 2) \to R$ be defined as $f(x) = \log_2\left(1 + \tan\left(\frac{\pi x}{4}\right)\right)$. Then, $\lim_{n \to \infty}\frac{2}{n}\left(f\left(\frac{1}{n}\right) + f\left(\frac{2}{n}\right) + \ldots + f(1)\right)$ is equal to


**Answer:** 1 (± 0)

**Solution:**

$\lim_{n \to \infty}\frac{2}{n}\sum_{r=1}^{n} f(r/n)$

$\lim_{n \to \infty}\frac{2}{n}\sum_{r=1}^{n}\log_2\left(1 + \tan\left(\frac{\pi}{4} \cdot \frac{r}{n}\right)\right)$

$I = 2\int_0^1 \log_2\left(1 + \tan\left(\frac{\pi}{4}x\right)\right)dx$ \quad Let $\frac{\pi}{4}x = t \Rightarrow dx = \frac{4}{\pi}dt$

$I = \frac{8}{\pi}\int_0^{\pi/4}\log_2(1 + \tan t)\,dt$ ......(1) \quad $t \to \frac{\pi}{4} - t$

$I = \frac{8}{\pi}\int_0^{\pi/4}\log_2\left(1 + \tan\left(\frac{\pi}{4} - t\right)\right)dt$

$I = \frac{8}{\pi}\int_0^{\pi/4}\log_2\left(1 + \frac{1 - \tan t}{1 + \tan t}\right)dt$

$I = \frac{8}{\pi}\int_0^{\pi/4}\log_2\left(\frac{2}{1 + \tan t}\right)dt$

$I = \frac{8}{\pi}\int_0^{\pi/4}\log_2(2)\,dt - \frac{8}{\pi}\int_0^{\pi/4}\log_2(1 + \tan t)\,dt$ ......(2)

(1) and (2) equation

$2I = \frac{8}{\pi}\int_0^{\pi/4}1\,dt = \frac{8}{\pi} \times \frac{\pi}{4} \Rightarrow I = 1$


---

## Q22 · Conic Sections · OK · PDF page 12

Let ABCD be a square of side of unit length. Let a circle $C_1$ centred at A with unit radius is drawn. Another circle $C_2$ which touches $C_1$ and the lines AD and AB are tangent to it, is also drawn. Let a tangent line from the point C to the circle $C_2$ meet the side AB at E. If the length of EB is $\alpha + \sqrt{3}\beta$, where $\alpha, \beta$ are integers, then $\alpha + \beta$ is equal to


**Answer:** 1 (± 0)

> ⚠️ The PDF prints this question's number as 2 (a misprint; it follows question 21 in the numerical section). Numbered 22 here.

**Solution:**

<img src="images/jeemain-2021-03-16-s1-mat-q22/1.png" alt="Coordinate axes with square ABCD, A at the origin, B(1, 0), C(1, 1), D(0, 1); dashed circle C1 centred at A with unit radius; circle C2 with centre T and radius r inside the square touching AB, AD and C1 at P; a tangent from C to C2 touching it at Q and meeting AB at E">

T : centre of circle $C_2$

r : radius of circle $C_2$

Let $\angle ACE = \theta$

$\therefore \angle ECB = \frac{\pi}{4} - \theta$ as $\angle ACB = \frac{\pi}{4}$

$AP = AT + TP$

$1 = r\sqrt{2} + r \Rightarrow r = \sqrt{2} - 1$

$\because$ In $\triangle CQT$, $\sin\theta = \frac{TQ}{CT} = \frac{r}{CT}$

$\because CT = AC - AT$

$\therefore CT = \sqrt{2} - r\sqrt{2} = \sqrt{2} - \sqrt{2}(\sqrt{2} - 1) = 2\sqrt{2} - 2 = 2(\sqrt{2} - 1)$

$\therefore \sin\theta = \frac{r}{CT} = \frac{\sqrt{2} - 1}{2(\sqrt{2} - 1)} = \frac{1}{2}$

$\therefore \theta = 30^\circ$

$\therefore \angle ECB = \frac{\pi}{4} - \frac{\pi}{6} = \frac{\pi}{12}$

$\because$ In $\triangle CBE$, $\tan\frac{\pi}{12} = \frac{EB}{BC} = EB$

$\therefore EB = 2 - \sqrt{3}$

$\therefore \alpha = 2,\ \beta = -1$

$\therefore \alpha + \beta = 1$


---

## Q23 · Determinants · OK · PDF page 14

Let $P = \begin{bmatrix} -30 & 20 & 56 \\ 90 & 140 & 112 \\ 120 & 60 & 14 \end{bmatrix}$ and $A = \begin{bmatrix} 2 & 7 & \omega^2 \\ -1 & -\omega & 1 \\ 0 & -\omega & -\omega + 1 \end{bmatrix}$ where $\omega = \frac{-1 + i\sqrt{3}}{2}$ and $I_3$ be the identity matrix of order 3. If the determinant of the matrix $(P^{-1}AP - I_3)^2$ is $\alpha\omega^2$, then the value of $\alpha$ is equal to


**Answer:** 36 (± 0)

> ⚠️ The PDF prints this question's number as 3 (a misprint; it follows question 21 in the numerical section). Numbered 23 here.

**Solution:**

$P = \begin{bmatrix} -30 & 20 & 56 \\ 90 & 140 & 112 \\ 120 & 60 & 14 \end{bmatrix}$ and $A = \begin{bmatrix} 2 & 7 & \omega^2 \\ -1 & -\omega & 1 \\ 0 & -\omega & -\omega + 1 \end{bmatrix}$

$\because |(P^{-1}AP - I)^2| = |P^{-1}AP - I|^2$ \quad $\because I = P^{-1}P$

$= |P^{-1}AP - P^{-1}P|^2$

$= |P^{-1}(AP - P)|^2 = (|P^{-1}||AP - P|)^2$

$= |P^{-1}|^2|(A - I)||P|^2$

$= \frac{1}{|P|^2}|A - I|^2|P|^2 = |A - I|^2$

$\because A - I = \begin{bmatrix} 1 & 7 & \omega^2 \\ -1 & -\omega - 1 & 1 \\ 0 & -\omega & -\omega \end{bmatrix}$

$\therefore |A - I| = \begin{vmatrix} 1 & 7 & \omega^2 \\ -1 & -\omega - 1 & 1 \\ 0 & -\omega & -\omega \end{vmatrix}$ \quad apply $R_2 \to R_2 + R_1$

$= \begin{vmatrix} 1 & 7 & \omega^2 \\ 0 & -\omega + 6 & 1 + \omega^2 \\ 0 & -\omega & -\omega \end{vmatrix}$

$= 1(\omega^2 - 6\omega + \omega + \omega^3)$ \quad $\because 1 + \omega + \omega^2 = 0$ and $\omega^3 = 1$

$= (-6\omega)$

$\therefore |A - I|^2 = (-6\omega)^2 = 36\omega^2$

$\therefore \alpha = 36$


---

## Q24 · Application of Integrals · OK · PDF page 15

Let the curve $y = y(x)$ be the solution of the differential equation $\frac{dy}{dx} = 2(x + 1)$. If the numerical value of area bounded by the curve $y = y(x)$ and x-axis is $\frac{4\sqrt{8}}{3}$, then the value of $y(1)$ is equal to


**Answer:** 2 (± 0)

> ⚠️ The PDF prints this question's number as 4 (a misprint; it follows question 21 in the numerical section). Numbered 24 here.

**Solution:**

$\frac{dy}{dx} = 2(x + 1)$

$\Rightarrow y = x^2 + 2x + c$

<img src="images/jeemain-2021-03-16-s1-mat-q24/1.png" alt="Upward parabola crossing the x-axis at A and D, with the region between the parabola and the x-axis shaded; a dashed rectangle ABCD is drawn with B and C below A and D at the level of the vertex">

Area of shaded region $= \frac{2}{3} \times$ area of rectangle $ABCD = \frac{2}{3}(AD \times AB)$

$AD$ = Difference of root $= \frac{\sqrt{D}}{|1|} = \sqrt{D}$

$AB = -\frac{D}{4 \times 1} = -\frac{D}{4}$ \quad D is discriminant of $y(x)$.

$\Rightarrow$ Area of shaded region $= \left|\frac{2}{3} \times -\frac{D}{4}\sqrt{D}\right| = \frac{4\sqrt{8}}{3}$

$\Rightarrow D = 8$, $\Rightarrow (2)^2 - 4c = 8$

$\Rightarrow c = -1$.

$\Rightarrow y(x) = x^2 + 2x - 1$

So, $y(1) = 2$.


---

## Q25 · Matrices · OK · PDF page 17

The total number of $3 \times 3$ matrices A having entries from the set $\{0, 1, 2, 3\}$ such that the sum of all the diagonal entries of $AA^T$ is 9, is equal to :


**Answer:** 766 (± 0)

> ⚠️ The PDF prints this question's number as 5 (a misprint; it follows question 21 in the numerical section). Numbered 25 here.

**Solution:**

Let A be $\begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}$

Sum of diagonal elements of $AA^T = 9$

Then $a^2 + b^2 + c^2 + d^2 + e^2 + f^2 + g^2 + h^2 + i^2 = 9$

from 0, 1, 2, 3 is squares will be 0, 1, 4, 9

<b>Case-1 :</b> One 9 eight 0 $\to$ 9 matrix = 9

<b>Case-2</b> Nine 1 $\to$ 1 matrix = 1

Two 4 one 1 six 0 $\to {}^9C_2 \cdot {}^7C_1 = 252$

One 4 five 1 Three 0 $\to {}^9C_1 \cdot {}^8C_5 = 504$

Then total matrix will be 766.


---

## Q26 · Sequences and Series · OK · PDF page 17

Consider an arithmetic series and a geometric series having four initial terms from the set {11, 8, 21, 16, 26, 32, 4}. If the last terms of these series are the maximum possible four digit numbers, then the number of common terms in these two series is equal to


**Answer:** 3 (± 0)

> ⚠️ The PDF prints this question's number as 6 (a misprint; it follows question 21 in the numerical section). Numbered 26 here.

**Solution:**

A.P. 11, 16, 21, 26, ..........., 9996

G.P. 4, 8, 16, 32, ..........., 8192

$\because$ General term of an A.P. is $T_n = 5n + 6,\ n \in N$

and General term of G.P. is $T_m = 2^{m+1},\ m \in N$

For common terms $2^{m+1} = 5n + 6$

$\Rightarrow 5n = 2^{m+1} - 6$

$\therefore$ unit's digit in $2^{m+1}$ must be equal to 6

$\therefore 2^{m+1} = 16,\ 256,\ 4096$

$\therefore$ Only 3 terms will be common is both series


---

## Q27 · Limits and Derivatives · OK · PDF page 17

If $\lim_{x \to 0}\frac{ae^x - b\cos x + ce^{-x}}{x\sin x} = 2$, then $a + b + c$ is equal to


**Answer:** 4 (± 0)

> ⚠️ The PDF prints this question's number as 7 (a misprint; it follows question 21 in the numerical section). Numbered 27 here.

**Solution:**

$\lim_{x \to 0}\dfrac{a\left(1 + x + \frac{x^2}{2!} + \ldots\right) - b\left(1 - \frac{x^2}{2!} + \frac{x^4}{4!} \ldots\right) + c\left(1 - x + \frac{x^2}{2!} + \ldots\right)}{x^2\left(\frac{\sin x}{x}\right)} = 2$

$\Rightarrow \lim_{x \to 0}\dfrac{(a - b + c) + (a - c)x + \left(\frac{a}{2} + \frac{b}{2} + \frac{c}{2}\right)x^2 + \ldots}{x^2\left(\frac{\sin x}{x}\right)} = 2$

$\Rightarrow a - b + c = 0$ &amp; $a - c = 0$ &amp; $\frac{a + b + c}{2} = 2$ $\Rightarrow a + b + c = 4$


---

## Q28 · Application of Derivatives · OK · PDF page 18

If the normal to the curve $y(x) = \int_0^x (2t^2 - 15t + 10)\,dt$ at a point $(a, b)$ is parallel to the line $x + 3y = -5$, $a \gt 1$, then the value of $|a + 6b|$ is equal to


**Answer:** 406 (± 0)

> ⚠️ The PDF prints this question's number as 8 (a misprint; it follows question 21 in the numerical section). Numbered 28 here.

**Solution:**

$f(x) = \int_0^x (2t^2 - 15t + 10)\,dt$

$f(x) = \frac{2x^3}{3} - \frac{15x^2}{2} + 10x$

$f'(x) = 2x^2 - 15x + 10$

$f'(x)|_a = 2a^2 - 15a + 10$

Since slope of normal at $(a, b) = \frac{-1}{f'(x)|_a}$

$\Rightarrow \frac{-1}{(2a^2 - 15a + 10)} = \frac{-1}{3} \Rightarrow 2a^2 - 15a + 10 = 3$

$\Rightarrow 2a^2 - 14a - a + 7 = 0 \Rightarrow (2a - 1)(a - 7) = 0$

$\Rightarrow a = 7,\ a = \frac{1}{2}$ (Rejected) $\Rightarrow a = 7$

So, $b = \frac{2 \times 7^3}{3} - \frac{15 \times 7^2}{2} + 10 \times 7$

$b = -\frac{413}{6} \Rightarrow |a + 6b| = |7 - 413| = 406$


---

## Q29 · Complex Numbers and Quadratic Equations · OK · PDF page 18

Let z and $\omega$ be two complex numbers such that $\omega = z\bar{z} - 2z + 2$, $\left|\frac{z + i}{z - 3i}\right| = 1$ and $\mathrm{Re}(\omega)$ has minimum value. Then the minimum value of $n \in N$ for which $\omega^n$ is real, is equal to


**Answer:** 4 (± 0)

> ⚠️ The PDF prints this question's number as 9 (a misprint; it follows question 21 in the numerical section). Numbered 29 here.

**Solution:**

$\omega = z\bar{z} - 2z + 2$ and $\left|\frac{z + i}{z - 3i}\right| = 1$

$\Rightarrow |z + i| = |z - 3i|$

$\Rightarrow$ locus of z is perpendicular bisector of line segment joining $(0, -1)$ and $(0, 3)$ i.e. locus of z is $y = 1$

$\therefore$ Let $z = x + i,\ x \in R$

$\therefore \omega = (x + i)(x - i) - 2(x + i) + 2$

$\Rightarrow \omega = x^2 + 1 - 2x - 2i + 2$

$\Rightarrow \omega = (x^2 - 2x + 3) - 2i$

$\Rightarrow \omega = ((x - 1)^2 + 2) - 2i$ \quad $\therefore \mathrm{Re}(\omega) = (x - 1)^2 + 2$

$\because \mathrm{Re}(\omega)$ has minimum value $\Rightarrow x = 1$

$\therefore \omega = 2 - 2i = 2(1 - i)$

$\therefore \omega = 2\sqrt{2}\,e^{-i\left(\frac{\pi}{4}\right)}$

$\therefore \omega^n = (2\sqrt{2})^n e^{-i\left(\frac{n\pi}{4}\right)}$

$\therefore$ Least natural value of n, for which $\omega^n$ is real is = 4


---

## Q30 · Integrals · OK · PDF page 19

Let $f : R \to R$ be a continuous function such that $f(x) + f(x + 1) = 2$ for all $x \in R$. If $I_1 = \int_0^8 f(x)\,dx$ and $I_2 = \int_{-1}^3 f(x)\,dx$, then the value of $I_1 + 2I_2$ is equal to


**Answer:** 16 (± 0)

> ⚠️ The PDF prints this question's number as 10 (a misprint; it follows question 21 in the numerical section). Numbered 30 here.

**Solution:**

$f(x) + f(x + 1) = 2$ .....(i)

$x \to x + 1$

$f(x + 1) + f(x + 2) = 2$ .....(ii)

equation (i) - (ii)

$f(x) = f(x + 2)$

$f(x)$ is periodic with period 2

$I_1 = 2 \cdot \int_0^2 f(x)\,dx,\quad I_2 = 4 \cdot \int_0^2 f(x)\,dx$

$I_2 = 2 \cdot I_1$

$I_1 = 2\left[\int_0^1 f(x)\,dx + \int_1^2 f(x)\,dx\right] = 2\left[\int_0^1 f(x)\,dx + \int_0^1 f(x + 1)\,dx\right] = 2\left[\int_0^1 f(x)\,dx + \int_0^1 (2 - f(x))\,dx\right]$

$= 2\left[\int_0^1 f(x)\,dx + \int_0^1 2\,dx - \int_0^1 f(x)\,dx\right] = 4$

$\Rightarrow I_1 + 2I_2 = 2I_1 + 2I_1 = 4I_1 = 16.$
