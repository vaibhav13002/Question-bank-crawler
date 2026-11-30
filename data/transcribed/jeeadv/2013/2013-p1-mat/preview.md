# JEE Advanced 2013 Paper 1 · Maths

20 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2013/paper1/2013_1.pdf`


---

## Q41 · Complex Numbers and Quadratic Equations · OK · PDF page 28

Let complex numbers $\alpha$ and $\frac{1}{\bar{\alpha}}$ lie on circles $(x - x_0)^2 + (y - y_0)^2 = r^2$ and $(x - x_0)^2 + (y - y_0)^2 = 4r^2$, respectively. If $z_0 = x_0 + iy_0$ satisfies the equation $2|z_0|^2 = r^2 + 2$, then $|\alpha| =$

- **(A)** $\frac{1}{\sqrt{2}}$
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{1}{\sqrt{7}}$ ✅
- **(D)** $\frac{1}{3}$

**Answer:** C

**Solution:**

$|z - z_0| = r$

$|z - z_0| = 2r$

$|\alpha - z_0| = r$

$\left|\frac{1}{\bar{\alpha}} - z_0\right| = 2r \qquad \alpha\bar{\alpha} = |\alpha|^2$

$\left|\frac{\alpha}{|\alpha|^2} - z_0\right| = 2r$

$(\alpha - z_0)(\bar{\alpha} - \bar{z}_0) = r^2 \Rightarrow |\alpha|^2 - z_0\bar{\alpha} - \alpha\bar{z}_0 + |z_0|^2 = r^2$

$\left(\frac{\alpha}{|\alpha|^2} - z_0\right)\left(\frac{\bar{\alpha}}{|\alpha|^2} - \bar{z}_0\right) = 4r^2 \Rightarrow \frac{|\alpha|^2}{|\alpha|^4} - \frac{z_0\bar{\alpha}}{|\alpha|^2} - \frac{\bar{z}_0\alpha}{|\alpha|^2} + |z_0|^2 = 4r^2$

$1 - z_0\bar{\alpha} - \bar{z}_0\alpha + |z_0|^2|\alpha|^2 = 4r^2|\alpha|^2$

$\Rightarrow (|\alpha|^2 - 1) + |z_0|^2(1 - |\alpha|^2) = r^2(1 - 4|\alpha|^2)$

$(|\alpha|^2 - 1)\left(1 - \frac{r^2 + 2}{2}\right) = r^2(1 - 4|\alpha|^2)$

$(|\alpha|^2 - 1)\left(\frac{-r^2}{2}\right) = r^2(1 - 4|\alpha|^2)$

$|\alpha|^2 - 1 = -2 + 8|\alpha|^2$

$1 = 7|\alpha|^2 \Rightarrow |\alpha| = \frac{1}{\sqrt{7}}$


---

## Q42 · Probability · OK · PDF page 29

Four persons independently solve a certain problem correctly with probabilities $\frac{1}{2}, \frac{3}{4}, \frac{1}{4}, \frac{1}{8}$. Then the probability that the problem is solved correctly by at least one of them is

- **(A)** $\frac{235}{256}$ ✅
- **(B)** $\frac{21}{256}$
- **(C)** $\frac{3}{256}$
- **(D)** $\frac{253}{256}$

**Answer:** A

**Solution:**

P(problem solved by at least one) = 1 &minus; P(problem is not solved by all)

$= 1 - P(\bar{A})P(\bar{B})P(\bar{C})P(\bar{D})$

$= 1 - \left(\frac{1}{2}\right)\left(\frac{1}{4}\right)\left(\frac{3}{4}\right)\left(\frac{7}{8}\right) = 1 - \frac{21}{256} = \frac{235}{256}$


---

## Q43 · Integrals · OK · PDF page 30

Let $f: \left[\frac{1}{2}, 1\right] \rightarrow \mathbb{R}$ (the set of all real numbers) be a positive, non-constant and differentiable function such that $f'(x) \lt 2f(x)$ and $f\left(\frac{1}{2}\right) = 1$. Then the value of $\displaystyle\int_{1/2}^{1} f(x)\,dx$ lies in the interval

- **(A)** $(2e - 1, 2e)$
- **(B)** $(e - 1, 2e - 1)$
- **(C)** $\left(\frac{e - 1}{2}, e - 1\right)$
- **(D)** $\left(0, \frac{e - 1}{2}\right)$ ✅

**Answer:** D

**Solution:**

$f'(x) - 2f(x) \lt 0$

$\frac{d}{dx}\left(e^{-2x}f(x)\right) \lt 0$

$\Rightarrow e^{-2x}f(x)$ is decreasing

$\Rightarrow x \gt \frac{1}{2}$

$e^{-2x}f(x) \lt \frac{1}{e}$

$\Rightarrow f(x) \lt e^{2x - 1}$

$\Rightarrow 0 \lt \displaystyle\int_{1/2}^{1} f(x)\,dx \lt \displaystyle\int_{1/2}^{1} e^{2x-1}\,dx \Rightarrow 0 \lt \displaystyle\int_{1/2}^{1} f(x)\,dx \lt \frac{e - 1}{2}$


---

## Q44 · Application of Derivatives · OK · PDF page 30

The number of points in $(-\infty, \infty)$, for which $x^2 - x\sin x - \cos x = 0$, is

- **(A)** 6
- **(B)** 4
- **(C)** 2 ✅
- **(D)** 0

**Answer:** C

**Solution:**

$x^2 = x\sin x + \cos x$

$f(x) = x^2$

$g(x) = x\sin x + \cos x$

$g'(x) = \sin x + x\cos x - \sin x$

$g'(x) = x\cos x$

<img src="images/jeeadv-2013-p1-mat-q44/1.png" alt="graphs of y = x squared and y = x sin x + cos x, which meet at two points, one on each side of the y-axis">

Only two solutions.


---

## Q45 · Application of Integrals · OK · PDF page 31

The area enclosed by the curves $y = \sin x + \cos x$ and $y = |\cos x - \sin x|$ over the interval $\left[0, \frac{\pi}{2}\right]$ is

- **(A)** $4(\sqrt{2} - 1)$
- **(B)** $2\sqrt{2}(\sqrt{2} - 1)$ ✅
- **(C)** $2(\sqrt{2} + 1)$
- **(D)** $2\sqrt{2}(\sqrt{2} + 1)$

**Answer:** B

**Solution:**

Given $y = \sin x + \cos x,\ x \in [0, \pi/2]$

$\frac{dy}{dx} = \cos x - \sin x$

$y = |\cos x - \sin x| = \begin{cases} \cos x - \sin x & x \in [0, \pi/4] \\ \sin x - \cos x & x \in [\pi/4, \pi/2] \end{cases}$

required area $= \displaystyle\int_0^{\pi/4} \left|(\sin x + \cos x) - (\cos x - \sin x)\right|dx + \int_{\pi/4}^{\pi/2} |2\cos x|\,dx$

$= \displaystyle\int_0^{\pi/4} |2\sin x|\,dx + \int_{\pi/4}^{\pi/2} |2\cos x|\,dx$

$= 2\left(-\cos x\right)_0^{\pi/4} + 2\left(\sin x\right)_{\pi/4}^{\pi/2}$

$= 2\left[-\frac{1}{\sqrt{2}} + 1 + 1 - \frac{1}{\sqrt{2}}\right]$

$= 2\left(2 - \frac{2}{\sqrt{2}}\right) = 2(2 - \sqrt{2}) = 4 - 2\sqrt{2} = 2\sqrt{2}(\sqrt{2} - 1)$

<img src="images/jeeadv-2013-p1-mat-q45/1.png" alt="the curves y = root 2 sin(x + pi/4) and y = root 2 |cos(x + pi/4)| on 0 to pi/2, with the lens-shaped region between them shaded">


---

## Q46 · Differential Equations · OK · PDF page 31

A curve passes through the point $\left(1, \frac{\pi}{6}\right)$. Let the slope of the curve at each point $(x, y)$ be $\frac{y}{x} + \sec\left(\frac{y}{x}\right),\ x \gt 0$. Then the equation of the curve is

- **(A)** $\sin\left(\frac{y}{x}\right) = \log x + \frac{1}{2}$ ✅
- **(B)** $\operatorname{cosec}\left(\frac{y}{x}\right) = \log x + 2$
- **(C)** $\sec\left(\frac{2y}{x}\right) = \log x + 2$
- **(D)** $\cos\left(\frac{2y}{x}\right) = \log x + \frac{1}{2}$

**Answer:** A

**Solution:**

Given slope at $(x, y)$ is $\frac{dy}{dx} = \frac{y}{x} + \sec(y/x)$

let $\frac{y}{x} = t \Rightarrow y = xt \Rightarrow \frac{dy}{dx} = t + x\frac{dt}{dx}$

$t + x\frac{dt}{dx} = t + \sec t$

$\int \cos t\,dt = \int \frac{1}{x}\,dx$

$\sin t = \ln x + c$

$\sin(y/x) = \ln x + c$

This curve passes through $(1, \pi/6)$

$\sin(\pi/6) = \ln(1) + c \Rightarrow c = 1/2$

$\sin(y/x) = \ln x + 1/2$


---

## Q47 · Inverse Trigonometric Functions · OK · PDF page 32

The value of $\cot\left(\displaystyle\sum_{n=1}^{23} \cot^{-1}\left(1 + \sum_{k=1}^{n} 2k\right)\right)$ is

- **(A)** $\frac{23}{25}$
- **(B)** $\frac{25}{23}$ ✅
- **(C)** $\frac{23}{24}$
- **(D)** $\frac{24}{23}$

**Answer:** B

**Solution:**

$\cot\displaystyle\sum_{n=1}^{23} \cot^{-1}(1 + 2 + 4 + 6 + \ldots + 2n)$

$\cot\sum \cot^{-1}(1 + n(n + 1))$

$\cot\sum \tan^{-1}\frac{(n + 1) - n}{1 + n(n + 1)}$

$\cot\displaystyle\sum_{n=1}^{23}\left(\tan^{-1}(n + 1) - \tan^{-1}n\right)$

$\cot(\tan^{-1}24 - \tan^{-1}1)$

$\cot\left(\tan^{-1}\frac{24 - 1}{1 + 24}\right)$

$\cot\left(\cot^{-1}\frac{25}{23}\right) = \frac{25}{23}$


---

## Q48 · Straight Lines · OK · PDF page 32

For $a \gt b \gt c \gt 0$, the distance between $(1, 1)$ and the point of intersection of the lines $ax + by + c = 0$ and $bx + ay + c = 0$ is less than $2\sqrt{2}$. Then

- **(A)** $a + b - c \gt 0$ ✅
- **(B)** $a - b + c \lt 0$
- **(C)** $a - b + c \gt 0$ ✅
- **(D)** $a + b - c \lt 0$

**Answer:** A, C

> ⚠️ The official answer is printed as 'A or C or AC': both (A) and (C) are accepted for this single-correct question. Resonance's answer: A or C or Bonus.

**Solution:**

As $a \gt b \gt c \gt 0 \Rightarrow a - c \gt 0$ and $b \gt 0 \Rightarrow a + b - c \gt 0 \Rightarrow$ option (A) is correct

Further $a \gt b$ and $c \gt 0 \Rightarrow a - b \gt 0$ and $c \gt 0 \Rightarrow a - b + c \gt 0 \Rightarrow$ option (C) is correct

Aliter

$(a - b)x + (b - a)y = 0 \Rightarrow x = y$

$\Rightarrow$ Point of intersection $\left(\frac{-c}{a + b}, \frac{-c}{a + b}\right)$

Now $\sqrt{\left(1 + \frac{c}{a + b}\right)^2 + \left(1 + \frac{c}{a + b}\right)^2} \lt 2\sqrt{2}$

$\Rightarrow \sqrt{2}\left(\frac{a + b + c}{a + b}\right) \lt 2\sqrt{2}$

$\Rightarrow a + b - c \gt 0$


---

## Q49 · Three Dimensional Geometry · OK · PDF page 33

Perpendiculars are drawn from points on the line $\frac{x + 2}{2} = \frac{y + 1}{-1} = \frac{z}{3}$ to the plane $x + y + z = 3$. The feet of perpendiculars lie on the line

- **(A)** $\frac{x}{5} = \frac{y - 1}{8} = \frac{z - 2}{-13}$
- **(B)** $\frac{x}{2} = \frac{y - 1}{3} = \frac{z - 2}{-5}$
- **(C)** $\frac{x}{4} = \frac{y - 1}{3} = \frac{z - 2}{-7}$
- **(D)** $\frac{x}{2} = \frac{y - 1}{-7} = \frac{z - 2}{5}$ ✅

**Answer:** D

**Solution:**

Any point on line $\frac{x + 2}{2} = \frac{y + 1}{-1} = \frac{z}{3} = \lambda$

Let any two points on this line be $A(-2, -1, 0),\ B(0, -2, 3)$ (put $\lambda = 0, 1$)

Let foot of perpendicular from $A(-2, -1, 0)$ on the plane be $(\alpha, \beta, \gamma)$

$\Rightarrow \frac{\alpha + 2}{1} = \frac{\beta + 1}{1} = \frac{\gamma - 0}{1} = \mu$ (say)

Also, $\alpha + \beta + \gamma = 3$

$\Rightarrow \mu - 2 + \mu - 1 + \mu = 3 \Rightarrow \mu = 2$

$\Rightarrow M(0, 1, 2)$

Similarly foot of perpendicular from $B(0, -2, 3)$ on the plane is $N\left(\frac{2}{3}, \frac{-4}{3}, \frac{11}{3}\right)$

So, equation of $MN$ is $\frac{x - 0}{2/3} = \frac{y - 1}{-7/3} = \frac{z - 2}{5/3}$.


---

## Q50 · Vector Algebra · OK · PDF page 33

Let $\overrightarrow{PR} = 3\hat{i} + \hat{j} - 2\hat{k}$ and $\overrightarrow{SQ} = \hat{i} - 3\hat{j} - 4\hat{k}$ determine diagonals of a parallelogram $PQRS$ and $\overrightarrow{PT} = \hat{i} + 2\hat{j} + 3\hat{k}$ be another vector. Then the volume of the parallelepiped determined by the vectors $\overrightarrow{PT}$, $\overrightarrow{PQ}$ and $\overrightarrow{PS}$ is

- **(A)** 5
- **(B)** 20
- **(C)** 10 ✅
- **(D)** 30

**Answer:** C

**Solution:**

$\overrightarrow{PR} = \overrightarrow{PQ} + \overrightarrow{PS}$

$\overrightarrow{SQ} = \overrightarrow{PQ} - \overrightarrow{PS}$

$\overrightarrow{PS} = \frac{\overrightarrow{PR} - \overrightarrow{SQ}}{2}$

$\overrightarrow{PQ} = \frac{\overrightarrow{PR} + \overrightarrow{SQ}}{2}$

$V = \left|\left[\overrightarrow{PQ}\ \overrightarrow{PS}\ \overrightarrow{PT}\right]\right|$

$V = \frac{1}{4}\left|\left[\overrightarrow{PR} + \overrightarrow{SQ},\ \overrightarrow{PR} - \overrightarrow{SQ},\ \overrightarrow{PT}\right]\right|$

$V = \frac{1}{2}\left|\left[\overrightarrow{PR},\ \overrightarrow{SQ},\ \overrightarrow{PT}\right]\right|$

$\frac{1}{2}\begin{vmatrix} 3 & 1 & -2 \\ 1 & -3 & -4 \\ 1 & 2 & 3 \end{vmatrix} = \frac{1}{2}(-3 - 7 - 10) = 10$


---

## Q51 · Sequences and Series · OK · PDF page 34

Let $S_n = \displaystyle\sum_{k=1}^{4n} (-1)^{\frac{k(k+1)}{2}} k^2$. Then $S_n$ can take value(s)

- **(A)** 1056 ✅
- **(B)** 1088
- **(C)** 1120
- **(D)** 1332 ✅

**Answer:** A, D

**Solution:**

$S_n = \displaystyle\sum_{k=1}^{4n} (-1)^{\frac{k(k+1)}{2}} k^2$

$= -1^2 - 2^2 + 3^2 + 4^2 - 5^2 - 6^2 + 7^2 + 8^2 + \ldots$

$= (3^2 - 1) + (4^2 - 2^2) + (7^2 - 5^2) + (8^2 - 6^2) + \ldots$

$= 2[\underbrace{4 + 6 + 12 + 14 + 20 + 22 + \ldots}_{2n\ \text{terms}}]$

$= 2[(4 + 12 + 20 + \ldots) + (6 + 14 + 22 + \ldots)]$ ($n$ terms each)

$= 2\left[\frac{n}{2}(4 \times 2 + (n - 1)8) + \frac{n}{2}(2 \times 6 + (n - 1)8)\right]$

$= 2[n(4 + 4n - 4) + n(6 + 4n - 4)]$

$= 2(4n^2 + (4n + 2)n)$

$= 2(8n^2 + 2n)$

$= 4n(4n + 1)$

(A) $1056 = 32 \times 33$, $n = 8$

(B) $1088 = 32 \times 34$

(C) $1120 = 32 \times 35$

(D) $1332 = 36 \times 37$, $n = 9$


---

## Q52 · Matrices · OK · PDF page 35

For $3 \times 3$ matrices $M$ and $N$, which of the following statement(s) is (are) <b>NOT</b> correct?

- **(A)** $N^TMN$ is symmetric or skew symmetric, according as $M$ is symmetric or skew symmetric
- **(B)** $MN - NM$ is skew symmetric for all symmetric matrices $M$ and $N$
- **(C)** $MN$ is symmetric for all symmetric matrices $M$ and $N$ ✅
- **(D)** $(\operatorname{adj} M)(\operatorname{adj} N) = \operatorname{adj}(MN)$ for all invertible matrices $M$ and $N$ ✅

**Answer:** C, D

**Solution:**

(A) $(N^TMN)^T = N^TM^TN$ is symmetric if $M$ is symmetric and skew-symmetric if $M$ is skew-symmetric.

(B) $(MN - NM)^T = (MN)^T - (NM)^T = NM - MN = -(MN - NM)$, skew symmetric

(C) $(MN)^T = N^TM^T = NM \neq MN$, hence NOT correct

(D) standard result is $\operatorname{adj}(MN) = (\operatorname{adj} N)(\operatorname{adj} M) \neq (\operatorname{adj} M)(\operatorname{adj} N)$


---

## Q53 · Application of Derivatives · OK · PDF page 36

Let $f(x) = x\sin\pi x,\ x \gt 0$. Then for all natural numbers $n$, $f'(x)$ vanishes at

- **(A)** a unique point in the interval $\left(n, n + \frac{1}{2}\right)$
- **(B)** a unique point in the interval $\left(n + \frac{1}{2}, n + 1\right)$ ✅
- **(C)** a unique point in the interval $(n, n + 1)$ ✅
- **(D)** two points in the interval $(n, n + 1)$

**Answer:** B, C

**Solution:**

$f(x) = x\sin\pi x,\ x \gt 0$

$f'(x) = \sin\pi x + \pi x\cos\pi x = 0$

$\tan\pi x = -\pi x$

<img src="images/jeeadv-2013-p1-mat-q53/1.png" alt="graphs of y = tan(pi x) and the line y = -pi x, which meet once in each interval (n + 1/2, n + 1)">


---

## Q54 · Application of Derivatives · OK · PDF page 37

A rectangular sheet of fixed perimeter with sides having their lengths in the ratio 8 : 15 is converted into an open rectangular box by folding after removing squares of equal area from all four corners. If the total area of removed squares is 100, the resulting box has maximum volume. Then the lengths of the sides of the rectangular sheet are

- **(A)** 24 ✅
- **(B)** 32
- **(C)** 45 ✅
- **(D)** 60

**Answer:** A, C

**Solution:**

<img src="images/jeeadv-2013-p1-mat-q54/1.png" alt="a rectangular sheet with a square of side a removed at each of its four corners">

Let $\ell = 8x,\ b = 15x$

$\therefore$ Volume $= (8x - 2a)(15x - 2a)(a) = 4a^3 - 46a^2x + 120ax^2$

$\frac{dV}{da} = 6a^2 - 46ax + 60x^2$

$\left(\frac{dV}{da}\right)_{\text{at } a=5} = 0$

$\therefore x = 3$ and $\frac{5}{6}$

$\frac{d^2V}{da^2} = 6a - 23x$

$\left(\frac{d^2V}{da^2}\right)_{\text{at } a=5,\ x=3} \lt 0$, so at $x = 3$ gives maxima

$\left(\frac{d^2V}{da^2}\right)_{\text{at } a=5,\ x=5/6} \gt 0$, so at $x = \frac{5}{6}$ gives minima.

$\frac{dV}{da} = 0$ when $a = 5$ given ($\because 4a^2 = 100$ given for maximum volume)

at $a = 5$, by $\frac{dV}{da} = 0 \Rightarrow 6x^2 - 23x + 15 = 0$

$x = 3$ or $5/6$

So $x = 3$ (for max volume): $8x = 24,\ 15x = 45$


---

## Q55 · Three Dimensional Geometry · OK · PDF page 37

A line $l$ passing through the origin is perpendicular to the lines

$l_1: (3 + t)\hat{i} + (-1 + 2t)\hat{j} + (4 + 2t)\hat{k},\ -\infty \lt t \lt \infty$

$l_2: (3 + 2s)\hat{i} + (3 + 2s)\hat{j} + (2 + s)\hat{k},\ -\infty \lt s \lt \infty$

Then, the coordinate(s) of the point(s) on $l_2$ at a distance of $\sqrt{17}$ from the point of intersection of $l$ and $l_1$ is (are)

- **(A)** $\left(\frac{7}{3}, \frac{7}{3}, \frac{5}{3}\right)$
- **(B)** $(-1, -1, 0)$ ✅
- **(C)** $(1, 1, 1)$
- **(D)** $\left(\frac{7}{9}, \frac{7}{9}, \frac{8}{9}\right)$ ✅

**Answer:** B, D

**Solution:**

Let equation of line $\ell$ be $\frac{x - 0}{a} = \frac{y - 0}{b} = \frac{z - 0}{c} = k$

This line $\ell$ is perpendicular to given lines $\ell_1$ and $\ell_2$.

Hence $a + 2b + 2c = 0$ and $2a + 2b + c = 0$

$\frac{a}{-2} = \frac{b}{3} = \frac{c}{-2}$

Hence equation of $\ell$ is $\frac{x}{-2} = \frac{y}{3} = \frac{z}{-2} = k_1,\ k_2$ (for $\ell_1$, for $\ell_2$)

Now $A(-2k_1, 3k_1, -2k_1)$, $B(-2k_2, 3k_2, -2k_2)$

Point $A$ satisfies $\ell_1$:

$-2k_1\hat{i} + 3k_1\hat{j} - 2k_1\hat{k} = (3 + t)\hat{i} + (-1 + 2t)\hat{j} + (4 + 2t)\hat{k}$

$3 + t = -2k_1$ .......(1)

$-1 + 2t = 3k_1$ .......(2)

$4 + 2t = -2k_1$ .......(3)

(2) &amp; (3) $-5 = 5k_1 \Rightarrow k_1 = -1 \Rightarrow A(2, -3, 2)$

Let any point on $\ell_2$ be $(3 + 2S, 3 + 2S, 2 + S)$

Given $\sqrt{(1 + 2S)^2 + (6 + 2S)^2 + (S)^2} = \sqrt{17}$

$9S^2 + 28S + 37 = 17$

$9S^2 + 28S + 20 = 0$

$9S^2 + 18S + 10S + 20 = 0$

$9S(S + 2) + 10(S + 2) = 0$

$S = -2, -10/9$

Hence $(-1, -1, 0),\ (7/9, 7/9, 8/9)$


---

## Q56 · Binomial Theorem · OK · PDF page 38

The coefficients of three consecutive terms of $(1 + x)^{n+5}$ are in the ratio 5 : 10 : 14. Then $n =$


**Answer:** 6 (± 0)

**Solution:**

${}^{n+5}C_{r-1} : {}^{n+5}C_r : {}^{n+5}C_{r+1} = 5 : 10 : 14$

$\Rightarrow \frac{{}^{n+5}C_r}{{}^{n+5}C_{r-1}} = \frac{10}{5}$ &amp; $\frac{{}^{n+5}C_{r+1}}{{}^{n+5}C_r} = \frac{14}{10}$

$\Rightarrow \frac{(n + 5) - r + 1}{r} = 2$ &amp; $\frac{(n + 5) - (r + 1) + 1}{r + 1} = \frac{7}{5}$

$\Rightarrow \frac{n + 6}{r} = 3$ &amp; $\frac{n + 6}{r + 1} = \frac{12}{5}$

$\Rightarrow 3r = \frac{12}{5}(r + 1)$

$\Rightarrow r = 4$

$\therefore n + 6 = 12 \Rightarrow n = 6$


---

## Q57 · Sequences and Series · OK · PDF page 38

A pack contains $n$ cards numbered from 1 to $n$. Two consecutive numbered cards are removed from the pack and the sum of the numbers on the remaining cards is 1224. If the smaller of the numbers on the removed cards is $k$, then $k - 20 =$


**Answer:** 5 (± 0)

**Solution:**

Numbers removed are $k$ and $k + 1$

now $\frac{n(n + 1)}{2} - k - (k + 1) = 1224$

$\Rightarrow n^2 + n - 4k = 2450$

$\Rightarrow n^2 + n - 2450 = 4k$

$\Rightarrow (n + 50)(n - 49) = 4k$

$\Rightarrow n \gt 49$

Alternative

$\therefore$ To satisfy this equation $n$ should be of the form of $(4p + 1)$ or $(4p + 2)$; taking $n = 50$

$\Rightarrow 4k = 100$

$\Rightarrow k = 25$

$\therefore k - 20 = 5$

Now if we take $n = 53$, $k = 103$, $n \lt k$, so not possible.

Hence $n \geq 53$ will not be possible.


---

## Q58 · Probability · OK · PDF page 39

Of the three independent events $E_1$, $E_2$ and $E_3$, the probability that only $E_1$ occurs is $\alpha$, only $E_2$ occurs is $\beta$ and only $E_3$ occurs is $\gamma$. Let the probability $p$ that none of events $E_1$, $E_2$ or $E_3$ occurs satisfy the equations $(\alpha - 2\beta)p = \alpha\beta$ and $(\beta - 3\gamma)p = 2\beta\gamma$. All the given probabilities are assumed to lie in the interval $(0, 1)$.

Then $\dfrac{\text{Probability of occurrence of } E_1}{\text{Probability of occurrence of } E_3} =$


**Answer:** 6 (± 0)

**Solution:**

Let $x, y, z$ be probability of $E_1, E_2, E_3$ respectively

$\Rightarrow x(1 - y)(1 - z) = \alpha$

$\Rightarrow y(1 - x)(1 - z) = \beta$

$\Rightarrow z(1 - x)(1 - y) = \gamma$

$\Rightarrow (1 - x)(1 - y)(1 - z) = p$

Putting in the given relation we get $x = 2y$ and $y = 3z$

$\Rightarrow x = 6z \Rightarrow \frac{x}{z} = 6$


---

## Q59 · Conic Sections · OK · PDF page 40

A vertical line passing through the point $(h, 0)$ intersects the ellipse $\frac{x^2}{4} + \frac{y^2}{3} = 1$ at the points $P$ and $Q$. Let the tangents to the ellipse at $P$ and $Q$ meet at the point $R$. If $\Delta(h)$ = area of the triangle $PQR$, $\Delta_1 = \max_{1/2 \leq h \leq 1} \Delta(h)$ and $\Delta_2 = \min_{1/2 \leq h \leq 1} \Delta(h)$, then $\frac{8}{\sqrt{5}}\Delta_1 - 8\Delta_2 =$


**Answer:** 9 (± 0)

**Solution:**

Point of intersection of tangents at $P$ and $Q$ is $R(2\sec\theta, 0)$

Area of $\triangle PQR = \frac{1}{2} \cdot 2\sqrt{3}\sin\theta \cdot (2\sec\theta - 2\cos\theta)$

$\Rightarrow \Delta = 2\sqrt{3} \cdot \frac{\sin^3\theta}{\cos\theta}$; where $\cos\theta \in \left[\frac{1}{4}, \frac{1}{2}\right]$

<img src="images/jeeadv-2013-p1-mat-q59/1.png" alt="the ellipse with the vertical line x = h = 2 cos(theta) meeting it at P(2 cos theta, root 3 sin theta) and Q(2 cos theta, minus root 3 sin theta), and the tangents at P and Q meeting at R(2 sec theta, 0)">

Now $\frac{d\Delta}{d\theta} = \frac{2\sqrt{3}\left|\cos\theta \cdot 3\sin^2\theta\cos\theta - \sin^3\theta(-\sin\theta)\right|}{\cos^2\theta} \gt 0$

As $\theta$ increases, $\Delta$ increases $\Rightarrow$ when $\cos\theta$ decreases, $\Delta$ increases

$\therefore \Delta_{\min}$ occurs at $\cos\theta = 1/2$. Therefore $\Delta_2 = 2\sqrt{3} \cdot \frac{(1 - 1/4)^{3/2}}{1/2} = 4\sqrt{3} \cdot \frac{3\sqrt{3}}{8} = \frac{36}{8}$

$\Delta_{\max}$ occurs at $\cos\theta = 1/4$. Therefore $\Delta_1 = 2\sqrt{3} \cdot \frac{(1 - 1/16)^{3/2}}{1/4} = 8\sqrt{3} \cdot \frac{15\sqrt{15}}{4 \cdot 4 \cdot 4} = \frac{2\sqrt{3} \cdot 15 \cdot \sqrt{3}\sqrt{5}}{16}$

$\Rightarrow \Delta_1 = \frac{45}{8}\sqrt{5}$

Now $\frac{8}{\sqrt{5}}\Delta_1 - 8\Delta_2 = 45 - 36 = 9$


---

## Q60 · Vector Algebra · OK · PDF page 40

Consider the set of eight vectors $V = \{a\hat{i} + b\hat{j} + c\hat{k} : a, b, c \in \{-1, 1\}\}$. Three non-coplanar vectors can be chosen from $V$ in $2^p$ ways. Then $p$ is


**Answer:** 5 (± 0)

**Solution:**

Among the set of eight vectors, four vectors form body diagonals of a cube, the remaining four will be parallel (unlike) vectors.

Number of ways of selecting three vectors will be ${}^4C_3 \times 2 \times 2 \times 2 = 2^5$

Hence $p = 5$

Alternative

Eight vectors

$\vec{x} \equiv \hat{i} + \hat{j} + \hat{k}$, $\vec{y} \equiv \hat{i} + \hat{j} - \hat{k}$, $\vec{z} \equiv \hat{i} - \hat{j} + \hat{k}$, $\vec{\omega} = \hat{i} - \hat{j} - \hat{k}$

$\vec{x}' = -\hat{i} - \hat{j} - \hat{k}$, $\vec{y}' = -\hat{i} - \hat{j} + \hat{k}$, $\vec{z}' = -\hat{i} + \hat{j} - \hat{k}$, $\vec{\omega}' = -\hat{i} + \hat{j} + \hat{k}$

If we take $\vec{x}, \vec{x}'$ and any one of the remaining six vectors, they will always be coplanar. $\therefore$ No. of coplanar vectors = 6

Similarly on taking $\vec{y}, \vec{y}'$ = 6; $\vec{z}, \vec{z}'$ = 6; $\vec{\omega}, \vec{\omega}'$ = 6. $\therefore$ No. of sets of coplanar vectors = 24

Ans. ${}^8C_3 - 24 = 32$
