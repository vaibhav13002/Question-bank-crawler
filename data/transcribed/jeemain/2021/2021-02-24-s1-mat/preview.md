# 24 Feb 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-02-24-s1/resonance_Mathematics.pdf`


---

## Q1 · Three Dimensional Geometry · OK · PDF page 2

The distance of the point $(1, 1, 9)$ from the point of intersection of the line $\frac{x - 3}{1} = \frac{y - 4}{2} = \frac{z - 5}{2}$ and the plane $x + y + z = 17$ is :

- **(A)** 38
- **(B)** $\sqrt{38}$ ✅
- **(C)** $2\sqrt{19}$
- **(D)** $19\sqrt{2}$

**Answer:** B

**Solution:**

Let point on the line be $(\lambda + 3,\ 2\lambda + 4,\ 2\lambda + 5)$ which lies on plane $x + y + z = 17 \Rightarrow 5\lambda + 12 = 17 \Rightarrow \lambda = 1$

so, point of intersection of given line and plane is $(4, 6, 7)$

now distance between $(4, 6, 7)$ and $(1, 1, 9)$ $= \sqrt{9 + 25 + 4} = \sqrt{38}$


---

## Q2 · Integrals · OK · PDF page 2

If $\int \frac{\cos x - \sin x}{\sqrt{8 - \sin 2x}}\,dx = a\sin^{-1}\left(\frac{\sin x + \cos x}{b}\right) + C$, where $C$ is a constant of integration, then the ordered pair $(a, b)$ is equal to :

- **(A)** $(1, 3)$ ✅
- **(B)** $(3, 1)$
- **(C)** $(-1, 3)$
- **(D)** $(1, -3)$

**Answer:** A

**Solution:**

$\sin 2x = (\sin x + \cos x)^2 - 1$

let $\sin x + \cos x = t$

$\int \frac{dt}{\sqrt{9 - t^2}} = \sin^{-1}\frac{t}{3} + C = \sin^{-1}\left(\frac{\sin x + \cos x}{3}\right) + C \Rightarrow a = 1,\ b = 3$


---

## Q3 · Conic Sections · OK · PDF page 2

The Locus of the mid point of the line segment joining the focus of the parabola $y^2 = 4ax$ to a moving point of the parabola, is another parabola whose directrix is :

- **(A)** $x = \frac{a}{2}$
- **(B)** $x = 0$ ✅
- **(C)** $x = -\frac{a}{2}$
- **(D)** $x = a$

**Answer:** B

**Solution:**

<img src="images/jeemain-2021-02-24-s1-mat-q3/1.png" alt="parabola y squared equals 4ax opening to the right with vertex at the origin, focus S(a, 0) on the x-axis, and a point A(at squared, 2at) on the upper branch joined to the focus by a segment whose mid point is marked">

$(h, k) = \left(\frac{a + at^2}{2},\ at\right)$

$\Rightarrow 2h = a(1 + t^2),\ k = at$

$\Rightarrow 2h = a\left(1 + \frac{k^2}{a^2}\right)$

locus of $P(h, k)$ is $y^2 = 2a\left(x - \frac{a}{2}\right)$

Directrix $\Rightarrow x = -\frac{a}{2} + \frac{a}{2} = 0$


---

## Q4 · Relations and Functions · OK · PDF page 3

Let $f : \mathbf{R} \to \mathbf{R}$ be defined as $f(x) = 2x - 1$ and $g : \mathbf{R} - \{1\} \to \mathbf{R}$ be defined as $g(x) = \frac{x - \frac{1}{2}}{x - 1}$ then the composition function $f(g(x))$ is :

- **(A)** both one-one and onto
- **(B)** neither one-one nor onto
- **(C)** onto but not one- one
- **(D)** one one but not onto ✅

**Answer:** D

**Solution:**

$fog(x) = 2g(x) - 1 = \frac{2\left(x - \frac{1}{2}\right)}{x - 1} - 1 = \frac{x}{x - 1}$

$y = fog(x) = \frac{x}{x - 1}\ (\mathbf{R} - \{1\} \to \mathbf{R})$

$\frac{dy}{dx} = \frac{(x - 1)(1) - x(1)}{(x - 1)^2} = \frac{-1}{(x - 1)^2} \lt 0$

Graph of fog (x)

<img src="images/jeemain-2021-02-24-s1-mat-q4/1.png" alt="graph of y = x/(x-1): a hyperbola with vertical asymptote x = 1 and horizontal asymptote y = 1; one branch lies below y = 1 for x greater than 1 and the other lies in the lower left passing through the origin (0, 0)">

Range $= \mathbf{R} - \{1\}$

one-one but not onto


---

## Q5 · Application of Integrals · OK · PDF page 4

The area (in sq. units) of the part of the circle $x^2 + y^2 = 36$, which is outside the parabola $y^2 = 9x$, is :

- **(A)** $12\pi + 3\sqrt{3}$
- **(B)** $24\pi - 3\sqrt{3}$ ✅
- **(C)** $12\pi - 3\sqrt{3}$
- **(D)** $24\pi + 3\sqrt{3}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2021-02-24-s1-mat-q5/1.png" alt="circle x squared plus y squared equals 36 centred at the origin and the parabola y squared equals 9x opening to the right, meeting at the point (3, 3 root 3); the part of the circle outside the parabola is shaded, with y1 the circle and y2 the parabola">

$x^2 + 9x - 36 = 0$

$(x + 12)(x - 3) = 0$

required area

$= \frac{\pi(6)^2}{2} + 2\int_0^3 (y_1 - y_2)\,dx$

$= 18\pi + 2\int_0^3 \left(\sqrt{36 - x^2} - \sqrt{9x}\right)dx$

$= 18\pi + 2\left[\frac{x}{2}\sqrt{36 - x^2} + \frac{36}{2}\sin^{-1}\frac{x}{6}\right]_0^3 - 6\left[\frac{x^{3/2}}{\frac{3}{2}}\right]_0^3$

$= 18\pi + 2\left[\frac{3}{2} \times 3\sqrt{3} + 18\frac{\pi}{6}\right] - 4 \cdot 3\sqrt{3} = 24\pi - 3\sqrt{3}$


---

## Q6 · Straight Lines · OK · PDF page 4

A man is walking on a straight line. The arithmetic mean of the reciprocals of intercepts of this line on the coordinate axes is $\frac{1}{4}$. Three stones A, B and C are placed at the points $(1, 1),\ (2, 2)$ and $(4, 4)$ respectively. Then which of these stones is / are on the path of the man?

- **(A)** A only
- **(B)** All the three
- **(C)** B only ✅
- **(D)** C only

**Answer:** C

**Solution:**

x intercept $= -\frac{c}{m}$, y intercept $= c$

A.M. $\frac{\frac{-m}{c} + \frac{1}{c}}{2} = \frac{1}{4}$

$2(1 - m) = c$

$\Rightarrow y = mx + 2(1 - m)$

$y - 2 = m(x - 2)$ always Passes through $(2, 2)$


---

## Q7 · Binomial Theorem · OK · PDF page 5

The value of $-{}^{15}C_1 + 2 \cdot {}^{15}C_2 - 3 \cdot {}^{15}C_3 + \ldots\ldots - 15 \cdot {}^{15}C_{15} + {}^{14}C_1 + {}^{14}C_3 + {}^{14}C_5 + \ldots\ldots + {}^{14}C_{11}$ is :

- **(A)** $2^{13} - 13$
- **(B)** $2^{13} - 14$ ✅
- **(C)** $2^{16} - 1$
- **(D)** $2^{14}$

**Answer:** B

**Solution:**

$\sum_{r=1}^{15} (-1)^r r \,{}^{15}C_r + ({}^{14}C_1 + {}^{14}C_3 \ldots\ldots + {}^{14}C_{13}) - {}^{14}C_{13}$

$= 15\sum_{r=1}^{15} (-1)^r\ {}^{14}C_{r-1} + (2^{13} - 14)$

$= 15\left[-{}^{14}C_0 + {}^{14}C_1 - {}^{14}C_2 \ldots\ldots\ldots - {}^{14}C_{14}\right] + (2^{13} - 14)$

$= 15(0) + 2^{13} - 14 = 2^{13} - 14$


---

## Q8 · Application of Derivatives · OK · PDF page 5

If the tangent to the curve $y = x^3$ at the point $P(t, t^3)$ meets the curve again at $Q$, then the ordinate of the point which divides $PQ$ internally in the ratio $1 : 2$ is :

- **(A)** $-2t^3$ ✅
- **(B)** $2t^3$
- **(C)** $-t^3$
- **(D)** 0

**Answer:** A

**Solution:**

Let point $Q$ be $(t_1, t_1^3)$

slope $= \frac{t_1^3 - t^3}{t_1 - t} = 3t^2$

$t_1^2 + t^2 + tt_1 = 3t^2$

$2t^2 - tt_1 - t_1^2 = 0 \Rightarrow (2t + t_1)(t - t_1) = 0$ $(t \ne t_1)$

$\Rightarrow t_1 = -2t$

$\Rightarrow$ point $Q\ (t_1, t_1^3) = (-2t, -8t^3)$

now the point which divides $PQ$ internally in the ratio $1 : 2$ is $(0, -2t^3)$


---

## Q9 · Limits and Derivatives · OK · PDF page 5

$\lim_{x \to 0} \frac{\int_0^{x^2} \sin(\sqrt{t})\,dt}{x^3}$ is equal to :

- **(A)** 0
- **(B)** $\frac{2}{3}$ ✅
- **(C)** $\frac{1}{15}$
- **(D)** $\frac{3}{2}$

**Answer:** B

**Solution:**

$\lim_{x \to 0} \frac{\int_0^{x^2} \sin\sqrt{t}\,dt}{x^3}$   Use Leibnitz theorem

$\lim_{x \to 0} \frac{\sin|x| \cdot 2x}{3x^2}$

R.H.L. $= \lim_{x \to 0^+} \frac{2\sin x}{3x} = \frac{2}{3}$


---

## Q10 · Three Dimensional Geometry · OK · PDF page 6

The equation of the plane passing through the point $(1, 2, -3)$ and perpendicular to the planes $3x + y - 2z = 5$ and $2x - 5y - z = 7$, is :

- **(A)** $3x - 10y - 2z + 11 = 0$
- **(B)** $6x - 5y - 2z - 2 = 0$
- **(C)** $11x + y + 17z + 38 = 0$ ✅
- **(D)** $6x - 5y + 2z + 10 = 0$

**Answer:** C

**Solution:**

$\begin{vmatrix} x - 1 & y - 2 & z + 3 \\ 3 & 1 & -2 \\ 2 & -5 & -1 \end{vmatrix} = 0$

$(x - 1)(-11) - (y - 2)(1) + (z + 3)(-17) = 0$

$11x + y + 17z + 38 = 0$


---

## Q11 · Determinants · OK · PDF page 6

The system of liner equations

$3x - 2y - kz = 10$

$2x - 4y - 2z = 6$

$x + 2y - z = 5m$

is inconsistent if :

- **(A)** $k \ne 3,\ m \ne \frac{4}{5}$
- **(B)** $k = 3,\ m = \frac{4}{5}$
- **(C)** $k \ne 3,\ m \in \mathbf{R}$
- **(D)** $k = 3,\ m \ne \frac{4}{5}$ ✅

**Answer:** D

**Solution:**

If system of linear equation is inconsistent then $D = 0$ and all $D_1, D_2, D_3$ simultaneously not equal to 0

$D = \begin{vmatrix} 3 & -2 & -k \\ 2 & -4 & -2 \\ 1 & 2 & -1 \end{vmatrix} = 0$

$3(4 + 4) + 2(-2 + 2) - k(4 + 4) = 0$

$k = 3$

$D_1 = \begin{vmatrix} 10 & -2 & -3 \\ 6 & -4 & -2 \\ 5m & 2 & -1 \end{vmatrix}$

$10(4 + 4) + 2(-6 + 10m) - 3(12 + 20m) = 8(4 - 5m)$

$D_2 = \begin{vmatrix} 3 & 10 & -3 \\ 2 & 6 & -2 \\ 1 & 5m & -1 \end{vmatrix} = 3(-6 + 10m) - 10(-2 + 2) - 3(10m - 6) = 0$

$D_3 = \begin{vmatrix} 3 & -2 & 10 \\ 2 & -4 & 6 \\ 1 & 2 & 5m \end{vmatrix} = 3(-20m - 12) + 2(10m - 6) + 10(4 + 4) \Rightarrow 8(4 - 5m)$

for inconsistent

$8(5m - 4) \ne 0$

$m \ne \frac{4}{5}$


---

## Q12 · Probability · OK · PDF page 7

An ordinary dice is rolled for a certain number of times. If the probability of getting an odd number 2 times is equal to the probability of getting an even number 3 times, then the probability of getting an odd number for odd number of times is :

- **(A)** $\frac{1}{2}$ ✅
- **(B)** $\frac{1}{32}$
- **(C)** $\frac{3}{16}$
- **(D)** $\frac{5}{16}$

**Answer:** A

**Solution:**

${}^nC_2\left(\frac{1}{2}\right)^n = {}^nC_3\left(\frac{1}{2}\right)^n \Rightarrow n = 5$

${}^5C_1\left(\frac{1}{2}\right)^5 + {}^5C_3\left(\frac{1}{2}\right)^5 + {}^5C_5\left(\frac{1}{2}\right)^5 = \left(\frac{1}{2}\right)^5(5 + 10 + 1) = \frac{1}{2}$


---

## Q13 · Trigonometric Functions · OK · PDF page 7

Two vertical poles are 150 m apart and the height of one is three times that of the other. If from the middle point of the line joining their feet, an observer finds the angles of elevation of their tops to be complementary, then the height of the shorter pole (in meters) is :

- **(A)** 30
- **(B)** $20\sqrt{3}$
- **(C)** 25
- **(D)** $25\sqrt{3}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2021-02-24-s1-mat-q13/1.png" alt="two vertical poles AB of height 3x and CD of height x standing on a horizontal line AC, with the observer at the mid point P of AC so that AP = PC = 75; the angle of elevation of B at P is pi/2 minus theta and of D at P is theta">

$\tan\theta = \frac{x}{75}$

$\tan\left(\frac{\pi}{2} - \theta\right) = \frac{3x}{75}$

$\therefore\ 1 = \frac{x}{75} \times \frac{3x}{75} \Rightarrow x^2 = 75 \times 25 \Rightarrow x = 25\sqrt{3}$


---

## Q14 · Application of Derivatives · OK · PDF page 8

The function $f(x) = \frac{4x^3 - 3x^2}{6} - 2\sin x + (2x - 1)\cos x$ :

- **(A)** increases in $\left(-\infty, \frac{1}{2}\right]$
- **(B)** increases in $\left[\frac{1}{2}, \infty\right)$ ✅
- **(C)** decreases in $\left[\frac{1}{2}, \infty\right)$
- **(D)** decreases in $\left(-\infty, \frac{1}{2}\right]$

**Answer:** B

**Solution:**

$f'(x) = 2x^2 - x - 2\cos x - (2x - 1)\sin x + 2\cos x$

$= (2x - 1)(x - \sin x) \gt 0 \Rightarrow x \gt \frac{1}{2}$ increasing


---

## Q15 · Sets · OK · PDF page 8

The statement among the following that is a tautology is :

- **(A)** $B \to [A \wedge (A \to B)]$
- **(B)** $[A \wedge (A \to B)] \to B$ ✅
- **(C)** $A \vee (A \wedge B)$
- **(D)** $A \wedge (A \vee B)$

**Answer:** B

**Solution:**

<table><tr><th>$a$</th><th>$b$</th><th>$a \to b$</th><th>$a \wedge (a \to b)$</th><th>$b \to [a \wedge (a \to b)]$</th><th>$[a \wedge (a \to b)] \to b$</th></tr><tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr><tr><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td></tr><tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td></tr><tr><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td></tr></table>


---

## Q16 · Continuity and Differentiability · OK · PDF page 8

If $f : \mathbf{R} \to \mathbf{R}$ is a function defined by $f(x) = [x - 1]\cos\left(\frac{2x - 1}{2}\right)\pi$, where $[\,\cdot\,]$ denotes the greatest integer function, then $f$ is :

- **(A)** continuous only at $x = 1$
- **(B)** continuous for every real $x$ ✅
- **(C)** discontinuous at all integral values of $x$ except at $x = 1$
- **(D)** discontinuous only at $x = 1$

**Answer:** B

**Solution:**

$f(x) = [x - 1]\sin(x\pi)$

$\lim_{x \to 1} f(x) = 0 = f(1)$

$\therefore f(x)$ is continuous at every integer.

Hence $f(x)$ is continuous for every real value of $x$


---

## Q17 · Permutations and Combinations · OK · PDF page 9

A scientific committee is to be formed from 6 Indians and 8 foreigners, which includes at least 2 Indians and double the number of foreigners as Indians. Then the number of ways, the committee can be formed, is :

- **(A)** 1625 ✅
- **(B)** 1050
- **(C)** 560
- **(D)** 575

**Answer:** A

**Solution:**

<table><tr><th>Indian</th><th>foreigners</th><th></th></tr><tr><td>2</td><td>4</td><td>$= {}^6C_2 \times {}^8C_4 = 15 \times 70$</td></tr><tr><td>3</td><td>6</td><td>$= {}^6C_3 \times {}^8C_6 = 20 \times 28$</td></tr><tr><td>4</td><td>8</td><td>$= {}^6C_4 \times {}^8C_8 = 15$</td></tr></table>

$1050 + 560 + 15 = 1625$


---

## Q18 · Differential Equations · OK · PDF page 9

The population $P = P(t)$ at time 't' of a certain species follows the differential equation $\frac{dp}{dt} = 0.5P - 450$. If $P(0) = 850$, then the time at which the population becomes zero is :

- **(A)** $\log_e 9$
- **(B)** $\frac{1}{2}\log_e 18$
- **(C)** $\log_e 18$
- **(D)** $2\log_e 18$ ✅

**Answer:** D

**Solution:**

$2\,\frac{dp(t)}{900 - p(t)} = -dt$

$-2\ln(900 - p(t)) = -t + c$

when $t = 0,\ p(0) = 850$

$-2\ln(50) = c\ \ \therefore\ \ 2\ln\left(\frac{50}{900 - p(t)}\right) = t$

$900 - p(t) = 50\,e^{t/2}$

$p(t) = 900 - 50\,e^{t/2}$

let $p(t_1) = 0$

$0 = 900 - 50\,e^{\frac{t_1}{2}}\ \ \therefore\ \ t_1 = 2\ln 18$


---

## Q19 · Complex Numbers and Quadratic Equations · OK · PDF page 10

Let $p$ and $q$ be two numbers such that $p + q = 2$ and $p^4 + q^4 = 272$. Then $p$ and $q$ are roots of the equation:

- **(A)** $x^2 - 2x + 136 = 0$
- **(B)** $x^2 - 2x + 8 = 0$
- **(C)** $x^2 - 2x + 2 = 0$
- **(D)** $x^2 - 2x + 16 = 0$ ✅

**Answer:** D

> ⚠️ As printed ('two positive numbers') no such p, q exist: pq = 16 or -8, and pq = 16 gives imaginary roots while pq = -8 gives roots 4 and -2. The word 'positive' is removed from the question; then pq = 16 gives x^2 - 2x + 16 = 0, option D, the only option that fits (x^2 - 2x - 8 = 0 is not offered).

**Solution:**

$(p^2 + q^2)^2 - 2p^2q^2 = 272$

$(4 - 2pq)^2 - 2p^2q^2 = 272$

$16 + 2p^2q^2 - 16pq = 272 \Rightarrow p^2q^2 - 8pq - 128 = 0$

$pq = 16,\ -8$

so equation is $x^2 - 2x + 16 = 0$ or $x^2 - 2x - 8 = 0$

<strong>Note :</strong> ambiguity as $p$ and $q$ are real positive roots according to problems, but in the answer roots are imaginary.


---

## Q20 · Trigonometric Functions · OK · PDF page 10

If $e^{(\cos^2 x + \cos^4 x + \cos^6 x + \ldots\infty)\log_e 2}$ satisfies the equation $t^2 - 9t + 8 = 0$, then the value of $\frac{2\sin x}{\sin x + \sqrt{3}\cos x}\ \left(0 \lt x \lt \frac{\pi}{2}\right)$ is :

- **(A)** $\frac{3}{2}$
- **(B)** $\sqrt{3}$
- **(C)** $2\sqrt{3}$
- **(D)** $\frac{1}{2}$ ✅

**Answer:** D

**Solution:**

$e^{(\cos^2 x + \cos^4 x + \ldots)\log_e 2} = p$  and  $x^2 - 9x + 8 = 0$

$\Rightarrow 2^{\cos^2 x + \cos^4 x + \ldots} = p$  and  $(x - 1)(x - 8) = 0$

$\Rightarrow 2^{\frac{\cos^2 x}{\sin^2 x}} = p$  and  $x = 8$ or $x = 1$

$\Rightarrow 2^{\frac{\cos^2 x}{\sin^2 x}} = 8 = 2^3 \Rightarrow \cot x = \pm\sqrt{3}$

$\left[0 \lt x \lt \frac{\pi}{2}\right]$ hence $\cot x = \sqrt{3}$

$x = \frac{\pi}{6}$

$\therefore\ \frac{2\sin x}{\sin x + \sqrt{3}\cos x} = \frac{2 \cdot \frac{1}{2}}{\frac{1}{2} + \frac{3}{2}} = \frac{1}{2}$


---

## Q21 · Sets · OK · PDF page 10

Let $A = \{n \in \mathbf{N} : n \text{ is a 3-digit number}\}$

$B = \{9k + 2 : k \in \mathbf{N}\}$

$C = \{9k + \ell : k \in \mathbf{N}\}$ for some $\ell\ (0 \lt \ell \lt 9)$

If the sum of all the elements of the set $A \cap (B \cup C)$ is $274 \times 400$, then $\ell$ is equal to ......


**Answer:** 5 (± 0)

**Solution:**

$A = \{100, 101, \ldots\ldots, 999\}$

$B = \{101, 110, \ldots\ldots, 992\}$

$C = \{99 + \ell, 108 + \ell, \ldots\ldots, (990 + \ell)\}$

when $B \ne C$

$(B \cup C) = \{101, 110, \ldots\ldots 992, (99 + \ell), (108 + \ell), \ldots\ldots (990 + \ell)\}$

$A \cap (B \cup C) = (B \cup C) = \{101, 110, \ldots\ldots 992, (99 + \ell), (108 + \ell), \ldots\ldots (990 + \ell)\}$

sum of all elements of $A \cap (B \cup C) = 274 \times 400$

$\Rightarrow \frac{100}{2} \times [202 + 99 \times 9] + \frac{100}{2}[198 + 99 \times 9] + 100\ell = 274 \times 400$

$50 \times 400 + 100 \times 99 \times 9 + 100\ell = 274 \times 400$

$100 \times 99 \times 9 + 100\ell = 400\,(224)$

$100\ell = 100[224 \times 4 - 99 \times 9]$

$\ell = 896 - 891$

$\ell = 5$


---

## Q22 · Probability · OK · PDF page 11

Let $B_i\ (i = 1, 2, 3)$ be three independent events in a sample space. The probability that only $B_1$ occur is $\alpha$, only $B_2$ occur is $\beta$ and only $B_3$ occur is $\gamma$. Let $p$ be the probability that none of the events $B_i$ occurs and these 4 probability satisfy the equations $(\alpha - 2\beta)p = \alpha\beta$ and $(\beta - 3\gamma)p = 2\beta\gamma$ (All the probabilities are assumed to lie in the interval $(0, 1)$). Then $\frac{P(B_1)}{P(B_3)}$ is equal to .........


**Answer:** 6 (± 0)

**Solution:**

Let $P(B_1) = P_1,\ P(B_2) = P_2,\ P(B_3) = P_3$

Given that $P(B_1 \text{ only}) = P(B_1 \cap B_2' \cap B_3')$

$\alpha = P_1(1 - P_2)(1 - P_3)$ ...........(1)

$P(B_2 \text{ only}) = \beta = P_2(1 - P_1)(1 - P_3)$ ...........(2)

$P(B_3 \text{ only}) = \gamma = P_3(1 - P_1)(1 - P_2)$ ...........(3)

$(1 - P_1)(1 - P_2)(1 - P_3) = P$ ...........(4)

$(\alpha - 2\beta)P = \alpha\beta$ ...........(5)

$(\beta - 3\gamma)P = 2\beta\gamma$ ...........(6)

put the value of $\alpha$ and $\beta$ in equation (5)

$[P_1(1 - P_2)(1 - P_3) - 2P_2(1 - P_1)(1 - P_3)](1 - P_1)(1 - P_2)(1 - P_3) = P_1P_2(1 - P_1)(1 - P_2)(1 - P_3)^2$

$P_1 - P_1P_2 - 2P_2 + 2P_1P_2 = P_1P_2$

$\frac{P_1}{P_2} = 2$ ...................(7)

Put the value of $\beta$ and $\gamma$ in equation (6)

$[P_2(1 - P_1)(1 - P_3) - 3P_3(1 - P_1)(1 - P_2)](1 - P_1)(1 - P_2)(1 - P_3) = 2P_2P_3(1 - P_1)^2(1 - P_2)(1 - P_3)$

$P_2 - P_2P_3 - 3P_3 + 3P_2P_3 = 2P_2P_3$

$\frac{P_2}{P_3} = 3$ ...................(8)

from equation (7) and (8)

$\frac{P_1}{P_3} = 6$


---

## Q23 · Inverse Trigonometric Functions · OK · PDF page 12

$\lim_{n \to \infty} \tan\left\{\sum_{r=1}^{n} \tan^{-1}\left(\frac{1}{1 + r + r^2}\right)\right\}$ is equal to ......


**Answer:** 1 (± 0)

**Solution:**

$\sum_{r=1}^{n} \tan^{-1}\left(\frac{1}{1 + r + r^2}\right) = \sum_{r=1}^{n} (\tan^{-1}(r + 1) - \tan^{-1}r)$

$= \tan^{-1}(n + 1) - \tan^{-1}1$

so $\tan\left(\sum_{r=1}^{n} \tan^{-1}\left(\frac{1}{1 + r + r^2}\right)\right) = \frac{n}{1 + (n + 1)}$

$\lim_{n \to \infty} \tan\left[\sum_{r=1}^{n} \tan^{-1}\left(\frac{1}{1 + r + r^2}\right)\right] = \frac{1}{1}$


---

## Q24 · Vector Algebra · OK · PDF page 12

Let three vectors $\vec{a}, \vec{b}$ and $\vec{c}$ be such that $\vec{c}$ is coplanar with $\vec{a}$ and $\vec{b},\ \vec{a} \cdot \vec{c} = 7$ and $\vec{b}$ is perpendicular to $\vec{c}$, where $\vec{a} = -\hat{i} + \hat{j} + \hat{k}$ and $\vec{b} = 2\hat{i} + \hat{k}$ then the value of $2|\vec{a} + \vec{b} + \vec{c}|^2$ is ........


**Answer:** 75 (± 0)

**Solution:**

$\vec{c} = \lambda\vec{a} + \mu\vec{b}$

$\vec{c} = (2\mu - \lambda)\hat{i} + \lambda\hat{j} + (\mu + \lambda)\hat{k}$

$\vec{a} \cdot \vec{c} = 7$

$-(2\mu - \lambda) + \lambda + (\mu + \lambda) = 7$

$3\lambda - \mu = 7$ ................(1)

$\vec{b} \cdot \vec{c} = 0$

$2(2\mu - \lambda) + (\mu + \lambda) = 0$

$5\mu - \lambda = 0$ .................(2)

after solving equation (1) and (2)

we get $\lambda = \frac{5}{2}$ and $\mu = \frac{1}{2}$

hence $\vec{c} = \left(-\frac{3}{2}\right)\hat{i} + \frac{5}{2}\hat{j} + 3\hat{k}$

$\vec{a} + \vec{b} + \vec{c} = -\frac{1}{2}\hat{i} + \frac{7}{2}\hat{j} + 5\hat{k}$

$2(\vec{a} + \vec{b} + \vec{c})^2 = 2\left(\frac{-\hat{i}}{2} + \frac{7}{2}\hat{j} + 5\hat{k}\right)^2$

$2\left(\frac{1}{4} + \frac{49}{4} + 25\right) = 75$


---

## Q25 · Matrices · OK · PDF page 13

Let $P = \begin{bmatrix} 3 & -1 & -2 \\ 2 & 0 & \alpha \\ 3 & -5 & 0 \end{bmatrix}$, where $\alpha \in \mathbf{R}$. Suppose $Q = [q_{ij}]$ is a matrix satisfying $PQ = kI_3$ for some non-zero $k \in \mathbf{R}$. If $q_{23} = -\frac{k}{8}$ and $|Q| = \frac{k^2}{2}$, then $\alpha^2 + k^2$ is equal to ........


**Answer:** 17 (± 0)

**Solution:**

As $PQ = kI \Rightarrow Q = kP^{-1}I$

Now $Q = \frac{k}{|P|}(\text{adj}\,P)I$

$|P| = 20 + 12\alpha$

$Q = \frac{k}{(20 + 12\alpha)}\begin{bmatrix} - & - & - \\ - & - & (-3\alpha - 4) \\ - & - & - \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$

$\because q_{23} = -\frac{k}{8} \Rightarrow \frac{K}{(20 + 12\alpha)}(-3\alpha - 4) = -\frac{K}{8}$

$\Rightarrow 2(3\alpha + 4) = 5 + 3\alpha \Rightarrow 3\alpha = -3$

$\Rightarrow \alpha = -1$

$|Q| = \frac{K^3|I|}{|P|} \Rightarrow \frac{K^2}{2} = \frac{K^3}{20 + 12\alpha}$

$(20 + 12\alpha) = 2k$

$8 = 2k$

$K = 4$

$\alpha = -1,\ k = 4$ then $\alpha^2 + k^2 = 17$


---

## Q26 · Permutations and Combinations · OK · PDF page 13

Let $M$ be any $3 \times 3$ matrix with entries from the set $\{0, 1, 2\}$. The maximum number of such matrices, for which the sum of diagonal elements of $M^TM$ is seven, is ..........


**Answer:** 540 (± 0)

**Solution:**

Let $M = \begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}$

$M^TM = \begin{bmatrix} a & d & g \\ b & e & h \\ c & f & i \end{bmatrix}\begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}$

$M^TM = \begin{bmatrix} a^2 + d^2 + g^2 & - & - \\ - & b^2 + e^2 + h^2 & - \\ - & - & c^2 + f^2 + i^2 \end{bmatrix}$

$a^2 + b^2 + c^2 + d^2 + e^2 + f^2 + g^2 + h^2 + i^2 = 7$

<strong>Case - I</strong>

5 time 0

3 times 1

1 time 2

$= \frac{9!}{5!\,3!\,1!} = 504$

<strong>Case - II</strong>

2 times 0

7 times 1

0 times 2

$\frac{9!}{2!\,7!\,0!} = 36$

Total = 504 + 36 = 540


---

## Q27 · Application of Derivatives · OK · PDF page 14

The minimum value of $\alpha$ for which the equation $\frac{4}{\sin x} + \frac{1}{1 - \sin x} = \alpha$ has at least one. solution in $\left(0, \frac{\pi}{2}\right)$ is ..........


**Answer:** 9 (± 0)

**Solution:**

Let $f(x) = \frac{4}{\sin x} + \frac{1}{1 - \sin x}$

$f'(x) = -4\operatorname{cosec}x\cot x + \frac{\cos x}{(1 - \sin x)^2} = 0$

$\frac{4\cos x}{\sin^2 x} = \frac{\cos x}{(1 - \sin x)^2}$  $(\cos x \ne 0)$

$\Rightarrow 2(1 - \sin x) = \pm\sin x$

$\Rightarrow \sin x = \frac{2}{3}$ or $\sin x = 2$

so $\alpha = \frac{4}{2/3} + \frac{1}{1 - \frac{2}{3}} = 6 + 3 = 9$


---

## Q28 · Integrals · OK · PDF page 14

If $\int_{-a}^{a} (|x| + |x - 2|)\,dx = 22$, $(a \gt 2)$ and $[x]$ denotes the greatest integer $\le x$, then $\int_{-a}^{a} (x + [x])\,dx$ is equal to ..........................


**Answer:** 3 (± 0)

**Solution:**

$2\int_0^a x\,dx + \int_{-a}^{2} -(x - 2)\,dx + \int_2^a (x - 2)\,dx = 22$

$a^2 - \left(\frac{x^2}{2}\right)_{-a}^{2} + (2x)_{-a}^{2} + \left(\frac{x^2}{2}\right)_2^a - (2x)_2^a = 22$

$a^2 - 2 + \frac{a^2}{2} + 4 + 2a + \frac{a^2}{2} - 2 - 2a + 4 = 22$

$2a^2 = 18 \Rightarrow a = 3$

$\int_3^{-3} [x]\,dx = -\int_{-3}^{3} [x]\,dx$

$= -\left(\int_{-3}^{-2} -3\,dx + \int_{-2}^{-1} -2\,dx + \int_{-1}^{0} -1\,dx + \int_0^1 0\,dx + \int_1^2 1\,dx + \int_2^3 2\,dx\right) = -(-3 - 2 - 1 + 1 + 2) = 3$


---

## Q29 · Conic Sections · OK · PDF page 15

If one of the diameters of the circle $x^2 + y^2 - 2x - 6y + 6 = 0$ is a chord of another circle 'C', whose center is at $(2, 1)$, then its radius is .........


**Answer:** 3 (± 0)

**Solution:**

<img src="images/jeemain-2021-02-24-s1-mat-q29/1.png" alt="two intersecting circles: the circle S with centre (1, 3) and radius 2, and the circle C with centre (2, 1) and radius r; a diameter AB of S, drawn as a vertical line through (1, 3), is a chord of C, and r is the segment from (2, 1) to the end A">

radius of $S = \sqrt{1 + 9 - 6} = 2$

$r^2 = 4 + 5 = 9 \Rightarrow r = 3$


---

## Q30 · Complex Numbers and Quadratic Equations · OK · PDF page 15

If the least and the largest real values of $\alpha$, for which the equation $z + \alpha|z - 1| + 2i = 0$ ($z \in \mathbf{C}$ and $i = \sqrt{-1}$) has a solution, are $p$ and $q$ respectively ; then $4(p^2 + q^2)$ is equal to .........


**Answer:** 10 (± 0)

**Solution:**

$z + \alpha|z - 1| + 2i = 0$

put $z = x + iy$

$x + iy + \alpha|x + iy - 1| + 2i = 0$

$x + \alpha\sqrt{(x - 1)^2 + y^2} + i(y + 2) = 0 + i0$

$y + 2 = 0$ and $x + \alpha\sqrt{(x - 1)^2 + y^2} = 0$

$y = -2$ and $\alpha^2 = \frac{x^2}{x^2 - 2x + 5}$

$\alpha^2x^2 - 2x\alpha^2 + 5\alpha^2 = x^2$

$(1 - \alpha^2)x^2 + 2x\alpha^2 - 5\alpha^2 = 0$ ..............(1)

$D \ge 0$ and $\alpha^2 = t$

$4t^2 + 20t(1 - t) \ge 0$

$16t^2 - 20t \le 0$

$4t(4t - 5) \le 0$

$t \in \left[0, \frac{5}{4}\right]$

$\alpha \in \left(\frac{-\sqrt{5}}{2}, \frac{\sqrt{5}}{2}\right)$

$p = \frac{-\sqrt{5}}{2}$ and $q = \frac{\sqrt{5}}{2}$

$4(p^2 + q^2) = 4\left(\frac{5}{4} + \frac{5}{4}\right) = 10$
