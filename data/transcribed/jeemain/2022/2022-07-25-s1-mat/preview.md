# 25 Jul 2022 Shift 1 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-07-25-s1/resonance_Mathematics.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 2

The total number of functions, $f : \{1,2,3,4,\} \rightarrow \{1,2,3,4,5,6\}$ such that $f(1) + f(2) = f(3)$, is equal to :

- **(A)** 60
- **(B)** 90 ✅
- **(C)** 108
- **(D)** 126

**Answer:** B

> ⚠️ The source's case headings C-IV and C-V say f(4) where f(3) is meant; kept as printed. The answer is unaffected.

**Solution:**

C-I $f(3) = 2$

$f(1) + f(2) = 2$: (1, 1); $f(4) = 1,2,3,4,5,6$, so $= 1 \times 6$

C-II $f(3) = 3$

$f(1) + f(2) = 3$: (1, 2), (2, 1); $f(4) = 1,2,\ldots,6$, so $= 2 \times 6$

C-III $f(3) = 4$

$f(1) + f(2) = 4$: (1, 3), (2, 2), (3, 1); so $= 3 \times 6$

C-IV $f(4) = 5$

$f(1) + f(2) = 5$: (1, 4), (2, 3), (3, 2), (4, 1); so $= 4 \times 6$

C-V $f(4) = 6$

$f(1) + f(2) = 6$: (1, 5), (2, 4), (3, 3), (4, 2), (5, 1); so $= 5 \times 6$

Total $= 6(1 + 2 + 3 + 4 + 5) = 90$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

If $\alpha, \beta, \gamma, \delta$ are the roots of the equation $x^4 + x^3 + x^2 + x + 1 = 0$, then $\alpha^{2021} + \beta^{2021} + \gamma^{2021} + \delta^{2021}$ is equal to :

- **(A)** $-4$
- **(B)** $-1$ ✅
- **(C)** 1
- **(D)** 4

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q3 · Complex Numbers and Quadratic Equations · BONUS · PDF page 3

For $n \in \mathbf{N}$, let $S_n = \{z \in \mathbf{C} : |z - 3 + 2i| = \frac{n}{4}\}$ and $T_n = \{z \in \mathbf{C} : |z - 2 + 3i| = \frac{1}{n}\}$. Then the number of elements in the set $\{n \in \mathbf{N} : S_n \cap T_n = \phi\}$ is :

- **(A)** 0 ✅
- **(B)** 2 ✅
- **(C)** 3 ✅
- **(D)** 4 ✅

**Answer:** A, B, C, D

> ⚠️ The circles fail to meet for n = 1, 2, 3, 4 and again for every n ≥ 7 (the small circle lies inside the large one), so the set is infinite and none of 0, 2, 3, 4 is correct; NTA's option D (4) counts only n = 1 to 4. Marked bonus with all options accepted, as Resonance does; a solution has been written out (none was printed).

**Solution:**

$S_n$: circle with centre $(3, -2)$ and radius $\frac{n}{4}$; $T_n$: circle with centre $(2, -3)$ and radius $\frac{1}{n}$. Distance between the centres $= \sqrt{2} \approx 1.414$.

$S_n \cap T_n = \phi$ when $\frac{n}{4} + \frac{1}{n} \lt \sqrt{2}$ or $\left|\frac{n}{4} - \frac{1}{n}\right| \gt \sqrt{2}$.

$n = 1, 2, 3, 4$: $\frac{n}{4} + \frac{1}{n} = 1.25, 1, 1.08, 1.25 \lt \sqrt{2}$, so the circles are apart.

$n = 5, 6$: the circles meet.

$n \geq 7$: $\frac{n}{4} - \frac{1}{n} \geq 1.61 \gt \sqrt{2}$, so $T_n$ lies inside $S_n$ without meeting it.

So the set is infinite, and none of the options is correct.


---

## Q4 · Determinants · OK · PDF page 3

The number of $\theta \in (0, 4\pi)$ for which the system of linear equations

$3(\sin 3\theta)x - y + z = 2$

$3(\cos 2\theta)x + 4y + 3z = 3$

$6x + 7y + 7z = 9$

has no solution, is :

- **(A)** 6
- **(B)** 7 ✅
- **(C)** 8
- **(D)** 9

**Answer:** B

> ⚠️ In the printed working, theta = 0 and 4 pi are not in the open interval (0, 4 pi), so sin theta = 0 gives 3 values there and the total is 3 + 4 = 7, which is option (B); the source's closing line says "9 values". Both the option and the answer key are B, so the printed text is kept.

**Solution:**

$\Delta = \begin{vmatrix} 3\sin 3\theta & -1 & 1 \\ 3\cos 2\theta & 4 & 3 \\ 6 & 7 & 7 \end{vmatrix} = 0$

$21\sin 3\theta + 42\cos 2\theta - 42 = 0$

$\Rightarrow \sin 3\theta + 2\cos 2\theta - 2 = 0$

$3\sin\theta - 4\sin^3\theta + 2(1 - 2\sin^2\theta) - 2 = 0$

$\Rightarrow 3\sin\theta - 4\sin^3\theta - 2\cdot 2\sin^2\theta = 0$

$\Rightarrow \sin\theta = 0$ or $4\sin^2\theta + 4\sin\theta - 3 = 0$

$\theta = 0, \pi, 2\pi, 3\pi, 4\pi$ or $4\sin^2\theta + 6\sin\theta - 2\sin\theta - 3 = 0$

$\Rightarrow (2\sin\theta - 1)(2\sin\theta + 3) = 0$

$\sin\theta = \frac{1}{2},\ \sin\theta = -\frac{3}{2}$ (Reject)

$\Rightarrow$ 4 solutions

so total 9 values


---

## Q5 · Limits and Derivatives · OK · PDF page 3

If $\lim_{n \to \infty}\left(\sqrt{n^2 - n - 1} + n\alpha + \beta\right) = 0$, then $8(\alpha + \beta)$ is equal to :

- **(A)** 4
- **(B)** -8
- **(C)** -4 ✅
- **(D)** 8

**Answer:** C

> ⚠️ The source's working has typos (n - 1 written as n + 1 inside the root in the first line; the limit is written n tends to alpha instead of infinity). Kept as printed; the answer is unaffected.

**Solution:**

$\lim_{n \to \infty}\left(\sqrt{n^2 - n + 1} + n\alpha + \beta\right) = 0$, clearly $\alpha \lt 0$

$\Rightarrow \lim_{n \to \infty}\left(\sqrt{n^2 - n + 1} + (n\alpha + \beta)\right)\left(\frac{\sqrt{n^2 - n + 1} - (n\alpha + \beta)}{\sqrt{n^2 - n + 1} - (n\alpha + \beta)}\right) = 0$

$\Rightarrow \lim_{n \to \infty}\frac{n^2 - n + 1 - (n^2\alpha^2 + 2n\alpha\beta + \beta^2)}{\sqrt{n^2 - n + 1} - (n\alpha + \beta)} = 0$

$\Rightarrow \lim_{n \to \alpha}\frac{n^2(1 - \alpha^2) - n(1 + 2\alpha\beta) + (1 - \beta^2)}{\left(\sqrt{n^2 - n + 1} - n\alpha - \beta\right)} = 0$

clearly $1 - \alpha^2 = 0 \Rightarrow \alpha = \pm 1$ but $\because \alpha \lt 0\ \therefore \alpha = -1$

$\Rightarrow \lim_{n \to \alpha}\frac{-n(1 - 2\beta) + (1 - \beta^2)}{\left(\sqrt{n^2 - n + 1} - n\alpha - \beta\right)} = 0$

$\Rightarrow \lim_{n \to \alpha}\frac{(2\beta - 1) + \left(\frac{1 - \beta^2}{n}\right)}{\left(\sqrt{1 - \frac{1}{n} + \frac{1}{n^2}} - \alpha - \frac{\beta}{n}\right)} = 0 \Rightarrow \frac{(2\beta - 1)}{1 - \alpha} = 0 \Rightarrow \beta = \frac{1}{2}$

$\therefore 8(\alpha + \beta) = 8\left(-1 + \frac{1}{2}\right) = 8\left(-\frac{1}{2}\right) = -4$


---

## Q6 · Application of Derivatives · OK · PDF page 4

If the absolute maximum value of the function $f(x) = (x^2 - 2x + 7)\,e^{(4x^3 - 12x^2 - 180x + 31)}$ in the interval $[-3, 0]$ is $f(\alpha)$, then :

- **(A)** $\alpha = 0$
- **(B)** $\alpha = -3$ ✅
- **(C)** $\alpha \in (-1, 0)$
- **(D)** $\alpha \in (-3, -1]$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q7 · Application of Derivatives · OK · PDF page 4

The curve $y(x) = ax^3 + bx^2 + cx + 5$ touches the $x$-axis at the point $P(-2, 0)$ and cuts the $y$-axis at the point Q, where $y'$ is equal to 3. Then the local maximum value of $y(x)$ is :

- **(A)** $\frac{27}{4}$ ✅
- **(B)** $\frac{29}{4}$
- **(C)** $\frac{37}{4}$
- **(D)** $\frac{9}{2}$

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q8 · Application of Integrals · OK · PDF page 5

The area of the region given by $A = \{(x, y) : x^2 \le y \le \min\{x + 2,\ 4 - 3x\}\}$ is :

- **(A)** $\frac{31}{8}$
- **(B)** $\frac{17}{6}$ ✅
- **(C)** $\frac{19}{6}$
- **(D)** 27

**Answer:** B

**Solution:**

<img src="images/jeemain-2022-07-25-s1-mat-q8/1.png" alt="Parabola y = x squared with the lines y = x + 2 and y = 4 - 3x; they meet the parabola at A(-1, 1) and C(1, 1) and meet each other at B(1/2, 5/2); the region between the parabola and the two lines is shaded">

Required area is the area of shaded region

So area $= \int_{-1}^{1/2}(x + 2 - x^2)\,dx + \int_{1/2}^{1}(4 - 3x - x^2)\,dx$

$= \left[\frac{x^2}{2} + 2x - \frac{x^3}{3}\right]_{-1}^{1/2} + \left[4x - \frac{3x^2}{2} - \frac{x^3}{3}\right]_{1/2}^{1} = \frac{17}{6}$ square unit


---

## Q9 · Integrals · OK · PDF page 5

For any real number $x$, let $[x]$ denote the largest integer less than or equal to $x$. Let $f$ be a real valued function defined on the interval $[-10, 10]$ by $f(x) = \begin{cases} x - [x], & \text{if } [x] \text{ is odd} \\ 1 + [x] - x, & \text{if } [x] \text{ is even} \end{cases}$. Then the value of $\frac{\pi^2}{10}\int_{-10}^{10} f(x)\cos\pi x\,dx$ is :

- **(A)** 4 ✅
- **(B)** 2
- **(C)** 1
- **(D)** 0

**Answer:** A

**Solution:**

$f(x) = \begin{cases} \{x\}, & 2n - 1 \le x \lt 2n \\ 1 - \{x\}, & 2n \le x \lt 2n + 1 \end{cases}$

Clearly f(x) is a periodic function with period = 2

Hence f(x) . cos πx is also periodic with period = 2

$\frac{\pi^2}{10}\int_{-10}^{10} f(x)\cos(\pi x)\,dx = \pi^2\int_0^2 f(x)\cos(\pi x)\,dx = \pi^2\int_0^1((1 - \{x\}) + \{-x\})\cos(\pi x)\,dx$

$= 2\pi^2\int_0^1(-x\cos\pi x)\,dx = -2\pi^2\left[\frac{x\sin\pi x}{\pi} + \frac{\cos\pi x}{\pi^2}\right]_0^1 = -2\pi^2\left(-\frac{2}{\pi^2}\right) = 4$


---

## Q10 · Differential Equations · OK · PDF page 6

The slope of the tangent to a curve $C : y = y(x)$ at any point $(x, y)$ on it is $\frac{2e^{2x} - 6e^{-x} + 9}{2 + 9e^{-2x}}$. If C passes through the points $\left(0, \frac{1}{2} + \frac{\pi}{2\sqrt{2}}\right)$ and $\left(\alpha, \frac{1}{2}e^{2\alpha}\right)$, then $e^{\alpha}$ is equal to :

- **(A)** $\frac{3 + \sqrt{2}}{3 - \sqrt{2}}$
- **(B)** $\frac{3}{\sqrt{2}}\left(\frac{3 + \sqrt{2}}{3 - \sqrt{2}}\right)$ ✅
- **(C)** $\frac{1}{\sqrt{2}}\left(\frac{\sqrt{2} + 1}{\sqrt{2} - 1}\right)$
- **(D)** $\frac{\sqrt{2} + 1}{\sqrt{2} - 1}$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q11 · Differential Equations · OK · PDF page 6

The general solution of the differential equation $(x - y^2)\,dx + y(5x + y^2)\,dy = 0$ is :

- **(A)** $(y^2 + x)^4 = C|(y^2 + 2x)^3|$ ✅
- **(B)** $(y^2 + 2x)^4 = C|(y^2 + x)^3|$
- **(C)** $|(y^2 + x)^3| = C\,(2y^2 + x)^4$
- **(D)** $|(y^2 + 2x)^3| = C\,(2y^2 + x)^4$

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q12 · Straight Lines · OK · PDF page 7

A line, with the slope greater than one, passes through the point A(4, 3) and intersects the line $x - y - 2 = 0$ at the point B. If the length of the line segment AB is $\frac{\sqrt{29}}{3}$, then B also lies on the line :

- **(A)** $2x + y = 9$
- **(B)** $3x - 2y = 7$
- **(C)** $x + 2y = 6$ ✅
- **(D)** $2x - 3y = 3$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q13 · Application of Integrals · OK · PDF page 7

Let the locus of the centre $(\alpha, \beta)$, $\beta \gt 0$, of the circle which touches the circle $x^2 + (y - 1)^2 = 1$ externally and also touches the $x$-axis be L. Then the area bounded by L and the line $y = 4$ is :

- **(A)** $\frac{32\sqrt{2}}{3}$
- **(B)** $\frac{40\sqrt{2}}{3}$
- **(C)** $\frac{64}{3}$ ✅
- **(D)** $\frac{32}{3}$

**Answer:** C

**Solution:**

From the condition, $C_1C_2 = r_1 + r_2$

<img src="images/jeemain-2022-07-25-s1-mat-q13/1.png" alt="Circle C1 with centre (0,1) touching the x-axis, and a smaller dashed circle C2 with centre (alpha, beta) touching the x-axis and touching C1 externally, with the line C1C2 drawn">

$(\beta + 1)^2 = \alpha^2 + (\beta - 1)^2$

$\Rightarrow x^2 = 4y$

<img src="images/jeemain-2022-07-25-s1-mat-q13/2.png" alt="Parabola x squared = 4y below the line y = 4; the line meets the parabola at D and C, with A and B at x = -4 and x = 4 on the x-axis; the region between the parabola and the line y = 4 is shaded">

Shaded area is $\frac{2}{3}$ of corresponding rectangle

$= \frac{2}{3} \times 8 \times 4 = \frac{64}{3} = 11.33$


---

## Q14 · Three Dimensional Geometry · OK · PDF page 8

Let P be the plane containing the straight line $\frac{x - 3}{9} = \frac{y + 4}{-1} = \frac{z - 7}{-5}$ and perpendicular to the plane containing the straight lines $\frac{x}{2} = \frac{y}{3} = \frac{z}{5}$ and $\frac{x}{3} = \frac{y}{7} = \frac{z}{8}$. If d is the distance of P from the point $(2, -5, 11)$, then $d^2$ is equal to :

- **(A)** $\frac{147}{2}$
- **(B)** 96
- **(C)** $\frac{32}{3}$ ✅
- **(D)** 54

**Answer:** C

> ⚠️ NTA's key is quoted as D (54) and Resonance's as C. Solving directly gives the plane x - y + 2z = 21 and d^2 = 64/6 = 32/3, option C; a solution has been written out (none was printed).

**Solution:**

Normal to the plane of $\frac{x}{2} = \frac{y}{3} = \frac{z}{5}$ and $\frac{x}{3} = \frac{y}{7} = \frac{z}{8}$: $(2, 3, 5) \times (3, 7, 8) = (-11, -1, 5)$

P contains the direction $(9, -1, -5)$ and, being perpendicular to that plane, the direction $(-11, -1, 5)$.

Normal of P: $(9, -1, -5) \times (-11, -1, 5) = (-10, 10, -20) \parallel (1, -1, 2)$

P through $(3, -4, 7)$: $x - y + 2z = 21$

$d = \frac{|2 + 5 + 22 - 21|}{\sqrt{6}} = \frac{8}{\sqrt{6}}$, so $d^2 = \frac{64}{6} = \frac{32}{3}$


---

## Q15 · Vector Algebra · OK · PDF page 9

Let ABC be a triangle such that $\overrightarrow{BC} = \vec{a},\ \overrightarrow{CA} = \vec{b},\ \overrightarrow{AB} = \vec{c},\ |\vec{a}| = 6\sqrt{2},\ |\vec{b}| = 2\sqrt{3}$ and $\vec{b}\cdot\vec{c} = 12$. Consider the statements :

(S1) : $|(\vec{a}\times\vec{b}) + (\vec{c}\times\vec{b})| - |\vec{c}| = 6(2\sqrt{2} - 1)$

(S2) : $\angle ACB = \cos^{-1}\left(\sqrt{\frac{2}{3}}\right)$

Then

- **(A)** both (S1) and (S2) are true
- **(B)** only (S1) is true
- **(C)** only (S2) is true ✅
- **(D)** both (S1) and (S2) are false

**Answer:** C

> ⚠️ NTA's key is quoted as D and Resonance's as C. Solving directly: |c| = 6, the vector in (S1) is (a + c) × b = -b × b = 0, so (S1) reads -6 = 6(2√2 - 1), false; and cos C = 24/(12√6) = √(2/3), so (S2) is true. Only (S2) holds: option C. A solution has been written out (none was printed).

**Solution:**

$\vec{a} + \vec{b} + \vec{c} = \vec{0}$

$|\vec{a}|^2 = |\vec{b} + \vec{c}|^2 \Rightarrow 72 = 12 + |\vec{c}|^2 + 24 \Rightarrow |\vec{c}| = 6$

(S1): $(\vec{a} \times \vec{b}) + (\vec{c} \times \vec{b}) = (\vec{a} + \vec{c}) \times \vec{b} = -\vec{b} \times \vec{b} = \vec{0}$, so the left side is $0 - 6 = -6 \neq 6(2\sqrt{2} - 1)$: false.

$|\vec{c}|^2 = |\vec{a} + \vec{b}|^2 \Rightarrow 36 = 72 + 12 + 2\,\vec{a}\cdot\vec{b} \Rightarrow \vec{a}\cdot\vec{b} = -24$

(S2): $\cos C = \frac{\overrightarrow{CA}\cdot\overrightarrow{CB}}{|\vec{a}||\vec{b}|} = \frac{-\vec{a}\cdot\vec{b}}{6\sqrt{2} \cdot 2\sqrt{3}} = \frac{24}{12\sqrt{6}} = \sqrt{\frac{2}{3}}$: true.


---

## Q16 · Probability · OK · PDF page 9

If the sum and the product of mean and variance of a binomial distribution are 24 and 128 respectively, then the probability of one or two successes is :

- **(A)** $\frac{33}{2^{32}}$
- **(B)** $\frac{33}{2^{29}}$
- **(C)** $\frac{33}{2^{28}}$ ✅
- **(D)** $\frac{33}{2^{27}}$

**Answer:** C

> ⚠️ In the first line of the working the source prints the substitution as 1/2 x 3/2 = 24 (the n is missing there); kept as printed. The answer is unaffected.

**Solution:**

$np + npq = 24 \Rightarrow np = \frac{24}{1 + q} \Rightarrow \frac{1}{2} \times \frac{3}{2} = 24 \Rightarrow n = 32$

$n^2p^2 q = 128$

$\frac{24 \times 24}{(1 + q)^2} \times q = 2^7$

$\frac{9 \times 2^6}{(1 + q)} \times q = 2^7$

$9q = 2 + 2q^2 + 4q$

$2q^2 - 5q + 2 = 0$

$q = 2, \frac{1}{2}$

$p = \frac{1}{2} \Rightarrow n = 32$

$p(x = 1 \text{ or } x = 2) = p(x = 1) + p(x = 2)$

$= {}^{32}C_1\left(\frac{1}{2}\right)^{32} + {}^{32}C_2\left(\frac{1}{2}\right)^{32}$

$= \frac{32 + 16 \times 31}{2^{32}} = \frac{16 \times 33}{2^{32}} = \frac{33}{2^{28}}$


---

## Q17 · Probability · OK · PDF page 10

If the numbers appeared on the two throws of a fair six faced die are $\alpha$ and $\beta$, then the probability that $x^2 + \alpha x + \beta \gt 0$, for all $x \in \mathbf{R}$, is :

- **(A)** $\frac{17}{36}$ ✅
- **(B)** $\frac{4}{9}$
- **(C)** $\frac{1}{2}$
- **(D)** $\frac{19}{36}$

**Answer:** A

> ⚠️ In the printed working, the line for alpha = 5 says 1 but no value of beta from 1 to 6 satisfies 25 < 4 beta; the count is 6 + 5 + 4 + 2 = 17, which matches the answer. The working does not state the final sum. Kept as printed.

**Solution:**

Total number of out comes = 36

Now for favourable number of out comes

$D \lt 0 \Rightarrow \alpha^2 - 4\beta \lt 0$

$\alpha^2 \lt 4\beta$

if $\alpha = 1 \Rightarrow \beta = 1,2,\ldots,6 \rightarrow 6$

if $\alpha = 2 \Rightarrow 4 \lt 4\beta \Rightarrow \beta = 2,\ldots,6 \rightarrow 5$

if $\alpha = 3 \Rightarrow 9 \lt 4\beta \Rightarrow \beta = 3,4,5,6 \rightarrow 4$

if $\alpha = 4 \Rightarrow 16 \lt 4\beta \Rightarrow \beta = 5,6 \rightarrow 2$

if $\alpha = 5 \Rightarrow 25 \lt 4\beta \Rightarrow \beta \rightarrow 1$

if $\alpha = 6 \Rightarrow 36 \lt 4\beta \Rightarrow \beta \in \phi$


---

## Q18 · Trigonometric Functions · OK · PDF page 10

The number of solutions of $|\cos x| = \sin x$, such that $-4\pi \le x \le 4\pi$ is :

- **(A)** 4
- **(B)** 6
- **(C)** 8 ✅
- **(D)** 12

**Answer:** C

**Solution:**

<img src="images/jeemain-2022-07-25-s1-mat-q18/1.png" alt="Graphs of |cos x| and sin x for x from 0 to 2 pi, with the x-axis marked at pi/2, pi, 3pi/2 and 2 pi; they cross at two points between 0 and pi">

$\because |\cos x|$ is periodic with period $\pi$ and $\sin x$ is periodic with $2\pi$

and as shown in figure $|\cos x| = \sin x$ is having 2 solutions

$\therefore$ Total number of solutions of the equation $|\cos x| = \sin x$ in $[-4\pi, 4\pi]$ is equal to $4 \times 2 = 8$


---

## Q19 · Trigonometric Functions · OK · PDF page 11

A tower PQ stands on a horizontal ground with base Q on the ground. The point R divides the tower in two parts such that $QR = 15$ m. If from a point A on the ground the angle of elevation of R is $60^\circ$ and the part PR of the tower subtends an angle of $15^\circ$ at A, then the height of the tower is :

- **(A)** $5(2\sqrt{3} + 3)$ m ✅
- **(B)** $5(\sqrt{3} + 3)$ m
- **(C)** $10(\sqrt{3} + 1)$ m
- **(D)** $10(2\sqrt{3} + 1)$ m

**Answer:** A

> ⚠️ The source writes the second triangle as PQR where triangle APQ is meant (tan 75 degrees is the angle at A for the whole tower PQ). Kept as printed; the answer is unaffected.

**Solution:**

<img src="images/jeemain-2022-07-25-s1-mat-q19/1.png" alt="Vertical tower PQ with R on it, QR = 15, and a point A on the ground; angle QAR is 60 degrees and angle PAR is 15 degrees">

in $\triangle AQR$ $\tan 60^\circ = \frac{15}{x} \Rightarrow x = \frac{15}{\sqrt{3}}$

Now in $\triangle PQR$, $\tan 75^\circ = \frac{PQ}{x}$

$\Rightarrow PQ = \frac{15}{\sqrt{3}}(2 + \sqrt{3})$

$= 5\sqrt{3}(2 + \sqrt{3})$


---

## Q20 · Sets · OK · PDF page 11

Which of the following statements is a tautology ?

- **(A)** $((\sim p) \vee q) \Rightarrow p$
- **(B)** $p \Rightarrow ((\sim p) \vee q)$
- **(C)** $((\sim p) \vee q) \Rightarrow q$
- **(D)** $q \Rightarrow ((\sim p) \vee q)$ ✅

**Answer:** D

> ⚠️ In the printed working for C, the negation is written as ~(~p v ~q) where ~(~p v q) is meant. Kept as printed; the answer is unaffected.

**Solution:**

$p \rightarrow q = \sim p \vee q$

A) $p \rightarrow (\sim p \vee q) \equiv \sim p \vee (\sim p \vee q) = \sim p \vee q$

B) $(\sim p \vee q) \rightarrow p \equiv \sim(\sim p \vee q) \vee p = (p \wedge \sim q) \vee p$

C) $(\sim p \vee q) \rightarrow q = \sim(\sim p \vee \sim q) \vee q = (p \wedge \sim q) \vee q$

$= (p \vee q) \wedge (\sim q \vee q)$

$= (p \vee q) \wedge t = p \vee q$

D) $q \rightarrow ((\sim p) \vee q) = \sim q \vee (\sim p \vee q)$

$= \sim q \vee (q \vee \sim p)$

$= (\sim q \vee q) \vee \sim p$

$= t \vee \sim p$

$= t$


---

## Q21 · Matrices · OK · PDF page 12

Let $A = \begin{pmatrix} 2 & -1 & -1 \\ 1 & 0 & -1 \\ 1 & -1 & 0 \end{pmatrix}$ and $B = A - I$. If $\omega = \frac{\sqrt{3}i - 1}{2}$, then the number of elements in the set $\{n \in \{1, 2, \ldots, 100\} : A^n + (\omega B)^n = A + B\}$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 17 (± 0)

**Solution:**

*No solution in the source.*


---

## Q22 · Permutations and Combinations · OK · PDF page 12

The letters of the word 'MANKIND' are written in all possible orders and arranged in serial order as in an English dictionary. Then the serial number of the word 'MANKIND' is \_\_\_\_\_\_\_\_.


**Answer:** 1492 (± 0)

**Solution:**

A, D, I, K, M, N

(count of each: 1, 1, 1, 1, 1, 2)

A \_ \_ \_ \_ \_ \_ $= \frac{6!}{2!} = 360$

D \_ \_ \_ \_ \_ \_ $= \frac{6!}{2!} = 360$

I \_ \_ \_ \_ \_ \_ $= \frac{6!}{2!} = 360$

K \_ \_ \_ \_ \_ \_ $= \frac{6!}{2!} = 360$

M A D \_ \_ \_ \_ $= \frac{4!}{2!} = 12$

M A I \_ \_ \_ \_ $= \frac{4!}{2!} = 12$

M A K \_ \_ \_ \_ $= \frac{4!}{2!} = 12$

M A N D \_ \_ \_ $= 3! = 6$

M A N I \_ \_ \_ $= 3! = 6$

M A N K D \_ \_ $= 2! = 2$

M A N K I D N $= 1$

M A N K I N D $= 1$

$\therefore$ Rank $= 4 \times 360 + 3 \times 12 + 2 \times 6 + 2 + 1 + 1$

$= 1440 + 36 + 12 + 4$

$= 1440 + 52$

$= 1492$


---

## Q23 · Binomial Theorem · OK · PDF page 13

If the maximum value of the term independent of $t$ in the expansion of $\left(t^2 x^{\frac{1}{5}} + \frac{(1 - x)^{\frac{1}{10}}}{t}\right)^{15}$, $x \ge 0$, is K, then 8K is equal to \_\_\_\_\_\_\_\_.


**Answer:** 6006 (± 0)

**Solution:**

*No solution in the source.*


---

## Q24 · Complex Numbers and Quadratic Equations · OK · PDF page 13

Let a, b be two non-zero real numbers. If p and r are the roots of the equation $x^2 - 8ax + 2a = 0$ and q and s are the roots of the equation $x^2 + 12bx + 6b = 0$, such that $\frac{1}{p}, \frac{1}{q}, \frac{1}{r}, \frac{1}{s}$ are in A.P., then $a^{-1} - b^{-1}$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 38 (± 0)

**Solution:**

Let $\frac{1}{p}, \frac{1}{q}, \frac{1}{r}, \frac{1}{s}$ be $\alpha, \alpha + d, \alpha + 2d, \alpha + 3d$

$\frac{1}{p}, \frac{1}{r}$ are roots of $2ax^2 - 8ax + 1 = 0$

$\frac{1}{q}, \frac{1}{s}$ are roots of $6bx^2 + 12bx + 1 = 0$

Now, $2\alpha + 2d = 4 \Rightarrow \alpha + d = 2$ ---------------(1)

$2\alpha + 4d = -2 \Rightarrow \alpha + 2d = -1$ -------------(2)

(2) $-$ (1) $\Rightarrow d = -3 \Rightarrow \alpha = +5$

Now $\alpha(\alpha + 2d) = \frac{1}{2a} \Rightarrow a^{-1} = 2\alpha(\alpha + 2d) = 10(5 - 6) = -10$

\& $(\alpha + d)(\alpha + 3d) = \frac{1}{6b} \Rightarrow b^{-1} = 6(\alpha + d)(\alpha + 3d) = 6(2)(5 - 9) = -48$

so $a^{-1} - b^{-1} = -10 + 48 = 38$


---

## Q25 · Sequences and Series · OK · PDF page 13

Let $a_1 = b_1 = 1$, $a_n = a_{n-1} + 2$ and $b_n = a_n + b_{n-1}$ for every natural number $n \ge 2$. Then $\sum_{n=1}^{15} a_n \cdot b_n$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 27560 (± 0)

**Solution:**

*No solution in the source.*


---

## Q26 · Continuity and Differentiability · OK · PDF page 14

Let $f(x) = \begin{cases} |4x^2 - 8x + 5|, & \text{if } 8x^2 - 6x + 1 \ge 0 \\ [4x^2 - 8x + 5], & \text{if } 8x^2 - 6x + 1 \lt 0, \end{cases}$ where $[\alpha]$ denotes the greatest integer less than or equal to $\alpha$. Then the number of points in $\mathbf{R}$ where $f$ is not differentiable is \_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

*No solution in the source.*


---

## Q27 · Integrals · OK · PDF page 14

If $\lim_{n \to \infty}\frac{(n + 1)^{k-1}}{n^{k+1}}[(nk + 1) + (nk + 2) + \ldots + (nk + n)] = 33 \cdot \lim_{n \to \infty}\frac{1}{n^{k+1}}\left[1^k + 2^k + 3^k + \ldots + n^k\right]$, then the integral value of k is equal to \_\_\_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

*No solution in the source.*


---

## Q28 · Conic Sections · OK · PDF page 14

Let the equation of two diameters of a circle $x^2 + y^2 - 2x + 2fy + 1 = 0$ be $2px - y = 1$ and $2x + py = 4p$. Then the slope $m \in (0, \infty)$ of the tangent to the hyperbola $3x^2 - y^2 = 3$ passing through the centre of the circle is equal to \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

*No solution in the source.*


---

## Q29 · Conic Sections · OK · PDF page 14

The sum of diameters of the circles that touch (i) the parabola $75x^2 = 64(5y - 3)$ at the point $\left(\frac{8}{5}, \frac{6}{5}\right)$ and (ii) the $y$-axis, is equal to \_\_\_\_\_\_\_\_.


**Answer:** 10 (± 0)

**Solution:**

*No solution in the source.*


---

## Q30 · Three Dimensional Geometry · OK · PDF page 14

The line of shortest distance between the lines $\frac{x - 2}{0} = \frac{y - 1}{1} = \frac{z}{1}$ and $\frac{x - 3}{2} = \frac{y - 5}{2} = \frac{z - 1}{1}$ makes an angle of $\sin^{-1}\left(\sqrt{\frac{2}{27}}\right)$ with the plane P : $ax - y - z = 0$, $(a \gt 0)$. If the image of the point $(1, 1, -5)$ in the plane P is $(\alpha, \beta, \gamma)$, then $\alpha + \beta - \gamma$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

> ⚠️ As printed (angle cos^-1 √(2/27) with the plane), sinθ = a/(3√(a^2 + 2)) would have to be 5/(3√3), which needs a^2/(a^2 + 2) = 25/3, impossible; hence Resonance's Bonus. The intended angle is sin^-1 √(2/27) (i.e. cos^-1 √(2/27) with the plane's normal), which gives a = 2 and the answer 3 as in NTA's key. The question text has been changed from cos^-1 to sin^-1 and a solution written out (none was printed).

**Solution:**

Direction of the line of shortest distance: $(0, 1, 1) \times (2, 2, 1) = (-1, 2, -2)$

Angle $\theta$ with the plane $ax - y - z = 0$: $\sin\theta = \frac{|-a - 2 + 2|}{3\sqrt{a^2 + 2}} = \frac{a}{3\sqrt{a^2 + 2}} = \sqrt{\frac{2}{27}}$

$\Rightarrow 27a^2 = 18(a^2 + 2) \Rightarrow a^2 = 4 \Rightarrow a = 2$

Image of $(1, 1, -5)$ in $2x - y - z = 0$: $\frac{\alpha - 1}{2} = \frac{\beta - 1}{-1} = \frac{\gamma + 5}{-1} = \frac{-2(2 - 1 + 5)}{6} = -2$

$(\alpha, \beta, \gamma) = (-3, 3, -3)$, so $\alpha + \beta - \gamma = -3 + 3 + 3 = 3$
