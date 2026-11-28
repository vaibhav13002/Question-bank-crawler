# 31 Jan 2024 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-01-31-s2/careerpoint_que_1733316096.pdf`


---

## Q61 · Limits and Derivatives · OK · PDF page 18

Let $f : \mathbb{R} \rightarrow (0, \infty)$ be strictly increasing function such that $\lim\limits_{x \to \infty} \frac{f(7x)}{f(x)} = 1$. Then, the value of $\lim\limits_{x \to \infty} \left[\frac{f(5x)}{f(x)} - 1\right]$ is equal to

- **(A)** 0 ✅
- **(B)** 7/5
- **(C)** 1
- **(D)** 4

**Answer:** A

**Solution:**

$f(x) \le f(5x) \le f(7x), \ \forall x \gt 0$

<img src="images/jeemain-2024-01-31-s2-mat-q61/1.png" alt="Graph of an increasing function f with points x, 5x, 7x marked on the x-axis">

$1 \le \frac{f(5x)}{f(x)} \le \frac{f(7x)}{f(x)}$

$1 \le \lim\limits_{x \to \infty} \frac{f(5x)}{f(x)} \le \lim\limits_{x \to \infty} \frac{f(7x)}{f(x)} = 1$

As $x \to \infty$, $\frac{f(5x)}{f(x)} \to 1^+$

$\lim\limits_{x \to \infty} \left[\frac{f(5x)}{f(x)} - 1\right] = 0$


---

## Q62 · Permutations and Combinations · OK · PDF page 19

If for some m, n: ${}^6C_m + 2\left({}^6C_{m+1}\right) + {}^6C_{m+2} \gt {}^8C_3$ and ${}^{n-1}P_3 : {}^nP_4 = 1 : 8$, then ${}^nP_{m+1} + {}^{n+1}C_m$ is equal to

- **(A)** 376
- **(B)** 372 ✅
- **(C)** 384
- **(D)** 380

**Answer:** B

**Solution:**

${}^6C_m + 2\left({}^6C_{m+1}\right) + {}^6C_{m+2} \gt {}^8C_3$

${}^6C_m + {}^6C_{m+1} + {}^6C_{m+1} + {}^6C_{m+2} \gt {}^8C_3$

${}^7C_{m+1} + {}^7C_{m+2} \gt {}^8C_3$

${}^8C_{m+2} \gt {}^8C_3$

$\Rightarrow m = 2$

Now, $\frac{{}^{n-1}P_3}{{}^nP_4} = \frac{1}{8} \Rightarrow \frac{1}{n} = \frac{1}{8} \Rightarrow n = 8$

Now, ${}^nP_{m+1} + {}^{n+1}C_m = {}^8P_3 + {}^9C_2 = \frac{8!}{5!} + \frac{9!}{2!7!} = 336 + 36 = 372$


---

## Q63 · Relations and Functions · OK · PDF page 19

If the function $f : (-\infty, -1] \rightarrow (a, b]$ defined by $f(x) = e^{x^3 - 3x + 1}$ is one-one and onto, then the distance of the point $P(2b + 4, a + 2)$ from the line $x + e^{-3}y = 4$ is

- **(A)** $\sqrt{1 + e^6}$
- **(B)** $3\sqrt{1 + e^6}$
- **(C)** $2\sqrt{1 + e^6}$ ✅
- **(D)** $4\sqrt{1 + e^6}$

**Answer:** C

**Solution:**

$f(x) = e^{x^3 - 3x + 1}$

$f'(x) = e^{x^3 - 3x + 1}(3x^2 - 3) = 3e^{x^3 - 3x + 1}(x - 1)(x + 1)$

For $x \in (-\infty, -1]$, $f'(x) \ge 0$

$\therefore$ f(x) is increasing function

$\therefore a = e^{-\infty} = 0 = f(-\infty)$

$b = e^{-1 + 3 + 1} = e^3 = f(-1)$

$\therefore P(2e^3 + 4, 2)$

$d = \frac{2e^3 + 4 + 2e^{-3} - 4}{\sqrt{1 + e^{-6}}}$

<img src="images/jeemain-2024-01-31-s2-mat-q63/1.png" alt="Perpendicular of length d from P to the line x + e^-3 y - 4 = 0">

$d = \frac{2\left(\frac{e^6 + 1}{e^3}\right)}{\frac{\sqrt{e^6 + 1}}{e^3}} \Rightarrow d = 2\sqrt{1 + e^6}$


---

## Q64 · Sequences and Series · OK · PDF page 20

Let 2<sup>nd</sup>, 8<sup>th</sup> and 44<sup>th</sup> terms of a non-constant A.P. be respectively the 1<sup>st</sup>, 2<sup>nd</sup> and 3<sup>rd</sup> terms of a G.P. If the first term of the A.P. is 1, then the sum of its first 20 terms is equal to

- **(A)** 990
- **(B)** 960
- **(C)** 980
- **(D)** 970 ✅

**Answer:** D

**Solution:**

$a + d, a + 7d, a + 43d$ are 1<sup>st</sup>, 2<sup>nd</sup>, 3<sup>rd</sup> terms of a G.P.

$\frac{a + 7d}{a + d} = \frac{a + 43d}{a + 7d}$

$\Rightarrow (a + 7d)^2 = (a + 43d)(a + d)$

$\Rightarrow a^2 + 49d^2 + 14ad = a^2 + 44ad + 43d^2$

$\Rightarrow 6d^2 = 30ad$

$\Rightarrow d = 0, 5$

But $d \ne 0$

$\Rightarrow d = 5, a = 1$

$S_{20} = \frac{20}{2}[2 + 19 \times 5] = 10(95 + 2) = 970$


---

## Q65 · Matrices · OK · PDF page 20

Let A be a 3 × 3 real matrix such that $A\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} = 2\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}$, $A\begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix} = 4\begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix}$, $A\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} = 2\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}$

Then, the system $(A - 3I)\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}$ has

- **(A)** No solution
- **(B)** Exactly two solutions
- **(C)** Infinitely many solutions
- **(D)** Unique solution ✅

**Answer:** D

> ⚠️ Solution corrected: source took x3 + z3 = 0 and got A with x3 = -2, z3 = 2; from A(1,0,1) = (2,0,2) it is x3 + z3 = 2, so x3 = -1, z3 = 3 and the solution is (-3, -2, -1); answer unchanged.

**Solution:**

Let $A = \begin{pmatrix} x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \\ x_3 & y_3 & z_3 \end{pmatrix}$

Given $A\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 \\ 0 \\ 2 \end{pmatrix}$ ......(1)

$\Rightarrow \begin{pmatrix} x_1 + z_1 \\ x_2 + z_2 \\ x_3 + z_3 \end{pmatrix} = \begin{pmatrix} 2 \\ 0 \\ 2 \end{pmatrix}$

$\therefore x_1 + z_1 = 2$ ...(2), $x_2 + z_2 = 0$ ...(3), $x_3 + z_3 = 2$ ...(4)

Similarly, from $A\begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix} = \begin{pmatrix} -4 \\ 0 \\ 4 \end{pmatrix}$

$\Rightarrow -x_1 + z_1 = -4$ ...(5), $-x_2 + z_2 = 0$ ...(6), $-x_3 + z_3 = 4$ ...(7)

Similarly, from $A\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 0 \\ 2 \\ 0 \end{pmatrix}$

$\Rightarrow y_1 = 0, y_2 = 2, y_3 = 0$

From (2), (3), (4), (5), (6) and (7)

$x_1 = 3, x_2 = 0, x_3 = -1$

$z_1 = -1, z_2 = 0, z_3 = 3$

$\therefore A = \begin{pmatrix} 3 & 0 & -1 \\ 0 & 2 & 0 \\ -1 & 0 & 3 \end{pmatrix}$

Now, $(A - 3I)\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & -1 \\ 0 & -1 & 0 \\ -1 & 0 & 0 \end{pmatrix}\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}$

$\Rightarrow z = -1, y = -2$ and $x = -3$

(Unique solution)


---

## Q66 · Conic Sections · OK · PDF page 21

Let P be a parabola with vertex (2, 3) and directrix $2x + y = 6$. Let an ellipse $E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1, a \gt b$, of eccentricity $\frac{1}{\sqrt{2}}$ pass through the focus of the parabola P. Then, the square of the length of the latus rectum of E, is

- **(A)** $\frac{347}{8}$
- **(B)** $\frac{512}{25}$
- **(C)** $\frac{385}{8}$
- **(D)** $\frac{656}{25}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-01-31-s2-mat-q66/1.png" alt="Parabola P with vertex (2, 3), directrix 2x + y = 6 with foot z (8/5, 14/5), and focus F (alpha, beta)">

Let z be the foot of perpendicular from vertex (2, 3) to the directrix.

$\therefore \frac{x - 2}{2} = \frac{y - 3}{1} = -\frac{(4 + 3 - 6)}{5}$

$\therefore z = \left(\frac{8}{5}, \frac{14}{5}\right)$

$\because$ (2, 3) is the mid-point of z and focus F.

$\therefore (\alpha, \beta) \equiv \left(\frac{12}{5}, \frac{16}{5}\right)$

$\because$ Eccentricity of ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ where $a \gt b$ is $\frac{1}{\sqrt{2}}$

$\therefore b^2 = \frac{a^2}{2}$

$\therefore \frac{144}{25a^2} + \frac{256}{25 \times \frac{a^2}{2}} = 1$

$\Rightarrow a^2 = \frac{656}{25} \Rightarrow a = \frac{\sqrt{656}}{5}$

Square of length of latus rectum of E $= 4\left(\frac{b^2}{a}\right)^2 = 4 \cdot \frac{a^2}{4} = \frac{656}{25}$


---

## Q67 · Three Dimensional Geometry · OK · PDF page 22

The shortest distance between lines $L_1$ and $L_2$, where $L_1 : \frac{x - 1}{2} = \frac{y + 1}{-3} = \frac{z + 4}{2}$ and $L_2$ is the line, passing through the points A(–4, 4, 3), B(–1, 6, 3) and perpendicular to the line $\frac{x - 3}{-2} = \frac{y}{3} = \frac{z - 1}{1}$, is

- **(A)** $\frac{141}{\sqrt{221}}$ ✅
- **(B)** $\frac{24}{\sqrt{117}}$
- **(C)** $\frac{121}{\sqrt{221}}$
- **(D)** $\frac{42}{\sqrt{117}}$

**Answer:** A

**Solution:**

$L_1 : \frac{x - 1}{2} = \frac{y + 1}{-3} = \frac{z + 4}{2}$

$L_2$ is line passing through A(–4, 4, 3) & B(–1, 6, 3)

$\therefore$ Equation of line $L_2 : \frac{x + 4}{3} = \frac{y - 4}{2} = \frac{z - 3}{0}$

$\therefore$ Which is perpendicular to $\frac{x - 3}{-2} = \frac{y}{3} = \frac{z - 1}{1}$

$\therefore$ Distance between $L_1$ and $L_2$ is : $\frac{\begin{vmatrix} -5 & 5 & 7 \\ 2 & -3 & 2 \\ 3 & 2 & 0 \end{vmatrix}}{\sqrt{(0 - 4)^2 + (0 - 6)^2 + (4 + 9)^2}} = \frac{20 + 30 + 91}{\sqrt{16 + 36 + 169}} = \frac{141}{\sqrt{221}}$


---

## Q68 · Application of Integrals · OK · PDF page 23

The area of the region enclosed by the parabolas $y = 4x - x^2$ and $3y = (x - 4)^2$ is equal to

- **(A)** $\frac{14}{3}$
- **(B)** $\frac{32}{9}$
- **(C)** 4
- **(D)** 6 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-01-31-s2-mat-q68/1.png" alt="Region between y = 4x - x^2 and 3y = (x - 4)^2 shaded between (1, 3) and (4, 0)">

Area $= \left|\int_1^4 \left[(4x - x^2) - \frac{(x - 4)^2}{3}\right] dx\right|$

Area $= \left|\left[\frac{4x^2}{2} - \frac{x^3}{3} - \frac{(x - 4)^3}{9}\right]_1^4\right|$

$= \left|\left(32 - \frac{64}{3}\right) - \left(2 - \frac{1}{3} + \frac{27}{9}\right)\right|$

$= \left|32 - \frac{64}{3} - 5 + \frac{1}{3}\right|$

$= |27 - 21| = 6$


---

## Q69 · Permutations and Combinations · OK · PDF page 23

The number of ways in which 21 identical apples can be distributed among three children such that each child gets at least 2 apples, is

- **(A)** 406
- **(B)** 130
- **(C)** 136 ✅
- **(D)** 142

**Answer:** C

**Solution:**

After giving 2 apples to each child.

15 apples left now 15 apples can be distributed in ${}^{15+3-1}C_2 = {}^{17}C_2 = \frac{17 \times 16}{2} = 136$

$\therefore$ Option (3) is correct.


---

## Q70 · Straight Lines · OK · PDF page 24

Let a variable line passing through the centre of the circle $x^2 + y^2 - 16x - 4y = 0$, meet the positive coordinate axes at the points A and B. Then the minimum value of OA + OB, where O is the origin, is equal to

- **(A)** 12
- **(B)** 18 ✅
- **(C)** 20
- **(D)** 24

**Answer:** B

> ⚠️ Solution corrected: source wrote the circle as (x - 4)^2 + (y - 2)^2 = 20; it is (x - 8)^2 + (y - 2)^2 = 68 (centre (8, 2), as used in the rest of the solution).

**Solution:**

Given $x^2 + y^2 - 16x - 4y = 0$

$\Rightarrow (x - 8)^2 + (y - 2)^2 = 68$

As variable line passes through center of circle

$\therefore (y - 2) = m(x - 8)$

$\therefore$ X intercept $= \left(\frac{-2}{m} + 8\right)$

Y intercept $= (-8m + 2)$

$\therefore OA + OB = \frac{-2}{m} + 8 - 8m + 2$

$f'(m) = \frac{2}{m^2} - 8 = 0$

$\Rightarrow m^2 = \frac{1}{4}$

$\Rightarrow m = \frac{-1}{2}$

$\therefore f\left(\frac{-1}{2}\right) = 18$

Option (2) is correct


---

## Q71 · Statistics · OK · PDF page 24

Let the mean and the variance of 6 observations a, b, 68, 44, 48, 60 be 55 and 194, respectively. If a > b, then a + 3b is

- **(A)** 180 ✅
- **(B)** 210
- **(C)** 190
- **(D)** 200

**Answer:** A

**Solution:**

Mean $= 55 = \bar{X}$

$\frac{a + b + 68 + 44 + 48 + 60}{6} = 55$

$a + b + 220 = 330$

$a + b = 110$

$a \gt b$

Variance is 194

$\frac{\sum x_i^2}{n} - (\bar{X})^2 = 194$

$\frac{\sum x_i^2}{6} = 3219$

$\sum x_i^2 = 19314$

$a^2 + b^2 = 6850$

$a \gt b$

$a = 75, b = 35$

$a + 3b = 75 + 105 = 180$


---

## Q72 · Inverse Trigonometric Functions · OK · PDF page 24

If $a = \sin^{-1}(\sin(5))$ and $b = \cos^{-1}(\cos(5))$, then $a^2 + b^2$ is equal to

- **(A)** $4\pi^2 - 20\pi + 50$
- **(B)** 25
- **(C)** $4\pi^2 + 25$
- **(D)** $8\pi^2 - 40\pi + 50$ ✅

**Answer:** D

**Solution:**

$a = \sin^{-1}(\sin(5)) = 5 - 2\pi$

$b = \cos^{-1}(\cos(5)) = 2\pi - 5$

$a^2 + b^2 = (5 - 2\pi)^2 + (2\pi - 5)^2$

$= 25 + 4\pi^2 - 20\pi + 4\pi^2 + 25 - 20\pi$

$= 8\pi^2 - 40\pi + 50$


---

## Q73 · Three Dimensional Geometry · OK · PDF page 25

Let $(\alpha, \beta, \gamma)$ be the mirror image of the point (2, 3, 5) in the line $\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}$. Then $2\alpha + 3\beta + 4\gamma$ is equal to

- **(A)** 34
- **(B)** 31
- **(C)** 32
- **(D)** 33 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-01-31-s2-mat-q73/1.png" alt="Point A (2, 3, 5) and its image B (alpha, beta, gamma) on either side of the line">

Take $\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4} = \lambda$

$x = 2\lambda + 1, y = 3\lambda + 2, z = 4\lambda + 3$

$\overrightarrow{AB} = (\alpha - 2)\hat{i} + (\beta - 3)\hat{j} + (\gamma - 5)\hat{k}$

Now, $(\alpha - 2) \cdot 2 + (\beta - 3) \cdot 3 + (\gamma - 5) \cdot 4 = 0$

$\Rightarrow 2\alpha - 4 + 3\beta - 9 + 4\gamma - 20 = 0$

$\Rightarrow 2\alpha + 3\beta + 4\gamma = 33$


---

## Q74 · Probability · OK · PDF page 25

A coin is biased so that a head is twice as likely to occur as a tail. If the coin is tossed 3 times then the probability of getting two tails and one head is

- **(A)** $\frac{2}{9}$ ✅
- **(B)** $\frac{1}{9}$
- **(C)** $\frac{1}{27}$
- **(D)** $\frac{2}{27}$

**Answer:** A

**Solution:**

<strong>H:</strong> Getting a head on tossing the given coin

<strong>T:</strong> Getting a tail on tossing the given coin

$P(H) = \frac{2}{3}$

P(Getting two tails and a head on tossing the coin three times) $= 3\left(\frac{2}{3}\right)\left(\frac{1}{3}\right)^2 = \frac{2}{9}$


---

## Q75 · Integrals · OK · PDF page 25

Let $f, g : (0, \infty) \rightarrow \mathbb{R}$ be two functions defined by $f(x) = \int_{-x}^{x} \left(|t| - t^2\right)e^{-t^2} dt$ and $g(x) = \int_0^{x^2} t^{1/2} e^{-t} dt$. Then, the value of $9\left(f\left(\sqrt{\log_e 9}\right) + g\left(\sqrt{\log_e 9}\right)\right)$ is equal to

- **(A)** 10
- **(B)** 9
- **(C)** 6
- **(D)** 8 ✅

**Answer:** D

**Solution:**

$f(x) = 2\int_0^x (t - t^2)e^{-t^2} dt$

Put $t^2 = z \Rightarrow 2t\,dt = dz$

$f(x) = \int_0^{x^2} (1 - \sqrt{z})e^{-z} dz$

Switching back to t

$f(x) = \int_0^{x^2} (1 - \sqrt{t})e^{-t} dt$

And $g(x) = \int_0^{x^2} \sqrt{t}\,e^{-t} dt$

$h(x) = f(x) + g(x) = \int_0^{x^2} e^{-t} dt = 1 - e^{-x^2}$

$h\left(\sqrt{\log_e 9}\right) = 1 - e^{-\log_e 9} = 1 - \frac{1}{9} = \frac{8}{9}$

Required value $= 9 \times \frac{8}{9} = 8$


---

## Q76 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let $z_1$ and $z_2$ be two complex numbers such that $z_1 + z_2 = 5$ and $z_1^3 + z_2^3 = 20 + 15i$. Then $\left|z_1^4 + z_2^4\right|$ equals

- **(A)** 75 ✅
- **(B)** $25\sqrt{3}$
- **(C)** $15\sqrt{15}$
- **(D)** $30\sqrt{3}$

**Answer:** A

**Solution:**

$z_1 + z_2 = 5$

$z_1^3 + z_2^3 = 20 + 15i$

$z_1^3 + z_2^3 = (z_1 + z_2)^3 - 3z_1z_2(z_1 + z_2)$

$= 125 - 15z_1z_2 = 20 + 15i$

$\Rightarrow z_1z_2 = 7 - i$

$(z_1 + z_2)^2 = 25$

$\Rightarrow z_1^2 + z_2^2 = 25 - 2(7 - i) = 11 + 2i$

$\left(z_1^2 + z_2^2\right)^2 = z_1^4 + z_2^4 + 2z_1^2z_2^2 = 117 + 44i$

$\Rightarrow \left(z_1^4 + z_2^4\right) = 21 + 72i$

$\Rightarrow \left|z_1^4 + z_2^4\right| = 75$


---

## Q77 · Trigonometric Functions · OK · PDF page 26

The number of solutions, of the equation $e^{\sin x} - 2e^{-\sin x} = 2$, is

- **(A)** 0 ✅
- **(B)** 1
- **(C)** 2
- **(D)** More than 2

**Answer:** A

**Solution:**

$e^{\sin x} - 2e^{-\sin x} = 2$

Let $y = e^{\sin x}$, $e^{\sin x} \gt 0 \ \forall x \Rightarrow y \gt 0$

$\Rightarrow y - \frac{2}{y} = 2 \Rightarrow y^2 - 2y - 2 = 0 \Rightarrow (y - 1)^2 = 3$

$\Rightarrow y = \sqrt{3} + 1$

$\Rightarrow e^{\sin x} = \sqrt{3} + 1$

$\sin x = \ln(\sqrt{3} + 1) \gt 1$

$\Rightarrow$ No solution $\Rightarrow$ Number of solution is zero


---

## Q78 · Straight Lines · OK · PDF page 27

Let A(a, b), B(3, 4) and C(–6, –8) respectively denote the centroid, circumcentre and orthocenter of a triangle. Then, the distance of the point P(2a + 3, 7b + 5) from the line $2x + 3y - 4 = 0$ measured parallel to the line $x - 2y - 1 = 0$ is

- **(A)** $\frac{17\sqrt{5}}{7}$ ✅
- **(B)** $\frac{15\sqrt{5}}{7}$
- **(C)** $\frac{\sqrt{5}}{17}$
- **(D)** $\frac{17\sqrt{5}}{6}$

**Answer:** A

**Solution:**

Centroid divides orthocentre and circumcentre in 2 : 1.

<img src="images/jeemain-2024-01-31-s2-mat-q78/1.png" alt="C (-6, -8), A (a, b), B (3, 4) on a line with A dividing CB in ratio 2 : 1">

$a \equiv \frac{2(3) - 6}{3} = 0$

$b \equiv \frac{2(4) - 8}{3} = 0$

$\Rightarrow (a, b) \equiv (0, 0)$

$\Rightarrow P \equiv (3, 5)$

<img src="images/jeemain-2024-01-31-s2-mat-q78/2.png" alt="Line 2y - x = 7 of slope 1/2 through P meeting 2x + 3y - 4 = 0 at (-13/7, 18/7)">

$\Rightarrow (y - 5) = \frac{1}{2}(x - 3)$

$\Rightarrow 2y - 10 = x - 3$

$\Rightarrow 2y - x = 7$

$\Rightarrow \sqrt{\left(3 + \frac{13}{7}\right)^2 + \left(5 - \frac{18}{7}\right)^2} = \frac{\sqrt{34^2 + 17^2}}{7} = \frac{17\sqrt{5}}{7}$


---

## Q79 · Differential Equations · OK · PDF page 27

The temperature T(t) of a body at time t = 0 is 160°F and it decreases continuously as per the differential equation $\frac{dT}{dt} = -K(T - 80)$, where K is a positive constant. If T(15) = 120°F, then T(45) is equal to

- **(A)** 95°F
- **(B)** 90°F ✅
- **(C)** 80°F
- **(D)** 85°F

**Answer:** B

**Solution:**

$\frac{dT}{dt} = -K(T - 80)$

$\Rightarrow \frac{dT}{T - 80} = -K\,dt$

⇒ Integrating,

$\ln|T - 80| = -Kt + C$

at t = 0, T = 160°F

$\ln|80| = C$

$\Rightarrow \ln|T - 80| = -Kt + \ln 80$

$\Rightarrow \ln\left|\frac{T - 80}{80}\right| = -Kt$

$\Rightarrow \left|\frac{T - 80}{80}\right| = e^{-Kt}$

at T(15) = 120°F

$\Rightarrow \frac{40}{80} = e^{-K(15)} \Rightarrow \frac{1}{2} = e^{-15K}$

$\Rightarrow \frac{|T - 80|}{80} = e^{-45K} = (e^{-15K})^3 = \left(\frac{1}{2}\right)^3 = \frac{1}{8}$

$\Rightarrow |T - 80| = 10 \Rightarrow T = 90$°F


---

## Q80 · Continuity and Differentiability · OK · PDF page 28

Consider the function $f : (0, \infty) \rightarrow \mathbb{R}$ defined by $f(x) = e^{-|\log_e x|}$. If m and n be respectively the number of points at which f is <strong>not</strong> continuous and f is <strong>not</strong> differentiable, then m + n is

- **(A)** 1 ✅
- **(B)** 3
- **(C)** 2
- **(D)** 0

**Answer:** A

**Solution:**

$f(x) = e^{-|\log_e x|}, x \in (0, \infty)$

$f(x) = \begin{cases} e^{\ln x}, & x \in (0, 1) \\ e^{-\ln x}, & x \in [1, \infty) \end{cases}$

$\Rightarrow f(x) = \begin{cases} x, & x \in (0, 1) \\ 1/x, & x \in [1, \infty) \end{cases}$

<img src="images/jeemain-2024-01-31-s2-mat-q80/1.png" alt="Graph of f rising linearly to a corner at x = 1 then decreasing as 1/x">

f(x) is continuous for $\forall x \in \mathbb{R} \Rightarrow m = 0$ and f(x) is not differentiable at x = 1

$n \Rightarrow 1$

$m + n = 1$


---

## Q81 · Determinants · OK · PDF page 28

Let A be a 3 × 3 matrix and det(A) = 2. If $n = \det(\underbrace{\text{adj}(\text{adj}(\ldots(\text{adj}A))))}_{2024\text{-times}}$, then the remainder when n is divided by 9 is equal to \_\_\_\_\_\_\_\_.


**Answer:** 7 (± 0)

**Solution:**

$|A| = 2$

$n = |\underbrace{\text{adj}(\text{adj}\ldots(\text{adj}A))}_{2024\text{-times}}|$

$|\text{adj}A| = |A|^2$

$|\text{adj}(\text{adj}\ldots(\text{adj}A))| = |A|^{2^{2024}} = 2^{2^{2024}}$

$\because 2^{2024} = 4^{1012} = (3 + 1)^{1012} = 3k + 1$

where k is odd

$|\text{adj}(\text{adj}\ldots\text{adj}(A))| = 2^{3k + 1} = 2 \cdot 8^k$

$2(9 - 1)^k = 9m - 2 = 9P + 7$

$\Rightarrow$ Remainder = 7


---

## Q82 · Binomial Theorem · OK · PDF page 29

Let the coefficient of $x^r$ in the expansion of $(x + 3)^{n-1} + (x + 3)^{n-2}(x + 2) + (x + 3)^{n-3}(x + 2)^2 + \ldots + (x + 2)^{n-1}$ be $\alpha_r$. If $\sum\limits_{r=0}^{n} \alpha_r = \beta^n - \gamma^n$, $\beta, \gamma \in \mathbb{N}$, then the value of $\beta^2 + \gamma^2$ equals \_\_\_\_\_\_\_\_.


**Answer:** 25 (± 0)

**Solution:**

$(x + 3)^{n-1} \frac{\left[1 - \left(\frac{x + 2}{x + 3}\right)^n\right]}{\frac{1}{(x + 3)}}$

$= (x + 3)^n\left(1 - \left(\frac{x + 2}{x + 3}\right)^n\right)$

$= (x + 3)^n - (x + 2)^n$

Coefficient of $x^r = {}^nC_r 3^{n-r} - {}^nC_r 2^{n-r} = \alpha_r$

$\sum\limits_{r=0}^{n} \left({}^nC_r 3^{n-r} - {}^nC_r 2^{n-r}\right)$

$= \left({}^nC_0 3^n + {}^nC_1 3^{n-1} + \ldots + {}^nC_n\right) - \left({}^nC_0 2^n + {}^nC_1 2^{n-1} + \ldots + {}^nC_n\right)$

$= (3 + 1)^n - (2 + 1)^n$

$= 4^n - 3^n \equiv \beta^n - \gamma^n$

$\beta = 4, \gamma = 3$

$\beta^2 + \gamma^2 = 4^2 + 3^2 = 25$


---

## Q83 · Integrals · OK · PDF page 29

$\left|\frac{120}{\pi^3} \int_0^{\pi} \frac{x^2 \sin x \cos x}{\sin^4 x + \cos^4 x} dx\right|$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 15 (± 0)

**Solution:**

$I = \int_0^{\pi} \frac{x^2 \sin x \cos x}{\sin^4 x + \cos^4 x} dx$

$2I = \int_0^{\pi} \frac{\sin x \cos x}{\sin^4 x + \cos^4 x}\left(x^2 - (\pi - x)^2\right) dx$

$2I = \int_0^{\pi} \frac{\pi(2x - \pi)\sin x \cos x}{\sin^4 x + \cos^4 x} dx$

$\Rightarrow I = \pi \int_0^{\pi/2} \frac{(2x - \pi)\sin x \cos x}{\sin^4 x + \cos^4 x} dx$

$\Rightarrow I = \pi \int_0^{\pi/2} \frac{-2x \sin x \cos x}{\sin^4 x + \cos^4 x} dx$

$2I = -\pi^2 \int_0^{\pi/2} \frac{\sin x \cos x}{\sin^4 x + \cos^4 x} dx$

$I = \frac{-\pi^2}{2 \times 2} \int_0^{\pi/2} \frac{\sin 2x}{\sin^4 x + \cos^4 x} dx$

$I = \frac{-\pi^2}{4} \int_0^{\pi/2} \frac{2\tan x \sec^2 x}{\tan^4 x + 1} dx$

$I = \frac{-\pi^2}{4} \left[\tan^{-1}(\tan^2 x)\right]_0^{\pi/2}$

$\Rightarrow I = \frac{-\pi^3}{8}$

$\therefore \left|\frac{120}{\pi^3} I\right| = 15$


---

## Q84 · Differential Equations · OK · PDF page 30

Let y = y(x) be the solution of the differential equation $\sec^2 x\,dx + \left(e^{2y}\tan^2 x + \tan x\right)dy = 0$, $0 \lt x \lt \frac{\pi}{2}$, $y\left(\frac{\pi}{4}\right) = 0$. If $y\left(\frac{\pi}{6}\right) = \alpha$, then $e^{8\alpha}$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 9 (± 0)

**Solution:**

$\sec^2 x \frac{dx}{dy} + e^{2y}\tan^2 x + \tan x = 0$

Put $\tan x = t$

$\Rightarrow \sec^2 x \frac{dx}{dy} = \frac{dt}{dy}$

$\frac{dt}{dy} + e^{2y} \times t^2 + t = 0$

$\frac{1}{t^2}\frac{dt}{dy} + \frac{1}{t} = -e^{2y}$

Put $\frac{1}{t} = u$

$\frac{-1}{t^2}\frac{dt}{dy} = \frac{du}{dy}$

$-\frac{du}{dy} + u = -e^{2y}$

$\Rightarrow \frac{du}{dy} - u = e^{2y}$

IF $= e^{-y}$

$ue^{-y} = \int e^{-y}e^{2y} dy$

$\frac{1}{\tan x} \times e^{-y} = e^y + C$

$x = \frac{\pi}{4}, y = 0 \Rightarrow C = 0$

$x = \frac{\pi}{6}, y = \alpha$

$\sqrt{3}e^{-\alpha} = e^{\alpha} + 0$

$\Rightarrow e^{2\alpha} = \sqrt{3}$

$e^{8\alpha} = 9$


---

## Q85 · Relations and Functions · OK · PDF page 31

Let A = {1, 2, 3, ...., 100}. Let R be a relation on A defined by $(x, y) \in R$ if and only if $2x = 3y$. Let $R_1$ be a symmetric relation on A such that $R \subset R_1$ and the number of elements in $R_1$ is n. Then, the minimum value of n is \_\_\_\_\_\_\_\_.


**Answer:** 66 (± 0)

**Solution:**

$R_1 = \left\lbrace (3, 2), (6, 4), (9, 6), (12, 8) \ldots (99, 66) \right\rbrace$ and symmetric elements

$\Rightarrow 2 \times 33 = 66$

$\Rightarrow n(R_1) = 66$


---

## Q86 · Limits and Derivatives · OK · PDF page 31

If $\lim\limits_{x \to 0} \frac{ax^2e^x - b\log_e(1 + x) + cxe^{-x}}{x^2 \sin x} = 1$, then $16(a^2 + b^2 + c^2)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 81 (± 0)

**Solution:**

$\lim\limits_{x \to 0} \frac{ax^2e^x - b\log_e(1 + x) + cxe^{-x}}{x^2 \sin x} = 1$

$= \lim\limits_{x \to 0} \frac{ax^2e^x - b\log_e(1 + x) + cxe^{-x}}{x^3 \times \frac{\sin x}{x}}$

$= \lim\limits_{x \to 0} \frac{ax^2e^x - b\log_e(1 + x) + cxe^{-x}}{x^3 \times 1}$

$= \lim\limits_{x \to 0} \frac{ax^2\left(1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \ldots\right) - b\left(x - \frac{x^2}{2} + \frac{x^3}{3} - \ldots\right) + cx\left(1 - x + \frac{x^2}{2!} - \frac{x^3}{3!} + \ldots\right)}{x^3}$

$= \lim\limits_{x \to 0} \frac{(c - b)x + \left(\frac{b}{2} - c + a\right)x^2 + \left(a - \frac{b}{3} + \frac{c}{2}\right)x^3 + \ldots}{x^3} = 1$

$\Rightarrow c - b = 0$, $\frac{b}{2} - c + a = 0$ and $a - \frac{b}{3} + \frac{c}{2} = 1$

$\Rightarrow a = \frac{3}{4}, b = c = \frac{3}{2}$

$a^2 + b^2 + c^2 = \frac{9}{16} + \frac{9}{4} + \frac{9}{4} = \frac{81}{16}$


---

## Q87 · Three Dimensional Geometry · OK · PDF page 31

A line passes through A(4, –6, –2) and B(16, –2, 4). The point P(a, b, c), where a, b, c are non-negative integers, on the line AB lies at a distance of 21 units, from the point A. The distance between the points P(a, b, c) and Q(4, –12, 3) is equal to \_\_\_\_\_\_\_\_.


**Answer:** 22 (± 0)

**Solution:**

$\frac{x - 4}{12} = \frac{y + 6}{4} = \frac{z + 2}{6}$

$\frac{x - 4}{\frac{6}{7}} = \frac{y + 6}{\frac{2}{7}} = \frac{z + 2}{\frac{3}{7}} = 21$

$\left(21 \times \frac{6}{7} + 4, \frac{2}{7} \times 21 - 6, \frac{3}{7} \times 21 - 2\right)$

$\equiv (22, 0, 7) \equiv (a, b, c) : P$

$PQ = \sqrt{324 + 144 + 16} = 22$


---

## Q88 · Complex Numbers and Quadratic Equations · OK · PDF page 32

Let a, b, c be the lengths of three sides of a triangle satisfying the condition $(a^2 + b^2)x^2 - 2b(a + c)x + (b^2 + c^2) = 0$. If the set of all possible values of x is the interval $(\alpha, \beta)$, then $12(\alpha^2 + \beta^2)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 36 (± 0)

**Solution:**

$(a^2 + b^2)x^2 - 2b(a + c)x + (b^2 + c^2) = 0$

$\Rightarrow (a^2x^2 - 2abx + b^2) + (b^2x^2 - 2bcx + c^2) = 0$

$\Rightarrow (ax - b)^2 + (bx - c)^2 = 0$

$\Rightarrow ax - b = 0, bx - c = 0$

$\Rightarrow \frac{b}{a} = \frac{c}{b} \Rightarrow b^2 = ac$

Using triangular inequality

$a + b \gt c \Rightarrow a + ax \gt bx \Rightarrow a + ax \gt ax^2 \Rightarrow x^2 - x - 1 \lt 0$

$b + c \gt a \Rightarrow ax + bx \gt a \Rightarrow ax + ax^2 \gt a \Rightarrow x^2 + x - 1 \gt 0$

$c + a \gt b \Rightarrow bx + a \gt ax \Rightarrow ax^2 + a \gt ax \Rightarrow x^2 - x + 1 \gt 0$ (D < 0 ⇒ always true)

$\Rightarrow x^2 - x - 1 \lt 0$ and $x^2 + x - 1 \gt 0$

$\Rightarrow x \in \left(\frac{1 - \sqrt{5}}{2}, \frac{1 + \sqrt{5}}{2}\right)$ and $x \in \left(-\infty, \frac{-1 - \sqrt{5}}{2}\right) \cup \left(\frac{-1 + \sqrt{5}}{2}, \infty\right)$

$\Rightarrow x \in \left(\frac{\sqrt{5} - 1}{2}, \frac{\sqrt{5} + 1}{2}\right)$

$\Rightarrow \alpha^2 + \beta^2 = \left(\frac{\sqrt{5} - 1}{2}\right)^2 + \left(\frac{\sqrt{5} + 1}{2}\right)^2 = 3$

$\Rightarrow 12(\alpha^2 + \beta^2) = 36$


---

## Q89 · Straight Lines · OK · PDF page 32

Let A(–2, –1), B(1, 0), $C(\alpha, \beta)$ and $D(\gamma, \delta)$ be the vertices of a parallelogram ABCD. If the point C lies on $2x - y = 5$ and the point D lies on $3x - 2y = 6$, then the value of $|\alpha + \beta + \gamma + \delta|$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 32 (± 0)

**Solution:**

<img src="images/jeemain-2024-01-31-s2-mat-q89/1.png" alt="Parallelogram ABCD with A (-2, -1), B (1, 0), C (alpha, beta), D (gamma, delta) and its diagonals">

$(\alpha, \beta)$ lie on $2x - y = 5$ ...(i)

$(\gamma, \delta)$ lie on $3x - 2y = 6$ ...(ii)

Also, mid-point of diagonal coincide

$\Rightarrow \frac{1 + \gamma}{2} = \frac{\alpha - 2}{2} \Rightarrow \gamma = \alpha - 3$

$\Rightarrow \frac{0 + \delta}{2} = \frac{\beta - 1}{2} \Rightarrow \delta = \beta - 1$

$(\gamma, \delta)$ lie on (ii)

$\Rightarrow 3(\alpha - 3) - 2(\beta - 1) = 6$

$\Rightarrow 3\alpha - 2\beta = 13$

$2\alpha - \beta = 5$

$\Rightarrow \alpha = -3, \beta = -11$

$\Rightarrow \gamma = -6, \delta = -12$

$\Rightarrow |\alpha + \beta + \gamma + \delta| = 32$


---

## Q90 · Vector Algebra · OK · PDF page 33

Let $\vec{a} = 3\hat{i} + 2\hat{j} + \hat{k}$, $\vec{b} = 2\hat{i} - \hat{j} + 3\hat{k}$ and $\vec{c}$ be a vector such that $(\vec{a} + \vec{b}) \times \vec{c} = 2(\vec{a} \times \vec{b}) + 24\hat{j} - 6\hat{k}$ and $(\vec{a} - \vec{b} + \hat{i}) \cdot \vec{c} = -3$. Then $|\vec{c}|^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 38 (± 0)

**Solution:**

$(\vec{a} + \vec{b}) \times \vec{c} = 2(\vec{a} \times \vec{b}) + 24\hat{j} - 6\hat{k}$

$\Rightarrow (5\hat{i} + \hat{j} + 4\hat{k}) \times \vec{c} = 2(7\hat{i} - 7\hat{j} - 7\hat{k}) + 24\hat{j} - 6\hat{k}$

$\Rightarrow$ Let $\vec{c} = x\hat{i} + y\hat{j} + z\hat{k}$

$\Rightarrow \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 5 & 1 & 4 \\ x & y & z \end{vmatrix} = 14\hat{i} + 10\hat{j} - 20\hat{k}$

$\Rightarrow \hat{i}(z - 4y) - \hat{j}(5z - 4x) + \hat{k}(5y - x) = 14\hat{i} + 10\hat{j} - 20\hat{k}$

$\Rightarrow z - 4y = 14$

$4x - 5z = 10$

$5y - x = -20$

Also, $(\vec{a} - \vec{b} + \hat{i}) \cdot \vec{c} = -3$

$\Rightarrow (2\hat{i} + 3\hat{j} - 2\hat{k}) \cdot \vec{c} = -3$

$\Rightarrow 2x + 3y - 2z = -3$

$\Rightarrow x = 5, y = -3, z = 2$

$|\vec{c}| = \sqrt{5^2 + (-3)^2 + (2)^2} = \sqrt{38}$

$|\vec{c}|^2 = 38$
