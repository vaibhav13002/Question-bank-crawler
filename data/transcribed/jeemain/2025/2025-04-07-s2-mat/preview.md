# 7 Apr 2025 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-04-07-s2/resonance_Mathematics-v1.pdf`


---

## Q1 · Application of Derivatives · OK · PDF page 2

Let $f : \mathbb{R} \rightarrow \mathbb{R}$ be a polynomial function of degree four having extreme values at $x = 4$ and $x = 5$. If $\lim_{x \to 0} \frac{f(x)}{x^2} = 5$, then $f(2)$ is equal to :

- **(A)** 8
- **(B)** 10 ✅
- **(C)** 14
- **(D)** 12

**Answer:** B

**Solution:**

Let $f(x) = ax^4 + bx^3 + cx^2 + dx + e$

Now, $\lim_{x \to 0} \frac{ax^4 + bx^3 + cx^2 + dx + e}{x^2} = 5$ possible only if $d = 0 = e$ and $c = 5$.

$\therefore f(x) = ax^4 + bx^3 + 5x^2$

$f'(x) = 4ax^3 + 3bx^2 + 10x$

$\because f'(4) = 0 \Rightarrow 64a + 12b + 10 = 0$; $a = \frac{1}{8}$

$f'(5) = 0 \Rightarrow 100a + 15b + 10 = 0$; $b = -\frac{3}{2}$

$\therefore f(x) = \frac{x^4}{8} - \frac{3x^3}{2} + 5x^2$

$f(2) = 2 - 12 + 20 = 10$.


---

## Q2 · Permutations and Combinations · OK · PDF page 2

Let p be the number of all triangles that can be formed by joining the vertices of a regular polygon P of n sides and q be the number of all quadrilaterals that can be formed by joining the vertices of P. If $p + q = 126$, then the eccentricity of the ellipse $\frac{x^2}{16} + \frac{y^2}{n} = 1$ is

- **(A)** $\frac{1}{2}$
- **(B)** $\frac{1}{\sqrt{2}}$ ✅
- **(C)** $\frac{\sqrt{7}}{4}$
- **(D)** $\frac{3}{4}$

**Answer:** B

**Solution:**

$p + q = 126$

${}^nC_3 + {}^nC_4 = 126 \Rightarrow {}^{n+1}C_4 = 126$

$\frac{(n + 1)(n)(n - 1)(n - 2)}{4!} = 126$

$(n + 1)(n)(n - 1)(n - 2) = 9 \times 8 \times 7 \times 6$

$n = 8$.

Ellipse : $\frac{x^2}{16} + \frac{y^2}{8} = 1$

Eccentricity $(e) = \sqrt{1 - \frac{8}{16}} = \sqrt{\frac{1}{2}} = \frac{1}{\sqrt{2}}$


---

## Q3 · Conic Sections · OK · PDF page 3

Let $A = \lbrace(\alpha, \beta) \in \mathbb{R} \times \mathbb{R} : |\alpha - 1| \le 4$ and $|\beta - 5| \le 6\rbrace$ and $B = \lbrace(\alpha, \beta) \in \mathbb{R} \times \mathbb{R} : 16(\alpha - 2)^2 + 9(\beta - 6)^2 \le 144\rbrace$. Then

- **(A)** neither $A \subset B$ nor $B \subset A$
- **(B)** $A \subset B$
- **(C)** $B \subset A$ ✅
- **(D)** $A \cup B = \lbrace(x, y) : -4 \le x \le 4, -1 \le y \le 11\rbrace$

**Answer:** C

**Solution:**

$-4 \le \alpha - 1 \le 4 \Rightarrow -3 \le \alpha \le 5$ and $-6 \le \beta - 5 \le 6 \Rightarrow -1 \le \beta \le 11$ : set A

and B : $\frac{(\alpha - 2)^2}{9} + \frac{(\beta - 6)^2}{16} \le 1$

clearly ellipse B lies between rectangle A.


---

## Q4 · Three Dimensional Geometry · OK · PDF page 3

Consider the lines $L_1 : x - 1 = y - 2 = z$ and $L_2 : x - 2 = y = z - 1$. Let the feet of the perpendiculars from the point $P(5, 1, -3)$ on the lines $L_1$ and $L_2$ be Q and R respectively. If the area of the triangle PQR is A, then $4A^2$ is equal to :

- **(A)** 147 ✅
- **(B)** 139
- **(C)** 143
- **(D)** 151

**Answer:** A

**Solution:**

Let $Q(1 + \lambda, 2 + \lambda, \lambda)$ be the foot of the perpendicular from $P(5, 1, -3)$ on $L_1$.

$(\lambda - 4) \times 1 + (\lambda + 1) \times 1 + (\lambda + 3) \times 1 = 0$

$3\lambda = 0 \Rightarrow \lambda = 0$

So $Q(1, 2, 0)$

and, with $R(2 + \mu, \mu, 1 + \mu)$ the foot of the perpendicular from P on $L_2$,

$\Rightarrow (\mu - 3) \times 1 + (\mu - 1) \times 1 + (\mu + 4) \times 1 = 0$

$3\mu = 0 \Rightarrow \mu = 0$

So $R(2, 0, 1)$

$PQ = \sqrt{16 + 1 + 9} = \sqrt{26}$, $PR = \sqrt{9 + 1 + 16} = \sqrt{26}$, $QR = \sqrt{1 + 4 + 1} = \sqrt{6}$

So Area $= \frac{1}{2} \times \text{base} \times \text{height}$

$A = \frac{1}{2} \times \sqrt{6} \times \sqrt{26 - \frac{3}{2}} = \frac{1}{2} \times \sqrt{6} \times \frac{7}{\sqrt{2}}$

$A = \frac{1}{2} \times \sqrt{6} \times \frac{7}{\sqrt{2}}$

$A = \frac{7\sqrt{3}}{2} \Rightarrow 4A^2 = 147$.


---

## Q5 · Vector Algebra · OK · PDF page 4

Let $\vec{a}$ and $\vec{b}$ be the vectors of the same magnitude such that $\frac{|\vec{a} + \vec{b}| + |\vec{a} - \vec{b}|}{|\vec{a} + \vec{b}| - |\vec{a} - \vec{b}|} = \sqrt{2} + 1$. Then $\frac{|\vec{a} + \vec{b}|^2}{|\vec{a}|^2}$ is :

- **(A)** $4 + 2\sqrt{2}$
- **(B)** $2 + \sqrt{2}$ ✅
- **(C)** $2 + 4\sqrt{2}$
- **(D)** $1 + \sqrt{2}$

**Answer:** B

**Solution:**

$\frac{2|\vec{a} + \vec{b}|}{2|\vec{a} - \vec{b}|} = \frac{\sqrt{2} + 2}{\sqrt{2}}$

$\Rightarrow |\vec{a} + \vec{b}| = (1 + \sqrt{2})|\vec{a} - \vec{b}|$

$\Rightarrow |\vec{a}|^2 + |\vec{b}|^2 + 2\vec{a} \cdot \vec{b} = (3 + 2\sqrt{2})(|\vec{a}|^2 + |\vec{b}|^2 - 2\vec{a} \cdot \vec{b})$

$\Rightarrow 2|\vec{a}|^2 + 2\vec{a} \cdot \vec{b} = (3 + 2\sqrt{2})(2|\vec{a}|^2 - 2\vec{a} \cdot \vec{b})$

$\Rightarrow 2\vec{a} \cdot \vec{b}(4 + 2\sqrt{2}) = (2 + 2\sqrt{2})2|\vec{a}|^2$

$\Rightarrow 2\vec{a} \cdot \vec{b}(2 + \sqrt{2}) = (1 + \sqrt{2})2|\vec{a}|^2$

$\frac{|\vec{a} + \vec{b}|^2}{|\vec{a}|^2} = 1 + \frac{|\vec{b}|^2}{|\vec{a}|^2} + \frac{2\vec{a} \cdot \vec{b}}{|\vec{a}|^2}$

$= 2 + \frac{2(1 + \sqrt{2})}{\sqrt{2}(\sqrt{2} + 1)}$

$= 2 + \sqrt{2}$


---

## Q6 · Sequences and Series · OK · PDF page 5

Let $a_n$ be the n<sup>th</sup> term of an A.P. If $S_n = a_1 + a_2 + a_3 + \ldots + a_n = 700$, $a_6 = 7$ and $S_7 = 7$, then $a_n$ is equal to :

- **(A)** 70
- **(B)** 65
- **(C)** 64 ✅
- **(D)** 56

**Answer:** C

**Solution:**

$a_6 = 7 \Rightarrow a + 5d = 7$ ...(i)

$S_7 = 7 \Rightarrow \frac{7}{2}[2a + 6d] = 7 \Rightarrow a + 3d = 1$ ...(ii)

(i) and (ii) : $a = -8$, $d = 3$.

Again: $S_n = 700$

$\frac{n}{2}[2 \cdot (-8) + (n - 1)(3)] = 700$

$3n^2 - 19n - 1400 = 0$

$n = 25, -\frac{56}{3}$ (Rejected)

$a_n = a_{25} = a + 24d = -8 + 24 \times 3 = 64$.


---

## Q7 · Conic Sections · OK · PDF page 5

Let the length of a latus rectum of an ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ be 10. If its eccentricity is the minimum value of the function $f(t) = t^2 + t + \frac{11}{12}$, $t \in \mathbb{R}$, then $a^2 + b^2$ is equal to :

- **(A)** 125
- **(B)** 120
- **(C)** 115
- **(D)** 126 ✅

**Answer:** D

**Solution:**

Given :

Length of L.R. $\frac{2b^2}{a} = 10 \Rightarrow b^2 = 5a$ ...(i)

$e = \min f(t) = \frac{-D}{4a} = \frac{4 \cdot 1 \cdot \frac{11}{12} - 1}{4 \cdot 1} = \frac{2}{3}$

$e^2 = \frac{4}{9} \Rightarrow 1 - \frac{b^2}{a^2} = \frac{4}{9} \Rightarrow \frac{b^2}{a^2} = \frac{5}{9}$ ...(ii)

Equation (i) and (ii) : $a = 9$, $b^2 = 45$

$a^2 + b^2 = 81 + 45 = 126$.


---

## Q8 · Conic Sections · OK · PDF page 5

Let $e_1$ and $e_2$ be the eccentricities of the ellipse $\frac{x^2}{b^2} + \frac{y^2}{25} = 1$ and the hyperbola $\frac{x^2}{16} - \frac{y^2}{b^2} = 1$, respectively. If $b \lt 5$ and $e_1 e_2 = 1$, then the eccentricity of the ellipse having its axes along the coordinate axes and passing through all four foci (two of the ellipse and two of the hyperbola) is :

- **(A)** $\frac{4}{5}$
- **(B)** $\frac{\sqrt{3}}{2}$
- **(C)** $\frac{3}{5}$ ✅
- **(D)** $\frac{\sqrt{7}}{4}$

**Answer:** C

**Solution:**

E: $\frac{x^2}{b^2} + \frac{y^2}{25} = 1$; $5 \gt b$ $\therefore e_1 = \sqrt{1 - \frac{b^2}{25}}$, foci $(0, \pm 5e_1)$

H: $\frac{x^2}{16} - \frac{y^2}{b^2} = 1 \Rightarrow e_2 = \sqrt{1 + \frac{b^2}{16}}$, foci $(\pm 4e_2, 0)$

$\because e_1 e_2 = 1 \Rightarrow \sqrt{1 - \frac{b^2}{25}}\sqrt{1 + \frac{b^2}{16}} = 1 \Rightarrow b^2 = 9$

$e_1 = \frac{4}{5}$, $e_2 = \frac{5}{4}$

Ellipse passing through $(\pm 5, 0)$ and $(0, \pm 4)$ is $\frac{x^2}{25} + \frac{y^2}{16} = 1$

$e = \sqrt{1 - \frac{16}{25}} = \frac{3}{5}$


---

## Q9 · Trigonometric Functions · OK · PDF page 6

The number of solutions of the equation $\cos 2\theta \cos\frac{\theta}{2} + \cos\frac{5\theta}{2} = 2\cos^3\frac{5\theta}{2}$ in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ is

- **(A)** 6
- **(B)** 7 ✅
- **(C)** 5
- **(D)** 9

**Answer:** B

**Solution:**

$\cos 2\theta \cos\left(\frac{\theta}{2}\right) = \cos\left(\frac{5\theta}{2}\right)\left[2\cos^2\left(\frac{5\theta}{2}\right) - 1\right]$

$2\cos 2\theta \cos\left(\frac{\theta}{2}\right) = 2\cos\left(\frac{5\theta}{2}\right)\cos(5\theta)$

$\cos\left(\frac{5\theta}{2}\right) + \cos\left(\frac{3\theta}{2}\right) = \cos\left(\frac{5\theta}{2}\right) + \cos\left(\frac{15\theta}{2}\right)$

$\Rightarrow \frac{15\theta}{2} = 2n\pi \pm \frac{3\theta}{2}$, $n \in I$

$\theta = \frac{n\pi}{3}, \frac{2n\pi}{9}$

But $\theta \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$

$\therefore \theta = 0, \frac{\pi}{3}, -\frac{\pi}{3}, -\frac{2\pi}{9}, \frac{2\pi}{9}, -\frac{4\pi}{9}, \frac{4\pi}{9}$


---

## Q10 · Application of Integrals · OK · PDF page 6

If the area of the region $\lbrace(x, y) : 1 + x^2 \le y \le \min\lbrace x + 7, 11 - 3x\rbrace\rbrace$ is A, then 3A is equal to

- **(A)** 47
- **(B)** 49
- **(C)** 50 ✅
- **(D)** 46

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-04-07-s2-mat-q10/1.png" alt="Region between y = 1 + x^2 and the lines y = x + 7 and y = 11 - 3x, from x = -2 to x = 2, shaded">

$A = \int_{-2}^{1} \left((x + 7) - (x^2 + 1)\right)dx + \int_{1}^{2} \left((11 - 3x) - (x^2 + 1)\right)dx$

$A = \left(\frac{x^2}{2} - \frac{x^3}{3} + 6x\right)_{-2}^{1} + \left(10x - \frac{3x^2}{2} - \frac{x^3}{3}\right)_{1}^{2}$

$A = \frac{50}{3} \Rightarrow 3A = 50$


---

## Q11 · Three Dimensional Geometry · OK · PDF page 7

Let the equation of the line passing through the point $\left(0, -\frac{1}{2}, 0\right)$ and perpendicular to the lines $\vec{r} = \lambda(\hat{i} + a\hat{j} + b\hat{k})$ and $\vec{r} = (\hat{i} - \hat{j} - 6\hat{k}) + \mu(-b\hat{i} + a\hat{j} + 5\hat{k})$ is $\frac{x - 1}{-2} = \frac{y + 4}{d} = \frac{z - c}{-4}$, then $a + b + c + d$ is equal to

- **(A)** 12
- **(B)** 13
- **(C)** 10
- **(D)** 14 ✅

**Answer:** D

**Solution:**

$\vec{B} \times \vec{C} = (\hat{i} + a\hat{j} + b\hat{k}) \times (-b\hat{i} + a\hat{j} + 5\hat{k}) = (5a - ab)\hat{i} - (5 + b^2)\hat{j} + (a + ab)\hat{k}$

Equation of given line : $\frac{x - 1}{-2} = \frac{y + 4}{d} = \frac{z - c}{-4}$ ...(i)

$\left(0, -\frac{1}{2}, 0\right)$ lies on (i) : $+\frac{1}{2} = \frac{7/2}{d} = \frac{c}{4} \Rightarrow d = 7, c = 2$

Again : $\vec{B} \times \vec{C}$ is parallel to equation (i) :

$\therefore \frac{5a - ab}{-2} = \frac{-(5 + b^2)}{d} = \frac{a + ab}{-4}$

$\frac{a(5 - b)}{-2} = \frac{5 + b^2}{-7} = \frac{a(1 + b)}{-4}$

$\Rightarrow b = 3, a = 2$.

Now, $a + b + c + d = 7 + 2 + 3 + 2 = 14$.


---

## Q12 · Probability · OK · PDF page 8

A bag contain 19 unbiased coins and one coin with head on both sides. One coin drawn at random is tossed and head turns up. If the probability that the drawn coin was unbiased, is $\frac{m}{n}$, $\gcd(m, n) = 1$, then $n^2 - m^2$ is equal to :

- **(A)** 64
- **(B)** 60
- **(C)** 80 ✅
- **(D)** 72

**Answer:** C

**Solution:**

$P(H) = \frac{19}{20} \times \frac{1}{2} + \frac{1}{20} \times 1$

Required Probability $= \frac{\frac{19}{20} \times \frac{1}{2}}{\frac{19}{20} \times \frac{1}{2} + \frac{1}{20} \times 1} = \frac{19}{19 + 2} = \frac{19}{21} = \frac{m}{n}$


---

## Q13 · Complex Numbers and Quadratic Equations · OK · PDF page 8

If the locus of $z \in \mathbb{C}$, such that $\text{Re}\left(\frac{z - 1}{2z + i}\right) + \text{Re}\left(\frac{\bar{z} - 1}{2\bar{z} - i}\right) = 2$, is a circle of radius r and centre $(a, b)$, then $\frac{15ab}{r^2}$ is equal to :

- **(A)** 18 ✅
- **(B)** 24
- **(C)** 16
- **(D)** 12

**Answer:** A

**Solution:**

$\text{Re}\left(\frac{z - 1}{2z + i}\right) + \text{Re}\left(\overline{\frac{z - 1}{2z + i}}\right) = 2$

$2\,\text{Re}\left(\frac{z - 1}{2z + i}\right) = 2 \Rightarrow \text{Re}\left(\frac{z - 1}{2z + i}\right) = 1$

$\frac{2x(x - 1) + y(2y + 1)}{4x^2 + (2y + 1)^2} = 1$

$\Rightarrow 2x^2 - 2x + 2y^2 + y = 4x^2 + 4y^2 + 4y + 1$

$\Rightarrow x^2 + y^2 + x + \frac{3}{2}y + \frac{1}{2} = 0$

$(a, b) \equiv \left(-\frac{1}{2}, -\frac{3}{4}\right)$; $r = \sqrt{\frac{1}{4} + \frac{9}{16} - \frac{1}{2}} = \frac{\sqrt{5}}{4}$


---

## Q14 · Straight Lines · OK · PDF page 8

If the orthocentre of the triangle formed by the line $y = x + 1$, $y = 4x - 8$ and $y = mx + c$ is at $(3, -1)$, then $m - c$ is :

- **(A)** 0 ✅
- **(B)** 4
- **(C)** 2
- **(D)** -2

**Answer:** A

**Solution:**

Let A be the intersection of $y = x + 1$ and $y = 4x - 8$, so $A(3, 4)$; H is $(3, -1)$ and B, C lie on $y = mx + c$. B is the point $\left(\frac{1 - c}{m - 1}, \frac{1 - c}{m - 1} + 1\right)$.

$m_{AH} = \frac{5}{0} \rightarrow \infty$ so slope of $BC = m = 0$

$m_{BH} = \frac{\frac{1 - c}{m - 1} + 2}{\frac{1 - c}{m - 1} - 3} = \frac{1 - c + 2m - 2}{1 - c - 3m + 3} = -\frac{1}{4}$

$\Rightarrow \frac{-c - 1}{-c + 4} = -\frac{1}{4}$

$\Rightarrow \frac{c + 1}{c - 4} = -\frac{1}{4}$

$\Rightarrow 4c + 4 = -c + 4$

$\Rightarrow 5c = 0 \Rightarrow c = 0$

So, $m - c = 0$


---

## Q15 · Differential Equations · OK · PDF page 9

Let $y = y(x)$ be the solution of the differential equation $(x^2 + 1)y' - 2xy = (x^4 + 2x^2 + 1)\cos x$, $y(0) = 1$. Then $\int_{-3}^{3} y(x)\,dx$ is :

- **(A)** 18
- **(B)** 30
- **(C)** 36
- **(D)** 24 ✅

**Answer:** D

**Solution:**

$\frac{dy}{dx} - \frac{2x}{1 + x^2}y = (1 + x^2)\cos x$

I.F. $= e^{\int -\frac{2x}{1 + x^2}dx} = e^{-\ln(1 + x^2)} = \frac{1}{1 + x^2}$

$y \cdot \left(\frac{1}{1 + x^2}\right) = \int (1 + x^2)\cos x \cdot \frac{1}{1 + x^2}\,dx$

$\frac{y}{1 + x^2} = \sin x + C$ $(y(0) = 1, \therefore C = 1)$; $y = (1 + x^2)(\sin x + 1)$

$\int_{-3}^{3} y\,dx = \int_{-3}^{3} (x^2 + 1)\sin x\,dx + \int_{-3}^{3} (1 + x^2)dx = 0 + 2\int_0^3 (1 + x^2)dx = 24$


---

## Q16 · Determinants · OK · PDF page 10

Let the system of equations

$x + 5y - z = 1$

$4x + 3y - 3z = 7$

$24x + y + \lambda z = \mu$

$\lambda, \mu \in \mathbb{R}$, have infinitely many solutions. The number of the solutions of this system, if x, y, z are integers and satisfy $7 \le x + y + z \le 77$, is

- **(A)** 3 ✅
- **(B)** 4
- **(C)** 5
- **(D)** 6

**Answer:** A

**Solution:**

Infinitely many solutions of system : $(x, y, z) = \left(\frac{32 + 12z}{17}, \frac{z - 3}{17}, z\right)$

Solve : $x + 5y = 1 + z$, $4x + 3y = 7 + 3z$

$\because 7 \le x + y + z \le 77$

$7 \le \frac{32 + 12z}{17} + \frac{z - 3}{17} + z \le 77$

$\Rightarrow 3 \le z \le 42.66$ but since $z \in I$, $\therefore 3 \le z \le 42$

$\Rightarrow 0 \le z - 3 \le 39$

But $y = \frac{z - 3}{17} \in I$

$\therefore z - 3 = 0, 17, 34$

$z = 3, 20, 37$


---

## Q17 · Complex Numbers and Quadratic Equations · OK · PDF page 10

The number of real roots of the equation $x|x - 2| + 3|x - 3| + 1 = 0$ is :

- **(A)** 4
- **(B)** 3
- **(C)** 2
- **(D)** 1 ✅

**Answer:** D

**Solution:**

<table><tr><th>Case-I : $-\infty \lt x \le 2$ ...(i)</th><th>Case-II : $2 \lt x \le 3$ ...(iii)</th><th>Case-III : $x \gt 3$ ...(v)</th></tr><tr><td>Eq: $-x^2 + 2x - 3x + 9 + 1 = 0$<br>$x^2 + x - 10 = 0$<br>$x = \frac{-1 \pm \sqrt{41}}{2}$ ...(ii)<br>(i) $\cap$ (ii) : $x = \frac{-1 - \sqrt{41}}{2}$</td><td>Eq: $x^2 - 2x - 3x + 9 + 1 = 0$<br>$x^2 - 5x + 10 = 0$<br>Imaginary roots ...(iv)<br>(iii) $\cap$ (iv) $x \in \phi$</td><td>Eq: $x^2 - 2x + 3x - 9 + 1 = 0$<br>$x^2 + x - 8 = 0$<br>$x = \frac{-1 \pm \sqrt{33}}{2}$ ...(vi)<br>(v) $\cap$ (vi) $x \in \phi$</td></tr></table>

Only one solution, $x = \frac{-1 - \sqrt{41}}{2}$


---

## Q18 · Probability · OK · PDF page 11

Let a random variable X takes values 0, 1, 2, 3 with $P(X = 0) = P(X = 1) = p$, $P(X = 2) = P(X = 3)$ and $E(X^2) = 2E(X)$. Then the value of $8p - 1$ is:

- **(A)** 2 ✅
- **(B)** 0
- **(C)** 3
- **(D)** 1

**Answer:** A

**Solution:**

Let $P(X = 0) = P(X = 1) = \alpha = p$ and $P(X = 2) = P(X = 3) = \beta$

So $2\alpha + 2\beta = 1 \Rightarrow \alpha + \beta = \frac{1}{2}$ ...(1)

$E(X^2) = 2E(X)$

$\alpha \cdot 0^2 + \alpha \cdot 1^2 + \beta \cdot 2^2 + \beta \cdot 3^2 = 2(\alpha \times 0 + \alpha \times 1 + \beta \times 2 + \beta \times 3)$

$\alpha + 4\beta + 9\beta = 2(\alpha + 2\beta + 3\beta)$

$\alpha + 13\beta = 2\alpha + 10\beta$

$\alpha = 3\beta$ ...(2)

From (1) & (2) $\Rightarrow 3\beta + \beta = \frac{1}{2} \Rightarrow \beta = \frac{1}{8}$ & $\alpha = \frac{3}{8} = p$

$8p - 1 = 2$


---

## Q19 · Relations and Functions · OK · PDF page 11

If the range of the function $f(x) = \frac{5 - x}{x^2 - 3x + 2}$, $x \ne 1, 2$, is $(-\infty, \alpha] \cup [\beta, \infty)$, then $\alpha^2 + \beta^2$ is equal to :

- **(A)** 190
- **(B)** 192
- **(C)** 188
- **(D)** 194 ✅

**Answer:** D

**Solution:**

$y = \frac{5 - x}{x^2 - 3x + 2} \Rightarrow x^2 y + (-3y + 1)x + (2y - 5) = 0$ ...(i)

Case-I: $y = 0 \rightarrow x = 5$ (Accepted)

Case-II: $y \ne 0$ then equation (i) is quadratic.

$\therefore D \ge 0 \Rightarrow (-3y + 1)^2 - 4 \cdot y \cdot (2y - 5) \ge 0$

$y^2 + 14y + 1 \ge 0$

$y \in (-\infty, -4\sqrt{3} - 7] \cup [4\sqrt{3} - 7, \infty)$

Now, $\alpha^2 + \beta^2 = (4\sqrt{3} + 7)^2 + (4\sqrt{3} - 7)^2 = 194$.


---

## Q20 · Sequences and Series · OK · PDF page 11

If the sum of the second, fourth and sixth terms of a G.P. of positive terms is 21 and the sum of its eighth, tenth and twelfth terms is 15309, then the sum of its first nine terms is :

- **(A)** 750
- **(B)** 755
- **(C)** 760
- **(D)** 757 ✅

**Answer:** D

**Solution:**

$ar + ar^3 + ar^5 = 21$ ....(1)

$ar^7 + ar^9 + ar^{11} = 15309$ ....(2)

$\frac{ar(1 + r^2 + r^4)}{ar^7(1 + r^2 + r^4)} = \frac{21}{15309}$

$r^6 = \frac{5103}{7} = 729$

$r^6 = 3^6$, $r = 3$

Now $ar(1 + r^2 + r^4) = 21$

$a \times 3 \times (1 + 9 + 81) = 21$

$a = \frac{7}{91} = \frac{1}{13}$

$S_9 = \frac{a(1 - r^9)}{1 - r} = \frac{\frac{1}{13}(1 - 3^9)}{1 - 3} = \frac{3^9 - 1}{26} = \frac{19683 - 1}{26} = 757$


---

## Q21 · Conic Sections · OK · PDF page 12

Let the lengths of the transvers and conjugate axes of a hyperbola in standard form be 2a and 2b, respectively, and one focus and the corresponding directrix of this hyperbola be $(-5, 0)$ and $5x + 9 = 0$, respectively. If the product of the focal distances of a point $(\alpha, 2\sqrt{5})$ on the hyperbola is p, then 4p is equal to \_\_\_\_\_\_


**Answer:** 189 (± 0)

**Solution:**

<img src="images/jeemain-2025-04-07-s2-mat-q21/1.png" alt="Hyperbola with focus (-ae, 0) = (-5, 0) and the corresponding directrix x = -a/e = -9/5">

$ae = 5$, $\frac{a}{e} = \frac{9}{5} \Rightarrow a = 3, e = \frac{5}{3}, b = 4$

Product of focal distances $= (ex_1 - a)(ex_1 + a) = e^2 x_1^2 - a^2 = \frac{25}{9}\alpha^2 - 9$

$\because$ Point lies on hyperbola

$\therefore \frac{\alpha^2}{9} - \frac{20}{16} = 1 \Rightarrow \frac{\alpha^2}{9} = \frac{36}{16} \Rightarrow \alpha^2 = \frac{36 \times 9}{16}$

$P = \text{Product} = \frac{25}{9}\alpha^2 - 9 = \frac{25}{9} \times \frac{36 \times 9}{16} - 9 = \frac{189}{4}$

$4P = 189$.


---

## Q22 · Limits and Derivatives · OK · PDF page 12

If the function $f(x) = \frac{\tan(\tan x) - \sin(\sin x)}{\tan x - \sin x}$ is continuous at $x = 0$, then $f(0)$ is equal to \_\_\_\_\_\_ .


**Answer:** 2 (± 0)

**Solution:**

$f(0) = \lim_{x \to 0} \frac{\tan(\tan x) - \sin(\sin x)}{\tan x - \sin x}$

$f(0) = \lim_{x \to 0} \frac{\left(\tan x + \frac{(\tan x)^3}{3} + \ldots\right) - \left(\sin x - \frac{(\sin x)^3}{3!} + \ldots\right)}{\left(x + \frac{x^3}{3} + \ldots\right) - \left(x - \frac{x^3}{3!} + \ldots\right)}$

$f(0) = \lim_{x \to 0} \frac{\left(\left(x + \frac{x^3}{3}\right) + \frac{1}{3}\left(x + \frac{x^3}{3} + \ldots\right)^3 + \ldots\right) - \left(\left(x - \frac{x^3}{3!} + \ldots\right) - \frac{1}{6}\left(x - \frac{x^3}{3!} + \ldots\right)^3\right)}{x^3\left(\frac{1}{6} + \frac{1}{3}\right) + x^5(\ldots) + \ldots}$

$f(0) = \frac{\left(\frac{1}{3} + \frac{1}{3}\right) - \left(-\frac{1}{6} - \frac{1}{6}\right)}{\frac{1}{6} + \frac{1}{3}} = 2$.


---

## Q23 · Binomial Theorem · OK · PDF page 13

The sum of the series $2 \times 1 \times {}^{20}C_4 - 3 \times 2 \times {}^{20}C_5 + 4 \times 3 \times {}^{20}C_6 - 5 \times 4 \times {}^{20}C_7 + \ldots + 18 \times 17 \times {}^{20}C_{20}$, is equal to \_\_\_\_\_\_ .


**Answer:** 34 (± 0)

**Solution:**

$(1 - x)^{20} = {}^{20}C_0 - {}^{20}C_1 x + {}^{20}C_2 x^2 - {}^{20}C_3 x^3 + \ldots + {}^{20}C_{20} x^{20}$

$\frac{(1 - x)^{20}}{x^2} = \frac{{}^{20}C_0}{x^2} - \frac{{}^{20}C_1}{x} + {}^{20}C_2 - {}^{20}C_3 x + {}^{20}C_4 x^2 + \ldots + {}^{20}C_{20} x^{18}$

Differentiate with respect to x.

$-20(1 - x)^{19} \cdot \frac{1}{x^2} + (1 - x)^{20} \cdot \left(\frac{-2}{x^3}\right) = \frac{-2}{x^3} \cdot {}^{20}C_0 + \frac{1}{x^2} \cdot {}^{20}C_1 + 0 - {}^{20}C_3 + 2x \cdot {}^{20}C_4 - \ldots + 18 \cdot x^{17}\,{}^{20}C_{20}$

Again differentiate with respect to x and put $x = 1$.

$0 = 6 \cdot {}^{20}C_0 - 2 \cdot {}^{20}C_1 + 2 \cdot 1 \cdot {}^{20}C_4 - 3 \cdot 2 \cdot {}^{20}C_5 + \ldots + 18 \cdot 17 \cdot {}^{20}C_{20}$

$2 \cdot 1 \cdot {}^{20}C_4 - 3 \cdot 2 \cdot {}^{20}C_5 + \ldots + 18 \cdot 17 \cdot {}^{20}C_{20} = 40 - 6 = 34$.


---

## Q24 · Limits and Derivatives · OK · PDF page 13

For $t \gt -1$, let $\alpha_t$ and $\beta_t$ be the roots of the equation

$\left((t + 2)^{1/7} - 1\right)x^2 + \left((t + 2)^{1/6} - 1\right)x + \left((t + 2)^{1/21} - 1\right) = 0$. If $\lim_{t \to -1^+} \alpha_t = a$ and $\lim_{t \to -1^+} \beta_t = b$, then $72(a + b)^2$ is equal to \_\_\_\_\_\_ .


**Answer:** 98 (± 0)

**Solution:**

$a + b = \lim_{t \to -1^+} (\alpha_t + \beta_t)$

$= \lim_{t \to -1^+} -\frac{(t + 2)^{1/6} - 1}{(t + 2)^{1/7} - 1}$ (0/0 form)

$= \lim_{t \to -1^+} -\frac{\frac{1}{6}(t + 2)^{-5/6}}{\frac{1}{7}(t + 2)^{-6/7}} = -\frac{7}{6}$

$72(a + b)^2 = 72 \times \frac{49}{36} = 98$


---

## Q25 · Integrals · OK · PDF page 14

If $\int \left(\frac{1}{x} + \frac{1}{x^3}\right)\sqrt[23]{3x^{-24} + x^{-26}}\,dx = -\frac{\alpha}{3(\alpha + 1)}\left(3x^\beta + x^\gamma\right)^{\frac{\alpha + 1}{\alpha}} + C$, $x \gt 0$, $(\alpha, \beta, \gamma \in \mathbb{Z})$, where C is the constant of integration, then $\alpha + \beta + \gamma$ is equal to \_\_\_\_\_\_\_\_\_\_ .


**Answer:** 19 (± 0)

**Solution:**

$\int \left(\frac{1}{x} + \frac{1}{x^3}\right)\left(\frac{3}{x^{24}} + \frac{1}{x^{26}}\right)^{\frac{1}{23}}dx$

$\int \left(\frac{1}{x^2} + \frac{1}{x^4}\right)\left(\frac{3}{x} + \frac{1}{x^3}\right)^{\frac{1}{23}}dx$

put $\frac{3}{x} + \frac{1}{x^3} = t \Rightarrow \left(-\frac{3}{x^2} - \frac{3}{x^4}\right)dx = dt$, giving $-\frac{1}{3}\int t^{1/23}\,dt$

$= -\frac{1}{3}\frac{t^{\frac{1}{23} + 1}}{\frac{1}{23} + 1} + C = -\frac{1}{3} \times \frac{23}{24} \times \left(\frac{3}{x} + \frac{1}{x^3}\right)^{\frac{24}{23}} + C$

$= -\frac{23}{72}\left(\frac{3}{x} + \frac{1}{x^3}\right)^{\frac{24}{23}} + C$ $\therefore \alpha = 23, \beta = -1, \gamma = -3$.
