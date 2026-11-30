# 18 Mar 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-03-18-s1/resonance_Mathematics.pdf`


---

## Q1 · Determinants · OK · PDF page 2

Let $\alpha, \beta, \gamma$ be the real roots of the equation, $x^3 + ax^2 + bx + c = 0$, ($a, b, c \in R$ and $a, b \ne 0$). If the system of equations (in u, v, w) given by $\alpha u + \beta v + \gamma w = 0;\ \beta u + \gamma v + \alpha w = 0;\ \gamma u + \alpha v + \beta w = 0$ has non-trivial solution, then the value of $\frac{a^2}{b}$ is:

- **(A)** 0
- **(B)** 5
- **(C)** 3 ✅
- **(D)** 1

**Answer:** C

**Solution:**

$\Delta = \begin{vmatrix} \alpha & \beta & \gamma \\ \gamma & \alpha & \beta \\ \beta & \gamma & \alpha \end{vmatrix} = 0$

Using standard results

Either $\alpha + \beta + \gamma = 0$ or $\alpha = \beta = \gamma$

If $\alpha + \beta + \gamma = 0$ then $a = 0$ (not possible) $\Rightarrow \alpha + \beta + \gamma \ne 0$

$\therefore\ \alpha = \beta = \gamma$

$\because$ sum of roots $= \alpha + \beta + \gamma = -a \Rightarrow a = -3\alpha$ ............(1)

and product of roots $= \alpha\beta + \beta\gamma + \gamma\alpha = b \Rightarrow b = 3\alpha^2$ ............(2)

Using eq. (1) &amp; (2) $\Rightarrow \frac{a^2}{b} = 3$


---

## Q2 · Determinants · OK · PDF page 2

The solutions of the equation


$$
\begin{vmatrix} 1 + \sin^2 x & \sin^2 x & \sin^2 x \\ \cos^2 x & 1 + \cos^2 x & \cos^2 x \\ 4\sin 2x & 4\sin 2x & 1 + 4\sin 2x \end{vmatrix} = 0,\ (0 \lt x \lt \pi),
$$


are :

- **(A)** $\frac{7\pi}{12}, \frac{11\pi}{12}$ ✅
- **(B)** $\frac{\pi}{12}, \frac{\pi}{6}$
- **(C)** $\frac{\pi}{6}, \frac{5\pi}{6}$
- **(D)** $\frac{5\pi}{12}, \frac{7\pi}{12}$

**Answer:** A

**Solution:**


$$
\begin{vmatrix} 1 + \sin^2 x & \sin^2 x & \sin^2 x \\ \cos^2 x & 1 + \cos^2 x & \cos^2 x \\ 4\sin 2x & 4\sin 2x & 1 + 4\sin 2x \end{vmatrix} = 0
$$


$C_1 \to C_1 - C_3$ and $C_2 \to C_2 - C_3$


$$
\Rightarrow \begin{vmatrix} 1 & 0 & \sin^2 x \\ 0 & 1 & \cos^2 x \\ -1 & -1 & 1 + 4\sin 2x \end{vmatrix} = 0
$$


$\Rightarrow (1 + 4\sin 2x + \cos^2 x) - 0 + \sin^2 x = 0 \Rightarrow 1 + 4\sin 2x + 1 = 0$

$\Rightarrow \sin 2x = -\frac{1}{2} \Rightarrow 2x = \frac{7\pi}{6}, \frac{11\pi}{6} \Rightarrow x = \frac{7\pi}{12}, \frac{11\pi}{12}$


---

## Q3 · Limits and Derivatives · OK · PDF page 3

If $\lim_{x \to 0} \frac{\sin^{-1}x - \tan^{-1}x}{3x^3}$ is equal to L, then the value of $(6L + 1)$ is :

- **(A)** $\frac{1}{6}$
- **(B)** 2 ✅
- **(C)** 6
- **(D)** $\frac{1}{2}$

**Answer:** B

**Solution:**

Using expansion


$$
\lim_{x \to 0} \frac{\left(x + \frac{1^2 x^3}{3!} + \frac{1^2 \cdot 3^2 x^5}{5!} + \ldots\right) - \left(x - \frac{x^3}{3} + \frac{x^5}{5} - \ldots\right)}{3x^3} = \frac{1}{3}\left(\frac{1}{6} + \frac{1}{3}\right)
$$


$L = \frac{1}{3 \times 2}$

$6L + 1 = 6 \cdot \frac{1}{6} + 1 = 2$


---

## Q4 · Conic Sections · OK · PDF page 3

For the four circles M, N, O and P, following four equations are given:

Circle M : $x^2 + y^2 = 1$

Circle N : $x^2 + y^2 - 2x = 0$

Circle O : $x^2 + y^2 - 2x - 2y + 1 = 0$

Circle P : $x^2 + y^2 - 2y = 0$

If the centre of circle M is joined with centre of the circle N, further centre of circle N is joined with centre of the circle O, centre of circle O is joined with centre of the circle P and lastly, centre of circle P is joined with centre of circle M, the these lines form the sides of a :

- **(A)** Rectangle
- **(B)** Rhombus
- **(C)** Square ✅
- **(D)** Parallelogram

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-03-18-s1-mat-q4/1.png" alt="The four centres O1(0, 0), O2(1, 0), O3(1, 1) and O4(0, 1) shown as the corners of a square">

$O_1O_2 = O_2O_3 = O_3O_4 = O_1O_4$ and $O_1O_3 = O_2O_4$

So, this is square


---

## Q5 · Relations and Functions · OK · PDF page 4

If the functions are defined as $f(x) = \sqrt{x}$ and $g(x) = \sqrt{1 - x}$, then what is the common domain of the following functions : $f + g,\ f - g,\ f/g,\ g/f,\ g - f$ where $(f \pm g)(x) = f(x) \pm g(x)$, $(f/g)(x) = \frac{f(x)}{g(x)}$

- **(A)** $0 \lt x \lt 1$ ✅
- **(B)** $0 \le x \le 1$
- **(C)** $0 \lt x \le 1$
- **(D)** $0 \le x \lt 1$

**Answer:** A

**Solution:**

Domain of f is $\{x \mid x \ge 0\}$

Domain of g is $\{x \mid x \le 1\}$

So, Domain of $f + g,\ f - g,\ \frac{f}{g},\ \frac{g}{f},\ g - f$ is $x \in (0, 1)$ $\quad (\because f \ne 0,\ g \ne 0)$


---

## Q6 · Permutations and Combinations · OK · PDF page 4

The sum of all the 4-digit distinct numbers that can be formed with the digits 1, 2, 2 and 3 is :

- **(A)** 26664 ✅
- **(B)** 122234
- **(C)** 22264
- **(D)** 122664

**Answer:** A

**Solution:**

1 at unit place $\Rightarrow$ Number of such numbers $= \frac{3!}{2!} = 3$

2 at unit place $\Rightarrow$ number of such Numbers $= 3! = 6$

3 at unit place $\Rightarrow$ number of such Numbers $= \frac{3!}{2!} = 3$

Hence sum of digits at unit place is $= 3 \times 1 + 6 \times 2 + 3 \times 3 = 24$

Hence sum of all 4 digit such numbers $= 1111 \times 24 = 26664$


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 4

If the equation $a|z|^2 + \bar{\alpha}z + \alpha\bar{z} + d = 0$ represents a circle where a, d are real constants, then which of the following condition is correct?

- **(A)** $|\alpha|^2 - ad \gt 0$ and $a \in R - \{0\}$ ✅
- **(B)** $|\alpha|^2 - ad \ge 0$ and $a \in R$
- **(C)** $|\alpha|^2 - ad \ne 0$
- **(D)** $\alpha = 0,\ a, d \in R^+$

**Answer:** A

**Solution:**

$a|z|^2 + \bar{\alpha}z + \alpha\bar{z} + d = 0$

$a|z|^2 + \alpha\bar{z} + \bar{\alpha}z + d = 0$

Put $z = x + iy$ and $\alpha = p + iq$

$\Rightarrow a(x^2 + y^2) + (p + iq)(x - iy) + (p - iq)(x + iy) + d = 0$

$\Rightarrow (a(x^2 + y^2)) + 2px + 2qy + d = 0$

$\Rightarrow x^2 + y^2 + \frac{2p}{a}x + \frac{2q}{a}y + \frac{d}{a} = 0$ be a circle

If $a \ne 0$ and $r^2 = \left(\frac{p^2}{a^2} + \frac{q^2}{a^2} - \frac{d}{a}\right) \gt 0$

$\Rightarrow p^2 + q^2 - ad \gt 0$

$\Rightarrow |\alpha|^2 - ad \gt 0$


---

## Q8 · Conic Sections · OK · PDF page 5

Choose the correct statement about two circles whose equations are given below :

$x^2 + y^2 - 10x - 10y + 41 = 0$

$x^2 + y^2 - 22x - 10y + 137 = 0$

- **(A)** circles have no meeting point
- **(B)** circles have same centre
- **(C)** circles have only one meeting point ✅
- **(D)** circles have two meeting points

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-03-18-s1-mat-q8/1.png" alt="Two circles of equal radius with centres C1 (5, 5) and C2 (11, 5), touching each other at one point">

$C_1C_2 = \sqrt{(11 - 5)^2 + (5 - 5)^2} = 6$

$r_1 = 3$ and $r_2 = 3$

$\Rightarrow C_1C_2 = r_1 + r_2$

So, circle meet at only one point


---

## Q9 · Binomial Theorem · OK · PDF page 5

Let $(1 + x + 2x^2)^{20} = a_0 + a_1x + a_2x^2 + \ldots + a_{40}x^{40}$. Then, $a_1 + a_3 + a_5 + \ldots + a_{37}$ is equal to :

- **(A)** $2^{19}(2^{20} + 21)$
- **(B)** $2^{20}(2^{20} - 21)$
- **(C)** $2^{19}(2^{20} - 21)$ ✅
- **(D)** $2^{20}(2^{20} + 21)$

**Answer:** C

**Solution:**

Put $x = 1$: $a_0 + a_1 + a_2 + \ldots + a_{39} + a_{40} = 4^{20}$ ..................(1)

Put $x = -1$: $a_0 - a_1 + a_2 - \ldots - a_{39} + a_{40} = 2^{20}$ ...................(2)

Eq. (1) - Eq. (2)

$2(a_1 + a_3 + \ldots + a_{39}) = 4^{20} - 2^{20}$

$\Rightarrow a_1 + a_3 + \ldots + a_{37} + a_{39} = 2^{39} - 2^{19}$

Now $a_{39}$ = Coefficient of $x^{39} \Rightarrow \frac{20!(2x^2)^{19}x^1(1)^0}{19!\,1!\,0!}$

$\Rightarrow a_{39} = 20(2^{19})$

Hence $a_1 + a_3 + \ldots + a_{37} = 2^{39} - 2^{19} - a_{39}$

$= 2^{39} - 2^{19} - 20(2^{19})$

$= 2^{39} - 21(2^{19})$

$= 2^{19}(2^{20} - 21)$


---

## Q10 · Vector Algebra · OK · PDF page 6

A vector $\vec{a}$ has components 3p and 1 with respect to a rectangular cartesian system. This system is rotated through a certain angle about the origin in the counter clockwise sense. If with respect to new system, $\vec{a}$ has components $p + 1$ and $\sqrt{10}$, then a value of p is equal to :

- **(A)** 1
- **(B)** -1 ✅
- **(C)** $\frac{4}{5}$
- **(D)** $-\frac{5}{4}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2021-03-18-s1-mat-q10/1.png" alt="Axes x and y with origin O: the vector a with components (3p, 1), and the same vector after the counter clockwise rotation, with components (p + 1, √10)">

The length of the vector $\vec{a}$ remains constant

So, $(p + 1)^2 + (\sqrt{10})^2 = (3p)^2 + 1^2$

$\Rightarrow p^2 + 1 + 2p + 10 = 9p^2 + 1$

$\Rightarrow 4p^2 - p - 5 = 0$

$\Rightarrow p = \frac{5}{4}, -1$


---

## Q11 · Relations and Functions · OK · PDF page 6

The real valued function $f(x) = \frac{\operatorname{cosec}^{-1}x}{\sqrt{x - [x]}}$, where [x] denotes the greatest integer less than or equal to x, is defined for all x belonging to :

- **(A)** all reals except integers
- **(B)** all integers except 0, $-1$, 1
- **(C)** all reals except the interval $[-1, 1]$
- **(D)** all non-integers except the interval $[-1, 1]$ ✅

**Answer:** D

**Solution:**

$x \in (-\infty, -1] \cup [1, \infty)$ and $x - [x] \gt 0$

$\Rightarrow x \in (-\infty, -1] \cup [1, \infty)$ and $\{x\} \gt 0$

$\Rightarrow x \in (-\infty, -1] \cup [1, \infty)$ and $x \notin I$

$\Rightarrow x \in$ all non-integer except the interval $[-1, 1]$


---

## Q12 · Sequences and Series · OK · PDF page 7

If $\alpha, \beta$ are natural numbers such that $100^{\alpha} - 199\beta = (100)(100) + (99)(101) + (98)(102) + \ldots + (1)(199)$, then the slope of the line passing through $(\alpha, \beta)$ and origin is :

- **(A)** 510
- **(B)** 530
- **(C)** 550 ✅
- **(D)** 540

**Answer:** C

**Solution:**

$S = 100(100) + 99(101) + 98(102) + \ldots + 1(199)$

$T_n = \sum_{r=0}^{99} (100 - r)(100 + r)$

$= \sum_{r=0}^{99} (100^2 - r^2)$

$= 10^2 \times 100^2 - \sum_{r=0}^{99} r^2$

$= 100^3 - 199 \times 1650$

$\Rightarrow (\alpha, \beta) \equiv (3, 1650)$

Slope $= \frac{\beta - 0}{\alpha - 0} = \frac{1650}{3} = 550$


---

## Q13 · Sequences and Series · OK · PDF page 7

$\frac{1}{3^2 - 1} + \frac{1}{5^2 - 1} + \frac{1}{7^2 - 1} + \ldots + \frac{1}{(201)^2 - 1}$ is equal to :

- **(A)** $\frac{25}{101}$ ✅
- **(B)** $\frac{99}{400}$
- **(C)** $\frac{101}{408}$
- **(D)** $\frac{101}{404}$

**Answer:** A

**Solution:**

$\sum_{r=1}^{100} \frac{1}{(2r + 1)^2 - 1} = \sum_{r=1}^{100} \frac{1}{(2r)(2r + 2)}$

$= \frac{1}{4}\sum_{r=1}^{100} \frac{1}{r(r + 1)}$

$= \frac{1}{4}\sum_{r=1}^{100} \left(\frac{1}{r} - \frac{1}{r + 1}\right)$

$= \frac{1}{4}\left[\left(\frac{1}{1} - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \left(\frac{1}{3} - \frac{1}{4}\right) + \ldots + \left(\frac{1}{100} - \frac{1}{101}\right)\right]$

$= \frac{1}{4}\left[1 - \frac{1}{101}\right]$

$= \frac{1}{4} \times \frac{100}{101} = \frac{25}{101}$


---

## Q14 · Integrals · OK · PDF page 8

The integral $\int \frac{(2x - 1)\cos\sqrt{(2x - 1)^2 + 5}}{\sqrt{4x^2 - 4x + 6}}\,dx$ is equal to : (where c is a constant of integration)

- **(A)** $\frac{1}{2}\cos\sqrt{(2x - 1)^2 + 5} + c$
- **(B)** $\frac{1}{2}\sin\sqrt{(2x - 1)^2 + 5} + c$ ✅
- **(C)** $\frac{1}{2}\sin\sqrt{(2x + 1)^2 + 5} + c$
- **(D)** $\frac{1}{2}\cos\sqrt{(2x + 1)^2 + 5} + c$

**Answer:** B

**Solution:**

$I = \int \frac{(2x - 1)\cos\sqrt{(2x - 1)^2 + 5}}{\sqrt{4x^2 - 4x + 6}}\,dx$

Put $(2x - 1)^2 + 5 = t^2$

$2(2x - 1)\,dx = t\,dt \Rightarrow I = \frac{1}{2}\int \frac{\cos t}{t}\,t\,dt = \frac{1}{2}\sin t + C = \frac{1}{2}\sin\sqrt{(2x - 1)^2 + 5} + C$


---

## Q15 · Sequences and Series · OK · PDF page 8

The value of $3 + \cfrac{1}{4 + \cfrac{1}{3 + \cfrac{1}{4 + \cfrac{1}{3 + \ldots\infty}}}}$ is equal to :

- **(A)** $3 + 2\sqrt{3}$
- **(B)** $4 + \sqrt{3}$
- **(C)** $2 + \sqrt{3}$
- **(D)** $1.5 + \sqrt{3}$ ✅

**Answer:** D

**Solution:**

$y = 3 + \cfrac{1}{4 + \cfrac{1}{y}}$

$y = 3 + \frac{y}{4y + 1}$

$y = \frac{12y + 3 + y}{4y + 1}$

$4y^2 + y = 13y + 3$

$4y^2 - 12y - 3 = 0$

$y = \frac{12 \pm \sqrt{144 + 48}}{8} = \frac{12 \pm \sqrt{192}}{8} \Rightarrow \frac{3}{2} + \sqrt{3}, \frac{3}{2} - \sqrt{3}$ (as y is greater than 3 so second value is rejected)

$y = \frac{3}{2} + \sqrt{3}$


---

## Q16 · Differential Equations · OK · PDF page 9

The differential equation satisfied by the system of parabolas $y^2 = 4a(x + a)$ is :

- **(A)** $y\left(\frac{dy}{dx}\right)^2 - 2x\left(\frac{dy}{dx}\right) - y = 0$
- **(B)** $y\left(\frac{dy}{dx}\right) + 2x\left(\frac{dy}{dx}\right) - y = 0$
- **(C)** $y\left(\frac{dy}{dx}\right)^2 - 2x\left(\frac{dy}{dx}\right) + y = 0$
- **(D)** $y\left(\frac{dy}{dx}\right)^2 + 2x\left(\frac{dy}{dx}\right) - y = 0$ ✅

**Answer:** D

**Solution:**

$2y \cdot \frac{dy}{dx} = 4a \Rightarrow a = \frac{y}{2}\frac{dy}{dx}$

$\because y^2 = 4a(a + x)$

$y^2 = 4 \cdot \frac{y}{2}\frac{dy}{dx}\left(\frac{y}{2}\frac{dy}{dx} + x\right) \Rightarrow y\left(\frac{dy}{dx}\right)^2 + 2x\frac{dy}{dx} - y = 0$


---

## Q17 · Matrices · OK · PDF page 9

Let $A + 2B = \begin{bmatrix} 1 & 2 & 0 \\ 6 & -3 & 3 \\ -5 & 3 & 1 \end{bmatrix}$ and $2A - B = \begin{bmatrix} 2 & -1 & 5 \\ 2 & -1 & 6 \\ 0 & 1 & 2 \end{bmatrix}$. If Tr(A) denotes the sum of all diagonal elements of the matrix A, then Tr(A) - Tr(B) has value equal to :

- **(A)** 0
- **(B)** 3
- **(C)** 2 ✅
- **(D)** 1

**Answer:** C

**Solution:**

$A + 2B = \begin{bmatrix} 1 & 2 & 0 \\ 6 & -3 & 3 \\ -5 & 3 & 1 \end{bmatrix}$ ........(1)

$2A - B = \begin{bmatrix} 2 & -1 & 5 \\ 2 & -1 & 6 \\ 0 & 1 & 2 \end{bmatrix}$ ........(2)

on solving (1) and (2)

$B = \begin{bmatrix} 0 & 1 & -1 \\ 2 & -1 & 0 \\ -2 & 1 & 0 \end{bmatrix}$

$A = \begin{bmatrix} 1 & 0 & 2 \\ 2 & -1 & 3 \\ -1 & 1 & 1 \end{bmatrix}$

$\therefore\ \mathrm{Tr}(A) - \mathrm{Tr}(B) = (1 - 1 + 1) - (0 - 1 + 0) = 1 + 1 = 2$


---

## Q18 · Continuity and Differentiability · OK · PDF page 10

If $f(x) = \begin{cases} \frac{1}{|x|} & ;\ |x| \ge 1 \\ ax^2 + b & ;\ |x| \lt 1 \end{cases}$ is differentiable at every point of the domain, then the values of a and b are respectively :

- **(A)** $\frac{1}{2}, \frac{1}{2}$
- **(B)** $-\frac{1}{2}, \frac{3}{2}$ ✅
- **(C)** $\frac{5}{2}, -\frac{3}{2}$
- **(D)** $\frac{1}{2}, -\frac{3}{2}$

**Answer:** B

**Solution:**

$f(x)$ must be continuous at all points

$\Rightarrow \lim_{x \to 1^+} f(x) = \lim_{x \to 1^-} f(x)$

$\Rightarrow 1 = a + b$ ......(1)

Also differentiable at $x = 1$

$\Rightarrow$ RHD = LHD

$\Rightarrow -\left(\frac{1}{x^2}\right)_{x=1} = (2ax + 0)_{x=1} \Rightarrow -1 = 2a$ ......(2)

by solving (1) &amp; (2) $\Rightarrow a = -\frac{1}{2}$ and $b = \frac{3}{2}$


---

## Q19 · Straight Lines · OK · PDF page 10

The equation of one of the straight lines which passes through the point (1, 3) and makes an angle $\tan^{-1}(\sqrt{2})$ with the straight line, $y + 1 = 3\sqrt{2}\,x$ is :

- **(A)** $4\sqrt{2}\,x - 5y - (5 + 4\sqrt{2}) = 0$
- **(B)** $4\sqrt{2}\,x + 5y - 4\sqrt{2} = 0$
- **(C)** $5\sqrt{2}\,x + 4y - (15 + 4\sqrt{2}) = 0$
- **(D)** $4\sqrt{2}\,x + 5y - (15 + 4\sqrt{2}) = 0$ ✅

**Answer:** D

**Solution:**

Line passes through (1, 3) is $y - 3 = m(x - 1)$

Given: $y + 1 = 3\sqrt{2}\,x$

$\tan\theta = \left|\frac{m - 3\sqrt{2}}{1 + 3\sqrt{2}m}\right| = \sqrt{2}$

$\Rightarrow m^2 - 6\sqrt{2}\,m + 18 = 2(1 + 18m^2 + 6\sqrt{2}\,m) \Rightarrow 35m^2 + 18\sqrt{2}\,m - 16 = 0$

$\Rightarrow m = \frac{-18\sqrt{2} \pm \sqrt{648 + 2240}}{70} = \frac{-18\sqrt{2} \pm 38\sqrt{2}}{70}$

$m = \frac{2\sqrt{2}}{7}, -\frac{4}{5}\sqrt{2}$

$\therefore$ Line is $y - 3 = \frac{-4}{5}\sqrt{2}\,(x - 1)$

$5y - 15 = -4\sqrt{2}\,x + 4\sqrt{2} \Rightarrow 4\sqrt{2}\,x + 5y - 15 - 4\sqrt{2} = 0$ Or $y - 3 = \frac{2\sqrt{2}}{7}(x - 1)$

$\Rightarrow 2\sqrt{2}\,x - 7y + 21 - 2\sqrt{2} = 0$


---

## Q20 · Straight Lines · OK · PDF page 11

The number of integral values of m so that the abscissa of point of intersection of lines $3x + 4y = 9$ and $y = mx + 1$ is also an integer, is :

- **(A)** 1
- **(B)** 3
- **(C)** 2 ✅
- **(D)** 0

**Answer:** C

**Solution:**

$y = mx + 1$ ... (1)

$3x + 4y = 9$ .... (2)

On solving the above equations

$3x + 4(mx + 1) = 9$

$\Rightarrow x(3 + 4m) = 5 \Rightarrow x = \frac{5}{3 + 4m}$

Given abscissa $\left(\frac{5}{3 + 4m}\right)$ is an integer.

$\Rightarrow 3 + 4m = \pm 1$ or $3 + 4m = \pm 5$

$\Rightarrow 4m = -2, -4$ or $4m = 2, -8$

$\Rightarrow m = -\frac{1}{2}, -1$ $\Rightarrow m = \frac{1}{2}, -2$

Number of integral values of m are 2.


---

## Q21 · Three Dimensional Geometry · OK · PDF page 11

The equation of the planes parallel to the plane $x - 2y + 2z - 3 = 0$ which are at unit distance from the point (1, 2, 3) is $ax + by + cz + d = 0$. If $(b - d) = K(c - a)$, then the positive value of K is \_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

Let equation of plane be $x - 2y + 2z + \lambda = 0$

Distance from point (1, 2, 3) is 1

$\Rightarrow \left|\frac{1 - 2(2) + 2(3) + \lambda}{\sqrt{1^2 + 2^2 + 2^2}}\right| = 1 \Rightarrow |\lambda + 3| = 3 \Rightarrow \lambda = 0, -6$

$\lambda = -6$

$\therefore$ Equation of plane is $x - 2y + 2z - 6 = 0$

$a = 1,\ b = -2,\ c = 2,\ d = -6$

$\because (b - d) = k(c - a) \Rightarrow 4 = k(1) \Rightarrow k = 4$

For $\lambda = 0$, equation of plane is $x - 2y + 2z = 0$

$a = 1,\ b = -2,\ c = 2,\ d = 0$

$\because (b - d) = k(c - a) \Rightarrow k = -2$ (rejected)


---

## Q22 · Three Dimensional Geometry · OK · PDF page 11

Let the plane $ax + by + cz + d = 0$ bisect the line joining the points (4, $-3$, 1) and (2, 3, $-5$) at the right angles. If a, b, c, d are integers, then the minimum value of $(a^2 + b^2 + c^2 + d^2)$ is \_\_\_\_\_\_\_\_.


**Answer:** 28 (± 0)

**Solution:**

Let $A(4, -3, 1)$ and $B(2, 3, -5)$

Direction ratio of line $AB = 2, -6, 6 \Rightarrow 1, -3, 3$ (direction ratio of normal)

Mid-point of $AB = (3, 0, -2)$

Equation of plane : $1(x - 3) - 3(y - 0) + 3(z + 2) = 0 \Rightarrow x - 3y + 3z + 3 = 0$

$a^2 + b^2 + c^2 + d^2 = 1^2 + (-3)^2 + 3^2 + 3^2 = 28$


---

## Q23 · Conic Sections · OK · PDF page 12

A square ABCD has all its vertices on the curve $x^2y^2 = 1$. The midpoints of its sides also lie on the same curve. Then, the square of area of ABCD is \_\_\_\_\_\_\_\_.


**Answer:** 80 (± 0)

**Solution:**

Let $A\left(t_1, \frac{1}{t_1}\right)$ and $C\left(t_3, \frac{1}{t_3}\right)$ lies on $xy = 1$ and $B\left(t_2, -\frac{1}{t_2}\right)$ and $D\left(t_4, -\frac{1}{t_4}\right)$ lies on $xy = -1$ as shown in the figure.

ABCD is a square and by symmetry diagonal must intersects at (0, 0)

$\Rightarrow \angle AOB = 90^\circ$

$\Rightarrow \frac{-1}{t_1^2} \cdot \frac{1}{t_2^2} = -1$

$\Rightarrow t_1^2 t_2^2 = 1$ ........(i)

Also mid point of AB is $P\left(\frac{t_1 + t_2}{2}, \frac{t_2 - t_1}{2t_1t_2}\right)$

lies on $xy = 1$

$\Rightarrow \left(\frac{t_1 + t_2}{2}\right)\left(\frac{t_2 - t_1}{2t_1t_2}\right) = 1$

$t_2^2 - t_1^2 = 4t_1t_2$ ...... (2)

Now area of square $= (AB)^2$

$= (t_1 - t_2)^2 + \left(\frac{1}{t_1} + \frac{1}{t_2}\right)^2$

$= (t_1 - t_2)^2 + \frac{(t_2 + t_1)^2}{t_1^2t_2^2}$

$= (t_1 - t_2)^2 + (t_2 + t_1)^2$

$= 2\left(t_1^2 + t_2^2\right)$

$= 2\sqrt{\left(t_2^2 - t_1^2\right)^2 + 4t_1^2t_2^2}$

$= 2\sqrt{16t_1^2t_2^2 + 4t_1^2t_2^2}$

$= 2\sqrt{20} = \sqrt{80}$

Square of Area = 80.00


---

## Q24 · Complex Numbers and Quadratic Equations · OK · PDF page 12

Let $z_1, z_2$ be the roots of the equation $z^2 + az + 12 = 0$ and $z_1, z_2$ form an equilateral triangle with origin. Then, the value of $|a|$ is \_\_\_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

$\because\ z_1, z_2$ and origin forms an equilateral $\Delta$

$\therefore\ z_1^2 + z_2^2 = z_1z_2$

$\Rightarrow (z_1 + z_2)^2 = 3z_1z_2$

$\Rightarrow (-a)^2 = 3(12) \Rightarrow |a| = 6$


---

## Q25 · Integrals · OK · PDF page 13

Let f(x) and g(x) be two functions satisfying $f(x^2) + g(4 - x) = 4x^3$ and $g(4 - x) + g(x) = 0$, then the value of $\int_{-4}^{4} f(x^2)\,dx$ is \_\_\_\_\_\_\_\_.


**Answer:** 512 (± 0)

**Solution:**

$I = \int_{-4}^{4} f(x^2)\,dx = 2\int_0^4 f(x^2)\,dx = 2\int_0^4 \left(4x^3 - g(4 - x)\right)dx$

$= 8\int_0^4 x^3\,dx - 2\int_0^4 g(4 - x)\,dx$

$= 8\left(\frac{x^4}{4}\right)_0^4 - 2I_1 = 2^9 - 2I_1$

$I_1 = \int_0^4 g(4 - x)\,dx$ ..................(1)

$x \to 4 - x$

$I_1 = \int_0^4 g(x)\,dx$ ..................(2)

Adding (1) and (2)

$\Rightarrow 2I_1 = \int_0^4 \left(g(4 - x) + g(x)\right)dx = 0$

So $I = 2^9 = 512$


---

## Q26 · Permutations and Combinations · OK · PDF page 13

The number of times the digit 3 will be written when listing the integers from 1 to 1000 is \_\_\_\_\_\_\_\_.


**Answer:** 300 (± 0)

**Solution:**

Let the number be xyz, $0 \le x, y, z \le 9$

Case-1: '3' appears only one time

$\Rightarrow {}^3C_1 \times 9 \times 9 = 243$

Case-2: '3' appears two times

$\Rightarrow {}^3C_2 \times 2 \times 9 = 54$

Case-3: '3' appears three times $\Rightarrow {}^3C_3 \times 3 = 3$

Total = 243 + 54 + 3 = 300


---

## Q27 · Relations and Functions · OK · PDF page 14

The missing value in the following figure is \_\_\_\_\_\_\_\_.

<img src="images/jeemain-2021-03-18-s1-mat-q27/1.png" alt="A circle divided into eight outer sectors and an inner circle divided into four quarters. Outer sectors clockwise from top left: 2, 3, 5, 4, 7, 8, 12, 1. Inner quarters: top left 1, top right ?, bottom right 3^6, bottom left 4^24">


**Answer:** 4 (± 0)

**Solution:**

Pattern $\Rightarrow$ Inside number $= (\text{difference})^{(\text{difference})!}$

So, number $= 2^{2!} = 4$


---

## Q28 · Integrals · OK · PDF page 14

If $f(x) = \int \frac{5x^8 + 7x^6}{(x^2 + 1 + 2x^7)^2}\,dx$, $(x \ge 0)$, $f(0) = 0$ and $f(1) = \frac{1}{K}$ then the value of K is \_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$I = \int \frac{5x^8 + 7x^6}{(x^2 + 1 + 2x^7)^2}\,dx$

$= \int \frac{\left(5x^{-6} + 7x^{-8}\right)}{\left(x^{-5} + x^{-7} + 2\right)^2}\,dx$

Put $x^{-5} + x^{-7} + 2 = t$

$\therefore -(5x^{-6} + 7x^{-8})\,dx = dt$

$= -\int \frac{dt}{t^2}$

$= -\left(\frac{1}{-t}\right) + C$

$\therefore\ I = \frac{1}{\left(x^{-5} + x^{-7} + 2\right)} + C$

$f(x) = \frac{x^7}{x^2 + 1 + 2x^7} + c$

$f(0) = 0 \Rightarrow c = 0$

$\therefore\ f(1) = \frac{1}{1 + 1 + 2} = \frac{1}{4}$

$\therefore\ k = 4$


---

## Q29 · Trigonometric Functions · OK · PDF page 15

The number of solutions of the equation $|\cot x| = \cot x + \frac{1}{\sin x}$ in the interval $[0, 2\pi]$ is \_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

If $x \in \left(0, \frac{\pi}{2}\right]$ &amp; $\left(\pi, \frac{3\pi}{2}\right]$

$\because \cot x$ is positive

$\cot x = \cot x + \frac{1}{\sin x}$

$0 = \frac{1}{\sin x}$ i.e. No solution in $\left(0, \frac{\pi}{2}\right] \cup \left(\pi, \frac{3\pi}{2}\right]$

If $x \in \left(\frac{\pi}{2}, \pi\right) \cup \left(\frac{3\pi}{2}, 2\pi\right)$

$\because \cot x$ is negative

$-\cot x = \cot x + \frac{1}{\sin x}$

$\frac{-2\cos x}{\sin x} = \frac{1}{\sin x}$

$\cos x = -\frac{1}{2}$

i.e. $x = \frac{2\pi}{3}$; one solution in $\left(\frac{\pi}{2}, \pi\right)$

but in $\left(\frac{3\pi}{2}, 2\pi\right)$ $\cos x$ is positive

So no solution in $\left(\frac{3\pi}{2}, 2\pi\right)$

As $0, 2\pi$ are not in domain.

$\therefore$ only one solution in $[0, 2\pi]$


---

## Q30 · Statistics · OK · PDF page 15

The mean age of 25 teachers in a school is 40 years. A teacher retires at the age of 60 years and a new teacher is appointed in his place. If the mean age of the teachers in this school now is 39 years, then the age (in years) of the newly appointed teacher is \_\_\_\_\_\_\_\_.


**Answer:** 35 (± 0)

**Solution:**

$n = 25,\ \bar{X} = 40$

$\therefore\ \bar{X} = \frac{\Sigma x}{n} \Rightarrow \Sigma x = 25 \times 40 = 1000$

New sum $= 1000 - 60 + x = 940 + x$

New average = 39

$\therefore\ 39 = \frac{940 + x}{25}$

$\Rightarrow 975 = 940 + x \Rightarrow x = 35$
