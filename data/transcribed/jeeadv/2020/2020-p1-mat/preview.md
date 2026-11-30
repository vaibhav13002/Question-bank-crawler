# JEE Advanced 2020 Paper 1 · Maths

18 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2020/paper1/resonance_Mathematics.pdf`


---

## Q1 · Complex Numbers and Quadratic Equations · OK · PDF page 3

Suppose a, b denote the distinct real roots of the quadratic polynomial $x^2 + 20x - 2020$ and suppose c, d denote the distinct complex roots of the quadratic polynomial $x^2 - 20x + 2020$, then the value of

$ac(a - c) + ad(a - d) + bc(b - c) + bd(b - d)$ is

- **(A)** 0
- **(B)** 8000
- **(C)** 8080
- **(D)** 16000 ✅

**Answer:** D

**Solution:**

Now $ac(a - c) + ad(a - d) + bc(b - c) + bd(b - d)$

$= a^2(c + d) - a(c^2 + d^2) + b^2(c + d) - b(c^2 + d^2)$

$= (a^2 + b^2)(c + d) - (a + b)(c^2 + d^2)$

$= \{(a + b)^2 - 2ab\}(c + d) - (a + b)\{(c + d)^2 - 2cd\}$

$= 16000$


---

## Q2 · Relations and Functions · OK · PDF page 3

If the function $f: \mathbb{R} \to \mathbb{R}$ is defined by $f(x) = |x|(x - \sin x)$, then which of the following statements is TRUE ?

- **(A)** $f$ is one-one, but NOT onto
- **(B)** $f$ is onto, but NOT one-one
- **(C)** $f$ is BOTH one-one and onto ✅
- **(D)** $f$ is NEITHER one-one NOR onto

**Answer:** C

**Solution:**

$f(x) = |x|(x - \sin x)$ is odd function

$\because f(-x) = -f(x)$

Now $f(x) = x^2 - x\sin x,\ x \ge 0$

$f'(x) = 2x - x\cos x - \sin x$

$f'(x) = (x - \sin x) + x(1 - \cos x) > 0$

$\therefore$ graph of $y = f(x)$ is

<img src="images/jeeadv-2020-p1-mat-q2/1.png" alt="graph of y = |x|(x - sin x), passing through the origin and rising steeply for positive x and falling steeply for negative x">

one-one and onto


---

## Q3 · Application of Integrals · OK · PDF page 3

Let the functions $f: \mathbb{R} \to \mathbb{R}$ and $g: \mathbb{R} \to \mathbb{R}$ be defined by

$f(x) = e^{x-1} - e^{-|x-1|}$ and $g(x) = \frac{1}{2}\left(e^{x-1} + e^{1-x}\right)$

Then the area of the region in the first quadrant bounded by the curves $y = f(x)$, $y = g(x)$ and $x = 0$ is

- **(A)** $(2 - \sqrt{3}) + \frac{1}{2}(e - e^{-1})$ ✅
- **(B)** $(2 + \sqrt{3}) + \frac{1}{2}(e - e^{-1})$
- **(C)** $(2 - \sqrt{3}) + \frac{1}{2}(e + e^{-1})$
- **(D)** $(2 + \sqrt{3}) + \frac{1}{2}(e + e^{-1})$

**Answer:** A

**Solution:**

<img src="images/jeeadv-2020-p1-mat-q3/1.png" alt="the region between the curves y = g(x) and y = f(x) in the first quadrant, bounded on the left by x = 0, with g(0) = (e + e^-1)/2, the minimum point (1, 1) of g, and f meeting the x-axis at (1 + ln sqrt3, 0)">

$= \int_0^1 g(x)\,dx + \int_1^{1+\ln\sqrt{3}} \{g(x) - f(x)\}\,dx$

$= \int_0^1 \frac{1}{2}\left(e^{x-1} + e^{1-x}\right)dx + \int_1^{1+\ln\sqrt{3}} \left\{\frac{1}{2}\left(e^{x-1} + e^{1-x}\right) - \left(e^{x-1} - e^{1-x}\right)\right\} dx$

$= \frac{1}{2}\int_0^1 \left(e^{x-1} + e^{1-x}\right)dx + \frac{1}{2}\int_1^{1+\ln\sqrt{3}} \left(3e^{1-x} - e^{x-1}\right)dx$

$= \frac{1}{2}\left[e^{x-1} - e^{1-x}\right]_0^1 - \frac{1}{2}\left[3e^{1-x} + e^{x-1}\right]_1^{1+\ln\sqrt{3}}$

$= \frac{1}{2}(e - e^{-1}) - \frac{1}{2}\left[2\sqrt{3} - 4\right] = \frac{e - e^{-1}}{2} + 2 - \sqrt{3}$


---

## Q4 · Conic Sections · OK · PDF page 4

Let $a$, $b$ and $\lambda$ be positive real numbers. Suppose P is an end point of the latus rectum of the parabola $y^2 = 4\lambda x$, and suppose the ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ passes through the point P. If the tangents to the parabola and the ellipse at the point P are perpendicular to each other, then the eccentricity of the ellipse is

- **(A)** $\frac{1}{\sqrt{2}}$ ✅
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{1}{3}$
- **(D)** $\frac{2}{5}$

**Answer:** A

**Solution:**

<img src="images/jeeadv-2020-p1-mat-q4/1.png" alt="a parabola and an ellipse centred at the origin meeting at the point P(lambda, 2 lambda) at the end of the latus rectum">

$y^2 = 4\lambda x \Rightarrow \left(\frac{dy}{dx}\right)_A = 1 = m_1$

$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1 \Rightarrow \left(\frac{dy}{dx}\right)_A = \frac{-b^2}{2a^2} = m_2$

$\Rightarrow m_1 m_2 = -1 \Rightarrow b^2 = 2a^2$

and $a^2 = b^2(1 - e^2)$

$\Rightarrow 1 = 2(1 - e^2)$

$e = \frac{1}{\sqrt{2}}$


---

## Q5 · Probability · OK · PDF page 5

Let $C_1$ and $C_2$ be two biased coins such that the probabilities of getting head in a single toss are $\frac{2}{3}$ and $\frac{1}{3}$, respectively. Suppose $\alpha$ is the number of heads that appear when $C_1$ is tossed twice, independently, and suppose $\beta$ is the number of heads that appear when $C_2$ is tossed twice, independently. Then the probability that the roots of the quadratic polynomial $x^2 - \alpha x + \beta$ are real and equal, is

- **(A)** $\frac{40}{81}$
- **(B)** $\frac{20}{81}$ ✅
- **(C)** $\frac{1}{2}$
- **(D)** $\frac{1}{4}$

**Answer:** B

**Solution:**

Roots of equation $x^2 - \alpha x + \beta = 0$ are real and equal when $D = 0$

$\alpha^2 - 4\beta = 0$

$\alpha^2 = 4\beta$

$(\alpha = 0, \beta = 0)$ or $(\alpha = 2, \beta = 1)$

prob. $= {}^2C_0\left(\frac{1}{3}\right)^2 \cdot {}^2C_0\left(\frac{2}{3}\right)^2 + {}^2C_2\left(\frac{2}{3}\right)^2 \cdot {}^2C_1\left(\frac{1}{3}\right)^1\left(\frac{2}{3}\right)$

$= \frac{1}{9} \times \frac{4}{9} + \frac{4}{9} \times \frac{4}{9} = \frac{20}{81}$


---

## Q6 · Application of Derivatives · OK · PDF page 5

Consider all rectangles lying in the region

$\left\{(x, y) \in \mathbb{R} \times \mathbb{R} : 0 \le x \le \frac{\pi}{2}\ \text{and}\ 0 \le y \le 2\sin(2x)\right\}$

and having one side on the x-axis. The area of the rectangle which has the maximum perimeter among all such rectangles, is

- **(A)** $\frac{3\pi}{2}$
- **(B)** $\pi$
- **(C)** $\frac{\pi}{2\sqrt{3}}$ ✅
- **(D)** $\frac{\pi\sqrt{3}}{2}$

**Answer:** C

**Solution:**

<img src="images/jeeadv-2020-p1-mat-q6/1.png" alt="the curve y = 2 sin 2x on 0 to pi/2 with a rectangle ABCD having A(theta1, 0), B(theta2, 0) on the x-axis and D(theta1, 2 sin 2 theta1), C(theta2, 2 sin 2 theta2) on the curve">

$2\sin 2\theta_1 = 2\sin 2\theta_2$

$2\theta_1 = \pi - 2\theta_2$

$\theta_2 = \frac{\pi}{2} - \theta_1$ ....(1)

Now perimeter $p(\theta_1, \theta_2) = 2\{(\theta_2 - \theta_1) + 2\sin 2\theta_1\}$

$p(\theta_1) = 2\left[\frac{\pi}{2} - 2\theta_1 + 2\sin 2\theta_1\right]$

$p'(\theta_1) = 2(-2 + 4\cos 2\theta_1)$

$p''(\theta_1) = 2(-8\sin 2\theta_1)$

for maximum perimeter $p'(\theta_1) = 0$ and $p''(\theta_1) \lt 0$

$\cos 2\theta_1 = \frac{1}{2} \Rightarrow 2\theta_1 = \frac{\pi}{3} \Rightarrow \theta_1 = \frac{\pi}{6}$

Now area at $\theta_1 = \frac{\pi}{6}$

$= (\theta_2 - \theta_1) \times 2\sin 2\theta_1$

$= \left(\frac{\pi}{2} - 2\theta_1\right) \cdot 2\sin 2\theta_1$

$= \left(\frac{\pi}{2} - \frac{\pi}{3}\right) \times 2\sin\frac{\pi}{3} = \frac{\pi}{6} \cdot \sqrt{3} = \frac{\pi}{2\sqrt{3}}$


---

## Q7 · Continuity and Differentiability · OK · PDF page 6

Let the function $f: \mathbb{R} \to \mathbb{R}$ be defined by $f(x) = x^3 - x^2 + (x - 1)\sin x$ and let $g: \mathbb{R} \to \mathbb{R}$ be an arbitrary function. Let $fg: \mathbb{R} \to \mathbb{R}$ be the product function defined by $(fg)(x) = f(x)g(x)$. Then which of the following statements is/are TRUE?

- **(A)** If $g$ is continuous at $x = 1$, then $fg$ is differentiable at $x = 1$ ✅
- **(B)** If $fg$ is differentiable at $x = 1$, then $g$ is continuous at $x = 1$
- **(C)** If $g$ is differentiable at $x = 1$, then $fg$ is differentiable at $x = 1$ ✅
- **(D)** If $fg$ is differentiable at $x = 1$, then $g$ is differentiable at $x = 1$

**Answer:** A, C

**Solution:**

Differentiability of $fg$ at $x = 1$

$(fg)'(1) = \lim_{h \to 0} \frac{fg(1 + h) - fg(1)}{h}$

$\lim_{h \to 0} \frac{\{(1 + h)^3 - (1 + h)^2 + h\sin(1 + h)\}g(1 + h) - 0}{h}$

$\lim_{h \to 0} \{(1 + h)^2 + \sin(1 + h)\}g(1 + h)$

If $g(x)$ is continuous at $x = 1$ then $\lim_{h \to 0} g(1 + h) = g(1)$

so $\lim_{h \to 0} (fg)'(1) = (1 + \sin 1)g(1)$


---

## Q8 · Matrices · OK · PDF page 7

Let $M$ be a $3 \times 3$ invertible matrix with real entries and let $I$ denote the $3 \times 3$ identity matrix. If $M^{-1} = \text{adj}(\text{adj}\,M)$, then which of the following statements is/are ALWAYS TRUE?

- **(A)** $M = I$
- **(B)** $\det M = 1$ ✅
- **(C)** $M^2 = I$ ✅
- **(D)** $(\text{adj}\,M)^2 = I$ ✅

**Answer:** B, C, D

**Solution:**

$M^{-1} = \text{Adj}(\text{Adj}\,M)$

$\text{Adj}\,M \cdot M^{-1} = \text{Adj}\,M \cdot \text{Adj}(\text{Adj}\,M)$

$\text{Adj}\,M \cdot M^{-1} = |\text{Adj}\,M|\,I$

$\text{Adj}\,M = |M|^2 M$ ........(1)

$|\text{Adj}\,M| = ||M|^2 M| = |M|^6|M|$

$|M|^2 = |M|^7 \Rightarrow |M| \ne 0,\ |M| = 1$ ........(2)

by equation (1)

$\text{Adj}\,M = M$

$M \cdot \text{Adj}\,M = M^2$

$|M|\,I = M^2 \Rightarrow M^2 = I$

again by (1), (2) $\text{Adj}\,M = M$

$(\text{Adj}\,M)^2 = M^2 = I$


---

## Q9 · Complex Numbers and Quadratic Equations · OK · PDF page 7

Let $S$ be the set of all complex numbers $Z$ satisfying $|z^2 + z + 1| = 1$. Then which of the following statements is/are TRUE?

- **(A)** $\left|z + \frac{1}{2}\right| \le \frac{1}{2}$ for all $z \in S$
- **(B)** $|z| \le 2$ for all $z \in S$ ✅
- **(C)** $\left|z + \frac{1}{2}\right| \ge \frac{1}{2}$ for all $z \in S$ ✅
- **(D)** The set $S$ has exactly four elements.

**Answer:** B, C

**Solution:**

$Z^2 + Z + 1 = e^{i\theta}$, $\theta \in (-\pi, \pi]$

$Z^2 + Z + 1 - e^{i\theta} = 0$

$Z = \frac{-1 \pm \sqrt{4e^{i\theta} - 3}}{2}$ .....(i)

$Z + \frac{1}{2} = \pm\sqrt{(4\cos\theta - 3) + i\,4\sin\theta}$

$\left|Z + \frac{1}{2}\right| = \left[(4\cos\theta - 3)^2 + (4\sin\theta)^2\right]^{1/4}$

Now $|25 - 24\cos\theta|^{1/4} \in [1, \sqrt{7}]$

$\left|Z + \frac{1}{2}\right| \in [1, \sqrt{7}]$, option (C) correct

By equation (i)

$|2Z| \le 1 + \sqrt{|4e^{i\theta} - 3|}$

$|2Z| \le 1 + (25 - 24\cos\theta)^{1/4}$

$|2Z| \le 1 + \sqrt{7} \lt 4$

$|Z| \le 2$, option (B) is correct


---

## Q10 · Trigonometric Functions · OK · PDF page 9

Let $x$, $y$ and $z$ be positive real numbers. Suppose $x$, $y$ and $z$ are the lengths of the sides of a triangle opposite to its angles $X$, $Y$ and $Z$, respectively. If


$$
\tan\frac{X}{2} + \tan\frac{Z}{2} = \frac{2y}{x + y + z}
$$


then which of the following statements is/are TRUE?

- **(A)** $2Y = X + Z$
- **(B)** $Y = X + Z$ ✅
- **(C)** $\tan\frac{X}{2} = \frac{x}{y + z}$ ✅
- **(D)** $x^2 + z^2 - y^2 = xz$

**Answer:** B, C

**Solution:**

$\tan\frac{X}{2} + \tan\frac{Z}{2} = \frac{2y}{x + y + z}$

$\frac{\Delta}{s(s - x)} + \frac{\Delta}{s(s - z)} = \frac{y}{s} \Rightarrow \Delta = (s - x)(s - z)$

$\Delta^2 = s(s - x)(s - y)(s - z) = (s - x)^2(s - z)^2$

$\Rightarrow y^2 = x^2 + z^2 \Rightarrow \angle Y = 90^\circ$

$\angle Y = \angle X + \angle Z$ option B is correct

Now $\tan\frac{X}{2} = \frac{\Delta}{s(s - x)} = \frac{4\Delta}{(y + z + x)(y + z - x)} = \frac{4 \times \frac{1}{2}xz}{(y + z)^2 - x^2}$

$= \frac{2xz}{2z^2 + 2yz} = \frac{x}{z + y}$ option C is correct


---

## Q11 · Three Dimensional Geometry · OK · PDF page 9

Let $L_1$ and $L_2$ be the following straight lines.

$L_1: \frac{x - 1}{1} = \frac{y}{-1} = \frac{z - 1}{3}$ and $L_2: \frac{x - 1}{-3} = \frac{y}{-1} = \frac{z - 1}{1}$

Suppose the straight line $L: \frac{x - \alpha}{l} = \frac{y - 1}{m} = \frac{z - \gamma}{-2}$ lies in the plane containing $L_1$ and $L_2$, and passes through the point of intersection of $L_1$ and $L_2$. If the line $L$ bisects the acute angle between the lines $L_1$ and $L_2$, then which of the following statements is/are TRUE?

- **(A)** $\alpha - \gamma = 3$ ✅
- **(B)** $l + m = 2$ ✅
- **(C)** $\alpha - \gamma = 1$
- **(D)** $l + m = 0$

**Answer:** A, B

**Solution:**

$L_1: \frac{x - 1}{1} = \frac{y}{-1} = \frac{z - 1}{3} = \lambda \Rightarrow (\lambda + 1, -\lambda, 3\lambda + 1)$

&amp; $\frac{x - 1}{-3} = \frac{y}{-1} = \frac{z - 1}{1} = \mu \Rightarrow (-3\mu + 1, -\mu, \mu + 1)$

Both intersect $\Rightarrow (\lambda + 1, -\lambda, 3\lambda + 1) = (-3\mu + 1, -\mu, \mu + 1)$

$\Rightarrow \lambda + 3\mu = 0$

$\lambda = \mu \Rightarrow \lambda = \mu = 0$ and $3\lambda = \mu$

Both lines pass through $(1, 0, 1)$

Direction ratio of the acute angle bisector between two lines is $(-1, -1, 2)$

Hence equation of acute angle bisector between two lines $L_1$ &amp; $L_2$

$\frac{x - 1}{-1} = \frac{y - 0}{-1} = \frac{z - 1}{2} \Rightarrow \frac{x - \alpha}{l} = \frac{y - 1}{m} = \frac{z - \gamma}{-2}$

$\Rightarrow \alpha = 2$ &amp; $\gamma = -1$

and $l = 1, m = 1 \Rightarrow \alpha - \gamma = 3,\ l + m = 2$

A &amp; B correct.


---

## Q12 · Integrals · OK · PDF page 9

Which of the following inequalities is/are TRUE ?

- **(A)** $\int_0^1 x\cos x\,dx \ge \frac{3}{8}$ ✅
- **(B)** $\int_0^1 x\sin x\,dx \ge \frac{3}{10}$ ✅
- **(C)** $\int_0^1 x^2\cos x\,dx \ge \frac{1}{2}$
- **(D)** $\int_0^1 x^2\sin x\,dx \ge \frac{2}{9}$ ✅

**Answer:** A, B, D

**Solution:**

$\cos x \approx 1 - \frac{x^2}{2} + \frac{x^4}{4}$ ..............

$\Rightarrow \cos x \ge 1 - \frac{x^2}{2}$

$x\cos x \ge x - \frac{x^3}{2}$

$\int_0^1 x\cos x\,dx \ge \frac{1}{2} - \frac{1}{8} = \frac{3}{8}$ (A) correct

Now

$\sin x \cong x - \frac{x^3}{3!} + \frac{x^5}{5!}$ ..................

$\sin x \ge x - \frac{x^3}{3!}$

$x\sin x \ge x^2 - \frac{x^4}{6}$

$\int_0^1 x\sin x\,dx \ge \frac{1}{3} - \frac{1}{6} \cdot \frac{1}{5} = \frac{9}{30} = \frac{3}{10}$ (B) correct

$x^2\cos x \ge x^2\left(1 - \frac{x^2}{2}\right)$

$x^2\cos x \ge x^2 - \frac{1}{2}x^4$

$\int_0^1 x^2\cos x\,dx \ge \frac{1}{3} - \frac{1}{2} \cdot \frac{1}{5} = \frac{7}{30}$ (C) Wrong

Now $x^2\sin x \ge x^2\left(x - \frac{x^3}{3!}\right)$

$\int_0^1 x^2\sin x\,dx \ge \frac{1}{4} - \frac{1}{6} \cdot \frac{1}{6} = \frac{8}{36} = \frac{2}{9}$ (D) Correct


---

## Q13 · Sequences and Series · OK · PDF page 10

Let $m$ be the minimum possible value of $\log_3(3^{y_1} + 3^{y_2} + 3^{y_3})$, where $y_1, y_2, y_3$ are real numbers for which $y_1 + y_2 + y_3 = 9$. Let $M$ be the maximum possible value of $(\log_3 x_1 + \log_3 x_2 + \log_3 x_3)$, where $x_1, x_2, x_3$ are positive real numbers for which $x_1 + x_2 + x_3 = 9$. Then the value of $\log_2(m^3) + \log_3(M^2)$ is \_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

$\left(\frac{3^{y_1} + 3^{y_2} + 3^{y_3}}{3}\right) \ge \left(3^{y_1} \cdot 3^{y_2} \cdot 3^{y_3}\right)^{1/3} = \left(3^{y_1 + y_2 + y_3}\right)^{1/3}$

$\Rightarrow 3^{y_1 + y_2 + y_3} \ge 81$ so $m = \log_3(81) = 4$

$\log_3 x_1 + \log_3 x_2 + \log_3 x_3 = \log_3(x_1 \cdot x_2 \cdot x_3)$

$\because \frac{x_1 + x_2 + x_3}{3} \ge (x_1 \cdot x_2 \cdot x_3)^{1/3} \Rightarrow x_1 x_2 x_3 \le 27$

$M = \log_3 27 = 3$

so $\log_2(m^3) + \log_3(M^2) = 8$


---

## Q14 · Sequences and Series · OK · PDF page 10

Let $a_1, a_2, a_3, \ldots$ be a sequence of positive integers in arithmetic progression with common difference 2. Also, let $b_1, b_2, b_3, \ldots$ be a sequence of positive integers in geometric progression with common ratio 2. If $a_1 = b_1 = c$, then the number of all possible values of $c$, for which the equality

$2(a_1 + a_2 + \ldots + a_n) = b_1 + b_2 + \ldots + b_n$

holds for some positive integer n, is \_\_\_\_\_\_


**Answer:** 1 (± 0)

**Solution:**

$2[a_1 + a_2 + \ldots + a_n] = b_1 + b_2 + \ldots + b_n$

$\Rightarrow 2\frac{n}{2}[2a_1 + (n - 1)\cdot 2] = \frac{b(2^n - 1)}{2 - 1}$

$\Rightarrow n[2c + 2n - 2] = c(2^n - 1)$

$\Rightarrow 2n[c + n - 1] = c(2^n - 1)$

$\Rightarrow c(2^n - 2n - 1) = 2n^2 - 2n$

$\Rightarrow c = \frac{2n^2 - 2n}{2^n - 2n - 1} \ge 1$ ..................(1)

$\Rightarrow 2n(n - 1) \ge 2^n - 2n - 1$

$\Rightarrow 2n^2 + 1 \ge 2^n \Rightarrow n \le 6$

now put $n = 1, 2, \ldots 6$ in equation (1) and using $c \in I$

we get $c = 12$, when $n = 3$ (only one value of c)


---

## Q15 · Trigonometric Functions · OK · PDF page 11

Let $f: [0, 2] \to \mathbb{R}$ be the function defined by

$f(x) = (3 - \sin(2\pi x))\sin\left(\pi x - \frac{\pi}{4}\right) - \sin\left(3\pi x + \frac{\pi}{4}\right)$.

If $\alpha, \beta \in [0, 2]$ are such that $\{x \in [0, 2] : f(x) \ge 0\} = [\alpha, \beta]$, then the value of $\beta - \alpha$ is \_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$3 - \sin 2\pi x > 0\ \ \forall x$

$\Rightarrow \sin\left(\pi x - \frac{\pi}{4}\right) - \sin\left(3\pi x + \frac{\pi}{4}\right) \ge 0$

$\Rightarrow 2\sin\left(-\pi x - \frac{\pi}{4}\right)\cos(2\pi x) \ge 0$

$\Rightarrow 2\sin\left(\pi x + \frac{\pi}{4}\right)\cos 2\pi x \le 0$

Case I $\sin\left(\pi x + \frac{\pi}{4}\right) \ge 0$ and $\cos 2\pi x \le 0$

$\pi \times x + \frac{\pi}{4} \in \left[\frac{\pi}{4}, \pi\right] \cup \left[2\pi, 2\pi + \frac{\pi}{4}\right]$ and $x \in \left[\frac{1}{4}, \frac{3}{4}\right] \cup \left[\frac{5}{4}, \frac{7}{4}\right]$

$\Rightarrow x \in \left[0, \frac{3}{4}\right] \cup \left[\frac{7}{4}, 2\right]$ and $x \in \left[\frac{1}{4}, \frac{3}{4}\right] \cup \left[\frac{5}{4}, \frac{7}{4}\right]$

$\Rightarrow x \in \left[\frac{1}{4}, \frac{3}{4}\right]$ .... (i)

Case II $\sin\left(\pi x + \frac{\pi}{4}\right) \lt 0$ and $\cos 2\pi x > 0$

$\Rightarrow x \in \left[\frac{3}{4}, \frac{7}{4}\right]$ and $\left[0, \frac{1}{4}\right] \cup \left[\frac{3}{4}, \frac{5}{4}\right] \cup \left[\frac{7}{4}, 2\right]$

$\Rightarrow x \in \left(\frac{3}{4}, \frac{5}{4}\right)$ .... (ii)

Hence $x \in \left[\frac{1}{4}, \frac{5}{4}\right]$


---

## Q16 · Vector Algebra · OK · PDF page 11

In a triangle PQR, let $\vec{a} = \overrightarrow{QR}$, $\vec{b} = \overrightarrow{RP}$ and $\vec{c} = \overrightarrow{PQ}$. If $|\vec{a}| = 3$, $|\vec{b}| = 4$ and $\frac{\vec{a}\cdot(\vec{c} - \vec{b})}{\vec{c}\cdot(\vec{a} - \vec{b})} = \frac{|\vec{a}|}{|\vec{a}| + |\vec{b}|}$, then the value of $|\vec{a} \times \vec{b}|^2$ is \_\_\_\_\_\_.


**Answer:** 108 (± 0)

**Solution:**

$\vec{a} + \vec{b} + \vec{c} = 0$

<img src="images/jeeadv-2020-p1-mat-q16/1.png" alt="triangle PQR with P at the top, Q bottom left and R bottom right, and the vectors c from P to Q, b from R to P and a from Q to R">

$\frac{\vec{a}\cdot(\vec{c} - \vec{b})}{\vec{c}\cdot(\vec{a} - \vec{b})} = \frac{-(\vec{b} + \vec{c})\cdot(\vec{c} - \vec{b})}{-(\vec{a} + \vec{b})\cdot(\vec{a} - \vec{b})} = \frac{|\vec{a}|}{|\vec{a}| + |\vec{b}|}$

$\Rightarrow \frac{|\vec{c}|^2 - |\vec{b}|^2}{|\vec{a}|^2 - |\vec{b}|^2} = \frac{3}{3 + 4} = \frac{3}{7}$

$\Rightarrow |\vec{c}|^2 = 13$

$\vec{a} + \vec{b} = -\vec{c} \Rightarrow |\vec{a} + \vec{b}|^2 = |-\vec{c}|^2$

$\Rightarrow |\vec{a}|^2 + |\vec{b}|^2 + 2\vec{a}\cdot\vec{b} = |\vec{c}|^2$

$\Rightarrow 9 + 16 + 2(\vec{a}\cdot\vec{b}) = 13$

$\vec{a}\cdot\vec{b} = -6$

$|\vec{a} \times \vec{b}|^2 + (\vec{a}\cdot\vec{b})^2 = |\vec{a}|^2|\vec{b}|^2$

$|\vec{a} \times \vec{b}|^2 + 36 = (9)(16) \Rightarrow |\vec{a} \times \vec{b}|^2 = 108$


---

## Q17 · Application of Derivatives · OK · PDF page 11

For a polynomial $g(x)$ with real coefficients, let $m_g$ denote the number of distinct real roots of $g(x)$. Suppose $S$ is the set of polynomials with real coefficients defined by

$S = \{(x^2 - 1)^2(a_0 + a_1 x + a_2 x^2 + a_3 x^3) : a_0, a_1, a_2, a_3 \in \mathbb{R}\}$

For a polynomial $f$, let $f'$ and $f''$ denote its first and second order derivatives, respectively. Then the minimum possible value of $(m_{f'} + m_{f''})$, where $f \in S$, is \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$f(x)$ is 7 degree polynomial in $x$

$f'(x) = 2(x^2 - 1)2x(a_0 + a_1 x + a_2 x^2 + a_3 x^3) + (x^2 - 1)^2(a_1 + 2a_2 x + 3a_3 x^2)$

$f'(x) = (x^2 - 1)\left[4x(a_0 + a_1 x + a_2 x^2 + a_3 x^3) + (x^2 - 1)(a_1 + 2a_2 x + 3a_3 x^2)\right]$

$f'(x) = 0$ has at least 2 real roots

$f'(x)$ is 6 degree polynomial in $x$

$f''(x)$ is 5 degree polynomial in $x$

has at least 1 real root.

so minimum value of $m + n = 3$


---

## Q18 · Limits and Derivatives · OK · PDF page 11

Let $e$ denote the base of the natural logarithm. The value of the real number $a$ for which the right hand limit


$$
\lim_{x \to 0^+} \frac{(1 - x)^{1/x} - e^{-1}}{x^a}
$$


is equal to a nonzero real number, is \_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$\lim_{x \to 0^+} \frac{(1 - x)^{1/x}}{ax^{a-1}} \cdot \frac{d}{dx}\left[\frac{\ln(1 - x)}{x}\right] = \lim_{x \to 0^+} \frac{(1 - x)^{1/x}}{ax^{a-1}}\left[\frac{1}{x(x - 1)} - \frac{\ln(1 - x)}{x^2}\right]$

$= \lim_{x \to 0^+} \frac{(1 - x)^{1/x}}{ax^{a-1}}\left[\frac{x - (x - 1)\ln(1 - x)}{x^2(x - 1)}\right]$

$\lim_{x \to 0^+} \frac{(1 - x)^{1/x}\left\{ x + (x - 1)\left(x + \frac{x^2}{2} + \frac{x^3}{3} + \ldots\right)\right\}}{-a(1 - x)x^{a+1}}$

$= \lim_{x \to 0} \frac{(1 - x)^{1/x}\left\{\frac{x^2}{2} + x^3\left(\frac{1}{2} - \frac{1}{3}\right) + x^4\left(\frac{1}{3} - \frac{1}{4}\right) + \ldots\right\}}{-a(1 - x)x^{a+1}}$

which is real number iff $a + 1 = 2 \Rightarrow a = 1$
