# 24 Jan 2026 Shift 2 · Maths

25 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2026/2026-01-24-s2/careerpoint_que_1771399546.pdf`


---

## Q1 · Determinants · OK · PDF page 1

Let $f(x) = \int \frac{7x^{10} + 9x^8}{\left(1 + x^2 + 2x^9\right)^2}dx$, $x > 0$, $\lim_{x \to 0} f(x) = 0$ and $f(1) = \frac{1}{4}$. $A = \begin{bmatrix} 0 & 0 & 1 \\ \frac{1}{4} & f'(1) & 1 \\ \alpha^2 & 4 & 1 \end{bmatrix}$ and $B = \text{adj}(\text{adj}A)$ be such that $|B| = 81$, then $\alpha^2$ is equal to

- **(A)** 2
- **(B)** 3
- **(C)** 1
- **(D)** 4 ✅

**Answer:** D

**Solution:**

$f(x) = \int \frac{\left(\frac{7}{x^8} + \frac{9}{x^{10}}\right)}{\left(\frac{1}{x^9} + \frac{1}{x^7} + 2\right)^2}dx$

Put $t = \frac{1}{x^9} + \frac{1}{x^7} + 2 \Rightarrow \frac{dt}{dx} = \frac{-9}{x^{10}} - \frac{7}{x^8}$

$f(x) = \int \frac{-dt}{t^2} = \frac{1}{t} + C$

$f(x) = \frac{1}{\frac{1}{x^9} + \frac{1}{x^7} + 2} + C$

$= \frac{x^9}{1 + x^2 + 2x^9} + C$

Given $f(1) = \frac{1}{4} = \frac{1}{4} + C \Rightarrow C = 0$

$f(x) = \frac{x^9}{1 + x^2 + 2x^9}$

$f'(x) = \frac{\left(1 + x^2 + 2x^9\right) \times 9x^8 - x^9\left(2x + 18x^8\right)}{\left(1 + x^2 + 2x^9\right)^2}$

$f'(1) = \frac{36 - 20}{16} = 1$

$A = \begin{pmatrix} 0 & 0 & 1 \\ \frac{1}{4} & 1 & 1 \\ \alpha^2 & 4 & 1 \end{pmatrix}$

$B = \text{adj}(\text{adj}A)$

$|B| = 81 = |A|^4 \Rightarrow |A| = \pm 3$

$|A| = 1 - \alpha^2 = \pm 3$

$1 - \alpha^2 = 3, -3 \Rightarrow \alpha^2 = -2, 4$

Value of $\alpha^2 = 4$


---

## Q2 · Conic Sections · OK · PDF page 2

Let the length of the latus rectum of an ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $(a > b)$, be 30 . If its eccentricity is the maximum value of the function $f(t) = -\frac{3}{4} + 2t - t^2$, then $\left(a^2 + b^2\right)$ is equal to -

- **(A)** 516
- **(B)** 256
- **(C)** 496 ✅
- **(D)** 276

**Answer:** C

**Solution:**

$f(t) = \frac{-3}{4} + 2t - t^2$

$f(t)\big|_{maximum} = \frac{1}{4} = e \Rightarrow e^2 = \frac{1}{16} \Rightarrow \frac{a^2 - b^2}{a^2} = \frac{1}{16}$ ....(1)

$\because \frac{2b^2}{a} = 30 \Rightarrow b^2 = 15a$ ....(2)

By (1) &amp; (2)

$16\left(a^2 - 15a\right) = a^2 \Rightarrow 15a^2 - 16 \times 15a = 0$

$a = 16$

$b^2 = 240$

$a^2 + b^2 = 256 + 240$

$= 496$


---

## Q3 · Straight Lines · OK · PDF page 2

Let the angles made with the positive x -axis by two straight lines drawn from the point P(2,3) and meeting the line $x + y = 6$ at a distance $\sqrt{\frac{2}{3}}$ from the point P be $\theta_1$ and $\theta_2$. Then the value of $\left(\theta_1 + \theta_2\right)$ is :

- **(A)** $\frac{\pi}{12}$
- **(B)** $\frac{\pi}{6}$
- **(C)** $\frac{\pi}{2}$ ✅
- **(D)** $\frac{\pi}{3}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2026-01-24-s2-mat-q3/1.png" alt="line through P(2, 3) at angle θ to the x-axis meeting x + y = 6 at Q, with PQ = √(2/3)">

Let Q is $\left(\sqrt{\frac{2}{3}}\cos\theta + 2, \sqrt{\frac{2}{3}}\sin\theta + 3\right)$

so, $x + y = 6$

$\sqrt{\frac{2}{3}}(\cos\theta + \sin\theta) + 5 = 6$

$\sin\theta + \cos\theta = \sqrt{\frac{3}{2}}$

$1 + \sin 2\theta = \frac{3}{2}$

$\sin 2\theta = \frac{1}{2}$

$2\theta = \frac{\pi}{6}, \frac{5\pi}{6}$

$\theta = \frac{\pi}{12}$ &amp; $\frac{5\pi}{12}$

So $\theta_1 + \theta_2 = \frac{\pi}{2}$


---

## Q4 · Vector Algebra · BONUS · PDF page 3

Let $\vec{a} = 2\hat{i} - \hat{j} - \hat{k}$, $\vec{b} = \hat{i} + 3\hat{j} - \hat{k}$ and $\vec{c} = 2\hat{i} + \hat{j} + 3\hat{k}$. Let $\vec{v}$ be the vector in the plane of the vectors $\vec{a}$ and $\vec{b}$, such that the length of its projection on the vector $\vec{c}$ is $\frac{1}{\sqrt{14}}$. Then $|\vec{v}|$ is equal to

- **(A)** $\frac{\sqrt{21}}{2}$ ✅
- **(B)** 13 ✅
- **(C)** $\frac{\sqrt{35}}{2}$ ✅
- **(D)** 7 ✅

**Answer:** A, B, C, D

> ⚠️ NTA accepted all four options (marks to all): the data do not fix $|\vec{v}|$, which depends on x.

**Solution:**

$\vec{v} = x\vec{a} + y\vec{b} = x\left(2\hat{i} - \hat{j} - \hat{k}\right) + y\left(\hat{i} + 3\hat{j} - \hat{k}\right)$

$\vec{v} = (2x + y)\hat{i} + (3y - x)\hat{j} + (-x - y)\hat{k}$

$\left|\frac{\vec{v} \cdot \vec{c}}{|\vec{c}|}\right| = \frac{1}{\sqrt{14}}$

$\vec{v} \cdot \vec{c} = 2(2x + y) + 3y - x - 3x - 3y$

$= 2y$

$\left|\frac{2y}{\sqrt{14}}\right| = \frac{1}{\sqrt{14}} \Rightarrow |2y| = 1$

$|\vec{v}| = \sqrt{(2x + y)^2 + (3y - x)^2 + (x + y)^2}$

$= \sqrt{6x^2 + 11y^2 + 4xy - 6xy + 2xy}$

$= \sqrt{6x^2 + \frac{11}{4}} = \frac{\sqrt{24x^2 + 11}}{2}$

Complete information not provided to find vector $\vec{v}$, we need extra relation, so that we can calculate value of x.


---

## Q5 · Sequences and Series · OK · PDF page 4

Let $\alpha_1, \alpha_2, \alpha_3, \alpha_4$ be an A.P. of four terms such that each term of the A. P. and its common difference $\ell$ are integers. If $\alpha_1 + \alpha_2 + \alpha_3 + \alpha_4 = 48$ and $\alpha_1 \cdot \alpha_2 \cdot \alpha_3 \cdot \alpha_4 + \ell^4 = 361$ then the largest term of the A.P. is equal to

- **(A)** 27 ✅
- **(B)** 24
- **(C)** 21
- **(D)** 23

**Answer:** A

**Solution:**

$\alpha_1, \alpha_2, \alpha_3, \alpha_4$ as $a - 3d, a - d, a + d, a + 3d$

where $d = \frac{\ell}{2}$

$\because \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4 = 48 \Rightarrow 4a = 48 \Rightarrow a = 12$

&amp; $\alpha_1\alpha_2\alpha_3\alpha_4 + \ell^4 = 361 \Rightarrow \left(a^2 - 9d^2\right)\left(a^2 - d^2\right) + 16d^4 = 361$

$\Rightarrow \left(144 - 9d^2\right)\left(144 - d^2\right) + 16d^4 = 361$

$\Rightarrow 25d^4 - 1440d^2 + (144)^2 = 361$

$\left(5d^2 - 144\right)^2 = 19^2$

$\therefore 5d^2 - 144 = 19$ or $-19$

$d^2 = \frac{163}{5}$ or $d^2 = \frac{125}{5} = 25$

$d = \sqrt{\frac{163}{5}}$ or $d = 5$

$\therefore \ell = 2\sqrt{\frac{163}{5}}$ (rejected) or $\ell = 10$

$\because$ common difference is an integer

$\therefore$ largest term $= 12 + 15 = 27$


---

## Q6 · Conic Sections · OK · PDF page 4

Let the image of parabola $x^2 = 4y$, in the line $x - y = 1$ be $(y + a)^2 = b(x - c)$, $a, b, c \in \mathbf{N}$. Then a + b + c is equal to

- **(A)** 12
- **(B)** 4
- **(C)** 6 ✅
- **(D)** 8

**Answer:** C

**Solution:**

Parametric point P on $x^2 = 4y$ is $P\left(2t, t^2\right)$

$\therefore$ mirror image of P in $x - y = 1$ is

$Q \equiv \left(2t - \frac{2 \cdot 1 \cdot \left(2t - t^2 - 1\right)}{2}, t^2 + \frac{2 \cdot 1 \cdot \left(2t - t^2 - 1\right)}{2}\right)$

$Q \equiv \left(t^2 + 1, 2t - 1\right) \equiv (h, k)$

$\therefore$ locus of Q is $x = \frac{(y + 1)^2}{4} + 1$ which is the required parabola.

$\therefore (y + 1)^2 = 4(x - 1)$

$\therefore a = 1, b = 4, c = 1$

$\therefore a + b + c = 6$


---

## Q7 · Sequences and Series · OK · PDF page 5

$\left(\frac{1}{3} + \frac{4}{7}\right) + \left(\frac{1}{3^2} + \frac{1}{3} \times \frac{4}{7} + \frac{4^2}{7^2}\right) + \left(\frac{1}{3^3} + \frac{1}{3^2} \times \frac{4}{7} + \frac{1}{3} \times \frac{4^2}{7^2} + \frac{4^3}{7^3}\right) + \ldots$ upto infinite terms is equal to -

- **(A)** $\frac{5}{2}$ ✅
- **(B)** $\frac{7}{4}$
- **(C)** $\frac{4}{3}$
- **(D)** $\frac{6}{5}$

**Answer:** A

**Solution:**

Let $a = \frac{4}{7}$, $b = \frac{1}{3}$

Multiply N<sup>r</sup> and D<sup>r</sup> by $(a - b) = \frac{4}{7} - \frac{1}{3} = \frac{5}{21}$

$\frac{1}{a - b}\left[\left(a^2 - b^2\right) + \left(a^3 - b^3\right) + \left(a^4 - b^4\right) + \ldots\infty\right]$

$\frac{1}{a - b}\left[\frac{a^2}{1 - a} - \frac{b^2}{1 - b}\right] = \frac{21}{5}\left[\frac{\frac{16}{49}}{1 - \frac{4}{7}} - \frac{\frac{1}{9}}{1 - \frac{1}{3}}\right]$

$= \frac{21}{5}\left[\frac{16}{21} - \frac{1}{6}\right] = \frac{21}{5}\left[\frac{96 - 21}{21 \cdot 6}\right]$

$= \frac{75}{5 \cdot 6} = \frac{15}{6} = \frac{5}{2}$


---

## Q8 · Determinants · OK · PDF page 5

Let $P = \left[p_{ij}\right]$ and $Q = \left[q_{ij}\right]$ be two square matrices of order 3 such that $q_{ij} = 2^{(i + j - 1)}p_{ij}$ and $\det(Q) = 2^{10}$. Then the value of $\det(\text{adj}(\text{adj}P))$ is :

- **(A)** 32
- **(B)** 16 ✅
- **(C)** 81
- **(D)** 124

**Answer:** B

**Solution:**

$\begin{vmatrix} 2p_{11} & 2^2p_{12} & 2^3p_{13} \\ 2^2p_{21} & 2^3p_{22} & 2^4p_{23} \\ 2^3p_{31} & 2^4p_{32} & 2^5p_{33} \end{vmatrix} = 2^{10}$

$2^2 \cdot 2 \cdot 2^3\begin{vmatrix} p_{11} & p_{12} & p_{13} \\ 2p_{21} & 2p_{22} & 2p_{23} \\ 2^2p_{31} & 2^2p_{32} & 2^2p_{33} \end{vmatrix} = 2^{10}$

$2^9\begin{vmatrix} p_{11} & p_{12} & p_{13} \\ p_{21} & p_{22} & p_{23} \\ p_{31} & p_{32} & p_{33} \end{vmatrix} = 2^{10} \Rightarrow |P| = 2$

$|\text{adj}(\text{adj}(P))| = |P|^{(n - 1)^2} = |P|^4 = 2^4 = 16$


---

## Q9 · Permutations and Combinations · OK · PDF page 5

The letters of the word "UDAYPUR" are written in all possible ways with or without meaning and these words are arranged as in a dictionary. The rank of the word "UDAYPUR" is :

- **(A)** 1580 ✅
- **(B)** 1578
- **(C)** 1579
- **(D)** 1581

**Answer:** A

**Solution:**

A D P R U U Y

$A \rightarrow \frac{6!}{2!} = 360$

$D \rightarrow \frac{6!}{2!} = 360$

$P \rightarrow \frac{6!}{2!} = 360$

$R \rightarrow \frac{6!}{2!} = 360$

UA $\rightarrow 5! = 120$

UDAP $\rightarrow 3! = 6$

UDAR $\rightarrow 3! = 6$

UDAU $\rightarrow 3! = 6$

UDAYPRU $\rightarrow 1$

UDAYPUR $\rightarrow 1$

Total = 1580


---

## Q10 · Permutations and Combinations · OK · PDF page 6

The largest value of n , for which $40^n$ divides 60 !, is

- **(A)** 13
- **(B)** 11
- **(C)** 12
- **(D)** 14 ✅

**Answer:** D

**Solution:**

$40^n = 2^{3n} \times 5^n$

$E_2(60!) = \left[\frac{60}{2}\right] + \left[\frac{60}{2^2}\right] + \left[\frac{60}{2^3}\right] + \left[\frac{60}{2^4}\right] + \left[\frac{60}{2^5}\right]$

$= 30 + 15 + 7 + 3 + 1 = 56$

$E_5(60!) = \left[\frac{60}{5}\right] + \left[\frac{60}{5^2}\right]$

$= 12 + 2 = 14$

$40^n = \left(2^3\right)^n \times 5^n = \left(2^3 \times 5\right)^n$

$60! = 2^{56} \times 5^{14} \ldots = 2^{14} \cdot \left(2^3 \cdot 5\right)^{14}$

$\therefore$ Maximum value of n is 14 .


---

## Q11 · Three Dimensional Geometry · OK · PDF page 6

The sum of all values of $\alpha$, for which the shortest distance between the lines $\frac{x + 1}{\alpha} = \frac{y - 2}{-1} = \frac{z - 4}{-\alpha}$ and $\frac{x}{\alpha} = \frac{y - 1}{2} = \frac{z - 1}{2\alpha}$ is $\sqrt{2}$, is

- **(A)** 8
- **(B)** $-6$ ✅
- **(C)** 6
- **(D)** $-8$

**Answer:** B

**Solution:**

$\sqrt{2} = \frac{\begin{vmatrix} -1 & 1 & 3 \\ \alpha & -1 & -\alpha \\ \alpha & 2 & 2\alpha \end{vmatrix}}{\left|\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ \alpha & -1 & -\alpha \\ \alpha & 2 & 2\alpha \end{vmatrix}\right|}$

$\sqrt{2} = \frac{-1(-2\alpha + 2\alpha) - 1(2\alpha^2 + \alpha^2) + 3(2\alpha + \alpha)}{\left|\hat{i}(-2\alpha + 2\alpha) - \hat{j}(2\alpha^2 + \alpha^2) + \hat{k}(2\alpha + \alpha)\right|}$

$\sqrt{2} = \frac{-3\alpha^2 + 9\alpha}{\sqrt{9\alpha^4 + 9\alpha^2}}$

$\sqrt{2} = \frac{-\alpha + 3}{\sqrt{\alpha^2 + 1}}$

$\Rightarrow 2\alpha^2 + 2 = \alpha^2 + 9 - 6\alpha$

$\alpha^2 + 6\alpha - 7 = 0$

$(\alpha + 7)(\alpha - 1) = 0$

$\alpha = -7, 1$

Sum $= -7 + 1 = -6$

Option (2)


---

## Q12 · Application of Integrals · OK · PDF page 7

Let $f(\alpha)$ denote the area of the region in the first quadrant bounded by $x = 0, x = 1, y^2 = x$ and $y = |\alpha x - 5| - |1 - \alpha x| + \alpha x^2$. Then $(f(0) + f(1))$ is equal to

- **(A)** 9
- **(B)** 14
- **(C)** 7 ✅
- **(D)** 12

**Answer:** C

**Solution:**

at $\alpha = 0 \Rightarrow f(0)$

$x = 0, x = 1, y^2 = x$

$y = |0 \cdot x - 5| - |1 - 0 \cdot x| + 0 \cdot x^2$

$y = 4$

<img src="images/jeemain-2026-01-24-s2-mat-q12/1.png" alt="region A1 between y = 4 and y² = x from x = 0 to x = 1">

$A_1 = \int_0^1 \left(4 - \sqrt{x}\right)dx$

$= \left. 4x - \frac{x^{3/2}}{\frac{3}{2}} \right|_0^1$

$= 4 - \frac{2}{3}(1) = \frac{10}{3}$

at $\alpha = 1 \Rightarrow f(1)$

$x = 0, x = 1, y^2 = x$ ,

$y = |x - 5| - |1 - x| + x^2$ in $x \in (0, 1)$

$y = 5 - x - (1 - x) + x^2$

$y = 4 + x^2$

<img src="images/jeemain-2026-01-24-s2-mat-q12/2.png" alt="region A2 between y = 4 + x² and y = √x from x = 0 to x = 1">

$A_2 = \int_0^1 \left(\left(4 + x^2\right) - \left(\sqrt{x}\right)\right)dx$

$= \left. 4x + \frac{x^3}{3} - \frac{x^{3/2}}{\frac{3}{2}} \right|_0^1$

$= 4 + \frac{1}{3} - \frac{2}{3} = \frac{11}{3}$

$f(0) + f(1) = A_1 + A_2 = \frac{10}{3} + \frac{11}{3} = \frac{21}{3} = 7$

option (3)


---

## Q13 · Inverse Trigonometric Functions · OK · PDF page 8

If the domain of the function $f(x) = \sin^{-1}\left(\frac{1}{x^2 - 2x - 2}\right)$, is $(-\infty, \alpha] \cup [\beta, \gamma] \cup [\delta, \infty)$, then $\alpha + \beta + \gamma + \delta$ is equal to

- **(A)** 2
- **(B)** 4 ✅
- **(C)** 3
- **(D)** 5

**Answer:** B

**Solution:**

$-1 \le \frac{1}{x^2 - 2x - 2} \le 1$

$\frac{1 + x^2 - 2x - 2}{x^2 - 2x - 2} \ge 0 \Rightarrow \frac{(x - 1)^2 - 2}{(x - 1)^2 - 3} \ge 0$

$\Rightarrow \frac{\left(x - 1 - \sqrt{2}\right)\left(x - 1 + \sqrt{2}\right)}{\left(x - 1 - \sqrt{3}\right)\left(x - 1 + \sqrt{3}\right)} \ge 0$

$x \in \left(-\infty, 1 - \sqrt{3}\right) \cup \left[1 - \sqrt{2}, 1 + \sqrt{2}\right] \cup \left(1 + \sqrt{3}, \infty\right)$ ....(1)

$1 - \frac{1}{x^2 - 2x - 2} \ge 0 \Rightarrow \frac{x^2 - 2x - 3}{x^2 - 2x - 2} \ge 0$

$\Rightarrow \frac{(x + 1)(x - 3)}{\left(x - 1 + \sqrt{3}\right)\left(x - 1 - \sqrt{3}\right)} \ge 0$

$x \in (-\infty, -1] \cup \left(1 - \sqrt{3}, \sqrt{3} + 1\right) \cup [3, \infty)$ ....(2)

$(1) \cap (2)$

$\Rightarrow x \in (-\infty, -1] \cup \left[1 - \sqrt{2}, 1 + \sqrt{2}\right] \cup [3, \infty)$

$\therefore \alpha + \beta + \gamma + \delta = 4$


---

## Q14 · Statistics · OK · PDF page 9

Let $X = \{x \in N : 1 \le x \le 19\}$ and for some $a, b \in \mathbf{R}$, $Y = \{ax + b : x \in X\}$. If the mean and variance of the elements of Y are 30 and 750, respectively, then the sum of all possible values of b is

- **(A)** 20
- **(B)** 80
- **(C)** 100
- **(D)** 60 ✅

**Answer:** D

**Solution:**

$\Sigma y_i = a\Sigma x_i + \Sigma b$

$= a \times (1 + 2 + \ldots + 19) + 19b$

$\frac{\Sigma y_i}{19} = \frac{a \times 19 \times 20}{2 \times 19} + b$

$30 = 10a + b$ ....(1)

Variance of $X = \frac{\Sigma x_i^2}{19} - \left(\frac{\Sigma x_i}{19}\right)^2$

$= \frac{19 \times 20 \times 39}{19 \times 6} - (10)^2 = 30$

Variance of $Y = a^2$ (variance of X)

$750 = a^2 \times 30$

$a^2 = 25 \Rightarrow a = \pm 5$

if $a = +5 \Rightarrow b = 30 - 50 = -20$ ....from (1)

if $a = -5 \Rightarrow b = 30 + 50 = 80$ ....from (1)

sum of values of $b = 80 - 20 = 60$

options (4)


---

## Q15 · Application of Derivatives · OK · PDF page 9

Consider the following three statements for the function $f : (0, \infty) \rightarrow \mathbf{R}$ defined by $f(x) = \left|\log_e x\right| - |x - 1|$ :

(I) f is differentiable for all $x > 0$.

(II) f is increasing in ( 0,1 ).

(III) f is decreasing in ( 1,$\infty$ ).

Then.

- **(A)** All (I), (II) and (III) are TRUE.
- **(B)** Only (I) is TRUE.
- **(C)** Only (II) and (III) are TRUE.
- **(D)** Only (I) and (III) are TRUE. ✅

**Answer:** D

**Solution:**

$f(x) = |\ell n x| - |x - 1|$

$= \begin{cases} \ell n x - (x - 1) & x \ge 1 \\ -\ell n x + (x - 1) & 0 \lt x \lt 1 \end{cases}$

$= \begin{cases} \ln x - x + 1 & x \ge 1 \\ -\ln x + x - 1 & 0 \lt x \lt 1 \end{cases}$

$f'(x) = \begin{cases} \frac{1}{x} - 1 & x \ge 1 \\ -\frac{1}{x} + 1 & 0 \lt x \lt 1 \end{cases}$

$f'\left(1^+\right) = f'\left(1^-\right) = 0 \Rightarrow f(x)$ is differentiable $\forall x > 0$

$f'(x) \lt 0\ \forall x > 1$

$f'(x) \lt 0\ \forall 0 \lt x \lt 1$

$\Rightarrow f(x)$ is decreasing $\forall x \in (0, \infty)$

Option (4)


---

## Q16 · Differential Equations · OK · PDF page 10

Let $y = y(x)$ be a differentiable function in the interval $(0, \infty)$ such that $y(1) = 2$. and $\lim_{t \to x}\left(\frac{t^2y(x) - x^2y(t)}{x - t}\right) = 3$ for each $x > 0$. Then $2y(2)$ is equal to

- **(A)** 18
- **(B)** 23 ✅
- **(C)** 27
- **(D)** 12

**Answer:** B

**Solution:**

$\lim_{t \to x} \frac{2ty(x) - x^2y'(t)}{-1} = 3$

$x^2y'(x) - 2xy(x) = 3$

$\frac{dy}{dx} - \frac{2y}{x} = \frac{3}{x^2}$

I.F. $= e^{-\int \frac{2}{x}dx} = e^{-2\log_e x} = 1/x^2$

$y \cdot \frac{1}{x^2} = \int \frac{3}{x^4}dx$

$\frac{y}{x^2} = -\frac{1}{x^3} + c \Rightarrow y = cx^2 - \frac{1}{x} = f(x)$

$f(1) = 2 = c - 1 \Rightarrow c = 3$

$f(x) = 3x^2 - \frac{1}{x}$

$f(2) = 12 - \frac{1}{2} \Rightarrow 2f(2) = 23$


---

## Q17 · Relations and Functions · OK · PDF page 10

Let f be a function such that $3f(x) + 2f\left(\frac{m}{19x}\right) = 5x$, $x \ne 0$, where $m = \sum_{i=1}^{9} (i)^2$. Then $f(5) - f(2)$ is equal to

- **(A)** $-9$
- **(B)** 36
- **(C)** 18 ✅
- **(D)** 9

**Answer:** C

**Solution:**

$m = \frac{9 \times 10 \times 19}{6} = 15 \times 19$

$3f(x) + 2f\left(\frac{15}{x}\right) = 5x$ ......(1)

Replace x by $\frac{15}{x}$

$3f\left(\frac{15}{x}\right) + 2f(x) = \frac{75}{x}$ ......(2)

eq. (1) $\times$ 3 – eq. (2) $\times$ 2

$9f(x) - 4f(x) = 15x - \frac{150}{x}$

$5f(x) = 15x - \frac{150}{x}$

$f(x) = 3x - \frac{30}{x}$

$f(5) = 15 - \frac{30}{5} = 9$

$f(2) = 6 - 15 = -9$

$f(5) - f(2) = 18$


---

## Q18 · Complex Numbers and Quadratic Equations · OK · PDF page 11

The smallest positive integral value of a , for which all the roots of $x^4 - ax^2 + 9 = 0$ are real and distinct, is equal to

- **(A)** 9
- **(B)** 3
- **(C)** 4
- **(D)** 7 ✅

**Answer:** D

**Solution:**

$x^4 - ax^2 + 9 = 0$ ....(1)

let $x^2 = t$

$t^2 - at + 9 = 0$ ....(2)

for roots of equation (1) to be real &amp; distinct, roots of equation (2) must be positive &amp; distinct.

(i) $D > 0 \Rightarrow a^2 - 36 > 0 \Rightarrow a \in (-\infty, -6) \cup (6, \infty)$

(ii) $\frac{-b}{2a} > 0 \Rightarrow \frac{a}{2} > 0 \Rightarrow a > 0$

(iii) $f(0) > 0 \Rightarrow 9 > 0 \Rightarrow a \in R$

By (i) $\cap$ (ii) $\cap$ (iii)

$\therefore a \in (6, \infty)$

$\therefore$ least integral value of a is 7


---

## Q19 · Vector Algebra · OK · PDF page 11

Let $\vec{a} = 2\hat{i} - 5\hat{j} + 5\hat{k}$ and $\vec{b} = \hat{i} - \hat{j} + 3\hat{k}$. If $\vec{c}$ is a vector such that $2\left(\vec{a} \times \vec{c}\right) + 3\left(\vec{b} \times \vec{c}\right) = \vec{0}$ and $\left(\vec{a} - \vec{b}\right) \cdot \vec{c} = -97$, then $\left|\vec{c} \times \hat{k}\right|^2$ is equal to

- **(A)** 193
- **(B)** 233
- **(C)** 218 ✅
- **(D)** 205

**Answer:** C

**Solution:**

$2\left(\vec{a} \times \vec{c}\right) + 3\left(\vec{b} \times \vec{c}\right) = 0$

$\Rightarrow \left(2\vec{a} + 3\vec{b}\right) \times \vec{c} = 0 \Rightarrow \vec{c} = \lambda\left(2\vec{a} + 3\vec{b}\right)$

$\Rightarrow \vec{c} = \lambda(7\hat{i} - 13\hat{j} + 19\hat{k})$

Now $\left(\vec{a} - \vec{b}\right) \cdot \vec{c} = \lambda(7 + 52 + 38) = 97\lambda = -97$

$\Rightarrow \lambda = -1$

Now $\vec{c} = -7\hat{i} + 13\hat{j} - 19\hat{k}$

$\Rightarrow \vec{c} \times \hat{k} = 7\hat{j} + 13\hat{i} \Rightarrow \left|\vec{c} \times \hat{k}\right|^2 = 7^2 + 13^2 = 218$


---

## Q20 · Continuity and Differentiability · OK · PDF page 11

Let [t] denote the greatest integer less than or equal to t . If the function

$f(x) = \begin{cases} b^2\sin\left(\frac{\pi}{2}\left[\frac{\pi}{2}(\cos x + \sin x)\cos x\right]\right) & , x \lt 0 \\ \frac{\sin x - \frac{1}{2}\sin 2x}{x^3} & , x > 0 \\ a & , x = 0 \end{cases}$

is continuous at $x = 0$, then $a^2 + b^2$ is equal to

- **(A)** $\frac{5}{8}$
- **(B)** $\frac{9}{16}$
- **(C)** $\frac{3}{4}$ ✅
- **(D)** $\frac{1}{2}$

**Answer:** C

**Solution:**

$f(0) = a$

RHL $= \lim_{x \to 0^+} \frac{\sin x(1 - \cos x)}{x^3} = \frac{1}{2}$

LHL $= \lim_{x \to 0^-}\left(b^2\sin\frac{\pi}{2}\left[\frac{\pi}{2}(\sin x + \cos x)\cos x\right]\right) = b^2$

$\therefore a = \frac{1}{2}$ &amp; $b^2 = \frac{1}{2}$

so $\left(a^2 + b^2\right) = \frac{1}{4} + \frac{1}{2} = \frac{3}{4}$


---

## Q21 · Integrals · OK · PDF page 12

If f(x) satisfies the relation $f(x) = e^x + \int_0^1 \left(y + xe^x\right)f(y)dy$, then $e + f(0)$ is equal to \_\_\_\_ .


**Answer:** 2 (± 0)

**Solution:**

$f(x) = e^x + \int_0^1 yf(y)dy + xe^x\int_0^1 f(y)dy$

$f(x) = e^x + A + Bxe^x$

$A = \int_0^1 yf(y)dy = \int_0^1 y\left(A + e^y + Bye^y\right)dy$

$A = \frac{A}{2} + (0 - (-1)) + B(e - 2)$

$\frac{A}{2} + B(2 - e) = 1$

$B = \int_0^1 f(y)dy$

$B = \int_0^1 \left(e^y + A + Bye^y\right)dy$

$B = (e - 1) + A + B(0 - (-1))$

$B = e - 1 + A + B \Rightarrow A = 1 - e$

$f(x) = e^x + A + Bxe^x$

$f(0) = 1 + A = 1 - e + 1 = 2 - e$

$e + f(0) = 2$


---

## Q22 · Conic Sections · OK · PDF page 13

Let (h,k) lie on the circle $C : x^2 + y^2 = 4$ and the point ( 2h + 1, 3k + 2 ) lie on an ellipse with eccentricity e . Then the value of $\frac{5}{e^2}$ is equal to \_\_\_\_ .


**Answer:** 9 (± 0)

**Solution:**

Let $P \equiv (2\cos\theta, 2\sin\theta)$

$\therefore$ coordinates of $Q = (4\cos\theta + 1, 6\sin\theta + 2)$

$\therefore$ locus of Q is $\left(\frac{x - 1}{4}\right)^2 + \left(\frac{y - 2}{6}\right)^2 = 1$

$\therefore e^2 = 1 - \frac{16}{36} = \frac{5}{9}$

$\therefore \frac{5}{e^2} = 9$


---

## Q23 · Complex Numbers and Quadratic Equations · OK · PDF page 13

Let $z = (1 + i)(1 + 2i)(1 + 3i)\ldots(1 + ni)$, where $i = \sqrt{-1}$. If $|z|^2 = 44200$, then n is equal to -


**Answer:** 5 (± 0)

**Solution:**

$|z|^2 = 2^3 \cdot 5^2 \cdot 13 \cdot 17$

$\prod_{r=1}^{n}\left(1 + r^2\right) = 2^3 \cdot 5^2 \cdot 13 \cdot 17$

$= (2) \cdot (5) \cdot (2 \cdot 5) \cdot (17) \cdot (2 \cdot 13)$

$= 2 \cdot 5 \cdot 10 \cdot 17 \cdot 26$

so $n = 5$


---

## Q24 · Probability · OK · PDF page 13

Let S be a set of 5 elements and P(S) denote the power set of S . Let E be an event of choosing an ordered pair (A, B) from the set $P(S) \times P(S)$ such that $A \cap B = \varnothing$. If the probability of the event E is $\frac{3^p}{2^q}$, where $p, q \in \mathbf{N}$, then p + q is equal to


**Answer:** 15 (± 0)

**Solution:**

$S = \{a, b, c, d, e\}$

P(S) contains 32 elements

both set A and set B are subsets of P(S)

Every element has 4 choices

<table><tr><th>A</th><th>B</th></tr><tr><td>✓</td><td>✓</td></tr><tr><td>✓</td><td>×</td></tr><tr><td>×</td><td>✓</td></tr><tr><td>×</td><td>×</td></tr></table>

Favourable cases $= 3^5$

Total cases $= 4^5$

$P = \frac{3^5}{4^5} = \frac{3^5}{2^{10}}$

$p = 5, q = 10$

$p + q = 15$


---

## Q25 · Trigonometric Functions · OK · PDF page 14

The number of elements in the set $\left\lbrace x \in \left[0, 180^\circ\right] : \tan\left(x + 100^\circ\right) = \tan\left(x + 50^\circ\right)\tan x\tan\left(x - 50^\circ\right)\right\rbrace$ is \_\_\_\_ .


**Answer:** 4 (± 0)

**Solution:**

$\frac{\tan\left(x + 100^\circ\right)}{\tan x} = \tan\left(x + 50^\circ\right)\tan\left(x - 50^\circ\right)$

$\frac{\sin\left(x + 100^\circ\right)\cos x}{\cos\left(x + 100^\circ\right)\sin x} = \frac{\sin\left(x + 50^\circ\right)\sin\left(x - 50^\circ\right)}{\cos\left(x + 50^\circ\right)\cos\left(x - 50^\circ\right)}$

Apply C &amp; D $\Rightarrow \frac{a}{b} = \frac{c}{d} \Rightarrow \frac{a + b}{a - b} = \frac{c + d}{c - d}$

$\frac{\sin\left(2x + 100^\circ\right)}{\sin 100^\circ} = \frac{\cos 100^\circ}{-\cos 2x}$

$2\sin\left(2x + 100^\circ\right)\cos 2x + \sin 200^\circ = 0$

$\sin\left(4x + 100^\circ\right) + \sin 100^\circ + \sin 200^\circ = 0$

$\sin\left(4x + 100^\circ\right) = -2\sin 150^\circ\cos 50^\circ$

$\sin\left(4x + 100^\circ\right) = -\cos 50^\circ = \sin\left(-40^\circ\right)$

$\therefore 4x + 100^\circ = n\pi + (-1)^n \cdot \left(-40^\circ\right)$

$x = \frac{n\pi + (-1)^{n+1}\left(40^\circ\right) - 100^\circ}{4}$

$\therefore x = 30^\circ, 55^\circ, 120^\circ, 145^\circ$ in ( 0, $\pi$ )

$\therefore$ no. of solutions = 4
