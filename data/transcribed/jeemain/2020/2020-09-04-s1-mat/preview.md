# 4 Sep 2020 Shift 1 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-04-s1/resonance_Mathematics.pdf`


---

## Q1 · Differential Equations · OK · PDF page 3

Let $y = y(x)$ be the solution of the differential equation, $xy' - y = x^2(x\cos x + \sin x),\ x \gt 0$. If $y(\pi) = \pi$, then $y''\left(\frac{\pi}{2}\right) + y\left(\frac{\pi}{2}\right)$ is equal to :

- **(A)** $1 + \frac{\pi}{2}$
- **(B)** $1 + \frac{\pi}{2} + \frac{\pi^2}{4}$
- **(C)** $2 + \frac{\pi}{2} + \frac{\pi^2}{4}$
- **(D)** $2 + \frac{\pi}{2}$ ✅

**Answer:** D

**Solution:**

Given $x\frac{dy}{dx} - y = x^2(x\cos x + \sin x)$

$\Rightarrow \frac{dy}{dx} - \frac{1}{x}y = x(x\cos x + \sin x)$

$\therefore$ I.F. $= e^{\int -\frac{1}{x}dx} = e^{-\ln x} = \frac{1}{x}$

$\therefore$ solution is $y \cdot \frac{1}{x} = \int \frac{1}{x} \cdot x(x\cos x + \sin x)dx + C$

$\frac{y}{x} = \int (x\cos x + \sin x)dx + C$

$\frac{y}{x} = x\sin x + C,\ \frac{\pi}{\pi} = 0 + C \Rightarrow C = 1$

$y = x^2 \sin x + x$

$\frac{dy}{dx} = x^2 \cos x + 2x\sin x + 1$

$\frac{d^2y}{dx^2} = -x^2 \sin x + 2x\cos x + 2x\cos x + 2\sin x = -x^2 \sin x + 4x\cos x + 2\sin x$

$\therefore\ y''\left(\frac{\pi}{2}\right) + y\left(\frac{\pi}{2}\right) = \left(-\frac{\pi^2}{4} + 4 \cdot 0 + 2\right) + \left(\frac{\pi^2}{4} \cdot 1 + \frac{\pi}{2}\right)$

$= -\frac{\pi^2}{4} + 2 + \frac{\pi^2}{4} + \frac{\pi}{2}$

$= \frac{\pi}{2} + 2$


---

## Q2 · Straight Lines · OK · PDF page 3

A triangle ABC lying in the first quadrant has two vertices as A(1, 2) and B(3, 1). If $\angle BAC = 90^\circ$, and $\text{ar}(\triangle ABC) = 5\sqrt{5}$ sq. units, then the abscissa of the vertex C is :

- **(A)** $1 + \sqrt{5}$
- **(B)** $2 + \sqrt{5}$
- **(C)** $1 + 2\sqrt{5}$ ✅
- **(D)** $2\sqrt{5} - 1$

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-09-04-s1-mat-q2/1.png" alt="Right-angled triangle with the right angle at A(1, 2). B(3, 1) is the top vertex, A(1, 2) the bottom-left vertex and C(alpha, beta) the bottom-right vertex.">

$m_{AC} = \frac{\beta - 2}{\alpha - 1}$

$m_{AB} = \frac{2 - 1}{1 - 3} = -\frac{1}{2}$

$AB \perp AC\ \therefore\ \frac{\beta - 2}{\alpha - 1}\left(-\frac{1}{2}\right) = -1$

$\beta = 2\alpha - 2 + 2 \Rightarrow \beta = 2\alpha$

Now area of $\triangle ABC = 5\sqrt{5} = \frac{1}{2}AB \cdot AC$

$\Rightarrow \frac{1}{2}\sqrt{(3 - 1)^2 + (1 - 2)^2} \cdot \sqrt{(\alpha - 1)^2 + (\beta - 2)^2} = 5\sqrt{5}$

$\Rightarrow \sqrt{(\alpha - 1)^2 + (2\alpha - 2)^2} = 10$

$\Rightarrow \sqrt{(\alpha - 1)^2}\sqrt{5} = 10 \Rightarrow |\alpha - 1| = 2\sqrt{5} \Rightarrow \alpha = 1 \pm 2\sqrt{5}$


---

## Q3 · Integrals · OK · PDF page 3

Let $f(x) = |x - 2|$ and $g(x) = f(f(x)),\ x \in [0, 4]$. Then $\displaystyle\int_0^3 (g(x) - f(x))\,dx$ is equal to :

- **(A)** $0$
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{3}{2}$
- **(D)** $1$ ✅

**Answer:** D

**Solution:**

$f(x) = |x - 2| = \begin{cases} 2 - x & x \lt 2 \\ x - 2 & x \ge 2 \end{cases}$

$g(x) = f(f(x)) = \begin{cases} 2 - f(x) & f(x) \lt 2 \\ f(x) - 2 & f(x) \ge 2 \end{cases}$

$= \begin{cases} 2 - (2 - x) & 2 - x \lt 2,\ x \lt 2 \\ (2 - x) - 2 & 2 - x \ge 2,\ x \lt 2 \\ 2 - (x - 2) & x - 2 \lt 2,\ x \ge 2 \\ (x - 2) - 2 & x - 2 \ge 2,\ x \ge 2 \end{cases} = \begin{cases} x & 0 \lt x \lt 2 \\ -x & x \le 0 \\ 4 - x & 2 \le x \lt 4 \\ x - 4 & x \ge 4 \end{cases}$

$\int_0^3 (g(x) - f(x))dx = \int_0^2 x\,dx + \int_2^3 (4 - x)dx - \int_0^3 |x - 2|\,dx = 1$


---

## Q4 · Integrals · OK · PDF page 5

The integral $\displaystyle\int \left(\frac{x}{x\sin x + \cos x}\right)^2 dx$ is equal to (where $C$ is a constant of integration) :

- **(A)** $\tan x + \frac{x\sec x}{x\sin x + \cos x} + C$
- **(B)** $\tan x - \frac{x\sec x}{x\sin x + \cos x} + C$ ✅
- **(C)** $\sec x + \frac{x\tan x}{x\sin x + \cos x} + C$
- **(D)** $\sec x - \frac{x\tan x}{x\sin x + \cos x} + C$

**Answer:** B

**Solution:**

$\int \frac{x^2\,dx}{(x\sin x + \cos x)^2} = \int \frac{x}{\cos x} \cdot \frac{x\cos x}{(x\sin x + \cos x)^2}dx$

$= \frac{x}{\cos x}\int \frac{x\cos x}{(x\sin x + \cos x)^2}dx - \int \left[\frac{d}{dx}(x\sec x)\int \frac{x\cos x}{(x\sin x + \cos x)^2}dx\right]dx$

$= \frac{x}{\cos x}\left(-\frac{1}{x\sin x + \cos x}\right) + \int \sec^2 x\,dx$

$\left(\because\ \int \frac{x\cos x}{(x\sin x + \cos x)^2}dx = \frac{-1}{x\sin x + \cos x}\right.$ and,

$\left.\frac{d}{dx}(x\sec x) = \sec x + x\sec x\tan x = \sec x\left(1 + \frac{x\sin x}{\cos x}\right) = \sec^2 x\,(x\sin x + \cos x)\right)$

$= \frac{-x}{\cos x(x\sin x + \cos x)} + \frac{\sin x}{\cos x} + C = \tan x - \frac{x\sec x}{x\sin x + \cos x} + C$


---

## Q5 · Sequences and Series · OK · PDF page 5

If $1 + (1 - 2^2 \cdot 1) + (1 - 4^2 \cdot 3) + (1 - 6^2 \cdot 5) + \ldots + (1 - 20^2 \cdot 19) = \alpha - 220\beta$ then an ordered pair $(\alpha, \beta)$ is equal to :

- **(A)** $(11, 97)$
- **(B)** $(10, 103)$
- **(C)** $(11, 103)$ ✅
- **(D)** $(10, 97)$

**Answer:** C

**Solution:**

$S = 1 + \sum_{r=1}^{10} \left[1 - (2r)^2(2r - 1)\right] = 1 + 10 - \sum_{r=1}^{10}(8r^3 - 4r^2) = 11 - \left[8\left(\frac{10 \times 11}{2}\right)^2 - 4\left(\frac{10 \times 11 \times 21}{6}\right)\right]$

$= 11 - [2(110)^2 - 140 \times 11]$

$= 11 - 22(1100 - 70)$

$= 11 - 220(110 - 7)$

$\therefore\ \alpha - 220\beta = 11 - 220(103)$

$\therefore\ \alpha = 11,\ \beta = 103$

$(\alpha, \beta) = (11, 103)$


---

## Q6 · Sets · OK · PDF page 6

A survey shows that 63% of the people in a city read newspaper A whereas 76% read news paper B. If $x$% of the people read both the newspapers, then a possible value of $x$ can be :

- **(A)** 65
- **(B)** 55 ✅
- **(C)** 37
- **(D)** 29

**Answer:** B

**Solution:**

$n(A) = 63\%$

$n(B) = 76\%$

$n(A \cap B) = x\%$

Let $n(\cup) = 100$

$n(A) = 63,\ n(B) = 76,\ n(A \cap B) = x$

$n(A \cup B) = n(A) + n(B) - n(A \cap B) \le 100$

$63 + 76 - x \le 100$

$x \ge 39$

but $n(A \cap B) \le n(A)$

$\therefore\ 39 \le x \le 63$


---

## Q7 · Straight Lines · OK · PDF page 6

Two vertical poles $AB = 15$ m and $CD = 10$ m are standing apart on a horizontal ground with points A and C on the ground. If P is the point of intersection of BC and AD, then the height of P (in m) above the line AC is :

- **(A)** $10/3$
- **(B)** 6 ✅
- **(C)** 5
- **(D)** $20/3$

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-09-04-s1-mat-q7/1.png" alt="Two vertical poles AB of height 15 and CD of height 10 stand on the ground line AC. The lines AD and BC cross at P. The perpendicular from P meets AC at Q, with PQ = h, AQ = x and QC = y.">

$\triangle AQP \sim \triangle ACD \Rightarrow \frac{x}{h} = \frac{x + y}{10}\ \ \ldots\ldots(1)$

$\because\ \triangle CQP \sim \triangle CAB \Rightarrow \frac{y}{h} = \frac{x + y}{15}\ \ \ldots\ldots(2)$

$(1) + (2) \rightarrow \frac{x + y}{h} = (x + y)\left(\frac{1}{10} + \frac{1}{15}\right) \Rightarrow h = 6$


---

## Q8 · Conic Sections · OK · PDF page 6

Let $P(3, 3)$ be a point on the hyperbola, $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. If the normal to it at P intersects the x-axis at $(9, 0)$ and $e$ is its eccentricity, then the ordered pair $(a^2, e^2)$ is equal to :

- **(A)** $\left(\frac{9}{2}, 3\right)$ ✅
- **(B)** $\left(\frac{3}{2}, 2\right)$
- **(C)** $(9, 3)$
- **(D)** $\left(\frac{9}{2}, 2\right)$

**Answer:** A

**Solution:**

Hyperbola $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$

$P(3, 3)$ lies on hyperbola then $\frac{1}{a^2} - \frac{1}{b^2} = \frac{1}{9}\ \ \ldots\ldots(1)$

Normal at $(3, 3)$ is $\frac{a^2 x}{3} + \frac{b^2 y}{3} = a^2 + b^2$

pass through $(9, 0)$

$3a^2 = a^2 + b^2 \Rightarrow 2a^2 = b^2$

then $\frac{1}{a^2} - \frac{1}{2a^2} = \frac{1}{9}$

$2a^2 = 9 \Rightarrow a^2 = \frac{9}{2}$ and $b^2 = 9$

$e^2 = 1 + \frac{b^2}{a^2} = 1 + 2 = 3$


---

## Q9 · Relations and Functions · OK · PDF page 7

Let $[t]$ denote the greatest integer $\le t$. Then the equation in $x$, $[x]^2 + 2[x + 2] - 7 = 0$ has :

- **(A)** no integral solution
- **(B)** infinitely many solutions ✅
- **(C)** exactly two solutions
- **(D)** exactly four integral solutions

**Answer:** B

**Solution:**

$[x]^2 + 2[x + 2] - 7 = 0$

$[x]^2 + 2([x] + 2) - 7 = 0$

Let $[x] = t$

$t^2 + 2t - 3 = 0$

$t = 1, -3$

$[x] = -3, 1$

$x \in [-3, -2) \cup [1, 2)$

Hence equation has infinitely many solutions.


---

## Q10 · Continuity and Differentiability · OK · PDF page 7

If $(a + \sqrt{2}\,b\cos x)(a - \sqrt{2}\,b\cos y) = a^2 - b^2$, where $a \gt b \gt 0$, then $\frac{dx}{dy}$ at $\left(\frac{\pi}{4}, \frac{\pi}{4}\right)$ is :

- **(A)** $\frac{2a + b}{2a - b}$
- **(B)** $\frac{a + b}{a - b}$ ✅
- **(C)** $\frac{a - b}{a + b}$
- **(D)** $\frac{a - 2b}{a + 2b}$

**Answer:** B

**Solution:**

$(a + \sqrt{2}\,b\cos x)(a - \sqrt{2}\,b\cos y) = a^2 - b^2$

$(a - \sqrt{2}\,b\cos y)(-\sqrt{2}\,b\sin x)\frac{dx}{dy} + \sqrt{2}\,b\sin y\,(a + \sqrt{2}\,b\cos x) = 0$

$\frac{dx}{dy} = \frac{\sqrt{2}\,b\sin y\,(a + \sqrt{2}\,b\cos x)}{\sqrt{2}\,b\sin x\,(a - \sqrt{2}\,b\cos y)} = \frac{\sin y\,(a + \sqrt{2}\,b\cos x)}{\sin x\,(a - \sqrt{2}\,b\cos y)}$

$\left.\frac{dx}{dy}\right|_{\left(\frac{\pi}{4}, \frac{\pi}{4}\right)} = \frac{a + b}{a - b}$


---

## Q11 · Application of Derivatives · OK · PDF page 8

Let $x_0$ be the point of local maxima of $f(x) = \vec{a} \cdot (\vec{b} \times \vec{c})$, where $\vec{a} = x\hat{i} - 2\hat{j} + 3\hat{k}$, $\vec{b} = -2\hat{i} + x\hat{j} - \hat{k}$ and $\vec{c} = 7\hat{i} - 2\hat{j} + x\hat{k}$. Then the value of $\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{c} + \vec{c} \cdot \vec{a}$ at $x = x_0$ is :

- **(A)** -22 ✅
- **(B)** 14
- **(C)** -4
- **(D)** -30

**Answer:** A

**Solution:**

$f(x) = [\vec{a}\ \vec{b}\ \vec{c}] = \begin{vmatrix} x & -2 & 3 \\ -2 & x & -1 \\ 7 & -2 & x \end{vmatrix} = x(x^2 - 2) + 2(-2x + 7) + 3(4 - 7x) = x^3 - 2x - 4x + 14 + 12 - 21x$

$f(x) = x^3 - 27x + 26$

$f'(x) = 3x^2 - 27 = 3(x - 3)(x + 3)$

so local maxima point is $x_0 = -3$

Now $\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{c} + \vec{c} \cdot \vec{a} = -2x - 2x - 3 - 14 - 2x - x + 7x + 4 + 3x = 3x - 13$

at $x = x_0 = -3$

$\vec{a} \cdot \vec{b} + \vec{b} \cdot \vec{c} + \vec{c} \cdot \vec{a} = -9 - 13 = -22$


---

## Q12 · Integrals · OK · PDF page 8

Let $f(x) = \displaystyle\int \frac{\sqrt{x}}{(1 + x)^2}dx\ (x \ge 0)$. Then $f(3) - f(1)$ is equal to :

- **(A)** $-\frac{\pi}{6} + \frac{1}{2} + \frac{\sqrt{3}}{4}$
- **(B)** $-\frac{\pi}{12} + \frac{1}{2} + \frac{\sqrt{3}}{4}$
- **(C)** $\frac{\pi}{12} + \frac{1}{2} - \frac{\sqrt{3}}{4}$ ✅
- **(D)** $\frac{\pi}{6} + \frac{1}{2} - \frac{\sqrt{3}}{4}$

**Answer:** C

**Solution:**

$f(x) = \int \frac{\sqrt{x}}{(1 + x)^2}dx$

Let $x = \tan^2\theta$

$dx = 2\tan\theta\sec^2\theta\,d\theta$

$f(x) = \int \frac{\tan\theta}{(1 + \tan^2\theta)^2} \cdot 2\tan\theta\sec^2\theta\,d\theta$

$f(x) = \int \frac{\tan\theta}{\sec^4\theta} \cdot 2\tan\theta\sec^2\theta\,d\theta$

$f(x) = \int 2\tan^2\theta \cdot \cos^2\theta\,d\theta$

$f(x) = \int 2\sin^2\theta\,d\theta$

$f(x) = \int (1 - \cos 2\theta)d\theta$

$f(x) = \theta - \frac{\sin 2\theta}{2} + C = \theta - \frac{\tan\theta}{1 + \tan^2\theta} + C$

$f(x) = \tan^{-1}\sqrt{x} - \frac{\sqrt{x}}{1 + x} + C$

now $f(3) - f(1) = \tan^{-1}\sqrt{3} - \frac{\sqrt{3}}{1 + 3} - \tan^{-1}\sqrt{1} + \frac{1}{1 + 1}$

$= \frac{\pi}{3} - \frac{\pi}{4} + \frac{1}{2} - \frac{\sqrt{3}}{4} = \frac{\pi}{12} + \frac{1}{2} - \frac{\sqrt{3}}{4}$


---

## Q13 · Statistics · OK · PDF page 9

The mean and variance of 8 observations are 10 and 13.5, respectively. If 6 of these observations are 5, 7, 10, 12, 14, 15, then the absolute difference of the remaining two observations is :

- **(A)** 9
- **(B)** 5
- **(C)** 3
- **(D)** 7 ✅

**Answer:** D

**Solution:**

Let remaining two observations are $a$ and $b$

$\frac{5 + 7 + 12 + 10 + 15 + 14 + a + b}{8} = 10 \Rightarrow 63 + a + b = 80 \Rightarrow a + b = 17\ \ \ldots\ldots(1)$

$\sigma^2 = \frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2$

$\Rightarrow 13.5 = \frac{25 + 49 + 144 + 100 + 225 + 196 + a^2 + b^2}{8} - 100$

$908 = a^2 + b^2 + 739$

$a^2 + b^2 = 169$

$(a + b)^2 - 2ab = 169$

$289 - 169 = 2ab \Rightarrow ab = 60$

$\therefore\ |a - b|^2 = (a + b)^2 - 4ab = 289 - 240 = 49$

$\therefore\ |a - b| = 7$


---

## Q14 · Conic Sections · OK · PDF page 9

Let $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\ (a \gt b)$ be a given ellipse, length of whose latus rectum is 10. If its eccentricity is the maximum value of the function $\phi(t) = \frac{5}{12} + t - t^2$ then $a^2 + b^2$ is equal to :

- **(A)** 145
- **(B)** 126 ✅
- **(C)** 116
- **(D)** 135

**Answer:** B

**Solution:**

$LR = \frac{2b^2}{a} = 10 \Rightarrow b^2 = 5a$

$\phi(t) = \frac{5}{12} - \left(t^2 - t + \frac{1}{4} - \frac{1}{4}\right) = \frac{5}{12} + \frac{1}{4} - \left(t - \frac{1}{2}\right)^2$

$= \frac{2}{3} - \left(t - \frac{1}{2}\right)^2$

$\max \phi(t) = \frac{2}{3} = e$

$b^2 = a^2(1 - e^2)$

$5a = a^2\left(1 - \frac{4}{9}\right) \Rightarrow 5 = \frac{5}{9}a \Rightarrow a^2 = 81,\ b^2 = 45$

$a^2 + b^2 = 126$


---

## Q15 · Application of Derivatives · OK · PDF page 9

Let $f$ be a twice differentiable function on $(1, 6)$. If $f(2) = 8,\ f'(2) = 5,\ f'(x) \ge 1$ and $f''(x) \ge 4$, for all $x \in (1, 6)$, then :

- **(A)** $f(5) + f'(5) \ge 28$ ✅
- **(B)** $f'(5) + f''(5) \le 20$
- **(C)** $f(5) \le 10$
- **(D)** $f(5) + f'(5) \le 26$

**Answer:** A

**Solution:**

Given $f'(x) \ge 1 \Rightarrow \int_2^5 f'(x)dx \ge \int_2^5 1\,dx$

$\Rightarrow \left(f(x)\right)_2^5 \ge (x)_2^5\ \Rightarrow f(5) - f(2) \ge 3 \Rightarrow f(5) \ge 11\ \ \ldots\ldots(1)$

Now $f''(x) \ge 4 \Rightarrow \int_2^5 f''(x)dx \ge \int_2^5 4\,dx$

$= \left(f'(x)\right)_2^5 \ge (4x)_2^5$

$\Rightarrow f'(5) - f'(2) \ge 12$

$\Rightarrow f'(5) \ge 17\ \ \ldots\ldots\ldots(2)$

$(1) + (2) \Rightarrow f(5) + f'(5) \ge 28$


---

## Q16 · Complex Numbers and Quadratic Equations · OK · PDF page 10

Let $u = \frac{2z + i}{z - ki}$, $z = x + iy$ and $k \gt 0$. If the curve represented by $\text{Re}(u) + \text{Im}(u) = 1$ intersects the y-axis at points P and Q where $PQ = 5$ then the value of $k$ is

- **(A)** $\frac{3}{2}$
- **(B)** $\frac{1}{2}$
- **(C)** 4
- **(D)** 2 ✅

**Answer:** D

**Solution:**

$u = \frac{2(x + iy) + i}{(x + iy) - ki} = \frac{2x + (2y + 1)i}{x + (y - k)i} \times \frac{x - (y - k)i}{x - (y - k)i}$

Real part of $u = \text{Re}(u) = \frac{2x^2 + (2y + 1)(y - k)}{x^2 + (y - k)^2}$

Imaginary part of $u = \text{Im}(u) = \frac{x(2y + 1) - 2x(y - k)}{x^2 + (y - k)^2}$

Now $\text{Re}(u) + \text{Im}(u) = 1$

$\frac{2x^2 + (2y + 1)(y - k) + x(2y + 1) - 2x(y - k)}{x^2 + (y - k)^2} = 1$

for y-axis put $x = 0 \Rightarrow \frac{(2y + 1)(y - k)}{(y - k)^2} = 1$

$\Rightarrow (2y + 1)(y - k) = (y - k)^2$

$\Rightarrow (y - k)(y + (1 + k)) = 0$

$y = k,\ -(1 + k)$

Now point $P(0, k),\ Q(0, -(1 + k))$

$PQ = |2k + 1| = 5$

$2k + 1 = \pm 5$

$2k = 4, -6$

$k = 2, -3$

hence $k = 2\ (k \gt 0)$


---

## Q17 · Matrices · OK · PDF page 10

If $A = \begin{bmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{bmatrix},\ \left(\theta = \frac{\pi}{24}\right)$ and $A^5 = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, where $i = \sqrt{-1}$, then which one of the following is not true ?

- **(A)** $0 \le a^2 + b^2 \le 1$
- **(B)** $a^2 - d^2 = 0$
- **(C)** $a^2 - b^2 = \frac{1}{2}$ ✅
- **(D)** $a^2 - c^2 = 1$

**Answer:** C

**Solution:**

$A^2 = \begin{bmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{bmatrix}\begin{bmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{bmatrix} = \begin{bmatrix} \cos^2\theta - \sin^2\theta & 2i\sin\theta\cos\theta \\ 2i\sin\theta\cos\theta & \cos^2\theta - \sin^2\theta \end{bmatrix} = \begin{bmatrix} \cos 2\theta & i\sin 2\theta \\ i\sin 2\theta & \cos 2\theta \end{bmatrix}$

$A^3 = \begin{bmatrix} \cos 2\theta & i\sin 2\theta \\ i\sin 2\theta & \cos 2\theta \end{bmatrix}\begin{bmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{bmatrix} = \begin{bmatrix} \cos 3\theta & i\sin 3\theta \\ i\sin 3\theta & \cos 3\theta \end{bmatrix}$

$\therefore\ A^5 = \begin{bmatrix} \cos 5\theta & i\sin 5\theta \\ i\sin 5\theta & \cos 5\theta \end{bmatrix} = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$

$a = \cos 5\theta,\ b = i\sin 5\theta,\ c = i\sin 5\theta,\ d = \cos 5\theta$

$a = d,\ b = c$

(1) $a^2 + b^2 = \cos^2 5\theta - \sin^2 5\theta = \cos 10\theta \in (0, 1)$ as $\theta = \frac{\pi}{24}$

(2) $a^2 - d^2 = 0$

(3) $a^2 - b^2 = \cos^2 5\theta + \sin^2 5\theta = 1$

(4) $a^2 - c^2 = a^2 - b^2 = 1$


---

## Q18 · Sequences and Series · OK · PDF page 11

Let $\alpha$ and $\beta$ be the roots of $x^2 - 3x + p = 0$ and $\gamma$ and $\delta$ be the roots of $x^2 - 6x + q = 0$. If $\alpha, \beta, \gamma, \delta$ form a geometric progression. Then ratio $(2q + p) : (2q - p)$ is

- **(A)** $3 : 1$
- **(B)** $5 : 3$
- **(C)** $9 : 7$ ✅
- **(D)** $33 : 31$

**Answer:** C

**Solution:**

$\alpha = a,\ \beta = ar,\ \gamma = ar^2,\ \delta = ar^3$

$\alpha + \beta = 3 \Rightarrow a + ar = 3\ \ \ldots\ldots\ldots\ldots(1)$

$\gamma + \delta = 6 \Rightarrow ar^2 + ar^3 = 6\ \ \ldots\ldots\ldots\ldots(2)$

By (1) and (2) $\Rightarrow \frac{ar^2(1 + r)}{a(1 + r)} = \frac{6}{3} \Rightarrow r^2 = 2$

$\therefore\ \frac{2q + p}{2q - p} = \frac{2\gamma\delta + \alpha\beta}{2\gamma\delta - \alpha\beta} = \frac{2a^2r^5 + a^2r}{2a^2r^5 - a^2r} = \frac{2r^4 + 1}{2r^4 - 1} = \frac{8 + 1}{8 - 1} = \frac{9}{7}$


---

## Q19 · Permutations and Combinations · OK · PDF page 11

The value of $\displaystyle\sum_{r=0}^{20} {}^{50-r}C_6$ is equal to :

- **(A)** ${}^{51}C_7 - {}^{30}C_7$ ✅
- **(B)** ${}^{51}C_7 + {}^{30}C_7$
- **(C)** ${}^{50}C_7 - {}^{30}C_7$
- **(D)** ${}^{50}C_6 - {}^{30}C_6$

**Answer:** A

**Solution:**

$\sum_{r=0}^{20} {}^{50-r}C_6 =$

$= {}^{50}C_6 + {}^{49}C_6 + {}^{48}C_6 + \ldots\ldots + {}^{30}C_6 = -{}^{30}C_7 + {}^{30}C_7 + {}^{30}C_6 + {}^{31}C_6 + {}^{32}C_6 + \ldots\ldots + {}^{50}C_6$

$= -{}^{30}C_7 + {}^{31}C_7 + {}^{31}C_6 + {}^{32}C_6 + \ldots\ldots + {}^{50}C_6$

$= -{}^{30}C_7 + {}^{32}C_7 + {}^{32}C_6 + \ldots\ldots + {}^{50}C_6$

$= -{}^{30}C_7 + {}^{51}C_7 = {}^{51}C_7 - {}^{30}C_7$


---

## Q20 · Sets · OK · PDF page 11

Given the following two statements :

$(S_1) : (q \vee p) \rightarrow (p \leftrightarrow \sim q)$ is a tautology.

$(S_2) : \sim q \wedge (\sim p \leftrightarrow q)$ is a fallacy. Then :

- **(A)** only $(S_2)$ is correct.
- **(B)** both $(S_1)$ and $(S_2)$ are not correct. ✅
- **(C)** both $(S_1)$ and $(S_2)$ are correct.
- **(D)** only $(S_1)$ is correct.

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-09-04-s1-mat-q20/1.png" alt="Truth table of p, q, ~p, ~q, q or p, p iff ~q, S1, ~p iff q and S2 for the four rows TT, TF, FT, FF. S1 is F, T, T, T and S2 is F, T, F, F.">

so both $(S_1)$ and $(S_2)$ are not correct.


---

## Q21 · Three Dimensional Geometry · OK · PDF page 12

If the equation of a plane P, passing through the intersection of the planes, $x + 4y - z + 7 = 0$ and $3x + y + 5z = 8$ is $ax + by + 6z = 15$ for some $a, b \in R$, then the distance of the point $(3, 2, -1)$ from the plane P is ……


**Answer:** 3 (± 0)

**Solution:**

Equation of plane of passing through intersection of planes $x + 4y - z + 7 = 0$  $\ldots..(1)$

and $3x + y + 5z - 8 = 0$  $\ldots\ldots\ldots(2)$

is $P_1 + \lambda P_2 = 0$

$(x + 4y - z + 7) + \lambda(3x + y + 5z - 8) = 0$

$(3\lambda + 1)x + (\lambda + 4)y + (5\lambda - 1)z + (7 - 8\lambda) = 0$  $\ldots..(3)$

$ax + by + 6z - 15 = 0$  $\ldots..(4)$

comparing (3) and (4)

$\frac{a}{3\lambda + 1} = \frac{b}{\lambda + 4} = \frac{6}{5\lambda - 1} = \frac{-15}{7 - 8\lambda}$

$\therefore\ 42 - 48\lambda = -75\lambda + 15$

$27\lambda = -27$

$\lambda = -1$

$\therefore\ \frac{a}{-2} = \frac{b}{3} = -1 \Rightarrow a = 2,\ b = -3$

so plane is $2x - 3y + 6z - 15 = 0\ldots..(5)$

distance of plane (5) from point $(3, 2, -1)$ is $p = \left|\frac{6 - 6 - 6 - 15}{\sqrt{4 + 9 + 36}}\right| = \left|-\frac{21}{\sqrt{49}}\right| = \left|-\frac{21}{7}\right| = 3$


---

## Q22 · Limits and Derivatives · OK · PDF page 13

Suppose a differentiable function $f(x)$ satisfies the identity $f(x + y) = f(x) + f(y) + xy^2 + x^2 y$, for all real $x$ and $y$. If $\lim_{x \to 0}\frac{f(x)}{x} = 1$, then $f'(3)$ is equal to :


**Answer:** 10 (± 0)

**Solution:**

$f(x + y) = f(x) + f(y) + xy^2 + x^2 y$

$f'(x + y) = f'(x) + 0 + y^2 + 2xy$

put $y = -x$

$f'(0) = f'(x) + x^2 - 2x^2$

$1 = f'(x) - x^2$

$f'(x) = 1 + x^2$

$f'(3) = 10$


---

## Q23 · Probability · OK · PDF page 13

The probability of a man hitting a target is $\frac{1}{10}$. The least number of shots required, so that the probability of his hitting the target at least once is greater than $\frac{1}{4}$, is....


**Answer:** 3 (± 0)

**Solution:**

$p = \frac{1}{10},\ q = \frac{9}{10}$

$P$(not hitting in $n$ trials) $= \left(\frac{9}{10}\right)^n$

$\therefore\ P$(at least one hit) $= 1 - \left(\frac{9}{10}\right)^n \gt \frac{1}{4}$

$\Rightarrow \left(\frac{9}{10}\right)^n \lt \frac{3}{4}$

$(0.9)^n \lt 0.75$

$n = 3 \Rightarrow 0.729 \lt 0.75$ which is true


---

## Q24 · Binomial Theorem · OK · PDF page 13

Let $(2x^2 + 3x + 4)^{10} = \sum_{r=0}^{20} a_r x^r$. Then $\frac{a_7}{a_{13}}$ is equal to ……


**Answer:** 8 (± 0)

**Solution:**

General term $= \frac{10!}{r_1!\,r_2!\,r_3!}(2x^2)^{r_1} \cdot (3x)^{r_2}\,(4)^{r_3}$

$a_7 = \frac{10!\,2^3 \cdot 3 \cdot 4^6}{3!\,1!\,6!} + \frac{10!\,2^2 \cdot 3^3 \cdot 4^5}{2!\,3!\,5!} + \frac{10!\,2 \cdot 3^5 \cdot 4^4}{1!\,5!\,4!} + \frac{10!\,3^7 \cdot 4^3}{7!\,3!}$

$a_{13} = \frac{10!\,2^6 \cdot 3 \cdot 4^3}{6!\,1!\,3!} + \frac{10!\,2^5 \cdot 3^3 \cdot 4^2}{5!\,3!\,2!} + \frac{10!\,2^4 3^5 \cdot 4^1}{4!\,5!\,1!} + \frac{10!\,2^3 \cdot 3^7 \cdot 4^0}{3!\,7!}$

$\frac{a_7}{a_{13}} = 2^3\left[\dfrac{\frac{10!\,3 \cdot 2^{12}}{3!\,1!\,6!} + \frac{10!\,3^3 \cdot 2^9}{2!\,3!\,5!} + \frac{10!\,3^5 \cdot 2^6}{1!\,5!\,4!} + \frac{10!\,3^7 \cdot 2^3}{7!\,3!}}{\frac{10!\,3 \cdot 2^{12}}{3!\,1!\,6!} + \frac{10!\,3^3 \cdot 2^9}{2!\,3!\,5!} + \frac{10!\,3^5 \cdot 2^6}{1!\,5!\,4!} + \frac{10!\,3^7 \cdot 2^3}{7!\,3!}}\right] = 2^3 = 8$


---

## Q25 · Determinants · OK · PDF page 14

If the system of equations

$x - 2y + 3z = 9$

$2x + y + z = b$

$x - 7y + az = 24$, has infinitely many solutions, then $a - b$ is equal to :


**Answer:** 5 (± 0)

**Solution:**

For infinitely many solutions $D = D_1 = D_2 = D_3 = 0$

$D = \begin{vmatrix} 1 & -2 & 3 \\ 2 & 1 & 1 \\ 1 & -7 & a \end{vmatrix} = 0 \Rightarrow 1(-2 - 3) + 7(1 - 6) + a(1 + 4) = 0$

$\Rightarrow -5 - 35 + 5a = 0 \Rightarrow a = 8$

$D_1 = \begin{vmatrix} 9 & -2 & 3 \\ b & 1 & 1 \\ 24 & -7 & a \end{vmatrix} = 0 \Rightarrow \begin{vmatrix} 9 & -2 & 3 \\ b & 1 & 1 \\ 24 & -7 & 8 \end{vmatrix} = 0$

$\Rightarrow -b(-16 + 21) + 1(72 - 72) - 1(-63 + 48) = 0$

$\Rightarrow -5b + 15 = 0$

$\Rightarrow b = 3$

similarly $D_2 = D_3 = 0$ for $a = 8,\ b = 3$

$\therefore\ a - b = 8 - 3 = 5$
