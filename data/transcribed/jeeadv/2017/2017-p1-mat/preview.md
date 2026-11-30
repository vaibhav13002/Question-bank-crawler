# JEE Advanced 2017 Paper 1 · Maths

18 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2017/paper1/2017_1.pdf`


---

## Q37 · Conic Sections · OK · PDF page 24

If $2x - y + 1 = 0$ is a tangent to the hyperbola $\frac{x^2}{a^2} - \frac{y^2}{16} = 1$, then which of the following CANNOT be sides of a right angled triangle?

- **(A)** $a, 4, 1$ ✅
- **(B)** $a, 4, 2$ ✅
- **(C)** $2a, 8, 1$ ✅
- **(D)** $2a, 4, 1$

**Answer:** A, B, C

**Solution:**

$y = 2x + 1$ is tangent to $\frac{x^2}{a^2} - \frac{y^2}{16} = 1$.

$c^2 = a^2m^2 - b^2 \Rightarrow 1 = 4a^2 - 16 \Rightarrow a^2 = \frac{17}{4}$.

[check if $p^2 = q^2 + r^2$]


---

## Q38 · Conic Sections · OK · PDF page 24

If a chord, which is not a tangent, of the parabola $y^2 = 16x$ has the equation $2x + y = p$, and midpoint $(h, k)$, then which of the following is(are) possible value(s) of $p$, $h$ and $k$?

- **(A)** $p = -2, h = 2, k = -4$
- **(B)** $p = -1, h = 1, k = -3$
- **(C)** $p = 2, h = 3, k = -4$ ✅
- **(D)** $p = 5, h = 4, k = -3$

**Answer:** C

**Solution:**

Chord with midpoint $(h, k)$: $8x - ky + (k^2 - 8h) = 0$.

$2x + y - p = 0$

Comparing coefficients of $x$, $y$ and the constant term, we get $4 = -k = \frac{k^2 - 8h}{-p}$.

$k = -4$

$16 - 8h = -4p$

$4 - 2h = -p \Rightarrow p = 2h - 4$


---

## Q39 · Continuity and Differentiability · BONUS · PDF page 25

Let $[x]$ be the greatest integer less than or equals to $x$. Then, at which of the following point(s) the function $f(x) = x\cos(\pi(x + [x]))$ is discontinuous?

- **(A)** $x = -1$ ✅
- **(B)** $x = 0$ ✅
- **(C)** $x = 1$ ✅
- **(D)** $x = 2$ ✅

**Answer:** A, B, C, D

> ⚠️ The official answer page says: due to a printing inconsistency in this question in Code 1 of Paper 1 (and the corresponding question in all other codes), +4 marks are awarded to all candidates. All options are therefore listed as correct.

**Solution:**

*No solution in the source.*


---

## Q40 · Continuity and Differentiability · OK · PDF page 25

Let $f: \mathbb{R} \to (0, 1)$ be a continuous function. Then, which of the following function(s) has(have) the value zero at some point in the interval $(0, 1)$?

- **(A)** $x^9 - f(x)$ ✅
- **(B)** $x - \int_0^{\frac{\pi}{2} - x} f(t)\cos t\, dt$ ✅
- **(C)** $e^x - \int_0^x f(t)\sin t\, dt$
- **(D)** $f(x) + \int_0^{\frac{\pi}{2}} f(t)\sin t\, dt$

**Answer:** A, B

**Solution:**

$e^x \in (1, e)$ for $x \in (0, 1)$ and $0 < \int_0^x f(t)\sin t\, dt < 1$ in $(0, 1)$ $\Rightarrow$ $e^x - \int_0^x f(t)\sin t\, dt$ is never zero, so option C is wrong.

$f(x) + \int_0^{\pi/2} f(t)\sin t\, dt > 0 \Rightarrow$ option D is wrong.

Let $g(x) = x - \int_0^{\frac{\pi}{2} - x} f(t)\cos t\, dt$. $g(0) = -\int_0^{\pi/2} f(t)\cos t\, dt < 0$ and $g(1) = 1 - \int_0^{\frac{\pi}{2} - 1} f(t)\cos t\, dt > 0 \Rightarrow$ option B is correct.

Let $h(x) = x^9 - f(x)$. $h(0) = -f(0) < 0$ and $h(1) = 1 - f(1) > 0 \Rightarrow$ option A is correct.


---

## Q41 · Matrices · OK · PDF page 25

Which of the following is(are) NOT the square of a $3 \times 3$ matrix with real entries?

- **(A)** $\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$
- **(B)** $\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$ ✅
- **(C)** $\begin{bmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$
- **(D)** $\begin{bmatrix} -1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$ ✅

**Answer:** B, D

**Solution:**

$A = B^2 \Rightarrow |A| = |B|^2 =$ positive.

For $\mathrm{diag}(1, 1, -1)$: $|A| = 1 \cdot 1 \cdot (-1) =$ negative, so matrix $B$ cannot be possible.

For $\mathrm{diag}(1, -1, -1)$: $|A| = 1$, positive, so matrix $B$ can be possible. Example: $\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & -1 \\ 0 & 2 & -1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & -1 \\ 0 & 2 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$.

For $-I$: $|A| = -1$, negative, so matrix $B$ cannot be possible.

For $I$: $|A| = 1$, positive, and $B$ can be $I$.


---

## Q42 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let $a, b, x$ and $y$ be real numbers such that $a - b = 1$ and $y \neq 0$. If the complex number $z = x + iy$ satisfies $\mathrm{Im}\left(\frac{az + b}{z + 1}\right) = y$, then which of the following is(are) possible value(s) of $x$?

- **(A)** $-1 + \sqrt{1 - y^2}$ ✅
- **(B)** $-1 - \sqrt{1 - y^2}$ ✅
- **(C)** $1 + \sqrt{1 + y^2}$
- **(D)** $1 - \sqrt{1 + y^2}$

**Answer:** A, B

**Solution:**

$\frac{a(x + iy) + b}{x + iy + 1} = \frac{ax + b + iay}{x + 1 + iy} \times \frac{(x + 1) - iy}{(x + 1) - iy} = \frac{(ax + b)(x + 1) + ay^2}{(x + 1)^2 + y^2} + \frac{i\,(ay(x + 1) - y(ax + b))}{(x + 1)^2 + y^2}$

$\Rightarrow \frac{ay(x + 1) - y(ax + b)}{(x + 1)^2 + y^2} = y \Rightarrow \frac{ay - by}{(x + 1)^2 + y^2} = y$ $(\because a - b = 1,\ y \neq 0)$

$\Rightarrow (x + 1)^2 + y^2 = 1 \Rightarrow x + 1 = \pm\sqrt{1 - y^2} \Rightarrow x = -1 \pm \sqrt{1 - y^2}$


---

## Q43 · Probability · OK · PDF page 26

Let $X$ and $Y$ be two events such that $P(X) = \frac{1}{3}$, $P(X|Y) = \frac{1}{2}$ and $P(Y|X) = \frac{2}{5}$. Then

- **(A)** $P(Y) = \frac{4}{15}$ ✅
- **(B)** $P(X'|Y) = \frac{1}{2}$ ✅
- **(C)** $P(X \cap Y) = \frac{1}{5}$
- **(D)** $P(X \cup Y) = \frac{2}{5}$

**Answer:** A, B

**Solution:**

$\frac{P(X \cap Y)}{P(Y)} = \frac{1}{2}$

$\frac{P(Y \cap X)}{P(X)} = \frac{2}{5}$

$P(X \cap Y) = \frac{P(Y)}{2} = \frac{2}{5}P(X) = \frac{2}{5} \cdot \frac{1}{3} = \frac{2}{15} \Rightarrow P(Y) = \frac{4}{15}$

$\frac{P(\bar{X} \cap Y)}{P(Y)} = \frac{P(Y) - P(X \cap Y)}{P(Y)} = \frac{\frac{4}{15} - \frac{2}{15}}{\frac{4}{15}} = \frac{2}{4} = \frac{1}{2}$

$P(X \cup Y) = P(X) + P(Y) - P(X \cap Y) = \frac{1}{3} + \frac{4}{15} - \frac{2}{15} = \frac{7}{15}$


---

## Q44 · Conic Sections · OK · PDF page 27

For how many values of $p$, the circle $x^2 + y^2 + 2x + 4y - p = 0$ and the coordinate axes have exactly three common points?


**Answer:** 2 (± 0)

**Solution:**

<b>Case I</b> Passing through origin $\Rightarrow p = 0$

<img src="images/jeeadv-2017-p1-mat-q44/1.png" alt="a circle passing through the origin O and cutting both axes">

<b>Case II</b> Touches y-axis and cuts x-axis

<img src="images/jeeadv-2017-p1-mat-q44/2.png" alt="a circle touching the y-axis and cutting the x-axis">

$f^2 - c = 0$ and $g^2 - c > 0$

$4 + p = 0$, $1 + p > 0$

$p = -4$. Not possible

<b>Case III</b> Touches x-axis and cuts y-axis

<img src="images/jeeadv-2017-p1-mat-q44/3.png" alt="a circle touching the x-axis and cutting the y-axis">

$f^2 - c > 0$ and $g^2 - c = 0$

$4 + p > 0$, $1 + p = 0$

So two values of $p$ are possible.


---

## Q45 · Integrals · OK · PDF page 27

Let $f: \mathbb{R} \to \mathbb{R}$ be a differentiable function such that $f(0) = 0$, $f\left(\frac{\pi}{2}\right) = 3$ and $f'(0) = 1$. If


$$
g(x) = \int_x^{\frac{\pi}{2}} [f'(t)\,\mathrm{cosec}\,t - \cot t\ \mathrm{cosec}\,t\ f(t)]\, dt
$$


for $x \in \left(0, \frac{\pi}{2}\right]$, then $\lim_{x \to 0} g(x) =$


**Answer:** 2 (± 0)

**Solution:**

$g(x) = \int_x^{\pi/2} \frac{d}{dt}\left(f(t)\,\mathrm{cosec}\,t\right) dt$

$g(x) = f\left(\frac{\pi}{2}\right)\mathrm{cosec}\left(\frac{\pi}{2}\right) - f(x)\,\mathrm{cosec}\,x$

$g(x) = 3 - f(x)\,\mathrm{cosec}\,x$

$g(x) = 3 - \frac{f(x)}{\sin x}$

$\lim_{x \to 0} g(x) = 3 - \lim_{x \to 0}\frac{f(x)}{\sin x} = 3 - \lim_{x \to 0}\frac{f'(x)}{\cos x} = 3 - \frac{1}{1} = 2$


---

## Q46 · Determinants · OK · PDF page 28

For a real number $\alpha$, if the system


$$
\begin{bmatrix} 1 & \alpha & \alpha^2 \\ \alpha & 1 & \alpha \\ \alpha^2 & \alpha & 1 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \\ 1 \end{bmatrix}
$$


of linear equations, has infinitely many solutions, then $1 + \alpha + \alpha^2 =$


**Answer:** 1 (± 0)

**Solution:**

$D = 0$

$\begin{vmatrix} 1 & \alpha & \alpha^2 \\ \alpha & 1 & \alpha \\ \alpha^2 & \alpha & 1 \end{vmatrix} = 0$

$\begin{vmatrix} 1 + \alpha + \alpha^2 & 2\alpha + 1 & \alpha^2 + \alpha + 1 \\ \alpha & 1 & \alpha \\ \alpha^2 & \alpha & 1 \end{vmatrix} = 0$

$\begin{vmatrix} 1 + \alpha + \alpha^2 & 2\alpha + 1 & 0 \\ \alpha & 1 & 0 \\ \alpha^2 & \alpha & 1 - \alpha^2 \end{vmatrix} = 0 \Rightarrow (1 - \alpha^2)(1 + \alpha + \alpha^2 - 2\alpha^2 - \alpha) = 0 \Rightarrow (1 - \alpha^2)^2 = 0$

$\alpha = -1$ or $1$

for $\alpha = 1$, the system of linear equations has no solution

$\therefore \alpha = -1$, so $1 + \alpha + \alpha^2 = 1$


---

## Q47 · Permutations and Combinations · OK · PDF page 28

Words of length 10 are formed using the letters A, B, C, D, E, F, G, H, I, J. Let $x$ be the number of such words where no letter is repeated; and let $y$ be the number of such words where exactly one letter is repeated twice and no other letter is repeated. Then, $\frac{y}{9x} =$


**Answer:** 5 (± 0)

**Solution:**

$x = 10!$

$y = {}^{10}C_1 \cdot {}^{10}C_2 \cdot 8! \cdot {}^9C_8$

$\frac{y}{9x} = \frac{{}^{10}C_1 \cdot {}^{10}C_2 \cdot 8! \times 9}{9 \times 10!} = \frac{10! \times 45}{9 \times 10!} = 5$


---

## Q48 · Sequences and Series · OK · PDF page 28

The sides of a right angled triangle are in arithmetic progression. If the triangle has area 24, then what is the length of its smallest side?


**Answer:** 6 (± 0)

**Solution:**

Let the sides be $a$, $a + d$, $a + 2d$.

$\frac{1}{2}a(a + d) = 24 \Rightarrow a(a + d) = 48$ ........(1)

$a^2 + (a + d)^2 = (a + 2d)^2 \Rightarrow 3d^2 + 2ad - a^2 = 0 \Rightarrow (3d - a)(a + d) = 0$

$\Rightarrow 3d = a$ $(\because a + d \neq 0)$

$\Rightarrow d = 2,\ a = 6$

so smallest side = 6


---

## Q49 · Conic Sections · OK · PDF page 30

Answer Q.49, Q.50 and Q.51 by appropriately matching the information given in the three columns of the following table.

Columns 1, 2 and 3 contain conics, equations of tangents to the conics and points of contact, respectively.<table><tr><th>Column 1</th><th>Column 2</th><th>Column 3</th></tr><tr><td>(I) $x^2 + y^2 = a^2$</td><td>(i) $my = m^2x + a$</td><td>(P) $\left(\frac{a}{m^2}, \frac{2a}{m}\right)$</td></tr><tr><td>(II) $x^2 + a^2y^2 = a^2$</td><td>(ii) $y = mx + a\sqrt{m^2 + 1}$</td><td>(Q) $\left(\frac{-ma}{\sqrt{m^2 + 1}}, \frac{a}{\sqrt{m^2 + 1}}\right)$</td></tr><tr><td>(III) $y^2 = 4ax$</td><td>(iii) $y = mx + \sqrt{a^2m^2 - 1}$</td><td>(R) $\left(\frac{-a^2m}{\sqrt{a^2m^2 + 1}}, \frac{1}{\sqrt{a^2m^2 + 1}}\right)$</td></tr><tr><td>(IV) $x^2 - a^2y^2 = a^2$</td><td>(iv) $y = mx + \sqrt{a^2m^2 + 1}$</td><td>(S) $\left(\frac{-a^2m}{\sqrt{a^2m^2 - 1}}, \frac{-1}{\sqrt{a^2m^2 - 1}}\right)$</td></tr></table>

For $a = \sqrt{2}$, if a tangent is drawn to a suitable conic (Column 1) at the point of contact $(-1, 1)$, then which of the following options is the only CORRECT combination for obtaining its equation?

- **(A)** (I) (i) (P)
- **(B)** (I) (ii) (Q) ✅
- **(C)** (II) (ii) (Q)
- **(D)** (III) (i) (P)

**Answer:** B

**Solution:**

For $a = \sqrt{2}$, the equation of the circle is $x^2 + y^2 = 2$.

Equation of tangent at $(-1, 1)$ is $-x + y = 2$.

Point of contact: $\left(\frac{-ma}{\sqrt{m^2 + 1}}, \frac{a}{\sqrt{m^2 + 1}}\right) \Rightarrow \left(\frac{-\sqrt{2}}{\sqrt{2}}, \frac{\sqrt{2}}{\sqrt{2}}\right) \Rightarrow (-1, 1)$


---

## Q50 · Conic Sections · OK · PDF page 30

Answer Q.49, Q.50 and Q.51 by appropriately matching the information given in the three columns of the following table.

Columns 1, 2 and 3 contain conics, equations of tangents to the conics and points of contact, respectively.<table><tr><th>Column 1</th><th>Column 2</th><th>Column 3</th></tr><tr><td>(I) $x^2 + y^2 = a^2$</td><td>(i) $my = m^2x + a$</td><td>(P) $\left(\frac{a}{m^2}, \frac{2a}{m}\right)$</td></tr><tr><td>(II) $x^2 + a^2y^2 = a^2$</td><td>(ii) $y = mx + a\sqrt{m^2 + 1}$</td><td>(Q) $\left(\frac{-ma}{\sqrt{m^2 + 1}}, \frac{a}{\sqrt{m^2 + 1}}\right)$</td></tr><tr><td>(III) $y^2 = 4ax$</td><td>(iii) $y = mx + \sqrt{a^2m^2 - 1}$</td><td>(R) $\left(\frac{-a^2m}{\sqrt{a^2m^2 + 1}}, \frac{1}{\sqrt{a^2m^2 + 1}}\right)$</td></tr><tr><td>(IV) $x^2 - a^2y^2 = a^2$</td><td>(iv) $y = mx + \sqrt{a^2m^2 + 1}$</td><td>(S) $\left(\frac{-a^2m}{\sqrt{a^2m^2 - 1}}, \frac{-1}{\sqrt{a^2m^2 - 1}}\right)$</td></tr></table>

If a tangent to a suitable conic (Column 1) is found to be $y = x + 8$ and its point of contact is $(8, 16)$, then which of the following options is the only CORRECT combination?

- **(A)** (I) (ii) (Q)
- **(B)** (II) (iv) (R)
- **(C)** (III) (i) (P) ✅
- **(D)** (III) (ii) (Q)

**Answer:** C

**Solution:**

The equation of the given tangent is $y = x + 8$.

Satisfying the point $(8, 16)$ in the curve $y^2 = 4ax$ we get $a = 8$.

Now comparing the given tangent with the general tangent to the parabola, $y = mx + \frac{a}{m}$, we get $m = 1$.

Point of contact is $\left(\frac{a}{m^2}, \frac{2a}{m}\right) \Rightarrow (8, 16)$


---

## Q51 · Conic Sections · OK · PDF page 30

Answer Q.49, Q.50 and Q.51 by appropriately matching the information given in the three columns of the following table.

Columns 1, 2 and 3 contain conics, equations of tangents to the conics and points of contact, respectively.<table><tr><th>Column 1</th><th>Column 2</th><th>Column 3</th></tr><tr><td>(I) $x^2 + y^2 = a^2$</td><td>(i) $my = m^2x + a$</td><td>(P) $\left(\frac{a}{m^2}, \frac{2a}{m}\right)$</td></tr><tr><td>(II) $x^2 + a^2y^2 = a^2$</td><td>(ii) $y = mx + a\sqrt{m^2 + 1}$</td><td>(Q) $\left(\frac{-ma}{\sqrt{m^2 + 1}}, \frac{a}{\sqrt{m^2 + 1}}\right)$</td></tr><tr><td>(III) $y^2 = 4ax$</td><td>(iii) $y = mx + \sqrt{a^2m^2 - 1}$</td><td>(R) $\left(\frac{-a^2m}{\sqrt{a^2m^2 + 1}}, \frac{1}{\sqrt{a^2m^2 + 1}}\right)$</td></tr><tr><td>(IV) $x^2 - a^2y^2 = a^2$</td><td>(iv) $y = mx + \sqrt{a^2m^2 + 1}$</td><td>(S) $\left(\frac{-a^2m}{\sqrt{a^2m^2 - 1}}, \frac{-1}{\sqrt{a^2m^2 - 1}}\right)$</td></tr></table>

The tangent to a suitable conic (Column 1) at $\left(\sqrt{3}, \frac{1}{2}\right)$ is found to be $\sqrt{3}x + 2y = 4$, then which of the following options is the only CORRECT combination?

- **(A)** (IV) (iii) (S)
- **(B)** (IV) (iv) (S)
- **(C)** (II) (iii) (R)
- **(D)** (II) (iv) (R) ✅

**Answer:** D

**Solution:**

For the conic $x^2 + y^2 = \frac{13}{4}$, the equation of tangent at $\left(\sqrt{3}, \frac{1}{2}\right)$ is $x\sqrt{3} + \frac{y}{2} = \frac{13}{4}$, so this conic is incorrect.

Satisfying the point $\left(\sqrt{3}, \frac{1}{2}\right)$ in the curve $x^2 + a^2y^2 = a^2$, we get $3 + \frac{a^2}{4} = a^2 \Rightarrow \frac{3a^2}{4} = 3 \Rightarrow a^2 = 4$, so the conic is $x^2 + 4y^2 = 4$.

Equation of tangent at $\left(\sqrt{3}, \frac{1}{2}\right)$ is $\sqrt{3}x + 2y = 4$.


---

## Q52 · Application of Derivatives · OK · PDF page 31

Answer Q.52, Q.53 and Q.54 by appropriately matching the information given in the three columns of the following table.

Let $f(x) = x + \log_e x - x\log_e x$, $x \in (0, \infty)$. Column 1 contains information about zeros of $f(x)$, $f'(x)$ and $f''(x)$. Column 2 contains information about the limiting behavior of $f(x)$, $f'(x)$ and $f''(x)$ at infinity. Column 3 contains information about increasing/decreasing nature of $f(x)$ and $f'(x)$.<table><tr><th>Column 1</th><th>Column 2</th><th>Column 3</th></tr><tr><td>(I) $f(x) = 0$ for some $x \in (1, e^2)$</td><td>(i) $\lim_{x \to \infty} f(x) = 0$</td><td>(P) $f$ is increasing in $(0, 1)$</td></tr><tr><td>(II) $f'(x) = 0$ for some $x \in (1, e)$</td><td>(ii) $\lim_{x \to \infty} f(x) = -\infty$</td><td>(Q) $f$ is decreasing in $(e, e^2)$</td></tr><tr><td>(III) $f'(x) = 0$ for some $x \in (0, 1)$</td><td>(iii) $\lim_{x \to \infty} f'(x) = -\infty$</td><td>(R) $f'$ is increasing in $(0, 1)$</td></tr><tr><td>(IV) $f''(x) = 0$ for some $x \in (1, e)$</td><td>(iv) $\lim_{x \to \infty} f''(x) = 0$</td><td>(S) $f'$ is decreasing in $(e, e^2)$</td></tr></table>

Which of the following options is the only CORRECT combination?

- **(A)** (I) (i) (P)
- **(B)** (II) (ii) (Q) ✅
- **(C)** (III) (iii) (R)
- **(D)** (IV) (iv) (S)

**Answer:** B

**Solution:**

$f(x) = x + \ln x - x\ln x$

$f'(x) = 1 + \frac{1}{x} - \ln x - x\left(\frac{1}{x}\right) = \frac{1}{x} - \ln x$

$f''(x) = -\frac{1}{x^2} - \frac{1}{x} < 0\ \forall x \in (0, \infty)$

$\therefore f'(x)$ is strictly decreasing function for $x \in (0, \infty)$

$\lim_{x \to \infty} f'(x) = -\infty$ and $\lim_{x \to 0^+} f'(x) = \infty$ $\Rightarrow f'(x) = 0$ has only one real root in $(0, \infty)$

$f'(1) = 1 > 0$

$f'(e) = \frac{1}{e} - 1 < 0$

$\therefore f'(x) = 0$ has one root in $(1, e)$

Let $f'(\alpha) = 0$, where $\alpha \in (1, e)$: $f'$ is positive on $(0, \alpha)$ and negative on $(\alpha, \infty)$.

$\therefore f(x)$ is increasing in $(0, \alpha)$ and decreasing in $(\alpha, \infty)$

$f(1) = 1$ and $f(e^2) = e^2 + 2 - 2e^2 = 2 - e^2 < 0$

$\Rightarrow f(x) = 0$ has one root in $(1, e^2)$

From column 1: I and II are correct.

From column 2: ii, iii, and iv are correct.

From column 3: P, Q, S are correct.


---

## Q53 · Application of Derivatives · OK · PDF page 31

Answer Q.52, Q.53 and Q.54 by appropriately matching the information given in the three columns of the following table.

Let $f(x) = x + \log_e x - x\log_e x$, $x \in (0, \infty)$. Column 1 contains information about zeros of $f(x)$, $f'(x)$ and $f''(x)$. Column 2 contains information about the limiting behavior of $f(x)$, $f'(x)$ and $f''(x)$ at infinity. Column 3 contains information about increasing/decreasing nature of $f(x)$ and $f'(x)$.<table><tr><th>Column 1</th><th>Column 2</th><th>Column 3</th></tr><tr><td>(I) $f(x) = 0$ for some $x \in (1, e^2)$</td><td>(i) $\lim_{x \to \infty} f(x) = 0$</td><td>(P) $f$ is increasing in $(0, 1)$</td></tr><tr><td>(II) $f'(x) = 0$ for some $x \in (1, e)$</td><td>(ii) $\lim_{x \to \infty} f(x) = -\infty$</td><td>(Q) $f$ is decreasing in $(e, e^2)$</td></tr><tr><td>(III) $f'(x) = 0$ for some $x \in (0, 1)$</td><td>(iii) $\lim_{x \to \infty} f'(x) = -\infty$</td><td>(R) $f'$ is increasing in $(0, 1)$</td></tr><tr><td>(IV) $f''(x) = 0$ for some $x \in (1, e)$</td><td>(iv) $\lim_{x \to \infty} f''(x) = 0$</td><td>(S) $f'$ is decreasing in $(e, e^2)$</td></tr></table>

Which of the following options is the only CORRECT combination?

- **(A)** (I) (ii) (R)
- **(B)** (II) (iii) (S) ✅
- **(C)** (III) (iv) (P)
- **(D)** (IV) (i) (S)

**Answer:** B

**Solution:**

$f(x) = x + \ln x - x\ln x$

$f'(x) = 1 + \frac{1}{x} - \ln x - x\left(\frac{1}{x}\right) = \frac{1}{x} - \ln x$

$f''(x) = -\frac{1}{x^2} - \frac{1}{x} < 0\ \forall x \in (0, \infty)$

$\therefore f'(x)$ is strictly decreasing function for $x \in (0, \infty)$

$\lim_{x \to \infty} f'(x) = -\infty$ and $\lim_{x \to 0^+} f'(x) = \infty$ $\Rightarrow f'(x) = 0$ has only one real root in $(0, \infty)$

$f'(1) = 1 > 0$

$f'(e) = \frac{1}{e} - 1 < 0$

$\therefore f'(x) = 0$ has one root in $(1, e)$

Let $f'(\alpha) = 0$, where $\alpha \in (1, e)$: $f'$ is positive on $(0, \alpha)$ and negative on $(\alpha, \infty)$.

$\therefore f(x)$ is increasing in $(0, \alpha)$ and decreasing in $(\alpha, \infty)$

$f(1) = 1$ and $f(e^2) = e^2 + 2 - 2e^2 = 2 - e^2 < 0$

$\Rightarrow f(x) = 0$ has one root in $(1, e^2)$

From column 1: I and II are correct.

From column 2: ii, iii, and iv are correct.

From column 3: P, Q, S are correct.


---

## Q54 · Application of Derivatives · OK · PDF page 31

Answer Q.52, Q.53 and Q.54 by appropriately matching the information given in the three columns of the following table.

Let $f(x) = x + \log_e x - x\log_e x$, $x \in (0, \infty)$. Column 1 contains information about zeros of $f(x)$, $f'(x)$ and $f''(x)$. Column 2 contains information about the limiting behavior of $f(x)$, $f'(x)$ and $f''(x)$ at infinity. Column 3 contains information about increasing/decreasing nature of $f(x)$ and $f'(x)$.<table><tr><th>Column 1</th><th>Column 2</th><th>Column 3</th></tr><tr><td>(I) $f(x) = 0$ for some $x \in (1, e^2)$</td><td>(i) $\lim_{x \to \infty} f(x) = 0$</td><td>(P) $f$ is increasing in $(0, 1)$</td></tr><tr><td>(II) $f'(x) = 0$ for some $x \in (1, e)$</td><td>(ii) $\lim_{x \to \infty} f(x) = -\infty$</td><td>(Q) $f$ is decreasing in $(e, e^2)$</td></tr><tr><td>(III) $f'(x) = 0$ for some $x \in (0, 1)$</td><td>(iii) $\lim_{x \to \infty} f'(x) = -\infty$</td><td>(R) $f'$ is increasing in $(0, 1)$</td></tr><tr><td>(IV) $f''(x) = 0$ for some $x \in (1, e)$</td><td>(iv) $\lim_{x \to \infty} f''(x) = 0$</td><td>(S) $f'$ is decreasing in $(e, e^2)$</td></tr></table>

Which of the following options is the only <b>INCORRECT</b> combination?

- **(A)** (I) (iii) (P)
- **(B)** (II) (iv) (Q)
- **(C)** (III) (i) (R) ✅
- **(D)** (II) (iii) (P)

**Answer:** C

**Solution:**

$f(x) = x + \ln x - x\ln x$

$f'(x) = 1 + \frac{1}{x} - \ln x - x\left(\frac{1}{x}\right) = \frac{1}{x} - \ln x$

$f''(x) = -\frac{1}{x^2} - \frac{1}{x} < 0\ \forall x \in (0, \infty)$

$\therefore f'(x)$ is strictly decreasing function for $x \in (0, \infty)$

$\lim_{x \to \infty} f'(x) = -\infty$ and $\lim_{x \to 0^+} f'(x) = \infty$ $\Rightarrow f'(x) = 0$ has only one real root in $(0, \infty)$

$f'(1) = 1 > 0$

$f'(e) = \frac{1}{e} - 1 < 0$

$\therefore f'(x) = 0$ has one root in $(1, e)$

Let $f'(\alpha) = 0$, where $\alpha \in (1, e)$: $f'$ is positive on $(0, \alpha)$ and negative on $(\alpha, \infty)$.

$\therefore f(x)$ is increasing in $(0, \alpha)$ and decreasing in $(\alpha, \infty)$

$f(1) = 1$ and $f(e^2) = e^2 + 2 - 2e^2 = 2 - e^2 < 0$

$\Rightarrow f(x) = 0$ has one root in $(1, e^2)$

From column 1: I and II are correct.

From column 2: ii, iii, and iv are correct.

From column 3: P, Q, S are correct.
