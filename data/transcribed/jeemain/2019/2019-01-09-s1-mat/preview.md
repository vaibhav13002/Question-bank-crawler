# 9 Jan 2019 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-01-09-s1/careerpoint_que_1733380722.pdf`


---

## Q1 · Limits and Derivatives · OK · PDF page 28

$\displaystyle\lim_{y \to 0} \frac{\sqrt{1 + \sqrt{1 + y^4}} - \sqrt{2}}{y^4}$

- **(A)** exists and equals $\frac{1}{2\sqrt{2}}$
- **(B)** exists and equals $\frac{1}{4\sqrt{2}}$ ✅
- **(C)** exists and equals $\frac{1}{2\sqrt{2}(\sqrt{2} + 1)}$
- **(D)** does not exist

**Answer:** B

**Solution:**

$\displaystyle\lim_{y \to 0} \frac{\sqrt{1 + \sqrt{1 + y^4}} - \sqrt{2}}{y^4}$

Rationalise

$= \displaystyle\lim_{y \to 0} \frac{\sqrt{1 + \sqrt{1 + y^4}} - \sqrt{2}}{y^4} \times \frac{\sqrt{1 + \sqrt{1 + y^4}} + \sqrt{2}}{\sqrt{1 + \sqrt{1 + y^4}} + \sqrt{2}}$

$= \displaystyle\lim_{y \to 0} \frac{1 + \sqrt{1 + y^4} - 2}{\left(\sqrt{1 + \sqrt{1 + y^4}} + \sqrt{2}\right) y^4}$

$= \displaystyle\lim_{y \to 0} \frac{\sqrt{1 + y^4} - 1}{2\sqrt{2}\, y^4}$

$= \displaystyle\frac{1}{2\sqrt{2}} \lim_{y \to 0} \frac{\left(\sqrt{1 + y^4} - 1\right)\left(\sqrt{1 + y^4} + 1\right)}{\left(\sqrt{1 + y^4} + 1\right) \cdot y^4}$

$= \displaystyle\frac{1}{2\sqrt{2}} \lim_{y \to 0} \frac{1 + y^4 - 1}{y^4\left(\sqrt{1 + y^4} + 1\right)}$

$= \displaystyle\frac{1}{2\sqrt{2}} \times \frac{1}{2} = \frac{1}{4\sqrt{2}}$


---

## Q2 · Sequences and Series · OK · PDF page 29

If a, b and c be three distinct real numbers in G.P. and $a + b + c = xb$, then x cannot be :

- **(A)** $-2$
- **(B)** $2$ ✅
- **(C)** $-3$
- **(D)** $4$

**Answer:** B

**Solution:**

Let 3 distinct numbers are $a, ar, ar^2$

given $a + b + c = xb$

$a + ar + ar^2 = xar$

$1 + r + r^2 = xr$

$r^2 + r(1 - x) + 1 = 0$

$D \ge 0$

$(1 - x)^2 - 4 \ge 0$

$((1 - x) - 2)(1 - x + 2) \ge 0$

$(x + 1)(x - 3) \ge 0$

$x \le -1$ or $x \ge 3$


---

## Q3 · Application of Derivatives · OK · PDF page 29

The maximum volume (in cu.m) of the right circular cone having slant height 3 m is :

- **(A)** $6\pi$
- **(B)** $\frac{4}{3}\pi$
- **(C)** $2\sqrt{3}\pi$ ✅
- **(D)** $3\sqrt{3}\pi$

**Answer:** C

**Solution:**

<img src="images/jeemain-2019-01-09-s1-mat-q3/1.png" alt="a right circular cone with height h marked inside it, base radius r and slant height 3 marked along the slant side">

$V = \frac{1}{3}\pi r^2 h$

(Given $h^2 + r^2 = 9$)

$V = \frac{1}{3}\pi(9 - h^2)h$

$\frac{dV}{dh} = \frac{1}{3}\pi\left[9 - 3h^2\right]$

For maximum & minimum $\frac{dV}{dh} = 0$

$9 = 3h^2$

$h^2 = 3$

$\frac{d^2V}{dh^2} = \frac{1}{3}\pi(-6h) < 0$

Maximum at $h = \sqrt{3}$

$r^2 = 9 - h^2$

$r^2 = 9 - 3$

$r^2 = 6$

$V_{\max} = \frac{1}{3}\pi \times 6 \times \sqrt{3} = 2\sqrt{3}\,\pi$


---

## Q4 · Determinants · OK · PDF page 30

The system of linear equations

$x + y + z = 2$

$2x + 3y + 2z = 5$

$2x + 3y + (a^2 - 1)z = a + 1$

- **(A)** has infinitely many solutions for $a = 4$
- **(B)** has a unique solution for $|a| = \sqrt{3}$
- **(C)** is inconsistent when $|a| = \sqrt{3}$ ✅
- **(D)** is inconsistent when $a = 4$

**Answer:** C

**Solution:**

$\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 2 & 3 & 2 \\ 2 & 3 & a^2 - 1 \end{vmatrix}$

$= 3(a^2 - 1) - 6 - 2(a^2 - 1) + 4 + 0$

$= a^2 - 3$

For unique solution $\Delta \ne 0$

$a \ne \pm\sqrt{3}$

$\therefore$ For inconsistent $|a| = \sqrt{3}$


---

## Q5 · Continuity and Differentiability · OK · PDF page 30

Let $f : R \to R$ be a function defined as

$f(x) = \begin{cases} 5, & \text{if } x \le 1 \\ a + bx, & \text{if } 1 \lt x \lt 3 \\ b + 5x, & \text{if } 3 \le x \lt 5 \\ 30, & \text{if } x \ge 5 \end{cases}$

Then, f is

- **(A)** continuous if $a = 0$ and $b = 5$
- **(B)** continuous if $a = -5$ and $b = 10$
- **(C)** continuous if $a = 5$ and $b = 5$
- **(D)** not continuous for any values of a and b ✅

**Answer:** D

**Solution:**

For f to be continuous at $x = 1$

$f(1^-) = f(1^+)$

$5 = a + b$ $\ldots(1)$

For f to be continuous at $x = 3$

$f(3^-) = f(3^+)$

$a + 3b = b + 15$

$a + 2b = 15$ $\ldots(2)$

From (1) & (2)

$5 + b = 15$

$\Rightarrow b = 10$ & $a = -5$

For f to be continuous at $x = 5$

$f(5^-) = f(5^+)$

$b + 25 = 30$

$b = 5$

not continuous


---

## Q6 · Conic Sections · OK · PDF page 31

Axis of a parabola lies along x-axis. If its vertex and focus are at distances 2 and 4 respectively from the origin, on the positive x-axis then which of the following points does not lie on it ?

- **(A)** $(8, 6)$ ✅
- **(B)** $(4, -4)$
- **(C)** $(6, 4\sqrt{2})$
- **(D)** $(5, 2\sqrt{6})$

**Answer:** A

**Solution:**

<img src="images/jeemain-2019-01-09-s1-mat-q6/1.png" alt="a parabola opening to the right along the x-axis with vertex at (2, 0) and focus S at (4, 0), the distance between them marked a">

Equation of parabola is

$(y - 0)^2 = 4a(x - 2)$

$y^2 = 4 \cdot 2(x - 2)$

$y^2 = 8(x - 2)$

check option (1) is correct


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 31

Let $\alpha$ and $\beta$ be two roots of the equation $x^2 + 2x + 2 = 0$, then $\alpha^{15} + \beta^{15}$ is equal to :

- **(A)** $-256$ ✅
- **(B)** $512$
- **(C)** $-512$
- **(D)** $256$

**Answer:** A

**Solution:**

Equation $x^2 + 2x + 2 = 0$ has roots $\alpha, \beta$

$(x + 1)^2 + 1 = 0$

$x + 1 = \pm i$

$x = -1 \pm i$

Let $\alpha = -1 + i$, $\beta = -1 - i$

$\alpha = \sqrt{2}\, e^{i3\pi/4}$, $\beta = \sqrt{2}\, e^{i5\pi/4}$

$\therefore \alpha^{15} + \beta^{15} = \left(\sqrt{2}\, e^{i3\pi/4}\right)^{15} + \left(\sqrt{2}\, e^{i5\pi/4}\right)^{15}$

$= (\sqrt{2})^{15}\left[\cos\frac{45\pi}{4} + i\sin\frac{45\pi}{4} + \cos\frac{75\pi}{4} + i\sin\frac{75\pi}{4}\right]$

$= 2^{15/2}\left[\frac{-1}{\sqrt{2}} - \frac{i}{\sqrt{2}} - \frac{1}{\sqrt{2}} + \frac{i}{\sqrt{2}}\right]$

$= -2^8$

$= -256$


---

## Q8 · Sets · OK · PDF page 31

If the Boolean expression $(p \oplus q) \wedge (\sim p \odot q)$ is equivalent to $p \wedge q$, where $\oplus, \odot \in \{\wedge, \vee\}$, then the ordered pair $(\oplus, \odot)$ is

- **(A)** $(\vee, \vee)$
- **(B)** $(\wedge, \wedge)$
- **(C)** $(\wedge, \vee)$ ✅
- **(D)** $(\vee, \wedge)$

**Answer:** C

**Solution:**

$(p \oplus q) \wedge (\sim p \odot q) = p \wedge q$

$\oplus, \odot \in \{\wedge, \vee\}$

option (3) satisfy

$(p \wedge q) \wedge (\sim p \vee q)$

<img src="images/jeemain-2019-01-09-s1-mat-q8/1.png" alt="truth table with columns p, q, p and q, not p, (not p) or q, (p and q) and ((not p) or q), and p and q; the last two columns are identical on all four rows: T, F, F, F">

same


---

## Q9 · Vector Algebra · OK · PDF page 32

Let $\vec{a} = \hat{i} - \hat{j}$, $\vec{b} = \hat{i} + \hat{j} + \hat{k}$ and $\vec{c}$ be a vector such that $\vec{a} \times \vec{c} + \vec{b} = \vec{0}$ and $\vec{a} \cdot \vec{c} = 4$, then $|\vec{c}|^2$ is equal to :

- **(A)** $\frac{19}{2}$ ✅
- **(B)** $8$
- **(C)** $\frac{17}{2}$
- **(D)** $9$

**Answer:** A

**Solution:**

Given $\vec{a} = \hat{i} - \hat{j}$ $\ldots(1)$

$\vec{b} = \hat{i} + \hat{j} + \hat{k}$ $\ldots(2)$

$\vec{a} \cdot \vec{c} = 4$ $\ldots(3)$

$|\vec{a}||\vec{c}|\cos\theta = 4$

$\cos\theta = \frac{2\sqrt{2}}{|\vec{c}|}$

Also $\vec{a} \times \vec{c} + \vec{b} = 0$

$\vec{a} \times \vec{c} = -\vec{b}$

$|\vec{a} \times \vec{c}| = |\vec{b}|$

$|\vec{a}||\vec{c}|\sin\theta = |\vec{b}|$

$\sqrt{2} \times |\vec{c}|\sin\theta = \sqrt{3}$

$\sqrt{2}\,|\vec{c}|\sqrt{1 - \cos^2\theta} = \sqrt{3}$

Squaring

$2|\vec{c}|^2\left(1 - \frac{8}{|\vec{c}|^2}\right) = 3$

$2|\vec{c}|^2 - 16 = 3$

$|\vec{c}|^2 = \frac{19}{2}$


---

## Q10 · Statistics · OK · PDF page 32

5 students of a class have an average height 150 cm and variance 18 cm$^2$. A new student, whose height is 156 cm, joined them. The variance (in cm$^2$) of the height of these six students is :

- **(A)** $20$ ✅
- **(B)** $18$
- **(C)** $16$
- **(D)** $22$

**Answer:** A

**Solution:**

$\frac{x_1 + x_2 + x_3 + x_4 + x_5}{5} = 150$ cm

$\Rightarrow x_1 + x_2 + x_3 + x_4 + x_5 = 150 \times 5 = 750$

$\sigma = \frac{1}{5}\sum_{i=1}^{5} x_i^2 - (\bar{x})^2$ $\ldots(1)$

$\Rightarrow 18 = \frac{1}{5}\left(x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2\right) - (150)^2$

$\Rightarrow 18 + (150)^2 = \frac{1}{5}\left(\sum_{i=1}^{5} x_i^2\right)$

$\Rightarrow 112590 = \sum_{i=1}^{5} x_i^2$ from (1)

Now new student of height 156 cm

$\sigma = \frac{1}{6}\sum_{i=1}^{6} x_i^2 - (\bar{x})^2$

$= \frac{1}{6}\left[x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 + x_6^2\right] - \left(\frac{x_1 + x_2 + x_3 + x_4 + x_5 + x_6}{6}\right)^2$

$= \frac{1}{6}\left[x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 + x_6^2\right] - \left(\frac{750 + 156}{6}\right)^2$ $\ldots(2)$

Now (2) $\frac{1}{6}\left[112590 + (156)^2\right] - \left(\frac{750 + 156}{6}\right)^2$

$= 22821 - (151)^2$

$= 22821 - 22801$

$= 20$


---

## Q11 · Relations and Functions · OK · PDF page 33

For $x \in R - \{0, 1\}$, let $f_1(x) = \frac{1}{x}$, $f_2(x) = 1 - x$ and $f_3(x) = \frac{1}{1 - x}$ be three given functions. If a function, $J(x)$ satisfies $(f_2 \circ J \circ f_1)(x) = f_3(x)$ then $J(x)$ is equal to :

- **(A)** $\frac{1}{x}f_3(x)$
- **(B)** $f_2(x)$
- **(C)** $f_3(x)$ ✅
- **(D)** $f_1(x)$

**Answer:** C

**Solution:**

Given $f_1(x) = \frac{1}{x}$, $f_2(x) = 1 - x$, $f_3(x) = \frac{1}{1 - x}$

$f_2(J(f_1(x))) = f_3(x)$

$f_2\left(J\left(\frac{1}{x}\right)\right) = \frac{1}{1 - x}$

$1 - J\left(\frac{1}{x}\right) = \frac{1}{1 - x}$

$J\left(\frac{1}{x}\right) = 1 - \frac{1}{1 - x}$

$J\left(\frac{1}{x}\right) = \frac{-x}{1 - x}$

$J\left(\frac{1}{x}\right) = \frac{x}{x - 1}$

Let $t = \frac{1}{x}$

$J(t) = \frac{1/t}{1/t - 1}$

$J(t) = \frac{1}{1 - t}$

$\therefore J(x) = \frac{1}{1 - x} = f_3(x)$


---

## Q12 · Complex Numbers and Quadratic Equations · OK · PDF page 34

Let $A = \left\{\theta \in \left(-\frac{\pi}{2}, \pi\right) : \frac{3 + 2i\sin\theta}{1 - 2i\sin\theta} \text{ is purely imaginary}\right\}$. Then the sum of the elements in A is :

- **(A)** $\frac{5\pi}{6}$
- **(B)** $\frac{3\pi}{4}$
- **(C)** $\frac{2\pi}{3}$ ✅
- **(D)** $\pi$

**Answer:** C

**Solution:**

Given $\theta \in \left(-\frac{\pi}{2}, \pi\right)$

Let $f(\theta) = \frac{3 + 2i\sin\theta}{1 - 2i\sin\theta}$

$= \frac{(3 + 2i\sin\theta)(1 + 2i\sin\theta)}{(1 - 2i\sin\theta)(1 + 2i\sin\theta)}$

$f(\theta) = \frac{3 + 6i\sin\theta + 2i\sin\theta - 4\sin^2\theta}{1 + 4\sin^2\theta}$

$= \frac{(3 - 4\sin^2\theta) + 8i\sin\theta}{1 + 4\sin^2\theta}$

$\therefore f(\theta)$ is purely imaginary

$\therefore 3 - 4\sin^2\theta = 0$

$\sin^2\theta = \frac{3}{4}$

$\sin\theta = \pm\frac{\sqrt{3}}{2}$

$\therefore \theta = \frac{-\pi}{3}, \frac{\pi}{3}, \frac{2\pi}{3}$


---

## Q13 · Permutations and Combinations · OK · PDF page 34

Consider a class of 5 girls and 7 boys. The number of different teams consisting of 2 girls and 3 boys that can be formed from this class, if there are two specific boys A and B, who refuse to be the members of the same team, is :

- **(A)** $300$ ✅
- **(B)** $500$
- **(C)** $200$
- **(D)** $350$

**Answer:** A

**Solution:**

2 girls 3 boys

Boys A (included), B (excluded): $^5C_2 \times {}^5C_2 = 10 \times 10$

Boys A (excluded), B (included): $^5C_2 \times {}^5C_2 = 10 \times 10$

Boys A (excluded), B (excluded): $^5C_3 \times {}^5C_2 = 10 \times 10$

Total $= 300$


---

## Q14 · Trigonometric Functions · OK · PDF page 35

For any $\theta \in \left(\frac{\pi}{4}, \frac{\pi}{2}\right)$, the expression $3(\sin\theta - \cos\theta)^4 + 6(\sin\theta + \cos\theta)^2 + 4\sin^6\theta$ equals :

- **(A)** $13 - 4\cos^4\theta + 2\sin^2\theta\cos^2\theta$
- **(B)** $13 - 4\cos^2\theta + 6\sin^2\theta\cos^2\theta$
- **(C)** $13 - 4\cos^2\theta + 6\cos^4\theta$
- **(D)** $13 - 4\cos^6\theta$ ✅

**Answer:** D

**Solution:**

$3(\sin\theta - \cos\theta)^4 + 6(\sin\theta + \cos\theta)^2 + 4\sin^6\theta$

$3(1 - 2\sin\theta\cos\theta)^2 + 6(1 + 2\sin\theta\cos\theta) + 4(1 - \cos^2\theta)^3$

$= 3(1 + 4\sin^2\theta\cos^2\theta - 4\sin\theta\cos\theta) + 6 + 12\sin\theta\cos\theta + 4(1 - \cos^6\theta - 3\cos^2\theta + 3\cos^4\theta)$

$= 13 + 12\sin^2\theta\cos^2\theta - 4\cos^6\theta - 12\cos^2\theta + 12\cos^4\theta$

$= 13 + 12(1 - \cos^2\theta)\cos^2\theta - 4\cos^6\theta - 12\cos^2\theta + 12\cos^4\theta$

$= 13 - 4\cos^6\theta$


---

## Q15 · Conic Sections · OK · PDF page 35

Equation of a common tangent to the circle $x^2 + y^2 - 6x = 0$ and the parabola, $y^2 = 4x$, is :

- **(A)** $\sqrt{3}y = x + 3$ ✅
- **(B)** $\sqrt{3}y = 3x + 1$
- **(C)** $2\sqrt{3}y = -x - 12$
- **(D)** $2\sqrt{3}y = 12x + 1$

**Answer:** A

**Solution:**

$y^2 = 4x$

$y = mx + \frac{1}{m}$ is tangent to $x^2 + y^2 = 6x$

$x^2 + \left(mx + \frac{1}{m}\right)^2 = 6x$

$x^2 + m^2x^2 + \frac{1}{m^2} + 2mx \cdot \frac{1}{m} = 6x$

$x^2(1 + m^2) - 4x + \frac{1}{m^2} = 0$

$D = 0$

$16 = 4(1 + m^2) \cdot \frac{1}{m^2}$

$4m^2 = 1 + m^2$

$3m^2 = 1$

$m = \pm\frac{1}{\sqrt{3}}$

if $m = +\frac{1}{\sqrt{3}}$ then equation of tangent is

$y = \frac{1}{\sqrt{3}}x + \sqrt{3}$

$\sqrt{3}y = x + 3$


---

## Q16 · Sequences and Series · OK · PDF page 36

Let $a_1, a_2, \ldots, a_{30}$ be an A.P., $S = \sum_{i=1}^{30} a_i$ and $T = \sum_{i=1}^{15} a_{(2i-1)}$. If $a_5 = 27$ and $S - 2T = 75$, then $a_{10}$ is equal to :

- **(A)** $47$
- **(B)** $42$
- **(C)** $52$ ✅
- **(D)** $57$

**Answer:** C

**Solution:**

$S = a_1 + a_2 + \ldots + a_{30}$ $\Rightarrow$ $S = \frac{30}{2}(a_1 + a_{30})$

$T = a_1 + a_3 + a_5 + \ldots + a_{29}$ $\Rightarrow$ $T = \frac{15}{2}\left[a_1 + a_{29}\right]$

$\Rightarrow 2T = 15(a_1 + a_{29})$

$S - 2T = 75$

$15(a_1 + a_{30}) - 15(a_1 + a_{29}) = 75$

$a_{30} - a_{29} = 5$

$d = 5$

$a_5 = 27$

$a_1 + 4d = 27$

$a_1 + 20 = 27$

$a_1 = 7$

$a_{10} = a_1 + 9d = 7 + 9(5) = 7 + 45 = 52$


---

## Q17 · Integrals · OK · PDF page 36

For $x^2 \ne n\pi + 1$, $n \in N$ (the set of natural numbers), the integral $\displaystyle\int x\sqrt{\frac{2\sin(x^2 - 1) - \sin 2(x^2 - 1)}{2\sin(x^2 - 1) + \sin 2(x^2 - 1)}}\,dx$ is equal to :

(where c is a constant of integration)

- **(A)** $\log_e\left|\sec\left(\frac{x^2 - 1}{2}\right)\right| + c$ ✅
- **(B)** $\log_e\left|\frac{1}{2}\sec^2(x^2 - 1)\right| + c$
- **(C)** $\frac{1}{2}\log_e\left|\sec^2\left(\frac{x^2 - 1}{2}\right)\right| + c$
- **(D)** $\frac{1}{2}\log_e\left|\sec(x^2 - 1)\right| + c$

**Answer:** A

**Solution:**

$\displaystyle\int x\sqrt{\frac{2\sin(x^2 - 1) - \sin 2(x^2 - 1)}{2\sin(x^2 - 1) + \sin 2(x^2 - 1)}}\,dx$

$= \displaystyle\int x\sqrt{\frac{2\sin(x^2 - 1) - 2\sin(x^2 - 1)\cos(x^2 - 1)}{2\sin(x^2 - 1) + 2\sin(x^2 - 1)\cos(x^2 - 1)}}\,dx$

$= \displaystyle\int x\sqrt{\frac{1 - \cos(x^2 - 1)}{1 + \cos(x^2 - 1)}}\,dx$

$= \displaystyle\int x\sqrt{\frac{2\sin^2\left(\frac{x^2 - 1}{2}\right)}{2\cos^2\left(\frac{x^2 - 1}{2}\right)}}\,dx$

$= \displaystyle\int x\tan\left(\frac{x^2 - 1}{2}\right)dx$

put $\frac{x^2 - 1}{2} = t$

$\Rightarrow x^2 - 1 = 2t$

$\Rightarrow 2x\,dx = 2\,dt$

$\therefore \displaystyle\int \tan(t)\,dt = \ln|\sec t| + c$

$= \ln\left|\sec\left(\frac{x^2 - 1}{2}\right)\right| + c$


---

## Q18 · Conic Sections · OK · PDF page 37

Three circles of radii a, b, c ($a \lt b \lt c$) touch each other externally. If they have x-axis as a common tangent, then :

- **(A)** $\frac{1}{\sqrt{b}} = \frac{1}{\sqrt{a}} + \frac{1}{\sqrt{c}}$
- **(B)** a, b, c are in A.P.
- **(C)** $\sqrt{a}$, $\sqrt{b}$, $\sqrt{c}$ are in A.P.
- **(D)** $\frac{1}{\sqrt{a}} = \frac{1}{\sqrt{b}} + \frac{1}{\sqrt{c}}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2019-01-09-s1-mat-q18/1.png" alt="three circles touching one another externally and resting on the x-axis: a large circle with centre A, a small circle with centre C between them, and another large circle with centre B; the radii from A and B to the x-axis are drawn and the x-axis is labelled">

$AB = AC + CB$

$\sqrt{(b + c)^2 - (b - c)^2} = \sqrt{(b + a)^2 - (b - a)^2} + \sqrt{(a + c)^2 - (a - c)^2}$

Solve $\frac{1}{\sqrt{a}} = \frac{1}{\sqrt{b}} + \frac{1}{\sqrt{c}}$


---

## Q19 · Matrices · OK · PDF page 37

If $A = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$, then the matrix $A^{-50}$ when $\theta = \frac{\pi}{12}$, is equal to :

- **(A)** $\begin{bmatrix} \frac{1}{2} & \frac{\sqrt{3}}{2} \\ -\frac{\sqrt{3}}{2} & \frac{1}{2} \end{bmatrix}$
- **(B)** $\begin{bmatrix} \frac{1}{2} & -\frac{\sqrt{3}}{2} \\ \frac{\sqrt{3}}{2} & \frac{1}{2} \end{bmatrix}$
- **(C)** $\begin{bmatrix} \frac{\sqrt{3}}{2} & \frac{1}{2} \\ -\frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix}$ ✅
- **(D)** $\begin{bmatrix} \frac{\sqrt{3}}{2} & -\frac{1}{2} \\ \frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix}$

**Answer:** C

**Solution:**

$A = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$

$A^{50} = \begin{bmatrix} \cos 50\theta & -\sin 50\theta \\ \sin 50\theta & \cos 50\theta \end{bmatrix}$

$(A^{-1})^{50} = \begin{bmatrix} \cos 50\theta & \sin 50\theta \\ -\sin 50\theta & \cos 50\theta \end{bmatrix}$

At $\theta = \frac{\pi}{12}$

$(A^{-1})^{50} = \begin{bmatrix} \cos\frac{50\pi}{12} & \sin\frac{50\pi}{12} \\ -\sin\frac{50\pi}{12} & \cos\frac{50\pi}{12} \end{bmatrix}$

$= \begin{bmatrix} \frac{\sqrt{3}}{2} & \frac{1}{2} \\ -\frac{1}{2} & \frac{\sqrt{3}}{2} \end{bmatrix}$


---

## Q20 · Inverse Trigonometric Functions · OK · PDF page 38

If $\cos^{-1}\left(\frac{2}{3x}\right) + \cos^{-1}\left(\frac{3}{4x}\right) = \frac{\pi}{2}$ $\left(x > \frac{3}{4}\right)$, then x is equal to

- **(A)** $\frac{\sqrt{145}}{10}$
- **(B)** $\frac{\sqrt{145}}{11}$
- **(C)** $\frac{\sqrt{145}}{12}$ ✅
- **(D)** $\frac{\sqrt{146}}{12}$

**Answer:** C

**Solution:**

$\cos^{-1}\left(\frac{2}{3x}\right) + \cos^{-1}\left(\frac{3}{4x}\right) = \frac{\pi}{2}$

$\Rightarrow \cos^{-1}\left(\frac{2}{3x} \cdot \frac{3}{4x} - \sqrt{1 - \frac{4}{9x^2}}\sqrt{1 - \frac{9}{16x^2}}\right) = \frac{\pi}{2}$

$\Rightarrow \frac{1}{2x^2} = \sqrt{1 - \frac{4}{9x^2}}\sqrt{1 - \frac{9}{16x^2}}$

Square

$\Rightarrow \frac{1}{4x^4} = \left(1 - \frac{4}{9x^2}\right)\left(1 - \frac{9}{16x^2}\right)$

$\Rightarrow \frac{1}{4x^4} = 1 - \frac{9}{16x^2} - \frac{4}{9x^2} + \frac{1}{4x^4}$

$\Rightarrow \frac{9}{16x^2} + \frac{4}{9x^2} = 1$

$\Rightarrow \frac{1}{x^2}\left(\frac{9}{16} + \frac{4}{9}\right) = 1$

$\Rightarrow \frac{81 + 64}{16 \times 9} = x^2$

$\Rightarrow \frac{145}{16 \times 9} = x^2$

$\Rightarrow x = \frac{\sqrt{145}}{12}$


---

## Q21 · Binomial Theorem · OK · PDF page 39

If the fractional part of the number $\frac{2^{403}}{15}$ is $\frac{k}{15}$, then k is equal to :

- **(A)** $8$ ✅
- **(B)** $14$
- **(C)** $6$
- **(D)** $4$

**Answer:** A

**Solution:**

$\frac{2^{403}}{15} = 2^3 \cdot \frac{2^{400}}{15} = \frac{2^3 \cdot (2^4)^{100}}{15}$

$= \frac{8\left[1 + 15\right]^{100}}{15}$

$= \frac{8\left[{}^{100}C_0(1) + \left({}^{100}C_1 \cdot 15 + 1 \ldots\ldots + {}^{100}C_{100}(15)^{100}\right)\right]}{15}$

The bracketed part ${}^{100}C_1 \cdot 15 + \ldots + {}^{100}C_{100}(15)^{100}$ is divisible by 15

$= \left\{\frac{8 \cdot 1}{15}\right\}$

$\therefore k = 8$


---

## Q22 · Straight Lines · OK · PDF page 39

Consider the set of all lines $px + qy + r = 0$ such that $3p + 2q + 4r = 0$. Which one of the following statements is true ?

- **(A)** The lines are not concurrent
- **(B)** The lines are concurrent at the point $\left(\frac{3}{4}, \frac{1}{2}\right)$ ✅
- **(C)** The lines are all parallel
- **(D)** Each line passes through the origin

**Answer:** B

**Solution:**

Given lines are $px + qy + r = 0$ $\ldots(1)$

& $3p + 2q + 4r = 0$ $\ldots(2)$

$\therefore$ (2) can be written as

$\frac{3}{4}p + \frac{q}{2} + r = 0$ $\ldots(3)$

from (1) & (3)

$x = \frac{3}{4},\ y = \frac{1}{2}$


---

## Q23 · Probability · OK · PDF page 39

Two cards are drawn successively with replacement from a well-shuffled deck of 52 cards. Let X denote the random variable of number of aces obtained in the two drawn cards. Then $P(X = 1) + P(X = 2)$ equals :

- **(A)** $25/169$ ✅
- **(B)** $24/169$
- **(C)** $49/169$
- **(D)** $52/169$

**Answer:** A

**Solution:**

$P(X = 1) + P(X = 2)$

$= \frac{4}{52} \times \frac{48}{52} \times 2 + \frac{4}{52} \times \frac{4}{52}$

$= 2 \times \frac{12}{(13)^2} + \left(\frac{1}{13}\right)^2$

$= \frac{25}{169}$


---

## Q24 · Three Dimensional Geometry · OK · PDF page 40

The equation of the line passing through $(-4, 3, 1)$, parallel to the plane $x + 2y - z - 5 = 0$ and intersecting the line $\frac{x + 1}{-3} = \frac{y - 3}{2} = \frac{z - 2}{-1}$ is :

- **(A)** $\frac{x + 4}{3} = \frac{y - 3}{-1} = \frac{z - 1}{1}$ ✅
- **(B)** $\frac{x + 4}{1} = \frac{y - 3}{1} = \frac{z - 1}{3}$
- **(C)** $\frac{x + 4}{-1} = \frac{y - 3}{1} = \frac{z - 1}{1}$
- **(D)** $\frac{x - 4}{2} = \frac{y + 3}{1} = \frac{z + 1}{4}$

**Answer:** A

**Solution:**

The equation of required line passing through $(-4, 3, 1)$ is

$\frac{x + 4}{a} = \frac{y - 3}{b} = \frac{z - 1}{c}$

given line is $\frac{x + 1}{-3} = \frac{y - 3}{2} = \frac{z - 2}{-1}$

Now the required line is parallel to plane $x + 2y - z - 5 = 0$

$\therefore$ given lines are coplanar

$\because \begin{vmatrix} -3 & 0 & 1 \\ a & b & c \\ -3 & 2 & -1 \end{vmatrix} = 0$

$3(-b + 2c) + 0 + 2a + 3b = 0$

$-2a + 6c = 0$

$a = 3c$ $\ldots(1)$

Also $a + 2b - c = 0$

$3c + 2b - c = 0$ [use (1)]

$2c + 2b = 0$

$b = -c$

$\therefore$ Required line is

$\frac{x + 4}{3c} = \frac{y - 3}{-c} = \frac{z - 1}{c}$

$\frac{x + 4}{3} = \frac{y - 3}{-1} = \frac{z - 1}{1}$


---

## Q25 · Three Dimensional Geometry · OK · PDF page 41

The plane through the intersection of the planes $x + y + z = 1$ and $2x + 3y - z + 4 = 0$ and parallel to y-axis also passes through the point :

- **(A)** $(-3, 1, 1)$
- **(B)** $(-3, 0, -1)$
- **(C)** $(3, 3, -1)$
- **(D)** $(3, 2, 1)$ ✅

**Answer:** D

**Solution:**

Plane passes through

$(x + y + z - 1) + \lambda(2x + 3y - z + 4) = 0$ & parallel to y-axis is

$x(1 + 2\lambda) + y(1 + 3\lambda) + z(1 - \lambda) + (4\lambda - 1) = 0$

parallel to y axis $3\lambda = -1$

$\lambda = \frac{-1}{3}$

$x\left(1 - \frac{2}{3}\right) + z\left(1 + \frac{1}{3}\right) + \left(-\frac{4}{3} - 1\right) = 0$

$x\left(\frac{1}{3}\right) + z\left(\frac{4}{3}\right) - \frac{7}{3} = 0$

$x + 4z - 7 = 0$

option check

$(-3, 1, 1)$: $-3 + 4 - 7 \ne 0$

$(-3, 0, -1)$: $-3 - 4 - 7 \ne 0$

$(3, 3, -1)$: $3 - 4 - 7 \ne 0$

$(3, 2, 1)$: $3 + 4 - 7 = 0$


---

## Q26 · Application of Derivatives · OK · PDF page 41

If $\theta$ denotes the acute angle between the curves, $y = 10 - x^2$ and $y = 2 + x^2$ at a point of their intersection, then $|\tan\theta|$ is equal to :

- **(A)** $\frac{4}{9}$
- **(B)** $\frac{7}{17}$
- **(C)** $\frac{8}{17}$
- **(D)** $\frac{8}{15}$ ✅

**Answer:** D

**Solution:**

$y = 10 - x^2$, $y = 2 + x^2$

$10 - x^2 = 2 + x^2$

$8 = 2x^2$

$x^2 = 4$

$x = 2, -2$

points are $(2, 6), (-2, 6)$

$\left(\frac{dy}{dx}\right)_{(2,6)} = 2x = 4$

$\left(\frac{dy}{dx}\right)_{(-2,6)} = -2x = -4$

$\tan\theta = \left|\frac{4 - (-4)}{1 + 4(-4)}\right| = \left|\frac{8}{1 - 16}\right| = \frac{8}{15}$


---

## Q27 · Integrals · OK · PDF page 42

The value of $\displaystyle\int_0^{\pi} |\cos x|^3\,dx$ is :

- **(A)** $-\frac{4}{3}$
- **(B)** $0$
- **(C)** $\frac{4}{3}$ ✅
- **(D)** $\frac{2}{3}$

**Answer:** C

**Solution:**

$I = \displaystyle\int_0^{\pi} |\cos x|^3\,dx$

$I = 2\displaystyle\int_0^{\pi/2} |\cos x|^3\,dx$

$I = 2\displaystyle\int_0^{\pi/2} \cos^3 x\,dx$

$I = 2\displaystyle\int_0^{\pi/2} \left(\frac{\cos 3x + 3\cos x}{4}\right)dx$

$I = \frac{1}{2}\left[\frac{\sin 3x}{3} + 3\sin x\right]_0^{\pi/2}$

$I = \frac{1}{2}\left[\frac{1}{3}\sin 3\cdot\frac{\pi}{2} + 3\cdot 1\right]$

$I = \frac{1}{2}\left[\frac{-1}{3} + 3\right]$

$= \frac{1}{2}\left(\frac{8}{3}\right) = \frac{4}{3}$


---

## Q28 · Application of Integrals · OK · PDF page 42

The area (in sq. units) bounded by the parabola $y = x^2 - 1$, the tangent at the point $(2, 3)$ to it and the y-axis is :

- **(A)** $\frac{56}{3}$
- **(B)** $\frac{32}{3}$
- **(C)** $\frac{8}{3}$ ✅
- **(D)** $\frac{14}{3}$

**Answer:** C

**Solution:**

$y = x^2 - 1$

$(y + 1) = x^2$ $\frac{dy}{dx} = 2x$

$\left(\frac{dy}{dx}\right)_{(2,3)} = 4$

$(y - 3) = 4(x - 2)$

$y - 3 = 4x - 8$

$y = 4x - 5$

<img src="images/jeemain-2019-01-09-s1-mat-q28/1.png" alt="the parabola y = x squared minus 1 with vertex (0, -1), the point (2, 3) on it with dashed line to (0, 3) on the y-axis and a vertical line down to (2, 0) on the x-axis, and the tangent at (2, 3) cutting the y-axis at (0, -5); the region between the parabola, the tangent and the y-axis, from (0, -5) up to (2, 3), is shaded">

$\displaystyle\int_{-5}^{3}\left(\frac{y + 5}{4}\right)dy - \int_{-1}^{3}\sqrt{y + 1}\,dy$

$= \frac{1}{4}\left[\frac{y^2}{2} + 5y\right]_{-5}^{3} - \left[2\frac{(y + 1)^{3/2}}{3}\right]_{-1}^{3}$

$= \frac{1}{4}\left[\left(\frac{9}{2} + 15\right) - \left(\frac{25}{2} - 25\right)\right] - \frac{2}{3}\left[(4)^{3/2}\right]$

$= \frac{1}{4}\left[\frac{39}{2} + \frac{25}{2}\right] - \frac{2}{3}[8]$

$= \frac{1}{4} \times \frac{64}{2} - \frac{16}{3}$

$= 8 - \frac{16}{3} = \frac{8}{3}$


---

## Q29 · Differential Equations · OK · PDF page 43

If $y = y(x)$ is the solution of the differential equation, $x\dfrac{dy}{dx} + 2y = x^2$ satisfying $y(1) = 1$, then $y\left(\frac{1}{2}\right)$ is equal to :

- **(A)** $\frac{7}{64}$
- **(B)** $\frac{49}{16}$ ✅
- **(C)** $\frac{1}{4}$
- **(D)** $\frac{13}{16}$

**Answer:** B

**Solution:**

$x\dfrac{dy}{dx} + 2y = x^2$

$\dfrac{dy}{dx} + \dfrac{2y}{x} = x$

I.F. $= e^{\int \frac{2}{x}dx} = e^{2\ln x} = x^2$

$y \cdot x^2 = \displaystyle\int x \cdot x^2\,dx + c$

$yx^2 = \frac{x^4}{4} + c$

$y(1) = 1$

$1 \cdot 1 = \frac{1}{4} + c \Rightarrow c = 1 - \frac{1}{4} \Rightarrow c = \frac{3}{4}$

$yx^2 = \frac{x^4}{4} + \frac{3}{4}$

$y \cdot \frac{1}{4} = \frac{1}{4} \cdot \frac{1}{16} + \frac{3}{4}$

$y = \frac{1}{16} + 3$

$y = \frac{49}{16}$


---

## Q30 · Conic Sections · OK · PDF page 44

Let $0 \lt \theta \lt \frac{\pi}{2}$. If the eccentricity of the hyperbola $\frac{x^2}{\cos^2\theta} - \frac{y^2}{\sin^2\theta} = 1$ is greater than 2, then the length of its latus rectum lies in the interval :

- **(A)** $(3, \infty)$ ✅
- **(B)** $(1, 3/2]$
- **(C)** $(3/2, 2]$
- **(D)** $(2, 3]$

**Answer:** A

**Solution:**

$\sin^2\theta = \cos^2\theta\,(e^2 - 1)$

$\tan^2\theta = e^2 - 1$

$1 + \tan^2\theta = e^2$

$\sec^2\theta = e^2$

$\theta \in \left(0, \frac{\pi}{2}\right) \Rightarrow$

<img src="images/jeemain-2019-01-09-s1-mat-q30/1.png" alt="graph of e equals secant theta for theta from 0 to pi over 2: the curve starts at 1 on the vertical axis and rises steeply towards the vertical line at pi over 2, passing the level 2 at theta equal to pi over 3">

$e = \sqrt{\sec^2\theta}$

$e = \sec\theta$

$\sec\theta > 2 \Rightarrow \frac{1}{\cos\theta} > 2$

$\theta \in \left(\frac{\pi}{3}, \frac{\pi}{2}\right)$ $0 \lt \cos\theta \lt \frac{1}{2}$

length of LR $= \frac{2b^2}{a} = \frac{2 \cdot \sin^2\theta}{\cos\theta}$

$= \frac{2(1 - \cos^2\theta)}{\cos\theta}$

$\left(\frac{\pi}{3}, \frac{\pi}{2}\right)$ $\uparrow$ function

min exist at $\theta = \frac{\pi}{3}$

max exist at $\theta = \frac{\pi}{2}$ $\Rightarrow (3, \infty)$
