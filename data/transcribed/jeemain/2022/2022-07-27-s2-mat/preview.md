# 27 Jul 2022 Shift 2 · Maths

30 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-07-27-s2/careerpoint_que_1733313454.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 22

The domain of the function $f(x) = \sin^{-1}[2x^2 - 3] + \log_2(\log_{1/2}(x^2 - 5x + 5))$, where $[t]$ is the greatest integer function, is

- **(A)** $\left(-\sqrt{\frac{5}{2}}, \frac{5 - \sqrt{5}}{2}\right)$
- **(B)** $\left(\frac{5 - \sqrt{5}}{2}, \frac{5 + \sqrt{5}}{2}\right)$
- **(C)** $\left(1, \frac{5 - \sqrt{5}}{2}\right)$ ✅
- **(D)** $\left(1, \frac{5 + \sqrt{5}}{2}\right)$

**Answer:** C

**Solution:**

$-1 \le 2x^2 - 3 \lt 2$

or $2 \le 2x^2 \lt 5$

or $1 \le x^2 \lt \frac{5}{2}$

$x \in \left(-\sqrt{\frac{5}{2}}, -1\right] \cup \left[1, \sqrt{\frac{5}{2}}\right)$

$\log_{1/2}(x^2 - 5x + 5) > 0$

$0 \lt x^2 - 5x + 5 \lt 1$

$x^2 - 5x + 5 > 0$ and $x^2 - 5x + 4 \lt 0$

$x \in \left(-\infty, \frac{5 - \sqrt{5}}{2}\right) \cup \left(\frac{5 + \sqrt{5}}{2}, \infty\right)$ and $x \in (-\infty, 1) \cup (4, \infty)$

Taking intersection, $x \in \left(1, \frac{5 - \sqrt{5}}{2}\right)$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 22

Let $S$ be the set of all $(\alpha, \beta)$, $\pi \lt \alpha, \beta \lt 2\pi$, for which the complex number $\frac{1 - i\sin\alpha}{1 + 2i\sin\alpha}$ is purely imaginary and $\frac{1 + i\cos\beta}{1 - 2i\cos\beta}$ is purely real. Let $Z_{\alpha\beta} = \sin 2\alpha + i\cos 2\beta$, $(\alpha, \beta) \in S$. Then $\displaystyle\sum_{(\alpha, \beta) \in S}\left(iZ_{\alpha\beta} + \frac{1}{i\overline{Z}_{\alpha\beta}}\right)$ is equal to

- **(A)** 3
- **(B)** 3i
- **(C)** 1 ✅
- **(D)** $2 - i$

**Answer:** C

> ⚠️ The last step of the printed solution is garbled in the source (it prints "2 + 1 2i over i - 2 = 1"); the answer is unaffected.

**Solution:**

$\because \frac{1 - i\sin\alpha}{1 + 2i\sin\alpha}$ is purely imaginary

$\therefore \frac{1 - i\sin\alpha}{1 + 2i\sin\alpha} + \frac{1 + i\sin\alpha}{1 - 2i\sin\alpha} = 0$

$\Rightarrow 1 - 2\sin^2\alpha = 0$

$\therefore \alpha = \frac{5\pi}{4}, \frac{7\pi}{4}$

and $\frac{1 + i\cos\beta}{1 - 2i\cos\beta}$ is purely real

$\frac{1 + i\cos\beta}{1 - 2i\cos\beta} - \frac{1 - i\cos\beta}{1 + 2i\cos\beta} = 0$

$\Rightarrow \cos\beta = 0$

$\therefore \beta = \frac{3\pi}{2}$

$\therefore S = \left\{\left(\frac{5\pi}{4}, \frac{3\pi}{2}\right), \left(\frac{7\pi}{4}, \frac{3\pi}{2}\right)\right\}$

$Z_{\alpha\beta} = 1 - i$ and $Z_{\alpha\beta} = -1 - i$


---

## Q3 · Complex Numbers and Quadratic Equations · NEEDS_REVIEW · PDF page 23

If $\alpha, \beta$ are the roots of the equation $x^2 - \left(5 + 3^{\sqrt{\log_3 5}} - 3^{\sqrt{\log_5 3}}\right) + 3\left(3^{(\log_3 5)^{\frac{1}{3}}} - 5^{(\log_5 3)^{\frac{2}{3}}} - 1\right) = 0$, then the equation, whose roots are $\alpha + \frac{1}{\beta}$ and $\beta + \frac{1}{\alpha}$, is

- **(A)** $3x^2 - 20x - 12 = 0$
- **(B)** $3x^2 - 10x - 4 = 0$ ✅
- **(C)** $3x^2 - 10x + 2 = 0$
- **(D)** $3x^2 - 20x + 16 = 0$

**Answer:** B

> ⚠️ The question as printed does not match its solution: the equation lacks the 'x' in the middle term (the solution notes this), and the printed second exponential is $3^{\sqrt{\log_5 3}}$ while the solution works with $5^{\sqrt{\log_5 3}}$. Kept as printed; the answer (option 2) follows the solution's reading.

**Solution:**

$3^{\sqrt{\log_3 5}} - 5^{\sqrt{\log_5 3}} = 3^{\sqrt{\log_3 5}} - \left(3^{\log_3 5}\right)^{\sqrt{\log_5 3}} = 0$

$3^{(\log_3 5)^{\frac{1}{3}}} - 5^{(\log_5 3)^{\frac{2}{3}}} = 5^{(\log_5 3)^{\frac{2}{3}}} - 5^{(\log_5 3)^{\frac{2}{3}}} = 0$

Note : IN the given equation 'x' is missing.

So $x^2 - 5x + 3(-1) = 0 \lt \begin{smallmatrix}\alpha \\ \beta\end{smallmatrix}$

$\alpha + \beta + \frac{1}{\alpha} + \frac{1}{\beta} = (\alpha + \beta) + \frac{\alpha + \beta}{\alpha\beta} = 5 - \frac{5}{3} = \frac{10}{3}$

$\left(\alpha + \frac{1}{\beta}\right)\left(\beta + \frac{1}{\alpha}\right) = 2 + \alpha\beta + \frac{1}{\alpha\beta} = 2 - 3 - \frac{1}{3} = \frac{-4}{3}$

So Equation must be option (2).


---

## Q4 · Matrices · OK · PDF page 23

Let $A = \begin{pmatrix} 4 & -2 \\ \alpha & \beta \end{pmatrix}$. If $A^2 + \gamma A + 18I = 0$, then $\det(A)$ is equal to \_\_\_\_\_\_\_\_ .

- **(A)** $-18$
- **(B)** 18 ✅
- **(C)** $-50$
- **(D)** 50

**Answer:** B

**Solution:**

Characteristic equation of A is given by

$|A - \lambda I| = 0$

$\begin{vmatrix} 4 - \lambda & -2 \\ \alpha & \beta - \lambda \end{vmatrix} = 0$

$\Rightarrow \lambda^2 - (4 + \beta)\lambda + (4\beta + 2\alpha) = 0$

So, $A^2 - (4 + \beta)A + (4\beta + 2\alpha)I = 0$

$|A| = 4\beta + 2\alpha = 18$


---

## Q5 · Continuity and Differentiability · OK · PDF page 23

If for $p \ne q \ne 0$, the function $f(x) = \frac{\sqrt[7]{p(729 + x)} - 3}{\sqrt[3]{729 + qx} - 9}$ is continuous at $x = 0$, then

- **(A)** $7pq\,f(0) - 1 = 0$
- **(B)** $63q\,f(0) - p^2 = 0$ ✅
- **(C)** $21q\,f(0) - p^2 = 0$
- **(D)** $7pq\,f(0) - 9 = 0$

**Answer:** B

**Solution:**

$f(x) = \frac{\sqrt[7]{p(729 + x)} - 3}{\sqrt[3]{729 + qx} - 9}$

for continuity at $x = 0$, $\displaystyle\lim_{x \to 0} f(x) = f(0)$

Now, $\therefore \displaystyle\lim_{x \to 0} f(x) = \lim_{x \to 0} \frac{\sqrt[7]{p(729 + x)} - 3}{\sqrt[3]{729 + qx} - 9}$

$\Rightarrow p = 3$ (To make indeterminant form)

So, $\displaystyle\lim_{x \to 0} f(x) = \lim_{x \to 0} \frac{(3^7 + 3x)^{\frac{1}{7}} - 3}{(729 + qx)^{\frac{1}{3}} - 9}$

$= \displaystyle\lim_{x \to 0} \frac{3\left[\left(1 + \frac{x}{3^6}\right)^{\frac{1}{7}} - 1\right]}{9\left[\left(1 + \frac{q}{729}x\right)^{\frac{1}{3}} - 1\right]} = \frac{1}{3} \cdot \frac{\frac{1}{7} \cdot \frac{1}{3^6}}{\frac{1}{3} \cdot \frac{q}{729}}$

$\therefore f(0) = \frac{1}{7q}$

$\therefore$ Option (2) is correct


---

## Q6 · Continuity and Differentiability · OK · PDF page 24

Let $f(x) = 2 + |x| - |x - 1| + |x + 1|$, $x \in R$. Consider

(S1) : $f'\left(-\frac{3}{2}\right) + f'\left(-\frac{1}{2}\right) + f'\left(\frac{1}{2}\right) + f'\left(\frac{3}{2}\right) = 2$

(S2) : $\displaystyle\int_{-2}^{2} f(x)\,dx = 12$

Then,

- **(A)** Both (S1) and (S2) are correct
- **(B)** Both (S1) and (S2) are wrong
- **(C)** Only (S1) is correct
- **(D)** Only (S2) is correct ✅

**Answer:** D

**Solution:**

$f(x) = 2 + |x| - |x - 1| + |x + 1|$, $x \in R$

$\therefore f(x) = \begin{cases} -x, & x \lt -1 \\ x + 2, & -1 \le x \lt 0 \\ 3x + 2, & 0 \le x \lt 1 \\ x + 4, & x \ge 1 \end{cases}$

$\therefore f'\left(-\frac{3}{2}\right) + f'\left(-\frac{1}{2}\right) + f'\left(\frac{1}{2}\right) + f'\left(\frac{3}{2}\right) = -1 + 1 + 3 + 1 = 4$

and $\displaystyle\int_{-2}^{2} f(x)\,dx = \int_{-2}^{-1} f(x)\,dx + \int_{-1}^{0} f(x)\,dx + \int_{0}^{1} f(x)\,dx + \int_{1}^{2} f(x)\,dx$

$= \left[-\frac{x^2}{2}\right]_{-2}^{-1} + \left[\frac{(x + 2)^2}{2}\right]_{-1}^{0} + \left[\frac{(3x + 2)^2}{6}\right]_{0}^{1} + \left[\frac{(x + 4)^2}{2}\right]_{1}^{2}$

$= \frac{3}{2} + \frac{3}{2} + \frac{7}{2} + \frac{11}{2} = \frac{24}{2} = 12$

$\therefore$ Only (S2) is correct


---

## Q7 · Sequences and Series · OK · PDF page 25

Let the sum of an infinite G.P., whose first term is $a$ and the common ratio is $r$, be 5. Let the sum of its first five terms be $\frac{98}{25}$. Then the sum of the first 21 terms of an AP, whose first term is $10\,ar$, $n^{\text{th}}$ term is $a_n$ and the common difference is $10\,ar^2$, is equal to

- **(A)** $21a_{11}$ ✅
- **(B)** $22a_{11}$
- **(C)** $15a_{16}$
- **(D)** $14a_{16}$

**Answer:** A

**Solution:**

Let first term of G.P. be $a$ and common ratio is $r$

Then, $\frac{a}{1 - r} = 5$ $\ldots$(i)

$a\frac{(r^5 - 1)}{(r - 1)} = \frac{98}{25} \Rightarrow 1 - r^5 = \frac{98}{125}$

$\therefore r^5 = \frac{27}{125}$, $r = \left(\frac{3}{5}\right)^{\frac{3}{5}}$

$\therefore$ Then, $S_{21} = \frac{21}{2}\left[2 \times 10ar + 20 \times 10ar^2\right]$

$= 21\left[10ar + 10 \cdot 10ar^2\right]$

$= 21a_{11}$


---

## Q8 · Application of Integrals · OK · PDF page 25

The area of the region enclosed by $y \le 4x^2$, $x^2 \le 9y$ and $y \le 4$, is equal to

- **(A)** $\frac{40}{3}$
- **(B)** $\frac{56}{3}$
- **(C)** $\frac{112}{3}$
- **(D)** $\frac{80}{3}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2022-07-27-s2-mat-q8/1.png" alt="the parabolas y = 4x squared and y = x squared over 9 opening upward from the origin, and the horizontal line y = 4 meeting them at (1, 4) and (6, 4) on the right (and symmetrically on the left); the small regions between the two parabolas below y = 4, one on each side of the y-axis, are shaded">

$y \le 4x^2$, $x^2 \le 9y$, $y \le 4$

So, required area

$A = 2\displaystyle\int_0^4 \left(3\sqrt{y} - \frac{1}{2}\sqrt{y}\right)dy$

$= 2 \cdot \frac{5}{2}\left[\frac{2}{3}y^{\frac{3}{2}}\right]_0^4$

$= \frac{10}{3}\left[4^{\frac{3}{2}} - 0\right] = \frac{80}{3}$


---

## Q9 · Integrals · OK · PDF page 26

$\displaystyle\int_0^2 \left(\left|2x^2 - 3x\right| + \left[x - \frac{1}{2}\right]\right)dx$, where $[t]$ is the greatest integer function, is equal to

- **(A)** $\frac{7}{6}$
- **(B)** $\frac{19}{12}$ ✅
- **(C)** $\frac{31}{12}$
- **(D)** $\frac{3}{2}$

**Answer:** B

**Solution:**

$\displaystyle\int_0^2 \left|2x^2 - 3x\right|dx + \int_0^2 \left[x - \frac{1}{2}\right]dx$

$= \displaystyle\int_0^{3/2} (3x - 2x^2)\,dx + \int_{3/2}^{2} (2x^2 - 3x)\,dx + \int_0^{1/2} -1\,dx + \int_{1/2}^{3/2} 0\,dx + \int_{3/2}^{2} 1\,dx$

$= \left(\frac{3x^2}{2} - \frac{2x^3}{3}\right)\Big|_0^{3/2} + \left(\frac{2x^3}{3} - \frac{3x^2}{2}\right)\Big|_{3/2}^{2} - \frac{1}{2} + \frac{1}{2}$

$= \left(\frac{27}{8} - \frac{27}{12}\right) + \left(\frac{16}{3} - 6 - \frac{27}{12} + \frac{27}{8}\right)$

$= \frac{19}{12}$


---

## Q10 · Differential Equations · OK · PDF page 26

Consider a curve $y = y(x)$ in the first quadrant as shown in the figure. Let the area $A_1$ is twice the area $A_2$. Then the normal to the curve perpendicular to the line $2x - 12y = 15$ does NOT pass through the point

<img src="images/jeemain-2022-07-27-s2-mat-q10/1.png" alt="first-quadrant curve y = y(x) rising from the x-axis through the point (4, 2) and continuing upward to the right; the region between the curve and the x-axis from x = 4 up to the point (x, y) is hatched with vertical lines and labelled A1, and the region between the curve and the y-axis from y = 2 up to y is hatched with horizontal lines and labelled A2">

- **(A)** $(6, 21)$
- **(B)** $(8, 9)$
- **(C)** $(10, -4)$ ✅
- **(D)** $(12, -15)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2022-07-27-s2-mat-q10/2.png" alt="the same figure: first-quadrant curve y = y(x) through (4, 2) and the point (x, y), with the vertically hatched area A1 under the curve from x = 4 and the horizontally hatched area A2 between the curve and the y-axis from y = 2 to y">

$A_1 + A_2 = xy - 8$ &amp; $A_1 = 2A_2$

$A_1 + \frac{A_1}{2} = xy - 8$

$A_1 = \frac{2}{3}(xy - 8)$

$\displaystyle\int_4^x f(x)\,dx = \frac{2}{3}\left(xf(x) - 8\right)$

Differentiate w.r.t. x

$f(x) = \frac{2}{3}\{xf'(x) + f(x)\}$

$\frac{2}{3}xf'(x) = \frac{1}{3}f(x)$

$2\displaystyle\int \frac{f'(x)}{f(x)}dx = \int \frac{dx}{x}$

$2\ln f(x) = \ln x + \ln c$

$f^2(x) = cx$

Which passes through (4, 2)

$4 = c \times 4 \Rightarrow c = 1$

Equation of required curve

$y^2 = x$

Equation of normal having slope $(-6)$ is

$y = -6x - 2\left(\frac{1}{4}\right)(-6) - \frac{1}{4}(-6)^3$

$y = -6x + 57$

Which does not pass through $(10, -4)$


---

## Q11 · Straight Lines · OK · PDF page 27

The equations of the sides $AB$, $BC$ and $CA$ of a triangle $ABC$ are $2x + y = 0$, $x + py = 39$ and $x - y = 3$ respectively and $P(2, 3)$ is its circumcentre. Then which of the following is <b>NOT</b> true?

- **(A)** $(AC)^2 = 9p$
- **(B)** $(AC)^2 + p^2 = 136$
- **(C)** $32 \lt \text{area}(\triangle ABC) \lt 36$
- **(D)** $34 \lt \text{area}(\triangle ABC) \lt 38$ ✅

**Answer:** D

**Solution:**

Intersection of $2x + y = 0$ and $x - y = 3$ : $A(1, -2)$

<img src="images/jeemain-2022-07-27-s2-mat-q11/1.png" alt="triangle ABC with A(1, -2) at the top, B at the bottom left and C at the bottom right; side AB lies on 2x + y = 0, side AC on x - y = 3 and the base BC on x + py = 39; the circumcentre P(2, 3) is marked inside the triangle">

Equation of perpendicular bisector of $AB$ is

$x - 2y = -4$

Equation of perpendicular bisector of $AC$ is

$x + y = 5$

Point $B$ is the image of $A$ in line $x - 2y + 4 = 0$

which can be obtained as $B\left(\frac{-13}{5}, \frac{26}{5}\right)$

Similarly vertex $C$ : $(7, 4)$

Equation of line $BC$ : $x + 8y = 39$

So, $p = 8$

$AC = \sqrt{(7 - 1)^2 + (4 + 2)^2} = 6\sqrt{2}$

Area of triangle $ABC = 32.4$


---

## Q12 · Conic Sections · OK · PDF page 28

A circle $C_1$ passes through the origin $O$ and has diameter 4 on the positive $x$-axis. The line $y = 2x$ gives a chord $OA$ of circle $C_1$. Let $C_2$ be the circle with $OA$ as a diameter. If the tangent to $C_2$ at the point $A$ meets the $x$-axis at $P$ and $y$-axis at $Q$, then $QA : AP$ is equal to

- **(A)** 1 : 4 ✅
- **(B)** 1 : 5
- **(C)** 2 : 5
- **(D)** 1 : 3

**Answer:** A

**Solution:**

Equation of $C_1$

$x^2 + y^2 - 4x = 0$

Intersection with

$y = 2x$

$x^2 + 4x^2 - 4x = 0$

$5x^2 - 4x = 0 \Rightarrow x = 0, \frac{4}{5}$

$y = 0, \frac{8}{5}$

$A : \left(\frac{4}{5}, \frac{8}{5}\right)$

<img src="images/jeemain-2022-07-27-s2-mat-q12/1.png" alt="circle C1 through the origin O meeting the x-axis again at (4, 0) with centre (2, 0), the line y = 2x through O meeting C1 at A, and the smaller circle C2 drawn with OA as diameter">

Tangent of $C_2$ at $A\left(\frac{4}{5}, \frac{8}{5}\right)$

$x + 2y = 4 \Rightarrow P : (4, 0),\ Q : (0, 2)$

$QA : AP = 1 : 4$


---

## Q13 · Conic Sections · OK · PDF page 28

If the length of the latus rectum of a parabola, whose focus is $(a, a)$ and the tangent at its vertex is $x + y = a$, is 16, then $|a|$ is equal to :

- **(A)** $2\sqrt{2}$
- **(B)** $2\sqrt{3}$
- **(C)** $4\sqrt{2}$ ✅
- **(D)** 4

**Answer:** C

**Solution:**

Equation of tangent at vertex : $L \equiv x + y - a = 0$

Focus : $F \equiv (a, a)$

Perpendicular distance of $L$ from $F$

$= \left|\frac{a + a - a}{\sqrt{2}}\right| = \left|\frac{a}{\sqrt{2}}\right|$

Length of latus rectum $= 4\left|\frac{a}{\sqrt{2}}\right|$

Given $4 \cdot \left|\frac{a}{\sqrt{2}}\right| = 16$

$\Rightarrow |a| = 4\sqrt{2}$


---

## Q14 · Three Dimensional Geometry · OK · PDF page 29

If the length of the perpendicular drawn from the point $P(a, 4, 2)$, $a \gt 0$ on the line $\frac{x + 1}{2} = \frac{y - 3}{3} = \frac{z - 1}{-1}$ is $2\sqrt{6}$ units and $Q(\alpha_1, \alpha_2, \alpha_3)$ is the image of the point $P$ in this line, then $a + \displaystyle\sum_{i=1}^{3} \alpha_i$ equal to :

- **(A)** 7
- **(B)** 8 ✅
- **(C)** 12
- **(D)** 14

**Answer:** B

**Solution:**

$PR$ is perpendicular to given line, so

$R(2\lambda - 1, 3\lambda + 3, -\lambda + 1)$

$2(2\lambda - 1 - a) + 3(3\lambda - 1) - 1(-\lambda - 1) = 0$

$\Rightarrow a = 7\lambda - 2$

Now $\because PR = 2\sqrt{6}$

$\Rightarrow (-5\lambda + 1)^2 + (3\lambda - 1)^2 + (\lambda + 1)^2 = 24$

$\Rightarrow 5\lambda^2 - 2\lambda - 3 = 0 \Rightarrow \lambda = 1$ or $-\frac{3}{5}$

$\because a \gt 0$ so $\lambda = 1$ and $a = 5$

Now $\displaystyle\sum_{i=1}^{3} \alpha_i = 2(\text{Sum of co-ordinate of } R) - (\text{Sum of coordinates of } P)$

$= 2(7) - 11 = 3$

$a + \displaystyle\sum_{i=1}^{3} \alpha_i = 5 + 3 = 8$


---

## Q15 · Three Dimensional Geometry · OK · PDF page 29

If the line of intersection of the planes $ax + by = 3$ and $ax + by + cz = 0$, $a \gt 0$ makes an angle $30^\circ$ with the plane $y - z + 2 = 0$, then the direction cosines of the line are :

- **(A)** $\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, 0$
- **(B)** $\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}, 0$ ✅
- **(C)** $\frac{1}{\sqrt{5}}, -\frac{2}{\sqrt{5}}, 0$
- **(D)** $\frac{1}{2}, -\frac{\sqrt{3}}{2}, 0$

**Answer:** B

**Solution:**

$P_1 : ax + by + 0z = 3$, normal vector : $\vec{n}_1 = (a, b, 0)$

$P_2 : ax + by + cz = 0$, normal vector : $\vec{n}_2 = (a, b, c)$

Vector parallel to the line of intersection $= \vec{n}_1 \times \vec{n}_2$

$\vec{n}_1 \times \vec{n}_2 = (bc, -ac, 0)$

Vector normal to $0 \cdot x + y - z + 2 = 0$ is $\vec{n}_3 = (0, 1, -1)$

Angle between line and plane is $30^\circ$

$\Rightarrow \left|\frac{0 - ac + 0}{\sqrt{b^2c^2 + c^2a^2}\sqrt{2}}\right| = \frac{1}{2}$

$\Rightarrow a^2 = b^2$

Hence, $\vec{n}_1 \times \vec{n}_2 = (ac, -ac, 0)$

Direction ratios $= \left(\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}, 0\right)$


---

## Q16 · Probability · OK · PDF page 30

Let $X$ have a binomial distribution $B(n, p)$ such that the sum and the product of the mean and variance of $X$ are 24 and 128 respectively. If $P(X \gt n - 3) = \frac{k}{2^n}$, then $k$ is equal to

- **(A)** 528
- **(B)** 529 ✅
- **(C)** 629
- **(D)** 630

**Answer:** B

**Solution:**

Mean $= np = 16$

Variance $= npq = 8$

$\Rightarrow q = p = \frac{1}{2}$ and $n = 32$

$P(x \gt n - 3) = p(x = n - 2) + p(x = n - 1) + p(x = n)$

$= \left({}^{32}C_2 + {}^{32}C_1 + {}^{32}C_0\right) \cdot \frac{1}{2^n}$

$= \frac{529}{2^n}$


---

## Q17 · Probability · OK · PDF page 30

A six faced die is biased such that $3 \times P$ (a prime number) $= 6 \times P$ (a composite number) $= 2 \times P(1)$. Let $X$ be a random variable that counts the number of times one gets a perfect square on some throws of this die. If the die is thrown twice, then the mean of $X$ is

- **(A)** $\frac{3}{11}$
- **(B)** $\frac{5}{11}$
- **(C)** $\frac{7}{11}$
- **(D)** $\frac{8}{11}$ ✅

**Answer:** D

**Solution:**

Let $P$(a prime number) $= \alpha$

$P$(a composite number) $= \beta$ and $P(1) = \gamma$

$\because 3\alpha = 6\beta = 2\gamma = k$ (say) and $3\alpha + 2\beta + \gamma = 1$

$\Rightarrow k + \frac{k}{3} + \frac{k}{2} = 1 \Rightarrow k = \frac{6}{11}$

Mean $= np$ where $n = 2$

and $p$ = probability of getting perfect square

$= P(1) + P(4) = \frac{k}{2} + \frac{k}{6} = \frac{4}{11}$

So, mean $= 2 \cdot \left(\frac{4}{11}\right) = \frac{8}{11}$


---

## Q18 · Trigonometric Functions · OK · PDF page 31

The angle of elevation of the top $P$ of a vertical tower $PQ$ of height 10 from a point $A$ on the horizontal ground is $45^\circ$. Let $R$ be a point on $AQ$ and from a point $B$, vertically above $R$, the angle of elevation of $P$ is $60^\circ$. If $\angle BAQ = 30^\circ$, $AB = d$ and the area of the trapezium $PQRB$ is $\alpha$, then the ordered pair $(d, \alpha)$ is

- **(A)** $\left(10(\sqrt{3} - 1), 25\right)$ ✅
- **(B)** $\left(10(\sqrt{3} - 1), \frac{25}{2}\right)$
- **(C)** $\left(10(\sqrt{3} + 1), 25\right)$
- **(D)** $\left(10(\sqrt{3} + 1), \frac{25}{2}\right)$

**Answer:** A

**Solution:**

Let $BR = x$

<img src="images/jeemain-2022-07-27-s2-mat-q18/1.png" alt="vertical tower PQ of height 10 with P at the top and Q on the ground; point A on the ground at distance 10 from Q, with the line AP making 45 degrees (the marked 15 degrees and 30 degrees are the angles between AP, AB and the ground); B lies on AB of length d at 30 degrees to the ground, R is the foot of the vertical BR of height x on AQ, and the line from B to P makes 60 degrees with the horizontal">

$\frac{x}{d} = \frac{1}{2} \Rightarrow x = \frac{d}{2}$

$\frac{10 - x}{10 - x\sqrt{3}} = \sqrt{3} \Rightarrow 10 - x = 10\sqrt{3} - 3x$

$2x = 10(\sqrt{3} - 1)$

$x = 5(\sqrt{3} - 1)$

$d = 2x = 10(\sqrt{3} - 1)$

$\alpha = \frac{1}{2}(x + 10)(10 - x\sqrt{3}) = \text{Area}(PQRB)$

$= \frac{1}{2}\left(5\sqrt{3} - 5 + 10\right)\left(10 - 5\sqrt{3}(\sqrt{3} - 1)\right)$

$= \frac{1}{2}\left(5\sqrt{3} + 5\right)\left(10 - 15 + 5\sqrt{3}\right) = \frac{1}{2}(75 - 25) = 25$


---

## Q19 · Trigonometric Functions · OK · PDF page 31

Let $S = \left\{\theta \in \left(0, \frac{\pi}{2}\right) : \displaystyle\sum_{m=1}^{9} \sec\left(\theta + (m - 1)\frac{\pi}{6}\right)\sec\left(\theta + \frac{m\pi}{6}\right) = -\frac{8}{\sqrt{3}}\right\}$. Then

- **(A)** $S = \left\{\frac{\pi}{12}\right\}$
- **(B)** $S = \left\{\frac{2\pi}{3}\right\}$
- **(C)** $\displaystyle\sum_{\theta \in S} \theta = \frac{\pi}{2}$ ✅
- **(D)** $\displaystyle\sum_{\theta \in S} \theta = \frac{3\pi}{4}$

**Answer:** C

**Solution:**

$S = \left\{\theta \in \left(0, \frac{\pi}{2}\right) : \displaystyle\sum_{m=1}^{9} \sec\left(\theta + (m - 1)\frac{\pi}{6}\right)\sec\left(\theta + \frac{m\pi}{6}\right) = -\frac{8}{\sqrt{3}}\right\}$

$\displaystyle\sum_{m=1}^{9} \frac{1}{\cos\left(\theta + (m - 1)\frac{\pi}{6}\right)\cos\left(\theta + m\frac{\pi}{6}\right)}$

$\frac{1}{\sin\left(\frac{\pi}{6}\right)}\displaystyle\sum_{m=1}^{9} \frac{\sin\left[\left(\theta + \frac{m\pi}{6}\right) - \left(\theta + (m - 1)\frac{\pi}{6}\right)\right]}{\cos\left(\theta + (m - 1)\frac{\pi}{6}\right)\cos\left(\theta + m\frac{\pi}{6}\right)}$

$= 2\displaystyle\sum_{m=1}^{9} \left[\tan\left(\theta + \frac{m\pi}{6}\right) - \tan\left(\theta + (m - 1)\frac{\pi}{6}\right)\right]$

Now, $m = 1$: $2\left[\tan\left(\theta + \frac{\pi}{6}\right) - \tan\theta\right]$

$m = 2$: $2\left[\tan\left(\theta + \frac{2\pi}{6}\right) - \tan\left(\theta + \frac{\pi}{6}\right)\right]$

$\vdots$

$m = 9$: $2\left[\tan\left(\theta + \frac{9\pi}{6}\right) - \tan\left(\theta + 8\frac{\pi}{6}\right)\right]$

$\therefore\ 2\left[\tan\left(\theta + \frac{3\pi}{2}\right) - \tan\theta\right] = \frac{-8}{\sqrt{3}}$

$= 2[\cot\theta + \tan\theta] = \frac{-8}{\sqrt{3}}$

$= -\frac{2 \times 2}{2\sin\theta\cos\theta} = \frac{-8}{\sqrt{3}}$

$= \frac{1}{\sin 2\theta} = \frac{2}{\sqrt{3}}$

$\Rightarrow \sin 2\theta = \frac{\sqrt{3}}{2}$

$2\theta = \frac{\pi}{3}$ or $2\theta = \frac{2\pi}{3}$

$\theta = \frac{\pi}{6}$ or $\theta = \frac{\pi}{3}$

$\displaystyle\sum \theta_1 = \frac{\pi}{6} + \frac{\pi}{3} = \frac{\pi}{2}$


---

## Q20 · Sets · OK · PDF page 31

If the truth value of the statement $(P \wedge (\sim R)) \rightarrow ((\sim R) \wedge Q)$ is $F$, then the truth value of which of the following is $F$ ?

- **(A)** $P \vee Q \rightarrow \sim R$
- **(B)** $R \vee Q \rightarrow \sim P$
- **(C)** $\sim (P \vee Q) \rightarrow \sim R$
- **(D)** $\sim (R \vee Q) \rightarrow \sim P$ ✅

**Answer:** D

**Solution:**

$P \wedge (\sim R) \rightarrow ((\sim R) \wedge Q) =$ False, where $X = P \wedge (\sim R)$ and $Y = (\sim R) \wedge Q$

$X \rightarrow Y =$ False

Truth table of $X \rightarrow Y$: (X, Y, X$\rightarrow$Y) = (F, F, T), (T, T, T), (F, T, T), (T, F, F)

$P \wedge \sim R = T$ and $(\sim R) \wedge Q = F$

$\Rightarrow P = T$

$\sim R = T \Rightarrow R = F$

$\Rightarrow P = T,\ Q = F$ and $R = F$

$T \wedge Q = F$

$\Rightarrow Q = F$

Now $\sim (R \vee Q) \rightarrow \sim P$

$\sim (F \vee F) \rightarrow F$

$F \rightarrow F =$ False


---

## Q21 · Matrices · OK · PDF page 33

Consider a matrix $A = \begin{bmatrix} \alpha & \beta & \gamma \\ \alpha^2 & \beta^2 & \gamma^2 \\ \beta + \gamma & \gamma + \alpha & \alpha + \beta \end{bmatrix}$, where $\alpha, \beta, \gamma$ are three distinct natural numbers. If $\frac{\det(\text{adj}(\text{adj}(\text{adj}\,A)))}{(\alpha - \beta)^{16}(\beta - \gamma)^{16}(\gamma - \alpha)^{16}} = 2^{32} \times 3^{16}$, then the number of such 3-tuples $(\alpha, \beta, \gamma)$ is \_\_\_\_\_\_\_\_ .


**Answer:** 42 (± 0)

**Solution:**

$\det(A) = \begin{vmatrix} \alpha & \beta & \gamma \\ \alpha^2 & \beta^2 & \gamma^2 \\ \beta + \gamma & \gamma + \alpha & \alpha + \beta \end{vmatrix}$

$R_3 \to R_3 + R_1$

$\Rightarrow (\alpha + \beta + \gamma)\begin{vmatrix} \alpha & \beta & \gamma \\ \alpha^2 & \beta^2 & \gamma^2 \\ 1 & 1 & 1 \end{vmatrix}$

$\therefore \det(A) = (\alpha + \beta + \gamma)(\alpha - \beta)(\beta - \gamma)(\gamma - \alpha)$

Also, $\det(\text{adj}(\text{adj}(\text{adj}(\text{adj}(A))))) = (\det(A))^{16}$

$\therefore \frac{(\alpha + \beta + \gamma)^{16}(\alpha - \beta)^{16}(\beta - \gamma)^{16}(\gamma - \alpha)^{16}}{(\alpha - \beta)^{16}(\beta - \gamma)^{16}(\gamma - \alpha)^{16}} = (4.3)^{16}$

$\Rightarrow \alpha + \beta + \gamma = 12$

$\Rightarrow (\alpha, \beta, \gamma)$ distinct natural triplets

$= {}^{11}C_2 - 1 - {}^{3}C_2(4)$

$= 55 - 1 - 12$

$= 42$


---

## Q22 · Relations and Functions · OK · PDF page 34

The number of functions $f$, from the set $A = \{x \in N : x^2 - 10x + 9 \le 0\}$ to the set $B = \{n^2 : n \in N\}$ such that $f(x) \le (x - 3)^2 + 1$, for every $x \in A$, is \_\_\_\_\_\_\_\_ .


**Answer:** 1440 (± 0)

**Solution:**

$A = \{x \in N, x^2 - 10x + 9 \le 0\}$

$= \{1, 2, 3, \ldots, 9\}$

$B = \{1, 4, 9, 16, \ldots\}$

$f(x) \le (x - 3)^2 + 1$

$f(1) \le 5,\ f(2) \le 2, \ldots, f(9) \le 37$

x = 1 has 2 choices

x = 2 has 1 choices

x = 3 has 1 choice

x = 4 has 1 choice

x = 5 has 2 choices

x = 6 has 3 choices

x = 7 has 4 choices

x = 8 has 5 choices

x = 9 has 6 choices

$\therefore$ Total functions $= 2 \times 1 \times 1 \times 1 \times 2 \times 3 \times 4 \times 5 \times 6 = 1440$


---

## Q23 · Binomial Theorem · OK · PDF page 34

Let for the $9^{\text{th}}$ term in the binomial expansion of $(3 + 6x)^n$, in the increasing powers of $6x$, to be the greatest for $x = \frac{3}{2}$, the least value of $n$ is $n_0$. If $k$ is the ratio of the coefficient of $x^6$ to the coefficient of $x^3$, then $k + n_0$ is equal to


**Answer:** 24 (± 0)

> ⚠️ The printed working has some garbled fractions in the inequality step; the final values n0 = 10 and k = 14 are consistent with the answer 24.

**Solution:**

$(3 + 6x)^n = 3^n(1 + 2x)^n$

If $T_9$ is numerically greatest term

$\therefore T_8 \le T_9 \ge T_{10}$

${}^nC_7\,3^{n-7}(6x)^7 \le {}^nC_8\,3^{n-8}(6x)^8 \ge {}^nC_9\,3^{n-9}(6x)^9$

$\Rightarrow \frac{n!}{(n - 7)!\,7!}9 \le \frac{n!}{(n - 8)!\,8!}3 \cdot (6x) \ge \frac{n!}{(n - 9)!\,9!}(6x)^2$

$\Rightarrow \frac{9}{(n - 7)(n - 8)} \le \frac{18\left(\frac{3}{2}\right)}{(n - 8)8} \ge \frac{36}{9 \cdot 8}\cdot\frac{9}{4}$

$72 \le 27(n - 7)$ and $27 \ge 9(n - 8)$

$\frac{29}{3} \le n$ and $n \le 11$

$\therefore n_0 = 10$

For $(3 + 6x)^{10}$

$T_{r+1} = {}^{10}C_r\,3^{10-r}(6x)^r$

For coeff. of $x^6$

$r = 6 \Rightarrow {}^{10}C_6\,3^4 \cdot 6^6$

For coeff. of $x^3$

$r = 3 \Rightarrow {}^{10}C_3\,3^7 \cdot 6^3$

$\therefore k = \frac{{}^{10}C_6}{{}^{10}C_3} \cdot \frac{3^4 \cdot 6^6}{3^7 \cdot 6^3} = \frac{10!\,7!\,3!}{6!\,4!\,10!} \cdot 8$

$\Rightarrow k = 14$

$\therefore k + n_0 = 24$


---

## Q24 · Sequences and Series · OK · PDF page 35

$\frac{2^3 - 1^3}{1 \times 7} + \frac{4^3 - 3^3 + 2^3 - 1^3}{2 \times 11} + \frac{6^3 - 5^3 + 4^3 - 3^3 + 2^3 - 1^3}{3 \times 15} + \ldots + \frac{30^3 - 29^3 + 28^3 - 27^3 + \ldots + 2^3 - 1^3}{15 \times 63}$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 120 (± 0)

**Solution:**

$T_n = \frac{\displaystyle\sum_{k=1}^{n}\left[(2k)^3 - (2k - 1)^3\right]}{n(4n + 3)}$

$= \frac{\displaystyle\sum_{k=1}^{n} 4k^2 + (2k - 1)^2 + 2k(2k - 1)}{n(4n + 3)}$

$= \frac{\displaystyle\sum_{k=1}^{n} (12k^2 - 6k + 1)}{n(4n + 3)}$

$= \frac{2n(2n^2 + 3n + 1) - 3n^2 - 3n + n}{n(4n + 3)}$

$= \frac{n^2(4n + 3)}{n(4n + 3)} = n$

$\therefore T_n = n$

$S_n = \displaystyle\sum_{n=1}^{15} T_n = \frac{15 \times 16}{2} = 120$


---

## Q25 · Application of Derivatives · OK · PDF page 35

A water tank has the shape of a right circular cone with axis vertical and vertex downwards. Its semi-vertical angle is $\tan^{-1}\frac{3}{4}$. Water is poured in it at a constant rate of 6 cubic meter per hour. The rate (in square meter per hour), at which the wet curved surface area of the tank is increasing, when the depth of water in the tank is 4 meters, is


**Answer:** 5 (± 0)

**Solution:**

<img src="images/jeemain-2022-07-27-s2-mat-q25/1.png" alt="a right circular cone with its vertex downwards and axis vertical, water poured in from the top at 6 cu m per hr; the semi-vertical angle is theta with tan theta = 3/4, the radius of the water surface is r and the depth of water is 4">

$v = \frac{1}{3}\pi r^2 h$ $\ldots$(i)

And $\tan\theta = \frac{3}{4} = \frac{r}{h}$ $\ldots$(ii)

i.e. if $h = 4,\ r = 3$

$v = \frac{1}{3}\pi r^2\left(\frac{4r}{3}\right)$

$\frac{dv}{dt} = \frac{4\pi}{9}3r^2\frac{dr}{dt} \Rightarrow 6 = \frac{4\pi}{3}(9)\frac{dr}{dt}$

$\Rightarrow \frac{dr}{dt} = \frac{1}{2\pi}$

Curved area $= \pi r\sqrt{r^2 + h^2}$

$= \pi r\sqrt{r^2 + \frac{16r^2}{9}} = \frac{5}{3}\pi r^2$

$\frac{dA}{dt} = \frac{10}{3}\pi r\frac{dr}{dt}$

$= \frac{10}{3}\pi \cdot 3 \cdot \frac{1}{2\pi} = 5$


---

## Q26 · Application of Derivatives · OK · PDF page 36

For the curve $C : (x^2 + y^2 - 3) + (x^2 - y^2 - 1)^5 = 0$, the value of $3y' - y^3 y''$, at the point $(\alpha, \alpha)$, $\alpha \gt 0$, on $C$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 16 (± 0)

**Solution:**

$C : (x^2 + y^2 - 3) + (x^2 - y^2 - 1)^5 = 0$ for point $(\alpha, \alpha)$.

$\alpha^2 + \alpha^2 - 3 + (\alpha^2 - \alpha^2 - 1)^5 = 0$

$\therefore \alpha = \sqrt{2}$.

On differentiating $(x^2 + y^2 - 3) + (x^2 - y^2 - 1)^5 = 0$ we get

$x + yy' + 5(x^2 - y^2 - 1)^4(x - yy') = 0$ $\ldots$(i)

When $x = y = \sqrt{2}$ then $y' = \frac{3}{2}$

Again on differentiating eq. (i) we get :

$1 + (y')^2 + yy'' + 20(x^2 - y^2 - 1)(2x - 2yy')(x - y'y) + 5(x^2 - y^2 - 1)^4(1 - y'^2 - yy'') = 0$

For $x = y = \sqrt{2}$ and $y' = \frac{3}{2}$ we get $y'' = -\frac{23}{4\sqrt{2}}$

$\therefore 3y' - y^3 y'' = 3 \cdot \frac{3}{2} - (\sqrt{2})^3 \cdot \left(-\frac{23}{4\sqrt{2}}\right) = 16$


---

## Q27 · Integrals · OK · PDF page 36

Let $f(x) = \min\{[x - 1], [x - 2], \ldots, [x - 10]\}$ where $[t]$ denotes the greatest integer $\le t$. Then $\displaystyle\int_0^{10} f(x)\,dx + \int_0^{10} (f(x))^2\,dx + \int_0^{10} |f(x)|\,dx$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 385 (± 0)

**Solution:**

$\because f(x) = \min\{[x - 1], [x - 2], \ldots, [x - 10]\} = [x - 10]$

Also $|f(x)| = \begin{cases} -f(x), & \text{if } x \le 10 \\ f(x), & \text{if } x \ge 10 \end{cases}$

$\therefore \displaystyle\int_0^{10} f(x)\,dx + \int_0^{10} (f(x))^2\,dx + \int_0^{10} (-f(x))\,dx$

$= \displaystyle\int_0^{10} (f(x))^2\,dx$

$= 10^2 + 9^2 + 8^2 + \ldots + 1^2$

$= \frac{10 \times 11 \times 21}{6} = 385$


---

## Q28 · Differential Equations · OK · PDF page 37

Let $f$ be a differential function satisfying $f(x) = \frac{2}{\sqrt{3}}\displaystyle\int_0^{\sqrt{3}} f\left(\frac{\lambda^2 x}{3}\right)d\lambda$, $x \gt 0$ and $f(1) = \sqrt{3}$. If $y = f(x)$ passes through the point $(\alpha, 6)$, then $\alpha$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 12 (± 0)

**Solution:**

$f(x) = \frac{2}{\sqrt{3}}\displaystyle\int_0^{\sqrt{3}} f\left(\frac{\lambda^2 x}{3}\right)d\lambda,\ x \gt 0$ $\ldots$(i)

On differentiating both sides w.r.t., $x$, we get

$f'(x) = \frac{2}{\sqrt{3}}\displaystyle\int_0^{\sqrt{3}} \frac{\lambda^2}{3}f'\left(\frac{\lambda^2 x}{3}\right)d\lambda$

$f'(x) = \frac{1}{\sqrt{3}}\displaystyle\int_0^{\sqrt{3}} \lambda \cdot \frac{2\lambda}{3}f'\left(\frac{\lambda^2 x}{3}\right)d\lambda$

$\therefore \sqrt{3}f'(x) = \left[\frac{\lambda}{x}\cdot f\left(\frac{\lambda^2 x}{3}\right)\right]_0^{\sqrt{3}} - \displaystyle\int_0^{\sqrt{3}} \frac{1}{x}f\left(\frac{\lambda^2 x}{3}\right)dx$

$\sqrt{3}x\,f'(x) = \sqrt{3}f(x) - \frac{\sqrt{3}}{2}f(x)$

$xf'(x) = \frac{f(x)}{2}$

On integrating we get : $\ln y = \frac{1}{2}\ln x + \ln c$

$\because f(1) = \sqrt{3}$ then $c = \sqrt{3}$

$\therefore (\alpha, 6)$ lies on

$\therefore y = \sqrt{3x}$

$\therefore 6 = \sqrt{3\alpha} \Rightarrow \alpha = 12$.


---

## Q29 · Conic Sections · OK · PDF page 37

A common tangent $T$ to the curves $C_1 : \frac{x^2}{4} + \frac{y^2}{9} = 1$ and $C_2 : \frac{x^2}{42} - \frac{y^2}{143} = 1$ does not pass through the fourth quadrant. If $T$ touches $C_1$ at $(x_1, y_1)$ and $C_2$ at $(x_2, y_2)$, then $|2x_1 + x_2|$ is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 20 (± 0)

**Solution:**

Equation of tangent to ellipse $\frac{x^2}{4} + \frac{y^2}{9} = 1$ and given slope $m$ is : $y = mx + \sqrt{4m^2 + 9}$ $\ldots$(i)

For slope $m$ equation of tangent to hyperbola is : $y = mx + \sqrt{42m^2 - 143}$ $\ldots$(ii)

Tangents from (i) and (ii) are identical then

$4m^2 + 9 = 42m^2 - 143$

$\therefore m = \pm 2$ (+2 is not acceptable)

$\therefore m = -2$.

Hence $x_1 = \frac{8}{5}$ and $x_2 = \frac{84}{5}$

$\therefore |2x_1 + x_2| = \left|\frac{16}{5} + \frac{84}{5}\right| = 20$


---

## Q30 · Vector Algebra · NEEDS_REVIEW · PDF page 38

Let $\vec{a}, \vec{b}, \vec{c}$ be three non-coplanar vectors such that $\vec{a} \times \vec{b} = 4\vec{c}$, $\vec{b} \times \vec{c} = 9\vec{a}$ and $\vec{c} \times \vec{a} = \alpha\vec{b}$, $\alpha \gt 0$. If $|\vec{a}| + |\vec{b}| + |\vec{c}| = \frac{1}{36}$ then $\alpha$ is equal \_\_\_\_\_\_\_\_ .


**Answer:** 0 (± 0)

> ⚠️ The source's own working ends with $\sqrt{\alpha} = -43/36$, which is impossible for $\alpha \gt 0$, yet its printed answer is [00]. Kept as 0; the question has no valid answer (it was likely a dropped or bonus question).

**Solution:**

Given $\vec{a} \times \vec{b} = 4 \cdot \vec{c}$ $\ldots$(i)

$\vec{b} \times \vec{c} = 9 \cdot \vec{a}$ $\ldots$(ii)

$\vec{c} \times \vec{a} = \alpha \cdot \vec{b}$ $\ldots$(iii)

Taking dot products with $\vec{c}, \vec{a}, \vec{b}$ we get

$\vec{a} \cdot \vec{b} = \vec{b} \cdot \vec{c} = \vec{c} \cdot \vec{a} = 0$

Hence (i) $\Rightarrow |\vec{a}| \cdot |\vec{b}| = 4 \cdot |\vec{c}|$ $\ldots$(iv)

(ii) $\Rightarrow |\vec{b}| \cdot |\vec{c}| = 9 \cdot |\vec{a}|$ $\ldots$(v)

(iii) $\Rightarrow |\vec{c}| \cdot |\vec{a}| = \alpha \cdot |\vec{b}|$ $\ldots$(vi)

Multiplying (iv), (v) and (vi)

$\Rightarrow |\vec{a}| \cdot |\vec{b}| \cdot |\vec{c}| = 36\alpha$ $\ldots$(vii)

Dividing (vii) by (iv) $\Rightarrow |\vec{c}|^2 = 9\alpha \Rightarrow |\vec{c}| = 3\sqrt{\alpha}$ $\ldots$(viii)

Dividing (vii) by (v) $\Rightarrow |\vec{a}|^2 = 4\alpha \Rightarrow |\vec{a}| = 2\sqrt{\alpha}$

Dividing (viii) by (vi) $\Rightarrow |\vec{b}|^2 = 36 \Rightarrow |\vec{b}| = 6$

Now, as given, $3\sqrt{\alpha} + 2\sqrt{\alpha} + 6 = \frac{1}{36} \Rightarrow \sqrt{\alpha} = \frac{-43}{36}$
