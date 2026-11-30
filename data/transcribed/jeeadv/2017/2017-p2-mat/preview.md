# JEE Advanced 2017 Paper 2 · Maths

18 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2017/paper2/2017_2.pdf`


---

## Q37 · Three Dimensional Geometry · OK · PDF page 24

The equation of the plane passing through the point (1, 1, 1) and perpendicular to the planes $2x + y - 2z = 5$ and $3x - 6y - 2z = 7$, is

- **(A)** $14x + 2y - 15z = 1$
- **(B)** $14x - 2y + 15z = 27$
- **(C)** $14x + 2y + 15z = 31$ ✅
- **(D)** $-14x + 2y + 15z = 3$

**Answer:** C

**Solution:**

Let the plane be $a(x - 1) + b(y - 1) + c(z - 1) = 0$.

Direction ratios of its normal $= \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -2 \\ 3 & -6 & -2 \end{vmatrix} = \hat{i}(-14) - \hat{j}(2) + \hat{k}(-15)$

So, $-14(x - 1) - 2(y - 1) - 15(z - 1) = 0$

$14x + 2y + 15z = 31$


---

## Q38 · Vector Algebra · OK · PDF page 24

Let $O$ be the origin and let $PQR$ be an arbitrary triangle. The point $S$ is such that


$$
\overrightarrow{OP} \cdot \overrightarrow{OQ} + \overrightarrow{OR} \cdot \overrightarrow{OS} = \overrightarrow{OR} \cdot \overrightarrow{OP} + \overrightarrow{OQ} \cdot \overrightarrow{OS} = \overrightarrow{OQ} \cdot \overrightarrow{OR} + \overrightarrow{OP} \cdot \overrightarrow{OS}
$$


Then the triangle $PQR$ has $S$ as its

- **(A)** centroid
- **(B)** circumcentre
- **(C)** incentre
- **(D)** orthocenter ✅

**Answer:** D

**Solution:**

<img src="images/jeeadv-2017-p2-mat-q38/1.png" alt="triangle PQR with position vectors p, q, r and the origin O inside it">

$\vec{p}\cdot\vec{q} + \vec{r}\cdot\vec{s} = \vec{r}\cdot\vec{p} + \vec{q}\cdot\vec{s} = \vec{q}\cdot\vec{r} + \vec{p}\cdot\vec{s}$

$\Rightarrow \vec{p}\cdot(\vec{q} - \vec{r}) - \vec{s}\cdot(\vec{q} - \vec{r}) = 0 \Rightarrow \overrightarrow{PS}\cdot\overrightarrow{QR} = 0$

Similarly $\overrightarrow{PQ}\cdot\overrightarrow{SR} = 0$

$\Rightarrow S$ is the orthocentre of the triangle.


---

## Q39 · Differential Equations · OK · PDF page 25

If $y = y(x)$ satisfies the differential equation


$$
8\sqrt{x}\left(\sqrt{9 + \sqrt{x}}\right) dy = \left(\sqrt{4 + \sqrt{9 + \sqrt{x}}}\right)^{-1} dx, \quad x \gt 0
$$


and $y(0) = \sqrt{7}$, then $y(256) =$

- **(A)** 3 ✅
- **(B)** 9
- **(C)** 16
- **(D)** 80

**Answer:** A

**Solution:**

$\frac{dy}{dx} = \frac{\left(\sqrt{4 + \sqrt{9 + \sqrt{x}}}\right)^{-1}}{8\sqrt{x}\sqrt{9 + \sqrt{x}}}$

$dy = \frac{1}{\sqrt{4 + \sqrt{9 + \sqrt{x}}}} \cdot \frac{1}{\sqrt{9 + \sqrt{x}}} \cdot \frac{1}{8\sqrt{x}}\, dx$

Let $4 + \sqrt{9 + \sqrt{x}} = t \Rightarrow \frac{1}{2\sqrt{9 + \sqrt{x}}} \times \frac{1}{2\sqrt{x}}\, dx = dt$

$\int dy = \int \frac{1}{\sqrt{t}} \cdot \frac{1}{2}\, dt$

$y = \sqrt{t} + c$

$y = \sqrt{4 + \sqrt{9 + \sqrt{x}}} + c$

At $x = 0$, $y = \sqrt{7}$: $\sqrt{7} = \sqrt{7} + c \Rightarrow c = 0$

$y = \sqrt{4 + \sqrt{9 + \sqrt{x}}}$

At $x = 256$: $y = \sqrt{4 + \sqrt{9 + \sqrt{256}}} = 3$


---

## Q40 · Application of Derivatives · OK · PDF page 25

If $f: \mathbb{R} \to \mathbb{R}$ is a twice differentiable function such that $f''(x) \gt 0$ for all $x \in \mathbb{R}$, and $f\left(\frac{1}{2}\right) = \frac{1}{2}, f(1) = 1$, then

- **(A)** $f'(1) \le 0$
- **(B)** $0 \lt f'(1) \le \frac{1}{2}$
- **(C)** $\frac{1}{2} \lt f'(1) \le 1$
- **(D)** $f'(1) \gt 1$ ✅

**Answer:** D

**Solution:**

$f''(x) \gt 0$ for all $x \in R$, $f(1/2) = 1/2$, $f(1) = 1$

$\Rightarrow f'(x)$ increases

Let $g(x) = f(x) - x$, $x \in [1/2, 1]$

Then $g'(x) = 0$ has at least one real root in $(1/2, 1)$

$f'(x) = 1$ has at least one real root in $(1/2, 1)$

Hence $f'(x)$ increases $\Rightarrow f'(1) \gt 1$


---

## Q41 · Permutations and Combinations · OK · PDF page 26

How many $3 \times 3$ matrices $M$ with entries from $\{0, 1, 2\}$ are there, for which the sum of the diagonal entries of $M^T M$ is 5?

- **(A)** 126
- **(B)** 198 ✅
- **(C)** 162
- **(D)** 135

**Answer:** B

**Solution:**

$\begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}\begin{bmatrix} a & d & g \\ b & e & h \\ c & f & i \end{bmatrix}$

$a^2 + b^2 + c^2 + d^2 + e^2 + f^2 + g^2 + h^2 + i^2 = 5$

Case I: five (1's) and four (0's): ${}^9C_5 = 126$

Case II: one (2) and one (1): ${}^9C_2 \times 2! = 72$

$\therefore$ Total $= 198$


---

## Q42 · Permutations and Combinations · OK · PDF page 26

Let $S = \{1, 2, 3, \ldots, 9\}$. For $k = 1, 2, \ldots, 5$, let $N_k$ be the number of subsets of $S$, each containing five elements out of which exactly $k$ are odd. Then $N_1 + N_2 + N_3 + N_4 + N_5 =$

- **(A)** 210
- **(B)** 252
- **(C)** 125
- **(D)** 126 ✅

**Answer:** D

**Solution:**

$N_1 = {}^5C_1 \cdot {}^4C_4 = 5$

$N_2 = {}^5C_2 \cdot {}^4C_3 = 40$

$N_3 = {}^5C_3 \cdot {}^4C_2 = 60$

$N_4 = {}^5C_4 \cdot {}^4C_1 = 20$

$N_5 = {}^5C_5 \cdot {}^4C_0 = 1$

$\therefore$ Total $= 126$


---

## Q43 · Probability · OK · PDF page 26

Three randomly chosen nonnegative integers $x, y$ and $z$ are found to satisfy the equation $x + y + z = 10$. Then the probability that $z$ is even, is

- **(A)** $\frac{36}{55}$
- **(B)** $\frac{6}{11}$ ✅
- **(C)** $\frac{1}{2}$
- **(D)** $\frac{5}{11}$

**Answer:** B

**Solution:**

$x + y + z = 10$

Total number of non-negative solutions $= {}^{10+3-1}C_{3-1} = {}^{12}C_2 = 66$

Now let $z = 2n$.

$x + y + 2n = 10$; $n \ge 0$

Total number of non-negative solutions $= 11 + 9 + 7 + 5 + 3 + 1 = 36$

Required probability $= \frac{36}{66} = \frac{6}{11}$


---

## Q44 · Integrals · BONUS · PDF page 27

If $g(x) = \int_{\sin x}^{\sin(2x)} \sin^{-1}(t)\, dt$, then

- **(A)** $g'\left(\frac{\pi}{2}\right) = -2\pi$ ✅
- **(B)** $g'\left(-\frac{\pi}{2}\right) = 2\pi$ ✅
- **(C)** $g'\left(\frac{\pi}{2}\right) = 2\pi$ ✅
- **(D)** $g'\left(-\frac{\pi}{2}\right) = -2\pi$ ✅

**Answer:** A, B, C, D

> ⚠️ The paper prints: due to internal review, all candidates are awarded +4 marks. (The printed working gives g'(+-pi/2) = 0, so none of the options is correct.)

**Solution:**

$g(x) = \int_{\sin x}^{\sin 2x} \sin^{-1}(t)\, dt$

$g'(x) = \sin^{-1}(\sin 2x) \cdot \cos 2x \cdot 2 - \sin^{-1}(\sin x) \cdot \cos x$

$= 2\cos 2x \cdot \sin^{-1}(\sin 2x) - \cos x \cdot \sin^{-1}(\sin x)$

$g'\left(-\frac{\pi}{2}\right) = 2\cos(-\pi)\sin^{-1}(\sin(-\pi)) - \cos\left(-\frac{\pi}{2}\right)\sin^{-1}\left(\sin\left(-\frac{\pi}{2}\right)\right) = 0$

$g'\left(\frac{\pi}{2}\right) = 2\cos(\pi)\sin^{-1}(\sin(\pi)) - \cos\left(\frac{\pi}{2}\right)\sin^{-1}\left(\sin\left(\frac{\pi}{2}\right)\right) = 0$


---

## Q45 · Trigonometric Functions · BONUS · PDF page 27

Let $\alpha$ and $\beta$ be nonzero real numbers such that $2(\cos\beta - \cos\alpha) + \cos\alpha\cos\beta = 1$. Then which of the following is/are true?

- **(A)** $\tan\left(\frac{\alpha}{2}\right) + \sqrt{3}\tan\left(\frac{\beta}{2}\right) = 0$ ✅
- **(B)** $\sqrt{3}\tan\left(\frac{\alpha}{2}\right) + \tan\left(\frac{\beta}{2}\right) = 0$ ✅
- **(C)** $\tan\left(\frac{\alpha}{2}\right) - \sqrt{3}\tan\left(\frac{\beta}{2}\right) = 0$ ✅
- **(D)** $\sqrt{3}\tan\left(\frac{\alpha}{2}\right) - \tan\left(\frac{\beta}{2}\right) = 0$ ✅

**Answer:** A, B, C, D

> ⚠️ The paper prints: due to internal review, all candidates are awarded +4 marks. Resonance's working gives tan(alpha/2) = +-sqrt(3) tan(beta/2), i.e. options A and C, and Resonance's answer is those two (in its own option order).

**Solution:**

$\cos\alpha = \frac{1 - a}{1 + a}$; $a = \tan^2\frac{\alpha}{2}$

$\cos\beta = \frac{1 - b}{1 + b}$; $b = \tan^2\frac{\beta}{2}$

$2\left(\frac{1 - b}{1 + b} - \frac{1 - a}{1 + a}\right) + \left(\frac{1 - a}{1 + a}\right)\left(\frac{1 - b}{1 + b}\right) = 1$

$\Rightarrow 2\big((1 - b)(1 + a) - (1 - a)(1 + b)\big) + (1 - a)(1 - b) = (1 + a)(1 + b)$

$\Rightarrow 2\big(1 + a - b - ab - (1 + b - a - ab)\big) + 1 - a - b + ab = 1 + a + b + ab$

$\Rightarrow 4(a - b) = 2(a + b)$

$\Rightarrow 2a - 2b = a + b$

$\Rightarrow a = 3b$

$\tan^2\frac{\alpha}{2} = 3\tan^2\frac{\beta}{2}$

$\tan\frac{\alpha}{2} = \pm\sqrt{3}\tan\left(\frac{\beta}{2}\right)$


---

## Q46 · Application of Derivatives · OK · PDF page 28

If $f: \mathbb{R} \to \mathbb{R}$ is a differentiable function such that $f'(x) \gt 2f(x)$ for all $x \in \mathbb{R}$, and $f(0) = 1$, then

- **(A)** $f(x)$ is increasing in $(0, \infty)$ ✅
- **(B)** $f(x)$ is decreasing in $(0, \infty)$
- **(C)** $f(x) \gt e^{2x}$ in $(0, \infty)$ ✅
- **(D)** $f'(x) \lt e^{2x}$ in $(0, \infty)$

**Answer:** A, C

**Solution:**

$f'(x) - 2f(x) \gt 0$

$\Rightarrow \frac{d}{dx}\left(f(x)e^{-2x}\right) \gt 0 \Rightarrow g(x) = f(x)e^{-2x}$ is an increasing function.

For $x \gt 0$, $g(x) \gt g(0)$

$\Rightarrow f(x)e^{-2x} \gt 1 \Rightarrow f(x) \gt e^{2x}$

Now $f'(x) \gt 2f(x) \gt 2e^{2x}$

$\therefore f(x)$ is an increasing function


---

## Q47 · Limits and Derivatives · OK · PDF page 28

Let $f(x) = \frac{1 - x(1 + |1 - x|)}{|1 - x|}\cos\left(\frac{1}{1 - x}\right)$ for $x \ne 1$. Then

- **(A)** $\lim_{x \to 1^-} f(x) = 0$ ✅
- **(B)** $\lim_{x \to 1^-} f(x)$ does not exist
- **(C)** $\lim_{x \to 1^+} f(x) = 0$
- **(D)** $\lim_{x \to 1^+} f(x)$ does not exist ✅

**Answer:** A, D

**Solution:**

$f(1^+) = \lim_{h \to 0}\frac{1 - (1 + h)(1 + h)}{h}\cos\frac{1}{h}$

$= \lim_{h \to 0}\frac{1 - (1 + h)^2}{h}\cos\frac{1}{h}$

$= \lim_{h \to 0}\frac{-h^2 - 2h}{h}\cos\frac{1}{h}$

$= \lim_{h \to 0}(-h - 2)\cos\frac{1}{h}$

$\Rightarrow \lim_{h \to 0} f(1^+)$ does not exist

$f(1^-) = \lim_{h \to 0}\frac{1 - (1 - h)(1 + h)}{h}\cos\frac{1}{h}$

$= \lim_{h \to 0}\frac{1 - (1 - h^2)}{h}\cos\frac{1}{h}$

$= \lim_{h \to 0}\frac{h^2}{h}\cos\frac{1}{h}$

$= \lim_{h \to 0} h\cos\frac{1}{h} = 0$


---

## Q48 · Determinants · OK · PDF page 28

If $f(x) = \begin{vmatrix} \cos(2x) & \cos(2x) & \sin(2x) \\ -\cos x & \cos x & -\sin x \\ \sin x & \sin x & \cos x \end{vmatrix}$, then

- **(A)** $f'(x) = 0$ at exactly three points in $(-\pi, \pi)$
- **(B)** $f'(x) = 0$ at more than three points in $(-\pi, \pi)$ ✅
- **(C)** $f(x)$ attains its maximum at $x = 0$ ✅
- **(D)** $f(x)$ attains its minimum at $x = 0$

**Answer:** B, C

**Solution:**

$f(x) = \cos 2x - \cos 2x(-\cos^2 x + \sin^2 x) + \sin 2x(-2\sin x\cos x)$

$f(x) = \cos 4x + \cos 2x$

$\therefore f(x) = 2\cos^2 2x + \cos 2x - 1$

Let $\cos 2x = t$

$\Rightarrow f(x) = 2t^2 + t - 1$ and $t \in [-1, 1]$

$f(x)$ attains its minima at $t = -\frac{1}{4} \in [-1, 1]$

$\therefore f(x)\big|_{\min} = \frac{2}{16} - \frac{1}{4} - 1 = \frac{-9}{8}$

$\therefore f(x)\big|_{\max} = 2 + 1 - 1 = 2$ (when $\cos 2x = 1$)

$f'(x) = -4\sin 4x - 2\sin 2x$

$f'(x) = 0 \Rightarrow 4\sin 4x + 2\sin 2x = 0$

$\Rightarrow 8\sin 2x\cos 2x + 2\sin 2x = 0$

$\Rightarrow 2\sin 2x(4\cos 2x + 1) = 0 \Rightarrow \sin 2x = 0$ or $\cos 2x = -\frac{1}{4}$

<img src="images/jeeadv-2017-p2-mat-q48/1.png" alt="graphs of y = sin 2x and y = cos 2x on (-pi, pi), the latter crossed by the line y = -1/4">

Hence options (B), (C) are correct.


---

## Q49 · Application of Integrals · OK · PDF page 29

If the line $x = \alpha$ divides the area of region $R = \{(x, y) \in \mathbb{R}^2 : x^3 \le y \le x, 0 \le x \le 1\}$ into two equal parts, then

- **(A)** $0 \lt \alpha \le \frac{1}{2}$
- **(B)** $\frac{1}{2} \lt \alpha \lt 1$ ✅
- **(C)** $2\alpha^4 - 4\alpha^2 + 1 = 0$ ✅
- **(D)** $\alpha^4 + 4\alpha^2 - 1 = 0$

**Answer:** B, C

**Solution:**

$\int_0^1 (x - x^3)\,dx = \frac{1}{2} - \frac{1}{4} = \frac{1}{4}$

$\int_0^{\alpha} (x - x^3)\,dx = \frac{1}{8}$

$4\alpha^2 - 2\alpha^4 = 1$

$2\alpha^4 - 4\alpha^2 + 1 = 0$

$2t^2 - 4t + 1 = 0$ (taking $t = \alpha^2$)

$t = \frac{4 \pm \sqrt{16 - 8}}{4} = \frac{4 \pm 2\sqrt{2}}{4}$

$t = \alpha^2 = 1 \pm \frac{1}{\sqrt{2}}$

$\therefore \alpha^2 = 1 - \frac{1}{\sqrt{2}} \Rightarrow \frac{1}{2} \lt \alpha \lt 1$


---

## Q50 · Integrals · OK · PDF page 29

If $I = \sum_{k=1}^{98}\int_k^{k+1}\frac{k+1}{x(x+1)}\,dx$, then

- **(A)** $I \gt \log_e 99$
- **(B)** $I \lt \log_e 99$ ✅
- **(C)** $I \lt \frac{49}{50}$
- **(D)** $I \gt \frac{49}{50}$ ✅

**Answer:** B, D

**Solution:**

Put $x - k = p$

$I = \sum_{k=1}^{98}\int_0^1 \frac{k+1}{(k+p)(k+p+1)}\,dp$

$I \gt \sum_{k=1}^{98}\int_0^1 \frac{k+1}{(k+p+1)^2}\,dp$

$I \gt \sum_{k=1}^{98}(k+1)\left(\frac{-1}{k+p+1}\right)_0^1$

$I \gt \sum_{k=1}^{98}(k+1)\left(\frac{1}{k+1} - \frac{1}{k+2}\right)$

$I \gt \sum_{k=1}^{98}\frac{1}{k+2} = \frac{1}{3} + \cdots + \frac{1}{100}$

$I \gt \frac{1}{100} + \cdots + \frac{1}{100} = \frac{98}{100}$

$I \gt \frac{49}{50}$

$\sum_{k=1}^{98}\int_k^{k+1}\frac{k+1}{x(x+1)}\,dx$

$\frac{k+1}{x(x+1)} \lt \frac{k+1}{x(k+1)}$ ($\because$ least value of $x + 1$ is $k + 1$)

$\Rightarrow \frac{k+1}{x(x+1)} \lt \frac{1}{x}$

$\Rightarrow I \lt \sum_{k=1}^{98}\int_k^{k+1}\frac{1}{x}\,dx$

$\Rightarrow I \lt \sum_{k=1}^{98}\ln(k+1) - \ln k \Rightarrow I \lt \ln 99$


---

## Q51 · Vector Algebra · OK · PDF page 30

Let $O$ be the origin, and $\overrightarrow{OX}, \overrightarrow{OY}, \overrightarrow{OZ}$ be three unit vectors in the directions of the sides $\overrightarrow{QR}, \overrightarrow{RP}, \overrightarrow{PQ}$, respectively, of a triangle $PQR$.

$|\overrightarrow{OX} \times \overrightarrow{OY}| =$

- **(A)** $\sin(P + Q)$ ✅
- **(B)** $\sin 2R$
- **(C)** $\sin(P + R)$
- **(D)** $\sin(Q + R)$

**Answer:** A

**Solution:**

<img src="images/jeeadv-2017-p2-mat-q51/1.png" alt="triangle PQR with the unit vectors OX along QR, OY along RP and OZ along PQ">

$\cos R = -\,\hat{OX}\cdot\hat{OY}$

$\Rightarrow |\cos R| = |\hat{OX}\cdot\hat{OY}|$

$|\hat{OX} \times \hat{OY}| = |\sin R| = |\sin(\pi - (P + Q))| = |\sin(P + Q)| = \sin(P + Q)$


---

## Q52 · Trigonometric Functions · OK · PDF page 30

Let $O$ be the origin, and $\overrightarrow{OX}, \overrightarrow{OY}, \overrightarrow{OZ}$ be three unit vectors in the directions of the sides $\overrightarrow{QR}, \overrightarrow{RP}, \overrightarrow{PQ}$, respectively, of a triangle $PQR$.

If the triangle $PQR$ varies, then the minimum value of $\cos(P + Q) + \cos(Q + R) + \cos(R + P)$ is

- **(A)** $-\frac{5}{3}$
- **(B)** $-\frac{3}{2}$ ✅
- **(C)** $\frac{3}{2}$
- **(D)** $\frac{5}{3}$

**Answer:** B

**Solution:**

<img src="images/jeeadv-2017-p2-mat-q52/1.png" alt="a triangle PQR">

$\cos(P + Q) + \cos(Q + R) + \cos(R + P) = -\cos R - \cos P - \cos Q$

In any triangle $\Delta$, maximum of $\cos P + \cos Q + \cos R = \frac{3}{2}$

So the minimum value of the given expression is $-\frac{3}{2}$


---

## Q53 · Sequences and Series · OK · PDF page 31

Let $p, q$ be integers and let $\alpha, \beta$ be the roots of the equation $x^2 - x - 1 = 0$, where $\alpha \ne \beta$. For $n = 0, 1, 2, \ldots$, let $a_n = p\alpha^n + q\beta^n$.

FACT: If $a$ and $b$ are rational numbers and $a + b\sqrt{5} = 0$, then $a = 0 = b$.

$a_{12} =$

- **(A)** $a_{11} - a_{10}$
- **(B)** $a_{11} + a_{10}$ ✅
- **(C)** $2a_{11} + a_{10}$
- **(D)** $a_{11} + 2a_{10}$

**Answer:** B

**Solution:**

As $\alpha$ and $\beta$ are roots of the equation $x^2 - x - 1 = 0$, we get:

$\alpha^2 - \alpha - 1 = 0 \Rightarrow \alpha^2 = \alpha + 1$

$\beta^2 - \beta - 1 = 0 \Rightarrow \beta^2 = \beta + 1$

$\therefore a_{11} + a_{10} = p\alpha^{11} + q\beta^{11} + p\alpha^{10} + q\beta^{10}$

$= p\alpha^{10}(\alpha + 1) + q\beta^{10}(\beta + 1)$

$= p\alpha^{10} \times \alpha^2 + q\beta^{10} \times \beta^2$

$= p\alpha^{12} + q\beta^{12}$

$= a_{12}$


---

## Q54 · Sequences and Series · OK · PDF page 31

Let $p, q$ be integers and let $\alpha, \beta$ be the roots of the equation $x^2 - x - 1 = 0$, where $\alpha \ne \beta$. For $n = 0, 1, 2, \ldots$, let $a_n = p\alpha^n + q\beta^n$.

FACT: If $a$ and $b$ are rational numbers and $a + b\sqrt{5} = 0$, then $a = 0 = b$.

If $a_4 = 28$, then $p + 2q =$

- **(A)** 21
- **(B)** 14
- **(C)** 7
- **(D)** 12 ✅

**Answer:** D

**Solution:**

$a_{n+2} = a_{n+1} + a_n$

$a_4 = a_3 + a_2 = 3a_1 + 2a_0 = 3p\alpha + 3q\beta + 2(p + q)$

As $\alpha = \frac{1 + \sqrt{5}}{2}$, $\beta = \frac{1 - \sqrt{5}}{2}$, we get

$a_4 = 3p\left(\frac{1 + \sqrt{5}}{2}\right) + 3q\left(\frac{1 - \sqrt{5}}{2}\right) + 2p + 2q = 28$

$\Rightarrow \left(\frac{3p}{2} + \frac{3q}{2} + 2p + 2q - 28\right) + \sqrt{5}\left(\frac{3p}{2} - \frac{3q}{2}\right) = 0$ $\ldots$(i)

and $\frac{3p}{2} - \frac{3q}{2} = 0$ $\ldots$(ii)

$\Rightarrow p = q$ (from (ii))

$\Rightarrow 7p = 28$ (from (i) and (ii))

$\Rightarrow p = 4$, $q = 4$

$\Rightarrow p + 2q = 12$
