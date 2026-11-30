# 27 Jul 2021 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-07-27-s2/resonance_Mathematics.pdf`


---

## Q1 · Continuity and Differentiability · OK · PDF page 2

Let $f : [0, \infty) \to [0, 3]$ be a function defined by $f(x) = \begin{cases} \max\{\sin t : 0 \le t \le x\}, & 0 \le x \le \pi \\ 2 + \cos x, & x \gt \pi \end{cases}$

then which of the following is true ?

- **(A)** f is differentiable everywhere in $(0, \infty)$ ✅
- **(B)** f is continuous everywhere but not differentiable exactly at two points in $(0, \infty)$
- **(C)** f is not continuous exactly at two points in $(0, \infty)$
- **(D)** f is continuous everywhere but not differentiable exactly at one point in $(0, \infty)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-07-27-s2-mat-q1/1.png" alt="Graph of f(x): it rises from the origin to height 1 at x = pi/2, stays constant at 1 up to x = pi, then rises again for x greater than pi. Dotted verticals mark pi/2 and pi on the x-axis.">

Critical points $\frac{\pi}{2}$ and $\pi$

At $x = \frac{\pi}{2}$

$f(x)$ is continuous and differentiable at $x = \frac{\pi}{2} \Rightarrow$ LHD = RHD = 0

at $x = \pi$

$f(x)$ is again continuous and differentiable at $x = \pi \Rightarrow$ LHD = RHD = 0

So function is continuous and differentiable everywhere in $(0, \infty)$


---

## Q2 · Straight Lines · OK · PDF page 2

Two sides of a parallelogram are along the lines $4x + 5y = 0$ and $7x + 2y = 0$. If the equation of one of the diagonals of the parallelogram is $11x + 7y = 9$, then other diagonal passes through the point

- **(A)** $(2, 1)$
- **(B)** $(1, 2)$
- **(C)** $(1, 3)$
- **(D)** $(2, 2)$ ✅

**Answer:** D

**Solution:**

AC : $11x + 7y = 9$

<img src="images/jeemain-2021-07-27-s2-mat-q2/1.png" alt="Parallelogram OABC with O(0, 0), A(5/3, -4/3), B(1, 1) and C(-2/3, 7/3); the diagonals AC and OB meet at M.">

OA : $4x + 5y = 0$

OC : $7x + 2y = 0$

$\Rightarrow A\left(\frac{5}{3}, \frac{-4}{3}\right)$ and $C\left(\frac{-2}{3}, \frac{7}{3}\right) \Rightarrow M = \left(\frac{1}{2}, \frac{1}{2}\right)$

equation of OB $\Rightarrow y = x$


---

## Q3 · Trigonometric Functions · OK · PDF page 3

Let $\alpha = \max_{x \in R}\{8^{2\sin 3x} \cdot 4^{4\cos 3x}\}$ and $\beta = \min_{x \in R}\{8^{2\sin 3x} \cdot 4^{4\cos 3x}\}$. If $8x^2 + bx + c = 0$ is a quadratic equation whose roots are $\alpha^{1/5}$ and $\beta^{1/5}$, then the value of $c - b$ is equal to :

- **(A)** 42 ✅
- **(B)** 43
- **(C)** 47
- **(D)** 50

**Answer:** A

**Solution:**

$\alpha = \max(2^{6\sin 3x + 8\cos 3x}) = 2^{10}$

$\beta = \min(2^{6\sin 3x + 8\cos 3x}) = 2^{-10}$

$\alpha^{1/5} = 2^2$ and $\beta^{1/5} = 2^{-2}$

$\Rightarrow 8x^2 + bx + c = 0$ has roots $\alpha^{1/5}$, $\beta^{1/5}$

$\Rightarrow \alpha^{1/5} + \beta^{1/5} = 4 + \frac{1}{4} = \frac{17}{4} = \frac{-b}{8}$

$b = -34$, $\alpha^{1/5} \times \beta^{1/5} = 1 = \frac{c}{8} \Rightarrow c = 8$

$c - b = 42$


---

## Q4 · Statistics · OK · PDF page 3

Let the mean and variance of the frequency distribution

x : $x_1 = 2$, $x_2 = 6$, $x_3 = 8$, $x_4 = 9$

f : 4, 4, $\alpha$, $\beta$

be 6 and 6.8 respectively. If $x_3$ is changed from 8 to 7, then the mean for the new data will be :

- **(A)** 5
- **(B)** 4
- **(C)** $\frac{16}{3}$
- **(D)** $\frac{17}{3}$ ✅

**Answer:** D

**Solution:**

Mean $(\mu) = 6 \Rightarrow 6 = \frac{8 + 24 + 8\alpha + 9\beta}{8 + \alpha + \beta} \Rightarrow 2\alpha + 3\beta = 16$ ..... (1)

Variance $(\sigma^2) = 6.8 \Rightarrow \frac{4(16) + 4(0) + 4(\alpha) + 9(\alpha)}{8 + \alpha + \beta} = 6.8$

$\Rightarrow 64 + 4\alpha + 9\beta = 54.4 + 6.8\alpha + 6.8\beta$

$\Rightarrow 2.8\alpha - 2.2\beta = 9.6 \Rightarrow 14\alpha - 11\beta = 48$ .... (2)

Solving (1) & (2), we get

$\alpha = 5$ & $\beta = 2$

New mean $(\mu') = \frac{8 + 24 + 7\alpha + 9\beta}{8 + \alpha + \beta} = \frac{85}{15} = \frac{17}{3}$


---

## Q5 · Sets · OK · PDF page 4

Which of the following is the negation of the statement \"for all $M \gt 0$, there exists $x \in S$ such that $x \ge M$\" ?

- **(A)** there exists $M \gt 0$, such that $x \lt M$ for all $x \in S$ ✅
- **(B)** there exists $M \gt 0$, there exists $x \in S$ such that $x \lt M$
- **(C)** there exists $M \gt 0$, there exists $x \in S$ such that $x \ge M$
- **(D)** there exists $M \gt 0$, such that $x \ge M$ for all $x \in S$

**Answer:** A

**Solution:**

P : for all $M \gt 0$, there exists $x \in S$ such that $x \ge M$.

$\sim$P : There exists $M \gt 0$, for all $x \in S$ such that $x \lt M$.

'for all' will be the negation for 'there exists'.


---

## Q6 · Complex Numbers and Quadratic Equations · OK · PDF page 4

Let C be the set of all complex numbers. Let

$S_1 = \{z \in C : |z - 2| \le 1\}$ and

$S_2 = \{z \in C : z(1 + i) + \bar{z}(1 - i) \ge 4\}$

Then, the maximum value of $\left|z - \frac{5}{2}\right|^2$ for $z \in S_1 \cap S_2$ is equal to

- **(A)** $\frac{3 + 2\sqrt{2}}{4}$
- **(B)** $\frac{3 + 2\sqrt{2}}{2}$
- **(C)** $\frac{5 + 2\sqrt{2}}{2}$
- **(D)** $\frac{5 + 2\sqrt{2}}{4}$ ✅

**Answer:** D

**Solution:**

$S_1 : |z - 2| \le 1$

$S_2 : z(1 + i) + \bar{z}(1 - i) \ge 4$

<img src="images/jeemain-2021-07-27-s2-mat-q6/1.png" alt="A circle centred at (2, 0) cut by the line y = x - 2; the part of the disc below the line is shaded. P, the lower-left intersection of the line and the circle, has coordinates (2 - 1/sqrt 2, -1/sqrt 2).">

$z = x + iy$

$(x + iy)(1 + i) + (x - iy)(1 - i) \ge 4$

$x + i(x + y) - y + x - i(x + y) - y \ge 4$

$2x - 2y \ge 4$

$\Rightarrow y \le x - 2$

For P $(x - 2)^2 + (x - 2)^2 = 1$

$\Rightarrow x = 2 - \frac{1}{\sqrt{2}},\ 2 + \frac{1}{\sqrt{2}}$

$\therefore$ from diagram x-coordinate of $P = 2 - \frac{1}{\sqrt{2}}$

$\therefore P = \left(2 - \frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}\right)$

$\therefore \left|z - \frac{5}{2}\right|^2_{\max} = \left|2 - \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}}i - \frac{5}{2}\right|^2$

$= \left|\left(\frac{-1}{2} - \frac{1}{\sqrt{2}}\right) - \frac{i}{\sqrt{2}}\right|^2 = \left(\frac{1}{2} + \frac{1}{\sqrt{2}}\right)^2 + \frac{1}{2} = \frac{5\sqrt{2} + 4}{4\sqrt{2}} = \frac{5 + 2\sqrt{2}}{4}$


---

## Q7 · Vector Algebra · OK · PDF page 5

Let $\vec{a}, \vec{b}$ and $\vec{c}$ be three vectors such that $\vec{a} = \vec{b} \times (\vec{b} \times \vec{c})$. If magnitudes of the vectors $\vec{a}, \vec{b}$ and $\vec{c}$ are $\sqrt{2}, 1$ and 2 respectively and the angle between $\vec{b}$ and $\vec{c}$ is $\theta$ $\left(0 \lt \theta \lt \frac{\pi}{2}\right)$ then the value of $1 + \tan\theta$ is equal to :

- **(A)** 2 ✅
- **(B)** 1
- **(C)** $\sqrt{3} + 1$
- **(D)** $\frac{\sqrt{3} + 1}{\sqrt{3}}$

**Answer:** A

**Solution:**

$\vec{a} = \vec{b} \times (\vec{b} \times \vec{c})$

$\vec{a} = (\vec{b} \cdot \vec{c})\vec{b} - (\vec{b} \cdot \vec{b})\vec{c}$

$\vec{a} = (|\vec{b}||\vec{c}|\cos\theta)\vec{b} - |\vec{b}|^2\vec{c}$

$\vec{a} = (2\cos\theta)\vec{b} - \vec{c}$

$\vec{a} \cdot \vec{b} = 2\cos\theta - 2\cos\theta$

$\Rightarrow \vec{a} \cdot \vec{b} = 0$

$\vec{a} \cdot \vec{a} = 2\cos\theta(\vec{b} \cdot \vec{a}) - \vec{c} \cdot \vec{a}$

$\vec{c} \cdot \vec{a} = -2$

$\vec{a} \cdot \vec{c} = 2\cos\theta(\vec{b} \cdot \vec{c}) - 4$

$-2 + 4 = 2\cos\theta \times 2\cos\theta$

$\cos^2\theta = \frac{1}{2}$

$\cos\theta = \frac{1}{\sqrt{2}}$

$\theta = 45^\circ$

So, $(1 + \tan\theta) = 2$


---

## Q8 · Differential Equations · OK · PDF page 6

Let $y = y(x)$ be the solution of the differential equation $(x - x^3)\,dy = (y + yx^2 - 3x^4)\,dx$, $x \gt 2$. If $y(3) = 3$, then $y(4)$ is equal to :

- **(A)** 8
- **(B)** 16
- **(C)** 12 ✅
- **(D)** 4

**Answer:** C

> ⚠️ The second option is printed as (1) in the source (it is the second option, 16). The answer, option 3 (12), is not affected.

**Solution:**

$(x - x^3)\,dy = (y + yx^2 - 3x^4)\,dx,\ x \gt 2$

$x\,dy - y\,dx = x^2(x\,dy + y\,dx) - 3x^4\,dx$

$\Rightarrow \frac{x\,dy - y\,dx}{x^2} = x\,dy + y\,dx - 3x^2\,dx$

Integrating both sides

$\Rightarrow \frac{y}{x} = xy - x^3 + c$

Given $y(3) = 3$

$\Rightarrow \frac{3}{3} = 9 - 27 + c$

$\Rightarrow c = 19$

Now, $\frac{y(4)}{4} = 4y(4) - 64 + 19$

$\Rightarrow \frac{15}{4}y(4) = 45$

$\Rightarrow y(4) = 12$


---

## Q9 · Binomial Theorem · OK · PDF page 7

A possible value of 'x', for which the ninth term in the expansion of $\left\{3^{\log_3\sqrt{25^{x-1} + 7}} + 3^{\left(-\frac{1}{8}\right)\log_3(5^{x-1} + 1)}\right\}^{10}$ in the increasing powers of $3^{\left(-\frac{1}{8}\right)\log_3(5^{x-1} + 1)}$ is equal to 180, is :

- **(A)** 1 ✅
- **(B)** 0
- **(C)** -1
- **(D)** 2

**Answer:** A

**Solution:**

$T_{r+1} = T_9 = {}^{10}C_8\left\{(25^{x-1} + 7)^{\frac{1}{2}}\right\}^2\left\{(5^{x-1} + 1)^{\frac{-1}{8}}\right\}^8$

Given $T_9 = 180$

$\Rightarrow 180 = 45(25^{x-1} + 7)(5^{x-1} + 1)^{-1}$

$\Rightarrow 4 = \left(\frac{25^x}{25} + 7\right)\left(\frac{5^x}{5} + 1\right)^{-1} \Rightarrow x = 1$


---

## Q10 · Matrices · OK · PDF page 7

Let A and B be two $3 \times 3$ real matrices such that $(A^2 - B^2)$ is invertible matrix. If $A^5 = B^5$ and $A^3B^2 = A^2B^3$, then the value of the determinant of the matrix $A^3 + B^3$ is equal to :

- **(A)** 0 ✅
- **(B)** 2
- **(C)** 1
- **(D)** 4

**Answer:** A

**Solution:**

$(A^3 + B^3)(A^2 - B^2) = A^5 - B^5 - A^3B^2 + B^3A^2 = 0$

Since $|A^2 - B^2| \ne 0 \Rightarrow |A^3 + B^3| = 0$


---

## Q11 · Straight Lines · OK · PDF page 7

The point P(a, b) undergoes the following three transformation successively :

(a) reflection about the line $y = x$

(b) translation through 2 units along the positive direction of x-axis

(c) rotation through angle $\frac{\pi}{4}$ about the origin in the anti-clockwise direction

If the co-ordinates of the final position of the point P are $\left(-\frac{1}{\sqrt{2}}, \frac{7}{\sqrt{2}}\right)$, then the value of $2a + b$ is equal to :

- **(A)** 7
- **(B)** 13
- **(C)** 9 ✅
- **(D)** 5

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-07-27-s2-mat-q11/1.png" alt="Coordinate axes with the line y = x. The point (a, b) is reflected to (b, a) and translated to (b + 2, a), which is rotated through 45 degrees anticlockwise to the final point (-1/sqrt 2, 7/sqrt 2) in the second quadrant.">

Using rotation theorem

$\frac{-1}{\sqrt{2}} + \frac{7}{\sqrt{2}}i = \{(b + 2) + ai\}\left\{\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right\}$

$\frac{-1}{\sqrt{2}} + \frac{7}{\sqrt{2}}i = \left(\frac{b + 2}{\sqrt{2}} - \frac{a}{\sqrt{2}}\right) + i\left(\frac{b + 2}{\sqrt{2}} + \frac{a}{\sqrt{2}}\right)$

$b - a + 2 = -1$ ....... (i)

$b + 2 + a = 7$ ...... (ii)

Using equation (i) & (ii)

$a = 4,\ b = 1$

$\Rightarrow 2a + b = 9$


---

## Q12 · Limits and Derivatives · OK · PDF page 8

The value of $\lim_{x \to 0}\left(\frac{x}{\sqrt[8]{1 - \sin x} - \sqrt[8]{1 + \sin x}}\right)$ is equal to :

- **(A)** -1
- **(B)** 4
- **(C)** 0
- **(D)** -4 ✅

**Answer:** D

**Solution:**

Rationalize denominator three times

$\lim_{x \to 0}\frac{x\left\{(1 - \sin x)^{1/8} + (1 + \sin x)^{1/8}\right\}\left\{(1 - \sin x)^{1/4} + (1 + \sin x)^{1/4}\right\}\left\{(1 - \sin x)^{1/2} + (1 + \sin x)^{1/2}\right\}}{(1 - \sin x - 1 - \sin x)}$

$\lim_{x \to 0}\frac{8x}{-2\sin x} = -4$


---

## Q13 · Conic Sections · OK · PDF page 9

Consider a circle C which touches the y-axis at (0, 6) and cuts off an intercept $6\sqrt{5}$ on the x-axis. Then the radius of the circle C is equal to :

- **(A)** 8
- **(B)** $\sqrt{53}$
- **(C)** 9 ✅
- **(D)** $\sqrt{82}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-07-27-s2-mat-q13/1.png" alt="A circle with centre C touching the y-axis at P(0, 6) and cutting the x-axis at A; CP is the radius r, and D is the foot of the perpendicular from C to the x-axis, so that AD is half the chord.">

$AD = 3\sqrt{5}$

$CA^2 = CD^2 + AD^2$

$= 36 + 45$

$CA^2 = 81$

$CA = 9$

$\Rightarrow r = 9$


---

## Q14 · Relations and Functions · OK · PDF page 9

Let $f : R \to R$ be defined as

$f(x + y) + f(x - y) = 2f(x)f(y)$, $f\left(\frac{1}{2}\right) = -1$. Then the value of $\sum_{k=1}^{20}\frac{1}{\sin(k)\sin(k + f(k))}$ is equal to :

- **(A)** $\sec^2(21)\sin(20)\sin(2)$
- **(B)** $\sec^2(1)\sec(21)\cos(20)$
- **(C)** $\operatorname{cosec}^2(1)\operatorname{cosec}(21)\sin(20)$ ✅
- **(D)** $\operatorname{cosec}^2(21)\cos(20)\cos(2)$

**Answer:** C

**Solution:**

$f : R \to R$

$f(x + y) + f(x - y) = 2f(x)f(y)$, $f\left(\frac{1}{2}\right) = -1$

Put $y = 0 \Rightarrow 2f(x) = 2f(x)f(0)$

$\Rightarrow 2f(x)(f(0) - 1) = 0$

$\Rightarrow f(0) = 1$ or $f(x) = 0\ \forall x$.

But $f\left(\frac{1}{2}\right) = -1 \Rightarrow f(x) = 0\ \forall x$. Rejected.

Hence $f(0) = 1$

Now put $x = 0$ in given $eq^n$. we have

$f(y) + f(-y) = 2f(0)f(y)$

$\Rightarrow f(y) + f(-y) = 2f(y)$

$\Rightarrow f(-y) = f(y) \Rightarrow f$ is even function

Put $x = y \Rightarrow f(2x) + f(0) = 2f^2(x)$

$\Rightarrow f(2x) + 1 = 2f^2(x)$

$\Rightarrow f(1) + 1 = 2f^2\left(\frac{1}{2}\right) = 2$

$\Rightarrow f(1) = 1$ ............. (1)

Put $y = 1$ is given function equation we have

$f(x + 1) + f(x - 1) = 2f(x)$ ............. (2)

$\Rightarrow f(x + 1), f(x), f(x - 1)$ are in AP $\forall x$.

$f(0) = 1$ & $f(1) = 1$

$\Rightarrow f(2) = f(3) = \ldots\ldots = f(20) = 1$

Hence $\sum_{k=1}^{20}\frac{1}{\sin k\,\sin(k + f(k))}$

$= \sum_{k=1}^{20}\frac{1}{\sin k\,\sin(k + 1)}$

$= \sum_{k=1}^{20}\frac{1}{\sin 1}\frac{\sin((k + 1) - k)}{\sin k\,\sin(k + 1)}$

$= \operatorname{Cosec} 1\sum_{k=1}^{20}\{\cot k - \cot(k + 1)\}$

$= \operatorname{Cosec} 1\ \{(\cot 1 - \cot 2) + (\cot 2 - \cot 3) + (\cot 3 - \cot 4) + \ldots\ldots + (\cot 20 - \cot 21)\}$

$= \operatorname{Cosec} 1\ \{\cot 1 - \cot 21\}$

$= \operatorname{Cosec} 1 \cdot \frac{\sin(21 - 1)}{\sin 1 \cdot \sin 21}$

$= \operatorname{Cosec}^2 1 \cdot \sin 20\ \operatorname{Cosec} 21$


---

## Q15 · Application of Integrals · OK · PDF page 10

The area of the region bounded by $y - x = 2$ and $x^2 = y$ is equal to :

- **(A)** $\frac{2}{3}$
- **(B)** $\frac{4}{3}$
- **(C)** $\frac{9}{2}$ ✅
- **(D)** $\frac{16}{3}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-07-27-s2-mat-q15/1.png" alt="The parabola y = x^2 and the line y = x + 2 drawn together; they meet at (-1, 1) and (2, 4), with the line crossing the y-axis at (0, 2). The region between them is the required area.">

$x^2 - x - 2 = 0$

$(x - 2)(x + 1) = 0$

Required area $= \frac{1}{2}(3)(5) - \int_{-1}^{2}x^2\,dx$

$= \frac{15}{2} - \frac{1}{3}(8 + 1)$

$= \frac{15}{2} - 3 = \frac{9}{2}$ sq. unit


---

## Q16 · Probability · OK · PDF page 11

A student appeared in an examination consisting of 8 true-false type question. The student guesses the answer with equal probability. The smallest value of n, so that the probability of guessing at least 'n' correct answers is less than $\frac{1}{2}$, is :

- **(A)** 6
- **(B)** 3
- **(C)** 4
- **(D)** 5 ✅

**Answer:** D

**Solution:**

If guessing the correct answer is called success then probability of success is $p = \frac{1}{2}$

and $q = \frac{1}{2}$ (failure)

Now probability of at least n success $\lt \frac{1}{2}$

$\sum_{r=n}^{8}{}^8C_r\left(\frac{1}{2}\right)^r\left(\frac{1}{2}\right)^{r-8} \lt \frac{1}{2}$

$\Rightarrow {}^8C_n + {}^8C_{n+1} + \ldots\ldots + {}^8C_8 \lt 2^7$

$\Rightarrow {}^8C_5 + {}^8C_6 + {}^8C_7 + {}^8C_8 \lt 2^7$

Hence least value of n = 5.


---

## Q17 · Three Dimensional Geometry · OK · PDF page 12

For real numbers $\alpha$ and $\beta \ne 0$, if the point of intersection of the straight lines $\frac{x - \alpha}{1} = \frac{y - 1}{2} = \frac{z - 1}{3}$ and $\frac{x - 4}{\beta} = \frac{y - 6}{3} = \frac{z - 7}{3}$ lies on the plane $x + 2y - z = 8$, then $\alpha - \beta$ is equal to :

- **(A)** 5
- **(B)** 3
- **(C)** 7 ✅
- **(D)** 9

**Answer:** C

**Solution:**

Let $L_1 : \frac{x - \alpha}{1} = \frac{y - 1}{2} = \frac{z - 1}{3}$

and $L_2 : \frac{x - 4}{\beta} = \frac{y - 6}{3} = \frac{z - 7}{3}$

any point on line $L_1 \equiv (r_1 + \alpha,\ 2r_1 + 1,\ 3r_1 + 1)$

and on line $L_2 \equiv (\beta r_2 + 4,\ 3r_2 + 6,\ 3r_2 + 7)$

for intersection point $r_1 + \alpha = \beta r_2 + 4$ ...... (1)

$2r_1 + 1 = 3r_2 + 6$ .......(2)

$3r_1 + 1 = 3r_2 + 7$ ...... (3)

Solving (2) & (3), we get $r_1 = 1,\ r_2 = -1$

From (1) $1 + \alpha = -\beta + 4 \Rightarrow \alpha + \beta = 3$

Intersection point is $(1 + \alpha, 3, 4)$ which lies on the plane $x + 2y - z = 8$

$\Rightarrow 1 + \alpha + 6 - 4 = 8$

$\Rightarrow \alpha = 5$ and $\beta = -2$

$\Rightarrow (\alpha - \beta) = 7$


---

## Q18 · Sequences and Series · OK · PDF page 12

If $\tan\left(\frac{\pi}{9}\right), x, \tan\left(\frac{7\pi}{18}\right)$ are in arithmetic progression and $\tan\left(\frac{\pi}{9}\right), y, \tan\left(\frac{5\pi}{18}\right)$ are also in arithmetic progression, then $|x - 2y|$ is equal to :

- **(A)** 1
- **(B)** 3
- **(C)** 0 ✅
- **(D)** 4

**Answer:** C

**Solution:**

$\left|\frac{1}{2}\left(\tan\frac{\pi}{9} + \tan\frac{7\pi}{18}\right) - \tan\frac{\pi}{9} - \tan\frac{5\pi}{18}\right|$

$\because 2x = \tan\frac{\pi}{9} + \tan\frac{7\pi}{18}$ and $2y = \tan\frac{\pi}{9} + \tan\frac{5\pi}{18}$

$\left|\frac{1}{2}\left(\cot\frac{\pi}{9} - \tan\frac{\pi}{9}\right) - \tan\frac{5\pi}{18}\right|$

$\left|\frac{1}{2} \times 2\cot\frac{2\pi}{9} - \tan\frac{5\pi}{18}\right|$

$|\cot 40^\circ - \tan 50^\circ| = 0$


---

## Q19 · Application of Derivatives · OK · PDF page 13

Let $f : (a, b) \to R$ be twice differentiable function such that $f(x) = \int_a^x g(t)\,dt$ for a differentiable function $g(x)$.

If $f(x) = 0$ has exactly five distinct roots in $(a, b)$ then $g(x)g'(x) = 0$ has at least :

- **(A)** seven roots in $(a, b)$ ✅
- **(B)** five roots in $(a, b)$
- **(C)** three roots in $(a, b)$
- **(D)** twelve roots in $(a, b)$

**Answer:** A

**Solution:**

$f'(x) = g(x)$

$g'(x) = f''(x)$

$f(x) = \int_a^x g(t)\,dt$

$g(x) = f'(x)$

$g'(x) = f''(x)$

$g(x) \cdot g'(x) = f'(x)f''(x)$

Graph of $f(x)$ can be drawn as

<img src="images/jeemain-2021-07-27-s2-mat-q19/1.png" alt="A wavy curve crossing the x-axis five times, used to show a function f(x) with five roots.">

If $f(x) = 0$ has atleast 5 real roots

$f'(x) = 0$ has atleast 4 real root

$f''(x) = 0$ has atleast 3 real root

$f'(x)f''(x) = 0$ has atleast 7 real root

$g(x)g'(x) = 0$ has atleast 7 real root


---

## Q20 · Relations and Functions · OK · PDF page 13

Let N be the set of natural numbers and a relation R and N be defined by

$R = \{(x, y) \in N \times N : x^3 - 3x^2y - xy^2 + 3y^3 = 0\}$. Then the relation R is :

- **(A)** reflexive and symmetric, but not transitive
- **(B)** an equivalence relation
- **(C)** reflexive but neither symmetric nor transitive ✅
- **(D)** symmetric but neither reflexive nor transitive

**Answer:** C

**Solution:**

$x^3 - 3x^2y - xy^2 + 3y^3 = 0$

$x^2(x - 3y) - y^2(x - 3y) = 0$

$(x^2 - y^2)(x - 3y) = 0$

$(x - y)(x + y)(x - 3y) = 0$

$\Rightarrow x = y,\ x = -y$ or $x = 3y$

Reflexive Relation :

Let $x\,R\,x \Rightarrow x^3 - 3x^3 - x^3 + 3x^3 = 0$

Hence R is reflexive.

Symmetric :

Now Let $3y\,R\,y$ then $(3y)^3 - 3(3y)^2(y) - (3y)(y^2) + 3y^3 = 0$

But y is not relating to 3y as $y^3 - 3y^2(3y) - y(3y)^2 + 3(3y)^3 = 64y^3 \ne 0$

Transitive :

As $9x\,R\,3x$ and $3x\,R\,x$ but 9x is not relating x.

Hence not transitive.


---

## Q21 · Permutations and Combinations · OK · PDF page 14

Let n be a non-negative integer. Then the number of divisors of the form \"4n + 1\" of the number $(10)^{10} \cdot (11)^{11} \cdot (13)^{13}$ is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 924 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 1.

**Solution:**

$N = 2^{10} \cdot 5^{10} \cdot 11^{11} \cdot 13^{13}$.

There should not any power of 2

All divisors $5^{10}$ and $13^{13}$ of form $(4\lambda + 1)$,

so divisors of $5^{10} \times 13^{13} = 11 \times 14$

Total number of divisors of $11^{11}$ is of the form $(4\lambda + 1)$ can be obtained if and only if we take even power of 11

So number of divisors $= 6\{0, 2, 4, 6, 8, 10\}$

Total divisors of the form of $4n + 1 = 11 \times 6 \times 14 = 924$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 14

The distance of the point P(3, 4, 4) from the point of intersection of the line joining the points Q(3, -4, -5) and R(2, -3, 1) and the plane $2x + y + z = 7$, is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 7 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 2.

**Solution:**

Equation of the line joining the points Q(3, -4, -5) and R(2, -3, 1)

$\Rightarrow \frac{x - 3}{-1} = \frac{y + 4}{1} = \frac{z + 5}{6}$

Any point on line $(-r + 3,\ r - 4,\ 6r - 5)$ which lies on the plane

Now $2(-r + 3) + r - 4 + 6r - 5 = 7 \Rightarrow r = 2$

Intersection point S(1, -2, 7)

$PS = \sqrt{4 + 36 + 9} = 7$


---

## Q23 · Complex Numbers and Quadratic Equations · OK · PDF page 15

The number of real roots of the equation $e^{4x} - e^{3x} - 4e^{2x} - e^x + 1 = 0$ is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 3.

**Solution:**

$e^{4x} - e^{3x} - 4e^{2x} - e^x + 1 = 0$

$e^{2x} - e^x - 4 - \frac{1}{e^x} + \frac{1}{e^{2x}} = 0$

$\Rightarrow \left(e^x + \frac{1}{e^x}\right)^2 - 2 - \left(e^x + \frac{1}{e^x}\right) - 4 = 0$

$\Rightarrow \left(e^x + \frac{1}{e^x}\right)^2 - \left(e^x + \frac{1}{e^x}\right) - 6 = 0$

Put $e^x + \frac{1}{e^x} = t$

$\Rightarrow t^2 - t - 6 = 0$

$t = 3,\ t = -2$ (not possible)

$\Rightarrow e^x + \frac{1}{e^x} = 3$

$e^{2x} - 3e^x + 1 = 0$

Put $e^x = p$

$\Rightarrow p^2 - 3p + 1 = 0$

$\Rightarrow$ number of solutions = 2


---

## Q24 · Matrices · OK · PDF page 15

If $A = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$ and $M = A + A^2 + A^3 + \ldots\ldots + A^{20}$, then the sum of all the elements of the matrix M is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 2020 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 4.

**Solution:**

$A^2 = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{bmatrix}$

$A^3 = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 3 & 6 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{bmatrix}$

$T_n = 1 + 2 + \ldots\ldots + n = \frac{n(n + 1)}{2} = \frac{20 \times 21}{2} = 210$

$S_n = \frac{1}{2}\left(\frac{n(n + 1)(2n + 1)}{6} + \frac{n(n + 1)}{2}\right)$

$= \frac{n(n + 1)}{4}\left(\frac{2n + 1}{3} + 1\right)$

$= \frac{n(n + 1)(n + 2)}{6} = \frac{20 \times 21 \times 22}{6} = 1540$

$M = \begin{bmatrix} 1 + 1 + \ldots 20\text{ times} & 1 + 2 + 3 + \ldots.. + 20 & S_n \\ 0 & 1 + 1 + 1 + \ldots 20\text{ times} & 1 + 2 + 3 + \ldots. + 20 \\ 0 & 0 & 1 + 1 + 1 + \ldots 20\text{ times} \end{bmatrix}$

$M = \begin{bmatrix} 20 & 210 & 1540 \\ 0 & 20 & 210 \\ 0 & 0 & 20 \end{bmatrix}$

Sum of elements of $M = 3(20) + 420 + 1540 = 2020$


---

## Q25 · Differential Equations · OK · PDF page 16

Let $y = y(x)$ be the solution of the different equation $dy = e^{\alpha x + y}dx$; $\alpha \in N$.

If $y(\log_e 2) = \log_e 2$ and $y(0) = \log_e\left(\frac{1}{2}\right)$, then the value of $\alpha$ is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 5.

**Solution:**

$dy = e^{\alpha x + y}dx$

$\Rightarrow e^{-y}dy = e^{\alpha x}dx$

$\Rightarrow -e^{-y} = \frac{e^{\alpha x}}{\alpha} + c$

Now $y(\ell n 2) = \ell n 2$ and $y(0) = -\ell n 2$

$\Rightarrow -e^{-\ell n 2} = \frac{e^{\alpha \ell n 2}}{\alpha} + c \Rightarrow \frac{2^\alpha}{\alpha} + c = -\frac{1}{2}$ ...... (i)

And $-e^{\ell n 2} = \frac{1}{\alpha} + c \Rightarrow \frac{1}{\alpha} + c = -2$ ......(ii)

Solving (i) and (ii) $\frac{2^\alpha - 1}{\alpha} = \frac{3}{2} \Rightarrow \alpha = 2$


---

## Q26 · Complex Numbers and Quadratic Equations · OK · PDF page 17

If the real part of the complex number $z = \frac{3 + 2i\cos\theta}{1 - 3i\cos\theta}$, $\theta \in \left(0, \frac{\pi}{2}\right)$ is zero, then the value of $\sin^2 3\theta + \cos^2\theta$ is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 6.

**Solution:**

$z = \left(\frac{3 + 2i\cos\theta}{1 - 3i\cos\theta}\right) = \left(\frac{3 + 2i\cos\theta}{1 - 3i\cos\theta}\right)\left(\frac{1 + 3i\cos\theta}{1 + 3i\cos\theta}\right)$

$z = \frac{3 - 6\cos^2\theta + 11i\cos\theta}{1 + 9\cos^2\theta}$

Given $\text{Re}(z) = 0 \Rightarrow \frac{3 - 6\cos^2\theta}{1 + 9\cos^2\theta} = 0 \Rightarrow \cos^2\theta = \frac{1}{2} \Rightarrow \theta = \frac{\pi}{4}$

$\sin^2 3\theta + \cos^2\theta = \frac{1}{2} + \frac{1}{2} = 1$


---

## Q27 · Sets · OK · PDF page 17

Let $A = \{n \in N \mid n^2 \le n + 10{,}000\}$, $B = \{3k + 1 \mid k \in N\}$ and $C = \{2k \mid k \in N\}$, then the sum of all the elements of the set $A \cap (B - C)$ is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 832 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 7.

**Solution:**

$A = \{n \in N \mid n^2 \le n + 10{,}000\}$

$n^2 - n \le 10{,}000$

$\Rightarrow n \le 100$ and $n \in N$

$\Rightarrow A = \{1, 2, 3, \ldots\ldots, 100\}$

Now $B = \{3k + 1 \mid k \in N\}$

$= \{4, 7, 10, 13, \ldots\ldots\}$

and $C = \{2k \mid k \in N\}$

$\{2, 4, 6, 8, 10, \ldots\ldots\ldots\}$

$\Rightarrow B - C = \{7, 13, 19, 25, \ldots\ldots\} = 6k + 1$ form

$\Rightarrow A \cap (B - C) = \{7, 13, 19, 25, \ldots\ldots\ldots, 97\}$

Sum of the elements of $A \cap (B - C)$

$= 7 + 13 + 19 + 25 + \ldots\ldots + 97$

$= \frac{16}{2}[7 + 97]$

$= 8 \times 104$

$= 832$


---

## Q28 · Integrals · OK · PDF page 18

If $\int_0^\pi (\sin^3 x)e^{-\sin^2 x}dx = \alpha - \frac{\beta}{e}\int_0^1 \sqrt{t}\,e^t\,dt$, then $\alpha + \beta$ is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 5 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 8.

**Solution:**

$I = \int_0^\pi (1 - \cos^2 x)\sin x\,e^{-(1 - \cos^2 x)}dx$

If $f(x) = f(2a - x)$, then $\int_0^{2a} f(x)dx = 2\int_0^a f(x)dx$

$I = 2\int_0^{\pi/2}(1 - \cos^2 x)\sin x\,e^{-(1 - \cos^2 x)}dx$

Let $\cos^2 x = t \Rightarrow -2\cos x\sin x\,dx = dt$

$I = 2\int_1^0 (1 - t)\sin x\,e^{-(1 - t)}dx$

$I = -2\int_0^1 (1 - t)e^{(t - 1)}\frac{dt}{-2\cos x}$

$I = \frac{1}{e}\int_0^1 (1 - t)e^t\frac{dt}{\sqrt{t}}$

$I = \frac{1}{e}\left\{\int_0^1 \frac{1}{\sqrt{t}}e^t dt - \int_0^1 \sqrt{t}\,e^t dt\right\}$

$I = \frac{1}{e}\left\{\left(2\sqrt{t}\,e^t\right)_0^1 - 2\int_0^1 \sqrt{t}\,e^t dt - \int_0^1 \sqrt{t}\,e^t dt\right\}$

$= \frac{1}{e}\left\{2e - 3\int_0^1 \sqrt{t}\,e^t dt\right\}$

$= 2 - \frac{3}{e}\int_0^1 \sqrt{t}\,e^t dt$

$\Rightarrow \alpha = 2,\ \beta = 3$

$\Rightarrow \alpha + \beta = 5$


---

## Q29 · Vector Algebra · OK · PDF page 18

Let $\vec{a} = \hat{i} - \alpha\hat{j} + \beta\hat{k}$, $\vec{b} = 3\hat{i} + \beta\hat{j} - \alpha\hat{k}$ and $\vec{c} = -\alpha\hat{i} - 2\hat{j} + \hat{k}$, where $\alpha$ and $\beta$ are integers. If $\vec{a} \cdot \vec{b} = -1$ and $\vec{b} \cdot \vec{c} = 10$, then $(\vec{a} \times \vec{b}) \cdot \vec{c}$ is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 9 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 9.

**Solution:**

$\vec{a} = \hat{i} - \alpha\hat{j} + \beta\hat{k}$

$\vec{b} = 3\hat{i} + \beta\hat{j} - \alpha\hat{k}$

$\vec{c} = -\alpha\hat{i} - 2\hat{j} + \hat{k}$

Given $\vec{a} \cdot \vec{b} = -1 \Rightarrow 3 - \alpha\beta - \alpha\beta = -1$

$\Rightarrow 2\alpha\beta = 4 \Rightarrow \alpha\beta = 2$ ... (1)

$\vec{b} \cdot \vec{c} = 10 \Rightarrow -3\alpha - 2\beta - \alpha = 10 \Rightarrow 2\alpha + \beta = -5$ ...(2)

Solving (1) & (2), we get

$\alpha = -2,\ \beta = -1$

Now, $(\vec{a} \times \vec{b}) \cdot \vec{c} = \begin{vmatrix} 1 & 2 & -1 \\ 3 & -1 & 2 \\ 2 & -2 & 1 \end{vmatrix} = 1[-1 + 4] - 2[3 - 4] - 1[-6 + 2] = 3 + 2 + 4 = 9$


---

## Q30 · Conic Sections · OK · PDF page 19

Let E be an ellipse whose axes are parallel to the co-ordinates axes, having its centre at (3, -4) one focus at (4, -4) and one vertex at (5, -4). If $mx - y = 4$, $m \gt 0$ is a tangent to the ellipse E, then the value of $5m^2$ is equal to : \_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

> ⚠️ The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number 10.

**Solution:**

Equation of the ellipse is $\frac{(x - 3)^2}{a^2} + \frac{(y + 4)^2}{b^2} = 1$

$\frac{4}{a^2} = 1 \Rightarrow a^2 = 4$

$a - ae = 1$

$2 - 2e = 1 \Rightarrow e = \frac{1}{2}$

$b^2 = a^2 - a^2e^2 = 4 - 4\left(\frac{1}{4}\right) = 3$

$\Rightarrow \frac{(x - 3)^2}{4} + \frac{(y + 4)^2}{3} = 1$

Tangent $\to y + 4 = m(x - 3) \pm \sqrt{4m^2 + 3}$

Given tangent is $y = mx - 4$

$3m = \pm\sqrt{4m^2 + 3} \Rightarrow 9m^2 = 4m^2 + 3$

$5m^2 = 3$
