# 22 Jan 2025 Shift 1 · Maths

25 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-01-22-s1/resonance_Mathematics.pdf`


---

## Q1 · Probability · OK · PDF page 2

Two balls are selected at random one by one without replacement from a bag containing 4 white and 6 black balls. If the probability that the first selected ball is black, given that the second selected ball is also black, is $\frac{m}{n}$, where $\gcd(m, n) = 1$, then $m + n$ is equal to:

- **(A)** 14 ✅
- **(B)** 4
- **(C)** 11
- **(D)** 13

**Answer:** A

**Solution:**

W $\rightarrow$ 4 and B : 6

A : 2nd selected ball is black

$E_1$ : 1st selected ball is white : $P(E_1) = \frac{4}{10}$ : $P\left(\frac{A}{E_1}\right) = \frac{6}{9}$

$E_2$ : 1st selected ball is black : $P(E_2) = \frac{6}{10}$ : $P\left(\frac{A}{E_2}\right) = \frac{5}{9}$

$\therefore P\left(\frac{E_2}{A}\right) = \frac{\frac{6}{10} \times \frac{5}{9}}{\frac{4}{10} \times \frac{6}{9} + \frac{6}{10} \times \frac{5}{9}} = \frac{30}{24 + 30} = \frac{30}{54} = \frac{15}{27} = \frac{5}{9}$

$\therefore m + n = 14$


---

## Q2 · Conic Sections · OK · PDF page 2

Let the parabola $y = x^2 + px - 3$, meet the coordinate axes at the points P, Q and R. If the circle C with centre at $(-1, -1)$ passes through the points P, Q and R, then the area of $\Delta PQR$ is:

- **(A)** 5
- **(B)** 6 ✅
- **(C)** 7
- **(D)** 4

**Answer:** B

**Solution:**

Parabola cuts x-axis at $y = 0$: $x^2 + px - 3 = 0$ ...(1)

and y-axis at $x = 0$: $y = -3$

Now radius of circle $= \sqrt{(-1-0)^2 + (-1+3)^2} = \sqrt{5}$

equation of circle: $(x + 1)^2 + (y + 1)^2 = 5$

point $(x, 0)$ satisfying circle: $(x + 1)^2 + 1 = 5 \Rightarrow x + 1 = \pm 2 \Rightarrow x = -3, 1$

Now sum of roots of (1) $= -p = -2 \Rightarrow p = 2$

Solving $x^2 + 2x - 3 = 0$: $x = -3, 1$

So points are $(0, -3)$, $(-3, 0)$ & $(1, 0)$

area $= \frac{1}{2} \times 4 \times 3 = 6$


---

## Q3 · Permutations and Combinations · OK · PDF page 3

From all the English alphabets, five letters are chosen and are arranged in alphabetical order. The total number of ways, in which the middle letter is 'M', is:

- **(A)** 5148 ✅
- **(B)** 14950
- **(C)** 6084
- **(D)** 4356

**Answer:** A

**Solution:**

There are 12 alphabets before M and 13 alphabets after M.

So, total number of ways $= {}^{12}C_2 \times {}^{13}C_2 = \frac{12 \times 11}{2} \times \frac{13 \times 12}{2} = 66 \times 78 = 5148$


---

## Q4 · Application of Integrals · OK · PDF page 3

Let $f : \mathbb{R} \to \mathbb{R}$ be a twice differentiable function such that $f(x + y) = f(x)f(y)$ for all $x, y \in \mathbb{R}$. If $f'(0) = 4a$ and f satisfies $f''(x) - 3af'(x) - f(x) = 0$, $a > 0$, then the area of the region $R = \{(x, y) \mid 0 \le y \le f(ax), 0 \le x \le 2\}$ is:

- **(A)** $e^4 + 1$
- **(B)** $e^2 - 1$ ✅
- **(C)** $e^4 - 1$
- **(D)** $e^2 + 1$

**Answer:** B

**Solution:**

$f(x + y) = f(x)f(y)\ \forall x, y \in \mathbb{R}$ and $f'(0) = 4a\ (a > 0)$

$\Rightarrow$ Let $f(x) = b^{kx}$

$\because f'(x) = b^{kx}\ln b \cdot k$, $\because f'(0) = 4a$

$\Rightarrow k\ln b = 4a \Rightarrow b = e^{4a/k}$

$\Rightarrow f(x) = e^{4ax}$

$\therefore f'(x) = 4ae^{4ax}$ and $f''(x) = 16a^2e^{4ax}$

$\because f''(x) - 3af'(x) - f(x) = 0$

$\Rightarrow 16a^2 - 12a^2 - 1 = 0 \Rightarrow a = \pm\frac{1}{2}$; $\because a > 0$, $\therefore a = \frac{1}{2}$

$\therefore f(x) = e^{2x}$, $\therefore f\left(\frac{x}{2}\right) = e^{x}$

$\because 0 \le y \le f\left(\frac{x}{2}\right) \Rightarrow 0 \le y \le e^{x}$

<img src="images/jeemain-2025-01-22-s1-mat-q4/1.png" alt="region under y = e^x from x = 0 to x = 2 shaded">

Required Area $= \int_0^2 e^x\,dx = e^2 - 1$


---

## Q5 · Sequences and Series · OK · PDF page 4

If $\sum_{r=1}^{n} T_r = \frac{(2n-1)(2n+1)(2n+3)(2n+5)}{64}$, then $\lim_{n \to \infty} \sum_{r=1}^{n} \left(\frac{1}{T_r}\right)$ is equal to:

- **(A)** 0
- **(B)** $\frac{1}{3}$
- **(C)** 1
- **(D)** $\frac{2}{3}$ ✅

**Answer:** D

**Solution:**

$T_n = S_n - S_{n-1}$

$= \frac{(2n-1)(2n+1)(2n+3)(2n+5) - (2n-3)(2n-1)(2n+1)(2n+3)}{64}$

$T_n = \frac{(2n-1)(2n+1)(2n+3)}{8}$

$\frac{1}{T_n} = \frac{8}{(2n-1)(2n+1)(2n+3)}$

$\frac{1}{T_n} = 2\left(\frac{1}{(2n-1)(2n+1)} - \frac{1}{(2n+1)(2n+3)}\right)$

$S_n = 2\left(\frac{1}{1 \times 3} - \frac{1}{(2n+1)(2n+3)}\right)$

$\lim_{n \to \infty} S_n = \frac{2}{3}$


---

## Q6 · Conic Sections · OK · PDF page 4

Let the foci of a hyperbola be $(1, 14)$ and $(1, -12)$. If it passes through the point $(1, 6)$, then the length of its latus-rectum is:

- **(A)** $\frac{288}{5}$ ✅
- **(B)** $\frac{24}{5}$
- **(C)** $\frac{25}{6}$
- **(D)** $\frac{144}{5}$

**Answer:** A

**Solution:**

Let $P(1, 6)$

By $|PS - PS'| = 2a$

$\left|\sqrt{0 + 64} - \sqrt{0 + 324}\right| = 2a \Rightarrow |8 - 18| = 2a \Rightarrow a = 5$

and $SS' = 2ae$: $\sqrt{0 + 26^2} = 2ae \Rightarrow ae = \frac{26}{2} = 13 \Rightarrow e = \frac{13}{5}$

Now, $b^2 = a^2(e^2 - 1) = 25\left(\frac{169}{25} - 1\right) \Rightarrow b = 12$

Length of L.R. $= \frac{2b^2}{a} = \frac{2 \times 144}{5} = \frac{288}{5}$


---

## Q7 · Probability · OK · PDF page 5

A coin is tossed three times. Let X denote the number of times a tail follows a head. If $\mu$ and $\sigma^2$ denote the mean and variance of X, then the value of $64(\mu + \sigma^2)$ is:

- **(A)** 32
- **(B)** 51
- **(C)** 48 ✅
- **(D)** 64

**Answer:** C

**Solution:**

X = 0 with $P = \frac{1}{2}$: TTT, HHH, THH, TTH

X = 1 with $P = \frac{1}{2}$: HHT, HTH, THT, HTT

$\because \mu = \sum xP(x) = 0 \times \frac{1}{2} + 1 \times \frac{1}{2} = \frac{1}{2}$

$\because \sigma^2 = \sum x^2P(x) - \mu^2 = 0^2 \times \frac{1}{2} + 1^2 \times \frac{1}{2} - \frac{1}{4} = \frac{1}{4}$

$\therefore 64(\mu + \sigma^2) = 64\left(\frac{1}{2} + \frac{1}{4}\right) = 16 \times 3 = 48$


---

## Q8 · Straight Lines · NEEDS_REVIEW · PDF page 5

Let the triangle PQR be the image of the triangle with vertices $(1, 3)$, $(3, 1)$ and $(2, 4)$ in the line $x + 2y = 2$. If the centroid of $\Delta PQR$ is the point $(\alpha, \beta)$, then $15(\alpha - \beta)$ is equal to:

- **(A)** 21
- **(B)** 22 ✅
- **(C)** 24
- **(D)** 19

**Answer:** B

> ⚠️ Resonance's Ans. line says (3) 24, but its own solution (checked) gives 22, which is option (2). Recorded as (2); confirm against the NTA key.

**Solution:**

Centroid of the triangle whose vertices are $(1, 3)$, $(3, 1)$ and $(2, 4)$ is $\left(2, \frac{8}{3}\right)$.

Image of centroid $\left(2, \frac{8}{3}\right)$ in the line $x + 2y = 2$ is,

$\frac{\alpha - 2}{1} = \frac{\beta - \frac{8}{3}}{2} = -2\left(\frac{2 + \frac{16}{3} - 2}{1 + 4}\right)$

$\alpha - 2 = \frac{\beta - \frac{8}{3}}{2} = -\frac{2}{5}\left(\frac{16}{3}\right)$

$\alpha = -\frac{2}{15}$, $\beta = -\frac{24}{15}$

$\Rightarrow 15(\alpha - \beta) = 15\left(-\frac{2}{15} + \frac{24}{15}\right) = 22$


---

## Q9 · Three Dimensional Geometry · OK · PDF page 5

Let $L_1 : \frac{x-1}{2} = \frac{y-2}{3} = \frac{z-3}{4}$ and $L_2 : \frac{x-2}{3} = \frac{y-4}{4} = \frac{z-5}{5}$ be two lines. Then which of the following points lies on the line of the shortest distance between $L_1$ and $L_2$?

- **(A)** $\left(-\frac{5}{3}, -7, 1\right)$
- **(B)** $\left(2, 3, \frac{1}{3}\right)$
- **(C)** $\left(\frac{8}{3}, -1, \frac{1}{3}\right)$
- **(D)** $\left(\frac{14}{3}, -3, \frac{22}{3}\right)$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-01-22-s1-mat-q9/1.png" alt="lines L1 and L2 with common perpendicular PQ">

$\because P(2\lambda + 1, 3\lambda + 2, 4\lambda + 3)$ and $Q(3\mu + 2, 4\mu + 4, 5\mu + 5)$

$\because \overrightarrow{PQ} = (3\mu - 2\lambda + 1)\hat{i} + (4\mu - 3\lambda + 2)\hat{j} + (5\mu - 4\lambda + 2)\hat{k}$

$\because \overrightarrow{PQ} \cdot \vec{p} = 0 \Rightarrow 6\mu - 4\lambda + 2 + 12\mu - 9\lambda + 6 + 20\mu - 16\lambda + 8 = 0 \Rightarrow 38\mu - 29\lambda + 16 = 0$ ...(1)

$\because \overrightarrow{PQ} \cdot \vec{q} = 0 \Rightarrow 9\mu - 6\lambda + 3 + 16\mu - 12\lambda + 8 + 25\mu - 20\lambda + 10 = 0 \Rightarrow 50\mu - 38\lambda + 21 = 0$ ...(2)

on solving (1) and (2), we get $\mu = -\frac{1}{6}$ and $\lambda = \frac{1}{3}$

$\therefore P\left(\frac{5}{3}, 3, \frac{13}{3}\right)$ and $Q\left(\frac{3}{2}, \frac{10}{3}, \frac{25}{6}\right)$

$\therefore$ dr's of PQ : $\frac{5}{3} - \frac{3}{2}, 3 - \frac{10}{3}, \frac{13}{3} - \frac{25}{6}$ : $\frac{1}{6}, -\frac{1}{3}, \frac{1}{6}$ : $1, -2, 1$

$\therefore$ Equation of line of shortest distance is $\frac{x - \frac{5}{3}}{1} = \frac{y - 3}{-2} = \frac{z - \frac{13}{3}}{1} = r$

$\therefore R\left(r + \frac{5}{3}, -2r + 3, r + \frac{13}{3}\right)$; for $r = 3$, it will be option (4)


---

## Q10 · Differential Equations · OK · PDF page 6

Let $x = x(y)$ be the solution of the differential equation $y^2\,dx + \left(x - \frac{1}{y}\right)dy = 0$. If $x(1) = 1$, then $x\left(\frac{1}{2}\right)$ is:

- **(A)** $3 - e$ ✅
- **(B)** $\frac{1}{2} + e$
- **(C)** $3 + e$
- **(D)** $\frac{3}{2} + e$

**Answer:** A

**Solution:**

$\frac{dx}{dy} = \frac{-x}{y^2} + \frac{1}{y^3}$

$\frac{dx}{dy} + \frac{x}{y^2} = \frac{1}{y^3}$

I.F. $= e^{\int \frac{1}{y^2}dy} = e^{-\frac{1}{y}}$

Now solution of differential equation

$x e^{-\frac{1}{y}} = \int e^{-\frac{1}{y}} \cdot \frac{1}{y^3}\,dy + C$

Put $-\frac{1}{y} = t$, $\frac{1}{y^2}dy = dt$

$x e^{-\frac{1}{y}} = -\int e^t \cdot t\,dt + C = -[te^t - e^t] + C = e^t(1 - t) + C$

$x e^{-\frac{1}{y}} = e^{-\frac{1}{y}}\left(1 + \frac{1}{y}\right) + C$

Now when $y = 1 \Rightarrow x = 1$: $1 \cdot e^{-1} = e^{-1}(1 + 1) + C \Rightarrow C = -\frac{1}{e}$

Now $x e^{-\frac{1}{y}} = e^{-\frac{1}{y}}\left(1 + \frac{1}{y}\right) - \frac{1}{e}$

Put $y = \frac{1}{2}$, we get $x \cdot e^{-2} = e^{-2}(1 + 2) - e^{-1}$

$x = 3 - e$


---

## Q11 · Relations and Functions · OK · PDF page 7

The number of non-empty equivalence relations on the set $\{1, 2, 3\}$ is:

- **(A)** 4
- **(B)** 6
- **(C)** 5 ✅
- **(D)** 7

**Answer:** C

**Solution:**

For equivalence relation, relation should be Reflexive, symmetric and transitive:

$R_1 = \{(1, 1), (2, 2), (3, 3)\}$

$R_2 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)\}$

$R_3 = \{(1, 1), (2, 2), (3, 3), (2, 3), (3, 2)\}$

$R_4 = \{(1, 1), (2, 2), (3, 3), (1, 3), (3, 1)\}$

$R_5 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 1), (2, 3), (3, 2), (1, 3), (3, 1)\}$


---

## Q12 · Permutations and Combinations · OK · PDF page 8

Let $A = \{1, 2, 3, \ldots, 10\}$ and $B = \left\{\frac{m}{n} : m, n \in A, m \lt n \text{ and } \gcd(m, n) = 1\right\}$. Then $n(B)$ is equal to:

- **(A)** 31 ✅
- **(B)** 37
- **(C)** 29
- **(D)** 36

**Answer:** A

**Solution:**

Number of elements in set B, corresponding to,

m = 1: n = 2 to 10, 9; m = 2: n = 3, 5, 7, 9, 4; m = 3: n = 4, 5, 7, 8, 10, 5; m = 4: n = 5, 7, 9, 3; m = 5: n = 6, 7, 8, 9, 4;

m = 6: n = 7, 1; m = 7: n = 8, 9, 10, 3; m = 8: n = 9, 1; m = 9: n = 10, 1

$\therefore$ Total number $= 9 + 4 + 5 + 3 + 4 + 1 + 3 + 1 + 1 = 31$


---

## Q13 · Application of Integrals · OK · PDF page 8

The area of the region, inside the circle $(x - 2\sqrt{3})^2 + y^2 = 12$ and outside the parabola $y^2 = 2\sqrt{3}x$ is:

- **(A)** $3\pi - 8$
- **(B)** $6\pi - 16$ ✅
- **(C)** $6\pi - 8$
- **(D)** $3\pi + 8$

**Answer:** B

**Solution:**

<img src="images/jeemain-2025-01-22-s1-mat-q13/1.png" alt="circle centred at (2√3, 0) and parabola meeting at (2√3, ±2√3), region between them shaded">

Required area $= 2\left[\frac{1}{4}(12\pi) - \int_0^{2\sqrt{3}} \sqrt{2\sqrt{3}x}\,dx\right] = 2\left[3\pi - \sqrt{2\sqrt{3}}\left[\frac{x^{3/2}}{3/2}\right]_0^{2\sqrt{3}}\right] = 2\left[3\pi - \sqrt{2\sqrt{3}} \times \frac{2}{3}(2\sqrt{3})^{3/2}\right]$

$= 2\left[3\pi - \frac{2}{3} \times 12\right] = 2[3\pi - 8]$


---

## Q14 · Complex Numbers and Quadratic Equations · OK · PDF page 8

The product of all solutions of the equation $e^{5(\log_e x)^2 + 3} = x^8$, $x > 0$, is:

- **(A)** e
- **(B)** $e^{8/5}$ ✅
- **(C)** $e^2$
- **(D)** $e^{6/5}$

**Answer:** B

**Solution:**

$e^{5(\ln x)^2 + 3} = x^8$

$5(\ln x)^2 + 3 = 8\ln x$

$\Rightarrow \ln x = t \Rightarrow 5t^2 - 8t + 3 = 0 \Rightarrow (t - 1)(5t - 3) = 0 \Rightarrow t = \frac{3}{5}, 1$

$\ln x = \frac{3}{5}$; $\ln x = 1$

$x = e^{3/5}$; $x = e^{1}$

Product $= e^{3/5} \cdot e^{1} = e^{8/5}$


---

## Q15 · Inverse Trigonometric Functions · OK · PDF page 9

Using the principal values of the inverse trigonometric functions, the sum of the maximum and the minimum values of $16((\sec^{-1}x)^2 + (\text{cosec}^{-1}x)^2)$ is:

- **(A)** $31\pi^2$
- **(B)** $24\pi^2$
- **(C)** $22\pi^2$ ✅
- **(D)** $18\pi^2$

**Answer:** C

**Solution:**

Let $f(x) = (\sec^{-1}x)^2 + (\text{cosec}^{-1}x)^2$

$= (\sec^{-1}x)^2 + \left(\frac{\pi}{2} - \sec^{-1}x\right)^2$; let $\sec^{-1}x = t$

$= t^2 + \frac{\pi^2}{4} + t^2 - \pi t = 2t^2 - \pi t + \frac{\pi^2}{4}$; $t \in [0, \pi] - \left\{\frac{\pi}{2}\right\}$

$= 2\left(t^2 - \frac{\pi}{2}t\right) + \frac{\pi^2}{4} = 2\left(\left(t - \frac{\pi}{4}\right)^2 - \frac{\pi^2}{16}\right) + \frac{\pi^2}{4} = 2\left(t - \frac{\pi}{4}\right)^2 + \frac{\pi^2}{8}$

$\therefore f_{min} = \frac{\pi^2}{8}$

$f_{max} = 2\left(\frac{9\pi^2}{16}\right) + \frac{\pi^2}{8} = \frac{10\pi^2}{8}$

$\therefore f_{min} + f_{max} = \frac{11\pi^2}{8}$

$\therefore 16(f_{min} + f_{max}) = 22\pi^2$


---

## Q16 · Integrals · OK · PDF page 10

Let for $f(x) = 7\tan^8 x + 7\tan^6 x - 3\tan^4 x - 3\tan^2 x$, $I_1 = \int_0^{\pi/4} f(x)\,dx$ and $I_2 = \int_0^{\pi/4} x f(x)\,dx$. Then $7I_1 + 12I_2$ is equal to:

- **(A)** $2\pi$
- **(B)** 1 ✅
- **(C)** $\pi$
- **(D)** 2

**Answer:** B

**Solution:**

$f(x) = (7\tan^6 x - 3\tan^2 x)\sec^2 x$

$\therefore I_1 = \int_0^{\pi/4} f(x)\,dx = \int_0^1 (7t^6 - 3t^2)\,dt = (t^7 - t^3)_0^1 = 0$

Now $I_2 = \int_0^{\pi/4} x f(x)\,dx = \int_0^1 \underset{\text{II}}{(7t^6 - 3t^2)}\,\underset{\text{I}}{\tan^{-1}t}\,dt$

$= \left(\tan^{-1}t \cdot (t^7 - t^3)\right)_0^1 - \int_0^1 (t^7 - t^3)\frac{1}{1 + t^2}\,dt$

$= \int_0^1 \frac{t^3(1 - t^4)}{1 + t^2}\,dt = \int_0^1 t^3(1 - t^2)\,dt = \frac{1}{4} - \frac{1}{6} = \frac{1}{12}$

Now, $7I_1 + 12I_2 = 1$


---

## Q17 · Conic Sections · OK · PDF page 10

A circle C of radius 2 lies in the second quadrant and touches both the coordinate axes. Let r be the radius of a circle that has centre at the point $(2, 5)$ and intersects the circle C at exactly two points. If the set of all possible values of r is the interval $(\alpha, \beta)$, then $3\beta - 2\alpha$ is equal to:

- **(A)** 12
- **(B)** 15 ✅
- **(C)** 14
- **(D)** 10

**Answer:** B

**Solution:**

<img src="images/jeemain-2025-01-22-s1-mat-q17/1.png" alt="circle C of radius 2 touching both axes in the second quadrant">

centre of circle is $(-2, 2)$

$\therefore C : (x + 2)^2 + (y - 2)^2 = 2^2$ ...(i)

$(x - 2)^2 + (y - 5)^2 = r^2$ ...(ii)

$\because$ (i) and (ii) intersects each other at two points

$\therefore |r_1 - r_2| \lt C_1C_2 \lt r_1 + r_2$

$|r - 2| \lt \sqrt{16 + 9} \lt 2 + r$

$|r - 2| \lt 5 \lt r + 2$

$\Rightarrow |r - 2| \lt 5$ and $r > 3$

$-5 \lt r - 2 \lt 5 \Rightarrow -3 \lt r \lt 7$ and $r > 3$

$\Rightarrow r \in (3, 7)$

$\therefore \alpha = 3, \beta = 7$

$\therefore 3\beta - 2\alpha = 21 - 6 = 15$


---

## Q18 · Differential Equations · OK · PDF page 11

Let $f(x)$ be a real differentiable function such that $f(0) = 1$ and $f(x + y) = f(x)f'(y) + f'(x)f(y)$ for all $x, y \in \mathbb{R}$. Then $\sum_{n=1}^{100} \log_e f(n)$ is equal to:

- **(A)** 2406
- **(B)** 5220
- **(C)** 2525 ✅
- **(D)** 2384

**Answer:** C

**Solution:**

Put $x = y = 0$: $f(0) = 2f'(0)$ as $f(0) = 1$, $f'(0) = \frac{1}{2}$

Now, put $y = 0$ in given equation

$f(x) = f(x) \cdot f'(0) + f(0) \cdot f'(x)$

$f(x) = \frac{1}{2}f(x) + f'(x)$

$f'(x) = \frac{1}{2}f(x)$

$\frac{dy}{dx} = \frac{y}{2} \Rightarrow \int \frac{dy}{y} = \int \frac{dx}{2} \Rightarrow \ln y = \frac{x}{2} + C$

$f(0) = 1 \Rightarrow 0 = 0 + C \Rightarrow C = 0$

$y = e^{x/2}$, $\ln y = \frac{x}{2}$

Now, $\sum_{n=1}^{100} \ln f(n) = \frac{1}{2} + \frac{2}{2} + \frac{3}{2} + \ldots + \frac{100}{2} = \frac{1}{2}\left[\frac{100 \times 101}{2}\right] = 2525$


---

## Q19 · Complex Numbers and Quadratic Equations · OK · PDF page 11

Let $z_1$, $z_2$ and $z_3$ be three complex numbers on the circle $|z| = 1$ with $\arg(z_1) = \frac{-\pi}{4}$, $\arg(z_2) = 0$ and $\arg(z_3) = \frac{\pi}{4}$. If $|z_1\bar{z}_2 + z_2\bar{z}_3 + z_3\bar{z}_1|^2 = \alpha + \beta\sqrt{2}$, $\alpha, \beta \in \mathbb{Z}$, then the value of $\alpha^2 + \beta^2$ is:

- **(A)** 31
- **(B)** 24
- **(C)** 41
- **(D)** 29 ✅

**Answer:** D

**Solution:**

$z_1 = \cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right) = \frac{1 - i}{\sqrt{2}}$

$z_2 = \cos 0 + i\sin 0 = 1$

$z_3 = \cos\frac{\pi}{4} + i\sin\frac{\pi}{4} = \frac{1 + i}{\sqrt{2}}$

Now, $|z_1\bar{z}_2 + z_2\bar{z}_3 + z_3\bar{z}_1|^2 = \left|\frac{1 - i}{\sqrt{2}} + \frac{1 - i}{\sqrt{2}} + \left(\frac{1 + i}{\sqrt{2}}\right)^2\right|^2$

$= \left|\sqrt{2} - \sqrt{2}i + \frac{1}{2}(2i)\right|^2 = \left|\sqrt{2} + i(1 - \sqrt{2})\right|^2$

$= 2 + (1 - \sqrt{2})^2 = 2 + 1 + 2 - 2\sqrt{2} = 5 - 2\sqrt{2} = \alpha + \beta\sqrt{2}$

Now $\alpha = 5$ and $\beta = -2$

So $\alpha^2 + \beta^2 = 25 + 4 = 29$


---

## Q20 · Sequences and Series · OK · PDF page 12

Let $a_1, a_2, a_3, \ldots$ be a G.P. of increasing positive terms. If $a_1a_5 = 28$ and $a_2 + a_4 = 29$, then $a_6$ is equal to:

- **(A)** 812
- **(B)** 526
- **(C)** 784 ✅
- **(D)** 628

**Answer:** C

**Solution:**

Let $a_1 \cdot a_5 = 28$, $a_1 \cdot a_1r^4 = 28$, $a_1^2r^4 = 28$ ...(1)

also $a_2 + a_4 = 29$, $a_1r + a_1r^3 = 29$, $a_1^2(r + r^3)^2 = 29^2$

$\frac{28}{r^4}(r + r^3)^2 = 29^2$

$28(1 + r^2)^2 = 841r^2$

$28 + 28r^4 + 56r^2 = 841r^2$

$28r^4 - 785r^2 + 28 = 0$

$r^2 = \frac{784}{28}, \frac{1}{28}$

$r^2 = 28$ or $\frac{1}{28}$

Now from (1), $a_1^2 = \frac{28}{28^2} = \frac{1}{28}$

Now $a_6 = a_1r^5 = \frac{1}{\sqrt{28}} \times 28^2 \cdot \sqrt{28} = 28^2 = 784$


---

## Q21 · Binomial Theorem · OK · PDF page 13

If $\sum_{r=0}^{5} \frac{{}^{11}C_{2r+1}}{2r + 2} = \frac{m}{n}$, $\gcd(m, n) = 1$, then $m - n$ is equal to \_\_\_\_\_\_.


**Answer:** 2035 (± 0)

**Solution:**

$\frac{1}{12}\sum_{r=0}^{5} \frac{12}{2r + 2}\,{}^{11}C_{2r+1} = \frac{1}{12}\sum_{r=0}^{5} {}^{12}C_{2r+2} = \frac{1}{12}\left[{}^{12}C_2 + {}^{12}C_4 + {}^{12}C_6 + {}^{12}C_8 + {}^{12}C_{10} + {}^{12}C_{12}\right]$

$= \frac{1}{12}\left[2^{12-1} - 1\right] = \frac{2047}{12} \Rightarrow m - n = 2047 - 12 = 2035$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 13

Let $L_1 : \frac{x-1}{3} = \frac{y-1}{-1} = \frac{z+1}{0}$ and $L_2 : \frac{x-2}{2} = \frac{y}{0} = \frac{z+4}{\alpha}$, $\alpha \in \mathbb{R}$, be two lines, which intersect at the point B. If P is the foot of perpendicular from the point $A(1, 1, -1)$ on $L_2$, then the value of $26\alpha(PB)^2$ is \_\_\_\_\_\_.


**Answer:** 216 (± 0)

**Solution:**

$\because L_1$ and $L_2$ intersect

$\Rightarrow \begin{vmatrix} 1-2 & 1-0 & -1-(-4) \\ 3 & -1 & 0 \\ 2 & 0 & \alpha \end{vmatrix} = 0 \Rightarrow \begin{vmatrix} -1 & 1 & 3 \\ 3 & -1 & 0 \\ 2 & 0 & \alpha \end{vmatrix} = 0$

$\Rightarrow -1(-\alpha) - 1(3\alpha) + 3(2) = 0 \Rightarrow \alpha - 3\alpha + 6 = 0 \Rightarrow 2\alpha = 6 \Rightarrow \alpha = 3$

$\therefore L_2 : \frac{x-2}{2} = \frac{y}{0} = \frac{z+4}{3} = \lambda$

<img src="images/jeemain-2025-01-22-s1-mat-q22/1.png" alt="foot of perpendicular P(2λ + 2, 0, 3λ − 4) from A(1, 1, −1) on L2, direction d = 2i + 3k">

$\because \overrightarrow{AP} : (2\lambda + 1)\hat{i} - \hat{j} + (3\lambda - 3)\hat{k}$

$\because \overrightarrow{AP} \cdot \vec{d} = 0 \Rightarrow 4\lambda + 2 + 9\lambda - 9 = 0 \Rightarrow 13\lambda = 7 \Rightarrow \lambda = \frac{7}{13}$

$\therefore P\left(\frac{40}{13}, 0, \frac{-31}{13}\right)$

For B : $P(2\lambda + 2, 0, 3\lambda - 4)$ lie on $L_1$: $\frac{2\lambda + 1}{3} = \frac{-1}{-1} = \frac{3\lambda - 3}{0}$ $\therefore \lambda = 1$

$\therefore B(4, 0, -1)$

$\therefore (PB)^2 = \left(\frac{40}{13} - 4\right)^2 + (0)^2 + \left(\frac{-31}{13} + 1\right)^2 = \frac{144}{169} + 0 + \frac{324}{169} = \frac{468}{169}$

$\therefore 26\alpha(PB)^2 = 26 \times 3 \times \left(\frac{468}{13 \times 13}\right) = 2 \times 3 \times 36 = 6^3 = 216$


---

## Q23 · Application of Integrals · OK · PDF page 14

Let the function $f(x) = \begin{cases} -3ax^2 - 2, & x \lt 1 \\ a^2 + bx, & x \ge 1 \end{cases}$ be differentiable for $x \in \mathbb{R}$, where $a > 1$, $b \in \mathbb{R}$. If the area of the region enclosed by $y = f(x)$ and the line $y = -20$ is $\alpha + \beta\sqrt{3}$, $\alpha, \beta \in \mathbb{Z}$, then the value of $\alpha + \beta$ is \_\_\_\_\_\_.


**Answer:** 34 (± 0)

**Solution:**

$\because f(1^+) = f(1^-)$: $a^2 + b = -3a - 2$, $a^2 + 3a + 2 + b = 0$ ...(i)

$\because f'(x) = \begin{cases} -6ax; & x \lt 1 \\ b; & x > 1 \end{cases}$

$\because f'(1^+) = f'(1^-) \Rightarrow b = -6a$ ...(ii)

Put in (i): $a^2 + 3a + 2 - 6a = 0 \Rightarrow a^2 - 3a + 2 = 0 \Rightarrow a = 1; a = 2$

$\because a > 1$, $\therefore a = 2$, $\therefore b = -12$

$\therefore f(x) = \begin{cases} -6x^2 - 2; & x \lt 1 \\ 4 - 12x; & x \ge 1 \end{cases}$

$4 - 12x = -20 \Rightarrow x = 2$

$-6x^2 - 2 = -20 \Rightarrow -6x^2 = -18 \Rightarrow x^2 = 3 \Rightarrow x = -\sqrt{3}$

<img src="images/jeemain-2025-01-22-s1-mat-q23/1.png" alt="graph of y = f(x) above the line y = −20 from x = −√3 to x = 2">

$\therefore$ required area $= 20(1 + \sqrt{3}) - \int_{-\sqrt{3}}^{1} (6x^2 + 2)\,dx + \frac{1}{2} \times 12 \times 1$

$= 20 + 20\sqrt{3} - 2(1 + 3\sqrt{3}) - 2(1 + \sqrt{3}) + 6$

$= 20 + 20\sqrt{3} - 2 - 6\sqrt{3} - 2 - 2\sqrt{3} + 6 = 22 + 12\sqrt{3}$

$\therefore \alpha + \beta = 22 + 12 = 34$


---

## Q24 · Vector Algebra · OK · PDF page 15

Let $\vec{c}$ be the projection vector of $\vec{b} = \lambda\hat{i} + 4\hat{k}$, $\lambda > 0$, on the vector $\vec{a} = \hat{i} + 2\hat{j} + 2\hat{k}$. If $|\vec{a} + \vec{c}| = 7$, then the area of the parallelogram formed by the vectors $\vec{b}$ and $\vec{c}$ is \_\_\_\_\_\_.


**Answer:** 16 (± 0)

**Solution:**

$\because \vec{c} = (\vec{b} \cdot \hat{a})\hat{a} = \frac{(\lambda + 8)}{3}\frac{\vec{a}}{3} = \frac{(\lambda + 8)\vec{a}}{9}$

$\because |\vec{a} + \vec{c}| = 7 \Rightarrow |\vec{a}|^2 + |\vec{c}|^2 + 2(\vec{a} \cdot \vec{c}) = 49$

$9 + \frac{(\lambda + 8)^2}{9} + 2(\lambda + 8) = 49$

$81 + (\lambda + 8)^2 + 18(\lambda + 8) = 9 \times 49$

$(\lambda + 8)^2 + 18(\lambda + 8) = 9 \times 40$

$t^2 + 18t - 360 = 0 \Rightarrow t^2 + 30t - 12t - 360 = 0 \Rightarrow t(t + 30) - 12(t + 30) = 0 \Rightarrow t = 12; t = -30$

$\lambda + 8 = 12$; $\lambda + 8 = -30$; $\lambda = 4$ as $\lambda > 0$

$\therefore \vec{b} = 4\hat{i} + 4\hat{k}$ and $\vec{c} = \frac{4}{3}(\hat{i} + 2\hat{j} + 2\hat{k})$

$\Rightarrow |\vec{b}| = 4\sqrt{2}$ and $|\vec{c}| = 4$ and $\vec{b} \cdot \vec{c} = \frac{16}{3}(1 + 2) = 16$

$\because |\vec{b} \times \vec{c}|^2 = |\vec{b}|^2|\vec{c}|^2 - (\vec{b} \cdot \vec{c})^2 = (16 \times 2) \times 16 - 16^2 = 16^2 \times 1$

$\therefore |\vec{b} \times \vec{c}| = 16$

$\therefore$ Required Area = 16.


---

## Q25 · Determinants · OK · PDF page 16

Let A be a square matrix of order 3 such that $\det(A) = -2$ and $\det(3\,\text{adj}(-6\,\text{adj}(3A))) = 2^{m+n} \cdot 3^{mn}$, $m > n$. Then $4m + 2n$ is equal to \_\_\_\_\_\_.


**Answer:** 34 (± 0)

**Solution:**

$|3\,\text{adj}(-6(\text{adj}(3A)))|$

$= 3^3|\text{adj}(-6(\text{adj}(3A)))|$

$= 3^3|-6\,\text{adj}(3A)|^2$

$= 3^3 \times ((-6)^3)^2|\text{adj}(3A)|^2$

$= 3^9 \times 2^6|3A|^4$

$= 3^9 \times 2^6 \times 3^{12}|A|^4$

$= 3^{21} \times 2^6 \times 2^4 = 3^{21} \times 2^{10} = 2^{7+3} \cdot 3^{7 \times 3}$

$\therefore m = 7$ and $n = 3$

$\therefore 4m + 2n = 28 + 6 = 34$
