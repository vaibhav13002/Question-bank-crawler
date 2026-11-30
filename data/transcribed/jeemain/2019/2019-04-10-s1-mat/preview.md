# 10 Apr 2019 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-10-s1/careerpoint_que_1733380852.pdf`


---

## Q1 · Straight Lines · OK · PDF page 25

The region represented by $|x - y| \leq 2$ and $|x + y| \leq 2$ is bounded by a :

- **(A)** rhombus of area $8\sqrt{2}$ sq. units
- **(B)** square of side length $2\sqrt{2}$ units ✅
- **(C)** square of area 16 sq. units
- **(D)** rhombus of side length 2 units

**Answer:** B

**Solution:**

shown figure is square with side length $2\sqrt{2}$.

<img src="images/jeemain-2019-04-10-s1-mat-q1/1.png" alt="the square with vertices (0, 2), (2, 0), (0, -2) and (-2, 0) drawn on the x and y axes">


---

## Q2 · Trigonometric Functions · OK · PDF page 25

All the pairs $(x, y)$ that satisfy the inequality $2^{\sqrt{\sin^2 x - 2\sin x + 5}} \cdot \dfrac{1}{4^{\sin^2 y}} \leq 1$ also satisfy the equation

- **(A)** $\sin x = |\sin y|$ ✅
- **(B)** $\sin x = 2\sin y$
- **(C)** $2\sin x = \sin y$
- **(D)** $2|\sin x| = 3\sin y$

**Answer:** A

**Solution:**

$2^{\sqrt{\sin^2 x - 2\sin x + 5}} \cdot 4^{-\sin^2 y} \leq 1$

$\Rightarrow 2^{\sqrt{(\sin x - 1)^2 + 4}} \leq 4^{\sin^2 y}$

$\underbrace{\sqrt{\underbrace{(\sin x - 1)^2}_{\geq 0} + 4}}_{\geq 2} \leq \underbrace{2\sin^2 y}_{\leq 2}$

this is possible only if $\sin x = 1$ and $|\sin y| = 1$


---

## Q3 · Complex Numbers and Quadratic Equations · OK · PDF page 26

If $\alpha$ and $\beta$ are the roots of the quadratic equation, $x^2 + x\sin\theta - 2\sin\theta = 0$, $\theta \in \left(0, \dfrac{\pi}{2}\right)$, then $\dfrac{\alpha^{12} + \beta^{12}}{\left(\alpha^{-12} + \beta^{-12}\right)\cdot(\alpha - \beta)^{24}}$ is equal to :

- **(A)** $\dfrac{2^{12}}{(\sin\theta - 8)^6}$
- **(B)** $\dfrac{2^6}{(\sin\theta + 8)^{12}}$
- **(C)** $\dfrac{2^{12}}{(\sin\theta + 8)^{12}}$ ✅
- **(D)** $\dfrac{2^{12}}{(\sin\theta - 4)^{12}}$

**Answer:** C

**Solution:**

$x^2 + x\sin\theta - 2\sin\theta = 0$ has roots $\alpha, \beta$

$\alpha + \beta = -\sin\theta$

$\alpha\beta = -2\sin\theta$

Now, $\dfrac{\alpha^{12} + \beta^{12}}{\left(\dfrac{1}{\alpha^{12}} + \dfrac{1}{\beta^{12}}\right)\cdot(\alpha - \beta)^{24}} = \dfrac{(\alpha\beta)^{12}}{(\alpha - \beta)^{24}}$

$= \dfrac{(\alpha\beta)^{12}}{\left((\alpha + \beta)^2 - 4\alpha\beta\right)^{12}}$

$= \left(\dfrac{\alpha\beta}{(\alpha + \beta)^2 - 4\alpha\beta}\right)^{12}$

$= \left(\dfrac{-2\sin\theta}{\sin^2\theta + 8\sin\theta}\right)^{12}$

$= \dfrac{2^{12}}{(\sin\theta + 8)^{12}}$


---

## Q4 · Complex Numbers and Quadratic Equations · OK · PDF page 26

If $a > 0$ and $z = \dfrac{(1 + i)^2}{a - i}$, has magnitude $\sqrt{\dfrac{2}{5}}$, then $\bar{z}$ is equal to :

- **(A)** $-\dfrac{1}{5} + \dfrac{3}{5}i$
- **(B)** $-\dfrac{1}{5} - \dfrac{3}{5}i$ ✅
- **(C)** $\dfrac{1}{5} - \dfrac{3}{5}i$
- **(D)** $-\dfrac{3}{5} - \dfrac{1}{5}i$

**Answer:** B

**Solution:**

$z = \dfrac{(1 + i)^2}{a - i} = \dfrac{2i(a + i)}{a^2 + 1}$

$|z| = \dfrac{2}{\sqrt{a^2 + 1}} = \sqrt{\dfrac{2}{5}} \Rightarrow a = 3$

$\therefore\ \bar{z} = \dfrac{-2i(3 - i)}{10}$

$\Rightarrow \dfrac{-1 - 3i}{5}$


---

## Q5 · Differential Equations · OK · PDF page 27

If $y = y(x)$ is the solution of the differential equation $\dfrac{dy}{dx} = (\tan x - y)\sec^2 x$, $x \in \left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right)$, such that $y(0) = 0$, then $y\left(-\dfrac{\pi}{4}\right)$ is equal to :

- **(A)** $\dfrac{1}{2} - e$
- **(B)** $e - 2$ ✅
- **(C)** $2 + \dfrac{1}{e}$
- **(D)** $\dfrac{1}{e} - 2$

**Answer:** B

**Solution:**

$\dfrac{dy}{dx} = (\tan x - y)\sec^2 x$

$\dfrac{dy}{dx} + y\sec^2 x = \tan x\sec^2 x$

Let $\tan x = t \Rightarrow \sec^2 x = \dfrac{dt}{dx}$

$\therefore\ \dfrac{dy}{dt} = (t - y)$

$\dfrac{dy}{dt} + y = t$ (Linear differential equation)

After solving we get

$ye^t = e^t(t - 1) + c$

$\Rightarrow y = (\tan x - 1) + ce^{-\tan x}$

$y(0) = 0 \Rightarrow c = 1$

$y = \tan x - 1 + e^{-\tan x}$

So, $y\left(-\dfrac{\pi}{4}\right) = e - 2$


---

## Q6 · Three Dimensional Geometry · OK · PDF page 27

If the length of the perpendicular from the point $(\beta, 0, \beta)$ $(\beta \neq 0)$ to the line, $\dfrac{x}{1} = \dfrac{y - 1}{0} = \dfrac{z + 1}{-1}$ is $\sqrt{\dfrac{3}{2}}$, then $\beta$ is equal to :

- **(A)** 2
- **(B)** 1
- **(C)** -2
- **(D)** -1 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-04-10-s1-mat-q6/1.png" alt="point B(beta, 0, beta) above a horizontal line, with the perpendicular BC dropped to the line at C(lambda, 1, minus lambda minus 1), right angle marked at C, and the point A(0, 1, -1) further along the line">

$\dfrac{x}{1} = \dfrac{y - 1}{0} = \dfrac{z + 1}{-1} = \lambda$

A point on this line is $A(0, 1, -1)$

$\overrightarrow{AC} \cdot \overrightarrow{BC} = 0$

we get $\lambda = -\dfrac{1}{2}$

$\therefore\ C \equiv \left(-\dfrac{1}{2}, 1, -\dfrac{1}{2}\right)$

$|\overrightarrow{BC}| = \sqrt{\dfrac{2}{3}}$

$\sqrt{\left(\beta + \dfrac{1}{2}\right)^2 + (1)^2 + \left(\beta + \dfrac{1}{2}\right)^2} = \sqrt{\dfrac{2}{3}}$

$\therefore\ \beta = 0, -1$

$\beta = -1\ (\beta \neq 0)$


---

## Q7 · Determinants · OK · PDF page 28

If $\Delta_1 = \begin{vmatrix} x & \sin\theta & \cos\theta \\ -\sin\theta & -x & 1 \\ \cos\theta & 1 & x \end{vmatrix}$ and $\Delta_2 = \begin{vmatrix} x & \sin 2\theta & \cos 2\theta \\ -\sin 2\theta & -x & 1 \\ \cos 2\theta & 1 & x \end{vmatrix}$, $x \neq 0$ ; then for all $\theta \in \left(0, \dfrac{\pi}{2}\right)$ :

- **(A)** $\Delta_1 - \Delta_2 = x(\cos 2\theta - \cos 4\theta)$
- **(B)** $\Delta_1 + \Delta_2 = -2x^3$ ✅
- **(C)** $\Delta_1 + \Delta_2 = -2(x^3 + x - 1)$
- **(D)** $\Delta_1 - \Delta_2 = -2x^3$

**Answer:** B

**Solution:**

$\Delta_1 = \begin{vmatrix} x & \sin\theta & \cos\theta \\ -\sin\theta & -x & 1 \\ \cos\theta & 1 & x \end{vmatrix}$

$= x(-x^2 - 1) - \sin\theta(-x\sin\theta - \cos\theta) + \cos\theta(-\sin\theta + x\cos\theta)$

$\Rightarrow -x^3$

$\Delta_2 = \begin{vmatrix} x & \sin 2\theta & \cos 2\theta \\ -\sin 2\theta & -x & 1 \\ \cos 2\theta & 1 & x \end{vmatrix}$

$\Rightarrow -x^3$

$\Delta_1 + \Delta_2 = -2x^3$


---

## Q8 · Probability · OK · PDF page 28

Assume that each born child is equally likely to be a boy or a girl. If two families have two children each, then the conditional probability that all children are girls given that at least two are girls is :

- **(A)** $\dfrac{1}{10}$
- **(B)** $\dfrac{1}{17}$
- **(C)** $\dfrac{1}{11}$ ✅
- **(D)** $\dfrac{1}{12}$

**Answer:** C

**Solution:**

$P(\text{Boy}) = P(\text{girl}) = \dfrac{1}{2}$

Required probability $= \dfrac{\text{all four girls}}{\text{At least two girls}}$

$= \dfrac{\left(\dfrac{1}{2}\right)^4}{\left(\dfrac{1}{2}\right)^4 + {}^4C_3\left(\dfrac{1}{2}\right)^4 + {}^4C_2\left(\dfrac{1}{2}\right)^4}$

$= \dfrac{1}{11}$


---

## Q9 · Sets · OK · PDF page 28

Which one of the following Boolean expressions is a tautology ?

- **(A)** $(p \vee q) \wedge (\sim p \vee \sim q)$
- **(B)** $(p \vee q) \vee (p \vee \sim q)$ ✅
- **(C)** $(p \wedge q) \vee (p \wedge \sim q)$
- **(D)** $(p \vee q) \wedge (p \vee \sim q)$

**Answer:** B

**Solution:**

from options

$(p \vee q) \wedge (\sim p \vee \sim q) \equiv (p \vee q) \wedge \sim(p \wedge q) \rightarrow$ Not a tautology

$(p \vee q) \vee (p \vee \sim q) \equiv p \vee (q \vee \sim q) \rightarrow$ tautology

$(p \wedge q) \vee (p \wedge \sim q) \equiv p \wedge (q \vee \sim q) \rightarrow$ Not a tautology

$(p \vee q) \wedge (p \vee \sim q) \equiv p \vee (q \wedge \sim q) \rightarrow$ Not a tautology


---

## Q10 · Relations and Functions · OK · PDF page 29

Let $f(x) = x^2$, $x \in R$. For any $A \subseteq R$, define $g(A) = \{x \in R : f(x) \in A\}$. If $S = [0, 4]$, then which one of the following statements is not true ?

- **(A)** $g(f(S)) \neq S$
- **(B)** $f(g(S)) = S$
- **(C)** $f(g(S)) \neq f(S)$
- **(D)** $g(f(S)) = g(S)$ ✅

**Answer:** D

**Solution:**

$g(S) = [-2, 2]$

$f(g(S)) = [0, 4] = S$

$f(S) = [0, 16] \Rightarrow f(g(S)) \neq f(S)$

$g(f(S)) = [-4, 4] \neq g(S)$

therefore, $g(f(S)) \neq S$


---

## Q11 · Limits and Derivatives · OK · PDF page 29

If $\displaystyle\lim_{x \to 1} \dfrac{x^4 - 1}{x - 1} = \lim_{x \to k} \dfrac{x^3 - k^3}{x^2 - k^2}$, then k is :

- **(A)** $\dfrac{3}{2}$
- **(B)** $\dfrac{8}{3}$ ✅
- **(C)** $\dfrac{4}{3}$
- **(D)** $\dfrac{3}{8}$

**Answer:** B

**Solution:**

$\displaystyle\lim_{x \to 1} \dfrac{x^4 - 1}{x - 1} = \lim_{x \to 1} (x + 1)(x^2 + 1)$ .....(i)

$\displaystyle\lim_{x \to k} \dfrac{x^3 - k^3}{x^2 - k^2} = \dfrac{k^2 + k^2 + k^2}{2k}$ ....(ii)

(i) = (ii)

$\Rightarrow k = \dfrac{8}{3}$


---

## Q12 · Conic Sections · OK · PDF page 29

If a directrix of a hyperbola centred at the origin and passing through the point $(4, -2\sqrt{3})$ is $5x = 4\sqrt{5}$ and its eccentricity is e, then :

- **(A)** $4e^4 - 24e^2 + 27 = 0$
- **(B)** $4e^4 - 24e^2 + 35 = 0$ ✅
- **(C)** $4e^4 - 12e^2 - 27 = 0$
- **(D)** $4e^4 + 8e^2 - 35 = 0$

**Answer:** B

**Solution:**

Let hyperbola be $\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$ and passes through $(4, -2\sqrt{3})$ therefore

$\dfrac{16}{a^2} - \dfrac{12}{b^2} = 1$ .....(i) $\because\ b^2 = a^2(e^2 - 1)$

$x = \dfrac{4\sqrt{5}}{5} = \dfrac{a}{e}$

$\Rightarrow a^2 = \dfrac{16}{5}e^2$ ....(ii)

on solving (i) and (ii)

$\Rightarrow 4e^4 - 24e^2 + 35 = 0$


---

## Q13 · Continuity and Differentiability · OK · PDF page 30

If $f(x) = \begin{cases} \dfrac{\sin(p + 1)x + \sin x}{x}, & x \lt 0 \\ q, & x = 0 \\ \dfrac{\sqrt{x + x^2} - \sqrt{x}}{x^{3/2}}, & x \gt 0 \end{cases}$ is continuous at $x = 0$, then the ordered pair $(p, q)$ is equal to :

- **(A)** $\left(-\dfrac{3}{2}, -\dfrac{1}{2}\right)$
- **(B)** $\left(-\dfrac{1}{2}, \dfrac{3}{2}\right)$
- **(C)** $\left(-\dfrac{3}{2}, \dfrac{1}{2}\right)$ ✅
- **(D)** $\left(\dfrac{5}{2}, \dfrac{1}{2}\right)$

**Answer:** C

**Solution:**

RHL $= \displaystyle\lim_{x \to 0^+} \dfrac{\sqrt{x + x^2} - \sqrt{x}}{x^{3/2}}$

$= \displaystyle\lim_{x \to 0^+} \dfrac{\sqrt{1 + x} - 1}{x} = \dfrac{1}{2}$

LHL $= \displaystyle\lim_{x \to 0^-} \dfrac{\sin(p + 1)x + \sin x}{x}$

$= (p + 1) + 1$

$= p + 2$

for function to be continuous

LHL = RHL = f(0)

$\Rightarrow (p, q) = \left(-\dfrac{3}{2}, \dfrac{1}{2}\right)$


---

## Q14 · Binomial Theorem · OK · PDF page 30

If the coefficients of $x^2$ and $x^3$ are both zero, in the expansion of the expression $(1 + ax + bx^2)(1 - 3x)^{15}$ in powers of x, then the ordered pair $(a, b)$ is equal to :

- **(A)** (28, 861)
- **(B)** (28, 315) ✅
- **(C)** (-21, 714)
- **(D)** (-54, 315)

**Answer:** B

**Solution:**

coefficient of $x^2 = {}^{15}C_2 \times 9 - 3a\,({}^{15}C_1) + b = 0$

$\Rightarrow {}^{15}C_2 \times 9 - 45a + b = 0$ ...(i)

coefficient of $x^3 = -27 \times {}^{15}C_3 + 9a \times {}^{15}C_2 - 3b \times {}^{15}C_1 = 0$

$\Rightarrow -273 + 21a - b = 0$ ...(ii)

(i) + (ii)

$-24a + 672 = 0 \Rightarrow a = 28$

$b = 315$


---

## Q15 · Conic Sections · OK · PDF page 30

If the circles $x^2 + y^2 + 5Kx + 2y + K = 0$ and $2(x^2 + y^2) + 2Kx + 3y - 1 = 0$, $(K \in R)$, intersect at the points P and Q, then the line $4x + 5y - K = 0$ passes through P and Q, for :

- **(A)** exactly two values of K
- **(B)** no value of K. ✅
- **(C)** exactly one value of K
- **(D)** infinitely many values of K

**Answer:** B

**Solution:**

equation of common chord

$4kx + \dfrac{1}{2}y + k + \dfrac{1}{2} = 0$ ...(i)

and given line $4x + 5y - k = 0$ ...(ii)

on comparing (i) and (ii) we get

$k = \dfrac{1}{10} = \dfrac{k + 1/2}{-k}$

$\Rightarrow$ No real value of k exist


---

## Q16 · Sequences and Series · OK · PDF page 31

The sum $\dfrac{3 \times 1^3}{1^2} + \dfrac{5 \times (1^3 + 2^3)}{1^2 + 2^2} + \dfrac{7 \times (1^3 + 2^3 + 3^3)}{1^2 + 2^2 + 3^2} + \ldots$ upto $10^{\text{th}}$ term is :

- **(A)** 660 ✅
- **(B)** 680
- **(C)** 600
- **(D)** 620

**Answer:** A

**Solution:**

$T_n = \dfrac{(3 + (n - 1) \times 2)(1^3 + 2^3 + \ldots + n^3)}{(1^2 + 2^2 + \ldots + n^2)}$

$= \dfrac{3}{2}n(n + 1)$

$S_n = \sum T_n$

$= \sum \dfrac{3}{2}n(n + 1)$

on solving $S_n = \dfrac{n(n + 1)(n + 2)}{2} \Rightarrow S_{10} = 660$


---

## Q17 · Continuity and Differentiability · OK · PDF page 31

Let $f : R \to R$ be differentiable at $c \in R$ and $f(c) = 0$. If $g(x) = |f(x)|$, then at $x = c$, g is :

- **(A)** differentiable if $f'(c) = 0$ ✅
- **(B)** differentiable if $f'(c) \neq 0$
- **(C)** not differentiable
- **(D)** not differentiable if $f'(c) = 0$

**Answer:** A

**Solution:**

$g'(c) = \displaystyle\lim_{h \to 0} \dfrac{|f(c + h)| - |f(c)|}{h}$

$= \displaystyle\lim_{h \to 0} \dfrac{|f(c + h)|}{h}$ $\quad(\because\ f(c) = 0)$

$= \displaystyle\lim_{h \to 0} \left|\dfrac{f(c + h) - f(c)}{h}\right| \cdot \dfrac{|h|}{h}$

$= \displaystyle\lim_{h \to 0} |f'(c)|\,\dfrac{|h|}{h} = 0$ if $f'(c) = 0$

i.e. $g(x)$ is differentiable at $x = c$ if $f'(c) = 0$


---

## Q18 · Three Dimensional Geometry · OK · PDF page 31

If $Q(0, -1, -3)$ is the image of the point P in the plane $3x - y + 4z = 2$ and R is the point $(3, -1, -2)$, then the area (in sq. units) of $\Delta PQR$ is :

- **(A)** $\dfrac{\sqrt{65}}{2}$
- **(B)** $2\sqrt{13}$
- **(C)** $\dfrac{\sqrt{91}}{2}$ ✅
- **(D)** $\dfrac{\sqrt{91}}{4}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2019-04-10-s1-mat-q18/1.png" alt="a plane drawn as a tilted rectangle, with the segment PQ crossing it at M at right angles, and the triangle PQR with R on one side; dashed lines RM and RP">

$MQ = \dfrac{|1 - 12 - 2|}{\sqrt{9 + 1 + 16}} = \dfrac{13}{\sqrt{26}}$

$= \sqrt{\dfrac{13}{2}}$

$PM = \sqrt{26}$

$RQ = \sqrt{9 + 1} = \sqrt{10}$

$RM = \sqrt{10 - \dfrac{13}{2}} = \sqrt{\dfrac{7}{2}}$

$\text{Ar}(\Delta PQR) = \dfrac{1}{2} \times \sqrt{26} \times \sqrt{\dfrac{7}{2}} = \dfrac{\sqrt{91}}{2}$


---

## Q19 · Integrals · OK · PDF page 32

If $\displaystyle\int \dfrac{dx}{(x^2 - 2x + 10)^2} = A\left(\tan^{-1}\left(\dfrac{x - 1}{3}\right) + \dfrac{f(x)}{x^2 - 2x + 10}\right) + C$ where C is a constant of integration then :

- **(A)** $A = \dfrac{1}{54}$ and $f(x) = 9(x - 1)^2$
- **(B)** $A = \dfrac{1}{54}$ and $f(x) = 3(x - 1)$ ✅
- **(C)** $A = \dfrac{1}{81}$ and $f(x) = 3(x - 1)$
- **(D)** $A = \dfrac{1}{27}$ and $f(x) = 9(x - 1)$

**Answer:** B

**Solution:**

$\displaystyle\int \dfrac{dx}{(x^2 - 2x + 10)^2} = \int \dfrac{dx}{\left((x - 1)^2 + 9\right)^2}$

Let $x - 1 = 3\tan\theta$

$dx = 3\sec^2\theta\,d\theta$

$\therefore\ \dfrac{1}{27}\displaystyle\int \cos^2\theta\,d\theta = \dfrac{1}{54}\int (1 + \cos 2\theta)\,d\theta = \dfrac{1}{54}\left(\theta + \dfrac{\sin 2\theta}{2}\right)$

$= \dfrac{1}{54}\left(\tan^{-1}\left(\dfrac{x - 1}{3}\right) + \dfrac{3(x - 1)}{x^2 - 2x + 10}\right) + C$


---

## Q20 · Conic Sections · OK · PDF page 33

The line $x = y$ touches a circle at the point (1, 1). If the circle also passes through the point $(1, -3)$, then its radius is :

- **(A)** 3
- **(B)** 2
- **(C)** $2\sqrt{2}$ ✅
- **(D)** $3\sqrt{2}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2019-04-10-s1-mat-q20/1.png" alt="a circle touched from above-left by the straight line x equals y at the point (1, 1)">

Equation of circle is given as

$S + \lambda L = 0$

$(x - 1)^2 + (y - 1)^2 + \lambda(x - y) = 0$

passes through $(1, -3)$

$16 + \lambda \times 4 = 0 \Rightarrow \lambda = -4$

$\therefore\ (x - 1)^2 + (y - 1)^2 - 4(x - y) = 0$

$r = 2\sqrt{2}$


---

## Q21 · Integrals · OK · PDF page 33

The value of $\displaystyle\int_0^{2\pi} [\sin 2x(1 + \cos 3x)]\,dx$, where $[t]$ denotes the greatest integer function is :

- **(A)** $2\pi$
- **(B)** $\pi$
- **(C)** $-2\pi$
- **(D)** $-\pi$ ✅

**Answer:** D

**Solution:**

$I = \displaystyle\int_0^{2\pi} [\sin 2x(1 + \cos 3x)]\,dx$

$2I = \displaystyle\int_0^{2\pi} \left([\sin 2x(1 + \cos 3x)] + [-\sin 2x - \sin 2x\cos 3x]\right)dx$

$2I = \displaystyle\int_0^{2\pi} -dx$

$2I = 2\displaystyle\int_0^{\pi} -dx$

$I = \displaystyle\int_0^{\pi} -dx \Rightarrow -\pi$


---

## Q22 · Vector Algebra · OK · PDF page 33

Let $A(3, 0, -1)$, $B(2, 10, 6)$ and $C(1, 2, 1)$ be the vertices of a triangle and M be the midpoint of AC. If G divides BM in the ratio, 2 : 1, then $\cos(\angle GOA)$ (O being the origin) is equal to :

- **(A)** $\dfrac{1}{\sqrt{15}}$ ✅
- **(B)** $\dfrac{1}{6\sqrt{10}}$
- **(C)** $\dfrac{1}{\sqrt{30}}$
- **(D)** $\dfrac{1}{2\sqrt{15}}$

**Answer:** A

**Solution:**

G will be centroid of $\Delta ABC$

$G \equiv (2, 4, 2)$

$\overrightarrow{OG} = 2\hat{i} + 4\hat{j} + 2\hat{k}$

$\overrightarrow{OA} = 3\hat{i} - \hat{k}$

$\cos(\angle GOA) = \dfrac{\overrightarrow{OG} \cdot \overrightarrow{OA}}{|\overrightarrow{OG}||\overrightarrow{OA}|} = \dfrac{1}{\sqrt{15}}$


---

## Q23 · Determinants · OK · PDF page 34

If the system of linear equations

$x + y + z = 5$

$x + 2y + 2z = 6$

$x + 3y + \lambda z = \mu$, $(\lambda, \mu \in R)$, has infinitely many solutions, then the value of $\lambda + \mu$ is :

- **(A)** 10 ✅
- **(B)** 9
- **(C)** 12
- **(D)** 7

**Answer:** A

**Solution:**

$x + 3y + \lambda z - \mu = a(x + y + z - 5) + b(x + 2y + 2z - 6)$

comparing coefficients we get

$a + b = 1$ and $a + 2b = 3$

$(a, b) \equiv (-1, 2)$

So, $x + 3y + \lambda z - \mu = x + 3y + 3z - \lambda$

$\Rightarrow \mu = 7,\ \lambda = 3$


---

## Q24 · Permutations and Combinations · OK · PDF page 34

The number of 6 digit numbers that can be formed using the digits 0, 1, 2, 5, 7 and 9 which are divisible by 11 and no digit is repeated is :

- **(A)** 36
- **(B)** 60 ✅
- **(C)** 72
- **(D)** 48

**Answer:** B

**Solution:**

Let the six digit number be abcdef for this number to be divisible by 11, $|(a + c + e) - (b + d + f)|$ must be multiple of 11

$\therefore$ possibility is $a + c + e = b + d + f = 12$

<b>Case : 1</b> $\{a, c, e\} = \{7, 5, 0\}$ and $\{b, d, f\} = \{9, 2, 1\}$

So, number of numbers $= 2 \times 2! \times 3! = 24$

<b>Case : 2</b> $\{a, c, e\} = \{9, 2, 1\}$ and $\{b, d, f\} = \{7, 5, 0\}$

So, number of numbers $= 3! \times 3! = 36$

total $\Rightarrow 24 + 36 = 60$


---

## Q25 · Statistics · OK · PDF page 34

If for some $x \in R$, the frequency distribution of the marks obtained by 20 students in a test is :

<table><tr><td>Marks</td><td>2</td><td>3</td><td>5</td><td>7</td></tr><tr><td>Frequency</td><td>$(x + 1)^2$</td><td>$2x - 5$</td><td>$x^2 - 3x$</td><td>$x$</td></tr></table>

then the mean of the marks is

- **(A)** 3.0
- **(B)** 2.8 ✅
- **(C)** 2.5
- **(D)** 3.2

**Answer:** B

**Solution:**

Mean $\bar{x} = \dfrac{\sum x_i f_i}{\sum f_i}$

$\because\ \sum f_i = (x + 1)^2 + (2x - 5) + (x^2 - 3x) + x = 20$

$\Rightarrow x = 3, -4$ (rejected)

$\therefore\ \bar{x} = \dfrac{\sum x_i f_i}{\sum f_i} = 2.8$


---

## Q26 · Trigonometric Functions · OK · PDF page 35

ABC is a triangular park with $AB = AC = 100$ metres. A vertical tower is situated at the mid-point of BC. If the angles of elevation of the top of the tower at A and B are $\cot^{-1}(3\sqrt{2})$ and $\operatorname{cosec}^{-1}(2\sqrt{2})$ respectively, then the height of the tower (in metres) is :

- **(A)** $\dfrac{100}{3\sqrt{3}}$
- **(B)** 25
- **(C)** 20 ✅
- **(D)** $10\sqrt{5}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2019-04-10-s1-mat-q26/1.png" alt="right-angled triangle ABC with the right angle at A, AB = AC = 100; P is the mid-point of BC with AP = x; a vertical tower PQ of height h stands at P; dashed lines QA and QB, angle alpha at A in triangle QAP and angle beta at B in triangle QBP">

$\operatorname{cosec}\beta = 2\sqrt{2}$

$\cot\alpha = 3\sqrt{2}$

$\dfrac{x}{h} = 3\sqrt{2}$ ...(i)

So $\dfrac{h}{\sqrt{10^4 - x^2}} = \dfrac{1}{\sqrt{7}}$ .....(ii)

from (i) and (ii)

$h = 20$


---

## Q27 · Sequences and Series · OK · PDF page 35

If $a_1, a_2, a_3, \ldots, a_n$ are in A.P. and $a_1 + a_4 + a_7 + \ldots + a_{16} = 114$, then $a_1 + a_6 + a_{11} + a_{16}$ is equal to :

- **(A)** 38
- **(B)** 98
- **(C)** 76 ✅
- **(D)** 64

**Answer:** C

**Solution:**

$a_1 + a_4 + a_7 + a_{10} + a_{13} + a_{16} = 114$

$\Rightarrow \dfrac{6}{2}(a_1 + a_{16}) = 114$

$a_1 + a_{16} = 38$

So, $a_1 + a_6 + a_{11} + a_{16} = \dfrac{4}{2}(a_1 + a_{16})$

$= 2 \times 38 \Rightarrow 76$


---

## Q28 · Application of Derivatives · OK · PDF page 35

Let $f(x) = e^x - x$ and $g(x) = x^2 - x,\ \forall x \in R$. Then the set of all $x \in R$, where the function $h(x) = (f \circ g)(x)$ is increasing, is :

- **(A)** $[0, \infty)$
- **(B)** $\left[-1, \dfrac{-1}{2}\right] \cup \left[\dfrac{1}{2}, \infty\right)$
- **(C)** $\left[\dfrac{-1}{2}, 0\right] \cup [1, \infty)$
- **(D)** $\left[0, \dfrac{1}{2}\right] \cup [1, \infty)$ ✅

**Answer:** D

**Solution:**

$h(x) = f(g(x))$

$h'(x) = f'(g(x))\,g'(x)$ and $f'(x) = e^x - 1$

$h'(x) = (e^{g(x)} - 1)\,g'(x)$

$h'(x) = (e^{x^2 - x} - 1)(2x - 1) \geq 0$

<b>Case : 1</b> $e^{x^2 - x} \leq 1$ and $2x - 1 \leq 0$

$\Rightarrow x \in \left[0, \dfrac{1}{2}\right]$ ....(i)

<b>Case : 2</b> $e^{x^2 - x} \geq 1$ and $2x - 1 \geq 0$

$\Rightarrow x \in [1, \infty)$ ....(ii)

from (i) and (ii)

$x \in \left[0, \dfrac{1}{2}\right] \cup [1, \infty)$


---

## Q29 · Integrals · OK · PDF page 36

$\displaystyle\lim_{n \to \infty}\left(\dfrac{(n + 1)^{1/3}}{n^{4/3}} + \dfrac{(n + 2)^{1/3}}{n^{4/3}} + \ldots + \dfrac{(2n)^{1/3}}{n^{4/3}}\right)$ is equal to :

- **(A)** $\dfrac{4}{3}(2)^{3/4}$
- **(B)** $\dfrac{3}{4}(2)^{4/3} - \dfrac{3}{4}$ ✅
- **(C)** $\dfrac{4}{3}(2)^{4/3}$
- **(D)** $\dfrac{3}{4}(2)^{4/3} - \dfrac{4}{3}$

**Answer:** B

**Solution:**

$\displaystyle\lim_{n \to \infty} \sum_{r=1}^{n} \dfrac{1}{n}\left(\dfrac{n + r}{n}\right)^{1/3}$

$= \displaystyle\int_0^1 (1 + x)^{1/3}\,dx = \dfrac{3}{4}\left(2^{4/3} - 1\right)$


---

## Q30 · Conic Sections · OK · PDF page 36

If the line $x - 2y = 12$ is tangent to the ellipse $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ at the point $\left(3, \dfrac{-9}{2}\right)$, then the length of the latus rectum of the ellipse is :

- **(A)** $8\sqrt{3}$
- **(B)** $12\sqrt{2}$
- **(C)** 5
- **(D)** 9 ✅

**Answer:** D

**Solution:**

Tangent at $\left(3, -\dfrac{9}{2}\right)$

$\dfrac{3x}{a^2} - \dfrac{9y}{2b^2} = 1$

comparing with $x - 2y = 12$

$\dfrac{3}{a^2} = \dfrac{9}{4b^2} = \dfrac{1}{12}$

$\Rightarrow a = 6$ and $b = 3\sqrt{3}$

length of latus rectum $= \dfrac{2b^2}{a} = 9$
