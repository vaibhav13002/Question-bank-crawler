# 9 Apr 2024 Shift 2 · Maths

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2024/2024-04-09-s2/careerpoint_que_1733316015.pdf`


---

## Q61 · Limits and Derivatives · OK · PDF page 24

$\displaystyle\lim_{x \to 0} \dfrac{e - (1 + 2x)^{\frac{1}{2x}}}{x}$ is equal to :

- **(A)** $e$ ✅
- **(B)** $\dfrac{-2}{e}$
- **(C)** 0
- **(D)** $e - e^2$

**Answer:** A

**Solution:**

$\displaystyle\lim_{x \to 0} \dfrac{e - e^{\frac{1}{2x}\ln(1 + 2x)}}{x}$

$= \displaystyle\lim_{x \to 0} (-e)\,\dfrac{e^{\frac{\ln(1 + 2x)}{2x} - 1} - 1}{x}$

$= \displaystyle\lim_{x \to 0} (-e)\,\dfrac{\ln(1 + 2x) - 2x}{2x^2}$

$= (-e) \times (-1)\,\dfrac{4}{2 \times 2} = e$


---

## Q62 · Three Dimensional Geometry · OK · PDF page 25

Consider the line L passing through the points $(1, 2, 3)$ and $(2, 3, 5)$. The distance of the point $\left(\dfrac{11}{3}, \dfrac{11}{3}, \dfrac{19}{3}\right)$ from the line L along the line $\dfrac{3x - 11}{2} = \dfrac{3y - 11}{1} = \dfrac{3z - 19}{2}$ is equal to :

- **(A)** 3 ✅
- **(B)** 5
- **(C)** 4
- **(D)** 6

**Answer:** A

> ⚠️ The solution's D.R. line is garbled in print (the D.R. of AB is compared with the direction <2, 1, 2>); typed as printed.

**Solution:**

$\dfrac{x - 1}{2 - 1} = \dfrac{y - 2}{3 - 2} = \dfrac{z - 3}{5 - 3}$

$\Rightarrow \dfrac{x - 1}{1} = \dfrac{y - 2}{1} = \dfrac{z - 3}{2} = \lambda$

<img src="images/jeemain-2024-04-09-s2-mat-q62/1.png" alt="Two lines crossing at the point B. The line L passes through B; the second line passes through A(11/3, 11/3, 19/3) and B and has direction ratios 2/3, 1/3, 2/3, that is <2, 1, 2>">

$B(1 + \lambda, 2 + \lambda, 3 + 2\lambda)$

D.R. of $AB = \left\langle \dfrac{3\lambda - 8}{3}, \dfrac{3\lambda - 5}{3}, \dfrac{6\lambda - 10}{3} \right\rangle \equiv \left\langle \dfrac{5}{3}, \dfrac{8}{3}, \dfrac{13}{3} \right\rangle$

$\dfrac{3\lambda - 8}{3\lambda - 5} = \dfrac{2}{1} \Rightarrow 3\lambda - 8 = 6\lambda - 10$

$3\lambda = 2$

$\lambda = \dfrac{2}{3}$

$AB = \dfrac{\sqrt{36 + 9 + 36}}{3} = \dfrac{9}{3} = 3$


---

## Q63 · Differential Equations · OK · PDF page 25

Let $\displaystyle\int_0^x \sqrt{1 - (y'(t))^2}\,dt = \int_0^x y(t)\,dt,\ 0 \le x \le 3,\ y \ge 0,\ y(0) = 0$. Then at $x = 2$, $y'' + y + 1$ is equal to :

- **(A)** 1 ✅
- **(B)** 2
- **(C)** $\sqrt{2}$
- **(D)** $1/2$

**Answer:** A

**Solution:**

$\sqrt{1 - (y'(x))^2} = y(x)$

$1 - \left(\dfrac{dy}{dx}\right)^2 = y^2$

$\left(\dfrac{dy}{dx}\right)^2 = 1 - y^2$

$\dfrac{dy}{\sqrt{1 - y^2}} = dx$ or $\dfrac{dy}{\sqrt{1 - y^2}} = -dx$

$\Rightarrow \sin^{-1} y = x + c,\ \sin^{-1} y = -x + c$

$x = 0,\ y = 0 \Rightarrow c = 0$

$\sin^{-1} y = x$, as $y \ge 0$

$\sin x = y$

$\Rightarrow \dfrac{dy}{dx} = \cos x$

$\dfrac{d^2y}{dx^2} = -\sin x$

$\Rightarrow -\sin x + \sin x + 1 = 1$


---

## Q64 · Complex Numbers and Quadratic Equations · OK · PDF page 26

Let z be a complex number such that the real part of $\dfrac{z - 2i}{z + 2i}$ is zero. Then, the maximum value of $|z - (6 + 8i)|$ is equal to :

- **(A)** 12 ✅
- **(B)** $\infty$
- **(C)** 10
- **(D)** 8

**Answer:** A

**Solution:**

$\dfrac{z - 2i}{z + 2i} + \dfrac{\bar{z} + 2i}{\bar{z} - 2i} = 0$

$z\bar{z} - 2i\bar{z} - 2iz + 4(-1) + z\bar{z} + 2zi + 2\bar{z}i + 4(-1) = 0$

$\Rightarrow 2|z|^2 = 8 \Rightarrow |z| = 2$

$|z - (6 + 8i)|_{\text{maximum}} = 10 + 2 = 12$


---

## Q65 · Application of Integrals · OK · PDF page 26

The area (in square units) of the region enclosed by the ellipse $x^2 + 3y^2 = 18$ in the first quadrant below the line $y = x$ is :

- **(A)** $\sqrt{3}\pi + \dfrac{3}{4}$
- **(B)** $\sqrt{3}\pi$ ✅
- **(C)** $\sqrt{3}\pi - \dfrac{3}{4}$
- **(D)** $\sqrt{3}\pi + 1$

**Answer:** B

**Solution:**

$\dfrac{x^2}{18} + \dfrac{y^2}{6} = 1$

<img src="images/jeemain-2024-04-09-s2-mat-q65/1.png" alt="Ellipse centred at the origin with the line y = x drawn through it; the region in the first quadrant between the x-axis and the line y = x, up to the ellipse, is shaded with hatching">

$\dfrac{x^2}{18} + \dfrac{3x^2}{18} = 1 \Rightarrow 4x^2 = 18 \Rightarrow x^2 = \dfrac{9}{2}$

$\displaystyle\int_{3/\sqrt{2}}^{3\sqrt{2}} \dfrac{\sqrt{18 - x^2}}{\sqrt{3}}\,dx$

$= \dfrac{1}{\sqrt{3}}\left(\dfrac{x\sqrt{18 - x^2}}{2} + \dfrac{18}{2}\sin^{-1}\dfrac{x}{3\sqrt{2}}\right)_{3/\sqrt{2}}^{3\sqrt{2}}$

$= \dfrac{1}{\sqrt{3}}\left(9 \times \dfrac{\pi}{2} - \dfrac{3}{2\sqrt{2}} \times \dfrac{3\sqrt{3}}{\sqrt{2}} - 9 \times \dfrac{\pi}{6}\right)$

Required Area

$= \dfrac{1}{2} \times \dfrac{9}{2} + \left(\dfrac{18\pi}{6} - \dfrac{9\sqrt{3}}{4}\right)\dfrac{1}{\sqrt{3}}$

$= \sqrt{3}\pi$


---

## Q66 · Conic Sections · OK · PDF page 27

Let the foci of a hyperbola H coincide with the foci of the ellipse $E : \dfrac{(x - 1)^2}{100} + \dfrac{(y - 1)^2}{75} = 1$ and the eccentricity of the hyperbola H be the reciprocal of the eccentricity of the ellipse E. If the length of the transverse axis of H is $\alpha$ and the length of its conjugate axis is $\beta$, then $3\alpha^2 + 2\beta^2$ is equal to :

- **(A)** 242
- **(B)** 225 ✅
- **(C)** 237
- **(D)** 205

**Answer:** B

**Solution:**

<img src="images/jeemain-2024-04-09-s2-mat-q66/1.png" alt="Ellipse centred at (1, 1) with a hyperbola whose two branches pass through the foci of the ellipse; the foci are marked F2 on the left and F1 on the right, on the horizontal axis through the centre">

$e_1 = \sqrt{1 - \dfrac{75}{100}} = \dfrac{5}{10} = \dfrac{1}{2}$

$e_2 = 2$

$F_1(6, 1),\ F_2(-4, 1)$

$2ae_2 = 10 \Rightarrow a = \dfrac{5}{2} \Rightarrow 2a = 5$

$\Rightarrow \alpha = 5$

$4 = 1 + \dfrac{b^2}{a^2} \Rightarrow b^2 = 3a^2$

$b = \sqrt{3} \times \dfrac{5}{2}$

$\beta = 5\sqrt{3}$

$3\alpha^2 + 2\beta^2 = 3 \times 25 + 2 \times 25 \times 3$

$= 225$


---

## Q67 · Straight Lines · OK · PDF page 27

Two vertices of a triangle ABC are $A(3, -1)$ and $B(-2, 3)$, and its orthocentre is $P(1, 1)$. If the coordinates of the point C are $(\alpha, \beta)$ and the centre of the circle circumscribing the triangle PAB is $(h, k)$, then the value of $(\alpha + \beta) + 2(h + k)$ equals :

- **(A)** 51
- **(B)** 81
- **(C)** 5 ✅
- **(D)** 15

**Answer:** C

**Solution:**

<img src="images/jeemain-2024-04-09-s2-mat-q67/1.png" alt="Triangle ABC with C(alpha, beta) at the top, A(3, -1) at bottom left and B(-2, 3) at bottom right; the altitudes from the three vertices meet at the orthocentre P(1, 1); D is the foot of the altitude from C on AB">

$M_{AB} = \dfrac{4}{-5} \Rightarrow M_{DP} = \dfrac{5}{4}$

Equation of PC is $y - 1 = \dfrac{5}{4}(x - 1)$ $\ldots$(1)

$M_{AP} = \dfrac{2}{-2} \Rightarrow M_{BC} = +1$

Equation of BC is $y - 3 = (x + 2)$ $\ldots$(2)

On solving (1) and (2)

$x + 4 = \dfrac{5}{4}(x - 1) \Rightarrow 4x + 16 = 5x - 5 \Rightarrow \alpha = 21$

$\Rightarrow \beta = y = x + 5 = 26$

$\alpha + \beta = 47$

Equation of $\perp$ bisector of AP

$y - 0 = (x - 2)$ $\ldots$(3)

Equation of $\perp$ bisector of AB

$y - 1 = \dfrac{5}{4}\left(x - \dfrac{1}{2}\right)$ $\ldots$(4)

On solving (3) & (4)

$(x - 3)4 = 5x - \dfrac{5}{2}$

$x = \dfrac{-19}{2} = h$

$y = \dfrac{-23}{2} = k$

$\Rightarrow 2(h + k) = -42$


---

## Q68 · Statistics · OK · PDF page 28

If the variance of the frequency distribution is 160, then the value of $c \in N$ is

<table><tr><td>x</td><td>c</td><td>2c</td><td>3c</td><td>4c</td><td>5c</td><td>6c</td></tr><tr><td>f</td><td>2</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td></tr></table>

- **(A)** 5
- **(B)** 8
- **(C)** 7 ✅
- **(D)** 6

**Answer:** C

**Solution:**

<table><tr><td>x</td><td>c</td><td>2c</td><td>3c</td><td>4c</td><td>5c</td><td>6c</td></tr><tr><td>f</td><td>2</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td></tr></table>

$\bar{x} = \dfrac{(2 + 2 + 3 + 4 + 5 + 6)c}{7} = \dfrac{22c}{7}$

$\text{Var}(x) = \dfrac{c^2(2 + 2^2 + 3^2 + 4^2 + 5^2 + 6^2)}{7} - \left(\dfrac{22c}{7}\right)^2$

$= \dfrac{92c^2}{7} - c^2 \times \dfrac{484}{49}$

$= \dfrac{(644 - 484)c^2}{49} = \dfrac{160c^2}{49}$

$160 = \dfrac{160 \times c^2}{49} \Rightarrow c = 7$


---

## Q69 · Relations and Functions · OK · PDF page 29

Let the range of the function $f(x) = \dfrac{1}{2 + \sin 3x + \cos 3x},\ x \in \mathbb{R}$ be $[a, b]$. If $\alpha$ and $\beta$ are respectively the A.M. and the G.M. of a and b, then $\dfrac{\alpha}{\beta}$ is equal to :

- **(A)** $\sqrt{2}$ ✅
- **(B)** 2
- **(C)** $\sqrt{\pi}$
- **(D)** $\pi$

**Answer:** A

**Solution:**

$f(x) = \dfrac{1}{2 + \sin 3x + \cos 3x}$

$\left[\dfrac{1}{2 + \sqrt{2}}, \dfrac{1}{2 - \sqrt{2}}\right]$

$\dfrac{\alpha}{\beta} = \dfrac{a + b}{2\sqrt{ab}} = \dfrac{1}{2}\left(\sqrt{\dfrac{a}{b}} + \sqrt{\dfrac{b}{a}}\right)$

$= \dfrac{1}{2}\left(\sqrt{\dfrac{2 - \sqrt{2}}{2 + \sqrt{2}}} + \sqrt{\dfrac{2 + \sqrt{2}}{2 - \sqrt{2}}}\right)$

$= \dfrac{(2 - \sqrt{2}) + (2 + \sqrt{2})}{2 \times \sqrt{2}} = \sqrt{2}$


---

## Q70 · Vector Algebra · OK · PDF page 29

Between the following two statements :

<b>Statement-I :</b> Let $\vec{a} = \hat{i} + 2\hat{j} - 3\hat{k}$ and $\vec{b} = 2\hat{i} + \hat{j} - \hat{k}$. Then the vector $\vec{r}$ satisfying $\vec{a} \times \vec{r} = \vec{a} \times \vec{b}$ and $\vec{a} \cdot \vec{r} = 0$ is of magnitude $\sqrt{10}$.

<b>Statement-II :</b> In a triangle ABC, $\cos 2A + \cos 2B + \cos 2C \ge -\dfrac{3}{2}$.

- **(A)** Both Statement-I and Statement-II are incorrect
- **(B)** Statement-I is incorrect but Statement-II is correct ✅
- **(C)** Both Statement-I and Statement-II are correct
- **(D)** Statement-I is correct but Statement-II is incorrect

**Answer:** B

**Solution:**

$\vec{a} = \hat{i} + 2\hat{j} - 3\hat{k}$

$\vec{b} = 2\hat{i} + \hat{j} - \hat{k}$

$\vec{a} \times \vec{r} = \vec{a} \times \vec{b};\ \vec{a} \cdot \vec{r} = 0$

$\Rightarrow \vec{a} \times (\vec{r} - \vec{b}) = \vec{0}$

$\Rightarrow \vec{a} = \lambda(\vec{r} - \vec{b})$

$\vec{a} \cdot \vec{a} = \lambda(\vec{a} \cdot \vec{r} - \vec{a} \cdot \vec{b})$

$14 = -7\lambda \Rightarrow \lambda = -2$

$\dfrac{-\vec{a}}{2} = \vec{r} - \vec{b} \Rightarrow \vec{r} = \vec{b} - \dfrac{\vec{a}}{2}$

$= \dfrac{2\vec{b} - \vec{a}}{2} = \dfrac{3\hat{i} + \hat{k}}{2}$

Statement (I) is incorrect

$\cos 2A + \cos 2B + \cos 2C \ge -\dfrac{3}{2}$

$2A + 2B + 2C = 2\pi$

$\cos 2A + \cos 2B + \cos 2C$

$= -1 - 4\cos A \cdot \cos B \cdot \cos C$

$\ge -1 - 4 \times \dfrac{1}{2} \times \dfrac{1}{2} \times \dfrac{1}{2} = -\dfrac{3}{2}$

Statement (II) is correct.


---

## Q71 · Integrals · OK · PDF page 30

$\displaystyle\lim_{x \to \frac{\pi}{2}} \left( \dfrac{\displaystyle\int_{x^3}^{(\pi/2)^3} \left(\sin(2t^{1/3}) + \cos(t^{1/3})\right) dt}{\left(x - \dfrac{\pi}{2}\right)^2} \right)$ is equal to :

- **(A)** $\dfrac{9\pi^2}{8}$ ✅
- **(B)** $\dfrac{11\pi^2}{10}$
- **(C)** $\dfrac{3\pi^2}{2}$
- **(D)** $\dfrac{5\pi^2}{9}$

**Answer:** A

> ⚠️ The printed working has sign slips in the middle lines (the sin(2x) and sin x factors); the final answer 9π²/8 is correct and typed as printed.

**Solution:**

$\displaystyle\lim_{x \to \frac{\pi}{2}} \dfrac{0 - \{\sin(2x) + \cos(x)\} \cdot 3x^2}{2\left(x - \frac{\pi}{2}\right)}$

$= \displaystyle\lim_{x \to \frac{\pi}{2}} \dfrac{-\{2\sin x \cos x + \cos x\}\,3x^2}{2\left(x - \frac{\pi}{2}\right)}$

$= \displaystyle\lim_{x \to \frac{\pi}{2}} \left\{ \dfrac{2\sin x \sin\left(\frac{\pi}{2} - x\right)}{2\left(x - \frac{\pi}{2}\right)} + \dfrac{\sin\left(\frac{\pi}{2} - x\right)}{2\left(\frac{\pi}{2} - x\right)} \right\} 3x^2$

$= \left(1(1) + \dfrac{1}{2}\right) 3\left(\dfrac{\pi}{2}\right)^2 = \dfrac{9\pi^2}{8}$


---

## Q72 · Binomial Theorem · OK · PDF page 30

The sum of the coefficient of $x^{2/3}$ and $x^{-2/5}$ in the binomial expansion of $\left(x^{2/3} + \dfrac{1}{2}x^{-2/5}\right)^9$ is :

- **(A)** $21/4$ ✅
- **(B)** $69/16$
- **(C)** $63/16$
- **(D)** $19/4$

**Answer:** A

> ⚠️ The printed working writes (1/5)^5 for the first coefficient; it is (1/2)^5 (corrected).

**Solution:**

$T_{r+1} = {}^9C_r\,(x^{2/3})^{9 - r}\left(\dfrac{x^{-2/5}}{2}\right)^r$

$= {}^9C_r \left(\dfrac{1}{2}\right)^r (x)^{\left(6 - \frac{2r}{3} - \frac{2r}{5}\right)}$

for coefficient of $x^{2/3}$, put $6 - \dfrac{2r}{3} - \dfrac{2r}{5} = \dfrac{2}{3}$

$\Rightarrow r = 5$

$\therefore$ Coefficient of $x^{2/3}$ is $= {}^9C_5 \left(\dfrac{1}{2}\right)^5$

For coefficient of $x^{-2/5}$, put $6 - \dfrac{2r}{3} - \dfrac{2r}{5} = -\dfrac{2}{5}$

$\Rightarrow r = 6$

Coefficient of $x^{-2/5}$ is ${}^9C_6 \left(\dfrac{1}{2}\right)^6$

Sum $= {}^9C_5 \left(\dfrac{1}{2}\right)^5 + {}^9C_6 \left(\dfrac{1}{2}\right)^6 = \dfrac{21}{4}$


---

## Q73 · Matrices · OK · PDF page 31

Let $B = \begin{bmatrix} 1 & 3 \\ 1 & 5 \end{bmatrix}$ and A be a $2 \times 2$ matrix such that $AB^{-1} = A^{-1}$. If $BCB^{-1} = A$ and $C^4 + \alpha C^2 + \beta I = O$, then $2\beta - \alpha$ is equal to :

- **(A)** 16
- **(B)** 2
- **(C)** 8
- **(D)** 10 ✅

**Answer:** D

**Solution:**

$BCB^{-1} = A$

$\Rightarrow (BCB^{-1})(BCB^{-1}) = A \cdot A$

$\Rightarrow BCI\,CB^{-1} = A^2$

$\Rightarrow BC^2B^{-1} = A^2$

$\Rightarrow B^{-1}(BC^2B^{-1})B = B^{-1}(A \cdot A)B$

From equation (1)

$C^2 = A^{-1} \cdot A \cdot B$

$C^2 = B$

Also $AB^{-1} = A^{-1}$

$\Rightarrow AB^{-1} \cdot A = A^{-1}A = I$

$\Rightarrow A^{-1}(AB^{-1}A) = A^{-1}I$

$B^{-1}A = A^{-1}$

Now characteristic equation of $C^2$ is

$|C^2 - \lambda I| = 0$

$|B - \lambda I| = 0$

$\Rightarrow \begin{vmatrix} 1 - \lambda & 3 \\ 1 & 5 - \lambda \end{vmatrix} = 0$

$\Rightarrow (1 - \lambda)(5 - \lambda) - 3 = 0 \Rightarrow (\lambda^2 - 6\lambda + 5) - 3 = 0$

$\Rightarrow \lambda^2 - 6\lambda + 2 = 0$

$\Rightarrow B^2 - 6B + 2I = 0$

$\Rightarrow C^4 - 6C^2 + 2I = 0$

$\alpha = -6$

$\beta = 2$

$\therefore 2\beta - \alpha = 4 + 6 = 10$


---

## Q74 · Continuity and Differentiability · OK · PDF page 31

If $\log_e y = 3\sin^{-1}x$, then $(1 - x)^2 y'' - xy'$ at $x = \dfrac{1}{2}$ is equal to :

- **(A)** $9e^{\pi/6}$
- **(B)** $3e^{\pi/6}$
- **(C)** $3e^{\pi/2}$
- **(D)** $9e^{\pi/2}$ ✅

**Answer:** D

> ⚠️ The question prints (1 − x)² y″; read as (1 − x²) y″, which is what the printed solution uses.

**Solution:**

$\ln y = 3\sin^{-1}x$

$\dfrac{1}{y}\,y' = 3\left(\dfrac{1}{\sqrt{1 - x^2}}\right)$

$\Rightarrow y' = \dfrac{3y}{\sqrt{1 - x^2}}$ at $x = \dfrac{1}{2}$

$\Rightarrow y' = \dfrac{3e^{3\left(\frac{\pi}{6}\right)}}{\frac{\sqrt{3}}{2}} = 2\sqrt{3}\,e^{\frac{\pi}{2}}$

$\Rightarrow y'' = 3\left(\dfrac{\sqrt{1 - x^2}\,y' - y \cdot \frac{1}{2\sqrt{1 - x^2}}(-2x)}{(1 - x^2)}\right)$

$\Rightarrow (1 - x^2)\,y'' = 3\left(3y + \dfrac{xy}{\sqrt{1 - x^2}}\right)$

at $x = \dfrac{1}{2},\ y = e^{3\sin^{-1}\left(\frac{1}{2}\right)} = e^{3\left(\frac{\pi}{6}\right)} = e^{\frac{\pi}{2}}$

$(1 - x^2)y''\big|_{\text{at } x = \frac{1}{2}} = 3\left(3e^{\frac{\pi}{2}} + \dfrac{\frac{1}{2}\left(e^{\frac{\pi}{2}}\right)}{\frac{\sqrt{3}}{2}}\right) = 3e^{\frac{\pi}{2}}\left(3 + \dfrac{1}{\sqrt{3}}\right)$

$(1 - x^2)y'' - xy'\big|_{\text{at } x = \frac{1}{2}}$

$= 3e^{\frac{\pi}{2}}\left(3 + \dfrac{1}{\sqrt{3}}\right) - \dfrac{1}{2}\left(2\sqrt{3}\,e^{\frac{\pi}{2}}\right) = 9e^{\frac{\pi}{2}}$


---

## Q75 · Integrals · OK · PDF page 32

The integral $\displaystyle\int_{1/4}^{3/4} \cos\left(2\cot^{-1}\sqrt{\dfrac{1 - x}{1 + x}}\right) dx$ is equal to:

- **(A)** $-1/2$
- **(B)** $1/4$
- **(C)** $1/2$
- **(D)** $-1/4$ ✅

**Answer:** D

**Solution:**

$I = \displaystyle\int_{1/4}^{3/4} \cos\left(2\cot^{-1}\sqrt{\dfrac{1 - x}{1 + x}}\right) dx$

$\displaystyle\int_{1/4}^{3/4} \cos\left(2\tan^{-1}\sqrt{\dfrac{1 + x}{1 - x}}\right) dx$

$\displaystyle\int_{1/4}^{3/4} \dfrac{1 - \tan^2\left(\tan^{-1}\sqrt{\frac{1 + x}{1 - x}}\right)}{1 + \tan^2\left(\tan^{-1}\sqrt{\frac{1 + x}{1 - x}}\right)}\,dx$

$= \displaystyle\int_{1/4}^{3/4} \dfrac{1 - \left(\frac{1 + x}{1 - x}\right)}{1 + \left(\frac{1 + x}{1 - x}\right)}\,dx = \int_{1/4}^{3/4} \dfrac{-2x}{2}\,dx$

$= \displaystyle\int_{1/4}^{3/4} (-x)\,dx = -\left(\dfrac{x^2}{2}\right)_{1/4}^{3/4}$

$= -\dfrac{1}{2}\left[\dfrac{9}{16} - \dfrac{1}{16}\right]$

$= -\dfrac{1}{4}$


---

## Q76 · Sequences and Series · OK · PDF page 33

Let $a, ar, ar^2, \ldots$ be an infinite G.P. If $\displaystyle\sum_{n=0}^{\infty} ar^n = 57$ and $\displaystyle\sum_{n=0}^{\infty} a^3r^{3n} = 9747$, then $a + 18r$ is equal to :

- **(A)** 27
- **(B)** 46
- **(C)** 38
- **(D)** 31 ✅

**Answer:** D

> ⚠️ The printed working has 9746 and 9717 where the question's 9747 is meant; corrected to 9747. The answer is unaffected.

**Solution:**

$\displaystyle\sum_{n=0}^{\infty} ar^n = 57$

$a + ar + ar^2 + \ldots = 57$

$\dfrac{a}{1 - r} = 57$ $\ldots$(I)

$\displaystyle\sum_{n=0}^{\infty} a^3r^{3n} = 9747$

$a^3 + a^3 r^3 + a^3 r^6 + \ldots \infty = 9747$

$\dfrac{a^3}{1 - r^3} = 9747$ $\ldots$(II)

$\dfrac{(\text{I})^3}{(\text{II})} \Rightarrow \dfrac{\frac{a^3}{(1 - r)^3}}{\frac{a^3}{1 - r^3}} = \dfrac{57^3}{9747} = 19$

On solving, $r = \dfrac{2}{3}$ and $r = \dfrac{3}{2}$ (rejected)

$a = 19$

$\therefore a + 18r = 19 + 18 \times \dfrac{2}{3} = 31$


---

## Q77 · Probability · OK · PDF page 33

If an unbiased dice is rolled thrice, then the probability of getting a greater number in the $i^{\text{th}}$ roll than the number obtained in the $(i - 1)^{\text{th}}$ roll, $i = 2, 3$, is equal to :

- **(A)** $3/54$
- **(B)** $2/54$
- **(C)** $5/54$ ✅
- **(D)** $1/54$

**Answer:** C

> ⚠️ The printed working has r³ in the denominator; it is 6³ (corrected).

**Solution:**

Favourable cases $= {}^6C_3$

Total outcomes $= 6^3$

Probability of getting greater number than previous one $= \dfrac{{}^6C_3}{6^3} = \dfrac{20}{216} = \dfrac{5}{54}$


---

## Q78 · Integrals · OK · PDF page 34

The value of the integral $\displaystyle\int_{-1}^{2} \log_e\left(x + \sqrt{x^2 + 1}\right) dx$ is :

- **(A)** $\sqrt{5} - \sqrt{2} + \log_e\left(\dfrac{9 + 4\sqrt{5}}{1 + \sqrt{2}}\right)$
- **(B)** $\sqrt{2} - \sqrt{5} + \log_e\left(\dfrac{9 + 4\sqrt{5}}{1 + \sqrt{2}}\right)$ ✅
- **(C)** $\sqrt{5} - \sqrt{2} + \log_e\left(\dfrac{7 + 4\sqrt{5}}{1 + \sqrt{2}}\right)$
- **(D)** $\sqrt{2} - \sqrt{5} + \log_e\left(\dfrac{7 + 4\sqrt{5}}{1 + \sqrt{2}}\right)$

**Answer:** B

> ⚠️ The printed working omits the factor x inside the integral on the second line (a slip, not carried further).

**Solution:**

$I = \displaystyle\int_{-1}^{2} 1 \cdot \log_e\left(x + \sqrt{x^2 + 1}\right) dx$

$= x\log_e\left(x + \sqrt{x^2 + 1}\right) - \displaystyle\int_{-1}^{2} \left(\dfrac{1 + \frac{x}{\sqrt{x^2 + 1}}}{x + \sqrt{x^2 + 1}}\right) x\,dx$

$= x\log_e\left(x + \sqrt{x^2 + 1}\right) - \displaystyle\int_{-1}^{2} \dfrac{x}{\sqrt{x^2 + 1}}\,dx$

$= \left[x\log_e\left(x + \sqrt{x^2 + 1}\right) - \sqrt{x^2 + 1}\right]_{-1}^{2}$

$= \left(2\log_e(2 + \sqrt{5}) - \sqrt{5}\right) - \left(-\log_e(-1 + \sqrt{2}) - \sqrt{2}\right)$

$= \log_e(2 + \sqrt{5})^2 - \sqrt{5} + \log_e(\sqrt{2} - 1) + \sqrt{2}$

$= \sqrt{2} - \sqrt{5} + \log_e\left(\dfrac{(2 + \sqrt{5})^2}{\sqrt{2} + 1}\right)$

$= \sqrt{2} - \sqrt{5} + \log_e\left(\dfrac{9 + 4\sqrt{5}}{\sqrt{2} + 1}\right)$


---

## Q79 · Complex Numbers and Quadratic Equations · OK · PDF page 34

Let $\alpha, \beta;\ \alpha > \beta$, be the roots of the equation $x^2 - \sqrt{2}\,x - \sqrt{3} = 0$. Let $P_n = \alpha^n - \beta^n,\ n \in N$. Then $(11\sqrt{3} - 10\sqrt{2})P_{10} + (11\sqrt{2} + 10)P_{11} - 11P_{12}$ is equal to :

- **(A)** $10\sqrt{2}\,P_9$
- **(B)** $10\sqrt{3}\,P_9$ ✅
- **(C)** $11\sqrt{2}\,P_9$
- **(D)** $11\sqrt{3}\,P_9$

**Answer:** B

**Solution:**

$x^2 - \sqrt{2}x - \sqrt{3} = 0$ with roots $\alpha, \beta$

$\alpha^{n+2} - \sqrt{2}\,\alpha^{n+1} - \sqrt{3}\,\alpha^n = 0$

and $\beta^{n+2} - \sqrt{2}\,\beta^{n+1} - \sqrt{3}\,\beta^n = 0$

Subtracting

$(\alpha^{n+2} - \beta^{n+2}) - \sqrt{2}(\alpha^{n+1} - \beta^{n+1}) - \sqrt{3}(\alpha^n - \beta^n) = 0$

$\Rightarrow P_{n+2} - \sqrt{2}\,P_{n+1} - \sqrt{3}\,P_n = 0$

Put $n = 10$

$P_{12} - \sqrt{2}\,P_{11} - \sqrt{3}\,P_{10} = 0$

$n = 9$

$P_{11} - \sqrt{2}\,P_{10} - \sqrt{3}\,P_9 = 0$

$11(\sqrt{3}\,P_{10} + \sqrt{2}\,P_{11} - P_{12}) - 10(\sqrt{2}\,P_{10} - P_{11})$

$= 0 - 10(-\sqrt{3}\,P_9) = 10\sqrt{3}\,P_9$


---

## Q80 · Vector Algebra · OK · PDF page 35

Let $\vec{a} = 2\hat{i} + \alpha\hat{j} + \hat{k},\ \vec{b} = -\hat{i} + \hat{k},\ \vec{c} = \beta\hat{j} - \hat{k}$, where $\alpha$ and $\beta$ are integers and $\alpha\beta = -6$. Let the values of the ordered pair $(\alpha, \beta)$ for which the area of the parallelogram of diagonals $\vec{a} + \vec{b}$ and $\vec{b} + \vec{c}$ is $\dfrac{\sqrt{21}}{2}$, be $(\alpha_1, \beta_1)$ and $(\alpha_2, \beta_2)$. Then $\alpha_1^2 + \beta_1^2 - \alpha_2\beta_2$ is equal to

- **(A)** 17
- **(B)** 24
- **(C)** 21
- **(D)** 19 ✅

**Answer:** D

**Solution:**

Area of parallelogram $= \dfrac{1}{2}|\vec{d}_1 \times \vec{d}_2|$

$A = \dfrac{1}{2}|(\vec{a} + \vec{b}) \times (\vec{b} + \vec{c})| = \dfrac{\sqrt{21}}{2}$

So, $\vec{a} + \vec{b} = \hat{i} + \alpha\hat{j} + 2\hat{k}$

$\vec{b} + \vec{c} = -\hat{i} + \beta\hat{j}$

$(\vec{a} + \vec{b}) \times (\vec{b} + \vec{c}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & \alpha & 2 \\ -1 & \beta & 0 \end{vmatrix}$

$= \hat{i}(-2\beta) - \hat{j}(2) + \hat{k}(\beta + \alpha)$

$|(\vec{a} + \vec{b}) \times (\vec{b} + \vec{c})| = \sqrt{4\beta^2 + 4 + (\alpha + \beta)^2} = \sqrt{21}$

$4\beta^2 + 4 + \alpha^2 + \beta^2 + 2\alpha\beta = 21$

$\alpha^2 + 5\beta^2 - 12 = 17$

$\alpha^2 + 5\beta^2 = 29$

and $\alpha\beta = -6$

and given $\alpha, \beta$ are integers

so, $\alpha = -3,\ \beta = 2$ or $\alpha = 3,\ \beta = -2$

$(\alpha_1, \beta_1) = (-3, 2)$

$(\alpha_2, \beta_2) = (3, -2)$

$\alpha_1^2 + \beta_1^2 - \alpha_2\beta_2 = 9 + 4 + 6 = 19$


---

## Q81 · Conic Sections · OK · PDF page 35

Consider the circle $C : x^2 + y^2 = 4$ and the parabola $P : y^2 = 8x$. If the set of all values of $\alpha$, for which three chords of the circle C on three distinct lines passing through the point $(\alpha, 0)$ are bisected by the parabola P is the interval $(p, q)$, then $(2q - p)^2$ is equal to \_\_\_\_\_.


**Answer:** 80 (± 0)

> ⚠️ The printed figure labels the point (alpha, 10); the line passes through (alpha, 0), as the question says.

**Solution:**

<img src="images/jeemain-2024-04-09-s2-mat-q81/1.png" alt="Circle centred at the origin and a parabola opening to the right; a chord of the circle from the point (alpha, 10) with the point (2t squared, 4t) on the parabola marked as the midpoint, and the point (x1, y1) on the circle">

$T = S_1$

$xx_1 + yy_1 = x_1^2 + y_1^2$

$\alpha x_1 = x_1^2 + y_1^2$

$\alpha(2t^2) = 4t^4 + 16t^2$

$\alpha = 2t^2 + 8$

$\dfrac{\alpha - 8}{2} = t^2$

Also, $4t^4 + 16t^2 - 4 < 0$

$t^2 = -2 + \sqrt{5}$

$\alpha = 4 + 2\sqrt{5}$

$\therefore \alpha \in (8, 4 + 2\sqrt{5})$

$\therefore (2q - p)^2 = 80$


---

## Q82 · Application of Derivatives · OK · PDF page 36

Let the set of all values of p, for which $f(x) = (p^2 - 6p + 8)(\sin^2 2x - \cos^2 2x) + 2(2 - p)x + 7$ does not have any critical point, be the interval $(a, b)$. Then 16ab is equal to \_\_\_\_\_ .


**Answer:** 252 (± 0)

**Solution:**

$f(x) = -(p^2 - 6p + 8)\cos 4x + 2(2 - p)x + 7$

$f'(x) = 4(p^2 - 6p + 8)\sin 4x + (4 - 2p) \ne 0$

$\sin 4x \ne \dfrac{2p - 4}{4(p - 4)(p - 2)}$

$\sin 4x \ne \dfrac{2(p - 2)}{4(p - 4)(p - 2)}$

$p \ne 2$

$\sin 4x \ne \dfrac{1}{2(p - 4)}$

$\Rightarrow \left|\dfrac{1}{2(p - 4)}\right| > 1$

on solving we get

$\therefore p \in \left(\dfrac{7}{2}, \dfrac{9}{2}\right)$

Hence $a = \dfrac{7}{2},\ b = \dfrac{9}{2}$

$\therefore 16ab = 252$


---

## Q83 · Differential Equations · OK · PDF page 37

For a differentiable function $f : \mathbb{R} \to \mathbb{R}$, suppose $f'(x) = 3f(x) + \alpha$, where $\alpha \in \mathbb{R}$, $f(0) = 1$ and $\displaystyle\lim_{x \to -\infty} f(x) = 7$. Then $9f(-\log_e 3)$ is equal to \_\_\_\_\_\_.


**Answer:** 61 (± 0)

> ⚠️ The question prints the limit as x tends to infinity; the solution uses x tends to minus infinity (and only that gives 61), so read as minus infinity.

**Solution:**

$\dfrac{dy}{dx} - 3y = \alpha$

I.F. $= e^{\int -3\,dx} = e^{-3x}$

$\therefore ye^{-3x} = \displaystyle\int e^{-3x} \cdot \alpha\,dx$

$ye^{-3x} = \dfrac{\alpha e^{-3x}}{-3} + c$

$y = \dfrac{\alpha}{-3} + C \cdot e^{3x}$

on substituting $x = 0,\ y = 1$

$x \to -\infty,\ y = 7$

we get $y = 7 - 6e^{3x}$

$9f(-\log_e 3) = 61$


---

## Q84 · Permutations and Combinations · OK · PDF page 37

The number of integers, between 100 and 1000 having the sum of their digits equals to 14, is \_\_\_\_\_\_.


**Answer:** 70 (± 0)

> ⚠️ The printed list of 'hit and trial' triples shows 10 triples under a heading of 8 cases; typed as printed. The working is loose but the answer 70 is correct.

**Solution:**

$N = abc$

(i) All distinct digits

$a + b + c = 14$

$a \ge 1$

$b, c \in \{0 \text{ to } 9\}$

by hit &amp; trial : 8 cases

$(6, 5, 3),\ (7, 6, 1),\ (7, 5, 2),\ (7, 4, 3),\ (8, 6, 0),\ (8, 5, 1),\ (8, 4, 2),\ (9, 5, 0),\ (9, 4, 1),\ (9, 3, 2)$

(ii) 2 same, 1 different: $a = b;\ c$

$2a + c = 14$

by values : $(3, 8),\ (4, 6),\ (5, 4),\ (6, 2),\ (7, 0)$

Total $\dfrac{3!}{2!} \times 5 - 1$ $= 14$ cases

(iii) all same : $3a = 14$

$a = \dfrac{14}{3}$ $\times$ rejected

0 cases

Hence, Total cases : $8 \times 3! + 2 \times (4) + 14$

$= 48 + 22$

$= 70$


---

## Q85 · Relations and Functions · OK · PDF page 38

Let $A = \{(x, y) : 2x + 3y = 23,\ x, y \in N\}$ and $B = \{x : (x, y) \in A\}$. Then the number of one-one functions from A to B is equal to \_\_\_\_\_.


**Answer:** 24 (± 0)

**Solution:**

$2x + 3y = 23$

$x = 1,\ y = 7$

$x = 4,\ y = 5$

$x = 7,\ y = 3$

$x = 10,\ y = 1$

A: $(1, 7),\ (4, 5),\ (7, 3),\ (10, 1)$ and B: $1,\ 4,\ 7,\ 10$

The number of one-one functions from A to B is equal to $4!$


---

## Q86 · Conic Sections · OK · PDF page 38

Let A, B and C be three points on the parabola $y^2 = 6x$ and let the line segment AB meet the line L through C parallel to the x-axis at the point D. Let M and N respectively be the feet of the perpendiculars from A and B on L. Then $\left(\dfrac{AM \cdot BN}{CD}\right)^2$ is equal to \_\_\_\_\_\_\_.


**Answer:** 36 (± 0)

**Solution:**

<img src="images/jeemain-2024-04-09-s2-mat-q86/1.png" alt="Parabola opening to the right with points A, B and C on it with parameters t1, t2, t3; the horizontal line L through C meets the line AB at D; M and N are the feet of the perpendiculars from A and B on L; A and C have coordinates (a t1 squared, 2a t1) and (a t3 squared, 2a t3)">

$m_{AB} = m_{AD}$

$\Rightarrow \dfrac{2}{t_1 + t_2} = \dfrac{2a(t_1 - t_3)}{at_1^2 - \alpha}$

$\Rightarrow at_1^2 - \alpha = a\{t_1^2 - t_1t_3 + t_1t_2 - t_2t_3\}$

$\Rightarrow \alpha = a(t_1t_3 + t_2t_3 - t_1t_2)$

$AM = |2a(t_1 - t_3)|,\ BN = |2a(t_2 - t_3)|,\ CD = |at_3^2 - \alpha|$

$CD = |at_3^2 - a(t_1t_3 + t_2t_3 - t_1t_2)|$

$= a|t_3^2 - t_1t_3 - t_2t_3 + t_1t_2|$

$= a|t_3(t_3 - t_1) - t_2(t_3 - t_1)|$

$CD = a|(t_3 - t_2)(t_3 - t_1)|$

$\left(\dfrac{AM \cdot BN}{CD}\right)^2 = \left\{\dfrac{2a(t_1 - t_3) \cdot 2a(t_2 - t_3)}{a(t_3 - t_2)(t_3 - t_1)}\right\}^2$

$16a^2 = 16 \times \dfrac{9}{4} = 36$


---

## Q87 · Three Dimensional Geometry · OK · PDF page 39

The square of the distance of the image of the point $(6, 1, 5)$ in the line $\dfrac{x - 1}{3} = \dfrac{y}{2} = \dfrac{z - 2}{4}$, from the origin is \_\_\_\_\_\_.


**Answer:** 62 (± 0)

> ⚠️ The printed working has a sign slip, written as the square root of (4 − 9 + 49); it is 4 + 9 + 49 (corrected).

**Solution:**

<img src="images/jeemain-2024-04-09-s2-mat-q87/1.png" alt="The line L with direction vector b = 3i + 2j + 4k; the point A(6, 1, 5) below the line and its image I above it, joined by a segment that meets L perpendicularly at M, the midpoint of AI">

Let $M(3\lambda + 1, 2\lambda, 4\lambda + 2)$

$\overrightarrow{AM} \cdot \vec{b} = 0$

$\Rightarrow 9\lambda - 15 + 4\lambda - 2 + 16\lambda - 12 = 0$

$\Rightarrow 29\lambda = 29$

$\Rightarrow \lambda = 1$

$M(4, 2, 6),\ I = (2, 3, 7)$

Required Distance $= \sqrt{4 + 9 + 49} = \sqrt{62}$

Ans. 62


---

## Q88 · Sequences and Series · OK · PDF page 39

If $\left(\dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012}\right) - \left(\dfrac{1}{2 \cdot 1} + \dfrac{1}{4 \cdot 3} + \dfrac{1}{6 \cdot 5} + \ldots + \dfrac{1}{2024 \cdot 2023}\right) = \dfrac{1}{2024}$, then $\alpha$ is equal to-


**Answer:** 1011 (± 0)

> ⚠️ The printed working writes the last term of the first sum as 1/(α + 2012); the question has 1/(α + 1012), and that is what the working needs (corrected). The third line of the working is printed without its '= 1/2024' and is typed as printed.

**Solution:**

$\left(\dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012}\right) - \left\{\left(\dfrac{1}{1} - \dfrac{1}{2}\right) + \left(\dfrac{1}{3} - \dfrac{1}{4}\right) + \ldots + \left(\dfrac{1}{2023} - \dfrac{1}{2024}\right)\right\} = \dfrac{1}{2024}$

$\Rightarrow \left(\dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012}\right) - \left\{\left(\dfrac{1}{1} + \dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{4}\right) + \ldots + \dfrac{1}{2023} - \dfrac{1}{2024} - 2\left(\dfrac{1}{2} + \dfrac{1}{4} + \ldots + \dfrac{1}{2022}\right)\right\} = \dfrac{1}{2024}$

$\Rightarrow \left(\dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012}\right) - \left(\dfrac{1}{1} + \dfrac{1}{2} + \ldots + \dfrac{1}{2023}\right) + \dfrac{1}{2024} + \left(\dfrac{1}{1} + \dfrac{1}{2} + \ldots + \dfrac{1}{1011}\right) + \dfrac{1}{2024}$

$\Rightarrow \dfrac{1}{\alpha + 1} + \dfrac{1}{\alpha + 2} + \ldots + \dfrac{1}{\alpha + 1012} = \dfrac{1}{1012} + \dfrac{1}{1013} + \ldots + \dfrac{1}{2023}$

$\Rightarrow \alpha = 1011$


---

## Q89 · Inverse Trigonometric Functions · OK · PDF page 39

Let the inverse trigonometric functions take principal values. The number of real solutions of the equation $2\sin^{-1}x + 3\cos^{-1}x = \dfrac{2\pi}{5}$, is \_\_\_\_\_\_.


**Answer:** 0 (± 0)

**Solution:**

$2\sin^{-1}x + 3\cos^{-1}x = \dfrac{2\pi}{5}$

$\Rightarrow \pi + \cos^{-1}x = \dfrac{2\pi}{5}$

$\Rightarrow \cos^{-1}x = \dfrac{-3\pi}{5}$

Not possible

Ans. 0


---

## Q90 · Matrices · OK · PDF page 40

Consider the matrices : $A = \begin{bmatrix} 2 & -5 \\ 3 & m \end{bmatrix}$, $B = \begin{bmatrix} 20 \\ m \end{bmatrix}$ and $X = \begin{bmatrix} x \\ y \end{bmatrix}$. Let the set of all m, for which the system of equations $AX = B$ has a negative solution (i.e., $x < 0$ and $y < 0$), be the interval $(a, b)$. Then $8\displaystyle\int_a^b |A|\,dm$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 450 (± 0)

**Solution:**

$A = \begin{pmatrix} 2 & -5 \\ 3 & m \end{pmatrix},\ B = \begin{pmatrix} 20 \\ m \end{pmatrix}$

$X = \begin{pmatrix} x \\ y \end{pmatrix}$

$2x - 5y = 20$ $\ldots$(1)

$3x + my = m$ $\ldots$(2)

$\Rightarrow y = \dfrac{2m - 60}{2m + 15}$

$y < 0 \Rightarrow m \in \left(\dfrac{-15}{2}, 30\right)$

$x = \dfrac{25m}{2m + 15}$

$x < 0 \Rightarrow m \in \left(\dfrac{-15}{2}, 0\right)$

$\Rightarrow m \in \left(\dfrac{-15}{2}, 0\right)$

$|A| = 2m + 15$

Now,

$8\displaystyle\int_{-15/2}^{0} (2m + 15)\,dm = 8\left[m^2 + 15m\right]_{-15/2}^{0}$

$\Rightarrow 8\left[-\left(\dfrac{225}{4} - \dfrac{225}{2}\right)\right]$

$= 8 \times \dfrac{225}{4} = 450$
