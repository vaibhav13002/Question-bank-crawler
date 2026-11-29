# 8 Apr 2024 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-04-08-s2/careerpoint_que_1733315993.pdf`


---

## Q61 · Straight Lines · OK · PDF page 21

If the image of the point $(-4, 5)$ in the line $x + 2y = 2$ lies on the circle $(x + 4)^2 + (y - 3)^2 = r^2$, then r is equal to:

- **(A)** 1
- **(B)** 2 ✅
- **(C)** 75
- **(D)** 3

**Answer:** B

**Solution:**

Image of point $(-4, 5)$

$\dfrac{x - x_1}{a} = \dfrac{y - y_1}{b} = -2\left(\dfrac{ax_1 + by_1 + c}{a^2 + b^2}\right)$

Line : $x + 2y - 2 = 0$

$\dfrac{x + 4}{1} = \dfrac{y - 5}{2} = -2\left(\dfrac{-4 + 10 - 2}{1^2 + 2^2}\right) = \dfrac{-8}{5}$

$x = -4 - \dfrac{8}{5} = -\dfrac{28}{5}$

$y = -\dfrac{16}{5} + 5 = \dfrac{9}{5}$

Point lies on circle $(x + 4)^2 + (y - 3)^2 = r^2$

$\dfrac{64}{25} + \left(\dfrac{9}{5} - 3\right)^2 = r^2$

$\dfrac{100}{25} = r^2,\ r = 2$


---

## Q62 · Vector Algebra · OK · PDF page 22

Let $\vec{a} = \hat{i} + 2\hat{j} + 3\hat{k}$, $\vec{b} = 2\hat{i} + 3\hat{j} - 5\hat{k}$ and $\vec{c} = 3\hat{i} - \hat{j} + \lambda\hat{k}$ be three vectors. Let $\vec{r}$ be a unit vector along $\vec{b} + \vec{c}$. If $\vec{r} \cdot \vec{a} = 3$, then $3\lambda$ is equal to :

- **(A)** 27
- **(B)** 25 ✅
- **(C)** 28
- **(D)** 21

**Answer:** B

**Solution:**

$\vec{r} = k(\vec{b} + \vec{c})$

$\vec{r} \cdot \vec{a} = 3$

$\vec{r} \cdot \vec{a} = k(\vec{b} \cdot \vec{a} + \vec{c} \cdot \vec{a})$

$3 = k(2 + 6 - 15 + 3 - 2 + 3\lambda)$

$3 = k(-6 + 3\lambda)$ $\quad \ldots(1)$

$\vec{r} = k(5\hat{i} + 2\hat{j} - (5 - \lambda)\hat{k})$

$|\vec{r}| = k\sqrt{25 + 4 + 25 + \lambda^2 - 10\lambda} = 1$ $\quad \ldots(2)$

$k = \dfrac{3}{-6 + 3\lambda} = \dfrac{1}{-2 + \lambda}$ put in (2)

$4 + \lambda^2 - 4\lambda = 54 + \lambda^2 - 10\lambda$

$6\lambda = 50$

$3\lambda = 25$


---

## Q63 · Determinants · OK · PDF page 22

If $\alpha \ne a,\ \beta \ne b,\ \gamma \ne c$ and $\begin{vmatrix} \alpha & b & c \\ a & \beta & c \\ a & b & \gamma \end{vmatrix} = 0$, then $\dfrac{a}{\alpha - a} + \dfrac{b}{\beta - b} + \dfrac{\gamma}{\gamma - c}$ is equal to :

- **(A)** 2
- **(B)** 3
- **(C)** 0 ✅
- **(D)** 1

**Answer:** C

**Solution:**

$R_1 \to R_1 - R_2,\ R_2 \to R_2 - R_3$

$\begin{vmatrix} \alpha - a & b - \beta & 0 \\ 0 & \beta - b & c - \gamma \\ a & b & \gamma \end{vmatrix} = 0$

$(\alpha - a)(\gamma(\beta - b) - b(c - \gamma)) - (b - \beta)(-a(c - \gamma)) = 0$

$\gamma(\alpha - a)(\beta - b) - b(\alpha - a)(c - \gamma) + a(b - \beta)(c - \gamma)$

$\dfrac{\gamma}{\gamma - c} + \dfrac{b}{\beta - b} + \dfrac{a}{\alpha - a} = 0$


---

## Q64 · Sequences and Series · OK · PDF page 22

In an increasing geometric progression of positive terms, the sum of the second and sixth terms is $\dfrac{70}{3}$ and the product of the third and fifth terms is 49. Then the sum of the $4^{\text{th}}$, $6^{\text{th}}$ and $8^{\text{th}}$ terms is :

- **(A)** 96
- **(B)** 78
- **(C)** 91 ✅
- **(D)** 84

**Answer:** C

**Solution:**

$T_2 + T_6 = \dfrac{70}{3}$

$ar + ar^5 = \dfrac{70}{3}$

$T_3 \cdot T_5 = 49$

$ar^2 \cdot ar^4 = 49$

$a^2r^6 = 49$

$ar^3 = +7,\ a = \dfrac{7}{r^3}$

$ar(1 + r^4) = \dfrac{70}{3}$

$\dfrac{7}{r^2}(1 + r^4) = \dfrac{70}{3},\ r^2 = t$

$\dfrac{1}{t}(1 + t^2) = \dfrac{10}{3}$

$3t^2 - 10t + 3 = 0$

$t = 3,\ \dfrac{1}{3}$

Increasing G.P. $r^2 = 3,\ r = \sqrt{3}$

$T_4 + T_6 + T_8$

$= ar^3 + ar^5 + ar^7$

$= ar^3(1 + r^2 + r^4)$

$= 7(1 + 3 + 9) = 91$


---

## Q65 · Permutations and Combinations · OK · PDF page 23

The number of ways five alphabets can be chosen from the alphabets of the word MATHEMATICS, where the chosen alphabets are not necessarily distinct, is equal to :

- **(A)** 175
- **(B)** 181
- **(C)** 177
- **(D)** 179 ✅

**Answer:** D

**Solution:**

AA, MM, TT, H, I, C, S, E

(1) All distinct

${}^8C_5 \to 56$

(2) 2 same, 3 different

${}^3C_1 \times {}^7C_3 \to 105$

(3) 2 same $1^{\text{st}}$ kind, 2 same $2^{\text{nd}}$ kind, 1 different

${}^3C_2 \times {}^6C_1 \to 18$

Total $\to 179$


---

## Q66 · Complex Numbers and Quadratic Equations · OK · PDF page 23

The sum of all possible values of $\theta \in [-\pi, 2\pi]$, for which $\dfrac{1 + i\cos\theta}{1 - 2i\cos\theta}$ is purely imaginary, is equal to :

- **(A)** $2\pi$
- **(B)** $3\pi$ ✅
- **(C)** $5\pi$
- **(D)** $4\pi$

**Answer:** B

**Solution:**

$Z = \dfrac{1 + i\cos\theta}{1 - 2i\cos\theta}$

$Z = -\bar{Z} \Rightarrow \dfrac{1 + i\cos\theta}{1 - 2i\cos\theta} = -\left(\overline{\dfrac{1 + i\cos\theta}{1 - 2i\cos\theta}}\right)$

$(1 + i\cos\theta)\,\overline{(1 - 2i\cos\theta)} = -(1 - 2i\cos\theta)\,\overline{(1 + i\cos\theta)}$

$(1 + i\cos\theta)(1 + 2i\cos\theta) = -(1 - 2i\cos\theta)(1 - i\cos\theta)$

$1 + 3i\cos\theta - 2\cos^2\theta = -(1 - 3i\cos\theta - 2\cos^2\theta)$

$2 - 4\cos^2\theta = 0$

$\Rightarrow \cos^2\theta = \dfrac{1}{2} \Rightarrow \theta = -\dfrac{\pi}{4}, -\dfrac{3\pi}{4}, \dfrac{\pi}{4}, \dfrac{3\pi}{4}, \dfrac{5\pi}{4}, \dfrac{7\pi}{4}$

sum $= 3\pi$


---

## Q67 · Determinants · OK · PDF page 24

If the system of equations $x + 4y - z = \lambda$, $7x + 9y + \mu z = -3$, $5x + y + 2z = -1$ has infinitely many solutions, then $(2\mu + 3\lambda)$ is equal to :

- **(A)** 2
- **(B)** $-3$ ✅
- **(C)** 3
- **(D)** $-2$

**Answer:** B

**Solution:**

$\Delta = \begin{vmatrix} 1 & 4 & -1 \\ 7 & 9 & \mu \\ 5 & 1 & 2 \end{vmatrix} = 0$

$\Rightarrow (18 - \mu) - 4(14 - 5\mu) - (7 - 45) = 0 \Rightarrow \mu = 0$

$\Delta = \Delta_x = \Delta_y = \Delta_z = 0$ (For infinite solution)

$\Delta_x = \begin{vmatrix} \lambda & 4 & -1 \\ -3 & 9 & \mu \\ -1 & 1 & 2 \end{vmatrix} = 0$

$\lambda(18 - \mu) - 4(-6 + \mu) - 1(-3 + 9) = 0$

$18\lambda + 24 - 6 = 0 \Rightarrow \lambda = -1$


---

## Q68 · Three Dimensional Geometry · OK · PDF page 24

If the shortest distance between the lines $\dfrac{x - \lambda}{2} = \dfrac{y - 4}{3} = \dfrac{z - 3}{4}$ and $\dfrac{x - 2}{4} = \dfrac{y - 4}{6} = \dfrac{z - 7}{8}$ is $\dfrac{13}{\sqrt{29}}$, then a value of $\lambda$ is :

- **(A)** $-\dfrac{13}{25}$
- **(B)** $\dfrac{13}{25}$
- **(C)** 1 ✅
- **(D)** $-1$

**Answer:** C

**Solution:**

$\vec{r}_1 = (\lambda\hat{i} + 4\hat{j} + 3\hat{k}) + \alpha(2\hat{i} + 3\hat{j} + 4\hat{k})$

$\vec{r}_2 = (2\hat{i} + 4\hat{j} + 7\hat{k}) + \beta(2\hat{i} + 3\hat{j} + 4\hat{k})$

$\vec{b} = 2\hat{i} + 3\hat{j} + 4\hat{k},\ \vec{a}_1 = \lambda\hat{i} + 4\hat{j} + 3\hat{k},\ \vec{a}_2 = 2\hat{i} + 4\hat{j} + 7\hat{k}$

Shortest dist. $= \dfrac{|\vec{b} \times (\vec{a}_2 - \vec{a}_1)|}{|\vec{b}|} = \dfrac{13}{\sqrt{29}}$

$\dfrac{|(2\hat{i} + 3\hat{j} + 4\hat{k}) \times ((2 - \lambda)\hat{i} + 4\hat{k})|}{\sqrt{29}} = \dfrac{13}{\sqrt{29}}$

$|-8\hat{j} - 3(2 - \lambda)\hat{k} + 12\hat{i} + 4(2 - \lambda)\hat{j}| = 13$

$|12\hat{i} - 4\lambda\hat{j} + (3\lambda - 6)\hat{k}| = 13$

$144 + 16\lambda^2 + (3\lambda - 6)^2 = 169$

$16\lambda^2 + (3\lambda - 6)^2 = 25 \Rightarrow \lambda = 1$


---

## Q69 · Trigonometric Functions · OK · PDF page 24

If the value of $\dfrac{3\cos 36^\circ + 5\sin 18^\circ}{5\cos 36^\circ - 3\sin 18^\circ}$ is $\dfrac{a\sqrt{5} - b}{c}$, where a, b, c are natural numbers and gcd(a, c) = 1, then a + b + c is equal to :

- **(A)** 50
- **(B)** 40
- **(C)** 52 ✅
- **(D)** 54

**Answer:** C

> ⚠️ The solution prints b = 27, but its own working gives (17√5 − 24)/11, so b = 24 and a + b + c = 17 + 24 + 11 = 52. The answer (option 3) is unaffected.

**Solution:**

$\dfrac{\dfrac{3(\sqrt{5} + 1)}{4} + 5\left(\dfrac{\sqrt{5} - 1}{4}\right)}{5\left(\dfrac{\sqrt{5} + 1}{4}\right) - 3\left(\dfrac{\sqrt{5} - 1}{4}\right)} = \dfrac{8\sqrt{5} - 2}{2\sqrt{5} + 8} = \dfrac{4\sqrt{5} - 1}{\sqrt{5} + 4} \times \dfrac{\sqrt{5} - 4}{\sqrt{5} - 4} = \dfrac{20 - 16\sqrt{5} - \sqrt{5} + 4}{-11} = \dfrac{17\sqrt{5} - 24}{11}$

$\Rightarrow a = 17,\ b = 27,\ c = 11$

$a + b + c = 52$


---

## Q70 · Differential Equations · OK · PDF page 25

Let $y = y(x)$ be the solution curve of the differential equation $\sec y\,\dfrac{dy}{dx} + 2x\sin y = x^3\cos y$, $y(1) = 0$. Then $y(\sqrt{3})$ is equal to :

- **(A)** $\dfrac{\pi}{3}$
- **(B)** $\dfrac{\pi}{6}$
- **(C)** $\dfrac{\pi}{4}$ ✅
- **(D)** $\dfrac{\pi}{12}$

**Answer:** C

**Solution:**

$\sec^2 y\,\dfrac{dy}{dx} + 2x\sin y\sec y = x^3\cos y\sec y$

$\sec^2 y\,\dfrac{dy}{dx} + 2x\tan y = x^3$

$\tan y = t \Rightarrow \sec^2 y\,\dfrac{dy}{dx} = \dfrac{dt}{dx}$

$\dfrac{dt}{dx} + 2xt = x^3,\ \text{I.F.} = e^{\int 2x\,dx} = e^{x^2}$

$te^{x^2} = \int x^3 \cdot e^{x^2}\,dx + c$

$x^2 = Z \Rightarrow t \cdot e^Z = \dfrac{1}{2}\int e^Z \cdot Z\,dZ = \dfrac{1}{2}\left[e^Z \cdot Z - e^Z\right] + c$

$2\tan y = (x^2 - 1) + 2ce^{-x^2}$

$y(1) = 0 \Rightarrow c = 0 \Rightarrow y(\sqrt{3}) = \dfrac{\pi}{4}$


---

## Q71 · Application of Integrals · OK · PDF page 25

The area of the region in the first quadrant inside the circle $x^2 + y^2 = 8$ and outside the parabola $y^2 = 2x$ is equal to :

- **(A)** $\dfrac{\pi}{2} - \dfrac{1}{3}$
- **(B)** $\pi - \dfrac{2}{3}$ ✅
- **(C)** $\dfrac{\pi}{2} - \dfrac{2}{3}$
- **(D)** $\pi - \dfrac{1}{3}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2024-04-08-s2-mat-q71/1.png" alt="Circle x squared plus y squared equals 8 centred at the origin and the parabola y squared equals 2x opening to the right, meeting the vertical dashed line x = 2 on the circle in the first quadrant; the region inside the circle and above the parabola for x from 0 to 2 is shaded, and the circle meets the x-axis at (2 root 2, 0)">

Required area $=$ Ar(circle from 0 to 2) $-$ ar(para from 0 to 2)

$= \displaystyle\int_0^2 \sqrt{8 - x^2}\,dx - \int_0^2 \sqrt{2x}\,dx$

$= \left[\dfrac{x}{2}\sqrt{8 - x^2} + \dfrac{8}{2}\sin^{-1}\dfrac{x}{2\sqrt{2}}\right]_0^2 - \sqrt{2}\left[\dfrac{x\sqrt{x}}{3/2}\right]_0^2$

$= \dfrac{2}{2}\sqrt{8 - 4} + \dfrac{8}{2}\sin^{-1}\dfrac{2}{2\sqrt{2}} - \dfrac{2\sqrt{2}}{3}(2\sqrt{2} - 0)$

$\Rightarrow 2 + 4 \cdot \dfrac{\pi}{4} - \dfrac{8}{3} = \pi - \dfrac{2}{3}$


---

## Q72 · Straight Lines · OK · PDF page 26

If the line segment joining the points $(5, 2)$ and $(2, a)$ subtends an angle $\dfrac{\pi}{4}$ at the origin, then the absolute value of the product of all possible values of a is :

- **(A)** 6
- **(B)** 8
- **(C)** 2
- **(D)** 4 ✅

**Answer:** D

> ⚠️ The printed solution omits the denominator 1 + m1·m2 in the tan formula (its working jumps to 1 = |(4 − 5a)/(10 + 2a)|); the result is unaffected.

**Solution:**

<img src="images/jeemain-2024-04-08-s2-mat-q72/1.png" alt="Coordinate axes with origin O, point A(5, 2) in the first quadrant and point B(2, a) below the x-axis, joined to O by line segments; the angle between OA and OB is marked pi/4, and A and B are joined by a dashed line">

$m_{OA} = \dfrac{2}{5}$

$m_{OB} = \dfrac{a}{2}$

$\tan\dfrac{\pi}{4} = \left|\dfrac{\frac{2}{5} - \frac{a}{2}}{1 + \frac{2}{5} \cdot \frac{a}{2}}\right|$

$1 = \left|\dfrac{4 - 5a}{10 + 2a}\right|$

$4 - 5a = \pm(10 + 2a)$

$4 - 5a = 10 + 2a \Rightarrow 7a + 6 = 0 \Rightarrow a = -\dfrac{6}{7}$

$4 - 5a = -10 - 2a \Rightarrow 3a = 14 \Rightarrow a = +\dfrac{14}{3}$

$-\dfrac{6}{7} \times \dfrac{14}{3} = -4$


---

## Q73 · Vector Algebra · OK · PDF page 26

Let $\vec{a} = 4\hat{i} - \hat{j} + \hat{k}$, $\vec{b} = 11\hat{i} - \hat{j} + \hat{k}$ and $\vec{c}$ be a vector such that $(\vec{a} + \vec{b}) \times \vec{c} = \vec{c} \times (-2\vec{a} + 3\vec{b})$. If $(2\vec{a} + 3\vec{b}) \cdot \vec{c} = 1670$, then $|\vec{c}|^2$ is equal to :

- **(A)** 1627
- **(B)** 1618 ✅
- **(C)** 1600
- **(D)** 1609

**Answer:** B

**Solution:**

$(\vec{a} + \vec{b}) \times \vec{c} - \vec{c} \times (-2\vec{a} + 3\vec{b}) = 0$

$(\vec{a} + \vec{b}) \times \vec{c} + (-2\vec{a} + 3\vec{b}) \times \vec{c} = 0$

$\Rightarrow (\vec{a} + \vec{b} - 2\vec{a} + 3\vec{b}) \times \vec{c} = 0$

$\Rightarrow \vec{c} = \lambda(4\vec{b} - \vec{a})$

$\Rightarrow \vec{c} = \lambda(44\hat{i} - 4\hat{j} + 4\hat{k} - 4\hat{i} + \hat{j} - \hat{k})$

$= \lambda(40\hat{i} - 3\hat{j} + 3\hat{k})$

Now

$(8\hat{i} - 2\hat{j} + 2\hat{k} + 33\hat{i} - 3\hat{j} + 3\hat{k}) \cdot \lambda(40\hat{i} - 3\hat{j} + 3\hat{k}) = 1670$

$\Rightarrow (41\hat{i} - 5\hat{j} + 5\hat{k}) \cdot (40\hat{i} - 3\hat{j} + 3\hat{k})\lambda = 1670$

$\Rightarrow (1640 + 15 + 15)\lambda = 1670 \Rightarrow \lambda = 1$

so $\vec{c} = 40\hat{i} - 3\hat{j} + 3\hat{k}$

$\Rightarrow |\vec{c}|^2 = 1600 + 9 + 9 = 1618$


---

## Q74 · Application of Derivatives · OK · PDF page 27

If the function $f(x) = 2x^3 - 9ax^2 + 12a^2x + 1$, $a \gt 0$ has a local maximum at $x = \alpha$ and a local minimum at $x = \alpha^2$, then $\alpha$ and $\alpha^2$ are the roots of the equation :

- **(A)** $x^2 - 6x + 8 = 0$ ✅
- **(B)** $8x^2 + 6x - 8 = 0$
- **(C)** $8x^2 - 6x + 1 = 0$
- **(D)** $x^2 + 6x + 8 = 0$

**Answer:** A

**Solution:**

$f'(x) = 6x^2 - 18ax + 12a^2 = 0$, with roots $\alpha$ and $\alpha^2$

$\alpha + \alpha^2 = 3a\ \&\ \alpha \times \alpha^2 = 2a^2$

$(\alpha + \alpha^2)^3 = 27a^3$

$\Rightarrow 2a^2 + 4a^4 + 3(3a)(2a^2) = 27a^3$

$\Rightarrow 2 + 4a^2 + 18a = 27a$

$\Rightarrow 4a^2 - 9a + 2 = 0$

$\Rightarrow 4a^2 - 8a - a + 2 = 0$

$\Rightarrow (4a - 1)(a - 2) = 0 \Rightarrow a = 2$

so $6x^2 - 36x + 48 = 0$

$\Rightarrow x^2 - 6x + 8 = 0$ $\quad$ (1)

If we take $a = \dfrac{1}{4}$, $\alpha = \dfrac{1}{2}$ which is not possible


---

## Q75 · Probability · OK · PDF page 27

There are three bags X, Y and Z. Bag X contains 5 one-rupee coins and 4 five-rupee coins; Bag Y contains 4 one-rupee coins and 5 five-rupee coins and Bag Z contains 3 one-rupee coins and 6 five-rupee coins. A bag is selected at random and a coin drawn from it at random is found to be a one-rupee coin. Then the probability, that it came from bag Y, is :

- **(A)** $\dfrac{1}{3}$ ✅
- **(B)** $\dfrac{1}{2}$
- **(C)** $\dfrac{1}{4}$
- **(D)** $\dfrac{5}{12}$

**Answer:** A

**Solution:**

X: 5 one &amp; 4 five; Y: 4 one &amp; 5 five; Z: 3 one &amp; 6 five

$P = \dfrac{4/9}{5/9 + 4/9 + 3/9} = \dfrac{4}{12} = \dfrac{1}{3}$


---

## Q76 · Integrals · OK · PDF page 27

Let $\displaystyle\int_\alpha^{\log_e 4} \dfrac{dx}{\sqrt{e^x - 1}} = \dfrac{\pi}{6}$. Then $e^\alpha$ and $e^{-\alpha}$ are the roots of the equation :

- **(A)** $2x^2 - 5x + 2 = 0$ ✅
- **(B)** $x^2 - 2x - 8 = 0$
- **(C)** $2x^2 - 5x - 2 = 0$
- **(D)** $x^2 + 2x - 8 = 0$

**Answer:** A

**Solution:**

$\displaystyle\int_\alpha^{\log_e 4} \dfrac{dx}{\sqrt{e^x - 1}} = \dfrac{\pi}{6}$

Let $e^x - 1 = t^2$

$e^x\,dx = 2t\,dt$

$= \displaystyle\int \dfrac{2\,dt}{t^2 + 1}$

$= 2\tan^{-1}t$

$= 2\tan^{-1}(\sqrt{e^x - 1})\Big|_\alpha^{\log_e 4}$

$= 2\left[\tan^{-1}\sqrt{3} - \tan^{-1}\sqrt{e^\alpha - 1}\right] = \dfrac{\pi}{6}$

$= \dfrac{\pi}{3} - \tan^{-1}\sqrt{e^\alpha - 1} = \dfrac{\pi}{12}$

$\Rightarrow \tan^{-1}\sqrt{e^\alpha - 1} = \dfrac{\pi}{4}$

$e^\alpha = 2 \qquad e^{-\alpha} = \dfrac{1}{2}$

$x^2 - \left(2 + \dfrac{1}{2}\right)x + 1 = 0$

$2x^2 - 5x + 2 = 0$


---

## Q77 · Relations and Functions · OK · PDF page 28

Let $f(x) = \begin{cases} -a & \text{if } -a \le x \le 0 \\ x + a & \text{if } 0 \lt x \le a \end{cases}$

where $a \gt 0$ and $g(x) = (f(|x|) - |f(x)|)/2$. Then the function $g : [-a, a] \to [-a, a]$ is :

- **(A)** neither one-one nor onto. ✅
- **(B)** both one-one and onto.
- **(C)** one-one.
- **(D)** onto

**Answer:** A

**Solution:**

$y = f(x)$

<img src="images/jeemain-2024-04-08-s2-mat-q77/1.png" alt="Graph of y = f(x): a horizontal segment at height -a from x = -a to x = 0, and a rising line segment from an open circle at (0, a) to a filled point at (a, 2a), with a dashed line marking the height 2a">

$y = f|x|$

<img src="images/jeemain-2024-04-08-s2-mat-q77/2.png" alt="Graph of y = f(|x|): a V shape with an open circle at (0, a), a line falling from a filled point at (-a, 2a) and a line rising to a filled point at (a, 2a), with dashed lines marking the height 2a and the points -a and a">

$y = |f(x)|$

<img src="images/jeemain-2024-04-08-s2-mat-q77/3.png" alt="Graph of y = |f(x)|: a horizontal segment at height a from x = -a to x = 0, then a rising line segment from (0, a) to (a, 2a), with dashed lines marking the height 2a and the points -a and a">

$g(x) = \dfrac{f(|x|) - |f(x)|}{2}$

<img src="images/jeemain-2024-04-08-s2-mat-q77/4.png" alt="Graph of g(x): a line falling from a filled point at (-a, a/2) to an open circle at the origin, and a horizontal segment along the x-axis from the origin to a filled point at (a, 0)">


---

## Q78 · Relations and Functions · OK · PDF page 29

Let $A = \{2, 3, 6, 8, 9, 11\}$ and $B = \{1, 4, 5, 10, 15\}$. Let R be a relation on $A \times B$ defined by $(a, b)\,R\,(c, d)$ if and only if $3ad - 7bc$ is an even integer. Then the relation R is :

- **(A)** reflexive but not symmetric.
- **(B)** transitive but not symmetric.
- **(C)** reflexive and symmetric but not transitive. ✅
- **(D)** an equivalence relation.

**Answer:** C

**Solution:**

$A = \{2, 3, 6, 8, 9, 11\}$ $\quad (a, b)\,R\,(c, d)$

$B = \{1, 4, 5, 10, 15\}$ $\quad 3ad - 7bc$

Reflexive : $(a, b)\,R\,(a, b)$

$\Rightarrow 3ab - 7ba = -4ab$ always even so it is reflexive.

Symmetric : If $3ad - 7bc$ = Even

Case-I : odd, odd

Case-II : even, even

$(c, d)\,R\,(a, b) \Rightarrow 3bc - 3ab$

Case-I : odd, odd

Case-II : even, even

so symmetric relation

Transitive :

Set $(3, 4)\,R\,(6, 4)$ Satisfy relation

Set $(6, 4)\,R\,(3, 1)$ Satisfy relation

but $(3, 4)\,R\,(3, 1)$ does not satisfy relation

so not transitive.


---

## Q79 · Continuity and Differentiability · OK · PDF page 29

For $a, b \gt 0$, let

$f(x) = \begin{cases} \dfrac{\tan((a + 1)x) + b\tan x}{x}, & x \lt 0 \\ 3, & x = 0 \\ \dfrac{\sqrt{ax + b^2x^2} - \sqrt{ax}}{b\sqrt{a}\,x\sqrt{x}}, & x \gt 0 \end{cases}$

be a continuous function at $x = 0$. Then $\dfrac{b}{a}$ is equal to :

- **(A)** 5
- **(B)** 4
- **(C)** 8
- **(D)** 6 ✅

**Answer:** D

**Solution:**

$\displaystyle\lim_{x \to 0} f(x) = f(0) = 3$

$\displaystyle\lim_{x \to 0^+} \dfrac{\sqrt{ax + b^2x^2} - \sqrt{ax}}{b\sqrt{a}\,x\sqrt{x}} = 3$

$\displaystyle\lim_{x \to 0^+} \dfrac{ax + b^2x^2 - ax}{b\sqrt{a}\,x^{3/2}\left(\sqrt{ax + b^2x^2} + \sqrt{ax}\right)}$

$\displaystyle\lim_{x \to 0^+} \dfrac{b^2}{b\sqrt{a}\left(\sqrt{a + b^2x} + \sqrt{a}\right)}$

$\dfrac{b}{\sqrt{a} \cdot 2\sqrt{a}} \Rightarrow \dfrac{b}{2a} = 3 \Rightarrow \dfrac{b}{a} = 6$


---

## Q80 · Binomial Theorem · OK · PDF page 30

If the term independent of x in the expansion of $\left(\sqrt{a}\,x^2 + \dfrac{1}{2x^3}\right)^{10}$ is 105, then $a^2$ is equal to :

- **(A)** 4 ✅
- **(B)** 9
- **(C)** 6
- **(D)** 2

**Answer:** A

**Solution:**

$\left(\sqrt{a}\,x^2 + \dfrac{1}{2x^3}\right)^{10}$

General term $= {}^{10}C_r\,(\sqrt{a}\,x^2)^{10 - r}\left(\dfrac{1}{2x^3}\right)^r$

$20 - 2r - 3r = 0$

$r = 4$

${}^{10}C_4\,a^3 \cdot \dfrac{1}{16} = 105$

$a^3 = 8$

$a^2 = 4$


---

## Q81 · Application of Derivatives · OK · PDF page 30

Let A be the region enclosed by the parabola $y^2 = 2x$ and the line $x = 24$. Then the maximum area of the rectangle inscribed in the region A is \_\_\_\_\_\_\_\_ .


**Answer:** 128 (± 0)

**Solution:**

<img src="images/jeemain-2024-04-08-s2-mat-q81/1.png" alt="Parabola y squared equals 2x opening to the right, cut by the vertical line x = 24; a rectangle symmetric about the x-axis is inscribed with its right side on x = 24 and its left corners on the parabola at (b squared over 2, b); the upper right corner is labelled (24, b)">

$A = 2\left(24 - \dfrac{b^2}{2}\right)b$

$\dfrac{dA}{db} = 0 \Rightarrow b = 4$

$A = 2(24 - 8)\,4 = 128$


---

## Q82 · Limits and Derivatives · OK · PDF page 31

If $\alpha = \displaystyle\lim_{x \to 0^+}\left(\dfrac{e^{\sqrt{\tan x}} - e^{\sqrt{x}}}{\sqrt{\tan x} - \sqrt{x}}\right)$ and $\beta = \displaystyle\lim_{x \to 0}(1 + \sin x)^{\frac{1}{2}\cot x}$ are the roots of the quadratic equation $ax^2 + bx - \sqrt{e} = 0$, then $12\log_e(a + b)$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 6 (± 0)

**Solution:**

$\alpha = \displaystyle\lim_{x \to 0^+} e^{\sqrt{x}}\,\dfrac{\left(e^{\sqrt{\tan x} - \sqrt{x}} - 1\right)}{\sqrt{\tan x} - \sqrt{x}} = 1$

$\beta = \displaystyle\lim_{x \to 0}(1 + \sin x)^{\frac{1}{2}\cot x} = e^{1/2}$

$x^2 - (1 + \sqrt{e})x + \sqrt{e} = 0$

$ax^2 + bx - \sqrt{e} = 0$

On comparing

$a = -1,\ b = \sqrt{e} + 1$

$12\ln(a + b) = 12 \times \dfrac{1}{2} = 6$


---

## Q83 · Conic Sections · OK · PDF page 31

Let S be the focus of the hyperbola $\dfrac{x^2}{3} - \dfrac{y^2}{5} = 1$, on the positive x-axis. Let C be the circle with its centre at $A(\sqrt{6}, \sqrt{5})$ and passing through the point S. If O is the origin and SAB is a diameter of C then the square of the area of the triangle OSB is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 40 (± 0)

> ⚠️ The figure labels B as (2√8 − √6, 2√5); from A the midpoint of SB it should be (2√6 − √8, 2√5). Only the label is wrong; the area and the answer 40 are unaffected.

**Solution:**

<img src="images/jeemain-2024-04-08-s2-mat-q83/1.png" alt="Circle with centre A(root 6, root 5) passing through S(root 8, 0) on the x-axis; the diameter from S through A ends at B at the top of the circle, labelled B(2 root 8 minus root 6, 2 root 5) in the source; O is the origin on the left, with segments OS along the x-axis and OB joining O to B, and a vertical dropped from B to the x-axis with a right-angle mark">

Area $= \dfrac{1}{2}(OS)\,h = \dfrac{1}{2}\sqrt{8} \cdot 2\sqrt{5} = \sqrt{40}$


---

## Q84 · Three Dimensional Geometry · OK · PDF page 31

Let $P(\alpha, \beta, \gamma)$ be the image of the point $Q(1, 6, 4)$ in the line $\dfrac{x}{1} = \dfrac{y - 1}{2} = \dfrac{z - 2}{3}$. Then $2\alpha + \beta + \gamma$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 11 (± 0)

**Solution:**

Foot of the perpendicular from $Q(1, 6, 4)$ is $A\left(\dfrac{17}{14}, \dfrac{48}{14}, \dfrac{79}{14}\right)$, the midpoint of QP; the line has direction $\vec{b} = \hat{i} + 2\hat{j} + 3\hat{k}$

$A(t,\ 2t + 1,\ 3t + 2)$

$\overrightarrow{QA} = (t - 1)\hat{i} + (2t - 5)\hat{j} + (3t - 2)\hat{k}$

$\overrightarrow{QA} \cdot \vec{b} = 0$

$(t - 1) + 2(2t - 5) + 3(3t - 2) = 0$

$14t = 17$

$\alpha = \dfrac{20}{14}$ $\quad \beta = \dfrac{12}{14}$ $\quad \gamma = \dfrac{102}{14}$

$2\alpha + \beta + \gamma = \dfrac{154}{14} = 11$


---

## Q85 · Sequences and Series · OK · PDF page 32

An arithmetic progression is written in the following way

<img src="images/jeemain-2024-04-08-s2-mat-q85/1.png" alt="Triangular arrangement of an arithmetic progression, row by row: 2; 5, 8; 11, 14, 17; 20, 23, 26, 29; continuing below">

The sum of all the terms of the 10th row is \_\_\_\_\_\_ .


**Answer:** 1505 (± 0)

**Solution:**

$2, 5, 11, 20, \ldots$

General term $= \dfrac{3n^2 - 3n + 4}{2}$

$T_{10} = \dfrac{3(100) - 3(10) + 4}{2} = 137$

10 terms with c.d. $= 3$

sum $= \dfrac{10}{2}(2(137) + 9(3)) = 1505$


---

## Q86 · Complex Numbers and Quadratic Equations · OK · PDF page 32

The number of distinct real roots of the equation $|x + 1||x + 3| - 4|x + 2| + 5 = 0$, is \_\_\_\_\_\_\_\_ .


**Answer:** 2 (± 0)

**Solution:**

$|x + 1||x + 3| - 4|x + 2| + 5 = 0$

case-1

$x \le -3$

$(x + 1)(x + 3) + 4(x + 2) + 5 = 0$

$x^2 + 4x + 3 + 4x + 8 + 5 = 0$

$x^2 + 8x + 16 = 0$

$(x + 4)^2 = 0$

$x = -4$

case-2

$-3 \le x \le -2$

$-x^2 - 4x - 3 + 4x + 8 + 5 = 0$

$-x^2 + 10 = 0$

$x = \pm\sqrt{10}$

case-3

$-2 \le x \le -1$

$-x^2 - 4x - 3 - 4x - 8 + 5 = 0$

$-x^2 - 8x - 6 = 0$

$x^2 + 8x + 6 = 0$

$x = \dfrac{-8 \pm 2\sqrt{10}}{2} = -4 \pm \sqrt{10}$

case-4

$x \ge -1$

$x^2 + 4x + 3 - 4x - 8 + 5 = 0$

$x^2 = 0$

$x = 0$

No. of solution $= 2$


---

## Q87 · Straight Lines · OK · PDF page 33

Let a ray of light passing through the point $(3, 10)$ reflects on the line $2x + y = 6$ and the reflected ray passes through the point $(7, 2)$. If the equation of the incident ray is $ax + by + 1 = 0$, then $a^2 + b^2 + 3ab$ is equal to.


**Answer:** 1 (± 0)

**Solution:**

<img src="images/jeemain-2024-04-08-s2-mat-q87/1.png" alt="A ray from A(3, 10) strikes the line 2x + y - 6 = 0 and reflects to B(7, 2); the incident ray is labelled ax + by + 1 = 0, and its extension beyond the line (dashed) reaches B', the image of B, directly below B">

For B' $\quad \dfrac{x - 7}{2} = \dfrac{y - 2}{1} = -2\left(\dfrac{14 + 2 - 6}{5}\right)$

$\dfrac{x - 7}{2} = \dfrac{y - 2}{1} = -4$

$x = -1 \quad y = -2 \quad B'(-1, -2)$

incident ray AB'

$M_{AB'} = 3$

$y + 2 = 3(x + 1)$

$3x - y + 1 = 0$

$a = 3,\ b = -1$

$a^2 + b^2 + 3ab = 9 + 1 - 9 = 1$


---

## Q88 · Statistics · OK · PDF page 33

Let $a, b, c \in N$ and $a \lt b \lt c$. Let the mean, the mean deviation about the mean and the variance of the 5 observations 9, 25, a, b, c be 18, 4 and $\dfrac{136}{5}$, respectively. Then $2a + b - c$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 33 (± 0)

**Solution:**

$a, b, c \in N \qquad a \lt b \lt c$

$\bar{x} =$ mean $= \dfrac{9 + 25 + a + b + c}{5} = 18$

$a + b + c = 56$

Mean deviation $= \dfrac{\Sigma|x_i - \bar{x}|}{n} = 4$

$= 9 + 7 + |18 - a| + |18 - b| + |18 - c| = 20$

$= |18 - a| + |18 - b| + |18 - c| = 4$

Variance $= \dfrac{\Sigma|x_i - \bar{x}|^2}{n} = \dfrac{136}{5}$

$= 81 + 49 + |18 - a|^2 + |18 - b|^2 + |18 - c|^2 = 136$

$= (18 - a)^2 + (18 - b)^2 + (18 - c)^2 = 6$

Possible values $(18 - a)^2 = 1,\ (18 - b)^2 = 1,\ (18 - c)^2 = 4$

$a \lt b \lt c$

so $18 - a = 1 \quad 18 - b = -1 \quad 18 - c = -2$

$a = 17 \quad b = 19 \quad c = 20$

$a + b + c = 56$

$2a + b - c = 34 + 19 - 20 = 33$


---

## Q89 · Differential Equations · OK · PDF page 34

Let $\alpha|x| = |y|e^{xy - \beta}$, $\alpha, \beta \in N$ be the solution of the differential equation $x\,dy - y\,dx + xy(x\,dy + y\,dx) = 0$, $y(1) = 2$. Then $\alpha + \beta$ is equal to \_\_\_\_\_\_


**Answer:** 4 (± 0)

**Solution:**

$a|x| = |y|e^{yx - \beta},\ a, b \in N$

$x\,dy - y\,dx + xy(x\,dy + y\,dx) = 0$

$\dfrac{dy}{y} - \dfrac{dx}{x} + (x\,dy + y\,dx) = 0$

$\ln|y| - \ln|x| + xy = c$

$y(1) = 2$

$\ln|2| - 0 + 2 = c$

$c = 2 + \ln 2$

$\ln|y| - \ln|x| + xy = 2 + \ln 2$

$\ln|x| = \ln\left|\dfrac{y}{2}\right| - 2 + xy$

$|x| = \left|\dfrac{y}{2}\right|e^{xy - 2}$

$2|x| = |y|e^{xy - 2}$

$\alpha = 2 \qquad \beta = 2 \qquad \alpha + \beta = 4$


---

## Q90 · Integrals · OK · PDF page 34

If $\displaystyle\int \dfrac{1}{\sqrt[5]{(x - 1)^4(x + 3)^6}}\,dx = A\left(\dfrac{\alpha x - 1}{\beta x + 3}\right)^B + C$, where C is the constant of integration, then the value of $\alpha + \beta + 20AB$ is \_\_\_\_\_\_\_\_ .


**Answer:** 7 (± 0)

**Solution:**

$\displaystyle\int \dfrac{1}{\sqrt[5]{(x - 1)^4(x + 3)^6}}\,dx = A\left(\dfrac{\alpha x - 1}{\beta x + 3}\right)^B + C$

$I = \displaystyle\int \dfrac{1}{(x - 1)^{4/5}(x + 3)^{6/5}}\,dx$

$I = \displaystyle\int \dfrac{1}{\left(\dfrac{x - 1}{x + 3}\right)^{4/5}(x + 3)^2}\,dx$

$\left(\dfrac{x - 1}{x + 3}\right) = t \quad \Rightarrow \quad \dfrac{4}{(x + 3)^2}\,dx = dt$

$I = \dfrac{1}{4}\displaystyle\int \dfrac{1}{t^{4/5}}\,dt = \dfrac{1}{4}\,\dfrac{t^{1/5}}{1/5} + c$

$I = \dfrac{5}{4}\left(\dfrac{x - 1}{x + 3}\right)^{1/5} + C$

$A = \dfrac{5}{4} \qquad \alpha = \beta = 1 \qquad B = \dfrac{1}{5}$

$\alpha + \beta + 20AB = 2 + 20 \times \dfrac{5}{4} \times \dfrac{1}{5} = 7$
