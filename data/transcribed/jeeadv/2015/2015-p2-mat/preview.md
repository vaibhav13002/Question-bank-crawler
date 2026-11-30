# JEE Advanced 2015 Paper 2 · Maths

20 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2015/paper2/2015_2.pdf`


---

## Q41 · Complex Numbers and Quadratic Equations · OK · PDF page 21

For any integer $k$, let $\alpha_k = \cos\left(\frac{k\pi}{7}\right) + i\sin\left(\frac{k\pi}{7}\right)$, where $i = \sqrt{-1}$. The value of the expression


$$
\frac{\displaystyle\sum_{k=1}^{12}|\alpha_{k+1} - \alpha_k|}{\displaystyle\sum_{k=1}^{3}|\alpha_{4k-1} - \alpha_{4k-2}|}
$$


is


**Answer:** 4 (± 0)

**Solution:**

$\alpha_k = \cos\frac{2k\pi}{14} + i\sin\frac{2k\pi}{14} = e^{i\frac{2k\pi}{14}}$

Now 
$$
\frac{\displaystyle\sum_{k=1}^{12}\left|e^{\frac{i2(k+1)\pi}{14}} - e^{\frac{i2k\pi}{14}}\right|}{\displaystyle\sum_{k=1}^{3}\left|e^{\frac{i2(4k-1)\pi}{14}} - e^{\frac{i2(4k-2)\pi}{14}}\right|} = \frac{\displaystyle\sum_{k=1}^{12}\left|e^{\frac{i2\pi}{14}} - 1\right|}{\displaystyle\sum_{k=1}^{3}\left|e^{\frac{i2\pi}{14}} - 1\right|} = \frac{12}{3} = 4
$$



---

## Q42 · Sequences and Series · OK · PDF page 21

Suppose that all the terms of an arithmetic progression (A.P.) are natural numbers. If the ratio of the sum of the first seven terms to the sum of the first eleven terms is 6 : 11 and the seventh term lies in between 130 and 140, then the common difference of this A.P. is


**Answer:** 9 (± 0)

**Solution:**

$\frac{S_7}{S_{11}} = \frac{6}{11}$


$$
\frac{\frac{7}{2}[2a + 6d]}{\frac{11}{2}[2a + 10d]} = \frac{6}{11}
$$


Given $130 \lt a + 6d \lt 140$


$$
\frac{7(a + 3d)}{11(a + 5d)} = \frac{6}{11}
$$


$7a + 21d = 6a + 30d$, so $a = 9d$

$\Rightarrow 130 \lt 15d \lt 140$

Hence $d = 9$, $a = 81$.

<b>Alternative:</b> Let the A.P. be $a, a + d, a + 2d, \ldots$ where $a, d \in N$. Given $\frac{S_7}{S_{11}} = \frac{6}{11}$ and $130 \lt a + 6d \lt 140$ ...(2)


$$
\frac{\frac{7}{2}\{2a + 6d\}}{\frac{11}{2}\{2a + 10d\}} = \frac{6}{11} \Rightarrow \frac{14a + 42d}{22a + 110d} = \frac{6}{11}
$$


$\Rightarrow 154a + 462d = 132a + 660d \Rightarrow 22a = 198d \Rightarrow a = \frac{99d}{11} = 9d$

(2) $\Rightarrow$ $130 \lt 9d + 6d \lt 140 \Rightarrow 8.6 \lt d \lt 9.3$, therefore $d = 9$


---

## Q43 · Binomial Theorem · OK · PDF page 21

The coefficient of $x^9$ in the expansion of $(1 + x)(1 + x^2)(1 + x^3)\ldots(1 + x^{100})$ is


**Answer:** 8 (± 0)

**Solution:**

$9 = (0, 9), (1, 8), (2, 7), (3, 6), (4, 5)$: 5 cases

$9 = (1, 2, 6), (1, 3, 5), (2, 3, 4)$: 3 cases

Total = 8


---

## Q44 · Conic Sections · OK · PDF page 22

Suppose that the foci of the ellipse $\frac{x^2}{9} + \frac{y^2}{5} = 1$ are $(f_1, 0)$ and $(f_2, 0)$ where $f_1 \gt 0$ and $f_2 \lt 0$. Let $P_1$ and $P_2$ be two parabolas with a common vertex at $(0, 0)$ and with foci at $(f_1, 0)$ and $(2f_2, 0)$, respectively. Let $T_1$ be a tangent to $P_1$ which passes through $(2f_2, 0)$ and $T_2$ be a tangent to $P_2$ which passes through $(f_1, 0)$. If $m_1$ is the slope of $T_1$ and $m_2$ is the slope of $T_2$, then the value of $\left(\frac{1}{m_1^2} + m_2^2\right)$ is


**Answer:** 4 (± 0)

**Solution:**

$e^2 = 1 - \frac{b^2}{a^2} = 1 - \frac{5}{9} = \frac{4}{9}$

$e = \frac{2}{3}$, foci $(2, 0)$, $(-2, 0)$

$P_1 : y^2 = 8x$, so $y = m_1 x + \frac{2}{m_1}$

$0 = -4m_1 + \frac{2}{m_1} \Rightarrow 4m_1^2 = 2 \Rightarrow m_1 = \pm\frac{1}{\sqrt{2}}$

$P_2 : y^2 = -16x$, so $y = m_2 x - \frac{4}{m_2}$

$0 = 2m_2 - \frac{4}{m_2} \Rightarrow 2m_2^2 = 4$

$\frac{1}{m_1^2} + m_2^2 = 2 + 2 = 4$


---

## Q45 · Limits and Derivatives · OK · PDF page 22

Let $m$ and $n$ be two positive integers greater than 1. If


$$
\lim_{\alpha \to 0}\left(\frac{e^{\cos(\alpha^n)} - e}{\alpha^m}\right) = -\left(\frac{e}{2}\right)
$$


then the value of $\frac{m}{n}$ is


**Answer:** 2 (± 0)

**Solution:**

$\because m \ge 2$ and $n \ge 2$


$$
\lim_{\alpha \to 0}\frac{e\left(e^{\cos(\alpha^n) - 1} - 1\right)}{\cos(\alpha^n) - 1} \times \frac{\cos(\alpha^n) - 1}{(\alpha^n)^2} \times \frac{\alpha^{2n}}{\alpha^m}
$$



$$
= e \times \lim_{\alpha \to 0}\frac{e^{\cos(\alpha^n) - 1} - 1}{\cos(\alpha^n) - 1} \times \lim_{\alpha \to 0}\frac{\cos(\alpha^n) - 1}{\alpha^{2n}} \times \lim_{\alpha \to 0}\alpha^{2n - m}
$$



$$
= e \times 1 \times \frac{-1}{2} \times \lim_{\alpha \to 0}\alpha^{2n - m}
$$


Now $\lim_{\alpha \to 0}\alpha^{2n - m}$ must be equal to 1, i.e. $2n - m = 0$, so $\frac{m}{n} = 2$.


---

## Q46 · Integrals · OK · PDF page 22

If


$$
\alpha = \int_0^1 \left(e^{9x + 3\tan^{-1}x}\right)\left(\frac{12 + 9x^2}{1 + x^2}\right)dx
$$


where $\tan^{-1}x$ takes only principal values, then the value of $\left(\log_e|1 + \alpha| - \frac{3\pi}{4}\right)$ is


**Answer:** 9 (± 0)

**Solution:**

$\alpha = \int_0^1 e^{9x + 3\tan^{-1}x}\left(\frac{12 + 9x^2}{1 + x^2}\right)dx$

$\Rightarrow \alpha = \left(e^{9x + 3\tan^{-1}x}\right)_0^1$

$\Rightarrow \alpha = e^{9 + \frac{3\pi}{4}} - 1$

$\Rightarrow \ln(1 + \alpha) = 9 + \frac{3\pi}{4}$

<b>Alternative:</b> Let $9x + 3\tan^{-1}x = t$

$\Rightarrow \left(9 + \frac{3}{1 + x^2}\right)dx = dt \Rightarrow \left(\frac{12 + 9x^2}{1 + x^2}\right)dx = dt$

$\Rightarrow \alpha = \int_0^{9 + 3\pi/4} e^t\,dt = \left(e^t\right)_0^{9 + 3\pi/4} = e^{9 + 3\pi/4} - 1$

Now $\log_e|1 + \alpha| - 3\pi/4 = \log_e e^{(9 + 3\pi/4)} - 3\pi/4 = 9$


---

## Q47 · Integrals · OK · PDF page 23

Let $f: \mathbb{R} \to \mathbb{R}$ be a continuous odd function, which vanishes exactly at one point and $f(1) = \frac{1}{2}$. Suppose that $F(x) = \int_{-1}^{x} f(t)\,dt$ for all $x \in [-1, 2]$ and $G(x) = \int_{-1}^{x} t\,|f(f(t))|\,dt$ for all $x \in [-1, 2]$. If $\lim_{x \to 1}\frac{F(x)}{G(x)} = \frac{1}{14}$, then the value of $f\left(\frac{1}{2}\right)$ is


**Answer:** 7 (± 0)

**Solution:**

$F(x) = \int_{-1}^{x} f(t)\,dt = \int_{1}^{x} f(t)\,dt$

$G(x) = \int_{-1}^{x} t\,|f(f(t))|\,dt = \int_{1}^{x} t\,|f(f(t))|\,dt$

$\lim_{x \to 1}\frac{F(x)}{G(x)}$: by L'Hospital's rule, $\lim_{x \to 1}\frac{f(x)}{x\,|f(f(x))|} = \frac{1}{14}$

$\frac{\frac{1}{2}}{\left|f\left(\frac{1}{2}\right)\right|} = \frac{1}{14}$

$f\left(\frac{1}{2}\right) = 7$


---

## Q48 · Vector Algebra · BONUS · PDF page 23

Suppose that $\vec{p}$, $\vec{q}$ and $\vec{r}$ are three non-coplanar vectors in $\mathbb{R}^3$. Let the components of a vector $\vec{s}$ along $\vec{p}$, $\vec{q}$ and $\vec{r}$ be 4, 3 and 5, respectively. If the components of this vector $\vec{s}$ along $(-\vec{p} + \vec{q} + \vec{r})$, $(\vec{p} - \vec{q} + \vec{r})$ and $(-\vec{p} - \vec{q} + \vec{r})$ are $x$, $y$ and $z$, respectively, then the value of $2x + y + z$ is


**Answer:** 9 (± 0)

> ⚠️ The official answer sheet gives 9 but adds: 'However, considering the level of the question, +4 marks will be awarded to ALL the candidates.' Resonance also marks it Bonus and says the question seems wrong.

**Solution:**

$\vec{S} = 4\vec{p} + 3\vec{q} + 5\vec{r}$

$\vec{S} = x(-\vec{p} + \vec{q} + \vec{r}) + y(\vec{p} - \vec{q} + \vec{r}) + z(-\vec{p} - \vec{q} + \vec{r})$

$-x + y - z = 4$ .....(1)

$x - y - z = 3$ .....(2)

$x + y + z = 5$ .....(3)

Add (1) and (2):

$-2z = 7 \Rightarrow z = -\frac{7}{2}$

$2x = 8 \Rightarrow x = 4$

$y + z = 1$

$2x + y + z = 2(4) + 1 = 9$


---

## Q49 · Complex Numbers and Quadratic Equations · OK · PDF page 24

Let $S$ be the set of all non-zero real numbers $\alpha$ such that the quadratic equation $\alpha x^2 - x + \alpha = 0$ has two distinct real roots $x_1$ and $x_2$ satisfying the inequality $|x_1 - x_2| \lt 1$. Which of the following intervals is(are) a subset(s) of $S$?

- **(A)** $\left(-\frac{1}{2}, -\frac{1}{\sqrt{5}}\right)$ ✅
- **(B)** $\left(-\frac{1}{\sqrt{5}}, 0\right)$
- **(C)** $\left(0, \frac{1}{\sqrt{5}}\right)$
- **(D)** $\left(\frac{1}{\sqrt{5}}, \frac{1}{2}\right)$ ✅

**Answer:** A, D

**Solution:**

$(x_1 + x_2)^2 - 4x_1x_2 \lt 1$

$\frac{1}{\alpha^2} - 4 \lt 1$

$\Rightarrow 5 - \frac{1}{\alpha^2} \gt 0$

$\frac{5\alpha^2 - 1}{\alpha^2} \gt 0$

$\alpha \in \left(-\infty, -\frac{1}{\sqrt{5}}\right) \cup \left(\frac{1}{\sqrt{5}}, \infty\right)$ ...(1)

$D \gt 0 \Rightarrow 1 - 4\alpha^2 \gt 0$

$\alpha \in \left(-\frac{1}{2}, \frac{1}{2}\right)$ ...(2)

(1) and (2):

$\alpha \in \left(-\frac{1}{2}, -\frac{1}{\sqrt{5}}\right) \cup \left(\frac{1}{\sqrt{5}}, \frac{1}{2}\right)$


---

## Q50 · Inverse Trigonometric Functions · OK · PDF page 24

If $\alpha = 3\sin^{-1}\left(\frac{6}{11}\right)$ and $\beta = 3\cos^{-1}\left(\frac{4}{9}\right)$, where the inverse trigonometric functions take only the principal values, then the correct option(s) is(are)

- **(A)** $\cos\beta \gt 0$
- **(B)** $\sin\beta \lt 0$ ✅
- **(C)** $\cos(\alpha + \beta) \gt 0$ ✅
- **(D)** $\cos\alpha \lt 0$ ✅

**Answer:** B, C, D

**Solution:**

$\alpha = 3\sin^{-1}\frac{6}{11} \gt 3\sin^{-1}\frac{6}{12}$ and $\beta = 3\cos^{-1}\frac{4}{9} \gt 3\cos^{-1}\frac{4}{8}$

$\Rightarrow \alpha \gt \frac{\pi}{2}$ and $\beta \gt \pi$

$\Rightarrow \alpha + \beta \gt \frac{3\pi}{2}$


---

## Q51 · Conic Sections · OK · PDF page 25

Let $E_1$ and $E_2$ be two ellipses whose centers are at the origin. The major axes of $E_1$ and $E_2$ lie along the $x$-axis and the $y$-axis, respectively. Let $S$ be the circle $x^2 + (y - 1)^2 = 2$. The straight line $x + y = 3$ touches the curves $S$, $E_1$ and $E_2$ at $P$, $Q$ and $R$, respectively. Suppose that $PQ = PR = \frac{2\sqrt{2}}{3}$. If $e_1$ and $e_2$ are the eccentricities of $E_1$ and $E_2$, respectively, then the correct expression(s) is(are)

- **(A)** $e_1^2 + e_2^2 = \frac{43}{40}$ ✅
- **(B)** $e_1e_2 = \frac{\sqrt{7}}{2\sqrt{10}}$ ✅
- **(C)** $\left|e_1^2 - e_2^2\right| = \frac{5}{8}$
- **(D)** $e_1e_2 = \frac{\sqrt{3}}{4}$

**Answer:** A, B

**Solution:**

$E_1 : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$

$E_2 : \frac{x^2}{A^2} + \frac{y^2}{B^2} = 1$

Now as $x + y = 3$ is a tangent, $a^2 + b^2 = A^2 + B^2 = 9$

Now point $P$ is: $x^2 + (2 - x)^2 = 2 \Rightarrow 2x^2 - 4x + 2 = 0 \Rightarrow x = 1$, so $P$ is $(1, 2)$

Points $Q$ and $R$ are $\left(\frac{5}{3}, \frac{4}{3}\right)$ and $\left(\frac{1}{3}, \frac{8}{3}\right)$

Now $\left(\frac{5}{3}, \frac{4}{3}\right)$ lies on $E_1$, so $\frac{25}{9a^2} + \frac{16}{9(9 - a^2)} = 1$

$\Rightarrow 225 - 25a^2 + 16a^2 = 9a^2(9 - a^2) \Rightarrow 225 - 9a^2 = 9a^2(9 - a^2)$

$\Rightarrow 25 - a^2 = a^2(9 - a^2) \Rightarrow a^4 - 10a^2 + 25 = 0 \Rightarrow a^2 = 5$, so $b^2 = 4$

$e_1^2 = \frac{1}{5}$

Now $\left(\frac{1}{3}, \frac{8}{3}\right)$ lies on $E_2$: $\frac{1}{A^2} + \frac{64}{9 - A^2} = 9$

$9 - A^2 + 64A^2 = 9A^2(9 - A^2) \Rightarrow 1 + 7A^2 = 9A^2 - A^4 \Rightarrow A^4 - 2A^2 + 1 = 0 \Rightarrow A^2 = 1$, so $B^2 = 8$

$e_2^2 = \frac{7}{8}$


---

## Q52 · Conic Sections · OK · PDF page 25

Consider the hyperbola $H : x^2 - y^2 = 1$ and a circle $S$ with center $N(x_2, 0)$. Suppose that $H$ and $S$ touch each other at a point $P(x_1, y_1)$ with $x_1 \gt 1$ and $y_1 \gt 0$. The common tangent to $H$ and $S$ at $P$ intersects the $x$-axis at point $M$. If $(l, m)$ is the centroid of the triangle $\Delta PMN$, then the correct expression(s) is(are)

- **(A)** $\frac{dl}{dx_1} = 1 - \frac{1}{3x_1^2}$ for $x_1 \gt 1$ ✅
- **(B)** $\frac{dm}{dx_1} = \frac{x_1}{3\left(\sqrt{x_1^2 - 1}\right)}$ for $x_1 \gt 1$ ✅
- **(C)** $\frac{dl}{dx_1} = 1 + \frac{1}{3x_1^2}$ for $x_1 \gt 1$
- **(D)** $\frac{dm}{dy_1} = \frac{1}{3}$ for $y_1 \gt 0$ ✅

**Answer:** A, B, D

**Solution:**

<img src="images/jeeadv-2015-p2-mat-q52/1.png" alt="hyperbola H with a circle of centre N(x2, 0) touching it at P(x1, y1); the common tangent meets the x-axis at M(1/x1, 0)">

Equation of tangent to $H$ at $P$ is $xx_1 - yy_1 = 1$

$l = \frac{x_1 + x_2 + \frac{1}{x_1}}{3}$, $m = \frac{y_1}{3} = \frac{\sqrt{x_1^2 - 1}}{3}$

Now $\frac{dy}{dx}\Big|_{H \text{ at } P} = \frac{dy}{dx}\Big|_{S \text{ at } P} \Rightarrow \frac{x_1}{y_1} = \frac{x_2 - x_1}{y_1} \Rightarrow x_2 = 2x_1$

So $l = x_1 + \frac{1}{3x_1}$

$\frac{dl}{dx_1} = 1 - \frac{1}{3x_1^2}$, $\frac{dm}{dy_1} = \frac{1}{3}$, $\frac{dm}{dx_1} = \frac{1}{3}\cdot\frac{x_1}{\sqrt{x_1^2 - 1}}$


---

## Q53 · Integrals · OK · PDF page 26

The option(s) with the values of $a$ and $L$ that satisfy the following equation is(are)


$$
\frac{\displaystyle\int_0^{4\pi} e^t(\sin^6 at + \cos^4 at)\,dt}{\displaystyle\int_0^{\pi} e^t(\sin^6 at + \cos^4 at)\,dt} = L\ ?
$$


- **(A)** $a = 2,\ L = \frac{e^{4\pi} - 1}{e^{\pi} - 1}$ ✅
- **(B)** $a = 2,\ L = \frac{e^{4\pi} + 1}{e^{\pi} + 1}$
- **(C)** $a = 4,\ L = \frac{e^{4\pi} - 1}{e^{\pi} - 1}$ ✅
- **(D)** $a = 4,\ L = \frac{e^{4\pi} + 1}{e^{\pi} + 1}$

**Answer:** A, C

**Solution:**


$$
I_1 = \int_0^{\pi} e^t(\sin^6 at + \cos^4 at)\,dt + \int_{\pi}^{2\pi} e^t(\sin^6 at + \cos^4 at)\,dt + \int_{2\pi}^{3\pi} e^t(\sin^6 at + \cos^4 at)\,dt + \int_{3\pi}^{4\pi} e^t(\sin^6 at + \cos^4 at)\,dt
$$



$$
= \left(1 + e^{\pi} + e^{2\pi} + e^{3\pi}\right)\int_0^{\pi} e^t(\sin^6 at + \cos^4 at)\,dt
$$



$$
\Rightarrow \frac{I_1}{I_2} = 1 + e^{\pi} + e^{2\pi} + e^{3\pi} = \frac{e^{4\pi} - 1}{e^{\pi} - 1}
$$



---

## Q54 · Application of Derivatives · OK · PDF page 26

Let $f, g : [-1, 2] \to \mathbb{R}$ be continuous functions which are twice differentiable on the interval $(-1, 2)$. Let the values of $f$ and $g$ at the points $-1$, $0$ and $2$ be as given in the following table:

<img src="images/jeeadv-2015-p2-mat-q54/1.png" alt="table of values: f(-1) = 3, f(0) = 6, f(2) = 0; g(-1) = 0, g(0) = 1, g(2) = -1">

In each of the intervals $(-1, 0)$ and $(0, 2)$ the function $(f - 3g)''$ never vanishes. Then the correct statement(s) is(are)

- **(A)** $f'(x) - 3g'(x) = 0$ has exactly three solutions in $(-1, 0) \cup (0, 2)$
- **(B)** $f'(x) - 3g'(x) = 0$ has exactly one solution in $(-1, 0)$ ✅
- **(C)** $f'(x) - 3g'(x) = 0$ has exactly one solution in $(0, 2)$ ✅
- **(D)** $f'(x) - 3g'(x) = 0$ has exactly two solutions in $(-1, 0)$ and exactly two solutions in $(0, 2)$

**Answer:** B, C

**Solution:**

Let $h(x) = f(x) - 3g(x)$

$h(-1) = 3$, $h(0) = 3$ $\Rightarrow h'(x) = 0$ has at least one root in $(-1, 0)$ and at least one root in $(0, 2)$

$h(2) = 3$

But since $h''(x) = 0$ has no root in $(-1, 0)$ and $(0, 2)$, therefore $h'(x) = 0$ has exactly 1 root in $(-1, 0)$ and exactly 1 root in $(0, 2)$.


---

## Q55 · Integrals · OK · PDF page 27

Let $f(x) = 7\tan^8 x + 7\tan^6 x - 3\tan^4 x - 3\tan^2 x$ for all $x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$. Then the correct expression(s) is(are)

- **(A)** $\displaystyle\int_0^{\pi/4} x f(x)\,dx = \frac{1}{12}$ ✅
- **(B)** $\displaystyle\int_0^{\pi/4} f(x)\,dx = 0$ ✅
- **(C)** $\displaystyle\int_0^{\pi/4} x f(x)\,dx = \frac{1}{6}$
- **(D)** $\displaystyle\int_0^{\pi/4} f(x)\,dx = 1$

**Answer:** A, B

**Solution:**

$f(x) = (7\tan^6 x - 3\tan^2 x)\sec^2 x$

$\therefore \int_0^{\pi/4} f(x)\,dx = \int_0^1 (7t^6 - 3t^2)\,dt = \left(t^7 - t^3\right)_0^1 = 0$

Now $\int_0^{\pi/4} x f(x)\,dx = \int_0^1 \underbrace{(7t^6 - 3t^2)}_{\text{II}}\underbrace{\tan^{-1}t}_{\text{I}}\,dt$

$= \left(\tan^{-1}t\cdot(t^7 - t^3)\right)_0^1 - \int_0^1 (t^7 - t^3)\cdot\frac{1}{1 + t^2}\,dt$

$= \int_0^1 \frac{t^3(1 - t^4)}{1 + t^2}\,dt = \int_0^1 t^3(1 - t^2)\,dt$

$= \frac{1}{4} - \frac{1}{6} = \frac{1}{12}$


---

## Q56 · Integrals · OK · PDF page 27

Let $f'(x) = \frac{192x^3}{2 + \sin^4 \pi x}$ for all $x \in \mathbb{R}$ with $f\left(\frac{1}{2}\right) = 0$. If $m \le \int_{1/2}^{1} f(x)\,dx \le M$, then the possible values of $m$ and $M$ are

- **(A)** $m = 13,\ M = 24$
- **(B)** $m = \frac{1}{4},\ M = \frac{1}{2}$
- **(C)** $m = -11,\ M = 0$
- **(D)** $m = 1,\ M = 12$ ✅

**Answer:** D

**Solution:**

$f'(x) = \frac{192x^3}{2 + \sin^4(\pi x)}\ \forall x \in \mathbb{R}$; $f\left(\frac{1}{2}\right) = 0$

Now $64x^3 \le f'(x) \le 96x^3\ \forall x \in \left[\frac{1}{2}, 1\right]$

So $16x^4 - 1 \le f(x) \le 24x^4 - \frac{3}{2}\ \forall x \in \left[\frac{1}{2}, 1\right]$

$\frac{16}{5}\cdot\frac{31}{32} - \frac{1}{2} \le \int_{1/2}^{1} f(x)\,dx \le \frac{24}{5}\cdot\frac{31}{32} - \frac{3}{4}$

$\Rightarrow \frac{26}{10} \le \int_{1/2}^{1} f(x)\,dx \le \frac{78}{20}$, hence (D)

(A) is incorrect as $\int_{1/2}^{1} f(x)\,dx \le \frac{78}{20}$

(B) is incorrect as $\int_{1/2}^{1} f(x)\,dx \gt \frac{26}{10}$

(C) is incorrect as $\int_{1/2}^{1} f(x)\,dx \gt 0$


---

## Q57 · Probability · OK · PDF page 28

Let $n_1$ and $n_2$ be the number of red and black balls, respectively, in box I. Let $n_3$ and $n_4$ be the number of red and black balls, respectively, in box II.

One of the two boxes, box I and box II, was selected at random and a ball was drawn randomly out of this box. The ball was found to be red. If the probability that this red ball was drawn from box II is $\frac{1}{3}$, then the correct option(s) with the possible values of $n_1, n_2, n_3$ and $n_4$ is(are)

- **(A)** $n_1 = 3,\ n_2 = 3,\ n_3 = 5,\ n_4 = 15$ ✅
- **(B)** $n_1 = 3,\ n_2 = 6,\ n_3 = 10,\ n_4 = 50$ ✅
- **(C)** $n_1 = 8,\ n_2 = 6,\ n_3 = 5,\ n_4 = 20$
- **(D)** $n_1 = 6,\ n_2 = 12,\ n_3 = 5,\ n_4 = 20$

**Answer:** A, B

**Solution:**

Box I: Red $\to n_1$, Black $\to n_2$; Box II: Red $\to n_3$, Black $\to n_4$

$P(R) = \frac{1}{2}\cdot\frac{n_1}{n_1 + n_2} + \frac{1}{2}\cdot\frac{n_3}{n_3 + n_4}$


$$
P(II/R) = \frac{\frac{1}{2}\cdot\frac{n_3}{n_3 + n_4}}{\frac{1}{2}\cdot\frac{n_1}{n_1 + n_2} + \frac{1}{2}\cdot\frac{n_3}{n_3 + n_4}} = \frac{\frac{n_3}{n_3 + n_4}}{\frac{n_1}{n_1 + n_2} + \frac{n_3}{n_3 + n_4}}
$$


By option (A): $n_1 = 3, n_2 = 3, n_3 = 5, n_4 = 15$


$$
P(II/R) = \frac{\frac{5}{20}}{\frac{3}{6} + \frac{5}{20}} = \frac{\frac{1}{4}}{\frac{1}{2} + \frac{1}{4}} = \frac{1}{4}\times\frac{4}{2 + 1} = \frac{1}{3}
$$



---

## Q58 · Probability · OK · PDF page 28

Let $n_1$ and $n_2$ be the number of red and black balls, respectively, in box I. Let $n_3$ and $n_4$ be the number of red and black balls, respectively, in box II.

A ball is drawn at random from box I and transferred to box II. If the probability of drawing a red ball from box I, after this transfer, is $\frac{1}{3}$, then the correct option(s) with the possible values of $n_1$ and $n_2$ is(are)

- **(A)** $n_1 = 4$ and $n_2 = 6$
- **(B)** $n_1 = 2$ and $n_2 = 3$
- **(C)** $n_1 = 10$ and $n_2 = 20$ ✅
- **(D)** $n_1 = 3$ and $n_2 = 6$ ✅

**Answer:** C, D

**Solution:**

$\frac{n_1}{n_1 + n_2}\cdot\frac{n_1 - 1}{n_1 + n_2 - 1} + \frac{n_2}{n_1 + n_2}\cdot\frac{n_1}{n_1 + n_2 - 1} = \frac{1}{3}$

$3(n_1^2 - n_1 + n_1n_2) = (n_1 + n_2)(n_1 + n_2 - 1)$

$3n_1(n_1 + n_2 - 1) = n_1 + n_2(n_1 + n_2 - 1)$

$2n_1 = n_2$


---

## Q59 · Application of Derivatives · OK · PDF page 29

Let $F : \mathbb{R} \to \mathbb{R}$ be a thrice differentiable function. Suppose that $F(1) = 0$, $F(3) = -4$ and $F'(x) \lt 0$ for all $x \in (1/2, 3)$. Let $f(x) = xF(x)$ for all $x \in \mathbb{R}$.

The correct statement(s) is(are)

- **(A)** $f'(1) \lt 0$ ✅
- **(B)** $f(2) \lt 0$ ✅
- **(C)** $f'(x) \ne 0$ for any $x \in (1, 3)$ ✅
- **(D)** $f'(x) = 0$ for some $x \in (1, 3)$

**Answer:** A, B, C

**Solution:**

$f'(x) = xF'(x) + F(x)$

$f'(1) = F'(1) + F(1) = F'(1) \lt 0 \Rightarrow$ (A)

$f(2) = 2F(2) \lt 0 \Rightarrow$ (B)

For $x \in (1, 3)$, $f'(x) = xF'(x) + F(x) \lt 0 \Rightarrow$ (C)


---

## Q60 · Integrals · OK · PDF page 29

Let $F : \mathbb{R} \to \mathbb{R}$ be a thrice differentiable function. Suppose that $F(1) = 0$, $F(3) = -4$ and $F'(x) \lt 0$ for all $x \in (1/2, 3)$. Let $f(x) = xF(x)$ for all $x \in \mathbb{R}$.

If $\displaystyle\int_1^3 x^2 F'(x)\,dx = -12$ and $\displaystyle\int_1^3 x^3 F''(x)\,dx = 40$, then the correct expression(s) is(are)

- **(A)** $9f'(3) + f'(1) - 32 = 0$
- **(B)** $\displaystyle\int_1^3 f(x)\,dx = 12$
- **(C)** $9f'(3) - f'(1) + 32 = 0$ ✅
- **(D)** $\displaystyle\int_1^3 f(x)\,dx = -12$ ✅

**Answer:** C, D

**Solution:**

$\int_1^3 x^3 F''(x)\,dx = 40 \Rightarrow \left[x^3F'(x)\right]_1^3 - \int_1^3 3x^2F'(x)\,dx = 40$

$\Rightarrow \left[x^2f'(x) - xf(x)\right]_1^3 - 3(-12) = 40$

$\Rightarrow 9f'(3) - 3f(3) - f'(1) + f(1) = 4$

$\Rightarrow 9f'(3) + 36 - f'(1) + 0 = 4 \Rightarrow 9f'(3) - f'(1) + 32 = 0 \Rightarrow$ (C)

$\int_1^3 x^2F'(x)\,dx = -12 \Rightarrow \left[x^2F(x)\right]_1^3 - \int_1^3 2xF(x)\,dx = -12$

$\Rightarrow -36 - 2\int_1^3 f(x)\,dx = -12 \Rightarrow \int_1^3 f(x)\,dx = -12 \Rightarrow$ (D)
