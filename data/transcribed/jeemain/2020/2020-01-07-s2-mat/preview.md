# 7 Jan 2020 Shift 2 · Maths

25 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-01-07-s2/careerpoint_que_1733310658.pdf`


---

## Q1 · Permutations and Combinations · OK · PDF page 21

The number of ordered pairs (r, k) for which $6\cdot{}^{35}C_r = (k^2 - 3)\cdot{}^{36}C_{r+1}$, where k is an integer, is:

- **(A)** 6
- **(B)** 3
- **(C)** 2
- **(D)** 4 ✅

**Answer:** D

**Solution:**

$6\cdot{}^{35}C_r = (k^2 - 3)\,{}^{36}C_{r+1}$

$6\cdot{}^{35}C_r = (k^2 - 3)\cdot\frac{36}{r + 1}\,{}^{35}C_r$

$\Rightarrow k^2 - 3 = \frac{r + 1}{6}$

$k \in I \Rightarrow$ r can be

(1) $r = 5 \Rightarrow k = \pm 2$

(2) $r = 35 \Rightarrow k = \pm 3$

4 ordered pairs $(5, 2), (5, -2), (35, 3), (35, -3)$


---

## Q2 · Integrals · OK · PDF page 21

The value of $\alpha$ for which $4\alpha\displaystyle\int_{-1}^{2} e^{-\alpha|x|}\,dx = 5$, is:

- **(A)** $\log_e\sqrt{2}$
- **(B)** $\log_e\left(\frac{3}{2}\right)$
- **(C)** $\log_e\left(\frac{4}{3}\right)$
- **(D)** $\log_e 2$ ✅

**Answer:** D

**Solution:**

$4\alpha\displaystyle\int_{-1}^{2} e^{-\alpha|x|}\,dx = 5$

$4\alpha\left[\displaystyle\int_{-1}^{0} e^{\alpha x}\,dx + \int_0^2 e^{-\alpha x}\,dx\right] = 5$

$\Rightarrow 4\alpha\left(\frac{e^{\alpha x}}{\alpha}\right)_{-1}^{0} + 4\alpha\left(\frac{e^{-\alpha x}}{-\alpha}\right)_0^2 = 5$

$\Rightarrow 4\alpha\left(\frac{1 - e^{-\alpha}}{\alpha} - \frac{e^{-2\alpha} - 1}{-\alpha}\right) = 5$

Let $e^{-\alpha} = t$

$\therefore 4t^2 + 4t - 3 = 0$

$\Rightarrow t = \frac{1}{2}$

$e^{-\alpha} = \frac{1}{2}$

$\alpha = \ln 2$


---

## Q3 · Application of Derivatives · NEEDS_REVIEW · PDF page 22

Let $f(x)$ be a polynomial of degree 5 such that $x = \pm 1$ are its critical points. If $\displaystyle\lim_{x \to 0}\left(2 + \frac{f(x)}{x^3}\right) = 4$, then which one of the following is not true?

- **(A)** f is an odd function
- **(B)** $f(1) - 4f(-1) = 4$
- **(C)** $x = 1$ is a point of minima and $x = -1$ is a point of maxima of f
- **(D)** $x = 1$ is a point of maxima and $x = -1$ is a point of minimum of f ✅

**Answer:** D

> ⚠️ The printed answer is [4], but the printed working shows minima at x = -1 and maxima at x = 1, which makes option (4) true and option (3) the one that is not true. The answer key and the working disagree; check against the NTA key.

**Solution:**

$f'(x) = 0$ at $x = 1, -1$, also 0 is a repeated root.

$\therefore f'(x) = a(x + 1)(x - 1)x^2 = a(x^2 - 1)x^2$

$f'(x) = ax^4 - ax^2$

$f(x) = \frac{ax^5}{5} - \frac{ax^3}{3} + C$

$\because f(0) = 0 \Rightarrow C = 0$

$\lim_{x \to 0}\frac{f(x)}{x^3} = 2$

$\Rightarrow 0 - \frac{a}{3} = 2$

$\Rightarrow a = -6$

$\therefore f(x) = -\frac{6}{5}x^5 + 2x^3$

$\therefore f'(x) = -6(x^2 - 1)(x^2)$

<img src="images/jeemain-2020-01-07-s2-mat-q3/1.png" alt="number line with points -1, 0 and 1 and the sign of f'(x) on each part: negative for x less than -1, positive between -1 and 0, positive between 0 and 1, negative for x greater than 1, with a dashed wave drawn above">

Minima at $x = -1$

Maxima at $x = 1$


---

## Q4 · Vector Algebra · OK · PDF page 22

Let $\vec{a}, \vec{b}$ and $\vec{c}$ be three unit vectors such that $\vec{a} + \vec{b} + \vec{c} = \vec{0}$. If $\lambda = \vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a}$ and $\vec{d} = \vec{a} \times \vec{b} + \vec{b} \times \vec{c} + \vec{c} \times \vec{a}$, then the ordered pair, $(\lambda, \vec{d})$ is equal to:

- **(A)** $\left(-\frac{3}{2}, 3\vec{c} \times \vec{b}\right)$
- **(B)** $\left(-\frac{3}{2}, 3\vec{a} \times \vec{b}\right)$ ✅
- **(C)** $\left(\frac{3}{2}, 3\vec{b} \times \vec{c}\right)$
- **(D)** $\left(\frac{3}{2}, 3\vec{a} \times \vec{c}\right)$

**Answer:** B

**Solution:**

$|\vec{a} + \vec{b} + \vec{c}|^2 = 0$

$3 + 2(\vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a}) = 0$

$\vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{c} + \vec{c}\cdot\vec{a} = -\frac{3}{2}$

$\lambda = -\frac{3}{2}$

$\vec{d} = \vec{a} \times \vec{b} + \vec{b} \times \vec{c} + \vec{c} \times \vec{a}$

$= \vec{a} \times \vec{b} + \vec{b} \times (-\vec{a} - \vec{b}) + (-\vec{a} - \vec{b}) \times \vec{a}$

$\vec{d} = 3(\vec{a} \times \vec{b})$


---

## Q5 · Continuity and Differentiability · OK · PDF page 23

Let $y = y(x)$ be a function of x satisfying $y\sqrt{1 - x^2} = k - x\sqrt{1 - y^2}$ where k is a constant and $y\left(\frac{1}{2}\right) = -\frac{1}{4}$. Then $\frac{dy}{dx}$ at $x = \frac{1}{2}$, is equal to:

- **(A)** $\frac{2}{\sqrt{5}}$
- **(B)** $\frac{\sqrt{5}}{2}$
- **(C)** $-\frac{\sqrt{5}}{4}$
- **(D)** $-\frac{\sqrt{5}}{2}$ ✅

**Answer:** D

**Solution:**

$y\sqrt{1 - x^2} = k - x\sqrt{1 - y^2}$

On differentiating

$y\cdot\frac{-2x}{2\sqrt{1 - x^2}} + \sqrt{1 - x^2}\cdot y' = +\frac{x\cdot 2yy'}{2\sqrt{1 - y^2}} - \sqrt{1 - y^2}$

Put $x = \frac{1}{2}, y = -\frac{1}{4}$ and $x\cdot y = -\frac{1}{8}$

On solving we get

$y' = \frac{-\sqrt{5}}{2}$


---

## Q6 · Binomial Theorem · OK · PDF page 23

The coefficient of $x^7$ in the expression $(1 + x)^{10} + x(1 + x)^9 + x^2(1 + x)^8 + \ldots + x^{10}$ is:

- **(A)** 210
- **(B)** 120
- **(C)** 330 ✅
- **(D)** 420

**Answer:** C

**Solution:**

$(1 + x)^{10} + x(1 + x)^9 + x^2(1 + x)^8 + \ldots + x^{10}$

$= (1 + x)^{10}\,\dfrac{1 - \left(\frac{x}{1 + x}\right)^{11}}{1 - \frac{x}{1 + x}}$

$\Rightarrow (1 + x)^{11} - x^{11}$

Coefficient of $x^7$ is ${}^{11}C_7 = 330$


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 23

Let $\alpha$ and $\beta$ be the roots of the equation $x^2 - x - 1 = 0$. If $p_k = (\alpha)^k + (\beta)^k$, $k \ge 1$, then which one of the following statements is not true?

- **(A)** $p_5 = p_2 \cdot p_3$ ✅
- **(B)** $p_3 = p_5 - p_4$
- **(C)** $(p_1 + p_2 + p_3 + p_4 + p_5) = 26$
- **(D)** $p_5 = 11$

**Answer:** A

**Solution:**

$p_5 = \alpha^5 + \beta^5$

$\because \alpha^2 = \alpha + 1$

$= (\alpha + 1)^2\cdot\alpha + (\beta + 1)^2\cdot\beta$

$= (\alpha^2 + 2\alpha + 1)\alpha + (\beta^2 + 2\beta + 1)\beta$

$= (3\alpha + 2)\alpha + (3\beta + 2)\beta$

$= 3\alpha^2 + 2\alpha + 3\beta^2 + 2\beta$

$= 5\alpha + 5\beta + 6$  $[\because \alpha + \beta = 1]$

$= 5(1) + 6 = 11$

$p_2 = \alpha^2 + \beta^2 = \alpha + \beta + 2 = 3$

$p_3 = \alpha^3 + \beta^3 = (\alpha + 1)\alpha + (\beta + 1)\beta$

$= \alpha^2 + \beta^2 + \alpha + \beta$

$= \alpha + \beta + 3$

$= 1 + 3 = 4$

Hence $p_5 \ne p_2 \cdot p_3$


---

## Q8 · Sequences and Series · OK · PDF page 24

If the sum of the first 40 terms of the series, $3 + 4 + 8 + 9 + 13 + 14 + 18 + 19 + \ldots$ is $(102)m$, then m is equal to:

- **(A)** 20 ✅
- **(B)** 25
- **(C)** 10
- **(D)** 5

**Answer:** A

**Solution:**

$3 + 4 + 8 + 9 + 13 + 14 + \ldots$ up to 40 terms

$\Rightarrow 7 + 17 + 27 + \ldots$ 20 terms

$S = \frac{20}{2}[2 \times 7 + 19 \times 10]$

$= 102 \times 20 = 102\,m$

$\therefore m = 20$


---

## Q9 · Application of Integrals · OK · PDF page 24

The area (in sq. units) of the region $\{(x, y) \in R^2 \mid 4x^2 \le y \le 8x + 12\}$ is:

- **(A)** $\frac{128}{3}$ ✅
- **(B)** $\frac{127}{3}$
- **(C)** $\frac{124}{3}$
- **(D)** $\frac{125}{3}$

**Answer:** A

**Solution:**

For point of intersection

$4x^2 = 8x + 12$

$x = -1, 3$

<img src="images/jeemain-2020-01-07-s2-mat-q9/1.png" alt="upward parabola y = 4x squared and the line y = 8x + 12 crossing at x = -1 and x = 3, with the region between the line above and the parabola below shaded">

Area $= \displaystyle\int_{-1}^{3}[(8x + 12) - 4x^2]\,dx$

$= \left[\frac{8x^2}{2} + 12x - \frac{4x^3}{3}\right]_{-1}^{3}$

$= (36 + 36 - 36) - \left(4 - 12 + \frac{4}{3}\right)$

$= \frac{128}{3}$


---

## Q10 · Sequences and Series · OK · PDF page 24

Let $a_1, a_2, a_3, \ldots$ be a G.P. such that $a_1 \lt 0$, $a_1 + a_2 = 4$ and $a_3 + a_4 = 16$. If $\displaystyle\sum_{i=1}^{9} a_i = 4\lambda$, then $\lambda$ is equal to:

- **(A)** $\frac{511}{3}$
- **(B)** $-171$ ✅
- **(C)** $-513$
- **(D)** 171

**Answer:** B

**Solution:**

$a_1 + a_2 = 4 \Rightarrow a_1 + a_1 r = 4$  ......(i)

$a_3 + a_4 = 16 \Rightarrow a_1 r^2 + a_1 r^3 = 16$  ......(ii)

equation (i) $\div$ (ii)

$\Rightarrow \frac{1}{r^2} = \frac{1}{4}$

$\Rightarrow r = \pm 2$

$r = 2 \Rightarrow a_1 = \frac{4}{3}$

$r = -2 \Rightarrow a_1 = -4$

$\displaystyle\sum_{i=1}^{9} a_i = \frac{a(r^9 - 1)}{(r - 1)} = (-4)\frac{((-2)^9 - 1)}{(-2 - 1)}$

$= \frac{4}{3}(-513) = 4\lambda$

$\Rightarrow \lambda = -171$


---

## Q11 · Integrals · OK · PDF page 25

If $\theta_1$ and $\theta_2$ be respectively the smallest and the largest values of $\theta$ in $(0, 2\pi) - \{\pi\}$ which satisfy the equation, $2\cot^2\theta - \frac{5}{\sin\theta} + 4 = 0$, then $\displaystyle\int_{\theta_1}^{\theta_2}\cos^2 3\theta\,d\theta$ is equal to:

- **(A)** $\frac{\pi}{3}$ ✅
- **(B)** $\frac{\pi}{9}$
- **(C)** $\frac{\pi}{3} + \frac{1}{6}$
- **(D)** $\frac{2\pi}{3}$

**Answer:** A

**Solution:**

$2\cot^2\theta - \frac{5}{\sin\theta} + 4 = 0$

$2\frac{\cos^2\theta}{\sin^2\theta} - \frac{5}{\sin\theta} + 4 = 0$

$2\sin^2\theta - 5\sin\theta + 2 = 0$

$(2\sin\theta - 1)(\sin\theta - 2) = 0$

$\sin\theta = \frac{1}{2}$ only

$\therefore \theta = \frac{\pi}{6}, \frac{5\pi}{6}$, so $\theta_1 = \frac{\pi}{6}$ and $\theta_2 = \frac{5\pi}{6}$

$\displaystyle\int_{\pi/6}^{5\pi/6}\cos^2 3\theta\,d\theta = \int_{\pi/6}^{5\pi/6}\left(\frac{1 + \cos 6\theta}{2}\right)d\theta$

$= \frac{1}{2}\left(\theta + \frac{\sin 6\theta}{6}\right)_{\pi/6}^{5\pi/6}$

$= \frac{\pi}{3}$


---

## Q12 · Conic Sections · OK · PDF page 25

If $3x + 4y = 12\sqrt{2}$ is a tangent to the ellipse $\frac{x^2}{a^2} + \frac{y^2}{9} = 1$ for some $a \in R$, then the distance between the foci of the ellipse is:

- **(A)** 4
- **(B)** $2\sqrt{2}$
- **(C)** $2\sqrt{5}$
- **(D)** $2\sqrt{7}$ ✅

**Answer:** D

**Solution:**

$3x + 4y = 12\sqrt{2}$

$y = -\frac{3x}{4} + 3\sqrt{2}$

line is tangent to ellipse

$\therefore c^2 = a^2m^2 + b^2$

$(3\sqrt{2})^2 = a^2\left(-\frac{3}{4}\right)^2 + 9$

$18 = \frac{9a^2}{16} + 9$

$2 = \frac{a^2}{16} + 1$

$a^2 = 16$

$\therefore e^2 = 1 - \frac{b^2}{a^2}$

$e^2 = 1 - \frac{9}{16}$

$e = \frac{\sqrt{7}}{4}$

Distance between foci $= 2ae$

$= 2 \times 4 \times \frac{\sqrt{7}}{4}$

$= 2\sqrt{7}$


---

## Q13 · Determinants · OK · PDF page 26

Let $A = [a_{ij}]$ and $B = [b_{ij}]$ be two $3 \times 3$ real matrices such that $b_{ij} = (3)^{(i + j - 2)}a_{ji}$, where $i, j = 1, 2, 3$. If the determinant of B is 81, then the determinant of A is:

- **(A)** 3
- **(B)** $\frac{1}{9}$ ✅
- **(C)** $\frac{1}{81}$
- **(D)** $\frac{1}{3}$

**Answer:** B

> ⚠️ The printed working has the factor 3^3 . 3^3 . 3^2, which would give 1/81. Taking out the powers of 3 from the rows and columns gives 3^3 . 3^3 = 729, so |A| = 81/729 = 1/9, which agrees with the printed answer.

**Solution:**

$|B| = \begin{vmatrix} b_{11} & b_{12} & b_{13} \\ b_{21} & b_{22} & b_{23} \\ b_{31} & b_{32} & b_{33} \end{vmatrix} = \begin{vmatrix} 3^0 a_{11} & 3^1 a_{21} & 3^2 a_{31} \\ 3^1 a_{12} & 3^2 a_{22} & 3^3 a_{32} \\ 3^2 a_{13} & 3^3 a_{23} & 3^4 a_{33} \end{vmatrix}$

$81 = 3^3 \cdot 3^3 \cdot 3^2\,|A|$

$\Rightarrow |A| = \frac{1}{9}$


---

## Q14 · Straight Lines · OK · PDF page 26

The locus of the mid-points of the perpendiculars drawn from points on the line, $x = 2y$ to the line $x = y$ is:

- **(A)** $2x - 3y = 0$
- **(B)** $5x - 7y = 0$ ✅
- **(C)** $7x - 5y = 0$
- **(D)** $3x - 2y = 0$

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-01-07-s2-mat-q14/1.png" alt="the lines y = x and x/2 = y through the origin; A(2 alpha, alpha) on the line x/2 = y, B(beta, beta) on the line y = x, the perpendicular AB with a right angle at B, and its mid-point M(h, k)">

Slope $AB = \frac{k - \alpha}{h - 2\alpha} = -1$

$\Rightarrow \alpha = \frac{h + k}{3}$  ...... (1)

also $\frac{\beta + 2\alpha}{2} = h, \frac{\beta + \alpha}{2} = k$

$\alpha = 2h - 2k$  ...... (2)

from (1) and (2)

$\frac{h + k}{3} = 2h - 2k$

$\Rightarrow 5h = 7k$

$\Rightarrow 5x = 7y$


---

## Q15 · Conic Sections · OK · PDF page 27

Let the tangents drawn from the origin to the circle, $x^2 + y^2 - 8x - 4y + 16 = 0$ touch it at the points A and B. The $(AB)^2$ is equal to:

- **(A)** $\frac{56}{5}$
- **(B)** $\frac{64}{5}$ ✅
- **(C)** $\frac{32}{5}$
- **(D)** $\frac{52}{5}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-01-07-s2-mat-q15/1.png" alt="a circle with the origin O to its left; two tangents from O touch the circle at A (top) and B (bottom), and the chord AB is drawn dashed">

$OA = \sqrt{S_1}$

$\ell = \sqrt{16} = 4$

Radius $= R = \sqrt{16 + 4 - 16} = 2$

Length of $AB = \frac{2RL}{\sqrt{L^2 + R^2}} = \frac{2 \times 4 \times 2}{\sqrt{16 + 4}} = \frac{16}{\sqrt{20}}$

$AB^2 = \frac{16 \times 16}{20} = \frac{64}{5}$


---

## Q16 · Application of Derivatives · OK · PDF page 27

The value of c in the Lagrange's mean value theorem for the function $f(x) = x^3 - 4x^2 + 8x + 11$, when $x \in [0, 1]$ is:

- **(A)** $\frac{4 - \sqrt{5}}{3}$
- **(B)** $\frac{2}{3}$
- **(C)** $\frac{\sqrt{7} - 2}{3}$
- **(D)** $\frac{4 - \sqrt{7}}{3}$ ✅

**Answer:** D

**Solution:**

$f(x) = x^3 - 4x^2 + 8x + 11, \quad x \in [0, 1]$

Using LMVT

$f'(c) = \frac{f(1) - f(0)}{1 - 0}$

$3c^2 - 8c + 8 = \frac{16 - 11}{1 - 0}$

$3c^2 - 8c + 3 = 0$

$c = \frac{4 - \sqrt{7}}{3} \in (0, 1)$


---

## Q17 · Sets · OK · PDF page 28

Let A, B, C and D be four non-empty sets. The contrapositive statement of \"If $A \subseteq B$ and $B \subseteq D$, then $A \subseteq C$\" is:

- **(A)** If $A \nsubseteq C$, then $A \subseteq B$ and $B \subseteq D$
- **(B)** If $A \nsubseteq C$, then $A \nsubseteq B$ and $B \subseteq D$
- **(C)** If $A \nsubseteq C$, then $A \nsubseteq B$ or $B \nsubseteq D$ ✅
- **(D)** If $A \subseteq C$, then $B \subset A$ or $D \subset B$

**Answer:** C

**Solution:**

If $A \subseteq B$ and $B \subseteq D$ then $A \subseteq C$

Contrapositive is

If $A \nsubseteq C$, then $A \nsubseteq B$ or $B \nsubseteq D$


---

## Q18 · Complex Numbers and Quadratic Equations · OK · PDF page 28

If $\frac{3 + i\sin\theta}{4 - i\cos\theta}$, $\theta \in [0, 2\pi]$, is a real number, then an argument of $\sin\theta + i\cos\theta$ is:

- **(A)** $\pi - \tan^{-1}\left(\frac{3}{4}\right)$
- **(B)** $\pi - \tan^{-1}\left(\frac{4}{3}\right)$ ✅
- **(C)** $\tan^{-1}\left(\frac{4}{3}\right)$
- **(D)** $-\tan^{-1}\left(\frac{3}{4}\right)$

**Answer:** B

**Solution:**

Let $z = \frac{3 + i\sin\theta}{4 - i\cos\theta} \times \frac{(4 + i\cos\theta)}{(4 + i\cos\theta)}$

$= \frac{12 - \sin\theta\cos\theta + i(4\sin\theta + 3\cos\theta)}{16 + \cos^2\theta}$

z is real

$\therefore 4\sin\theta + 3\cos\theta = 0$

$\Rightarrow \tan\theta = \frac{-3}{4}$  $[\because \theta$ lies in $2^{\text{nd}}$ quadrant$]$

$\arg(\sin\theta + i\cos\theta) = \pi + \tan^{-1}\left(\frac{\cos\theta}{\sin\theta}\right)$

$= \pi - \tan^{-1}\left(\frac{4}{3}\right)$


---

## Q19 · Probability · OK · PDF page 28

In a workshop, there are five machines and the probability of any one of them to be out of service on a day is $\frac{1}{4}$. If the probability that at most two machines will be out of service on the same day is $\left(\frac{3}{4}\right)^3 k$, then k is equal to:

- **(A)** 4
- **(B)** $\frac{17}{4}$
- **(C)** $\frac{17}{8}$ ✅
- **(D)** $\frac{17}{2}$

**Answer:** C

**Solution:**

Prob. (at most two machines will be out of service) $= \left(\frac{3}{4}\right)^3\cdot k$

$\Rightarrow {}^5C_0\left(\frac{3}{4}\right)^5 + {}^5C_1\left(\frac{1}{4}\right)\left(\frac{3}{4}\right)^4 + {}^5C_2\left(\frac{1}{4}\right)^2\left(\frac{3}{4}\right)^3 = \left(\frac{3}{4}\right)^3\cdot k$

$\Rightarrow \frac{17}{8}\cdot\left(\frac{3}{4}\right)^3 = \left(\frac{3}{4}\right)^3\cdot k$

$\Rightarrow k = \frac{17}{8}$


---

## Q20 · Differential Equations · OK · PDF page 29

Let $y = y(x)$ be the solution curve of the differential equation, $(y^2 - x)\frac{dy}{dx} = 1$, satisfying $y(0) = 1$. This curve intersects the x-axis at a point whose abscissa is:

- **(A)** 2
- **(B)** $2 + e$
- **(C)** $2 - e$ ✅
- **(D)** $-e$

**Answer:** C

**Solution:**

$\frac{dx}{dy} = y^2 - x$

$\frac{dx}{dy} + x = y^2$

I.F. $= e^{\int 1\,dy} = e^y$

$\Rightarrow x\cdot e^y = \displaystyle\int y^2\cdot e^y\,dy$

$x\cdot e^y = y^2\cdot e^y - \displaystyle\int 2y\cdot e^y\,dy$

$xe^y = y^2e^y - 2ye^y + 2e^y + C$

$\because y(0) = 1$

$\Rightarrow C = -e$

$\therefore xe^y = y^2e^y - 2ye^y + 2e^y - e$

put $y = 0$

$\therefore x = 0 - 0 + 2 - e$

$\Rightarrow x = 2 - e$


---

## Q21 · Sets · OK · PDF page 29

Let $X = \{n \in N : 1 \le n \le 50\}$. If $A = \{n \in X : n$ is a multiple of 2$\}$ and $B = \{n \in X : n$ is a multiple of 7$\}$, then the number of elements in the smallest subset of X containing both A and B is \_\_\_\_\_\_\_\_.


**Answer:** 29 (± 0)

> ⚠️ The printed working calls the second set A where it should be B (typing slip, no effect on the answer).

**Solution:**

$A = \{2, 4, 6, 8, \ldots, 50\} \Rightarrow 25$ elements

$B = \{7, 14, 21, \ldots, 49\} \Rightarrow 7$ elements

$A \cap B = \{14, 28, 42\} = 3$ elements

Required number of elements $= 25 + 7 - 3 = 29$


---

## Q22 · Statistics · OK · PDF page 29

If the mean and variance of eight numbers 3, 7, 9, 12, 13, 20, x and y be 10 and 25 respectively, then $x \cdot y$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 54 (± 0)

**Solution:**

Mean $= 10 = \frac{3 + 7 + 9 + 12 + 13 + 20 + x + y}{8}$

$16 = x + y$  \_\_\_(1)

Variance $\sigma^2 = 25 = \frac{\sum x_i^2}{8} - (\text{mean})^2$

$25 = \frac{3^2 + 7^2 + 9^2 + 12^2 + 13^2 + 20^2 + x^2 + y^2}{8} - 100$

$125 \times 8 = 9 + 49 + 81 + 144 + 169 + 400 + x^2 + y^2$

$x^2 + y^2 = 148$  \_\_\_(2)

$(x + y)^2 = x^2 + y^2 + 2xy$

$256 = 148 + 2xy$

$x \cdot y = 54$


---

## Q23 · Continuity and Differentiability · OK · PDF page 30

If the function f defined on $\left(-\frac{1}{3}, \frac{1}{3}\right)$ by $f(x) = \begin{cases} \frac{1}{x}\log_e\left(\frac{1 + 3x}{1 - 2x}\right), & \text{when } x \ne 0 \\ k, & \text{when } x = 0 \end{cases}$ is continuous, then k is equal to \_\_\_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$\displaystyle\lim_{x \to 0} f(x) = \lim_{x \to 0}\left(\frac{1}{x}\ln(1 + 3x) - \frac{1}{x}\ln(1 - 2x)\right)$

$= \displaystyle\lim_{x \to 0}\left(\frac{3\ln(1 + 3x)}{3x} - \frac{2\ln(1 - 2x)}{-2x}\right)$

$= 3 + 2 = 5$

f is continuous $\therefore \lim_{x \to 0} f(x) = f(0)$

$\therefore f(0) = 5 = k$


---

## Q24 · Determinants · NEEDS_REVIEW · PDF page 30

If the system of linear equations,

$x + y + z = 6$

$x + 2y + 3z = 10$

$3x + 2y + \lambda z = \mu$

has more than two solutions, then $\mu - \lambda^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 13 (± 0)

> ⚠️ The printed answer key is empty (Ans. []). The value 13 is taken from the printed working (lambda = 1, mu = 14); confirm against the NTA key.

**Solution:**

$\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 3 & 2 & \lambda \end{vmatrix} = 0$

$\Rightarrow 1(2\lambda - 6) - 1(\lambda - 9) + 1(-4) = 0$

$\Rightarrow 2\lambda - 6 - \lambda + 9 - 4 = 0$

$\Rightarrow \lambda = 1$

$\Delta_x = \begin{vmatrix} 6 & 1 & 1 \\ 10 & 2 & 3 \\ \mu & 2 & \lambda \end{vmatrix} = 0$

$\Rightarrow 6(2\lambda - 6) - 1(10\lambda - 3\mu) + 1(20 - 2\mu) = 0$

$\Rightarrow 12\lambda - 36 - 10\lambda + 3\mu + 20 - 2\mu = 0$

$\Rightarrow 2\lambda + \mu = 16$

$\Rightarrow 2 + \mu = 16$

$\Rightarrow \mu = 14$

$\mu - \lambda^2 = 14 - 1 = 13$


---

## Q25 · Three Dimensional Geometry · OK · PDF page 30

If the foot of the perpendicular drawn from the point (1, 0, 3) on a line passing through $(\alpha, 7, 1)$ is $\left(\frac{5}{3}, \frac{7}{3}, \frac{17}{3}\right)$, then $\alpha$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$D \equiv \left(\frac{5}{3}, \frac{7}{3}, \frac{17}{3}\right)$

<img src="images/jeemain-2020-01-07-s2-mat-q25/1.png" alt="a horizontal line through A(alpha, 7, 1) and the foot D(5/3, 7/3, 17/3), with the perpendicular from P(1, 0, 3) meeting it at D at a right angle">

$\overrightarrow{AD}\cdot\overrightarrow{PD} = 0$

$\left(\left(\frac{5}{3} - \alpha\right)\hat{i} + \left(\frac{7}{3} - 7\right)\hat{j} + \left(\frac{17}{3} - 1\right)\hat{k}\right)\cdot\left(\frac{2}{3}\hat{i} + \frac{7}{3}\hat{j} + \frac{8}{3}\hat{k}\right) = 0$

$\left(\frac{5}{3} - \alpha\right)\frac{2}{3} + \frac{7}{3}\times\left(\frac{-14}{3}\right) + \frac{14}{3}\times\frac{8}{3} = 0$

$2(5 - 3\alpha) - 14 \times 7 + 14 \times 8 = 0$

$5 - 3\alpha - 49 + 56 = 0$

$3\alpha = 12$

$\alpha = 4$
