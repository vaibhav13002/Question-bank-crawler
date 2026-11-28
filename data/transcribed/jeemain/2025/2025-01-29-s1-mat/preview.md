# 29 Jan 2025 Shift 1 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-01-29-s1/resonance_Mathematics.pdf`


---

## Q1 · Permutations and Combinations · OK · PDF page 2

Let P be the set of seven digit numbers with sum of their digits equal to 11. If the numbers in P are formed by using the digits 1, 2 and 3 only, then the number of elements in the set P is:

- **(A)** 161 ✅
- **(B)** 173
- **(C)** 164
- **(D)** 158

**Answer:** A

**Solution:**

Case – I: 3 2 2 1 1 1 1 $\Rightarrow \frac{7!}{2!4!} = \frac{7 \times 6 \times 5}{2} = 105$

Case – II: 2 2 2 2 1 1 1 $\Rightarrow \frac{7!}{4!3!} = \frac{7 \times 6 \times 5}{6} = 35$

Case – III: 3 3 1 1 1 1 1 $\Rightarrow \frac{7!}{5!2!} = \frac{7 \times 6}{2} = 21$

Total number of 7 digit numbers $= 105 + 35 + 21 = 161$


---

## Q2 · Binomial Theorem · OK · PDF page 2

The least value of n for which the number of integral terms in the Binomial expansion of $\left(\sqrt[3]{7} + \sqrt[12]{11}\right)^n$ is 183, is:

- **(A)** 2172
- **(B)** 2148
- **(C)** 2196
- **(D)** 2184 ✅

**Answer:** D

**Solution:**

$T_{r+1} = {}^nC_r\, 7^{\frac{n-r}{3}}\, 11^{\frac{r}{12}}$

$r = 12k$ and $n = 3m$

$r = 0, 12, 24, 36, \ldots$

$T_{183}: r = 0 + 182 \times 12 = 2184$

$n = 2184$


---

## Q3 · Vector Algebra · OK · PDF page 2

Let $\vec{a} = 2\hat{i} - \hat{j} + 3\hat{k}$, $\vec{b} = 3\hat{i} - 5\hat{j} + \hat{k}$ and $\vec{c}$ be a vector such that $\vec{a} \times \vec{c} = \vec{c} \times \vec{b}$ and $(\vec{a} + \vec{c}) \cdot (\vec{b} + \vec{c}) = 168$. Then the maximum value of $|\vec{c}|^2$ is:

- **(A)** 77
- **(B)** 154
- **(C)** 462
- **(D)** 308 ✅

**Answer:** D

**Solution:**

$\vec{a} \times \vec{c} = -\vec{b} \times \vec{c}$

$(\vec{a} + \vec{b}) \times \vec{c} = \vec{0}$

$\vec{c} = \lambda(\vec{a} + \vec{b})$

$\vec{c} = \lambda(5\hat{i} - 6\hat{j} + 4\hat{k})$

$|\vec{c}|^2 = 77\lambda^2$

$\vec{a} \cdot \vec{b} + \vec{a} \cdot \vec{c} + \vec{b} \cdot \vec{c} + |\vec{c}|^2 = 168$

$14 + \vec{c} \cdot (\vec{a} + \vec{b}) + |\vec{c}|^2 = 168$

$14 + \lambda|\vec{a} + \vec{b}|^2 + 77\lambda^2 = 168$

$14 + 77\lambda + 77\lambda^2 = 168$

$77\lambda + 77\lambda^2 = 154$

$\lambda^2 + \lambda - 2 = 0$

$\lambda = -2, 1$

So maximum value of $|\vec{c}|^2 = (-2)^2 \times 77 = 4 \times 77 = 308$


---

## Q4 · Determinants · OK · PDF page 3

Let M and m respectively be the maximum and the minimum values of


$$
f(x) = \begin{vmatrix} 1 + \sin^2 x & \cos^2 x & 4\sin 4x \\ \sin^2 x & 1 + \cos^2 x & 4\sin 4x \\ \sin^2 x & \cos^2 x & 1 + 4\sin 4x \end{vmatrix}, \quad x \in \mathbb{R}
$$


Then $M^4 - m^4$ is equal to:

- **(A)** 1280 ✅
- **(B)** 1215
- **(C)** 1295
- **(D)** 1040

**Answer:** A

**Solution:**

$C_1 \rightarrow C_1 + C_2$


$$
f(x) = \begin{vmatrix} 2 & \cos^2 x & 4\sin 4x \\ 2 & 1 + \cos^2 x & 4\sin 4x \\ 1 & \cos^2 x & 1 + 4\sin 4x \end{vmatrix}
$$


$R_2 \rightarrow R_2 - R_1$


$$
f(x) = \begin{vmatrix} 2 & \cos^2 x & 4\sin 4x \\ 0 & 1 & 0 \\ 1 & \cos^2 x & 1 + 4\sin 4x \end{vmatrix}
$$


$f(x) = 2(1 + 4\sin 4x) - 4\sin 4x$

$f(x) = 2 + 4\sin 4x$

$M = 6,\ m = -2$

$M^4 - m^4 = 6^4 - (-2)^4 = 1296 - 16 = 1280$


---

## Q5 · Determinants · OK · PDF page 3

Let $A = [a_{ij}] = \begin{bmatrix} \log_5 128 & \log_4 5 \\ \log_5 8 & \log_4 25 \end{bmatrix}$.

If $A_{ij}$ is the cofactor of $a_{ij}$, $C_{ij} = \sum_{k=1}^{2} a_{ik} A_{jk}$, $1 \le i, j \le 2$, and $C = [C_{ij}]$, then $8|C|$ is equal to:

- **(A)** 222
- **(B)** 262
- **(C)** 288
- **(D)** 242 ✅

**Answer:** D

**Solution:**

$|A| = \log_5 128 \cdot \log_4 25 - \log_5 8 \cdot \log_4 5$

$|A| = (7\log_5 2)(\log_2 5) - (3\log_5 2)\left(\frac{1}{2}\log_2 5\right) = 7 - \frac{3}{2} = \frac{11}{2}$

$C_{11} = a_{11}A_{11} + a_{12}A_{12} = |A| = \frac{11}{2}$

$C_{12} = a_{11}A_{21} + a_{12}A_{22} = 0$

$C_{21} = a_{21}A_{11} + a_{22}A_{12} = 0$

$C_{22} = a_{21}A_{21} + a_{22}A_{22} = |A| = \frac{11}{2}$

$C = \begin{bmatrix} \frac{11}{2} & 0 \\ 0 & \frac{11}{2} \end{bmatrix} \Rightarrow |C| = \frac{121}{4}$

$8|C| = 242$


---

## Q6 · Complex Numbers and Quadratic Equations · OK · PDF page 4

Let $|z_1 - 8 - 2i| \le 1$ and $|z_2 - 2 + 6i| \le 2$, $z_1, z_2 \in \mathbb{C}$. Then the minimum value of $|z_1 - z_2|$ is:

- **(A)** 10
- **(B)** 13
- **(C)** 3
- **(D)** 7 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-01-29-s1-mat-q6/1.png" alt="two disjoint circles with centres C1(8, 2) and C2(2, −6) joined by a line meeting them at A and B">

$r_A = 1$

$r_B = 2$

$C_1C_2 = \sqrt{(8-2)^2 + (2-(-6))^2} = 10$

minimum value of $|z_1 - z_2| = C_1C_2 - (r_A + r_B) = 10 - 3 = 7$


---

## Q7 · Application of Integrals · OK · PDF page 4

Let the area of the region $\left\lbrace (x, y) : 2y \le x^2 + 3,\ y + |x| \le 3,\ y \ge |x - 1| \right\rbrace$ be A. Then 6A is equal to

- **(A)** 18
- **(B)** 14 ✅
- **(C)** 12
- **(D)** 16

**Answer:** B

**Solution:**

$y \ge |x - 1|$

$y \le 3 - |x|$

$y \le \frac{x^2 + 3}{2}$

As per the question, shaded area is the required area $= \int_{-1}^{1}\left(\frac{x^2 + 3}{2} - 1 + x\right)dx + \text{Area of } \Delta CDE$

$A = \int_0^1 (x^2 + 1)\,dx + \frac{1}{2} \times 2 \times 1$

$= \left[\frac{x^3}{3} + x\right]_0^1 + 1$

$= \frac{4}{3} + 1 = \frac{7}{3}$

$6A = 14$

<img src="images/jeemain-2025-01-29-s1-mat-q7/1.png" alt="region bounded by y = (x²+3)/2, y = 3 − |x| and y = |x − 1| shaded between A(−1, 2), C(1, 2), D(1, 0) and E(2, 1)">


---

## Q8 · Sequences and Series · OK · PDF page 5

Consider an A. P. of positive integers, whose sum of the first three terms is 54 and the sum of the first twenty terms lies between 1600 and 1800. Then its 11<sup>th</sup> term is:

- **(A)** 90 ✅
- **(B)** 122
- **(C)** 84
- **(D)** 108

**Answer:** A

**Solution:**

Let the terms of AP be $a - d, a, a + d, \ldots$

$a - d + a + a + d = 54 \Rightarrow a = 18$

$T_{20} = (a - d) + 19d$

$1600 \lt S_{20} \lt 1800$

$1600 \lt \frac{20}{2}[\text{1st term} + \text{last term}] \lt 1800$

$1600 \lt 10[(a - d) + a + 18d] \lt 1800$

$160 \lt 2a + 17d \lt 180$

$160 - 2a \lt 17d \lt 180 - 2a$

$160 - 36 \lt 17d \lt 180 - 36$

$124 \lt 17d \lt 144$

$7.29 \lt d \lt 8.47$

$\therefore d = 8$ [$\because$ d is an integer]

$T_{11} = (a - d) + 10d = a + 9d = 18 + 9 \times 8 = 90$


---

## Q9 · Three Dimensional Geometry · OK · PDF page 5

Let $\vec{a} = \hat{i} + 2\hat{j} + \hat{k}$ and $\vec{b} = 2\hat{i} + 7\hat{j} + 3\hat{k}$. Let $L_1 : \vec{r} = (-\hat{i} + 2\hat{j} + \hat{k}) + \lambda\vec{a}, \lambda \in \mathbb{R}$ and $L_2 : \vec{r} = (\hat{j} + \hat{k}) + \mu\vec{b}, \mu \in \mathbb{R}$ be two lines. If the line $L_3$ passes through the point of intersection of $L_1$ and $L_2$ and is parallel to $\vec{a} + \vec{b}$, then $L_3$ passes through the point:

- **(A)** $(8, 26, 12)$ ✅
- **(B)** $(2, 8, 5)$
- **(C)** $(5, 17, 4)$
- **(D)** $(-1, -1, 1)$

**Answer:** A

**Solution:**

Co-ordinates of point on line $L_1$ be $(-1 + \lambda, 2 + 2\lambda, 1 + \lambda)$

Co-ordinates of point on line $L_2$ be $(2\mu, 1 + 7\mu, 1 + 3\mu)$

Now $-1 + \lambda = 2\mu$ ...(1)

$2 + 2\lambda = 1 + 7\mu$ ...(2)

$1 + \lambda = 1 + 3\mu$ ...(3)

from equations, $\lambda = 3, \mu = 1$

intersection point be $(2, 8, 4)$

$\vec{a} + \vec{b} = 3\hat{i} + 9\hat{j} + 4\hat{k}$

Equation of line $L_3 : \frac{x-2}{3} = \frac{y-8}{9} = \frac{z-4}{4}$

it passes through $(8, 26, 12)$


---

## Q10 · Straight Lines · OK · PDF page 5

Let ABC be a triangle formed by the lines $7x - 6y + 3 = 0$, $x + 2y - 31 = 0$ and $9x - 2y - 19 = 0$. Let the point $(h, k)$ be the image of the centroid of $\Delta ABC$ in the line $3x + 6y - 53 = 0$. Then $h^2 + k^2 + hk$ is equal to:

- **(A)** 40
- **(B)** 37 ✅
- **(C)** 36
- **(D)** 47

**Answer:** B

**Solution:**

Vertices of triangle $A(9, 11), B(5, 13), C(3, 4)$

centroid of $\Delta ABC = \left(\frac{17}{3}, \frac{28}{3}\right)$

image of centroid in $3x + 6y - 53 = 0$ be


$$
\frac{h - \frac{17}{3}}{3} = \frac{k - \frac{28}{3}}{6} = -2\left(\frac{17 + 56 - 53}{9 + 36}\right)
$$


$h = 3, k = 4$

Now $h^2 + k^2 + hk = 9 + 16 + 12 = 37$


---

## Q11 · Three Dimensional Geometry · OK · PDF page 6

Let $L_1 : \frac{x-1}{1} = \frac{y-2}{-1} = \frac{z-1}{2}$ and $L_2 : \frac{x+1}{-1} = \frac{y-2}{2} = \frac{z}{1}$ be two lines.

Let $L_3$ be a line passing through the point $(\alpha, \beta, \gamma)$ and be perpendicular to both $L_1$ and $L_2$. If $L_3$ intersects $L_1$, then $|5\alpha - 11\beta - 8\gamma|$ equals:

- **(A)** 25 ✅
- **(B)** 18
- **(C)** 16
- **(D)** 20

**Answer:** A

> ⚠️ Solution corrected: source printed λ1 = (3 − β − γ)/8 and 15α; elimination gives (3 − α − β)/8 and 5α − 11β − 8γ = −25.

**Solution:**

For DR's of $L_3$: $\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -1 & 2 \\ -1 & 2 & 1 \end{vmatrix} = -5\hat{i} - 3\hat{j} + \hat{k}$

DR's of $L_3$ are: 5, 3, −1

$L_3 : \frac{x - \alpha}{5} = \frac{y - \beta}{3} = \frac{z - \gamma}{-1} = \lambda_1$

co-ordinates of point on $L_3$: $(5\lambda_1 + \alpha, 3\lambda_1 + \beta, -\lambda_1 + \gamma)$

$L_1 : \frac{x-1}{1} = \frac{y-2}{-1} = \frac{z-1}{2} = \lambda_2$

co-ordinates of point on $L_1$: $(\lambda_2 + 1, -\lambda_2 + 2, 2\lambda_2 + 1)$

For intersection point

$5\lambda_1 + \alpha = \lambda_2 + 1,\ 3\lambda_1 + \beta = -\lambda_2 + 2,\ -\lambda_1 + \gamma = 2\lambda_2 + 1$

$\lambda_1 = \frac{3 - \alpha - \beta}{8} = \frac{5 - 2\beta - \gamma}{5}$

$\Rightarrow 5\alpha - 11\beta - 8\gamma = -25$

$|5\alpha - 11\beta - 8\gamma| = 25$


---

## Q12 · Differential Equations · OK · PDF page 6

Let $y = y(x)$ be the solution of the differential equation $\cos x(\log_e(\cos x))^2\,dy + (\sin x - 3y\sin x\log_e(\cos x))\,dx = 0$, $x \in \left(0, \frac{\pi}{2}\right)$. If $y\left(\frac{\pi}{4}\right) = \frac{-1}{\log_e 2}$, then $y\left(\frac{\pi}{6}\right)$ is equal to:

- **(A)** $\frac{1}{\log_e(3) - \log_e(4)}$ ✅
- **(B)** $-\frac{1}{\log_e(4)}$
- **(C)** $\frac{2}{\log_e(3) - \log_e(4)}$
- **(D)** $\frac{1}{\log_e(4) - \log_e(3)}$

**Answer:** A

**Solution:**

$\frac{dy}{dx} - \frac{3\tan x}{\ln\cos x}\,y = \frac{-\tan x}{(\ln\cos x)^2}$

I.F. $= e^{\int \frac{-3\tan x}{\ln\cos x}dx}$; $\ln\cos x = t \Rightarrow -\tan x\,dx = dt$

$= e^{3\int \frac{dt}{t}} = e^{3\ln t} = t^3$

I.F. $= (\ln\cos x)^3$

$y(\ln\cos x)^3 = \int \frac{-\tan x}{(\ln\cos x)^2}(\ln\cos x)^3\,dx = \int -(\tan x)(\ln\cos x)\,dx$

$\ln\cos x = t \Rightarrow -\tan x\,dx = dt$

$= \int t\,dt = \frac{t^2}{2} + C$

$y(\ln\cos x)^3 = \frac{(\ln\cos x)^2}{2} + C$

$y\left(\frac{\pi}{4}\right) = -\frac{1}{\ln 2} \Rightarrow \left(\ln\frac{1}{\sqrt{2}}\right)^3\left(-\frac{1}{\ln 2}\right) = \frac{\left(\ln\frac{1}{\sqrt{2}}\right)^2}{2} + C$

$\frac{1}{8}(\ln 2)^2 = \frac{1}{8}(\ln 2)^2 + C$

$C = 0$

$y = \frac{1}{2\ln\cos x}$

$y\left(\frac{\pi}{6}\right) = \frac{1}{2\ln\frac{\sqrt{3}}{2}} \Rightarrow y\left(\frac{\pi}{6}\right) = \frac{1}{\log_e(3) - \log_e(4)}$


---

## Q13 · Sequences and Series · OK · PDF page 7

The value of $\lim_{n \to \infty}\left(\sum_{k=1}^{n} \frac{k^3 + 6k^2 + 11k + 5}{(k+3)!}\right)$ is:

- **(A)** 2
- **(B)** $\frac{4}{3}$
- **(C)** $\frac{7}{3}$
- **(D)** $\frac{5}{3}$ ✅

**Answer:** D

**Solution:**

$\lim_{n \to \infty} \sum_{k=1}^{n} \frac{k^3 + 6k^2 + 11k + 6 - 1}{(k+3)!}$

$= \lim_{n \to \infty} \sum_{k=1}^{n} \frac{(k+1)(k+2)(k+3) - 1}{(k+3)!}$

$= \lim_{n \to \infty} \sum_{k=1}^{n} \left[\frac{k!(k+1)(k+2)(k+3) - k!}{k!(k+3)!}\right]$

$= \lim_{n \to \infty} \sum_{k=1}^{n} \left[\frac{(k+3)! - k!}{k!(k+3)!}\right]$

$= \lim_{n \to \infty} \sum_{k=1}^{n} \left[\frac{1}{k!} - \frac{1}{(k+3)!}\right]$

$= \lim_{n \to \infty} \left[\frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} - \frac{1}{(n+3)!} - \frac{1}{(n+2)!} - \frac{1}{(n+1)!}\right]$

$= 1 + \frac{1}{2} + \frac{1}{6} = \frac{5}{3}$


---

## Q14 · Conic Sections · OK · PDF page 7

Let the ellipse $E_1 : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $a \gt b$ and $E_2 : \frac{x^2}{A^2} + \frac{y^2}{B^2} = 1$, $A \lt B$ have same eccentricity $\frac{1}{\sqrt{3}}$. Let the product of their lengths of latus rectums be $\frac{32}{\sqrt{3}}$, and the distance between the foci of $E_1$ be 4. If $E_1$ and $E_2$ meet at A, B, C and D, then the area of the quadrilateral ABCD equals:

- **(A)** $\frac{18\sqrt{6}}{5}$
- **(B)** $6\sqrt{6}$
- **(C)** $\frac{24\sqrt{6}}{5}$ ✅
- **(D)** $\frac{12\sqrt{6}}{5}$

**Answer:** C

**Solution:**

$ae = 2,\ e = \frac{1}{\sqrt{3}}$

$\Rightarrow a = 2\sqrt{3},\ b^2 = a^2(1 - e^2) = 8$

$\frac{2b^2}{a} \times \frac{2A^2}{B} = \frac{32}{\sqrt{3}},\ e^2 = 1 - \frac{A^2}{B^2} = \frac{1}{3}$

$A^2 = 2B \Rightarrow B^2 = \frac{3}{2}A^2$

$\frac{2}{3}B^2 = 2B \Rightarrow B = 3, A^2 = 6$

<img src="images/jeemain-2025-01-29-s1-mat-q14/1.png" alt="two ellipses x²/12 + y²/8 = 1 and x²/6 + y²/9 = 1 intersecting at A, B, C, D forming a rectangle">

ellipses are: $\frac{x^2}{12} + \frac{y^2}{8} = 1$ ...(1)

and: $\frac{x^2}{6} + \frac{y^2}{9} = 1$ ...(2)

from (1) and (2): $y^2 = 6x^2$ ...(3)

Intersection points are $A\left(\sqrt{\frac{6}{5}}, \frac{6}{\sqrt{5}}\right), B\left(-\sqrt{\frac{6}{5}}, \frac{6}{\sqrt{5}}\right), C\left(-\sqrt{\frac{6}{5}}, -\frac{6}{\sqrt{5}}\right), D\left(\sqrt{\frac{6}{5}}, -\frac{6}{\sqrt{5}}\right)$

Area of ABCD $= \left(2 \times \frac{6}{\sqrt{5}}\right) \times \left(2 \times \sqrt{\frac{6}{5}}\right) = \frac{24\sqrt{6}}{5}$


---

## Q15 · Complex Numbers and Quadratic Equations · OK · PDF page 7

The number of solutions of the equation $\left(\frac{9}{x} - \frac{9}{\sqrt{x}} + 2\right)\left(\frac{2}{x} - \frac{7}{\sqrt{x}} + 3\right) = 0$ is:

- **(A)** 1
- **(B)** 3
- **(C)** 2
- **(D)** 4 ✅

**Answer:** D

**Solution:**

$(9 - 9\sqrt{x} + 2x)(2 - 7\sqrt{x} + 3x) = 0$

$(2\sqrt{x} - 3)(\sqrt{x} - 3)(3\sqrt{x} - 1)(\sqrt{x} - 2) = 0$

$\Rightarrow x = \frac{9}{4}, 9, \frac{1}{9}, 4$

Number of solutions = 4


---

## Q16 · Relations and Functions · OK · PDF page 9

Define a relation R on the interval $\left[0, \frac{\pi}{2}\right)$ by x R y if and only if $\sec^2 x - \tan^2 y = 1$. Then R is:

- **(A)** reflexive but neither symmetric nor transitive
- **(B)** an equivalence relation ✅
- **(C)** both reflexive and symmetric but not transitive
- **(D)** both reflexive and transitive but not symmetric

**Answer:** B

**Solution:**

Reflexive: $xRx \Rightarrow \sec^2 x - \tan^2 x = 1$

Symmetric: $xRy \Rightarrow \sec^2 x - \tan^2 y = 1$

$\Rightarrow 1 + \tan^2 x - (\sec^2 y - 1) = 1$

$\Rightarrow -(\sec^2 y - \tan^2 x) = -1$

$\Rightarrow \sec^2 y - \tan^2 x = 1$

$\Rightarrow yRx$

Transitive: $xRy \Rightarrow \sec^2 x - \tan^2 y = 1$; $yRz \Rightarrow \sec^2 y - \tan^2 z = 1$

Add: $\sec^2 x + 1 - \tan^2 z = 2$

$\sec^2 x - \tan^2 z = 1$

The relation R is symmetric, reflexive and transitive, so the relation R is an equivalence relation.


---

## Q17 · Conic Sections · OK · PDF page 9

Two parabolas have the same focus $(4, 3)$ and their directrices are the x-axis and the y-axis, respectively. If these parabolas intersect at the points A and B, then $(AB)^2$ is equal to:

- **(A)** 384
- **(B)** 392
- **(C)** 192 ✅
- **(D)** 96

**Answer:** C

**Solution:**

Equation of parabolas are:

$(x - 4)^2 + (y - 3)^2 = x^2$ ...(i)

$(x - 4)^2 + (y - 3)^2 = y^2$ ...(ii)

<img src="images/jeemain-2025-01-29-s1-mat-q17/1.png" alt="two parabolas with common focus F intersecting at A and B">

Subtracting equation (ii) from equation (i)

$x^2 - y^2 = 0 \Rightarrow y = -x, y = x$

By $y = -x$, equation has imaginary roots

By taking $y = x$:

$x^2 - 14x + 25 = 0$ (roots $x_1, x_2$)

$y^2 - 14y + 25 = 0$ (roots $y_1, y_2$)

$(AB)^2 = (x_1 - x_2)^2 + (y_1 - y_2)^2 = (x_1 + x_2)^2 - 4x_1x_2 + (y_1 + y_2)^2 - 4y_1y_2 = (196 - 100) \times 2 = 192$


---

## Q18 · Statistics · OK · PDF page 10

Let $x_1, x_2, \ldots, x_{10}$ be ten observations such that $\sum_{i=1}^{10}(x_i - 2) = 30$, $\sum_{i=1}^{10}(x_i - \beta)^2 = 98$, $\beta \gt 2$, and their variance is $\frac{4}{5}$. If $\mu$ and $\sigma^2$ are respectively the mean and the variance of $2(x_1 - 1) + 4\beta, 2(x_2 - 1) + 4\beta, \ldots, 2(x_{10} - 1) + 4\beta$, then $\frac{\beta\mu}{\sigma^2}$ is equal to:

- **(A)** 90
- **(B)** 120
- **(C)** 100 ✅
- **(D)** 110

**Answer:** C

**Solution:**

$\sum_{i=1}^{10}(x_i - 2) = 30 \Rightarrow \sum_{i=1}^{10} x_i = 50$

$\frac{4}{5} = \frac{\sum x_i^2}{10} - \left(\frac{\sum x_i}{10}\right)^2$

$\frac{4}{5} = \frac{\sum x_i^2}{10} - 25 \Rightarrow \sum_{i=1}^{10} x_i^2 = 258$

$\sum_{i=1}^{10}(x_i - \beta)^2 = 98$

$\Rightarrow \sum_{i=1}^{10}(x_i^2 - 2\beta x_i + \beta^2) = 98$

$\Rightarrow 258 - 2\beta(50) + 10\beta^2 = 98$

$\Rightarrow \beta^2 - 10\beta + 16 = 0$

$\Rightarrow (\beta - 8)(\beta - 2) = 0$

$\Rightarrow \beta = 8$ or $\beta = 2$

$\Rightarrow \beta = 8$ (as $\beta \gt 2$)

Now $2(x_1 - 1) + 4\beta, 2(x_2 - 1) + 4\beta, \ldots, 2(x_{10} - 1) + 4\beta$ are $2x_1 + 30, 2x_2 + 30, \ldots, 2x_{10} + 30$

$\mu = 2(5) + 30 = 40$

$\sigma^2 = (2)^2\left(\frac{4}{5}\right) = \frac{16}{5}$

$\therefore \frac{\beta\mu}{\sigma^2} = \frac{8 \times 40}{16/5} = 100$


---

## Q19 · Integrals · OK · PDF page 10

The integral $80\int_0^{\pi/4}\left(\frac{\sin\theta + \cos\theta}{9 + 16\sin 2\theta}\right)d\theta$ is equal to:

- **(A)** $6\log_e 4$
- **(B)** $4\log_e 3$ ✅
- **(C)** $2\log_e 3$
- **(D)** $3\log_e 4$

**Answer:** B

**Solution:**

$\sin\theta - \cos\theta = t$

$(\cos\theta + \sin\theta)\,d\theta = dt$

$1 - \sin 2\theta = t^2$

$80\int_{-1}^{0} \frac{dt}{9 + 16(1 - t^2)}$

$= 80\int_{-1}^{0} \frac{dt}{25 - 16t^2}$

$= \frac{80}{10} \times \frac{1}{4}\left[\ln\left(\frac{5 + 4t}{5 - 4t}\right)\right]_{-1}^{0}$

$= 2\left[\ln 1 - \ln\left(\frac{1}{9}\right)\right]$

$= 4\ln 3$


---

## Q20 · Conic Sections · OK · PDF page 11

Let the line $x + y = 1$ meet the circle $x^2 + y^2 = 4$ at the points A and B. If the line perpendicular to AB and passing through the mid point of the chord AB intersects the circle at C and D, then the area of the quadrilateral ADBC is equal to:

- **(A)** $\sqrt{14}$
- **(B)** $2\sqrt{14}$ ✅
- **(C)** $3\sqrt{7}$
- **(D)** $5\sqrt{7}$

**Answer:** B

**Solution:**

$CE \cdot ED = AE \cdot EB$

<img src="images/jeemain-2025-01-29-s1-mat-q20/1.png" alt="circle x² + y² = 4 with chord AB on x + y = 1, midpoint E(1/2, 1/2) and diameter CD along y = x">

$AB : x + y = 1$

$CD : x - y = 0$

$\Rightarrow E = \left(\frac{1}{2}, \frac{1}{2}\right), C(\sqrt{2}, \sqrt{2}), D(-\sqrt{2}, -\sqrt{2})$

$ED = \sqrt{\frac{9 + 4\sqrt{2}}{2}},\ EC = \sqrt{\frac{9 - 4\sqrt{2}}{2}}$

$CE \cdot ED = AE \cdot AE \Rightarrow AE^2 = \sqrt{\frac{81 - 32}{4}} = \frac{7}{2} \Rightarrow AE = \sqrt{\frac{7}{2}}$

Area $= \frac{1}{2}(CD)(AB) = \frac{1}{2}(4)(2)\sqrt{\frac{7}{2}} = 2\sqrt{14}$


---

## Q21 · Limits and Derivatives · OK · PDF page 11

Let [t] be the greatest integer less than or equal to t. Then the least value of $p \in \mathbb{N}$ for which


$$
\lim_{x \to 0^+}\left(x\left(\left[\frac{1}{x}\right] + \left[\frac{2}{x}\right] + \ldots + \left[\frac{p}{x}\right]\right) - x^2\left(\left[\frac{1}{x^2}\right] + \left[\frac{2^2}{x^2}\right] + \ldots + \left[\frac{9^2}{x^2}\right]\right)\right) \ge 1
$$


is equal to \_\_\_\_\_\_.


**Answer:** 24 (± 0)

**Solution:**

$(1 + 2 + 3 + \ldots + p) - (1^2 + 2^2 + 3^2 + \ldots + 9^2) \ge 1$

$\frac{p(p+1)}{2} - \frac{9 \times 10 \times 19}{6} \ge 1$

$\Rightarrow p^2 + p - 572 \ge 0$

$\Rightarrow p \in \left(-\infty, \frac{-1 - \sqrt{2289}}{2}\right] \cup \left[\frac{-1 + \sqrt{2289}}{2}, \infty\right)$

$\because p \in \mathbb{N} \Rightarrow p \ge 24$


---

## Q22 · Inverse Trigonometric Functions · OK · PDF page 12

Let $S = \left\lbrace x : \cos^{-1}x = \pi + \sin^{-1}x + \sin^{-1}(2x + 1) \right\rbrace$. Then $\sum_{x \in S}(2x - 1)^2$ is equal to \_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$\cos^{-1}x = \pi + \sin^{-1}x + \sin^{-1}(2x + 1)$, Domain: $-1 \le x \le 0$

$\frac{\pi}{2} - \sin^{-1}x = \pi + \sin^{-1}x + \sin^{-1}(2x + 1)$

$-\frac{\pi}{2} - 2\sin^{-1}x = \sin^{-1}(2x + 1)$

$\sin\left(-\frac{\pi}{2} - 2\sin^{-1}x\right) = \sin(\sin^{-1}(2x + 1))$

$-\cos(2\sin^{-1}x) = 2x + 1$

$-(1 - 2x^2) = 2x + 1$

$2x^2 - 2x - 2 = 0$

$x^2 - x - 1 = 0$

$x = \frac{1 \pm \sqrt{5}}{2}$

but $x = \frac{1 - \sqrt{5}}{2}$, $\because -1 \le x \le 0$

So, $\sum_{x \in S}(2x - 1)^2 = (-\sqrt{5})^2 = 5$


---

## Q23 · Permutations and Combinations · OK · PDF page 12

The number of 6-letter words, with or without meaning, that can be formed using the letters of the word MATHS such that any letter that appears in the words must appear at least twice, is \_\_\_\_\_\_.


**Answer:** 1405 (± 0)

**Solution:**

${}^5C_3 \times \frac{6!}{2!2!2!} + {}^5C_2\left(\frac{6!}{2!4!} \times 2 + \frac{6!}{3!3!}\right) + {}^5C_1 \cdot 1$

$= 10 \times 90 + 10(15 \times 2 + 20) + 5$

$= 900 + 500 + 5 = 1405$


---

## Q24 · Differential Equations · OK · PDF page 12

Let $f : (0, \infty) \rightarrow \mathbb{R}$ be a twice differentiable function. If for some $a \ne 0$, $\int_0^1 f(\lambda x)\,d\lambda = af(x)$, $f(1) = 1$ and $f(16) = \frac{1}{8}$, then $16 - f'\left(\frac{1}{16}\right)$ is equal to \_\_\_\_\_\_.


**Answer:** 112 (± 0)

**Solution:**

$\int_0^1 f(\lambda x)\,d\lambda = af(x)$

Let $\lambda x = t$, $d\lambda = \frac{1}{x}dt$

$\frac{1}{x}\int_0^x f(t)\,dt = af(x)$

$\int_0^x f(t)\,dt = axf(x)$

differentiate on both sides w.r.t. x

$f(x) = a[xf'(x) + f(x)]$

$f(x)(1 - a) = axf'(x)$

$\frac{f'(x)}{f(x)} = \left(\frac{1 - a}{a}\right)\frac{1}{x}$

$\ln f(x) = \left(\frac{1 - a}{a}\right)\ln x + c$

put $x = 1$ and $f(1) = 1 \Rightarrow c = 0$

put $x = 16$ and $f(16) = \frac{1}{8}$

$\Rightarrow \frac{1}{8} = (16)^{\frac{1-a}{a}} \Rightarrow -3 = \frac{4 - 4a}{a} \Rightarrow a = 4$

$f(x) = x^{-3/4}$

$f'(x) = -\frac{3}{4}x^{-7/4}$

$\therefore 16 - f'\left(\frac{1}{16}\right) = 16 - \left[-\frac{3}{4}(2^{-4})^{-7/4}\right]$

$= 16 + 96 = 112$


---

## Q25 · Matrices · OK · PDF page 13

Let $S = \left\lbrace m \in \mathbb{Z} : A^{m^2} + A^m = 3I - A^{-6} \right\rbrace$, where $A = \begin{bmatrix} 2 & -1 \\ 1 & 0 \end{bmatrix}$. Then n(S) is equal to \_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$A = \begin{bmatrix} 2 & -1 \\ 1 & 0 \end{bmatrix}, A^2 = \begin{bmatrix} 3 & -2 \\ 2 & -1 \end{bmatrix}, A^3 = \begin{bmatrix} 4 & -3 \\ 3 & -2 \end{bmatrix}$

$A^4 = \begin{bmatrix} 5 & -4 \\ 4 & -3 \end{bmatrix}, A^{-6} = \begin{bmatrix} -5 & 6 \\ -6 & 7 \end{bmatrix}$

$A^M = \begin{bmatrix} M + 1 & -M \\ M & 1 - M \end{bmatrix}, A^{M^2} = \begin{bmatrix} M^2 + 1 & -M^2 \\ M^2 & -(M^2 - 1) \end{bmatrix}$

Now $A^{M^2} + A^M = 3I - A^{-6}$


$$
\begin{bmatrix} M^2 + 1 & -M^2 \\ M^2 & -(M^2 - 1) \end{bmatrix} + \begin{bmatrix} M + 1 & -M \\ M & 1 - M \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 0 & 3 \end{bmatrix} - \begin{bmatrix} -5 & 6 \\ -6 & 7 \end{bmatrix}
$$


$\Rightarrow M^2 + M - 6 = 0$

$\Rightarrow M = -3, 2$

$n(S) = 2$
