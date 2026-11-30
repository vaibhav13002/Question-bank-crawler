# 10 Jan 2019 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-01-10-s2/careerpoint_que_1733380749.pdf`


---

## Q1 · Conic Sections · OK · PDF page 28

The length of the chord of the parabola $x^2 = 4y$ having equation $x - \sqrt{2}y + 4\sqrt{2} = 0$ is -

- **(A)** $8\sqrt{2}$
- **(B)** $6\sqrt{3}$ ✅
- **(C)** $3\sqrt{2}$
- **(D)** $2\sqrt{11}$

**Answer:** B

**Solution:**

Parabola $x^2 = 4y$ $\ldots$(i)

Chord $x - \sqrt{2}y + 4\sqrt{2} = 0$ $\ldots$(ii)

Solving (i) &amp; (ii)

$(\sqrt{2})^2 (y - 4)^2 = 4y$

$\Rightarrow 2y^2 - 16y + 32 = 4y$

$\Rightarrow 2y^2 - 20y + 32 = 0$

$\Rightarrow y^2 - 10y + 16 = 0$

$\Rightarrow (y - 2)(y - 8) = 0$

$y = 2$ and $y = 8$

from (ii) $x = -2\sqrt{2}$ and $x = 4\sqrt{2}$

$A(-2\sqrt{2}, 2)$, $B(4\sqrt{2}, 8)$

Length of chord = distance between A and B

$= \sqrt{(6\sqrt{2})^2 + (6)^2}$

$= 6\sqrt{3}$


---

## Q2 · Relations and Functions · OK · PDF page 28

Let N be the set of natural numbers and two functions f and g be defined as $f, g : N \to N$ such that

$f(n) = \begin{cases} \dfrac{n + 1}{2} & ; \text{ if } n \text{ is odd}  \dfrac{n}{2} & ; \text{ if } n \text{ is even} \end{cases}$; and $g(n) = n - (-1)^n$. Then fog is

- **(A)** neither one-one nor onto
- **(B)** onto but not one-one ✅
- **(C)** both one-one and onto
- **(D)** one-one but not onto

**Answer:** B

> ⚠️ Source slip in the working: f(1) = (1 + 1)/2 = 1, not 0, and the diagram built from it is wrong. The correct fog(n) is the ceiling of n/2, which is onto but not one-one, so the printed answer stands.

**Solution:**

For $f(g(n))$

at $n = 1$: $g(n) = 1 - (-1)^1 = 1 - (-1) = 2$, $f(2) = \frac{2}{2} = 1$

at $n = 2$: $g(n) = 2 - (-1)^2 = 2 - (1) = 1$, $f(1) = 0$

at $n = 3$: $g(n) = 3 - (-1)^3 = 3 - (-1) = 4$, $f(4) = 2$

at $n = 4$: $g(n) = 4 - (-1)^4 = 4 - (1) = 3$, $f(3) = 1$

The mapping diagram shows $1 \to 1$, $2 \to 0$, $3 \to 2$, $4 \to 1$.

many one onto or onto but not one-one


---

## Q3 · Straight Lines · OK · PDF page 29

Two sides of a parallelogram are along the lines, $x + y = 3$ &amp; $x - y + 3 = 0$. If its diagonals intersect at $(2, 4)$, then one of its vertex is -

- **(A)** $(2, 1)$
- **(B)** $(2, 6)$
- **(C)** $(3, 5)$
- **(D)** $(3, 6)$ ✅

**Answer:** D

**Solution:**

Take the parallelogram ABCD with $A(0, 3)$ (the intersection of $x + y = 3$ and $y - x = 3$), $B(h, 3 - h)$ on $x + y = 3$, $C(4, 5)$, $D$ on $y - x = 3$, and diagonals meeting at $E(2, 4)$.

Slope of $BC = 1$

$\Rightarrow \frac{3 - h - 5}{h - 4} = 1 \Rightarrow h = 1 \Rightarrow B(1, 2)$

Now, E is the mid point of BD so $D(3, 6)$


---

## Q4 · Statistics · OK · PDF page 30

If mean and standard deviation of 5 observations $x_1, x_2, x_3, x_4, x_5$ are 10 and 3, respectively, then the variance of 6 observations $x_1, x_2, \ldots, x_5$ and $-50$ is equal to

- **(A)** 582.5
- **(B)** 507.5 ✅
- **(C)** 586.5
- **(D)** 509.5

**Answer:** B

**Solution:**

S.D. = 3

variance = 9

$9 = \frac{1}{5}\sum_{i=1}^{5} x_i^2 - (\bar{x})^2$

$x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 = 5 \times 109$

variance of $x_1, x_2, x_3, x_4, x_5$ &amp; $-50$

variance $= \frac{1}{6}\sum_{i=1}^{6} x_i^2 - (\bar{x})^2$

$= \frac{1}{6}\left(x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 + 2500\right) - (\bar{x})^2$

($\because\ \bar{x} = 0$ of $x_1, x_2, x_3, x_4, x_5, -50$)

$= \frac{1}{6}(5 \times 109 + 2500)$

$= 507.5$


---

## Q5 · Inverse Trigonometric Functions · OK · PDF page 30

The value of $\cot\left(\sum_{n=1}^{19} \cot^{-1}\left(1 + \sum_{p=1}^{n} 2p\right)\right)$ is -

- **(A)** $\frac{22}{23}$
- **(B)** $\frac{23}{22}$
- **(C)** $\frac{21}{19}$ ✅
- **(D)** $\frac{19}{21}$

**Answer:** C

**Solution:**

$\sum_{n=1}^{19} \cot^{-1}\left(1 + \frac{2n(n + 1)}{2}\right)$

$= \tan^{-1}\left(\frac{1}{1 + n(n + 1)}\right) = \tan^{-1}\left(\frac{(n + 1) - n}{1 + n(n + 1)}\right) = \sum_{n=1}^{19} \tan^{-1}(n + 1) - \tan^{-1}(n)$

$= \tan^{-1}(2) - \tan^{-1}(1) + \tan^{-1}(3) - \tan^{-1}(2) + \ldots + \tan^{-1}(20) - \tan^{-1}(19)$

$\cot\left[\sum_{n=1}^{19} \cot^{-1}\left(1 + \sum_{p=1}^{n} 2p\right)\right] = \cot(\tan^{-1} 20 - \tan^{-1} 1)$

$= \cot\left(\tan^{-1}\left(\frac{20 - 1}{1 + 20 \cdot 1}\right)\right) = \cot\left(\tan^{-1}\left(\frac{19}{21}\right)\right)$

$= \cot\left(\cot^{-1}\left(\frac{21}{19}\right)\right) = \frac{21}{19}$


---

## Q6 · Trigonometric Functions · OK · PDF page 31

The value of $\cos\frac{\pi}{2^2} \cdot \cos\frac{\pi}{2^3} \cdots\cdots\cos\frac{\pi}{2^{10}} \cdot \sin\frac{\pi}{2^{10}}$ is -

- **(A)** $\frac{1}{256}$
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{1}{1024}$
- **(D)** $\frac{1}{512}$ ✅

**Answer:** D

**Solution:**

$\left\{\cos\theta \cdot \cos(2^1\theta) \cdot \cos(2^2\theta) \cdots\cdots \cos(2^{n-1}\theta) = \frac{\sin 2^n\theta}{2^n \sin\theta}\right\}$

$= \left(\cos\frac{\pi}{2^2} \cdot \cos\frac{\pi}{2^3} \cdot \cos\frac{\pi}{2^4} \cdots \cos\frac{\pi}{2^{10}}\right)\sin\frac{\pi}{2^{10}}$

$= \left(\cos\frac{\pi}{2^{10}} \cdot \cos\frac{\pi}{2^9} \cdot \cos\frac{\pi}{2^8} \cdots \cos\frac{\pi}{2^2}\right)\sin\left(\frac{\pi}{2^{10}}\right)$

$= \frac{\sin\left(2^9 \cdot \frac{\pi}{2^{10}}\right)}{2^9 \sin\left(\frac{\pi}{2^{10}}\right)} \cdot \sin\left(\frac{\pi}{2^{10}}\right)$

$= \frac{\sin\left(\frac{\pi}{2}\right)}{2^9} = \frac{1}{512}$


---

## Q7 · Binomial Theorem · OK · PDF page 31

If $\sum_{r=0}^{25} \left\{{}^{50}C_r \cdot {}^{50-r}C_{25-r}\right\} = K\left({}^{50}C_{25}\right)$, then K is equal to -

- **(A)** $2^{24}$
- **(B)** $2^{25} - 1$
- **(C)** $2^{25}$ ✅
- **(D)** $(25)^2$

**Answer:** C

**Solution:**

$\sum_{r=0}^{25} {}^{50}C_r \cdot {}^{50-r}C_{25-r}$

$= \sum_{r=0}^{25} \frac{50!}{r!(50 - r)!} \times \frac{(50 - r)!}{25!(25 - r)!}$

$= {}^{50}C_{25} \sum_{r=0}^{25} {}^{25}C_r = 2^{25} \cdot {}^{50}C_{25}$

$\therefore K = 2^{25}$


---

## Q8 · Determinants · OK · PDF page 31

Let $a_1, a_2, a_3, \ldots, a_{10}$ be in G.P. with $a_i \gt 0$ for $i = 1, 2, \ldots, 10$ and S be the set of pairs $(r, k)$, $r, k \in N$ (the set of natural numbers) for which

$\begin{vmatrix} \log_e a_1^r a_2^k & \log_e a_2^r a_3^k & \log_e a_3^r a_4^k \\ \log_e a_4^r a_5^k & \log_e a_5^r a_6^k & \log_e a_6^r a_7^k \\ \log_e a_7^r a_8^k & \log_e a_8^r a_9^k & \log_e a_9^r a_{10}^k \end{vmatrix} = 0$. Then the number of elements in S, is -

- **(A)** 10
- **(B)** 4
- **(C)** 2
- **(D)** infinitely many ✅

**Answer:** D

> ⚠️ The printed solution stops here without a closing statement. Rows 2 and 3 are identical, so the determinant is 0 for every pair (r, k), which gives infinitely many elements (option 4). The first-row entry ln(a^(r+k) R^(r+k)) in the printed reduced determinant should be ln(a^(r+k) R^(r+2k)); it does not affect the answer.

**Solution:**

Let the G.P. have first term $a$ and common ratio $R$.

$a_1^r a_2^k = a^r(aR)^k = a^{r+k} R^k$

$a_2^r a_3^k = (aR)^r (aR^2)^k = a^{r+k} R^{r+2k}$

$a_3^r a_4^k = (aR^2)^r (aR^3)^k = a^{r+k} R^{2r+3k}$

$\Rightarrow \begin{vmatrix} \ln(a^{r+k} R^k) & \ln(a^{r+k} R^{r+2k}) & \ln(a^{r+k} R^{2r+3k}) \\ \ln(a^{r+k} R^{3r+4k}) & \ln(a^{r+k} R^{4r+5k}) & \ln(a^{r+k} R^{5r+6k}) \\ \ln(a^{r+k} R^{6r+7k}) & \ln(a^{r+k} R^{7r+8k}) & \ln(a^{r+k} R^{8r+9k}) \end{vmatrix} = 0$

$R_2 \to R_2 - R_1,\ R_3 \to R_3 - R_2$

$\Rightarrow \begin{vmatrix} \ln(a^{r+k} R^k) & \ln(a^{r+k} R^{r+2k}) & \ln(a^{r+k} R^{2r+3k}) \\ \ln\left(\frac{R^{3r+4k}}{R^k}\right) & \ln\left(\frac{R^{4r+5k}}{R^{r+2k}}\right) & \ln\left(\frac{R^{5r+6k}}{R^{2r+3k}}\right) \\ \ln\left(\frac{R^{6r+7k}}{R^{3r+4k}}\right) & \ln\left(\frac{R^{7r+8k}}{R^{4r+5k}}\right) & \ln\left(\frac{R^{8r+9k}}{R^{5r+6k}}\right) \end{vmatrix} = 0$

$\Rightarrow \begin{vmatrix} \ln(a^{r+k} R^k) & \ln(a^{r+k} R^{r+k}) & \ln(a^{r+k} R^{2r+3k}) \\ \ln(R^{3r+3k}) & \ln(R^{3r+3k}) & \ln(R^{3r+3k}) \\ \ln(R^{3r+3k}) & \ln(R^{3r+3k}) & \ln(R^{3r+3k}) \end{vmatrix} = 0$


---

## Q9 · Straight Lines · OK · PDF page 32

Two vertices of a triangle are $(0, 2)$ and $(4, 3)$. If its orthocenter is at the origin, then its third vertex lies in which quadrant -

- **(A)** third
- **(B)** fourth
- **(C)** second ✅
- **(D)** first

**Answer:** C

> ⚠️ The printed figure labels (1/4 and -4/3 beside the sides, and the slope 3/4) are not all consistent with the working; the working uses BC perpendicular to AD and OB perpendicular to AC, and gives the printed answer.

**Solution:**

Let the triangle be ABC with $C(0, 2)$, $A(4, 3)$, $B(h, k)$ and orthocenter $D(0, 0)$. The slopes marked in the figure are $\frac{3}{4}$ for AD, $\frac{1}{4}$ for the line from D to the side AB near C and $-\frac{4}{3}$ for BC.

(BC and AD are perpendicular)

$\Rightarrow \frac{(k - 2)}{h} = -\frac{4}{3} \Rightarrow 3k - 6 = -4h \Rightarrow -12h - 6 = -4h \Rightarrow -6 = 8h \Rightarrow h = -\frac{3}{4}$

$\frac{k}{h} = -4 \Rightarrow k = -4h$

$k = -4\left(\frac{-3}{4}\right) \Rightarrow k = 3$

$B\left(\frac{-3}{4}, 3\right)$; $\text{II}^{\text{nd}}$ Quadrant


---

## Q10 · Probability · OK · PDF page 33

If the probability of hitting a target by a shooter, in any shot, is $\frac{1}{3}$, then the minimum number of independent shots at the target required by him so that the probability of hitting the target atleast once is greater than $\frac{5}{6}$, is-

- **(A)** 4
- **(B)** 6
- **(C)** 5 ✅
- **(D)** 3

**Answer:** C

**Solution:**

$1 - \left(\frac{2}{3}\right)^n \gt \frac{5}{6}$

$\Rightarrow \frac{1}{6} \gt \left(\frac{2}{3}\right)^n$

$\Rightarrow 3^n \gt 2^n \times 6$

$\Rightarrow 3^{n-1} \gt 2^{n+1}$

$\Rightarrow n = 5$ (minimum)


---

## Q11 · Application of Derivatives · OK · PDF page 33

The tangent to the curve, $y = xe^{x^2}$ passing through the point $(1, e)$ also passes through the point

- **(A)** $\left(\frac{4}{3}, 2e\right)$ ✅
- **(B)** $(3, 6e)$
- **(C)** $(2, 3e)$
- **(D)** $\left(\frac{5}{3}, 2e\right)$

**Answer:** A

**Solution:**

$\frac{dy}{dx} = e^{x^2} + xe^{x^2} \cdot 2x$

At $x = 1$, slope of tangent $m = 3e$

Equation of tangent :

$y - e = 3e(x - 1)$

$\Rightarrow y = 3ex - 2e$

$\left(\frac{4}{3}, 2e\right)$ lies on it


---

## Q12 · Integrals · OK · PDF page 33

The value of $\displaystyle\int_{-\pi/2}^{\pi/2} \frac{dx}{[x] + [\sin x] + 4}$, where $[t]$ denotes the greatest integer less than or equal to t, is -

- **(A)** $\frac{1}{12}(7\pi - 5)$
- **(B)** $\frac{1}{12}(7\pi + 5)$
- **(C)** $\frac{3}{10}(4\pi - 3)$
- **(D)** $\frac{3}{20}(4\pi - 3)$ ✅

**Answer:** D

**Solution:**

$\displaystyle\int_{-\pi/2}^{-1} \frac{dx}{2 - 1} + \int_{-1}^{0} \frac{dx}{3 - 1} + \int_0^1 \frac{dx}{4} + \int_1^{\pi/2} \frac{dx}{5 + 0}$

$= (x)_{-\pi/2}^{-1} + \frac{1}{2}(x)_{-1}^{0} + \frac{1}{4}(x)_0^1 + \frac{1}{5}(x)_1^{\pi/2} = \left(-1 + \frac{\pi}{2}\right) + \frac{1}{2}(1) + \frac{1}{4} + \frac{1}{5}\left(\frac{\pi}{2} - 1\right)$

$= -1 + \frac{\pi}{2} + \frac{1}{2} + \frac{1}{4} + \frac{\pi}{10} - \frac{1}{5} = -\frac{1}{2} + \frac{1}{4} - \frac{1}{5} + \frac{\pi}{2} + \frac{\pi}{10}$

$= \frac{-10 + 5 - 4}{20} + \frac{5\pi + \pi}{10} = -\frac{9}{20} + \frac{6\pi}{10} = -\frac{9}{20} + \frac{3\pi}{5} = \frac{3}{20}(4\pi - 3)$


---

## Q13 · Conic Sections · OK · PDF page 34

Let $S = \left\{(x, y) \in R^2 : \frac{y^2}{1 + r} - \frac{x^2}{1 - r} = 1\right\}$; $r \neq \pm 1$. Then S represents

- **(A)** an ellipse whose eccentricity is $\frac{1}{\sqrt{r + 1}}$, where $r \gt 1$
- **(B)** a hyperbola whose eccentricity is $\frac{2}{\sqrt{r + 1}}$, when $0 \lt r \lt 1$
- **(C)** a hyperbola whose eccentricity is $\frac{2}{\sqrt{1 - r}}$, when $0 \lt r \lt 1$
- **(D)** an ellipse whose eccentricity is $\sqrt{\frac{2}{r + 1}}$, when $r \gt 1$ ✅

**Answer:** D

**Solution:**

$\frac{y^2}{1 + r} - \frac{x^2}{1 - r} = 1$

If $r \in (0, 1)$ then this curve is a hyperbola whose

$e = \sqrt{1 + \frac{b^2}{a^2}} = \sqrt{1 + \frac{1 - r}{1 + r}} = \sqrt{\frac{2}{1 + r}}$

If $r \gt 1$ then this curve is an ellipse whose

$e = \sqrt{1 - \frac{b^2}{a^2}} = \sqrt{1 - \left(\frac{r - 1}{r + 1}\right)} = \sqrt{\frac{2}{r + 1}}$


---

## Q14 · Integrals · OK · PDF page 34

If $\displaystyle\int_0^x f(t)\,dt = x^2 + \int_x^1 t^2 f(t)\,dt$ then $f'\left(\frac{1}{2}\right)$ is -

- **(A)** $\frac{18}{25}$
- **(B)** $\frac{6}{25}$
- **(C)** $\frac{24}{25}$ ✅
- **(D)** $\frac{4}{5}$

**Answer:** C

> ⚠️ The printed working differentiates f(x) = 2x/(1 + x^2) directly; the numerator should be 2(1 + x^2) - 2x(2x) = 2(1 - x^2), which the printed final form shows.

**Solution:**

$f(x) = 2x - x^2 f(x)$

$f(x) = \frac{2x}{1 + x^2}$, $f\left(\frac{1}{2}\right) = \frac{1}{1 + (1/4)} = \frac{4}{5}$

$f'(x) = \frac{(1 + x^2)^2 - 2x(2x)}{(1 + x^2)^2} = 2\left[\frac{1 - x^2}{(1 + x^2)^2}\right]$

$f'\left(\frac{1}{2}\right) = \frac{2\left(1 - \frac{1}{4}\right)}{\left(1 + \frac{1}{4}\right)^2} = \frac{2(3/4)}{25/16} = \frac{24}{25}$


---

## Q15 · Determinants · OK · PDF page 35

Let $A = \begin{bmatrix} 2 & b & 1 \\ b & b^2 + 1 & b \\ 1 & b & 2 \end{bmatrix}$ where $b \gt 0$. Then the minimum value of $\frac{\det(A)}{b}$ is -

- **(A)** $\sqrt{3}$
- **(B)** $-2\sqrt{3}$
- **(C)** $-\sqrt{3}$
- **(D)** $2\sqrt{3}$ ✅

**Answer:** D

**Solution:**

$\det(A) = 2(2b^2 + 2 - b^2) - b(2b - b) + 1(b^2 - b^2 - 1)$

$= 2(b^2 + 2) - b^2 - 1$

$= b^2 + 3$

$\frac{\det(A)}{b} = \frac{b^2 + 3}{b} = b + \frac{3}{b}$

Minimum value $= 2\sqrt{3}$


---

## Q16 · Trigonometric Functions · OK · PDF page 35

With the usual notation, in $\triangle ABC$, if $\angle A + \angle B = 120^\circ$, $a = \sqrt{3} + 1$ and $b = \sqrt{3} - 1$, then the ratio $\angle A : \angle B$, is -

- **(A)** $9 : 7$
- **(B)** $7 : 1$ ✅
- **(C)** $5 : 3$
- **(D)** $3 : 1$

**Answer:** B

> ⚠️ The printed solution figure labels the vertices inconsistently (A = 120 degrees, C = 60 degrees, B = theta); the working itself takes B = theta and A = 120 degrees - theta, which is what is written here.

**Solution:**

$\frac{a}{b} = \frac{\sin A}{\sin B}$

Let $\angle B = \theta$, so $\angle A = 120^\circ - \theta$ and $\angle C = 60^\circ$.

$\Rightarrow \frac{\sqrt{3} + 1}{\sqrt{3} - 1} = \frac{\sin(120^\circ - \theta)}{\sin\theta}$

$\Rightarrow \frac{\sqrt{3} + 1}{\sqrt{3} - 1} = \frac{\frac{\sqrt{3}}{2}\cos\theta + \frac{1}{2}\sin\theta}{\sin\theta}$

$\Rightarrow \frac{\sqrt{3} + 1}{\sqrt{3} - 1} - \frac{1}{2} = \frac{\sqrt{3}}{2}\cot\theta$

$\Rightarrow \frac{3 + 2\sqrt{3}}{2} = \frac{\sqrt{3}}{2}\cot\theta$

$\Rightarrow \cot\theta = \sqrt{3} + 2$

$\Rightarrow \tan\theta = \frac{1}{2 + \sqrt{3}} \times \frac{2 - \sqrt{3}}{2 - \sqrt{3}} = 2 - \sqrt{3}$

$\theta = 15^\circ$

$\therefore \angle A = 120^\circ - 15^\circ = 105^\circ$

$\therefore \frac{\angle A}{\angle B} = \frac{105}{15} = \frac{7}{1} = 7 : 1$


---

## Q17 · Complex Numbers and Quadratic Equations · OK · PDF page 36

The value of $\lambda$ such that sum of the squares of the roots of the quadratic equation, $x^2 + (3 - \lambda)x + 2 = \lambda$ has the least value is -

- **(A)** 1
- **(B)** 2 ✅
- **(C)** $\frac{15}{8}$
- **(D)** $\frac{4}{9}$

**Answer:** B

**Solution:**

Sum of roots $\alpha + \beta = -(3 - \lambda)$

Product of roots $\alpha\beta = 2 - \lambda$

$\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta$

$= (3 - \lambda)^2 - 2(2 - \lambda)$

$= 9 + \lambda^2 - 6\lambda - 4 + 2\lambda$

$= \lambda^2 - 4\lambda + 5$

$\alpha^2 + \beta^2$ is least then $\lambda = -\frac{b}{2a}$

$\lambda = -\frac{-(4)}{2} = 2$


---

## Q18 · Three Dimensional Geometry · OK · PDF page 36

On which of the following lines lies the point of intersection of the line, $\frac{x - 4}{2} = \frac{y - 5}{2} = \frac{z - 3}{1}$ and the plane, $x + y + z = 2$ ?

- **(A)** $\frac{x - 4}{1} = \frac{y - 5}{1} = \frac{z - 5}{-1}$
- **(B)** $\frac{x - 2}{2} = \frac{y - 3}{2} = \frac{z + 3}{3}$
- **(C)** $\frac{x - 1}{1} = \frac{y - 3}{2} = \frac{z + 4}{-5}$ ✅
- **(D)** $\frac{x + 3}{3} = \frac{4 - y}{3} = \frac{z + 1}{-2}$

**Answer:** C

**Solution:**

$\frac{x - 4}{2} = \frac{y - 5}{2} = \frac{z - 3}{1} = \lambda$ (any point)

$P(2\lambda + 4, 2\lambda + 5, \lambda + 3)$ lies on plane $x + y + z = 2$

$\therefore 2\lambda + 4 + 2\lambda + 5 + \lambda + 3 = 2$

$\lambda = -2 \Rightarrow P(0, 1, 1)$

Hence option (3) is correct


---

## Q19 · Binomial Theorem · OK · PDF page 36

The positive value of $\lambda$ for which the co-efficient of $x^2$ in the expression $x^2\left(\sqrt{x} + \frac{\lambda}{x^2}\right)^{10}$ is 720, is -

- **(A)** 4 ✅
- **(B)** $2\sqrt{2}$
- **(C)** 3
- **(D)** $\sqrt{5}$

**Answer:** A

**Solution:**

$T_{r+1} = {}^{10}C_r(\sqrt{x})^{10-r}\left(\frac{\lambda}{x^2}\right)^r = {}^{10}C_r \lambda^r x^{5 - \frac{r}{2} - 2r}$

$\Rightarrow 5 - \frac{r}{2} - 2r = 0 \Rightarrow r = 2$

coefficient of $x^2 \Rightarrow {}^{10}C_2 \lambda^2 = 720 \Rightarrow \lambda^2 = 16 \Rightarrow \lambda = \pm 4 \Rightarrow \lambda = 4$


---

## Q20 · Complex Numbers and Quadratic Equations · OK · PDF page 37

Let $z = \left(\frac{\sqrt{3}}{2} + \frac{i}{2}\right)^5 + \left(\frac{\sqrt{3}}{2} - \frac{i}{2}\right)^5$. If $R(z)$ and $I(z)$ respectively denote the real and imaginary parts of z, then -

- **(A)** $R(z) = -3$
- **(B)** $R(z) \lt 0$ and $I(z) \gt 0$
- **(C)** $I(z) = 0$ ✅
- **(D)** $R(z) \gt 0$ and $I(z) \gt 0$

**Answer:** C

**Solution:**

$z = \left(\frac{\sqrt{3}}{2} + \frac{i}{2}\right)^5 + \left(\frac{\sqrt{3}}{2} - \frac{i}{2}\right)^5$

$z = \left(e^{i\frac{\pi}{6}}\right)^5 + \left(e^{-i\frac{\pi}{6}}\right)^5$

$z = e^{i\frac{5\pi}{6}} + e^{-i\frac{5\pi}{6}}$

$z = 2\cos\frac{5\pi}{6}$

$z = 2\left(-\frac{\sqrt{3}}{2}\right) = -\sqrt{3}$

It means $\text{Im}(z) = 0$


---

## Q21 · Determinants · OK · PDF page 37

The number of values of $\theta \in (0, \pi)$ for which the system of linear equations

$x + 3y + 7z = 0$

$-x + 4y + 7z = 0$

$(\sin 3\theta)x + (\cos 2\theta)y + 2z = 0$

has a non-trivial solution, is -

- **(A)** two ✅
- **(B)** one
- **(C)** four
- **(D)** three

**Answer:** A

**Solution:**

For non trivial solution $\Delta = 0$

$\Rightarrow \begin{vmatrix} 1 & 3 & 7 \\ -1 & 4 & 7 \\ \sin 3\theta & \cos 2\theta & 2 \end{vmatrix} = 0$

$\Rightarrow 4\sin^3\theta + 4\sin^2\theta - 3\sin\theta = 0$

$\Rightarrow \sin\theta = 0$ or $\sin\theta = \frac{1}{2}$ or $\sin\theta = -\frac{3}{2}$

For $\theta \in (0, \pi)$

$\theta = \frac{\pi}{6}$ and $\theta = \frac{5\pi}{6}$ are satisfy the equation

Number of values of $\theta = 2$


---

## Q22 · Differential Equations · OK · PDF page 38

The curve amongst the family of curves represented by the differential equation, $(x^2 - y^2)dx + 2xy\,dy = 0$ which passes through $(1, 1)$ is

- **(A)** a circle with centre on the y-axis
- **(B)** an ellipse with major axis along the y-axis
- **(C)** a circle with centre on the x-axis ✅
- **(D)** a hyperbola with transverse axis along the x-axis

**Answer:** C

> ⚠️ The printed working writes the right-hand integral as dy/x; it should be dx/x. This does not change the answer.

**Solution:**

$(x^2 - y^2)dx + 2xy\,dy = 0$

$\frac{dy}{dx} = \frac{-(x^2 - y^2)}{2xy}$

Put $y = vx$

$\frac{dy}{dx} = v + x\frac{dv}{dx}$

$\Rightarrow v + x\frac{dv}{dx} = \frac{-(x^2 - v^2x^2)}{2x(vx)}$

$\Rightarrow v + x\frac{dv}{dx} = \frac{-1 + v^2}{2v}$

$\Rightarrow x\frac{dv}{dx} = \frac{-1 + v^2}{2v} - v$

$\Rightarrow x\frac{dv}{dx} = \frac{-1 - v^2}{2v}$

$\Rightarrow \int \frac{2v\,dv}{1 + v^2} = -\int \frac{dx}{x}$

$\Rightarrow \log(1 + v^2) = -\log x + \log C$

$\Rightarrow 1 + \frac{y^2}{x^2} = \frac{C}{x}$

$\Rightarrow x^2 + y^2 = Cx$

it passes through $(1, 1)$

$\therefore C = 2$

$\therefore$ Curve $x^2 + y^2 - 2x = 0$


---

## Q23 · Continuity and Differentiability · NEEDS_REVIEW · PDF page 38

Let $f : (-1, 1) \to R$ be a function defined by $f(x) = \max\left\{|x|, -\sqrt{1 - x^2}\right\}$. If K be the set of all points at which f is not differentiable, then K has exactly -

- **(A)** one element
- **(B)** three elements ✅
- **(C)** five elements
- **(D)** two elements

**Answer:** B

> ⚠️ The question as printed takes the maximum of |x| and -sqrt(1 - x^2). Since |x| is never below -sqrt(1 - x^2), that maximum is |x|, which is not differentiable only at 0 (one element). The solution instead graphs y = -|x| with y = -sqrt(1 - x^2) and finds three points (0 and the two points where the line meets the arc), giving the printed answer [2]. The question text and its solution disagree.

**Solution:**

$x \in (-1, 1)$

<img src="images/jeemain-2019-01-10-s2-mat-q23/1.png" alt="graph of the curves y equals minus the square root of 1 minus x squared (a lower semicircular arc through (-1, 0), (0, -1) and (1, 0)) and y equals minus the modulus of x (two lines meeting at the origin), with the upper envelope of the two hatched along the lines from the origin and along the arc near x equals minus 1 and x equals 1">

three points


---

## Q24 · Sets · OK · PDF page 39

Consider the following three statements :

P : 5 is a prime number

Q : 7 is a factor of 192

R : L.C.M. of 5 and 7 is 35

Then the truth value of which one of the following statements is true ?

- **(A)** $(P \wedge Q) \vee (\sim R)$
- **(B)** $P \vee (\sim Q \wedge R)$ ✅
- **(C)** $(\sim P) \wedge (\sim Q \wedge R)$
- **(D)** $(\sim P) \vee (Q \wedge R)$

**Answer:** B

**Solution:**

P is true

Q is false

R is true

by option

$P \vee (\sim Q \wedge R)$

$= T \vee (T \wedge T)$

$= T$


---

## Q25 · Differential Equations · OK · PDF page 39

Let f be a differentiable function such that $f'(x) = 7 - \frac{3}{4}\frac{f(x)}{x}$, $(x \gt 0)$ and $f(1) \neq 4$. Then $\displaystyle\lim_{x \to 0^+} x f\left(\frac{1}{x}\right)$

- **(A)** does not exist
- **(B)** exists and equals $\frac{4}{7}$
- **(C)** exists and equals 4 ✅
- **(D)** exists and equals 0

**Answer:** C

> ⚠️ The line 'Given f(1) not equal to 4, lim x + (1/x) = 7' in the printed working is garbled and unnecessary for the solution; it is kept as printed. The answer is unaffected.

**Solution:**

$f'(x) = 7 - \frac{3}{4}\frac{f(x)}{x}\ (x \gt 0)$

Given $f(1) \neq 4$, $\displaystyle\lim_{x \to 0+} x + \left(\frac{1}{x}\right) = 7$

$\Rightarrow \frac{dy}{dx} + \frac{3}{4}\frac{y}{x} = 7$ (linear diff. equation)

I.F. $= e^{\int \frac{3}{4x}dx} = e^{\frac{3}{4}\log|x|} = x^{3/4}$

$yx^{3/4} = \int 7 \cdot x^{3/4}dx$

$\Rightarrow yx^{3/4} = 7\frac{x^{7/4}}{(7/4)} + C$

$\Rightarrow f(x) = y = 4x + Cx^{-3/4}$

$\Rightarrow f\left(\frac{1}{x}\right) = \frac{4}{x} + Cx^{3/4}$

$\displaystyle\lim_{x \to 0^+} x f\left(\frac{1}{x}\right) = \lim_{x \to 0^+} (4 + C \cdot x^{7/4}) = 4$


---

## Q26 · Vector Algebra · OK · PDF page 40

If $\vec{\alpha} = (\lambda - 2)\vec{a} + \vec{b}$ and $\vec{\beta} = (4\lambda - 2)\vec{a} + 3\vec{b}$ be two given vectors where vectors $\vec{a}$ and $\vec{b}$ are non-collinear. The value of $\lambda$ for which vectors $\vec{\alpha}$ and $\vec{\beta}$ are collinear, is -

- **(A)** 4
- **(B)** 3
- **(C)** $-3$
- **(D)** $-4$ ✅

**Answer:** D

**Solution:**

$\vec{\alpha} = \mu\vec{\beta}$

$(\lambda - 2)\vec{a} + \vec{b} = \mu[(4\lambda - 2)\vec{a} + 3\vec{b}]$

$\lambda - 2 = \mu(4\lambda - 2)$

$\Rightarrow 1 = 3\mu$

$\Rightarrow \mu = \frac{1}{3}$

$\Rightarrow \lambda - 2 = \frac{1}{3}(4\lambda - 2)$

$\Rightarrow 3\lambda - 6 = 4\lambda - 2$

$\Rightarrow -\lambda = 4$


---

## Q27 · Three Dimensional Geometry · OK · PDF page 40

The plane which bisects the line segment joining the points $(-3, -3, 4)$ and $(3, 7, 6)$ at right angles, passes through which one of the following points ?

- **(A)** $(2, 1, 3)$
- **(B)** $(4, -1, 2)$
- **(C)** $(4, 1, -2)$ ✅
- **(D)** $(-2, 3, 5)$

**Answer:** C

**Solution:**

Mid point of AB $(0, 2, 5)$, where $A(-3, -3, 4)$ and $B(3, 7, 6)$.

Equation of plane: the plane passes through $P(0, 2, 5)$ with normal $\vec{n} = 3\hat{i} + 5\hat{j} + \hat{k}$ (along AB)

$3(x - 0) + 5(y - 2) + 1(z - 5) = 0$

$\Rightarrow 3x + 5y + z = 15$

Hence option (3) satisfy the equation of plane


---

## Q28 · Conic Sections · OK · PDF page 40

If the area of an equilateral triangle inscribed in the circle $x^2 + y^2 + 10x + 12y + c = 0$ is $27\sqrt{3}$ sq units then c is equal to

- **(A)** 20
- **(B)** 25 ✅
- **(C)** $-25$
- **(D)** 13

**Answer:** B

**Solution:**

$C(-5, -6)$

$r = \sqrt{25 + 36 - c}$

<img src="images/jeemain-2019-01-10-s2-mat-q28/1.png" alt="circle with centre (-5, -6) and an inscribed equilateral triangle; a right triangle is drawn from the left vertex of the triangle to the centre, with radius r as hypotenuse, angle 30 degrees at the vertex and the horizontal half-side x along the base">

$\cos 30^\circ = \frac{x}{r}$

$\frac{\sqrt{3}}{2} = \frac{x}{r}$

$\Rightarrow x = \frac{\sqrt{3}\,r}{2}$

side of triangle $= \sqrt{3}\,r$

Area $= \frac{\sqrt{3}}{4}(\sqrt{3}\,r)^2$

$\frac{3\sqrt{3}}{4}r^2 = 27\sqrt{3}$

$\Rightarrow r^2 = 36$

$\Rightarrow 25 + 36 - c = 36$

$\Rightarrow c = 25$


---

## Q29 · Integrals · OK · PDF page 41

If $\displaystyle\int x^5 \cdot e^{-4x^3}dx = \frac{1}{48}e^{-4x^3}f(x) + C$, where C is a constant of integration, then $f(x)$ is equal to -

- **(A)** $-2x^3 - 1$
- **(B)** $-2x^3 + 1$
- **(C)** $4x^3 + 1$
- **(D)** $-4x^3 - 1$ ✅

**Answer:** D

> ⚠️ The printed working has sign slips in the integration by parts step, so the intermediate lines do not follow exactly, but the final result and the printed answer are correct.

**Solution:**

$\int x^5 \cdot e^{-4x^3}dx = \int x^3 \cdot x^2 e^{-4x^3}dx$

Let $4x^3 = t$

$12x^2\,dx = dt$

$= \int \frac{t}{4} \cdot \frac{1}{12}e^{-t}\,dt = \frac{1}{48}\int \underset{\text{I}}{t} \cdot \underset{\text{II}}{e^{-t}}\,dt$

$= \frac{1}{48}\left[\int -t \cdot e^{-t} + \int e^{-t}dt\right]$ (integration by part) $= \frac{1}{48}(-te^{-t} - e^{-t})$

$= -\frac{1}{48}e^{-t}(t + 1) = -\frac{1}{48}e^{-4x^3}(4x^3 + 1)$

$\because f(x) = -(4x^3 + 1) = -4x^3 - 1$


---

## Q30 · Application of Derivatives · OK · PDF page 42

A helicopter is flying along the curve given by $y - x^{3/2} = 7$, $(x \geq 0)$. A soldier positioned at the point $\left(\frac{1}{2}, 7\right)$ wants to shoot down the helicopter when it is nearest to him. Then this nearest distance is -

- **(A)** $\frac{1}{6}\sqrt{\frac{7}{3}}$ ✅
- **(B)** $\frac{\sqrt{5}}{6}$
- **(C)** $\frac{1}{2}$
- **(D)** $\frac{1}{3}\sqrt{\frac{7}{3}}$

**Answer:** A

**Solution:**

$y - x^{3/2} = 7\ (x \geq 0)$

$\frac{dy}{dx} = \frac{3}{2}x^{1/2}$

$\left(\frac{3}{2}\sqrt{x}\right)\left(\frac{7 - y}{\frac{1}{2} - x}\right) = -1$

<img src="images/jeemain-2019-01-10-s2-mat-q30/1.png" alt="a curve rising to the right with a tangent line drawn at the point B(x, y) and the normal to the curve at B drawn at right angles to the tangent">

$\frac{3}{2}x^2 = \frac{1}{2} - x$

$(x + 1)(3x - 1) = 0$

$x = -1$ (rejected)

$x = \frac{1}{3}$

$y = 7 + x^{3/2} = 7 + \left(\frac{1}{3}\right)^{3/2}$

$\ell_{AB} = \sqrt{\left(\frac{1}{2} - \frac{1}{3}\right)^2 + \left(\frac{1}{3}\right)^3}$

$= \sqrt{\frac{7}{108}} = \frac{1}{6}\sqrt{\frac{7}{3}}$
