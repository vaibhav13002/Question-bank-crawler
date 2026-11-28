# 28 Jan 2025 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-01-28-s2/resonance_Mathematics.pdf`


---

## Q1 · Three Dimensional Geometry · OK · PDF page 2

The square of the distance of the point $\left(\frac{15}{7}, \frac{32}{7}, 7\right)$ from the line, $\frac{x+1}{3} = \frac{y+3}{5} = \frac{z+5}{7}$ in the direction of the vector, $\hat{i} + 4\hat{j} + 7\hat{k}$ is:

- **(A)** 66 ✅
- **(B)** 54
- **(C)** 41
- **(D)** 44

**Answer:** A

**Solution:**

Point on line (given) is, $Q(3\lambda - 1, 5\lambda - 3, 7\lambda - 5)$

Now, d.r. of PQ where, $P\left(\frac{15}{7}, \frac{32}{7}, 7\right)$

$\Rightarrow 3\lambda - 1 - \frac{15}{7},\ 5\lambda - 3 - \frac{32}{7},\ 7\lambda - 5 - 7$

$\Rightarrow \frac{3\lambda - \frac{22}{7}}{1} = \frac{5\lambda - \frac{53}{7}}{4} = \frac{7\lambda - 12}{7}$

$\Rightarrow 12\lambda - \frac{88}{7} = 5\lambda - \frac{53}{7}$ and $35\lambda - 53 = 28\lambda - 48$

$\Rightarrow 7\lambda = \frac{35}{7}$ and $7\lambda = 5$

$\Rightarrow \lambda = \frac{5}{7}$ and $\lambda = \frac{5}{7}$

So, $Q\left(\frac{8}{7}, \frac{4}{7}, 0\right)$

So, $PQ^2 = \left(\frac{7}{7}\right)^2 + \left(\frac{28}{7}\right)^2 + (7)^2$

$= 1 + 16 + 49 = 66$


---

## Q2 · Conic Sections · OK · PDF page 2

If A and B are the points of intersection of the circle, $x^2 + y^2 - 8x = 0$ and the hyperbola $\frac{x^2}{9} - \frac{y^2}{4} = 1$ and a point P moves on the line, $2x - 3y + 4 = 0$, then the centroid of the $\Delta PAB$ lies on the line:

- **(A)** $6x - 9y = 20$ ✅
- **(B)** $4x - 9y = 12$
- **(C)** $9x - 9y = 32$
- **(D)** $x + 9y = 36$

**Answer:** A

**Solution:**

Hyperbola, $\frac{x^2}{9} - \frac{y^2}{4} = 1$ .......(1)

Circle, $x^2 + y^2 - 8x = 0$ .......(2)

Put, $y^2 = 8x - x^2$ in (1)

$\frac{x^2}{9} - \frac{8x - x^2}{4} = 1$

$4x^2 - 72x + 9x^2 - 36 = 0$

$\Rightarrow 13x^2 - 72x - 36 = 0$

$\Rightarrow (13x + 6)(x - 6) = 0$

$\Rightarrow x = -\frac{6}{13},\ x = 6$

$x = -\frac{6}{13}$ is rejected.

Put, $x = 6$ in (1)

$\frac{36}{9} - \frac{y^2}{4} = 1$

$y = \pm 2\sqrt{3}$

Let, $P(\alpha, \beta)$

$2\alpha - 3\beta + 4 = 0$

Now, Centroid (h, k)

$h = \frac{6 + 6 + \alpha}{3}$

$k = \frac{2\sqrt{3} - 2\sqrt{3} + \beta}{3}$

$\alpha = 3h - 12,\ \beta = 3k$

Locus, $6x - 24 - 9y + 4 = 0$

So, $6x - 9y - 20 = 0$


---

## Q3 · Binomial Theorem · OK · PDF page 3

Let the coefficients of three consecutive terms $T_r$, $T_{r+1}$ and $T_{r+2}$ in the binomial expansion of $(a + b)^{12}$ be in the G.P. and let p be the number of all possible values of r. Let q be the sum of all rational terms in the binomial expansion of $\left(\sqrt[4]{3} + \sqrt[3]{4}\right)^{12}$. Then, p + q is equal to:

- **(A)** 299
- **(B)** 283 ✅
- **(C)** 287
- **(D)** 295

**Answer:** B

**Solution:**

${}^nC_{r-1}, {}^nC_r, {}^nC_{r+1} \rightarrow$ G.P.

n = 12

$\frac{{}^{12}C_{r-1}}{{}^{12}C_r} = \frac{{}^{12}C_r}{{}^{12}C_{r+1}}$

$\frac{r}{13 - r} = \frac{r + 1}{12 - r} \Rightarrow 12r - r^2 = 13r + 13 - r^2 - r$

$-r = 13 - r \Rightarrow 13 = 0$ (not possible)

p = 0

Now $\left(3^{\frac{1}{4}} + 4^{\frac{1}{3}}\right)^{12} = {}^{12}C_0\left(3^{\frac{1}{4}}\right)^{12}\left(4^{\frac{1}{3}}\right)^{0} + {}^{12}C_{12}\left(3^{\frac{1}{4}}\right)^{0}\left(4^{\frac{1}{3}}\right)^{12}$

$= 3^3 + 4^4 = 27 + 256$

$= 283 = q$

$p + q = 283$


---

## Q4 · Integrals · OK · PDF page 3

If, $f(x) = \int \frac{1}{x^{1/4}(1 + x^{1/4})}dx$, $f(0) = -6$, then, f(1) is equal to:

- **(A)** $4(\log_e 2 - 2)$ ✅
- **(B)** $4(\log_e 2 + 2)$
- **(C)** $\log_e 2 + 2$
- **(D)** $2 - \log_e 2$

**Answer:** A

**Solution:**

let $x^{1/4} = t$

$x = t^4$

$dx = 4t^3\,dt$

$4\int\frac{t^3\,dt}{t(t + 1)}$

$= 4\int\frac{t^2\,dt}{(t + 1)}$

$= 4\int\left(\frac{t^2 - 1}{t + 1} + \frac{1}{t + 1}\right)dt$

$= 4\left(\int(t - 1)dt + \int\frac{1}{t + 1}dt\right)$

$f(t) = 4\left(\frac{t^2}{2} - t + \log(t + 1)\right) + C$

$f(x) = 2x^{1/2} - 4x^{1/4} + 4\log(x^{1/4} + 1) + C$

$f(0) = -6$

$C = -6$

$f(1) = 2 - 4 + 4\log 2 - 6 = 4\log 2 - 8$

$= 4(\log 2 - 2)$


---

## Q5 · Integrals · OK · PDF page 4

Let 'f' be a real valued continuous function defined on the positive real axis such that $g(x) = \int_0^x t\,f(t)\,dt$. If $g(x^3) = x^6 + x^7$, then value of $\sum_{r=1}^{15} f(r^3)$ is:

- **(A)** 310 ✅
- **(B)** 340
- **(C)** 320
- **(D)** 270

**Answer:** A

**Solution:**

$g(x) = \int_0^x t\,f(t)\,dt$

$g'(x) = x\,f(x)$

$f(x) = \frac{g'(x)}{x}$

Now, $g(x^3) = x^6 + x^7$

$g(x) = x^2 + x^{7/3}$

$g'(x) = 2x + \frac{7}{3}x^{4/3}$

Now, $f(x) = 2 + \frac{7}{3}x^{1/3}$

Now, $\sum_{r=1}^{15} f(r^3) = \sum_{r=1}^{15}\left(2 + \frac{7}{3}r\right)$

$= 2 \times 15 + \frac{7}{3} \times \frac{15 \times 16}{2}$

$= 30 + 280 = 310$


---

## Q6 · Probability · OK · PDF page 5

Bag $B_1$ contains 6 white and 4 blue balls, Bag $B_2$ contains 4 white and 6 blue balls and Bag $B_3$ contains 5 white and 5 blue balls. One of the bags is selected at random and a ball is drawn from it. If the ball is white, then the probability, that the ball is drawn from the Bag $B_2$ is:

- **(A)** $\frac{4}{15}$ ✅
- **(B)** $\frac{2}{5}$
- **(C)** $\frac{2}{3}$
- **(D)** $\frac{1}{3}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-01-28-s2-mat-q6/1.png" alt="bags B1 (6 W, 4 B), B2 (4 W, 6 B) and B3 (5 W, 5 B)">

Probability:- First select bag and then select Ball

$\frac{\frac{1}{3} \times \frac{4}{10}}{\frac{1}{3} \times \frac{4}{10} + \frac{1}{3} \times \frac{6}{10} + \frac{1}{3} \times \frac{5}{10}}$ $\left(\frac{\text{favourable event}}{\text{total event}}\right)$

$= \frac{4}{4 + 6 + 5} = \frac{4}{15}$


---

## Q7 · Application of Integrals · OK · PDF page 5

The area of the region bounded by the curves, $x(1 + y^2) = 1$ and $y^2 = 2x$ is:

- **(A)** $\frac{\pi}{2} - \frac{1}{3}$ ✅
- **(B)** $2\left(\frac{\pi}{2} - \frac{1}{3}\right)$
- **(C)** $\frac{1}{2}\left(\frac{\pi}{2} - \frac{1}{3}\right)$
- **(D)** $\frac{\pi}{4} - \frac{1}{3}$

**Answer:** A

**Solution:**

$x(1 + y^2) = 1$ & $y^2 = 2x$

for point of intersection

$x(1 + 2x) = 1$

$2x^2 + x - 1 = 0$

$2x^2 + 2x - x - 1 = 0$

$(2x - 1)(x + 1) = 0$

$x = \frac{1}{2}, -1$

<img src="images/jeemain-2025-01-28-s2-mat-q7/1.png" alt="curves x(1 + y²) = 1 and y² = 2x meeting at y = ±1 (x = 1/2); the curve x(1 + y²) = 1 crosses the x-axis at (1, 0)">

$A = 2\int_0^1\left(\frac{1}{1 + y^2} - \frac{y^2}{2}\right)dy$

$= 2\left[\tan^{-1}y - \frac{y^3}{6}\right]_0^1$

$= 2\left[\frac{\pi}{4} - \frac{1}{6} - 0 + 0\right] = \frac{\pi}{2} - \frac{1}{3}$


---

## Q8 · Conic Sections · OK · PDF page 5

If the midpoint of a chord of the ellipse, $\frac{x^2}{9} + \frac{y^2}{4} = 1$ is $\left(\sqrt{2}, \frac{4}{3}\right)$ and the length of the chord is, $\frac{2\sqrt{\alpha}}{3}$ then $\alpha$ is:

- **(A)** 22 ✅
- **(B)** 26
- **(C)** 20
- **(D)** 18

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-01-28-s2-mat-q8/1.png" alt="ellipse through (3, 0) and (0, 2) with a chord from (x1, y1) to (x2, y2)">

$\frac{x^2}{9} + \frac{y^2}{4} = 1$ ............(1)

$T = S_1$

$\frac{xx_1}{9} + \frac{yy_1}{4} = \frac{2}{9} + \frac{4}{9}$

$\frac{x\sqrt{2}}{9} + \frac{y}{3} = \frac{2}{3}$

$x\sqrt{2} + 3y = 6$ ............(2)

$(x_1, y_1)$ and $(x_2, y_2)$ both satisfy the equation

$x_1\sqrt{2} + 3y_1 = 6$

$x_2\sqrt{2} + 3y_2 = 6$

Subtracting both equations

$\sqrt{2}(x_1 - x_2) + 3(y_1 - y_2) = 0$

$(x_1 - x_2) = \frac{-3}{\sqrt{2}}(y_1 - y_2)$ ............(3)

Value of x from (2) in (1) in terms of y

$\frac{\left(\frac{6 - 3y}{\sqrt{2}}\right)^2}{9} + \frac{y^2}{4} = 1$

$2(y - 2)^2 + y^2 = 4$

$3y^2 - 8y + 4 = 0$

$(y - 2)(3y - 2) = 0$

$y = 2, \frac{2}{3}$

$|y_1 - y_2| = \left|2 - \frac{2}{3}\right| = \frac{4}{3}$

Length of the chord is distance between both points.

Distance formula

$\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$

put the value of $x_2 - x_1$ from equation (3)

Length of chord $= |y_2 - y_1|\sqrt{\frac{11}{2}} = \frac{4}{3}\sqrt{\frac{11}{2}} = \frac{2\sqrt{22}}{3}$

$\alpha = 22$


---

## Q9 · Inverse Trigonometric Functions · OK · PDF page 7

Let [x] denote the greatest integer less than or equal to 'x'. Then the domain of, $f(x) = \sec^{-1}(2[x] + 1)$ is:

- **(A)** $(-\infty, \infty) - \left\lbrace 0 \right\rbrace$
- **(B)** $(-\infty, \infty)$ ✅
- **(C)** $(-\infty, -1] \cup [0, \infty)$
- **(D)** $(-\infty, -1] \cup [1, \infty)$

**Answer:** B

**Solution:**

$\sec^{-1}(2[x] + 1)$

$2[x] + 1 \ge 1$ or $2[x] + 1 \le -1$

$2[x] \ge 0$ or $2[x] \le -2$

$x \in [0, \infty)$ or $x \in (-\infty, 0)$

$x \in (-\infty, \infty)$

$D_f \in \mathbb{R}$


---

## Q10 · Vector Algebra · OK · PDF page 7

If the components of $\vec{a} = \alpha\hat{i} + \beta\hat{j} + \gamma\hat{k}$ along and perpendicular to $\vec{b} = 3\hat{i} + \hat{j} - \hat{k}$ respectively are, $\frac{16}{11}(3\hat{i} + \hat{j} - \hat{k})$ and $\frac{1}{11}(-4\hat{i} - 5\hat{j} - 17\hat{k})$, then $\alpha^2 + \beta^2 + \gamma^2$ is equal to:

- **(A)** 23
- **(B)** 16
- **(C)** 18
- **(D)** 26 ✅

**Answer:** D

**Solution:**

$\vec{a} = \frac{16}{11}(3\hat{i} + \hat{j} - \hat{k}) + \frac{1}{11}(-4\hat{i} - 5\hat{j} - 17\hat{k})$

$= \frac{44\hat{i}}{11} + \hat{j} - \frac{33\hat{k}}{11}$

$\alpha^2 + \beta^2 + \gamma^2 = \frac{1936 + 121 + 1089}{121} = \frac{3146}{121} = 26$


---

## Q11 · Matrices · OK · PDF page 7

Let $A = \begin{bmatrix} \frac{1}{\sqrt{2}} & -2 \\ 0 & 1 \end{bmatrix}$ and $P = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$, $\theta > 0$. If $B = PAP^T$, $C = P^TB^{10}P$ and the sum of the diagonal elements of C is $\frac{m}{n}$, where gcd(m, n) = 1, then m + n is:

- **(A)** 127
- **(B)** 65 ✅
- **(C)** 2049
- **(D)** 258

**Answer:** B

**Solution:**

$P = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$, $P^T = \begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}$

$PP^T = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I = P^TP$

$C = (P^TBP)^{10}$

$= (P^TPAP^TP)^{10}$

$= (IAI)^{10}$

$C = A^{10}$

$A^2 = \begin{bmatrix} \frac{1}{\sqrt{2}} & -2 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} \frac{1}{\sqrt{2}} & -2 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} \left(\frac{1}{\sqrt{2}}\right)^2 & -\sqrt{2} - 2 \\ 0 & 1 \end{bmatrix}$

$A^3 = \begin{bmatrix} \left(\frac{1}{\sqrt{2}}\right)^3 & \cdots \\ 0 & 1 \end{bmatrix}$

from pattern $\text{tr}(A^n) = \left(\frac{1}{\sqrt{2}}\right)^n + 1$

$\text{tr}(A^{10}) = \left(\frac{1}{\sqrt{2}}\right)^{10} + 1$

$\text{tr}(C) = \text{tr}(A^{10}) = \frac{1}{32} + 1$

$\frac{m}{n} = \frac{33}{32}$

$m + n = 65$


---

## Q12 · Trigonometric Functions · OK · PDF page 8

If $\sum_{r=1}^{13}\left\lbrace\frac{1}{\sin\left(\frac{\pi}{4} + (r - 1)\frac{\pi}{6}\right)\sin\left(\frac{\pi}{4} + \frac{r\pi}{6}\right)}\right\rbrace = a\sqrt{3} + b$, $a, b \in \mathbb{Z}$, then $a^2 + b^2$ is equal to:

- **(A)** 10
- **(B)** 2
- **(C)** 8 ✅
- **(D)** 4

**Answer:** C

**Solution:**

$\sum_{k=1}^{13}\frac{\sin\left[\left(\frac{\pi}{4} + \frac{k\pi}{6}\right) - \left(\frac{\pi}{4} + (k - 1)\frac{\pi}{6}\right)\right]}{\sin\frac{\pi}{6}\left(\sin\left(\frac{\pi}{4} + \frac{k\pi}{6}\right)\sin\left(\frac{\pi}{4} + (k - 1)\frac{\pi}{6}\right)\right)} = 2\sum_{k=1}^{13}\left(\cot\left(\frac{\pi}{4} + (k - 1)\frac{\pi}{6}\right) - \cot\left(\frac{\pi}{4} + \frac{k\pi}{6}\right)\right)$

$= 2\left(\cot\frac{\pi}{4} - \cot\left(\frac{\pi}{4} + \frac{13\pi}{6}\right)\right) = 2\left(1 - \cot\left(\frac{29\pi}{12}\right)\right) = 2\left(1 - \cot\left(\frac{5\pi}{12}\right)\right) = 2(1 - (2 - \sqrt{3})) = 2(-1 + \sqrt{3})$

$= 2(\sqrt{3} - 1)$

$= 2\sqrt{3} - 2 = a\sqrt{3} - b$

a = 2, b = 2

$a^2 + b^2 = 4 + 4 = 8$


---

## Q13 · Integrals · OK · PDF page 8

Let, $f : \mathbb{R} \rightarrow \mathbb{R}$ be a twice differentiable function such that, f(2) = 1. If F(x) = x f(x) for all $x \in \mathbb{R}$, $\int_0^2 xF'(x)\,dx = 6$ and $\int_0^2 x^2F''(x)\,dx = 40$, then $F'(2) + \int_0^2 F(x)\,dx$ is equal to:

- **(A)** 13
- **(B)** 15
- **(C)** 9
- **(D)** 11 ✅

**Answer:** D

> ⚠️ The source's working writes 2 × 1 for 2F(2), which would give −4; since F(2) = 2f(2) = 2, it should be 2 × 2, giving the −2 the source then uses. The answer 11 is right.

**Solution:**

$\int_0^2 xF'(x)\,dx = 6$

$\left(xF(x)\right)_0^2 - \int_0^2 F(x)\,dx = 6$

$2F(2) - 0 - \int_0^2 F(x)\,dx = 6$

$2 \times 1 - \int_0^2 F(x)\,dx = 6$

$\int_0^2 F(x)\,dx = -2$ ...... (i)

and $\int_0^2 x^2F''(x)\,dx = 40$

$\left(x^2F'(x)\right)_0^2 - \int_0^2 2xF'(x)\,dx = 40$

$4F'(2) - 0 - 2 \times 6 = 40$

$\Rightarrow F'(2) = 13$

Hence, $F'(2) + \int_0^2 F(x)\,dx$

$= 13 - (2) = 11$


---

## Q14 · Straight Lines · OK · PDF page 9

Let A, B, C be three points in xy-plane, whose position vector are given by $\sqrt{3}\hat{i} + \hat{j}$, $\hat{i} + \sqrt{3}\hat{j}$ and $a\hat{i} + (1 - a)\hat{j}$ respectively w.r.t. the origin O. If the distance of the point C from the line bisecting the angle between the vectors, $\overrightarrow{OA}$ and $\overrightarrow{OB}$ is $\frac{9}{\sqrt{2}}$, then the sum of all the possible values of 'a' is:

- **(A)** 2
- **(B)** 0
- **(C)** 1 ✅
- **(D)** $\frac{9}{2}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-01-28-s2-mat-q14/1.png" alt="O with A(1, √3, 0) at 60° and B(√3, 1, 0) at 30° to the x-axis, bisector y = x at 15° from each">

A $(1, \sqrt{3}, 0)$  B – $(\sqrt{3}, 1, 0)$

Angle bisector $\equiv y = x$

$\Rightarrow y - x = 0$

distance of point C(a, 1 – a, 0) from line y – x = 0 is $\frac{9}{\sqrt{2}}$

$\left|\frac{1 - a - a}{\sqrt{2}}\right| = \frac{9}{\sqrt{2}}$

$|1 - 2a| = 9$

$1 - 2a = \pm 9 \Rightarrow a = 5$ & $a = -4$

sum = 1


---

## Q15 · Relations and Functions · OK · PDF page 10

Let, $f : \mathbb{R} - \left\lbrace 0 \right\rbrace \rightarrow (-\infty, 1)$ be a polynomial of degree 2, satisfying, $f(x)f\left(\frac{1}{x}\right) = f(x) + f\left(\frac{1}{x}\right)$. If f(K) = –2K, then the sum of squares of all possible values of K is:

- **(A)** 9
- **(B)** 1
- **(C)** 7
- **(D)** 6 ✅

**Answer:** D

**Solution:**

Here, $f(x) = 1 \pm x^2$

But, $1 + x^2$ is rejected, as co-domain is $(-\infty, 1)$

Now, $f(K) = 1 - K^2$

$f(K) = -2K$

$1 - K^2 = -2K$

$K^2 - 2K - 1 = 0$

$\alpha^2 + \beta^2 = 4 - 2 \times (-1) = 6$


---

## Q16 · Complex Numbers and Quadratic Equations · OK · PDF page 10

If, $\alpha + i\beta$ and $\gamma + i\delta$ are the roots of, $x^2 - (3 - 2i)x - (2i - 2) = 0$, $i = \sqrt{-1}$ then, $\alpha\gamma + \beta\delta$ is equal to:

- **(A)** 2 ✅
- **(B)** –2
- **(C)** –6
- **(D)** 6

**Answer:** A

**Solution:**

$x^2 - (3 - 2i)x - (2i - 2) = 0$

$x = \frac{(3 - 2i) \pm \sqrt{(3 - 2i)^2 + 4 \times 1(2i - 2)}}{2}$

$= \frac{(3 - 2i) \pm \sqrt{9 + 4i^2 - 12i + 8i - 8}}{2}$

$= \frac{(3 - 2i) \pm \sqrt{-3 - 4i}}{2}$

$= \frac{(3 - 2i) \pm \sqrt{(1 - 2i)^2}}{2}$

$= \frac{3 - 2i + 1 - 2i}{2}, \frac{3 - 2i - 1 + 2i}{2} = \frac{4 - 4i}{2}, \frac{2}{2}$

$\alpha + i\beta = 2 - 2i$, $\gamma + i\delta = 1$

by comparing

$\alpha = 2$, $\gamma = 1$

$\beta = -2$, $\delta = 0$

$\alpha\gamma + \beta\delta$

$2 \times 1 + 0 = 2$


---

## Q17 · Straight Lines · OK · PDF page 10

Two equal sides of an isosceles triangle are along, –x + 2y = 4 and x + y = 4. If 'm' is the slope of its third side, then the sum of all possible distinct values of 'm' is:

- **(A)** –6
- **(B)** $-2\sqrt{10}$
- **(C)** 12
- **(D)** 6 ✅

**Answer:** D

**Solution:**

Slope of third side is angle bisectors.

So angle bisector parallel to lines (–x + 2y)(x + y) is

$\frac{x^2 - y^2}{-1 - 2} = \frac{xy}{\frac{1}{2}}$

$x^2 - y^2 + 6xy = 0$

$m_1 + m_2 = \frac{-2h}{b} = 6$


---

## Q18 · Sequences and Series · OK · PDF page 11

For positive integers 'n', if, $4a_n = (n^2 + 5n + 6)$ and $S_n = \sum_{k=1}^{n}\left(\frac{1}{a_k}\right)$ then the value of $507\,S_{2025}$ is:

- **(A)** 675 ✅
- **(B)** 540
- **(C)** 1350
- **(D)** 135

**Answer:** A

**Solution:**

$\frac{1}{a_k} = \frac{4}{k^2 + 5k + 6} = \frac{4}{(k + 2)(k + 3)}$

$\frac{1}{a_k} = \frac{4}{(k + 2)} - \frac{4}{(k + 3)}$

$S_n = \frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3} + \ldots + \frac{1}{a_n}$

$S_n = 4\left(\left(\frac{1}{3} - \frac{1}{4}\right) + \left(\frac{1}{4} - \frac{1}{5}\right) + \ldots + \left(\frac{1}{n + 2} - \frac{1}{n + 3}\right)\right)$

$S_n = 4\left(\frac{1}{3} - \frac{1}{n + 3}\right) = 4\left(\frac{n + 3 - 3}{3(n + 3)}\right)$

$S_n = \frac{4n}{3(n + 3)}$

$S_{2025} = \frac{4 \times 2025}{3 \times 2028}$

$507 \times S_{2025} = 675$


---

## Q19 · Relations and Functions · OK · PDF page 11

Let, $f : [0, 3] \rightarrow A$ be defined by, $f(x) = 2x^3 - 15x^2 + 36x + 7$ and $g : [0, \infty) \rightarrow B$ be defined by, $g(x) = \frac{x^{2025}}{x^{2025} + 1}$. If both the functions are onto and $S = \left\lbrace x \in \mathbb{Z} : x \in A \text{ or } x \in B \right\rbrace$ then n(S) is equal to:

- **(A)** 30 ✅
- **(B)** 31
- **(C)** 29
- **(D)** 36

**Answer:** A

**Solution:**

$f'(x) = 6x^2 - 30x + 36$

$f'(x) = 6(x - 2)(x - 3)$

$f(2) = 35,\ f(3) = 34,\ f(0) = 7$

$A \in [7, 35]$

Total number of integers in A = 29.

$g(x) = 1 - \frac{1}{x^{2025} + 1}$

$B \in [0, 1)$

Number of integers in B = 1.

So, total number of integers in the range of $(A \cup B) = 30$.

Because no elements are common in A and B.


---

## Q20 · Probability · OK · PDF page 11

Let S be the set of all the words that can be formed by arranging all the letters of the word GARDEN. From the set S, one word is selected at random. The probability that the selected word will NOT have vowels in alphabetical order is:

- **(A)** $\frac{1}{3}$
- **(B)** $\frac{1}{2}$ ✅
- **(C)** $\frac{2}{3}$
- **(D)** $\frac{1}{4}$

**Answer:** B

**Solution:**

P = 1 – (Vowels in alphabetical order)

$= 1 - \frac{\frac{6!}{2!}}{6!} = 1 - \frac{1}{2} = \frac{1}{2}$


---

## Q21 · Conic Sections · OK · PDF page 12

Let A and B be the two points of intersection of the line, y + 5 = 0 and the mirror image of the parabola, $y^2 = 4x$ with respect to the line, x + y + 4 = 0. If 'd' denotes the distance between A and B, and 'a' denotes the area of $\Delta SAB$, where S is the focus of the parabola, $y^2 = 4x$, then the value of (a + d) is \_\_\_\_\_\_.


**Answer:** 14 (± 0)

**Solution:**

$P : y^2 = 4x$

S(1, 0)

$L_1 = x + y + 4 = 0$

Image of $(t^2, 2t)$ in x + y + 4 = 0 is

$\frac{x - t^2}{1} = \frac{y - 2t}{1} = \frac{-2(t^2 + 2t + 4)}{2}$

$x = -2t - 4,\ y = -t^2 - 4$

$\therefore$ Image of P is $(x + 4)^2 = -4(y + 4)$

at $L_2$: $(x + 4)^2 = -4(-5 + 4)$

$(x + 4)^2 = 4 \quad \therefore x + 4 = \pm 2$

$x = -2, -6$

$\therefore A(-2, -5), B(-6, -5)$

$\therefore AB = 4 = m$

area $\Delta SAB = \frac{1}{2}\begin{vmatrix} 1 & 0 & 1 \\ -2 & -5 & 1 \\ -6 & -5 & 1 \end{vmatrix}$ $(R_3 \rightarrow R_3 - R_2)$

$= \frac{1}{2}\begin{vmatrix} 1 & 0 & 1 \\ -2 & -5 & 1 \\ -4 & 0 & 0 \end{vmatrix} = \frac{1}{2}(-4)(0 + 5) = 10 = n$

$\therefore m + n = 4 + 10 = 14$


---

## Q22 · Differential Equations · OK · PDF page 12

If, y = y(x) is the solution of the differential equation, $\sqrt{4 - x^2}\frac{dy}{dx} = \left(\left(\sin^{-1}\left(\frac{x}{2}\right)\right)^2 - y\right)\sin^{-1}\left(\frac{x}{2}\right)$, $-2 \le x \le 2$, $y(2) = \frac{\pi^2 - 8}{4}$, then $y^2(0)$ is equal to \_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

Given $\Rightarrow \frac{dy}{dx} + \frac{\left(\sin^{-1}\frac{x}{2}\right)y}{\sqrt{4 - x^2}} = \frac{\left(\sin^{-1}\frac{x}{2}\right)^3}{\sqrt{4 - x^2}}$

I.F. $= e^{\int\frac{\sin^{-1}\frac{x}{2}\,dx}{\sqrt{4 - x^2}}} = e^{\frac{\left(\sin^{-1}\frac{x}{2}\right)^2}{2}}$

Solution is

$y \cdot e^{\frac{\left(\sin^{-1}\frac{x}{2}\right)^2}{2}} = \int\frac{\left(\sin^{-1}\frac{x}{2}\right)^3}{\sqrt{4 - x^2}}e^{\frac{\left(\sin^{-1}\frac{x}{2}\right)^2}{2}}dx + C$

$y(2) = \frac{\pi^2 - 8}{4}$

$\left(\frac{\pi^2 - 8}{4}\right)e^{\frac{\pi^2}{8}} = \left(\frac{\pi^2 - 8}{4}\right)e^{\frac{\pi^2}{8}} + C \Rightarrow C = 0$

Now put x = 0

Hence $y^2(0) = 4$


---

## Q23 · Limits and Derivatives · OK · PDF page 13

Let, $f(x) = \lim_{n \to \infty}\sum_{r=0}^{n}\left(\frac{\tan(x/2^{r+1}) + \tan^3(x/2^{r+1})}{1 - \tan^2(x/2^{r+1})}\right)$. Then $\lim_{x \to 0}\frac{e^x - e^{f(x)}}{(x - f(x))}$ is equal to \_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$\because \frac{\tan\theta + \tan^3\theta}{1 - \tan^2\theta} = \frac{\tan\theta}{\cos 2\theta} = \tan 2\theta - \tan\theta$

$\therefore f(x) = \sum_{r=0}^{\infty}\tan\left(\frac{x}{2^r}\right) - \tan\left(\frac{x}{2^{r+1}}\right)$

$\lim_{n \to \infty}\left((\tan x - \tan(x/2)) + (\tan(x/2) - \tan(x/2^2)) + (\tan(x/2^2) - \tan(x/2^3)) + \ldots + (\tan(x/2^n) - \tan(x/2^{n+1}))\right)$

$= \tan x - \tan 0 = \tan x$

$\lim_{x \to 0}\frac{e^x - e^{\tan x}}{x - \tan x}$ $\left(\frac{0}{0}\text{ form}\right)$

$\lim_{x \to 0}e^{\tan x}\left(\frac{e^{x - \tan x} - 1}{x - \tan x}\right) = e^0 \cdot 1 = 1$


---

## Q24 · Permutations and Combinations · OK · PDF page 13

The number of natural numbers, between 212 and 999, such that the sum of their digits is 15, is \_\_\_\_\_\_.


**Answer:** 64 (± 0)

**Solution:**

Coefficients of $x^{15}$ in $(1 + x + x^2 + x^3 + \ldots + x^9)^3$

Coefficients of $x^{15}$ in $\left(\frac{1 - x^{10}}{1 - x}\right)^3$

Coefficients of $x^{15}$ in $(1 - x^{10})^3(1 - x)^{-3}$

Coefficients of $x^{15}$ in $(1 - 3x^{10} + {}^3C_2x^{20} + \ldots)(1 - x)^{-3}$

= (Coefficients of $x^{15}$ in $(1 - x)^{-3}$) – 3(Coefficients of $x^5$ in $(1 - x)^{-3}$)

$= {}^{3+15-1}C_{15} - 3 \cdot {}^{3+5-1}C_5$

$= {}^{17}C_{15} - 3 \cdot {}^7C_5 = \frac{17 \times 16}{2} - \frac{3 \times 7 \times 6}{2} = 17 \times 8 - 9 \times 7 = 73$.

Number less than 212 whose sum of digits is (078, 087, 069, 096, 195, 159, 186, 177, 168).

Required number = 73 – 9 = 64.


---

## Q25 · Sequences and Series · OK · PDF page 14

The interior angles of a polygon with 'n' sides, in an A.P. with common difference 6°. If the largest angle of the polygon is 219°, then 'n' is equal to \_\_\_\_\_\_.


**Answer:** 20 (± 0)

**Solution:**

$a + (n - 1)6 = 219$ ...(i)

$\frac{n}{2}[2a + (n - 1)6] = (n - 2)180^\circ$ ...(ii)

$\frac{n}{2}[a + 219] = (n - 2) \times 180^\circ$

$\frac{n}{2}[219 + 219 - (n - 1)6] = (n - 2) \times 180^\circ$

$\frac{n}{2}[2 \times 219 - (n - 1)6] = (n - 2) \times 180^\circ$

$n[219 - (n - 1)3] = (n - 2) \times 180^\circ$

$n[222 - 3n] = (n - 2) \times 180^\circ$

$222n - 3n^2 = 180n - 360^\circ$

$3n^2 - 222n + 180n - 360 = 0$

$3n^2 - 42n - 360 = 0$

$n^2 - 14n - 120 = 0$

$n = 20$.
