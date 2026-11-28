# 1 Feb 2024 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-02-01-s2/careerpoint_que_1733316122.pdf`


---

## Q61 · Probability · OK · PDF page 16

Let Ajay will not appear in JEE exam with probability $p = \frac{2}{7}$, while both Ajay and Vijay will appear in the exam with probability $q = \frac{1}{5}$. Then the probability, that Ajay will appear in the exam and Vijay will not appear is :

- **(A)** $\frac{9}{35}$
- **(B)** $\frac{24}{35}$
- **(C)** $\frac{3}{35}$
- **(D)** $\frac{18}{35}$ ✅

**Answer:** D

**Solution:**

$P(A \cap B) = \frac{1}{5}$

$P(A') = \frac{2}{7}$

$\therefore P(A) = 1 - \frac{2}{7} = \frac{5}{7}$

$P(A \cap B') = P(A) - P(A \cap B)$

$= \frac{5}{7} - \frac{1}{5} = \frac{18}{35}$


---

## Q62 · Relations and Functions · OK · PDF page 17

If the domain of the function $f(x) = \frac{\sqrt{x^2 - 25}}{(4 - x^2)} + \log_{10}(x^2 + 2x - 15)$ is $(-\infty, \alpha) \cup [\beta, \infty)$, then $\alpha^2 + \beta^3$ is equal to :

- **(A)** 175
- **(B)** 150 ✅
- **(C)** 125
- **(D)** 140

**Answer:** B

**Solution:**

$f(x) = \frac{\sqrt{x^2 - 25}}{(4 - x^2)} + \log_{10}(x^2 + 2x - 15)$

$x^2 - 25 \ge 0$

$\Rightarrow x \in (-\infty, -5] \cup [5, \infty)$ ....(i)

$4 - x^2 \ne 0$

$\Rightarrow x \ne \pm 2$ ....(ii)

$x^2 + 2x - 15 \gt 0$

$(x - 3)(x + 5) \gt 0$

$x \in (-\infty, -5) \cup (3, \infty)$ ....(iii)

From (i), (ii) and (iii)

$x \in (-\infty, -5) \cup [5, \infty)$

$\therefore \alpha = -5, \beta = 5$

$\alpha^2 + \beta^3 = (-5)^2 + (5)^3 = 150$


---

## Q63 · Vector Algebra · OK · PDF page 17

Consider a $\triangle ABC$ where A(1, 3, 2), B(–2, 8, 0) and C(3, 6, 7). If the angle bisector $\angle BAC$ meets the line BC at D, then the length of the projection of the vector $\overrightarrow{AD}$ on the vector $\overrightarrow{AC}$ is :

- **(A)** $\frac{37}{2\sqrt{38}}$ ✅
- **(B)** $\frac{39}{2\sqrt{38}}$
- **(C)** $\sqrt{19}$
- **(D)** $\frac{\sqrt{38}}{2}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2024-02-01-s2-mat-q63/1.png" alt="Triangle ABC with A(1, 3, 2) at the top, B(-2, 8, 0) and C(3, 6, 7) at the base, and D on BC with the bisector AD drawn dashed">

D divides BC in ratio 1 : 1

$D : \left(\frac{1}{2}, 7, \frac{7}{2}\right)$

$\overrightarrow{AD} = \left(\frac{1}{2} - 1\right)\hat{i} + (7 - 3)\hat{j} + \left(\frac{7}{2} - 2\right)\hat{k}$

$= -\frac{1}{2}\hat{i} + 4\hat{j} + \frac{3}{2}\hat{k}$

$\Rightarrow \overrightarrow{AC} = 2\hat{i} + 3\hat{j} + 5\hat{k}$

Projection of $\overrightarrow{AD}$ on $\overrightarrow{AC}$

$= \frac{-1 + 12 + \frac{15}{2}}{\sqrt{4 + 9 + 25}} = \frac{37}{2\sqrt{38}}$


---

## Q64 · Sequences and Series · OK · PDF page 18

Let $S_n$ denote the sum of the first n terms of an arithmetic progression. If $S_{10} = 390$ and the ratio of the tenth to the fifth terms is 15 : 7, then $S_{15} - S_5$ is equal to :

- **(A)** 890
- **(B)** 690
- **(C)** 790 ✅
- **(D)** 800

**Answer:** C

**Solution:**

$S_{10} = 390$

$\frac{a_{10}}{a_5} = \frac{15}{7}$

$\frac{a + 9d}{a + 4d} = \frac{15}{7}$

$7a + 63d = 15a + 60d$

$8a - 3d = 0$ ....(1)

also, $S_{10} = 390$

$5[2a + 9d] = 390$

$2a + 9d = 78$ ....(2)

From equation (1) & (2)

$d = 8$

$\Rightarrow a = 3$

So, $S_{15} - S_5 = \frac{15}{2}[2a + 14d] - \frac{5}{2}[2a + 4d]$

$= 5[2a + 19d]$

Putting values of a and d in above equation

$S_{15} - S_5 = 5[2(3) + 19(8)]$

$S_{15} - S_5 = 790$


---

## Q65 · Complex Numbers and Quadratic Equations · OK · PDF page 18

Let $\alpha$ and $\beta$ be the roots the equation $px^2 + qx - r = 0$, where $p \ne 0$. If p, q and r be the consecutive terms of a non-constant G.P. and $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{3}{4}$, then the value of $(\alpha - \beta)^2$ is :

- **(A)** $\frac{80}{9}$ ✅
- **(B)** 9
- **(C)** 8
- **(D)** $\frac{20}{3}$

**Answer:** A

**Solution:**

Given: $px^2 + qx - r = 0$

Let $p = \frac{a}{r_1}$, $q = a$, $r = ar_1$

and $\frac{1}{\alpha} + \frac{1}{\beta} = \frac{3}{4}$

$\Rightarrow \frac{\alpha + \beta}{\alpha\beta} = \frac{3}{4}$

$\Rightarrow \frac{-\frac{q}{p}}{-\frac{r}{p}} = \frac{3}{4}$

$\Rightarrow \frac{q}{r} = \frac{3}{4}$

$\Rightarrow \frac{1}{r_1} = \frac{3}{4}$

$\Rightarrow r_1 = \frac{4}{3}$

$(\alpha - \beta)^2 = (\alpha + \beta)^2 - 4\alpha\beta$

$= \left(\frac{-q}{p}\right)^2 - 4\left(\frac{-r}{p}\right)$

$= \frac{q^2}{p^2} + \frac{4r}{p}$

$= r_1^2 + 4r_1^2 = 5r_1^2$

$= 5\left(\frac{4}{3}\right)^2 = \frac{80}{9}$


---

## Q66 · Conic Sections · OK · PDF page 19

Let the locus of the midpoints of the chords of the circle $x^2 + (y - 1)^2 = 1$ drawn from the origin intersect the line $x + y = 1$ at P and Q. Then, the length of PQ is :

- **(A)** $\sqrt{2}$
- **(B)** 1
- **(C)** $\frac{1}{\sqrt{2}}$ ✅
- **(D)** $\frac{1}{2}$

**Answer:** C

**Solution:**

Let mid-point is $(x, y)$

$x^2 + y^2 - 2y = 0$

$xx_1 + yy_1 - (y + y_1) = x_1^2 + y_1^2 - 2y_1$

It is passing through origin

So, $0 + 0 - (0 + y_1) = x_1^2 + y_1^2 - 2y_1$

$\Rightarrow -y_1 = x_1^2 + y_1^2 - 2y_1$

$\Rightarrow x_1^2 + y_1^2 - y_1 = 0$

$x^2 + y^2 - y = 0$ ...(1)

$\because$ It intersects the line $x + y = 1$

So put $x = 1 - y$ in equation (1)

$(1 - y)^2 + y^2 - y = 0$

$2y^2 - 3y + 1 = 0$

$\Rightarrow (y - 1)(2y - 1) = 0$

$\Rightarrow y = 1, \frac{1}{2}$

$\therefore$ P(0, 1) and $Q\left(\frac{1}{2}, \frac{1}{2}\right)$

So, $PQ = \sqrt{\left(\frac{1}{2} - 0\right)^2 + \left(\frac{1}{2} - 1\right)^2} = \frac{1}{\sqrt{2}}$


---

## Q67 · Three Dimensional Geometry · OK · PDF page 19

If the mirror image of the point P(3, 4, 9) in the line $\frac{x - 1}{3} = \frac{y + 1}{2} = \frac{z - 2}{1}$ is $(\alpha, \beta, \gamma)$, then $14(\alpha + \beta + \gamma)$ is :

- **(A)** 138
- **(B)** 102
- **(C)** 132
- **(D)** 108 ✅

**Answer:** D

**Solution:**

P(3, 4, 9)

$\frac{x - 1}{3} = \frac{y + 1}{2} = \frac{z - 2}{1} = \lambda$

Any point on line

Q $(3\lambda + 1, 2\lambda - 1, \lambda + 2)$

$PQ \cdot \langle 3, 2, 1 \rangle = 0$

$\langle 3\lambda - 2, 2\lambda - 5, \lambda - 7 \rangle \cdot \langle 3, 2, 1 \rangle = 0$

$9\lambda - 6 + 4\lambda - 10 + \lambda - 7 = 0$

$14\lambda - 23 = 0$

$\lambda = \frac{23}{14}$

$\therefore Q\left(\frac{83}{14}, \frac{32}{14}, \frac{51}{14}\right)$

Q is the mid-point of P(3, 4, 9) and $P'(\alpha, \beta, \gamma)$

$\frac{3 + \alpha}{2} = \frac{83}{14} \Rightarrow \alpha = \frac{62}{7}$

$\frac{4 + \beta}{2} = \frac{32}{14} \Rightarrow \beta = \frac{4}{7}$

$\frac{9 + \gamma}{2} = \frac{51}{14} \Rightarrow \gamma = -\frac{12}{7}$

Now, $14(\alpha + \beta + \gamma) = 14\left(\frac{62 + 4 - 12}{7}\right) = 108$


---

## Q68 · Binomial Theorem · OK · PDF page 20

Let m and n be the coefficients of seventh and thirteenth terms respectively in the expansion of $\left(\frac{1}{3}x^{\frac{1}{3}} + \frac{1}{2x^{\frac{2}{3}}}\right)^{18}$. Then $\left(\frac{n}{m}\right)^{\frac{1}{3}}$ is :

- **(A)** $\frac{4}{9}$
- **(B)** $\frac{1}{4}$
- **(C)** $\frac{9}{4}$ ✅
- **(D)** $\frac{1}{9}$

**Answer:** C

**Solution:**

$T_7 = m = {}^{18}C_6\left(\frac{1}{3}\right)^{12}\left(\frac{1}{2}\right)^6$

$T_{13} = n = {}^{18}C_{12}\left(\frac{1}{3}\right)^6\left(\frac{1}{2}\right)^{12}$

$\left(\frac{m}{n}\right)^{\frac{1}{3}} = \left[\frac{{}^{18}C_6\left(\frac{1}{3}\right)^{12}\left(\frac{1}{2}\right)^6}{{}^{18}C_{12}\left(\frac{1}{3}\right)^6\left(\frac{1}{2}\right)^{12}}\right]^{\frac{1}{3}} = \left[\frac{\left(\frac{1}{3}\right)^6}{\left(\frac{1}{2}\right)^6}\right]^{\frac{1}{3}} = \left[\left(\frac{2}{3}\right)^6\right]^{\frac{1}{3}} = \frac{4}{9}$

$\therefore \left(\frac{n}{m}\right)^{\frac{1}{3}} = \frac{9}{4}$


---

## Q69 · Complex Numbers and Quadratic Equations · OK · PDF page 20

If z is a complex number such that $|z| \ge 1$, then the minimum value of $\left|z + \frac{1}{2}(3 + 4i)\right|$ is :

- **(A)** 3
- **(B)** 2
- **(C)** $\frac{3}{2}$ ✅
- **(D)** $\frac{5}{2}$

**Answer:** C

**Solution:**

$|z| \ge 1$

$\left|z + \frac{1}{2}(3 + 4i)\right| \ge \left|\,|z| - \left|\frac{3}{2} + 2i\right|\,\right|$

$\ge \left|1 - \sqrt{\frac{9}{4} + 4}\right| = \left|1 - \sqrt{\frac{9 + 16}{4}}\right|$

$\ge \left|1 - \frac{5}{2}\right| = \left|\frac{2 - 5}{2}\right|$

$\ge \frac{3}{2}$

$\therefore$ Option (3) is correct.


---

## Q70 · Determinants · OK · PDF page 21

Let the system of equations $x + 2y + 3z = 5$, $2x + 3y + z = 9$, $4x + 3y + \lambda z = \mu$ have infinite number of solutions. Then $\lambda + 2\mu$ is equal to :

- **(A)** 15
- **(B)** 28
- **(C)** 22
- **(D)** 17 ✅

**Answer:** D

**Solution:**

Given $x + 2y + 3z = 5$

$2x + 3y + z = 9$

$4x + 3y + \lambda z = \mu$

$\Delta = \begin{vmatrix} 1 & 2 & 3 \\ 2 & 3 & 1 \\ 4 & 3 & \lambda \end{vmatrix}$

$\Delta = 1(3\lambda - 3) - 2(2\lambda - 4) + 3(6 - 12)$

$\Delta = 3\lambda - 3 - 4\lambda + 8 + 18 - 36$

$\Delta = -\lambda - 13$

$\Delta = 0 \Rightarrow \lambda = -13$

$\Delta_3 = \begin{vmatrix} 1 & 2 & 5 \\ 2 & 3 & 9 \\ 4 & 3 & \mu \end{vmatrix}$

$= 1(3\mu - 27) - 2(2\mu - 36) + 5(6 - 12)$

$= 3\mu - 27 - 4\mu + 72 + 30 - 60$

$= -\mu + 15 \Rightarrow \mu = 15$

$\therefore \lambda + 2\mu = -13 + 30 = 17$

Option (4) is correct.


---

## Q71 · Conic Sections · OK · PDF page 21

Let P be a point on the ellipse $\frac{x^2}{9} + \frac{y^2}{4} = 1$. Let the line passing through P and parallel to y-axis meet the circle $x^2 + y^2 = 9$ at point Q such that P and Q are on the same side of the x-axis. Then, the eccentricity of the locus of the point R on PQ such that PR : RQ = 4 : 3 as P moves on the ellipse, is :

- **(A)** $\frac{\sqrt{139}}{23}$
- **(B)** $\frac{\sqrt{13}}{7}$ ✅
- **(C)** $\frac{11}{19}$
- **(D)** $\frac{13}{21}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2024-02-01-s2-mat-q71/1.png" alt="Circle x^2 + y^2 = 9 and the ellipse inside it; a vertical line meets the ellipse at P(3cos t, 2sin t) and the circle at Q(3cos t, 3sin t), with R between them; PR = 4 and RQ = 3 on a segment below">

$h = \frac{12\cos\theta + 9\cos\theta}{7}$

$\Rightarrow \cos\theta = \frac{7h}{21}$

$k = \frac{12\sin\theta + 6\sin\theta}{7}$

$\sin\theta = \frac{7k}{18}$

$\left(\frac{7h}{21}\right)^2 + \left(\frac{7k}{18}\right)^2 = 1$

$e^2 = 1 - \frac{18^2}{21^2}$

$e^2 = \frac{21^2 - 18^2}{21^2}$

$e^2 = \frac{117}{21^2}$

$e = \frac{\sqrt{117}}{21} = \frac{\sqrt{13}}{7}$


---

## Q72 · Relations and Functions · OK · PDF page 22

Consider the relations $R_1$ and $R_2$ defined as $aR_1b \Leftrightarrow a^2 + b^2 = 1$ for all $a, b \in \mathbb{R}$ and $(a, b)R_2(c, d) \Leftrightarrow a + d = b + c$ for all $(a, b), (c, d) \in \mathbb{N} \times \mathbb{N}$. Then :

- **(A)** Neither $R_1$ nor $R_2$ is an equivalence relation
- **(B)** Only $R_2$ is an equivalence relation ✅
- **(C)** $R_1$ and $R_2$ both are equivalence relations
- **(D)** Only $R_1$ is an equivalence relation

**Answer:** B

**Solution:**

$aR_1b \Leftrightarrow a^2 + b^2 = 1$

For reflexive $(a\,R\,a)\ \forall a \in \mathbb{R}$

If $a\,R\,a$

$\Rightarrow a^2 + a^2 = 1$

$\Rightarrow 2a^2 = 1$

$\Rightarrow a = \pm\frac{1}{\sqrt{2}}$

So, $R_1$ is not reflexive as $(a, a) \notin R\ \forall a \in \mathbb{R}$

$(a, b)R_2(c, d) \Rightarrow a + d = b + c$

For reflexive

$(a, b)R_2(a, b)\ \forall (a, b) \in \mathbb{N} \times \mathbb{N}$

$a + b = b + a$

$[(a, b), (a, b)] \in R_2\ \forall (a, b) \in \mathbb{N} \times \mathbb{N}$

So $R_2$ is reflexive relation

For symmetric.

If $(a, b)R_2(c, d)$

Then $(c, d)R_2(a, b)$

So $(a, b)R_2(c, d) \Rightarrow a + d = b + c$

For $(c, d)R_2(a, b) \Rightarrow c + b = a + d$

So $R_2$ is symmetric

For transitive:

If $(a, b)R_2(c, d)$ and $(c, d)R_2(e, f)$

Then $(a, b)R_2(e, f)$

$(a, b)R_2(c, d) \Rightarrow a + d = b + c$ ... (i)

$(c, d)R_2(e, f) \Rightarrow c + f = e + d$ ... (ii)

Add equation (i) and (ii)

$a + d + c + f = b + c + e + d$

$\Rightarrow a + f = b + e$

$\Rightarrow (a, b)R_2(e, f)$

So $R_2$ is transitive

Only $R_2$ is equivalence relation.


---

## Q73 · Integrals · OK · PDF page 23

If $\int_0^{\pi/3} \cos^4 x\,dx = a\pi + b\sqrt{3}$, where a and b are rational numbers, then $9a + 8b$ is equal to :

- **(A)** 3
- **(B)** 1
- **(C)** 2 ✅
- **(D)** $\frac{3}{2}$

**Answer:** C

**Solution:**

$\int_0^{\pi/3} \cos^4 x\,dx = \frac{1}{4}\int_0^{\pi/3} (1 + \cos 2x)^2 dx = \frac{1}{4}\int_0^{\pi/3} (1 + \cos^2 2x + 2\cos 2x)\,dx$

$= \frac{1}{4}\left[\left(\frac{\pi}{3}\right) + \int_0^{\pi/3}\left(\frac{1 + \cos 4x}{2}\right)dx + \left.\frac{2\sin 2x}{2}\right|_0^{\pi/3}\right]$

$= \frac{1}{4}\left[\left(\frac{\pi}{3}\right) + \frac{1}{2}\left.\left(x + \frac{\sin 4x}{4}\right)\right|_0^{\pi/3} + \left(\sin\frac{2\pi}{3}\right)\right]$

$= \frac{1}{4}\left[\frac{\pi}{3} + \frac{1}{2}\left(\frac{\pi}{3} + \frac{1}{4}\left(\sin\frac{4\pi}{3}\right)\right) + \frac{\sqrt{3}}{2}\right]$

$= \frac{1}{4}\left[\frac{\pi}{3} + \frac{\pi}{6} + \frac{1}{8}\left(\frac{-\sqrt{3}}{2}\right) + \frac{\sqrt{3}}{2}\right]$

$= \frac{\pi}{8} + \frac{7\sqrt{3}}{64} = a\pi + b\sqrt{3}$

$\Rightarrow a = \frac{1}{8}, b = \frac{7}{64}$

$9a + 8b = 2$


---

## Q74 · Limits and Derivatives · OK · PDF page 24

Let $f(x) = \begin{cases} x - 1, & x \text{ is even} \\ 2x, & x \text{ is odd} \end{cases}$ $x \in \mathbb{N}$. If for some $a \in \mathbb{N}$, $f(f(f(a))) = 21$, then $\lim\limits_{x \to a^-} \left\{\frac{|x|^3}{a} - \left[\frac{x}{a}\right]\right\}$, where [t] denotes the greatest integer less than or equal to t, is equal to :

- **(A)** 225
- **(B)** 144 ✅
- **(C)** 169
- **(D)** 121

**Answer:** B

**Solution:**

$f(x) = \begin{cases} x - 1 & x \text{ is even} \\ 2x & x \text{ is odd} \end{cases}$ $x \in \mathbb{N}$

Let a is odd

$\Rightarrow f(a) = 2a$

$\Rightarrow f(f(a)) = 2a - 1$

$\Rightarrow f(f(f(a))) = 2(2a - 1)$

$2(2a - 1) = 21$ Not possible for any $a \in \mathbb{N}$

Let a is even

$\Rightarrow f(a) = a - 1$

$\Rightarrow f(f(a)) = 2(a - 1)$

$\Rightarrow f(f(f(a))) = 2(a - 1) - 1 = 2a - 3$

$2a - 3 = 21 \Rightarrow a = 12$

Now, $\lim\limits_{x \to 12^-} \left(\frac{|x|^3}{12} - \left[\frac{x}{12}\right]\right) = 144$


---

## Q75 · Three Dimensional Geometry · OK · PDF page 24

Let P and Q be the points on the line $\frac{x + 3}{8} = \frac{y - 4}{2} = \frac{z + 1}{2}$ which are at a distance of 6 units from the point R(1, 2, 3). If the centroid of the triangle PQR is $(\alpha, \beta, \gamma)$, then $\alpha^2 + \beta^2 + \gamma^2$ is :

- **(A)** 26
- **(B)** 18 ✅
- **(C)** 24
- **(D)** 36

**Answer:** B

**Solution:**

Any point on line $\frac{x + 3}{8} = \frac{y - 4}{2} = \frac{z + 1}{2}$

can be taken as $(8\lambda - 3, 2\lambda + 4, 2\lambda - 1)$

If at a distance of 6 units from R(1, 2, 3)

$\Rightarrow (8\lambda - 3 - 1)^2 + (2\lambda + 4 - 2)^2 + (2\lambda - 1 - 3)^2 = 36$

$\Rightarrow \lambda^2 - \lambda = 0$ {on simplification}

$\Rightarrow \lambda = 0, \lambda = 1$

Here P & Q are (–3, 4, –1) and (5, 6, 1)

Centroid of $\triangle PQR$

$(\alpha, \beta, \gamma) \equiv \left(\frac{5 - 3 + 1}{3}, \frac{6 + 4 + 2}{3}, \frac{1 - 1 + 3}{3}\right)$

$\Rightarrow \alpha = 1, \beta = 4, \gamma = 1$

$\Rightarrow \alpha^2 + \beta^2 + \gamma^2 = 18$


---

## Q76 · Continuity and Differentiability · OK · PDF page 24

Let $f(x) = |2x^2 + 5|x| - 3|$, $x \in \mathbb{R}$. If m and n denote the number of points where f is not continuous and not differentiable respectively, then $m + n$ is equal to :

- **(A)** 3 ✅
- **(B)** 5
- **(C)** 0
- **(D)** 2

**Answer:** A

**Solution:**

$f(x) = |2x^2 + 5|x| - 3|$

<img src="images/jeemain-2024-02-01-s2-mat-q76/1.png" alt="Graph of f(x): zero at x = -0.5 and x = 0.5, a peak at (0, 3) between them, and f(x) rising on either side outside these points">

Now $f(x)$ is continuous $\forall\ x \in \mathbb{R}$

but non-differentiable at $x = \frac{-1}{2}, \frac{1}{2}, 0$

$\therefore m = 0$

$n = 3$

$m + n = 3$


---

## Q77 · Statistics · OK · PDF page 25

Consider 10 observations $x_1, x_2, \ldots, x_{10}$ such that $\sum\limits_{i=1}^{10} (x_i - \alpha) = 2$ and $\sum\limits_{i=1}^{10} (x_i - \beta)^2 = 40$, where $\alpha, \beta$ are positive integers. Let the mean and the variance of the observations be $\frac{6}{5}$ and $\frac{84}{25}$ respectively. Then $\frac{\beta}{\alpha}$ is equal to :

- **(A)** 1
- **(B)** $\frac{3}{2}$
- **(C)** 2 ✅
- **(D)** $\frac{5}{2}$

**Answer:** C

**Solution:**

We have given $\bar{x}$ (mean) $= \frac{6}{5}$

Variance $= \frac{84}{25}$

$\sum\limits_{i=1}^{10} (x_i - \alpha) = 2$

$\Rightarrow x_1 + x_2 + \ldots + x_{10} - 10\alpha = 2$

$\Rightarrow \frac{x_1 + x_2 + \ldots + x_{10}}{10} - \alpha = \frac{2}{10}$

$\Rightarrow \frac{6}{5} - \alpha = \frac{2}{10}$

$\Rightarrow \alpha = 1$

and $\sum\limits_{i=1}^{10} (x_i - \beta)^2 = 40$

$(x_1 - \beta)^2 + (x_2 - \beta)^2 + \ldots + (x_{10} - \beta)^2 = 40$

$x_1^2 + x_2^2 + \ldots + x_{10}^2 + 10\beta^2 - 2\beta(x_1 + x_2 + \ldots + x_{10}) = 40$

$\Rightarrow \frac{x_1^2 + x_2^2 + \ldots + x_{10}^2}{10} + \beta^2 - \frac{2\beta(x_1 + x_2 + \ldots + x_{10})}{10} = 4$

$\Rightarrow \frac{x_1^2 + x_2^2 + \ldots + x_{10}^2}{10} - \frac{36}{25} + \frac{36}{25} + \beta^2 - 2\beta \times \frac{6}{5} = 4$

$\left[\text{Variance} = \frac{\sum\limits_{i=1}^{n} x_i^2}{n} - (\bar{x})^2\right]$

$\Rightarrow \frac{84}{25} + \frac{36}{25} + \beta^2 - \frac{12\beta}{5} - 4 = 0$

$\Rightarrow \frac{120}{25} + \beta^2 - \frac{12\beta}{5} - 4 = 0$

$\Rightarrow 25\beta^2 - 60\beta + 20 = 0 \Rightarrow 5\beta^2 - 12\beta + 4 = 0$

$\Rightarrow \beta = 2, \frac{2}{5}$

Take $\beta = 2$

$\frac{\beta}{\alpha} = \frac{2}{1} = 2$


---

## Q78 · Trigonometric Functions · OK · PDF page 26

The number of solutions of the equation $4\sin^2 x - 4\cos^3 x + 9 - 4\cos x = 0$; $x \in [-2\pi, 2\pi]$ is :

- **(A)** 2
- **(B)** 0 ✅
- **(C)** 3
- **(D)** 1

**Answer:** B

> ⚠️ Source writes 'LHS ≥ 12' in the working; the left side is at most 12 (its value at cos x = 1), which is the point of the argument. Answer unchanged.

**Solution:**

$4 - 4\cos^2 x - 4\cos^3 x - 4\cos x + 9 = 0$

$4\cos^3 x + 4\cos^2 x + 4\cos x - 13 = 0$

$\Rightarrow 4\cos^3 x + 4\cos^2 x + 4\cos x = 13$

LHS $\le 12$ can't be equal to 13.

$\therefore$ Number of solutions $= 0$


---

## Q79 · Integrals · OK · PDF page 26

The value of $\int_0^1 (2x^3 - 3x^2 - x + 1)^{\frac{1}{3}} dx$ is equal to :

- **(A)** 1
- **(B)** 0 ✅
- **(C)** 2
- **(D)** –1

**Answer:** B

**Solution:**

$I = \int_0^1 (2x^3 - 3x^2 - x + 1)^{1/3} dx$

$I = \int_0^1 \left((2x - 1)(x^2 - x - 1)\right)^{1/3} dx$

$I = \int_0^1 \left[(2(1 - x) - 1)((1 - x)^2 - (1 - x) - 1)\right]^{1/3} dx$

$I = \int_0^1 \left((1 - 2x)(x^2 - x - 1)\right)^{1/3} dx$

$I = -\int_0^1 \left((2x - 1)(x^2 - x - 1)\right)^{1/3} dx$

$I = -I$

$2I = 0$

$I = 0$


---

## Q80 · Differential Equations · BONUS · PDF page 27

Let $\alpha$ be non-zero real number. Suppose $f : \mathbb{R} \rightarrow \mathbb{R}$ is a differentiable function such that $f(0) = 2$ and $\lim\limits_{x \to -\infty} f(x) = 1$. If $f'(x) = \alpha f(x) + 3$, for all $x \in \mathbb{R}$, then $f(-\log_e 2)$ is equal to \_\_\_\_\_\_.

- **(A)** 5 ✅
- **(B)** 3 ✅
- **(C)** 7 ✅
- **(D)** 9 ✅

**Answer:** A, B, C, D

> ⚠️ Bonus: no function satisfies f(0) = 2, f'(x) = αf(x) + 3 and lim f(x) = 1 as x → −∞ (it forces α = −3, for which the limit is not 1, or f ≡ 2), so the question has no valid answer.

**Solution:**

$f'(x) = \alpha f(x) + 3$

$f'(x) + (-\alpha)f(x) = 3$

I.F. $= e^{\int -\alpha\,dx} = e^{-\alpha x}$

$\Rightarrow f(x) \cdot e^{-\alpha x} = \int 3e^{-\alpha x} dx + c$

$\Rightarrow f(x)e^{-\alpha x} = -\frac{3}{\alpha}e^{-\alpha x} + c$

$f(x) = -\frac{3}{\alpha} + ce^{\alpha x}$, $\because f(0) = 2 \Rightarrow c = 2 + \frac{3}{\alpha}$

$\Rightarrow f(x) = -\frac{3}{\alpha} + \left(2 + \frac{3}{\alpha}\right)e^{\alpha x}$

$\lim\limits_{x \to -\infty} f(x) = \lim\limits_{x \to -\infty}\left(-\frac{3}{\alpha} + ce^{\alpha x}\right) = 1$

$-\frac{3}{\alpha} + c\lim\limits_{x \to -\infty} e^{\alpha x} = 1$

$\Rightarrow \alpha = -3$ (not possible as $\alpha \gt 0$)

If $\alpha \lt 0$,

$\because f(x) = -\frac{3}{\alpha} + \left(2 + \frac{3}{\alpha}\right)e^{\alpha x}$

$\lim\limits_{x \to -\infty} e^{-\alpha x}f(x) = \lim\limits_{x \to -\infty}\left(-\frac{3}{\alpha}e^{-\alpha x} + \left(2 + \frac{3}{\alpha}\right)\right)$

$2 + \frac{3}{\alpha} = 0 \Rightarrow \alpha = -\frac{3}{2} \Rightarrow f(x) = 2\ \forall\ x \in \mathbb{R}$

$\Rightarrow \lim\limits_{x \to -\infty} f(x) = 2$ (but it is given that $\lim\limits_{x \to -\infty} f(x) = 1$)

not possible


---

## Q81 · Matrices · OK · PDF page 27

Let $A = I_2 - 2MM^T$, where M is a real matrix of order 2 × 1 such that the relation $M^TM = I_1$ holds. If $\lambda$ is a real number such that the relation $AX = \lambda X$ holds for some non-zero real matrix X of order 2 × 1, then the sum of squares of all possible values of $\lambda$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$A = I_2 - 2MM^T$

$A^2 = (I_2 - 2MM^T)(I_2 - 2MM^T) = I_2 - 2MM^T - 2MM^T + 4MM^TMM^T = I_2 - 4MM^T + 4MM^T = I_2$

$AX = \lambda X$

$A^2X = \lambda AX$

$X = \lambda(\lambda X)$

$X = \lambda^2 X$

$X(\lambda^2 - 1) = 0$

$\lambda^2 = 1$

$\lambda = \pm 1$

Sum of square of all values = 2


---

## Q82 · Straight Lines · OK · PDF page 28

Let ABC be an isosceles triangle in which A is at (–1, 0), $\angle A = \frac{2\pi}{3}$, AB = AC and B is on the positive x-axis. If $BC = 4\sqrt{3}$ and the line BC intersects the line $y = x + 3$ at $(\alpha, \beta)$, then $\frac{\beta^4}{\alpha^2}$ is \_\_\_\_\_\_.


**Answer:** 36 (± 0)

**Solution:**

<img src="images/jeemain-2024-02-01-s2-mat-q82/1.png" alt="Isosceles triangle ABC with A(-1, 0) and B(b, 0) on the x-axis, C above; angle A = 120 degrees, angles B and C = 30 degrees each, AB = AC marked equal">

$\frac{c}{\sin 30^\circ} = \frac{4\sqrt{3}}{\sin 120^\circ}$

$\Rightarrow c = 4$

$AB = |(b + 1)| = 4$

$b = 3$, $m_{AB} = 0$

$m_{BC} = \frac{-1}{\sqrt{3}}$

BC : $y = -\frac{1}{\sqrt{3}}(x - 3)$

$: \sqrt{3}y + x = 3$

Point of intersection of $y = x + 3$, $\sqrt{3}y + x = 3$

$y = \frac{6}{\sqrt{3} + 1}$ and $x = \frac{-6}{(1 + \sqrt{3})^2}$

$\frac{\beta^4}{\alpha^2} = 36$


---

## Q83 · Sequences and Series · OK · PDF page 28

If three successive terms of a G.P. with common ratio $r\ (r \gt 1)$ are the lengths of the sides of a triangle and [r] denotes the greatest integer less than or equal to r, then $3[r] + [-r]$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

Let three terms of G.P. are $\frac{a}{r}, a, ar\ (r \gt 1)$

Sum of two sides $\gt$ third side

$\frac{a}{r} + a \gt ar \Rightarrow 1 + r \gt r^2$

$\Rightarrow r^2 - r - 1 \lt 0$

$\Rightarrow \frac{1 - \sqrt{5}}{2} \lt r \lt \frac{1 + \sqrt{5}}{2}$

but $r \gt 1$

$\Rightarrow r \in \left(1, \frac{1 + \sqrt{5}}{2}\right)$

$\Rightarrow [r] = 1$ and $[-r] = -2$

$3[r] + [-r] = 3 - 2 = 1$


---

## Q84 · Permutations and Combinations · OK · PDF page 29

The lines $L_1, L_2, \ldots, L_{20}$ are distinct. For $n = 1, 2, 3, \ldots, 10$ all the lines $L_{2n-1}$ are parallel to each other and all the lines $L_{2n}$ pass through a given point P. The maximum number of points of intersection of pairs of lines from the set $\{L_1, L_2, \ldots, L_{20}\}$ is equal to \_\_\_\_\_\_.


**Answer:** 101 (± 0)

> ⚠️ Source's working labels the zero-intersection term 'Even lines C2', but the parallel lines are the odd-numbered ones (10C2 pairs, no intersections). Answer unchanged.

**Solution:**

10 lines are concurrent, 10 lines are parallel.

Odd lines $\in \{l_1, l_3, \ldots, l_{19}\}$

Even lines $\in \{l_2, l_4, \ldots, l_{20}\}$

For maximum intersection

${}^{\text{Even lines}}C_2 \times$ (Zero point of intersection) + (One line from odd) $\times$ (One line from even lines) + 1 point of intersection of concurrent lines

$= {}^{10}C_2(0) + {}^{10}C_1\,{}^{10}C_1 + 1 = 101$


---

## Q85 · Application of Integrals · OK · PDF page 29

The sum of squares of all possible values of k, for which area of the region bounded by the parabolas $2y^2 = kx$ and $ky^2 = 2(y - x)$ is maximum, is equal to \_\_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

Given $ky^2 = 2(y - x)$ ...(i)

$2y^2 = kx$ ...(ii)

Point of intersection of (i) and (ii)

$ky^2 = 2\left(y - \frac{2y^2}{k}\right)$

$\Rightarrow y = 0,\ ky = 2\left(1 - \frac{2y}{k}\right)$

$ky + \frac{4y}{k} = 2$

$y = \frac{2}{k + \frac{4}{k}} = \frac{2k}{k^2 + 4}$

$A = \int_0^{\frac{2k}{k^2 + 4}} \left(\left(y - \frac{ky^2}{2}\right) - \frac{2y^2}{k}\right)dy$

$A = \left[\frac{y^2}{2} - \left(\frac{k}{2} + \frac{2}{k}\right)\frac{y^3}{3}\right]_0^{\frac{2k}{k^2 + 4}} = \left(\frac{2k}{k^2 + 4}\right)^2\left[\frac{1}{2} - \frac{k^2 + 4}{2k}\left(\frac{1}{3}\right)\left(\frac{2k}{k^2 + 4}\right)\right] = \frac{1}{6} \times 4 \times \left(\frac{1}{k + \frac{4}{k}}\right)^2$

A.M. $\ge$ G.M.

$\frac{\left(k + \frac{4}{k}\right)}{2} \ge 2$

$k + \frac{4}{k} \ge 4$

$\therefore$ Area is maximum when $k = \frac{4}{k}$

$\therefore k^2 = 4$

$k = \pm 2$

$k_1 = 2, k_2 = -2$

$\therefore k_1^2 + k_2^2 = (+2)^2 + (-2)^2 = 4 + 4 = 8$


---

## Q86 · Continuity and Differentiability · OK · PDF page 30

If $y = \frac{(\sqrt{x} + 1)(x^2 - \sqrt{x})}{x\sqrt{x} + x + \sqrt{x}} + \frac{1}{15}(3\cos^2 x - 5)\cos^3 x$, then $96\,y'\left(\frac{\pi}{6}\right)$ is equal to \_\_\_\_\_\_.


**Answer:** 105 (± 0)

**Solution:**

$y = \frac{(\sqrt{x} + 1)(x^2 - \sqrt{x})}{x\sqrt{x} + x + \sqrt{x}} + \frac{1}{15}(3\cos^2 x - 5)\cos^3 x$

$\Rightarrow y = \frac{(\sqrt{x} + 1)\sqrt{x}(\sqrt{x} - 1)(x + \sqrt{x} + 1)}{\sqrt{x}(x + \sqrt{x} + 1)} + \frac{1}{5}\cos^5 x - \frac{1}{3}\cos^3 x$

$\Rightarrow y = x - 1 + \frac{1}{5}\cos^5 x - \frac{1}{3}\cos^3 x$

$\Rightarrow \frac{dy}{dx} = 1 + \cos^4 x(-\sin x) + \cos^2 x \cdot \sin x$

$\Rightarrow \left.\frac{dy}{dx}\right|_{x = \frac{\pi}{6}} = 1 + \left(\frac{\sqrt{3}}{2}\right)^4\left(-\frac{1}{2}\right) + \left(\frac{\sqrt{3}}{2}\right)^2\left(\frac{1}{2}\right) = \frac{35}{32}$

Required value $= 96 \times \frac{35}{32} = 105$


---

## Q87 · Vector Algebra · OK · PDF page 30

Let $\vec{a} = \hat{i} + \hat{j} + \hat{k}$, $\vec{b} = -\hat{i} - 8\hat{j} + 2\hat{k}$ and $\vec{c} = 4\hat{i} + c_2\hat{j} + c_3\hat{k}$, be three vectors such that $\vec{b} \times \vec{a} = \vec{c} \times \vec{a}$. If the angle between the vector $\vec{c}$ and the vector $3\hat{i} + 4\hat{j} + \hat{k}$ is $\theta$, then the greatest integer less than or equal to $\tan^2\theta$ is \_\_\_\_\_\_.


**Answer:** 38 (± 0)

**Solution:**

$\vec{b} \times \vec{a} = \vec{c} \times \vec{a}$

$\Rightarrow (\vec{c} - \vec{b}) \times \vec{a} = 0$

$\Rightarrow \vec{c} = \vec{b} + \lambda\vec{a}$

$\Rightarrow \vec{c} = (-1 + \lambda)\hat{i} + (-8 + \lambda)\hat{j} + (2 + \lambda)\hat{k}$

But given $\vec{c} = 4\hat{i} + c_2\hat{j} + c_3\hat{k}$

$\Rightarrow \lambda = 5, c_2 = -3$ and $c_3 = 7$

Hence $\vec{c} = 4\hat{i} - 3\hat{j} + 7\hat{k}$

Let $\vec{x} = 3\hat{i} + 4\hat{j} + \hat{k}$

If angle between $\vec{c}$ and $\vec{x}$ is $\theta$ then

$\cos\theta = \frac{12 - 12 + 7}{\sqrt{16 + 9 + 49}\sqrt{9 + 16 + 1}}$

$\tan^2\theta = \frac{1}{\cos^2\theta} - 1 = \frac{74 \times 26}{49} - 1 = 38.26$

Required value = 38


---

## Q88 · Differential Equations · OK · PDF page 30

If $\frac{dx}{dy} = \frac{1 + x - y^2}{y}$, $x(1) = 1$, then $5x(2)$ is equal to \_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

$\frac{dx}{dy} = \frac{1 + x - y^2}{y}$

$\Rightarrow \frac{dx}{dy} + \left(-\frac{1}{y}\right)x = \frac{1 - y^2}{y}$

Integrating factor (I.F.) $= e^{-\int \frac{1}{y}dy} = e^{\ln\left(\frac{1}{y}\right)} = \frac{1}{y}$

$\Rightarrow x \cdot \frac{1}{y} = \int\left(\frac{1 - y^2}{y^2}\right)dy$

$\Rightarrow x = -1 - y^2 + cy$

$x(1) = 1 \Rightarrow c = 3$

$\Rightarrow x(y) = 3y - 1 - y^2$

$5 \cdot x(2) = 5(6 - 1 - 4) = 5$


---

## Q89 · Integrals · OK · PDF page 31

Let $f : (0, \infty) \rightarrow \mathbb{R}$ and $F(x) = \int_0^x t\,f(t)\,dt$. If $F(x^2) = x^4 + x^5$, then $\sum\limits_{r=1}^{12} f(r^2)$ is equal to \_\_\_\_\_\_\_\_\_\_.


**Answer:** 219 (± 0)

**Solution:**

$\because F(x) = \int_0^x tf(t)\,dt$

$\Rightarrow F'(x) = x \cdot f(x)$ ....(i)

Also $F(x^2) = x^4 + x^5$

$\Rightarrow F(x) = x^2 + x^{\frac{5}{2}}$

$F'(x) = 2x + \frac{5}{2} \cdot x^{\frac{3}{2}}$ ...(ii)

From (i) and (ii)

$f(x) = 2 + \frac{5}{2}\sqrt{x}$

$\sum\limits_{r=1}^{12} f(r^2) = \sum\limits_{r=1}^{12}\left(2 + \frac{5}{2}r\right) = 2 \times 12 + \frac{5}{2}\left(\frac{12 \times 13}{2}\right) = 219$


---

## Q90 · Application of Integrals · OK · PDF page 31

Three points O(0, 0), $P(a, a^2)$, $Q(-b, b^2)$, $a \gt 0, b \gt 0$, are on the parabola $y = x^2$. Let $S_1$ be the area of the region bounded by the line PQ and the parabola, and $S_2$ be the area of the triangle OPQ. If the minimum value of $\frac{S_1}{S_2}$ is $\frac{m}{n}$, gcd(m, n) = 1, then m + n is equal to \_\_\_\_\_


**Answer:** 7 (± 0)

**Solution:**

<img src="images/jeemain-2024-02-01-s2-mat-q90/1.png" alt="Parabola y = x^2 with the line PQ cutting it at Q(-b, b^2) on the left and P(a, a^2) on the right, and the origin O(0, 0) at the vertex">

Equation of PQ

$y - b^2 = \frac{a^2 - b^2}{a + b}(x + b)$

$\Rightarrow y = (a - b)x + ab$

$S_1 = \int_{-b}^{a}\left((a - b)x + ab - x^2\right)dx$

$= \left.\left(\frac{(a - b)}{2}x^2 + abx - \frac{x^3}{3}\right)\right|_{-b}^{a}$

$= \frac{1}{6}(a + b)^3$

$S_2 = \frac{1}{2}\begin{vmatrix} -b & b^2 & 1 \\ 0 & 0 & 1 \\ a & a^2 & 1 \end{vmatrix} = \frac{1}{2}ab(a + b)$

$\frac{S_1}{S_2} = \frac{\frac{1}{6}(a + b)^3}{\frac{1}{2} \cdot ab(a + b)}$

$= \frac{1}{3}\frac{(a + b)^2}{ab} = \frac{1}{3}\left(\frac{a}{b} + \frac{b}{a} + 2\right)$

$\because \frac{b}{a} + \frac{a}{b} \ge 2$

$\Rightarrow \left(\frac{S_1}{S_2}\right)_{\min} = \frac{4}{3} = \frac{m}{n}$

$\Rightarrow m + n = 7$
