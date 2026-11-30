# JEE Advanced 2025 Paper 1 · Maths

16 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2025/paper1/resonance_mathematics-v1-10.pdf`


---

## Q1 · Binomial Theorem · OK · PDF page 4

Let $\mathbb{R}$ denote the set of all real numbers. Let $a_i, b_i \in \mathbb{R}$ for $i \in \{1, 2, 3\}$.

Define the functions $f: \mathbb{R} \to \mathbb{R}$, $g: \mathbb{R} \to \mathbb{R}$, and $h: \mathbb{R} \to \mathbb{R}$ by


$$
f(x) = a_1 + 10x + a_2x^2 + a_3x^3 + x^4,
$$

$$
g(x) = b_1 + 3x + b_2x^2 + b_3x^3 + x^4,
$$

$$
h(x) = f(x+1) - g(x+2).
$$


If $f(x) \neq g(x)$ for every $x \in \mathbb{R}$, then the coefficient of $x^3$ in $h(x)$ is

- **(A)** 8
- **(B)** 2
- **(C)** $-4$ ✅
- **(D)** $-6$

**Answer:** C

**Solution:**

$f(x) - g(x) \neq 0\ \forall x \in \mathbb{R}$

$\Rightarrow (a_3 - b_3)x^3 + (a_2 - b_2)x^2 + 7x + (a_1 - b_1) \neq 0\ \forall x \in \mathbb{R}$

$\Rightarrow a_3 - b_3 = 0 \Rightarrow a_3 = b_3$

$h(x) = f(x+1) - g(x+2)$

Coefficient of $x^3$ in $h(x)$ is $a_3 + {}^4C_3 - (b_3 + {}^4C_3 \cdot 2^1) = (a_3 - b_3) + 4 - 8$

Since $a_3 = b_3$, the required coefficient is $-4$.


---

## Q2 · Probability · OK · PDF page 4

Three students $S_1, S_2$, and $S_3$ are given a problem to solve. Consider the following events:

$U$: At least one of $S_1, S_2$, and $S_3$ can solve the problem,

$V$: $S_1$ can solve the problem, given that neither $S_2$ nor $S_3$ can solve the problem,

$W$: $S_2$ can solve the problem and $S_3$ cannot solve the problem,

$T$: $S_3$ can solve the problem.

For any event $E$, let $P(E)$ denote the probability of $E$. If


$$
P(U) = \frac{1}{2},\quad P(V) = \frac{1}{10},\quad \text{and}\quad P(W) = \frac{1}{12},
$$


then $P(T)$ is equal to

- **(A)** $\frac{13}{36}$ ✅
- **(B)** $\frac{1}{3}$
- **(C)** $\frac{19}{60}$
- **(D)** $\frac{1}{4}$

**Answer:** A

**Solution:**

Let $P(S_1) = x$, $P(S_2) = y$ and $P(S_3) = z$.

$P(S_1 \cup S_2 \cup S_3) = \frac{1}{2} \Rightarrow 1 - (1-x)(1-y)(1-z) = \frac{1}{2} \Rightarrow (1-x)(1-y)(1-z) = \frac{1}{2}$ ...(1)

$P\left(\frac{S_1}{\overline{S_2} \cap \overline{S_3}}\right) = \frac{1}{10} \Rightarrow \frac{x(1-y)(1-z)}{(1-y)(1-z)} = \frac{1}{10} \Rightarrow x = \frac{1}{10}$ ...(2)

$P(S_2 \cap \overline{S_3}) = \frac{1}{12} \Rightarrow y(1-z) = \frac{1}{12}$ ...(3)

Put $x = \frac{1}{10}$ in (1): $\frac{9}{10}(1-y)(1-z) = \frac{1}{2} \Rightarrow (1-y)(1-z) = \frac{5}{9}$ ...(4)

$\frac{(3)}{(4)}$: $\frac{y}{1-y} = \frac{1}{12} \times \frac{9}{5} = \frac{3}{20}$

$\therefore 20y = 3 - 3y \Rightarrow y = \frac{3}{23}$

From (3): $\frac{3}{23}(1-z) = \frac{1}{12} \Rightarrow 1 - z = \frac{23}{36} \Rightarrow z = \frac{13}{36}$


---

## Q3 · Continuity and Differentiability · OK · PDF page 5

Let $\mathbb{R}$ denote the set of all real numbers. Define the function $f: \mathbb{R} \to \mathbb{R}$ by


$$
f(x) = \begin{cases} 2 - 2x^2 - x^2 \sin\frac{1}{x} & \text{if } x \neq 0, \\ 2 & \text{if } x = 0. \end{cases}
$$


Then which one of the following statements is TRUE?

- **(A)** The function $f$ is NOT differentiable at $x = 0$
- **(B)** There is a positive real number $\delta$, such that $f$ is a decreasing function on the interval $(0, \delta)$
- **(C)** For any positive real number $\delta$, the function $f$ is NOT an increasing function on the interval $(-\delta, 0)$ ✅
- **(D)** $x = 0$ is a point of local minima of $f$

**Answer:** C

**Solution:**

(A) $f'(0^+) = \lim_{h \to 0^+} \frac{f(h) - f(0)}{h} = \lim_{h \to 0^+} \frac{2 - 2h^2 - h^2 \sin\frac{1}{h} - 2}{h} = 0$

$f'(0^-) = \lim_{h \to 0^+} \frac{f(-h) - f(0)}{-h} = \lim_{h \to 0^+} \frac{2 - 2h^2 - h^2 \sin\left(-\frac{1}{h}\right) - 2}{-h} = 0$

$f'(0^+) = f'(0^-) = 0 \Rightarrow f(x)$ is differentiable at $x = 0$. So (A) is false.

(D) $f(0) = 2$ and $f(x) = 2 - 2x^2 - x^2\sin\frac{1}{x} = 2 - x^2\left(2 + \sin\frac{1}{x}\right)$

$f(0^+)$ and $f(0^-)$ are both $\lt 2$, so $x = 0$ is a point of local maxima. So (D) is false.

(B), (C) $f'(x) = -4x - 2x\sin\left(\frac{1}{x}\right) + \cos\left(\frac{1}{x}\right)$

$\lim_{x \to 0} f'(x) = \lim_{x \to 0}\left(-4x - 2x\sin\left(\frac{1}{x}\right) + \cos\left(\frac{1}{x}\right)\right)$ does not exist, due to the oscillatory nature of $\cos\left(\frac{1}{x}\right)$.

So we cannot find a positive real number $\delta$ such that $f(x)$ is decreasing on $(0, \delta)$; (B) is false.

The only correct option is (C).


---

## Q4 · Matrices · OK · PDF page 6

Consider the matrix


$$
P = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 3 \end{pmatrix}.
$$


Let the transpose of a matrix $X$ be denoted by $X^T$. Then the number of $3 \times 3$ invertible matrices $Q$ with integer entries, such that


$$
Q^{-1} = Q^T \quad \text{and} \quad PQ = QP,
$$


is

- **(A)** 32
- **(B)** 8
- **(C)** 16 ✅
- **(D)** 24

**Answer:** C

**Solution:**

Let $Q = \begin{pmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{pmatrix}$.

$PQ = QP \Rightarrow \begin{pmatrix} 2a_1 & 2b_1 & 2c_1 \\ 2a_2 & 2b_2 & 2c_2 \\ 3a_3 & 3b_3 & 3c_3 \end{pmatrix} = \begin{pmatrix} 2a_1 & 2b_1 & 3c_1 \\ 2a_2 & 2b_2 & 3c_2 \\ 2a_3 & 2b_3 & 3c_3 \end{pmatrix}$

$\Rightarrow c_1 = 0,\ c_2 = 0,\ a_3 = 0$ and $b_3 = 0$, so $Q = \begin{pmatrix} a_1 & b_1 & 0 \\ a_2 & b_2 & 0 \\ 0 & 0 & c_3 \end{pmatrix}$.

$Q^{-1} = Q^T \Rightarrow QQ^T = I$

$\Rightarrow a_1^2 + b_1^2 = 1;\ a_1a_2 + b_1b_2 = 0;\ a_2^2 + b_2^2 = 1$ and $c_3^2 = 1$.

Since $a_1, a_2, b_1, b_2, c_3 \in \mathbb{Z}$: $a_1^2 = 1,\ b_1^2 = 0$ and $a_2^2 = 0,\ b_2^2 = 1$ and $c_3 = \pm 1$, i.e. $a_1 = \pm 1,\ b_1 = 0,\ a_2 = 0,\ b_2 = \pm 1$ and $c_3 = \pm 1$. So 8 such $Q$ matrices are possible.

Or $a_1^2 = 0,\ b_1^2 = 1$ and $a_2^2 = 1,\ b_2^2 = 0$ and $c_3^2 = 1$, i.e. $a_1 = 0,\ b_1 = \pm 1,\ a_2 = \pm 1,\ b_2 = 0$ and $c_3 = \pm 1$. Again 8 such $Q$ matrices are possible.

Total 16 matrices are possible.


---

## Q5 · Three Dimensional Geometry · OK · PDF page 7

Let $L_1$ be the line of intersection of the planes given by the equations


$$
2x + 3y + z = 4 \quad \text{and} \quad x + 2y + z = 5.
$$


Let $L_2$ be the line passing through the point $P(2, -1, 3)$ and parallel to $L_1$. Let $M$ denote the plane given by the equation


$$
2x + y - 2z = 6.
$$


Suppose that the line $L_2$ meets the plane $M$ at the point $Q$. Let $R$ be the foot of the perpendicular drawn from $P$ to the plane $M$.

Then which of the following statements is (are) TRUE?

- **(A)** The length of the line segment $PQ$ is $9\sqrt{3}$ ✅
- **(B)** The length of the line segment $QR$ is 15
- **(C)** The area of $\triangle PQR$ is $\frac{3}{2}\sqrt{234}$ ✅
- **(D)** The acute angle between the line segments $PQ$ and $PR$ is $\cos^{-1}\left(\frac{1}{2\sqrt{3}}\right)$

**Answer:** A, C

**Solution:**

$L_1$: $2x + 3y + z = 4$ ...(1), $x + 2y + z = 5$ ...(2)

Let $z = 0$: $2x + 3y - 4 = 0$, $x + 2y - 5 = 0$, so $\frac{x}{-15+8} = \frac{y}{-4+10} = \frac{1}{4-3}$, giving $x = -7,\ y = 6$. So $L_1$ passes through $(-7, 6, 0)$.

Let the direction ratios of $L_1$ be $a, b, c$: $2a + 3b + c = 0$ and $a + 2b + c = 0$, so $\frac{a}{3-2} = \frac{b}{1-2} = \frac{c}{4-3}$, i.e. $\frac{a}{1} = \frac{b}{-1} = \frac{c}{1}$.

$L_2$: $\frac{x-2}{1} = \frac{y+1}{-1} = \frac{z-3}{1} = \lambda$. Let $Q(\lambda + 2, -\lambda - 1, \lambda + 3)$.

$Q$ lies on the plane $M$: $2\lambda + 4 - \lambda - 1 - 2\lambda - 6 = 6 \Rightarrow -\lambda - 3 - 6 = 0 \Rightarrow \lambda = -9$. So $Q(-7, 8, -6)$.

$R$: $\frac{x-2}{2} = \frac{y+1}{1} = \frac{z-3}{-2} = -\left(\frac{4 - 1 - 6 - 6}{4 + 1 + 4}\right) = 1$, so $R(4, 0, 1)$.

$PQ = \sqrt{81 + 81 + 81} = 9\sqrt{3}$ ((A) is correct). $QR = \sqrt{121 + 64 + 49} = \sqrt{234}$ ((B) is incorrect).

$\overrightarrow{PQ} = -9\hat{i} + 9\hat{j} - 9\hat{k}$ and $\overrightarrow{PR} = 2\hat{i} + \hat{j} - 2\hat{k}$

$\cos(\widehat{PQ, PR}) = \frac{-18 + 9 + 18}{(9\sqrt{3})(3)} = \frac{1}{3\sqrt{3}}$, so the angle is $\cos^{-1}\left(\frac{1}{3\sqrt{3}}\right)$ ((D) is wrong).

Area of $\triangle PQR = \frac{1}{2}|\overrightarrow{PQ} \times \overrightarrow{PR}|$, where $\overrightarrow{PQ} \times \overrightarrow{PR} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -9 & 9 & -9 \\ 2 & 1 & -2 \end{vmatrix} = -9\hat{i} - 36\hat{j} - 27\hat{k}$

Required area $= \frac{1}{2} \times 9 \times \sqrt{1 + 16 + 9} = \frac{3}{2}\sqrt{9 \times 26} = \frac{3}{2}\sqrt{234}$


---

## Q6 · Relations and Functions · OK · PDF page 9

Let $\mathbb{N}$ denote the set of all natural numbers, and $\mathbb{Z}$ denote the set of all integers. Consider the functions $f: \mathbb{N} \to \mathbb{Z}$ and $g: \mathbb{Z} \to \mathbb{N}$ defined by


$$
f(n) = \begin{cases} (n+1)/2 & \text{if } n \text{ is odd}, \\ (4-n)/2 & \text{if } n \text{ is even}, \end{cases}
$$


and


$$
g(n) = \begin{cases} 3 + 2n & \text{if } n \geq 0, \\ -2n & \text{if } n \lt 0. \end{cases}
$$


Define $(g \circ f)(n) = g(f(n))$ for all $n \in \mathbb{N}$, and $(f \circ g)(n) = f(g(n))$ for all $n \in \mathbb{Z}$.

Then which of the following statements is (are) TRUE?

- **(A)** $g \circ f$ is NOT one-one and $g \circ f$ is NOT onto ✅
- **(B)** $f \circ g$ is NOT one-one but $f \circ g$ is onto
- **(C)** $g$ is one-one and $g$ is onto
- **(D)** $f$ is NOT one-one but $f$ is onto ✅

**Answer:** A, D

**Solution:**

For $f(n)$: $f(n) \in \{\ldots, -3, -2, -1, 0, 1, 2, \ldots\}$; at $n = 1$ and $2$ the value of $f(n) = 1$. Hence $f(n)$ is many-one and onto.

For $g(n)$: $n \geq 0 \Rightarrow g(n) \in \{3, 5, 7, 9, \ldots\}$ and $n \lt 0 \Rightarrow g(n) \in \{2, 4, 6, \ldots\}$. $g(n)$ is one-one and into, as $g(n) = 1$ is not in the range.

Now for $f \circ g(n)$: the domain is $\mathbb{Z}$ and $f \circ g(n) \in \{1, 2, 0, 3, -1, \ldots\}$. Hence $f \circ g(n)$ is one-one and onto.

Now for $g \circ f(n)$: the domain is $\mathbb{N}$; $g \circ f(n) \in \{5, 7, 9, \ldots\}$ when $n$ is odd, and $g \circ f(n) \in \{5, 3, 2, 4, \ldots\}$ when $n$ is even. $g \circ f$ is not one-one and not onto.


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 9

Let $\mathbb{R}$ denote the set of all real numbers. Let $z_1 = 1 + 2i$ and $z_2 = 3i$ be two complex numbers, where $i = \sqrt{-1}$. Let


$$
S = \{(x, y) \in \mathbb{R} \times \mathbb{R} : |x + iy - z_1| = 2|x + iy - z_2|\}.
$$


Then which of the following statements is (are) TRUE?

- **(A)** $S$ is a circle with centre $\left(-\frac{1}{3}, \frac{10}{3}\right)$ ✅
- **(B)** $S$ is a circle with centre $\left(\frac{1}{3}, \frac{8}{3}\right)$
- **(C)** $S$ is a circle with radius $\frac{\sqrt{2}}{3}$
- **(D)** $S$ is a circle with radius $\frac{2\sqrt{2}}{3}$ ✅

**Answer:** A, D

**Solution:**

Let $z = x + iy$. Then $|z - z_1| = 2|z - z_2|$

$\Rightarrow |x + iy - (1 + 2i)| = 2|x + iy - 3i|$

$\Rightarrow |(x-1) + i(y-2)|^2 = 4|x + i(y-3)|^2$

$\Rightarrow (x-1)^2 + (y-2)^2 = 4(x^2 + (y-3)^2)$

$\Rightarrow x^2 - 2x + 1 + y^2 - 4y + 4 = 4x^2 + 4y^2 - 24y + 36$

$3x^2 + 3y^2 + 2x - 20y + 31 = 0$, i.e. $x^2 + y^2 + \frac{2}{3}x - \frac{20}{3}y + \frac{31}{3} = 0$

Centre: $\left(-\frac{1}{3}, \frac{10}{3}\right)$

Radius $= \sqrt{\frac{1}{9} + \frac{100}{9} - \frac{31}{3}} = \frac{\sqrt{1 + 100 - 93}}{3} = \frac{2\sqrt{2}}{3}$


---

## Q8 · Relations and Functions · OK · PDF page 10

Let the set of all relations $R$ on the set $\{a, b, c, d, e, f\}$, such that $R$ is reflexive and symmetric, and $R$ contains exactly 10 elements, be denoted by $\mathcal{S}$.

Then the number of elements in $\mathcal{S}$ is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 105 (± 0)

**Solution:**

For having 10 elements, 6 are necessary for reflexive; now for symmetric, select any 2 among $\{(a,b), (a,c), (a,d), (a,e), (a,f), (b,c), (b,d), (b,e), (b,f), (c,d), (c,e), (c,f), (d,e), (d,f), (e,f)\}$

$= {}^{15}C_2 = 105$


---

## Q9 · Vector Algebra · OK · PDF page 10

For any two points $M$ and $N$ in the $XY$-plane, let $\overrightarrow{MN}$ denote the vector from $M$ to $N$, and $\vec{0}$ denote the zero vector. Let $P, Q$ and $R$ be three distinct points in the $XY$-plane. Let $S$ be a point inside the triangle $\triangle PQR$ such that


$$
\overrightarrow{SP} + 5\overrightarrow{SQ} + 6\overrightarrow{SR} = \vec{0}.
$$


Let $E$ and $F$ be the mid-points of the sides $PR$ and $QR$, respectively. Then the value of


$$
\frac{\text{length of the line segment } EF}{\text{length of the line segment } ES}
$$


is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 1.2 (± 0.05)

**Solution:**

<img src="images/jeeadv-2025-p1-mat-q9/1.png" alt="triangle PQR with S inside, E the midpoint of PR and F the midpoint of QR">

Let $S$ be the origin. $\because \overrightarrow{SP} + 5\overrightarrow{SQ} + 6\overrightarrow{SR} = \vec{0} \Rightarrow \vec{p} + 5\vec{q} + 6\vec{r} = \vec{0}$ ...(i)

$|\overrightarrow{EF}| = \left|\frac{\vec{q} + \vec{r} - (\vec{p} + \vec{r})}{2}\right| = \frac{|\vec{q} - \vec{p}|}{2}$

$|\overrightarrow{ES}| = \left|\frac{\vec{p} + \vec{r}}{2}\right|$, and $\vec{r} = -\left(\frac{\vec{p} + 5\vec{q}}{6}\right)$

$= \frac{1}{2}\left|\vec{p} - \left(\frac{\vec{p} + 5\vec{q}}{6}\right)\right| = \frac{1}{12}|5(\vec{p} - \vec{q})| = \frac{5}{12}|\vec{p} - \vec{q}|$

$\Rightarrow \frac{|\overrightarrow{EF}|}{|\overrightarrow{ES}|} = \frac{\frac{|\vec{q} - \vec{p}|}{2}}{\frac{5}{12}|\vec{p} - \vec{q}|} = \frac{6}{5} = 1.2$


---

## Q10 · Permutations and Combinations · OK · PDF page 11

Let $S$ be the set of all seven-digit numbers that can be formed using the digits 0, 1 and 2. For example, 2210222 is in $S$, but 0210222 is NOT in $S$.

Then the number of elements $x$ in $S$ such that at least one of the digits 0 and 1 appears exactly twice in $x$, is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 762 (± 0)

**Solution:**

Exactly two 0's: choose their places among the last 6 positions, the other 5 places filled by 1 or 2: ${}^6C_2 \times 2^5 = 480$.

Exactly two 1's: if the first digit is 1, then the other 1 is among the last 6 positions and the remaining 5 places take 0 or 2: ${}^6C_1 \cdot 2^5 = 192$; if the first digit is 2, then the two 1's are among the last 6 positions and the remaining 4 places take 0 or 2: ${}^6C_2 \cdot 2^4 = 240$. Total $= 192 + 240 = 432$.

Exactly two 0's and exactly two 1's: ${}^6C_2 \cdot \frac{5!}{2!3!} = 150$.

Total $= 480 + 432 - 150 = 762$


---

## Q11 · Limits and Derivatives · OK · PDF page 11

Let $\alpha$ and $\beta$ be the real numbers such that


$$
\lim_{x \to 0} \frac{1}{x^3}\left(\frac{\alpha}{2}\int_0^x \frac{1}{1 - t^2}\,dt + \beta x\cos x\right) = 2.
$$


Then the value of $\alpha + \beta$ is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 2.4 (± 0.05)

**Solution:**

$\lim_{x \to 0} \frac{\frac{\alpha}{2}\int_0^x \frac{dt}{1 - t^2} + \beta x\cos x}{x^3} = 2$ $\left(\frac{0}{0}\right)$

Applying L'Hopital's rule:

$\lim_{x \to 0} \frac{\frac{\alpha}{2}\left(\frac{1}{1 - x^2}\right) + \beta x(-\sin x) + \beta\cos x}{3x^2} = 2$

$\lim_{x \to 0} \frac{\frac{\alpha}{2}(1 - x^2)^{-1} - \beta\left(x^2 - \frac{x^4}{3!}\right) + \beta\left(1 - \frac{x^2}{2!}\right)}{3x^2} = 2$

$\lim_{x \to 0} \frac{\frac{\alpha}{2}(1 + x^2) - \beta\left(x^2 - \frac{x^4}{3!}\right) + \beta\left(1 - \frac{x^2}{2!}\right)}{3x^2} = 2$

$\frac{\alpha}{2} + \beta = 0$ ...(1) and $\frac{\frac{\alpha}{2} - \beta - \frac{\beta}{2}}{3} = 2 \Rightarrow \alpha - 3\beta = 12$ ...(2)

Solving (1) and (2), we get $\alpha = \frac{24}{5}$ and $\beta = -\frac{12}{5}$.

$\therefore \alpha + \beta = \frac{12}{5} = 2.4$


---

## Q12 · Sequences and Series · OK · PDF page 12

Let $\mathbb{R}$ denote the set of all real numbers. Let $f: \mathbb{R} \to \mathbb{R}$ be a function such that $f(x) \gt 0$ for all $x \in \mathbb{R}$, and $f(x + y) = f(x)f(y)$ for all $x, y \in \mathbb{R}$.

Let the real numbers $a_1, a_2, \ldots, a_{50}$ be in an arithmetic progression. If $f(a_{31}) = 64f(a_{25})$, and


$$
\sum_{i=1}^{50} f(a_i) = 3(2^{25} + 1),
$$


then the value of


$$
\sum_{i=6}^{30} f(a_i)
$$


is \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 96 (± 0)

**Solution:**

$\because f(x) \gt 0\ \forall x \in \mathbb{R}$ and $f(x + y) = f(x)f(y) \Rightarrow f(x) = a^{kx}$

$\because f(a_{31}) = 64f(a_{25}) \Rightarrow a^{k(a_1 + 30d)} = 64 \cdot a^{k(a_1 + 24d)} \Rightarrow a^{6kd} = 64 = 2^6 \Rightarrow a^k = 2^{\frac{1}{d}}$

$\therefore f(x) = a^{kx} = 2^{\frac{x}{d}}$

$\because \sum_{i=1}^{50} f(a_i) = 3(2^{25} + 1)$

$\Rightarrow 2^{\frac{a_1}{d}} + 2^{\frac{a_2}{d}} + \ldots + 2^{\frac{a_{50}}{d}} = 3(2^{25} + 1)$

$\Rightarrow 2^{\frac{a_1}{d}} + 2^{\frac{a_1 + d}{d}} + \ldots + 2^{\frac{a_1 + 49d}{d}} = 3(2^{25} + 1)$

$\Rightarrow 2^{\frac{a_1}{d}}\left[\frac{2^{50} - 1}{2 - 1}\right] = 3(2^{25} + 1) \Rightarrow 2^{\frac{a_1}{d}}(2^{25} - 1) = 3$ ...(1)

$\sum_{i=6}^{30} f(a_i) = f(a_6) + f(a_7) + \ldots + f(a_{30}) = 2^{\frac{a_6}{d}} + 2^{\frac{a_7}{d}} + \ldots + 2^{\frac{a_{30}}{d}}$

$= 2^{\frac{a_1}{d}}\left[2^5 + 2^6 + \ldots + 2^{29}\right] = 2^{\frac{a_1}{d}} \cdot 2^5(1 + 2^1 + 2^2 + \ldots + 2^{24})$

$= 2^{\frac{a_1}{d}} \cdot 2^5 \cdot 1\left(\frac{2^{25} - 1}{2 - 1}\right) = 32 \times 3 = 96$


---

## Q13 · Differential Equations · OK · PDF page 13

For all $x \gt 0$, let $y_1(x), y_2(x)$, and $y_3(x)$ be the functions satisfying


$$
\frac{dy_1}{dx} - (\sin x)^2 y_1 = 0,\quad y_1(1) = 5,
$$

$$
\frac{dy_2}{dx} - (\cos x)^2 y_2 = 0,\quad y_2(1) = \frac{1}{3},
$$

$$
\frac{dy_3}{dx} - \left(\frac{2 - x^3}{x^3}\right) y_3 = 0,\quad y_3(1) = \frac{3}{5e},
$$


respectively. Then


$$
\lim_{x \to 0^+} \frac{y_1(x)y_2(x)y_3(x) + 2x}{e^{3x}\sin x}
$$


is equal to \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

Adding the three equations after dividing by $y_1, y_2, y_3$ respectively:

$\frac{dy_1}{y_1} + \frac{dy_2}{y_2} + \frac{dy_3}{y_3} = \left(\sin^2 x + \cos^2 x + \frac{2}{x^3} - 1\right)dx$

$\Rightarrow \ln y_1 + \ln y_2 + \ln y_3 = -\frac{1}{x^2} + c \Rightarrow \ln(y_1y_2y_3) = -\frac{1}{x^2} + c$

$\Rightarrow \ln\left(5 \times \frac{1}{3} \times \frac{3}{5e}\right) = -1 + c \Rightarrow -1 = -1 + c \Rightarrow c = 0$

$\therefore y_1y_2y_3 = e^{-\frac{1}{x^2}}$

$\therefore \lim_{x \to 0^+} \frac{y_1y_2y_3 + 2x}{e^{3x}\sin x} = \lim_{x \to 0^+} \frac{e^{-\frac{1}{x^2}} + 2x}{e^{3x} \cdot \frac{\sin x}{x} \cdot x} = \lim_{x \to 0^+} \frac{e^{-\frac{1}{x^2}} + 2x}{x}$

$= \lim_{x \to 0^+}\left(\frac{\frac{1}{x}}{e^{\frac{1}{x^2}}} + 2\right) = 0 + 2 = 2$


---

## Q14 · Statistics · OK · PDF page 14

Consider the following frequency distribution:

<table><tr><th>Value</th><td>4</td><td>5</td><td>8</td><td>9</td><td>6</td><td>12</td><td>11</td></tr><tr><th>Frequency</th><td>5</td><td>$f_1$</td><td>$f_2$</td><td>2</td><td>1</td><td>1</td><td>3</td></tr></table>

Suppose that the sum of the frequencies is 19 and the median of this frequency distribution is 6.

For the given frequency distribution, let $\alpha$ denote the mean deviation about the mean, $\beta$ denote the mean deviation about the median, and $\sigma^2$ denote the variance.

Match each entry in List-I to the correct entry in List-II and choose the correct option.

<table><tr><th>List-I</th><th>List-II</th></tr><tr><td>(P) $7f_1 + 9f_2$ is equal to</td><td>(1) 146</td></tr><tr><td>(Q) $19\alpha$ is equal to</td><td>(2) 47</td></tr><tr><td>(R) $19\beta$ is equal to</td><td>(3) 48</td></tr><tr><td>(S) $19\sigma^2$ is equal to</td><td>(4) 145</td></tr><tr><td></td><td>(5) 55</td></tr></table>

- **(A)** (P) $\to$ (5), (Q) $\to$ (3), (R) $\to$ (2), (S) $\to$ (4)
- **(B)** (P) $\to$ (5), (Q) $\to$ (2), (R) $\to$ (3), (S) $\to$ (1)
- **(C)** (P) $\to$ (5), (Q) $\to$ (3), (R) $\to$ (2), (S) $\to$ (1) ✅
- **(D)** (P) $\to$ (3), (Q) $\to$ (2), (R) $\to$ (5), (S) $\to$ (4)

**Answer:** C

**Solution:**

Sum of frequencies $= 19$: $12 + f_1 + f_2 = 19 \Rightarrow f_1 + f_2 = 7$.

Arranging in order $4, 5, 6, 8, 9, 11, 12$ with frequencies $5, f_1, 1, f_2, 2, 3, 1$: the median is the 10th observation, so $5 + f_1 + 1 = 10 \Rightarrow f_1 = 4$ and $f_2 = 3$.

So $7f_1 + 9f_2 = 28 + 27 = 55$.

$\bar{x} = \frac{\sum x_if_i}{\sum f_i} = \frac{20 + 20 + 6 + 24 + 18 + 33 + 12}{19} = 7$

$\sum f_i|x_i - \bar{x}| = 15 + 8 + 1 + 3 + 4 + 12 + 5 = 48$, so $\alpha = \frac{48}{19}$ and $19\alpha = 48$.

With median $M = 6$: $\sum f_i|x_i - M| = 10 + 4 + 0 + 6 + 6 + 15 + 6 = 47$, so $\beta = \frac{47}{19}$ and $19\beta = 47$.

$\sigma^2 = \frac{\sum f_i(x_i - \bar{x})^2}{\sum f_i} = \frac{5 \times 9 + 4 \times 4 + 1 \times 1 + 3 \times 1 + 2 \times 4 + 3 \times 16 + 1 \times 25}{19} = \frac{146}{19}$, so $19\sigma^2 = 146$.


---

## Q15 · Application of Derivatives · OK · PDF page 15

Let $\mathbb{R}$ denote the set of all real numbers. For a real number $x$, let $[x]$ denote the greatest integer less than or equal to $x$. Let $n$ denote a natural number.

Match each entry in List-I to the correct entry in List-II and choose the correct option.

<table><tr><th>List-I</th><th>List-II</th></tr><tr><td>(P) The minimum value of $n$ for which the function $f(x) = \left[\frac{10x^3 - 45x^2 + 60x + 35}{n}\right]$ is continuous on the interval $[1, 2]$, is</td><td>(1) 8</td></tr><tr><td>(Q) The minimum value of $n$ for which $g(x) = (2n^2 - 13n - 15)(x^3 + 3x)$, $x \in \mathbb{R}$, is an increasing function on $\mathbb{R}$, is</td><td>(2) 9</td></tr><tr><td>(R) The smallest natural number $n$ which is greater than 5, such that $x = 3$ is a point of local minima of $h(x) = (x^2 - 9)^n(x^2 + 2x + 3)$, is</td><td>(3) 5</td></tr><tr><td>(S) Number of $x_0 \in \mathbb{R}$ such that $l(x) = \sum_{k=0}^{4}\left(\sin|x - k| + \cos\left|x - k + \frac{1}{2}\right|\right)$, $x \in \mathbb{R}$, is NOT differentiable at $x_0$, is</td><td>(4) 6</td></tr><tr><td></td><td>(5) 10</td></tr></table>

- **(A)** (P) $\to$ (1), (Q) $\to$ (3), (R) $\to$ (2), (S) $\to$ (5)
- **(B)** (P) $\to$ (2), (Q) $\to$ (1), (R) $\to$ (4), (S) $\to$ (3) ✅
- **(C)** (P) $\to$ (5), (Q) $\to$ (1), (R) $\to$ (4), (S) $\to$ (3)
- **(D)** (P) $\to$ (2), (Q) $\to$ (3), (R) $\to$ (1), (S) $\to$ (5)

**Answer:** B

**Solution:**

(P) Let $y = 10x^3 - 45x^2 + 60x + 35$, $x \in [1, 2]$. $\frac{dy}{dx} = 30x^2 - 90x + 60 = 30(x^2 - 3x + 2) = 30(x-1)(x-2) \leq 0\ \forall x \in [1, 2]$.

$y(1) = 10 - 45 + 60 + 35 = 60$, $y(2) = 80 - 45 \times 4 + 120 + 35 = 55$. So $55 \leq y \leq 60$, and $\left[\frac{y}{9}\right] = 6\ \forall x \in [1, 2]$. $\therefore n_{\min} = 9$.

(Q) $g'(x) = (2n^2 - 13n - 15)(3x^2 + 3)$. For $g(x)$ to be increasing on $\mathbb{R}$: $2n^2 - 13n - 15 \geq 0 \Rightarrow 2n^2 + 2n - 15n - 15 \geq 0 \Rightarrow (2n - 15)(n + 1) \geq 0$, i.e. $n \leq -1$ or $n \geq \frac{15}{2}$. $\therefore n_{\min} = 8$.

(R) $h(x) = (x+3)^n(x-3)^n((x+1)^2 + 2)$. $h(3) = 0$. $h(3^+) \gt 0$, and for a minimum at $x = 3$, $h(3^-)$ must be positive, so $n$ must be even. The smallest such $n \gt 5$ is 6.

(S) $\cos\left|x - k + \frac{1}{2}\right| = \cos\left(x - k + \frac{1}{2}\right)$, so $l(x) = \sum_{k=0}^{4}\sin|x - k| + \sum_{k=0}^{4}\cos\left(x - k + \frac{1}{2}\right)$. The first sum is not differentiable at $0, 1, 2, 3, 4$; the second is always differentiable. The number of values of $x_0$ is 5.


---

## Q16 · Vector Algebra · OK · PDF page 16

Let $\vec{w} = \hat{i} + \hat{j} - 2\hat{k}$, and $\vec{u}$ and $\vec{v}$ be two vectors, such that $\vec{u} \times \vec{v} = \vec{w}$ and $\vec{v} \times \vec{w} = \vec{u}$. Let $\alpha, \beta, \gamma$, and $t$ be real numbers such that


$$
\vec{u} = \alpha\hat{i} + \beta\hat{j} + \gamma\hat{k},\quad -t\alpha + \beta + \gamma = 0,\quad \alpha - t\beta + \gamma = 0,\quad \text{and}\quad \alpha + \beta - t\gamma = 0.
$$


Match each entry in List-I to the correct entry in List-II and choose the correct option.

<table><tr><th>List-I</th><th>List-II</th></tr><tr><td>(P) $|\vec{v}|^2$ is equal to</td><td>(1) 0</td></tr><tr><td>(Q) If $\alpha = \sqrt{3}$, then $\gamma^2$ is equal to</td><td>(2) 1</td></tr><tr><td>(R) If $\alpha = \sqrt{3}$, then $(\beta + \gamma)^2$ is equal to</td><td>(3) 2</td></tr><tr><td>(S) If $\alpha = \sqrt{2}$, then $t + 3$ is equal to</td><td>(4) 3</td></tr><tr><td></td><td>(5) 5</td></tr></table>

- **(A)** (P) $\to$ (2), (Q) $\to$ (1), (R) $\to$ (4), (S) $\to$ (5) ✅
- **(B)** (P) $\to$ (2), (Q) $\to$ (4), (R) $\to$ (3), (S) $\to$ (5)
- **(C)** (P) $\to$ (2), (Q) $\to$ (1), (R) $\to$ (4), (S) $\to$ (3)
- **(D)** (P) $\to$ (5), (Q) $\to$ (4), (R) $\to$ (1), (S) $\to$ (3)

**Answer:** A

**Solution:**

$\vec{w} \cdot \vec{v} = \vec{u} \cdot \vec{v} = \vec{w} \cdot \vec{u} = 0$.

$\vec{v} \times \vec{w} = \vec{u} \Rightarrow (\vec{v} \times \vec{w}) \times \vec{v} = \vec{u} \times \vec{v} \Rightarrow v^2\vec{w} - (\vec{w} \cdot \vec{v})\vec{v} = \vec{w} \Rightarrow v^2\vec{w} = \vec{w} \Rightarrow |\vec{v}|^2 = 1$.

Again $\vec{u} \times \vec{v} = \vec{w}$: $|\vec{u} \times \vec{v}|^2 = w^2 = 6 \Rightarrow u^2v^2 - (\vec{u} \cdot \vec{v})^2 = 6 \Rightarrow u^2 = 6$, so $\alpha^2 + \beta^2 + \gamma^2 = 6$ ...(i)

Also $\vec{u} \cdot \vec{w} = 0 \Rightarrow \alpha + \beta - 2\gamma = 0$ ...(ii)

Now from $-t\alpha + \beta + \gamma = 0$, $\alpha - t\beta + \gamma = 0$, $\alpha + \beta - t\gamma = 0$:

Case I: $\alpha = \beta = \gamma = 0$ (trivial solution) is not possible.

Case II: for non-trivial solutions, $t = -1$ and $t = 2$.

When $t = -1$: $\alpha + \beta + \gamma = 0$ ...(iii), with (ii) and (i): $3\gamma = 0$ and $\alpha = -\beta$ (from (ii) and (iii)). So from (i), $\alpha^2 + \beta^2 + 0 = 6$, $\alpha = \pm\sqrt{3}$.

(P) $\to$ (2), (Q) $\to$ (1), (R) $\to$ (4).

When $t = 2$: $-2\alpha + \beta + \gamma = 0$ ...(A), $\alpha + \beta - 2\gamma = 0$ ...(B), $\alpha - 2\beta + \gamma = 0$ ...(C). Solving (A), (B) and (C) we get $\alpha = \beta = \gamma$. Put in $\alpha^2 + \beta^2 + \gamma^2 = 6$: $\alpha = \pm\sqrt{2}$.

Now (S): when $\alpha = \sqrt{2}$ we have $t + 3 = 2 + 3 = 5$.
