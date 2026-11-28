# 1 Feb 2024 Shift 1 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-02-01-s1/careerpoint_que_1733316107.pdf`


---

## Q61 · Complex Numbers and Quadratic Equations · OK · PDF page 18

Let $S = \{z \in \mathbb{C} : |z - 1| = 1 \text{ and } (\sqrt{2} - 1)(z + \bar{z}) - i(z - \bar{z}) = 2\sqrt{2}\}$. Let $z_1, z_2 \in S$ be such that $|z_1| = \max\limits_{z \in S}|z|$ and $|z_2| = \min\limits_{z \in S}|z|$. Then $\left|\sqrt{2}z_1 - z_2\right|^2$ equals :

- **(A)** 2 ✅
- **(B)** 4
- **(C)** 3
- **(D)** 1

**Answer:** A

**Solution:**

Let $z = x + iy$

$|z - 1| = 1 \Rightarrow |x + iy - 1| = 1$

$(x - 1)^2 + y^2 = 1$ ...(1)

$(\sqrt{2} - 1)(z + \bar{z}) - i(z - \bar{z}) = 2\sqrt{2}$ (Given)

$(\sqrt{2} - 1)(2x) - i(2iy) = 2\sqrt{2}$

$(\sqrt{2} - 1)x + y = \sqrt{2}$ ...(2)

Solving (1) and (2), we get

$(x - 1)^2 + (\sqrt{2} - (\sqrt{2} - 1)x)^2 = 1$

$(x^2 - 2x + 1) + 2 + (\sqrt{2} - 1)^2 x^2 - 2\sqrt{2}(\sqrt{2} - 1)x = 0$

$x^2(1 + (\sqrt{2} - 1)^2) + x(-2 - 2\sqrt{2}(\sqrt{2} - 1)) + 2 = 0$

$x^2(4 - 2\sqrt{2}) + x(2\sqrt{2} - 6) + 2 = 0$

$x^2(2 - \sqrt{2}) + x(\sqrt{2} - 3) + 1 = 0$

$\Rightarrow x = 1$ and $x = \frac{1}{2 - \sqrt{2}}$ ...(3)

When $x = 1, y = 1 \Rightarrow z_2 = 1 + i$

When $x = \frac{1}{2 - \sqrt{2}}, y = \sqrt{2} - \frac{1}{\sqrt{2}}$

$\Rightarrow z_1 = \left(1 + \frac{1}{\sqrt{2}}\right) + \frac{i}{\sqrt{2}}$

Now,

$\left|\sqrt{2}z_1 - z_2\right|^2 = \left|\left(\frac{1}{\sqrt{2}} + 1\right)\sqrt{2} + i - (1 + i)\right|^2 = (\sqrt{2})^2 = 2$


---

## Q62 · Complex Numbers and Quadratic Equations · OK · PDF page 18

Let $S = \{x \in \mathbb{R} : (\sqrt{3} + \sqrt{2})^x + (\sqrt{3} - \sqrt{2})^x = 10\}$. Then the number of elements in S is :

- **(A)** 2 ✅
- **(B)** 1
- **(C)** 4
- **(D)** 0

**Answer:** A

**Solution:**

$(\sqrt{3} + \sqrt{2})^x = t$

$t + \frac{1}{t} = 10$

$\Rightarrow t^2 - 10t + 1 = 0$

$\Rightarrow t = \frac{10 \pm \sqrt{96}}{2}$

$\Rightarrow t = 5 \pm 2\sqrt{6}$

$\Rightarrow (\sqrt{3} + \sqrt{2})^x = 5 \pm 2\sqrt{6}$

$\Rightarrow x = \pm 2$


---

## Q63 · Conic Sections · OK · PDF page 19

Let $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $a \gt b$ be an ellipse, whose eccentricity is $\frac{1}{\sqrt{2}}$ and the length of the latusrectum is $\sqrt{14}$. Then the square of the eccentricity of $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ is :

- **(A)** $\frac{3}{2}$ ✅
- **(B)** $\frac{5}{2}$
- **(C)** 3
- **(D)** $\frac{7}{2}$

**Answer:** A

**Solution:**

$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$, $a \gt b$

$e = \frac{1}{\sqrt{2}}$

$\Rightarrow 1 - \frac{b^2}{a^2} = \frac{1}{2}$

$\Rightarrow \frac{b^2}{a^2} = \frac{1}{2}$

Also, $\frac{2b^2}{a} = \sqrt{14}$

$\Rightarrow \frac{2b^2}{a^2} \times a = \sqrt{14}$

$\Rightarrow 2 \times \frac{1}{2} \times a = \sqrt{14}$

$\Rightarrow a = \sqrt{14}$

$\Rightarrow b^2 = 7$

Now, $\frac{x^2}{14} - \frac{y^2}{7} = 1$

$e_1^2 = 1 + \frac{b^2}{a^2}$

$e_1^2 = 1 + \frac{7}{14}$

$e_1^2 = \frac{3}{2}$


---

## Q64 · Conic Sections · OK · PDF page 19

For $0 \lt \theta \lt \pi/2$, if the eccentricity of the hyperbola $x^2 - y^2\text{cosec}^2\theta = 5$ is $\sqrt{7}$ times eccentricity of the ellipse $x^2\text{cosec}^2\theta + y^2 = 5$, then the value of $\theta$ is :

- **(A)** $\frac{\pi}{4}$
- **(B)** $\frac{5\pi}{12}$
- **(C)** $\frac{\pi}{3}$ ✅
- **(D)** $\frac{\pi}{6}$

**Answer:** C

**Solution:**

$x^2 - y^2\text{cosec}^2\theta = 5$

$\Rightarrow \frac{x^2}{5} - \frac{y^2}{5\sin^2\theta} = 1$

$e_H = \sqrt{1 + \sin^2\theta}$

and $x^2\text{cosec}^2\theta + y^2 = 5$

$\Rightarrow \frac{x^2}{5\sin^2\theta} + \frac{y^2}{5} = 1$

$e_E = \sqrt{1 - \sin^2\theta}$

$e_H = \sqrt{7}\,e_E$

$\sqrt{1 + \sin^2\theta} = \sqrt{7}\sqrt{1 - \sin^2\theta}$

$\Rightarrow 1 + \sin^2\theta = 7 - 7\sin^2\theta$

$\Rightarrow 8\sin^2\theta = 6$

$\Rightarrow \sin\theta = \frac{\sqrt{3}}{2}$

$\Rightarrow \theta = \frac{\pi}{3}$ $\left[\because 0 \lt \theta \lt \frac{\pi}{2}\right]$

So, option (3) is correct


---

## Q65 · Relations and Functions · OK · PDF page 20

Let $f : \mathbb{R} \to \mathbb{R}$ and $g : \mathbb{R} \to \mathbb{R}$ be defined as $f(x) = \begin{cases} \log_e x, & x \gt 0 \\ e^{-x}, & x \le 0 \end{cases}$ and $g(x) = \begin{cases} x, & x \ge 0 \\ e^x, & x \lt 0 \end{cases}$. Then, $g \circ f : \mathbb{R} \to \mathbb{R}$ is :

- **(A)** Neither one-one nor onto ✅
- **(B)** Onto but not one-one
- **(C)** Both one-one and onto
- **(D)** One-one but not onto

**Answer:** A

**Solution:**

Given $f(x) = \begin{cases} e^{-x}; & x \le 0 \\ \ln x; & x \gt 0 \end{cases}$

and $g(x) = \begin{cases} x; & x \ge 0 \\ e^x; & x \lt 0 \end{cases}$

then $g \circ f(x)$

$= g(f(x)) = \begin{cases} f(x); & f(x) \ge 0 \\ e^{f(x)}; & f(x) \lt 0 \end{cases}$

$= \begin{cases} e^{-x}; & x \le 0 \\ x; & 0 \lt x \lt 1 \\ \ln x; & x \ge 1 \end{cases}$

<img src="images/jeemain-2024-02-01-s1-mat-q65/1.png" alt="graph of g(f(x)): a decreasing curve from the upper left to the point (0, 1) on the y-axis, a straight segment from the open point (0, 0) to the open point (1, 1), and the logarithmic curve rising from the point (1, 0)">

$\therefore f(x)$ is neither one-one nor onto.


---

## Q66 · Statistics · OK · PDF page 20

Let the median and the mean deviation about the median of 7 observation 170, 125, 230, 190, 210, a, b be 170 and $\frac{205}{7}$ respectively. Then the mean deviation about the mean of these 7 observations is :

- **(A)** 31
- **(B)** 32
- **(C)** 28
- **(D)** 30 ✅

**Answer:** D

**Solution:**

Mean deviation about median $= \frac{0 + 45 + 60 + 20 + 40 + 170 - a + 170 - b}{7} = \frac{205}{7}$

$\Rightarrow a + b = 300$

Mean $= \frac{170 + 125 + 230 + 190 + 210 + a + b}{7} = 175$

Mean deviation about mean $= \frac{50 + 175 - a + 175 - b + 5 + 15 + 35 + 55}{7} = 30$


---

## Q67 · Inverse Trigonometric Functions · OK · PDF page 21

If $\tan A = \frac{1}{\sqrt{x(x^2 + x + 1)}}$, $\tan B = \frac{\sqrt{x}}{\sqrt{x^2 + x + 1}}$ and $\tan C = (x^{-3} + x^{-2} + x^{-1})^{1/2}$, $0 \lt A, B, C \lt \frac{\pi}{2}$, then $A + B$ is equal to :

- **(A)** $2\pi - C$
- **(B)** $C$ ✅
- **(C)** $\frac{\pi}{2} - C$
- **(D)** $\pi - C$

**Answer:** B

**Solution:**

$\tan A = \frac{1}{\sqrt{x(x^2 + x + 1)}}$, $\tan B = \frac{\sqrt{x}}{\sqrt{x^2 + x + 1}}$ and $\tan C = (x^{-3} + x^{-2} + x^{-1})^{1/2}$

$A = \tan^{-1}\left(\frac{1}{\sqrt{x(x^2 + x + 1)}}\right)$ and $B = \tan^{-1}\left(\frac{\sqrt{x}}{\sqrt{x^2 + x + 1}}\right)$


$$
A + B = \tan^{-1}\left(\frac{\frac{1 + x}{\sqrt{x(x^2 + x + 1)}}}{1 - \frac{1}{x^2 + x + 1}}\right) = \tan^{-1}\left(\frac{\frac{1 + x}{\sqrt{x(x^2 + x + 1)}}}{\frac{x^2 + x}{x^2 + x + 1}}\right)
$$



$$
= \tan^{-1}\left(\frac{1}{\sqrt{x(x^2 + x + 1)}} \times \frac{x^2 + x + 1}{x}\right) = \tan^{-1}\left(\frac{\sqrt{x^2 + x + 1}}{x^{3/2}}\right) = \tan^{-1}C
$$


$\therefore A + B = C$


---

## Q68 · Permutations and Combinations · OK · PDF page 21

If n is the number of ways five different employees can sit into four indistinguishable offices where any office may have any number of persons including zero, then n is equal to :

- **(A)** 43
- **(B)** 53
- **(C)** 47
- **(D)** 51 ✅

**Answer:** D

> ⚠️ Solution corrected: the factor 1/2! is missing from the 15 line in the source (15 is right)

**Solution:**

Since rooms are identical so we can distribute in following way

Offices (1), (2), (3), (4) hold:

0, 0, 0, 5 : 1 way = 1

0, 0, 1, 4 : $\frac{5!}{4!1!}$ ways = 5

0, 0, 2, 3 : $\frac{5!}{2!3!}$ ways = 10

0, 1, 1, 3 : $\frac{5!}{3!1!1!} \times \frac{1}{2!}$ = 10

0, 1, 2, 2 : $\frac{5!}{1!2!2!} \times \frac{1}{2!}$ = 15

1, 1, 1, 2 : $\frac{5!}{1!1!2!} \times \frac{1}{3!}$ = 10

$\therefore$ Total ways = 1 + 5 + 10 + 10 + 15 + 10 = 51


---

## Q69 · Determinants · OK · PDF page 22

If the system of equations

$2x + 3y - z = 5$

$x + \alpha y + 3z = -4$

$3x - y + \beta z = 7$

has infinitely many solutions, then $13\alpha\beta$ is equal to \_\_\_\_\_\_\_\_ .

- **(A)** 1220
- **(B)** 1110
- **(C)** 1120 ✅
- **(D)** 1210

**Answer:** C

**Solution:**

Given $2x + 3y - z = 5$

$x + \alpha y + 3z = -4$

$3x - y + \beta z = 7$


$$
\Delta_2 = \begin{vmatrix} 2 & -1 & 5 \\ 1 & 3 & -4 \\ 3 & \beta & 7 \end{vmatrix}
$$


$\Delta_2 = 2(21 + 4\beta) + 1(7 + 12) + 5(\beta - 9)$

$\Delta_2 = 42 + 8\beta + 19 + 5\beta - 45$

$\Delta_2 = 13\beta + 16$

$\Delta_2 = 0$

$\therefore \beta = -\frac{16}{13}$


$$
\Delta_3 = \begin{vmatrix} 2 & 3 & 5 \\ 1 & \alpha & -4 \\ 3 & -1 & 7 \end{vmatrix}
$$


$\Delta_3 = 2(7\alpha - 4) - 3(7 + 12) + 5(-1 - 3\alpha)$

$\Delta_3 = 14\alpha - 8 - 57 - 5 - 15\alpha$

$\Delta_3 = -\alpha - 70$

$\Delta_3 = 0$

$\alpha = -70$

$13\alpha\beta = (13)(-70)\left(\frac{-16}{13}\right) = +1120$


---

## Q70 · Probability · OK · PDF page 22

A bag contains 8 balls, whose colours are either white or black. 4 balls are drawn at random without replacement and it was found that 2 balls are white and other 2 balls are black. The probability that the bag contains equal number of white and black balls is :

- **(A)** $\frac{2}{5}$
- **(B)** $\frac{1}{7}$
- **(C)** $\frac{1}{5}$
- **(D)** $\frac{2}{7}$ ✅

**Answer:** D

> ⚠️ Solution corrected: the source prints the fifth term as 8C2 x 2C2 and the third denominator as 8C2; they should be 6C2 x 2C2 and 8C4 (values 15 and 36 are right)

**Solution:**

P(2W and 2B) = P(2B, 6W) $\times$ P(2W and 2B) + P(3B, 5W) $\times$ P(2W and 2B) + P(4B, 4W) $\times$ P(2W and 2B) + P(5B, 3W) $\times$ P(2W and 2B) + P(6B, 2W) $\times$ P(2W and 2B)


$$
= \frac{1}{9}\left(0 + 0 + \frac{{}^2C_2 \times {}^6C_2}{{}^8C_4} + \frac{{}^3C_2 \times {}^5C_2}{{}^8C_4} + \frac{{}^4C_2 \times {}^4C_2}{{}^8C_4} + \frac{{}^5C_2 \times {}^3C_2}{{}^8C_4} + \frac{{}^6C_2 \times {}^2C_2}{{}^8C_4} + 0 + 0\right)
$$



$$
= \frac{1}{9} \times \frac{1}{{}^8C_4}(15 + 30 + 36 + 30 + 15) = \frac{1}{9} \times \frac{1}{{}^8C_4} \times 126
$$



$$
P\left(\frac{4B \text{ and } 4W}{2W \text{ and } 2B}\right) = \frac{\frac{1}{9} \times \frac{{}^4C_2 \times {}^4C_2}{{}^8C_4}}{\frac{1}{9} \times \frac{1}{{}^8C_4} \times 126} = \frac{36}{126} = \frac{6}{21} = \frac{2}{7}
$$



---

## Q71 · Integrals · OK · PDF page 23

The value of the integral $\int_0^{\pi/4} \frac{x\,dx}{\sin^4(2x) + \cos^4(2x)}$ equals :

- **(A)** $\frac{\sqrt{2}\pi^2}{64}$
- **(B)** $\frac{\sqrt{2}\pi^2}{8}$
- **(C)** $\frac{\sqrt{2}\pi^2}{32}$ ✅
- **(D)** $\frac{\sqrt{2}\pi^2}{16}$

**Answer:** C

> ⚠️ Last step corrected: the source prints '2I = sqrt2 pi^2/32' (and writes y for u); the integral equals 2I = pi^2/(8 sqrt2), so I = sqrt2 pi^2/32, which is option (3)

**Solution:**

$\int_0^{\pi/4} \frac{x\,dx}{\sin^4(2x) + \cos^4(2x)}$

Take $I = \int_0^{\pi/4} \frac{x\,dx}{\sin^4(2x) + \cos^4(2x)}$

Let $2x = t$, $2\,dx = dt$, $dx = \frac{dt}{2}$


$$
I = \int_0^{\pi/2} \frac{\frac{t}{2} \cdot \frac{dt}{2}}{\sin^4 t + \cos^4 t}
$$



$$
I = \frac{1}{4}\int_0^{\pi/2} \frac{t\,dt}{\sin^4 t + \cos^4 t} = \frac{1}{4}\int_0^{\pi/2} \frac{\left(\frac{\pi}{2} - t\right)dt}{\sin^4(\pi/2 - t) + \cos^4(\pi/2 - t)} = \frac{1}{4}\int_0^{\pi/2} \frac{\left(\frac{\pi}{2} - t\right)}{\sin^4 t + \cos^4 t}dt
$$



$$
2I = \frac{1}{4}\int_0^{\pi/2} \frac{\frac{\pi}{2}}{\sin^4 t + \cos^4 t}dt
$$



$$
2I = \frac{\pi}{8}\int_0^{\pi/2} \frac{dt}{\sin^4 t + \cos^4 t}
$$



$$
2I = \frac{\pi}{8}\int_0^{\pi/2} \frac{\sec^4 t}{1 + \tan^4 t}dt
$$


Put $\tan t = y$, $\sec^2 t\,dt = dy$


$$
2I = \frac{\pi}{8}\int_0^\infty \frac{(1 + y^2)dy}{1 + y^4} = \frac{\pi}{8}\int_0^\infty \frac{1 + \frac{1}{y^2}}{y^2 + \frac{1}{y^2} - 2 + 2}dy
$$



$$
= \frac{\pi}{8}\int_0^\infty \frac{\left(1 + \frac{1}{y^2}\right)dy}{2 + \left(y - \frac{1}{y}\right)^2}
$$


Put $y - \frac{1}{y} = u$


$$
2I = \frac{\pi}{8}\int_{-\infty}^\infty \frac{du}{2 + u^2} = \frac{\pi}{8\sqrt{2}}\left[\tan^{-1}\frac{u}{\sqrt{2}}\right]_{-\infty}^\infty = \frac{\pi^2}{8\sqrt{2}}
$$


$\Rightarrow I = \frac{\sqrt{2}\pi^2}{32}$


---

## Q72 · Sequences and Series · OK · PDF page 24

Let 3, a, b, c be in A.P. and 3, a $-$ 1, b $+$ 1, c $+$ 9 be in G.P. Then, the arithmetic mean of a, b and c is :

- **(A)** −4
- **(B)** −1
- **(C)** 11 ✅
- **(D)** 13

**Answer:** C

**Solution:**

3, a, b, c be in A.P.

$a - 3 = b - a = c - b$

3, a $-$ 1, b $+$ 1, c $+$ 9 in G.P.

$\frac{a - 1}{3} = \frac{b + 1}{a - 1} = \frac{c + 9}{b + 1}$ $(a \ne 1, b \ne -1)$

$(a - 1)^2 = 3(b + 1)$

$a^2 + 1 - 2a = 3b + 3$

$a^2 - 8a + 7 = 0$

$(a - 1)(a - 7) = 0$

$a = 7$ as $a \ne 1$

$b = 2a - 3 = 14 - 3 = 11$

$c = 2b - a = 22 - 7 = 15$

Mean of a, b, c

$\frac{a + b + c}{3} = \frac{7 + 11 + 15}{3} = \frac{33}{3} = 11$


---

## Q73 · Application of Derivatives · OK · PDF page 24

If $5f(x) + 4f\left(\frac{1}{x}\right) = x^2 - 2$, $\forall x \ne 0$ and $y = 9x^2 f(x)$, then y is strictly increasing in :

- **(A)** $\left(-\infty, \frac{1}{\sqrt{5}}\right) \cup \left(0, \frac{1}{\sqrt{5}}\right)$
- **(B)** $\left(-\frac{1}{\sqrt{5}}, 0\right) \cup \left(0, \frac{1}{\sqrt{5}}\right)$
- **(C)** $\left(0, \frac{1}{\sqrt{5}}\right) \cup \left(\frac{1}{\sqrt{5}}, \infty\right)$
- **(D)** $\left(-\frac{1}{\sqrt{5}}, 0\right) \cup \left(\frac{1}{\sqrt{5}}, \infty\right)$ ✅

**Answer:** D

**Solution:**

$5f(x) + 4f(1/x) = x^2 - 2$ ...(1)

Replace x by $1/x$

$5f(1/x) + 4f(x) = \frac{1}{x^2} - 2$ ...(2)

Multiply equation (1) by 5 and multiply equation (2) by 4 and then subtract equation (2) from (1)

$25f(x) - 16f(x) = 5x^2 - 10 - \frac{4}{x^2} + 8$

$9f(x) = 5x^2 - \frac{4}{x^2} - 2$

$9f(x) = \frac{5x^4 - 4 - 2x^2}{x^2}$

$y = 9x^2 f(x)$

$y = 5x^4 - 2x^2 - 4$

$y' = 20x^3 - 4x$

Put $y' \gt 0$

$20x^3 - 4x \gt 0$

$5x^3 - x \gt 0$

$x(5x^2 - 1) \gt 0$

Sign scheme of $x(5x^2 - 1)$: $-$ before $-\frac{1}{\sqrt{5}}$, $+$ on $\left(-\frac{1}{\sqrt{5}}, 0\right)$, $-$ on $\left(0, \frac{1}{\sqrt{5}}\right)$, $+$ after $\frac{1}{\sqrt{5}}$

$x \in \left(-\frac{1}{\sqrt{5}}, 0\right) \cup \left(\frac{1}{\sqrt{5}}, \infty\right)$


---

## Q74 · Vector Algebra · OK · PDF page 25

Let $\vec{a} = -5\hat{i} + \hat{j} - 3\hat{k}$, $\vec{b} = \hat{i} + 2\hat{j} - 4\hat{k}$ and $\vec{c} = (((\vec{a} \times \vec{b}) \times \hat{i}) \times \hat{i}) \times \hat{i}$. Then $\vec{c} \cdot (-\hat{i} + \hat{j} + \hat{k})$ is equal to :

- **(A)** −10
- **(B)** −15
- **(C)** −12 ✅
- **(D)** −13

**Answer:** C

**Solution:**

$\vec{a} = -5\hat{i} + \hat{j} - 3\hat{k}$, $\vec{b} = \hat{i} + 2\hat{j} - 4\hat{k}$

$\vec{c} = (((\vec{a} \times \vec{b}) \times \hat{i}) \times \hat{i}) \times \hat{i}$

$= (((\vec{a} \cdot \hat{i})\vec{b} - (\vec{b} \cdot \hat{i})\vec{a}) \times \hat{i}) \times \hat{i}$

$= ((-5\vec{b} - \vec{a}) \times \hat{i}) \times \hat{i}$

$= (\vec{u} \times \hat{i}) \times \hat{i}$

$\{\vec{u} = -(5\vec{b} + \vec{a}) = 0 \cdot \hat{i} - 11\hat{j} + 23\hat{k}\}$

$= (\vec{u} \cdot \hat{i})\hat{i} - (\hat{i} \cdot \hat{i})\vec{u}$

$= 0 - \vec{u} = 0 \cdot \hat{i} + 11\hat{j} - 23\hat{k}$

$\vec{c} \cdot (-\hat{i} + \hat{j} + \hat{k}) = 0 + 11 - 23 = -12$


---

## Q75 · Matrices · OK · PDF page 25

If $A = \begin{bmatrix} \sqrt{2} & 1 \\ -1 & \sqrt{2} \end{bmatrix}$, $B = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$, $C = ABA^T$ and $X = A^T C^2 A$, then det X is equal to :

- **(A)** 243
- **(B)** 891
- **(C)** 729 ✅
- **(D)** 27

**Answer:** C

**Solution:**

$C = A \cdot B \cdot A^T \Rightarrow |C| = |A| \cdot |B| \cdot |A^T|$

$= |A|^2 \cdot |B|$ ...(i)

$X = A^T \cdot C^2 \cdot A \Rightarrow |X| = |A^T| \cdot |C|^2 \cdot |A|$

$= (|A| \cdot |C|)^2$ ...(ii)

From (i) and (ii)

$|X| = (|A| \cdot |A|^2 \cdot |B|)^2$

$= (|A|^3 \cdot |B|)^2$ ...(iii)

$|A| = \begin{vmatrix} \sqrt{2} & 1 \\ -1 & \sqrt{2} \end{vmatrix} = 2 + 1 = 3$ ...(iv)

$|B| = \begin{vmatrix} 1 & 0 \\ 1 & 1 \end{vmatrix} = 1$ ...(v)

From (iii), (iv) and (v)

$|X| = 729$


---

## Q76 · Application of Integrals · OK · PDF page 25

The area enclosed by the curves $xy + 4y = 16$ and $x + y = 6$ is equal to :

- **(A)** $32 - 30\log_e 2$
- **(B)** $30 - 32\log_e 2$ ✅
- **(C)** $30 - 28\log_e 2$
- **(D)** $28 - 30\log_e 2$

**Answer:** B

**Solution:**

$xy + 4y = 16$ ; $x + y = 6$

$y(x + 4) = 16$ ; $y = 6 - x$

$\Rightarrow (6 - x)(x + 4) = 16$

$\Rightarrow -x^2 + 2x + 24 = 16$

$\Rightarrow x^2 - 2x - 8 = 0$

$\Rightarrow x = 4, x = -2$

<img src="images/jeemain-2024-02-01-s1-mat-q76/1.png" alt="the curve y = 16/(x + 4) with vertical asymptote x = -2 and the line x + y = 6 crossing it at x = -2 and x = 4; the region between the line and the curve for x from -2 to 4 is hatched">

Area $= \int_{-2}^{4}\left[(6 - x) - \left(\frac{16}{x + 4}\right)\right]dx$

$= 30 - 32\ln 2$


---

## Q77 · Three Dimensional Geometry · OK · PDF page 26

If the shortest distance between the lines $\frac{x - \lambda}{-2} = \frac{y - 2}{1} = \frac{z - 1}{1}$ and $\frac{x - \sqrt{3}}{1} = \frac{y - 1}{-2} = \frac{z - 2}{1}$ is 1, then the sum of all possible values of $\lambda$ is :

- **(A)** 0
- **(B)** $2\sqrt{3}$ ✅
- **(C)** $3\sqrt{3}$
- **(D)** $-2\sqrt{3}$

**Answer:** B

**Solution:**

Shortest distance

$= \left|\frac{\vec{V}_1 \times \vec{V}_2}{|\vec{V}_1 \times \vec{V}_2|} \cdot \overrightarrow{AB}\right| = 1$

where $\vec{V}_1 = -2\hat{i} + \hat{j} + \hat{k}$, $\overrightarrow{AB} = (\lambda - \sqrt{3}, 2 - 1, 1 - 2)$

$\vec{V}_2 = \hat{i} - 2\hat{j} + \hat{k}$


$$
\vec{V}_1 \times \vec{V}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -2 & 1 & 1 \\ 1 & -2 & 1 \end{vmatrix} = 3\hat{i} + 3\hat{j} + 3\hat{k}
$$


$\Rightarrow \vec{V}_1 \times \vec{V}_2 = 3(\hat{i} + \hat{j} + \hat{k})$

$\Rightarrow |\vec{V}_1 \times \vec{V}_2| = 3\sqrt{3}$

$\Rightarrow \left|\frac{(\hat{i} + \hat{j} + \hat{k}) \cdot ((\lambda - \sqrt{3})\hat{i} + \hat{j} - \hat{k})}{\sqrt{3}}\right| = 1$

$|(\lambda - \sqrt{3}) + 1 - 1| = \sqrt{3}$

$\Rightarrow |\lambda - \sqrt{3}| = \sqrt{3}$

$\Rightarrow \lambda - \sqrt{3} = \sqrt{3}$ or $\lambda - \sqrt{3} = -\sqrt{3}$

$\Rightarrow \lambda = 2\sqrt{3}$ or 0

$\Rightarrow$ Sum of $\lambda = 2\sqrt{3}$


---

## Q78 · Continuity and Differentiability · OK · PDF page 27

Let $f : \mathbb{R} \to \mathbb{R}$ be define as :

$f(x) = \begin{cases} \frac{a - b\cos 2x}{x^2} & ; \; x \lt 0 \\ x^2 + cx + 2 & ; \; 0 \le x \le 1 \\ 2x + 1 & ; \; x \gt 1 \end{cases}$

If f is continuous every where in $\mathbb{R}$ and m is the number of points where f is NOT differentiable then $m + a + b + c$ equal :

- **(A)** 4
- **(B)** 2 ✅
- **(C)** 1
- **(D)** 3

**Answer:** B

**Solution:**

$f(x)$ is continuous $\forall x \in \mathbb{R}$

$\Rightarrow f(0) = f(0^-)$

$\Rightarrow 2 = \lim\limits_{x \to 0^-} \frac{a - b\cos 2x}{x^2}$

$\Rightarrow a - b = 0 \Rightarrow a = b$

$\lim\limits_{x \to 0^-} \frac{2b\sin 2x}{2x} = 2b = 2 \Rightarrow b = 1 = a$

Also $f(1) = f(1^+)$

$\Rightarrow 1 + c + 2 = 3$

$\Rightarrow c = 0$

$\Rightarrow f(x) = \begin{cases} \frac{1 - \cos 2x}{x^2} & , \; x \lt 0 \\ x^2 + 2 & , \; x \in [0, 1] \\ 2x + 1 & , \; x \gt 1 \end{cases}$

$f'(x) = \begin{cases} \frac{d}{dx}\left[2\left(\frac{\sin x}{x}\right)^2\right] & , \; x \lt 0 \\ 2x & , \; x \in [0, 1] \\ 2 & , \; x \gt 1 \end{cases}$

Differentiability at $x = 1$ holds

$\Rightarrow m = 0$

$m + a + b + c = 0 + 1 + 1 + 0 = 2$


---

## Q79 · Differential Equations · OK · PDF page 27

Let $y = y(x)$ be the solution of the differential equation $\frac{dy}{dx} = 2x(x + y)^3 - x(x + y) - 1$, $y(0) = 1$. Then $\left(\frac{1}{\sqrt{2}} + y\left(\frac{1}{\sqrt{2}}\right)\right)^2$ equals :

- **(A)** $\frac{2}{1 + \sqrt{e}}$
- **(B)** $\frac{3}{3 - \sqrt{e}}$
- **(C)** $\frac{1}{2 - \sqrt{e}}$ ✅
- **(D)** $\frac{4}{4 + \sqrt{e}}$

**Answer:** C

**Solution:**

$\frac{dy}{dx} = 2x(x + y)^3 - x(x + y) - 1$

Put $x + y = t$

$\Rightarrow \frac{dy}{dx} = \frac{dt}{dx} - 1$

$\frac{dt}{dx} - 1 = 2xt^3 - xt - 1$

$\Rightarrow \frac{dt}{2t^3 - t} = x\,dx$

$\int \frac{1}{2t^3 - t}dt = \int x\,dx$

$\Rightarrow \int \frac{t}{2t^4 - t^2}dt = \int x\,dx$

$t^2 = z$, $2t\,dt = dz$

$\frac{1}{2}\int \frac{dz}{2z^2 - z} = \int x\,dx$

$\ln\left|\frac{z - \frac{1}{2}}{z}\right| = x^2 + c$

$\ln\left|\frac{(x + y)^2 - \frac{1}{2}}{(x + y)^2}\right| = x^2 + c$

$y(0) = 1 \Rightarrow c = \ln\left(\frac{1}{2}\right)$

$\Rightarrow \frac{(x + y)^2 - \frac{1}{2}}{(x + y)^2} = e^{x^2} \times \frac{1}{2}$

$\frac{(x + y)^2 - \frac{1}{2}}{(x + y)^2} = \sqrt{e} \times \frac{1}{2}$ at $x = \frac{1}{\sqrt{2}}$

$\Rightarrow (x + y)^2 = \frac{1}{2 - \sqrt{e}}$


---

## Q80 · Conic Sections · OK · PDF page 28

Let $C : x^2 + y^2 = 4$ and $C' : x^2 + y^2 - 4\lambda x + 9 = 0$ be two circles. If the set of all values of $\lambda$ so that the circles C and C' intersect at two distinct points, is $\mathbb{R} - [a, b]$, then the point $(8a + 12, 16b - 20)$ lies on the curve :

- **(A)** $5x^2 - y = -11$
- **(B)** $x^2 + 2y^2 - 5x + 6y = 3$
- **(C)** $x^2 - 4y^2 = 7$
- **(D)** $6x^2 + y^2 = 42$ ✅

**Answer:** D

**Solution:**

$C : x^2 + y^2 = 4 \Rightarrow C(0, 0),\; r_1 = 2$

$C' : x^2 + y^2 - 4\lambda x + 9 = 0 \Rightarrow C'(2\lambda, 0),\; r_2 = \sqrt{4\lambda^2 - 9}$

$|r_1 - r_2| \lt CC' \lt |r_1 + r_2|$

$\left|2 - \sqrt{4\lambda^2 - 9}\right| \lt |2\lambda| \lt 2 + \sqrt{4\lambda^2 - 9}$

$|2\lambda| \gt \left|2 - \sqrt{4\lambda^2 - 9}\right|$

$\Rightarrow 4\lambda^2 \gt 4 + 4\lambda^2 - 9 - 4\sqrt{4\lambda^2 - 9}$

$4\sqrt{4\lambda^2 - 9} + 5 \gt 0 \Rightarrow \lambda \in \mathbb{R}$

$|2\lambda| \lt 2 + \sqrt{4\lambda^2 - 9}$

$\Rightarrow 4\lambda^2 \lt 4 + 4\lambda^2 - 9 + 4\sqrt{(4\lambda^2) - 9}$

$5 \lt 4\sqrt{4\lambda^2 - 9} \Rightarrow \lambda^2 \ge \frac{9}{4} \to$ Domain

$\frac{25}{16} \lt 4\lambda^2 - 9$

$\Rightarrow \lambda^2 \gt \frac{169}{64}$

$\lambda \in \left(-\infty, \frac{-13}{8}\right) \cup \left(\frac{13}{8}, \infty\right)$

$\lambda \in \mathbb{R} - \left[\frac{-13}{8}, \frac{13}{8}\right]$

$a = \frac{-13}{8},\; b = \frac{13}{8}$

$\Rightarrow (8a + 12, 16b - 20) = (-1, 6)$

$\Rightarrow 6(-1)^2 + (6)^2 = 42$


---

## Q81 · Differential Equations · OK · PDF page 29

If $x = x(t)$ is the solution of the differential equation $(t + 1)dx = (2x + (t + 1)^4)dt$, $x(0) = 2$, then, $x(1)$ equals \_\_\_\_\_\_ .


**Answer:** 14 (± 0)

**Solution:**

$(t + 1)dx = (2x + (t + 1)^4)dt$.

$\frac{dx}{dt} - \frac{2x}{(t + 1)} = (t + 1)^3$

$\text{IF} = e^{-\int \frac{2}{t + 1}dt} = \frac{1}{(t + 1)^2}$

$\frac{x}{(t + 1)^2} = \int (t + 1)\,dt$

$\frac{x}{(t + 1)^2} = \frac{t^2}{2} + t + C$

Now $x(0) = 2$

$\Rightarrow C = 2$

$\therefore x = \left(\frac{t^2}{2} + t + 2\right)(t + 1)^2$

$x(1) = \left(\frac{1}{2} + 1 + 2\right)(1 + 1)^2$

$= \frac{7}{2} \times 4 = 14$


---

## Q82 · Complex Numbers and Quadratic Equations · OK · PDF page 30

Let $P = \{z \in \mathbb{C} : |z + 2 - 3i| \le 1\}$ and $Q = \{z \in \mathbb{C} : z(1 + i) + \bar{z}(1 - i) \le -8\}$. Let in $P \cap Q$, $|z - 3 + 2i|$ be maximum and minimum at $z_1$ and $z_2$ respectively. If $|z_1|^2 + 2|z_2|^2 = \alpha + \beta\sqrt{2}$, where $\alpha, \beta$ are integers, then $\alpha + \beta$ equals \_\_\_\_\_\_\_\_ .


**Answer:** 36 (± 0)

**Solution:**

$P : (x + 2)^2 + (y - 3)^2 \le 1$

$\because (x + iy)(1 + i) + (x - iy)(1 - i) \le -8$

$2(x - y) \le -8$

$\Rightarrow Q : (x - y) \le -4$

<img src="images/jeemain-2024-02-01-s1-mat-q82/1.png" alt="circle (x + 2)^2 + (y - 3)^2 = 1 with centre C(-2, 3), cut by the line x - y + 4 = 0 at (-2, 2) and (-1, 3); the line from P(3, -2) through C meets the circle at A(z1) on the far side and B(z2) on the line">

$m_{CP} = -1$, $\text{eq}^n$ of line AP is $y = -x + 1$

$\Rightarrow |z - 3 + 2i|$ be maximum, when z is at point A.

$|z - 3 + 2i|$ be minimum when z is at point B.

A is intersection point of $(x + 2)^2 + (y - 3)^2 = 1$ and $y = -x + 1$

$\Rightarrow A\left(-2 - \frac{1}{\sqrt{2}}, 3 + \frac{1}{\sqrt{2}}\right)$

$\Rightarrow z_1 = \left(-2 - \frac{1}{\sqrt{2}}\right) + i\left(3 + \frac{1}{\sqrt{2}}\right)$

B is intersection point of $x - y + 4 = 0$ and $y = -x + 1$

$\Rightarrow B\left(-\frac{3}{2}, \frac{5}{2}\right) \Rightarrow z_2 = -\frac{3}{2} + \frac{5}{2}i$

$\Rightarrow |z_1|^2 + 2|z_2|^2 = 31 + 5\sqrt{2} \Rightarrow \alpha + \beta = 36$


---

## Q83 · Permutations and Combinations · OK · PDF page 30

The number of elements in the set $S = \{(x, y, z) : x, y, z \in \mathbb{Z},\; x + 2y + 3z = 42,\; x, y, z \ge 0\}$ equal \_\_\_\_\_\_ .


**Answer:** 169 (± 0)

**Solution:**

$x + 2y + 3z = 42$

$x, y, z \ge 0$

as

$z = 0$ : $x + 2y = 42 \Rightarrow 22$ cases

$z = 1$ : $x + 2y = 39 \Rightarrow 20$ cases

$z = 2$ : $x + 2y = 36 \Rightarrow 19$ cases

$z = 3$ : $x + 2y = 33 \Rightarrow 17$ cases

$z = 4$ : $x + 2y = 30 \Rightarrow 16$ cases

$z = 5$ : $x + 2y = 27 \Rightarrow 14$ cases

$z = 6$ : $x + 2y = 24 \Rightarrow 13$ cases

$z = 7$ : $x + 2y = 21 \Rightarrow 11$ cases

$z = 8$ : $x + 2y = 18 \Rightarrow 10$ cases

$z = 9$ : $x + 2y = 15 \Rightarrow 8$ cases

$z = 10$ : $x + 2y = 12 \Rightarrow 7$ cases

$z = 11$ : $x + 2y = 9 \Rightarrow 5$ cases

$z = 12$ : $x + 2y = 6 \Rightarrow 4$ cases

$z = 13$ : $x + 2y = 3 \Rightarrow 2$ cases

$z = 14$ : $x + 2y = 0 \Rightarrow 1$ case

169 cases.


---

## Q84 · Sequences and Series · OK · PDF page 31

Let 3, 7, 11, 15, ..., 403 and 2, 5, 8, 11, ..., 404 be two arithmetic progressions. Then the sum of the common terms in them, is equal to \_\_\_\_\_\_\_\_ .


**Answer:** 6699 (± 0)

**Solution:**

3, 7, 11, 15, ..., 403

2, 5, 8, 11, ..., 404.

So common term AP

11, 23, 35, ..., 395

$\Rightarrow 395 = 11 + (n - 1)12$

$\Rightarrow n = 33$

Sum $= \frac{33}{2}[2 \times 11 + (32)12]$

$= \frac{33}{2}[22 + 384]$

$= 6699$


---

## Q85 · Relations and Functions · OK · PDF page 31

Let $A = \{1, 2, 3, \ldots, 20\}$. Let $R_1$ and $R_2$ two relation on A such that

$R_1 = \{(a, b) : b \text{ is divisible by } a\}$

$R_2 = \{(a, b) : a \text{ is an integral multiple of } b\}$.

Then, number of elements in $R_1 - R_2$ is equal to \_\_\_\_\_\_ .


**Answer:** 46 (± 0)

**Solution:**

$S = \{1, 2, 3, \ldots, 20\}$

$R_1$ : $\{(1,1), (1,2), \ldots, (1,20),\; (2,2), (2,4), \ldots, (2,20),\; (3,3), (3,6), \ldots, (3,18),\; (4,4), (4,8), \ldots, (4,20),\; (5,5), (5,10), \ldots, (5,20),\; (6,6), (6,12), (6,18), (7,7), (7,14),\; (8,8), (8,16), (9,9), (9,18), (10,10), (10,20), (11,11), (12,12), \ldots, (20,20)\}$

$n(R_1) = 66$

$R_2$ : $\{a \text{ is integral multiple of } b\}$

$R_1 \cap R_2 : \{(1, 1), (2, 2), \ldots, (20, 20)\}$

$n(R_1 \cap R_2) = 20$

$n(R_1 - R_2) = 66 - 20 = 46$


---

## Q86 · Integrals · OK · PDF page 31

If $\int_{-\pi/2}^{\pi/2} \frac{8\sqrt{2}\cos x\,dx}{(1 + e^{\sin x})(1 + \sin^4 x)} = \alpha\pi + \beta\log_e(3 + 2\sqrt{2})$ where $\alpha, \beta$ are integers, then $\alpha^2 + \beta^2$ equals \_\_\_\_\_\_ .


**Answer:** 8 (± 0)

> ⚠️ In the source the argument of the second log is printed as (t - 1/t - sqrt2)/(t + 1/t + sqrt2); it is (t + 1/t - sqrt2)/(t + 1/t + sqrt2), as used in the next line

**Solution:**


$$
= \int_0^{\pi/2}\left\lbrace\frac{8\sqrt{2}\cos x}{(1 + e^{\sin x})(1 + \sin^4 x)} + \frac{8\sqrt{2}\cos x}{(1 + e^{-\sin x})(1 + \sin^4 x)}\right\rbrace dx
$$



$$
= 8\sqrt{2}\int_0^{\pi/2} \frac{\cos x}{1 + \sin^4 x}dx
$$


Let $\sin x = t$


$$
I = 8\sqrt{2}\int_0^1 \frac{dt}{1 + t^4}
$$



$$
= 4\sqrt{2}\int_0^1 \frac{\left(1 + \frac{1}{t^2}\right) - \left(1 - \frac{1}{t^2}\right)}{t^2 + \frac{1}{t^2}}dt
$$



$$
= 4\sqrt{2}\int_0^1 \frac{\left(1 + \frac{1}{t^2}\right)dt}{\left(t - \frac{1}{t}\right)^2 + 2} - 4\sqrt{2}\int_0^1 \frac{\left(1 - \frac{1}{t^2}\right)dt}{\left(t + \frac{1}{t}\right)^2 - 2}
$$



$$
= 4\sqrt{2} \cdot \frac{1}{\sqrt{2}}\left[\tan^{-1}\frac{t - \frac{1}{t}}{\sqrt{2}}\right]_0^1 - 4\sqrt{2} \cdot \frac{1}{2\sqrt{2}}\left[\log\left|\frac{t + \frac{1}{t} - \sqrt{2}}{t + \frac{1}{t} + \sqrt{2}}\right|\right]_0^1
$$



$$
= 2\pi - 2\log\left|\frac{2 - \sqrt{2}}{2 + \sqrt{2}}\right|
$$


$= 2\pi + 2\log(3 + 2\sqrt{2}) = \alpha\pi + \beta\log_e(3 + 2\sqrt{2})$

$\Rightarrow \alpha = 2, \beta = 2$

$\Rightarrow \alpha^2 + \beta^2 = 8$


---

## Q87 · Limits and Derivatives · OK · PDF page 32

Let $\{x\}$ denote the fractional part of x and $f(x) = \frac{\cos^{-1}(1 - \{x\}^2)\sin^{-1}(1 - \{x\})}{\{x\} - \{x\}^3}$, $x \ne 0$. If L and R respectively denotes the left hand limit and the right hand limit of $f(x)$ at $x = 0$, then $\frac{32}{\pi^2}(L^2 + R^2)$ is equal to \_\_\_\_\_\_ .


**Answer:** 18 (± 0)

**Solution:**

$\text{RHL} \Rightarrow \lim\limits_{x \to 0^+} \frac{\cos^{-1}(1 - x^2)\sin^{-1}(1 - x)}{x - x^3}$

$\Rightarrow \lim\limits_{x \to 0^+} \frac{\pi}{2} \cdot \frac{\cos^{-1}(1 - x^2)}{x}$

$= \frac{\pi}{2}\lim\limits_{x \to 0^+} \frac{-1}{\sqrt{1 - (1 - x^2)^2}}(-2x)$

$= \frac{\pi}{2}\lim\limits_{x \to 0^+} \frac{2x}{\sqrt{2x^2 - x^4}} = \pi\lim\limits_{x \to 0^+} \frac{x}{x\sqrt{2 - x^2}} = \frac{\pi}{\sqrt{2}} = R$

$\text{LHL} \Rightarrow \lim\limits_{x \to 0^-} \frac{\cos^{-1}(1 - (1 + x)^2)\sin^{-1}(1 - (1 + x))}{(1 + x)(1 - (1 + x)^2)} \Rightarrow \lim\limits_{x \to 0^-} \frac{\cos^{-1}(-x^2 - 2x) \cdot \sin^{-1}(-x)}{-x^2 - 2x}$

$= \frac{\pi}{2}\lim\limits_{x \to 0^-} \frac{-\sin^{-1}x}{-x(x + 2)} = \frac{\pi}{2} \times \frac{1}{2} = \frac{\pi}{4} = L$

Required value $= \frac{32}{\pi^2}(L^2 + R^2)$

$= \frac{32}{\pi^2}\left(\frac{\pi^2}{2} + \frac{\pi^2}{16}\right) = 18$


---

## Q88 · Binomial Theorem · OK · PDF page 33

If the coefficient of $x^{30}$ in the expansion of $\left(1 + \frac{1}{x}\right)^6 (1 + x^2)^7 (1 - x^3)^8$; $x \ne 0$ is $\alpha$, then $|\alpha|$ equals \_\_\_\_\_\_ .


**Answer:** 678 (± 0)

> ⚠️ Solution corrected: the source prints 6C1 x 7C3 in the second bracket and 6C4 x 7C7 is shown as 6C4 x 7C7 in the third; the terms that give 272 are 6C1 x 7C7, 6C3 x 7C6, 6C5 x 7C5

**Solution:**

Coefficient of $x^{30}$ in $\frac{(1 + x)^6(1 + x^2)^7(1 - x^3)^8}{x^6}$

$\Rightarrow$ Coefficient of $x^{36}$ in $(1 + x)^6(1 + x^2)^7(1 - x^3)^8$

$\Rightarrow$ General term $= {}^6C_{r_1}\,{}^7C_{r_2}\,{}^8C_{r_3}(-1)^{r_3}\,x^{r_1 + 2r_2 + 3r_3}$

$\Rightarrow r_1 + 2r_2 + 3r_3 = 36$

Then possible value of $r_1, r_2$ and $r_3$ are

$(r_1, r_2, r_3) = (0, 6, 8), (2, 5, 8), (4, 4, 8), (6, 3, 8)$ : ${}^8C_8 \times \left[{}^6C_0 \times {}^7C_6 + {}^6C_2 \times {}^7C_5 + {}^6C_4 \times {}^7C_4 + {}^6C_6 \times {}^7C_3\right]$

$(1, 7, 7), (3, 6, 7), (5, 5, 7)$ : $-\,{}^8C_7 \times \left[{}^6C_1 \times {}^7C_7 + {}^6C_3 \times {}^7C_6 + {}^6C_5 \times {}^7C_5\right]$

$(4, 7, 6), (6, 6, 6)$ : ${}^8C_6 \times \left[{}^6C_4 \times {}^7C_7 + {}^6C_6 \times {}^7C_6\right]$

$\therefore \alpha = 882 - 8 \times 272 + 28 \times 22$

$\alpha = -678$

$|\alpha| = 678$


---

## Q89 · Conic Sections · OK · PDF page 33

Let the line $L : \sqrt{2}x + y = \alpha$ pass through the point of the intersection P (in the first quadrant) of the circle $x^2 + y^2 = 3$ and the parabola $x^2 = 2y$. Let the line L touch two circles $C_1$ and $C_2$ of equal radius $2\sqrt{3}$. If the centres $Q_1$ and $Q_2$ of the circles $C_1$ and $C_2$ lie on the y-axis, then the square of the area of the triangle $PQ_1Q_2$ is equal to \_\_\_\_\_\_ .


**Answer:** 72 (± 0)

> ⚠️ In the source's figure the upper circle's radius is labelled 2 sqrt2; the text gives 2 sqrt3 (used in the working)

**Solution:**

Solving $x^2 + y^2 = 3$ and $x^2 = 2y$

$\Rightarrow y = 1$ or $y = -3$ (Rejected)

Then $P : (\sqrt{2}, 1) \Rightarrow \alpha = 3$

Let centre of $C_1$ or $C_2$ be $(0, \beta)$

If touches $\sqrt{2}x + y = 3$

<img src="images/jeemain-2024-02-01-s1-mat-q89/1.png" alt="two circles with centres Q1 (lower) and Q2 (upper) on the y-axis, both touched by a slanted line; P lies on that line to the right of the y-axis, with right-angle marks at the points of contact and the radius marked on each circle">

$\Rightarrow \left|\frac{\beta - 3}{\sqrt{2 + 1}}\right| = 2\sqrt{3}$

$\beta = 9$ or $\beta = -3$

Area of $\Delta PQ_1Q_2 = \frac{1}{2}\sqrt{2}\,|\beta_1 - \beta_2| = 6\sqrt{2}$

Required $= (6\sqrt{2})^2 = 72$


---

## Q90 · Three Dimensional Geometry · OK · PDF page 34

Let the line of the shortest distance between the lines $L_1 : \vec{r} = (\hat{i} + 2\hat{j} + 3\hat{k}) + \lambda(\hat{i} - \hat{j} + \hat{k})$ and $L_2 : \vec{r} = (4\hat{i} + 5\hat{j} + 6\hat{k}) + \mu(\hat{i} + \hat{j} - \hat{k})$ Intersect $L_1$ and $L_2$ at P and Q respectively. If $(\alpha, \beta, \gamma)$ is the mid point of the line segment PQ, then $2(\alpha + \beta + \gamma)$ is equal to \_\_\_\_\_\_ .


**Answer:** 21 (± 0)

> ⚠️ Solution corrected: the source prints the direction of L2 as (1, -1, 1) and equation (ii) as 3 mu + lambda = 3; with the question's direction (1, 1, -1) it is 3 mu + lambda = -3, which gives the printed P, Q and answer

**Solution:**

$L_1 \equiv \vec{r} = (1, 2, 3) + \lambda(1, -1, 1)$ $(\vec{r} = \vec{a}_1 + \lambda\vec{b}_1)$

$L_2 \equiv \vec{r} = (4, 5, 6) + \mu(1, 1, -1)$ $(\vec{r} = \vec{a}_2 + \lambda\vec{b}_2)$

$P \equiv (\lambda + 1, -\lambda + 2, \lambda + 3)$

$Q \equiv (\mu + 4, \mu + 5, -\mu + 6)$

$\overrightarrow{PQ} = (\mu - \lambda + 3, \mu + \lambda + 3, -\mu - \lambda + 3)$

$\overrightarrow{PQ} \cdot \vec{b}_1 = 0 \Rightarrow 3\lambda + \mu = 3$ ...(i)

$\overrightarrow{PQ} \cdot \vec{b}_2 = 0 \Rightarrow 3\mu + \lambda = -3$ ...(ii)

From (i) and (ii),

$P \equiv \left(\frac{5}{2}, \frac{1}{2}, \frac{9}{2}\right)$ & $Q \equiv \left(\frac{5}{2}, \frac{7}{2}, \frac{15}{2}\right)$

$\alpha = \frac{5}{2}, \beta = \frac{4}{2}, \gamma = \frac{12}{2}$

$2(\alpha + \beta + \gamma) = 21$
