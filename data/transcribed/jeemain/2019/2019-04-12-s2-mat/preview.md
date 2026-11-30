# 12 Apr 2019 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-12-s2/careerpoint_que_1733380881.pdf`


---

## Q1 · Integrals · OK · PDF page 26

Let $\alpha \in \left(0, \frac{\pi}{2}\right)$ be fixed. If the integral $\displaystyle\int \frac{\tan x + \tan\alpha}{\tan x - \tan\alpha}\,dx = A(x)\cos 2\alpha + B(x)\sin 2\alpha + C$, where C is a constant of integration, then the functions A(x) and B(x) are respectively :

- **(A)** $x - \alpha$ and $\log_e|\cos(x - \alpha)|$
- **(B)** $x + \alpha$ and $\log_e|\sin(x - \alpha)|$
- **(C)** $x + \alpha$ and $\log_e|\sin(x + \alpha)|$
- **(D)** $x - \alpha$ and $\log_e|\sin(x - \alpha)|$ ✅

**Answer:** D

**Solution:**

$\displaystyle\int \frac{\sin x\cos\alpha + \cos x\sin\alpha}{\sin x\cos\alpha - \cos x\sin\alpha}\,dx$

$= \displaystyle\int \frac{\sin(x + \alpha)}{\sin(x - \alpha)}\,dx$

$= \displaystyle\int \frac{\sin(x - \alpha + 2\alpha)}{\sin(x - \alpha)}\,dx$

$= \displaystyle\int \frac{\sin(x - \alpha)\cos 2\alpha}{\sin(x - \alpha)}\,dx + \int \frac{\cos(x - \alpha)\sin 2\alpha}{\sin(x - \alpha)}\,dx$

$= (x - \alpha)\cos 2\alpha + \sin 2\alpha\,\log|\sin(x - \alpha)| + C$


---

## Q2 · Differential Equations · OK · PDF page 26

The general solution of the differential equation $(y^2 - x^3)\,dx - xy\,dy = 0$ $(x \ne 0)$ is : (where c is a constant of integration)

- **(A)** $y^2 + 2x^2 + cx^3 = 0$
- **(B)** $y^2 + 2x^3 + cx^2 = 0$ ✅
- **(C)** $y^2 - 2x + cx^3 = 0$
- **(D)** $y^2 - 2x^3 + cx^2 = 0$

**Answer:** B

**Solution:**

$(y^2 - x^3)\,dx - xy\,dy = 0 \quad (x \ne 0)$

$y^2 - x^3 - xy\dfrac{dy}{dx} = 0$

$xy\dfrac{dy}{dx} - y^2 = -x^3$

$y\dfrac{dy}{dx} - \dfrac{1}{x}y^2 = -x^2 \quad \ldots(i)$

Let $y^2 = v$, $2y\dfrac{dy}{dx} = \dfrac{dv}{dx}$; put in eq<sup>n</sup> (i)

$\dfrac{1}{2}\dfrac{dv}{dx} - \dfrac{1}{x}v = -x^2$

$\dfrac{dv}{dx} + \left(-\dfrac{2}{x}\right)v = -2x^2 \quad \ldots(ii)$

I.F. $= e^{\int -\frac{2}{x}dx} = e^{-2\ln x} = \dfrac{1}{x^2}$

solution of eq<sup>n</sup> (ii)

$v \times \dfrac{1}{x^2} = \displaystyle\int -2x^2 \times \dfrac{1}{x^2}\,dx - C$

$\dfrac{v}{x^2} = -2x - C$

$y^2 = -2x^3 - cx^2$

$y^2 + 2x^3 + cx^2 = 0$


---

## Q3 · Conic Sections · OK · PDF page 27

The equation of common tangent to the curves $y^2 = 16x$ and $xy = -4$, is :

- **(A)** $x - y + 4 = 0$ ✅
- **(B)** $x + y + 4 = 0$
- **(C)** $x - 2y + 16 = 0$
- **(D)** $2x - y + 2 = 0$

**Answer:** A

**Solution:**

$y = mx + \dfrac{4}{m}$ is always tangent to $y^2 = 16x$ $\quad \ldots(i)$

if it is tangent to the $xy = -4$

$x\left(mx + \dfrac{4}{m}\right) = -4$

$m^2x^2 + 4x = -4m$

$m^2x^2 + 4x + 4m = 0$

for tangent $D = 0$

$16 - 16m^3 = 0 \Rightarrow m = 1$, put in eq<sup>n</sup> (i)

$y = x + 4$


---

## Q4 · Three Dimensional Geometry · OK · PDF page 27

A plane which bisects the angle between the two given planes $2x - y + 2z - 4 = 0$ and $x + 2y + 2z - 2 = 0$, passes through the point :

- **(A)** $(1, -4, 1)$
- **(B)** $(1, 4, -1)$
- **(C)** $(2, 4, 1)$
- **(D)** $(2, -4, 1)$ ✅

**Answer:** D

**Solution:**

Eq<sup>n</sup> of angle bisectors are

$\dfrac{2x - y + 2z - 4}{\sqrt{2^2 + (-1)^2 + 2^2}} = \pm\left(\dfrac{x + 2y + 2z - 2}{\sqrt{1^2 + 2^2 + 2^2}}\right) \quad \ldots(i)$

Case I : take positive sign

$2x - y + 2z - 4 = x + 2y + 2z - 2$

$x - 3y - 2 = 0 \quad \ldots(ii)$

Case-II : take negative sign

$2x - y + 2z - 4 = -(x + 2y + 2z - 2)$

$2x - y + 2z - 4 = -x - 2y - 2z + 2$

$3x + y + 4z - 6 = 0 \quad \ldots(iii)$

option (4) satisfy eq<sup>n</sup> (iii)

$\Rightarrow (2, -4, 1)$


---

## Q5 · Straight Lines · OK · PDF page 28

A triangle has a vertex at $(1, 2)$ and the mid points of the two sides through it are $(-1, 1)$ and $(2, 3)$. Then the centroid of this triangle is :

- **(A)** $\left(\frac{1}{3}, 2\right)$ ✅
- **(B)** $\left(\frac{1}{3}, \frac{5}{3}\right)$
- **(C)** $\left(1, \frac{7}{3}\right)$
- **(D)** $\left(\frac{1}{3}, 1\right)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-04-12-s2-mat-q5/1.png" alt="triangle ABC with A(1, 2) at the top, B(x2, y2) at bottom left and C(x3, y3) at bottom right; E(-1, 1) is the midpoint of AB and F(2, 3) is the midpoint of AC">

$\dfrac{x_2 + 1}{2} = -1,\ \dfrac{y_2 + 2}{2} = 1$

$x_2 = -3,\ y_2 = 0$, $B(-3, 0)$

$\dfrac{x_3 + 1}{2} = 2$ & $\dfrac{y_3 + 2}{2} = 3$

$x_3 = 3,\ y_3 = 4$, $C(3, 4)$

centroid $\left(\dfrac{x_1 + x_2 + x_3}{3}, \dfrac{y_1 + y_2 + y_3}{3}\right)$

$\left(\dfrac{1 - 3 + 3}{3}, \dfrac{2 + 0 + 4}{3}\right) = \left(\dfrac{1}{3}, 2\right)$


---

## Q6 · Sets · OK · PDF page 28

The Boolean expression $\sim(p \Rightarrow (\sim q))$ is equivalent to :

- **(A)** $p \wedge q$ ✅
- **(B)** $(\sim p) \Rightarrow q$
- **(C)** $q \Rightarrow \sim p$
- **(D)** $p \vee q$

**Answer:** A

**Solution:**

$\sim(p \to \sim q) = p \wedge q$


---

## Q7 · Sets · OK · PDF page 28

Let A, B and C be sets such that $\phi \ne A \cap B \subseteq C$. Then which of the following statements is not true ?

- **(A)** If $(A - B) \subseteq C$, then $A \subseteq C$
- **(B)** $B \cap C \ne \phi$
- **(C)** $(C \cup A) \cap (C \cup B) = C$
- **(D)** If $(A - C) \subseteq B$, then $A \subseteq B$ ✅

**Answer:** D

**Solution:**

Let $A = \{1, 2, 3, 4\}$, $B = \{3, 4, 5, 6\}$, $C = \{1, 2, 3, 4, 7, 8\}$

Here $A \cap B = \{3, 4\} \subseteq C$

$A - C = \phi \subseteq B$

but $A \not\subseteq B$

So not true (wrong) statement is 4<sup>th</sup>

If $A - C \subseteq B$ then $A \subseteq B$


---

## Q8 · Application of Integrals · OK · PDF page 29

If the area (in sq. units) bounded by the parabola $y^2 = 4\lambda x$ and the line $y = \lambda x$, $\lambda \gt 0$, is $\frac{1}{9}$, then $\lambda$ is equal to :

- **(A)** $4\sqrt{3}$
- **(B)** $2\sqrt{6}$
- **(C)** 48
- **(D)** 24 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-04-12-s2-mat-q8/1.png" alt="parabola y squared equals 4 lambda x opening to the right with vertex at the origin, and the straight line y equals lambda x through the origin cutting the parabola again in the first quadrant">

$y^2 = 4\lambda x$ & $y = \lambda x$

$\lambda^2 x^2 = 4\lambda x$

$x = 0$ & $x = \dfrac{4}{\lambda}$

Area $= \displaystyle\int_0^{4/\lambda} (\sqrt{4\lambda x} - \lambda x)\,dx = \dfrac{1}{9}$

$\Rightarrow 2\sqrt{\lambda} \times \left(\dfrac{x^{3/2}}{\frac{3}{2}}\right)_0^{4/\lambda} - \lambda\left(\dfrac{x^2}{2}\right)_0^{4/\lambda} = \dfrac{1}{9}$

$\dfrac{4}{3}\sqrt{\lambda} \times \dfrac{(2^2)^{3/2}x}{\lambda^{3/2}} - \dfrac{\lambda}{2} \times \dfrac{16}{\lambda^2} = \dfrac{1}{9}$

$\Rightarrow \dfrac{32}{3\lambda} - \dfrac{8}{\lambda} = \dfrac{1}{9}$

$\Rightarrow \dfrac{8}{3\lambda} = \dfrac{1}{9}$ $\Rightarrow \lambda = 24$


---

## Q9 · Complex Numbers and Quadratic Equations · OK · PDF page 29

If $\alpha$, $\beta$ and $\gamma$ are three consecutive terms of a non-constant G.P. such that the equations $\alpha x^2 + 2\beta x + \gamma = 0$ and $x^2 + x - 1 = 0$ have a common root, then $\alpha(\beta + \gamma)$ is equal to :

- **(A)** $\alpha\gamma$
- **(B)** 0
- **(C)** $\alpha\beta$
- **(D)** $\beta\gamma$ ✅

**Answer:** D

**Solution:**

$\alpha, \beta, \gamma$ are in G.P.

$\alpha x^2 + 2\beta x + \gamma = 0$ & $x^2 + x - 1 = 0$ have a common roots. Both roots will be common

$\dfrac{\alpha}{1} = \dfrac{2\beta}{1} = \dfrac{\gamma}{-1} = \lambda$

$\alpha = \lambda,\ \beta = \dfrac{\lambda}{2},\ \gamma = -\lambda$

$\alpha(\beta + \gamma) = \lambda\left(\dfrac{\lambda}{2} - \lambda\right) = \dfrac{-\lambda^2}{2} = \beta\gamma$


---

## Q10 · Binomial Theorem · OK · PDF page 30

If ${}^{20}C_1 + (2^2)\,{}^{20}C_2 + (3^2)\,{}^{20}C_3 + \ldots + (20^2)\,{}^{20}C_{20} = A(2^{\beta})$, then the ordered pair $(A, \beta)$ is equal to :

- **(A)** (420, 19)
- **(B)** (420, 18) ✅
- **(C)** (380, 18)
- **(D)** (380, 19)

**Answer:** B

**Solution:**

$(1 + x)^{20} = {}^{20}C_0 + {}^{20}C_1 x + {}^{20}C_2 x^2 + \ldots + {}^{20}C_{20}x^{20} \quad \ldots(i)$

differentiate eq<sup>n</sup> (i) w.r.t. x

$20(1 + x)^{19} = {}^{20}C_1 \cdot 1 + 2 \cdot {}^{20}C_2 x + \ldots + 20\,{}^{20}C_{20}x^{19} \quad \ldots(ii)$

Multiply eq<sup>n</sup> (ii) by x

$20x(1 + x)^{19} = {}^{20}C_1 x + 2 \cdot {}^{20}C_2 x^2 + \ldots + 20\,{}^{20}C_{20}x^{20} \quad \ldots(iii)$

diff. eq<sup>n</sup> (iii) w.r.t. x

$20[(1 + x)^{19} + 19x(1 + x)^{18}] = 1 \cdot {}^{20}C_1 + 2^2 \cdot {}^{20}C_2 x + \ldots + (20^2)\,{}^{20}C_{20}x^{19} \quad \ldots(iv)$

put $x = 1$ in eq<sup>n</sup> (iv)

$20(2^{19} + 19 \cdot 2^{18}) = 1^2 \cdot {}^{20}C_1 + 2^2 \cdot {}^{20}C_2 + \ldots + (20^2)\,{}^{20}C_{20}$

$= 20 \times 2^{18}(2 + 19) = 20 \times 21 \times 2^{18} = 420 \times 2^{18}$

$A = 420,\ \beta = 18$


---

## Q11 · Three Dimensional Geometry · OK · PDF page 30

The length of the perpendicular drawn from the point $(2, 1, 4)$ to the plane containing the lines $\vec{r} = (\hat{i} + \hat{j}) + \lambda(\hat{i} + 2\hat{j} - \hat{k})$ and $\vec{r} = (\hat{i} + \hat{j}) + \mu(-\hat{i} + \hat{j} - 2\hat{k})$ is :

- **(A)** $\frac{1}{3}$
- **(B)** $\frac{1}{\sqrt{3}}$
- **(C)** 3
- **(D)** $\sqrt{3}$ ✅

**Answer:** D

**Solution:**

Equation of plane containing both lines is

$\begin{vmatrix} x - 1 & y - 1 & z \\ 1 & 2 & -1 \\ -1 & 1 & -2 \end{vmatrix} = 0$

$(x - 1)(-4 + 1) + (y - 1)(1 + 2) + z(1 + 2) = 0$

$-3(x - 1) + 3(y - 1) + 3z = 0$

$-x + 1 + y - 1 + z = 0$

$-x + y + z = 0$, distance from point $(2, 1, 4)$ is

$\left|\dfrac{-2 + 1 + 4}{\sqrt{1^2 + 1^2 + 1^2}}\right| = \sqrt{3}$


---

## Q12 · Conic Sections · OK · PDF page 30

A circle touching the x-axis at $(3, 0)$ and making an intercept of length 8 on the y-axis passes through the point :

- **(A)** (1, 5)
- **(B)** (2, 3)
- **(C)** (3, 5)
- **(D)** (3, 10) ✅

**Answer:** D

**Solution:**

Equation of required circle will be

$(x - 3)^2 + (y \pm r)^2 = r^2$

$x^2 - 6x + 9 + y^2 \pm 2ry + r^2 = r^2$

$x^2 + y^2 - 6x \pm 2ry + 9 = 0 \quad \ldots(i)$

Length of y intercept $= 2\sqrt{f^2 - c}$, $f = \pm r$

$8 = 2\sqrt{r^2 - 9}$

$16 = r^2 - 9$

$r = 5$

So eq<sup>n</sup> of required circle will be $x^2 + y^2 - 6x \pm 10y + 9 = 0$ (two circles)

$x^2 + y^2 - 6x + 10y + 9 = 0 \quad \ldots(ii)$  and  $x^2 + y^2 - 6x - 10y + 9 = 0 \quad \ldots(iii)$

option 4<sup>th</sup> $(3, 10)$ satisfy eq<sup>n</sup> (iii)


---

## Q13 · Probability · OK · PDF page 31

A person throws two fair dice. He wins Rs. 15 for throwing a doublet (same numbers on the two dice), wins Rs. 12 when the throw results in the sum of 9, and loses Rs. 6 for any other outcome on the throw. Then the expected gain/loss (in Rs.) of the person is :

- **(A)** $\frac{1}{4}$ loss
- **(B)** $\frac{1}{2}$ gain
- **(C)** $\frac{1}{2}$ loss ✅
- **(D)** 2 gain

**Answer:** C

**Solution:**

win: $+15$, $+12$, $-6$

Prob.: $\dfrac{6}{36}$, $\dfrac{4}{36}$, $\dfrac{26}{36}$

Probability of doublet $= \dfrac{6}{36}$

Probability of sum of 9 $= \dfrac{4}{36}$

Other probability $= \dfrac{26}{36}$

Expected gain/loss $= 15 \times \dfrac{6}{36} + 12 \times \dfrac{4}{36} - 6 \times \dfrac{26}{36}$

$= \dfrac{90}{36} + \dfrac{48}{36} - \dfrac{156}{36} = \dfrac{-1}{2}$

So, $\dfrac{1}{2}$ loss


---

## Q14 · Vector Algebra · OK · PDF page 31

Let $\alpha \in R$ and the three vectors $\vec{a} = \alpha\hat{i} + \hat{j} + 3\hat{k}$, $\vec{b} = 2\hat{i} + \hat{j} - \alpha\hat{k}$ and $\vec{c} = \alpha\hat{i} - 2\hat{j} + 3\hat{k}$. Then the set $S = \{\alpha : \vec{a}, \vec{b}$ and $\vec{c}$ are coplanar\}

- **(A)** contains exactly two numbers only one of which is positive
- **(B)** is singleton
- **(C)** contains exactly two positive numbers
- **(D)** is empty ✅

**Answer:** D

**Solution:**

$[\vec{a}\ \vec{b}\ \vec{c}] = 0$

$\begin{vmatrix} \alpha & 1 & 3 \\ 2 & 1 & -\alpha \\ \alpha & -2 & 3 \end{vmatrix} = 0$

$\alpha(3 - 2\alpha) + 1(-\alpha^2 - 6) + 3(-4 - \alpha) = 0$

$3\alpha - 2\alpha^2 - \alpha^2 - 6 - 12 - 3\alpha = 0$

$-3\alpha^2 - 18 = 0$

$\alpha^2 + 6 = 0$, not possible for real $\alpha$

S is empty set


---

## Q15 · Application of Derivatives · OK · PDF page 32

The tangents to the curve $y = (x - 2)^2 - 1$ at its points of intersection with the line $x - y = 3$, intersect at the point :

- **(A)** $\left(\frac{5}{2}, -1\right)$ ✅
- **(B)** $\left(-\frac{5}{2}, -1\right)$
- **(C)** $\left(\frac{5}{2}, 1\right)$
- **(D)** $\left(-\frac{5}{2}, 1\right)$

**Answer:** A

**Solution:**

$x - y - 3 = 0 \ldots(i)$ will be chord of contact of parabola $y = x^2 - 4x + 3$

Let the required point is $P(x_1, y_1)$, chord of contact for point P is

$\dfrac{y + y_1}{2} = xx_1 - 4\dfrac{(x + x_1)}{2} + 3$

$y + y_1 = 2x_1 x - 4x - 4x_1 + 6$

$(2x_1 - 4)x - y + (-4x_1 - y_1 + 6) = 0 \quad \ldots(ii)$

eq<sup>n</sup> (i) & (ii) are same line

$\dfrac{2x_1 - 4}{1} = \dfrac{-1}{-1} = \dfrac{-4x_1 - y_1 + 6}{-3}$

$\Rightarrow 2x_1 - 4 = 1$, $x_1 = \dfrac{5}{2}$

$-4x_1 - y_1 + 6 = -3$

$-10 - y_1 + 9 = 0$, $y_1 = -1$

Ans. $\left(\dfrac{5}{2}, -1\right)$


---

## Q16 · Determinants · OK · PDF page 32

If $[x]$ denotes the greatest integer $\le x$, then the system of linear equations $[\sin\theta]x + [-\cos\theta]y = 0$, $[\cot\theta]x + y = 0$

- **(A)** has a unique solution if $\theta \in \left(\frac{\pi}{2}, \frac{2\pi}{3}\right)$ and have infinitely many solutions if $\theta \in \left(\pi, \frac{7\pi}{6}\right)$
- **(B)** have infinitely many solutions if $\theta \in \left(\frac{\pi}{2}, \frac{2\pi}{3}\right)$ and has a unique solution if $\theta \in \left(\pi, \frac{7\pi}{6}\right)$ ✅
- **(C)** have infinitely many solutions if $\theta \in \left(\frac{\pi}{2}, \frac{2\pi}{3}\right) \cup \left(\pi, \frac{7\pi}{6}\right)$
- **(D)** has a unique solution if $\theta \in \left(\frac{\pi}{2}, \frac{2\pi}{3}\right) \cup \left(\pi, \frac{7\pi}{6}\right)$

**Answer:** B

**Solution:**

$[\sin\theta]x + [-\cos\theta]y = 0 \quad \ldots(i)$

$[\cot\theta]x + y = 0 \quad \ldots(ii)$

Case-I : When $\theta \in \left(\dfrac{\pi}{2}, \dfrac{2\pi}{3}\right)$

$\sin\theta \in \left(\dfrac{\sqrt{3}}{2}, 1\right)$

$\cos\theta \in \left(-\dfrac{1}{2}, 0\right)$, $-\cos\theta \in \left(0, \dfrac{1}{2}\right)$

$\cot\theta \in \left(\dfrac{-1}{\sqrt{3}}, 0\right)$

$[\sin\theta] = 0,\ [-\cos\theta] = 0,\ [\cot\theta] = -1$

eq<sup>n</sup> (i) & (ii) will be $0x + 0y = 0$ and $-x + y = 0$; system will have infinitely many solution

Case-II : When $\theta \in \left(\pi, \dfrac{7\pi}{6}\right)$

$\sin\theta \in \left(-\dfrac{1}{2}, 0\right)$

$\cos\theta \in \left(-1, \dfrac{-\sqrt{3}}{2}\right)$

$\cot\theta \in (\sqrt{3}, \infty)$

$[\sin\theta] = -1,\ [\cos\theta] = -1$

$[\cot\theta] = \{1, 2, 3, \ldots\}$

$-x - y = 0$

$Ix + y = 0$, $I = \{1, 2, \ldots\}$

It will have unique solution is all cases $x = 0,\ y = 0$


---

## Q17 · Permutations and Combinations · OK · PDF page 33

A group of students comprises of 5 boys and n girls. If the number of ways, in which a team of 3 students can randomly be selected from this group such that there is at least one boy and at least one girl in each team, is 1750, then n is equal to :

- **(A)** 24
- **(B)** 25 ✅
- **(C)** 27
- **(D)** 28

**Answer:** B

**Solution:**

Given 5 boys and n girls

total ways of forming team of 3 member under given condition $= {}^5C_1 \cdot {}^nC_2 + {}^5C_2 \cdot {}^nC_1$

$\Rightarrow {}^5C_1 \cdot {}^nC_2 + {}^5C_2 \cdot {}^nC_1 = 1750$

$\Rightarrow \dfrac{5n(n - 1)}{2} + 10n = 1750$

$\Rightarrow \dfrac{n(n - 1)}{2} + 2n = 350$

$\Rightarrow n^2 + 3n = 700$

$\Rightarrow n^2 + 3n - 700 = 0$

$\Rightarrow n = 25$


---

## Q18 · Conic Sections · OK · PDF page 33

An ellipse, with foci at $(0, 2)$ and $(0, -2)$ and minor axis of length 4, passes through which of the following points ?

- **(A)** $(2, \sqrt{2})$
- **(B)** $(2, 2\sqrt{2})$
- **(C)** $(\sqrt{2}, 2)$ ✅
- **(D)** $(1, 2\sqrt{2})$

**Answer:** C

**Solution:**

Given $2a = 4$ and $2be = 4$

$\Rightarrow a = 2,\ be = 2$

$\Rightarrow b^2e^2 = 4$

$\Rightarrow b^2 - a^2 = 4$

$\Rightarrow b^2 = 8$

$\Rightarrow$ equation of ellipse

$\dfrac{x^2}{4} + \dfrac{y^2}{8} = 1$

Clearly option (3) satisfy the given curve.


---

## Q19 · Probability · OK · PDF page 34

For an initial screening of an admission test, a candidate is given fifty problems to solve. If the probability that the candidate solve any problem is $\frac{4}{5}$, then the probability that he is unable to solve less than two problems is :

- **(A)** $\frac{164}{25}\left(\frac{1}{5}\right)^{48}$
- **(B)** $\frac{316}{25}\left(\frac{4}{5}\right)^{48}$
- **(C)** $\frac{201}{5}\left(\frac{1}{5}\right)^{49}$
- **(D)** $\frac{54}{5}\left(\frac{4}{5}\right)^{49}$ ✅

**Answer:** D

**Solution:**

Total problems = 50

P(Solving) $= \dfrac{4}{5}$

P(Not solving) $= \dfrac{1}{5}$

P(unable to solve less than two problems) = P(not solving one problem) + P(not solving zero problem)

$= {}^{50}C_0\left(\dfrac{1}{5}\right)^0\left(\dfrac{4}{5}\right)^{50} + {}^{50}C_1\left(\dfrac{1}{5}\right)^1\left(\dfrac{4}{5}\right)^{49}$

$= \dfrac{4^{50}}{5^{50}} + 50 \cdot \dfrac{4^{49}}{5 \cdot 5^{49}}$

$= \left(\dfrac{4}{5}\right)^{50} + 10\left(\dfrac{4}{5}\right)^{49}$

$= \left(\dfrac{4}{5}\right)^{49}\left(\dfrac{4}{5} + 10\right)$

$= \dfrac{54}{5} \cdot \left(\dfrac{4}{5}\right)^{49}$


---

## Q20 · Straight Lines · OK · PDF page 34

A straight line L at a distance of 4 units from the origin makes positive intercepts on the coordinate axes and the perpendicular from the origin to this line makes an angle of $60^\circ$ with the line $x + y = 0$. Then an equation of the line L is :

- **(A)** $x + \sqrt{3}\,y = 8$
- **(B)** $\sqrt{3}\,x + y = 8$
- **(C)** $(\sqrt{3} + 1)x + (\sqrt{3} - 1)y = 8\sqrt{2}$ ✅
- **(D)** $(\sqrt{3} - 1)x + (\sqrt{3} + 1)y = 8\sqrt{2}$ ✅

**Answer:** C, D

**Solution:**

<img src="images/jeemain-2019-04-12-s2-mat-q20/1.png" alt="line L cutting the y-axis at B and the x-axis at A; OP is the perpendicular of length 4 from the origin O to L, meeting it at P at a right angle, and making angle alpha with the x-axis">

$OP = 4$

Given OP makes $60^\circ$ with $x + y = 0$


---

## Q21 · Integrals · OK · PDF page 35

A value of $\alpha$ such that $\displaystyle\int_{\alpha}^{\alpha + 1} \frac{dx}{(x + \alpha)(x + \alpha + 1)} = \log_e\left(\frac{9}{8}\right)$ is :

- **(A)** 2
- **(B)** -2 ✅
- **(C)** $\frac{1}{2}$
- **(D)** $-\frac{1}{2}$

**Answer:** B

**Solution:**

$\displaystyle\int_{\alpha}^{\alpha + 1} \dfrac{dx}{(x + \alpha)(x + \alpha + 1)} = \log_e\left(\dfrac{9}{8}\right)$

$\Rightarrow \displaystyle\int_{\alpha}^{\alpha + 1} \dfrac{(x + \alpha + 1) - (x + \alpha)}{(x + \alpha)(x + \alpha + 1)}\,dx = \log_e\left(\dfrac{9}{8}\right)$

$\Rightarrow \displaystyle\int_{\alpha}^{\alpha + 1} \dfrac{dx}{x + \alpha} - \int_{\alpha}^{\alpha + 1} \dfrac{dx}{x + \alpha + 1} = \log_e\left(\dfrac{9}{8}\right)$

$\Rightarrow \log_e\left(\dfrac{x + \alpha}{x + \alpha + 1}\right)\Bigg|_{\alpha}^{\alpha + 1} = \log_e\left(\dfrac{9}{8}\right)$

$\Rightarrow \log_e\left(\dfrac{2\alpha + 1}{2\alpha + 2}\right) - \log\left(\dfrac{2\alpha}{2\alpha + 1}\right) = \log_e\left(\dfrac{9}{8}\right)$

$\Rightarrow \log\left[\left(\dfrac{2\alpha + 1}{2\alpha + 2}\right)\left(\dfrac{2\alpha + 1}{2\alpha}\right)\right] = \log_e\dfrac{9}{8}$

$\Rightarrow \dfrac{(2\alpha + 1)^2}{4\alpha(\alpha + 1)} = \dfrac{9}{8}$

$\Rightarrow 8[4\alpha^2 + 4\alpha + 1] = 9[4\alpha^2 + 4\alpha]$

$\Rightarrow 32\alpha^2 + 32\alpha + 8 = 36\alpha^2 + 36\alpha$

$\Rightarrow 4\alpha^2 + 4\alpha - 8 = 0$

$\Rightarrow \alpha^2 + \alpha - 2 = 0$

$\Rightarrow (\alpha + 2)(\alpha - 1) = 0$

$\Rightarrow \alpha = 1, -2$


---

## Q22 · Limits and Derivatives · OK · PDF page 36

$\displaystyle\lim_{x \to 0} \frac{x + 2\sin x}{\sqrt{x^2 + 2\sin x + 1} - \sqrt{\sin^2 x - x + 1}}$ is :

- **(A)** 6
- **(B)** 1
- **(C)** 3
- **(D)** 2 ✅

**Answer:** D

**Solution:**

$\displaystyle\lim_{x \to 0} \dfrac{x + 2\sin x}{\sqrt{x^2 + 2\sin x + 1} - \sqrt{\sin^2 x - x + 1}}$

$= \displaystyle\lim_{x \to 0} \dfrac{x + 2\sin x}{x^2 + 2\sin x + 1 - \sin^2 x + x - 1} \times \left(\sqrt{x^2 + 2\sin x + 1} + \sqrt{\sin^2 x - x + 1}\right)$

$= \displaystyle\lim_{x \to 0} \dfrac{x + 2\sin x}{x^2 + 2\sin x - \sin^2 x + x} \times (2)$

Applying L'H Rule

$= \displaystyle\lim_{x \to 0} \dfrac{2(1 + 2\cos x)}{2x + 2\cos x - 2\sin x\cos x + 1} = \dfrac{2(3)}{2 + 1} = 2$


---

## Q23 · Continuity and Differentiability · OK · PDF page 36

The derivative of $\tan^{-1}\left(\dfrac{\sin x - \cos x}{\sin x + \cos x}\right)$, with respect to $\dfrac{x}{2}$, where $\left(x \in \left(0, \dfrac{\pi}{2}\right)\right)$ is :

- **(A)** $\frac{2}{3}$
- **(B)** 1
- **(C)** 2 ✅
- **(D)** $\frac{1}{2}$

**Answer:** C

**Solution:**

Given $y = \tan^{-1}\left(\dfrac{\sin x - \cos x}{\sin x + \cos x}\right)$

$\Rightarrow y = \tan^{-1}\left(\dfrac{\tan x - 1}{\tan x + 1}\right)$

$\Rightarrow y = -\tan^{-1}\left(\dfrac{1 - \tan x}{1 + \tan x}\right)$

$\Rightarrow y = -\tan^{-1}\left[\tan\left(\dfrac{\pi}{4} - x\right)\right]$

$\because 0 \lt x \lt \dfrac{\pi}{2}$

$\Rightarrow -\dfrac{\pi}{2} \lt -x \lt 0$

$\Rightarrow -\dfrac{\pi}{4} \lt \dfrac{\pi}{4} - x \lt 0$

$\Rightarrow y = -\left(\dfrac{\pi}{4} - x\right)$ $\left\{\because \tan^{-1}\tan x = x\ \forall\ x \in \left(\dfrac{-\pi}{2}, \dfrac{\pi}{2}\right)\right\}$

$\Rightarrow y = x - \dfrac{\pi}{4}$

$\dfrac{dy}{d(x/2)} = \dfrac{1}{(1/2)} = 2$


---

## Q24 · Trigonometric Functions · OK · PDF page 37

Let S be the set of all $\alpha \in R$ such that the equation, $\cos 2x + \alpha\sin x = 2\alpha - 7$ has a solution. Then S is equal to :

- **(A)** [2, 6] ✅
- **(B)** [3, 7]
- **(C)** [1, 4]
- **(D)** R

**Answer:** A

**Solution:**

Given $\cos 2x + \alpha\sin x = 2\alpha - 7$

$\Rightarrow 1 - 2\sin^2 x + \alpha\sin x = 2\alpha - 7$

$\Rightarrow 2\sin^2 x - \alpha\sin x + 2\alpha - 8 = 0$

$\Rightarrow \sin x = \dfrac{\alpha \pm \sqrt{\alpha^2 - 8(2\alpha - 8)}}{4}$

$\Rightarrow \sin x = \dfrac{\alpha \pm (\alpha - 8)}{4}$

$\Rightarrow \sin x = \dfrac{\alpha + \alpha - 8}{4},\ \dfrac{\alpha - \alpha + 8}{4}$

$\sin x = 2$ (Not possible)

for solution

$-1 \le \dfrac{2\alpha - 8}{4} \le 1$

$-4 \le 2\alpha - 8 \le 4$

$\Rightarrow 4 \le 2\alpha \le 12$

$\Rightarrow \alpha \in [2, 6]$


---

## Q25 · Complex Numbers and Quadratic Equations · OK · PDF page 37

Let $z \in C$ with $\text{Im}(z) = 10$ and it satisfies $\dfrac{2z - n}{2z + n} = 2i - 1$ for some natural number n. Then :

- **(A)** $n = 20$ and $\text{Re}(z) = -10$
- **(B)** $n = 40$ and $\text{Re}(z) = 10$
- **(C)** $n = 40$ and $\text{Re}(z) = -10$ ✅
- **(D)** $n = 20$ and $\text{Re}(z) = 10$

**Answer:** C

**Solution:**

Let $z = x + 10i$

given $\dfrac{2z - n}{2z + n} = 2i - 1$

$\Rightarrow \dfrac{2(x + 10i) - n}{2(x + 10i) + n} = 2i - 1$

$\Rightarrow (2x - n) + 20i = (2i - 1)[(2x + n) + 20i]$

Comparing real and imaginary part

$\Rightarrow 2x - n = 2(-20) - (2x + n)$ and $20 = 2(2x + n) - 20$

$\Rightarrow 2x - n = -40 - 2x - n$ and $20 = 4x + 2n - 20$

$\Rightarrow 4x = -40$ and $4x + 2n = 40$

$\Rightarrow x = -10$ and $-40 + 2n = 40$

$\Rightarrow n = +40$

$\Rightarrow n = 40$ and $\text{Re}(z) = -10$


---

## Q26 · Limits and Derivatives · NEEDS_REVIEW · PDF page 37

Let $f(x) = 5 - |x - 2|$ and $g(x) = |x + 1|$, $x \in R$. If $f(x)$ attains minimum value at $\beta$, then $\displaystyle\lim_{x \to -\alpha\beta} \frac{(x - 1)(x^2 - 5x + 6)}{x^2 - 6x + 8}$ is equal to :

- **(A)** $\frac{1}{2}$ ✅
- **(B)** $-\frac{1}{2}$
- **(C)** $\frac{3}{2}$
- **(D)** $-\frac{3}{2}$

**Answer:** A

> ⚠️ The question as printed says f(x) attains a minimum at beta and never defines alpha. f(x) = 5 - |x - 2| has no minimum; the solution (and the key, option 1) take alpha = 2 as the point where f attains its maximum and beta = -1 as the point where g attains its minimum, so the limit is as x tends to 2. The question statement appears to be misprinted (it should refer to f's maximum at alpha and g's minimum at beta).

**Solution:**

$f(x) = 5 - |x - 2|$

$f(x)$ attains maximum value when $|x - 2| = 0 \Rightarrow x = 2 = \alpha$

$g(x) = |x + 1|$

$g(x)$ attains minimum value of $x = -1 = \beta$

$\displaystyle\lim_{x \to -\alpha\beta} \dfrac{(x - 1)(x^2 - 5x + 6)}{x^2 - 6x + 8}$

$= \displaystyle\lim_{x \to 2} \dfrac{(x - 1)(x - 2)(x - 3)}{(x - 2)(x - 4)}$

$= \dfrac{(2 - 1)(2 - 3)}{(2 - 4)} = \dfrac{1}{2}$


---

## Q27 · Trigonometric Functions · OK · PDF page 38

The angle of elevation of the top of a vertical tower standing on a horizontal plane is observed to be $45^\circ$ from a point A on the plane. Let B be the point 30 m vertically above the point A. If the angle of elevation of the top of the tower from B be $30^\circ$, then the distance (in m) of the foot of the tower from the point A is :

- **(A)** $15(1 + \sqrt{3})$
- **(B)** $15(3 - \sqrt{3})$
- **(C)** $15(3 + \sqrt{3})$ ✅
- **(D)** $15(5 - \sqrt{3})$

**Answer:** C

**Solution:**

<img src="images/jeemain-2019-04-12-s2-mat-q27/1.png" alt="vertical tower NM with foot N and top M on a horizontal ground line; point A on the ground sees M at an elevation of 45 degrees; point B above A sees M at an elevation of 30 degrees, and a dashed horizontal line from B meets the tower at P">

$AB = 30$ m $= NP$

In $\triangle ANM$

$\tan 45^\circ = \dfrac{MN}{AN} = 1$

$\Rightarrow MN = AN$

$PM = MN - 30 = AN - 30$

In $\triangle BPM$

$\tan 30^\circ = \dfrac{PM}{PB} = \dfrac{AN - 30}{AN}$

$\dfrac{1}{\sqrt{3}} = \dfrac{AN - 30}{AN}$

$AN = \sqrt{3}\,AN - 30\sqrt{3}$

$AN = \dfrac{30\sqrt{3}}{\sqrt{3} - 1} = \dfrac{30\sqrt{3}(\sqrt{3} + 1)}{2} = 15(3 + \sqrt{3})$


---

## Q28 · Determinants · OK · PDF page 39

A value of $\theta \in \left(0, \dfrac{\pi}{3}\right)$, for which $\begin{vmatrix} 1 + \cos^2\theta & \sin^2\theta & 4\cos 6\theta \\ \cos^2\theta & 1 + \sin^2\theta & 4\cos 6\theta \\ \cos^2\theta & \sin^2\theta & 1 + 4\cos 6\theta \end{vmatrix} = 0$, is :

- **(A)** $\frac{\pi}{18}$
- **(B)** $\frac{\pi}{9}$ ✅
- **(C)** $\frac{7\pi}{24}$
- **(D)** $\frac{7\pi}{36}$

**Answer:** B

**Solution:**

$\theta \in \left(0, \dfrac{\pi}{3}\right)$

$\begin{vmatrix} 1 + \cos^2\theta & \sin^2\theta & 4\cos 6\theta \\ \cos^2\theta & 1 + \sin^2\theta & 4\cos 6\theta \\ \cos^2\theta & \sin^2\theta & 1 + 4\cos 6\theta \end{vmatrix} = 0$

$R_2 \to R_2 - R_1,\ R_3 \to R_3 - R_1$

$\Rightarrow \begin{vmatrix} 1 + \cos^2\theta & \sin^2\theta & 4\cos 6\theta \\ -1 & 1 & 0 \\ -1 & 0 & 1 \end{vmatrix} = 0$

$C_1 \to C_1 + C_2$

$\Rightarrow \begin{vmatrix} 2 & \sin^2\theta & 4\cos 6\theta \\ 0 & 1 & 0 \\ -1 & 0 & 1 \end{vmatrix} = 0$

Expanding along first column

$\Rightarrow 2[1 - 0] - 1[-4\cos 6\theta] = 0$

$\Rightarrow 2 + 4\cos 6\theta = 0$

$\Rightarrow \cos 6\theta = -\dfrac{1}{2}$

$\Rightarrow 6\theta = \dfrac{2\pi}{3} \Rightarrow \theta = \dfrac{\pi}{9}$


---

## Q29 · Sequences and Series · OK · PDF page 39

If $a_1, a_2, a_3, \ldots$ are in A.P. such that $a_1 + a_7 + a_{16} = 40$, then the sum of the first 15 terms of this A.P. is :

- **(A)** 120
- **(B)** 150
- **(C)** 280
- **(D)** 200 ✅

**Answer:** D

**Solution:**

$a_1, a_2, a_3, \ldots, a_n$ are in A.P.

$a_1 + a_7 + a_{16} = 40$

$\Rightarrow a + a + 6d + a + 15d = 40$

$\Rightarrow 3a + 21d = 40$

$\Rightarrow a + 7d = \dfrac{40}{3}$

$S_{15} = \dfrac{15}{2}[2a + 14d]$

$= 15[a + 7d]$

$= 15 \times \dfrac{40}{3}$

$= 200$


---

## Q30 · Binomial Theorem · OK · PDF page 40

The term independent of x in the expansion of $\left(\dfrac{1}{60} - \dfrac{x^8}{81}\right) \cdot \left(2x^2 - \dfrac{3}{x^2}\right)^6$ is equal to :

- **(A)** -36 ✅
- **(B)** -108
- **(C)** 36
- **(D)** -72

**Answer:** A

**Solution:**

$\left(\dfrac{1}{60} - \dfrac{x^8}{81}\right) \cdot \left(2x^2 - \dfrac{3}{x^2}\right)^6$

term independent of x will be

$\dfrac{1}{60} \times$ term independent of x in $\left(2x^2 - \dfrac{3}{x^2}\right)^6 - \dfrac{1}{81} \times$ term of $x^{-8}$ in $\left(2x^2 - \dfrac{3}{x^2}\right)^6$

$T_{r+1}$ in $\left(2x^2 - \dfrac{3}{x^2}\right)^6$ will be

$T_{r+1} = {}^6C_r(2x^2)^{6-r}\left(-\dfrac{3}{x^2}\right)^r$

$= {}^6C_r\, 2^{6-r}(-1)^r \times 3^r \times x^{12 - 2r - 2r}$

Case-I : For term independent of x is $12 - 4r = 0 \Rightarrow r = 3$

$T_4 = -{}^6C_3 \times 2^3 \times 3^3 x^0 = -20 \times 2^3 \times 3^3$

Case-II : For term of $x^{-8}$, $12 - 4r = -8 \Rightarrow 4r = 20 \Rightarrow r = 5$

$T_6 = {}^6C_5 \cdot 2^1 \cdot (-1) \cdot 3^5 \cdot x^{-8}$

Required ans. $= \dfrac{1}{60} \times (-20)2^3 \times 3^3 - \dfrac{1}{81} \times 6 \times 2 \times (-1) \times 3^5$

$= -72 + 36 = -36$
