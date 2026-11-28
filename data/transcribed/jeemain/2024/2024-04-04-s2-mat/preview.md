# 4 Apr 2024 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-04-04-s2/careerpoint_que_1733315929.pdf`


---

## Q61 · Continuity and Differentiability · OK · PDF page 20

If the function $f(x) = \begin{cases} \dfrac{72^x - 9^x - 8^x + 1}{\sqrt{2} - \sqrt{1 + \cos x}}, & x \ne 0 \\ a \log_e 2 \log_e 3, & x = 0 \end{cases}$ is continuous at $x = 0$, then the value of $a^2$ is equal to

- **(A)** 968
- **(B)** 1152 ✅
- **(C)** 746
- **(D)** 1250

**Answer:** B

**Solution:**

$\lim_{x \to 0} f(x) = a \ln 2 \ln 3$

$\lim_{x \to 0} \dfrac{72^x - 9^x - 8^x + 1}{\sqrt{2} - \sqrt{1 + \cos x}} = \lim_{x \to 0} \dfrac{(8^x - 1)(9^x - 1)}{\sqrt{2} - \sqrt{1 + \cos x}}$

$\lim_{x \to 0} \left(\dfrac{8^x - 1}{x}\right)\left(\dfrac{9^x - 1}{x}\right)\left(\dfrac{x^2}{1 - \cos x}\right)\left(\sqrt{2} + \sqrt{1 + \cos x}\right)$

$\therefore \ln 8 \times \ln 9 \times 2 \times 2\sqrt{2} = 24\sqrt{2}\, \ln 2 \ln 3$

$\therefore a = 24\sqrt{2}$, $a^2 = 576 \times 2 = 1152$


---

## Q62 · Vector Algebra · OK · PDF page 21

If $\lambda \gt 0$, let $\theta$ be the angle between the vectors $\vec{a} = \hat{i} + \lambda\hat{j} - 3\hat{k}$ and $\vec{b} = 3\hat{i} - \hat{j} + 2\hat{k}$. If the vectors $\vec{a} + \vec{b}$ and $\vec{a} - \vec{b}$ are mutually perpendicular, then the value of $(14\cos\theta)^2$ is equal to

- **(A)** 25 ✅
- **(B)** 20
- **(C)** 50
- **(D)** 40

**Answer:** A

**Solution:**

$(\vec{a} + \vec{b}) \cdot (\vec{a} - \vec{b}) = 0,\ \lambda \gt 0$

$|\vec{a}|^2 - |\vec{b}|^2 = 0 \Rightarrow 1 + \lambda^2 + 9 = 9 + 1 + 4$

$\therefore \lambda = 2$, $\cos\theta = \dfrac{\vec{a} \cdot \vec{b}}{|\vec{a}| \cdot |\vec{b}|} = \dfrac{3 - \lambda - 6}{\sqrt{14} \cdot \sqrt{14}}$

$14\cos\theta = 3 - 8 = -5$

$\therefore (14\cos\theta)^2 = 25$


---

## Q63 · Conic Sections · OK · PDF page 21

Let C be a circle with radius $\sqrt{10}$ units and centre at the origin. Let the line $x + y = 2$ intersects the circle C at the points P and Q. Let MN be a chord of C of length 2 unit and slope $-1$. Then, a distance (in units) between the chord PQ and the chord MN is

- **(A)** $2 - \sqrt{3}$
- **(B)** $3 - \sqrt{2}$ ✅
- **(C)** $\sqrt{2} - 1$
- **(D)** $\sqrt{2} + 1$

**Answer:** B

**Solution:**

<img src="images/jeemain-2024-04-04-s2-mat-q63/1.png" alt="Circle of radius root 10 centred at the origin O; a chord MN with midpoint A, OA perpendicular to MN, and ON joined as a radius">

$C : x^2 + y^2 = 10$

$AN = \dfrac{MN}{2} = 1$

$\therefore$ In $\triangle OAN$: $(ON)^2 = (OA)^2 + (AN)^2$

$10 = (OA)^2 + 1 \Rightarrow OA = 3$

Perpendicular distance of centre from PQ $= \dfrac{|0 + 0 - 2|}{\sqrt{2}} = \sqrt{2}$

Perpendicular distance between MN and PQ $= OA + \sqrt{2}$ or $|OA - \sqrt{2}|$

$= 3 + \sqrt{2}$ or $3 - \sqrt{2}$


---

## Q64 · Relations and Functions · OK · PDF page 21

Let a relation R on $N \times N$ be defined as :

$(x_1, y_1)\,R\,(x_2, y_2)$ if and only if $x_1 \le x_2$ or $y_1 \le y_2$

Consider the two statements :

(I) R is reflexive but not symmetric.

(II) R is transitive.

Then which one of the following is true ?

- **(A)** Only (II) is correct.
- **(B)** Only (I) is correct. ✅
- **(C)** Both (I) and (II) are correct.
- **(D)** Neither (I) nor (II) is correct.

**Answer:** B

**Solution:**

All $((x_1, y_1), (x_1, y_1))$ are in R where $x_1, y_1 \in N$ $\therefore$ R is reflexive

$((1,1), (2,3)) \in R$ but $((2,3), (1,1)) \notin R$

$\therefore$ R is not symmetric

$((2,4), (3,3)) \in R$ and $((3,3), (1,3)) \in R$ but $((2,4), (1,3)) \notin R$

$\therefore$ R is not transitive


---

## Q65 · Sequences and Series · OK · PDF page 22

Let three real numbers a, b, c be in arithmetic progression and $a + 1, b, c + 3$ be in geometric progression. If $a \gt 10$ and the arithmetic mean of a, b and c is 8, then the cube of the geometric mean of a, b and c is

- **(A)** 120 ✅
- **(B)** 312
- **(C)** 316
- **(D)** 128

**Answer:** A

**Solution:**

$2b = a + c,\ b^2 = (a + 1)(c + 3)$

$\dfrac{a + b + c}{3} = 8 \rightarrow b = 8,\ a + c = 16$

$64 = (a + 1)(19 - a) = 19 + 18a - a^2$

$a^2 - 18a - 45 = 0 \rightarrow (a - 15)(a + 3) = 0,\ (a \gt 10)$

$a = 15,\ c = 1,\ b = 8$

$\left((abc)^{1/3}\right)^3 = abc = 120$


---

## Q66 · Matrices · OK · PDF page 22

Let $A = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$ and $B = I + \operatorname{adj}(A) + (\operatorname{adj} A)^2 + \ldots + (\operatorname{adj} A)^{10}$. Then, the sum of all the elements of the matrix B is :

- **(A)** $-110$
- **(B)** 22
- **(C)** $-88$ ✅
- **(D)** $-124$

**Answer:** C

**Solution:**

$\operatorname{Adj}(A) = \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix}$

$(\operatorname{Adj} A)^2 = \begin{bmatrix} 1 & -4 \\ 0 & 1 \end{bmatrix}$

$(\operatorname{Adj} A)^{10} = \begin{bmatrix} 1 & -20 \\ 0 & 1 \end{bmatrix}$

$B = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} + \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix} + \begin{bmatrix} 1 & -4 \\ 0 & 1 \end{bmatrix} + \ldots + \begin{bmatrix} 1 & -20 \\ 0 & 1 \end{bmatrix}$

$B = \begin{bmatrix} 11 & -110 \\ 0 & 11 \end{bmatrix} \Rightarrow$ sum of elements of $B = -88$


---

## Q67 · Sequences and Series · OK · PDF page 22

The value of $\dfrac{1 \times 2^2 + 2 \times 3^2 + \ldots + 100 \times (101)^2}{1^2 \times 2 + 2^2 \times 3 + \ldots + 100^2 \times 101}$ is

- **(A)** $\dfrac{306}{305}$
- **(B)** $\dfrac{305}{301}$ ✅
- **(C)** $\dfrac{32}{31}$
- **(D)** $\dfrac{31}{30}$

**Answer:** B

**Solution:**

$\dfrac{1 \times 2^2 + 2 \times 3^2 + \ldots + 100 \times (101)^2}{1^2 \times 2 + 2^2 \times 3 + \ldots + 100^2 \times 101} = \dfrac{\sum_{r=1}^{100} r(r+1)^2}{\sum_{r=1}^{100} r^2(r+1)}$

$\dfrac{\sum_{r=1}^{100} (r^3 + 2r^2 + r)}{\sum_{r=1}^{100} (r^3 + r^2)} = \dfrac{\left(\dfrac{n(n+1)}{2}\right)^2 + \dfrac{2\, n(n+1)(2n+1)}{6} + \dfrac{n(n+1)}{2}}{\left(\dfrac{n(n+1)}{2}\right)^2 + \dfrac{n(n+1)(2n+1)}{6}}$

$= \dfrac{\dfrac{n(n+1)}{2}\left[\dfrac{n(n+1)}{2} + \dfrac{2}{3}(2n+1) + 1\right]}{\dfrac{n(n+1)}{2}\left[\dfrac{n(n+1)}{2} + \dfrac{(2n+1)}{3}\right]}$; Put $n = 100$

$= \dfrac{\dfrac{(100)(101)}{2} + \dfrac{2}{3}(201) + 1}{\dfrac{100 \times 101}{2} + \dfrac{201}{3}} = \dfrac{5185}{5117} = \dfrac{305}{301}$


---

## Q68 · Limits and Derivatives · OK · PDF page 23

Let $f(x) = \displaystyle\int_0^x (t + \sin(1 - e^t))\,dt,\ x \in \mathbf{R}$. Then $\lim_{x \to 0} \dfrac{f(x)}{x^3}$ is equal to

- **(A)** $\dfrac{1}{6}$
- **(B)** $-\dfrac{1}{6}$ ✅
- **(C)** $-\dfrac{2}{3}$
- **(D)** $\dfrac{2}{3}$

**Answer:** B

**Solution:**

$\lim_{x \to 0} \dfrac{f(x)}{x^3}$

Using L Hopital Rule.

$\lim_{x \to 0} \dfrac{f'(x)}{3x^2} = \lim_{x \to 0} \dfrac{x + \sin(1 - e^x)}{3x^2}$ (Again L Hopital)

$\lim_{x \to 0} \dfrac{1 + \cos(1 - e^x)(-e^x)}{6x}$

Using L.H. Rule

$= \lim_{x \to 0} \dfrac{-[\sin(1 - e^x)(-e^x) \cdot e^x + \cos(1 - e^x) \cdot e^x]}{6} = -\dfrac{1}{6}$


---

## Q69 · Application of Integrals · OK · PDF page 23

The area (in sq. units) of the region described by $\{(x, y) : y^2 \le 2x, \text{ and } y \ge 4x - 1\}$ is

- **(A)** $\dfrac{11}{32}$
- **(B)** $\dfrac{8}{9}$
- **(C)** $\dfrac{11}{12}$
- **(D)** $\dfrac{9}{32}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-04-04-s2-mat-q69/1.png" alt="Parabola y squared = 2x opening to the right with the line y = 4x - 1 cutting it at P (top, y = 1) and Q; the region between the parabola and the line, between y = -1/2 and y = 1, is shaded">

Shaded area $= \displaystyle\int_{-1/2}^{1} (x_{\text{Right}} - x_{\text{Left}})\,dy$

$y^2 = 2x$ and $y = 4x - 1$: solve, $y = 1,\ y = -\dfrac{1}{2}$

Shaded area $= \displaystyle\int_{-1/2}^{1} \left(\dfrac{y + 1}{4} - \dfrac{y^2}{2}\right) dy$

$\left[\dfrac{1}{4}\left(\dfrac{y^2}{2} + y\right) - \dfrac{y^3}{6}\right]_{-1/2}^{1} = \dfrac{9}{32}$


---

## Q70 · Complex Numbers and Quadratic Equations · OK · PDF page 24

The area (in sq. units) of the region $S = \{z \in \mathbf{C} : |z - 1| \le 2;\ (z + \bar{z}) + i(z - \bar{z}) \le 2,\ \operatorname{Im}(z) \ge 0\}$ is

- **(A)** $\dfrac{7\pi}{3}$
- **(B)** $\dfrac{3\pi}{2}$ ✅
- **(C)** $\dfrac{17\pi}{8}$
- **(D)** $\dfrac{7\pi}{4}$

**Answer:** B

**Solution:**

Put $z = x + iy$

$|z - 1| \le 2 \Rightarrow (x - 1)^2 + y^2 \le 4$ ...(1)

$(z + \bar{z}) + i(z - \bar{z}) \le 2 \Rightarrow 2x + i(2iy) \le 2$

$\Rightarrow x - y \le 1$ ...(2)

$\operatorname{Im}(z) \ge 0 \Rightarrow y \ge 0$ ...(3)

<img src="images/jeemain-2024-04-04-s2-mat-q70/1.png" alt="Circle centred at (1, 0) with radius 2 cutting the x-axis at (-3, 0) and (5, 0); the line x - y = 1 passes through (1, 0) at angle pi/4 to the x-axis; the part of the upper half of the circle above the line is shaded">

Required area = Area of semi-circle – area of sector A

$\dfrac{1}{2}\pi(2)^2 - \dfrac{\pi}{2} = \dfrac{3\pi}{2}$


---

## Q71 · Integrals · OK · PDF page 25

If the value of the integral $\displaystyle\int_{-1}^{1} \dfrac{\cos\alpha x}{1 + 3^x}\,dx$ is $\dfrac{2}{\pi}$. Then, a value of $\alpha$ is

- **(A)** $\dfrac{\pi}{6}$
- **(B)** $\dfrac{\pi}{2}$ ✅
- **(C)** $\dfrac{\pi}{3}$
- **(D)** $\dfrac{\pi}{4}$

**Answer:** B

**Solution:**

Let $I = \displaystyle\int_{-1}^{+1} \dfrac{\cos\alpha x}{1 + 3^x}\,dx$ ...(i)

$I = \displaystyle\int_{-1}^{+1} \dfrac{\cos\alpha x}{1 + 3^{-x}}\,dx$ (using $\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx$) ...(ii)

Add (i) and (ii)

$2I = \displaystyle\int_{-1}^{+1} \cos(\alpha x)\,dx = 2\int_0^1 \cos(\alpha x)\,dx$

$I = \dfrac{\sin\alpha}{\alpha} = \dfrac{2}{\pi}$ (given)

$\therefore \alpha = \dfrac{\pi}{2}$


---

## Q72 · Application of Derivatives · OK · PDF page 25

Let $f(x) = 3\sqrt{x - 2} + \sqrt{4 - x}$ be a real valued function. If $\alpha$ and $\beta$ are respectively the minimum and the maximum values of f, then $\alpha^2 + 2\beta^2$ is equal to

- **(A)** 44
- **(B)** 42 ✅
- **(C)** 24
- **(D)** 38

**Answer:** B

**Solution:**

$f(x) = 3\sqrt{x - 2} + \sqrt{4 - x}$

$x - 2 \ge 0$ & $4 - x \ge 0$

$\therefore x \in [2, 4]$

Let $x = 2\sin^2\theta + 4\cos^2\theta$

$\therefore f(x) = 3\sqrt{2}\,|\cos\theta| + \sqrt{2}\,|\sin\theta|$

$\therefore \sqrt{2} \le 3\sqrt{2}\,|\cos\theta| + \sqrt{2}\,|\sin\theta| \le \sqrt{9 \times 2 + 2}$

$\sqrt{2} \le 3\sqrt{2}\,|\cos\theta| + \sqrt{2}\,|\sin\theta| \le \sqrt{20}$

$\therefore \alpha = \sqrt{2}$, $\beta = \sqrt{20}$

$\alpha^2 + 2\beta^2 = 2 + 40 = 42$


---

## Q73 · Binomial Theorem · OK · PDF page 25

If the coefficients of $x^4$, $x^5$ and $x^6$ in the expansion of $(1 + x)^n$ are in the arithmetic progression, then the maximum value of n is :

- **(A)** 14 ✅
- **(B)** 21
- **(C)** 28
- **(D)** 7

**Answer:** A

**Solution:**

Coeff. of $x^4 = {}^nC_4$

Coeff. of $x^5 = {}^nC_5$

Coeff. of $x^6 = {}^nC_6$

${}^nC_4, {}^nC_5, {}^nC_6$ .... AP

$2 \cdot {}^nC_5 = {}^nC_4 + {}^nC_6$

$2 = \dfrac{{}^nC_4}{{}^nC_5} + \dfrac{{}^nC_6}{{}^nC_5}$  $\left\{\dfrac{{}^nC_r}{{}^nC_{r-1}} = \dfrac{n - r + 1}{r}\right\}$

$2 = \dfrac{5}{n - 4} + \dfrac{n - 5}{6}$

$12(n - 4) = 30 + n^2 - 9n + 20$

$n^2 - 21n + 98 = 0$

$(n - 14)(n - 7) = 0$

$n_{\max} = 14$, $n_{\min} = 7$


---

## Q74 · Conic Sections · OK · PDF page 26

Consider a hyperbola H having centre at the origin and foci on the x-axis. Let $C_1$ be the circle touching the hyperbola H and having the centre at the origin. Let $C_2$ be the circle touching the hyperbola H at its vertex and having the centre at one of its foci. If areas (in sq. units) of $C_1$ and $C_2$ are $36\pi$ and $4\pi$, respectively, then the length (in units) of latus rectum of H is

- **(A)** $\dfrac{28}{3}$ ✅
- **(B)** $\dfrac{14}{3}$
- **(C)** $\dfrac{10}{3}$
- **(D)** $\dfrac{11}{3}$

**Answer:** A

**Solution:**

Let $H : \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$  $(b^2 = a^2(e^2 - 1))$

$\therefore$ eq$^n$ of $C_1 = x^2 + y^2 = a^2$

Ar. $= 36\pi$

$\pi a^2 = 36\pi$

$a = 6$

Now radius of $C_2$ can be $a(e - 1)$ or $a(e + 1)$

for $r = a(e - 1)$: Ar. $= 4\pi$, $\pi a^2(e - 1)^2 = 4\pi$, $36\pi(e - 1)^2 = 4\pi$, $e - 1 = \dfrac{1}{3}$, $e = \dfrac{4}{3}$

for $r = a(e + 1)$: Ar. $= 4\pi$, $\pi r^2 = 4\pi$, $a^2(e + 1)^2 = 4$, $36(e + 1)^2 = 4$, $e + 1 = \dfrac{1}{3}$, $e = -\dfrac{2}{3}$ Not possible

$\therefore b^2 = 36\left(\dfrac{16}{9} - 1\right) = 28$

$\therefore LR = \dfrac{2b^2}{a} = \dfrac{2 \times 28}{6} = \dfrac{28}{3}$


---

## Q75 · Probability · OK · PDF page 26

If the mean of the following probability distribution of a random variable X;

<table><tr><td>X</td><td>0</td><td>2</td><td>4</td><td>6</td><td>8</td></tr><tr><td>P(X)</td><td>$a$</td><td>$2a$</td><td>$a + b$</td><td>$2b$</td><td>$3b$</td></tr></table>

is $\dfrac{46}{9}$, then the variance of the distribution is

- **(A)** $\dfrac{581}{81}$
- **(B)** $\dfrac{566}{81}$ ✅
- **(C)** $\dfrac{173}{27}$
- **(D)** $\dfrac{151}{27}$

**Answer:** B

**Solution:**

$\sum P_i = 1$

$a + 2a + a + b + 2b + 3b = 1$

$4a + 6b = 1$ ....(I)

$E(x) = \text{mean} = \dfrac{46}{9}$

$\sum P_i X_i = \dfrac{46}{9} \Rightarrow 4a + 4a + 4b + 12b + 24b = \dfrac{46}{9}$

$8a + 40b = \dfrac{46}{9}$

$4a + 20b = \dfrac{23}{9}$ ....(II)

Subtract (I) from (II) we get

$b = \dfrac{1}{9}$ & $a = \dfrac{1}{12}$

Variance $= E(x_i^2) - E(x_i)^2$

$E(x_i^2) = 0^2 \times a + 2^2 \times 2a + 4^2(a + b) + 6^2(2b) + 8^2(3b) = 24a + 280b$

Put $a = \dfrac{1}{12}$, $b = \dfrac{1}{9}$

$E(x_i^2) = 2 + \dfrac{280}{9} = \dfrac{298}{9}$

$\therefore \sigma^2 = E(x_i^2) - E(x_i)^2$

$= \dfrac{298}{9} - \left(\dfrac{46}{9}\right)^2$

$\sigma^2 = \dfrac{298}{9} - \dfrac{2116}{81} = \dfrac{566}{81}$


---

## Q76 · Conic Sections · OK · PDF page 27

Let PQ be a chord of the parabola $y^2 = 12x$ and the midpoint of PQ be at $(4, 1)$. Then, which of the following point lies on the line passing through the points P and Q ?

- **(A)** $(3, -3)$
- **(B)** $\left(\dfrac{3}{2}, -16\right)$
- **(C)** $(2, -9)$
- **(D)** $\left(\dfrac{1}{2}, -20\right)$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-04-04-s2-mat-q76/1.png" alt="Parabola opening to the right with vertex at the origin and a chord PQ whose midpoint is the point (4, 1); P is above and Q below the x-axis">

$T = S_1$

$y - 6(x + 4) = 1 - 48$

$6x - y = 23$

Option-4 $\left(\dfrac{1}{2}, -20\right)$ will satisfy


---

## Q77 · Inverse Trigonometric Functions · OK · PDF page 28

Given the inverse trigonometric function assumes principal values only. Let x, y be any two real numbers in $[-1, 1]$ such that $\cos^{-1}x - \sin^{-1}y = \alpha,\ \dfrac{-\pi}{2} \le \alpha \le \pi$. Then, the minimum value of $x^2 + y^2 + 2xy\sin\alpha$ is

- **(A)** $-1$
- **(B)** 0 ✅
- **(C)** $\dfrac{-1}{2}$
- **(D)** $\dfrac{1}{2}$

**Answer:** B

**Solution:**

$\cos^{-1}x - \left(\dfrac{\pi}{2} - \cos^{-1}y\right) = \alpha$

$\cos^{-1}x + \cos^{-1}y = \dfrac{\pi}{2} + \alpha$

$\alpha \in \left[-\dfrac{\pi}{2}, \pi\right],\ \dfrac{\pi}{2} + \alpha \in \left[0, \dfrac{3\pi}{2}\right]$

$\cos^{-1}\left(xy - \sqrt{1 - x^2}\sqrt{1 - y^2}\right) = \dfrac{\pi}{2} + \alpha$

$xy - \sqrt{1 - x^2}\sqrt{1 - y^2} = -\sin\alpha$

$(xy + \sin\alpha)^2 = (1 - x^2)(1 - y^2)$

$x^2y^2 + 2xy\sin\alpha + \sin^2\alpha = 1 - x^2 - y^2 + x^2y^2$

$x^2 + y^2 + 2xy\sin\alpha = 1 - \sin^2\alpha$

$x^2 + y^2 + 2xy\sin\alpha = \cos^2\alpha$

Min. value of $\cos^2\alpha = 0$

At $\alpha = \dfrac{\pi}{2}$

Option (2) is correct


---

## Q78 · Differential Equations · OK · PDF page 28

Let $y = y(x)$ be the solution of the differential equation $(x^2 + 4)^2\,dy + (2x^3y + 8xy - 2)\,dx = 0$. If $y(0) = 0$, then $y(2)$ is equal to

- **(A)** $\dfrac{\pi}{8}$
- **(B)** $\dfrac{\pi}{16}$
- **(C)** $2\pi$
- **(D)** $\dfrac{\pi}{32}$ ✅

**Answer:** D

**Solution:**

$\dfrac{dy}{dx} + y\left(\dfrac{2x^3 + 8x}{(x^2 + 4)^2}\right) = \dfrac{2}{(x^2 + 4)^2}$

$\dfrac{dy}{dx} + y\left(\dfrac{2x}{x^2 + 4}\right) = \dfrac{2}{(x^2 + 4)^2}$

$IF = e^{\int \frac{2x}{x^2 + 4}dx}$

$IF = x^2 + 4$

$y \times (x^2 + 4) = \displaystyle\int \dfrac{2}{(x^2 + 4)^2} \times (x^2 + 4)\,dx$

$y(x^2 + 4) = 2\displaystyle\int \dfrac{dx}{x^2 + 2^2}$

$y(x^2 + 4) = \dfrac{2}{2}\tan^{-1}\left(\dfrac{x}{2}\right) + c$

$0 = 0 + c \Rightarrow c = 0$

$y(x^2 + 4) = \tan^{-1}\left(\dfrac{x}{2}\right)$

$y$ at $x = 2$

$y(4 + 4) = \tan^{-1}(1)$

$y(2) = \dfrac{\pi}{32}$

Option (4) is correct


---

## Q79 · Vector Algebra · OK · PDF page 29

Let $\vec{a} = \hat{i} + \hat{j} + \hat{k}$, $\vec{b} = 2\hat{i} + 4\hat{j} - 5\hat{k}$ and $\vec{c} = x\hat{i} + 2\hat{j} + 3\hat{k}$, $x \in \mathbf{R}$. If $\vec{d}$ is the unit vector in the direction of $\vec{b} + \vec{c}$ such that $\vec{a} \cdot \vec{d} = 1$, then $(\vec{a} \times \vec{b}) \cdot \vec{c}$ is equal to

- **(A)** 9
- **(B)** 6
- **(C)** 3
- **(D)** 11 ✅

**Answer:** D

**Solution:**

$\vec{d} = \lambda(\vec{b} + \vec{c})$

$\vec{a} \cdot \vec{d} = \lambda(\vec{b} \cdot \vec{a} + \vec{c} \cdot \vec{a})$

$1 = \lambda(1 + x + 5)$

$1 = \lambda(x + 6)$ ....(1)

$|\vec{d}| = 1$,  $\dfrac{1}{\lambda} = x + 6$

$|\lambda(\vec{b} + \vec{c})| = 1$

$|\lambda((x + 2)\hat{i} + 6\hat{j} - 2\hat{k})| = 1$

$\lambda^2((x + 2)^2 + 6^2 + 2^2) = 1$

$x^2 + 4x + 4 + 36 + 4 = (x + 6)^2$

$x^2 + 4x + 44 = x^2 + 12x + 36$

$8x = 8,\ x = 1$

$(\vec{a} \times \vec{b}) \cdot \vec{c} = \begin{vmatrix} 1 & 1 & 1 \\ 2 & 4 & -5 \\ x & 2 & 3 \end{vmatrix} = \begin{vmatrix} 0 & 0 & 1 \\ -2 & 9 & -5 \\ x - 2 & -1 & 3 \end{vmatrix} = 2 - 9(x - 2)$

$= 20 - 9x$

at $x = 1$: $20 - 9 = 11$

Option 4 is correct


---

## Q80 · Three Dimensional Geometry · OK · PDF page 29

Let P the point of intersection of the lines $\dfrac{x - 2}{1} = \dfrac{y - 4}{5} = \dfrac{z - 2}{1}$ and $\dfrac{x - 3}{2} = \dfrac{y - 2}{3} = \dfrac{z - 3}{2}$. Then, the shortest distance of P from the line $4x = 2y = z$ is

- **(A)** $\dfrac{5\sqrt{14}}{7}$
- **(B)** $\dfrac{\sqrt{14}}{7}$
- **(C)** $\dfrac{3\sqrt{14}}{7}$ ✅
- **(D)** $\dfrac{6\sqrt{14}}{7}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2024-04-04-s2-mat-q80/1.png" alt="Two lines L1 and L2 intersecting at P, and a third line L3 with point Q on it; PQ is drawn perpendicular to L3">

$L_1 \equiv \dfrac{x - 2}{1} = \dfrac{y - 4}{5} = \dfrac{z - 2}{1} = \lambda$

$P(\lambda + 2, 5\lambda + 4, \lambda + 2)$

$L_2 \equiv \dfrac{x - 3}{2} = \dfrac{y - 2}{3} = \dfrac{z - 3}{2}$

$P(2\mu + 3, 3\mu + 2, 2\mu + 3)$

$\lambda + 2 = 2\mu + 3$,  $3\mu + 2 = 5\lambda + 4$

$\lambda = 2\mu + 1$,  $3\mu = 5\lambda + 2$

$3\mu = 5(2\mu + 1) + 2$

$3\mu = 10\mu + 7$

$\mu = -1$  $\lambda = -1$

Both satisfies (P)

$P(1, -1, 1)$

$L_3 \equiv \dfrac{x}{1/4} = \dfrac{y}{1/2} = \dfrac{z}{1}$

$L_3 = \dfrac{x}{1} = \dfrac{y}{2} = \dfrac{z}{4} = k$

Coordinates of $Q(k, 2k, 4k)$

DR's of $PQ = \langle k - 1, 2k + 1, 4k - 1 \rangle$

$PQ \perp$ to $L_3$

$(k - 1) + 2(2k + 1) + 4(4k - 1) = 0$

$k - 1 + 4k + 2 + 16k - 4 = 0$

$k = \dfrac{1}{7}$

$Q\left(\dfrac{1}{7}, \dfrac{2}{7}, \dfrac{4}{7}\right)$

$PQ = \sqrt{\left(1 - \dfrac{1}{7}\right)^2 + \left(-1 - \dfrac{2}{7}\right)^2 + \left(1 - \dfrac{4}{7}\right)^2}$

$= \sqrt{\dfrac{36}{49} + \dfrac{81}{49} + \dfrac{9}{49}} = \dfrac{\sqrt{126}}{7}$

$PQ = \dfrac{3\sqrt{14}}{7}$

Option-3 will satisfy


---

## Q81 · Trigonometric Functions · OK · PDF page 30

Let $S = \{\sin^2 2\theta : (\sin^4\theta + \cos^4\theta)x^2 + (\sin 2\theta)x + (\sin^6\theta + \cos^6\theta) = 0 \text{ has real roots}\}$. If $\alpha$ and $\beta$ be the smallest and largest elements of the set S, respectively, then $3\left((\alpha - 2)^2 + (\beta - 1)^2\right)$ equals.....


**Answer:** 4 (± 0)

**Solution:**

$D \equiv (\sin 2\theta)^2 - 4\left(1 - \dfrac{\sin^2 2\theta}{2}\right)\left(1 - \dfrac{3}{4}\sin^2 2\theta\right)$

$= (\sin 2\theta)^2 - 4\left(1 - \dfrac{5}{4}\sin^2 2\theta + \dfrac{3}{8}\sin^4 2\theta\right)$

$D = -\dfrac{3}{2}\sin^4 2\theta + 6\sin^2 2\theta - 4 \ge 0$

$3\sin^4 2\theta - 12\sin^2 2\theta + 8 \le 0$

$\sin^2 2\theta = \dfrac{12 \pm \sqrt{12^2 - 12 \cdot 8}}{6} = \dfrac{12 \pm 4\sqrt{3}}{6} = \dfrac{6 \pm 2\sqrt{3}}{3}$

$\sin^2 2\theta = 2 \pm \dfrac{2}{\sqrt{3}}$, but $\sin^2 2\theta \in [0, 1]$

$\therefore \alpha = 2 - \dfrac{2}{\sqrt{3}},\ \beta = 1 \rightarrow (\alpha - 2)^2 = \dfrac{4}{3},\ (\beta - 1)^2 = 0$

$3(\alpha - 2)^2 + (\beta - 1)^2 = 4$


---

## Q82 · Integrals · OK · PDF page 31

If $\displaystyle\int \operatorname{cosec}^5 x\,dx = \alpha\cot x \operatorname{cosec} x\left(\operatorname{cosec}^2 x + \dfrac{3}{2}\right) + \beta\log_e\left|\tan\dfrac{x}{2}\right| + C$ where $\alpha, \beta \in \mathbf{R}$ and C is constant of integration, then the value of $8(\alpha + \beta)$ equals .....


**Answer:** 1 (± 0)

**Solution:**

$\displaystyle\int \operatorname{cosec}^3 x \cdot \operatorname{cosec}^2 x\,dx = I$

By applying integration by parts

$I = -\cot x \operatorname{cosec}^3 x + \displaystyle\int \cot x(-3\operatorname{cosec}^2 x \cot x \operatorname{cosec} x)\,dx$

$I = -\cot x \operatorname{cosec}^3 x - 3\displaystyle\int \operatorname{cosec}^3 x(\operatorname{cosec}^2 x - 1)\,dx$

$I = -\cot x \operatorname{cosec}^3 x - 3I + 3\displaystyle\int \operatorname{cosec}^3 x\,dx$

Let

$I_1 = \displaystyle\int \operatorname{cosec}^3 x\,dx = -\operatorname{cosec} x \cot x - \displaystyle\int \cot^2 x \operatorname{cosec} x\,dx$

$I_1 = -\operatorname{cosec} x \cot x - \displaystyle\int (\operatorname{cosec}^2 x - 1)\operatorname{cosec} x\,dx$

$2I_1 = -\operatorname{cosec} x \cot x + \ln\left|\tan\dfrac{x}{2}\right|$

$I_1 = -\dfrac{1}{2}\operatorname{cosec} x \cot x + \dfrac{1}{2}\ln\left|\tan\dfrac{x}{2}\right|$

$4I = -\cot x \operatorname{cosec}^3 x - \dfrac{3}{2}\operatorname{cosec} x \cot x + \dfrac{3}{2}\ln\left|\tan\dfrac{x}{2}\right| + 4c$

$I = -\dfrac{1}{4}\operatorname{cosec} x \cot x\left(\operatorname{cosec}^2 x + \dfrac{3}{2}\right) + \dfrac{3}{8}\ln\left|\tan\dfrac{x}{2}\right| + c$

$\therefore \alpha = \dfrac{-1}{4},\ \beta = \dfrac{3}{8} \rightarrow 8(\alpha + \beta) = 1$


---

## Q83 · Application of Derivatives · OK · PDF page 32

Let $f : \mathbf{R} \to \mathbf{R}$ be a thrice differentiable function such that $f(0) = 0$, $f(1) = 1$, $f(2) = -1$, $f(3) = 2$ and $f(4) = -2$. Then, the minimum number of zeros of $(3f'f'' + ff''')(x)$ is .....


**Answer:** 5 (± 0)

**Solution:**

$(3f'f'' + ff''')(x) = ((ff'' + (f')^2)(x))'$

$(ff'' + (f')^2)(x) = ((ff')(x))'$

$\therefore (3f'f'' + ff''')(x) = (f(x) \cdot f'(x))''$

<img src="images/jeemain-2024-04-04-s2-mat-q83/1.png" alt="Sketch of a curve through the origin and the points of f at x = 1, 2, 3, 4: rising to a peak near x = 1, dipping below the axis near x = 2, rising to a peak near x = 3, then falling below the axis at x = 4">

min. roots of $f(x) \to 4$

$\therefore$ min. roots of $f'(x) \to 3$

$\therefore$ min. roots of $(f(x) \cdot f'(x)) \to 7$

$\therefore$ min. roots of $(f(x) \cdot f'(x))'' \to 5$


---

## Q84 · Relations and Functions · OK · PDF page 32

Consider the function $f : \mathbf{R} \to \mathbf{R}$ defined by $f(x) = \dfrac{2x}{\sqrt{1 + 9x^2}}$. If the composition of f, $(\underbrace{f \circ f \circ f \circ \ldots \circ f}_{10\text{ times}})(x) = \dfrac{2^{10}x}{\sqrt{1 + 9\alpha x^2}}$, then the value of $\sqrt{3\alpha + 1}$ is equal to .....


**Answer:** 1024 (± 0)

**Solution:**

$f(f(x)) = \dfrac{2f(x)}{\sqrt{1 + 9f^2(x)}} = \dfrac{4x}{\sqrt{1 + 9x^2 + 9 \cdot 2^2 x^2}}$

$f(f(f(x))) = \dfrac{2^3 x / \sqrt{1 + 9x^2}}{\sqrt{1 + 9(1 + 2^2)\dfrac{2^2x^2}{1 + 9x^2}}} = \dfrac{2^3 x}{\sqrt{1 + 9x^2(1 + 2^2 + 2^4)}}$

$\therefore$ By observation

$\alpha = 1 + 2^2 + 2^4 + \ldots + 2^{18} = 1\left(\dfrac{(2^2)^{10} - 1}{2^2 - 1}\right) = \dfrac{2^{20} - 1}{3}$

$3\alpha + 1 = 2^{20} \rightarrow \sqrt{3\alpha + 1} = 2^{10} = 1024$


---

## Q85 · Matrices · OK · PDF page 32

Let A be a $2 \times 2$ symmetric matrix such that $A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 7 \end{bmatrix}$ and the determinant of A be 1. If $A^{-1} = \alpha A + \beta I$, where I is an identity matrix of order $2 \times 2$, then $\alpha + \beta$ equals .....


**Answer:** 5 (± 0)

**Solution:**

Let $A = \begin{bmatrix} a & b \\ b & d \end{bmatrix}$

$\begin{bmatrix} a & b \\ b & d \end{bmatrix}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 7 \end{bmatrix}$,  $ad - b^2 = 1$

$a + b = 3,\ b + d = 7,\ (3 - b)(7 - b) - b^2 = 1$

$21 - 10b = 1 \rightarrow b = 2,\ a = 1,\ d = 5$

$A = \begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix},\ A^{-1} = \begin{bmatrix} 5 & -2 \\ -2 & 1 \end{bmatrix}$

$A^{-1} = \alpha A + \beta I$

$\begin{bmatrix} 5 & -2 \\ -2 & 1 \end{bmatrix} = \begin{bmatrix} \alpha + \beta & 2\alpha \\ 2\alpha & 5\alpha + \beta \end{bmatrix}$

$\alpha = -1,\ \beta = 6 \rightarrow \alpha + \beta = 5$


---

## Q86 · Permutations and Combinations · OK · PDF page 33

There are 4 men and 5 women in Group A, and 5 men and 4 women in Group B. If 4 persons are selected from each group, then the number of ways of selecting 4 men and 4 women is .....


**Answer:** 5626 (± 0)

**Solution:**

From Group A, From Group B, Ways of selection:

4M, 4W: ${}^4C_4\,{}^4C_4 = 1$

3M 1W, 1M 3W: ${}^4C_3\,{}^5C_1\,{}^5C_1\,{}^4C_3 = 400$

2M 2W, 2M 2W: ${}^4C_2\,{}^5C_2\,{}^5C_2\,{}^4C_2 = 3600$

1M 3W, 3M 1W: ${}^4C_1\,{}^5C_3\,{}^5C_3\,{}^4C_1 = 1600$

4W, 4M: ${}^5C_4\,{}^5C_4 = 25$

Total = 5626


---

## Q87 · Probability · OK · PDF page 33

In a tournament, a team plays 10 matches with probabilities of winning and losing each match as $\dfrac{1}{3}$ and $\dfrac{2}{3}$ respectively. Let x be the number of matches that the team wins, and y be the number of matches that team loses. If the probability $P(|x - y| \le 2)$ is p, then $3^9 p$ equals......


**Answer:** 8288 (± 0)

**Solution:**

$P(W) = \dfrac{1}{3}$   $P(L) = \dfrac{2}{3}$

x = number of matches that team wins

y = number of matches that team loses

$|x - y| \le 2$ and $x + y = 10$

$|x - y| = 0, 1, 2$   $x, y \in N$

Case-I : $|x - y| = 0 \Rightarrow x = y$

$\because x + y = 10 \Rightarrow x = 5 = y$

$P(|x - y| = 0) = {}^{10}C_5\left(\dfrac{1}{3}\right)^5\left(\dfrac{2}{3}\right)^5$

Case-II : $|x - y| = 1 \Rightarrow x - y = \pm 1$

$x = y + 1$: $\because x + y = 10$, $2y = 9$, not possible

$x = y - 1$: $\because x + y = 10$, $2y = 11$, not possible

Case-III : $|x - y| = 2 \Rightarrow x - y = \pm 2$

$x - y = 2$: $\because x + y = 10$, $x = 6, y = 4$

$x - y = -2$: $\because x + y = 10$, $x = 4, y = 6$

$P(|x - y| = 2) = {}^{10}C_6\left(\dfrac{1}{3}\right)^6\left(\dfrac{2}{3}\right)^4 + {}^{10}C_4\left(\dfrac{1}{3}\right)^4\left(\dfrac{2}{3}\right)^6$

$p = {}^{10}C_5\dfrac{2^5}{3^{10}} + {}^{10}C_6\dfrac{2^4}{3^{10}} + {}^{10}C_4\dfrac{2^6}{3^{10}}$

$3^9 p = \dfrac{1}{3}\left({}^{10}C_5\,2^5 + {}^{10}C_6\,2^4 + {}^{10}C_4\,2^6\right)$

$= 8288$


---

## Q88 · Straight Lines · OK · PDF page 34

Consider a triangle ABC having the vertices $A(1, 2)$, $B(\alpha, \beta)$ and $C(\gamma, \delta)$ and angles $\angle ABC = \dfrac{\pi}{6}$ and $\angle BAC = \dfrac{2\pi}{3}$. If the points B and C lie on the line $y = x + 4$, then $\alpha^2 + \gamma^2$ is equal to .....


**Answer:** 14 (± 0)

**Solution:**

<img src="images/jeemain-2024-04-04-s2-mat-q88/1.png" alt="Triangle ABC with A(1, 2) and B(alpha, beta) on a horizontal base and C(gamma, delta) above A; angle at A is 2 pi/3, angles at B and C are pi/6, and the side BC lies on the line y = x + 4 with slope 1">

Equation of line passes through point $A(1, 2)$ which makes angle $\dfrac{\pi}{6}$ from $y = x + 4$ is

$y - 2 = \dfrac{1 \pm \tan\frac{\pi}{6}}{1 \mp \tan\frac{\pi}{6}}(x - 1)$

$y - 2 = \dfrac{\sqrt{3} \pm 1}{\sqrt{3} \mp 1}(x - 1)$

$\oplus$: $y - 2 = (2 + \sqrt{3})(x - 1)$; solve with $y = x + 4$: $x + 2 = (2 + \sqrt{3})x - 2 - \sqrt{3}$, $x = \dfrac{4 + \sqrt{3}}{1 + \sqrt{3}}$

$\ominus$: $y - 2 = (2 - \sqrt{3})(x - 1)$; solve with $y = x + 4$: $x + 2 = (2 - \sqrt{3})x - 2 + \sqrt{3}$, $x = \dfrac{4 - \sqrt{3}}{1 - \sqrt{3}}$

$\alpha^2 + \gamma^2 = \left(\dfrac{4 + \sqrt{3}}{1 + \sqrt{3}}\right)^2 + \left(\dfrac{4 - \sqrt{3}}{1 - \sqrt{3}}\right)^2$

$\alpha^2 + \gamma^2 = 14$


---

## Q89 · Three Dimensional Geometry · OK · PDF page 34

Consider a line L passing through the points $P(1, 2, 1)$ and $Q(2, 1, -1)$. If the mirror image of the point $A(2, 2, 2)$ in the line L is $(\alpha, \beta, \gamma)$, then $\alpha + \beta + 6\gamma$ is equal to .....


**Answer:** 6 (± 0)

**Solution:**

<img src="images/jeemain-2024-04-04-s2-mat-q89/1.png" alt="Line L through P(1, 2, 1) and Q(2, 1, -1); the segment from A(2, 2, 2) to its mirror image B(alpha, beta, gamma) crosses L at right angles at point C, its midpoint">

DR's of Line $L \equiv -1 : 1 : 2$

DR's of $AB \equiv \alpha - 2 : \beta - 2 : \gamma - 2$

$AB \perp L \Rightarrow 2 - \alpha + \beta - 2 + 2\gamma - 4 = 0$

$2\gamma + \beta - \alpha = 4$ ...(1)

Let C is mid-point of AB

$C\left(\dfrac{\alpha + 2}{2}, \dfrac{\beta + 2}{2}, \dfrac{\gamma + 2}{2}\right)$

DR's of $PC = \dfrac{\alpha}{2} : \dfrac{\beta - 2}{2} : \dfrac{\gamma}{2}$

line $L \parallel PC \Rightarrow \dfrac{-\alpha}{2} = \dfrac{\beta - 2}{2} = \dfrac{\gamma}{2} = K$ (let)

$\alpha = -2K$

$\beta = 2K + 2$

$\gamma = 4K$

use in (1) $\Rightarrow K = \dfrac{1}{6}$

value of $\alpha + \beta + 6\gamma = 24K + 2 = 6$


---

## Q90 · Differential Equations · OK · PDF page 35

Let $y = y(x)$ be the solution of the differential equation $(x + y + 2)^2\,dx = dy$, $y(0) = -2$. Let the maximum and minimum values of the function $y = y(x)$ in $\left[0, \dfrac{\pi}{3}\right]$ be $\alpha$ and $\beta$, respectively. If $(3\alpha + \pi)^2 + \beta^2 = \gamma + \delta\sqrt{3}$, $\gamma, \delta \in \mathbf{Z}$, then $\gamma + \delta$ equals .....


**Answer:** 31 (± 0)

**Solution:**

$\dfrac{dy}{dx} = (x + y + 2)^2$ ...(1),  $y(0) = -2$

Let $x + y + 2 = v$

$1 + \dfrac{dy}{dx} = \dfrac{dv}{dx}$

from (1): $\dfrac{dv}{dx} = 1 + v^2$

$\displaystyle\int \dfrac{dv}{1 + v^2} = \int dx$

$\tan^{-1}(v) = x + C$

$\tan^{-1}(x + y + 2) = x + C$

at $x = 0,\ y = -2 \Rightarrow C = 0$

$\Rightarrow \tan^{-1}(x + y + 2) = x$

$y = \tan x - x - 2$

$f(x) = \tan x - x - 2,\ x \in \left[0, \dfrac{\pi}{3}\right]$

$f'(x) = \sec^2 x - 1 \gt 0 \Rightarrow f(x)\uparrow$

$f_{\min} = f(0) = -2 = \beta$

$f_{\max} = f\left(\dfrac{\pi}{3}\right) = \sqrt{3} - \dfrac{\pi}{3} - 2 = \alpha$

now $(3\alpha + \pi)^2 + \beta^2 = \gamma + \delta\sqrt{3}$

$\Rightarrow (3\alpha + \pi)^2 + \beta^2 = (3\sqrt{3} - 6)^2 + 4$

$\gamma + \delta\sqrt{3} = 67 - 36\sqrt{3}$

$\Rightarrow \gamma = 67$ and $\delta = -36 \Rightarrow \gamma + \delta = 31$
