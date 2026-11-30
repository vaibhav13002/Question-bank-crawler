# 6 Sep 2020 Shift 1 · Maths

25 questions, 4 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-06-s1/resonance_Mathematics.pdf`


---

## Q1 · Conic Sections · OK · PDF page 3

Let $L_1$ be a tangent to the parabola $y^2 = 4(x + 1)$ and $L_2$ be a tangent to the parabola $y^2 = 8(x + 2)$ such that $L_1$ and $L_2$ intersect at right angles. Then $L_1$ and $L_2$ meet on the straight line :

- **(A)** $x + 3 = 0$ ✅
- **(B)** $2x + 1 = 0$
- **(C)** $x + 2y = 0$
- **(D)** $x + 2 = 0$

**Answer:** A

**Solution:**

Let tangent of $y^2 = 4(x + 1)$ be

$L_1 : t_1y = (x + 1) + t_1^2$ ...........(i)

and tangent of $y^2 = 8(x + 2)$ be

$L_2 : t_2y = (x + 2) + 2t_2^2$ ...........(ii)

$L_1 \perp L_2$

$\frac{1}{t_1} \cdot \frac{1}{t_2} = -1$

$t_1 t_2 = -1$

$t_2 \times \text{(i)} - t_1 \times \text{(ii)} \Rightarrow x + 3 = 0$.


---

## Q2 · Sequences and Series · OK · PDF page 3

If $f(x + y) = f(x)\,f(y)$ and $\displaystyle\sum_{x=1}^{\infty} f(x) = 2$, $x, y \in N$, where N is the set of all natural numbers, then the value of $\frac{f(4)}{f(2)}$ is :

- **(A)** $\frac{2}{3}$
- **(B)** $\frac{1}{3}$
- **(C)** $\frac{1}{9}$
- **(D)** $\frac{4}{9}$ ✅

**Answer:** D

**Solution:**

Let $f(x) = a^x$

$\displaystyle\sum_{x=1}^{\infty} f(x) = 2$

$\Rightarrow a + a^2 + a^3 + \cdots \infty \text{ terms} = 2$

$\Rightarrow \frac{a}{1 - a} = 2 \Rightarrow a = \frac{2}{3}$

$\Rightarrow f(x) = \left(\frac{2}{3}\right)^x$

Now, $\frac{f(4)}{f(2)} = \frac{\left(\frac{2}{3}\right)^4}{\left(\frac{2}{3}\right)^2} = \frac{4}{9}$.


---

## Q3 · Statistics · OK · PDF page 4

If $\displaystyle\sum_{i=1}^{n}(x_i - a) = n$ and $\displaystyle\sum_{i=1}^{n}(x_i - a)^2 = na$, $(n, a > 1)$ then the standard deviation of n observations $x_1, x_2, \ldots x_n$ is :

- **(A)** $a - 1$
- **(B)** $\sqrt{n(a - 1)}$
- **(C)** $n\sqrt{a - 1}$
- **(D)** $\sqrt{a - 1}$ ✅

**Answer:** D

**Solution:**

S.D. $= \sqrt{\frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2}$

$= \sqrt{\frac{\sum(x_i - a)^2}{n} - \left(\frac{\sum(x_i - a)}{n}\right)^2}$

$= \sqrt{\frac{n \cdot a}{n} - \left(\frac{n}{n}\right)^2} = \sqrt{a - 1}$


---

## Q4 · Limits and Derivatives · BONUS · PDF page 4

$\displaystyle\lim_{x \to 1}\left(\frac{\displaystyle\int_0^{(x-1)^2} t\cos(t^2)\,dt}{(x - 1)\sin(x - 1)}\right)$

- **(A)** is equal to 1 ✅
- **(B)** does not exist ✅
- **(C)** is equal to $\frac{1}{2}$ ✅
- **(D)** is equal to $-\frac{1}{2}$ ✅

**Answer:** A, B, C, D

> ⚠️ The source marks the answer as Bonus; its own working gives a limit of 0, which matches none of the options. Recorded as BONUS with all four options accepted.

**Solution:**

$\displaystyle\lim_{x \to 1} \frac{2(x - 1) \cdot (x - 1)^2 \cos(x - 1)^4}{(x - 1)\cos(x - 1) + \sin(x - 1)}$

$\displaystyle\lim_{x \to 1} \frac{2(x - 1)^2 \cos(x - 1)^4}{\frac{\sin(x - 1)}{(x - 1)} + \cos(x - 1)} = \frac{0}{1 + 1} = 0$.


---

## Q5 · Conic Sections · OK · PDF page 4

Which of the following points lies on the locus of the foot of perpendicular drawn upon any tangent to the ellipse, $\frac{x^2}{4} + \frac{y^2}{2} = 1$ from any of its foci?

- **(A)** $(-2, \sqrt{3})$
- **(B)** $(-1, \sqrt{2})$
- **(C)** $(1, 2)$
- **(D)** $(-1, \sqrt{3})$ ✅

**Answer:** D

**Solution:**

Foot of perpendicular from focus upon any tangent lies on auxiliary circle $x^2 + y^2 = 4$.


---

## Q6 · Probability · OK · PDF page 4

Out of 11 consecutive natural number if three numbers are selected at random (without repetition), then the probability that they are in A.P. with positive common difference is :

- **(A)** $\frac{10}{99}$
- **(B)** $\frac{15}{101}$
- **(C)** $\frac{5}{33}$ ✅
- **(D)** $\frac{5}{101}$

**Answer:** C

**Solution:**

Case-1 : E,O, E,O, E,O, E,O, E,O, E

$2b = a + c \to$ even $\Rightarrow$ Both a and c should be either even or odd.

$P = \frac{{}^6C_2 + {}^5C_2}{{}^{11}C_3} = \frac{5}{33}$

Case-2 : O, E,O, E,O, E,O, E,O, E,O

$P = \frac{{}^5C_2 + {}^6C_2}{{}^{11}C_3} = \frac{5}{33}$

Total probability $= \frac{1}{2} \cdot \frac{5}{33} + \frac{1}{2} \cdot \frac{5}{33} = \frac{5}{33}$.


---

## Q7 · Application of Integrals · OK · PDF page 5

The area (in sq. units) of the region $A = \{(x, y) : |x| + |y| \le 1,\ 2y^2 \ge |x|\}$ :

- **(A)** $\frac{5}{6}$ ✅
- **(B)** $\frac{7}{6}$
- **(C)** $\frac{1}{3}$
- **(D)** $\frac{1}{6}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-09-06-s1-mat-q7/1.png" alt="The square |x| + |y| = 1 with vertices (1, 0), (0, 1), (-1, 0) and (0, -1), crossed by the two branches of the parabola 2y^2 = |x| that open upward and downward from the origin; the region inside the square and outside the parabola branches is shaded in the upper and lower parts; A is the point where the dashed line from C(1/2, 1/2) meets the y-axis, B the top vertex (0, 1), O the origin">

$A = \text{ar}(OAC) + \Delta ABC$

$A = 4\left[\displaystyle\int_0^{1/2} 2y^2\,dy + \frac{1}{2} \cdot \frac{1}{2} \cdot \frac{1}{2}\right] = 4\left[\left(\frac{2}{3}y^3\right)_0^{1/2} + \frac{1}{8}\right]$

$= \frac{5}{6}$.


---

## Q8 · Determinants · OK · PDF page 5

Let m and M be respectively the minimum and maximum values of

$\begin{vmatrix} \cos^2 x & 1 + \sin^2 x & \sin 2x \\ 1 + \cos^2 x & \sin^2 x & \sin 2x \\ \cos^2 x & \sin^2 x & 1 + \sin 2x \end{vmatrix}$

Then the ordered pair (m, M) is equal to :

- **(A)** $(-3, 3)$
- **(B)** $(1, 3)$
- **(C)** $(-3, -1)$ ✅
- **(D)** $(-4, -1)$

**Answer:** C

**Solution:**

$C_1 \to C_1 + C_2$

$D = \begin{vmatrix} 2 & - & - \\ 2 & - & - \\ 1 & - & - \end{vmatrix}$

$R_1 \to R_1 - 2R_3$ and $R_2 \to R_2 - 2R_3$

$D = \begin{vmatrix} 0 & \cos^2 x & -(2 + \sin 2x) \\ 0 & -\sin^2 x & -(2 + \sin 2x) \\ 1 & \sin^2 x & 1 + \sin 2x \end{vmatrix} = -2 - \sin 2x$

$m = -3,\ M = -1$.


---

## Q9 · Sequences and Series · OK · PDF page 6

Let a, b, c, d and p be any non zero distinct real numbers such that $(a^2 + b^2 + c^2)p^2 - 2(ab + bc + cd)p + (b^2 + c^2 + d^2) = 0$. Then :

- **(A)** a, b, c, d are in A.P.
- **(B)** a, c, p are in G.P.
- **(C)** a, b, c, d are in G.P. ✅
- **(D)** a, c, p, are in A.P.

**Answer:** C

**Solution:**

$(ap - b)^2 + (bp - c)^2 + (cp - d)^2 = 0$

$\Rightarrow ap - b = 0,\ bp - c = 0,\ cp - d = 0$

$\Rightarrow p = \frac{b}{a} = \frac{c}{b} = \frac{d}{c}$.


---

## Q10 · Binomial Theorem · OK · PDF page 6

If $\{p\}$ denotes the fractional part of the number p, then $\left\{\frac{3^{200}}{8}\right\}$, is equal to :

- **(A)** $\frac{1}{8}$ ✅
- **(B)** $\frac{3}{8}$
- **(C)** $\frac{7}{8}$
- **(D)** $\frac{5}{8}$

**Answer:** A

**Solution:**

$3^{200} = 9^{100} = (8 + 1)^{100}$

$= {}^{100}C_0 \cdot 8^{100} + {}^{100}C_1 \cdot 8^{99} + \cdots + {}^{100}C_{99} \cdot 8 + {}^{100}C_{100}$

$\Rightarrow 3^{200} = 8\lambda + 1$

$\Rightarrow \frac{3^{200}}{8} = \lambda + \frac{1}{8}$

$\Rightarrow \left\{\frac{3^{200}}{8}\right\} = \frac{1}{8}$.


---

## Q11 · Determinants · OK · PDF page 6

The values of $\lambda$ and $\mu$ for which the system of linear equations

$x + y + z = 2$

$x + 2y + 3z = 5$

$x + 3y + \lambda z = \mu$

has infinitely many solutions are respectively :

- **(A)** 5 and 8 ✅
- **(B)** 4 and 9
- **(C)** 6 and 8
- **(D)** 5 and 7

**Answer:** A

**Solution:**

$D = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & \lambda \end{vmatrix} = 0 \Rightarrow \lambda = 5$

$\Rightarrow D_1 = \begin{vmatrix} 1 & 1 & 2 \\ 1 & 2 & 5 \\ 1 & 3 & \mu \end{vmatrix} = 0 \Rightarrow \mu = 8$.


---

## Q12 · Complex Numbers and Quadratic Equations · NEEDS_REVIEW · PDF page 7

The region represented by $\{z = x + iy \in C : |z| - \text{Re}(z) \le 1\}$ is also given by the inequality

- **(A)** $y^2 \ge 2(x + 1)$
- **(B)** $y^2 \le x + \frac{1}{2}$
- **(C)** $y^2 \le \left(x + \frac{1}{2}\right)$ ✅
- **(D)** $y^2 \ge x + 1$

**Answer:** C

> ⚠️ Options (2) and (3) are printed with the same right-hand side, $x + \frac{1}{2}$, although the printed solution gives $y^2 \le 2x + 1 = 2\left(x + \frac{1}{2}\right)$ and marks (3). A factor 2 appears to be missing from option (3) in the source. Kept as printed.

**Solution:**

$\sqrt{x^2 + y^2} - x \le 1$

$\Rightarrow \sqrt{x^2 + y^2} \le x + 1$

$\Rightarrow x^2 + y^2 \le x^2 + 2x + 1$

$\Rightarrow y^2 \le 2x + 1$.


---

## Q13 · Differential Equations · NEEDS_REVIEW · PDF page 7

The general solution of the differential equation $\sqrt{1 + x^2 + y^2 + x^2y^2} + xy\frac{dy}{dx} = 0$ (where C is a constant of integration)

- **(A)** $\sqrt{1 + y^2} + \sqrt{1 + x^2} = \frac{1}{2}\log_e\left(\frac{\sqrt{1 + x^2} - 1}{\sqrt{1 + x^2} + 1}\right) + C$
- **(B)** $\sqrt{1 + y^2} + \sqrt{1 + x^2} = \frac{1}{2}\log_e\left(\frac{\sqrt{1 + x^2} + 1}{\sqrt{1 + x^2} + 1}\right) + C$ ✅
- **(C)** $\sqrt{1 + y^2} - \sqrt{1 + x^2} = \frac{1}{2}\log_e\left(\frac{\sqrt{1 + x^2} - 1}{\sqrt{1 + x^2} + 1}\right) + C$
- **(D)** $\sqrt{1 + y^2} - \sqrt{1 + x^2} = \frac{1}{2}\log_e\left(\frac{\sqrt{1 + x^2} + 1}{\sqrt{1 + x^2} - 1}\right) + C$

**Answer:** B

> ⚠️ The printed answer is option (2), but option (2) is printed with $\sqrt{1 + x^2} + 1$ in both the numerator and the denominator of the logarithm, whereas the printed solution ends with $\frac{\sqrt{1 + x^2} + 1}{\sqrt{1 + x^2} - 1}$. The options as printed contain a source error; kept as printed.

**Solution:**

$\displaystyle\int \frac{y}{\sqrt{1 + y^2}}dy = \int -\frac{\sqrt{1 + x^2}}{x}dx$

$\displaystyle\int \frac{2y}{2\sqrt{1 + y^2}}dy = -\int \frac{1 + x^2}{x\sqrt{1 + x^2}}dx$

$\Rightarrow \sqrt{1 + y^2} = -\displaystyle\int \frac{x}{\sqrt{1 + x^2}}dx - \int \frac{x}{x^2\sqrt{1 + x^2}}dx$

$\Rightarrow \sqrt{1 + y^2} = -\sqrt{1 + x^2} - \displaystyle\int \frac{t}{(t^2 - 1)t}dt$

$\Rightarrow \sqrt{1 + y^2} + \sqrt{1 + x^2} = -\displaystyle\int \frac{1}{t^2 - 1}dt$

$= \frac{1}{2(1)}\ln\left(\frac{t + 1}{t - 1}\right) + C$

$\Rightarrow \sqrt{1 + y^2} + \sqrt{1 + x^2} = \frac{1}{2}\ln\left[\frac{\sqrt{1 + x^2} + 1}{\sqrt{1 + x^2} - 1}\right] + C$.


---

## Q14 · Application of Derivatives · OK · PDF page 8

The position of moving car at time t is given by $f(t) = at^2 + bt + c$, $t > 0$, where a, b and c are real numbers greater than 1. Then the average speed of the car over the time interval $[t_1, t_2]$ is attained at the point :

- **(A)** $(t_1 + t_2)/2$ ✅
- **(B)** $(t_2 - t_1)/2$
- **(C)** $2a(t_1 + t_2) + b$
- **(D)** $a(t_2 - t_1) + b$

**Answer:** A

**Solution:**

$f'(t) = V_{avg} = \frac{f(t_2) - f(t_1)}{t_2 - t_1} = \frac{a(t_2^2 - t_1^2) + b(t_2 - t_1)}{t_2 - t_1}$

$\Rightarrow a(t_1 + t_2) + b = 2at + b$

$t = \frac{t_1 + t_2}{2}$.


---

## Q15 · Sets · OK · PDF page 8

The negation of the Boolean expression $p \vee (\sim p \wedge q)$ is equivalent to :

- **(A)** $p \wedge \sim q$
- **(B)** $\sim p \vee q$
- **(C)** $\sim p \wedge \sim q$ ✅
- **(D)** $\sim p \vee \sim q$

**Answer:** C

**Solution:**

Given statement is $p \vee (q \wedge \sim p)$

$\therefore$ Negation is $\sim(p \vee (q \wedge \sim p))$

$= (\sim p \wedge \sim q) \vee (\sim p \wedge p)$

$= (\sim p \wedge \sim q) \vee c$

$= \sim p \wedge \sim q$


---

## Q16 · Permutations and Combinations · OK · PDF page 8

Two families with three members each and one family with four members are to be seated in a row. In how many ways can they be seated so that the same family members are not separated ?

- **(A)** $2!\,3!\,4!$
- **(B)** $3!\,(4!)^3$
- **(C)** $(3!)^2 \cdot (4!)$
- **(D)** $(3!)^3 \cdot (4!)$ ✅

**Answer:** D

**Solution:**

$3! \times 3! \times 3! \times 4! = (3!)^3 \times 4!$.


---

## Q17 · Three Dimensional Geometry · OK · PDF page 8

The shortest distance between the lines $\frac{x - 1}{0} = \frac{y + 1}{-1} = \frac{z}{1}$ and $x + y + z + 1 = 0,\ 2x - y + z + 3 = 0$ is

- **(A)** $\frac{1}{2}$
- **(B)** 1
- **(C)** $\frac{1}{\sqrt{3}}$ ✅
- **(D)** $\frac{1}{\sqrt{2}}$

**Answer:** C

**Solution:**

Plane through line of intersection is $x + y + z + 1 + \lambda(2x - y + z + 3) = 0$

It should be parallel to given line

$\Rightarrow 0(1 + 2\lambda) - 1(1 - \lambda) + 1(1 + \lambda) = 0$

$\Rightarrow \lambda = 0$

Plane $\to x + y + z + 1 = 0$

S.D. = Perpendicular distance of $(1, -1, 0)$ from this plane

$= \frac{|1 - 1 + 0 + 1|}{\sqrt{1^2 + 1^2 + 1^2}} = \frac{1}{\sqrt{3}}$.


---

## Q18 · Straight Lines · OK · PDF page 8

A ray of light coming from the point $(2, 2\sqrt{3})$ is incident at an angle $30^\circ$ on the line $x = 1$ at the point A. The ray gets reflected on the line $x = 1$ and meets x-axis at the point B. Then, the line AB passes through the point :

- **(A)** $\left(4, -\frac{\sqrt{3}}{2}\right)$
- **(B)** $(3, -\sqrt{3})$ ✅
- **(C)** $(4, -\sqrt{3})$
- **(D)** $\left(3, -\frac{1}{\sqrt{3}}\right)$

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-09-06-s1-mat-q18/1.png" alt="The point P(2, 2 root 3) at the upper right and its mirror image P'(0, 2 root 3) on the y-axis at the upper left, joined by a dashed horizontal line; the vertical line x = 1 meets the incident ray PA at A with a 30 degree angle at A; the reflected ray from A goes down to the right and meets the x-axis at B, with angles of 60 degrees and 120 degrees marked at B; O is the origin">

Equation of $P'B \to y - 2\sqrt{3} = \tan 120^\circ \cdot (x - 0)$

$\Rightarrow \sqrt{3}x + y = 2\sqrt{3}$


---

## Q19 · Integrals · OK · PDF page 9

If $I_1 = \displaystyle\int_0^1 (1 - x^{50})^{100}dx$ and $I_2 = \displaystyle\int_0^1 (1 - x^{50})^{101}dx$, $I_2 = \alpha I_1$ then $\alpha$ equals to :

- **(A)** $\frac{5049}{5050}$
- **(B)** $\frac{5051}{5050}$
- **(C)** $\frac{5050}{5051}$ ✅
- **(D)** $\frac{5050}{5049}$

**Answer:** C

**Solution:**

$\alpha = \frac{\displaystyle\int_0^1 (1 - x^{50})^{100}dx}{\displaystyle\int_0^1 (1 - x^{50})^{101}dx} = \frac{I_2}{I_1}$

$I_2 = \displaystyle\int_0^1 (1 - x^{50})(1 - x^{50})^{100}dx$

$I_2 = I_1 - \displaystyle\int_0^1 x \cdot x^{49}(1 - x^{50})^{100}dx$

$I_2 = I_1 - \left[\frac{-x(1 - x^{50})^{101}}{5050}\right]_0^1 - \displaystyle\int_0^1 \frac{(1 - x^{50})^{101}}{5050}dx$

$I_2 = I_1 - \frac{I_2}{5050}$

$\Rightarrow \alpha = \frac{I_2}{I_1} = \frac{5050}{5051}$.


---

## Q20 · Complex Numbers and Quadratic Equations · OK · PDF page 10

If $\alpha$ and $\beta$ be two roots of the equation $x^2 - 64x + 256 = 0$. Then the value of $\left(\frac{\alpha^3}{\beta^5}\right)^{\frac{1}{8}} + \left(\frac{\beta^3}{\alpha^5}\right)^{\frac{1}{8}}$ is :

- **(A)** 2 ✅
- **(B)** 4
- **(C)** 3
- **(D)** 1

**Answer:** A

**Solution:**

$\alpha + \beta = 64,\ \alpha\beta = 256$

Now $= \left(\frac{\alpha^3}{\beta^5}\right)^{\frac{1}{8}} + \left(\frac{\beta^3}{\alpha^5}\right)^{\frac{1}{8}}$

$= \frac{\alpha^{\frac{3}{8} + \frac{5}{8}} + \beta^{\frac{3}{8} + \frac{5}{8}}}{(\alpha\beta)^{5/8}} = \frac{\alpha + \beta}{(\alpha\beta)^{5/8}}$

$= \frac{64}{(256)^{5/8}} = \frac{64}{32} = 2$


---

## Q21 · Vector Algebra · OK · PDF page 10

If $\vec{a}$ and $\vec{b}$ are unit vectors, then the greatest value of $\sqrt{3}\,|\vec{a} + \vec{b}| + |\vec{a} - \vec{b}|$ is


**Answer:** 4 (± 0)

**Solution:**

Let $\vec{a} \wedge \vec{b} = \alpha$

$\sqrt{3}\,|\vec{a} + \vec{b}| + |\vec{a} - \vec{b}| = \sqrt{3}\sqrt{2 + 2\cos\alpha} + \sqrt{2 - 2\cos\alpha}$

$= \sqrt{3}\sqrt{2 \times 2\cos^2\frac{\alpha}{2}} + \sqrt{2 \times 2\sin^2\frac{\alpha}{2}}$

$= 2\left(\sqrt{3}\cos\frac{\alpha}{2} + \sin\frac{\alpha}{2}\right)$

Maximum value $= 2(2) = 4$.


---

## Q22 · Application of Derivatives · OK · PDF page 11

Let AD and BC be two vertical poles at A and B respectively on a horizontal ground. If AD = 8 m, BC = 11 m and AB = 10 m; then the distance (in meters) of a point M on AB from the point A such that $MD^2 + MC^2$ is minimum is \_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

<img src="images/jeemain-2020-09-06-s1-mat-q22/1.png" alt="Two vertical poles AD of height 8 at the left and BC of height 11 at the right stand on the horizontal ground AB; M is a point on AB with AM = x and MB = 10 - x; segments MD and MC are drawn, and DC joins the tops of the poles">

$MD^2 + MC^2 = 64 + x^2 + 121 + (10 - x)^2$

$\Rightarrow D = 285 - 20x + 2x^2$

$\frac{dD}{dx} = 0 \Rightarrow x = 5$.


---

## Q23 · Trigonometric Functions · OK · PDF page 11

The angle of elevation of the top of a hill from a point on the horizontal plane passing through the foot of the hill is found to be 45°. After walking a distance of 80 meters towards the top, up a slope inclined at angle of 30° to the horizontal plane the angle of elevation of the top of the hill becomes 75°. Then the height of the hill (in meters) is \_\_\_\_.


**Answer:** 80 (± 0)

**Solution:**

<img src="images/jeemain-2020-09-06-s1-mat-q23/1.png" alt="Right triangle ACD with the hill DC vertical at the right and the ground AC horizontal; from A a slope AE of length 80 rises at 30 degrees to the ground and the line AD to the top D makes 45 degrees with the ground; B is the foot of the perpendicular from E to the ground with AB = x and BC = z; F is on DC level with E, so EF is horizontal, FC = y, DF = h - y, and the angle of elevation of D from E is 75 degrees">

$x = 80\cos 30^\circ = 40\sqrt{3}$

$y = 80\sin 30^\circ = 40$

$\tan 45^\circ = 1$

$\Rightarrow x + z = h$

$\Rightarrow 40\sqrt{3} + z = h$ ...........(i)

$\tan 75^\circ = \frac{h - y}{z}$

$\Rightarrow 2 + \sqrt{3} = \frac{h - 40}{z}$

$\Rightarrow z = \frac{h - 40}{2 + \sqrt{3}}$

$\Rightarrow h - 40\sqrt{3} = \frac{h - 40}{2 + \sqrt{3}}$

$(1 + \sqrt{3})h = 80(1 + \sqrt{3})$

$h = 80$.


---

## Q24 · Sets · NEEDS_REVIEW · PDF page 12

Set A has m elements and Set B has n elements. If the total number of subsets of A is 112 more than the total number of subsets of B, then the value of m-n is \_\_\_\_\_.


**Answer:** 28 (± 0)

> ⚠️ The printed answer is 28, but the printed solution gives m = 7 and n = 4, so m - n = 3 (28 is the value of mn). Answer kept as printed.

**Solution:**

$2^m = 2^n + 112$

$2^m - 2^n = 112$

$\Rightarrow 2^n \cdot (2^{m-n} - 1) = 2^4 \cdot (2^3 - 1)$

$\Rightarrow n = 4,\ m = 7$.


---

## Q25 · Continuity and Differentiability · OK · PDF page 12

Let $f : R \to R$ be defined as

$f(x) = \begin{cases} x^5\sin\left(\frac{1}{x}\right) + 5x^2, & x \lt 0 \\ 0, & x = 0 \\ x^5\cos\left(\frac{1}{x}\right) + \lambda x^2, & x \gt 0 \end{cases}$

The value of $\lambda$ for which $f''(0)$ exists, is \_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$f'(x) = \begin{cases} 5x^4\sin(1/x) - x^3\cos(1/x) + 10x, & x \lt 0 \\ 0, & x = 0 \\ 5x^4\cos(1/x) + x^3\sin(1/x) + 2\lambda x, & x \gt 0 \end{cases}$

$f''(x) = \begin{cases} 20x^3\sin(1/x) - 5x^2\cos(1/x) - 3x^2\cos(1/x) - x\sin(1/x) + 10, & x \lt 0 \\ 0, & x = 0 \\ 20x^3\cos(1/x) + 5x^2\sin(1/x) + 3x^2\sin(1/x) - x\cos(1/x) + 2\lambda, & x \gt 0 \end{cases}$

$f''(0^+) = f''(0^-)$

$\Rightarrow 2\lambda = 10 \Rightarrow \lambda = 5$.
