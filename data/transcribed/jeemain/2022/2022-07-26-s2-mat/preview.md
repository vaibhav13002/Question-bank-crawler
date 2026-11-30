# 26 Jul 2022 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-07-26-s2/resonance_Mathematics-v1.pdf`


---

## Q1 · Complex Numbers and Quadratic Equations · OK · PDF page 2

The minimum value of the sum of the squares of the roots of $x^2 + (3 - a)x + 1 = 2a$ is:

- **(A)** 4
- **(B)** 5
- **(C)** 6 ✅
- **(D)** 8

**Answer:** C

**Solution:**

$\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta$

$= (3 - a)^2 - 2(1 - 2a)$

$= a^2 - 6a + 9 - 2 + 4a$

$= a^2 - 2a + 7$

$= (a - 1)^2 + 6$

minimum value is 6


---

## Q2 · Complex Numbers and Quadratic Equations · OK · PDF page 2

If $z = x + iy$ satisfies $|z| - 2 = 0$ and $|z - i| - |z + 5i| = 0$, then

- **(A)** $x + 2y - 4 = 0$
- **(B)** $x^2 + y - 4 = 0$
- **(C)** $x + 2y + 4 = 0$ ✅
- **(D)** $x^2 - y + 3 = 0$

**Answer:** C

**Solution:**

$\because |z| = 2$

$\Rightarrow x^2 + y^2 = 4$ ...(1)

also $|z - i| = |z + 5i|$

$\Rightarrow x^2 + (y - 1)^2 = x^2 + (y + 5)^2$

$\Rightarrow (y - 1)^2 = (y + 5)^2$

$\Rightarrow y = -2$ so $x = 0$


---

## Q3 · Matrices · OK · PDF page 3

Let $A = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$ and $B = \begin{bmatrix} 9^2 & -10^2 & 11^2 \\ 12^2 & 13^2 & -14^2 \\ -15^2 & 16^2 & 17^2 \end{bmatrix}$, then the value of $A'BA$ is:

- **(A)** 1224
- **(B)** 1042
- **(C)** 540
- **(D)** 539 ✅

**Answer:** D

**Solution:**

$A'BA = \begin{bmatrix} 1 & 1 & 1 \end{bmatrix}\begin{bmatrix} 9^2 & -10^2 & 11^2 \\ 12^2 & 13^2 & -14^2 \\ -15^2 & 16^2 & 17^2 \end{bmatrix}\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$

$= \begin{bmatrix} 9^2 + 12^2 - 15^2 & -10^2 + 13^2 + 16^2 & 11^2 - 14^2 + 17^2 \end{bmatrix}\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$

$= [9^2 + 12^2 - 15^2 - 10^2 + 13^2 + 16^2 + 11^2 - 14^2 + 17^2]$

$= [9^2 + (11^2 - 10^2) + 12^2 - (14^2 - 13^2) + (16^2 - 15^2) + 17^2]$

$= [81 + 21 + 144 - 27 + 31 + 289]$

$= [539]$

$\text{Det}(A'BA) = 539$


---

## Q4 · Binomial Theorem · OK · PDF page 4

$\displaystyle\sum_{\substack{i,j=0 \\ i \ne j}}^{n} {}^nC_i\,{}^nC_j$ is equal to

- **(A)** $2^{2n} - {}^{2n}C_n$ ✅
- **(B)** $2^{2n-1} - {}^{2n-1}C_{n-1}$
- **(C)** $2^{2n} - \frac{1}{2}\,{}^{2n}C_n$
- **(D)** $2^{n-1} + {}^{2n-1}C_n$

**Answer:** A

> ⚠️ NTA's quoted key (B) and Resonance (A) disagree. The sum over all ordered pairs with i not equal to j is (2^n)^2 minus the sum of squares of the coefficients, which is option A; option B is half of that, the sum over i < j only. No solution was printed; a short one is added.

**Solution:**

$\displaystyle\sum_{\substack{i,j=0 \\ i \ne j}}^{n} {}^nC_i\,{}^nC_j = \left(\sum_{i=0}^{n} {}^nC_i\right)^2 - \sum_{i=0}^{n} \left({}^nC_i\right)^2$

$= 2^{2n} - {}^{2n}C_n$


---

## Q5 · Application of Derivatives · OK · PDF page 4

Let P and Q be any points on the curves $(x - 1)^2 + (y + 1)^2 = 1$ and $y = x^2$, respectively. The distance between P and Q is minimum for some value of the abscissa of P in the interval

- **(A)** $\left(0, \frac{1}{4}\right)$
- **(B)** $\left(\frac{1}{2}, \frac{3}{4}\right)$
- **(C)** $\left(\frac{1}{4}, \frac{1}{2}\right)$ ✅
- **(D)** $\left(\frac{3}{4}, 1\right)$

**Answer:** C

> ⚠️ No solution is printed, and Resonance's own answer is left blank; NTA's answer is used.

**Solution:**

*No solution in the source.*


---

## Q6 · Application of Derivatives · OK · PDF page 4

If the maximum value of $a$, for which the function $f_a(x) = \tan^{-1}2x - 3ax + 7$ is non-decreasing in $\left(-\frac{\pi}{6}, \frac{\pi}{6}\right)$, is $\bar{a}$, then $f_{\bar{a}}\left(\frac{\pi}{8}\right)$ is equal to

- **(A)** $8 - \frac{9\pi}{4(9 + \pi^2)}$ ✅
- **(B)** $8 - \frac{4\pi}{9(4 + \pi^2)}$
- **(C)** $8\left(\frac{1 + \pi^2}{9 + \pi^2}\right)$
- **(D)** $8 - \frac{\pi}{4}$

**Answer:** A

> ⚠️ No solution is printed, and Resonance's own answer is left blank; NTA's answer is used.

**Solution:**

*No solution in the source.*


---

## Q7 · Limits and Derivatives · OK · PDF page 5

Let $\beta = \lim_{x \to 0} \frac{\alpha x - (e^{3x} - 1)}{\alpha x(e^{3x} - 1)}$ for some $\alpha \in \mathbb{R}$. Then the value of $\alpha + \beta$ is :

- **(A)** $\frac{14}{5}$
- **(B)** $\frac{3}{2}$
- **(C)** $\frac{5}{2}$ ✅
- **(D)** $\frac{7}{2}$

**Answer:** C

**Solution:**

$\lim_{x \to 0} \frac{\alpha x - e^{3x} + 1}{\alpha x \cdot \frac{(e^{3x} - 1)}{3x} \times 3x}$

$\lim_{x \to 0} \frac{1 + \alpha x - \left(1 + 3x + \frac{9x^2}{2!} + \ldots\right)}{3\alpha x^2}$

$\alpha - 3 = 0,\quad \beta = -\frac{9}{2 \cdot 3\alpha}$

$\alpha = 3,\ \beta = -\frac{1}{2}$

$\alpha + \beta = 3 - \frac{1}{2} = \frac{5}{2}$


---

## Q8 · Continuity and Differentiability · OK · PDF page 5

The value of $\log_e 2 \dfrac{d}{dx}\left(\log_{\cos x}\operatorname{cosec} x\right)$ at $x = \frac{\pi}{4}$ is

- **(A)** $-2\sqrt{2}$
- **(B)** $2\sqrt{2}$
- **(C)** -4
- **(D)** 4 ✅

**Answer:** D

**Solution:**

$\frac{d}{dx}\left(\frac{\ln \operatorname{cosec} x}{\ln \cos x}\right) = -\frac{d}{dx}\left(\frac{\ln \sin x}{\ln \cos x}\right)$

$= -\frac{\ln \cos x \cdot \cot x + \ln \sin x \cdot \tan x}{(\ln \cos x)^2}$

$= -\frac{\ln(\sin x \cos x)}{(\ln \cos x)^2}$

$= \frac{-\ln\left(\frac{1}{2}\right)}{\left(\ln\frac{1}{\sqrt{2}}\right)^2} = \frac{\ln 2}{(-\ln\sqrt{2})^2} = \frac{\ln 2}{\frac{1}{4}\ln^2 2}$

$= 4\,\frac{1}{\ln 2}$

$(\log_e 2) \times 4 \cdot \frac{1}{\ln 2} = 4$


---

## Q9 · Integrals · OK · PDF page 6

$\displaystyle\int_0^{20\pi} (|\sin x| + |\cos x|)^2\,dx$ is equal to

- **(A)** $10(\pi + 4)$
- **(B)** $10(\pi + 2)$
- **(C)** $20(\pi - 2)$
- **(D)** $20(\pi + 2)$ ✅

**Answer:** D

**Solution:**

$I = 40\int_0^{\pi/2} (\sin x + \cos x)^2\,dx$

$= 40\int_0^{\pi/2} (1 + \sin 2x)\,dx$

$= 40\left(x - \frac{\cos 2x}{2}\right)_0^{\pi/2}$

$= 40\left[\left(\frac{\pi}{2} + \frac{1}{2}\right) - \left(0 - \frac{1}{2}\right)\right]$

$= 40\left[\frac{\pi}{2} + 1\right] = 20\,[\pi + 2]$


---

## Q10 · Differential Equations · OK · PDF page 7

Let the solution curve $y = f(x)$ of the differential equation $\frac{dy}{dx} + \frac{xy}{x^2 - 1} = \frac{x^4 + 2x}{\sqrt{1 - x^2}}$, $x \in (-1, 1)$ pass through the origin. Then $\displaystyle\int_{-\frac{\sqrt{3}}{2}}^{\frac{\sqrt{3}}{2}} f(x)\,dx$ is

- **(A)** $\frac{\pi}{3} - \frac{1}{4}$
- **(B)** $\frac{\pi}{3} - \frac{\sqrt{3}}{4}$ ✅
- **(C)** $\frac{\pi}{6} - \frac{\sqrt{3}}{4}$
- **(D)** $\frac{\pi}{6} - \frac{\sqrt{3}}{2}$

**Answer:** B

**Solution:**

I.F. $= e^{\int \frac{x}{x^2 - 1}dx} = e^{\frac{1}{2}\ln(1 - x^2)} = \sqrt{1 - x^2}$

$y\sqrt{1 - x^2} = \int \frac{x^4 + 2x}{\sqrt{1 - x^2}} \times \sqrt{1 - x^2}\,dx$

$y\sqrt{1 - x^2} = \frac{x^5}{5} + x^2 + c$

$0 = 0 + 0 + c$

$y = \frac{x^5}{5\sqrt{1 - x^2}} + \frac{x^2}{\sqrt{1 - x^2}}$

$\int_{-\frac{\sqrt{3}}{2}}^{\frac{\sqrt{3}}{2}} \frac{x^5}{5\sqrt{1 - x^2}}dx + \int_{-\frac{\sqrt{3}}{2}}^{\frac{\sqrt{3}}{2}} \frac{x^2}{\sqrt{1 - x^2}}dx$

$0 + 2(-1)\int_0^{\frac{\sqrt{3}}{2}} \frac{1 - x^2 - 1}{\sqrt{1 - x^2}}dx$

$-2\left[\int_0^{\frac{\sqrt{3}}{2}} \sqrt{1 - x^2}\,dx - \int_0^{\frac{\sqrt{3}}{2}} \frac{1}{\sqrt{1 - x^2}}dx\right]$

$-2\left[\frac{x}{2}\sqrt{1 - x^2} + \frac{1}{2}\sin^{-1}x - \sin^{-1}x\right]_0^{\frac{\sqrt{3}}{2}}$

$-2\left[\frac{\sqrt{3}}{4} \times \frac{1}{2} - \frac{\pi}{6}\right]$

$= \frac{\pi}{3} - \frac{\sqrt{3}}{4}$


---

## Q11 · Conic Sections · OK · PDF page 8

The acute angle between the pair of tangents drawn to the ellipse $2x^2 + 3y^2 = 5$ from the point $(1, 3)$ is

- **(A)** $\tan^{-1}\left(\frac{16}{7\sqrt{5}}\right)$
- **(B)** $\tan^{-1}\left(\frac{24}{7\sqrt{5}}\right)$ ✅
- **(C)** $\tan^{-1}\left(\frac{32}{7\sqrt{5}}\right)$
- **(D)** $\tan^{-1}\left(\frac{3 + 8\sqrt{5}}{35}\right)$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q12 · Conic Sections · OK · PDF page 8

The equation of a common tangent to the parabolas $y = x^2$ and $y = -(x - 2)^2$ is

- **(A)** $y = 4(x - 2)$
- **(B)** $y = 4(x - 1)$ ✅
- **(C)** $y = 4(x + 1)$
- **(D)** $y = 4(x + 2)$

**Answer:** B

**Solution:**

Let equation of tangent to $y = x^2$ be

$tx = y + at^2 \Rightarrow tx = y + \frac{t^2}{4}$

$\left(y = tx - \frac{t^2}{4}\right)$

Solving with $y = -(x - 2)^2$

$\Rightarrow tx - \frac{t^2}{4} = -(x - 2)^2$

$\Rightarrow x^2 + (t - 4)x - \frac{t^2}{4} + 4 = 0$

$\because D = 0$

$\Rightarrow (t - 4)^2 - 4\left(4 - \frac{t^2}{4}\right) = 0$

$\Rightarrow (t - 4)^2 + (t^2 - 16) = 0$

$\Rightarrow (t - 4)^2 + (t + 4)(t - 4) = 0$

$\Rightarrow (t - 4)((t - 4 + t + 4)) = 0$

$\Rightarrow t = 4$ or $0$

common tangent $\Rightarrow y = 4x - 4$


---

## Q13 · Conic Sections · NEEDS_REVIEW · PDF page 9

Let the abscissae of the two points P and Q on a circle be the roots of $x^2 - 4x - 6 = 0$ and the ordinates of P and Q be the roots of $y^2 + 2y - 7 = 0$. If PQ is a diameter of the circle $x^2 + y^2 + 2ax + 2by + c = 0$, then the value of $(a + b - c)$ is


**Answer:** 12 (± 0)

> ⚠️ Options are missing from the source PDF (only the key, option A, and the working are printed), so the question is entered as a numerical answer. The answer 12 is verified (circle on PQ as diameter: x^2 + y^2 - 4x + 2y - 13 = 0, so a = -2, b = 1, c = -13). To do: copy the four options from the official 26 Jul 2022 Shift 2 paper and make it an MCQ with the option equal to 12 (option A).

**Solution:**

Equation of circle with PQ as diameter is $x^2 + y^2 - 4x + 2y - 13 = 0$

$\Rightarrow 2a = -4,\ 2b = 2,\ c = -13$

$\Rightarrow a = -2,\ b = 1$ and $c = -13$

So, $a + b - c = -2 + 1 + 13 = 12$


---

## Q14 · Conic Sections · OK · PDF page 9

If the line $x - 1 = 0$ is a directrix of the hyperbola $kx^2 - y^2 = 6$, then the hyperbola passes through the point

- **(A)** $(-2\sqrt{5}, 6)$
- **(B)** $(-\sqrt{5}, 3)$
- **(C)** $(\sqrt{5}, -2)$ ✅
- **(D)** $(2\sqrt{5}, 3\sqrt{6})$

**Answer:** C

**Solution:**

Directrix $\Rightarrow x = 1$

hyperbola $kx^2 - y^2 = 6 \Rightarrow \frac{x^2}{(6/k)} - \frac{y^2}{6} = 1$

where $k > 0$

$a^2 = \frac{6}{k},\ b^2 = 6$

$e = \sqrt{1 + \frac{6}{\frac{6}{k}}} = \sqrt{1 + k}$

directrix $\Rightarrow x = \frac{a}{e} \Rightarrow x = \frac{\sqrt{6/k}}{\sqrt{1 + k}}$

$\Rightarrow \frac{\sqrt{6/k}}{\sqrt{1 + k}} = 1 \Rightarrow \sqrt{\frac{6}{k}} = \sqrt{1 + k}$

$\Rightarrow \frac{6}{k} = 1 + k \Rightarrow k^2 + k - 6 = 0$

$\Rightarrow k = 2$

Hyperbola $\Rightarrow 2x^2 - y^2 = 6$


---

## Q15 · Vector Algebra · OK · PDF page 10

A vector $\vec{a}$ is parallel to the line of intersection of the plane determined by the vectors $\hat{i},\ \hat{i} + \hat{j}$ and the plane determined by the vectors $\hat{i} - \hat{j},\ \hat{i} + \hat{k}$. The obtuse angle between $\vec{a}$ and the vector $\vec{b} = \hat{i} - 2\hat{j} + 2\hat{k}$ is

- **(A)** $\frac{3\pi}{4}$ ✅
- **(B)** $\frac{2\pi}{3}$
- **(C)** $\frac{4\pi}{5}$
- **(D)** $\frac{5\pi}{6}$

**Answer:** A

**Solution:**

Normal of first plane

$\vec{n}_1 = (\hat{i} + \hat{j}) \times \hat{i} = -\hat{k}$

Normal of second plane

$\vec{n}_2 = (\hat{i} - \hat{j}) \times (\hat{i} + \hat{k}) = -\hat{i} - \hat{j} + \hat{k}$

Line of intersection lies along $\vec{n}_1 \times \vec{n}_2$

$\Rightarrow -\hat{k} \times (-\hat{i} - \hat{j} + \hat{k})$

$= -\hat{i} + \hat{j}$

If $\theta$ is the angle between $\vec{a}$ and $\vec{b}$ then

$\cos\theta = \left|\frac{\vec{a} \cdot \vec{b}}{|\vec{a}||\vec{b}|}\right| = \left|\frac{(-\hat{i} + \hat{j}) \cdot (\hat{i} - 2\hat{j} + 2\hat{k})}{\sqrt{2} \cdot 3}\right|$

$\cos\theta = \frac{1}{\sqrt{2}}$


---

## Q16 · Inverse Trigonometric Functions · OK · PDF page 11

If $0 \lt x \lt \frac{1}{\sqrt{2}}$ and $\frac{\sin^{-1}x}{\alpha} = \frac{\cos^{-1}x}{\beta}$, then a value of $\sin\left(\frac{2\pi\alpha}{\alpha + \beta}\right)$ is

- **(A)** $4\sqrt{1 - x^2}\,(1 - 2x^2)$
- **(B)** $4x\sqrt{1 - x^2}\,(1 - 2x^2)$ ✅
- **(C)** $2x\sqrt{1 - x^2}\,(1 - 4x^2)$
- **(D)** $4\sqrt{1 - x^2}\,(1 - 4x^2)$

**Answer:** B

**Solution:**

$\because \frac{\sin^{-1}x}{\alpha} = \frac{\cos^{-1}x}{\beta} = \frac{\sin^{-1}x + \cos^{-1}x}{\alpha + \beta} = \frac{\pi}{2(\alpha + \beta)}$

$\Rightarrow \sin^{-1}x = \frac{\pi\alpha}{2(\alpha + \beta)}$

$\Rightarrow \sin\frac{\pi\alpha}{\alpha + \beta} = x$

$\Rightarrow \sin\frac{\pi\alpha}{\alpha + \beta} = 2\sin\frac{\pi\alpha}{2(\alpha + \beta)}\cos\frac{\pi\alpha}{2(\alpha + \beta)}$

$\Rightarrow \sin\frac{2\pi\alpha}{\alpha + \beta} = 2\left(2x\sqrt{1 - x^2}\right)\sqrt{1 - \left(4x^2(1 - x^2)\right)}$

$= 4x\sqrt{1 - x^2}\sqrt{1 - 4x^2 + 4x^4} = 4x\,(1 - 2x^2)\sqrt{1 - x^2}$


---

## Q17 · Sets · OK · PDF page 11

Negation of the Boolean expression $p \Leftrightarrow (q \Rightarrow p)$ is

- **(A)** $(\sim p) \wedge q$
- **(B)** $p \wedge (\sim q)$
- **(C)** $(\sim p) \vee (\sim q)$
- **(D)** $(\sim p) \wedge (\sim q)$ ✅

**Answer:** D

> ⚠️ The taxonomy has no Mathematical Reasoning chapter, so this question is filed under Sets.

**Solution:**

$\sim(p \Leftrightarrow (q \Rightarrow p))$

$\equiv p \Leftrightarrow \sim(q \Rightarrow p)$

$\equiv p \Leftrightarrow (q \wedge \sim p)$

$\equiv (p \Rightarrow (q \wedge \sim p)) \wedge ((q \wedge \sim p) \Rightarrow p)$

$\equiv (\sim p \vee (q \wedge \sim p)) \wedge ((\sim q \vee p) \vee p)$

$\equiv ((\sim p \vee q) \wedge \sim p) \wedge (\sim q \vee p)$

$\equiv \sim p \wedge (\sim q \vee p)$

$\equiv (\sim p \wedge \sim q) \vee (\sim p \wedge p)$

$\equiv (\sim p \wedge \sim q) \vee c$

$\equiv (\sim p \wedge \sim q)$


---

## Q18 · Probability · OK · PDF page 12

Let $X$ be a binomially distributed random variable with mean 4 and variance $\frac{4}{3}$. Then, $54\,P(X \le 2)$ is equal to

- **(A)** $\frac{73}{27}$
- **(B)** $\frac{146}{27}$ ✅
- **(C)** $\frac{146}{81}$
- **(D)** $\frac{126}{81}$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q19 · Integrals · OK · PDF page 13

The integral $\displaystyle\int \frac{\left(1 - \frac{1}{\sqrt{3}}\right)(\cos x - \sin x)}{\left(1 + \frac{2}{\sqrt{3}}\sin 2x\right)}\,dx$ is equal to

- **(A)** $\frac{1}{2}\log_e\left|\frac{\tan\left(\frac{x}{2} + \frac{\pi}{12}\right)}{\tan\left(\frac{x}{2} + \frac{\pi}{6}\right)}\right| + C$ ✅
- **(B)** $\frac{1}{2}\log_e\left|\frac{\tan\left(\frac{x}{2} + \frac{\pi}{6}\right)}{\tan\left(\frac{x}{2} + \frac{\pi}{3}\right)}\right| + C$
- **(C)** $\log_e\left|\frac{\tan\left(\frac{x}{2} + \frac{\pi}{6}\right)}{\tan\left(\frac{x}{2} + \frac{\pi}{12}\right)}\right| + C$
- **(D)** $\frac{1}{2}\log_e\left|\frac{\tan\left(\frac{x}{2} - \frac{\pi}{12}\right)}{\tan\left(\frac{x}{2} - \frac{\pi}{6}\right)}\right| + C$

**Answer:** A

> ⚠️ NTA (A) and Resonance (D) disagree. Differentiating option A gives back the integrand exactly (checked at several x), while option D's derivative does not match, so A is correct.

**Solution:**

*No solution in the source.*


---

## Q20 · Application of Integrals · OK · PDF page 14

The area bounded by the curves $y = |x^2 - 1|$ and $y = 1$ is

- **(A)** $\frac{2}{3}(\sqrt{2} + 1)$
- **(B)** $\frac{4}{3}(\sqrt{2} - 1)$
- **(C)** $2(\sqrt{2} - 1)$
- **(D)** $\frac{8}{3}(\sqrt{2} - 1)$ ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2022-07-26-s2-mat-q20/1.png" alt="Graph of y = |x^2 - 1| and the line y = 1, meeting at x = -root 2 and x = root 2; the regions between the curve and the line are hatched, the curve touching the x-axis at -1 and 1">

Area $2\left[\sqrt{2} \times 1 - \left[\int_0^1 (1 - x^2)\,dx + \int_1^{\sqrt{2}} (x^2 - 1)\,dx\right]\right]$

$2\left[\sqrt{2} - \left[\left(x - \frac{x^3}{3}\right)_0^1 + \left(\frac{x^3}{3} - x\right)_1^{\sqrt{2}}\right]\right]$

$2\left[\sqrt{2} - \left(\left(\frac{2}{3}\right) + \sqrt{2}\left(\frac{2}{3} - 1\right) + \frac{2}{3}\right)\right]$

$2\left[\sqrt{2} - \frac{4}{3} + \frac{\sqrt{2}}{3}\right]$

$2\left(\frac{4}{3}\sqrt{2} - \frac{4}{3}\right) = \frac{8}{3}(\sqrt{2} - 1)$


---

## Q21 · Sets · OK · PDF page 14

Let $A = \{1, 2, 3, 4, 5, 6, 7\}$ and $B = \{3, 6, 7, 9\}$. Then the number of elements in the set $\{C \subseteq A : C \cap B \ne \phi\}$ is \_\_\_\_\_\_\_\_


**Answer:** 112 (± 0)

**Solution:**

Total $= 2^7$

$C \cap B = \phi \Rightarrow 2^4$

Total $- (C \cap B = \phi)$

$2^7 - 2^4 = 128 - 16 = 112$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 15

The largest value of $a$, for which the perpendicular distance of the plane containing the lines $\vec{r} = (\hat{i} + \hat{j}) + \lambda(\hat{i} + a\hat{j} - \hat{k})$ and $\vec{r} = (\hat{i} + \hat{j}) + \mu(-\hat{i} + \hat{j} - a\hat{k})$ from the point $(2, 1, 4)$ is $\sqrt{3}$, is \_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

> ⚠️ The quoted NTA key (20) and Resonance (2) disagree. Solving gives a^2 + 2a - 8 = 0, so a = 2 or -4 and the largest value is 2; at a = 20 the distance is 15/sqrt(363), not sqrt(3). No solution was printed; a short one is added.

**Solution:**

Both lines pass through $(1, 1, 0)$. Normal to the plane: $(\hat{i} + a\hat{j} - \hat{k}) \times (-\hat{i} + \hat{j} - a\hat{k}) = (1 + a)\left((1 - a)\hat{i} + \hat{j} + \hat{k}\right)$

Plane: $(1 - a)(x - 1) + (y - 1) + z = 0$

Distance from $(2, 1, 4)$: $\frac{|(1 - a) + 4|}{\sqrt{(1 - a)^2 + 2}} = \sqrt{3}$

$\Rightarrow (5 - a)^2 = 3(a^2 - 2a + 3) \Rightarrow a^2 + 2a - 8 = 0 \Rightarrow a = 2$ or $-4$

Largest value of $a = 2$


---

## Q23 · Permutations and Combinations · OK · PDF page 15

Numbers are to be formed between 1000 and 3000, which are divisible by 4, using the digits 1, 2, 3, 4, 5 and 6 without repetition of digits. Then the total number of such numbers is \_\_\_\_\_\_\_\_.


**Answer:** 30 (± 0)

**Solution:**

12, 16, 24, 32, 36, 52, 56, 64

Three-digit numbers: the last two digits can be 24, 32, 36, 52, 56, 64, and the first digit can be chosen in 3 ways, so $3 \times 6 = 18$

Four-digit numbers starting with 2: the last two digits can be 16, 36, 56, 64, and the third digit can be chosen in 3 ways, so $1 \times 1 \times 3 \times 4 = 12$

Total = 30


---

## Q24 · Sequences and Series · OK · PDF page 15

If $\displaystyle\sum_{k=1}^{10} \frac{k}{k^4 + k^2 + 1} = \frac{m}{n}$, where $m$ and $n$ are co-prime, then $m + n$ is equal to


**Answer:** 166 (± 0)

**Solution:**

$S = \sum_{k=1}^{10}\left(\frac{k}{(k^2 + k + 1)(k^2 - k + 1)}\right)$

$= \frac{1}{2}\sum_{k=1}^{10}\left(\frac{1}{k^2 - k + 1} - \frac{1}{k^2 + k + 1}\right)$

$= \frac{1}{2}\left[\left(\frac{1}{1} - \frac{1}{3}\right) + \left(\frac{1}{3} - \frac{1}{7}\right) + \ldots + \left(\frac{1}{91} - \frac{1}{111}\right)\right] = \frac{1}{2}\left(1 - \frac{1}{111}\right) = \frac{55}{111}$

$m = 55,\ n = 111$

$m + n = 166$


---

## Q25 · Trigonometric Functions · OK · PDF page 16

If the sum of solutions of the system of equations $2\sin^2\theta - \cos 2\theta = 0$ and $2\cos^2\theta + 3\sin\theta = 0$ in the interval $[0, 2\pi]$ is $k\pi$, then $k$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

*No solution in the source.*


---

## Q26 · Statistics · OK · PDF page 16

The mean and standard deviation of 40 observations are 30 and 5 respectively. It was noticed that two of these observations 12 and 10 were wrongly recorded. If $\sigma$ is the standard deviation of the data after omitting the two wrong observations from the data, then $38\sigma^2$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 238 (± 0)

**Solution:**

$\bar{x}_1 = 30,\ \sigma_1 = 5$

$\frac{\Sigma x_i}{40} = 30 \Rightarrow \Sigma x_i = 1200$

$\sigma^2 = 25 \Rightarrow \frac{\Sigma x_i^2}{40} - 30^2 = 25$

$\Rightarrow \Sigma x_i^2 = 37000$

New sum $= 1200 - 10 - 12 = 1178$

New mean $= \frac{1178}{38} = 31$

New $\Sigma x^2 = 37000 - 100 - 144 = 36756$

New S.D. $\sigma = \sqrt{\frac{36756}{38} - (31)^2}$

$\Rightarrow 38\sigma^2 = 36756 - 38(31)^2$

$36756 - 36518 = 238$


---

## Q27 · Three Dimensional Geometry · OK · PDF page 16

The plane passing through the line $L: lx - y + 3(1 - l)z = 1,\ x + 2y - z = 2$ and perpendicular to the plane $3x + 2y + z = 6$ is $3x - 8y + 7z = 4$. If $\theta$ is the acute angle between the line $L$ and the $y$-axis, then $415\cos^2\theta$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 125 (± 0)

> ⚠️ No solution is printed, and Resonance's own answer is left blank; NTA's answer is used.

**Solution:**

*No solution in the source.*


---

## Q28 · Differential Equations · OK · PDF page 17

Suppose $y = y(x)$ be the solution curve to the differential equation $\frac{dy}{dx} - y = 2 - e^{-x}$ such that $\lim_{x \to \infty} y(x)$ is finite. If $a$ and $b$ are respectively the $x$- and $y$- intercepts of the tangent to the curve at $x = 0$, then the value of $a - 4b$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 3 (± 0)

> ⚠️ The working prints the slope at x = 0 as -3/2; it is -1/2, as the tangent equation that follows uses. The answer is unaffected.

**Solution:**

$\frac{dy}{dx} - y = 2 - e^{-x}$

I.F. $= e^{\int -1\,dx} = e^{-x}$

solution of differential equation is

$ye^{-x} = \int (2 - e^{-x})e^{-x}\,dx$

$= \int (2e^{-x} - e^{-2x})\,dx$

$ye^{-x} = -2e^{-x} + \frac{1}{2}e^{-2x} + c$

$y = -2 + \frac{1}{2}e^{-x} + ce^{x}$

as $x \to \infty$, $f(x)$ is finite $\Rightarrow c = 0 \Rightarrow y = -2 + \frac{1}{2}e^{-x}$

$\left.\frac{dy}{dx}\right|_{(x=0)} = -\frac{1}{2}e^{-x} = -\frac{3}{2}$

equation of tangent $y + \frac{3}{2} = -\frac{1}{2}(x - 0)$

$\frac{1}{2}x + y = -\frac{3}{2}$

$\frac{x}{-3} + \frac{y}{-3/2} = 1$

$a - 4b = -3 + 6 = 3$


---

## Q29 · Sequences and Series · OK · PDF page 17

Different A.P.'s are constructed with the first term 100, the last term 199, and integral common differences. The sum of the common differences of all such A.P.'s having at least 3 terms and at most 33 terms is \_\_\_\_\_\_\_\_.


**Answer:** 53 (± 0)

**Solution:**

$d_1 = \frac{199 - 100}{2} \notin I$

$d_2 = \frac{199 - 100}{3} = 33$

$d_3 = \frac{199 - 100}{4}$

$d_i = \frac{199 - 100}{i + 1}$ which is integer iff

$i = 2, 8, 10$

$\Rightarrow d_i = 33, 11, 9$

sum of $d_i = 33 + 11 + 9 = 53$


---

## Q30 · Matrices · OK · PDF page 18

The number of matrices $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, where $a, b, c, d \in \{-1, 0, 1, 2, 3, \ldots, 10\}$, such that $A = A^{-1}$, is \_\_\_\_\_\_\_\_.


**Answer:** 50 (± 0)

**Solution:**

$A = A^{-1}$

$A^2 = I \Rightarrow \begin{bmatrix} a^2 + bc & b(a + d) \\ c(a + d) & bc + d^2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$

$\Rightarrow a^2 + bc = 1;\ b(a + d) = 0;\ c(a + d) = 0$ and $bc + d^2 = 1$

$\Rightarrow a^2 - d^2 = 0 \Rightarrow a + d = 0$ or $a - d = 0$.

case I : $a + d = 0 \Rightarrow (a, d) = (-1, 1),\ (1, -1),\ (0, 0)$

(i) $(a, d) = (1, -1) \Rightarrow bc = 0$ so $(b, c) = 23$ pairs

(ii) $(a, d) = (-1, 1) \Rightarrow$ so $(b, c) = 23$ pairs

(iii) $(a, d) = (0, 0) \Rightarrow bc = 1 \Rightarrow 2$ pairs

case II : $a = d$ then $ab = 0$ & $ac = 0$

$a \ne 0$ then $b = c = 0$ and $a = d = \pm 1 \Rightarrow 2$ matrices

Total $\to 23 + 23 + 2 + 2 = 50$ matrices
