# 16 Mar 2021 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-03-16-s2/resonance_Mathematics.pdf`


---

## Q1 · Conic Sections · OK · PDF page 2

If the points of intersections of the ellipse $\frac{x^2}{16} + \frac{y^2}{b^2} = 1$ and the circle $x^2 + y^2 = 4b$, $b \gt 4$ lie on the curve $y^2 = 3x^2$, then b is equal to:

- **(A)** 6
- **(B)** 12 ✅
- **(C)** 5
- **(D)** 10

**Answer:** B

**Solution:**

Let intersection point $P(t, \pm\sqrt{3}t)$ on the curve $y^2 = 3x^2$

$x^2 + y^2 = 4b$

$\Rightarrow t^2 + 3t^2 = 4b$

$\Rightarrow t^2 = b$

$\frac{x^2}{16} + \frac{y^2}{b^2} = 1 \Rightarrow \frac{t^2}{16} + \frac{3t^2}{b^2} = 1$

$\Rightarrow \frac{b}{16} + \frac{3b}{b^2} = 1$

$\Rightarrow b^2 - 16b + 48 = 0$

$\Rightarrow (b - 12)(b - 4) = 0$

$\Rightarrow b = 12 \quad \therefore (b \gt 4)$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

Let $P(x) = x^2 + bx + c$ be a quadratic polynomial with real coefficients such that $\int_0^1 P(x)dx = 1$ and $P(x)$ leaves remainder 5 when it is divided by $(x - 2)$. Then the value of $9(b + c)$ is equal to :

- **(A)** 11
- **(B)** 9
- **(C)** 7 ✅
- **(D)** 15

**Answer:** C

**Solution:**

$P(x) = x^2 + bx + c$

$P(2) = 5$

$5 = 4 + 2b + c \Rightarrow 2b + c = 1$ ............(1)

$\int_0^1 (x^2 + bx + c)dx = 1 \Rightarrow \left.\frac{x^3}{3} + \frac{bx^2}{2} + cx\right|_0^1 = 1$

$\frac{b}{2} + c = \frac{2}{3} \Rightarrow b + 2c = \frac{4}{3}$ .............(2)

After solving (1) & (2) we get

$b = \frac{2}{9}$ & $c = \frac{5}{9}$

So, $9(b + c) = 9\left(\frac{2}{9} + \frac{5}{9}\right) = 7$


---

## Q3 · Conic Sections · OK · PDF page 3

Let C be the locus of the mirror image of a point on the parabola $y^2 = 4x$ with respect to the line $y = x$. Then the equation of tangent to C at $P(2, 1)$ is :

- **(A)** $x + 3y = 5$
- **(B)** $2x + y = 5$
- **(C)** $x + 2y = 4$
- **(D)** $x - y = 1$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2021-03-16-s2-mat-q3/1.png" alt="The parabola y squared equals 4x with the points (t squared, 2t) on it, the line y equals x, and the mirror image curve through the origin with the point (2t, t squared) on it">

Let parametric point on $y^2 = 4x$ be $P(t^2, 2t)$

Now image of $P(t^2, 2t)$ about $y = x$ is

$P'(2t, t^2)$

So locus of $P'$ is $x^2 = 4y$ as $x = 2t,\ y = t^2$

Now tangent of curve $C : x^2 = 4y$ at $(2, 1)$

$x \cdot 2 = \frac{4(y + 1)}{2}$

$x - y - 1 = 0$


---

## Q4 · Straight Lines · OK · PDF page 3

Let $A(-1, 1)$, $B(3, 4)$ and $C(2, 0)$ be given three points. A line $y = mx$, $m \gt 0$, intersects lines AC and BC at point P and Q respectively. Let $A_1$ and $A_2$ be the areas of $\triangle ABC$ and $\triangle PQC$ respectively, such that $A_1 = 3A_2$, then the value of m is equal to :

- **(A)** 2
- **(B)** 1 ✅
- **(C)** $\frac{4}{15}$
- **(D)** 3

**Answer:** B

**Solution:**

Area of $\triangle ABC = \frac{1}{2}\left|\begin{vmatrix} -1 & 1 & 1 \\ 2 & 0 & 1 \\ 3 & 4 & 1 \end{vmatrix}\right| = \frac{13}{2}$

Equation of line AC is $\rightarrow y - 1 = -\frac{1}{3}(x + 1)$

Equation of line BC is $\rightarrow y - 4 = 4(x - 3)$

$P\left(\frac{2}{3m + 1}, \frac{2m}{3m + 1}\right)$ & $Q\left(\frac{8}{4 - m}, \frac{8m}{4 - m}\right)$

Area of $\triangle PQC = \frac{1}{2}\left|\begin{vmatrix} 2 & 0 & 1 \\ \frac{2}{3m + 1} & \frac{2m}{3m + 1} & 1 \\ \frac{8}{4 - m} & \frac{8m}{4 - m} & 1 \end{vmatrix}\right|$

$\frac{13}{6} = \frac{1}{2}\left|\frac{4m}{3m + 1} - \frac{16m}{4 - m}\right|$

$\frac{13}{3} = \left|\frac{52m^2}{11m - 3m^2 + 4}\right| \Rightarrow \frac{1}{3} = \frac{4m^2}{|3m^2 - 11m - 4|}$

Take +ve sign $3m^2 - 11m - 4 = 12m^2 \Rightarrow 9m^2 + 11m + 4 = 0 \rightarrow$ No solution.

Take $-$ve sign $3m^2 - 11m - 4 = -12m^2 \Rightarrow 15m^2 - 11m - 4 = 0 \Rightarrow m = 1,\ \frac{-4}{5}$


---

## Q5 · Determinants · OK · PDF page 4

The maximum value of $f(x) = \begin{vmatrix} \sin^2 x & 1 + \cos^2 x & \cos 2x \\ 1 + \sin^2 x & \cos^2 x & \cos 2x \\ \sin^2 x & \cos^2 x & \sin 2x \end{vmatrix}$, $x \in R$ is :

- **(A)** 5
- **(B)** $\sqrt{5}$ ✅
- **(C)** $\frac{3}{4}$
- **(D)** $\sqrt{7}$

**Answer:** B

**Solution:**

$|A| = \begin{vmatrix} \sin^2 x & 1 + \cos^2 x & \cos 2x \\ 1 + \sin^2 x & \cos^2 x & \cos 2x \\ \sin^2 x & \cos^2 x & \sin 2x \end{vmatrix}$

$C_1 \rightarrow C_1 + C_2$

$|A| = \begin{vmatrix} 2 & 1 + \cos^2 x & \cos 2x \\ 2 & \cos^2 x & \cos 2x \\ 1 & \cos^2 x & \sin 2x \end{vmatrix}$

$R_1 \rightarrow R_1 - R_2$

$|A| = \begin{vmatrix} 0 & 1 & 0 \\ 2 & \cos^2 x & \cos 2x \\ 1 & \cos^2 x & \sin 2x \end{vmatrix}$

$|A| = \cos 2x - 2\sin 2x$

$|A|_{\max} = \sqrt{5}$


---

## Q6 · Inverse Trigonometric Functions · OK · PDF page 5

Given that the inverse trigonometric functions take principal values only. Then, the number of real values of x which satisfy $\sin^{-1}\left(\frac{3x}{5}\right) + \sin^{-1}\left(\frac{4x}{5}\right) = \sin^{-1}x$ is equal to :

- **(A)** 2
- **(B)** 3 ✅
- **(C)** 0
- **(D)** 1

**Answer:** B

**Solution:**

$\sin^{-1}\frac{3x}{5} + \sin^{-1}\frac{4x}{5} = \sin^{-1}x$

Taking sine both sides, we get

$\frac{3x}{25}\sqrt{25 - 16x^2} + \frac{4x}{25}\sqrt{25 - 9x^2} = x$

$3x\sqrt{25 - 16x^2} + 4x\sqrt{25 - 9x^2} = 25x$

$\Rightarrow x = 0$

if $x \neq 0$

$3\sqrt{25 - 16x^2} + 4\sqrt{25 - 9x^2} = 25$

$3\sqrt{25 - 16x^2} = 25 - 4\sqrt{25 - 9x^2}$

$9(25 - 16x^2) = 625 + 16(25 - 9x^2) - 200\sqrt{25 - 9x^2}$

$225 - 144x^2 = 625 + 400 - 144x^2 - 200\sqrt{25 - 9x^2}$

$25 - 9x^2 = 16$

$9 = 9x^2$

$x = \pm 1$

Solutions : $x = 0, +1, -1$


---

## Q7 · Differential Equations · OK · PDF page 5

If $y = y(x)$ is the solution of the differential equation $\frac{dy}{dx} + (\tan x)y = \sin x$, $0 \le x \le \frac{\pi}{3}$, with $y(0) = 0$, then $y\left(\frac{\pi}{4}\right)$ equal to :

- **(A)** $\left(\frac{1}{2\sqrt{2}}\right)\log_e 2$ ✅
- **(B)** $\log_e 2$
- **(C)** $\frac{1}{4}\log_e 2$
- **(D)** $\frac{1}{2}\log_e 2$

**Answer:** A

**Solution:**

$\frac{dy}{dx} + \tan x \cdot y = \sin x$

I.F. $= e^{\int \tan x\,dx} = e^{\ln\sec x} = \sec x$

$y \cdot \sec x = \int \sin x \cdot \sec x\,dx + c$

$y\sec x = \ln\sec x + c$

$y(0) = 0 \Rightarrow c = 0$

$\therefore y = \cos x\,\ln\sec x$

$\therefore y\left(\frac{\pi}{4}\right) = \frac{1}{\sqrt{2}}\ln\sqrt{2}$


---

## Q8 · Vector Algebra · OK · PDF page 6

Let $\vec{a} = \hat{i} + 2\hat{j} - 3\hat{k}$ and $\vec{b} = 2\hat{i} - 3\hat{j} + 5\hat{k}$. If $\vec{r} \times \vec{a} = \vec{b} \times \vec{r}$, $\vec{r} \cdot (\alpha\hat{i} + 2\hat{j} + \hat{k}) = 3$ and $\vec{r} \cdot (2\hat{i} + 5\hat{j} - \alpha\hat{k}) = -1$, $\alpha \in R$, then the value of $\alpha + |\vec{r}|^2$ is equal to :

- **(A)** 9
- **(B)** 15 ✅
- **(C)** 11
- **(D)** 13

**Answer:** B

**Solution:**

$\vec{r} \times \vec{a} - \vec{b} \times \vec{r} = \vec{0}$

$\Rightarrow \vec{r} \times \vec{a} + \vec{r} \times \vec{b} = \vec{0}$

$\Rightarrow \vec{r} \times (\vec{a} + \vec{b}) = \vec{0}$

$\Rightarrow \vec{r} = \lambda(\vec{a} + \vec{b}) = \lambda(3\hat{i} - \hat{j} + 2\hat{k})$

Also $\vec{r} \cdot (\alpha\hat{i} + 2\hat{j} + \hat{k}) = 3$,

$\therefore \lambda(3\alpha - 2 + 2) = 3$

$\therefore \lambda\alpha = 1$

$\vec{r} \cdot (2\hat{i} + 5\hat{j} - \alpha\hat{k}) = -1$

$\lambda(6 - 5 - 2\alpha) = -1$

$\lambda(1 - 2\alpha) = -1$

$\lambda - 2 = -1$

$\lambda = 1$

$\lambda\alpha = 1 \Rightarrow \alpha = 1$

$\vec{r} = 3\hat{i} - \hat{j} + 2\hat{k}$

$\therefore \alpha + |\vec{r}|^2 = 1 + (9 + 1 + 4) = 15$


---

## Q9 · Differential Equations · OK · PDF page 6

Let $C_1$ be the curve obtained by the solution of differential equation $2xy\frac{dy}{dx} = y^2 - x^2$, $x \gt 0$. Let the curve $C_2$ be the solution of $\frac{2xy}{x^2 - y^2} = \frac{dy}{dx}$. If both the curves pass through $(1, 1)$, then the area enclosed by the curves $C_1$ and $C_2$ is equal to :

- **(A)** $\pi - 1$
- **(B)** $\frac{\pi}{4} + 1$
- **(C)** $\pi + 1$
- **(D)** $\frac{\pi}{2} - 1$ ✅

**Answer:** D

**Solution:**

$C_1 \rightarrow \frac{dy}{dx} = \frac{y^2 - x^2}{2xy} \Rightarrow v + x\frac{dv}{dx} = \frac{v^2 - 1}{2v}$

$\Rightarrow x\frac{dv}{dx} = \frac{-(1 + v^2)}{2v} \Rightarrow \int\frac{2v}{(1 + v^2)}dv = -\int\frac{dx}{x}$

$\Rightarrow \ell n(1 + v^2) = -\ell nx + C$

passes through $(1, 1) \rightarrow C = \ell n2$

equation $\rightarrow \ell n\left(1 + \frac{y^2}{x^2}\right) = -\ell nx + \ell n2$

$\Rightarrow x^2 + y^2 - 2x = 0$

$C_2 \rightarrow \frac{dy}{dx} = \frac{2xy}{x^2 - y^2} \Rightarrow v + x\frac{dv}{dx} = \frac{2v}{(1 - v^2)} \Rightarrow x\frac{dv}{dx} = \frac{v + v^3}{1 - v^2}$

$\Rightarrow \frac{(1 - v^2)}{v(1 + v^2)}dv = \frac{dx}{x} \Rightarrow \int -\frac{\left(1 - \frac{1}{v^2}\right)}{\left(v + \frac{1}{v}\right)}dv = \int\frac{dx}{x}$

$= -\ell n\left(v + \frac{1}{v}\right) = \ell nx + C$

passes through $(1, 1) \Rightarrow C = -\ell n2$

equation $\rightarrow -\ell n\left(\frac{y}{x} + \frac{x}{y}\right) = \ell nx - \ell n2 \Rightarrow x^2 + y^2 - 2y = 0$

<img src="images/jeemain-2021-03-16-s2-mat-q9/1.png" alt="Two circles through the origin O and the point (1, 1), one centred on the x-axis side and one on the y-axis side, with their common lens-shaped region shaded">

Area $2\int_0^1 \left(\sqrt{2x - x^2} - x\right)dx$

$= 2\int_0^1 \left(\sqrt{1 - (x - 1)^2} - x\right)dx$

$2\left(\frac{(x - 1)}{2}\sqrt{2x - x^2} + \frac{1}{2}\sin^{-1}(x - 1) - \frac{x^2}{2}\right)_0^1$

$= 2\left(\frac{-1}{2} + \frac{\pi}{4}\right) = \frac{\pi}{2} - 1$


---

## Q10 · Relations and Functions · OK · PDF page 7

Let $A = \{2, 3, 4, 5, \ldots, 30\}$ and '$\simeq$' be an equivalence relation on $A \times A$, defined by $(a, b) \simeq (c, d)$, if and only if $ad = bc$. Then the number of ordered pairs which satisfy this equivalence relation with ordered pair $(4, 3)$ is equal to:

- **(A)** 8
- **(B)** 7 ✅
- **(C)** 5
- **(D)** 6

**Answer:** B

**Solution:**

$ad = bc$

$\frac{a}{b} = \frac{c}{d}$

$\Rightarrow \frac{4}{3} = \frac{c}{d}$

$\Rightarrow c = \frac{4d}{3}$ So, $d = 3k$.

$d = 3, 6, 9 \ldots 21$.

$\therefore$ The number of pairs equivalent to $(4, 3)$ is 7.


---

## Q11 · Three Dimensional Geometry · OK · PDF page 8

If the foot of the perpendicular from point $(4, 3, 8)$ on the line $L_1 : \frac{x - a}{\ell} = \frac{y - 2}{3} = \frac{z - b}{4}$, $\ell \neq 0$ is $(3, 5, 7)$, then the shortest distance between the line $L_1$ and line $L_2 : \frac{x - 2}{3} = \frac{y - 4}{4} = \frac{z - 5}{5}$ is equal to :

- **(A)** $\sqrt{\frac{2}{3}}$
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{1}{\sqrt{3}}$
- **(D)** $\frac{1}{\sqrt{6}}$ ✅

**Answer:** D

**Solution:**

Direction ratio of line $L_1 : \frac{x - a}{\ell} = \frac{y - 2}{3} = \frac{z - b}{4}$ is $\ell, 3, 4$.

Let $P(4, 3, 8)$, $Q(3, 5, 7)$

Now, direction ratio of $PQ = -1, 2, -1$

$\therefore PQ \perp L_1 \Rightarrow -\ell + 6 - 4 = 0 \Rightarrow \ell = 2$

Now, point $Q(3, 5, 7)$ satisfies the line $L_1$

$\Rightarrow a = 1$ & $b = 3$

Now, shortest distance between $L_1 : \frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}$ and $L_2 : \frac{x - 2}{3} = \frac{y - 4}{4} = \frac{z - 5}{5}$

Shortest distance $= \frac{(\vec{b}_1 \times \vec{b}_2) \cdot (\vec{a}_2 - \vec{a}_1)}{|\vec{b}_1 \times \vec{b}_2|}$

$\vec{b}_1 \times \vec{b}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 4 \\ 3 & 4 & 5 \end{vmatrix} = -\hat{i} + 2\hat{j} - \hat{k}$

$\vec{a}_2 - \vec{a}_1 = \hat{i} + 2\hat{j} + 2\hat{k}$

$d = \frac{(-\hat{i} + 2\hat{j} - \hat{k})(\hat{i} + 2\hat{j} + 2\hat{k})}{\sqrt{1 + 4 + 1}} = \frac{1}{\sqrt{6}}$


---

## Q12 · Three Dimensional Geometry · OK · PDF page 8

If $(x, y, z)$ be an arbitrary point lying on a plane P which passes through the points $(42, 0, 0)$, $(0, 42, 0)$ and $(0, 0, 42)$ then the value of the expression

$3 + \frac{x - 11}{(y - 19)^2(z - 12)^2} + \frac{y - 19}{(x - 11)^2(z - 12)^2} + \frac{z - 12}{(x - 11)^2(y - 19)^2} + \frac{x + y + z}{14(x - 11)(y - 19)(z - 12)}$

is equal to :

- **(A)** 3 ✅
- **(B)** -45
- **(C)** 0
- **(D)** 39

**Answer:** A

**Solution:**

Equation of plane $x + y + z = 42$

Let $x - 11 = \alpha$ ; $y - 19 = \beta$ & $z - 12 = \gamma$

So, $\alpha + \beta + \gamma = 0$

$\Rightarrow 3 + \frac{\alpha}{\beta^2\gamma^2} + \frac{\beta}{\alpha^2\gamma^2} + \frac{\gamma}{\alpha^2\beta^2} - \frac{42}{14\alpha\beta\gamma}$

$\Rightarrow 3 + \frac{\alpha^3 + \beta^3 + \gamma^3}{\alpha^2\beta^2\gamma^2} - \frac{3}{\alpha\beta\gamma} \Rightarrow 3 + \frac{\alpha^3 + \beta^3 + \gamma^3 - 3\alpha\beta\gamma}{\alpha^2\beta^2\gamma^2} = 3$


---

## Q13 · Continuity and Differentiability · OK · PDF page 9

Let $f : S \rightarrow S$ where $S = (0, \infty)$ be a twice differentiable function such that $f(x + 1) = xf(x)$. If $g : S \rightarrow R$ be defined as $g(x) = \log_e f(x)$, then the value of $|g''(5) - g''(1)|$ is equal to :

- **(A)** 1
- **(B)** $\frac{205}{144}$ ✅
- **(C)** $\frac{187}{144}$
- **(D)** $\frac{197}{144}$

**Answer:** B

**Solution:**

$g(x + 1) = \ell n f(x + 1)$

$g(x + 1) = \ell n\,xf(x)$

$g(x + 1) = \ell n\,x + g(x)$

$g'(x + 1) = \frac{1}{x} + g'(x)$

$g''(x + 1) = \frac{-1}{x^2} + g''(x)$

$g''(x + 1) - g''(x) = \frac{-1}{x^2}$ ..........(i)

Putting $x = 4, 3, 2, 1$ respectively in equation (i), we get

$g''(5) - g''(4) = \frac{-1}{16}$ .............(ii)

$g''(4) - g''(3) = \frac{-1}{9}$ ...................(iii)

$g''(3) - g''(2) = \frac{-1}{4}$ ..............(iv)

$g''(2) - g''(1) = -1$ ................(v)

After adding eqn. (ii), (iii), (iv), (v), we get

$|g''(5) - g''(1)| = \left|\frac{-1}{16} - \frac{1}{9} - \frac{1}{4} - 1\right| = \frac{205}{144}$


---

## Q14 · Integrals · OK · PDF page 10

Consider the integral $I = \int_0^{10} \frac{[x]e^{[x]}}{e^{x - 1}}dx$, where $[x]$ denotes the greatest integer less than or equal to $x$. Then the value of $I$ is equal to :

- **(A)** $45(e - 1)$ ✅
- **(B)** $9(e - 1)$
- **(C)** $45(e + 1)$
- **(D)** $9(e + 1)$

**Answer:** A

**Solution:**

$I = \int_0^{10} \frac{[x]e^{[x]}}{e^{x - 1}}dx$

$= \sum_{n=0}^{9} \int_n^{n+1} \frac{ne^n}{e^{x - 1}}dx$

$= \sum_{n=0}^{9} \int_n^{n+1} ne^n e^{1 - x}dx$

$= \sum_{n=0}^{9} ne^n\left(-e^{1 - x}\right)\Big|_n^{n+1}$

$= -\sum_{n=0}^{9} ne^n(e^{-n} - e^{1 - n})$

$= -\sum_{n=0}^{9} n(1 - e) = 45(e - 1)$


---

## Q15 · Conic Sections · OK · PDF page 10

Let the lengths of intercepts on x-axis and y-axis made by the circle $x^2 + y^2 + ax + 2ay + c = 0$, $(a \lt 0)$ be $2\sqrt{2}$ and $2\sqrt{5}$, respectively. Then the shortest distance from origin to a tangent to this circle which is perpendicular to the line $x + 2y = 0$, is equal to :

- **(A)** $\sqrt{6}$ ✅
- **(B)** $\sqrt{10}$
- **(C)** $\sqrt{11}$
- **(D)** $\sqrt{7}$

**Answer:** A

**Solution:**

Circle is $x^2 + y^2 + ax + 2ay + c = 0$

$2\sqrt{\frac{a^2}{4} - c} = 2\sqrt{2} \Rightarrow \frac{a^2}{4} - c = 2$ .....(i)

$2\sqrt{a^2 - c} = 2\sqrt{5} \Rightarrow a^2 - c = 5$ .....(ii)

Equation (ii) $-$ (i)

$\frac{3}{4}a^2 = 3 \Rightarrow a^2 = 4 \Rightarrow c = -1$

Now let equation of tangent be $2x - y + \lambda = 0$

Centre of circle is $\left(\frac{-a}{2}, -a\right)$ and radius $\sqrt{\frac{5a^2}{4} - c} = \sqrt{6}$

$\Rightarrow \frac{|-a + a + \lambda|}{\sqrt{5}} = \sqrt{6} \quad \therefore \lambda = \pm\sqrt{30}$

$\therefore$ So distance of tangent to the circle from origin $= \frac{|0 + 0 + \lambda|}{\sqrt{5}} = \sqrt{6}$


---

## Q16 · Continuity and Differentiability · OK · PDF page 11

Let $\alpha \in R$ be such that the function $f(x) = \begin{cases} \frac{\cos^{-1}(1 - \{x\}^2)\sin^{-1}(1 - \{x\})}{\{x\} - \{x\}^3}, & x \neq 0 \\ \alpha, & x = 0 \end{cases}$ is continuous at $x = 0$, where $\{x\} = x - [x]$, $[x]$ is greatest integer less than or equal to $x$. Then :

- **(A)** $\alpha = 0$
- **(B)** $\alpha = \frac{\pi}{\sqrt{2}}$
- **(C)** $\alpha = \frac{\pi}{4}$
- **(D)** no such $\alpha$ exists ✅

**Answer:** D

**Solution:**

L.H.L

$\lim_{x \to 0^-} \frac{\cos^{-1}(1 - \{x\}^2)\sin^{-1}(1 - \{x\})}{\{x\}(1 - \{x\})(1 + \{x\})}$

$\lim_{x \to 0^-} \frac{\cos^{-1}(1 - (1 + x)^2)\sin^{-1}(-x)}{(1 + x)(-x)(2 + x)} = \frac{\pi}{4}$

R.H.L

$\because \{h\} = h$

$\lim_{x \to 0^+} \frac{\cos^{-1}(1 - \{x\}^2)\sin^{-1}(1 - \{x\})}{\{x\}(1 - \{x\})(1 + \{x\})}$

$= \lim_{x \to 0^+} \frac{\cos^{-1}(1 - x^2)\sin^{-1}(1 - x)}{(x)(1 - x^2)}$

$= \frac{\pi}{\sqrt{2}}$

$\because$ LHL $\neq$ RHL

No value of $\alpha$ exists.


---

## Q17 · Complex Numbers and Quadratic Equations · OK · PDF page 11

The least value of $|z|$ where $z$ is complex number which satisfies the inequality $\exp\left(\frac{(|z| + 3)(|z| - 1)}{||z| + 1|}\log_e 2\right) \ge \log_{\sqrt{2}}|5\sqrt{7} + 9i|$, $i = \sqrt{-1}$, is equal to :

- **(A)** 2
- **(B)** $\sqrt{5}$
- **(C)** 3 ✅
- **(D)** 8

**Answer:** C

**Solution:**

$|z| = t$ (let)

$\Rightarrow 2^{\frac{(t + 3)(t - 1)}{t + 1}} \ge \log_{\sqrt{2}}16$

$\Rightarrow 2^{\frac{(t + 3)(t - 1)}{t + 1}} \ge 2^3$

$\Rightarrow \frac{(t + 3)(t - 1)}{t + 1} \ge 3 \Rightarrow \frac{(t + 2)(t - 3)}{t + 1} \ge 0 \Rightarrow t_{\min} = 3$

$|z|_{\min} = 3$


---

## Q18 · Permutations and Combinations · OK · PDF page 12

Consider a rectangle ABCD having 5, 7, 6, 9 points in the interior of the line segments AB, CD, BC, DA respectively. Let $\alpha$ be the number of triangles having these points from different sides as vertices and $\beta$ be the number of quadrilaterals having these points from different sides as vertices. Then $(\beta - \alpha)$ is equal to :

- **(A)** 1173
- **(B)** 717 ✅
- **(C)** 795
- **(D)** 1890

**Answer:** B

**Solution:**

<img src="images/jeemain-2021-03-16-s2-mat-q18/1.png" alt="Rectangle ABCD with A at the bottom left, B bottom right, C top right, D top left, and dots marked in the interior of each side: 5 on AB, 7 on CD, 6 on BC and 9 on DA">

Number of triangles $(\alpha) = 9 \times 6 \times 7 + 9 \times 7 \times 5 + 5 \times 7 \times 6 + 5 \times 6 \times 9$

$= 378 + 315 + 210 + 270 = 1173$

Number of quadrilaterals $(\beta) = 5 \times 7 \times 6 \times 9 = 1890$

So, $|\beta - \alpha| = |1890 - 1173| = 717$


---

## Q19 · Probability · OK · PDF page 12

Let A denote the event that a 6-digit integer formed by 0, 1, 2, 3, 4, 5, 6 without repetitions, be divisible by 3. Then probability of event A is equal to :

- **(A)** $\frac{4}{9}$ ✅
- **(B)** $\frac{3}{7}$
- **(C)** $\frac{11}{27}$
- **(D)** $\frac{9}{56}$

**Answer:** A

**Solution:**

Favourable cases

1 2 3 4 5 6

0 1 2 4 5 6

0 1 2 3 4 5

Total favourable numbers which could be formed by the above selection of numbers is $= 6! + 2 \cdot 6! - 5! = 16 \cdot 5!$

Total numbers (six digit) which can be formed the given digits is $6! + {}^6C_5(6! - 5!) = 36 \cdot 5!$

Required probability $= \frac{16 \cdot 5!}{36 \cdot 5!} = \frac{4}{9}$


---

## Q20 · Application of Derivatives · OK · PDF page 13

Let f be a real valued function, defined on $R - \{-1, 1\}$ and given by $f(x) = 3\log_e\left|\frac{x - 1}{x + 1}\right| - \frac{2}{x - 1}$. Then in which of the following intervals, function $f(x)$ is increasing ?

- **(A)** $\left(-\infty, \frac{1}{2}\right] - \{-1\}$
- **(B)** $(-\infty, \infty) - \{-1, 1\}$
- **(C)** $(-\infty, -1) \cup \left(\left[\frac{1}{2}, \infty\right) - \{1\}\right)$ ✅
- **(D)** $\left(-1, \frac{1}{2}\right]$

**Answer:** C

**Solution:**

$f'(x) = 3\left(\frac{x + 1}{x - 1}\right)\cdot\frac{2}{(x + 1)^2} + \frac{2}{(x - 1)^2}$

$= \frac{6}{x^2 - 1} + \frac{2}{(x - 1)^2}$

$= \frac{6(x - 1) + 2(x + 1)}{(x - 1)^2(x + 1)}$

$f'(x) = \frac{8x - 4}{(x + 1)(x - 1)^2} = \frac{4(2x - 1)}{(x + 1)(x - 1)^2}$

$\therefore f'(x) \ge 0\ \forall\ x \in (-\infty, -1) \cup \left[\frac{1}{2}, 1\right) \cup (1, \infty)$


---

## Q21 · Binomial Theorem · OK · PDF page 13

Let n be a positive integer. Let $A = \sum_{k=0}^{n}(-1)^k\,{}^nC_k\left[\left(\frac{1}{2}\right)^k + \left(\frac{3}{4}\right)^k + \left(\frac{7}{8}\right)^k + \left(\frac{15}{16}\right)^k + \left(\frac{31}{32}\right)^k\right]$. If $63A = 1 - \frac{1}{2^{30}}$, then n is equal to \_\_\_\_\_\_\_\_\_ :


**Answer:** 6 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

$A = \left(\frac{1}{2}\right)^n + \left(\frac{1}{4}\right)^n + \left(\frac{1}{8}\right)^n + \left(\frac{1}{16}\right)^n + \left(\frac{1}{32}\right)^n$

$\frac{1}{2^n} + \frac{1}{2^{2n}} + \frac{1}{2^{3n}} + \frac{1}{2^{4n}} + \frac{1}{2^{5n}}$

$= \frac{1}{2^n}\left(\frac{\left(\frac{1}{2^n}\right)^5 - 1}{\frac{1}{2^n} - 1}\right) = \frac{1}{2^{5n}}\left(\frac{2^{5n} - 1}{2^n - 1}\right) = A$

$63A = \frac{63}{2^{5n}}\left(\frac{2^{5n} - 1}{2^n - 1}\right)$

$\Rightarrow \frac{63}{2^n - 1}\left(1 - \frac{1}{2^{5n}}\right) = \left(1 - \frac{1}{2^{30}}\right)$

$\Rightarrow n = 6$


---

## Q22 · Trigonometric Functions · OK · PDF page 14

In $\triangle ABC$, the lengths of sides AC and AB are 12 cm and 5cm, respectively. If the area of $\triangle ABC$ is 30 cm$^2$ and R and r are respectively the radii of circumcircle and incircle of $\triangle ABC$, then the value of $2R + r$ (in cm) is equal to :


**Answer:** 15 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

$\Delta = \frac{1}{2}bc\sin A$

<img src="images/jeemain-2021-03-16-s2-mat-q22/1.png" alt="Right triangle ABC with the right angle at A, AB = 5 vertical, AC = 12 horizontal and hypotenuse BC = 13">

$30 = \frac{1}{2} \times 5 \times 12\sin A$

$\sin A = 1$

$A = 90^\circ$

$2R = \frac{a}{\sin A}$

$R = \frac{a}{2\sin 90^\circ} = \frac{13}{2}$

$s = \frac{12 + 13 + 5}{2} = 15$

$r = \frac{\Delta}{s} = \frac{30}{15} = 2$

$2R + r = 2 \times \frac{13}{2} + 2 = 15$


---

## Q23 · Statistics · OK · PDF page 14

Consider the statistics of two sets of observations as follows :

Observation I: Size 10, Mean 2, Variance 2

Observation II: Size $n$, Mean 3, Variance 1

If the variance of the combined set of these two observations is $\frac{17}{9}$, then the value of n is equal to \_\_\_\_\_.


**Answer:** 5 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

Observation I

Mean $= \frac{\sum x_i}{n} \Rightarrow 2 = \frac{\sum x_i}{10} \Rightarrow \sum x_i = 20$

Variance $= \frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2$

$2 = \frac{\sum x_i^2}{10} - 4 \Rightarrow \sum x_i^2 = 60$

Observation II

$\frac{\sum z_i}{n} = 3 \Rightarrow \sum z_i = 3n$

$\frac{\sum z_i^2}{n} - 3^2 = 1 \Rightarrow \sum z_i^2 = 10n$

Now, combined variance

$\sigma^2 = \frac{\Sigma(x_i^2 + z_i^2)}{10 + n} - \left(\frac{\Sigma(x_i + z_i)}{10 + n}\right)^2$

$\frac{17}{9} = \frac{60 + 10n}{10 + n} - \frac{(20 + 3n)^2}{(10 + n)^2}$

$\frac{17}{9} = \frac{(60 + 10n)(10 + n)}{(10 + n)^2} - \frac{(20 + 3n)^2}{(10 + n)^2}$

$17(n^2 + 20n + 100) = 9(n^2 + 40n + 200)$

$8n^2 - 20n - 100 = 0$

$2n^2 - 5n - 25 = 0$

$(2n + 5)(n - 5) = 0$

$n = 5$.


---

## Q24 · Sequences and Series · OK · PDF page 15

Let $\frac{1}{16}$, a and b be in G.P. and $\frac{1}{a}, \frac{1}{b}, 6$ be in A.P., where $a, b \gt 0$. Then $72(a + b)$ is equal to \_\_\_.


**Answer:** 14 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

$a^2 = \frac{b}{16}$ ....(i) \qquad $\frac{2}{b} = \frac{1}{a} + 6$ ......(ii)

$16a^2 = b$

$\Rightarrow \frac{1}{8a^2} = \frac{1}{a} + 6$ $\left(\frac{1}{a} = t\right)$

$\Rightarrow \frac{t^2}{8} = t + 6$

$\Rightarrow t^2 = 8t + 48$

$\Rightarrow (t - 12)(t + 4) = 0$

$t = 12, -4 \Rightarrow a = \frac{1}{12}$, $a = -\frac{1}{4}$

But $a \ge 0$ $\therefore a = \frac{1}{12}$

$a = \frac{1}{12}$, $b = \frac{1}{9}$

Then, $72(a + b) = 72\left(\frac{1}{12} + \frac{1}{9}\right) = 14$


---

## Q25 · Vector Algebra · OK · PDF page 16

Let $\vec{c}$ be a vector perpendicular to the vectors $\vec{a} = \hat{i} + \hat{j} - \hat{k}$ and $\vec{b} = \hat{i} + 2\hat{j} + \hat{k}$. If $\vec{c} \cdot (\hat{i} + \hat{j} + 3\hat{k}) = 8$ then the value of $\vec{c} \cdot (\vec{a} \times \vec{b})$ is equal to \_\_\_\_\_\_\_.


**Answer:** 28 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

$\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & -1 \\ 1 & 2 & 1 \end{vmatrix} = 3\hat{i} - 2\hat{j} + \hat{k}$

Since $\vec{c}$ is perpendicular to $\vec{a}$ and $\vec{b}$.

Let $\vec{c} = \lambda(3\hat{i} - 2\hat{j} + \hat{k})$

$\Rightarrow \vec{c} \cdot (\hat{i} + \hat{j} + 3\hat{k}) = 8 \Rightarrow \lambda(3 - 2 + 3) = 8 \Rightarrow \lambda = 2$

$\vec{c} \cdot (\vec{a} \times \vec{b}) = \lambda|\vec{a} \times \vec{b}|^2 = 2(9 + 4 + 1) = 28$


---

## Q26 · Sequences and Series · OK · PDF page 16

Let $S_n(x) = \log_{a^{1/2}}x + \log_{a^{1/3}}x + \log_{a^{1/6}}x + \log_{a^{1/11}}x + \log_{a^{1/18}}x + \log_{a^{1/27}}x + \ldots$ up to n-terms, where $a \gt 1$. If $S_{24}(x) = 1093$ and $S_{12}(2x) = 265$, then value of a is equal to \_\_\_\_\_\_\_.


**Answer:** 16 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

$S_n(x) = \log_a x^2 + \log_a x^3 + \log_a x^6 + \log_a x^{11}$

$S_n(x) = 2\log_a x + 3\log_a x + 6\log_a x + 11\log_a x + \ldots$

$S_n(x) = (\log_a x)(2 + 3 + 6 + 11 + \ldots)$

Let $S_r = 2 + 3 + 6 + 11 + \ldots$

general term $T_r = r^2 - 2r + 3$

$S_n(x) = \sum_{r=1}^{n}\log_a x\,(r^2 - 2r + 3)$

$S_{24}(x) = \sum_{r=1}^{24}\log_a x\,(r^2 - 2r + 3)$

$S_{24}(x) = \log_a x\sum_{r=1}^{24}(r^2 - 2r + 3)$

$1093 = 4372\log_a x$

$\log_a x = \frac{1}{4}$

$x = a^{1/4}$ $\ldots$(i)

$S_{12}(2x) = \log_a(2x)\sum_{r=1}^{12}(r^2 - 2r + 3)$

$265 = 530\log_a(2x)$

$\log_a(2x) = \frac{1}{2}$

$2x = a^{1/2}$ $\ldots$(ii)

after solving (i) and (ii), we get

$a^{1/4} = 2$.

$a = 16$.


---

## Q27 · Continuity and Differentiability · OK · PDF page 17

Let $f : R \to R$ and $g : R \to R$ be defined as $f(x) = \begin{cases} x + a, & x \lt 0 \\ |x - 1|, & x \ge 0 \end{cases}$ and $g(x) = \begin{cases} x + 1, & x \lt 0 \\ (x - 1)^2 + b, & x \ge 0 \end{cases}$ where a, b are non-negative real numbers. If $(gof)(x)$ is continuous for all $x \in R$, then $a + b$ is equal to \_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

$f(x)$ should be continuous at $x = 0$

$\Rightarrow f(0) = f(0^-) \Rightarrow 1 = a$

continuity of $g(f(x))$ should be checked when $f(x) = 0$

$\Rightarrow$ at $x = 1$ and at $x = -a \Rightarrow x = -1$

$g(1) = g(f(1^+)) = g(f(1^-)) \Rightarrow$ continuous at $x = 1$

$g(f(-1)) = g(f(-1^-))$

$\Rightarrow g(0) = g(0^-) \Rightarrow 1 + b = 1 \Rightarrow b = 0$

$\Rightarrow a + b = 1$


---

## Q28 · Three Dimensional Geometry · OK · PDF page 17

If the distance of the point $(1, -2, 3)$ from the plane $x + 2y - 3z + 10 = 0$ measured parallel to the line, $\frac{x - 1}{3} = \frac{2 - y}{m} = \frac{z + 3}{1}$ is $\sqrt{\frac{7}{2}}$, then the value of $|m|$ is equal to \_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

<img src="images/jeemain-2021-03-16-s2-mat-q28/1.png" alt="Point P(1, -2, 3) above a plane with the line from P meeting the plane at Q at angle theta to the plane, the normal at Q, the angle 90 degrees minus theta between the line and the normal, and R the foot of the perpendicular from P to the plane">

$PR = \frac{|1 - 4 - 9 + 10|}{\sqrt{14}} = \sqrt{\frac{2}{7}}$

$\cos(90^\circ - \theta) = \frac{3(1) - m(2) + 1(-3)}{\sqrt{14}\cdot\sqrt{10 + m^2}} = \sin\theta = \frac{2}{7}$

$\Rightarrow \sqrt{10 + m^2}\sqrt{\frac{2}{7}} = m$

$\Rightarrow 20 + 2m^2 = 7m^2 \Rightarrow m^2 = 4 \Rightarrow |m| = 2$


---

## Q29 · Integrals · OK · PDF page 18

For real numbers $\alpha, \beta, \gamma$ and $\delta$, if

$\int \frac{(x^2 - 1) + \tan^{-1}\left(\frac{x^2 + 1}{x}\right)}{(x^4 + 3x^2 + 1)\tan^{-1}\left(\frac{x^2 + 1}{x}\right)}dx = \alpha\log_e\left(\tan^{-1}\left(\frac{x^2 + 1}{x}\right)\right) + \beta\tan^{-1}\left(\frac{\gamma(x^2 - 1)}{x}\right) + \delta\tan^{-1}\left(\frac{x^2 + 1}{x}\right) + C$

where C is an arbitrary constant, then the value of $10(\alpha + \beta\gamma + \delta)$ is equal to \_\_\_\_\_.


**Answer:** 6 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

$I = \int\frac{(x^2 - 1)}{(x^4 + 3x^2 + 1)\cdot\tan^{-1}\left(\frac{x^2 + 1}{x}\right)}dx + \int\frac{dx}{x^4 + 3x^2 + 1}$

$\Rightarrow \ln\left(\tan^{-1}\frac{x^2 + 1}{x}\right) + \frac{1}{2}\int\frac{\left(1 + \frac{1}{x^2}\right) - \left(1 - \frac{1}{x^2}\right)}{\left(x^2 + \frac{1}{x^2} + 3\right)}dx$ \quad (Let $\tan^{-1}\left(\frac{x^2 + 1}{x}\right) = t$)

$\Rightarrow \ln\left(\tan^{-1}\frac{x^2 + 1}{x}\right) + \frac{1}{2}\int\frac{\left(1 + \frac{1}{x^2}\right)}{\left(x - \frac{1}{x}\right)^2 + 5}dx - \frac{1}{2}\int\frac{\left(1 - \frac{1}{x^2}\right)}{\left(x + \frac{1}{x}\right)^2 + 1}dx$

$\Rightarrow \ln\left(\tan^{-1}\frac{x^2 + 1}{x}\right) + \frac{1}{2\sqrt{5}}\tan^{-1}\left(\frac{x^2 - 1}{\sqrt{5}x}\right) - \frac{1}{2}\tan^{-1}\left(\frac{x^2 + 1}{x}\right)$

$\Rightarrow \alpha = 1,\ \beta = \frac{1}{2\sqrt{5}},\ \gamma = \frac{1}{\sqrt{5}},\ \delta = -\frac{1}{2}$

$\Rightarrow 10(\alpha + \beta\gamma + \delta) = 6$


---

## Q30 · Matrices · OK · PDF page 19

Let $A = \begin{bmatrix} a_1 \\ a_2 \end{bmatrix}$ and $B = \begin{bmatrix} b_1 \\ b_2 \end{bmatrix}$ be two $2 \times 1$ matrices with real entries such that $A = XB$, where $X = \frac{1}{\sqrt{3}}\begin{bmatrix} 1 & -1 \\ 1 & k \end{bmatrix}$, and $k \in R$. If $a_1^2 + a_2^2 = \frac{2}{3}(b_1^2 + b_2^2)$ and $(k^2 + 1)b_2^2 \neq -2b_1b_2$, then the value of k is \_\_\_\_\_.


**Answer:** 1 (± 0)

> ⚠️ The PDF numbers the Numerical Value section 1 to 10 again; numbered 21 to 30 here to follow Section A.

**Solution:**

$XB = A$

$\frac{1}{\sqrt{3}}\begin{bmatrix} b_1 - b_2 \\ b_1 + kb_2 \end{bmatrix} = \begin{bmatrix} a_1 \\ a_2 \end{bmatrix}$

$b_1 - b_2 = \sqrt{3}a_1 \Rightarrow 3a_1^2 = b_1^2 + b_2^2 - 2b_1b_2$

$b_1 + kb_2 = \sqrt{3}a_2 \Rightarrow 3a_2^2 = b_1^2 + k^2b_2^2 + 2kb_1b_2$

$3(a_1^2 + a_2^2) = 2b_1^2 + (k^2 + 1)\,b_2^2 + 2b_1b_2(k - 1)$

$(k^2 - 1)\,b_2^2 + 2b_1b_2(k - 1) = 0$

$(k - 1)\left((k + 1)\,b_2^2 + 2b_1b_2\right) = 0$

$\Rightarrow k = 1$.
