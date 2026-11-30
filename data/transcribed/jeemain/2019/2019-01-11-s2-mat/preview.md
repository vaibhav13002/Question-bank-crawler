# 11 Jan 2019 Shift 2 · Maths

30 questions, 3 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2019/2019-01-11-s2/careerpoint_que_1733380766.pdf`


---

## Q1 · Differential Equations · OK · PDF page 24

The solution of the differential equation, $\frac{dy}{dx} = (x - y)^2$, when $y(1) = 1$, is :

- **(A)** $-\log_e\left|\frac{1 + x - y}{1 - x + y}\right| = x + y - 2$
- **(B)** $\log_e\left|\frac{2 - x}{2 - y}\right| = x - y$
- **(C)** $\log_e\left|\frac{2 - y}{2 - x}\right| = 2(y - 1)$
- **(D)** $-\log_e\left|\frac{1 - x + y}{1 + x - y}\right| = 2(x - 1)$ ✅

**Answer:** D

**Solution:**

$\frac{dy}{dx} = (x - y)^2$ $\ldots$(1)

Put $x - y = v$

$\Rightarrow 1 - \frac{dy}{dx} = \frac{dv}{dx}$

$\Rightarrow \frac{dy}{dx} = 1 - \frac{dv}{dx}$

Now from (1)

$\Rightarrow 1 - \frac{dv}{dx} = v^2$

$\frac{dv}{dx} = 1 - v^2$

$\Rightarrow \frac{dv}{1 - v^2} = dx$

$\displaystyle\int \frac{dv}{1 - v^2} = \int dx$

$\frac{1}{2 \times 1}\log\left|\frac{1 + v}{1 - v}\right| = x + c$

$\because x - y = v$

$\frac{1}{2}\log\left|\frac{1 + x - y}{1 - x + y}\right| = x + c$ $\ldots$(i)

$y(1) = 1$

at $x = 1, y = 1$

$\frac{1}{2}\log\left|\frac{1}{1}\right| = 1 + C$

$C = -1$

From (i)

$\frac{1}{2}\log\left|\frac{1 + x - y}{1 - x + y}\right| = x - 1$

$\log\left|\frac{1 + x - y}{1 - x + y}\right| = 2(x - 1)$

$\Rightarrow -\log\left|\frac{1 - x + y}{1 + x - y}\right| = 2(x - 1)$


---

## Q2 · Continuity and Differentiability · OK · PDF page 25

Let K be the set of all real values of x where the function $f(x) = \sin|x| - |x| + 2(x - \pi)\cos|x|$ is not differentiable. Then the set K is equal to :

- **(A)** $\{0, \pi\}$
- **(B)** $\phi$ (an empty set) ✅
- **(C)** $\{\pi\}$
- **(D)** $\{0\}$

**Answer:** B

**Solution:**

$f(x) = \sin|x| - |x| + 2(x - \pi)\cos x$

$\because \sin|x| - |x|$ is differentiable function at $x = 0$

$\therefore k = \phi$


---

## Q3 · Permutations and Combinations · OK · PDF page 25

The number of functions f from $\{1, 2, 3, \ldots, 20\}$ onto $\{1, 2, 3, \ldots, 20\}$ such that f(k) is a multiple of 3, whenever k is a multiple of 4, is :

- **(A)** $6^5 \times (15)!$
- **(B)** $5^6 \times 15$
- **(C)** $(15)! \times 6!$ ✅
- **(D)** $5! \times 6!$

**Answer:** C

**Solution:**

$k = \{4, 8, 12, 16, 20\}$

f(k) can take value from set $\{3, 6, 9, 12, 15, 18\}$; this can be done in ${}^6C_5 \times 5! = 6!$ ways; for the remaining elements $15!$

So total number of onto functions $= 6! \times 15!$


---

## Q4 · Sequences and Series · OK · PDF page 25

If $19^{th}$ term of a non-zero A.P. is zero, then its ($49^{th}$ term) : ($29^{th}$ term) is :

- **(A)** 2 : 1
- **(B)** 4 : 1
- **(C)** 1 : 3
- **(D)** 3 : 1 ✅

**Answer:** D

**Solution:**

If $a_{19} = 0$

$a + 18d = 0$

Then $\frac{a_{49}}{a_{29}} = \frac{a + 48d}{a + 28d}$

$= \frac{a + 18d + 30d}{a + 18d + 10d}$

$= \frac{0 + 30d}{0 + 10d} = 3 : 1$


---

## Q5 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let z be a complex number such that $|z| + z = 3 + i$ (where $i = \sqrt{-1}$). Then $|z|$ is equal to

- **(A)** $\frac{\sqrt{34}}{3}$
- **(B)** $\frac{5}{3}$ ✅
- **(C)** $\frac{5}{4}$
- **(D)** $\frac{\sqrt{41}}{4}$

**Answer:** B

**Solution:**

$|z| + z = 3 + i$

Let $z = x + iy$

$\Rightarrow \sqrt{x^2 + y^2} + x + iy = 3 + i$

$\Rightarrow (x + \sqrt{x^2 + y^2}) + iy = 3 + i$

$y = 1$, $x + \sqrt{x^2 + y^2} = 3$

$x + \sqrt{1 + x^2} = 3$

$1 + x^2 = 9 + x^2 - 6x$

$6x = 8$

$x = \frac{4}{3}$

$|z| = \sqrt{x^2 + y^2} = \sqrt{\frac{16}{9} + 1} = \sqrt{\frac{25}{9}} = \frac{5}{3}$


---

## Q6 · Sequences and Series · OK · PDF page 26

Let $\alpha$ and $\beta$ be the roots of the quadratic equation $x^2\sin\theta - x(\sin\theta\cos\theta + 1) + \cos\theta = 0$ ($0 \lt \theta \lt 45^\circ$), and $\alpha \lt \beta$. Then $\displaystyle\sum_{n=0}^{\infty}\left(\alpha^n + \frac{(-1)^n}{\beta^n}\right)$ is equal to :

- **(A)** $\frac{1}{1 + \cos\theta} + \frac{1}{1 - \sin\theta}$
- **(B)** $\frac{1}{1 - \cos\theta} + \frac{1}{1 + \sin\theta}$ ✅
- **(C)** $\frac{1}{1 - \cos\theta} - \frac{1}{1 + \sin\theta}$
- **(D)** $\frac{1}{1 + \cos\theta} - \frac{1}{1 - \sin\theta}$

**Answer:** B

**Solution:**

$D = (1 + \sin\theta\cos\theta)^2 - 4\sin\theta\cos\theta = (1 - \sin\theta\cos\theta)^2$

roots are $\beta = \csc\theta$ and $\alpha = \cos\theta$

$\Rightarrow \displaystyle\sum_{n=0}^{\infty}\left\{\alpha^n + \left(-\frac{1}{\beta}\right)^n\right\} = \sum_{n=0}^{\infty}(\cos\theta)^n + \sum_{n=0}^{\infty}(-\sin\theta)^n$

$= \frac{1}{1 - \cos\theta} + \frac{1}{1 + \sin\theta}$


---

## Q7 · Determinants · OK · PDF page 26

If $\begin{vmatrix} a - b - c & 2a & 2a \\ 2b & b - c - a & 2b \\ 2c & 2c & c - a - b \end{vmatrix} = (a + b + c)(x + a + b + c)^2$, $x \neq 0$ and $a + b + c \neq 0$, then x is equal to :

- **(A)** $-2(a + b + c)$ ✅
- **(B)** $2(a + b + c)$
- **(C)** $abc$
- **(D)** $-(a + b + c)$

**Answer:** A

**Solution:**

$R_1 \to R_1 + R_2 + R_3$

$D = \begin{vmatrix} a + b + c & a + b + c & a + b + c \\ 2b & b - c - a & 2b \\ 2c & 2c & c - b - a \end{vmatrix}$

$D = (a + b + c)\begin{vmatrix} 1 & 1 & 1 \\ 2b & b - c - a & 2b \\ 2c & 2c & c - b - a \end{vmatrix}$

$C_2 \to C_2 - C_1$; $C_3 \to C_3 - C_1$

$D = (a + b + c)\begin{vmatrix} 1 & 0 & 0 \\ 2b & -a - b - c & 0 \\ 2c & 0 & -a - b - c \end{vmatrix}$

$D = (a + b + c)(a + b + c)^2 = (a + b + c)^3$

Now, $(a + b + c)(x + a + b + c)^2 = (a + b + c)^3$

$(x + a + b + c)^2 = (a + b + c)^2$

When $(x + a + b + c) = -(a + b + c)$

$\Rightarrow x = -2(a + b + c)$


---

## Q8 · Limits and Derivatives · OK · PDF page 27

$\displaystyle\lim_{x \to 0}\frac{x\cot(4x)}{\sin^2 x\cot^2(2x)}$ is equal to :

- **(A)** 0
- **(B)** 4
- **(C)** 1 ✅
- **(D)** 2

**Answer:** C

**Solution:**

$\displaystyle\lim_{x \to 0}\frac{x\cot(4x)}{\sin^2 x\cot^2(2x)}$

$= \displaystyle\lim_{x \to 0}\frac{x\tan^2 2x}{\tan 4x \cdot \sin^2 x}$

$= \displaystyle\lim_{x \to 0}\frac{x\left(\frac{\tan^2 2x}{4x^2}\right)\cdot 4x^2}{\left(\frac{\tan 4x}{4x}\right)4x\left(\frac{\sin^2 x}{x^2}\right)x^2} = 1$


---

## Q9 · Binomial Theorem · OK · PDF page 27

Let $(x + 10)^{50} + (x - 10)^{50} = a_0 + a_1 x + a_2 x^2 + \ldots + a_{50}x^{50}$, for all $x \in R$; then $\frac{a_2}{a_0}$ is equal to

- **(A)** 12.25 ✅
- **(B)** 12.75
- **(C)** 12.00
- **(D)** 12.50

**Answer:** A

**Solution:**

$(10 + x)^{50} + (10 - x)^{50}$

$\Rightarrow a_2 = 2 \cdot {}^{50}C_2\,10^{48}$

and $a_0 = 2 \cdot 10^{50}$

$\frac{a_2}{a_0} = \frac{{}^{50}C_2}{10} = 12.25$


---

## Q10 · Application of Integrals · OK · PDF page 28

The area (in sq. units) in the first quadrant bounded by the parabola, $y = x^2 + 1$, the tangent to it at the point (2, 5) and the coordinate axes is :

- **(A)** $\frac{8}{3}$
- **(B)** $\frac{14}{3}$
- **(C)** $\frac{187}{24}$
- **(D)** $\frac{37}{24}$ ✅

**Answer:** D

**Solution:**

tangent

$y - 5 = 4(x - 2)$

$y = 4x - 3$

<img src="images/jeemain-2019-01-11-s2-mat-q10/1.png" alt="parabola y = x squared + 1 with its vertex on the y-axis and the tangent line y = 4x - 3 touching it at the point above x = 2 (dotted vertical line down to x = 2); the tangent crosses the x-axis at 3/4; the region between the parabola, the tangent and the y-axis, from x = 0 to x = 2, is shaded">

$\text{Area} = \displaystyle\int_0^2 (x^2 + 1)\,dx - \frac{1}{2} \times 5 \times \left(2 - \frac{3}{4}\right)$

$= \left(\frac{x^3}{3} + x\right)_0^2 - \frac{25}{8}$

$= \frac{8}{3} + 2 - \frac{25}{8}$

$= \frac{14}{3} - \frac{25}{8} = \frac{37}{24}$


---

## Q11 · Three Dimensional Geometry · OK · PDF page 28

Two lines $\frac{x - 3}{1} = \frac{y + 1}{3} = \frac{z - 6}{-1}$ and $\frac{x + 5}{7} = \frac{y - 2}{-6} = \frac{z - 3}{4}$ intersect at the point R. The reflection of R in the xy-plane has coordinates :

- **(A)** $(2, 4, 7)$
- **(B)** $(2, -4, -7)$ ✅
- **(C)** $(2, -4, 7)$
- **(D)** $(-2, 4, 7)$

**Answer:** B

**Solution:**

Point on $L_1(\lambda + 3, 3\lambda - 1, -\lambda + 6)$

Point on $L_2(7\mu - 5, -6\mu + 2, 4\mu + 3)$

$\lambda + 3 = 7\mu - 5$ $\ldots$(1)

$3\lambda - 1 = -6\mu + 2$ $\ldots$(2)

By (1) and (2)

$\lambda = -1, \mu = 1$

$R(2, -4, 7)$

Reflection is $(2, -4, -7)$


---

## Q12 · Determinants · OK · PDF page 29

Let A and B be two invertible matrices of order $3 \times 3$. If $\det(ABA^T) = 8$ and $\det(AB^{-1}) = 8$, then $\det(BA^{-1}B^T)$ is equal to :

- **(A)** $\frac{1}{4}$
- **(B)** 16
- **(C)** $\frac{1}{16}$ ✅
- **(D)** 1

**Answer:** C

**Solution:**

$|A||B||A^T| = 8$

$|A|^2|B| = 8$ $\ldots$(i)

$|A||B^{-1}| = 8$

$|A| = 8|B|$ $\ldots$(ii)

From (i) &amp; (ii)

$64|B|^2|B| = 8$

$|B|^3 = \frac{1}{8}$

$|B| = \frac{1}{2}$

$|A| = 4$

$\det(BA^{-1}B^T)$

$= |B|\frac{1}{|A|}|B| = \frac{1}{4} \times \frac{1}{4} = \frac{1}{16}$


---

## Q13 · Integrals · OK · PDF page 29

If $\displaystyle\int \frac{x + 1}{\sqrt{2x - 1}}\,dx = f(x)\sqrt{2x - 1} + C$, where C is a constant of integration, then f(x) is equal to :

- **(A)** $\frac{2}{3}(x - 4)$
- **(B)** $\frac{1}{3}(x + 4)$ ✅
- **(C)** $\frac{1}{3}(x + 1)$
- **(D)** $\frac{2}{3}(x + 2)$

**Answer:** B

**Solution:**

$\displaystyle\int \frac{x + 1}{\sqrt{2x - 1}}\,dx$

Let $\sqrt{2x - 1} = t$

$2x - 1 = t^2$

$2\,dx = 2t\,dt$

$dx = t\,dt$

$\displaystyle\int\left(\frac{t^2 + 1}{2} + 1\right) \times \frac{1}{t} \cdot t\,dt$

$\displaystyle\int\left(\frac{t^2 + 1 + 2}{2}\right)dt$

$\frac{1}{2}\displaystyle\int (t^2 + 3)\,dt$

$\frac{1}{2}\left[\frac{t^3}{3} + 3t\right] + c$

$\frac{t^3}{6} + \frac{3t}{2} + c$

$\frac{1}{6}(2x - 1)^{3/2} + \frac{3}{2}(2x - 1)^{1/2} + c$

$\sqrt{2x - 1}\left[\frac{1}{6}(2x - 1) + \frac{3}{2}\right] + c$

$\sqrt{2x - 1}\left[\frac{2x - 1}{6} + \frac{3}{2}\right] + c$

$\sqrt{2x - 1}\left[\frac{2x - 1 + 9}{6}\right] + c$

$\sqrt{2x - 1}\left[\frac{2x + 8}{6}\right] + c$

$f(x) = \frac{x + 4}{3}$


---

## Q14 · Relations and Functions · BONUS · PDF page 30

Let a function $f : (0, \infty) \to (0, \infty)$ be defined by $f(x) = \left|1 - \frac{1}{x}\right|$. Then f is :

- **(A)** not injective but it is surjective ✅
- **(B)** neiter injective nor surjective ✅
- **(C)** injective only ✅
- **(D)** both injective as well as surjective ✅

**Answer:** A, B, C, D

> ⚠️ The source marks the answer as Bonus; its solution finds f not injective with range [0, ∞), which is not the stated codomain (0, ∞), so none of the options is fully right as printed. Recorded as BONUS with all four options accepted.

**Solution:**

$f(x) = \left|1 - \frac{1}{x}\right| = \frac{|x - 1|}{x}$

<img src="images/jeemain-2019-01-11-s2-mat-q14/1.png" alt="graph of f(x): a curve starting high near the y-axis, falling to the point (1, 0) on the x-axis, then rising and flattening towards a horizontal line above the x-axis; axes x and y with origin O, the point (1, 0) marked and the curve labelled f(x)">

$f(x) = \frac{|x - 1|}{x} = \begin{cases} \frac{1 - x}{x} ; & 0 \lt x \le 1 \\ \frac{x - 1}{x} ; & x \ge 1 \end{cases}$

$f(x)$ is not injective but range of function is $[0, \infty)$

Remark : If co domain is $[0, \infty)$, then $f(x)$ will be surjective.


---

## Q15 · Sets · OK · PDF page 31

Contrapositive of the statement \" If two numbers are not equal, then their squares are not equal.\" is :

- **(A)** If the squares of two numbers are equal, then the numbers are not equal
- **(B)** If the squares of two numbers are equal, then the numbers are equal ✅
- **(C)** If the squares of two numbers are not equal, then the numbers are equal
- **(D)** If the squares of two numbers are not equal, then the numbers are not equal

**Answer:** B

**Solution:**

Let p : two numbers are not equal

q : there squares are not equal

Contrapositive of $p \to q$ is

$\sim q \to \sim p$

If the squares of two numbers are equal, then the number are equal.


---

## Q16 · Application of Derivatives · OK · PDF page 31

Let $f(x) = \frac{x}{\sqrt{a^2 + x^2}} - \frac{d - x}{\sqrt{b^2 + (d - x)^2}}$, $x \in R$, where a, b and d are non-zero real constants. Then :

- **(A)** f is an increasing function of x ✅
- **(B)** f is neither increasing nor decreasing function of x
- **(C)** $f'$ is not a continuous function of x
- **(D)** f is a decreasing function of x

**Answer:** A

**Solution:**

$f'(x) = \frac{\sqrt{x^2 + a^2} - x\cdot\frac{1}{2\sqrt{x^2 + a^2}}2x}{(x^2 + a^2)} - \frac{(-1)\sqrt{b^2 + (d - x)^2} - (d - x)\cdot\frac{2(d - x)(-1)}{2\sqrt{b^2 + (d - x)^2}}}{b^2 + (d - x)^2}$

$f'(x) = \frac{x^2 + a^2 - x^2}{(x^2 + a^2)^{3/2}} - \frac{-(b^2 + (d - x)^2) + (d - x)^2}{(b^2 + (d - x)^2)^{3/2}}$

$f'(x) = \frac{a^2}{(x^2 + a^2)^{3/2}} + \frac{b^2}{(b^2 + (d - x)^2)^{3/2}} \gt 0\ \forall\ x \in R$

$f(x)$ is an increasing function.


---

## Q17 · Integrals · OK · PDF page 31

The integral $\displaystyle\int_{\pi/6}^{\pi/4}\frac{dx}{\sin 2x(\tan^5 x + \cot^5 x)}$ equals :

- **(A)** $\frac{\pi}{40}$
- **(B)** $\frac{1}{20}\tan^{-1}\left(\frac{1}{9\sqrt{3}}\right)$
- **(C)** $\frac{1}{10}\left(\frac{\pi}{4} - \tan^{-1}\left(\frac{1}{9\sqrt{3}}\right)\right)$ ✅
- **(D)** $\frac{1}{5}\left(\frac{\pi}{4} - \tan^{-1}\left(\frac{1}{3\sqrt{3}}\right)\right)$

**Answer:** C

**Solution:**

$\displaystyle\int_{\pi/6}^{\pi/4}\frac{1}{\sin 2x(\tan^5 x + \cot^5 x)}\,dx$

$\displaystyle\int_{\pi/6}^{\pi/4}\frac{(1 + \tan^2 x)}{2\tan x(\tan^5 x + \cot^5 x)}\,dx$

Let $\tan x = t$

$\tan\frac{\pi}{6} = t$, $t = \tan\frac{\pi}{4}$

$\frac{1}{\sqrt{3}} = t$, $t = 1$

$\displaystyle\int_{1/\sqrt{3}}^{1}\frac{dt}{2t\left(t^5 + \frac{1}{t^5}\right)}$

$\displaystyle\int_{1/\sqrt{3}}^{1}\frac{t^5\,dt}{2t(t^{10} + 1)} = \int_{1/\sqrt{3}}^{1}\frac{t^4\,dt}{2(1 + t^{10})}$

$t^5 = u$

$5t^4\,dt = du$

$\displaystyle\int_{(1/\sqrt{3})^5}^{1}\frac{du}{5 \cdot 2(1 + u^2)} = \frac{1}{10}\left[\tan^{-1}u\right]_{(1/\sqrt{3})^5}^{1}$

$= \frac{1}{10}\left[\frac{\pi}{4} - \tan^{-1}\frac{1}{(\sqrt{3})^5}\right]$


---

## Q18 · Conic Sections · OK · PDF page 32

Let the length of the latus rectum of an ellipse with its major axis along x-axis and centre at the origin, be 8. If the distance between the foci of this ellipse is equal to the length of its minor axis, then which one of the following points lies on it ?

- **(A)** $(4\sqrt{2}, 2\sqrt{3})$
- **(B)** $(4\sqrt{3}, 2\sqrt{3})$
- **(C)** $(4\sqrt{3}, 2\sqrt{2})$ ✅
- **(D)** $(4\sqrt{2}, 2\sqrt{2})$

**Answer:** C

**Solution:**

$\frac{2b^2}{a} = 8$

$\Rightarrow b^2 = 4a$

$2ae = 2b$

$b = ae$

$b^2 = a^2(1 - e^2)$

$b^2 = a^2 - a^2e^2$

$b^2 = a^2 - b^2$

$2b^2 = a^2$

$2 \times 4a = a^2$

$a = 8$

$a^2 = 64$

$b^2 = 32$

$\frac{x^2}{64} + \frac{y^2}{32} = 1$


---

## Q19 · Conic Sections · OK · PDF page 33

If a hyperbola has length of its conjugate axis equal to 5 and the distance between its foci is 13, then the eccentricity of the hyperbola is :

- **(A)** $\frac{13}{6}$
- **(B)** 2
- **(C)** $\frac{13}{12}$ ✅
- **(D)** $\frac{13}{8}$

**Answer:** C

**Solution:**

$2ae = 13$

$2b = 5$

$\Rightarrow b = \frac{5}{2}$

$\because b^2 = a^2(e^2 - 1)$

$b^2 = a^2e^2 - a^2$

$\frac{25}{4} = \frac{169}{4} - a^2$

$a^2 = \frac{144}{4} = 36$

$a = 6$

$\frac{x^2}{6^2} - \frac{y^2}{\frac{25}{4}} = 1$

$2ae = 13$ $\because a = 6$

$2 \times 6 \times e = 13$

$e = \frac{13}{12}$


---

## Q20 · Probability · OK · PDF page 33

Let $S = \{1, 2, \ldots, 20\}$. A subset B of S is said to be \"nice\", if the sum of the elements of B is 203. Then the probability that a randomly chosen subset of S is \"nice\" is :

- **(A)** $\frac{5}{2^{20}}$ ✅
- **(B)** $\frac{7}{2^{20}}$
- **(C)** $\frac{4}{2^{20}}$
- **(D)** $\frac{6}{2^{20}}$

**Answer:** A

**Solution:**

7

1, 6

2, 5

3, 4

1, 2, 4

$\because p = \frac{5}{2^{20}}$


---

## Q21 · Application of Derivatives · OK · PDF page 33

Let x, y be positive real numbers and m, n positive integers. The maximum value of the expression $\frac{x^m y^n}{(1 + x^{2m})(1 + y^{2n})}$ is :

- **(A)** $\frac{1}{2}$
- **(B)** $\frac{1}{4}$ ✅
- **(C)** $\frac{m + n}{6mn}$
- **(D)** 1

**Answer:** B

**Solution:**

$\frac{x^m y^n}{(1 + x^{2m})(1 + y^{2n})}$

$= \frac{x^m\, y^n}{x^m\left(\frac{1}{x^m} + x^m\right)y^n\left(\frac{1}{y^n} + y^n\right)}$

For max $\frac{1}{(\min)(\min)}$

$\frac{1}{(2)(2)} = \frac{1}{4}$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 34

If the point $(2, \alpha, \beta)$ lies on the plane which passes through the points (3, 4, 2) and (7, 0, 6) and is perpendicular to the plane $2x - 5y = 15$, then $2\alpha - 3\beta$ is equal to

- **(A)** 12
- **(B)** 7 ✅
- **(C)** 17
- **(D)** 5

**Answer:** B

**Solution:**

Normal vector of plane

$\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -5 & 0 \\ -4 & -4 & 4 \end{vmatrix} = -4(5\hat{i} + 2\hat{j} - 3\hat{k})$

equation of plane is

$5(x - 7) + 2y - 3(z - 6) = 0$

$5x + 2y - 3z = 17$

then $(2\alpha - 3\beta) = 17 - 10 = 7$


---

## Q23 · Binomial Theorem · OK · PDF page 34

Let $S_n = 1 + q + q^2 + \ldots + q^n$ and $T_n = 1 + \left(\frac{q + 1}{2}\right) + \left(\frac{q + 1}{2}\right)^2 + \ldots + \left(\frac{q + 1}{2}\right)^n$ where q is a real number and $q \neq 1$. If ${}^{101}C_1 + {}^{101}C_2 \cdot S_1 + \ldots + {}^{101}C_{101} \cdot S_{100} = \alpha T_{100}$ then $\alpha$ is equal to

- **(A)** 202
- **(B)** 200
- **(C)** $2^{100}$ ✅
- **(D)** $2^{99}$

**Answer:** C

**Solution:**

${}^{101}C_1 + {}^{101}C_2(1 + q) + {}^{101}C_3(1 + q + q^2) + \ldots + {}^{101}C_{101}(1 + q + \ldots + q^{100}) = 2\alpha\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right)$

$\Rightarrow {}^{101}C_1(1 - q) + {}^{101}C_2(1 - q^2) + \ldots + {}^{101}C_{101}(1 - q^{101}) = 2\alpha\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right)$

$\Rightarrow (2^{101} - 1) - ((1 + q)^{101} - 1) = 2\alpha\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right)$

$\Rightarrow 2^{101}\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right) = 2\alpha\left(1 - \left(\frac{1 + q}{2}\right)^{101}\right)$

$2\alpha = 2^{101} \Rightarrow \alpha = 2^{100}$


---

## Q24 · Vector Algebra · OK · PDF page 35

Let $\sqrt{3}\,\hat{i} + \hat{j}$, $\hat{i} + \sqrt{3}\,\hat{j}$ and $\beta\hat{i} + (1 - \beta)\hat{j}$ respectively be the position vectors of the points A, B and C with respect to the origin O. If the distance of C from the bisector of the acute angle between OA and OB is $\frac{3}{\sqrt{2}}$, then the sum of all possible values of $\beta$ is :

- **(A)** 4
- **(B)** 1 ✅
- **(C)** 2
- **(D)** 3

**Answer:** B

**Solution:**

<img src="images/jeemain-2019-01-11-s2-mat-q24/1.png" alt="coordinate axes with origin O; the triangle OAB with A(root 3, 1) and B(1, root 3) in the first quadrant, OA and OB drawn from the origin and A joined to B">

Now, $\left|\frac{\beta - (1 - \beta)}{\sqrt{2}}\right| = \frac{3}{\sqrt{2}}$

$\Rightarrow 2\beta - 1 = \pm 3$

$\beta = 2, -1$


---

## Q25 · Inverse Trigonometric Functions · OK · PDF page 35

All x satisfying the inequality $(\cot^{-1}x)^2 - 7(\cot^{-1}x) + 10 \gt 0$, lie in the interval :

- **(A)** $(\cot 2, \infty)$ ✅
- **(B)** $(-\infty, \cot 5) \cup (\cot 2, \infty)$
- **(C)** $(\cot 5, \cot 4)$
- **(D)** $(-\infty, \cot 5) \cup (\cot 4, \cot 2)$

**Answer:** A

**Solution:**

$(\cot^{-1}x)^2 - 7\cot^{-1}x + 10 \gt 0$

$(\cot^{-1}x)^2 - 5\cot^{-1}x - 2\cot^{-1}x + 10 \gt 0$

$(\cot^{-1}x)(\cot^{-1}x - 5) - 2(\cot^{-1}x - 5) \gt 0$

$(\cot^{-1}x - 5)(\cot^{-1}x - 2) \gt 0$

$\cot^{-1}x \gt 5$ or $\cot^{-1}x \lt 2$

$\Rightarrow \cot^{-1}x \lt 2$ (as $\cot^{-1} \in (0, \pi)$)

$\Rightarrow x \in (\cot 2, \infty)$


---

## Q26 · Probability · NEEDS_REVIEW · PDF page 35

A bag contains 30 white balls and 10 red balls. 16 balls are drawn one by one randomly from the bag with replacement. If X be the number of white balls drawn, then $\left(\frac{\text{mean of X}}{\text{standard deviation of X}}\right)$ is equal to :

- **(A)** 4
- **(B)** $3\sqrt{2}$ ✅
- **(C)** $\frac{4\sqrt{3}}{3}$
- **(D)** $4\sqrt{3}$

**Answer:** B

> ⚠️ The printed answer is [2] ($3\sqrt{2}$), but the printed solution works out $\frac{12}{\sqrt{3}} = 4\sqrt{3}$, which is option 4. The solution is correct (mean 12, S.D. $\sqrt{3}$), so the printed answer key looks wrong. Kept as printed.

**Solution:**

P(probability of getting white ball) $= \frac{30}{40}$

$q = \frac{1}{4}$, $n = 16$

mean $= np = 16 \times \frac{3}{4} = 12$

(S.D) $= \sqrt{npq} = \sqrt{3}$

$\frac{\text{Mean of x}}{\text{(standerd deviation of x)}} = \frac{12}{\sqrt{3}} = 4\sqrt{3}$


---

## Q27 · Trigonometric Functions · NEEDS_REVIEW · PDF page 36

Given $\frac{b + c}{11} = \frac{c + a}{12} = \frac{a + b}{13}$ for a $\Delta$ABC with usual notation. If $\frac{\cos A}{\alpha} = \frac{\cos B}{\beta} = \frac{\cos C}{\gamma}$, then the ordered triad $(\alpha, \beta, \gamma)$ has a value

- **(A)** $(19, 7, 25)$ ✅
- **(B)** $(7, 19, 25)$
- **(C)** $(5, 12, 13)$
- **(D)** $(3, 4, 5)$

**Answer:** A

> ⚠️ The printed answer is [1] (19, 7, 25), but the printed solution ends with $\alpha : \beta : \gamma = 7 : 19 : 25$, which is option 2 (7, 19, 25). The working checks out, so the printed answer key looks wrong. Kept as printed.

**Solution:**

$b + c = 11k$

$a + c = 12k$

$a + b = 13k$

$2(a + b + c) = 36k$

$a + b + c = 18k$

$a = 7k,\ c = 5k,\ b = 6k$

$\cos A = \frac{b^2 + c^2 - a^2}{2bc} = \frac{36k^2 + 25k^2 - 49k^2}{2 \times 6k \times 5k} = \frac{12k^2}{2 \times 6k \times 5k} = \frac{1}{5}$

$\cos B = \frac{c^2 + a^2 - b^2}{2ca} = \frac{25k^2 + 49k^2 - 36k^2}{2 \times 5k \times 7k} = \frac{38k^2}{2 \times 5k \times 7k} = \frac{19}{35}$

$\cos C = \frac{b^2 + a^2 - c^2}{2ab} = \frac{36k^2 + 49k^2 - 25k^2}{2 \times 7k \times 6k} = \frac{60k^2}{2 \times 7k \times 6k} = \frac{60}{12 \times 7} = \frac{5}{7}$

$\frac{1}{5\alpha} = \frac{19}{35\beta} = \frac{5}{7\gamma} = \lambda$

$\alpha = \frac{1}{5\lambda},\ \beta = \frac{19}{35\lambda},\ \gamma = \frac{5}{7\lambda}$

$\alpha : \beta : \gamma$

$\frac{1}{5\lambda} : \frac{19}{35\lambda} : \frac{5}{7\lambda}$

$7 : 19 : 25$


---

## Q28 · Conic Sections · OK · PDF page 36

A circle cuts a chord of length 4a on the x-axis and passes through a point on the y-axis, distant 2b from the origin. Then the locus of the centre of this circle, is :

- **(A)** an ellipse
- **(B)** a parabola ✅
- **(C)** a hyperbola
- **(D)** a straight line

**Answer:** B

**Solution:**

Let the equation of circle is $x^2 + y^2 + 2gx + 2fy + c = 0$

It passes through $(0, 2b)$

$0 + 4b^2 + 2g \times 0 + 4f + c = 0$

$4b^2 + 4f + c = 0$ $\ldots$(1)

$2\sqrt{g^2 - c} = 4a$ $\ldots$(2)

$g^2 - c = 4a^2$ $\therefore c = (g^2 - 4a^2)$

Putting in eq. (1)

$4b^2 + 4f + g^2 - 4a^2 = 0$

$x^2 + 4y + 4(b^2 - a^2) = 0$

It represent a parabola.


---

## Q29 · Straight Lines · OK · PDF page 37

If in a parallelogram ABDC, the coordinates of A, B and C are respectively (1, 2), (3, 4) and (2, 5), then the equation of the diagonal AD is :

- **(A)** $5x + 3y - 11 = 0$
- **(B)** $5x - 3y + 1 = 0$ ✅
- **(C)** $3x - 5y + 7 = 0$
- **(D)** $3x + 5y - 13 = 0$

**Answer:** B

**Solution:**

Coordinates of point D are $(4, 7)$

Equation of line AD is $5x - 3y + 1 = 0$


---

## Q30 · Conic Sections · OK · PDF page 37

If the area of the triangle whose one vertex is at the vertex of the parabola, $y^2 + 4(x - a^2) = 0$ and the other two vertices are the points of intersection of the parabola and y-axis, is 250 sq. units, then a value of 'a' is

- **(A)** $5\sqrt{5}$
- **(B)** $(10)^{2/3}$
- **(C)** $5(2^{1/3})$
- **(D)** 5 ✅

**Answer:** D

**Solution:**

$y^2 = -4(x - a^2)$

<img src="images/jeemain-2019-01-11-s2-mat-q30/1.png" alt="parabola y squared = -4(x - a squared) opening to the left with vertex V(a squared, 0) on the positive x-axis; it cuts the y-axis at A(0, 2a) above and B(0, -2a) below; the triangle ABV is drawn with A joined to V and B joined to V">

$\because$ ar $\Delta ABV = 250$

$\frac{1}{2} \times 4a \times a^2 = 250$

$a^3 = 125$

$a = 5$
