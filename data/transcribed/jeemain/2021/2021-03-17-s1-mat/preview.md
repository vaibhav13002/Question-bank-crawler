# 17 Mar 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-03-17-s1/resonance_Mathematics.pdf`


---

## Q1 · Permutations and Combinations · OK · PDF page 2

Team 'A' consists of 7 boys and n girls. Team 'B' has 4 boys and 6 girls. If a total of 52 single matches can be arranged between these two teams when a boy plays against a boy and a girl plays against a girl, then n is equal to :

- **(A)** 6
- **(B)** 5
- **(C)** 2
- **(D)** 4 ✅

**Answer:** D

**Solution:**

Total matches between boys of both teams $= {}^7C_1 \cdot {}^4C_1 = 28$

Total matches between girls of both teams $= {}^nC_1 \cdot {}^6C_1 = 6n$

$\because 28 + 6n = 52$

$\Rightarrow n = 4$


---

## Q2 · Inverse Trigonometric Functions · OK · PDF page 2

If $\cot^{-1}(\alpha) = \cot^{-1}2 + \cot^{-1}8 + \cot^{-1}18 + \cot^{-1}32 + \ldots$ upto 100 terms, then $\alpha$ is:

- **(A)** 1.01 ✅
- **(B)** 1.00
- **(C)** 1.02
- **(D)** 1.03

**Answer:** A

**Solution:**

$T_n = \cot^{-1}(2n^2) = \tan^{-1}\left(\frac{1}{2n^2}\right) = \tan^{-1}\left(\frac{2}{4n^2}\right)$

$T_n = \tan^{-1}\left(\frac{(2n+1) - (2n-1)}{1 + (2n+1)(2n-1)}\right)$

$T_n = \tan^{-1}(2n+1) - \tan^{-1}(2n-1)$

$T_1 = \tan^{-1}(3) - \tan^{-1}(1)$

$T_2 = \tan^{-1}(5) - \tan^{-1}(3)$

$T_3 = \tan^{-1}(7) - \tan^{-1}(5)$

$\vdots$

$T_{100} = \tan^{-1}(201) - \tan^{-1}(199)$

$T_1 + T_2 + \ldots + T_{100} = \tan^{-1}(201) - \tan^{-1}(1) = \tan^{-1}\left(\frac{200}{202}\right) = \cot^{-1}\left(\frac{202}{200}\right) = \cot^{-1}\alpha$

$\alpha = 1.01$


---

## Q3 · Sequences and Series · OK · PDF page 2

The value of $4 + \cfrac{1}{5 + \cfrac{1}{4 + \cfrac{1}{5 + \cfrac{1}{4 + \ldots\infty}}}}$ is :

- **(A)** $2 + \frac{4}{\sqrt{5}}\sqrt{30}$
- **(B)** $2 + \frac{2}{5}\sqrt{30}$ ✅
- **(C)** $5 + \frac{2}{5}\sqrt{30}$
- **(D)** $4 + \frac{4}{\sqrt{5}}\sqrt{30}$

**Answer:** B

**Solution:**

Let $4 + \cfrac{1}{5 + \cfrac{1}{4 + \cfrac{1}{5 + \ldots\infty}}} = y$

$y = 4 + \cfrac{1}{5 + \cfrac{1}{y}} \Rightarrow y = 4 + \frac{y}{1 + 5y} \Rightarrow y = \frac{4 + 21y}{1 + 5y}$

$\Rightarrow y + 5y^2 = 4 + 21y \Rightarrow 5y^2 - 20y - 4 = 0$

$\Rightarrow y = \frac{20 \pm \sqrt{400 + 80}}{10}$

$\Rightarrow y = \frac{20 + 4\sqrt{30}}{10},\ y = \frac{20 - 4\sqrt{30}}{10}$ (rejected because y cannot be negative)

$\therefore y = \frac{20 + 4\sqrt{30}}{10} = 2 + \frac{2\sqrt{30}}{5}$


---

## Q4 · Sets · OK · PDF page 3

If the Boolean expression $(p \Rightarrow q) \Leftrightarrow (q * (\sim p))$ is a tautology, then the Boolean expression $p * (\sim q)$ is equivalent to :

- **(A)** $\sim q \Rightarrow p$
- **(B)** $p \Rightarrow \sim q$
- **(C)** $p \Rightarrow q$
- **(D)** $q \Rightarrow p$ ✅

**Answer:** D

**Solution:**

$p \to q \equiv {\sim}p \vee q$

So $* \equiv \vee$

Thus $p * (\sim q) \equiv p \vee (\sim q)$

$\equiv q \to p$


---

## Q5 · Straight Lines · OK · PDF page 3

In a triangle PQR, the co-ordinates of the points P and Q are $(-2, 4)$ and $(4, -2)$ respectively. If the equation of the perpendicular bisector of PR is $2x - y + 2 = 0$, then the centre of the circumcircle of the $\triangle PQR$ is:

- **(A)** $(1, 4)$
- **(B)** $(0, 2)$
- **(C)** $(-2, -2)$ ✅
- **(D)** $(-1, 0)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-03-17-s1-mat-q5/1.png" alt="Triangle PQR with P(-2, 4) at the top, Q(4, -2) at the bottom left and R at the bottom right. The perpendicular bisector of PQ (dashed, through M, the midpoint of PQ) and the perpendicular bisector of PR (dashed, through N, the midpoint of PR) meet at the circumcentre C inside the triangle.">

Equation of line CN, $2x - y + 2 = 0$ .....(1)

Mid point of PQ $= M(1, 1)$

Slope of PQ $= \frac{4 + 2}{-2 - 4} = -1$

Slope of CM $= 1$ (perpendicular to PQ)

Equation of CM, $y - 1 = 1(x - 1)$

$y = x$ .....(2)

Intersection point of line CM and CN is circumcentre C.

By solving equation (1) and (2)

$C(-2, -2)$


---

## Q6 · Conic Sections · OK · PDF page 4

The line $2x - y + 1 = 0$ is a tangent to the circle at the point $(2, 5)$ and the centre of the circle lies on $x - 2y = 4$. Then, the radius of the circle is :

- **(A)** $5\sqrt{3}$
- **(B)** $5\sqrt{4}$
- **(C)** $4\sqrt{5}$
- **(D)** $3\sqrt{5}$ ✅

**Answer:** D

**Solution:**

Centre lies in the line $x - 2y - 4 = 0$. Let centre be $\left(h, \frac{h - 4}{2}\right)$

<img src="images/jeemain-2021-03-17-s1-mat-q6/1.png" alt="A circle with centre O at (h, (h-4)/2). The tangent line 2x - y + 1 = 0 touches the circle at the point A(2, 5) at the top, and OA is drawn as a vertical segment from A down to O.">

Slope of OA $(m_{OA}) = \frac{5 - \left(\frac{h - 4}{2}\right)}{2 - h} = -\frac{1}{2}$

$\Rightarrow \frac{10 - h + 4}{4 - 2h} = -\frac{1}{2}$

$\Rightarrow \frac{14 - h}{4 - 2h} = -\frac{1}{2}$

$\Rightarrow h = 8$

$\therefore$ Centre $O = (8, 2)$

$\therefore$ Radius $= \sqrt{(8 - 2)^2 + (2 - 5)^2} = 3\sqrt{5}$


---

## Q7 · Differential Equations · OK · PDF page 4

Which of the following is true for $y(x)$ that satisfies the differential equation $\frac{dy}{dx} = xy - 1 + x - y;\ y(0) = 0$:

- **(A)** $y(1) = e^{\frac{1}{2}} - e^{-\frac{1}{2}}$
- **(B)** $y(1) = 1$
- **(C)** $y(1) = e^{-\frac{1}{2}} - 1$ ✅
- **(D)** $y(1) = e^{\frac{1}{2}} - 1$

**Answer:** C

**Solution:**

$\Rightarrow \frac{dy}{dx} = (x - 1)(y + 1)$

$\Rightarrow \frac{dy}{y + 1} = (x - 1)dx$

Integrating both side

$\Rightarrow \ln(y + 1) = \frac{x^2}{2} - x + c$

passes through origin $(0, 0)$

$\Rightarrow c = 0$

$\Rightarrow \ln(y + 1) = \frac{x^2}{2} - x$

so, $y(1)$ is

$\Rightarrow \ln(y + 1) = -\frac{1}{2} \Rightarrow y = e^{-\frac{1}{2}} - 1$


---

## Q8 · Complex Numbers and Quadratic Equations · OK · PDF page 5

The area of the triangle with vertices $A(z), B(iz)$ and $C(z + iz)$ is :

- **(A)** $\frac{1}{2}|z + iz|^2$
- **(B)** $\frac{1}{2}$
- **(C)** 1
- **(D)** $\frac{1}{2}|z|^2$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2021-03-17-s1-mat-q8/1.png" alt="Argand diagram with axes Im and Re meeting at O. Point P(z) is in the first quadrant, Q(iz) is in the second quadrant, and R(z + iz) is above them on the far side of the imaginary axis. OP and OQ both have length |z| and are perpendicular; PR and QR (dotted) complete the square OPRQ, with PR and QR of length |iz| = |z|.">

Required area $=$ area of $\triangle OPQ$

$= \frac{1}{2}(OP)(OQ) = \frac{1}{2}|z||iz|$

$= \frac{|z^2|}{2}$


---

## Q9 · Relations and Functions · OK · PDF page 5

The inverse of $y = 5^{\log x}$ is :

- **(A)** $x = 5^{\frac{1}{\log y}}$
- **(B)** $x = 5^{\log y}$
- **(C)** $x = y^{\frac{1}{\log 5}}$ ✅
- **(D)** $x = y^{\log 5}$

**Answer:** C

**Solution:**

$y = 5^{\log x}$

$y = x^{\log 5}$

$y^{\frac{1}{\log 5}} = x$


---

## Q10 · Determinants · OK · PDF page 6

The system of equations $kx + y + z = 1,\ x + ky + z = k$ and $x + y + zk = k^2$ has no solution if k is equals to :

- **(A)** 1
- **(B)** -2 ✅
- **(C)** -1
- **(D)** 0

**Answer:** B

**Solution:**

$\Delta = \begin{vmatrix} k & 1 & 1 \\ 1 & k & 1 \\ 1 & 1 & k \end{vmatrix}$

After expansion

$\Delta = (k - 1)^2(k + 2) = 0$

$\Rightarrow k = 1, -2$

But, $k = 1$, three planes are identical

So, $k = -2$


---

## Q11 · Probability · OK · PDF page 6

Two dices are rolled. If both dices have six faces numbered 1, 2, 3, 5, 7 and 11, then the probability that the sum of the numbers on the top faces is less than or equal to 8 is :

- **(A)** $\frac{5}{12}$
- **(B)** $\frac{4}{9}$
- **(C)** $\frac{17}{36}$ ✅
- **(D)** $\frac{1}{2}$

**Answer:** C

**Solution:**

$n(S) = 36$

$A = \text{sum} \le 8$

$= \{(1, 1), (1, 2), (1, 3), (1, 5), (1, 7), (2, 1), (2, 2), (2, 3), (2, 5), (3, 1), (3, 2), (3, 3), (3, 5), (5, 1), (5, 2), (5, 3), (7, 1)\}$

$\therefore n(A) = 17$

$p(A) = \frac{17}{36}$


---

## Q12 · Conic Sections · OK · PDF page 6

Choose the incorrect statement about the two circles whose equations are given below

$x^2 + y^2 - 10x - 10y + 41 = 0$ and $x^2 + y^2 - 16x - 10y + 80 = 0$

- **(A)** Circles have two intersection points.
- **(B)** Both circles pass through the Centre of each other.
- **(C)** Both circles' centres lie inside region of one another. ✅
- **(D)** Distance between two centres is the average of radii of both the circles.

**Answer:** C

**Solution:**

<img src="images/jeemain-2021-03-17-s1-mat-q12/1.png" alt="Two circles of equal radius 3 with centres (5, 5) and (8, 5), 3 apart. Each circle passes through the centre of the other, and they intersect at two points.">

$x^2 + y^2 - 10x - 10y + 41 = 0$

$C_1 = (5, 5)$ and $r_1 = 3$

$x^2 + y^2 - 16x - 10y + 80 = 0$

$C_2 = (8, 5)$ and $r_2 = 3$

$C_1C_2 = 3 = r_1 = r_2$


---

## Q13 · Three Dimensional Geometry · OK · PDF page 7

The equation of the plane which contains the y-axis and passes through the point $(1, 2, 3)$ is :

- **(A)** $x + 3z = 0$
- **(B)** $3x + z = 6$
- **(C)** $3x - z = 0$ ✅
- **(D)** $x + 3z = 10$

**Answer:** C

**Solution:**

Let plane be $x + \lambda z = 0$ ....... (i)

passes through $(1, 2, 3)$

$1 + 3\lambda = 0$

$\Rightarrow \lambda = -\frac{1}{3}$ putting in Equation (i)

$3x - z = 0$


---

## Q14 · Inverse Trigonometric Functions · OK · PDF page 7

The sum of possible values of x for $\tan^{-1}(x + 1) + \cot^{-1}\left(\frac{1}{x - 1}\right) = \tan^{-1}\left(\frac{8}{31}\right)$ is:

- **(A)** $-\frac{31}{4}$
- **(B)** $-\frac{32}{4}$ ✅
- **(C)** $-\frac{33}{4}$
- **(D)** $-\frac{30}{4}$

**Answer:** B

**Solution:**

Let $\tan^{-1}(x + 1) = A,\quad \tan^{-1}\frac{1}{x - 1} = B$

$A + \frac{\pi}{2} - B = \tan^{-1}\frac{8}{31}$

$\tan(A - B) = \tan\left(\tan^{-1}\frac{8}{31} - \frac{\pi}{2}\right) = -\frac{31}{8}$

$\frac{x + 1 - \frac{1}{x - 1}}{1 + \frac{x + 1}{x - 1}} = \frac{-31}{8}$

$4x^2 + 31x - 8 = 0$

$x = -8,\ \frac{1}{4}$

If $x = \frac{1}{4}$

$\tan^{-1}(x + 1) \in \left(0, \frac{\pi}{2}\right)$ \& $\cot^{-1}\left(\frac{1}{x - 1}\right) \in \left(\frac{\pi}{2}, \pi\right)$

LHS $\gt \frac{\pi}{2}$ \& RHS $\lt \frac{\pi}{2}$

Not possible

Hence $x = -8$


---

## Q15 · Vector Algebra · OK · PDF page 8

Let $\vec{a} = 2\hat{i} - 3\hat{j} + 4\hat{k}$ and $\vec{b} = 7\hat{i} + \hat{j} - 6\hat{k}$. If $\vec{r} \times \vec{a} = \vec{r} \times \vec{b},\ \vec{r} \cdot (\hat{i} + 2\hat{j} + \hat{k}) = -3$, then $\vec{r} \cdot (2\hat{i} - 3\hat{j} + \hat{k})$ is equal to:

- **(A)** 12 ✅
- **(B)** 13
- **(C)** 10
- **(D)** 8

**Answer:** A

**Solution:**

$\vec{r} \times \vec{a} - \vec{r} \times \vec{b} = 0$

$\Rightarrow \vec{r} \times (\vec{a} - \vec{b}) = 0$

$\Rightarrow \vec{r} = \lambda(\vec{a} - \vec{b})$

$\Rightarrow \vec{r} = \lambda(-5\hat{i} - 4\hat{j} + 10\hat{k})$

Also $\vec{r} \cdot (\hat{i} + 2\hat{j} + \hat{k}) = -3$

$\Rightarrow \lambda(-5 - 8 + 10) = -3$

$\Rightarrow \lambda = 1$

Now $\vec{r} = -5\hat{i} - 4\hat{j} + 10\hat{k}$

$= \vec{r} \cdot (2\hat{i} - 3\hat{j} + \hat{k})$

$= -10 + 12 + 10 = 12$


---

## Q16 · Matrices · OK · PDF page 8

If $A = \begin{pmatrix} 0 & \sin\alpha \\ \sin\alpha & 0 \end{pmatrix}$ and $\det\left(A^2 - \frac{1}{2}I\right) = 0$, then a possible value of $\alpha$ is:

- **(A)** $\frac{\pi}{4}$ ✅
- **(B)** $\frac{\pi}{6}$
- **(C)** $\frac{\pi}{3}$
- **(D)** $\frac{\pi}{2}$

**Answer:** A

**Solution:**

$A = \begin{bmatrix} 0 & \sin\alpha \\ \sin\alpha & 0 \end{bmatrix}$

$A^2 = \begin{bmatrix} 0 & \sin\alpha \\ \sin\alpha & 0 \end{bmatrix}\begin{bmatrix} 0 & \sin\alpha \\ \sin\alpha & 0 \end{bmatrix}$

$A^2 = \begin{bmatrix} \sin^2\alpha & 0 \\ 0 & \sin^2\alpha \end{bmatrix}$

$A^2 - \frac{I}{2} = \begin{bmatrix} \sin^2\alpha - \frac{1}{2} & 0 \\ 0 & \sin^2\alpha - \frac{1}{2} \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$

$\Rightarrow \sin^2\alpha - \frac{1}{2} = 0$

$\Rightarrow \sin\alpha = \frac{1}{\sqrt{2}}$

$\alpha = \frac{\pi}{4}$


---

## Q17 · Binomial Theorem · OK · PDF page 9

If the fourth term in the expansion of $(x + x^{\log_2 x})^7$ is 4480, then the value of x where $x \in N$ is equal to :

- **(A)** 1
- **(B)** 2 ✅
- **(C)** 4
- **(D)** 3

**Answer:** B

> ⚠️ The question prints 'the fourth term is the expansion of'; read as 'in the expansion of'.

**Solution:**

$T_{r+1} = {}^7C_r \cdot x^{7-r} \cdot \left(x^{\log_2 x}\right)^r$

$T_4 = {}^7C_3 \cdot x^4 \cdot \left(x^{\log_2 x}\right)^3 = 4480$

$\Rightarrow 35\,x^4 \cdot x^{3\log_2 x} = 4480$

$\Rightarrow x^4 \cdot x^{3\log_2 x} = 128$

$\Rightarrow x^4 \cdot x^{3\log_2 x} = 2^4 \cdot 2^3$

$\Rightarrow x = 2$


---

## Q18 · Integrals · OK · PDF page 9

Which of the following statements is incorrect for the function $g(\alpha)$ for $\alpha \in R$ such that

$g(\alpha) = \int_{\pi/6}^{\pi/3}\frac{\sin^{\alpha}x}{\cos^{\alpha}x + \sin^{\alpha}x}dx$

- **(A)** $g(\alpha)$ is a strictly decreasing function ✅
- **(B)** $g(\alpha)$ has an inflection point at $\alpha = -\frac{1}{2}$ ✅
- **(C)** $g(\alpha)$ is a strictly increasing function ✅
- **(D)** $g(\alpha)$ is an even function

**Answer:** A, B, C

> ⚠️ The source's answer is '(1 or 2 or 3)': g is a constant (pi/12), so options 1, 2 and 3 are all incorrect statements and all three are accepted.

**Solution:**

$g(\alpha) = \int_{\pi/6}^{\pi/3}\frac{(\sin x)^{\alpha}}{(\sin x)^{\alpha} + (\cos x)^{\alpha}}dx$ ....(1)

Applying $g(x) = g(a + b - x)$

$g(\alpha) = \int_{\pi/6}^{\pi/3}\frac{(\cos x)^{\alpha}}{(\cos x)^{\alpha} + (\sin x)^{\alpha}}dx$ .....(2)

Adding (1) & (2)

$2g(\alpha) = \int_{\pi/6}^{\pi/3}1\,dx$

$g(\alpha) = \frac{\pi}{12}$


---

## Q19 · Limits and Derivatives · OK · PDF page 10

The value of $\lim_{x \to 0^+}\frac{\cos^{-1}\left(x - [x]^2\right)\sin^{-1}\left(x - [x]^2\right)}{x - x^3}$, where $[x]$ denotes the greatest integer $\le x$ is :

- **(A)** $\frac{\pi}{4}$
- **(B)** $\frac{\pi}{2}$ ✅
- **(C)** $\pi$
- **(D)** 0

**Answer:** B

**Solution:**

$\lim_{x \to 0^+}\frac{\sin^{-1}(x - [x]^2)\cos^{-1}(x - [x]^2)}{x - x^3}$

$= \lim_{x \to 0^+}\frac{\sin^{-1}(x) \cdot \cos^{-1}(x)}{x(1 - x^2)}$

$= \lim_{x \to 0^+}\left(\frac{\sin^{-1}x}{x}\right)\frac{\cos^{-1}x}{(1 - x^2)} = 1 \cdot \frac{(\cos^{-1}0)}{1 - 0} = \frac{\pi}{2}$


---

## Q20 · Sets · OK · PDF page 10

In a school, there are three types of games to be played. Some of the students play two types of games but none play all the three games. Which Venn diagrams can justify the above statement?

<img src="images/jeemain-2021-03-17-s1-mat-q20/1.png" alt="Three Venn diagrams labelled P, Q and R. Each shows three overlapping circles with a region common to all three: in P two overlapping circles lie inside a larger circle, in Q and R a large circle overlaps two smaller circles in different arrangements.">

- **(A)** P and Q
- **(B)** P and R
- **(C)** Q and R
- **(D)** None of these ✅

**Answer:** D

**Solution:**

$A \cap B \cap C$ is visible in all three Venn diagram


---

## Q21 · Application of Derivatives · OK · PDF page 11

The maximum value of z in the following equation $z = 6xy + y^2$, where $3x + 4y \le 100$ and $4x + 3y \le 75$ for $x \ge 0$ and $y \ge 0$ is ......................


**Answer:** 904 (± 0)

> ⚠️ The PDF prints the numerical-section questions as 1 to 10 (a restart of numbering); they are numbered 21 to 30 here, after the 20 multiple-choice questions.

**Solution:**

<img src="images/jeemain-2021-03-17-s1-mat-q21/1.png" alt="Feasible region in the first quadrant bounded by the axes and the two lines 3x + 4y = 100 and 4x + 3y = 75, shaded near the origin. Marked points: (0, 25), (0, 0), (75/4, 0) and (100/3, 0).">

$x = \frac{75 - 3y}{4}$

$z = 6\left(\frac{75 - 3y}{4}\right)y + y^2$

$= \frac{1}{2}\left(225y - 7y^2\right)$

$= z_{max} = \frac{(225)^2}{2 \times 4 \times 7} = 904.01$ nearest integer $= 904$


---

## Q22 · Conic Sections · OK · PDF page 11

The minimum distance between any two points $P_1$ and $P_2$ while considering point $P_1$ on one circle and point $P_2$ on the other circle for the given circle' equations.

$x^2 + y^2 - 10x - 10y + 41 = 0$

$x^2 + y^2 - 24x - 10y + 160 = 0$ is .............


**Answer:** 1 (± 0)

> ⚠️ The question prints the first circle's equation as 'x^2 + x^2 - 10x - 10y + 41 = 0' in its English text; read as x^2 + y^2 (as in the Hindi text and the solution). The PDF prints this question's number as 2 (numbering restarts in the numerical section); numbered 22 here.

**Solution:**

Let $C_1 \equiv x^2 + y^2 - 10x - 10y + 41 = 0$

$\therefore$ Centre $(C_1) = (5, 5)$ and Radius $(r_1) = 3$

Let $C_2 \equiv x^2 + y^2 - 24x - 10y + 160 = 0$

$\therefore$ Centre $(C_2) = (12, 5)$ and Radius $(r_2) = 3$

$C_1C_2 = \sqrt{49 + 10} = 7$

$\sqrt{49 + 0} = 7$

$r_1 + r_2 = 6 \Rightarrow C_1C_2 \gt r_1 + r_2$ means circle are completely apart from each other

<img src="images/jeemain-2021-03-17-s1-mat-q22/1.png" alt="Two separate circles with centres C1 and C2 on a common horizontal line. The line meets the first circle at P and the second circle at Q, the two nearest points on the circles, with a gap between them.">

Minimum distance between circle $= C_1C_2 - (r_1 + r_2) = 7 - 6 = 1$


---

## Q23 · Three Dimensional Geometry · OK · PDF page 12

If the equation of the plane passing through the line of intersection of the planes $2x - 7y + 4z - 3 = 0$, $3x - 5y + 4z + 11 = 0$ and the point $(-2, 1, 3)$ is $ax + by + cz - 7 = 0$, then the value of $2a + b + c - 7$ is .......


**Answer:** 4 (± 0)

> ⚠️ The PDF prints this question's number as 3 (numbering restarts in the numerical section); numbered 23 here. The question prints 'the plan' for 'the plane'; corrected.

**Solution:**

Equation of required plane

$2x - 7y + 4z - 3 + \lambda(3x - 5y + 4z + 11) = 0$ ......(i)

passes through $(-2, 1, 3)$

$-4 - 7 + 12 - 3 + \lambda(-6 - 5 + 12 + 11) = 0 \Rightarrow \lambda = \frac{1}{6}$ putting in equation (i)

$12x - 42y + 24z - 18 + (3x - 5y + 4z + 11) = 0$

$15x - 47y + 28z - 7 = 0$

$a = 15,\ b = -47,\ c = 28$

$2a + b + c - 7 = 4$


---

## Q24 · Limits and Derivatives · OK · PDF page 12

If the function $f(x) = \frac{\cos(\sin x) - \cos x}{x^4}$ is continuous at each point in its domain and $f(0) = \frac{1}{k}$, then k is ......


**Answer:** 6 (± 0)

> ⚠️ The PDF prints this question's number as 4 (numbering restarts in the numerical section); numbered 24 here.

**Solution:**

$f(0) = \lim_{x \to 0}\frac{\cos(\sin x) - \cos x}{x^4}$

$= \lim_{x \to 0}\frac{2\sin\left(\frac{\sin x + x}{2}\right)\sin\left(\frac{x - \sin x}{2}\right)}{x^4}$

$= \lim_{x \to 0} 2\,\frac{\sin\left(\frac{\sin x + x}{2}\right)}{\left(\frac{\sin x + x}{2}\right)} \cdot \left(\frac{\frac{\sin x + x}{2}}{x}\right) \cdot \frac{\sin\left(\frac{x - \sin x}{2}\right)}{\left(\frac{x - \sin x}{2}\right)} \cdot \frac{x - \sin x}{2x^3}$

$= 2 \cdot 1 \cdot \frac{(1 + 1)}{2} \cdot 1 \cdot \lim_{x \to 0}\frac{x - \left(x - \frac{x^3}{3!} + \ldots\right)}{2x^3}$

$= 2 \cdot \frac{1}{12} = \frac{1}{6} = \frac{1}{k} \Rightarrow k = 6$


---

## Q25 · Vector Algebra · OK · PDF page 13

If $\vec{a} = \alpha\hat{i} + \beta\hat{j} + 3\hat{k}$, $\vec{b} = -\beta\hat{i} - \alpha\hat{j} - \hat{k}$ and $\vec{c} = \hat{i} - 2\hat{j} - \hat{k}$ such that $\vec{a} \cdot \vec{b} = 1$ and $\vec{b} \cdot \vec{c} = -3$, then $\frac{1}{3}\left((\vec{a} \times \vec{b}) \cdot \vec{c}\right)$ is equal to ......


**Answer:** 2 (± 0)

> ⚠️ The PDF prints this question's number as 5 (numbering restarts in the numerical section); numbered 25 here.

**Solution:**

$\vec{a} \cdot \vec{b} = 1 \Rightarrow -\alpha\beta - \alpha\beta - 3 = 1$

$\Rightarrow -2\alpha\beta = 4$

$\Rightarrow \alpha\beta = -2$ .....(i)

$\vec{b} \cdot \vec{c} = -3$

$\Rightarrow -\beta + 2\alpha + 1 = -3$

$\beta - 2\alpha = 4$ ...... (ii)

Solving (i) and (ii) $\alpha = -1,\ \beta = 2$

$\frac{1}{3}[\vec{a}\,\vec{b}\,\vec{c}] = \frac{1}{3}\begin{vmatrix} \alpha & \beta & 3 \\ -\beta & -\alpha & -1 \\ 1 & -2 & -1 \end{vmatrix}$

$= \frac{1}{3}\begin{vmatrix} -1 & 2 & 3 \\ -2 & 1 & -1 \\ 1 & -2 & -1 \end{vmatrix}$

$= 2$


---

## Q26 · Binomial Theorem · OK · PDF page 13

If $(2021)^{3762}$ is divided by 17, then the remainder is ..........


**Answer:** 4 (± 0)

> ⚠️ The PDF prints this question's number as 6 (numbering restarts in the numerical section); numbered 26 here.

**Solution:**

$2021 = 17m - 2,\ m \in I$

$(2021)^{3762} = 17\lambda + 2^{3762}$

$= 17\lambda + 2^{4 \times 940 + 2}$

$= 17\lambda + (16)^{940} \cdot 4$

$= 17\lambda + 4(17 - 1)^{940}$

$= 17\lambda + 17\mu + 4$

Remainder = 4


---

## Q27 · Probability · OK · PDF page 13

Let there be three independent events $E_1, E_2$ and $E_3$. The probability that only $E_1$ occurs is $\alpha$, only $E_2$ occurs is $\beta$ and only $E_3$ occurs is $\gamma$. Let 'p' denote the probability of none of events occurs that satisfies the equations $(\alpha - 2\beta)p = \alpha\beta$ and $(\beta - 3\gamma)p = 2\beta\gamma$. All the given probabilities are assumed to lie in the interval (0, 1).

Then, $\frac{\text{Probability of occurrence of } E_1}{\text{Probability of occurrence of } E_3}$ is equal to ................


**Answer:** 6 (± 0)

> ⚠️ The PDF prints this question's number as 7 (numbering restarts in the numerical section); numbered 27 here.

**Solution:**

Let x, y, z be probability of $E_1, E_2, E_3$ respectively

$\Rightarrow x(1 - y)(1 - z) = \alpha \qquad \Rightarrow y(1 - x)(1 - z) = \beta$

$\Rightarrow z(1 - x)(1 - y) = \gamma \qquad \Rightarrow (1 - x)(1 - y)(1 - z) = p$

Putting in the given relation we get $x = 2y$ and $y = 3z \Rightarrow x = 6z \Rightarrow \frac{x}{z} = 6$


---

## Q28 · Integrals · OK · PDF page 14

If $[\,.\,]$ represents the greatest integer function, then the value of $\left|\int_0^{\sqrt{\pi/2}}\left([x^2] - \cos x\right)dx\right|$ is ........


**Answer:** 1 (± 0)

> ⚠️ The PDF prints this question's number as 8 (numbering restarts in the numerical section); numbered 28 here.

**Solution:**

$\left|\int_0^1[0 - \cos x]dx + \int_1^{\sqrt{\pi/2}}[1 - \cos x]dx\right|$

$\left|\int_0^1(-1)dx + \sqrt{\frac{\pi}{2}} - 1 - \sqrt{\frac{\pi}{2}} + 1\right| = 1$


---

## Q29 · Determinants · OK · PDF page 14

If $A = \begin{bmatrix} 2 & 3 \\ 0 & -1 \end{bmatrix}$, then the value of $\det(A^4) + \det\left(A^{10} - (\text{Adj}(2A))^{10}\right)$ is equal to .......


**Answer:** 16 (± 0)

> ⚠️ The PDF prints this question's number as 9 (numbering restarts in the numerical section); numbered 29 here. The printed working is loose in places (for example the matrix powers are written without full steps); the answer 16 follows from det(A^4) = 16 and the singular second matrix.

**Solution:**

$A^n = \begin{bmatrix} 2^n & 2^n - 1 \\ 0 & -1 \end{bmatrix}$ \quad $n \in 2N$

and $A^n = \begin{bmatrix} 2^n & 2^n + 1 \\ 0 & -1 \end{bmatrix}$ \quad $n \in 2N + 1$

$\det(A^4) = (\det A)^4 = (-2)^4 = 16$

$A^{10} = \begin{bmatrix} 2^{10} & 2^{10} - 1 \\ 0 & 1 \end{bmatrix}$

$2A = \begin{bmatrix} 4 & 6 \\ 0 & -2 \end{bmatrix}$

$\text{adj}(2A) = \begin{bmatrix} -2 & -6 \\ 0 & 4 \end{bmatrix}$

$(\text{adj}(2A))^{10} = 2^{10}\begin{bmatrix} 1 & 3 \\ 0 & -2 \end{bmatrix}^{10}$

$= 2^{10}\begin{bmatrix} 1 & -(2^{10} - 1) \\ 0 & 2^{10} \end{bmatrix}$

$= 2^{10}\begin{bmatrix} 1 & -1023 \\ 0 & 1024 \end{bmatrix}$

$A^{10} - (\text{adj}(2A))^{10} = \begin{bmatrix} 0 & 2^{11} \times 1023 \\ 0 & 1 - (1024)^2 \end{bmatrix}$

$|A^{10} - (\text{adj}(2A))^{10}| = 0$

So, $\det(A^4) + \det\left(A^{10} - (\text{adj}(2A))^{10}\right) = 16 - 0 = 16$


---

## Q30 · Application of Derivatives · OK · PDF page 15

If $f(x) = \sin\left(\cos^{-1}\left(\frac{1 - 2^{2x}}{1 + 2^{2x}}\right)\right)$ and its first derivative with respect to x is $-\frac{b}{a}\log_e 2$ when $x = 1$, where a and b are integers, then the minimum value of $|a^2 - b^2|$ is .............


**Answer:** 481 (± 0)

> ⚠️ The PDF prints this question's number as 10 (numbering restarts in the numerical section); numbered 30 here.

**Solution:**

$f(x) = \sin\left(\cos^{-1}\left(\frac{1 - 2^{2x}}{1 + 2^{2x}}\right)\right)$

$f(x) = \sqrt{1 - \left(\frac{1 - 2^{2x}}{1 + 2^{2x}}\right)^2}$

$= \sqrt{\frac{(1 + 2^{2x})^2 - (1 - 2^{2x})^2}{(1 + 2^{2x})^2}}$

$f(x) = \frac{2 \cdot 2^x}{1 + 2^{2x}}$

$f'(x) = \frac{(1 + 2^{2x})(2 \cdot 2^x \cdot \ln 2) - 2 \cdot 2^x \cdot 2^{2x} \cdot \ln 2 \cdot 2}{(1 + 2^{2x})^2}$

$f'(1) = \frac{20\ln 2 - 32\ln 2}{25} = -\frac{12}{25}\ln 2$

$b = 12,\ a = 25$

$|a^2 - b^2| = |625 - 144| = 481$
