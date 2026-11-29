# 27 Jul 2022 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-07-27-s1/resonance_Mathematics.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 2

Let $R_1$ and $R_2$ be two relations defined on $\mathbb{R}$ by

$a\,R_1\,b \Leftrightarrow ab \ge 0$ and $a\,R_2\,b \Leftrightarrow a \ge b$

Then,

- **(A)** $R_1$ is an equivalence relation but not $R_2$
- **(B)** $R_2$ is an equivalence relation but not $R_1$
- **(C)** both $R_1$ and $R_2$ are equivalence relations
- **(D)** neither $R_1$ nor $R_2$ is an equivalence relation ✅

**Answer:** D

**Solution:**

$\because (a, a) \in R_1$ as $a \cdot a \ge 0\ \forall\, a \in \mathbb{R}$

$\Rightarrow R_1$ is reflexive

If $(a, b) \in R_1$ then $(b, a)$ also belongs to $R_1$

as $ab \ge 0 \Rightarrow ba \ge 0$

$\Rightarrow R_1$ is symmetric

$(-1, 0) \in R_1,\ (0, 1) \in R_1$, but $(-1, 1) \notin R_1$

$\Rightarrow R_1$ is not transitive

$\Rightarrow R_1$ is not equivalence

Now if $b \ge a$ then it is not necessary that $a \ge b$

$\Rightarrow$ if $(a, b) \in R_2$ then $(b, a)$ may not be in $R_2$

$\Rightarrow R_2$ is not equivalence


---

## Q2 · Relations and Functions · OK · PDF page 2

Let $f, g : \mathbb{N} - \{1\} \to \mathbb{N}$ be functions defined by $f(a) = \alpha$, where $\alpha$ is the maximum of the powers of those primes $p$ such that $p^{\alpha}$ divides $a$, and $g(a) = a + 1$, for all $a \in \mathbb{N} - \{1\}$. Then, the function $f + g$ is

- **(A)** one-one but not onto
- **(B)** onto but not one-one
- **(C)** both one-one and onto
- **(D)** neither one-one nor onto ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q3 · Complex Numbers and Quadratic Equations · OK · PDF page 3

Let the minimum value $v_0$ of $v = |z|^2 + |z - 3|^2 + |z - 6i|^2$, $z \in \mathbb{C}$ is attained at $z = z_0$. Then $\left|2z_0^2 - \bar{z}_0^3 + 3\right|^2 + v_0^2$ is equal to

- **(A)** 1000 ✅
- **(B)** 1024
- **(C)** 1105
- **(D)** 1196

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q4 · Matrices · OK · PDF page 3

Let $A = \begin{pmatrix} 1 & 2 \\ -2 & -5 \end{pmatrix}$. Let $\alpha, \beta \in \mathbb{R}$ be such that $\alpha A^2 + \beta A = 2I$. Then $\alpha + \beta$ is equal to

- **(A)** -10
- **(B)** -6
- **(C)** 6
- **(D)** 10 ✅

**Answer:** D

**Solution:**

$|A - \lambda I| = \begin{vmatrix} 1 - \lambda & 2 \\ -2 & -5 - \lambda \end{vmatrix} = 0$

$\Rightarrow (\lambda - 1)(\lambda + 5) + 4 = 0$

$\Rightarrow \lambda^2 + 4\lambda - 1 = 0$

$\Rightarrow A^2 + 4A - I = 0$ by C-H theorem

$\Rightarrow 2A^2 + 8A = 2I$

$\alpha = 2,\ \beta = 8$

$\alpha + \beta = 10$


---

## Q5 · Binomial Theorem · OK · PDF page 3

The remainder when $(2021)^{2022} + (2022)^{2021}$ is divided by 7 is

- **(A)** 0 ✅
- **(B)** 1
- **(C)** 2
- **(D)** 6

**Answer:** A

**Solution:**

$(2023 - 2)^{2022} + (2023 - 1)^{2021}$

$\Rightarrow (7k_1 - 2)^{2022} + (7k_1 - 1)^{2021}$

Remainder $= 2^{2022} - 1$

$= (8)^{674} - 1 = (7 + 1)^{674} - 1$

Remainder $= 1 - 1 = 0$


---

## Q6 · Sequences and Series · OK · PDF page 3

Suppose $a_1, a_2, \ldots, a_n, \ldots$ be an arithmetic progression of natural numbers. If the ratio of the sum of first five terms to the sum of first nine terms of the progression is $5 : 17$ and $110 \lt a_{15} \lt 120$, then the sum of the first ten terms of the progression is equal to

- **(A)** 290
- **(B)** 380 ✅
- **(C)** 460
- **(D)** 510

**Answer:** B

**Solution:**

$S_5 = \frac{5}{2}[2a + 4d] = 5a + 10d$

$S_9 = \frac{9}{2}[2a + 8d] = 9a + 36d$

Now $\frac{S_5}{S_9} = \frac{5}{17} \Rightarrow \frac{5a + 10d}{9a + 36d} = \frac{5}{17}$

$\Rightarrow 17a + 34d = 9a + 36d$

$\Rightarrow 8a = 2d \Rightarrow d = 4a$

Now $a_{15} = a + 14d = 57a$

given $110 \lt a_{15} \lt 120 \Rightarrow 110 \lt 57a \lt 120$

$\Rightarrow 1.929 \lt a \lt 2.105$

$a = 2,\ d = 8$

Now $S_{10} = \frac{10}{2}[2 \times 2 + (10 - 1)8] = 380$


---

## Q7 · Integrals · OK · PDF page 4

Let $f : \mathbb{R} \to \mathbb{R}$ be a function defined as $f(x) = a\sin\left(\frac{\pi[x]}{2}\right) + [2 - x]$, $a \in \mathbb{R}$, where $[t]$ is the greatest integer less than or equal to $t$. If $\lim_{x \to -1} f(x)$ exists, then the value of $\int_0^4 f(x)\,dx$ is equal to

- **(A)** -1
- **(B)** -2 ✅
- **(C)** 1
- **(D)** 2

**Answer:** B

**Solution:**

$\lim_{x \to -1^+} f(x) = a\sin\left(\frac{-\pi}{2}\right) + 2 = -a + 2$

$\lim_{x \to -1^-} f(x) = 0 + 3 = 3$

$\lim_{x \to -1} f(x)$ exist $\therefore -a + 2 = 3 \Rightarrow a = -1$

$\therefore f(x) = -\sin\left(\frac{\pi}{2}[x]\right) + 2 + [-x]$

Now $\int_0^4 f(x)dx = \int_0^1 f(x)dx + \int_1^2 f(x)dx + \int_2^3 f(x)dx + \int_3^4 f(x)dx$

$= \int_0^1 (0 + 2 - 1)dx + \int_1^2 (-1 + 2 - 2)dx + \int_2^3 (0 + 2 - 3)dx + \int_3^4 (1 + 2 - 4)dx$

$= (1 - 0) - 1(2 - 1) - (3 - 2) - (4 - 3)$

$= 1 - 1 - 1 - 1 = -2$


---

## Q8 · Integrals · OK · PDF page 5

Let $I = \int_{\pi/4}^{\pi/3}\left(\frac{8\sin x - \sin 2x}{x}\right)dx$. Then

- **(A)** $\frac{\pi}{2} \lt I \lt \frac{3\pi}{4}$
- **(B)** $\frac{\pi}{5} \lt I \lt \frac{5\pi}{12}$
- **(C)** $\frac{5\pi}{12} \lt I \lt \frac{\sqrt{2}}{3}\pi$ ✅
- **(D)** $\frac{3\pi}{4} \lt I \lt \pi$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q9 · Application of Integrals · OK · PDF page 5

The area of the smaller region enclosed by the curves $y^2 = 8x + 4$ and $x^2 + y^2 + 4\sqrt{3}x - 4 = 0$ is equal to

- **(A)** $\frac{1}{3}(2 - 12\sqrt{3} + 8\pi)$
- **(B)** $\frac{1}{3}(2 - 12\sqrt{3} + 6\pi)$
- **(C)** $\frac{1}{3}(4 - 12\sqrt{3} + 8\pi)$ ✅
- **(D)** $\frac{1}{3}(4 - 12\sqrt{3} + 6\pi)$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q10 · Differential Equations · OK · PDF page 5

Let $y = y_1(x)$ and $y = y_2(x)$ be two distinct solutions of the differential equation $\frac{dy}{dx} = x + y$, with $y_1(0) = 0$ and $y_2(0) = 1$ respectively. Then, the number of points of intersection of $y = y_1(x)$ and $y = y_2(x)$ is

- **(A)** 0 ✅
- **(B)** 1
- **(C)** 2
- **(D)** 3

**Answer:** A

**Solution:**

Given equation is $\frac{dy}{dx} = x + y$

$\frac{dy}{dx} - y = x$

I.F. $= e^{-x}$ and solution $y \cdot e^{-x} = \int x e^{-x}dx + c$

$ye^{-x} = -x e^{-x} + e^{-x} + c$

$y = -x + 1 + ce^x$

given $y_1(0) = 0$ $\therefore 0 = 0 + 1 + c \Rightarrow c = -1$

$\therefore y_1(x) = 1 - x - e^x$

and $y_2(0) = 1$ $\therefore 1 = 0 + 1 + c \Rightarrow c = 0$

$\therefore y_2(x) = -x + 1$

for point of intersection

$1 - x - e^x = 1 - x$

$e^x = 0$ not possible

No point of intersection


---

## Q11 · Conic Sections · OK · PDF page 6

Let $P(a, b)$ be a point on the parabola $y^2 = 8x$ such that the tangent at $P$ passes through the centre of the circle $x^2 + y^2 - 10x - 14y + 65 = 0$. Let $A$ be the product of all possible values of $a$ and $B$ be the product of all possible values of $b$. Then the value of $A + B$ is equal to

- **(A)** 0
- **(B)** 25
- **(C)** 40
- **(D)** 65 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q12 · Vector Algebra · OK · PDF page 6

Let $\vec{a} = \alpha\hat{i} + \hat{j} + \beta\hat{k}$ and $\vec{b} = 3\hat{i} - 5\hat{j} + 4\hat{k}$ be two vectors, such that $\vec{a} \times \vec{b} = -\hat{i} + 9\hat{j} + 12\hat{k}$. Then the projection of $\vec{b} - 2\vec{a}$ on $\vec{b} + \vec{a}$ is equal to

- **(A)** 2
- **(B)** $\frac{39}{5}$
- **(C)** 9
- **(D)** $\frac{46}{5}$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q13 · Vector Algebra · OK · PDF page 6

Let $\vec{a} = 2\hat{i} - \hat{j} + 5\hat{k}$ and $\vec{b} = \alpha\hat{i} + \beta\hat{j} + 2\hat{k}$. If $\left((\vec{a} \times \vec{b}) \times \hat{i}\right) \cdot \hat{k} = \frac{23}{2}$, then $\left|\vec{b} \times 2\hat{j}\right|$ is equal to

- **(A)** 4
- **(B)** 5 ✅
- **(C)** $\sqrt{21}$
- **(D)** $\sqrt{17}$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q14 · Probability · OK · PDF page 7

Let $S$ be the sample space of all five digit numbers. If $p$ is the probability that a randomly selected number from $S$, is a multiple of 7 but not divisible by 5, then $9p$ is equal to

- **(A)** 1.0146
- **(B)** 1.2085
- **(C)** 1.0285 ✅
- **(D)** 1.1521

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q15 · Trigonometric Functions · OK · PDF page 7

Let a vertical tower $AB$ of height $2h$ stands on a horizontal ground. Let from a point $P$ on the ground a man can see upto height $h$ of the tower with an angle of elevation $2\alpha$. When from $P$, he moves a distance $d$ in the direction of $\overrightarrow{AP}$, he can see the top $B$ of the tower with an angle of elevation $\alpha$. If $d = \sqrt{7}\,h$, then $\tan\alpha$ is equal to

- **(A)** $\sqrt{5} - 2$
- **(B)** $\sqrt{3} - 1$
- **(C)** $\sqrt{7} - 2$ ✅
- **(D)** $\sqrt{7} - \sqrt{3}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2022-07-27-s1-mat-q15/1.png" alt="Vertical tower AD on horizontal ground A, C, E with B on AD such that AB = h and BD = h. The angle of elevation of B from C is 2 alpha, with AC = x. The angle of elevation of D from E is alpha, with CE = root 7 times h.">

in $\triangle ABC$, $\tan 2\alpha = \frac{h}{x}$

in $\triangle ADE$, $\tan\alpha = \frac{2h}{x + \sqrt{7}h}$

$\therefore \tan\alpha = \dfrac{2h}{\frac{h}{\tan 2\alpha} + \sqrt{7}h} = \dfrac{2\tan 2\alpha}{1 + \sqrt{7}\tan 2\alpha}$

$\Rightarrow t = \dfrac{\frac{4t}{1 - t^2}}{1 + \sqrt{7}\,\frac{2t}{1 - t^2}} = \dfrac{4t}{1 - t^2 + 2\sqrt{7}t}$

$\Rightarrow 1 - t^2 + 2\sqrt{7}t = 4$

$\Rightarrow t^2 - 2\sqrt{7}t + 3 = 0$

$t = \frac{2\sqrt{7} \pm \sqrt{28 - 12}}{2} = \frac{2\sqrt{7} \pm 4}{2} = \sqrt{7} \pm 2$


---

## Q16 · Sets · OK · PDF page 8

$(p \wedge r) \Leftrightarrow (p \wedge (\sim q))$ is equivalent to $(\sim p)$ when $r$ is

- **(A)** $p$
- **(B)** $\sim p$
- **(C)** $q$ ✅
- **(D)** $\sim q$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q17 · Three Dimensional Geometry · OK · PDF page 8

If the plane $P$ passes through the intersection of two mutually perpendicular planes $2x + ky - 5z = 1$ and $3kx - ky + z = 5$, $k \lt 3$ and intercepts a unit length on positive $x$-axis, then the intercept made by the plane $P$ on the $y$-axis is

- **(A)** $\frac{1}{11}$
- **(B)** $\frac{5}{11}$
- **(C)** 6
- **(D)** 7 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q18 · Straight Lines · OK · PDF page 8

Let $A(1, 1)$, $B(-4, 3)$, $C(-2, -5)$ be vertices of a triangle $ABC$, $P$ be a point on side $BC$, and $\Delta_1$ and $\Delta_2$ be the areas of triangles $APB$ and $ABC$, respectively. If $\Delta_1 : \Delta_2 = 4 : 7$, then the area enclosed by the lines $AP$, $AC$ and the $x$-axis is

- **(A)** $\frac{1}{4}$
- **(B)** $\frac{3}{4}$
- **(C)** $\frac{1}{2}$ ✅
- **(D)** 1

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q19 · Conic Sections · OK · PDF page 9

If the circle $x^2 + y^2 - 2gx + 6y - 19c = 0$, $g, c \in \mathbb{R}$ passes through the point $(6, 1)$ and its centre lies on the line $x - 2cy = 8$, then the length of intercept made by the circle on $x$-axis is

- **(A)** $\sqrt{11}$
- **(B)** 4
- **(C)** 3
- **(D)** $2\sqrt{23}$ ✅

**Answer:** D

**Solution:**

Circle is $x^2 + y^2 - 2gx + 6y - 19c = 0$

it passes through $(6, 1)$ $\therefore 36 + 1 - 12g + 6 - 19c = 0$

$12g + 19c = 43$ ...... (1)

line $x - 2cy = 8$ passes through Centre $(g, -3)$

$\therefore g + 6c = 8$ ...... (2)

by (1) & (2) $g = 2,\ c = 1$

$\therefore$ circle is $x^2 + y^2 - 4x + 6y - 19 = 0$

$\therefore x$-intercept $= 2\sqrt{g^2 - c} = 2\sqrt{4 + 19} = 2\sqrt{23}$


---

## Q20 · Application of Derivatives · OK · PDF page 10

Let a function $f : \mathbb{R} \to \mathbb{R}$ be defined as :

$f(x) = \begin{cases} \int_0^x (5 - |t - 3|)\,dt, & x \gt 4 \\ x^2 + bx, & x \le 4 \end{cases}$

where $b \in \mathbb{R}$. If $f$ is continuous at $x = 4$, then which of the following statements is <b>NOT</b> true?

- **(A)** $f$ is not differentiable at $x = 4$
- **(B)** $f'(3) + f'(5) = \frac{35}{4}$
- **(C)** $f$ is increasing in $\left(-\infty, \frac{1}{8}\right) \cup (8, \infty)$ ✅
- **(D)** $f$ has a local minima at $x = \frac{1}{8}$

**Answer:** C

**Solution:**

$\because f(x)$ is cont. at $x = 4$

$\Rightarrow f(4^-) = f(4^+)$

$\Rightarrow 16 + 4b = \int_0^4 (5 - |t - 3|)dt$

$= \int_0^3 (2 + t)dt + \int_3^4 (8 - t)dt$

$= \left(2t + \frac{t^2}{2}\right)_0^3 + \left(8t - \frac{t^2}{2}\right)_3^4$

$= 6 + \frac{9}{2} - 0 + (32 - 8) - \left(24 - \frac{9}{2}\right)$

$\Rightarrow 16 + 4b = 15 \Rightarrow b = \frac{-1}{4}$

$\Rightarrow f(x) = \begin{cases} \int_0^x (5 - |t - 3|)dt, & x \gt 4 \\ x^2 - \frac{x}{4}, & x \le 4 \end{cases}$

$\Rightarrow f'(x) = \begin{cases} 5 - |x - 3|, & x \gt 4 \\ 2x - \frac{1}{4}, & x \le 4 \end{cases} \Rightarrow f'(x) = \begin{cases} 8 - x, & x \gt 4 \\ 2x - \frac{1}{4}, & x \le 4 \end{cases}$

$f'(x) \lt 0 \Rightarrow x \in \left(-\infty, \frac{1}{8}\right) \cup (8, \infty)$

$f'(3) + f'(5) = 6 - \frac{1}{4} + 3 = \frac{35}{4}$

$(f(x))_{\min} \to -\infty$


---

## Q21 · Inverse Trigonometric Functions · OK · PDF page 11

For $k \in \mathbb{R}$, let the solutions of the equation $\cos\left(\sin^{-1}\left(x\cot\left(\tan^{-1}\left(\cos\left(\sin^{-1}x\right)\right)\right)\right)\right) = k$, $0 \lt |x| \lt \frac{1}{\sqrt{2}}$ be $\alpha$ and $\beta$, where the inverse trigonometric functions take only principal values. If the solutions of the equation $x^2 - bx - 5 = 0$ are $\frac{1}{\alpha^2} + \frac{1}{\beta^2}$ and $\frac{\alpha}{\beta}$, then $\frac{b}{k^2}$ is equal to \_\_\_\_\_.


**Answer:** 12 (± 0)

**Solution:**

*No solution in the source.*


---

## Q22 · Statistics · OK · PDF page 12

The mean and variance of 10 observations were calculated as 15 and 15 respectively by a student who took by mistake 25 instead of 15 for one observation. Then, the correct standard deviation is \_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$\bar{x} = \frac{\sum x_i}{n} \Rightarrow \sum x_i = 150$

$\sigma^2 = \frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2 \Rightarrow 15 = \frac{\sum x_i^2}{n} - 225$

$\sum x_i^2 = 2400$

$\therefore$ correct $\sum x_i = 150 + 15 - 25 = 140$

$\therefore$ correct $\sum x_i^2 = 2400 + 225 - 625 = 2000$

$\therefore$ correct $\sigma^2 = \frac{2000}{10} - \left(\frac{140}{10}\right)^2 = 4$

standard deviation = 2


---

## Q23 · Three Dimensional Geometry · OK · PDF page 12

Let the line $\frac{x - 3}{7} = \frac{y - 2}{-1} = \frac{z - 3}{-4}$ intersect the plane containing the lines $\frac{x - 4}{1} = \frac{y + 1}{-2} = \frac{z}{1}$ and $4ax - y + 5z - 7a = 0 = 2x - 5y - z - 3$, $a \in \mathbb{R}$ at the point $P(\alpha, \beta, \gamma)$. Then the value of $\alpha + \beta + \gamma$ equals \_\_\_\_\_.


**Answer:** 12 (± 0)

**Solution:**

*No solution in the source.*


---

## Q24 · Conic Sections · OK · PDF page 12

An ellipse $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ passes through the vertices of the hyperbola $H : \frac{x^2}{49} - \frac{y^2}{64} = -1$. Let the major and minor axes of the ellipse $E$ coincide with the transverse and conjugate axes of the hyperbola $H$, respectively. Let the product of the eccentricities of $E$ and $H$ be $\frac{1}{2}$. If $l$ is the length of the latus rectum of the ellipse $E$, then the value of $113l$ is equal to \_\_\_\_\_.


**Answer:** 1552 (± 0)

**Solution:**

*No solution in the source.*


---

## Q25 · Differential Equations · OK · PDF page 12

Let $y = y(x)$ be the solution curve of the differential equation $\sin(2x^2)\log_e(\tan x^2)\,dy + \left(4xy - 4\sqrt{2}\,x\sin\left(x^2 - \frac{\pi}{4}\right)\right)dx = 0$, $0 \lt x \lt \sqrt{\frac{\pi}{2}}$, which passes through the point $\left(\sqrt{\frac{\pi}{6}}, 1\right)$. Then $\left|y\left(\sqrt{\frac{\pi}{3}}\right)\right|$ is equal to \_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

*No solution in the source.*


---

## Q26 · Application of Derivatives · OK · PDF page 13

Let $M$ and $N$ be the number of points on the curve $y^5 - 9xy + 2x = 0$, where the tangents to the curve are parallel to $x$-axis and $y$-axis, respectively. Then the value of $M + N$ equals \_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

*No solution in the source.*


---

## Q27 · Sequences and Series · OK · PDF page 13

Let $f(x) = 2x^2 - x - 1$ and $S = \{n \in \mathbb{Z} : |f(n)| \le 800\}$. Then, the value of $\sum_{n \in S} f(n)$ is equal to \_\_\_\_\_.


**Answer:** 10620 (± 0)

**Solution:**

*No solution in the source.*


---

## Q28 · Matrices · OK · PDF page 13

Let $S$ be the set containing all $3 \times 3$ matrices with entries from $\{-1, 0, 1\}$. The total number of matrices $A \in S$ such that the sum of all the diagonal elements of $A^T A$ is 6 is \_\_\_\_\_.


**Answer:** 5376 (± 0)

**Solution:**

Let $A = \begin{bmatrix} a_1 & a_2 & a_3 \\ a_4 & a_5 & a_6 \\ a_7 & a_8 & a_9 \end{bmatrix}$

$\therefore A^T A = \begin{bmatrix} a_1 & a_4 & a_7 \\ a_2 & a_5 & a_8 \\ a_3 & a_6 & a_9 \end{bmatrix}\begin{bmatrix} a_1 & a_2 & a_3 \\ a_4 & a_5 & a_6 \\ a_7 & a_8 & a_9 \end{bmatrix}$

$\therefore$ sum of diagonal elements

$a_1^2 + a_2^2 + a_3^2 + a_4^2 + a_5^2 + a_6^2 + a_7^2 + a_8^2 + a_9^2 = 6$

total matrix $= {}^9C_3 \cdot 2^6$


---

## Q29 · Conic Sections · OK · PDF page 13

If the length of the latus rectum of the ellipse $x^2 + 4y^2 + 2x + 8y - \lambda = 0$ is 4, and $l$ is the length of its major axis, then $\lambda + l$ is equal to \_\_\_\_\_.


**Answer:** 75 (± 0)

**Solution:**

*No solution in the source.*


---

## Q30 · Complex Numbers and Quadratic Equations · OK · PDF page 13

Let $S = \{z \in \mathbb{C} : z^2 + \bar{z} = 0\}$. Then $\sum_{z \in S}(\mathrm{Re}(z) + \mathrm{Im}(z))$ is equal to \_\_\_\_\_.


**Answer:** 0 (± 0)

**Solution:**

Let $z = x + iy$

Now $z^2 + \bar{z} = 0 \Rightarrow x^2 - y^2 + 2ixy + x - iy = 0$

$\Rightarrow (x^2 - y^2 + x) + i(2xy - y) = 0$

$x^2 - y^2 + x = 0$ & $2xy - y = 0$

$y = 0$ or $x = \frac{1}{2}$

$y = 0$ $\therefore x^2 + x = 0 \Rightarrow x = 0, -1$

$\therefore (x, y) = (0, 0), (-1, 0)$

also $x = \frac{1}{2}$ $\therefore \frac{1}{4} - y^2 + \frac{1}{2} = 0 \Rightarrow y^2 = \frac{3}{4}$

$\Rightarrow y = \pm\frac{\sqrt{3}}{2}$

Now $\sum_z (\mathrm{Re}(z) + \mathrm{Im}(z)) = \left(0 - 1 + \frac{1}{2} + \frac{1}{2}\right) + \left(0 + 0 + \frac{\sqrt{3}}{2} - \frac{\sqrt{3}}{2}\right) = 0$
