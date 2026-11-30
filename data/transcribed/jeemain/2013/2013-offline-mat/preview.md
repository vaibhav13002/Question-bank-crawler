# 2013 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2013/undated/careerpoint_que_1733380595.pdf`


---

## Q31 · Application of Derivatives · OK · PDF page 17

The real number k for which the equation, $2x^3 + 3x + k = 0$ has two distinct real roots in [0, 1]

- **(A)** lies between $-1$ and 0
- **(B)** does not exist ✅
- **(C)** lies between 1 and 2
- **(D)** lies between 2 and 3

**Answer:** B

**Solution:**

$f(x) = 2x^3 + 3x + k$

As $f'(x) = 6x^2 + 3$ (always +ve)

so it is strictly increasing

so equation has only one root.

Therefore no value of k.


---

## Q32 · Determinants · OK · PDF page 17

The number of values of k, for which the system of equation : $(k + 1)x + 8y = 4k,\; kx + (k + 3)y = 3k - 1$, has no solution, is -

- **(A)** 2
- **(B)** 3
- **(C)** infinite
- **(D)** 1 ✅

**Answer:** D

**Solution:**

$\Delta = \begin{vmatrix} k + 1 & 8 \\ k & k + 3 \end{vmatrix} = 0$

$(k + 1)(k + 3) - 8k = 0$

$k^2 + 4k + 3 - 8k = 0$

$k^2 - 4k + 3 = 0$

$(k - 1)(k - 3) = 0$

$k = 1, 3$

Then $\Delta_x = \begin{vmatrix} 4k & 8 \\ 3k - 1 & k + 3 \end{vmatrix} = 0$

$\Delta_x \Rightarrow (k^2 - 3k + 2) = 0$

$\Delta_x \Rightarrow (k - 1)(k - 2) = 0$

$k = 1, 2$

$\Delta_x \neq 0$ at $k = 3$

No. of values of k is only one.


---

## Q33 · Matrices · OK · PDF page 17

If $P = \begin{bmatrix} 1 & \alpha & 3 \\ 1 & 3 & 3 \\ 2 & 4 & 4 \end{bmatrix}$ is the adjoint of a $3 \times 3$ matrix A and $|A| = 4$, then $\alpha$ is equal to -

- **(A)** 5
- **(B)** 0
- **(C)** 4
- **(D)** 11 ✅

**Answer:** D

**Solution:**

$|P| = 1(12 - 12) - \alpha(4 - 6) + 3(4 - 6)$

$|P| = 0 + 2\alpha - 6$

$|P| = 2(\alpha - 3)$

$P = \text{adj. } A$

$|P| = |\text{adj. } A| = |A|^2$

$2(\alpha - 3) = 16$

$\alpha - 3 = 8$

$\alpha = 11$


---

## Q34 · Permutations and Combinations · OK · PDF page 18

Let $T_n$ be the number of all possible triangles formed by joining vertices of an n-sided regular polygon. If $T_{n+1} - T_n = 10$ then the value of n is -

- **(A)** 10
- **(B)** 8
- **(C)** 7
- **(D)** 5 ✅

**Answer:** D

**Solution:**

${}^{n+1}C_3 - {}^nC_3 = 10$

$\Rightarrow \dfrac{(n + 1)!}{(n - 2)!\,3!} - \dfrac{n!}{3!\,(n - 3)!} = 10$

$\Rightarrow \dfrac{n!}{3!\,(n - 3)!}\left[\dfrac{(n + 1)}{(n - 2)} - 1\right] = 10$

$\Rightarrow \dfrac{n(n - 1)(n - 2)}{6}\left[\dfrac{n + 1 - n + 2}{(n - 2)}\right] = 10$

$n(n - 1) = 20$

$n^2 - n - 20 = 0$

$(n - 5)(n + 4) = 0$

$n = 5$


---

## Q35 · Integrals · OK · PDF page 18

At present, a firm is manufacturing 2000 items. It is estimated that the rate of change of production P w.r.t. additional number of workers x is given by $\dfrac{dP}{dx} = 100 - 12\sqrt{x}$. If the firm employs 25 more workers, then the new level of production of items is -

- **(A)** 3500 ✅
- **(B)** 4500
- **(C)** 2500
- **(D)** 3000

**Answer:** A

**Solution:**

$dP = (100 - 12\sqrt{x})\,dx$

$P = 100x - 12 \cdot \dfrac{2}{3} \cdot x^{3/2} + c$

$P = 100x - 8x^{3/2} + c$

At $x = 0 \Rightarrow c = P = 2000$

$P = 100x - 8x^{3/2} + 2000$

$P = 100 \times 25 - 8 \times 125 + 2000$

$= 2500 - 1000 + 2000$

$= 3500$


---

## Q36 · Trigonometric Functions · OK · PDF page 19

ABCD is a trapezium such that AB and CD are parallel and $BC \perp CD$. If $\angle ADB = \theta$, $BC = p$ and $CD = q$, then AB is equal to -

- **(A)** $\dfrac{p^2 + q^2}{p^2\cos\theta + q^2\sin\theta}$
- **(B)** $\dfrac{(p^2 + q^2)\sin\theta}{(p\cos\theta + q\sin\theta)^2}$
- **(C)** $\dfrac{(p^2 + q^2)\sin\theta}{p\cos\theta + q\sin\theta}$ ✅
- **(D)** $\dfrac{p^2 + q^2\cos\theta}{p\cos\theta + q\sin\theta}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2013-offline-mat-q36/1.png" alt="trapezium ABCD with C at top left, D at top right, B at bottom left and A at bottom right; CD = q, BC = p with a right angle at C, diagonal BD of length root of p squared plus q squared; angle CDB = alpha, angle ADB = theta, angle BAD = 180 degrees minus (theta plus alpha); a dashed perpendicular from D meets AB at E">

By Sine rule

$\dfrac{\sin\theta}{AB} = \dfrac{\sin(\pi - (\theta + \alpha))}{\sqrt{p^2 + q^2}}$

$AB = \dfrac{\sqrt{p^2 + q^2}\,\sin\theta}{\sin(\theta + \alpha)}$

$AB = \dfrac{\sqrt{p^2 + q^2}\,\sin\theta}{\sin\theta\cos\alpha + \cos\theta\sin\alpha}$

Then $AB = \dfrac{\sqrt{p^2 + q^2}\,\sin\theta}{\sin\theta\left(\dfrac{q}{\sqrt{p^2 + q^2}}\right) + \cos\theta\left(\dfrac{p}{\sqrt{p^2 + q^2}}\right)}$

So, $AB = \dfrac{(p^2 + q^2)\sin\theta}{q\sin\theta + p\cos\theta}$


---

## Q37 · Statistics · OK · PDF page 19

All the students of a class performed poorly in Mathematics. The teacher decided to give grace marks of 10 to each of the students. Which of the following statistical measures will not change even after the grace marks were given ?

- **(A)** mode
- **(B)** variance ✅
- **(C)** mean
- **(D)** median

**Answer:** B

**Solution:**

If variance of

$x_1, x_2, x_3, \ldots, x_n$ is $\sigma^2$

then variance of

$x_1 + k, x_2 + k, \ldots, x_n + k$ is also $\sigma^2$


---

## Q38 · Straight Lines · OK · PDF page 20

A ray of light along $x + \sqrt{3}y = \sqrt{3}$ gets reflected upon reaching x-axis, the equation of the reflected ray is -

- **(A)** $y = \sqrt{3}x - \sqrt{3}$
- **(B)** $\sqrt{3}y = x - 1$
- **(C)** $y = x + \sqrt{3}$
- **(D)** $\sqrt{3}y = x - \sqrt{3}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2013-offline-mat-q38/1.png" alt="the incident ray coming down from the upper left to the point (root 3, 0) on the x-axis making 30 degrees with the x-axis, and the reflected ray going up to the right making 30 degrees with the x-axis, with a dashed normal at that point">

$y - 0 = \tan 30^\circ(x - \sqrt{3})$

$y = \dfrac{1}{\sqrt{3}}(x - \sqrt{3})$

$\sqrt{3}y = x - \sqrt{3}$.


---

## Q39 · Application of Integrals · OK · PDF page 20

The area (in square units) bounded by the curves $y = \sqrt{x}$, $2y - x + 3 = 0$, x-axis, and lying in the first quadrant is -

- **(A)** 18
- **(B)** $\dfrac{27}{4}$
- **(C)** 9 ✅
- **(D)** 36

**Answer:** C

**Solution:**

<img src="images/jeemain-2013-offline-mat-q39/1.png" alt="the curve y equals root x from the origin to the point (9, 3) and the line 2y minus x plus 3 equals 0 through (3, 0) and (9, 3); the region between the curve and the line, above the x-axis, is hatched">

$y = \sqrt{x}$ ....(1)

$2y - x + 3 = 0$ ....(2)

solving (1) & (2)

$2y - y^2 + 3 = 0$

$y^2 - 2y - 3 = 0$

$(y - 3)(y + 1) = 0$

$y = 3, y = -1$

Point of intersection (9, 3).

Area $= \displaystyle\int_0^9 \sqrt{x}\,dx - \dfrac{1}{2} \cdot 6 \cdot 3$

$= \dfrac{2}{3}\left(x^{3/2}\right)_0^9 - 9$

$= \dfrac{2}{3}(27) - 9$

$= 18 - 9$

$= 9$


---

## Q40 · Complex Numbers and Quadratic Equations · OK · PDF page 21

If z is a complex number of unit modulus and argument $\theta$, then $\arg\left(\dfrac{1 + z}{1 + \bar{z}}\right)$ equals -

- **(A)** $\theta$ ✅
- **(B)** $\pi - \theta$
- **(C)** $-\theta$
- **(D)** $\dfrac{\pi}{2} - \theta$

**Answer:** A

**Solution:**

$\text{Arg}\left(\dfrac{1 + z}{1 + \bar{z}}\right)$

$= \text{Arg}\left(\dfrac{1 + z}{1 + \dfrac{1}{z}}\right)$

$= \text{Arg}\left(\left(\dfrac{1 + z}{1 + z}\right)z\right)$

$= \text{Arg}\, z$

$= \theta$


---

## Q41 · Integrals · OK · PDF page 21

If $\displaystyle\int f(x)\,dx = \psi(x)$, then $\displaystyle\int x^5 f(x^3)\,dx$ is equal to -

- **(A)** $\dfrac{1}{3}x^3\psi(x^3) - \displaystyle\int x^2\psi(x^3)\,dx + C$ ✅
- **(B)** $\dfrac{1}{3}\left[x^3\psi(x^3) - \displaystyle\int x^3\psi(x^3)\,dx\right] + C$
- **(C)** $\dfrac{1}{3}\left[x^3\psi(x^3) - \displaystyle\int x^2\psi(x^3)\,dx\right] + C$
- **(D)** $\dfrac{1}{3}x^3\psi(x^3) - 3\displaystyle\int x^3\psi(x^3)\,dx + C$

**Answer:** A

**Solution:**

$\displaystyle\int x^3 \cdot x^2 f(x^3)\,dx$ \quad $x^3 = t$

$= \dfrac{1}{3}\displaystyle\int \underset{\text{I}}{t} \cdot \underset{\text{II}}{f(t)}\,dt$

$= \dfrac{1}{3}\left[t \cdot \psi(t) - \displaystyle\int \psi(t)\,dt\right] + C$

$= \dfrac{1}{3}\left[x^3 \cdot \psi(x^3) - \displaystyle\int \psi(x^3)\,dx^3\right] + C$

$= \dfrac{1}{3}\left[x^3 \cdot \psi(x^3) - \dfrac{1}{3}\displaystyle\int \psi(x^3)\,3x^2\,dx\right] + C$

$= \dfrac{1}{3}\left[x^3\psi(x^3)\right] - \displaystyle\int \psi(x^3)\,x^2\,dx + C$


---

## Q42 · Permutations and Combinations · OK · PDF page 22

Let A and B be two sets containing 2 elements and 4 elements respectively. The number of subsets of $A \times B$ having 3 or more elements is -

- **(A)** 219 ✅
- **(B)** 211
- **(C)** 256
- **(D)** 220

**Answer:** A

**Solution:**

$n(A) = 2$,

$n(B) = 4$

$n(A \times B) = 8$

No. of subsets of $(A \times B)$ containing atleast '3' elements is

$= {}^8C_3 + {}^8C_4 + {}^8C_5 + {}^8C_6 + {}^8C_7 + {}^8C_8$

$= 2^8 - {}^8C_0 - {}^8C_1 - {}^8C_2$

$= 256 - 1 - 8 - 28$

$= 219$


---

## Q43 · Three Dimensional Geometry · OK · PDF page 22

If the lines $\dfrac{x - 2}{1} = \dfrac{y - 3}{1} = \dfrac{z - 4}{-k}$ and $\dfrac{x - 1}{k} = \dfrac{y - 4}{2} = \dfrac{z - 5}{1}$ are coplanar, then k can have -

- **(A)** exactly two values ✅
- **(B)** exactly three values
- **(C)** any value
- **(D)** exactly one value

**Answer:** A

**Solution:**

$L_1 \to \dfrac{x - 2}{1} = \dfrac{y - 3}{1} = \dfrac{z - 4}{-k}$

$L_2 \to \dfrac{x - 1}{k} = \dfrac{y - 4}{2} = \dfrac{z - 5}{1}$

$L_1$ & $L_2$ are coplanar.

$\therefore \begin{vmatrix} x_2 - x_1 & y_2 - y_1 & z_2 - z_1 \\ a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \end{vmatrix} = 0$

$\Rightarrow \begin{vmatrix} 1 - 2 & 4 - 3 & 5 - 4 \\ 1 & 1 & -k \\ k & 2 & 1 \end{vmatrix} = 0$

$\Rightarrow \begin{vmatrix} -1 & 1 & 1 \\ 1 & 1 & -k \\ k & 2 & 1 \end{vmatrix} = 0$

$-1(1 + 2k) - 1(1 + k^2) + 1(2 - k) = 0$

$-1 - 2k - 1 - k^2 + 2 - k = 0$

$-k^2 - 3k = 0$

$k^2 + 3k = 0$

$k(k + 3) = 0$

$k = 0,\; k = -3$

Exact two values.


---

## Q44 · Straight Lines · OK · PDF page 23

The x-coordinate of the incentre of the triangle that has the coordinates of mid points of its sides as (0, 1) (1, 1) and (1, 0) is -

- **(A)** $1 + \sqrt{2}$
- **(B)** $1 - \sqrt{2}$
- **(C)** $2 + \sqrt{2}$
- **(D)** $2 - \sqrt{2}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2013-offline-mat-q44/1.png" alt="triangle ABC with A(0, 0), B(0, 2) and C(2, 0) whose side midpoints are P(0, 1), Q(1, 1) and R(1, 0); the sides AB and AC are marked as 2 and BC as 2 root 2">

$I \equiv \left(\dfrac{0(2\sqrt{2}) + 0(2) + 2(2)}{2 + 2 + 2\sqrt{2}}, \dfrac{0(2\sqrt{2}) + 2(2) + 0(2)}{2 + 2 + 2\sqrt{2}}\right)$

$I \equiv \left(\dfrac{4}{4 + 2\sqrt{2}}, \dfrac{4}{4 + 2\sqrt{2}}\right)$

$I \equiv \left(\dfrac{2}{2 + \sqrt{2}}, \dfrac{2}{2 + \sqrt{2}}\right)$

x-coordinate $= \dfrac{2}{2 + \sqrt{2}} \times \dfrac{2 - \sqrt{2}}{2 - \sqrt{2}} = 2 - \sqrt{2}$.


---

## Q45 · Sets · OK · PDF page 23

Consider :

<b>Statement-I :</b> $(p \wedge \sim q) \wedge (\sim p \wedge q)$ is a fallacy.

<b>Statement-II:</b> $(p \to q) \leftrightarrow (\sim q \to \sim p)$ is a tautology.

- **(A)** Statement-I is true; Statement-II is false.
- **(B)** Statement-I is false, Statement-II is true.
- **(C)** Statement-I is true; Statement-II is true; Statement-II is a correct explanation for Statement-I.
- **(D)** Statement-I is true; Statement-II is true; Statement-II is not a correct explanation for Statement-I. ✅

**Answer:** D

> ⚠️ The question is on mathematical logic; the taxonomy has no separate chapter for it, so it is filed under Sets. The two truth tables of the solution are typed as rows of T/F values in the printed column order.

**Solution:**

Truth table for Statement-I (columns $p, \sim p, q, \sim q, (p \wedge \sim q), (\sim p \wedge q), (p \wedge \sim q) \wedge (\sim p \wedge q)$):

T, F, T, F, F, F, F

T, F, F, T, T, F, F

F, T, T, F, F, T, F

F, T, F, T, F, F, F

Statement-I is correct.

Truth table for Statement-II (columns $p, q, \sim p, \sim q, (p \to q), (\sim q \to \sim p), (p \to q) \leftrightarrow (\sim q \to \sim p)$):

T, T, F, F, T, T, T

T, F, F, T, F, F, T

F, T, T, F, T, T, T

F, F, T, T, T, T, T

Statement-II is correct but not correct explanation.


---

## Q46 · Complex Numbers and Quadratic Equations · OK · PDF page 24

If the equations $x^2 + 2x + 3 = 0$ and $ax^2 + bx + c = 0$, $a, b, c \in R$, have a common root, then a : b : c is -

- **(A)** 1 : 3 : 2
- **(B)** 3 : 1 : 2
- **(C)** 1 : 2 : 3 ✅
- **(D)** 3 : 2 : 1

**Answer:** C

**Solution:**

$x^2 + 2x + 3 = 0$ \quad ....(1)

$D = 4 - 4 \times 3 = -8 \lt 0$

roots are imaginary

$ax^2 + bx + c = 0,\; a, b, c \in R$ \quad ....(2)

Eq. (1) & (2) have one root common and roots of (1) are imaginary so both roots will be common

$\dfrac{a}{1} = \dfrac{b}{2} = \dfrac{c}{3}$

$a : b : c = 1 : 2 : 3$


---

## Q47 · Sequences and Series · OK · PDF page 24

The sum of first 20 terms of the sequence 0.7, 0.77, 0.777, ...., is -

- **(A)** $\dfrac{7}{81}(179 + 10^{-20})$ ✅
- **(B)** $\dfrac{7}{9}(99 + 10^{-20})$
- **(C)** $\dfrac{7}{81}(179 - 10^{-20})$
- **(D)** $\dfrac{7}{9}(99 - 10^{-20})$

**Answer:** A

**Solution:**

$0.7 + 0.77 + 0.777 + \ldots$ 20 terms

$7[0.1 + 0.11 + 0.111 + \ldots$ 20 terms$]$

$\dfrac{7}{9}[0.9 + 0.99 + 0.999 + \ldots$ 20 terms$]$

$\dfrac{7}{9}\left[\left(1 - \dfrac{1}{10}\right) + \left(1 - \dfrac{1}{100}\right) + \ldots\right.$ 20 terms$\left.\right]$

$\dfrac{7}{9}\left[20 - \left(\dfrac{1}{10} + \dfrac{1}{10^2} + \ldots\right.\right.$ 20 terms$\left.\left.\right)\right]$

$\dfrac{7}{9}\left[20 - \dfrac{\dfrac{1}{10}\left(1 - \dfrac{1}{10^{20}}\right)}{\left(1 - \dfrac{1}{10}\right)}\right]$

$\dfrac{7}{81}\left[180 - 1 + \dfrac{1}{10^{20}}\right] = \dfrac{7}{81}(179 + 10^{-20})$


---

## Q48 · Binomial Theorem · OK · PDF page 25

The term independent of x in expansion of $\left(\dfrac{x + 1}{x^{2/3} - x^{1/3} + 1} - \dfrac{x - 1}{x - x^{1/2}}\right)^{10}$ is -

- **(A)** 210 ✅
- **(B)** 310
- **(C)** 4
- **(D)** 120

**Answer:** A

**Solution:**

$\left(\dfrac{(x^{1/3})^3 + 1}{x^{2/3} - x^{1/3} + 1} - \dfrac{(x^{1/2} - 1)(x^{1/2} + 1)}{x^{1/2}(x^{1/2} - 1)}\right)^{10}$

$\left(x^{1/3} + 1 - 1 - \dfrac{1}{x^{1/2}}\right)^{10} = \left(x^{1/3} - \dfrac{1}{x^{1/2}}\right)^{10}$

$T_{r+1} = {}^{10}C_r\,(x^{1/3})^{10-r}\left(-\dfrac{1}{x^{1/2}}\right)^r$

$= {}^{10}C_r\,x^{\frac{10 - r}{3} - \frac{r}{2}}(-1)^r$

Term independent of x so $\dfrac{10 - r}{3} - \dfrac{r}{2} = 0$

$20 - 5r = 0$

$r = 4$

$T_5 = {}^{10}C_4(-1)^4 = 210$


---

## Q49 · Vector Algebra · OK · PDF page 25

If the vectors $\overrightarrow{AB} = 3\hat{i} + 4\hat{k}$ and $\overrightarrow{AC} = 5\hat{i} - 2\hat{j} + 4\hat{k}$ are the sides of a triangle ABC, then the length of the median through A is -

- **(A)** $\sqrt{33}$ ✅
- **(B)** $\sqrt{45}$
- **(C)** $\sqrt{18}$
- **(D)** $\sqrt{72}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2013-offline-mat-q49/1.png" alt="triangle ABC with A at the top and B, C at the bottom; D is the midpoint of BC, marked by equal tick marks, and AD is the median drawn from A">

$\overrightarrow{AB} = 3\hat{i} + 4\hat{k}$

$\overrightarrow{AC} = 5\hat{i} - 2\hat{j} + 4\hat{k}$

$\overrightarrow{AD} = \dfrac{\overrightarrow{AB} + \overrightarrow{AC}}{2}$

$\overrightarrow{AD} = \dfrac{8\hat{i} - 2\hat{j} + 8\hat{k}}{2}$

$\overrightarrow{AD} = 4\hat{i} - \hat{j} + 4\hat{k}$

$AD = |\overrightarrow{AD}| = \sqrt{4^2 + 1^2 + 4^2}$

$AD = \sqrt{33}$


---

## Q50 · Inverse Trigonometric Functions · OK · PDF page 26

If x, y, z are in A.P. and $\tan^{-1}x$, $\tan^{-1}y$ and $\tan^{-1}z$ are also in A.P., then -

- **(A)** $6x = 3y = 2z$
- **(B)** $6x = 4y = 3z$
- **(C)** $x = y = z$ ✅
- **(D)** $2x = 3y = 6z$

**Answer:** C

**Solution:**

$\tan^{-1}y - \tan^{-1}x = \tan^{-1}z - \tan^{-1}y$

$\tan^{-1}\left(\dfrac{y - x}{1 + yx}\right) = \tan^{-1}\left(\dfrac{z - y}{1 + zy}\right)$

$\dfrac{y - x}{1 + yx} = \dfrac{z - y}{1 + zy}$

$y - x + zy^2 - xyz = z - y + xyz - y^2x$

$y^2(x + z) + 2y - 2xyz - x - z = 0$

$y^2(2y) = 2xyz$

$y^2 = xz$

then x, y, z are in G.P.

So, $x = y = z$


---

## Q51 · Application of Derivatives · OK · PDF page 26

The intercepts on x-axis made by tangents to the curve, $y = \displaystyle\int_0^x |t|\,dt,\; x \in R$, which are parallel to the line $y = 2x$, are equal to -

- **(A)** $\pm 3$
- **(B)** $\pm 4$
- **(C)** $\pm 1$ ✅
- **(D)** $\pm 2$

**Answer:** C

**Solution:**

$y = \displaystyle\int_0^x |t|\,dt,\; x \in R$; parallel to $y = 2x$, $m = 2$

$\dfrac{dy}{dx} = |x| = 2 \Rightarrow x = \pm 2$

at $x = 2$

$y = \displaystyle\int_0^2 |t|\,dt = \int_0^2 t\,dt = \left(\dfrac{t^2}{2}\right)_0^2 = 2$

Equation of tangent at (2, 2) is

$y - 2 = 2(x - 2)$

At $y = 0$

$-1 = x - 2$

$x = 1$

at $x = -2$

$y = \displaystyle\int_0^{-2} |t|\,dt$

$y = -\displaystyle\int_{-2}^0 -t\,dt$

$y = \dfrac{1}{2}\left(t^2\right)_{-2}^0$

$\therefore y = \dfrac{1}{2}(0 - (4)) = -2$

Equation of tangent at $(-2, -2)$ is

$y + 2 = 2(x + 2)$

At $y = 0$

$1 = x + 2$

$x = -1$


---

## Q52 · Three Dimensional Geometry · OK · PDF page 27

Distance between two parallel planes $2x + y + 2z = 8$ and $4x + 2y + 4z + 5 = 0$ is -

- **(A)** $\dfrac{7}{2}$ ✅
- **(B)** $\dfrac{9}{2}$
- **(C)** $\dfrac{3}{2}$
- **(D)** $\dfrac{5}{2}$

**Answer:** A

**Solution:**

$4x + 2y + 4z + 5 = 0$

$4x + 2y + 4z - 16 = 0$

distance $= \dfrac{|5 + 16|}{\sqrt{16 + 4 + 16}}$

$= \dfrac{21}{6}$

$= \dfrac{7}{2}$


---

## Q53 · Conic Sections · OK · PDF page 27

The circle passing through $(1, -2)$ and touching the axis of x at (3, 0) also passes through the point -

- **(A)** $(5, -2)$ ✅
- **(B)** $(-2, 5)$
- **(C)** $(-5, 2)$
- **(D)** $(2, -5)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2013-offline-mat-q53/1.png" alt="circle touching the x-axis at (3, 0) from below, with centre (3, k) joined to the point of contact by a dashed vertical radius and to the point (1, -2) on the circle by a dashed horizontal line; the equation (x minus 3) squared plus (y minus k) squared equals k squared is written below">

$(x - 3)^2 + (y - k)^2 = k^2$

passes through $(1, -2)$

$(1 - 3)^2 + (-2 - k)^2 = k^2$

$4 + 4 + 4k + k^2 = k^2$

$4k = -8$

$k = -2$

Eq. $(x - 3)^2 + (y + 2)^2 = 4$

Now check the option.


---

## Q54 · Conic Sections · OK · PDF page 28

The equation of the circle passing through the foci of the ellipse $\dfrac{x^2}{16} + \dfrac{y^2}{9} = 1$, and having centre at (0, 3) is -

- **(A)** $x^2 + y^2 - 6y - 5 = 0$
- **(B)** $x^2 + y^2 - 6y + 5 = 0$
- **(C)** $x^2 + y^2 - 6y - 7 = 0$ ✅
- **(D)** $x^2 + y^2 - 6y + 7 = 0$

**Answer:** C

**Solution:**

$\dfrac{x^2}{16} + \dfrac{y^2}{9} = 1$

$e = \sqrt{1 - \dfrac{b^2}{a^2}} = \sqrt{1 - \dfrac{9}{16}} = \dfrac{\sqrt{7}}{4}$

Focus $\Rightarrow S$ and $S'$ $(\pm ae, 0) = \left(\pm 4 \cdot \dfrac{\sqrt{7}}{4}, 0\right) = (\pm\sqrt{7}, 0)$

radius, $r = C_1S = \sqrt{7 + 9} = 4$

Circle with centre $C_1(0, 3)$ passing through $S(\pm\sqrt{7}, 0)$.

Eq. of circle is $\Rightarrow$

$(x - 0)^2 + (y - 3)^2 = (4)^2$

$\Rightarrow x^2 + y^2 - 6y + 9 = 16$

$x^2 + y^2 - 6y - 7 = 0$


---

## Q55 · Continuity and Differentiability · OK · PDF page 28

If $y = \sec(\tan^{-1}x)$, then $\dfrac{dy}{dx}$ at $x = 1$ is equal to -

- **(A)** 1
- **(B)** $\sqrt{2}$
- **(C)** $\dfrac{1}{\sqrt{2}}$ ✅
- **(D)** $\dfrac{1}{2}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2013-offline-mat-q55/1.png" alt="right-angled triangle with perpendicular side x, base 1 and hypotenuse root of 1 plus x squared">

$\sec\theta = \sqrt{1 + x^2}$

$y = \sec(\tan^{-1}x)$

$\tan^{-1}x = \theta$

$y = \sqrt{1 + x^2}$

$\dfrac{dy}{dx} = \dfrac{2x}{2\sqrt{1 + x^2}}$

$\left(\dfrac{dy}{dx}\right)_{x=1} = \dfrac{1}{\sqrt{2}}$


---

## Q56 · Trigonometric Functions · OK · PDF page 29

The expression $\dfrac{\tan A}{1 - \cot A} + \dfrac{\cot A}{1 - \tan A}$ can be written as -

- **(A)** $\tan A + \cot A$
- **(B)** $\sec A + \operatorname{cosec} A$
- **(C)** $\sin A\cos A + 1$
- **(D)** $\sec A\operatorname{cosec} A + 1$ ✅

**Answer:** D

**Solution:**

$\dfrac{\tan A}{1 - \cot A} + \dfrac{\cot A}{1 - \tan A}$

$\dfrac{\dfrac{\sin A}{\cos A}}{\dfrac{\sin A - \cos A}{\sin A}} + \dfrac{\dfrac{\cos A}{\sin A}}{1 - \dfrac{\sin A}{\cos A}}$

$\dfrac{\sin^2 A}{\cos A(\sin A - \cos A)} + \dfrac{\cos^2 A}{(\cos A - \sin A)\sin A}$

$\dfrac{-\sin^3 A + \cos^3 A}{(\cos A - \sin A)\sin A\cos A}$

$= \dfrac{(\cos A - \sin A)(1 + \sin A\cos A)}{(\cos A - \sin A)\sin A\cos A}$

$= \dfrac{1 + \sin A\cos A}{\cos A\sin A} = (\sec A\operatorname{cosec} A + 1)$


---

## Q57 · Conic Sections · OK · PDF page 29

Given : A circle, $2x^2 + 2y^2 = 5$ and a parabola, $y^2 = 4\sqrt{5}\,x$.

<b>Statement-I :</b> An equation of a common tangent to these curves is $y = x + \sqrt{5}$.

<b>Statement-II :</b> If the line, $y = mx + \dfrac{\sqrt{5}}{m}$ $(m \neq 0)$ is their common tangent, then m satisfies $m^4 - 3m^2 + 2 = 0$,

- **(A)** Statement-I is true; Statement-II is false.
- **(B)** Statement-I is false; Statement-II is true.
- **(C)** Statement-I is true; Statement-II is true; Statement-II is a correct explanation for Statement-I.
- **(D)** Statement-I is true; Statement-II is true; Statement-II is not a correct explanation for Statement-I. ✅

**Answer:** D

> ⚠️ The working derives $m^4 + m^2 - 2 = 0$ for the common tangent, which differs from the equation printed in Statement-II; $m = \pm 1$ satisfies both, so the printed answer (4) is kept.

**Solution:**

$x^2 + y^2 = \dfrac{5}{2}$ \quad .....(1)

$y^2 = 4\sqrt{5}\,x$ \quad .....(2)

$\Rightarrow 4a = 4\sqrt{5}$

Let, $y = mx + c$ \quad .....(3)

By (1) & (3) $\Rightarrow c = \pm\sqrt{\dfrac{5}{2}}\sqrt{(1 + m^2)}$

By (2) & (3) $\Rightarrow c = \dfrac{a}{m} = \dfrac{\sqrt{5}}{m}$

$\Rightarrow c^2 = \dfrac{5}{m^2} = \dfrac{5}{2}(1 + m^2)$

$\Rightarrow m^4 + m^2 - 2 = 0$

$m^2 = t$

$\Rightarrow t^2 + t - 2 = 0$

$\Rightarrow t^2 + 2t - t - 2 = 0$

$\Rightarrow t = -2,\; 1 = m^2$

$\Rightarrow m^2 = t = 1 \Rightarrow m = \pm 1 \Rightarrow c = \pm\sqrt{5}$

By (3) $\Rightarrow y = \pm(x + \sqrt{5}) \Rightarrow$ Eq. of common tangent.

Now, $m^2 = 1$ satisfy the given equation in statement-II.


---

## Q58 · Probability · OK · PDF page 30

A multiple choice examination has 5 questions. Each question has three alternative answers of which exactly one is correct. The probability that a student will get 4 or more correct answers just by guessing is -

- **(A)** $\dfrac{11}{3^5}$ ✅
- **(B)** $\dfrac{10}{3^5}$
- **(C)** $\dfrac{17}{3^5}$
- **(D)** $\dfrac{13}{3^5}$

**Answer:** A

**Solution:**

$p = \dfrac{1}{3}$ and $q = \dfrac{2}{3}$; $n = 5$

$P(r \geq 4) = P(r = 4) + P(r = 5)$

$= {}^5C_4\,p^4 q + {}^5C_5\,p^5$

$= 5 \times \left(\dfrac{1}{3}\right)^4 \times \dfrac{2}{3} + 1 \times \left(\dfrac{1}{3}\right)^5$

$= \dfrac{10 + 1}{3^5} = \dfrac{11}{3^5}$


---

## Q59 · Integrals · OK · PDF page 30

<b>Statement-I :</b> The value of the integral $\displaystyle\int_{\pi/6}^{\pi/3} \dfrac{dx}{1 + \sqrt{\tan x}}$ is equal to $\dfrac{\pi}{6}$.

<b>Statement-II :</b> $\displaystyle\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx$.

- **(A)** Statement-I is true; Statement-II is false.
- **(B)** Statement-I is false; Statement-II is true. ✅
- **(C)** Statement-I is true; Statement-II is true; Statement-II is a correct explanation for Statement-I.
- **(D)** Statement-I is true; Statement-II is true; Statement-II is not a correct explanation for Statement-I.

**Answer:** B

**Solution:**

From Class notes result

$I = \displaystyle\int_{\pi/6}^{\pi/3} \dfrac{dx}{1 + \sqrt{\tan x}}$

$I = \displaystyle\int_{\pi/6}^{\pi/3} \dfrac{dx}{1 + \sqrt{\cot x}} = \int_{\pi/6}^{\pi/3} \dfrac{\sqrt{\tan x}}{1 + \sqrt{\tan x}}\,dx$

$2I = \displaystyle\int_{\pi/6}^{\pi/3} dx = \dfrac{\pi}{3} - \dfrac{\pi}{6} = \dfrac{\pi}{6}$

$I = \dfrac{\pi}{12}$


---

## Q60 · Limits and Derivatives · OK · PDF page 31

$\displaystyle\lim_{x \to 0} \dfrac{(1 - \cos 2x)(3 + \cos x)}{x\tan 4x}$ is equal to -

- **(A)** 1
- **(B)** 2 ✅
- **(C)** $-\dfrac{1}{4}$
- **(D)** $\dfrac{1}{2}$

**Answer:** B

**Solution:**

$\displaystyle\lim_{x \to 0} \dfrac{1 - \cos 2x}{4x^2} \times \lim_{x \to 0} (3 + \cos x) \times \lim_{x \to 0} \dfrac{4x}{\tan 4x}$

$= \dfrac{1}{2} \times 4 \times 1 = 2$
