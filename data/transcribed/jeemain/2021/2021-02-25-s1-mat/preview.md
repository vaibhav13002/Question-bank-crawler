# 25 Feb 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-02-25-s1/resonance_Mathematics.pdf`


---

## Q1 · Three Dimensional Geometry · OK · PDF page 2

Let $\alpha$ be the angle between the lines whose direction cosines satisfy the equations $l + m - n = 0$ and $l^2 + m^2 - n^2 = 0$. Then the value of $\sin^4\alpha + \cos^4\alpha$ is :

- **(A)** $\frac{3}{8}$
- **(B)** $\frac{3}{4}$
- **(C)** $\frac{5}{8}$ ✅
- **(D)** $\frac{1}{2}$

**Answer:** C

**Solution:**

$\ell + m = n$ ....... (i)

$\ell^2 + m^2 = n^2$ ....... (ii), put $n = (\ell + m)$ in (ii)

$\ell^2 + m^2 = (\ell + m)^2$

$\Rightarrow \ell m = 0$

Case $\ell = 0$: $m = n$. Since $\ell^2 + m^2 + n^2 = 1$, $0 + m^2 + n^2 = 1$, so $m = \pm\frac{1}{\sqrt{2}}$. Direction cosines are $0, \frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}$ and $0, \frac{-1}{\sqrt{2}}, \frac{-1}{\sqrt{2}}$.

Case $m = 0$: $n = \ell$. Since $\ell^2 + m^2 + n^2 = 1$, $\ell^2 + 0 + \ell^2 = 1$, so $\ell = \pm\frac{1}{\sqrt{2}}$. Direction cosines are $\frac{1}{\sqrt{2}}, 0, \frac{1}{\sqrt{2}}$ and $\frac{-1}{\sqrt{2}}, 0, \frac{-1}{\sqrt{2}}$.

Now if we take direction cosines of the lines as $0, \frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}$ and $\frac{1}{\sqrt{2}}, 0, \frac{1}{\sqrt{2}}$

$\therefore \cos\alpha = \left|0 + 0 + \frac{1}{2}\right| = \frac{1}{2}$

$\therefore \sin^4\alpha + \cos^4\alpha = \left(\frac{\sqrt{3}}{2}\right)^4 + \left(\frac{1}{2}\right)^4 = \frac{9}{16} + \frac{1}{16} = \frac{10}{16} = \frac{5}{8}$


---

## Q2 · Application of Derivatives · OK · PDF page 2

If Rolle's theorem holds for the function $f(x) = x^3 - ax^2 + bx - 4$, $x \in [1, 2]$ with $f'\left(\frac{4}{3}\right) = 0$, then ordered pair $(a, b)$ is equal to :

- **(A)** $(5, 8)$ ✅
- **(B)** $(-5, 8)$
- **(C)** $(5, -8)$
- **(D)** $(-5, -8)$

**Answer:** A

**Solution:**

$f(1) = f(2)$

$\Rightarrow 1 - a + b - 4 = 8 - 4a + 2b - 4$

$3a - b = 7$

$f'(x) = 3x^2 - 2ax + b$ $\Rightarrow$ $f'\left(\frac{4}{3}\right) = 0 \Rightarrow 3 \times \frac{16}{9} - \frac{8}{3}a + b = 0$

$\Rightarrow -8a + 3b = -16$ ............. (2)

$a = 5,\ b = 8$


---

## Q3 · Probability · OK · PDF page 3

The coefficients $a$, $b$ and $c$ of the quadratic equation, $ax^2 + bx + c = 0$ are obtained by throwing a dice three times. The probability that this equation has equal roots is :

- **(A)** $\frac{1}{36}$
- **(B)** $\frac{1}{72}$
- **(C)** $\frac{1}{54}$
- **(D)** $\frac{5}{216}$ ✅

**Answer:** D

**Solution:**

$\because ax^2 + bx + c = 0$

For equal roots $\Delta = 0$

$\Rightarrow b^2 - 4ac = 0$

$\Rightarrow b^2 = 4ac$

$\therefore$ possible value of $ac$ is 1, 4 or 9

Case I: if $ac = 1 \Rightarrow b = 2$. $\therefore (a, b, c) \equiv (1, 2, 1)$: 1 way

Case II: if $ac = 4 \Rightarrow b = 4$. $(a, c)$ can be $(4, 1)$, $(1, 4)$ or $(2, 2)$. $\therefore$ 3 ways

Case III: if $ac = 9 \Rightarrow b = 6$. $(a, c) = (3, 3)$. $\therefore$ one possible way

$\therefore$ total possible ways $= 1 + 3 + 1 = 5$

$\therefore$ Required probability $= \frac{5}{6 \times 6 \times 6} = \frac{5}{216}$


---

## Q4 · Conic Sections · OK · PDF page 4

A tangent is drawn to the parabola $y^2 = 6x$ which is perpendicular to the line $2x + y = 1$. Which of the following points does NOT lie on it ?

- **(A)** $(-6, 0)$
- **(B)** $(0, 3)$
- **(C)** $(4, 5)$
- **(D)** $(5, 4)$ ✅

**Answer:** D

**Solution:**

Equation of tangent : $y = mx + \frac{3}{2m}$

$m_T = \frac{1}{2}$ ($\because$ perpendicular to line $2x + y = 1$)

$\therefore$ tangent is $y = \frac{x}{2} + 3 \Rightarrow x - 2y + 6 = 0$

clearly $(5, 4)$ does not satisfy the above equation


---

## Q5 · Trigonometric Functions · OK · PDF page 4

All possible values of $\theta \in [0, 2\pi]$ for which $\sin 2\theta + \tan 2\theta \gt 0$ lie in :

- **(A)** $\left(0, \frac{\pi}{2}\right) \cup \left(\frac{\pi}{2}, \frac{3\pi}{4}\right) \cup \left(\pi, \frac{7\pi}{6}\right)$
- **(B)** $\left(0, \frac{\pi}{4}\right) \cup \left(\frac{\pi}{2}, \frac{3\pi}{4}\right) \cup \left(\frac{3\pi}{2}, \frac{11\pi}{6}\right)$
- **(C)** $\left(0, \frac{\pi}{2}\right) \cup \left(\pi, \frac{3\pi}{2}\right)$
- **(D)** $\left(0, \frac{\pi}{4}\right) \cup \left(\frac{\pi}{2}, \frac{3\pi}{4}\right) \cup \left(\pi, \frac{5\pi}{4}\right) \cup \left(\frac{3\pi}{2}, \frac{7\pi}{4}\right)$ ✅

**Answer:** D

**Solution:**

$\sin 2\theta + \tan 2\theta \gt 0$

$\frac{2\tan\theta}{1 + \tan^2\theta} + \frac{2\tan\theta}{1 - \tan^2\theta} \gt 0$

$\tan\theta = t$

$\frac{2t}{1 + t^2} + \frac{2t}{1 - t^2} \gt 0$

$\frac{2t - 2t^3 + 2t + 2t^3}{(1 - t^2)(1 + t^2)} \gt 0$

$\frac{4t}{(1 - t^2)(1 + t^2)} \gt 0$

$\frac{t}{(t^2 - 1)(t^2 + 1)} \lt 0$

$\Rightarrow \frac{t}{(t - 1)(t + 1)} \lt 0$

<img src="images/jeemain-2021-02-25-s1-mat-q5/1.png" alt="Sign chart of t over (t - 1)(t + 1) on the number line with points -1, 0 and 1 marked; the expression is positive to the right of 1 and between -1 and 0, negative between 0 and 1 and to the left of -1">

$t \in (-\infty, -1) \cup (0, 1)$

$\Rightarrow \tan\theta \in (-\infty, -1) \cup (0, 1)$

<img src="images/jeemain-2021-02-25-s1-mat-q5/2.png" alt="Graph of tan theta on [0, 2 pi] with the horizontal lines at 1 and -1 drawn dashed and the parts of the curve with tan theta in (-infinity, -1) or (0, 1) hatched">

$\theta \in \left(0, \frac{\pi}{4}\right) \cup \left(\frac{\pi}{2}, \frac{3\pi}{4}\right) \cup \left(\pi, \frac{5\pi}{4}\right) \cup \left(\frac{3\pi}{2}, \frac{7\pi}{4}\right)$


---

## Q6 · Sets · OK · PDF page 5

The statement $A \to (B \to A)$ is equivalent to :

- **(A)** $A \to (A \wedge B)$
- **(B)** $A \to (A \vee B)$ ✅
- **(C)** $A \to (A \to B)$
- **(D)** $A \to (A \leftrightarrow B)$

**Answer:** B

**Solution:**

$A \to (B \to A) \equiv {\sim}A \vee (B \to A)$

$\equiv {\sim}A \vee ({\sim}B \vee A) \equiv {\sim}A \vee (A \vee {\sim}B) \equiv ({\sim}A \vee A) \vee {\sim}B \equiv t \vee {\sim}B \equiv t$

option (2)

$A \to (A \vee B) \equiv {\sim}A \vee (A \vee B) \equiv ({\sim}A \vee A) \vee B \equiv t \vee B \equiv t$


---

## Q7 · Relations and Functions · OK · PDF page 5

Let $f, g : N \to N$ such that $f(n + 1) = f(n) + f(1)\ \forall n \in N$ and $g$ be any arbitrary function. Which of the following statements is NOT true ?

- **(A)** If $f$ is onto, then $f(n) = n\ \forall n \in N$
- **(B)** If $g$ is onto, then $f \circ g$ is one-one ✅
- **(C)** $f$ is one-one
- **(D)** If $f \circ g$ is one-one, then $g$ is one-one

**Answer:** B

**Solution:**

$f(2) = 2f(1)$

$f(3) = 3f(1)$

$f(x) = xf(1)$

$f(g(x)) = g(x) \cdot f(1)$  $\because f \circ g(x)$ is one-one

$\therefore g(x)$ will also be one-one


---

## Q8 · Integrals · OK · PDF page 5

The value of $\int_{-1}^{1} x^2 e^{[x^3]}\,dx$, where $[t]$ denotes the greatest integer $\le t$, is :

- **(A)** $\frac{e - 1}{3e}$
- **(B)** $\frac{e + 1}{3e}$ ✅
- **(C)** $\frac{1}{3e}$
- **(D)** $\frac{e + 1}{3}$

**Answer:** B

**Solution:**

$I = \int_{-1}^{1} x^2 e^{[x^3]}\,dx$

Let $x^3 = t$

$I = \frac{1}{3}\int_{-1}^{1} e^{[t]}\,dt$

$= \frac{1}{3}\left(\int_{-1}^{0} e^{-1}\,dx + \int_0^1 e^0\,dx\right)$

$= \frac{1}{3e} + \frac{1}{3} = \frac{1 + e}{3e}$


---

## Q9 · Complex Numbers and Quadratic Equations · OK · PDF page 6

The integer $k$, for which the inequality $x^2 - 2(3k - 1)x + 8k^2 - 7 \gt 0$ is valid for every $x$ in $R$, is :

- **(A)** 4
- **(B)** 2
- **(C)** 0
- **(D)** 3 ✅

**Answer:** D

**Solution:**

Discriminant $D \lt 0$ $[\because a \gt 0]$

$4(3k - 1)^2 - 4(8k^2 - 7) \lt 0$

$\Rightarrow 9k^2 + 1 - 6k - 8k^2 + 7 \lt 0$

$\Rightarrow k^2 - 6k + 8 \lt 0$

$\Rightarrow (k - 2)(k - 4) \lt 0$

$\Rightarrow k \in (2, 4)$  $\therefore$ integral value of $k$ is 3


---

## Q10 · Integrals · OK · PDF page 6

The value of the integral


$$
\int \frac{\sin\theta \cdot \sin 2\theta\,(\sin^6\theta + \sin^4\theta + \sin^2\theta)\sqrt{2\sin^4\theta + 3\sin^2\theta + 6}}{1 - \cos 2\theta}\,d\theta
$$


is : (where $c$ is a constant of integration)

- **(A)** $\frac{1}{18}\left[11 - 18\sin^2\theta + 9\sin^4\theta - 2\sin^6\theta\right]^{\frac{3}{2}} + c$
- **(B)** $\frac{1}{18}\left[11 - 18\cos^2\theta + 9\cos^4\theta - 2\cos^6\theta\right]^{\frac{3}{2}} + c$ ✅
- **(C)** $\frac{1}{18}\left[9 - 2\sin^6\theta + 3\sin^4\theta - 6\sin^2\theta\right]^{\frac{3}{2}} + c$
- **(D)** $\frac{1}{18}\left[9 - 2\cos^6\theta - 3\cos^4\theta - 6\cos^2\theta\right]^{\frac{3}{2}} + c$

**Answer:** B

**Solution:**

$\int \frac{\sin\theta\,(2\sin\theta\cos\theta)(\sin^6\theta + \sin^4\theta + \sin^2\theta)\sqrt{2\sin^4\theta + 3\sin^2\theta + 6}}{2\sin^2\theta}\,d\theta$

Let $\sin\theta = t$, $\cos\theta \cdot d\theta = dt$

$\Rightarrow \int (t^6 + t^4 + t^2)\sqrt{2t^4 + 3t^2 + 6}\,dt$

$\Rightarrow \int (t^5 + t^3 + t)\sqrt{2t^6 + 3t^4 + 6t^2}\,dt$

Let $2t^6 + 3t^4 + 6t^2 = z$

$\Rightarrow 12(t^5 + t^3 + t)\,dt = dz$

$\Rightarrow \int \frac{z^{1/2}}{12}\,dz$

$\Rightarrow \frac{z^{3/2}}{18} + c$

$\Rightarrow \frac{(2t^6 + 3t^4 + 6t^2)^{3/2}}{18} + c \Rightarrow \frac{(2\sin^6\theta + 3\sin^4\theta + 6\sin^2\theta)^{3/2}}{18} + c$

$\frac{\left(2(1 - \cos^2\theta)^3 + 3(1 - \cos^2\theta)^2 + 6(1 - \cos^2\theta)\right)^{3/2}}{18} + c$

$\frac{\left(2(1 - \cos^6\theta - 3\cos^2\theta + 3\cos^4\theta) + 3(1 + \cos^4\theta - 2\cos^2\theta) + 6(1 - \cos^2\theta)\right)^{3/2}}{18} + c$

$\frac{\left(-2\cos^6\theta + 9\cos^4\theta - 18\cos^2\theta + 11\right)^{3/2}}{18} + c$


---

## Q11 · Application of Derivatives · OK · PDF page 7

A man is observing, from the top of a tower, a boat speeding towards the tower from a certain point A, with uniform speed. At that point, angle of depression of the boat with the man's eye is $30^\circ$ (Ignore man's height). After sailing for 20 seconds, towards the base of the tower (which is at the level of water), the boat has reached a point B, where the angle of depression is $45^\circ$. Then the time taken (in seconds) by the boat from B to reach the base of the tower is :

- **(A)** $10\sqrt{3}$
- **(B)** $10(\sqrt{3} + 1)$ ✅
- **(C)** 10
- **(D)** $10(\sqrt{3} - 1)$

**Answer:** B

**Solution:**

<img src="images/jeemain-2021-02-25-s1-mat-q11/1.png" alt="The man at the top P of a tower of height h above its base C. The boat is at A at time 0 and at B at 20 s, with A, B, C in a line on the water. The angles of depression from P are 30 degrees at A and 45 degrees at B. AB is marked y and BC is marked h.">

Let speed of boat is $v$ m/s

Let height of tower $= h$ m

$\therefore BC = h$

$\therefore y = h\cot 30^\circ - h\cot 45^\circ$

$y = h(\sqrt{3} - 1)$

$\therefore v = \frac{y}{20} = \frac{h(\sqrt{3} - 1)}{20}$ m/s

$\therefore$ Time taken from B to C

$t' = \frac{h}{v} = \frac{h}{\frac{h(\sqrt{3} - 1)}{20}} = 10(\sqrt{3} + 1)$ sec


---

## Q12 · Complex Numbers and Quadratic Equations · OK · PDF page 8

Let the lines $(2 - i)z = (2 + i)\bar{z}$ and $(2 + i)z + (i - 2)\bar{z} - 4i = 0$, (here $i^2 = -1$) be normal to a circle $C$. If the line $iz + \bar{z} + 1 + i = 0$ is tangent to this circle $C$, then its radius is :

- **(A)** $\frac{1}{2\sqrt{2}}$
- **(B)** $\frac{3}{2\sqrt{2}}$ ✅
- **(C)** $3\sqrt{2}$
- **(D)** $\frac{3}{\sqrt{2}}$

**Answer:** B

**Solution:**

$2(x + iy) - i(x + iy) = (2 + i)(x - iy)$

$2x + y + i(2y - x) = 2x - 2iy + ix + y$

$2i(2y - x) = 0$, $y = \frac{x}{2}$ ............... (1)

$(2 + i)(x + iy) + (i - 2)(x - iy) - 4i = 0$

$2x + 2iy + ix - y + ix + y - 2x + 2iy - 4i = 0$

$i(2y + x + x + 2y - 4) = 0$

$\Rightarrow 4y + 2x = 4 \Rightarrow 2y + x = 2$ ................... (2)

from (1) and (2), $x = 1,\ y = \frac{1}{2}$

$(x + iy)i + x - iy + 1 + i = 0 \Rightarrow ix - y + x - iy + 1 + i = 0$

$\Rightarrow i(x - y + 1) + (x - y + 1) = 0 \Rightarrow x - y + 1 = 0$

$\therefore$ radius $= \frac{\left|1 - \frac{1}{2} + 1\right|}{\sqrt{2}} = \frac{3}{2\sqrt{2}}$


---

## Q13 · Conic Sections · OK · PDF page 8

If the curves, $\frac{x^2}{a} + \frac{y^2}{b} = 1$ and $\frac{x^2}{c} + \frac{y^2}{d} = 1$ intersect each other at an angle of $90^\circ$, then which of the following relations is TRUE ?

- **(A)** $a - c = b + d$
- **(B)** $ab = \frac{c + d}{a + b}$
- **(C)** $a + b = c + d$
- **(D)** $a - b = c - d$ ✅

**Answer:** D

**Solution:**

$\frac{x^2}{a} + \frac{y^2}{b} = 1$ ....... (i) Ellipse

$\frac{x^2}{c} - \frac{y^2}{(-d)} = 1$ ....... (ii) Hyperbola

$\therefore$ (i) and (ii) are orthogonal

$\therefore$ these will be confocal

$\sqrt{a - b} = \sqrt{c + (-d)}$

$\Rightarrow (a - b) = c - d$


---

## Q14 · Differential Equations · OK · PDF page 9

If a curve passes through the origin and the slope of the tangent to it at any point $(x, y)$ is $\frac{x^2 - 4x + y + 8}{x - 2}$, then this curve also passes through the point :

- **(A)** $(4, 4)$
- **(B)** $(5, 5)$ ✅
- **(C)** $(5, 4)$
- **(D)** $(4, 5)$

**Answer:** B

**Solution:**

Let $(y + 4) = t(x - 2)$

$\therefore \frac{dy}{dx} = \frac{dt}{dx}(x - 2) + t$

$\therefore$ given differential equation becomes

$\frac{dt}{dx}(x - 2) + t = \frac{(x - 2)^2 + (x - 2)t}{(x - 2)}$

$\frac{dt}{dx}(x - 2) + t = (x - 2) + t$

$\therefore \frac{dt}{dx} = 1$

$\Rightarrow t = x + c$  $\because t = \frac{y + 4}{x - 2}$

$\Rightarrow \frac{y + 4}{x - 2} = x + c$  $\because$ it passes through $(0, 0)$

$\therefore -2 = 0 + c$  $\therefore c = -2$

$\therefore \frac{y + 4}{x - 2} = x - 2$

$y + 4 = (x - 2)^2$

$\therefore$ clearly it will pass through $(2, -4)$

Check the option: the curve also passes through the point $(5, 5)$


---

## Q15 · Limits and Derivatives · OK · PDF page 10

$\lim_{n \to \infty}\left(1 + \frac{1 + \frac{1}{2} + \cdots + \frac{1}{n}}{n^2}\right)^n$ is equal to :

- **(A)** $\frac{1}{2}$
- **(B)** $\frac{1}{e}$
- **(C)** 0
- **(D)** 1 ✅

**Answer:** D

**Solution:**

Let limit be $L$

So, $L = e^{\lim_{n \to \infty}\left(\frac{1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n}}{n}\right)} = e^k$ (say)

Now assume $n = 2^p + \lambda$, $\lambda \in \{0, 1, 2, \ldots, 2^p - 1\}$

Now assume $1 + \left(\frac{1}{2} + \frac{1}{3}\right) + \left(\frac{1}{4} + \frac{1}{5} + \frac{1}{6} + \frac{1}{7}\right) + \cdots + \left(\frac{1}{2^{p-1}} + \frac{1}{2^{p-1} + 1} + \cdots + \frac{1}{2^p - 1}\right) + \left(\frac{1}{2^p} + \frac{1}{2^p + 1} + \cdots + \frac{1}{2^p + \lambda}\right) = S$

So, $S \lt 1 + \left(\frac{1}{2} + \frac{1}{2}\right) + \left(\frac{1}{4} + \frac{1}{4} + \frac{1}{4} + \frac{1}{4}\right) + \cdots + \left(\frac{1}{2^p} + \frac{1}{2^p} + \cdots + \frac{1}{2^p}\right)$ (the last bracket has $(\lambda + 1)$ times)

$\Rightarrow S \lt \underbrace{1 + 1 + 1 + \cdots}_{p\text{ times}} + \frac{\lambda + 1}{2^p} \lt p + 1$

Hence $k \le \lim_{n \to \infty}\frac{p + 1}{2^p + \lambda} = 0$

Also, $S \gt \underbrace{\left(\frac{1}{n} + \frac{1}{n} + \frac{1}{n} + \cdots + \frac{1}{n}\right)}_{n\text{ times}} = 1$

Hence $k \ge \lim_{n \to \infty}\frac{1}{n} = 0$

So, $L = 1$


---

## Q16 · Sequences and Series · OK · PDF page 10

If $0 \lt \theta, \phi \lt \frac{\pi}{2}$, $x = \sum_{n=0}^{\infty}\cos^{2n}\theta$, $y = \sum_{n=0}^{\infty}\sin^{2n}\phi$ and $z = \sum_{n=0}^{\infty}\cos^{2n}\theta \cdot \sin^{2n}\phi$ then :

- **(A)** $xy - z = (x + y)z$
- **(B)** $xy + yz + zx = z$
- **(C)** $xyz = 4$
- **(D)** $xy + z = (x + y)z$ ✅

**Answer:** D

**Solution:**

$x = 1 + \cos^2\theta + \cos^4\theta + \cdots$

$x = \frac{1}{1 - \cos^2\theta}$

$\cos^2\theta = \frac{x - 1}{x}$

$y = \frac{1}{1 - \sin^2\phi}$

$\sin^2\phi = \frac{y - 1}{y}$

$z = \frac{1}{1 - \sin^2\phi\cos^2\theta}$

$z = \frac{1}{1 - \frac{(y - 1)}{y} \times \frac{(x - 1)}{x}} \Rightarrow z = \frac{xy}{x + y - 1}$

$z(x + y) = xy + z$


---

## Q17 · Straight Lines · OK · PDF page 11

The image of the point $(3, 5)$ in the line $x - y + 1 = 0$, lies on :

- **(A)** $(x - 2)^2 + (y - 2)^2 = 12$
- **(B)** $(x - 4)^2 + (y - 4)^2 = 8$
- **(C)** $(x - 4)^2 + (y + 2)^2 = 16$
- **(D)** $(x - 2)^2 + (y - 4)^2 = 4$ ✅

**Answer:** D

**Solution:**

Let $P(3, 5)$ be the point and $P'(x, y)$ its image in the line $x - y + 1 = 0$, with $PP'$ perpendicular to the line.

$\therefore \frac{x - 3}{1} = \frac{y - 5}{-1} = -2\left(\frac{3 - 5 + 1}{1 + 1}\right)$

$\Rightarrow \frac{x - 3}{1} = \frac{y - 5}{-1} = 1$

$\therefore x = 4,\ y = 4$

$\therefore P'(4, 4)$ which satisfies $(x - 2)^2 + (y - 4)^2 = 4$


---

## Q18 · Three Dimensional Geometry · OK · PDF page 11

The equation of the line through the point $(0, 1, 2)$ and perpendicular to the line $\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 1}{-2}$ is :

- **(A)** $\frac{x}{3} = \frac{y - 1}{-4} = \frac{z - 2}{3}$
- **(B)** $\frac{x}{3} = \frac{y - 1}{4} = \frac{z - 2}{3}$
- **(C)** $\frac{x}{-3} = \frac{y - 1}{4} = \frac{z - 2}{3}$ ✅
- **(D)** $\frac{x}{3} = \frac{y - 1}{4} = \frac{z - 2}{-3}$

**Answer:** C

**Solution:**

Let $AB$ be the required line, with $A(0, 1, 2)$ and $B$ the foot of the perpendicular on the given line.

$\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 1}{-2} = r$

$\because B(2r + 1,\ 3r - 1,\ -2r + 1)$

$\therefore$ direction ratios of $AB$ are : $2r + 1,\ 3r - 2,\ -2r - 1$

$\because AB$ is perpendicular to given line

$\therefore (2r + 1)(2) + (3r - 2)(3) + (-2r - 1)(-2) = 0$

$4r + 2 + 9r - 6 + 4r + 2 = 0$

$17r - 2 = 0$  $\therefore r = \frac{2}{17}$

$\therefore$ Direction ratios of $AB$ : $\frac{21}{17}, \frac{-28}{17}, \frac{-21}{17}$

Simplified direction ratios of $AB$: $3, -4, -3$ OR $-3, 4, 3$

$\therefore$ equation of $AB$ : $\frac{x - 0}{-3} = \frac{y - 1}{4} = \frac{z - 2}{3}$


---

## Q19 · Probability · OK · PDF page 12

When a missile is fired from a ship, the probability that it is intercepted is $\frac{1}{3}$ and the probability that the missile hits the target, given that it is not intercepted, is $\frac{3}{4}$. If three missiles are fired independently from the ship, then the probability that all three hit the target, is :

- **(A)** $\frac{1}{8}$ ✅
- **(B)** $\frac{3}{4}$
- **(C)** $\frac{3}{8}$
- **(D)** $\frac{1}{27}$

**Answer:** A

**Solution:**

Required probability $= \frac{2}{3} \times \frac{3}{4} \times \frac{2}{3} \times \frac{3}{4} \times \frac{2}{3} \times \frac{3}{4} = \frac{1}{8}$


---

## Q20 · Permutations and Combinations · OK · PDF page 12

The total number of positive integral solutions $(x, y, z)$ such that $xyz = 24$ is :

- **(A)** 36
- **(B)** 24
- **(C)** 30 ✅
- **(D)** 45

**Answer:** C

**Solution:**

$\because xyz = 24$

$\Rightarrow xyz = 2^3 \times 3$

$\therefore$ Number of positive integral solutions $= {}^{3+3-1}C_{3-1} \times {}^{1+3-1}C_{3-1}$

$= {}^5C_2 \times {}^3C_2 = 10 \times 3 = 30$


---

## Q21 · Permutations and Combinations · OK · PDF page 13

The total number of numbers, lying between 100 and 1000 that can be formed with the digits 1, 2, 3, 4, 5, if the repetition of digits is not allowed and numbers are divisible by either 3 or 5, is \_\_\_\_\_\_\_\_.


**Answer:** 32 (± 0)

**Solution:**

Case-1: 1, 2, 3 $\therefore 3! = 6$

Case-2: 1, 3, 5 $\therefore 3! = 6$; 2, 3, 4 $\therefore 3! = 6$

Case-3: 3, 4, 5 $\therefore 3! = 6$

Total divisible by 3 = 24

Three digit number divisible by 5: ending in 5, so $4 \times 3 \times 1 = 12$

Common numbers: 1, 3, 5; 3, 1, 5; 3, 4, 5; 4, 3, 5

So total number $= 24 + 12 - 4 = 32$


---

## Q22 · Continuity and Differentiability · OK · PDF page 13

The number of points, at which the function $f(x) = |2x + 1| - 3|x + 2| + |x^2 + x - 2|$, $x \in R$ is not differentiable, is \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$f(x) = \begin{cases} x^2 + 2x + 3, & x \lt -2 \\ -x^2 - 6x - 5, & -2 \le x \le \frac{-1}{2} \\ -x^2 - 2x - 3, & \frac{-1}{2} \le x \le 1 \\ x^2 - 7, & x \gt 1 \end{cases}$

$f'(x) = \begin{cases} 2x + 2, & x \lt -2 \\ -2x - 6, & -2 \le x \le \frac{-1}{2} \\ -2x - 2, & \frac{-1}{2} \lt x \le 1 \\ 2x, & x \gt 1 \end{cases}$

at $x = -2$: $f'(x) = \begin{cases} 2x + 2, & x \lt -2 \\ -2x - 6, & -2 \lt x \lt \frac{-1}{2} \end{cases} = \begin{cases} -2, & x \lt -2 \\ +4 - 6 = -2, & -2 \lt x \lt \frac{-1}{2} \end{cases}$

at $x = -2$, $f(x)$ is differentiable

at $x = \frac{-1}{2}$: $f'(x) = \begin{cases} -2x - 6, & -2 \lt x \lt \frac{-1}{2} \\ -2x - 2, & \frac{-1}{2} \lt x \lt 1 \end{cases} = \begin{cases} 1 - 6 = -5, & -2 \lt x \lt \frac{-1}{2} \\ 1 - 2 = -1, & \frac{-1}{2} \lt x \lt 1 \end{cases}$

at $x = \frac{-1}{2}$, $f(x)$ is not differentiable

at $x = 1$: $f'(x) = \begin{cases} -4, & \frac{-1}{2} \lt x \lt 1 \\ 2, & x \gt 1 \end{cases}$

$\therefore f(x)$ is not differentiable at $x = 1$

$\therefore f(x)$ is not differentiable at two points $x = -\frac{1}{2}$ and $x = 1$


---

## Q23 · Matrices · OK · PDF page 14

If $A = \begin{bmatrix} 0 & -\tan\left(\frac{\theta}{2}\right) \\ \tan\left(\frac{\theta}{2}\right) & 0 \end{bmatrix}$ and $(I_2 + A)(I_2 - A)^{-1} = \begin{bmatrix} a & -b \\ b & a \end{bmatrix}$, then $13(a^2 + b^2)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 13 (± 0)

**Solution:**

$\begin{bmatrix} 1 & -\tan\frac{\theta}{2} \\ \tan\frac{\theta}{2} & 1 \end{bmatrix}\begin{bmatrix} 1 & \tan\frac{\theta}{2} \\ -\tan\frac{\theta}{2} & 1 \end{bmatrix}^{-1}$

$\Rightarrow \frac{1}{1 + \tan^2\frac{\theta}{2}}\begin{bmatrix} 1 & -\tan\frac{\theta}{2} \\ \tan\frac{\theta}{2} & 1 \end{bmatrix}\begin{bmatrix} 1 & -\tan\frac{\theta}{2} \\ \tan\frac{\theta}{2} & 1 \end{bmatrix}$

$\Rightarrow \frac{1}{\sec^2\frac{\theta}{2}}\begin{bmatrix} 1 - \tan^2\frac{\theta}{2} & -2\tan\frac{\theta}{2} \\ 2\tan\frac{\theta}{2} & -\tan^2\frac{\theta}{2} + 1 \end{bmatrix}$

so $a = \frac{1 - \tan^2\frac{\theta}{2}}{\sec^2\frac{\theta}{2}}$ and $b = \frac{2\tan\frac{\theta}{2}}{\sec^2\frac{\theta}{2}}$

$13(a^2 + b^2) = \frac{13}{\sec^4\frac{\theta}{2}}\left(\left(1 - \tan^2\frac{\theta}{2}\right)^2 + 4\tan^2\frac{\theta}{2}\right) = 13$


---

## Q24 · Application of Integrals · OK · PDF page 15

The graphs of sine and cosine functions, intersect each other at a number of points and between two consecutive points of intersection, the two graphs enclose the same area $A$. The $A^4$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 64 (± 0)

**Solution:**

<img src="images/jeemain-2021-02-25-s1-mat-q24/1.png" alt="Graphs of sin x and cos x for x from 0; the region between two consecutive points of intersection, where sin x is above cos x, is hatched">

$A = \int_{\pi/4}^{5\pi/4}(\sin x - \cos x)\,dx = \left(-\cos x - \sin x\right)\Big|_{\pi/4}^{5\pi/4}$

$= \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}$

$A = 2\sqrt{2}$

$A^4 = 64$


---

## Q25 · Vector Algebra · OK · PDF page 15

Let $\vec{a} = \hat{i} + 2\hat{j} - \hat{k}$, $\vec{b} = \hat{i} - \hat{j}$ and $\vec{c} = \hat{i} - \hat{j} - \hat{k}$ be three given vectors. If $\vec{r}$ is a vector such that $\vec{r} \times \vec{a} = \vec{c} \times \vec{a}$ and $\vec{r} \cdot \vec{b} = 0$, then $\vec{r} \cdot \vec{a}$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 12 (± 0)

**Solution:**

$\vec{r} \times \vec{a} = \vec{c} \times \vec{a}$

$(\vec{r} - \vec{c}) \times \vec{a} = 0$

$\vec{r} - \vec{c} = \lambda\vec{a}$

$\vec{r} \cdot \vec{b} = (\vec{c} \cdot \vec{b}) + \lambda(\vec{a} \cdot \vec{b})$

$\Rightarrow 0 = 2 + \lambda(-1)$

$\Rightarrow \lambda = 2$

$\therefore \vec{r} = 2\vec{a} + \vec{c}$

$\vec{r} = 2\hat{i} + 4\hat{j} - 2\hat{k} + \hat{i} - \hat{j} - \hat{k}$

$\vec{r} = 3\hat{i} + 3\hat{j} - 3\hat{k}$

$\vec{r} \cdot \vec{a} = 3 + 6 + 3 = 12$


---

## Q26 · Determinants · OK · PDF page 16

If the system of equations

$kx + y + 2z = 1$

$3x - y - 2z = 2$

$-2x - 2y - 4z = 3$

has infinitely many solutions, then $k$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 21 (± 0)

**Solution:**

$kx + y + 2z = 1$ ...... (1)

$3x - y - 2z = 2$ ...... (2)

$2x + 2y + 4z = -3$ ...... (3)

$5(2) + 3(3)$, we get

$21x + y + 2z = 1$ ...... (4)

Now for getting infinite solution (1) and (4) should be identical

$\therefore k = 21$


---

## Q27 · Determinants · OK · PDF page 16

Let $A = \begin{bmatrix} x & y & z \\ y & z & x \\ z & x & y \end{bmatrix}$, where $x$, $y$ and $z$ are real numbers such that $x + y + z \gt 0$ and $xyz = 2$. If $A^2 = I_3$ then the value of $x^3 + y^3 + z^3$ is \_\_\_\_\_\_\_\_.


**Answer:** 7 (± 0)

**Solution:**

$A^2 = I_3$

take determinant both sides

$|A|^2 = 1 \Rightarrow |A| = -1$ ($|A| \ne 1$ as $|A| = -(x^3 + y^3 + z^3 - 3xyz) \lt 0$)

$\Rightarrow 3xyz - x^3 - y^3 - z^3 = -1$

$\Rightarrow x^3 + y^3 + z^3 = 7$


---

## Q28 · Sequences and Series · OK · PDF page 16

Let $A_1, A_2, A_3, \ldots$ be squares such that for each $n \ge 1$, the length of the side of $A_n$ equals the length of diagonal of $A_{n+1}$. If the length of $A_1$ is 12 cm, then the smallest value of $n$ for which area of $A_n$ is less than one, is \_\_\_\_\_\_\_\_.


**Answer:** 9 (± 0)

**Solution:**

Let $a_1, a_2, a_3, \ldots, a_n$ be the side length of square $A_1, A_2, A_3, \ldots, A_n$ respectively

$a_1 = 12,\ a_2 = \frac{12}{\sqrt{2}},\ a_3 = \frac{12}{(\sqrt{2})^2},\ a_4 = \frac{12}{(\sqrt{2})^3}$

similarly $a_n = \frac{12}{(\sqrt{2})^{n-1}}$

area of $A_n = \left(\frac{12}{(\sqrt{2})^{n-1}}\right)^2 = \frac{144}{2^{n-1}} \lt 1$ (Given)

$2^{n-1} \gt 144 \Rightarrow n - 1 \gt 7 \Rightarrow n \gt 8$

$\therefore$ smallest value of $n$ is 9


---

## Q29 · Application of Derivatives · OK · PDF page 17

Let $f(x)$ be a polynomial of degree 6 in $x$, in which the coefficient of $x^6$ is unity and it has extrema at $x = -1$ and $x = 1$. If $\lim_{x \to 0}\frac{f(x)}{x^3} = 1$, then $5f(2)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 144 (± 0)

**Solution:**

Let $f(x) = x^6 + bx^5 + cx^4 + dx^3 + ex^2 + fx + g$

$\because \lim_{x \to 0}\frac{f(x)}{x^3} = 1 \Rightarrow d = 1;\ e = f = g = 0$

$\therefore f(x) = x^6 + bx^5 + cx^4 + x^3$

$\because f(x)$ has extremum values at $x = -1$ and $x = 1$

$\Rightarrow f'(-1) = f'(1) = 0$

$\because f'(x) = 6x^5 + 5bx^4 + 4cx^3 + 3x^2$

$\therefore f'(1) = 0 \Rightarrow 6 + 5b + 4c + 3 = 0 \Rightarrow 5b + 4c + 9 = 0$ .... (1)

$\because f'(-1) = 0 \Rightarrow -6 + 5b - 4c + 3 = 0 \Rightarrow 5b - 4c - 3 = 0$ .... (2)

Solving (1) and (2), we get

$b = -\frac{3}{5}$ and $c = -\frac{3}{2}$

$\therefore f(x) = x^6 - \frac{3}{5}x^5 - \frac{3}{2}x^4 + x^3$

$\therefore f(2) = 64 - \frac{96}{5} - 24 + 8 = 48 - \frac{96}{5} = \frac{144}{5}$

$\therefore 5f(2) = 144$


---

## Q30 · Conic Sections · OK · PDF page 17

The locus of the point of intersection of the lines $(\sqrt{3})kx + ky - 4\sqrt{3} = 0$ and $\sqrt{3}x - y - 4(\sqrt{3})k = 0$ is a conic, whose eccentricity is \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$k = \frac{4\sqrt{3}}{y + \sqrt{3}x} = \frac{\sqrt{3}x - y}{4\sqrt{3}}$  $\Rightarrow 3x^2 - y^2 = 48$

$\Rightarrow \frac{x^2}{16} - \frac{y^2}{48} = 1$; it is a hyperbola  $\Rightarrow e = \sqrt{1 + \frac{48}{16}} = 2$
