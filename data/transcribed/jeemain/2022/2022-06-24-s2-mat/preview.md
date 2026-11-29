# 24 Jun 2022 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-06-24-s2/resonance_Mathematics.pdf`


---

## Q1 · Relations and Functions · OK · PDF page 2

Let $x * y = x^2 + y^3$ and $(x * 1) * 1 = x * (1 * 1)$. Then a value of $2\sin^{-1}\left(\frac{x^4 + x^2 - 2}{x^4 + x^2 + 2}\right)$ is

- **(A)** $\frac{\pi}{4}$
- **(B)** $\frac{\pi}{3}$ ✅
- **(C)** $\frac{\pi}{2}$
- **(D)** $\frac{\pi}{6}$

**Answer:** B

> ⚠️ The printed working is garbled in the first lines (for example '(x^2+1)*1 = -x(2)', '(x^2+1) = 1 = x^2+8'); typed here as the evident intended steps, which lead to the same printed result.

**Solution:**

$(x * 1) * 1 = x * (1 * 1)$

$(x^2 + 1) * 1 = x * 2$

$(x^2 + 1)^2 + 1 = x^2 + 8$

$x^4 + x^2 - 6 = 0$

$\Rightarrow 2\sin^{-1}\left(\frac{x^4 + x^2 - 2}{x^4 + x^2 + 2}\right) = 2\sin^{-1}\left|\frac{4}{8}\right| = \frac{\pi}{3}$


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

The sum of all the real roots of the equation $(e^{2x} - 4)(6e^{2x} - 5e^x + 1) = 0$ is

- **(A)** $\log_e 3$
- **(B)** $-\log_e 3$ ✅
- **(C)** $\log_e 6$
- **(D)** $-\log_e 6$

**Answer:** B

**Solution:**

$e^{2x} = 4,\ (3e^x - 1)(2e^x - 1) = 0$

$2x = \ln 4,\ e^x = \frac{1}{3}, \frac{1}{2}$

$x = \ln 2,\ -\ln 3,\ -\ln 2$

sum of roots $= \ln 2 - \ln 3 - \ln 2 = -\ln 3$


---

## Q3 · Determinants · OK · PDF page 3

Let the system of linear equations

$x + y + \alpha z = 2$

$3x + y + z = 4$

$x + 2z = 1$

have a unique solution $(x^*, y^*, z^*)$. If $(\alpha, x^*)$, $(y^*, \alpha)$ and $(x^*, -y^*)$ are collinear points, then the sum of absolute values of all possible values of $\alpha$ is

- **(A)** 4
- **(B)** 3
- **(C)** 2 ✅
- **(D)** 1

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q4 · Application of Derivatives · OK · PDF page 3

Let $x, y \gt 0$. If $x^3 y^2 = 2^{15}$, then the least value of $3x + 2y$ is

- **(A)** 30
- **(B)** 32
- **(C)** 36
- **(D)** 40 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q5 · Continuity and Differentiability · OK · PDF page 3

Let $f(x) = \begin{cases} \dfrac{\sin(x - [x])}{x - [x]}, & x \in (-2, -1) \\ \max\{2x,\ 3[|x|]\}, & |x| \lt 1 \\ 1, & \text{otherwise} \end{cases}$

where $[t]$ denotes greatest integer $\le t$. If $m$ is the number of points where $f$ is not continuous and $n$ is the number of points where $f$ is not differentiable, then the ordered pair $(m, n)$ is:

- **(A)** $(3, 3)$
- **(B)** $(2, 4)$
- **(C)** $(2, 3)$ ✅
- **(D)** $(3, 4)$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q6 · Integrals · OK · PDF page 4

The value of the integral $\int_{-\pi/2}^{\pi/2} \frac{dx}{(1 + e^x)(\sin^6 x + \cos^6 x)}$ is equal to

- **(A)** $2\pi$
- **(B)** 0
- **(C)** $\pi$ ✅
- **(D)** $\frac{\pi}{2}$

**Answer:** C

**Solution:**

$I = \int_{-\pi/2}^{\pi/2} \frac{dx}{(1 + e^x)(\sin^6 x + \cos^6 x)}$

$= \int_0^{\pi/2} \left(\frac{1}{(1 + e^x)(\sin^6 x + \cos^6 x)} + \frac{1}{(1 + e^{-x})(\sin^6 x + \cos^6 x)}\right)dx$

$= \int_0^{\pi/2} \frac{dx}{\sin^6 x + \cos^6 x}$

$= \int_0^{\pi/2} \frac{dx}{\sin^4 x - \sin^2 x\cos^2 x + \cos^4 x}$

$= \int_0^{\pi/2} \frac{\sec^4 x}{\tan^4 x - \tan^2 x + 1}dx$

$= \int_0^{\pi/2} \frac{(1 + \tan^2 x)(\sec^2 x)}{\tan^4 x - \tan^2 x + 1}dx$

Let $\tan x = t \Rightarrow \sec^2 x\,dx = dt$

$= \int_0^{\infty} \frac{(1 + t^2)dt}{t^4 - t^2 + 1} = \int_0^{\infty} \frac{\left(1 + \frac{1}{t^2}\right)}{t^2 - 1 + \frac{1}{t^2}}dt$

$= \int_0^{\infty} \frac{\left(1 + \frac{1}{t^2}\right)}{\left(t - \frac{1}{t}\right)^2 + 1}dt$

$= \left[\tan^{-1}\left(t - \frac{1}{t}\right)\right]_0^{\infty}$

$= \frac{\pi}{2} + \frac{\pi}{2}$

$= \pi$


---

## Q7 · Integrals · OK · PDF page 5

$\lim_{n \to \infty}\left(\frac{n^2}{(n^2 + 1)(n + 1)} + \frac{n^2}{(n^2 + 4)(n + 2)} + \frac{n^2}{(n^2 + 9)(n + 3)} + \cdots + \frac{n^2}{(n^2 + n^2)(n + n)}\right)$ is equal to

- **(A)** $\frac{\pi}{8} + \frac{1}{4}\log_e 2$ ✅
- **(B)** $\frac{\pi}{4} + \frac{1}{8}\log_e 2$
- **(C)** $\frac{\pi}{4} - \frac{1}{8}\log_e 2$
- **(D)** $\frac{\pi}{8} + \log_e\sqrt{2}$

**Answer:** A

**Solution:**

Given $\lim_{n \to \infty} \sum_{r=1}^{n} \frac{n^2}{(n^2 + r^2)(n + r)}$

$\lim_{n \to \infty} \frac{1}{n}\sum_{r=1}^{n} \frac{1}{\left(1 + \frac{r^2}{n^2}\right)\left(1 + \frac{r}{n}\right)}$

$\int_0^1 \frac{dx}{(1 + x^2)(1 + x)}$

$= \frac{1}{2}\int_0^1 \frac{dx}{x + 1} + \frac{1}{2}\int_0^1 \frac{1 - x}{x^2 + 1}dx$

$= \left[\frac{1}{2}\ln(x + 1) + \frac{1}{2}\tan^{-1}x - \frac{1}{4}\ln(x^2 + 1)\right]_0^1$

$= \frac{1}{2}\left(\ln 2 + \frac{\pi}{4} - \frac{1}{2}\ln 2\right)$

$= \frac{1}{2}\left(\frac{1}{2}\ln 2 + \frac{\pi}{4}\right) = \frac{1}{4}\ln 2 + \frac{\pi}{8}$


---

## Q8 · Differential Equations · OK · PDF page 6

A particle is moving in the $xy$-plane along a curve $C$ passing through the point $(3, 3)$. The tangent to the curve $C$ at the point $P$ meets the $x$-axis at $Q$. If the $y$-axis bisects the segment $PQ$, then $C$ is a parabola with

- **(A)** length of latus rectum 3 ✅
- **(B)** length of latus rectum 6
- **(C)** focus $\left(\frac{4}{3}, 0\right)$
- **(D)** focus $\left(0, \frac{3}{3}\right)$

**Answer:** A

> ⚠️ Option (D) is printed as focus (0, 3/3); possibly a misprint, kept as printed. The answer (A) is unaffected. The NTA answer line is missing in the source; only Resonance's answer (A) is printed.

**Solution:**

Tangent at $P(x, y)$ is $Y - y = m(X - x)$

point at $x$-axis is $Q\left(x - \frac{y}{m}, 0\right)$

point at $y$-axis is $R(0, y - mx)$

Now $R$ is mid point of $PQ$

$\therefore 0 = \frac{x + x - \frac{y}{m}}{2}$

$\Rightarrow 2x = \frac{y}{m} \Rightarrow \frac{dy}{dx} = \frac{y}{2x}$

$\Rightarrow \frac{2}{y}dy = \frac{1}{x}dx$

$\Rightarrow 2\ln y = \ln x + \ln c$

$\Rightarrow y^2 = cx$

it passes through $(3, 3)$

$\therefore 9 = 3c \Rightarrow c = 3$

$\therefore y^2 = 3x$


---

## Q9 · Conic Sections · OK · PDF page 7

Let the maximum area of the triangle that can be inscribed in the ellipse $\frac{x^2}{a^2} + \frac{y^2}{4} = 1$, $a \gt 2$, having one of its vertices at one end of the major axis of the ellipse and one of its sides parallel to the $y$-axis, be $6\sqrt{3}$. Then the eccentricity of the ellipse is:

- **(A)** $\frac{\sqrt{3}}{2}$ ✅
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{1}{\sqrt{2}}$
- **(D)** $\frac{\sqrt{3}}{4}$

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q10 · Straight Lines · OK · PDF page 7

Let the area of the triangle with vertices $A(1, \alpha)$, $B(\alpha, 0)$ and $C(0, \alpha)$ be 4 sq. units. If the points $(\alpha, -\alpha)$, $(-\alpha, \alpha)$ and $(\alpha^2, \beta)$ are collinear, then $\beta$ is equal to

- **(A)** 64
- **(B)** -8
- **(C)** -64 ✅
- **(D)** 512

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q11 · Application of Derivatives · OK · PDF page 7

The number of distinct real roots of the equation $x^7 - 7x - 2 = 0$ is

- **(A)** 5
- **(B)** 7
- **(C)** 1
- **(D)** 3 ✅

**Answer:** D

**Solution:**

$f(x) = x^7 - 7x - 2$

$f'(x) = 7x^6 - 7 = 7(x^6 - 1) = 7(x^3 + 1)(x^3 - 1)$

$f'(x) = 7(x + 1)(x - 1)(x^2 + x + 1)(x^2 - x + 1)$

$f'(x) = 0$ has two real roots

$f(1) = -8$, $f(-1) = 4$, $f(2) = 112$, $f(-2) = -116$, $f(0) = -2$

<img src="images/jeemain-2022-06-24-s2-mat-q11/1.png" alt="Sketch of the graph of f(x) = x^7 - 7x - 2: it rises from below, turns at x = -1 with a local maximum value 4, falls through the y-intercept -2 to a local minimum value -8 at x = 1, then rises again; it crosses the x-axis three times, between -2 and -1, between -1 and 0, and between 1 and 2.">

So by graph $f(x) = 0$ has three real roots


---

## Q12 · Probability · OK · PDF page 8

A random variable $X$ has the following probability distribution:

<table><tr><th>$X$</th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td></tr><tr><th>$P(X)$</th><td>$k$</td><td>$2k$</td><td>$4k$</td><td>$6k$</td><td>$8k$</td></tr></table>

The value of $P(1 \lt X \lt 4 \mid X \le 2)$ is equal to :

- **(A)** $\frac{4}{7}$ ✅
- **(B)** $\frac{2}{3}$
- **(C)** $\frac{3}{7}$
- **(D)** $\frac{4}{5}$

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q13 · Trigonometric Functions · OK · PDF page 8

The number of solutions of the equation $\cos\left(x + \frac{\pi}{3}\right)\cos\left(\frac{\pi}{3} - x\right) = \frac{1}{4}\cos^2 2x$, $x \in [-3\pi, 3\pi]$ is:

- **(A)** 8
- **(B)** 5
- **(C)** 6
- **(D)** 7 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q14 · Three Dimensional Geometry · OK · PDF page 9

If the shortest distance between the lines $\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{\lambda}$ and $\frac{x - 2}{1} = \frac{y - 4}{4} = \frac{z - 5}{5}$ is $\frac{1}{\sqrt{3}}$, then the sum of all possible values of $\lambda$ is:

- **(A)** 16 ✅
- **(B)** 6
- **(C)** 12
- **(D)** 15

**Answer:** A

**Solution:**

*No solution in the source.*


---

## Q15 · Three Dimensional Geometry · OK · PDF page 9

Let the points on the plane $P$ be equidistant from the points $(-4, 2, 1)$ and $(2, -2, 3)$. Then the acute angle between the plane $P$ and the plane $2x + y + 3z = 1$ is

- **(A)** $\frac{\pi}{6}$
- **(B)** $\frac{\pi}{4}$
- **(C)** $\frac{\pi}{3}$ ✅
- **(D)** $\frac{5\pi}{12}$

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q16 · Vector Algebra · OK · PDF page 9

Let $\hat{a}$ and $\hat{b}$ be two unit vectors such that $|(\hat{a} + \hat{b}) + 2(\hat{a} \times \hat{b})| = 2$. If $\theta \in (0, \pi)$ is the angle between $\hat{a}$ and $\hat{b}$, then among the statements:

(S1) : $2|\hat{a} \times \hat{b}| = |\hat{a} - \hat{b}|$

(S2) : The projection of $\hat{a}$ on $(\hat{a} + \hat{b})$ is $\frac{1}{2}$

- **(A)** Only (S1) is true.
- **(B)** Only (S2) is true.
- **(C)** Both (S1) and (S2) are true. ✅
- **(D)** Both (S1) and (S2) are False.

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q17 · Continuity and Differentiability · OK · PDF page 10

If $y = \tan^{-1}\left(\sec x^3 - \tan x^3\right)$, $\frac{\pi}{2} \lt x^3 \lt \frac{3\pi}{2}$, then

- **(A)** $xy'' + 2y' = 0$
- **(B)** $x^2 y'' - 6y + \frac{3\pi}{2} = 0$ ✅
- **(C)** $x^2 y'' - 6y + 3\pi = 0$
- **(D)** $xy'' - 4y' = 0$

**Answer:** B

**Solution:**

$y = \tan^{-1}\left(\frac{1 - \sin x^3}{\cos x^3}\right)$

$= \tan^{-1}\left[\frac{1 - \cos\left(\frac{\pi}{2} - x^3\right)}{\sin\left(\frac{\pi}{2} - x^3\right)}\right]$

$= \tan^{-1}\left[\frac{2\sin^2\left(\frac{\pi}{4} - \frac{x^3}{2}\right)}{2\sin\left(\frac{\pi}{4} - \frac{x^3}{2}\right)\cos\left(\frac{\pi}{4} - \frac{x^3}{2}\right)}\right] = \tan^{-1}\left(\tan\left(\frac{\pi}{4} - \frac{x^3}{2}\right)\right)$

$y = \frac{\pi}{4} - \frac{x^3}{2}$ $\left(\because -\frac{\pi}{2} \lt \frac{\pi}{4} - \frac{x^3}{2} \lt 0\right)$

$\Rightarrow y' = -\frac{3}{2}x^2$

$\Rightarrow y'' = -3x$

option (1) $xy'' + 2y' = -3x^2 + 2\left(\frac{-3}{2}x^2\right) = -6x^2$, hence 1 is incorrect

option (2) $x^2 y'' - 6y + \frac{3\pi}{2} = x^2(-3x) - 6\left(\frac{\pi}{4} - \frac{x^3}{2}\right) + \frac{3\pi}{2} = 0$, option 2 is correct

similarly check other option


---

## Q18 · Sets · OK · PDF page 11

Consider the following statements:

$A$: Rishi is a judge.

$B$: Rishi is honest.

$C$: Rishi is not arrogant.

The negation of the statement “if Rishi is a judge and he is not arrogant, then he is honest” is

- **(A)** $B \rightarrow (A \vee C)$
- **(B)** $(\sim B) \wedge (A \wedge C)$ ✅
- **(C)** $B \rightarrow ((\sim A) \vee (\sim C))$
- **(D)** $B \rightarrow (A \wedge C)$

**Answer:** B

**Solution:**

Given statement is $(A \wedge C) \rightarrow B$

$\therefore$ Negation is $\sim((A \wedge C) \rightarrow B)$

$(A \wedge C) \wedge \sim B = \sim B \wedge (A \wedge C)$


---

## Q19 · Differential Equations · OK · PDF page 11

The slope of normal at any point $(x, y)$, $x \gt 0$, $y \gt 0$ on the curve $y = y(x)$ is given by $\frac{x^2}{xy - x^2 y^2 - 1}$. If the curve passes through the point $(1, 1)$, then $e \cdot y(e)$ is equal to

- **(A)** $\frac{1 - \tan(1)}{1 + \tan(1)}$
- **(B)** $\tan(1)$
- **(C)** 1
- **(D)** $\frac{1 + \tan(1)}{1 - \tan(1)}$ ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q20 · Application of Derivatives · OK · PDF page 11

Let $\lambda^*$ be the largest value of $\lambda$ for which the function $f_\lambda(x) = 4\lambda x^3 - 36\lambda x^2 + 36x + 48$ is increasing for all $x \in \mathbb{R}$. Then $f_{\lambda^*}(1) + f_{\lambda^*}(-1)$ is equal to :

- **(A)** 36
- **(B)** 48
- **(C)** 64
- **(D)** 72 ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q21 · Complex Numbers and Quadratic Equations · OK · PDF page 12

Let $S = \{z \in \mathbb{C} : |z - 3| \le 1 \text{ and } z(4 + 3i) + \bar{z}(4 - 3i) \le 24\}$. If $\alpha + i\beta$ is the point in $S$ which is closest to $4i$, then $25(\alpha + \beta)$ is equal to \_\_\_\_.


**Answer:** 80 (± 0)

**Solution:**

*No solution in the source.*


---

## Q22 · Matrices · OK · PDF page 12

Let $S = \left\{\begin{pmatrix} -1 & a \\ 0 & b \end{pmatrix} ; a, b \in \{1, 2, 3, \ldots 100\}\right\}$ and let $T_n = \{A \in S : A^{n(n+1)} = I\}$. Then the number of elements in $\bigcap_{n=1}^{100} T_n$ is \_\_\_\_.


**Answer:** 100 (± 0)

**Solution:**

*No solution in the source.*


---

## Q23 · Permutations and Combinations · OK · PDF page 12

The number of 7-digit numbers which are multiples of 11 and are formed using all the digits 1, 2, 3, 4, 5, 7 and 9 is \_\_\_\_.


**Answer:** 576 (± 0)

**Solution:**

*No solution in the source.*


---

## Q24 · Sequences and Series · OK · PDF page 12

The sum of all the elements of the set $\{\alpha \in \{1, 2, \ldots, 100\} : HCF(\alpha, 24) = 1\}$ is \_\_\_\_.


**Answer:** 1633 (± 0)

**Solution:**

Let $n(a)$ = number of numbers divisible by $a$, so

$n(2) = \{2, 4, 6, \ldots 100\} \Rightarrow 50$ numbers

$n(3) = \{3, 6, 9, \ldots 99\} \Rightarrow 33$ numbers

$n(2 \cap 3) = \{6, 12, 18, \ldots 96\} \Rightarrow 16$ numbers

$\Rightarrow$ Sum of all numbers divisible by 2 $= \frac{50}{2}[2 + 100] = 50 \times 51$

Sum of all numbers divisible by 3 $= \frac{33}{2}[3 + 99] = 33 \times 51$

Sum of all numbers divisible by 6 $= \frac{16}{2}[6 + 96] = 16 \times 51$

Sum of all numbers divisible by either 2 or 3 $= 50 \times 51 + 33 \times 51 - 16 \times 51 = 67 \times 51$

Sum of all natural numbers from 1 to 100 $= \frac{100}{2}[1 + 100] = 50 \times 101$

Sum of required values of $\alpha$ is $101 \times 50 - 67 \times 51 = 1633$


---

## Q25 · Binomial Theorem · OK · PDF page 13

The remainder on dividing $1 + 3 + 3^2 + 3^3 + \ldots + 3^{2021}$ by 50 is \_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

$1 + 3 + 3^2 + \ldots + 3^{2021} = \frac{3^{2022} - 1}{2} = \frac{9^{1011} - 1}{2}$

$\Rightarrow \frac{(10 - 1)^{1011} - 1}{2} = \frac{100\lambda + {}^{1011}C_{1010} \times 10 - 2}{2} = 50\lambda + 5054$

when divided by 50 gives remainder $= 4$


---

## Q26 · Application of Integrals · OK · PDF page 13

The area (in sq. units) of the region enclosed between the parabola $y^2 = 2x$ and the line $x + y = 4$ is \_\_\_\_.


**Answer:** 18 (± 0)

**Solution:**

On solving both equations

<img src="images/jeemain-2022-06-24-s2-mat-q26/1.png" alt="Parabola y^2 = 2x opening to the right with vertex at the origin, and the line x + y = 4 cutting it at A(2, 2) and B(8, -4); the region between the line and the parabola is shaded.">

$\frac{y^2}{2} + y = 4$

$y^2 + 2y - 8 = 0 \Rightarrow y = -4,\ y = 2$

so $A(2, 2)$; $B(8, -4)$

Required area $= \int_{-4}^{2}\left((4 - y) - \frac{y^2}{2}\right)dy$

$= \left[4y - \frac{y^2}{2} - \frac{y^3}{6}\right]_{-4}^{2} = 18$ sq. unit


---

## Q27 · Conic Sections · OK · PDF page 13

Let a circle $C : (x - h)^2 + (y - k)^2 = r^2$, $k \gt 0$, touch the $x$-axis at $(1, 0)$. If the line $x + y = 0$ intersects the circle $C$ at $P$ and $Q$ such that the length of the chord $PQ$ is 2, then the value of $h + k + r$ is equal to \_\_\_\_.


**Answer:** 7 (± 0)

**Solution:**

*No solution in the source.*


---

## Q28 · Probability · OK · PDF page 14

In an examination, there are 10 true-false type questions. Out of 10, a student can guess the answer of 4 questions correctly with probability $\frac{3}{4}$ and the remaining 6 questions correctly with probability $\frac{1}{4}$. If the probability that the student guesses the answers of exactly 8 questions correctly out of 10 is $\frac{27k}{4^{10}}$, then $k$ is equal to


**Answer:** 479 (± 0)

**Solution:**

*No solution in the source.*


---

## Q29 · Conic Sections · OK · PDF page 14

Let the hyperbola $H : \frac{x^2}{a^2} - y^2 = 1$ and the ellipse $E : 3x^2 + 4y^2 = 12$ be such that the length of latus rectum of $H$ is equal to the length of latus rectum of $E$. If $e_H$ and $e_E$ are the eccentricities of $H$ and $E$ respectively, then the value of $12\left(e_H^2 + e_E^2\right)$ is equal to \_\_\_\_.


**Answer:** 42 (± 0)

**Solution:**

Given $\frac{2(1)}{a} = \frac{2(3)}{2}$

$\Rightarrow a = \frac{2}{3}$

So $e_H = \sqrt{1 + \frac{9}{4}} = \frac{\sqrt{13}}{2}$

$e_E = \sqrt{1 - \frac{3}{4}} = \frac{1}{2}$

So, $12\left(e_H^2 + e_E^2\right) = 12\left(\frac{13}{4} + \frac{1}{4}\right) = 42$


---

## Q30 · Conic Sections · OK · PDF page 14

Let $P_1$ be a parabola with vertex $(3, 2)$ and focus $(4, 4)$ and $P_2$ be its mirror image with respect to the line $x + 2y = 6$. Then the directrix of $P_2$ is $x + 2y =$ \_\_\_\_.


**Answer:** 10 (± 0)

**Solution:**

*No solution in the source.*
