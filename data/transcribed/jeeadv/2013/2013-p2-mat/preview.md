# JEE Advanced 2013 Paper 2 · Maths

20 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2013/paper2/2013_2.pdf`


---

## Q41 · Complex Numbers and Quadratic Equations · OK · PDF page 30

Let $w = \frac{\sqrt{3} + i}{2}$ and $P = \{w^n : n = 1, 2, 3, \ldots\}$. Further $H_1 = \left\lbrace z \in \mathbb{C} : \mathrm{Re}\,z > \frac{1}{2}\right\rbrace$ and $H_2 = \left\lbrace z \in \mathbb{C} : \mathrm{Re}\,z < \frac{-1}{2}\right\rbrace$, where $\mathbb{C}$ is the set of all complex numbers. If $z_1 \in P \cap H_1$, $z_2 \in P \cap H_2$ and $O$ represents the origin, then $\angle z_1 O z_2 =$

- **(A)** $\frac{\pi}{2}$
- **(B)** $\frac{\pi}{6}$
- **(C)** $\frac{2\pi}{3}$ ✅
- **(D)** $\frac{5\pi}{6}$ ✅

**Answer:** C, D

**Solution:**

$P = w^n = \cos\frac{n\pi}{6} + i\sin\frac{n\pi}{6}$, $H_1 = \mathrm{Re}\,z > \frac{1}{2}$

$z_1 = P \cap H_1 = \frac{\sqrt{3} + i}{2},\ \frac{\sqrt{3} - i}{2}$

$z_2 = P \cap H_2 = -1,\ \frac{-\sqrt{3} + i}{2},\ \frac{-\sqrt{3} - i}{2}$

$\angle z_1 O z_2 = \frac{2\pi}{3},\ \frac{5\pi}{6},\ \pi$

<img src="images/jeeadv-2013-p2-mat-q41/1.png" alt="Argand diagram with the points z1 at (sqrt3 + i)/2 and (sqrt3 - i)/2 and z2 at -1, (-sqrt3 + i)/2 and (-sqrt3 - i)/2, with the angles pi/6 and 5pi/6 marked">


---

## Q42 · Relations and Functions · OK · PDF page 30

If $3^x = 4^{x-1}$, then $x =$

- **(A)** $\frac{2\log_3 2}{2\log_3 2 - 1}$ ✅
- **(B)** $\frac{2}{2 - \log_2 3}$ ✅
- **(C)** $\frac{1}{1 - \log_4 3}$ ✅
- **(D)** $\frac{2\log_2 3}{2\log_2 3 - 1}$

**Answer:** A, B, C

**Solution:**

$3^x = 4^{x-1}$

$x = (x - 1)\log_3 4$

$x(1 - 2\log_3 2) = -2\log_3 2$

$x = \frac{2\log_3 2}{2\log_3 2 - 1}$  (A)

Again,

$x\log_2 3 = (x - 1)\cdot 2$

$x(\log_2 3 - 2) = -2$

$x = \frac{2}{2 - \log_2 3}$  (B)

$x = \frac{1}{1 - \frac{1}{2}\log_2 3} = \frac{1}{1 - \log_4 3}$  (C)


---

## Q43 · Matrices · OK · PDF page 31

Let $\omega$ be a complex cube root of unity with $\omega \neq 1$ and $P = [p_{ij}]$ be a $n \times n$ matrix with $p_{ij} = \omega^{i+j}$. Then $P^2 \neq 0$, when $n =$

- **(A)** 57
- **(B)** 55 ✅
- **(C)** 58 ✅
- **(D)** 56 ✅

**Answer:** B, C, D

**Solution:**

$n = 1$: $P = [\omega^2]$, $P^2 = [\omega^4] \neq 0$

$n = 2$: $P = \begin{bmatrix} \omega^2 &amp; \omega^3 \\ \omega^3 &amp; \omega^4 \end{bmatrix} = \begin{bmatrix} \omega^2 &amp; 1 \\ 1 &amp; \omega \end{bmatrix}$, $P^2 = \begin{bmatrix} \omega^4 + 1 &amp; \cdots \\ \cdots &amp; \cdots \end{bmatrix} \neq 0$

$n = 3$: $P = \begin{bmatrix} \omega^2 &amp; 1 &amp; \omega \\ 1 &amp; \omega &amp; \omega^2 \\ \omega &amp; \omega^2 &amp; 1 \end{bmatrix}$, $P^2 = \begin{bmatrix} 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \end{bmatrix}$

Similarly $P^2 \neq 0$ when $n$ is not a multiple of 3.


---

## Q44 · Application of Derivatives · OK · PDF page 31

The function $f(x) = 2|x| + |x + 2| - ||x + 2| - 2|x||$ has a local minimum or a local maximum at $x =$

- **(A)** $-2$ ✅
- **(B)** $\frac{-2}{3}$ ✅
- **(C)** 2
- **(D)** $\frac{2}{3}$

**Answer:** A, B

**Solution:**

$f(x) = 2|x| + |x + 2| - ||x + 2| - 2|x||$


$$
f(x) = \begin{cases} -2x - 4 &amp; x \le -2 \\ 2x + 4 &amp; -2 \lt x \le -2/3 \\ -4x &amp; -2/3 \lt x \le 0 \\ 4x &amp; 0 \lt x \le 2 \\ 2x + 4 &amp; x \gt 2 \end{cases}
$$


Graph of $y = f(x)$ is

<img src="images/jeeadv-2013-p2-mat-q44/1.png" alt="graph of y = f(x) with pieces -2x-4, 2x+4, -4x, 4x and 2x+4, touching zero at x = -2 and x = 0 and peaking at 8/3 at x = -2/3">

minima at $x = -2, 0$; maxima at $x = -2/3$


---

## Q45 · Integrals · OK · PDF page 31

For $a \in \mathbb{R}$ (the set of all real numbers), $a \neq -1$,


$$
\lim_{n \to \infty} \frac{(1^a + 2^a + \ldots + n^a)}{(n + 1)^{a-1}\left[(na + 1) + (na + 2) + \ldots + (na + n)\right]} = \frac{1}{60}
$$


Then $a =$

- **(A)** 5
- **(B)** 7 ✅
- **(C)** $\frac{-15}{2}$
- **(D)** $\frac{-17}{2}$

**Answer:** B

> ⚠️ Resonance's answer: B, D (its working gives a = 7 and a = -17/2). The official answer is B only: for a < -1 the sum does not tend to the integral, so a = -17/2 does not satisfy the limit.

**Solution:**


$$
\frac{2\sum r^a}{(n + 1)^{a-1}(2n^2 a + n^2 + n)}
$$



$$
\frac{2\sum_{r=1}^{n} \left(\frac{r}{n}\right)^a}{(1 + 1/n)^{a-1}(2na + n + 1)}
$$



$$
\frac{2\int_0^1 x^a\,dx}{2a + 1}
$$



$$
\frac{2}{(2a + 1)(a + 1)} = \frac{1}{60}
$$


$120 = (2a + 1)(a + 1)$

$a = 7, -17/2$


---

## Q46 · Conic Sections · OK · PDF page 32

Circle(s) touching $x$-axis at a distance 3 from the origin and having an intercept of length $2\sqrt{7}$ on $y$-axis is (are)

- **(A)** $x^2 + y^2 - 6x + 8y + 9 = 0$ ✅
- **(B)** $x^2 + y^2 - 6x + 7y + 9 = 0$
- **(C)** $x^2 + y^2 - 6x - 8y + 9 = 0$ ✅
- **(D)** $x^2 + y^2 - 6x - 7y + 9 = 0$

**Answer:** A, C

**Solution:**

Let $x^2 + y^2 + 2gx + 2fy + c = 0$

$g^2 - c = 0 \Rightarrow g^2 = c$  ...(i)

$2\sqrt{f^2 - c} = 2\sqrt{7} \Rightarrow f^2 - c = 7$  ...(ii)

$9 + 0 + 6g + 0 + c = 0 \Rightarrow 9 + 6g + g^2 = 0 \Rightarrow (g + 3)^2 = 0$

$g = -3$, $\therefore c = 9$

$f^2 = 16$, $f = \pm 4$

$\therefore x^2 + y^2 - 6x \pm 8y + 9 = 0$


---

## Q47 · Three Dimensional Geometry · OK · PDF page 32

Two lines $L_1 : x = 5,\ \frac{y}{3 - \alpha} = \frac{z}{-2}$ and $L_2 : x = \alpha,\ \frac{y}{-1} = \frac{z}{2 - \alpha}$ are coplanar. Then $\alpha$ can take value(s)

- **(A)** 1 ✅
- **(B)** 2
- **(C)** 3
- **(D)** 4 ✅

**Answer:** A, D

**Solution:**

$\frac{x - 5}{0} = \frac{-y}{\alpha - 3} = \frac{z}{-2}$

$\frac{x - \alpha}{0} = \frac{y}{-1} = \frac{z}{2 - \alpha}$


$$
\begin{vmatrix} 5 - \alpha &amp; 0 &amp; 0 \\ 0 &amp; 3 - \alpha &amp; -2 \\ 0 &amp; -1 &amp; 2 - \alpha \end{vmatrix} = 0
$$


$(5 - \alpha)((3 - \alpha)(2 - \alpha) - 2) = 0$

$(\alpha - 5)(\alpha^2 - 5\alpha + 4) = 0$

$\alpha = 1, 4, 5$


---

## Q48 · Trigonometric Functions · OK · PDF page 32

In a triangle $PQR$, $P$ is the largest angle and $\cos P = \frac{1}{3}$. Further the incircle of the triangle touches the sides $PQ$, $QR$ and $RP$ at $N$, $L$ and $M$ respectively, such that the lengths of $PN$, $QL$ and $RM$ are consecutive even integers. Then possible length(s) of the side(s) of the triangle is (are)

- **(A)** 16
- **(B)** 18 ✅
- **(C)** 24
- **(D)** 22 ✅

**Answer:** B, D

**Solution:**


$$
\cos P = \frac{(2n + 2)^2 + (2n + 4)^2 - (2n + 6)^2}{2(2n + 2)(2n + 4)} = \frac{1}{3}
$$


$\Rightarrow \frac{4n^2 - 16}{8(n + 1)(n + 2)} = \frac{1}{3}$

$= \frac{n^2 - 4}{2(n + 1)(n + 2)} = \frac{1}{3} \Rightarrow \frac{n - 2}{2(n + 1)} = \frac{1}{3}$

$3n - 6 = 2n + 2 \Rightarrow n = 8$

$\Rightarrow 2n + 2 = 18,\ 2n + 4 = 20,\ 2n + 6 = 22$

<img src="images/jeeadv-2013-p2-mat-q48/1.png" alt="triangle PQR with incircle touching PQ at N, QR at L and RP at M; tangent lengths n, n+2 and n+4 from P, Q and R, so the sides are 2n+2, 2n+4 and 2n+6">


---

## Q49 · Complex Numbers and Quadratic Equations · OK · PDF page 33

Let $S = S_1 \cap S_2 \cap S_3$, where $S_1 = \{z \in \mathbb{C} : |z| \lt 4\}$, $S_2 = \left\lbrace z \in \mathbb{C} : \mathrm{Im}\left[\frac{z - 1 + \sqrt{3}\,i}{1 - \sqrt{3}\,i}\right] \gt 0\right\rbrace$ and $S_3 = \{z \in \mathbb{C} : \mathrm{Re}\,z \gt 0\}$.

Area of $S =$

- **(A)** $\frac{10\pi}{3}$
- **(B)** $\frac{20\pi}{3}$ ✅
- **(C)** $\frac{16\pi}{3}$
- **(D)** $\frac{32\pi}{3}$

**Answer:** B

**Solution:**

$S_1 : x^2 + y^2 \lt 16$

$S_2 : \frac{z - 1 + \sqrt{3}\,i}{1 - i\sqrt{3}} = \frac{(x - 1) + i(y + \sqrt{3})}{1 - \sqrt{3}\,i} = \frac{\{(x - 1) + i(y + \sqrt{3})\}\{1 + \sqrt{3}\,i\}}{1 + 3}$

$S_2 : \frac{(x - 1)\sqrt{3} + y + \sqrt{3}}{9} \gt 0$

$S_2 : \sqrt{3}x + y \gt 0$ and $S_3 : x \gt 0$

$A = \frac{1}{2}r^2\theta = \frac{1}{2} \times 16 \times \frac{5\pi}{6} = \frac{40\pi}{6} = \frac{20\pi}{3}$

<img src="images/jeeadv-2013-p2-mat-q49/1.png" alt="circle of radius 4 centred at the origin with the region to the right of the y-axis and above the line y = -sqrt3 x shaded, a sector of angle 150 degrees; the point (1, -sqrt3) lies on the line">


---

## Q50 · Complex Numbers and Quadratic Equations · OK · PDF page 33

Let $S = S_1 \cap S_2 \cap S_3$, where $S_1 = \{z \in \mathbb{C} : |z| \lt 4\}$, $S_2 = \left\lbrace z \in \mathbb{C} : \mathrm{Im}\left[\frac{z - 1 + \sqrt{3}\,i}{1 - \sqrt{3}\,i}\right] \gt 0\right\rbrace$ and $S_3 = \{z \in \mathbb{C} : \mathrm{Re}\,z \gt 0\}$.

$\min_{z \in S} |1 - 3i - z| =$

- **(A)** $\frac{2 - \sqrt{3}}{2}$
- **(B)** $\frac{2 + \sqrt{3}}{2}$
- **(C)** $\frac{3 - \sqrt{3}}{2}$ ✅
- **(D)** $\frac{3 + \sqrt{3}}{2}$

**Answer:** C

> ⚠️ Resonance's working writes the line as $\sqrt{3}x + 4y = 0$; the line bounding $S_2$ is $\sqrt{3}x + y = 0$, which gives the answer shown.

**Solution:**

$\min_{z \in S} |1 - 3i - z|$ = perpendicular distance of the point $(1, -3)$ from the line $\sqrt{3}x + y = 0$

$\left|\frac{\sqrt{3} - 3}{\sqrt{3} + 1}\right| = \left|\frac{\sqrt{3} - 3}{2}\right| = \frac{3 - \sqrt{3}}{2}$


---

## Q51 · Probability · OK · PDF page 34

A box $B_1$ contains 1 white ball, 3 red balls and 2 black balls. Another box $B_2$ contains 2 white balls, 3 red balls and 4 black balls. A third box $B_3$ contains 3 white balls, 4 red balls and 5 black balls.

If 1 ball is drawn from each of the boxes $B_1$, $B_2$ and $B_3$, the probability that all 3 drawn balls are of the same colour is

- **(A)** $\frac{82}{648}$ ✅
- **(B)** $\frac{90}{648}$
- **(C)** $\frac{558}{648}$
- **(D)** $\frac{566}{648}$

**Answer:** A

**Solution:**

$P(WWW) + P(RRR) + P(BBB)$

$\left(\frac{1}{6} \times \frac{2}{9} \times \frac{3}{12}\right) + \left(\frac{3}{6} \times \frac{3}{9} \times \frac{4}{12}\right) + \left(\frac{2}{6} \times \frac{4}{9} \times \frac{5}{12}\right) \Rightarrow \frac{6 + 36 + 40}{6 \times 9 \times 12} \Rightarrow \frac{82}{648}$


---

## Q52 · Probability · OK · PDF page 34

A box $B_1$ contains 1 white ball, 3 red balls and 2 black balls. Another box $B_2$ contains 2 white balls, 3 red balls and 4 black balls. A third box $B_3$ contains 3 white balls, 4 red balls and 5 black balls.

If 2 balls are drawn (without replacement) from a randomly selected box and one of the balls is white and the other ball is red, the probability that these 2 balls are drawn from box $B_2$ is

- **(A)** $\frac{116}{181}$
- **(B)** $\frac{126}{181}$
- **(C)** $\frac{65}{181}$
- **(D)** $\frac{55}{181}$ ✅

**Answer:** D

**Solution:**

$P$(ball drawn from box 2 / one is W, one is R) $= \frac{P(A \cap B)}{P(B)}$


$$
= \frac{\frac{1}{3} \times \frac{2 \times 3}{{}^9C_2}}{\frac{1}{3}\left[\frac{1 \times 3}{{}^6C_2} + \frac{2 \times 3}{{}^9C_2} + \frac{3 \times 4}{{}^{12}C_2}\right]}
$$



$$
= \frac{\frac{2 \times 3 \times 2}{9 \times 8}}{\frac{3 \times 2}{6 \times 5} + \frac{2 \times 6 \times 2}{9 \times 8} + \frac{3 \times 4 \times 2}{12 \times 11}}
$$



$$
= \frac{\frac{1}{6}}{\frac{1}{5} + \frac{1}{6} + \frac{2}{11}} = \frac{\frac{1}{6}}{\frac{66 + 55 + 60}{55 \times 60}} = \frac{55}{181}
$$



---

## Q53 · Application of Derivatives · OK · PDF page 35

Let $f : [0, 1] \rightarrow \mathbb{R}$ (the set of all real numbers) be a function. Suppose the function $f$ is twice differentiable, $f(0) = f(1) = 0$ and satisfies $f''(x) - 2f'(x) + f(x) \ge e^x$, $x \in [0, 1]$.

Which of the following is true for $0 \lt x \lt 1$?

- **(A)** $0 \lt f(x) \lt \infty$
- **(B)** $-\frac{1}{2} \lt f(x) \lt \frac{1}{2}$
- **(C)** $-\frac{1}{4} \lt f(x) \lt 1$
- **(D)** $-\infty \lt f(x) \lt 0$ ✅

**Answer:** D

**Solution:**

$f''(x) - 2f'(x) + f(x) \ge e^x$

$f''(x)e^{-x} - f'(x)e^{-x} - f'(x)e^{-x} + f(x)e^{-x} \ge 1$

$\frac{d}{dx}\left(f'(x)e^{-x}\right) - \frac{d}{dx}\left(f(x)e^{-x}\right) \ge 1$

$\frac{d}{dx}\left(f'(x)e^{-x} - f(x)e^{-x}\right) \ge 1$

$\Rightarrow \frac{d^2}{dx^2}\left(e^{-x}f(x)\right) \ge 1\ \ \forall x \in [0, 1]$

Let $\phi(x) = e^{-x}f(x)$, so $\phi(x)$ is concave upward.

$f(0) = f(1) = 0 \Rightarrow \phi(0) = 0 = \phi(1) \Rightarrow \phi(x) \lt 0 \Rightarrow f(x) \lt 0$


---

## Q54 · Application of Derivatives · OK · PDF page 35

Let $f : [0, 1] \rightarrow \mathbb{R}$ (the set of all real numbers) be a function. Suppose the function $f$ is twice differentiable, $f(0) = f(1) = 0$ and satisfies $f''(x) - 2f'(x) + f(x) \ge e^x$, $x \in [0, 1]$.

If the function $e^{-x}f(x)$ assumes its minimum in the interval $[0, 1]$ at $x = \frac{1}{4}$, which of the following is true?

- **(A)** $f'(x) \lt f(x),\ \frac{1}{4} \lt x \lt \frac{3}{4}$
- **(B)** $f'(x) \gt f(x),\ 0 \lt x \lt \frac{1}{4}$
- **(C)** $f'(x) \lt f(x),\ 0 \lt x \lt \frac{1}{4}$ ✅
- **(D)** $f'(x) \lt f(x),\ \frac{3}{4} \lt x \lt 1$

**Answer:** C

**Solution:**

$\phi'(x) \lt 0,\ x \in (0, 1/4)$ and $\phi'(x) \gt 0,\ x \in (1/4, 1)$

$\Rightarrow e^{-x}f'(x) - e^{-x}f(x) \lt 0,\ x \in (0, 1/4)$

$f'(x) \lt f(x),\ 0 \lt x \lt 1/4$


---

## Q55 · Conic Sections · OK · PDF page 36

Let $PQ$ be a focal chord of the parabola $y^2 = 4ax$. The tangents to the parabola at $P$ and $Q$ meet at a point lying on the line $y = 2x + a$, $a \gt 0$.

Length of chord $PQ$ is

- **(A)** 7a
- **(B)** 5a ✅
- **(C)** 2a
- **(D)** 3a

**Answer:** B

**Solution:**

$R$ lies on $y = 2x + a$

$\Rightarrow a\left(t - \frac{1}{t}\right) = -a$

$t - \frac{1}{t} = -1$

$\Rightarrow \left(t + \frac{1}{t}\right)^2 = 1 + 4 = 5$

$PQ = a\left(t + \frac{1}{t}\right)^2 = 5a$

<img src="images/jeeadv-2013-p2-mat-q55/1.png" alt="parabola with focal chord PQ, Q at (a/t^2, -2a/t), and the tangents meeting at R(-a, a(t - 1/t)) on the directrix">


---

## Q56 · Conic Sections · OK · PDF page 36

Let $PQ$ be a focal chord of the parabola $y^2 = 4ax$. The tangents to the parabola at $P$ and $Q$ meet at a point lying on the line $y = 2x + a$, $a \gt 0$.

If chord $PQ$ subtends an angle $\theta$ at the vertex of $y^2 = 4ax$, then $\tan\theta =$

- **(A)** $\frac{2}{3}\sqrt{7}$
- **(B)** $\frac{-2}{3}\sqrt{7}$
- **(C)** $\frac{2}{3}\sqrt{5}$
- **(D)** $\frac{-2}{3}\sqrt{5}$ ✅

**Answer:** D

**Solution:**

$t - \frac{1}{t} = -1 \Rightarrow t + \frac{1}{t} = \sqrt{5}$

$\tan\theta = \frac{\frac{2}{t} + 2t}{1 - 4} = \frac{2\left(\frac{1}{t} + t\right)}{-3} = \frac{2\sqrt{5}}{-3}$

<img src="images/jeeadv-2013-p2-mat-q56/1.png" alt="parabola y^2 = 4ax with the chord PQ, P at (at^2, 2at) and Q at (a/t^2, -2a/t), subtending angle theta at the vertex">


---

## Q57 · Application of Derivatives · OK · PDF page 37

A line $L : y = mx + 3$ meets $y$-axis at $E(0, 3)$ and the arc of the parabola $y^2 = 16x$, $0 \le y \le 6$ at the point $F(x_0, y_0)$. The tangent to the parabola at $F(x_0, y_0)$ intersects the $y$-axis at $G(0, y_1)$. The slope $m$ of the line $L$ is chosen such that the area of the triangle $EFG$ has a local maximum.

Match List I with List II and select the correct answer using the code given below the lists :

List I: P. $m =$; Q. Maximum area of $\Delta EFG$ is; R. $y_0 =$; S. $y_1 =$

List II: 1. $\frac{1}{2}$; 2. 4; 3. 2; 4. 1

- **(A)** P-4, Q-1, R-2, S-3 ✅
- **(B)** P-3, Q-4, R-1, S-2
- **(C)** P-1, Q-3, R-2, S-4
- **(D)** P-1, Q-3, R-4, S-2

**Answer:** A

**Solution:**

Tangent at $F$: $yt = x + 4t^2$; at $x = 0$, $y = 4t$, i.e. $(0, 4t)$

$(4t^2, 8t)$ satisfies the line: $8t = 4mt^2 + 3$, i.e. $4mt^2 - 8t + 3 = 0$

$\text{Area} = \frac{1}{2}\begin{vmatrix} 0 &amp; 3 &amp; 1 \\ 0 &amp; 4t &amp; 1 \\ 4t^2 &amp; 8t &amp; 1 \end{vmatrix} = \frac{1}{2}\left(4t^2(3 - 4t)\right) = 2t^2(3 - 4t)$

$A = 2[3t^2 - 4t^3]$, $\frac{dA}{dt} = 2[6t - 12t^2] = 24t(1 - 2t)$

$\frac{dA}{dt}$ changes sign from + to - at $t = \frac{1}{2}$: maxima

$G(0, 4t) \Rightarrow G(0, 2)$, so $y_1 = 2$

$(x_0, y_0) = (4t^2, 8t) = (1, 4)$, so $y_0 = 4$

$m = \frac{8t - 3}{4t^2} = \frac{1}{2}$; $\text{Area} = 2\left(\frac{3}{4} - \frac{1}{2}\right) = 2\left(\frac{3 - 2}{4}\right) = \frac{1}{2}$

<img src="images/jeeadv-2013-p2-mat-q57/1.png" alt="parabola y^2 = 16x with the line through E(0, 3) meeting the arc at F(x0, y0), crossing the axis at (9/4, 0), and the tangent at F meeting the y-axis at G">


---

## Q58 · Inverse Trigonometric Functions · OK · PDF page 38

Match List I with List II and select the correct answer using the code given below the lists :

List I: P. $\left(\frac{1}{y^2}\left(\frac{\cos(\tan^{-1}y) + y\sin(\tan^{-1}y)}{\cot(\sin^{-1}y) + \tan(\sin^{-1}y)}\right)^2 + y^4\right)^{1/2}$ takes value

Q. If $\cos x + \cos y + \cos z = 0 = \sin x + \sin y + \sin z$ then possible value of $\cos\frac{x - y}{2}$ is

R. If $\cos\left(\frac{\pi}{4} - x\right)\cos 2x + \sin x\sin 2x\sec x = \cos x\sin 2x\sec x + \cos\left(\frac{\pi}{4} + x\right)\cos 2x$ then possible value of $\sec x$ is

S. If $\cot\left(\sin^{-1}\sqrt{1 - x^2}\right) = \sin\left(\tan^{-1}(x\sqrt{6})\right)$, $x \neq 0$, then possible value of $x$ is

List II: 1. $\frac{1}{2}\sqrt{\frac{5}{3}}$; 2. $\sqrt{2}$; 3. $\frac{1}{2}$; 4. 1

- **(A)** P-4, Q-3, R-1, S-2
- **(B)** P-4, Q-3, R-2, S-1 ✅
- **(C)** P-3, Q-4, R-2, S-1
- **(D)** P-3, Q-4, R-1, S-2

**Answer:** B

**Solution:**

(P) $\left[\frac{1}{y^2}\left(\frac{\frac{1}{\sqrt{1 + y^2}} + \frac{y \cdot y}{\sqrt{1 + y^2}}}{\frac{\sqrt{1 - y^2}}{y} + \frac{y}{\sqrt{1 - y^2}}}\right)^2 + y^4\right]^{1/2} = \left(\frac{1}{y^2} \cdot y^2(1 - y^4) + y^4\right)^{1/2} = 1$. Ans. 4

<img src="images/jeeadv-2013-p2-mat-q58/1.png" alt="two right triangles used to evaluate the inverse trigonometric terms: one with legs y and 1 and hypotenuse sqrt(1 + y^2), the other with legs y and sqrt(1 - y^2) and hypotenuse 1">

(Q) $\cos x + \cos y = -\cos z$, $\sin x + \sin y = -\sin z$. Square and add: $2 + 2\cos(x - y) = 1 \Rightarrow \cos(x - y) = -\frac{1}{2}$

$\Rightarrow 2\cos^2\left(\frac{x - y}{2}\right) - 1 = -\frac{1}{2} \Rightarrow \cos\left(\frac{x - y}{2}\right) = \frac{1}{2}$. Ans. 3

(R) $\cos 2x\left(\cos\left(\frac{\pi}{4} - x\right) - \cos\left(\frac{\pi}{4} + x\right)\right) + 2\sin^2 x = 2\sin x\cos x$

$\cos 2x(\sqrt{2}\sin x) + 2\sin^2 x = 2\sin x\cos x$

$\sqrt{2}\sin x\left[\cos 2x + \sqrt{2}\sin x - \sqrt{2}\cos x\right] = 0$

Either $\sin x = 0$ or $\cos^2 x - \sin^2 x = \sqrt{2}(\cos x - \sin x)$

$\sec x = 1$, or $\cos x = \sin x \Rightarrow \sec x = \sqrt{2}$. Ans. 2 or 4

(S) $\cot(\sin^{-1}\sqrt{1 - x^2}) = \sin(\tan^{-1}(x\sqrt{6}))$

<img src="images/jeeadv-2013-p2-mat-q58/2.png" alt="two right triangles: one with legs sqrt(1 - x^2) and x and hypotenuse 1, the other with legs x sqrt6 and 1 and hypotenuse sqrt(1 + 6x^2)">

$\frac{x}{\sqrt{1 - x^2}} = \frac{x\sqrt{6}}{\sqrt{1 + 6x^2}} \Rightarrow 1 + 6x^2 = 6 - 6x^2 \Rightarrow 12x^2 = 5$

$x = \sqrt{\frac{5}{12}} = \frac{1}{2}\sqrt{\frac{5}{3}}$. Ans. 1


---

## Q59 · Three Dimensional Geometry · OK · PDF page 39

Consider the lines $L_1 : \frac{x - 1}{2} = \frac{y}{-1} = \frac{z + 3}{1}$, $L_2 : \frac{x - 4}{1} = \frac{y + 3}{1} = \frac{z + 3}{2}$ and the planes $P_1 : 7x + y + 2z = 3$, $P_2 : 3x + 5y - 6z = 4$. Let $ax + by + cz = d$ be the equation of the plane passing through the point of intersection of lines $L_1$ and $L_2$, and perpendicular to planes $P_1$ and $P_2$.

Match List I with List II and select the correct answer using the code given below the lists :

List I: P. $a =$; Q. $b =$; R. $c =$; S. $d =$

List II: 1. 13; 2. &minus;3; 3. 1; 4. &minus;2

- **(A)** P-3, Q-2, R-4, S-1 ✅
- **(B)** P-1, Q-3, R-4, S-2
- **(C)** P-3, Q-2, R-1, S-4
- **(D)** P-2, Q-4, R-1, S-3

**Answer:** A

> ⚠️ Resonance's working writes the point-plane step as (y + 7) and $b = 3$; these are typos of $(y + 2)$ and $b = -3$, corrected here.

**Solution:**

Normal of plane $P$: $\vec{n} = \begin{vmatrix} \hat{i} &amp; \hat{j} &amp; \hat{k} \\ 7 &amp; 1 &amp; 2 \\ 3 &amp; 5 &amp; -6 \end{vmatrix} = \hat{i}(-16) - \hat{j}(-42 - 6) + \hat{k}(32) = -16\hat{i} + 48\hat{j} + 32\hat{k}$

$\Rightarrow \vec{n} = \hat{i} - 3\hat{j} - 2\hat{k}$

Point of intersection of $L_1$ and $L_2$: $2k_1 + 1 = k_2 + 4$, $-k_1 = k_2 - 3$, $1 = 3k_2 - 2$, $k_2 = 1$

Point of intersection $(5, -2, -1)$

Plane: $(x - 5) - 3(y + 2) - 2(z + 1) = 0 \Rightarrow x - 3y - 2z - 5 - 6 - 2 = 0 \Rightarrow x - 3y - 2z = 13$

$\Rightarrow a = 1,\ b = -3,\ c = -2,\ d = 13$


---

## Q60 · Vector Algebra · OK · PDF page 40

Match List I with List II and select the correct answer using the code given below the lists :

List I: P. Volume of parallelepiped determined by vectors $\vec{a}$, $\vec{b}$ and $\vec{c}$ is 2. Then the volume of the parallelepiped determined by vectors $2(\vec{a} \times \vec{b})$, $3(\vec{b} \times \vec{c})$ and $(\vec{c} \times \vec{a})$ is

Q. Volume of parallelepiped determined by vectors $\vec{a}$, $\vec{b}$ and $\vec{c}$ is 5. Then the volume of the parallelepiped determined by vectors $3(\vec{a} + \vec{b})$, $(\vec{b} + \vec{c})$ and $2(\vec{c} + \vec{a})$ is

R. Area of a triangle with adjacent sides determined by vectors $\vec{a}$ and $\vec{b}$ is 20. Then the area of the triangle with adjacent sides determined by vectors $(2\vec{a} + 3\vec{b})$ and $(\vec{a} - \vec{b})$ is

S. Area of a parallelogram with adjacent sides determined by vectors $\vec{a}$ and $\vec{b}$ is 30. Then the area of the parallelogram with adjacent sides determined by vectors $(\vec{a} + \vec{b})$ and $\vec{a}$ is

List II: 1. 100; 2. 30; 3. 24; 4. 60

- **(A)** P-4, Q-2, R-3, S-1
- **(B)** P-2, Q-3, R-1, S-4
- **(C)** P-3, Q-4, R-1, S-2 ✅
- **(D)** P-1, Q-4, R-3, S-2

**Answer:** C

**Solution:**

(P) $[\vec{a}\,\vec{b}\,\vec{c}] = 2$. $\left[2(\vec{a} \times \vec{b})\ \ 3(\vec{b} \times \vec{c})\ \ (\vec{c} \times \vec{a})\right] = 6[\vec{a} \times \vec{b}\ \ \vec{b} \times \vec{c}\ \ \vec{c} \times \vec{a}] = 6[\vec{a}\,\vec{b}\,\vec{c}]^2 = 6 \times 4 = 24$. P $\to$ 3

(Q) $[\vec{a}\,\vec{b}\,\vec{c}] = 5$. $\left[3(\vec{a} + \vec{b})\ \ (\vec{b} + \vec{c})\ \ 2(\vec{c} + \vec{a})\right] = 6 \times 2[\vec{a}\,\vec{b}\,\vec{c}] = 12 \times 5 = 60$. Q $\to$ 4

(R) $\frac{1}{2}|\vec{a} \times \vec{b}| = 20$. $\Delta_1 = \frac{1}{2}|(2\vec{a} + 3\vec{b}) \times (\vec{a} - \vec{b})| = \frac{1}{2}|-2\vec{a} \times \vec{b} - 3(\vec{a} \times \vec{b})| = \frac{5}{2}|\vec{a} \times \vec{b}| = 5 \times 20 = 100$. R $\to$ 1

(S) $|\vec{a} \times \vec{b}| = 30$. $|(\vec{a} + \vec{b}) \times \vec{a}| = |\vec{b} \times \vec{a}| = 30$. S $\to$ 2
