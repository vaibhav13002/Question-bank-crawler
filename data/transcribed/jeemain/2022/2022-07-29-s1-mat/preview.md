# 29 Jul 2022 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-07-29-s1/careerpoint_que_1733313489.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 24

Let R be a relation from the set $\{1, 2, 3, \ldots, 60\}$ to itself such that $R = \{(a, b) : b = pq,\ \text{where } p, q \ge 3 \text{ are prime numbers}\}$. Then, the number of elements in R is :

- **(A)** 600
- **(B)** 660 ✅
- **(C)** 540
- **(D)** 720

**Answer:** B

**Solution:**

Number of possible values of $a = 60$, for $b = pq$,

If $p = 3$, $q = 3, 5, 7, 11, 13, 17, 19$

If $p = 5$, $q = 5, 7, 11$

If $p = 7$, $q = 7$

Total cases $= 60 \times 11 = 660$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 24

If $z = 2 + 3i$, then $z^5 + (\bar{z})^5$ is equal to :

- **(A)** 244 ✅
- **(B)** 224
- **(C)** 245
- **(D)** 265

**Answer:** A

**Solution:**

$z^5 + (\bar{z})^5 = (2 + 3i)^5 + (2 - 3i)^5$

$= 2({}^5C_0\, 2^5 + {}^5C_2\, 2^3\, (3i)^2 + {}^5C_4\, 2^1\, (3i)^4)$

$= 2(32 + 10 \times 8 \times (-9) + 5 \times 2 \times 81) = 244$


---

## Q3 · Matrices · OK · PDF page 24

Let A and B be two $3 \times 3$ non-zero real matrices such that AB is a zero matrix. Then

- **(A)** The system of linear equations $AX = 0$ has a unique solution
- **(B)** The system of linear equations $AX = 0$ has infinitely many solutions ✅
- **(C)** B is an invertible matrix
- **(D)** $\operatorname{adj}(A)$ is an invertible matrix

**Answer:** B

**Solution:**

$AB = 0 \Rightarrow |AB| = 0$

$|A||B| = 0$

so $|A| = 0$ or $|B| = 0$

If $|A| \ne 0$, $B = 0$ (not possible)

If $|B| \ne 0$, $A = 0$ (not possible)

Hence $|A| = |B| = 0$

$\Rightarrow AX = 0$ has infinitely many solutions


---

## Q4 · Sequences and Series · OK · PDF page 24

If $\dfrac{1}{(20 - a)(40 - a)} + \dfrac{1}{(40 - a)(60 - a)} + \ldots + \dfrac{1}{(180 - a)(200 - a)} = \dfrac{1}{256}$, then the maximum value of a is :

- **(A)** 198
- **(B)** 202
- **(C)** 212 ✅
- **(D)** 218

**Answer:** C

**Solution:**

By splitting

$\dfrac{1}{20}\left[\left(\dfrac{1}{20 - a} - \dfrac{1}{40 - a}\right) + \left(\dfrac{1}{40 - a} - \dfrac{1}{60 - a}\right) + \ldots + \left(\dfrac{1}{180 - a} - \dfrac{1}{200 - a}\right)\right]$

$\Rightarrow \dfrac{1}{20}\left(\dfrac{1}{20 - a} - \dfrac{1}{200 - a}\right) = \dfrac{1}{256}$

$(20 - a)(200 - a) = 256 \times 9$

$a^2 - 220a + 1696 = 0$

$a = 8, 212$

Hence maximum value of a is 212.


---

## Q5 · Limits and Derivatives · OK · PDF page 25

If $\displaystyle\lim_{x \to 0} \dfrac{\alpha e^x + \beta e^{-x} + \gamma \sin x}{x \sin^2 x} = \dfrac{2}{3}$, where $\alpha, \beta, \gamma \in R$, then which of the following is NOT correct ?

- **(A)** $\alpha^2 + \beta^2 + \gamma^2 = 6$
- **(B)** $\alpha\beta + \beta\gamma + \gamma\alpha + 1 = 0$
- **(C)** $\alpha\beta^2 + \beta\gamma^2 + \gamma\alpha^2 + 3 = 0$ ✅
- **(D)** $\alpha^2 - \beta^2 + \gamma^2 = 4$

**Answer:** C

**Solution:**

$\displaystyle\lim_{x \to 0} \dfrac{\alpha\left(1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \ldots\right) + \beta\left(1 - x + \frac{x^2}{2!} - \frac{x^3}{3!} + \ldots\right) + \gamma\left(x - \frac{x^3}{3!} + \ldots\right)}{x^3}$

constant terms should be zero

$\Rightarrow \alpha + \beta = 0$

coeff of $x$ should be zero

$\Rightarrow \alpha - \beta + \gamma = 0$

coeff of $x^2$ should be zero

$\displaystyle\lim_{x \to 0} \dfrac{x^3\left(\frac{\alpha}{3!} - \frac{\beta}{3!} - \frac{\gamma}{3!}\right) + x^4\left(\frac{\alpha}{3!} - \frac{\beta}{3!} - \frac{\gamma}{3!}\right)}{x^3} = \dfrac{2}{3}$

$\Rightarrow \dfrac{\alpha}{2} + \dfrac{\beta}{2} = 0$

$\dfrac{\alpha}{6} - \dfrac{\beta}{6} - \dfrac{\gamma}{6} = \dfrac{2}{3}$

$\Rightarrow \alpha = 1, \beta = -1, \gamma = -2$


---

## Q6 · Integrals · OK · PDF page 25

The integral $\displaystyle\int_0^{\pi/2} \dfrac{1}{3 + 2\sin x + \cos x}\,dx$ is equal to :

- **(A)** $\tan^{-1}(2)$
- **(B)** $\tan^{-1}(2) - \dfrac{\pi}{4}$ ✅
- **(C)** $\dfrac{1}{2}\tan^{-1}(2) - \dfrac{\pi}{8}$
- **(D)** $\dfrac{1}{2}$

**Answer:** B

**Solution:**

$I = \displaystyle\int_0^{\pi/2} \dfrac{dx}{3 + 2\sin x + \cos x} = \int_0^{\pi/2} \dfrac{\sec^2\frac{x}{2}\,dx}{2\tan^2\frac{x}{2} + 4\tan\frac{x}{2} + 4}$

Put $\tan\dfrac{x}{2} = t$, so

$I = \displaystyle\int_0^1 \dfrac{dt}{(t + 1)^2 + 1} = \tan^{-1}(x + 1)\Big|_0^1 = \tan^{-1}(2) - \dfrac{\pi}{4}$


---

## Q7 · Differential Equations · OK · PDF page 25

Let the solution curve $y = y(x)$ of the differential equation $(1 + e^{2x})\left(\dfrac{dy}{dx} + y\right) = 1$ pass through the point $\left(0, \dfrac{\pi}{2}\right)$. Then, $\displaystyle\lim_{x \to \infty} e^x y(x)$ is equal to :

- **(A)** $\dfrac{\pi}{4}$
- **(B)** $\dfrac{3\pi}{4}$ ✅
- **(C)** $\dfrac{\pi}{2}$
- **(D)** $\dfrac{3\pi}{2}$

**Answer:** B

**Solution:**

$\dfrac{dy}{dx} + y = \dfrac{1}{1 + e^{2x}}$

So integrating factor is $e^{\int 1\,dx} = e^x$

So solution is $y \cdot e^x = \tan^{-1}(e^x) + c$

Now as curve is passing through $\left(0, \dfrac{\pi}{2}\right)$ so

$\Rightarrow c = \dfrac{\pi}{4}$

$\Rightarrow \displaystyle\lim_{x \to \infty}(y \cdot e^x) = \lim_{x \to \infty}\left(\tan^{-1}(e^x) + \dfrac{\pi}{4}\right) = \dfrac{3\pi}{4}$


---

## Q8 · Conic Sections · OK · PDF page 26

Let a line L pass through the point of intersection of the lines $bx + 10y - 8 = 0$ and $2x - 3y = 0$, $b \in R - \left\{\dfrac{4}{3}\right\}$. If the line L also passes through the point $(1, 1)$ and touches the circle $17(x^2 + y^2) = 16$, then the eccentricity of the ellipse $\dfrac{x^2}{5} + \dfrac{y^2}{b^2} = 1$ is :

- **(A)** $\dfrac{2}{\sqrt{5}}$
- **(B)** $\sqrt{\dfrac{3}{5}}$ ✅
- **(C)** $\dfrac{1}{\sqrt{5}}$
- **(D)** $\sqrt{\dfrac{2}{5}}$

**Answer:** B

**Solution:**

Line passing through intersection of $bx + 10y - 8 = 0$ and $2x - 3y = 0$ is $(bx + 10y - 8) + \lambda(2x - 3y) = 0$.

As line is passing through $(1, 1)$ so $\lambda = b + 2$

Now line $(3b + 4)x - (3b - 4)y - 8 = 0$ is tangent to circle $17(x^2 + y^2) = 16$

So $\dfrac{8}{\sqrt{(3b + 4)^2 + (3b - 4)^2}} = \dfrac{4}{\sqrt{17}}$

$\Rightarrow b^2 = 2 \Rightarrow e = \sqrt{\dfrac{3}{5}}$


---

## Q9 · Three Dimensional Geometry · OK · PDF page 26

If the foot of the perpendicular from the point $A(-1, 4, 3)$ on the plane $P : 2x + my + nz = 4$, is $\left(-2, \dfrac{7}{2}, \dfrac{3}{2}\right)$, then the distance of the point A from the plane P, measured parallel to a line with direction ratios $3, -1, -4$, is equal to :

- **(A)** 1
- **(B)** $\sqrt{26}$ ✅
- **(C)** $2\sqrt{2}$
- **(D)** $\sqrt{14}$

**Answer:** B

> ⚠️ The printed working stops after finding m = 1 and n = 3; it does not show the final distance (the answer, option 2, is as printed).

**Solution:**

<img src="images/jeemain-2022-07-29-s1-mat-q9/1.png" alt="A line from A(-1, 4, 3) down to the point B on the plane, with a right angle at B, and a second segment from A to the point C on the plane, drawn parallel to the direction (3, -1, -4)">

Let B be foot of $\perp$ coordinates of $B = \left(-2, \dfrac{7}{2}, \dfrac{3}{2}\right)$

Direction ratio of line AB is $\langle 2, 1, 3 \rangle$ so

$m = 1, n = 3$


---

## Q10 · Vector Algebra · OK · PDF page 27

Let $\vec{a} = 3\hat{i} + \hat{j}$ and $\vec{b} = \hat{i} + 2\hat{j} + \hat{k}$. Let $\vec{c}$ be a vector satisfying $\vec{a} \times (\vec{b} \times \vec{c}) = \vec{b} + \lambda\vec{c}$. If $\vec{b}$ and $\vec{c}$ are non-parallel, then the value of $\lambda$ is :

- **(A)** -5 ✅
- **(B)** 5
- **(C)** 1
- **(D)** -1

**Answer:** A

**Solution:**

$\vec{a} = 3\hat{i} + \hat{j},\ \vec{b} = \hat{i} + 2\hat{j} + \hat{k}$

As $\vec{a} \times (\vec{b} \times \vec{c}) = \vec{b} + \lambda\vec{c}$

$\Rightarrow \vec{a} \cdot \vec{c}\,(\vec{b}) - (\vec{a} \cdot \vec{b})\vec{c} = \vec{b} + \lambda\vec{c}$

$\Rightarrow \vec{a} \cdot \vec{c} = 1,\ \vec{a} \cdot \vec{b} = -\lambda$

$\Rightarrow (3\hat{i} + \hat{j}) \cdot (\hat{i} + 2\hat{j} + \hat{k}) = -\lambda$

$\Rightarrow \lambda = -5$


---

## Q11 · Trigonometric Functions · OK · PDF page 27

The angle of elevation of the top of a tower from a point A due north of it is $\alpha$ and from a point B at a distance of 9 units due west of A is $\cos^{-1}\left(\dfrac{3}{\sqrt{13}}\right)$. If the distance of the point B from the tower is 15 units, then $\cot\alpha$ is equal to :

- **(A)** $\dfrac{6}{5}$ ✅
- **(B)** $\dfrac{9}{5}$
- **(C)** $\dfrac{4}{3}$
- **(D)** $\dfrac{7}{3}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2022-07-29-s1-mat-q11/1.png" alt="A tower OP of height h standing at O, drawn inside a box. A point A lies due south of O and a point B lies 9 units due west of A, on the line WE through A. The angle of elevation of P from B is beta, and from A is alpha. Compass directions N, S, E, W are marked.">

Given $OB = 15$

$\cos\beta = \dfrac{3}{\sqrt{13}}$, so $\tan\beta = \dfrac{2}{3}$

$\tan\beta = \dfrac{h}{15}$

$\dfrac{2}{3} = \dfrac{h}{15}$

$10 = h$

$OA^2 + AB^2 = 225$

$OA^2 + 81 = 225$

$OA = 12$

$\tan\alpha = \dfrac{10}{12}$

$\cot\alpha = \dfrac{12}{10} = \dfrac{6}{5}$


---

## Q12 · Sets · OK · PDF page 28

The statement $(p \wedge q) \Rightarrow (p \wedge r)$ is equivalent to :

- **(A)** $q \Rightarrow (p \wedge r)$
- **(B)** $p \Rightarrow (p \wedge r)$
- **(C)** $(p \wedge r) \Rightarrow (p \wedge q)$
- **(D)** $(p \wedge q) \Rightarrow r$ ✅

**Answer:** D

**Solution:**

$(p \wedge q) \Rightarrow (p \wedge r)$

$\sim(p \wedge q) \vee (p \wedge r)$

$(\sim p \vee \sim q) \vee (p \wedge r)$

$(\sim p \vee (p \wedge r)) \vee \sim q$

$((\sim p \vee p) \wedge (\sim p \vee r)) \vee \sim q$

$(\sim p \vee r) \vee \sim q$

$(\sim p \vee \sim q) \vee r$

$\sim(p \wedge q) \vee r$

$(p \wedge q) \Rightarrow r$


---

## Q13 · Straight Lines · OK · PDF page 29

Let the circumcentre of a triangle with vertices $A(a, 3)$, $B(b, 5)$ and $C(a, b)$, $ab > 0$ be $P(1, 1)$. If the line AP intersects the line BC at the point $Q(k_1, k_2)$, then $k_1 + k_2$ is equal to :

- **(A)** 2
- **(B)** $\dfrac{4}{7}$ ✅
- **(C)** $\dfrac{2}{7}$
- **(D)** 4

**Answer:** B

> ⚠️ The printed working reads the midpoint of BC as 'af/2'; it is (a - 1)/2, as typed here.

**Solution:**

<img src="images/jeemain-2022-07-29-s1-mat-q13/1.png" alt="Coordinate axes with the triangle ABC: A(a, 3) at the bottom, B(b, 5) at the top right and C(a, b) above A, so AC is vertical. P(1, 1) is the circumcentre; D is the midpoint of AC and E is the midpoint of BC, with right-angle marks at D and E where PD and PE meet the sides.">

$m_{AC} \to \infty$

$m_{PD} = 0$

$D\left(\dfrac{a + a}{2}, \dfrac{b + 3}{2}\right)$

$D\left(a, \dfrac{b + 3}{2}\right)$

$m_{PD} = 0$

$\dfrac{b + 3}{2} - 1 = 0$

$b + 3 - 2 = 0$

$b = -1$

$E\left(\dfrac{b + a}{2}, \dfrac{5 + b}{2}\right) = \left(\dfrac{a - 1}{2}, 2\right)$

$m_{CB} \cdot m_{EP} = -1$

$\left(\dfrac{5 - b}{b - a}\right) \cdot \left(\dfrac{2 - 1}{\frac{a - 1}{2} - 1}\right) = -1$

$\left(\dfrac{6}{-1 - a}\right)\left(\dfrac{2}{a - 3}\right) = -1$

$12 = (1 + a)(a - 3)$

$12 = a^2 - 3a + a - 3$

$\Rightarrow a^2 - 2a - 15 = 0$

$(a - 5)(a + 3) = 0$

$a = 5$ or $a = -3$

Given $ab > 0$

$a(-1) > 0$

$-a > 0$

$a < 0$

$a = -3$ Accept

AP line $A(-3, 3)$, $P(1, 1)$

$y - 1 = \left(\dfrac{3 - 1}{-3 - 1}\right)(x - 1)$

$-2y + 2 = x - 1$

$\Rightarrow x + 2y = 3$ ... (i)

Line BC $B(-1, 5)$, $C(-3, -1)$

$(y - 5) = \dfrac{6}{2}(x + 1)$

$y - 5 = 3x + 3$

$y = 3x + 8$ ... (ii)

Solving (i) & (ii)

$x + 2(3x + 8) = 3$

$\Rightarrow 7x + 16 = 3$

$7x = -13$

$x = -\dfrac{13}{7}$

$y = 3\left(-\dfrac{13}{7}\right) + 8 = \dfrac{-39 + 56}{7}$

$y = \dfrac{17}{7}$

$x + y = \dfrac{-13 + 17}{7} = \dfrac{4}{7}$


---

## Q14 · Vector Algebra · OK · PDF page 30

Let $\hat{a}$ and $\hat{b}$ be two unit vectors such that the angle between them is $\dfrac{\pi}{4}$. If $\theta$ is the angle between the vectors $(\hat{a} + \hat{b})$ and $(\hat{a} + 2\hat{b} + 2(\hat{a} \times \hat{b}))$, then the value of $164\cos^2\theta$ is equal to :

- **(A)** $90 + 27\sqrt{2}$ ✅
- **(B)** $45 + 18\sqrt{2}$
- **(C)** $90 + 3\sqrt{2}$
- **(D)** $54 + 90\sqrt{2}$

**Answer:** A

**Solution:**

$\hat{a} \wedge \hat{b} = \dfrac{\pi}{4} = \phi$

$\hat{a} \cdot \hat{b} = |\hat{a}||\hat{b}|\cos\phi$

$\hat{a} \cdot \hat{b} = \cos\phi = \dfrac{1}{\sqrt{2}}$

$\cos\theta = \dfrac{(\hat{a} + \hat{b}) \cdot (\hat{a} + 2\hat{b} + 2(\hat{a} \times \hat{b}))}{|\hat{a} + \hat{b}||\hat{a} + 2\hat{b} + 2(\hat{a} \times \hat{b})|}$

$|\hat{a} + \hat{b}|^2 = (\hat{a} + \hat{b}) \cdot (\hat{a} + \hat{b}) = 2 + 2\hat{a} \cdot \hat{b} = 2 + \sqrt{2}$

$\hat{a} \times \hat{b} = |\hat{a}||\hat{b}|\sin\phi\,\hat{n}$

$\hat{a} \times \hat{b} = \dfrac{\hat{n}}{\sqrt{2}}$ when $\hat{n}$ is vector $\perp\ \hat{a}$ and $\hat{b}$

Let $\vec{c} = \hat{a} \times \hat{b}$

We know $\vec{c} \cdot \vec{a} = 0$, $\vec{c} \cdot \vec{b} = 0$

$|\hat{a} + 2\hat{b} + 2\vec{c}|^2 = 1 + 4 + 4 \cdot \dfrac{1}{2} + 4\hat{a} \cdot \hat{b} + 8\vec{b} \cdot \vec{c} + 4\vec{c} \cdot \vec{a}$

$= 7 + \dfrac{4}{\sqrt{2}} = 7 + 2\sqrt{2}$

Now $(\hat{a} + \hat{b}) \cdot (\hat{a} + 2\hat{b} + 2\vec{c})$

$= |\hat{a}|^2 + 2\hat{a} \cdot \hat{b} + 0 + \hat{b} \cdot \hat{a} + 2|\hat{b}|^2 + 0$

$= 1 + \dfrac{2}{\sqrt{2}} + \dfrac{1}{\sqrt{2}} + 2$

$= 3 + \dfrac{3}{\sqrt{2}}$

$\cos\theta = \dfrac{3 + \frac{3}{\sqrt{2}}}{\sqrt{2 + \sqrt{2}}\sqrt{7 + 2\sqrt{2}}}$

$\cos^2\theta = \dfrac{9(\sqrt{2} + 1)^2}{2(2 + \sqrt{2})(7 + 2\sqrt{2})}$

$\cos^2\theta = \left(\dfrac{9}{2\sqrt{2}}\right)\dfrac{(\sqrt{2} + 1)}{(7 + 2\sqrt{2})}$

$164\cos^2\theta = \dfrac{(82)(9)}{\sqrt{2}} \cdot \dfrac{(\sqrt{2} + 1)}{(7 + 2\sqrt{2})} \cdot \dfrac{(7 - 2\sqrt{2})}{(7 - 2\sqrt{2})}$

$= \dfrac{(82)}{\sqrt{2}} \cdot \dfrac{(9)[7\sqrt{2} - 4 + 7 - 2\sqrt{2}]}{(41)}$

$= (9\sqrt{2})[5\sqrt{2} + 3]$

$= 90 + 27\sqrt{2}$


---

## Q15 · Integrals · OK · PDF page 31

If $f(\alpha) = \displaystyle\int_1^{\alpha} \dfrac{\log_{10} t}{1 + t}\,dt$, $\alpha > 0$, then $f(e^3) + f(e^{-3})$ is equal to :

- **(A)** 9
- **(B)** $\dfrac{9}{2}$
- **(C)** $\dfrac{9}{\log_e(10)}$
- **(D)** $\dfrac{9}{2\log_e(10)}$ ✅

**Answer:** D

> ⚠️ The printed working writes the limits of the last integral inconsistently (upper limit 3 for the t-integral, lower limit 1 for the r-integral); they are e^3 and 0, as typed here.

**Solution:**

$f(e^3) = \displaystyle\int_1^{e^3} \dfrac{\ell n\,t}{\ell n 10\,(1 + t)}\,dt$ ...(i)

$f(\alpha) = \displaystyle\int_1^{\alpha} \dfrac{\ell n\,t}{(\ell n 10)(1 + t)}\,dt$

$t = \dfrac{1}{x} \Rightarrow x = \dfrac{1}{t}$

$dt = \dfrac{-1}{x^2}\,dx$

$= \displaystyle\int_1^{1/\alpha} \dfrac{-\ell n x}{(\ell n 10)\left(1 + \frac{1}{x}\right)}\left(-\dfrac{1}{x^2}\right)dx$

$f(\alpha) = \dfrac{1}{\ell n 10}\displaystyle\int_1^{1/\alpha} \dfrac{\ell n x}{x(x + 1)}\,dx$

$f(e^{-3}) = \dfrac{1}{\ell n 10}\displaystyle\int_1^{e^3} \dfrac{\ell n\,t}{t(t + 1)}\,dt$ ...(ii)

Add (i) & (ii)

$f(e^3) + f(e^{-3}) = \left(\dfrac{1}{\ell n 10}\right)\displaystyle\int_1^{e^3} \dfrac{\ell n\,t}{(1 + t)}\left[1 + \dfrac{1}{t}\right]dt$

$= \left(\dfrac{1}{\ell n 10}\right)\displaystyle\int_1^{e^3} \dfrac{\ell n\,t}{t}\,dt$

$\ell n\,t = r$

$\dfrac{dt}{t} = dr$

$= \dfrac{1}{\ell n 10}\displaystyle\int_0^3 r\,dr$

$= \left(\dfrac{1}{\ell n 10}\right)\left(\dfrac{r^2}{2}\right)\Big|_0^3$

$= \left(\dfrac{1}{\log 10}\right)\left(\dfrac{9}{2}\right)$

$= \dfrac{9}{2\log_e 10}$


---

## Q16 · Application of Integrals · OK · PDF page 33

The area of the region $\{(x, y) : |x - 1| \le y \le \sqrt{5 - x^2}\}$ is equal to :

- **(A)** $\dfrac{5}{2}\sin^{-1}\left(\dfrac{3}{5}\right) - \dfrac{1}{2}$
- **(B)** $\dfrac{5\pi}{4} - \dfrac{3}{2}$
- **(C)** $\dfrac{3\pi}{4} + \dfrac{3}{2}$
- **(D)** $\dfrac{5\pi}{4} - \dfrac{1}{2}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2022-07-29-s1-mat-q16/1.png" alt="The upper half of the circle x squared plus y squared equals 5 about the origin O, with the lines from A(1, 0) to the points B(2, 1) and C(-1, 2) on the circle; the region lies above y = |x - 1| and below the circle, with D marked on the arc between C and B">

$|x - 1| \le y \le \sqrt{5 - x^2}$

When $|x - 1| = \sqrt{5 - x^2}$

$\Rightarrow (x - 1)^2 = 5 - x^2$

$\Rightarrow x^2 - x - 2 = 0$

$\Rightarrow x = 2, -1$

Required Area = Area of $\triangle ABC$ + Area of region BCD

$= \dfrac{1}{2}\begin{vmatrix} 1 & 0 & 1 \\ 2 & 1 & 1 \\ -1 & 2 & 1 \end{vmatrix} + \dfrac{\pi}{4}(\sqrt{5})^2 - \dfrac{1}{2}(\sqrt{5})^2$

$= \dfrac{5\pi}{4} - \dfrac{1}{2}$


---

## Q17 · Conic Sections · OK · PDF page 33

Let the focal chord of the parabola $P : y^2 = 4x$ along the line $L : y = mx + c,\ m > 0$ meet the parabola at the points M and N. Let the line L be a tangent to the hyperbola $H : x^2 - y^2 = 4$. If O is the vertex of P and F is the focus of H on the positive x-axis, then the area of the quadrilateral OMFN is :

- **(A)** $2\sqrt{6}$
- **(B)** $2\sqrt{14}$ ✅
- **(C)** $4\sqrt{6}$
- **(D)** $4\sqrt{14}$

**Answer:** B

> ⚠️ The printed working has a stray '111' in the denominator of the area step; it is omitted as it is only a typing slip (the area, 2 root 14, is as printed).

**Solution:**

<img src="images/jeemain-2022-07-29-s1-mat-q17/1.png" alt="The parabola y squared equals 4x with vertex O at the origin, opening right, and the line y = mx + c cutting it at M(x1, y1) above the axis and N(x2, y2) below, through the point (1, 0) on the axis; the focus F(2 root 2, 0) of the hyperbola is on the x-axis, and the quadrilateral OMFN is drawn with dashed sides">

$H : \dfrac{x^2}{4} - \dfrac{y^2}{4} = 1$

Focus $(ae, 0)$

$F(2\sqrt{2}, 0)$

Line $L : y = mx + c$ pass $(1, 0)$

$0 = m + c$ ...(i)

Line L is tangent to Hyperbola $\dfrac{x^2}{4} - \dfrac{y^2}{4} = 1$.

$c = \pm\sqrt{a^2 m^2 - \ell^2}$

$c = \pm\sqrt{4m^2 - 4}$

From (i), $-m = \pm\sqrt{4m^2 - 4}$

Squaring

$m^2 = 4m^2 - 4$

$4 = 3m^2$

$\dfrac{2}{\sqrt{3}} = m$ (as $m > 0$)

$c = -m$

$c = \dfrac{-2}{\sqrt{3}}$

$y = \dfrac{2x}{\sqrt{3}} - \dfrac{2}{\sqrt{3}}$

$y^2 = 4x$

$\Rightarrow \left(\dfrac{2x - 2}{\sqrt{3}}\right)^2 = 4x$

$\Rightarrow x^2 + 1 - 2x = 3x$

$\Rightarrow x^2 - 5x + 1 = 0$

$y^2 = 4\left[\dfrac{\sqrt{3}y + 2}{2}\right] = y^2 = 2\sqrt{3}\,y + 4$

$y^2 - 2\sqrt{3}\,y - 4 = 0$

Area $= \left|\dfrac{1}{2}\begin{vmatrix} 0 & x_1 & 2\sqrt{2} & x_2 & 0 \\ 0 & y_1 & 0 & y_2 & 0 \end{vmatrix}\right| = \left|\dfrac{1}{2}\left[-2\sqrt{2}y_1 + 2\sqrt{2}y_2\right]\right|$

$= \sqrt{2}\,|y_2 - y_1| = (\sqrt{2})\sqrt{12 + 16} = \sqrt{56}$

$= 2\sqrt{14}$


---

## Q18 · Continuity and Differentiability · OK · PDF page 33

The number of points, where the function $f : \mathbf{R} \to \mathbf{R}$, $f(x) = |x - 1|\cos|x - 2|\sin|x - 1| + (x - 3)|x^2 - 5x + 4|$, is <b>NOT</b> differentiable, is :

- **(A)** 1
- **(B)** 2 ✅
- **(C)** 3
- **(D)** 4

**Answer:** B

**Solution:**

$f(x) = |x - 1|\cos|x - 2|\sin|x - 1| + (x - 3)|x^2 - 5x + 4|$

$= |x - 1|\cos|x - 2|\sin|x - 1| + (x - 3)|x - 1||x - 4|$

$= |x - 1|\left[\cos|x - 2|\sin|x - 1| + (x - 3)|x - 4|\right]$

Non differentiable at $x = 1$ and $x = 4$.


---

## Q19 · Probability · OK · PDF page 35

Let $S = \{1, 2, 3, \ldots, 2022\}$. Then the probability, that a randomly chosen number n from the set S such that $\text{HCF}(n, 2022) = 1$, is :

- **(A)** $\dfrac{128}{1011}$
- **(B)** $\dfrac{166}{1011}$
- **(C)** $\dfrac{127}{337}$
- **(D)** $\dfrac{112}{337}$ ✅

**Answer:** D

> ⚠️ The printed working has typing slips in the set C (it lists 20222 for 2022 and says 1022 for 2022) and marks the already-counted elements by arrows; these are corrected here.

**Solution:**

Total number of elements $= 2022$

$2022 = 2 \times 3 \times 337$

$\text{HCF}(n, 2022) = 1$ is feasible when the value of 'n' and 2022 has no common factor.

A = Number which are divisible by 2 from $\{1, 2, 3, \ldots, 2022\}$

$n(A) = 1011$

B = Number which are divisible by 3 from $\{1, 2, 3, \ldots, 2022\}$

$n(B) = 674$

$A \cap B$ = Number which are divisible by 6 from $\{1, 2, 3, \ldots, 2022\}$

$6, 12, 18, \ldots, 2022$

$337 = n(A \cap B)$

$n(A \cup B) = n(A) + n(B) - n(A \cap B)$

$= 1011 + 674 - 337 = 1348$

C = Number which divisible by 337 from $\{1, \ldots, 2022\}$

$C = \{337, 674, 1011, 1348, 1685, 2022\}$

Of these, 674, 1011, 1348 and 2022 are already counted in Set $(A \cup B)$.

Total elements which are divisible by 2 or 3 or $337 = 1348 + 2 = 1350$

Favourable cases = Element which are neither divisible by 2, 3 or $337 = 2022 - 1350 = 672$

Required probability $= \dfrac{672}{2022} = \dfrac{112}{337}$


---

## Q20 · Application of Derivatives · OK · PDF page 35

Let $f(x) = 3^{(x^2 - 2)^3 + 4}$, $x \in \mathbf{R}$. Then which of the following statements are true ?

P : $x = 0$ is a point of local minima of f

Q : $x = \sqrt{2}$ is a point of inflection of f

R : $f'$ is increasing for $x > \sqrt{2}$

- **(A)** Only P and Q
- **(B)** Only P and R
- **(C)** Only Q and R
- **(D)** All, P, Q and R ✅

**Answer:** D

> ⚠️ The printed working says 'x = 6 is point of local min' (it is x = 0) and draws a sign line for f' that does not match f' = k x (x^2 - 2)^2 e^(...) (negative only for x < 0); both are corrected here. The final answer, option 4, is as printed.

**Solution:**

$f(x) = 81 \cdot 3^{(x^2 - 2)^3}$

$f'(x) = 81 \cdot 3^{(x^2 - 2)^3} \cdot \ell n\,3 \cdot 3(x^2 - 2)^2 \cdot 2x$

$= (81 \times 6)\,3^{(x^2 - 2)^3}\,x(x^2 - 2)^2\,\ell n\,3$

$f'(x)$ has the sign of $x$: negative for $x < 0$ and positive for $x > 0$, so $x = 0$ is a point of local min

$f'(x) = (486 \cdot \ell n 3)\,3^{(x^2 - 2)^3}\,x(x^2 - 2)^2$, that is $f'(x) = k\,g(x)$ with $k = 486\,\ell n 3$ and $g(x) = 3^{(x^2 - 2)^3}\,x(x^2 - 2)^2$

$g'(x) = 3^{(x^2 - 2)^3}(x^2 - 2)^2 + x \cdot 3^{(x^2 - 2)^3} \cdot 4x(x^2 - 2) + x(x^2 - 2)^2 \cdot 3^{(x^2 - 2)^3}\,\ell n 3 \cdot 3(x^2 - 2)^2 \cdot 2x$

$= 3^{(x^2 - 2)^3}(x^2 - 2)\left[x^2 - 2 + 4x^2 + 6x^2\,\ell n 3\,(x^2 - 2)^3\right]$

$g'(x) = 3^{(x^2 - 2)^3}(x^2 - 2)\left[5x^2 - 2 + 6x^2\,\ell n 3\,(x^2 - 2)^3\right]$

$f''(x) = k \cdot g'(x)$

$f''(\sqrt{2}) = 0,\ f''(\sqrt{2}^{\,+}) > 0,\ f''(\sqrt{2}^{\,-}) < 0$

$x = \sqrt{2}$ is point of inflection

$f''(x) > 0$ for $x > \sqrt{2}$ so $f'(x)$ is increasing.


---

## Q21 · Trigonometric Functions · OK · PDF page 36

Let $S = \{\theta \in (0, 2\pi) : 7\cos^2\theta - 3\sin^2\theta - 2\cos^2 2\theta = 2\}$. Then, the sum of roots of all the equations $x^2 - 2(\tan^2\theta + \cot^2\theta)x + 6\sin^2\theta = 0$, $\theta \in S$, is \_\_\_\_\_\_\_\_.


**Answer:** 16 (± 0)

**Solution:**

$7\cos^2\theta - 3\sin^2\theta - 2\cos^2 2\theta = 2$

$4\cos^2\theta + 3\cos 2\theta - 2\cos^2 2\theta = 2$

$2(1 + \cos 2\theta) + 3\cos 2\theta - 2\cos^2 2\theta = 2$

$2\cos^2 2\theta - 5\cos 2\theta = 0$

$\cos 2\theta(2\cos 2\theta - 5) = 0$

$\cos 2\theta = 0$

$2\theta = (2n + 1)\dfrac{\pi}{2}$

$\theta = (2n + 1)\dfrac{\pi}{4}$

$S = \left\{\dfrac{\pi}{4}, \dfrac{3\pi}{4}, \dfrac{5\pi}{4}, \dfrac{7\pi}{4}\right\}$

For all four values of $\theta$

$x^2 - 2(\tan^2\theta + \cot^2\theta)x + 6\sin^2\theta = 0$

$\Rightarrow x^2 - 4x + 3 = 0$

Sum of roots of all four equations $= 4 \times 4 = 16$.


---

## Q22 · Statistics · OK · PDF page 37

Let the mean and the variance of 20 observations $x_1, x_2, \ldots, x_{20}$ be 15 and 9, respectively. For $\alpha \in R$, if the mean of $(x_1 + \alpha)^2, (x_2 + \alpha)^2, \ldots, (x_{20} + \alpha)^2$ is 178, then the square of the maximum value of $\alpha$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 4 (± 0)

**Solution:**

$\sum x_i = 15 \times 20 = 300$ ...(i)

$\dfrac{\sum x_i^2}{20} - (15)^2 = 9$ ...(ii)

$\sum x_i^2 = 234 \times 20 = 4680$

$\dfrac{\sum(x_i + \alpha)^2}{20} = 178 \Rightarrow \sum(x_i + \alpha)^2 = 3560$

$\sum x_i^2 + 2\alpha\sum x_i + \sum\alpha^2 = 3560$

$4680 + 600\alpha + 20\alpha^2 = 3560$

$\Rightarrow \alpha^2 + 30\alpha + 56 = 0$

$\Rightarrow (\alpha + 28)(\alpha + 2) = 0$

$\alpha = -2, -28$

Square of maximum value of $\alpha$ is 4


---

## Q23 · Three Dimensional Geometry · OK · PDF page 37

Let a line with direction ratios $a, -4a, -7$ be perpendicular to the lines with direction ratios $3, -1, 2b$ and $b, a, -2$. If the point of intersection of the line $\dfrac{x + 1}{a^2 + b^2} = \dfrac{y - 2}{a^2 - b^2} = \dfrac{z}{1}$ and the plane $x - y + z = 0$ is $(\alpha, \beta, \gamma)$, then $\alpha + \beta + \gamma$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 10 (± 0)

> ⚠️ In the printed working the line '3a + 4a - 14b = 0' (the dot product with 3, -1, 2b, which gives a = 2b) is placed under the second perpendicularity condition; the results a = 2b, b^2 = 1 and the answer 10 are as printed.

**Solution:**

$(a, -4a, -7) \perp$ to $(3, -1, 2b)$

$a = 2b$ ...(i)

$(a, -4a, -7) \perp$ to $(b, a, -2)$

$3a + 4a - 14b = 0$

$ab - 4a^2 + 14 = 0$ ...(ii)

From Equations (i) and (ii)

$2b^2 - 16b^2 + 14 = 0$

$b^2 = 1$

$a^2 = 4b^2 = 4$

$\dfrac{x + 1}{5} = \dfrac{y - 2}{3} = \dfrac{z}{1} = k$

$\alpha = 5k - 1,\ \beta = 3k + 2,\ \gamma = k$

As $(\alpha, \beta, \gamma)$ satisfies $x - y + z = 0$

$5k - 1 - (3k + 2) + k = 0$

$k = 1$

$\therefore \alpha + \beta + \gamma = 9k + 1 = 10$


---

## Q24 · Sequences and Series · OK · PDF page 38

Let $a_1, a_2, a_3, \ldots$ be an A.P. If $\displaystyle\sum_{r=1}^{\infty} \dfrac{a_r}{2^r} = 4$, then $4a_2$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 16 (± 0)

**Solution:**

$S = \dfrac{a_1}{2} + \dfrac{a_2}{2^2} + \dfrac{a_3}{2^3} + \ldots$

$\dfrac{S}{2} = \dfrac{a_1}{2^2} + \dfrac{a_2}{2^3} + \ldots$

$\dfrac{S}{2} = \dfrac{a_1}{2} + d\left(\dfrac{1}{2^2} + \dfrac{1}{2^3} + \ldots\right)$

$\dfrac{S}{2} = \dfrac{a_1}{2} + d\left(\dfrac{\frac{1}{4}}{1 - \frac{1}{2}}\right)$

$\therefore S = a_1 + d = a_2 = 4$

or $4a_2 = 16$


---

## Q25 · Binomial Theorem · OK · PDF page 38

Let the ratio of the fifth term from the beginning to the fifth term from the end in the binomial expansion of $\left(\sqrt[4]{2} + \dfrac{1}{\sqrt[4]{3}}\right)^n$, in the increasing powers of $\dfrac{1}{\sqrt[4]{3}}$ be $\sqrt[4]{6} : 1$. If the sixth term from the beginning is $\dfrac{\alpha}{\sqrt[4]{3}}$, then $\alpha$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 84 (± 0)

**Solution:**

$\dfrac{T_5}{T_{n-3}} = \dfrac{{}^nC_4(2^{1/4})^{n-4}(3^{-1/4})^4}{{}^nC_{n-4}(2^{1/4})^4(3^{-1/4})^{n-4}} = \dfrac{\sqrt[4]{6}}{1}$

$\Rightarrow 2^{\frac{n-8}{4}}\,3^{\frac{n-8}{4}} = 6^{1/4}$

$\Rightarrow 6^{n-8} = 6$

$\Rightarrow n - 8 = 1 \Rightarrow n = 9$

$T_6 = {}^9C_5\,(2^{1/4})^4\,(3^{-1/4})^5 = \dfrac{84}{\sqrt[4]{3}}$

$\therefore \alpha = 84$


---

## Q26 · Probability · OK · PDF page 38

The number of matrices of order $3 \times 3$, whose entries are either 0 or 1 and the sum of all the entries is a prime number, is \_\_\_\_\_\_\_\_ .


**Answer:** 282 (± 0)

**Solution:**

$A = \begin{bmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{bmatrix}$, $a_{ij} \in \{0, 1\}$

$\sum a_{ij} = 2, 3, 5, 7$

Total matrix $= {}^9C_2 + {}^9C_3 + {}^9C_5 + {}^9C_7 = 282$


---

## Q27 · Determinants · OK · PDF page 39

Let $p$ and $p + 2$ be prime numbers and let

$\Delta = \begin{vmatrix} p! & (p + 1)! & (p + 2)! \\ (p + 1)! & (p + 2)! & (p + 3)! \\ (p + 2)! & (p + 3)! & (p + 4)! \end{vmatrix}$

Then the sum of the maximum values of $\alpha$ and $\beta$, such that $p^{\alpha}$ and $(p + 2)^{\beta}$ divide $\Delta$, is \_\_\_\_\_\_\_\_ .


**Answer:** 4 (± 0)

**Solution:**

$\Delta = \begin{vmatrix} p! & (p + 1)! & (p + 2)! \\ (p + 1)! & (p + 2)! & (p + 3)! \\ (p + 2)! & (p + 3)! & (p + 4)! \end{vmatrix}$

$\Delta = p!\,(p + 1)!\,(p + 2)!\begin{vmatrix} 1 & 1 & 1 \\ p + 1 & p + 2 & p + 3 \\ (p + 2)(p + 1) & (p + 3)(p + 2) & (p + 4)(p + 3) \end{vmatrix}$

$\Delta = 2p!\,(p + 1)!\,(p + 2)!$

Which is divisible by $p^{\alpha}$ & $(p + 2)^{\beta}$

$\therefore \alpha = 3,\ \beta = 1$


---

## Q28 · Sequences and Series · OK · PDF page 39

If $\dfrac{1}{2 \times 3 \times 4} + \dfrac{1}{3 \times 4 \times 5} + \dfrac{1}{4 \times 5 \times 6} + \ldots + \dfrac{1}{100 \times 101 \times 102} = \dfrac{k}{101}$, then $34k$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 286 (± 0)

**Solution:**

$\dfrac{1}{2 \cdot 3 \cdot 4} + \dfrac{1}{3 \cdot 4 \cdot 5} + \ldots + \dfrac{1}{100 \cdot 101 \cdot 102} = \dfrac{k}{101}$

$\dfrac{4 - 2}{2 \cdot 3 \cdot 4} + \dfrac{5 - 3}{3 \cdot 4 \cdot 5} + \ldots + \dfrac{102 - 100}{100 \cdot 101 \cdot 102} = \dfrac{2k}{101}$

$\dfrac{1}{2 \cdot 3} - \dfrac{1}{3 \cdot 4} + \dfrac{1}{3 \cdot 4} - \dfrac{1}{4 \cdot 5} + \ldots + \dfrac{1}{100 \cdot 101} - \dfrac{1}{101 \cdot 102} = \dfrac{2k}{101}$

$\dfrac{1}{2 \cdot 3} - \dfrac{1}{101 \cdot 102} = \dfrac{2k}{101}$

$\therefore 2k = \dfrac{101}{6} - \dfrac{1}{102}$

$\therefore 34k = 286$


---

## Q29 · Sets · OK · PDF page 39

Let $S = \{4, 6, 9\}$ and $T = \{9, 10, 11, \ldots, 1000\}$. If $A = \{a_1 + a_2 + \ldots + a_k : k \in N,\ a_1, a_2, a_3, \ldots, a_k \in S\}$, then the sum of all the elements in the set $T - A$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 11 (± 0)

**Solution:**

$S = \{4, 6, 9\}$, $T = \{9, 10, 11, \ldots, 1000\}$

$A = \{a_1 + a_2 + \ldots + a_k : k \in N\}$ & $a_i \in S$

Here by the definition of set 'A'

$A = \{a : a = 4x + 6y + 9z\}$

Except the element 11, every element of set T is of the form $4x + 6y + 9z$ for some $x, y, z \in W$

$\therefore T - A = \{11\}$


---

## Q30 · Conic Sections · OK · PDF page 40

Let the mirror image of a circle $c_1 : x^2 + y^2 - 2x - 6y + \alpha = 0$ in line $y = x + 1$ be $c_2 : 5x^2 + 5y^2 + 10gx + 10fy + 38 = 0$. If $r$ is the radius of circle $c_2$, then $\alpha + 6r^2$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 12 (± 0)

**Solution:**

Image of centre $c_1 \equiv (1, 3)$ in $x - y + 1 = 0$ is given by

$\dfrac{x_1 - 1}{1} = \dfrac{y_1 - 3}{-1} = \dfrac{-2(1 - 3 + 1)}{1^2 + 1^2}$

$\Rightarrow x_1 = 2,\ y_1 = 2$

$\therefore$ Centre of circle $c_2 \equiv (2, 2)$

$\therefore$ Equation of $c_2$ be $x^2 + y^2 - 4x - 4y + \dfrac{38}{5} = 0$

Now radius of $c_2$ is $\sqrt{4 + 4 - \dfrac{38}{5}} = \sqrt{\dfrac{2}{5}} = r$

$(\text{radius of } c_1)^2 = (\text{radius of } c_2)^2$

$\Rightarrow 10 - \alpha = \dfrac{2}{5} \Rightarrow \alpha = \dfrac{48}{5}$

$\therefore \alpha + 6r^2 = \dfrac{48}{5} + \dfrac{12}{5} = 12$
