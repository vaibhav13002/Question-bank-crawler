# 7 Apr 2025 Shift 1 · Maths

25 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-04-07-s1/resonance_Mathematics.pdf`


---

## Q1 · Conic Sections · OK · PDF page 2

If for $\theta \in \left[-\frac{\pi}{3}, 0\right]$, the points $(x, y) = \left(3\tan\left(\theta + \frac{\pi}{3}\right), 2\tan\left(\theta + \frac{\pi}{3}\right)\right)$ lie on $xy + \alpha x + \beta y + \gamma = 0$, then $\alpha^2 + \beta^2 + \gamma^2$ is equal to :

- **(A)** 80
- **(B)** 75 ✅
- **(C)** 72
- **(D)** 96

**Answer:** B

**Solution:**

$x = 3\left(\frac{\tan\theta + \sqrt{3}}{1 - \sqrt{3}\tan\theta}\right) \Rightarrow \tan\theta = \frac{x - 3\sqrt{3}}{3 + \sqrt{3}x}$ ...(1)

$y = 2\left(\frac{\tan\theta + \frac{1}{\sqrt{3}}}{1 - \frac{1}{\sqrt{3}}\tan\theta}\right) \Rightarrow 2\left(\frac{x - 3\sqrt{3}}{\sqrt{3} + x} + 1\right) = y\left(\sqrt{3} - \frac{x - 3\sqrt{3}}{\sqrt{3}(\sqrt{3} + x)}\right)$

$\Rightarrow xy - 2\sqrt{3}x + 3\sqrt{3}y - 6 = 0$

$\Rightarrow \alpha = -2\sqrt{3}, \beta = 3\sqrt{3}, \gamma = -6$

So $\sum \gamma^2 = 12 + 27 + 36 = 75$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

Let the set of all values of $p \in \mathbb{R}$, for which both the roots of the equation $x^2 - (p + 2)x + (2p + 9) = 0$ are negative real numbers, be the interval $(\alpha, \beta]$. Then $\beta - 2\alpha$ is equal to

- **(A)** 9
- **(B)** 0
- **(C)** 20
- **(D)** 5 ✅

**Answer:** D

**Solution:**

(i) $D \ge 0 \Rightarrow (p + 2)^2 - 4(2p + 9) \ge 0 \Rightarrow (p - 8)(p + 4) \ge 0 \Rightarrow p \le -4$ or $p \ge 8$.

(ii) Sum $= p + 2 \lt 0 \Rightarrow p \lt -2$

(iii) Product $\gt 0 \Rightarrow 2p + 9 \gt 0 \Rightarrow p \gt -\frac{9}{2}$

<img src="images/jeemain-2025-04-07-s1-mat-q2/1.png" alt="Number lines showing the intervals of p from the three conditions">

$p \in \left(-\frac{9}{2}, -4\right]$

So, $\beta - 2\alpha = -4 + 9 = 5$.


---

## Q3 · Application of Integrals · OK · PDF page 2

If the area of the region bounded by the curves $y = 4 - \frac{x^2}{4}$ and $y = \frac{x - 4}{2}$ is equal to $\alpha$, then $6\alpha$ equals

- **(A)** 250 ✅
- **(B)** 210
- **(C)** 240
- **(D)** 220

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-04-07-s1-mat-q3/1.png" alt="Parabola y = 4 - x^2/4 and the line y = (x - 4)/2 meeting at (-6, -5) and (4, 0)">

$\alpha = \text{Area} = \int_{-6}^{4}\left\lbrace\left(4 - \frac{x^2}{4}\right) - \left(\frac{x - 4}{2}\right)\right\rbrace dx \Rightarrow 6\alpha = 250$


---

## Q4 · Permutations and Combinations · OK · PDF page 3

From a group of 7 batsmen and 6 bowlers, 10 players are to be chosen for a team, which should include atleast 4 batsmen and atleast 4 bowlers. One batsman and one bowler who are captain and vice-captain respectively of the team should be included. Then the total number of ways such a selection can be made, is

- **(A)** 145
- **(B)** 135
- **(C)** 165
- **(D)** 155 ✅

**Answer:** D

**Solution:**

7 Batsmen, 6 Bowlers

No. of ways $= {}^6C_5 \cdot {}^5C_3 + {}^6C_4 \cdot {}^5C_4 + {}^6C_3 \cdot {}^5C_5$

$= 6 \times 10 + 15 \times 5 + 20 \times 1$

$= 155$


---

## Q5 · Sequences and Series · OK · PDF page 3

Let $x_1, x_2, x_3, x_4$ be in a geometric progression. If 2, 7, 9, 5 are subtracted respectively from $x_1, x_2, x_3, x_4$, then the resulting numbers are in an arithmetic progression. Then the value of $\frac{1}{24}(x_1 x_2 x_3 x_4)$ is :

- **(A)** 216 ✅
- **(B)** 18
- **(C)** 72
- **(D)** 36

**Answer:** A

**Solution:**

Let $x_1 = a, x_2 = ar, x_3 = ar^2, x_4 = ar^3$

$a - 2, ar - 7, ar^2 - 9, ar^3 - 5 \rightarrow$ A.P.

$2(ar - 7) = a - 2 + ar^2 - 9 \Rightarrow ar^2 - 2ar + a = -14 + 11$ ...(1)

$2(ar^2 - 9) = ar - 7 + ar^3 - 5 \Rightarrow ar^3 - 2ar^2 + ar = -18 + 12$ ...(2)

$(2)/(1) = \frac{r^3 - 2r^2 + r}{r^2 - 2r + 1} = \frac{-6}{-3} \Rightarrow r = 2$ & $a = -3$

So $\frac{1}{24}x_1x_2x_3x_4 = \frac{1}{24} \times a^4 \cdot r^6 = \frac{1}{24} \times 81 \times 64 = 216$


---

## Q6 · Integrals · OK · PDF page 3

The integral $\int_0^{\pi} \frac{(x + 3)\sin x}{1 + 3\cos^2 x}\,dx$ is equal to

- **(A)** $\frac{\pi}{\sqrt{3}}(\pi + 1)$
- **(B)** $\frac{\pi}{2\sqrt{3}}(\pi + 4)$
- **(C)** $\frac{\pi}{\sqrt{3}}(\pi + 2)$
- **(D)** $\frac{\pi}{3\sqrt{3}}(\pi + 6)$ ✅

**Answer:** D

**Solution:**

$I = \int_0^{\pi} \frac{(x + 3)\sin x}{1 + 3\cos^2 x}\,dx$ ...(1)

$I = \int_0^{\pi} \frac{(\pi - x + 3)\sin x}{1 + 3\cos^2 x}\,dx$ ...(2)

put $\cos x = t$, $-\sin x\,dx = dt$

(1) + (2) $\Rightarrow 2I = \int_0^{\pi} \frac{(\pi + 6)\sin x}{1 + 3\cos^2 x}\,dx$

$\Rightarrow 2I = -\int_1^{-1} \frac{(\pi + 6)\,dt}{1 + 3t^2}$

$\Rightarrow I = \frac{\pi}{3\sqrt{3}}(\pi + 6)$


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 4

Among the statements

(S1) : The set $\left\lbrace z \in \mathbb{C} - \lbrace -i\rbrace : |z| = 1\right.$ and $\frac{z - i}{z + i}$ is purely real$\left.\right\rbrace$ contains exactly two elements, and

(S2) : The set $\left\lbrace z \in \mathbb{C} - \lbrace -1\rbrace : |z| = 1\right.$ and $\frac{z - 1}{z + 1}$ is purely imaginary$\left.\right\rbrace$ contains infinitely many elements.

- **(A)** Only (S2) is correct ✅
- **(B)** Only (S1) is correct
- **(C)** Both are correct
- **(D)** Both are incorrect

**Answer:** A

**Solution:**

S1 : $\frac{z - i}{z + i} = \frac{\bar{z} + i}{\bar{z} - i}$

$\Rightarrow z + \bar{z} = 0$. So S1 is false

S2 : $\frac{z - 1}{z + 1} + \frac{\bar{z} - 1}{\bar{z} + 1} = 0$

$\Rightarrow \frac{z - 1}{z + 1} + \frac{\frac{1}{z} - 1}{\frac{1}{z} + 1} = 0 \Rightarrow \frac{z - 1}{z + 1} + \frac{1 - z}{1 + z} = 0$

$\Rightarrow 0 = 0$. So S2 is correct.


---

## Q8 · Conic Sections · OK · PDF page 4

Let P be the parabola, whose focus is $(-2, 1)$ and directrix is $2x + y + 2 = 0$. Then the sum of the ordinates of the points on P, whose abscissa is $-2$, is

- **(A)** $\frac{1}{4}$
- **(B)** $\frac{3}{2}$ ✅
- **(C)** $\frac{3}{4}$
- **(D)** $\frac{5}{2}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2025-04-07-s1-mat-q8/1.png" alt="Parabola with focus S(-2, 1), directrix 2x + y + 2 = 0 and a point P(-2, y) on it">

$PS = PM$

$\sqrt{0^2 + (y - 1)^2} = \frac{|-4 + y + 2|}{\sqrt{4 + 1}}$

$5(y - 1)^2 = (y - 2)^2$

$5y^2 + 5 - 10y = y^2 + 4 - 4y$

$4y^2 - 6y + 1 = 0$

Sum $= \frac{6}{4} = \frac{3}{2}$


---

## Q9 · Differential Equations · OK · PDF page 4

Let $y = y(x)$ be the solution curve of the differential equation $x(x^2 + e^x)\,dx + (e^x(x - 2)y - y^3)\,dx = 0$, $x \gt 0$, passing through the point $(1, 0)$. Then $y(2)$ is equal to

- **(A)** $\frac{2}{2 - e^2}$
- **(B)** $\frac{4}{4 + e^2}$ ✅
- **(C)** $\frac{4}{4 - e^2}$
- **(D)** $\frac{2}{2 + e^2}$

**Answer:** B

**Solution:**

$\frac{dy}{dx} + \frac{e^x(x - 2)}{x(x^2 + e^x)} \cdot y = \frac{x^2}{x^2 + e^x}$

I.F. $= e^{\int \frac{e^x(x - 2)}{x(x^2 + e^x)}dx} = e^{\int \frac{e^x\left(\frac{1}{x^2} - \frac{2}{x^3}\right)}{1 + \frac{e^x}{x^2}}dx}$

$= e^{\ln\left(1 + \frac{e^x}{x^2}\right)} = 1 + \frac{e^x}{x^2} = \frac{x^2 + e^x}{x^2}$

So $y\left(1 + \frac{e^x}{x^2}\right) = \int \frac{x^2}{x^2 + e^x} \cdot \frac{x^2 + e^x}{x^2}\,dx$

$\Rightarrow y\left(1 + \frac{e^x}{x^2}\right) = x + C$

$(1, 0) \Rightarrow 0 = 1 + C \Rightarrow C = -1$

So $y = \frac{x - 1}{1 + \frac{e^x}{x^2}}$

$y(2) = \frac{1}{1 + \frac{e^2}{4}} = \frac{4}{4 + e^2}$


---

## Q10 · Straight Lines · OK · PDF page 5

Let ABC be the triangle such that the equations of lines AB and AC be $3y - x = 2$ and $x + y = 2$, respectively, and the points B and C lie on x-axis. If P is the orthocentre of the triangle ABC, then the area of the triangle PBC is equal to

- **(A)** 6 ✅
- **(B)** 8
- **(C)** 10
- **(D)** 4

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-04-07-s1-mat-q10/1.png" alt="Triangle ABC with A(1, 1), B(-2, 0), C(2, 0) and orthocentre H(1, a)">

$\frac{\alpha - 0}{1 - (-2)} \times (-1) = -1 \Rightarrow \alpha = 3$. So $H(1, 3)$

Area of triangle $BHC = \frac{1}{2} \times 4 \times 3 = 6$


---

## Q11 · Statistics · OK · PDF page 5

The mean and standard deviation of 100 observations are 40 and 5.1, respectively. By mistake one observation is taken as 50 instead of 40. If the correct mean and the correct standard deviation are $\mu$ and $\sigma$ respectively, then $10(\mu + \sigma)$ is equal to

- **(A)** 451
- **(B)** 447
- **(C)** 445
- **(D)** 449 ✅

**Answer:** D

**Solution:**

$\mu = \frac{100 \times 40 - 50 + 40}{100} = 39.9$

$(5.1)^2 = \frac{\sum x_i^2}{100} - (\bar{x})^2$

$\sum x_i^2 = 100 \times 40^2 + 100 \times (5.1)^2 = 162601$

$\sigma^2 = \frac{\sum x_i^2 - 50^2 + 40^2}{100} - \mu^2 = 25$

$10(\mu + \sigma) = 10(39.9 + 5) = 449$


---

## Q12 · Binomial Theorem · OK · PDF page 6

The remainder when $\left((64)^{(64)}\right)^{(64)}$ is divided by 7 is equal to

- **(A)** 1 ✅
- **(B)** 4
- **(C)** 3
- **(D)** 6

**Answer:** A

**Solution:**

$\left\lbrace(64)^{(64)}\right\rbrace^{64} = (64)^{64^2} = 64^n$

$= (1 + 63)^n = 1 + 63I$

So remainder $= 1$


---

## Q13 · Three Dimensional Geometry · OK · PDF page 6

Let the line L pass through $(1, 1, 1)$ and intersect the lines $\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 1}{4}$ and $\frac{x - 3}{1} = \frac{y - 4}{2} = \frac{z}{1}$. Then, which of the following points lies on the line L ?

- **(A)** $(4, 22, 7)$
- **(B)** $(5, 4, 3)$
- **(C)** $(7, 15, 13)$ ✅
- **(D)** $(10, -29, -50)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-04-07-s1-mat-q13/1.png" alt="Line L through P(1, 1, 1) meeting the two given lines at B and C">

DRs of PB = DRs of PC

$\Rightarrow \frac{2\lambda}{\mu + 2} = \frac{3\lambda - 2}{2\mu + 3} = \frac{4\lambda}{\mu - 1}$

$\mu - 1 = 2\mu + 4 \Rightarrow \mu = -5$

DRs of BC $\Rightarrow 3, 7, 6$

L : $\frac{x - 1}{3} = \frac{y - 1}{7} = \frac{z - 1}{6}$

$(7, 15, 13)$ satisfies so 3<sup>rd</sup> option is correct.


---

## Q14 · Vector Algebra · OK · PDF page 6

Let the angle $\theta$, $0 \lt \theta \lt \frac{\pi}{2}$ between two unit vectors $\hat{a}$ and $\hat{b}$ be $\sin^{-1}\left(\frac{\sqrt{65}}{9}\right)$. If the vector $\vec{c} = 3\hat{a} + 6\hat{b} + 9(\hat{a} \times \hat{b})$, then the value of $9(\vec{c} \cdot \hat{a}) - 3(\vec{c} \cdot \hat{b})$ is

- **(A)** 31
- **(B)** 27
- **(C)** 29 ✅
- **(D)** 24

**Answer:** C

**Solution:**

$\vec{c} = 3\hat{a} + 6\hat{b} + 9(\hat{a} \times \hat{b})$

$\sin^{-1}\left(\frac{\sqrt{65}}{9}\right) = \theta \Rightarrow \cos\theta = \frac{4}{9}$

$9(\vec{c} \cdot \hat{a}) - 3(\vec{c} \cdot \hat{b}) = 9(3|\hat{a}|^2 + 6\hat{a} \cdot \hat{b}) - 3(3\hat{a} \cdot \hat{b} + 6|\hat{b}|^2)$

$= 9\left(3 + \frac{6 \cdot 4}{9}\right) - 3\left(\frac{3 \cdot 4}{9} + 6\right)$

$= 9 \times \frac{51}{9} - 3 \times \frac{22}{3} = 29$


---

## Q15 · Application of Derivatives · OK · PDF page 6

Let $x = -1$ and $x = 2$ be the critical points of the function $f(x) = x^3 + ax^2 + b\log_e|x| + 1$, $x \ne 0$. Let m and M respectively be the absolute minimum and the absolute maximum values of f in the interval $\left[-2, -\frac{1}{2}\right]$. Then $|M + m|$ is equal to (Take $\log_e 2 = 0.7$):

- **(A)** 19.8
- **(B)** 20.9
- **(C)** 21.1 ✅
- **(D)** 22.1

**Answer:** C

**Solution:**

$f'(x) = 3x^2 + 2ax + \frac{b}{x}$

$f'(-1) = 3 - 2a - b = 0$

and $f'(2) = 12 + 4a + \frac{b}{2} = 0 \Rightarrow 24 + 4(3 - b) + b = 0$

$36 = 3b \Rightarrow b = 12$

$2a = 3 - 12 = -9 \Rightarrow a = -\frac{9}{2}$

$f'(x) = 3x^2 - 9x + \frac{12}{x} = \frac{3x^3 - 9x^2 + 12}{x}$

$= \frac{3}{x}(x^3 - 3x^2 + 4) = \frac{3}{x}(x + 1)(x - 2)(x - 2)$

$f'(x) = \frac{3}{x}(x + 1)(x - 2)^2$

<img src="images/jeemain-2025-04-07-s1-mat-q15/1.png" alt="Sign scheme of f'(x) on the interval from -2 to -1/2">

$f(-1) = -1 - \frac{9}{2} \times 1 + 12 \times 0 + 1 = -\frac{9}{2}$ $\rightarrow$ Max

$f(-2) = -8 - \frac{9}{2} \times 4 + 12\ln 2 + 1 = -7 - 18 + 12\ln 2 = -25 + 12\ln 2$ $\rightarrow$ Min.

$|M + m| = \left|-\frac{9}{2} - 25 + 12\ln 2\right| = \frac{59 - 24\ln 2}{2}$


---

## Q16 · Conic Sections · OK · PDF page 6

Let $C_1$ be the circle in the third quadrant of radius 3, that touches both coordinate axes. Let $C_2$ be the circle with centre $(1, 3)$ that touches $C_1$ externally at the point $(\alpha, \beta)$. If $(\alpha - \beta)^2 = \frac{m}{n}$, $\gcd(m, n) = 1$, then $m + n$ is equal to

- **(A)** 31
- **(B)** 13
- **(C)** 9
- **(D)** 22 ✅

**Answer:** D

**Solution:**

$PB = \sqrt{16 + 36} = \sqrt{52} = 2\sqrt{13}$

<img src="images/jeemain-2025-04-07-s1-mat-q16/1.png" alt="Circle C1 with centre A(-3, 3) and circle C2 with centre B(1, 3) touching externally at P">

$\alpha = \frac{3 - 3(2\sqrt{13} - 3)}{2\sqrt{13}}$, $\beta = \frac{9 - 3(2\sqrt{13} - 3)}{2\sqrt{13}}$

$(\beta - \alpha)^2 = \frac{36}{4 \times 13} = \frac{9}{13} = \frac{m}{n}$

So $m + n = 22$


---

## Q17 · Limits and Derivatives · OK · PDF page 8

$\lim_{x \to 0^+} \frac{\tan\left(5(x)^{\frac{1}{3}}\right)\log_e(1 + 3x^2)}{\left(\tan^{-1}3\sqrt{x}\right)^2\left(e^{5(x)^{\frac{4}{3}}} - 1\right)}$ is equal to

- **(A)** $\frac{1}{3}$ ✅
- **(B)** $\frac{5}{3}$
- **(C)** $\frac{1}{15}$
- **(D)** 1

**Answer:** A

**Solution:**

$\lim_{x \to 0^+} \frac{5x^{1/3} \cdot 3x^2}{\left(3\sqrt{x}\right)^2 \cdot 5x^{4/3}} = \lim_{x \to 0^+} \frac{1}{3} \cdot \frac{x^{7/3}}{x^{7/3}} = \frac{1}{3}$


---

## Q18 · Determinants · OK · PDF page 8

Let A be a $3 \times 3$ matrix such that $|\text{adj}(\text{adj}(\text{adj}A))| = 81$. If $S = \left\lbrace n \in \mathbb{Z} : \left(|\text{adj}(\text{adj}A)|\right)^{\frac{(n-1)^2}{2}} = |A|^{(3n^2 - 5n - 4)}\right\rbrace$, then $\sum_{n \in S} \left|A^{(n^2 + n)}\right|$ is equal to

- **(A)** 732 ✅
- **(B)** 750
- **(C)** 820
- **(D)** 866

**Answer:** A

**Solution:**

$|\text{adj}(\text{adj}(\text{adj}(A)))| = |\text{adj}A|^4 = 81 \Rightarrow |A|^8 = 81 \Rightarrow |A| = \sqrt{3}$

Now $\left(|A|^4\right)^{\frac{(n-1)^2}{2}} = |A|^{3n^2 - 5n - 4}$

$\Rightarrow 2(n - 1)^2 = 3n^2 - 5n - 4$

$\Rightarrow n = 3, -2$

$\sum_{n \in S} |A|^{n^2 + n} = |A|^{12} + |A|^2 = 3^6 + 3 = 732$


---

## Q19 · Three Dimensional Geometry · OK · PDF page 8

If the shortest distance between the lines $\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}$ and $\frac{x}{1} = \frac{y}{\alpha} = \frac{z - 5}{1}$ is $\frac{5}{\sqrt{6}}$, then the sum of all possible values of $\alpha$ is

- **(A)** $-\frac{3}{2}$
- **(B)** $\frac{3}{2}$
- **(C)** -3 ✅
- **(D)** 3

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-04-07-s1-mat-q19/1.png" alt="Two lines: through A(1, 2, 3) with direction 2, 3, 4 and through B(0, 0, 5) with direction 1, a, 1">

$(2\hat{i} + 3\hat{j} + 4\hat{k}) \times (\hat{i} + \alpha\hat{j} + \hat{k}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 4 \\ 1 & \alpha & 1 \end{vmatrix} = \hat{i}(3 - 4\alpha) - \hat{j}(-2) + \hat{k}(2\alpha - 3)$

S.D. $= \left|\frac{(\hat{i} + 2\hat{j} - 2\hat{k}) \cdot \left((3 - 4\alpha)\hat{i} + 2\hat{j} + (2\alpha - 3)\hat{k}\right)}{\left|(3 - 4\alpha)\hat{i} + 2\hat{j} + (2\alpha - 3)\hat{k}\right|}\right| = \frac{5}{\sqrt{6}}$

$\Rightarrow 116\alpha^2 + 348\alpha - 164 = 0$

$\Rightarrow \alpha_1 + \alpha_2 = \frac{-348}{116} = -3$


---

## Q20 · Determinants · OK · PDF page 9

Let the system of equations :

$2x + 3y + 5z = 9$,

$7x + 3y - 2z = 8$,

$12x + 3y - (4 + \lambda)z = 16 - \mu$,

have infinitely many solutions. Then the radius of the circle centred at $(\lambda, \mu)$ and touching the line $4x = 3y$ is

- **(A)** 7
- **(B)** $\frac{17}{5}$
- **(C)** $\frac{7}{5}$ ✅
- **(D)** $\frac{21}{5}$

**Answer:** C

**Solution:**

$D = \begin{vmatrix} 2 & 3 & 5 \\ 7 & 3 & -2 \\ 12 & 3 & -(\lambda + 4) \end{vmatrix} = 0 \Rightarrow \lambda = 5$

Now $D_x = \begin{vmatrix} 9 & 3 & 5 \\ 8 & 3 & -2 \\ 16 - \mu & 3 & -9 \end{vmatrix} = 0 \Rightarrow \mu = 9$

So centre of circle $(5, 9)$

So $r = \frac{|20 - 27|}{\sqrt{4^2 + 3^2}} = \frac{7}{5}$


---

## Q21 · Permutations and Combinations · OK · PDF page 9

For $n \ge 2$, let $S_n$ denote the set of all subsets of $\lbrace 1, 2, \ldots, n\rbrace$ with <b>no</b> two consecutive numbers. For example $\lbrace 1, 3, 5\rbrace \in S_6$, but $\lbrace 1, 2, 4\rbrace \notin S_6$. Then $n(S_5)$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 13 (± 0)

**Solution:**

$n(S_n)$ with r elements such that no two of them are consecutive $= {}^{n-r+1}C_r$

$n(S_5) = \sum_{r=0}^{3} {}^{6-r}C_r = {}^6C_0 + {}^5C_1 + {}^4C_2 + {}^3C_3$

$= 1 + 5 + 6 + 1 = 13$


---

## Q22 · Conic Sections · OK · PDF page 9

Consider the hyperbola $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ having one of its focus at $P(-3, 0)$. If the latus rectum through its other focus subtends a right angle at P and $a^2b^2 = \alpha\sqrt{2} - \beta$, $\alpha, \beta \in \mathbb{N}$, then $\alpha + \beta$ is \_\_\_\_\_\_\_\_.


**Answer:** 1944 (± 0)

**Solution:**

<img src="images/jeemain-2025-04-07-s1-mat-q22/1.png" alt="Hyperbola with foci P(-3, 0) and P'(3, 0); the latus rectum AB through P' subtends a right angle at P">

$2ae = \frac{AB}{2} \Rightarrow 4 \times 3 = \frac{2b^2}{a}$

$b^2 = 6a$ also $a^2 + b^2 = 9 \Rightarrow a^2 + 6a - 9 = 0$

$\Rightarrow a = -3\left(1 \pm \sqrt{2}\right)$

$a^2b^2 = a^2 \cdot 6a = 6a^3 = 6\left(135\sqrt{2} - 189\right)$

$\Rightarrow \alpha + \beta = 810 + 1134 = 1944$


---

## Q23 · Relations and Functions · NEEDS_REVIEW · PDF page 10

The number of relations on the set $A = \lbrace 1, 2, 3\rbrace$, containing at most 6 elements including $(1, 2)$, which are reflexive and transitive but not symmetric, is \_\_\_\_\_\_\_\_.


**Answer:** 5 (± 0)

> ⚠️ Resonance prints both: Reso answer 6 and NTA answer 5. NTA's answer (5) is used; Resonance's own working gives 6.

**Solution:**

$A = \lbrace 1, 2, 3\rbrace \Rightarrow n(A \times A) = 9$

first $(1, 1), (2, 2), (3, 3), (1, 2)$ must $\in R$

Remaining elements $(1, 3), (2, 1), (2, 3), (3, 1), (3, 2)$

C - I : R contains exactly 4 elements = 1

C - II : R contains exactly 5 elements = 2, $(1, 3)$ or $(3, 2)$

C - III : R contains exactly 6 elements = 3 ways. $((2, 3), (1, 3))$ or $((1, 3), (3, 2))$ or $((3, 1), (3, 2))$

Ans : 6


---

## Q24 · Matrices · OK · PDF page 10

The number of singular matrices of order 2, whose elements are from the set $\lbrace 2, 3, 6, 9\rbrace$, is \_\_\_\_\_\_\_\_.


**Answer:** 36 (± 0)

**Solution:**

$\left|\begin{bmatrix} a & b \\ c & d \end{bmatrix}\right| = 0 \Rightarrow ad = bc$

<table><tr><th>Case</th><th>ad</th><th>bc</th><th>Ways</th></tr><tr><td>C-I</td><td>4</td><td>4</td><td>1</td></tr><tr><td></td><td>9</td><td>9</td><td>1</td></tr><tr><td></td><td>36</td><td>36</td><td>1</td></tr><tr><td></td><td>81</td><td>81</td><td>1</td></tr><tr><td>C-II</td><td>6</td><td>6</td><td>4</td></tr><tr><td></td><td>12</td><td>12</td><td>4</td></tr><tr><td></td><td>18</td><td>18</td><td>4 + 4 + 4 + 4 = 16</td></tr><tr><td></td><td>27</td><td>27</td><td>4</td></tr><tr><td></td><td>54</td><td>54</td><td>4</td></tr></table>

For $ad = bc = 18$:

<table><tr><th>a</th><th>d</th><th>b</th><th>c</th><th>Ways</th></tr><tr><td>2</td><td>9</td><td>2</td><td>9</td><td>4</td></tr><tr><td>2</td><td>9</td><td>3</td><td>6</td><td>4</td></tr><tr><td>3</td><td>6</td><td>2</td><td>9</td><td>4</td></tr><tr><td>3</td><td>6</td><td>3</td><td>6</td><td>4</td></tr></table>

$= 4 + 8 \times 4 = 36$


---

## Q25 · Continuity and Differentiability · OK · PDF page 10

The number of points of discontinuity of the function $f(x) = \left[\frac{x^2}{2}\right] - [\sqrt{x}]$, $x \in [0, 4]$, where $[\cdot]$ denotes the greatest integer function, is \_\_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

$0 \le x^2 \le 16 \Rightarrow 0 \le \frac{x^2}{2} \le 8$

$x^2 = 0, 2, 4, 6, 8, 10, 12, 14, 16$

$x = 0, \sqrt{2}, 2, \sqrt{6}, 2\sqrt{2}, \sqrt{10}, 2\sqrt{3}, \sqrt{14}, 4$

$\frac{x^2}{2} = 0, 1, 2, 3, 4, 5, 6, 7, 8 \rightarrow$ 8 points.

$0 \le \sqrt{x} \le 2$

$\sqrt{x} = 0, 1, 2 \rightarrow$ 2 points. $x = 0, 1, 4$

$f(4) = 8 - 2 = 6$

$f(4^-) = 7 - 1 = 6$

Total points $= 8 + 2 - 2 = 8$ points.
