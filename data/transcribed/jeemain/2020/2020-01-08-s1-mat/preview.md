# 8 Jan 2020 Shift 1 · Maths

25 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-01-08-s1/careerpoint_que_1733310672.pdf`


---

## Q1 · Determinants · OK · PDF page 20

For which of the following ordered pairs $(\mu, \delta)$, the system of linear equations

$x + 2y + 3z = 1$

$3x + 4y + 5z = \mu$

$4x + 4y + 4z = \delta$

is inconsistent ?

- **(A)** $(3, 4)$
- **(B)** $(4, 6)$
- **(C)** $(4, 3)$ ✅
- **(D)** $(1, 0)$

**Answer:** C

**Solution:**

For given system of linear equation

$\Delta = \begin{vmatrix} 1 & 2 & 3 \\ 3 & 4 & 5 \\ 4 & 4 & 4 \end{vmatrix} = 0$

For equation to be consistent

$\Delta_x = 0,\ \Delta_y = 0,\ \Delta_z = 0$

$\Delta_x = \begin{vmatrix} 1 & 2 & 3 \\ \mu & 4 & 5 \\ \delta & 4 & 4 \end{vmatrix} = 0$

$\Rightarrow 2\mu - \delta = 2$ $\quad\ldots$(i)

$\Delta_y = \begin{vmatrix} 1 & 1 & 3 \\ 3 & \mu & 5 \\ 4 & \delta & 4 \end{vmatrix} = 0$

$\Rightarrow 2\mu - \delta = 2$

$\Delta_z = \begin{vmatrix} 1 & 2 & 1 \\ 3 & 4 & \mu \\ 4 & 4 & \delta \end{vmatrix} = 0$

$\Rightarrow 2\mu - \delta = 2$

For $2\mu - \delta = 2$, only option (3) $\rightarrow (4, 3)$ does not satisfy this equation. For answering this question only $\Delta_x$ needs to be calculated.


---

## Q2 · Integrals · OK · PDF page 21

If $\displaystyle\int \frac{\cos x\,dx}{\sin^3 x\,(1 + \sin^6 x)^{2/3}} = f(x)\,(1 + \sin^6 x)^{1/\lambda} + c$

where $c$ is a constant of integration, then $\lambda f\left(\frac{\pi}{3}\right)$ is equal to -

- **(A)** $2$
- **(B)** $-\frac{9}{8}$
- **(C)** $-2$ ✅
- **(D)** $\frac{9}{8}$

**Answer:** C

**Solution:**

$I = \displaystyle\int \frac{\cos x\,dx}{\sin^3 x\,(1 + \sin^6 x)^{2/3}}\,dx$

Put $\sin x = t$, $\cos x\,dx = dt$

$I = \displaystyle\int \frac{dt}{t^3(1 + t^6)^{2/3}}$

$I = \displaystyle\int \frac{1}{t^7\left(\frac{1}{t^6} + 1\right)^{2/3}}\,dt$

Put $\frac{1}{t^6} + 1 = m^3$

$-\frac{6}{t^7}\,dt = 3m^2\,dm$

$I = \displaystyle\int \left(-\frac{3m^2\,dm}{6}\right) \cdot \frac{1}{m^2}$

$I = \left(-\frac{1}{2}\right) m + c$

$I = \left(-\frac{1}{2}\right)\left(\frac{1}{t^6} + 1\right)^{1/3} + c$

$I = \left(-\frac{1}{2}\right) \frac{(1 + \sin^6 x)^{1/3}}{\sin^2 x} + c$

$\Rightarrow \lambda = 3$ $\qquad f(x) = -\frac{1}{2}\operatorname{cosec}^2 x$

$\Rightarrow \lambda f(\pi/3) = 3 \cdot \left(-\frac{1}{2}\right) \cdot \frac{4}{3} = -2$


---

## Q3 · Probability · OK · PDF page 21

Let A and B be two independent events such that $P(A) = \frac{1}{3}$ and $P(B) = \frac{1}{6}$. Then, which of the following is TRUE ?

- **(A)** $P(A'/B') = \frac{1}{3}$
- **(B)** $P(A/B') = \frac{1}{3}$ ✅
- **(C)** $P(A/B) = \frac{2}{3}$
- **(D)** $P(A/(A \cup B)) = \frac{1}{4}$

**Answer:** B

**Solution:**

$P(A) = \frac{1}{3}\ ;\quad P(B) = \frac{1}{6}$

A and B are independent $\Rightarrow P(A \cap B) = \frac{1}{3} \times \frac{1}{6} = \frac{1}{18}$

$\Rightarrow P(A \cup B) = P(A) + P(B) - P(A \cap B) = \frac{1}{3} + \frac{1}{6} - \frac{1}{18} = \frac{4}{9}$

(1) $P\left(\frac{A'}{B'}\right) = \frac{P(A' \cap B')}{P(B')} = \frac{1 - P(A \cup B)}{1 - P(B)} = \frac{2}{3}$

(2) $P\left(\frac{A}{B'}\right) = \frac{P(A \cap B')}{P(B')} = \frac{P(A) - P(A \cap B)}{1 - P(B)} = \frac{1}{3}$

(3) $P\left(\frac{A}{B}\right) = \frac{P(A \cap B)}{P(B)} = \frac{1}{3}$

(4) $P\left(\frac{A}{A \cup B}\right) = \frac{P(A \cap (A \cup B))}{P(A \cup B)} = \frac{P(A)}{P(A \cup B)} = \frac{3}{4}$


---

## Q4 · Application of Integrals · OK · PDF page 22

For $a > 0$, let the curves $C_1 : y^2 = ax$ and $C_2 : x^2 = ay$ intersect at origin O and a point P. Let the line $x = b\ (0 \lt b \lt a)$ intersect the chord OP and the x-axis at points Q and R, respectively. If the lines $x = b$ bisects the area bounded by the curves, $C_1$ and $C_2$, and the area of $\Delta OQR = \frac{1}{2}$, then 'a' satisfies the equation-

- **(A)** $x^6 - 6x^3 + 4 = 0$
- **(B)** $x^6 + 6x^3 - 4 = 0$
- **(C)** $x^6 - 12x^3 - 4 = 0$
- **(D)** $x^6 - 12x^3 + 4 = 0$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2020-01-08-s1-mat-q4/1.png" alt="the parabolas y squared equals a x (C1, opening to the right) and x squared equals a y (C2, opening upwards) meeting at the origin O and at P; the chord OP; a dashed vertical line L, x equals b, meeting the chord OP at Q and the x-axis at R(b, 0)">

$C_1 : y^2 = ax \qquad C_2 : x^2 = ay \qquad (a > 0)$

$L : x = b$

P : intersection point of $y^2 = ax$ and $x^2 = ay$

$\Rightarrow \frac{x^4}{a^2} = ax \quad \Rightarrow x(x^3 - a^3) = 0$

$\Rightarrow x = 0$ and $x = a$

$\Rightarrow$ Point P : $(a, a)$

$\Rightarrow$ Line OP : $y = x$

$\Rightarrow$ Point $Q = (b, b)$

Area $\Delta OQR = \frac{1}{2} \Rightarrow \frac{1}{2} \times b \times b = \frac{1}{2}$

$\Rightarrow b = 1$

Now line $x = b$ bisect the area between curve

$\displaystyle\int_0^1 \left(\sqrt{ax} - \frac{x^2}{a}\right)dx = \int_1^a \left(\sqrt{ax} - \frac{x^2}{a}\right)dx$

$\sqrt{a}\,\left.\frac{x^{3/2}}{3/2} - \frac{x^3}{3a}\right|_0^1 = \sqrt{a}\,\left.\frac{x^{3/2}}{3/2} - \frac{x^3}{3a}\right|_1^a$

$\frac{2}{3}\sqrt{a} - \frac{1}{3a} = \left(\frac{2a^2}{3} - \frac{a^2}{3}\right) - \left(\frac{2}{3}\sqrt{a} - \frac{1}{3a}\right)$

$\frac{4}{3}\sqrt{a} - \frac{2}{3a} = \frac{2a^2}{3} - \frac{a^2}{3}$

$4\sqrt{a} - \frac{2}{a} = a^2$

$4a^{3/2} = a^3 + 2$

$16a^3 = a^6 + 4 + 4a^3$

$a^6 - 12a^3 + 4 = 0$


---

## Q5 · Conic Sections · OK · PDF page 23

The locus of a point which divides the line segment joining the point $(0, -1)$ and a point on the parabola, $x^2 = 4y$, internally in the ratio $1 : 2$, is -

- **(A)** $9x^2 - 3y = 2$
- **(B)** $4x^2 - 3y = 2$
- **(C)** $x^2 - 3y = 2$
- **(D)** $9x^2 - 12y = 8$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2020-01-08-s1-mat-q5/1.png" alt="the parabola x squared equals 4y with a point P on it in the first quadrant, the point A(0, -1) below the origin O, and a dashed line from A to P; below it a segment from A(0, -1) through Q(h, k) to P(2t, t squared), with ratio 1 : 2">

Take point $P(2t, t^2)$ on parabola $x^2 = 4y$

$h = \frac{2t + 0}{3}\ ;\ k = \frac{t^2 - 2}{3}$

$t = \frac{3h}{2}\ ;\ 3k + 2 = t^2$

$\Rightarrow 3k + 2 = \frac{9h^2}{4}$

$\Rightarrow 9x^2 - 12y = 8$


---

## Q6 · Complex Numbers and Quadratic Equations · OK · PDF page 24

If the equation $x^2 + bx + 45 = 0\ (b \in R)$ has conjugate complex roots and they satisfy $|z + 1| = 2\sqrt{10}$, then -

- **(A)** $b^2 - b = 42$
- **(B)** $b^2 + b = 72$
- **(C)** $b^2 + b = 12$
- **(D)** $b^2 - b = 30$ ✅

**Answer:** D

**Solution:**

$|z + 1|^2 = (2\sqrt{10})^2$

$(z + 1)(\bar{z} + 1) = 40$

$z\bar{z} + \bar{z} + z + 1 = 40$

$45 - b + 1 = 40$

$b = 6$

$b^2 - b = 30$


---

## Q7 · Differential Equations · BONUS · PDF page 24

Let $y = y(x)$ be a solution of the differential equation, $\sqrt{1 - x^2}\,\frac{dy}{dx} + \sqrt{1 - y^2} = 0,\ |x| \lt 1$. If $y\left(\frac{1}{2}\right) = \frac{\sqrt{3}}{2}$, then $y\left(\frac{-1}{\sqrt{2}}\right)$ is equal to -

- **(A)** $\frac{1}{\sqrt{2}}$ ✅
- **(B)** $\frac{\sqrt{3}}{2}$ ✅
- **(C)** $-\frac{\sqrt{3}}{2}$ ✅
- **(D)** $-\frac{1}{\sqrt{2}}$ ✅

**Answer:** A, B, C, D

> ⚠️ The source marks the answer as Bonus; its solution gets $\sin^{-1}y = \frac{3\pi}{4}$, which is not possible, so no option is correct. Recorded as BONUS with all four options accepted.

**Solution:**

$\sqrt{1 - x^2}\,\frac{dy}{dx} = -\sqrt{1 - y^2}$

$\displaystyle\int \frac{1}{\sqrt{1 - y^2}}\,dx = \int -\frac{1}{\sqrt{1 - x^2}}\,dx$

$\sin^{-1}y = -\sin^{-1}x + c$

$y\left(\frac{1}{2}\right) = \frac{\sqrt{3}}{2} \Rightarrow \sin^{-1}\frac{\sqrt{3}}{2} = \sin^{-1}\left(\frac{1}{2}\right) + c$

$\Rightarrow c = \frac{\pi}{3} + \frac{\pi}{6} = \frac{\pi}{2}$

$\Rightarrow \sin^{-1}y = -\sin^{-1}x + \frac{\pi}{2}$

$\sin^{-1}y = \cos^{-1}x$

Put $x = -\frac{1}{\sqrt{2}}$

$\sin^{-1}y = \cos^{-1}\left(-\frac{1}{\sqrt{2}}\right) = \frac{3\pi}{4}$ which is not possible.

No option is correct


---

## Q8 · Straight Lines · OK · PDF page 25

Let two points be $A(1, -1)$ and $B(0, 2)$. If a point $P(x', y')$ be such that the area of $\Delta PAB = 5$ sq. units and it lies on the line, $3x + y - 4\lambda = 0$, then a value of $\lambda$ is -

- **(A)** $4$
- **(B)** $3$ ✅
- **(C)** $-3$
- **(D)** $1$

**Answer:** B

**Solution:**

Area of $\Delta PAB = 5$

$\Rightarrow \frac{1}{2}\begin{vmatrix} 1 & 1 & -1 \\ 1 & 0 & 2 \\ 1 & x' & y' \end{vmatrix} = \pm 5$

$\frac{1}{2}\left[(-2x') - (y' - 2) - (x')\right] = \pm 5$

$-2x' - y' + 2 - x' = \pm 10$

$-3x' - y' + 2 = \pm 10$

Either $-3x' - y' + 2 = 10$

$3x' + y' + 8 = 0 \Rightarrow \lambda = -2$

or $-3x' - y' + 2 = -10$

$3x' + y' - 12 = 0 \Rightarrow \lambda = 3$


---

## Q9 · Conic Sections · OK · PDF page 25

Let the line $y = mx$ and the ellipse $2x^2 + y^2 = 1$ intersect at a point P in the first quadrant. If the normal to this ellipse at P meets the co-ordinate axes at $\left(-\frac{1}{3\sqrt{2}}, 0\right)$ and $(0, \beta)$, then $\beta$ is equal to -

- **(A)** $\frac{2\sqrt{2}}{3}$
- **(B)** $\frac{2}{\sqrt{3}}$
- **(C)** $\frac{\sqrt{2}}{3}$ ✅
- **(D)** $\frac{2}{3}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-01-08-s1-mat-q9/1.png" alt="an ellipse centred at the origin O, wider along the x-axis, with the line y equals m x through O meeting the ellipse at P(alpha, m alpha) in the first quadrant">

Ellipse $\frac{x^2}{1/2} + \frac{y^2}{1} = 1$

Let $P = (\alpha, m\alpha)$

P lies on ellipse $2\alpha^2 + m^2\alpha^2 = 1$

$(2 + m^2)\alpha^2 = 1$ $\quad\ldots$(i)

Equation of normal at $P(\alpha, m\alpha)$

$\frac{1/2\,x}{\alpha} - \frac{y}{m\alpha} = \frac{1}{2} - 1$

$\frac{x}{2\alpha} - \frac{y}{m\alpha} = -\frac{1}{2}$

Put $y = 0 \Rightarrow x = -\alpha = -\frac{1}{3\sqrt{2}}$

$\Rightarrow \alpha = \frac{1}{3\sqrt{2}}$

From equation (i) ; $2 + m^2 = 18$

$\Rightarrow m = \pm 4$

$m = 4$ as point of intersection is in first quadrant

Put $x = 0$ in equation of normal

$y = \frac{m\alpha}{2} = \frac{4}{2} \times \frac{1}{3\sqrt{2}} = \frac{\sqrt{2}}{3}$


---

## Q10 · Relations and Functions · OK · PDF page 26

The inverse function of $f(x) = \frac{8^{2x} - 8^{-2x}}{8^{2x} + 8^{-2x}},\ x \in (-1, 1)$, is \_\_\_\_\_\_\_\_\_\_\_\_\_\_ -

- **(A)** $\frac{1}{4}(\log_8 e)\log_e\left(\frac{1 - x}{1 + x}\right)$
- **(B)** $\frac{1}{4}\log_e\left(\frac{1 + x}{1 - x}\right)$
- **(C)** $\frac{1}{4}\log_e\left(\frac{1 - x}{1 + x}\right)$
- **(D)** $\frac{1}{4}(\log_8 e)\log_e\left(\frac{1 + x}{1 - x}\right)$ ✅

**Answer:** D

**Solution:**

$f(x) = y = \frac{8^{2x} - 8^{-2x}}{8^{2x} + 8^{-2x}}$

$\Rightarrow \frac{y + 1}{y - 1} = \frac{2 \cdot 8^{2x}}{-2 \cdot 8^{-2x}}$

$\Rightarrow \frac{1 + y}{1 - y} = 8^{4x}$

$\Rightarrow \log_e\left(\frac{1 + y}{1 - y}\right) = 4x \log_e 8$

$\Rightarrow x = \frac{1}{4}\,\frac{1}{\log_e 8}\log_e\left(\frac{1 + y}{1 - y}\right)$

$x = \frac{1}{4}\log_8 e\,\log_e\left(\frac{1 + y}{1 - y}\right)$

$\Rightarrow f^{-1}(x) = \frac{1}{4}\log_8 e \cdot \log_e\left(\frac{1 + x}{1 - x}\right)$


---

## Q11 · Continuity and Differentiability · OK · PDF page 27

Let $f(x) = x\cos^{-1}(-\sin|x|),\ x \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$, then which of the following is true ?

- **(A)** $f$ is not differentiable at $x = 0$
- **(B)** $f'$ is increasing in $\left(-\frac{\pi}{2}, 0\right)$ and decreasing in $\left(0, \frac{\pi}{2}\right)$
- **(C)** $f'$ is decreasing in $\left(-\frac{\pi}{2}, 0\right)$ and increasing in $\left(0, \frac{\pi}{2}\right)$ ✅
- **(D)** $f'(0) = -\frac{\pi}{2}$

**Answer:** C

**Solution:**

$f(x) = x\cos^{-1}(-\sin|x|)$

(a) for $\frac{\pi}{2} \ge x \ge 0$

$f(x) = x\cos^{-1}(-\sin x)$

$= x(\pi - \cos^{-1}\sin x)$

$= x\left(\pi - \left(\frac{\pi}{2} - \sin^{-1}(\sin x)\right)\right)$

$= x\left(\pi - \frac{\pi}{2} + \sin^{-1}(\sin x)\right)$

$= x\left(\frac{\pi}{2} + x\right)$ $\quad${because $x \in \left[0, \frac{\pi}{2}\right]$}

(b) for $-\frac{\pi}{2} \le x \lt 0$

$f(x) = x\cos^{-1}(-\sin(-x))$

$= x\cos^{-1}\sin x$

$= x\left(\frac{\pi}{2} - \sin^{-1}(\sin x)\right)$

$= x\left(\frac{\pi}{2} - x\right)$

$f(x) = \begin{cases} x\left(\frac{\pi}{2}\right) + x^2 & x \in \left[0, \frac{\pi}{2}\right] \\ x\left(\frac{\pi}{2}\right) - x^2 & x \in \left[-\frac{\pi}{2}, 0\right) \end{cases}$

$f'(x) = \begin{cases} \frac{\pi}{2} + 2x\ ; & x \in \left(0, \frac{\pi}{2}\right) \\ \frac{\pi}{2} - 2x\ ; & x \in \left(-\frac{\pi}{2}, 0\right) \end{cases}$

$f''(x) = \begin{cases} 2\ ; & x \in \left(0, \frac{\pi}{2}\right) \\ -2\ ; & x \in \left(-\frac{\pi}{2}, 0\right) \end{cases}$

Option (1) & (4): LHD at $(x = 0) = \frac{\pi}{2}$; RHD at $(x = 0) = \frac{\pi}{2}$

$f(x)$ is differentiable at $x = 0$ and $f'(0) = \frac{\pi}{2}$.

Option (2) & (3): $f''(x) > 0$ for $x \in \left(0, \frac{\pi}{2}\right)$; $f''(x) \lt 0$ for $x \in \left(-\frac{\pi}{2}, 0\right)$

$\Rightarrow f'$ is decreasing in $\left(-\frac{\pi}{2}, 0\right)$ and increasing in $\left(0, \frac{\pi}{2}\right)$.


---

## Q12 · Sets · OK · PDF page 28

Which one of the following is a tautology ?

- **(A)** $P \vee (P \wedge Q)$
- **(B)** $Q \rightarrow (P \wedge (P \rightarrow Q))$
- **(C)** $(P \wedge (P \rightarrow Q)) \rightarrow Q$ ✅
- **(D)** $P \wedge (P \vee Q)$

**Answer:** C

**Solution:**

Option 1: $P \vee (P \wedge Q)$

Truth table, columns $P,\ Q,\ P \wedge Q,\ P \vee (P \wedge Q)$: (T, T, T, T), (T, F, F, T), (F, T, F, F), (F, F, F, F)

Option 2: $Q \rightarrow (P \wedge (P \rightarrow Q))$

$\equiv \sim Q \vee (P \wedge (P \rightarrow Q))$

$\equiv \sim Q \vee (P \wedge (\sim P \vee Q))$

$\equiv \sim Q \vee (P \wedge \sim P) \vee (P \wedge Q)$

$\equiv \sim Q \vee (f \vee (P \wedge Q))$

$\equiv \sim Q \vee (P \wedge Q)$

$\equiv (\sim Q \vee P) \wedge (\sim Q \vee Q)$

$\equiv (\sim Q \vee P) \wedge t$

$\equiv \sim Q \vee P$

Option 3: $(P \wedge (P \rightarrow Q)) \rightarrow Q$

$\equiv (P \wedge (\sim P \vee Q)) \rightarrow Q$

$\equiv ((P \wedge \sim P) \vee (P \wedge Q)) \rightarrow Q$

$\equiv (f \vee (P \wedge Q)) \rightarrow Q$

$\equiv P \wedge Q \rightarrow Q$

$\equiv \sim(P \wedge Q) \vee Q$

$\equiv (\sim P) \vee (\sim Q) \vee Q$

$\equiv (\sim P) \vee t$

$\equiv t$

Option 4: $P \wedge (P \vee Q)$

Truth table, columns $P,\ Q,\ P \vee Q,\ P \wedge (P \vee Q)$: (T, T, T, T), (T, F, T, T), (F, T, T, F), (F, F, F, F)


---

## Q13 · Three Dimensional Geometry · OK · PDF page 29

The shortest distance between the lines $\frac{x - 3}{3} = \frac{y - 8}{-1} = \frac{z - 3}{1}$ and $\frac{x + 3}{-3} = \frac{y + 7}{2} = \frac{z - 6}{4}$ is -

- **(A)** $2\sqrt{30}$
- **(B)** $\frac{7}{2}\sqrt{30}$
- **(C)** $3\sqrt{30}$ ✅
- **(D)** $3$

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-01-08-s1-mat-q13/1.png" alt="two skew lines L1 and L2 with direction vectors b1 and b2; L1 passes through A(3, 8, 3), L2 through B(-3, -7, 6), and an arrow joins A to B">

$L_1 : \frac{x - 3}{3} = \frac{y - 8}{-1} = \frac{z - 3}{1}$

$L_2 : \frac{x + 3}{-3} = \frac{y + 7}{2} = \frac{z - 6}{4}$

$S.D. = \frac{|\overrightarrow{AB} \cdot (\vec{b}_1 \times \vec{b}_2)|}{|\vec{b}_1 \times \vec{b}_2|}$

$\vec{b}_1 = 3\hat{i} - \hat{j} + \hat{k}$

$\vec{b}_2 = -3\hat{i} + 2\hat{j} + 4\hat{k}$

$\vec{b}_1 \times \vec{b}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & -1 & 1 \\ -3 & 2 & 4 \end{vmatrix} = -6\hat{i} - 15\hat{j} + 3\hat{k}$

$\overrightarrow{AB} = (-3\hat{i} - 7\hat{j} + 6\hat{k}) - (3\hat{i} + 8\hat{j} + 3\hat{k})$

$\overrightarrow{AB} = -6\hat{i} - 15\hat{j} + 3\hat{k}$

$S.D. = \frac{36 + 225 + 9}{\sqrt{36 + 225 + 9}}$

$= \sqrt{270}$

$= 3\sqrt{30}$


---

## Q14 · Vector Algebra · OK · PDF page 29

Let the volume of a parallelopiped whose coterminous edges are given by $\vec{u} = \hat{i} + \hat{j} + \lambda\hat{k}$, $\vec{v} = \hat{i} + \hat{j} + 3\hat{k}$ and $\vec{w} = 2\hat{i} + \hat{j} + \hat{k}$ be 1 cu. unit. If $\theta$ be the angle between the edges $\vec{u}$ and $\vec{w}$, then $\cos\theta$ can be -

- **(A)** $\frac{7}{6\sqrt{3}}$ ✅
- **(B)** $\frac{7}{6\sqrt{6}}$
- **(C)** $\frac{5}{3\sqrt{3}}$
- **(D)** $\frac{5}{7}$

**Answer:** A

**Solution:**

Volume of parallelopiped $= 1$

$\Rightarrow [\vec{u}\ \vec{v}\ \vec{w}] = 1$

$\begin{vmatrix} 1 & 1 & \lambda \\ 1 & 1 & 3 \\ 2 & 1 & 1 \end{vmatrix} = 1$

$|(-2) - 1(1 - 6) + \lambda(1 - 2)| = 1$

$|-2 + 5 + \lambda(-1)| = 1$

$|3 - \lambda| = 1$

$\Rightarrow \lambda = 2$ or $\lambda = 4$

For $\lambda = 2$

$\vec{u} \cdot \vec{w} = (\hat{i} + \hat{j} + 2\hat{k}) \cdot (2\hat{i} + \hat{j} + \hat{k}) = |\vec{u}||\vec{w}|\cos\theta$

$2 + 1 + 2 = \sqrt{6}\,\sqrt{6}\cos\theta$

$\cos\theta = \frac{5}{6}$

For $\lambda = 4$

$\vec{u} \cdot \vec{w} = (\hat{i} + \hat{j} + 4\hat{k}) \cdot (2\hat{i} + \hat{j} + \hat{k}) = |\vec{u}||\vec{w}|\cos\theta$

$2 + 1 + 4 = \sqrt{6}\,\sqrt{18}\cos\theta$

$\cos\theta = \frac{7}{6\sqrt{3}}$


---

## Q15 · Application of Derivatives · OK · PDF page 30

If c is a point at which Rolle's theorem holds for the function, $f(x) = \log_e\left(\frac{x^2 + \alpha}{7x}\right)$ in the interval [3, 4], where $\alpha \in R$, then $f''(c)$ is equal to -

- **(A)** $-\frac{1}{24}$
- **(B)** $-\frac{1}{12}$
- **(C)** $\frac{1}{12}$ ✅
- **(D)** $\frac{\sqrt{3}}{7}$

**Answer:** C

**Solution:**

For Rolle's theorem to be applicable in [3, 4]

$f(3) = f(4)$

$\Rightarrow \log_e\left(\frac{9 + \alpha}{21}\right) = \log_e\left(\frac{16 + \alpha}{28}\right)$

$\Rightarrow \log_e\left(\frac{9 + \alpha}{16 + \alpha} \cdot \frac{4}{3}\right) = 0$

$\Rightarrow \frac{9 + \alpha}{16 + \alpha} \cdot \frac{4}{3} = 1$

$\Rightarrow 36 + 4\alpha = 48 + 3\alpha$

$\Rightarrow \alpha = 12$

Applying Rolle's theorem $\Rightarrow c \in (3, 4)$ s.t. $f'(c) = 0$

$\frac{1(2c)}{c^2 + 12} - \frac{1}{7c} \cdot 7 = 0$

$\Rightarrow 2c^2 = c^2 + 12$

$\Rightarrow c^2 = 12$

Now $f(x) = \log_e(x^2 + 12) - \log_e 7x$

$f'(x) = \frac{2x}{x^2 + 12} - \frac{1}{x}$

$f''(x) = \frac{4x^2}{(x^2 + 12)^2} + \frac{2}{x^2 + 12} + \frac{1}{x^2}$

$f''(c) = \frac{4(12)}{(24)^2} + \frac{2}{24} + \frac{1}{12} = \frac{1}{12}$


---

## Q16 · Inverse Trigonometric Functions · NEEDS_REVIEW · PDF page 31

Let $f(x) = (\sin(\tan^{-1}x) + \sin(\cot^{-1}x))^2 - 1,\ |x| > 1$. If $\frac{dy}{dx} = \frac{1}{2}\frac{d}{dx}(\sin^{-1}(f(x)))$ and $y(\sqrt{3}) = \frac{\pi}{6}$, then $y(-\sqrt{3})$ is equal to -

- **(A)** $\frac{2\pi}{3}$
- **(B)** $\frac{5\pi}{6}$ ✅
- **(C)** $-\frac{\pi}{6}$
- **(D)** $\frac{\pi}{3}$

**Answer:** B

> ⚠️ Check NTA's final answer key and decide between option (2) and BONUS. The question is flawed: f(x) = 2x/(1 + x²) and dy/dx = −1/(1 + x²) on each of x > 1 and x < −1, but y(√3) fixes the constant only on x > 1, so y(−√3) is not determined (the source's own closing note says no option is correct). Taking one constant for both intervals gives y = −tan⁻¹x + π/2 and 5π/6 (option (2), entered); writing y = ½ sin⁻¹ f(x) + C with one C gives −π/6 (option (3)). If NTA kept (2), leave B; if it dropped the question, mark BONUS.

**Solution:**

$f(x) = (\sin(\tan^{-1}x) + \sin(\cot^{-1}x))^2 - 1$

$f(x) = \left(\frac{x}{\sqrt{1 + x^2}} + \frac{1}{\sqrt{1 + x^2}}\right)^2 - 1$

$f(x) = \left(\frac{x + 1}{\sqrt{1 + x^2}}\right)^2 - 1$

$f(x) = \frac{(x + 1)^2}{1 + x^2} - 1 = \frac{2x}{1 + x^2}$

Now, $\frac{dy}{dx} = \frac{1}{2}\frac{d}{dx}(\sin^{-1}(f(x)))$

$\sin^{-1}(f(x)) = \sin^{-1}\left(\frac{2x}{1 + x^2}\right)$

Put $x = \tan\theta$ $\quad \theta \in \left(-\frac{\pi}{2}, -\frac{\pi}{4}\right) \cup \left(\frac{\pi}{4}, \frac{\pi}{2}\right)$

$\sin^{-1}(f(x)) = \sin^{-1}(\sin 2\theta)$ $\quad 2\theta \in \left(-\pi, -\frac{\pi}{2}\right) \cup \left(\frac{\pi}{2}, \pi\right)$

$\Rightarrow \sin^{-1}(f(x)) = \begin{cases} -\pi - 2\theta & \theta \in \left(-\frac{\pi}{2}, \frac{-\pi}{4}\right) \\ \pi - 2\theta & \theta \in \left(\frac{\pi}{4}, \frac{\pi}{2}\right) \end{cases}$

$\sin^{-1}(f(x)) = \begin{cases} -\pi - 2\tan^{-1}x & x \lt -1 \\ \pi - 2\tan^{-1}x & x > 1 \end{cases}$

For $x > 1$ and $x \lt -1$

$\frac{dy}{dx} = \frac{1}{2}\frac{d}{dx}(\pm\pi - 2\tan^{-1}x)$

$= \frac{1}{2}(-2)\frac{1}{1 + x^2}$

$= -\frac{1}{1 + x^2}$

$\Rightarrow \displaystyle\int dy = \int -\frac{1}{1 + x^2}\,dx$

$y = -\tan^{-1}x + c$

Put $x = \sqrt{3}$ $\quad \frac{\pi}{6} = -\frac{\pi}{3} + c$

$c = \frac{\pi}{2}$

$y = -\tan^{-1}x + \frac{\pi}{2}$

Put $x = -\sqrt{3}$

$y = \frac{\pi}{3} + \frac{\pi}{2} = \frac{5\pi}{6}$

Note : We should use different constant of integration in two intervals

$y = \begin{cases} -\tan^{-1}x + c_1, & x > 1 \\ -\tan^{-1}x + c_2, & x \lt -1 \end{cases}$

therefore no option is correct


---

## Q17 · Statistics · OK · PDF page 32

The mean and the standard deviation (s.d.) of 10 observations are 20 and 2 respectively. Each of these 10 observations is multiplied by p and then reduced by q, where $p \ne 0$ and $q \ne 0$. If the new mean and new s.d. become half of their original values, then q is equal to -

- **(A)** $-10$
- **(B)** $-5$
- **(C)** $-20$ ✅
- **(D)** $10$

**Answer:** C

**Solution:**

Let observations are $x_1, x_2, \ldots, x_{10} \rightarrow$ mean $= 20$; S.D. $= 2$

Multiplied by p

$px_1, px_2, \ldots, px_{10} \rightarrow$ mean $= 20p$; S.D. $= |p| \cdot 2$

Reduced by q

$px_1 - q, px_2 - q, \ldots, px_{10} - q \rightarrow$ mean $= 20p - q$; S.D. $= |p| \cdot 2$

(a) $|p| \cdot 2 = 1$

$\Rightarrow |p| = \frac{1}{2}$

(b) $20p - q = 10$

$p = \frac{1}{2}$: $q = 0$

$p = -\frac{1}{2}$: $-10 - q = 10$

$\Rightarrow q = -20$


---

## Q18 · Sequences and Series · OK · PDF page 33

Let $f : R \rightarrow R$ be such that for all $x \in R$ and $(2^{1 + x} + 2^{1 - x})$, $f(x)$ and $(3^x + 3^{-x})$ are in A.P., then the minimum value of $f(x)$ is -

- **(A)** $2$
- **(B)** $3$ ✅
- **(C)** $0$
- **(D)** $4$

**Answer:** B

**Solution:**

$f : R \rightarrow R$

$2^{1 + x} + 2^{1 - x}$, $f(x)$ and $3^x + 3^{-x}$ are in A.P.

$\Rightarrow 2f(x) = 3^x + 3^{-x} + 2^{1 + x} + 2^{1 - x}$

$f(x) = \frac{3^x + 3^{-x}}{2} + \frac{2^{1 + x} + 2^{1 - x}}{2}$

A.M. $\ge$ G.M.

(a) $\frac{3^x + 3^{-x}}{2} \ge (3^x \cdot 3^{-x})^{1/2}$

$\left(\frac{3^x + 3^{-x}}{2}\right)_{\min} = 1$ at $x = 0$

(b) $\frac{2^{1 + x} + 2^{1 - x}}{2} \ge (2^2)^{1/2}$

$\left(\frac{2^{1 + x} + 2^{1 - x}}{2}\right)_{\min} = 2$ at $x = 0$

$\Rightarrow (f(x))_{\min} = 1 + 2 = 3$ at $x = 0$


---

## Q19 · Limits and Derivatives · OK · PDF page 33

$\displaystyle\lim_{x \to 0}\left(\frac{3x^2 + 2}{7x^2 + 2}\right)^{1/x^2}$ is equal to -

- **(A)** $\frac{1}{e^2}$ ✅
- **(B)** $e$
- **(C)** $e^2$
- **(D)** $\frac{1}{e}$

**Answer:** A

> ⚠️ Career Point prints answer (4), 1/e, but its own working gives e^(−2): the limit is e^lim[(1/x²)(−4x²/(7x² + 2))] = e^(−4/2) = 1/e², option (1).

**Solution:**

$\displaystyle\lim_{x \to 0}\left(\frac{3x^2 + 2}{7x^2 + 2}\right)^{1/x^2}$

$\displaystyle\lim_{x \to 0}\frac{3x^2 + 2}{7x^2 + 2} = 1 \Rightarrow$ this is $1^\infty$ indeterminate form

$\Rightarrow \displaystyle\lim_{x \to 0}\left(\frac{3x^2 + 2}{7x^2 + 2}\right)^{1/x^2} = e^{\displaystyle\lim_{x \to 0}\frac{1}{x^2}\left(\frac{3x^2 + 2}{7x^2 + 2} - 1\right)}$

$= e^{\displaystyle\lim_{x \to 0}\frac{1}{x^2}\left(\frac{-4x^2}{7x^2 + 2}\right)} = e^{-4/2} = e^{-2}$


---

## Q20 · Binomial Theorem · OK · PDF page 34

If a, b and c are the greatest values of $^{19}C_p$, $^{20}C_q$ and $^{21}C_r$ respectively, then -

- **(A)** $\frac{a}{10} = \frac{b}{11} = \frac{c}{21}$
- **(B)** $\frac{a}{11} = \frac{b}{22} = \frac{c}{42}$ ✅
- **(C)** $\frac{a}{11} = \frac{b}{22} = \frac{c}{21}$
- **(D)** $\frac{a}{10} = \frac{b}{11} = \frac{c}{42}$

**Answer:** B

**Solution:**

$(^nC_r)_{\max} = \begin{cases} ^nC_{n/2} & \text{if } n = \text{even} \\ ^nC_{\frac{n-1}{2}} \text{ or } ^nC_{\frac{n+1}{2}} & \text{if } n = \text{odd} \end{cases}$

$(^{19}C_p)_{\max} = {}^{19}C_9$ or $^{19}C_{10} = a$

$(^{20}C_p)_{\max} = {}^{20}C_{10} = b$

$(^{21}C_r)_{\max} = {}^{21}C_{10}$ or $^{21}C_{11} = c$

Now $\frac{b}{a} = \frac{^{20}C_{10}}{^{19}C_9} = \frac{20}{10}\frac{^{19}C_9}{^{19}C_9} = \frac{20}{10}$

$\frac{b}{a} = \frac{20}{10}$

$\frac{c}{b} = \frac{^{21}C_{11}}{^{20}C_{10}} = \frac{21}{11}\cdot\frac{^{20}C_{10}}{^{20}C_{10}} = \frac{21}{11}$

$\Rightarrow \frac{a}{10} = \frac{b}{20}$ $\qquad \frac{c}{21} = \frac{b}{11}$

$a = \frac{b}{2}$ $\qquad \frac{c}{21/11} = \frac{b}{1}$

$\Rightarrow a = \frac{b}{2} = \frac{c}{42/11}$

$\Rightarrow \frac{a}{11} = \frac{b}{22} = \frac{c}{42}$


---

## Q21 · Matrices · OK · PDF page 34

The number of all $3 \times 3$ matrices A, with entries from the set $\{-1, 0, 1\}$ such that the sum of the diagonal elements of $AA^T$ is 3, is \_\_\_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 672 (± 0)

**Solution:**

$A = \begin{bmatrix} a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \\ c_1 & c_2 & c_3 \end{bmatrix}\ ;\ A^T = \begin{bmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{bmatrix}$

diagonal elements of $AA^T$ are $a_1^2 + a_2^2 + a_3^2,\ b_1^2 + b_2^2 + b_3^2,\ c_1^2 + c_2^2 + c_3^2$

Sum $= (a_1^2 + a_2^2 + a_3^2) + (b_1^2 + b_2^2 + b_3^2) + (c_1^2 + c_2^2 + c_3^2) = 3$

$\Rightarrow$ three entries must be either 1 or $-1$

$\Rightarrow$ number of matrices $= {}^9C_3 \times 2 \times 2 \times 2$

$= \frac{9 \times 8 \times 7}{3 \times 2} \times 2 \times 2 \times 2$

$= 84 \times 2 \times 2 \times 2$

$= 672$


---

## Q22 · Permutations and Combinations · OK · PDF page 35

An urn contains 5 red marbles, 4 black marbles and 3 white marbles. Then the number of ways in which 4 marbles can be drawn so that at the most three of them are red is \_\_\_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 490 (± 0)

**Solution:**

5 red, 4 black and 3 white marbles,

Required cases = Total : when all 4 are red

Total selection $= {}^{12}C_4 = \frac{12 \times 11 \times 10 \times 9}{4 \times 3 \times 2 \times 1} = 495$

when all 4 are red $= {}^5C_4 = 5$

$\Rightarrow$ required ways $= 495 - 5 = 490$


---

## Q23 · Sequences and Series · OK · PDF page 35

The sum $\displaystyle\sum_{k=1}^{20}(1 + 2 + 3 + \ldots + k)$ is \_\_\_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 1540 (± 0)

**Solution:**

$S = \displaystyle\sum_{k=1}^{20} 1 + 2 + 3 + \ldots + k$

$S = \displaystyle\sum_{k=1}^{20}\frac{k(k + 1)}{2}$

$S = \displaystyle\sum_{k=1}^{20}\frac{k^2}{2} + \sum_{k=1}^{20}\frac{k}{2}$

$S = \frac{1}{2} \times \frac{20 \times 21 \times 41}{6} + \frac{1}{2} \times \frac{20 \times 21}{2}$

$S = 1540$


---

## Q24 · Complex Numbers and Quadratic Equations · OK · PDF page 35

The least positive value of 'a' for which the equation, $2x^2 + (a - 10)x + \frac{33}{2} = 2a$ has real roots is \_\_\_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

$2x^2 + (a - 10)x + \frac{33}{2} - 2a = 0$

Discriminate $\ge 0$

$(a - 10)^2 - 4\left(\frac{33}{2} - 2a\right) \cdot 2 \ge 0$

$a^2 + 100 - 20a - 132 + 16a \ge 0$

$a^2 - 4a - 32 \ge 0$

$(a - 8)(a + 4) \ge 0$

$a \in (-\infty, -4] \cup [8, \infty)$

least positive $a = 8$


---

## Q25 · Application of Derivatives · OK · PDF page 36

Let the normal at a point P on the curve $y^2 - 3x^2 + y + 10 = 0$ intersect the y-axis at $\left(0, \frac{3}{2}\right)$. If m is the slope of the tangent at P to the curve, then $|m|$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

curve : $y^2 - 3x^2 + y + 10 = 0$

Let P be $(x_1, y_1)$

$2y\frac{dy}{dx} - 6x + \frac{dy}{dx} = 0$

$\frac{dy}{dx} = \frac{6x}{2y + 1}$

Slope of tangent at $P = \frac{6x_1}{2y_1 + 1}$

Slope of normal at $P = -\frac{2y_1 + 1}{6x_1}$

Equation of normal $(y - y_1) = -\left(\frac{2y_1 + 1}{6x_1}\right)(x - x_1)$

Put $x = 0$

$y - y_1 = \frac{x_1(2y_1 + 1)}{6x_1}$

$y = y_1 + \frac{2y_1 + 1}{6} = \frac{3}{2}$

$\Rightarrow y_1 = 1$

Put $y_1 = 1$ in equation of curve, then we get $x_1 = \pm 2$

$|m| =$ slope of tangent

$= \left|\frac{6x_1}{2y_1 + 1}\right| = \frac{12}{3} = 4$
