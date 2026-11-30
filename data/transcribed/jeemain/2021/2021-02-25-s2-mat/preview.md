# 25 Feb 2021 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-02-25-s2/resonance_Mathematics.pdf`


---

## Q1 · Probability · OK · PDF page 2

In a group of 400 people, 160 are smokers and non-vegetarian; 100 are smokers and vegetarian and the remaining 140 are non-smokers and vegetarian. Their chances of getting a particular chest disorder are 35%, 20% and 10% respectively. A person is chosen from the group at random and is found to be suffering from chest disorder. The probability that the selected person is a smoker and non-vegetarian is:

- **(A)** $\frac{14}{45}$
- **(B)** $\frac{8}{45}$
- **(C)** $\frac{7}{45}$
- **(D)** $\frac{28}{45}$ ✅

**Answer:** D

**Solution:**

$P\left(\frac{\text{Smoker and non-vegetarian}}{\text{Chest disorder}}\right) = \frac{\frac{16}{40} \times \frac{35}{100}}{\frac{16}{40} \times \frac{35}{100} + \frac{10}{40} \times \frac{20}{100} + \frac{14}{40} \times \frac{10}{100}}$

$= \frac{16 \times 35}{16 \times 35 + 10 \times 20 + 14 \times 10}$

$= \frac{560}{560 + 200 + 140}$

$= \frac{56}{90} = \frac{28}{45}$


---

## Q2 · Determinants · OK · PDF page 2

Let A be a $3 \times 3$ matrix with $\det(A) = 4$. Let $R_i$ denote the $i^{th}$ row of A. If a matrix B is obtained by performing the operation $R_2 \to 2R_2 + 5R_3$ on 2A, then $\det(B)$ is equal to:

- **(A)** 64 ✅
- **(B)** 128
- **(C)** 80
- **(D)** 16

**Answer:** A

**Solution:**

$A = \begin{bmatrix} R_{11} & R_{12} & R_{13} \\ R_{21} & R_{22} & R_{23} \\ R_{31} & R_{32} & R_{33} \end{bmatrix}$

$2A = \begin{bmatrix} 2R_{11} & 2R_{12} & 2R_{13} \\ 2R_{21} & 2R_{22} & 2R_{23} \\ 2R_{31} & 2R_{32} & 2R_{33} \end{bmatrix}$

$R_2 \to 2R_2 + 5R_3$

$B = \begin{bmatrix} 2R_{11} & 2R_{12} & 2R_{13} \\ 4R_{21} + 10R_{31} & 4R_{22} + 10R_{32} & 4R_{23} + 10R_{33} \\ 2R_{31} & 2R_{32} & 2R_{33} \end{bmatrix}$

$R_2 \to R_2 - 5R_3$

$B = \begin{vmatrix} 2R_{11} & 2R_{12} & 2R_{13} \\ 4R_{21} & 4R_{22} & 4R_{23} \\ 2R_{31} & 2R_{32} & 2R_{33} \end{vmatrix}$

$|B| = \begin{vmatrix} 2R_{11} & 2R_{12} & 2R_{13} \\ 4R_{21} & 4R_{22} & 4R_{23} \\ 2R_{31} & 2R_{32} & 2R_{33} \end{vmatrix}$

$|B| = 2 \times 2 \times 4 \begin{vmatrix} R_{11} & R_{12} & R_{13} \\ R_{21} & R_{22} & R_{23} \\ R_{31} & R_{32} & R_{33} \end{vmatrix}$

$= 16 \times 4$

$= 64$


---

## Q3 · Matrices · OK · PDF page 3

If for the matrix $A = \begin{bmatrix} 1 & -\alpha \\ \alpha & \beta \end{bmatrix}$, $AA^T = I_2$, then the value of $\alpha^4 + \beta^4$ is :

- **(A)** 4
- **(B)** 3
- **(C)** 2
- **(D)** 1 ✅

**Answer:** D

**Solution:**

$\begin{bmatrix} 1 & -\alpha \\ \alpha & \beta \end{bmatrix}\begin{bmatrix} 1 & \alpha \\ -\alpha & \beta \end{bmatrix} = \begin{bmatrix} 1 + \alpha^2 & \alpha - \alpha\beta \\ \alpha - \alpha\beta & \alpha^2 + \beta^2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$

$1 + \alpha^2 = 1$

$\alpha^2 = 0$

$\alpha^2 + \beta^2 = 1$

$\beta^2 = 1$

$\alpha^4 = 0$

$\beta^4 = 1$

$\alpha^4 + \beta^4 = 1$


---

## Q4 · Relations and Functions · OK · PDF page 3

Let x denote the total number of one-one functions from a set A with 3 elements to a set B with 5 elements and y denote the total number of one-one functions from the set A to the set $A \times B$, Then:

- **(A)** $2y = 273x$
- **(B)** $2y = 91x$ ✅
- **(C)** $y = 91x$
- **(D)** $y = 273x$

**Answer:** B

**Solution:**

x = number of one-one functions from $A \to B$ (A has 3 elements, B has 5 elements)

$= 5 \times 4 \times 3 = 60$

$A \to A \times B$ (A has 3 elements, $A \times B$ has 15 elements)

$y = 15 \times 14 \times 13$

$y = 15 \times 4 \times \frac{14}{4} \times 3$

$y = x \times \frac{91}{2}$

$\Rightarrow 2y = 91x$


---

## Q5 · Sequences and Series · OK · PDF page 4

The minimum value of $f(x) = a^{a^x} + a^{1-a^x}$, where $a, x \in R$ and $a \gt 0$, is equal to :

- **(A)** $a + 1$
- **(B)** $2a$
- **(C)** $a + \frac{1}{a}$
- **(D)** $2\sqrt{a}$ ✅

**Answer:** D

**Solution:**

AM $\ge$ GM

$\frac{a^{a^x} + \frac{a}{a^{a^x}}}{2} \ge \left(a^{a^x} \cdot \frac{a}{a^{a^x}}\right)^{1/2} \Rightarrow a^{a^x} + a^{1-a^x} \ge 2\sqrt{a}$


---

## Q6 · Integrals · OK · PDF page 4

The integral $\int \frac{e^{3\log_e 2x} + 5e^{2\log_e 2x}}{e^{4\log_e x} + 5e^{3\log_e x} - 7e^{2\log_e x}}dx$, $x \gt 0$, is equal to : (where c is a constant of integration)

- **(A)** $4\log_e|x^2 + 5x - 7| + c$ ✅
- **(B)** $\frac{1}{4}\log_e|x^2 + 5x - 7| + c$
- **(C)** $\log_e\sqrt{x^2 + 5x - 7} + c$
- **(D)** $\log_e|x^2 + 5x - 7| + c$

**Answer:** A

**Solution:**

$\int \frac{e^{3\log_e 2x} + 5e^{2\log_e 2x}}{e^{4\log_e x} + 5e^{3\log_e x} - 7e^{2\log_e x}}dx$

$= \int \frac{8x^3 + 5(4x^2)}{x^4 + 5x^3 - 7x^2}dx$

$= \int \frac{8x^3 + 20x^2}{x^4 + 5x^3 - 7x^2}dx$

$= \int \frac{8x + 20}{x^2 + 5x - 7}dx$

$= \int \frac{4(2x + 5)}{x^2 + 5x - 7}dx$ &nbsp; Let $x^2 + 5x - 7 = t$, $(2x + 5)dx = dt$

$= \int \frac{4\,dt}{t}$

$= 4\ln|t| + C$

$= 4\ln|(x^2 + 5x - 7)| + C$


---

## Q7 · Probability · OK · PDF page 5

Let A be a set of all 4-digit natural numbers whose exactly one digit is 7. Then the probability that a randomly chosen element of A leaves remainder 2 when divided by 5 is:

- **(A)** $\frac{2}{9}$
- **(B)** $\frac{1}{5}$
- **(C)** $\frac{97}{297}$ ✅
- **(D)** $\frac{122}{297}$

**Answer:** C

**Solution:**

n(S) = n(when 7 digit appears in thousand place) + n(when 7 digit does not appear in thousand place)

$= 9 \times 9 \times 9 + 8 \times 9 \times 9 \times 3$

$= 33 \times 9 \times 9$

n(E) = n(Last digit 7 & 7 appears once) + n(last digit 2 when 7 appears once)

$= 8 \times 9 \times 9 + (9 \times 9 + 8 \times 9 \times 2)$

$P(E) = \frac{n(E)}{n(S)} = \frac{8 \times 9 \times 9 + 9 \times 25}{33 \times 9 \times 9} = \frac{97}{297}$


---

## Q8 · Sets · OK · PDF page 5

The contrapositive of the statement \"If you will work, you will earn money\" is:

- **(A)** To earn money, you need to work
- **(B)** You will earn money, if you will not work
- **(C)** If you will not earn money, you will not work ✅
- **(D)** If you will earn money, you will work

**Answer:** C

**Solution:**

Contrapositive of $p \to q \equiv {\sim}q \to {\sim}p$

$\Rightarrow$ \"If you will not earn money, you will not work.\"


---

## Q9 · Determinants · OK · PDF page 5

The following system of linear equations

$2x + 3y + 2z = 9$

$3x + 2y + 2z = 9$

$x - y + 4z = 8$

- **(A)** has a solution $(\alpha, \beta, \gamma)$ satisfying $\alpha + \beta^2 + \gamma^3 = 12$
- **(B)** has infinitely many solution
- **(C)** has a unique solution ✅
- **(D)** does not have any solution

**Answer:** C

**Solution:**

$2x + 3y + 2z = 9$ ....... (i)

$3x + 2y + 2z = 9$ ....... (ii)

$x - y + 4z = 8$ ....... (iii)

$|A| = \begin{vmatrix} 2 & 3 & 2 \\ 3 & 2 & 2 \\ 1 & -1 & 4 \end{vmatrix} = -20 \ne 0$

Hence system has unique solution

$\because |A_1| = -20,\ |A_2| = -20$ and $|A_3| = -40$

hence

$(x, y, z) = (1, 1, 2)$

$\therefore$ system has unique solution


---

## Q10 · Relations and Functions · OK · PDF page 6

A function $f(x)$ is given by $f(x) = \frac{5^x}{5^x + 5}$, then the sum of the series $f\left(\frac{1}{20}\right) + f\left(\frac{2}{20}\right) + f\left(\frac{3}{20}\right) + \ldots\ldots\ldots + f\left(\frac{39}{20}\right)$ is equal to:

- **(A)** $\frac{29}{2}$
- **(B)** $\frac{39}{2}$ ✅
- **(C)** $\frac{19}{2}$
- **(D)** $\frac{49}{2}$

**Answer:** B

**Solution:**

$f(x) = \frac{5^x}{5^x + 5}$ ...(i) &nbsp;&nbsp; $f(2 - x) = \frac{5^{2-x}}{5^{2-x} + 5}$

$f(2 - x) = \frac{5}{5^x + 5}$ ......(2)

Adding equation (i) and (ii)

$f(x) + f(2 - x) = 1$

$f\left(\frac{1}{20}\right) + f\left(\frac{39}{20}\right) = 1$

$f\left(\frac{2}{20}\right) + f\left(\frac{38}{20}\right) = 1$

$\vdots$

$f\left(\frac{19}{20}\right) + f\left(\frac{21}{20}\right) = 1$

and $f\left(\frac{20}{20}\right) = f(1) = \frac{1}{2}$

$\Rightarrow 19 + \frac{1}{2} \Rightarrow \frac{39}{2}$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 7

Let $\alpha$ and $\beta$ be the roots of $x^2 - 6x - 2 = 0$. If $a_n = \alpha^n - \beta^n$ for $n \ge 1$, then the value of $\frac{a_{10} - 2a_8}{3a_9}$ is

- **(A)** 1
- **(B)** 4
- **(C)** 2 ✅
- **(D)** 3

**Answer:** C

**Solution:**

$x^2 - 6x - 2 = 0$ has roots $\alpha, \beta$: &nbsp; $\alpha + \beta = 6$, &nbsp; $\alpha\beta = -2$

and $\alpha^2 - 6\alpha - 2 = 0 \Rightarrow \alpha^2 - 2 = 6\alpha$

$\beta^2 - 6\beta - 2 = 0 \Rightarrow \beta^2 - 2 = 6\beta$

Now $\frac{a_{10} - 2a_8}{3a_9} = \frac{(\alpha^{10} - \beta^{10}) - 2(\alpha^8 - \beta^8)}{3(\alpha^9 - \beta^9)}$

$= \frac{(\alpha^{10} - 2\alpha^8) - (\beta^{10} - 2\beta^8)}{3(\alpha^9 - \beta^9)}$

$= \frac{\alpha^8(\alpha^2 - 2) - \beta^8(\beta^2 - 2)}{3(\alpha^9 - \beta^9)}$

$= \frac{\alpha^8(6\alpha) - \beta^8(6\beta)}{3(\alpha^9 - \beta^9)} = \frac{6(\alpha^9 - \beta^9)}{3(\alpha^9 - \beta^9)} = 2$


---

## Q12 · Complex Numbers and Quadratic Equations · OK · PDF page 7

If $\alpha, \beta \in R$ are such that $1 - 2i$ (here $i^2 = -1$) is a root of $z^2 + \alpha z + \beta = 0$, then $(\alpha - \beta)$ is equal to:

- **(A)** 7
- **(B)** -7 ✅
- **(C)** -3
- **(D)** 3

**Answer:** B

**Solution:**

$\alpha, \beta \in R$

$\Rightarrow$ roots are $1 - 2i$ & $1 + 2i$

sum of roots $-\alpha = 2$ and product of roots $\beta = 1 + 4 = 5$


---

## Q13 · Integrals · OK · PDF page 8

If $I_n = \int_{\pi/4}^{\pi/2} \cot^n x\,dx$, then:

- **(A)** $I_2 + I_4,\ I_3 + I_5,\ I_4 + I_6$ are in A.P
- **(B)** $\frac{1}{I_2 + I_4},\ \frac{1}{I_3 + I_5},\ \frac{1}{I_4 + I_6}$ are in A.P. ✅
- **(C)** $\frac{1}{I_2 + I_4},\ \frac{1}{I_3 + I_5},\ \frac{1}{I_4 + I_6}$ are in G.P.
- **(D)** $I_2 + I_4,\ (I_3 + I_5)^2,\ I_4 + I_6$ are in G.P.

**Answer:** B

**Solution:**

$I_{n+2} + I_n = \int_{\pi/4}^{\pi/2} \cot^n x \cdot \operatorname{cosec}^2 x\,dx = \left[\frac{-(\cot x)^{n+1}}{n + 1}\right]_{\pi/4}^{\pi/2}$

$I_{n+2} + I_n = \frac{1}{n + 1}$

$I_2 + I_4 = \frac{1}{3},\ I_3 + I_5 = \frac{1}{4},\ I_4 + I_6 = \frac{1}{5}$


---

## Q14 · Straight Lines · OK · PDF page 8

If the curve $x^2 + 2y^2 = 2$ intersects the line $x + y = 1$ at two points P and Q, then the angle subtended by the line segment PQ at the origin is:

- **(A)** $\frac{\pi}{2} - \tan^{-1}\left(\frac{1}{3}\right)$
- **(B)** $\frac{\pi}{2} + \tan^{-1}\left(\frac{1}{4}\right)$ ✅
- **(C)** $\frac{\pi}{2} - \tan^{-1}\left(\frac{1}{4}\right)$
- **(D)** $\frac{\pi}{2} + \tan^{-1}\left(\frac{1}{3}\right)$

**Answer:** B

> ⚠️ The solution prints the curve as x^2 + 2y^2 = 1 in its first line, but uses x^2 + 2y^2 = 2 afterwards; the question has x^2 + 2y^2 = 2.

**Solution:**

$x^2 + 2y^2 = 1$ ..........(1)

$x + y = 1$ ..........(2)

<img src="images/jeemain-2021-02-25-s2-mat-q14/1.png" alt="The ellipse x squared plus 2y squared equals 2 with the line x plus y equals 1 cutting it at P (0, 1) and Q below the x-axis near (root 2, 0), and the angle theta at the origin between OP and OQ">

use, homogenization

$x^2 + 2y^2 = 2(x + y)^2$

$x^2 + 4xy = 0$

lines $x = 0,\ y = \frac{-1}{4}x$

so, $\theta = \frac{\pi}{2} + \tan^{-1}\left(\frac{1}{4}\right)$


---

## Q15 · Application of Derivatives · OK · PDF page 9

The shortest distance between the line $x - y = 1$ and the curve $x^2 = 2y$ is:

- **(A)** $\frac{1}{\sqrt{2}}$
- **(B)** $\frac{1}{2\sqrt{2}}$ ✅
- **(C)** $\frac{1}{2}$
- **(D)** 0

**Answer:** B

**Solution:**

Shortest distance must be along common normal

<img src="images/jeemain-2021-02-25-s2-mat-q15/1.png" alt="The parabola x squared equals 2y opening upwards and the line x minus y equals 1; the common normal of length D joins the point (h, h squared over 2) on the parabola to the line">

$m_1$ (slope of line $x - y = 1$) $= 1 \Rightarrow$ slope of perpendicular line $= -1$

$m_2 = \frac{2x}{2} = x \Rightarrow m_2 = h \Rightarrow$ slope of normal $-\frac{1}{h}$

$-\frac{1}{h} = -1 \Rightarrow h = 1$

so point is $\left(1, \frac{1}{2}\right)$

$D = \left|\frac{1 - \frac{1}{2} - 1}{\sqrt{1 + 1}}\right| = \frac{1}{2\sqrt{2}}$


---

## Q16 · Three Dimensional Geometry · OK · PDF page 10

A plane passes through the points $A(1, 2, 3)$, $B(2, 3, 1)$ and $C(2, 4, 2)$. If O is the origin and P is $(2, -1, 1)$, then the projection of $\overrightarrow{OP}$ on this plane is of length:

- **(A)** $\sqrt{\frac{2}{7}}$
- **(B)** $\sqrt{\frac{2}{5}}$
- **(C)** $\sqrt{\frac{2}{3}}$
- **(D)** $\sqrt{\frac{2}{11}}$ ✅

**Answer:** D

**Solution:**

Normal of plane $\vec{n} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & -2 \\ 1 & 2 & -1 \end{vmatrix} = 3\hat{i} - \hat{j} + \hat{k}$

<img src="images/jeemain-2021-02-25-s2-mat-q16/1.png" alt="Right triangle with O at the lower left, the normal n drawn vertically upward from the foot of the perpendicular, P at the top, and the angle theta marked at P between OP and n">

$\overrightarrow{OP} = 2\hat{i} - \hat{j} + \hat{k}$

$\cos\theta = \frac{6 + 1 + 1}{\sqrt{6}\sqrt{11}} = \frac{8}{\sqrt{11}} \cdot \frac{1}{\sqrt{6}}$

$\sin\theta = \sqrt{\frac{2}{66}}$

Projection of $\overrightarrow{OP}$ on plane $= |\overrightarrow{OP}|\sin\theta$

$= \sqrt{6} \times \sqrt{\frac{2}{66}} = \sqrt{\frac{2}{11}}$


---

## Q17 · Conic Sections · OK · PDF page 11

A hyperbola passes through the foci of the ellipse $\frac{x^2}{25} + \frac{y^2}{16} = 1$ and its transverse and conjugate axes coincide with major and minor axes of the ellipse, respectively. If the product of their eccentricities is one, then the equation of the hyperbola is:

- **(A)** $\frac{x^2}{9} - \frac{y^2}{4} = 1$
- **(B)** $x^2 - y^2 = 9$
- **(C)** $\frac{x^2}{9} - \frac{y^2}{25} = 1$
- **(D)** $\frac{x^2}{9} - \frac{y^2}{16} = 1$ ✅

**Answer:** D

**Solution:**

$e_1 = \sqrt{1 - \frac{16}{25}} = \frac{3}{5}$

Foci $= (\pm 3, 0)$

Let equation of hyperbola be $\frac{x^2}{A^2} - \frac{y^2}{B^2} = 1$

$A^2 = 9,\ A = 3,\ e_2 = \frac{5}{3}$

$(e_2)^2 = 1 + \frac{B^2}{A^2}$

$\frac{25}{9} = 1 + \frac{B^2}{9} \Rightarrow B^2 = 16$

Ans. $\frac{x^2}{9} - \frac{y^2}{16} = 1$


---

## Q18 · Inverse Trigonometric Functions · OK · PDF page 11

$\operatorname{cosec}\left[2\cot^{-1}(5) + \cos^{-1}\left(\frac{4}{5}\right)\right]$ is equal to

- **(A)** $\frac{56}{33}$
- **(B)** $\frac{65}{56}$ ✅
- **(C)** $\frac{65}{33}$
- **(D)** $\frac{75}{56}$

**Answer:** B

**Solution:**

$\operatorname{cosec}\left(2\cot^{-1}(5) + \cos^{-1}(4/5)\right)$

$= \operatorname{cosec}\left(2\tan^{-1}\left(\frac{1}{5}\right) + \cos^{-1}\left(\frac{4}{5}\right)\right)$

$= \operatorname{cosec}\left(\tan^{-1}\left(\frac{2\left(\frac{1}{5}\right)}{1 - \left(\frac{1}{5}\right)^2}\right) + \cos^{-1}\left(\frac{4}{5}\right)\right)$

$= \operatorname{cosec}\left(\tan^{-1}\left(\frac{5}{12}\right) + \cos^{-1}\left(\frac{4}{5}\right)\right)$

$= \operatorname{cosec}(\theta + \phi)$ &nbsp;&nbsp; Let $\tan^{-1}(5/12) = \theta$

$= \frac{1}{\sin\theta\cos\phi + \cos\theta\sin\phi}$ &nbsp;&nbsp; $\sin\theta = \frac{5}{13},\ \cos\theta = \frac{12}{13}$

$= \frac{1}{\frac{5}{13} \cdot \frac{4}{5} + \frac{12}{13} \cdot \frac{3}{5}}$ &nbsp;&nbsp; and $\cos^{-1}\left(\frac{4}{5}\right) = \phi$

$= \frac{65}{56}$ &nbsp;&nbsp; $\cos\phi = \frac{4}{5}$ and $\sin\phi = \frac{3}{5}$


---

## Q19 · Trigonometric Functions · OK · PDF page 12

If $0 \lt x, y \lt \pi$ and $\cos x + \cos y - \cos(x + y) = \frac{3}{2}$, then $\sin x + \cos y$ is equal to:

- **(A)** $\frac{\sqrt{3}}{2}$
- **(B)** $\frac{1 + \sqrt{3}}{2}$ ✅
- **(C)** $\frac{1 - \sqrt{3}}{2}$
- **(D)** $\frac{1}{2}$

**Answer:** B

**Solution:**

$2\cos\left(\frac{x + y}{2}\right)\cos\left(\frac{x - y}{2}\right) - \left[2\cos^2\left(\frac{x + y}{2}\right) - 1\right] = \frac{3}{2}$

$2\cos\left(\frac{x + y}{2}\right)\left[\cos\left(\frac{x - y}{2}\right) - \cos\left(\frac{x + y}{2}\right)\right] = \frac{1}{2}$

$\Rightarrow$ Let $\cos\left(\frac{x + y}{2}\right) = \alpha,\ \cos\left(\frac{x - y}{2}\right) = \beta$

$\Rightarrow 2\alpha\beta - 2\alpha^2 = \frac{1}{2}$

$\Rightarrow 4\alpha^2 - 4\alpha\beta + 1 = 0$

$\Rightarrow 4\alpha^2 - 4\alpha\beta + \beta^2 + 1 - \beta^2 = 0$

$\Rightarrow (2\alpha - \beta)^2 + (1 - \beta^2) = 0$

$\Rightarrow \left(2\cos\left(\frac{x + y}{2}\right) - \cos\left(\frac{x - y}{2}\right)\right)^2 + \left(1 - \cos^2\left(\frac{x - y}{2}\right)\right) = 0$ &nbsp; (each term $\ge 0$)

$\because -\frac{\pi}{2} \lt \frac{x - y}{2} \lt \frac{\pi}{2}$

$\Rightarrow 2\cos\left(\frac{x + y}{2}\right) = \cos\left(\frac{x - y}{2}\right)$ and $\cos^2\left(\frac{x - y}{2}\right) = 1$

$\Rightarrow x = y$

so $2\cos\left(\frac{2x}{2}\right) = \cos 0$

$\cos x = \frac{1}{2}$

$\Rightarrow x = y = 60^\circ$


---

## Q20 · Integrals · OK · PDF page 13

$\lim_{n \to \infty}\left[\frac{1}{n} + \frac{n}{(n + 1)^2} + \frac{n}{(n + 2)^2} + \ldots\ldots\ldots\ldots + \frac{n}{(2n - 1)^2}\right]$ is equal to

- **(A)** $\frac{1}{2}$ ✅
- **(B)** $\frac{1}{4}$
- **(C)** 1
- **(D)** $\frac{1}{3}$

**Answer:** A

**Solution:**

$\lim_{n \to \infty}\sum_{r=0}^{n-1}\frac{n}{(n + r)^2} = \int_0^1\frac{dx}{(1 + x)^2}$

$= -\left[\frac{1}{1 + x}\right]_0^1 \Rightarrow -\left[\frac{1}{2} - 1\right] = \frac{1}{2}$


---

## Q21 · Three Dimensional Geometry · OK · PDF page 13

A line '$\ell$' passing through origin is perpendicular to the lines

$\ell_1: \vec{r} = (3 + t)\hat{i} + (-1 + 2t)\hat{j} + (4 + 2t)\hat{k}$

$\ell_2: \vec{r} = (3 + 2s)\hat{i} + (3 + 2s)\hat{j} + (2 + s)\hat{k}$

If the co-ordinates of the point in the first octant on '$\ell_2$' at a distance of $\sqrt{17}$ from the point of intersection of '$\ell$' and '$\ell_1$' are (a, b, c), then 18(a + b + c) is equal to \_\_\_\_\_\_\_


**Answer:** 44 (± 0)

**Solution:**

$\ell_1: \vec{r} = (3 + t)\hat{i} + (-1 + 2t)\hat{j} + (4 + 2t)\hat{k}$

$\ell_2: \vec{r} = (3 + 2s)\hat{i} + (3 + 2s)\hat{j} + (2 + s)\hat{k}$

$\ell_1 \to \frac{x - 3}{1} = \frac{y + 1}{2} = \frac{z - 4}{2}$

$\ell_2 \to \frac{x - 3}{2} = \frac{y - 3}{2} = \frac{z - 2}{1}$

$\because$ Line $\ell$ is perpendicular to both $\ell_1$ and $\ell_2$ and passes through origin

$\therefore$ Line $\ell: \frac{x}{-2} = \frac{y}{3} = \frac{z}{-2} = \mu$

for intersection of $\ell$ and $\ell_1$

$3 + t = -2\mu,\ -1 + 2t = 3\mu,\ 4 + 2t = -2\mu$

$\Rightarrow t = -1,\ \mu = -1$

(i) Point of intersection of $\ell$ and $\ell_1$ is $(2, -3, 2)$

(ii) Point on $\ell_2$ $(3 + 2s, 3 + 2s, 2 + s)$

Distance between (i) and (ii) is $\sqrt{17}$

so, $(2s + 1)^2 + (2s + 6)^2 + (s)^2 = 17$

$s = -2,\ \frac{-10}{9}$

($s = -2$ neglected, because point lies in first octant)

Accordingly, $a = 3 - \frac{20}{9} = \frac{7}{9},\ b = 3 - \frac{20}{9} = \frac{7}{9},\ c = 2 - \frac{10}{9} = \frac{8}{9}$

$18(a + b + c) = 44$


---

## Q22 · Binomial Theorem · OK · PDF page 14

If the remainder when x is divided by 4 is 3, then the remainder when $(2020 + x)^{2022}$ is divided by 8 is \_\_\_\_\_\_\_


**Answer:** 1 (± 0)

**Solution:**

$x = 4k + 3$, where $k \in W$

So, $(2024 + 4k - 1)^{2022}$

$= (4\lambda - 1)^{2022}$

$= {}^{2022}C_0(4\lambda)^{2022} - \ldots\ldots\ldots - {}^{2022}C_{2021}(4\lambda) + 1$

a natural no. multiple of 8

$= 8\mu + 1$

$\therefore$ Remainder is 1.


---

## Q23 · Application of Derivatives · OK · PDF page 14

If the curves $x = y^4$ and $xy = k$ cut at right angles, then $(4k)^6$ is equal to \_\_\_\_\_\_\_


**Answer:** 4 (± 0)

**Solution:**

$4y^3\frac{dy}{dx} = 1$ &nbsp; & &nbsp; $x\frac{dy}{dx} + y = 0$

$m_1 = \frac{1}{4y^3}$

$\frac{dy}{dx} = \frac{-y}{x} = m_2$

$m_1 m_2 = -1$

$\frac{1}{4y^3} \times \frac{-y}{x} = -1$ &nbsp; $\because x = y^4$

$\frac{1}{4 \cdot y^6} = 1$ and $xy = k$

$y^6 = \frac{1}{4}$ &nbsp;&nbsp; $\Rightarrow k = y^5$

$\Rightarrow k^6 = y^{30}$

$\Rightarrow k^6 = \left(\frac{1}{4}\right)^5$

$\therefore (4k)^6 = 4^6 \times k^6 = 4$


---

## Q24 · Differential Equations · OK · PDF page 15

If the curve $y = y(x)$ represented by the solution of the differential equation $(2xy^2 - y)dx + x\,dy = 0$, passes through the intersection of the lines, $2x - 3y = 1$ and $3x + 2y = 8$ then $|y(1)|$ is equal to \_\_\_\_\_


**Answer:** 1 (± 0)

**Solution:**

$\frac{-1}{y^2}\frac{dy}{dx} = \frac{-1}{xy} + 2$

put $\frac{1}{y} = t$

$\Rightarrow \frac{dt}{dx} + \frac{t}{x} = 2$

I.F. $= e^{\int \frac{1}{x}dx} = x$

$tx = \int 2x\,dx = x^2 + c$

$\frac{x}{y} = x^2 + c$

$(2, 1)$ is the intersection point of $2x - 3y = 1$ and $3x + 2y = 8$.

So, $c = -2$

for $y(1)$,

$(1)^2 y(1) - 1 - 2y(1) = 0$

$= y(1) = -1$

Ans. $|y(1)| = 1$


---

## Q25 · Binomial Theorem · OK · PDF page 16

The total number of two digit numbers 'n', such that $3^n + 7^n$ is a multiple of 10, is \_\_\_\_\_\_\_


**Answer:** 45 (± 0)

**Solution:**

$\because 7^n = (10 - 3)^n = 10K + (-3)^n$

$\therefore 7^n + 3^n = 10K + (-3)^n + 3^n$ &nbsp; gives $10K$ if n = odd, and $10K + 2 \cdot 3^n$ if n = even. Let $n = 2t;\ t \in N$

$\therefore 3^n = 3^{2t} = (10 - 1)^t$

$= 10p + (-1)^t$

$= 10p \pm 1$

$\therefore$ if n = even then $7^n + 3^n$ will not be divisible by 10

So if n is odd then only $7^n + 3^n$ will be divisible by 10

$\therefore n = 11, 13, 15, \ldots\ldots, 99$

$\therefore$ Ans. 45


---

## Q26 · Limits and Derivatives · OK · PDF page 16

If $\lim_{x \to 0}\frac{ax - (e^{4x} - 1)}{ax(e^{4x} - 1)}$ exists and is equal to b, then the value of $a - 2b$ is \_\_\_\_\_\_\_


**Answer:** 5 (± 0)

**Solution:**

$\lim_{x \to 0}\frac{ax - (e^{4x} - 1)}{ax(e^{4x} - 1)}$

Appling L' Hospital Rule

$\lim_{x \to 0}\frac{a - 4e^{4x}}{a(e^{4x} - 1) + ax(4e^{4x})}$ &nbsp;&nbsp; So, $a = 4$

Appling L' Hospital Rule

$\lim_{x \to 0}\frac{-16e^{4x}}{a(4e^{4x}) + a(4e^{4x}) + ax(16e^{4x})}$

$\frac{-16}{4a + 4a} = \frac{-16}{32} = -\frac{1}{2} = b$

$a - 2b = 4 - 2\left(\frac{-1}{2}\right) = 4 + 1 = 5$


---

## Q27 · Continuity and Differentiability · OK · PDF page 16

A function f is defined on $[-3, 3]$ as

$f(x) = \begin{cases} \min\{|x|,\ 2 - x^2\} & -2 \le x \le 2 \\ [|x|] & 2 \lt |x| \le 3 \end{cases}$

where $[x]$ denotes the greatest integer $\le x$. The number of points, where f is not differentiable in $(-3, 3)$ is \_\_\_\_\_\_\_


**Answer:** 5 (± 0)

**Solution:**

<img src="images/jeemain-2021-02-25-s2-mat-q27/1.png" alt="Graph of f on [-3, 3]: between -2 and 2 a curve made of the lines y = |x| and the arcs of 2 minus x squared, with peaks at x = plus and minus 1 and 0 at x = 0, falling to -2 at the ends; outside, horizontal steps at height 2 with open and filled end points, and dashed guide lines at x = -3, -2, 2, 3">

Number of points of non-differentiability in $(-3, 3) = 5$


---

## Q28 · Conic Sections · OK · PDF page 17

A line is a common tangent to the circle $(x - 3)^2 + y^2 = 9$ and the parabola $y^2 = 4x$. If the two points of contact (a, b) and (c, d) are distinct and lie in the first quadrant, then $2(a + c)$ is equal to \_\_\_\_\_\_\_


**Answer:** 9 (± 0)

**Solution:**

<img src="images/jeemain-2021-02-25-s2-mat-q28/1.png" alt="The circle with centre (3, 0) passing through the origin and the parabola y squared equals 4x, with a common tangent touching the circle at A(a, b) and the parabola at B(c, d) in the first quadrant">

$y^2 = 4x$

$T_1 \to y = mx + 1/m$

$\left|\frac{3m + 1/m}{\sqrt{1 + m^2}}\right| = 3$

$m = \pm\frac{1}{\sqrt{3}}$

$\left(m = -\frac{1}{\sqrt{3}}\right)$ rejected

Equation of tangent is $y = \frac{1}{\sqrt{3}}x + \sqrt{3}$

Tangent at (c, d) to $y^2 = 4x$ is,

$yd = 2(x + c)$

On comparing the above two equations of tangents, we get c = 3

Also,

tangent at (a, b) to the given circle is : $yb = x(3 - a) + 3a$

On comparing the equation of tangents, we get $a = \frac{3}{2}$

Ans. $2(a + c) = 9$


---

## Q29 · Vector Algebra · OK · PDF page 18

Let $\vec{a} = \hat{i} + \alpha\hat{j} + 3\hat{k}$ and $\vec{b} = 3\hat{i} - \alpha\hat{j} + \hat{k}$. If the area of the parallelogram whose adjacent sides are represented by the vectors $\vec{a}$ and $\vec{b}$ is $8\sqrt{3}$ square units, then $\vec{a} \cdot \vec{b}$ is equal to \_\_\_\_\_\_\_


**Answer:** 2 (± 0)

**Solution:**

$|\vec{a} \times \vec{b}| = 8\sqrt{3}$ and $\vec{a} \times \vec{b} = (\hat{i} + \alpha\hat{j} + 3\hat{k}) \times (3\hat{i} - \alpha\hat{j} + \hat{k})$

$= (4\alpha\hat{i} + 8\hat{j} - 4\alpha\hat{k})$

$|\vec{a} \times \vec{b}| = |4\alpha\hat{i} + 8\hat{j} - 4\alpha\hat{k}| = \sqrt{32\alpha^2 + 64}$

$8\sqrt{3} = \sqrt{32\alpha^2 + 64}$

$\Rightarrow \alpha^2 = 4$

So, $\vec{a} \cdot \vec{b} = 3 - \alpha^2 + 3 = 6 - 4 = 2$.


---

## Q30 · Integrals · OK · PDF page 18

The value of $\int_{-2}^{2}|3x^2 - 3x - 6|\,dx$ is \_\_\_\_\_\_\_


**Answer:** 19 (± 0)

**Solution:**

$3\int_{-2}^{2}|x^2 - x - 2|\,dx$ &nbsp;&nbsp; $x^2 - x - 2 = (x - 2)(x + 1)$

$= 3\left\{\int_{-2}^{-1}(x^2 - x - 2)dx + \int_{-1}^{2}(-x^2 + x + 2)dx\right\}$

$= 3\left[\left(\frac{x^3}{3} - \frac{x^2}{2} - 2x\right)\Big|_{-2}^{-1} - \left(\frac{x^3}{3} - \frac{x^2}{2} - 2x\right)\Big|_{-1}^{2}\right]$

$= 19$
