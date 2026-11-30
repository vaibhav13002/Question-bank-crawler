# 8 Apr 2023 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-04-08-s2/resonance_mathematics.pdf`


---

## Q1 · Vector Algebra · OK · PDF page 2

The area of the quadrilateral ABCD with vertices A (2, 1, 1), B(1, 2, 5), C ($-2, -3, 5$) and D(1, $-6, -7$) is equal to

- **(A)** $8\sqrt{38}$ ✅
- **(B)** 48
- **(C)** 54
- **(D)** $9\sqrt{38}$

**Answer:** A

> ⚠️ The printed working writes BD = -0i - 8j + 12k; from the given points BD = 0i - 8j - 12k (the sign of the k term is a typo). The cross product magnitude and the answer are unaffected.

**Solution:**

$\overrightarrow{AC} = -4\hat{i} - 4\hat{j} + 4\hat{k}$

$\overrightarrow{BD} = -0\hat{i} - 8\hat{j} + 12\hat{k}$

Area $= \frac{1}{2}|\overrightarrow{AC} \times \overrightarrow{BD}| = \frac{1}{2} \times 4 \times 4\sqrt{5^2 + 3^2 + 2^2}$

Area $= 8\sqrt{38}$


---

## Q2 · Trigonometric Functions · OK · PDF page 2

The value of $36\left(4\cos^2 9^{\circ} - 1\right)\left(4\cos^2 27^{\circ} - 1\right)\left(4\cos^2 81^{\circ} - 1\right)\left(4\cos^2 243^{\circ} - 1\right)$ is

- **(A)** 27
- **(B)** 18
- **(C)** 54
- **(D)** 36 ✅

**Answer:** D

**Solution:**

$36\left(4\cos^2 9^{\circ} - 1\right)\left(4\sin^2 9^{\circ} - 1\right)\left(4\cos^2 27^{\circ} - 1\right)\left(4\sin^2 27^{\circ} - 1\right)$

$36\left[\left(16\sin^2 9^{\circ}\cos^2 9^{\circ} - 4 + 1\right)\left(16\sin^2 27^{\circ}\cos^2 27^{\circ} - 4 + 1\right)\right]$

$36\left[\left(4\sin^2 18^{\circ} - 3\right)\left(4\sin^2 54^{\circ} - 3\right)\right]$

$36\left[4\left(\frac{\sqrt{5} - 1}{4}\right)^2 - 3\right]\left[4\left(\frac{\sqrt{5} + 1}{4}\right)^2 - 3\right]$

$36\left(\frac{6 - 2\sqrt{5} - 12}{4}\right)\left(\frac{6 + 2\sqrt{5} - 12}{4}\right)$

$9\left(-3 - \sqrt{5}\right)\left(-3 + \sqrt{5}\right)$

$9(9 - 5) = 36$


---

## Q3 · Complex Numbers and Quadratic Equations · OK · PDF page 2

Let $A = \left\{\theta \in (0, 2\pi) : \frac{1 + 2i\sin\theta}{1 - i\sin\theta} \text{ is purely imaginary}\right\}$. The sum of elements in $A$ is

- **(A)** $\pi$
- **(B)** $2\pi$
- **(C)** $3\pi$
- **(D)** $4\pi$ ✅

**Answer:** D

**Solution:**

$\text{Re}\left(\frac{1 + 2i\sin\theta}{1 - i\sin\theta} \times \frac{1 + i\sin\theta}{1 + \sin\theta}\right) = 0$

$1 - 2\sin^2\theta = 0$

$\sin\theta = \pm\frac{1}{\sqrt{2}}$

$\theta = \frac{\pi}{4}, \frac{3\pi}{4}, \frac{5\pi}{4}, \frac{7\pi}{4}$

Sum is $4\pi$


---

## Q4 · Probability · OK · PDF page 3

If the probability that the random variable $X$ take values $x$ is given by $P(X = x) = k(x + 1)3^{-x}$, $x = 0, 1, 2, 3, \ldots$, where $k$ is a constant, then $P(X \ge 2)$ is

- **(A)** $\frac{20}{27}$
- **(B)** $\frac{7}{18}$
- **(C)** $\frac{7}{27}$ ✅
- **(D)** $\frac{11}{18}$

**Answer:** C

**Solution:**

$P(x = 0) + P(x = 1) + P(x = 2) + P(x = 3) + \ldots = 1$

$\frac{K}{3^0} + \frac{2K}{3^1} + \frac{3K}{3^2} + \frac{4K}{3^3} + \ldots\infty = 1$

$K\left(1 + \frac{2}{3} + \frac{3}{3^2} + \frac{4}{3^3} + \ldots\infty\right) = 1$

Now

Let $S = 1 + \frac{2}{3} + \frac{3}{3^2} + \frac{4}{3^3} + \ldots\infty$

$\frac{S}{3} = 0 + \frac{1}{3} + \frac{2}{3^2} + \frac{3}{3^3} + \ldots\infty$

$\frac{2S}{3} = 1 + \frac{1}{3} + \frac{1}{3^2} + \frac{1}{3^3} + \ldots\infty$

$= \frac{1}{1 - \frac{1}{3}}$

$S = \frac{3}{2} \times \frac{3}{2} = \frac{9}{4}$

Now $K \cdot \frac{9}{4} = 1$

$K = \frac{4}{9}$

Now $P(x \ge 2) = P(2) + P(3) + \ldots\infty$

$= 1 - P(0) - P(1)$

$= 1 - \left(\frac{K}{1} + \frac{2K}{3}\right) = 1 - \frac{5K}{3}$

$1 - \frac{20}{27} = \frac{7}{27}$


---

## Q5 · Three Dimensional Geometry · OK · PDF page 3

For $a, b \in Z$ and $a - b \le 10$, let the angle between the plane $P : ax + y - z = b$ and the line $l : x - 1 = a - y = z + 1$ be $\cos^{-1}\left(\frac{1}{3}\right)$. If the distance of the point $(6, -6, 4)$ from the plane $P$ is $3\sqrt{6}$, then $a^4 + b^2$ is equal to

- **(A)** 32 ✅
- **(B)** 25
- **(C)** 48
- **(D)** 85

**Answer:** A

> ⚠️ The printed working takes the plane's normal as a i + j + k (it is a i + j - k, and the next line uses -1 correctly) and writes 3(a-2)^2 = 8 x 3(a^2+2) where 8(a^2+2) is meant; the following quadratic is correct and the answer is unaffected.

**Solution:**

$ax + y - z = b$

$\frac{x - 1}{1} = \frac{y - a}{-1} = \frac{z + 1}{1}$

$\vec{n} = a\hat{i} + \hat{j} + \hat{k}$

$\vec{p} = \hat{i} - \hat{j} + \hat{k}$

$\sin\theta = \left|\frac{\vec{n} \cdot \vec{p}}{|\vec{n}||\vec{p}|}\right|$

$\left|\frac{a - 1 - 1}{\sqrt{a^2 + 2}\sqrt{3}}\right| = \frac{2\sqrt{2}}{3}$

$3(a - 2)^2 = 8 \times 3(a^2 + 2)$

$5a^2 + 12a + 4 = 0 \Rightarrow (5a + 2)(a + 2) = 0$

$a = -2$  &  $a = -2/5$ (reject)

$a = -2, \ a - b \le 10$

$b \ge -8$

Now distance of given point from the plane

$-2x + y - z = b$

$2x - y + z + b = 0$

$\frac{12 + 6 + 4 + b}{\sqrt{6}} = \pm 3\sqrt{6}$

$b + 22 = \pm 18$

$b = -4$ and $b = -40$ (Reject)

$a^4 + b^2 = 16 + 16 = 32$


---

## Q6 · Sequences and Series · OK · PDF page 4

Let $a_n$ be the $n^{th}$ term of the series $5 + 8 + 14 + 23 + 35 + 50 + \ldots$. And $S_n = \sum_{k=1}^{n} a_k$. Then $S_{30} - a_{40}$ is equal to

- **(A)** 11280
- **(B)** 11290 ✅
- **(C)** 11310
- **(D)** 11260

**Answer:** B

> ⚠️ The first part of the printed working is garbled (x used for n, S30 written as a30 and a40 as q40, a misprinted fraction); typed as printed. The second part (a\_n = 3n(n-1)/2 + 5, S\_n = n(n-1)(n+1)/2 + 5n) gives S30 - a40 = 11290, the key.

**Solution:**

$S_n = 5 + 8 + 14 + 23 + 35 + \ldots\ldots + a_{n-1} + a_n$

$S_n = 5 + 8 + 14 + 23$

$a_n = 5 + 3 + 6 + 9 + 12 + \ldots\ldots$

$a_n = 5 + \frac{n - 1}{2}\left[6 + (n - 2)3\right]$

$a_n + 5 + a_n = 5 + \left(\frac{n - 1}{2}\right)(3x) = \frac{3}{2}x(x - 1) + 5$

$a_n = \frac{3x^2}{2} - \frac{3x}{2} + 5$

$a_{40} = 3 \times \frac{40^2}{2} - 3 \times \frac{40}{2} + 5$

$= 2400 - 60 + 5 = 2345$

$a_{30} = \frac{3}{2} \times \frac{30 \times 31 \times 61}{2} 6 - \frac{3}{2}\frac{30 \times 31}{2} + 5 \times 30$

$= \frac{30 \times 30 \times 31}{2}\frac{6}{6} - \frac{1}{2} + 150$

$= 13635$

$S_{30} - a_{40} = 11290$

$a_n = \frac{3}{2}n(n - 1) + 5$

$S_n = \frac{3}{2} \times \frac{1}{3}n(n - 1)(n + 1) + 5n$

$S_{30} - a_{40} = \frac{1}{2} \times 30 \times 29 \times 31 + 150 - \frac{3}{2} \times 40 \times 39 - 5$

$= 11290$


---

## Q7 · Relations and Functions · OK · PDF page 5

Let $A = \{1, 2, 3, 4, 5, 6, 7\}$. Then the relation $R = \{(x, y) \in A \times A : x + y = 7\}$ is

- **(A)** reflexive but neither symmetric nor transitive
- **(B)** transitive but neither symmetric nor reflexive
- **(C)** symmetric but neither reflexive nor transitive ✅
- **(D)** an equivalence relation

**Answer:** C

**Solution:**

Reflexive :- $xRx \Rightarrow x + x = 7$. $\Rightarrow x \notin A$, $R$ is not reflexive.

Symmetric :- $xRy \Rightarrow x + y = 7 \Rightarrow y + x = 7 \Rightarrow yRx \Rightarrow R$ is symmetric

Transitive :- $1R6$ & $6R1$ but 1 is not related to 1 so not transitive


---

## Q8 · Binomial Theorem · OK · PDF page 5

The absolute difference of the coefficients of $x^{10}$ and $x^7$ in the expansion of $\left(2x^2 + \frac{1}{2x}\right)^{11}$ is equal to

- **(A)** $10^3 - 10$
- **(B)** $13^3 - 13$
- **(C)** $11^3 - 11$
- **(D)** $12^3 - 12$ ✅

**Answer:** D

**Solution:**

$T_{r+1} = {}^{11}C_r(2x^2)^{11-r}(2x)^{-r}$

for coeff. $x^7$ put $22 - 2r - r = 7$

$r = 5$

and for coeff $x^{10}$ put $22 - 3r = 10$

$r = 4$

abs. diff. $= \left|{}^{11}C_5 \cdot \frac{2^6}{2^5} - {}^{11}C_4 \cdot \frac{2^7}{2^4}\right|$

$|924 - 2640| = 1716 = 12^3 - 12$


---

## Q9 · Integrals · BONUS · PDF page 6

The integral $\int\left(\left(\frac{x}{2}\right)^x + \left(\frac{2}{x}\right)^x\right)\log_2 x\, dx$ is equal to

- **(A)** $\left(\frac{x}{2}\right)^x - \left(\frac{2}{x}\right)^x + C$ ✅
- **(B)** $\left(\frac{x}{2}\right)^x \log_2\left(\frac{2}{x}\right)^x + C$ ✅
- **(C)** $\left(\frac{x}{2}\right)^x + \left(\frac{2}{x}\right)^x$ ✅
- **(D)** $\left(\frac{x}{2}\right)^x \log_2\left(\frac{x}{2}\right)^x$ ✅

**Answer:** A, B, C, D

> ⚠️ Option 1 differentiates to ((x/2)^x + (2/x)^x) ln(ex/2), not ((x/2)^x + (2/x)^x) log2 x, and no other option works (checked numerically), so no option is correct as printed. A short working showing this has been added.

**Solution:**

$\frac{d}{dx}\left[\left(\frac{x}{2}\right)^x - \left(\frac{2}{x}\right)^x\right] = \left(\frac{x}{2}\right)^x\left(\ln\frac{x}{2} + 1\right) - \left(\frac{2}{x}\right)^x\left(\ln\frac{2}{x} - 1\right) = \left[\left(\frac{x}{2}\right)^x + \left(\frac{2}{x}\right)^x\right]\ln\frac{ex}{2}$

This is not $\left[\left(\frac{x}{2}\right)^x + \left(\frac{2}{x}\right)^x\right]\log_2 x$, and options (2), (3), (4) do not differentiate to it either, so no option is correct.


---

## Q10 · Matrices · OK · PDF page 6

If $A = \begin{bmatrix} 1 & 5 \\ \lambda & 10 \end{bmatrix}$, $A^{-1} = \alpha A + \beta I$ and $\alpha + \beta = -2$, then $4\alpha^2 + \beta^2 + \lambda^2$ is equal to :

- **(A)** 10
- **(B)** 19
- **(C)** 14 ✅
- **(D)** 12

**Answer:** C

**Solution:**

$A = \begin{bmatrix} 1 & 5 \\ \lambda & 10 \end{bmatrix}$

Characteristic Equation: $A^2 - 11A + (10 - 5\lambda)I = 0$

given $A^{-1} = \alpha A + \beta I$

$\alpha A^2 + \beta A - I = 0$

$A^2 - 11A + (10 - 5\lambda)I = 0$

$\frac{\alpha}{1} = \frac{\beta}{-11} = \frac{+1}{5\lambda - 10} = K$ (let)

$\alpha + \beta = -2$

$K - 11K = -2$

$K = \frac{1}{5}$

$\alpha = \frac{1}{5}$

$\beta = \frac{-11}{5}$

$5\lambda - 10 = 5$

$\lambda = 3$

$4\alpha^2 + \beta^2 + \lambda^2$

$= 4 \times \frac{1}{25} + \frac{121}{25} + 9 = 14$


---

## Q11 · Sets · OK · PDF page 6

The negation of $(p \wedge (\sim q)) \vee (\sim p)$ is equivalent to

- **(A)** $p \vee (q \vee (\sim p))$
- **(B)** $p \wedge q$ ✅
- **(C)** $p \wedge (q \wedge (\sim p))$
- **(D)** $p \wedge (\sim p)$

**Answer:** B

> ⚠️ The second line of the printed working has the connective between (p and not q) and p as 'and' where 'or' (inside the negation) is meant; the result and answer are unaffected.

**Solution:**

$\sim\left[(p \wedge \sim q) \vee (\sim p)\right]$

$\sim\left[(p \wedge \sim q) \wedge (p)\right]$

$(\sim p \vee q) \wedge (p) = (\sim p \wedge p) \vee (q \wedge p)$

$C \vee (p \wedge q) = (p \wedge q)$


---

## Q12 · Limits and Derivatives · OK · PDF page 7

If $\alpha > \beta > 0$ are the roots of the equation $ax^2 + bx + 1 = 0$, and $\lim_{x \to \frac{1}{\alpha}}\left(\frac{1 - \cos\left(x^2 + bx + a\right)}{2(1 - \alpha x)^2}\right)^{\frac{1}{2}} = \frac{1}{k}\left(\frac{1}{\beta} - \frac{1}{\alpha}\right)$, then $k$ is equal to

- **(A)** $2\alpha$ ✅
- **(B)** $2\beta$
- **(C)** $\beta$
- **(D)** $\alpha$

**Answer:** A

**Solution:**

Equation whose roots are $\frac{1}{\alpha}, \frac{1}{\beta}$ is $a + bx + x^2 = \left(x - \frac{1}{\alpha}\right)\left(x - \frac{1}{\beta}\right)$

$\lim_{x \to \frac{1}{\alpha}}\left(\frac{1 - \cos\left(\left(x - \frac{1}{\alpha}\right)\left(x - \frac{1}{\beta}\right)\right)}{2\alpha^2\left(x - \frac{1}{\alpha}\right)^2\left(x - \frac{1}{\beta}\right)^2}\right)^{\frac{1}{2}} \times \left|x - \frac{1}{\beta}\right| = \left(\frac{1}{2 \cdot 2\alpha^2}\right)^{\frac{1}{2}}\left|\left(\frac{1}{\alpha} - \frac{1}{\beta}\right)\right| = \frac{1}{2\alpha}\left(\frac{1}{\beta} - \frac{1}{\alpha}\right)$


---

## Q13 · Permutations and Combinations · OK · PDF page 7

If the number of words, with or without meaning, which can be made using all the letters of the word MATHEMATICS in which C and S do not come together, is $(6!)k$, then $k$ is equal to

- **(A)** 1890
- **(B)** 2835
- **(C)** 5670 ✅
- **(D)** 945

**Answer:** C

**Solution:**

Required no. of ways $= \frac{11!}{2!\,2!\,2!} - \frac{10!}{2!\,2!\,2!} \times 2!$

$= \frac{9 \times 10!}{8}$

now $\frac{9 \times 10!}{8} = k \times 6!$

$k = 9 \times 9 \times 10 \times 7$

$= 5670$


---

## Q14 · Determinants · OK · PDF page 7

Let $S$ be the set of all values of $\theta \in [-\pi, \pi]$ for which the system of linear equations

$x + y + \sqrt{3}z = 0$

$-x + (\tan\theta)y + \sqrt{7}z = 0$

$x + y + (\tan\theta)z = 0$

has non-trivial solution. Then $\frac{120}{\pi}\sum_{\theta \in S}\theta$ is equal to

- **(A)** 20 ✅
- **(B)** 30
- **(C)** 10
- **(D)** 10

**Answer:** A

> ⚠️ The question prints options (3) and (4) both as 10 (kept as printed). The printed list of angles and the sum 2pi/3 + pi/2 = pi/6 are garbled; the correct angles are pi/3, -2pi/3, 3pi/4, -pi/4 with sum pi/6, which gives 20, the key.

**Solution:**

$\begin{vmatrix} 1 & 1 & \sqrt{3} \\ -1 & \tan\theta & \sqrt{7} \\ 1 & 1 & \tan\theta \end{vmatrix} = 0$

$\tan^2\theta - \sqrt{3} + \sqrt{7} - \sqrt{3}\tan\theta - \sqrt{7} + \tan\theta = 0$

$\tan\theta[\tan\theta + 1] - \sqrt{3}[\tan\theta + 1] = 0$

$\tan\theta = \sqrt{3}, -1$

$\sum\theta = \frac{\pi}{3} + (-\pi) + \frac{\pi}{3} + \left(\frac{\pi}{4}\right) + (+\pi) - \frac{\pi}{4}$

$\sum = \frac{2\pi}{3} + \frac{\pi}{2} = \frac{\pi}{6}$

$\frac{120}{\pi}\sum\theta = \frac{120}{\pi} \times \frac{\pi}{6} = 20$


---

## Q15 · Three Dimensional Geometry · OK · PDF page 8

Let $P$ be the plane passing through the line $\frac{x - 1}{1} = \frac{y - 2}{-3} = \frac{z + 5}{7}$ and the point $(2, 4, -3)$. If the image of the point $(-1, 3, 4)$ in the plane $P$ is $(\alpha, \beta, \lambda)$ then $\alpha + \beta + \lambda$ is equal to

- **(A)** 12
- **(B)** 9
- **(C)** 10 ✅
- **(D)** 11

**Answer:** C

> ⚠️ The printed working writes beta - 13 where beta - 3 is meant (the values alpha = 7, beta = 1, gamma = 2 and the answer are unaffected).

**Solution:**

<img src="images/jeemain-2023-04-08-s2-mat-q15/1.png" alt="Diagram of the line through A(1, 2, -5) with direction vector P = (1, -3, 7) drawn as a horizontal arrow, the point B(2, 4, -3) above it, and the normal vector n drawn as an arrow pointing up">

$\vec{P} = \hat{i} - 3\hat{j} + 7\hat{k}$

$\overrightarrow{AB} = \hat{i} + 2\hat{j} + 2\hat{k}$

$\vec{P} \times \overrightarrow{AB} = -20\hat{i} + 5\hat{j} + 5\hat{k}$

$\vec{n} = 4\hat{i} - \hat{j} - \hat{k}$

eq$^n$ of plane $\Rightarrow 4(x - 1) + (-1)(y - 2) + (-1)(z + 5) = 0$

$4x - y - z - 7 = 0$

Image of $(-1, 3, 4)$ is $(\alpha, \beta, \gamma)$

$\frac{\alpha + 1}{4} = \frac{\beta - 13}{-1} = \frac{\gamma - 4}{-1} = \frac{-2(-4 - 3 - 4 - 7)}{16 + 1 + 1} = 2$

$\alpha = 7, \quad \beta = 1, \quad \gamma = 2$

$\alpha + \beta + \gamma = 10$


---

## Q16 · Conic Sections · OK · PDF page 9

Let $O$ be the origin and $OP$ and $OQ$ be the tangents to the circle $x^2 + y^2 - 6x + 4y + 8 = 0$ at the points $P$ and $Q$ on it. If the circumcircle of the triangle $OPQ$ passes through the point $\left(\alpha, \frac{1}{2}\right)$ then a value of $\alpha$ is

- **(A)** $\frac{3}{2}$
- **(B)** $-\frac{1}{2}$
- **(C)** 1
- **(D)** $\frac{5}{2}$ ✅

**Answer:** D

**Solution:**

Equation of circumcircle whose diametric end point is $(3, -2)$ & $(0, 0)$

$x(x - 3) + y(y + 2) = 0$

$x^2 + y^2 - 3x + 2y = 0$

pt $\left(\alpha, \frac{1}{2}\right)$ is on circle

$\alpha^2 + \frac{1}{4} - 3\alpha + 1 = 0$

$\alpha^2 - 3\alpha + \frac{5}{4} = 0$

$4\alpha^2 - 12\alpha + 5 = 0$

$\alpha = \frac{10}{4}, \alpha = \frac{2}{4}$

$\alpha = \frac{5}{2}, \frac{1}{2}$


---

## Q17 · Statistics · OK · PDF page 9

Let the mean and variance of 12 observations be $\frac{9}{2}$ and 4 respectively. Later on, it was observed that two observations were considered as 9 and 10 instead of 7 and 14 respectively. If the correct variance is $\frac{m}{n}$, where $m$ and $n$ are coprime, then $m + n$ is equal to

- **(A)** 316
- **(B)** 317 ✅
- **(C)** 314
- **(D)** 315

**Answer:** B

**Solution:**

$\frac{\sum x_i}{12} = \frac{9}{2} \Rightarrow \sum x_i = 54$.

correct $\sum x_i = 54 + 7 + 14 - 9 - 10 = 56$.

correct $\bar{x}_i = \frac{56}{12} = \frac{14}{3}$

$\sigma^2 = \frac{\sum x_i^2}{12} - \left(\frac{9}{2}\right)^2 = 4$

$\Rightarrow \frac{\sum x^2}{12} = \frac{97}{4} \Rightarrow \sum x_i^2 = 291$

corr. $\sum x_i^2 = 291 + 64 = 355$

corr $\sigma^2 = \frac{\sum x^2}{12} - (\bar{x})^2$

$= \frac{355}{12} - \left(\frac{14}{3}\right)^2$

$= \frac{281}{36} = \frac{m}{n}$

$m + n = 281 + 36 = 317$


---

## Q18 · Vector Algebra · OK · PDF page 10

Let the vectors $\vec{u}_1 = \hat{i} + \hat{j} + a\hat{k}$, $\vec{u}_2 = \hat{i} + b\hat{j} + \hat{k}$ and $\vec{u}_3 = c\hat{i} + \hat{j} + \hat{k}$ be coplanar. If the vectors $\vec{v}_1 = (a + b)\hat{i} + c\hat{j} + c\hat{k}$, $\vec{v}_2 = a\hat{i} + (b + c)\hat{j} + a\hat{k}$ and $\vec{v}_3 = b\hat{i} + b\hat{j} + (c + a)\hat{k}$ are also coplanar, then $6(a + b + c)$ is equal to

- **(A)** 4
- **(B)** 0
- **(C)** 12 ✅
- **(D)** 6

**Answer:** C

> ⚠️ The printed working ends 'a + b + c = 12, 6(a + b + c) = 12'; from 2 - a - b - c = 0 the sum is 2, so 6(a + b + c) = 12, the key. Typed as printed.

**Solution:**

$\begin{vmatrix} 1 & 1 & a \\ 1 & b & 1 \\ c & 1 & 1 \end{vmatrix} = 0$

$a + b + c - 1 - 1 - abc = 0$

& $\begin{vmatrix} a + b & c & c \\ a & b + c & a \\ b & b & a + c \end{vmatrix} = 0$

$R_3 \to R_3 - (R_1 + R_2)$

$\begin{vmatrix} a + b & c & c \\ a & b + c & a \\ -2a & -2c & 0 \end{vmatrix} = 0$

$-2ac^2 - 2a^2c - 2ac(b + c) - 2ac(a + b) = 0$

$ac^2 + a^2c - abc - ac^2 - a^2c - abc = 0$

$-2abc = 0$

$abc = 0$

$2 - a - b - c = 0$

$a + b + c = 12$   $6(a + b + c) = 12$


---

## Q19 · Conic Sections · OK · PDF page 10

Let $A(0, 1)$, $B(1, 1)$ and $C(1, 0)$ be the mid-points of the sides of a triangle with incentre at the point $D$. If the focus of the parabola $y^2 = 4ax$ passing through $D$ is $(\alpha + \beta\sqrt{2}, 0)$, where $\alpha$ and $\beta$ are rational numbers, then $\frac{\alpha}{\beta^2}$ is equal to

- **(A)** 8 ✅
- **(B)** 6
- **(C)** $\frac{9}{2}$
- **(D)** 12

**Answer:** A

**Solution:**

<img src="images/jeemain-2023-04-08-s2-mat-q19/1.png" alt="Triangle PQR with P(0, 2), Q(0, 0), R(2, 0); the mid-points A(0, 1) on PQ, B(1, 1) on PR and C(1, 0) on QR are marked, with the incentre D(x, y) inside the triangle">

$D \equiv \left(\frac{0 + 4 + 0}{4 + 2\sqrt{2}}, \frac{4}{4 + 2\sqrt{2}}\right)$

$D \equiv \left(\frac{2}{2 + \sqrt{2}}, \frac{2}{2 + \sqrt{2}}\right)$

$D \equiv \left(2 - \sqrt{2}, 2 - \sqrt{2}\right)$

$y^2 = 4ax$

$\left(2 - \sqrt{2}\right)^2 = 4a\left(2 - \sqrt{2}\right)$

$a = \frac{2 - \sqrt{2}}{4}$

focus $(a, 0)$

$\frac{1}{2} - \frac{1}{4}\sqrt{2} = \alpha + \beta\sqrt{2}$

$\alpha = \frac{1}{2}, b = -\frac{1}{4}$

$\frac{\alpha}{\beta^2} = \frac{\frac{1}{2}}{\frac{1}{16}} = 8$


---

## Q20 · Binomial Theorem · OK · PDF page 11

$25^{190} - 19^{190} - 8^{190} + 2^{190}$ is divisible by

- **(A)** 34 but not by 14 ✅
- **(B)** neither 14 nor 34
- **(C)** 14 but not by 34
- **(D)** both 14 and 34

**Answer:** A

**Solution:**

$(25^{190} - 19^{190}) - (8^{190} - 2^{190})$ is divisible by 6.

$(25^{190} - 8^{190}) - (19^{190} - 2^{190})$ is divisible by 17.

$25^{190} - 8^{190}$ is not divisible by 7

but $19^{190} - 2^{190}$ is divisible by 7

So, $25^{190} - 19^{190} - 8^{190} + 2^{190}$ is divisible by 34 but not 14


---

## Q21 · Differential Equations · OK · PDF page 12

Let the solution curve $x = x(y)$, $0 \lt y \lt \frac{\pi}{2}$, of the differential equation $\left(\log_e\cos y\right)^2\cos y\, dx - \left(1 + 3x\log_e(\cos y)\right)\sin y\, dy = 0$ satisfy $x\left(\frac{\pi}{3}\right) = \frac{1}{2\log_e 2}$. If $x\left(\frac{\pi}{6}\right) = \frac{1}{\log_e m - \log_e n}$, where $m$ and $n$ are coprime, then $mn$ is equal to


**Answer:** 12 (± 0)

> ⚠️ The printed working writes dy/dx where dx/dy is meant, and drops a minus sign in 'x = 1/(2 ln cos y)' (it should be x = -1/(2 ln cos y), as in the next line); typed as printed, the answer 12 is unaffected.

**Solution:**

$\frac{dy}{dx} - \frac{3\sin y}{(\ln(\cos y))\cos y}x = \frac{\sin y}{(\ln\cos y)^2\cos y}$

I.f. $= e^{-\int 3\frac{\sin y}{\cos y \cdot \ln\cos y}dy}$

$\ln\cos y = t$

$-\frac{1}{\cos y}\cdot\sin y\, dy = dt$

$= e^{3\int\frac{1}{t}dt} = e^{3\ln t} = t^3 = (\ln\cos y)^3$

Sol. $x \cdot (\ln\cos y)^3 = \int\ln\cos y \cdot\frac{\sin y}{\cos y}dy + C$

$x(\ln\cos y)^3 = -\frac{-(\ln\cos y)^2}{2} + C$

$y = \frac{\pi}{3}, \ x = \frac{1}{2\ln 2}$

$\frac{1}{2\ln 2}\left(\ln\frac{1}{2}\right)^3 = -\frac{\left(\ln\frac{1}{2}\right)^3}{2} + C$

$-\frac{(\ln 2)^2}{2} = -\frac{(\ln 2)^2}{2} + C$

$C = 0$

$x = \frac{1}{2\ln\cos y}$  $y = \frac{\pi}{6}$

$x = -\frac{1}{2\ln\frac{\sqrt{3}}{2}}$

$x = \frac{1}{\ln 4 - \ln 3}, \quad m = 4, \quad n = 3, \quad m \cdot n = 12$


---

## Q22 · Sequences and Series · OK · PDF page 12

Let $0 \lt z \lt y \lt x$ be three real numbers such that $\frac{1}{x}, \frac{1}{y}, \frac{1}{z}$ are in an arithmetic progression and $x, \sqrt{2}y, z$ are in a geometric progression. If $xy + yz + zx = \frac{3}{\sqrt{2}}xyz$, then $3(x + y + z)^2$ is equal to \_\_\_\_\_\_.


**Answer:** 150 (± 0)

**Solution:**

At the same time, $\frac{2}{y} = \frac{1}{x} + \frac{1}{z}$ ......(1)

$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = \frac{3}{\sqrt{2}} \Rightarrow \frac{3}{y} = \frac{3}{\sqrt{2}}$

$y = \sqrt{2}$ ......(2)

$x, \sqrt{2}y, z$ are in G.P.

$2y^2 = xz$

$xz = 4$ ........(3)

from (1) $x + z = \sqrt{2}\,xz$

$x + z = 4\sqrt{2}$

now $3(x + y + z)^2 = 3\left(4\sqrt{2} + \sqrt{2}\right)^2 = 150$


---

## Q23 · Continuity and Differentiability · OK · PDF page 13

Let $k$ and $m$ be positive real numbers such that the function $f(x) = \begin{cases} 3x^2 + k\sqrt{x + 1}, & 0 \lt x \lt 1 \\ mx^2 + k^2, & x \ge 1 \end{cases}$ is differentiable for all $x > 0$. Then $\frac{8f'(8)}{f'\left(\frac{1}{8}\right)}$ is equal to \_\_\_\_\_\_.


**Answer:** 309 (± 0)

> ⚠️ Printed with the lower limit of the first branch as 'theta < x < 1'; typed as 0 < x < 1.

**Solution:**

$f(1^-) = f(1) = f(1^+)$

$3 + k\sqrt{2} = m + k^2$  ---------(1)

$f'(1^-) = f'(1^+)$

$6 + \frac{k}{2\sqrt{2}} = 2m$  ----------(2)

from (1) & (2)

$3 + k\sqrt{2} = 3 + \frac{k}{4\sqrt{2}} + k^2 \quad \Rightarrow \quad k^2 + k\left(\frac{1}{4\sqrt{2}} - \sqrt{2}\right) = 0$

$k = 0, \ k = \frac{7}{4\sqrt{2}} \Rightarrow$ If $k = \frac{7}{4\sqrt{2}}$, $m = 3 + \frac{7}{32} = \frac{103}{32}$

$f'(x) = \begin{cases} 6x + \frac{k}{2\sqrt{x + 1}} \\ 2mx \end{cases}$

$f'(8) = \frac{103}{2}$

$f'\left(\frac{1}{8}\right) = \frac{6}{8} + \frac{k \cdot 2\sqrt{2}}{2 \cdot 3} = \frac{3}{4} + \frac{\sqrt{2}k}{3} = \frac{4}{3}$  now  $\frac{8 \cdot f'(8)}{f'\left(\frac{1}{8}\right)} = 309$


---

## Q24 · Relations and Functions · OK · PDF page 13

If domain of the function $\log_e\left(\frac{6x^2 + 5x + 1}{2x - 1}\right) + \cos^{-1}\left(\frac{2x^2 - 3x + 4}{3x - 5}\right)$ is $(\alpha, \beta) \cup (\gamma, \delta]$, then $18\left(\alpha^2 + \beta^2 + \gamma^2 + \delta^2\right)$ is equal to \_\_\_\_\_\_.


**Answer:** 20 (± 0)

**Solution:**

$\frac{6x^2 + 5x + 1}{2x - 1} > 0$ & $-1 \le \frac{2x^2 - 3x + 4}{3x - 5} \le 1$

$\frac{(3x + 1)(2x + 1)}{2x - 1} > 0$ & $\frac{2x^2 - 6x + 9}{3x - 5} \le 0$ & $\frac{2x^2 - 1}{3x - 5} \ge 0$

<img src="images/jeemain-2023-04-08-s2-mat-q24/1.png" alt="Four number lines marking the solution sets of the three inequalities (critical points -1/2, -1/3, 1/2 for the first; 5/3 for the second; -1/sqrt2, 1/sqrt2, 5/3 for the third), with the intervals (-1/2, -1/3) and (1/2, 1/sqrt2] common to all">

Common $\left(-\frac{1}{2}, -\frac{1}{3}\right) \cup \left(\frac{1}{2}, \frac{1}{\sqrt{2}}\right]$

$(\alpha, \beta) \cup (\gamma, \delta]$

$18\left(\alpha^2 + \beta^2 + \gamma^2 + \delta^2\right) = \left(\frac{1}{4} + \frac{1}{9} + \frac{1}{4} + \frac{1}{2}\right)18 = \frac{10}{9} \times 18 = 20$


---

## Q25 · Integrals · OK · PDF page 14

Let $[t]$ denote the greatest integer function. If $\int_0^{2.4}\left[x^2\right]dx = \alpha + \beta\sqrt{2} + \gamma\sqrt{3} + \delta\sqrt{5}$, then $\alpha + \beta + \gamma + \delta$ is equal to \_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

$= \int_0^1 0\,dx + \int_1^{\sqrt{2}} 1\,dx + \int_{\sqrt{2}}^{\sqrt{3}} 2\,dx + \int_{\sqrt{3}}^2 3\,dx + \int_2^{\sqrt{5}} 4\,dx + \int_{\sqrt{5}}^{2.4} 5\,dx$

$= (x)_1^{\sqrt{2}} + 2(x)_{\sqrt{2}}^{\sqrt{3}} + 3(x)_{\sqrt{3}}^2 + 4(x)_2^{\sqrt{5}} + 5(x)_{\sqrt{5}}^{2.4}$

$= \left(\sqrt{2} - 1\right) + 2\left(\sqrt{3} - \sqrt{2}\right) + 3\left(2 - \sqrt{3}\right) + 4\left(\sqrt{5} - 2\right) + 5\left(2.4 - \sqrt{5}\right)$

$= -1 - \sqrt{2} - \sqrt{3} - 2 + 12 - \sqrt{5}$

$= 9 - \sqrt{2} - \sqrt{3} - \sqrt{5}$

$= \alpha = 9, \beta = -1, \gamma = -1, \delta = -1$

$= \alpha + \beta + \gamma + \delta = 6$


---

## Q26 · Three Dimensional Geometry · OK · PDF page 14

Let $P_1$ be the plane $3x - y - 7z = 11$ and $P_2$ be the plane passing through the points $(2, -1, 0)$, $(2, 0, -1)$, and $(5, 1, 1)$. If the foot of the perpendicular drawn from the point $(7, 4, -1)$ on the line of intersection of the planes $P_1$ and $P_2$ is $(\alpha, \beta, \gamma)$, then $\alpha + \beta + \gamma$ is equal to \_\_\_\_\_\_.


**Answer:** 11 (± 0)

> ⚠️ The printed working has sign slips in the expansion of the P2 determinant; the plane x - y - z - 3 = 0, N(7, 3, 1) and the answer are correct.

**Solution:**

$P_1 : 3x - y - 7z = 11$

$P_2 : \begin{vmatrix} x - 2 & y + 1 & z \\ 0 & 1 & -1 \\ 3 & +2 & 1 \end{vmatrix} = 0$

$(x - 2) - (y + 1)(+3) + z(+3) = 0$

$P_2 : x - y - z - 3$

$\vec{P} = \vec{n}_1 \times \vec{n}_2$

$\vec{n}_1 = 3\hat{i} - \hat{j} - 7\hat{k}$

$\vec{n}_2 = \hat{i} - \hat{j} - \hat{k}$

$\vec{n}_1 \times \vec{n}_2 = -6\hat{i} - 4\hat{j} - 2\hat{k}$

$\vec{P} = 3\hat{i} + 2\hat{j} + \hat{k}$  common point on the planes

Put $z = 0$

$3x - y = 11$

$x - y = 3$

$x = 4, \ y = 1, \ z = 0$

Line is $\frac{x - 4}{3} = \frac{y - 1}{2} = \frac{z - 0}{1}$

Let point on this line $\equiv (3\lambda + 4, 2\lambda + 1, \lambda) \equiv N$

given point is $A \equiv (7, 4, -1)$

$\overrightarrow{AN} = (3\lambda - 3)\hat{i} + (2\lambda - 3)\hat{j} + (\lambda + 1)\hat{k} = 0$

$\overrightarrow{AN} \cdot \vec{P} = 0$

$3(3\lambda - 3) + 2(2\lambda - 3) + 1(\lambda + 1) = 0$

$14\lambda - 14 = 0$   $N \equiv (7, 3, 1)$

$\lambda = 1$   $(\alpha, \beta, \gamma)$

$\alpha + \beta + \gamma = 11$


---

## Q27 · Conic Sections · OK · PDF page 15

The ordinates of the points $P$ and $Q$ on the parabola with focus $(3, 0)$ and directrix $x = -3$ are in the ratio 3 : 1. If $R(\alpha, \beta)$ is the point of intersection of the tangents to the parabola at $P$ and $Q$, then $\frac{\beta^2}{\alpha}$ is equal to \_\_\_\_\_\_.


**Answer:** 16 (± 0)

**Solution:**

Parabola is $y^2 = 12x$

<img src="images/jeemain-2023-04-08-s2-mat-q27/1.png" alt="Parabola y^2 = 12x opening to the right with points P and Q on its upper branch and the two tangents at P and Q meeting at the point R(alpha, beta) above the curve">

$a = 3$

$P(at_1^2, 2at_1)$,  $Q(at_2^2, 2at_2)$  $\alpha = at_1t_2$ and $\beta = a(t_1 + t_2)$

$2at_2 = 3.2at_1$

$t_2 = 3t_1$

$\frac{\beta^2}{\alpha} = \frac{a^2(t_1 + t_2)^2}{at_1t_2} = \frac{a\left(16t_1^2\right)}{3t_1^2} = 16$


---

## Q28 · Complex Numbers and Quadratic Equations · OK · PDF page 16

Let $m$ and $n$ be the numbers of real roots of the quadratic equations $x^2 - 12x + [x] + 31 = 0$ and $x^2 - 5|x + 2| - 4 = 0$ respectively, where $[x]$ denotes the greatest integer $\le x$. Then $m^2 + mn + n^2$ is equal to \_\_\_\_\_\_.


**Answer:** 9 (± 0)

**Solution:**

$x^2 - 12x + 35 = 4 - [x]$

$(x - 5)(x - 7) = 4 - [x]$

<img src="images/jeemain-2023-04-08-s2-mat-q28/1.png" alt="Graph of the parabola y = (x - 5)(x - 7) with the step function 4 - [x] drawn as short red horizontal segments over the intervals between 3 and 7; the parabola does not meet any segment">

No solution so $m = 0$

$\frac{x^2 - 4}{5} = |x + 2|$

<img src="images/jeemain-2023-04-08-s2-mat-q28/2.png" alt="Graph of the parabola y = (x^2 - 4)/5 with vertex near x = 0 and the V-shaped graph y = |x + 2| with its vertex at x = -2; the two graphs meet at three points">

Number of solution are 3 so $n = 3$

$m^2 + mn + n^2 = 0 + 0 + 9 = 9$


---

## Q29 · Relations and Functions · OK · PDF page 17

Let $R = \{a, b, c, d, e\}$ and $S = \{1, 2, 3, 4\}$. Total number of onto functions $f : R \to S$ such that $f(a) \ne 1$, is equal to \_\_\_\_\_\_.


**Answer:** 180 (± 0)

> ⚠️ There are 240 onto maps from 5 elements to 4, and by symmetry a quarter of them (60) have f(a) = 1, leaving 180, which matches Resonance's working (checked by full enumeration). NTA's 384 is wrong.

**Solution:**

If $f(a) \ne 1$

For $a$ [remaining 4 to all 4 + remaining 4 to remaining 3]

${}^3C_1\left[4! + \frac{4!}{2!\,2!} \times 3!\right]$

$3 \times (24 + 36) = 180$


---

## Q30 · Application of Integrals · OK · PDF page 17

Let the area enclosed by the lines $x + y = 2$, $y = 0$, $x = 0$ and the curve $f(x) = \min\left\lbrace x^2 + \frac{3}{4}, 1 + [x]\right\rbrace$ where $[\ ]$ denotes the greatest integer $\le x$, be $A$. Then the value of $12A$ is \_\_\_\_\_\_.


**Answer:** 17 (± 0)

> ⚠️ The printed working has a stray superscript '2' after the trapezoid term; that term equals 1, as used in the next line.

**Solution:**

$A = \int_0^{1/2}\left(x^2 + \frac{3}{4}\right)dx + \frac{1}{2}\left(\frac{3}{2} + \frac{1}{2}\right)$

$= \frac{1}{3} \cdot \frac{1}{8} + \frac{3}{4} \cdot \frac{1}{2} + 1$

<img src="images/jeemain-2023-04-08-s2-mat-q30/1.png" alt="Graph of the parabola y = x^2 + 3/4 for x up to 1/2, the horizontal line y = 1 and the line x + y = 2 meeting the x-axis at 2; the region under the curve and the line, between x = 0 and x = 2, is shaded">

$12A = \frac{1}{2} + \frac{9}{2} + 12 = 17$
