# 28 Jun 2022 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-06-28-s2/resonance_Mathematics.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 2

Let $R_1 = \{(a, b) \in \mathbb{N} \times \mathbb{N} : |a - b| \le 13\}$ and $R_2 = \{(a, b) \in \mathbb{N} \times \mathbb{N} : |a - b| \ne 13\}$. Then on $\mathbb{N}$:

- **(A)** Both $R_1$ and $R_2$ are equivalence relations
- **(B)** Neither $R_1$ nor $R_2$ is an equivalence relation ✅
- **(C)** $R_1$ is an equivalence relation but $R_2$ is not
- **(D)** $R_2$ is an equivalence relation but $R_1$ is not

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

Let $f(x)$ be a quadratic polynomial such that $f(-2) + f(3) = 0$. If one of the roots of $f(x) = 0$ is $-1$, then the sum of the roots of $f(x) = 0$ is equal to:

- **(A)** $\frac{11}{3}$ ✅
- **(B)** $\frac{7}{3}$
- **(C)** $\frac{13}{3}$
- **(D)** $\frac{14}{3}$

**Answer:** A

**Solution:**

Let $f(x) = ax^2 + bx + c = a(x + 1)(x - \alpha)$

$f(-2) = a(-1)(-2 - \alpha) = a(2 + \alpha)$

$f(3) = a(4)(3 - \alpha) = 4a(3 - \alpha)$

$f(-2) + f(3) = 0 \Rightarrow a(2 + \alpha + 12 - 4\alpha) = 0$

$\Rightarrow a \ne 0,\ -3\alpha + 14 = 0 \Rightarrow \alpha = \frac{14}{3}$

roots are $-1,\ \frac{14}{3}$

sum of roots $= -1 + \frac{14}{3} = \frac{11}{3}$


---

## Q3 · Permutations and Combinations · OK · PDF page 2

The number of ways to distribute 30 identical candies among four children $C_1, C_2, C_3$ and $C_4$ so that $C_2$ receives atleast 4 and atmost 7 candies, $C_3$ receives atleast 2 and atmost 6 candies, is equal to:

- **(A)** 205
- **(B)** 615
- **(C)** 510
- **(D)** 430 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q4 · Binomial Theorem · OK · PDF page 3

The term independent of $x$ in the expansion of $(1 - x^2 + 3x^3)\left(\frac{5}{2}x^3 - \frac{1}{5x^2}\right)^{11}$, $x \ne 0$ is:

- **(A)** $\frac{7}{40}$
- **(B)** $\frac{33}{200}$ ✅
- **(C)** $\frac{39}{200}$
- **(D)** $\frac{11}{50}$

**Answer:** B

**Solution:**

$(1 - x^2 + 3x^3)\left({}^{11}C_r\left(\frac{5}{2}x^3\right)^{11-r}\left(-\frac{1}{5x^2}\right)^r\right)$

$(1 - x^2 + 3x^3)\left({}^{11}C_r\left(\frac{5}{2}\right)^{11-r}\left(-\frac{1}{5}\right)^r (x)^{33-5r}\right)$

$33 - 5r \ne 0$

$33 - 5r = -2$

$r = 7$

$33 - 5r \ne -3$

term independent of $x$ is $= -\,{}^{11}C_7\left(\frac{5}{2}\right)^4\left(\frac{-1}{5}\right)^7$

$= \frac{11 \times 10 \times 9 \times 8}{24} \times \frac{5^4}{16} \times \frac{1}{5^7}$

$= \frac{33}{200}$


---

## Q5 · Sequences and Series · OK · PDF page 3

If $n$ arithmetic means are inserted between $a$ and 100 such that the ratio of the first mean to the last mean is $1 : 7$ and $a + n = 33$, then the value of $n$ is:

- **(A)** 21
- **(B)** 22
- **(C)** 23 ✅
- **(D)** 24

**Answer:** C

**Solution:**

If $d$ is common difference then $100 = a + (n + 1)d$

$d = \frac{100 - a}{n + 1}$

$\frac{A_1}{A_n} = \frac{a + d}{100 - d} = \frac{1}{7}$

$\Rightarrow \frac{a + \frac{100 - a}{n + 1}}{100 - \frac{100 - a}{n + 1}} = \frac{1}{7}$

$\Rightarrow \frac{an + 100}{100n + a} = \frac{1}{7}$

$\Rightarrow 7an + 700 = 100n + a$

$\Rightarrow 7(33 - n)n + 700 = 100n + 33 - n$

$\Rightarrow 7n^2 - 132n - 667 = 0$

$\Rightarrow n = 23$


---

## Q6 · Continuity and Differentiability · OK · PDF page 3

Let $f, g : \mathbb{R} \to \mathbb{R}$ be functions defined by

$f(x) = \begin{cases} [x], & x \lt 0 \\ |1 - x|, & x \ge 0 \end{cases}$ and $g(x) = \begin{cases} e^x - x, & x \lt 0 \\ (x - 1)^2 - 1, & x \ge 0 \end{cases}$

where $[x]$ denote the greatest integer less than or equal to $x$. Then, the function $f \circ g$ is discontinuous at exactly:

- **(A)** one point
- **(B)** two points ✅
- **(C)** three points
- **(D)** four points

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q7 · Integrals · OK · PDF page 3

Let $f : \mathbb{R} \to \mathbb{R}$ be a differentiable function such that $f\left(\frac{\pi}{4}\right) = \sqrt{2},\ f\left(\frac{\pi}{2}\right) = 0$ and $f'\left(\frac{\pi}{2}\right) = 1$ and let $g(x) = \int_x^{\pi/4}\left(f'(t)\sec t + \tan t \sec t\, f(t)\right)dt$ for $x \in \left[\frac{\pi}{4}, \frac{\pi}{2}\right)$. Then $\lim_{x \to \left(\frac{\pi}{2}\right)^-} g(x)$ is equal to:

- **(A)** 2
- **(B)** 3 ✅
- **(C)** 4
- **(D)** -3

**Answer:** B

**Solution:**

$g(x) = \int_x^{\pi/4} d(f(t)\sec t) = \left(f(t)\sec t\right)_x^{\pi/4}$

$= f\left(\frac{\pi}{4}\right)\sec\frac{\pi}{4} - f(x)\sec x$

$= 2 - \frac{f(x)}{\cos x}$

$\lim_{x \to \frac{\pi}{2}^-} g(x) = \lim_{x \to \frac{\pi}{2}^-}\left(2 - \frac{f(x)}{\cos x}\right) = 2 - \lim_{x \to \frac{\pi}{2}^-}\frac{f(x)}{\cos x}\ \ \left(\frac{0}{0}\text{ form}\right)$

$= 2 - \lim_{x \to \frac{\pi}{2}^-}\frac{f'(x)}{-\sin x} = 2 + \frac{f'\left(\frac{\pi}{2}\right)}{\sin\frac{\pi}{2}}$

$= 2 + 1 = 3$


---

## Q8 · Integrals · OK · PDF page 4

Let $f : \mathbb{R} \to \mathbb{R}$ be a continuous function satisfying $f(x) + f(x + k) = n$, for all $x \in \mathbb{R}$ where $k \gt 0$ and $n$ is a positive integer. If $I_1 = \int_0^{4nk} f(x)dx$ and $I_2 = \int_{-k}^{3k} f(x)dx$, then:

- **(A)** $I_1 + 2I_2 = 4nk$
- **(B)** $I_1 + 2I_2 = 2nk$
- **(C)** $I_1 + nI_2 = 4n^2k$ ✅
- **(D)** $I_1 + nI_2 = 6n^2k$

**Answer:** C

**Solution:**

$f(x) + f(x + k) = n$ ...(1)

put $x \to x + k$

$f(x + k) + f(x + 2k) = n$ ...(2)

subtract $f(x) - f(x + 2k) = 0$

period is $2k$

Now, $I_1 = \int_0^{4nk} f(x)dx$

$= 2n\int_0^{2k} f(x)dx$

$I_2 = \int_{-k}^{3k} f(x)dx = 2\int_0^{2k} f(x)dx$

$I_1 + I_2 = (2n + 2)\int_0^{2k} f(x)dx$

$= (2n + 2)\left[\int_0^k f(x)dx + \int_k^{2k} f(x)dx\right]$

$= (2n + 2)\left[\int_0^k f(x)dx + \int_0^k f(x + k)dx\right]$

$= (2n + 2)\left[\int_0^k \left(f(x) + f(x + k)\right)dx\right]$

$= (2n + 2)nk$

Similarly for $I_1 + 2I_2 = (2n + 4)nk$

$I_1 + nI_2 = 4n^2k$


---

## Q9 · Application of Integrals · OK · PDF page 6

The area of the bounded region enclosed by the curve $y = 3 - \left|x - \frac{1}{2}\right| - |x + 1|$ and the x-axis is:

- **(A)** $\frac{9}{4}$
- **(B)** $\frac{45}{16}$
- **(C)** $\frac{27}{8}$ ✅
- **(D)** $\frac{63}{16}$

**Answer:** C

**Solution:**

$y = 3 - |x + 1| - \left|x - \frac{1}{2}\right|$

$y = \begin{cases} 3 + x + 1 + x - \frac{1}{2}, & x \lt -1 \\ 3 - x - 1 + x - \frac{1}{2}, & -1 \le x \le \frac{1}{2} \\ 3 - x - 1 - x + \frac{1}{2}, & x \ge \frac{1}{2} \end{cases}$

$y = \begin{cases} 2x + \frac{7}{2}, & x \lt -1 \\ \frac{3}{2}, & -1 \le x \le \frac{1}{2} \\ -2x + \frac{5}{2}, & x \ge \frac{1}{2} \end{cases}$

<img src="images/jeemain-2022-06-28-s2-mat-q9/1.png" alt="Graph of the region: a rectangle between x = -1 and x = 1/2 with height 3/2, with a sloping line from D(-7/4, 0) up to (-1, 3/2) on the left and a sloping line from (1/2, 3/2) down to (5/4, 0) on the right, both meeting the x-axis">

Required area $= \frac{3}{2} \times \frac{3}{2} + \frac{1}{2}\left(\frac{3}{2} \times \frac{3}{4}\right) + \frac{1}{2}\left(\frac{3}{2} \times \frac{3}{4}\right)$

$= \frac{9}{4} + \frac{1}{2}\cdot\frac{9}{8} + \frac{1}{2}\cdot\frac{9}{8}$

$= \frac{9}{4} + \frac{9}{16} + \frac{9}{16} = \frac{27}{8}$


---

## Q10 · Differential Equations · OK · PDF page 7

Let $x = x(y)$ be the solution of the differential equation $2y\,e^{x/y^2}dx + \left(y^2 - 4xe^{x/y^2}\right)dy = 0$ such that $x(1) = 0$. Then, $x(e)$ is equal to:

- **(A)** $e\log_e(2)$
- **(B)** $-e\log_e(2)$
- **(C)** $e^2\log_e(2)$
- **(D)** $-e^2\log_e(2)$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q11 · Differential Equations · OK · PDF page 7

Let the slope of the tangent to a curve $y = f(x)$ at $(x, y)$ be given by $2\tan x(\cos x - y)$. If the curve passes through the point $\left(\frac{\pi}{4}, 0\right)$, then the value of $\int_0^{\pi/2} y\,dx$ is equal to:

- **(A)** $(2 - \sqrt{2}) + \frac{\pi}{\sqrt{2}}$
- **(B)** $2 - \frac{\pi}{\sqrt{2}}$ ✅
- **(C)** $(2 + \sqrt{2}) + \frac{\pi}{\sqrt{2}}$
- **(D)** $2 + \frac{\pi}{\sqrt{2}}$

**Answer:** B

**Solution:**

Slope of tangent $\Rightarrow \frac{dy}{dx} = 2\tan x(\cos x - y)$

$\Rightarrow \frac{dy}{dx} + 2\tan x \cdot y = 2\sin x$

I.F. $= e^{\int 2\tan x\,dx} = e^{2\ln\sec x} = e^{\ln\sec^2 x} = \sec^2 x$

solution of equation

$y\sec^2 x = \int \sec^2 x \cdot 2\sin x\,dx + C$

$\Rightarrow y\sec^2 x = 2\int \sec x\tan x\,dx + C$

$\Rightarrow y\sec^2 x = 2\sec x + C$

$\because$ curve passes through $\left(\frac{\pi}{4}, 0\right)$

$0 = 2\sec\frac{\pi}{4} + C$

$C = -2\sqrt{2}$

$\Rightarrow$ curve $y\sec^2 x = 2\sec x - 2\sqrt{2}$

$\Rightarrow y = 2\cos x - 2\sqrt{2}\cos^2 x = 2\cos x - \sqrt{2}(1 + \cos 2x)$

$\int_0^{\pi/2} f(x)dx = \int_0^{\pi/2}\left(2\cos x - \sqrt{2} - \sqrt{2}\cos 2x\right)dx = \left(2\sin x - \sqrt{2}x - \frac{\sin 2x}{\sqrt{2}}\right)_0^{\pi/2}$

$\Rightarrow \left(2(1) - \sqrt{2}\cdot\frac{\pi}{2} - 0\right) - (0 - 0 - 0) = 2 - \frac{\pi}{\sqrt{2}}$


---

## Q12 · Straight Lines · OK · PDF page 7

Let a triangle be bounded by the lines $L_1: 2x + 5y = 10$; $L_2: -4x + 3y = 12$ and the line $L_3$, which passes through the point $P(2, 3)$, intersects $L_2$ at $A$ and $L_1$ at $B$. If the point $P$ divides the line-segment $AB$, internally in the ratio $1 : 3$, then the area of the triangle is equal to:

- **(A)** $\frac{110}{13}$
- **(B)** $\frac{132}{13}$ ✅
- **(C)** $\frac{142}{13}$
- **(D)** $\frac{151}{13}$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q13 · Conic Sections · OK · PDF page 7

Let $a \gt 0,\ b \gt 0$. Let $e$ and $l$ respectively be the eccentricity and length of the latus rectum of the hyperbola $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. Let $e'$ and $l'$ respectively be the eccentricity and length of the latus rectum of its conjugate hyperbola. If $e^2 = \frac{11}{14}l$ and $(e')^2 = \frac{11}{8}l'$, then the value of $77a + 44b$ is equal to:

- **(A)** 100
- **(B)** 110
- **(C)** 120
- **(D)** 130 ✅

**Answer:** D

**Solution:**

$e^2 = \frac{11}{14}\ell \Rightarrow 1 + \frac{b^2}{a^2} = \frac{11}{14}\cdot\frac{2b^2}{a}$

$= a^2 + b^2 = \frac{11b^2 a}{7}$

$\Rightarrow 7a^2 + 7b^2 = 11ab^2$ .........(1)

$\because (e')^2 = \frac{11}{8}\ell' \Rightarrow 1 + \frac{a^2}{b^2} = \frac{11}{8}\cdot\frac{2a^2}{b}$

$\Rightarrow a^2 + b^2 = \frac{11}{4}a^2 b$

$\Rightarrow 4a^2 + 4b^2 = 11a^2 b$ .........(2)

equation (1) and (2)

$\frac{7}{4} = \frac{b}{a}$

$\because 1 + \frac{b^2}{a^2} = \frac{11 b^2}{7 a} \Rightarrow 1 + \frac{49}{16} = \frac{11}{7} \times \frac{7}{4} \times b$

$\Rightarrow b = \frac{65}{44} \Rightarrow 44b = 65$

$\because 1 + \frac{a^2}{b^2} = 1 + \frac{16}{49} = \frac{11}{4} \times \frac{4}{7} \times a$

$\Rightarrow 65 = 77a$

$77a + 44b = 130$


---

## Q14 · Vector Algebra · OK · PDF page 8

Let $\vec{a} = \alpha\hat{i} + 2\hat{j} - \hat{k}$ and $\vec{b} = -2\hat{i} + \alpha\hat{j} + \hat{k}$, where $\alpha \in \mathbb{R}$. If the area of the parallelogram whose adjacent sides are represented by the vectors $\vec{a}$ and $\vec{b}$ is $\sqrt{15(\alpha^2 + 4)}$, then the value of $2|\vec{a}|^2 + (\vec{a} \cdot \vec{b})|\vec{b}|^2$ is equal to:

- **(A)** 10
- **(B)** 7
- **(C)** 9
- **(D)** 14 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q15 · Conic Sections · OK · PDF page 8

If vertex of a parabola is $(2, -1)$ and the equation of its directrix is $4x - 3y = 21$, then the length of its latus rectum is:

- **(A)** 2
- **(B)** 8 ✅
- **(C)** 12
- **(D)** 16

**Answer:** B

**Solution:**

Distance between directrix and vertex is $a = \left|\frac{8 + 3 - 21}{5}\right| = 2$

Now length of latus rectum $= 4a = 8$


---

## Q16 · Three Dimensional Geometry · OK · PDF page 9

Let the plane $ax + by + cz = d$ pass through $(2, 3, -5)$ and is perpendicular to the planes $2x + y - 5z = 10$ and $3x + 5y - 7z = 12$. If $a, b, c, d$ are integers $d \gt 0$ and $\gcd(|a|, |b|, |c|, d) = 1$, then the value of $a + 7b + c + 20d$ is equal to:

- **(A)** 18
- **(B)** 20
- **(C)** 24
- **(D)** 22 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q17 · Probability · OK · PDF page 9

The probability that a randomly chosen one-one function from the set $\{a, b, c, d\}$ to the set $\{1, 2, 3, 4, 5\}$ satisfies $f(a) + 2f(b) - f(c) = f(d)$ is:

- **(A)** $\frac{1}{24}$
- **(B)** $\frac{1}{40}$
- **(C)** $\frac{1}{30}$
- **(D)** $\frac{1}{20}$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q18 · Inverse Trigonometric Functions · OK · PDF page 9

The value of $\lim_{n \to \infty} 6\tan\left\{\sum_{r=1}^{n}\tan^{-1}\left(\frac{1}{r^2 + 3r + 3}\right)\right\}$ is equal to:

- **(A)** 1
- **(B)** 2
- **(C)** 3 ✅
- **(D)** 6

**Answer:** C

**Solution:**

$\sum_{r=1}^{n}\tan^{-1}\left(\frac{1}{r^2 + 3r + 3}\right) = \sum_{r=1}^{n}\tan^{-1}\left(\frac{(r + 2) - (r + 1)}{1 + (r + 1)(r + 2)}\right)$

$= \sum_{r=1}^{n}\left(\tan^{-1}(r + 2) - \tan^{-1}(r + 1)\right)$

$= (\tan^{-1}(3) - \tan^{-1}(2)) + (\tan^{-1}(4) - \tan^{-1}(3)) + \cdots + (\tan^{-1}(n + 2) - \tan^{-1}(n + 1))$

$= \tan^{-1}(n + 2) - \tan^{-1}(2) = \tan^{-1}\left(\frac{(n + 2) - 2}{1 + 2(n + 2)}\right)$

$= \tan^{-1}\left(\frac{n}{2n + 5}\right)$

$\lim_{n \to \infty} 6\tan\left(\tan^{-1}\frac{n}{2n + 5}\right) = \lim_{n \to \infty}\frac{6n}{2n + 5} = 6 \times \frac{1}{2} = 3$


---

## Q19 · Vector Algebra · OK · PDF page 10

Let $\vec{a}$ be a vector which is perpendicular to the vector $3\hat{i} + \frac{1}{2}\hat{j} + 2\hat{k}$. If $\vec{a} \times (2\hat{j} + \hat{k}) = 2\hat{i} - 13\hat{j} - 4\hat{k}$, then the projection of the vector $\vec{a}$ on the vector $2\hat{i} + 2\hat{j} + \hat{k}$ is:

- **(A)** $\frac{1}{3}$
- **(B)** 1
- **(C)** $\frac{5}{3}$ ✅
- **(D)** $\frac{7}{3}$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q20 · Trigonometric Functions · OK · PDF page 10

If $\cot\alpha = 1$ and $\sec\beta = -\frac{5}{3}$, where $\pi \lt \alpha \lt \frac{3\pi}{2}$ and $\frac{\pi}{2} \lt \beta \lt \pi$, then the value of $\tan(\alpha + \beta)$ and the quadrant in which $\alpha + \beta$ lies, respectively are:

- **(A)** $-\frac{1}{7}$ and IV$^{\text{th}}$ quadrant ✅
- **(B)** 7 and I$^{\text{st}}$ quadrant
- **(C)** $-7$ and IV$^{\text{th}}$ quadrant
- **(D)** $\frac{1}{7}$ and I$^{\text{st}}$ quadrant

**Answer:** A

**Solution:**

$\cot\alpha = 1 \Rightarrow \tan\alpha = 1$

$\sec\beta = \frac{-5}{3} \Rightarrow \tan\beta = \frac{-4}{3}$

Now $\tan(\alpha + \beta) = \frac{\tan\alpha + \tan\beta}{1 - \tan\alpha\tan\beta}$

$= \frac{1 - \frac{4}{3}}{1 - 1 \times \left(\frac{-4}{3}\right)} = \frac{-1}{7}$

also $\pi \lt \alpha \lt \frac{3\pi}{2}$

$\frac{\pi}{2} \lt \beta \lt \pi$

$\frac{3\pi}{2} \lt \alpha + \beta \lt \frac{5\pi}{2}$

Since $\tan(\alpha + \beta)$ is negative so $\alpha + \beta$ lies in IV quadrant


---

## Q21 · Three Dimensional Geometry · OK · PDF page 11

Let the image of the point $P(1, 2, 3)$ in the line $L: \frac{x - 6}{3} = \frac{y - 1}{2} = \frac{z - 2}{3}$ be $Q$. Let $R(\alpha, \beta, \gamma)$ be a point that divides internally the line segment $PQ$ in the ratio $1 : 3$. Then the value of $22(\alpha + \beta + \gamma)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 125 (± 0)

**Solution:**

*No solution in the source.*


---

## Q22 · Statistics · OK · PDF page 11

Suppose a class has 7 students. The average marks of these students in the mathematics examination is 62, and their variance is 20. A student fails in the examination if he/she gets less than 50 marks, then in worst case, the number of students can fail is \_\_\_\_\_\_\_\_.


**Answer:** 0 (± 0)

**Solution:**

*No solution in the source.*


---

## Q23 · Conic Sections · OK · PDF page 11

If one of the diameters of the circle $x^2 + y^2 - 2\sqrt{2}x - 6\sqrt{2}y + 14 = 0$ is a chord of the circle $(x - 2\sqrt{2})^2 + (y - 2\sqrt{2})^2 = r^2$, then the value of $r^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 10 (± 0)

**Solution:**

*No solution in the source.*


---

## Q24 · Limits and Derivatives · OK · PDF page 12

If $\lim_{x \to 1}\frac{\sin(3x^2 - 4x + 1) - x^2 + 1}{2x^3 - 7x^2 + ax + b} = -2$, then the value of $(a - b)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 11 (± 0)

**Solution:**

*No solution in the source.*


---

## Q25 · Sequences and Series · OK · PDF page 12

Let for $n = 1, 2, \ldots, 50$, $S_n$ be the sum of the infinite geometric progression whose first term is $n^2$ and whose common ratio is $\frac{1}{(n + 1)^2}$. Then the value of $\frac{1}{26} + \sum_{n=1}^{50}\left(S_n + \frac{2}{n + 1} - n - 1\right)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 41651 (± 0)

**Solution:**

*No solution in the source.*


---

## Q26 · Determinants · OK · PDF page 12

If the system of linear equations

$2x - 3y = \gamma + 5$,

$\alpha x + 5y = \beta + 1$, where $\alpha, \beta, \gamma \in \mathbb{R}$ has infinitely many solutions, then the value of $|9\alpha + 3\beta + 5\gamma|$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 58 (± 0)

**Solution:**

*No solution in the source.*


---

## Q27 · Matrices · OK · PDF page 12

Let $A = \begin{pmatrix} 1 + i & 1 \\ -i & 0 \end{pmatrix}$ where $i = \sqrt{-1}$. Then, the number of elements in the set $\{n \in \{1, 2, \ldots, 100\} : A^n = A\}$ is \_\_\_\_\_\_\_\_.


**Answer:** 25 (± 0)

**Solution:**

*No solution in the source.*


---

## Q28 · Complex Numbers and Quadratic Equations · OK · PDF page 12

Sum of squares of modulus of all the complex number $z$ satisfying $\bar{z} = iz^2 + z^2 - z$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

*No solution in the source.*


---

## Q29 · Relations and Functions · OK · PDF page 13

Let $S = \{1, 2, 3, 4\}$. Then the number of elements in the set $\{f : S \times S \to S : f \text{ is onto and } f(a, b) = f(b, a) \ge a\ \forall\ (a, b) \in S \times S\}$ is \_\_\_\_\_\_\_\_.


**Answer:** 37 (± 0)

**Solution:**

*No solution in the source.*


---

## Q30 · Sets · OK · PDF page 13

The maximum number of compound propositions, out of $p \vee r \vee s$, $p \vee r \vee \sim s$, $p \vee \sim q \vee s$, $\sim p \vee \sim r \vee s$, $\sim p \vee r \vee \sim s$, $\sim p \vee q \vee \sim s$, $q \vee r \vee s$, $q \vee \sim r \vee \sim s$, $\sim p \vee \sim q \vee \sim s$ that can be made simultaneously true by an assignment of the truth values to $p, q, r$ and $s$, is equal to \_\_\_\_\_\_\_\_.


**Answer:** 9 (± 0)

**Solution:**

*No solution in the source.*
