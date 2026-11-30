"""2013 (offline) Maths (Q31-Q60), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-offline-mat")
q, img, at = paper.q, paper.img, paper.at

at(17)

q(31, "Application of Derivatives",
  p(r"The real number k for which the equation, \(2x^3 + 3x + k = 0\) has two distinct real roots in [0, 1]"),
  opts(r"lies between \(-1\) and 0", r"does not exist", r"lies between 1 and 2", r"lies between 2 and 3"),
  ["B"],
  p(r"\(f(x) = 2x^3 + 3x + k\)",
    r"As \(f'(x) = 6x^2 + 3\) (always +ve)",
    r"so it is strictly increasing",
    r"so equation has only one root.",
    r"Therefore no value of k."))

q(32, "Determinants",
  p(r"The number of values of k, for which the system of equation : \((k + 1)x + 8y = 4k,\; kx + (k + 3)y = 3k - 1\), has no solution, is -"),
  opts(r"2", r"3", r"infinite", r"1"),
  ["D"],
  p(r"\(\Delta = \begin{vmatrix} k + 1 & 8 \\ k & k + 3 \end{vmatrix} = 0\)",
    r"\((k + 1)(k + 3) - 8k = 0\)",
    r"\(k^2 + 4k + 3 - 8k = 0\)",
    r"\(k^2 - 4k + 3 = 0\)",
    r"\((k - 1)(k - 3) = 0\)",
    r"\(k = 1, 3\)",
    r"Then \(\Delta_x = \begin{vmatrix} 4k & 8 \\ 3k - 1 & k + 3 \end{vmatrix} = 0\)",
    r"\(\Delta_x \Rightarrow (k^2 - 3k + 2) = 0\)",
    r"\(\Delta_x \Rightarrow (k - 1)(k - 2) = 0\)",
    r"\(k = 1, 2\)",
    r"\(\Delta_x \neq 0\) at \(k = 3\)",
    r"No. of values of k is only one."))

q(33, "Matrices",
  p(r"If \(P = \begin{bmatrix} 1 & \alpha & 3 \\ 1 & 3 & 3 \\ 2 & 4 & 4 \end{bmatrix}\) is the adjoint of a \(3 \times 3\) matrix A and \(|A| = 4\), then \(\alpha\) is equal to -"),
  opts(r"5", r"0", r"4", r"11"),
  ["D"],
  p(r"\(|P| = 1(12 - 12) - \alpha(4 - 6) + 3(4 - 6)\)",
    r"\(|P| = 0 + 2\alpha - 6\)",
    r"\(|P| = 2(\alpha - 3)\)",
    r"\(P = \text{adj. } A\)",
    r"\(|P| = |\text{adj. } A| = |A|^2\)",
    r"\(2(\alpha - 3) = 16\)",
    r"\(\alpha - 3 = 8\)",
    r"\(\alpha = 11\)"))

at(18)

q(34, "Permutations and Combinations",
  p(r"Let \(T_n\) be the number of all possible triangles formed by joining vertices of an n-sided regular polygon. If \(T_{n+1} - T_n = 10\) then the value of n is -"),
  opts(r"10", r"8", r"7", r"5"),
  ["D"],
  p(r"\({}^{n+1}C_3 - {}^nC_3 = 10\)",
    r"\(\Rightarrow \dfrac{(n + 1)!}{(n - 2)!\,3!} - \dfrac{n!}{3!\,(n - 3)!} = 10\)",
    r"\(\Rightarrow \dfrac{n!}{3!\,(n - 3)!}\left[\dfrac{(n + 1)}{(n - 2)} - 1\right] = 10\)",
    r"\(\Rightarrow \dfrac{n(n - 1)(n - 2)}{6}\left[\dfrac{n + 1 - n + 2}{(n - 2)}\right] = 10\)",
    r"\(n(n - 1) = 20\)",
    r"\(n^2 - n - 20 = 0\)",
    r"\((n - 5)(n + 4) = 0\)",
    r"\(n = 5\)"))

q(35, "Integrals",
  p(r"At present, a firm is manufacturing 2000 items. It is estimated that the rate of change of production P w.r.t. additional number of workers x is given by \(\dfrac{dP}{dx} = 100 - 12\sqrt{x}\). If the firm employs 25 more workers, then the new level of production of items is -"),
  opts(r"3500", r"4500", r"2500", r"3000"),
  ["A"],
  p(r"\(dP = (100 - 12\sqrt{x})\,dx\)",
    r"\(P = 100x - 12 \cdot \dfrac{2}{3} \cdot x^{3/2} + c\)",
    r"\(P = 100x - 8x^{3/2} + c\)",
    r"At \(x = 0 \Rightarrow c = P = 2000\)",
    r"\(P = 100x - 8x^{3/2} + 2000\)",
    r"\(P = 100 \times 25 - 8 \times 125 + 2000\)",
    r"\(= 2500 - 1000 + 2000\)",
    r"\(= 3500\)"))

at(19)

q(36, "Trigonometric Functions",
  p(r"ABCD is a trapezium such that AB and CD are parallel and \(BC \perp CD\). If \(\angle ADB = \theta\), \(BC = p\) and \(CD = q\), then AB is equal to -"),
  opts(r"\(\dfrac{p^2 + q^2}{p^2\cos\theta + q^2\sin\theta}\)", r"\(\dfrac{(p^2 + q^2)\sin\theta}{(p\cos\theta + q\sin\theta)^2}\)",
       r"\(\dfrac{(p^2 + q^2)\sin\theta}{p\cos\theta + q\sin\theta}\)", r"\(\dfrac{p^2 + q^2\cos\theta}{p\cos\theta + q\sin\theta}\)"),
  ["C"],
  p(img(36, 19, (180, 310, 510, 530), "trapezium ABCD with C at top left, D at top right, B at bottom left and A at bottom right; CD = q, BC = p with a right angle at C, diagonal BD of length root of p squared plus q squared; angle CDB = alpha, angle ADB = theta, angle BAD = 180 degrees minus (theta plus alpha); a dashed perpendicular from D meets AB at E"),
    r"By Sine rule",
    r"\(\dfrac{\sin\theta}{AB} = \dfrac{\sin(\pi - (\theta + \alpha))}{\sqrt{p^2 + q^2}}\)",
    r"\(AB = \dfrac{\sqrt{p^2 + q^2}\,\sin\theta}{\sin(\theta + \alpha)}\)",
    r"\(AB = \dfrac{\sqrt{p^2 + q^2}\,\sin\theta}{\sin\theta\cos\alpha + \cos\theta\sin\alpha}\)",
    r"Then \(AB = \dfrac{\sqrt{p^2 + q^2}\,\sin\theta}{\sin\theta\left(\dfrac{q}{\sqrt{p^2 + q^2}}\right) + \cos\theta\left(\dfrac{p}{\sqrt{p^2 + q^2}}\right)}\)",
    r"So, \(AB = \dfrac{(p^2 + q^2)\sin\theta}{q\sin\theta + p\cos\theta}\)"))

q(37, "Statistics",
  p(r"All the students of a class performed poorly in Mathematics. The teacher decided to give grace marks of 10 to each of the students. Which of the following statistical measures will not change even after the grace marks were given ?"),
  opts(r"mode", r"variance", r"mean", r"median"),
  ["B"],
  p(r"If variance of",
    r"\(x_1, x_2, x_3, \ldots, x_n\) is \(\sigma^2\)",
    r"then variance of",
    r"\(x_1 + k, x_2 + k, \ldots, x_n + k\) is also \(\sigma^2\)"))

at(20)

q(38, "Straight Lines",
  p(r"A ray of light along \(x + \sqrt{3}y = \sqrt{3}\) gets reflected upon reaching x-axis, the equation of the reflected ray is -"),
  opts(r"\(y = \sqrt{3}x - \sqrt{3}\)", r"\(\sqrt{3}y = x - 1\)", r"\(y = x + \sqrt{3}\)", r"\(\sqrt{3}y = x - \sqrt{3}\)"),
  ["D"],
  p(img(38, 20, (185, 265, 470, 480), "the incident ray coming down from the upper left to the point (root 3, 0) on the x-axis making 30 degrees with the x-axis, and the reflected ray going up to the right making 30 degrees with the x-axis, with a dashed normal at that point"),
    r"\(y - 0 = \tan 30^\circ(x - \sqrt{3})\)",
    r"\(y = \dfrac{1}{\sqrt{3}}(x - \sqrt{3})\)",
    r"\(\sqrt{3}y = x - \sqrt{3}\)."))

q(39, "Application of Integrals",
  p(r"The area (in square units) bounded by the curves \(y = \sqrt{x}\), \(2y - x + 3 = 0\), x-axis, and lying in the first quadrant is -"),
  opts(r"18", r"\(\dfrac{27}{4}\)", r"9", r"36"),
  ["C"],
  p(img(39, 20, (185, 875, 495, 1110), "the curve y equals root x from the origin to the point (9, 3) and the line 2y minus x plus 3 equals 0 through (3, 0) and (9, 3); the region between the curve and the line, above the x-axis, is hatched"),
    r"\(y = \sqrt{x}\) ....(1)",
    r"\(2y - x + 3 = 0\) ....(2)",
    r"solving (1) & (2)",
    r"\(2y - y^2 + 3 = 0\)",
    r"\(y^2 - 2y - 3 = 0\)",
    r"\((y - 3)(y + 1) = 0\)",
    r"\(y = 3, y = -1\)",
    r"Point of intersection (9, 3).",
    r"Area \(= \displaystyle\int_0^9 \sqrt{x}\,dx - \dfrac{1}{2} \cdot 6 \cdot 3\)",
    r"\(= \dfrac{2}{3}\left(x^{3/2}\right)_0^9 - 9\)",
    r"\(= \dfrac{2}{3}(27) - 9\)",
    r"\(= 18 - 9\)",
    r"\(= 9\)"))

at(21)

q(40, "Complex Numbers and Quadratic Equations",
  p(r"If z is a complex number of unit modulus and argument \(\theta\), then \(\arg\left(\dfrac{1 + z}{1 + \bar{z}}\right)\) equals -"),
  opts(r"\(\theta\)", r"\(\pi - \theta\)", r"\(-\theta\)", r"\(\dfrac{\pi}{2} - \theta\)"),
  ["A"],
  p(r"\(\text{Arg}\left(\dfrac{1 + z}{1 + \bar{z}}\right)\)",
    r"\(= \text{Arg}\left(\dfrac{1 + z}{1 + \dfrac{1}{z}}\right)\)",
    r"\(= \text{Arg}\left(\left(\dfrac{1 + z}{1 + z}\right)z\right)\)",
    r"\(= \text{Arg}\, z\)",
    r"\(= \theta\)"))

q(41, "Integrals",
  p(r"If \(\displaystyle\int f(x)\,dx = \psi(x)\), then \(\displaystyle\int x^5 f(x^3)\,dx\) is equal to -"),
  opts(r"\(\dfrac{1}{3}x^3\psi(x^3) - \displaystyle\int x^2\psi(x^3)\,dx + C\)",
       r"\(\dfrac{1}{3}\left[x^3\psi(x^3) - \displaystyle\int x^3\psi(x^3)\,dx\right] + C\)",
       r"\(\dfrac{1}{3}\left[x^3\psi(x^3) - \displaystyle\int x^2\psi(x^3)\,dx\right] + C\)",
       r"\(\dfrac{1}{3}x^3\psi(x^3) - 3\displaystyle\int x^3\psi(x^3)\,dx + C\)"),
  ["A"],
  p(r"\(\displaystyle\int x^3 \cdot x^2 f(x^3)\,dx\) \quad \(x^3 = t\)",
    r"\(= \dfrac{1}{3}\displaystyle\int \underset{\text{I}}{t} \cdot \underset{\text{II}}{f(t)}\,dt\)",
    r"\(= \dfrac{1}{3}\left[t \cdot \psi(t) - \displaystyle\int \psi(t)\,dt\right] + C\)",
    r"\(= \dfrac{1}{3}\left[x^3 \cdot \psi(x^3) - \displaystyle\int \psi(x^3)\,dx^3\right] + C\)",
    r"\(= \dfrac{1}{3}\left[x^3 \cdot \psi(x^3) - \dfrac{1}{3}\displaystyle\int \psi(x^3)\,3x^2\,dx\right] + C\)",
    r"\(= \dfrac{1}{3}\left[x^3\psi(x^3)\right] - \displaystyle\int \psi(x^3)\,x^2\,dx + C\)"))

at(22)

q(42, "Permutations and Combinations",
  p(r"Let A and B be two sets containing 2 elements and 4 elements respectively. The number of subsets of \(A \times B\) having 3 or more elements is -"),
  opts(r"219", r"211", r"256", r"220"),
  ["A"],
  p(r"\(n(A) = 2\),",
    r"\(n(B) = 4\)",
    r"\(n(A \times B) = 8\)",
    r"No. of subsets of \((A \times B)\) containing atleast '3' elements is",
    r"\(= {}^8C_3 + {}^8C_4 + {}^8C_5 + {}^8C_6 + {}^8C_7 + {}^8C_8\)",
    r"\(= 2^8 - {}^8C_0 - {}^8C_1 - {}^8C_2\)",
    r"\(= 256 - 1 - 8 - 28\)",
    r"\(= 219\)"))

q(43, "Three Dimensional Geometry",
  p(r"If the lines \(\dfrac{x - 2}{1} = \dfrac{y - 3}{1} = \dfrac{z - 4}{-k}\) and \(\dfrac{x - 1}{k} = \dfrac{y - 4}{2} = \dfrac{z - 5}{1}\) are coplanar, then k can have -"),
  opts(r"exactly two values", r"exactly three values", r"any value", r"exactly one value"),
  ["A"],
  p(r"\(L_1 \to \dfrac{x - 2}{1} = \dfrac{y - 3}{1} = \dfrac{z - 4}{-k}\)",
    r"\(L_2 \to \dfrac{x - 1}{k} = \dfrac{y - 4}{2} = \dfrac{z - 5}{1}\)",
    r"\(L_1\) & \(L_2\) are coplanar.",
    r"\(\therefore \begin{vmatrix} x_2 - x_1 & y_2 - y_1 & z_2 - z_1 \\ a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \end{vmatrix} = 0\)",
    r"\(\Rightarrow \begin{vmatrix} 1 - 2 & 4 - 3 & 5 - 4 \\ 1 & 1 & -k \\ k & 2 & 1 \end{vmatrix} = 0\)",
    r"\(\Rightarrow \begin{vmatrix} -1 & 1 & 1 \\ 1 & 1 & -k \\ k & 2 & 1 \end{vmatrix} = 0\)",
    r"\(-1(1 + 2k) - 1(1 + k^2) + 1(2 - k) = 0\)",
    r"\(-1 - 2k - 1 - k^2 + 2 - k = 0\)",
    r"\(-k^2 - 3k = 0\)",
    r"\(k^2 + 3k = 0\)",
    r"\(k(k + 3) = 0\)",
    r"\(k = 0,\; k = -3\)",
    r"Exact two values."))

at(23)

q(44, "Straight Lines",
  p(r"The x-coordinate of the incentre of the triangle that has the coordinates of mid points of its sides as (0, 1) (1, 1) and (1, 0) is -"),
  opts(r"\(1 + \sqrt{2}\)", r"\(1 - \sqrt{2}\)", r"\(2 + \sqrt{2}\)", r"\(2 - \sqrt{2}\)"),
  ["D"],
  p(img(44, 23, (190, 525, 545, 780), "triangle ABC with A(0, 0), B(0, 2) and C(2, 0) whose side midpoints are P(0, 1), Q(1, 1) and R(1, 0); the sides AB and AC are marked as 2 and BC as 2 root 2"),
    r"\(I \equiv \left(\dfrac{0(2\sqrt{2}) + 0(2) + 2(2)}{2 + 2 + 2\sqrt{2}}, \dfrac{0(2\sqrt{2}) + 2(2) + 0(2)}{2 + 2 + 2\sqrt{2}}\right)\)",
    r"\(I \equiv \left(\dfrac{4}{4 + 2\sqrt{2}}, \dfrac{4}{4 + 2\sqrt{2}}\right)\)",
    r"\(I \equiv \left(\dfrac{2}{2 + \sqrt{2}}, \dfrac{2}{2 + \sqrt{2}}\right)\)",
    r"x-coordinate \(= \dfrac{2}{2 + \sqrt{2}} \times \dfrac{2 - \sqrt{2}}{2 - \sqrt{2}} = 2 - \sqrt{2}\)."))

q(45, "Sets",
  p(r"Consider :",
    r"<b>Statement-I :</b> \((p \wedge \sim q) \wedge (\sim p \wedge q)\) is a fallacy.",
    r"<b>Statement-II:</b> \((p \to q) \leftrightarrow (\sim q \to \sim p)\) is a tautology."),
  opts(r"Statement-I is true; Statement-II is false.", r"Statement-I is false, Statement-II is true.",
       r"Statement-I is true; Statement-II is true; Statement-II is a correct explanation for Statement-I.",
       r"Statement-I is true; Statement-II is true; Statement-II is not a correct explanation for Statement-I."),
  ["D"],
  p(r"Truth table for Statement-I (columns \(p, \sim p, q, \sim q, (p \wedge \sim q), (\sim p \wedge q), (p \wedge \sim q) \wedge (\sim p \wedge q)\)):",
    r"T, F, T, F, F, F, F",
    r"T, F, F, T, T, F, F",
    r"F, T, T, F, F, T, F",
    r"F, T, F, T, F, F, F",
    r"Statement-I is correct.",
    r"Truth table for Statement-II (columns \(p, q, \sim p, \sim q, (p \to q), (\sim q \to \sim p), (p \to q) \leftrightarrow (\sim q \to \sim p)\)):",
    r"T, T, F, F, T, T, T",
    r"T, F, F, T, F, F, T",
    r"F, T, T, F, T, T, T",
    r"F, F, T, T, T, T, T",
    r"Statement-II is correct but not correct explanation."),
  note="The question is on mathematical logic; the taxonomy has no separate chapter for it, so it is filed under Sets. The two truth tables of the solution are typed as rows of T/F values in the printed column order.")

at(24)

q(46, "Complex Numbers and Quadratic Equations",
  p(r"If the equations \(x^2 + 2x + 3 = 0\) and \(ax^2 + bx + c = 0\), \(a, b, c \in R\), have a common root, then a : b : c is -"),
  opts(r"1 : 3 : 2", r"3 : 1 : 2", r"1 : 2 : 3", r"3 : 2 : 1"),
  ["C"],
  p(r"\(x^2 + 2x + 3 = 0\) \quad ....(1)",
    r"\(D = 4 - 4 \times 3 = -8 \lt 0\)",
    r"roots are imaginary",
    r"\(ax^2 + bx + c = 0,\; a, b, c \in R\) \quad ....(2)",
    r"Eq. (1) & (2) have one root common and roots of (1) are imaginary so both roots will be common",
    r"\(\dfrac{a}{1} = \dfrac{b}{2} = \dfrac{c}{3}\)",
    r"\(a : b : c = 1 : 2 : 3\)"))

q(47, "Sequences and Series",
  p(r"The sum of first 20 terms of the sequence 0.7, 0.77, 0.777, ...., is -"),
  opts(r"\(\dfrac{7}{81}(179 + 10^{-20})\)", r"\(\dfrac{7}{9}(99 + 10^{-20})\)",
       r"\(\dfrac{7}{81}(179 - 10^{-20})\)", r"\(\dfrac{7}{9}(99 - 10^{-20})\)"),
  ["A"],
  p(r"\(0.7 + 0.77 + 0.777 + \ldots\) 20 terms",
    r"\(7[0.1 + 0.11 + 0.111 + \ldots\) 20 terms\(]\)",
    r"\(\dfrac{7}{9}[0.9 + 0.99 + 0.999 + \ldots\) 20 terms\(]\)",
    r"\(\dfrac{7}{9}\left[\left(1 - \dfrac{1}{10}\right) + \left(1 - \dfrac{1}{100}\right) + \ldots\right.\) 20 terms\(\left.\right]\)",
    r"\(\dfrac{7}{9}\left[20 - \left(\dfrac{1}{10} + \dfrac{1}{10^2} + \ldots\right.\right.\) 20 terms\(\left.\left.\right)\right]\)",
    r"\(\dfrac{7}{9}\left[20 - \dfrac{\dfrac{1}{10}\left(1 - \dfrac{1}{10^{20}}\right)}{\left(1 - \dfrac{1}{10}\right)}\right]\)",
    r"\(\dfrac{7}{81}\left[180 - 1 + \dfrac{1}{10^{20}}\right] = \dfrac{7}{81}(179 + 10^{-20})\)"))

at(25)

q(48, "Binomial Theorem",
  p(r"The term independent of x in expansion of \(\left(\dfrac{x + 1}{x^{2/3} - x^{1/3} + 1} - \dfrac{x - 1}{x - x^{1/2}}\right)^{10}\) is -"),
  opts(r"210", r"310", r"4", r"120"),
  ["A"],
  p(r"\(\left(\dfrac{(x^{1/3})^3 + 1}{x^{2/3} - x^{1/3} + 1} - \dfrac{(x^{1/2} - 1)(x^{1/2} + 1)}{x^{1/2}(x^{1/2} - 1)}\right)^{10}\)",
    r"\(\left(x^{1/3} + 1 - 1 - \dfrac{1}{x^{1/2}}\right)^{10} = \left(x^{1/3} - \dfrac{1}{x^{1/2}}\right)^{10}\)",
    r"\(T_{r+1} = {}^{10}C_r\,(x^{1/3})^{10-r}\left(-\dfrac{1}{x^{1/2}}\right)^r\)",
    r"\(= {}^{10}C_r\,x^{\frac{10 - r}{3} - \frac{r}{2}}(-1)^r\)",
    r"Term independent of x so \(\dfrac{10 - r}{3} - \dfrac{r}{2} = 0\)",
    r"\(20 - 5r = 0\)",
    r"\(r = 4\)",
    r"\(T_5 = {}^{10}C_4(-1)^4 = 210\)"))

q(49, "Vector Algebra",
  p(r"If the vectors \(\overrightarrow{AB} = 3\hat{i} + 4\hat{k}\) and \(\overrightarrow{AC} = 5\hat{i} - 2\hat{j} + 4\hat{k}\) are the sides of a triangle ABC, then the length of the median through A is -"),
  opts(r"\(\sqrt{33}\)", r"\(\sqrt{45}\)", r"\(\sqrt{18}\)", r"\(\sqrt{72}\)"),
  ["A"],
  p(img(49, 25, (320, 1135, 540, 1290), "triangle ABC with A at the top and B, C at the bottom; D is the midpoint of BC, marked by equal tick marks, and AD is the median drawn from A"),
    r"\(\overrightarrow{AB} = 3\hat{i} + 4\hat{k}\)",
    r"\(\overrightarrow{AC} = 5\hat{i} - 2\hat{j} + 4\hat{k}\)",
    r"\(\overrightarrow{AD} = \dfrac{\overrightarrow{AB} + \overrightarrow{AC}}{2}\)",
    r"\(\overrightarrow{AD} = \dfrac{8\hat{i} - 2\hat{j} + 8\hat{k}}{2}\)",
    r"\(\overrightarrow{AD} = 4\hat{i} - \hat{j} + 4\hat{k}\)",
    r"\(AD = |\overrightarrow{AD}| = \sqrt{4^2 + 1^2 + 4^2}\)",
    r"\(AD = \sqrt{33}\)"))

at(26)

q(50, "Inverse Trigonometric Functions",
  p(r"If x, y, z are in A.P. and \(\tan^{-1}x\), \(\tan^{-1}y\) and \(\tan^{-1}z\) are also in A.P., then -"),
  opts(r"\(6x = 3y = 2z\)", r"\(6x = 4y = 3z\)", r"\(x = y = z\)", r"\(2x = 3y = 6z\)"),
  ["C"],
  p(r"\(\tan^{-1}y - \tan^{-1}x = \tan^{-1}z - \tan^{-1}y\)",
    r"\(\tan^{-1}\left(\dfrac{y - x}{1 + yx}\right) = \tan^{-1}\left(\dfrac{z - y}{1 + zy}\right)\)",
    r"\(\dfrac{y - x}{1 + yx} = \dfrac{z - y}{1 + zy}\)",
    r"\(y - x + zy^2 - xyz = z - y + xyz - y^2x\)",
    r"\(y^2(x + z) + 2y - 2xyz - x - z = 0\)",
    r"\(y^2(2y) = 2xyz\)",
    r"\(y^2 = xz\)",
    r"then x, y, z are in G.P.",
    r"So, \(x = y = z\)"))

q(51, "Application of Derivatives",
  p(r"The intercepts on x-axis made by tangents to the curve, \(y = \displaystyle\int_0^x |t|\,dt,\; x \in R\), which are parallel to the line \(y = 2x\), are equal to -"),
  opts(r"\(\pm 3\)", r"\(\pm 4\)", r"\(\pm 1\)", r"\(\pm 2\)"),
  ["C"],
  p(r"\(y = \displaystyle\int_0^x |t|\,dt,\; x \in R\); parallel to \(y = 2x\), \(m = 2\)",
    r"\(\dfrac{dy}{dx} = |x| = 2 \Rightarrow x = \pm 2\)",
    r"at \(x = 2\)",
    r"\(y = \displaystyle\int_0^2 |t|\,dt = \int_0^2 t\,dt = \left(\dfrac{t^2}{2}\right)_0^2 = 2\)",
    r"Equation of tangent at (2, 2) is",
    r"\(y - 2 = 2(x - 2)\)",
    r"At \(y = 0\)",
    r"\(-1 = x - 2\)",
    r"\(x = 1\)",
    r"at \(x = -2\)",
    r"\(y = \displaystyle\int_0^{-2} |t|\,dt\)",
    r"\(y = -\displaystyle\int_{-2}^0 -t\,dt\)",
    r"\(y = \dfrac{1}{2}\left(t^2\right)_{-2}^0\)",
    r"\(\therefore y = \dfrac{1}{2}(0 - (4)) = -2\)",
    r"Equation of tangent at \((-2, -2)\) is",
    r"\(y + 2 = 2(x + 2)\)",
    r"At \(y = 0\)",
    r"\(1 = x + 2\)",
    r"\(x = -1\)"))

at(27)

q(52, "Three Dimensional Geometry",
  p(r"Distance between two parallel planes \(2x + y + 2z = 8\) and \(4x + 2y + 4z + 5 = 0\) is -"),
  opts(r"\(\dfrac{7}{2}\)", r"\(\dfrac{9}{2}\)", r"\(\dfrac{3}{2}\)", r"\(\dfrac{5}{2}\)"),
  ["A"],
  p(r"\(4x + 2y + 4z + 5 = 0\)",
    r"\(4x + 2y + 4z - 16 = 0\)",
    r"distance \(= \dfrac{|5 + 16|}{\sqrt{16 + 4 + 16}}\)",
    r"\(= \dfrac{21}{6}\)",
    r"\(= \dfrac{7}{2}\)"))

q(53, "Conic Sections",
  p(r"The circle passing through \((1, -2)\) and touching the axis of x at (3, 0) also passes through the point -"),
  opts(r"\((5, -2)\)", r"\((-2, 5)\)", r"\((-5, 2)\)", r"\((2, -5)\)"),
  ["A"],
  p(img(53, 27, (255, 1185, 485, 1345), "circle touching the x-axis at (3, 0) from below, with centre (3, k) joined to the point of contact by a dashed vertical radius and to the point (1, -2) on the circle by a dashed horizontal line; the equation (x minus 3) squared plus (y minus k) squared equals k squared is written below"),
    r"\((x - 3)^2 + (y - k)^2 = k^2\)",
    r"passes through \((1, -2)\)",
    r"\((1 - 3)^2 + (-2 - k)^2 = k^2\)",
    r"\(4 + 4 + 4k + k^2 = k^2\)",
    r"\(4k = -8\)",
    r"\(k = -2\)",
    r"Eq. \((x - 3)^2 + (y + 2)^2 = 4\)",
    r"Now check the option."))

at(28)

q(54, "Conic Sections",
  p(r"The equation of the circle passing through the foci of the ellipse \(\dfrac{x^2}{16} + \dfrac{y^2}{9} = 1\), and having centre at (0, 3) is -"),
  opts(r"\(x^2 + y^2 - 6y - 5 = 0\)", r"\(x^2 + y^2 - 6y + 5 = 0\)", r"\(x^2 + y^2 - 6y - 7 = 0\)", r"\(x^2 + y^2 - 6y + 7 = 0\)"),
  ["C"],
  p(r"\(\dfrac{x^2}{16} + \dfrac{y^2}{9} = 1\)",
    r"\(e = \sqrt{1 - \dfrac{b^2}{a^2}} = \sqrt{1 - \dfrac{9}{16}} = \dfrac{\sqrt{7}}{4}\)",
    r"Focus \(\Rightarrow S\) and \(S'\) \((\pm ae, 0) = \left(\pm 4 \cdot \dfrac{\sqrt{7}}{4}, 0\right) = (\pm\sqrt{7}, 0)\)",
    r"radius, \(r = C_1S = \sqrt{7 + 9} = 4\)",
    r"Circle with centre \(C_1(0, 3)\) passing through \(S(\pm\sqrt{7}, 0)\).",
    r"Eq. of circle is \(\Rightarrow\)",
    r"\((x - 0)^2 + (y - 3)^2 = (4)^2\)",
    r"\(\Rightarrow x^2 + y^2 - 6y + 9 = 16\)",
    r"\(x^2 + y^2 - 6y - 7 = 0\)"))

q(55, "Continuity and Differentiability",
  p(r"If \(y = \sec(\tan^{-1}x)\), then \(\dfrac{dy}{dx}\) at \(x = 1\) is equal to -"),
  opts(r"1", r"\(\sqrt{2}\)", r"\(\dfrac{1}{\sqrt{2}}\)", r"\(\dfrac{1}{2}\)"),
  ["C"],
  p(img(55, 29, (255, 135, 440, 290), "right-angled triangle with perpendicular side x, base 1 and hypotenuse root of 1 plus x squared"),
    r"\(\sec\theta = \sqrt{1 + x^2}\)",
    r"\(y = \sec(\tan^{-1}x)\)",
    r"\(\tan^{-1}x = \theta\)",
    r"\(y = \sqrt{1 + x^2}\)",
    r"\(\dfrac{dy}{dx} = \dfrac{2x}{2\sqrt{1 + x^2}}\)",
    r"\(\left(\dfrac{dy}{dx}\right)_{x=1} = \dfrac{1}{\sqrt{2}}\)"))

at(29)

q(56, "Trigonometric Functions",
  p(r"The expression \(\dfrac{\tan A}{1 - \cot A} + \dfrac{\cot A}{1 - \tan A}\) can be written as -"),
  opts(r"\(\tan A + \cot A\)", r"\(\sec A + \operatorname{cosec} A\)", r"\(\sin A\cos A + 1\)", r"\(\sec A\operatorname{cosec} A + 1\)"),
  ["D"],
  p(r"\(\dfrac{\tan A}{1 - \cot A} + \dfrac{\cot A}{1 - \tan A}\)",
    r"\(\dfrac{\dfrac{\sin A}{\cos A}}{\dfrac{\sin A - \cos A}{\sin A}} + \dfrac{\dfrac{\cos A}{\sin A}}{1 - \dfrac{\sin A}{\cos A}}\)",
    r"\(\dfrac{\sin^2 A}{\cos A(\sin A - \cos A)} + \dfrac{\cos^2 A}{(\cos A - \sin A)\sin A}\)",
    r"\(\dfrac{-\sin^3 A + \cos^3 A}{(\cos A - \sin A)\sin A\cos A}\)",
    r"\(= \dfrac{(\cos A - \sin A)(1 + \sin A\cos A)}{(\cos A - \sin A)\sin A\cos A}\)",
    r"\(= \dfrac{1 + \sin A\cos A}{\cos A\sin A} = (\sec A\operatorname{cosec} A + 1)\)"))

q(57, "Conic Sections",
  p(r"Given : A circle, \(2x^2 + 2y^2 = 5\) and a parabola, \(y^2 = 4\sqrt{5}\,x\).",
    r"<b>Statement-I :</b> An equation of a common tangent to these curves is \(y = x + \sqrt{5}\).",
    r"<b>Statement-II :</b> If the line, \(y = mx + \dfrac{\sqrt{5}}{m}\) \((m \neq 0)\) is their common tangent, then m satisfies \(m^4 - 3m^2 + 2 = 0\),"),
  opts(r"Statement-I is true; Statement-II is false.", r"Statement-I is false; Statement-II is true.",
       r"Statement-I is true; Statement-II is true; Statement-II is a correct explanation for Statement-I.",
       r"Statement-I is true; Statement-II is true; Statement-II is not a correct explanation for Statement-I."),
  ["D"],
  p(r"\(x^2 + y^2 = \dfrac{5}{2}\) \quad .....(1)",
    r"\(y^2 = 4\sqrt{5}\,x\) \quad .....(2)",
    r"\(\Rightarrow 4a = 4\sqrt{5}\)",
    r"Let, \(y = mx + c\) \quad .....(3)",
    r"By (1) & (3) \(\Rightarrow c = \pm\sqrt{\dfrac{5}{2}}\sqrt{(1 + m^2)}\)",
    r"By (2) & (3) \(\Rightarrow c = \dfrac{a}{m} = \dfrac{\sqrt{5}}{m}\)",
    r"\(\Rightarrow c^2 = \dfrac{5}{m^2} = \dfrac{5}{2}(1 + m^2)\)",
    r"\(\Rightarrow m^4 + m^2 - 2 = 0\)",
    r"\(m^2 = t\)",
    r"\(\Rightarrow t^2 + t - 2 = 0\)",
    r"\(\Rightarrow t^2 + 2t - t - 2 = 0\)",
    r"\(\Rightarrow t = -2,\; 1 = m^2\)",
    r"\(\Rightarrow m^2 = t = 1 \Rightarrow m = \pm 1 \Rightarrow c = \pm\sqrt{5}\)",
    r"By (3) \(\Rightarrow y = \pm(x + \sqrt{5}) \Rightarrow\) Eq. of common tangent.",
    r"Now, \(m^2 = 1\) satisfy the given equation in statement-II."),
  note="The working derives \\(m^4 + m^2 - 2 = 0\\) for the common tangent, which differs from the equation printed in Statement-II; \\(m = \\pm 1\\) satisfies both, so the printed answer (4) is kept.")

at(30)

q(58, "Probability",
  p(r"A multiple choice examination has 5 questions. Each question has three alternative answers of which exactly one is correct. The probability that a student will get 4 or more correct answers just by guessing is -"),
  opts(r"\(\dfrac{11}{3^5}\)", r"\(\dfrac{10}{3^5}\)", r"\(\dfrac{17}{3^5}\)", r"\(\dfrac{13}{3^5}\)"),
  ["A"],
  p(r"\(p = \dfrac{1}{3}\) and \(q = \dfrac{2}{3}\); \(n = 5\)",
    r"\(P(r \geq 4) = P(r = 4) + P(r = 5)\)",
    r"\(= {}^5C_4\,p^4 q + {}^5C_5\,p^5\)",
    r"\(= 5 \times \left(\dfrac{1}{3}\right)^4 \times \dfrac{2}{3} + 1 \times \left(\dfrac{1}{3}\right)^5\)",
    r"\(= \dfrac{10 + 1}{3^5} = \dfrac{11}{3^5}\)"))

q(59, "Integrals",
  p(r"<b>Statement-I :</b> The value of the integral \(\displaystyle\int_{\pi/6}^{\pi/3} \dfrac{dx}{1 + \sqrt{\tan x}}\) is equal to \(\dfrac{\pi}{6}\).",
    r"<b>Statement-II :</b> \(\displaystyle\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx\)."),
  opts(r"Statement-I is true; Statement-II is false.", r"Statement-I is false; Statement-II is true.",
       r"Statement-I is true; Statement-II is true; Statement-II is a correct explanation for Statement-I.",
       r"Statement-I is true; Statement-II is true; Statement-II is not a correct explanation for Statement-I."),
  ["B"],
  p(r"From Class notes result",
    r"\(I = \displaystyle\int_{\pi/6}^{\pi/3} \dfrac{dx}{1 + \sqrt{\tan x}}\)",
    r"\(I = \displaystyle\int_{\pi/6}^{\pi/3} \dfrac{dx}{1 + \sqrt{\cot x}} = \int_{\pi/6}^{\pi/3} \dfrac{\sqrt{\tan x}}{1 + \sqrt{\tan x}}\,dx\)",
    r"\(2I = \displaystyle\int_{\pi/6}^{\pi/3} dx = \dfrac{\pi}{3} - \dfrac{\pi}{6} = \dfrac{\pi}{6}\)",
    r"\(I = \dfrac{\pi}{12}\)"))

at(31)

q(60, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 0} \dfrac{(1 - \cos 2x)(3 + \cos x)}{x\tan 4x}\) is equal to -"),
  opts(r"1", r"2", r"\(-\dfrac{1}{4}\)", r"\(\dfrac{1}{2}\)"),
  ["B"],
  p(r"\(\displaystyle\lim_{x \to 0} \dfrac{1 - \cos 2x}{4x^2} \times \lim_{x \to 0} (3 + \cos x) \times \lim_{x \to 0} \dfrac{4x}{\tan 4x}\)",
    r"\(= \dfrac{1}{2} \times 4 \times 1 = 2\)"))

paper.save()
