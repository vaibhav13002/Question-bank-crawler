# 24 Jan 2023 Shift 1 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-01-24-s1/resonance_Mathematics.pdf`


---

## Q61 · Differential Equations · OK · PDF page 2

Let $y = y(x)$ be the solution of the differential equation $x^3\,dy + (xy - 1)\,dx = 0$, $x \gt 0$, $y\left(\frac{1}{2}\right) = 3 - e$. Then $y(1)$ is equal to .

- **(A)** $2 - e$
- **(B)** $e$
- **(C)** 1 ✅
- **(D)** 3

**Answer:** C

**Solution:**

$x^3\,dy + (xy - 1)\,dx = 0$, $y\left(\frac{1}{2}\right) = 3 - e$

$\frac{dy}{dx} = \frac{1 - xy}{x^3}$

$\frac{dy}{dx} + \frac{1}{x^2}\,y = \frac{1}{x^3}$

I.F. $= e^{\int \frac{1}{x^2}dx} = e^{-\frac{1}{x}}$

$y \cdot e^{-\frac{1}{x}} = \int \frac{1}{x^3}\,e^{-\frac{1}{x}}dx + C$, put $-\frac{1}{x} = t$, $\frac{1}{x^2}dx = dt$

$= \int -t\,e^t\,dt$

$= -\left(e^t(t - 1)\right) + C$

$y\,e^{-\frac{1}{x}} = -e^{-\frac{1}{x}}\left(\frac{-1}{x} - 1\right) + C$

$y = 1 + \frac{1}{x} + C e^{\frac{1}{x}}$

$3 - e = 1 + 2 + C \cdot e^2$

$C = -\frac{1}{e}$

$y = 1 + \frac{1}{x} - \frac{1}{e} \cdot e^{\frac{1}{x}}$

$y(1) = 1 + 1 - \frac{1}{e} \cdot e = 1$


---

## Q62 · Application of Integrals · OK · PDF page 2

The area enclosed by the curves $y^2 + 4x = 4$ and $y - 2x = 2$ is:

- **(A)** $\frac{23}{3}$
- **(B)** $\frac{22}{3}$
- **(C)** 9 ✅
- **(D)** $\frac{25}{3}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2023-01-24-s1-mat-q62/1.png" alt="Parabola y^2 + 4x = 4 and the line y - 2x = 2 meeting at (-3, -4) and (0, 2), with the parabola crossing the axes at (-1, 0), (1, 0), (0, 2) and (0, -2)">

Required area $= \int_{-3}^{0} \sqrt{4 - 4x}\,dx - \frac{1}{2}(2)(4) + \frac{1}{2}(1)(2) + 2\int_{0}^{1} \sqrt{4 - 4x}\,dx$

$= 2\int_{-3}^{0} \sqrt{1 - x}\,dx + 4\int_{0}^{1} \sqrt{1 - x}\,dx - 3$

$= -2 \times \frac{2}{3}\left[(1 - x)^{3/2}\right]_{-3}^{0} - 4\,\frac{2}{3}\left[(1 - x)^{3/2}\right]_{0}^{1} - 3$

$= -\frac{4}{3}(1 - 8) - \frac{8}{3}(0 - 1) - 3$

$= \frac{28}{3} + \frac{8}{3} - 3 = 9$


---

## Q63 · Probability · NEEDS_REVIEW · PDF page 3

Let $\Omega$ be the sample space and $A \subseteq \Omega$ be an event.

Given below are two statements:

(S1) : If $P(A) = 0$, then $A = \emptyset$

(S2) : If $P(A) = 1$, then $A = \Omega$

- **(A)** both (S1) and (S2) are true ✅
- **(B)** only (S1) is true
- **(C)** only (S2) is true
- **(D)** both (S1) and (S2) are false

**Answer:** A

> ⚠️ Check NTA's final key. For a general sample space both statements are false (an event of probability 0 need not be empty, e.g. a single point of a continuous space, or an outcome given probability 0), which is option (4); with the classical definition on a finite space of equally likely outcomes both are true, option (1), as the source keys it. Printed option (1) kept until checked.

**Solution:**

both (S1) and (S2) are true


---

## Q64 · Binomial Theorem · OK · PDF page 3

The value of $\sum_{r=0}^{22} {}^{22}C_r\,{}^{23}C_r$ is

- **(A)** ${}^{45}C_{24}$
- **(B)** ${}^{45}C_{23}$ ✅
- **(C)** ${}^{44}C_{23}$
- **(D)** ${}^{44}C_{22}$

**Answer:** B

**Solution:**

$\sum_{r=0}^{22} {}^{22}C_{22-r}\,{}^{23}C_r$

$= {}^{22+23}C_{22} = {}^{45}C_{22} = {}^{45}C_{23}$


---

## Q65 · Determinants · OK · PDF page 3

Let $\alpha$ be a root of the equation $(a - c)x^2 + (b - a)x + (c - b) = 0$ where a, b, c are distinct real numbers such that the matrix $\begin{vmatrix} \alpha^2 & \alpha & 1 \\ 1 & 1 & 1 \\ a & b & c \end{vmatrix}$ is singular. Then, the value of $\frac{(a - c)^2}{(b - a)(c - b)} + \frac{(b - a)^2}{(a - c)(c - b)} + \frac{(c - b)^2}{(a - c)(b - a)}$ is

- **(A)** 6
- **(B)** 3 ✅
- **(C)** 9
- **(D)** 12

**Answer:** B

**Solution:**

$\alpha$ is a root of the given quadratic equation

$(a - c)\alpha^2 + (b - a)\alpha + (c - b) = 0$ ......(1)

and the matrix $\begin{vmatrix} \alpha^2 & \alpha & 1 \\ 1 & 1 & 1 \\ a & b & c \end{vmatrix}$ is singular, so

$\Rightarrow \alpha^2(c - b) + \alpha(a - c) + (b - a) = 0$ .......(2)

both equations (1) and (2) are identical

$\frac{a - c}{c - b} = \frac{b - a}{a - c} = \frac{c - b}{b - a}$

$\frac{(a - c)^2}{(c - b)(b - a)} = 1$ ........(3)

$\frac{(b - a)^2}{(a - c)(c - b)} = 1$ ..........(4)

$\frac{(c - b)^2}{(a - c)(b - a)} = 1$ ..........(5)

by adding equations (3), (4) and (5) we get $\frac{(a - c)^2}{(b - a)(c - b)} + \frac{(b - a)^2}{(a - c)(c - b)} + \frac{(c - b)^2}{(a - c)(b - a)} = 3$


---

## Q66 · Limits and Derivatives · OK · PDF page 4

$\lim_{t \to 0}\left(1^{\frac{1}{\sin^2 t}} + 2^{\frac{1}{\sin^2 t}} + \ldots + n^{\frac{1}{\sin^2 t}}\right)^{\sin^2 t}$ is equal to

- **(A)** $n^2$
- **(B)** $n^2 + n$
- **(C)** $n$ ✅
- **(D)** $\frac{n(n + 1)}{2}$

**Answer:** C

**Solution:**

$\lim_{t \to 0}\left(n^{\frac{1}{\sin^2 t}}\right)^{\sin^2 t}\left[1 + \left(\frac{1}{n}\right)^{\operatorname{cosec}^2 t} + \left(\frac{2}{n}\right)^{\operatorname{cosec}^2 t} + \ldots + \left(\frac{n - 1}{n}\right)^{\operatorname{cosec}^2 t}\right]^{\sin^2 t}$

as $0 \lt \frac{1}{n} \lt 1$, so $\left(\frac{1}{n}\right)^{\infty} = 0$

So, $n\,[1 + 0]^0 = n$


---

## Q67 · Three Dimensional Geometry · OK · PDF page 4

The distance of the point $(-1, 9, -16)$ from the plane $2x + 3y - z = 5$ measured parallel to the line $\frac{x + 4}{3} = \frac{2 - y}{4} = \frac{z - 3}{12}$ is

- **(A)** $20\sqrt{2}$
- **(B)** 31
- **(C)** $13\sqrt{2}$
- **(D)** 26 ✅

**Answer:** D

**Solution:**

We find the equation of the line which is parallel to the line $\frac{x + 4}{3} = \frac{2 - y}{4} = \frac{z - 3}{12}$ and passes through the point $(-1, 9, -16)$.

So the line is $\frac{x + 1}{3} = \frac{y - 9}{-4} = \frac{z + 16}{12} = r$

$x = 3r - 1$

$y = 9 - 4r$

$z = 12r - 16$

The above point lies on the plane.

So, $2(3r - 1) + 3(9 - 4r) - (12r - 16) = 5$

$\Rightarrow -18r + 41 = 5$

$\Rightarrow 18r = 36$

$r = 2$

So the point is $(5, 1, 8)$

distance $= \sqrt{6^2 + (8)^2 + 24^2}$

$= \sqrt{36 + 64 + 576} = 26$


---

## Q68 · Determinants · OK · PDF page 5

Let N denote the number that turns up when a fair die is rolled. If the probability that the system of equations

$x + y + z = 1$

$2x + Ny + 2z = 2$

$3x + 3y + Nz = 3$

has unique solution is $\frac{k}{6}$, then the sum of value of k and all possible values of N is

- **(A)** 18
- **(B)** 19
- **(C)** 20 ✅
- **(D)** 21

**Answer:** C

**Solution:**

$N = \lbrace 1, 2, 3, 4, 5, 6\rbrace$

$\Delta \ne 0$ for unique solution

$\begin{vmatrix} 1 & 1 & 1 \\ 2 & N & 2 \\ 3 & 3 & N \end{vmatrix} \ne 0$

$1(N^2 - 6) - 1(2N - 6) + 1(6 - 3N) \ne 0$

$N^2 - 5N + 6 \ne 0$

$N \ne 2, 3$

So, we take only $N = \lbrace 1, 4, 5, 6\rbrace$

Probability $= \frac{4}{6}$

$K = 4$

required ans is $(1 + 4 + 5 + 6) + 4 = 20$


---

## Q69 · Continuity and Differentiability · OK · PDF page 5

Let $f(x) = \begin{cases} x^2 \sin\left(\frac{1}{x}\right), & x \ne 0 \\ 0, & x = 0 \end{cases}$

then at $x = 0$

- **(A)** f is continuous but not differentiable
- **(B)** f is continuous but f′ is not continuous ✅
- **(C)** f′ is continuous but not differentiable
- **(D)** f and f′ both are continuous

**Answer:** B

**Solution:**

at $x = 0$

LHD $= \lim_{h \to 0^+} \frac{f(0 - h) - f(0)}{-h} = \lim_{h \to 0^+} \frac{-h^2 \sin(1/h)}{-h} = \lim_{h \to 0} \frac{\sin(1/h)}{(1/h)} = 0$

RHD $= \lim_{h \to 0^+} \frac{f(0 + h) - f(0)}{h} = \lim_{h \to 0^+} \frac{h^2 \sin(1/h)}{h} = \lim_{h \to 0^+} \frac{\sin(1/h)}{1/h} = 0$

$\Rightarrow f(x)$ is continuous and differentiable at $x = 0$

Now $f'(x) = \begin{cases} 2x \sin(1/x) - \cos(1/x), & x \ne 0 \\ 0, & x = 0 \end{cases}$

clearly $f'(x)$ is discontinuous at $x = 0$


---

## Q70 · Vector Algebra · OK · PDF page 6

Let PQR be a triangle. The point A, B and C are on the sides QR, RP and PQ respectively such that $\frac{QA}{AR} = \frac{RB}{BP} = \frac{PC}{CQ} = \frac{1}{2}$. Then $\frac{\text{Area}(\triangle PQR)}{\text{Area}(\triangle ABC)}$ is equal to

- **(A)** 4
- **(B)** 3 ✅
- **(C)** 2
- **(D)** $\frac{5}{2}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2023-01-24-s1-mat-q70/1.png" alt="Triangle PQR with P at the origin, Q = a, R = b; C on PQ with PC = 1 and CQ = 2, A on QR with QA = 1 and AR = 2, B on RP with RB = 1 and BP = 2">

Let the position vectors of P, Q, R be $\vec{0}, \vec{a}$ and $\vec{b}$ respectively

$\Rightarrow$ P.V of C $= \frac{\vec{a}}{3}$, P.V of A $= \frac{2\vec{a} + \vec{b}}{3}$ and P.V of B $= \frac{2\vec{b}}{3}$

$\therefore \overrightarrow{CA} = \frac{\vec{a} + \vec{b}}{3}$ and $\overrightarrow{AB} = \frac{\vec{b} - 2\vec{a}}{3}$

$\triangle PQR = \frac{1}{2}\left|\overrightarrow{PQ} \times \overrightarrow{PR}\right| = \frac{1}{2}\left|\vec{a} \times \vec{b}\right|$

$\triangle ABC = \frac{1}{2}\left|\overrightarrow{CA} \times \overrightarrow{AB}\right| = \frac{1}{2}\left|\frac{(\vec{a} + \vec{b})}{3} \times \frac{(\vec{b} - 2\vec{a})}{3}\right| = \frac{1}{2}\left|\frac{\vec{a} \times \vec{b}}{3}\right|$

$= \frac{\triangle PQR}{\triangle ABC} = 3$


---

## Q71 · Sequences and Series · OK · PDF page 6

For the positive integers $p, q, r, x^{pq^2} = y^{qr} = z^{p^2 r}$ and $r = pq + 1$ such that $3, 3\log_y x, 3\log_z y, 7\log_x z$ are in A.P with common difference $\frac{1}{2}$. The $r - p - q$ is equal to

- **(A)** 6
- **(B)** 2 ✅
- **(C)** 12
- **(D)** $-6$

**Answer:** B

**Solution:**

Here

$\frac{3\log x}{\log y} - 3 = \frac{1}{2} \Rightarrow \frac{\log x}{\log y} = \frac{7}{6}$ ........(1)

$\Rightarrow \frac{3\log y}{\log z} - \frac{3\log x}{\log y} = \frac{1}{2} \Rightarrow \frac{\log y}{\log z} = \frac{4}{3}$ ........(2)

$\Rightarrow \frac{7\log z}{\log x} - \frac{3\log y}{\log z} = \frac{1}{2} \Rightarrow \frac{\log z}{\log x} = \frac{9}{14}$ ........(3)

Now by $x^{pq^2} = y^{qr} = z^{p^2 r}$

$pq^2 \log x = qr \log y = p^2 r \log z$ ......(4)

by equation (1), (2), (3) and (4)

$\frac{\log x}{\log y} = \frac{r}{pq} = \frac{7}{6}$ ......(5)

$\frac{\log y}{\log z} = \frac{p^2}{q} = \frac{4}{3}$ ......(6)

$\frac{\log z}{\log x} = \frac{q^2}{pr} = \frac{9}{14}$ ......(7)

$r = pq + 1$ (given) .......(8)

By solving equation (5), (6), (7) and (8) we get

$r = 7$, $p = 2$ and $q = 3$

So, $r - p - q = 7 - 2 - 3 = 2$


---

## Q72 · Inverse Trigonometric Functions · OK · PDF page 7

$\tan^{-1}\left(\frac{1 + \sqrt{3}}{3 + \sqrt{3}}\right) + \sec^{-1}\left(\sqrt{\frac{8 + 4\sqrt{3}}{6 + 3\sqrt{3}}}\right)$ is equal to:

- **(A)** $\frac{\pi}{2}$
- **(B)** $\frac{\pi}{4}$
- **(C)** $\frac{\pi}{6}$
- **(D)** $\frac{\pi}{3}$ ✅

**Answer:** D

**Solution:**

$E = \tan^{-1}\left(\frac{1 + \sqrt{3}}{\sqrt{3}(\sqrt{3} + 1)}\right) + \sec^{-1}\left(\frac{16 + 8\sqrt{3}}{12 + 6\sqrt{3}}\right)^{1/2}$

$\because \frac{16 + 8\sqrt{3}}{12 + 6\sqrt{3}} = \frac{4(\sqrt{3} + 1)^2}{(3 + \sqrt{3})^2}$

$\therefore \left(\frac{16 + 8\sqrt{3}}{12 + 6\sqrt{3}}\right)^{1/2} = \frac{2(\sqrt{3} + 1)}{3 + \sqrt{3}} = \frac{2}{\sqrt{3}}$

$E = \tan^{-1}\left(\frac{1}{\sqrt{3}}\right) + \sec^{-1}\left(\frac{2}{\sqrt{3}}\right) = \tan^{-1}\left(\frac{1}{\sqrt{3}}\right) + \cos^{-1}\left(\frac{\sqrt{3}}{2}\right)$

$E = \tan^{-1}\left(\frac{1}{\sqrt{3}}\right) + \cos^{-1}\left(\frac{\sqrt{3}}{2}\right)$

$= \frac{\pi}{6} + \frac{\pi}{6} = \frac{\pi}{3}$


---

## Q73 · Complex Numbers and Quadratic Equations · OK · PDF page 8

The equation $x^2 - 4x + [x] + 3 = x[x]$, where $[x]$ denotes the greatest integer function, has:

- **(A)** no solution
- **(B)** exactly two solutions in $(-\infty, \infty)$
- **(C)** a unique solution in $(-\infty, 1)$
- **(D)** a unique solution in $(-\infty, \infty)$ ✅

**Answer:** D

**Solution:**

$x^2 - x[x] - 4x + [x] + 3 = 0$

$x^2 - x[x] - (x - [x]) - 3(x - 1) = 0$

$x(x - [x]) - 1(x - [x]) - 3(x - 1) = 0$

$(x - 1)(x - [x]) - 3(x - 1) = 0$

$(x - 1)(x - [x] - 3) = 0$

$\Rightarrow x = 1$ as $\lbrace x\rbrace \ne 3$


---

## Q74 · Complex Numbers and Quadratic Equations · OK · PDF page 8

Let $p, q \in \mathbb{R}$ and $(1 - \sqrt{3}i)^{200} = 2^{199}(p + iq)$, $i = \sqrt{-1}$ then $p + q + q^2$ and $p - q + q^2$ are roots of the equation

- **(A)** $x^2 - 4x + 1 = 0$ ✅
- **(B)** $x^2 + 4x + 1 = 0$
- **(C)** $x^2 - 4x - 1 = 0$
- **(D)** $x^2 + 4x - 1 = 0$

**Answer:** A

**Solution:**

$2^{200}\left(\cos\frac{\pi}{3} - i\sin\frac{\pi}{3}\right)^{200} = 2^{200}\left(\cos\frac{200\pi}{3} - i\sin\frac{200\pi}{3}\right)$

$= 2^{200}\left(\cos\frac{2\pi}{3} - i\sin\frac{2\pi}{3}\right)$

$= 2^{200}\left(-\frac{1}{2} - \frac{\sqrt{3}i}{2}\right)$

$= 2^{199}\left(-1 - \sqrt{3}i\right) \Rightarrow p = -1,\ q = -\sqrt{3}$

roots are $(p - q + q^2,\ p + q + q^2) = \left(2 + \sqrt{3},\ 2 - \sqrt{3}\right)$

equation is $x^2 - 4x + 1 = 0$


---

## Q75 · Matrices · OK · PDF page 8

If A and B are two non-zero $n \times n$ matrices such that $A^2 + B = A^2 B$, then

- **(A)** $A^2 = I$ or $B = I$
- **(B)** $A^2 B = BA^2$ ✅
- **(C)** $AB = I$
- **(D)** $A^2 B = I$

**Answer:** B

**Solution:**

$A^2 + B = A^2 B$

$A^2 - A^2 B + B = 0$

$A^2(I - B) + B - I = -I$

$A^2(I - B) - (I - B) = -I$

$(A^2 - I)(B - I) = I = (B - I)(A^2 - I)$

$A^2 B - B - A^2 + I = BA^2 - B - A^2 + I$

$A^2 B = BA^2$


---

## Q76 · Conic Sections · OK · PDF page 9

Let a tangent to the curve $y^2 = 24x$ meet the curve $xy = 2$ at points A and B. Then the mid points of such line segments AB lie on a parabola with the

- **(A)** length of latus rectum $\frac{3}{2}$
- **(B)** length of latus rectum 2
- **(C)** directrix $4x = 3$ ✅
- **(D)** directrix $4x = -3$

**Answer:** C

**Solution:**

<img src="images/jeemain-2023-01-24-s1-mat-q76/1.png" alt="The parabola y^2 = 24x and the curve xy = 2, with a tangent to the parabola meeting xy = 2 at A and B">

$y^2 = 24x$ ..................... (1)

$xy = 2$ ..................... (2)

let mid-point of chord AB of $xy = 2$ be $M(x_1, y_1)$

$\therefore$ equation of AB be $T = S_1$

$\frac{x(y_1) + y(x_1)}{2} - 2 = x_1 y_1 - 2$

$\Rightarrow x(y_1) + y(x_1) = 2x_1 y_1 \Rightarrow y(x_1) = -x(y_1) + 2x_1 y_1$

$\Rightarrow y = x\left(\frac{-y_1}{x_1}\right) + 2y_1$ $\ldots$(3)

$\because$ (3) is tangent to (1)

$\therefore c = \frac{a}{m} \Rightarrow 2y_1 = -\frac{6x_1}{y_1}$

$\therefore y_1^2 = -3x_1$

$\therefore$ locus of mid-point $M(x_1, y_1)$ is

$y^2 = -3x$

length of latus rectum $= 3$

Directrix $\Rightarrow x = a$

$x = \frac{3}{4} \Rightarrow 4x = 3$


---

## Q77 · Three Dimensional Geometry · OK · PDF page 10

The distance of the point $(7, -3, -4)$ from the plane passing through the points $(2, -3, 1)$, $(-1, 1, -2)$ and $(3, -4, 2)$ is

- **(A)** $5\sqrt{2}$ ✅
- **(B)** $4\sqrt{2}$
- **(C)** 4
- **(D)** 5

**Answer:** A

**Solution:**

Let $P(2, -3, 1)$, $Q(-1, 1, -2)$ and $R(3, -4, 2)$.

$\vec{n} = \overrightarrow{QP} \times \overrightarrow{QR} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & -4 & 3 \\ 4 & -5 & 4 \end{vmatrix}$

$= \hat{i}(-16 + 15) - \hat{j}(12 - 12) + \hat{k}(-15 + 16)$

$= -\hat{i} + 0\hat{j} + \hat{k}$

So equation of plane

$-1(x + 1) - 0(y - 1) + 1(z + 2) = 0$

$-x + z + 1 = 0$

$\therefore$ distance $= \frac{|-7 - 4 + 1|}{\sqrt{2}} = \frac{10}{\sqrt{2}} = 5\sqrt{2}$


---

## Q78 · Sets · OK · PDF page 10

The compound statement $(\sim(P \wedge Q)) \vee ((\sim P) \wedge Q) \Rightarrow ((\sim P) \wedge (\sim Q))$ is equivalent to

- **(A)** $((\sim P) \vee Q) \wedge ((\sim Q) \vee P)$ ✅
- **(B)** $(\sim Q) \vee P$
- **(C)** $((\sim P) \vee Q) \wedge (\sim Q)$
- **(D)** $(\sim P) \vee Q$

**Answer:** A

> ⚠️ Fourth and fifth lines of the printed working do not follow from the line before them; the final equivalence (P and Q equivalent) is correct.

**Solution:**

$(\sim(P \wedge Q)) \vee ((\sim P) \wedge Q) \Rightarrow ((\sim P) \wedge (\sim Q))$

$(\sim P \vee \sim Q) \vee (\sim P \wedge Q) \Rightarrow ((\sim P) \wedge (\sim Q))$

$[(\sim P \vee \sim Q) \vee (\sim P)] \wedge [(\sim P \vee \sim Q) \vee Q] \Rightarrow ((\sim P) \wedge (\sim Q))$

$(\sim P \vee \sim P) \vee (\sim Q \vee \sim P) \Rightarrow ((\sim P) \wedge (\sim Q))$

$\sim P \vee \sim Q \vee \sim P \Rightarrow ((\sim P) \wedge (\sim Q))$ $[\because a \Rightarrow b = \sim a \vee b]$

$\sim(\sim P \vee \sim Q) \vee ((\sim P) \wedge (\sim Q))$

$(P \wedge Q) \vee (\sim P \wedge \sim Q)$

$[(P \wedge Q) \vee \sim P] \wedge [(P \wedge Q) \vee \sim Q]$

$[(P \vee \sim P) \wedge (Q \vee \sim P)] \wedge [(P \vee \sim Q) \wedge (Q \vee \sim Q)]$

$(Q \vee \sim P) \wedge (P \vee \sim Q)$

$((\sim P) \vee Q) \wedge ((\sim Q) \vee P)$ Ans.


---

## Q79 · Relations and Functions · OK · PDF page 11

The relation $R = \lbrace(a, b) : \gcd(a, b) = 1;\ 2a \ne b;\ a, b \in \mathbb{Z}\rbrace$ is:

- **(A)** reflexive but not symmetric
- **(B)** transitive but not reflexive
- **(C)** symmetric but not transitive
- **(D)** neither symmetric nor transitive ✅

**Answer:** D

> ⚠️ The source's working ignores the condition 2a ≠ b: (2, 1) is in R but (1, 2) is not, so R is not symmetric, and (2, 3), (3, 2) in R with (2, 2) not in R shows it is not transitive. Answer option (4); the symmetry step of the solution is corrected and the transitivity check added.

**Solution:**

(1) Reflexive

Let $a \in \mathbb{Z}$

$aRa \Rightarrow \gcd(a, a) = a$

$\Rightarrow$ R is not reflexive

(2) Let $a, b \in \mathbb{Z}$ and $aRb$

So, $aRb \Rightarrow \gcd(a, b) = 1$

But $2 \cdot 2 \ne 1$ and $\gcd(2, 1) = 1$, so $(2, 1) \in R$, while $2 \cdot 1 = 2$, so $(1, 2) \notin R$ $\Rightarrow$ R is not symmetric

(3) $(2, 3) \in R$ and $(3, 2) \in R$, but $\gcd(2, 2) = 2$, so $(2, 2) \notin R$ $\Rightarrow$ R is not transitive

Hence R is neither symmetric nor transitive.


---

## Q80 · Vector Algebra · OK · PDF page 11

Let $\vec{u} = \hat{i} - \hat{j} - 2\hat{k}$, $\vec{v} = 2\hat{i} + \hat{j} - \hat{k}$, $\vec{v} \cdot \vec{w} = 2$ and $\vec{v} \times \vec{w} = \vec{u} + \lambda\vec{v}$. Then $\vec{u} \cdot \vec{w}$ is equal to

- **(A)** 1 ✅
- **(B)** 2
- **(C)** $\frac{3}{2}$
- **(D)** $-\frac{2}{3}$

**Answer:** A

> ⚠️ The source keys option (3) but its own working, which is correct, gives u·w = -2λ = 1 with λ = -1/2: option (1).

**Solution:**

Given $\vec{v} \times \vec{w} = \vec{u} + \lambda\vec{v}$

$(\vec{v} \times \vec{w}) \cdot \vec{v} = \vec{u} \cdot \vec{v} + \lambda\vec{v} \cdot \vec{v}$

$0 = \vec{u} \cdot \vec{v} + \lambda|\vec{v}|^2$

$\lambda = -\left(\frac{\vec{u} \cdot \vec{v}}{|\vec{v}|^2}\right) = -\left(\frac{2 - 1 + 2}{6}\right) = -\frac{1}{2}$

Now, $(\vec{v} \times \vec{w}) \cdot \vec{w} = \vec{u} \cdot \vec{w} + \lambda\vec{v} \cdot \vec{w}$

$\Rightarrow 0 = \vec{u} \cdot \vec{w} + 2\lambda \Rightarrow \vec{u} \cdot \vec{w} = -2\lambda$

$\Rightarrow \vec{u} \cdot \vec{w} = -2\left(-\frac{1}{2}\right) = 1$


---

## Q81 · Complex Numbers and Quadratic Equations · OK · PDF page 11

Let $\lambda \in \mathbb{R}$ and let the equation E be $|x|^2 - 2|x| + |\lambda - 3| = 0$. Then the largest element in the set $S = \lbrace x + \lambda : x \text{ is an integer solution of E}\rbrace$ is


**Answer:** 5 (± 0)

**Solution:**

$|x| = \frac{2 \pm \sqrt{4 - 4|\lambda - 3|}}{2 \times 1}$

$|x| = 1 \pm \sqrt{1 - |\lambda - 3|}$

$1 - |\lambda - 3| \ge 0$

$|\lambda - 3| \le 1$

$-1 \le \lambda - 3 \le 1$

$2 \le \lambda \le 4$

here x is an integer so, possible value of $\lambda = 2, 3, 4$

for $\lambda = 3 \Rightarrow |x| = 2, 0 \Rightarrow x = \pm 2, 0$

$\lambda = 2 \Rightarrow |x| = 1, \Rightarrow x = \pm 1$

$\lambda = 4 \Rightarrow |x| = 1, \Rightarrow x = \pm 1$

So, $S = \lbrace 5, 1, 3\rbrace$

hence largest element of S is 5


---

## Q82 · Permutations and Combinations · OK · PDF page 12

A boy needs to select five courses from 12 available courses, out of which 5 courses are language course. If he can choose at most 2 language courses, then the number of ways he can choose five courses is


**Answer:** 546 (± 0)

**Solution:**

Required number of ways to select $= {}^7C_5 \cdot {}^5C_0 + {}^7C_4 \cdot {}^5C_1 + {}^7C_3 \cdot {}^5C_2$

$= 21 + 175 + 350$

$= 546$


---

## Q83 · Integrals · OK · PDF page 12

The value of $\frac{8}{\pi}\int_0^{\pi/2} \frac{(\cos x)^{2023}}{(\sin x)^{2023} + (\cos x)^{2023}}\,dx$ is


**Answer:** 2 (± 0)

**Solution:**

$I = \frac{8}{\pi}\int_0^{\pi/2} \frac{(\cos x)^{2023}}{(\cos x)^{2023} + (\sin x)^{2023}}\,dx$ ......(i)

Applying $\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx$, we get

$I = \frac{8}{\pi}\int_0^{\pi/2} \frac{(\sin x)^{2023}}{(\sin x)^{2023} + (\cos x)^{2023}}\,dx$ .......(ii)

add (i) and (ii), we get

$2I = \frac{8}{\pi}\int_0^{\pi/2} (1)\,dx = \frac{8}{\pi}\left(\frac{\pi}{2}\right)$

$\therefore I = 2$


---

## Q84 · Three Dimensional Geometry · OK · PDF page 13

The shortest distance between the lines $\frac{x - 2}{3} = \frac{y + 1}{2} = \frac{z - 6}{2}$ and $\frac{x - 6}{3} = \frac{1 - y}{2} = \frac{z + 8}{0}$ is equal to


**Answer:** 14 (± 0)

**Solution:**

Line $L_1$ passes through $A(2, -1, 6)$ with $\vec{p} = 3\hat{i} + 2\hat{j} + 2\hat{k}$; line $L_2$ passes through $B(6, 1, -8)$ with $\vec{q} = 3\hat{i} - 2\hat{j} + 0\hat{k}$.

Required shortest distance $= \left|\frac{\overrightarrow{AB} \cdot (\vec{p} \times \vec{q})}{|\vec{p} \times \vec{q}|}\right|$

$\because \vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 2 & 2 \\ 3 & -2 & 0 \end{vmatrix}$

$= \hat{i}(4) - \hat{j}(-6) + \hat{k}(-12)$

$= 4\hat{i} + 6\hat{j} - 12\hat{k}$

$\because \overrightarrow{AB} = 4\hat{i} + 2\hat{j} - 14\hat{k}$

$\therefore$ Distance $= \left|\frac{16 + 12 + 168}{\sqrt{16 + 36 + 144}}\right| = \frac{196}{14} = 14$ Ans.


---

## Q85 · Sequences and Series · OK · PDF page 13

The 4<sup>th</sup> term of GP is 500 and its common ratio is $\frac{1}{m}$, $m \in \mathbb{N}$. Let $S_n$ denote the sum of the first n terms of this GP. If $S_6 \gt S_5 + 1$ and $S_7 \lt S_6 + \frac{1}{2}$, then the number of possible values of m is


**Answer:** 12 (± 0)

**Solution:**

Given 4<sup>th</sup> term of GP $= 500$

C.R. $= \frac{1}{m}$

$\frac{a}{m^3} = 500$ $\ldots$(1)

$S_n = \frac{a\left[\left(\frac{1}{m}\right)^n - 1\right]}{\frac{1}{m} - 1}$

$S_n = \frac{a(1 - m^n)}{m^n \cdot \frac{(1 - m)}{m}}$

$S_n = \frac{a(1 - m^n)}{m^{n-1}(1 - m)}$

$S_6 \gt S_5 + 1$

$\frac{a(1 - m^6)}{m^5(1 - m)} \gt \frac{a(1 - m^5)}{m^4(1 - m)} + 1$

$a - am^6 \gt m^5 - m^6 + am - am^6$

$a(1 - m) \gt m^5(1 - m)$

$a \gt m^5$ $\ldots$ (2)

$S_7 \lt S_6 + \frac{1}{2}$

$\frac{a(1 - m^7)}{m^6(1 - m)} \lt \frac{a(1 - m^6)}{m^5(1 - m)} + \frac{1}{2}$

$a - am^7 \lt am - am^7 + \frac{1}{2}m^6 - \frac{m^7}{2}$

$a(1 - m) \lt \frac{1}{2}m^6(1 - m)$

$a \lt \frac{m^6}{2}$ $\ldots$(3)

So $m^5 \lt a \lt \frac{m^6}{2}$ $\ldots$ (4)

$m^2 \lt \frac{a}{m^3} \lt \frac{m^3}{2}$

$m^2 \lt 500 \lt \frac{m^3}{2}$

$m \in [11, 22]$

so, no. of possible value of m is 12


---

## Q86 · Conic Sections · OK · PDF page 14

Let C be the largest circle centred at $(2, 0)$ and inscribed in the ellipse $\frac{x^2}{36} + \frac{y^2}{16} = 1$. If $(1, \alpha)$ lies on C, then $10\alpha^2$ is equal to ..........


**Answer:** 118 (± 0)

**Solution:**

<img src="images/jeemain-2023-01-24-s1-mat-q86/1.png" alt="Ellipse x^2/36 + y^2/16 = 1 with the circle centred at (2, 0) touching it at P(6cosθ, 4sinθ)">

equation of ellipse $\frac{x^2}{36} + \frac{y^2}{16} = 1$

$\frac{x}{18} + \frac{yy'}{8} = 0$

$y' = \frac{-x}{18} \cdot \frac{8}{y}$

$Y_N = \frac{9y}{4x} = 9 \cdot \frac{4\sin\theta}{4 \cdot 6\cos\theta} = \frac{3\sin\theta}{2\cos\theta}$

$Y_N(\text{Slope}) = \frac{4\sin\theta}{6\cos\theta - 2} = \frac{2\sin\theta}{3\cos\theta - 1}$

$\frac{3}{2}\frac{\sin\theta}{\cos\theta} = \frac{2\sin\theta}{3\cos\theta - 1}$

$\cos\theta = \frac{3}{5}$

$P : \left(\frac{18}{5}, \frac{16}{5}\right)$

$S = \sqrt{\left(\frac{8}{5}\right)^2 + \left(\frac{16}{5}\right)^2}$

Now $(x - 2)^2 + y^2 = r^2$

$(1, \alpha) \rightarrow 1 + \alpha^2 = \frac{8^2}{5^2} + \frac{16^2}{5^2} = 12.8$

$\alpha^2 = 11.8$

$10\alpha^2 = 118$


---

## Q87 · Conic Sections · OK · PDF page 15

Let a tangent to the curve $9x^2 + 16y^2 = 144$, intersects the coordinate axes at A and B. Then the minimum length of the line segment AB is


**Answer:** 7 (± 0)

**Solution:**

$\frac{x^2}{16} + \frac{y^2}{9} = 1$

Equation of tangent $\frac{x}{4}\cos\theta + \frac{y}{3}\sin\theta = 1$

$A(4\sec\theta, 0)$, $B(0, 3\operatorname{cosec}\theta)$

$AB = \sqrt{16\sec^2\theta + 9\operatorname{cosec}^2\theta} = \sqrt{25 + (4\tan\theta - 3\cot\theta)^2 + 24} \ge \sqrt{49} \ge 7$

$AB_{\min} = 7$


---

## Q88 · Binomial Theorem · OK · PDF page 15

Suppose $\sum_{r=0}^{2023} r^2 \cdot {}^{2023}C_r = 2023 \times \alpha \times 2^{2022}$. Then the value of $\alpha$ is


**Answer:** 1012 (± 0)

**Solution:**

$\sum r \cdot r\,{}^{2023}C_r = \sum r \cdot (2023)\,{}^{2022}C_{r-1}$

$= 2023\sum r \cdot {}^{2022}C_{r-1}$

$= 2023\left(\sum_{1}^{2023}(r - 1)\,{}^{2022}C_{r-1} + {}^{2022}C_{r-1}\right)$

$= 2023\left(\left(\sum_{r=2}^{2023}(2022)\,{}^{2021}C_{r-2}\right) + \sum_{r=1}^{2023}{}^{2022}C_{r-1}\right) = 2023\left(2022 \cdot 2^{2021} + 2^{2022}\right)$

$= 2^{2022} \cdot 2023(1011 + 1)$ $= 2^{2022}(1012)(2023)$

$\therefore \alpha = 1012$


---

## Q89 · Integrals · OK · PDF page 16

The value of $12\int_0^3 \left|x^2 - 3x + 2\right|\,dx$ is


**Answer:** 22 (± 0)

**Solution:**

$I = \int_0^3 |(x - 1)(x - 2)|\,dx$

$I = \int_0^1 (x^2 - 3x + 2)\,dx + \int_1^2 (-x^2 + 3x - 2)\,dx + \int_2^3 (x^2 - 3x + 2)\,dx$

$= \left[\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right]_0^1 - \left[\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right]_1^2 + \left[\frac{x^3}{3} - \frac{3x^2}{2} + 2x\right]_2^3$

$= 2\left(\frac{1}{3} - \frac{3}{2} + 2\right) - 2\left(\frac{8}{3} - \frac{12}{2} + 4\right) + \left(\frac{27}{3} - \frac{27}{2} + 6\right)$

$= \frac{2}{3} - \frac{6}{2} + 4 - \frac{16}{3} + \frac{24}{2} - 8 + \frac{27}{3} - \frac{27}{2} + 6$

$= \frac{13}{3} - \frac{9}{2} + 2$

$= \frac{26 - 27}{6} + 2 = \frac{11}{6}$

$\Rightarrow 12I = 12 \times \frac{11}{6} = 22$


---

## Q90 · Permutations and Combinations · OK · PDF page 16

The number of 9 digit numbers, that can be formed using all the digits of the number 123412341 so that the even digits occupy only even places, is


**Answer:** 60 (± 0)

**Solution:**

Four even digits at four places in $\frac{4!}{2!\,2!} = 6$ ways

Five odd digits at odd places $= \frac{5!}{3!\,2!} = 10$ ways

Required number of numbers $= 60$ ways.
