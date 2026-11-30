# 3 Sep 2020 Shift 1 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-03-s1/careerpoint_que_1733312198.pdf`


---

## Q1 · Sets · OK · PDF page 23

The proposition $p \to \sim(p \wedge \sim q)$ is equivalent to

- **(A)** $(\sim p) \vee q$ ✅
- **(B)** $(\sim p) \vee (\sim q)$
- **(C)** $q$
- **(D)** $(\sim p) \wedge q$

**Answer:** A

**Solution:**

$p \to \sim(p \wedge \sim q)$

$= \sim p \vee \sim(p \wedge \sim q)$

$= \sim p \vee \sim p \vee q$

$= \sim(p \wedge q) \vee q$

$= \sim p \vee q$


---

## Q2 · Application of Integrals · OK · PDF page 23

The area (in sq. units) of the region $\{(x, y) : 0 \le y \le x^2 + 1,\ 0 \le y \le x + 1,\ \frac{1}{2} \le x \le 2\}$ is

- **(A)** $\frac{23}{6}$
- **(B)** $\frac{79}{24}$ ✅
- **(C)** $\frac{79}{16}$
- **(D)** $\frac{23}{16}$

**Answer:** B

**Solution:**

$0 \le y \le x^2 + 1,\ 0 \le y \le x + 1,\ \frac{1}{2} \le x \le 2$

<img src="images/jeemain-2020-09-03-s1-mat-q2/1.png" alt="the parabola y = x squared + 1 and the line y = x + 1 drawn with the vertical lines x = 1/2, x = 1 and x = 2; they meet at (2, 3) and the region under the parabola from x = 1/2 to 1, then under the line from x = 1 to 2, down to the x-axis, is shaded">

Required area $= \displaystyle\int_{1/2}^{1} (x^2 + 1)\,dx + \frac{1}{2}(2 + 3) \times 1$

$= \frac{19}{24} + \frac{5}{2} = \frac{79}{24}$


---

## Q3 · Binomial Theorem · OK · PDF page 23

If the number of integral terms in the expansion of $(3^{1/2} + 5^{1/8})^n$ is exactly 33, then the least value of n is-

- **(A)** 128
- **(B)** 264
- **(C)** 256 ✅
- **(D)** 248

**Answer:** C

**Solution:**

$T_{r+1} = {}^nC_r\,(3)^{\frac{n-r}{2}}(5)^{\frac{r}{8}}\ \ (n \ge r)$

Clearly r should be a multiple of 8.

$\therefore$ there are exactly 33 integral terms

possible values of r can be

$0, 8, 16, \ldots, 32 \times 8$

$\therefore$ least value of $n = 256$.


---

## Q4 · Inverse Trigonometric Functions · OK · PDF page 24

$2\pi - \left(\sin^{-1}\frac{4}{5} + \sin^{-1}\frac{5}{13} + \sin^{-1}\frac{16}{65}\right)$ is equal to-

- **(A)** $\frac{3\pi}{2}$ ✅
- **(B)** $\frac{7\pi}{4}$
- **(C)** $\frac{\pi}{2}$
- **(D)** $\frac{5\pi}{4}$

**Answer:** A

**Solution:**

$2\pi - \left(\sin^{-1}\left(\frac{4}{5}\right) + \sin^{-1}\left(\frac{5}{13}\right) + \sin^{-1}\left(\frac{16}{65}\right)\right)$

$= 2\pi - \left(\tan^{-1}\left(\frac{4}{3}\right) + \tan^{-1}\left(\frac{5}{12}\right) + \tan^{-1}\left(\frac{16}{63}\right)\right)$

$= 2\pi - \left(\tan^{-1}\left(\frac{63}{16}\right) + \tan^{-1}\left(\frac{16}{63}\right)\right)$

$= 2\pi - \frac{\pi}{2} = \frac{3\pi}{2}$


---

## Q5 · Three Dimensional Geometry · OK · PDF page 24

The lines

$\vec{r} = (\hat{i} - \hat{j}) + l(2\hat{i} + \hat{k})$ and

$\vec{r} = (2\hat{i} - \hat{j}) + m(\hat{i} + \hat{j} - \hat{k})$

- **(A)** intersect for all values of $l$ and $m$
- **(B)** do not intersect for any values of $l$ and $m$ ✅
- **(C)** intersect when $l = 2$ and $m = \frac{1}{2}$
- **(D)** intersect when $l = 1$ and $m = 2$

**Answer:** B

**Solution:**

$\vec{r} = \hat{i}(1 + 2\ell) + \hat{j}(-1) + \hat{k}(\ell)$

$\vec{r} = \hat{i}(2 + m) + \hat{j}(m - 1) + \hat{k}(-m)$

For intersection

$1 + 2\ell = 2 + m$ ....(i)

$-1 = m - 1$ ....(ii)

$\ell = -m$ .......(iii)

from (ii) $m = 0$

from (iii) $\ell = 0$

These values of m and $\ell$ do not satisfy equation (i).

Hence the two lines do not intersect for any values of $\ell$ and m


---

## Q6 · Integrals · OK · PDF page 25

$\displaystyle\int_{-\pi}^{\pi} \left| \pi - |x| \right| dx$ is equal to-

- **(A)** $\pi^2$ ✅
- **(B)** $\frac{\pi^2}{2}$
- **(C)** $2\pi^2$
- **(D)** $\sqrt{2}\,\pi^2$

**Answer:** A

**Solution:**

$\displaystyle\int_{-\pi}^{\pi} \left| \pi - |x| \right| dx = 2\int_0^{\pi} |\pi - x|\,dx$

$= 2\displaystyle\int_0^{\pi} (\pi - x)\,dx$

$= 2\left[\pi x - \frac{x^2}{2}\right]_0^{\pi} = \pi^2$


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 25

Consider the two sets :

$A = \{m \in R : \text{both the roots of } x^2 - (m + 1)x + m + 4 = 0 \text{ are real}\}$ and $B = \{-3, 5\}$.

Which of the following is not true ?

- **(A)** $A \cap B = \{-3\}$
- **(B)** $A \cup B = R$
- **(C)** $A - B = (-\infty, -3) \cup (5, \infty)$ ✅
- **(D)** $B - A = (-3, 5)$

**Answer:** C

> ⚠️ In the solution the printed B is the interval [-3, 5], while the question says B = {-3, 5}; the answer is unaffected.

**Solution:**

$A : D \ge 0$

$\Rightarrow (m + 1)^2 - 4(m + 4) \ge 0$

$\Rightarrow m^2 + 2m + 1 - 4m - 16 \ge 0$

$\Rightarrow m^2 - 2m - 15 \ge 0$

$\Rightarrow (m - 5)(m + 3) \ge 0$

$\Rightarrow m \in (-\infty, -3] \cup [5, \infty)$

$\therefore A = (-\infty, -3] \cup [5, \infty)$

$B = [-3, 5]$

$A - B = (-\infty, -3) \cup [5, \infty)$

$A \cap B = \{-3\}$

$B - A = (-3, 5)$

$A \cup B = R$


---

## Q8 · Complex Numbers and Quadratic Equations · OK · PDF page 26

If $\alpha$ and $\beta$ are the roots of the equation $x^2 + px + 2 = 0$ and $\frac{1}{\alpha}$ and $\frac{1}{\beta}$ are the roots of the equation $2x^2 + 2qx + 1 = 0$, then $\left(\alpha - \frac{1}{\alpha}\right)\left(\beta - \frac{1}{\beta}\right)\left(\alpha + \frac{1}{\beta}\right)\left(\beta + \frac{1}{\alpha}\right)$ is equal to-

- **(A)** $\frac{9}{4}(9 - q^2)$
- **(B)** $\frac{9}{4}(9 + q^2)$
- **(C)** $\frac{9}{4}(9 - p^2)$ ✅
- **(D)** $\frac{9}{4}(9 + p^2)$

**Answer:** C

**Solution:**

$\alpha, \beta$ are roots of $x^2 + px + 2 = 0$

$\Rightarrow \alpha^2 + p\alpha + 2 = 0$ & $\beta^2 + p\beta + 2 = 0$

$\Rightarrow \frac{1}{\alpha}, \frac{1}{\beta}$ are roots of $2x^2 + px + 1 = 0$

But $\frac{1}{\alpha}, \frac{1}{\beta}$ are roots of $2x^2 + 2qx + 1 = 0$

$\Rightarrow p = 2q$

Also $\alpha + \beta = -p$, $\alpha\beta = 2$

$\left(\alpha - \frac{1}{\alpha}\right)\left(\beta - \frac{1}{\beta}\right)\left(\alpha + \frac{1}{\beta}\right)\left(\beta + \frac{1}{\alpha}\right)$

$= \left(\frac{\alpha^2 - 1}{\alpha}\right)\left(\frac{\beta^2 - 1}{\beta}\right)\left(\frac{\alpha\beta + 1}{\beta}\right)\left(\frac{\alpha\beta + 1}{\alpha}\right)$

$= \frac{(-p\alpha - 3)(-p\beta - 3)(\alpha\beta + 1)^2}{(\alpha\beta)^2}$

$= \frac{9}{4}\left(p\alpha\beta + 3p(\alpha + \beta) + 9\right)$

$= \frac{9}{4}(9 - p^2) = \frac{9}{4}(9 - 4q^2)$


---

## Q9 · Conic Sections · OK · PDF page 26

Let P be a point on the parabola, $y^2 = 12x$ and N be the foot of the perpendicular drawn from P on the axis of the parabola. A line is now drawn through the mid-point M of PN, parallel to its axis which meets the parabola at Q. If the y-intercept of the line NQ is $\frac{4}{3}$, then-

- **(A)** $PN = 4$
- **(B)** $MQ = \frac{1}{4}$ ✅
- **(C)** $PN = 3$
- **(D)** $MQ = \frac{1}{3}$

**Answer:** B

> ⚠️ The printed figure labels the y-intercept as (0, 4/9), but the question and working use 4/3.

**Solution:**

<img src="images/jeemain-2020-09-03-s1-mat-q9/1.png" alt="the parabola y squared = 12x opening to the right with P on its upper branch; N is the foot of the perpendicular from P on the x-axis and M is the mid-point of PN; the horizontal line through M meets the parabola at Q; the line NQ is extended to cut the y-axis at the point (0, 4/9)">

Let $P = (3t^2, 6t)$; $N = (3t^2, 0)$

$M = (3t^2, 3t)$

Equation of MQ : $y = 3t$

$\therefore Q = \left(\frac{3}{4}t^2, 3t\right)$

Equation of NQ

$y = \dfrac{3t}{\left(\frac{3}{4}t^2 - 3t^2\right)}(x - 3t^2)$

y-intercept of $NQ = 4t = \frac{4}{3} \Rightarrow t = \frac{1}{3}$

$\therefore MQ = \frac{9}{4}t^2 = \frac{1}{4}$

$PN = 6t = 2$


---

## Q10 · Determinants · OK · PDF page 27

If $\Delta = \begin{vmatrix} x - 2 & 2x - 3 & 3x - 4 \\ 2x - 3 & 3x - 4 & 4x - 5 \\ 3x - 5 & 5x - 8 & 10x - 17 \end{vmatrix} = Ax^3 + Bx^2 + Cx + D$, then B + C is equal to-

- **(A)** -3 ✅
- **(B)** 9
- **(C)** -1
- **(D)** 1

**Answer:** A

**Solution:**

$\Delta = \begin{vmatrix} x - 2 & 2x - 3 & 3x - 4 \\ 2x - 3 & 3x - 4 & 4x - 5 \\ 3x - 5 & 5x - 8 & 10x - 17 \end{vmatrix} = Ax^3 + Bx^2 + Cx + D$

$R_2 \to R_2 - R_1$, $R_3 \to R_3 - R_2$

$\Delta = \begin{vmatrix} x - 2 & 2x - 3 & 3x - 4 \\ x - 1 & x - 1 & x - 1 \\ x - 2 & 2(x - 2) & 6(x - 2) \end{vmatrix}$

$= (x - 1)(x - 2)\begin{vmatrix} x - 2 & 2x - 3 & 3x - 4 \\ 1 & 1 & 1 \\ 1 & 2 & 6 \end{vmatrix}$

$= -3(x - 1)^2(x - 2) = -3x^3 + 12x^2 - 15x + 6$

$\therefore B + C = 12 - 15 = -3$


---

## Q11 · Sequences and Series · OK · PDF page 27

If the first term of an A.P. is 3 and the sum of its first 25 terms is equal to the sum of its next 15 terms, then the common difference of this A.P. is-

- **(A)** $\frac{1}{7}$
- **(B)** $\frac{1}{4}$
- **(C)** $\frac{1}{5}$
- **(D)** $\frac{1}{6}$ ✅

**Answer:** D

> ⚠️ The printed working has [2 x 2 + 24d] on the right-hand side, a typo for [2 x 3 + 24d] (first term 3); the printed answer d = 1/6 is correct with 3. The solution is given with 3.

**Solution:**

Sum of $1^{st}$ 25 terms = sum of its next 15 terms

$\Rightarrow (T_1 + \ldots + T_{25}) = (T_{26} + \ldots + T_{40})$

$\Rightarrow (T_1 + \ldots + T_{40}) = 2(T_1 + \ldots + T_{25})$

$\Rightarrow \frac{40}{2}[2 \times 3 + (39d)] = 2 \times \frac{25}{2}[2 \times 3 + 24d]$

$\Rightarrow d = \frac{1}{6}$


---

## Q12 · Probability · OK · PDF page 28

A dice is thrown two times and the sum of the scores appearing on the dice is observed to be a multiple of 4. Then the conditional probability that the score 4 has appeared atleast once is-

- **(A)** $\frac{1}{8}$
- **(B)** $\frac{1}{9}$ ✅
- **(C)** $\frac{1}{3}$
- **(D)** $\frac{1}{4}$

**Answer:** B

**Solution:**

A : Sum obtained is a multiple of 4.

$A = \{(1, 3), (2, 2), (3, 1), (2, 6), (3, 5), (4, 4), (5, 3), (6, 2), (6, 6)\}$

B : Score of 4 has appeared at least once.

$B = \{(1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (4, 1), (4, 2), (4, 3), (4, 5), (4, 6)\}$

Required probability $= P\left(\frac{B}{A}\right) = \frac{P(B \cap A)}{P(A)}$

$= \frac{1/36}{9/36} = \frac{1}{9}$


---

## Q13 · Permutations and Combinations · OK · PDF page 28

The value of $(2 \cdot {}^1P_0 - 3 \cdot {}^2P_1 + 4 \cdot {}^3P_2 - \ldots$ up to $51^{th}$ term) + $(1! - 2! + 3! - \ldots$ up to $51^{th}$ term) is equal to-

- **(A)** $1 + (52)!$ ✅
- **(B)** $1 - 51(51)!$
- **(C)** 1
- **(D)** $1 + (51)!$

**Answer:** A

**Solution:**

$S = (2 \cdot {}^1P_0 - 3 \cdot {}^2P_1 + 4 \cdot {}^3P_2 \ldots$ upto 51 terms)

$+ (1! - 2! + 3! \ldots$ upto 51 terms)

$[\because {}^nP_{n-1} = n!]$

$\therefore S = (2 \times 1! - 3 \times 2! + 4 \times 3! \ldots 52 \cdot 51!)$

$+ (1! - 2! + 3! \ldots (51)!)$

$= (2! - 3! + 4! \ldots + 52!)$

$+ (1! - 2! + 3! - 4! + \ldots + (51)!)$

$= 1! + 52!$


---

## Q14 · Three Dimensional Geometry · OK · PDF page 28

The foot of the perpendicular drawn from the point (4, 2, 3) to the line joining the points (1, -2, 3) and (1, 1, 0) lies on the plane.

- **(A)** $x + 2y - z = 1$
- **(B)** $x - y - 2z = 1$
- **(C)** $x - 2y + z = 1$
- **(D)** $2x + y - z = 1$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2020-09-03-s1-mat-q14/1.png" alt="point P(4, 2, 3) above the line segment AB with A(1, -2, 3) and B(1, 1, 0); the perpendicular from P meets AB at M with a right angle marked">

Equation of $AB = \vec{r} = (\hat{i} + \hat{j}) + \lambda(3\hat{j} - 3\hat{k})$

Let coordinates of $M = (1, (1 + 3\lambda), -3\lambda)$,

$\overrightarrow{PM} = -3\hat{i} + (3\lambda - 1)\hat{j} - 3(\lambda + 1)\hat{k}$

$\overrightarrow{AB} = 3\hat{j} - 3\hat{k}$

$\therefore \overrightarrow{PM} \perp \overrightarrow{AB} \Rightarrow \overrightarrow{PM} \cdot \overrightarrow{AB} = 0$

$\Rightarrow 3(3\lambda - 1) + 9(\lambda + 1) = 0$

$\Rightarrow \lambda = -\frac{1}{3}$

$\therefore M = (1, 0, 1)$

Clearly M lies on $2x + y - z = 1$.


---

## Q15 · Limits and Derivatives · OK · PDF page 29

Let [t] denote the greatest integer $\le t$. If for some $\lambda \in R - \{0, 1\}$, $\displaystyle\lim_{x \to 0}\left|\frac{1 - x + |x|}{\lambda - x + [x]}\right| = L$, then L is equal to-

- **(A)** $\frac{1}{2}$
- **(B)** 0
- **(C)** 2 ✅
- **(D)** 1

**Answer:** C

> ⚠️ In the printed RHL working the denominator is written as lambda - x + 1; since [x] = 0 for x slightly above 0 it should be lambda - x + 0. The result 1/|lambda| is unchanged. The solution is given with 0.

**Solution:**

LHL : $\displaystyle\lim_{x \to 0^-}\left|\frac{1 - x - x}{\lambda - x - 1}\right| = \left|\frac{1}{\lambda - 1}\right|$

RHL : $\displaystyle\lim_{x \to 0^+}\left|\frac{1 - x + x}{\lambda - x + 0}\right| = \left|\frac{1}{\lambda}\right|$

For existence of limit

LHL = RHL

$\Rightarrow \frac{1}{|\lambda - 1|} = \frac{1}{|\lambda|} \Rightarrow \lambda = \frac{1}{2}$

$\therefore L = \frac{1}{|\lambda|} = 2$


---

## Q16 · Application of Derivatives · OK · PDF page 29

The function, $f(x) = (3x - 7)x^{2/3},\ x \in R$, is increasing for all x lying in

- **(A)** $(-\infty, 0) \cup \left(\frac{3}{7}, \infty\right)$
- **(B)** $(-\infty, 0) \cup \left(\frac{14}{15}, \infty\right)$ ✅
- **(C)** $\left(-\infty, \frac{14}{15}\right)$
- **(D)** $\left(-\infty, \frac{14}{15}\right) \cup (0, \infty)$

**Answer:** B

**Solution:**

$f(x) = (3x - 7)x^{2/3}$

$\Rightarrow f(x) = 3x^{5/3} - 7x^{2/3}$

$\Rightarrow f'(x) = 5x^{2/3} - \frac{14}{3x^{1/3}}$

$= \frac{15x - 14}{3x^{1/3}} > 0$

Sign of $f'(x)$: $+$ for $x \lt 0$, $-$ for $0 \lt x \lt \frac{14}{15}$, $+$ for $x \gt \frac{14}{15}$

$\therefore f'(x) > 0\ \forall x \in (-\infty, 0) \cup \left(\frac{14}{15}, \infty\right)$


---

## Q17 · Differential Equations · OK · PDF page 30

The solution curve of differential equation, $(1 + e^{-x})(1 + y^2)\dfrac{dy}{dx} = y^2$, which passes through the point (0, 1) is-

- **(A)** $y^2 + 1 = y\left(\log_e\left(\frac{1 + e^x}{2}\right) + 2\right)$
- **(B)** $y^2 = 1 + y\log_e\left(\frac{1 + e^x}{2}\right)$ ✅
- **(C)** $y^2 = 1 + y\log_e\left(\frac{1 + e^{-x}}{2}\right)$
- **(D)** $y^2 + 1 = y\left(\log_e\left(\frac{1 + e^{-x}}{2}\right) + 2\right)$

**Answer:** B

**Solution:**

$(1 + e^{-x})(1 + y^2)\dfrac{dy}{dx} = y^2$

$\Rightarrow (1 + y^{-2})\,dy = \left(\dfrac{e^x}{1 + e^x}\right)dx$

$\Rightarrow \left(y - \dfrac{1}{y}\right) = \ln(1 + e^x) + c$

$\therefore$ It passes through $(0, 1) \Rightarrow c = -\ln 2$

$\Rightarrow y^2 = 1 + y\,\ln\left(\dfrac{1 + e^x}{2}\right)$


---

## Q18 · Conic Sections · OK · PDF page 30

A hyperbola having the transverse axis of length $\sqrt{2}$ has the same foci as that of the ellipse $3x^2 + 4y^2 = 12$, then this hyperbola does not pass through which of the following points ?

- **(A)** $\left(\frac{\sqrt{3}}{2}, \frac{1}{\sqrt{2}}\right)$ ✅
- **(B)** $\left(-\sqrt{\frac{3}{2}}, 1\right)$
- **(C)** $\left(\frac{1}{\sqrt{2}}, 0\right)$
- **(D)** $\left(1, -\frac{1}{\sqrt{2}}\right)$

**Answer:** A

**Solution:**

Ellipse : $\frac{x^2}{4} + \frac{y^2}{3} = 1$

eccentricity $= \sqrt{1 - \frac{3}{4}} = \frac{1}{2}$

$\therefore$ foci $= (\pm 1, 0)$

for hyperbola, given $2a = \sqrt{2} \Rightarrow a = \frac{1}{\sqrt{2}}$

$\therefore$ hyperbola will be

$\frac{x^2}{1/2} - \frac{y^2}{b^2} = 1$

eccentricity $= \sqrt{1 + 2b^2}$

$\therefore$ foci $= \left(\pm\sqrt{\frac{1 + 2b^2}{2}}, 0\right)$

$\because$ Ellipse and hyperbola have same foci

$\Rightarrow \sqrt{\frac{1 + 2b^2}{2}} = 1$

$\Rightarrow b^2 = \frac{1}{2}$

$\therefore$ Equation of hyperbola : $\frac{x^2}{1/2} - \frac{y^2}{1/2} = 1$

$\Rightarrow x^2 - y^2 = \frac{1}{2}$

Clearly $\left(\frac{\sqrt{3}}{2}, \frac{1}{\sqrt{2}}\right)$ does not lie on it.


---

## Q19 · Continuity and Differentiability · OK · PDF page 31

If $y^2 + \log_e(\cos^2 x) = y,\ x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, then-

- **(A)** $|y''(0)| = 2$ ✅
- **(B)** $|y'(0)| + |y''(0)| = 3$
- **(C)** $|y'(0)| + |y''(0)| = 1$
- **(D)** $y''(0) = 0$

**Answer:** A

**Solution:**

$y^2 + \ln(\cos^2 x) = y$, $x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$

for $x = 0$, $y = 0$ or $1$

Differentiating wrt x

$\Rightarrow 2yy' - 2\tan x = y'$

At $(0, 0)$ $y' = 0$

At $(0, 1)$ $y' = 0$

Differentiating wrt x

$2yy'' + 2(y')^2 - 2\sec^2 x = y''$

At $(0, 0)$ $y'' = -2$

At $(0, 1)$ $y'' = 2$

$\therefore |y''(0)| = 2$


---

## Q20 · Statistics · OK · PDF page 31

For the frequency distribution :

Variate (x) : $x_1, x_2, x_3, \ldots, x_{15}$

Frequency (f) : $f_1, f_2, f_3, \ldots, f_{15}$

where $0 \lt x_1 \lt x_2 \lt x_3 \lt \ldots \lt x_{15} = 10$ and $\displaystyle\sum_{i=1}^{15} f_i > 0$, the standard deviation cannot be

- **(A)** 1
- **(B)** 4
- **(C)** 2
- **(D)** 6 ✅

**Answer:** D

**Solution:**

$\because \sigma^2 \le \frac{1}{4}(M - m)^2$

Where M and m are upper and lower bounds of values of any random variable.

$\because \sigma^2 \le \frac{1}{4}(10 - 0)^2$

$\Rightarrow 0 \lt \sigma \lt 5$

$\therefore \sigma \ne 6$.


---

## Q21 · Conic Sections · OK · PDF page 32

The diameter of the circle, whose centre lies on the line $x + y = 2$ in the first quadrant and which touches both the lines $x = 3$ and $y = 2$, is \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

<img src="images/jeemain-2020-09-03-s1-mat-q21/1.png" alt="a circle with its centre on the line x + y = 2, touching the vertical line x = 3 on its right and the horizontal line y = 2 on its top">

$\because$ center lies on $x + y = 2$ and in $1^{st}$ quadrant

center $= (\alpha, 2 - \alpha)$

where $\alpha > 0$ and $2 - \alpha > 0 \Rightarrow 0 \lt \alpha \lt 2$

$\because$ circle touches $x = 3$ and $y = 2$

$\Rightarrow |3 - \alpha| = |2 - (2 - \alpha)| =$ radius

$\Rightarrow |3 - \alpha| = |\alpha| \Rightarrow \alpha = \frac{3}{2}$

$\therefore$ radius $= \alpha$

$\Rightarrow$ Diameter $= 2\alpha = 3$


---

## Q22 · Limits and Derivatives · OK · PDF page 32

If $\displaystyle\lim_{x \to 0}\left\{\frac{1}{x^8}\left(1 - \cos\frac{x^2}{2} - \cos\frac{x^2}{4} + \cos\frac{x^2}{2}\cos\frac{x^2}{4}\right)\right\} = 2^{-k}$, then the value of k is \_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

$\displaystyle\lim_{x \to 0}\left\{\frac{1}{x^8}\left(1 - \cos\frac{x^2}{2} - \cos\frac{x^2}{4} + \cos\frac{x^2}{2}\cos\frac{x^2}{4}\right)\right\} = 2^{-k}$

$\Rightarrow \displaystyle\lim_{x \to 0}\frac{\left(1 - \cos\frac{x^2}{2}\right)\left(1 - \cos\frac{x^2}{4}\right)}{4\left(\frac{x^2}{2}\right)^2 \cdot 16\left(\frac{x^2}{4}\right)^2} = \frac{1}{8} \times \frac{1}{32} = 2^{-k}$

$\Rightarrow 2^{-8} = 2^{-k} \Rightarrow k = 8$.


---

## Q23 · Matrices · OK · PDF page 33

Let $A = \begin{bmatrix} x & 1 \\ 1 & 0 \end{bmatrix},\ x \in R$ and $A^4 = [a_{ij}]$. If $a_{11} = 109$, then $a_{22}$ is equal to \_\_\_\_\_\_.


**Answer:** 10 (± 0)

**Solution:**

$A = \begin{bmatrix} x & 1 \\ 1 & 0 \end{bmatrix}$

$A^2 = \begin{bmatrix} x & 1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} x & 1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} x^2 + 1 & x \\ x & 1 \end{bmatrix}$

$A^4 = \begin{bmatrix} x^2 + 1 & x \\ x & 1 \end{bmatrix}\begin{bmatrix} x^2 + 1 & x \\ x & 1 \end{bmatrix}$

$= \begin{bmatrix} (x^2 + 1)^2 + x^2 & x(x^2 + 1) + x \\ x(x^2 + 1) + x & x^2 + 1 \end{bmatrix}$

$a_{11} = (x^2 + 1)^2 + x^2 = 109$

$\Rightarrow x = \pm 3$

$a_{22} = x^2 + 1 = 10$


---

## Q24 · Sequences and Series · OK · PDF page 33

The value of $(0.16)^{\log_{2.5}\left(\frac{1}{3} + \frac{1}{3^2} + \frac{1}{3^3} + \ldots\text{ to }\infty\right)}$ is equal to \_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$(0.16)^{\log_{2.5}\left(\frac{1}{3} + \frac{1}{3^2} + \ldots\text{ to }\infty\right)}$

$= \left(\frac{4}{25}\right)^{\log_{\left(\frac{5}{2}\right)}\left(\frac{1}{2}\right)}$

$= \left(\frac{1}{2}\right)^{\log_{\left(\frac{5}{2}\right)}\left(\frac{4}{25}\right)} = \left(\frac{1}{2}\right)^{-2} = 4$


---

## Q25 · Complex Numbers and Quadratic Equations · OK · PDF page 33

If $\left(\frac{1 + i}{1 - i}\right)^{m/2} = \left(\frac{1 + i}{1 - i}\right)^{n/3} = 1$, $(m, n \in N)$, then the greatest common divisor of the least values of m and n is \_\_\_\_\_\_.


**Answer:** 4 (± 0)

> ⚠️ The printed working writes the base of the second power as (1+i)/(i-1) instead of the question's (1+i)/(1-i); it is kept as printed and the answer is unaffected.

**Solution:**

$\left(\frac{1 + i}{1 - i}\right)^{m/2} = \left(\frac{1 + i}{i - 1}\right)^{n/3} = 1$

$\Rightarrow \left(\frac{(1 + i)^2}{2}\right)^{m/2} = \left(\frac{(1 + i)^2}{-2}\right)^{n/3} = 1$

$\Rightarrow (i)^{m/2} = (-i)^{n/3} = 1$

$\Rightarrow \frac{m}{2} = 4k_1$ and $\frac{n}{3} = 4k_2$

$\Rightarrow m = 8k_1$ and $n = 12k_2$

Least value of $m = 8$ and $n = 12$.

$\therefore$ GCD $= 4$
