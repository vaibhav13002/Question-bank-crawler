# 25 Jul 2021 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-07-25-s2/resonance_Mathematics.pdf`


---

## Q1 · Conic Sections · OK · PDF page 2

If a tangent to the ellipse $x^2 + 4y^2 = 4$ meets the tangents at the extremities of its major axis at B and C, then the circle with BC as diameter passes through the point :

- **(A)** $(-1, 1)$
- **(B)** $(\sqrt{3}, 0)$ ✅
- **(C)** $(1, 1)$
- **(D)** $(\sqrt{2}, 0)$

**Answer:** B

**Solution:**

<img src="images/jeemain-2021-07-25-s2-mat-q1/1.png" alt="Ellipse centred at the origin with the vertical tangent lines x = -2 and x = 2 on either side; a tangent at the point P(2cos theta, sin theta) on the upper part of the ellipse meets the line x = -2 at B and the line x = 2 at C">

Equation of ellipse is $\frac{x^2}{4} + \frac{y^2}{1} = 1$

Equation of tangent to the ellipse at the point P is $\frac{2\cos\theta\, x}{4} + \frac{y\sin\theta}{1} = 1$

Co-ordinates of $B\left(-2, \cot\frac{\theta}{2}\right)$ &amp; $C\left(2, \tan\frac{\theta}{2}\right)$

Equation of circle whose end points of diameter are B and C is

$(x - 2)(x + 2) + \left(y - \cot\frac{\theta}{2}\right)\left(y - \tan\frac{\theta}{2}\right) = 0$

$x^2 + y^2 - \left(\tan\frac{\theta}{2} + \cot\frac{\theta}{2}\right)y - 3 = 0$

at $y = 0,\ x = \pm\sqrt{3}$

Hence circle is passes through the point $(\pm\sqrt{3}, 0)$


---

## Q2 · Binomial Theorem · OK · PDF page 2

The sum of all those terms which are rational numbers in the expansion of $\left(2^{\frac{1}{3}} + 3^{\frac{1}{4}}\right)^{12}$ is :

- **(A)** 89
- **(B)** 27
- **(C)** 35
- **(D)** 43 ✅

**Answer:** D

**Solution:**

General term of $\left(2^{\frac{1}{3}} + 3^{\frac{1}{4}}\right)^{12} = T_{r+1} = {}^{12}C_r\,((2)^{1/3})^{12-r}\cdot(3^{1/4})^r$

$= {}^{12}C_r\,(2)^{\frac{12-r}{3}}\cdot(3)^{\frac{r}{4}}$

For rational numbers, both $\frac{12 - r}{3}$ &amp; $\frac{r}{4}$ must be integers simultaneously

Hence possible values of $r = 0$ or $12$

$\therefore$ Sum of rational numbers terms are ${}^{12}C_0\, 2^4 + {}^{12}C_{12}\, 3^3$

$= 16 + 27 = 43$


---

## Q3 · Probability · OK · PDF page 3

Let X be a random variable such that the probability function of a distribution is given by $P(x = 0) = \frac{1}{2}$, $P(X = j) = \frac{1}{3^j}$ $(j = 1, 2, 3, \ldots, \infty)$. Then the mean of the distribution and P(X is positive and even) respectively are :

- **(A)** $\frac{3}{4}$ and $\frac{1}{8}$ ✅
- **(B)** $\frac{3}{4}$ and $\frac{1}{9}$
- **(C)** $\frac{3}{8}$ and $\frac{1}{8}$
- **(D)** $\frac{3}{4}$ and $\frac{1}{16}$

**Answer:** A

**Solution:**

<table><tr><td>$x_i$</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>$\ldots$</td></tr><tr><td>$p_i$</td><td>$\frac{1}{2}$</td><td>$\frac{1}{3}$</td><td>$\frac{1}{3^2}$</td><td>$\frac{1}{3^3}$</td><td>$\frac{1}{3^4}$</td><td>$\frac{1}{3^5}$</td><td>$\ldots$</td></tr></table>

Mean of distribution $= \sum p_i x_i$

$M = \frac{1}{3} + \frac{2}{3^2} + \frac{3}{3^3} + \frac{4}{3^4} + \ldots$ ......... (1)

$\frac{M}{3} = \frac{1}{3^2} + \frac{2}{3^3} + \frac{3}{3^4} + \ldots$ ......... (2)

(1) − (2)

$\frac{2M}{3} = \frac{1}{3} + \frac{1}{3^2} + \frac{1}{3^3} + \frac{1}{3^4} + \ldots$

$\frac{2M}{3} = \frac{\frac{1}{3}}{1 - \frac{1}{3}} = \frac{1}{2} \Rightarrow M = \frac{3}{4}$

$p(x \text{ is positive and even}) = \frac{1}{3^2} + \frac{1}{3^4} + \frac{1}{3^6} + \ldots$

$= \frac{1}{8}$


---

## Q4 · Permutations and Combinations · OK · PDF page 3

If ${}^nP_r = {}^nP_{r+1}$ and ${}^nC_r = {}^nC_{r-1}$, then the value of r is equal to :

- **(A)** 1
- **(B)** 4
- **(C)** 3
- **(D)** 2 ✅

**Answer:** D

**Solution:**

${}^nC_r = {}^nC_{r-1} \Rightarrow \frac{n - r + 1}{r} = 1 \Rightarrow n + 1 = 2r$ ...... (1)

and ${}^nP_r = {}^nP_{r+1} \Rightarrow \frac{n!}{(n - r)!} = \frac{n!}{(n - r - 1)!}$

$\Rightarrow n - r = 1$ ...... (2)

Solving (1) &amp; (2) $n + 1 = 2(n - 1) \Rightarrow n = 3$ and $r = 2$


---

## Q5 · Continuity and Differentiability · OK · PDF page 4

If $f(x) = \begin{cases} \int_0^x (5 + |1 - t|)\,dt & ; \ x \gt 2 \\ 5x + 1 & ; \ x \le 2 \end{cases}$, then

- **(A)** $f(x)$ is everywhere differentiable
- **(B)** $f(x)$ is not differentiable at $x = 1$
- **(C)** $f(x)$ is continuous but not differentiable at $x = 2$ ✅
- **(D)** $f(x)$ is not continuous at $x = 2$

**Answer:** C

**Solution:**

LHL $= \lim_{x \to 2^-}(5x + 1) = 11$

RHL $= \lim_{x \to 2^+}\int_0^x (5 + |1 - t|)\,dt = \int_0^1 (5 + (1 - t))\,dt + \int_1^2 (5 - (1 - t))\,dt = 11$

$f(2) = 11$

So, $f(x)$ is continuous at $x = 2$

LHD at $x = 2$ is $\left.\frac{d}{dx}(5x + 1)\right|_{x=2} = 5$

RHD at $x = 2$ is $\left.\frac{d}{dx}\int_0^x (5 + |1 - t|)\,dt\right|_{x=2} = 6$

LHD $\ne$ RHD, so function is not differentiable at $x = 2$.


---

## Q6 · Differential Equations · OK · PDF page 4

Let $y = y(x)$ be the solution of the differential equation $x\,dy = (y + x^3\cos x)\,dx$ with $y(\pi) = 0$, then $y\left(\frac{\pi}{2}\right)$ is equal to :

- **(A)** $\frac{\pi^2}{4} + \frac{\pi}{2}$ ✅
- **(B)** $\frac{\pi^2}{2} - \frac{\pi}{4}$
- **(C)** $\frac{\pi^2}{2} + \frac{\pi}{4}$
- **(D)** $\frac{\pi^2}{4} - \frac{\pi}{2}$

**Answer:** A

**Solution:**

$\frac{x\,dy - y\,dx}{x^2} = x\cos x\,dx$

$\Rightarrow \int d\left(\frac{y}{x}\right) = \int x\cos x\,dx$

$\Rightarrow \frac{y}{x} = x\sin x + \cos x + c$

$\Rightarrow 0 = 0 - 1 + c \Rightarrow c = 1$

$\Rightarrow y = x^2\sin x + x\cos x + x$

$\Rightarrow f\left(\frac{\pi}{2}\right) = \frac{\pi^2}{4} + 0 + \frac{\pi}{2} = \frac{\pi^2}{4} + \frac{\pi}{2}$


---

## Q7 · Trigonometric Functions · OK · PDF page 5

The value of $\cot\frac{\pi}{24}$ is :

- **(A)** $\sqrt{2} - \sqrt{3} - 2 + \sqrt{6}$
- **(B)** $3\sqrt{2} - \sqrt{3} - \sqrt{6}$
- **(C)** $\sqrt{2} + \sqrt{3} + 2 - \sqrt{6}$
- **(D)** $\sqrt{2} + \sqrt{3} + 2 + \sqrt{6}$ ✅

**Answer:** D

**Solution:**

$\cot\theta = \frac{\cos\theta}{\sin\theta} = \frac{2\cos^2\theta}{2\sin\theta\cos\theta}$

$= \frac{1 + \cos 2\theta}{\sin 2\theta}$

$\therefore \cot\frac{\pi}{24} = \frac{1 + \cos\frac{\pi}{12}}{\sin\frac{\pi}{12}}$ $\left(\sin\frac{\pi}{12} = \frac{\sqrt{3} - 1}{2\sqrt{2}}\right.$ &amp; $\left.\cos\frac{\pi}{12} = \frac{\sqrt{3} + 1}{2\sqrt{2}}\right)$

$\Rightarrow \frac{1 + \frac{\sqrt{3} + 1}{2\sqrt{2}}}{\frac{\sqrt{3} - 1}{2\sqrt{2}}} = \frac{2\sqrt{2} + \sqrt{3} + 1}{\sqrt{3} - 1}$

$\Rightarrow \frac{(2\sqrt{2} + \sqrt{3} + 1)(\sqrt{3} + 1)}{2}$

$\Rightarrow \frac{2\sqrt{6} + 2\sqrt{2} + 3 + \sqrt{3} + \sqrt{3} + 1}{2} = \sqrt{6} + \sqrt{2} + \sqrt{3} + 2$


---

## Q8 · Determinants · OK · PDF page 6

The number of distinct real roots of $\begin{vmatrix} \sin x & \cos x & \cos x \\ \cos x & \sin x & \cos x \\ \cos x & \cos x & \sin x \end{vmatrix} = 0$ in the interval $-\frac{\pi}{4} \le x \le \frac{\pi}{4}$ is :

- **(A)** 3
- **(B)** 1 ✅
- **(C)** 4
- **(D)** 2

**Answer:** B

**Solution:**

$\begin{vmatrix} \sin x & \cos x & \cos x \\ \cos x & \sin x & \cos x \\ \cos x & \cos x & \sin x \end{vmatrix} = 0$

$R_1 \to R_1 + R_2 + R_3$

$\Rightarrow \begin{vmatrix} \sin x + 2\cos x & \sin x + 2\cos x & \sin x + 2\cos x \\ \cos x & \sin x & \cos x \\ \cos x & \cos x & \sin x \end{vmatrix} = 0$

$(\sin x + 2\cos x)\begin{vmatrix} 1 & 1 & 1 \\ \cos x & \sin x & \cos x \\ \cos x & \cos x & \sin x \end{vmatrix} = 0$

$C_2 \to C_2 - C_1,\ C_3 \to C_3 - C_1$

$(\sin x + 2\cos x)\begin{vmatrix} 1 & 0 & 0 \\ \cos x & \sin x - \cos x & 0 \\ \cos x & 0 & \sin x - \cos x \end{vmatrix} = 0$

$(\sin x + 2\cos x)(\sin x - \cos x)^2 = 0$

$\sin x = \cos x$ or $\sin x = -2\cos x$

$\tan x = 1$ or $\tan x = -2$

$\because x \in \left[-\frac{\pi}{4}, \frac{\pi}{4}\right]$

$x = \frac{\pi}{4}$


---

## Q9 · Statistics · OK · PDF page 6

The first of the two samples in a group has 100 items with mean 15 and standard deviation 3. If the whole group has 250 items with mean 15.6 and standard deviation $\sqrt{13.44}$, then the standard deviation of the second sample is :

- **(A)** 6
- **(B)** 5
- **(C)** 4 ✅
- **(D)** 8

**Answer:** C

**Solution:**

Combined mean $= 15.6$

$\therefore\ 15.6 = \frac{100 \times 15 + 150 \times \bar{x}_B}{250}$

$\Rightarrow \bar{x}_B = 16$ (mean of sample B)

Combined standard deviation $= \sqrt{13.44}$

$\Rightarrow$ combined variance $(\sigma^2) = 13.44$

$\sigma^2 = \frac{\sum x_i^2}{n} - (\bar{x})^2$

$13.44 = \frac{\sum x_i^2}{250} - 243.36$

$\Rightarrow \sum x_i^2 = 64200$ ..........(1)

for sample A

$9 = \frac{\sum x_{iA}^2}{100} - 225$

$\Rightarrow \sum x_{iA}^2 = 23400$

$\Rightarrow \sum x_{iB}^2 = 64200 - 23400 = 40800$

standard deviation of sample B will be

$\sqrt{\frac{\sum x_{iB}^2}{n_B} - (\bar{x}_B)^2} = \sqrt{\frac{40800}{150} - 256} = 4$ Ans.


---

## Q10 · Vector Algebra · OK · PDF page 7

If $|\vec{a}| = 2$, $|\vec{b}| = 5$ and $|\vec{a} \times \vec{b}| = 8$, then $|\vec{a} \cdot \vec{b}|$ is equal to :

- **(A)** 5
- **(B)** 6 ✅
- **(C)** 4
- **(D)** 3

**Answer:** B

**Solution:**

$|\vec{a} \times \vec{b}| = |\vec{a}||\vec{b}|\sin\theta$

$8 = 2 \times 5 \times \sin\theta$

$\sin\theta = \frac{4}{5} \Rightarrow \cos\theta = \pm\frac{3}{5} \Rightarrow |\cos\theta| = \frac{3}{5}$

$|\vec{a} \cdot \vec{b}| = |\vec{a}||\vec{b}||\cos\theta| = 2 \times 5 \times \frac{3}{5} = 6$


---

## Q11 · Integrals · OK · PDF page 8

The value of the integral $\int_{-1}^{1} \log\left(x + \sqrt{x^2 + 1}\right)dx$ is :

- **(A)** 1
- **(B)** 1
- **(C)** 0 ✅
- **(D)** -1

**Answer:** C

> ⚠️ The first two options are both printed as 1 in the source (the second is probably a misprint). The answer, option 3 (0), is not affected.

**Solution:**

$I = \int_{-1}^{1} \log\left(x + \sqrt{x^2 + 1}\right)dx$

$f(x) = \log\left(\sqrt{x^2 + 1} + x\right)$

$f(-x) = \log\left(\sqrt{x^2 + 1} - x\right)$

$= -f(x)$

So $f(x)$ is a odd function.

$\Rightarrow I = 0$


---

## Q12 · Binomial Theorem · OK · PDF page 8

If the greatest value of the term independent of 'x' in the expansion of $\left(x\sin\alpha + a\frac{\cos\alpha}{x}\right)^{10}$ is $\frac{10!}{(5!)^2}$, then the value of 'a' is equal to :

- **(A)** 1
- **(B)** 2 ✅
- **(C)** -1
- **(D)** -2

**Answer:** B

**Solution:**

General term of $\left(x\sin\alpha + a\frac{\cos\alpha}{x}\right)^{10}$ is $T_{r+1} = {}^{10}C_r(x\sin\alpha)^{10-r}\left(\frac{a\cos\alpha}{x}\right)^r$

$T_{r+1} = {}^{10}C_r(\sin\alpha)^{10-r}(\cos\alpha)^r \cdot a^r \cdot x^{10-2r}$

for term independent of x, $10 - 2r = 0 \Rightarrow r = 5$

$T_6 = {}^{10}C_5(\sin\alpha\cos\alpha)^5 \cdot a^5$

$T_6 = {}^{10}C_5\frac{(\sin 2\alpha)^5}{2^5} \cdot a^5$

$\Rightarrow T_6$ will be greatest at $\sin 2\alpha = 1$

$\Rightarrow \frac{10!}{(5!)^2} = {}^{10}C_5\left(\frac{a}{2}\right)^5$

$\Rightarrow a = 2$

Greatest value of term when $\sin 2\alpha = 1$

$2^5 = a^5$

$a = 2$


---

## Q13 · Complex Numbers and Quadratic Equations · OK · PDF page 9

The number of real solutions of the equation, $x^2 - |x| - 12 = 0$ is :

- **(A)** 3
- **(B)** 4
- **(C)** 2 ✅
- **(D)** 1

**Answer:** C

**Solution:**

$|x|^2 - |x| - 12 = 0$

$|x| = 4,\ -3$ (not possible)

$\Rightarrow |x| = 4 \Rightarrow x = \pm 4$

$\therefore$ Number of real solutions $= 2$


---

## Q14 · Relations and Functions · OK · PDF page 9

Consider functions $f : A \to B$ and $g : B \to C$ $(A, B, C \subseteq R)$ such that $(g \circ f)^{-1}$ exists, then :

- **(A)** $f$ is onto and $g$ is one-one
- **(B)** $f$ is one-one and $g$ is onto ✅
- **(C)** $f$ and $g$ both are onto
- **(D)** $f$ and $g$ both are one-one

**Answer:** B

**Solution:**

Let $f$ is not a one-one function then

Let $f(x_1) = f(x_2) = y \in B$ and $g(y) = z$

$\Rightarrow g \circ f(x_1) = g(f(x_1)) = g(y) = z$

and $g \circ f(x_2) = g(f(x_2)) = g(y) = z$

$\Rightarrow (g \circ f)^{-1}(z) = \langle x_1, x_2 \rangle$ does not exists

Hence $f$ must be one-one

Again let $g$ is not onto function and $f$ is one-one then clearly $(g \circ f)^{-1}$ does not exists.

Hence (2) correct.


---

## Q15 · Matrices · OK · PDF page 9

If $P = \begin{bmatrix} 1 & 0 \\ \frac{1}{2} & 1 \end{bmatrix}$, then $P^{50}$ is :

- **(A)** $\begin{bmatrix} 1 & 25 \\ 0 & 1 \end{bmatrix}$
- **(B)** $\begin{bmatrix} 1 & 50 \\ 0 & 1 \end{bmatrix}$
- **(C)** $\begin{bmatrix} 1 & 0 \\ 25 & 1 \end{bmatrix}$ ✅
- **(D)** $\begin{bmatrix} 1 & 0 \\ 50 & 1 \end{bmatrix}$

**Answer:** C

**Solution:**

$P^2 = \begin{bmatrix} 1 & 0 \\ \frac{1}{2} & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ \frac{1}{2} & 1 \end{bmatrix}$

$P^2 = \begin{bmatrix} 1 & 0 \\ \frac{2}{2} & 1 \end{bmatrix}$

$P^3 = \begin{bmatrix} 1 & 0 \\ \frac{3}{2} & 1 \end{bmatrix}$

Similarly

$P^{50} = \begin{bmatrix} 1 & 0 \\ \frac{50}{2} & 1 \end{bmatrix}$

$P^{50} = \begin{bmatrix} 1 & 0 \\ 25 & 1 \end{bmatrix}$


---

## Q16 · Vector Algebra · OK · PDF page 10

Let a, b and c be distinct positive numbers. If the vectors $a\hat{i} + a\hat{j} + c\hat{k}$, $\hat{i} + \hat{k}$ and $c\hat{i} + c\hat{j} + b\hat{k}$ are co-planar, then c is equal to :

- **(A)** $\sqrt{ab}$ ✅
- **(B)** $\frac{a + b}{2}$
- **(C)** $\frac{2}{\frac{1}{a} + \frac{1}{b}}$
- **(D)** $\frac{1}{a} + \frac{1}{b}$

**Answer:** A

**Solution:**

$\begin{vmatrix} 1 & 0 & 1 \\ a & a & c \\ c & c & b \end{vmatrix} = 0$

$1(ab - c^2) + 1(ac - ac) = 0 \Rightarrow ab = c^2$

$c = \sqrt{ab}$


---

## Q17 · Straight Lines · OK · PDF page 10

Let the equation of the pair of lines, $y = px$ and $y = qx$, can be written as $(y - px)(y - qx) = 0$. Then the equation of the pair of the angle bisectors of the lines $x^2 - 4xy - 5y^2 = 0$ is :

- **(A)** $x^2 + 4xy - y^2 = 0$
- **(B)** $x^2 - 3xy - y^2 = 0$
- **(C)** $x^2 + 3xy + y^2 = 0$
- **(D)** $x^2 + 3xy - y^2 = 0$ ✅

**Answer:** D

**Solution:**

Equation of angle bisector of homogeneous equation of pair of straight line $ax^2 + 2hxy + by^2$ is

$\frac{x^2 - y^2}{a - b} = \frac{xy}{h}$

for $x^2 - 4xy - 5y^2 = 0$

$a = 1,\ h = -2,\ b = -5$

so, equation of angle bisector is

$\frac{x^2 - y^2}{1 - (-5)} = \frac{xy}{-2} \Rightarrow x^2 - y^2 + 3xy = 0$

so, combined equation of angle bisector is $x^2 + 3xy - y^2 = 0$


---

## Q18 · Sets · NEEDS_REVIEW · PDF page 11

Consider the statement &quot;The match will be played only if the weather is good and ground is not wet&quot;. Select the correct negation from the following :

- **(A)** The match will be played and weather is not good or ground is wet.
- **(B)** The match will not be played or weather is good and ground is not wet.
- **(C)** If the match will not be played, then either weather is not good or ground is wet.
- **(D)** The match will not be played and weather is not good and ground is wet. ✅

**Answer:** D

> ⚠️ The source's answer key says (4), but its own working ends with 'The match will be played and weather is not good or ground is wet', which is option (1). The answer is given here as printed in the key (D); NTA's final key for this question should be checked.

**Solution:**

$p$ : The match will be played

$q$ : Weather is good

$r$ : ground is not wet

$\sim[p \to (q \wedge r)] = p \wedge \sim(q \wedge r)$

$= p \wedge (\sim q \vee \sim r)$

The match will be played and weather is not good or ground is wet.


---

## Q19 · Binomial Theorem · OK · PDF page 11

The lowest integer which is greater than $\left(1 + \frac{1}{10^{100}}\right)^{10^{100}}$ is \_\_\_\_\_\_\_\_\_\_\_\_.

- **(A)** 4
- **(B)** 3 ✅
- **(C)** 1
- **(D)** 2

**Answer:** B

**Solution:**

Let $10^{100} = n$

So, $\left(1 + \frac{1}{n}\right)^n = {}^nC_0 + {}^nC_1\left(\frac{1}{n}\right) + {}^nC_2\left(\frac{1}{n}\right)^2 + {}^nC_3\left(\frac{1}{n}\right)^3 + \ldots$

$= 1 + 1 + \frac{n(n - 1)}{2n^2} + \frac{n(n - 1)(n - 2)}{6n^3} + \ldots$

$\Rightarrow \left(1 + \frac{1}{n}\right)^n \gt 2$

Also $\lim_{n \to \infty}\left(1 + \frac{1}{n}\right)^n = e \lt 3$.


---

## Q20 · Sequences and Series · OK · PDF page 11

If [x] be the greatest integer less than or equal to x, then $\sum_{n=8}^{100}\left[\frac{(-1)^n n}{2}\right]$ is equal to :

- **(A)** -2
- **(B)** 2
- **(C)** 4 ✅
- **(D)** 0

**Answer:** C

**Solution:**

$\sum_{n=8}^{100}\left[(-1)^n\frac{n}{2}\right] \Rightarrow [4] + [-4.5] + [5] + [-5.5] + \ldots\ldots [49] + [-49.5] + [50]$

where each pair $[4] + [-4.5],\ [5] + [-5.5],\ \ldots$ equals $-1$

$\Rightarrow -1 \times 46 + 50 = 4$


---

## Q21 · Probability · OK · PDF page 12

A fair coin is tossed n-times such that the probability of getting at least one head is at least 0.9. Then the minimum value of n is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 1.

**Solution:**

$1 - \left(\frac{1}{2}\right)^n \gt 0.9 \Rightarrow 0.1 \gt \left(\frac{1}{2}\right)^n \Rightarrow n = 4$


---

## Q22 · Vector Algebra · OK · PDF page 12

If $(\vec{a} + 3\vec{b})$ is perpendicular to $(7\vec{a} - 5\vec{b})$ and $(\vec{a} - 4\vec{b})$ is perpendicular to $(7\vec{a} - 2\vec{b})$, then the angle between $\vec{a}$ and $\vec{b}$ (in degrees) is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 60 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 2.

**Solution:**

$(\vec{a} + 3\vec{b}) \cdot (7\vec{a} - 5\vec{b}) = 0$

$7|\vec{a}|^2 - 15|\vec{b}|^2 + 16\,\vec{a} \cdot \vec{b} = 0$ ....... (1)

$(\vec{a} - 4\vec{b}) \cdot (7\vec{a} - 2\vec{b}) = 0$

$7|\vec{a}|^2 + 8|\vec{b}|^2 - 30\,\vec{a} \cdot \vec{b} = 0$ ....... (2)

Equation (1) × 30

$210|\vec{a}|^2 - 450|\vec{b}|^2 + 480\,\vec{a} \cdot \vec{b} = 0$ ....... (3)

Equation (2) × 16

$112|\vec{a}|^2 + 128|\vec{b}|^2 - 480\,\vec{a} \cdot \vec{b} = 0$ ....... (4)

(3) + (4)

$332|\vec{a}|^2 - 332|\vec{b}|^2 = 0$

$|\vec{a}|^2 = |\vec{b}|^2$

$|\vec{a}| = |\vec{b}|$

From equation (2)

$15|\vec{a}|^2 = 30\,\vec{a} \cdot \vec{b}$

$15|\vec{a}|^2 = 30|\vec{a}||\vec{b}|\cos\theta$

$\cos\theta = \frac{15}{30} = \frac{1}{2}$

$\theta = 60^\circ$


---

## Q23 · Binomial Theorem · OK · PDF page 12

If the co-efficients of $x^7$ and $x^8$ in the expansion of $\left(2 + \frac{x}{3}\right)^n$ are equal, then the value of n is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 55 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 3.

**Solution:**

$\left(2 + \frac{x}{3}\right)^n = \sum_{r=0}^{n}{}^nC_r\,2^{n-r}\left(\frac{x}{3}\right)^r$

Coefficient of $x^7 = {}^nC_7\,2^{n-7}\cdot\left(\frac{1}{3}\right)^7$

Coefficient of $x^8 = {}^nC_8\,2^{n-8}\cdot\left(\frac{1}{3}\right)^8$

$\therefore\ {}^nC_7\,\frac{2^{n-7}}{3^7} = {}^nC_8\,\frac{2^{n-8}}{3^8}$

$\Rightarrow {}^nC_7 \cdot 6 = {}^nC_8$

$\Rightarrow \frac{6 \cdot n!}{7!\,(n - 7)!} = \frac{n!}{8!\,(n - 8)!}$

$\Rightarrow 48 = n - 7 \Rightarrow n = 55$


---

## Q24 · Three Dimensional Geometry · OK · PDF page 13

If the lines $\frac{x - k}{1} = \frac{y - 2}{2} = \frac{z - 3}{3}$ and $\frac{x + 1}{3} = \frac{y + 2}{2} = \frac{z + 3}{1}$ are co-planar, then the value of k is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 4.

**Solution:**

$\begin{vmatrix} k + 1 & 2 + 2 & 3 + 3 \\ 1 & 2 & 3 \\ 3 & 2 & 1 \end{vmatrix} = 0$

$\Rightarrow (k + 1)(-4) - 4(-8) + 6(2 - 6) = 0$

$\Rightarrow (k + 1)(-4) = -8$

$k = 1$.


---

## Q25 · Limits and Derivatives · OK · PDF page 13

Consider the function $f(x) = \begin{cases} \frac{P(x)}{\sin(x - 2)}, & x \ne 2 \\ 7, & x = 2 \end{cases}$ where $P(x)$ is a polynomial such that $P''(x)$ is always a constant and $P(3) = 9$. If $f(x)$ is continuous at $x = 2$, then $P(5)$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 39 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 5.

**Solution:**

$P(x) = K(x - 2)(x - \beta)$

$\lim_{x \to 2} f(x) = \lim_{x \to 2}\frac{K(x - 2)(x - \beta)}{\sin(x - 2)}$

$\Rightarrow K(2 - \beta) = 7$ ....(1)

and $P(3) = K(3 - 2)(3 - \beta) = 9$

$K(3 - \beta) = 9$ ......(2)

Divide equation (1) by (2)

$\frac{2 - \beta}{3 - \beta} = \frac{7}{9} \Rightarrow \beta = \frac{-3}{2}$

So, $K = 2$

Then $P(x) = 2(x - 2)\left(x + \frac{3}{2}\right)$

$P(5) = 2 \times (5 - 2) \times \left(5 + \frac{3}{2}\right) = 39$


---

## Q26 · Application of Derivatives · OK · PDF page 14

If a rectangle is inscribed in an equilateral triangle of side length $2\sqrt{2}$ as shown in the figure, then the square of the largest area of such a rectangle is \_\_\_\_\_\_\_\_\_\_\_\_.

<img src="images/jeemain-2021-07-25-s2-mat-q26/1.png" alt="Equilateral triangle with its base at the bottom and a rectangle inscribed in it, the rectangle's base lying on the triangle's base and its two upper corners touching the two slanted sides">


**Answer:** 3 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 6.

**Solution:**

<img src="images/jeemain-2021-07-25-s2-mat-q26/2.png" alt="Equilateral triangle ABC with B at the bottom left and C at the bottom right; the inscribed rectangle DFGE has D on AB, F on AC and E, G on BC; angle B is marked 60 degrees, the height DE is marked h and the base EG is marked x">

Area of rectangle $= x \cdot h$ ......(i)

from $\triangle BDE$

$h = BE\tan 60^\circ$

$h = \frac{(2\sqrt{2} - x)}{2}\cdot\sqrt{3}$ ......(ii)

So area, $A = \frac{\sqrt{3}}{2}(2\sqrt{2}\,x - x^2)$

For maxima $\frac{dA}{dx} = \frac{\sqrt{3}}{2}(2\sqrt{2} - 2x) = 0$

$\Rightarrow x = \sqrt{2}$

From (ii) $h = \sqrt{\frac{3}{2}}$

Area $= x \cdot h = \sqrt{3}$

$(\text{Area})^2 = 3$


---

## Q27 · Complex Numbers and Quadratic Equations · OK · PDF page 15

If $a + b + c = 1$, $ab + bc + ca = 2$ and $abc = 3$, then the value of $a^4 + b^4 + c^4$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 13 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 7.

**Solution:**

$(a + b + c)^2 = 1$

$\Rightarrow a^2 + b^2 + c^2 + 2(ab + bc + ca) = 1$

$\Rightarrow a^2 + b^2 + c^2 = -3$ ....(i)

$\Rightarrow ab + bc + ca = 2$ ....(ii)

Squaring of equation (ii),

$\Rightarrow a^2b^2 + b^2c^2 + c^2a^2 + 2(ab^2c + bc^2a + ca^2b) = 4$

$\Rightarrow a^2b^2 + b^2c^2 + c^2a^2 + 2abc(a + b + c) = 4$

$\Rightarrow a^2b^2 + b^2c^2 + c^2a^2 + 6 = 4$

$\Rightarrow a^2b^2 + b^2c^2 + c^2a^2 = -2$ ....(iii)

Squaring of equation (i),

$\Rightarrow a^4 + b^4 + c^4 + 2(a^2b^2 + b^2c^2 + c^2a^2) = 9$

$\Rightarrow a^4 + b^4 + c^4 - 4 = 9$

$\Rightarrow a^4 + b^4 + c^4 = 13$


---

## Q28 · Differential Equations · OK · PDF page 15

Let a curve $y = f(x)$ pass through the point $(2, (\log_e 2)^2)$ and have slope $\frac{2y}{x\log_e x}$ for all positive real value of x. Then the value of $f(e)$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 8.

**Solution:**

Slope of $f(x)$ is $\frac{2y}{x\log_e x}$

$\frac{dy}{dx} = \frac{2y}{x\log_e x}$

$\frac{dy}{2y} = \frac{2\,dx}{x\log_e x}$

Let $\log_e x = t$, $\frac{1}{x}dx = dt$

$\ln y = 2\ln(\ln x) + \ln C$

$\ln y = \ln\frac{(\ln x)^2}{C}$

$y = \frac{(\ln x)^2}{C}$

$y(x)$ passes through the point $(2, (\log_e 2)^2)$

$(\ln 2)^2 = \frac{(\ln 2)^2}{C}$

$C = 1$

$y = (\ln x)^2$

$f(x) = (\ln x)^2$

$f(e) = (\ln e)^2 = 1$


---

## Q29 · Binomial Theorem · OK · PDF page 16

Let $n \in N$ and [x] denote the greatest integer less than or equal to x. If the sum of $(n + 1)$ terms ${}^nC_0,\ 3\cdot{}^nC_1,\ 5\cdot{}^nC_2,\ 7\cdot{}^nC_3,\ \ldots\ldots$ is equal to $2^{100}\cdot 101$, then $2\left[\frac{n - 1}{2}\right]$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 98 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 9.

**Solution:**

${}^nC_0 + 3\cdot{}^nC_1 + 5\cdot{}^nC_2 + 7\cdot{}^nC_3 + \ldots\ldots\ (n + 1)$ terms $= \sum_{r=0}^{n}(2r + 1)\cdot{}^nC_r$

$= 2\sum_{r=0}^{n} r\cdot{}^nC_r + \sum_{r=0}^{n}{}^nC_r$

$= 2n\cdot 2^{n-1} + 2^n = (n + 1)\cdot 2^n = (100 + 1)\,2^{100}$

$\Rightarrow n = 100$

$\Rightarrow 2\left[\frac{n - 1}{2}\right] = 2\left[\frac{99}{2}\right] = 2 \times 49 = 98$


---

## Q30 · Conic Sections · OK · PDF page 16

The equation of a circle is $\text{Re}(z^2) + 2(\text{Im}(z))^2 + 2\,\text{Re}(z) = 0$, where $z = x + iy$. A line which passes through the center of the given circle and the vertex of the parabola, $x^2 - 6x - y + 13 = 0$, has y-intercept equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 10.

**Solution:**

$z = (x + iy)$

So, $z^2 = x^2 - y^2 + i2xy$

Now $x^2 - y^2 + 2y^2 + 2x = 0$

$x^2 + y^2 + 2x = 0 \Rightarrow$ centre $= (-1, 0)$ and $x^2 - 6x - y + 13 = 0$

$(x - 3)^2 = (y - 4)$

Vertex $(3, 4)$

$\therefore$ Equation of line is $(y - 0) = \frac{4 - 0}{3 + 1}(x + 1) \Rightarrow 4y = 4(x + 1)$

$x - y + 1 = 0 \Rightarrow \frac{x}{-1} + \frac{y}{1} = 1$
