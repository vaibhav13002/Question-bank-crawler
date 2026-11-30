# 27 Aug 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-08-27-s1/careerpoint_que_1733312665.pdf`


---

## Q61 · Sequences and Series · OK · PDF page 7

If $0 \lt x \lt 1$, then $\frac{3}{2}x^2 + \frac{5}{3}x^3 + \frac{7}{4}x^4 + \ldots$, is equal to :

- **(A)** $x\left(\frac{1 + x}{1 - x}\right) + \log_e(1 - x)$ ✅
- **(B)** $x\left(\frac{1 - x}{1 + x}\right) + \log_e(1 - x)$
- **(C)** $\frac{1 - x}{1 + x} + \log_e(1 - x)$
- **(D)** $\frac{1 + x}{1 - x} + \log_e(1 - x)$

**Answer:** A

> ⚠️ The printed working has sign slips in its last lines (it shows $-\ln(1-x)$); the correct sum is $\frac{x(1+x)}{1-x} + \ln(1-x)$, which is option (1), as the answer key says.

**Solution:**

Let $t = \frac{3}{2}x^2 + \frac{5}{3}x^3 + \frac{7}{4}x^4 + \ldots\infty$

$= \left(2 - \frac{1}{2}\right)x^2 + \left(2 - \frac{1}{3}\right)x^3 + \left(2 - \frac{1}{4}\right)x^4 + \ldots\infty$

$= 2\left(x^2 + x^3 + x^4 + \ldots\infty\right) - \left(\frac{x^2}{2} + \frac{x^3}{3} + \frac{x^4}{4} + \ldots\infty\right)$

$= \frac{2x^2}{1 - x} - \left(-\ln(1 - x) - x\right)$

$\Rightarrow t = \frac{2x^2}{1 - x} + x + \ln(1 - x)$

$\Rightarrow t = \frac{x(1 + x)}{1 - x} + \ln(1 - x)$


---

## Q62 · Sequences and Series · OK · PDF page 8

If for $x, y \in \mathbb{R}$, $x \gt 0$, $y = \log_{10}x + \log_{10}x^{1/3} + \log_{10}x^{1/9} + \ldots$ upto $\infty$ terms and $\frac{2 + 4 + 6 + \ldots + 2y}{3 + 6 + 9 + \ldots + 3y} = \frac{4}{\log_{10}x}$, then the ordered pair $(x, y)$ is equal to :

- **(A)** $(10^6, 6)$
- **(B)** $(10^4, 6)$
- **(C)** $(10^2, 3)$
- **(D)** $(10^6, 9)$ ✅

**Answer:** D

**Solution:**

$\frac{2(1 + 2 + 3 + \ldots + y)}{3(1 + 2 + 3 + \ldots + y)} = \frac{4}{\log_{10}x}$

$\Rightarrow \log_{10}x = 6 \Rightarrow x = 10^6$

Now,

$y = \log_{10}x + \log_{10}x^{1/3} + \log_{10}x^{1/9} + \ldots\infty$

$= \left(1 + \frac{1}{3} + \frac{1}{9} + \ldots\infty\right)\log_{10}x$

$= \frac{1}{1 - \frac{1}{3}}\log_{10}x = 9$

so, $(x, y) = (10^6, 9)$


---

## Q63 · Straight Lines · OK · PDF page 8

Let A be a fixed point $(0, 6)$ and B be a moving point $(2t, 0)$. Let M be the mid-point of AB and the perpendicular bisector of AB meets the y-axis at C. The locus of the mid-point P of MC is :

- **(A)** $3x^2 - 2y - 6 = 0$
- **(B)** $3x^2 + 2y - 6 = 0$
- **(C)** $2x^2 - 3y - 6 = 0$
- **(D)** $2x^2 + 3y - 9 = 0$ ✅

**Answer:** D

> ⚠️ The printed working says "option (3)" but the printed answer key and the working's own result $2x^2 + 3y - 9 = 0$ give option (4).

**Solution:**

$A(0, 6)$ and $B(2t, 0)$

<img src="images/jeemain-2021-08-27-s1-mat-q63/1.png" alt="segment AB with A(0, 6) on the left and B on the right; its mid-point M(t, 3) lies on the vertical perpendicular bisector; the slope of AB is -3/t">

Perpendicular bisector of AB is

$(y - 3) = \frac{t}{3}(x - t)$

so, $C = \left(0, 3 - \frac{t^2}{3}\right)$

Let P be $(h, k)$

$h = \frac{t}{2}$; $k = \left(3 - \frac{t^2}{6}\right)$

$\Rightarrow k = 3 - \frac{4h^2}{6} \Rightarrow 2x^2 + 3y - 9 = 0$ option (4)


---

## Q64 · Inverse Trigonometric Functions · OK · PDF page 8

If $(\sin^{-1}x)^2 - (\cos^{-1}x)^2 = a$; $0 \lt x \lt 1$, $a \neq 0$, then the value of $2x^2 - 1$ is :

- **(A)** $\cos\left(\frac{4a}{\pi}\right)$
- **(B)** $\sin\left(\frac{2a}{\pi}\right)$ ✅
- **(C)** $\cos\left(\frac{2a}{\pi}\right)$
- **(D)** $\sin\left(\frac{4a}{\pi}\right)$

**Answer:** B

**Solution:**

Given $a = (\sin^{-1}x)^2 - (\cos^{-1}x)^2$

$= (\sin^{-1}x + \cos^{-1}x)(\sin^{-1}x - \cos^{-1}x)$

$= \frac{\pi}{2}\left(\frac{\pi}{2} - 2\cos^{-1}x\right)$

$\Rightarrow 2\cos^{-1}x = \frac{\pi}{2} - \frac{2a}{\pi}$

$\Rightarrow \cos^{-1}(2x^2 - 1) = \left(\frac{\pi}{2} - \frac{2a}{\pi}\right)$

$\Rightarrow 2x^2 - 1 = \cos\left(\frac{\pi}{2} - \frac{2a}{\pi}\right)$ option (2)


---

## Q65 · Matrices · OK · PDF page 8

If the matrix $A = \begin{pmatrix} 0 & 2 \\ K & -1 \end{pmatrix}$ satisfies $A(A^3 + 3I) = 2I$, then the value of K is :

- **(A)** $\frac{1}{2}$ ✅
- **(B)** $-\frac{1}{2}$
- **(C)** $-1$
- **(D)** $1$

**Answer:** A

**Solution:**

Given matrix $A = \begin{bmatrix} 0 & 2 \\ K & -1 \end{bmatrix}$

$A^4 + 3IA = 2I$

$\Rightarrow A^4 = 2I - 3A$

Also characteristic equation of A is $|A - \lambda I| = 0$

$\Rightarrow \begin{vmatrix} 0 - \lambda & 2 \\ K & -1 - \lambda \end{vmatrix} = 0$

$\Rightarrow \lambda + \lambda^2 - 2K = 0$

$\Rightarrow A + A^2 = 2K\cdot I$

$\Rightarrow A^2 = 2KI - A$

$\Rightarrow A^4 = 4K^2 I + A^2 - 4AK$

put $A^2 = 2KI - A$ and $A^4 = 2I - 3A$

$2I - 3A = 4K^2 I + 2KI - A - 4AK$

$\Rightarrow I(2 - 2K - 4K^2) = A(2 - 4K)$

$\Rightarrow -2I(2K^2 + K - 1) = 2A(1 - 2K)$

$\Rightarrow -2I(2K - 1)(K + 1) = 2A(1 - 2K)$

$\Rightarrow (2K - 1)(2A) - 2I(2K - 1)(K + 1) = 0$

$(2K - 1)[2A - 2I(K + 1)] = 0$

$\Rightarrow K = \frac{1}{2}$


---

## Q66 · Three Dimensional Geometry · OK · PDF page 8

The distance of the point $(1, -2, 3)$ from the plane $x - y + z = 5$ measured parallel to a line, whose direction ratios are $2, 3, -6$ is :

- **(A)** $3$
- **(B)** $5$
- **(C)** $2$
- **(D)** $1$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2021-08-27-s1-mat-q66/1.png" alt="the point A(1, -2, 3) above the plane x - y + z = 5, the line r = (1, -2, 3) + lambda(2, 3, -6) from A meeting the plane at the point (1 + 2 lambda, -2 + 3 lambda, 3 - 6 lambda)">

$(1 + 2\lambda) + 2 - 3\lambda + 3 - 6\lambda = 5$

$\Rightarrow 6 - 7\lambda = 5 \Rightarrow \lambda = \frac{1}{7}$

so, $P = \left(\frac{9}{7}, -\frac{11}{7}, \frac{15}{7}\right)$

$AP = \sqrt{\left(1 - \frac{9}{7}\right)^2 + \left(-2 + \frac{11}{7}\right)^2 + \left(3 - \frac{15}{7}\right)^2}$

$AP = \sqrt{\frac{4}{49} + \frac{9}{49} + \frac{36}{49}} = 1$


---

## Q67 · Complex Numbers and Quadratic Equations · OK · PDF page 8

If $S = \{z \in C : \frac{z - i}{z + 2i} \in R\}$, then :

- **(A)** S contains exactly two elements
- **(B)** S contains only one element
- **(C)** S is a circle in the complex plane
- **(D)** S is a straight line in the complex plane ✅

**Answer:** D

**Solution:**

Given $\frac{z - i}{z + 2i} \in R$

Then $\arg\left(\frac{z - i}{z + 2i}\right)$ is $0$ or $\pi$

<img src="images/jeemain-2021-08-27-s1-mat-q67/1.png" alt="the points (0, 1) and (0, -2) marked on the imaginary axis of the complex plane">

$\Rightarrow$ S is straight line in complex plane


---

## Q68 · Differential Equations · OK · PDF page 8

Let $y = y(x)$ be the solution of the differential equation $\frac{dy}{dx} = 2(y + 2\sin x - 5)x - 2\cos x$ such that $y(0) = 7$. Then $y(\pi)$ is equal to :

- **(A)** $2e^{\pi^2} + 5$ ✅
- **(B)** $e^{\pi^2} + 5$
- **(C)** $3e^{\pi^2} + 5$
- **(D)** $7e^{\pi^2} + 5$

**Answer:** A

**Solution:**

$\frac{dy}{dx} - 2xy = 2(2\sin x - 5)x - 2\cos x$

If $= e^{-x^2}$

so, $y \cdot e^{-x^2} = \int e^{-x^2}\left(2x(2\sin x - 5) - 2\cos x\right)dx$

$\Rightarrow y \cdot e^{-x^2} = e^{-x^2}(5 - 2\sin x) + c$

$\Rightarrow y = 5 - 2\sin x + c\cdot e^{x^2}$

Given at $x = 0$, $y = 7$

$\Rightarrow 7 = 5 + c \Rightarrow c = 2$

so, $y = 5 - 2\sin x + 2e^{x^2}$

Now at $x = \pi$,

$y = 5 + 2e^{\pi^2}$


---

## Q69 · Three Dimensional Geometry · OK · PDF page 8

Equation of a plane at a distance $\sqrt{\frac{2}{21}}$ from the origin, which contains the line of intersection of the planes $x - y - z - 1 = 0$ and $2x + y - 3z + 4 = 0$, is :

- **(A)** $3x - y - 5z + 2 = 0$
- **(B)** $3x - 4z + 3 = 0$
- **(C)** $-x + 2y + 2z - 3 = 0$
- **(D)** $4x - y - 5z + 2 = 0$ ✅

**Answer:** D

**Solution:**

Required equation of plane

$P_1 + \lambda P_2 = 0$

$(x - y - z - 1) + \lambda(2x + y - 3z + 4) = 0$

Given that its distance from origin is $\sqrt{\frac{2}{21}}$

Thus $\frac{|4\lambda - 1|}{\sqrt{(2\lambda + 1)^2 + (\lambda - 1)^2 + (-3\lambda - 1)^2}} = \sqrt{\frac{2}{21}}$

$\Rightarrow 21(4\lambda - 1)^2 = 2(14\lambda^2 + 8\lambda + 3)$

$\Rightarrow 336\lambda^2 - 168\lambda + 21 = 28\lambda^2 + 16\lambda + 6$

$\Rightarrow 308\lambda^2 - 184\lambda + 15 = 0$

$\Rightarrow 308\lambda^2 - 154\lambda - 30\lambda + 15 = 0$

$\Rightarrow (2\lambda - 1)(154\lambda - 15) = 0$

$\Rightarrow \lambda = \frac{1}{2}$ or $\frac{15}{154}$

for $\lambda = \frac{1}{2}$ reqd. plane is

$4x - y - 5z + 2 = 0$


---

## Q70 · Integrals · OK · PDF page 8

If $U_n = \left(1 + \frac{1}{n^2}\right)\left(1 + \frac{2^2}{n^2}\right)^2 \ldots \left(1 + \frac{n^2}{n^2}\right)^n$, then $\lim_{n \to \infty}(U_n)^{-\frac{4}{n^2}}$ is equal to :

- **(A)** $\frac{e^2}{16}$ ✅
- **(B)** $\frac{4}{e}$
- **(C)** $\frac{16}{e^2}$
- **(D)** $\frac{4}{e^2}$

**Answer:** A

**Solution:**

$U_n = \prod_{r=1}^{n}\left(1 + \frac{r^2}{n^2}\right)^r$

$L = \lim_{n \to \infty}(U_n)^{-4/n^2}$

$\log L = \lim_{n \to \infty}\frac{-4}{n^2}\sum_{r=1}^{n} r\log\left(1 + \frac{r^2}{n^2}\right)$

$\Rightarrow \log L = \lim_{n \to \infty}\sum_{r=1}^{n} -\frac{4r}{n} \times \frac{1}{n}\log\left(1 + \frac{r^2}{n^2}\right)$

$\Rightarrow \log L = -4\int_0^1 x\log(1 + x^2)\,dx$

put $1 + x^2 = t$

Now, $2x\,dx = dt$

$= -2\int_1^2 \log(t)\,dt = -2\left[t\log t - t\right]_1^2$

$\Rightarrow \log L = -2(2\log 2 - 1)$

$\therefore L = e^{-2(2\log 2 - 1)}$

$= e^{-2\log\left(\frac{4}{e}\right)}$

$= e^{\log\left(\frac{4}{e}\right)^{-2}}$

$= \left(\frac{e}{4}\right)^2 = \frac{e^2}{16}$


---

## Q71 · Sets · OK · PDF page 8

The statement $(P \wedge (p \to q) \wedge (q \to r)) \to r$ is

- **(A)** a tautology ✅
- **(B)** equivalent to $p \to \sim r$
- **(C)** a fallacy
- **(D)** equivalent to $q \to \sim r$

**Answer:** A

**Solution:**

$(P \wedge (p \to q) \wedge (q \to r)) \to r$

$\equiv (p \wedge (\sim p \vee q) \vee (\sim q \vee r)) \to r$

$\equiv ((P \wedge q) \wedge (\sim p \vee r)) \to r$

$\equiv (p \wedge q \wedge r) \to r$

$\equiv \sim(p \wedge q \wedge r) \vee r$

$\equiv (\sim p) \vee (\sim q) \vee (\sim r) \vee r$

$\Rightarrow$ tautology


---

## Q72 · Differential Equations · OK · PDF page 8

Let us consider a curve, $y = f(x)$ passing through the point $(-2, 2)$ and the slope of the tangent to the curve at any point $(x, f(x))$ is given by $f(x) + xf'(x) = x^2$. Then :

- **(A)** $x^2 + 2xf(x) - 12 = 0$
- **(B)** $x^3 + xf(x) + 12 = 0$
- **(C)** $x^3 - 3xf(x) - 4 = 0$ ✅
- **(D)** $x + 2xf(x) + 4 = 0$

**Answer:** C

**Solution:**

$y + \frac{x\,dy}{dx} = x^2$ (given)

$\Rightarrow \frac{dy}{dx} + \frac{y}{x} = x$

If $= e^{\int\frac{1}{x}dx} = x$

Solution of DE

$\Rightarrow y \cdot x = \int x \cdot x\,dx$

$\Rightarrow xy = \frac{x^3}{3} + \frac{c}{3}$

Passes through $(-2, 2)$, so

$-12 = -8 + c \Rightarrow c = -4$

$\therefore 3xy = x^3 - 4$

ie. $3x \cdot f(x) = x^3 - 4$


---

## Q73 · Binomial Theorem · OK · PDF page 8

$\sum_{k=0}^{20}\left({}^{20}C_K\right)^2$ is equal to :

- **(A)** ${}^{40}C_{21}$
- **(B)** ${}^{40}C_{19}$
- **(C)** ${}^{40}C_{20}$ ✅
- **(D)** ${}^{41}C_{20}$

**Answer:** C

**Solution:**

$\sum_{k=0}^{20}{}^{20}C_k \cdot {}^{20}C_{20-k}$

sum of suffix is const. so summation will be ${}^{40}C_{20}$


---

## Q74 · Conic Sections · OK · PDF page 8

A tangent and a normal are drawn at the point $P(2, -4)$ on the parabola $y^2 = 8x$, which meet the directrix of the parabola at the points A and B respectively. If $Q(a, b)$ is a point such that AQBP is a square, then $2a + b$ is equal to :

- **(A)** $-16$ ✅
- **(B)** $-18$
- **(C)** $-12$
- **(D)** $-20$

**Answer:** A

> ⚠️ The printed working labels the second point of intersection as A(-2, 8); it is B(-2, -8). The answer is unaffected.

**Solution:**

<img src="images/jeemain-2021-08-27-s1-mat-q74/1.png" alt="parabola y squared equals 8x opening to the right with its directrix x = -2; P(2, -4) lies on the parabola; the tangent at P meets the directrix at A on the x-axis and the normal at P meets it at B below A">

Equation of tangent at $(2, -4)$ ($T = 0$)

$-4y = 4(x + 2)$

$x + y + 2 = 0$ .....(1)

equation of normal

$x - y + \lambda = 0$

$\downarrow (2, -4)$

$\lambda = -6$

thus $x - y = 6$ ...(2) equation of normal

POI of (1) & $x = -2$ is $A(-2, 0)$

POI of (2) & $x = -2$ is $A(-2, 8)$

Given AQBP is a sq.

<img src="images/jeemain-2021-08-27-s1-mat-q74/2.png" alt="square AQBP with A(-2, 0) at the top, P(2, -4) on the right, B(-2, -8) at the bottom and Q(a, b) on the left">

$\Rightarrow m_{AQ} \cdot m_{AP} = -1$

$\Rightarrow \left(\frac{b}{a + 2}\right)\left(\frac{4}{-4}\right) = -1 \Rightarrow a + 2 = b$ .... (1)

Also PQ must be parallel to x-axis thus

$\Rightarrow b = -4$

$\therefore a = -6$

Thus $2a + b = -16$


---

## Q75 · Trigonometric Functions · OK · PDF page 9

Let $\frac{\sin A}{\sin B} = \frac{\sin(A - C)}{\sin(C - B)}$, where A, B, C are angles of a triangle ABC. If the lengths of the sides opposite these angles are a, b, c respectively, then :

- **(A)** $b^2 - a^2 = a^2 + c^2$
- **(B)** $b^2, c^2, a^2$ are in A.P. ✅
- **(C)** $c^2, a^2, b^2$ are in A.P.
- **(D)** $a^2, b^2, c^2$ are in A.P.

**Answer:** B

**Solution:**

$\frac{\sin A}{\sin B} = \frac{\sin(A - C)}{\sin(C - B)}$

As A, B, C are angles of triangle

$A + B + C = \pi$

$A = \pi - (B + C)$

So, $\sin A = \sin(B + C)$ ...(1)

Similarly $\sin B = \sin(A + C)$ ...(2)

From (1) and (2)

$\frac{\sin(B + C)}{\sin(A + C)} = \frac{\sin(A - C)}{\sin(C - B)}$

$\sin(C + B)\cdot\sin(C - B) = \sin(A - C)\sin(A + C)$

$\sin^2 C - \sin^2 B = \sin^2 A - \sin^2 C$

$\{\because \sin(x + y)\sin(x - y) = \sin^2 x - \sin^2 y\}$

$2\sin^2 C = \sin^2 A + \sin^2 B$ by sine rule

$2c^2 = a^2 + b^2$

$\Rightarrow b^2, c^2$ and $a^2$ are in A.P.


---

## Q76 · Limits and Derivatives · OK · PDF page 9

If $\alpha, \beta$ are the distinct roots of $x^2 + bx + c = 0$, then $\lim_{x \to \beta}\frac{e^{2(x^2 + bx + c)} - 1 - 2(x^2 + bx + c)}{(x - \beta)^2}$ is equal to :

- **(A)** $b^2 + 4c$
- **(B)** $2(b^2 + 4c)$
- **(C)** $2(b^2 - 4c)$ ✅
- **(D)** $b^2 - 4c$

**Answer:** C

> ⚠️ The printed working is garbled in the middle step; the line $\lim 2(x^2 + bx + c)^2/(x - \beta)^2$ is the intended one.

**Solution:**

$\lim_{x \to \beta}\frac{e^{2(x^2 + bx + c)} - 1 - 2(x^2 + bx + c)}{(x - \beta)^2}$

$\Rightarrow \lim_{x \to \beta}\frac{\left(1 + \frac{2(x^2 + bx + c)}{1!} + \frac{2^2(x^2 + bx + c)^2}{2!} + \ldots\right) - 1 - 2(x^2 + bx + c)}{(x - \beta)^2}$

$\Rightarrow \lim_{x \to \beta}\frac{2(x^2 + bx + c)^2}{(x - \beta)^2}$

$\Rightarrow \lim_{x \to \beta}\frac{2(x - \alpha)^2(x - \beta)^2}{(x - \beta)^2}$

$\Rightarrow 2(\beta - \alpha)^2 = 2(b^2 - 4c)$


---

## Q77 · Probability · OK · PDF page 9

When a certain biased die is rolled, a particular face occurs with probability $\frac{1}{6} - x$ and its opposite face occurs with probability $\frac{1}{6} + x$. All other faces occur with probability $\frac{1}{6}$. Note that opposite faces sum to 7 in any die. If $0 \lt x \lt \frac{1}{6}$ and the probability of obtaining total sum = 7, when such a die is rolled twice, is $\frac{13}{96}$, then the value of x is:

- **(A)** $\frac{1}{16}$
- **(B)** $\frac{1}{8}$ ✅
- **(C)** $\frac{1}{9}$
- **(D)** $\frac{1}{12}$

**Answer:** B

**Solution:**

Probability of obtaining total sum $7$ = probability of getting opposite faces.

Probability of getting opposite faces

$= 2\left[\left(\frac{1}{6} - x\right)\left(\frac{1}{6} + x\right) + \frac{1}{6} \times \frac{1}{6} + \frac{1}{6} \times \frac{1}{6}\right]$

$= 2\left[\left(\frac{1}{6} - x\right)\left(\frac{1}{6} + x\right) + \frac{1}{6} \times \frac{1}{6} + \frac{1}{6} \times \frac{1}{6}\right] = \frac{13}{96}$ (given)

$x = \frac{1}{8}$


---

## Q78 · Conic Sections · OK · PDF page 9

If $x^2 + 9y^2 - 4x + 3 = 0$, $x, y \in \mathbb{R}$, then x and y respectively lie in the intervals:

- **(A)** $\left[-\frac{1}{3}, \frac{1}{3}\right]$ and $\left[-\frac{1}{3}, \frac{1}{3}\right]$
- **(B)** $\left[-\frac{1}{3}, \frac{1}{3}\right]$ and $[1, 3]$
- **(C)** $[1, 3]$ and $[1, 3]$
- **(D)** $[1, 3]$ and $\left[-\frac{1}{3}, \frac{1}{3}\right]$ ✅

**Answer:** D

**Solution:**

$x^2 + 9y^2 - 4x + 3 = 0$

$(x^2 - 4x) + (9y^2) + 3 = 0$

$(x^2 - 4x + 4) + (9y^2) + 3 - 4 = 0$

$(x - 2)^2 + (3y)^2 = 1$

$\frac{(x - 2)^2}{(1)^2} + \frac{y^2}{\left(\frac{1}{3}\right)^2} = 1$ (equation of an ellipse).

As it is equation of an ellipse, x & y can vary inside the ellipse.

So, $x - 2 \in [-1, 1]$ and $y \in \left[\frac{-1}{3}, \frac{1}{3}\right]$

$x \in [1, 3]$, $y \in \left[-\frac{1}{3}, \frac{1}{3}\right]$


---

## Q79 · Integrals · OK · PDF page 9

$\int_6^{16}\frac{\log_e x^2}{\log_e x^2 + \log_e(x^2 - 44x + 484)}\,dx$ is equal to :

- **(A)** $6$
- **(B)** $8$
- **(C)** $5$ ✅
- **(D)** $10$

**Answer:** C

**Solution:**

Let $I = \int_6^{16}\frac{\log_e x^2}{\log_e x^2 + \log_e(x^2 - 44x + 484)}\,dx$

$I = \int_6^{16}\frac{\log_e x^2}{\log_e x^2 + \log_e(x - 22)^2}\,dx$ ....(1)

We know $\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx$ (king)

So $I = \int_6^{16}\frac{\log_e(22 - x)^2}{\log_e(22 - x)^2 + \log_e(22 - (22 - x))^2}\,dx$

$I = \int_6^{16}\frac{\log_e(22 - x)^2}{\log_e x^2 + \log_e(22 - x)^2}\,dx$ .....(2)

(1) + (2)

$2I = \int_6^{16} 1\,dx = 10$

$I = 5$


---

## Q80 · Application of Derivatives · OK · PDF page 9

A wire of length 20 m is to be cut into two pieces. One of the pieces is to be made into a square and the other into a regular hexagon. Then the length of the side (in meters) of the hexagon, so that the combined area of the square and the hexagon is minimum is :

- **(A)** $\frac{5}{2 + \sqrt{3}}$
- **(B)** $\frac{10}{2 + 3\sqrt{3}}$
- **(C)** $\frac{5}{3 + \sqrt{3}}$
- **(D)** $\frac{10}{3 + 2\sqrt{3}}$ ✅

**Answer:** D

> ⚠️ The printed working has typos ("4.$\sqrt{3}$" for 40$\sqrt{3}$, and a last line reading $\frac{10}{2 + 2\sqrt{3}}$); the value is $\frac{10}{3 + 2\sqrt{3}}$, option (4), as the key says.

**Solution:**

Let the wire is cut into two pieces of length $x$ and $20 - x$.

<img src="images/jeemain-2021-08-27-s1-mat-q80/1.png" alt="a square of side x/4 and a regular hexagon of side (20 - x)/6">

Area of square $= \left(\frac{x}{4}\right)^2$  Area of regular hexagon $= 6 \times \frac{\sqrt{3}}{4}\left(\frac{20 - x}{6}\right)^2$

Total area $= A(x) = \frac{x^2}{16} + \frac{3\sqrt{3}}{2}\frac{(20 - x)^2}{36}$

$A'(x) = \frac{2x}{16} + \frac{3\sqrt{3} \times 2}{2 \times 36}(20 - x)(-1)$

$A'(x) = 0$ at $x = \frac{40\sqrt{3}}{3 + 2\sqrt{3}}$

Length of side of regular Hexagon $= \frac{1}{6}(20 - x)$

$= \frac{1}{6}\left(20 - \frac{40\sqrt{3}}{3 + 2\sqrt{3}}\right)$

$= \frac{10}{3 + 2\sqrt{3}}$


---

## Q81 · Vector Algebra · OK · PDF page 9

Let $\vec{a} = \hat{i} + 5\hat{j} + \alpha\hat{k}$, $\vec{b} = \hat{i} + 3\hat{j} + \beta\hat{k}$ and $\vec{c} = -\hat{i} + 2\hat{j} - 3\hat{k}$ be three vectors such that, $|\vec{b} \times \vec{c}| = 5\sqrt{3}$ and $\vec{a}$ is perpendicular to $\vec{b}$. Then the greatest amongst the values of $|\vec{a}|^2$ is \_\_\_\_


**Answer:** 90 (± 0)

**Solution:**

since, $\vec{a} \cdot \vec{b} = 0$

$1 + 15 + \alpha\beta = 0 \Rightarrow \alpha\beta = -16$ ..... (1)

Also,

$|\vec{b} \times \vec{c}|^2 = 75 \Rightarrow (10 + \beta^2)(14) - (5 - 3\beta)^2 = 75$

$\Rightarrow 5\beta^2 + 30\beta + 40 = 0$

$\Rightarrow \beta = -4, -2$

$\Rightarrow \alpha = 4, 8$

$\Rightarrow |\vec{a}|^2_{\max} = (26 + \alpha^2)_{\max} = 90$


---

## Q82 · Application of Derivatives · OK · PDF page 9

The number of distinct real roots of the equation $3x^4 + 4x^3 - 12x^2 + 4 = 0$ is \_\_\_\_


**Answer:** 4 (± 0)

**Solution:**

$3x^4 + 4x^3 - 12x^2 + 4 = 0$

So, Let $f(x) = 3x^4 + 4x^3 - 12x^2 + 4$

$\therefore f'(x) = 12x(x^2 + x - 2)$

$= 12x(x + 2)(x - 1)$

<img src="images/jeemain-2021-08-27-s1-mat-q82/1.png" alt="sign scheme of f'(x) with turning points at x = -2, 0, 1 (signs -, +, -, +) and the graph of y = f(x): a W-shaped curve with minima at (-2, -28) and (1, -1), a local maximum at (0, 4), cutting the x-axis four times">


---

## Q83 · Conic Sections · OK · PDF page 9

Let the equation $x^2 + y^2 + px + (1 - p)y + 5 = 0$ represent circles of varying radius $r \in (0, 5)$. Then the number of elements in the set $S = \{q : q = p^2$ and q is an integer$\}$ is \_\_\_\_


**Answer:** 61 (± 0)

**Solution:**

$r = \sqrt{\frac{p^2}{4} + \frac{(1 - p)^2}{4} - 5} = \frac{\sqrt{2p^2 - 2p - 19}}{2}$

Since, $r \in (0, 5]$

So, $0 \lt 2p^2 - 2p - 19 \le 100$

$\Rightarrow p \in \left[\frac{1 - \sqrt{239}}{2}, \frac{1 - \sqrt{39}}{2}\right) \cup \left(\frac{1 + \sqrt{39}}{2}, \frac{1 + \sqrt{239}}{2}\right]$

so number of integral values of $p^2$ is 61


---

## Q84 · Sets · OK · PDF page 9

If $A = \{x \in R : |x - 2| \gt 1\}$, $B = \{x \in R : \sqrt{x^2 - 3} \gt 1\}$, $C = \{x \in R : |x - 4| \ge 2\}$ and Z is the set of all integers, then the number of subsets of the set $(A \cap B \cap C)^c \cap Z$ is \_\_\_\_


**Answer:** 256 (± 0)

**Solution:**

$A = (-\infty, 1) \cup (3, \infty)$

$B = (-\infty, -2) \cup (2, \infty)$

$C = (-\infty, 2] \cup (6, \infty)$

So, $A \cap B \cap C = (-\infty, -2) \cup [6, \infty)$

$Z \cap (A \cap B \cap C)' = \{-2, -1, 0, 1, 2, 3, 4, 5\}$

Hence no. of its subsets $= 2^8 = 256$.


---

## Q85 · Integrals · OK · PDF page 9

If $\int\frac{dx}{(x^2 + x + 1)^2} = a\tan^{-1}\left(\frac{2x + 1}{\sqrt{3}}\right) + b\left(\frac{2x + 1}{x^2 + x + 1}\right) + C$, $x \gt 0$ where C is the constant of integration, then the value of $9\left(\sqrt{3}a + b\right)$ is equal to \_\_\_\_


**Answer:** 15 (± 0)

**Solution:**

$I = \int\frac{dx}{\left[\left(x + \frac{1}{2}\right)^2 + \frac{3}{4}\right]^2}$

$\int\frac{dt}{\left(t^2 + \frac{3}{4}\right)^2}$ (Put $x + \frac{1}{2} = t$)

$= \frac{\sqrt{3}}{2}\int\frac{\sec^2\theta\,d\theta}{\frac{9}{16}\sec^4\theta}$ (Put $t = \frac{\sqrt{3}}{2}\tan\theta$)

$= \frac{4\sqrt{3}}{9}\int(1 + \cos 2\theta)\,d\theta$

$= \frac{4\sqrt{3}}{9}\left[\theta + \frac{\sin 2\theta}{2}\right] + c$

$= \frac{4\sqrt{3}}{9}\left[\tan^{-1}\left(\frac{2x + 1}{\sqrt{3}}\right) + \frac{\sqrt{3}(2x + 1)}{3 + (2x + 1)^2}\right] + c$

$= \frac{4\sqrt{3}}{9}\tan^{-1}\left(\frac{2x + 1}{\sqrt{3}}\right) + \frac{1}{3}\left(\frac{2x + 1}{x^2 + x + 1}\right) + c$

Hence, $9\left(\sqrt{3}a + b\right) = 15$


---

## Q86 · Determinants · OK · PDF page 9

If the system of linear equations $2x + y - z = 3$, $x - y - z = \alpha$, $3x + 3y + \beta z = 3$ has infinitely many solution, then $\alpha + \beta - \alpha\beta$ is equal to \_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$2 \times$ (i) $-$ (ii) $-$ (iii) gives :

$-(1 + \beta)z = 3 - \alpha$

For infinitely many solution

$\beta + 1 = 0 = 3 - \alpha \Rightarrow (\alpha, \beta) = (3, -1)$

Hence, $\alpha + \beta - \alpha\beta = 5$


---

## Q87 · Statistics · OK · PDF page 10

Let n be an odd natural number such that the variance of 1, 2, 3, 4, ..., n is 14. Then n is equal to \_\_\_\_.


**Answer:** 13 (± 0)

**Solution:**

$\frac{n^2 - 1}{12} = 14 \Rightarrow n = 13$


---

## Q88 · Application of Derivatives · OK · PDF page 10

If the minimum area of the triangle formed by a tangent to the ellipse $\frac{x^2}{b^2} + \frac{y^2}{4a^2} = 1$ and the co–ordinate axis is kab, then k is equal to \_\_\_\_


**Answer:** 2 (± 0)

**Solution:**

Tangent $\frac{x\cos\theta}{b} + \frac{y\sin\theta}{2a} = 1$

<img src="images/jeemain-2021-08-27-s1-mat-q88/1.png" alt="ellipse centred at the origin O with a tangent line meeting the y-axis at B(0, 2a/sin theta) and the x-axis at A(b/cos theta, 0)">

So, area $(\Delta OAB) = \frac{1}{2} \times \frac{b}{\cos\theta} \times \frac{2a}{\sin\theta}$

$= \frac{2ab}{\sin 2\theta} \ge 2ab$

$\Rightarrow k = 2$


---

## Q89 · Permutations and Combinations · OK · PDF page 10

A number is called a palindrome if it reads the same backward as well as forward. For example 285582 is a six digit palindrome. The number of six digit palindromes, which are divisible by 55, is \_\_\_\_.


**Answer:** 100 (± 0)

**Solution:**

$\boxed{5}\,\boxed{a}\,\boxed{b}\,\boxed{b}\,\boxed{a}\,\boxed{5}$

It is always divisible by 5 and 11.

So, required number $= 10 \times 10 = 100$


---

## Q90 · Continuity and Differentiability · OK · PDF page 10

If $y^{1/4} + y^{-1/4} = 2x$, and $(x^2 - 1)\frac{d^2y}{dx^2} + \alpha x\frac{dy}{dx} + \beta y = 0$, then $|\alpha - \beta|$ is equal to \_\_\_\_


**Answer:** 17 (± 0)

**Solution:**

$y^{\frac{1}{4}} + \frac{1}{y^{\frac{1}{4}}} = 2x$

$\Rightarrow \left(y^{\frac{1}{4}}\right)^2 - 2xy^{\frac{1}{4}} + 1 = 0$

$\Rightarrow y^{\frac{1}{4}} = x + \sqrt{x^2 - 1}$ or $x - \sqrt{x^2 - 1}$

So, $\frac{1}{4}\frac{1}{y^{\frac{3}{4}}}\frac{dy}{dx} = 1 + \frac{x}{\sqrt{x^2 - 1}}$

$\Rightarrow \frac{1}{4}\frac{1}{y^{\frac{3}{4}}}\frac{dy}{dx} = \frac{y^{\frac{1}{4}}}{\sqrt{x^2 - 1}}$

$\Rightarrow \frac{dy}{dx} = \frac{4y}{\sqrt{x^2 - 1}}$ ...... (1)

Hence $\Rightarrow \frac{d^2y}{dx^2} = 4\frac{\left(\sqrt{x^2 - 1}\right)y' - \frac{yx}{\sqrt{x^2 - 1}}}{x^2 - 1}$

$\Rightarrow (x^2 - 1)y'' = 4\frac{(x^2 - 1)y' - xy}{\sqrt{x^2 - 1}}$

$\Rightarrow (x^2 - 1)y'' = 4\left(\sqrt{x^2 - 1}\,y' - \frac{xy}{\sqrt{x^2 - 1}}\right)$

$\Rightarrow (x^2 - 1)y'' = 4\left(4y - \frac{xy'}{4}\right)$ (from I)

$\Rightarrow (x^2 - 1)y'' + xy' - 16y = 0$

so, $|\alpha - \beta| = 17$
