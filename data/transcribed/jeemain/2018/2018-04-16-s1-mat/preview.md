# 16 Apr 2018 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2018/2018-04-16-s1/careerpoint_que_1733380698.pdf`


---

## Q61 · Matrices · OK · PDF page 20

Let $A = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 1 & 1 \end{bmatrix}$ and $B = A^{20}$. Then the sum of the elements of the first column of B is ?

- **(A)** 211
- **(B)** 210
- **(C)** 231 ✅
- **(D)** 251

**Answer:** C

**Solution:**

Here $A = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 1 & 1 \end{bmatrix}$

$\therefore A^2 = A \cdot A = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 1 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 1 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 3 & 2 & 1 \end{bmatrix}$

Also $A^3 = A^2 \cdot A = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 3 & 2 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 1 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 6 & 3 & 1 \end{bmatrix}$

and, $A^4 = A^3 \cdot A = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 6 & 3 & 1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 1 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 4 & 1 & 0 \\ 10 & 4 & 1 \end{bmatrix}$

On observing the pattern, we come to a conclusion that,

$A^n = \begin{bmatrix} 1 & 0 & 0 \\ n & 1 & 0 \\ \frac{n(n + 1)}{2} & n & 1 \end{bmatrix}$

$\therefore A^{20} = \begin{bmatrix} 1 & 0 & 0 \\ 20 & 1 & 0 \\ 210 & 20 & 1 \end{bmatrix}$

Therefore, sum of first column of $A^{20} = 1 + 20 + 210 = 231$


---

## Q62 · Trigonometric Functions · OK · PDF page 20

A man on the top of a vertical tower observes a car moving at a uniform speed towards the tower on a horizontal road. If it takes 18 min, for the angle of depression of the car to change from $30^\circ$ to $45^\circ$, then after this, the time taken (in min) by the car to reach the foot of the tower, is -

- **(A)** $9(1 + \sqrt{3})$ ✅
- **(B)** $\frac{9}{2}(\sqrt{3} - 1)$
- **(C)** $18(1 + \sqrt{3})$
- **(D)** $18(\sqrt{3} - 1)$

**Answer:** A

**Solution:**

Here, $\angle DOA = 45^\circ$; $\angle DOB = 60^\circ$

Now let height of tower $= h$.

<img src="images/jeemain-2018-04-16-s1-mat-q62/1.png" alt="tower OD of height h with the man at its top O; the car is at B at the start and at A later, with D the foot of the tower; the horizontal line OC through O makes angles of 30 degrees and 45 degrees with the lines of sight OB and OA, and angle DOA is 45 degrees">

In $\triangle DOA$, $\tan(\angle DOA) = \frac{DA}{OD}$

$\Rightarrow \tan 45^\circ = \frac{DA}{h}$

$\Rightarrow h = DA$

Now, in $\triangle DOB$

$\tan(\angle DOB) = \frac{BD}{OD}$

$\Rightarrow \tan 60^\circ = \frac{BD}{h}$

$\Rightarrow BD = \sqrt{3}\,h$.

$\therefore$ speed for the distance $BA = \frac{BD - AD}{18} = \frac{(\sqrt{3} - 1)h}{18}$

$\therefore$ required time taken $= \frac{AD}{\text{speed}} = \frac{h \times 18}{(\sqrt{3} - 1)h}$

$= \frac{18}{\sqrt{3} - 1} = 9(\sqrt{3} + 1)$


---

## Q63 · Sequences and Series · OK · PDF page 21

Let $\frac{1}{x_1}, \frac{1}{x_2}, \frac{1}{x_3}, \ldots, (x_i \neq 0$ for $i = 1, 2, \ldots, n)$ be in A.P. such that $x_1 = 4$ and $x_{21} = 20$. If n is the least positive integer for which $x_n > 50$, then $\displaystyle\sum_{i=1}^{n} \left(\frac{1}{x_i}\right)$ is equal to -

- **(A)** 3
- **(B)** $\frac{13}{8}$
- **(C)** $\frac{13}{4}$ ✅
- **(D)** $\frac{1}{8}$

**Answer:** C

**Solution:**

$\because \frac{1}{x_1}, \frac{1}{x_2}, \frac{1}{x_3}, \ldots, \frac{1}{x_n}$ are in A.P.

$x_1 = 4$ and $x_{21} = 20$

Let 'd' be the common difference of this A.P.

$\therefore$ its $21^{st}$ term, $\frac{1}{x_{21}} = \frac{1}{x_1} + [(21 - 1) \times d]$

$\Rightarrow d = \frac{1}{20} \times \left(\frac{1}{20} - \frac{1}{4}\right)$

$\Rightarrow d = -\frac{1}{100}$

Also, $x_n > 50$ (given)

$\therefore \frac{1}{x_n} = \frac{1}{x_1} + [(n - 1) \times d]$

$\Rightarrow x_n = \frac{x_1}{1 + (n - 1) \times d \times x_1}$

$\therefore x_n = \frac{x_1}{1 + (n - 1) \times d \times x_1} > 50$

$\Rightarrow \frac{4}{1 + (n - 1) \times \left(-\frac{1}{100}\right) \times 4} > 50$

$\Rightarrow 1 + (n - 1) \times \left(-\frac{1}{100}\right) \times 4 \lt \frac{4}{50}$

$\Rightarrow -\frac{1}{100}(n - 1) \lt -\frac{23}{100}$

$\Rightarrow n - 1 > 23$

$\Rightarrow n > 24$

Therefore, $n = 25$.

$\Rightarrow \displaystyle\sum_{i=1}^{25} \frac{1}{x_i} = \frac{25}{2}\left[\left(2 \times \frac{1}{4}\right) + (25 - 1) \times \left(-\frac{1}{100}\right)\right]$

$= \frac{13}{4}$


---

## Q64 · Conic Sections · OK · PDF page 21

The locus of the point of intersection of the lines, $\sqrt{2}\,x - y + 4\sqrt{2}\,k = 0$ and $\sqrt{2}\,kx + ky - 4\sqrt{2} = 0$ (k is any non-zero real parameter) is -

- **(A)** A hyperbola with length of its transverse axis $8\sqrt{2}$ ✅
- **(B)** An ellipse with length of its major axis $8\sqrt{2}$
- **(C)** An ellipse whose eccentricity is $\frac{1}{\sqrt{3}}$
- **(D)** A hyperbola whose eccentricity is $\sqrt{3}$

**Answer:** A

**Solution:**

Here, lines are :

$\sqrt{2}\,x - y + 4\sqrt{2}\,k = 0$

$\Rightarrow \sqrt{2}\,x + 4\sqrt{2}\,k = y$ ....(i)

and $\sqrt{2}\,kx + ky - 4\sqrt{2} = 0$ ...(ii)

Put the value of y from (i) in (ii) we get;

$\Rightarrow 2\sqrt{2}\,kx + 4\sqrt{2}\,(k^2 - 1) = 0$

$\Rightarrow x = \frac{2(1 - k^2)}{k},\ y = \frac{2\sqrt{2}(1 + k^2)}{k}$

$\therefore \left(\frac{y}{4\sqrt{2}}\right)^2 - \left(\frac{x}{4}\right)^2 = 1$

$\therefore$ length of transverse axis, $2a = 2 \times 4\sqrt{2} = 8\sqrt{2}$

Hence, the locus is a hyperbola with length of its transverse axis equal to $8\sqrt{2}$.


---

## Q65 · Permutations and Combinations · OK · PDF page 21

The number of numbers between 2,000 and 5,000 that can be formed with the digits 0, 1, 2, 3, 4, (repetition of digits is not allowed) and are multiple of 3 is ?

- **(A)** 30 ✅
- **(B)** 48
- **(C)** 24
- **(D)** 36

**Answer:** A

**Solution:**

The thousands place can only be filled with 2, 3 or 4, since the number is greater than 2000.

For the remaining 3 places, we have pick out digits such that the resultant number is divisible by 3.

If the sum of digits of the number is divisible by 3, then the number itself is divisible by 3.

Case I : If we take 2 at thousands place.

The remaining digits can be filled as :

0, 1 and 3 as $2 + 1 + 0 + 3 = 6$ is divisible by 3.

0, 3 and 4 as $2 + 3 + 0 + 4 = 9$ is divisible by 3.

In both the above combinations the remaining three digits can be arranged in 3! ways.

$\therefore$ Total number of numbers in this case $= 2 \times 3! = 12$.

Case 2 : If we take 3 at thousand place.

The remaining digits can be filled as :

0, 1 and 2 as $3 + 1 + 0 + 2 = 6$ is divisible by 3.

0, 2 and 4 as $3 + 2 + 0 + 4 = 9$ is divisible by 3.

In both the above combinations, the remaining three digits can be arranged in 3! ways. Total number of numbers in this case $= 2 \times 3! = 12$.

Case 3 : If we take 4 at thousand place.

The remaining digits can be filled as :

0, 2 and 3 as $4 + 2 + 0 + 3 = 9$ is divisible by 3.

In the above combination, the remaining three digits can be arranged in 3! ways.

$\therefore$ Total number of numbers in this case $= 3! = 6$.

$\therefore$ Total number of numbers between 2000 and 5000 divisible by 3 are $12 + 12 + 6 = 30$.


---

## Q66 · Complex Numbers and Quadratic Equations · OK · PDF page 22

Let p, q and r be real numbers ($p \neq q$, $r \neq 0$), such that the roots of the equation $\frac{1}{x + p} + \frac{1}{x + q} = \frac{1}{r}$ are equal in magnitude but opposite in sign, then the sum of squares of these roots is equal to -

- **(A)** $p^2 + q^2 + r^2$
- **(B)** $p^2 + q^2$ ✅
- **(C)** $2(p^2 + q^2)$
- **(D)** $\frac{p^2 + q^2}{2}$

**Answer:** B

**Solution:**

$\frac{1}{x + p} + \frac{1}{x + q} = \frac{1}{r}$

$\frac{x + p + x + q}{(x + p)(x + q)} = \frac{1}{r}$

$(2x + p + q)r = x^2 + px + qx + pq$

$x^2 + (p + q - 2r)x + pq - pr - qr = 0$

Let $\alpha$ and $\beta$ be the roots.

$\therefore \alpha + \beta = -(p + q - 2r)$ ...(i)

$\alpha\beta = pq - pr - qr$ ...(ii)

$\because \alpha = -\beta$ (given)

$\therefore$ in eq. (1), we get

$\Rightarrow -(p + q - 2r) = 0$

Now, $\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta$

$= (-(p + q - 2r))^2 - 2(pq - pr - qr)$ ... (from (i) and (ii))

$= p^2 + q^2 + 4r^2 + 2pq - 4pr - 4qr - 2pq + 2pr + 2qr$

$= p^2 + q^2 + 4r^2 - 2pr - 2qr$

$= p^2 + q^2 + 2r(2r - p - q)$ ...(from (iii))

$= p^2 + q^2 + 0$

$= p^2 + q^2$


---

## Q67 · Sets · OK · PDF page 22

If $p \rightarrow (\sim p \vee \sim q)$ is false, then the truth values of p and q are respectively -

- **(A)** T, F
- **(B)** F, F
- **(C)** F, T
- **(D)** T, T ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2018-04-16-s1-mat-q67/1.png" alt="truth table with columns p, q, ~p, ~q, ~p v ~q and p -> (~p v ~q) for the four rows TT, TF, FT, FF; the last column is F, T, T, T">

From the truth table, $p \rightarrow (\sim p \vee \sim q)$ is false only when p and q both are true.


---

## Q68 · Complex Numbers and Quadratic Equations · OK · PDF page 22

If an angle A of a $\triangle ABC$ satisfies $5\cos A + 3 = 0$, then the roots of the quadratic equation, $9x^2 + 27x + 20 = 0$ are -

- **(A)** $\sin A,\ \sec A$
- **(B)** $\sec A,\ \tan A$ ✅
- **(C)** $\tan A,\ \cos A$
- **(D)** $\sec A,\ \cot A$

**Answer:** B

**Solution:**

Here, $9x^2 + 27x + 20 = 0$

$\therefore x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$

$\Rightarrow x = \frac{-27 \pm \sqrt{27^2 - 4 \times 9 \times 20}}{2 \times 9}$

$\Rightarrow x = -\frac{4}{3}, -\frac{5}{3}$

Given, $\cos A = -\frac{3}{5}$

$\therefore \sec A = \frac{1}{\cos A} = -\frac{5}{3}$

Here, A is an obtuse angle.

$\therefore \tan A = -\sqrt{\sec^2 A - 1} = -\frac{4}{3}$.

Hence, roots of the equation are $\sec A$ and $\tan A$.


---

## Q69 · Continuity and Differentiability · OK · PDF page 22

If $x = \sqrt{2^{\operatorname{cosec}^{-1} t}}$ and $y = \sqrt{2^{\sec^{-1} t}}$ ($|t| \geq 1$), then $\frac{dy}{dx}$ is equal to -

- **(A)** $\frac{y}{x}$
- **(B)** $-\frac{y}{x}$ ✅
- **(C)** $-\frac{x}{y}$
- **(D)** $\frac{x}{y}$

**Answer:** B

**Solution:**

Here,

$\frac{dx}{dt} = \frac{1}{2\sqrt{2^{\operatorname{cosec}^{-1} t}}}\, 2^{\operatorname{cosec}^{-1} t} \log 2 \cdot \frac{-1}{t\sqrt{t^2 - 1}}$

$\frac{dy}{dt} = \frac{1}{2\sqrt{2^{\sec^{-1} t}}}\, 2^{\sec^{-1} t} \log 2 \cdot \frac{1}{t\sqrt{t^2 - 1}}$

$\therefore \frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \frac{-\sqrt{2^{\operatorname{cosec}^{-1} t}}}{\sqrt{2^{\sec^{-1} t}}} \cdot \frac{2^{\sec^{-1} t}}{2^{\operatorname{cosec}^{-1} t}}$

$\frac{dy}{dx} = \frac{dy/dt}{dx/dt} = -\sqrt{\frac{2^{\sec^{-1} t}}{2^{\operatorname{cosec}^{-1} t}}} = \frac{-y}{x}$


---

## Q70 · Binomial Theorem · OK · PDF page 22

The coefficient of $x^2$ in the expansion of the product $(2 - x^2) \cdot \left((1 + 2x + 3x^2)^6 + (1 - 4x^2)^6\right)$ is -

- **(A)** 106 ✅
- **(B)** 107
- **(C)** 155
- **(D)** 108

**Answer:** A

**Solution:**

Let $a = \left((1 + 2x + 3x^2)^6 + (1 - 4x^2)^6\right)$

$\therefore$ Coefficient of $x^2$ in the expansion of the product $(2 - x^2)\left((1 + 2x + 3x^2)^6 + (1 - 4x^2)^6\right)$

$= 2(\text{Coefficient of } x^2 \text{ in } a) - 1\,(\text{Constant of expansion})$

In the expansion of $\left((1 + 2x + 3x^2)^6 + (1 - 4x^2)^6\right)$

Constant $= 1 + 1 = 2$

Coefficient of $x^2 = [\text{Coefficient of } x^2 \text{ in } ({}^6C_0(1 + 2x)^6(3x^2)^0)] + [\text{Coefficient of } x^2 \text{ in } ({}^6C_1(1 + 2x)^5(3x^2)^1)] - [{}^6C_1(4x^2)]$

$= 60 + 6 \times 3 - 24 = 54$

$\therefore$ The coefficient of $x^2$ in $(2 - x^2)\left((1 + 2x + 3x^2)^6 + (1 - 4x^2)^6\right)$

$= 2 \times 54 - 1(2) = 108 - 2 = 106$.


---

## Q71 · Three Dimensional Geometry · OK · PDF page 22

The sum of the intercepts on the coordinate axes of the plane passing through the point $(-2, -2, 2)$ and containing the line joining the points $(1, -1, 2)$ and $(1, 1, 1)$ is -

- **(A)** 12
- **(B)** $-8$
- **(C)** $-4$ ✅
- **(D)** 4

**Answer:** C

**Solution:**

Equation of plane passing through three given points is -

$\begin{vmatrix} x - x_1 & y - y_1 & z - z_1 \\ x_2 - x_1 & y_2 - y_1 & z_2 - z_1 \\ x_3 - x_1 & y_3 - y_1 & z_3 - z_1 \end{vmatrix} = 0$

$\Rightarrow \begin{vmatrix} x + 2 & y + 2 & z - 2 \\ 1 + 2 & -1 + 2 & 2 - 2 \\ 1 + 2 & 1 + 2 & 1 - 2 \end{vmatrix} = 0$

$\Rightarrow \begin{vmatrix} x + 2 & y + 2 & z - 2 \\ 3 & 1 & 0 \\ 3 & 3 & -1 \end{vmatrix} = 0$

$\Rightarrow -x + 3y + 6z - 8 = 0$

$\Rightarrow \frac{x}{8} - \frac{3y}{8} - \frac{6z}{8} + \frac{8}{8} = 0$

$\Rightarrow \frac{x}{8} - \frac{y}{\frac{8}{3}} - \frac{z}{\frac{8}{6}} = -1$

$\Rightarrow \frac{x}{-8} + \frac{y}{\frac{8}{3}} + \frac{z}{\frac{8}{6}} = 1$

$\therefore$ Sum of intercepts $= -8 + \frac{8}{3} + \frac{8}{6} = -4$


---

## Q72 · Differential Equations · OK · PDF page 23

The differential equation representing the family of ellipse having foci either on the x-axis or on the y-axis centre at the origin and passing through the point (0, 3) is -

- **(A)** $xyy' + y^2 - 9 = 0$
- **(B)** $x + yy'' = 0$
- **(C)** $xyy'' + x(y')^2 - yy' = 0$ ✅
- **(D)** $xyy' - y^2 + 9 = 0$

**Answer:** C

**Solution:**

$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$

Since it passes, through (0, 3)

$\therefore \frac{0}{a^2} + \frac{9}{b^2} = 1$

$\Rightarrow b^2 = 9$

$\therefore$ eq. of ellipse becomes :

$\frac{x^2}{a^2} + \frac{y^2}{9} = 1$

differential w.r.t. x, we get;

$\frac{2x}{a^2} + \frac{2y}{9}\frac{dy}{dx} = 0$

$\Rightarrow \frac{y}{x}\left(\frac{dy}{dx}\right) = \frac{-9}{a^2}$

Again differentiating w.r.t. x, we get ;

$\frac{y}{x}\frac{d^2y}{dx^2} + \frac{x\frac{dy}{dx} - y}{x^2}\frac{dy}{dx} = 0$

$\Rightarrow xyy'' + x(y')^2 - yy' = 0$


---

## Q73 · Probability · OK · PDF page 23

Let A, B and C be three events, which are pair-wise independent and $\overline{E}$ denotes the complement of an event E. If $P(A \cap B \cap C) = 0$ and $P(C) > 0$, then $P[(\overline{A} \cap \overline{B}) \mid C]$ is equal to -

- **(A)** $P(A) + P(\overline{B})$
- **(B)** $P(\overline{A}) - P(\overline{B})$
- **(C)** $P(\overline{A}) - P(B)$ ✅
- **(D)** $P(\overline{A}) + P(\overline{B})$

**Answer:** C

**Solution:**

Here, $P(\overline{A} \cap \overline{B}) \mid C) = \frac{P(\overline{A} \cap \overline{B} \cap C)}{P(C)}$

$= \frac{P(C) - P(A \cap C) - P(B \cap C) + P(A \cap B \cap C)}{P(C)}$

<img src="images/jeemain-2018-04-16-s1-mat-q73/1.png" alt="Venn diagram of three overlapping circles A, B and C, with the part of circle C lying outside circles A and B shaded and labelled P(A-bar intersection B-bar intersection C)">

$= 1 - \frac{P(A) \cdot P(C) + P(B) \cdot P(C)}{P(C)}$ ($\because P(A \cap B \cap C) = 0$)

$= 1 - P(A) - P(B)$

$= P(\overline{A}) - P(B)$


---

## Q74 · Determinants · OK · PDF page 23

The number of values of k for which the system of linear equations, $(k + 2)x + 10y = k$, $kx + (k + 3)y = k - 1$ has no solution, is-

- **(A)** Infinitely many
- **(B)** 3
- **(C)** 1 ✅
- **(D)** 2

**Answer:** C

**Solution:**

Here, the equations are :

$(k + 2)x + 10y = k$

& $kx + (k + 3)y = k - 1$

These equations can be written in the form of $Ax = B$ as

$\begin{bmatrix} k + 2 & 10 \\ k & k + 3 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} k \\ k - 1 \end{bmatrix}$

For the system to have no solution

$|A| = 0$

$\Rightarrow \begin{vmatrix} k + 2 & 10 \\ k & k + 3 \end{vmatrix} = 0$

$\Rightarrow (k + 2)(k + 3) - k \times 10 = 0$

$\Rightarrow k^2 - 5k + 6 = (k - 2)(k - 3) = 0$

$\therefore k = 2, 3$

For $k = 2$, equations become :

$4x + 100y = 2$ & $2x + 5y = 1$

& hence infinite number of solutions.

For $k = 3$, equations becomes :

$5x + 10y = 3$

$3x + 6y = 2$

Hence no solution

$\therefore$ req. number of values of k is 1.


---

## Q75 · Three Dimensional Geometry · OK · PDF page 23

If the angle between the lines, $\frac{x}{2} = \frac{y}{2} = \frac{z}{1}$ and $\frac{5 - x}{-2} = \frac{7y - 14}{p} = \frac{z - 3}{4}$ is $\cos^{-1}\left(\frac{2}{3}\right)$, then p is equal to -

- **(A)** $-\frac{7}{4}$
- **(B)** $\frac{2}{7}$
- **(C)** $-\frac{4}{7}$
- **(D)** $\frac{7}{2}$ ✅

**Answer:** D

**Solution:**

Let $\theta$ be the angle between the two lines

Here direction cosines of $\frac{x}{2} = \frac{y}{2} = \frac{z}{1}$ are 2, 2, 1

Also second line can be written as :

$\frac{x - 5}{2} = \frac{y - 2}{\frac{p}{7}} = \frac{z - 3}{4}$

$\therefore$ Its direction cosines are $2, \frac{p}{7}, 4$

Also, $\cos\theta = \frac{2}{3}$ (Given)

$\because \cos\theta = \left|\frac{a_1a_2 + b_1b_2 + c_1c_2}{\sqrt{a_1^2 + b_1^2 + c_1^2}\sqrt{a_2^2 + b_2^2 + c_2^2}}\right|$

$\Rightarrow \frac{2}{3} = \left|\frac{(2 \times 2) + \left(2 \times \frac{p}{7}\right) + (1 \times 4)}{\sqrt{2^2 + 2^2 + 1^2}\sqrt{2^2 + \frac{p^2}{49} + 4^2}}\right|$

$= \frac{4 + \frac{2p}{7} + 4}{3 \times \sqrt{2^2 + \frac{p^2}{49} + 4^2}}$

$\Rightarrow \left(4 + \frac{p}{7}\right)^2 = 20 + \frac{p^2}{49}$

$\Rightarrow 16 + \frac{8p}{7} + \frac{p^2}{49} = 20 + \frac{p^2}{49}$

$\Rightarrow \frac{8p}{7} - 4 = 0$

$\Rightarrow p = \frac{7}{2}$


---

## Q76 · Vector Algebra · OK · PDF page 24

Let $\vec{a} = \hat{i} + \hat{j} + \hat{k}$, $\vec{c} = \hat{j} - \hat{k}$ and a vector $\vec{b}$ be such that $\vec{a} \times \vec{b} = \vec{c}$ and $\vec{a} \cdot \vec{b} = 3$. Then $|\vec{b}|$ equals ?

- **(A)** $\sqrt{\frac{11}{3}}$ ✅
- **(B)** $\frac{\sqrt{11}}{3}$
- **(C)** $\frac{11}{\sqrt{3}}$
- **(D)** $\frac{11}{3}$

**Answer:** A

**Solution:**

$\because \vec{a} = \hat{i} + \hat{j} + \hat{k} \Rightarrow |\vec{a}| = \sqrt{3}$

$\vec{c} = \hat{j} - \hat{k}$ (Given) $|\vec{c}| = \sqrt{2}$

Now, $\vec{a} \times \vec{b} = \vec{c}$

$\Rightarrow |\vec{a}||\vec{b}|\sin\theta = |\vec{c}|$

$\Rightarrow |\vec{a}||\vec{b}|\sin\theta = \sqrt{2}$ ...(i)

Also $\vec{a} \cdot \vec{b} = 3$

$\Rightarrow |\vec{a}||\vec{b}|\cos\theta = 3$ ...(ii)

Dividing (i) by (ii), we get

$\tan\theta = \frac{\sqrt{2}}{3}$

$\therefore \sin\theta = \frac{\sqrt{2}}{\sqrt{11}}$

Substituting value of $\sin\theta$ in (i) we get

$\sqrt{3}\,|\vec{b}|\,\frac{\sqrt{2}}{\sqrt{11}} = \sqrt{2}$

$\Rightarrow |\vec{b}| = \frac{\sqrt{11}}{\sqrt{3}}$


---

## Q77 · Complex Numbers and Quadratic Equations · OK · PDF page 24

The least positive integer n for which $\left(\frac{1 + i\sqrt{3}}{1 - i\sqrt{3}}\right)^n = 1$, is ?

- **(A)** 2
- **(B)** 6
- **(C)** 5
- **(D)** 3 ✅

**Answer:** D

**Solution:**

Let $\ell = \left(\frac{1 + i\sqrt{3}}{1 - i\sqrt{3}}\right)$

$\therefore \ell = \left(\frac{1 + i\sqrt{3}}{1 - i\sqrt{3}}\right) \times \left(\frac{1 + i\sqrt{3}}{1 + i\sqrt{3}}\right) = \left(\frac{-2 + i2\sqrt{3}}{4}\right) \times \left(\frac{1 - i\sqrt{3}}{-2}\right)$

Also, $\ell = \left(\frac{1 + i\sqrt{3}}{1 - i\sqrt{3}}\right) \times \left(\frac{1 - i\sqrt{3}}{1 - i\sqrt{3}}\right)$

Now, $\left(\frac{1 + i\sqrt{3}}{1 - i\sqrt{3}}\right)^3 = \left(\frac{1 + i\sqrt{3}}{1 - i\sqrt{3}}\right) \times \left(\frac{1 + i\sqrt{3}}{1 - i\sqrt{3}}\right) \times \left(\frac{1 + i\sqrt{3}}{1 - i\sqrt{3}}\right)$

$= \left(\frac{1 + i\sqrt{3}}{1 - i\sqrt{3}}\right) \times \left(\frac{-2}{1 + i\sqrt{3}}\right) \times \left(\frac{1 - i\sqrt{3}}{-2}\right)$

$= 1$

$\therefore$ least positive integer n is 3.


---

## Q78 · Limits and Derivatives · OK · PDF page 24

$\displaystyle\lim_{x \to 0} \frac{(27 + x)^{\frac{1}{3}} - 3}{9 - (27 + x)^{\frac{2}{3}}}$ equals -

- **(A)** $-\frac{1}{3}$
- **(B)** $\frac{1}{6}$
- **(C)** $-\frac{1}{6}$ ✅
- **(D)** $\frac{1}{3}$

**Answer:** C

**Solution:**

Let $L = \displaystyle\lim_{x \to 0} \frac{(27 + x)^{\frac{1}{3}} - 3}{9 - (27 + x)^{\frac{2}{3}}}$

Here 'L' is in the indeterminate form i.e., $\frac{0}{0}$

$\therefore$ using the L' Hospital rule we get :

$L = \displaystyle\lim_{x \to 0} \frac{\frac{1}{3}(27 + x)^{-\frac{2}{3}}}{-\frac{2}{3}(27 + x)^{-\frac{1}{3}}} = \frac{\frac{1}{3} \times (27)^{-\frac{2}{3}}}{-\frac{2}{3} \times 27^{-\frac{1}{3}}} = -\frac{1}{6}$


---

## Q79 · Integrals · OK · PDF page 24

If $f(x) = \displaystyle\int_0^x t(\sin x - \sin t)\,dt$ then

- **(A)** $f'''(x) + f'(x) = \cos x - 2x\sin x$ ✅
- **(B)** $f'''(x) + f''(x) - f'(x) = \cos x$
- **(C)** $f'''(x) - f''(x) = \cos x - 2x\sin x$
- **(D)** $f'''(x) + f''(x) = \sin x$

**Answer:** A

**Solution:**

$f(x) = \displaystyle\int_0^x t(\sin x - \sin t)\,dt$

$= \sin x\displaystyle\int_0^x t\,dt - \int_0^x t\sin t\,dt$

$= \frac{x^2}{2}\sin x + [t\cos t]_0^x + \sin x$

$\Rightarrow f(x) = \frac{x^2}{2}\sin x + x\cos x + \sin x$

$f'(x) = \frac{x^2}{2}\cos x + 2\cos x$

$f''(x) = x\cos x - \frac{x^2}{2}\sin x - 2\sin x$

$f'''(x) = \cos x - 2x\sin x - \frac{x^2}{2}\cos x - 2\cos x$

$\therefore f'''(x) + f'(x) = \cos x - 2x\sin x$


---

## Q80 · Application of Derivatives · OK · PDF page 25

Let M and m be respectively the absolute maximum and the absolute minimum values of the function, $f(x) = 2x^3 - 9x^2 + 12x + 5$ in the interval [0, 3]. Then $M - m$ is equal to -

- **(A)** 1 ✅
- **(B)** 5
- **(C)** 4
- **(D)** 9

**Answer:** A

**Solution:**

Here, $f(x) = 2x^3 - 9x^2 + 12x + 5$

$\Rightarrow f'(x) = 6x^2 - 18x + 12 = 0$

For maxima or minima put $f'(x) = 0$

$\Rightarrow x^2 - 3x + 2 = 0$

$\Rightarrow x = 1$ or $x = 2$

Now, $f''(x) = 12x - 18$

$\Rightarrow f''(1) = 12(1) - 18 = -6 \lt 0$

Hence, $f(x)$ has maxima at $x = 1$

$\therefore$ maximum value $= M = f(1) = 2 - 9 + 12 + 5 = 10$.

And, $f''(2) = 12(2) - 18 = 6 > 0$

Hence, $f(x)$ has minima at $x = 2$.

$\therefore$ minimum value $= m = f(2) = 2(8) - 9(4) + 12(2) + 5 = 9$

$\therefore M - m = 10 - 9 = 1$


---

## Q81 · Conic Sections · OK · PDF page 25

If a circle C, whose radius is 3, touches externally the circle, $x^2 + y^2 + 2x - 4y - 4 = 0$ at the point (2, 2), then the length of the intercept cut by circle C, on the x-axis is equal to -

- **(A)** $\sqrt{5}$
- **(B)** $2\sqrt{3}$
- **(C)** $3\sqrt{2}$
- **(D)** $2\sqrt{5}$ ✅

**Answer:** D

**Solution:**

Given circle is :

$x^2 + y^2 + 2x - 4y - 4 = 0$

$\therefore$ its centre is $(-1, 2)$ and radius is 3 units.

Let $A = (x, y)$ be the centre of the circle C

$\therefore \frac{x - 1}{2} = 2 \Rightarrow x = 5$ and $\frac{y + 2}{2} = 2$

$\Rightarrow y = 2$

So the centre of C is (5, 2) and its radius is 3

$\therefore$ equation of circle C is :

$x^2 + y^2 - 10x - 4y + 20 = 0$

$\therefore$ The length of the intercept it cuts on the x-axis $= 2\sqrt{g^2 - c} = 2\sqrt{25 - 20} = 2\sqrt{5}$


---

## Q82 · Application of Integrals · OK · PDF page 25

If the area of the region bounded by the curves, $y = x^2$, $y = \frac{1}{x}$ and the lines $y = 0$ and $x = t$ ($t > 1$) is 1 sq. unit, then t is equal to -

- **(A)** $\frac{4}{3}$
- **(B)** $e^{2/3}$ ✅
- **(C)** $\frac{3}{2}$
- **(D)** $e^{3/2}$

**Answer:** B

**Solution:**

The intersection point of $y = x^2$ and $y = \frac{1}{x}$ is (1, 1)

Area bounded by the curves is the region ABCDA is given as :

<img src="images/jeemain-2018-04-16-s1-mat-q82/1.png" alt="graph of the parabola y = x squared and the curve y = 1/x in the first quadrant meeting at B(1, 1), with the vertical line x = t cutting the curve y = 1/x at C and the x-axis at D; the region ABCDA between the x-axis, the parabola, the curve y = 1/x and the line x = t is shaded">

Area $= \displaystyle\int_0^1 x^2\,dx + \int_1^t \frac{1}{x}\,dx$

$= \left[\frac{x^3}{3}\right]_0^1 + [\ln(x)]_1^t = \frac{1}{3} + \ln(t)$

$\because$ area $= 1$

$\Rightarrow \frac{1}{3} + \ln(t) = 1$

$\Rightarrow \ln(t) = \frac{2}{3} \Rightarrow t = e^{\frac{2}{3}}$


---

## Q83 · Conic Sections · OK · PDF page 25

Let P be a point on the parabola, $x^2 = 4y$. If the distance of P from the centre of the circle $x^2 + y^2 + 6x + 8 = 0$ is minimum, then the equation of the tangent to the parabola at P, is -

- **(A)** $x + 4y - 2 = 0$
- **(B)** $x + 2y = 0$
- **(C)** $x + y + 1 = 0$ ✅
- **(D)** $x - y + 3 = 0$

**Answer:** C

**Solution:**

Let $P(2t, t^2)$ be any point on the parabola.

Centre of the given circle $C = (-g, -f) = (-3, 0)$

For PC to be minimum, it must be the normal to the parabola at P.

Slope of line $PC = \frac{y_2 - y_1}{x_2 - x_1} = \frac{t^2 - 0}{2t + 3}$

Also, slope of tangent to parabola at $P = \frac{dy}{dx} = \frac{x}{2} = t$

$\therefore$ Slope of normal $= \frac{-1}{t}$

$\therefore \frac{t^2 - 0}{2t + 3} = \frac{-1}{t}$

$\Rightarrow t^3 + 2t + 3 = 0$

$\Rightarrow (t + 1)(t^2 - t + 3) = 0$

$\therefore$ Real roots of above equation is $t = -1$

Coordinate of $P = (2t, t^2) = (-2, 1)$

Slope of tangent to parabola at $P = t = -1$.

Therefore, equation of tangent is :

$(y - 1) = (-1)(x + 2)$

$\Rightarrow x + y + 1 = 0$


---

## Q84 · Continuity and Differentiability · OK · PDF page 25

If the function f defined as $f(x) = \frac{1}{x} - \frac{k - 1}{e^{2x} - 1}$, $x \neq 0$, is continuous at $x = 0$, then the ordered pair $(k, f(0))$ is equal to ?

- **(A)** (3, 1) ✅
- **(B)** (3, 2)
- **(C)** $\left(\frac{1}{3}, 2\right)$
- **(D)** (2, 1)

**Answer:** A

**Solution:**

If the function is continuous at $x = 0$, then $\displaystyle\lim_{x \to 0} f(x)$ will exist

and $f(0) = \displaystyle\lim_{x \to 0} f(x)$

Now, $\displaystyle\lim_{x \to 0} f(x) = \lim_{x \to 0}\left(\frac{1}{x} - \frac{k - 1}{e^{2x} - 1}\right)$

$= \displaystyle\lim_{x \to 0}\left(\frac{e^{2x} - 1 - kx + x}{(x)(e^{2x} - 1)}\right)$

$= \displaystyle\lim_{x \to 0} \frac{\left(1 + 2x + \frac{(2x)^2}{2!} + \frac{(2x)^3}{3!} + \ldots\right) - 1 - kx + x}{(x)\left(\left(1 + 2x + \frac{(2x)^2}{2!} + \frac{(2x)^3}{3!} + \ldots\right) - 1\right)}$

$= \displaystyle\lim_{x \to 0} \frac{(3 - k)x + \frac{4x^2}{2!} + \frac{8x^3}{3!} + \ldots}{\left(2x^2 + \frac{4x^3}{2!} + \frac{8x^4}{3!} + \ldots\right)}$

For the limit to exist, power of x in the numerator should be greater than or equal to the power of x in the denominator. Therefore, coefficient of x in numerator is equal to zero.

$\Rightarrow 3 - k = 0$

$\Rightarrow k = 3$

$= \displaystyle\lim_{x \to 0} \frac{(x^2)\left(\frac{4}{2!} + \frac{8x}{3!} + \ldots\right)}{(x^2)\left(2 + \frac{4x}{2!} + \frac{8x^2}{3!} + \ldots\right)}$

$= \displaystyle\lim_{x \to 0} \frac{\frac{4}{2!} + \frac{8x}{3!} + \ldots}{2 + \frac{4x}{2!} + \frac{8x^2}{3!} + \ldots} = 1$

Hence, $f(0) = 1$


---

## Q85 · Statistics · OK · PDF page 26

The mean and the standard deviation (s.d.) of five observations are 9 and 0, respectively. If one of the observations is changed such that the mean of the new set of five observations becomes 10, then their s.d. is ?

- **(A)** 0
- **(B)** 4
- **(C)** 2 ✅
- **(D)** 1

**Answer:** C

**Solution:**

Here mean $= \bar{x} = 9$

$\Rightarrow \bar{x} = \frac{\Sigma x_i}{n} = 9$

$\Rightarrow \Sigma x_i = 9 \times 5 = 45$

Now, standard deviation $= 0$

$\therefore$ all the five terms are same i.e.; 9.

Now, for changed observation

$\bar{x}_{new} = \frac{36 + x_5}{5} = 10$

$\Rightarrow x_5 = 14$

$\therefore \sigma_{new} = \sqrt{\frac{\Sigma(x_i - \bar{x}_{new})^2}{n}}$

$= \sqrt{\frac{4(9 - 10)^2 + (14 - 10)^2}{5}}$

$= 2$


---

## Q86 · Relations and Functions · OK · PDF page 26

Let N denote the set of all natural numbers. Define two binary relations on N as $R_1 = \{(x, y) \in N \times N : 2x + y = 10\}$ and $R_2 = \{(x, y) \in N \times N : x + 2y = 10\}$. Then -

- **(A)** Both $R_1$ and $R_2$ are transitive relations
- **(B)** Both $R_1$ and $R_2$ are symmetric relations
- **(C)** Range of $R_2$ is {1, 2, 3, 4} ✅
- **(D)** Range of $R_1$ is {2, 4, 8}

**Answer:** C

**Solution:**

Here,

$R_1 = \{(x, y) \in N \times N : 2x + y = 10\}$

and $R_2 = \{(x, y) \in N \times N : x + 2y = 10\}$

For $R_1$ ; $2x + y = 10$ and $x, y \in N$

So, possible values of x and y are

$x = 1, y = 8$ i.e. (1, 8);

$x = 2, y = 6$ i.e. (2, 6);

$x = 3, y = 4$ i.e. (3, 4) and

$x = 4, y = 2$ i.e. (4, 2)

$R_1 = \{(1, 8), (2, 6), (3, 4), (4, 2)\}$

Therefore, Range of $R_1$ is {2, 4, 6, 8}

$R_1$ is not symmetric

Also, $R_1$ is not transitive because $(3, 4), (4, 2) \in R_1$ but $(3, 2) \notin R_1$

Thus, options A, B and D are incorrect.

For $R_2$ : $x + 2y = 10$ and $x, y \in N$

So, possible values of x and y are :

$x = 8, y = 1$ i.e. (8, 1) ;

$x = 6, y = 2$ i.e. (6, 2);

$x = 4, y = 3$ i.e. (4, 3) and

$x = 2, y = 4$ i.e. (2, 4)

$R_2 = \{(8, 1), (6, 2), (4, 3), (2, 4)\}$

Therefore, Range of $R_2$ is {1, 2, 3, 4}

$R_2$ is not symmetric and transitive.


---

## Q87 · Sequences and Series · OK · PDF page 26

The sum of the first 20 terms of the series $1 + \frac{3}{2} + \frac{7}{4} + \frac{15}{8} + \frac{31}{16} + \ldots$ is ?

- **(A)** $38 + \frac{1}{2^{20}}$
- **(B)** $39 + \frac{1}{2^{19}}$
- **(C)** $39 + \frac{1}{2^{20}}$
- **(D)** $38 + \frac{1}{2^{19}}$ ✅

**Answer:** D

**Solution:**

The general term of the given series $= \frac{2 \times 2^r - 1}{2^r}$,

Where $r \geq 0$

$\therefore$ req. sum $= 1 + \displaystyle\sum_{r=1}^{19} \frac{2 \times 2^r - 1}{2^r}$

Now, $\displaystyle\sum_{r=1}^{19}\left(\frac{2 \times 2^r - 1}{2^r}\right) = \sum_{r=1}^{19}\left(2 - \frac{1}{2^r}\right)$

$= 2(19) - \frac{\frac{1}{2}\left(1 - \left(\frac{1}{2}\right)^{19}\right)}{1 - \frac{1}{2}}$

$= 38 + \frac{\left(\frac{1}{2}\right)^{19} - 1}{1}$

$= 38 + \left(\frac{1}{2}\right)^{19} - 1$

$= 37 + \left(\frac{1}{2}\right)^{19}$

$\therefore$ req. sum $= 1 + 37 + \left(\frac{1}{2}\right)^{19} = 38 + \left(\frac{1}{2}\right)^{19}$


---

## Q88 · Conic Sections · OK · PDF page 27

If the length of the latus rectum of an ellipse is 4 units and the distance between a focus and its nearest vertex on the major axis is $\frac{3}{2}$ units, then its eccentricity is ?

- **(A)** $\frac{1}{2}$
- **(B)** $\frac{2}{3}$
- **(C)** $\frac{1}{9}$
- **(D)** $\frac{1}{3}$ ✅

**Answer:** D

**Solution:**

Let for ellipse coordinates of focus and vertex are $(ae, 0)$ and $(a, 0)$ respectively.

$\therefore$ Distance between focus and vertex

$= a(1 - e) = \frac{3}{2}$ (given)

$\Rightarrow a - \frac{3}{2} = ae$

$\Rightarrow a^2 + \frac{9}{4} - 3a = a^2e^2$ ...(i)

Length of latus rectum $= \frac{2b^2}{a} = 4$

$\Rightarrow b^2 = 2a$ ...(ii)

$e^2 = 1 - \frac{b^2}{a^2}$

$\Rightarrow e^2 = 1 - \frac{2a}{a^2}$ (from (ii))

$\Rightarrow e^2 = 1 - \frac{2}{a}$ ...(iii)

Substituting the value of $e^2$ in eq. (i) we get ;

$\Rightarrow a^2 + \frac{9}{4} - 3a = a^2\left(1 - \frac{2}{a}\right)$

$\Rightarrow a = \frac{9}{4}$

$\therefore$ from eq.(iii) we get ;

$e^2 = 1 - \frac{2}{a} = 1 - \frac{8}{9} = \frac{1}{9}$

$\Rightarrow e = \frac{1}{3}$


---

## Q89 · Probability · OK · PDF page 27

Two different families A and B are blessed with equal number of children. There are 3 tickets to be distributed amongst the children of these families so that no child gets more than one ticket. If the probability that all the tickets go to the children of the family B is $\frac{1}{12}$, then the number of children in each family is ?

- **(A)** 4
- **(B)** 6
- **(C)** 3
- **(D)** 5 ✅

**Answer:** D

**Solution:**

Let the number of children in each family be x.

Thus the total number of children in both the families are 2x.

Now, it is given that 3 tickets are distributed amongst the children of these two families. Thus, the probability that all the three tickets go to the children in family B

$= \frac{{}^xC_3}{{}^{2x}C_3} = \frac{1}{12}$

$\Rightarrow \frac{x(x - 1)(x - 2)}{2x(2x - 1)(2x - 2)} = \frac{1}{12}$

$\Rightarrow \frac{(x - 2)}{(2x - 1)} = \frac{1}{6}$

$\Rightarrow x = 5$

Thus, the number of children in each family is 5.


---

## Q90 · Integrals · OK · PDF page 27

If $\displaystyle\int \frac{\tan x}{1 + \tan x + \tan^2 x}\,dx = x - \frac{K}{\sqrt{A}}\tan^{-1}\left(\frac{K\tan x + 1}{\sqrt{A}}\right) + C$, (C is a constant of integration), then the ordered pair (K, A) is equal to -

- **(A)** (2, 3) ✅
- **(B)** (2, 1)
- **(C)** $(-2, 1)$
- **(D)** $(-2, 3)$

**Answer:** A

**Solution:**

Let $I = \displaystyle\int \frac{\tan x}{1 + \tan x + \tan^2 x}\,dx$

$\Rightarrow I = \displaystyle\int \frac{\tan x + 1 + \tan^2 x}{\tan x + 1 + \tan^2 x}\,dx - \int \frac{(1 + \tan^2 x)}{1 + \tan x + \tan^2 x}\,dx$

$\Rightarrow I = x - \displaystyle\int \frac{\sec^2 x\,dx}{1 + \tan x + \tan^2 x}$

Put $\tan x = t \Rightarrow \sec^2 x \cdot dx = dt$

$\therefore I = x - \displaystyle\int \frac{dt}{t^2 + t + \frac{1}{4} + 1 - \frac{1}{4}}$

$= x - \displaystyle\int \frac{dt}{\left(t + \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2}$

$\Rightarrow I = x - \frac{2}{\sqrt{3}}\tan^{-1}\left(\frac{t + \frac{1}{2}}{\frac{\sqrt{3}}{2}}\right) + C$

$\Rightarrow I = x - \frac{2}{\sqrt{3}}\tan^{-1}\left(\frac{2\tan x + 1}{\sqrt{3}}\right) + C$

$\therefore A = 3$ and $K = 2$.
