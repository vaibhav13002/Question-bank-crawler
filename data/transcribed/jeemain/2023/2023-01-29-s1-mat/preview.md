# 29 Jan 2023 Shift 1 · Maths

30 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-01-29-s1/resonance_Mathematics.pdf`


---

## Q61 · Conic Sections · OK · PDF page 2

Let the tangents at the points A (4, $-11$) and B (8, $-5$) on the circle $x^2 + y^2 - 3x + 10y - 15 = 0$, intersect at the point C. Then the radius of the circle, whose centre is C and the line joining A and B is its tangent, is equal to

- **(A)** $2\sqrt{13}$
- **(B)** $\frac{2\sqrt{13}}{3}$ ✅
- **(C)** $\sqrt{13}$
- **(D)** $\frac{3\sqrt{3}}{4}$

**Answer:** B

**Solution:**

Equation of line AB is $y + 5 = \frac{3}{2}(x - 8)$

$2y + 10 = 3x - 24$

$\Rightarrow 3x - 2y - 34 = 0$ ...... (1)

Let C be $(h, k)$, then the equation of AB (chord of contact) is

$hx + ky - \frac{3}{2}(x + h) + 5(y + k) - 15 = 0$

$x\left(h - \frac{3}{2}\right) + y(k + 5) - \frac{3}{2}h + 5k - 15 = 0$ ..... (2)

Comparing (1) and (2):

$\frac{h - \frac{3}{2}}{3} = \frac{k + 5}{-2} = \frac{-\frac{3}{2}h + 5k - 15}{-34}$

$(h, k) = \left(8, \frac{-28}{3}\right)$

$\therefore$ required radius = length of perpendicular drawn from $(h, k)$ to line AB $= \frac{2\sqrt{13}}{3}$


---

## Q62 · Probability · OK · PDF page 2

Three rotten apples are mixed accidently with seven good apples and four apples are drawn one by one without replacement. Let the random variable X denote the number of rotten apples. If $\mu$ and $\sigma^2$ represent mean and variance of X, respectively, then $10(\mu^2 + \sigma^2)$ is equal to

- **(A)** 250
- **(B)** 20 ✅
- **(C)** 25
- **(D)** 30

**Answer:** B

**Solution:**

Distribution of X: $x_i = 0, 1, 2, 3$ with $p_i = \frac{35}{210} = \frac{1}{6},\ \frac{105}{210} = \frac{1}{2},\ \frac{3 \times 21}{210} = \frac{3}{10},\ \frac{7}{210} = \frac{1}{30}$ respectively.

$\mu = \Sigma\, p_i x_i = \frac{1}{2} \times 1 + \frac{3}{10} \times 2 + \frac{1}{30} \times 3 = \frac{1}{2} + \frac{3}{5} + \frac{1}{10} = \frac{5 + 6 + 1}{10} = \frac{6}{5}$

$\sigma^2 = \Sigma\, p_i x_i^2 - \mu^2 = \frac{1}{2} + \frac{3}{10} \times 4 + \frac{1}{30} \times 9 - \frac{36}{25} = \frac{14}{25}$

$10(\mu^2 + \sigma^2) = 10\left(\frac{36}{25} + \frac{14}{25}\right) = 20$


---

## Q63 · Application of Integrals · OK · PDF page 3

Let $A = \left\lbrace(x, y) \in \mathbb{R}^2 : y \ge 0,\ 2x \le y \le \sqrt{4 - (x - 1)^2}\right\rbrace$ and $B = \left\lbrace(x, y) \in \mathbb{R} \times \mathbb{R} : 0 \le y \le \min\left\lbrace 2x, \sqrt{4 - (x - 1)^2}\right\rbrace\right\rbrace$. Then the ratio of the area of A to the area of B is

- **(A)** $\frac{\pi}{\pi + 1}$
- **(B)** $\frac{\pi - 1}{\pi + 1}$ ✅
- **(C)** $\frac{\pi + 1}{\pi - 1}$
- **(D)** $\frac{\pi}{\pi - 1}$

**Answer:** B

**Solution:**

$2x \le y \le \sqrt{4 - (x - 1)^2}$; $y \ge 0$

<img src="images/jeemain-2023-01-29-s1-mat-q63/1.png" alt="circle (x-1)^2 + y^2 = 4 and line y = 2x meeting at A(1, 2) (figure 1)">

area of A : area of shaded region as shown in above figure 1

$\therefore$ area of A $= \frac{\pi \times 4}{2} - \left(\frac{1}{2} \times 1 \times 2\right) = \pi - 1$

<img src="images/jeemain-2023-01-29-s1-mat-q63/2.png" alt="the same circle and line, with the arc from A(1, 2) to (3, 0) marked (figure 2)">

area of B : area of shaded region as shown in above figure 2

$\therefore$ area of B $= \frac{1}{2} \times 1 \times 2 + \frac{\pi \times 4}{4} = (1 + \pi)$

$\frac{A}{B} = \frac{\text{area of A}}{\text{area of B}} = \frac{\pi - 1}{\pi + 1}$


---

## Q64 · Complex Numbers and Quadratic Equations · OK · PDF page 3

Let $\lambda \ne 0$ be a real number. Let $\alpha, \beta$ be the roots of the equation $14x^2 - 31x + 3\lambda = 0$ and $\alpha, \gamma$ be the roots of the equation $35x^2 - 53x + 4\lambda = 0$. Then $\frac{3\alpha}{\beta}$ and $\frac{4\alpha}{\gamma}$ are the roots of the equation

- **(A)** $7x^2 + 245x - 250 = 0$
- **(B)** $49x^2 + 245x + 250 = 0$
- **(C)** $49x^2 - 245x + 250 = 0$ ✅
- **(D)** $7x^2 - 245x + 250 = 0$

**Answer:** C

**Solution:**

$14\alpha^2 - 31\alpha + 3\lambda = 0$ ......(i)

$35\alpha^2 - 53\alpha + 4\lambda = 0$. ......(ii)

$\because \alpha$ will satisfy both given equations

$\therefore 14\alpha^2 - 31\alpha + 3\lambda = 0 \Rightarrow \alpha^2 - \frac{31\alpha}{14} + \frac{3\lambda}{14} = 0$ ......(iii)

$35\alpha^2 - 53\alpha + 4\lambda = 0 \Rightarrow \alpha^2 - \frac{53\alpha}{35} + \frac{4\lambda}{35} = 0$ ......(iv)

from (iii) $-$ (iv) we get $\lambda = 7\alpha$; put in (iii)

$\alpha^2 - \frac{31\alpha}{14} + \frac{3}{14}(7\alpha) = 0$

$\alpha^2 - \frac{31\alpha}{14} + \frac{3\alpha}{2} = 0$

$\Rightarrow \alpha = 0$ or $\alpha = \frac{5}{7}$

($\alpha = 0$ not acceptable as $\lambda \ne 0$)

$\therefore \alpha = \frac{5}{7}$

$\because \alpha + \beta = \frac{31}{14} \Rightarrow \beta = \frac{3}{2}$

$\because \alpha + \gamma = \frac{53}{35} \Rightarrow \gamma = \frac{4}{5}$

$\therefore \frac{3\alpha}{\beta} = \frac{10}{7}$ and $\frac{4\alpha}{\gamma} = \frac{25}{7}$

$\therefore$ Reqd. Q.E. is $\left(x - \frac{10}{7}\right)\left(x - \frac{25}{7}\right) = 0$

$(7x - 10)(7x - 25) = 0$

$49x^2 - 245x + 250 = 0$


---

## Q65 · Differential Equations · OK · PDF page 4

Let $y = f(x)$ be the solution of the differential equation $y(x + 1)\,dx - x^2\,dy = 0$, $y(1) = e$. Then $\lim_{x \to 0^+} f(x)$ is equal to

- **(A)** $\frac{1}{e^2}$
- **(B)** $\frac{1}{e}$
- **(C)** 0 ✅
- **(D)** $e^2$

**Answer:** C

**Solution:**

$\frac{x + 1}{x^2}\,dx = \frac{dy}{y}$

$\ln x - \frac{1}{x} = \ln y + c$ $\because y(1) = e$

$\therefore 0 - 1 = 1 + c \Rightarrow c = -2$

$\ln x - \frac{1}{x} = \ln y - 2$

$\ln y = \ln x - \frac{1}{x} + 2$

$y = x \cdot e^{2 - \frac{1}{x}}$ $\therefore \lim_{x \to 0^+} y = 0$


---

## Q66 · Integrals · OK · PDF page 5

Let $[x]$ denote the greatest integer $\le x$. Consider the function $f(x) = \max\left\lbrace x^2, 1 + [x]\right\rbrace$. Then the value of the integral $\int_0^2 f(x)\,dx$ is

- **(A)** $\frac{5 + 4\sqrt{2}}{3}$ ✅
- **(B)** $\frac{8 + 4\sqrt{2}}{3}$
- **(C)** $\frac{1 + 5\sqrt{2}}{3}$
- **(D)** $\frac{4 + 5\sqrt{2}}{3}$

**Answer:** A

**Solution:**

$\int_0^2 f(x)\,dx = \int_0^1 1\,dx + \int_1^{\sqrt{2}} 2\,dx + \int_{\sqrt{2}}^2 x^2\,dx = 1 + 2(\sqrt{2} - 1) + \frac{8 - 2\sqrt{2}}{3} = \frac{5}{3} + \frac{4\sqrt{2}}{3}$


---

## Q67 · Application of Integrals · OK · PDF page 5

Let $\Delta$ be the area of the region $\left\lbrace(x, y) \in \mathbb{R}^2 : x^2 + y^2 \le 21,\ y^2 \le 4x,\ x \ge 1\right\rbrace$. Then $\frac{1}{2}\left(\Delta - 21\sin^{-1}\frac{2}{\sqrt{7}}\right)$ is equal to

- **(A)** $\sqrt{3} - \frac{2}{3}$
- **(B)** $2\sqrt{3} - \frac{2}{3}$
- **(C)** $2\sqrt{3} - \frac{1}{3}$
- **(D)** $\sqrt{3} - \frac{4}{3}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2023-01-29-s1-mat-q67/1.png" alt="circle x^2 + y^2 = 21, parabola y^2 = 4x and line x = 1, region between x = 1 and the circle hatched">

Required area $= 2\left(\int_1^3 2\sqrt{x}\,dx + \int_3^{\sqrt{21}} \sqrt{21 - x^2}\,dx\right) = 2\left(2\left[\frac{x^{3/2}}{\frac{3}{2}}\right]_1^3 + \left[\frac{x}{2}\sqrt{21 - x^2} + \frac{21}{2}\sin^{-1}\left(\frac{x}{\sqrt{21}}\right)\right]_3^{\sqrt{21}}\right)$

$= 2\left(\frac{4}{3}(3\sqrt{3} - 1) + \frac{21\pi}{4} - \frac{3}{2} \times 2\sqrt{3} - \frac{21}{2}\sin^{-1}\left(\sqrt{\frac{3}{7}}\right)\right) = 8\sqrt{3} - \frac{8}{3} + \frac{21\pi}{2} - 6\sqrt{3} - 21\sin^{-1}\left(\sqrt{\frac{3}{7}}\right)$

$\therefore \Delta = 2\sqrt{3} + \frac{21\pi}{2} - \frac{8}{3} - 21\sin^{-1}\left(\sqrt{\frac{3}{7}}\right)$

$\therefore \frac{1}{2}\left(\Delta - 21\sin^{-1}\left(\frac{2}{\sqrt{7}}\right)\right) = \frac{1}{2}\left[2\sqrt{3} - \frac{8}{3} + \frac{21\pi}{2} - 21\left(\sin^{-1}\left(\sqrt{\frac{3}{7}}\right) + \sin^{-1}\left(\frac{2}{\sqrt{7}}\right)\right)\right]$ $\because \sin^{-1}\left(\sqrt{\frac{3}{7}}\right) + \sin^{-1}\left(\frac{2}{\sqrt{7}}\right) = \frac{\pi}{2}$

$\frac{1}{2}\left(\Delta - 21\sin^{-1}\left(\frac{2}{\sqrt{7}}\right)\right) = \frac{1}{2}\left[2\sqrt{3} - \frac{8}{3} + \frac{21\pi}{2} - 21\left(\frac{\pi}{2}\right)\right] = \sqrt{3} - \frac{4}{3}$


---

## Q68 · Limits and Derivatives · OK · PDF page 6

Let $x = 2$ be a root of the equation $x^2 + px + q = 0$ and $f(x) = \begin{cases} \dfrac{1 - \cos(x^2 - 4px + q^2 + 8q + 16)}{(x - 2p)^4}, & x \ne 2p \\ 0, & x = 2p \end{cases}$. Then $\lim_{x \to 2p^+}[f(x)]$, where $[\,.\,]$ denotes greatest integer function, is

- **(A)** 2
- **(B)** 1
- **(C)** -1
- **(D)** 0 ✅

**Answer:** D

**Solution:**

Put $x = 2 \Rightarrow 4 + 2p + q = 0 \Rightarrow q + 4 = -2p$

$\because x^2 - 4px + q^2 + 8q + 16 = x^2 - 4px + (q + 4)^2$ $\because q + 4 = -2p$

$= x^2 - 4px + 4p^2 = (x - 2p)^2$

$\lim_{x \to 2p^+}[f(x)] = \lim_{x \to 2p^+}\left[\frac{1 - \cos\left((x - 2p)^2\right)}{(x - 2p)^4}\right]$. Let $x - 2p = \theta$

$\lim_{\theta \to 0^+}[f(x)] = \lim_{\theta \to 0^+}\left[\frac{1 - \cos(\theta^2)}{\theta^4}\right]$ $\because \lim_{\theta \to 0}\left(\frac{1 - \cos(\theta^2)}{\theta^4}\right) = \frac{1}{2}$

$\therefore \lim_{\theta \to 0^+}[f(x)] = 0$


---

## Q69 · Straight Lines · OK · PDF page 6

A light ray emits from the origin making an angle $30^\circ$ with the positive x-axis. After getting reflected by the line $x + y = 1$, if this ray intersects x-axis at Q, then the abscissa of Q is

- **(A)** $\frac{2}{\sqrt{3} - 1}$
- **(B)** $\frac{\sqrt{3}}{2(\sqrt{3} + 1)}$
- **(C)** $\frac{2}{3 + \sqrt{3}}$ ✅
- **(D)** $\frac{2}{3 - \sqrt{3}}$

**Answer:** C

**Solution:**

Image of O (0, 0) in line $x + y - 1 = 0$ lies on the reflected ray.

$\frac{x - 0}{1} = \frac{y - 0}{1} = \frac{-2(0 + 0 - 1)}{2} \Rightarrow B(1, 1)$.

Also, upon solving $y = \frac{x}{\sqrt{3}}$ and $x + y - 1 = 0$ we get $P \equiv \left(\frac{3 - \sqrt{3}}{2}, \frac{\sqrt{3} - 1}{2}\right)$

Equation of the reflected ray is the same as the line passing through BP.

slope $= \frac{\frac{\sqrt{3}}{2} - \frac{1}{2} - 1}{\frac{3}{2} - \frac{\sqrt{3}}{2} - 1} = \frac{\sqrt{3} - 3}{1 - \sqrt{3}} = \sqrt{3}$

Equation of line BP is $y - 1 = \sqrt{3}(x - 1)$

Put $y = 0 \Rightarrow -\frac{1}{\sqrt{3}} = x - 1$

Required point $\left(1 - \frac{1}{\sqrt{3}}, 0\right)$


---

## Q70 · Straight Lines · OK · PDF page 7

Let B and C be the two points on the line $y + x = 0$ such that B and C are symmetric with respect to the origin. Suppose A is a point on $y - 2x = 2$ such that $\triangle ABC$ is an equilateral triangle. Then, the area of the $\triangle ABC$ is

- **(A)** $2\sqrt{3}$
- **(B)** $\frac{8}{\sqrt{3}}$ ✅
- **(C)** $3\sqrt{3}$
- **(D)** $\frac{10}{\sqrt{3}}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2023-01-29-s1-mat-q70/1.png" alt="equilateral triangle ABC with A(alpha, 2 + 2 alpha), B(beta, -beta), M(0, 0) the midpoint of BC, C(-beta, beta), angle B = 60 degrees">

Slope of AM $= \frac{2 + 2\alpha}{\alpha} = 1$

$\Rightarrow \alpha = -2$ $\therefore$ A $(-2, 2)$

$AM = 2\sqrt{2}$ $\because \sin 60^\circ = \frac{AM}{AB}$

$AB = 2\sqrt{2} \times \frac{2}{\sqrt{3}} = \frac{4\sqrt{2}}{\sqrt{3}}$

area $= \frac{\sqrt{3}}{4}(AB)^2 = \frac{\sqrt{3}}{4} \times \frac{32}{3} = \frac{8}{\sqrt{3}}$


---

## Q71 · Sets · OK · PDF page 7

If p, q and r are three propositions, then which of the following combination of truth values of p, q and r makes the logical expression $\left\lbrace(p \vee q) \wedge ((\sim p) \vee r)\right\rbrace \rightarrow ((\sim q) \vee r)$ false ?

- **(A)** p = T, q = T, r = F
- **(B)** p = T, q = F, r = T
- **(C)** p = F, q = T, r = F ✅
- **(D)** p = T, q = F, r = F

**Answer:** C

**Solution:**

$\because ((p \vee q) \cap ((\sim p) \vee r)) \rightarrow ((\sim q) \vee r)$ is false.

$\because s \rightarrow m$ becomes false when $T \rightarrow F$

$\therefore$ s must be true and m must be false.

for m (i.e. $(\sim q) \vee r$) to be false $q \equiv T$ and $r \equiv F$ and now for $((p \vee q) \wedge ((\sim p) \vee r))$ to be true p must be false.


---

## Q72 · Determinants · OK · PDF page 7

Consider the following system of equations

$\alpha x + 2y + z = 1$

$2\alpha x + 3y + z = 1$

$3x + \alpha y + 2z = \beta$

for some $\alpha, \beta \in \mathbb{R}$. Then which of the following is NOT correct.

- **(A)** It has no solution if $\alpha = -1$ and $\beta \ne 2$
- **(B)** It has no solution for $\alpha = -1$ and for all $\beta \in \mathbb{R}$ ✅
- **(C)** It has a solution for all $\alpha \ne -1$ and $\beta = 2$
- **(D)** It has no solution for $\alpha = 3$ and for all $\beta \ne 2$

**Answer:** B

**Solution:**

$\because D = \begin{vmatrix} \alpha & 2 & 1 \\ 2\alpha & 3 & 1 \\ 3 & \alpha & 2 \end{vmatrix} = \alpha(6 - \alpha) - 2(4\alpha - 3) + 1(2\alpha^2 - 9)$

$= \alpha^2 - 2\alpha - 3$

$\therefore D = (\alpha - 3)(\alpha + 1)$

$\because D_1 = \begin{vmatrix} 1 & 2 & 1 \\ 1 & 3 & 1 \\ \beta & \alpha & 2 \end{vmatrix} = 1(6 - \alpha) - 2(2 - \beta) + 1(\alpha - 3\beta)$

$= 6 - \alpha - 4 + 2\beta + \alpha - 3\beta$

$= 2 - \beta$

Similarly $D_2 = \alpha(\beta - 2)$

$D_3 = \alpha^2 - \alpha\beta - 3$

Let $\alpha = -1$ and $\beta = 2$

$\therefore$ system of equations will become

$P_1 : x - 2y - z = -1$

$P_2 : 2x - 3y - z = -1$

$P_3 : 3x - y + 2z = 2$

$\because x = t,\ y = t,\ z = 1 - t,\ t \in \mathbb{R}$ is satisfying all the three planes $P_1, P_2$ and $P_3$.

$\therefore$ if $\alpha = -1$ and $\beta = 2$ the system of equations will have infinite solutions

$\therefore$ (2) is not correct.


---

## Q73 · Trigonometric Functions · OK · PDF page 8

Let $f(\theta) = 3\left(\sin^4\left(\frac{3\pi}{2} - \theta\right) + \sin^4(3\pi + \theta)\right) - 2(1 - \sin^2 2\theta)$ and $S = \left\lbrace\theta \in [0, \pi] : f'(\theta) = -\frac{\sqrt{3}}{2}\right\rbrace$. If $4\beta = \sum_{\theta \in S}\theta$, then $f(\beta)$ is equal to

- **(A)** $\frac{11}{8}$
- **(B)** $\frac{3}{2}$
- **(C)** $\frac{9}{8}$
- **(D)** $\frac{5}{4}$ ✅

**Answer:** D

**Solution:**

$f(\theta) = 3(\cos^4\theta + \sin^4\theta) - 2(1 - \sin^2 2\theta)$

$f(\theta) = 3\left[(\sin^2\theta + \cos^2\theta)^2 - 2\sin^2\theta\cos^2\theta\right] - 2 + 2\sin^2 2\theta$

$= 3 - \frac{3}{2}\sin^2 2\theta - 2 + 2\sin^2 2\theta$

$1 + \frac{1}{2}\sin^2 2\theta$ ..................... (1)

$\because f'(\theta) = \sin 4\theta$

$f'(\theta) = -\frac{\sqrt{3}}{2} \Rightarrow \sin 4\theta = -\frac{\sqrt{3}}{2}$ $\because \theta \in [0, \pi]\ \therefore 4\theta \in [0, 4\pi]$

$\therefore 4\theta = \pi + \frac{\pi}{3};\ 4\theta = 2\pi - \frac{\pi}{3};\ 4\theta = 3\pi + \frac{\pi}{3};\ 4\theta = 4\pi - \frac{\pi}{3}$

$\therefore \theta = \frac{\pi}{4} + \frac{\pi}{12};\ \theta = \frac{\pi}{2} - \frac{\pi}{12};\ \theta = \frac{3\pi}{4} + \frac{\pi}{12};\ \theta = \pi - \frac{\pi}{12}$

$\therefore 4\beta = \frac{5\pi}{2} \Rightarrow \beta = \frac{5\pi}{8}$

$\therefore f(\beta) = 1 + \frac{1}{2}\sin^2\frac{5\pi}{4}$ from (1)

$= 1 + \frac{1}{2} \times \frac{1}{2} = 1 + \frac{1}{4}$

$\therefore f(\beta) = \frac{5}{4}$


---

## Q74 · Complex Numbers and Quadratic Equations · NEEDS_REVIEW · PDF page 9

For two non-zero complex numbers $z_1$ and $z_2$, if $\mathrm{Re}(z_1 z_2) = 0$ and $\mathrm{Re}(z_1 + z_2) = 0$, then which of the following are possible ?

A. $\mathrm{Im}(z_1) \gt 0$ and $\mathrm{Im}(z_2) \gt 0$

B. $\mathrm{Im}(z_1) \gt 0$ and $\mathrm{Im}(z_2) \gt 0$

C. $\mathrm{Im}(z_1) \gt 0$ and $\mathrm{Im}(z_2) \lt 0$

D. $\mathrm{Im}(z_1) \lt 0$ and $\mathrm{Im}(z_2) \lt 0$

Choose the correct answer from the options given below :

- **(A)** A and B
- **(B)** B and C ✅
- **(C)** B and D
- **(D)** A and C

**Answer:** B

> ⚠️ Statements A and B are printed identically (both Im(z1) > 0 and Im(z2) > 0). The solution shows that only opposite signs are possible, which does not match the printed key (B and C) unless statement B was meant to be the opposite-sign case (Im(z1) < 0 and Im(z2) > 0). Kept as printed.

**Solution:**

Let $z_1 = x_1 + iy_1$ and $z_2 = x_2 + iy_2$

$\because \mathrm{Re}(z_1 z_2) = 0$ and $\mathrm{Re}(z_1 + z_2) = 0$,

$x_1 x_2 - y_1 y_2 = 0$ ....(i)

$x_1 + x_2 = 0$ ....(ii)

$x_1^2 + y_1 y_2 = 0$

$y_1 y_2 = -x_1^2$

$\Rightarrow \mathrm{Im}(z_1)$ and $\mathrm{Im}(z_2)$ are of opposite sign.


---

## Q75 · Matrices · OK · PDF page 9

Let $\alpha$ and $\beta$ be real numbers. Consider a 3x3 matrix A such that $A^2 = 3A + \alpha I$. If $A^4 = 21A + \beta I$, then

- **(A)** $\beta = -8$ ✅
- **(B)** $\beta = 8$
- **(C)** $\alpha = 4$
- **(D)** $\alpha = 1$

**Answer:** A

**Solution:**

$\because A^2 = 3A + \alpha I$ and $A^4 = 21A + \beta I$

$\because A^4 = (A^2)^2 = (3A + \alpha I)^2$

$= (3A + \alpha I)(3A + \alpha I) = 9A^2 + 6\alpha A + \alpha^2 I$

$= 9(3A + \alpha I) + 6\alpha A + \alpha^2 I$

$= (27 + 6\alpha)A + (9\alpha + \alpha^2)I$

$\therefore 27 + 6\alpha = 21$ and $9\alpha + \alpha^2 = \beta$.

$\therefore \alpha = -1$ and $\beta = -8$


---

## Q76 · Probability · NEEDS_REVIEW · PDF page 10

Fifteen football players of a club-team are given 15 T-shirts with their names written on the backside. If the players pick up the T-shirts randomly, then the probability that at least 3 players pick the correct T-shirt is

- **(A)** $\frac{5}{36}$
- **(B)** $\frac{2}{15}$
- **(C)** $\frac{5}{24}$
- **(D)** $\frac{1}{6}$ ✅

**Answer:** D

> ⚠️ Resonance says NTA's answer 1/6 is wrong (it counts repeated arrangements) and marks the question Bonus, without giving a numeric value; its own expression is not evaluated and does not match any option.

**Solution:**

15 players and 15 T-shirts

The answer of this question given by NTA is $\frac{1}{6}$

Which might be calculated by them like $\frac{{}^{15}C_3 \times 12!}{15!} = \frac{1}{6}$.

But calculating favourable case by $({}^{15}C_3)\,12!$ will be wrong because it will included repetitions also

The correct answer would be $\frac{15! - ({}^{15}C_2 D_{13} + {}^{15}C_1 D_{14} + D_{15}!)}{15!}$

Where $D_n$ = De-arrangement of 'n' things

$\therefore P(\text{Reqd}) = \frac{15! - (105D_{13} + 15D_{14} + D_{15})}{15!}$


---

## Q77 · Relations and Functions · OK · PDF page 10

Let $f : \mathbb{R} \rightarrow \mathbb{R}$ be a function such that $f(x) = \frac{x^2 + 2x + 1}{x^2 + 1}$. Then

- **(A)** $f(x)$ is many-one in $(-\infty, -1)$
- **(B)** $f(x)$ is one-one in $(-\infty, -\infty)$
- **(C)** $f(x)$ is many-one in $(1, \infty)$
- **(D)** $f(x)$ is one-one in $[1, \infty)$ but not in $(-\infty, \infty)$ ✅

**Answer:** D

**Solution:**

$\because f(x) = \frac{(x + 1)^2}{(x^2 + 1)}$

$\because f'(x) = \frac{(x^2 + 1)\,2(x + 1) - (x + 1)^2(2x)}{(x^2 + 1)^2} = -\frac{2(x + 1)(x - 1)}{(x^2 + 1)^2}$

clearly $f(x)$ is one-one in $(-\infty, -1)$ and also in $(1, \infty)$ but $f(x)$ is not one-one in $(-\infty, \infty)$


---

## Q78 · Vector Algebra · OK · PDF page 10

If the vectors $\vec{a} = \lambda\hat{i} + \mu\hat{j} + 4\hat{k}$, $\vec{b} = -2\hat{i} + 4\hat{j} - 2\hat{k}$, $\vec{c} = 2\hat{i} + 3\hat{j} + \hat{k}$ are coplanar and the projection of $\vec{a}$ on the vector $\vec{b}$ is $\sqrt{54}$ units, then the sum of all possible values of $\lambda + \mu$ is equal to

- **(A)** 18
- **(B)** 6
- **(C)** 24 ✅
- **(D)** 0

**Answer:** C

**Solution:**

$\because [\vec{a}\,\vec{b}\,\vec{c}] = 0 \Rightarrow \begin{vmatrix} \lambda & \mu & 4 \\ -2 & 4 & -2 \\ 2 & 3 & 1 \end{vmatrix} = 0$

$\Rightarrow \lambda(4 + 6) - \mu(-2 + 4) + 4(-6 - 8) = 0$

$5\lambda - \mu - 28 = 0$ ................(1)

$\vec{a} \cdot \hat{b} = \sqrt{54}$

$\frac{-2\lambda + 4\mu - 8}{\sqrt{4 + 16 + 4}} = \sqrt{54}$

$\lambda - 2\mu + 22 = 0$ ................ (2)

Solving (1) and (2), we get

$\lambda = \frac{78}{9}$ and $\mu = \frac{39}{9} + 11$

$\therefore \lambda + \mu = 24$


---

## Q79 · Integrals · OK · PDF page 11

Let $f(x) = x + \frac{a}{\pi^2 - 4}\sin x + \frac{b}{\pi^2 - 4}\cos x,\ x \in \mathbb{R}$ be a function which satisfies $f(x) = x + \int_0^{\pi/2}\sin(x + y)f(y)\,dy$. Then $(a + b)$ is equal to

- **(A)** $-\pi(\pi + 2)$
- **(B)** $-\pi(\pi - 2)$
- **(C)** $-2\pi(\pi + 2)$ ✅
- **(D)** $-2\pi(\pi - 2)$

**Answer:** C

**Solution:**

$\because f(x) = x + \left(\frac{a}{\pi^2 - 4}\right)\sin x + \left(\frac{b}{\pi^2 - 4}\right)\cos x,\ x \in \mathbb{R}$

$\because f(x) = x + \int_0^{\pi/2}\sin(x + y)f(y)\,dy$

$\Rightarrow f(x) = x + \int_0^{\pi/2}(\sin x\cos y + \cos x\sin y)f(y)\,dy$

$\Rightarrow f(x) = x + (\sin x)\int_0^{\pi/2}\cos y \cdot f(y)\,dy + (\cos x)\int_0^{\pi/2}\sin y \cdot f(y)\,dy$ ........... (1)

let $A = \int_0^{\pi/2}\cos y \cdot f(y)\,dy$ and $B = \int_0^{\pi/2}\sin y \cdot f(y)\,dy$

$\therefore$ (1) becomes $f(x) = x + A\sin x + B\cos x$

$\therefore f(y) = y + A\sin y + B\cos y$

$\therefore A = \int_0^{\pi/2}\cos y\, f(y)\,dy = \int_0^{\pi/2}(y + A\sin y + B\cos y)\cos y\,dy$

$\therefore A = \int_0^{\pi/2}y\cos y\,dy + A\int_0^{\pi/2}\sin y\cos y\,dy + B\int_0^{\pi/2}\cos^2 y\,dy$

$A = (y\sin y)_0^{\pi/2} - \int_0^{\pi/2}\sin y\,dy + \frac{A}{2}\int_0^{\pi/2}\sin 2y\,dy + \frac{B}{2}\int_0^{\pi/2}(2\cos^2 y)\,dy$

$A = \frac{\pi}{2} + (\cos y)_0^{\pi/2} + \frac{A}{2}\left(\frac{-\cos 2y}{2}\right)_0^{\pi/2} + \frac{B}{2}\int_0^{\pi/2}(1 + \cos 2y)\,dy$

$\Rightarrow 2A - B\pi - (2\pi - 4) = 0$ .......... (2)

$\because B = \int_0^{\pi/2}\sin y\, f(y)\,dy = \int_0^{\pi/2}\sin y\,(y + A\sin y + B\cos y)\,dy$

$\Rightarrow B = \int_0^{\pi/2}y\sin y\,dy + \frac{A}{2}\int_0^{\pi/2}(2\sin^2 y)\,dy + \frac{B}{2}\int_0^{\pi/2}\sin 2y\,dy$

$\Rightarrow B = 0 + \int_0^{\pi/2}\cos y\,dy + \frac{A}{2}\int_0^{\pi/2}(1 - \cos 2y)\,dy + \frac{B}{2}\left(-\frac{\cos 2y}{2}\right)_0^{\pi/2}$

$B = 1 + \frac{A\pi}{4} + \frac{B}{2}$

$A\pi - 2B + 4 = 0$ ................ (3)

and $2A - B\pi - (2\pi - 4) = 0$ .......... (2)

solving (2) and (3), we get

$A = \frac{-8\pi + 8}{\pi^2 - 4}$ and $B = \frac{-2(\pi^2 - 2\pi + 4)}{\pi^2 - 4}$

$\because f(x) = x + A\sin x + B\cos x$

$\Rightarrow f(x) = x + \frac{8(1 - \pi)}{\pi^2 - 4}\sin x + \frac{(4\pi - 8 - 2\pi^2)}{\pi^2 - 4}\cos x$

$\therefore a + b = 8 - 8\pi + 4\pi - 8 - 2\pi^2 = -2\pi(\pi + 2)$


---

## Q80 · Relations and Functions · OK · PDF page 12

The domain of $f(x) = \frac{\log_{(x + 1)}(x - 2)}{e^{2\log x} - (2x + 3)},\ x \in \mathbb{R}$ is

- **(A)** $(2, \infty) - \lbrace 3 \rbrace$ ✅
- **(B)** $\mathbb{R} - \lbrace 3 \rbrace$
- **(C)** $\mathbb{R} - \lbrace -1, 3 \rbrace$
- **(D)** $(-1, \infty) - \lbrace 3 \rbrace$

**Answer:** A

**Solution:**

$\therefore f(x) = \frac{\log_{(x + 1)}(x - 2)}{e^{2\log x} - (2x + 3)}$

(i) $x - 2 \gt 0$

$x \gt 2$

$x \in (2, \infty)$

(ii) $x + 1 \gt 0$ & $x + 1 \ne 1$

$\Rightarrow x \gt -1$ $\Rightarrow x \ne 0$

$x \in (-1, 0) \cup (0, \infty)$

(iii) $x \gt 0$

$x \in (0, \infty)$

(iv) $e^{2\ln x} - (2x + 3) \Rightarrow x^2 - 2x - 3 \ne 0$

$\Rightarrow (x - 3)(x + 1) \ne 0$

$\Rightarrow x \ne 3,\ x \ne -1$

from (i) $\cap$ (ii) $\cap$ (iii) $\cap$ (iv)

$x \in (2, \infty) - \lbrace 3 \rbrace$


---

## Q81 · Sequences and Series · OK · PDF page 13

Let $a_1, a_2, a_3, \ldots$ be a GP of increasing positive numbers. If the product of fourth and sixth terms is 9 and the sum of fifth and seventh terms is 24, then $a_1 a_9 + a_2 a_4 a_9 + a_5 + a_7$ is equal to .........


**Answer:** 60 (± 0)

**Solution:**

$\because a_1, a_2, a_3 \ldots$ increasing G.P of positive nos.

$\because a_4 a_6 = 9$ and $a_5 + a_7 = 24$

$(ar^3)(ar^5) = 9$

$a^2 r^8 = 9$ and $ar^4 + ar^6 = 24$

$\Rightarrow ar^4 = 3$ ........... (1) $\qquad ar^4(1 + r^2) = 24$ ........... (2)

$\therefore$ from (1) and (2) we get $1 + r^2 = 8$

$r^2 = 7 \Rightarrow r = \sqrt{7}$

$\therefore a = \frac{3}{49}$

$\therefore a_1 a_9 + a_2 a_4 a_9 + a_5 + a_7 = a(ar^8) + (ar)(ar^3)(ar^8) + ar^4 + ar^6$

$= a^2 r^8 + a^3 r^{12} + ar^4 + ar^6$

$= 9 + 3^3 + 3 + \frac{3}{49} \times 7^3$

$= 9 + 27 + 3 + 21$

$= 60$


---

## Q82 · Binomial Theorem · OK · PDF page 13

If the co-efficient of $x^9$ in $\left(\alpha x^3 + \frac{1}{\beta x}\right)^{11}$ and the co-efficient of $x^{-9}$ in $\left(\alpha x - \frac{1}{\beta x^3}\right)^{11}$ are equal, then $(\alpha\beta)^2$ is equal to ..........


**Answer:** 1 (± 0)

**Solution:**

$\left(\alpha x^3 + \frac{1}{\beta x}\right)^{11}$

$\because T_{r+1} = {}^{11}C_r(\alpha x^3)^{11-r}\left(\frac{1}{\beta x}\right)^r = {}^{11}C_r\,\alpha^{11-r}\beta^{-r}\,x^{33-4r}$

for coefficient of $x^9$; $33 - 4r = 9 \Rightarrow 4r = 24 \Rightarrow r = 6$

$\therefore$ coefficient of $x^9$ in $\left(\alpha x^3 + \frac{1}{\beta x}\right)^{11}$ is ${}^{11}C_6\,\alpha^5\beta^{-6}$

for $\left(\alpha x - \frac{1}{\beta x^3}\right)^{11}$, $T_{r+1} = {}^{11}C_r(\alpha x)^{11-r}\left(\frac{-1}{\beta x^3}\right)^r = {}^{11}C_r\,\alpha^{11-r}(-1)^r\beta^{-r}\,x^{11-4r}$

for coefficient of $x^{-9}$ :- $11 - 4r = -9 \Rightarrow r = 5$

$\therefore$ coefficient of $x^{-9}$ in $\left(\alpha x - \frac{1}{\beta x^3}\right)^{11}$ is ${}^{11}C_5\,\alpha^6(-1)^5\beta^{-5} = -{}^{11}C_5\,\alpha^6\beta^{-5}$

$\because$ coefficient of $x^9$ = coefficient of $x^{-9}$

$\Rightarrow {}^{11}C_6\,\alpha^5\beta^{-6} = -{}^{11}C_5\,\alpha^6\beta^{-5} \Rightarrow \alpha\beta = -1$

$\Rightarrow (\alpha\beta)^2 = 1$


---

## Q83 · Sequences and Series · OK · PDF page 14

Suppose f is a function satisfying $f(x + y) = f(x) + f(y)$ for all $x, y \in \mathbb{N}$ and $f(1) = \frac{1}{5}$. If $\sum_{n=1}^{m}\frac{f(n)}{n(n + 1)(n + 2)} = \frac{1}{12}$, then m is equal to ...........


**Answer:** 10 (± 0)

**Solution:**

$f(x + y) = f(x) + f(y) \Rightarrow f(x) = ax$

$f(1) = \frac{1}{5} \Rightarrow a \cdot 1 = \frac{1}{5} \Rightarrow a = \frac{1}{5}$

$f(n) = \frac{n}{5}$

$\therefore \sum_{n=1}^{m}\frac{f(n)}{n(n + 1)(n + 2)} = \frac{1}{12} \Rightarrow \sum_{n=1}^{m}\frac{n}{5n(n + 1)(n + 2)} = \frac{1}{12}$

$\sum_{n=1}^{m}\left(\frac{1}{n + 1} - \frac{1}{n + 2}\right) = \frac{5}{12}$

$\left(\frac{1}{2} - \frac{1}{3}\right) + \left(\frac{1}{3} - \frac{1}{4}\right) + \ldots + \left(\frac{1}{m + 1} - \frac{1}{m + 2}\right) = \frac{5}{12}$

$\frac{1}{2} - \frac{1}{m + 2} = \frac{5}{12} \Rightarrow \frac{1}{2} - \frac{5}{12} = \frac{1}{m + 2}$

$\Rightarrow \frac{2}{2 \times 12} = \frac{1}{m + 2} \Rightarrow m + 2 = 12 \Rightarrow m = 10$


---

## Q84 · Binomial Theorem · OK · PDF page 14

Let the coefficients of three consecutive terms in the binomial expansion of $(1 + 2x)^n$ be in the ratio 2 : 5 : 8. Then the coefficient of the term, which is in the middle of these three terms, is .........


**Answer:** 1120 (± 0)

**Solution:**

$(1 + 2x)^n$

$T_{r+1} = {}^nC_r\,(2x)^r$

Let $T_r,\ T_{r+1},\ T_{r+2}$ are three consecutive terms

$\therefore {}^nC_{r-1}\,2^{r-1} : {}^nC_r\,2^r : {}^nC_{r+1}\,2^{r+1} :: 2 : 5 : 8$

$\Rightarrow \frac{{}^nC_r\,2^r}{{}^nC_{r-1}\,2^{r-1}} = \frac{5}{2} \Rightarrow 2\left(\frac{n - r + 1}{r}\right) = \frac{5}{2}$

$4n - 9r + 4 = 0$ ..........(1)

$\because \frac{{}^nC_{r+1}\,2^{r+1}}{{}^nC_r\,2^r} = \frac{8}{5}$

$\Rightarrow \frac{n - r}{r + 1} = \frac{4}{5} \Rightarrow 5n - 9r - 4 = 0$ .......... (2)

On solving (1) and (2) we get $n = 8,\ r = 4$

consecutive terms $T_r,\ T_{r+1},\ T_{r+2}$ will be $T_4,\ T_5,\ T_6$, and $T_5$ is middle term of these three consecutive terms.

$\therefore$ coefficient of $T_5 = {}^8C_4\,2^4 = 1120$


---

## Q85 · Continuity and Differentiability · OK · PDF page 15

Let $f : \mathbb{R} \rightarrow \mathbb{R}$ be a differentiable function that satisfies the relation $f(x + y) = f(x) + f(y) - 1,\ \forall x, y \in \mathbb{R}$. If $f'(0) = 2$, then $|f(-2)|$ is equal to


**Answer:** 3 (± 0)

**Solution:**

$f(x + y) = f(x) + f(y) - 1$ .........(1)

Partial differentiation w.r.t. x

$f'(x + y) = f'(x)$

put $x = 0$

$f'(y) = f'(0) = 2$

$\Rightarrow f(y) = 2y + c$

$f(x) = 2x + c$

Now put $x = y = 0$ in (1) we get $f(0) = 1$

$\Rightarrow f(0) = 0 + c$

$\Rightarrow c = 1$

$\Rightarrow f(x) = 2x + 1$

$\Rightarrow |f(-2)| = 3$


---

## Q86 · Three Dimensional Geometry · OK · PDF page 15

Let the equation of the plane P containing the line $x + 10 = \frac{8 - y}{2} = z$ be $ax + by + 3z = 2(a + b)$ and the distance of the plane P from the point (1, 27, 7) be c. Then $a^2 + b^2 + c^2$ is equal to........


**Answer:** 355 (± 0)

**Solution:**

$\frac{x + 10}{1} = \frac{y - 8}{-2} = \frac{z}{1}$ ....... (1)

and $ax + by + 3z = 2(a + b)$ .... (2)

$\because$ (2) contains the line (1)

$\therefore (-10, 8, 0)$ will lie on (2)

$\Rightarrow -10a + 8b = 2a + 2b$

$b = 2a$ ..... (3)

and $a - 2b + 3 = 0$ .... (4)

from (3) and (4), we get $a = 1$ & $b = 2$

$\therefore$ eq$^n$ of plane (2) is $x + 2y + 3z - 6 = 0$

$\therefore c = \left|\frac{1 + 54 + 21 - 6}{\sqrt{1 + 4 + 9}}\right| = 5\sqrt{14}$

$\therefore a^2 + b^2 + c^2 = 1 + 4 + 25 \times 14 = 5 + 350 = 355$


---

## Q87 · Permutations and Combinations · OK · PDF page 15

Five digit numbers are formed using the digits 1, 2, 3, 5, 7 with repetitions and are written in descending order with serial numbers. For example, the number 77777 has serial number 1. Then the serial number of 35337 is


**Answer:** 1436 (± 0)

**Solution:**

Number of numbers starting with $7 \rightarrow 625$

Number of numbers starting with $5 \rightarrow 625$

Number of numbers starting with $37 \rightarrow 125$

Number of numbers starting with $357 \rightarrow 25$

Number of numbers starting with $355 \rightarrow 25$

Number of numbers starting with $3537 \rightarrow 5$

Number of numbers starting with $3535 \rightarrow 5$

Number of numbers starting with $35337 \rightarrow 1$

Total $= 1436$

The position of the number 35337 is 1436


---

## Q88 · Three Dimensional Geometry · OK · PDF page 16

Let the co-ordinates of one vertex of $\triangle ABC$ be A $(0, 2, \alpha)$ and the other two vertices lie on the line $\frac{x + \alpha}{5} = \frac{y - 1}{2} = \frac{z + 4}{3}$. For $\alpha \in \mathbb{Z}$, if the area of $\triangle ABC$ is 21 sq. units and the line segment BC has length $2\sqrt{21}$ units, then $\alpha^2$ is equal to .........


**Answer:** 9 (± 0)

**Solution:**

Let D be the foot of the perpendicular from A to BC.

$\because$ Area $= 21$

$\Rightarrow \frac{1}{2}(BC)(AD) = 21$

$\Rightarrow \frac{1}{2}(2\sqrt{21})(AD) = 21$

$AD = \sqrt{21}$

$\because$ eq$^n$ of BC is $\frac{x + \alpha}{5} = \frac{y - 1}{2} = \frac{z + 4}{3} = \lambda$

$\because$ D is a point on line BC

$\therefore$ let D $(5\lambda - \alpha,\ 2\lambda + 1,\ 3\lambda - 4)$

$\because$ dr's of AD : $5\lambda - \alpha,\ 2\lambda - 1,\ 3\lambda - 4 - \alpha$

$\because AD \perp BC$

$\Rightarrow 5(5\lambda - \alpha) + 2(2\lambda - 1) + 3(3\lambda - 4 - \alpha) = 0$

$19\lambda - 4\alpha - 7 = 0$

$\Rightarrow \lambda = \frac{4\alpha + 7}{19}$

$\because (AD)^2 = 21$

$\Rightarrow (5\lambda - \alpha)^2 + (2\lambda - 1)^2 + (3\lambda - 4 - \alpha)^2 = 21$ ..........(1)

$\because \lambda = \frac{4\alpha + 7}{19}$ put in (1), we get

$\therefore \frac{(\alpha + 35)^2}{19^2} + \frac{(8\alpha - 5)^2}{19^2} + \frac{(7\alpha + 55)^2}{19^2} = 21$

$(\alpha + 35)^2 + (8\alpha - 5)^2 + (7\alpha + 55)^2 = 361 \times 21$

$\because \alpha = 3$ satisfies it

$\Rightarrow \alpha^2 = 9$


---

## Q89 · Permutations and Combinations · OK · PDF page 17

If all the six digit numbers $x_1 x_2 x_3 x_4 x_5 x_6$ with $0 \lt x_1 \lt x_2 \lt x_3 \lt x_4 \lt x_5 \lt x_6$ are arranged in the increasing order, then the sum of the digits in the $72^{\text{nd}}$ number is .........


**Answer:** 32 (± 0)

**Solution:**

Number of numbers starting with $1 = {}^8C_5 = 56$

Number of numbers starting with $23 = {}^6C_4 = 15$

Next number at $72^{\text{nd}}$ position is 245678.

$\therefore$ sum of digits $= 2 + 4 + 5 + 6 + 7 + 8 = 32$


---

## Q90 · Vector Algebra · OK · PDF page 17

Let $\vec{a}, \vec{b}$ and $\vec{c}$ be three non-zero non-coplanar vectors. Let the position vectors of four points A, B, C and D be $\vec{a} - \vec{b} + \vec{c}$, $\lambda\vec{a} - 3\vec{b} + 4\vec{c}$, $-\vec{a} + 2\vec{b} - 3\vec{c}$ and $2\vec{a} - 4\vec{b} + 6\vec{c}$ respectively. If $\overrightarrow{AB}$, $\overrightarrow{AC}$ and $\overrightarrow{AD}$ are coplanar, then $\lambda$ is equal to ..........


**Answer:** 2 (± 0)

**Solution:**

$\because \overrightarrow{AB} = (\lambda - 1)\vec{a} - 2\vec{b} + 3\vec{c}$

and $\overrightarrow{AC} = -2\vec{a} + 3\vec{b} - 4\vec{c}$

and $\overrightarrow{AD} = \vec{a} - 3\vec{b} + 5\vec{c}$

$\because [\overrightarrow{AB}\ \overrightarrow{AC}\ \overrightarrow{AD}] = 0$

$\Rightarrow \begin{vmatrix} \lambda - 1 & -2 & 3 \\ -2 & 3 & -4 \\ 1 & -3 & 5 \end{vmatrix}[\vec{a}\,\vec{b}\,\vec{c}] = 0$ $\because [\vec{a}\,\vec{b}\,\vec{c}] \ne 0$

$3\lambda - 3 - 12 + 9 = 0$

$\lambda = 2$
