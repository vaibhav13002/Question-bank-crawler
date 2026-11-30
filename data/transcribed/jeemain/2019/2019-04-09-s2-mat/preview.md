# 9 Apr 2019 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-09-s2/careerpoint_que_1733380843.pdf`


---

## Q1 · Determinants · OK · PDF page 21

If the system of equations $2x + 3y - z = 0$, $x + ky - 2z = 0$ and $2x - y + z = 0$ has a non-trivial solution $(x, y, z)$, then $\frac{x}{y} + \frac{y}{z} + \frac{z}{x} + k$ is equal to :

- **(A)** $\frac{1}{2}$ ✅
- **(B)** $\frac{3}{4}$
- **(C)** $-\frac{1}{4}$
- **(D)** $-4$

**Answer:** A

**Solution:**

Given system of equations has non-trivial solution

$\therefore \Delta = 0 \Rightarrow \begin{vmatrix} 2 & 3 & -1 \\ 1 & k & -2 \\ 2 & -1 & 1 \end{vmatrix} = 0$

$\Rightarrow k = \frac{9}{2}$

so the equations are

$2x + 3y - z = 0$ .........(1)

$x + \frac{9}{2}y - 2z = 0$ .........(2)

$2x - y + z = 0$ .........(3)

(1) $-$ (3) $\Rightarrow 4y - 2z = 0$

$\Rightarrow 2y = z$ .........(4)

$\Rightarrow \frac{y}{z} = \frac{1}{2}$

From equations (1) and (4)

$2x + 3y - 2y = 0$

$\Rightarrow 2x + y = 0$

$\Rightarrow \frac{x}{y} = \frac{-1}{2}$

or $\frac{z}{x} = -4$

$\frac{x}{y} + \frac{y}{z} + \frac{z}{x} + k = \frac{1}{2}$


---

## Q2 · Conic Sections · OK · PDF page 22

The common tangent to the circles $x^2 + y^2 = 4$ and $x^2 + y^2 + 6x + 8y - 24 = 0$ also passes through the point :

- **(A)** $(-6, 4)$
- **(B)** $(4, -2)$
- **(C)** $(-4, 6)$
- **(D)** $(6, -2)$ ✅

**Answer:** D

> ⚠️ The solution says the circles touch externally, but d = |r1 - r2| means they touch internally. The answer is not affected.

**Solution:**

circle $x^2 + y^2 = 4$

$\Rightarrow c_1(0, 0)$ ; $r_1 = 2$

and circle $x^2 + y^2 + 6x + 8y - 24 = 0$

$\Rightarrow c_2(-3, -4)$ ; $r_2 = 7$

$\Rightarrow d = c_1c_2 = 5$

also $d = |r_1 - r_2|$

circles touch externally

equation of common tangent $s_1 - s_2 = 0$

$\Rightarrow 6x + 8y - 20 = 0$

$\Rightarrow 3x + 4y - 10 = 0$

Point $(6, -2)$ satisfy it


---

## Q3 · Sequences and Series · OK · PDF page 22

Some identical balls are arranged in rows to form an equilateral triangle. The first row consists of one ball, the second row consists of two balls and so on. If 99 more identical balls are added to the total number of balls used in forming the equilateral triangle, then all these balls can be arranged in a square whose each side contains exactly 2 balls less than the number of balls each side of the triangle contains. Then the number of balls used to form the equilateral triangle is :

- **(A)** 157
- **(B)** 262
- **(C)** 225
- **(D)** 190 ✅

**Answer:** D

**Solution:**

$\frac{n(n + 1)}{2} + 99 = (n - 2)^2$

$\Rightarrow n^2 + n + 198 = 2n^2 - 8n + 8$

$\Rightarrow n^2 - 9n - 190 = 0$

$\Rightarrow (n - 19)(n + 10) = 0$

$\Rightarrow n = 19$

number of balls $= \frac{19 \cdot 20}{2} = 190$


---

## Q4 · Integrals · OK · PDF page 22

If $\displaystyle\int e^{\sec x}\left(\sec x \tan x\, f(x) + (\sec x \tan x + \sec^2 x)\right)dx = e^{\sec x} f(x) + C$, then a possible choice of $f(x)$ is :

- **(A)** $\sec x - \tan x - \frac{1}{2}$
- **(B)** $\sec x + x\tan x - \frac{1}{2}$
- **(C)** $\sec x + \tan x + \frac{1}{2}$ ✅
- **(D)** $x\sec x + \tan x + \frac{1}{2}$

**Answer:** C

**Solution:**

$\displaystyle\int e^{\sec x}\left(\sec x \tan x\, f(x) + (\sec x \tan x + \sec^2 x)\right)dx = e^{\sec x} f(x) + C$

Differentiate both sides w.r.t. $x$

$\Rightarrow e^{\sec x}\left(\sec x \tan x\, f(x) + (\sec x \tan x + \sec^2 x)\right) = e^{\sec x} \cdot \sec x \tan x\, f(x) + e^{\sec x} f'(x)$

$\Rightarrow f'(x) = \sec^2 x + \tan x \sec x$

$\Rightarrow f(x) = \tan x + \sec x + C$


---

## Q5 · Conic Sections · OK · PDF page 23

If the tangent to the parabola $y^2 = x$ at a point $(\alpha, \beta)$, $(\beta \gt 0)$ is also a tangent to the ellipse, $x^2 + 2y^2 = 1$, then $\alpha$ is equal to :

- **(A)** $\sqrt{2} + 1$ ✅
- **(B)** $2\sqrt{2} + 1$
- **(C)** $\sqrt{2} - 1$
- **(D)** $2\sqrt{2} - 1$

**Answer:** A

**Solution:**

Equation of tangent to the parabola $y^2 = x$ at $(\alpha, \beta)$ is $T = 0$

$y\beta = \frac{x + \alpha}{2}$

$\Rightarrow y\beta = \frac{x + \beta^2}{2}$ $(\because \beta^2 = \alpha)$

$\Rightarrow y = \frac{1}{2\beta}x + \frac{\beta}{2}$

$\left(m = \frac{2}{2\beta}, c = \frac{\beta}{2}\right)$

this is also a tangent to the ellipse $x^2 + 2y^2 = 1$

$\therefore c = \pm\sqrt{a^2m^2 + b^2}$

$\Rightarrow \frac{\beta}{2} = \pm\sqrt{\frac{1}{4\beta^2} + \frac{1}{2}}$

$\Rightarrow \frac{\beta^2}{4} = \frac{1}{4\beta^2} + \frac{1}{2}$

$\Rightarrow \beta^4 - 2\beta^2 - 1 = 0$

$\Rightarrow (\beta^2 - 1)^2 = 2$

$\Rightarrow \beta^2 - 1 = \sqrt{2}$ $(\because \beta \gt 0)$

$\Rightarrow \beta^2 = \sqrt{2} + 1$

$\alpha = \beta^2 = \sqrt{2} + 1$


---

## Q6 · Matrices · OK · PDF page 23

The total number of matrices $A = \begin{pmatrix} 0 & 2y & 1 \\ 2x & y & -1 \\ 2x & -y & 1 \end{pmatrix}$, $(x, y \in R,\ x \ne y)$ for which $A^TA = 3I_3$ is :

- **(A)** 2
- **(B)** 4 ✅
- **(C)** 3
- **(D)** 6

**Answer:** B

**Solution:**

$(A^T)(A) = 3I_3$

$\Rightarrow \begin{bmatrix} 0 & 2x & 2x \\ 2y & y & -y \\ 1 & -1 & 1 \end{bmatrix}\begin{bmatrix} 0 & 2y & 1 \\ 2x & y & -1 \\ 2x & -y & 1 \end{bmatrix} = \begin{bmatrix} 3 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{bmatrix}$

$\Rightarrow \begin{bmatrix} 8x^2 & 0 & 0 \\ 0 & 6y^2 & 0 \\ 0 & 0 & 3 \end{bmatrix} = \begin{bmatrix} 3 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{bmatrix}$

$\Rightarrow 8x^2 = 3 \Rightarrow x = \pm\sqrt{\frac{3}{8}}$

$\Rightarrow 6y^2 = 3 \Rightarrow y = \pm\sqrt{\frac{1}{2}}$

4 matrices are possible


---

## Q7 · Limits and Derivatives · OK · PDF page 24

If $f : R \to R$ is a differentiable function and $f(2) = 6$, then $\displaystyle\lim_{x \to 2}\int_6^{f(x)}\frac{2t\,dt}{(x - 2)}$ is :

- **(A)** 0
- **(B)** $24f'(2)$
- **(C)** $12f'(2)$ ✅
- **(D)** $2f'(2)$

**Answer:** C

**Solution:**

$\displaystyle\lim_{x \to 2}\int_6^{f(x)}\frac{2t\,dt}{(x - 2)}$ {given that $f(2) = 6$}

$\frac{0}{0}$ form. So we use L-Hospital Rule

$= \displaystyle\lim_{x \to 2}\frac{f'(x) \cdot 2f(x)}{1}$

$= f'(2) \cdot 2f(2)$

$= 12f'(2)$


---

## Q8 · Vector Algebra · OK · PDF page 24

If a unit vector $\vec{a}$ makes angles $\pi/3$ with $\hat{i}$, $\pi/4$ with $\hat{j}$ and $\theta \in (0, \pi)$ with $\hat{k}$, then a value of $\theta$ is :

- **(A)** $\frac{5\pi}{12}$
- **(B)** $\frac{5\pi}{6}$
- **(C)** $\frac{\pi}{4}$
- **(D)** $\frac{2\pi}{3}$ ✅

**Answer:** D

**Solution:**

$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$

$\Rightarrow \frac{1}{4} + \frac{1}{2} + \cos^2\gamma = 1$

$\Rightarrow \cos^2\gamma = 1 - \frac{3}{4} = \frac{1}{4}$

$\Rightarrow \cos\gamma = \pm\frac{1}{2}$

$\Rightarrow \gamma = \frac{\pi}{3}$ or $\frac{2\pi}{3}$


---

## Q9 · Conic Sections · OK · PDF page 24

The area (in sq. units) of the smaller of the two circles that touch the parabola, $y^2 = 4x$ at the point $(1, 2)$ and the x-axis is :

- **(A)** $4\pi(2 - \sqrt{2})$
- **(B)** $8\pi(3 - 2\sqrt{2})$ ✅
- **(C)** $4\pi(3 + \sqrt{2})$
- **(D)** $8\pi(2 - \sqrt{2})$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-09-s2-mat-q9/1.png" alt="parabola y squared equals 4x with the tangent y = x + 1 at P(1, 2); the normal x + y - 3 = 0 through P meets the x-axis at (3 - r, 0); a circle of radius r with centre C(3 - r, r) touches the parabola at P and the x-axis">

equation of tangent to the parabola $y^2 = 4x$ at $(1, 2)$ is

$2y = 4\left(\frac{x + 1}{2}\right)$

$\Rightarrow y = x + 1$

equation of normal $y = -x + 3$

Let centre be $c(3 - r, r)$

Now $PC^2 = r^2$

$\Rightarrow (3 - r - 1)^2 + (r - 2)^2 = r^2$

$\Rightarrow 2(2 - r)^2 = r^2$

$\Rightarrow r^2 - 8r + 8 = 0$

$\Rightarrow r = 4 \pm 2\sqrt{2}$

for $r = 4 + 2\sqrt{2}$ $(3 - r \lt 0)$ Not possible

So $r = 4 - 2\sqrt{2}$

Area $= \pi r^2 = \pi(16 + 8 - 16\sqrt{2})$

$= 8\pi(3 - 2\sqrt{2})$


---

## Q10 · Probability · OK · PDF page 25

Two newspapers A and B are published in a city. It is known that 25 % of the city population reads A and 20% reads B while 8% reads both A and B. Further, 30% of those who read A but not B look into advertisements and 40% of those who read B but not A also look into advertisements, while 50% of those who read both A and B look into advertisements. Then the percentage of the population who look into advertisements is :

- **(A)** 13.9 ✅
- **(B)** 13.5
- **(C)** 12.8
- **(D)** 13

**Answer:** A

**Solution:**

Let population $= 100$

$n(A) = 25$

$n(B) = 20$

$n(A \cap B) = 8$

$n(A \cap \overline{B}) = 17$

$n(\overline{A} \cap B) = 12$

<img src="images/jeemain-2019-04-09-s2-mat-q10/1.png" alt="Venn diagram of two overlapping circles A and B inside a rectangle: 17 in A only, 8 in the overlap, 12 in B only">

Now % of the population who look at advertisements

$= \frac{30}{100} \times 17 + \frac{40}{100} \times 12 + \frac{50}{100} \times 8$

$= 13.9$


---

## Q11 · Sequences and Series · OK · PDF page 25

The sum of the series $1 + 2 \times 3 + 3 \times 5 + 4 \times 7 + \ldots$ up to 11th term is :

- **(A)** 946 ✅
- **(B)** 916
- **(C)** 915
- **(D)** 945

**Answer:** A

**Solution:**

$S = 1 + 2 \times 3 + 3 \times 5 + 4 \times 7 + \ldots$ up to 11th terms

nth term of the series is

$T_n = n(2n - 1)$

$\Rightarrow S = \displaystyle\sum_{n=1}^{11} T_n = \sum_{n=1}^{11}(2n^2 - n)$

$\Rightarrow S_n = \frac{2n(n + 1)(2n + 1)}{6} - \frac{n(n + 1)}{2}$

put $n = 11$

$\Rightarrow S_{11} = \frac{2(11)(12)(23)}{6} - \frac{11(12)}{2}$

$\Rightarrow S_{11} = 946$


---

## Q12 · Continuity and Differentiability · OK · PDF page 26

If the function $f(x) = \begin{cases} a|\pi - x| + 1, & x \le 5 \\ b|x - \pi| + 3, & x \gt 5 \end{cases}$ is continuous at $x = 5$, then value of $a - b$

- **(A)** $\frac{2}{\pi + 5}$
- **(B)** $\frac{-2}{\pi + 5}$
- **(C)** $\frac{2}{\pi - 5}$
- **(D)** $\frac{2}{5 - \pi}$ ✅

**Answer:** D

> ⚠️ The solution's working is loose: it uses |pi - x| for both branches, writes -b(pi - 5) + 3 for the right-hand limit, and has the sign of the a-term inconsistent. The final answer 2/(5 - pi) is correct.

**Solution:**

$f(x) = \begin{cases} a|\pi - x| + 1, & x \lt 5 \\ b|\pi - x| + 3, & x \gt 5 \end{cases}$

continuous at $x = 5$

$\therefore$ L.H.L $=$ R.H.L $= f(5)$

$\Rightarrow b|\pi - 5| + 3 = a|\pi - 5| + 1$

$\Rightarrow -b(\pi - 5) + 3 = -a(5 - \pi) + 1$

$\Rightarrow (a - b)(\pi - 5) = -2$

$\Rightarrow a - b = \frac{-2}{\pi - 5} = \frac{2}{5 - \pi}$


---

## Q13 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let $z \in C$ be such that $|z| \lt 1$. If $\omega = \frac{5 + 3z}{5(1 - z)}$ then :

- **(A)** $4\,\mathrm{Im}(\omega) \gt 5$
- **(B)** $5\,\mathrm{Re}(\omega) \gt 1$ ✅
- **(C)** $5\,\mathrm{Im}(\omega) \lt 1$
- **(D)** $5\,\mathrm{Re}(\omega) \gt 4$

**Answer:** B

> ⚠️ The printed solution has typos (3z written as 32, 3/4 in place of 3/5); corrected here. The answer is not affected.

**Solution:**

$\omega = \frac{5 + 3z}{5(1 - z)}$

$\Rightarrow 5\omega - 5\omega z = 5 + 3z$

$\Rightarrow z = \frac{5\omega - 5}{3 + 5\omega}$

given $|z| \lt 1$

$\Rightarrow \left|\frac{5\omega - 5}{3 + 5\omega}\right| \lt 1$

$\Rightarrow |5\omega - 5| \lt |3 + 5\omega|$

$\Rightarrow |\omega - 1| \lt \left|\frac{3}{5} + \omega\right|$

<img src="images/jeemain-2019-04-09-s2-mat-q13/1.png" alt="complex plane with the vertical line Re(w) = 1/5 drawn to the right of the imaginary axis and the region to its right hatched, marked Re(w) greater than 1/5; the point minus 3/5 is marked on the real axis">

$\therefore \mathrm{Re}(\omega) \gt \frac{1}{5}$


---

## Q14 · Limits and Derivatives · OK · PDF page 27

If $f(x) = [x] - \left[\frac{x}{4}\right]$, $x \in R$, where $[x]$ denotes the greatest integer function, then :

- **(A)** $\displaystyle\lim_{x \to 4^-} f(x)$ exists but $\displaystyle\lim_{x \to 4^+} f(x)$ does not exist.
- **(B)** Both $\displaystyle\lim_{x \to 4^-} f(x)$ and $\displaystyle\lim_{x \to 4^+} f(x)$ exist but are not equal.
- **(C)** $\displaystyle\lim_{x \to 4^+} f(x)$ exists but $\displaystyle\lim_{x \to 4^-} f(x)$ does not exist.
- **(D)** $f$ is continuous at $x = 4$. ✅

**Answer:** D

**Solution:**

$f(x) = [x] - \left[\frac{x}{4}\right]$

$\displaystyle\lim_{x \to 4^+} f(x) = \lim_{x \to 4^+}\left\{[x] - \left[\frac{x}{4}\right]\right\} = 4 - 1 = 3$

$\displaystyle\lim_{x \to 4^-} f(x) = \lim_{x \to 4^-}\left\{[x] - \left[\frac{x}{4}\right]\right\} = 3 - 0 = 3$

$f(4) = 3$

$\therefore$ continuous at $x = 4$


---

## Q15 · Straight Lines · OK · PDF page 27

A rectangle is inscribed in a circle with a diameter lying along the line $3y = x + 7$. If the two adjacent vertices of the rectangle are $(-8, 5)$ and $(6, 5)$, then the area of the rectangle (in sq. units) is :

- **(A)** 98
- **(B)** 56
- **(C)** 72
- **(D)** 84 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-04-09-s2-mat-q15/1.png" alt="rectangle ABCD inscribed in a circle, with A(-8, 5) and B(6, 5) at the bottom, D top left and C(6, K) top right; the line 3y = x + 7 is a diameter passing through the centre and the diagonals AC and BD are drawn">

Let vertex C be $(6, K)$, then centre of circle $\left(-1, \frac{5 + K}{2}\right)$ lies on diameter $3y = x + 7$

$\Rightarrow 3\left(\frac{5 + K}{2}\right) = -1 + 7$

$\Rightarrow K = -1$

So $AB = 14$ and $BC = 6$

Area $= 14 \times 6 = 84$


---

## Q16 · Relations and Functions · OK · PDF page 27

The domain of the definition of the function $f(x) = \frac{1}{4 - x^2} + \log_{10}(x^3 - x)$ is :

- **(A)** $(1, 2) \cup (2, \infty)$
- **(B)** $(-2, -1) \cup (-1, 0) \cup (2, \infty)$
- **(C)** $(-1, 0) \cup (1, 2) \cup (2, \infty)$ ✅
- **(D)** $(-1, 0) \cup (1, 2) \cup (3, \infty)$

**Answer:** C

**Solution:**

$f(x) = \frac{1}{4 - x^2} + \log_{10}(x^3 - x)$

Let $f_1 = \frac{1}{4 - x^2}$ and $f_2 = \log_{10}(x^3 - x)$

$\Rightarrow 4 - x^2 \ne 0$, so $x \ne \pm 2$

$x^3 - x \gt 0 \Rightarrow x(x - 1)(x + 1) \gt 0$

the sign scheme of $x(x - 1)(x + 1)$ with critical points $-1, 0, 1$ is $-, +, -, +$ from left to right, so $x \in (-1, 0) \cup (1, \infty)$

$x \in (-1, 0) \cup (1, \infty) - \{2\}$

$x \in (-1, 0) \cup (1, 2) \cup (2, \infty)$


---

## Q17 · Trigonometric Functions · OK · PDF page 28

Two poles standing on a horizontal ground are of heights 5 m and 10 m respectively. The line joining their tops makes and angle of $15^\circ$ with the ground. Then the distance (in m) between the poles, is :

- **(A)** $10(\sqrt{3} - 1)$
- **(B)** $5(2 + \sqrt{3})$ ✅
- **(C)** $5(\sqrt{3} + 1)$
- **(D)** $\frac{5}{2}(2 + \sqrt{3})$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-09-s2-mat-q17/1.png" alt="two vertical poles AE (height 5) and BD (height 10) on level ground ED with distance x between them; the line AB from the top of the shorter pole to the top of the taller makes an angle of 15 degrees with the horizontal AC, and BC is 5">

in $\Delta ABC \Rightarrow \tan 15^\circ = \frac{5}{x}$

$\Rightarrow 2 - \sqrt{3} = \frac{5}{x}$

$\Rightarrow x = 5(2 + \sqrt{3})$


---

## Q18 · Complex Numbers and Quadratic Equations · NEEDS_REVIEW · PDF page 28

If m is chosen in the quadratic equation $(m^2 + 1)x^2 - 3x - (m^2 + 1)^2 = 0$ such that the sum of its roots is greatest, then the absolute difference of the cubes of its roots is :

- **(A)** $8\sqrt{3}$
- **(B)** $4\sqrt{3}$
- **(C)** $10\sqrt{5}$
- **(D)** $8\sqrt{5}$ ✅

**Answer:** D

> ⚠️ The question as printed has the constant term -(m^2 + 1)^2, which gives product of roots -1 and |a^3 - b^3| = 10 sqrt(13), not among the options. The solution instead works with a constant term (m + 1)^2 (product of roots 1 at m = 0) and reaches 8 sqrt(5), option 4. The question (a sign or the form of the constant term) looks misprinted in the source; the printed question is kept.

**Solution:**

$(m^2 + 1)x^2 - 3x + (m + 1)^2 = 0$

$\Rightarrow \alpha + \beta = \frac{3}{m^2 + 1}$

$\alpha\beta = \frac{(m + 1)^2}{m^2 + 1}$

$\because \alpha + \beta$ is maximum $\therefore m^2 + 1$ is minimum

$\Rightarrow m = 0$

$\therefore \alpha + \beta = 3$ and $\alpha\beta = 1$

$|\alpha^3 - \beta^3| = |(\alpha - \beta)(\alpha^2 + \alpha\beta + \beta^2)|$

$= \left|\sqrt{(\alpha + \beta)^2 - 4\alpha\beta}\,\{(\alpha + \beta)^2 - \alpha\beta\}\right|$

$= \left|\sqrt{9 - 4}\,(9 - 1)\right|$

$= 8\sqrt{5}$


---

## Q19 · Integrals · OK · PDF page 29

The value of the integral $\displaystyle\int_0^1 x\cot^{-1}(1 - x^2 + x^4)\,dx$ is :

- **(A)** $\frac{\pi}{4} - \frac{1}{2}\log_e 2$ ✅
- **(B)** $\frac{\pi}{2} - \log_e 2$
- **(C)** $\frac{\pi}{4} - \log_e 2$
- **(D)** $\frac{\pi}{2} - \frac{1}{2}\log_e 2$

**Answer:** A

**Solution:**

$I = \displaystyle\int_0^1 x\cot^{-1}(1 - x^2 + x^4)\,dx$

$I = \displaystyle\int_0^1 x\tan^{-1}\left(\frac{1}{1 - x^2 + x^4}\right)dx$

$I = \displaystyle\int_0^1 x\tan^{-1}\left\lbrace \frac{x^2 - (x^2 - 1)}{1 + x^2(x^2 - 1)}\right\rbrace dx$

$I = \displaystyle\int_0^1 x\{\tan^{-1}x^2 - \tan^{-1}(x^2 - 1)\}dx$

let $x^2 = t \Rightarrow 2x\,dx = dt$

$I = \frac{1}{2}\displaystyle\int_0^1 \{\tan^{-1}t - \tan^{-1}(t - 1)\}dt$

$= \frac{1}{2}\displaystyle\int_0^1 \tan^{-1}t\,dt - \frac{1}{2}\int_0^1 \tan^{-1}(t - 1)\,dt$

$= \frac{1}{2}\displaystyle\int_0^1 \tan^{-1}t\,dt - \frac{1}{2}\int_0^1 \tan^{-1}(-t)\,dt$

$= \frac{1}{2}\displaystyle\int_0^1 \tan^{-1}t\,dt + \frac{1}{2}\int_0^1 \tan^{-1}(t)\,dt$

$= \displaystyle\int_0^1 \tan^{-1}(t)\,dt$

$= \left(t \cdot \tan^{-1}t\right)_0^1 - \displaystyle\int_0^1 \frac{t}{1 + t^2}\,dt$

$= \left(\frac{\pi}{4}\right) - \frac{1}{2}\left[\log(1 + t^2)\right]_0^1$

$= \frac{\pi}{4} - \frac{1}{2}\log_e 2$


---

## Q20 · Three Dimensional Geometry · OK · PDF page 29

Let P be the plane, which contains the line of intersection of the planes, $x + y + z - 6 = 0$ and $2x + 3y + z + 5 = 0$ and it is perpendicular to the xy-plane. Then the distance of the point $(0, 0, 256)$ from P is equal to :

- **(A)** $205\sqrt{5}$
- **(B)** $11/\sqrt{5}$ ✅
- **(C)** $63\sqrt{5}$
- **(D)** $17/\sqrt{5}$

**Answer:** B

**Solution:**

Equation of plane $P_1 + \lambda P_2 = 0$

$(x + y + z - 6) + \lambda(2x + 3y + z + 5) = 0$

$\Rightarrow x(1 + 2\lambda) + y(1 + 3\lambda) + z(1 + \lambda) - 6 + 5\lambda = 0$

This plane is $\perp$ to xy-plane

$\therefore 1 + \lambda = 0 \Rightarrow \lambda = -1$

So, equation of plane

$-x - 2y - 11 = 0$

$\Rightarrow x + 2y + 11 = 0$

distance of the point $(0, 0, 256)$ from this plane

$= \left|\frac{0 + 0 + 11}{\sqrt{1 + 4}}\right| = \frac{11}{\sqrt{5}}$


---

## Q21 · Binomial Theorem · OK · PDF page 30

If some three coefficients in the binomial expansion of $(x + 1)^n$ in powers of x are in the ratio 2 : 15 : 70, then the average of these three coefficients is :

- **(A)** 232 ✅
- **(B)** 964
- **(C)** 625
- **(D)** 227

**Answer:** A

**Solution:**

given : $\frac{{}^nC_{r-1}}{{}^nC_r} = \frac{2}{15} \Rightarrow \frac{r}{n - r + 1} = \frac{2}{15}$

$\Rightarrow 15r = 2n - 2r + 2$

$\Rightarrow 17r = 2n + 2$ ......(1)

also given $\frac{{}^nC_r}{{}^nC_{r+1}} = \frac{15}{70} \Rightarrow \frac{r + 1}{n - r} = \frac{3}{14}$

$\Rightarrow 3n - 3r = 14r + 14$

$\Rightarrow 17r = 3n - 14$ ......(2)

Solving (1) and (2)

$n = 16,\ r = 2$

average of coefficient $= \frac{{}^{16}C_1 + {}^{16}C_2 + {}^{16}C_3}{3}$

$= \frac{16 + 120 + 560}{3}$

$= 232$


---

## Q22 · Application of Derivatives · OK · PDF page 30

A water tank has the shape of an inverted right circular cone, whose semi-vertical angle is $\tan^{-1}\left(\frac{1}{2}\right)$. Water is poured into it at a constant rate of 5 cubic meter per minute. Then the rate (in m/min.), at which the level of water is rising at the instant when the depth of water in the tank is 10 m; is :

- **(A)** $1/5\pi$ ✅
- **(B)** $1/10\pi$
- **(C)** $1/15\pi$
- **(D)** $2/\pi$

**Answer:** A

**Solution:**

given $\theta = \tan^{-1}\left(\frac{1}{2}\right)$

<img src="images/jeemain-2019-04-09-s2-mat-q22/1.png" alt="inverted cone with its vertex at the bottom; the water surface has radius r at height h = 10 m above the vertex, and the semi-vertical angle theta is marked at the vertex">

$\Rightarrow \tan\theta = \frac{1}{2} = \frac{r}{h}$

$\Rightarrow r = \frac{h}{2}$

$v = \frac{1}{3}\pi r^2 h$

$v = \frac{1}{3}\pi\frac{h^3}{4}$

$\frac{dv}{dt} = \frac{\pi}{12}(3h^2)\frac{dh}{dt}$

$5 = \frac{\pi}{4}(100)\frac{dh}{dt} \Rightarrow \frac{dh}{dt} = \frac{1}{5\pi}$


---

## Q23 · Trigonometric Functions · OK · PDF page 31

The value of $\sin 10^\circ \sin 30^\circ \sin 50^\circ \sin 70^\circ$ is :

- **(A)** $\frac{1}{16}$ ✅
- **(B)** $\frac{1}{36}$
- **(C)** $\frac{1}{18}$
- **(D)** $\frac{1}{32}$

**Answer:** A

**Solution:**

$= \sin 10^\circ \sin 30^\circ \sin 50^\circ \sin 70^\circ$

$= \sin 30^\circ\{\sin 10^\circ \sin(60^\circ - 10^\circ)\sin(60^\circ + 10^\circ)\}$

$= \sin 30^\circ\left\{\frac{1}{4}\sin 3(10)^\circ\right\}$

$= \frac{1}{2}\left(\frac{1}{4} \times \frac{1}{2}\right)$

$= \frac{1}{16}$


---

## Q24 · Sets · OK · PDF page 31

If $p \Rightarrow (q \vee r)$ is false, then the truth values of p, q, r are respectively :

- **(A)** F, F, F
- **(B)** T, F, F ✅
- **(C)** F, T, T
- **(D)** T, T, F

**Answer:** B

**Solution:**

$p \Rightarrow (q \vee r)$ is false.

$(\because T \Rightarrow F = F)$

So, $p = T$, $q = F$ and $r = F$


---

## Q25 · Three Dimensional Geometry · OK · PDF page 31

The vertices B and C of $\Delta ABC$ lie on the line, $\frac{x + 2}{3} = \frac{y - 1}{0} = \frac{z}{4}$ such that $BC = 5$ units. Then the area (in sq. units) of this triangle, given that the point $A(1, -1, 2)$, is :

- **(A)** $5\sqrt{17}$
- **(B)** $\sqrt{34}$ ✅
- **(C)** $2\sqrt{34}$
- **(D)** 6

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-09-s2-mat-q25/1.png" alt="triangle ABC with apex A(1, -1, 2) above the base BC lying on the line (x + 2)/3 = (y - 1)/0 = z/4; D is the foot of the perpendicular from A between B and C, and BC = 5">

Let any point on the given line be $D(3\lambda - 2, 1, 4\lambda)$

Now $AD \perp BC$

D.R. of $BC \Rightarrow a_1 = 3,\ b_1 = 0,\ c_1 = 4$

D.R. of $AD \Rightarrow a_2 = 3\lambda - 3,\ b_2 = 2,\ c_2 = 4\lambda - 2$

$\Rightarrow a_1a_2 + b_1b_2 + c_1c_2 = 0$

$\Rightarrow 3(3\lambda - 3) + 0 + 4(4\lambda - 2) = 0$

$\Rightarrow 25\lambda = 17$

$\Rightarrow \lambda = \frac{17}{25}$

coordinates of point $D\left(\frac{1}{25}, 1, \frac{68}{25}\right)$

$AD = \sqrt{\frac{576}{625} + 4 + \frac{324}{25}} = \frac{2}{5}\sqrt{34}$

Area of $\Delta ABC = \frac{1}{2} \times BC \times AD$

$= \frac{1}{2} \times 5 \times \frac{2}{5}\sqrt{34}$

$= \sqrt{34}$


---

## Q26 · Differential Equations · OK · PDF page 32

If $\cos x\frac{dy}{dx} - y\sin x = 6x$, $\left(0 \lt x \lt \frac{\pi}{2}\right)$ and $y\left(\frac{\pi}{3}\right) = 0$, then $y\left(\frac{\pi}{6}\right)$ is equal to :

- **(A)** $-\frac{\pi^2}{4\sqrt{3}}$
- **(B)** $-\frac{\pi^2}{2}$
- **(C)** $\frac{\pi^2}{2\sqrt{3}}$
- **(D)** $-\frac{\pi^2}{2\sqrt{3}}$ ✅

**Answer:** D

**Solution:**

$\cos x\frac{dy}{dx} - y\sin x = 6x$

$\Rightarrow \frac{dy}{dx} - y\tan x = 6x\sec x$

I.F $= e^{-\int \tan x\,dx} = e^{-\log_e \sec x} = \frac{1}{\sec x}$

$\therefore$ solution of equation

$\Rightarrow y \cdot \frac{1}{\sec x} = \displaystyle\int 6x\sec x \cdot \frac{1}{\sec x}\,dx$

$\Rightarrow \frac{y}{\sec x} = 3x^2 + c$ ........(1)

given $y\left(\frac{\pi}{3}\right) = 0$

So, $0 = \frac{3\pi^2}{9} + C$

$\Rightarrow C = -\frac{\pi^2}{3}$

Now from (1)

$\Rightarrow \frac{y}{\sec x} = 3x^2 - \frac{\pi^2}{3}$

at $x = \frac{\pi}{6}$

$\Rightarrow \frac{\sqrt{3}y}{2} = \frac{3\pi^2}{36} - \frac{\pi^2}{3}$

$\Rightarrow y = -\frac{\pi^2}{2\sqrt{3}}$


---

## Q27 · Sequences and Series · OK · PDF page 33

If the sum and product of the first three terms in an A.P. are 33 and 1155, respectively, then a value of its 11th term is :

- **(A)** $-25$ ✅
- **(B)** $-35$
- **(C)** $-36$
- **(D)** 25

**Answer:** A

**Solution:**

Let the three numbers in A.P. be $a - d,\ a,\ a + d$

given that : $a - d + a + a + d = 33$

$\Rightarrow a = 11$

and $(a - d)(a)(a + d) = 1155$

$\Rightarrow a(a^2 - d^2) = 1155$

$\Rightarrow 11(121 - d^2) = 1155$

$\Rightarrow d^2 = 16$

$\Rightarrow d = \pm 4$

If $d = 4$ then first term $a - d = 7$

If $d = -4$ then first term $a - d = 15$

$T_{11} = 7 + 10(4) = 47$

or $T_{11} = 15 + 10(-4) = -25$


---

## Q28 · Statistics · OK · PDF page 33

The mean and the median of the following ten numbers in increasing order 10, 22, 26, 29, 34, x, 42, 67, 70, y are 42 and 35 respectively, then $\frac{y}{x}$ is equal to :

- **(A)** 7/2
- **(B)** 9/4
- **(C)** 8/3
- **(D)** 7/3 ✅

**Answer:** D

**Solution:**

mean $= 42$

$\Rightarrow \frac{10 + 22 + 26 + 29 + 34 + x + 42 + 67 + 70 + y}{10} = 42$

$\Rightarrow 420 = 300 + x + y$

$\Rightarrow x + y = 120$ ......(1)

and median $= 35$

$\Rightarrow \frac{34 + x}{2} = 35$

$\Rightarrow x = 36$

From (1) $y = 84$

$\frac{y}{x} = \frac{84}{36} = \frac{7}{3}$


---

## Q29 · Straight Lines · OK · PDF page 33

If the two lines $x + (a - 1)y = 1$ and $2x + a^2y = 1$ $(a \in R - \{0, 1\})$ are perpendicular, then the distance of their point of intersection from the origin is :

- **(A)** $\frac{2}{5}$
- **(B)** $\sqrt{\frac{2}{5}}$ ✅
- **(C)** $\frac{2}{\sqrt{5}}$
- **(D)** $\frac{\sqrt{2}}{5}$

**Answer:** B

> ⚠️ With a = -1 the first line is x - 2y = 1, i.e. x - 2y - 1 = 0, but the solution prints L1 as x - 2y + 1 = 0 and then uses P(1/5, 3/5), which lies on neither printed-correct line; the intersection of the true lines is (3/5, -1/5). The distance from the origin is sqrt(2/5) either way, so the answer is not affected.

**Solution:**

Two lines are perpendicular

$\therefore m_1m_2 = -1$

$\Rightarrow \left(\frac{-1}{a - 1}\right)\left(\frac{-2}{a^2}\right) = -1$

$\Rightarrow a^3 - a^2 + 2 = 0$

$\Rightarrow (a + 1)(a^2 - 2a + 2) = 0$

$\therefore a = -1$

so lines are $L_1 : x - 2y + 1 = 0$

$L_2 : 2x + y - 1 = 0$

Solving these equations we get point of intersection $P\left(\frac{1}{5}, \frac{3}{5}\right)$

Now distance of P from origin

$OP = \sqrt{\frac{1}{25} + \frac{9}{25}} = \sqrt{\frac{2}{5}}$


---

## Q30 · Application of Integrals · OK · PDF page 34

The area (in sq. units) of the region $A = \left\{(x, y) : \frac{y^2}{2} \le x \le y + 4\right\}$ is :

- **(A)** 18 ✅
- **(B)** 30
- **(C)** $\frac{53}{3}$
- **(D)** 16

**Answer:** A

> ⚠️ The printed antiderivative (y^2/4 + 4y - y^3/3) and its evaluation are wrong; the correct antiderivative is y^2/2 + 4y - y^3/6, which gives 18. The answer 18 is correct.

**Solution:**

<img src="images/jeemain-2019-04-09-s2-mat-q30/1.png" alt="parabola y squared equals 2x opening to the right and the line x - y - 4 = 0 meeting it at (2, -2) and (8, 4); the region between the parabola and the line, above the line's lower intersection, is hatched">

$y^2 = 2x$ .......(1)

and $x - y - 4 = 0$ .......(2)

solving (1) and (2)

$(x - 4)^2 = 2x$

$\Rightarrow x^2 - 10x + 16 = 0$

$\Rightarrow x = 8, 2$ and $y = 4, -2$

$A = \displaystyle\int_{-2}^{4}\left(y + 4 - \frac{y^2}{2}\right)dy$

$A = \left(\frac{y^2}{4} + 4y - \frac{y^3}{3}\right)_{-2}^{4}$

$A = \left(4 + 16 - \frac{64}{6}\right) - \left(1 - 8 + \frac{8}{6}\right) = 18$
