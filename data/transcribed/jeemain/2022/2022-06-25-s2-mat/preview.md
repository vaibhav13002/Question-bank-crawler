# 25 Jun 2022 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-06-25-s2/resonance_Mathematics.pdf`


---

## Q1 · Sets · OK · PDF page 2

Let $A = \{x \in \mathbb{R} : |x + 1| \lt 2\}$ and $B = \{x \in \mathbb{R} : |x - 1| \ge 2\}$. Then which one the following statements is <b>NOT</b> true?

- **(A)** $A - B = (-1, 1)$
- **(B)** $B - A = \mathbb{R} - (-3, 1)$ ✅
- **(C)** $A \cap B = (-3, -1]$
- **(D)** $A \cup B = \mathbb{R} - [1, 3)$

**Answer:** B

**Solution:**

$|x + 1| \lt 2 \Rightarrow -2 \lt x + 1 \lt 2 \Rightarrow x \in (-3, 1) = A$

$|x - 1| \ge 2 \Rightarrow x - 1 \le -2 \cup x - 1 \ge 2$

$\Rightarrow x \le -1 \cup x \ge 3 \Rightarrow x \in (-\infty, -1] \cup [3, \infty)$

$A = (-3, 1)$, $B = (-\infty, -1] \cup [3, \infty)$

$A' = (-\infty, -3] \cup [1, \infty)$, $B' = (-1, 3)$

$A - B = A \cap B' = (-1, 1)$

$B - A = A' \cap B = (-\infty, -3] \cup [3, \infty)$

$A \cup B = (-\infty, 1) \cup [3, \infty)$

$A \cap B = (-3, -1]$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

Let $a, b \in \mathbb{R}$ be such that the equation $ax^2 - 2bx + 15 = 0$ has a repeated root $\alpha$. If $\alpha$ and $\beta$ are the roots of the equation $x^2 - 2bx + 21 = 0$, then $\alpha^2 + \beta^2$ is equal to:

- **(A)** 37
- **(B)** 58 ✅
- **(C)** 68
- **(D)** 92

**Answer:** B

**Solution:**

Equation $ax^2 - 2bx + 15 = 0$ has roots $\alpha, \alpha$

Sum of roots: $\alpha + \alpha = \frac{2b}{a} \Rightarrow \alpha = b/a$

Product of roots: $\alpha \cdot \alpha = \frac{15}{a} \Rightarrow a = \frac{15}{\alpha^2}$

Since roots are repeated $\Rightarrow D = 0$

$\Rightarrow 4b^2 - 4a \cdot 15 = 0 \Rightarrow b^2 = 15a = \frac{15^2}{\alpha^2} \Rightarrow b = \pm\frac{15}{\alpha}$

Equation $x^2 - 2bx + 21 = 0$ has roots $\alpha, \beta$

Sum of roots: $\alpha + \beta = 2b$

Product of roots: $\alpha\beta = 21$

$\alpha + \frac{21}{\alpha} = 2\left(\frac{15}{\alpha}\right) \Rightarrow \alpha^2 = 9 \Rightarrow \alpha = \pm 3$

$\Rightarrow \beta = \pm 7$

The value of $\alpha^2 + \beta^2 = 9 + 49 = 58$


---

## Q3 · Complex Numbers and Quadratic Equations · OK · PDF page 3

Let $z_1$ and $z_2$ be two complex numbers such that $\overline{z_1} = i\overline{z_2}$ and $\arg\left(\frac{z_1}{\overline{z_2}}\right) = \pi$. Then

- **(A)** $\arg z_2 = \frac{\pi}{4}$
- **(B)** $\arg z_2 = -\frac{3\pi}{4}$
- **(C)** $\arg z_1 = \frac{\pi}{4}$ ✅
- **(D)** $\arg z_1 = -\frac{3\pi}{4}$

**Answer:** C

**Solution:**

$\arg\left(\frac{z_1}{\overline{z_2}}\right) = \pi \Rightarrow \arg z_1 - \arg \overline{z_2} = \pi$

$\Rightarrow \arg z_1 + \arg z_2 = \pi$ .......(1)

$\because\ \overline{z_1} = i\overline{z_2} \Rightarrow z_1 = -iz_2$

$\Rightarrow \arg z_1 = \arg(-iz_2)$

$\Rightarrow \arg z_1 = \arg(-i) + \arg z_2$

$\Rightarrow \arg z_1 - \arg z_2 = -\frac{\pi}{2}$ .......(2)

from (1) and (2): $\arg z_1 = \frac{\pi}{4}$ and $\arg z_2 = \frac{3\pi}{4}$


---

## Q4 · Determinants · OK · PDF page 3

The system of equations

$\begin{aligned}-kx + 3y - 14z &= 25\\ -15x + 4y - kz &= 3\\ -4x + y + 3z &= 4\end{aligned}$

is consistent for all $k$ in the set

- **(A)** $\mathbb{R}$
- **(B)** $\mathbb{R} - \{-11, 13\}$
- **(C)** $\mathbb{R} - \{13\}$
- **(D)** $\mathbb{R} - \{-11, 11\}$ ✅

**Answer:** D

**Solution:**

$\begin{vmatrix} -k & 3 & -14 \\ -15 & 4 & -k \\ -4 & 1 & 3 \end{vmatrix} \ne 0$

$-k^2 + 121 \ne 0 \Rightarrow k \ne \pm 11$

$\mathbb{R} - \{-11, 11\}$


---

## Q5 · Limits and Derivatives · OK · PDF page 4

$\displaystyle\lim_{x \to \frac{\pi}{2}} \left(\tan^2 x\left(\left(2\sin^2 x + 3\sin x + 4\right)^{\frac{1}{2}} - \left(\sin^2 x + 6\sin x + 2\right)^{\frac{1}{2}}\right)\right)$ is equal to

- **(A)** $\frac{1}{12}$ ✅
- **(B)** $-\frac{1}{18}$
- **(C)** $-\frac{1}{12}$
- **(D)** $\frac{1}{6}$

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q6 · Application of Integrals · OK · PDF page 4

The area of the region enclosed between the parabolas $y^2 = 2x - 1$ and $y^2 = 4x - 3$ is

- **(A)** $\frac{1}{3}$ ✅
- **(B)** $\frac{1}{6}$
- **(C)** $\frac{2}{3}$
- **(D)** $\frac{3}{4}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2022-06-25-s2-mat-q6/1.png" alt="Parabolas y squared = 2(x - 1/2) and y squared = 4(x - 3/4), both opening to the right with vertices at 1/2 and 3/4 on the x-axis; they meet at x = 1, y = +1 and y = -1, and the region between them is shaded">

When $y^2 = 2x - 1$ and $y^2 = 4x - 3$

$4x - 3 = 2x - 1$

$x = 1,\ y = \pm 1$

Points of intersection are $(1, 1), (1, -1)$

Required area $= \int_{-1}^{1}(x_1 - x_2)\,dy = \int_{-1}^{1}\left(\frac{y^2 + 3}{4} - \frac{y^2 + 1}{2}\right)dy = \int_{-1}^{1}\left(\frac{-y^2 + 1}{4}\right)dy$

$= \frac{1}{4}\left(\frac{-y^3}{3} + y\right)_{-1}^{1} = \frac{1}{4}\left(\left(1 - \frac{1}{3}\right) - \left(\frac{1}{3} - 1\right)\right) = \frac{1}{3}$


---

## Q7 · Binomial Theorem · OK · PDF page 5

The coefficient of $x^{101}$ in the expression

$(5 + x)^{500} + x(5 + x)^{499} + x^2(5 + x)^{498} + \ldots + x^{500}$, $x \gt 0$, is

- **(A)** ${}^{501}C_{101}\,(5)^{399}$ ✅
- **(B)** ${}^{501}C_{101}\,(5)^{400}$
- **(C)** ${}^{501}C_{100}\,(5)^{400}$
- **(D)** ${}^{500}C_{101}\,(5)^{399}$

**Answer:** A

**Solution:**

$(5 + x)^{500}\,\dfrac{1 - \left(\frac{x}{5 + x}\right)^{501}}{1 - \frac{x}{5 + x}}$

$= (5 + x)^{501}\,\dfrac{1 - \frac{x^{501}}{(5 + x)^{501}}}{5}$

$= \frac{1}{5}\left[(5 + x)^{501} - x^{501}\right]$

coefficient of $x^{101}$ is $\frac{1}{5} \times {}^{501}C_{101}\,5^{400} = {}^{501}C_{101}\,5^{399}$


---

## Q8 · Sequences and Series · OK · PDF page 5

The sum $1 + 2 \cdot 3 + 3 \cdot 3^2 + \ldots + 10 \cdot 3^9$ is equal to :

- **(A)** $\frac{2 \cdot 3^{12} + 10}{4}$
- **(B)** $\frac{19 \cdot 3^{10} + 1}{4}$ ✅
- **(C)** $5 \cdot 3^{10} - 2$
- **(D)** $\frac{9 \cdot 3^{10} + 1}{2}$

**Answer:** B

**Solution:**

$S_n = 1 + 2 \cdot 3^1 + 3 \cdot 3^2 + 4 \cdot 3^3 + \ldots + 10 \cdot 3^9$

$3S_n = \qquad\ 1 \cdot 3^1 + 2 \cdot 3^2 + 3 \cdot 3^3 + \ldots + 9 \cdot 3^9 + 10 \cdot 3^{10}$

$-2S_n = 1 + 3 + 3^2 + \ldots + 3^9 - 10 \cdot 3^{10}$

$= \frac{1(3^{10} - 1)}{3 - 1} - 10 \cdot 3^{10}$

$= \frac{1}{2} \cdot 3^{10} - \frac{1}{2} - 3^{10} \cdot 10$

$-2S_n = -\frac{1}{2} - \frac{19}{2} \cdot 3^{10}$

$S_n = \frac{19}{4} \cdot 3^{10} + \frac{1}{4}$


---

## Q9 · Three Dimensional Geometry · OK · PDF page 6

Let $P$ be the plane passing through the intersection of the planes $\vec{r} \cdot (\hat{i} + 3\hat{j} - \hat{k}) = 5$ and $\vec{r} \cdot (2\hat{i} - \hat{j} + \hat{k}) = 3$, and the point $(2, 1, -2)$. Let the position vectors of the points $X$ and $Y$ be $\hat{i} - 2\hat{j} + 4\hat{k}$ and $5\hat{i} - \hat{j} + 2\hat{k}$ respectively. Then the points

- **(A)** $X$ and $X + Y$ are on the same side of $P$
- **(B)** $Y$ and $Y - X$ are on the opposite sides of $P$
- **(C)** $X$ and $Y$ are on the opposite sides of $P$ ✅
- **(D)** $X + Y$ and $X - Y$ are on the same side of $P$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q10 · Conic Sections · OK · PDF page 6

A circle touches both the y-axis and the line $x + y = 0$. Then the locus of its center is

- **(A)** $y = \sqrt{2}x$
- **(B)** $x = \sqrt{2}y$
- **(C)** $y^2 - x^2 = 2xy$
- **(D)** $x^2 - y^2 = 2xy$ ✅

**Answer:** D

> ⚠️ The printed working uses the line $x - y = 0$ and ends at $x^2 + 2xy - y^2 = 0$, which is not an option. For the question's line $x + y = 0$ the same steps give $h^2 - 2hk - k^2 = 0$, i.e. $x^2 - y^2 = 2xy$, option D (the key).

**Solution:**

Let centre of circle be $C(h, k)$

$\because$ circle touches y-axis $\Rightarrow$ radius $= |h|$

$\because$ circle touches $x - y = 0$

$\Rightarrow \frac{|h - k|}{\sqrt{2}} = |h|$

$\Rightarrow (h - k)^2 = 2h^2$

$\Rightarrow h^2 + k^2 - 2hk = 2h^2$

$\Rightarrow h^2 + 2hk - k^2 = 0$

locus of $(h, k) \rightarrow x^2 + 2xy - y^2 = 0$


---

## Q11 · Application of Derivatives · OK · PDF page 7

Water is being filled at the rate of $1\ \text{cm}^3/\text{sec}$ in a right circular conical vessel (vertex downwards) of height 35 cm and diameter 14 cm. When the height of the water level is 10 cm, the rate (in $\text{cm}^2/\text{sec}$) at which the wet conical surface area of the vessel increases is

- **(A)** 5
- **(B)** $\frac{\sqrt{21}}{5}$
- **(C)** $\frac{\sqrt{26}}{5}$ ✅
- **(D)** $\frac{\sqrt{26}}{10}$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q12 · Integrals · OK · PDF page 7

If $b_n = \int_0^{\frac{\pi}{2}} \frac{\cos^2 nx}{\sin x}\,dx$, $n \in \mathbb{N}$, then

- **(A)** $b_3 - b_2,\ b_4 - b_3,\ b_5 - b_4$ are in an A.P. with common difference $-2$
- **(B)** $\frac{1}{b_3 - b_2},\ \frac{1}{b_4 - b_3},\ \frac{1}{b_5 - b_4}$ are in an A.P. with common difference 2
- **(C)** $b_3 - b_2,\ b_4 - b_3,\ b_5 - b_4$ are in a G.P.
- **(D)** $\frac{1}{b_3 - b_2},\ \frac{1}{b_4 - b_3},\ \frac{1}{b_5 - b_4}$ are in an A.P. with common difference $-2$ ✅

**Answer:** D

**Solution:**

$b_n - b_{n-1} = \int_0^{\frac{\pi}{2}} \frac{\cos^2 nx - \cos^2(n - 1)x}{\sin x}\,dx = \int_0^{\frac{\pi}{2}} \frac{\sin(2n - 1)x\,\sin(-x)}{\sin x}\,dx$

$= -\int_0^{\frac{\pi}{2}} \sin(2n - 1)x\,dx = \frac{1}{2n - 1}\left[\cos(2n - 1)x\right]_0^{\frac{\pi}{2}} = -\frac{1}{2n - 1}$

$b_n - b_{n-1} = -\frac{1}{2n - 1}$

$\frac{1}{b_n - b_{n-1}} = -(2n - 1)$

$\frac{1}{b_3 - b_2} = -5,\quad \frac{1}{b_4 - b_3} = -7,\quad \frac{1}{b_5 - b_4} = -9$

common difference $= -2$


---

## Q13 · Differential Equations · OK · PDF page 8

If $y = y(x)$ is the solution of the differential equation $2x^2\frac{dy}{dx} - 2xy + 3y^2 = 0$ such that $y(e) = \frac{e}{3}$, then $y(1)$ is equal to

- **(A)** $\frac{1}{3}$
- **(B)** $\frac{2}{3}$ ✅
- **(C)** $\frac{3}{2}$
- **(D)** 3

**Answer:** B

**Solution:**

$2x^2\frac{dy}{dx} - 2xy + 3y^2 = 0$

$\frac{1}{y^2}\frac{dy}{dx} - \frac{1}{xy} + \frac{3}{2x^2} = 0$

Let $\frac{1}{y} = t$

Differentiating: $-\frac{1}{y^2}\frac{dy}{dx} = \frac{dt}{dx}$

$-\frac{dt}{dx} - \frac{1}{x}t + \frac{3}{2x^2} = 0$

$\frac{dt}{dx} + \frac{1}{x}t = \frac{3}{2x^2}$

I.F. $= e^{\int \frac{1}{x}dx} = x$

$x \cdot t = \int x \cdot \frac{3}{2x^2}\,dx$

$x \cdot t = \frac{3}{2}\ln x + c$

$\frac{x}{y} = \frac{3}{2}\ln x + c$

$x = e,\ y = e/3$

$\frac{e}{e/3} = \frac{3}{2} \cdot 1 + c \Rightarrow c = \frac{3}{2}$

$\frac{x}{y} = \frac{3}{2}\ln x + \frac{3}{2}$

$\Rightarrow x = 1$

$\Rightarrow \frac{1}{y} = \frac{3}{2}$

$y = 2/3$


---

## Q14 · Application of Derivatives · OK · PDF page 9

If the angle made by the tangent at the point $(x_0, y_0)$ on the curve $x = 12(t + \sin t\cos t)$, $y = 12(1 + \sin t)^2$, $0 \lt t \lt \frac{\pi}{2}$, with the positive x-axis is $\frac{\pi}{3}$, then $y_0$ is equal to:

- **(A)** $6(3 + 2\sqrt{2})$
- **(B)** $3(7 + 4\sqrt{3})$
- **(C)** 27 ✅
- **(D)** 48

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q15 · Trigonometric Functions · OK · PDF page 9

The value of $2\sin(12^\circ) - \sin(72^\circ)$ is :

- **(A)** $\frac{\sqrt{5}(1 - \sqrt{3})}{4}$
- **(B)** $\frac{1 - \sqrt{5}}{8}$
- **(C)** $\frac{\sqrt{3}(1 - \sqrt{5})}{2}$
- **(D)** $\frac{\sqrt{3}(1 - \sqrt{5})}{4}$ ✅

**Answer:** D

**Solution:**

$2(\sin(72^\circ - 60^\circ)) - \sin 72^\circ$

$= 2\left(\sin 72^\circ \cdot \frac{1}{2} - \cos 72^\circ \cdot \frac{\sqrt{3}}{2}\right) - \sin 72^\circ$

$= -\sqrt{3}\cos(72^\circ)$

$= -\sqrt{3}\sin(18^\circ) = -\sqrt{3}\left(\frac{\sqrt{5} - 1}{4}\right) = \sqrt{3}\left(\frac{1 - \sqrt{5}}{4}\right)$


---

## Q16 · Probability · OK · PDF page 10

A biased die is marked with numbers 2, 4, 8, 16, 32, 32 on its faces and the probability of getting a face with mark $n$ is $\frac{1}{n}$. If the die is thrown thrice, then the probability, that the sum of the numbers obtained is 48, is :

- **(A)** $\frac{7}{2^{11}}$
- **(B)** $\frac{7}{2^{12}}$
- **(C)** $\frac{3}{2^{10}}$
- **(D)** $\frac{13}{2^{12}}$ ✅

**Answer:** D

> ⚠️ The printed working gave the number 32 probability 1/32 and ended at 7/2^12 (option B). The face 32 appears twice, each with probability 1/32, so P(32) = 1/16 and the probability is 1/2^12 + 3/2^10 = 13/2^12, option D as both keys say; the last step has been corrected.

**Solution:**

Given $P(n) = \frac{1}{n}$

Favourable cases $(16, 16, 16), (32, 8, 8), (8, 32, 8), (8, 8, 32)$

Each face marked 32 has probability $\frac{1}{32}$ (the six probabilities $\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \frac{1}{32} + \frac{1}{32}$ add up to 1), so $P(32) = \frac{2}{32} = \frac{1}{16}$

$\text{Prob} = \left(\frac{1}{16} \times \frac{1}{16} \times \frac{1}{16}\right) + 3 \times \left(\frac{1}{8} \times \frac{1}{8} \times \frac{1}{16}\right) = \frac{1}{2^{12}} + \frac{3}{2^{10}} = \frac{13}{2^{12}}$


---

## Q17 · Sets · OK · PDF page 10

The negation of the Boolean expression $((\sim q) \wedge p) \Rightarrow ((\sim p) \vee q)$ is logically equivalent to :

- **(A)** $p \Rightarrow q$
- **(B)** $q \Rightarrow p$
- **(C)** $\sim(p \Rightarrow q)$ ✅
- **(D)** $\sim(q \Rightarrow p)$

**Answer:** C

> ⚠️ The printed working has $(p \vee \sim q)$ in the second bracket; the negation of $(\sim p) \vee q$ is $p \wedge \sim q$. The result is the same.

**Solution:**

$(p \wedge \sim q) \wedge (p \vee \sim q)$

$= (p \wedge \sim q)$

$= \sim(p \rightarrow q)$


---

## Q18 · Conic Sections · OK · PDF page 10

If the line $y = 4 + kx$, $k \gt 0$, is the tangent to the parabola $y = x - x^2$ at the point $P$ and $V$ is the vertex of the parabola, then the slope of the line through $P$ and $V$ is:

- **(A)** $\frac{3}{2}$
- **(B)** $\frac{26}{9}$
- **(C)** $\frac{5}{2}$ ✅
- **(D)** $\frac{23}{6}$

**Answer:** C

> ⚠️ The printed working is muddled: it also treats $k = -3$, which the condition $k \gt 0$ rules out, and so lists a second point $P$. Only $k = 5$, $P = (-2, -6)$, slope $\frac{5}{2}$ is valid, matching the key.

**Solution:**

$y = kx + 4$

$y = x - x^2$

$kx + 4 = x - x^2$

$x^2 + (k - 1)x + 4 = 0$ ..............(1)

$(k - 1)^2 - 4 \cdot 4 = 0$

$k - 1 = \pm 4$

if $k = 5$

now put the value of $k = 5$

$5x + 4 = x - x^2$

$x^2 + 4x + 4 = 0$

$(x + 2)^2 = 0$

$x = -2$

$y = -6$

if $k = -3$

now put the value of $k = -3$ in equation (1)

$-3x + 4 = x - x^2$

$x^2 - 4x + 4 = 0$

$x = 2,\ y = -2$

then the point of $P$ is $(2, -2)$ and $(-2, -6)$

and vertex of parabola $O = y - \frac{1}{4} = -\frac{1}{4} + x - x^2$

$y - \frac{1}{4} = -\left(x - \frac{1}{2}\right)^2$

point $P$ is $(2, -2)$

slope of $OP = \frac{-2 - \frac{1}{4}}{2 - \frac{1}{2}} = -\frac{9}{3 \times 2} = -\frac{3}{2}$

point $P$ is $(-2, -6)$, slope of $OP = \frac{-6 - \frac{1}{4}}{-2 - \frac{1}{2}} = \frac{5}{2}$


---

## Q19 · Inverse Trigonometric Functions · OK · PDF page 11

The value of $\tan^{-1}\left(\dfrac{\cos\left(\frac{15\pi}{4}\right) - 1}{\sin\left(\frac{\pi}{4}\right)}\right)$ is equal to :

- **(A)** $-\frac{\pi}{4}$
- **(B)** $-\frac{\pi}{8}$ ✅
- **(C)** $-\frac{5\pi}{12}$
- **(D)** $-\frac{4\pi}{9}$

**Answer:** B

**Solution:**

$\tan^{-1}\left(\dfrac{\frac{1}{\sqrt{2}} - 1}{\frac{1}{\sqrt{2}}}\right) = \tan^{-1}(1 - \sqrt{2}) = -\tan^{-1}(\sqrt{2} - 1) = -\frac{\pi}{8}$


---

## Q20 · Conic Sections · OK · PDF page 11

The line $y = x + 1$ meets the ellipse $\frac{x^2}{4} + \frac{y^2}{2} = 1$ at two points $P$ and $Q$. If $r$ is the radius of the circle with $PQ$ as diameter then $(3r)^2$ is equal to :

- **(A)** 20 ✅
- **(B)** 12
- **(C)** 11
- **(D)** 8

**Answer:** A

**Solution:**

$\frac{x^2}{4} + \frac{(x + 1)^2}{2} = 1$

$x^2 + 2(x + 1)^2 = 4$

$3x^2 + 4x - 2 = 0$

$(x_1 - x_2) = \sqrt{(x_1 + x_2)^2 - 4x_1x_2}$

$= \sqrt{\frac{16}{9} + \frac{8}{3}}$

$= \sqrt{\frac{40}{9}}$

also $(y_1 - y_2) = |x_1 - x_2| = \sqrt{\frac{40}{9}}$

radius $= \frac{1}{2}\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}$

$= \frac{1}{2}\sqrt{2 \times \frac{40}{9}}$

$= \frac{1}{2}\frac{\sqrt{80}}{3}$

$r = \frac{\sqrt{80}}{6}$

$(3r)^2 = 9r^2 = 9 \times \frac{80}{36} = 20$


---

## Q21 · Matrices · OK · PDF page 12

Let $A = \begin{pmatrix} 2 & -2 \\ 1 & -1 \end{pmatrix}$ and $B = \begin{pmatrix} -1 & 2 \\ -1 & 2 \end{pmatrix}$. Then the number of elements in the set $\{(n, m) : n, m \in \{1, 2, \ldots, 10\}$ and $nA^n + mB^m = I\}$ is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

*No solution in the source.*


---

## Q22 · Continuity and Differentiability · OK · PDF page 12

Let $f(x) = [2x^2 + 1]$ and $g(x) = \begin{cases} 2x - 3, & x \lt 0 \\ 2x + 3, & x \ge 0 \end{cases}$, where $[t]$ is the greatest integer $\le t$. Then, in the open interval $(-1, 1)$, the number of points where $f \circ g$ is discontinuous is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 62 (± 0)

**Solution:**

*No solution in the source.*


---

## Q23 · Integrals · OK · PDF page 13

The value of $b \gt 3$ for which $12\int_3^b \frac{1}{(x^2 - 1)(x^2 - 4)}\,dx = \log_e\left(\frac{49}{40}\right)$, is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

*No solution in the source.*


---

## Q24 · Binomial Theorem · OK · PDF page 13

If the sum of the co-efficients of all the positive even powers of $x$ in the binomial expansion of $\left(2x^3 + \frac{3}{x}\right)^{10}$ is $5^{10} - \beta \cdot 3^9$, then $\beta$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 83 (± 0)

**Solution:**

*No solution in the source.*


---

## Q25 · Statistics · OK · PDF page 13

If the mean deviation about the mean of the numbers $1, 2, 3, \ldots, n$, where $n$ is odd, is $\frac{5(n + 1)}{n}$, then $n$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 21 (± 0)

**Solution:**

$\bar{x} = \frac{1 + 2 + 3 + \ldots + n}{n} = \frac{\frac{n(n + 1)}{2}}{n} = \frac{n + 1}{2}$ (which is middle term)

M.D. $= \frac{\Sigma|x_i - \bar{x}|}{n} = \frac{5(n + 1)}{n}$

$\Rightarrow \frac{2\left(1 + 2 + 3 + \ldots + \frac{n - 1}{2}\right)}{n} = \frac{5(n + 1)}{n}$

$\Rightarrow \frac{2 \cdot \frac{\left(\frac{n - 1}{2}\right)\left(\frac{n - 1}{2} + 1\right)}{2}}{n} = \frac{5(n + 1)}{n}$

$\Rightarrow \frac{(n - 1)(n + 1)}{4n} = \frac{5(n + 1)}{n}$

$n = 21$


---

## Q26 · Vector Algebra · OK · PDF page 13

Let $\vec{b} = \hat{i} + \hat{j} + \lambda\hat{k}$, $\lambda \in \mathbb{R}$. If $\vec{a}$ is a vector such that $\vec{a} \times \vec{b} = 13\hat{i} - \hat{j} - 4\hat{k}$ and $\vec{a} \cdot \vec{b} + 21 = 0$, then $(\vec{b} - \vec{a}) \cdot (\hat{k} - \hat{j}) + (\vec{b} + \vec{a}) \cdot (\hat{i} - \hat{k})$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 14 (± 0)

**Solution:**

*No solution in the source.*


---

## Q27 · Permutations and Combinations · OK · PDF page 14

The total number of three-digit numbers, with one digit repeated exactly two times, is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 243 (± 0)

**Solution:**

*No solution in the source.*


---

## Q28 · Application of Derivatives · OK · PDF page 14

Let $f(x) = |(x - 1)(x^2 - 2x - 3)| + x - 3$, $x \in \mathbb{R}$. If $m$ and $M$ are respectively the number of points of local minimum and local maximum of $f$ in the interval $(0, 4)$, then $m + M$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

*No solution in the source.*


---

## Q29 · Conic Sections · OK · PDF page 14

Let the eccentricity of the hyperbola $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ be $\frac{5}{4}$. If the equation of the normal at the point $\left(\frac{8}{\sqrt{5}}, \frac{12}{5}\right)$ on the hyperbola is $8\sqrt{5}x + \beta y = \lambda$, then $\lambda - \beta$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 85 (± 0)

**Solution:**

*No solution in the source.*


---

## Q30 · Three Dimensional Geometry · OK · PDF page 14

Let $l_1$ be the line in xy-plane with x and y intercepts $\frac{1}{8}$ and $\frac{1}{4\sqrt{2}}$ respectively, and $l_2$ be the line in zx-plane with x and z intercepts $-\frac{1}{8}$ and $-\frac{1}{6\sqrt{3}}$ respectively. If $d$ is the shortest distance between the line $l_1$ and $l_2$, then $d^{-2}$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 51 (± 0)

**Solution:**

*No solution in the source.*
