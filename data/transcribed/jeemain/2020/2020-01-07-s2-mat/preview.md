# 7 Jan 2020 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-01-07-s2/vedantu_jee-main-2020-question-paper-7-january-evening.pdf`


---

## Q51 · Straight Lines · OK · PDF page 12

The locus of the mid-point of the perpendiculars drawn from points on the line, $x = 2y$ to the line $x = y$ is

- **(A)** $3x - 2y = 0$
- **(B)** $3x - 3y = 0$
- **(C)** $5x - 7y = 0$ ✅
- **(D)** $7x - 5y = 0$

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-01-07-s2-mat-q51/1.png" alt="Lines y = x and x = 2y from the origin. P(2a, a) on x = 2y; the perpendicular from P meets y = x at Q(b, b); the mid-point of PQ is (h, k).">

$m_{PQ} = \frac{k - \alpha}{h - 2\alpha} = -1 \Rightarrow k - \alpha = -h + 2\alpha \Rightarrow \alpha = \frac{h + k}{3}$ $\ldots(1)$

Also, $2h = 2\alpha + \beta$ and $2k = \alpha + \beta$

$\therefore 2h = \alpha + 2k \Rightarrow \alpha = 2h - 2k$ $\ldots(2)$

From equations (1) and (2), we have $\frac{h + k}{3} = 2(h - k)$

So, the required locus is $6x - 6y = x + y$, that is $5x = 7y$


---

## Q52 · Application of Integrals · OK · PDF page 12

The area (in sq. units) of the region $\{(x, y) \in \mathbb{R}^2 \mid 4x^2 \le y \le 8x + 12\}$ is

- **(A)** $\frac{127}{3}$
- **(B)** $\frac{125}{3}$
- **(C)** $\frac{128}{3}$ ✅
- **(D)** $\frac{124}{3}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-01-07-s2-mat-q52/1.png" alt="Parabola y = 4x^2 and the line y = 8x + 12 meeting at x = -1 and x = 3; the region between them is shaded.">

Solving $4x^2 = y$ and $y = 8x + 12$, we get

$4x^2 = 8x + 12 \Rightarrow x^2 - x - 3 = 0 \Rightarrow x^2 - 2x - 3 = 0 \Rightarrow (x + 1)(x - 3) = 0 \Rightarrow x = -1, 3$

So, the required area is calculated as follows.

$A = \int_{-1}^{3} (8x + 12 - 4x^2)\,dx = \left[\frac{8x^2}{2} + 12x - \frac{4x^3}{3}\right]_{-1}^{3} = \left(4(9) + 36 - 36\right) - \left(4 - 12 + \frac{4}{3}\right) = \frac{128}{3}$


---

## Q53 · Complex Numbers and Quadratic Equations · OK · PDF page 12

If $\frac{3 + i\sin\theta}{4 - i\cos\theta}$, $\theta \in [0, 2\pi]$, is a real number, then an argument of $\sin\theta + i\cos\theta$ is

- **(A)** $\pi - \tan^{-1}\left(\frac{3}{4}\right)$
- **(B)** $\tan^{-1}\left(\frac{4}{3}\right)$
- **(C)** $\pi - \tan^{-1}\left(\frac{4}{3}\right)$ ✅
- **(D)** $\tan^{-1}\left(\frac{3}{4}\right)$

**Answer:** C

**Solution:**

$z = \frac{(3 + i\sin\theta)}{(4 - i\cos\theta)} \times \frac{(4 + i\cos\theta)}{(4 + i\cos\theta)}$

Since it is purely real, imaginary part will be 0

$\Rightarrow 3\cos\theta + 4\sin\theta = 0$

$\Rightarrow \tan\theta = -\frac{3}{4}$

Now, $\arg(\sin\theta + i\cos\theta) = \pi + \tan^{-1}\left(\frac{\cos\theta}{\sin\theta}\right) = \pi + \tan^{-1}\left(-\frac{4}{3}\right) = \pi - \tan^{-1}\left(\frac{4}{3}\right)$


---

## Q54 · Probability · OK · PDF page 13

In a workshop there are five machines and the probability of any one of them to be out of service on a day is $\frac{1}{4}$. If the probability that at most two machines will be out of service on the same day is $\left(\frac{3}{4}\right)^3 k$, then $k$ is equal to

- **(A)** $\frac{17}{2}$
- **(B)** $\frac{17}{4}$
- **(C)** $\frac{17}{8}$ ✅
- **(D)** $4$

**Answer:** C

**Solution:**

The favourable cases are when no machine has any fault, when only one machine has a fault and when exactly two machines have faults.

So, the probability is as follows.

${}^5C_0\left(\frac{3}{4}\right)^5 + {}^5C_1\left(\frac{1}{4}\right)\left(\frac{3}{4}\right)^4 + {}^5C_2\left(\frac{1}{4}\right)^2\left(\frac{3}{4}\right)^3$

$= \frac{243}{1024} + \frac{405}{1024} + \frac{270}{1024} = \frac{918}{1024} = \frac{459}{512} = \frac{27 \times 17}{64 \times 8}$

$\therefore \left(\frac{3}{4}\right)^3 \times k = \left(\frac{3}{4}\right)^3 \times \frac{17}{8} \Rightarrow k = \frac{17}{8}$


---

## Q55 · Continuity and Differentiability · OK · PDF page 13

The value of $c$ in the Lagrange's mean value theorem for the function $f(x) = x^3 - 4x^2 + 8x + 11$, when $x \in [0, 1]$ is

- **(A)** $\frac{4 - \sqrt{5}}{3}$
- **(B)** $\frac{\sqrt{7} - 2}{3}$
- **(C)** $\frac{2}{3}$
- **(D)** $\frac{4 - \sqrt{7}}{3}$ ✅

**Answer:** D

> ⚠️ The paper prints this question's number as 65, which it also uses for a later question; it is Q55 (the answer key and Solution 55 treat it so).

**Solution:**

Since $f$ is a polynomial function, it is continuous and differentiable in the interval $[0, 1]$

Here, $f(0) = 11$ and $f(1) = 1 - 4 + 8 + 11 = 16$

Now, $f'(x) = 3x^2 - 8x + 8$

$\therefore f'(c) = \frac{f(1) - f(0)}{1 - 0} = \frac{16 - 11}{1} = 3c^2 - 8c + 8$

$3c^2 - 8c + 3 = 0 \Rightarrow c = \frac{8 \pm 2\sqrt{7}}{6} = \frac{4 \pm \sqrt{7}}{3} \Rightarrow c = \frac{4 - \sqrt{7}}{3} \in (0, 1)$


---

## Q56 · Complex Numbers and Quadratic Equations · OK · PDF page 13

Let $\alpha$ and $\beta$ be the roots of the equation $x^2 - x - 1 = 0$. If $p_k = (\alpha)^k + (\beta)^k$, $k \ge 1$, then which of the following statements is not true?

- **(A)** $p_5 = p_2 \cdot p_3$ ✅
- **(B)** $(p_1 + p_2 + p_3 + p_4 + p_5) = 26$
- **(C)** $p_3 = p_5 - p_4$
- **(D)** $p_5 = 11$

**Answer:** A

**Solution:**

We have $\alpha^5 = 5\alpha + 3$ and $\beta^5 = 5\beta + 3$

$P_5 = 5(\alpha + \beta) + 6 = 5(1) + 6 = 11$

Also, $P_2 = \alpha^2 + \beta^2 = \alpha + 1 + \beta + 1$

Now, $P_2 = 3$ and $P_3 = \alpha^3 + \beta^3 = 2\alpha + 1 + 2\beta + 1 = 2(1) + 2 = 4$

So, $P_2 \times P_3 = 12$

Clearly, $P_5 \ne P_2 \times P_3$


---

## Q57 · Conic Sections · OK · PDF page 13

Let the tangents drawn from the origin to the circle, $x^2 + y^2 - 8x - 4y + 16 = 0$ touch it at the point A and B. The $(AB)^2$ is equal to

- **(A)** $\frac{52}{5}$
- **(B)** $\frac{32}{5}$
- **(C)** $\frac{56}{5}$
- **(D)** $\frac{64}{5}$ ✅

**Answer:** D

**Solution:**

$L = \sqrt{S_1} = \sqrt{16} = 4$ and $R = \sqrt{16 + 4 - 16} = 2$

So, length of CoC $= \frac{2LR}{\sqrt{L^2 + R^2}} = \frac{2 \times 4 \times 2}{\sqrt{16 + 4}} = \frac{16}{\sqrt{20}}$, square of which is $\frac{64}{5}$


---

## Q58 · Integrals · OK · PDF page 14

The value of $\alpha$ for which $4\alpha \int_{-1}^{2} e^{-\alpha|x|}\,dx = 5$, is

- **(A)** $\log_e\left(\frac{3}{2}\right)$
- **(B)** $\log_e\left(\frac{4}{3}\right)$
- **(C)** $\log_e \sqrt{2}$
- **(D)** $\log_e 2$ ✅

**Answer:** D

**Solution:**

Consider $4\alpha\left\{\int_{-1}^{0} e^{\alpha x}\,dx + \int_{0}^{2} e^{-\alpha x}\,dx\right\} = 5$

$\Rightarrow 4\alpha\left\{\left(\frac{e^{\alpha x}}{\alpha}\right)_{-1}^{0} + \left|\frac{e^{-\alpha x}}{-\alpha}\right|_{0}^{2}\right\} = 5 \Rightarrow 4\alpha\left\{\left(\frac{1 - e^{-\alpha}}{\alpha}\right) - \left(\frac{e^{-2\alpha} - 1}{\alpha}\right)\right\} = 5 \Rightarrow 4\left(2 - e^{-\alpha} - e^{-2\alpha}\right) = 5$

Now, substituting $e^{-\alpha} = t$, we get the following.

$\Rightarrow 4t^2 + 4t - 3 = 0$

$\Rightarrow (2t + 3)(2t - 1) = 0$

$\Rightarrow e^{-\alpha} = \frac{1}{2}$

$\Rightarrow \alpha = \ln 2$


---

## Q59 · Continuity and Differentiability · OK · PDF page 14

Let $y = y(x)$ be a function of $x$ satisfying $y\sqrt{1 - x^2} = k\sqrt{1 - y^2}$ where $k$ is a constant and $y\left(\frac{1}{2}\right) = -\frac{1}{4}$. Then $\frac{dy}{dx}$ at $x = \frac{1}{2}$, is equal to:

- **(A)** $\frac{\sqrt{5}}{2}$
- **(B)** $-\frac{\sqrt{5}}{2}$ ✅
- **(C)** $\frac{2}{\sqrt{5}}$
- **(D)** $-\frac{\sqrt{5}}{4}$

**Answer:** B

**Solution:**

Given $x = \frac{1}{2}$ and $y = \frac{-1}{4}$, so $xy = \frac{-1}{8}$

Now, consider $y \times \frac{1(-2x)}{2\sqrt{-x^2}} + y' \times \sqrt{1 - x^2} = -\left\{1 \times \sqrt{1 - y^2} + \frac{x \times (-2y)}{2\sqrt{1 - y^2}}\,y'\right\}$

That is, $-\frac{xy}{\sqrt{1 - x^2}} + y'\sqrt{1 - x^2} = -\sqrt{1 - y^2} + \frac{xyy'}{\sqrt{1 - y^2}}$

or $y'\left(\sqrt{1 - x^2} - \frac{xy}{\sqrt{1 - y^2}}\right) = \frac{xy}{\sqrt{1 - x^2}} - \sqrt{1 - y^2}$

So, $y'\left(\frac{\sqrt{3}}{2} + \frac{1}{8 \times \frac{\sqrt{15}}{4}}\right) = \frac{-1}{8 \times \frac{\sqrt{3}}{2}} - \frac{\sqrt{15}}{4}$

This gives us $y'\left(\frac{\sqrt{45} + 1}{2\sqrt{15}}\right) = -\frac{\left(1 + \sqrt{45}\right)}{4\sqrt{3}} \Rightarrow y' = -\frac{\sqrt{5}}{2}$


---

## Q60 · Permutations and Combinations · OK · PDF page 14

The number of ordered pairs $(r, k)$ for which $6 \cdot {}^{35}C_r = (k^2 - 3) \cdot {}^{36}C_{r+1}$, where $k$ is an integer, is

- **(A)** $3$
- **(B)** $6$
- **(C)** $4$ ✅
- **(D)** $2$

**Answer:** C

**Solution:**

Consider the equation

$6 \cdot {}^{35}C_r = \frac{36}{r + 1} \times {}^{35}C_r\,(k^2 - 3) \Rightarrow k^2 - 3 = \frac{r + 1}{6} \Rightarrow k^2 = 3 + \frac{r + 1}{6}$

Here, $r$ can be 5, 35

$r = 5 \Rightarrow k = \pm 2$ and $r = 35 \Rightarrow k = \pm 3$

Hence, the number of order pairs is 4


---

## Q61 · Sequences and Series · OK · PDF page 14

Let $a_1, a_2, a_3, \ldots$ be a G.P. such that $a_1 \lt 0$, $a_1 + a_2 = 4$ and $a_3 + a_4 = 16$. If $\sum_{i=1}^{9} a_i = 4\lambda$ then $\lambda =$

- **(A)** $171$
- **(B)** $-513$
- **(C)** $\frac{511}{3}$
- **(D)** $-171$ ✅

**Answer:** D

**Solution:**

From the data in the question, we have

$a_1 + a_2 = 4 \Rightarrow a_1 + a_1 r = 4$ $\ldots$(i)

$a_3 + a_4 = 16 \Rightarrow a_1 r^2 + a_1 r^3 = 16$ $\ldots$(ii)

Solving these equations, we get $\frac{1}{r^2} + \frac{1}{4} \Rightarrow r^2 = 4 \Rightarrow r = \pm 2$

$r = 2 \Rightarrow a_1(1 + 2) = 4 \Rightarrow a_1 = \frac{4}{3}$

$r = -2 \Rightarrow a_1(1 - 2) = 4 \Rightarrow a_1 = -4$

Now, $\sum_{i=1}^{9} a_i = \frac{a_1(r^9 - 1)}{r - 1} = \frac{(-4)\left((-2)^9 - 1\right)}{-2 - 1} = \frac{4}{3}(-513) = 4\lambda$

So, $\lambda = -171$


---

## Q62 · Sets · OK · PDF page 15

Let A, B, C and D be four non-empty sets. The contrapositive statement of \"If $A \subseteq B$ and $B \subseteq D$, then $A \subseteq C$\" is

- **(A)** If $A \nsubseteq C$, then $A \subseteq B$ and $B \subseteq D$
- **(B)** If $A \nsubseteq C$, then $A \nsubseteq B$ and $B \subseteq D$
- **(C)** If $A \subseteq C$, then $B \subseteq A$ or $D \subseteq B$
- **(D)** If $A \nsubseteq C$, then $A \nsubseteq B$ or $B \nsubseteq D$ ✅

**Answer:** D

> ⚠️ The printed solution names the statements P, Q, R with different sets from the question (B \subset C, C \subset A); the answer is unaffected.

**Solution:**

Let $P = A \subset B$, $Q = B \subset C$ and $R = C \subset A$

Now, the contrapositive of $(P \wedge Q) \to R$ is $\sim R \to \sim(P \wedge Q)$,

That is, $\sim R \to \sim(P) \vee \sim(Q)$


---

## Q63 · Trigonometric Functions · OK · PDF page 15

If $\theta_1$ and $\theta_2$ be respectively the smallest and the largest values of $\theta$ in $(0, 2\pi) - \{\pi\}$ which satisfy the equation, $2\cot^2\theta - \frac{5}{\sin\theta} + 4 = 0$, then $\int_{\theta_1}^{\theta_2} \cos^2 3\theta\,d\theta$ is equal to

- **(A)** $\frac{\pi}{9}$
- **(B)** $\frac{\pi}{3} + \frac{1}{6}$
- **(C)** $\frac{2\pi}{3}$
- **(D)** $\frac{\pi}{3}$ ✅

**Answer:** D

**Solution:**

Consider $2\cot^2\theta - \frac{5}{\sin\theta} + 4 = 0 \Rightarrow \frac{2\cos^2\theta}{\sin^2\theta} - \frac{5}{\sin\theta} + 4 = 0$

That is, $2\cos^2\theta - 5\sin\theta + 4\sin^2\theta = 0$, $\sin\theta \ne 0$

$\Rightarrow 2\sin^2\theta - 5\sin\theta + 2 = 0 \Rightarrow (2\sin\theta - 1)(\sin\theta - 2) = 0$

$\therefore \sin\theta = \frac{1}{2} \Rightarrow \theta = \frac{\pi}{6}, \frac{5\pi}{6}$

$\therefore \int_{\pi/6}^{5\pi/6} \cos^2 3\theta\,d\theta = \int_{\pi/6}^{5\pi/6} \frac{1 + \cos 6\theta}{2}\,d\theta$

$= \frac{1}{2}\left[\theta + \frac{\sin 6\theta}{6}\right]_{\pi/6}^{5\pi/6}$

$= \frac{1}{2}\left[\frac{5\pi}{6} - \frac{\pi}{6} + \frac{1}{6}(0 - 0)\right]$

$= \frac{1}{2} \times \frac{4\pi}{6}$

$= \frac{\pi}{3}$


---

## Q64 · Vector Algebra · OK · PDF page 15

Let $\vec{a}, \vec{b}$ and $\vec{c}$ be three unit vectors such that $\vec{a} + \vec{b} + \vec{c} = \vec{0}$. If $\lambda = \vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a}$ and $\vec{d} = \vec{a}\times\vec{b} + \vec{b}\times\vec{c} + \vec{c}\times\vec{a}$, then the ordered pair, $(\lambda, \vec{d})$ is equal to

- **(A)** $\left(\frac{3}{2}, 3\vec{a}\times\vec{c}\right)$
- **(B)** $\left(-\frac{3}{2}, 3\vec{c}\times\vec{b}\right)$
- **(C)** $\left(\frac{3}{2}, 3\vec{b}\times\vec{c}\right)$
- **(D)** $\left(-\frac{3}{2}, 3\vec{a}\times\vec{b}\right)$ ✅

**Answer:** D

**Solution:**

$\left|\vec{a} + \vec{b} + \vec{c}\right|^2 = 0 \Rightarrow 3 + 2\left(\vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a}\right) = 0$

So, $\left(\vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a}\right) = \frac{-3}{2} \Rightarrow \lambda = \frac{-3}{2}$

$\vec{d} = \vec{a}\times\vec{b} + \vec{b}\times\left(-\vec{a} - \vec{b}\right) + \left(-\vec{a} - \vec{b}\right)\times\vec{a} = \vec{a}\times\vec{b} + \vec{a}\times\vec{b} + \vec{a}\times\vec{b}$

So, $\vec{d} = 3\left(\vec{a}\times\vec{b}\right)$


---

## Q65 · Application of Derivatives · OK · PDF page 15

Let $f(x)$ be a polynomial of degree 5 such that $x = \pm 1$ are its critical points. If $\lim_{x \to 0}\left(2 + \frac{f(x)}{x^3}\right) = 4$ then which one of the following is not true?

- **(A)** $x = 1$ is a point of minima and $x = -1$ is a point of maxima of $f$. ✅
- **(B)** $f(1) - 4f(-1) = 4$.
- **(C)** $x = 1$ is a point of maxima and $x = -1$ is a point of minimum of $f$.
- **(D)** $f$ is an odd function.

**Answer:** A

**Solution:**

Consider $f(x) = ax^5 + bx^4 + cx^3$

$\lim_{x \to 0}\left(2 + \frac{ax^5 + bx^4 + cx^3}{x^3}\right) = 4 \Rightarrow 2 + c = 4 \Rightarrow c = 2$

Now, $f'(1) = 0 \Rightarrow 5a + 4b + 6 = 0$ and $f'(-1) = 0 \Rightarrow 5a - 4b + 6 = 0$

Solving these, we get $a = -\frac{6}{5}$ and $b = 0$

So, $f(x) = \frac{-6}{5}x^5 + 2x^3$

$\therefore f'(x) = -6x^4 + 6x^2 = 6x^2(-x^2 + 1) = -6x^2(x + 1)(x - 1)$

Sign of $f'(x)$: negative for $x \lt -1$, positive for $-1 \lt x \lt 1$, negative for $x \gt 1$.

Clearly, $f$ has a minimum at $x = -1$ and a maximum at $x = 1$


---

## Q66 · Conic Sections · OK · PDF page 16

If $3x + 4y = 12\sqrt{2}$ is a tangent to the ellipse $\frac{x^2}{a^2} + \frac{y^2}{9} = 1$ for some $a \in \mathbb{R}$, then the distance between the foci of the ellipse is

- **(A)** $2\sqrt{2}$
- **(B)** $2\sqrt{7}$ ✅
- **(C)** $4$
- **(D)** $2\sqrt{5}$

**Answer:** B

**Solution:**

$3x + 4y = 12\sqrt{2} \Rightarrow 4y = -3x + 12\sqrt{2} \Rightarrow y = -\frac{3}{4}x + 3\sqrt{2}$

For tangency, we have $c^2 = a^2 m^2 + b^2$. So, we get the following.

$18 = a^2 \times \frac{9}{16} + 9 \Rightarrow a^2 \times \frac{9}{16} = 9 \Rightarrow a^2 = 16 \Rightarrow a = 4$

Now, eccentricity $e = \sqrt{1 - \frac{b^2}{a^2}} = \sqrt{1 - \frac{9}{16}} = \frac{\sqrt{7}}{4}$

$\therefore ae = \frac{\sqrt{7}}{4} \times 4 = \sqrt{7}$

So, the foci are $(\pm\sqrt{7}, 0)$ and hence, the distance between foci $= 2\sqrt{7}$


---

## Q67 · Differential Equations · OK · PDF page 16

Let $y = y(x)$ be the solution curve of the differential equation, $\left(y^2 - x\right)\frac{dy}{dx} = 1$, satisfying $y(0) = 1$. This curve intersects the x-axis at a point whose abscissa is

- **(A)** $2 - e$ ✅
- **(B)** $2 + e$
- **(C)** $-e$
- **(D)** $2$

**Answer:** A

**Solution:**

The equation $\frac{dy}{dx} + x = y^2$ is a linear differential equation.

The integrating factor is $\mathrm{IF} = e^{\int 1\,dy} = e^y$.

So, the solution is given by $x \cdot e^y = \int y^2 e^y\,dy = y^2 e^y - \int 2ye^y\,dy$

$\Rightarrow xe^y = y^2 e^y - 2\left(ye^y - e^y\right) + C \Rightarrow xe^y = y^2 e^y - 2ye^y + 2e^y + C \Rightarrow x = y^2 - 2y + 2 + ce^{-y}$

To find $c$, we substitute $y = 1$ at $x = 0$

This gives us $0 = 1 - 2 + 2 + \frac{c}{e} \Rightarrow c = -e$

So for $y = 0$, we have

$x = 0 - 0 + 2 = (-e)\left(e^{-0}\right) \Rightarrow x = 2 - e$


---

## Q68 · Determinants · OK · PDF page 16

Let $A = [a_{ij}]$ and $B = [b_{ij}]$ be two $3 \times 3$ real matrices such that $b_{ij} = (3)^{(i + j - 2)} a_{ji}$, where $i, j = 1, 2, 3$. If the determinant of $B$ is 81, then the determinant of $A$ is

- **(A)** $\frac{1}{9}$ ✅
- **(B)** $\frac{1}{81}$
- **(C)** $3$
- **(D)** $\frac{1}{3}$

**Answer:** A

**Solution:**

$|B| = \begin{vmatrix} b_{11} & b_{12} & b_{13} \\ b_{21} & b_{22} & b_{23} \\ b_{31} & b_{32} & b_{33} \end{vmatrix} = \begin{vmatrix} 3^0 a_{11} & 3^1 a_{12} & 3^2 a_{13} \\ 3^1 a_{21} & 3^2 a_{22} & 3^3 a_{23} \\ 3^2 a_{31} & 3^3 a_{32} & 3^4 a_{33} \end{vmatrix} \Rightarrow 81 = 3^3 \cdot 3 \cdot 3^2\,|A| \Rightarrow 3^4 = 3^6\,|A| \Rightarrow |A| = \frac{1}{9}$


---

## Q69 · Sequences and Series · OK · PDF page 16

If the sum of the first 40 terms of the series, $3 + 4 + 8 + 9 + 13 + 14 + 18 + 19 + \ldots$ is $(102)m$, then $m$ is equal to

- **(A)** $25$
- **(B)** $20$ ✅
- **(C)** $10$
- **(D)** $5$

**Answer:** B

**Solution:**

Given series is $S = 3 + 4 + 8 + 9 + 13 + 14 + 18 + 19 + \ldots$ up to 40 terms

That is, $S = 7 + 17 + 27 + 37 + 47 + \ldots$ up to 20 terms

$S_{40} = \frac{20}{2}\left[2 \times 7 + (19)10\right] = 10\left[14 + 190\right] = 10\left[204\right] = 2040 = (102)(20)$

$\therefore m = 20$


---

## Q70 · Binomial Theorem · OK · PDF page 16

The coefficient of $x^7$ in the expression $(1 + x)^{10} + x(1 + x)^9 + x^2(1 + x)^8 + \ldots + x^{10}$ is

- **(A)** $210$
- **(B)** $330$ ✅
- **(C)** $420$
- **(D)** $120$

**Answer:** B

**Solution:**

Consider $\frac{(1 + x)^{10}\left[1 - \left(\frac{x}{1 + x}\right)^{11}\right]}{\left(1 - \frac{x}{1 + x}\right)} = \frac{(1 + x)^{10}\left[(1 + x)^{11} - x^{11}\right]}{(1 + x)^{11}} \times \frac{1}{\frac{1}{(1 + x)}} = (1 + x)^{11} - x^{11}$

Coefficient of $x^7$ is ${}^{11}C_7 = {}^{11}C_4 = 330$


---

## Q71 · Three Dimensional Geometry · OK · PDF page 17

If the foot of the perpendicular drawn from the point $(1, 0, 3)$ on a line passing through $(\alpha, 7, 1)$ is $\left(\frac{5}{3}, \frac{7}{3}, \frac{17}{3}\right)$, then $\alpha$ is equal to


**Answer:** 4 (± 0)

**Solution:**

<img src="images/jeemain-2020-01-07-s2-mat-q71/1.png" alt="Point P(1, 0, 3) above a horizontal line L through the point (alpha, 7, 1); the foot of the perpendicular from P on L is Q(5/3, 7/3, 17/3).">

The line segment PQ is perpendicular to the line L.

So, we have the following condition.

$\left(1 - \frac{5}{3}\right)\left(\alpha - \frac{5}{3}\right) + \left(\frac{-7}{3}\right)\left(7 - \frac{7}{3}\right) + \left(3 - \frac{17}{3}\right)\left(1 - \frac{17}{3}\right) = 0$

$\Rightarrow \frac{-2\alpha}{3} + \frac{10}{9} - \frac{98}{9} + \frac{112}{9} = 0$

$\Rightarrow \frac{2\alpha}{3} = \frac{24}{9}$

$\Rightarrow \alpha = 4$


---

## Q72 · Continuity and Differentiability · OK · PDF page 17

If the function $f$ defined on $\left(-\frac{1}{3}, \frac{1}{3}\right)$ by $f(x) = \begin{cases} \frac{1}{x}\log_e\left(\frac{1 + 3x}{1 - 2x}\right), & \text{when } x \ne 0 \\ k, & \text{when } x = 0 \end{cases}$ is continuous, then $k$ is equal to


**Answer:** 5 (± 0)

**Solution:**

$\lim_{x \to 0} f(x) = \lim_{x \to 0}\left(\frac{1}{x}\ln\left(\frac{1 + 3x}{1 - 2x}\right)\right)$

$= \lim_{x \to 0}\left(\frac{\ln(1 + 3x)}{x} - \frac{\ln(1 - 2x)}{x}\right)$

$= \lim_{x \to 0}\left(\frac{3\ln(1 + 3x)}{3x} - \frac{2\ln(1 - 2x)}{-2x}\right)$

$= 3 + 2 = 5$

So, for $f(x)$ to be continuous if $f(0) = \lim_{x \to 0} f(x) = 5$


---

## Q73 · Statistics · OK · PDF page 17

If the mean and variance of eight numbers 3, 7, 9, 12, 13, 20, $x$ and $y$ be 10 and 25 respectively, then $x \cdot y$ is equal to


**Answer:** 54 (± 0)

**Solution:**

$\bar{x} = \frac{3 + 7 + 9 + 12 + 13 + 20 + x + y}{8} = 10 \Rightarrow x + y = 16$ $\ldots$(i)

$\sigma^2 = \frac{\sum (x_i)^2}{8} - \left(\bar{x}^2\right) = 25$

$\Rightarrow \frac{9 + 49 + 81 + 144 + 169 + 400 + x^2 + y^2}{8} - 100 = 25 \Rightarrow x^2 + y^2 = 148$ $\ldots$(ii)

Now, consider the following

$(x + y)^2 = (16)^2 \Rightarrow x^2 + y^2 + 2xy = 256 \Rightarrow xy = 54$


---

## Q74 · Determinants · OK · PDF page 17

If the system of linear equations,

$x + y + z = 6$

$x + 2y + 3z = 10$

$3x + 2y + \lambda z = \mu$

has more than two solutions, then $\mu - \lambda^2$ is equal to


**Answer:** 13 (± 0)

**Solution:**

The given system of equations may be interpreted as 3 planes in 3D space as follows.

$x + y + z = 6$ $\ldots$(1)

$x + 2y + 3z = 10$ $\ldots$(2)

$3x + 2y + \lambda z = \mu$ $\ldots$(3)

For planes (1) and (2), considering $y = 0$ gives us $x + z = 6$ and $x + 3z = 10$

Solving, we get $x = 4$ and $z = 2$, which represents the point $(4, 0, 2)$.

For planes (1) and (2), considering $z = 0$ gives us $x + y = 6$ and $x + 2y = 10$

Solving, we get $x = 2$ and $y = 4$, which represents the point $(2, 4, 0)$.

So, the plane $3x + 2y + \lambda z = \mu$ must pass through both $(2, 4, 0)$ and $(4, 0, 2)$

This gives us $6 + 8 = \mu \Rightarrow \mu = 14$

and $12 + 2\lambda = \mu$, that is, $12 + 2\lambda = 14 \Rightarrow \lambda = 1$

Thus, $\mu - \lambda^2 = 14 - 1 = 13$


---

## Q75 · Sets · OK · PDF page 17

Let $X = \{n \in \mathbb{N} : 1 \le n \le 50\}$. If $A = \{n \in X : n \text{ is a multiple of } 2\}$; $B = \{n \in X : n \text{ is a multiple of } 7\}$, then the number of elements in the smallest subset of $X$ containing both $A$ and $B$ is


**Answer:** 29 (± 0)

**Solution:**

$n(A \cup B) = n(A) + n(B) - n(A \cap B) = 25 + 7 - 3 = 29$
