# JEE Advanced 2019 Paper 1 · Maths

18 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2019/paper1/2019_1_English.pdf`


---

## Q1 · Complex Numbers and Quadratic Equations · OK · PDF page 20

Let S be the set of all complex numbers z satisfying $|z - 2 + i| \ge \sqrt{5}$. If the complex number $z_0$ is such that $\frac{1}{|z_0 - 1|}$ is the maximum of the set $\left\{\frac{1}{|z - 1|} : z \in S\right\}$, then the principal argument of $\frac{4 - z_0 - \bar{z}_0}{z_0 - \bar{z}_0 + 2i}$ is

- **(A)** $-\frac{\pi}{2}$ ✅
- **(B)** $\frac{\pi}{4}$
- **(C)** $\frac{\pi}{2}$
- **(D)** $\frac{3\pi}{4}$

**Answer:** A

**Solution:**

<img src="images/jeeadv-2019-p1-mat-q1/1.png" alt="a circle with centre C at 2 - i and the point P(z0) on it, on the line joining the centre to the point 1 on the real axis">

$|z - (2 - i)| \ge \sqrt{5}$

For $|z_0 - 1|$ to be minimum, $z_0 = x_0 + iy_0$ is at point P as shown in figure

$\arg\left(\dfrac{4 - (z_0 + \bar{z}_0)}{z_0 - \bar{z}_0 + 2i}\right) = \arg\left(\dfrac{4 - 2x_0}{2iy_0 + 2i}\right) = \arg\left(\dfrac{-i(2 - x_0)}{y_0 + 2}\right) = \arg(-i\lambda) = -\dfrac{\pi}{2}\quad (\because \lambda \gt 0)$


---

## Q2 · Matrices · OK · PDF page 20

Let $M = \begin{bmatrix} \sin^4\theta & -1 - \sin^2\theta \\ 1 + \cos^2\theta & \cos^4\theta \end{bmatrix} = \alpha I + \beta M^{-1}$

where $\alpha = \alpha(\theta)$ and $\beta = \beta(\theta)$ are real numbers and $I$ is the $2 \times 2$ identity matrix.

If $\alpha^*$ is the minimum of the set $\{\alpha(\theta) : \theta \in [0, 2\pi)\}$ and $\beta^*$ is the minimum of the set $\{\beta(\theta) : \theta \in [0, 2\pi)\}$

Then the value of $\alpha^* + \beta^*$ is

- **(A)** $-\frac{37}{16}$
- **(B)** $-\frac{31}{16}$
- **(C)** $-\frac{29}{16}$ ✅
- **(D)** $-\frac{17}{16}$

**Answer:** C

**Solution:**

$|M| = \sin^4\theta\cos^4\theta + (1 + \sin^2\theta)(1 + \cos^2\theta) = 2 + \sin^4\theta\cos^4\theta + \sin^2\theta\cos^2\theta$

$\begin{bmatrix} \sin^4\theta & -(1 + \sin^2\theta) \\ 1 + \cos^2\theta & \cos^4\theta \end{bmatrix} = \begin{bmatrix} \alpha & 0 \\ 0 & \alpha \end{bmatrix} + \beta \cdot \dfrac{1}{|M|}\begin{bmatrix} \cos^4\theta & 1 + \sin^2\theta \\ -1 - \cos^2\theta & \sin^4\theta \end{bmatrix}$

$\sin^4\theta = \dfrac{\alpha + \beta}{|M|}\cos^4\theta,\quad -1 - \sin^2\theta = \dfrac{\beta}{|M|}(1 + \sin^2\theta)$

$\beta = -|M|$

$\beta = -[\sin^4\theta\cos^4\theta + \sin^2\theta\cos^2\theta + 2] = -[t^2 + t + 2] \Rightarrow \beta_{\min} = -\dfrac{37}{16}$

$\alpha = \sin^4\theta + \cos^4\theta = 1 - 2\sin^2\theta\cos^2\theta = 1 - \dfrac{1}{2}(\sin^2 2\theta) \Rightarrow \alpha_{\min} = \dfrac{1}{2}$

$\alpha + \beta = -\dfrac{37}{16} + \dfrac{1}{2} = -\dfrac{37}{16} + \dfrac{8}{16} = -\dfrac{29}{16}$


---

## Q3 · Conic Sections · OK · PDF page 20

A line $y = mx + 1$ intersect the circle $(x - 3)^2 + (y + 2)^2 = 25$ at points P and Q. If the midpoint of the line segment PQ has x-coordinate $-\frac{3}{5}$, then which one of the following options is correct

- **(A)** $-3 \le m \lt -1$
- **(B)** $2 \le m \lt 4$ ✅
- **(C)** $4 \le m \lt 6$
- **(D)** $6 \le m \lt 8$

**Answer:** B

**Solution:**

<img src="images/jeeadv-2019-p1-mat-q3/1.png" alt="a circle with centre C(3, -2) and the line y = mx + 1 cutting it at P and Q, with R the midpoint of PQ and CR perpendicular to the line">

For point R, $x = -\frac{3}{5} \Rightarrow y = 1 - \frac{3m}{5}$, so $R\left(-\frac{3}{5},\ 1 - \frac{3m}{5}\right)$

slope of $CR = \dfrac{1 - \frac{3m}{5} + 2}{-\frac{3}{5} - 3} = -\dfrac{1}{m} \Rightarrow \dfrac{15 - 3m}{-3 - 15} = -\dfrac{1}{m}$

$15m - 3m^2 = 18$

$m^2 - 5m + 6 = 0$

$m = 2, 3$

$2 \le m \le 4$


---

## Q4 · Application of Integrals · OK · PDF page 21

The area of the region $\{(x, y) : xy \le 8,\ 1 \le y \le x^2\}$ is

- **(A)** $16\log_e 2 - \frac{14}{3}$ ✅
- **(B)** $8\log_e 2 - \frac{14}{3}$
- **(C)** $16\log_e 2 - 6$
- **(D)** $8\log_e 2 - \frac{7}{3}$

**Answer:** A

**Solution:**

$xy \le 8$

$1 \le y \le x^2$

$x^2 \cdot x = 8$

$x = 2$

<img src="images/jeeadv-2019-p1-mat-q4/1.png" alt="the region bounded by the curves y = x^2 and xy = 8 and the line y = 1, shaded between x = 1 and x = 8, with the intersection at x = 2, y = 4">

Required Area $= \displaystyle\int_1^4 \left(\frac{8}{y} - \sqrt{y}\right)dy = \left[8\ln y - \frac{y^{3/2}}{3/2}\right]_1^4 = 8\ln 4 - \frac{2}{3}\cdot 8 - 0 + \frac{2}{3} = 16\ln 2 - \frac{14}{3}$


---

## Q5 · Sequences and Series · OK · PDF page 22

Let $\alpha$ and $\beta$ be the roots of $x^2 - x - 1 = 0$, with $\alpha \gt \beta$. For all positive integers n, define

$a_n = \dfrac{\alpha^n - \beta^n}{\alpha - \beta},\quad n \ge 1$

$b_1 = 1$ and $b_n = a_{n-1} + a_{n+1},\quad n \ge 2$

Then which of the following options is/are correct ?

- **(A)** $a_1 + a_2 + a_3 + \cdots + a_n = a_{n+2} - 1$ for all $n \ge 1$ ✅
- **(B)** $\sum_{n=1}^{\infty}\dfrac{a_n}{10^n} = \dfrac{10}{89}$ ✅
- **(C)** $b_n = \alpha^n + \beta^n$ for all $n \ge 1$ ✅
- **(D)** $\sum_{n=1}^{\infty}\dfrac{b_n}{10^n} = \dfrac{8}{89}$

**Answer:** A, B, C

**Solution:**

Option (C): $b_n = a_{n+1} + a_{n-1} = \dfrac{\alpha^{n+1} - \beta^{n+1}}{\alpha - \beta} + \dfrac{\alpha^{n-1} - \beta^{n-1}}{\alpha - \beta} = \dfrac{\alpha^{n-1}(\alpha^2 + 1) - \beta^{n-1}(\beta^2 + 1)}{\alpha - \beta}$

$= \dfrac{\alpha^{n-1}(\alpha + 2) - \beta^{n-1}(\beta + 2)}{\alpha - \beta} = \dfrac{\alpha^{n-1}\left(\frac{5 + \sqrt{5}}{2}\right) - \beta^{n-1}\left(\frac{5 - \sqrt{5}}{2}\right)}{\alpha - \beta}$

$= \dfrac{\sqrt{5}\alpha^{n-1}\left(\frac{\sqrt{5} + 1}{2}\right) - \sqrt{5}\beta^{n-1}\left(\frac{\sqrt{5} - 1}{2}\right)}{\alpha - \beta} = \dfrac{\sqrt{5}(\alpha^n + \beta^n)}{\alpha - \beta} = \alpha^n + \beta^n\quad (\because \alpha - \beta = \sqrt{5})$

Option (D): $\displaystyle\sum_{n=1}^{\infty}\frac{b_n}{10^n} = \sum\left(\frac{\alpha}{10}\right)^n + \sum\left(\frac{\beta}{10}\right)^n = \frac{\frac{\alpha}{10}}{1 - \frac{\alpha}{10}} + \frac{\frac{\beta}{10}}{1 - \frac{\beta}{10}} = \frac{\alpha}{10 - \alpha} + \frac{\beta}{10 - \beta}$

$= \dfrac{10(\alpha + \beta) - 2\alpha\beta}{100 - 10(\alpha + \beta) + \alpha\beta} = \dfrac{10 + 2}{89} = \dfrac{12}{89}$

Option (B): $\displaystyle\sum_{n=1}^{\infty}\frac{a_n}{10^n} = \sum\frac{\alpha^n - \beta^n}{(\alpha - \beta)10^n} = \frac{1}{\alpha - \beta}\left(\frac{\frac{\alpha}{10}}{1 - \frac{\alpha}{10}} - \frac{\frac{\beta}{10}}{1 - \frac{\beta}{10}}\right) = \frac{1}{\alpha - \beta}\left(\frac{\alpha}{10 - \alpha} - \frac{\beta}{10 - \beta}\right)$

$= \dfrac{1}{\alpha - \beta}\cdot\dfrac{10(\alpha - \beta)}{100 - 10(\alpha + \beta) + \alpha\beta} = \dfrac{10}{89}$

Option (A): $a_1 + a_2 + \ldots + a_n = \sum a_i = \dfrac{\sum\alpha^i - \sum\beta^i}{\alpha - \beta} = \dfrac{\frac{\alpha(1 - \alpha^n)}{1 - \alpha} - \frac{\beta(1 - \beta^n)}{1 - \beta}}{\alpha - \beta}$

$= \dfrac{(\alpha + 1)(1 - \alpha^n) - (\beta + 1)(1 - \beta^n)}{(1 - \alpha)(1 - \beta)(\alpha - \beta)} = \dfrac{\alpha^2 - \alpha^{n+2} - \beta^2 + \beta^{n+2}}{(1 - \alpha)(1 - \beta)(\alpha - \beta)} = \dfrac{\sqrt{5} + \beta^{n+2} - \alpha^{n+2}}{\beta - \alpha} = -1 + a_{n+2}$


---

## Q6 · Matrices · OK · PDF page 23

Let $M = \begin{bmatrix} 0 & 1 & a \\ 1 & 2 & 3 \\ 3 & b & 1 \end{bmatrix}$ and $\mathrm{adj}\,M = \begin{bmatrix} -1 & 1 & -1 \\ 8 & -6 & 2 \\ -5 & 3 & -1 \end{bmatrix}$

where a and b are real numbers. Which of the following options is/are correct ?

- **(A)** $a + b = 3$ ✅
- **(B)** $(\mathrm{adj}\,M)^{-1} + \mathrm{adj}\,M^{-1} = -M$ ✅
- **(C)** $\det(\mathrm{adj}\,M^2) = 81$
- **(D)** If $M\begin{bmatrix} \alpha \\ \beta \\ \gamma \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$, then $\alpha - \beta + \gamma = 3$ ✅

**Answer:** A, B, D

**Solution:**

$M = \begin{bmatrix} 0 & 1 & a \\ 1 & 2 & 3 \\ 3 & b & 1 \end{bmatrix}$ and $\mathrm{adj}\,M = \begin{bmatrix} -1 & 1 & -1 \\ 8 & -6 & 2 \\ -5 & 3 & -1 \end{bmatrix}$

$(\mathrm{adj}\,M)_{11} = 2 - 3b,\ (\mathrm{adj}\,M)_{22} = -3a$

$\Rightarrow 2 - 3b = -1$

$\Rightarrow b = 1$ and $-3a = -6 \Rightarrow a = 2$

$|\mathrm{adj}\,M| = -1(6 - 6) - 1(-8 + 10) - 1(24 - 30) = 4$

$\det\{\mathrm{adj}(M^2)\} = |\det(\mathrm{adj}\,M)|^2 = 16$

Now $\begin{bmatrix} 0 & 1 & 2 \\ 1 & 2 & 3 \\ 3 & 1 & 1 \end{bmatrix}\begin{bmatrix} \alpha \\ \beta \\ \gamma \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} \Rightarrow \beta + 2\gamma = 1,\ \alpha + 2\beta + 3\gamma = 2,\ 3\alpha + \beta + \gamma = 3$

On solving $\alpha = 1,\ \beta = -1,\ \gamma = 1$ so $\alpha - \beta + \gamma = 3$

Now $(\mathrm{adj}\,M)^{-1} + \mathrm{adj}\,M^{-1} = 2(\mathrm{adj}\,M)^{-1} = \dfrac{2\,\mathrm{adj}(\mathrm{adj}\,M)}{|\mathrm{adj}\,M|} = \dfrac{1}{2}|M|^{3-2}M = -M$


---

## Q7 · Probability · OK · PDF page 23

There are three bags $B_1$, $B_2$ and $B_3$. The bag $B_1$ contains 5 red and 5 green balls. $B_2$ contains 3 red and 5 green balls and $B_3$ contains 5 red and 3 green balls. Bags $B_1$, $B_2$ and $B_3$ have probabilities 3/10, 3/10 and 4/10 respectively of being chosen. A bag is selected at random and a ball is chosen at random from the bag. Then which of the following options is/are correct ?

- **(A)** Probability that the chosen ball is green, given that the selected bag is $B_3$, equals $\frac{3}{8}$ ✅
- **(B)** Probability that the chosen ball is green equals $\frac{39}{80}$ ✅
- **(C)** Probability that the selected bag is $B_3$, given that the chosen ball is green, equals $\frac{5}{13}$
- **(D)** Probability that the selected bag is $B_3$ and the chosen ball is green equals $\frac{3}{10}$

**Answer:** A, B

**Solution:**

$\begin{array}{|l|c|c|c|} \hline & \text{Bag}_1 & \text{Bag}_2 & \text{Bag}_3 \\ \hline \text{Red Balls} & 5 & 3 & 5 \\ \hline \text{Green Balls} & 5 & 5 & 3 \\ \hline \text{Total} & 10 & 8 & 8 \\ \hline \end{array}$

Option (B): $P(\text{Ball is Green}) = P(B_1)P(G/B_1) + P(B_2)P(G/B_2) + P(B_3)P(G/B_3) = \dfrac{3}{10}\times\dfrac{5}{10} + \dfrac{3}{10}\times\dfrac{5}{8} + \dfrac{4}{10}\times\dfrac{3}{8} = \dfrac{39}{80}$

Option (A): $P(\text{Ball chosen is Green} / \text{Ball is from } 3^{rd} \text{ Bag}) = \dfrac{3}{8}$

Option (C): $P(\text{Ball is from } 3^{rd} \text{ Bag} / \text{Ball chosen is Green}) = \dfrac{P(B_3)P(G/B_3)}{P(B_1)P(G/B_1) + P(B_2)P(G/B_2) + P(B_3)P(G/B_3)}$

$P(B_1) = \dfrac{3}{10},\ P(B_2) = \dfrac{3}{10},\ P(B_3) = \dfrac{4}{10}$

$= \dfrac{\frac{4}{10}\times\frac{3}{8}}{\frac{3}{10}\times\frac{5}{10} + \frac{3}{10}\times\frac{5}{8} + \frac{4}{10}\times\frac{3}{8}} = \dfrac{4}{13}$


---

## Q8 · Trigonometric Functions · OK · PDF page 24

In a non-right-angled triangle $\triangle PQR$, let p, q, r denote the lengths of the sides opposite to the angles at P, Q, R respectively. The median from R meets the side PQ at S, the perpendicular from P meets the side QR at E, and RS and PE intersect at O. If $p = \sqrt{3}$, $q = 1$, and the radius of the circumcircle of the $\triangle PQR$ equals 1, then which of the following options is/are correct ?

- **(A)** Length of $RS = \frac{\sqrt{7}}{2}$ ✅
- **(B)** Area of $\triangle SOE = \frac{\sqrt{3}}{12}$
- **(C)** Length of $OE = \frac{1}{6}$ ✅
- **(D)** Radius of incircle of $\triangle PQR = \frac{\sqrt{3}}{2}(2 - \sqrt{3})$ ✅

**Answer:** A, C, D

**Solution:**

<img src="images/jeeadv-2019-p1-mat-q8/1.png" alt="triangle PQR with side QR = root 3 and PR = q = 1, S the midpoint of PQ (PS = SQ = r/2), E the foot of the perpendicular from P on QR and O the intersection of RS and PE">

$\dfrac{p}{\sin P} = \dfrac{q}{\sin Q} = 2(1) \Rightarrow \sin P = \dfrac{\sqrt{3}}{2},\ \sin Q = \dfrac{1}{2}$

$\Rightarrow \angle P = 60^\circ$ or $120^\circ$ and $\angle Q = 30^\circ$ or $150^\circ$

because $\angle P + \angle Q$ must be less than $180^\circ$ but not equal to $90^\circ$

$\angle P = 120^\circ$ and $\angle Q = 30^\circ$ and $\angle R = 30^\circ$; $\dfrac{r}{\sin R} = 2 \Rightarrow r = 1$

Now length of median $RS = \dfrac{1}{2}\sqrt{2p^2 + 2q^2 - r^2} = \dfrac{1}{2}\sqrt{6 + 2 - 1} = \dfrac{\sqrt{7}}{2}$, so option (A) is correct

Inradius $= \dfrac{2\Delta}{p + q + r} = \dfrac{\frac{2pqr}{4(1)}}{p + q + r} = \dfrac{1}{2}\left(\dfrac{1\times 1\times\sqrt{3}}{1 + 1 + \sqrt{3}}\right) = \dfrac{\sqrt{3}}{2}(2 - \sqrt{3})$, so option (D) is correct

$\dfrac{1}{2}\times\sqrt{3}\times PE = \dfrac{pqr}{4(1)}$ (equal area of $\Delta$) $\Rightarrow PE = \dfrac{1\times 1\times\sqrt{3}}{4}\times\dfrac{2}{\sqrt{3}} = \dfrac{1}{2}$

$OE = \dfrac{2(\text{Area of } \Delta OQR)}{QR} = \dfrac{2\times\frac{1}{3}\left(\frac{1}{2}\cdot 1\cdot\sqrt{3}\sin 30^\circ\right)}{\sqrt{3}} = \dfrac{1}{6}$


---

## Q9 · Conic Sections · OK · PDF page 24

Define the collections $\{E_1, E_2, E_3, \ldots\}$ of ellipses and $\{R_1, R_2, R_3, \ldots\}$ of rectangles as follows:

$E_1 : \dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$;

$R_1$ : rectangle of largest area with sides parallel to the axes, inscribed in $E_1$;

$E_n$ : ellipse $\dfrac{x^2}{a_n^2} + \dfrac{y^2}{b_n^2} = 1$ of largest area inscribed in $R_{n-1}$, $n \gt 1$;

$R_n$ : rectangle of largest area, with sides parallel to the axes, inscribed in $E_n$, $n \gt 1$.

Then which of the following options is/are correct ?

- **(A)** The eccentricities of $E_{18}$ and $E_{19}$ are NOT equal
- **(B)** $\sum_{n=1}^{N}(\text{area of } R_n) \lt 24$, for each positive integer N ✅
- **(C)** The length of latus rectum of $E_9$ is $\frac{1}{6}$ ✅
- **(D)** The distance of a focus from the centre in $E_9$ is $\frac{\sqrt{5}}{32}$

**Answer:** B, C

**Solution:**

<img src="images/jeeadv-2019-p1-mat-q9/1.png" alt="an ellipse with a dotted inscribed rectangle whose corner is the point (a cos theta, b sin theta)">

Area is maximum when $\theta = 45^\circ$

<img src="images/jeeadv-2019-p1-mat-q9/2.png" alt="a table of the semi-axes a and b: E1 has 3 and 2, E2 has 3 over root 2 and 2 over root 2, E3 has 3 over (root 2) squared and 2 over (root 2) squared, and E9 has 3 over (root 2) to the 8 and 2 over (root 2) to the 8">

$R_1 + R_2 + \ldots + R_m$: when $m \to \infty$, $\dfrac{2ab}{1 - \frac{1}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}}} = 4ab = 4 \cdot 3 \cdot 2 = 24$

Length of LR of ellipse $= \dfrac{2b^2}{a} = 2\cdot\dfrac{4\cdot 2^4}{2^8\cdot 3} = \dfrac{1}{6}$

distance between focus and centre of ellipse $= a_9 e_9 = \dfrac{3}{2^4}\cdot\dfrac{\sqrt{5}}{3} = \dfrac{\sqrt{5}}{16}$


---

## Q10 · Continuity and Differentiability · OK · PDF page 25

Let $f : R \to R$ be given by


$$
f(x) = \begin{cases} x^5 + 5x^4 + 10x^3 + 10x^2 + 3x + 1, & x \lt 0 \\ x^2 - x + 1, & 0 \le x \lt 1 \\ (2/3)x^3 - 4x^2 + 7x - (8/3), & 1 \le x \lt 3 \\ (x - 2)\ln(x - 2) - x + (10/3), & x \ge 3 \end{cases}
$$


Then which of the following options is/are correct ?

- **(A)** $f$ is increasing on $(-\infty, 0)$
- **(B)** $f'$ has a local maximum at $x = 1$ ✅
- **(C)** $f$ is onto ✅
- **(D)** $f'$ is NOT differentiable at $x = 1$ ✅

**Answer:** B, C, D

**Solution:**


$$
f(x) = \begin{cases} x^5 + 5x^4 + 10x^3 + 10x^2 + 3x + 1 & x \lt 0 \\ x^2 - x + 1 & 0 \le x \lt 1 \\ \frac{2}{3}x^3 - 4x^2 + 7x - \frac{8}{3} & 1 \le x \lt 3 \\ (x - 2)\ln(x - 2) - x + \frac{10}{3} & x \ge 3 \end{cases}
$$



$$
f'(x) = \begin{cases} 5(x + 1)^4 - 2 & x \lt 0 \\ 2x - 1 & 0 \le x \lt 1 \\ 2x^2 - 8x + 7 & 1 \le x \lt 3 \\ \ln(x - 2) & x \ge 3 \end{cases}
$$


$x^5 + 5x^4 + 10x^3 + 10x^2 + 3x + 1$ takes values between $-\infty$ to 1

Also $(x - 2)\ln(x - 2) - x + \frac{10}{3}$ takes values between $\frac{1}{3}$ to $\infty$

So, range of $f(x)$ is R. So option (C) is correct

$f''(1^-) = 2$ and $f''(1^+) = -4$, so $f'(x)$ is non-differentiable at $x = 1$, so option (D) is correct

$f'(x)$ has local maxima at $x = 1$, so option (B) is correct


---

## Q11 · Differential Equations · OK · PDF page 25

Let $\Gamma$ denote a curve $y = y(x)$ which is in the first quadrant and let the point $(1, 0)$ lie on it. Let the tangent to $\Gamma$ at a point P intersect the y-axis at $Y_P$. If $PY_P$ has length 1 for each point P on $\Gamma$, then which of the following options is/are correct?

- **(A)** $y = \log_e\left(\dfrac{1 + \sqrt{1 - x^2}}{x}\right) - \sqrt{1 - x^2}$ ✅
- **(B)** $xy' + \sqrt{1 - x^2} = 0$ ✅
- **(C)** $y = -\log_e\left(\dfrac{1 + \sqrt{1 - x^2}}{x}\right) + \sqrt{1 - x^2}$
- **(D)** $xy' - \sqrt{1 - x^2} = 0$

**Answer:** A, B

**Solution:**

Let $(a, f(a)) \equiv P$

Let $f'(x)$ be the differentiation of $f(x)$; the equation of tangent is

$y - f(a) = f'(a)(x - a)$

put $x = 0$

$y - f(a) = -af'(a)$

$y = f(a) - af'(a)$

$Y_P = (0, f(a) - af'(a))$

$PY_P = \sqrt{a^2 + (af'(a))^2} = 1$

$a^2 + a^2(f'(a))^2 = 1$

$(f'(a))^2 = \dfrac{1 - a^2}{a^2}$

$\displaystyle\int f'(x)\,dx = \pm\int\sqrt{\dfrac{1 - x^2}{x^2}}\,dx$

put $\sqrt{1 - x^2} = t$

$\Rightarrow y = \pm\displaystyle\int\dfrac{-t^2\,dt}{1 - t^2} = \pm\left(t - \dfrac{1}{2}\ln\left|\dfrac{1 + t}{1 - t}\right|\right) + c = \pm\left(t - \dfrac{1}{2}\ln\dfrac{(1 + t)^2}{1 - t^2}\right) + c = \pm\left(\sqrt{1 - x^2} - \ln\dfrac{1 + \sqrt{1 - x^2}}{x}\right) + c$

$\Rightarrow$ Put $x = 1$ and $y = 0 \Rightarrow c = 0$


---

## Q12 · Three Dimensional Geometry · OK · PDF page 26

Let $L_1$ and $L_2$ denote the lines $\vec{r} = \hat{i} + \lambda(-\hat{i} + 2\hat{j} + 2\hat{k}),\ \lambda \in R$ and $\vec{r} = \mu(2\hat{i} - \hat{j} + 2\hat{k}),\ \mu \in R$ respectively. If $L_3$ is a line which is perpendicular to both $L_1$ and $L_2$ and cuts both of them, then which of the following options describe(s) $L_3$ ?

- **(A)** $\vec{r} = \frac{2}{9}(4\hat{i} + \hat{j} + \hat{k}) + t(2\hat{i} + 2\hat{j} - \hat{k}),\ t \in R$ ✅
- **(B)** $\vec{r} = \frac{2}{9}(2\hat{i} - \hat{j} + 2\hat{k}) + t(2\hat{i} + 2\hat{j} - \hat{k}),\ t \in R$ ✅
- **(C)** $\vec{r} = \frac{1}{3}(2\hat{i} + \hat{k}) + t(2\hat{i} + 2\hat{j} - \hat{k}),\ t \in R$ ✅
- **(D)** $\vec{r} = t(2\hat{i} + 2\hat{j} - \hat{k}),\ t \in R$

**Answer:** A, B, C

**Solution:**

Both given lines are skew lines.

So direction ratios of any line perpendicular to these lines are $6\hat{i} + 6\hat{j} - 3\hat{k}$, i.e. $\langle 2, 2, -1\rangle$

Points at shortest distance between given lines are

<img src="images/jeeadv-2019-p1-mat-q12/1.png" alt="two skew lines L1 and L2 with the common perpendicular joining A(1 - lambda, 2 lambda, 2 lambda) on L1 to B(2 mu, -mu, 2 mu) on L2">

$\overrightarrow{AB} \perp$ line $L_1$

$\overrightarrow{AB} \perp$ line $L_2$

So $A\left(\dfrac{8}{9}, \dfrac{2}{9}, \dfrac{2}{9}\right)$

Now equation of required line $\vec{r} = \left(\dfrac{8}{9}\hat{i} + \dfrac{2}{9}\hat{j} + \dfrac{2}{9}\hat{k}\right) + \alpha(2\hat{i} + 2\hat{j} - \hat{k})$

Hence options (A), (B) and (C) are correct.


---

## Q13 · Complex Numbers and Quadratic Equations · OK · PDF page 27

Let $\omega \ne 1$ be a cube root of unity. Then the minimum of the set $\{|a + b\omega + c\omega^2|^2 : a, b, c \text{ are distinct non zero integers}\}$ equals \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$|a + b\omega + c\omega^2|^2 = a^2 + b^2 + c^2 - ab - bc - ca = \dfrac{1}{2}\left[(a - b)^2 + (b - c)^2 + (c - a)^2\right]$

it will be minimum when a, b, c are consecutive integers

so minimum value is 3.


---

## Q14 · Sequences and Series · OK · PDF page 27

Let $AP(a, d)$ denote the set of all the terms of an infinite arithmetic progression with first term a and common difference $d \gt 0$. If

$AP(1, 3) \cap AP(2, 5) \cap AP(3, 7) = AP(a, d)$

then $a + d$ equals.........


**Answer:** 157 (± 0)

**Solution:**

First series is $\{1, 4, 7, 10, 13, \ldots\}$

Second series is $\{2, 7, 12, 17, \ldots\}$

Third series is $\{3, 10, 17, 24, \ldots\}$

See the least number in the third series which leaves remainder 1 on dividing by 3 and leaves remainder 2 on dividing by 5.

$\Rightarrow 52$ is the least number of third series which leaves remainder 1 on dividing by 3 and leaves remainder 2 on dividing by 5

Now, $A = 52$

$D$ is L.C.M. of $(3, 5, 7) = 105$

$\Rightarrow A + D = 52 + 105 = 157$


---

## Q15 · Probability · OK · PDF page 27

Let S be the sample space of all $3 \times 3$ matrices with entries from the set $\{0, 1\}$. Let the events

$E_1 = \{A \in S : \det A = 0\}$ and

$E_2 = \{A \in S : \text{Sum of entries of } A \text{ is } 7\}$

If a matrix is chosen at random from S, then the conditional probability $P(E_1|E_2)$ equals \_\_\_\_\_\_


**Answer:** 0.5 (± 0)

**Solution:**

$E_2$: Sum of elements of $A = 7$ $\Rightarrow$ there are 7 ones and 2 zeros

Number of such matrices $= {}^9C_2 = 36$.

Out of all such matrices; $E_1$ will be those when both zeros lie in the same row or in the same column

e.g. $\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 1 & 1 \end{bmatrix}$

$n(E_1 \cap E_2) = 2 \times {}^3C_2 \times {}^3C_2 = 18$

So $P(E_1|E_2) = \dfrac{n(E_1 \cap E_2)}{n(E_2)} = \dfrac{18}{36} = \dfrac{1}{2}$


---

## Q16 · Straight Lines · OK · PDF page 27

Let the point B be the reflection of the point A(2, 3) with respect to the line $8x - 6y - 23 = 0$. Let $\Gamma_A$ and $\Gamma_B$ be circles of radii 2 and 1 with centres A and B respectively. Let T be a common tangent to the circles $\Gamma_A$ and $\Gamma_B$ such that both the circles are on the same side of T. If C is the point of intersection of T and the line passing through A and B, then the length of the line segment AC is.....


**Answer:** 10 (± 0)

**Solution:**

<img src="images/jeeadv-2019-p1-mat-q16/1.png" alt="the line 8x - 6y - 23 = 0 with the circle of radius 2 centred at A(2, 3) on one side, the circle of radius 1 centred at its reflection B on the other, and the common tangents meeting the line AB at C beyond B; the distance from A to the line is 5/2">

$AL = \left|\dfrac{16 - 18 - 23}{10}\right| = \dfrac{5}{2}$

$\dfrac{CB}{CA} = \dfrac{1}{2}$

$\dfrac{CA - 5}{CA} = \dfrac{1}{2}$

$CA = 10$


---

## Q17 · Integrals · OK · PDF page 28

$I = \dfrac{2}{\pi}\displaystyle\int_{-\pi/4}^{\pi/4}\dfrac{dx}{(1 + e^{\sin x})(2 - \cos 2x)}$ then find $27I^2$ equals .......


**Answer:** 4 (± 0)

**Solution:**

$I = \dfrac{2}{\pi}\displaystyle\int_{-\pi/4}^{\pi/4}\dfrac{dx}{(1 + e^{\sin x})(2 - \cos 2x)}$ ....(1)

by $a + b - x$ property

$I = \dfrac{2}{\pi}\displaystyle\int_{-\pi/4}^{\pi/4}\dfrac{dx}{(1 + e^{-\sin x})(2 - \cos 2x)} = \dfrac{2}{\pi}\displaystyle\int_{-\pi/4}^{\pi/4}\dfrac{e^{\sin x}\,dx}{(1 + e^{\sin x})(2 - \cos 2x)}$ .....(2)

adding (1) and (2)

$2I = \dfrac{2}{\pi}\displaystyle\int_{-\pi/4}^{\pi/4}\dfrac{(1 + e^{\sin x})}{(1 + e^{\sin x})(2 - \cos 2x)}dx \Rightarrow I = \dfrac{1}{\pi}\displaystyle\int_{-\pi/4}^{\pi/4}\dfrac{1}{2 - (2\cos^2 x - 1)}dx = \dfrac{1}{\pi}\displaystyle\int_{-\pi/4}^{\pi/4}\dfrac{\sec^2 x}{3\sec^2 x - 2}dx$

put $\tan x = t,\ \sec^2 x\,dx = dt$

$= \dfrac{2}{\pi}\displaystyle\int_0^1\dfrac{dt}{3t^2 + 1} = \dfrac{2}{3\pi}\cdot\dfrac{1}{\left(\frac{1}{\sqrt{3}}\right)}\left(\tan^{-1}\left(\dfrac{t}{1/\sqrt{3}}\right)\right)_0^1 = \dfrac{2}{\sqrt{3}\,\pi}\left(\tan^{-1}(\sqrt{3}) - \tan^{-1}(0)\right) = \dfrac{2}{\sqrt{3}\,\pi}\left(\dfrac{\pi}{3}\right) = \dfrac{2}{3\sqrt{3}}$

Now $27I^2 = 27 \times \dfrac{4}{27} = 4$


---

## Q18 · Three Dimensional Geometry · OK · PDF page 28

Three lines are given by

$\vec{r} = \lambda\hat{i},\ \lambda \in R$

$\vec{r} = \mu(\hat{i} + \hat{j}),\ \mu \in R$ and $\vec{r} = \nu(\hat{i} + \hat{j} + \hat{k}),\ \nu \in R$

Let the lines cut the plane $x + y + z = 1$ at the points A, B and C respectively. If the area of the triangle ABC is $\Delta$ then the value of $(6\Delta)^2$ equals ..........


**Answer:** 0.75 (± 0)

**Solution:**

Put $(\lambda, 0, 0)$ in $x + y + z = 1$ $\Rightarrow \lambda = 1 \Rightarrow P(1, 0, 0)$

Put $(\mu, \mu, 0)$ $\Rightarrow 2\mu = 1 \Rightarrow Q\left(\dfrac{1}{2}, \dfrac{1}{2}, 0\right)$

Put $(\gamma, \gamma, \gamma)$ $\Rightarrow \gamma = \dfrac{1}{3} \Rightarrow R\left(\dfrac{1}{3}, \dfrac{1}{3}, \dfrac{1}{3}\right)$

Area of triangle $PQR = \dfrac{1}{2}|\overrightarrow{PQ} \times \overrightarrow{PR}| = \dfrac{1}{2}\left|\left(\dfrac{\hat{i} - \hat{j}}{2}\right) \times \left(\dfrac{2\hat{i} - \hat{j} - \hat{k}}{3}\right)\right| = \dfrac{1}{12}|\hat{i} + \hat{j} + \hat{k}| = \dfrac{\sqrt{3}}{12} \Rightarrow (6\Delta)^2 = 0.75$
