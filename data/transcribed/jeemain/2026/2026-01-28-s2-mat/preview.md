# 28 Jan 2026 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2026/2026-01-28-s2/careerpoint_que_1771399568.pdf`


---

## Q1 · Binomial Theorem · OK · PDF page 1

Given below two statements :

<b>Statement I :</b> $25^{13} + 20^{13} + 8^{13} + 3^{13}$ is divisible by 7 .

<b>Statement II :</b> The integral part of $(7 + 4\sqrt{3})^{25}$ is an odd number.

In the light of the above statements, choose the correct answer from the options given below :

- **(A)** Both Statement I and Statement II are false.
- **(B)** Both Statement I and Statement II are true. ✅
- **(C)** Statement I is false but Statement II is true.
- **(D)** Statement I is true but Statement II is false.

**Answer:** B

**Solution:**

<b>Statement I :</b>

<img src="images/jeemain-2026-01-28-s2-mat-q1/1.png" alt="25^13 + 3^13 is divisible by (25 + 3) and 20^13 + 8^13 is divisible by (20 + 8)">

$\therefore$ divisible by 7

<b>Statement II :</b>

$R = (7 + 4\sqrt{3})^{25} = I + f$

$R' = (7 - 4\sqrt{3})^{25} = f'$

$\therefore R + R' = 2\left[{}^{25}C_0 7^{25} + {}^{25}C_2 7^{23}(4\sqrt{3})^2 + \ldots\right]$

$I + f + f' =$ even integer

$\therefore I =$ odd integer

$\because 0 \lt f + f' \lt 2 \Rightarrow f + f' = 1$

$\Rightarrow$ Both the statements are correct


---

## Q2 · Binomial Theorem · OK · PDF page 1

The sum of the coefficients of $x^{499}$ and $x^{500}$ in $(1 + x)^{1000} + x(1 + x)^{999} + x^2(1 + x)^{998} + \ldots + x^{1000}$ is

- **(A)** ${}^{1001}C_{501}$
- **(B)** ${}^{1002}C_{500}$ ✅
- **(C)** ${}^{1002}C_{501}$
- **(D)** ${}^{1000}C_{501}$

**Answer:** B

**Solution:**

$S = (1 + x)^{1000} + x(1 + x)^{999} + x^2(1 + x)^{998} + \ldots + x^{1000}$

$= (1 + x)^{1000}\frac{\left(1 - \left(\frac{x}{1 + x}\right)^{1001}\right)}{1 - \frac{x}{1 + x}}$

$= (1 + x)^{1001} - x^{1001}$

Required sum $= {}^{1001}C_{499} + {}^{1001}C_{500} = {}^{1002}C_{500}$


---

## Q3 · Conic Sections · OK · PDF page 2

Let A be the focus of the parabola $y^2 = 8x$. Let the line $y = mx + c$ intersect the parabola at two distinct points B and C . If the centroid of the triangle ABC is $\left(\frac{7}{3}, \frac{4}{3}\right)$, then $(BC)^2$ is equal to :

- **(A)** 41
- **(B)** 80 ✅
- **(C)** 89
- **(D)** 32

**Answer:** B

**Solution:**

<img src="images/jeemain-2026-01-28-s2-mat-q3/1.png" alt="parabola with focus A(2,0) and chord through B(2t1², 4t1) and C(2t2², 4t2)">

Coordinates of centroid of triangle ABC are

$\frac{2}{3}\left(t_1^2 + t_2^2 + 1\right) = \frac{7}{3} \Rightarrow t_1^2 + t_2^2 = \frac{5}{2}$

$\frac{4}{3}(t_1 + t_2) = \frac{4}{3} \Rightarrow t_1 + t_2 = 1$

$(t_1 + t_2)^2 = t_1^2 + t_2^2 + 2t_1t_2 \Rightarrow t_1t_2 = \frac{-3}{4}$

$(t_1 - t_2)^2 = (t_1 + t_2)^2 - 4t_1t_2 = 4$

$(BC)^2 = 4\left(t_1^2 - t_2^2\right)^2 + 16(t_1 - t_2)^2$

$\Rightarrow (BC)^2 = 80$


---

## Q4 · Probability · OK · PDF page 2

The probability distribution of a random variable X is given below :

<table><tr><th>X</th><td>4k</td><td>$\frac{30}{7}k$</td><td>$\frac{32}{7}k$</td><td>$\frac{34}{7}k$</td><td>$\frac{36}{7}k$</td><td>$\frac{38}{7}k$</td><td>$\frac{40}{7}k$</td><td>6k</td></tr><tr><th>P(X)</th><td>$\frac{2}{15}$</td><td>$\frac{1}{15}$</td><td>$\frac{2}{15}$</td><td>$\frac{1}{5}$</td><td>$\frac{1}{15}$</td><td>$\frac{2}{15}$</td><td>$\frac{1}{5}$</td><td>$\frac{1}{15}$</td></tr></table>

If $E(X) = \frac{263}{15}$, then $P(X \lt 20)$ is equal to :

- **(A)** $\frac{3}{5}$
- **(B)** $\frac{8}{15}$
- **(C)** $\frac{11}{15}$ ✅
- **(D)** $\frac{14}{15}$

**Answer:** C

**Solution:**

$E(X) = \sum X_iP(X_i) = \frac{526k}{15 \times 7} = \frac{263}{15} \Rightarrow k = \frac{7}{2}$

<table><tr><th>X</th><td>14</td><td>15</td><td>16</td><td>17</td><td>18</td><td>19</td><td>20</td><td>21</td></tr><tr><th>P(X)</th><td>$\frac{2}{15}$</td><td>$\frac{1}{15}$</td><td>$\frac{2}{15}$</td><td>$\frac{1}{5}$</td><td>$\frac{1}{15}$</td><td>$\frac{2}{15}$</td><td>$\frac{1}{5}$</td><td>$\frac{1}{15}$</td></tr></table>

$P(X \lt 20) = 1 - P(X \geq 20) = 1 - P(X = 20) - P(X = 21) = 1 - \frac{1}{5} - \frac{1}{15} = \frac{11}{15}$


---

## Q5 · Continuity and Differentiability · OK · PDF page 3

Let $f(x) = \lim_{\theta \to 0}\left(\frac{\cos\pi x - x^{\left(\frac{2}{\theta}\right)}\sin(x - 1)}{1 + x^{\left(\frac{2}{\theta}\right)}(x - 1)}\right), x \in \mathbb{R}$. Consider the following two statements :

(I) $f(x)$ is discontinous at $x = 1$.

(II) $f(x)$ is continous at $x = -1$.

Then,

- **(A)** Neither (I) nor (II) is True ✅
- **(B)** Both (I) and (II) are True
- **(C)** Only (II) is True
- **(D)** Only (I) is True

**Answer:** A

**Solution:**

$f(x) = \begin{cases} \cos\pi x & x \to 1^- \\ \frac{-\sin(x - 1)}{(x - 1)} & x \to 1^+ \end{cases}$ $\quad \because 0 \lt x \lt 1 \to x^\infty = 0;\ x = 1 \to x^\infty = 1;\ x > 1 \to x^\infty = \infty$

$RHL = \lim_{x \to 1}\frac{-\sin(x - 1)}{(x - 1)} = -1$

$LHL = \lim_{x \to 1}\cos\pi x = -1, f(1) = -1$

$f(x)$ is continuous at $x = 1$

$f(x) = \begin{cases} \frac{-\sin(x - 1)}{(x - 1)} & x \to -1^- \\ \cos\pi x & x \to -1^+ \end{cases}$

$RHL = \lim_{x \to -1}\cos\pi x = -1$

$LHL = \lim_{x \to -1}\frac{-\sin(x - 1)}{(x - 1)} = \frac{\sin 2}{-2}$

$f(x)$ is discontinuous at $x = -1$


---

## Q6 · Inverse Trigonometric Functions · OK · PDF page 3

Considering the principal values of inverse trigonometric functions, the value of the expression $\tan\left(2\sin^{-1}\left(\frac{2}{\sqrt{13}}\right) - 2\cos^{-1}\left(\frac{3}{\sqrt{10}}\right)\right)$ is equal to :

- **(A)** $-\frac{33}{56}$
- **(B)** $\frac{33}{56}$ ✅
- **(C)** $\frac{16}{63}$
- **(D)** $-\frac{16}{63}$

**Answer:** B

**Solution:**

Let $\sin^{-1}\frac{2}{\sqrt{13}} = \theta$ &amp; $\cos^{-1}\frac{3}{\sqrt{10}} = \phi$

$\sin\theta = \frac{2}{\sqrt{13}}$ &amp; $\cos\phi = \frac{3}{\sqrt{10}}$

$\tan(2\theta - 2\phi) = \frac{\tan 2\theta - \tan 2\phi}{1 + \tan 2\theta\tan 2\phi}$

$\left(\because \tan 2\theta = \frac{2\tan\theta}{1 - \tan^2\theta}\right)$

$= \frac{\frac{12}{5} - \frac{3}{4}}{1 + \frac{12}{5} \cdot \frac{3}{4}}$

$= \frac{33}{56}$


---

## Q7 · Complex Numbers and Quadratic Equations · OK · PDF page 4

Let the arithmetic mean of $\frac{1}{a}$ and $\frac{1}{b}$ be $\frac{5}{16}$, $a > 2$. If $\alpha$ is such that $a, 4, \alpha, b$ are in A.P., then the equation $\alpha x^2 - ax + 2(\alpha - 2b) = 0$ has:

- **(A)** One root in $(1, 4)$ and another in $(-2, 0)$ ✅
- **(B)** One root in $(0, 2)$ and another in $(-4, -2)$
- **(C)** Complex roots of magnitude less than 2
- **(D)** Both roots in the interval $(-2, 0)$

**Answer:** A

**Solution:**

$a = 4 - d, \alpha = 4 + d, b = 4 + 2d$

$\Rightarrow (4 + d)x^2 - (4 - d)x + 2(4 + d - 8 - 4d) = 0$

$\Rightarrow (4 + d)x^2 - (4 - d)x + 2(-4 - 3d) = 0$

Also $\frac{\frac{1}{a} + \frac{1}{b}}{2} = \frac{5}{16}$

$\Rightarrow \frac{\frac{1}{4 - d} + \frac{1}{4 + 2d}}{2} = \frac{5}{16}$

$\Rightarrow d = \frac{-4}{5}, 2$ (reject) $\because a > 2$

Equation becomes

$16x^2 - 24x - 16 = 0$

$2x^2 - 3x - 2 = 0$

$x = 2, \frac{-1}{2}$


---

## Q8 · Relations and Functions · OK · PDF page 5

Given below are two statements :

<b>Statement I :</b> The function $f : \mathbb{R} \to \mathbb{R}$ defined by $f(x) = \frac{x}{1 + |x|}$ is one-one.

<b>Statement II :</b> The function $f : \mathbb{R} \to \mathbb{R}$ defined by $f(x) = \frac{x^2 + 4x - 30}{x^2 - 8x + 18}$ is many-one.

In the light of the above statements, choose the correct answer from the options given below :

- **(A)** Both <b>Statement I</b> and <b>Statement II</b> are false.
- **(B)** Both <b>Statement I</b> and <b>Statement II</b> are true. ✅
- **(C)** <b>Statement I</b> is false but <b>Statement II</b> is true .
- **(D)** <b>Statement I</b> is true but <b>Statement II</b> is false.

**Answer:** B

**Solution:**

<b>Statement 1:</b> $f(x) = \frac{x}{1 + |x|}$

$f(x) = \begin{cases} \frac{x}{1 + x} & x \geq 0 \\ \frac{x}{1 - x} & x \lt 0 \end{cases}$

<img src="images/jeemain-2026-01-28-s2-mat-q8/1.png" alt="graph of f rising through the origin between the asymptotes y = −1 and y = 1">

$f(x)$ is one-one

<b>Statement 2:</b> $f(x) = \frac{x^2 + 4x - 30}{x^2 - 8x + 18}, f(0) = \frac{-30}{18} = \frac{-5}{3}$

$\frac{-5}{3} = \frac{x^2 + 4x - 30}{x^2 - 8x + 18}$

On solving $x = 0, \frac{7}{2}$

$\Rightarrow f(0) = f\left(\frac{7}{2}\right) = \frac{-5}{3}$

$\therefore f(x)$ is many-one


---

## Q9 · Conic Sections · OK · PDF page 5

An ellipse has its center at (1,−2) , one focus at (3,−2) and one vertex at (5,-2). Then the length of its latus rectum is :

- **(A)** $\frac{16}{\sqrt{3}}$
- **(B)** 6 ✅
- **(C)** $4\sqrt{3}$
- **(D)** $6\sqrt{3}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2026-01-28-s2-mat-q9/1.png" alt="ellipse with centre C(1,−2), focus F1(3,−2) and vertex A1(5,−2) on the major axis">

$CA_1 = a = 4$

$CF_1 = ae = 2$

$e = \frac{1}{2}$

$LR = 2e\left(\frac{a}{e} - ae\right)$

$= 2 \times \frac{1}{2} \times \left(\frac{4}{1/2} - 2\right)$

= 6


---

## Q10 · Conic Sections · OK · PDF page 6

Let the ellipse $E : \frac{x^2}{144} + \frac{y^2}{169} = 1$ and the hyperbola $H : \frac{x^2}{16} - \frac{y^2}{\lambda^2} = -1$ have the same foci. If e and L respectively denote the eccentricity and the length of the latus rectum of H , then the value of $24(e + L)$ is :

- **(A)** 296 ✅
- **(B)** 126
- **(C)** 148
- **(D)** 67

**Answer:** A

**Solution:**

Equation of hyperbola: $\frac{y^2}{\lambda^2} - \frac{x^2}{16} = 1$

Equation of ellipse: $\frac{x^2}{144} + \frac{y^2}{169} = 1$

$e' = \sqrt{1 - \frac{144}{169}} = \frac{5}{13}$

focus $\Rightarrow (0, \pm 5) \rightarrow$ Taking (0, 5)

$\Rightarrow \lambda\sqrt{1 + \frac{16}{\lambda^2}} = 5$

$\Rightarrow \lambda^2 + 16 = 25$

$\lambda = 3$

Eccentricity of hyperbola $= \sqrt{1 + \frac{16}{\lambda^2}} = \frac{5}{3}$

Length of latus rectum of hyperbola $= \frac{2(16)}{3} = \frac{32}{3}$

$24(e + \ell) = 24\left[\frac{5}{3} + \frac{32}{3}\right] = 8 \times 37 = 296$


---

## Q11 · Application of Integrals · OK · PDF page 6

Let $P_1 : y = 4x^2$ and $P_2 : y = x^2 + 27$ be two parabolas. If the area of the bounded region enclosed between $P_1$ and $P_2$ is six times the area of the bounded region enclosed between the line $y = \alpha x, \alpha > 0$ and $P_1$, then $\alpha$ is equal to:

- **(A)** 8
- **(B)** 15
- **(C)** 12 ✅
- **(D)** 6

**Answer:** C

**Solution:**

<img src="images/jeemain-2026-01-28-s2-mat-q11/1.png" alt="P1: y = 4x² and P2: y = x² + 27 meeting at (−3,36) and (3,36); the region between them is shaded">

Area bounded between $P_1$ &amp; $P_2$ is

$\int_{-3}^{3}\left(\left(x^2 + 27\right) - \left(4x^2\right)\right)dx$

(P.O.I. of $P_1$ &amp; $P_2$ is $x = \pm 3$ )

$= 2\int_0^3\left(27 - 3x^2\right)dx = 2\left[27x - x^3\right]_0^3$

$= 2[81 - 27] = 108$

$\therefore$ Area bounded between $P_1$ &amp; L is 18 sq. units

(Area between $x^2 = 4ay$ &amp; line $x = my$ ) is $\frac{8a^2}{3m^3}$

$\therefore$ Area between $x^2 = \frac{y}{4}$ &amp; $x = \frac{y}{\alpha}$ is

$\frac{8 \cdot \left(\frac{1}{16}\right)^2}{3 \cdot \left(\frac{1}{\alpha}\right)^3} = 18$

$\Rightarrow \frac{8}{16.16} \cdot \frac{\alpha^3}{3} = 18 \Rightarrow \alpha^3 = 2^6.3^3$

$\Rightarrow \alpha = 12$


---

## Q12 · Conic Sections · OK · PDF page 7

Let the circle $x^2 + y^2 = 4$ intersect x -axis at the points $A(a, 0), a > 0$ and $B(b, 0)$. Let $P(2\cos\alpha, 2\sin\alpha), 0 \lt \alpha \lt \frac{\pi}{2}$ and $Q(2\cos\beta, 2\sin\beta)$ be two points such that $(\alpha - \beta) = \frac{\pi}{2}$. Then the point of intersection of AQ and BP lies on :

- **(A)** $x^2 + y^2 - 4y - 4 = 0$ ✅
- **(B)** $x^2 + y^2 - 4x - 4 = 0$
- **(C)** $x^2 + y^2 - 4x - 4y = 0$
- **(D)** $x^2 + y^2 - 4x - 4y - 4 = 0$

**Answer:** A

**Solution:**

Let point of intersection $R(h, k)$

$m_{BR} = m_{BP} \Rightarrow \frac{k}{h + 2} = \frac{2\sin\alpha}{2\cos\alpha + 2} \Rightarrow \frac{k}{h + 2} = \tan\frac{\alpha}{2}$

$m_{AR} = m_{AQ} \Rightarrow \frac{k}{h - 2} = \frac{2\sin\beta}{2\cos\beta - 2} = \frac{\sin\beta}{\cos\beta - 1} = -\cot\frac{\beta}{2} \Rightarrow \tan\frac{\beta}{2} = -\left(\frac{h - 2}{k}\right)$

$\frac{\alpha}{2} - \frac{\beta}{2} = \frac{\pi}{4}$

$\tan\left(\frac{\alpha}{2} - \frac{\beta}{2}\right) = \tan\frac{\pi}{4} = 1$

$\frac{\tan\frac{\alpha}{2} - \tan\frac{\beta}{2}}{1 + \tan\frac{\alpha}{2}\tan\frac{\beta}{2}} = 1$

$\frac{\frac{k}{h + 2} + \frac{h - 2}{k}}{1 - \left(\frac{k}{h + 2}\right)\left(\frac{h - 2}{k}\right)} = 1 \Rightarrow \frac{\frac{k^2 + h^2 - 4}{k(h + 2)}}{\frac{4k}{k(h + 2)}} = 1$

$\frac{h^2 + k^2 - 4}{4k} = 1$

$x^2 + y^2 - 4y - 4 = 0$


---

## Q13 · Integrals · OK · PDF page 8

Let [.] denote the greatest integer function. Then $\int_{-\pi/2}^{\pi/2}\left(\frac{12(3 + [x])}{3 + [\sin x] + [\cos x]}\right)dx$ is equal to:

- **(A)** $15\pi + 4$
- **(B)** $11\pi + 2$ ✅
- **(C)** $13\pi + 1$
- **(D)** $12\pi + 5$

**Answer:** B

**Solution:**

$I = \int_{-\pi/2}^{\pi/2}\frac{12(3 + [x])dx}{3 + [\sin x] + [\cos x]}$

$I = \int_{-\pi/2}^{-1}\frac{12(1)dx}{2} + \int_{-1}^{0}\frac{12(2)dx}{2} + \int_0^1\frac{12(3)dx}{3} + \int_1^{\pi/2}\frac{12(4)dx}{3}$

$I = 6\left(\frac{\pi}{2} - 1\right) + 12(0 + 1) + 12(1 - 0) + 16\left(\frac{\pi}{2} - 1\right)$

$I = 3\pi - 6 + 12 + 12 + 8\pi - 16$

$I = 11\pi + 2$


---

## Q14 · Differential Equations · OK · PDF page 8

Let $y = y(x)$ be the solution of the differential equation $x\frac{dy}{dx} - y = x^2\cot x, x \in (0, \pi)$. If $y\left(\frac{\pi}{2}\right) = \frac{\pi}{2}$, then $6y\left(\frac{\pi}{6}\right) - 8y\left(\frac{\pi}{4}\right)$ is equal to :

- **(A)** $3\pi$
- **(B)** $-3\pi$
- **(C)** $-\pi$ ✅
- **(D)** $\pi$

**Answer:** C

**Solution:**

$xdy - ydx = x^2\cot x\,dx$

$x^2d\left(\frac{y}{x}\right) = x^2\cot x\,dx$

$d\left(\frac{y}{x}\right) = \cot x\,dx$

$\int d\left(\frac{y}{x}\right) = \int\cot x\,dx$

$\frac{y}{x} = \log_e\sin x + C$

given $y\left(\frac{\pi}{2}\right) = \frac{\pi}{2}$

$\Rightarrow c = 1$

$y = x(\log_e\sin x + 1)$

$y\left(\frac{\pi}{6}\right) = \frac{\pi}{6}[-\log_e 2 + 1]$

$y\left(\frac{\pi}{4}\right) = \frac{\pi}{4}\left[-\frac{1}{2}\log_e 2 + 1\right]$

$6y\left(\frac{\pi}{6}\right) - 8y\left(\frac{\pi}{4}\right)$

$= \pi\left[(-\log_e 2 + 1) + 2\left(\frac{1}{2}\log_e 2 - 1\right)\right]$

$= \pi[1 - 2] = -\pi$


---

## Q15 · Relations and Functions · OK · PDF page 9

The sum of all the elements in the range of $f(x) = \text{Sgn}(\sin x) + \text{Sgn}(\cos x) + \text{Sgn}(\tan x) + \text{Sgn}(\cot x)$, $x \neq \frac{n\pi}{2}, n \in \mathbb{Z}$, where $\text{Sgn}(t) = \begin{cases} 1, & \text{if } t > 0 \\ -1 & \text{if } t \lt 0 \end{cases}$, is

- **(A)** 4
- **(B)** 2 ✅
- **(C)** −2
- **(D)** 0

**Answer:** B

**Solution:**

$x \in (0, \pi/2) \Rightarrow y = 1 + 1 + 1 + 1 = 4$

$x \in (\pi/2, \pi) \Rightarrow y = 1 - 1 - 1 - 1 = -2$

$x \in (\pi, 3\pi/2) \Rightarrow y = -1 - 1 + 1 + 1 = 0$

$x \in (3\pi/2, 2\pi) \Rightarrow y = -1 + 1 - 1 - 1 = -2$

$\therefore$ Range of y is $\{-2, 0, 4\}$

Required sum $= -2 + 0 + 4 = 2$


---

## Q16 · Three Dimensional Geometry · OK · PDF page 10

Let $Q(a, b, c)$ be the image of the point $P(3, 2, 1)$ in the line $\frac{x - 1}{1} = \frac{y}{2} = \frac{z - 1}{1}$. Then the distance of Q from the line $\frac{x - 9}{3} = \frac{y - 9}{2} = \frac{z - 5}{-2}$ is

- **(A)** 6
- **(B)** 8
- **(C)** 7 ✅
- **(D)** 5

**Answer:** C

**Solution:**

<img src="images/jeemain-2026-01-28-s2-mat-q16/1.png" alt="P(3,2,1) and its image Q on either side of the line through (r+1, 2r, r+1) with direction <1,2,1>, N the foot of the perpendicular">

drs of $PN = \langle r - 2, 2r - 2, r\rangle$

$1.(r - 2) + 2(2r - 2) + 1.(r) = 0$

$6r = 6 \Rightarrow r = 1$

$\therefore N \equiv (2, 2, 2)$

$\Rightarrow Q \equiv (1, 2, 3)$

<img src="images/jeemain-2026-01-28-s2-mat-q16/2.png" alt="Q(1,2,3) joined to A(9,9,5) on the second line (direction <3,2,−2>), with AQ along <8,7,2> and M the foot of the perpendicular from Q">

$AQ = \sqrt{64 + 49 + 4} = \sqrt{117}$

$AM = \left|\frac{24 + 14 - 4}{\sqrt{9 + 4 + 4}}\right| = \frac{34}{\sqrt{17}} = 2\sqrt{17} \quad \because\left(\text{by Projection} = \frac{\overrightarrow{AQ} \cdot \overrightarrow{AM}}{\left|\overrightarrow{AM}\right|}\right)$

$\therefore QM = \sqrt{117 - 68} = \sqrt{49} = 7$


---

## Q17 · Vector Algebra · OK · PDF page 10

Let P be a point in the plane of the vector $\overrightarrow{AB} = 3\hat{i} + \hat{j} - \hat{k}$ and $\overrightarrow{AC} = \hat{i} - \hat{j} + 3\hat{k}$ such that P is equidistant from the lines AB and AC . If $\left|\overrightarrow{AP}\right| = \frac{\sqrt{5}}{2}$, then the area of the triangle ABP is :

- **(A)** 2
- **(B)** $\frac{3}{2}$
- **(C)** $\frac{\sqrt{30}}{4}$ ✅
- **(D)** $\frac{\sqrt{26}}{4}$

**Answer:** C

**Solution:**

$\cos 2\theta = \frac{3 - 1 - 3}{\sqrt{11} \cdot \sqrt{11}} = -\frac{1}{11}$

<img src="images/jeemain-2026-01-28-s2-mat-q17/1.png" alt="triangle ABC with AB = √11; AP = √5/2 along the bisector of angle A, making angle θ with AB">

$1 - 2\sin^2\theta = -\frac{1}{11} \Rightarrow 2\sin^2\theta = \frac{12}{11} \Rightarrow \sin\theta = \sqrt{\frac{6}{11}}$

$\therefore \text{Area}(\Delta APB) = \frac{1}{2} \times \sqrt{11} \cdot \frac{\sqrt{5}}{2} \cdot \sqrt{\frac{6}{11}} = \frac{\sqrt{30}}{4}$


---

## Q18 · Complex Numbers and Quadratic Equations · OK · PDF page 11

Let $A = \{z \in \mathbb{C} : |z - 2| \leq 4\}$ and $B = \{z \in \mathbb{C} : |z - 2| + |z + 2| = 5\}$. Then the max $\{|z_1 - z_2| : z_1 \in A \text{ and } z_2 \in B\}$ is

- **(A)** $\frac{15}{2}$
- **(B)** 8
- **(C)** $\frac{17}{2}$ ✅
- **(D)** 9

**Answer:** C

**Solution:**

$|z - 2| \leq 4 \Rightarrow (x - 2)^2 + y^2 \leq 16$

$|z - 2| + |z + 2| = 5 \Rightarrow \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$

$\Rightarrow \frac{4x^2}{25} + \frac{4y^2}{9} = 1$

<img src="images/jeemain-2026-01-28-s2-mat-q18/1.png" alt="disc centred at (2,0) of radius 4 reaching A(z1) = (6,0), and the ellipse with vertices (±5/2, 0); B(z2) = (−5/2, 0)">

Maximum value of $|z_1 - z_2| = 6 + \frac{5}{2} = \frac{17}{2}$


---

## Q19 · Integrals · OK · PDF page 11

Let $f(x) = \int\frac{dx}{x^{\left(\frac{2}{3}\right)} + 2x^{\left(\frac{1}{2}\right)}}$ be such that $f(0) = -26 + 24\log_e(2)$. If $f(1) = a + b\log_e(3)$, where $a, b \in \mathbb{Z}$, then $a + b$ is equal to:

- **(A)** −18
- **(B)** −5
- **(C)** −11 ✅
- **(D)** −26

**Answer:** C

**Solution:**

$f(x) = \int\frac{dx}{x^{2/3} + 2x^{1/2}}$

Put $x = t^6 \Rightarrow dx = 6t^5dt$

$= \int\frac{6t^5dt}{t^4 + 2t^3} = 6\int\frac{\left(t^2 - 4\right) + 4}{t + 2}dt$

$= 6\left[\int(t - 2)dt + 4\int\frac{1}{t + 2}dt\right]$

$= 6\left[\frac{t^2}{2} - 2t + 4\ln(t + 2)\right] + C$

$= 3x^{1/3} - 12x^{1/6} + 24\ln\left(x^{1/6} + 2\right) + C$

$f(0) = 24\ln 2 + C = -26 + 24\ln 2$ (given)

$\Rightarrow C = -26$

Now

$f(1) = -35 + 24\ln 3 = a + b\ln 3$ (as given in ques.)

$\Rightarrow a = -35$ &amp; $b = 24$

$\Rightarrow a + b = -11$


---

## Q20 · Sequences and Series · OK · PDF page 12

$\frac{6}{3^{26}} + \frac{10.1}{3^{25}} + \frac{10.2}{3^{24}} + \frac{10.2^2}{3^{23}} + \ldots + \frac{10.2^{24}}{3}$ is equal to

- **(A)** $2^{25}$
- **(B)** $2^{26}$ ✅
- **(C)** $3^{25}$
- **(D)** $3^{26}$

**Answer:** B

**Solution:**

$S = \frac{6}{3^{26}} + \frac{10}{3^{25}}\left[\frac{(6)^{25} - 1}{6 - 1}\right]$

$S = \frac{6}{3^{26}} + \frac{10}{3^{25}}\left[\frac{6^{25} - 1}{5}\right]$

$S = \frac{2}{3^{25}} + 2\left[2^{25} - \frac{1}{3^{25}}\right]$

$S = 2^{26}$


---

## Q21 · Sequences and Series · OK · PDF page 12

If $\sum_{r=1}^{25}\left(\frac{r}{r^4 + r^2 + 1}\right) = \frac{p}{q}$, where p and q are positive integers such that $\gcd(p, q) = 1$, then $p + q$ is equal to \_\_\_\_ .


**Answer:** 976 (± 0)

**Solution:**

$S = \sum\frac{r}{\left(r^2 + r + 1\right)\left(r^2 - r + 1\right)}$

$= \frac{1}{2}\sum_{r=1}^{25}\left(\frac{1}{r^2 - r + 1} - \frac{1}{r^2 + r + 1}\right)$

$= \frac{1}{2}\left[\left(\frac{1}{1} - \frac{1}{3}\right) + \left(\frac{1}{3} - \frac{1}{7}\right) + \ldots + \left(\frac{1}{601} - \frac{1}{651}\right)\right]$

$= \frac{1}{2}\left[\frac{1}{1} - \frac{1}{651}\right]$

$= \frac{1}{2}\left[\frac{650}{651}\right] = \frac{325}{651}$

$\frac{p}{q} = \frac{325}{651} \Rightarrow p + q = 976$


---

## Q22 · Permutations and Combinations · OK · PDF page 13

Three persons enter in a lift at the ground floor. The lift will go upto 10<sup>th</sup> floor. The number of ways, in which the three persons can exit the lift at three different floors, if the lift does not stop at first, second and third floors, is equal to \_\_\_\_ .


**Answer:** 210 (± 0)

**Solution:**

${}^{7}C_3 \times 3!$

= 210


---

## Q23 · Application of Derivatives · OK · PDF page 13

Let f be a differentiable function satisfying

$f(x) = 1 - 2x + \int_0^x e^{(x-t)}f(t)dt, x \in \mathbb{R}$ and let $g(x) = \int_0^x (f(t) + 2)^{15}(t - 4)^6(t + 12)^{17}dt, x \in \mathbb{R}$.

If p and q are respectively the points of local minima and local maxima of g , then the value of $|p + q|$ is equal to \_\_\_\_ .


**Answer:** 9 (± 0)

**Solution:**

$f(x) = 1 - 2x + e^x\int_0^x e^{-t}f(t)dt$

$e^{-x}f(x) = (1 - 2x)e^{-x} + \int_0^x e^{-t}f(t)dt$

$e^{-x}f'(x) - e^{-x}f(x) = -2e^{-x} + (1 - 2x)e^{-x}(-1) + e^{-x}f(x)$

$f'(x) - 2f(x) = 2x - 3$

$\frac{dy}{dx} - 2y = 2x - 3$

$\Rightarrow y.e^{-2x} = \int e^{-2x}(2x - 3)dx \quad \because f(0) = 1$

On solving we get

$f(x) = 1 - x$

$g(x) = \int_0^x (3 - t)^{15}(t - 4)^6(t + 12)^{17}dt$

$g'(x) = (3 - x)^{15}(x - 4)^6(x + 12)^{17}$

$= -(x - 3)^{15}(x - 4)^6(x + 12)^{17}$

<img src="images/jeemain-2026-01-28-s2-mat-q23/1.png" alt="sign of g′: negative before −12, positive between −12 and 3, negative after 3 (and after 4)">

Local maxima $\Rightarrow q = 3$

Local minima $\Rightarrow p = -12$, $|p + q| = 9$


---

## Q24 · Three Dimensional Geometry · OK · PDF page 13

If the distance of the point $P(43, \alpha, \beta), \beta \lt 0$, from the line $\vec{r} = 4\hat{i} - \hat{k} + \mu\left(2\hat{i} + 3\hat{k}\right), \mu \in \mathbb{R}$ along a line with direction ratios 3, −1, 0 is $13\sqrt{10}$, then $\alpha^2 + \beta^2$ is equal to \_\_\_\_ .


**Answer:** 170 (± 0)

**Solution:**

$\frac{x - 43}{3} = \frac{y - \alpha}{-1} = \frac{z - \beta}{0} \Rightarrow P_1(43 + 3\lambda, \alpha - \lambda, \beta)$

$\frac{x - 4}{2} = \frac{y}{0} = \frac{z + 1}{3} \Rightarrow P_1(2\mu + 4, 0, 3\mu - 1)$

$\therefore \mu = \frac{3\lambda + 39}{2}, \alpha = \lambda, \beta = \frac{9\lambda + 115}{2}$

$P(43, \alpha, \beta), P_1(43 + 3\alpha, 0, \beta)$

$(PP_1)^2 = 1690 = 10\alpha^2, \quad \alpha = \pm 13$

$\Rightarrow \alpha = +13 \rightarrow \beta = \frac{117 + 115}{2} = 116$ (rejected)

$\Rightarrow \alpha = -13 \rightarrow \beta = \frac{-117 + 115}{2} = -1 \quad \because (\beta \lt 0)$

$\therefore \alpha^2 + \beta^2 = 170$

So, $\alpha = -13, \beta = -1$


---

## Q25 · Matrices · OK · PDF page 14

Let $A = \begin{bmatrix} 3 & -4 \\ 1 & -1 \end{bmatrix}$ and B be two matrices such that $A^{100} = 100B + I$. Then the sum of all the elements of $B^{100}$ is \_\_\_\_ .


**Answer:** 0 (± 0)

**Solution:**

$A = I + \begin{bmatrix} 2 & -4 \\ 1 & -2 \end{bmatrix}$, let $M = \begin{bmatrix} 2 & -4 \\ 1 & -2 \end{bmatrix}$

$M^2 = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix} = M^3 = M^4 = \ldots = M^{100}$

$A^{100} = (I + M)^{100} = \sum_{r=0}^{100}\binom{100}{r}M^r.I$

$A^{100} = I + 100M = I + 100B$

$\therefore M = B \Rightarrow M^{100} = B^{100} = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}$
