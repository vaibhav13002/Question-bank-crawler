# 30 Jan 2023 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-01-30-s2/resonance_Mathematics.pdf`


---

## Q61 · Binomial Theorem · OK · PDF page 2

Let $x = \left(8\sqrt{3} + 13\right)^{13}$ and $y = \left(7\sqrt{2} + 9\right)^9$. If [t] denotes the greatest integer $\le t$, then

- **(A)** [x] is even but [y] is odd
- **(B)** [x] + [y] is even ✅
- **(C)** [x] and [y] are both odd
- **(D)** [x] is odd but [y] is even

**Answer:** B

**Solution:**

$I + f = x = \left(8\sqrt{3} + 13\right)^{13} = {}^{13}C_0\left(8\sqrt{3}\right)^{13} + {}^{13}C_1\left(8\sqrt{3}\right)^{12} \cdot 13 + \ldots + {}^{13}C_{13} 13^{13}$

$\therefore \left(8\sqrt{3} - 13\right)^{13} \in (0, 1)$

So let $f' = \left(8\sqrt{3} - 13\right)^{13} = {}^{13}C_0\left(8\sqrt{3}\right)^{13} - {}^{13}C_1\left(8\sqrt{3}\right)^{12}(13)^1 + \ldots - {}^{13}C_{13}(13)^{13}$

Now $I + f - f' = 2$ (positive integer)

$\therefore 0 \lt f \lt 1$, $0 \lt f' \lt 1$

$\Rightarrow -1 \lt f - f' \lt 1$

$\Rightarrow f - f' = 0$ as L.H.S. is also an integer

$\Rightarrow I = \text{even integer} = [x]$

Similarly

$y = I + f = \left(7\sqrt{2} + 9\right)^9 = {}^9C_0\left(7\sqrt{2}\right)^9 + {}^9C_1\left(7\sqrt{2}\right)^8 \cdot 9 + \ldots + {}^9C_9 9^9$

Let $f' = \left(7\sqrt{2} - 9\right)^9 = {}^9C_0\left(7\sqrt{2}\right)^9 - {}^9C_1\left(7\sqrt{2}\right)^8 \cdot 9 + \ldots - {}^9C_9 9^9$

$\Rightarrow I + f - f' = 2$ (positive integer)

$\therefore -1 \lt f - f' \lt 1 \Rightarrow f - f' = 0$

$\Rightarrow I = [y] = \text{even integer}$

$\Rightarrow [x] + [y]$ is even


---

## Q62 · Vector Algebra · OK · PDF page 2

A vector $\vec{v}$ in the first octant is inclined to the x-axis at $60^\circ$, to the y-axis at $45^\circ$ and to the z-axis at an acute angle. If a plane passing through the points $\left(\sqrt{2}, -1, 1\right)$ and (a, b, c) is normal to $\vec{v}$, then

- **(A)** $\sqrt{2}a - b + c = 1$
- **(B)** $a + \sqrt{2}b + c = 1$ ✅
- **(C)** $\sqrt{2}a + b + c = 1$
- **(D)** $a + b + \sqrt{2}c = 1$

**Answer:** B

> ⚠️ The source prints options 2 and 4 as a + sqrt2 a + c = 1 and a + b + sqrt2 a = 1; restored to a + sqrt2 b + c = 1 and a + b + sqrt2 c = 1. The normal has direction ratios 1, sqrt2, 1, so the plane is a + sqrt2 b + c = 1, option 2.

**Solution:**

Let $\vec{v} = l\hat{i} + m\hat{j} + n\hat{k}$

$\therefore l = \cos 60^\circ = \frac{1}{2}$

$m = \cos 45^\circ = \frac{1}{\sqrt{2}}$

$\therefore l^2 + m^2 + n^2 = 1 \Rightarrow n^2 = \frac{1}{4}$

$\Rightarrow n = \frac{1}{2}, -\frac{1}{2}$; reject $-\frac{1}{2}$ as $\vec{v}$ is in first octant

$\Rightarrow \hat{n} = \frac{1}{2}\left(\hat{i} + \sqrt{2}\hat{j} + \hat{k}\right)$

So, dr's of normal to the plane can be taken as $1, \sqrt{2}, 1$

Hence $1\left(a - \sqrt{2}\right) + \sqrt{2}(b + 1) + 1(c - 1) = 0 \Rightarrow a + \sqrt{2}b + c = 1$


---

## Q63 · Matrices · OK · PDF page 3

If P is a $3 \times 3$ real matrix such that $P^T = aP + (a - 1)I$, where $a \gt 1$, then

- **(A)** $|\text{Adj } P| \gt 1$
- **(B)** $|\text{Adj } P| = \frac{1}{2}$
- **(C)** P is a singular matrix
- **(D)** $|\text{Adj } P| = 1$ ✅

**Answer:** D

**Solution:**

$(P^T)^T = (aP + (a - 1)I)^T$

$\Rightarrow P = aP^T + (a - 1)I$

$\Rightarrow P = a(aP + (a - 1)I) + (a - 1)I$

$\Rightarrow P = a^2 P + a(a - 1)I + (a - 1)I$

$\Rightarrow P = a^2 P + (a^2 - 1)I$

$\Rightarrow (a^2 - 1)P + (a^2 - 1)I = 0$

$\Rightarrow (a^2 - 1)(P + I) = 0$

$\because a \gt 1 \Rightarrow P + I = 0 \Rightarrow P = -I$

$\text{adj } P = \text{adj}(-I)$

$\Rightarrow |\text{adj } P| = |\text{adj}(-I)| = |-I|^2$

$\Rightarrow |\text{adj } P| = 1$


---

## Q64 · Application of Integrals · OK · PDF page 3

Let q be the maximum integral value of p in [0, 10] for which the roots of the equation $x^2 - px + \frac{5}{4}p = 0$ are rational. Then the area of the region $\lbrace(x, y) : 0 \le y \le (x - q)^2, 0 \le x \le q\rbrace$ is

- **(A)** 164
- **(B)** 243 ✅
- **(C)** $\frac{125}{3}$
- **(D)** 25

**Answer:** B

**Solution:**

$D = p^2 - 5p$ = perfect square of a rational number

$\Rightarrow D = p(p - 5)$

Now put values in reverse order as q is maximum value of p

$p = 10$ reject

$p = 9$ select

$\Rightarrow q = 9$

<img src="images/jeemain-2023-01-30-s2-mat-q64/1.png" alt="Parabola y = (x - 9)^2 with vertex (9, 0), the region between it and the axes from x = 0 to x = 9">

So area of shaded region $= \int_0^9 (x - 9)^2\,dx$

$= \left[\frac{(x - 9)^3}{3}\right]_0^9$

$\Rightarrow 243$ sq. unit


---

## Q65 · Limits and Derivatives · OK · PDF page 4

Let f, g and h be the real valued function defined on $\mathbb{R}$ as

$f(x) = \begin{cases} \frac{x}{|x|}, & x \ne 0 \\ 1, & x = 0 \end{cases}$, $g(x) = \begin{cases} \frac{\sin(x + 1)}{x + 1}, & x \ne -1 \\ 1, & x = -1 \end{cases}$

and $h(x) = 2[x] - f(x)$; where [.] is the greatest integer $\le x$. Then the value of $\lim_{x \to 1} g(h(x - 1))$ is

- **(A)** 1 ✅
- **(B)** 0
- **(C)** $\sin(1)$
- **(D)** -1

**Answer:** A

**Solution:**

L.H.L : $\lim_{h \to 0^+} g(h(1 - h - 1))$

$= \lim_{h \to 0^+} g\left(2[-h] - \frac{-h}{|-h|}\right)$

$= \lim_{h \to 0^+} g(2(-1) + 1)$

$= \lim_{h \to 0^+} g(-1) = 1$

R.H.L : $\lim_{h \to 0^+} g(h(1 + h - 1))$

$= \lim_{h \to 0^+} g(2[h] - f(h))$

$= \lim_{h \to 0^+} g(0 - 1)$

$= \lim_{h \to 0^+} 1 = 1$


---

## Q66 · Inverse Trigonometric Functions · OK · PDF page 4

Let $a_1 = 1, a_2, a_3, a_4, \ldots$ be consecutive natural number, then $\tan^{-1}\left(\frac{1}{1 + a_1 a_2}\right) + \tan^{-1}\left(\frac{1}{1 + a_2 a_3}\right) + \ldots + \tan^{-1}\left(\frac{1}{1 + a_{2021} a_{2022}}\right)$ is equal to

- **(A)** $\cot^{-1}(2022) - \frac{\pi}{4}$
- **(B)** $\frac{\pi}{4} - \cot^{-1}(2022)$ ✅
- **(C)** $\tan^{-1}(2022) - \frac{\pi}{4}$ ✅
- **(D)** $\frac{\pi}{4} - \tan^{-1}(2022)$

**Answer:** B, C

> ⚠️ The sum telescopes to tan^-1(2022) - pi/4 (option 3), which equals pi/4 - cot^-1(2022) (option 2), so both are accepted.

**Solution:**

$a_1, a_2, a_3, \ldots$ are consecutive natural number

$\therefore \tan^{-1}\left(\frac{a_2 - a_1}{1 + a_1 a_2}\right) + \tan^{-1}\left(\frac{a_3 - a_2}{1 + a_2 a_3}\right) + \ldots + \tan^{-1}\left(\frac{a_{2022} - a_{2021}}{1 + a_{2021} a_{2022}}\right)$

$= \tan^{-1} a_2 - \tan^{-1} a_1 + \tan^{-1} a_3 - \tan^{-1} a_2 + \ldots + \tan^{-1} a_{2022} - \tan^{-1} a_{2021}$

$= \tan^{-1} a_{2022} - \tan^{-1} 1$

$= \tan^{-1} 2022 - \frac{\pi}{4}$

$= \frac{\pi}{2} - \cot^{-1} 2022 - \frac{\pi}{4} = \frac{\pi}{4} - \cot^{-1} 2022$


---

## Q67 · Three Dimensional Geometry · OK · PDF page 5

If a plane passes through the point $(-1, k, 0)$, $(2, k, -1)$, $(1, 1, 2)$ and is parallel to the line $\frac{x - 1}{1} = \frac{2y + 1}{2} = \frac{z + 1}{-1}$, then the value of $\frac{k^2 + 1}{(k - 1)(k - 2)}$ is

- **(A)** $\frac{13}{6}$ ✅
- **(B)** $\frac{5}{17}$
- **(C)** $\frac{17}{5}$
- **(D)** $\frac{6}{13}$

**Answer:** A

**Solution:**

Line is parallel to the vector $\hat{i} + \hat{j} - \hat{k}$

Let $A(-1, k, 0)$, $B(2, k, -1)$, $C(1, 1, 2)$

So $\vec{n} = \overrightarrow{AB} \times \overrightarrow{AC} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 0 & -1 \\ 2 & 1 - k & 2 \end{vmatrix}$

$\Rightarrow \vec{n} = (1 - k)\hat{i} - 8\hat{j} + (3 - 3k)\hat{k}$

$\therefore \vec{n} \cdot (\hat{i} + \hat{j} - \hat{k}) = 0$

$\Rightarrow 1 - k - 8 - 3 + 3k = 0$

$\Rightarrow k = 5$

hence $\frac{k^2 + 1}{(k - 1)(k - 2)} = \frac{26}{(4)(3)} = \frac{13}{6}$


---

## Q68 · Application of Derivatives · OK · PDF page 5

If the function $f(x) = \frac{x^3}{3} + 2bx + \frac{ax^2}{2}$ and $g(x) = \frac{x^3}{3} + ax + bx^2$, $a \ne 2b$ have a common extreme point, then $a + 2b + 7$ is equal to:

- **(A)** $\frac{3}{2}$
- **(B)** 3
- **(C)** 6 ✅
- **(D)** 4

**Answer:** C

**Solution:**

$f'(x) = 0$ and $g'(x) = 0$ have a common root

$x^2 + ax + 2b = 0$

$x^2 + 2bx + a = 0$

$\Rightarrow \frac{x^2}{a^2 - 4b^2} = \frac{x}{2b - a} = \frac{1}{2b - a}$

$\Rightarrow x = 1$ or $-x = a + 2b$

$\Rightarrow a + 2b = -1$

$\Rightarrow a + 2b + 7 = 6$


---

## Q69 · Sequences and Series · OK · PDF page 6

The parabolas : $ax^2 + 2bx + cy = 0$ and $dx^2 + 2ex + fy = 0$ intersect on the line $y = 1$. If a, b, c, d, e, f are positive real numbers and a, b, c are in G.P., then

- **(A)** $\frac{d}{a}, \frac{e}{b}, \frac{f}{c}$ are in G.P.
- **(B)** d, e, f are in A.P.
- **(C)** d, e, f are in G.P.
- **(D)** $\frac{d}{a}, \frac{e}{b}, \frac{f}{c}$ are in A.P. ✅

**Answer:** D

**Solution:**

$y = 1$ is common to both

$\Rightarrow ax^2 + 2bx + c = 0$ and $dx^2 + 2ex + f = 0$

$\because b^2 = ac$

$\Rightarrow ax^2 + 2\sqrt{a}\sqrt{c}\,x + c = 0$

$\Rightarrow \left(\sqrt{a}\,x + \sqrt{c}\right)^2 = 0$

$\Rightarrow x = -\sqrt{\frac{c}{a}}$

Put this value in second equation

$d\left(\frac{c}{a}\right) - 2e\sqrt{\frac{c}{a}} + f = 0$

$\Rightarrow \frac{cd}{a} + f = 2e\frac{\sqrt{c}}{\sqrt{a}}$

$\Rightarrow cd + af = 2e\sqrt{ac}$

$\Rightarrow cd + af = 2eb$

divide by ac

$\frac{d}{a} + \frac{f}{c} = \frac{2e}{b}$

$\Rightarrow \frac{d}{a}, \frac{e}{b}, \frac{f}{c}$ are in A.P.


---

## Q70 · Vector Algebra · OK · PDF page 6

Let $\vec{a}$ and $\vec{b}$ be two vectors. Let $|\vec{a}| = 1$; $|\vec{b}| = 4$ and $\vec{a} \cdot \vec{b} = 2$. If $\vec{c} = (2\vec{a} \times \vec{b}) - 3\vec{b}$, then the value of $\vec{b} \cdot \vec{c}$ is

- **(A)** -60
- **(B)** -48 ✅
- **(C)** -84
- **(D)** -24

**Answer:** B

**Solution:**

$\vec{c} = (2\vec{a} \times \vec{b}) - 3\vec{b}$ ..........(1)

$\vec{b} \cdot (1)$

$\Rightarrow \vec{b} \cdot \vec{c} = 0 - 3\vec{b} \cdot \vec{b} = -48$


---

## Q71 · Integrals · OK · PDF page 6

$\lim_{n \to \infty} \frac{3}{n}\left[4 + \left(2 + \frac{1}{n}\right)^2 + \left(2 + \frac{2}{n}\right)^2 + \ldots + \left(3 - \frac{1}{n}\right)^2\right]$ is equal to

- **(A)** $\frac{19}{3}$
- **(B)** 12
- **(C)** 0
- **(D)** 19 ✅

**Answer:** D

**Solution:**

$\lim_{n \to \infty} \frac{3}{n}\left[4 + \left(2 + \frac{1}{n}\right)^2 + \left(2 + \frac{2}{n}\right)^2 + \ldots + \left(3 - \frac{1}{n}\right)^2\right]$

$\lim_{n \to \infty} \frac{3}{n}\left[\left(2 + \frac{0}{n}\right)^2 + \left(2 + \frac{1}{n}\right)^2 + \left(2 + \frac{2}{n}\right)^2 + \ldots + \left(2 + \frac{n - 1}{n}\right)^2\right]$

$\lim_{n \to \infty} \sum_{r=0}^{n-1} \frac{3}{n}\left(2 + \frac{r}{n}\right)^2$

Let $\frac{r}{n} = x$

$\therefore \frac{1}{n} = dx$

$= 3\int_0^1 (2 + x)^2\,dx$

$= 3\left[\frac{(2 + x)^3}{3}\right]_0^1$

$= 3^3 - 2^3$

$= 27 - 8 = 19$


---

## Q72 · Sequences and Series · OK · PDF page 7

Let a, b, c > 1, $a^3, b^3$ and $c^3$ be in A.P and $\log_a b$, $\log_c a$ and $\log_b c$ be in G.P. If the sum of first 20 terms of an A.P., whose first terms is $\frac{a + 4b + c}{3}$ and the common difference is $\frac{a - 8b + c}{10}$ is $-444$, then abc is equal to:

- **(A)** 343
- **(B)** 216 ✅
- **(C)** $\frac{343}{8}$
- **(D)** $\frac{125}{8}$

**Answer:** B

**Solution:**

$2b^3 = a^3 + c^3$

$\left(\frac{\log a}{\log c}\right)^2 = \frac{\log b}{\log a} \cdot \frac{\log c}{\log b}$

$\Rightarrow (\log a)^3 = (\log c)^3$

$\Rightarrow a = c$

$\Rightarrow 2b^3 = 2c^3 \Rightarrow b = c$

$\Rightarrow a = b = c$

$T_1 = 2a$, $d = -\frac{3a}{5}$

$\therefore -444 = 10\left(4a - \frac{57a}{5}\right)$

$-444 = -\frac{370a}{5} \Rightarrow a = \frac{444}{74}$

$\Rightarrow a = 6$

$\Rightarrow abc = 6 \cdot 6 \cdot 6 = 216$


---

## Q73 · Application of Derivatives · OK · PDF page 8

The range of the function $f(x) = \sqrt{3 - x} + \sqrt{2 + x}$ is :

- **(A)** $\left[2\sqrt{2}, \sqrt{11}\right]$
- **(B)** $\left[\sqrt{5}, \sqrt{10}\right]$ ✅
- **(C)** $\left[\sqrt{5}, \sqrt{13}\right]$
- **(D)** $\left[\sqrt{2}, \sqrt{7}\right]$

**Answer:** B

**Solution:**

$f'(x) = \frac{1}{2\sqrt{2 + x}} - \frac{1}{2\sqrt{3 - x}}$

$\Rightarrow f'(x) = \frac{\sqrt{3 - x} - \sqrt{2 + x}}{2\sqrt{2 + x}\sqrt{3 - x}} = 0$

$\Rightarrow x = \frac{1}{2}$ (domain is $-2 \le x \le 3$)

$f'(x)$ is positive on $\left(-2, \frac{1}{2}\right)$ and negative on $\left(\frac{1}{2}, 3\right)$

So at $x = \frac{1}{2}$, maxima

$f(-2) = \sqrt{5}$, $f\left(\frac{1}{2}\right) = \sqrt{10}$, $f(3) = \sqrt{5}$

range $\in \left[\sqrt{5}, \sqrt{10}\right]$


---

## Q74 · Statistics · OK · PDF page 8

Let S be the set of all value of $a_1$ for which the mean deviation about the mean of 100 consecutive positive integers $a_1, a_2, a_3, \ldots, a_{100}$ is 25. Then S is

- **(A)** $\lbrace 99 \rbrace$
- **(B)** $\phi$
- **(C)** $\mathbb{N}$ ✅
- **(D)** $\lbrace 9 \rbrace$

**Answer:** C

**Solution:**

$X : a_1, a_1 + 1, a_1 + 2, \ldots, a_1 + 99$

$\bar{x} = \frac{a_1 + (a_1 + 1) + \ldots + (a_1 + 99)}{100}$

$\bar{x} = a_1 + 49.5$

$\therefore \text{M.D.} = \frac{\sum |x_i - \bar{x}|}{n} = 25$

$\Rightarrow 2(49.5 + 48.5 + \ldots + 0.5) = 2500$

$\Rightarrow 2500 = 2500$

$\Rightarrow$ It is true for all $a_1 \in \mathbb{N}$


---

## Q75 · Conic Sections · OK · PDF page 8

Let A be a point on the x-axis. Common tangents are drawn from A to the curves $x^2 + y^2 = 8$ and $y^2 = 16x$. If one of these tangents touches the two curves at Q and R, then $(QR)^2$ is equal to

- **(A)** 76
- **(B)** 81
- **(C)** 72 ✅
- **(D)** 64

**Answer:** C

**Solution:**

Any tangent for $y^2 = 16x$ is $y = mx + \frac{4}{m}$

<img src="images/jeemain-2023-01-30-s2-mat-q75/1.png" alt="Circle centred at the origin and a parabola opening to the right, with a common tangent touching the circle at Q and the parabola at R">

it is also a tangent to $x^2 + y^2 = 8$

if $\left(\frac{4}{m}\right)^2 = 8(1 + m^2)$

$\frac{16}{m^2} = 8(1 + m^2)$

$\Rightarrow m^4 + m^2 - 2 = 0 \Rightarrow (m^2 + 2)(m^2 - 1) = 0 \Rightarrow m = \pm 1$

$\therefore$ common tangent is $y = x + 4$

$\Rightarrow x - y + 4 = 0$

tangent to $x^2 + y^2 = 8$ is $xx_1 + yy_1 - 8 = 0$

$\therefore \frac{x_1}{1} = \frac{y_1}{-1} = \frac{-8}{4}$ $\therefore Q(-2, 2)$

tangent to $y^2 = 16x$ is $yy_1 = 8(x + x_1)$

$8x - yy_1 + 8x_1 = 0$

$\frac{8}{1} = \frac{-y_1}{-1} = \frac{8x_1}{4}$

$y_1 = 8$, $x_1 = 4$,

$\therefore R(4, 8)$

$\therefore$ distance $QR = \sqrt{(4 + 2)^2 + (8 - 2)^2} = \sqrt{36 + 36} = 6\sqrt{2}$

$\therefore QR^2 = 72$


---

## Q76 · Sets · OK · PDF page 9

Consider the following statements:

P : I have fever

Q : I will not take medicine

R : I will take rest.

The statement \"If I have fever, then I will take medicine and I will take rest\" is equivalent to :

- **(A)** $(P \vee Q) \vee ((\sim P) \vee R)$
- **(B)** $(P \vee \sim Q) \wedge (P \vee \sim R)$
- **(C)** $(\sim P) \vee \sim Q \wedge ((\sim P) \vee \sim R)$
- **(D)** $((\sim P) \vee (\sim Q)) \wedge ((\sim P) \vee R)$ ✅

**Answer:** D

**Solution:**

Given $P \rightarrow (\sim Q \wedge R)$

$= \sim P \vee (\sim Q \wedge R)$

$= ((\sim P) \vee \sim Q) \wedge (\sim P \vee R)$


---

## Q77 · Permutations and Combinations · OK · PDF page 10

The number of ways of selecting two numbers a and b, $a \in \lbrace 2, 4, 6, \ldots, 100 \rbrace$ and $b \in \lbrace 1, 3, 5, \ldots, 99 \rbrace$ such that 2 is the remainder when $a + b$ is divided by 23 is

- **(A)** 54
- **(B)** 108 ✅
- **(C)** 268
- **(D)** 186

**Answer:** B

**Solution:**

Clearly $\frac{a + b}{23} = \lambda + \frac{2}{23}$, $\lambda \in \mathbb{N}$

$\Rightarrow a + b = 23\lambda + 2$

$\Rightarrow a + b$ can be 25, 71, 117, 163

When $a + b = 25 \Rightarrow$ Number of ways = 12

When $a + b = 71 \Rightarrow$ Number of ways = 35

When $a + b = 117 \Rightarrow$ Number of ways = 42

When $a + b = 163 \Rightarrow$ Number of ways = 19

So total number of ways = 108


---

## Q78 · Differential Equations · OK · PDF page 10

The solution of the differential equation $\frac{dy}{dx} = -\left(\frac{x^2 + 3y^2}{3x^2 + y^2}\right)$, $y(1) = 0$ is

- **(A)** $\log_e|x + y| - \frac{xy}{(x + y)^2} = 0$
- **(B)** $\log_e|x + y| - \frac{2xy}{(x + y)^2} = 0$
- **(C)** $\log_e|x + y| + \frac{xy}{(x + y)^2} = 0$
- **(D)** $\log_e|x + y| + \frac{2xy}{(x + y)^2} = 0$ ✅

**Answer:** D

**Solution:**

Let $y = vx$

$v + x\frac{dv}{dx} = -\left(\frac{1 + 3v^2}{3 + v^2}\right)$

$\Rightarrow \frac{v^2 + 3}{(v + 1)^3}dv + \frac{1}{x}dx = 0$

$\Rightarrow \int \frac{4}{(v + 1)^3}dv + \int \frac{1}{v + 1}dv - \int \frac{2}{(v + 1)^2}dv + \int \frac{1}{x}dx = 0$

$\Rightarrow \frac{-2}{(v + 1)^2} + \ln|v + 1| + \frac{2}{v + 1} + \ln|x| = c$

$\Rightarrow \frac{-2x^2}{(x + y)^2} + \ln\left|\frac{x + y}{x}\right| + \frac{2x}{x + y} + \ln|x| = c$

$\Rightarrow \frac{2xy}{(x + y)^2} + \ln|x + y| = c$

$\because y(1) = 0 \Rightarrow c = 0$

$\Rightarrow \frac{2xy}{(x + y)^2} + \ln|x + y| = 0$


---

## Q79 · Vector Algebra · OK · PDF page 11

Let $\lambda \in \mathbb{R}$, $\vec{a} = \lambda\hat{i} + 2\hat{j} - 3\hat{k}$, $\vec{b} = \hat{i} - \lambda\hat{j} + 2\hat{k}$. If $\left((\vec{a} + \vec{b}) \times (\vec{a} \times \vec{b})\right) \times (\vec{a} - \vec{b}) = 8\hat{i} - 40\hat{j} - 24\hat{k}$, then $\left|\lambda(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})\right|^2$ is equal to

- **(A)** 136
- **(B)** 132
- **(C)** 140 ✅
- **(D)** 144

**Answer:** C

**Solution:**

$(\vec{b} - \vec{a}) \times \left((\vec{a} + \vec{b}) \times (\vec{a} \times \vec{b})\right) = 8\hat{i} - 40\hat{j} - 24\hat{k}$

This is vector triple product

$\Rightarrow \left((\vec{b} - \vec{a}) \cdot (\vec{a} \times \vec{b})\right)(\vec{a} + \vec{b}) - \left((\vec{b} - \vec{a}) \cdot (\vec{a} + \vec{b})\right)(\vec{a} \times \vec{b}) = 8\hat{i} - 40\hat{j} - 24\hat{k}$

$\Rightarrow 0 + \left((\vec{a} - \vec{b}) \cdot (\vec{a} + \vec{b})\right)(\vec{a} \times \vec{b}) = 8\hat{i} - 40\hat{j} - 24\hat{k}$

$\Rightarrow \left((\lambda^2 + 13) - (\lambda^2 + 5)\right)(\vec{a} \times \vec{b}) = 8\hat{i} - 40\hat{j} - 24\hat{k}$

Now $\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ \lambda & 2 & -3 \\ 1 & -\lambda & 2 \end{vmatrix} = (4 - 3\lambda)\hat{i} - (2\lambda + 3)\hat{j} - (\lambda^2 + 2)\hat{k}$

$\Rightarrow (4 - 3\lambda)\hat{i} - (2\lambda + 3)\hat{j} - (2 + \lambda^2)\hat{k} = \hat{i} - 5\hat{j} - 3\hat{k}$

$\Rightarrow 4 - 3\lambda = 1$ and $2\lambda + 3 = 5$ and $2 + \lambda^2 = 3$

$\Rightarrow \lambda = 1$ $\Rightarrow \vec{a} \times \vec{b} = \hat{i} - 5\hat{j} - 3\hat{k}$

Therefore $\left|\lambda(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})\right|^2 = 2^2 |\vec{a} \times \vec{b}|^2 = 140$


---

## Q80 · Determinants · OK · PDF page 11

For $\alpha, \beta \in \mathbb{R}$, suppose the system of linear equations

$x - y + z = 5$

$2x + 2y + \alpha z = 8$

$3x - y + 4z = \beta$

has infinitely many solutions. Then $\alpha$ and $\beta$ are the roots of

- **(A)** $x^2 - 18x + 56 = 0$ ✅
- **(B)** $x^2 + 14x + 24 = 0$
- **(C)** $x^2 - 10x + 16 = 0$
- **(D)** $x^2 + 18x + 56 = 0$

**Answer:** A

**Solution:**

$\Delta = \Delta_x = \Delta_y = \Delta_z = 0$

$\Rightarrow \Delta = \begin{vmatrix} 1 & -1 & 1 \\ 2 & 2 & \alpha \\ 3 & -1 & 4 \end{vmatrix} = 0 \Rightarrow 8 + \alpha + 8 - 3\alpha - 8 = 0$

$\Rightarrow \alpha = 4$

$\Rightarrow \Delta_z = \begin{vmatrix} 1 & -1 & 5 \\ 2 & 2 & 8 \\ 3 & -1 & \beta \end{vmatrix} = 0 \Rightarrow 3(-18) + 1(-2) + \beta(4) = 0$

$\Rightarrow \beta = 14$

So equation is $x^2 - 18x + 56 = 0$


---

## Q81 · Three Dimensional Geometry · OK · PDF page 12

Let a line L pass through the point P(2, 3, 1) and be parallel to the line $x + 3y - 2z - 2 = 0 = x - y + 2z$. If the distance of L from the point (5, 3, 8) is $\alpha$, then $3\alpha^2$ is equal to \_\_\_\_\_\_ .


**Answer:** 158 (± 0)

**Solution:**

$a + 3b - 2c = 0$

$a - b + 2c = 0$

$\frac{a}{4} = \frac{b}{-4} = \frac{c}{-4}$

So dr's of L can be $-1, 1, 1$

$L : \frac{x - 2}{-1} = \frac{y - 3}{1} = \frac{z - 1}{1}$

Let $D(2 - \lambda, 3 + \lambda, 1 + \lambda)$

Dr's of DQ : $3 + \lambda, -\lambda, 7 - \lambda$ where Q(5, 3, 8)

$\therefore DQ \perp L$

$\Rightarrow -3 - \lambda - \lambda + 7 - \lambda = 0 \Rightarrow \lambda = \frac{4}{3}$

$\Rightarrow \alpha^2 = \frac{169}{9} + \frac{16}{9} + \frac{289}{9} = \frac{474}{9} \Rightarrow 3\alpha^2 = 158$


---

## Q82 · Conic Sections · OK · PDF page 12

Let $P(a_1, b_1)$ and $Q(a_2, b_2)$ be two distinct points on a circle with center $C\left(\sqrt{2}, \sqrt{3}\right)$. Let O be the origin and OC be perpendicular to both CP and CQ. If the area of the triangle OCP is $\frac{\sqrt{35}}{2}$, then $a_1^2 + a_2^2 + b_1^2 + b_2^2$ is equal to \_\_\_\_\_\_ .


**Answer:** 24 (± 0)

**Solution:**

$\frac{1}{2} \times PC \times \sqrt{5} = \frac{\sqrt{35}}{2}$; $PC = \sqrt{7}$

<img src="images/jeemain-2023-01-30-s2-mat-q82/1.png" alt="Circle with centre C, the origin O inside it, and the chord PQ through C perpendicular to OC">

$a_1^2 + b_1^2 + a_2^2 + b_2^2 = OP^2 + OQ^2$

$= 2(5 + 7) = 24$


---

## Q83 · Sequences and Series · OK · PDF page 12

The $8^{\text{th}}$ common term of the series

$S_1 = 3 + 7 + 11 + 15 + 19 + \ldots$,

$S_2 = 1 + 6 + 11 + 16 + 21 + \ldots$

is \_\_\_\_\_\_ .


**Answer:** 151 (± 0)

**Solution:**

For common series $a = 11$, $d = \text{LCM of } (4, 5) = 20$

$T_8 = 11 + (8 - 1) \times 20$

$= 11 + 140$

$= 151$


---

## Q84 · Binomial Theorem · OK · PDF page 13

$50^{\text{th}}$ root of a number x is 12 and $50^{\text{th}}$ root of another number y is 18. Then the remainder obtained on dividing $(x + y)$ by 25 is \_\_\_\_\_\_ .


**Answer:** 23 (± 0)

**Solution:**

$(x)^{\frac{1}{50}} = 12$ and $(y)^{\frac{1}{50}} = 18$

$\Rightarrow x = 12^{50}$ $\Rightarrow y = 18^{50}$

$x + y = 12^{50} + 18^{50}$

$= (2^2 \times 3^1)^{50} + (3^2 \times 2)^{50}$

$= 6^{50}(2^{50} + 3^{50})$

$= (5 + 1)^{50}(4^{25} + 9^{25})$

$= (25\lambda + 1)\left[(5 - 1)^{25} + (10 - 1)^{25}\right]$

$= (25\lambda + 1)(25k - 1 + 25\mu - 1)$

$= (25\lambda + 1)(25t + 23)$

$= 25\ell + 23$

so remainder is 23, when $x + y$ is divided by 25.


---

## Q85 · Probability · OK · PDF page 13

A bag contains six balls of different colours. Two balls are drawn in succession with replacement. The probability that both the balls are of the same colour is p. Next four balls are drawn in succession with replacement and the probability that exactly three balls are of the same colour is q. If $p : q = m : n$, where m and n are co-prime, then $m + n$ is equal to \_\_\_\_\_\_ .


**Answer:** 14 (± 0)

**Solution:**

$p = \frac{{}^6C_1}{6 \times 6} = \frac{1}{6}$

$q = \frac{{}^6C_1 \times {}^5C_1 \times 4}{6 \times 6 \times 6 \times 6} = \frac{5}{54}$

$\therefore p : q = 9 : 5 \Rightarrow m + n = 14$


---

## Q86 · Integrals · OK · PDF page 13

If $\int \sqrt{\sec 2x - 1}\,dx = \alpha \log_e\left|\cos 2x + \beta + \sqrt{\cos 2x\left(1 + \cos\frac{1}{\beta}x\right)}\right|$ + constant, then $\beta - \alpha$ is equal to \_\_\_\_\_\_ .


**Answer:** 1 (± 0)

**Solution:**

$\int \sqrt{\sec 2x - 1}\,dx = \int \sqrt{\frac{1 - \cos 2x}{\cos 2x}}\,dx = \sqrt{2}\int \frac{\sin x}{\sqrt{2\cos^2 x - 1}}\,dx$

put $\cos x = t \Rightarrow -\sin x\,dx = dt$

$= -\sqrt{2}\int \frac{dt}{\sqrt{2t^2 - 1}} = -\ln\left|\sqrt{2}\cos x + \sqrt{\cos 2x}\right| + c = -\frac{1}{2}\ln\left|\cos 2x + \frac{1}{2} + \sqrt{\cos 2x} \cdot \sqrt{1 + \cos 2x}\right| + c$

$\because \beta = \frac{1}{2}, \alpha = -\frac{1}{2} \Rightarrow \beta - \alpha = 1$


---

## Q87 · Permutations and Combinations · OK · PDF page 13

The number of seven digits odd numbers, that can be formed using all the seven digits 1, 2, 2, 2, 3, 3, 5 is \_\_\_\_\_\_ .


**Answer:** 240 (± 0)

**Solution:**

Last digit 1 : $\frac{6!}{3!\,2!} = 60$

Last digit 3 : $\frac{6!}{3!} = 120$

Last digit 5 : $\frac{6!}{3!\,2!} = 60$

Total $= 60 + 120 + 60 = 240$


---

## Q88 · Relations and Functions · OK · PDF page 14

Let $A = \lbrace 1, 2, 3, 5, 8, 9 \rbrace$. Then the number of possible functions $f : A \rightarrow A$ such that $f(m \cdot n) = f(m) \cdot f(n)$ for every $m, n \in A$ with $m \cdot n \in A$ is equal to \_\_\_\_\_\_ .


**Answer:** 432 (± 0)

**Solution:**

$f(1) = 1$

$f(9) = f(3) \times f(3)$

$\Rightarrow f(3) = 1$ or $3$

Total number of such functions $= 1 \times 6 \times 2 \times 6 \times 6 \times 1 = 432$


---

## Q89 · Application of Integrals · OK · PDF page 14

Let A be the area of the region $\lbrace(x, y) : y \ge x^2, y \ge (1 - x)^2, y \le 2x(1 - x)\rbrace$. Then 540 A is equal to \_\_\_\_\_\_ .


**Answer:** 25 (± 0)

**Solution:**

<img src="images/jeemain-2023-01-30-s2-mat-q89/1.png" alt="Parabolas y = x^2, y = (1 - x)^2 and y = 2x(1 - x), with the region between them from x = 1/3 to x = 2/3 shaded">

$A = 2\int_{1/3}^{1/2} \left(2x - 2x^2 - (1 - x)^2\right)dx$

$= 2\left[2x^2 - x^3 - x\right]_{1/3}^{1/2}$

So $A = \frac{5}{108} \Rightarrow 540A = \frac{5}{108} \times 540 = 25$


---

## Q90 · Complex Numbers and Quadratic Equations · OK · PDF page 14

If the value of real number $a \gt 0$ for which $x^2 - 5ax + 1 = 0$ and $x^2 - ax - 5 = 0$ have a common real root is $\frac{3}{\sqrt{2\beta}}$ then $\beta$ is equal to \_\_\_\_\_\_ .


**Answer:** 13 (± 0)

**Solution:**

Let $\alpha$ be the common root

So $\alpha^2 - 5a\alpha + 1 = 0$

$\alpha^2 - a\alpha - 5 = 0$

$\Rightarrow \frac{\alpha^2}{26a} = \frac{\alpha}{6} = \frac{1}{4a}$

$\Rightarrow \alpha^2 = \frac{13}{2} \Rightarrow \alpha = \sqrt{\frac{13}{2}} \Rightarrow a = \frac{3}{2\alpha} = \frac{3}{\sqrt{2\beta}}$

$\Rightarrow \beta = 13$
