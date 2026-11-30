# JEE Advanced 2025 Paper 2 · Maths

16 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2025/paper2/resonance_mathematics-v1.pdf`


---

## Q1 · Limits and Derivatives · OK · PDF page 4

Let $x_0$ be the real number such that $e^{x_0} + x_0 = 0$. For a given real number $\alpha$, define


$$
g(x) = \frac{3xe^x + 3x - \alpha e^x - \alpha x}{3(e^x + 1)}
$$


for all real numbers $x$.

Then which one of the following statements is TRUE?

- **(A)** For $\alpha = 2$, $\displaystyle\lim_{x \to x_0}\left|\frac{g(x) + e^{x_0}}{x - x_0}\right| = 0$
- **(B)** For $\alpha = 2$, $\displaystyle\lim_{x \to x_0}\left|\frac{g(x) + e^{x_0}}{x - x_0}\right| = 1$
- **(C)** For $\alpha = 3$, $\displaystyle\lim_{x \to x_0}\left|\frac{g(x) + e^{x_0}}{x - x_0}\right| = 0$ ✅
- **(D)** For $\alpha = 3$, $\displaystyle\lim_{x \to x_0}\left|\frac{g(x) + e^{x_0}}{x - x_0}\right| = \frac{2}{3}$

**Answer:** C

**Solution:**

Given: $e^{x_0} + x_0 = 0$

$g(x) = \frac{3x(e^x + 1) - \alpha(e^x + x)}{3(e^x + 1)} = x - \frac{\alpha(e^x + x)}{3(e^x + 1)}$

$\displaystyle\lim_{x \to x_0}\frac{g(x) + e^{x_0}}{x - x_0} = \lim_{h \to 0}\frac{x_0 + h - \frac{\alpha(e^{x_0 + h} + e^{x_0} + h)}{3(e^{x_0 + h} + 1)} + e^{x_0}}{h}$

$= \displaystyle\lim_{h \to 0}\left(1 - \frac{\alpha(e^{x_0 + h} - e^{x_0} + h)}{3h(e^{x_0 + h} + 1)}\right) = \lim_{h \to 0}\left(1 - \frac{\alpha}{3(e^{x_0 + h} + 1)}\left(\frac{e^{x_0}(e^h - 1)}{h} + 1\right)\right)$

$= 1 - \frac{\alpha}{3(e^{x_0} + 1)}(e^{x_0} + 1) = 1 - \frac{\alpha}{3}$

So for $\alpha = 2$ the required limit is $1 - \frac{2}{3} = \frac{1}{3}$, and for $\alpha = 3$ the required limit is $1 - \frac{3}{3} = 0$.

So option (C) is correct.


---

## Q2 · Application of Integrals · OK · PDF page 5

Let $\mathbb{R}$ denote the set of all real numbers. Then the area of the region


$$
\left\{(x, y) \in \mathbb{R} \times \mathbb{R} : x \gt 0,\ y \gt \frac{1}{x},\ 5x - 4y - 1 \gt 0,\ 4x + 4y - 17 \lt 0\right\}
$$


is

- **(A)** $\frac{17}{16} - \log_e 4$
- **(B)** $\frac{33}{8} - \log_e 4$ ✅
- **(C)** $\frac{57}{8} - \log_e 4$
- **(D)** $\frac{17}{2} - \log_e 4$

**Answer:** B

**Solution:**

<img src="images/jeeadv-2025-p2-mat-q2/1.png" alt="the hyperbola xy = 1 with the lines 5x - 4y = 1 and 4x + 4y = 17 meeting at (1, 1), (2, 9/4) and (4, 1/4); the region between them is shaded">

$xy = 1$ ...(1)

$5x - 4y = 1$ ...(2)

$4x + 4y = 17$ ...(3)

(1) and (2): $5x - \frac{4}{x} = 1 \Rightarrow 5x^2 - x - 4 = 0 \Rightarrow (x - 1)(5x + 4) = 0 \Rightarrow x = 1$

(1) and (3): $4x + \frac{4}{x} = 17 \Rightarrow 4x^2 - 17x + 4 = 0 \Rightarrow (x - 4)(4x - 1) = 0 \Rightarrow x = 4, \frac{1}{4}$

(2) and (3): $9x = 18 \Rightarrow x = 2$

Required area $= \frac{1}{2} \times \frac{13}{4} \times 1 + \frac{1}{2} \times \frac{10}{4} \times 2 - \displaystyle\int_1^4 \frac{1}{x}\,dx = \frac{33}{8} - \ln 4$

Option (B) is correct.


---

## Q3 · Inverse Trigonometric Functions · OK · PDF page 6

The total number of real solutions of the equation


$$
\theta = \tan^{-1}(2\tan\theta) - \frac{1}{2}\sin^{-1}\left(\frac{6\tan\theta}{9 + \tan^2\theta}\right)
$$


is

(Here, the inverse trigonometric functions $\sin^{-1}x$ and $\tan^{-1}x$ assume values in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ and $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, respectively.)

- **(A)** 1
- **(B)** 2
- **(C)** 3 ✅
- **(D)** 5

**Answer:** C

**Solution:**

Let $\tan\theta = t$. Taking tangent of both sides: $\tan\theta = \tan\left(\tan^{-1}(2t) - \frac{1}{2}\sin^{-1}\left(\frac{6t}{9 + t^2}\right)\right) = \frac{2t - \tan\left(\frac{1}{2}\sin^{-1}\frac{6t}{9 + t^2}\right)}{1 + 2t\tan\left(\frac{1}{2}\sin^{-1}\frac{6t}{9 + t^2}\right)} = \frac{2t - \tan\frac{\alpha}{2}}{1 + 2t\tan\frac{\alpha}{2}}$

where $\sin^{-1}\left(\frac{6t}{9 + t^2}\right) = \alpha$, so $\sin\alpha = \frac{6t}{9 + t^2}$, i.e. $\frac{2\tan\frac{\alpha}{2}}{1 + \tan^2\frac{\alpha}{2}} = \frac{2\left(\frac{t}{3}\right)}{1 + \left(\frac{t}{3}\right)^2} = \frac{2\left(\frac{3}{t}\right)}{\left(\frac{3}{t}\right)^2 + 1}$. So $\tan\frac{\alpha}{2} = \frac{3}{t}$ or $\frac{t}{3}$.

Case I: $\tan\frac{\alpha}{2} = \frac{3}{t}$. Then $t = \frac{2t - \frac{3}{t}}{1 + 6} \Rightarrow 7t^2 = 2t^2 - 3 \Rightarrow 5t^2 = -3$, not possible.

Case II: $\tan\frac{\alpha}{2} = \frac{t}{3}$. Then $t = \frac{2t - \frac{t}{3}}{1 + \frac{2t^2}{3}} \Rightarrow t(3 + 2t^2) = 5t \Rightarrow t = 0$ or $3 + 2t^2 = 5 \Rightarrow t = 0, 1, -1 = \tan\theta$.

Counter check. $\tan\theta = 0 \Rightarrow \theta = \tan^{-1}0 - \frac{1}{2}\sin^{-1}0 \Rightarrow \theta = 0$.

$\tan\theta = 1 \Rightarrow \theta = \tan^{-1}2 - \frac{1}{2}\sin^{-1}\frac{3}{5} \Rightarrow 2\theta = 2\tan^{-1}2 - \sin^{-1}\frac{3}{5} \Rightarrow 2\theta = \pi + \tan^{-1}\left(\frac{4}{-3}\right) - \tan^{-1}\left(\frac{3}{4}\right) \Rightarrow 2\theta = \pi - \left(\tan^{-1}\frac{4}{3} + \cot^{-1}\frac{4}{3}\right) = \frac{\pi}{2} \Rightarrow \theta = \frac{\pi}{4}$

$\tan\theta = -1 \Rightarrow \theta = \tan^{-1}(-2) - \frac{1}{2}\sin^{-1}\left(\frac{-3}{5}\right) \Rightarrow -2\theta = 2\tan^{-1}2 - \sin^{-1}\frac{3}{5} \Rightarrow -2\theta = \frac{\pi}{2} \Rightarrow \theta = -\frac{\pi}{4}$

So the solutions are $\left\{-\frac{\pi}{4}, 0, \frac{\pi}{4}\right\}$. Ans. 3


---

## Q4 · Conic Sections · OK · PDF page 6

Let $S$ denote the locus of the point of intersection of the pair of lines

$4x - 3y = 12\alpha$,

$4\alpha x + 3\alpha y = 12$,

where $\alpha$ varies over the set of non-zero real numbers. Let $T$ be the tangent to $S$ passing through the points $(p, 0)$ and $(0, q)$, $q \gt 0$, and parallel to the line $4x - \frac{3}{\sqrt{2}}y = 0$.

Then the value of $pq$ is

- **(A)** $-6\sqrt{2}$ ✅
- **(B)** $-3\sqrt{2}$
- **(C)** $-9\sqrt{2}$
- **(D)** $-12\sqrt{2}$

**Answer:** A

**Solution:**

$4x - 3y = 12\alpha$ ...(i)

$4x + 3y = \frac{12}{\alpha}$ ...(ii)

(i) $\times$ (ii): $16x^2 - 9y^2 = 144 \Rightarrow \frac{x^2}{9} - \frac{y^2}{16} = 1$

$T$ is parallel to $4x - \frac{3y}{\sqrt{2}} = 0 \Rightarrow m = \frac{4}{3/\sqrt{2}} = \frac{4\sqrt{2}}{3}$

So $y = mx + \sqrt{a^2m^2 - b^2}$, as $q \gt 0$: $y = \frac{4\sqrt{2}}{3}x + \sqrt{9 \times \frac{16 \times 2}{9} - 16} \Rightarrow y = \frac{4\sqrt{2}x}{3} + 4$

$(p, 0)$: $0 = \frac{4\sqrt{2}}{3}p + 4 \Rightarrow p = \frac{-3}{\sqrt{2}}$, and $(0, q)$: $q = 4$

So $pq = \frac{-3}{\sqrt{2}} \times 4 = -6\sqrt{2}$

Option (A) is correct.


---

## Q5 · Matrices · OK · PDF page 8

Let $I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ and $P = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$. Let $Q = \begin{pmatrix} x & y \\ z & 4 \end{pmatrix}$ for some non-zero real numbers $x$, $y$, and $z$, for which there is a $2 \times 2$ matrix $R$ with all entries being non-zero real numbers, such that $QR = RP$.

Then which of the following statements is (are) TRUE?

- **(A)** The determinant of $Q - 2I$ is zero ✅
- **(B)** The determinant of $Q - 6I$ is 12 ✅
- **(C)** The determinant of $Q - 3I$ is 15
- **(D)** $yz = 2$

**Answer:** A, B

**Solution:**

$QR = RP \Rightarrow QR - 2R = RP - 2R$

$|Q - 2I||R| = |R||P - 2I| = |R|\begin{vmatrix} 0 & 0 \\ 0 & 1 \end{vmatrix} = 0 \Rightarrow |Q - 2I| = 0$ ...(1)

Also $QR - 6R = RP - 6R \Rightarrow |Q - 6I||R| = |R|\begin{vmatrix} -4 & 0 \\ 0 & -3 \end{vmatrix} = |R| \cdot 12$

So $|Q - 6I| = 12$ ...(2)

Now $QR - 3R = RP - 3R \Rightarrow |Q - 3I||R| = |R|\begin{vmatrix} -1 & 0 \\ 0 & 0 \end{vmatrix} = |R| \cdot 0$

So $|Q - 3I| = 0$ ...(3)

From (1): $|Q - 2I| = 0 \Rightarrow \begin{vmatrix} x - 2 & y \\ z & 2 \end{vmatrix} = 0 \Rightarrow 2x - 4 = yz$ ...(4)

From (3): $|Q - 3I| = 0 \Rightarrow \begin{vmatrix} x - 3 & y \\ z & 1 \end{vmatrix} = 0 \Rightarrow x - 3 = yz$ ...(5)

From (4) and (5): $2x - 4 = x - 3 \Rightarrow x = 1$, so $yz = -2$. (Options A and B are correct.)


---

## Q6 · Application of Integrals · OK · PDF page 8

Let $S$ denote the locus of the mid-points of those chords of the parabola $y^2 = x$, such that the area of the region enclosed between the parabola and the chord is $\frac{4}{3}$. Let $\mathcal{R}$ denote the region lying in the first quadrant, enclosed by the parabola $y^2 = x$, the curve $S$, and the lines $x = 1$ and $x = 4$.

Then which of the following statements is (are) TRUE?

- **(A)** $(4, \sqrt{3}) \in S$ ✅
- **(B)** $(5, \sqrt{2}) \in S$
- **(C)** Area of $\mathcal{R}$ is $\frac{14}{3} - 2\sqrt{3}$ ✅
- **(D)** Area of $\mathcal{R}$ is $\frac{14}{3} - \sqrt{3}$

**Answer:** A, C

**Solution:**

Let the mid-point be $(h, k)$. The chord is $T = S_1 \Rightarrow yk - \frac{x + h}{2} = k^2 - h \Rightarrow x - 2ky + 2k^2 - h = 0$ ...(i)

Solving (i) with $y^2 = x$: $y^2 - 2ky + 2k^2 - h = 0$, so $y_1 + y_2 = 2k$ and $y_1y_2 = 2k^2 - h$

$y_1^2 + y_2^2 + 2y_1y_2 = 4k^2 \Rightarrow y_1^2 + y_2^2 = 4k^2 - (4k^2 - 2h) = 2h$

Now $\left|\displaystyle\int_{y_1}^{y_2}(2ky - 2k^2 + h - y^2)\,dy\right| = \frac{4}{3}$

On simplifying and replacing $(h, k)$ by $(x, y)$: $S: x - y^2 = 1 \Rightarrow y^2 = x - 1$

(A) $(4, \sqrt{3})$ lies on $S$ is correct. (B) $(5, \sqrt{2})$ lies on $S$ is wrong.

<img src="images/jeeadv-2025-p2-mat-q6/1.png" alt="the parabola y squared = x with the region between it and the curve S shaded between the lines x = 1 and x = 4">

Area of region $\mathcal{R} = \displaystyle\int_1^4(\sqrt{x} - \sqrt{x - 1})\,dx = \frac{2}{3}\left[x^{3/2} - (x - 1)^{3/2}\right]_1^4 = \frac{2}{3}\{8 - 3\sqrt{3} - 1\} = \frac{2}{3}(7 - 3\sqrt{3}) = \frac{14}{3} - 2\sqrt{3}$

Option C is right and D is wrong.


---

## Q7 · Conic Sections · OK · PDF page 8

Let $P(x_1, y_1)$ and $Q(x_2, y_2)$ be two distinct points on the ellipse


$$
\frac{x^2}{9} + \frac{y^2}{4} = 1
$$


such that $y_1 \gt 0$, and $y_2 \gt 0$. Let $C$ denote the circle $x^2 + y^2 = 9$, and $M$ be the point $(3, 0)$.

Suppose the line $x = x_1$ intersects $C$ at $R$, and the line $x = x_2$ intersects $C$ at $S$, such that the $y$-coordinates of $R$ and $S$ are positive. Let $\angle ROM = \frac{\pi}{6}$ and $\angle SOM = \frac{\pi}{3}$, where $O$ denotes the origin $(0, 0)$. Let $|XY|$ denote the length of the line segment $XY$.

Then which of the following statements is (are) TRUE?

- **(A)** The equation of the line joining $P$ and $Q$ is $2x + 3y = 3(1 + \sqrt{3})$ ✅
- **(B)** The equation of the line joining $P$ and $Q$ is $2x + y = 3(1 + \sqrt{3})$
- **(C)** If $N_2 = (x_2, 0)$, then $3|N_2Q| = 2|N_2S|$ ✅
- **(D)** If $N_1 = (x_1, 0)$, then $9|N_1P| = 4|N_1R|$

**Answer:** A, C

**Solution:**

<img src="images/jeeadv-2025-p2-mat-q7/1.png" alt="the ellipse inside the circle of radius 3 with points P, Q on the ellipse and R, S on the circle directly above them, and the feet N1, N2 on the x-axis">

$P = (3\cos 30^\circ, 2\sin 30^\circ) = \left(\frac{3\sqrt{3}}{2}, 1\right)$, $Q = (3\cos 60^\circ, 2\sin 60^\circ) = \left(\frac{3}{2}, \sqrt{3}\right)$, $R = \left(\frac{3\sqrt{3}}{2}, \frac{3}{2}\right)$, $S = \left(\frac{3}{2}, \frac{3\sqrt{3}}{2}\right)$

$m_{PQ} = \frac{\sqrt{3} - 1}{\frac{3}{2}(1 - \sqrt{3})} = \frac{-2}{3}$

So the equation of $PQ$ is $2x + 3y = 3 + 3\sqrt{3} \Rightarrow 2x + 3y = 3(1 + \sqrt{3})$. Option (A) is correct.

$3|N_2Q| = 2|N_2S| \Rightarrow 3 \times \sqrt{3} = 2 \times \frac{3\sqrt{3}}{2}$. (C) is correct.

$9|N_1P| = 4|N_1R| \Rightarrow 9 \times 1 \ne 4 \times \frac{3}{2}$. (D) is wrong.


---

## Q8 · Application of Derivatives · OK · PDF page 8

Let $\mathbb{R}$ denote the set of all real numbers. Let $f: \mathbb{R} \to \mathbb{R}$ be defined by


$$
f(x) = \begin{cases} \dfrac{6x + \sin x}{2x + \sin x} & \text{if } x \ne 0, \dfrac{7}{3} & \text{if } x = 0. \end{cases}
$$


Then which of the following statements is (are) TRUE?

- **(A)** The point $x = 0$ is a point of local maxima of $f$
- **(B)** The point $x = 0$ is a point of local minima of $f$ ✅
- **(C)** Number of points of local maxima of $f$ in the interval $[\pi, 6\pi]$ is 3 ✅
- **(D)** Number of points of local minima of $f$ in the interval $[2\pi, 4\pi]$ is 1 ✅

**Answer:** B, C, D

**Solution:**

$\displaystyle\lim_{x \to 0}\frac{6x + \sin x}{2x + \sin x} = \lim_{x \to 0}\frac{6 + \frac{\sin x}{x}}{2 + \frac{\sin x}{x}} = \frac{7}{3} = f(0)$. So $f$ is continuous at $x = 0$.

$f'(x) = \frac{(2x + \sin x)(6 + \cos x) - (2 + \cos x)(6x + \sin x)}{(2x + \sin x)^2} = \frac{4(\sin x - x\cos x)}{(2x + \sin x)^2}$

$f'(x) = \frac{4\cos x(\tan x - x)}{(2x + \sin x)^2}$

$f'(0^+)$ is positive and $f'(0^-)$ is negative $\Rightarrow x = 0$ is a point of local minima.

<img src="images/jeeadv-2025-p2-mat-q8/1.png" alt="graphs of tan x and the line y = x between pi and 6 pi, meeting at points A, B, C, D, E at x = alpha1 to alpha5 in the successive intervals">

$f'(\alpha_1^-) = \frac{4(-\text{ve})(-\text{ve})}{(+\text{ve})} \gt 0$ and $f'(\alpha_1^+) = \frac{4(-\text{ve})(+\text{ve})}{(+\text{ve})} \lt 0 \Rightarrow x = \alpha_1$ is a maxima point. Similarly $x = \alpha_2$ is a point of minima, and so on.

So in $[\pi, 6\pi]$ the points of local maxima are A, C, E, i.e. 3 points, and in $[2\pi, 4\pi]$ the points of local minima are B only, i.e. 1 point. So B, C, D are correct.


---

## Q9 · Differential Equations · OK · PDF page 11

Let $y(x)$ be the solution of the differential equation


$$
x^2\frac{dy}{dx} + xy = x^2 + y^2,\quad x \gt \frac{1}{e},
$$


satisfying $y(1) = 0$. Then the value of $2\frac{(y(e))^2}{y(e^2)}$ is \_\_\_\_\_\_.


**Answer:** 0.75 (± 0.05)

**Solution:**

$\frac{dy}{dx} = \frac{x^2 + y^2 - xy}{x^2}$ ...(1)

Put $y = vx \Rightarrow \frac{dy}{dx} = v + x\frac{dv}{dx}$, so (1) becomes $v + x\frac{dv}{dx} = \frac{x^2 + v^2x^2 - vx^2}{x^2} = 1 + v^2 - v$

$\Rightarrow x\frac{dv}{dx} = v^2 - 2v + 1 \Rightarrow \frac{dv}{(v - 1)^2} = \frac{dx}{x}$

$\Rightarrow \frac{-1}{v - 1} = \ln x + c \Rightarrow \frac{-1}{\frac{y}{x} - 1} = \ln x + c \Rightarrow \frac{x}{x - y} = \ln x + c$ ...(2)

Since $y(1) = 0$: $\frac{1}{1} = 0 + c \Rightarrow c = 1$, so (2) becomes $\frac{x}{x - y} = \ln x + 1$

$\therefore y(e) = \frac{e}{2}$ and $y(e^2) = \frac{2e^2}{3}$

$\therefore \frac{2(y(e))^2}{y(e^2)} = \frac{3}{4}$


---

## Q10 · Binomial Theorem · OK · PDF page 11

Let $a_0, a_1, \ldots, a_{23}$ be real numbers such that


$$
\left(1 + \frac{2}{5}x\right)^{23} = \sum_{i=0}^{23}a_ix^i
$$


for every real number $x$. Let $a_r$ be the largest among the numbers $a_j$ for $0 \le j \le 23$. Then the value of $r$ is \_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

$\frac{23 + 1}{1 + \frac{5}{2}} = \frac{48}{7} \approx 6.85$

$\therefore T_7$ will have the largest coefficient, so $r = 6$


---

## Q11 · Probability · OK · PDF page 11

A factory has a total of three manufacturing units, $M_1$, $M_2$, and $M_3$, which produce bulbs independent of each other. The units $M_1$, $M_2$, and $M_3$ produce bulbs in the proportions of 2 : 2 : 1, respectively. It is known that 20% of the bulbs produced in the factory are defective. It is also known that, of all the bulbs produced by $M_1$, 15% are defective. Suppose that, if a randomly chosen bulb produced in the factory is found to be defective, the probability that it was produced by $M_2$ is $\frac{2}{5}$.

If a bulb is chosen randomly from the bulbs produced by $M_3$, then the probability that it is defective is \_\_\_\_\_\_.


**Answer:** 0.3 (± 0.03)

**Solution:**

$P(D) = P(M_1)P\left(\frac{D}{M_1}\right) + P(M_2)P\left(\frac{D}{M_2}\right) + P(M_3)P\left(\frac{D}{M_3}\right)$

$\frac{20}{100} = \frac{40}{100} \times \frac{15}{100} + \frac{40}{100} \times D_2 + \frac{20}{100} \times D_3$, so $\frac{14}{100} = \frac{40}{100}D_2 + \frac{20}{100}D_3$ ...(1)

$P\left(\frac{M_2}{D}\right) = \frac{P(M_2) \cdot P\left(\frac{D}{M_2}\right)}{20\%} \Rightarrow \frac{2}{5} \times \frac{100}{20} = \frac{40}{100} \times D_2 \Rightarrow \frac{8}{100} = \frac{40}{100}D_2 \Rightarrow D_2 = \frac{1}{5}$

From (1): $\frac{14}{100} = \frac{40}{100} \times \frac{1}{5} + \frac{20}{100}D_3 \Rightarrow 6 = 20D_3 \Rightarrow D_3 = \frac{6}{20} = \frac{3}{10}$


---

## Q12 · Vector Algebra · OK · PDF page 11

Consider the vectors

$\vec{x} = \hat{i} + 2\hat{j} + 3\hat{k}$, $\vec{y} = 2\hat{i} + 3\hat{j} + \hat{k}$, and $\vec{z} = 3\hat{i} + \hat{j} + 2\hat{k}$.

For two distinct positive real numbers $\alpha$ and $\beta$, define

$\vec{X} = \alpha\vec{x} + \beta\vec{y} - \vec{z}$, $\vec{Y} = \alpha\vec{y} + \beta\vec{z} - \vec{x}$, and $\vec{Z} = \alpha\vec{z} + \beta\vec{x} - \vec{y}$.

If the vectors $\vec{X}, \vec{Y}$, and $\vec{Z}$ lie in a plane, then the value of $\alpha + \beta - 3$ is \_\_\_\_\_\_.


**Answer:** -2 (± 0)

**Solution:**

$[\vec{X}\ \vec{Y}\ \vec{Z}] = 0$

$\begin{vmatrix} \alpha & \beta & -1 \\ -1 & \alpha & \beta \\ \beta & -1 & \alpha \end{vmatrix} \times \begin{vmatrix} 1 & 2 & 3 \\ 2 & 3 & 1 \\ 3 & 1 & 2 \end{vmatrix} = 0$

$\alpha^3 + \beta^3 - 1 + 3\alpha\beta = 0 \Rightarrow \alpha^3 + \beta^3 + (-1)^3 = 3\alpha\beta(-1)$

$\alpha = \beta = -1$ (rejected) or $\alpha + \beta - 1 = 0$

$\therefore \alpha + \beta - 3 = -2$


---

## Q13 · Complex Numbers and Quadratic Equations · OK · PDF page 13

For a non-zero complex number $z$, let $\arg(z)$ denote the principal argument of $z$, with $-\pi \lt \arg(z) \le \pi$. Let $\omega$ be the cube root of unity for which $0 \lt \arg(\omega) \lt \pi$. Let


$$
\alpha = \arg\left(\sum_{n=1}^{2025}(-\omega)^n\right).
$$


Then the value of $\frac{3\alpha}{\pi}$ is \_\_\_\_\_\_.


**Answer:** -2 (± 0)

**Solution:**

$S = \displaystyle\sum_{r=1}^{2025}(-\omega)^r = (-\omega) + (-\omega)^2 + (-\omega)^3 + \cdots + (-\omega)^{2025}$

$= (-\omega)\left(\frac{(-\omega)^{2025} - 1}{-\omega - 1}\right) = \omega\left(\frac{-\omega^{2025} - 1}{\omega + 1}\right) = \frac{-2\omega}{\omega + 1}$ (since $\omega + 1 = -\omega^2$)

$= \frac{-2\omega}{-\omega^2} = \frac{2}{\omega} = 2\omega^2$ (since $\arg(\omega) \gt 0$), $\omega = -\frac{1}{2} + \frac{i\sqrt{3}}{2}$

$= 2\left(-\frac{1}{2} - \frac{i\sqrt{3}}{2}\right)$, so $S = -1 - i\sqrt{3}$

$\therefore \arg\left(\displaystyle\sum_{r=1}^{2025}(-\omega)^r\right) = \arg(-1 - i\sqrt{3}) = -\pi + \frac{\pi}{3} = \frac{-2\pi}{3}$

$\frac{3\alpha}{\pi} = \frac{3}{\pi} \times \frac{-2\pi}{3} = -2$


---

## Q14 · Application of Derivatives · OK · PDF page 13

Let $\mathbb{R}$ denote the set of all real numbers. Let $f: \mathbb{R} \to \mathbb{R}$ and $g: \mathbb{R} \to (0, 4)$ be functions defined by


$$
f(x) = \log_e(x^2 + 2x + 4),\ \text{and}\ g(x) = \frac{4}{1 + e^{-2x}}.
$$


Define the composite function $f \circ g^{-1}$ by $(f \circ g^{-1})(x) = f(g^{-1}(x))$, where $g^{-1}$ is the inverse of the function $g$.

Then the value of the derivative of the composite function $f \circ g^{-1}$ at $x = 2$ is \_\_\_\_\_\_.


**Answer:** 0.25 (± 0.05)

**Solution:**

$g(0) = 2 \Rightarrow g^{-1}(2) = 0$

$\frac{d}{dx}\left(f(g^{-1}(x))\right) = f'(g^{-1}(x))\,(g^{-1}(x))'$. Put $x = 2$: $f'(g^{-1}(2)) \times (g^{-1}(2))' = f'(0) \times (g^{-1}(2))'$ ...(1)

Now $f'(x) = \frac{2x + 2}{x^2 + 2x + 4}$, so $f'(0) = \frac{1}{2}$ ...(2)

$g^{-1}(g(x)) = x \Rightarrow (g^{-1}(g(x)))' = \frac{1}{g'(x)}$. Put $x = 0$: $(g^{-1}(2))' = \frac{1}{g'(0)}$

Now $g'(x) = \frac{8e^{-2x}}{(1 + e^{-2x})^2}$, so $g'(0) = \frac{8}{4} = 2$ ...(3)

Put the values (2) and (3) in (1): $f'(0) \times (g^{-1}(2))' = \frac{1}{2} \times \frac{1}{2} = \frac{1}{4}$


---

## Q15 · Trigonometric Functions · OK · PDF page 13

Let


$$
\alpha = \frac{1}{\sin 60^\circ \sin 61^\circ} + \frac{1}{\sin 62^\circ \sin 63^\circ} + \cdots + \frac{1}{\sin 118^\circ \sin 119^\circ}.
$$


Then the value of


$$
\left(\frac{\operatorname{cosec} 1^\circ}{\alpha}\right)^2
$$


is \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$\alpha \times \sin 1^\circ = \frac{\sin(61^\circ - 60^\circ)}{\sin 60^\circ \sin 61^\circ} + \frac{\sin(63^\circ - 62^\circ)}{\sin 62^\circ \sin 63^\circ} + \cdots + \frac{\sin(119^\circ - 118^\circ)}{\sin 118^\circ \sin 119^\circ}$

$= (\cot 60^\circ - \cot 61^\circ) + (\cot 62^\circ - \cot 63^\circ) + \cdots + (\cot 89^\circ - \cot 90^\circ) + (\cot 91^\circ - \cot 92^\circ) + \cdots + (\cot 116^\circ - \cot 117^\circ) + (\cot 118^\circ - \cot 119^\circ)$

$= \cot 60^\circ - \cot 90^\circ = \frac{1}{\sqrt{3}}$

$\left(\frac{\alpha}{\operatorname{cosec} 1^\circ}\right)^{-2} = \left(\frac{1}{\sqrt{3}}\right)^{-2} = 3$


---

## Q16 · Integrals · OK · PDF page 13

If


$$
\alpha = \int_{1/2}^{2}\frac{\tan^{-1}x}{2x^2 - 3x + 2}\,dx,
$$


then the value of $\sqrt{7}\tan\left(\frac{2\alpha\sqrt{7}}{\pi}\right)$ is \_\_\_\_\_\_.

(Here, the inverse trigonometric function $\tan^{-1}x$ assumes values in $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$.)


**Answer:** 21 (± 0)

**Solution:**

$\alpha = \displaystyle\int_{1/2}^{2}\frac{\tan^{-1}x}{2x^2 - 3x + 2}\,dx$ ...(1)

Put $x = \frac{1}{t}$: $\alpha = \displaystyle\int_{2}^{1/2}\frac{\tan^{-1}\left(\frac{1}{t}\right)\left(-\frac{1}{t^2}\right)dt}{\frac{2}{t^2} - \frac{3}{t} + 2}$, so $\alpha = \displaystyle\int_{1/2}^{2}\frac{\tan^{-1}\left(\frac{1}{x}\right)}{2 - 3x + 2x^2}\,dx$ ...(2)

Adding (1) and (2): $2\alpha = \displaystyle\int_{1/2}^{2}\frac{\frac{\pi}{2}}{2x^2 - 3x + 2}\,dx$

$\alpha = \frac{\pi}{8}\displaystyle\int_{1/2}^{2}\frac{dx}{\left(x - \frac{3}{4}\right)^2 + \left(\frac{\sqrt{7}}{4}\right)^2} = \frac{\pi}{8} \cdot \frac{4}{\sqrt{7}}\left[\tan^{-1}\left(\frac{4x - 3}{\sqrt{7}}\right)\right]_{1/2}^{2}$

$= \frac{\pi}{2\sqrt{7}}\left[\tan^{-1}\left(\frac{5}{\sqrt{7}}\right) - \tan^{-1}\left(-\frac{1}{\sqrt{7}}\right)\right] = \frac{\pi}{2\sqrt{7}}\left[\tan^{-1}\left(\frac{5}{\sqrt{7}}\right) + \tan^{-1}\left(\frac{1}{\sqrt{7}}\right)\right]$

$= \frac{\pi}{2\sqrt{7}}\tan^{-1}\left(\frac{\frac{5}{\sqrt{7}} + \frac{1}{\sqrt{7}}}{1 - \frac{5}{7}}\right) = \frac{\pi}{2\sqrt{7}}\tan^{-1}\left(\frac{6}{\sqrt{7}} \times \frac{7}{2}\right) = \frac{\pi}{2\sqrt{7}}\tan^{-1}(3\sqrt{7})$

$\Rightarrow \sqrt{7}\tan\left(\frac{2\alpha\sqrt{7}}{\pi}\right) = \sqrt{7}\tan(\tan^{-1}3\sqrt{7}) = 21$
