# JEE Advanced 2024 Paper 1 · Maths

17 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2024/paper1/resonance_mathematics-v1-10.pdf`


---

## Q1 · Differential Equations · OK · PDF page 2

Let $f(x)$ be a continuously differentiable function on the interval $(0,\infty)$ such that $f(1)=2$ and


$$
\lim_{t\to x}\frac{t^{10}f(x)-x^{10}f(t)}{t^{9}-x^{9}}=1
$$


for each $x>0$. Then, for all $x>0$, $f(x)$ is equal to

- **(A)** $\frac{31}{11x}-\frac{9}{11}x^{10}$
- **(B)** $\frac{9}{11x}+\frac{13}{11}x^{10}$ ✅
- **(C)** $\frac{-9}{11x}+\frac{31}{11}x^{10}$
- **(D)** $\frac{13}{11x}+\frac{9}{11}x^{10}$

**Answer:** B

**Solution:**

$\displaystyle\lim_{t\to x}\frac{t^{10}f(x)-x^{10}f(t)}{t^{9}-x^{9}}=1$

$\Rightarrow \displaystyle\lim_{t\to x}\frac{10t^{9}f(x)-x^{10}f'(t)}{9t^{8}}=1$

$\Rightarrow \dfrac{10x^{9}f(x)-x^{10}f'(x)}{9x^{8}}=1$

$\Rightarrow x^{10}f'(x)-10x^{9}f(x)=-9x^{8}$

$\Rightarrow f'(x)-\dfrac{10}{x}f(x)=-\dfrac{9}{x^{2}}$

I.F. $=e^{-10\int\frac{1}{x}dx}=e^{-10\ln x}=\dfrac{1}{x^{10}}$

$\therefore\ y\cdot\dfrac{1}{x^{10}}=\displaystyle\int-\dfrac{9}{x^{2}}\cdot\dfrac{1}{x^{10}}dx \Rightarrow \dfrac{y}{x^{10}}=\dfrac{9}{11}\cdot\dfrac{1}{x^{11}}+C$

$\Rightarrow y=\dfrac{9}{11}\cdot\dfrac{1}{x}+Cx^{10}$, and $y(1)=2$

$\Rightarrow 2=\dfrac{9}{11}+C \Rightarrow C=2-\dfrac{9}{11}=\dfrac{13}{11}$

$\therefore\ y=\dfrac{9}{11x}+\dfrac{13}{11}x^{10}$


---

## Q2 · Probability · OK · PDF page 3

A student appears for a quiz consisting of only true-false type questions and answers all the questions. The student knows the answers of some questions and guesses the answers for the remaining questions. Whenever the student knows the answer of a question, he gives the correct answer. Assume that the probability of the student giving the correct answer for a question, given that he has guessed it, is $\frac{1}{2}$. Also assume that the probability of the answer for a question being guessed, given that the student's answer is correct, is $\frac{1}{6}$. Then the probability that the student knows the answer of a randomly chosen question is

- **(A)** $\frac{1}{12}$
- **(B)** $\frac{1}{7}$
- **(C)** $\frac{5}{7}$ ✅
- **(D)** $\frac{5}{12}$

**Answer:** C

**Solution:**

Let the total number of questions be $T$, of which the student knows $x$ and guesses $T-x$.

Required probability $=\dfrac{x}{T}$.

$\therefore\ \dfrac{1}{6}=\dfrac{\left(\frac{T-x}{T}\right)\frac{1}{2}}{\frac{x}{T}+\left(\frac{T-x}{T}\right)\frac{1}{2}}\Rightarrow\dfrac{x}{T}=\dfrac{5}{7}$


---

## Q3 · Trigonometric Functions · OK · PDF page 3

Let $\frac{\pi}{2}\lt x\lt\pi$ be such that $\cot x=\frac{-5}{\sqrt{11}}$. Then


$$
\left(\sin\frac{11x}{2}\right)(\sin 6x-\cos 6x)+\left(\cos\frac{11x}{2}\right)(\sin 6x+\cos 6x)
$$


is equal to

- **(A)** $\frac{\sqrt{11}-1}{2\sqrt{3}}$
- **(B)** $\frac{\sqrt{11}+1}{2\sqrt{3}}$ ✅
- **(C)** $\frac{\sqrt{11}+1}{3\sqrt{2}}$
- **(D)** $\frac{\sqrt{11}-1}{3\sqrt{2}}$

**Answer:** B

**Solution:**

Let $E=\sin\frac{11x}{2}(\sin 6x-\cos 6x)+\cos\frac{11x}{2}(\sin 6x+\cos 6x)$

$=\left(\sin 6x\sin\frac{11x}{2}+\cos 6x\cos\frac{11x}{2}\right)+\left(\sin 6x\cos\frac{11x}{2}-\cos 6x\sin\frac{11x}{2}\right)=\cos\left(6x-\frac{11x}{2}\right)+\sin\left(6x-\frac{11x}{2}\right)$

$E=\cos\frac{x}{2}+\sin\frac{x}{2}$

$\left(\cos\frac{x}{2}+\sin\frac{x}{2}\right)^{2}=1+\sin x$

Since $x\in\left(\frac{\pi}{2},\pi\right)$ and $\cot x=-\frac{5}{\sqrt{11}}$, $\sin x=\frac{\sqrt{11}}{6}$.

$\therefore\ \left(\cos\frac{x}{2}+\sin\frac{x}{2}\right)^{2}=1+\frac{\sqrt{11}}{6}=\frac{\sqrt{11}+6}{6}$

$\Rightarrow \cos\frac{x}{2}+\sin\frac{x}{2}=\sqrt{\frac{6+\sqrt{11}}{6}}=\frac{\sqrt{12+2\sqrt{11}}}{2\sqrt{3}}=\frac{\sqrt{(\sqrt{11}+1)^{2}}}{2\sqrt{3}}=\frac{\sqrt{11}+1}{2\sqrt{3}}$

$\Rightarrow E=\dfrac{\sqrt{11}+1}{2\sqrt{3}}$


---

## Q4 · Conic Sections · OK · PDF page 4

Consider the ellipse $\frac{x^2}{9}+\frac{y^2}{4}=1$. Let $S(p,q)$ be a point in the first quadrant such that $\frac{p^2}{9}+\frac{q^2}{4}>1$. Two tangents are drawn from $S$ to the ellipse, of which one meets the ellipse at one end point of the minor axis and the other meets the ellipse at a point $T$ in the fourth quadrant. Let $R$ be the vertex of the ellipse with positive $x$-coordinate and $O$ be the centre of the ellipse. If the area of the triangle $\triangle ORT$ is $\frac{3}{2}$, then which of the following options is correct?

- **(A)** $q=2,\ p=3\sqrt{3}$ ✅
- **(B)** $q=2,\ p=4\sqrt{3}$
- **(C)** $q=1,\ p=5\sqrt{3}$
- **(D)** $q=1,\ p=6\sqrt{3}$

**Answer:** A

**Solution:**

$\dfrac{x^2}{9}+\dfrac{y^2}{4}=1$

<img src="images/jeeadv-2024-p1-mat-q4/1.png" alt="the ellipse centred at O with the point S(p, q) outside it; one tangent from S touches the ellipse at the top end (0, 2) of the minor axis, the other touches it at T below the x-axis near R, with K the height of T below the x-axis">

Since the tangent through the end of the minor axis is horizontal, $q=2$.

Area of $\triangle ORT=\dfrac{3}{2}\Rightarrow\dfrac{1}{2}(OR)(K)=\dfrac{3}{2}\Rightarrow\dfrac{1}{2}(3)(K)=\dfrac{3}{2}\Rightarrow K=1$, so $T(h,-1)$.

$T(h,-1)$ lies on the ellipse: $\dfrac{h^2}{9}+\dfrac{1}{4}=1\Rightarrow h^2=\dfrac{3}{4}\times 9\Rightarrow h=\dfrac{3\sqrt{3}}{2}$, so $T\left(\dfrac{3\sqrt{3}}{2},-1\right)$.

Tangent at $T$: $\dfrac{x\left(\frac{3\sqrt{3}}{2}\right)}{9}+\dfrac{y(-1)}{4}=1$. It passes through $S(p,2)$:

$\dfrac{p\left(\frac{3\sqrt{3}}{2}\right)}{9}+\dfrac{2(-1)}{4}=1\Rightarrow\dfrac{p}{2\sqrt{3}}=1+\dfrac{1}{2}=\dfrac{3}{2}\Rightarrow p=3\sqrt{3}$

$\therefore\ p=3\sqrt{3},\ q=2$


---

## Q5 · Complex Numbers and Quadratic Equations · OK · PDF page 5

Let $S=\{a+b\sqrt{2}: a,b\in\mathbb{Z}\}$, $T_1=\{(-1+\sqrt{2})^n: n\in\mathbb{N}\}$, and $T_2=\{(1+\sqrt{2})^n: n\in\mathbb{N}\}$. Then which of the following statements is (are) TRUE?

- **(A)** $\mathbb{Z}\cup T_1\cup T_2\subset S$ ✅
- **(B)** $T_1\cap\left(0,\frac{1}{2024}\right)=\phi$, where $\phi$ denotes the empty set.
- **(C)** $T_2\cap(2024,\infty)\neq\phi$ ✅
- **(D)** For any given $a,b\in\mathbb{Z}$, $\cos\left(\pi(a+b\sqrt{2})\right)+i\sin\left(\pi(a+b\sqrt{2})\right)\in\mathbb{Z}$ if and only if $b=0$, where $i=\sqrt{-1}$. ✅

**Answer:** A, C, D

**Solution:**

Binomial expansion:

$(-1+\sqrt{2})^n=\left({}^nC_0(-1)^n+{}^nC_2(-1)^{n-2}(\sqrt{2})^2+\dots\right)+\sqrt{2}\left({}^nC_1(-1)^{n-1}+{}^nC_3(-1)^{n-3}(\sqrt{2})^2+\dots\right)$

$=$ (integer) $+\sqrt{2}$ (integer)

So $(-1+\sqrt{2})^n$ belongs to $S$; similarly $(1+\sqrt{2})^n$ belongs to $S$, and all integers belong to $S$. $\Rightarrow \mathbb{Z}\cup T_1\cup T_2\subset S$, so (A) is true.

$0\lt(-1+\sqrt{2})\lt 0.414\Rightarrow$ for sufficiently large $n$, $(-1+\sqrt{2})^n\lt\dfrac{1}{2024}\Rightarrow T_1\cap\left(0,\dfrac{1}{2024}\right)\neq\phi$, so (B) is false.

$1+\sqrt{2}>2.414\Rightarrow$ for sufficiently large $n$ ($n\ge 9$), $(1+\sqrt{2})^n>2024\Rightarrow T_2\cap(2024,\infty)\neq\phi$, so (C) is true.

$e^{i(a+b\sqrt{2})\pi}\in\mathbb{Z}\Leftrightarrow(a+b\sqrt{2})\pi=n\pi,\ n\in I\Leftrightarrow a=n,\ b=0$, so (D) is true.


---

## Q6 · Determinants · OK · PDF page 6

Let $\mathbb{R}^2$ denote $\mathbb{R}\times\mathbb{R}$. Let $S=\{(a,b,c): a,b,c\in\mathbb{R}$ and $ax^2+2bxy+cy^2>0$ for all $(x,y)\in\mathbb{R}^2-\{(0,0)\}\}$. Then which of the following statements is (are) TRUE?

- **(A)** $\left(2,\frac{7}{2},6\right)\in S$
- **(B)** If $\left(3,b,\frac{1}{12}\right)\in S$, then $|2b|\lt 1$. ✅
- **(C)** For any given $(a,b,c)\in S$, the system of linear equations $ax+by=1$, $bx+cy=-1$ has a unique solution. ✅
- **(D)** For any given $(a,b,c)\in S$, the system of linear equations $(a+1)x+by=0$, $bx+(c+1)y=0$ has a unique solution. ✅

**Answer:** B, C, D

**Solution:**

$(a,b,c)\in S$ means $b^2-ac\lt 0$ and $a>0,\ c>0$.

(A) $b^2-ac=\dfrac{49}{4}-12>0$, so $(2,\frac{7}{2},6)\notin S$.

(B) $b^2-\dfrac{1}{4}\lt 0\Rightarrow|2b|\lt 1$.

(C) $\begin{vmatrix}a&b\\b&c\end{vmatrix}=ac-b^2\neq 0$.

(D) $\begin{vmatrix}a+1&b\\b&c+1\end{vmatrix}=ac+a+c+1-b^2>0$, which gives a unique solution of the system of linear equations.


---

## Q7 · Three Dimensional Geometry · OK · PDF page 6

Let $\mathbb{R}^3$ denote the three-dimensional space. Take two points $P=(1,2,3)$ and $Q=(4,2,7)$. Let $\mathrm{dist}(X,Y)$ denote the distance between two points $X$ and $Y$ in $\mathbb{R}^3$. Let


$$
S=\{X\in\mathbb{R}^3:(\mathrm{dist}(X,P))^2-(\mathrm{dist}(X,Q))^2=50\}\ \text{and}
$$



$$
T=\{Y\in\mathbb{R}^3:(\mathrm{dist}(Y,Q))^2-(\mathrm{dist}(Y,P))^2=50\}.
$$


Then which of the following statements is (are) TRUE?

- **(A)** There is a triangle whose area is 1 and all of whose vertices are from $S$. ✅
- **(B)** There are two distinct points $L$ and $M$ in $T$ such that each point on the line segment $LM$ is also in $T$. ✅
- **(C)** There are infinitely many rectangles of perimeter 48, two of whose vertices are from $S$ and the other two vertices are from $T$. ✅
- **(D)** There is a square of perimeter 48, two of whose vertices are from $S$ and the other two vertices are from $T$. ✅

**Answer:** A, B, C, D

**Solution:**

$S: 6x_1+8z_1=105$, $T: 6x_2+8z_2=5$

(A) Triangles can be formed by taking 3 points in the $XZ$ plane, two of them lying on $6x_1+8z_1=105$.

(B) The set $T$ is a plane, so it contains the complete line through any two of its points.

(C) The distance between the parallel planes is $\dfrac{100}{10}=10$. Infinitely many rectangles can be formed with sides 10 and 14.

(D) Similarly a square of perimeter 48 is also possible.


---

## Q8 · Relations and Functions · OK · PDF page 7

Let $a=3\sqrt{2}$ and $b=\dfrac{1}{5^{1/6}\sqrt{6}}$. If $x,y\in\mathbb{R}$ are such that


$$
3x+2y=\log_a(18)^{\frac{5}{4}}\quad\text{and}\quad 2x-y=\log_b\left(\sqrt{1080}\right),
$$


then $4x+5y$ is equal to \_\_\_\_\_\_\_\_.


**Answer:** 8 (± 0)

**Solution:**

$a=3\sqrt{2}$; $b=\left(5^{1/6}\sqrt{6}\right)^{-1}$

$\therefore\ \log_a(18)^{5/4}=\log_{3\sqrt{2}}\left(3\sqrt{2}\right)^{5/2}=5/2$

$\Rightarrow 3x+2y=\log_a(18)^{5/4}\Rightarrow 3x+2y=5/2$  ...(1)

$\sqrt{1080}=\sqrt{36\times 3\times 5\times 2}=6\sqrt{6}\sqrt{5}=\left(\sqrt{6}\cdot 5^{1/6}\right)^3$

$\therefore\ 2x-y=\log_b\sqrt{1080}=\log_{\left(\sqrt{6}\cdot 5^{1/6}\right)^{-1}}\left(\sqrt{6}\cdot 5^{1/6}\right)^3=-3$  ...(2)

Solving (1) and (2): $x=-\dfrac{1}{2},\ y=2$

So $4x+5y=-2+10=8$


---

## Q9 · Complex Numbers and Quadratic Equations · OK · PDF page 7

Let $f(x)=x^4+ax^3+bx^2+c$ be a polynomial with real coefficients such that $f(1)=-9$. Suppose that $i\sqrt{3}$ is a root of the equation $4x^3+3ax^2+2bx=0$, where $i=\sqrt{-1}$. If $\alpha_1,\alpha_2,\alpha_3$, and $\alpha_4$ are all the roots of the equation $f(x)=0$, then $|\alpha_1|^2+|\alpha_2|^2+|\alpha_3|^2+|\alpha_4|^2$ is equal to \_\_\_\_\_\_.


**Answer:** 20 (± 0)

**Solution:**

$f(x)=x^4+ax^3+bx^2+c$

$f(1)=-9\Rightarrow 1+a+b+c=-9$  ...(1)

$i\sqrt{3}$ is a root of $x(4x^2+3ax+2b)=0$

$\Rightarrow 4(-3)+3a(i\sqrt{3})+2b=0\Rightarrow(2b-12)+i(3a\sqrt{3})=0+i(0)$, since $a,b\in\mathbb{R}$

$\Rightarrow 2b-12=0$ and $3a\sqrt{3}=0\Rightarrow b=6,\ a=0$

From (1), $c=-16$. So $f(x)=0$ becomes $x^4+6x^2-16=0$

$\Rightarrow(x^2+8)(x^2-2)=0\Rightarrow$ the roots are $\sqrt{2},\ -\sqrt{2},\ i(2\sqrt{2}),\ -i(2\sqrt{2})$

$\therefore\ |\alpha_1|^2+|\alpha_2|^2+|\alpha_3|^2+|\alpha_4|^2=2+2+8+8=20$


---

## Q10 · Matrices · OK · PDF page 8

Let $S=\left\lbrace A=\begin{pmatrix}0&1&c\\1&a&d\\1&b&e\end{pmatrix}: a,b,c,d,e\in\{0,1\}\text{ and }|A|\in\{-1,1\}\right\rbrace$, where $|A|$ denotes the determinant of $A$. Then the number of elements in $S$ is \_\_\_\_\_\_\_.


**Answer:** 16 (± 0)

**Solution:**

$|A|=(d-e)+c(b-a)$, since $a,b,c,d,e\in\{0,1\}$.

$|A|=1$ when $d-e=1$ and $c(b-a)=0$, or $d-e=0$ and $c(b-a)=1$:

$d=1,e=0$: $(c,b,a)$ can be $(0,1,1),(0,1,0),(0,0,1),(0,0,0),(1,1,1),(1,0,0)$, giving 6 cases; $d=e=1$, $c=1,b=1,a=0$ and $d=e=0$, $c=1,b=1,a=0$ give 2 more, so $|A|=1$ in 8 cases.

By the same count, $|A|=-1$ in 8 cases.

$\therefore$ Total 16 elements are there in $S$.


---

## Q11 · Permutations and Combinations · OK · PDF page 9

A group of 9 students, $s_1,s_2,\dots,s_9$, is to be divided to form three teams $X$, $Y$, and $Z$ of sizes 2, 3, and 4, respectively. Suppose that $s_1$ cannot be selected for the team $X$, and $s_2$ cannot be selected for the team $Y$. Then the number of ways to form such teams, is \_\_\_\_\_\_\_.


**Answer:** 665 (± 0)

**Solution:**

Case 1: $s_2$ is in team $X$: ${}^7C_1\times\dfrac{7!}{3!\,4!}=245$

Case 2: $s_2$ is not in team $X$: ${}^7C_2\times{}^6C_3=420$

$\therefore$ Total ways $=245+420=665$


---

## Q12 · Vector Algebra · OK · PDF page 9

Let $\overrightarrow{OP}=\frac{\alpha-1}{\alpha}\hat{i}+\hat{j}+\hat{k}$, $\overrightarrow{OQ}=\hat{i}+\frac{\beta-1}{\beta}\hat{j}+\hat{k}$ and $\overrightarrow{OR}=\hat{i}+\hat{j}+\frac{1}{2}\hat{k}$ be three vectors, where $\alpha,\beta\in\mathbb{R}-\{0\}$ and $O$ denotes the origin. If $\left(\overrightarrow{OP}\times\overrightarrow{OQ}\right)\cdot\overrightarrow{OR}=0$ and the point $(\alpha,\beta,2)$ lies on the plane $3x+3y-z+\ell=0$, then the value of $\ell$ is \_\_\_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

The point $(\alpha,\beta,2)$ lies on the plane $3x+3y-z+\ell=0\Rightarrow 3\alpha+3\beta-2+\ell=0$  ...(1)

$\left(\overrightarrow{OP}\times\overrightarrow{OQ}\right)\cdot\overrightarrow{OR}=0\Rightarrow\begin{vmatrix}\frac{\alpha-1}{\alpha}&1&1\\1&\frac{\beta-1}{\beta}&1\\1&1&\frac{1}{2}\end{vmatrix}=0$

$C_1\to C_1-C_2$ and $C_2\to C_2-C_3$:

$\begin{vmatrix}-\frac{1}{\alpha}&0&1\\\frac{1}{\beta}&-\frac{1}{\beta}&1\\0&\frac{1}{2}&\frac{1}{2}\end{vmatrix}=0\Rightarrow-\dfrac{1}{\alpha}\left(-\dfrac{1}{2\beta}-\dfrac{1}{2}\right)+1\left(\dfrac{1}{2\beta}\right)=0$

$\Rightarrow\dfrac{1}{2\alpha\beta}+\dfrac{1}{2\alpha}+\dfrac{1}{2\beta}=0\Rightarrow 1+\beta+\alpha=0\Rightarrow\alpha+\beta=-1$

$\therefore$ from (1), $3(\alpha+\beta)-2+\ell=0\Rightarrow\ell=5$


---

## Q13 · Probability · OK · PDF page 10

Let $X$ be a random variable, and let $P(X=x)$ denote the probability that $X$ takes the value $x$. Suppose that the points $(x,P(X=x))$, $x=0,1,2,3,4$, lie on a fixed straight line in the $xy$-plane, and $P(X=x)=0$ for all $x\in\mathbb{R}-\{0,1,2,3,4\}$. If the mean of $X$ is $\frac{5}{2}$, and the variance of $X$ is $\alpha$, then the value of $24\alpha$ is \_\_\_\_\_\_.


**Answer:** 42 (± 0)

**Solution:**

Let $P(X=0)=a,\ P(X=1)=b,\ P(X=2)=c,\ P(X=3)=d,\ P(X=4)=e$.

Let the fixed straight line be $y=mx+\lambda$. Since $(0,a),(1,b),(2,c),(3,d),(4,e)$ all lie on it, $\dfrac{b-a}{1}=\dfrac{c-b}{1}=\dfrac{d-c}{1}=\dfrac{e-d}{1}=m$, so $a,b,c,d,e$ are in A.P.

$\sum p(x)=1\Rightarrow a+b+c+d+e=1\Rightarrow(a+e)+(b+d)+c=1\Rightarrow 2c+2c+c=1\Rightarrow c=\dfrac{1}{5}$

So $a,b,c,d,e$ are $\dfrac{1}{5}-2\beta,\ \dfrac{1}{5}-\beta,\ \dfrac{1}{5},\ \dfrac{1}{5}+\beta,\ \dfrac{1}{5}+2\beta$.

Mean $=\dfrac{5}{2}\Rightarrow b+2c+3d+4e=\dfrac{5}{2}\Rightarrow\dfrac{1}{5}-\beta+\dfrac{2}{5}+\dfrac{3}{5}+3\beta+\dfrac{4}{5}+8\beta=\dfrac{5}{2}$

$\Rightarrow 10\beta+2=\dfrac{5}{2}\Rightarrow\beta=\dfrac{1}{20}$. So $b=\dfrac{3}{20},\ c=\dfrac{4}{20},\ d=\dfrac{5}{20},\ e=\dfrac{6}{20}$.

Variance $\alpha=\sum X^2p(X)-(\text{mean})^2=b+4c+9d+16e-\dfrac{25}{4}$

$=\dfrac{3}{20}+4\left(\dfrac{4}{20}\right)+9\left(\dfrac{5}{20}\right)+16\left(\dfrac{6}{20}\right)-\dfrac{25}{4}=\dfrac{3+16+45+96}{20}-\dfrac{25}{4}=8-\dfrac{25}{4}=\dfrac{7}{4}$

$\therefore\ 24\alpha=24\left(\dfrac{7}{4}\right)=42$


---

## Q14 · Matrices · OK · PDF page 11

Let $\alpha$ and $\beta$ be the distinct roots of the equation $x^2+x-1=0$. Consider the set $T=\{1,\alpha,\beta\}$. For a $3\times 3$ matrix $M=(a_{ij})_{3\times 3}$, define $R_i=a_{i1}+a_{i2}+a_{i3}$ and $C_j=a_{1j}+a_{2j}+a_{3j}$ for $i=1,2,3$ and $j=1,2,3$.

Match each entry in List-I to the correct entry in List-II.

List-I

(P) The number of matrices $M=(a_{ij})_{3\times 3}$ with all entries in $T$ such that $R_i=C_j=0$ for all $i,j$, is

(Q) The number of symmetric matrices $M=(a_{ij})_{3\times 3}$ with all entries in $T$ such that $C_j=0$ for all $j$, is

(R) Let $M=(a_{ij})_{3\times 3}$ be a skew symmetric matrix such that $a_{ij}\in T$ for $i>j$. Then the number of elements in the set $\left\lbrace\begin{pmatrix}x\\y\\z\end{pmatrix}: x,y,z\in\mathbb{R},\ M\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}a_{12}\\0\\-a_{23}\end{pmatrix}\right\rbrace$ is

(S) Let $M=(a_{ij})_{3\times 3}$ be a matrix with all entries in $T$ such that $R_i=0$ for all $i$. Then the absolute value of the determinant of $M$ is

List-II

(1) 1

(2) 12

(3) infinite

(4) 6

(5) 0

The correct option is

- **(A)** (P) $\to$ (4), (Q) $\to$ (2), (R) $\to$ (5), (S) $\to$ (1)
- **(B)** (P) $\to$ (2), (Q) $\to$ (4), (R) $\to$ (1), (S) $\to$ (5)
- **(C)** (P) $\to$ (2), (Q) $\to$ (4), (R) $\to$ (3), (S) $\to$ (5) ✅
- **(D)** (P) $\to$ (1), (Q) $\to$ (5), (R) $\to$ (3), (S) $\to$ (4)

**Answer:** C

**Solution:**

$\alpha+\beta=-1$, so $1+\alpha+\beta=0$.

(P) $3!\times 2=12$

(Q) The first row must be a permutation of $1,\alpha,\beta$, with the rest fixed by symmetry: $\begin{bmatrix}1&\alpha&\beta\\\alpha&\cdot&\cdot\\\beta&\cdot&\cdot\end{bmatrix}$, giving $3!\times 1=6$

(S) Obviously 0, since each row sums to 0.

(R) $\begin{bmatrix}0&-1&-\alpha\\1&0&-\beta\\\alpha&\beta&0\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}=\begin{bmatrix}-1\\0\\-\beta\end{bmatrix}$; $D=0$, so there are infinitely many such solutions.


---

## Q15 · Conic Sections · OK · PDF page 12

Let the straight line $y=2x$ touch a circle with center $(0,\alpha)$, $\alpha>0$, and radius $r$ at a point $A_1$. Let $B_1$ be the point on the circle such that the line segment $A_1B_1$ is a diameter of the circle. Let $\alpha+r=5+\sqrt{5}$.

Match each entry in List-I to the correct entry in List-II.

List-I

(P) $\alpha$ equals

(Q) $r$ equals

(R) $A_1$ equals

(S) $B_1$ equals

List-II

(1) $(-2,4)$

(2) $\sqrt{5}$

(3) $(-2,6)$

(4) 5

(5) $(2,4)$

The correct option is

- **(A)** (P) $\to$ (4), (Q) $\to$ (2), (R) $\to$ (1), (S) $\to$ (3)
- **(B)** (P) $\to$ (2), (Q) $\to$ (4), (R) $\to$ (1), (S) $\to$ (3)
- **(C)** (P) $\to$ (4), (Q) $\to$ (2), (R) $\to$ (5), (S) $\to$ (3) ✅
- **(D)** (P) $\to$ (2), (Q) $\to$ (4), (R) $\to$ (3), (S) $\to$ (5)

**Answer:** C

**Solution:**

<img src="images/jeeadv-2024-p1-mat-q15/1.png" alt="the line y = 2x touching a circle centred on the y-axis at (0, alpha) with radius r at A1, and B1 the other end of the diameter through A1">

The distance from $(0,\alpha)$ to the line $2x-y=0$ is $\dfrac{\alpha}{\sqrt{5}}=r$, so $\alpha=\sqrt{5}\,r$.

$\alpha+r=5+\sqrt{5}\Rightarrow\sqrt{5}r+r=5+\sqrt{5}\Rightarrow r=\dfrac{5+\sqrt{5}}{\sqrt{5}+1}=\sqrt{5}$

$\alpha=5$, so the circle is $x^2+(y-5)^2=5$, i.e. $x^2+y^2-10y+20=0$.

The tangent is $2x-y=0$; the line $A_1B_1$ is perpendicular to it through the centre: $x+2y=10$.

Solving: $5x=10\Rightarrow x=2,\ y=4$, so $A_1=(2,4)$ and $B_1=(-2,6)$.


---

## Q16 · Three Dimensional Geometry · OK · PDF page 14

Let $\gamma\in\mathbb{R}$ be such that the lines $L_1:\dfrac{x+11}{1}=\dfrac{y+21}{2}=\dfrac{z+29}{3}$ and $L_2:\dfrac{x+16}{3}=\dfrac{y+11}{2}=\dfrac{z+4}{\gamma}$ intersect. Let $R_1$ be the point of intersection of $L_1$ and $L_2$. Let $O=(0,0,0)$, and $\hat{n}$ denote a unit normal vector to the plane containing both the lines $L_1$ and $L_2$.

Match each entry in List-I to the correct entry in List-II.

List-I

(P) $\gamma$ equals

(Q) A possible choice for $\hat{n}$ is

(R) $\overrightarrow{OR_1}$ equals

(S) A possible value of $\overrightarrow{OR_1}\cdot\hat{n}$ is

List-II

(1) $-\hat{i}-\hat{j}+\hat{k}$

(2) $\sqrt{\dfrac{3}{2}}$

(3) 1

(4) $\dfrac{1}{\sqrt{6}}\hat{i}-\dfrac{2}{\sqrt{6}}\hat{j}+\dfrac{1}{\sqrt{6}}\hat{k}$

(5) $\sqrt{\dfrac{2}{3}}$

The correct option is

- **(A)** (P) $\to$ (3), (Q) $\to$ (4), (R) $\to$ (1), (S) $\to$ (2)
- **(B)** (P) $\to$ (5), (Q) $\to$ (4), (R) $\to$ (1), (S) $\to$ (2)
- **(C)** (P) $\to$ (3), (Q) $\to$ (4), (R) $\to$ (1), (S) $\to$ (5) ✅
- **(D)** (P) $\to$ (3), (Q) $\to$ (1), (R) $\to$ (4), (S) $\to$ (5)

**Answer:** C

**Solution:**

Point on $L_1$: $P(\lambda_1-11,\ 2\lambda_1-21,\ 3\lambda_1-29)$

Point on $L_2$: $Q(3\lambda_2-16,\ 2\lambda_2-11,\ \gamma\lambda_2-4)$

$P=Q$: $\lambda_1-11=3\lambda_2-16$, $2\lambda_1-21=2\lambda_2-11$

$\Rightarrow\lambda_1-3\lambda_2=-5$ and $\lambda_1-\lambda_2=5$, so $\lambda_2=5$ and $\lambda_1=10$.

Also $3\lambda_1-29=\gamma\lambda_2-4\Rightarrow 30-29=5\gamma-4\Rightarrow\gamma=1$.

Point of intersection $P=Q=(-1,-1,1)$.

The plane containing $L_1$ and $L_2$: $\begin{vmatrix}x+11&y+21&z+29\\1&2&3\\3&2&1\end{vmatrix}=0$

$(x+11)(2-6)-(y+21)(1-9)+(z+29)(2-6)=0\Rightarrow(x+11)(-4)-(y+21)(-8)+(z+29)(-4)=0$

$\Rightarrow x+11-2y-42+z+29=0\Rightarrow x-2y+z-2=0$

(P) $\gamma=1$, so (P) $\to$ (3).

(Q) $\hat{n}=\dfrac{\hat{i}-2\hat{j}+\hat{k}}{\sqrt{6}}$, so (Q) $\to$ (4).

(R) $\overrightarrow{OR_1}=-\hat{i}-\hat{j}+\hat{k}$, so (R) $\to$ (1).

(S) $\overrightarrow{OR_1}\cdot\hat{n}=\dfrac{-1+2+1}{\sqrt{6}}=\sqrt{2/3}$, so (S) $\to$ (5).


---

## Q17 · Continuity and Differentiability · OK · PDF page 15

Let $f:\mathbb{R}\to\mathbb{R}$ and $g:\mathbb{R}\to\mathbb{R}$ be functions defined by


$$
f(x)=\begin{cases}x|x|\sin\left(\dfrac{1}{x}\right), & x\neq 0,\\ 0, & x=0,\end{cases}\quad\text{and}\quad g(x)=\begin{cases}1-2x, & 0\le x\le\dfrac{1}{2},\\ 0, & \text{otherwise}.\end{cases}
$$


Let $a,b,c,d\in\mathbb{R}$. Define the function $h:\mathbb{R}\to\mathbb{R}$ by


$$
h(x)=a\,f(x)+b\left(g(x)+g\left(\dfrac{1}{2}-x\right)\right)+c\left(x-g(x)\right)+d\,g(x),\ x\in\mathbb{R}.
$$


Match each entry in List-I to the correct entry in List-II.

List-I

(P) If $a=0,\ b=1,\ c=0,$ and $d=0$, then

(Q) If $a=1,\ b=0,\ c=0,$ and $d=0$, then

(R) If $a=0,\ b=0,\ c=1,$ and $d=0$, then

(S) If $a=0,\ b=0,\ c=0,$ and $d=1$, then

List-II

(1) $h$ is one-one.

(2) $h$ is onto.

(3) $h$ is differentiable on $\mathbb{R}$.

(4) the range of $h$ is $[0,1]$.

(5) the range of $h$ is $\{0,1\}$.

The correct option is

- **(A)** (P) $\to$ (4), (Q) $\to$ (3), (R) $\to$ (1), (S) $\to$ (2)
- **(B)** (P) $\to$ (5), (Q) $\to$ (2), (R) $\to$ (4), (S) $\to$ (3)
- **(C)** (P) $\to$ (5), (Q) $\to$ (3), (R) $\to$ (2), (S) $\to$ (4) ✅
- **(D)** (P) $\to$ (4), (Q) $\to$ (2), (R) $\to$ (1), (S) $\to$ (3)

**Answer:** C

**Solution:**

(P) $a=0,b=1,c=0,d=0$: $h(x)=g(x)+g\left(\frac{1}{2}-x\right),\ x\in\mathbb{R}$, where $g\left(\frac{1}{2}-x\right)=\begin{cases}2x,&0\le x\le\frac{1}{2}\\0,&\text{otherwise}\end{cases}$

so $h(x)=\begin{cases}1,&0\le x\le\frac{1}{2}\\0,&\text{otherwise}\end{cases}$. The range is $\{0,1\}$: (P) $\to$ (5).

(Q) $a=1,b=c=d=0$: $h(x)=f(x)=\begin{cases}-x^2\sin(1/x),&x\lt 0\\0,&x=0\\x^2\sin(1/x),&x>0\end{cases}$, which is continuous and differentiable at all $x\in\mathbb{R}$: (Q) $\to$ (3).

(R) $a=0,b=0,c=1,d=0$: $h(x)=x-g(x)=\begin{cases}x-1+2x,&0\le x\le\frac{1}{2}\\x,&\text{otherwise}\end{cases}=\begin{cases}3x-1,&0\le x\le\frac{1}{2}\\x,&\text{otherwise}\end{cases}$

<img src="images/jeeadv-2024-p1-mat-q17/1.png" alt="graph of h(x): the line y = x for x outside [0, 1/2] and the steeper line y = 3x - 1 on [0, 1/2], with an open circle at the origin and the value -1 marked on the y-axis">

$h$ is onto: (R) $\to$ (2).

(S) $a=0,b=0,c=0,d=1$: $h(x)=g(x)$

<img src="images/jeeadv-2024-p1-mat-q17/2.png" alt="graph of g(x): a line falling from 1 at x = 0 to 0 at x = 1/2, and 0 elsewhere">

The range is $[0,1]$: (S) $\to$ (4).
