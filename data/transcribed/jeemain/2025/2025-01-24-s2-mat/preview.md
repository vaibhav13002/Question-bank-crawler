# 24 Jan 2025 Shift 2 · Maths

25 questions, 4 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-01-24-s2/resonance_Mathematics-v1.pdf`


---

## Q1 · Vector Algebra · OK · PDF page 2

Let $\vec{a} = 3\hat{i} - \hat{j} + 2\hat{k}$, $\vec{b} = \vec{a} \times (\hat{i} - 2\hat{k})$ and $\vec{c} = \vec{b} \times \hat{k}$. Then the projection of $\vec{c} - 2\hat{j}$ on $\vec{a}$ is :

- **(A)** $2\sqrt{7}$
- **(B)** $2\sqrt{14}$ ✅
- **(C)** $\sqrt{14}$
- **(D)** $3\sqrt{7}$

**Answer:** B

**Solution:**

$\vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & -1 & 2 \\ 1 & 0 & -2 \end{vmatrix} = 2\hat{i} + 8\hat{j} + \hat{k}$

$\vec{c} = \vec{b} \times \hat{k} = 8\hat{i} - 2\hat{j}$

$\vec{c} - 2\hat{j} = 8\hat{i} - 4\hat{j}$

Projection $= \frac{(8\hat{i} - 4\hat{j}) \cdot \vec{a}}{|\vec{a}|} = \frac{(8\hat{i} - 4\hat{j}) \cdot (3\hat{i} - \hat{j} + 2\hat{k})}{\sqrt{14}}$

$= \frac{24 + 4}{\sqrt{14}} = \frac{28}{\sqrt{14}} = 2\sqrt{14}$


---

## Q2 · Straight Lines · OK · PDF page 2

Let the points $\left(\frac{11}{2}, \alpha\right)$ lie on or inside the triangle with sides $x + y = 11$, $x + 2y = 16$ and $2x + 3y = 29$. Then the product of the smallest and the largest values of $\alpha$ is equal to :

- **(A)** 44
- **(B)** 33 ✅
- **(C)** 55
- **(D)** 22

**Answer:** B

**Solution:**

$x + y = 11$

$\frac{11}{2} + \alpha = 11$

$\alpha = \frac{11}{2}$

<img src="images/jeemain-2025-01-24-s2-mat-q2/1.png" alt="the three lines with intercepts (0, 11), (11, 0); (0, 29/3), (29/2, 0); (0, 8), (16, 0) and the vertical line x = 11/2 crossing the triangle">

$2x + 3y = 29$

$11 + 3\alpha = 29$

$\alpha = \frac{18}{3} = 6$

$6 \times \frac{11}{2} = 33$


---

## Q3 · Complex Numbers and Quadratic Equations · OK · PDF page 3

The number of real solution(s) of the equation $x^2 + 3x + 2 = \min\left\lbrace |x - 3|, |x + 2| \right\rbrace$ is :

- **(A)** 0
- **(B)** 1
- **(C)** 3
- **(D)** 2 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-01-24-s2-mat-q3/1.png" alt="graphs of y = x² + 3x + 2 and y = min{|x − 3|, |x + 2|} meeting at (−2, 0) and (0, 2); the two V-graphs cross at (1/2, 5/2)">

Total number of solutions = 2.


---

## Q4 · Differential Equations · NEEDS_REVIEW · PDF page 3

Let $f: (0, \infty) \to \mathbb{R}$ be a function which is differentiable at all points of its domain and satisfies the condition $x^2 f'(x) = 2xf(x) + 3$, with $f(1) = 4$. Then $f(2)$ is equal to :

- **(A)** 19
- **(B)** 29
- **(C)** 23
- **(D)** 39 ✅

**Answer:** D

> ⚠️ As printed the question asks for f(2), which is 39/2 and not among the options; the solution's last step gives 2f(2) = 39 (option 4), so the question presumably asks for 2f(2).

**Solution:**

Divide by $x^2$

$\frac{dy}{dx} - \frac{2}{x}y = \frac{3}{x^2}$

I.F. $= e^{\int -\frac{2}{x}dx} = e^{-2\ln x} = e^{\ln x^{-2}} = \frac{1}{x^2}$

$y \cdot \text{I.F.} = \int \frac{3}{x^2} \cdot \text{I.F.}\, dx$

$\frac{y}{x^2} = 3\int \frac{dx}{x^4}$

$\frac{y}{x^2} = \frac{-1}{x^3} + C$

$y(1) = 4 \Rightarrow 4 = -1 + C \Rightarrow C = 5$

$\frac{y}{x^2} = \frac{-1}{x^3} + 5$

$y = -\frac{1}{x} + 5x^2$

$y(2) = -\frac{1}{2} + 20 = \frac{39}{2}$

$2y(2) = 39$


---

## Q5 · Sequences and Series · OK · PDF page 3

In an arithmetic progression, if $S_{40} = 1030$ and $S_{12} = 57$, then $S_{30} - S_{10}$ is equal to :

- **(A)** 515 ✅
- **(B)** 505
- **(C)** 510
- **(D)** 525

**Answer:** A

**Solution:**

$S_n = \frac{n}{2}\left[2a + (n - 1)d\right]$

$S_{12} = \frac{12}{2}\left[2a + 11d\right] = 57$

$2a + 11d = \frac{19}{2}$ ...(1)

$S_{40} = \frac{40}{2}\left[2a + 39d\right] = 1030$

$2a + 39d = \frac{103}{2}$ ...(2)

Equation (2) – (1)

$39d - 11d = \frac{103}{2} - \frac{19}{2}$

$d = \frac{3}{2}$, $a = \frac{-7}{2}$ now

$S_{30} - S_{10} = 15\left[2a + 29d\right] - 5\left[2a + 9d\right] = 20a + 390d$

$= 20 \times \left(\frac{-7}{2}\right) + 390 \times \left(\frac{3}{2}\right) = 515$


---

## Q6 · Determinants · OK · PDF page 4

If the system of equations

$x + 2y - 3z = 2$<br>$2x + \lambda y + 5z = 5$<br>$14x + 3y + \mu z = 33$

has infinitely many solutions, then $\lambda + \mu$ is equal to :

- **(A)** 11
- **(B)** 10
- **(C)** 13
- **(D)** 12 ✅

**Answer:** D

**Solution:**

$D_2 = \begin{vmatrix} 1 & 2 & -3 \\ 2 & 5 & 5 \\ 14 & 33 & \mu \end{vmatrix} = 0$

$5\mu - 165 - 2(2\mu - 70) - 3(66 - 70) = 0$

$\mu - 165 + 140 + 12 = 0$

$\mu = 13$

$D_3 = \begin{vmatrix} 1 & 2 & 2 \\ 2 & \lambda & 5 \\ 14 & 3 & 33 \end{vmatrix} = 0$

$33\lambda - 15 - 2(66 - 70) + 2(6 - 14\lambda) = 0$

$5\lambda = -5$

$\lambda = -1$

$\lambda + \mu = 12$


---

## Q7 · Determinants · OK · PDF page 5

For some a, b, let $f(x) = \begin{vmatrix} a + \frac{\sin x}{x} & 1 & b \\ a & 1 + \frac{\sin x}{x} & b \\ a & 1 & b + \frac{\sin x}{x} \end{vmatrix}$, $x \neq 0$, $\lim_{x \to 0} f(x) = \lambda + \mu a + \nu b$. Then $(\lambda + \mu + \nu)^2$ is equal to :

- **(A)** 25
- **(B)** 16 ✅
- **(C)** 9
- **(D)** 36

**Answer:** B

**Solution:**

$\Rightarrow \begin{vmatrix} a + 1 & 1 & b \\ a & 1 + 1 & b \\ a & 1 & b + 1 \end{vmatrix} = \lambda + \mu a + \nu b$

$R_1 \to R_1 - R_2$

$R_2 \to R_2 - R_3$

$\begin{vmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ a & 1 & b + 1 \end{vmatrix} = \lambda + \mu a + \nu b$

$C_2 \to C_1 + C_2$

$\begin{vmatrix} 1 & 0 & 0 \\ 0 & 1 & -1 \\ a & a + 1 & b + 1 \end{vmatrix} = \lambda + \mu a + \nu b$

$a + b + 2 = \lambda + \mu a + \nu b$

So $\lambda = 2$, $\mu = 1$, $\nu = 1$

Now, $(\lambda + \mu + \nu)^2 = 16$


---

## Q8 · Conic Sections · OK · PDF page 5

If the equation of the parabola with vertex $V\left(\frac{3}{2}, 3\right)$ and the directrix $x + 2y = 0$ is $\alpha x^2 + \beta y^2 - \gamma xy - 30x - 60y + 225 = 0$, then $\alpha + \beta + \gamma$ is equal to :

- **(A)** 6
- **(B)** 7
- **(C)** 9 ✅
- **(D)** 8

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-01-24-s2-mat-q8/1.png" alt="parabola along its axis with the foot of the directrix at (0, 0), vertex (3/2, 3) and focus S(3, 6)">

Directrix is $x + 2y = 0$

Axis is $2x - y = 0$

$(x - 3)^2 + (y - 6)^2 = \left(\frac{x + 2y}{\sqrt{5}}\right)^2$

$5x^2 + 5y^2 - 30x - 60y + 225 = x^2 + 4y^2 + 4xy$

$4x^2 + y^2 - 4xy - 30x - 60y + 225 = 0$

$\alpha = 4$, $\beta = 1$, $\gamma = 4$

$\alpha + \beta + \gamma = 9$


---

## Q9 · Sequences and Series · OK · PDF page 6

If $7 = 5 + \frac{1}{7}(5 + \alpha) + \frac{1}{7^2}(5 + 2\alpha) + \frac{1}{7^3}(5 + 3\alpha) + \ldots \infty$, then the value of $\alpha$ is:

- **(A)** 1
- **(B)** $\frac{1}{7}$
- **(C)** $\frac{6}{7}$
- **(D)** 6 ✅

**Answer:** D

**Solution:**

$7 = 5 + \frac{1}{7}(5 + \alpha) + \frac{1}{7^2}(5 + 2\alpha) + \ldots \infty$ ...(i)

multiply with $\frac{1}{7}$ every term.

$\frac{7}{7} = \frac{5}{7} + \frac{1}{7^2}(5 + \alpha) + \ldots \infty$ ...(ii)

subtract from equation (i) equation (ii)

$7 - \frac{7}{7} = 5 + \frac{1}{7}(\alpha) + \frac{1}{7^2}(\alpha) + \ldots \infty$

$6 = 5 + \frac{1}{7}\alpha\left[1 + \frac{1}{7} + \ldots \infty\right]$

$1 = \frac{1}{7}\alpha\left[\frac{1}{1 - \frac{1}{7}}\right]$

$1 = \frac{1}{7}\alpha \times \frac{7}{6}$

$\alpha = 6$


---

## Q10 · Permutations and Combinations · OK · PDF page 6

Group A consist of 7 boys and 3 girls, while group B consists of 6 boys and 5 girls. The number of ways, 4 boys and 4 girls can be invited for a picnic if 5 of them must be from group A and the remaining 3 from group B, is equal to :

- **(A)** 8925 ✅
- **(B)** 9100
- **(C)** 8575
- **(D)** 8750

**Answer:** A

**Solution:**

A: 7B, 3G; B: 6B, 5G

<table><tr><th colspan='2'>A</th><th colspan='2'>B</th></tr><tr><th>B</th><th>G</th><th>B</th><th>G</th></tr><tr><td>4</td><td>1</td><td>0</td><td>3</td></tr><tr><td>3</td><td>2</td><td>1</td><td>2</td></tr><tr><td>2</td><td>3</td><td>2</td><td>1</td></tr></table>

${}^7C_4 \cdot {}^3C_1 \cdot {}^5C_3 + {}^7C_3 \cdot {}^3C_2 \cdot {}^6C_1 \cdot {}^5C_2 + {}^7C_2 \cdot {}^3C_3 \cdot {}^6C_2 \cdot {}^5C_1$

$1050 + 35 \times 180 + 21 \times 75$

$1050 + 6300 + 1575$

$= 8925$


---

## Q11 · Conic Sections · OK · PDF page 7

The equation of the chord, of the ellipse $\frac{x^2}{25} + \frac{y^2}{16} = 1$, where mid-point is (3, 1) is :

- **(A)** $4x + 122y = 134$
- **(B)** $48x + 25y = 169$ ✅
- **(C)** $25x + 101y = 176$
- **(D)** $5x + 16y = 31$

**Answer:** B

**Solution:**

$T = S_1$

$\frac{3x}{25} + \frac{y}{16} - 1 = \frac{3^2}{25} + \frac{1^2}{16} - 1$

$\frac{3x}{25} + \frac{y}{16} = \frac{9}{25} + \frac{1}{16}$

$48x + 25y = 169$


---

## Q12 · Vector Algebra · OK · PDF page 7

Let the position vectors of three vertices of a triangle be $4\vec{p} + \vec{q} - 3\vec{r}$, $-5\vec{p} + \vec{q} + 2\vec{r}$ and $2\vec{p} - \vec{q} + 2\vec{r}$. If the position vectors of the orthocentre and the circumcenter of the triangle are $\frac{\vec{p} + \vec{q} + \vec{r}}{4}$ and $\alpha\vec{p} + \beta\vec{q} + \gamma\vec{r}$ respectively, then $\alpha + 2\beta + 5\gamma$ is equal to

- **(A)** 6
- **(B)** 4
- **(C)** 1
- **(D)** 3 ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-01-24-s2-mat-q12/1.png" alt="triangle with vertices 4p + q − 3r, −5p + q + 2r and 2p − q + 2r">

$G \equiv \left(\frac{\vec{p} + \vec{q} + \vec{r}}{3}\right)$

H, G and the circumcenter are collinear with HG : G(circumcenter) = 2 : 1.

$\vec{h} = \frac{\vec{p} + \vec{q} + \vec{r}}{4}$, $\vec{g} = \frac{\vec{p} + \vec{q} + \vec{r}}{3}$, circumcenter $\vec{v}$

$2\vec{v} + \vec{h} = 3\vec{g}$

$\vec{v} = \frac{3\vec{g} - \vec{h}}{2}$

$\vec{v} = \frac{\vec{p} + \vec{q} + \vec{r} - \frac{(\vec{p} + \vec{q} + \vec{r})}{4}}{2}$

$\vec{v} = \frac{3}{8}(\vec{p} + \vec{q} + \vec{r})$

$\alpha = \beta = \gamma = \frac{3}{8}$

$\alpha + 2\beta + 5\gamma = 8\alpha = 3$


---

## Q13 · Trigonometric Functions · NEEDS_REVIEW · PDF page 8

Let $A = \left\lbrace x \in (0, \pi) - \left\lbrace \frac{\pi}{2} \right\rbrace : \log_{(2/\pi)}|\sin x| + \log_{(2/\pi)}|\cos x| = 2 \right\rbrace$ and $B = \left\lbrace x \geq 0 : \sqrt{x}\left(\sqrt{x} - 4\right) - 3|\sqrt{3} - 2| + 6 = 0 \right\rbrace$. Then $n(A \cup B)$ is equal to :

- **(A)** 6
- **(B)** 2
- **(C)** 4 ✅
- **(D)** 8

**Answer:** C

> ⚠️ The source prints |√3 − 2| in set B; read that way B is empty (t² − 4t + 3√3 = 0 has no real root) and n(A ∪ B) = 4, the source's key (option 3). Its solution reads |√x − 2|, which gives B = {0, 1, 9, 16}, n(A ∪ B) = 8 (option 4), and ends with '8 = 4'. Check the question and NTA's key.

**Solution:**

(A) $\log_{2/\pi}\left(|\sin x||\cos x|\right) = 2$

$|\sin x||\cos x| = \frac{4}{\pi^2}$

$x \in \left(0, \frac{\pi}{2}\right)$: $\sin 2x = \frac{8}{\pi^2}$

<img src="images/jeemain-2025-01-24-s2-mat-q13/1.png" alt="sin 2x on (0, π/2) cut twice by the line at height 8/π²">

Two values of x.

$x \in \left(\frac{\pi}{2}, \pi\right)$: $\sin 2x = -\frac{8}{\pi^2}$

<img src="images/jeemain-2025-01-24-s2-mat-q13/2.png" alt="sin 2x on (π/2, π) cut twice by the line at depth 8/π²">

Two other values of x.

(B)

<img src="images/jeemain-2025-01-24-s2-mat-q13/3.png" alt="graphs of the two sides of the equation in B crossing">

$x - 4\sqrt{x} - 3|\sqrt{x} - 2| + 6 = 0$

$\sqrt{x} = t$, $t \geq 0$

$t^2 - 4t - 3|t - 2| + 6 = 0$

$n(A) = 4$

$n(B) = 4$

$n(A \cap B) = 0$

$n(A \cup B) = 8 = 4$


---

## Q14 · Inverse Trigonometric Functions · OK · PDF page 9

If $\alpha \gt \beta \gt \gamma \gt 0$, then the expression $\cot^{-1}\left\lbrace \beta + \frac{(1 + \beta^2)}{(\alpha - \beta)} \right\rbrace + \cot^{-1}\left\lbrace \gamma + \frac{(1 + \gamma^2)}{(\beta - \gamma)} \right\rbrace + \cot^{-1}\left\lbrace \alpha + \frac{(1 + \alpha^2)}{(\gamma - \alpha)} \right\rbrace$ is equal to :

- **(A)** 0
- **(B)** $3\pi$
- **(C)** $\pi$ ✅
- **(D)** $\frac{\pi}{2} - (\alpha + \beta + \gamma)$

**Answer:** C

**Solution:**

$\cot^{-1}\left(\frac{\alpha\beta + 1}{\alpha - \beta}\right) + \cot^{-1}\left(\frac{\beta\gamma + 1}{\beta - \gamma}\right) + \cot^{-1}\left(\frac{\alpha\gamma + 1}{\gamma - \alpha}\right)$

$\tan^{-1}\alpha - \tan^{-1}\beta + \tan^{-1}\beta - \tan^{-1}\gamma + \pi + \tan^{-1}\gamma - \tan^{-1}\alpha = \pi$


---

## Q15 · Continuity and Differentiability · OK · PDF page 9

Let [x] denote the greatest integer function, and let m and n respectively be the numbers of the points, where the function $f(x) = [x] + |x - 2|$, $-2 \lt x \lt 3$, is not continuous and not differentiable. Then m + n is equal to :

- **(A)** 7
- **(B)** 8 ✅
- **(C)** 6
- **(D)** 9

**Answer:** B

**Solution:**

$f(x) = \begin{cases} -x; & x \in (-2, -1) \\ 1 - x; & x \in [-1, 0) \\ 2 - x; & x \in [0, 1) \\ 3 - x; & x \in [1, 2) \\ x; & x \in [2, 3) \end{cases}$

As we can see that function is discontinuous at –1, 0, 1 and 2.

Therefore, function is non-differentiable at –1, 0, 1 and 2.

Therefore, m = 4 and n = 4.

Then, m + n = 8.


---

## Q16 · Application of Derivatives · NEEDS_REVIEW · PDF page 9

Let (2, 3) be the largest open interval in which the function $f(x) = 2\log_e(x - 2) - x^2 + ax + 1$ is strictly increasing and (b, c) be the largest open interval, in which the function $g(x) = (x - 1)^3(x + 2 - a)^2$ is

- **(A)** 280
- **(B)** 360 ✅
- **(C)** 420
- **(D)** 160

**Answer:** B

> ⚠️ The source's question text stops after 'g(x) = (x − 1)³(x + 2 − a)² is'; the rest (from the solution: 'strictly decreasing. Then 100(a + b − c) is equal to') is missing. The source's working writes 100(a + b + c) and 100 × 8/5, but its value 360 is 100(a + b − c).

**Solution:**

$f(x) = 2\ln(x - 2) - x^2 + ax + 1$

$f'(x) = \frac{2}{x - 2} - 2x + a$

$f'(3) = 0$

$2 - 6 + a = 0$

$a = 4$

$g(x) = (x - 1)^3(x - 2)^2$

$g'(x) = 3(x - 1)^2(x - 2)^2 + 2(x - 1)^3(x - 2)$

$= (x - 1)^2(x - 2)(3x - 6 + 2x - 2)$

$= (x - 1)^2(x - 2)(5x - 8)$

<img src="images/jeemain-2025-01-24-s2-mat-q16/1.png" alt="sign scheme of g'(x): + before 8/5, − between 8/5 and 2, + after 2">

$b = \frac{8}{5}$, $c = 2$

$100(a + b - c) = 100\left(4 + \frac{8}{5} - 2\right) = 100 \times \frac{18}{5} = 360$


---

## Q17 · Binomial Theorem · OK · PDF page 10

Suppose A and B are the coefficients of 30$^{\text{th}}$ and 12$^{\text{th}}$ terms respectively in the binomial expansion of $(1 + x)^{2n-1}$. If 2A = 5B, then n is equal to :

- **(A)** 21 ✅
- **(B)** 20
- **(C)** 19
- **(D)** 22

**Answer:** A

**Solution:**

$T_{30} = {}^{2n-1}C_{29} \cdot x^{29}$, $A = {}^{2n-1}C_{29}$

$T_{12} = {}^{2n-1}C_{11} \cdot x^{11}$, $B = {}^{2n-1}C_{11}$

$2A = 5B$

$\Rightarrow 2 \times {}^{2n-1}C_{29} = 5 \cdot {}^{2n-1}C_{11}$

$\Rightarrow \frac{2}{(2n - 30)! \cdot 29!} = \frac{5}{(2n - 12)! \cdot 11!}$

$n = 21$


---

## Q18 · Probability · OK · PDF page 10

Let $A = [a_{ij}]$ be a square matrix of order 2 with entries 0 or 1. Let E be the event that A is an invertible matrix. Then the probability P(E) is :

- **(A)** $\frac{5}{8}$
- **(B)** $\frac{3}{8}$ ✅
- **(C)** $\frac{1}{8}$
- **(D)** $\frac{3}{16}$

**Answer:** B

**Solution:**

$A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$

$|A| \neq 0$

$ad \neq bc$

$ad = 1, bc = 0 \longrightarrow 3$<br>$ad = 0, bc = 1 \longrightarrow 3$

Favourable cases = 6

Total cases $n(S) = 2^4$

$P = \frac{6}{16} = \frac{3}{8}$


---

## Q19 · Application of Integrals · OK · PDF page 10

The area of the region enclosed by the curves $y = e^x$, $y = |e^x - 1|$ and y-axis is

- **(A)** $2\log_e 2 - 1$
- **(B)** $1 - \log_e 2$ ✅
- **(C)** $\log_e 2$
- **(D)** $1 + \log_e 2$

**Answer:** B

**Solution:**

<img src="images/jeemain-2025-01-24-s2-mat-q19/1.png" alt="curves y = e^x and y = |e^x − 1| meeting at x = −ln 2, y = 1/2, region up to the y-axis shaded">

$e^x = 1 - e^x$

$e^x = \frac{1}{2}$

$x = -\ln 2$

required area $= \int_{-\ln 2}^{0} \left(e^x - (1 - e^x)\right)dx = \left[2e^x - x\right]_{-\ln 2}^{0}$

$= 2 - \left(2e^{-\ln 2} + \ln 2\right) = 2 - 1 - \ln 2 = 1 - \ln 2$


---

## Q20 · Relations and Functions · OK · PDF page 11

The function $f: (-\infty, \infty) \to (-\infty, 1)$, defined by $f(x) = \frac{2^x - 2^{-x}}{2^x + 2^{-x}}$ is :

- **(A)** Neither one-one nor onto
- **(B)** Onto but not one-one
- **(C)** Both one-one and onto
- **(D)** One-one but not onto ✅

**Answer:** D

**Solution:**

$f(x) = \frac{2^{2x} - 1}{2^{2x} + 1} = \frac{2^{2x} + 1 - 2}{2^{2x} + 1} = 1 - \frac{2}{2^{2x} + 1}$

$2^{2x}$ is one-one so f(x) is one-one

For $x \in (-\infty, \infty)$

$2^x \in (0, \infty)$

$2^{2x} + 1 \in (1, \infty)$

$\frac{1}{2^{2x} + 1} \in (0, 1)$

$\frac{-2}{2^{2x} + 1} \in (-2, 0)$

$1 - \frac{2}{2^{2x} + 1} \in (-1, 1)$

Range of f(x) is (–1, 1) but codomain of f(x) is $(-\infty, 1)$ so f(x) is into.


---

## Q21 · Conic Sections · NEEDS_REVIEW · PDF page 11

Let $H_1: \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ and $H_2: \frac{x^2}{A^2} - \frac{y^2}{B^2} = 1$ be two hyperbolas having, length of latus rectums $15\sqrt{2}$ and $12\sqrt{5}$ respectively. Let their eccentricities be $e_1 = \sqrt{\frac{5}{2}}$ and $e_2$ respectively. If the product of the lengths of their transverse axes is $100\sqrt{10}$, then $25e_2^2$ is equal to \_\_\_\_\_\_ .


**Answer:** 55 (± 0)

> ⚠️ The source prints 'Ans. (40.00)' but its solution ends '25e² = 55 Ans.'; 55 is correct for the data. The source also prints H2 with '+' (an ellipse) although the question calls both curves hyperbolas and the solution treats H2 as one; written with '−' here. The source's working swaps A and B in places (it writes 'A 5√2', 'B = 5√2', 'A² = 150'); the steps are written consistently here. Check NTA's key.

**Solution:**

$\frac{2b^2}{a} = 15\sqrt{2}$

$1 + \frac{b^2}{a^2} = \frac{5}{2}$

$\frac{15\sqrt{2}}{2a} = \frac{3}{2}$

$a = 5\sqrt{2}$

$\frac{2B^2}{A} = 12\sqrt{5}$

$2a \times 2A = 100\sqrt{10}$

$4 \times 5\sqrt{2} \times A = 100\sqrt{10}$, $A = 5\sqrt{5}$

$2B^2 = 12\sqrt{5} \times 5\sqrt{5}$

$B^2 = 150$

$e_2 = \sqrt{1 + \frac{150}{25 \times 5}} = \sqrt{\frac{11}{5}}$

$25e_2^2 = 25 \times \frac{11}{5} = 55$


---

## Q22 · Differential Equations · OK · PDF page 12

Let $y = y(x)$ be the solution of the differential equation $2\cos x\frac{dy}{dx} = \sin 2x - 4y\sin x$, $x \in \left(0, \frac{\pi}{2}\right)$. If $y\left(\frac{\pi}{3}\right) = 0$, then $y'\left(\frac{\pi}{4}\right) + y\left(\frac{\pi}{4}\right)$ is equal to \_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$\frac{dy}{dx} + (2\tan x)y = \sin x$

I.F. $e^{\int 2\tan x\,dx} = e^{2\ln|\sec x|} = \sec^2 x$

$y \cdot \sec^2 x = \int \sec^2 x \times \sin x\,dx + c$

$y \cdot \sec^2 x = \int \frac{\sin x}{\cos^2 x}dx + c$

$y \cdot \sec^2 x = \frac{1}{\cos x} + c$

$x = \frac{\pi}{3}$, $y = 0$

$0 = 2 + c$

$y = \cos x - 2\cos^2 x$

$y\left(\frac{\pi}{4}\right) = \frac{1}{\sqrt{2}} - 1$

$y'\left(\frac{\pi}{4}\right) = -2y\left(\frac{\pi}{4}\right) + \frac{1}{\sqrt{2}}$

$y'\left(\frac{\pi}{4}\right) + y\left(\frac{\pi}{4}\right) = -y\left(\frac{\pi}{4}\right) + \frac{1}{\sqrt{2}}$

$= -\left(\frac{1}{\sqrt{2}} - 1\right) + \frac{1}{\sqrt{2}}$

$= 1$


---

## Q23 · Integrals · OK · PDF page 12

If $\int \frac{2x^2 + 5x + 9}{\sqrt{x^2 + x + 1}}dx = x\sqrt{x^2 + x + 1} + \alpha\sqrt{x^2 + x + 1} + \beta\log_e\left|x + \frac{1}{2} + \sqrt{x^2 + x + 1}\right| + C$, where C is the constant of integration, then $\alpha + 2\beta$ is equal to \_\_\_\_\_\_ .


**Answer:** 16 (± 0)

> ⚠️ In the source's working the bracket for 2∫√(x² + x + 1) dx is printed with the 2 dividing the whole bracket; written in the standard form here. The result is unchanged.

**Solution:**

$\int \frac{2x^2 + 5x + 9}{\sqrt{x^2 + x + 1}}dx$

$\int \frac{2x^2 + 2x + 2 + 3x + 7}{\sqrt{x^2 + x + 1}}dx$

$2\int \sqrt{x^2 + x + 1}\,dx + \int \frac{3x + 7}{\sqrt{x^2 + x + 1}}dx$

$2\int \sqrt{\left(x + \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2}\,dx + \frac{3}{2}\int \frac{2x + 1 + \frac{7}{3} \times 2 - 1}{\sqrt{x^2 + x + 1}}dx$

$2\left[\frac{x + \frac{1}{2}}{2}\sqrt{x^2 + x + 1} + \frac{3}{8}\ln\left|x + \frac{1}{2} + \sqrt{x^2 + x + 1}\right|\right] + \frac{3}{2} \times 2\sqrt{x^2 + x + 1} + \frac{11}{2}\ln\left|x + \frac{1}{2} + \sqrt{x^2 + x + 1}\right| + c$

$= x\sqrt{x^2 + x + 1} + \frac{7}{2}\sqrt{x^2 + x + 1} + \frac{25}{4}\ln\left|x + \frac{1}{2} + \sqrt{x^2 + x + 1}\right| + c$

$\alpha = \frac{7}{2}$, $\beta = \frac{25}{4}$

$\alpha + 2\beta = \frac{7}{2} + \frac{25}{2} = 16$


---

## Q24 · Permutations and Combinations · OK · PDF page 13

Number of function $f: \left\lbrace 1, 2, \ldots, 100 \right\rbrace \to \left\lbrace 0, 1 \right\rbrace$, that assign 1 to exactly one of the positive integers less than or equal to 98, is equal to \_\_\_\_\_\_ .


**Answer:** 392 (± 0)

**Solution:**

${}^{98}C_1 \cdot 2 \cdot 2 = 98 \times 4 = 392$


---

## Q25 · Three Dimensional Geometry · OK · PDF page 13

Let P the image of the point Q(7, –2, 5) in the line $L: \frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z}{4}$ and R(5, p, q) be a point on L. Then the square of the area of $\Delta PQR$ is \_\_\_\_\_\_ .


**Answer:** 957 (± 0)

**Solution:**

<img src="images/jeemain-2025-01-24-s2-mat-q25/1.png" alt="Q(7, −2, 5) above the line L, foot of perpendicular F(2λ + 1, 3λ − 1, 4λ), image P below, R(5, p, q) on L">

$\overrightarrow{QF} = (2\lambda - 6)\hat{i} + (3\lambda + 1)\hat{j} + (4\lambda - 5)\hat{k}$

DR $\vec{P} = 2\hat{i} + 3\hat{j} + 4\hat{k}$

$\overrightarrow{QF} \cdot \vec{P} = 0$

$4\lambda - 12 + 9\lambda + 3 + 16\lambda - 20 = 0$

$29\lambda = 29$

$\lambda = 1$

F = (3, 2, 4)

P = (–1, 6, 3)

$\frac{5 - 1}{2} = \frac{p + 1}{3} = \frac{q}{4}$

p = 5, q = 8

R = (5, 5, 8)

$\overrightarrow{PQ} = 8\hat{i} - 8\hat{j} + 2\hat{k}$

$\overrightarrow{PR} = 6\hat{i} - \hat{j} + 5\hat{k}$

Area $= \frac{1}{2}\left|\overrightarrow{PQ} \times \overrightarrow{PR}\right|$

$= \frac{1}{2}\sqrt{(38)^2 + (28)^2 + (40)^2} = \sqrt{361 + 196 + 400}$

$(\text{Area})^2 = 957$
