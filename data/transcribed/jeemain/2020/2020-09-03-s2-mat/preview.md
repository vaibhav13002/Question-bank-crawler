# 3 Sep 2020 Shift 2 · Maths

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-03-s2/resonance_Mathematics.pdf`


---

## Q1 · Matrices · OK · PDF page 3

Let A be a $3 \times 3$ matrix such that $\text{adj } A = \begin{bmatrix} 2 & -1 & 1 \\ -1 & 0 & 2 \\ 1 & -2 & -1 \end{bmatrix}$ and $B = \text{adj}(\text{adj } A)$.

If $|A| = \lambda$ and $|(B^{-1})^T| = \mu$, then the ordered pair, $(|\lambda|, \mu)$ is equal to

- **(A)** $\left(3, \frac{1}{81}\right)$ ✅
- **(B)** $\left(9, \frac{1}{9}\right)$
- **(C)** $(3, 81)$
- **(D)** $\left(9, \frac{1}{81}\right)$

**Answer:** A

**Solution:**

$|\text{adj } A| = |A|^2 = 9$

$\Rightarrow |A| = \pm 3 = \lambda \Rightarrow |\lambda| = 3$

$\Rightarrow |B| = |\text{adj } A|^2 = 81$

$\Rightarrow |(B^{-1})^T| = |B^{-1}| = |B|^{-1} = \frac{1}{|B|} = \frac{1}{81} = \mu$


---

## Q2 · Differential Equations · OK · PDF page 3

If $x^3\,dy + xy\,dx = x^2\,dy + 2y\,dx$; $y(2) = e$ and $x \gt 1$, then $y(4)$ is equal to :

- **(A)** $\frac{\sqrt{e}}{2}$
- **(B)** $\frac{1}{2} + \sqrt{e}$
- **(C)** $\frac{3}{2}\sqrt{e}$ ✅
- **(D)** $\frac{3}{2} + \sqrt{e}$

**Answer:** C

**Solution:**

$x^3\,dy + xy\,dx = 2y\,dx + x^2\,dy$

$\Rightarrow (x^3 - x^2)\,dy = (2 - x)\,y\,dx$

$\Rightarrow \frac{dy}{y} = \frac{2 - x}{x^2(x - 1)}\,dx$

$\Rightarrow \int \frac{dy}{y} = \int \frac{2 - x}{x^2(x - 1)}\,dx$ .....(i)

Let $\frac{2 - x}{x^2(x - 1)} = \frac{A}{x} + \frac{B}{x^2} + \frac{C}{x - 1}$

$\Rightarrow 2 - x = A(x - 1) + B(x - 1) + Cx^2$

$\Rightarrow C = 1,\ B = -2$ and $A = -1$

$\Rightarrow \int \frac{dy}{y} = \int \left(\frac{-1}{x} - \frac{2}{x^2} + \frac{1}{x - 1}\right)dx$

$\Rightarrow \ell n\,y = -\ell n\,x + \frac{2}{x} + \ell n\,|x - 1| + C$

$\because y(2) = e$

$\Rightarrow 1 = -\ell n\,2 + 1 + 0 + C$

$\Rightarrow C = \ell n\,2$

$\Rightarrow \ell n\,y = -\ell n\,x + \frac{2}{x} + \ell n\,|x - 1| + \ell n\,2$

at $x = 4$

$\Rightarrow \ell n\,y(4) = -\ell n\,4 + \frac{1}{2} + \ell n\,3 + \ell n\,2$

$\Rightarrow \ell n\,y(4) = \ell n\left(\frac{3}{2}\right) + \frac{1}{2} = \ell n\left(\frac{3}{2}e^{1/2}\right)$

$\Rightarrow y(4) = \frac{3}{2}e^{1/2}$


---

## Q3 · Sequences and Series · OK · PDF page 4

If the sum of the series $20 + 19\frac{3}{5} + 19\frac{1}{5} + 18\frac{4}{5} + \ldots$ upto $n^{th}$ term is 488 and the $n^{th}$ term is negative, then :

- **(A)** $n^{th}$ term is $-4\frac{2}{5}$
- **(B)** $n = 41$
- **(C)** $n^{th}$ term is $-4$ ✅
- **(D)** $n = 60$

**Answer:** C

**Solution:**

$488 = \frac{n}{2}\left[2\left(\frac{100}{5}\right) + (n - 1)\left(-\frac{2}{5}\right)\right]$

$488 = \frac{n}{2}(101 - n) \Rightarrow n^2 - 101n + 2440 = 0$

$\Rightarrow n = 61$ or $40$

For $n = 40 \Rightarrow T_n \gt 0$

For $n = 61 \Rightarrow T_n \lt 0$

$T_n = \frac{100}{5} + (61 - 1)\left(-\frac{2}{5}\right) = -4$


---

## Q4 · Complex Numbers and Quadratic Equations · OK · PDF page 4

The set of all real values of $\lambda$ for which the quadratic equation $(\lambda^2 + 1)x^2 - 4\lambda x + 2 = 0$ always have exactly one root in the interval $(0, 1)$ is :

- **(A)** $(-3, -1)$
- **(B)** $(0, 2)$
- **(C)** $(1, 3]$ ✅
- **(D)** $(2, 4]$

**Answer:** C

**Solution:**

$f(0)\,f(1) \le 0$

$\Rightarrow 2(\lambda^2 + 1 - 4\lambda + 2) \le 0 \Rightarrow 2(\lambda^2 - 4\lambda + 3) \le 0$

$(\lambda - 1)(\lambda - 3) \le 0$

$\Rightarrow \lambda \in [1, 3]$

But at $\lambda = 1$, both roots are 1 so $\lambda \ne 1$


---

## Q5 · Relations and Functions · OK · PDF page 4

Let $R_1$ and $R_2$ be two relations defined as follows :

$R_1 = \{(a, b) \in \mathbb{R}^2 : a^2 + b^2 \in \mathbb{Q}\}$ and $R_2 = \{(a, b) \in \mathbb{R}^2 : a^2 + b^2 \notin \mathbb{Q}\}$,

where $\mathbb{Q}$ is the set of all rational numbers, then

- **(A)** $R_1$ is transitive but $R_2$ is not transitive.
- **(B)** $R_2$ is transitive but $R_1$ is not transitive.
- **(C)** Neither $R_1$ nor $R_2$ is transitive ✅
- **(D)** $R_1$ and $R_2$ are both transitive.

**Answer:** C

**Solution:**

For $R_1$ let $a = 1 + \sqrt{2},\ b = 1 - \sqrt{2},\ c = 8^{1/4}$

$aR_1b \Rightarrow a^2 + b^2 = (1 + \sqrt{2})^2 + (1 - \sqrt{2})^2 = 6 \in \mathbb{Q}$

$bR_1c \Rightarrow b^2 + c^2 = (1 - \sqrt{2})^2 + (8^{1/4})^2 = 3 \in \mathbb{Q}$

$aR_1c \Rightarrow a^2 + c^2 = (1 + \sqrt{2})^2 + (8^{1/4})^2 = 3 + 4\sqrt{2} \notin \mathbb{Q}$

$\therefore R_1$ is not transitive.

For $R_2$ let $a = 1 + \sqrt{2},\ b = \sqrt{2},\ c = 1 - \sqrt{2}$

$aR_2b \Rightarrow a^2 + b^2 = (1 + \sqrt{2})^2 + (\sqrt{2})^2 = 5 + 2\sqrt{2} \notin \mathbb{Q}$

$bR_2c \Rightarrow b^2 + c^2 = (\sqrt{2})^2 + (1 - \sqrt{2})^2 = 5 - 2\sqrt{2} \notin \mathbb{Q}$

$aR_2c \Rightarrow a^2 + c^2 = (1 + \sqrt{2})^2 + (1 - \sqrt{2})^2 = 6 \in \mathbb{Q}$

$\therefore R_2$ is not transitive.


---

## Q6 · Three Dimensional Geometry · OK · PDF page 5

The Plane which bisects the line joining the points $(4, -2, 3)$ and $(2, 4, -1)$ at right angles also passes through the point :

- **(A)** $(0, -1, 1)$
- **(B)** $(4, 0, -1)$ ✅
- **(C)** $(4, 0, 1)$
- **(D)** $(0, 1, -1)$

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-09-03-s2-mat-q6/1.png" alt="Plane perpendicular to the line joining A(4, -2, 3) and B(2, 4, -1), meeting it at the mid point P">

Mid point $P \equiv (3, 1, 1)$

Normal of plane is along the line AB.

D.R.'s of normal $= 4 - 2,\ -2 - 4,\ 3 - (-1) = 2, -6, 4 = 1, -3, 2$

Plane $\rightarrow 1(x - 3) - 3(y - 1) + 2(z - 1) = 0$

$\Rightarrow x - 3y + 2z - 2 = 0$


---

## Q7 · Sets · OK · PDF page 5

Let p, q, r be three statements such that the truth value of $(p \wedge q) \rightarrow (\sim q \vee r)$ is F. Then the truth values of p, q, r are respectively :

- **(A)** T, T, F ✅
- **(B)** T, T, T
- **(C)** T, F, T
- **(D)** F, T, F

**Answer:** A

**Solution:**

$(p \wedge q)$ should be TRUE and $(\sim q \vee r)$ should be FALSE.


---

## Q8 · Straight Lines · OK · PDF page 5

If a $\triangle ABC$ has vertices $A(-1, 7)$, $B(-7, 1)$ and $C(5, -5)$, then its orthocentre has coordinates:

- **(A)** $(-3, 3)$ ✅
- **(B)** $(3, -3)$
- **(C)** $\left(-\frac{3}{5}, \frac{3}{5}\right)$
- **(D)** $\left(\frac{3}{5}, -\frac{3}{5}\right)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-09-03-s2-mat-q8/1.png" alt="Triangle ABC with A(-1, 7) at the top, B(-7, 1) at the lower left and C(5, -5) at the lower right; altitudes AD, BE and CF meet at the orthocentre H">

$m_{BC} = \frac{6}{-12} = -\frac{1}{2}$

$\therefore$ Equation of AD is $y - 7 = 2(x + 1)$

$y = 2x + 9$ ..................(1)

$m_{AC} = \frac{12}{-6} = -2$

$\therefore$ Equation of BE is

$y - 1 = \frac{1}{2}(x + 7)$

$y = \frac{x}{2} + \frac{9}{2}$ ..................(2)

by (1) and (2)

$2x + 9 = \frac{x + 9}{2}$

$\Rightarrow 4x + 18 = x + 9$

$\Rightarrow 3x = 9 \Rightarrow x = -3$

$\therefore y = 3$


---

## Q9 · Application of Derivatives · OK · PDF page 5

Suppose $f(x)$ is a polynomial of degree four, having critical points at $-1, 0, 1$. If $T = \{x \in \mathbb{R} \mid f(x) = f(0)\}$, then the sum of squares of all the elements of T is :

- **(A)** 4 ✅
- **(B)** 6
- **(C)** 2
- **(D)** 8

**Answer:** A

**Solution:**

$f'(x) = k \cdot x(x + 1)(x - 1) = k(x^3 - x)$

$\Rightarrow f(x) = k\left(\frac{x^4}{4} - \frac{x^2}{2}\right) + C$

$\Rightarrow f(0) = C$

$\Rightarrow f(x) = f(0)$

$\Rightarrow k\,\frac{(x^4 - 2x^2)}{4} + C = C$

$\Rightarrow x^2(x^2 - 2) = 0$

$\Rightarrow x = 0, \sqrt{2}, -\sqrt{2}$

$\Rightarrow T = \{0, \sqrt{2}, -\sqrt{2}\}$


---

## Q10 · Binomial Theorem · OK · PDF page 7

If the term independent of x in the expansion of $\left(\frac{3}{2}x^2 - \frac{1}{3x}\right)^9$ is k, then 18k is equal to:

- **(A)** 11
- **(B)** 5
- **(C)** 9
- **(D)** 7 ✅

**Answer:** D

**Solution:**

$T_{r+1} = {}^9C_r\left(\frac{3x^2}{2}\right)^{9-r}\left(-\frac{1}{3x}\right)^r$

$= {}^9C_r\left(\frac{3}{2}\right)^{9-r}\left(-\frac{1}{3}\right)^r x^{18-3r}$

for the term independent of x put $r = 6$

$\Rightarrow T_7 = {}^9C_6\left(\frac{3}{2}\right)^3\left(-\frac{1}{3}\right)^6 = {}^9C_3\left(\frac{1}{6}\right)^3 = \frac{9 \times 8 \times 7}{3 \times 2 \times 1}\left(\frac{1}{6}\right)^3 = \left(\frac{7}{18}\right)$


---

## Q11 · Complex Numbers and Quadratic Equations · OK · PDF page 7

If $z_1, z_2$ are complex numbers such that $\text{Re}(z_1) = |z_1 - 1|$ and $\text{Re}(z_2) = |z_2 - 1|$ and $\arg(z_1 - z_2) = \frac{\pi}{6}$, then $\text{Im}(z_1 + z_2)$ is equal to :

- **(A)** $2\sqrt{3}$ ✅
- **(B)** $\frac{\sqrt{3}}{2}$
- **(C)** $\frac{1}{\sqrt{3}}$
- **(D)** $\frac{2}{\sqrt{3}}$

**Answer:** A

**Solution:**

$|z_1 - 1| = \text{Re}(z_1)$. Let $z_1 = x_1 + iy_1$ and $z_2 = x_2 + iy_2$

$(x_1 - 1)^2 + y_1^2 = x_1^2$

$y_1^2 - 2x_1 + 1 = 0$ .......(1)

$|z_2 - 1| = \text{Re}(z_2)$

$(x_2 - 1)^2 + y_2^2 = x_2^2$

$y_2^2 - 2x_2 + 1 = 0$ ......(2)

$y_1^2 - y_2^2 - 2(x_1 - x_2) = 0$

$(y_1 - y_2)(y_1 + y_2) = 2(x_1 - x_2)$

$y_1 + y_2 = 2\left(\frac{x_1 - x_2}{y_1 - y_2}\right)$ .....(3)

$\arg(z_1 - z_2) = \frac{\pi}{6}$

$\tan^{-1}\left(\frac{y_1 - y_2}{x_1 - x_2}\right) = \frac{\pi}{6}$

$\frac{y_1 - y_2}{x_1 - x_2} = \frac{1}{\sqrt{3}}$ .....(4)

$\therefore y_1 + y_2 = 2\sqrt{3} \Rightarrow \text{Im}(z_1 + z_2) = 2\sqrt{3}$


---

## Q12 · Statistics · OK · PDF page 8

Let $x_i$ $(1 \le i \le 10)$ be ten observation of a random variable X. If $\sum_{i=1}^{10}(x_i - p) = 3$ and $\sum_{i=1}^{10}(x_i - p)^2 = 9$ where $0 \ne p \in \mathbb{R}$, then the standard deviation of these observations is:

- **(A)** $\frac{4}{5}$
- **(B)** $\sqrt{\frac{3}{5}}$
- **(C)** $\frac{9}{10}$ ✅
- **(D)** $\frac{7}{10}$

**Answer:** C

**Solution:**

S.D. $= \sqrt{\frac{\sum_{i=1}^{10}(x_i - p)^2}{10} - \left(\frac{\sum_{i=1}^{10}(x_i - p)}{10}\right)^2}$

$= \sqrt{\frac{9}{10} - \left(\frac{3}{10}\right)^2} = \frac{9}{10}$


---

## Q13 · Probability · OK · PDF page 8

The probability that a randomly chosen 5-digit number is made from exactly two digits is:

- **(A)** $\frac{135}{10^4}$ ✅
- **(B)** $\frac{150}{10^4}$
- **(C)** $\frac{134}{10^4}$
- **(D)** $\frac{121}{10^4}$

**Answer:** A

**Solution:**

total $= 9(10^4)$

fav. way $= {}^9C_2\,(2^5 - 2) + {}^9C_1\,(2^4 - 1) = 36(30) + 9(15) = 1080 + 135$

Prob $= \frac{36 \times 30 + 9 \times 15}{9 \times 10^4} = \frac{4 \times 30 + 15}{10^4} = \frac{135}{10^4}$


---

## Q14 · Vector Algebra · OK · PDF page 8

Let $a, b, c \in \mathbb{R}$ be such that $a^2 + b^2 + c^2 = 1$. If $a\cos\theta = b\cos\left(\theta + \frac{2\pi}{3}\right) = c\cos\left(\theta + \frac{4\pi}{3}\right)$, where $\theta = \frac{\pi}{9}$, then the angle between the vectors $a\hat{i} + b\hat{j} + c\hat{k}$ and $b\hat{i} + c\hat{j} + a\hat{k}$ is:

- **(A)** 0
- **(B)** $\frac{2\pi}{3}$
- **(C)** $\frac{\pi}{2}$ ✅
- **(D)** $\frac{\pi}{9}$

**Answer:** C

**Solution:**

$a\cos\theta = b\cos\left(\theta + \frac{2\pi}{3}\right) = c\cos\left(\theta + \frac{4\pi}{3}\right) = k$

$a = \frac{k}{\cos\theta},\ b = \frac{k}{\cos\left(\theta + \frac{2\pi}{3}\right)},\ c = \frac{k}{\cos\left(\theta + \frac{4\pi}{3}\right)}$

$ab + bc + ca = k^2\,\frac{\left[\cos\left(\theta + \frac{4\pi}{3}\right) + \cos\theta + \cos\left(\theta + \frac{2\pi}{3}\right)\right]}{\cos\left(\theta + \frac{4\pi}{3}\right)\cos\theta\cos\left(\theta + \frac{2\pi}{3}\right)}$

$= k^2\left[\frac{\cos\theta + 2\cos(\theta + \pi)\cdot\cos\left(\frac{\pi}{3}\right)}{\cos\theta\cdot\cos\left(\theta + \frac{2\pi}{3}\right)\cdot\cos\left(\theta + \frac{4\pi}{3}\right)}\right]$

$= k^2\left[\frac{\cos\theta - 2\cos\theta\cdot\frac{1}{2}}{\cos\theta\cdot\cos\left(\theta + \frac{2\pi}{3}\right)\cdot\cos\left(\theta + \frac{4\pi}{3}\right)}\right] = 0$

$\cos\phi = \frac{(a\hat{i} + b\hat{j} + c\hat{k})\cdot(b\hat{i} + c\hat{j} + a\hat{k})}{\sqrt{a^2 + b^2 + c^2}\cdot\sqrt{b^2 + c^2 + a^2}} = ab + bc + ca = 0$

$\phi = \frac{\pi}{2}$


---

## Q15 · Application of Derivatives · OK · PDF page 9

If the surface area of a cube is increasing at a rate of $3.6\ \text{cm}^2/\text{sec}$, retaining its shape; then the rate of change of its volume (in $\text{cm}^3/\text{sec}$), when the length of a side of the cube is 10 cm, is:

- **(A)** 20
- **(B)** 10
- **(C)** 18
- **(D)** 9 ✅

**Answer:** D

**Solution:**

$S = 6a^2 \Rightarrow \frac{ds}{dt} = 12a\cdot\frac{da}{dt} = 3.6 \Rightarrow 12(10)\frac{da}{dt} = 3.6 \Rightarrow \frac{da}{dt} = 0.03$

$V = a^3 \Rightarrow \frac{dv}{dt} = 3a^2\cdot\frac{da}{dt} = 3(10)^2\cdot\left(\frac{3}{100}\right) = 9$


---

## Q16 · Limits and Derivatives · OK · PDF page 9

$\lim_{x \to a} \frac{(a + 2x)^{1/3} - (3x)^{1/3}}{(3a + x)^{1/3} - (4x)^{1/3}}$ $(a \ne 0)$ is equal to:

- **(A)** $\left(\frac{2}{9}\right)\left(\frac{2}{3}\right)^{1/3}$
- **(B)** $\left(\frac{2}{3}\right)^{4/3}$
- **(C)** $\left(\frac{2}{9}\right)^{4/3}$
- **(D)** $\left(\frac{2}{3}\right)\left(\frac{2}{9}\right)^{1/3}$ ✅

**Answer:** D

**Solution:**

$\lim_{x \to a} \frac{\frac{1}{3}(a + 2x)^{-2/3}\cdot 2 - \frac{1}{3}\cdot(3x)^{-2/3}\cdot 3}{\frac{1}{3}(3a + x)^{-2/3} - \frac{1}{3}(4x)^{-2/3}\cdot 4}$

$= \frac{\frac{1}{3}(3a)^{-2/3}\cdot(2 - 3)}{\frac{1}{3}(4a)^{-2/3}\cdot(1 - 4)} = \frac{3^{-2/3}}{4^{-2/3}}\cdot\frac{1}{3}$

$= \frac{2^{4/3}}{9^{1/3}}\cdot\frac{1}{3} = \frac{2}{3}\left(\frac{2}{9}\right)^{1/3}$


---

## Q17 · Conic Sections · OK · PDF page 9

Let $e_1$ and $e_2$ be the eccentricities of the ellipse, $\frac{x^2}{25} + \frac{y^2}{b^2} = 1$ $(b \lt 5)$ and the hyperbola, $\frac{x^2}{16} - \frac{y^2}{b^2} = 1$ respectively satisfying $e_1 e_2 = 1$. If $\alpha$ and $\beta$ are the distances between the foci of the ellipse and the foci of the hyperbola respectively, then the ordered pair $(\alpha, \beta)$ is equal to:

- **(A)** $(8, 10)$ ✅
- **(B)** $\left(\frac{20}{3}, 12\right)$
- **(C)** $(8, 12)$
- **(D)** $\left(\frac{24}{5}, 10\right)$

**Answer:** A

**Solution:**

$e_1 = \sqrt{1 - \frac{b^2}{25}}$; $e_2 = \sqrt{1 + \frac{b^2}{16}}$

$e_1 e_2 = 1$

$\Rightarrow (e_1 e_2)^2 = 1 \Rightarrow \left(1 - \frac{b^2}{25}\right)\left(1 + \frac{b^2}{16}\right) = 1 \Rightarrow 1 + \frac{b^2}{16} - \frac{b^2}{25} - \frac{b^4}{25 \times 16} = 1$

$\Rightarrow \frac{9}{16 \cdot 25}b^2 - \frac{b^4}{25 \cdot 16} = 0 \Rightarrow b^2 = 9$

$e_1 = \sqrt{1 - \frac{9}{25}} = \frac{4}{5}$

$e_2 = \sqrt{1 + \frac{9}{16}} = \frac{5}{4}$

$\alpha = 2(5)(e_1) = 8$

$\beta = 2(4)(e_2) = 10$

$(\alpha, \beta) = (8, 10)$


---

## Q18 · Integrals · OK · PDF page 10

If $\int \sin^{-1}\left(\sqrt{\frac{x}{1 + x}}\right)dx = A(x)\tan^{-1}(\sqrt{x}) + B(x) + C$, where C is a constant of integration, then the ordered pair $(A(x), B(x))$ can be :

- **(A)** $(x - 1, \sqrt{x})$
- **(B)** $(x - 1, -\sqrt{x})$
- **(C)** $(x + 1, \sqrt{x})$
- **(D)** $(x + 1, -\sqrt{x})$ ✅

**Answer:** D

**Solution:**

$I = \int \sin^{-1}\left(\frac{\sqrt{x}}{\sqrt{1 + x}}\right)dx$

$\int \tan^{-1}(\sqrt{x})\,dx = x\tan^{-1}\sqrt{x} - \int \frac{1}{1 + x}\cdot\frac{1}{2\sqrt{x}}\cdot x\,dx + C = x\tan^{-1}\sqrt{x} - \frac{1}{2}\int \frac{t\cdot 2t\,dt}{1 + t^2} + C$ $(x = t^2)$

$= x\tan^{-1}\sqrt{x} - \int \frac{t^2}{1 + t^2}\,dt + C = x\tan^{-1}\sqrt{x} - t + \tan^{-1}t + C = x\tan^{-1}\sqrt{x} - \sqrt{x} + \tan^{-1}\sqrt{x} + C$

$= (x + 1)\tan^{-1}\sqrt{x} - \sqrt{x} + C \Rightarrow A(x) = x + 1 \Rightarrow B(x) = -\sqrt{x}$


---

## Q19 · Integrals · OK · PDF page 10

If the value of the integral $\int_0^{1/2} \frac{x^2}{(1 - x^2)^{3/2}}dx$ is $\frac{k}{6}$, then k is equal to:

- **(A)** $2\sqrt{3} + \pi$
- **(B)** $2\sqrt{3} - \pi$ ✅
- **(C)** $3\sqrt{2} + \pi$
- **(D)** $3\sqrt{2} - \pi$

**Answer:** B

**Solution:**

$\frac{k}{6} = \int_0^{1/2} \frac{x^2}{(1 - x^2)^{3/2}}dx$ $\quad x = \sin\theta;\ dx = \cos\theta\,d\theta$

$\Rightarrow \frac{k}{6} = \int_0^{\pi/6} \frac{\sin^2\theta}{(1 - \sin^2\theta)^{3/2}}\cdot\cos\theta\,d\theta \Rightarrow \frac{k}{6} = \int_0^{\pi/6} \frac{\sin^2\theta}{\cos^3\theta}\cdot\cos\theta\,d\theta$

$\Rightarrow \frac{k}{6} = \int_0^{\pi/6} \tan^2\theta\,d\theta = \int_0^{\pi/6} (\sec^2\theta - 1)\,d\theta \Rightarrow \frac{k}{6} = (\tan\theta - \theta)_0^{\pi/6} = \left(\frac{1}{\sqrt{3}} - \frac{\pi}{6}\right) = \frac{2\sqrt{3} - \pi}{6}$

$\Rightarrow k = 2\sqrt{3} - \pi$


---

## Q20 · Conic Sections · OK · PDF page 11

Let the latus rectum of the parabola $y^2 = 4x$ be the common chord to the circles $C_1$ and $C_2$ each of them having radius $2\sqrt{5}$. Then, the distance between the centres of the circles $C_1$ and $C_2$ is:

- **(A)** 12
- **(B)** 8 ✅
- **(C)** $8\sqrt{5}$
- **(D)** $4\sqrt{5}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-09-03-s2-mat-q20/1.png" alt="Parabola y squared equals 4x with its latus rectum LL' through the focus S(1, 0), and two circles of radius 2 root 5 with centres C1 and C2 on the x-axis passing through L and L'">

$C_1C_2 = 2C_1S = 2\sqrt{20 - 4} = 8$


---

## Q21 · Application of Derivatives · OK · PDF page 11

If the tangent to the curve, $y = e^x$ at a point $(c, e^c)$ and the normal to the parabola, $y^2 = 4x$ at the point $(1, 2)$ intersect at the same point on the x-axis, then the value of c is….


**Answer:** 4 (± 0)

**Solution:**

For $(1, 2)$ of $y^2 = 4x \Rightarrow t = 1,\ a = 1$

normal $\Rightarrow tx + y = 2at + at^3$

$\Rightarrow x + y = 3$ intersect x-axis at $(3, 0)$

$y = e^x \Rightarrow \frac{dy}{dx} = e^x$

tangent $\Rightarrow y - e^c = e^c(x - c)$

at $(3, 0) \Rightarrow 0 - e^c = e^c(3 - c) \Rightarrow c = 4$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 12

Let a plane P contain two lines

$\vec{r} = \hat{i} + \lambda(\hat{i} + \hat{j}),\ \lambda \in \mathbb{R}$ and

$\vec{r} = -\hat{j} + \mu(\hat{j} - \hat{k}),\ \mu \in \mathbb{R}$.

If $Q(\alpha, \beta, \gamma)$ is the foot of the perpendicular drawn from the point $M(1, 0, 1)$ to P, then $3(\alpha + \beta + \gamma)$ equals…….


**Answer:** 5 (± 0)

**Solution:**

Normal of plane $= \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 0 \\ 0 & 1 & -1 \end{vmatrix}$

$\vec{n} = -\hat{i} + \hat{j} + \hat{k}$

D.R.'s $= -1, 1, 1$

Plane $\Rightarrow -1(x - 1) + 1(y - 0) + 1(z - 0) = 0$

$\Rightarrow x - y - z - 1 = 0$

If $(x, y, z)$ is foot of perpendicular of $M(1, 0, 1)$ on the plane then

$\Rightarrow \frac{x - 1}{1} = \frac{y - 0}{-1} = \frac{z - 1}{-1} = \frac{-(1 - 0 - 1 - 1)}{3}$

$x = \frac{4}{3},\ y = -\frac{1}{3},\ z = \frac{2}{3}$

$\alpha + \beta + \gamma = \frac{4}{3} - \frac{1}{3} + \frac{2}{3} = \frac{5}{3}$


---

## Q23 · Sequences and Series · OK · PDF page 12

If m arithmetic means (A.Ms) and three geometric means (G.Ms) are inserted between 3 and 243 such that $4^{th}$ A.M. is equal to $2^{nd}$ G.M., then m is equal to :


**Answer:** 39 (± 0)

**Solution:**

$3, A_1, A_2, A_3, \ldots\ldots A_m, 243$

$d = \frac{243 - 3}{m + 1} = \frac{240}{m + 1}$

$3, G_1, G_2, G_3, 243$

$r = \left(\frac{243}{3}\right)^{\frac{1}{3 + 1}} = (81)^{1/4} = 3$

$G_2 = A_4$

$\Rightarrow 3(3)^2 = 3 + 4\left(\frac{240}{m + 1}\right)$

$\Rightarrow 27 = 3 + \frac{960}{m + 1}$

$\Rightarrow m + 1 = 40$

$\Rightarrow m = 39$


---

## Q24 · Permutations and Combinations · OK · PDF page 13

The total number of 3-digit numbers, whose sum of digits is 10, is…….


**Answer:** 54 (± 0)

**Solution:**

Let $xyz$ be the three digit number

$x + y + z = 10,\ x \ge 1,\ y \ge 0,\ z \ge 0$

$x - 1 = t \Rightarrow x = 1 + t$, $x - 1 \ge 0$, $t \ge 0$

$t + y + z = 10 - 1$

$t + y + z = 9,\ 0 \le t, y, z \le 9$

total number of non negative integral solution $= {}^{9+3-1}C_{3-1} = {}^{11}C_2 = \frac{11 \cdot 10}{2} = 55$

But for $t = 9,\ x = 10$, so required number of integers $= 55 - 1 = 54$.


---

## Q25 · Determinants · OK · PDF page 13

Let S be the set of all integer solutions, $(x, y, z)$, of the system of equations

$x - 2y + 5z = 0$

$-2x + 4y + z = 0$

$-7x + 14y + 9z = 0$

Such that $15 \le x^2 + y^2 + z^2 \le 150$. Then, the number of elements in the set S is equal to….


**Answer:** 8 (± 0)

**Solution:**

$x - 2y + 5z = 0$ .......(i)

$-2x + 4y + z = 0$ .......(ii)

$-7x + 14y + 9z = 0$ .......(iii)

$2 \times$ (i) $+$ (ii) $\Rightarrow z = 0$

$\Rightarrow x = 2y$

$\Rightarrow 15 \le x^2 + y^2 + z^2 \le 150$

$\Rightarrow 15 \le 4y^2 + y^2 \le 150$

$\Rightarrow 3 \le y^2 \le 30$

$\Rightarrow y = \pm 2, \pm 3, \pm 4, \pm 5$

⇒ 8 solutions.
