# 31 Aug 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-08-31-s1/resonance_Mathematics-v1.pdf`


---

## Q1 · Vector Algebra · OK · PDF page 2

Let $\vec{a}$ and $\vec{b}$ be two vectors such that $|2\vec{a} + 3\vec{b}| = |3\vec{a} + \vec{b}|$ and the angle between $\vec{a}$ and $\vec{b}$ is $60^\circ$. If $\frac{1}{8}\vec{a}$ is a unit vector, then $|\vec{b}|$ is equal to :

- **(A)** 5 ✅
- **(B)** 4
- **(C)** 8
- **(D)** 6

**Answer:** A

**Solution:**

$|\vec{a}| = 8$

$|2\vec{a} + 3\vec{b}|^2 = |3\vec{a} + \vec{b}|^2$

$\Rightarrow 4|\vec{a}|^2 + 9|\vec{b}|^2 + 12|\vec{a}||\vec{b}|\cos 60^\circ = 9|\vec{a}|^2 + |\vec{b}|^2 + 6|\vec{a}||\vec{b}|\cos 60^\circ$

$\Rightarrow 5|\vec{a}|^2 = 8|\vec{b}|^2 + 6|\vec{a}||\vec{b}|\cos 60^\circ$

$\Rightarrow 5(64) = 8|\vec{b}|^2 + 6(8)\cdot|\vec{b}|\frac{1}{2}$

$\Rightarrow |\vec{b}|^2 + 3|\vec{b}| - 40 = 0 \Rightarrow (|\vec{b}| + 8)(|\vec{b}| - 5) = 0$

$\Rightarrow |\vec{b}| = 5$


---

## Q2 · Application of Derivatives · OK · PDF page 2

The number of real roots of the equation $e^{4x} + 2e^{3x} - e^x - 6 = 0$ is :

- **(A)** 1 ✅
- **(B)** 4
- **(C)** 2
- **(D)** 0

**Answer:** A

**Solution:**

$e^{4x} + 2e^{3x} - e^x - 6 = 0$

Let $e^x = t$, $t \gt 0$

$f(t) = t^4 + 2t^3 - t - 6$

$f'(t) = 4t^3 + 6t^2 - 1$

$f''(t) = 12t^2 + 12t \gt 0$ $(t \gt 0)$

$f'(t)$ is an increasing function

Now $f'(0) = -1$, $f'(1) = 9$

So $f'(\beta) = 0$

<img src="images/jeemain-2021-08-31-s1-mat-q2/1.png" alt="Graph of y = f(t) for t greater than 0: it starts at (0, -6), decreases to a minimum at t = beta, then increases and crosses the t-axis once">


---

## Q3 · Differential Equations · OK · PDF page 3

If $\frac{dy}{dx} = \frac{2^{x+y} - 2^x}{2^y}$, $y(0) = 1$ then $y(1)$ is equal to :

- **(A)** $\log_2(2e)$
- **(B)** $\log_2(2 + e)$
- **(C)** $\log_2(1 + e)$ ✅
- **(D)** $\log_2(1 + e^2)$

**Answer:** C

**Solution:**

$\frac{dy}{dx} = \frac{2^{x+y} - 2^x}{2^y} = 2^x\left(\frac{2^y - 1}{2^y}\right)$

$\int \frac{2^y dy}{2^y - 1} = \int 2^x dx$

Let $2^y - 1 = t \Rightarrow 2^y \ell n 2\, dy = dt$

$\int \frac{dt}{t}\frac{1}{\ell n 2} = \int 2^x dx$

$\frac{\ell n t}{\ell n 2} = \frac{2^x}{\ell n 2} + \frac{C}{\ell n 2}$

$\ell n t = 2^x + C$

when $x = 0,\ y = 1,\ C = -1$

$\ell n(2^y - 1) = 2^x - 1$

$2^y - 1 = e^{2^x - 1}$

$2^y = 1 + e^{2^x - 1}$

when $x = 1 \Rightarrow 2^y = 1 + e^1 \Rightarrow y = \log_2(1 + e)$


---

## Q4 · Sets · OK · PDF page 3

Let $\ast, \odot \in \{\wedge, \vee\}$ be such that the Boolean expression $(p \ast \sim q) \Rightarrow (p \odot q)$ is a tautology. Then :

- **(A)** $\ast = \vee,\ \odot = \vee$
- **(B)** $\ast = \vee,\ \odot = \wedge$
- **(C)** $\ast = \wedge,\ \odot = \vee$ ✅
- **(D)** $\ast = \wedge,\ \odot = \wedge$

**Answer:** C

> ⚠️ The second operator symbol is printed as an empty box in the PDF; it is read as $\odot$, taking $\ast, \odot$ from $\{\wedge, \vee\}$, and the printed working ($\vee$ in the consequent) confirms option (3).

**Solution:**

$(p \wedge \sim q) \rightarrow (p \vee q)$

$= \sim(p \wedge \sim q) \vee (p \vee q)$

$= (\sim p \vee q) \vee (p \vee q)$

$= (\sim p \vee p) \vee (q \vee q) = t \vee q$

$= t$


---

## Q5 · Three Dimensional Geometry · OK · PDF page 3

Let the equation of the plane, that passes through the point $(1, 4, -3)$ and contains the line of intersection of the planes $3x - 2y + 4z - 7 = 0$ and $x + 5y - 2z + 9 = 0$, be $\alpha x + \beta y + \gamma z + 3 = 0$, then $\alpha + \beta + \gamma$ is equal to :

- **(A)** 15
- **(B)** 23
- **(C)** -23 ✅
- **(D)** -15

**Answer:** C

**Solution:**

Equation of plane $\Rightarrow P_1 + \lambda P_2 = 0$

$\Rightarrow (3x - 2y + 4z - 7) + \lambda(x + 5y - 2z + 9) = 0$

Passing through the point $(1, 4, -3)$

$\Rightarrow (3 - 8 - 12 - 7) + \lambda(1 + 20 + 6 + 9) = 0$

$\Rightarrow \lambda = \frac{24}{36} = \frac{2}{3}$

Now, equation of plane is $\left(3 + \frac{2}{3}\right)x + y\left(-2 + \frac{10}{3}\right) + z\left(4 - \frac{4}{3}\right) - 7 + 6 = 0$

$\Rightarrow -11x - 4y - 8z + 3 = 0$

So, $\alpha + \beta + \gamma = -23$


---

## Q6 · Conic Sections · OK · PDF page 4

The line $12x\cos\theta + 5y\sin\theta = 60$ is tangent to which of the following curves ?

- **(A)** $x^2 + y^2 = 169$
- **(B)** $144x^2 + 25y^2 = 3600$ ✅
- **(C)** $25x^2 + 12y^2 = 3600$
- **(D)** $x^2 + y^2 = 60$

**Answer:** B

**Solution:**

$\frac{x\cos\theta}{5} + \frac{y\sin\theta}{12} = 1$ ..... (i)

$\Rightarrow$ Let ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$

$\Rightarrow$ Equation of tangent at point $(a\cos\theta, b\sin\theta)$

$\frac{xa\cos\theta}{a^2} + \frac{yb\sin\theta}{b^2} = 1$

$\frac{x\cos\theta}{a} + \frac{y\sin\theta}{b} = 1$ ..... (ii)

Using equation (i) and (ii) $\Rightarrow a = 5,\ b = 12$

Equation of ellipse is $\frac{x^2}{25} + \frac{y^2}{144} = 1$


---

## Q7 · Trigonometric Functions · OK · PDF page 4

A vertical pole fixed to the horizontal ground is divided in the ratio 3 : 7 by a mark on it with lower part shorter than the upper part. If the two parts subtend equal angles at a point on the ground 18m away from the base of the pole, then the height of the pole (in meters) is :

- **(A)** $12\sqrt{15}$
- **(B)** $6\sqrt{10}$
- **(C)** $8\sqrt{10}$
- **(D)** $12\sqrt{10}$ ✅

**Answer:** D

**Solution:**

$\tan\theta = \frac{x}{6}$

$\tan 2\theta = \frac{10x}{18} = \frac{5x}{9}$

<img src="images/jeemain-2021-08-31-s1-mat-q7/1.png" alt="Right triangle AMB with the vertical pole AB on the left and M on the ground 18 away from A. C is the mark on the pole with AC = 3x and CB = 7x. The angles AMC and CMB are both marked theta.">

$\frac{5x}{9} = \frac{\frac{x}{3}}{1 - \frac{x^2}{36}}$

$\Rightarrow 5 = \frac{3}{1 - \frac{x^2}{36}}$

$1 - \frac{x^2}{36} = \frac{3}{5}$

$\frac{x^2}{36} = \frac{2}{5}$

$\Rightarrow x^2 = \frac{72}{5} \Rightarrow x = \frac{6\sqrt{2}}{\sqrt{5}}$

$\Rightarrow$ Length of pole $= 10x = \frac{60\sqrt{2}}{\sqrt{5}} \times \frac{\sqrt{5}}{\sqrt{5}} = \frac{60\sqrt{10}}{5} = 12\sqrt{10}$


---

## Q8 · Integrals · OK · PDF page 5

The integral $\int \frac{1}{\sqrt[4]{(x - 1)^3(x + 2)^5}}dx$ is equal to :

(where C is a constant of integration)

- **(A)** $\frac{4}{3}\left(\frac{x - 1}{x + 2}\right)^{\frac{5}{4}} + C$
- **(B)** $\frac{4}{3}\left(\frac{x - 1}{x + 2}\right)^{\frac{1}{4}} + C$ ✅
- **(C)** $\frac{3}{4}\left(\frac{x - 2}{x + 1}\right)^{\frac{1}{4}} + C$
- **(D)** $\frac{3}{4}\left(\frac{x + 2}{x - 1}\right)^{\frac{5}{4}} + C$

**Answer:** B

**Solution:**

$I = \int \frac{dx}{\sqrt[4]{(x - 1)^3(x + 2)^5}}$

$I = \int \frac{dx}{\left(\frac{x + 2}{x - 1}\right)^{5/4}(x - 1)^2}$

Let $\left(\frac{x + 2}{x - 1}\right) = t \Rightarrow \frac{-3}{(x - 1)^2}dx = dt$

$\Rightarrow I = \frac{-\frac{1}{3}t^{-1/4}}{-\frac{1}{4}} + C = \frac{4}{3}\left(\frac{x - 1}{x + 2}\right)^{1/4} + C$


---

## Q9 · Straight Lines · OK · PDF page 5

If p and q are the lengths of the perpendiculars from the origin on the lines, $x\csc\alpha - y\sec\alpha = k\cot 2\alpha$ and $x\sin\alpha + y\cos\alpha = k\sin 2\alpha$ respectively, then $k^2$ is equal to :

- **(A)** $p^2 + 4q^2$
- **(B)** $2p^2 + q^2$
- **(C)** $p^2 + 2q^2$
- **(D)** $4p^2 + q^2$ ✅

**Answer:** D

**Solution:**

$L_1 : x\csc\alpha - y\sec\alpha = k\cot 2\alpha$

$\frac{x}{\sin\alpha} - \frac{y}{\cos\alpha} = k\frac{\cos 2\alpha}{\sin 2\alpha}$

$x\cos\alpha - y\sin\alpha = \frac{k}{2}\cos 2\alpha$

Perpendicular distance from $(0, 0)$ is $p = \frac{\left|0 - 0 - \frac{k}{2}\cos 2\alpha\right|}{\sqrt{\cos^2\alpha + \sin^2\alpha}}$

$\Rightarrow p^2 = \frac{k^2}{4}\cos^2 2\alpha$

$L_2 : x\sin\alpha + y\cos\alpha - k\sin 2\alpha = 0$

Perpendicular distance from $(0, 0)$ is $q = \frac{|0 + 0 - k\sin 2\alpha|}{\sqrt{\sin^2\alpha + \cos^2\alpha}}$

$\Rightarrow q^2 = k^2\sin^2 2\alpha$

$4p^2 + q^2 = k^2(\sin^2 2\alpha + \cos^2 2\alpha)$

$4p^2 + q^2 = k^2$


---

## Q10 · Sequences and Series · OK · PDF page 6

The sum of 10 terms of the series $\frac{3}{1^2 \times 2^2} + \frac{5}{2^2 \times 3^2} + \frac{7}{3^2 \times 4^2} + \ldots$ is :

- **(A)** 1
- **(B)** $\frac{143}{144}$
- **(C)** $\frac{120}{121}$ ✅
- **(D)** $\frac{99}{100}$

**Answer:** C

**Solution:**

$\sum_{r=1}^{10}\frac{(2r + 1)}{r^2 \cdot (r + 1)^2}$

$= \sum_{r=1}^{10}\left\{\frac{1}{r^2} - \frac{1}{(r + 1)^2}\right\}$

$= \left(\frac{1}{1^2} - \frac{1}{2^2}\right) + \left(\frac{1}{2^2} - \frac{1}{3^2}\right) + \left(\frac{1}{3^2} - \frac{1}{4^2}\right) + \ldots + \left(\frac{1}{10^2} - \frac{1}{11^2}\right) = 1 - \frac{1}{121} = \frac{120}{121}$


---

## Q11 · Conic Sections · OK · PDF page 6

The length of the latus rectum of parabola, whose vertex and focus are on the positive x-axis at a distance R and S ($\gt$ R) respectively from the origin, is :

- **(A)** $2(S + R)$
- **(B)** $4(S + R)$
- **(C)** $4(S - R)$ ✅
- **(D)** $2(S - R)$

**Answer:** C

**Solution:**

$y^2 = 4a(x - R)$

$y^2 = 4(S - R)(x - R)$

Length of LR $= 4(S - R)$


---

## Q12 · Continuity and Differentiability · OK · PDF page 7

The function $f(x) = |x^2 - 2x - 3| \cdot e^{|9x^2 - 12x + 4|}$ is not differentiable at exactly :

- **(A)** one point
- **(B)** two points ✅
- **(C)** four points
- **(D)** three points

**Answer:** B

**Solution:**

$f(x) = |x^2 - 2x - 3|\, e^{|(9x^2 - 12x + 4)|}$

$f(x) = \begin{cases} (x^2 - 2x - 3)\, e^{(3x - 2)^2} & -\infty \lt x \lt -1 \\ -(x^2 - 2x - 3)\, e^{(3x - 2)^2} & -1 \le x \le 3 \\ (x^2 - 2x - 3)\, e^{(3x - 2)^2} & 3 \lt x \lt \infty \end{cases}$

Now, clearly non differentiable at $x = -1, 3$


---

## Q13 · Limits and Derivatives · OK · PDF page 7

$\lim_{x \to 0}\frac{\sin^2(\pi\cos^4 x)}{x^4}$ is equal to :

- **(A)** $4\pi$
- **(B)** $2\pi^2$
- **(C)** $4\pi^2$ ✅
- **(D)** $\pi^2$

**Answer:** C

**Solution:**

$\lim_{x \to 0}\frac{\sin^2(\pi(1 - \sin^2 x)^2)}{x^4}$

$= \lim_{x \to 0}\frac{\sin^2(\pi(1 + \sin^4 x - 2\sin^2 x))}{x^4} = \lim_{x \to 0}\frac{\sin^2(\pi - \pi(2\sin^2 x - \sin^4 x))}{x^4}$

$= \lim_{x \to 0}\frac{\sin^2(\pi(2\sin^2 x - \sin^4 x))}{x^4} = \lim_{x \to 0}\left(\frac{\sin[\pi(2\sin^2 x - \sin^4 x)]}{\pi(2\sin^2 x - \sin^4 x)}\right)^2 \cdot \frac{\pi^2(2\sin^2 x - \sin^4 x)^2}{x^4}$

$= \pi^2\lim_{x \to 0}\left(\frac{\sin x}{x}\right)^4 \cdot (2 - \sin^2 x)^2 = 4\pi^2$


---

## Q14 · Continuity and Differentiability · OK · PDF page 8

If the function $f(x) = \begin{cases} \frac{1}{x}\log_e\left(\frac{1 + \frac{x}{a}}{1 - \frac{x}{b}}\right), & x \lt 0 \\ k, & x = 0 \\ \frac{\cos^2 x - \sin^2 x - 1}{\sqrt{x^2 + 1} - 1}, & x \gt 0 \end{cases}$ is continuous at $x = 0$, then $\frac{1}{a} + \frac{1}{b} + \frac{4}{k}$ is equal to :

- **(A)** 4
- **(B)** -5 ✅
- **(C)** 5
- **(D)** -4

**Answer:** B

**Solution:**

LHL $= \lim_{x \to 0^-}\frac{\log\left(\frac{1 + \frac{x}{a}}{1 - \frac{x}{b}}\right)}{x}$

$= \lim_{x \to 0^-}\frac{\log\left(1 + \frac{x}{a}\right) - \log\left(1 - \frac{x}{b}\right)}{x}$

$= \lim_{x \to 0^-}\frac{\log\left(1 + \frac{x}{a}\right)}{\frac{x}{a}} \times \frac{1}{a} - \frac{\log\left(1 - \frac{x}{b}\right)}{-\frac{x}{b}} \times -\frac{1}{b} = \frac{1}{b} + \frac{1}{a}$

RHL $= \lim_{x \to 0^+}\frac{\cos^2 x - \sin^2 x - 1}{\sqrt{x^2 + 1} - 1} \times \frac{\sqrt{x^2 + 1} + 1}{\sqrt{x^2 + 1} + 1}$

$= \lim_{x \to 0^+} -\frac{2\sin^2 x}{x^2}\left(\sqrt{x^2 + 1} + 1\right) = -4$

So, $\frac{1}{b} + \frac{1}{a} = k = -4 \Rightarrow \frac{1}{a} + \frac{1}{b} + \frac{4}{k} = -4 - 1 = -5$


---

## Q15 · Relations and Functions · OK · PDF page 8

Which of the following is <b>not</b> correct for relation R on the set of real numbers ?

- **(A)** $(x, y) \in R \Leftrightarrow |x - y| \le 1$ is reflexive and symmetric
- **(B)** $(x, y) \in R \Leftrightarrow 0 \lt |x| - |y| \le 1$ is neither transitive nor symmetric
- **(C)** $(x, y) \in R \Leftrightarrow |x| - |y| \le 1$ is reflexive but not symmetric
- **(D)** $(x, y) \in R \Leftrightarrow 0 \lt |x - y| \le 1$ is symmetric and transitive ✅

**Answer:** D

**Solution:**

$0 \lt |x - y| \le 1$ and $0 \lt |y - x| \le 1$, so it is symmetric

let $0 \lt |x - y| \le 1$ ...... (1)

$(1, 2) \in R$ and $(2, 3) \in R$ satisfy the equation (1)

but $(1, 3) \notin R$, not satisfied

Hence $0 \lt |x - y| \le 1$ is symmetric but not transitive relation


---

## Q16 · Trigonometric Functions · OK · PDF page 9

$\csc 18^\circ$ is a root of the equation :

- **(A)** $x^2 - 2x - 4 = 0$ ✅
- **(B)** $4x^2 + 2x - 1 = 0$
- **(C)** $x^2 - 2x + 4 = 0$
- **(D)** $x^2 + 2x - 4 = 0$

**Answer:** A

**Solution:**

$\sin 18^\circ = \frac{\sqrt{5} - 1}{4}$

$\csc 18^\circ = \frac{4}{\sqrt{5} - 1} \times \frac{\sqrt{5} + 1}{\sqrt{5} + 1} = \sqrt{5} + 1$

Hence equation $x = \sqrt{5} + 1$

$(x - 1)^2 = 5$

$x^2 - 2x - 4 = 0$


---

## Q17 · Determinants · OK · PDF page 9

If the following system of linear equations

$2x + y + z = 5$

$x - y + z = 3$

$x + y + az = b$

has no solution, then :

- **(A)** $a = \frac{1}{3},\ b \ne \frac{7}{3}$ ✅
- **(B)** $a \ne \frac{1}{3},\ b = \frac{7}{3}$
- **(C)** $a = -\frac{1}{3},\ b \ne \frac{7}{3}$
- **(D)** $a \ne -\frac{1}{3},\ b = \frac{7}{3}$

**Answer:** A

**Solution:**

$D = \begin{vmatrix} 2 & 1 & 1 \\ 1 & -1 & 1 \\ 1 & 1 & a \end{vmatrix} = 0 \Rightarrow 2 - 1 - 3a = 0 \Rightarrow a = \frac{1}{3}$

$D_1 = \begin{vmatrix} 5 & 1 & 1 \\ 3 & -1 & 1 \\ b & 1 & a \end{vmatrix} = 2\left(b - \frac{7}{3}\right)$

$D_2 = \begin{vmatrix} 2 & 5 & 1 \\ 1 & 3 & 1 \\ 1 & b & a \end{vmatrix} = \frac{7}{3} - b$

$D_3 = \begin{vmatrix} 2 & 1 & 5 \\ 1 & -1 & 3 \\ 1 & 1 & b \end{vmatrix} = 7 - 3b$

For the system to have no solution $\Rightarrow b \ne \frac{7}{3}$


---

## Q18 · Sequences and Series · OK · PDF page 10

Three number are in an increasing geometric progression with common ratio r. If the middle number is doubled, then the new numbers are in an arithmetic progression with common difference d. If the fourth term of GP is $3r^2$, then $r^2 - d$ is equal to :

- **(A)** $7 - \sqrt{3}$
- **(B)** $7 + 3\sqrt{3}$
- **(C)** $7 - 7\sqrt{3}$
- **(D)** $7 + \sqrt{3}$ ✅

**Answer:** D

**Solution:**

$\frac{a}{r},\ a,\ ar,\ 3r^2\ \rightarrow$ G.P.

and $\frac{a}{r},\ 2a,\ ar\ \rightarrow$ A.P.

$ar^2 = 3r^2$

$a = 3$

$4a = ar + \frac{a}{r}$

$4 = r + \frac{1}{r}$

$r^2 + 1 = 4r$

$r^2 - 4r + 1 = 0 \Rightarrow r = \frac{4 \pm \sqrt{12}}{2} = 2 + \sqrt{3},\ 2 - \sqrt{3}$ ($(2 - \sqrt{3})$ rejected)

$d = 2a - \frac{a}{r} = a\left(2 - \frac{1}{r}\right) = 3\left(2 - \frac{1}{2 + \sqrt{3}}\right) = 3(2 - 2 + \sqrt{3}) = 3\sqrt{3}$

Hence $r^2 - d = (2 + \sqrt{3})^2 - (3\sqrt{3}) = 7 + \sqrt{3}$


---

## Q19 · Integrals · OK · PDF page 11

Let f be a non-negative function in $[0, 1]$ and twice differentiable in $(0, 1)$. If $\int_0^x \sqrt{1 - (f'(t))^2}\,dt = \int_0^x f(t)\,dt$, $0 \le x \le 1$ and $f(0) = 0$, then $\lim_{x \to 0}\frac{1}{x^2}\int_0^x f(t)\,dt$ :

- **(A)** equal 1
- **(B)** does not exist
- **(C)** equals 0
- **(D)** equals $\frac{1}{2}$ ✅

**Answer:** D

**Solution:**

$\int_0^x \sqrt{1 - (f'(t))^2}\,dt = \int_0^x f(t)\,dt$

Diff w.r.t. x

$\sqrt{1 - (f'(x))^2} = f(x)$

$\Rightarrow 1 - (f'(x))^2 = (f(x))^2 \Rightarrow (f'(x))^2 = 1 - (f(x))^2$

$\Rightarrow \left(\frac{dy}{dx}\right)^2 = 1 - y^2 \Rightarrow \frac{dy}{dx} = \pm\sqrt{1 - y^2} \Rightarrow \frac{dy}{\sqrt{1 - y^2}} = \pm dx$

by integration $\sin^{-1} y = \pm x + C$

$\because y(0) = 0 \therefore C = 0$

but f is non negative

$\therefore \sin^{-1} y = x \Rightarrow y = \sin x$

Now $\lim_{x \to 0}\frac{1}{x^2}\int_0^x \sin t\,dt$

$\lim_{x \to 0}\left(\frac{1 - \cos x}{x^2}\right) = \frac{1}{2}$


---

## Q20 · Determinants · OK · PDF page 11

If $a_r = \cos\frac{2r\pi}{9} + i\sin\frac{2r\pi}{9}$, $r = 1, 2, 3, \ldots$, $i = \sqrt{-1}$, then the determinant $\begin{vmatrix} a_1 & a_2 & a_3 \\ a_4 & a_5 & a_6 \\ a_7 & a_8 & a_9 \end{vmatrix}$ is equal to :

- **(A)** $a_2 a_6 - a_4 a_8$
- **(B)** $a_1 a_9 - a_3 a_7$ ✅
- **(C)** $a_9$
- **(D)** $a_5$

**Answer:** B

**Solution:**

$\begin{vmatrix} a_1 & a_2 & a_3 \\ a_4 & a_5 & a_6 \\ a_7 & a_8 & a_9 \end{vmatrix} = \begin{vmatrix} e^{i\frac{2\pi}{9}} & e^{i\frac{4\pi}{9}} & e^{i\frac{6\pi}{9}} \\ e^{i\frac{8\pi}{9}} & e^{i\frac{10\pi}{9}} & e^{i\frac{12\pi}{9}} \\ e^{i\frac{14\pi}{9}} & e^{i\frac{16\pi}{9}} & e^{i\frac{18\pi}{9}} \end{vmatrix} = e^{i\left(\frac{2\pi}{9} + \frac{8\pi}{9} + \frac{14\pi}{9}\right)}\begin{vmatrix} 1 & e^{i\frac{2\pi}{9}} & e^{i\frac{4\pi}{9}} \\ 1 & e^{i\frac{2\pi}{9}} & e^{i\frac{4\pi}{9}} \\ 1 & e^{i\frac{2\pi}{9}} & e^{i\frac{4\pi}{9}} \end{vmatrix} = 0$

Now $a_1 = e^{i\frac{2\pi}{9}}$, $a_9 = e^{i(2\pi)} = 1$

$a_1 a_9 - a_3 a_7 = e^{i\left(\frac{20\pi}{9}\right)} - e^{i\left(\frac{20\pi}{9}\right)} = 0$


---

## Q21 · Integrals · OK · PDF page 12

Let $[t]$ denote the greatest integer $\le t$. Then the value of $8 \cdot \int_{-\frac{1}{2}}^{1}([2x] + |x|)\,dx$ is \_\_\_\_\_\_\_\_.


**Answer:** 5 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 21 here (printed 1) so that numbers stay unique.

**Solution:**

$I = \int_{-\frac{1}{2}}^{1}([2x] + |x|)\,dx$

$= \int_{-\frac{1}{2}}^{0}(-1 - x)\,dx + \int_0^{1/2}(0 + x)\,dx + \int_{1/2}^{1}(1 + x)\,dx$

$= \left(-x - \frac{x^2}{2}\right)_{-\frac{1}{2}}^{0} + \left(\frac{x^2}{2}\right)_0^{1/2} + \left(x + \frac{x^2}{2}\right)_{\frac{1}{2}}^{1}$

$= (0) - \left(+\frac{1}{2} - \frac{1}{8}\right) + \frac{1}{8} + \left(1 + \frac{1}{2}\right) - \left(\frac{1}{2} + \frac{1}{8}\right) = \frac{5}{8}$

$\Rightarrow 8\int_{-\frac{1}{2}}^{1}([2x] + |x|)\,dx = 5$


---

## Q22 · Permutations and Combinations · OK · PDF page 12

The number of six letter words (with or without meaning), formed using all the letters of the word 'VOWELS', so that all the consonants never come together, is \_\_\_\_\_\_\_\_.


**Answer:** 576 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 22 here (printed 2) so that numbers stay unique.

**Solution:**

VOWELS

all the consonants never come together

= Total - all consonants come together

$= 6! - 4! \times 3! = 576$


---

## Q23 · Probability · OK · PDF page 13

An electric instrument consists of two units. Each unit must function independently for the instrument to operate. The probability that the first unit functions is 0.9 and that of the second unit is 0.8. The instrument is switched on and it fails to operate. If the probability that only the first unit failed and second unit is functioning is p. then 98 p is equal to \_\_\_\_\_\_\_\_.


**Answer:** 28 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 23 here (printed 3) so that numbers stay unique.

**Solution:**

$E_1$ = first unit is working

$E_2$ = second unit is working

$P(E_1) = 0.9$, $P(E_2) = 0.8$

$P(\bar{E}_1) = 0.1$, $P(\bar{E}_2) = 0.2$

$P = \frac{0.8 \times 0.1}{0.1 \times 0.2 + 0.9 \times 0.2 + 0.1 \times 0.8} = \frac{8}{28}$

So, $98P = 98 \times \frac{8}{28} = 28$


---

## Q24 · Binomial Theorem · OK · PDF page 13

If $\left(\frac{3^6}{4^4}\right)k$ is the term, independent of x, in the binomial expansion of $\left(\frac{x}{4} - \frac{12}{x^2}\right)^{12}$, then k is equal to \_\_\_\_\_\_\_\_.


**Answer:** 55 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 24 here (printed 4) so that numbers stay unique.

**Solution:**

$T_{r+1} = {}^{12}C_r\left(\frac{x}{4}\right)^{12-r}\left(-\frac{12}{x^2}\right)^r = {}^{12}C_r\left(\frac{1}{4}\right)^{12-r}(-12)^r\, x^{12-r-2r}$

$\Rightarrow 12 - 3r = 0$

$\Rightarrow r = 4$

So term independent from x is $T_5 = {}^{12}C_4 \cdot \frac{1}{4^8} \cdot 3^4 \cdot 4^4 = {}^{12}C_4 \cdot \frac{3^4}{4^4} = 55 \times \frac{3^6}{4^4}$


---

## Q25 · Three Dimensional Geometry · OK · PDF page 13

The square of the distance of the point of intersection of the line $\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z + 1}{6}$ and the plane $2x - y + z = 6$ from the point $(-1, -1, 2)$ is \_\_\_\_\_\_\_\_.


**Answer:** 61 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 25 here (printed 5) so that numbers stay unique.

**Solution:**

Equation of line

$\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z + 1}{6} = \lambda$

$\Rightarrow$ Let $P(2\lambda + 1,\ 3\lambda + 2,\ 6\lambda - 1)$ is point of intersection of line and plane

$\Rightarrow 2(2\lambda + 1) - 3\lambda - 2 + 6\lambda - 1 = 6$

$7\lambda = 7 \Rightarrow \lambda = 1$

Point $P(3, 5, 5)$

Square of distance from point $(-1, -1, 2)$ is $= 4^2 + 6^2 + 3^2 = 61$


---

## Q26 · Conic Sections · OK · PDF page 14

If the variable line $3x + 4y = \alpha$ lies between the two circles $(x - 1)^2 + (y - 1)^2 = 1$ and $(x - 9)^2 + (y - 1)^2 = 4$, without intercepting a chord on either circle, then the sum of all the integral values of $\alpha$ is \_\_\_\_\_\_\_\_.


**Answer:** 165 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 26 here (printed 6) so that numbers stay unique. The printed working writes $|7 - \alpha| \ge 10$ for the first circle; it should be $|7 - \alpha| \ge 5$ (distance $\frac{|7 - \alpha|}{5} \ge 1$), which gives the interval shown. The answer is not affected.

**Solution:**

<img src="images/jeemain-2021-08-31-s1-mat-q26/1.png" alt="Two circles: one with centre (1, 1) and radius 1 touching the x-axis, the other with centre (9, 1) and radius 2, and the line 3x + 4y = alpha running between them from lower left to upper right">

Line lies between the two circle

$(10 - \alpha)(31 - \alpha) \lt 0$

$10 \lt \alpha \lt 31$ ....... (1)

As well as line can be tangent to the circle

$P_1 \Rightarrow$ (distance of $(1, 1)$ from line)

$P_2 \Rightarrow$ (distance of $(9, 1)$ from line)

$P_1 \ge r_1 \Rightarrow |7 - \alpha| \ge 10 \Rightarrow \alpha \in (-\infty, -3] \cup [17, \infty)$ ........ (2)

$P_2 \ge r_2 \Rightarrow |31 - \alpha| \ge 10 \Rightarrow \alpha \in (-\infty, 21] \cup [41, \infty)$ ........ (3)

$(1) \cap (2) \cap (3) \Rightarrow 17 \le \alpha \le 21$

sum of integer value of $\alpha = 17 + 18 + \ldots + 21 = \frac{5}{2}(38) = 95$


---

## Q27 · Complex Numbers and Quadratic Equations · OK · PDF page 14

A point z moves in the complex plane such that $\arg\left(\frac{z - 2}{z + 2}\right) = \frac{\pi}{4}$, then the minimum value of $|z - 9\sqrt{2} - 2i|^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 98 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 27 here (printed 7) so that numbers stay unique.

**Solution:**

$\arg\left(\frac{z - 2}{z + 2}\right) = \frac{\pi}{4}$

$\Rightarrow \arg\left(\frac{x + iy - 2}{x + iy + 2}\right) = \frac{\pi}{4}$

$\Rightarrow \arg\left(\left(\frac{x + iy - 2}{x + iy + 2}\right)\left(\frac{x + 2 - iy}{x + 2 - iy}\right)\right) = \frac{\pi}{4}$

$\arg\left(\frac{x^2 + y^2 - 4 + 4iy}{(x + 2)^2 + y^2}\right) = \frac{\pi}{4}$

$\Rightarrow \frac{x^2 + y^2 - 4}{4y} = 1$

$x^2 + (y - 2)^2 = 8$ .......... (1)

Equation (1) is represent circle, whose centre $(0, 2)$ and radius $2\sqrt{2}$

Minimum distance $d = |AC - r|$

given point $A(9\sqrt{2}, 2)$, $|AC - r| = \left|9\sqrt{2} - 2\sqrt{2}\right| = 7\sqrt{2}$

$\Rightarrow$ square of distance $= d^2 = \left(7\sqrt{2}\right)^2 = 98$


---

## Q28 · Application of Derivatives · OK · PDF page 15

If 'R' is the least value of 'a' such that the function $f(x) = x^2 + ax + 1$ is increasing on $[1, 2]$ and 'S' is the greatest value of 'a' such that the function $f(x) = x^2 + ax + 1$ is decreasing on $[1, 2]$, then the value of $|R - S|$ is \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 28 here (printed 8) so that numbers stay unique.

**Solution:**

If $f'(x) = 2x + a \ge 0\ \forall\ x \in [1, 2] \Rightarrow a \ge -2x\ \forall\ x \in [1, 2]$

$a_{min} = R = -2$

If $f'(x) \le 0\ \forall\ x \in [1, 2] \Rightarrow 2x + a \le 0 \Rightarrow a \le -2x\ \forall\ x \in [1, 2]$

$a \le -4$

$a_{max} = S = -4$

$|R - S| = 2$

<b>Alternate :</b>

If $f(x)$ is increasing for all $x \in [1, 2]$ then $-\frac{a}{2} \le 1 \Rightarrow a \ge -2 \Rightarrow R = -2$

If $f(x)$ is decreasing for $x \in [1, 2]$, then $-\frac{a}{2} \ge 2 \Rightarrow a \le -4 \Rightarrow S = -4$

$|R - S| = 2$


---

## Q29 · Differential Equations · OK · PDF page 15

If $x\phi(x) = \int_5^x (3t^2 - 2\phi'(t))\,dt$, $x \gt -2$ and $\phi(0) = 4$, then $\phi(2)$ is \_\_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 29 here (printed 9) so that numbers stay unique.

**Solution:**

$x\phi(x) = \int_5^x (3t^2 - 2\phi'(t))\,dt$

$\phi(0) = 4$, $x \gt -2$

$\Rightarrow x\phi'(x) + 1\phi(x) = 3x^2 - 2\phi'(x)$

$\Rightarrow (x + 2)\phi'(x) + \phi(x) = 3x^2$

$\Rightarrow$ I.F. $= e^{\int\left(\frac{1}{x + 2}\right)dx} = x + 2$

$\Rightarrow \phi(x) \cdot (x + 2) = \int (x + 2)\left(\frac{3x^2}{x + 2}\right)dx$

$\Rightarrow \phi(x)\cdot(x + 2) = x^3 + c$

$\Rightarrow \phi(0) = 4,\ c = 8$

$\Rightarrow \phi(2) = \frac{8 + 8}{4} = 4$


---

## Q30 · Statistics · OK · PDF page 16

The mean of 10 numbers $7 \times 8,\ 10 \times 10,\ 13 \times 12,\ 16 \times 14,\ \ldots$ is \_\_\_\_\_\_\_\_.


**Answer:** 398 (± 0)

> ⚠️ The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered 30 here (printed 10) so that numbers stay unique.

**Solution:**

$\sum_{r=1}^{10}(3r + 4)(2r + 6)$

$= \sum_{r=1}^{10}(6r^2 + 26r + 24) = 6\sum_{r=1}^{10} r^2 + 26\sum_{r=1}^{10} r + \sum_{r=1}^{10} 24 = 6\left\{\frac{10 \cdot 11 \cdot 21}{6}\right\} + 26\left\{\frac{10 \cdot 11}{2}\right\} + 240$

$= 2310 + 1430 + 240 = 3980$

mean $= 398$
