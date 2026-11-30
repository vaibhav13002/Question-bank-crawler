# 8 Apr 2019 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-04-08-s1/careerpoint_que_1733380819.pdf`


---

## Q1 · Integrals · OK · PDF page 21

$\displaystyle\int \frac{\sin\frac{5x}{2}}{\sin\frac{x}{2}}\,dx$ is equal to – (where c is a constant of integration)

- **(A)** $2x + \sin x + 2\sin 2x + c$
- **(B)** $2x + \sin x + \sin 2x + c$
- **(C)** $x + 2\sin x + 2\sin 2x + c$
- **(D)** $x + 2\sin x + \sin 2x + c$ ✅

**Answer:** D

**Solution:**

$I = \displaystyle\int \frac{\sin\left(\frac{5x}{2}\right)}{\sin\left(\frac{x}{2}\right)}\,dx$

$I = \displaystyle\int \frac{2\sin\left(\frac{5x}{2}\right)\cos\left(\frac{x}{2}\right)}{\sin x}\,dx$

$I = \displaystyle\int \frac{\sin(3x) + \sin(2x)}{\sin x}\,dx$

$I = \displaystyle\int \frac{(3\sin x - 4\sin^3 x) + 2\sin x\cos x}{(\sin x)}\,dx$

$I = \displaystyle\int (3 - 4\sin^2 x + 2\cos x)\,dx$

$I = \displaystyle\int (3 - 2(1 - \cos 2x) + 2\cos x)\,dx$

$I = \displaystyle\int (3 - 2 + 2\cos 2x + 2\cos x)\,dx$

$I = \displaystyle\int (1 + 2\cos 2x + 2\cos x)\,dx$

$I = x + \sin 2x + 2\sin x + c$


---

## Q2 · Three Dimensional Geometry · OK · PDF page 21

The equation of a plane containing the line of intersection of the planes $2x - y - 4 = 0$ and $y + 2z - 4 = 0$ and passing through the point $(1, 1, 0)$ is –

- **(A)** $x - 3y - 2z = -2$
- **(B)** $x - y - z = 0$ ✅
- **(C)** $x + 3y + z = 4$
- **(D)** $2x - z = 2$

**Answer:** B

**Solution:**

Required equation of plane

$(2x - y - 4) + \lambda(y + 2z - 4) = 0$

Required plane passes through $(1, 1, 0)$

$(2 - 1 - 4) + \lambda(1 + 0 - 4) = 0$

$\lambda = -1$

$(2x - y - 4) - (y + 2z - 4) = 0$

$2x - 2y - 2z = 0$

$x - y - z = 0$


---

## Q3 · Differential Equations · OK · PDF page 22

Let $y = y(x)$ be the solution of the differential equation, $(x^2 + 1)^2\dfrac{dy}{dx} + 2x(x^2 + 1)y = 1$ such that $y(0) = 0$. If $\sqrt{a}\,y(1) = \dfrac{\pi}{32}$, then the value of ‘a’ is –

- **(A)** $\frac{1}{2}$
- **(B)** $\frac{1}{4}$
- **(C)** $\frac{1}{16}$ ✅
- **(D)** $1$

**Answer:** C

> ⚠️ The printed solution writes dy/dz in its first line; read as dy/dx.

**Solution:**

$(x^2 + 1)^2\dfrac{dy}{dx} + 2x(x^2 + 1)y = 1$

$\dfrac{dy}{dx} + \left(\dfrac{2x}{x^2 + 1}\right)y = \dfrac{1}{(x^2 + 1)^2}$

I.F. $= e^{\int \frac{2x}{1 + x^2}dx} = (1 + x^2)$

Solution of diff. eq.

$y(1 + x^2) \times \displaystyle\int \frac{1}{(1 + x^2)^2} \times (1 + x^2)\,dx$

$y(1 + x^2) = \tan^{-1}(x) + c$

Given that $y(0) = 0$

$c = 0$

$y(1 + x^2) = \tan^{-1}(x)$

Put $x = 1$

$y \cdot (2) = \dfrac{\pi}{4}$

$y = \dfrac{\pi}{8}$

$\dfrac{1}{4} \cdot y = \dfrac{\pi}{32}$

i.e. $\sqrt{a} = \dfrac{1}{4}$

$a = \dfrac{1}{16}$


---

## Q4 · Relations and Functions · OK · PDF page 22

If $f(x) = \log_e\left(\dfrac{1 - x}{1 + x}\right)$, $|x| \lt 1$, then $f\left(\dfrac{2x}{1 + x^2}\right)$ is equal to –

- **(A)** $2f(x)$ ✅
- **(B)** $2f(x^2)$
- **(C)** $(f(x))^2$
- **(D)** $-2f(x)$

**Answer:** A

**Solution:**

$f(x) = \log_e\left(\dfrac{1 - x}{1 + x}\right),\ |x| \lt 1$

$f\left(\dfrac{2x}{1 + x^2}\right) = \log_e\left(\dfrac{1 - \frac{2x}{1 + x^2}}{1 + \frac{2x}{1 + x^2}}\right)$

$= \log_e\left(\dfrac{(1 - x)^2}{(1 + x)^2}\right)$

$= 2\log_e\left(\dfrac{1 - x}{1 + x}\right) = 2f(x)$


---

## Q5 · Integrals · OK · PDF page 23

If $f(x) = \dfrac{2 - x\cos x}{2 + x\cos x}$ and $g(x) = \log_e x$, $(x > 0)$ then the value of the integral $\displaystyle\int_{-\pi/4}^{\pi/4} g(f(x))\,dx$ is –

- **(A)** $\log_e 1$ ✅
- **(B)** $\log_e 3$
- **(C)** $\log_e e$
- **(D)** $\log_e 2$

**Answer:** A

**Solution:**

$f(x) = \dfrac{2 - x\cos x}{2 + x\cos x}\qquad g(x) = \log_e x$

$I = \displaystyle\int_{-\pi/4}^{\pi/4} g(f(x))\,dx$

$I = \displaystyle\int_{-\pi/4}^{\pi/4} \log_e\left(\dfrac{2 - x\cos x}{2 + x\cos x}\right)dx\quad\ldots$(i)

Applying

$I = \displaystyle\int_{-\pi/4}^{\pi/4} \log_e\left(\dfrac{2 + x\cos x}{2 - x\cos x}\right)dx\quad\ldots$(ii)

Equation (i) + (ii)

$2I = \displaystyle\int_{-\pi/4}^{\pi/4} \log_e(1)\,dx$

$2I = 0\qquad I = 0$


---

## Q6 · Conic Sections · OK · PDF page 23

The sum of the squares of the length of the chords intercepted on the circle, $x^2 + y^2 = 16$, by the lines, $x + y = n$, $n \in N$, where N is the set of all natural numbers, is –

- **(A)** $160$
- **(B)** $320$
- **(C)** $210$ ✅
- **(D)** $105$

**Answer:** C

**Solution:**

Equation of circle $x^2 + y^2 = 16$

Equation of chord $x + y = N$, $n \in N$

Length of chord $= 2\sqrt{16 - \dfrac{n^2}{2}}$

$(\text{Length of chord})^2 = 2(32 - n^2)$

Possible value of $n = 1, 2, 3, 4, 5$

Sum of squares of the length of chords

$= 2(31) + 2(28) + 2(23) + 2(16) + 2(7)$

$= 210$


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 24

The sum of the solutions of the equation $|\sqrt{x} - 2| + \sqrt{x}(\sqrt{x} - 4) + 2 = 0$, $(x > 0)$ is equal to –

- **(A)** $4$
- **(B)** $10$ ✅
- **(C)** $9$
- **(D)** $12$

**Answer:** B

**Solution:**

$|\sqrt{x} - 2| + \sqrt{x}(\sqrt{x} - 4) + 2 = 0\qquad (x > 0)$

let $\sqrt{x} = t$

$|t - 2| + t(t - 4) + 2 = 0$

Case $t \ge 2$: $t - 2 + t^2 - 4t + 2 = 0$, $t^2 - 3t = 0$, $t = 0$ (Reject), $t = 3$, $\sqrt{x} = 3$, $x = 9$

Case $t \lt 2$: $2 - t + t^2 - 4t + 2 = 0$, $t^2 - 5t + 4 = 0$, $t = 4$ (Reject), $t = 1$, $\sqrt{x} = 1$, $x = 1$

Sum of all solution $= 9 + 1 = 10$


---

## Q8 · Application of Derivatives · OK · PDF page 24

The shortest distance between the line $y = x$ and the curve $y^2 = x - 2$ is –

- **(A)** $\frac{7}{4\sqrt{2}}$ ✅
- **(B)** $2$
- **(C)** $\frac{7}{8}$
- **(D)** $\frac{11}{4\sqrt{2}}$

**Answer:** A

**Solution:**

$y = x$ line

$y^2 = x - 2$ parabola

<img src="images/jeemain-2019-04-08-s1-mat-q8/1.png" alt="the line y = x through the origin and a parallel line touching the parabola y squared = x minus 2 (vertex at (2, 0), opening to the right) at the point P in the first quadrant">

for point P $\left(\dfrac{dy}{dx}\right)_P = 1$

$\left(\dfrac{1}{2y}\right)_P = 1$

$(y\text{-coordinate}) = \dfrac{1}{2}$

$(x\text{-coordinate}) = \dfrac{9}{4}$

Point $P\left(\dfrac{9}{4}, \dfrac{1}{2}\right)$

Shortest distance = length of perpendicular from P on line $x - y = 0$

$= \dfrac{\left|\frac{9}{4} - \frac{1}{2}\right|}{\sqrt{2}} = \dfrac{7}{4\sqrt{2}}$


---

## Q9 · Binomial Theorem · OK · PDF page 25

The sum of the co-efficients of all even degree terms in x in the expansion of $(x + \sqrt{x^3 - 1})^6 + (x - \sqrt{x^3 - 1})^6$, $(x > 1)$ is equal to –

- **(A)** $24$ ✅
- **(B)** $26$
- **(C)** $29$
- **(D)** $32$

**Answer:** A

**Solution:**

$(x + \sqrt{x^3 - 1})^6 + (x - \sqrt{x^3 - 1})^6$

$= 2\left[{}^6C_0\,x^6(x^3 - 1)^0 + {}^6C_2\,x^4(x^3 - 1) + {}^6C_4\,x^2(x^3 - 1)^2 + {}^6C_6\,x^0(x^3 - 1)^3\right]$

Sum of coefficient at all even power

$= 2\left[{}^6C_0 + {}^6C_2\{-1\} + {}^6C_4\,x^2\{1 + 1\} + {}^6C_6\{-{}^3C_1 - {}^3C_3\}\right]$

$= 2[1 + 15(-1) + 15(2) + (-4)]$

$= 2[1 - 15 + 30 - 4]$

$= 2 \times 12 = 24$


---

## Q10 · Probability · OK · PDF page 25

Let A and B be two non-null events such that $A \subset B$. Then, which of the following statements is always correct ?

- **(A)** $P(A|B) = P(B) - P(A)$
- **(B)** $P(A|B) \ge P(A)$ ✅
- **(C)** $P(A|B) = 1$
- **(D)** $P(A|B) \le P(A)$

**Answer:** B

**Solution:**

$A \subset B$

$P(A/B) = \dfrac{P(A \cap B)}{P(B)} = \dfrac{P(A)}{P(B)}$

$P(B)$ lies between $(0, 1]$

So that

$P(A/B) \ge P(A)$


---

## Q11 · Sequences and Series · OK · PDF page 25

The sum of all natural numbers ‘n’ such that $100 \lt n \lt 200$ and H.C.F. $(91, n) > 1$ is –

- **(A)** $3221$
- **(B)** $3303$
- **(C)** $3203$
- **(D)** $3121$ ✅

**Answer:** D

**Solution:**

H.C.F. $(91, n) > 1$

where $100 \lt n \lt 200$

sum of all positive values of ‘n’

$= 7[15 + 16 + \ldots + 28] + 13[8 + \ldots + 15] - (13 \times 14)$

$= 7 \times \dfrac{14}{2}[15 + 28] + 13 \times \dfrac{8}{2}[8 + 15] - (13 \times 14)$

$= (49 \times 43) + (52 \times 23) - 182$

$= 2107 + 1196 - 182$

$= 3121$


---

## Q12 · Straight Lines · OK · PDF page 26

A point on the straight line, $3x + 5y = 15$ which is equidistant from the coordinate axes will lie only in –

- **(A)** $1^{\text{st}}, 2^{\text{nd}}$ and $4^{\text{th}}$ quadrants
- **(B)** $1^{\text{st}}$ and $2^{\text{nd}}$ quadrants ✅
- **(C)** $4^{\text{th}}$ quadrants
- **(D)** $1^{\text{st}}$ quadrants

**Answer:** B

**Solution:**

$3x + 5y = 15$ equation of straight line

Case $x = y$: $8x = 15$, $x = 15/8$, $y = 15/8$, $P\left(\dfrac{15}{8}, \dfrac{15}{8}\right)$, I Quadrant

Case $x = -y$: $-2x = 15$, $x = -15/2$, $y = 15/2$, $Q\left(-\dfrac{15}{2}, \dfrac{15}{2}\right)$, II Quadrant


---

## Q13 · Conic Sections · OK · PDF page 26

Let $O(0, 0)$ and $A(0, 1)$ be two fixed points. Then the locus of a point P such that the perimeter of $\Delta AOP$ is 4, is –

- **(A)** $8x^2 + 9y^2 - 9y = 18$
- **(B)** $9x^2 + 8y^2 - 8y = 16$ ✅
- **(C)** $9x^2 - 8y^2 + 8y = 16$
- **(D)** $8x^2 - 8y^2 + 9y = 18$

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-04-08-s1-mat-q13/1.png" alt="triangle with vertices O(0, 0) at the top, A(0, 1) at the lower left and P(x, y) at the lower right">

Given that $OA + AP + OP = 4$

$1 + \sqrt{x^2 + (y - 1)^2} + \sqrt{x^2 + y^2} = 4$

$(\sqrt{x^2 + y^2})^2 = (3 - \sqrt{x^2 + (y - 1)^2})^2$

$x^2 + y^2 = 9 + x^2 + y^2 - 2y + 1 - 6\sqrt{x^2 + (y - 1)^2}$

$3\sqrt{x^2 + (y - 1)^2} = (5 - y)$

$9(x^2 + (y - 1)^2) = (5 - y)^2$

$9x^2 + 8y^2 - 8y = 16$


---

## Q14 · Continuity and Differentiability · OK · PDF page 26

If $2y = \left(\cot^{-1}\left(\dfrac{\sqrt{3}\cos x + \sin x}{\cos x - \sqrt{3}\sin x}\right)\right)^2$, $x \in \left(0, \dfrac{\pi}{2}\right)$ then $\dfrac{dy}{dx}$ is equal to –

- **(A)** $x - \frac{\pi}{6}$ ✅
- **(B)** $\frac{\pi}{3} - x$
- **(C)** $\frac{\pi}{6} - x$
- **(D)** $2x - \frac{\pi}{3}$

**Answer:** A

**Solution:**

$2y = \left(\cot^{-1}\left(\dfrac{\sqrt{3}\cos x + \sin x}{\cos x - \sqrt{3}\sin x}\right)\right)^2\qquad x \in \left(0, \dfrac{\pi}{2}\right)$

$2y = \left(\cot^{-1}\left(\dfrac{\sqrt{3} + \tan x}{1 - \sqrt{3}\tan x}\right)\right)^2$

$2y = \left(\dfrac{\pi}{2} - \tan^{-1}\left(\tan\left(\dfrac{\pi}{3} + x\right)\right)\right)^2$

Case $0 \lt x \lt \dfrac{\pi}{6}$: $\left(\dfrac{\pi}{3} \lt x + \dfrac{\pi}{3} \lt \dfrac{\pi}{2}\right)$, $2y = \left(\dfrac{\pi}{2} - \dfrac{\pi}{3} - x\right)^2$, $2y = \left(\dfrac{\pi}{6} - x\right)^2$. Differentiation w.r.t. to x: $2\cdot\dfrac{dy}{dx} = 2\left(\dfrac{\pi}{6} - x\right)(-1)$, $\dfrac{dy}{dx} = x - \dfrac{\pi}{6}$

Case $x = \dfrac{\pi}{6}$: $f\times u$ is undefined (non-diff)

Case $\dfrac{\pi}{6} \lt x \lt \dfrac{\pi}{2}$: $\dfrac{\pi}{2} \lt x + \dfrac{\pi}{3} \lt \dfrac{5\pi}{6}$, $2y = \left(\dfrac{\pi}{2} - \left(\dfrac{\pi}{3} + x - \pi\right)\right)^2$, $2y = \left(\dfrac{7\pi}{6} - x\right)^2$. Differentiation w.r.t. to x: $2\cdot\dfrac{dy}{dx} = 2\left(\dfrac{7\pi}{6} - x\right)(-1)$, $\dfrac{dy}{dx} = x - \dfrac{7\pi}{6}$


---

## Q15 · Permutations and Combinations · OK · PDF page 27

All possible numbers are formed using the digits 1, 1, 2, 2, 2, 2, 3, 4, 4 taken all at a time. The number of such numbers in which the odd digits occupy even places is –

- **(A)** $180$ ✅
- **(B)** $175$
- **(C)** $160$
- **(D)** $162$

**Answer:** A

**Solution:**

Total number of possible numbers

$= \left({}^4C_3 \times \dfrac{3!}{2!}\right)\left(\dfrac{6!}{4!\,2!}\right)$

$= 180$


---

## Q16 · Conic Sections · OK · PDF page 27

If the tangents on the ellipse $4x^2 + y^2 = 8$ at the points $(1, 2)$ and $(a, b)$ are perpendicular to each other, then $a^2$ is equal to –

- **(A)** $\frac{2}{17}$ ✅
- **(B)** $\frac{64}{17}$
- **(C)** $\frac{128}{17}$
- **(D)** $\frac{4}{17}$

**Answer:** A

> ⚠️ The printed solution writes the first slope factor as (−y/2); the slope at (1, 2) is −4·1/2, which is what is typed here.

**Solution:**

Equation of ellipse $4x^2 + y^2 = 8$

$\dfrac{dy}{dx} = -\dfrac{4x}{y}$

tangent at $(1, 2)$ and $(a, b)$ are perpendicular

$\left(-\dfrac{4}{2}\right)\left(-\dfrac{4a}{b}\right) = -1$

$b = -8a\quad\ldots$(i)

$(a, b)$ lies on ellipse

$4a^2 + b^2 = 8$ (from eq. (i))

$4a^2 + 64a^2 = 8$

$a^2 = \dfrac{8}{68} = \dfrac{2}{17}$


---

## Q17 · Limits and Derivatives · OK · PDF page 28

$\displaystyle\lim_{x \to 0} \dfrac{\sin^2 x}{\sqrt{2} - \sqrt{1 + \cos x}}$ equals –

- **(A)** $4$
- **(B)** $2\sqrt{2}$
- **(C)** $4\sqrt{2}$ ✅
- **(D)** $\sqrt{2}$

**Answer:** C

**Solution:**

$\displaystyle\lim_{x \to 0} \dfrac{\sin^2 x}{\sqrt{2} - \sqrt{1 + \cos x}}$

$\displaystyle\lim_{x \to 0} \left(\dfrac{\sin^2 x}{\sqrt{2} - \sqrt{1 + \cos x}}\right)\left(\dfrac{\sqrt{2} + \sqrt{1 + \cos x}}{\sqrt{2} + \sqrt{1 + \cos x}}\right)$

$\displaystyle\lim_{x \to 0} \left(\dfrac{\sin^2 x}{1 - \cos x}\right)(\sqrt{2} + \sqrt{1 + \cos x})$

$\displaystyle\lim_{x \to 0} \dfrac{\sin^2 x}{2\sin^2\left(\frac{x}{2}\right)}(\sqrt{2} + \sqrt{1 + \cos x})$

$\displaystyle\lim_{x \to 0} \dfrac{1}{2}\left(\dfrac{\sin x}{x}\right)^2 \times x^2 \times \left(\dfrac{x/2}{\sin x/2}\right)^2 \times \dfrac{1}{\left(\frac{x^2}{4}\right)} \times (\sqrt{2} + \sqrt{1 + \cos x})$

$= \dfrac{1}{2} \times 4 \times 2\sqrt{2} = 4\sqrt{2}$


---

## Q18 · Trigonometric Functions · OK · PDF page 28

If $\cos(\alpha + \beta) = \dfrac{3}{5}$, $\sin(\alpha - \beta) = \dfrac{5}{13}$ and $0 \lt \alpha, \beta \lt \dfrac{\pi}{4}$, then $\tan(2\alpha)$ is equal to –

- **(A)** $\frac{63}{52}$
- **(B)** $\frac{63}{16}$ ✅
- **(C)** $\frac{33}{52}$
- **(D)** $\frac{21}{16}$

**Answer:** B

**Solution:**

$\cos(\alpha + \beta) = \dfrac{3}{5}\qquad \tan(\alpha + \beta) = \dfrac{4}{3}$

$\sin(\alpha - \beta) = \dfrac{5}{13}\qquad \tan(\alpha - \beta) = \dfrac{5}{12}$

$\tan(2\alpha) = \tan((\alpha + \beta) + (\alpha - \beta))$

$= \dfrac{\tan(\alpha + \beta) + \tan(\alpha - \beta)}{1 - \tan(\alpha + \beta)\tan(\alpha - \beta)}$

$= \dfrac{\frac{4}{3} + \frac{5}{12}}{1 - \frac{4}{3} \times \frac{5}{12}} = \dfrac{48 + 15}{36 - 20} = \dfrac{63}{16}$


---

## Q19 · Binomial Theorem · OK · PDF page 28

The sum of the series $2\cdot{}^{20}C_0 + 5\cdot{}^{20}C_1 + 8\cdot{}^{20}C_2 + 11\cdot{}^{20}C_3 + \ldots + 62\cdot{}^{20}C_{20}$ is equal to –

- **(A)** $2^{23}$
- **(B)** $2^{25}$ ✅
- **(C)** $2^{26}$
- **(D)** $2^{24}$

**Answer:** B

**Solution:**

$S = 2\cdot{}^{20}C_0 + 5\cdot{}^{20}C_1 + \ldots\ldots 59\cdot{}^{20}C_{19} + 62\cdot{}^{20}C_{20}\quad\ldots$(i)

$S = 62\cdot{}^{20}C_{20} + 59\cdot{}^{20}C_{19} + \ldots\ldots + 5\cdot{}^{20}C_1 + 2\cdot{}^{20}C_0\quad\ldots$(ii)

Add equation (i) & (ii)

$2S = 64\left[{}^{20}C_0 + {}^{20}C_1 + {}^{20}C_2 + \ldots\ldots + {}^{20}C_{20}\right]$

$2S = 64 \cdot 2^{20}$

$S = 64 \cdot 2^{19}$

$S = 2^6 \cdot 2^{19} = 2^{25}$


---

## Q20 · Three Dimensional Geometry · OK · PDF page 29

The length of the perpendicular from the point $(2, -1, 4)$ on the straight line, $\dfrac{x + 3}{10} = \dfrac{y - 2}{-7} = \dfrac{z}{1}$ is –

- **(A)** greater than 3 but less then 4 ✅
- **(B)** greater than 2 but less than 3
- **(C)** greater than 4
- **(D)** less than 2

**Answer:** A

> ⚠️ The printed solution writes the third ratio of the line as 3/1 = λ; it is z/1 = λ.

**Solution:**

<img src="images/jeemain-2019-04-08-s1-mat-q20/1.png" alt="point A(2, -1, 4) with a perpendicular AB, with a right-angle mark at B, dropped to a horizontal line; B has coordinates (10 lambda minus 3, minus 7 lambda plus 2, lambda)">

Drs of AB $= (10\lambda - 5, -7\lambda + 3, \lambda - 4)$

Drs of given line $= (10, -7, 1)$

$10(10\lambda - 5) - 7(-7\lambda + 3) + (\lambda - 4) = 0$

$100\lambda - 50 + 49\lambda - 21 + \lambda - 4 = 0$

$150\lambda = 75$

$\lambda = \dfrac{1}{2}$

Point $B\left(2, -\dfrac{3}{2}, \dfrac{1}{2}\right)$

Distance length $AB = \dfrac{5}{\sqrt{2}} = 3.53$


---

## Q21 · Application of Derivatives · OK · PDF page 29

Let $f : [0, 2] \to R$ be a twice differentiable function such that $f''(x) > 0$, for all $x \in (0, 2)$. If $\phi(x) = f(x) + f(2 - x)$, then $\phi$ is –

- **(A)** increasing on $(0, 2)$
- **(B)** increasing on $(0, 1)$ and decreasing on $(1, 2)$
- **(C)** decreasing on $(0, 2)$
- **(D)** decreasing on $(0, 1)$ and increasing on $(1, 2)$ ✅

**Answer:** D

> ⚠️ In the printed solution the last step of the decreasing case reads x > 1 where x < 1 is meant.

**Solution:**

Given that $f''(x) > 0\qquad x \in (0, 2)$

i.e. $f'(x)$ is increasing function

$\phi(x) = f(x) + f(2 - x)$

$\phi'(x) = f'(x) - f'(2 - x)$

$\phi(x)$ is increasing i.e. $\phi'(x) > 0$: $f'(x) - f'(2 - x) > 0$, $f'(x) > f'(2 - x)$, $x > 2 - x$, $2x > 2$, $x > 1$, i.e. $x \in (1, 2)$

$\phi(x)$ is decreasing i.e. $\phi'(x) \lt 0$: $f'(x) - f'(2 - x) \lt 0$, $f'(x) \lt f'(2 - x)$, $x \lt 2 - x$, $x > 1$ [sic], i.e. $x \in (0, 1)$


---

## Q22 · Determinants · OK · PDF page 30

The greatest value of $c \in R$ for which the system of linear equations

$x - cy - cz = 0$<br>$cx - y + cz = 0$<br>$cx + cy - z = 0$

has a non-trivial solution, is –

- **(A)** $\frac{1}{2}$ ✅
- **(B)** $0$
- **(C)** $2$
- **(D)** $-1$

**Answer:** A

**Solution:**

$\begin{vmatrix} 1 & -c & -c \\ c & -1 & c \\ c & c & -1 \end{vmatrix} = 0$

$1(1 - c^2) + c(-c - c^2) - c(c^2 + c) = 0$

$1 - c^2 - c^2 - c^3 - c^3 - c^2 = 0$

$2c^3 + 3c^2 - 1 = 0$

$c = -1$

$c = \dfrac{1}{2}$

Maximum value of $c = \dfrac{1}{2}$


---

## Q23 · Vector Algebra · OK · PDF page 30

The magnitude of the projection of the vector $2\hat{i} + 3\hat{j} + \hat{k}$ on the vector perpendicular to the plane containing the vectors $\hat{i} + \hat{j} + \hat{k}$ and $\hat{i} + 2\hat{j} + 3\hat{k}$, is –

- **(A)** $\frac{\sqrt{3}}{2}$
- **(B)** $\sqrt{\frac{3}{2}}$ ✅
- **(C)** $3\sqrt{6}$
- **(D)** $\sqrt{6}$

**Answer:** B

**Solution:**

Vector $\perp$ to given to vectors is

$\vec{a} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 1 \\ 1 & 2 & 3 \end{vmatrix}$

$\vec{a} = \hat{i} - 2\hat{j} + \hat{k}$

projection of $\vec{b}$ in direction of $\vec{a} = \dfrac{|\vec{a}\cdot\vec{b}|}{|\vec{a}|}$

$= \dfrac{|(\hat{i} - 2\hat{j} + \hat{k})\cdot(2\hat{i} + 3\hat{j} + \hat{k})|}{\sqrt{6}}$

$= \dfrac{|2 - 6 + 1|}{\sqrt{6}} = \dfrac{3}{\sqrt{6}} = \sqrt{\dfrac{3}{2}}$


---

## Q24 · Statistics · OK · PDF page 31

The mean and variance of seven observations are 8 and 16, respectively. If 5 of the observations are 2, 4, 10, 12, 14, then the product of the remaining two observations is –

- **(A)** $45$
- **(B)** $48$ ✅
- **(C)** $49$
- **(D)** $40$

**Answer:** B

**Solution:**

Let unknown observation are $x_1$ & $x_2$

$\dfrac{2 + 4 + 10 + 12 + 14 + x_1 + x_2}{7} = 8$

$x_1 + x_2 = 14\quad\ldots$(i)

$\dfrac{1}{7}\Sigma x_i^2 - (\bar{x})^2 = 16$ (given)

$\dfrac{1}{7}(2^2 + 4^2 + 10^2 + 12^2 + 14^2 + x_1^2 + x_2^2) - (8)^2 = 16$

$x_1^2 + x_2^2 = 100$

$(x_1 + x_2)^2 - 2x_1x_2 = 100$

$2x_1x_2 = 96$

$x_1x_2 = 48$


---

## Q25 · Application of Integrals · OK · PDF page 31

The area (in sq. units) of the region $A = \{(x, y) \in R \times R\,|\,0 \le x \le 3,\ 0 \le y \le 4,\ y \le x^2 + 3x\}$ is –

- **(A)** $8$
- **(B)** $\frac{53}{6}$
- **(C)** $\frac{26}{3}$
- **(D)** $\frac{59}{6}$ ✅

**Answer:** D

> ⚠️ The question printed y ≤ x^2 + 3, a misprint for y ≤ x^2 + 3x (the solution and figure use it, and x^2 + 3 would give 34/3, no option); restored. The curve meets y = 4 at x = 1, so the area is 1/3 + 3/2 + 2 × 4 = 59/6, option 4.

**Solution:**

$y \le x^2 + 3x$

$0 \le x \le 3$

<img src="images/jeemain-2019-04-08-s1-mat-q25/1.png" alt="parabola y = x squared + 3x through the origin, cut by the horizontal line y = 4 and the vertical lines x = 1 and x = 3; the region between y = 0 and y = 4, under the parabola and up to x = 3, is shaded, with height 4 and width 2 marked between x = 1 and x = 3, and the point (3, 12) on the parabola">

Required region

$= \displaystyle\int_0^1 [x^2 + 3x]\,dx + [2 \times 4]$

$= \left[\dfrac{x^3}{3} + \dfrac{3}{2}x^2\right]_0^1 + 8$

$= \dfrac{2 + 9 + 48}{6} = \dfrac{59}{6}$


---

## Q26 · Inverse Trigonometric Functions · OK · PDF page 32

If $\alpha = \cos^{-1}\left(\dfrac{3}{5}\right)$, $\beta = \tan^{-1}\left(\dfrac{1}{3}\right)$, where $0 \lt \alpha, \beta \lt \dfrac{\pi}{2}$, then $\alpha - \beta$ is equal to –

- **(A)** $\tan^{-1}\left(\frac{9}{5\sqrt{10}}\right)$
- **(B)** $\sin^{-1}\left(\frac{9}{5\sqrt{10}}\right)$ ✅
- **(C)** $\tan^{-1}\left(\frac{9}{14}\right)$
- **(D)** $\cos^{-1}\left(\frac{9}{5\sqrt{10}}\right)$

**Answer:** B

> ⚠️ The argument of β = tan^-1 was missing in the source; restored as 1/3, the value the solution uses. Then α - β = tan^-1(4/3) - tan^-1(1/3) = tan^-1(9/13) = sin^-1(9/√250) = sin^-1(9/(5√10)), option 2.

**Solution:**

$\alpha = \cos^{-1}\left(\dfrac{3}{5}\right) = \tan^{-1}\left(\dfrac{4}{3}\right)$

$\beta = \tan^{-1}\left(\dfrac{1}{3}\right)$

$\alpha - \beta = \tan^{-1}\left(\dfrac{4}{3}\right) - \tan^{-1}\left(\dfrac{1}{3}\right)$

$= \tan^{-1}\left(\dfrac{\frac{4}{3} - \frac{1}{3}}{1 + \frac{4}{3} \times \frac{1}{3}}\right) = \tan^{-1}\left(\dfrac{1}{1 + \frac{4}{9}}\right) = \tan^{-1}\left(\dfrac{9}{13}\right)$

$= \sin^{-1}\left(\dfrac{9}{\sqrt{(13)^2 + 9^2}}\right) = \sin^{-1}\left(\dfrac{9}{\sqrt{250}}\right)$

$= \sin^{-1}\left(\dfrac{9}{5\sqrt{10}}\right)$


---

## Q27 · Application of Derivatives · OK · PDF page 32

If $S_1$ and $S_2$ are respectively the sets of local minimum and local maximum points of the function, $f(x) = 9x^4 + 12x^3 - 36x^2 + 25$, $x \in R$, then –

- **(A)** $S_1 = \{-2, 0\};\ S_2 = \{1\}$
- **(B)** $S_1 = \{-1\};\ S_2 = \{0, 2\}$
- **(C)** $S_1 = \{-2, 1\};\ S_2 = \{0\}$ ✅
- **(D)** $S_1 = \{-2\};\ S_2 = \{0, 1\}$

**Answer:** C

**Solution:**

$f(x) = 9x^4 + 12x^3 - 36x^2 + 25$

$f'(x) = 36x^3 + 36x^2 - 72x$

$f'(x) = 36x(x^2 + x - 2)$

$f'(x) = 36x(x + 2)(x - 1)$

Sign of $f'(x)$: negative for $x \lt -2$, positive on $(-2, 0)$, negative on $(0, 1)$, positive for $x > 1$; so $-2$ is a minima, $0$ a maxima and $1$ a minima.

$S_1 = \{-2, 1\}$

$S_2 = \{0\}$


---

## Q28 · Matrices · OK · PDF page 33

Let $A = \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix}$, $(\alpha \in R)$ such that $A^{32} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Then a value of $\alpha$ is –

- **(A)** $\frac{\pi}{64}$ ✅
- **(B)** $0$
- **(C)** $\frac{\pi}{32}$
- **(D)** $\frac{\pi}{16}$

**Answer:** A

**Solution:**

$A = \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}$

$A^2 = \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}\begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}$

$A^2 = \begin{bmatrix} \cos 2\alpha & -\sin 2\alpha \\ \sin 2\alpha & \cos 2\alpha \end{bmatrix}$

Similarly

$A^{32} = \begin{bmatrix} \cos 32\alpha & -\sin 32\alpha \\ \sin 32\alpha & \cos 32\alpha \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$

$32\alpha = \dfrac{\pi}{2}$

$\alpha = \dfrac{\pi}{64}$


---

## Q29 · Complex Numbers and Quadratic Equations · OK · PDF page 33

If $\alpha$ and $\beta$ be the roots of the equation $x^2 - 2x + 2 = 0$, then the least value of n for which $\left(\dfrac{\alpha}{\beta}\right)^n = 1$ is –

- **(A)** $3$
- **(B)** $5$
- **(C)** $4$ ✅
- **(D)** $2$

**Answer:** C

**Solution:**

$x^2 - 2x + 2 = 0$

$(x - 1)^2 = -1$

$x = 1 + i$ & $1 - i$

Let $\alpha = 1 + i$, $\beta = 1 - i$

$\dfrac{\alpha}{\beta} = \dfrac{1 + i}{1 - i} = \dfrac{(1 + i)^2}{2} = \dfrac{1 + i^2 + 2i}{2}$

$\dfrac{\alpha}{\beta} = i$

$\left(\dfrac{\alpha}{\beta}\right)^n = (i)^n = 1$

least value of $n = 4$


---

## Q30 · Sets · OK · PDF page 33

The contrapositive of the statement “If you are born in India, then you are a citizen of India”, is –

- **(A)** If you are a citizen of India, then you are born in India
- **(B)** If you are born in India, then you are not a citizen of India
- **(C)** if you are not a citizen of India, then you are not born in India ✅
- **(D)** If you are not born in India, then you are not a citizen of India

**Answer:** C

**Solution:**

Contrapositive of given statement is. If you are not a citizen of India, then you are not born in India.
