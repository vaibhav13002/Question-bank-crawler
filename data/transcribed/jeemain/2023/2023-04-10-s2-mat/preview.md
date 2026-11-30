# 10 Apr 2023 Shift 2 · Maths

30 questions, 1 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2023/2023-04-10-s2/resonance_mathematics.pdf`


---

## Q1 · Vector Algebra · OK · PDF page 2

If the points P and Q are respectively the circumcenter and the orthocentre of a $\triangle ABC$, then $\overrightarrow{PA} + \overrightarrow{PB} + \overrightarrow{PC}$ is equal to

- **(A)** $\overrightarrow{QP}$
- **(B)** $2\overrightarrow{PQ}$
- **(C)** $\overrightarrow{PQ}$ ✅
- **(D)** $2\overrightarrow{QP}$

**Answer:** C

**Solution:**

Let position vectors of vertices $\triangle ABC$ be $A(\vec{a}),\ B(\vec{b})$ and $C(\vec{c})$

Now centroid $G\left(\frac{\vec{a} + \vec{b} + \vec{c}}{3}\right)$

Now if circumcentre and orthocentre of $\triangle ABC$ are $P(\vec{p})$ and $Q(\vec{q})$ then $G\left(\frac{2\vec{p} + \vec{q}}{3}\right)$

Now $\frac{2\vec{p} + \vec{q}}{3} = \frac{\vec{a} + \vec{b} + \vec{c}}{3}$

$2\vec{p} + \vec{q} = \vec{a} + \vec{b} + \vec{c}$ \_\_\_\_\_\_\_\_(1)

Now $\overrightarrow{PA} + \overrightarrow{PB} + \overrightarrow{PC} = \vec{a} - \vec{p} + \vec{b} - \vec{p} + \vec{c} - \vec{p}$

$= (2\vec{p} + \vec{q}) - 3\vec{p} = \vec{q} - \vec{p} = \overrightarrow{PQ}$


---

## Q2 · Sequences and Series · OK · PDF page 2

If $S_n = 4 + 11 + 21 + 34 + 50 + \ldots\ldots$ to $n$ terms, then $\frac{1}{60}(S_{29} - S_9)$ is equal to

- **(A)** 220
- **(B)** 226
- **(C)** 227
- **(D)** 223 ✅

**Answer:** D

**Solution:**

$S_n = 4 + 11 + 21 + 34 + 50 + \ldots\ldots$

Difference $\Rightarrow$ 7, 10, 13, 16

So, $T_n = 4 + \frac{n - 1}{2}\left(2 \times 7 + (n - 1 - 1)3\right) = \frac{3n^2 + 5n}{2}$

So, $S_n = \sum T_n = \frac{1}{2}\left(3\sum n^2 + 5\sum n\right)$

$= \frac{1}{2}\left(3 \cdot \frac{n(n + 1)(2n + 1)}{6} + 5\frac{n(n + 1)}{2}\right) = \frac{n(n + 1)(n + 3)}{2}$

So, $\frac{1}{60}(S_{29} - S_9)$

$= \frac{1}{60}\left(\frac{29 \cdot 30 \cdot 32}{2} - \frac{9 \cdot 10 \cdot 12}{2}\right) = 223$


---

## Q3 · Matrices · OK · PDF page 3

If $A = \frac{1}{5!6!7!}\begin{bmatrix} 5! & 6! & 7! \\ 6! & 7! & 8! \\ 7! & 8! & 9! \end{bmatrix}$, then $|\text{adj}(\text{adj}(2A))|$ is equal to

- **(A)** $2^8$
- **(B)** $2^{16}$ ✅
- **(C)** $2^{12}$
- **(D)** $2^{20}$

**Answer:** B

**Solution:**

$|A| = \frac{1}{5!6!7!} \times 5!6!7!\begin{vmatrix} 1 & 6 & 42 \\ 1 & 7 & 56 \\ 1 & 8 & 72 \end{vmatrix}$

$R_2 \to R_2 - R_1$ &amp; $R_3 \to R_3 - R_2$

$|A| = \begin{vmatrix} 1 & 6 & 42 \\ 0 & 1 & 14 \\ 0 & 1 & 16 \end{vmatrix} \Rightarrow |A| = 2$

$|\text{Adj}(\text{adj}(2A))| = |2A|^{(n-1)^2} = |2A|^4 = 2^{12}|A|^4 = 2^{16}$


---

## Q4 · Sets · OK · PDF page 3

The statement $\sim[p \vee (\sim(p \wedge q))]$ is equivalent to

- **(A)** $\sim(p \wedge q)$
- **(B)** $\sim(p \vee q)$
- **(C)** $(\sim(p \wedge q)) \wedge q$
- **(D)** $(p \wedge q) \wedge (\sim p)$ ✅

**Answer:** D

**Solution:**

$\sim[p \vee (\sim(p \wedge q))]$

$\sim p \wedge (p \wedge q)$


---

## Q5 · Permutations and Combinations · OK · PDF page 3

Eight persons are to be transported from city A to city B in three cars of different makes. If each car can accommodate at most three persons, then the number of ways, in which they can be transported, is

- **(A)** 1120
- **(B)** 1680 ✅
- **(C)** 3360
- **(D)** 560

**Answer:** B

> ⚠️ With at most 3 per car the only split is 3, 3, 2: choose which car gets 2 (3 ways) and then 8!/(3! 3! 2!) = 560 assignments, giving 1680 (option 2, confirmed by enumeration). NTA's 3360 double counts.

**Solution:**

The persons are split among the three cars as 3, 3, 2:

$\frac{8!}{3!\,3!\,2!\,2!} \cdot 3!$

$= 1680$


---

## Q6 · Conic Sections · OK · PDF page 3

Let a circle of radius 4 be concentric to the ellipse $15x^2 + 19y^2 = 285$. Then the common tangents are inclined to the minor axis of the ellipse at the angle

- **(A)** $\frac{\pi}{3}$ ✅
- **(B)** $\frac{\pi}{12}$
- **(C)** $\frac{\pi}{6}$
- **(D)** $\frac{\pi}{4}$

**Answer:** A

**Solution:**

<img src="images/jeemain-2023-04-10-s2-mat-q6/1.png" alt="A circle and an ellipse with the same centre at the origin, the circle slightly smaller than the ellipse in width; a common tangent line meets the x-axis on the left and makes the angle phi with it">

Equation of ellipse is $\frac{x^2}{19} + \frac{y^2}{15} = 1$ ...... (1)

and equation of circle is $x^2 + y^2 = 16$ ....... (2)

Let common tangent be $y = mx + \sqrt{19m^2 + 15}$

It's also tangent of circle (2). So

$\frac{\sqrt{19m^2 + 15}}{\sqrt{1 + m^2}} = 4 \Rightarrow m = \frac{1}{\sqrt{3}}$

$\Rightarrow \phi = \frac{\pi}{6}$

$\Rightarrow$ required angle $= \frac{\pi}{3}$


---

## Q7 · Binomial Theorem · OK · PDF page 4

Let the number $(22)^{2022} + (2022)^{22}$ leave the remainder $\alpha$ when divided by 3 and $\beta$ when divided by 7. Then $(\alpha^2 + \beta^2)$ is equal to :

- **(A)** 5 ✅
- **(B)** 20
- **(C)** 10
- **(D)** 13

**Answer:** A

**Solution:**

$(22)^{2022} + (2022)^{22}$

$(21 + 1)^{2022} + (2022)^{22}$

$= 21\lambda + 1 + 3\mu \Rightarrow \alpha = 1$

Now $(21 + 1)^{2022} + (2023 - 1)^{22}$

$= 21\lambda + 2023\mu + 2 \Rightarrow \beta = 2$

Now, $\alpha^2 + \beta^2 = 1 + 4 = 5$


---

## Q8 · Complex Numbers and Quadratic Equations · OK · PDF page 5

Let $S = \left\lbrace z = x + iy : \frac{2z - 3i}{4z + 2i} \text{ is real number}\right\rbrace$. Then which of the following is <u>NOT</u> correct ?

- **(A)** $(x, y) = \left(0, -\frac{1}{2}\right)$ ✅
- **(B)** $y + x^2 + y^2 \ne -\frac{1}{4}$
- **(C)** $x = 0$
- **(D)** $y \in \left(-\infty, -\frac{1}{2}\right) \cup \left(-\frac{1}{2}, \infty\right)$

**Answer:** A

**Solution:**

$\frac{2z - 3i}{4z + 2i} = \frac{2x + i(2y - 3)}{4x + i(4y + 2)}$ ...... (1)

$= \frac{\{2x + i(2y - 3)\}\{4x - i(4y + 2)\}}{16x^2 + (4y + 2)^2}$ is a real number

So $-2x(4y + 2) + 4x(2y - 3) = 0 \Rightarrow x = 0$

and $4y + 2 \ne 0$

$\Rightarrow y \in \left(-\infty, -\frac{1}{2}\right) \cup \left(-\frac{1}{2}, \infty\right)$

option (1) is not correct


---

## Q9 · Integrals · OK · PDF page 5

For $\alpha, \beta, \gamma, \delta \in \mathbb{N}$, if $\int\left(\left(\frac{x}{e}\right)^{2x} + \left(\frac{e}{x}\right)^{2x}\right)\log_e x\,dx = \frac{1}{\alpha}\left(\frac{x}{e}\right)^{\beta x} - \frac{1}{\gamma}\left(\frac{e}{x}\right)^{\delta x} + C$, where $e = \sum_{n=0}^{\infty}\frac{1}{n!}$ and $C$ is constant of integration, then $\alpha + 2\beta + 3\gamma - 4\delta$ is equal to

- **(A)** 4 ✅
- **(B)** -4
- **(C)** -8
- **(D)** 1

**Answer:** A

**Solution:**

Put $\left(\frac{x}{e}\right)^x = t$

So, $\ln t = x \cdot \ln\left(\frac{x}{e}\right) = x(\ln x - 1)$

$\Rightarrow \frac{dt}{t} = \ln x\,dx$

So, $\int\left(t^2 + \frac{1}{t^2}\right)\frac{dt}{t} = \int\left(t + \frac{1}{t^3}\right)dt$

$= \frac{t^2}{2} + \frac{t^{-2}}{-2} + C = \frac{1}{2}\left(t^2 - t^{-2}\right) + C$

$= \frac{1}{2}\left(\left(\frac{x}{e}\right)^{2x} - \left(\frac{e}{x}\right)^{2x}\right) + C = \frac{1}{\alpha}\left(\frac{x}{e}\right)^{\beta x} - \frac{1}{\gamma}\left(\frac{e}{x}\right)^{\delta x} + C \Rightarrow \alpha = 2,\ \beta = 2,\ \gamma = 2,\ \delta = 2$

$\Rightarrow \alpha + 2\beta + 3\gamma - 4\delta = 4$


---

## Q10 · Binomial Theorem · OK · PDF page 6

If the coefficients of $x$ and $x^2$ in $(1 + x)^p (1 - x)^q$ are 4 and $-5$ respectively, then $2p + 3q$ is equal to

- **(A)** 69
- **(B)** 60
- **(C)** 66
- **(D)** 63 ✅

**Answer:** D

**Solution:**

$(1 + x)^p (1 - x)^q = (1 + {}^pC_1 x + \ldots\ldots)(1 - {}^qC_1 x + \ldots\ldots)$

coefficient of $x^1 = {}^pC_1 - {}^qC_1 = p - q = 4$ ......(1)

coefficient of $x^2 = -{}^pC_1\,{}^qC_1 + {}^pC_2 + {}^qC_2$

$= -p \cdot q + \frac{p(p - 1)}{2} + \frac{q(q - 1)}{2} = -5 \Rightarrow (p - q)^2 - p - q = -10 \Rightarrow p + q = 26$ ......(2)

by (1) and (2) $\Rightarrow p = 15$ and $q = 11 \Rightarrow 2p + 3q = 63$


---

## Q11 · Relations and Functions · OK · PDF page 6

Let $A = \{2, 3, 4\}$ and $B = \{8, 9, 12\}$. Then the number of elements in the relation $R = \{((a_1, b_1), (a_2, b_2)) \in (A \times B, A \times B) : a_1$ divides $b_2$ and $a_2$ divides $b_1\}$ is :

- **(A)** 18
- **(B)** 36 ✅
- **(C)** 12
- **(D)** 24

**Answer:** B

**Solution:**

Case I: $a_1 = a_2 = 2 \Rightarrow b_1, b_2 \in \{8, 12\} \Rightarrow$ 4 elements

Case II: $a_1 = a_2 = 3 \Rightarrow b_1, b_2 \in \{9, 12\} \Rightarrow$ 4 elements

Case III: $a_1 = a_2 = 4 \Rightarrow b_1, b_2 \in \{8, 12\} \Rightarrow$ 4 elements

Case IV: $a_1 = 2, a_2 = 3 \Rightarrow b_1 \in \{9, 12\},\ b_2 \in \{8, 12\} \Rightarrow$ 4 elements

Case V: $a_1 = 3, a_2 = 2 \Rightarrow b_1 \in \{8, 12\},\ b_2 \in \{9, 12\} \Rightarrow$ 4 elements

Case VI: $a_1 = 2, a_2 = 4 \Rightarrow b_1 \in \{8, 12\},\ b_2 \in \{8, 12\} \Rightarrow$ 4 elements

Case VII: $a_1 = 4, a_2 = 2 \Rightarrow b_1 \in \{8, 12\},\ b_2 \in \{8, 12\} \Rightarrow$ 4 elements

Case VIII: $a_1 = 3, a_2 = 4 \Rightarrow b_1 \in \{8, 12\},\ b_2 \in \{9, 12\} \Rightarrow$ 4 elements

Case IX: $a_1 = 4, a_2 = 3 \Rightarrow b_1 \in \{9, 12\},\ b_2 \in \{8, 12\} \Rightarrow$ 4 elements

Total elements $= 4 \times 9 = 36$


---

## Q12 · Statistics · OK · PDF page 7

Let $\mu$ be the mean and $\sigma$ be the standard deviation of the distribution

<table><tr><th>x<sub>i</sub></th><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr><tr><th>f<sub>i</sub></th><td>$k + 2$</td><td>$2k$</td><td>$k^2 - 1$</td><td>$k^2 - 1$</td><td>$k^2 + 1$</td><td>$k - 3$</td></tr></table>

where $\sum f_i = 62$. If $[x]$ denotes the greatest integer $\le x$, then $[\mu^2 + \sigma^2]$ is equal to

- **(A)** 8 ✅
- **(B)** 7
- **(C)** 6
- **(D)** 9

**Answer:** A

**Solution:**

$\sum f_i = 3k^2 + 4k - 2 = 62$

$\Rightarrow 3k^2 + 4k - 64 = 0 \Rightarrow (3k + 16)(k - 4) = 0 \Rightarrow k = 4$

$\sigma^2 = \frac{\sum f_i x_i^2}{\sum f_i} - \mu^2$

$\sigma^2 + \mu^2 = \frac{\sum f_i x_i^2}{\sum f_i}$

$= \frac{29k^2 + 27k - 72}{62} = \frac{500}{62} = 8.06$

$[\sigma^2 + \mu^2] = 8$


---

## Q13 · Vector Algebra · OK · PDF page 7

Let $\vec{a} = 2\hat{i} + 7\hat{j} - \hat{k},\ \vec{b} = 3\hat{i} + 5\hat{k}$ and $\vec{c} = \hat{i} - \hat{j} + 2\hat{k}$. Let $\vec{d}$ be a vector which is perpendicular to both $\vec{a}$ and $\vec{b}$ and $\vec{c} \cdot \vec{d} = 12$. Then $(-\hat{i} + \hat{j} - \hat{k}) \cdot (\vec{c} \times \vec{d})$ is equal to

- **(A)** 48
- **(B)** 42
- **(C)** 44 ✅
- **(D)** 24

**Answer:** C

**Solution:**

$\vec{d} = \lambda(\vec{a} \times \vec{b})$

$\Rightarrow \vec{c} \cdot \vec{d} = \lambda[\vec{a}\,\vec{b}\,\vec{c}] = 12$

$\lambda\begin{vmatrix} 2 & 7 & -1 \\ 3 & 0 & 5 \\ 1 & -1 & 2 \end{vmatrix} = 12 \Rightarrow \lambda = 2 \Rightarrow \vec{d} = 2(\vec{a} \times \vec{b})$

Now $\vec{c} \times \vec{d} = 2[\vec{c} \times (\vec{a} \times \vec{b})] = 2[\vec{a}(\vec{c} \cdot \vec{b}) - \vec{b}(\vec{c} \cdot \vec{a})]$

$\Rightarrow \vec{c} \times \vec{d} = 2(47\hat{i} + 91\hat{j} + 22\hat{k})$

$\Rightarrow (-\hat{i} + \hat{j} - \hat{k}) \cdot (\vec{c} \times \vec{d}) = 2[-47 + 91 - 22] = 44$


---

## Q14 · Probability · OK · PDF page 7

Let a die be rolled $n$ times. Let the probability of getting odd numbers seven times be equal to the probability of getting odd numbers nine times. If the probability of getting even numbers twice is $\frac{k}{2^{15}}$, then $k$ is equal to :

- **(A)** 90
- **(B)** B
- **(C)** 60 ✅
- **(D)** 15

**Answer:** C

> ⚠️ The printed working ended with K = 16; corrected to K = 16C2/2 = 60 (option 3), matching the key. Option (2) is printed only as the letter 'B' in the source; it is not the answer.

**Solution:**

${}^nC_7\left(\frac{1}{2}\right)^7 \cdot \left(\frac{1}{2}\right)^{n - 7} = {}^nC_9\left(\frac{1}{2}\right)^9 \cdot \left(\frac{1}{2}\right)^{n - 9}$

So ${}^nC_7 = {}^nC_9$

So $n = 16$

So, Probability of getting even numbers twice $= {}^{16}C_2\left(\frac{1}{2}\right)^{16} = \frac{K}{2^{15}}$

So $K = \frac{{}^{16}C_2}{2} = \frac{120}{2} = 60$.


---

## Q15 · Conic Sections · OK · PDF page 8

Let A be the point $(1, 2)$ and B be any point on the curve $x^2 + y^2 = 16$. If the centre of the locus of the point P, which divides the line segment AB in the ratio 3 : 2 is the point $C(\alpha, \beta)$, then the length of the line segment AC is

- **(A)** $\frac{4\sqrt{5}}{5}$
- **(B)** $\frac{2\sqrt{5}}{5}$
- **(C)** $\frac{3\sqrt{5}}{5}$ ✅
- **(D)** $\frac{6\sqrt{5}}{5}$

**Answer:** C

**Solution:**

A $(1, 2)$, P $(h, k)$ dividing AB in the ratio 3 : 2, B $(4\cos\theta, 4\sin\theta)$

$h = \frac{12\cos\theta + 2}{5},\quad k = \frac{12\sin\theta + 4}{5}$

$5h - 2 = 12\cos\theta,\quad 5k - 4 = 12\sin\theta$

locus of point P is $(5x - 2)^2 + (5y - 4)^2 = 144$.

its centre : $C\left(\frac{2}{5}, \frac{4}{5}\right)$

$AC = \sqrt{\left(1 - \frac{2}{5}\right)^2 + \left(2 - \frac{4}{5}\right)^2} = \sqrt{\frac{9}{25} + \frac{36}{25}} = \sqrt{\frac{45}{25}} = \frac{3}{\sqrt{5}}$


---

## Q16 · Trigonometric Functions · OK · PDF page 8

Let $S = \left\lbrace x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right) : 9^{1 - \tan^2 x} + 9^{\tan^2 x} = 10\right\rbrace$ and $\beta = \sum_{x \in S}\tan^2\left(\frac{x}{3}\right)$, then $\frac{1}{6}(\beta - 14)^2$ is equal to

- **(A)** 8
- **(B)** 16
- **(C)** 32 ✅
- **(D)** 64

**Answer:** C

**Solution:**

$9^{1 - \tan^2 x} + 9^{\tan^2 x} = 10$

$\Rightarrow \frac{9}{y} + y = 10$ (where $9^{\tan^2 x} = y$)

So, $9 + y^2 = 10y$

$y^2 - 10y + 9 = 0$

$(y - 1)(y - 9) = 0$

So, $9^{\tan^2 x} = 1$ &amp; $9^{\tan^2 x} = 9$

$\tan^2 x = 0$ and $\tan^2 x = 1$

$x = 0$, $\tan x = 1$ or $\tan x = -1$, i.e. $x = \frac{\pi}{4}$ or $x = -\frac{\pi}{4}$

Now $\beta = \sum\tan^2\frac{x}{3} = \tan^2\frac{0}{3} + \tan^2\frac{\pi}{12} + \tan^2\frac{\pi}{12}$

$= 2\tan^2\frac{\pi}{12}$

$= 2(2 - \sqrt{3})^2$

$= 2(7 - 4\sqrt{3})$

$\beta = 14 - 8\sqrt{3} \Rightarrow \frac{1}{6}(\beta - 14)^2 = 32$


---

## Q17 · Application of Derivatives · OK · PDF page 9

Let $g(x) = f(x) + f(1 - x)$ and $f''(x) > 0,\ x \in (0, 1)$. If $g$ is decreasing in the interval $(0, \alpha)$ and increasing in the interval $(\alpha, 1)$ then $\tan^{-1}(2\alpha) + \tan^{-1}\left(\frac{1}{\alpha}\right) + \tan^{-1}\left(\frac{\alpha + 1}{\alpha}\right)$ is equal to

- **(A)** $\frac{3\pi}{4}$
- **(B)** $\frac{3\pi}{2}$
- **(C)** $\pi$ ✅
- **(D)** $\frac{5\pi}{4}$

**Answer:** C

> ⚠️ The question prints f'(x) > 0 but the working (and the problem) needs f''(x) > 0; typed as printed. The answer is unaffected.

**Solution:**

$g'(x) = f'(x) - f'(1 - x)$

If $x > 1 - x$

$\Rightarrow f'(x) > f'(1 - x)$ $\because f'(x)$ is strictly increasing

$\Rightarrow g'(x) > 0 \Rightarrow$ so $g(x)$ is increasing when $x > 1 - x \Rightarrow x > \frac{1}{2}$

$\Rightarrow \alpha = \frac{1}{2}$

similarly when $x < 1 - x \Rightarrow g(x)$ is decreasing

Now $\tan^{-1}(2\alpha) + \tan^{-1}\left(\frac{1}{\alpha}\right) + \tan^{-1}\left(\frac{\alpha + 1}{\alpha}\right)$

$= \tan^{-1}(1) + \tan^{-1}(2) + \tan^{-1}(3) = \pi$ ($\because 1 + 2 + 3 = 1 \cdot 2 \cdot 3$)


---

## Q18 · Three Dimensional Geometry · OK · PDF page 10

Let the line $\frac{x}{1} = \frac{6 - y}{2} = \frac{z + 8}{5}$ intersect the lines $\frac{x - 5}{4} = \frac{y - 7}{3} = \frac{z + 2}{1}$ and $\frac{x + 3}{6} = \frac{3 - y}{3} = \frac{z - 6}{1}$ at the points A and B respectively. Then the distance of the mid-point of the line segment AB from the plane $2x - 2y + z = 14$ is :

- **(A)** 3
- **(B)** $\frac{10}{3}$
- **(C)** 4 ✅
- **(D)** $\frac{11}{3}$

**Answer:** C

**Solution:**

Let $A(r, 6 - 2r, 5r - 8)$

So $\frac{r - 5}{4} = \frac{6 - 2r - 7}{3} = \frac{5r - 8 + 2}{1} \Rightarrow r = 1$

$\Rightarrow A(1, 4, -3)$

Similarly $B(r, 6 - 2r, 5r - 8)$

$\Rightarrow \frac{r + 3}{6} = \frac{2r - 3}{3} = \frac{5r - 14}{1}$

$\Rightarrow r = 3$

$\Rightarrow B(3, 0, 7)$

mid-point of AB is $M(2, 2, 2)$

$\therefore$ Distance of $M(2, 2, 2)$ from the plane $2x - 2y + z = 14$ is equal to $\left|\frac{2(2) - 2(2) + 2 - 14}{\sqrt{4 + 4 + 1}}\right| = 4$


---

## Q19 · Integrals · OK · PDF page 10

Let $f$ be continuous function satisfying $\int_0^{t^2}(f(x) + x^2)\,dx = \frac{4}{3}t^3,\ \forall t > 0$. Then $f\left(\frac{\pi^2}{4}\right)$ is equal to

- **(A)** $\pi\left(1 - \frac{\pi^3}{16}\right)$ ✅
- **(B)** $\pi^2\left(1 - \frac{\pi^2}{16}\right)$
- **(C)** $-\pi^2\left(1 + \frac{\pi^2}{16}\right)$
- **(D)** $-\pi\left(1 + \frac{\pi^3}{16}\right)$

**Answer:** A

**Solution:**

$\int_0^{t^2}(f(x) + x^2)\,dx = \frac{4}{3}t^3$

Diff. on both sides

$(f(t^2) + t^4)\,2t = 4t^2$

$f(t^2) = 2t - t^4$

Put $t = \pi/2$

$f(\pi^2/4) = 2 \times \frac{\pi}{2} - \frac{\pi^4}{16} = \pi - \frac{\pi^4}{16}$


---

## Q20 · Three Dimensional Geometry · OK · PDF page 11

Let the image of the point $P(1, 2, 6)$ in the plane passing through the points $A(1, 2, 0)$, $B(1, 4, 1)$ and $C(0, 5, 1)$ be $Q(\alpha, \beta, \gamma)$. Then $(\alpha^2 + \beta^2 + \gamma^2)$ is equal to

- **(A)** 65 ✅
- **(B)** 70
- **(C)** 62
- **(D)** 76

**Answer:** A

**Solution:**

equation of plane

$\begin{vmatrix} x - 1 & y - 2 & z - 0 \\ 1 - 1 & 4 - 2 & 1 - 0 \\ 0 - 1 & 5 - 2 & 1 - 0 \end{vmatrix} = 0$

$\Rightarrow x + y - 2z - 3 = 0$ ......... (1)

so image of $P(1, 2, 6)$ about the plane (1)

$\frac{\alpha - 1}{1} = \frac{\beta - 2}{1} = \frac{\gamma - 6}{-2} = -2\left(\frac{-12}{6}\right)$

$\Rightarrow \alpha = 5,\ \beta = 6,\ \gamma = -2$

$\Rightarrow \alpha^2 + \beta^2 + \gamma^2 = 65$


---

## Q21 · Trigonometric Functions · OK · PDF page 11

In the figure, $\theta_1 + \theta_2 = \frac{\pi}{2}$ and $\sqrt{3}\,(BE) = 4(AB)$. If the area of $\triangle CAB$ is $2\sqrt{3} - 3$ unit$^2$, when $\frac{\theta_2}{\theta_1}$ is the largest, then the perimeter (in unit) of $\triangle CED$ is equal to \_\_\_\_\_\_\_\_.

<img src="images/jeemain-2023-04-10-s2-mat-q21/1.png" alt="Right-angled figure: A is bottom-left and B bottom-right; AC rises vertically from A to C, and BE rises vertically from B to E, with D on BE so that CD is horizontal and meets BE at a right angle; the diagonal CB makes angle theta-1 with BA at B, and CE makes angle theta-2 with CD at C">


**Answer:** 6 (± 0)

**Solution:**

$\tan\theta_2 = \frac{DE}{CD} = \frac{BE - AC}{AB}$

$\tan\theta_2 = \frac{4}{\sqrt{3}} - \tan\theta_1 \Rightarrow \tan\theta_1 + \tan\theta_2 = \frac{4}{\sqrt{3}}$ ..... (1)

Now $\theta_1 + \theta_2 = \frac{\pi}{2} \Rightarrow \tan\theta_1\tan\theta_2 = 1$ ...... (2)

Let $\tan\theta_1 = m_1$ and $\tan\theta_2 = m_2$ and $\frac{\theta_2}{\theta_1}$ is the largest

So $m_1 + m_2 = \frac{4}{\sqrt{3}},\ m_1 m_2 = 1$

$\Rightarrow m_2 = \sqrt{3},\ m_1 = \frac{1}{\sqrt{3}}$

Now area of $\triangle CAB = \frac{1}{2}AB \cdot AB\tan 30^\circ = \sqrt{3}(2 - \sqrt{3}) \Rightarrow AB = 3 - \sqrt{3}$

Now perimeter of $\triangle CED = CD + DE + CE = AB + AB\tan 60^\circ + AB\sec 60^\circ$

$= AB(1 + \sqrt{3} + 2)$

$(3 - \sqrt{3})(3 + \sqrt{3}) = 6$


---

## Q22 · Three Dimensional Geometry · OK · PDF page 12

Let the foot of perpendicular from the point $A(4, 3, 1)$ on the plane $P : x - y + 2z + 3 = 0$ be $N$. If $B(5, \alpha, \beta),\ \alpha, \beta \in \mathbb{Z}$ is a point on plane $P$ such that the area of the triangle ABN is $3\sqrt{2}$, then $\alpha^2 + \beta^2 + \alpha\beta$ is equal to \_\_\_\_\_\_.


**Answer:** 7 (± 0)

**Solution:**

Distance of $A(4, 3, 1)$ from the plane $x - y + 2z + 3 = 0$ is $AN = \left|\frac{4 - 3 + 2 + 3}{\sqrt{1 + 1 + 4}}\right| = \sqrt{6}$

Area of $\triangle ABN = \frac{1}{2}AN \cdot BN = 3\sqrt{2}$

$\Rightarrow BN = 2\sqrt{3}$

So $AB = \sqrt{6 + 12} = 3\sqrt{2}$

$\because B(5, \alpha, \beta)$ lies on $x - y + 2z + 3 = 0$

$\Rightarrow \alpha = 8 + 2\beta$ ...... (1)

and $AB = 3\sqrt{2} \Rightarrow$

$1 + (3 - \alpha)^2 + (1 - \beta)^2 = 18$ ...... (2)

by (1) and (2)

$\alpha = 2,\ \beta = -3$ ($\because \alpha, \beta \in \mathbb{Z}$)

$\therefore \alpha^2 + \beta^2 + \alpha\beta = 7$


---

## Q23 · Determinants · OK · PDF page 12

Let $S$ be the set of values of $\lambda$, for which the system of equations $6\lambda x - 3y + 3z = 4\lambda^2,\ 2x + 6\lambda y + 4z = 1,\ 3x + 2y + 3\lambda z = \lambda$ has no solution. Then $12\sum_{\lambda \in S}|\lambda|$ is equal to \_\_\_\_\_\_.


**Answer:** 24 (± 0)

**Solution:**

$D = \begin{vmatrix} 6\lambda & -3 & 3 \\ 2 & 6\lambda & 4 \\ 3 & 2 & 3\lambda \end{vmatrix} = 0 \Rightarrow (\lambda - 1)(3\lambda + 2)(3\lambda + 1) = 0$

$\Rightarrow \lambda = \frac{-2}{3}, \frac{-1}{3}, 1$

for all values of $\lambda$ the given system of equations has no solution so $12\sum_{\lambda \in S}|\lambda| = 12\left(\frac{2}{3} + \frac{1}{3} + 1\right) = 24$


---

## Q24 · Differential Equations · BONUS · PDF page 13

Let the tangent at any point P on a curve passing through the points $(1, 1)$ and $\left(\frac{1}{10}, 100\right)$, intersect positive x-axis and y-axis at the point A and B respectively. If $PA : PB = 1 : k$ and $y = y(x)$ is the solution of the differential equation $e^{\frac{dy}{dx}} = kx + \frac{k}{2},\ y(0) = k$, then $4y(1) - 5\log_e 3$ is equal to \_\_\_\_\_\_.


**Answer:** 5.1 (± 0.1)

> ⚠️ The exact value is 4 + ln 3 ≈ 5.0986, which is not an integer, and the question does not ask for the nearest integer, so neither NTA's 6 nor Resonance's 5 is exact. Kept as a bonus with the value 4 + ln 3 ≈ 5.1.

**Solution:**

<img src="images/jeemain-2023-04-10-s2-mat-q24/1.png" alt="A curve with a point P on it; the tangent at P is drawn as a line cutting the positive y-axis at B above and the positive x-axis at A to the right">

tangent at $P(x, y)$

$Y - y = m(X - x)$

point at x axis $A\left(x - \frac{y}{m}, 0\right)$

point at y axis $B(0, y - mx)$

$\because P(x, y)$ divides AB in the ratio $1 : K$

So, $\frac{K\left(x - \frac{y}{m}\right)}{k + 1} = x \Rightarrow m + \frac{ky}{x} = 0$

$\Rightarrow \frac{dy}{dx} + \frac{ky}{x} = 0$

$\Rightarrow$ Solution is $x^k y = C$ .....(1)

$\because$ curve (1) is passing through $(1, 1)$ and $\left(\frac{1}{10}, 100\right)$

So, $C = 1,\ K = 2$

Now differential equation $e^{\frac{dy}{dx}} = kx + \frac{k}{2} \Rightarrow \frac{dy}{dx} = \ln(2x + 1)$

$\Rightarrow$ its solution is of the form

$y(x) = \left(x + \frac{1}{2}\right)\ln(2x + 1) - x + C$

Now $y(0) = C = K = 2$

$\therefore y(x) = \left(x + \frac{1}{2}\right)\ln(2x + 1) - x + 2 \Rightarrow 4y(1) = 4 + 6\ln 3$

Now $4y(1) - 5\ln 3 = 4 + \ln 3$

$= 5.0986\ldots$, which is not an integer.


---

## Q25 · Straight Lines · OK · PDF page 14

Let the equation of two adjacent sides of a parallelogram ABCD be $2x - 3y = -23$ and $5x + 4y = 23$. If the equation of its one diagonal AC is $3x + 7y = 23$ and the distance of A from the other diagonal is $d$, then $50d^2$ is equal to \_\_\_\_\_\_.


**Answer:** 529 (± 0)

> ⚠️ The printed figure labels the vertices only by their coordinates, (-4, 5) being printed as "(-4. 5)"; A is the vertex (-4, 5) on the diagonal AC, as the working's distance formula uses.

**Solution:**

<img src="images/jeemain-2023-04-10-s2-mat-q25/1.png" alt="Parallelogram with vertices (-1, 7) at the lower left, (3, 2) at the lower right, (-4, 5) at the top left and a fourth vertex at the top right; the sides 2x - 3y = -23 and 5x + 4y = 23 are marked, the dashed diagonal 3x + 7y = 23 joins (-4, 5) and (3, 2), and the other dashed diagonal passes through (-1, 7) and the centre M(-1/2, 7/2)">

equation of other diagonal joining points $(-1, 7)$ and $\left(-\frac{1}{2}, \frac{7}{2}\right)$ is $7x + y = 0$

So distance of A from the other diagonal $= d = \left|\frac{7 \times -4 + 5}{\sqrt{50}}\right|$

$\Rightarrow 50d^2 = (23)^2 = 529$


---

## Q26 · Permutations and Combinations · OK · PDF page 14

The sum of all the four-digit numbers that can be formed using all the digits 2, 1, 2, 3 is equal to \_\_\_\_\_.


**Answer:** 26664 (± 0)

**Solution:**

Sum of all 4 digit numbers

= sum of digit at unit place $\times 10^0$

+ sum of digit at tens place $\times 10^1$

+ sum of digit at hundred place $\times 10^2$

+ sum of digit at thousand place $\times 10^3$

$= \left(1 \times \frac{3!}{2!} + 2 \times 3! + 3 \times \frac{3!}{2!}\right)(10^0 + 10^1 + 10^2 + 10^3)$

$= 24 \times (1111)$

$= 26664$


---

## Q27 · Inverse Trigonometric Functions · OK · PDF page 15

If the domain of the function $f(x) = \sec^{-1}\left(\frac{2x}{5x + 3}\right)$ is $[\alpha, \beta) \cup (\gamma, \delta]$, then $|3\alpha + 10(\beta + \gamma) + 21\delta|$ is equal to \_\_\_\_\_\_.


**Answer:** 24 (± 0)

**Solution:**

$\frac{2x}{5x + 3} \le -1$ or $\frac{2x}{5x + 3} \ge 1$

$\frac{2x}{5x + 3} + 1 \le 0$ or $\frac{2x}{5x + 3} - 1 \ge 0$

$\frac{7x + 3}{5x + 3} \le 0$ or $\frac{3(x + 1)}{5x + 3} \le 0 \Rightarrow x \in [-1, -3/5) \cup (-3/5, -3/7]$

$\alpha = -1,\ \beta = -3/5,\ \gamma = -3/5,\ \delta = -3/7$

$\left|3(-1) + 10\left(-\frac{6}{5}\right) + 21\left(-\frac{3}{7}\right)\right| = |-3 - 12 - 9| = 24$


---

## Q28 · Application of Derivatives · OK · PDF page 15

Let the quadratic curve passing through the point $(-1, 0)$ and touching the line $y = x$ at $(1, 1)$ be $y = f(x)$. Then the x-intercept of the normal to the curve at the point $(\alpha, \alpha + 1)$ in the first quadrant is \_\_\_\_\_\_.


**Answer:** 11 (± 0)

> ⚠️ The printed working writes the curve as y - (x+1)(ax-b) (a missing equals sign) and the slope as 2ax + (a + b); the slope should be 2ax + (a - b), which still gives 3a - b = 1 at x = 1. The answer is unaffected.

**Solution:**

Let quadratic curve passing through $(-1, 0)$ is $y = (x + 1)(ax - b)$

$\Rightarrow y = ax^2 + (a - b)x - b$

so $\left(\frac{dy}{dx}\right)_{(1,1)} = \{2ax + (a + b)\}_{(1,1)}$

$= 3a - b = 1$ ...... (2)

and curve (1) is passing through $(1, 1)$ So $2(a - b) = 1$ ...... (3)

by (2) and (3) $a = \frac{1}{4},\ b = -\frac{1}{4}$

So curve $y = \frac{1}{4}x^2 + \frac{1}{2}x + \frac{1}{4}$ ..... (4)

now point $(\alpha, \alpha + 1)$ lies on curve (4) so $\alpha = 3$ (point $(\alpha, \alpha + 1)$ in the first quadrant)

normal to the curve (4) at the point $(3, 4) \Rightarrow x + 2y = 11$

$\Rightarrow$ its x intercept $= 11$


---

## Q29 · Sequences and Series · OK · PDF page 15

Suppose $a_1, a_2, 2, a_3, a_4$, be in an arithmetic co-geometric progression. If the common ratio of the corresponding geometric progression is 2 and the sum of all 5 terms of the arithmetic co-geometric progression is $\frac{49}{2}$, then $a_4$ is equal to \_\_\_\_\_\_.


**Answer:** 16 (± 0)

**Solution:**

$a_1 = a,\ a_2 = 2(a + d),\ 2 = 4(a + 2d),\ a_3 = 8(a + 3d),\ a_4 = 16(a + 4d)$

So $4(a + 2d) = 2$

$2a + 4d = 1$ ......(1)

Sum $= a + 2a + 2d + 4a + 8d + 8a + 24d + 16a + 64d$

$= 31a + 98d = \frac{49}{2}$ ........(2)

by equation (1) and (2) $\Rightarrow a = 0$ and $d = \frac{1}{4}$

So, $a_4 = 16(a + 4d) = 16$


---

## Q30 · Application of Integrals · OK · PDF page 16

If the area of the region $\{x, y : |x^2 - 2| \le y \le x\}$ is $A$, then $6A + 16\sqrt{2}$ is equal to \_\_\_\_\_\_.


**Answer:** 27 (± 0)

> ⚠️ In the printed figure the line is labelled "1 = x" (meaning y = x).

**Solution:**

$|x^2 - 2| \le y \le x$

<img src="images/jeemain-2023-04-10-s2-mat-q30/1.png" alt="Graph of the line y = x and the curve y = |x^2 - 2|: an arch above the x-axis between -sqrt2 and sqrt2 with maximum sqrt2 on the y-axis, and rising branches outside; the line y = x cuts the right branch at x = 2 (dashed vertical line x = 2) and the arch near x = 1 (marked x = 1)">

So Area $= \int_1^{\sqrt{2}}(x - (2 - x^2))\,dx + \int_{\sqrt{2}}^{2}(x - (x^2 - 2))\,dx$

$= \left[\frac{x^2}{2} - 2x + \frac{x^3}{3}\right]_1^{\sqrt{2}} + \left[\frac{x^2}{2} - \frac{x^3}{3} + 2x\right]_{\sqrt{2}}^2$

$= \left(1 - 2\sqrt{2} + \frac{2\sqrt{2}}{3}\right) - \left(\frac{1}{2} - 2 + \frac{1}{3}\right) + \left(2 - \frac{8}{3} + 4\right) - \left(1 - \frac{2\sqrt{2}}{3} + 2\sqrt{2}\right)$

$= 1 - \frac{4\sqrt{2}}{3} + \frac{7}{6} + \frac{10}{3} - 1 - \frac{4\sqrt{2}}{3}$

$A = \frac{9}{2} - \frac{8\sqrt{2}}{3}$  So $6A + 16\sqrt{2} = 27$
