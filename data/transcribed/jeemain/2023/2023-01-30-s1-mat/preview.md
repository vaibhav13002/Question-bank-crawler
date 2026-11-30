# 30 Jan 2023 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-01-30-s1/resonance_Mathematics_v1.pdf`


---

## Q61 · Binomial Theorem · OK · PDF page 2

If the coefficient of $x^{15}$ in expansion of $\left(ax^3 + \frac{1}{bx^{\frac{1}{3}}}\right)^{15}$ is equal to the coefficient of $x^{-15}$ in the expansion of $\left(ax^{\frac{1}{3}} - \frac{1}{bx^3}\right)^{15}$, where a and b are positive real number, then for each such ordered pair (a, b) :

- **(A)** $a = 3b$
- **(B)** $a = b$
- **(C)** $ab = 1$ ✅
- **(D)** $ab = 3$

**Answer:** C

**Solution:**

$(r + 1)^{th}$ term in the expansion of $\left(ax^3 + \frac{1}{bx^{\frac{1}{3}}}\right)^{15}$

$T_{r+1} = {}^{15}C_r (ax^3)^{15-r}\left(\frac{1}{bx^{\frac{1}{3}}}\right)^r$

$= {}^{15}C_r\, a^{15-r}\, x^{45 - 3r - \frac{r}{3}}\, b^{-r}$

for coefficient of $x^{15}$

$45 - 3r - \frac{r}{3} = 15$

$30 = \frac{10r}{3}$

$r = 9$

and $(r+1)^{th}$ term in $\left(ax^{\frac{1}{3}} - \frac{1}{bx^3}\right)^{15}$

$T_{r+1} = {}^{15}C_r \left(ax^{\frac{1}{3}}\right)^{15-r}\left(\frac{1}{bx^3}\right)^r$

${}^{15}C_r\, a^{15-r}\, b^{-r}\, x^{\frac{15-r}{3} - 3r}$

for coefficient of $x^{-15}$

$\frac{15 - r}{3} - 3r = -15$

$15 - r - 9r = -45$

$60 = 10r \Rightarrow r = 6$

Now ${}^{15}C_9\, a^6\, b^{-9} = {}^{15}C_6\, a^9\, (-b)^{-6}$

$1 = a^3 b^3$

$ab = 1$


---

## Q62 · Differential Equations · OK · PDF page 3

Let the solution curve $y = y(x)$ of the differential equation $\frac{dy}{dx} - \frac{3x^5 \tan^{-1}(x^3)}{(1 + x^6)^{\frac{3}{2}}}\, y = 2x \exp\left\lbrace\frac{x^3 - \tan^{-1} x^3}{\sqrt{(1 + x^6)}}\right\rbrace$ pass through the origin. Then $y(1)$ is equal to :

- **(A)** $\exp\left(\frac{4 + \pi}{4\sqrt{2}}\right)$
- **(B)** $\exp\left(\frac{4 - \pi}{4\sqrt{2}}\right)$ ✅
- **(C)** $\exp\left(\frac{1 - \pi}{4\sqrt{2}}\right)$
- **(D)** $\exp\left(\frac{\pi - 4}{4\sqrt{2}}\right)$

**Answer:** B

**Solution:**

$\frac{dy}{dx} - \frac{3x^5 \tan^{-1} x^3}{(1 + x^6)^{3/2}}\, y = 2x \exp\left\lbrace\frac{x^3 - \tan^{-1} x^3}{\sqrt{1 + x^6}}\right\rbrace$

I.F. $= e^{-\int \frac{3x^5 \tan^{-1} x^3}{(1 + x^6)^{3/2}} dx}$

$= e^{-\int \frac{3x^2 \cdot x^3 \tan^{-1} x^3}{(1 + x^6)^{3/2}} dx}$

Let $\tan^{-1} x^3 = t \Rightarrow \frac{3x^2}{1 + x^6}\, dx = dt$

$= e^{-\int \frac{x^3}{\sqrt{1 + x^6}} \cdot \frac{3x^2 \tan^{-1} x^3}{(1 + x^6)}\, dx}$

$= e^{-\int \frac{\tan t}{\sec t} \cdot t\, dt}$

$= e^{-\int t \sin t\, dt} = e^{(t \cos t - \sin t)}$

$= e^{\left(\frac{\tan^{-1} x^3}{\sqrt{1 + x^6}} - \frac{x^3}{\sqrt{1 + x^6}}\right)}$

Hence solutions of the differential equation is

$y \cdot e^{\frac{\tan^{-1} x^3}{\sqrt{1 + x^6}} - \frac{x^3}{\sqrt{1 + x^6}}} = \int 2x \times e^{\frac{x^3 - \tan^{-1} x^3}{\sqrt{1 + x^6}}} \cdot e^{\frac{\tan^{-1} x^3 - x^3}{\sqrt{1 + x^6}}}\, dx + C$

$= x^2 + C$

Passes through $(0, 0) \Rightarrow C = 0$

Hence $y(1) = e^{\frac{1}{\sqrt{2}}\left(1 - \frac{\pi}{4}\right)}$


---

## Q63 · Application of Derivatives · OK · PDF page 3

The number of points on the curve $y = 54x^5 - 135x^4 - 70x^3 + 180x^2 + 210x$ at which the normal lines are parallel to $x + 90y + 2 = 0$ is :

- **(A)** 2
- **(B)** 4 ✅
- **(C)** 0
- **(D)** 3

**Answer:** B

**Solution:**

$y = 54x^5 - 135x^4 - 70x^3 + 180x^2 + 210x$

$P(x, y)$

$g(x) = f'(x) = 270x^4 - 540x^3 - 210x^2 + 360x + 210$

$f'(x) = 90$ (slope of tangent)

No. of roots of $g(x) = 270x^4 - 540x^3 - 210x^2 + 360x + 210 = 90$

$g(x) = 9x^4 - 18x^3 - 7x^2 + 12x + 4 = 0$

$= (x - 1)(9x^3 - 9x^2 - 16x - 4) = 0$

$= (x - 1)(x - 2)(9x^2 + 9x + 2) = 0$

$= (x - 1)(x - 2)(3x + 2)(3x + 1) = 0$

Total 4 points option (2)


---

## Q64 · Trigonometric Functions · OK · PDF page 4

If $\tan 15^\circ + \frac{1}{\tan 75^\circ} + \frac{1}{\tan 105^\circ} + \tan 195^\circ = 2a$, then the value of $\left(a + \frac{1}{a}\right)$ is :

- **(A)** 4 ✅
- **(B)** 2
- **(C)** $4 - 2\sqrt{3}$
- **(D)** $5 - \frac{3}{2}\sqrt{3}$

**Answer:** A

**Solution:**

$\Rightarrow \tan 15^\circ + \tan 15^\circ - \tan 15^\circ + \tan 15^\circ = 2a$

$\Rightarrow a = \tan 15^\circ$

Now $\left(a + \frac{1}{a}\right) = \tan 15^\circ + \frac{1}{\tan 15^\circ}$

$= \frac{1 + \tan^2 15^\circ}{\tan 15^\circ} = \frac{2}{\sin 30^\circ} = 4$


---

## Q65 · Integrals · OK · PDF page 4

If $[t]$ denotes the greatest integer $\le t$, then the value of $\frac{3(e - 1)}{e} \int_1^2 x^2 e^{[x] + [x^3]} dx$ is :

- **(A)** $e^8 - 1$
- **(B)** $e^7 - 1$
- **(C)** $e^9 - e$
- **(D)** $e^8 - e$ ✅

**Answer:** D

**Solution:**

$\frac{3(e - 1)}{e} \int_1^2 x^2 e^{[x] + [x^3]} dx$

let $k = \int_1^2 x^2 e^{1 + [x^3]} dx$

$x^3 = t$

$3x^2\, dx = dt$

$k = \frac{1}{3} \int_1^8 e \cdot e^{[t]} dt$

$\frac{e}{3}\left[e + e^2 + e^3 + \dots + e^7\right] = \frac{e^2}{3}\left(\frac{e^7 - 1}{e - 1}\right)$

$\frac{3(e - 1)}{e}\, k = \frac{3(e - 1)}{e} \cdot \frac{e^2}{3}\left(\frac{e^7 - 1}{e - 1}\right) = e(e^7 - 1)$

$= e^8 - e$


---

## Q66 · Straight Lines · OK · PDF page 5

Let $y = x + 2$, $4y = 3x + 6$ and $3y = 4x + 1$ be three tangent lines to the circle $(x - h)^2 + (y - k)^2 = r^2$. Then $h + k$ is equal to :

- **(A)** 5 ✅
- **(B)** $5\left(1 + \sqrt{2}\right)$
- **(C)** 6
- **(D)** $5\sqrt{2}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2023-01-30-s1-mat-q66/1.png" alt="triangle ABC with A(2, 3), B(-2, 0), C(5, 7), AB = AC = 5, BC = 7 root 2, and its inscribed circle with centre (h, k)">

$\triangle ABC$ is isosceles ($AB = AC$) so angle bisector & altitude are same then

Equation of angle bisector of angle A is equal to altitude from vertex A

$x + y = \lambda$ (Passes through A)

$2 + 3 = \lambda \Rightarrow \lambda = 5$

$x + y = 5$ (Passes through Centre)

$h + k = 5$


---

## Q67 · Trigonometric Functions · OK · PDF page 5

If the solution of the equation $\log_{\cos x} \cot x + 4 \log_{\sin x} \tan x = 1$, $x \in \left(0, \frac{\pi}{2}\right)$, is $\sin^{-1}\left(\frac{\alpha + \sqrt{\beta}}{2}\right)$, where $\alpha, \beta$ are integers, then $\alpha + \beta$ is equal to :

- **(A)** 6
- **(B)** 4 ✅
- **(C)** 5
- **(D)** 3

**Answer:** B

**Solution:**

$\log_{\cos x} \cot x + 4 \log_{\sin x} \tan x = 1$

$(\ln \cos x - \ln \sin x) \ln \sin x + 4(\ln \sin x - \ln \cos x) \ln \cos x = \ln \sin x \cdot \ln \cos x$

$(\ln \sin x - 2 \ln \cos x)^2 = 0$

$\ln\left(\frac{\sin x}{\cos^2 x}\right) = 0$

$\frac{\sin x}{\cos^2 x} = 1$

$\sin^2 x + \sin x - 1 = 0$

$\sin x = \frac{-1 + \sqrt{5}}{2}$

$x = \sin^{-1}\left(\frac{-1 + \sqrt{5}}{2}\right) = \sin^{-1}\left(\frac{\alpha + \sqrt{\beta}}{2}\right)$

$\alpha = -1, \beta = 5, \alpha + \beta = 4$.


---

## Q68 · Probability · OK · PDF page 5

If an unbiased die, marked with $-2, -1, 0, 1, 2, 3$ on its faces, is thrown five times, then the probability that the product of the outcomes is positive, is :

- **(A)** $\frac{440}{2592}$
- **(B)** $\frac{881}{2592}$
- **(C)** $\frac{27}{288}$
- **(D)** $\frac{521}{2592}$ ✅

**Answer:** D

**Solution:**

All positive or 3 positive and 2 negative or 1 positive and 4 negative

$\Rightarrow P = \left(\frac{3}{6}\right)^5 + {}^5C_2 \left(\frac{2}{6}\right)^2 \left(\frac{3}{6}\right)^3 + {}^5C_1 \left(\frac{3}{6}\right)\left(\frac{2}{6}\right)^4$

$= \frac{3^5}{6^5} + \frac{10 \cdot 2^2 \cdot 3^3}{6^5} + \frac{5 \cdot 3 \cdot 2^4}{6^5}$

$= \frac{243 + 1080 + 240}{6^5} = \frac{1563}{6^5} = \frac{521}{2592}$


---

## Q69 · Binomial Theorem · OK · PDF page 6

The coefficient of $x^{301}$ in $(1 + x)^{500} + x(1 + x)^{499} + x^2(1 + x)^{498} + \dots + x^{500}$ is :

- **(A)** ${}^{500}C_{301}$
- **(B)** ${}^{501}C_{200}$ ✅
- **(C)** ${}^{500}C_{300}$
- **(D)** ${}^{501}C_{302}$

**Answer:** B

**Solution:**

$(1 + x)^{500} + x(1 + x)^{499} + x^2(1 + x)^{498} + \dots + (1 + x)^0 x^{500}$

$= \frac{(1 + x)^{500}\left[1 - \left(\frac{x}{1 + x}\right)^{501}\right]}{1 - \frac{x}{1 + x}}$

$= \frac{(1 + x)^{501}\left[1 - \left(\frac{x}{1 + x}\right)^{501}\right]}{1 + x - x}$

$= (1 + x)^{501} - x^{501}$

Now coefficient of $x^{301}$ in $(1 + x)^{501} - x^{501}$

$= {}^{501}C_{301} = {}^{501}C_{200}$


---

## Q70 · Sequences and Series · OK · PDF page 6

If $a_n = \frac{-2}{4n^2 - 16n + 15}$, then $a_1 + a_2 + \dots + a_{25}$ is equal to :

- **(A)** $\frac{52}{147}$
- **(B)** $\frac{50}{141}$ ✅
- **(C)** $\frac{51}{144}$
- **(D)** $\frac{49}{138}$

**Answer:** B

**Solution:**

$a_1 + a_2 + \dots + a_{25} = \sum_{n=1}^{25} a_n$

$= \sum \frac{-2}{4n^2 - 16n + 15} = \sum \frac{-2}{(2n - 5)(2n - 3)}$

$= \sum_{n=1}^{25}\left(\frac{1}{2n - 3} - \frac{1}{2n - 5}\right)$

$= \left[\left(\frac{1}{-1} - \frac{1}{-3}\right) + \left(\frac{1}{1} - \frac{1}{-1}\right) + \left(\frac{1}{3} - \frac{1}{1}\right) + \dots\right]$

$= \frac{1}{2(25) - 3} + \frac{1}{3} = \frac{50}{141}$


---

## Q71 · Relations and Functions · OK · PDF page 7

The minimum number of elements that must be added to the relation $R = \lbrace(a, b), (b, c)\rbrace$ on the set $\lbrace a, b, c\rbrace$ so that it becomes symmetric and transitive is :

- **(A)** 3
- **(B)** 7 ✅
- **(C)** 4
- **(D)** 5

**Answer:** B

> ⚠️ The printed key (4) = 5 is wrong; its own working lists 7 pairs. Symmetry adds (b, a), (c, b); transitivity then forces (a, a), (b, b), (c, c), (a, c), (c, a), so all 9 pairs are needed and 7 must be added, option 2.

**Solution:**

Required elements in sets for symmetric and transitive $(a, a), (b, b), (c, c), (b, a), (c, b), (a, c), (c, a)$

Minimum no. of elements required $= 7$


---

## Q72 · Conic Sections · OK · PDF page 7

If $P(h, k)$ be a point on the parabola $x = 4y^2$, which is nearest to the point $Q(0, 33)$, then the distance of P from the directrix of the parabola $y^2 = 4(x + y)$ is equal to :

- **(A)** 4
- **(B)** 2
- **(C)** 8
- **(D)** 6 ✅

**Answer:** D

**Solution:**

$4y^2 = x$

$8y \frac{dy}{dx} = 1$

$\frac{dy}{dx} = \frac{1}{8y}$

$m_n = -8k = \frac{k - 33}{h}$

$-8k = \frac{k - 33}{4k^2}$

$-32k^2 = k - 33$

$32k^2 + k - 33 = 0$

$(32k + 33)(k - 1) = 0$

$k = -\frac{33}{32}$, $k = 1$, $h = 4$

$P(4, 1)$

curve $y^2 - 4y = 4x$

$(y - 2)^2 = 4(x + 1)$

directrix $x + 1 = -1$

$x + 2 = 0$

req. dist. $= |4 + 2| = 6$


---

## Q73 · Determinants · OK · PDF page 7

Let the system of linear equations

$x + y + kz = 2$

$2x + 3y - z = 1$

$3x + 4y + 2z = k$

have infinitely many solutions. Then the system

$(k + 1)x + (2k - 1)y = 7$

$(2k + 1)x + (k + 5)y = 10$

has :

- **(A)** infinitely many solution
- **(B)** unique solution satisfying $x - y = 1$
- **(C)** no solution
- **(D)** unique solution satisfying $x + y = 1$ ✅

**Answer:** D

**Solution:**

$D = 0$

$\begin{vmatrix} 1 & 1 & k \\ 2 & 3 & -1 \\ 3 & 4 & 2 \end{vmatrix} = 0$

$6 + 8k - 3 - 9k + 4 - 4 = 0$

$k = 3$

$4x + 5y = 7$ ..... (1)

$7x + 8y = 10$ ...... (2)

$(2) - (1) \Rightarrow 3x + 3y = 3$

$x + y = 1$

These are two intersecting line has unique solution

Option (4) is correct.


---

## Q74 · Three Dimensional Geometry · OK · PDF page 8

The line $\ell_1$ passes through the point $(2, 6, 2)$ and is perpendicular to the plane $2x + y - 2z = 10$. Then the shortest distance between the line $\ell_1$ and the line $\frac{x + 1}{2} = \frac{y + 4}{-3} = \frac{z}{2}$ is :

- **(A)** $\frac{19}{3}$
- **(B)** 7
- **(C)** 9 ✅
- **(D)** $\frac{13}{3}$

**Answer:** C

**Solution:**

Line $l_1$ : $\frac{x - 2}{2} = \frac{y - 6}{1} = \frac{z - 2}{-2}$

$2^{nd}$ line $\frac{x + 1}{2} = \frac{y + 4}{-3} = \frac{z}{2}$

shortest distance $\left|\frac{(\vec{b} - \vec{a}) \cdot (\vec{p} \times \vec{q})}{|\vec{p} \times \vec{q}|}\right| = \frac{\begin{vmatrix} 3 & 10 & 2 \\ 2 & 1 & -2 \\ 2 & -3 & 2 \end{vmatrix}}{\left|\begin{matrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -2 \\ 2 & -3 & 2 \end{matrix}\right|}$

$= \left|\frac{6 - 12 - 40 - 4 - 18 - 40}{\sqrt{16 + 64 + 64}}\right|$

$= \frac{108}{12} = 9$

Option (3) is correct.


---

## Q75 · Vector Algebra · OK · PDF page 8

If $\vec{a}, \vec{b}, \vec{c}$ are three non-zero vectors and $\hat{n}$ is a unit vector perpendicular to $\vec{c}$ such that $\vec{a} = \alpha\vec{b} - \hat{n}$, $(\alpha \ne 0)$ and $\vec{b} \cdot \vec{c} = 12$, then $\left|\vec{c} \times (\vec{a} \times \vec{b})\right|$ is equal to :

- **(A)** 9
- **(B)** 15
- **(C)** 6
- **(D)** 12 ✅

**Answer:** D

**Solution:**

$\vec{n} \cdot \vec{c} = 0$, $|\vec{n}| = 1$

$\vec{a} = \alpha\vec{b} - \hat{n}$ & $\vec{b} \cdot \vec{c} = 12$

$\vec{a} \cdot \vec{c} = \alpha\vec{b} \cdot \vec{c} - 0$

$\vec{a} \cdot \vec{c} = 12\alpha$

$\left|\vec{c} \times (\vec{a} \times \vec{b})\right|$

$\left|(\vec{c} \cdot \vec{b})\vec{a} - (\vec{c} \cdot \vec{a})\vec{b}\right|$

$|12\vec{a} - 12\alpha\vec{b}|$

$12\left|\vec{a} - \alpha\vec{b}\right|$

$12\left|-\hat{n}\right| = 12$.


---

## Q76 · Sets · OK · PDF page 9

Among the statements :

(S1) $((p \vee q) \Rightarrow r) \Leftrightarrow ((p \Rightarrow r))$

(S2) $((p \vee q) \Rightarrow r) \Leftrightarrow ((p \Rightarrow r) \vee (q \Rightarrow r))$

- **(A)** only (S2) is a tautology
- **(B)** both (S1) and (S2) are tautologies
- **(C)** only (S1) is a tautology
- **(D)** neither (S1) nor (S2) is a tautology ✅

**Answer:** D

**Solution:**

If $p = F, q = T, r = F$

S1 : $((F \vee T) \rightarrow F) \leftrightarrow (F \rightarrow F) = (T \rightarrow F) \leftrightarrow T = F \leftrightarrow T = F$

S2 : $((F \vee T) \rightarrow F) \leftrightarrow ((F \rightarrow F) \vee (T \rightarrow F)) = (T \rightarrow F) \leftrightarrow (T \vee F)$

$= F \leftrightarrow T = F$


---

## Q77 · Three Dimensional Geometry · OK · PDF page 9

Let a unit vector $\overrightarrow{OP}$ make angles $\alpha, \beta, \gamma$ with the positive directions of the co-ordinate axes OX, OY, OZ respectively, where $\beta \in \left(0, \frac{\pi}{2}\right)$. If $\overrightarrow{OP}$ is perpendicular to the plane through points $(1, 2, 3)$, $(2, 3, 4)$ and $(1, 5, 7)$, then which one of the following is true ?

- **(A)** $\alpha \in \left(0, \frac{\pi}{2}\right)$ and $\gamma \in \left(0, \frac{\pi}{2}\right)$
- **(B)** $\alpha \in \left(\frac{\pi}{2}, \pi\right)$ and $\gamma \in \left(\frac{\pi}{2}, \pi\right)$ ✅
- **(C)** $\alpha \in \left(\frac{\pi}{2}, \pi\right)$ and $\gamma \in \left(0, \frac{\pi}{2}\right)$
- **(D)** $\alpha \in \left(0, \frac{\pi}{2}\right)$ and $\gamma \in \left(\frac{\pi}{2}, \pi\right)$

**Answer:** B

**Solution:**

$\overrightarrow{OP} = \vec{n} = \pm\left(\overrightarrow{AB} \times \overrightarrow{AC}\right)$

$A = (1, 2, 3)$, $B = (2, 3, 4)$, $C(1, 5, 7)$

$\vec{n} = \pm\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 1 \\ 0 & 3 & 4 \end{vmatrix}$

$\vec{n} = \pm\left(\hat{i} - 4\hat{j} + 3\hat{k}\right)$

$\beta \in (0, \pi/2)$

So, $\overrightarrow{OP} = \vec{n} = -\hat{i} + 4\hat{j} - 3\hat{k}$

$\widehat{OP}$: $\alpha \in (\pi/2, \pi)$ & $\gamma \in (\pi/2, \pi)$


---

## Q78 · Straight Lines · OK · PDF page 10

A straight line cuts off the intercepts $OA = a$ and $OB = b$ on the positive directions of x-axis and y-axis respectively. If the perpendicular from origin O to this line makes an angle of $\frac{\pi}{6}$ with positive direction of y-axis and the area of $\triangle OAB$ is $\frac{98}{3}\sqrt{3}$, then $a^2 - b^2$ is equal to :

- **(A)** $\frac{392}{3}$ ✅
- **(B)** $\frac{196}{3}$
- **(C)** 196
- **(D)** 98

**Answer:** A

**Solution:**

<img src="images/jeemain-2023-01-30-s1-mat-q78/1.png" alt="line cutting x-axis at A (distance a) and y-axis at B (distance b), with perpendicular OP from the origin making 30 degrees with the y-axis">

Area of $\triangle OAB = \frac{98}{3}\sqrt{3}$

$\Rightarrow \frac{1}{2}ab = \frac{98}{3}\sqrt{3} \Rightarrow \sqrt{3}ab = 196$ ..................... (1)

Now $OP = OB \cos 30^\circ = OA \cos 60^\circ$

$\Rightarrow b \cdot \frac{\sqrt{3}}{2} = a \cdot \frac{1}{2}$

$\Rightarrow \sqrt{3}b = a$ ..................... (2)

by (1) and (2)

$a^2 = 196$

and $b^2 = \frac{a^2}{3}$

so $a^2 - b^2 = a^2 - \frac{a^2}{3} = \frac{2a^2}{3} = \frac{2}{3} \times 196 = \frac{392}{3}$


---

## Q79 · Matrices · OK · PDF page 10

Let $A = \begin{pmatrix} m & n \\ p & q \end{pmatrix}$, $d = |A| \ne 0$ and $|A - d(\text{Adj } A)| = 0$. Then

- **(A)** $1 + d^2 = m^2 + q^2$
- **(B)** $1 + d^2 = (m + q)^2$
- **(C)** $(1 + d)^2 = m^2 + q^2$
- **(D)** $(1 + d)^2 = (m + q)^2$ ✅

**Answer:** D

**Solution:**

$A = \begin{bmatrix} m & n \\ p & q \end{bmatrix}$

$d = mq - np$

$\text{adj } A = \begin{bmatrix} q & -n \\ -p & m \end{bmatrix}$

$|A - d\, \text{Adj } A| = 0$

$\begin{bmatrix} m - dq & n + dn \\ p + dp & q - dm \end{bmatrix}$

$(m - dq)(q - dm) - (d + 1)^2 np = 0$

$mq - dm^2 - dq^2 + d^2 mq = (d + 1)^2 np$

$mq(1 + d^2) - d(m^2 + q^2) = (d + 1)^2 (mq - d)$

$mq(1 + d^2) - d(m^2 + q^2) = (d^2 + 2d + 1)mq - (d + 1)^2 d$

$(m + q)^2 = (d + 1)^2$


---

## Q80 · Relations and Functions · OK · PDF page 11

Suppose $f : \mathbb{R} \rightarrow (0, \infty)$ be a differentiable function such that $5f(x + y) = f(x) \cdot f(y),\ \forall\, x, y \in \mathbb{R}$. If $f(3) = 320$, then $\sum_{n=0}^{5} f(n)$ is equal to :

- **(A)** 6575
- **(B)** 6825 ✅
- **(C)** 6875
- **(D)** 6525

**Answer:** B

**Solution:**

$5f(x + y) = f(x) \cdot f(y)$

$f(x) = 5a^x$

$x = 3$, $320 = 5 \cdot a^3$

$64 = a^3$

$a = 4$

$f(x) = 5 \cdot 4^x$

$\sum_{n=0}^{5} f(n) = 5\sum_{n=0}^{5} 4^n = \frac{5(4^6 - 1)}{4 - 1}$

$= \frac{5 \times 4095}{3} = 5 \times 1365 = 6825$ Ans. Option (2)


---

## Q81 · Limits and Derivatives · OK · PDF page 11

$\lim_{x \to 0} \frac{48}{x^4} \int_0^x \frac{t^3}{t^6 + 1}\, dt$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 12 (± 0)

**Solution:**

$\lim_{x \to 0} \left(\frac{48 \int_0^x \frac{t^3}{1 + t^6}\, dt}{x^4}\right)$ $\left(\frac{0}{0}\text{ form}\right)$

using Leibniz theorem we have

$\lim_{x \to 0} \frac{48 \frac{x^3}{1 + x^6}}{4x^3} = \frac{48}{4} = 12$


---

## Q82 · Application of Integrals · OK · PDF page 11

Let $\alpha$ be the area of the larger region bounded by the curve $y^2 = 8x$ and the lines $y = x$ and $x = 2$, which lies in the first quadrant. Then the value of $3\alpha$ is equal to \_\_\_\_\_\_\_ .


**Answer:** 22 (± 0)

**Solution:**

<img src="images/jeemain-2023-01-30-s1-mat-q82/1.png" alt="parabola y squared = 8x with the lines y = x and x = 2, meeting at (8, 8); regions A1 (left of x = 2) and A2 (right of x = 2) between the parabola and the line">

$y^2 = 8x$

$A_1 = \int_0^2 \left(2\sqrt{2}x^{\frac{1}{2}} - x\right) dx$

$= \left[2\sqrt{2} \times \frac{2}{3}x^{\frac{3}{2}}\right]_0^2 - \left[\frac{x^2}{2}\right]_0^2 = \frac{10}{3}$

$A_2 = \int_2^8 \left(2\sqrt{2}x^{\frac{1}{2}} - x\right) dx$

$= \left[2\sqrt{2} \times \frac{2}{3}x^{\frac{3}{2}}\right]_2^8 - \left[\frac{x^2}{2}\right]_2^8 = \frac{22}{3}$

$\because A_2 > A_1$

$\therefore$ Required area, $A_2 = \frac{22}{3} = \alpha$

So, $3\alpha = 3 \times \frac{22}{3} = 22$


---

## Q83 · Sequences and Series · OK · PDF page 12

Let $\sum_{n=0}^{\infty} \frac{n^3((2n)!) + (2n - 1)(n!)}{(n!)((2n)!)} = ae + \frac{b}{e} + c$, where $a, b, c \in \mathbb{Z}$ and $e = \sum_{n=0}^{\infty} \frac{1}{n!}$. Then $a^2 - b + c$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 26 (± 0)

**Solution:**

$\sum_{n=0}^{\infty} \frac{n^3(2n)! + (2n - 1)n!}{(2n)!\, n!} = \sum_{n=0}^{\infty}\left(\frac{n^3}{n!} + \frac{2n - 1}{(2n)!}\right)$

$= \sum_{n=0}^{\infty}\left[\frac{n^2}{(n - 1)!} + \frac{1}{(2n - 1)!} - \frac{1}{(2n)!}\right]$

$= \sum_{n=0}^{\infty}\left(\frac{n^2 - 1}{(n - 1)!} + \frac{1}{(n - 1)!}\right) + \left(-e^{-1}\right)$

$= \sum_{n=2}^{\infty} \frac{n + 1}{(n - 2)!} + e - \frac{1}{e}$

$= \sum_{n=2}^{\infty} \frac{n - 2 + 3}{(n - 2)!} + e - \frac{1}{e}$

$= \sum_{n=3}^{\infty} \frac{1}{(n - 3)!} + \sum_{n=2}^{\infty} \frac{3}{(n - 2)!} + e - \frac{1}{e}$

$= e + 3e + e - \frac{1}{e} = 5e - \frac{1}{e}$

$a = 5, b = -1, c = 0$

$a^2 - b + c = (5)^2 - (-1) + 0 = 26$


---

## Q84 · Permutations and Combinations · OK · PDF page 12

Number of 4-digit numbers (the repetition of digits is allowed) which are made using the digits 1, 2, 3 and 5, and are divisible by 15, is equal to \_\_\_\_\_\_\_\_


**Answer:** 21 (± 0)

**Solution:**

Unit place of numbers is always 5 and sum of first three digits is 4, 7, 10, 13

$5, 1, 1, 2 \longrightarrow \frac{3!}{2!} \times 1 = 3$

$5, 1, 3, 3 \longrightarrow \frac{3!}{2!} \times 1 = 3$

$5, 5, 3, 2 \longrightarrow 3! \times 1 = 6$

$5, 5, 5, 3 \longrightarrow \frac{3!}{2!} \times 1 = 3$

$5, 2, 2, 3 \longrightarrow \frac{3!}{2!} \times 1 = 3$

$5, 5, 1, 1 \longrightarrow \frac{3!}{2!} \times 1 = 3$

21 Ans.


---

## Q85 · Permutations and Combinations · OK · PDF page 13

Let $S = \lbrace 1, 2, 3, 4, 5, 6 \rbrace$. Then the number of one-one functions $f : S \rightarrow P(S)$, where $P(S)$ denote the power set of S, such that $f(n) \subset f(m)$ where $n \lt m$ is \_\_\_\_\_\_\_\_ .


**Answer:** 3240 (± 0)

**Solution:**

Case I

$f(1)$ has only 1 element in $\lbrace 1 \rbrace, \lbrace 2 \rbrace, \lbrace 3 \rbrace, \lbrace 4 \rbrace, \lbrace 5 \rbrace, \lbrace 6 \rbrace$

$f(2)$ has 2 elements in which 1 is same as $f(1)$

and so on

${}^6C_1 \cdot {}^5C_1 \cdot {}^4C_1 \cdot {}^3C_1 \cdot {}^2C_1 \cdot 1 = 720$

Case II

$f(1) = \phi$

$f(2), f(3), f(4), f(5), f(6)$ have 1, 2, 3, 4, 5 elements respectively:

$1, 2, 3, 4, 5$ : ${}^6C_1 \cdot {}^5C_1 \cdot {}^4C_1 \cdot {}^3C_1 \cdot {}^2C_1 = 720$

$1, 2, 3, 4, 6$ : ${}^6C_1 \cdot {}^5C_1 \cdot {}^4C_1 \cdot {}^3C_1 \cdot {}^1C_1 = 360$

$1, 2, 3, 5, 6$; $1, 2, 4, 5, 6$; $1, 3, 4, 5, 6$; $2, 3, 4, 5, 6$ : $4 \times 360$

Total $720 + 720 + 360 + 4 \times 360 = 3240$


---

## Q86 · Three Dimensional Geometry · OK · PDF page 13

If the equation of the plane passing through the point $(1, 1, 2)$ and perpendicular to the line $x - 3y + 2z - 1 = 0 = 4x - y + z$ is $Ax + By + Cz = 1$, then $140(C - B + A)$ is equal to \_\_\_\_\_\_ .


**Answer:** 15 (± 0)

**Solution:**

$\vec{n} = \vec{n}_1 \times \vec{n}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -3 & 2 \\ 4 & -1 & 1 \end{vmatrix} = -\hat{i} + 7\hat{j} + 11\hat{k}$

Eq$^n$. of plane : $-1(x - 1) + 7(y - 1) + 11(z - 2) = 0$

$-x + 7y + 11z = 28$

$A = -\frac{1}{28}$, $B = \frac{7}{28}$, $C = \frac{11}{28}$

$140(C - B + A) = 140\left(\frac{11 - 7 - 1}{28}\right) = 15$ Ans.


---

## Q87 · Statistics · OK · PDF page 14

The mean and variance of 7 observations are 8 and 16 respectively. If one observation 14 is omitted and a and b are respectively mean and variance of remaining 6 observation, then $a + 3b - 5$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 37 (± 0)

**Solution:**

$\sum_{i=1}^{7} x_i = 7 \times 8 = 56$

$\sum x_i^2 = 7(16 + 64) = 560$

Where 14 is removed then

Now mean $a \Rightarrow 6a = \sum_{i=1}^{7} x_i - 14$

$\Rightarrow 6a + 14 = 56$

$\Rightarrow a = 7$

New variance $b \Rightarrow 6b = \left(\sum_{i=1}^{7} x_i^2 - 196\right) - (7)^2 \cdot 6$

$\Rightarrow 6b = 560 - 196 - 294$

$\Rightarrow 6b = 560 - 490 = 70$

$\Rightarrow 3b = 35$

Hence $a + 3b - 5 = 7 + 35 - 5 = 37$


---

## Q88 · Three Dimensional Geometry · OK · PDF page 14

If $\lambda_1 < \lambda_2$ are two values of $\lambda$ such that the angle between the planes $P_1 : \vec{r} \cdot \left(3\hat{i} - 5\hat{j} + \hat{k}\right) = 7$ and $P_2 : \vec{r} \cdot \left(\lambda\hat{i} + \hat{j} - 3\hat{k}\right) = 9$ is $\sin^{-1}\left(\frac{2\sqrt{6}}{5}\right)$, then the square of the length of perpendicular from the point $(38\lambda_1, 10\lambda_2, 2)$ to the plane $P_1$ is \_\_\_\_\_\_\_ .


**Answer:** 315 (± 0)

**Solution:**

$\theta$ = angle between planes $P_1$ & $P_2$

$\sin\theta = \frac{2\sqrt{6}}{5}$, $\cos\theta = \frac{1}{5}$

$\vec{n}_1 \cdot \vec{n}_2 = |\vec{n}_1||\vec{n}_2| \cos\theta$

$3\lambda - 5 - 3 = \sqrt{35}\sqrt{\lambda^2 + 10} \times \frac{1}{5}$

$19\lambda^2 - 120\lambda + 125 = 0$

$\lambda_1 = \frac{25}{19}, \lambda_2 = 5$

$(38\lambda_1, 10\lambda_2, 2) = (50, 50, 2)$

and $P_1 : 3x - 5y + z = 7$

$d^2 = \left(\frac{3 \times 50 - 5 \times 50 + 2 - 7}{\sqrt{9 + 25 + 1}}\right)^2$

$= 315$


---

## Q89 · Complex Numbers and Quadratic Equations · OK · PDF page 15

Let $z = 1 + i$ and $z_1 = \frac{1 + i\bar{z}}{\bar{z}(1 - z) + \frac{1}{z}}$. Then $\frac{12}{\pi}\arg(z_1)$ is equal to \_\_\_\_\_\_ .


**Answer:** 9 (± 0)

**Solution:**

$z_1 = \frac{1 + i\bar{z}}{\bar{z}(1 - z) + \frac{1}{z}}$, $z = 1 + i$

$= \frac{1 + i(1 - i)}{(1 - i)[1 - (1 + i)] + \frac{1}{1 + i}} = \frac{1 + i + 1}{-i - 1 + \frac{1 - i}{2}} = \frac{(i + 2)2}{-2 - 2i + 1 - i}$

$= \frac{2(i + 2)(1 - 3i)}{-(1 + 3i)(1 - 3i)}$

$= \frac{(i + 3 + 2 - 6i)}{-5}$

$= \frac{5 - 5i}{-5} = -1 + i$

$\arg(z_1) = \pi - \tan^{-1}\left|\frac{y}{x}\right|$

$= \pi - \tan^{-1}(1)$

$\pi - \frac{\pi}{4} = \frac{3\pi}{4}$

$\frac{12}{\pi}\arg(z_1) = \frac{12}{\pi} \times \frac{3\pi}{4} = 9$


---

## Q90 · Relations and Functions · OK · PDF page 15

Let $f^1(x) = \frac{3x + 2}{2x + 3}$, $x \in \mathbb{R} - \left\lbrace\frac{-3}{2}\right\rbrace$

For $n \ge 2$, define $f^n(x) = f^1 \circ f^{n-1}(x)$.

If $f^5(x) = \frac{ax + b}{bx + a}$, $\gcd(a, b) = 1$, then $a + b$ is equal to \_\_\_\_\_ .


**Answer:** 3125 (± 0)

**Solution:**

$f^1(x) = \frac{3x + 2}{2x + 3} = \frac{a_1 x + b_1}{b_1 x + a_1}$, $a_1 + b_1 = 3 + 2 = 5$

$f^2(x) = f^1(f^1 x) = \frac{3\left(\frac{3x + 2}{2x + 3}\right) + 2}{2\left(\frac{3x + 2}{2x + 3}\right) + 3} = \frac{(3^2 + 2^2)x + 2 \cdot 3 \cdot 2}{(3^2 + 2^2) + 2 \cdot 3 \cdot 2x} = \frac{a_2 x + b_2}{b_2 x + a_2}$

$a_2 + b_2 = (3 + 2)^2 = 5^2$

Similarly $f^3(x) = \frac{a_3 x + b_3}{b_3 x + a_3} \Rightarrow a_3 + b_3 = (3 + 2)^3 = 5^3$

$f^5(x) = \frac{ax + b}{bx + a} \Rightarrow a + b = (3 + 2)^5 = 3125$
