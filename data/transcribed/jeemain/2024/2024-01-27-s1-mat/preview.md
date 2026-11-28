# 27 Jan 2024 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-01-27-s1/careerpoint_que_1733316029.pdf`


---

## Q61 · Relations and Functions · OK · PDF page 17

The function $f : \mathbb{N} - \left\lbrace 1 \right\rbrace \rightarrow \mathbb{N}$; defined by $f(n)$ = the highest prime factor of $n$, is:

- **(A)** Both one-one and onto
- **(B)** Neither one-one nor onto ✅
- **(C)** One-one only
- **(D)** Onto only

**Answer:** B

**Solution:**

Largest prime factors of two different natural numbers can be same so it is many one.

For example $f(6) = 3,\ f(12) = 3$; $f(10) = 5,\ f(15) = 5$

As range of $f(x)$ is set of prime numbers so range of $f(x)$ is proper subset of co-domain so $f$ is into.


---

## Q62 · Differential Equations · OK · PDF page 17

Let $x = x(t)$ and $y = y(t)$ be solutions of the differential equations $\frac{dx}{dt} + ax = 0$ and $\frac{dy}{dt} + by = 0$ respectively, $a, b \in \mathbb{R}$. Given that $x(0) = 2$; $y(0) = 1$ and $3y(1) = 2x(1)$, the value of $t$, for which $x(t) = y(t)$, is :

- **(A)** $\log_3 4$
- **(B)** $\log_{\frac{2}{3}} 2$
- **(C)** $\log_{\frac{4}{3}} 2$ ✅
- **(D)** $\log_4 3$

**Answer:** C

**Solution:**

$\frac{dx}{dt} + ax = 0 \Rightarrow \int \frac{1}{x}\,dx = -\int a\,dt \Rightarrow \ln|x| = -at + c$

$\Rightarrow x = \pm e^c \cdot e^{-at} = \lambda e^{-at}$

$x(0) = 2 \Rightarrow \lambda = 2 \Rightarrow x = 2e^{-at}$ ... (1)

Now, $\frac{dy}{dt} + by = 0 \Rightarrow \int \frac{1}{y}\,dy = -\int b\,dt \Rightarrow \ln y = -bt + c$

$\Rightarrow y = \pm e^c \cdot e^{-bt} = \mu e^{-bt}$; $y(0) = 1 \therefore \mu = 1 \Rightarrow y = e^{-bt}$

$3y(1) = 2x(1) \Rightarrow 3e^{-b} = 2(2e^{-a}) = 4e^{-a} \Rightarrow e^{-b+a} = \frac{4}{3}$

$x(t) = y(t) \Rightarrow e^{-bt} = 2e^{-at} \Rightarrow e^{(-b+a)t} = 2 \Rightarrow \left(\frac{4}{3}\right)^t = 2$

$\Rightarrow t \ln\frac{4}{3} = \ln 2 \Rightarrow t = \log_{\frac{4}{3}} 2$


---

## Q63 · Relations and Functions · OK · PDF page 18

Let $S = \left\lbrace 1, 2, 3, \ldots, 10 \right\rbrace$. Suppose M is the set of all the subsets of S, then the relation $R = \left\lbrace (A, B) : A \cap B \neq \phi;\ A, B \in M \right\rbrace$ is:

- **(A)** Reflexive only
- **(B)** Symmetric and transitive only
- **(C)** Symmetric only ✅
- **(D)** Symmetric and reflexive only

**Answer:** C

> ⚠️ Solution corrected: the source's transitivity counterexample (A={1,2}, B={3,4}, C={2,5}) was garbled; replaced with A={1,2}, B={2,3}, C={3,4}.

**Solution:**

M is the set of subsets of S, so $\phi \in M$.

$\phi \cap \phi = \phi$, but the relation needs $A \cap B \neq \phi$. So, R is not reflexive.

If $(A, B) \in R \Rightarrow A \cap B \neq \phi \Rightarrow B \cap A \neq \phi \Rightarrow (B, A) \in R$. So, R is symmetric.

If $(A, B), (B, C) \in R \Rightarrow A \cap B \neq \phi$ and $B \cap C \neq \phi$, but $A \cap C$ need not be non-empty. So, R is not transitive.

e.g. $A = \left\lbrace 1, 2 \right\rbrace, B = \left\lbrace 2, 3 \right\rbrace, C = \left\lbrace 3, 4 \right\rbrace$: $A \cap B = \left\lbrace 2 \right\rbrace \neq \phi,\ B \cap C = \left\lbrace 3 \right\rbrace \neq \phi$ but $A \cap C = \phi$.

So, option (3) is correct.


---

## Q64 · Limits and Derivatives · OK · PDF page 18

If $a = \lim\limits_{x \to 0} \frac{\sqrt{1 + \sqrt{1 + x^4}} - \sqrt{2}}{x^4}$ and $b = \lim\limits_{x \to 0} \frac{\sin^2 x}{\sqrt{2} - \sqrt{1 + \cos x}}$, then the value of $ab^3$ is :

- **(A)** 30
- **(B)** 32 ✅
- **(C)** 25
- **(D)** 36

**Answer:** B

**Solution:**

$a = \lim\limits_{x \to 0} \frac{1 + \sqrt{1 + x^4} - 2}{x^4\left(\sqrt{1 + \sqrt{1 + x^4}} + \sqrt{2}\right)} = \frac{1}{2\sqrt{2}} \lim\limits_{x \to 0} \frac{\sqrt{1 + x^4} - 1}{x^4}$

$= \frac{1}{2\sqrt{2}} \lim\limits_{x \to 0} \frac{(1 + x^4) - 1}{x^4\left(\sqrt{1 + x^4} + 1\right)} = \frac{1}{2\sqrt{2}}\left(\frac{1}{2}\right) = \frac{1}{4\sqrt{2}}$

$b = \lim\limits_{x \to 0} \frac{(1 - \cos^2 x)\left(\sqrt{2} + \sqrt{1 + \cos x}\right)}{2 - (1 + \cos x)} = \lim\limits_{x \to 0} (1 + \cos x)\left(\sqrt{2} + \sqrt{1 + \cos x}\right)$

$\Rightarrow b = 2(2\sqrt{2}) = 4\sqrt{2}$

So, $ab^3 = \frac{1}{4\sqrt{2}}\left(4\sqrt{2}\right)^3 = 32$

So, option (2) is correct.


---

## Q65 · Conic Sections · OK · PDF page 19

The length of the chord of the ellipse $\frac{x^2}{25} + \frac{y^2}{16} = 1$, whose mid point is $\left(1, \frac{2}{5}\right)$, is equal to :

- **(A)** $\frac{\sqrt{2009}}{5}$
- **(B)** $\frac{\sqrt{1691}}{5}$ ✅
- **(C)** $\frac{\sqrt{1541}}{5}$
- **(D)** $\frac{\sqrt{1741}}{5}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2024-01-27-s1-mat-q65/1.png" alt="ellipse with a chord whose mid point is (1, 2/5)">

$T = S_1 \Rightarrow \frac{x}{25} + \frac{y\left(\frac{2}{5}\right)}{16} = \frac{1}{25} + \frac{4}{16 \times 25}$

$\Rightarrow \frac{x}{25} + \frac{y}{40} = \frac{5}{100} \Rightarrow 4x + \frac{5}{2}y = 5 \Rightarrow 8x + 5y - 10 = 0$

$\frac{x^2}{25} + \frac{y^2}{16} = 1 \Rightarrow (4x)^2 + (5y)^2 = 400$

$\Rightarrow (4x)^2 + (8x - 10)^2 = 400 \Rightarrow 4x^2 + (4x - 5)^2 = 100 \Rightarrow 20x^2 - 40x - 75 = 0 \Rightarrow 4x^2 - 8x - 15 = 0$

$\ell = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} = \sqrt{(x_2 - x_1)^2 + \left\lbrace \frac{10 - 8x_2}{5} - \frac{10 - 8x_1}{5} \right\rbrace^2}$

$= \sqrt{(x_2 - x_1)^2 + \frac{64}{25}(x_2 - x_1)^2} = \sqrt{\frac{89}{25}}\sqrt{(x_1 + x_2)^2 - 4x_1x_2}$

$= \frac{\sqrt{89}}{5}\sqrt{4 + 4 \times \frac{15}{4}} = \frac{1}{5}\sqrt{89} \times \sqrt{19} = \frac{\sqrt{1691}}{5}$


---

## Q66 · Complex Numbers and Quadratic Equations · OK · PDF page 20

If $S = \left\lbrace z \in \mathbb{C} : |z - i| = |z + i| = |z - 1| \right\rbrace$, then $n(S)$ is:

- **(A)** 3
- **(B)** 0
- **(C)** 2
- **(D)** 1 ✅

**Answer:** D

**Solution:**

z will be circumcentre of the triangle with vertices $i, -i$ and 1 (which is unique)

$\Rightarrow z = 0 + 0i$

$\therefore$ Only one element exists in S

<img src="images/jeemain-2024-01-27-s1-mat-q66/1.png" alt="circle through (0, 1), (1, 0), (0, -1) centred at the origin">


---

## Q67 · Matrices · OK · PDF page 20

Consider the matrix $f(x) = \begin{bmatrix} \cos x & -\sin x & 0 \\ \sin x & \cos x & 0 \\ 0 & 0 & 1 \end{bmatrix}$

Given below are two statements :

<strong>Statement I :</strong> $f(-x)$ is the inverse of the matrix $f(x)$.

<strong>Statement II :</strong> $f(x) f(y) = f(x + y)$.

In the light of the above statements, choose the correct answer from the options given below

- **(A)** Both Statement I and Statement II are true ✅
- **(B)** Statement I is false but Statement II is true
- **(C)** Statement I is true but Statement II is false
- **(D)** Both Statement I and Statement II are false

**Answer:** A

**Solution:**

$f(x) f(y) = \begin{bmatrix} \cos x & -\sin x & 0 \\ \sin x & \cos x & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} \cos y & -\sin y & 0 \\ \sin y & \cos y & 0 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} \cos(x + y) & -\sin(x + y) & 0 \\ \sin(x + y) & \cos(x + y) & 0 \\ 0 & 0 & 1 \end{bmatrix} = f(x + y)$

So, statement II is true.

$f(x) f(-x) = f(0) = I$

So, $f(-x)$ is inverse of $f(x)$. So, statement I is true.


---

## Q68 · Permutations and Combinations · OK · PDF page 21

${}^{n-1}C_r = (k^2 - 8)\,{}^{n}C_{r+1}$ if and only if :

- **(A)** $2\sqrt{3} \lt k \lt 3\sqrt{3}$
- **(B)** $2\sqrt{3} \lt k \le 3\sqrt{2}$
- **(C)** $2\sqrt{2} \lt k \lt 2\sqrt{3}$
- **(D)** $2\sqrt{2} \lt k \le 3$ ✅

**Answer:** D

**Solution:**

${}^{n-1}C_r = (k^2 - 8)\frac{n}{r + 1}\,{}^{n-1}C_r$

$k^2 - 8 = \frac{r + 1}{n}$

$0 \lt k^2 - 8 \le 1$

$8 \lt k^2 \le 9$

$2\sqrt{2} \lt k \le 3$ or $-3 \le k \lt -2\sqrt{2}$


---

## Q69 · Three Dimensional Geometry · OK · PDF page 21

The distance of the point $(7, -2, 11)$ from the line $\frac{x - 6}{1} = \frac{y - 4}{0} = \frac{z - 8}{3}$ along the line $\frac{x - 5}{2} = \frac{y - 1}{-3} = \frac{z - 5}{6}$ is :

- **(A)** 12
- **(B)** 21
- **(C)** 14 ✅
- **(D)** 18

**Answer:** C

> ⚠️ Solution corrected: z-component of the vector P - Q was printed as -3λ-3; it is 3-3λ (gives the same λ = -3).

**Solution:**

Let $P(7, -2, 11)$ and line $\frac{x - 6}{1} = \frac{y - 4}{0} = \frac{z - 8}{3}$

Let general point be Q: $\therefore Q \equiv (\lambda + 6, 4, 3\lambda + 8)$ ...(I)

$\therefore \overrightarrow{QP} = (1 - \lambda, -6, 3 - 3\lambda)$

As we have to find distance along $\frac{x - 5}{2} = \frac{y - 1}{-3} = \frac{z - 5}{6}$

$\therefore \frac{1 - \lambda}{2} = \frac{-6}{-3} = \frac{3 - 3\lambda}{6} = 2$

$\therefore 1 - \lambda = 4 \Rightarrow \lambda = -3$

Putting in (I): $Q \equiv (3, 4, -1)$ and $P \equiv (7, -2, 11)$

$\therefore PQ = \sqrt{(3 - 7)^2 + (4 + 2)^2 + (-1 - 11)^2} = \sqrt{16 + 36 + 144} = \sqrt{196} = 14$

Option (3) is correct


---

## Q70 · Conic Sections · OK · PDF page 22

Four distinct points $(2k, 3k), (1, 0), (0, 1)$ and $(0, 0)$ lie on a circle for k equal to :

- **(A)** $\frac{3}{13}$
- **(B)** $\frac{2}{13}$
- **(C)** $\frac{5}{13}$ ✅
- **(D)** $\frac{1}{13}$

**Answer:** C

**Solution:**

General equation of circle is $x^2 + y^2 + 2gx + 2fy + c = 0$

As it passes through $(0, 0), (0, 1), (1, 0)$: $\therefore c = 0$

Now $2g + 1 = 0 \Rightarrow g = -\frac{1}{2}$; $2f + 1 = 0 \Rightarrow f = -\frac{1}{2}$

Hence equation of circle is $x^2 + y^2 - x - y = 0$

Also point $(2k, 3k)$ lies on the circle. $\therefore 4k^2 + 9k^2 - 5k = 0$

$\Rightarrow 13k^2 - 5k = 0 \Rightarrow k = 0, k = \frac{5}{13}$

$\therefore k = \frac{5}{13}$


---

## Q71 · Integrals · OK · PDF page 22

If $\int_0^1 \frac{1}{\sqrt{3 + x} + \sqrt{1 + x}}\,dx = a + b\sqrt{2} + c\sqrt{3}$, where a, b, c are rational numbers, then $2a + 3b - 4c$ is equal to

- **(A)** 10
- **(B)** 8 ✅
- **(C)** 4
- **(D)** 7

**Answer:** B

**Solution:**

Multiply and divide by $\sqrt{3 + x} - \sqrt{1 + x}$:

$\int_0^1 \frac{\sqrt{3 + x} - \sqrt{1 + x}}{2}\,dx = \frac{1}{2}\int_0^1 \left(\sqrt{3 + x} - \sqrt{1 + x}\right)dx$

$= \frac{1}{2}\left[\frac{2}{3}(3 + x)^{3/2} - \frac{2(1 + x)^{3/2}}{3}\right]_0^1 = \frac{1}{3}\left[4^{3/2} - 2^{3/2} - 3^{3/2} + 1\right]$

$= \frac{1}{3}\left[8 - 2\sqrt{2} - 3\sqrt{3} + 1\right] = \frac{1}{3}(9 - 2\sqrt{2} - 3\sqrt{3}) = 3 - \frac{2\sqrt{2}}{3} - \sqrt{3}$

By comparing, we get: $a = 3,\ b = -\frac{2}{3},\ c = -1$

$2a + 3b - 4c = 6 + 3\left(-\frac{2}{3}\right) - 4(-1) = 6 - 2 + 4 = 8$


---

## Q72 · Vector Algebra · OK · PDF page 23

Let $\vec{a} = \hat{i} + 2\hat{j} + \hat{k}$, $\vec{b} = 3(\hat{i} - \hat{j} + \hat{k})$. Let $\vec{c}$ be the vector such that $\vec{a} \times \vec{c} = \vec{b}$ and $\vec{a} \cdot \vec{c} = 3$. Then $\vec{a} \cdot \left((\vec{c} \times \vec{b}) - \vec{b} - \vec{c}\right)$ is equal to :

- **(A)** 24 ✅
- **(B)** 20
- **(C)** 32
- **(D)** 36

**Answer:** A

**Solution:**

$\vec{a} \cdot \vec{c} = 3$ ... (1); $\vec{a} \times \vec{c} = \vec{b}$ ... (2)

Taking cross product of $\vec{a}$ in equation (2): $\vec{a} \times (\vec{a} \times \vec{c}) = \vec{a} \times \vec{b}$

$(\vec{a} \cdot \vec{c})\vec{a} - (\vec{a} \cdot \vec{a})\vec{c} = \vec{a} \times \vec{b}$ ... (3)

$\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & 1 \\ 3 & -3 & 3 \end{vmatrix} = \hat{i}(6 + 3) - \hat{j}(3 - 3) + \hat{k}(-3 - 6) = 9\hat{i} - 9\hat{k}$

$\vec{a} \cdot \vec{a} = 1 + 4 + 1 = 6$

Putting all these values in equation (3): $3(\hat{i} + 2\hat{j} + \hat{k}) - 6\vec{c} = 9\hat{i} - 9\hat{k}$

$\Rightarrow 6\vec{c} = 3\hat{i} + 6\hat{j} + 3\hat{k} - 9\hat{i} + 9\hat{k} = -6\hat{i} + 6\hat{j} + 12\hat{k} \Rightarrow \vec{c} = -\hat{i} + \hat{j} + 2\hat{k}$

$\vec{c} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -1 & 1 & 2 \\ 3 & -3 & 3 \end{vmatrix} = \hat{i}(9) - \hat{j}(-9) + \hat{k}(0) = 9\hat{i} + 9\hat{j}$

$(\vec{c} \times \vec{b}) - \vec{b} - \vec{c} = 9\hat{i} + 9\hat{j} - 3\hat{i} + 3\hat{j} - 3\hat{k} + \hat{i} - \hat{j} - 2\hat{k} = 7\hat{i} + 11\hat{j} - 5\hat{k}$

$\vec{a} \cdot \left((\vec{c} \times \vec{b}) - \vec{b} - \vec{c}\right) = (\hat{i} + 2\hat{j} + \hat{k}) \cdot (7\hat{i} + 11\hat{j} - 5\hat{k}) = 7 + 22 - 5 = 24$


---

## Q73 · Sequences and Series · OK · PDF page 24

The number of common terms in the progressions 4, 9, 14, 19, ......, upto 25<sup>th</sup> term and 3, 6, 9, 12, …, upto 37<sup>th</sup> term is :

- **(A)** 7 ✅
- **(B)** 9
- **(C)** 8
- **(D)** 5

**Answer:** A

**Solution:**

First A.P.: 4, 9, 14, 19, .... upto 25 terms, $d_1 = 5$

$a_{25} = 4 + (25 - 1)5 = 124$. So, A.P. is 4, 9, 14, 19, … 124

Second A.P.: 3, 6, 9, 12, .... upto 37 terms, $d_2 = 3$

$a_{37} = 3 + 36(3) = 111$. So, A.P. is 3, 6, 9, 12, ....., 111

L.C.M. of $d_1$ and $d_2$ = 15

So, A.P. of common terms becomes 9, 24, 39, ….. 99

$a_n = a + (n - 1)d \Rightarrow 99 = 9 + (n - 1)15 \Rightarrow \frac{90}{15} = n - 1 \Rightarrow n = 7$


---

## Q74 · Integrals · OK · PDF page 24

If $(a, b)$ be the orthocentre of the triangle whose vertices are $(1, 2), (2, 3)$ and $(3, 1)$, and $I_1 = \int_a^b x\sin(4x - x^2)\,dx$, $I_2 = \int_a^b \sin(4x - x^2)\,dx$, then $36\frac{I_1}{I_2}$ is equal to :

- **(A)** 80
- **(B)** 72 ✅
- **(C)** 66
- **(D)** 88

**Answer:** B

**Solution:**

Slope of AB = 1.

Altitude through C

<img src="images/jeemain-2024-01-27-s1-mat-q74/1.png" alt="triangle A(1, 2), B(2, 3), C(3, 1)">

$y - 1 = -1(x - 3) \Rightarrow x + y = 4$

Orthocentre $(a, b)$ lies on this $\Rightarrow a + b = 4$ ...(i)

Now, $I_1 = \int_a^b x\sin(4x - x^2)\,dx = \int_a^b (a + b - x)\sin\left(4(a + b - x) - (a + b - x)^2\right)dx$

$= \int_a^b (4 - x)\sin(4x - x^2)\,dx$ {using (i)}

$\Rightarrow I_1 = 4I_2 - I_1 \Rightarrow \frac{I_1}{I_2} = 2 \Rightarrow 36\frac{I_1}{I_2} = 72$


---

## Q75 · Conic Sections · OK · PDF page 25

If the shortest distance of the parabola $y^2 = 4x$ from the centre of the circle $x^2 + y^2 - 4x - 16y + 64 = 0$ is d then, $d^2$ is

- **(A)** 20 ✅
- **(B)** 16
- **(C)** 24
- **(D)** 36

**Answer:** A

**Solution:**

Any normal to $y^2 = 4x$

<img src="images/jeemain-2024-01-27-s1-mat-q75/1.png" alt="parabola y^2 = 4x with normal from circle centre O(2, 8) meeting it at P(4, 4)">

$y = mx - 2m - m^3$

If it passes through $(2, 8)$: $8 = 2m - 2m - m^3 \Rightarrow m = -2$

Foot of normal on parabola: $P(am^2, -2am) \equiv (4, 4)$

$d^2 = OP^2 = (4 - 2)^2 + (4 - 8)^2 = 4 + 16 = 20$


---

## Q76 · Continuity and Differentiability · OK · PDF page 25

Consider the function


$$
f(x) = \begin{cases} \frac{a(7x - 12 - x^2)}{b|x^2 - 7x + 12|}, & x \lt 3 \\ 2^{\frac{\sin(x - 3)}{x - [x]}}, & x \gt 3 \\ b, & x = 3 \end{cases}
$$


Where $[x]$ denotes greatest integer less than or equal to x, if S denotes the set of all ordered pairs $(a, b)$ such that $f(x)$ is continuous at $x = 3$, then the number of elements in S is :

- **(A)** Infinitely many
- **(B)** 2
- **(C)** 1 ✅
- **(D)** 4

**Answer:** C

**Solution:**

If $f(x)$ is continuous at $x = 3 \Rightarrow f(3) = f(3^+) = f(3^-)$

$\Rightarrow b = \lim\limits_{x \to 3^+} 2^{\frac{\sin(x - 3)}{x - [x]}} = \lim\limits_{x \to 3^-} \frac{a(7x - 12 - x^2)}{b|x^2 - 7x + 12|}$

$\lim\limits_{x \to 3^+} 2^{\frac{\sin(x - 3)}{x - [x]}} = \lim\limits_{h \to 0} 2^{\frac{\sin h}{h}} = 2$, so $b = 2$

$(7x - 12 - x^2) = -(x^2 - 7x + 12) = -(x - 3)(x - 4)$; $x^2 - 7x + 12 \gt 0$ for $x \lt 3$

$\Rightarrow (x^2 - 7x + 12)$ will open positive

$\Rightarrow \lim\limits_{x \to 3^-} \frac{a(7x - 12 - x^2)}{b(x^2 - 7x + 12)} = \lim\limits_{x \to 3^-} \frac{-a}{b} = 2$

$\Rightarrow -a = 2b \Rightarrow a = -2b = -4$

$\Rightarrow (a, b) = \left\lbrace (-4, 2) \right\rbrace \Rightarrow$ Only 1 ordered pair


---

## Q77 · Three Dimensional Geometry · OK · PDF page 26

If the shortest distance between the lines $\frac{x - 4}{1} = \frac{y + 1}{2} = \frac{z}{-3}$ and $\frac{x - \lambda}{2} = \frac{y + 1}{4} = \frac{z - 2}{-5}$ is $\frac{6}{\sqrt{5}}$, then the sum of all possible values of $\lambda$ is :

- **(A)** 7
- **(B)** 10
- **(C)** 5
- **(D)** 8 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-01-27-s1-mat-q77/1.png" alt="skew lines through A(4, -1, 0) and B(λ, -1, 2) with directions V1 and V2, common perpendicular PQ">

Shortest distance PQ is given by $\left|\frac{\vec{V_1} \times \vec{V_2}}{|\vec{V_1} \times \vec{V_2}|} \cdot \overrightarrow{AB}\right| = \frac{6}{\sqrt{5}}$

$\vec{V_1} \times \vec{V_2} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & -3 \\ 2 & 4 & -5 \end{vmatrix} = 2\hat{i} - \hat{j} \Rightarrow |\vec{V_1} \times \vec{V_2}| = \sqrt{5}$

$\overrightarrow{AB} = (\lambda - 4)\hat{i} + 2\hat{k}$

$\Rightarrow \left|\frac{2(\lambda - 4)}{\sqrt{5}}\right| = \frac{6}{\sqrt{5}} \Rightarrow |\lambda - 4| = 3$

$\Rightarrow \lambda - 4 = 3$ or $-3 \Rightarrow \lambda = 1$ or 7

$\Rightarrow$ Sum of $\lambda = 8$


---

## Q78 · Straight Lines · OK · PDF page 26

The portion of the line $4x + 5y = 20$ in the first quadrant is trisected by the lines, $L_1$ and $L_2$ passing through the origin. The tangent of an angle between the lines $L_1$ and $L_2$ is:

- **(A)** $\frac{2}{5}$
- **(B)** $\frac{8}{5}$
- **(C)** $\frac{25}{41}$
- **(D)** $\frac{30}{41}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-01-27-s1-mat-q78/1.png" alt="line 4x + 5y - 20 = 0 from (0, 4) to (5, 0) trisected at A and B by lines L1 and L2 through O">

$A_x = \frac{5(1) + 2(0)}{3} = \frac{5}{3},\ A_y = \frac{0(1) + 2(4)}{3} = \frac{8}{3} \Rightarrow A \equiv \left(\frac{5}{3}, \frac{8}{3}\right)$

Similarly, $B \equiv \left(\frac{10}{3}, \frac{4}{3}\right)$

$\Rightarrow$ Slope of AO $= \frac{8}{5}$, Slope of OB $= \frac{2}{5}$

$\tan\theta = \left|\frac{\frac{8}{5} - \frac{2}{5}}{1 + \frac{16}{25}}\right| = \left|\frac{\frac{6}{5}}{\frac{41}{25}}\right| = \frac{30}{41}$


---

## Q79 · Binomial Theorem · OK · PDF page 27

If A denotes the sum of all the coefficients in the expansion of $(1 - 3x + 10x^2)^n$ and B denotes the sum of all the coefficients in the expansion of $(1 + x^2)^n$, then:

- **(A)** $3A = B$
- **(B)** $B = A^3$
- **(C)** $A = 3B$
- **(D)** $A = B^3$ ✅

**Answer:** D

**Solution:**

A = sum of coefficients $= (1 - 3(1) + 10(1)^2)^n = 8^n$ (Putting $x = 1$)

B = Sum of coefficients $= (1 + (1)^2)^n = 2^n$

$\Rightarrow 8^n = (2^3)^n = (2^n)^3 = B^3 \Rightarrow A = B^3$


---

## Q80 · Statistics · OK · PDF page 27

Let $a_1, a_2, \ldots, a_{10}$ be 10 observations such that $\sum_{k=1}^{10} a_k = 50$ and $\sum_{\forall k \lt j} a_k \cdot a_j = 1100$. Then the standard deviation of $a_1, a_2, \ldots, a_{10}$ is equal to:

- **(A)** 5
- **(B)** $\sqrt{115}$
- **(C)** 10
- **(D)** $\sqrt{5}$ ✅

**Answer:** D

**Solution:**

$a_1 + a_2 + a_3 + \ldots + a_{10} = 50$ and $\sum_{\forall k \lt j} a_k a_j = 1100$

$(a_1 + a_2 + \ldots + a_{10})^2 = 2500 \Rightarrow \sum_{i=1}^{10} a_i^2 + 2\sum_{k \lt j} a_k a_j = 2500$

$\Rightarrow \sum_{i=1}^{10} a_i^2 = 2500 - 2(1100) = 300$

Standard deviation $\sigma = \sqrt{\frac{\sum a_i^2}{10} - \left(\frac{\sum a_k}{10}\right)^2} = \sqrt{\frac{300}{10} - \left(\frac{50}{10}\right)^2} = \sqrt{30 - 25} = \sqrt{5}$


---

## Q81 · Application of Integrals · OK · PDF page 28

Let the area of region $\left\lbrace (x, y) : x - 2y + 4 \ge 0,\ x + 2y^2 \ge 0,\ x + 4y^2 \le 8,\ y \ge 0 \right\rbrace$ be $\frac{m}{n}$, where m and n are coprime numbers. Then $m + n$ is equal to \_\_\_\_\_\_.


**Answer:** 119 (± 0)

**Solution:**

<img src="images/jeemain-2024-01-27-s1-mat-q81/1.png" alt="region bounded by x - 2y + 4 = 0, x = -2y^2, x = 8 - 4y^2 and y = 0, shaded">

Area between these curves will be

$\int_{-2}^{-1}\left(-\sqrt{\frac{-x}{2}} + \frac{x + 4}{2}\right)dx + \int_{-1}^{0}\left(\sqrt{\frac{8 - x}{4}} - \sqrt{\frac{-x}{2}}\right)dx + \int_0^8 \sqrt{\frac{8 - x}{4}}\,dx = \frac{107}{12} = \frac{m}{n}$

$\Rightarrow m + n = 119$


---

## Q82 · Continuity and Differentiability · OK · PDF page 28

Let $f(x) = x^3 + x^2 f'(1) + x f''(2) + f'''(3),\ x \in \mathbb{R}$. Then $f'(10)$ is equal to \_\_\_\_\_\_.


**Answer:** 202 (± 0)

**Solution:**

$f'(x) = 3x^2 + 2x f'(1) + f''(2)$

$f''(x) = 6x + 2f'(1)$

$f'''(x) = 6 \Rightarrow f'''(3) = 6$

$f''(2) = 12 + 2f'(1)$ ...(1)

$f'(1) = 3 + 2f'(1) + f''(2)$ ...(2)

Adding (1) & (2): $0 = 15 + 3f'(1) \Rightarrow f'(1) = -5$

$f''(2) = 12 - 10 = 2$

Now $f'(10) = 300 + 20(-5) + 2 = 300 - 100 + 2 = 202$


---

## Q83 · Trigonometric Functions · OK · PDF page 29

Let the set of all $a \in \mathbb{R}$ such that the equation $\cos 2x + a\sin x = 2a - 7$ has a solution be $[p, q]$ and $r = \tan 9^\circ - \tan 27^\circ - \frac{1}{\cot 63^\circ} + \tan 81^\circ$, then pqr is equal to \_\_\_\_\_\_.


**Answer:** 48 (± 0)

**Solution:**

$\cos 2x + a\sin x = 2a - 7 \Rightarrow 1 - 2\sin^2 x + a\sin x = 2a - 7$

Let $\sin x = t$: $2t^2 - at + 2a - 8 = 0$

$\Rightarrow (t - 2)(2t + 4 - a) = 0 \Rightarrow a = 2\sin x + 4$

$\therefore a \in [2, 6] \Rightarrow p = 2$ and $q = 6$

Now $\tan\theta + \cot\theta = 2\,\text{cosec}\,2\theta$

$r = 2\,\text{cosec}\,18^\circ - 2\,\text{cosec}\,54^\circ = 2\left[\frac{4}{\sqrt{5} - 1} - \frac{4}{\sqrt{5} + 1}\right] = 8 \times \frac{2}{5 - 1} = 4$

$\therefore pqr = 2 \times 6 \times 4 = 48$


---

## Q84 · Differential Equations · OK · PDF page 29

If the solution of the differential equation $(2x + 3y - 2)\,dx + (4x + 6y - 7)\,dy = 0$, $y(0) = 3$, is $\alpha x + \beta y + 3\log_e|2x + 3y - \gamma| = 6$, then $\alpha + 2\beta + 3\gamma$ is equal to \_\_\_\_\_\_.


**Answer:** 29 (± 0)

**Solution:**

$\frac{dy}{dx} = -\left(\frac{2x + 3y - 2}{4x + 6y - 7}\right)$

Let $2x + 3y = t \Rightarrow 2 + 3\frac{dy}{dx} = \frac{dt}{dx}$

$\frac{1}{3}\left[\frac{dt}{dx} - 2\right] = -\left(\frac{t - 2}{2t - 7}\right) \Rightarrow \frac{dt}{dx} = 2 - \frac{3t - 6}{2t - 7} = \frac{t - 8}{2t - 7}$

$\int \left(\frac{2t - 7}{t - 8}\right)dt = \int dx \Rightarrow \int 2\,dt + \int \frac{9}{t - 8}\,dt = \int dx$

$\Rightarrow 2t + 9\ln|t - 8| = x + c \Rightarrow 2(2x + 3y) + 9\ln|2x + 3y - 8| = x + c$

$\because y(0) = 3 \Rightarrow c = 18$

$\Rightarrow 3x + 6y + 9\ln|2x + 3y - 8| = 18 \Rightarrow x + 2y + 3\ln|2x + 3y - 8| = 6$

$\Rightarrow \alpha = 1, \beta = 2, \gamma = 8$

Now $\alpha + 2\beta + 3\gamma = 1 + 4 + 24 = 29$


---

## Q85 · Probability · OK · PDF page 30

A fair die is tossed repeatedly until a six is obtained. Let X denote the number of tosses required and let $a = P(X = 3)$, $b = P(X \ge 3)$ and $c = P(X \ge 6 \mid X \gt 3)$. Then $\frac{b + c}{a}$ is equal to \_\_\_\_\_\_.


**Answer:** 12 (± 0)

**Solution:**

$P(A) = \frac{1}{6}$ (obtaining a six), $P(\bar{A}) = \frac{5}{6}$ (not obtaining a six)

$a = P(X = 3) = \frac{5}{6} \times \frac{5}{6} \times \frac{1}{6} = \frac{25}{216} = \frac{5^2}{6^3}$

$b = P(X \ge 3) = \frac{5}{6} \times \frac{5}{6} \times \frac{1}{6} + \left(\frac{5}{6}\right)^3 \times \frac{1}{6} + \left(\frac{5}{6}\right)^4 \times \frac{1}{6} + \ldots$

It is a G.P. with first term $\frac{25}{216}$ and common ratio $\frac{5}{6}$ $\Rightarrow b = \frac{\frac{25}{216}}{1 - \frac{5}{6}} = \frac{25}{36} = \left(\frac{5}{6}\right)^2$

$c = P\left(\frac{X \ge 6}{X \gt 3}\right) = \frac{P(X \ge 6 \cap X \gt 3)}{P(X \gt 3)} = \frac{P(X \ge 6)}{P(X \gt 3)}$

$P(X \gt 3) = \left(\frac{5}{6}\right)^3 \times \frac{1}{6} + \left(\frac{5}{6}\right)^4 \times \frac{1}{6} + \ldots = \frac{\frac{5^3}{6^4}}{1 - \frac{5}{6}} = \frac{5^3}{6^3}$

$P(X \ge 6) = \left(\frac{5}{6}\right)^5 \times \frac{1}{6} + \left(\frac{5}{6}\right)^6 \times \frac{1}{6} + \ldots = \frac{\frac{5^5}{6^6}}{1 - \frac{5}{6}} = \frac{5^5}{6^5}$

$c = \frac{5^5/6^5}{5^3/6^3} = \frac{5^2}{6^2} = \left(\frac{5}{6}\right)^2$

$\frac{b + c}{a} = \frac{\frac{25}{36} + \frac{25}{36}}{\frac{25}{216}} = 2 \times \frac{25}{36} \times \frac{216}{25} = 12$


---

## Q86 · Vector Algebra · OK · PDF page 30

The least positive integral value of $\alpha$, for which the angle between the vectors $\alpha\hat{i} - 2\hat{j} + 2\hat{k}$ and $\alpha\hat{i} + 2\alpha\hat{j} - 2\hat{k}$ is acute, is \_\_\_\_\_\_


**Answer:** 5 (± 0)

**Solution:**

$(\alpha\hat{i} - 2\hat{j} + 2\hat{k}) \cdot (\alpha\hat{i} + 2\alpha\hat{j} - 2\hat{k}) \gt 0$

$\alpha^2 - 4\alpha - 4 \gt 0 \Rightarrow (\alpha - 2)^2 \gt 8$

$(\alpha - 2 - 2\sqrt{2})(\alpha - 2 + 2\sqrt{2}) \gt 0$

$\alpha \in (-\infty, 2 - 2\sqrt{2}) \cup (2 + 2\sqrt{2}, \infty)$

$\Rightarrow$ Least positive integral value of $\alpha$ is 5


---

## Q87 · Complex Numbers and Quadratic Equations · OK · PDF page 31

If $\alpha$ satisfies the equation $x^2 + x + 1 = 0$ and $(1 + \alpha)^7 = A + B\alpha + C\alpha^2$, $A, B, C \ge 0$ then $5(3A - 2B - C)$ is equal to \_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$\alpha = \omega, \omega^2$

If $\alpha = \omega$: $(1 + \alpha)^7 = (1 + \omega)^7 = (-\omega^2)^7 = -\omega^{14} = -\omega^2 = 1 + \omega = A + B\omega + C\omega^2$

$A = 1, B = 1, C = 0$

$5(3A - 2B - C) = 5(3 - 2 - 0) = 5$


---

## Q88 · Continuity and Differentiability · OK · PDF page 31

Let for a differentiable function $f : (0, \infty) \rightarrow \mathbb{R}$, $f(x) - f(y) \ge \log_e\left(\frac{x}{y}\right) + x - y,\ \forall\, x, y \in (0, \infty)$. Then $\sum_{n=1}^{20} f'\left(\frac{1}{n^2}\right)$ is equal to \_\_\_\_\_\_


**Answer:** 2890 (± 0)

> ⚠️ Solution corrected: the source stated the swapped inequality as f(y) - f(x) ≤ ln(y/x) + y - x; rewritten from the given inequality with x and y interchanged.

**Solution:**

Put $x \rightarrow x + h$ and $y \rightarrow x$, where $h \gt 0$

$\Rightarrow f(x + h) - f(x) \ge \ln\left(\frac{x + h}{x}\right) + h \Rightarrow \frac{f(x + h) - f(x)}{h} \ge \frac{\ln\left(1 + \frac{h}{x}\right)}{h} + 1$

$\Rightarrow f'(x) \ge \frac{1}{x} + 1$ ... (i)

$\because f(y) - f(x) \ge \ln\left(\frac{y}{x}\right) + y - x$; put $y \rightarrow x$, $x \rightarrow x + h$, where $h \gt 0$

$\Rightarrow f(x) - f(x + h) \ge \ln\left(\frac{x}{x + h}\right) - h \Rightarrow f(x + h) - f(x) \le \ln\left(\frac{x + h}{x}\right) + h$

$\frac{f(x + h) - f(x)}{h} \le \frac{\ln\left(1 + \frac{h}{x}\right)}{h} + 1 \Rightarrow f'(x) \le \frac{1}{x} + 1$ ... (ii)

From (i) and (ii), $f'(x) = 1 + \frac{1}{x} = \frac{x + 1}{x}$

$\Rightarrow f'\left(\frac{1}{n^2}\right) = n^2 + 1$

$\Rightarrow \sum_{n=1}^{20} f'\left(\frac{1}{n^2}\right) = 20 + \frac{20 \times 21 \times 41}{6} = 2890$


---

## Q89 · Sequences and Series · OK · PDF page 32

If $8 = 3 + \frac{1}{4}(3 + p) + \frac{1}{4^2}(3 + 2p) + \frac{1}{4^3}(3 + 3p) + \ldots \infty$, then the value of p is \_\_\_\_\_\_


**Answer:** 9 (± 0)

**Solution:**

$S = 3 + \frac{1}{4}(3 + p) + \frac{1}{4^2}(3 + 2p) + \frac{1}{4^3}(3 + 3p) + \ldots \infty$

$8 = \frac{3}{1 - \frac{1}{4}} + \frac{p \cdot \frac{1}{4}}{\left(1 - \frac{1}{4}\right)^2}$

(sum of infinite terms of A.G.P. $= \frac{a}{1 - r} + \frac{dr}{(1 - r)^2}$)

$\Rightarrow \frac{4p}{9} = 4 \Rightarrow p = 9$


---

## Q90 · Matrices · OK · PDF page 32

Let $A = \begin{bmatrix} 2 & 0 & 1 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{bmatrix}$, $B = [B_1, B_2, B_3]$, where $B_1, B_2, B_3$ are column matrices and $AB_1 = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$, $AB_2 = \begin{bmatrix} 2 \\ 3 \\ 0 \end{bmatrix}$, $AB_3 = \begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix}$.

If $\alpha = |B|$ and $\beta$ is the sum of all the diagonal elements of B, then $\alpha^3 + \beta^3$ is equal to \_\_\_\_\_\_


**Answer:** 28 (± 0)

**Solution:**

$|A| = 1$

$A^{-1} = \text{adj}(A) = \begin{bmatrix} 1 & -1 & -1 \\ 0 & 1 & 0 \\ -1 & 1 & 2 \end{bmatrix}^T = \begin{bmatrix} 1 & 0 & -1 \\ -1 & 1 & 1 \\ -1 & 0 & 2 \end{bmatrix}$

$\Rightarrow B_1 = A^{-1}\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \\ -1 \end{bmatrix}$, $B_2 = A^{-1}\begin{bmatrix} 2 \\ 3 \\ 0 \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix}$, $B_3 = A^{-1}\begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 \\ 0 \\ -1 \end{bmatrix}$

$\Rightarrow B = \begin{bmatrix} 1 & 2 & 2 \\ -1 & 1 & 0 \\ -1 & -2 & -1 \end{bmatrix}$

$\Rightarrow \beta = 1, \alpha = 3 \Rightarrow \alpha^3 + \beta^3 = 27 + 1 = 28$
