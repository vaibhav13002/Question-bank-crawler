# JEE Advanced 2015 Paper 1 · Maths

18 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2015/paper1/2015_1.pdf`


---

## Q41 · Trigonometric Functions · OK · PDF page 21

The number of distinct solutions of the equation


$$
\frac{5}{4}\cos^2 2x + \cos^4 x + \sin^4 x + \cos^6 x + \sin^6 x = 2
$$


in the interval $[0, 2\pi]$ is


**Answer:** 8 (± 0)

**Solution:**

$\frac{5}{4}\cos^2 2x + \cos^4 x + \sin^4 x + \cos^6 x + \sin^6 x = 2$

$\Rightarrow \frac{5}{4}\cos^2 2x + 1 - \frac{1}{2}\sin^2 2x + 1 - \frac{3}{4}\sin^2 2x = 2$

$\Rightarrow \cos^2 2x = \sin^2 2x$

$\Rightarrow \tan^2 2x = 1$

Now $2x \in [0, 4\pi]$  $\Rightarrow x = \frac{\pi}{8}, \frac{3\pi}{8}, \frac{5\pi}{8}, \frac{7\pi}{8}, \frac{9\pi}{8}, \frac{11\pi}{8}, \frac{13\pi}{8}, \frac{15\pi}{8}$

so number of solutions = 8


---

## Q42 · Conic Sections · OK · PDF page 21

Let the curve $C$ be the mirror image of the parabola $y^2 = 4x$ with respect to the line $x + y + 4 = 0$. If $A$ and $B$ are the points of intersection of $C$ with the line $y = -5$, then the distance between $A$ and $B$ is


**Answer:** 4 (± 0)

**Solution:**

Let $P(t^2, 2t)$ be a point on the curve $y^2 = 4x$ and $Q(h, k)$ be its image in $x + y + 4 = 0$.

$\frac{h - t^2}{1} = \frac{k - 2t}{1} = -\frac{2(t^2 + 2t + 4)}{2}$  $\Rightarrow h = -(2t + 4)$, $k = -(t^2 + 4)$

Now $k = -5$, so $t = \pm 1$

hence $h = -2, -6$

so $A, B$ are $(-2, -5)$ and $(-6, -5)$

Hence $AB = 4$


---

## Q43 · Probability · OK · PDF page 21

The minimum number of times a fair coin needs to be tossed, so that the probability of getting at least two heads is at least 0.96, is


**Answer:** 8 (± 0)

**Solution:**

Let the coin be tossed $n$ times.

$P(\text{at least two heads}) = 1 - \left(\frac{1}{2}\right)^n - {}^nC_1\left(\frac{1}{2}\right)^n \ge 0.96$

$\Rightarrow \frac{4}{100} \ge \frac{n + 1}{2^n}$

$\Rightarrow \frac{n + 1}{2^n} \le \frac{1}{25}$  $\Rightarrow \frac{2^n}{n + 1} \ge 25$

$\Rightarrow$ least value of $n$ is 8.


---

## Q44 · Permutations and Combinations · OK · PDF page 21

Let $n$ be the number of ways in which 5 boys and 5 girls can stand in a queue in such a way that all the girls stand consecutively in the queue. Let $m$ be the number of ways in which 5 boys and 5 girls can stand in a queue in such a way that exactly four girls stand consecutively in the queue. Then the value of $\frac{m}{n}$ is


**Answer:** 5 (± 0)

**Solution:**

$n = 5! \times 6!$

$m = 5! \times {}^6C_2 \times {}^5C_4 \cdot 2! \cdot 4!$

$\frac{m}{n} = \frac{5! \times 15 \times 2 \times 5!}{5! \times 6!} = 5$


---

## Q45 · Conic Sections · OK · PDF page 21

If the normals of the parabola $y^2 = 4x$ drawn at the end points of its latus rectum are tangents to the circle $(x - 3)^2 + (y + 2)^2 = r^2$, then the value of $r^2$ is


**Answer:** 2 (± 0)

**Solution:**

Equation of normals at $(1, \pm 2)$ are

$y = -x + 3$ $\Rightarrow x + y - 3 = 0$  &  $y = x - 3$ $\Rightarrow x - y - 3 = 0$

Now $\left|\frac{3 - 2 - 3}{\sqrt{1 + 1}}\right| = r$  $\Rightarrow r^2 = 2$


---

## Q46 · Integrals · OK · PDF page 22

Let $f : \mathbb{R} \to \mathbb{R}$ be a function defined by $f(x) = \begin{cases} [x], & x \le 2 \\ 0, & x \gt 2 \end{cases}$, where $[x]$ is the greatest integer less than or equal to $x$. If $I = \int_{-1}^{2} \frac{x f(x^2)}{2 + f(x + 1)}\,dx$, then the value of $(4I - 1)$ is


**Answer:** 0 (± 0)

> ⚠️ Resonance's working is garbled (denominators printed as 3 + [x]) and ends with I = 1/4, which does agree with the answer: for 1 < x <= sqrt(2) the integrand is x/2, other parts vanish, so I = 1/4 and 4I - 1 = 0. Solution left out.

**Solution:**

*No solution in the source.*


---

## Q47 · Application of Derivatives · OK · PDF page 22

A cylindrical container is to be made from certain solid material with the following constraints: It has a fixed inner volume of $V\ \text{mm}^3$, has a 2 mm thick solid wall and is open at the top. The bottom of the container is a solid circular disc of thickness 2 mm and is of radius equal to the outer radius of the container.

If the volume of the material used to make the container is minimum when the inner radius of the container is 10 mm, then the value of $\frac{V}{250\pi}$ is


**Answer:** 4 (± 0)

**Solution:**

Inner volume $V = \pi r^2 h$

Volume of material $V_1 = \pi (r + 2)^2 \cdot 2 + \pi (r + 2)^2 h - \pi r^2 h$

$\Rightarrow V_1 = 2\pi (r + 2)^2 + \pi h (4 + 4r)$

$\Rightarrow V_1 = 2\pi (r + 2)^2 + 4\pi h (r + 1)$

$\Rightarrow V_1 = 2\pi\left((r + 2)^2 + \frac{2(r + 1)V}{\pi r^2}\right)$

$\Rightarrow \frac{dV_1}{dr} = 2\pi\left(2(r + 2) + \frac{2V}{\pi}\left(\frac{-1}{r^2} - \frac{2}{r^3}\right)\right) = 0$

$\Rightarrow 24 + \frac{2V}{\pi}\left(\frac{-(10 + 2)}{10^3}\right) = 0$

$\Rightarrow \frac{24V}{10^3 \pi} = 24$

$\Rightarrow V = 10^3 \pi$

$\Rightarrow \frac{V}{250\pi} = 4$


---

## Q48 · Integrals · OK · PDF page 22

Let $F(x) = \int_x^{x^2 + \frac{\pi}{6}} 2\cos^2 t\,dt$ for all $x \in \mathbb{R}$ and $f : \left[0, \frac{1}{2}\right] \to [0, \infty)$ be a continuous function. For $a \in \left[0, \frac{1}{2}\right]$, if $F'(a) + 2$ is the area of the region bounded by $x = 0$, $y = 0$, $y = f(x)$ and $x = a$, then $f(0)$ is


**Answer:** 3 (± 0)

**Solution:**

$F(x) = \int_x^{x^2 + \frac{\pi}{6}} 2\cos^2 t\,dt$

$F'(x) = 2\left(\cos\left(x^2 + \frac{\pi}{6}\right)\right)^2 2x - 2\cos^2 x$

$\because F'(a) + 2 = \int_0^a f(x)\,dx$

$2\left(\cos\left(a^2 + \frac{\pi}{6}\right)\right)^2 2a - 2\cos^2 a + 2 = \int_0^a f(x)\,dx$

$\Rightarrow 4\cos^2\left(a^2 + \frac{\pi}{6}\right) + 4a \cdot 2\cos\left(a^2 + \frac{\pi}{6}\right)\cdot\left(-\sin\left(a^2 + \frac{\pi}{6}\right)\right) \times 2a + 4\cos a \sin a = f(a)$

$\therefore f(0) = 4\left(\frac{\sqrt{3}}{2}\right)^2 = 3$


---

## Q49 · Matrices · OK · PDF page 23

Let $X$ and $Y$ be two arbitrary, $3 \times 3$, non-zero, skew-symmetric matrices and $Z$ be an arbitrary $3 \times 3$, non-zero, symmetric matrix. Then which of the following matrices is (are) skew symmetric?

- **(A)** $Y^3 Z^4 - Z^4 Y^3$
- **(B)** $X^{44} + Y^{44}$
- **(C)** $X^4 Z^3 - Z^3 X^4$ ✅
- **(D)** $X^{23} + Y^{23}$ ✅

**Answer:** C, D

**Solution:**

(C) $(X^4 Z^3 - Z^3 X^4)^T = (X^4 Z^3)^T - (Z^3 X^4)^T$

$= (Z^T)^3 (X^T)^4 - (X^T)^4 (Z^T)^3$

$= Z^3 X^4 - X^4 Z^3$

$= -(X^4 Z^3 - Z^3 X^4)$

(D) $(X^{23} + Y^{23})^T = -X^{23} - Y^{23}$  $\Rightarrow X^{23} + Y^{23}$ is skew-symmetric


---

## Q50 · Determinants · OK · PDF page 23

Which of the following values of $\alpha$ satisfy the equation


$$
\begin{vmatrix} (1 + \alpha)^2 & (1 + 2\alpha)^2 & (1 + 3\alpha)^2 \\ (2 + \alpha)^2 & (2 + 2\alpha)^2 & (2 + 3\alpha)^2 \\ (3 + \alpha)^2 & (3 + 2\alpha)^2 & (3 + 3\alpha)^2 \end{vmatrix} = -648\alpha\ ?
$$


- **(A)** $-4$
- **(B)** $9$ ✅
- **(C)** $-9$ ✅
- **(D)** $4$

**Answer:** B, C

**Solution:**

$R_3 \to R_3 - R_2,\ R_2 \to R_2 - R_1$


$$
\begin{vmatrix} (1 + \alpha)^2 & (1 + 2\alpha)^2 & (1 + 3\alpha)^2 \\ 3 + 2\alpha & 3 + 4\alpha & 3 + 6\alpha \\ 5 + 2\alpha & 5 + 4\alpha & 5 + 6\alpha \end{vmatrix} = -648\alpha
$$


$R_3 \to R_3 - R_2$


$$
\begin{vmatrix} (1 + \alpha)^2 & (1 + 2\alpha)^2 & (1 + 3\alpha)^2 \\ 3 + 2\alpha & 3 + 4\alpha & 3 + 6\alpha \\ 2 & 2 & 2 \end{vmatrix} = -648\alpha
$$


$C_3 \to C_3 - C_2,\ C_2 \to C_2 - C_1$


$$
\begin{vmatrix} (1 + \alpha)^2 & \alpha(2 + 3\alpha) & \alpha(2 + 5\alpha) \\ 3 + 2\alpha & 2\alpha & 2\alpha \\ 2 & 0 & 0 \end{vmatrix} = -648\alpha
$$


$\Rightarrow 2\alpha^2(2 + 3\alpha) - 2\alpha^2(2 + 5\alpha) = -324\alpha$

$\Rightarrow -4\alpha^3 = -324\alpha$  $\Rightarrow \alpha = 0, \pm 9$


---

## Q51 · Three Dimensional Geometry · OK · PDF page 23

In $\mathbb{R}^3$, consider the planes $P_1 : y = 0$ and $P_2 : x + z = 1$. Let $P_3$ be a plane, different from $P_1$ and $P_2$, which passes through the intersection of $P_1$ and $P_2$. If the distance of the point $(0, 1, 0)$ from $P_3$ is 1 and the distance of a point $(\alpha, \beta, \gamma)$ from $P_3$ is 2, then which of the following relations is (are) true?

- **(A)** $2\alpha + \beta + 2\gamma + 2 = 0$
- **(B)** $2\alpha - \beta + 2\gamma + 4 = 0$ ✅
- **(C)** $2\alpha + \beta - 2\gamma - 10 = 0$
- **(D)** $2\alpha - \beta + 2\gamma - 8 = 0$ ✅

**Answer:** B, D

**Solution:**

Let $P_3$ be $P_2 + \lambda P_1 = 0$  $\Rightarrow x + \lambda y + z - 1 = 0$

Distance from $(0, 1, 0)$ is 1

$\therefore \frac{|0 + \lambda + 0 - 1|}{\sqrt{1 + \lambda^2 + 1}} = \pm 1$

$\lambda = -\frac{1}{2}$

$\therefore$ Equation of $P_3$ is $2x - y + 2z - 2 = 0$

Distance from $(\alpha, \beta, \gamma)$ is 2

$\therefore \left|\frac{2\alpha - \beta + 2\gamma - 2}{3}\right| = 2$  $\Rightarrow 2\alpha - \beta + 2\gamma = 2 \pm 6$

$\therefore$ options (B, D) are correct.


---

## Q52 · Three Dimensional Geometry · OK · PDF page 24

In $\mathbb{R}^3$, let $L$ be a straight line passing through the origin. Suppose that all the points on $L$ are at a constant distance from the two planes $P_1 : x + 2y - z + 1 = 0$ and $P_2 : 2x - y + z - 1 = 0$. Let $M$ be the locus of the feet of the perpendiculars drawn from the points on $L$ to the plane $P_1$. Which of the following points lie(s) on $M$?

- **(A)** $\left(0, -\frac{5}{6}, -\frac{2}{3}\right)$ ✅
- **(B)** $\left(-\frac{1}{6}, -\frac{1}{3}, \frac{1}{6}\right)$ ✅
- **(C)** $\left(-\frac{5}{6}, 0, \frac{1}{6}\right)$
- **(D)** $\left(-\frac{1}{3}, 0, \frac{2}{3}\right)$

**Answer:** A, B

**Solution:**

Let $\vec{v}$ be the vector along $L$

then $\vec{v} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & -1 \\ 2 & -1 & 1 \end{vmatrix} = \hat{i} - 3\hat{j} - 5\hat{k}$

So any point on line $L$ is $A(\lambda, -3\lambda, -5\lambda)$

Foot of perpendicular from $A$ to $P_1$ is

$\frac{h - \lambda}{1} = \frac{k + 3\lambda}{2} = \frac{l + 5\lambda}{-1} = -\frac{(\lambda - 6\lambda + 5\lambda + 1)}{1 + 4 + 1} = -\frac{1}{6}$

$h = \lambda - \frac{1}{6}$, $k = -3\lambda - \frac{1}{3}$, $l = -5\lambda + \frac{1}{6}$

so foot is $\left(\lambda - \frac{1}{6}, -3\lambda - \frac{1}{3}, -5\lambda + \frac{1}{6}\right)$

So (A, B)


---

## Q53 · Conic Sections · OK · PDF page 24

Let $P$ and $Q$ be distinct points on the parabola $y^2 = 2x$ such that a circle with $PQ$ as diameter passes through the vertex $O$ of the parabola. If $P$ lies in the first quadrant and the area of the triangle $\Delta OPQ$ is $3\sqrt{2}$, then which of the following is (are) the coordinates of $P$?

- **(A)** $\left(4, 2\sqrt{2}\right)$ ✅
- **(B)** $\left(9, 3\sqrt{2}\right)$
- **(C)** $\left(\frac{1}{4}, \frac{1}{\sqrt{2}}\right)$
- **(D)** $\left(1, \sqrt{2}\right)$ ✅

**Answer:** A, D

**Solution:**

<img src="images/jeeadv-2015-p1-mat-q53/1.png" alt="the parabola y squared = 2x with O at the origin, P(t1 squared / 2, t1) in the first quadrant, Q(t2 squared / 2, t2) below the axis and a right angle at O">

$OP \perp OQ$  $\Rightarrow t_1 t_2 = -4$

Now $\frac{1}{2}\cdot OP \cdot OQ = 3\sqrt{2}$

$\Rightarrow \left|\frac{1}{2}\sqrt{\frac{t_1^4}{4} + t_1^2}\cdot\sqrt{\frac{t_2^4}{4} + t_2^2}\right| = 3\sqrt{2}$

$\Rightarrow \frac{1}{2}\cdot 4\sqrt{\frac{(t_1^2 + 4)}{4}\cdot\frac{(t_2^2 + 4)}{4}} = 3\sqrt{2}$

$\Rightarrow 4\cdot\frac{\sqrt{16 + 4(t_1^2 + t_2^2) + 16}}{16} = 9 \times 2$

$\Rightarrow 8 + t_1^2 + t_2^2 = 18$

$\Rightarrow t_1^2 + t_2^2 - 10 = 0$

$\Rightarrow t_1^4 - 10t_1^2 + 16 = 0$

$\Rightarrow t_1^2 = 2, 8$


---

## Q54 · Differential Equations · OK · PDF page 24

Let $y(x)$ be a solution of the differential equation $(1 + e^x)y' + ye^x = 1$. If $y(0) = 2$, then which of the following statements is (are) true?

- **(A)** $y(-4) = 0$ ✅
- **(B)** $y(-2) = 0$
- **(C)** $y(x)$ has a critical point in the interval $(-1, 0)$ ✅
- **(D)** $y(x)$ has no critical point in the interval $(-1, 0)$

**Answer:** A, C

**Solution:**

$(1 + e^x)\frac{dy}{dx} + ye^x = 1$

$\frac{dy}{dx} + \frac{e^x}{1 + e^x}y = \frac{1}{1 + e^x}$

I.F. $= e^{\int \frac{e^x}{1 + e^x}dx} = e^{\ln(1 + e^x)} = 1 + e^x$

complete solution

$y(1 + e^x) = \int 1\,dx$

$(1 + e^x)y = x + c$

$x = 0, y = 2 \Rightarrow c = 4$

$(1 + e^x)y = x + 4$

$y = \frac{x + 4}{e^x + 1}$

$x = -4,\ y = 0$

$x = -2,\ y = \frac{2}{e^{-2} + 1}$

$\frac{dy}{dx} = \frac{(e^x + 1)\cdot 1 - (x + 4)e^x}{(e^x + 1)^2} = \frac{e^x(-x - 3) + 1}{(e^x + 1)^2}$

$\frac{dy}{dx} = 0 \Rightarrow x + 3 = e^{-x}$

$e^x = \frac{1}{x + 3}$

<img src="images/jeeadv-2015-p1-mat-q54/1.png" alt="sketch of the curves y = x + 3 and y = e to the power minus x, meeting between x = -1 and x = 0, with the points (-1, 2) and (0, 3) marked">


---

## Q55 · Differential Equations · OK · PDF page 25

Consider the family of all circles whose centers lie on the straight line $y = x$. If this family of circles is represented by the differential equation $Py'' + Qy' + 1 = 0$, where $P, Q$ are functions of $x, y$ and $y'$ (here $y' = \frac{dy}{dx}$, $y'' = \frac{d^2y}{dx^2}$), then which of the following statements is (are) true?

- **(A)** $P = y + x$
- **(B)** $P = y - x$ ✅
- **(C)** $P + Q = 1 - x + y + y' + (y')^2$ ✅
- **(D)** $P - Q = x + y - y' - (y')^2$

**Answer:** B, C

**Solution:**

$(x - \alpha)^2 + (y - \alpha)^2 = r^2$

$x^2 + y^2 - 2\alpha x - 2\alpha y + 2\alpha^2 - r^2 = 0$

$2x + 2yy' - 2\alpha - 2\alpha y' = 0$  ...(i)

$\Rightarrow \alpha = \frac{x + yy'}{1 + y'}$  ...(ii)

again differentiating w.r.t. $x$

$2 + 2(y')^2 + 2yy'' - 2\alpha y'' = 0$

$\Rightarrow 1 + (y')^2 + yy'' - \left(\frac{x + yy'}{1 + y'}\right)y'' = 0$

$\Rightarrow 1 + y' + (y')^2 + (y')^3 + yy'' + yy'y'' - xy'' - yy'y'' = 0$

$\Rightarrow (y - x)y'' + (1 + y + (y')^2)y' + 1 = 0$

$\Rightarrow P = y - x,\ Q = 1 + y' + (y')^2$

Ans. (B, C)

Note: $P$ and $Q$ will not be unique functions as $Py'' + Qy' + Ry' - Ry' + 1 = 0$

$\Rightarrow \frac{Py'}{1 - Ry''} + \frac{Qy'}{1 - Ry'} + 1 = 0$. Hence new $P$ and $Q$ can be obtained.

So it can be a controversial problem.


---

## Q56 · Continuity and Differentiability · OK · PDF page 25

Let $g : \mathbb{R} \to \mathbb{R}$ be a differentiable function with $g(0) = 0$, $g'(0) = 0$ and $g'(1) \ne 0$. Let


$$
f(x) = \begin{cases} \frac{x}{|x|}g(x), & x \ne 0 \\ 0, & x = 0 \end{cases}
$$


and $h(x) = e^{|x|}$ for all $x \in \mathbb{R}$. Let $(f \circ h)(x)$ denote $f(h(x))$ and $(h \circ f)(x)$ denote $h(f(x))$. Then which of the following is (are) true?

- **(A)** $f$ is differentiable at $x = 0$ ✅
- **(B)** $h$ is differentiable at $x = 0$
- **(C)** $f \circ h$ is differentiable at $x = 0$
- **(D)** $h \circ f$ is differentiable at $x = 0$ ✅

**Answer:** A, D

**Solution:**

$g(0) = 0,\ g'(0) = 0,\ g'(1) \ne 0$

$f(x) = \begin{cases} g(x), & x \gt 0 \\ -g(x), & x \lt 0 \\ 0, & x = 0 \end{cases}$    $h(x) = e^{|x|}$

$f(h(x)) = g(e^{|x|}),\ h(f(x)) = e^{|g(x)|}$

$Rf'(0) = \lim_{x \to 0^+}\frac{g(x) - g(0)}{x - 0} = g'(0) = 0$

$Lf'(0) = \lim_{x \to 0^-}\frac{-g(x) - g(0)}{x - 0} = -g'(0) = 0$

$Rh'(0) = 1$ & $Lh'(0) = -1$    So $h(x)$ is non derivable at $x = 0$

Now $\lim_{x \to 0}\frac{f(h(x)) - f(h(0))}{x} = \lim_{x \to 0}\frac{g(e^{|x|}) - g(1)}{x}$

$R(f(h(x)))' = \lim_{x \to 0^+}\frac{g(e^x) - g(1)}{x} = \lim_{x \to 0^+}\frac{g(e^x) - g(1)}{e^x - 1}\cdot\frac{e^x - 1}{x} = g'(1)$

$L(f(h(x)))' = -g'(1)$    Hence $f(h(x))$ is non derivable at $x = 0$

Since $x = 0$ is repeated root of $g(x)$

So $e^{|g(x)|}$ is differentiable at $x = 0$

hence (A), (D)


---

## Q57 · Relations and Functions · OK · PDF page 26

Let $f(x) = \sin\left(\frac{\pi}{6}\sin\left(\frac{\pi}{2}\sin x\right)\right)$ for all $x \in \mathbb{R}$ and $g(x) = \frac{\pi}{2}\sin x$ for all $x \in \mathbb{R}$. Let $(f \circ g)(x)$ denote $f(g(x))$ and $(g \circ f)(x)$ denote $g(f(x))$. Then which of the following is (are) true?

- **(A)** Range of $f$ is $\left[-\frac{1}{2}, \frac{1}{2}\right]$ ✅
- **(B)** Range of $f \circ g$ is $\left[-\frac{1}{2}, \frac{1}{2}\right]$ ✅
- **(C)** $\lim_{x \to 0}\frac{f(x)}{g(x)} = \frac{\pi}{6}$ ✅
- **(D)** There is an $x \in \mathbb{R}$ such that $(g \circ f)(x) = 1$

**Answer:** A, B, C

**Solution:**

$f(x) = \sin\left(\frac{\pi}{6}\sin\left(\frac{\pi}{2}\sin x\right)\right)$

Let $\frac{\pi}{2}\sin x = \theta$    $\because \theta \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$

$\therefore f(x) = \sin\left(\frac{\pi}{6}\sin\theta\right)$

Let $\frac{\pi}{6}\sin\theta = \phi$    $\therefore \phi \in \left[-\frac{\pi}{6}, \frac{\pi}{6}\right]$

$\therefore f(x) = \sin\phi \in \left[-\frac{1}{2}, \frac{1}{2}\right]$    $\therefore$ (A)

Now $f \circ g(x) = \sin\left(\frac{\pi}{6}\sin\left(\frac{\pi}{2}\sin\left(\frac{\pi}{2}\sin x\right)\right)\right)$

Clearly, range of $f \circ g$ is also $\left(-\frac{1}{2}, \frac{1}{2}\right)$    $\therefore$ (B)

Now, $\lim_{x \to 0}\frac{\sin\left(\frac{\pi}{6}\sin\left(\frac{\pi}{2}\sin x\right)\right)}{\frac{\pi}{2}\sin x}$

$= \lim_{x \to 0}\frac{2}{\pi}\cdot\frac{\sin\left(\frac{\pi}{6}\sin\left(\frac{\pi}{2}\sin x\right)\right)}{\frac{\pi}{6}\sin\left(\frac{\pi}{2}\sin x\right)}\times\frac{\frac{\pi}{6}\sin\left(\frac{\pi}{2}\sin x\right)}{\sin x}\times\frac{\sin x}{x}\times x$

$= \lim_{x \to 0}\frac{2}{\pi}\times\frac{\pi}{6}\times\frac{\sin\left(\frac{\pi}{2}\sin x\right)}{\frac{\pi}{2}\sin x}\times\frac{\frac{\pi}{2}\sin x}{x}$

$= \frac{1}{3}\times\frac{\pi}{2} = \frac{\pi}{6}$    $\therefore$ (C)

Now, $g \circ f(x) = 1$

$\Rightarrow \frac{\pi}{2}\sin\left(\frac{\pi}{6}\sin\left(\frac{\pi}{2}\sin x\right)\right) = 1$

$\Rightarrow \sin\left(\frac{\pi}{6}\sin\left(\frac{\pi}{2}\sin x\right)\right) = \frac{2}{\pi} \cong \frac{2}{3.14} \gt \frac{1}{2}$    $\therefore$ (D)


---

## Q58 · Vector Algebra · OK · PDF page 26

Let $\Delta PQR$ be a triangle. Let $\vec{a} = \overrightarrow{QR}$, $\vec{b} = \overrightarrow{RP}$ and $\vec{c} = \overrightarrow{PQ}$. If $|\vec{a}| = 12$, $|\vec{b}| = 4\sqrt{3}$ and $\vec{b}\cdot\vec{c} = 24$, then which of the following is (are) true?

- **(A)** $\frac{|\vec{c}|^2}{2} - |\vec{a}| = 12$ ✅
- **(B)** $\frac{|\vec{c}|^2}{2} + |\vec{a}| = 30$
- **(C)** $|\vec{a}\times\vec{b} + \vec{c}\times\vec{a}| = 48\sqrt{3}$ ✅
- **(D)** $\vec{a}\cdot\vec{b} = -72$ ✅

**Answer:** A, C, D

**Solution:**

<img src="images/jeeadv-2015-p1-mat-q58/1.png" alt="triangle PQR with a = QR, b = RP and c = PQ drawn as vectors">

$\vec{a} + \vec{b} + \vec{c} = 0$

$\Rightarrow \vec{b} + \vec{c} = -\vec{a}$

$\Rightarrow 48 + \vec{c}^2 + 48 = 144$

$\Rightarrow \vec{c}^2 = 48$

$\Rightarrow |\vec{c}| = 4\sqrt{3}$

$\therefore \frac{|\vec{c}|^2}{2} - |\vec{a}| = 24 - 12 = 12$    Ans. (A)

Further $\vec{a} + \vec{b} = -\vec{c}$

$\Rightarrow 144 + 48 + 2\vec{a}\cdot\vec{b} = 48$

$\Rightarrow \vec{a}\cdot\vec{b} = -72$    Ans. (D)

$\because \vec{a} + \vec{b} + \vec{c} = 0$

$\Rightarrow \vec{a}\times\vec{b} + \vec{a}\times\vec{c} = 0$

$\therefore |\vec{a}\times\vec{b} + \vec{c}\times\vec{a}| = 2|\vec{a}\times\vec{b}| = 2\sqrt{144\cdot 48 - (72)^2} = 48\sqrt{3}$    Ans. (C)
