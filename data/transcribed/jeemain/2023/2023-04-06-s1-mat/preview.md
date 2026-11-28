# 6 Apr 2023 Shift 1 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-04-06-s1/resonance_mathematics-v1.pdf`


---

## Q1 · Sets · OK · PDF page 2

Let $A = \{x \in R : [x + 3] + [x + 4] \le 3\}$, $B = \left\lbrace x \in R : 3^x\left(\sum_{r=1}^{\infty}\frac{3}{10^r}\right)^{x-3} \lt 3^{-3x}\right\rbrace$, where $[t]$ denotes greatest integer functions. Then

- **(A)** $A = B$ ✅
- **(B)** $A \subset B,\ A \ne B$
- **(C)** $B \subset A,\ A \ne B$
- **(D)** $A \cap B = \phi$

**Answer:** A

**Solution:**

$A = \{x \in R : [x + 3] + [x + 4] \le 3\}$

$[x] + 3 + [x] + 4 \le 3$

$[x] \le -2 \Rightarrow x \in (-\infty, -1)$

$B = \left\lbrace x \in R : 3^x\left(\sum_{r=1}^{\infty}\frac{3}{10^r}\right)^{x-3} \lt 3^{-3x}\right\rbrace$

$3^x\left(3\left(\frac{1}{10} + \frac{1}{10^2} + \ldots\right)\right)^{x-3} \lt 3^{-3x}$

$\left(3\left(\frac{\frac{1}{10}}{1 - \frac{1}{10}}\right)\right)^{x-3} \lt 3^{-4x}$

$3^{3-x} \lt 3^{-4x}$

$3 - x \lt -4x$

$3x \lt -3 \Rightarrow x \lt -1$

$A = B$


---

## Q2 · Integrals · OK · PDF page 2

$I(x) = \int \frac{x^2(x\sec^2 x + \tan x)}{(x\tan x + 1)^2}dx$. If $I(0) = 0$, then $I\left(\frac{\pi}{4}\right)$ is equal to

- **(A)** $\log_e\frac{(\pi + 4)^2}{32} - \frac{\pi^2}{4(\pi + 4)}$ ✅
- **(B)** $\log_e\frac{(\pi + 4)^2}{16} + \frac{\pi^2}{4(\pi + 4)}$
- **(C)** $\log_e\frac{(\pi + 4)^2}{32} + \frac{\pi^2}{4(\pi + 4)}$
- **(D)** $\log_e\frac{(\pi + 4)^2}{16} - \frac{\pi^2}{4(\pi + 4)}$

**Answer:** A

**Solution:**

$I(x) = \int \frac{x^2(x\sec^2 x + \tan x)}{(x\tan x + 1)^2}dx$

$\because \frac{d}{dx}(x\tan x + 1) = (x\sec^2 x + \tan x)$

$\therefore I(x) = x^2\left(\frac{-1}{x\tan x + 1}\right) + 2\int \frac{x}{x\tan x + 1}dx$

$= \frac{-x^2}{x\tan x + 1} + 2\int \frac{x\cos x}{(x\sin x + \cos x)}dx$

$= \frac{-x^2}{(x\tan x + 1)} + 2\ln|x\sin x + \cos x| + c$

$I(0) = 0 \Rightarrow C = 0$

$I(\pi/4) = \ln\left(\frac{(\pi + 4)^2}{32}\right) - \frac{\pi^2}{4(\pi + 4)}$

Correct option (1)


---

## Q3 · Statistics · OK · PDF page 3

The mean and variance of a set of 15 numbers are 12 and 14 respectively. The mean and variance of another set of 15 numbers are 14 and $\sigma^2$ respectively. If the variance of all the 30 numbers in the two sets is 13, then $\sigma^2$ is equal to

- **(A)** 11
- **(B)** 12
- **(C)** 10 ✅
- **(D)** 9

**Answer:** C

**Solution:**

$\bar{x}_1 = 12$, $\bar{x}_2 = 14$, $\sigma_1^2 = 14$, $\sigma_2^2 = \sigma^2$

$n_1 = 15,\ n_2 = 15$

variance of 30 number $= \frac{n_1\sigma_1^2 + n_2\sigma_2^2}{n_1 + n_2} + \frac{n_1 n_2(\bar{x}_1 - \bar{x}_2)^2}{(n_1 + n_2)^2}$

$13 = \frac{14 + \sigma^2}{2} + \frac{(12 - 14)^2}{4}$

$24 = 14 + \sigma^2 \Rightarrow \sigma^2 = 10$


---

## Q4 · Limits and Derivatives · OK · PDF page 3

Let $a_1, a_2, a_3, \ldots\ldots, a_n$, be n positive consecutive terms of an arithmetic progression. If $d > 0$ is its common difference, then $\lim_{n \to \infty}\sqrt{\frac{d}{n}}\left(\frac{1}{\sqrt{a_1} + \sqrt{a_2}} + \ldots\ldots + \frac{1}{\sqrt{a_{n-1}} + \sqrt{a_n}}\right)$ is

- **(A)** $\frac{1}{\sqrt{d}}$
- **(B)** $\sqrt{d}$
- **(C)** 0
- **(D)** 1 ✅

**Answer:** D

**Solution:**

$\left(\frac{1}{\sqrt{a_1} + \sqrt{a_2}} + \frac{1}{\sqrt{a_2} + \sqrt{a_3}} + \ldots + \frac{1}{\sqrt{a_{n-1}} + \sqrt{a_n}}\right)$

$= \left(\frac{\sqrt{a_2} - \sqrt{a_1}}{a_2 - a_1} + \frac{\sqrt{a_3} - \sqrt{a_2}}{a_3 - a_2} + \frac{\sqrt{a_4} - \sqrt{a_3}}{a_4 - a_3} + \ldots + \frac{\sqrt{a_n} - \sqrt{a_{n-1}}}{a_n - a_{n-1}}\right)$

$= \frac{1}{d}\left(\sqrt{a_n} - \sqrt{a_1}\right)$

$\therefore \lim_{n \to \infty}\sqrt{\frac{d}{n}}\left(\frac{1}{\sqrt{a_1} + \sqrt{a_2}} + \frac{1}{\sqrt{a_2} + \sqrt{a_3}} + \ldots + \frac{1}{\sqrt{a_{n-1}} + \sqrt{a_n}}\right)$

$= \lim_{n \to \infty}\sqrt{\frac{d}{n}}\left(\frac{\sqrt{a_n} - \sqrt{a_1}}{d}\right)$

$= \lim_{n \to \infty}\left(\frac{\sqrt{a_1 + (n - 1)d} - \sqrt{a_1}}{\sqrt{n}\sqrt{d}}\right) = \lim_{n \to \infty}\left(\sqrt{\frac{a_1}{nd} + \left(1 - \frac{1}{n}\right)} - \sqrt{\frac{a_1}{nd}}\right)$

$= 1$


---

## Q5 · Trigonometric Functions · OK · PDF page 4

From the top A of a vertical wall AB of height 30m, the angles of depression of the top P and bottom Q of a vertical tower PQ are $15^\circ$ and $60^\circ$ respectively, B and Q are on the same horizontal level. If C is a point on AB such that CB = PQ, then the area (in $\text{m}^2$) of the quadrilateral BCPQ is equal to

- **(A)** $300(\sqrt{3} + 1)$
- **(B)** $200(3 - \sqrt{3})$
- **(C)** $600(\sqrt{3} - 1)$ ✅
- **(D)** $300(\sqrt{3} - 1)$

**Answer:** C

**Solution:**

<img src="images/jeemain-2023-04-06-s1-mat-q5/1.png" alt="Vertical wall AB with C on it, and tower PQ with CP horizontal; A is the top of the wall, angle of depression 15 degrees to P and 60 degrees to Q, AC = 30 - h, CB = PQ = h, AP meets the horizontal through C and AQ at the point x">

$\tan 15^\circ = \frac{30 - h}{x}$

$\tan 60^\circ = \frac{30}{x} \Rightarrow x = \frac{30}{\sqrt{3}}$

$\frac{2 - \sqrt{3}}{\sqrt{3}} = \frac{30 - h}{30} \Rightarrow 30\left(\frac{2 - \sqrt{3}}{\sqrt{3}}\right) = 30 - h$

$h = 30 - 30 \times \frac{2}{\sqrt{3}} + 30 = 60 - \frac{60}{\sqrt{3}}$

Area $= \frac{30(60)(\sqrt{3} - 1)}{3} = 600(\sqrt{3} - 1)$


---

## Q6 · Sets · OK · PDF page 4

Statement $(P \Rightarrow Q) \wedge (R \Rightarrow Q)$ is logically equivalent to :

- **(A)** $(P \Rightarrow R) \wedge (Q \Rightarrow R)$
- **(B)** $(P \Rightarrow R) \vee (Q \Rightarrow R)$
- **(C)** $(P \wedge R) \Rightarrow Q$
- **(D)** $(P \vee R) \Rightarrow Q$ ✅

**Answer:** D

**Solution:**

$(\sim P \vee Q) \wedge (\sim R \vee Q)$

$\equiv (\sim P \wedge \sim R) \vee Q$

$\equiv \sim(P \vee R) \vee Q$

$\equiv (P \vee R) \Rightarrow Q$


---

## Q7 · Sequences and Series · OK · PDF page 5

Sum of the first 20 terms of the series : $5 + 11 + 19 + 29 + 41 + \ldots\ldots\ldots$ is

- **(A)** 3520 ✅
- **(B)** 3420
- **(C)** 3450
- **(D)** 3250

**Answer:** A

**Solution:**

<table><tr><td>Series</td><td>5,</td><td>11,</td><td>19,</td><td>29,</td><td>41</td></tr><tr><td>First differences</td><td></td><td>6</td><td>8</td><td>10</td><td>12</td></tr><tr><td>Second differences</td><td></td><td></td><td>2</td><td>2</td><td>2</td></tr></table>

$T_n = an^2 + bn + c$

$T_1 = a + b + c = 5$ ...... (1)

$T_2 = 4a + 2b + c = 11$ ...... (2)

$T_3 = 9a + 3b + c = 19$ .... (3)

eq. (2) – eq. (1)

$3a + b = 6$ .....(4)

eq. (3) – eq. (2)

$5a + b = 8$ .....(5)

eq (5) – eq(4)

$2a = 2 \Rightarrow a = 1,\ b = 3,\ c = 1$

$T_n = n^2 + 3n + 1$

$S_{20} = \sum_{n=1}^{20}(n^2 + 3n + 1) = \frac{20 \cdot 21 \cdot 41}{6} + 3 \cdot \frac{20 \cdot 21}{2} + 20 = 3520$


---

## Q8 · Complex Numbers and Quadratic Equations · OK · PDF page 5

The sum of all the roots of the equation $|x^2 - 8x + 15| - 2x + 7 = 0$ is :

- **(A)** $11 + \sqrt{3}$
- **(B)** $9 + \sqrt{3}$ ✅
- **(C)** $9 - \sqrt{3}$
- **(D)** $11 - \sqrt{3}$

**Answer:** B

**Solution:**

$|x^2 - 8x + 15| - 2x + 7 = 0$

$|(x - 3)(x - 5)| - 2x + 7 = 0$

Case-I : If $x \in (-\infty, 3] \cup [5, \infty)$

$x^2 - 8x + 15 - 2x + 7 = 0$

$x^2 - 10x + 22 = 0$

$x = \frac{10 \pm \sqrt{12}}{2} = 5 \pm \sqrt{3}$

$\therefore x = 5 + \sqrt{3}$ is accepted

Case-II : If $x \in (3, 5)$

$-x^2 + 8x - 15 - 2x + 7 = 0$

$x^2 - 6x + 8 = 0$

$x = 2, 4 \Rightarrow x = 4$ is only accepted

$\therefore$ Sum of roots $5 + \sqrt{3} + 4 = 9 + \sqrt{3}$


---

## Q9 · Matrices · OK · PDF page 6

Let $A = [a_{ij}]_{2 \times 2}$, where $a_{ij} \ne 0$ for all i, j and $A^2 = I$. Let a be the sum of all diagonal elements of A and $b = |A|$. Then $3a^2 + 4b^2$ is equal to

- **(A)** 4 ✅
- **(B)** 14
- **(C)** 7
- **(D)** 3

**Answer:** A

**Solution:**

Let $A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}$ & $A^2 = I \Rightarrow |A|^2 = 1 \Rightarrow b^2 = 1$

$A^2 = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}\begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}$

$= \begin{bmatrix} a_{11}^2 + a_{12}a_{21} & a_{11}a_{12} + a_{12}a_{22} \\ a_{21}a_{11} + a_{22}a_{21} & a_{21}a_{12} + a_{22}^2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$

$a_{12}(a_{11} + a_{22}) = 0 \Rightarrow a_{11} + a_{22} = a = 0$

$\therefore 3a^2 + 4b^2 = 4$


---

## Q10 · Three Dimensional Geometry · OK · PDF page 6

One vertex of a rectangular parallelepiped is at the origin O and the lengths of its edges along x, y and z axes are 3, 4 and 5 units respectively. Let P be the vertex (3, 4, 5). Then the shortest distance between the diagonal OP and an edge parallel to z axis, not passing through O or P is :

- **(A)** $12\sqrt{5}$
- **(B)** $\frac{12}{5\sqrt{5}}$
- **(C)** $\frac{12}{5}$ ✅
- **(D)** $\frac{12}{\sqrt{5}}$

**Answer:** C

**Solution:**

Eq. of line CD is $\vec{r} = 4\hat{j} + \lambda 5\hat{k}$

Eq. of line OP is $\vec{r} = \mu(3\hat{i} + 4\hat{j} + 5\hat{k})$

S.D. $= \left|\frac{(\vec{a}_1 - \vec{a}_2) \cdot (\vec{b}_1 \times \vec{b}_2)}{|\vec{b}_1 \times \vec{b}_2|}\right| = \frac{\begin{vmatrix} 0 & 4 & 0 \\ 0 & 0 & 5 \\ 3 & 4 & 5 \end{vmatrix}}{\left|\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 0 & 0 & 5 \\ 3 & 4 & 5 \end{vmatrix}\right|}$

<img src="images/jeemain-2023-04-06-s1-mat-q10/1.png" alt="Rectangular box with O at the origin, A(3, 0, 0) on the x-axis, C(0, 4, 0) on the y-axis, E(0, 0, 5) on the z-axis, B(3, 4, 0), F(3, 0, 5), D(0, 4, 5) and the far vertex P(3, 4, 5); the diagonal OP is drawn">

S.D. $= \frac{12}{5}$


---

## Q11 · Determinants · OK · PDF page 7

If the system of equations

$x + y + az = b$

$2x + 5y + 2z = 6$

$x + 2y + 3z = 3$

Has infinitely many solutions, then $2a + 3b$ is equal to

- **(A)** 25
- **(B)** 28
- **(C)** 23 ✅
- **(D)** 20

**Answer:** C

**Solution:**

$\Delta = \begin{vmatrix} 1 & 1 & a \\ 2 & 5 & 2 \\ 1 & 2 & 3 \end{vmatrix} = 1(15 - 4) + 1(2 - 6) + a(4 - 5) = 7 - a$

For Infinite solution $\Delta = 0 \Rightarrow a = 7$

$\Delta_x = \begin{vmatrix} b & 1 & 7 \\ 6 & 5 & 2 \\ 3 & 2 & 3 \end{vmatrix} = b(15 - 4) + 1(6 - 18) + 7(12 - 15) = 11b - 12 - 21 = 11b - 33 = 0$

$\Rightarrow b = 3$

$\Delta_y = \begin{vmatrix} 1 & b & 7 \\ 2 & 6 & 2 \\ 1 & 3 & 3 \end{vmatrix} = 1(18 - 6) + b(2 - 6) + 7(6 - 6)$

$= 12 - 4b = 0 \Rightarrow b = 3$

$\Delta_z = \begin{vmatrix} 1 & 1 & b \\ 2 & 5 & 6 \\ 1 & 2 & 3 \end{vmatrix} = 1(15 - 12) + 1(6 - 6) + b(4 - 5)$

$= 3 - b = 0 \Rightarrow b = 3$

$\therefore 2a + 3b = 14 + 9 = 23$


---

## Q12 · Three Dimensional Geometry · OK · PDF page 7

If the equation of the plane passing through the line of intersection of the planes $2x - y + z = 3$, $4x - 3y + 5z + 9 = 0$ and parallel to the line $\frac{x + 1}{-2} = \frac{y + 3}{4} = \frac{z - 2}{5}$ is $ax + by + cz + 6 = 0$, then $a + b + c$ is equal to

- **(A)** 14 ✅
- **(B)** 15
- **(C)** 13
- **(D)** 12

**Answer:** A

**Solution:**

Equation of family of plane passing through the line of intersection of given planes is

$(2x - y + z - 3) + \lambda(4x - 3y + 5z + 9) = 0$

$(2 + 4\lambda)x - (1 + 3\lambda)y + (1 + 5\lambda)z + (9\lambda - 3) = 0$

parallel to $\frac{x + 1}{-2} = \frac{y + 3}{4} = \frac{z - 2}{5}$

<img src="images/jeemain-2023-04-06-s1-mat-q12/1.png" alt="A plane with a line drawn parallel to it and the normal of the plane perpendicular to the line">

$\therefore -2(2 + 4\lambda) + 4(-1 - 3\lambda) + 5(1 + 5\lambda) = 0$

$-4 - 8\lambda - 4 - 12\lambda + 5 + 25\lambda = 0$

$5\lambda - 3 = 0 \Rightarrow \lambda = \frac{3}{5}$

So, plane is

$5(2x - y + z - 3) + 3(4x - 3y + 5z + 9) = 0$

$22x - 14y + 20z + 12 = 0$

$11x - 7y + 10z + 6 = 0$

$a = 11,\ b = -7,\ c = 10$

$a + b + c = 11 - 7 + 10 = 14$

correct option (1)


---

## Q13 · Straight Lines · OK · PDF page 8

The straight lines $l_1$ and $l_2$ pass through the origin and trisect the line segment of the line L : $9x + 5y = 45$ between the axes. If $m_1$ and $m_2$ are the slopes of the lines $l_1$ and $l_2$ then the point of intersection of the line $y = (m_1 + m_2)x$ with L lies on

- **(A)** $y - 2x = 15$
- **(B)** $6x - y = 15$
- **(C)** $6x + y = 10$
- **(D)** $y - x = 5$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2023-04-06-s1-mat-q13/1.png" alt="Line L: 9x + 5y = 45 meeting the y-axis at B(0, 9) and the x-axis at A(5, 0), with the two lines through the origin cutting it at Q(5/3, 6) and P(10/3, 3), the trisection points">

$m_1 = \frac{3}{(10/3)} = \frac{9}{10}$

$m_2 = \frac{6}{(5/3)} = \frac{18}{5}$

$m_1 + m_2 = \frac{9 + 36}{10} = \frac{45}{10} = \frac{9}{2}$

So, $y = (m_1 + m_2)x$ is $y = \frac{9}{2}x$

Now solving $y = \frac{9}{2}x$ and $9x + 5y = 45$

$\Rightarrow 2y + 5y = 45 \Rightarrow y = \frac{45}{7}$, $x = \frac{10}{7}$

$y - x = \frac{35}{7} = 5$

$\therefore$ correct option (4)


---

## Q14 · Permutations and Combinations · OK · PDF page 9

If ${}^{2n}C_3 : {}^nC_3 = 10 : 1$, then the ratio $(n^2 + 3n) : (n^2 - 3n + 4)$ is

- **(A)** 2:1 ✅
- **(B)** 35:16
- **(C)** 27:11
- **(D)** 65:37

**Answer:** A

**Solution:**

$\frac{2n(2n - 1)(2n - 2)}{n(n - 1)(n - 2)} = \frac{10}{1}$

$\frac{4(2n - 1)}{n - 2} = \frac{10}{1}$

$8n - 4 = 10n - 20 \Rightarrow n = 8$

$\frac{n^2 + 3n}{n^2 - 3n + 4} = \frac{64 + 24}{64 - 24 + 4} = \frac{88}{44} = 2 : 1$


---

## Q15 · Vector Algebra · OK · PDF page 9

Let $\vec{a} = 2\hat{i} + 3\hat{j} + 4\hat{k}$, $\vec{b} = \hat{i} - 2\hat{j} - 2\hat{k}$ and $\vec{c} = -\hat{i} + 4\hat{j} + 3\hat{k}$. If $\vec{d}$ is a vector perpendicular to both $\vec{b}$ and $\vec{c}$ and $\vec{a} \cdot \vec{d} = 18$, then $|\vec{a} \times \vec{d}|^2$ is equal to

- **(A)** 720 ✅
- **(B)** 680
- **(C)** 760
- **(D)** 640

**Answer:** A

**Solution:**

As $\vec{d}$ is perpendicular to both $\vec{b}$ and $\vec{c}$ $\Rightarrow \vec{d} = \lambda(\vec{b} \times \vec{c})$, $\lambda \in R$

$\vec{d} = \lambda\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -2 & -2 \\ -1 & 4 & 3 \end{vmatrix} = \lambda(\hat{i}(2) - \hat{j}(1) + \hat{k}(2))$

$= \lambda(2\hat{i} - \hat{j} + 2\hat{k})$

$\vec{a} \cdot \vec{d} = 18 \Rightarrow |\lambda| = 2$

$(\vec{a} \times \vec{d})^2 = \lambda^2\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 4 \\ 2 & -1 & 2 \end{vmatrix}^2 = 4(10\hat{i} + 4\hat{j} - 8\hat{k})^2$

$= 4(100 + 16 + 64) = 4(180) = 720$


---

## Q16 · Probability · OK · PDF page 9

A pair of dice is thrown 5 times. For each throw, a total of 5 is considered a success. If the probability of at least 4 successes is $\frac{k}{3^{11}}$, then k is equal to

- **(A)** 123 ✅
- **(B)** 164
- **(C)** 82
- **(D)** 75

**Answer:** A

**Solution:**

Let $P$ = probability of getting sum $'5'$ in single throw $= \frac{4}{36} = \frac{1}{9}$

$q = \frac{8}{9}$.

$P(x \ge 4) = P(x = 4) + P(x = 5)$

$= {}^5C_4 P^4 \cdot q + {}^5C_5 \cdot P^5$

$= P^4 \cdot \left(5 \cdot \frac{8}{9} + \frac{1}{9}\right)$

$= \left(\frac{1}{9}\right)^4 \cdot \frac{41}{9} = \frac{41}{3^{10}} = \frac{123}{3^{11}}$

$\therefore$ Correct option (1)


---

## Q17 · Vector Algebra · OK · PDF page 10

Let the position vectors of the points A, B, C and D be $5\hat{i} + 5\hat{j} + 2\lambda\hat{k}$, $\hat{i} + 2\hat{j} + 3\hat{k}$, $-2\hat{i} + \lambda\hat{j} + 4\hat{k}$ and $-\hat{i} + 5\hat{j} + 6\hat{k}$. Let the set $S = \{\lambda \in R :$ the points A, B, C and D are coplanar$\}$. Then $\sum_{\lambda \in S}(\lambda + 2)^2$ is equal to

- **(A)** 41 ✅
- **(B)** $\frac{37}{2}$
- **(C)** 13
- **(D)** 25

**Answer:** A

**Solution:**

$\vec{a} = 5\hat{i} + 5\hat{j} + 2\lambda\hat{k}$

$\vec{b} = \hat{i} + 2\hat{j} + 3\hat{k}$

$\vec{c} = -2\hat{i} + \lambda\hat{j} + 4\hat{k}$

$\vec{d} = -\hat{i} + 5\hat{j} + 6\hat{k}$

$\overrightarrow{BA} \cdot (\overrightarrow{BC} \times \overrightarrow{BD}) = 0$

$\begin{vmatrix} 4 & 3 & 2\lambda - 3 \\ -3 & \lambda - 2 & 1 \\ -2 & 3 & 3 \end{vmatrix} = 0 \Rightarrow \lambda = 2, 3$

$\Sigma(\lambda + 2)^2 = 16 + 25 = 41$

Correct option (1)


---

## Q18 · Integrals · OK · PDF page 10

Let $5f(x) + 4f\left(\frac{1}{x}\right) = \frac{1}{x} + 3,\ x > 0$. Then $18\int_1^2 f(x)dx$ is equal to :

- **(A)** $5\log_e 2 - 3$
- **(B)** $5\log_e 2 + 3$
- **(C)** $10\log_e 2 + 6$
- **(D)** $10\log_e 2 - 6$ ✅

**Answer:** D

**Solution:**

$\because 5f(x) + 4f\left(\frac{1}{x}\right) = \frac{1}{x} + 3$

$5f\left(\frac{1}{x}\right) + 4f(x) = x + 3$

$9f(x) = \frac{5}{x} + 15 - 4x - 12$

$18f(x) = \frac{10}{x} - 8x + 6$

$\int_1^2 18f(x)dx = \left(10\ln x - 4x^2 + 6x\right)_1^2$

$= 10\ln 2 - 16 + 12 + 4 - 6$

$= 10\ln 2 - 6$


---

## Q19 · Continuity and Differentiability · OK · PDF page 11

If $2x^y + 3y^x = 20$, then $\frac{dy}{dx}$ at $(2, 2)$ is equal to :

- **(A)** $-\left(\frac{3 + \log_e 16}{4 + \log_e 8}\right)$
- **(B)** $-\left(\frac{2 + \log_e 8}{3 + \log_e 4}\right)$ ✅
- **(C)** $-\left(\frac{3 + \log_e 4}{2 + \log_e 8}\right)$
- **(D)** $-\left(\frac{3 + \log_e 8}{2 + \log_e 4}\right)$

**Answer:** B

**Solution:**

Differentiating $2 \cdot x^y\left(\frac{dy}{dx}\ln x + y\frac{1}{x}\right) + 3 \cdot y^x\left(1 \cdot \ln y + x\frac{y'}{y}\right) = 0$

Put $x = 2,\ y = 2$

$2 \cdot 4\left(\frac{dy}{dx}\ln 2 + 1\right) + 3 \cdot 4\left(\ln 2 + \frac{dy}{dx}\right) = 0$

$(2 \cdot \ln 2 + 3)\frac{dy}{dx} + (2 + 3\ln 2) = 0$

$\frac{dy}{dx} = -\frac{(2 + 3\ln 2)}{(3 + 2\ln 2)} = -\left(\frac{2 + \log_e 8}{3 + \log_e 4}\right)$


---

## Q20 · Binomial Theorem · OK · PDF page 11

If the ratio of the fifth term from the beginning to the fifth term from the end in the expansion of $\left(\sqrt[4]{2} + \frac{1}{\sqrt[4]{3}}\right)^n$ is $\sqrt{6} : 1$, then the third term from the beginning is :

- **(A)** $30\sqrt{2}$
- **(B)** $60\sqrt{3}$ ✅
- **(C)** $60\sqrt{2}$
- **(D)** $30\sqrt{3}$

**Answer:** B

**Solution:**

given $\frac{{}^nC_4\left(2^{\frac{1}{4}}\right)^{n-4} \cdot \left(3^{\frac{-1}{4}}\right)^4}{{}^nC_4\left(3^{\frac{-1}{4}}\right)^{n-4} \cdot \left(2^{\frac{1}{4}}\right)^4} = \sqrt{6}$

$\Rightarrow 2^{\frac{n-8}{4}} \cdot 3^{\frac{n-8}{4}} = \sqrt{6}$

$\Rightarrow 6^{n-8} = 6^2$

$\Rightarrow n = 10$

So $T_3 = {}^{10}C_2\left(2^{\frac{1}{4}}\right)^8 \cdot \left(3^{\frac{-1}{4}}\right)^2 = \frac{15 \times 3 \times 4}{\sqrt{3}} = 60\sqrt{3}$


---

## Q21 · Continuity and Differentiability · OK · PDF page 11

Let $a \in Z$ and $[t]$ be the greatest integer $\le t$. Then the number of points, where the function $f(x) = [a + 13\sin x]$, $x \in (0, \pi)$ is not differentiable, is \_\_\_\_\_\_\_\_\_\_.


**Answer:** 25 (± 0)

**Solution:**

$f(x) = a + [13\sin x]$ $\because a \in I$ and $x \in (0, \pi)$

$\because$ total number of points of non-differentiability of $[p\sin x] = 2p - 1$ here $p = 13$

$\therefore$ total number of points of non-differentiability of $[13\sin x] = 25$


---

## Q22 · Conic Sections · OK · PDF page 12

A circle passing through the point $P(\alpha, \beta)$ in the first quadrant touches the two coordinate axes at the points A and B. The point P is above the line AB. The point Q on the line segment AB is the foot of perpendicular from P on AB. If PQ is equal to 11 units, then the value of $\alpha\beta$ is \_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 121 (± 0)

**Solution:**

<img src="images/jeemain-2023-04-06-s1-mat-q22/1.png" alt="Circle touching the coordinate axes at B(0, a) on the y-axis and A(a, 0) on the x-axis, with the chord AB, the point P(alpha, beta) on the circle above AB, and Q the foot of the perpendicular from P on AB">

Equation of line AB

$x + y = a$ ..........(i)

$\alpha^2 + \beta^2 - 2a\alpha - 2a\beta + a^2 = 0$ ..........(ii)

$PQ = \frac{|\alpha + \beta - a|}{\sqrt{2}} = 11$

$\alpha^2 + \beta^2 + 2\alpha\beta - 2a\alpha - 2a\beta + a^2 = 121 \times 2$

$0 + 2\alpha\beta = 2 \times 121$

$\alpha\beta = 121$


---

## Q23 · Relations and Functions · OK · PDF page 12

Let $A = \{1, 2, 3, 4, \ldots\ldots 10\}$ and $B = \{0, 1, 2, 3, 4\}$. The number of elements in the relation $R = \{(a, b) \in A \times A : 2(a - b)^2 + 3(a - b) \in B\}$ is \_\_\_\_\_\_\_\_.


**Answer:** 18 (± 0)

**Solution:**

$(a - b)(2(a - b) + 3) \in B$

If $a - b = 0$, $0 \in B$

Number of order pair (a, b) = 10

If $a - b = -2 \Rightarrow 2 \in B$

Number of order pair (a – b) = 8

$\therefore$ Number of elements = 18


---

## Q24 · Three Dimensional Geometry · OK · PDF page 12

Let the image of the point $P(1, 2, 3)$ in the plane $2x - y + z = 9$ be Q. If the coordinates of the point R are $(6, 10, 7)$, then the square of the area of the triangle PQR is \_\_\_\_\_\_\_.


**Answer:** 594 (± 0)

**Solution:**

Image of $P(1, 2, 3)$

$\frac{x - 1}{2} = \frac{y - 2}{-1} = \frac{z - 3}{1} = \frac{-2(2 - 2 + 3 - 9)}{4 + 1 + 1}$

$Q \equiv (5, 0, 5)$

and $R \equiv (6, 10, 7)$

$\overrightarrow{PQ} = 4\hat{i} - 2\hat{j} + 2\hat{k}$

$\overrightarrow{PR} = 5\hat{i} + 8\hat{j} + 4\hat{k}$

$\Delta = \frac{1}{2}\left|\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 4 & -2 & 2 \\ 5 & 8 & 4 \end{vmatrix}\right|$

$= 3\left|4\hat{i} + \hat{j} - 7\hat{k}\right| = 3\sqrt{66}$

$\Delta^2 = 594$


---

## Q25 · Conic Sections · OK · PDF page 13

Let the point $(p, p + 1)$ lie inside the region $E = \{(x, y) : 3 - x \le y \le \sqrt{9 - x^2},\ 0 \le x \le 3\}$. If the set of all values of p is the interval $(a, b)$, then $b^2 + b - a^2$ is equal to \_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$3 - x \le y \Rightarrow x + y - 3 \ge 0$ ....... (i)

$y \le \sqrt{9 - x^2}$

$\Rightarrow x^2 + y^2 \le 9$

<img src="images/jeemain-2023-04-06-s1-mat-q25/1.png" alt="Semicircle x^2 + y^2 = 9 in the upper half plane from (-3, 0) to (3, 0) through (0, 3), cut by the line x + y = 3 which meets the y-axis at (0, 3) and the x-axis at (3, 0)">

$P + P + 1 - 3 \ge 0$

$\Rightarrow P \ge 1$

and $P^2 + (P + 1)^2 \le 9$

$2P^2 + 2P - 8 \le 0$

$P^2 + P - 4 \le 0$

$\Rightarrow P \in \left[-\frac{(1 + \sqrt{17})}{2}, \frac{\sqrt{17} - 1}{2}\right]$

$\therefore P \in \left[1, \frac{\sqrt{17} - 1}{2}\right]$

$a = 1,\ b = \frac{\sqrt{17}}{2} - \frac{1}{2}$

$b^2 + b - a^2 = 3$


---

## Q26 · Application of Integrals · OK · PDF page 13

If the area of the region $S = \{(x, y) : 2y - y^2 \le x^2 \le 2y,\ x \ge y\}$ is equal to $\frac{n + 2}{n + 1} - \frac{\pi}{n - 1}$, then the natural number n is equal to \_\_\_\_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$2y - y^2 \le x^2 \Rightarrow x^2 + (y - 1)^2 \ge 1$ ..........(i)

$x^2 \le 2y$ ..........(ii)

$x \ge y$ ..........(iii)

Solving (i) and (ii)

$2y + y^2 - 2y + 1 = 1$

$y = 0$

<img src="images/jeemain-2023-04-06-s1-mat-q26/1.png" alt="The parabola x^2 = 2y, the circle x^2 + (y - 1)^2 = 1 touching the origin and the line y = x; the region between the line and the parabola, outside the circle, from the origin to (2, 2), is shaded, with (1, 1) marked on the circle">

$\therefore A = \int_0^2\left(x - \frac{x^2}{2}\right)dx - \left(\frac{\pi}{4} - \frac{1}{2}\right)$

$= \left(\frac{x^2}{2} - \frac{x^3}{6}\right)_0^2 - \left(\frac{\pi - 2}{4}\right)$

$= 2 - \frac{4}{3} - \frac{\pi}{4} + \frac{1}{2} = \frac{7}{6} - \frac{\pi}{4}$

$n = 5$


---

## Q27 · Binomial Theorem · OK · PDF page 14

The coefficient of $x^{18}$ in the expansion of $\left(x^4 - \frac{1}{x^3}\right)^{15}$ is \_\_\_\_\_\_\_\_\_\_.


**Answer:** 5005 (± 0)

**Solution:**

$T_{r+1} = {}^{15}C_r(x^4)^{15-r}\left(-\frac{1}{x^3}\right)^r$

$60 - 4r - 3r = 18$

$7r = 42$

$r = 6$

Coff. $= {}^{15}C_6 = 5005$


---

## Q28 · Differential Equations · OK · PDF page 14

Let $y = y(x)$ be a solution of the differential equation $(x\cos x)dy + (xy\sin x + y\cos x - 1)dx = 0$, $0 \lt x \lt \frac{\pi}{2}$. If $\frac{\pi}{3}y\left(\frac{\pi}{3}\right) = \sqrt{3}$, then $\left|\frac{\pi}{6}y''\left(\frac{\pi}{6}\right) + 2y'\left(\frac{\pi}{6}\right)\right|$ is equal to \_\_\_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

> ⚠️ The working prints y at x = pi/3 as 3 sqrt(pi) / pi; from (pi/3) y(pi/3) = sqrt(3) it is 3 sqrt(3) / pi, entered as such.

**Solution:**

$x\cos x\,dy + [xy\sin x + y\cos x - 1]dx = 0$

$\cos x(x\,dy + y\,dx) + (xy)\sin x\,dx - dx = 0$

$\frac{d(xy)}{dx} + (\tan x) \cdot xy = \sec x$

I.F. $= e^{\int\tan x\,dx} = e^{\ln\sec x} = \sec x$

complete solution

$(xy)\sec x = \int\sec^2 x\,dx$

$(xy)\sec x = \tan x + c$

$x = \frac{\pi}{3},\ y = \frac{3\sqrt{3}}{\pi}$

$\sqrt{3} \cdot 2 = \sqrt{3} + C$

$C = \sqrt{3}$

$xy = \sin x + \sqrt{3}\cos x$

$xy' + y = \cos x - \sqrt{3}\sin x$

$xy'' + 2y' = -\sin x - \sqrt{3}\cos x$

$\left|\frac{\pi}{6}y''\left(\frac{\pi}{6}\right) + 2y'\left(\frac{\pi}{6}\right)\right| = \left|-\frac{1}{2} - \frac{3}{2}\right| = 2$


---

## Q29 · Conic Sections · OK · PDF page 15

Let the tangent to curve $x^2 + 2x - 4y + 9 = 0$ at the point $P(1, 3)$ on it meet the y-axis at A. Let the line passing through P and parallel to the line $x - 3y = 6$ meet the parabola $y^2 = 4x$ at B. If B lies on the line $2x - 3y = 8$, then $(AB)^2$ is equal to \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.


**Answer:** 292 (± 0)

> ⚠️ The question prints the curve as x^2 + 2x - 4y + 9x = 0; the working (tangent 2x - 2y + 4 = 0) uses the constant 9, so it is entered as x^2 + 2x - 4y + 9 = 0.

**Solution:**

Equation of tangent at P(1, 3)

$x + (x + 1) - 2(y + 3) + 9 = 0$

$2x - 2y + 4 = 0$

$A \equiv (0, 2)$

Equation of line through $P(1, 3)$ parallel to $x - 3y = 6$ is

$x - 3y + 8 = 0$.......(i)

$\therefore B \equiv (16, 8)$

$(AB)^2 = 16^2 + 36 = 292$


---

## Q30 · Permutations and Combinations · NEEDS_REVIEW · PDF page 15

The number of ways of giving 20 distinct oranges to 3 children such that each child gets at least one orange is \_\_\_\_\_\_\_\_\_


**Answer:** 171 (± 0)

> ⚠️ The question says the 20 oranges are distinct, but the printed working counts them as identical (non-negative solutions of t1 + t2 + t3 = 17, giving 19C2 = 171). For distinct oranges the count would be 3^20 - 3 * 2^20 + 3. Answer entered is the one printed (NTA and Resonance both give 171).

**Solution:**

$x_1 + x_2 + x_3 = 20$

let $x_1 = 1 + t_1,\ x_2 = 1 + t_2,\ x_3 = 1 + t_3$

when $t_1, t_2, t_3 \in \{0, 1, 2, \ldots\ldots 17\}$

$t_1 + t_2 + t_3 = 17$--------(1)

So number of such distribution is equal to number of non-negative integral solutions of equation (1)

So required solution $= {}^{17 + 3 - 1}C_{3-1} = {}^{19}C_2$
