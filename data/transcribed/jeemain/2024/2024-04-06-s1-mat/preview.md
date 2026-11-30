# 6 Apr 2024 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-04-06-s1/careerpoint_que_1733315959.pdf`


---

## Q61 · Continuity and Differentiability · OK · PDF page 21

If $f(x) = \begin{cases} x^3\sin\left(\dfrac{1}{x}\right), & x \neq 0 \\ 0, & x = 0 \end{cases}$, then

- **(A)** $f''(0) = 1$
- **(B)** $f''\left(\frac{2}{\pi}\right) = \frac{24 - \pi^2}{2\pi}$ ✅
- **(C)** $f''\left(\frac{2}{\pi}\right) = \frac{12 - \pi^2}{2\pi}$
- **(D)** $f''(0) = 0$

**Answer:** B

**Solution:**

$f'(x) = 3x^2\sin\left(\frac{1}{x}\right) - x\cos\left(\frac{1}{x}\right)$

$f''(x) = 6x\sin\left(\frac{1}{x}\right) - 3\cos\left(\frac{1}{x}\right) - \cos\left(\frac{1}{x}\right) - \frac{\sin\left(\frac{1}{x}\right)}{x}$

$f''\left(\frac{2}{\pi}\right) = \frac{12}{\pi} - \frac{\pi}{2} = \frac{24 - \pi^2}{2\pi}$


---

## Q62 · Vector Algebra · OK · PDF page 21

If A(3, 1, $-1$), B$\left(\frac{5}{3}, \frac{7}{3}, \frac{1}{3}\right)$, C(2, 2, 1) and D$\left(\frac{10}{3}, \frac{2}{3}, \frac{-1}{3}\right)$ are the vertices of a quadrilateral ABCD, then its area is

- **(A)** $\frac{4\sqrt{2}}{3}$ ✅
- **(B)** $\frac{5\sqrt{2}}{3}$
- **(C)** $2\sqrt{2}$
- **(D)** $\frac{2\sqrt{2}}{3}$

**Answer:** A

> ⚠️ The printed solution stops after finding BD and AC and does not finish the calculation.

**Solution:**

<img src="images/jeemain-2024-04-06-s1-mat-q62/1.png" alt="quadrilateral ABCD drawn as a rectangle with D at the top left, C at the top right, A at the bottom left and B at the bottom right">

Area $= \frac{1}{2}\left|\overrightarrow{BD} \times \overrightarrow{AC}\right|$

$\overrightarrow{BD} = \frac{5}{3}\hat{i} - \frac{5}{3}\hat{j} - \frac{2}{3}\hat{k}$

$\overrightarrow{AC} = -\hat{i} + \hat{j} + 2\hat{k}$


---

## Q63 · Integrals · OK · PDF page 21

$\displaystyle\int_0^{\pi/4} \frac{\cos^2 x \sin^2 x}{(\cos^3 x + \sin^3 x)^2}\,dx$ is equal to

- **(A)** 1/12
- **(B)** 1/9
- **(C)** 1/6 ✅
- **(D)** 1/3

**Answer:** C

**Solution:**

Divide Nr and Dr by $\cos^6 x$

$\displaystyle\int_0^{\pi/4} \frac{\tan^2 x \sec^2 x\,dx}{(1 + \tan^3 x)^2}$

Let $1 + \tan^3 x = t$

$\tan^2 x\sec^2 x\,dx = \frac{dt}{3}$

$\frac{1}{3}\displaystyle\int_1^2 \frac{dt}{t^2} = \frac{1}{6}$


---

## Q64 · Statistics · OK · PDF page 22

The mean and standard deviation of 20 observations are found to be 10 and 2, respectively. On respectively, it was found that an observation by mistake was taken 8 instead of 12. The correct standard deviation is

- **(A)** $\sqrt{3.86}$
- **(B)** 1.8
- **(C)** $\sqrt{3.96}$ ✅
- **(D)** 1.94

**Answer:** C

**Solution:**

Mean $(\bar{x}) = 10$

$\Rightarrow \frac{\sum x_i}{20} = 10$

$\sum x_i = 10 \times 20 = 200$

If 8 is replaced by 12, then $\sum x_i = 200 - 8 + 12 = 204$

$\therefore$ Correct mean $(\bar{x}) = \frac{\sum x_i}{20} = \frac{204}{20} = 10.2$

$\because$ Standard deviation $= 2$

$\therefore$ Variance $= (\text{S.D})^2 = 2^2 = 4$

$\Rightarrow \frac{\sum x_i^2}{20} - \left(\frac{\sum x_i}{20}\right)^2 = 4$

$\Rightarrow \frac{\sum x_i^2}{20} - (10)^2 = 4$

$\Rightarrow \frac{\sum x_i^2}{20} = 104$

$\sum x_i^2 = 2080$

Now, replaced '8' observations by '12'

Then, $\sum x_i^2 = 2080 - 8^2 + 12^2 = 2160$

$\therefore$ Variance of removing observations

$\Rightarrow \frac{\sum x_i^2}{20} - \left(\frac{\sum x_i}{20}\right)^2$

$\Rightarrow \frac{2160}{20} - (10.2)^2$

$\Rightarrow 108 - 104.04$

$\Rightarrow 3.96$

Correct standard deviation $= \sqrt{3.96}$


---

## Q65 · Relations and Functions · OK · PDF page 22

The function $f(x) = \frac{x^2 + 2x - 15}{x^2 - 4x + 9}$, $x \in \mathbb{R}$ is

- **(A)** both one-one and onto.
- **(B)** onto but not one-one
- **(C)** neither one-one nor onto. ✅
- **(D)** one-one but not onto.

**Answer:** C

> ⚠️ With domain R and, as usual when none is stated, codomain R, f is many-one (f(-5) = f(3) = 0) and its range is [-2, 8/5] ≠ R, so it is neither one-one nor onto (option 3). Career Point's Bonus rests only on the unstated codomain.

**Solution:**

$f(x) = \frac{(x + 5)(x - 3)}{x^2 - 4x + 9}$

Let $g(x) = x^2 - 4x + 9$

$D \lt 0$

$g(x) \gt 0$ for $x \in \mathbb{R}$

$\therefore f(-5) = 0$ and $f(3) = 0$

So, $f(x)$ is many-one.

again,

$yx^2 - 4xy + 9y = x^2 + 2x - 15$

$x^2(y - 1) - 2x(2y + 1) + (9y + 15) = 0$

for $\forall\, x \in R \Rightarrow D \geq 0$

$D = 4(2y + 1)^2 - 4(y - 1)(9y + 15) \geq 0$

$5y^2 + 2y - 16 \leq 0$

$(5y - 8)(y + 2) \leq 0$

$y \in \left[-2, \frac{8}{5}\right]$ range

Note: If function is defined from $f : R \rightarrow R$ then only correct answer is option (3).

$\Rightarrow$ Bonus


---

## Q66 · Sets · OK · PDF page 23

Let $A = \{n \in [100, 700] \cap \mathbb{N} : n$ is neither a multiple of 3 nor a multiple of 4$\}$. Then the number of elements in A is

- **(A)** 300 ✅
- **(B)** 280
- **(C)** 310
- **(D)** 290

**Answer:** A

**Solution:**

$n(3) \Rightarrow$ multiple of 3

102, 105, 108, ....., 699

$T_n = 699 = 102 + (n - 1)(3)$

$n = 200$

$n(3) = 200$

$\because n(4) \Rightarrow$ multiple of 4

100, 104, 108, ...., 700

$T_n = 700 = 100 + (n - 1)(4)$

$n = 151$

$n(4) = 151$

$n(3 \cap 4) \Rightarrow$ multiple of 3 and 4 both

108, 120, 132, ....., 696

$T_n = 696 = 108 + (n - 1)(12)$

$n = 50$

$n(3 \cap 4) = 50$

$n(3 \cup 4) = n(3) + n(4) - n(3 \cap 4)$

$= 200 + 151 - 50$

$= 301$

$n\,\overline{(3 \cup 4)}$ = Total $- n(3 \cup 4)$ = neither a multiple of 3 nor a multiple of 4

$= 601 - 301 = 300$


---

## Q67 · Conic Sections · OK · PDF page 24

Let C be the circle of minimum area touching the parabola $y = 6 - x^2$ and the lines $y = \sqrt{3}|x|$. Then which one of the following points lies on the circle C?

- **(A)** (2, 4) ✅
- **(B)** (1, 2)
- **(C)** (2, 2)
- **(D)** (1, 1)

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-04-06-s1-mat-q67/1.png" alt="parabola y = 6 - x^2 opening downwards with the lines y = sqrt(3)x and y = -sqrt(3)x meeting at the origin; a circle of radius r with centre (0, 6 - r) touches the parabola at (0, 6) and the line y = sqrt(3)x">

Equation of circle

$x^2 + (y - (6 - r))^2 = r^2$

touches $\sqrt{3}x - y = 0$

$p = r$

$\frac{|0 - (6 - r)|}{2} = r$

$|r - 6| = 2r$

$r = 2$

$\therefore$ Circle $x^2 + (y - 4)^2 = 4$

(2, 4) satisfies this equation


---

## Q68 · Determinants · OK · PDF page 24

For $\alpha, \beta \in R$ and a natural number n, let $A_r = \begin{vmatrix} r & 1 & \frac{n^2}{2} + \alpha \\ 2r & 2 & n^2 - \beta \\ 3r - 2 & 3 & \frac{n(3n - 1)}{2} \end{vmatrix}$. Then $2A_{10} - A_8$ is

- **(A)** $4\alpha + 2\beta$ ✅
- **(B)** $2\alpha + 4\beta$
- **(C)** $2n$
- **(D)** 0

**Answer:** A

**Solution:**

$A_r = \begin{vmatrix} r & 1 & \frac{n^2}{2} + \alpha \\ 2r & 2 & n^2 - \beta \\ 3r - 2 & 3 & \frac{n(3n - 1)}{2} \end{vmatrix}$

$2A_{10} - A_8 = \begin{vmatrix} 20 & 1 & \frac{n^2}{2} + \alpha \\ 40 & 2 & n^2 - \beta \\ 56 & 3 & \frac{n(3n - 1)}{2} \end{vmatrix} - \begin{vmatrix} 8 & 1 & \frac{n^2}{2} + \alpha \\ 16 & 2 & n^2 - \beta \\ 22 & 3 & \frac{n(3n - 1)}{2} \end{vmatrix}$

$\Rightarrow \begin{vmatrix} 12 & 1 & \frac{n^2}{2} + \alpha \\ 24 & 2 & n^2 - \beta \\ 34 & 3 & \frac{n(3n - 1)}{2} \end{vmatrix} \Rightarrow \begin{vmatrix} 0 & 1 & \frac{n^2}{2} + \alpha \\ 0 & 2 & n^2 - \beta \\ -2 & 3 & \frac{n(3n - 1)}{2} \end{vmatrix}$

$\Rightarrow -2\left[(n^2 - \beta) - (n^2 + 2\alpha)\right]$

$\Rightarrow -2(-\beta - 2\alpha) \Rightarrow 4\alpha + 2\beta$


---

## Q69 · Three Dimensional Geometry · OK · PDF page 25

The shortest distance between the lines $\frac{x - 3}{2} = \frac{y + 15}{-7} = \frac{z - 9}{5}$ and $\frac{x + 1}{2} = \frac{y - 1}{1} = \frac{z - 9}{-3}$ is

- **(A)** $6\sqrt{3}$
- **(B)** $4\sqrt{3}$ ✅
- **(C)** $5\sqrt{3}$
- **(D)** $8\sqrt{3}$

**Answer:** B

**Solution:**

$\frac{x - 3}{2} = \frac{y + 15}{-7} = \frac{z - 9}{5}$ and $\frac{x + 1}{2} = \frac{y - 1}{1} = \frac{z - 9}{-3}$

S.D $= \frac{\left|(\vec{a}_2 - \vec{a}_1)\cdot(\vec{b}_1 \times \vec{b}_2)\right|}{\left|\vec{b}_1 \times \vec{b}_2\right|}$

$a_1 = 3, -15, 9$ and $b_1 = 2, -7, 5$

$a_2 = -1, 1, 9$ and $b_2 = 2, 1, -3$

$a_2 - a_1 = -4, 16, 0$

$\vec{b}_1 \times \vec{b}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -7 & 5 \\ 2 & 1 & -3 \end{vmatrix} = \hat{i}(16) - \hat{j}(-16) + \hat{k}(16)$

$16(\hat{i} + \hat{j} + \hat{k})$

$\left|\vec{b}_1 \times \vec{b}_2\right| = 16\sqrt{3}$

$\therefore (\vec{a}_2 - \vec{a}_1)\cdot(\vec{b}_1 \times \vec{b}_2) = 16[-4 + 16] = (16)(12)$

S.D. $= \frac{(16)(12)}{16\sqrt{3}} = 4\sqrt{3}$


---

## Q70 · Probability · OK · PDF page 25

A company has two plants A and B to manufacture motorcycles. 60% motorcycles are manufactured at plant A and the remaining are manufactured at plant B. 80% of the motorcycles manufactured at plant A are rated of the standard quality, while 90% of the motorcycles manufactured at plant B are rated of the standard quality. A motorcycle picked up randomly from the total production is found to be of the standard quality. If p is the probability that it was manufactured at plant B, then 126p is

- **(A)** 54 ✅
- **(B)** 64
- **(C)** 66
- **(D)** 56

**Answer:** A

**Solution:**

Plant A: 60% manufactured, 80% standard quality. Plant B: 40% manufactured, 90% standard quality.

P(Manufactured at B / found standard quality) = ?

A : Found S.Q

B : Manufacture B

C : Manufacture A

$P(E_1) = \frac{40}{100}$

$P(E_2) = \frac{60}{100}$

$P(A/E_1) = \frac{90}{100}$

$P(A/E_2) = \frac{80}{100}$

$\because P(E_1/A) = \frac{P(A/E_1)P(E_1)}{P(A/E_1)P(E_1) + P(A/E_2)P(E_2)} = \frac{3}{7}$

$\therefore 126P = 54$


---

## Q71 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let $\alpha, \beta$ be the distinct roots of the equation $x^2 - (t^2 - 5t + 6)x + 1 = 0$, $t \in R$ and $a_n = \alpha^n + \beta^n$. Then the minimum value of $\frac{a_{2023} + a_{2025}}{a_{2024}}$ is

- **(A)** 1/4
- **(B)** -1/2
- **(C)** -1/4 ✅
- **(D)** 1/2

**Answer:** C

**Solution:**

by Newton's theorem

$a_{n+2} - (t^2 - 5t + 6)a_{n+1} + a_n = 0$

$\therefore a_{2025} + a_{2023} = (t^2 - 5t + 6)a_{2024}$

$\therefore \frac{a_{2023} + a_{2025}}{a_{2024}} = t^2 - 5t + 6$

$\because t^2 - 5t + 6 = \left(t - \frac{5}{2}\right)^2 - \frac{1}{4}$

$\therefore$ minimum value $= -\frac{1}{4}$


---

## Q72 · Relations and Functions · OK · PDF page 26

Let the relations $R_1$ and $R_2$ on the set $X = \{1, 2, 3, \ldots, 20\}$ be given by $R_1 = \{(x, y) : 2x - 3y = 2\}$ and $R_2 = \{(x, y) : -5x + 4y = 0\}$. If M and N be the minimum number of elements required to be added in $R_1$ and $R_2$, respectively, in order to make the relations symmetric, then M + N equals

- **(A)** 8
- **(B)** 16
- **(C)** 12
- **(D)** 10 ✅

**Answer:** D

**Solution:**

$X = \{1, 2, 3, \ldots, 20\}$

$R_1 = \{(x, y) : 2x - 3y = 2\}$

$R_2 = \{(x, y) : -5x + 4y = 0\}$

$R_1 = \{(4, 2), (7, 4), (10, 6), (13, 8), (16, 10), (19, 12)\}$

$R_2 = \{(4, 5), (8, 10), (12, 15), (16, 20)\}$

in $R_1$ 6 element needed

in $R_2$ 4 element needed

So, total 6 + 4 = 10 element


---

## Q73 · Straight Lines · OK · PDF page 26

Let a variable line of slope $m \gt 0$ passing through the point $(4, -9)$ intersect the coordinate axes at the points A and B. The minimum value of the sum of the distances of A and B from the origin is

- **(A)** 25 ✅
- **(B)** 30
- **(C)** 15
- **(D)** 10

**Answer:** A

**Solution:**

equation of line is

$y + 9 = m(x - 4)$

$\therefore A = \left(\frac{9 + 4m}{m}, 0\right)$

$B = (0, -9 - 4m)$

$\therefore OA + OB = \frac{9 + 4m}{m} + 9 + 4m$

$\because m \gt 0$

$= 13 + \frac{9}{m} + 4m$

$\because \frac{4m + \frac{9}{m}}{2} \geq \sqrt{36} \Rightarrow 4m + \frac{9}{m} \geq 12$

$\therefore OA + OB \geq 25$


---

## Q74 · Application of Derivatives · OK · PDF page 27

The interval in which the function $f(x) = x^x$, $x \gt 0$, is strictly increasing is

- **(A)** $\left(0, \frac{1}{e}\right]$
- **(B)** $\left[\frac{1}{e^2}, 1\right)$
- **(C)** $(0, \infty)$
- **(D)** $\left[\frac{1}{e}, \infty\right)$ ✅

**Answer:** D

**Solution:**

$f(x) = x^x$; $x \gt 0$

$\ell n\,y = x\,\ell n\,x$

$\frac{1}{y}\frac{dy}{dx} = \frac{x}{x} + \ell n\,x$

$\frac{dy}{dx} = x^x(1 + \ell n\,x)$

for strictly increasing

$\frac{dy}{dx} \geq 0 \Rightarrow x^x(1 + \ell n\,x) \geq 0$

$\Rightarrow \ell n\,x \geq -1$

$x \geq e^{-1}$

$x \geq \frac{1}{e}$

$x \in \left[\frac{1}{e}, \infty\right)$


---

## Q75 · Conic Sections · OK · PDF page 27

A circle inscribed in an equilateral triangle of side of length 12. If the area and perimeter of any square inscribed in this circle are m and n, respectively, then $m + n^2$ is equal to

- **(A)** 396
- **(B)** 408 ✅
- **(C)** 312
- **(D)** 414

**Answer:** B

**Solution:**

$\because r = \frac{\Delta}{s} = \frac{\sqrt{3}a^2}{4\cdot\frac{3a}{2}} = \frac{a}{2\sqrt{3}} = \frac{12}{2\sqrt{3}} = 2\sqrt{3}$

<img src="images/jeemain-2024-04-06-s1-mat-q75/1.png" alt="a square inscribed in a circle; the diagonal of the square is a diameter of the circle, marked 2r = sqrt(2) A, where A is the side of the square">

$\therefore A = r\sqrt{2} = 2\sqrt{6}$

Area $= m = A^2 = 24$

Perimeter $= n = 4A = 8\sqrt{6}$

$\therefore m + n^2 = 24 + 384 = 408$


---

## Q76 · Permutations and Combinations · OK · PDF page 27

The number of triangles whose vertices are at the vertices of a regular octagon but none of whose sides is a side of the octagon is

- **(A)** 24
- **(B)** 56
- **(C)** 16 ✅
- **(D)** 48

**Answer:** C

**Solution:**

$\because$ no. of triangles having no side common with a n sided polygon $= \frac{{}^nC_1 \cdot {}^{n-4}C_2}{3}$

$= \frac{{}^8C_1 \cdot {}^4C_2}{3} = 16$


---

## Q77 · Differential Equations · OK · PDF page 28

Let $y = y(x)$ be the solution of the differential equation $(1 + x^2)\frac{dy}{dx} + y = e^{\tan^{-1}x}$, $y(1) = 0$. Then $y(0)$ is

- **(A)** $\frac{1}{4}\left(e^{\pi/2} - 1\right)$
- **(B)** $\frac{1}{2}\left(1 - e^{\pi/2}\right)$ ✅
- **(C)** $\frac{1}{4}\left(1 - e^{\pi/2}\right)$
- **(D)** $\frac{1}{2}\left(e^{\pi/2} - 1\right)$

**Answer:** B

**Solution:**

$\frac{dy}{dx} + \frac{y}{1 + x^2} = \frac{e^{\tan^{-1}x}}{1 + x^2}$

I.F. $= e^{\int\frac{1}{1 + x^2}dx} = e^{\tan^{-1}x}$

$y\cdot e^{\tan^{-1}x} = \int\left(\frac{e^{\tan^{-1}x}}{1 + x^2}\right)e^{\tan^{-1}x}\,dx$

Let $\tan^{-1}x = z$ $\therefore \frac{dx}{1 + x^2} = dz$

$\therefore y\cdot e^z = \int e^{2z}\,dz = \frac{e^{2z}}{2} + C$

$y\cdot e^{\tan^{-1}x} = \frac{e^{2\tan^{-1}x}}{2} + C$

$\Rightarrow y = \frac{e^{\tan^{-1}x}}{2} + \frac{C}{e^{\tan^{-1}x}}$

$\because y(1) = 0 \Rightarrow 0 = \frac{e^{\pi/4}}{2} + \frac{C}{e^{\pi/4}} \Rightarrow c = \frac{-e^{\pi/2}}{2}$

$\therefore y = \frac{e^{\tan^{-1}x}}{2} - \frac{e^{\pi/2}}{2e^{\tan^{-1}x}}$

$\therefore y(0) = \frac{1 - e^{\pi/2}}{2}$


---

## Q78 · Differential Equations · OK · PDF page 28

Let $y = y(x)$ be the solution of the differential equation $(2x\log_e x)\frac{dy}{dx} + 2y = \frac{3}{x}\log_e x$, $x \gt 0$ and $y(e^{-1}) = 0$. Then, $y(e)$ is equal to

- **(A)** $-\frac{3}{2e}$
- **(B)** $-\frac{2}{3e}$
- **(C)** $-\frac{3}{e}$ ✅
- **(D)** $-\frac{2}{e}$

**Answer:** C

> ⚠️ In the printed working the line for y leaves out the division by ln x (it should be y = (-3 ln x/(2x) - 3/(2x)) / ln x); the value y(e) is unaffected.

**Solution:**

$\frac{dy}{dx} + \frac{y}{x\,\ell n\,x} = \frac{3}{2x^2}$

$\therefore$ I.F $= e^{\int\frac{1}{x\,\ell n\,x}dx} = e^{\ell n(\ell n(x))} = \ell n\,x$

$\therefore y\,\ell n\,x = \int\frac{3\,\ell n\,x}{2x^2}dx$

$= \frac{3\,\ell n\,x}{2}\int x^{-2}dx - \int\left(\frac{3}{2x}\cdot\int x^{-2}dx\right)dx$

$= \frac{3\,\ell n\,x}{2}\left(-\frac{1}{x}\right) - \int\frac{3}{2x}\left(-\frac{1}{x}\right)dx$

$y\cdot\ell n\,x = \frac{-3\,\ell n\,x}{2x} - \frac{3}{2x} + C$

$\because y(e^{-1}) = 0$

$\therefore 0(-1) = \frac{3e}{2} - \frac{3e}{2} + C \Rightarrow C = 0$

$\therefore y = \frac{-3\,\ell n\,x}{2x} - \frac{3}{2x}$

$\therefore y(e) = \frac{-3}{2e} - \frac{3}{2e} = \frac{-3}{e}$


---

## Q79 · Application of Integrals · OK · PDF page 29

Let the area of the region enclosed by the curves $y = 3x$, $2y = 27 - 3x$ and $y = 3x - x\sqrt{x}$ be A. Then 10 A is equal to

- **(A)** 184
- **(B)** 154
- **(C)** 172
- **(D)** 162 ✅

**Answer:** D

**Solution:**

$y = 3x,\ 2y = 27 - 3x$ and $y = 3x - x\sqrt{x}$

<img src="images/jeemain-2024-04-06-s1-mat-q79/1.png" alt="graph of the lines y = 3x and 2y = 27 - 3x meeting at (3, 9), and the curve y = 3x - x sqrt(x) passing through (0, 0), (4, 4) and (9, 0); the region between the three curves is hatched">

$= \int_0^3 3x - (3x - x\sqrt{x})\,dx + \int_3^9\left(\frac{27 - 3x}{2} - (3x - x\sqrt{x})\right)dx$

$A = \int_0^3 x^{3/2}dx + \int_3^9\left(\frac{27}{2} - \frac{9x}{2} + x^{3/2}\right)dx$

$A = \left[\frac{2x^{5/2}}{5}\right]_0^3 + \frac{27}{2}[x]_3^9 - \frac{9}{2}\left[\frac{x^2}{2}\right]_3^9 + \left[\frac{2x^{5/2}}{5}\right]_3^9$

$A = \frac{2}{5}(3^{5/2}) + \frac{27}{2}(6) - \frac{9}{4}(72) + \frac{2}{5}(9^{5/2} - 3^{5/2})$

$A = \frac{2}{5}(3^{5/2}) + 81 - 162 + \frac{2}{5} \times 3^5 - \frac{2}{5} \times 3^{5/2}$

$A = \frac{486}{5} - 81 = \frac{81}{5}$

$10A = 162$


---

## Q80 · Limits and Derivatives · OK · PDF page 29

Let $f : (-\infty, \infty) - \{0\} \rightarrow R$ be a differentiable function such that $f'(1) = \lim\limits_{a \to \infty} a^2 f\left(\frac{1}{a}\right)$. Then $\lim\limits_{a \to \infty} \frac{a(a + 1)}{2}\tan^{-1}\left(\frac{1}{a}\right) + a^2 - 2\log_e a$ is equal to

- **(A)** $\frac{3}{2} + \frac{\pi}{4}$
- **(B)** $\frac{3}{8} + \frac{\pi}{4}$
- **(C)** $\frac{5}{2} + \frac{\pi}{8}$ ✅
- **(D)** $\frac{3}{4} + \frac{\pi}{8}$

**Answer:** C

> ⚠️ In the printed working the sign of the 2x^2 ln x term in f(x) is inconsistent with the derivative that follows (it should be +2x^2 ln x); the final value is unaffected.

**Solution:**

$f : (-\infty, \infty) - \{0\} \rightarrow R$

$f'(1) = \lim\limits_{a \to \infty} a^2 f\left(\frac{1}{a}\right)$

$\lim\limits_{a \to \infty} \frac{a(a + 1)}{2}\tan^{-1}\left(\frac{1}{a}\right) + a^2 - 2\,\ell n(a)$

$\lim\limits_{a \to \infty} a^2\left[\frac{\left(1 + \frac{1}{a}\right)}{2}\tan^{-1}\left(\frac{1}{a}\right) + 1 - \frac{2}{a^2}\,\ell n(a)\right]$

$f(x) = \frac{1}{2}(1 + x)\tan^{-1}(x) + 1 - 2x^2\,\ell n(x)$

$f'(x) = \frac{1}{2}\left(\frac{1 + x}{1 + x^2} + \tan^{-1}(x) + 4x\,\ell n(x)\right) + 2x$

$f'(1) = \frac{1}{2}\left(1 + \frac{\pi}{4}\right) + 2$

$f'(1) = \frac{5}{2} + \frac{\pi}{8}$


---

## Q81 · Determinants · OK · PDF page 30

Let $\alpha\beta\gamma = 45$; $\alpha, \beta, \gamma \in R$. If $x(\alpha, 1, 2) + y(1, \beta, 2) + z(2, 3, \gamma) = (0, 0, 0)$ for some $x, y, z \in R$, $xyz \neq 0$, then $6\alpha + 4\beta + \gamma$ is equal to\_\_\_\_\_\_\_


**Answer:** 55 (± 0)

**Solution:**

$\alpha\beta\gamma = 45,\ \alpha, \beta, \gamma \in R$

$x(\alpha, 1, 2) + y(1, \beta, 2) + z(2, 3, \gamma) = (0, 0, 0)$

$x, y, z \in R,\ xyz \neq 0$

$\alpha x + y + 2z = 0$

$x + \beta y + 3z = 0$

$2x + 2y + \gamma z = 0$

$xyz \neq 0 \Rightarrow$ non-trivial

$\begin{vmatrix} \alpha & 1 & 2 \\ 1 & \beta & 3 \\ 2 & 2 & \gamma \end{vmatrix} = 0$

$\Rightarrow \alpha(\beta\gamma - 6) - 1(\gamma - 6) + 2(2 - 2\beta) = 0$

$\Rightarrow \alpha\beta\gamma - 6\alpha - \gamma + 6 + 4 - 4\beta = 0$

$\Rightarrow 6\alpha + 4\beta + \gamma = 55$


---

## Q82 · Conic Sections · OK · PDF page 30

Let a conic C pass through the point $(4, -2)$ and $P(x, y)$, $x \geq 3$, be any point on C. Let the slope of the line touching the conic C only at a single point P be half the slope of the line joining the points P and $(3, -5)$. If the focal distance of the point $(7, 1)$ on C is d, then 12d equals\_\_\_\_\_\_\_.


**Answer:** 75 (± 0)

> ⚠️ The printed figure labels the point on the parabola as (7, 11), but the question and the working use the point (7, 1).

**Solution:**

$P(x, y)$ and $x \geq 3$

Slope of line P(x, y) will be $\frac{dy}{dx} = \frac{1}{2}\left(\frac{y + 5}{x - 3}\right)$

$\Rightarrow 2\frac{dy}{(y + 5)} = \frac{1}{(x - 3)}dx$

$\Rightarrow 2\,\ell n(y + 5) = \ell n(x - 3) + C$

Passes through $(4, -2)$

$\Rightarrow 2\,\ell n(3) = \ell n(1) + C$

$\Rightarrow C = 2\,\ell n(3)$

$\Rightarrow 2\,\ell n(y + 5) = \ell n(x - 3) + 2\,\ell n(3)$

$\Rightarrow 2\left(\ell n\left(\frac{y + 5}{3}\right)\right) = \ell n(x - 3)$

$\Rightarrow \left(\frac{y + 5}{3}\right)^2 = (x - 3)$

$\Rightarrow (y + 5)^2 = 9(x - 3)$ $\downarrow$ Parabola

$4a = 9$

$a = \frac{9}{4}$

<img src="images/jeemain-2024-04-06-s1-mat-q82/1.png" alt="the parabola (y + 5)^2 = 9(x - 3) opening to the right with vertex (3, -5) and focus S(21/4, -5) on the dashed axis; a point on the curve labelled (7, 11) is joined to the focus by the segment d">

$d = \sqrt{\left(\frac{7}{4}\right)^2 + 6^2}$

$d = \frac{\sqrt{625}}{4}$

$d = \frac{25}{4}$

$12d = 75$


---

## Q83 · Integrals · OK · PDF page 31

Let $r_K = \dfrac{\int_0^1 (1 - x^7)^k\,dx}{\int_0^1 (1 - x^7)^{k+1}\,dx}$, $k \in N$. Then the value of $\sum_{k=1}^{10} \frac{1}{7(r_k - 1)}$ is equal to \_\_\_\_\_.


**Answer:** 65 (± 0)

**Solution:**

$I_K = \int 1\cdot(1 - x^7)^K\,dx$

$I_K = (1 - x^7)^K x\Big|_0^1 + 7K\int_0^1 (1 - x^7)^{K-1}x^6\cdot x\,dx$

$I_K = -7K\int_0^1 (1 - x^7)^{K-1}((1 - x^7) - 1)\,dx$

$I_K = -7KI_K + 7K\,I_{K-1}$

$\Rightarrow \frac{I_K}{I_{K+1}} = \frac{7K + 8}{7K + 7}$

$r_K = \frac{7K + 8}{7K + 7}$

$r_K - 1 = \frac{1}{7(K + 1)}$

$\Rightarrow 7(r_K - 1) = \frac{1}{K + 1}$

$\sum_{K=1}^{10}(K + 1) = 11(6) - 1 = 65$


---

## Q84 · Complex Numbers and Quadratic Equations · OK · PDF page 32

Let $x_1, x_2, x_3, x_4$ be the solution of the equation $4x^4 + 8x^3 - 17x^2 - 12x + 9 = 0$ and $(4 + x_1^2)(4 + x_2^2)(4 + x_3^2)(4 + x_4^2) = \frac{125}{16}m$. Then the value of m is \_\_\_\_\_\_\_\_.


**Answer:** 221 (± 0)

**Solution:**

$4x^4 + 8x^3 - 17x^2 - 12x + 9$

$= 4(x - x_1)(x - x_2)(x - x_3)(x - x_4)$

Put $x = 2i$ and $-2i$

$64 - 64i + 68 - 24i + 9 = 4(2i - x_1)(2i - x_2)(2i - x_3)(2i - x_4)$

$= 141 - 88i$ ......(1)

$64 + 64i + 68 + 24i + 9 = 4(-2i - x_1)(-2i - x_2)(-2i - x_3)(-2i - x_4)$

$= 141 + 88i$ ......(2)

$\frac{125}{16}m = \frac{141^2 + 88^2}{16}$

$m = 221$


---

## Q85 · Conic Sections · OK · PDF page 32

Let $L_1, L_2$ be the lines passing through the point P(0, 1) and touching the parabola $9x^2 + 12x + 18y - 14 = 0$. Let Q and R be the points on the lines $L_1$ and $L_2$ such that the $\Delta$PQR is an isosceles triangle with base QR. If the slopes of the lines QR are $m_1$ and $m_2$, then $16\left(m_1^2 + m_2^2\right)$ is equal to \_\_\_\_.


**Answer:** 68 (± 0)

**Solution:**

$9x^2 + 12x + 4 = -18(y - 1)$

$(3x + 2)^2 = -18(y - 1)$

$\left(x + \frac{2}{3}\right)^2 = -2(y - 1)$

<img src="images/jeemain-2024-04-06-s1-mat-q85/1.png" alt="a downward-opening parabola with vertex (-2/3, 1); a horizontal line through the vertex passes through P(0, 1) and meets a tangent line at Q on the left; the other tangent from P goes down to R on the right">

$(0, 1)$

$y = mx + 1$

$\left(x + \frac{2}{3}\right)^2 = -2(y - 1)$

$(3x + 2)^2 = -18mx$

$9x^2 + (12 + 18m)x + 4 = 0$

$4(6 + 9m)^2 = 4(36)$

$6 + 9m = 6, -6$

$m = 0, \frac{-4}{3}$

<img src="images/jeemain-2024-04-06-s1-mat-q85/2.png" alt="the same parabola with the points Q, P and R marked; at Q the angles 90 degrees + theta/2 and 90 degrees - theta/2 are marked, and theta is the angle at P between the horizontal line PQ and the line PR">

$\tan\theta = -\frac{4}{3}$

$\frac{2\tan\frac{\theta}{2}}{1 - \tan^2\frac{\theta}{2}} = \frac{-4}{3}$

$\left(\tan\frac{\theta}{2} - 2\right)\left(2\tan\frac{\theta}{2} + 1\right) = 0$

$\tan\frac{\theta}{2} = 2, \frac{-1}{2}$

$m_{QR} = \tan\left(90 + \frac{\theta}{2}\right) = -\cot\frac{\theta}{2}$

$m_1 = \frac{-1}{2}$, $m_2 = \frac{-1}{-1/2} = 2$

$16\left(m_1^2 + m_2^2\right) = 16\left(\frac{1}{4} + 4\right) = 4 + 64 = 68$


---

## Q86 · Binomial Theorem · OK · PDF page 33

If the second, third and fourth terms in the expansion of $(x + y)^n$ are 135, 30 and $\frac{10}{3}$, respectively, then $6(n^3 + x^2 + y)$ is equal to \_\_\_\_.


**Answer:** 806 (± 0)

**Solution:**

${}^nC_1 x^{n-1}y = 135$ .....(i)

${}^nC_2 x^{n-2}y^2 = 30$ .....(ii)

${}^nC_3 x^{n-3}y^3 = \frac{10}{3}$ .....(iii)

By $\frac{\text{(i)}}{\text{(ii)}}$

$\frac{{}^nC_1}{{}^nC_2}\frac{x}{y} = \frac{9}{2}$ .....(iv)

By $\frac{\text{(ii)}}{\text{(iii)}}$

$\frac{{}^nC_2}{{}^nC_3}\frac{x}{y} = 9$ ......(v)

By $\frac{\text{(iv)}}{\text{(v)}}$

$\frac{{}^nC_1\,{}^nC_3}{{}^nC_2\,{}^nC_2} = \frac{1}{2}$

$\frac{2n^2(n - 1)(n - 2)}{6} = \frac{n(n - 1)}{2}\cdot\frac{n(n - 1)}{2}$

$4n - 8 = 3n - 3$

$\Rightarrow n = 5$

Put in (v)

$\frac{x}{y} = 9$

$x = 9y$

Put in (i)

${}^5C_1 x^4\left(\frac{x}{9}\right) = 135$

$x^5 = 27 \times 9$

$\Rightarrow x = 3,\ y = \frac{1}{3}$

$6(n^3 + x^2 + y)$

$= 6\left(125 + 9 + \frac{1}{3}\right)$

$= 806$


---

## Q87 · Sequences and Series · OK · PDF page 34

Let the first term of series be $T_1 = 6$ and its $r^{th}$ term $T_r = 3T_{r-1} + 6^r$, $r = 2, 3, \ldots, n$. If the sum of the first n terms of this series is $\frac{1}{5}(n^2 - 12n + 39)(4\cdot 6^n - 5\cdot 3^n + 1)$. Then n is equal to \_\_\_\_.


**Answer:** 6 (± 0)

**Solution:**

$T_r = 3T_{r-1} + 6^r$, $r = 2, 3, 4, \ldots n$

$T_2 = 3\cdot T_1 + 6^2$

$T_2 = 3\cdot 6 + 6^2$ ...(1)

$T_3 = 3T_2 + 6^3$

$T_3 = 3(3\cdot 6 + 6^2) + 6^3$

$T_3 = 3^2\cdot 6 + 3\cdot 6^2 + 6^3$ ...(2)

$T_r = 3^{r-1}\cdot 6 + 3^{r-2}\cdot 6^2 + \ldots + 6^r$

$T_r = 3^{r-1}\cdot 6\left[1 + \frac{6}{3} + \left(\frac{6}{3}\right)^2 + \ldots + \left(\frac{6}{3}\right)^{r-1}\right]$

$T_r = 3^{r-1}\cdot 6(1 + 2 + 2^2 + \ldots + 2^{r-1})$

$T_r = 6\cdot 3^{r-1}\cdot\frac{(1 - 2^r)}{(-1)}$

$T_r = 6\cdot 3^{r-1}\cdot(2^r - 1)$

$T_r = \frac{6\cdot 3^r}{3}(2^r - 1)$

$T_r = 2 \times (6^r - 3^r)$

$S_n = 2\sum(6^r - 3^r)$

$S_n = 2\left[\frac{6(6^n - 1)}{5} - \frac{3(3^n - 1)}{2}\right]$

$S_n = 2\left[\frac{12(6^n - 1) - 15(3^n - 1)}{10}\right]$

$S_n = \frac{3}{5}\left[4\cdot 6^n - 5\cdot 3^n + 1\right]$

$\therefore n^2 - 12n + 39 = 3$

$n^2 - 12n + 36 = 0$

$n = 6$


---

## Q88 · Inverse Trigonometric Functions · OK · PDF page 35

For $n \in N$, if $\cot^{-1}3 + \cot^{-1}4 + \cot^{-1}5 + \cot^{-1}n = \frac{\pi}{4}$ then n is equal to \_\_\_\_.


**Answer:** 47 (± 0)

**Solution:**

$\cot^{-1}3 + \cot^{-1}4 + \cot^{-1}5 + \cot^{-1}n = \frac{\pi}{4}$

$\tan^{-1}\frac{1}{3} + \tan^{-1}\frac{1}{4} + \tan^{-1}\frac{1}{5} + \tan^{-1}\frac{1}{n} = \frac{\pi}{4}$

$\tan^{-1}\left(\frac{46}{48}\right) + \tan^{-1}\frac{1}{n} = \frac{\pi}{4}$

$\tan^{-1}\left(\frac{23}{24}\right) + \tan^{-1}\frac{1}{n} = \frac{\pi}{4}$

$\tan^{-1}\frac{1}{n} = \tan^{-1}1 - \tan^{-1}\left(\frac{23}{24}\right)$

$\tan^{-1}\frac{1}{n} = \tan^{-1}\left(\frac{1 - \frac{23}{24}}{1 + \frac{23}{24}}\right)$

$\tan^{-1}\frac{1}{n} = \tan^{-1}\left(\frac{\frac{1}{24}}{\frac{47}{24}}\right)$

$\tan^{-1}\frac{1}{n} = \tan^{-1}\frac{1}{47}$

$n = 47$


---

## Q89 · Three Dimensional Geometry · OK · PDF page 36

Let P be the point $(10, -2, -1)$ and Q be the foot of the perpendicular drawn from the point $R(1, 7, 6)$ on the line passing through the points $(2, -5, 11)$ and $(-6, 7, -5)$. Then the length of the line segment PQ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 13 (± 0)

**Solution:**

<img src="images/jeemain-2024-04-06-s1-mat-q89/1.png" alt="the line through the points (2, -5, 11) and (-6, 7, -5); Q is the foot of the perpendicular from R(1, 7, 6) on this line, and P(10, -2, -1) is joined to Q">

Line : $\frac{x + 6}{-8} = \frac{y - 7}{12} = \frac{z + 5}{-16}$

$\frac{x + 6}{2} = \frac{y - 7}{-3} = \frac{z + 5}{4} = \lambda$

$Q(2\lambda - 6, 7 - 3\lambda, 4\lambda - 5)$

$\overrightarrow{QR}\ (2\lambda - 7, -3\lambda, 4\lambda - 11)$

$\overrightarrow{QR}\cdot$ dr's of line $= 0$

$4\lambda - 14 + 9\lambda + 16\lambda - 44 = 0$

$29\lambda = 58 \Rightarrow \lambda = 2$

$Q(-2, 1, 3)$

$PQ = \sqrt{144 + 9 + 16} = \sqrt{169} = 13$


---

## Q90 · Vector Algebra · OK · PDF page 36

Let $\vec{a} = 2\hat{i} - 3\hat{j} + 4\hat{k}$, $\vec{b} = 3\hat{i} + 4\hat{j} - 5\hat{k}$ and a vector $\vec{c}$ be such that $\vec{a} \times (\vec{b} + \vec{c}) + \vec{b} \times \vec{c} = \hat{i} + 8\hat{j} + 13\hat{k}$. If $\vec{a}\cdot\vec{c} = 13$, then $(24 - \vec{b}\cdot\vec{c})$ is equal to \_\_\_\_\_\_.


**Answer:** 46 (± 0)

**Solution:**

$\vec{a} \times \vec{b} + \vec{a} \times \vec{c} + \vec{b} \times \vec{c} = (1, 8, 13)$

$\vec{a} \times (\vec{a} \times \vec{b}) + \vec{a} \times (\vec{a} \times \vec{c}) + \vec{a} \times (\vec{b} \times \vec{c}) = \vec{a} \times (\hat{i} + 8\hat{j} + 13\hat{k})$

$(\vec{a}\cdot\vec{b})\vec{a} - a^2\vec{b} + (\vec{a}\cdot\vec{c})\vec{a} - a^2\vec{c} + (\vec{a}\cdot\vec{c})\vec{b} - (\vec{a}\cdot\vec{b})\vec{c} = \vec{a} \times (\hat{i} + 8\hat{j} + 13\hat{k})$

$\Rightarrow -26\vec{a} - 29\vec{b} + 13\vec{a} - 29\vec{c} + 13\vec{b} + 26\vec{c} = \vec{a} \times (\hat{i} + 8\hat{j} + 13\hat{k})$

$\Rightarrow -13\vec{a} - 16\vec{b} - 3\vec{c} = \vec{a} \times (\hat{i} + 8\hat{j} + 13\hat{k})$

$\Rightarrow -13\vec{a}\cdot\vec{b} - 16b^2 - 3\vec{b}\cdot\vec{c} = \left\{\vec{a} \times (\hat{i} + 8\hat{j} + 13\hat{k})\right\}\cdot\vec{b}$

$\Rightarrow (-13)(-26) - 16(50) - 3\vec{b}\cdot\vec{c} = \begin{vmatrix} 2 & -3 & 4 \\ 1 & 8 & 13 \\ 3 & 4 & -5 \end{vmatrix}$

$\Rightarrow -462 - 3\vec{b}\cdot\vec{c} = -396$

$\Rightarrow \vec{b}\cdot\vec{c} = -22$

Hence $24 - \vec{b}\cdot\vec{c} = 46$
