# 27 Aug 2021 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-08-27-s2/resonance_Mathematics_v2.pdf`


---

## Q1 · Integrals · OK · PDF page 2

The value of the integral $\int_0^1 \frac{\sqrt{x}\,dx}{(1 + x)(1 + 3x)(3 + x)}$ is:

- **(A)** $\frac{\pi}{4}\left(1 - \frac{\sqrt{3}}{2}\right)$
- **(B)** $\frac{\pi}{8}\left(1 - \frac{\sqrt{3}}{6}\right)$
- **(C)** $\frac{\pi}{8}\left(1 - \frac{\sqrt{3}}{2}\right)$ ✅
- **(D)** $\frac{\pi}{4}\left(1 - \frac{\sqrt{3}}{6}\right)$

**Answer:** C

**Solution:**

Let $\sqrt{x} = t$

$= \int_0^1 \frac{2t^2\,dt}{(t^2 + 1)(3t^2 + 1)(t^2 + 3)} = \int_0^1 \frac{\left((3t^2 + 1) - (t^2 + 1)\right)dt}{(t^2 + 1)(3t^2 + 1)(t^2 + 3)} =$

$= \int_0^1 \left(\frac{1}{(t^2 + 3)(t^2 + 1)} - \frac{1}{(t^2 + 3)(3t^2 + 1)}\right)dt$

$= \int_0^1 \left(\frac{dt}{2(t^2 + 1)} - \frac{1}{8}\frac{3\,dt}{(3t^2 + 1)} - \frac{3}{8}\frac{dt}{(t^2 + 3)}\right)$

$= \left(\frac{1}{2}\tan^{-1}t - \frac{3\sqrt{3}}{8 \times 3}\tan^{-1}\sqrt{3}t - \frac{3}{8\sqrt{3}}\tan^{-1}\frac{t}{\sqrt{3}}\right)_0^1$

$= \frac{\pi}{8} - \frac{\sqrt{3}}{8} \times \frac{\pi}{3} - \frac{\sqrt{3}}{8}\frac{\pi}{6} = \frac{\pi}{8} - \frac{\sqrt{3}\pi}{16}$


---

## Q2 · Sets · OK · PDF page 2

The Boolean expression $(p \wedge q) \Rightarrow ((r \wedge q) \wedge p)$ is equivalent to:

- **(A)** $(p \wedge r) \Rightarrow (p \wedge q)$
- **(B)** $(q \wedge r) \Rightarrow (p \wedge q)$
- **(C)** $(p \wedge q) \Rightarrow (r \wedge q)$ ✅
- **(D)** $(p \wedge q) \Rightarrow (r \vee q)$

**Answer:** C

**Solution:**

$(p \wedge q) \Rightarrow ((r \wedge q) \wedge p) \equiv (p \wedge q) \Rightarrow (r \wedge (p \wedge q))$ ......(i)

Case I: when $p \wedge q = T$ and $r = F$

Statement-(i) is false as well as (3) is also false

option (1), option (2) are True so given expression is not equivalent to option (1), option (2)

option (4) may be true if we consider $q = T$ $\therefore$ option (4) is also not equivalent to option (1)

Case II: $p \wedge q =$ False

then statement (i) is true as well as option (3) is true.

by both cases we can say option (3) is equivalent to given statement (1)


---

## Q3 · Application of Derivatives · OK · PDF page 3

A box open from top is made from a rectangular sheet dimension $a \times b$ by cutting squares each of side x from each of the four corners and folding up the flaps. If the volume of the box is maximum, then x is equal to:

- **(A)** $\frac{a + b + \sqrt{a^2 + b^2 - ab}}{6}$
- **(B)** $\frac{a + b - \sqrt{a^2 + b^2 - ab}}{12}$
- **(C)** $\frac{a + b - \sqrt{a^2 + b^2 - ab}}{6}$ ✅
- **(D)** $\frac{a + b - \sqrt{a^2 + b^2 + ab}}{6}$

**Answer:** C

**Solution:**

$v(x) = (a - 2x)(b - 2x)x$

$v'(x) = 12x^2 - 4(a + b)x + ab = 0$

for max $x = \frac{a + b - \sqrt{a^2 + b^2 - ab}}{6}$


---

## Q4 · Inverse Trigonometric Functions · OK · PDF page 3

If $y(x) = \cot^{-1}\left(\frac{\sqrt{1 + \sin x} + \sqrt{1 - \sin x}}{\sqrt{1 + \sin x} - \sqrt{1 - \sin x}}\right),\ x \in \left(\frac{\pi}{2}, \pi\right)$, then $\frac{dy}{dx}$ at $x = \frac{5\pi}{6}$ is:

- **(A)** 0
- **(B)** -1
- **(C)** $\frac{-1}{2}$ ✅
- **(D)** $\frac{1}{2}$

**Answer:** C

**Solution:**

$y(x) = \cot^{-1}\frac{\sqrt{1 + \sin x} + \sqrt{1 - \sin x}}{\sqrt{1 + \sin x} - \sqrt{1 - \sin x}}$

$y(x) = \cot^{-1}\frac{\left|\cos\frac{x}{2} + \sin\frac{x}{2}\right| + \left|\cos\frac{x}{2} - \sin\frac{x}{2}\right|}{\left|\cos\frac{x}{2} + \sin\frac{x}{2}\right| - \left|\cos\frac{x}{2} - \sin\frac{x}{2}\right|}$

$= \cot^{-1}\frac{\cos\frac{x}{2} + \sin\frac{x}{2} + \sin\frac{x}{2} - \cos\frac{x}{2}}{\cos\frac{x}{2} + \sin\frac{x}{2} - \sin\frac{x}{2} + \cos\frac{x}{2}}$ for $x \in \left(\frac{\pi}{2}, \pi\right)$

$= \cot^{-1}\left(\frac{\sin\frac{x}{2}}{\cos\frac{x}{2}}\right) = \cot^{-1}\left(\tan\frac{x}{2}\right)$

$y(x) = \frac{\pi}{2} - \frac{x}{2}$

$y'(x) = -\frac{1}{2}$


---

## Q5 · Limits and Derivatives · OK · PDF page 4

If $\lim_{x \to \infty}\left(\sqrt{x^2 - x + 1} - ax\right) = b$, then the ordered pair $(a, b)$ is :

- **(A)** $\left(1, -\frac{1}{2}\right)$ ✅
- **(B)** $\left(-1, \frac{1}{2}\right)$
- **(C)** $\left(-1, -\frac{1}{2}\right)$
- **(D)** $\left(1, \frac{1}{2}\right)$

**Answer:** A

**Solution:**

$\lim_{x \to \infty}\left(\sqrt{x^2 - x + 1} - ax\right) = b$,

$\Rightarrow \lim_{x \to \infty}\left(\sqrt{x^2 - x + 1} - ax\right) \times \frac{\sqrt{x^2 - x + 1} + ax}{\sqrt{x^2 - x + 1} + ax} = b$

$\Rightarrow \lim_{x \to \infty}\frac{(x^2 - x + 1) - (ax)^2}{\sqrt{x^2 - x + 1} + ax} = b$

$\Rightarrow$ Limit exist only If $a^2 = 1$

$\therefore a = 1, -1$

$\Rightarrow \lim_{x \to \infty}\frac{-x + 1}{\sqrt{x^2 - x + 1} + ax} = b$

$\Rightarrow \lim_{x \to \infty}\frac{-1 + \frac{1}{x}}{\sqrt{1 - \frac{1}{x} + \frac{1}{x^2}} + a} = b$

$\Rightarrow \frac{-1}{1 + a} = b$

But $a \ne -1$,

So $a = 1$

$b = \frac{-1}{2}$

$(a, b) \equiv \left(1, \frac{-1}{2}\right)$


---

## Q6 · Trigonometric Functions · OK · PDF page 4

Two poles AB of length a metres and CD of length $a + b$ ($b \ne a$) metres are erected at the same horizontal level with bases at B and D. If $BD = x$ and $\tan\angle ACB = \frac{1}{2}$, then :

- **(A)** $x^2 + 2(a + 2b)x - b(a + b) = 0$
- **(B)** $x^2 + 2(a + 2b)x + a(a + b) = 0$
- **(C)** $x^2 - 2ax + b(a + b) = 0$ ✅
- **(D)** $x^2 - 2ax + a(a + b) = 0$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-08-27-s2-mat-q6/1.png" alt="Two vertical poles AB and CD stand on the same level ground with bases B and D a distance x apart. AB has length a and the taller pole CD is longer by b; E is the point on CD level with A, so CE = b. The line BC makes angle alpha with the pole AB at B; at C, theta is the angle ACB and alpha is the angle between CB and CE.">

From Diagram $\tan(\theta + \alpha) = \frac{x}{b}$, $\tan\alpha = \frac{x}{a + b}$

$\Rightarrow \frac{\frac{1}{2} + \frac{x}{a + b}}{1 - \frac{1}{2}\cdot\frac{x}{a + b}} = \frac{x}{b} \Rightarrow \frac{a + b + 2x}{2(a + b) - x} = \frac{x}{b}$

$\Rightarrow ab + b^2 + 2bx = 2ax + 2bx - x^2$

$\Rightarrow x^2 - 2ax + ab + b^2 = 0$


---

## Q7 · Relations and Functions · OK · PDF page 5

Let Z be the set of all integers,

$A = \{(x, y) \in Z \times Z : (x - 2)^2 + y^2 \le 4\}$

$B = \{(x, y) \in Z \times Z : x^2 + y^2 \le 4\}$ and

$C = \{(x, y) \in Z \times Z : (x - 2)^2 + (y - 2)^2 \le 4\}$

If the total number of relations from $A \cap B$ to $A \cap C$ is $2^p$, then the value of p is :

- **(A)** 25 ✅
- **(B)** 9
- **(C)** 16
- **(D)** 49

**Answer:** A

**Solution:**

$A = \{(x, y) \in Z \times Z;\ (x - 2)^2 + y^2 \le 4\}$

$B = \{(x, y) \le Z \times Z;\ x^2 + y^2 \le 4\}$

$C = \{(x, y) \in Z \times Z;\ (x - 2)^2 + (y - 2)^2 \le 4\}$

<img src="images/jeemain-2021-08-27-s2-mat-q7/1.png" alt="Two overlapping circles of radius 2 centred at the origin and at (2, 0), drawn on axes. They meet at (1, root 3) above and (1, minus root 3) below the x-axis; the lattice points (1, 1), (1, 0) and (1, -1) lie in the overlap, and the figure is labelled n(A intersection B) = 5.">

Similarly $n(A \cap C) = 5$

Relation from $A \cap B$ to $A \cap C = 2^{5 \times 5} = 2^p \Rightarrow p = 25$


---

## Q8 · Three Dimensional Geometry · OK · PDF page 6

The equation of the plane passing through the line of intersection of the planes $\vec{r}\cdot(\hat{i} + \hat{j} + \hat{k}) = 1$ and $\vec{r}\cdot(2\hat{i} + 3\hat{j} - \hat{k}) + 4 = 0$ and parallel to the x-axis is :

- **(A)** $\vec{r}\cdot(\hat{i} + 3\hat{k}) + 6 = 0$
- **(B)** $\vec{r}\cdot(\hat{i} - 3\hat{k}) + 6 = 0$
- **(C)** $\vec{r}\cdot(\hat{j} - 3\hat{k}) - 6 = 0$
- **(D)** $\vec{r}\cdot(\hat{j} - 3\hat{k}) + 6 = 0$ ✅

**Answer:** D

**Solution:**

Equation of plane

$(1 + 2\lambda)x + (1 + 3\lambda)y + (1 - \lambda)z = 1 - 4\lambda$ .........(1)

Parallel to x-axis

$(1 + 2\lambda)1 + (1 + 3\lambda)0 + (1 - \lambda)0 = 0$

$\lambda = -\frac{1}{2}$

$\left(1 - \frac{3}{2}\right)y + \left(1 + \frac{1}{2}\right)z = 1 + 2$

$3z - y = 6$

$\vec{r}\cdot(\hat{j} - 3\hat{k}) + 6 = 0$


---

## Q9 · Differential Equations · OK · PDF page 6

If the solution curve of the differential equation $(2x - 10y^3)\,dy + y\,dx = 0$, passes through the points $(0, 1)$ and $(2, \beta)$, then $\beta$ is a root of the equation?

- **(A)** $y^5 - 2y - 2 = 0$
- **(B)** $y^5 - y^2 - 1 = 0$ ✅
- **(C)** $2y^5 - y^2 - 2 = 0$
- **(D)** $2y^5 - 2y - 1 = 0$

**Answer:** B

**Solution:**

$(2x - 10y^3)\,dy + y\,dx = 0$

$\Rightarrow \frac{dx}{dy} + \frac{2x}{y} = 10y^2$

$\Rightarrow$ I.F. $= e^{2\int\frac{1}{y}dy} = y^2$

$\Rightarrow x \cdot y^2 = \int 10y^4\,dy$

$\Rightarrow x \cdot y^2 = 2y^5 + c$

$\Rightarrow x = 0 \Rightarrow y = 1$, $c = -2$

$\Rightarrow x \cdot y^2 = 2y^5 - 2$

Passing Through $(2, \beta)$

$\Rightarrow 2 \cdot \beta^2 = 2\beta^5 - 2$

$\Rightarrow \beta^5 - \beta^2 - 1 = 0$

root of the equations

$y^5 - y^2 - 1 = 0$


---

## Q10 · Complex Numbers and Quadratic Equations · OK · PDF page 7

The set of all values of $k \gt -1$, for which the equation $(3x^2 + 4x + 3)^2 - (k + 1)(3x^2 + 4x + 3)(3x^2 + 4x + 2) + k(3x^2 + 4x + 2)^2 = 0$ has real roots, is :

- **(A)** $\left[-\frac{1}{2}, 1\right)$
- **(B)** $\left(1, \frac{5}{2}\right]$ ✅
- **(C)** $\left(\frac{1}{2}, \frac{3}{2}\right] - \{1\}$
- **(D)** $[2, 3)$

**Answer:** B

**Solution:**

Let $t = (3x^2 + 4x + 2)$

$\Rightarrow (t + 1)^2 - (K + 1)(t)(t + 1) + K(t)^2 = 0$

$\Rightarrow t(1 - K) = -1$

$3x^2 + 4x + 2 = t = \frac{1}{K - 1}$

For real roots, $D \ge 0 \Rightarrow \frac{3}{K - 1} \ge 2 \Rightarrow \frac{(2K - 5)}{(K - 1)} \le 0 \Rightarrow K \in \left(1, \frac{5}{2}\right]$


---

## Q11 · Conic Sections · OK · PDF page 7

If two tangents drawn from a point P to the parabola $y^2 = 16(x - 3)$ are at right angles, then the locus of point P is:

- **(A)** $x + 4 = 0$
- **(B)** $x + 2 = 0$
- **(C)** $x + 3 = 0$
- **(D)** $x + 1 = 0$ ✅

**Answer:** D

**Solution:**

Locus is directrix of parabola

$x - 3 + 4 = 0 \Rightarrow x + 1 = 0$


---

## Q12 · Application of Integrals · OK · PDF page 7

The area of the region bounded by the parabola $(y - 2)^2 = (x - 1)$, the tangent to it at the point whose ordinate is 3 and the x-axis is :

- **(A)** 4
- **(B)** 6
- **(C)** 9 ✅
- **(D)** 10

**Answer:** C

> ⚠️ The Hindi version of the question says the ordinate is 4; the English text (3), which the working uses, is followed.

**Solution:**

Given $y = 3 \Rightarrow x = 2 \Rightarrow$ so point is $(2, 3)$

Differentiate given equation w.r.t. x, we get

$2(y - 2)y' = 1$

$y' = \frac{1}{2(y - 2)}$

$y'\big|_{(2, 3)} = \frac{1}{2}$

so equation of tangent is $x - 2y + 4 = 0$

<img src="images/jeemain-2021-08-27-s2-mat-q12/1.png" alt="The parabola (y - 2)^2 = x - 1 opening to the right, with the tangent line through (2, 3) crossing the x-axis at (-4, 0). The parabola meets the x-axis at (5, 0). The region between the tangent line, the parabola and the x-axis, from (-4, 0) to (5, 0) up to the point (2, 3), is shaded with hatching.">

$\text{Area} = \int_0^3 \left[(y - 2)^2 + 1 - (2y - 4)\right]dy$

$\text{Area} = \int_0^3 (y^2 - 6y + 9)\,dy$

$\text{Area} = \left(\frac{y^3}{3} - 3y^2 + 9y\right)_0^3 = 9$ sq. unit


---

## Q13 · Probability · OK · PDF page 8

Each of the persons A and B independently tosses three fair coins. The probability that both of them get the same number of heads is :

- **(A)** $\frac{5}{8}$
- **(B)** $\frac{1}{8}$
- **(C)** $\frac{5}{16}$ ✅
- **(D)** 1

**Answer:** C

**Solution:**

{HHH, TTT, HHT, HTH, THH, HTT, THT, TTH}

$P = P_A(0H)\,P_B(0H) + P_A(1H)\,P_B(1H) + P_A(2H)\,P_B(2H) + P_A(3H)\,P_B(3H)$

$P = \frac{1}{8} \times \frac{1}{8} + \frac{3}{8} \times \frac{3}{8} + \frac{3}{8} \times \frac{3}{8} + \frac{1}{8} \times \frac{1}{8}$

$P = \frac{5}{16}$


---

## Q14 · Inverse Trigonometric Functions · OK · PDF page 9

Let M and m respectively be the maximum and minimum values of the function $f(x) = \tan^{-1}(\sin x + \cos x)$ in $\left[0, \frac{\pi}{2}\right]$. Then the value of $\tan(M - m)$ is equal to :

- **(A)** $2 - \sqrt{3}$
- **(B)** $3 - 2\sqrt{2}$ ✅
- **(C)** $3 + 2\sqrt{2}$
- **(D)** $2 + \sqrt{3}$

**Answer:** B

**Solution:**

$f(x) = \tan^{-1}(\sin x + \cos x)$

$1 \le \sin x + \cos x \le \sqrt{2}$; $x \in \left[0, \frac{\pi}{2}\right]$

$M = \tan^{-1}(\sqrt{2})$, $m = \tan^{-1}(1)$

$M - m = \tan^{-1}\left(\frac{\sqrt{2} - 1}{1 + \sqrt{2}}\right) = \tan^{-1}(3 - 2\sqrt{2})$

$\tan(M - m) = 3 - 2\sqrt{2}$


---

## Q15 · Three Dimensional Geometry · OK · PDF page 9

The angle between the straight lines, whose direction cosines are given by the equations $2l + 2m - n = 0$ and $mn + nl + lm = 0$, is :

- **(A)** $\frac{\pi}{3}$
- **(B)** $\frac{\pi}{2}$ ✅
- **(C)** $\cos^{-1}\left(\frac{8}{9}\right)$
- **(D)** $\pi - \cos^{-1}\left(\frac{4}{9}\right)$

**Answer:** B

**Solution:**

$2l + 2m - n = 0$

$mn + nl + lm = 0$

$lm + n(l + m) = 0$

$lm + 2(l + m)^2 = 0$

$2l^2 + 2m^2 + 5lm = 0$

$2\left(\frac{l}{m}\right)^2 + 2 + 5\left(\frac{l}{m}\right) = 0$

Let $\frac{l}{m} = t$

$2t^2 + 5t + 2 = 0$

$t = -2, -\frac{1}{2}$

(i) $\frac{l}{m} = -2$: $l = -2m$, $n = -2m$, $(-2m, m, -2m)$, $(-2, 1, -2)$

(ii) $\frac{l}{m} = -\frac{1}{2} \Rightarrow m = -2l$, $n = -2l$, $(l, -2l, -2l)$, $(1, -2, -2)$

$\cos\theta = \frac{-2 - 2 + 4}{9} = 0 \Rightarrow \theta = \frac{\pi}{2}$


---

## Q16 · Differential Equations · OK · PDF page 10

A differential equation representing the family of parabolas with axis parallel to y-axis and whose length of latus rectum is the distance of the point $(2, -3)$ from the line $3x + 4y = 5$, is given by :

- **(A)** $11\frac{d^2x}{dy^2} = 10$
- **(B)** $11\frac{d^2y}{dx^2} = 10$ ✅
- **(C)** $10\frac{d^2y}{dx^2} = 11$
- **(D)** $10\frac{d^2x}{dy^2} = 11$

**Answer:** B

**Solution:**

$(x - \alpha)^2 = 4a(y - \beta)$

distance of point $(2, -3)$ from line $3x + 4y = 5$ is

$4a = \left|\frac{6 - 12 - 5}{5}\right|$

$4a = \frac{11}{5}$

$\therefore (x - \alpha)^2 = \frac{11}{5}(y - \beta)$

Differentiate w.r.t. x

$2(x - \alpha) = \frac{11}{5}\frac{dy}{dx}$

$2 = \frac{11}{5}\frac{d^2y}{dx^2}$

$11\frac{d^2y}{dx^2} = 10$


---

## Q17 · Determinants · OK · PDF page 10

Let $[\lambda]$ be the greatest integer less than or equal to $\lambda$. The set of all values of $\lambda$ for which the system of linear equations $x + y + z = 4$, $3x + 2y + 5z = 3$, $9x + 4y + (28 + [\lambda])z = [\lambda]$ has a solution is :

- **(A)** $\mathbb{R}$ ✅
- **(B)** $(-\infty, -9) \cup [-8, \infty)$
- **(C)** $(-\infty, -9) \cup (-9, \infty)$
- **(D)** $[-9, -8)$

**Answer:** A

**Solution:**

$x + y + z = 4$

$3x + 2y + 5z = 3$

$9x + 4y + (28 + [\lambda])z = [\lambda]$

$D = \begin{vmatrix} 1 & 1 & 1 \\ 3 & 2 & 5 \\ 9 & 4 & 28 + [\lambda] \end{vmatrix} = -([\lambda] + 9)$

If $[\lambda] + 9 \ne 0$ then unique solution

If $[\lambda] + 9 = 0$ then $D_1 = D_2 = D_3 = 0$ infinite solutions

So $\lambda \in R$


---

## Q18 · Sequences and Series · OK · PDF page 11

If $0 \lt x \lt 1$ and $y = \frac{1}{2}x^2 + \frac{2}{3}x^3 + \frac{3}{4}x^4 + \ldots$, then the value of $e^{1 + y}$ at $x = \frac{1}{2}$ is :

- **(A)** $\frac{1}{2}e^2$ ✅
- **(B)** 2e
- **(C)** $2e^2$
- **(D)** $\frac{1}{2}\sqrt{e}$

**Answer:** A

**Solution:**

$y = \left(1 - \frac{1}{2}\right)x^2 + \left(1 - \frac{1}{3}\right)x^3 + \left(1 - \frac{1}{4}\right)x^4 + \ldots$

$= (x^2 + x^3 + x^4 + \ldots) - \left(\frac{x^2}{2} + \frac{x^3}{3} + \frac{x^4}{4} + \ldots\right)$

$= \frac{x^2}{1 - x} + x - \left(x + \frac{x^2}{2} + \frac{x^3}{3} + \frac{x^4}{4} + \ldots\right) = \frac{x}{1 - x} + \ln(1 - x)$

Put $x = \frac{1}{2} \Rightarrow y = 1 - \ln 2$    Then $e^{1 + y} = e^{1 + 1 - \ln 2} = \frac{1}{2}e^2$


---

## Q19 · Determinants · OK · PDF page 11

Let $A = \begin{pmatrix} [x + 1] & [x + 2] & [x + 3] \\ [x] & [x + 3] & [x + 3] \\ [x] & [x + 2] & [x + 4] \end{pmatrix}$, where $[t]$ denotes the greatest integer less than or equal to t. If $\det(A) = 192$, then the set of values of x is in the interval:

- **(A)** [62, 63) ✅
- **(B)** [65, 66)
- **(C)** [60, 61)
- **(D)** [68, 69)

**Answer:** A

**Solution:**

$A = \begin{bmatrix} [x + 1] & [x + 2] & [x + 3] \\ [x] & [x + 3] & [x + 3] \\ [x] & [x + 2] & [x + 4] \end{bmatrix}$

$A = \begin{bmatrix} [x] + 1 & [x] + 2 & [x] + 3 \\ [x] & [x] + 3 & [x] + 3 \\ [x] & [x] + 2 & [x] + 4 \end{bmatrix}$

$R_1 \to R_1 - R_3,\ R_2 \to R_2 - R_3$

$A = \begin{vmatrix} 1 & 0 & -1 \\ 0 & 1 & -1 \\ [x] & [x] + 2 & [x] + 4 \end{vmatrix}$

$\det(A) = 1([x] + 4 + [x] + 2) - 1(-[x])$

$= 3[x] + 6$

$\det(A) = 192 = 3[x] + 6$

$3[x] = 186$

$[x] = 62$

$x \in [62, 63)$


---

## Q20 · Straight Lines · OK · PDF page 12

Let $A(a, 0)$, $B(b, 2b + 1)$ and $C(0, b)$, $b \ne 0$, $|b| \ne 1$, be points such that the area of triangle ABC is 1 sq. unit, then the sum of all possible values of a is :

- **(A)** $\frac{-2b}{b + 1}$
- **(B)** $\frac{2b^2}{b + 1}$
- **(C)** $\frac{-2b^2}{b + 1}$ ✅
- **(D)** $\frac{2b}{b + 1}$

**Answer:** C

**Solution:**

$A(a, 0),\ B(b, 2b + 1),\ C(0, b)$

$\text{Area} = \left|\frac{1}{2}\begin{vmatrix} a & 0 & 1 \\ b & 2b + 1 & 1 \\ 0 & b & 1 \end{vmatrix}\right| \Rightarrow \frac{1}{2}\left[a(b + 1) + b^2\right] = \pm 1$

$a = \frac{2 - b^2}{b + 1} = \frac{-2 - b^2}{b + 1}$

Sum of possible values of $a = \frac{-2b^2}{b + 1}$


---

## Q21 · Trigonometric Functions · OK · PDF page 12

Let S be the sum of all solutions (in radians) of the equation $\sin^4\theta + \cos^4\theta - \sin\theta\cos\theta = 0$ in $[0, 4\pi]$, then $\frac{8S}{\pi}$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 56 (± 0)

> ⚠️ The Numerical Value section of the PDF is numbered 1 to 10 again; here it continues as 21 to 30 so that no two questions share a number.

**Solution:**

$\sin^4\theta + \cos^4\theta - \sin\theta\cos\theta = 0$, $\theta \in [0, 4\pi]$

$\Rightarrow 1 - 2\sin^2\theta\cos^2\theta - \sin\theta\cos\theta = 0 \Rightarrow 2 - \sin^2 2\theta - \sin 2\theta = 0$

$\Rightarrow \sin^2 2\theta + \sin 2\theta - 2 = 0 \Rightarrow \sin 2\theta = 1$, $2\theta \in [0, 8\pi]$

$\theta = \frac{\pi}{4}, \frac{5\pi}{4}, \frac{9\pi}{4}, \frac{13\pi}{4}$

$\Rightarrow$ Sum of the solutions $= S = \frac{28\pi}{4}$

Then value of $\frac{8S}{\pi} = 8 \times \left(\frac{28\pi}{4\pi}\right) = 56$


---

## Q22 · Conic Sections · BONUS · PDF page 12

Let $A(\sec\theta, 2\tan\theta)$ and $B(\sec\phi, 2\tan\phi)$, where $\theta + \phi = \pi/2$, be two points on the hyperbola $2x^2 - y^2 = 2$. If $(\alpha, \beta)$ is the point of the intersection of the normals to the hyperbola at A and B, then $(2\beta)^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 0 (± 0)

> ⚠️ The source prints the answer as BONUS (the conditions cannot hold together, as its working shows). The numeric answer 0 is a placeholder only.

**Solution:**

Let $A(\sec\theta, 2\tan\theta)$ lie on hyperbola

$2x^2 - y^2 = 2$

$2(1 + \tan^2\theta) - 4\tan^2\theta = 2$

$2\tan^2\theta = 0$

$\tan\theta = 0$

Similarly point $B(\sec\phi, 2\tan\phi)$

$\tan\phi = 0$

but in Question given that $\theta + \phi = \frac{\pi}{2}$

which is not possible


---

## Q23 · Permutations and Combinations · OK · PDF page 13

Let $S = \{1, 2, 3, 4, 5, 6, 9\}$. Then the number of elements in the set $T = \{A \subseteq S : A \ne \phi$ the sum of all the elements of A is not a multiple of 3$\}$ is \_\_\_\_\_\_\_\_.


**Answer:** 80 (± 0)

**Solution:**

3, 6, 9 ($3n$ type)

2, 5 ($(3n - 1)$ type)

1, 4 ($(3n - 2)$ type)

Let $N_p$ = Number of subsets of S containing p elements which are not divisible by 3

For $p = 1$: $^2C_1 + {}^2C_1 = 4$

For $p = 2$: $^3C_1\,^2C_1 + {}^3C_1\,^2C_1 + {}^2C_2 + {}^2C_2 = 14$

For $p = 3$: $^3C_1(^2C_2 + {}^2C_2) + {}^3C_2(^2C_1 + {}^2C_1) + {}^2C_2\,^2C_1 + {}^2C_1\,^2C_2 = 22$

For $p = 4$: $^3C_1[(^2C_2\,^2C_1) + (^2C_1\,^2C_2)] + {}^3C_2(^2C_2 + {}^2C_2) + {}^3C_3(^2C_1 + {}^2C_1) = 22$

For $p = 5$: $^3C_2[(^2C_2\,^2C_1) + (^2C_1\,^2C_2)] + {}^3C_3(^2C_2 + {}^2C_2) = 14$

For $p = 6$: $^3C_3[(^2C_2\,^2C_1) + (^2C_1\,^2C_2)] = 4$

$\Rightarrow$ Total subsets satisfying given condition $= 4 + 14 + 22 + 22 + 14 + 4 = 80$


---

## Q24 · Conic Sections · OK · PDF page 13

Two circles each of radius 5 units touch each other at the point $(1, 2)$. If the equation of their common tangent is $4x + 3y = 10$, and $C_1(\alpha, \beta)$ and $C_2(\gamma, \delta)$, $C_1 \ne C_2$ are their centres, then $|(\alpha + \beta)(\gamma + \delta)|$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 40 (± 0)

**Solution:**

$(x - 1)^2 + (y - 2)^2 + \lambda(4x + 3y - 10) = 0$

$x^2 + y^2 + (2\lambda - 1)2x + \left(\frac{3}{2}\lambda - 2\right)2y + 5 - 10\lambda = 0$

$r = \sqrt{(2\lambda - 1)^2 + \left(\frac{3}{2}\lambda - 2\right)^2 - (5 - 10\lambda)} = 5$

$4\lambda^2 + 1 - 4\lambda + \frac{9}{4}\lambda^2 + 4 - 6\lambda - 5 + 10\lambda = 25$

$\frac{25}{4}\lambda^2 - 25 = 0$

$\lambda = \pm 2$

for $\lambda = 2$: $x^2 + y^2 + 6x + 2y - 15 = 0$; $C_1(-3, -1)$

for $\lambda = -2$: $x^2 + y^2 - 10x - 10y + 25 = 0$; $C_2(5, 5)$

$|(\alpha + \beta)(\gamma + \delta)| = 40$


---

## Q25 · Binomial Theorem · OK · PDF page 14

$3 \times 7^{22} + 2 \times 10^{22} - 44$ when divided by 18 leaves the remainder \_\_\_\_\_\_\_\_.


**Answer:** 15 (± 0)

**Solution:**

$3 \times (6 + 1)^{22} + 2 \times (9 + 1)^{22} - 44 = 18\lambda + 3 + 18\mu + 2 - 44$

$= 18\delta - 39$

$= 18\beta + 15 \Rightarrow$ remainder $= 15$


---

## Q26 · Statistics · OK · PDF page 14

An online exam is attempted by 50 candidates out of which 20 are boys. The average marks obtained by boys is 12 with a variance 2. The variance of marks obtained by 30 girls is also 2. The average marks of all 50 candidates is 15. If $\mu$ is the average marks of girls and $\sigma^2$ is the variance of marks of 50 candidates, then $\mu + \sigma^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 25 (± 0)

**Solution:**

20 Boys, 30 Girls

$\sigma_B^2 = 2,\ \bar{X}_B = 12,\ \sigma_G^2 = 2$

$\bar{X}_G = \frac{50 \times 15 - 20 \times 12}{30} = \frac{510}{30} = 17 = \mu$

Variance of 50 candidates

$\sigma^2 = \frac{20\sigma_B^2 + 30\sigma_G^2}{20 + 30} + \frac{20 \cdot 30}{(20 + 30)^2}\left(\bar{X}_B - \bar{X}_G\right)^2$

$= \frac{20 \times 2 + 30 \times 2}{50} + \frac{600}{2500}(25) = 8$

$\mu + \sigma^2 = 17 + 8 = 25$


---

## Q27 · Integrals · OK · PDF page 15

$\int \frac{2e^x + 3e^{-x}}{4e^x + 7e^{-x}}\,dx = \frac{1}{14}\left(ux + v\log_e(4e^x + 7e^{-x})\right) + C$, where C is a constant of integration, then $u + v$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 7 (± 0)

**Solution:**

$I = \int \frac{2e^x + 3e^{-x}}{4e^x + 7e^{-x}}\,dx = \int \frac{2e^{2x} + 3}{4e^{2x} + 7}\,dx$

Here $2e^{2x} + 3 = A(8e^{2x}) + B(4e^{2x} + 7)$

$\Rightarrow 2e^{2x} + 3 = (8A + 4B)e^{2x} + 7B$

$\Rightarrow B = \frac{3}{7}$ & $A = \frac{1}{28}$

$I = \int \frac{\frac{1}{28}(8e^{2x}) + \frac{3}{7}(4e^{2x} + 7)}{4e^{2x} + 7}\,dx$

$I = \frac{1}{28}\ln|4e^{2x} + 7| + \frac{3}{7}x + C$

$I = \frac{1}{28}\ln|e^x(4e^x + 7e^{-x})| + \frac{3}{7}x + C$

$\Rightarrow u = \frac{13}{2}$ & $v = \frac{1}{2}$

$\Rightarrow u + v = \frac{13}{2} + \frac{1}{2} = 7$


---

## Q28 · Complex Numbers and Quadratic Equations · OK · PDF page 15

Let $z_1$ and $z_2$ be two complex numbers such that $\arg(z_1 - z_2) = \frac{\pi}{4}$ and $z_1, z_2$ satisfy the equation $|z - 3| = \text{Re}(z)$. Then the imaginary part $z_1 + z_2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

Let $z_1 = x_1 + iy_1$, $z_2 = x_2 + iy_2$

$z_1 - z_2 = (x_1 - x_2) + i(y_1 - y_2)$

$\because \arg(z_1 - z_2) = \frac{\pi}{4} \Rightarrow \tan^{-1}\left(\frac{y_1 - y_2}{x_1 - x_2}\right) = \frac{\pi}{4}$

$\Rightarrow y_1 - y_2 = x_1 - x_2$ ------(1)

$|z_1 - 3| = \text{Re}(z_1) \Rightarrow (x_1 - 3)^2 + y_1^2 = x_1^2$

$|z_2 - 3| = \text{Re}(z_2) \Rightarrow (x_2 - 3)^2 + y_2^2 = x_2^2$

$\Rightarrow (x_1 - 3)^2 - (x_2 - 3)^2 + (y_1^2 - y_2^2) = x_1^2 - x_2^2$

$\Rightarrow (x_1 - x_2)(x_1 + x_2 - 6) + (y_1 - y_2)(y_1 + y_2) = (x_1 + x_2)(x_1 - x_2)$

$\Rightarrow x_1 + x_2 - 6 + y_1 + y_2 = x_1 + x_2$

$\Rightarrow y_1 + y_2 = 6$


---

## Q29 · Three Dimensional Geometry · OK · PDF page 16

Let S be the mirror image of the point $Q(1, 3, 4)$ with respect to the plane $2x - y + z + 3 = 0$ and let $R(3, 5, \gamma)$ be a point of this plane. Then the square of the length of the line segment SR is \_\_\_\_\_\_\_\_.


**Answer:** 72 (± 0)

**Solution:**

Let point $S(\alpha, \beta, \gamma)$

$\frac{\alpha - 1}{2} = \frac{\beta - 3}{-1} = \frac{\gamma - 4}{1} = \frac{-2(2 - 3 + 4 + 3)}{4 + 1 + 1} = -2$

$\Rightarrow S(\alpha, \beta, \gamma) = (-3, 5, 2)$

and point $R(3, 5, \gamma)$ lies on the plane $2x - y + z + 3 = 0$

$\Rightarrow 6 - 5 + \gamma + 3 = 0 \Rightarrow \gamma = -4$

$\Rightarrow R(3, 5, -4)$ & $S(-3, 5, 2)$

$SR = \sqrt{36 + 0 + 36} \Rightarrow (SR)^2 = 72$


---

## Q30 · Probability · OK · PDF page 16

The probability distribution of random variable X is given by :<table><tr><td>X</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr><tr><td>P(X)</td><td>K</td><td>2K</td><td>2K</td><td>3K</td><td>K</td></tr></table>Let $p = P(1 \lt X \lt 4 \mid X \lt 3)$. If $5p = \lambda K$, then $\lambda$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 30 (± 0)

**Solution:**

$\Sigma P(x) = 1$

$\Rightarrow k + 2k + 2k + 3k + k = 1$

$k = \frac{1}{9}$

$p = P(1 \lt x \lt 4 \mid x \lt 3) = \frac{p(x = 2)}{p(x \lt 3)}$

$p = \frac{\frac{2k}{9k}}{\frac{k}{9k} + \frac{2k}{9k}} = \frac{2}{3}$

$5p = \lambda k$

$5 \times \frac{2}{3} = \lambda \times \frac{1}{9} \Rightarrow \lambda = 30$
