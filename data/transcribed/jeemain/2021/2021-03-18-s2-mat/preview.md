# 18 Mar 2021 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-03-18-s2/resonance_Mathematics.pdf`


---

## Q1 · Conic Sections · OK · PDF page 2

Let $S_1: x^2 + y^2 = 9$ and $S_2: (x - 2)^2 + y^2 = 1$. Then the locus of center of a variable circle S which touches $S_1$ internally and $S_2$ externally always passes through the points:

- **(A)** $(1, \pm 2)$
- **(B)** $\left(0, \pm\sqrt{3}\right)$
- **(C)** $\left(2, \pm\frac{3}{2}\right)$ ✅
- **(D)** $\left(\frac{1}{2}, \pm\frac{\sqrt{5}}{2}\right)$

**Answer:** C

**Solution:**

$C_1(0,0),\ r_1 = 3$

$C_2(2,0),\ r_2 = 1$

Let centre of variable circle be $P(h, k)$ and radius be $r$.

From the given data it is clear that given circles touch each other internally so variable circle touches $S_1$ internally and $S_2$ externally as shown in diagram

<img src="images/jeemain-2021-03-18-s2-mat-q1/1.png" alt="Two circles centred at C1 at the origin (radius 3) and C2 at (2, 0) (radius 1), with a variable circle of centre P touching the big circle internally and the small circle externally">

Clearly $PC_1 = 3 - r$ and $PC_2 = 1 + r$ and $C_1C_2 = 2$

$\Rightarrow PC_1 + PC_2 = 4 \gt C_1C_2$

$\Rightarrow$ Locus of P is an ellipse whose foci are $C_1$ and $C_2$

And major axis is $2a = 4$ and $2ae = C_1C_2 = 2$

$\Rightarrow e = \frac{1}{2}$

$\Rightarrow b^2 = 4\left(1 - \frac{1}{4}\right) = 3$

Centre is mid point of $C_1(0,0)$ and $C_2(2,0)$

Centre of ellipse is $(1, 0)$

$\Rightarrow \frac{(x - 1)^2}{4} + \frac{y^2}{3} = 1$ is equation of locus of centre of variable circle

$\Rightarrow$ Now by cross checking the options


---

## Q2 · Continuity and Differentiability · OK · PDF page 3

Let $f: \mathbb{R} \to \mathbb{R}$ be function defined as

$f(x) = \begin{cases} \dfrac{\sin(a + 1)x + \sin 2x}{2x} & , \text{if } x \lt 0 \\ b & , \text{if } x = 0 \\ \dfrac{\sqrt{x + bx^3} - \sqrt{x}}{bx^{5/2}} & , \text{if } x \gt 0 \end{cases}$

If f is continuous at $x = 0$, then the value of $a + b$ is equal to:

- **(A)** -2
- **(B)** $-\frac{3}{2}$ ✅
- **(C)** $-\frac{5}{2}$
- **(D)** -3

**Answer:** B

**Solution:**

at $x = 0$, L.H.L. = R.H.L. = $f(0)$

$\Rightarrow$ L.H.L. $= \lim_{x \to 0^-}\left(\frac{\sin((a + 1)x)(a + 1)}{(a + 1)2x} + \frac{\sin 2x}{2x}\right)$

$= \frac{a + 1}{2} + 1$ ........(1)

$\Rightarrow$ R.H.L. $= \lim_{x \to 0^+}\frac{\sqrt{x + bx^3} - \sqrt{x}}{bx^{5/2}}$

$= \lim_{x \to 0^+}\frac{\sqrt{1 + bx^2} - 1}{bx^2} = \lim_{x \to 0^+}\frac{\left(1 + \frac{1}{2}bx^2 + \ldots\right) - 1}{bx^2}$

R.H.L. $= \frac{1}{2}$ ........(2)

R.H.L. = L.H.L. = $f(0) = b$

using equation (1) and equation (2)

$\frac{a + 1}{2} + 1 = \frac{1}{2} = b$

$\Rightarrow a = -2,\ b = \frac{1}{2}$

Then the value of $a + b = -\frac{3}{2}$


---

## Q3 · Vector Algebra · OK · PDF page 4

In a triangle ABC, if $|\overrightarrow{BC}| = 8,\ |\overrightarrow{CA}| = 7,\ |\overrightarrow{AB}| = 10$, then the projection of the vector $\overrightarrow{AB}$ on $\overrightarrow{AC}$ is equal to :

- **(A)** $\frac{115}{16}$
- **(B)** $\frac{25}{4}$
- **(C)** $\frac{85}{14}$ ✅
- **(D)** $\frac{127}{20}$

**Answer:** C

**Solution:**

Projection of AB on AC is $= AB\cos\theta$

$\Rightarrow 10\cos\theta$

<img src="images/jeemain-2021-03-18-s2-mat-q3/1.png" alt="Triangle ABC with AB = 10, BC = 8, AC = 7 and the angle theta marked at vertex A">

$= 10\left[\frac{10^2 + 7^2 - 8^2}{2 \times 7 \times 10}\right]$

$= \frac{85}{14}$


---

## Q4 · Relations and Functions · OK · PDF page 4

Let $f: \mathbb{R} - \{3\} \to \mathbb{R} - \{1\}$ be defined by $f(x) = \frac{x - 2}{x - 3}$.

Let $g: \mathbb{R} \to \mathbb{R}$ be given as $g(x) = 2x - 3$. Then, the sum of all the values of x for which $f^{-1}(x) + g^{-1}(x) = \frac{13}{2}$ is equal to.

- **(A)** 3
- **(B)** 5 ✅
- **(C)** 2
- **(D)** 7

**Answer:** B

**Solution:**

$y = \frac{x - 2}{x - 3} \Rightarrow xy - 3y = x - 2$

$x(y - 1) = 3y - 2$

$f^{-1}(x) = \frac{3x - 2}{x - 1}$

$g^{-1}(x) = \frac{x + 3}{2}$

$\frac{3x - 2}{x - 1} + \frac{x + 3}{2} = \frac{13}{2}$

$x^2 + 8x - 7 = 13(x - 1)$

$x^2 - 5x - 6 = 0$

Sum = 5


---

## Q5 · Statistics · OK · PDF page 5

Let in a series of 2n observations, half of them are equal to a and remaining half are equal to $-a$. Also by adding a constant b in each of these observations, the mean and standard deviation of new set become 5 and 20, respectively. Then the value of $a^2 + b^2$ is equal to :

- **(A)** 925
- **(B)** 425 ✅
- **(C)** 250
- **(D)** 650

**Answer:** B

**Solution:**

Mean $= 5 = \frac{(a + b + \ldots + a + b) \times n + ((-a + b) + \ldots + (-a + b))n}{2n}$

$b = 5$

SD $= \sqrt{\frac{\sum(x_i - \bar{x})^2}{2n}}$

$= \sqrt{\frac{(a + b - 5)^2 + \ldots + (a + b - 5)^2 + (-a + b - 5)^2 + \ldots + (-a + b - 5)^2}{2n}}$

$= \sqrt{\frac{a^2 + \ldots + a^2 + a^2 \ldots + a^2}{2n}} = \sqrt{\frac{2na^2}{2n}} = \sqrt{a^2}$

$400 = a^2$

$b^2 = 25 \Rightarrow a^2 + b^2 = 425$


---

## Q6 · Sets · OK · PDF page 5

If p and q are two statements, then which of the following compound statement is a tautology ?

- **(A)** $((p \to q) \wedge {\sim} q) \to p$
- **(B)** $((p \to q) \wedge {\sim} q) \to q$
- **(C)** $((p \to q) \wedge {\sim} q) \to (p \wedge q)$
- **(D)** $((p \to q) \wedge {\sim} q) \to {\sim} p$ ✅

**Answer:** D

> ⚠️ The taxonomy has no Mathematical Reasoning chapter; filed under Sets.

**Solution:**

(1) $((p \to q) \wedge {\sim} q) \to p$

$\equiv (({\sim} p \vee q) \wedge {\sim} q) \to p$

$\equiv (({\sim} p \wedge {\sim} q) \vee (q \wedge {\sim} q)) \to p$

$\equiv ({\sim} p \wedge {\sim} q) \to p$

$\equiv (p \vee q) \vee p \equiv (p \vee q)$

(2) $((p \to q) \wedge {\sim} q) \to q$

$\equiv ({\sim} p \wedge {\sim} q) \to q$

$\equiv (p \vee q) \vee q \equiv p \vee q$

(3) $((p \to q) \wedge {\sim} q) \to p \wedge q$

$\equiv (p \vee q) \vee (p \wedge q)$

$\equiv ((p \vee q) \vee p) \wedge ((p \vee q) \vee q)$

$\equiv (p \vee q) \wedge (p \vee q)$

$\equiv (p \vee q)$

(4) $((p \to q) \wedge {\sim} q) \to {\sim} p$

$\equiv (p \vee q) \vee {\sim} p$

$\equiv t$


---

## Q7 · Application of Integrals · OK · PDF page 6

The area bounded by the curve $4y^2 = x^2(4 - x)(x - 2)$ is equal to:

- **(A)** $\frac{3\pi}{8}$
- **(B)** $\frac{\pi}{16}$
- **(C)** $\frac{\pi}{8}$
- **(D)** $\frac{3\pi}{2}$ ✅

**Answer:** D

**Solution:**

Domain of $4y^2 = x^2(4 - x)(x - 2)$ is $x \in [2, 4]$

<img src="images/jeemain-2021-03-18-s2-mat-q7/1.png" alt="The curve is a closed loop in the x-y plane lying between the points (2, 0) and (4, 0) on the x-axis">

Area of loop $= 2 \cdot \frac{1}{2}\int_2^4 x\sqrt{(4 - x)(x - 2)}\,dx$

Put $x = 4\sin^2\theta + 2\cos^2\theta$

$dx = 4\sin\theta\cos\theta\,d\theta$

$= \int_0^{\pi/2} 32\sin^4\theta\cos^2\theta\,d\theta + 16\int_0^{\pi/2}\sin^2\theta\cos^4\theta\,d\theta$

Using Walli's formula

$= 32\cdot\frac{3\cdot 1\cdot 1}{6\cdot 4\cdot 2}\cdot\frac{\pi}{2} + 16\cdot\frac{3\cdot 1\cdot 1}{6\cdot 4\cdot 2}\cdot\frac{\pi}{2} = \pi + \frac{\pi}{2} = \frac{3\pi}{2}$


---

## Q8 · Trigonometric Functions · OK · PDF page 6

If $15\sin^4\alpha + 10\cos^4\alpha = 6$, for some $\alpha \in \mathbb{R}$, then the value of $27\sec^6\alpha + 8\operatorname{cosec}^6\alpha$ is equal to:

- **(A)** 350
- **(B)** 400
- **(C)** 250 ✅
- **(D)** 500

**Answer:** C

**Solution:**

$15\sin^4\alpha + 10\cos^4\alpha = 6$ ...........(1)

after dividing equation (1) by $\cos^4\alpha$

$\Rightarrow 15\tan^4\alpha + 10 = 6\sec^4\alpha$

Let $\tan\alpha = t$

$\Rightarrow 15t^4 + 10 = 6(1 + t^2)^2$

$\Rightarrow 9t^4 - 12t^2 + 4 = 0$

$\Rightarrow (3t^2 - 2)^2 = 0$

$\tan^2\alpha = \frac{2}{3} \Rightarrow \cos^2\alpha = \frac{3}{5}$ and $\sin^2\alpha = \frac{2}{5}$

So, $27\sec^6\alpha + 8\operatorname{cosec}^6\alpha$

$= 27\left(\frac{5}{3}\right)^3 + 8 \times \left(\frac{5}{2}\right)^3 \Rightarrow 125 + 125 = 250$


---

## Q9 · Application of Derivatives · OK · PDF page 7

Let a tangent be drawn to the ellipse $\frac{x^2}{27} + y^2 = 1$ at $(3\sqrt{3}\cos\theta, \sin\theta)$ where $\theta \in \left(0, \frac{\pi}{2}\right)$.

Then the value of $\theta$ such that the sum of intercepts on axes made by this tangent is minimum is equal to :

- **(A)** $\frac{\pi}{6}$ ✅
- **(B)** $\frac{\pi}{4}$
- **(C)** $\frac{\pi}{8}$
- **(D)** $\frac{\pi}{3}$

**Answer:** A

**Solution:**

$\frac{x}{3\sqrt{3}}\cos\theta + y\sin\theta = 1$

$P = (3\sqrt{3}\cos\theta, \sin\theta)$

$A(3\sqrt{3}\sec\theta, 0)\ B(0, \operatorname{cosec}\theta)$

$S = \text{Sum} = 3\sqrt{3}\sec\theta + \operatorname{cosec}\theta$

$\frac{dS}{d\theta} = 3\sqrt{3}\sec\theta\tan\theta - \operatorname{cosec}\theta\cot\theta = 0$

$\frac{3\sqrt{3}\sin\theta}{\cos^2\theta} = \frac{\cos\theta}{\sin^2\theta}$

$\tan^3\theta = \frac{1}{3\sqrt{3}} \Rightarrow \theta = \frac{\pi}{6}$


---

## Q10 · Straight Lines · OK · PDF page 7

Let the centroid of an equilateral triangle ABC be at the origin. Let one of the sides of the equilateral triangle be along the straight line $x + y = 3$. If R and r be the radius of circumcircle and incircle respectively of $\triangle ABC$, then $(R + r)$ is equal to:

- **(A)** $\frac{9}{\sqrt{2}}$ ✅
- **(B)** $3\sqrt{2}$
- **(C)** $7\sqrt{2}$
- **(D)** $2\sqrt{2}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-03-18-s2-mat-q10/1.png" alt="Equilateral triangle ABC with the centroid at the origin (0,0), side BC along x + y = 3, circumradius R drawn from the centroid to B, inradius r drawn perpendicular to BC, and the angle 30 degrees marked at B">

$r = \left|\frac{0 + 0 - 3}{\sqrt{2}}\right| = \frac{3}{\sqrt{2}}$

In equilateral triangle

$\frac{r}{R} = \sin 30^\circ = \frac{1}{2}$

$2r = R$ so, $r + R = 3r = \frac{9}{\sqrt{2}}$


---

## Q11 · Trigonometric Functions · OK · PDF page 8

A pole stands vertically inside a triangular park ABC. Let the angle of elevation of the top of the pole from each corner of the park be $\frac{\pi}{3}$. If the radius of the circumcircle of $\triangle ABC$ is 2, then the height of the pole is equal to:

- **(A)** $\sqrt{3}$
- **(B)** $\frac{1}{\sqrt{3}}$
- **(C)** $2\sqrt{3}$ ✅
- **(D)** $\frac{2\sqrt{3}}{3}$

**Answer:** C

**Solution:**

$\tan\frac{\pi}{3} = \frac{PO}{OC}$

<img src="images/jeemain-2021-03-18-s2-mat-q11/1.png" alt="Triangular park ABC with the foot O of the pole at its circumcentre, OC = 2, the pole PO of height h standing at O, and the angle of elevation pi/3 marked at C">

$\Rightarrow \sqrt{3} = \frac{h}{2}$

$\Rightarrow h = 2\sqrt{3}$


---

## Q12 · Determinants · OK · PDF page 8

Let the system of linear equations

$4x + \lambda y + 2z = 0$

$2x - y + z = 0$

$\mu x + 2y + 3z = 0,\ \lambda, \mu \in \mathbb{R}$.

has a non-trivial solution. Then which of the following is true?

- **(A)** $\lambda = 3,\ \mu \in \mathbb{R}$
- **(B)** $\mu = -6,\ \lambda \in \mathbb{R}$
- **(C)** $\lambda = 2,\ \mu \in \mathbb{R}$
- **(D)** $\mu = 6,\ \lambda \in \mathbb{R}$ ✅

**Answer:** D

**Solution:**

$\Delta = 0$

$\Rightarrow \begin{vmatrix} 4 & \lambda & 2 \\ 2 & -1 & 1 \\ \mu & 2 & 3 \end{vmatrix} = 0$

$\Rightarrow 4(-3 - 2) - \lambda(6 - \mu) + 2(4 + \mu) = 0$

$\Rightarrow -\lambda(6 - \mu) - 2(6 - \mu) = 0$

$\Rightarrow (6 - \mu)(\lambda + 2) = 0$

$\lambda = -2$ and $\mu \in \mathbb{R}$ or $\mu = 6$ and $\lambda \in \mathbb{R}$


---

## Q13 · Conic Sections · OK · PDF page 8

Consider a hyperbola $H: x^2 - 2y^2 = 4$. Let the tangent at a point $P(4, \sqrt{6})$ meet the x-axis at Q and latus rectum at $R(x_1, y_1),\ x_1 \gt 0$. If F is a focus of H which is nearer to the point P, then the area of $\triangle QFR$ is equal to.

- **(A)** $\frac{7}{\sqrt{6}} - 2$ ✅
- **(B)** $4\sqrt{6} - 1$
- **(C)** $\sqrt{6} - 1$
- **(D)** $4\sqrt{6}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2021-03-18-s2-mat-q13/1.png" alt="Hyperbola with the tangent at P(4, root 6) meeting the x-axis at Q(1, 0) and the latus rectum x = root 6 at R(root 6, 2(root 6 - 1)/root 6); the focus F(root 6, 0) is marked">

$\frac{x^2}{4} - \frac{y^2}{2} = 1 \Rightarrow a = 2,\ b = \sqrt{2},\ \Rightarrow e = \sqrt{1 + \frac{1}{2}} = \sqrt{\frac{3}{2}}$

So focus $(\pm ae, 0) = (\pm\sqrt{6}, 0)$

Equation of tangent at $(4, \sqrt{6})$ is $4x - 2\sqrt{6}y = 4$

$\Rightarrow 2x - \sqrt{6}y = 2$

$\Rightarrow Q(1, 0)$

Equation of corresponding latus rectum is:

$x = \sqrt{6}$

$\Rightarrow R\left(\sqrt{6}, \frac{2(\sqrt{6} - 1)}{\sqrt{6}}\right)$

Area of triangle $QFR = \frac{1}{2}(QF)(RF)$

$= \frac{1}{2}(\sqrt{6} - 1)\frac{2(\sqrt{6} - 1)}{\sqrt{6}} = \frac{(\sqrt{6} - 1)^2}{\sqrt{6}} = \left(\frac{7}{\sqrt{6}} - 2\right)$


---

## Q14 · Integrals · OK · PDF page 9

Let $g(x) = \int_0^x f(t)\,dt$, where f is continuous function in [0, 3] such that $\frac{1}{3} \le f(t) \le 1$ for all $t \in [0, 1]$ and $0 \le f(t) \le \frac{1}{2}$ for all $t \in (1, 3]$. The largest possible interval in which g(3) lies is :

- **(A)** $\left[-\frac{3}{2}, -1\right]$
- **(B)** [1, 3]
- **(C)** $\left[\frac{1}{3}, 2\right]$ ✅
- **(D)** $\left[-1, -\frac{1}{2}\right]$

**Answer:** C

**Solution:**

$g(x) = \int_0^x f(t)\,dt$

$g(3) = \int_0^3 f(t)\,dt = \int_0^1 f(t)\,dt + \int_1^3 f(t)\,dt$

$\int_0^1 \frac{1}{3}dt + \int_1^3 0\,dt \le g(3) \le \int_0^1 1\,dt + \int_1^3 \frac{1}{2}dt$

$\Rightarrow \frac{1}{3} \le g(3) \le 1 + 1$

$\Rightarrow \frac{1}{3} \le g(3) \le 2$


---

## Q15 · Sequences and Series · OK · PDF page 10

Let $S_1$ be the sum of first 2n terms of an arithmetic progression. Let $S_2$ be the sum of first 4n terms of the same arithmetic progression. If $(S_2 - S_1)$ is 1000, then the sum of the first 6n terms of the arithmetic progression is equal to:

- **(A)** 3000 ✅
- **(B)** 7000
- **(C)** 1000
- **(D)** 5000

**Answer:** A

**Solution:**

AP $\to S_{4n} - S_{2n} = 1000$, $S_{6n} = ?$

$\Rightarrow \frac{4n}{2}(2a + (4n - 1)d) - \frac{2n}{2}(2a + (2n - 1)d) = 1000$

$\Rightarrow 2n[(2a + (4n - 1)d] - n[(2a + (2n - 1)d)] = 1000$

$\Rightarrow 2an + n(8n - 2 - 2n + 1)d = 1000$

$\Rightarrow 2an + n(6n - 1)d = 1000 \Rightarrow n[(2a + (6n - 1)d] = 1000$

$S_{6n} = \frac{6n}{2}(2a + (6n - 1)d) = 3000$


---

## Q16 · Probability · OK · PDF page 10

Let in a Binomial distribution, consisting of 5 independent trials, probabilities of exactly 1 and 2 successes are 0.4096 and 0.2048 respectively. Then the probability of getting exactly 3 successes is equal to:

- **(A)** $\frac{128}{625}$
- **(B)** $\frac{80}{243}$
- **(C)** $\frac{40}{243}$
- **(D)** $\frac{32}{625}$ ✅

**Answer:** D

**Solution:**

${}^5C_1\,p^1q^4 = 0.4096$ ..................(1)

${}^5C_2\,p^2q^3 = 0.2048$ ..................(2)

$\frac{(1)}{(2)} \Rightarrow \frac{q}{2p} = 2 \Rightarrow q = 4p$

$p = \frac{1}{5},\ q = \frac{4}{5}$

$P(\text{Exactly } 3) = {}^5C_3\left(\frac{1}{5}\right)^3\left(\frac{4}{5}\right)^2 = \frac{160}{125 \times 25} = \frac{32}{625}$


---

## Q17 · Differential Equations · OK · PDF page 11

Let $y = y(x)$ be the solution of the differential equation $\frac{dy}{dx} = (y + 1)\left((y + 1)e^{x^2/2} - x\right),\ 0 \lt x \lt 2.1$, with $y(2) = 0$. Then the value of $\frac{dy}{dx}$ at $x = 1$ is equal to

- **(A)** $\frac{-e^{3/2}}{(e^2 + 1)^2}$ ✅
- **(B)** $\frac{e^{5/2}}{(1 + e^2)^2}$
- **(C)** $\frac{-2e^2}{(1 + e^2)^2}$
- **(D)** $\frac{5e^{1/2}}{(e^2 + 1)^2}$

**Answer:** A

**Solution:**

$\frac{dy}{dx} = (y + 1)[(y + 1)e^{x^2/2} - x]$ ....(1)

$\frac{dy}{dx} + x(y + 1) = (y + 1)^2 e^{x^2/2}$

$\frac{1}{(y + 1)^2}\frac{dy}{dx} + \frac{1}{y + 1}\cdot x = e^{x^2/2}$

Let $\frac{1}{y + 1} = t \Rightarrow -\frac{1}{(y + 1)^2}\frac{dy}{dx} = \frac{dt}{dx}$

$\Rightarrow -\frac{dt}{dx} + tx = e^{x^2/2}$

$\Rightarrow \frac{dt}{dx} + (-x)\cdot t = -e^{x^2/2}$

I.F. $= e^{-\int x\,dx} = e^{-x^2/2}$

Now solution of differential equation is,

$\Rightarrow t\cdot e^{-x^2/2} = -\int e^{-x^2/2}\cdot e^{x^2/2}dx + c$

$\Rightarrow \left(\frac{1}{y + 1}\right)e^{-x^2/2} = -x + c$

$\because y(2) = 0 \Rightarrow e^{-2} = -2 + c$

$\Rightarrow c = e^{-2} + 2$

Now at $x = 1$

$\frac{1}{y + 1}e^{-1/2} = -1 + e^{-2} + 2$

$y + 1 = \frac{e^{-1/2}}{1 + e^{-2}}$

Now put value of $y + 1$ in equation 1

$y'(1) = \frac{e^{-1/2}}{1 + e^{-2}}\left(\frac{e^{-1/2}}{1 + e^{-2}}e^{1/2} - 1\right) \Rightarrow \frac{e^{-1/2}}{1 + e^{-2}}\left(\frac{1 - 1 - e^{-2}}{1 + e^{-2}}\right)$

$\Rightarrow \frac{-(e^{-5/2})}{(1 + e^{-2})^2} \Rightarrow \frac{-e^{3/2}}{(e^2 + 1)^2}$


---

## Q18 · Complex Numbers and Quadratic Equations · OK · PDF page 12

Let a complex number be $w = 1 - \sqrt{3}i$. Let another complex number z be such that $|zw| = 1$ and $\arg(z) - \arg(w) = \frac{\pi}{2}$. Then the area of the triangle with vertices origin, z and w is equal to:

- **(A)** 4
- **(B)** $\frac{1}{2}$ ✅
- **(C)** $\frac{1}{4}$
- **(D)** 2

**Answer:** B

**Solution:**

$|w| = 2,\ |z| = \frac{1}{|w|} = \frac{1}{2}$

<img src="images/jeemain-2021-03-18-s2-mat-q18/1.png" alt="Argand diagram with the origin 0, the point z at distance 1/2 from the origin, and the point w(1, -root 3) at distance 2, with a right angle (pi/2) at the origin between them">

Area of $\Delta = \frac{1}{2}\cdot\frac{1}{2} \times 2 = \frac{1}{2}$


---

## Q19 · Vector Algebra · OK · PDF page 12

Let $\vec{a}$ and $\vec{b}$ be two non-zero vectors perpendicular to each other and $|\vec{a}| = |\vec{b}|$. If $|\vec{a} \times \vec{b}| = |\vec{a}|$, then the angle between the vectors $\left(\vec{a} + \vec{b} + (\vec{a} \times \vec{b})\right)$ and $\vec{a}$ is equal to:

- **(A)** $\cos^{-1}\left(\frac{1}{\sqrt{2}}\right)$
- **(B)** $\cos^{-1}\left(\frac{1}{\sqrt{3}}\right)$ ✅
- **(C)** $\sin^{-1}\left(\frac{1}{\sqrt{3}}\right)$
- **(D)** $\sin^{-1}\left(\frac{1}{\sqrt{6}}\right)$

**Answer:** B

**Solution:**

$|\vec{a} \times \vec{b}| = |\vec{a}| = |\vec{b}|$

$\cos\theta = \frac{\vec{a}\cdot\left(\vec{a} + \vec{b} + (\vec{a} \times \vec{b})\right)}{|\vec{a}||\vec{a} + \vec{b} + \vec{a} \times \vec{b}|}$

Let $|\vec{a}| = K = |\vec{b}|$

$\cos\theta = \frac{K^2 + 0 + 0}{K \times \sqrt{K^2 + K^2 + K^2}} = \frac{K^2}{K^2\sqrt{3}}$

$\theta = \cos^{-1}\left(\frac{1}{\sqrt{3}}\right)$


---

## Q20 · Relations and Functions · OK · PDF page 13

Define a relation R over a class of $n \times n$ real matrices A and B as $\text{``}ARB$ iff there exists a non-singular matrix P such that $PAP^{-1} = B\text{''}$. Then which of the following is true?

- **(A)** R is symmetric, transitive but not reflexive
- **(B)** R is reflexive, transitive but not symmetric
- **(C)** R is reflexive, symmetric but not transitive
- **(D)** R is an equivalence relation ✅

**Answer:** D

**Solution:**

For reflexive relation:

$\forall (A, A) \in R$ for matrix P

$\Rightarrow A = PAP^{-1}$ is true for $P = I$

So, R is reflexive relation.

For symmetric relation:

Let $(A, B) \in R$ for matrix P

$\Rightarrow A = PBP^{-1}$

After pre multiply by $P^{-1}$ and post multiply by P.

$P^{-1}AP = B$

So, $(B, A) \in R$ for matrix $P^{-1}$

So, R is symmetric relation.

For transitive relation: Let ARB and BRC

So, $A = PBP^{-1}$ and $B = PCP^{-1}$

Now, $A = P(PCP^{-1})P^{-1}$

$A = (P)^2 C(P^{-1})^2$

$A = (P)^2 C(P^2)^{-1}$

So, $(A, C) \in R$ for matrix $P^2$

So, R is transitive relation.

$\therefore$ R is equivalence relation.


---

## Q21 · Differential Equations · OK · PDF page 13

Let $y = y(x)$ be the solution of the differential equation $x\,dy - y\,dx = \sqrt{(x^2 - y^2)}\,dx,\ x \ge 1$, with $y(1) = 0$. If the area bounded by the line $x = 1,\ x = e^\pi,\ y = 0$ and $y = y(x)$ is $\alpha e^{2\pi} + \beta$, then the value of $10(\alpha + \beta)$ is equal to \_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$\frac{x\,dy - y\,dx}{x^2} = \frac{\sqrt{1 - \left(\frac{y}{x}\right)^2}}{x}dx$

$\Rightarrow d\left(\frac{y}{x}\right) = \frac{1}{x}\sqrt{1 - \left(\frac{y}{x}\right)^2}\,dx \Rightarrow \int\frac{d(y/x)}{\sqrt{1 - \left(\frac{y}{x}\right)^2}} = \int\frac{1}{x}dx \Rightarrow \sin^{-1}\left(\frac{y}{x}\right) = \ln x + C$

$\because y(1) = 0,\ C = 0 \Rightarrow y = x\sin(\ln x)$

area $(A) = \int_1^{e^\pi} x\sin(\ln x)\,dx$

Let $\ln x = t \Rightarrow x = e^t \Rightarrow dx = e^t\,dt$

Area $(A) = \int_0^\pi e^t\sin t\,e^t\,dt = \int_0^\pi e^{2t}\sin t\,dt$

$= \left[\frac{e^{2t}}{(2)^2 + (1)^2}(2\sin t - \cos t)\right]_0^\pi = \frac{1}{5}[e^{2\pi}(+1) - (-1)] = \frac{e^{2\pi} + 1}{5} = e^{2\pi}\alpha + \beta \Rightarrow \alpha = \beta = \frac{1}{5}$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 14

Let the mirror image of the point $(1, 3, a)$ with respect to the plane $\vec{r}\cdot\left(2\hat{i} - \hat{j} + \hat{k}\right) - b = 0$ be $(-3, 5, 2)$. Then the value of $|a + b|$ is equal to \_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

Equation of plane : $2x - y + z - b = 0$

Let $P(1, 3, a)$ and its image $P'(-3, 5, 2)$

now mid point of $PP'$ is $Q\left(-1, 4, \frac{a + 2}{2}\right)$ which lies on plane

So

$-2 - 4 + \frac{a + 2}{2} - b = 0$

$-12 + a + 2 - 2b = 0$

$a - 2b = 10$ .......(1)

Now, direction ratio of $PP' = -4, 2, 2 - a$ which is parallel to perpendicular of plane

so, $-\frac{4}{2} = \frac{2}{-1} = \frac{2 - a}{1}$

$\Rightarrow a = 4 \Rightarrow 4 - 2b = 10 \Rightarrow b = -3$

$\Rightarrow |a + b| = 1$


---

## Q23 · Binomial Theorem · OK · PDF page 14

The term independent of x in the expansion of $\left[\frac{x + 1}{x^{2/3} - x^{1/3} + 1} - \frac{x - 1}{x - x^{1/2}}\right]^{10}$, $x \ne 1$, is equal to \_\_\_\_\_\_.


**Answer:** 210 (± 0)

**Solution:**

$\left(\left(x^{1/3} + 1\right) - \left(\frac{\sqrt{x} + 1}{\sqrt{x}}\right)\right)^{10}$

$\left(x^{1/3} - x^{-1/2}\right)^{10}$

$T_{r+1} = {}^{10}C_r\left(x^{1/3}\right)^{10 - r}\left(-x^{-1/2}\right)^r$

$\frac{10 - r}{3} - \frac{r}{2} = 0 \Rightarrow 20 - 2r - 3r = 0$

$\Rightarrow r = 4$

$T_5 = {}^{10}C_4 = \frac{10 \times 9 \times 8 \times 7}{4 \times 3 \times 2 \times 1} = 210$


---

## Q24 · Binomial Theorem · OK · PDF page 15

Let ${}^nC_r$ denote the binomial coefficient of $x^r$ in the expansion of $(1 + x)^n$. If $\sum_{k=0}^{10}(2^2 + 3k)\,{}^{n}C_k = \alpha\cdot 3^{10} + \beta\cdot 2^{10},\ \alpha, \beta \in \mathbb{R}$, then $\alpha + \beta$ is equal to \_\_\_\_\_\_.


**Answer:** 19 (± 0)

**Solution:**

$\sum_{k=0}^{10}(2^2 + 3k)\cdot{}^nC_k = 4\sum_{k=0}^{10}{}^nC_k + 3\sum_{k=0}^{10}k\cdot{}^nC_k$

$\Rightarrow 4 \times 2^n + 3 \times n\sum_{k=1}^{10}{}^{n-1}C_{k-1}$

$\Rightarrow 4 \times 2^n + 3n \times 2^{n-1}$

$\left(4 + \frac{3n}{2}\right)2^n + 0 \times 3^n$

$n = 10$

$\alpha = 0$

$\beta = 19$

$\alpha + \beta = 19$


---

## Q25 · Three Dimensional Geometry · OK · PDF page 15

Let P be a plane containing the line $\frac{x - 1}{3} = \frac{y + 6}{4} = \frac{z + 5}{2}$ and parallel to the line $\frac{x - 3}{4} = \frac{y - 2}{-3} = \frac{z + 5}{7}$. If the point $(1, -1, \alpha)$ lies on the plane P, then the value of $|5\alpha|$ is equal to \_\_\_\_\_\_.


**Answer:** 38 (± 0)

**Solution:**

Equation of plane is

$\begin{vmatrix} x - 1 & y + 6 & z + 5 \\ 3 & 4 & 2 \\ 4 & -3 & 7 \end{vmatrix} = 0$

This plane passes through $(1, -1, \alpha)$

$\begin{vmatrix} 0 & 5 & \alpha + 5 \\ 3 & 4 & 2 \\ 4 & -3 & 7 \end{vmatrix} = 0$

$\Rightarrow -5(21 - 8) + (\alpha + 5)(-9 - 16) = 0$

$\Rightarrow 25\alpha = -190$

$\Rightarrow |5\alpha| = 38$


---

## Q26 · Matrices · OK · PDF page 16

Let I be an identity matrix of order $2 \times 2$ and $P = \begin{bmatrix} 2 & -1 \\ 5 & -3 \end{bmatrix}$. Then the value of $n \in \mathbb{N}$ for which $P^n = 5I - 8P$ is equal to \_\_\_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

$\begin{vmatrix} 2 - \lambda & -1 \\ 5 & -3 - \lambda \end{vmatrix} = 0 \Rightarrow (2 - \lambda)(\lambda + 3) - 5 = 0$

$= \lambda^2 + \lambda - 1 = 0$ (by Cayley Hamilton theorem)

$P^2 + P - I = O$

$P^3 = P - P^2 = P - (I - P) = 2P - I$

$P^4 = 2P^2 - P = 2(I - P) - P = -3P + 2I$

$P^5 = -3P^2 + 2P = -3(I - P) + 2P = 5P - 3I$

$P^6 = 5P^2 - 3P = 5(I - P) - 3P = 5I - 8P$

$n = 6$


---

## Q27 · Application of Derivatives · OK · PDF page 16

Let P(x) be a real polynomial of degree 3 which vanishes at $x = -3$. Let P(x) have local minima at $x = 1$, local maxima at $x = -1$ and $\int_{-1}^{1}P(x)\,dx = 18$, then the sum of all the coefficients of the polynomial P(x) is equal to \_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

Let $P'(x) = a(x - 1)(x + 1)$

$P'(x) = a(x^2 - 1)$

$P(x) = \frac{ax^3}{3} - ax + b$ ....(1)

$P(-3) = 0 \Rightarrow 0 = -9a + 3a + b \Rightarrow b = 6a$ and $\int_{-1}^{1}P(x)\,dx = 18 \Rightarrow \int_{-1}^{1}\left(\frac{ax^3}{3} - ax - 6a\right)dx = 18$

$(6ax)_{-1}^{1} = 18 \Rightarrow 12a = 18$

$a = \frac{3}{2},\ b = 9$

$\therefore P(x) = \frac{x^3}{2} - \frac{3x}{2} + 9$

Sum of coefficients $= \frac{1}{2} - \frac{3}{2} + 9 = 8$


---

## Q28 · Complex Numbers and Quadratic Equations · OK · PDF page 17

If f(x) and g(x) are two polynomials such that the polynomial $P(x) = f(x^3) + x\,g(x^3)$ is divisible by $x^2 + x + 1$, then P(1) is equal to \_\_\_\_\_\_.


**Answer:** 0 (± 0)

**Solution:**

$P(\omega) = 0 \Rightarrow f(1) + \omega g(1) = 0$

$f(1) + \left(-\frac{1}{2} + i\frac{\sqrt{3}}{2}\right)g(1) = 0$

Compare real and imaginary part from both sides

$g(1) = 0$ and $f(1) - \frac{g(1)}{2} = 0$

$f(1) = 0$

$P(1) = f(1) + g(1) = 0$


---

## Q29 · Permutations and Combinations · OK · PDF page 17

If $\sum_{r=1}^{10} r!\left(r^3 + 6r^2 + 2r + 5\right) = \alpha(11!)$, then the value of $\alpha$ is equal to \_\_\_\_\_\_.


**Answer:** 160 (± 0)

**Solution:**

$\sum_{r=1}^{10} r!\left(r^3 + 6r^2 + 2r + 5\right)$

$\sum_{r=1}^{10} r!\left(\left(r^3 + 3r^2 + 3r + 1\right) + \left(3r^2 + 3r\right) - (4r + 4)\right) + 8$

$\sum_{r=1}^{10} r!\left((r + 1)^3 + 3r(r + 1) - 4(r + 1)\right) + 8$

$\sum_{r=1}^{10}\left((r + 1)^2(r + 1)! + 3r(r + 1)! - 4(r + 1)!\right) + 8r!$

$\sum_{r=1}^{10}(r + 1)!\left((r + 1)^2 + 3r - 4\right) + 8r!$

$\sum_{r=1}^{10}(r + 1)!\left(r^2 + 5r - 3\right) + 8r!$

$\sum_{r=1}^{10}(r + 1)!\left(\left(r^2 + 4r + 4\right) + (r + 2) - 9\right) + 8r!$

$\sum_{r=1}^{10}(r + 3)! - 9(r + 1)! + 8r!$

$\sum_{r=1}^{10}\left((r + 3)! - (r + 1)!\right) - 8\sum_{r=1}^{10}\left((r + 1)! - r!\right)$

$= (4! - 2!) + (5! - 3!) + (6! - 4!) + \ldots + (13! - 11!) - 8(2! - 1! + 3! - 2! + \ldots + 11! - 10!)$

$= (13! + 12! - 2! - 3!) - 8(11! - 1!) = 160(11!)$


---

## Q30 · Continuity and Differentiability · OK · PDF page 18

Let $f: \mathbb{R} \to \mathbb{R}$ satisfy the equation $f(x + y) = f(x)\cdot f(y)$ for all $x, y \in \mathbb{R}$ and $f(x) \ne 0$ for any $x \in \mathbb{R}$. If the function f is differentiable at $x = 0$ and $f'(0) = 3$, then $\lim_{h \to 0}\frac{1}{h}(f(h) - 1)$ is equal to \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$\lim_{h \to 0}\frac{1}{h}(f(h) - 1)\ \left(\frac{0}{0}\right)$

By L-H rule

$\lim_{h \to 0}\frac{f'(h) - 0}{1} = f'(0) = 3$
