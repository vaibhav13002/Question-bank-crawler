# 26 Feb 2021 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2021/2021-02-26-s1/resonance_Mathematics.pdf`


---

## Q1 · Application of Derivatives · OK · PDF page 2

The maximum slope of the curve $y = \frac{1}{2}x^4 - 5x^3 + 18x^2 - 19x$ occurs at the point:

- **(A)** $\left(3, \frac{21}{2}\right)$
- **(B)** $(2, 2)$ ✅
- **(C)** $(0, 0)$
- **(D)** $(2, 9)$

**Answer:** B

**Solution:**

$y' = 2x^3 - 15x^2 + 36x - 19$

$y'' = 6x^2 - 30x + 36$

$= 6(x - 2)(x - 3)$

$y'' = 0 \Rightarrow x = 2,\ x = 3$

$\because\ y''' = 12x - 30$

$y'''(2) \lt 0 \rightarrow$ maximum

$y'''(3) \gt 0$

so, at $x = 2$, $\frac{dy}{dx}$ is maximum

at $x = 2 \Rightarrow y = 2$

$\therefore\ (x, y) = (2, 2)$


---

## Q2 · Inverse Trigonometric Functions · OK · PDF page 2

If $\frac{\sin^{-1}x}{a} = \frac{\cos^{-1}x}{b} = \frac{\tan^{-1}y}{c}$; $0 \lt x \lt 1$, then the value of $\cos\left(\frac{\pi c}{a + b}\right)$ is :

- **(A)** $\frac{1 - y^2}{1 + y^2}$ ✅
- **(B)** $\frac{1 - y^2}{2y}$
- **(C)** $\frac{1 - y^2}{y\sqrt{y}}$
- **(D)** $1 - y^2$

**Answer:** A

**Solution:**

Let $\sin^{-1}x = \theta$

$\cos^{-1}x = \frac{\pi}{2} - \theta$,

Now $\frac{\theta}{a} = \frac{\frac{\pi}{2} - \theta}{b} = \frac{\tan^{-1}y}{c}$

$\because\ \frac{\theta}{a} = \frac{\frac{\pi}{2} - \theta}{b}$

$\Rightarrow b\theta = \frac{a\pi}{2} - a\theta$

$a + b = \frac{a\pi}{2\theta}$

Now $\cos\left(\frac{\pi c}{a + b}\right) = \cos\left(\frac{\pi c}{a\pi} \times 2\theta\right)$

$= \cos\left(\frac{2c}{a}\theta\right)$

$\because\ \frac{\theta}{a} = \frac{\tan^{-1}y}{c} \Rightarrow \frac{c\theta}{a} = \tan^{-1}y$

$\Rightarrow \cos(2\tan^{-1}y) = \frac{1 - y^2}{1 + y^2}$


---

## Q3 · Integrals · OK · PDF page 3

The value of $\int_{-\pi/2}^{\pi/2} \frac{\cos^2 x}{1 + 3^x}\,dx$ is:

- **(A)** $\frac{\pi}{2}$
- **(B)** $4\pi$
- **(C)** $2\pi$
- **(D)** $\frac{\pi}{4}$ ✅

**Answer:** D

**Solution:**

$I = \int_{-\pi/2}^{\pi/2}\left(\frac{\cos^2 x}{1 + 3^x}\right)dx$ &nbsp; (using property $\int_{-a}^{a} f(x)dx = \int_0^a (f(x) + f(-x))dx$)

$I = \int_0^{\pi/2} \cos^2 x\,dx$

$I = \int_0^{\pi/2}\left(\frac{1 + \cos 2x}{2}\right)dx = \frac{\pi}{4}$


---

## Q4 · Permutations and Combinations · OK · PDF page 3

The number of seven digit integers with sum of the digits equal to 10 and formed by using the digits 1, 2 and 3 only is:

- **(A)** 42
- **(B)** 35
- **(C)** 82
- **(D)** 77 ✅

**Answer:** D

**Solution:**

There are two possibilities

Case-I

1, 1, 1, 1, 1, 2, 3 $= \frac{7!}{5!} = 42$

Case -II

1, 1, 1, 1, 2, 2, 2 $= \frac{7!}{4!\,3!} = 35$

Total &nbsp; 42 + 35 = 77


---

## Q5 · Continuity and Differentiability · OK · PDF page 4

Let f be any function defined on R and let its satisfy the condition:

$|f(x) - f(y)| \le |(x - y)^2|,\ \forall (x, y) \in R$

If $f(0) = 1$, then :

- **(A)** $f(x) \gt 0,\ \forall x \in R$ ✅
- **(B)** $f(x)$ can take any value in R
- **(C)** $f(x) \lt 0,\ \forall x \in R$
- **(D)** $f(x) = 0,\ \forall x \in R$

**Answer:** A

**Solution:**

$\left|\frac{f(x) - f(y)}{(x - y)}\right| \le |x - y|$

$\Rightarrow x - y = h \Rightarrow x = y + h$

$\lim_{h \to 0}\left|\frac{f(y + h) - f(y)}{h}\right| \le 0$

$\Rightarrow |f'(y)| \le 0 \Rightarrow f'(y) = 0$

$\Rightarrow f(y) = c$ (constant) but $f(0) = 1$

$\Rightarrow f(x) = 1$


---

## Q6 · Three Dimensional Geometry · OK · PDF page 4

Consider the three planes

$P_1 : 3x + 15y + 21z = 9$

$P_2 : x - 3y - z = 5$, and

$P_3 : 2x + 10y + 14z = 5$

Then, which one of the following is true?

- **(A)** $P_1, P_2$, and $P_3$ all are parallel.
- **(B)** $P_1$ and $P_3$ are parallel. ✅
- **(C)** $P_2$ and $P_3$ are parallel.
- **(D)** $P_1$ and $P_2$ are parallel.

**Answer:** B

**Solution:**

If planes $a_1x + b_1y + c_1z + d_1 = 0$ and $a_2x + b_2y + c_2z + d_2 = 0$ are parallel then

$\frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2}$

so plane $P_1$ and $P_3$ are parallel


---

## Q7 · Probability · OK · PDF page 5

A fair coin is tossed a fixed number of times. If the probability of getting 7 heads is equal to probability of getting 9 heads, then the probability of getting 2 heads is :

- **(A)** $\frac{15}{2^{13}}$ ✅
- **(B)** $\frac{15}{2^{14}}$
- **(C)** $\frac{15}{2^{8}}$
- **(D)** $\frac{15}{2^{12}}$

**Answer:** A

**Solution:**

If coin is tossed n times then

${}^nC_7\left(\frac{1}{2}\right)^7\left(\frac{1}{2}\right)^{n-7} = {}^nC_9\left(\frac{1}{2}\right)^9\left(\frac{1}{2}\right)^{n-9}$

${}^nC_7\left(\frac{1}{2}\right)^n = {}^nC_9\left(\frac{1}{2}\right)^n \Rightarrow {}^nC_7 = {}^nC_9 \Rightarrow n = 16$

P (2 heads) $= {}^{16}C_2\left(\frac{1}{2}\right)^{14}\left(\frac{1}{2}\right)^2 = \frac{15}{2^{13}}$


---

## Q8 · Vector Algebra · OK · PDF page 5

If $\vec{a}$ and $\vec{b}$ are perpendicular, then $\vec{a} \times (\vec{a} \times (\vec{a} \times (\vec{a} \times \vec{b})))$ is equal to :

- **(A)** $\vec{0}$
- **(B)** $|\vec{a}|^4\,\vec{b}$ ✅
- **(C)** $\vec{a} \times \vec{b}$
- **(D)** $\frac{1}{2}|\vec{a}|^4\,\vec{b}$

**Answer:** B

**Solution:**

$\vec{a} \times (\vec{a} \times \vec{b})$

$= (\vec{a} \cdot \vec{b})\,\vec{a} - |\vec{a}|^2\,\vec{b}$

$= -|\vec{a}|^2\,\vec{b}$

$\vec{a} \times (\vec{a} \times (\vec{a} \times (\vec{a} \times \vec{b}))) = -\vec{a} \times (\vec{a} \times (|\vec{a}|^2\,\vec{b})) = -|\vec{a}|^2(\vec{a} \times (\vec{a} \times \vec{b}))$

$= -|\vec{a}|^2(-|\vec{a}|^2\,\vec{b}) = |\vec{a}|^4\,\vec{b}$


---

## Q9 · Sequences and Series · OK · PDF page 5

In an increasing geometric series, the sum of the second and the sixth term is $\frac{25}{2}$ and the product of the third and fifth term is 25. then the sum of $4^{th}$, $6^{th}$ and $8^{th}$ terms is equal to :

- **(A)** 32
- **(B)** 30
- **(C)** 35 ✅
- **(D)** 26

**Answer:** C

**Solution:**

$t_2 + t_6 = \frac{25}{2} \Rightarrow ar(1 + r^4) = \frac{25}{2}$ ......(1)

$t_3 \cdot t_5 = 25$

$ar^2 \cdot ar^4 = 25$

$a^2r^6 = 25$

$ar^3 = 5$ ......(2)

using equation (1) and (2)

$\frac{ar^3}{ar(1 + r^4)} = \frac{2}{5}$

$5r^2 = 2 + 2r^4$

$2r^4 - 5r^2 + 2 = 0$

$\Rightarrow r^2 = 2,\ \frac{1}{2}$,

$r^2 = 2$ &nbsp; $\left[\because\ r^2 = \frac{1}{2}\right.$ rejected (because of increasing GP)$\left.\right]$

$t_4 + t_6 + t_8 = ar^3 + ar^5 + ar^7$

$= ar^3(1 + r^2 + r^4) = 5(1 + 2 + 4) = 35$ Ans.


---

## Q10 · Integrals · OK · PDF page 6

The value of $\sum_{n=1}^{100}\int_{n-1}^{n} e^{x - [x]}\,dx$, where $[x]$ is the greatest integer $\le x$, is :

- **(A)** $100(e - 1)$ ✅
- **(B)** $100e$
- **(C)** $100(1 - e)$
- **(D)** $100(1 + e)$

**Answer:** A

**Solution:**

$= \int_0^{100} e^{\{x\}}dx = 100\int_0^1 e^{\{x\}}dx = 100\int_0^1 e^x dx = 100(e - 1)$ Ans.


---

## Q11 · Relations and Functions · OK · PDF page 6

Let $R = \{(P, Q) \mid P$ and $Q$ are at the same distance from the origin$\}$ be a relation, then the equivalence class of $(1, -1)$ is the set:

- **(A)** $S = \{(x, y) \mid x^2 + y^2 = \sqrt{2}\}$
- **(B)** $S = \{(x, y) \mid x^2 + y^2 = 2\}$ ✅
- **(C)** $S = \{(x, y) \mid x^2 + y^2 = 4\}$
- **(D)** $S = \{(x, y) \mid x^2 + y^2 = 1\}$

**Answer:** B

**Solution:**

The points which are equivalent to $(1, -1)$ are $(1, 1),\ (-1, 1),\ (-1, -1)$

so the equivalence class of $(1, -1)$ is the set $x^2 + y^2 = 2$

$\Rightarrow S = \{(x, y) \mid x^2 + y^2 = 2\}$


---

## Q12 · Conic Sections · OK · PDF page 7

In the circle given below, let OA = 1 unit, OB = 13 unit and PQ $\perp$ OB. Then the area of the triangle PQB (in square units) is :

<img src="images/jeemain-2021-02-26-s1-mat-q12/1.png" alt="A circle with centre on the x-axis at A, with O the origin at the left, B the rightmost point of the circle on the x-axis, and P (above the x-axis) and Q (below the x-axis) points on the circle joined to each other and to B, forming triangle PQB; PQ crosses the x-axis at A">

- **(A)** $26\sqrt{3}$
- **(B)** $24\sqrt{3}$ ✅
- **(C)** $26\sqrt{2}$
- **(D)** $24\sqrt{2}$

**Answer:** B

**Solution:**

Now OB = 13, OA = 1, OB $\perp$ PQ

OA.AB = AP.AQ (but AP = AQ)

$\Rightarrow AP = 2\sqrt{3}$

Area of $\triangle PQB = AP.AB = 24\sqrt{3}$


---

## Q13 · Matrices · OK · PDF page 7

Let A be a symmetric matrix of order 2 with integer entries. If the sum of the diagonal elements of $A^2$ is 1, then the possible number of such matrices is :

- **(A)** 4 ✅
- **(B)** 1
- **(C)** 6
- **(D)** 12

**Answer:** A

**Solution:**

$A = \begin{bmatrix} a & b \\ b & c \end{bmatrix} \Rightarrow A^2 = \begin{bmatrix} a & b \\ b & c \end{bmatrix}\begin{bmatrix} a & b \\ b & c \end{bmatrix}$

$= \begin{bmatrix} a^2 + b^2 & ab + bc \\ ab + bc & b^2 + c^2 \end{bmatrix}$

Sum of diagonal elements $a^2 + 2b^2 + c^2 = 1$ (where $a, b, c \in I$)

$\Rightarrow$ case - I

$a = \pm 1,\ b = 0,\ c = 0$

case -II

$a = 0,\ b = 0,\ c = \pm 1$

There total four such matrices are possible


---

## Q14 · Sequences and Series · OK · PDF page 8

The sum of the infinite series $1 + \frac{2}{3} + \frac{7}{3^2} + \frac{12}{3^3} + \frac{17}{3^4} + \frac{22}{3^5} + \ldots$ is equal to :

- **(A)** $\frac{15}{4}$
- **(B)** $\frac{11}{4}$
- **(C)** $\frac{13}{4}$ ✅
- **(D)** $\frac{9}{4}$

**Answer:** C

**Solution:**

$S = 1 + \frac{2}{3} + \frac{7}{3^2} + \frac{12}{3^3} + \ldots$ ......(i)

$\frac{S}{3} = \frac{1}{3} + \frac{2}{3^2} + \frac{7}{3^3} + \ldots$ ......(ii)

Adding (i) and (ii)

$\frac{2S}{3} = 1 + \frac{1}{3} + \frac{5}{3^2} + \frac{5}{3^3} + \ldots$

$\frac{2S}{3} = \frac{4}{3} + 5\left(\frac{\frac{1}{3^2}}{1 - \frac{1}{3}}\right)$

$\frac{2S}{3} = \frac{4}{3} + 5\left(\frac{\frac{1}{3^2}}{\frac{2}{3}}\right) \Rightarrow S = \frac{13}{4}$


---

## Q15 · Three Dimensional Geometry · OK · PDF page 8

If $(1, 5, 35)$, $(7, 5, 5)$, $(1, \lambda, 7)$ and $(2\lambda, 1, 2)$ are coplanar, then the sum of all possible values of $\lambda$ is :

- **(A)** $\frac{39}{5}$
- **(B)** $\frac{44}{5}$ ✅
- **(C)** $-\frac{39}{5}$
- **(D)** $-\frac{44}{5}$

**Answer:** B

**Solution:**

$\begin{vmatrix} 7 - 1 & 5 - 5 & 5 - 35 \\ 7 - 1 & 5 - \lambda & 5 - 7 \\ 7 - 2\lambda & 5 - 1 & 5 - 2 \end{vmatrix} = 0 \Rightarrow \begin{vmatrix} 6 & 0 & -30 \\ 6 & 5 - \lambda & -2 \\ 7 - 2\lambda & 4 & 3 \end{vmatrix} = 0$

$\Rightarrow 6(15 - 3\lambda + 8) - 30(24 - 2\lambda^2 + 17\lambda - 35) = 0$

$60\lambda^2 - 528\lambda + 468 = 0$

$\lambda_1 + \lambda_2 = \frac{528}{60} = \frac{44}{5}$


---

## Q16 · Limits and Derivatives · OK · PDF page 9

The value of $\lim_{h \to 0} 2\left\{\frac{\sqrt{3}\sin\left(\frac{\pi}{6} + h\right) - \cos\left(\frac{\pi}{6} + h\right)}{\sqrt{3}h\left(\sqrt{3}\cosh - \sinh\right)}\right\}$ is :

- **(A)** $\frac{2}{3}$
- **(B)** $\frac{4}{3}$ ✅
- **(C)** $\frac{3}{4}$
- **(D)** $\frac{2}{\sqrt{3}}$

**Answer:** B

**Solution:**

$\lim_{h \to 0} \frac{2 \times 2\left(\frac{\sqrt{3}}{2}\sin\left(\frac{\pi}{6} + h\right) - \frac{1}{2}\cos\left(\frac{\pi}{6} + h\right)\right)}{\sqrt{3}h\left(\sqrt{3}\cosh - \sinh\right)}$

$= \lim_{h \to 0} \frac{4\left(\sin\left(\frac{\pi}{6} + h\right)\cos\frac{\pi}{6} - \sin\frac{\pi}{6}\cos\left(\frac{\pi}{6} + h\right)\right)}{\sqrt{3}h\left(\sqrt{3}\cosh - \sinh\right)}$

$= \lim_{h \to 0} \frac{4}{\sqrt{3}}\,\frac{\sinh}{h\left(\sqrt{3}\cosh - \sinh\right)}$

$= \frac{4}{\sqrt{3} \times \sqrt{3}} = \frac{4}{3}$


---

## Q17 · Differential Equations · OK · PDF page 9

The rate of growth of bacteria in a culture is proportional to the number of bacteria present and the bacteria count is 1000 at initial time t = 0. The number of bacteria is increased by 20% in 2 hours. If the population of bacteria is 2000 after $\frac{k}{\log_e\left(\frac{6}{5}\right)}$ hours, then $\left(\frac{k}{\log_e 2}\right)^2$ is equal to

- **(A)** 8
- **(B)** 16
- **(C)** 4 ✅
- **(D)** 2

**Answer:** C

**Solution:**

$\frac{dN}{dt} = CN$

$\int_{1000}^{1200}\frac{dN}{N} = \int_0^2 C\,dt$

$(\ln N)_{1000}^{1200} = C(t)_0^2$

$\ln\frac{1200}{1000} = 2C$

$C = \frac{1}{2}\ln\left(\frac{6}{5}\right)$

$\therefore\ \int_{1000}^{2000}\frac{dN}{N} = \int_0^t c\,dt$

$(\ln N)_{1000}^{2000} = c(t)$

$\because\ c = \frac{1}{2}\ln\left(\frac{6}{5}\right)$

$\Rightarrow \ln 2 = \frac{1}{2}\ln\left(\frac{6}{5}\right)(t) \Rightarrow t = \frac{\ln 4}{\ln\left(\frac{6}{5}\right)} \Rightarrow k = \ln 4$

$\therefore\ \left(\frac{k}{\ln 2}\right)^2 = \left(\frac{\ln 4}{\ln 2}\right)^2 = 4$


---

## Q18 · Determinants · OK · PDF page 10

The value of $\begin{vmatrix} (a + 1)(a + 2) & a + 2 & 1 \\ (a + 2)(a + 3) & a + 3 & 1 \\ (a + 3)(a + 4) & a + 4 & 1 \end{vmatrix}$ is :

- **(A)** $(a + 1)(a + 2)(a + 3)$
- **(B)** 0
- **(C)** -2 ✅
- **(D)** $(a + 2)(a + 3)(a + 4)$

**Answer:** C

**Solution:**

$R_2 \to R_2 - R_1,\ R_3 \to R_3 - R_1$

$\begin{vmatrix} (a + 1)(a + 2) & a + 2 & 1 \\ 2(a + 2) & 1 & 0 \\ (a + 3)(a + 4) - (a + 1)(a + 2) & 2 & 0 \end{vmatrix}$

$2(a + 2) \times 2 - \{(a + 3)(a + 4) - (a + 1)(a + 2)\}$

$4(a + 2) - \{a^2 + 7a + 12 - (a^2 + 3a + 2)\}$

$4a + 8 - (4a + 10)$

$4a + 8 - 4a - 10$

$= -2$


---

## Q19 · Binomial Theorem · OK · PDF page 11

The maximum value of the term independent of 't' in the expansion of $\left(tx^{1/5} + \frac{(1 - x)^{1/10}}{t}\right)^{10}$ where $x \in (0, 1)$ is

- **(A)** $\frac{10!}{\sqrt{3}(5!)^2}$
- **(B)** $\frac{10!}{3(5!)^2}$
- **(C)** $\frac{2}{3\sqrt{3}}\,\frac{10!}{(5!)^2}$ ✅
- **(D)** $\frac{2}{3}\,\frac{10!}{(5!)^2}$

**Answer:** C

**Solution:**

$T_{r+1} = {}^{10}C_r\,(tx^{1/5})^{10-r}\left[\frac{(1 - x)^{1/10}}{t}\right]^r$

$= {}^{10}C_r\,\frac{t^{10-r}}{t^r}\left(x^{\frac{10-r}{5}}\right)(1 - x)^{r/10}$

For the term Independent of t

So &nbsp; $10 - 2r = 0$

$r = 5$ &nbsp; $\therefore\ T_6$ will be independent of t

So $T_6 = {}^{10}C_5\ x\,(1 - x)^{1/2}$

Now let $f(x) = x(1 - x)^{1/2}$

$f'(x) = 0 \Rightarrow (1 - x)^{1/2} - \frac{1}{2}\frac{x}{\sqrt{1 - x}} \Rightarrow x = \frac{2}{3}$

$\therefore$ greatest value of term which is independent to 't'

$T_6 = {}^{10}C_5\left(\frac{2}{3}\right)\left(1 - \frac{2}{3}\right)^{1/2} \Rightarrow T_6 = \frac{2}{3\sqrt{3}}\,\frac{10!}{(5!)^2}$


---

## Q20 · Straight Lines · OK · PDF page 11

The intersection of three lines $x - y = 0$, $x + 2y = 3$ and $2x + y = 6$ is a :

- **(A)** None of the above
- **(B)** Isosceles triangle ✅
- **(C)** Right angled triangle
- **(D)** Equilateral triangle

**Answer:** B

**Solution:**

<img src="images/jeemain-2021-02-26-s1-mat-q20/1.png" alt="Triangle ABC with A(3, 0) at the top, B(1, 1) at the bottom left and C(2, 2) at the bottom right; side AB is the line x + 2y = 3, side AC is the line 2x + y = 6 and side BC is the line x = y">

$AB = \sqrt{5}$; $BC = \sqrt{2}$; $AC = \sqrt{5}$

$AB = AC$

$\Rightarrow$ Triangle is isosceles


---

## Q21 · Differential Equations · OK · PDF page 12

The difference between degree and order of a differential equation that represents the family of curves given by $y^2 = a\left(x + \frac{\sqrt{a}}{2}\right)$, $a \gt 0$ is \_\_\_\_\_\_\_


**Answer:** 2 (± 0)

**Solution:**

$2yy' = a \Rightarrow y^2 = 2xy\left(\frac{dy}{dx}\right) + \frac{1}{2}\left[2y\left(\frac{dy}{dx}\right)\right]^{3/2}$

$\sqrt{2}\left[y\left(\frac{dy}{dx}\right)\right]^{3/2} = y^2 - 2xy\left(\frac{dy}{dx}\right)$

$2\left[y\left(\frac{dy}{dx}\right)\right]^3 = \left[y^2 - 2xy\left(\frac{dy}{dx}\right)\right]^2$

$\Rightarrow$ degree = 3, order = 1

degree $-$ order = 3 $-$ 1 = 2


---

## Q22 · Integrals · OK · PDF page 12

The value of integral $\int_0^{\pi}|\sin 2x|\,dx$ is \_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$\int_0^{\pi}|\sin 2x|\,dx = 2\int_0^{\pi/2}\sin 2x\,dx$ (using property $\int_0^{2a} f(x)dx = 2\int_0^a f(x)dx$, where $f(2a - x) = f(x)$)

$= (-\cos 2x)_0^{\pi/2} = 2$


---

## Q23 · Complex Numbers and Quadratic Equations · OK · PDF page 13

The number of solutions of the equation $\log_4(x - 1) = \log_2(x - 3)$ is \_\_\_\_\_\_\_


**Answer:** 1 (± 0)

**Solution:**

$\frac{1}{2}\log_2(x - 1) = \log_2(x - 3)$

$\Rightarrow (x - 1) = (x - 3)^2 \Rightarrow x^2 - 7x + 10 = 0 \Rightarrow (x - 5)(x - 2) = 0$

$x = 2, 5$

at $x = 2$, given equation is not defined

So number of solution is 1.


---

## Q24 · Trigonometric Functions · OK · PDF page 13

The number of integral values of 'k' for which the equation $3\sin x + 4\cos x = k + 1$ has a solution, $k \in R$ is \_\_\_\_\_\_\_


**Answer:** 11 (± 0)

**Solution:**

$-5 \le 3\sin x + 4\cos x \le 5$

$-5 \le k + 1 \le 5$

$-6 \le k \le 4$

$k = -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4$

$\Rightarrow$ 11 integral values of k


---

## Q25 · Application of Integrals · OK · PDF page 13

The area bounded by the lines $y = ||x - 1| - 2|$ is \_\_\_\_\_\_\_.


**Answer:** 4 (± 0)

> ⚠️ The printed answer is '4 sq.unit'; the question as printed does not say which region is meant (the solution takes the triangle between the curve and the x-axis).

**Solution:**

<img src="images/jeemain-2021-02-26-s1-mat-q25/1.png" alt="Graph of y = ||x - 1| - 2|: a W-shaped curve touching the x-axis at (-1, 0) and (3, 0), with a peak at (1, 2) between them; the triangle under the peak above the x-axis has base from (-1, 0) to (3, 0) and height 2">

$\Delta = \frac{1}{2} \times 4 \times 2 = 4$ sq. unit


---

## Q26 · Three Dimensional Geometry · OK · PDF page 14

Let $(\lambda, 2, 1)$ be a point on the plane which passes through the point $(4, -2, 2)$. If the plane is perpendicular to the line joining the points $(-2, -21, 29)$ and $(-1, -16, 23)$, then $\left(\frac{\lambda}{11}\right)^2 - \frac{4\lambda}{11} - 4$ is equal to \_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

direction ratios of line joining = 1, 5, $-6$

Equation of plane $\rightarrow\ 1(x - 4) + 5(y + 2) - 6(z - 2) = 0$

Plane passing through $(\lambda, 2, 1)$

$\Rightarrow \lambda - 4 + 5(2 + 2) - 6(1 - 2) = 0$

$\lambda = -22$

$\left(\frac{\lambda}{11}\right)^2 - \frac{4\lambda}{11} - 4 \Rightarrow 4 + 8 - 4 = 8$ Ans


---

## Q27 · Trigonometric Functions · OK · PDF page 14

If $\sqrt{3}(\cos^2 x) = (\sqrt{3} - 1)\cos x + 1$, the number of solutions of the given equation when $x \in \left[0, \frac{\pi}{2}\right]$ is \_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$\sqrt{3}\cos^2 x - (\sqrt{3} - 1)\cos x - 1 = 0$

$\sqrt{3}\cos^2 x - \sqrt{3}\cos x + \cos x - 1 = 0$

$(\sqrt{3}\cos x + 1)(\cos x - 1) = 0$

$\cos x = \frac{-1}{\sqrt{3}},\ 1$

$\cos x = 1 \Rightarrow x = 0$

Number of solution is 1


---

## Q28 · Binomial Theorem · OK · PDF page 14

Let m, $n \in N$ and gcd $(2, n) = 1$. If $30\binom{30}{0} + 29\binom{30}{1} + \ldots + 2\binom{30}{28} + 1\binom{30}{29} = n \cdot 2^m$, then $n + m$ is equal to \_\_\_\_\_\_\_ (here $\binom{n}{k} = {}^nC_k$)


**Answer:** 45 (± 0)

**Solution:**

$(1 + x)^{30} = {}^{30}C_0 + {}^{30}C_1 x + {}^{30}C_2 x^2 + {}^{30}C_3 x^3 + \ldots + {}^{30}C_{30}x^{30}$

Differentiate w.r.t x

$\Rightarrow 30(1 + x)^{29} = {}^{30}C_1 + {}^{30}C_2 \cdot 2x + \ldots + 30 \cdot {}^{30}C_{30}x^{29}$

Put x = 1

$\Rightarrow 30 \times 2^{29} = {}^{30}C_1 + {}^{30}C_2 \cdot 2 + \ldots + 30 \cdot {}^{30}C_{30}$

$\Rightarrow 15 \times 2^{30} = 30 \cdot {}^{30}C_0 + 29 \cdot {}^{30}C_1 + \ldots + 1 \cdot {}^{30}C_{29}$

so $n = 15$

$m = 30$ because gcd $(15, 2) = 1$

so $(n + m) = 15 + 30 = 45$


---

## Q29 · Complex Numbers and Quadratic Equations · OK · PDF page 15

The sum of $162^{th}$ power of the roots of the equation $x^3 - 2x^2 + 2x - 1 = 0$ is \_\_\_\_\_\_\_


**Answer:** 3 (± 0)

**Solution:**

$x^3 - 2x^2 + 2x - 1 = 0$

$(x - 1)(x^2 - x + 1) = 0$

$x = 1,\ x = -\omega,\ x = -\omega^2$

$1^{162} + (-\omega)^{162} + (-\omega^2)^{162}$

$1 + \omega^{162} + \omega^{324}$

$1 + 1 + 1 = 3$


---

## Q30 · Differential Equations · OK · PDF page 15

If $y = y(x)$ is the solution of the equation $e^{\sin y}\cos y\,\frac{dy}{dx} + e^{\sin y}\cos x = \cos x$, $y(0) = 0$: then $1 + y\left(\frac{\pi}{6}\right) + \frac{\sqrt{3}}{2}\,y\left(\frac{\pi}{3}\right) + \frac{1}{\sqrt{2}}\,y\left(\frac{\pi}{4}\right)$ is equal to \_\_\_\_\_\_\_.


**Answer:** 1 (± 0)

**Solution:**

$e^{\sin y}\cos y\,\frac{dy}{dx} + e^{\sin y}\cos x = \cos x$

Let $e^{\sin y} = t \Rightarrow e^{\sin y}\cos y\,\frac{dy}{dx} = \frac{dt}{dx}$

$\Rightarrow \frac{dt}{dx} + t\cos x = \cos x$

I.F $= e^{\int \cos x\,dx} = e^{\sin x}$

$te^{\sin x} = \int e^{\sin x}\cos x\,dx = e^{\sin x} + c$

$y(0) = 0 \Rightarrow c = 0$

$\Rightarrow e^{\sin x}\cdot e^{\sin y} = e^{\sin x} \Rightarrow e^{\sin y} = 1 \Rightarrow y = 0$

so $1 + y\left(\frac{\pi}{6}\right) + \frac{\sqrt{3}}{2}\,y\left(\frac{\pi}{3}\right) + \frac{1}{\sqrt{2}}\,y\left(\frac{\pi}{4}\right)$

$= 1 + 0 + 0 + 0 = 1$
