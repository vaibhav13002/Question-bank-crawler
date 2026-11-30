# 5 Sep 2020 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-05-s2/resonance_Mathematics.pdf`


---

## Q1 · Complex Numbers and Quadratic Equations · OK · PDF page 3

If $\alpha$ and $\beta$ are the roots of the equation $7x^2 - 3x - 2 = 0$, then the value of $\frac{\alpha}{1 - \alpha^2} + \frac{\beta}{1 - \beta^2}$ is equal to :

- **(A)** $\frac{1}{24}$
- **(B)** $\frac{27}{32}$
- **(C)** $\frac{27}{16}$ ✅
- **(D)** $\frac{3}{8}$

**Answer:** C

**Solution:**

$\alpha + \beta = \frac{3}{7},\ \alpha\beta = -\frac{2}{7}$

$\frac{\alpha}{1 - \alpha^2} + \frac{\beta}{1 - \beta^2} = \frac{(\alpha + \beta) - \alpha\beta(\alpha + \beta)}{(1 - \alpha^2)(1 - \beta^2)} = \frac{(\alpha + \beta) - \alpha\beta(\alpha + \beta)}{1 + (\alpha\beta)^2 - (\alpha^2 + \beta^2)}$

$\Rightarrow \frac{(\alpha + \beta) - \alpha\beta(\alpha + \beta)}{1 + (\alpha\beta)^2 - (\alpha + \beta)^2 + 2\alpha\beta} = \frac{\frac{3}{7} + \frac{2}{7}\left(\frac{3}{7}\right)}{1 + \left(\frac{2}{7}\right)^2 - \left(\frac{3}{7}\right)^2 - 2\left(\frac{2}{7}\right)} = \frac{27}{16}$


---

## Q2 · Sets · OK · PDF page 3

The statement

$(p \to (q \to p)) \to (p \to (p \vee q))$ is :

- **(A)** equivalent to $(p \vee q) \wedge (\sim p)$
- **(B)** a contradiction
- **(C)** a tautology ✅
- **(D)** equivalent to $(p \wedge q) \vee (\sim q)$

**Answer:** C

**Solution:**

<table><tr><th>p</th><th>q</th><th>$q \to p$</th><th>$p \vee q$</th><th>$r : p \to (q \to p)$</th><th>$s : p \to (p \vee q)$</th><th>$r \to s$</th></tr><tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr><tr><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr><tr><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td></tr><tr><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td></tr></table>


---

## Q3 · Conic Sections · OK · PDF page 3

If the line $y = mx + c$ is a common tangent to the hyperbola $\frac{x^2}{100} - \frac{y^2}{64} = 1$ and the circle $x^2 + y^2 = 36$, then which one of the following is true ?

- **(A)** $4c^2 = 369$ ✅
- **(B)** $5m = 4$
- **(C)** $c^2 = 369$
- **(D)** $8m + 5 = 0$

**Answer:** A

**Solution:**

$c^2 = 36(1 + m^2)$ ...(1)

$c^2 = 100m^2 - 64$ ...(2)

$100m^2 - 64 = 36 + 36m^2$

$64m^2 = 100$

$m^2 = \frac{100}{64}$

$\Rightarrow c^2 = 36\left(1 + \frac{100}{64}\right) = \frac{369}{4}$


---

## Q4 · Conic Sections · OK · PDF page 4

If the length of the chord of the circle $x^2 + y^2 = r^2\ (r \gt 0)$ along the line $y - 2x = 3$ is r, then $r^2$ is equal to :

- **(A)** $\frac{9}{5}$
- **(B)** 12
- **(C)** $\frac{12}{5}$ ✅
- **(D)** $\frac{24}{5}$

**Answer:** C

**Solution:**

$AB = r,\ AD = \frac{r}{2}$

<img src="images/jeemain-2020-09-05-s2-mat-q4/1.png" alt="A circle with centre C(0,0) and radius r. The line through the circle meets it at A and B, so the chord AB has length r, with D the midpoint of AB. CA and CB are joined, and the angle at B between BC and the chord is 60 degrees.">

$CD = r\sin 60^\circ = \frac{\sqrt{3}r}{2}$

$\Rightarrow \frac{|0 + 0 - 3|}{\sqrt{1^2 + 2^2}} = \frac{\sqrt{3}r}{2} \Rightarrow r = 2\sqrt{\frac{3}{5}} \Rightarrow r^2 = \frac{12}{5}$


---

## Q5 · Application of Derivatives · OK · PDF page 4

If $x = 1$ is a critical point of the function $f(x) = (3x^2 + ax - 2 - a)e^x$, then :

- **(A)** $x = 1$ and $x = -\frac{2}{3}$ are local minima of f.
- **(B)** $x = 1$ is a local maxima and $x = -\frac{2}{3}$ is a local minima of f.
- **(C)** $x = 1$ is a local minima and $x = -\frac{2}{3}$ is a local maxima of f. ✅
- **(D)** $x = 1$ and $x = -\frac{2}{3}$ are local maxima of f.

**Answer:** C

**Solution:**

$f(x) = (3x^2 + ax - 2 - a)e^x$

$f'(x) = (3x^2 + ax - 2 - a)e^x + e^x(6x + a) = e^x(3x^2 + (a + 6)x - 2)$

$\because x = 1$ is a critical point $\therefore f'(1) = 0$

$\therefore 3 + a + 6 - 2 = 0$

$a = -7$

$\therefore f'(x) = e^x(3x^2 - x - 2) = e^x(3x^2 - 3x + 2x - 2) = e^x(3x + 2)(x - 1)$

The sign of $f'(x)$ is $+$ for $x \lt -\frac{2}{3}$, $-$ for $-\frac{2}{3} \lt x \lt 1$ and $+$ for $x \gt 1$.

$\therefore$ maxima at $x = -\frac{2}{3}$, $\therefore$ minima at $x = 1$


---

## Q6 · Continuity and Differentiability · OK · PDF page 5

The derivative of $\tan^{-1}\left(\frac{\sqrt{1 + x^2} - 1}{x}\right)$ with respect to $\tan^{-1}\left(\frac{2x\sqrt{1 - x^2}}{1 - 2x^2}\right)$ at $x = \frac{1}{2}$ is :

- **(A)** $\frac{\sqrt{3}}{10}$ ✅
- **(B)** $\frac{\sqrt{3}}{12}$
- **(C)** $\frac{2\sqrt{3}}{5}$
- **(D)** $\frac{2\sqrt{3}}{3}$

**Answer:** A

**Solution:**

Let $x = \tan\theta$

$y_1 = \tan^{-1}\left(\frac{\sec\theta - 1}{\tan\theta}\right) = \tan^{-1}\left(\tan\frac{\theta}{2}\right) = \frac{\theta}{2} = \frac{1}{2}\tan^{-1}x$

$x = \sin\phi,\ y_2 = \tan^{-1}\left(\frac{2\sin\phi\cos\phi}{\cos 2\phi}\right) = \tan^{-1}(\tan 2\phi) = 2\phi = 2\sin^{-1}x$

$\frac{dy_1}{dy_2} = \frac{dy_1/dx}{dy_2/dx} = \frac{\frac{1}{(1 + x^2)} \cdot \frac{1}{2}}{2 \cdot \frac{1}{\sqrt{1 - x^2}}}$

$= \frac{\sqrt{1 - x^2}}{4(1 + x^2)} = \frac{\sqrt{1 - \frac{1}{4}}}{4\left(1 + \frac{1}{4}\right)} = \frac{\sqrt{3}}{10}$


---

## Q7 · Sequences and Series · OK · PDF page 5

If the sum of the second, third and fourth terms of a positive term G.P. is 3 and the sum of its sixth, seventh and eighth terms is 243, then the sum of the first 50 terms of this G.P. is :

- **(A)** $\frac{2}{13}(3^{50} - 1)$
- **(B)** $\frac{1}{26}(3^{49} - 1)$
- **(C)** $\frac{1}{13}(3^{50} - 1)$
- **(D)** $\frac{1}{26}(3^{50} - 1)$ ✅

**Answer:** D

**Solution:**

Let $a, ar, ar^2, \ldots$ G.P.

$T_2 + T_3 + T_4 = 3 \Rightarrow ar(1 + r + r^2) = 3$ .....(i)

$T_6 + T_7 + T_8 = 243 \Rightarrow ar^5(1 + r + r^2) = 243$ .....(ii)

by (i) and (ii)

$r^4 = 81 \Rightarrow r = 3$

$\therefore a = \frac{1}{13}$

$S_{50} = \frac{a(r^{50} - 1)}{r - 1} = \frac{3^{50} - 1}{26}$


---

## Q8 · Statistics · OK · PDF page 6

If the mean and the standard deviation of the data 3, 5, 7, a, b are 5 and 2 respectively, then a and b are the roots of the equation :

- **(A)** $x^2 - 20x + 18 = 0$
- **(B)** $2x^2 - 20x + 19 = 0$
- **(C)** $x^2 - 10x + 19 = 0$ ✅
- **(D)** $x^2 - 10x + 18 = 0$

**Answer:** C

**Solution:**

$5 + 3 + 7 + a + b = 25 \Rightarrow a + b = 10$

S.D. $= \sqrt{\frac{5^2 + 3^2 + 7^2 + a^2 + b^2}{5} - 5^2} = 2$

$= \frac{a^2 + b^2 + 83}{5} - 25 = 4 \Rightarrow a^2 + b^2 = 62$

$\Rightarrow (a + b)^2 - 2ab = 62 \Rightarrow ab = 19$

so equation whose roots are a and b is $x^2 - 10x + 19 = 0$


---

## Q9 · Integrals · OK · PDF page 6

If $\int \frac{\cos\theta}{5 + 7\sin\theta - 2\cos^2\theta}d\theta = A\log_e|B(\theta)| + C$, where C is a constant of integration, then $\frac{B(\theta)}{A}$ can be:

- **(A)** $\frac{2\sin\theta + 1}{5(\sin\theta + 3)}$
- **(B)** $\frac{5(2\sin\theta + 1)}{\sin\theta + 3}$ ✅
- **(C)** $\frac{2\sin\theta + 1}{\sin\theta + 3}$
- **(D)** $\frac{5(\sin\theta + 3)}{2\sin\theta + 1}$

**Answer:** B

**Solution:**

$I = \int \frac{\cos\theta}{2\sin^2\theta + 7\sin\theta + 3}d\theta$

$\sin\theta = t \Rightarrow \cos\theta\,d\theta = dt$

$= \frac{1}{2}\int \frac{1}{t^2 + \frac{7}{2}t + \frac{3}{2}}dt = \frac{1}{2}\int \frac{1}{\left(t + \frac{7}{4}\right)^2 - \left(\frac{5}{4}\right)^2}dt = \frac{1}{5}\ln\left|\frac{2t + 1}{t + 3}\right| + c = \frac{1}{5}\ln\left|\frac{2\sin\theta + 1}{\sin\theta + 3}\right| + c$

so $A = \frac{1}{5}$

$B(\theta) = \frac{5(2\sin\theta + 1)}{\sin\theta + 3}$


---

## Q10 · Complex Numbers and Quadratic Equations · OK · PDF page 6

The value of $\left(\frac{-1 + i\sqrt{3}}{1 - i}\right)^{30}$ is :

- **(A)** $6^5$
- **(B)** $2^{15}i$
- **(C)** $-2^{15}$
- **(D)** $-2^{15}i$ ✅

**Answer:** D

**Solution:**

$\left(\frac{-1 + \sqrt{3}i}{1 - i}\right)^{30} = \left(\frac{2\left(\cos\left(\frac{2\pi}{3}\right) + i\sin\left(\frac{2\pi}{3}\right)\right)}{\sqrt{2}\left(\cos\frac{\pi}{4} - i\sin\frac{\pi}{4}\right)}\right)^{30}$

$= \frac{2^{30}(\cos 20\pi + i\sin 20\pi)}{2^{15}\left(\cos\frac{15\pi}{2} - i\sin\frac{15\pi}{2}\right)}$

$= \frac{2^{15}(1 + 0i)}{(0 + i)} = -2^{15}i$


---

## Q11 · Limits and Derivatives · OK · PDF page 7

$\lim_{x \to 0} \frac{x\left(e^{(\sqrt{1 + x^2 + x^4} - 1)/x} - 1\right)}{\sqrt{1 + x^2 + x^4} - 1}$

- **(A)** does not exist
- **(B)** is equal to 1 ✅
- **(C)** is equal to $\sqrt{e}$
- **(D)** is equal to 0

**Answer:** B

**Solution:**

$\lim_{x \to 0} \frac{\left(e^{\frac{\sqrt{1 + x^2 + x^4} - 1}{x}} - 1\right)}{\left(\frac{\sqrt{1 + x^2 + x^4} - 1}{x}\right)}$

put $\frac{\sqrt{1 + x^2 + x^4} - 1}{x} = t$

clearly $x \to 0 \Rightarrow t \to 0$

$\therefore$ given limit $= \lim_{t \to 0} \frac{e^t - 1}{t} = 1$


---

## Q12 · Application of Integrals · OK · PDF page 7

The area (in sq. units) of the region $A = \{(x, y) : (x - 1)[x] \le y \le 2\sqrt{x},\ 0 \le x \le 2\}$, where $[t]$ denotes the greatest integer function, is :

- **(A)** $\frac{4}{3}\sqrt{2} - \frac{1}{2}$
- **(B)** $\frac{8}{3}\sqrt{2} - 1$
- **(C)** $\frac{4}{3}\sqrt{2} + 1$
- **(D)** $\frac{8}{3}\sqrt{2} - \frac{1}{2}$ ✅

**Answer:** D

**Solution:**

$y = [x](x - 1) = \begin{cases} 0 & 0 \le x \lt 1 \\ x - 1 & 1 \le x \lt 2 \end{cases}$

<img src="images/jeemain-2020-09-05-s2-mat-q12/1.png" alt="Graph of the curve y = 2 square root of x from the origin to x = 2, with the region under it and above the x-axis shaded from x = 0 to x = 2, apart from the small triangle below the line y = x - 1 between x = 1 and x = 2. The points 0, 1 and 2 are marked on the x-axis and the height 1 is marked at x = 2.">

Area $= \int_0^2 2\sqrt{x}\,dx - \frac{1}{2}(1)(1) = \left(\frac{4x^{3/2}}{3}\right)_0^2 - \frac{1}{2} = \frac{8\sqrt{2}}{3} - \frac{1}{2}$


---

## Q13 · Determinants · OK · PDF page 8

If the system of linear equations

$x + y + 3z = 0$

$x + 3y + k^2z = 0$

$3x + y + 3z = 0$

has a non-zero solution $(x, y, z)$ for some $k \in R$, then $x + \left(\frac{y}{z}\right)$ is equal to :

- **(A)** -9
- **(B)** -3 ✅
- **(C)** 9
- **(D)** 3

**Answer:** B

**Solution:**

So $D = 0 \rightarrow \begin{vmatrix} 1 & 1 & 3 \\ 1 & 3 & k^2 \\ 3 & 1 & 3 \end{vmatrix} = 0 \Rightarrow k^2 = 9$

$x + y + 3z = 0$ .....(1)

$x + 3y + 9z = 0$ .....(2)

$3x + y + 3z = 0$ .....(3)

(1) $-$ (3)

$x = 0 \Rightarrow y + 3z = 0$

$\frac{y}{z} = -3$

so $x + \left(\frac{y}{z}\right) = -3$


---

## Q14 · Trigonometric Functions · OK · PDF page 9

If $L = \sin^2\left(\frac{\pi}{16}\right) - \sin^2\left(\frac{\pi}{8}\right)$ and

$M = \cos^2\left(\frac{\pi}{16}\right) - \sin^2\left(\frac{\pi}{8}\right)$

- **(A)** $M = \frac{1}{4\sqrt{2}} + \frac{1}{4}\cos\frac{\pi}{8}$
- **(B)** $M = \frac{1}{2\sqrt{2}} + \frac{1}{2}\cos\frac{\pi}{8}$ ✅
- **(C)** $L = -\frac{1}{2\sqrt{2}} + \frac{1}{2}\cos\frac{\pi}{8}$
- **(D)** $L = \frac{1}{4\sqrt{2}} - \frac{1}{4}\cos\frac{\pi}{8}$

**Answer:** B

**Solution:**

$L = \sin\left(\frac{\pi}{16} + \frac{\pi}{8}\right)\sin\left(\frac{\pi}{16} - \frac{\pi}{8}\right)$

$\sin\frac{3\pi}{16} \cdot \sin\left(-\frac{\pi}{16}\right)$

$= \frac{1}{2}\left(\cos\left(\frac{3\pi}{16} + \frac{\pi}{16}\right) - \cos\left(\frac{3\pi}{16} - \frac{\pi}{16}\right)\right) = \frac{1}{2}\left(\frac{1}{\sqrt{2}} - \cos\frac{\pi}{8}\right)$

$M = \cos\left(\frac{\pi}{16} + \frac{\pi}{8}\right)\cos\left(\frac{\pi}{16} - \frac{\pi}{8}\right)$

$\cos\frac{3\pi}{16} \cdot \cos\left(-\frac{\pi}{16}\right)$

$= \frac{1}{2}\left(\cos\left(\frac{3\pi}{16} + \frac{\pi}{16}\right) + \cos\left(\frac{3\pi}{16} - \frac{\pi}{16}\right)\right) = \frac{1}{2}\left(\frac{1}{\sqrt{2}} + \cos\frac{\pi}{8}\right)$


---

## Q15 · Three Dimensional Geometry · OK · PDF page 9

If for some $\alpha \in R$, the lines

$L_1 : \frac{x + 1}{2} = \frac{y - 2}{-1} = \frac{z - 1}{1}$ and

$L_2 : \frac{x + 2}{\alpha} = \frac{y + 1}{5 - \alpha} = \frac{z + 1}{1}$ are coplanar, then the line $L_2$ passes through the point :

- **(A)** (2, -10, -2) ✅
- **(B)** (10, 2, 2)
- **(C)** (-2, 10, 2)
- **(D)** (10, -2, -2)

**Answer:** A

**Solution:**

Lines are coplanar

so $\begin{vmatrix} \alpha & 5 - \alpha & 1 \\ 2 & -1 & 1 \\ +1 & +3 & 2 \end{vmatrix} = 0$

$-5\alpha + (\alpha - 5)3 + 7 = 0$

$-2\alpha = 8 \Rightarrow \alpha = -4$

$\Rightarrow L_2 : \frac{x + 2}{-4} = \frac{y + 1}{9} = \frac{z + 1}{1}$

Now by cross checking option (1) is correct.


---

## Q16 · Determinants · OK · PDF page 10

If $a + x = b + y = c + z + 1$, where a, b, c, x, y, z are non-zero distinct real numbers,

then $\begin{vmatrix} x & a + y & x + a \\ y & b + y & y + b \\ z & c + y & z + c \end{vmatrix}$ is equal to :

- **(A)** $y(a - b)$ ✅
- **(B)** 0
- **(C)** $y(b - a)$
- **(D)** $y(a - c)$

**Answer:** A

**Solution:**

Given $x + a = y + b + 1 = z + c$

Now $\begin{vmatrix} x & a + y & a + x \\ y & b + y & b + y \\ z & c + y & c + z \end{vmatrix} = \begin{vmatrix} x & a + y & a \\ y & b + y & b \\ z & c + y & c \end{vmatrix}$ $(C_3 \to C_3 - C_1)$

$= \begin{vmatrix} x & y & a \\ y & y & b \\ z & y & c \end{vmatrix}$ $(C_2 \to C_2 - C_3)$

$= y\begin{vmatrix} x & 1 & a \\ y & 1 & b \\ z & 1 & c \end{vmatrix}$

$R_2 \to R_2 - R_1$ and $R_3 \to R_3 - R_1$

$y \cdot \begin{vmatrix} x & 1 & a \\ y - x & 0 & b - a \\ z - x & 0 & c - a \end{vmatrix} = y\begin{vmatrix} x & 1 & a \\ a - b & 0 & -(a - b) \\ z - x & 0 & c - a \end{vmatrix} = y(a - b)\begin{vmatrix} x & 1 & a \\ 1 & 0 & -1 \\ z - x & 0 & c - a \end{vmatrix} = -y(a - b)(c - a + z - x) = y(a - b)$


---

## Q17 · Differential Equations · OK · PDF page 11

Let $y = y(x)$ be the solution of the differential equation

$\cos x\frac{dy}{dx} + 2y\sin x = \sin 2x,\ x \in \left(0, \frac{\pi}{2}\right)$

If $y(\pi/3) = 0$, then $y(\pi/4)$ is equal to :

- **(A)** $\frac{1}{\sqrt{2}} - 1$
- **(B)** $2 - \sqrt{2}$
- **(C)** $\sqrt{2} - 2$ ✅
- **(D)** $2 + \sqrt{2}$

**Answer:** C

**Solution:**

$\frac{dy}{dx} + 2\tan x \cdot y = 2\sin x$

I.F. $= e^{\int 2\tan x\,dx} = \sec^2 x$

solution is

$y \cdot \sec^2 x = \int 2\sin x \cdot \sec^2 x\,dx + C$

$y\sec^2 x = 2\sec x + C$

$0 = 2 \cdot 2 + c \Rightarrow c = -4$

$y\sec^2 x = 2\sec x - 4$

$y\left(\frac{\pi}{4}\right) = \sqrt{2} - 2$


---

## Q18 · Permutations and Combinations · OK · PDF page 11

There are 3 sections in a question paper and each section contains 5 questions. A candidate has to answer a total of 5 questions, choosing at least one question from each section. Then the number of ways, in which the candidate can choose the questions, is :

- **(A)** 3000
- **(B)** 2250 ✅
- **(C)** 2255
- **(D)** 1500

**Answer:** B

**Solution:**

$A \to 5Q$, $B \to 5Q$, $C \to 5Q$

$A_1, A_2, A_3, A_4, A_5$, $B_1, B_2, B_3, B_4, B_5$, $C_1, C_2, C_3, C_4, C_5$

$A_1A_2A_3B_1C_1 \Rightarrow {}^3C_1 \times {}^5C_3 \times {}^5C_1 \times {}^5C_1 = 750$

$A_1A_2B_1B_2C_1 \Rightarrow {}^3C_2 \times {}^5C_2 \times {}^5C_2 \times {}^5C_1 = 1500$

$\therefore$ total $= 2250$


---

## Q19 · Sequences and Series · OK · PDF page 12

If the sum of the first 20 terms of the series $\log_{(7^{1/2})}x + \log_{(7^{1/3})}x + \log_{(7^{1/4})}x + \ldots$ is 460, then x is equal to :

- **(A)** $e^2$
- **(B)** $7^{46/21}$
- **(C)** $7^2$ ✅
- **(D)** $7^{1/2}$

**Answer:** C

**Solution:**

Given $\log_{7^{1/2}}x + \log_{7^{1/3}}x + \log_{7^{1/4}}x + \ldots$ 20 times $= 460$

$\Rightarrow (2 + 3 + 4 + \ldots + 21)\log_7 x = 460$

$\Rightarrow \frac{20}{2}(2 + 21)\log_7 x = 460$

$\Rightarrow \log_7 x = 2$

$\Rightarrow x = 49$


---

## Q20 · Application of Derivatives · OK · PDF page 12

Which of the following points lies on the tangent to the curve $x^4e^y + 2\sqrt{y + 1} = 3$ at the point (1, 0) ?

- **(A)** (-2, 4)
- **(B)** (2, 2)
- **(C)** (-2, 6) ✅
- **(D)** (2, 6)

**Answer:** C

**Solution:**

$e^yy'x^4 + 4x^3e^y + 2y'\frac{1}{2\sqrt{y + 1}} = 0$

at (1, 0)

$y' + 4 + y' = 0 \Rightarrow y' = -2$

equation of tangent at (1, 0) is $2x + y - 2 = 0$

so option (3) is correct


---

## Q21 · Probability · OK · PDF page 12

In a bombing attack, there is 50% chance that a bomb will hit the target. At least two independent hits are required to destroy the target completely. then the minimum number of bombs, that must be dropped to ensure that there is at least 99% chance of completely destroying the target, is .....


**Answer:** 11 (± 0)

**Solution:**

let probability of hitting the target $= p \Rightarrow p = \frac{1}{2}$

Let n be the minimum number of bombs

According to given condition

$1 - ({}^nC_0\,P^0(1 - P)^n + {}^nC_1\,P^1(1 - P)^{n-1}) \ge \frac{99}{100}$

$\Rightarrow 2^n \ge (n + 1)100$

$n = 10 \Rightarrow 2^{10} \ge 1100$ Reject

$n = 11 \Rightarrow 2^{11} \ge 1200$ Select


---

## Q22 · Vector Algebra · OK · PDF page 13

Let the vectors $\vec{a}, \vec{b}, \vec{c}$ be such that $|\vec{a}| = 2$, $|\vec{b}| = 4$ and $|\vec{c}| = 4$. If the projection of $\vec{b}$ on $\vec{a}$ is equal to the projection of $\vec{c}$ on $\vec{a}$ and $\vec{b}$ is perpendicular to $\vec{c}$, then the value of $|\vec{a} + \vec{b} - \vec{c}|$ is .......


**Answer:** 6 (± 0)

**Solution:**

$\vec{b} \cdot \vec{a} = \vec{c} \cdot \vec{a}$

$|\vec{a} + \vec{b} - \vec{c}|^2 = |\vec{a}|^2 + |\vec{b}|^2 + |\vec{c}|^2 + 2(\vec{a} \cdot \vec{b} - \vec{b} \cdot \vec{c} - \vec{a} \cdot \vec{c})$

$= 4 + 16 + 16 + 2(\vec{a} \cdot \vec{b} - 0 - \vec{a} \cdot \vec{b}) = 36$

$\Rightarrow |\vec{a} + \vec{b} - \vec{c}| = 6$


---

## Q23 · Relations and Functions · OK · PDF page 13

Let $A = \{a, b, c\}$ and $B = \{1, 2, 3, 4\}$. Then the number of elements in the set $C = \{f : A \to B \mid 2 \in f(A)$ and f is not one-one$\}$ is ....


**Answer:** 19 (± 0)

**Solution:**

only '2' in range $\to$ 1 function

<img src="images/jeemain-2020-09-05-s2-mat-q23/1.png" alt="A mapping diagram from the set A = {a, b, c} to the set B = {1, 2, 3, 4}, with arrows from each of a, b and c to the element 2.">

one element out of 1, 3, 4, is in range with '2'

number of ways $= {}^3C_1 \cdot \frac{3!}{2!\,1!} \cdot 2! = 18$

(Select one from 1, 3, 4 and distribute among a, b, c)

Total function = 1 + 18 = 19


---

## Q24 · Application of Derivatives · OK · PDF page 13

If the lines $x + y = a$ and $x - y = b$ touch the curve $y = x^2 - 3x + 2$ at the points where the curve intersects the x-axis, then $\frac{a}{b}$ is equal to ....


**Answer:** 0.5 (± 0)

**Solution:**

$y = x^2 - 3x + 2$, $x + y = a,\ x - y = b$

$2x_1 - 3 = 1$ and $2x_2 - 3 = -1$

$x_1 = 2$, $x_2 = 1$

$y_1 = 4 - 6 + 2 = 0$, $y_2 = 1 - 3 + 2 = 0$

(2, 0) and (1, 0)

$b = 2,\ a = 1$

$\therefore \frac{a}{b} = \frac{1}{2} = 0.5$


---

## Q25 · Binomial Theorem · OK · PDF page 14

The coefficient of $x^4$ in the expansion of $(1 + x + x^2 + x^3)^6$ in powers of x, is .....


**Answer:** 120 (± 0)

> ⚠️ The printed answer 49 and its working belong to another question (a log sum equal to 460). The coefficient of x^4 in (1 - x^4)^6 (1 - x)^-6 is C(9,5) - 6 = 120 (also checked by direct count), so the answer is 120 and the solution is replaced with this working.

**Solution:**

$(1 + x + x^2 + x^3)^6 = \left(\frac{1 - x^4}{1 - x}\right)^6 = (1 - x^4)^6(1 - x)^{-6}$

Coefficient of $x^4$ = (coefficient of $x^4$ in $(1 - x)^{-6}$) $- 6 \times$ (coefficient of $x^0$ in $(1 - x)^{-6}$)

$= {}^{9}C_{5} - 6 = 126 - 6 = 120$
