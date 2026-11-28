# 5 Apr 2024 Shift 2 · Maths

30 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-04-05-s2/careerpoint_que_1733315949.pdf`


---

## Q61 · Continuity and Differentiability · OK · PDF page 21

Let $f : [-1, 2] \to \mathbf{R}$ be given by $f(x) = 2x^2 + x + [x^2] - [x]$, where $[t]$ denotes the greatest integer less than or equal to $t$. The number of points, where $f$ is not continuous, is :

- **(A)** 6
- **(B)** 3
- **(C)** 4 ✅
- **(D)** 5

**Answer:** C

**Solution:**

Doubtful points : $-1, 0, 1, \sqrt{2}, \sqrt{3}, 2$

at $x = \sqrt{2}, \sqrt{3}$

$f(x) = (2x^2 + x - [x]) + [x^2]$ = Discount (the part $2x^2 + x - [x]$ is continuous there)

at $x = -1$ :

RHL $\Rightarrow f(x) = 2 - 1 - (-1) + 0 = 2$, $f(-1) = 2 - 1 - (-1) + 1 = 3$ : Dis.

at $x = 2$ :

LHL $\Rightarrow f(x) = 8 + 2 - 1 + 3 = 12$, $f(2) = 8 + 2 - 2 + 4 = 12$ : cont.

at $x = 0$ :

LHL $\Rightarrow 0 + 0 - (-1) + 0 = 1$, $f(0) = 0$ : Dis.

at $x = 1$

LHL $\Rightarrow 2 + 1 - 0 + 0 = 3$, $f(1) = 3 - 1 + 1 = 3$, RHL $\Rightarrow 2 + 1 - 1 + 1 = 3$ : Cont.


---

## Q62 · Differential Equations · OK · PDF page 21

The differential equation of the family of circles passing the origin and having center at the line $y = x$ is :

- **(A)** $(x^2 - y^2 + 2xy)dx = (x^2 - y^2 + 2xy)dy$
- **(B)** $(x^2 + y^2 + 2xy)dx = (x^2 + y^2 - 2xy)dy$
- **(C)** $(x^2 - y^2 + 2xy)dx = (x^2 - y^2 - 2xy)dy$ ✅
- **(D)** $(x^2 + y^2 - 2xy)dx = (x^2 + y^2 + 2xy)dy$

**Answer:** C

**Solution:**

$C \equiv x^2 + y^2 + gx + gy = 0$ .....(1)

$2x + 2yy' + g + gy' = 0$

$g = -\left(\dfrac{2x + 2yy'}{1 + y'}\right)$

put in (1)

$x^2 + y^2 - \left(\dfrac{2x + 2yy'}{1 + y'}\right)(x + y) = 0$

$(x^2 - y^2 - 2xy)y' = x^2 - y^2 + 2xy$


---

## Q63 · Complex Numbers and Quadratic Equations · OK · PDF page 21

Let $S_1 = \{z \in C : |z| \le 5\}$, $S_2 = \{z \in C : \operatorname{Im}\left(\dfrac{z + 1 - \sqrt{3}i}{1 - \sqrt{3}i}\right) \ge 0\}$ and $S_3 = \{z \in C : \operatorname{Re}(z) \ge 0\}$. Then the area of region $S_1 \cap S_2 \cap S_3$ is

- **(A)** $\dfrac{125\pi}{6}$
- **(B)** $\dfrac{125\pi}{24}$
- **(C)** $\dfrac{125\pi}{4}$
- **(D)** $\dfrac{125\pi}{12}$ ✅

**Answer:** D

**Solution:**

$S_1 : x^2 + y^2 \le 25$ .....(1)

$S_2 : \operatorname{Im}$ of $\dfrac{z + (1 - \sqrt{3}i)}{(1 - \sqrt{3}i)} \ge 0$

$\operatorname{Im}$ of $\left(\dfrac{x + iy}{1 - \sqrt{3}i} + 1\right) \ge 0$

$\operatorname{Im}$ of $\left(\dfrac{(x + iy)(1 + \sqrt{3}i)}{4}\right) \ge 0$

$\Rightarrow \sqrt{3}x + y \ge 0$ ......(2)

$S_3 : x \ge 0$ ......(3)

Area $= \dfrac{5}{12}(\pi(5)^2)$

<img src="images/jeemain-2024-04-05-s2-mat-q63/1.png" alt="Circle centred at the origin; the line y = minus root 3 x passes through the centre at 60 degrees below the positive x-axis; the region to the right of the y-axis (x at least 0) lying above this line inside the circle is shaded">


---

## Q64 · Application of Integrals · OK · PDF page 22

The area enclosed between the curves $y = x|x|$ and $y = x - |x|$ is :

- **(A)** $\dfrac{8}{3}$
- **(B)** $\dfrac{2}{3}$
- **(C)** 1
- **(D)** $\dfrac{4}{3}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2024-04-05-s2-mat-q64/1.png" alt="Graph of y = x squared for x greater than 0 and y = minus x squared for x less than 0, with the line y = 2x for x less than 0 and y = 0 for x greater than 0; they meet at (0, 0) and (-2, -4), and the thin region between y = 2x and y = minus x squared for x from -2 to 0 is shaded">

$A = \displaystyle\int_{-2}^{0} (-x^2 - 2x)\,dx = \dfrac{4}{3}$


---

## Q65 · Permutations and Combinations · OK · PDF page 22

60 words can be made using all the letters of the word BHBJO, with or without meaning. If these words are written as in a dictionary, then the 50$^{\text{th}}$ word is :

- **(A)** OBBHJ
- **(B)** HBBJO
- **(C)** OBBJH ✅
- **(D)** JBBOH

**Answer:** C

**Solution:**

B B H J O

B $\_\_\_\_\_$ $4! = 24$

H $\_\_\_\_\_$ $\dfrac{4!}{2!} = 12$

J $\_\_\_\_\_$ $\dfrac{4!}{2!} = 12$

O B B H J

O B B J H $\rightarrow 50^{\text{th}}$ rank


---

## Q66 · Vector Algebra · OK · PDF page 23

Let $\vec{a} = 2\hat{i} + 5\hat{j} - \hat{k}$, $\vec{b} = 2\hat{i} - 2\hat{j} + 2\hat{k}$ and $\vec{c}$ be three vectors such that $(\vec{c} + \hat{i}) \times (\vec{a} + \vec{b} + \hat{i}) = \vec{a} \times (\vec{c} + \hat{i})$, $\vec{a} \cdot \vec{c} = -29$, then $\vec{c} \cdot (-2\hat{i} + \hat{j} + \hat{k})$ is equal to :

- **(A)** 10
- **(B)** 5 ✅
- **(C)** 15
- **(D)** 12

**Answer:** B

**Solution:**

Let's assume $\vec{v} = \vec{a} + \vec{b} + \hat{i} = 5\hat{i} + 3\hat{j} + \hat{k}$ and $\vec{c} + \hat{i} = \vec{p}$

So,

$\vec{p} \times \vec{v} = \vec{a} \times \vec{p}$

$\vec{p} \times \vec{v} + \vec{p} \times \vec{a} = \vec{0}$

$\vec{p} \times (\vec{v} + \vec{a}) = \vec{0}$

$\Rightarrow \vec{p} = \lambda(\vec{v} + \vec{a})$

$\vec{c} + \hat{i} = \lambda(7\hat{i} + 8\hat{j})$

$\vec{a} \cdot \vec{c} + \vec{a} \cdot \hat{i} = \lambda\,\vec{a}\,(7\hat{i} + 8\hat{j})$

$-29 + 2 = \lambda(14 + 40)$

$\lambda = -\dfrac{1}{2}$

$\vec{c} \cdot (-2\hat{i} + \hat{j} + \hat{k}) + \hat{i} \cdot (-2\hat{i} + \hat{j} + \hat{k}) = \lambda(7\hat{i} + 8\hat{j}) \cdot (-2\hat{i} + \hat{j} + \hat{k})$

$= -\dfrac{1}{2}(-14 + 8) + 2 = 5$


---

## Q67 · Vector Algebra · OK · PDF page 23

Consider three vectors $\vec{a}, \vec{b}, \vec{c}$. Let $|\vec{a}| = 2, |\vec{b}| = 3$ and $\vec{a} = \vec{b} \times \vec{c}$. If $\alpha \in \left[0, \dfrac{\pi}{3}\right]$ is the angle between the vectors $\vec{b}$ and $\vec{c}$, then the minimum value of $27|\vec{c} - \vec{a}|^2$ is equal to :

- **(A)** 110
- **(B)** 105
- **(C)** 124 ✅
- **(D)** 121

**Answer:** C

**Solution:**

$|\vec{c} - \vec{a}|^2 = |\vec{c}|^2 + |\vec{a}|^2 - 2\vec{a} \cdot \vec{c}$

$= |\vec{c}|^2 + 4 - 0$

$\because \vec{a} = \vec{b} \times \vec{c}$

$|\vec{a}| = |\vec{b} \times \vec{c}|$

$2 = 3\,|\vec{c}|\sin\alpha$

$|\vec{c}| = \dfrac{2}{3}\operatorname{cosec}\alpha$, $\alpha \in \left[0, \dfrac{\pi}{3}\right]$

$|\vec{c}|_{\min} = \dfrac{2}{3} \times \dfrac{2}{\sqrt{3}}$, $\operatorname{cosec}\alpha \in \left[\dfrac{2}{\sqrt{3}}, \infty\right)$

$\Rightarrow 27\,|\vec{c} - \vec{a}|^2_{\min} = 27\left(\dfrac{16}{27} + 4\right) = 124$


---

## Q68 · Straight Lines · OK · PDF page 24

Let $A(-1, 1)$ and $B(2, 3)$ be two points and P be a variable point above the line AB such that the area of $\triangle PAB$ is 10. If the locus of P is $ax + by = 15$, then $5a + 2b$ is :

- **(A)** $-\dfrac{12}{5}$ ✅
- **(B)** $-\dfrac{6}{5}$
- **(C)** 4
- **(D)** 6

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-04-05-s2-mat-q68/1.png" alt="Coordinate axes with the line AB through A(-1, 1) and B(2, 3), and a point P(h, k) above the line joined to A and B by dashed lines">

$\dfrac{1}{2}\begin{vmatrix} h & k & 1 \\ -1 & 1 & 1 \\ 2 & 3 & 1 \end{vmatrix} = 10$

$-2x + 3y = 25$

$-\dfrac{6}{5}x + \dfrac{9}{5}y = 15$

$a = -\dfrac{6}{5},\ b = \dfrac{9}{5}$

$5a = -6,\ 2b = \dfrac{18}{5}$


---

## Q69 · Three Dimensional Geometry · OK · PDF page 24

Let $(\alpha, \beta, \gamma)$ be the image of the point $(8, 5, 7)$ in the line $\dfrac{x - 1}{2} = \dfrac{y + 1}{3} = \dfrac{z - 2}{5}$. Then $\alpha + \beta + \gamma$ is equal to

- **(A)** 16
- **(B)** 18
- **(C)** 14 ✅
- **(D)** 20

**Answer:** C

**Solution:**

<img src="images/jeemain-2024-04-05-s2-mat-q69/1.png" alt="A line with direction 2i + 3j + 5k; the point A(8, 5, 7) above it, its foot of perpendicular M(2 lambda + 1, 3 lambda - 1, 5 lambda + 2) on the line, and the image A' below, with AM and MA' marked equal">

$\overrightarrow{AM} \cdot (2\hat{i} + 3\hat{j} + 5\hat{k}) = 0$

$(2\lambda - 7)(2) + (3\lambda - 6)(3) + (5\lambda - 5)(5) = 0$

$38\lambda = 57$

$\lambda = \dfrac{3}{2}$

$M\left(4, \dfrac{7}{2}, \dfrac{19}{2}\right)$

$A'(0, 2, 12)$


---

## Q70 · Binomial Theorem · OK · PDF page 25

If the constant term in the expansion of $\left(\dfrac{\sqrt[5]{3}}{x} + \dfrac{2x}{\sqrt[3]{5}}\right)^{12}$, $x \ne 0$, is $\alpha \times 2^8 \times \sqrt[5]{3}$, then $25\alpha$ is equal to :

- **(A)** 639
- **(B)** 724
- **(C)** 693 ✅
- **(D)** 742

**Answer:** C

**Solution:**

$T_{r+1} = {}^{12}C_r \left(\dfrac{3^{1/5}}{x}\right)^{12-r} \left(\dfrac{2x}{5^{1/3}}\right)^r$

$T_{r+1} = \dfrac{{}^{12}C_r\,(3)^{\frac{12-r}{5}}\,(2)^r\,(x)^{2r-12}}{(5)^{r/3}}$

$r = 6$

$T_7 = \dfrac{{}^{12}C_6\,(3)^{6/5}\,(2)^6}{5^2} = \left(\dfrac{9 \times 11 \times 7}{25}\right) 2^8 \cdot 3^{1/5}$

$25\alpha = 693$


---

## Q71 · Relations and Functions · OK · PDF page 25

Let $f, g : \mathbf{R} \to \mathbf{R}$ be defined as : $f(x) = |x - 1|$ and $g(x) = \begin{cases} e^x, & x \ge 0 \\ x + 1, & x \le 0 \end{cases}$. Then the function $f(g(x))$ is

- **(A)** neither one-one nor onto. ✅
- **(B)** one-one but not onto.
- **(C)** both one-one and onto.
- **(D)** onto but not one-one.

**Answer:** A

**Solution:**

$f(g(x)) = |g(x) - 1|$

$f\circ g = \begin{cases} |e^x - 1|, & x \ge 0 \\ |x + 1 - 1|, & x \le 0 \end{cases}$

$f\circ g = \begin{cases} e^x - 1, & x \ge 0 \\ -x, & x \le 0 \end{cases}$

<img src="images/jeemain-2024-04-05-s2-mat-q71/1.png" alt="Graph of f(g(x)): a straight line of negative slope through the origin for x less than 0 and the rising exponential curve e to the x minus 1 for x greater than 0, both starting at the origin">


---

## Q72 · Conic Sections · OK · PDF page 25

Let the circle $C_1 : x^2 + y^2 - 2(x + y) + 1 = 0$ and $C_2$ be a circle having centre at $(-1, 0)$ and radius 2. If the line of the common chord of $C_1$ and $C_2$ intersects the y-axis at the point P, then the square of the distance of P from the centre of $C_1$ is :

- **(A)** 2 ✅
- **(B)** 1
- **(C)** 6
- **(D)** 4

**Answer:** A

**Solution:**

$S_1 : x^2 + y^2 - 2x - 2y + 1 = 0$

$S_2 : x^2 + y^2 + 2x - 3 = 0$

Common chord $= S_1 - S_2 = 0$

$-4x - 2y + 4 = 0$

$2x + y = 2 \Rightarrow P(0, 2)$

$d^2_{(c.p)} = (1 - 0)^2 + (2 - 1)^2 = 2$


---

## Q73 · Permutations and Combinations · OK · PDF page 25

Let the set $S = \{2, 4, 8, 16, \ldots\ldots, 512\}$ be partitioned into 3 sets A, B, C with equal number of elements such that $A \cup B \cup C = S$ and $A \cap B = B \cap C = A \cap C = \phi$. The maximum number of such possible partitions of S is equal to :

- **(A)** 1680 ✅
- **(B)** 1520
- **(C)** 1710
- **(D)** 1640

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-04-05-s2-mat-q73/1.png" alt="Three sets A, B and C drawn as circles inside a rectangle, each containing three dots">

$\dfrac{9!}{(3!\,3!\,3!)\,3!} \times 3!$


---

## Q74 · Determinants · OK · PDF page 26

The values of m, n, for which the system of equations

$x + y + z = 4$,

$2x + 5y + 5z = 17$,

$x + 2y + mz = n$ has infinitely many solutions, satisfy the equation :

- **(A)** $m^2 + n^2 - m - n = 46$
- **(B)** $m^2 + n^2 + m + n = 64$
- **(C)** $m^2 + n^2 + mn = 68$
- **(D)** $m^2 + n^2 - mn = 39$ ✅

**Answer:** D

**Solution:**

$D = \begin{vmatrix} 1 & 1 & 1 \\ 2 & 5 & 5 \\ 1 & 2 & m \end{vmatrix} = 0 \Rightarrow m = 2$

$D_3 = \begin{vmatrix} 1 & 1 & 4 \\ 2 & 5 & 17 \\ 1 & 2 & n \end{vmatrix} = 0 \Rightarrow n = 7$


---

## Q75 · Probability · OK · PDF page 26

The coefficients a, b, c in the quadratic equation $ax^2 + bx + c = 0$ are from the set $\{1, 2, 3, 4, 5, 6\}$. If the probability of this equation having one real root bigger than the other is p, then 216p equals :

- **(A)** 57
- **(B)** 38 ✅
- **(C)** 19
- **(D)** 76

**Answer:** B

**Solution:**

$D \gt 0$

$b^2 \gt 4ac$

$b = 3 : (a, c) = (1, 1)(1, 2)(2, 1)$

$b = 4 : (a, c) = (1, 1)(1, 2)(2, 1)(1, 3)(3, 1)$

$b = 5 : (a, c) = (1, 1)(1, 2)(2, 1)(1, 3)(3, 1)(1, 4)(4, 1)(1, 5)(5, 1)(1, 6)(6, 1)(2, 3)(3, 2)(2, 2)$

$b = 6 : (a, c) = (1, 1)(1, 2)(2, 1)(1, 3)(3, 1)(1, 4)(4, 1)(1, 5)(5, 1)(1, 6)(6, 1)(2, 3)(3, 2)(2, 4)(4, 2)(2, 2)$

fav. cases $= 38$

Prob. : $\dfrac{38}{6 \times 6 \times 6}$


---

## Q76 · Conic Sections · OK · PDF page 26

Let ABCD and AEFG be squares of side 4 and 2 units, respectively. The point E is on the line segment AB and the point F is on the diagonal AC. Then the radius r of the circle passing through the point F and touching the line segments BC and CD satisfies :

- **(A)** $r = 1$
- **(B)** $r^2 - 8r + 8 = 0$ ✅
- **(C)** $2r^2 - 4r + 1 = 0$
- **(D)** $2r^2 - 8r + 7 = 0$

**Answer:** B

**Solution:**

<img src="images/jeemain-2024-04-05-s2-mat-q76/1.png" alt="Square ABCD with A(0, 0), B(4, 0), C(4, 4), D(0, 4); the diagonal AC passes through F(2, 2), and E(2, 0) on AB is joined vertically to F">

<img src="images/jeemain-2024-04-05-s2-mat-q76/2.png" alt="A circle of radius r touching the lines y = 4 and x = 4, with centre O(4 - r, 4 - r) and the point F(2, 2) on the circle">

$OF^2 = r^2$

$(2 - r)^2 + (2 - r)^2 = r^2$

$r^2 - 8r + 8 = 0$


---

## Q77 · Integrals · OK · PDF page 27

Let $\beta(m, n) = \displaystyle\int_0^1 x^{m-1}(1 - x)^{n-1}dx,\ m, n \gt 0$. If $\displaystyle\int_0^1 (1 - x^{10})^{20}dx = a \times \beta(b, c)$, then $100\,(a + b + c)$ equals $\_\_\_\_\_\_$.

- **(A)** 1021
- **(B)** 1120
- **(C)** 2012
- **(D)** 2120 ✅

**Answer:** D

**Solution:**

$I = \displaystyle\int_0^1 1 \cdot (1 - x^{10})^{20}dx$

$x^{10} = t$

$x = t^{1/10}$

$dx = \dfrac{1}{10}(t)^{-9/10}dt$

$I = \displaystyle\int_0^1 (1 - t)^{20}\,\dfrac{1}{10}(t)^{-9/10}dt$

$I = \dfrac{1}{10}\displaystyle\int_0^1 t^{-9/10}(1 - t)^{20}dt$

$a = \dfrac{1}{10}$, $b = \dfrac{1}{10}$, $c = 21$


---

## Q78 · Determinants · OK · PDF page 27

Let $\alpha\beta \ne 0$ and $A = \begin{bmatrix} \beta & \alpha & 3 \\ \alpha & \alpha & \beta \\ -\beta & \alpha & 2\alpha \end{bmatrix}$.

If $B = \begin{bmatrix} 3\alpha & -9 & 3\alpha \\ -\alpha & 7 & -2\alpha \\ -2\alpha & 5 & -2\beta \end{bmatrix}$ is the matrix of co-factors of the elements of A, then $\det(AB)$ is equal to :

- **(A)** 343
- **(B)** 125
- **(C)** 64
- **(D)** 216 ✅

**Answer:** D

**Solution:**

Equating co-factor of $A_{21}$

$(2\alpha^2 - 3\alpha) = \alpha$

$\alpha = 0, 2$ (accept)

Now, $2\alpha^2 - \alpha\beta = 3\alpha$

$\alpha = 2$, $\beta = 1$

$|AB| = |A\,\operatorname{cof}(A)| = |A|^3$

$A = \begin{vmatrix} 1 & 2 & 3 \\ 2 & 2 & 1 \\ -1 & 2 & 4 \end{vmatrix} = 6 - 2(9) + 3(6) = 6$


---

## Q79 · Continuity and Differentiability · OK · PDF page 28

If $y(\theta) = \dfrac{2\cos\theta + \cos 2\theta}{\cos 3\theta + 4\cos 2\theta + 5\cos\theta + 2}$, then at $\theta = \dfrac{\pi}{2}$, $y'' + y' + y$ is equal to :

- **(A)** $\dfrac{3}{2}$
- **(B)** 1
- **(C)** $\dfrac{1}{2}$
- **(D)** 2 ✅

**Answer:** D

**Solution:**

$y = \dfrac{2\cos\theta + 2\cos^2\theta - 1}{4\cos^3\theta - 3\cos\theta + 8\cos^2\theta - 4 + 5\cos\theta + 2}$

$y = \dfrac{(2\cos^2\theta + 2\cos\theta - 1)}{(2\cos^2\theta + 2\cos\theta - 1)(2\cos\theta + 2)}$

$y = \dfrac{1}{2}\left(\dfrac{1}{1 + \cos\theta}\right)$

$\Rightarrow \theta = \dfrac{\pi}{2}$, $y = \dfrac{1}{2}$

$y' = \dfrac{1}{2}\left(\dfrac{-1}{(1 + \cos\theta)^2} \times (-\sin\theta)\right)$

$\Rightarrow \theta = \dfrac{\pi}{2}$, $y' = \dfrac{1}{2}$

$y'' = \dfrac{1}{2}\left[\dfrac{\cos\theta(1 + \cos\theta)^2 - \sin\theta(2)(1 + \cos\theta)(-\sin\theta)}{(1 + \cos\theta)^4}\right]$

$\Rightarrow \theta = \dfrac{\pi}{2}$, $y'' = 1$


---

## Q80 · Sequences and Series · OK · PDF page 28

For $x \ge 0$, the least value of K, for which $4^{1+x} + 4^{1-x}$, $\dfrac{K}{2}$, $16^x + 16^{-x}$ are three consecutive terms of an A.P. is equal to :

- **(A)** 10 ✅
- **(B)** 4
- **(C)** 8
- **(D)** 16

**Answer:** A

**Solution:**

$k = 4\left(4^x + \dfrac{1}{4^x}\right) + \left(4^{2x} + \dfrac{1}{4^{2x}}\right)$

Each bracket $\ge 2$

$k \ge 10$


---

## Q81 · Probability · OK · PDF page 28

Let the mean and the standard deviation of the probability distribution

<table><tr><td>X</td><td>$\alpha$</td><td>1</td><td>0</td><td>$-3$</td></tr><tr><td>P(X)</td><td>$\dfrac{1}{3}$</td><td>K</td><td>$\dfrac{1}{6}$</td><td>$\dfrac{1}{4}$</td></tr></table>

be $\mu$ and $\sigma$, respectively. If $\sigma - \mu = 2$, then $\sigma + \mu$ is equal to $\_\_\_\_\_$.


**Answer:** 5 (± 0)

**Solution:**

$\dfrac{1}{3} + k + \dfrac{1}{6} + \dfrac{1}{4} = 1 \Rightarrow k = \dfrac{1}{4}$

$\mu = \dfrac{\alpha}{3} + \dfrac{1}{4} - \dfrac{3}{4} \Rightarrow \mu = \dfrac{\alpha}{3} - \dfrac{1}{2}$

$\sigma = \sqrt{\left(\alpha^2\,\dfrac{1}{3} + \dfrac{1}{4} + 9\,\dfrac{1}{4}\right) - \left(\dfrac{\alpha}{3} - \dfrac{1}{2}\right)^2}$

$\sigma = \sqrt{\dfrac{2\alpha^2}{9} + \dfrac{\alpha}{3} + \dfrac{9}{4}}$

$\sigma = \mu + 2$

$\sigma^2 = (\mu + 2)^2 \Rightarrow \dfrac{2\alpha^2}{9} + \dfrac{\alpha}{3} + \dfrac{9}{4} = \dfrac{\alpha^2}{9} + \dfrac{9}{4} + \alpha$

$\dfrac{\alpha^2}{9} - \dfrac{2\alpha}{3} = 0$

$\alpha = 0$, (reject) or $\alpha = 6$  ($\therefore x = 0$ is already given)

$\Rightarrow \sigma + \mu = 2\mu + 2 = 5$


---

## Q82 · Differential Equations · NEEDS_REVIEW · PDF page 29

Let $y = y(x)$ be the solution of the differential equation $\dfrac{dy}{dx} + \dfrac{2x}{(1 + x^2)^2}\,y = x e^{\frac{1}{(1 + x^2)}}$; $y(0) = 0$. Then the area enclosed by the curve $f(x) = y(x)\,e^{\frac{1}{(1 + x^2)}}$ and the line $y - x = 4$ is $\_\_\_\_\_\_\_$.


**Answer:** 18 (± 0)

> ⚠️ The question prints the exponent of f(x) as +1/(1+x^2), but the solution uses f(x) = y(x) e^(-1/(1+x^2)) = x^2/2 (the integrating factor is e^(-1/(1+x^2))); the sign looks lost in print. Printed text kept. The solution figure labels the line 'y = x/4' where y = x + 4 is meant. Answer 18 agrees with the solution.

**Solution:**

$\mathrm{IF} = e^{\int \frac{2x}{(1 + x^2)^2}dx} = e^{\frac{-1}{1 + x^2}}$

$y \cdot e^{\frac{-1}{1 + x^2}} = \displaystyle\int x \cdot e^{\frac{1}{1 + x^2}} \cdot e^{\frac{-1}{1 + x^2}}dx$

$y \cdot e^{\frac{-1}{1 + x^2}} = \dfrac{x^2}{2} + c$

$(0, 0) \Rightarrow$ $C = 0$

$y(x) = \dfrac{x^2}{2}\,e^{\frac{1}{1 + x^2}}$

$f(x) = \dfrac{x^2}{2}$

<img src="images/jeemain-2024-04-05-s2-mat-q82/1.png" alt="Parabola y = x squared over 2 and a straight line (labelled y = x/4 in the source) meeting at (-2, 2) and (4, 8); the region between the line and the parabola is shaded">

$A = \displaystyle\int_{-2}^{4} \left((x + 4) - \dfrac{x^2}{2}\right)dx = 18$


---

## Q83 · Trigonometric Functions · OK · PDF page 30

The number of solutions of $\sin^2 x + (2 + 2x - x^2)\sin x - 3(x - 1)^2 = 0$, where $-\pi \le x \le \pi$, is


**Answer:** 2 (± 0)

**Solution:**

$\sin^2 x - (x^2 - 2x - 2)\sin x - 3(x - 1)^2 = 0$

$\sin^2 x - (x - 1)^2\sin x - 3(x - 1)^2 = 0$

roots : $-3$, $(x - 1)^2$

$\sin x = -3$ (reject) or $(x - 1)^2$

$\sin x = (x - 1)^2$

<img src="images/jeemain-2024-04-05-s2-mat-q83/1.png" alt="Graphs of y = sin x and the parabola y = (x - 1) squared with vertex at (1, 0); the two curves intersect at two points, circled">


---

## Q84 · Three Dimensional Geometry · OK · PDF page 30

Let the point $(-1, \alpha, \beta)$ lie on the line of the shortest distance between the lines $\dfrac{x + 2}{-3} = \dfrac{y - 2}{4} = \dfrac{z - 5}{2}$ and $\dfrac{x + 2}{-1} = \dfrac{y + 6}{2} = \dfrac{z - 1}{0}$. Then $(\alpha - \beta)^2$ is equal to $\_\_\_\_\_$.


**Answer:** 25 (± 0)

**Solution:**

<img src="images/jeemain-2024-04-05-s2-mat-q84/1.png" alt="Two skew lines: the upper one through (-2, -6, 1) with direction -i + 2j and meeting the common perpendicular at Q, the lower one through (-2, 2, 5) with direction -3i + 4j + 2k; the common perpendicular joins them and passes through (-1, alpha, beta)">

$P(-3\lambda - 2,\ 4\lambda + 2,\ 2\lambda + 5)$

$Q(-\mu - 2,\ 2\mu - 6,\ 1)$

DRS of $PQ = (3\lambda - \mu,\ 2\mu - 4\lambda - 8,\ -2\lambda - 4)$

DRS of $PQ = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -1 & 2 & 0 \\ -3 & 4 & 2 \end{vmatrix} = (4\hat{i} + 2\hat{j} + 2\hat{k})$

OR

$(2, 1, 1)$

$\dfrac{3\lambda - \mu}{2} = \dfrac{2\mu - 4\lambda - 8}{1} = \dfrac{-2\lambda - 4}{1}$

$\Rightarrow \mu = \lambda + 2$ & $7\lambda = \mu - 8$

$\lambda = -1$, $\mu = 1$

$Q : (-3, -4, 1)$

$L_{PQ} = \dfrac{x + 3}{2} = \dfrac{y + 4}{1} = \dfrac{z - 1}{1}$

$(-1, \alpha, \beta) \Rightarrow 1 = \dfrac{\alpha + 4}{1} = \dfrac{\beta - 1}{1}$

$\Rightarrow \alpha = -3,\ \beta = 2$

$(\alpha - \beta)^2 = 25$


---

## Q85 · Sequences and Series · OK · PDF page 31

If $1 + \dfrac{\sqrt{3} - \sqrt{2}}{2\sqrt{3}} + \dfrac{5 - 2\sqrt{6}}{18} + \dfrac{9\sqrt{3} - 11\sqrt{2}}{36\sqrt{3}} + \dfrac{49 - 20\sqrt{6}}{180} + \ldots$ upto $\infty = 2\left(\sqrt{\dfrac{b}{a}} + 1\right)\log_e\left(\dfrac{a}{b}\right)$, where a and b are integers with $\gcd(a, b) = 1$, then $11a + 18b$ is equal to $\_\_\_\_\_\_\_$.


**Answer:** 76 (± 0)

**Solution:**

$S = 1 + \dfrac{x}{2\sqrt{3}} + \dfrac{x^2}{18} + \dfrac{x^3}{36\sqrt{3}} + \dfrac{x^4}{180} + \ldots\infty$

Put $\dfrac{x}{\sqrt{3}} = t$, where $x = \sqrt{3} - \sqrt{2}$

$S = 1 + \dfrac{t}{2} + \dfrac{t^2}{6} + \dfrac{t^3}{12} + \dfrac{t^4}{20} + \ldots$

$S = 1 + t\left(1 - \dfrac{1}{2}\right) + t^2\left(\dfrac{1}{2} - \dfrac{1}{3}\right) + t^3\left(\dfrac{1}{3} - \dfrac{1}{4}\right) + t^4\left(\dfrac{1}{4} - \dfrac{1}{5}\right) + \ldots$

$S = \left(1 + t + \dfrac{t^2}{2} + \dfrac{t^3}{3} + \dfrac{t^4}{4} + \ldots\right) - \left(\dfrac{t}{2} + \dfrac{t^2}{3} + \dfrac{t^3}{4} + \dfrac{t^4}{5} + \ldots\right)$

$S = \left(t + \dfrac{t^2}{2} + \ldots\right) - \dfrac{1}{t}\left(t + \dfrac{t^2}{2} + \dfrac{t^3}{3} + \ldots\right) + 2$

$S = 2 + \left(1 - \dfrac{1}{t}\right)(-\log(1 - t)) = \left(\dfrac{1}{t} - 1\right)\log(1 - t) + 2$

$S = 2 + \left(\dfrac{\sqrt{3}}{\sqrt{3} - \sqrt{2}} - 1\right)\log\left(1 - \dfrac{\sqrt{3} - \sqrt{2}}{\sqrt{3}}\right)$

$S = 2 + \left(\dfrac{\sqrt{2}}{\sqrt{3} - \sqrt{2}}\right)\log\dfrac{\sqrt{2}}{\sqrt{3}}$

$S = 2 + \dfrac{(\sqrt{6} + 2)}{2}\log\dfrac{2}{3} = 2 + \left(\sqrt{\dfrac{3}{2}} + 1\right)\log\dfrac{2}{3}$

$a = 2,\ b = 3$

$11a + 18b = 11 \times 2 + 18 \times 3 = 76$


---

## Q86 · Limits and Derivatives · NEEDS_REVIEW · PDF page 31

Let $a \gt 0$ be a root of the equation $2x^2 + x - 2 = 0$. If $\displaystyle\lim_{x \to \frac{1}{a}} \dfrac{16\left(1 - \cos(2 + x - 2x^2)\right)}{(1 - ax^2)} = \alpha + \beta\sqrt{17}$, where $\alpha, \beta \in Z$ then $\alpha + \beta$ is equal to $\_\_\_\_\_\_$.


**Answer:** 170 (± 0)

> ⚠️ The denominator is printed as (1 - ax^2) but the solution uses (1 - ax)^2 (its factor a^2(x - 1/a)^2); with (1 - ax^2) the limit would not be a form of 0/0. Printed text kept. The answer 170 agrees with (1 - ax)^2.

**Solution:**

$2x^2 + x - 2 = 0$ has roots $a, b$

$2x^2 - x - 2 = 0$ has roots $\dfrac{1}{a}, \dfrac{1}{b}$

$2x^2 - x - 2 = 2\left(x - \dfrac{1}{a}\right)\left(x - \dfrac{1}{b}\right)$

$= \displaystyle\lim_{x \to \frac{1}{a}} 16 \cdot \dfrac{\left(1 - \cos 2\left(x - \frac{1}{a}\right)\left(x - \frac{1}{b}\right)\right)}{4\left(x - \frac{1}{b}\right)^2} \times \dfrac{4\left(x - \frac{1}{b}\right)^2}{a^2\left(x - \frac{1}{a}\right)^2}$

$= 16 \times \dfrac{2}{a^2}\left(\dfrac{1}{a} - \dfrac{1}{b}\right)^2$

$= \dfrac{32}{a^2}\left(\dfrac{17}{4}\right) = \dfrac{17 \cdot 8}{a^2} = \dfrac{17 \times 8 \times 16}{\left(-1 + \sqrt{17}\right)^2}$

$= \dfrac{136 \cdot 16}{18 - 2\sqrt{17}} \times \dfrac{18 + 2\sqrt{17}}{18 + 2\sqrt{17}}$

$= \dfrac{136}{256}\left(18 + 2\sqrt{17}\right)16$

$= 153 + 17\sqrt{17}$

$= \alpha + \beta\sqrt{17}$

$\alpha + \beta = 153 + 17 = 170$


---

## Q87 · Integrals · OK · PDF page 32

If $f(t) = \displaystyle\int_0^{\pi} \dfrac{2x\,dx}{1 - \cos^2 t\,\sin^2 x}$, $0 \lt t \lt \pi$, then the value of $\displaystyle\int_0^{\frac{\pi}{2}} \dfrac{\pi^2\,dt}{f(t)}$ equals $\_\_\_\_\_\_\_$.


**Answer:** 1 (± 0)

**Solution:**

$f(t) = \displaystyle\int_0^{\pi} \dfrac{2x}{1 - \cos^2 t\,\sin^2 x}dx$ .......(1)

$= 2\displaystyle\int_0^{\pi} \dfrac{(\pi - x)dx}{1 - \cos^2 t\,\sin^2 x}$ .......(2)

$2f(t) = 2\displaystyle\int_0^{\pi} \dfrac{\pi}{1 - \cos^2 t\,\sin^2 x}dx$

$f(t) = \displaystyle\int_0^{\pi} \dfrac{\pi}{1 - \cos^2 t\,\sin^2 x}dx$

divide numerator & denominator by $\cos^2 x$

$f(t) = \pi\displaystyle\int_0^{\pi} \dfrac{\sec^2 x\,dx}{\sec^2 x - \cos^2 t\tan^2 x}$

$f(t) = 2\pi\displaystyle\int_0^{\pi/2} \dfrac{\sec^2 x\,dx}{\sec^2 x - \cos^2 t\tan^2 x}$

$\tan x = z$, $\sec^2 x\,dx = dz$

$f(t) = 2\pi\displaystyle\int_0^{\infty} \dfrac{dz}{1 + \sin^2 t \cdot z^2} = \dfrac{\pi^2}{\sin t}$

Then $\displaystyle\int_0^{\pi/2} \dfrac{\pi^2}{f(t)}dt = \int_0^{\pi/2} \sin t\,dt = 1$


---

## Q88 · Conic Sections · OK · PDF page 33

Let the maximum and minimum values of $\left(\sqrt{8x - x^2 - 12} - 4\right)^2 + (x - 7)^2$, $x \in \mathbf{R}$ be M and m respectively. Then $M^2 - m^2$ is equal to $\_\_\_\_\_$.


**Answer:** 1600 (± 0)

**Solution:**

$(x - 7)^2 + (y - 4)^2$

$y = \sqrt{8x - x^2 - 12}$

$y^2 = -(x - 4)^2 + 16 - 12$

$(x - 4)^2 + y^2 = 4$

<img src="images/jeemain-2024-04-05-s2-mat-q88/1.png" alt="Upper semicircle with centre C(4, 0) and radius 2 meeting the x-axis at B(2, 0) and (6, 0); the point P(7, 4) outside it, with the segment from P to C cutting the arc at A">

$m = 9$

$M = 41$

$M^2 - m^2 = 41^2 - 9^2 = 1600$


---

## Q89 · Conic Sections · OK · PDF page 33

Let a line perpendicular to the line $2x - y = 10$ touch the parabola $y^2 = 4(x - 9)$ at the point P. The distance of the point P from the centre of the circle $x^2 + y^2 - 14x - 8y + 56 = 0$ is $\_\_\_\_\_\_$.


**Answer:** 10 (± 0)

**Solution:**

$y^2 = 4(x - 9)$

slope of tangent $= \dfrac{-1}{2}$

Point of contact $P\left(9 + \dfrac{1}{\left(-\frac{1}{2}\right)^2},\ \dfrac{2 \times 1}{\frac{-1}{2}}\right)$

$P(13, -4)$

centre of circle $C(7, 4)$

distance $CP = \sqrt{(13 - 7)^2 + (-4 - 4)^2}$

$= 10$


---

## Q90 · Complex Numbers and Quadratic Equations · OK · PDF page 34

The number of real solutions of the equation $x\,|x + 5| + 2|x + 7| - 2 = 0$ is $\_\_\_\_\_$.


**Answer:** 3 (± 0)

**Solution:**

Case I : $x \ge -5$

$x^2 + 5x + 2x + 12 = 0$

$x^2 + 7x + 12 = 0$

$x = -3, -4$

Case II : $-7 \lt x \lt -5$

$-x^2 - 5x + 2x + 14 - 2 = 0$

$-x^2 - 3x + 12 = 0$

$x = \dfrac{-3 \pm \sqrt{9 + 48}}{2} = \dfrac{-3 \pm \sqrt{57}}{2}$

$x = \dfrac{-3 - \sqrt{57}}{2},\ \dfrac{-3 + \sqrt{57}}{2}$ (rejected)

Case III : $x \le -7$

$-x^2 - 5x - 2x - 14 - 2 = 0$

$x^2 + 7x + 16 = 0$

$D = 49 - 64 \lt 0$

No solutions

No. of solutions = 3
