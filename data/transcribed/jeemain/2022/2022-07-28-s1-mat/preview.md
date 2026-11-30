# 28 Jul 2022 Shift 1 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-07-28-s1/resonance_Mathematics-v1.pdf`


---

## Q1 · Differential Equations · OK · PDF page 2

Let the solution curve of the differential equation $x\,dy = \left(\sqrt{x^2 + y^2} + y\right)dx$, $x \gt 0$, intersect the line $x = 1$ at $y = 0$ and the line $x = 2$ at $y = \alpha$. Then the value of $\alpha$ is :

- **(A)** $\frac{1}{2}$
- **(B)** $\frac{3}{2}$ ✅
- **(C)** $-\frac{3}{2}$
- **(D)** $\frac{5}{2}$

**Answer:** B

**Solution:**

$\frac{dy}{dx} = \frac{y}{x} + \sqrt{1 + \left(\frac{y}{x}\right)^2}$ homogeneous differential equation

put $y = vx \Rightarrow \frac{dy}{dx} = v + x\frac{dv}{dx}$

$v + x\frac{dv}{dx} = v + \sqrt{1 + v^2}$

$\frac{dv}{\sqrt{1 + v^2}} = \frac{dx}{x}$

$\ell n\left|v + \sqrt{1 + v^2}\right| = \ell nx + \ell nc$

$v + \sqrt{1 + v^2} = cx \Rightarrow y + \sqrt{x^2 + y^2} = cx^2$

given $y(1) = 0 \Rightarrow c = 1$

so $y + \sqrt{x^2 + y^2} = x^2$

when $x = 2$ we have

$y + \sqrt{4 + y^2} = 4$

$4 + y^2 = 16 + y^2 - 8y$

$8y = 12 \Rightarrow y = \frac{3}{2}$


---

## Q2 · Inverse Trigonometric Functions · OK · PDF page 2

Considering only the principal values of the inverse trigonometric functions, the domain of the function $f(x) = \cos^{-1}\left(\frac{x^2 - 4x + 2}{x^2 + 3}\right)$ is :

- **(A)** $\left(-\infty, \frac{1}{4}\right]$
- **(B)** $\left[-\frac{1}{4}, \infty\right)$ ✅
- **(C)** $\left(-\frac{1}{3}, \infty\right)$
- **(D)** $\left(-\infty, \frac{1}{3}\right]$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q3 · Vector Algebra · OK · PDF page 3

Let the vectors $\vec{a} = (1 + t)\hat{i} + (1 - t)\hat{j} + \hat{k}$, $\vec{b} = (1 - t)\hat{i} + (1 + t)\hat{j} + 2\hat{k}$ and $\vec{c} = t\hat{i} - t\hat{j} + \hat{k}$, $t \in \mathbf{R}$ be such that for $\alpha, \beta, \gamma \in \mathbf{R}$, $\alpha\vec{a} + \beta\vec{b} + \gamma\vec{c} = \vec{0} \Rightarrow \alpha = \beta = \gamma = 0$. Then, the set of all values of t is :

- **(A)** a non-empty finite set
- **(B)** equal to $\mathbf{N}$
- **(C)** equal to $\mathbf{R} - \{0\}$ ✅
- **(D)** equal to $\mathbf{R}$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q4 · Inverse Trigonometric Functions · OK · PDF page 3

Considering the principal values of the inverse trigonometric functions, the sum of all the solutions of the equation $\cos^{-1}(x) - 2\sin^{-1}(x) = \cos^{-1}(2x)$ is equal to :

- **(A)** 0 ✅
- **(B)** 1
- **(C)** $\frac{1}{2}$
- **(D)** $-\frac{1}{2}$

**Answer:** A

**Solution:**

$\cos^{-1}x - \cos^{-1}2x = 2\sin^{-1}x$ $\because -1 \le 2x \le 1$, $-\frac{1}{2} \le x \le \frac{1}{2}$

$\Rightarrow \cos^{-1}\left[2x^2 - \sqrt{1 - x^2}\sqrt{1 - 4x^2}\right] = 2\sin^{-1}x$

$\Rightarrow \cos^{-1}\left[2x^2 - \sqrt{1 + 4x^4 - 5x^2}\right] = \sin^{-1}\left(2x\sqrt{1 - x^2}\right)$

$\Rightarrow \cos^{-1}\left[2x^2 - \sqrt{1 - 5x^2 + 4x^4}\right] = \cos^{-1}\left(\sqrt{1 - 4x^2(1 - x^2)}\right)$

$\Rightarrow 2x^2 - \sqrt{1 - 5x^2 + 4x^4} = \sqrt{1 - 4x^2 + 4x^4}$

$\Rightarrow 2x^2 - \sqrt{1 - 5x^2 + 4x^4} = \left|2x^2 - 1\right|$

$\Rightarrow 2x^2 - \sqrt{1 - 5x^2 + 4x^4} = 1 - 2x^2$

$\Rightarrow (4x^2 - 1) = \sqrt{1 - 5x^2 + 4x^4}$

$\Rightarrow 16x^4 - 8x^2 + 1 = 1 - 5x^2 + 4x^4$

$\Rightarrow 12x^4 - 3x^2 = 0$

$\Rightarrow 3x^2(4x^2 - 1) = 0$

$\Rightarrow x = 0,\ \pm\frac{1}{2}$

sum of all solutions = 0


---

## Q5 · Sets · OK · PDF page 4

Let the operations $*, \odot \in \{\wedge, \vee\}$. If $(p * q) \odot (p \odot \sim q)$ is a tautology, then the ordered pair $(*, \odot)$ is :

- **(A)** $(\vee, \wedge)$
- **(B)** $(\vee, \vee)$ ✅
- **(C)** $(\wedge, \wedge)$
- **(D)** $(\wedge, \vee)$

**Answer:** B

> ⚠️ The source's working labels do not follow the option order (its first block is the case of option D, its third and fourth blocks are both labelled (C)); the answer (B) is correct.

**Solution:**

(A) $(p \wedge q) \vee (p \vee \sim q)$

$= ((p \wedge q) \vee p) \vee \sim q$

$= p \wedge \sim q$ which is not tautology ($p \equiv F$ & $q \equiv T$)

(B) $(p \vee q) \vee (p \vee \sim q)$

$= p \vee (q \vee \sim q)$

$= p \vee t$

$= t$

(C) $(p \vee q) \wedge (p \wedge \sim q)$

$= ((p \vee q) \wedge p) \wedge \sim q$

$= p \wedge \sim q$ not a tautology for ($p \equiv F$)

(C) $(p \wedge q) \wedge (p \wedge \sim q)$

$= p \wedge (q \wedge \sim q)$

$= p \wedge c$

$= c$ is contradiction


---

## Q6 · Vector Algebra · OK · PDF page 4

Let a vector $\vec{a}$ has magnitude 9. Let a vector $\vec{b}$ be such that for every $(x, y) \in \mathbf{R} \times \mathbf{R} - \{(0, 0)\}$, the vector $(x\vec{a} + y\vec{b})$ is perpendicular to the vector $(6y\vec{a} - 18x\vec{b})$. Then the value of $\left|\vec{a} \times \vec{b}\right|$ is equal to :

- **(A)** $9\sqrt{3}$
- **(B)** $27\sqrt{3}$ ✅
- **(C)** 9
- **(D)** 81

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q7 · Straight Lines · OK · PDF page 5

For $t \in (0, 2\pi)$, if ABC is an equilateral triangle with vertices $A(\sin t, -\cos t)$, $B(\cos t, \sin t)$ and $C(a, b)$ such that its orthocentre lies on a circle with centre $\left(1, \frac{1}{3}\right)$, then $(a^2 - b^2)$ is equal to :

- **(A)** $\frac{8}{3}$
- **(B)** 8 ✅
- **(C)** $\frac{77}{9}$
- **(D)** $\frac{80}{9}$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q8 · Relations and Functions · OK · PDF page 5

For $\alpha \in \mathbf{N}$, consider a relation R on $\mathbf{N}$ given by $R = \{(x, y) : 3x + \alpha y$ is a multiple of $7\}$. The relation R is an equivalence relation if and only if :

- **(A)** $\alpha = 14$
- **(B)** $\alpha$ is a multiple of 4
- **(C)** 4 is the remainder when $\alpha$ is divided by 10
- **(D)** 4 is the remainder when $\alpha$ is divided by 7 ✅

**Answer:** D

**Solution:**

As R is reflexive $\Rightarrow xRx \Rightarrow (3x + \alpha x)$ is multiple of 7

$\Rightarrow (3 + \alpha)$ is multiple of 7 $\forall x \in \mathbf{N}$

$\Rightarrow \alpha = 7k + 4,\ k \in I$

Also R is symmetric $\Rightarrow xRy$ then $yRx$

$\Rightarrow (3x + \alpha y) = 7\lambda_1$ and $3y + \alpha x = 7\lambda_2$

$\Rightarrow (3 + \alpha)x + (3 + \alpha)y = 7(\lambda_1 + \lambda_2)$

$\Rightarrow (3 + \alpha)(x + y) = 7(\lambda_1 + \lambda_2)$

so $3 + \alpha$ is multiple of 7

$\Rightarrow \alpha = 7\lambda - 3$ or $\alpha = 7\mu + 4,\ \mu \in I$

again R is transitive then

$xRy$ & $yRz \Rightarrow xRz$

$\Rightarrow 3x + \alpha y = 7\lambda\ ;\ 3y + \alpha z = 7\lambda_2$ and $3x + \alpha z = 7\lambda$

$\Rightarrow 3x + 7\lambda_2 - 3y = 7\lambda$

$\Rightarrow 7\lambda_1 - \alpha y + 7\lambda_2 - 3y = 7\lambda$

$\Rightarrow y(\alpha + 3) = 7k_1$

$\Rightarrow$ for $y \in \mathbf{N}$, $\alpha + 3 = 7k - 3$ or $7k + 4$ for $k \in I$


---

## Q9 · Probability · BONUS · PDF page 6

Out of 60% female and 40% male candidates appearing in an exam, 60% candidates qualify it. The number of females qualifying the exam is twice the number of males qualifying it. A candidate is randomly chosen from the qualified candidates. The probability, that the chosen candidate is a female, is :

- **(A)** $\frac{3}{4}$ ✅
- **(B)** $\frac{11}{16}$ ✅
- **(C)** $\frac{23}{32}$ ✅
- **(D)** $\frac{13}{16}$ ✅

**Answer:** A, B, C, D

> ⚠️ No option is correct: qualified = 60% of candidates with females twice males, so qualified females are 40% and males 20% of all candidates, and P(female | qualified) = 40/60 = 2/3, which is not among the options (NTA's 3/4 does not follow from the data).

**Solution:**

$F \to \frac{3x}{5}\ \ m \to \frac{2x}{5}$

Qualified $= \frac{3x}{5}$

$M_Q = y,\ F_Q = 2y$

$y + 2y = \frac{3x}{5} \Rightarrow y = \frac{x}{5}$

Required Probability $= \frac{2y}{3x/5} = \frac{2}{3}$


---

## Q10 · Differential Equations · OK · PDF page 6

If $y = y(x),\ x \in (0, \pi/2)$ be the solution curve of the differential equation $(\sin^2 2x)\frac{dy}{dx} + (8\sin^2 2x + 2\sin 4x)y = 2e^{-4x}(2\sin 2x + \cos 2x)$, with $y(\pi/4) = e^{-\pi}$, then $y(\pi/6)$ is equal to :

- **(A)** $\frac{2}{\sqrt{3}}e^{-2\pi/3}$ ✅
- **(B)** $\frac{2}{\sqrt{3}}e^{2\pi/3}$
- **(C)** $\frac{1}{\sqrt{3}}e^{-2\pi/3}$
- **(D)** $\frac{1}{\sqrt{3}}e^{2\pi/3}$

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q11 · Conic Sections · OK · PDF page 7

If the tangents drawn at the points P and Q on the parabola $y^2 = 2x - 3$ intersect at the point R(0, 1), then the orthocentre of the triangle PQR is :

- **(A)** $(0, 1)$
- **(B)** $(2, -1)$ ✅
- **(C)** $(6, 3)$
- **(D)** $(2, 1)$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q12 · Conic Sections · OK · PDF page 7

Let C be the centre of the circle $x^2 + y^2 - x + 2y = \frac{11}{4}$ and P be a point on the circle. A line passes through the point C, makes an angle of $\frac{\pi}{4}$ with the line CP and intersects the circle at the points Q and R. Then the area of the triangle PQR (in unit$^2$) is :

- **(A)** 2
- **(B)** $2\sqrt{2}$ ✅
- **(C)** $8\sin\left(\frac{\pi}{8}\right)$
- **(D)** $8\cos\left(\frac{\pi}{8}\right)$

**Answer:** B

> ⚠️ The source prints the last step as 2/√2 + 2/2 = 2√2; it is typed as 2/√2 + 2/√2 so that it adds up.

**Solution:**

QR (diameter) $= 2\sqrt{\left(-\frac{1}{2}\right)^2 + (1)^2 + \frac{11}{4}} = 2\sqrt{4} = 4$

<img src="images/jeemain-2022-07-28-s1-mat-q12/1.png" alt="Circle with centre C and a point P on it; a line through C at 45 degrees to CP meets the circle at Q and R, with the triangle PQR drawn dashed">

Area of $\triangle PQR$

$= \frac{1}{2}(2)(2)(\sin 45^\circ) + \frac{1}{2}(2)(2)\sin 135^\circ = \frac{2}{\sqrt{2}} + \frac{2}{\sqrt{2}} = 2\sqrt{2}$


---

## Q13 · Binomial Theorem · OK · PDF page 7

The remainder when $7^{2022} + 3^{2022}$ is divided by 5 is :

- **(A)** 0
- **(B)** 2
- **(C)** 3 ✅
- **(D)** 4

**Answer:** C

**Solution:**

$7^{2022} + 3^{2022} = (5 + 2)^{2022} + (5 - 2)^{2022}$

Remainder $= 2^{2022} + (-2)^{2022} = 2\cdot(2^{2022})$

$= 2\cdot 4^{1011} = 2(5 - 1)^{1011}$

$R = 2(-1)^{1011} = -2$

Remainder 3


---

## Q14 · Matrices · OK · PDF page 8

Let the matrix $A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix}$ and the matrix $B_0 = A^{49} + 2A^{98}$. If $B_n = \mathrm{Adj}(B_{n-1})$ for all $n \ge 1$, then $\det(B_4)$ is equal to :

- **(A)** $3^{28}$
- **(B)** $3^{30}$
- **(C)** $3^{32}$ ✅
- **(D)** $3^{36}$

**Answer:** C

**Solution:**

$A^2 = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} = I$

$B_0 = (A^2)^{49} + 2(A^2)^{24}A \Rightarrow B_0 = 2A + I$

$B_0 = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 3 \end{bmatrix} \Rightarrow |B_0| = -9$

$B_4 = \mathrm{adj}\,B_3 = \mathrm{adj}(\mathrm{adj}\,B_2) = \mathrm{adj}(\mathrm{adj}(\mathrm{adj}\,B_1)) = \mathrm{adj}(\mathrm{adj}(\mathrm{adj}(\mathrm{adj}\,B_0)))$

$|B_4| = |B_0|^{(3-1)^4} = |B_0|^{16} = (-9)^{16} = 3^{32}$


---

## Q15 · Complex Numbers and Quadratic Equations · OK · PDF page 8

Let $S_1 = \{z_1 \in \mathbf{C} : |z_1 - 3| = \frac{1}{2}\}$ and $S_2 = \{z_2 \in \mathbf{C} : |z_2 - |z_2 + 1|| = |z_2 + |z_2 - 1||\}$. Then, for $z_1 \in S_1$ and $z_2 \in S_2$, the least value of $|z_2 - z_1|$ is :

- **(A)** 0
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{3}{2}$ ✅
- **(D)** $\frac{5}{2}$

**Answer:** C

**Solution:**

$\because |z_2 + |z_2 - 1||^2 = |z_2 - |z_2 + 1||^2$

$\Rightarrow (z_2 + |z_2 - 1|)(\bar{z}_2 + |z_2 - 1|)$

$= (z_2 - |z_2 + 1|)(\bar{z}_2 + |z_2 - 1|)$

$\Rightarrow |z_2 - 1|\,(z_2 + \bar{z}_2) + |z_2 - 1|^2 = -(z_2 + \bar{z}_2)\,|z_2 + 1| + |z_2 + 1|^2$

$\Rightarrow |z_2 - 1| \cdot 2x + (x - 1)^2 + y^2 = -2x\,|z_2 + 1| + (x + 1)^2 + y^2$

$\Rightarrow 2x\,|z_2 - 1| - 2x = -2x\,|z_2 + 1| + 2x$

$\Rightarrow x = 0$ or $|z_2 + 1| + |z_2 - 1| = 2$

$\Rightarrow$ x lies on y-axis or the line segment joining $(1, 0)$ & $(-1, 0)$

<img src="images/jeemain-2022-07-28-s1-mat-q15/1.png" alt="Axes with points B (-1) and A (1) on the x-axis, and a circle with centre (3, 0) that meets the x-axis at P (5/2, 0)">

Least value of $|z_1 - z_2| = AP = \frac{3}{2}$


---

## Q16 · Three Dimensional Geometry · OK · PDF page 9

The foot of the perpendicular from a point on the circle $x^2 + y^2 = 1,\ z = 0$ to the plane $2x + 3y + z = 6$ lies on which one of the following curves ?

- **(A)** $(6x + 5y - 12)^2 + 4(3x + 7y - 8)^2 = 1,\ z = 6 - 2x - 3y$
- **(B)** $(5x + 6y - 12)^2 + 4(3x + 5y - 9)^2 = 1,\ z = 6 - 2x - 3y$ ✅
- **(C)** $(6x + 5y - 14)^2 + 9(3x + 5y - 7)^2 = 1,\ z = 6 - 2x - 3y$
- **(D)** $(5x + 6y - 14)^2 + 9(3x + 7y - 8)^2 = 1,\ z = 6 - 2x - 3y$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q17 · Application of Derivatives · OK · PDF page 9

If the minimum value of $f(x) = \frac{5x^2}{2} + \frac{\alpha}{x^5}$, $x \gt 0$, is 14, then the value of $\alpha$ is equal to :

- **(A)** 32
- **(B)** 64
- **(C)** 128 ✅
- **(D)** 256

**Answer:** C

**Solution:**

$f(x) = \frac{5x^2}{2} + \frac{\alpha}{x^5}$

$f'(x) = 5x - \frac{5\alpha}{x^6}$

where $f'(x) = 0 \Rightarrow \frac{x^7 - \alpha}{x^6} = 0 \Rightarrow x = (\alpha)^{1/7}$

Sign of $f'(x)$: negative for $0 \lt x \lt \alpha^{1/7}$, positive for $x \gt \alpha^{1/7}$

$f(x)$ is minimum at $x = \alpha^{1/7}$

$f(\alpha^{1/7}) = \frac{5x^7 + 2\alpha}{2 \times 5} = \frac{7\alpha}{2(\alpha)^{5/7}} = 14$

$\Rightarrow \alpha^{2/7} = 4 \Rightarrow \alpha = 2^7 = 128$


---

## Q18 · Relations and Functions · OK · PDF page 10

Let $\alpha, \beta$ and $\gamma$ be three positive real numbers. Let $f(x) = \alpha x^5 + \beta x^3 + \gamma x,\ x \in \mathbf{R}$ and $g : \mathbf{R} \to \mathbf{R}$ be such that $g(f(x)) = x$ for all $x \in \mathbf{R}$. If $a_1, a_2, a_3, \ldots, a_n$ be in arithmetic progression with mean zero, then the value of $f\left(g\left(\frac{1}{n}\sum_{i=1}^{n} f(a_i)\right)\right)$ is equal to :

- **(A)** 0 ✅
- **(B)** 3
- **(C)** 9
- **(D)** 27

**Answer:** A

> ⚠️ The printed question is cut off at the right edge of the page ("g : R→" and "arithmetic progression wit"); the missing words are completed.

**Solution:**

*No solution in the source.*


---

## Q19 · Sequences and Series · OK · PDF page 10

Consider the sequence $a_1, a_2, a_3, \ldots$ such that $a_1 = 1,\ a_2 = 2$ and $a_{n+2} = \frac{2}{a_{n+1}} + a_n$ for $n = 1, 2, 3, \ldots$. If $\left(\frac{a_1 + \frac{1}{a_2}}{a_3}\right)\cdot\left(\frac{a_2 + \frac{1}{a_3}}{a_4}\right)\cdot\left(\frac{a_3 + \frac{1}{a_4}}{a_5}\right)\cdots\left(\frac{a_{30} + \frac{1}{a_{31}}}{a_{32}}\right) = 2^{\alpha}\left({}^{61}C_{31}\right)$, then $\alpha$ is equal to :

- **(A)** $-30$
- **(B)** $-31$
- **(C)** $-60$ ✅
- **(D)** $-61$

**Answer:** C

**Solution:**

$\because a_{n+2} = \frac{2}{a_{n+1}} + a_n \Rightarrow a_n a_{n+1} + 1 = a_{n+1}a_{n+2} - 1$

$\Rightarrow a_{n+2}a_{n+1} - a_n a_{n+1} = 2$

put $n = 1, 2, 3, \ldots$ we have

$a_3a_2 - a_2a_1 = 2$

$a_4a_3 - a_3a_2 = 2$

$a_5a_4 - a_4a_3 = 2$

$\vdots$

$a_{n+2}a_{n+1} - a_{n+1}a_n = 2$

by adding we have

$a_{n+2}a_{n+1} = 2n + a_1a_2$

$\Rightarrow a_{n+2}a_{n+1} = 2n + 2 = 2(n + 1)$ ........(1)

Now $\frac{(a_1a_2 + 1)}{a_2a_3}\cdot\frac{(a_2a_3 + 1)}{a_3a_4}\cdot\frac{(a_3a_4 + 1)}{a_4a_5}\cdots\frac{(a_{30}a_{31} + 1)}{a_{31}a_{32}}$

$= \frac{3}{4}\cdot\frac{5}{6}\cdot\frac{7}{8}\cdots\frac{61}{62}$

$= 2\,\frac{61!}{(2\cdot 4\cdot 6\cdots 60)(2\cdot 4\cdot 6\cdots 62)} = \frac{2\cdot 61!}{2^{30}\cdot 30!\cdot 2^{31}\cdot 31!} = 2^{-60}\,{}^{61}C_{31}$


---

## Q20 · Integrals · OK · PDF page 11

The minimum value of the twice differentiable function $f(x) = \int_0^x e^{x-t}f'(t)\,dt - (x^2 - x + 1)e^x$, $x \in \mathbf{R}$, is :

- **(A)** $-\frac{2}{\sqrt{e}}$ ✅
- **(B)** $-2\sqrt{e}$
- **(C)** $-\sqrt{e}$
- **(D)** $\frac{2}{\sqrt{e}}$

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q21 · Permutations and Combinations · OK · PDF page 11

Let S be the set of all passwords which are six to eight characters long, where each character is either an alphabet from {A, B, C, D, E} or a number from {1, 2, 3, 4, 5} with the repetition of characters allowed. If the number of passwords in S whose at least one character is a number from {1, 2, 3, 4, 5} is $\alpha \times 5^6$, then $\alpha$ is equal to \_\_\_\_\_\_\_\_\_\_.


**Answer:** 7073 (± 0)

**Solution:**

Total number of password $= 10^6 + 10^7 + 10^8$

password having no element from set $B = 5^6 + 5^7 + 5^8$

Required number of password $= 10^6 + 10^7 + 10^8 - 5^6 - 5^7 - 5^8$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 11

Let $P(-2, -1, 1)$ and $Q\left(\frac{56}{17}, \frac{43}{17}, \frac{111}{17}\right)$ be the vertices of the rhombus PRQS. If the direction ratios of the diagonal RS are $\alpha, -1, \beta$, where both $\alpha$ and $\beta$ are integers of minimum absolute values, then $\alpha^2 + \beta^2$ is equal to \_\_\_\_\_\_\_\_\_\_.


**Answer:** 450 (± 0)

**Solution:**

*No solution in the source.*


---

## Q23 · Continuity and Differentiability · OK · PDF page 11

Let $f : [0, 1] \to \mathbf{R}$ be a twice differentiable function in $(0, 1)$ such that $f(0) = 3$ and $f(1) = 5$. If the line $y = 2x + 3$ intersects the graph of f at only two distinct points in $(0, 1)$, then the least number of points $x \in (0, 1)$, at which $f''(x) = 0$, is \_\_\_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

*No solution in the source.*


---

## Q24 · Integrals · OK · PDF page 11

If $\int_0^{\sqrt{3}} \frac{15x^3}{\sqrt{1 + x^2 + \sqrt{(1 + x^2)^3}}}\,dx = \alpha\sqrt{2} + \beta\sqrt{3}$, where $\alpha, \beta$ are integers, then $\alpha + \beta$ is equal to \_\_\_\_\_\_\_\_\_\_.


**Answer:** 10 (± 0)

**Solution:**

*No solution in the source.*


---

## Q25 · Matrices · OK · PDF page 12

Let $A = \begin{bmatrix} 1 & -1 \\ 2 & \alpha \end{bmatrix}$ and $B = \begin{bmatrix} \beta & 1 \\ 1 & 0 \end{bmatrix}$, $\alpha, \beta \in \mathbf{R}$. Let $\alpha_1$ be the value of $\alpha$ which satisfies $(A + B)^2 = A^2 + \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix}$ and $\alpha_2$ be the value of $\alpha$ which satisfies $(A + B)^2 = B^2$. Then $|\alpha_1 - \alpha_2|$ is equal to \_\_\_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

*No solution in the source.*


---

## Q26 · Sequences and Series · OK · PDF page 12

For $p, q \in \mathbf{R}$, consider the real valued function $f(x) = (x - p)^2 - q,\ x \in \mathbf{R}$ and $q \gt 0$. Let $a_1, a_2, a_3$ and $a_4$ be in an arithmetic progression with mean p and positive common difference. If $|f(a_i)| = 500$ for all $i = 1, 2, 3, 4$, then the absolute difference between the roots of $f(x) = 0$ is \_\_\_\_\_\_\_\_\_\_.


**Answer:** 50 (± 0)

**Solution:**

*No solution in the source.*


---

## Q27 · Conic Sections · OK · PDF page 12

For the hyperbola $H : x^2 - y^2 = 1$ and the ellipse $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1,\ a \gt b \gt 0$, let the

(1) eccentricity of E be reciprocal of the eccentricity of H, and

(2) the line $y = \sqrt{\frac{5}{2}}\,x + K$ be a common tangent of E and H.

Then $4(a^2 + b^2)$ is equal to \_\_\_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

*No solution in the source.*


---

## Q28 · Statistics · OK · PDF page 12

Let $x_1, x_2, x_3, \ldots, x_{20}$ be in geometric progression with $x_1 = 3$ and the common ratio $\frac{1}{2}$. A new data is constructed replacing each $x_i$ by $(x_i - i)^2$. If $\bar{x}$ is the mean of new data, then the greatest integer less than or equal to $\bar{x}$ is \_\_\_\_\_\_\_\_\_\_.


**Answer:** 142 (± 0)

**Solution:**

*No solution in the source.*


---

## Q29 · Limits and Derivatives · OK · PDF page 12

$\displaystyle\lim_{x \to 0}\left(\frac{(x + 2\cos x)^3 + 2(x + 2\cos x)^2 + 3\sin(x + 2\cos x)}{(x + 2)^3 + 2(x + 2)^2 + 3\sin(x + 2)}\right)^{\frac{100}{x}}$ is equal to \_\_\_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

*No solution in the source.*


---

## Q30 · Complex Numbers and Quadratic Equations · OK · PDF page 12

The sum of all real values of $x$ for which $\frac{3x^2 - 9x + 17}{x^2 + 3x + 10} = \frac{5x^2 - 7x + 19}{3x^2 + 5x + 12}$ is equal to \_\_\_\_\_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

*No solution in the source.*
