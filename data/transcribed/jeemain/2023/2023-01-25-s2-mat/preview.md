# 25 Jan 2023 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-01-25-s2/resonance_Mathematics_v1.pdf`


---

## Q61 · Integrals · OK · PDF page 2

The integral $16\int_1^2 \frac{dx}{x^3(x^2 + 2)^2}$ is equal to

- **(A)** $\frac{11}{6} - \log_e 4$ ✅
- **(B)** $\frac{11}{12} + \log_e 4$
- **(C)** $\frac{11}{6} + \log_e 4$
- **(D)** $\frac{11}{12} - \log_e 4$

**Answer:** A

**Solution:**

$\int_1^2 \frac{dx}{x^3 x^4\left(1 + \frac{2}{x^2}\right)^2}$

Let $1 + \frac{2}{x^2} = t \Rightarrow \frac{-4}{x^3}dx = dt$

$I = \frac{-1}{4}\int_3^{3/2} \left(\frac{t - 1}{2}\right)^2 \frac{dt}{t^2} = -\frac{1}{16}\int_3^{3/2} \frac{t^2 - 2t + 1}{t^2}dt$

$= \frac{-1}{16}\int_3^{3/2} \left(1 - \frac{2}{t} + \frac{1}{t^2}\right)dt$

$= \frac{-1}{16}\left(t - 2\ln|t| - \frac{1}{t}\right)_3^{3/2}$

$= \frac{-1}{16}\left(\frac{3}{2} - 2\ln\frac{3}{2} - \frac{2}{3}\right) - \left(3 - 2\ln 2 - \frac{1}{3}\right)$

$= \frac{-1}{16}\left(2\left(\ln 2 - \ln\frac{3}{2}\right) - \frac{3}{2} - \frac{1}{3}\right)$

$= \frac{-1}{16}\left(2\ln 3 - \frac{11}{6}\right) = \frac{-1}{16}\left(\ln 4 - \frac{11}{6}\right) = \frac{11 - 6\ln 4}{16 \times 6}$

$\frac{11 - 6\ln 4}{96}$


---

## Q62 · Binomial Theorem · OK · PDF page 2

$\sum_{k=0}^{6} {}^{51-k}C_3$ is equal to

- **(A)** ${}^{51}C_3 - {}^{45}C_3$
- **(B)** ${}^{52}C_4 - {}^{45}C_4$ ✅
- **(C)** ${}^{52}C_3 - {}^{45}C_3$
- **(D)** ${}^{51}C_4 - {}^{45}C_4$

**Answer:** B

**Solution:**

${}^{51}C_3 + {}^{50}C_3 + \cdots + {}^{45}C_3$

$\Rightarrow {}^{45}C_4 + {}^{45}C_3 + {}^{46}C_3 + \cdots + {}^{51}C_3 - {}^{45}C_4$

$\Rightarrow {}^{46}C_4 + {}^{46}C_3 + \cdots$

$= {}^{51}C_4 + {}^{51}C_3 - {}^{45}C_4 = {}^{52}C_4 - {}^{45}C_4$


---

## Q63 · Matrices · OK · PDF page 3

Let A, B, C be $3 \times 3$ matrices such that A is symmetric and B and C are skew-symmetric.

Consider the statements

$(S_1)$ $A^{13}B^{26} - B^{26}A^{13}$ is symmetric

$(S_2)$ $A^{26}C^{13} - C^{13}A^{26}$ is symmetric

Then,

- **(A)** Only $S_1$ is true
- **(B)** Both $S_1$ and $S_2$ are false
- **(C)** Both $S_1$ and $S_2$ are true
- **(D)** Only $S_2$ is true ✅

**Answer:** D

**Solution:**

$S_1 : (A^{13}B^{26} - B^{26}A^{13})^T = (A^{13}B^{26})^T - (B^{26}A^{13})^T$

$\Rightarrow (B^{26})^T(A^{13})^T - (A^{13})^T(B^{26})^T$

$\Rightarrow (B^T)^{26}(A^T)^{13} - (A^T)^{13}(B^T)^{26}$

$\Rightarrow (-B)^{26}A^{13} - A^{13}(-B)^{26}$

$\Rightarrow -(A^{13}B^{26} - B^{26}A^{13})$ so skew symmetric

$S_2 : (A^{26}C^{13} - C^{13}A^{26})^T$

$= (C^T)^{13}(A^T)^{26} - (A^T)^{26}(C^T)^{13}$

$= -C^{13}A^{26} + A^{26} \cdot C^{13}$

So, symmetric matrix

Hence $S_2$ is true and $S_1$ is false


---

## Q64 · Relations and Functions · OK · PDF page 3

The number of functions $f : \lbrace 1, 2, 3, 4\rbrace \rightarrow \lbrace a \in \mathbb{Z} : |a| \le 8\rbrace$ satisfying $f(n) + \frac{1}{n}f(n + 1) = 1$, $\forall n \in \lbrace 1, 2, 3\rbrace$ is

- **(A)** 2 ✅
- **(B)** 1
- **(C)** 4
- **(D)** 3

**Answer:** A

**Solution:**

$nf(n) + f(n + 1) = n$

$f(1) + f(2) = 1$

$2f(2) + f(3) = 2$

$3f(3) + f(4) = 3$

$2(1 - f(1)) + f(3) = 2$

$f(3) = 2f(1)$

$3 \cdot 2f(1) + f(4) = 3$

$f(4) = 3 - 6f(1)$

$-8 \le f(4) \le 8$

$-8 \le 3 - 6f(1) \le 8$

$-11 \le -6f(1) \le 5$

$-\frac{5}{6} \le f(1) \le \frac{11}{6}$

$f(1) = 0, 1$

C-I : $f(1) = 0 \Rightarrow f(2) = 1$

$f(3) = 0$, $f(4) = 3$

C-II : $f(1) = 1 \Rightarrow f(2) = 0$

$\Rightarrow f(3) = 2$, $f(4) = -3$

so '2' such functions.


---

## Q65 · Vector Algebra · OK · PDF page 4

If the four points, whose position vectors are $3\hat{i} - 4\hat{j} + 2\hat{k}$, $\hat{i} + 2\hat{j} - \hat{k}$, $-2\hat{i} - \hat{j} + 3\hat{k}$ and $5\hat{i} - 2\alpha\hat{j} + 4\hat{k}$ are coplanar, then $\alpha$ is equal to

- **(A)** $\frac{107}{17}$
- **(B)** $\frac{73}{17}$ ✅
- **(C)** $-\frac{73}{17}$
- **(D)** $-\frac{107}{17}$

**Answer:** B

**Solution:**

$\begin{vmatrix} 3 - 5 & -4 + 2\alpha & 2 - 4 \\ 3 - 1 & -4 - 2 & 2 + 1 \\ 3 + 2 & -4 + 1 & 2 - 3 \end{vmatrix} = \begin{vmatrix} -2 & 2\alpha - 4 & -2 \\ 2 & -6 & 3 \\ 5 & -3 & -1 \end{vmatrix} = 0$

$\begin{vmatrix} 0 & 2\alpha - 4 & -2 \\ -1 & -6 & 3 \\ 6 & -3 & -1 \end{vmatrix} = 0 \Rightarrow -(2\alpha - 4)(1 - 18) - 2(3 + 36) = 0$

$(\alpha - 2)(-17) + 39 = 0$

$\alpha - 2 = \frac{39}{17} \Rightarrow \alpha = 2 + \frac{39}{17} = \frac{34 + 39}{17}$

$\alpha = \frac{73}{17}$


---

## Q66 · Sequences and Series · OK · PDF page 4

Let $f(x) = 2x^n + \lambda$, $\lambda \in \mathbb{R}$, $n \in \mathbb{N}$ and $f(4) = 133$, $f(5) = 255$. Then the sum of all the positive integer divisors of $(f(3) - f(2))$ is

- **(A)** 59
- **(B)** 60 ✅
- **(C)** 61
- **(D)** 58

**Answer:** B

**Solution:**

$f(4) = 2(4^n) + \lambda = 133$; $f(5) = 2(5^n) + \lambda = 255$

$f(5) - f(4) = 2(5^n - 4^n) = 122$

$\Rightarrow 5^n - 4^n = 61$

$\Rightarrow n = 3$

$\Rightarrow \lambda = 5$

$\Rightarrow f(3) - f(2) = 2(3^3 - 2^3) = 2(27 - 8)$

$= 2(19) = 38 = 2^1 \cdot 19^1$

Hence sum of all positive integer divisors of 38 is $(2^0 + 2^1)(19^0 + 19^1) = 60$


---

## Q67 · Sets · OK · PDF page 4

Let $\Delta, \nabla \in \lbrace\wedge, \vee\rbrace$ be such that $(p \rightarrow q)\ \Delta\ (p\ \nabla\ q)$ is a tautology. Then

- **(A)** $\Delta = \wedge, \nabla = \wedge$
- **(B)** $\Delta = \vee, \nabla = \vee$ ✅
- **(C)** $\Delta = \vee, \nabla = \wedge$
- **(D)** $\Delta = \wedge, \nabla = \vee$

**Answer:** B

**Solution:**

If $\Delta = \nabla = \vee$

$\Rightarrow (p \rightarrow q) \vee (p \vee q)$

$\Rightarrow ((\sim p \vee q) \vee p) \vee q$

$\Rightarrow ((\sim p \vee p) \vee q) \vee q$

$\Rightarrow (t \vee q) \vee q = t \vee q = t$


---

## Q68 · Conic Sections · OK · PDF page 5

The equations of two sides of a variable triangle are $x = 0$ and $y = 3$, and its third side is a tangent to the parabola $y^2 = 6x$. The locus of its circumcentre is:

- **(A)** $4y^2 - 18y + 3x + 18 = 0$ ✅
- **(B)** $4y^2 - 18y - 3x + 18 = 0$
- **(C)** $4y^2 + 18y + 3x + 18 = 0$
- **(D)** $4y^2 - 18y - 3x - 18 = 0$

**Answer:** A

**Solution:**

AC $\rightarrow$ $T = 0 \Rightarrow yt = x + \frac{3}{2}t^2$

$A \rightarrow \left(0, \frac{3}{2}t\right)$, $C \rightarrow \left(3t - \frac{3}{2}t^2, 3\right)$

Circum-centre of $\triangle ABC$ is mid point of AC so $2h = 3t - \frac{3}{2}t^2$, $2k = \frac{3}{2}t + 3$

eliminating t $\Rightarrow 4y^2 - 18y + 3x + 18 = 0$

<img src="images/jeemain-2023-01-25-s2-mat-q68/1.png" alt="Parabola y^2 = 6x with a tangent meeting x = 0 at A and y = 3 at C, B = (0, 3), the tangent touching the parabola at (3t^2/2, 3t)">


---

## Q69 · Application of Integrals · OK · PDF page 5

Let T and C respectively be the transverse and conjugate axes of the hyperbola $16x^2 - y^2 + 64x + 4y + 44 = 0$. Then the area of the region above the parabola $x^2 = y + 4$, below the transverse axis T and on the right of the conjugate axis C is:

- **(A)** $4\sqrt{6} + \frac{44}{3}$
- **(B)** $4\sqrt{6} - \frac{28}{3}$
- **(C)** $4\sqrt{6} + \frac{28}{3}$ ✅
- **(D)** $4\sqrt{6} - \frac{44}{3}$

**Answer:** C

**Solution:**

$16(x^2 + 4x) - (y^2 - 4y) + 44 = 0$

$16(x + 2)^2 - 64 - (y - 2)^2 + 4 + 44 = 0$

$16(x + 2)^2 - (y - 2)^2 = 16$

$\int_{-2}^{\sqrt{6}} \left\lbrace 2 - (x^2 - 4)\right\rbrace dx = \int_{-2}^{\sqrt{6}} (6 - x^2)dx$

$6(\sqrt{6} + 2) - \frac{1}{3}\left\lbrace 6\sqrt{6} + 8\right\rbrace = 4\sqrt{6} + \frac{28}{3}$

<img src="images/jeemain-2023-01-25-s2-mat-q69/1.png" alt="Parabola x^2 = y + 4 with the lines y = 2 and x = -2, meeting the parabola at (sqrt 6, 2)">


---

## Q70 · Permutations and Combinations · OK · PDF page 6

The number of numbers, strictly between 5000 and 10000 can be formed using the digits 1, 3, 5, 7, 9 without repetition, is

- **(A)** 72 ✅
- **(B)** 120
- **(C)** 6
- **(D)** 12

**Answer:** A

**Solution:**

Digit in thousand place must be 5, 7 or 9.

= 3 ways

Now Total numbers between 5000 to 10000 are $= 3 \times 4 \times 3 \times 2 = 72$


---

## Q71 · Three Dimensional Geometry · OK · PDF page 6

The shortest distance between the lines $x + 1 = 2y = -12z$ and $x = y + 2 = 6z - 6$ is

- **(A)** $\frac{3}{2}$
- **(B)** 3
- **(C)** 2 ✅
- **(D)** $\frac{5}{2}$

**Answer:** C

**Solution:**

$\frac{x + 1}{12} = \frac{y}{6} = \frac{z}{-1}$ &amp; $\frac{x}{6} = \frac{y + 2}{6} = \frac{z - 1}{1}$

$\vec{n} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 12 & 6 & -1 \\ 6 & 6 & 1 \end{vmatrix} = \hat{i}(12) - \hat{j}(12 + 6) + \hat{k}(12 \times 6 - 6 \times 6)$

$= 2\hat{i} - 3\hat{j} + 6\hat{k}$

$S.D = \left|(\hat{i} - 2\hat{j} + \hat{k}) \cdot \frac{(2\hat{i} - 3\hat{j} + 6\hat{k})}{\sqrt{4 + 9 + 36}}\right| = \frac{2 + 6 + 6}{7} = 2$


---

## Q72 · Complex Numbers and Quadratic Equations · OK · PDF page 6

Let z be a complex number such that $\left|\frac{z - 2i}{z + i}\right| = 2$, $z \ne -i$. Then z lies on the circle of radius 2 and centre

- **(A)** $(2, 0)$
- **(B)** $(0, 2)$
- **(C)** $(0, 0)$
- **(D)** $(0, -2)$ ✅

**Answer:** D

**Solution:**

$\left|\frac{x + iy - 2i}{x + iy + i}\right| = 2 \Rightarrow \frac{x^2 + (y - 2)^2}{x^2 + (y + 1)^2} = 4$

$\Rightarrow x^2 + y^2 - 4y + 4 = 4x^2 + 4y^2 + 8y + 4$

$\Rightarrow 3x^2 + 3y^2 + 12y = 0$

$x^2 + y^2 + 4y = 0$

Centre $= (0, -2)$


---

## Q73 · Continuity and Differentiability · BONUS · PDF page 7

If the function $f(x) = \begin{cases} (1 + |\cos x|)\dfrac{\lambda}{|\cos x|}, & 0 \lt x \lt \dfrac{\pi}{2}  \mu, & x = \dfrac{\pi}{2}  \dfrac{\cot 6x}{e^{\cot 4x}}, & \dfrac{\pi}{2} \lt x \lt \pi \end{cases}$

is continuous at $x = \frac{\pi}{2}$, then $9\lambda + 6\log_e \mu + \mu^6 - e^{6\lambda}$ is equal to

- **(A)** $2e^4 + 8$ ✅
- **(B)** 11 ✅
- **(C)** 8 ✅
- **(D)** 10 ✅

**Answer:** A, B, C, D

> ⚠️ The printed question is garbled: in the first branch the exponent $\lambda/|\cos x|$ is typeset as a fraction beside (1 + |cos x|) instead of as a power, and the third branch $\cot 6x / e^{\cot 4x}$ is worked in the solution as $e^{\cot 6x/\cot 4x}$. Resonance marks it Bonus (while giving option 4, value 10). Printed as is.

**Solution:**

Bonus. Since the function must be

$f(x) = \begin{cases} (1 + |\cos x|)^{\frac{\lambda}{|\cos x|}}, & 0 \lt x \lt \dfrac{\pi}{2}  \mu, & x = \dfrac{\pi}{2}  \dfrac{\cot 6x}{e^{\cot 4x}}, & \dfrac{\pi}{2} \lt x \lt \pi \end{cases}$

$f\left(\frac{\pi}{2}^+\right) = \lim_{x \to \frac{\pi}{2}^+} e^{\frac{\cot 6x}{\cot 4x}} = \lim_{x \to \frac{\pi}{2}^+} e^{\frac{\sin 4x}{\sin 6x} \cdot \frac{\cos 6x}{\cos 4x}}$

$= \lim_{x \to \frac{\pi}{2}^+} e^{-\frac{4\cos 4x}{6\cos 6x}} = e^{\frac{2}{3}}$

LHL $f\left(\frac{\pi}{2}^-\right) = \lim_{x \to \frac{\pi}{2}^-} (1 + |\cos x|)^{\frac{\lambda}{|\cos x|}} = e^{\lambda} \Rightarrow \lambda = \frac{2}{3}$, $\mu = e^{\frac{2}{3}}$

So, $9\lambda + 6\ln\mu + \mu^6 - e^{6\lambda}$

$= 9\left(\frac{2}{3}\right) + 6\left(\frac{2}{3}\right) + e^4 - e^4 = 6 + 4 = 10$


---

## Q74 · Matrices · OK · PDF page 7

Let $A = \begin{bmatrix} \frac{1}{\sqrt{10}} & \frac{3}{\sqrt{10}} \\ \frac{-3}{\sqrt{10}} & \frac{1}{\sqrt{10}} \end{bmatrix}$ and $B = \begin{bmatrix} 1 & -i \\ 0 & 1 \end{bmatrix}$, where $i = \sqrt{-1}$.

If $M = A^T B A$, then the inverse of the matrix $AM^{2023}A^T$ is

- **(A)** $\begin{bmatrix} 1 & -2023i \\ 0 & 1 \end{bmatrix}$
- **(B)** $\begin{bmatrix} 1 & 0 \\ 2023i & 1 \end{bmatrix}$
- **(C)** $\begin{bmatrix} 1 & 2023i \\ 0 & 1 \end{bmatrix}$ ✅
- **(D)** $\begin{bmatrix} 1 & 0 \\ 2023i & 1 \end{bmatrix}$

**Answer:** C

**Solution:**

$AA^T = \begin{bmatrix} \frac{1}{\sqrt{10}} & \frac{3}{\sqrt{10}} \\ \frac{-3}{\sqrt{10}} & \frac{1}{\sqrt{10}} \end{bmatrix}\begin{bmatrix} \frac{1}{\sqrt{10}} & \frac{-3}{\sqrt{10}} \\ \frac{3}{\sqrt{10}} & \frac{1}{\sqrt{10}} \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$

$M^2 = (A^TBA)(A^TBA)$

$= A^TB(AA^T)BA$

$= A^TBIBA = A^TB^2A$

Similarly $M^{2023} = A^TB^{2023}A$

$\because B^2 = \begin{bmatrix} 1 & -i \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & -i \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & -2i \\ 0 & 1 \end{bmatrix}$

$B^3 = \begin{bmatrix} 1 & -2i \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & -i \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & -3i \\ 0 & 1 \end{bmatrix} \Rightarrow B^{2023} = \begin{bmatrix} 1 & -2023i \\ 0 & 1 \end{bmatrix}$

$\because M^{2023} = A^TB^{2023}A$

$AM^{2023}A^T = A(A^TB^{2023}A)A^T$

$= B^{2023} = \begin{bmatrix} 1 & -2023i \\ 0 & 1 \end{bmatrix}$

hence $(B^{2023})^{-1} = \begin{bmatrix} 1 & 2023i \\ 0 & 1 \end{bmatrix}$


---

## Q75 · Three Dimensional Geometry · OK · PDF page 8

The foot of perpendicular of the point $(2, 0, 5)$ on the line $\frac{x + 1}{2} = \frac{y - 1}{5} = \frac{z + 1}{-1}$ is $(\alpha, \beta, \gamma)$. Then which of the following is NOT correct ?

- **(A)** $\frac{\gamma}{\alpha} = \frac{5}{8}$
- **(B)** $\frac{\beta}{\gamma} = -5$ ✅
- **(C)** $\frac{\alpha\beta}{\gamma} = \frac{4}{15}$
- **(D)** $\frac{\alpha}{\beta} = -8$

**Answer:** B

**Solution:**

$\overrightarrow{PF} \cdot \vec{a} = 0 \Rightarrow (\alpha - 2)2 + \beta \cdot 5 + (\gamma - 5)(-1) = 0$

$2\alpha + 5\beta - \gamma + 1 = 0$

$2(2t - 1) + 5(5t + 1) - (-t - 1) + 1 = 0$

$30t = -5 \Rightarrow t = -\frac{1}{6}$

$\frac{\alpha + 1}{2} = \frac{\beta - 1}{5} = \frac{\gamma + 1}{-1} = t$

$\alpha = -1 - \frac{1}{3} = -\frac{4}{3}$

$\beta = 1 - \frac{5}{6} = \frac{1}{6}$

$\gamma = -1 + \frac{1}{6} = \frac{-5}{6}$

$\frac{\beta}{\gamma} = -\frac{1}{5}$, $\frac{\gamma}{\alpha} = \frac{5}{6} \times \frac{3}{4} = \frac{5}{8}$

$\frac{\alpha\beta}{\gamma} = -\frac{4}{3} \times -\frac{1}{5} = \frac{4}{15}$, $\frac{\alpha}{\beta} = -\frac{4}{3} \times 6 = -8$

<img src="images/jeemain-2023-01-25-s2-mat-q75/1.png" alt="The point P(2, 0, 5), the line with direction a = 2i + 5j - k through (-1, 1, -1), and the foot of the perpendicular F(alpha, beta, gamma)">


---

## Q76 · Inverse Trigonometric Functions · OK · PDF page 9

Let $f : \mathbb{R} \rightarrow \mathbb{R}$ be a function defined by $f(x) = \log_{\sqrt{m}}\left\lbrace\sqrt{2}(\sin x - \cos x) + m - 2\right\rbrace$, for some m, such that the range of f is [0, 2]. Then the value of m is \_\_\_\_\_\_\_\_ .

- **(A)** 3
- **(B)** 5 ✅
- **(C)** 4
- **(D)** 2

**Answer:** B

**Solution:**

$\log_{\sqrt{5}}\left(\sqrt{2}(\sin x - \cos x) + m - 2\right) \in [0, 2] \in [\log_{\sqrt{5}} 1, \log_{\sqrt{5}} 5]$

$\Rightarrow \sqrt{2}(\sin x - \cos x) + m - 2 \in [1, m]$ ........(i)

Range of $(\sin x - \cos x)$ is $[-\sqrt{2}, \sqrt{2}]$

So, from (i)

$[-4 + m, m] \rightarrow [1, m] \Rightarrow -4 + m = 1 \Rightarrow m = 5$


---

## Q77 · Application of Derivatives · OK · PDF page 9

Let the function $f(x) = 2x^3 + (2p - 7)x^2 + 3(2p - 9)x - 6$ have a maxima for some value of $x \lt 0$ and a minima for some value of $x \gt 0$. Then, the set of all values of p is

- **(A)** $\left(\frac{9}{2}, \infty\right)$
- **(B)** $\left(0, \frac{9}{2}\right)$
- **(C)** $\left(-\frac{9}{2}, \frac{9}{2}\right)$
- **(D)** $\left(-\infty, \frac{9}{2}\right)$ ✅

**Answer:** D

**Solution:**

$f'(x) = 6x^2 + 2(2p - 7)x + 3(2p - 9)$

$f'(0) \lt 0$

$3(2p - 9) \lt 0$

$2p - 9 \lt 0$

$p - \frac{9}{2} \lt 0 \Rightarrow p \in \left(-\infty, \frac{9}{2}\right)$


---

## Q78 · Vector Algebra · OK · PDF page 9

Let $\vec{a} = -\hat{i} - \hat{j} + \hat{k}$, $\vec{a} \cdot \vec{b} = 1$ and $\vec{a} \times \vec{b} = \hat{i} - \hat{j}$. Then $\vec{a} - 6\vec{b}$ is equal to

- **(A)** $3(\hat{i} - \hat{j} - \hat{k})$
- **(B)** $3(\hat{i} - \hat{j} + \hat{k})$
- **(C)** $3(\hat{i} + \hat{j} - \hat{k})$
- **(D)** $3(\hat{i} + \hat{j} + \hat{k})$ ✅

**Answer:** D

**Solution:**

$\vec{a} \times \vec{b} = \begin{vmatrix} i & j & k \\ -1 & -1 & 1 \\ x & y & z \end{vmatrix}$

$= (-z - y)i - j(-z - x) + k(-y + x) = i - j$

$-z - y = 1$, $z + x = -1$, $x = y$

also $(\vec{a} \cdot \vec{b}) = 1$

$-x - y + z = 1$

$-2x + z = 1$

$x + z = -1$

$-3x = 2$

$x = -\frac{2}{3}$

$y = -\frac{2}{3}$, $z = -1 + \frac{2}{3} = -\frac{1}{3}$

now $\vec{a} - 6\vec{b} = (-\hat{i} - \hat{j} + \hat{k}) - 6\left(\frac{-2\hat{i}}{3} - \frac{2\hat{j}}{3} - \frac{\hat{k}}{3}\right)$

$= 3i + 3j + 3k$


---

## Q79 · Differential Equations · OK · PDF page 10

Let $y = y(t)$ be a solution of the differential equation $\frac{dy}{dt} + \alpha y = \gamma e^{-\beta t}$ where, $\alpha \gt 0$, $\beta \gt 0$ and $\gamma \gt 0$. Then $\lim_{t \to \infty} y(t)$

- **(A)** is $-1$
- **(B)** is 0 ✅
- **(C)** is 1
- **(D)** does not exist

**Answer:** B

**Solution:**

I.F. $= e^{\int \alpha dt} = e^{\alpha t}$

Solution $y \cdot e^{\alpha t} = \int e^{\alpha t} \cdot \gamma \cdot e^{-\beta t}dt + c$

$\Rightarrow ye^{\alpha t} = \gamma\int e^{(\alpha - \beta)t}dt + c$

$\Rightarrow y(t) \cdot e^{\alpha t} = \gamma\frac{e^{(\alpha - \beta)t}}{(\alpha - \beta)} + c$

$\Rightarrow y(t) = \gamma\frac{e^{-\beta t}}{(\alpha - \beta)} + ce^{-\alpha t}$

$\lim_{t \to \infty} y(t) = \lim_{t \to \infty}\left(\frac{\gamma \cdot e^{-\beta t}}{(\alpha - \beta)} + c \cdot e^{-\alpha t}\right)$

$= 0 - 0 = 0$


---

## Q80 · Probability · OK · PDF page 10

Let N be the sum of the numbers appeared when two fair dice are rolled and let the probability that $N - 2$, $\sqrt{3N}$, $N + 2$ are in geometric progression be $\frac{k}{48}$. Then the value of k is.

- **(A)** 16
- **(B)** 2
- **(C)** 8
- **(D)** 4 ✅

**Answer:** D

**Solution:**

$n - 2$, $\sqrt{3n}$, $n + 2$ $\rightarrow$ G.P.

$(\sqrt{3n})^2 = (n - 2)(n + 2)$

$\Rightarrow 3n = n^2 - 4$

$\Rightarrow n^2 - 3n - 4 = 0$

$\Rightarrow (n - 4)(n + 1) = 0$

$\Rightarrow n = 4, n = -1$

$\Rightarrow n = 4$

$P(S = 4) = \frac{3}{36} = \frac{1}{12} = \frac{4}{48}$

$\Rightarrow k = 4$


---

## Q81 · Straight Lines · OK · PDF page 11

A triangle is formed by X-axis, Y-axis and the line $3x + 4y = 60$. Then the number of points P(a, b) which lie strictly inside the triangle, where a is an integer and b is a multiple of a, is \_\_\_\_\_\_\_\_.


**Answer:** 31 (± 0)

**Solution:**

$y = \frac{60 - 3x}{4}$

$(1, 1), (1, 2), \ldots\ldots\ldots\ldots(1, 14) \rightarrow 14$

$(2, 2), (2, 4), \ldots\ldots\ldots\ldots(2, 12) \rightarrow 6$

$(3, 3), (3, 6), \ldots\ldots\ldots\ldots(3, 12) \rightarrow 4$

$(4, 4), (4, 8), \ldots\ldots\ldots\ldots \rightarrow 2$

$(5, 5), (5, 10), \ldots\ldots\ldots\ldots \rightarrow 2$

$(6, 6), (7, 7), (8, 8) \ldots\ldots\ldots\ldots \rightarrow 3$

Total number of points lying inside the triangle = 31

<img src="images/jeemain-2023-01-25-s2-mat-q81/1.png" alt="Triangle with vertices O, A(20, 0) and B(0, 15)">


---

## Q82 · Integrals · OK · PDF page 11

If $\int_{1/3}^{3} |\log_e x|\,dx = \frac{m}{n}\log_e\left(\frac{n^2}{e}\right)$, where m and n are co-prime natural numbers, then $m^2 + n^2 - 5$ is equal to \_\_\_\_\_\_ .


**Answer:** 20 (± 0)

**Solution:**

$\int_{1/3}^{1} -\ell nx\,dx + \int_1^3 \ell nx\,dx$

$-(x\ell nx - x)_{1/3}^{1} + (x\ell nx - x)_1^3$

$-\left[(0 - 1) - \left(\frac{1}{3}\ell n\frac{1}{3} - \frac{1}{3}\right)\right] + [(3\ell n3 - 3) - (0 - 1)]$

$2 - \frac{1}{3} + 3\ell n3 - \frac{1}{3}\ell n3 - 3$

$-\frac{4}{3} + \frac{8}{3}\ell n3 = (2\ell n3 - 1)\frac{4}{3}$

$\frac{4}{3}(\ell n9 - \ell ne) = \frac{4}{3}\ell n\frac{9}{e}$

$m = 4, n = 3$

$m^2 + n^2 - 5 = 4^2 + 3^2 - 5 = 20$


---

## Q83 · Permutations and Combinations · OK · PDF page 11

Suppose Anil's mother wants to give 5 whole fruits to Anil from a basket of 7 red apples, 5 white apples and 8 oranges. If in the selected 5 fruits, at least 2 orange, at least one red apple and at least one white apple must be given, then the number of ways, Anil's mother can offer 5 fruits to Anil is \_\_\_\_\_\_ .


**Answer:** 6860 (± 0)

**Solution:**

7 Red Apple, 5 white Apple, 8 oranges

$x + y + z = 5$ with $x \ge 1$, $y \ge 1$, $z \ge 2$

C-I : $x = 2, y = 1, z = 2$

C-II : $x = 1, y = 2, z = 2$

C-III : $x = 1, y = 1, z = 3$

${}^7C_2 \cdot {}^5C_1 \cdot {}^8C_2 + {}^7C_1 \cdot {}^5C_2 \cdot {}^8C_2 + {}^7C_1 \cdot {}^5C_1 \cdot {}^8C_3$

$= 2940 + 1960 + 1960 = 6860$


---

## Q84 · Straight Lines · OK · PDF page 12

Point $P(-3, 2)$, $Q(9, 10)$ and $R(\alpha, 4)$ lie on a circle C with PR as its diameter. The tangents to C at the points Q and R intersect at the point S. If S lies on the line $2x - ky = 1$, then k is equal to \_\_\_\_\_ .


**Answer:** 3 (± 0)

**Solution:**

<img src="images/jeemain-2023-01-25-s2-mat-q84/1.png" alt="Circle through P(-3, 2), Q(9, 10) and R(alpha, 4), with tangents at Q and R meeting at S(x1, y1)">

$\frac{4 - 10}{\alpha - 9} \times \frac{8}{12} = -1 \Rightarrow \alpha - 9 = 6 \times \frac{2}{3} = 4 \Rightarrow \alpha = 13$

$(x + 3)(x - 13) + (y - 2)(y - 4) = 0 \Rightarrow x^2 + y^2 - 10x - 6y - 31 = 0$

equation of line QR is

$y - 4 = \frac{-6}{4}(x - 13)$

$\Rightarrow 2y - 8 = -3x + 39$

$3x + 2y - 47 = 0$ .......(i)

$T = 0 \Rightarrow xx_1 + yy_1 - 5(x + x_1) - 3(y + y_1) - 31 = 0$

$x(x_1 - 5) + y(y_1 - 3) - 5x_1 - 3y_1 - 31 = 0$ .......(ii)

(i) and (ii) are coincident

$\frac{x_1 - 5}{3} = \frac{y_1 - 3}{2} = \frac{5x_1 + 3y_1 + 31}{47} = t$

$5(5 + 3t) + 3(3 + 2t) + 31 = 47t$

$\Rightarrow t = \frac{5}{2}$

$\Rightarrow S(x_1, y_1) = \left(\frac{25}{2}, 8\right)$

$2x - ky = 1 \Rightarrow k = \frac{2x - 1}{y} = \frac{25 - 1}{8} = 3$


---

## Q85 · Trigonometric Functions · OK · PDF page 12

If m and n respectively are the numbers of positive and negative values of $\theta$ in the interval $[-\pi, \pi]$ that satisfy the equation $\cos 2\theta \cos\frac{\theta}{2} = \cos 3\theta \cos\frac{9\theta}{2}$, then mn is equal to \_\_\_\_\_\_ .


**Answer:** 25 (± 0)

**Solution:**

$\cos\frac{5\theta}{2} + \cos\frac{3\theta}{2} = \cos\frac{15\theta}{2} + \cos\frac{3\theta}{2} \Rightarrow \frac{15\theta}{2} = 2n\pi \pm \frac{5\theta}{2}$

$5\theta = 2n\pi \Rightarrow \theta = \frac{2n\pi}{5}$; $10\theta = 2n\pi \Rightarrow \theta = \frac{n\pi}{5}$; so $\theta = \frac{n\pi}{5}$

$-\pi \le \frac{p\pi}{5} \le \pi$

$-5 \le p \le 5$

$m = 5$

$n = 5$

$mn = 25$


---

## Q86 · Binomial Theorem · OK · PDF page 13

The remainder when $(2023)^{2023}$ is divided by 35 is \_\_\_\_\_\_ .


**Answer:** 7 (± 0)

**Solution:**

$-7^{2023} = -7 \times 7^{2022}$

$= \frac{-7^{2022}}{5}$

$= \frac{-[50 - 1]^{1011}}{5} = \frac{[5\lambda - 1]}{5}$

remainder $= +1$

when divided by 5 now remainder is 7 when divided 35


---

## Q87 · Probability · OK · PDF page 13

25% of the population are smokers. A smoker has 27 times more chances to develop lung cancer than a non smoker. A person is diagnosed with lung cancer and the probability that this person is a smoker is $\frac{k}{10}$. Then the value of k is \_\_\_\_\_\_ .


**Answer:** 9 (± 0)

**Solution:**

$P(S) = \frac{1}{4}$, $P(N) = \frac{3}{4}$

$P\left(\frac{C}{S}\right) = 27P\left(\frac{C}{N}\right)$; $P\left(\frac{S}{C}\right) = \frac{P(S) \cdot P\left(\frac{C}{S}\right)}{P(S) \cdot P\left(\frac{C}{S}\right) + P(N) \cdot P\left(\frac{C}{N}\right)}$

$= \frac{\frac{1}{4} \times 27 \times P\left(\frac{C}{N}\right)}{\frac{1}{4} \times 27 \times P\left(\frac{C}{N}\right) + \frac{3}{4} \times P\left(\frac{C}{N}\right)} = \frac{27}{27 + 3} = \frac{27}{30} = \frac{9}{10} = \frac{k}{10} \Rightarrow k = 9$


---

## Q88 · Three Dimensional Geometry · OK · PDF page 13

If the shortest distance between the line joining the points $(1, 2, 3)$ and $(2, 3, 4)$ and the line $\frac{x - 1}{2} = \frac{y + 1}{-1} = \frac{z - 2}{0}$ is $\alpha$, then $28\alpha^2$ is equal to \_\_\_\_\_\_ .


**Answer:** 18 (± 0)

**Solution:**

$\frac{x - 1}{1} = \frac{y - 2}{1} = \frac{z - 3}{1}$

$\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -1 & 0 \\ 1 & 1 & 1 \end{vmatrix} = \hat{i}(-1) - \hat{j} \cdot 2 + \hat{k} \cdot 3$; $S.D = \left|\frac{(\hat{i}(0) + 3\hat{j} + \hat{k}) \cdot \left\lbrace-\hat{i} - 2\hat{j} + 3\hat{k}\right\rbrace}{\sqrt{1 + 4 + 9}}\right| = \alpha$

$\alpha = \left|\frac{-6 + 3}{\sqrt{14}}\right| \Rightarrow 14\alpha^2 = 9 \Rightarrow 28\alpha^2 = 18$


---

## Q89 · Complex Numbers and Quadratic Equations · OK · PDF page 14

Let $\alpha \in \mathbb{R}$ and let $\alpha, \beta$ be the roots of the equation $x^2 + 60^{1/4}x + \alpha = 0$

If $\alpha^4 + \beta^4 = -30$, then the product of all possible values of $\alpha$ is \_\_\_\_\_\_ .


**Answer:** 45 (± 0)

**Solution:**

Since, $\alpha^4 + \beta^4 = -30$

$\Rightarrow [(\alpha + \beta)^2 - 2\alpha\beta]^2 - 2\alpha^2\beta^2 = -30$

$\Rightarrow [(-60^{1/4})^2 - 2a]^2 - 2a^2 = -30$

$\Rightarrow \left(\sqrt{60} - 2a\right)^2 = 2a^2 - 30$

$\Rightarrow 60 + 4a^2 - 4a\sqrt{60} = 2a^2 - 30$

$\Rightarrow 2a^2 - 4a\left(\sqrt{60}\right) + 90 = 0$

$\Rightarrow a^2 - 2a\left(\sqrt{60}\right) + 45 = 0$

So, product of value of a = 45


---

## Q90 · Sequences and Series · OK · PDF page 14

For the two positive numbers a, b, if a, b and $\frac{1}{18}$ are in a geometric progression, while $\frac{1}{a}$, 10 and $\frac{1}{b}$ are in an arithmetic progression, then $16a + 12b$ is equal to \_\_\_\_\_\_ .


**Answer:** 3 (± 0)

**Solution:**

$b^2 = \frac{a}{18}$

$20 = \frac{1}{a} + \frac{1}{b}$

$20 = \frac{1}{18b^2} + \frac{1}{b}$

$360b^2 = 1 + 18b$

$360b^2 - 18b - 1 = 0$

$b = \frac{18 + 42}{360 \times 2} = \frac{1}{12}$

and $a = 18b^2 = \frac{18}{144} = \frac{1}{8}$

So, $12b + 16a = 1 + 2 = 3$
