# 4 Apr 2025 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-04-04-s2/resonance_Mathematics-v2.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 2

Let $A = \{-3, -2, -1, 0, 1, 2, 3\}$ and R be a relation on A defined by xRy if and only if $2x - y \in \{0, 1\}$. Let $\ell$ be the number of elements in R. Let m and n be the minimum number of elements required to be added in R to make it reflexive and symmetric relations, respectively. Then $\ell + m + n$ is equal to:

- **(A)** 18
- **(B)** 17 ✅
- **(C)** 16
- **(D)** 15

**Answer:** B

**Solution:**

Let $A = \{-3, -2, -1, 0, 1, 2, 3\}$

$xRy \Rightarrow 2x - y \in \{0, 1\}$

$\therefore R = \{(0, 0), (0, -1), (1, 1), (1, 2), (2, 3), (-1, -2), (-1, -3)\}$

$\ell = 7$

For reflexive, $(-1, -1), (2, 2), (3, 3), (-3, -3), (-2, -2)$ must be added $\therefore m = 5$

For symmetric, $(-1, 0), (3, 2), (2, 1), (-2, -1), (-3, -1)$ must be added $\therefore n = 5$

$\therefore \ell + m + n = 7 + 5 + 5 = 17$


---

## Q2 · Application of Integrals · OK · PDF page 2

A line passing through the point A $(-2, 0)$, touches the parabola P : $y^2 = x - 2$ at the point B in the first quadrant. The area, of the region bounded by the line AB, parabola P and the x-axis, is:

- **(A)** $\frac{7}{3}$
- **(B)** $\frac{8}{3}$ ✅
- **(C)** 3
- **(D)** 2

**Answer:** B

**Solution:**

Let $x - 2 = X$

$y^2 = X$

Point $A' = (-4, 0)$

<img src="images/jeemain-2025-04-04-s2-mat-q2/1.png" alt="Parabola y^2 = X with the tangent from A'(-4, 0) touching it at B(4, y1); the enclosed region is shaded">

$y_1^2 = 4$

$y_1 = 2$

Area = Area of triangle A'CB $-$ Area of parabola of 0 to C (2/3 of area of OCBD)

$= \frac{1}{2} \times 8 \times 2 - \frac{2}{3} \times 4 \times 2 = \frac{8}{3}$


---

## Q3 · Conic Sections · OK · PDF page 3

Let for two distinct values of p the lines $y = x + p$ touch the ellipse $E : \frac{x^2}{4^2} + \frac{y^2}{3^2} = 1$ at the points A and B. Let the line $y = x$ intersect E at the points C and D. Then the area of the quadrilateral ABCD is equal to:

- **(A)** 24 ✅
- **(B)** 48
- **(C)** 20
- **(D)** 36

**Answer:** A

> ⚠️ The source's working points out that the quadrilateral in the order A, B, C, D is not simple; it is ACBD. The area, 24, is unaffected.

**Solution:**

$p = \pm\sqrt{16 \times 1 + 9} = \pm 5$

$y = x \pm 5$

$\frac{xx_1}{16} + \frac{yy_1}{9} = 1$

$-x + y = 5$

$\frac{x_1}{-16} = \frac{y_1}{9} = \frac{1}{5}$

$x_1 = -\frac{16}{5}, y_1 = \frac{9}{5}$

$A = \left(-\frac{16}{5}, \frac{9}{5}\right)$

Similarly $B = \left(\frac{16}{5}, -\frac{9}{5}\right)$

For C & D $\rightarrow \frac{x^2}{16} + \frac{x^2}{9} = 1$

$25x^2 = 144$

$x = \pm\frac{12}{5}$

$C\left(\frac{12}{5}, \frac{12}{5}\right)$ & $D\left(-\frac{12}{5}, -\frac{12}{5}\right)$

It must be ACBD not ABCD

<img src="images/jeemain-2025-04-04-s2-mat-q3/1.png" alt="Ellipse with tangent lines y = x + 5 and y = x - 5 touching at A and B, and the line y = x cutting it at C and D">

$\frac{1}{2}\left|\begin{matrix} \frac{12}{5} & -\frac{16}{5} & -\frac{12}{5} & \frac{16}{5} & \frac{12}{5} \\ \frac{12}{5} & \frac{9}{5} & -\frac{12}{5} & -\frac{9}{5} & \frac{12}{5} \end{matrix}\right|$

$\frac{1}{2}\left[\frac{108 + 192 + 192 + 108 + 108 + 192 + 192 + 108}{25}\right]$

$\frac{1}{50} \times (1200) = 24$

Ans. 1 But Quadrilateral is not ABCD its ACBD.


---

## Q4 · Matrices · OK · PDF page 4

Let the matrix $A = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}$ satisfy $A^n = A^{n-2} + A^2 - I$ for $n \ge 3$. Then the sum of all the elements of $A^{50}$ is:

- **(A)** 39
- **(B)** 44
- **(C)** 52
- **(D)** 53 ✅

**Answer:** D

**Solution:**

$A = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}$

$A^2 = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{bmatrix}$

$A^3 = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$

$A^4 = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 2 & 0 & 1 \end{bmatrix}$

$A^6 = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 3 & 0 & 1 \end{bmatrix}$

$A^{50} = \begin{bmatrix} 1 & 0 & 0 \\ 25 & 1 & 0 \\ 25 & 0 & 1 \end{bmatrix}$

Sum of all elements is 53.

or $A^n - A^{n-2} = A^2 - I$

$A^{50} - A^{48} = A^2 - I$

$A^{48} - A^{46} = A^2 - I$

$A^{46} - A^{44} = A^2 - I$

$\vdots$

$A^4 - A^2 = A^2 - I$

$A^{50} = 25A^2 - 24I$

$A^{50} = 25\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{bmatrix} - 24\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$

$A^{50} = \begin{bmatrix} 1 & 0 & 0 \\ 25 & 1 & 0 \\ 25 & 0 & 1 \end{bmatrix}$

Sum of all elements is 53.


---

## Q5 · Binomial Theorem · OK · PDF page 4

If $1^2 \cdot ({}^{15}C_1) + 2^2 \cdot ({}^{15}C_2) + 3^2 \cdot ({}^{15}C_3) + \ldots + 15^2 \cdot ({}^{15}C_{15}) = 2^m \cdot 3^n \cdot 5^k$, where $m, n, k \in \mathbb{N}$, then $m + n + k$ is equal to:

- **(A)** 18
- **(B)** 21
- **(C)** 20
- **(D)** 19 ✅

**Answer:** D

**Solution:**

$S = \sum_{r=1}^{15} r^2\,{}^{15}C_r = \sum_{r=1}^{15} r^2 \cdot \frac{15}{r} \cdot {}^{14}C_{r-1}$

$= 15\sum_{r=1}^{15} ((r - 1) + 1)\,{}^{14}C_{r-1}$

$= 15\sum_{r=2}^{15} (r - 1) \cdot \frac{14}{r - 1} \cdot {}^{13}C_{r-2} + 15 \cdot \sum_{r=1}^{15} {}^{14}C_{r-1}$

$= 15 \cdot 14 \cdot 2^{13} + 15 \cdot 2^{14}$

$= 3 \cdot 5 \cdot 2 \cdot 7 \cdot 2^{13} + 3 \cdot 5 \cdot 2^{14}$

$= 3 \cdot 5 \cdot 7 \cdot 2^{14} + 3 \cdot 5 \cdot 2^{14}$

$= 3 \cdot 5 \cdot 2^{14}(7 + 1)$

$= 3^1 \cdot 5^1 \cdot 2^{17} = 2^{17} \cdot 3^1 \cdot 5^1$

$\therefore m + n + k = 17 + 1 + 1 = 19$


---

## Q6 · Conic Sections · OK · PDF page 5

The axis of a parabola is the line $y = x$ and its vertex and focus are in the first quadrant at distances $\sqrt{2}$ and $2\sqrt{2}$ units from the origin, respectively. If the point $(1, k)$ lies on the parabola, then a possible value of k is:

- **(A)** 3
- **(B)** 4
- **(C)** 8
- **(D)** 9 ✅

**Answer:** D

**Solution:**

$y = x$ is axis & distances of vertex & focus from origin are $\sqrt{2}$ & $2\sqrt{2}$ respectively.

$OV = \sqrt{2}$

<img src="images/jeemain-2025-04-04-s2-mat-q6/1.png" alt="Parabola with axis y = x, vertex V(1, 1) and focus S(2, 2), and the point P on it">

$V(r\cos\theta, r\sin\theta)$

$V(1, 1), S(2, 2)$

equation of directrix is $x + y + \lambda = 0$; at O, $\lambda = 0$, so $x + y = 0$

$P(1, k)$ lies on parabola

$\therefore SP = PM$

$\sqrt{(2 - 1)^2 + (2 - k)^2} = \left|\frac{1 + k}{\sqrt{2}}\right|$

$1 + 4 - 4k + k^2 = \frac{1 + k^2 + 2k}{2}$

$10 - 8k + 2k^2 = k^2 + 2k + 1$

$k^2 - 10k + 9 = 0$

$k = 1$ and $9$.


---

## Q7 · Sequences and Series · OK · PDF page 5

If the sum of the first 20 terms of the series $\frac{4 \cdot 1}{4 + 3 \cdot 1^2 + 1^4} + \frac{4 \cdot 2}{4 + 3 \cdot 2^2 + 2^4} + \frac{4 \cdot 3}{4 + 3 \cdot 3^2 + 3^4} + \frac{4 \cdot 4}{4 + 3 \cdot 4^2 + 4^4} + \ldots$ is $\frac{m}{n}$, where m and n are coprime, then $m + n$ is equal to:

- **(A)** 420
- **(B)** 421 ✅
- **(C)** 423
- **(D)** 422

**Answer:** B

**Solution:**

Here $t_n = \frac{4n}{4 + 3n^2 + n^4}$

$= 2 \times \frac{2n}{(n^2 + 2)^2 - n^2} = 2 \times \frac{2n}{(n^2 + 2 + n)(n^2 + 2 - n)}$

$= 2\left[\frac{1}{n^2 - n + 2} - \frac{1}{n^2 + n + 2}\right]$

$T_1 = 2\left[\frac{1}{2} - \frac{1}{4}\right]$

$T_2 = 2\left[\frac{1}{4} - \frac{1}{8}\right]$

$T_3 = 2\left[\frac{1}{8} - \frac{1}{14}\right]$

$T_4 = 2\left[\frac{1}{14} - \frac{1}{22}\right]$

$T_{20} = 2\left[\frac{1}{382} - \frac{1}{422}\right]$

$\therefore S_{20} = 2\left[\frac{1}{2} - \frac{1}{422}\right] = \frac{420}{422} = \frac{210}{211} = \frac{m}{n}$

Then $m + n = 421$


---

## Q8 · Relations and Functions · OK · PDF page 6

Let the domains of the functions $f(x) = \log_4 \log_3 \log_7 (8 - \log_2(x^2 + 4x + 5))$ and $g(x) = \sin^{-1}\left(\frac{7x + 10}{x - 2}\right)$ be $(\alpha, \beta)$ and $[\gamma, \delta]$, respectively. Then $\alpha^2 + \beta^2 + \gamma^2 + \delta^2$ is equal to:

- **(A)** 14
- **(B)** 15 ✅
- **(C)** 16
- **(D)** 13

**Answer:** B

**Solution:**

$f(x) = \log_4(\log_3(\log_7(8 - \log_2((x + 2)^2 + 1))))$

$\log_3(\log_7(8 - \log_2((x + 2)^2 + 1))) \gt 0$

$\log_7(8 - \log_2((x + 2)^2 + 1)) \gt 1$

$8 - \log_2((x + 2)^2 + 1) \gt 7^1$

$\log_2((x + 2)^2 + 1) \lt 1$

$(x + 2)^2 + 1 \lt 2$

$(x + 2)^2 - 1 \lt 0$

$(x + 3)(x + 1) \lt 0$

$x \in (-3, -1) \equiv (\alpha, \beta)$

& $-1 \le \frac{7x + 10}{x - 2} \le 1$

$\frac{8x + 8}{x - 2} \ge 0$ & $\frac{6x + 12}{x - 2} \le 0$

$x \in [-2, 1] \equiv [\gamma, \delta]$

$\alpha^2 + \beta^2 + \gamma^2 + \delta^2 = 9 + 1 + 4 + 1 = 15$ Ans.


---

## Q9 · Differential Equations · OK · PDF page 7

If a curve $y = y(x)$ passes through the point $\left(1, \frac{\pi}{2}\right)$ and satisfies the differential equation $(7x^4\cot y - e^x\,\text{cosec}\,y)\frac{dx}{dy} = x^5$, $x \ge 1$, then at $x = 2$, the value of $\cos y$ is:

- **(A)** $\frac{2e^2 + e}{128}$
- **(B)** $\frac{2e^2 - e}{128}$ ✅
- **(C)** $\frac{2e^2 + e}{64}$
- **(D)** $\frac{2e^2 - e}{64}$

**Answer:** B

**Solution:**

$(7x^4\cot y - e^x\,\text{cosec}\,y)\frac{dx}{dy} = x^5$

$\frac{dy}{dx} = \frac{7}{x}\cot y - \frac{e^x}{x^5}\,\text{cosec}\,y$

$\sin y\frac{dy}{dx} - \frac{7}{x}\cos y = \frac{-e^x}{x^5}$

$-\cos y = t$

$\sin y\frac{dy}{dx} = \frac{dt}{dx}$

$\frac{dt}{dx} + \frac{7}{x}t = -\frac{e^x}{x^5}$

I.F. $= e^{\int \frac{7}{x}dx} = e^{7\ln x} = x^7$

Sol. $t \cdot x^7 = -\int x^2 e^x\,dx$

$-\cos y \cdot x^7 = -\left[x^2e^x - 2xe^x + 2e^x\right] + c$

put $x = 1, y = \frac{\pi}{2}$: $0 = -[e] + c \Rightarrow c = e$

put $\cos y \cdot x^7 = \left[x^2e^x - 2xe^x + 2e^x\right] - e$

$\therefore$ at $x = 2$, $\cos y = \frac{2e^2 - e}{128}$


---

## Q10 · Conic Sections · OK · PDF page 8

Let the sum of the focal distances of the point P $(4, 3)$ on the hyperbola $H : \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ be $8\sqrt{\frac{5}{3}}$. If for H, the length of the latus rectum is $\ell$ and the product of the focal distances of the point P is m, then $9\ell^2 + 6m$ is equal to:

- **(A)** 184
- **(B)** 185 ✅
- **(C)** 187
- **(D)** 186

**Answer:** B

**Solution:**

<img src="images/jeemain-2025-04-04-s2-mat-q10/1.png" alt="Hyperbola with foci F1 and F2, directrices x = -a/e and x = a/e, and the point P(4, 3)">

$PF_1 + PF_2 = 8\sqrt{\frac{5}{3}}$ ....(i)

$e\left(4 - \frac{a}{e}\right) + e\left(4 + \frac{a}{e}\right) = 8\sqrt{\frac{5}{3}}$

$8e = 8\sqrt{\frac{5}{3}}$

$e^2 = \frac{5}{3} = 1 + \frac{b^2}{a^2}$

$\frac{b^2}{a^2} = \frac{2}{3}$

$|PF_1 - PF_2| = 2a$ ...(ii)

Equation (i)$^2$ $-$ (ii)$^2$

$4(PF_1 \cdot PF_2) = 64 \times \frac{5}{3} - 4a^2$

$4m = 64 \times \frac{5}{3} - 4a^2$

$m = \frac{80}{3} - a^2$ ...(iii)

$\frac{16}{a^2} - \frac{9}{b^2} = 1$

$16 - 9 \times \frac{3}{2} = a^2$

$a^2 = \frac{5}{2}$

$b^2 = \frac{5}{3}$

$9\ell^2 + 6m = 9 \times \left(\frac{2b^2}{a}\right)^2 + 6\left(\frac{80}{3} - a^2\right)$

$= 9 \times 4 \times \frac{\frac{5}{3} \times \frac{5}{3}}{\frac{5}{2}} + 160 - 3 \times 5$

$= 8 \times 5 + 160 - 15 = 185$ Ans.


---

## Q11 · Application of Derivatives · OK · PDF page 9

Let $a \gt 0$. If the function $f(x) = 6x^3 - 45ax^2 + 108a^2x + 1$ attains its local maximum and minimum values at the points $x_1$ and $x_2$ respectively such that $x_1x_2 = 54$, then $a + x_1 + x_2$ is equal to:

- **(A)** 18 ✅
- **(B)** 13
- **(C)** 24
- **(D)** 15

**Answer:** A

**Solution:**

$f(x) = 6x^3 - 45ax^2 + 108a^2x + 1$

$f'(x) = 18x^2 - 90ax + 108a^2$

$= 18(x^2 - 5ax + 6a^2)$

$= 18(x - 2a)(x - 3a)$

$f'(x)$ is positive for $x \lt 2a$, negative for $2a \lt x \lt 3a$ and positive for $x \gt 3a$: maximum at $2a$, minimum at $3a$.

$2a \times 3a = 54$

$a = 3$

$x_1 = 6, x_2 = 9$

$a + x_1 + x_2 = 18$.


---

## Q12 · Limits and Derivatives · OK · PDF page 9

Let f be a differentiable function on $\mathbf{R}$ such that $f(2) = 1$, $f'(2) = 4$. Let $\lim_{x \to 0}(f(2 + x))^{3/x} = e^{\alpha}$. Then the number of times the curve $y = 4x^3 - 4x^2 - 4(\alpha - 7)x - \alpha$ meets x-axis is:

- **(A)** 1
- **(B)** 3
- **(C)** 0
- **(D)** 2 ✅

**Answer:** D

**Solution:**

$\lim_{x \to 0}(f(2 + x))^{3/x} = e^{\alpha}$

$\alpha = \lim_{x \to 0}(f(2 + x) - 1)\frac{3}{x} = \lim_{x \to 0}\frac{f'(2 + x) \cdot 3}{1} = 3f'(2) = 12$.

Now,

$y = 4x^3 - 4x^2 - 4(5)x - 12$.

$y = 4[(x + 1)^2(x - 3)] = 0$

$x = -1, -1, 3$

So the curve meets the x-axis at two distinct points.


---

## Q13 · Statistics · OK · PDF page 10

Let the mean and the standard deviation of the observations 2, 3, 3, 4, 5, 7, a, b be 4 and $\sqrt{2}$ respectively. Then the mean deviation about the mode of these observations is:

- **(A)** 2
- **(B)** 1 ✅
- **(C)** $\frac{3}{4}$
- **(D)** $\frac{1}{2}$

**Answer:** B

**Solution:**

mean $= \frac{2 + 3 + 3 + 4 + 5 + 7 + a + b}{8} = 4$

$a + b + 24 = 32$

$a + b = 8$ ....(1)

$\sigma^2 = \frac{4 + 9 + 9 + 16 + 25 + 49 + a^2 + b^2}{8} - 16 = 2$

$\frac{a^2 + b^2 + 112}{8} = 18$

$a^2 + b^2 = 144 - 112$

$a^2 + b^2 = 32$

$(a + b)^2 - 2ab = 32$

$64 - 2ab = 32$

$2ab = 32$

$ab = 16$

$\therefore x^2 - 8x + 16 = 0$

$(x - 4)^2 = 0$

$x = 4$

$\therefore a = b = 4$

$\therefore$ observation is 2, 3, 3, 4, 5, 7, 4, 4

Mode = 4

$\therefore$ mean deviation $= \frac{\sum|x_i - \text{mode}|}{n} = \frac{2 + 1 + 1 + 0 + 1 + 3 + 0 + 0}{8} = 1$


---

## Q14 · Complex Numbers and Quadratic Equations · OK · PDF page 11

Let the product of $\omega_1 = (8 + i)\sin\theta + (7 + 4i)\cos\theta$ and $\omega_2 = (1 + 8i)\sin\theta + (4 + 7i)\cos\theta$ be $\alpha + i\beta$, $i = \sqrt{-1}$. Let p and q be the maximum and the minimum value of $\alpha + \beta$ respectively. Then $p + q$ is equal to:

- **(A)** 130 ✅
- **(B)** 150
- **(C)** 160
- **(D)** 140

**Answer:** A

**Solution:**

$\omega_1\omega_2 = ((8 + i)\sin\theta + (7 + 4i)\cos\theta)((1 + 8i)\sin\theta + (4 + 7i)\cos\theta)$

$= [(8\sin\theta + 7\cos\theta) + i(\sin\theta + 4\cos\theta)][(4\cos\theta + \sin\theta) + i(7\cos\theta + 8\sin\theta)]$

$= (a + bi)(b + ai)$

$= ab - ab + i(a^2 + b^2)$

$= i(64\sin^2\theta + 49\cos^2\theta + 112\cos\theta\sin\theta + \sin^2\theta + 16\cos^2\theta + 8\sin\theta\cos\theta)$

$= i(65\sin^2\theta + 65\cos^2\theta + 120\sin\theta\cos\theta)$

$= i(65 + 60\sin 2\theta)$

$\alpha + \beta = 65 + 60\sin 2\theta$

$p = 125, q = 5$

Then, $p + q = 130$.


---

## Q15 · Three Dimensional Geometry · OK · PDF page 11

Let the values of p, for which the shortest distance between the lines $\frac{x + 1}{3} = \frac{y}{4} = \frac{z}{5}$, $\vec{r} = (p\hat{i} + 2\hat{j} + \hat{k}) + \lambda(2\hat{i} + 3\hat{j} + 4\hat{k})$ is $\frac{1}{\sqrt{6}}$, be a, b, $(a \lt b)$. Then the length of the latus rectum of the ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ is:

- **(A)** $\frac{2}{3}$ ✅
- **(B)** 18
- **(C)** 9
- **(D)** $\frac{3}{2}$

**Answer:** A

**Solution:**

$\frac{x + 1}{3} = \frac{y}{4} = \frac{z}{5}$

$\frac{x - p}{2} = \frac{y - 2}{3} = \frac{z - 1}{4}$

$\left|\frac{\overrightarrow{AB} \cdot (\vec{r} \times \vec{q})}{|\vec{r} \times \vec{q}|}\right| = \frac{1}{\sqrt{6}}$

$A \equiv (-1, 0, 0)$, $B \equiv (p, 2, 1)$

$\overrightarrow{AB} = (p + 1)\hat{i} + 2\hat{j} + \hat{k}$

$\vec{r} = 3\hat{i} + 4\hat{j} + 5\hat{k}$

$\vec{q} = 2\hat{i} + 3\hat{j} + 4\hat{k}$

$\vec{r} \times \vec{q} = \hat{i} - 2\hat{j} + \hat{k}$

$\frac{(p + 1) - 4 + 1}{\sqrt{1 + 4 + 1}} = \pm\frac{1}{\sqrt{6}}$

$p - 2 = \pm 1$

$p = 3 = b$ or $p = 1 = a$

$\frac{x^2}{1} + \frac{y^2}{9} = 1$

L.R. $= 2 \times \frac{1}{3} = \frac{2}{3}$


---

## Q16 · Three Dimensional Geometry · OK · PDF page 12

Let A be the point of intersection of the lines $L_1 : \frac{x - 7}{1} = \frac{y - 5}{0} = \frac{z - 3}{-1}$ and $L_2 : \frac{x - 1}{3} = \frac{y + 3}{4} = \frac{z + 7}{5}$. Let B and C be the points on the lines $L_1$ and $L_2$ respectively such that $AB = AC = \sqrt{15}$. Then the square of the area of the triangle ABC is:

- **(A)** 60
- **(B)** 57
- **(C)** 54 ✅
- **(D)** 63

**Answer:** C

**Solution:**

Angle between given line

$\cos\theta = \left|\frac{3 + 0 - 5}{\sqrt{2}\sqrt{50}}\right| = \frac{2}{10} = \frac{1}{5}$

$\sin\theta = \sqrt{1 - \frac{1}{25}} = \sqrt{\frac{24}{25}} = \frac{2\sqrt{6}}{5}$

$\therefore$ Area $= 3\sqrt{6}$

$\Rightarrow (\text{Area})^2 = 54$.


---

## Q17 · Conic Sections · OK · PDF page 12

The centre of a circle C is at the centre of the ellipse $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $a \gt b$. Let C pass through the foci $F_1$ and $F_2$ of E such that the circle C and the ellipse E intersect at four points. Let P be one of these four points. If the area of the triangle $PF_1F_2$ is 30 and the length of the major axis of E is 17, then the distance between the foci of E is:

- **(A)** 26
- **(B)** $\frac{13}{2}$
- **(C)** 13 ✅
- **(D)** 12

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-04-04-s2-mat-q17/1.png" alt="Ellipse with a circle through its foci F1 and F2, meeting at the point P">

$\frac{1}{2}(PF_1 \times PF_2) = 30$

$\Rightarrow PF_1 \cdot PF_2 = 60$

$\because 2a = 17$

$\therefore PF_1 + PF_2 = 2a = 17$

$(PF_1)^2 + (PF_2)^2 + 120 = 289$

$F_1F_2 = \sqrt{(PF_1)^2 + (PF_2)^2} = \sqrt{169} = 13$.


---

## Q18 · Inverse Trigonometric Functions · OK · PDF page 13

The sum of the infinite series $\cot^{-1}\left(\frac{7}{4}\right) + \cot^{-1}\left(\frac{19}{4}\right) + \cot^{-1}\left(\frac{39}{4}\right) + \cot^{-1}\left(\frac{67}{4}\right) + \ldots$ is :

- **(A)** $\frac{\pi}{2} - \tan^{-1}\left(\frac{1}{2}\right)$ ✅
- **(B)** $\frac{\pi}{2} - \cot^{-1}\left(\frac{1}{2}\right)$
- **(C)** $\frac{\pi}{2} + \cot^{-1}\left(\frac{1}{2}\right)$
- **(D)** $\frac{\pi}{2} + \tan^{-1}\left(\frac{1}{2}\right)$

**Answer:** A

**Solution:**

$\sum_{r=1}^{\infty}\cot^{-1}\left(r^2 + \frac{3}{4}\right)$

$T_r = \cot^{-1}\left(r^2 + \frac{3}{4}\right) = \tan^{-1}\left(\frac{1}{r^2 + \frac{3}{4}}\right) = \tan^{-1}\left(\frac{1}{1 + r^2 - \frac{1}{4}}\right) = \tan^{-1}\left(\frac{\left(r + \frac{1}{2}\right) - \left(r - \frac{1}{2}\right)}{1 + \left(r + \frac{1}{2}\right)\left(r - \frac{1}{2}\right)}\right)$

$= \tan^{-1}\left(r + \frac{1}{2}\right) - \tan^{-1}\left(r - \frac{1}{2}\right)$

$T_1 = \tan^{-1}\left(\frac{3}{2}\right) - \tan^{-1}\left(\frac{1}{2}\right)$

$T_2 = \tan^{-1}\left(\frac{5}{2}\right) - \tan^{-1}\left(\frac{3}{2}\right)$

$T_3 = \tan^{-1}\left(\frac{7}{2}\right) - \tan^{-1}\left(\frac{5}{2}\right)$

$\vdots$

$T_n = \tan^{-1}\left(n + \frac{1}{2}\right) - \tan^{-1}\left(n - \frac{1}{2}\right)$

$\sum T_n = \tan^{-1}\left(n + \frac{1}{2}\right) - \tan^{-1}\left(\frac{1}{2}\right)$

$\sum_{n=1}^{\infty}T_n = \frac{\pi}{2} - \tan^{-1}\frac{1}{2}$


---

## Q19 · Sequences and Series · OK · PDF page 14

Consider two sets A and B, each containing three numbers in A.P. Let the sum and the product of the elements of A be 36 and p respectively and the sum and the product of the elements of B be 36 and q respectively. Let d and D be the common differences of AP's in A and B respectively such that $D = d + 3$, $d \gt 0$. If $\frac{p + q}{p - q} = \frac{19}{5}$, then $p - q$ is equal to:

- **(A)** 540 ✅
- **(B)** 630
- **(C)** 450
- **(D)** 600

**Answer:** A

**Solution:**

$A \equiv \{12 - d, 12, 12 + d\}$

$B = \{9 - d, 12, 15 + d\}$

$\frac{p + q}{p - q} = \frac{19}{5}$, $\frac{p}{q} = \frac{12}{7}$

$\frac{(12 - d)(12)(12 + d)}{(9 - d)(12)(15 + d)} = \frac{12}{7}$

$d = 6$

$A = \{6, 12, 18\}$, $B = \{3, 12, 21\}$

$p - q = 6 \times 12 \times 18 - 3 \times 12 \times 21$

$= 12 \times 3 \times 3\,(12 - 7) = 540$ Ans.


---

## Q20 · Integrals · OK · PDF page 14

Let $f(x) + 2f\left(\frac{1}{x}\right) = x^2 + 5$ and $2g(x) - 3g\left(\frac{1}{2}\right) = x$, $x \gt 0$. If $\alpha = \int_1^2 f(x)\,dx$, and $\beta = \int_1^2 g(x)\,dx$, then the value of $9\alpha + \beta$ is :

- **(A)** 10
- **(B)** 11 ✅
- **(C)** 0
- **(D)** 1

**Answer:** B

**Solution:**

$f(x) + 2f\left(\frac{1}{x}\right) = x^2 + 5$

$f\left(\frac{1}{x}\right) + 2f(x) = \frac{1}{x^2} + 5$

$f(x) + 2\left(-2f(x) + \frac{1}{x^2} + 5\right) = x^2 + 5$

$-3f(x) = -\frac{2}{x^2} - 5 + x^2$

$f(x) = \frac{1}{3}\left(\frac{2}{x^2} + 5 - x^2\right)$

$9\alpha = 9\int_1^2 \frac{1}{3}\left(\frac{2}{x^2} + 5 - x^2\right)dx$

$= 3\left[5x - \frac{2}{x} - \frac{x^3}{3}\right]_1^2$

$= 3\left[10 - 1 - \frac{8}{3} - 5 + 2 + \frac{1}{3}\right]$

$= 3\left[6 - \frac{7}{3}\right]$

$= 11$

and $2g(x) - 3g\left(\frac{1}{2}\right) = x$

$\therefore 2g\left(\frac{1}{2}\right) - 3g\left(\frac{1}{2}\right) = \frac{1}{2}$

$g\left(\frac{1}{2}\right) = -\frac{1}{2}$

$2g(x) = x - \frac{3}{2}$

$g(x) = \frac{2x - 3}{4}$

$\beta = \frac{1}{4}\int_1^2 (2x - 3)\,dx = \frac{1}{4}\left[x^2 - 3x\right]_1^2 = 0$

So $9\alpha + \beta = 11 + 0 = 11$


---

## Q21 · Complex Numbers and Quadratic Equations · OK · PDF page 15

If $\alpha$ is a root of the equation $x^2 + x + 1 = 0$ and $\sum_{k=1}^{n}\left(\alpha^k + \frac{1}{\alpha^k}\right)^2 = 20$, then n is equal to \_\_\_\_\_\_\_\_.


**Answer:** 11 (± 0)

**Solution:**

$x^2 + x + 1 = 0$: roots $\omega, \omega^2 = \alpha$

$\sum_{k=1}^{n}\left(\omega^k + \frac{1}{\omega^k}\right)^2 = 20$

$\left(\omega + \frac{1}{\omega}\right)^2 + \left(\omega^2 + \frac{1}{\omega^2}\right)^2 + \left(\omega^3 + \frac{1}{\omega^3}\right)^2 + \ldots = 20$

$(-1)^2 + (-1)^2 + (2)^2 + \ldots = 20$

$(1 + 1 + 4) + (1 + 1 + 4) + (1 + 1 + 4) + 1 + 1 = 20$

$n = 11$


---

## Q22 · Integrals · OK · PDF page 16

If $\int \frac{\left(\sqrt{1 + x^2} + x\right)^{10}}{\left(\sqrt{1 + x^2} - x\right)^9}\,dx = \frac{1}{m}\left(\left(\sqrt{1 + x^2} + x\right)^n\left(n\sqrt{1 + x^2} - x\right)\right) + C$ where C is the constant of integration and $m, n \in \mathbb{N}$, then $m + n$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 379 (± 0)

**Solution:**

$\frac{\left(\sqrt{1 + x^2} + x\right)^{10}}{\left(\sqrt{1 + x^2} - x\right)^9} \times \frac{\left(\sqrt{1 + x^2} + x\right)^9}{\left(\sqrt{1 + x^2} + x\right)^9}$

$\int\left(\sqrt{1 + x^2} + x\right)^{19}dx$

$x = \tan\theta$

$dx = \sec^2\theta\,d\theta$

$\int(\sec\theta + \tan\theta)^{19} \cdot \sec^2\theta\,d\theta$

$\sec\theta + \tan\theta = t$

$\sec\theta - \tan\theta = \frac{1}{t}$

$\tan\theta = \frac{1}{2}\left(t - \frac{1}{t}\right)$

$\sec^2\theta\,d\theta = \frac{1}{2}\left(1 + \frac{1}{t^2}\right)dt$

$\frac{1}{2}\int t^{19}\left(1 + \frac{1}{t^2}\right)dt = \frac{1}{2}\left[\frac{t^{20}}{20} + \frac{t^{18}}{18}\right] + C$

$= \frac{1}{2}\left[\frac{(\sec\theta + \tan\theta)^{20}}{20} + \frac{(\sec\theta + \tan\theta)^{18}}{18}\right] + C$

$= \frac{1}{2}\left[\frac{\left(\sqrt{x^2 + 1} + x\right)^{20}}{20} + \frac{\left(\sqrt{x^2 + 1} + x\right)^{18}}{18}\right] + C$

$= \frac{1}{360}\left(\sqrt{x^2 + 1} + x\right)^{19}\left[9\left(\sqrt{x^2 + 1} + x\right) + 10\left(\sqrt{x^2 + 1} - x\right)\right] + C$

$= \frac{1}{360}\left(\left(\sqrt{1 + x^2} + x\right)^{19}\left(19\sqrt{1 + x^2} - x\right)\right) + C$

$m = 360$ and $n = 19$.

So, $m + n = 379$.


---

## Q23 · Vector Algebra · OK · PDF page 17

Let the three sides of a triangle ABC be given by the vectors $2\hat{i} - \hat{j} + \hat{k}$, $\hat{i} - 3\hat{j} - 5\hat{k}$ and $3\hat{i} - 4\hat{j} - 4\hat{k}$. Let G be the centroid of the triangle ABC. Then $6\left(|\overrightarrow{AG}|^2 + |\overrightarrow{BG}|^2 + |\overrightarrow{CG}|^2\right)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 164 (± 0)

**Solution:**

$|\overrightarrow{AB}| = \sqrt{4 + 1 + 1} = \sqrt{6} = c$

$|\overrightarrow{BC}| = \sqrt{1 + 9 + 25} = \sqrt{35} = a$

$|\overrightarrow{CA}| = \sqrt{9 + 16 + 16} = \sqrt{41} = b$

$AG = \frac{2}{3}$ Median

$(AG)^2 = \frac{4}{9}m_1^2$

$6\left((AG)^2 + (BG)^2 + (CG)^2\right) = 6 \times \frac{4}{9}\left(m_1^2 + m_2^2 + m_3^2\right) = \frac{8}{3} \times \frac{3}{4}\left(a^2 + b^2 + c^2\right) = 2(6 + 35 + 41) = 164$.


---

## Q24 · Permutations and Combinations · OK · PDF page 17

Let m and n, $(m \lt n)$, be two 2-digit numbers. Then the total numbers of pairs (m, n), such that gcd (m, n) = 6, is \_\_\_\_\_\_\_\_.


**Answer:** 64 (± 0)

**Solution:**

g.c.d $(m, n) = 6$

Let $m = 6a$ and $n = 6b$

$\because m \lt n \Rightarrow a \lt b$ and gcd of $(a, b) = 1$

$b \le 16, a \ge 2$

$\therefore a, b \in (2, 3, 4, 5, \ldots, 16)$

<table><tr><th>a</th><th>b</th><th>Count</th></tr><tr><td>2</td><td>3, 5, ..., 15</td><td>7</td></tr><tr><td>3</td><td>4, 5, 7, 8, 10, 11, 13, 14, 16</td><td>9</td></tr><tr><td>4</td><td>5, 7, 9, 11, 13, 15</td><td>6</td></tr><tr><td>5</td><td>6, 7, 8, 9, 12, 13, 14, 16</td><td>9</td></tr><tr><td>6</td><td>7, 11, 13</td><td>3</td></tr><tr><td>7</td><td>8, 9, 10, 11, 12, 13, 15, 16</td><td>8</td></tr><tr><td>8</td><td>9, 11, 13, 15</td><td>4</td></tr><tr><td>9</td><td>10, 11, 13, 14, 16</td><td>5</td></tr><tr><td>10</td><td>11, 13</td><td>2</td></tr><tr><td>11</td><td>12, 13, 14, 15, 16</td><td>5</td></tr><tr><td>12</td><td>13</td><td>1</td></tr><tr><td>13</td><td>14, 15, 16</td><td>3</td></tr><tr><td>14</td><td>15</td><td>1</td></tr><tr><td>15</td><td>16</td><td>1</td></tr></table>

Total = 64.


---

## Q25 · Probability · OK · PDF page 18

A card from a pack of 52 cards is lost. From the remaining 51 cards, n cards are drawn and are found to be spades. If the probability of the lost card to be a spade is $\frac{11}{50}$, then n is equal to \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

n cards are drawn & are found all spade

remaining spade cards $= 13 - n$

remaining total card $= 52 - n$

$\frac{{}^{13-n}C_1}{{}^{52-n}C_1} = \frac{11}{50}$

$50(13 - n) = 11(52 - n)$

$n = 2$
