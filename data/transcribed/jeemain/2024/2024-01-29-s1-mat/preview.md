# 29 Jan 2024 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-01-29-s1/careerpoint_que_1733316049.pdf`


---

## Q61 · Integrals · OK · PDF page 18

If the value of the integral $\displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \left(\frac{x^2 \cos x}{1 + \pi^x} + \frac{1 + \sin^2 x}{1 + e^{\sin x^{2003}}}\right) dx = \frac{\pi}{4}(\pi + a) - 2$, then the value of <i>a</i> is-

- **(A)** $\frac{3}{2}$
- **(B)** 3 ✅
- **(C)** 2
- **(D)** $-\frac{3}{2}$

**Answer:** B

**Solution:**


$$
I = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \left(\frac{x^2 \cos x}{1 + \pi^x} + \frac{1 + \sin^2 x}{1 + e^{\sin x^{2003}}}\right) dx
$$



$$
I = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} \left(\frac{x^2 \cos x}{1 + \pi^{-x}} + \frac{1 + \sin^2 x}{1 + e^{-\sin x^{2003}}}\right) dx
$$



$$
2I = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}} (x^2 \cos x + \sin^2 x + 1)\, dx
$$



$$
2I = 2\int_0^{\frac{\pi}{2}} (x^2 \cos x + \sin^2 x + 1)\, dx
$$



$$
I = \int_0^{\frac{\pi}{2}} \left(x^2 \cos x + \frac{1 - \cos 2x}{2} + 1\right) dx = \int_0^{\frac{\pi}{2}} \left(x^2 \cos x + \frac{3}{2} - \frac{\cos 2x}{2}\right) dx
$$


$= x^2 \sin x - \int 2x \sin x\, dx + \frac{3}{2}x - \frac{\sin 2x}{4}$

$= x^2 \sin x - \left[2x(-\cos x) - \int 2(-\cos x)\, dx + \frac{3x}{2} - \frac{\sin 2x}{4}\right]$

$= \left[x^2 \sin x + 2x \cos x - 2\sin x + \frac{3x}{2} - \frac{\sin 2x}{4}\right]_0^{\frac{\pi}{2}}$

$= \frac{\pi^2}{4} + \frac{3\pi}{4} - 2$

$\Rightarrow a = 3$


---

## Q62 · Integrals · OK · PDF page 19

For $x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, if $y(x) = \displaystyle\int \frac{\operatorname{cosec} x + \sin x}{\operatorname{cosec} x \sec x + \tan x \sin^2 x}\, dx$, and $\displaystyle\lim_{x \to \left(\frac{\pi}{2}\right)^-} y(x) = 0$ then $y\left(\frac{\pi}{4}\right)$ is equal to-

- **(A)** $\frac{1}{2}\tan^{-1}\left(\frac{1}{\sqrt{2}}\right)$
- **(B)** $-\frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{1}{\sqrt{2}}\right)$
- **(C)** $\tan^{-1}\left(\frac{1}{\sqrt{2}}\right)$
- **(D)** $\frac{1}{\sqrt{2}}\tan^{-1}\left(-\frac{1}{2}\right)$ ✅

**Answer:** D

**Solution:**


$$
y(x) = \int \frac{\operatorname{cosec} x + \sin x}{\operatorname{cosec} x \sec x + \tan x \sin^2 x}\, dx = \int \frac{\frac{1}{\sin x} + \sin x}{\frac{1}{\sin x \cos x} + \frac{\sin^3 x}{\cos x}}\, dx
$$



$$
= \int \frac{\frac{1 + \sin^2 x}{\sin x}}{\frac{1 + \sin^4 x}{\sin x \cos x}}\, dx = \int \frac{(1 + \sin^2 x)\cos x}{1 + \sin^4 x}\, dx
$$


Put $\sin x = t$ $\therefore \cos x\, dx = dt$


$$
\int \frac{1 + t^2}{1 + t^4}\, dt = \int \frac{1 + \frac{1}{t^2}}{t^2 + \frac{1}{t^2}}\, dt
$$


Let $t - \frac{1}{t} = u$, $\left(1 + \frac{1}{t^2}\right) dt = du$

and $\left(t - \frac{1}{t}\right)^2 = u^2 \Rightarrow t^2 + \frac{1}{t^2} = u^2 + 2$


$$
\therefore \int \frac{du}{u^2 + 2} = \frac{1}{\sqrt{2}}\tan^{-1}\frac{u}{\sqrt{2}} + c
$$



$$
y(x) = \frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{\sin x - \frac{1}{\sin x}}{\sqrt{2}}\right) + c
$$



$$
\lim_{x \to \left(\frac{\pi}{2}\right)^-} \frac{1}{\sqrt{2}}\tan^{-1}\frac{\sin^2 x - 1}{\sqrt{2}\sin x} + c = 0 \Rightarrow c = 0
$$



$$
\therefore y(x) = \frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{\sin^2 x - 1}{\sqrt{2}\sin x}\right)
$$



$$
y\left(\frac{\pi}{4}\right) = \frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{\frac{1}{2} - 1}{\sqrt{2} \times \frac{1}{\sqrt{2}}}\right) = \frac{1}{\sqrt{2}}\tan^{-1}\left(\frac{-1}{2}\right)
$$



---

## Q63 · Straight Lines · OK · PDF page 20

In a $\Delta ABC$, suppose $y = x$ is the equation of the bisector of the angle B and the equation of the side AC is $2x - y = 2$. If $2AB = BC$ and the points A and B are respectively $(4, 6)$ and $(\alpha, \beta)$, then $\alpha + 2\beta$ is equal to

- **(A)** 39
- **(B)** 42 ✅
- **(C)** 48
- **(D)** 45

**Answer:** B

**Solution:**

<img src="images/jeemain-2024-01-29-s1-mat-q63/1.png" alt="Triangle ABC with A(4, 6), B(alpha, beta), C(h, k), bisector y = x from B meeting AC at D(2, 2), and A'(6, 4) on BC">

$\because$ B lies on $y = x$ $\therefore \alpha = \beta$

Let coordinate of C be $(h, k)$

Here AB : CB = 1 : 2 = AD : CD

Equation of line AC : $2x - y = 2$ ...(1)

and BD : $x = y$ ...(2)

From (1) and (2) coordinate of D = $(2, 2)$

$\because \left(\frac{h + 8}{3}, \frac{k + 12}{3}\right) = (2, 2)$ $\therefore (h, k) = (-2, -6)$

Equation of line BA'C is : $y - 4 = \frac{5}{4}(x - 6)$

$\because x = y = \alpha \Rightarrow \alpha = 14$

$\therefore \alpha + 2\beta = 3 \times 14 = 42$


---

## Q64 · Limits and Derivatives · OK · PDF page 21


$$
\lim_{x \to \frac{\pi}{2}} \left(\frac{1}{\left(x - \frac{\pi}{2}\right)^2} \int_{x^3}^{\left(\frac{\pi}{2}\right)^3} \cos\left(t^{1/3}\right) dt\right)
$$


is equal to-

- **(A)** $\frac{3\pi}{4}$
- **(B)** $\frac{3\pi}{8}$
- **(C)** $\frac{3\pi^2}{4}$
- **(D)** $\frac{3\pi^2}{8}$ ✅

**Answer:** D

**Solution:**


$$
\lim_{x \to \frac{\pi}{2}} \left(\frac{1}{\left(x - \frac{\pi}{2}\right)^2} \int_{x^3}^{\left(\frac{\pi}{2}\right)^3} \cos\left(t^{1/3}\right) dt\right)
$$


Applying L-H rule (by Leibnitz theorem)


$$
\lim_{x \to \frac{\pi}{2}} \frac{\cos\left(\frac{\pi}{2}\right) \times 0 - \cos x\,(3x^2)}{2\left(x - \frac{\pi}{2}\right)(1)}
$$



$$
\lim_{x \to \frac{\pi}{2}} \left(-\frac{\sin\left(\frac{\pi}{2} - x\right)}{\left(x - \frac{\pi}{2}\right)}\right)\left(\frac{3}{2}x^2\right) = \frac{3}{2}\left(\frac{\pi}{2}\right)^2 = \frac{3\pi^2}{8}
$$


So, option (4) is correct.


---

## Q65 · Three Dimensional Geometry · OK · PDF page 21

Let PQR be a triangle with $R(-1, 4, 2)$. Suppose $M(2, 1, 2)$ is the mid-point of PQ. The distance of the centroid of $\Delta PQR$ from the point of intersection of the lines $\frac{x - 2}{0} = \frac{y}{2} = \frac{z + 3}{-1}$ and $\frac{x - 1}{1} = \frac{y + 3}{-3} = \frac{z + 1}{1}$ is-

- **(A)** $\sqrt{69}$ ✅
- **(B)** 69
- **(C)** $\sqrt{99}$
- **(D)** 9

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-01-29-s1-mat-q65/1.png" alt="Triangle PQR with P(x1, y1, z1), Q(x2, y2, z2), R(-1, 4, 2) and M(2, 1, 2) the mid-point of PQ">

Given two lines are $\frac{x - 2}{0} = \frac{y}{2} = \frac{z + 3}{-1} = \lambda$ (let) and $\frac{x - 1}{1} = \frac{y + 3}{-3} = \frac{z + 1}{1} = \mu$ (let)

for point of intersection

$x = 2, y = 2\lambda, z = -\lambda - 3$ (General point of line 1)

$x = \mu + 1, y = -3\mu - 3, z = \mu - 1$ (General point of line 2)

$2 = \mu + 1 \Rightarrow \mu = 1$

$2\lambda = -3\mu - 3 \Rightarrow \lambda = -3$

Point of intersection of two lines is $(2, -6, 0)$

$\because$ M is the mid point of PQ, $\therefore x_1 + x_2 = 4, y_1 + y_2 = 2, z_1 + z_2 = 4$

Centroid of $\Delta PQR = \left(\frac{x_1 + x_2 - 1}{3}, \frac{y_1 + y_2 + 4}{3}, \frac{z_1 + z_2 + 2}{3}\right) = (1, 2, 2)$

$\therefore$ distance between $(1, 2, 2)$ and $(2, -6, 0)$ $= \sqrt{1^2 + 8^2 + 2^2} = \sqrt{69}$


---

## Q66 · Vector Algebra · OK · PDF page 22

Let O be the origin and the position vectors of A and B be $2\hat{i} + 2\hat{j} + \hat{k}$ and $2\hat{i} + 4\hat{j} + 4\hat{k}$ respectively. If the internal bisector of $\angle AOB$ meets the line AB at C, then the length of OC is-

- **(A)** $\frac{2}{3}\sqrt{34}$ ✅
- **(B)** $\frac{3}{2}\sqrt{34}$
- **(C)** $\frac{3}{2}\sqrt{31}$
- **(D)** $\frac{2}{3}\sqrt{31}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-01-29-s1-mat-q66/1.png" alt="Triangle OAB with OA = 3, OB = 6, A(2,2,1), B(2,4,4) and C dividing AB in ratio 1 : 2">

Position vector of C $= \frac{6\hat{i} + 8\hat{j} + 6\hat{k}}{3}$

$\therefore |\overrightarrow{OC}| = \frac{1}{3}\sqrt{36 + 64 + 36} = \frac{1}{3}\sqrt{136} = \frac{2}{3}\sqrt{34}$


---

## Q67 · Differential Equations · OK · PDF page 22

A function $y = f(x)$ satisfies $f(x)\sin 2x + \sin x - (1 + \cos^2 x) f'(x) = 0$ with condition $f(0) = 0$. Then, $f\left(\frac{\pi}{2}\right)$ is equal to-

- **(A)** -1
- **(B)** 1 ✅
- **(C)** 2
- **(D)** 0

**Answer:** B

**Solution:**

$y \cdot \sin 2x + \sin x - (1 + \cos^2 x)\frac{dy}{dx} = 0$

$(1 + \cos^2 x)\frac{dy}{dx} - (\sin 2x)y = \sin x$

$\frac{dy}{dx} - \left(\frac{\sin 2x}{1 + \cos^2 x}\right)y = \frac{\sin x}{1 + \cos^2 x}$

It is of the form : $\frac{dy}{dx} + P(x)y = Q(x)$

I.F. $= e^{\int P(x)\, dx} = e^{-\int \frac{\sin 2x}{1 + \cos^2 x} dx}$

Let $I = \int \frac{\sin 2x}{1 + \cos^2 x}\, dx = 2\int \frac{\sin x \cos x}{1 + \cos^2 x}\, dx = -\int \frac{2t\, dt}{1 + t^2}$ $[\cos x = t, -\sin x\, dx = dt]$

$= -\int \frac{du}{u}$ $[1 + t^2 = u, 2t\, dt = du]$ $= -\ln u = -\ln|1 + t^2|$

$I = -\ln|1 + \cos^2 x|$

$\therefore$ I.F. $= e^{\ln|1 + \cos^2 x|} = 1 + \cos^2 x$

$\Rightarrow y \cdot (\text{I.F.}) = \int Q(x)(\text{I.F.})\, dx$

$y(1 + \cos^2 x) = \int \frac{\sin x}{(1 + \cos^2 x)}(1 + \cos^2 x)\, dx$

$y(1 + \cos^2 x) = -\cos x + c$

$\because f(0) = 0$ ; $c = 1$

$\Rightarrow y(1 + \cos^2 x) = -\cos x + 1$

Now, $f\left(\frac{\pi}{2}\right)$ is $\Rightarrow y\left(1 + \cos^2\frac{\pi}{2}\right) = -\cos\frac{\pi}{2} + 1 \Rightarrow y = 1$


---

## Q68 · Complex Numbers and Quadratic Equations · OK · PDF page 23

If $z = \frac{1}{2} - 2i$ is such that $|z + 1| = \alpha z + \beta(1 + i)$, $i = \sqrt{-1}$ and $\alpha, \beta \in \mathbb{R}$, then $\alpha + \beta$ is equal to-

- **(A)** -4
- **(B)** 2
- **(C)** -1
- **(D)** 3 ✅

**Answer:** D

**Solution:**

$\left|\frac{1}{2} - 2i + 1\right| = \alpha\left(\frac{1}{2} - 2i\right) + \beta(1 + i)$

$\sqrt{\frac{9}{4} + 4} = \alpha\left(\frac{1}{2} - 2i\right) + \beta(1 + i)$

$\frac{5}{2} = \alpha\left(\frac{1}{2}\right) + \beta + i(-2\alpha + \beta)$

$\frac{\alpha}{2} + \beta = \frac{5}{2}$ ...(i)

$-2\alpha + \beta = 0$ ...(ii)

Solving (i) and (ii): $\frac{\alpha}{2} + 2\alpha = \frac{5}{2} \Rightarrow \frac{5}{2}\alpha = \frac{5}{2}$

$\alpha = 1$ and $\beta = 2$

$\therefore \alpha + \beta = 3$


---

## Q69 · Application of Derivatives · OK · PDF page 24

Consider the function $f : \left[\frac{1}{2}, 1\right] \to \mathbb{R}$ defined by $f(x) = 4\sqrt{2}x^3 - 3\sqrt{2}x - 1$. Consider the statements

(I) The curve $y = f(x)$ intersects the x-axis exactly at one point.

(II) The curve $y = f(x)$ intersects the x-axis at $x = \cos\frac{\pi}{12}$

Then

- **(A)** Both (I) and (II) are incorrect.
- **(B)** Only (II) is correct.
- **(C)** Only (I) is correct.
- **(D)** Both (I) and (II) are correct. ✅

**Answer:** D

**Solution:**

$f'(x) = 12\sqrt{2}x^2 - 3\sqrt{2}$

Which is positive for $x \in \left[\frac{1}{2}, 1\right]$ and $f\left(\frac{1}{2}\right) \lt 0, f(1) \gt 0$

Hence, only one solution in $\left[\frac{1}{2}, 1\right]$

$\therefore$ Statement I is correct.

Let $x = \cos\theta$

$f(x) = \sqrt{2}(4\cos^3\theta - 3\cos\theta) - 1 = 0$

$\sqrt{2}\cos 3\theta - 1 = 0 \Rightarrow \cos 3\theta = \cos\frac{\pi}{4}$

$\theta = \frac{\pi}{12}$

Statement II is also correct.


---

## Q70 · Sequences and Series · OK · PDF page 24

In an A.P., the sixth term $a_6 = 2$. If the product $a_1 a_4 a_5$ is the greatest, then the common difference of the A.P. is equal to

- **(A)** $\frac{5}{8}$
- **(B)** $\frac{2}{3}$
- **(C)** $\frac{3}{2}$
- **(D)** $\frac{8}{5}$ ✅

**Answer:** D

**Solution:**

Let first term = a, Common difference = d

Given, $a + 5d = 2$ ...(1)

Product (P) $= a_1 a_4 a_5 = a(a + 3d)(a + 4d)$

From (1), $P = (2 - 5d)(2 - 2d)(2 - d)$

$\frac{dP}{dd} = (2 - 5d)(2 - d)(-2) + (2 - 5d)(2 - 2d)(-1) + (-5)(2 - d)(2 - 2d)$

$= -2[(d - 2)(5d - 2) + (d - 1)(5d - 2) + 5(d - 1)(d - 2)]$

$= -2[5d^2 + 4 - 12d + 5d^2 + 2 - 7d + 5d^2 + 10 - 15d]$

$= -2[15d^2 - 34d + 16] \Rightarrow d = \frac{8}{5}$ or $\frac{2}{3}$ (Critical points)

<img src="images/jeemain-2024-01-29-s1-mat-q70/1.png" alt="Sign scheme of dP/dd: negative before 2/3, positive between 2/3 and 8/5, negative after 8/5">

at $\left(\frac{8}{5}\right)$, Product attains maxima

Answer is $\frac{8}{5}$


---

## Q71 · Trigonometric Functions · OK · PDF page 25

If $\alpha, -\frac{\pi}{2} \lt \alpha \lt \frac{\pi}{2}$ is the solution of $4\cos\theta + 5\sin\theta = 1$, then the value of $\tan\alpha$ is-

- **(A)** $\frac{10 - \sqrt{10}}{6}$
- **(B)** $\frac{\sqrt{10} - 10}{12}$ ✅
- **(C)** $\frac{\sqrt{10} - 10}{6}$
- **(D)** $\frac{10 - \sqrt{10}}{12}$

**Answer:** B

**Solution:**

$\alpha, -\frac{\pi}{2} \lt \alpha \lt \frac{\pi}{2}$ is solution of $4\cos\theta + 5\sin\theta = 1$

So, $4\cos\alpha + 5\sin\alpha = 1$

Divide both sides by $\cos\alpha$ $\left(\text{as } \alpha \ne \frac{\pi}{2}, -\frac{\pi}{2}, \text{ so we can divide by } \cos\alpha\right)$

$\Rightarrow 4 + 5\tan\alpha = \sec\alpha$

$\Rightarrow 4 + 5\tan\alpha = \sqrt{1 + \tan^2\alpha}$

Square both sides,

$\Rightarrow 16 + 25\tan^2\alpha + 40\tan\alpha = 1 + \tan^2\alpha$

$\Rightarrow 24\tan^2\alpha + 40\tan\alpha + 15 = 0$

$\Rightarrow \tan\alpha = \frac{-40 \pm \sqrt{1600 - 4 \times 24 \times 15}}{48}$

$\Rightarrow \tan\alpha = \frac{-10 \pm \sqrt{10}}{12}$

So $\tan\alpha = \frac{-10 + \sqrt{10}}{12}$


---

## Q72 · Determinants · OK · PDF page 25

Let $A = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \alpha & \beta \\ 0 & \beta & \alpha \end{bmatrix}$ and $|2A|^3 = 2^{21}$ where $\alpha, \beta \in \mathbb{Z}$, then a value of $\alpha$ is-

- **(A)** 5 ✅
- **(B)** 9
- **(C)** 17
- **(D)** 3

**Answer:** A

**Solution:**


$$
A = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \alpha & \beta \\ 0 & \beta & \alpha \end{bmatrix}, \quad 2A = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2\alpha & 2\beta \\ 0 & 2\beta & 2\alpha \end{bmatrix}
$$


$|2A| = 2(4\alpha^2 - 4\beta^2)$

$|2A|^3 = 8(4\alpha^2 - 4\beta^2)^3 = 2^{21}$ (given)

$\Rightarrow (4\alpha^2 - 4\beta^2)^3 = 2^{18} = (2^6)^3$

$\Rightarrow 4(\alpha^2 - \beta^2) = 2^6$

$\Rightarrow \alpha^2 - \beta^2 = 2^4 = 16$

Now as $\alpha, \beta \in \mathbb{Z}$, $(\alpha, \beta) = (5, 3)$ is a possible pair.

So $\alpha = 5$


---

## Q73 · Vector Algebra · OK · PDF page 26

Let $\vec{a}$, $\vec{b}$ and $\vec{c}$ be three non-zero vectors such that $\vec{b}$ and $\vec{c}$ are non-collinear. If $\vec{a} + 5\vec{b}$ is collinear with $\vec{c}$, $\vec{b} + 6\vec{c}$ is collinear with $\vec{a}$ and $\vec{a} + \alpha\vec{b} + \beta\vec{c} = \vec{0}$, then $\alpha + \beta$ is equal to-

- **(A)** 35 ✅
- **(B)** -30
- **(C)** -25
- **(D)** 30

**Answer:** A

**Solution:**

$\vec{a} + 5\vec{b}$ is collinear with $\vec{c}$

$\vec{a} + 5\vec{b} = \lambda\vec{c}$

$\vec{a} = \lambda\vec{c} - 5\vec{b}$ ...(i)

$\vec{b} + 6\vec{c}$ is collinear with $\vec{a}$

$\vec{b} + 6\vec{c} = \mu\vec{a} = \mu(\lambda\vec{c} - 5\vec{b}) = \mu\lambda\vec{c} - 5\mu\vec{b}$

$\vec{b}(1 + 5\mu) = \vec{c}(\lambda\mu - 6)$

$\Rightarrow 1 + 5\mu = 0 \Rightarrow \mu = -\frac{1}{5}$ and $\lambda\mu - 6 = 0$

$\lambda\left(-\frac{1}{5}\right) = 6 \Rightarrow \lambda = -30$

By equation (i), we get : $\vec{a} + 5\vec{b} + 30\vec{c} = 0$

Compare it with $\vec{a} + \alpha\vec{b} + \beta\vec{c} = 0$

$\alpha = 5, \beta = 30$

$\Rightarrow \alpha + \beta = 35$


---

## Q74 · Relations and Functions · OK · PDF page 26

If $f(x) = \begin{cases} 2 + 2x, & -1 \le x \lt 0 \\ 1 - \frac{x}{3}, & 0 \le x \le 3 \end{cases}$ ; $g(x) = \begin{cases} -x, & -3 \le x \le 0 \\ x, & 0 \lt x \le 1 \end{cases}$, then range of $(f \circ g)(x)$ is-

- **(A)** [0, 1] ✅
- **(B)** (0, 1]
- **(C)** [0, 1)
- **(D)** [0, 3)

**Answer:** A

**Solution:**

$g(x) = \begin{cases} -x, & -3 \le x \le 0 \\ x, & 0 \lt x \le 1 \end{cases} \Rightarrow g(x)$ is nothing but a part of $|x|$

$\Rightarrow g(x) = |x|, x \in [-3, 1] \Rightarrow g(x) \ge 0$ $(\because |x| \ge 0)$

$\Rightarrow f(g(x)) = \begin{cases} 2 + 2|x|, & -1 \lt |x| \lt 0 \\ 1 - \frac{|x|}{3}, & 0 \le |x| \le 3 \end{cases}$

$\Rightarrow f(g(x)) = 1 - \frac{|x|}{3}, |x| \in [0, 3]$

Range of $f(g(x))$: $|x| \in [0, 3] \Rightarrow -\frac{|x|}{3} \in [-1, 0]$

$1 - \frac{|x|}{3} \in [0, 1]$

Range of $f(g(x)) = [0, 1]$


---

## Q75 · Sequences and Series · OK · PDF page 27

If in a G.P. of 64 terms, the sum of all the terms is 7 times the sum of the odd terms of the G.P. then the common ratio of the G.P. is equal to

- **(A)** 6 ✅
- **(B)** 7
- **(C)** 4
- **(D)** 5

**Answer:** A

**Solution:**

Let the G.P. is $a, ar, ar^2, \ldots$

As given


$$
\frac{a(r^{64} - 1)}{r - 1} = 7 \cdot \frac{a((r^2)^{32} - 1)}{r^2 - 1}
$$


$\Rightarrow r^2 - 1 = 7r - 7$

$\Rightarrow r^2 - 7r + 6 = 0$

$\Rightarrow r = 1$ (Rejected) or $r = 6$.


---

## Q76 · Continuity and Differentiability · OK · PDF page 27

Suppose $f(x) = \dfrac{(2^x + 2^{-x})\tan x\sqrt{\tan^{-1}(x^2 - x + 1)}}{(7x^2 + 3x + 1)^3}$. Then the value of $f'(0)$ is equal to-

- **(A)** $\frac{\pi}{2}$
- **(B)** $\sqrt{\pi}$ ✅
- **(C)** 0
- **(D)** $\pi$

**Answer:** B

**Solution:**

Let $f(x) = \tan x\, g(x)$

where $g(x) = \dfrac{(2^x + 2^{-x})\sqrt{\tan^{-1}(x^2 - x + 1)}}{(7x^2 + 3x + 1)^3}$

$\Rightarrow f'(x) = \sec^2 x\, g(x) + \tan x\, g'(x)$

$f'(0) = \sec^2(0)g(0) + \tan 0\, g'(0) = g(0)$


$$
g(0) = \frac{(2^0 + 2^{-0})\sqrt{\tan^{-1}(0^2 - 0 + 1)}}{(7(0)^2 + 3(0) + 1)^3} = 2\sqrt{\tan^{-1}1} = 2\sqrt{\frac{\pi}{4}} = \sqrt{\pi}
$$



---

## Q77 · Matrices · OK · PDF page 27

Let A be a square matrix such that $AA^T = I$. Then $\frac{1}{2}A[(A + A^T)^2 + (A - A^T)^2]$ is equal to-

- **(A)** $A^2 + A^T$
- **(B)** $A^2 + I$
- **(C)** $A^3 + I$
- **(D)** $A^3 + A^T$ ✅

**Answer:** D

**Solution:**

Let $B = \frac{1}{2}A[(A + A^T)^2 + (A - A^T)^2]$

$B = \frac{1}{2}A(A^2 + (A^T)^2 + AA^T + A^TA + A^2 + (A^T)^2 - AA^T - A^TA)$

$B = \frac{1}{2}A(2A^2 + 2(A^T)^2) = A(A^2 + A^T \cdot A^T)$

$= A^3 + AA^TA^T = A^3 + A^T$


---

## Q78 · Straight Lines · OK · PDF page 28

Let $\left(5, \frac{a}{4}\right)$ be the circumcentre of a triangle with vertices $A(a, -2)$, $B(a, 6)$ and $C\left(\frac{a}{4}, -2\right)$. Let $\alpha$ denote the circumradius, $\beta$ denote the area and $\gamma$ denote the perimeter of the triangle. Then $\alpha + \beta + \gamma$ is-

- **(A)** 62
- **(B)** 60
- **(C)** 30
- **(D)** 53 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-01-29-s1-mat-q78/1.png" alt="Points A(a, -2) and B(a, 6) on the line x = a with the perpendicular bisector of AB through (a, 2)">

Circumcentre lie on perpendicular bisector of AB $\Rightarrow y = 2$

$\Rightarrow \frac{a}{4} = 2 \Rightarrow a = 8$

<img src="images/jeemain-2024-01-29-s1-mat-q78/2.png" alt="Right triangle with C(2, -2), A(8, -2), B(8, 6); CA = 6 and AB = 8">

$\Rightarrow$ Perimeter $= 6 + 8 + 10 = 24$

Area $= \frac{6 \times 8}{2} = 24$

Circumradius = half of hypotenuse $= \frac{10}{2} = 5$

$\alpha + \beta + \gamma \Rightarrow 24 + 24 + 5 = 53$


---

## Q79 · Relations and Functions · OK · PDF page 28

Let R be a relation on $\mathbb{Z} \times \mathbb{Z}$ defined by $(a, b)\, R\, (c, d)$ if and only if $ad - bc$ is divisible by 5. Then R is

- **(A)** Reflexive and symmetric but not transitive ✅
- **(B)** Reflexive but neither symmetric nor transitive
- **(C)** Reflexive and transitive but not symmetric
- **(D)** Reflexive, symmetric and transitive

**Answer:** A

**Solution:**

$(a, b)\, R\, (c, d) \Rightarrow ad - bc$ is divisible by 5

$\Rightarrow cb - da$ is also divisible by 5 $\Rightarrow (c, d)\, R\, (a, b)$

$\Rightarrow$ R is symmetric relation

If $(a, b)\, R\, (a, b) \Rightarrow ab - ba = 0$ is divisible by 5

$\Rightarrow$ R is reflexive

$\Rightarrow$ Not transitive

For example take : $(a, b) \equiv (6, 1), (c, d) = (0, 0), (e, f) = (1, 7)$


---

## Q80 · Probability · OK · PDF page 29

A fair die is thrown until 2 appears. Then the probability, that 2 appears in even number of throws, is-

- **(A)** $\frac{6}{11}$
- **(B)** $\frac{5}{6}$
- **(C)** $\frac{5}{11}$ ✅
- **(D)** $\frac{1}{6}$

**Answer:** C

**Solution:**

A : 2 appears in even number of throws

B : 2 appears on die

$\Rightarrow P(B) = \frac{1}{6}, P(\bar{B}) = \frac{5}{6}$

$P(A) = P(\bar{B})P(B) + P(\bar{B})P(\bar{B})P(\bar{B})P(B) + P(\bar{B})P(\bar{B})P(\bar{B})P(\bar{B})P(\bar{B})P(B) + \ldots$

$\Rightarrow P(A) = \frac{5}{6} \cdot \frac{1}{6} + \left(\frac{5}{6}\right)^3 \cdot \frac{1}{6} + \left(\frac{5}{6}\right)^5 \cdot \frac{1}{6} + \ldots$


$$
= \frac{\frac{5}{36}}{1 - \frac{5^2}{6^2}} = \frac{\frac{5}{36}}{\frac{36 - 25}{36}} = \frac{5}{11}
$$



---

## Q81 · Binomial Theorem · OK · PDF page 29

If $\frac{{}^{11}C_1}{2} + \frac{{}^{11}C_2}{3} + \ldots + \frac{{}^{11}C_9}{10} = \frac{n}{m}$ with $\gcd(n, m) = 1$, then $n + m$ is equal to \_\_\_\_\_\_\_.


**Answer:** 2041 (± 0)

**Solution:**

$(1 + x)^{11} = {}^{11}C_0 + {}^{11}C_1 x + {}^{11}C_2 x^2 + \ldots + {}^{11}C_{11} x^{11}$


$$
\int_0^1 (1 + x)^{11} dx = \left[{}^{11}C_0 x + \frac{{}^{11}C_1 x^2}{2} + \frac{{}^{11}C_2 x^3}{3} + \ldots + \frac{{}^{11}C_9 x^{10}}{10} + \frac{{}^{11}C_{10} x^{11}}{11} + \frac{{}^{11}C_{11} x^{12}}{12}\right]_0^1
$$



$$
\therefore \frac{{}^{11}C_1}{2} + \frac{{}^{11}C_2}{3} + \ldots + \frac{{}^{11}C_9}{10} = \frac{2^{12} - 1}{12} - 1 - 1 - \frac{1}{12} = \frac{2035}{6} = \frac{n}{m}
$$


$n + m = 2041$


---

## Q82 · Complex Numbers and Quadratic Equations · OK · PDF page 29

Let $\alpha, \beta$ be the roots of the equation $x^2 - x + 2 = 0$ with $\text{Im}(\alpha) \gt \text{Im}(\beta)$. Then $\alpha^6 + \alpha^4 + \beta^4 - 5\alpha^2$ is equal to \_\_\_\_\_\_\_.


**Answer:** 13 (± 0)

**Solution:**

$x^2 + 2 = x$

$\Rightarrow x^4 + 4 + 4x^2 = x^2$

So, $x^4 = -4 - 3x^2$

$\Rightarrow x^6 = -4x^2 - 3x^4$

$\Rightarrow x^6 = 12 + 5x^2$

Now, $\alpha^6 - 5\alpha^2 = 12$

So $\alpha^4 + \beta^4 + 12 = 4 - 3(\alpha^2 + \beta^2) = 4 - 3[1 - 4] = 13$


---

## Q83 · Three Dimensional Geometry · OK · PDF page 30

A line with direction ratios 2, 1, 2 meets the lines $x = y + 2 = z$ and $x + 2 = 2y = 2z$ respectively at the points P and Q. If the length of the perpendicular from the point $(1, 2, 12)$ to the line PQ is $l$, then $l^2$ is \_\_\_\_\_\_\_.


**Answer:** 65 (± 0)

**Solution:**

<img src="images/jeemain-2024-01-29-s1-mat-q83/1.png" alt="Line PQ meeting the two given lines at P(lambda, lambda - 2, lambda) and Q(mu - 2, mu/2, mu/2)">

$x = y + 2 = z = \lambda$

$x + 2 = 2y = 2z = \mu$

Now PQ is proportional to $\langle 2, 1, 2 \rangle$


$$
\therefore \frac{\lambda - \mu + 2}{2} = \frac{\lambda - 2 - \frac{\mu}{2}}{1} = \frac{\lambda - \frac{\mu}{2}}{2}
$$


$\therefore \mu = 4, \lambda = 6$

$\therefore P(6, 4, 6)$ and $Q(2, 2, 2)$

$L_{PQ} = \frac{x - 2}{2} = \frac{y - 2}{1} = \frac{z - 2}{2} = K$

Point of PQ : $(2K + 2, K + 2, 2K + 2)$

$\langle 2K + 1, K, 2K - 10 \rangle$

$2(2K + 1) + K + 2(2K - 10) = 0$

$9K - 18 = 0 \Rightarrow K = 2$

$\therefore$ Point on PQ $\equiv (6, 4, 6)$

$l^2 = (6 - 1)^2 + (4 - 2)^2 + (12 - 6)^2 = 25 + 4 + 36 = 65$


---

## Q84 · Permutations and Combinations · OK · PDF page 30

All the letters of the word “GTWENTY” are written in all possible ways with or without meaning and these words are written as in a dictionary. The serial number of word “GTWENTY” is \_\_\_\_\_\_.


**Answer:** 553 (± 0)

**Solution:**

GTWENTY

(1) E : $\frac{6!}{2!} = 360$

(2) $\overline{GE}$ : $\frac{5!}{2!}$, $\overline{GN}$ : $\frac{5!}{2!}$

(3) GTE : 4!, GTN : 4!, GTT : 4!

(4) GTWENTY = 1

$\Rightarrow 360 + 60 + 60 + 24 + 24 + 24 + 1 = 553$


---

## Q85 · Application of Integrals · OK · PDF page 31

The area (in sq. units) of the part of the circle $x^2 + y^2 = 169$ which is below the line $5x - y = 13$ is $\frac{\pi\alpha}{2\beta} - \frac{65}{2} + \frac{\alpha}{\beta}\sin^{-1}\left(\frac{12}{13}\right)$, where $\alpha, \beta$ are coprime numbers. Then $\alpha + \beta$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 171 (± 0)

**Solution:**

<img src="images/jeemain-2024-01-29-s1-mat-q85/1.png" alt="Circle x^2 + y^2 = 169 cut by the line 5x - y = 13 through (5, 12) and (0, -13), with the segment below the line shaded">


$$
\text{Area} = \frac{\pi(13)^2}{2} - \left[\frac{1}{2} \times 25 \times 5 + \int_{12}^{13} \sqrt{169 - y^2}\, dy\right]
$$



$$
= \frac{169\pi}{4} - \frac{65}{2} + \frac{169}{2}\sin^{-1}\frac{12}{13}
$$


$\Rightarrow \alpha = 169$, $\beta = 2$

$\therefore \alpha + \beta = 171$


---

## Q86 · Statistics · OK · PDF page 31

If the mean and variance of the data 65, 68, 58, 44, 48, 45, 60, $\alpha$, $\beta$, 60 where $\alpha \gt \beta$ are 56 and 66.2 respectively, then $\alpha^2 + \beta^2$ is equal to \_\_\_\_\_.


**Answer:** 6344 (± 0)

**Solution:**


$$
56 = \frac{65 + 68 + 58 + 44 + 48 + 45 + 60 + 60 + \alpha + \beta}{10}
$$


$\Rightarrow \alpha + \beta = 112$

$66.2 \times 10 = (65 - 56)^2 + (68 - 56)^2 + (58 - 56)^2 + (44 - 56)^2 + (48 - 56)^2 + (45 - 56)^2 + (60 - 56)^2 + (60 - 56)^2 + (\alpha - 56)^2 + (\beta - 56)^2$

$662 = 81 + 144 + 4 + 144 + 64 + 121 + 16 + 16 + 2 \times (56)^2 + \alpha^2 + \beta^2 - 112(\alpha + \beta)$

$\Rightarrow \alpha^2 + \beta^2 = 6344$


---

## Q87 · Differential Equations · OK · PDF page 31

If the solution curve $y = y(x)$ of the differential equation $(1 + y^2)(1 + \log_e x)\, dx + x\, dy = 0$, $x \gt 0$ passes through the point $(1, 1)$ and $y(e) = \dfrac{\alpha - \tan\left(\frac{3}{2}\right)}{\beta + \tan\left(\frac{3}{2}\right)}$ then $\alpha + 2\beta$ is


**Answer:** 3 (± 0)

**Solution:**

$(1 + y^2)(1 + \ln x)\, dx + x\, dy = 0$


$$
\int \left(\frac{1 + \ln x}{x}\right) dx + \int \frac{dy}{1 + y^2} = 0
$$


Put $1 + \ln x = t \Rightarrow \frac{1}{x}dx = dt$

$\int t\, dt + \tan^{-1}y + C = 0$

$\frac{(1 + \ln x)^2}{2} + \tan^{-1}y + C = 0$

$\Rightarrow \frac{(1 + \ln x)^2}{2} = -\tan^{-1}y + C$ passes through $(1, 1)$

$\Rightarrow C = \frac{1}{2} + \frac{\pi}{4}$

$\Rightarrow (1 + \ln x)^2 = -2\tan^{-1}y + 1 + \frac{\pi}{2}$

Put $x = e$

$\Rightarrow 4 = -2\tan^{-1}(y(e)) + 1 + \frac{\pi}{2}$

$\tan^{-1}(y(e)) = \frac{\pi}{4} - \frac{3}{2}$


$$
y(e) = \frac{1 - \tan\left(\frac{3}{2}\right)}{1 + \tan\left(\frac{3}{2}\right)}
$$


$\Rightarrow \alpha + 2\beta = 3$


---

## Q88 · Conic Sections · OK · PDF page 32

Equations of two diameters of a circle are $2x - 3y = 5$ and $3x - 4y = 7$. The line joining the points $\left(-\frac{22}{7}, -4\right)$ and $\left(-\frac{1}{7}, 3\right)$ intersects the circle at only one point $P(\alpha, \beta)$. Then $17\beta - \alpha$ is equal to \_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

Intersection point of diameters $2x - 3y = 5$ and $3x - 4y = 7$ is centre of circle $C(1, -1)$

Equation of line joining $A\left(-\frac{22}{7}, -4\right)$ and $B\left(-\frac{1}{7}, 3\right)$ is

$y = \frac{7}{3}x + \frac{10}{3} \Rightarrow 7x - 3y + 10 = 0$ ....(i)

<img src="images/jeemain-2024-01-29-s1-mat-q88/1.png" alt="Circle with centre C(1, -1) touching the line AB at P(alpha, beta), with A(-22/7, -4) and B(-1/7, 3)">

Equation of CP is $3x + 7y + 4 = 0$ ...(ii)

Solving (i) and (ii)

$\alpha = -\frac{41}{29}, \beta = \frac{1}{29}$

$17\beta - \alpha = \frac{17}{29} + \frac{41}{29} = 2$


---

## Q89 · Conic Sections · OK · PDF page 32

If the points of intersection of two distinct conics $x^2 + y^2 = 4b$ and $\frac{x^2}{16} + \frac{y^2}{b^2} = 1$ lie on the curve $y^2 = 3x^2$ then $3\sqrt{3}$ times the area of the rectangle formed by the intersection points is \_\_\_\_\_\_\_\_.


**Answer:** 432 (± 0)

**Solution:**

$x^2 + y^2 = 4b$ ...(i)

$\frac{x^2}{16} + \frac{y^2}{b^2} = 1$ ...(ii)

$y^2 = 3x^2$ ...(iii)

From (i) and (iii): $x^2 = b, y^2 = 3b$

From (ii): $\frac{b}{16} + \frac{3b}{b^2} = 1 \Rightarrow \frac{b}{16} + \frac{3}{b} = 1$

$b^2 - 16b + 48 = 0$

$b = 12, b = 4$

(i) & (ii) are distinct $\Rightarrow b \ne 4, b = 12$

$\Rightarrow x = \pm 2\sqrt{3}, y = \pm 6 \Rightarrow 3\sqrt{3}A = 3\sqrt{3} \times 4\sqrt{3} \times 12 = 432$


---

## Q90 · Application of Derivatives · OK · PDF page 33

Let $f(x) = 2^x - x^2$, $x \in \mathbb{R}$. If m and n are respectively the number of points at which the curves $y = f(x)$ and $y = f'(x)$ intersect the x-axis then the value of $m + n$ is \_\_\_\_\_


**Answer:** 5 (± 0)

**Solution:**

$f(x) = 2^x - x^2$

$f'(x) = 2^x \ln 2 - 2x$

When $f(x) = 0$: $2^x = x^2$

<img src="images/jeemain-2024-01-29-s1-mat-q90/1.png" alt="Graphs of y = x^2 and y = 2^x meeting at (2, 4), (4, 16) and one point with negative x">

$\Rightarrow m = 3$

When $f'(x) = 0$: $2^x \ln 2 - 2x = 0 \Rightarrow 2^x = \frac{2}{\ln 2}x$

<img src="images/jeemain-2024-01-29-s1-mat-q90/2.png" alt="Graphs of y = 2^x and the line y = (2/ln 2)x meeting at two points">

$n = 2$

$\Rightarrow m + n = 5$
