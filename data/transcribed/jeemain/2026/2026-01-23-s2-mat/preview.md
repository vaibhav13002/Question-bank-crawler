# 23 Jan 2026 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2026/2026-01-23-s2/careerpoint_que_1771399525.pdf`


---

## Q1 · Continuity and Differentiability · OK · PDF page 1

If $f(x) = \begin{cases} \frac{a|x| + x^2 - 2(\sin|x|)(\cos|x|)}{x} & , x \ne 0 \\ b & , x = 0 \end{cases}$ is continuous at $x = 0$, then $a + b$ is equal to :

- **(A)** 1
- **(B)** 2 ✅
- **(C)** 0
- **(D)** 4

**Answer:** B

**Solution:**

$f(x) = \begin{cases} \frac{a|x| + x^2 - 2\sin|x|\cos|x|}{x} & ; x \ne 0 \\ b & ; x = 0 \end{cases}$

for continuity

$\lim_{x \to 0^-} f(x) = \lim_{x \to 0^+} f(x) = f(0)$

$\lim_{h \to 0} \frac{ah + h^2 - 2(\sin h)\cos h}{-h} = \lim_{h \to 0} \frac{ah + h^2 - 2(\sin h)\cos h}{h}$

or $-a + 2 = a - 2 = b$

$2a = 4$

$a = 2, b = 0$

$\therefore a + b = 2$


---

## Q2 · Trigonometric Functions · OK · PDF page 1

Let $\frac{\pi}{2} \lt \theta \lt \pi$ and $\cot\theta = -\frac{1}{2\sqrt{2}}$. Then the value of $\sin\left(\frac{15\theta}{2}\right)(\cos 8\theta + \sin 8\theta) + \cos\left(\frac{15\theta}{2}\right)(\cos 8\theta - \sin 8\theta)$ is equal to :

- **(A)** $\frac{1 - \sqrt{2}}{\sqrt{3}}$ ✅
- **(B)** $-\frac{\sqrt{2}}{\sqrt{3}}$
- **(C)** $\frac{\sqrt{2} - 1}{\sqrt{3}}$
- **(D)** $\frac{\sqrt{2}}{\sqrt{3}}$

**Answer:** A

**Solution:**

$\frac{\pi}{2} \lt \theta \lt \pi$ and $\cot\theta = -\frac{1}{2\sqrt{2}}$

$\Rightarrow \sin\left(\frac{15\theta}{2}\right)(\cos 8\theta + \sin 8\theta) + \cos\left(\frac{15\theta}{2}\right)(\cos 8\theta - \sin 8\theta)$

$\Rightarrow \sin\left(\frac{15\theta}{2}\right)\cos 8\theta - \cos\left(\frac{15\theta}{2}\right)\sin 8\theta + \sin\frac{15\theta}{2}\sin 8\theta + \cos\frac{15\theta}{2}\cos 8\theta$

$\Rightarrow \sin\left(\frac{15\theta}{2} - 8\theta\right) + \cos\left(\frac{15\theta}{2} - 8\theta\right)$

$\Rightarrow \cos\frac{\theta}{2} - \sin\frac{\theta}{2} = -\sqrt{1 - \sin\theta}$ $\left(\frac{\pi}{4} \lt \frac{\theta}{2} \lt \frac{\pi}{2}\right)$

$\Rightarrow$ given $\cot\theta = -\frac{1}{2\sqrt{2}}, \sin\theta = \frac{2\sqrt{2}}{3}$

$\Rightarrow -\sqrt{1 - \sin\theta} = -\sqrt{\frac{3 - 2\sqrt{2}}{3}} = -\frac{\left(\sqrt{2} - 1\right)}{\sqrt{3}}$

$= \frac{1 - \sqrt{2}}{\sqrt{3}}$


---

## Q3 · Vector Algebra · OK · PDF page 2

Let $\vec{a} = \hat{i} - 2\hat{j} + 3\hat{k}, \vec{b} = 2\hat{i} + \hat{j} - \hat{k}, \vec{c} = \lambda\hat{i} + \hat{j} + \hat{k}$ and $\vec{v} = \vec{a} \times \vec{b}$. If $\vec{v} \cdot \vec{c} = 11$ and the length of the projection of $\vec{b}$ on $\vec{c}$ is p, then $9p^2$ is equal to :

- **(A)** 9
- **(B)** 6
- **(C)** 4
- **(D)** 12 ✅

**Answer:** D

**Solution:**

$\vec{a} = \hat{i} - 2\hat{j} + 3\hat{k}, \vec{b} = 2\hat{i} + \hat{j} - \hat{k}, \vec{c} = \lambda\hat{i} + \hat{j} + \hat{k}$, and $\vec{v} = \vec{a} \times \vec{b}$. If $\vec{v} \cdot \vec{c} = 11$

$\Rightarrow \vec{v} \cdot \vec{c} = 11$

$\Rightarrow \left(\vec{a} \times \vec{b}\right) \cdot \vec{c} = 11$

$\Rightarrow \begin{vmatrix} 1 & -2 & 3 \\ 2 & 1 & -1 \\ \lambda & 1 & 1 \end{vmatrix} = 11$

$\Rightarrow 12 - \lambda = 11$

$\Rightarrow \lambda = 1$

Length of projection of $\vec{b}$ on $\vec{c} = \vec{b} \cdot \hat{c}$

$\Rightarrow \left|\left(2\hat{i} + \hat{j} - \hat{k}\right) \cdot \frac{\left(\hat{i} + \hat{j} + \hat{k}\right)}{\sqrt{3}}\right| = \frac{2 + 1 - 1}{\sqrt{3}} = p = \frac{2}{\sqrt{3}}$

$\Rightarrow 9p^2 = 9\left(\frac{4}{3}\right) = 12$


---

## Q4 · Straight Lines · OK · PDF page 2

Let A(1, 2) and C(&minus;3, &minus;6) be two diagonally opposite vertices of a rhombus, whose sides AD and BC are parallel to the line $7x - y = 14$. If $B(\alpha, \beta)$ and $D(\gamma, \delta)$ are the other two vertices, then $|\alpha + \beta + \gamma + \delta|$ is equal to :

- **(A)** 9
- **(B)** 3
- **(C)** 6 ✅
- **(D)** 1

**Answer:** C

**Solution:**

<img src="images/jeemain-2026-01-23-s2-mat-q4/1.png" alt="rhombus ABCD with A(1, 2), C(-3, -6), diagonals meeting at O, side BC parallel to 7x - y = 14">

Given the points of B and D are $(\alpha, \beta)$ and $(\gamma, \delta)$ and mid point of A and C is $(-1, -2)$

So $\frac{\alpha + \gamma}{2} = -1$ and $\frac{\beta + \delta}{2} = -2$

$|\alpha + \gamma + \beta + \delta| = 6$


---

## Q5 · Relations and Functions · OK · PDF page 3

Consider two sets $A = \lbrace x \in \mathbb{Z} : \left|\left(|x - 3| - 3\right)\right| \le 1\rbrace$ and $B = \left\lbrace x \in \mathbb{R} - \lbrace 1, 2\rbrace : \frac{(x - 2)(x - 4)}{x - 1}\log_e(|x - 2|) = 0\right\rbrace$. Then the number of onto functions $f : A \rightarrow B$ is equal to :

- **(A)** 62 ✅
- **(B)** 79
- **(C)** 32
- **(D)** 81

**Answer:** A

**Solution:**

A : $\left||x - 3| - 3\right| \le 1$

$\Rightarrow -1 \le |x - 3| - 3 \le 1$

$2 \le |x - 3| \le 4$

$2 \le (x - 3) \le 4$ or $-4 \le (x - 3) \le -2$

$5 \le x \le 7$ or $-1 \le x \le 1$

$A = \lbrace -1, 0, 1, 5, 6, 7\rbrace$

$B \Rightarrow x = 4, |x - 2| = 1 \Rightarrow x = 3$ or 1 (reject)

$B = \lbrace 3, 4\rbrace$

Number of onto functions from A to $B = 2^6 - 2 = 62$


---

## Q6 · Determinants · OK · PDF page 3

The system of linear equations

$x + y + z = 6$

$2x + 5y + az = 36$

$x + 2y + 3z = b$

has

- **(A)** unique solution for a = 8 and b = 16
- **(B)** infinitely many solutions for a = 8 and b = 14 ✅
- **(C)** infinitely many solutions for a = 8 and b = 16
- **(D)** unique solution for a = 8 and b = 14

**Answer:** B

**Solution:**

If $D = \begin{vmatrix} 1 & 1 & 1 \\ 2 & 5 & a \\ 1 & 2 & 3 \end{vmatrix} = 0 \Rightarrow a = 8$

If $D_1 = \begin{vmatrix} 6 & 1 & 1 \\ 36 & 5 & a \\ b & 2 & 3 \end{vmatrix} = 0 \Rightarrow ab - 5b - 12a + 54 = 0$.

If $D_2 = \begin{vmatrix} 1 & 6 & 1 \\ 2 & 36 & a \\ 1 & b & 3 \end{vmatrix} = 0 \Rightarrow ab - 6a - 2b - 36 = 0$

If $D_3 = \begin{vmatrix} 1 & 1 & 6 \\ 2 & 5 & 36 \\ 1 & 2 & b \end{vmatrix} = 0 \Rightarrow b = 14$

For a = 8 &amp; b = 14 $\Rightarrow D_1$ &amp; $D_2$ are also zero

For a = 8 &amp; b = 14 $\Rightarrow D = D_1 = D_2 = D_3 = 0$

$\Rightarrow$ infinitely many solutions.


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 4

The sum of all the real solutions of the equation $\log_{(x+3)}\left(6x^2 + 28x + 30\right) = 5 - 2\log_{(6x+10)}\left(x^2 + 6x + 9\right)$ is equal to :

- **(A)** 2
- **(B)** 1
- **(C)** 0 ✅
- **(D)** 4

**Answer:** C

**Solution:**

$\log_{x+3}[(x + 3)(6x + 10)] = 5 - 2\log_{6x+10}(x + 3)^2$

$1 + \log_{x+3}(6x + 10) = 5 - 4\log_{6x+10}(x + 3)$

Let $\log_{(x+3)}(6x + 10) = A$

$\Rightarrow A + \frac{4}{A} = 4$ or $A = 2$

$\Rightarrow \log_{(x+3)}(6x + 10) = 2$

$\Rightarrow 6x + 10 = (x + 3)^2$

$\Rightarrow 6x + 10 = x^2 + 9 + 6x$

$\Rightarrow x^2 = 1, x = \pm 1$

So sum of roots = 0


---

## Q8 · Conic Sections · OK · PDF page 4

If the points of intersection of the ellipses $x^2 + 2y^2 - 6x - 12y + 23 = 0$ and $4x^2 + 2y^2 - 20x - 12y + 35 = 0$ lie on a circle of radius r and centre (a, b), then the value of $ab + 18r^2$ is

- **(A)** 53
- **(B)** 51
- **(C)** 52
- **(D)** 55 ✅

**Answer:** D

**Solution:**

By family of curve, equation of circle will be

$\Rightarrow S_1 + \lambda S_2 = 0$

$\Rightarrow \left(x^2 + 2y^2 - 6x - 12y + 23\right) + \lambda\left(4x^2 + 2y^2 - 20x - 12y + 35\right) = 0$

$\Rightarrow$ for circle coeff. of $x^2$ = coeff. of $y^2$

$\Rightarrow \lambda = \frac{1}{2}$

So equation of circle is

$\Rightarrow x^2 + y^2 - \frac{16}{3}x - 6y + \frac{27}{2} = 0$

Centre $\left(\frac{8}{3}, 3\right)$: Radius $r = \sqrt{\frac{47}{18}} = r$

$\therefore ab + 18r^2 = 8 + 47 = 55$


---

## Q9 · Conic Sections · OK · PDF page 4

Let PQ be a chord of the hyperbola $\frac{x^2}{4} - \frac{y^2}{b^2} = 1$, perpendicular to the x-axis such that OPQ is an equilateral triangle, O being the centre of the hyperbola. If the eccentricity of the hyperbola is $\sqrt{3}$, then the area of the triangle OPQ is :

- **(A)** $2\sqrt{3}$
- **(B)** $\frac{8\sqrt{3}}{5}$ ✅
- **(C)** $\frac{11}{5}$
- **(D)** $\frac{9}{5}$

**Answer:** B

**Solution:**

$e = \sqrt{1 + \frac{b^2}{4}} = \sqrt{3} \Rightarrow b^2 = 8$

$\therefore$ Hyperbola $\frac{x^2}{4} - \frac{y^2}{8} = 1$

<img src="images/jeemain-2026-01-23-s2-mat-q9/1.png" alt="hyperbola with O at the centre, P(2 sec θ, 2√2 tan θ) and Q on the right branch, PQ vertical through M, angle POM = 30°">

$\frac{PM}{OM} = \tan 30^\circ$

$\Rightarrow \frac{2\sqrt{2}\tan\theta}{2\sec\theta} = \frac{1}{\sqrt{3}} \Rightarrow \sin\theta = \frac{1}{\sqrt{6}}$

Area $= 2 \times \frac{1}{2} \times OM \times MP$

$= 2\sec\theta \times 2\sqrt{2}\tan\theta$

$= 4\sqrt{2}\frac{\sin\theta}{\cos^2\theta} = 4\sqrt{2} \times \frac{1}{\sqrt{6} \times \left(1 - \frac{1}{6}\right)} = \frac{8\sqrt{3}}{5}$


---

## Q10 · Vector Algebra · OK · PDF page 5

Let $\vec{a}, \vec{b}, \vec{c}$ be three vectors such that $\vec{a} \times \vec{b} = 2\left(\vec{a} \times \vec{c}\right)$. If $|\vec{a}| = 1, |\vec{b}| = 4, |\vec{c}| = 2$, and the angle between $\vec{b}$ and $\vec{c}$ is $60^\circ$, then $|\vec{a} \cdot \vec{c}|$ is :

- **(A)** 2
- **(B)** 4
- **(C)** 0
- **(D)** 1 ✅

**Answer:** D

**Solution:**

$\vec{a} \times \vec{b} - 2\left(\vec{a} \times \vec{c}\right) = 0$

$\vec{a} \times \left(\vec{b} - 2\vec{c}\right) = 0 \Rightarrow \vec{b} - 2\vec{c} = \lambda\vec{a}$ ....(1)

$|\lambda\vec{a}|^2 = |\vec{b} - 2\vec{c}|^2 \Rightarrow \lambda^2|\vec{a}|^2 = |\vec{b}|^2 + 4|\vec{c}|^2 - 4\vec{b} \cdot \vec{c}$

$\lambda^2 = 16 + 16 - 4 \cdot 4 \cdot 2 \cdot \frac{1}{2}$

$\lambda^2 = 16$

$\lambda = \pm 4$

$\because \vec{b} - 2\vec{c} = \pm 4\vec{a}$

Dot with $\vec{c} \Rightarrow \vec{b} \cdot \vec{c} - 2|\vec{c}|^2 = \pm 4\left(\vec{a} \cdot \vec{c}\right)$

$4 \cdot 2 \cdot \frac{1}{2} - 2 \cdot 4 = \pm 4\left(\vec{a} \cdot \vec{c}\right)$

$|\vec{a} \cdot \vec{c}| = 1$


---

## Q11 · Probability · OK · PDF page 6

Bag A contains 9 white and 8 black balls, while bag B contains 6 white and 4 black balls. One ball is randomly picked up from the bag B and mixed up with the balls in the bag A. Then a ball is randomly drawn from the bag A. If the probability, that the ball drawn is white, is $\frac{p}{q}$, $\gcd(p, q) = 1$, then $p + q$ is equal to

- **(A)** 22
- **(B)** 23 ✅
- **(C)** 24
- **(D)** 21

**Answer:** B

**Solution:**

<img src="images/jeemain-2026-01-23-s2-mat-q11/1.png" alt="tree: from bag B (6W, 4B) a white ball with probability 3/5 makes bag A 10W 8B, white then 10/18; a black ball with probability 2/5 makes bag A 9W 9B, white then 9/18">

$\therefore$ P( Drawn ball is white ) $= \frac{3}{5} \times \frac{10}{18} + \frac{2}{5} \times \frac{9}{18}$

$= \frac{48}{90} = \frac{8}{15} = \frac{p}{q}$

$\therefore p + q = 23$


---

## Q12 · Application of Integrals · OK · PDF page 6

The area of the region enclosed between the circles $x^2 + y^2 = 4$ and $x^2 + (y - 2)^2 = 4$ is :

- **(A)** $\frac{2}{3}\left(2\pi - 3\sqrt{3}\right)$
- **(B)** $\frac{4}{3}\left(2\pi - 3\sqrt{3}\right)$
- **(C)** $\frac{4}{3}\left(2\pi - \sqrt{3}\right)$
- **(D)** $\frac{2}{3}\left(4\pi - 3\sqrt{3}\right)$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2026-01-23-s2-mat-q12/1.png" alt="circles of radius 2 centred at O and at (0, 2), the common region shaded, meeting at (√3, 1)">

$A = 2\int_0^{\sqrt{3}}\left[\sqrt{4 - x^2} - \left(2 - \sqrt{4 - x^2}\right)\right]dx$

$= 2\int_0^{\sqrt{3}}\left(2\sqrt{4 - x^2} - 2\right)dx$

$= 4\int_0^{\sqrt{3}}\left(\sqrt{4 - x^2} - 1\right)dx$

$= \left[4\left[\frac{1}{2}\left(x\sqrt{4 - x^2} + 4\sin^{-1}\frac{x}{2}\right) - x\right]\right]_0^{\sqrt{3}}$

$= 4\left[\frac{1}{2}\left(\sqrt{3} + 4 \times \frac{\pi}{3}\right) - \sqrt{3}\right] = 4\left[\frac{2\pi}{3} - \frac{\sqrt{3}}{2}\right]$

$= \frac{8\pi}{3} - 2\sqrt{3}$ (Sq. units)


---

## Q13 · Trigonometric Functions · OK · PDF page 7

The least value of $\left(\cos^2\theta - 6\sin\theta\cos\theta + 3\sin^2\theta + 2\right)$ is

- **(A)** &minus;1
- **(B)** $4 + \sqrt{10}$
- **(C)** $4 - \sqrt{10}$ ✅
- **(D)** 1

**Answer:** C

**Solution:**

$f(\theta) = \frac{1 + \cos 2\theta}{2} - 3\sin 2\theta + 3\left(\frac{1 - \cos 2\theta}{2}\right) + 2$

$f(\theta) = 4 - 3\sin 2\theta - \cos 2\theta$

$f(\theta) \in \left[4 - \sqrt{10}, 4 + \sqrt{10}\right]$


---

## Q14 · Integrals · OK · PDF page 7

Let $I(x) = \int \frac{3dx}{(4x + 6)\left(\sqrt{4x^2 + 8x + 3}\right)}$ and $I(0) = \frac{\sqrt{3}}{4} + 20$. If $I\left(\frac{1}{2}\right) = \frac{a\sqrt{2}}{b} + c$, where $a, b, c \in \mathbb{N}$, $\gcd(a, b) = 1$, then $a + b + c$ is equal to :

- **(A)** 29
- **(B)** 28
- **(C)** 31 ✅
- **(D)** 30

**Answer:** C

**Solution:**

Let $4x + 6 = \frac{1}{t} \Rightarrow x = \frac{\frac{1}{t} - 6}{4}$

$4dx = -\frac{dt}{t^2}$; $x + 1 = \frac{\frac{1}{t} - 2}{4}$

$\int \frac{3dx}{(4x + 6)\sqrt{4(x + 1)^2 - 1}}$

$\int \frac{3(-dt)}{4t^2 \times \frac{1}{t}\sqrt{\left(\frac{\frac{1}{t} - 2}{4}\right)^2 \times 4 - 1}}$

$-\frac{3}{4}\int \frac{dt}{t\sqrt{\frac{(1 - 2t)^2}{4t^2} - 1}}$

$-\frac{3}{4}\int \frac{dt(2t)}{t\sqrt{1 - 4t}}$

$-\frac{3}{2}\int \frac{dt}{\sqrt{1 - 4t}} = -\frac{3}{2}\left(\frac{\sqrt{1 - 4t}}{\frac{1}{2} \times -4}\right) + c$

$= \frac{3}{4}\sqrt{1 - 4t} + c \because t = \frac{1}{4x + 6}$

$= \frac{3}{4}\sqrt{1 - 4\left(\frac{1}{4x + 6}\right)} + c$

$= \frac{3}{4}\sqrt{\frac{4x + 6 - 4}{4x + 6}} + c$

$I(x) = \frac{3}{4}\sqrt{\frac{4x + 2}{4x + 6}} + c$

$I(0) = \frac{3}{4}\sqrt{\frac{2}{6}} + c$

$I(0) = \frac{\sqrt{3}}{4} + c \Rightarrow c = 20$

Hence $I(x) = \frac{3}{4}\sqrt{\frac{4x + 2}{4x + 6}} + 20$

$I\left(\frac{1}{2}\right) = \frac{3}{4}\sqrt{\frac{4}{8}} + 20$

$= \frac{3}{4\sqrt{2}} + 20$

$= \frac{3\sqrt{2}}{8} + 20$

$a + b + c = 3 + 8 + 20 = 31$


---

## Q15 · Permutations and Combinations · OK · PDF page 8

The number of ways, in which 16 oranges can be distributed to four children such that each child gets at least one orange, is

- **(A)** 429
- **(B)** 384
- **(C)** 403
- **(D)** 455 ✅

**Answer:** D

**Solution:**

Let oranges are identical then

$x_1 + x_2 + x_3 + x_4 = 16$

and $x_1, x_2, x_3, x_4 \ge 1$

or $x_1' + x_2' + x_3' + x_4' = 12$

so total number of solutions are

$= {}^{12+3}C_3 = {}^{15}C_3 = 455$


---

## Q16 · Relations and Functions · OK · PDF page 8

Let $A = \lbrace 0, 1, 2, \ldots, 9\rbrace$. Let R be a relation on A defined by $(x, y) \in R$ if and only if $|x - y|$ is a multiple of 3.

Given below are two statements:

Statement I: $n(R) = 36$

Statement II: R is an equivalence relation.

In the light of the above statements, choose the correct answer from the options given below

- **(A)** Both Statement I and Statement II are correct
- **(B)** Statement I is incorrect but Statement II is correct ✅
- **(C)** Statement I is correct but Statement II is incorrect
- **(D)** Both Statement I and Statement II are incorrect

**Answer:** B

**Solution:**

Number of form 3K = 4

Number of form 3K + 1 = 3

Number of form 3K + 2 = 3

$4 \times 4 + 3 \times 3 + 3 \times 3 = 34$ elements in relation

$\Rightarrow xRy \Rightarrow yRx$

$\Rightarrow (x - y) = 3\lambda, (y - z) = 3\mu$

$\Rightarrow (x - z) = 3(\lambda + \mu)$

R is reflexive, symmetric and transitive $S_2$ is true

Ans. $S_1$ is false but $S_2$ is true


---

## Q17 · Complex Numbers and Quadratic Equations · OK · PDF page 9

If $z = \frac{\sqrt{3}}{2} + \frac{i}{2}, i = \sqrt{-1}$, then $\left(z^{201} - i\right)^8$ is equal to

- **(A)** &minus;1
- **(B)** 0
- **(C)** 1
- **(D)** 256 ✅

**Answer:** D

**Solution:**

$z = \cos\frac{\pi}{6} + i\sin\frac{\pi}{6}$

$z^{201} = \cos\left(201\frac{\pi}{6}\right) + i\sin\left(201\frac{\pi}{6}\right) = -i$

$\left(z^{201} - i\right)^8 = (-2i)^8 = 256$


---

## Q18 · Statistics · OK · PDF page 9

If the mean and the variance of the data

<table><tr><th>Class</th><td>4 &minus; 8</td><td>8 &minus; 12</td><td>12 &minus; 16</td><td>16 &minus; 20</td></tr><tr><th>Frequency</th><td>3</td><td>$\lambda$</td><td>4</td><td>7</td></tr></table>

are $\mu$ and 19 respectively, then the value of $\lambda + \mu$ is

- **(A)** 18
- **(B)** 21
- **(C)** 20
- **(D)** 19 ✅

**Answer:** D

**Solution:**

$\mu = \frac{\sum f_ix_i}{\sum f_i} = \frac{18 + 10\lambda + 56 + 126}{14 + \lambda}$

$= \frac{200 + 10\lambda}{\lambda + 14} = 10 + \left(\frac{60}{\lambda + 14}\right)$

$\lambda + 14$ is multiple of $60 \Rightarrow \lambda = 1$ or 6 or 16. $\because$ (assuming $\mu$ is natural number)

$\sigma^2 = \frac{\sum f_ix_i^2}{\lambda + 14} - (\mu)^2$

$\sigma^2 = \frac{6^2(3) + 10^2(\lambda) + 14^2(4) + (18)^2(7)}{\lambda + 14} - \mu^2$

$\Rightarrow 19\lambda^2 - 28\lambda - 516 = 0$

$\Rightarrow \lambda = 6$

for $\lambda = 6, \mu = 10 + 3 = 13$

$\lambda + \mu = 19$


---

## Q19 · Conic Sections · OK · PDF page 10

An equilateral triangle OAB is inscribed in the parabola $y^2 = 4x$ with the vertex O at the vertex of the parabola. Then the minimum distance of the circle having AB as a diameter from the origin is

- **(A)** $4\left(3 - \sqrt{3}\right)$ ✅
- **(B)** $2\left(8 - 3\sqrt{3}\right)$
- **(C)** $4\left(6 + \sqrt{3}\right)$
- **(D)** $2\left(3 + \sqrt{3}\right)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2026-01-23-s2-mat-q19/1.png" alt="parabola with vertex O, A(at², 2at) and B(at², -2at), OA at 30° to the axis">

$M_{OA} = \frac{2t - 0}{t^2 - 0} = \frac{2}{t}$

$\frac{2}{t} = \tan 30^\circ$

$t = 2\sqrt{3}$

Req. Circle : $(x - 12)^2 + y^2 = \left(4\sqrt{3}\right)^2$

Least distance $= |CP - R|$

$= 12 - 4\sqrt{3} = 4\left(3 - \sqrt{3}\right)$


---

## Q20 · Sequences and Series · OK · PDF page 10

Let $\sum_{k=1}^{n} a_k = \alpha n^2 + \beta n$. If $a_{10} = 59$ and $a_6 = 7a_1$ then $\alpha + \beta$ is equal to

- **(A)** 12
- **(B)** 3
- **(C)** 5 ✅
- **(D)** 7

**Answer:** C

**Solution:**

$a_n = S_n - S_{n-1}$

$= \left(\alpha n^2 + \beta n\right) - \left(\alpha(n - 1)^2 + \beta(n - 1)\right)$

(1) $a_{10} \Rightarrow 19\alpha + \beta = 59$

(2) $a_6 = 7a_1 \Rightarrow 11\alpha + \beta = 7(\alpha + \beta)$

$\Rightarrow 2\alpha = 3\beta$

$\alpha = 3, \beta = 2$

$\alpha + \beta = 5$


---

## Q21 · Differential Equations · OK · PDF page 10

If the solution curve $y = f(x)$ of the differential equation $\left(x^2 - 4\right)y' - 2xy + 2x\left(4 - x^2\right)^2 = 0, x \gt 2$, passes through the point ( 3, 15 ), then the local maximum value of f is


**Answer:** 16 (± 0)

**Solution:**

$\left(x^2 - 4\right)y' - 2xy = -2x\left(x^2 - 4\right)^2$

$d\left(\frac{y}{x^2 - 4}\right) = -2x\,dx$

$y = \left(-x^2 + C\right)\left(x^2 - 4\right)$

for x = 3 y = 15 $\Rightarrow C = 12$

$y = \left(-x^2 + 12\right)\left(x^2 - 4\right)$

$y' = 0 \Rightarrow x = 2\sqrt{2}$

$y_{local\ maxi.} = \left(\left(2\sqrt{2}\right)^2 - 4\right)\left(-\left(2\sqrt{2}\right)^2 + 12\right) = 16$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 11

If the image of the point P(a, 2, a) in the line $\frac{x}{2} = \frac{y + a}{1} = \frac{z}{1}$ is Q and the image of Q in the line $\frac{x - 2b}{2} = \frac{y - a}{1} = \frac{z + 2b}{-5}$ is P, then a + b is equal to.


**Answer:** 3 (± 0)

**Solution:**

<img src="images/jeemain-2026-01-23-s2-mat-q22/1.png" alt="P(a, 2, a) and its image Q(x, y, z) in the line x/2 = (y + a)/1 = z/1, foot of the perpendicular (2λ, λ - a, λ)">

<img src="images/jeemain-2026-01-23-s2-mat-q22/2.png" alt="Q(4λ - a, 2λ - 2a - 2, 2λ - a) and its image P(a, 2, a) in the line (x - 2b)/2 = (y - a)/1 = (z + 2b)/(-5), foot (2μ + 2b, μ + a, -5μ - 2b)">

and $\frac{a + 4\lambda - a}{2} = 2\mu + 2b$

and $\frac{2\lambda - 2a - 2 + 2}{2} = \mu + a$

$\frac{2\lambda - a + a}{2} = -5\mu - 2b$

$\Rightarrow \lambda - \mu = b$

$\lambda - \mu = 2a$

$\lambda + 5\mu = -2b$

$\Rightarrow b = 2a$ and $\lambda = a, \mu = -a$

<img src="images/jeemain-2026-01-23-s2-mat-q22/3.png" alt="P(a, 2, a) with foot (2λ, λ - a, λ) on the line along 2i + j + k; for λ = a the foot is (2a, 0, a)">

$\left(a\hat{i} - 2\hat{j} + 0\hat{k}\right) \cdot \left(2\hat{i} + \hat{j} + \hat{k}\right) = 0$

$2a - 2 = 0$

$a = 1$

$b = 2a = 2 \times 1 = 2$

$a + b = 1 + 2 = 3$


---

## Q23 · Integrals · OK · PDF page 12

The number of elements in the set $S = \left\lbrace x : x \in [0, 100] \text{ and } \int_0^x t^2\sin(x - t)dt = x^2\right\rbrace$ is.....


**Answer:** 16 (± 0)

**Solution:**

$\int_0^x t^2\sin(x - t)dt = x^2$

Use by parts

$\left[t^2\cos(x - t)\right]_0^x - \int_0^x 2t \cdot \cos(x - t)dt$

$x^2 - 2\left[\left[-t\sin(x - t)\right]_0^x - \int_0^x -\sin(x - t)dt\right]$

$x^2 - 2[1 - \cos x]$

we have, $\int_0^x t^2\sin(x - t)dt = x^2$

$\Rightarrow x^2 - 2(1 - \cos x) = x^2$

$\Rightarrow \cos x = 1$

$x = 0, 2\pi, 4\pi, \ldots, 30\pi$

Total Elements = 16


---

## Q24 · Matrices · OK · PDF page 12

Let $A = \begin{bmatrix} 0 & 2 & -3 \\ -2 & 0 & 1 \\ 3 & -1 & 0 \end{bmatrix}$ and B be a matrix such that $B(I - A) = I + A$. Then the sum of the diagonal elements of $B^TB$ is equal to


**Answer:** 3 (± 0)

**Solution:**

$A^T = -A$

$B = (I + A)(I - A)^{-1}$

$B^T = \left((I - A)^{-1}\right)^T(I + A)^T$

$B^T = \left(I - A^T\right)^{-1}\left(I + A^T\right)$

$B^T = (I + A)^{-1}(I - A)$

$B^TB = (I + A)^{-1}(I - A)(I + A)(I - A)^{-1}$

$= (I + A)^{-1}(I + A)(I - A)(I - A)^{-1}$

$= I$

$\text{tr}\left(B^TB\right) = 3$


---

## Q25 · Permutations and Combinations · OK · PDF page 13

Let S denote the set of 4-digit numbers abcd such that $a \gt b \gt c \gt d$ and P denote the set of 5-digit numbers having product of its digits equal to 20. Then $n(S) + n(P)$ is equal to.


**Answer:** 260 (± 0)

**Solution:**

For $n(S) = {}^{10}C_4 = 210$

(5, 4, 1, 1, 1) (5, 2, 2, 1, 1)

For $n(P) = \frac{5!}{3!} + \frac{5!}{2!2!} = 50$

$n(S) + n(P) = 210 + 50 = 260$
