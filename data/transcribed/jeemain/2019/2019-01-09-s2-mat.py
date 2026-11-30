"""9 Jan 2019 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-09-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(26)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_0\) be a root of the quadratic equation, \(x^2 + x + 1 = 0\). If \(z = 3 + 6i z_0^{81} - 3i z_0^{93}\), then \(\arg z\) is equal to :"),
  opts(r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{3}\)", r"\(0\)", r"\(\frac{\pi}{4}\)"),
  ["D"],
  p(r"\(1 + x + x^2 = 0\)",
    r"\(x = \frac{-1 \pm \sqrt{1 - 4}}{2} = \frac{-1 \pm i\sqrt{3}}{2}\)",
    r"\(z_0 = w,\ w^2\)",
    r"Now \(z = 3 + 6i z_0^{81} - 3i z_0^{93}\)",
    r"\(z = 3 + 6i w^{81} - 3i w^{93}\) \(\quad (w^{93} = w^{81} = 1)\)",
    r"\(\Rightarrow z = 3 + 3i\)",
    r"then \(\arg(z) = \tan^{-1}\left(\frac{3}{3}\right) = \tan^{-1}(1) = \frac{\pi}{4}\)"))

q(2, "Differential Equations",
  p(r"Let \(f : [0, 1] \to \mathbb{R}\) be such that \(f(xy) = f(x) \cdot f(y)\), for all \(x, y \in [0, 1]\), and \(f(0) \neq 0\). If \(y = y(x)\) satisfies the differential equation, \(\frac{dy}{dx} = f(x)\) with \(y(0) = 1\), then \(y\left(\frac{1}{4}\right) + y\left(\frac{3}{4}\right)\) is equal to :"),
  opts(r"\(2\)", r"\(3\)", r"\(5\)", r"\(4\)"),
  ["B"],
  p(r"If \(f(xy) = f(x) f(y)\ \forall\ x, y \in \mathbb{R}\) and \(f(0) \neq 0\)",
    r"put \(x = y = 0\)",
    r"\(\Rightarrow f(0) = [f(0)]^2\)",
    r"\(\Rightarrow f(0) = 1\)",
    r"put \(y = 0 \Rightarrow f(0) = f(x) f(0)\)",
    r"\(\Rightarrow f(x) = 1\)",
    r"given that \(\frac{dy}{dx} = f(x)\)",
    r"\(\therefore \frac{dy}{dx} = 1 \Rightarrow y = x + k\)",
    r"given that \(y(0) = 1\)",
    r"\(\therefore k = 1\)",
    r"hence \(y = x + 1\)",
    r"\(y\left(\frac{1}{4}\right) + y\left(\frac{3}{4}\right) = \left(\frac{1}{4} + 1\right) + \left(\frac{3}{4} + 1\right) = 3\)"))

at(27)

q(3, "Binomial Theorem",
  p(r"The coefficient of \(t^4\) in the expansion of \(\left(\frac{1 - t^6}{1 - t}\right)^3\) is :"),
  opts(r"\(15\)", r"\(10\)", r"\(14\)", r"\(12\)"),
  ["A"],
  p(r"\(\left(\frac{1 - t^6}{1 - t}\right)^3\)",
    r"\(= (1 - t^6)^3 (1 - t)^{-3}\)",
    r"\(= (1 - {}^3C_1 t^6 + {}^3C_2 t^{12} - {}^3C_3 t^{18}) \times (1 - t)^{-3}\)",
    r"coefficient of \(t^4\) is \(1 \times\) coefficient of \(t^4\) in \((1 - t)^{-3}\)",
    r"\(= 1 \times {}^{3 + 4 - 1}C_4\) (By multinomial theorem)",
    r"\(= {}^6C_4 = 15\)"))

q(4, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \hat{j} + \sqrt{2}\hat{k}\), \(\vec{b} = b_1\hat{i} + b_2\hat{j} + \sqrt{2}\hat{k}\) and \(\vec{c} = 5\hat{i} + \hat{j} + \sqrt{2}\hat{k}\) be three vectors such that the projection vector of \(\vec{b}\) on \(\vec{a}\) is \(\vec{a}\). If \(\vec{a} + \vec{b}\) is perpendicular to \(\vec{c}\), then \(|\vec{b}|\) is equal to :"),
  opts(r"\(4\)", r"\(\sqrt{22}\)", r"\(6\)", r"\(\sqrt{32}\)"),
  ["C"],
  p(r"Projection of \(\vec{b}\) on \(\vec{a}\) is \(\vec{a}\)",
    r"\(\therefore \frac{\vec{b} \cdot \vec{a}}{|\vec{a}|} = |\vec{a}|\)",
    r"\(\Rightarrow \frac{b_1 + b_2 + 2}{2} = 2\)",
    r"\(\Rightarrow b_1 + b_2 = 2\) \(\quad \ldots (1)\)",
    r"and \(\vec{a} + \vec{b}\) is perpendicular to \(\vec{c}\)",
    r"\(\Rightarrow (\vec{a} + \vec{b}) \cdot \vec{c} = 0\)",
    r"\(\Rightarrow 5(b_1 + 1) + (b_2 + 1) + \sqrt{2}(2\sqrt{2}) = 0\)",
    r"\(\Rightarrow 5b_1 + b_2 + 10 = 0\) \(\quad \ldots (2)\)",
    r"solving (1) &amp; (2)",
    r"\(b_1 = -3\) and \(b_2 = 5\)",
    r"\(\Rightarrow |\vec{b}| = \sqrt{9 + 25 + 2} = 6\)"))

at(28)

q(5, "Integrals",
  p(r"If \(f(x) = \displaystyle\int \frac{5x^8 + 7x^6}{(x^2 + 1 + 2x^7)^2}\,dx\), \((x \geq 0)\), and \(f(0) = 0\), then the value of \(f(1)\) is :"),
  opts(r"\(-\frac{1}{2}\)", r"\(-\frac{1}{4}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{2}\)"),
  ["C"],
  p(r"\(f(x) = \displaystyle\int \frac{5x^8 + 7x^6}{(x^2 + 1 + 2x^7)^2}\,dx\)",
    r"\(f(x) = \displaystyle\int \frac{5x^8 + 7x^6}{x^{14}(x^{-5} + x^{-7} + 2)^2}\,dx\)",
    r"\(f(x) = \displaystyle\int \frac{5x^{-6} + 7x^{-8}}{(x^{-5} + x^{-7} + 2)^2}\,dx\)",
    r"\(x^{-5} + x^{-7} + 2 = t\)",
    r"\((-5x^{-6} - 7x^{-8})dx = dt\)",
    r"\((5x^{-6} + 7x^{-8})dx = -dt\)",
    r"\(f(x) = \displaystyle\int \frac{-dt}{t^2} = \frac{1}{t} + c\)",
    r"\(f(x) = \frac{1}{x^{-5} + x^{-7} + 2} + c\)",
    r"\(f(x) = \frac{x^7}{x^2 + 1 + 2x^7} + c\)",
    r"\(f(0) = 0 \quad \therefore c = 0\)",
    r"\(f(x) = \frac{x^7}{x^2 + 1 + 2x^7}\)",
    r"\(f(1) = \frac{1}{1 + 1 + 2} = \frac{1}{4}\)"))

q(6, "Continuity and Differentiability",
  p(r"If \(x = 3\tan t\) and \(y = 3\sec t\), then the value of \(\frac{d^2y}{dx^2}\) at \(t = \frac{\pi}{4}\), is :"),
  opts(r"\(\frac{3}{2\sqrt{2}}\)", r"\(\frac{1}{6}\)", r"\(\frac{1}{6\sqrt{2}}\)", r"\(\frac{1}{3\sqrt{2}}\)"),
  ["C"],
  p(r"\(x = 3\tan t\) and \(y = 3\sec t\)",
    r"So that \(\frac{dx}{dt} = 3\sec^2 t\) and \(\frac{dy}{dt} = 3\sec t\tan t\)",
    r"\(\frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \sin t\)",
    r"\(\frac{d^2y}{dx^2} = (\cos t) \cdot \frac{dt}{dx}\)",
    r"\(\frac{d^2y}{dx^2} = (\cos t) \cdot \frac{1}{3\sec^2 t}\)",
    r"\(\frac{d^2y}{dx^2} = \frac{1}{3}(\cos^3 t)\)",
    r"\(\left(\frac{d^2y}{dx^2}\right)_{t = \pi/4} = \frac{1}{3} \times \left(\frac{1}{\sqrt{2}}\right)^3 = \frac{1}{6\sqrt{2}}\)"))

at(29)

q(7, "Sequences and Series",
  p(r"The sum of the following series",
    r"\(1 + 6 + \frac{9(1^2 + 2^2 + 3^2)}{7} + \frac{12(1^2 + 2^2 + 3^2 + 4^2)}{9} + \frac{15(1^2 + 2^2 + \ldots + 5^2)}{11} + \ldots\) up to 15 terms, is :"),
  opts(r"\(7830\)", r"\(7520\)", r"\(7820\)", r"\(7510\)"),
  ["C"],
  p(r"\(1 + 6 + \frac{9(1^2 + 2^2 + 3^2)}{7} + \frac{12(1^2 + 2^2 + 3^2 + 4^2)}{9} + \frac{15(1^2 + 2^2 + \ldots + 5^2)}{11} + \ldots\) 15 terms",
    r"\(= \frac{3(1^2)}{3} + \frac{6(1^2 + 2^2)}{5} + \frac{9(1^2 + 2^2 + 3^2)}{7} + \frac{12}{9}(1^2 + 2^2 + 3^2 + 4^2) + \ldots\)",
    r"\(T_r = \frac{3r}{2r + 1}(1^2 + 2^2 + \ldots + r^2)\)",
    r"\(T_r = \frac{3r}{2r + 1} \cdot \frac{r(r + 1)(2r + 1)}{6} = \frac{1}{2}r^2(r + 1)\)",
    r"Sum of n terms \(= \displaystyle\sum_{r=1}^{n} T_r = \frac{1}{2}\sum_{r=1}^{n}(r^3 + r^2)\)",
    r"\(= \frac{1}{2}\left[\frac{n^2(n + 1)^2}{4} + \frac{n(n + 1)(2n + 1)}{6}\right]\)",
    r"Sum upto 15 terms \(\Rightarrow\) then put \(n = 15\)",
    r"\(= \frac{1}{2}\left(\frac{(15 \times 16)^2}{4} + \frac{15 \times 16 \times 31}{6}\right) = 7820\)"))

q(8, "Sequences and Series",
  p(r"Let a, b and c be the \(7^{th}\), \(11^{th}\) and \(13^{th}\) terms respectively of a non-constant A.P. If these are also the three consecutive terms of a G.P., then \(\frac{a}{c}\) is equal to :"),
  opts(r"\(\frac{7}{13}\)", r"\(2\)", r"\(4\)", r"\(\frac{1}{2}\)"),
  ["C"],
  p(r"\(T_7 = A + 6d = a;\ T_{11} = A + 10d = b;\ T_{13} = A + 12d = c\)",
    r"Now a, b, c are in G.P.",
    r"\(\therefore b^2 = ac\)",
    r"\(\Rightarrow (A + 10d)^2 = (A + 6d)(A + 12d)\)",
    r"\(\Rightarrow A^2 + 100d^2 + 20Ad = A^2 + 18Ad + 72d^2\)",
    r"\(\Rightarrow A + 14d = 0,\ A = -14d\)",
    r"\(\frac{a}{c} = \frac{A + 6d}{A + 12d} = \frac{-8d}{-2d} = 4\)"))

at(30)

q(9, "Conic Sections",
  p(r"A hyperbola has its centre at the origin, passes through the point \((4, 2)\) and has transverse axis of length 4 along the x-axis. Then the eccentricity of the hyperbola is :"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{2}{\sqrt{3}}\)", r"\(2\)", r"\(\sqrt{3}\)"),
  ["B"],
  p(r"Let the equation of hyperbola",
    r"\(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\)",
    r"Given \(2a = 4\)",
    r"\(\Rightarrow a = 2\)",
    r"It passes through \((4, 2)\)",
    r"\(\therefore \frac{16}{4} - \frac{4}{b^2} = 1\)",
    r"\(\Rightarrow b^2 = \frac{4}{3}\)",
    r"\(e = \sqrt{1 + \frac{b^2}{a^2}} = \sqrt{1 + \frac{4/3}{4}}\)",
    r"\(= \sqrt{1 + \frac{1}{3}} = \frac{2}{\sqrt{3}}\)"))

q(10, "Straight Lines",
  p(r"Let the equations of two sides of a triangle be \(3x - 2y + 6 = 0\) and \(4x + 5y - 20 = 0\). If the orthocentre of this triangle is at \((1, 1)\), then the equation of its third side is :"),
  opts(r"\(26x - 122y - 1675 = 0\)", r"\(26x + 61y + 1675 = 0\)", r"\(122y - 26x - 1675 = 0\)", r"\(122y + 26x + 1675 = 0\)"),
  ["A"],
  p(img(10, 30, (180, 965, 600, 1265), "triangle ABC with B at the lower left and C at the lower right; side BC is the line 4x + 5y - 20 = 0 and side AB is the line 3x - 2y + 6 = 0; A is at (-13, -33/2) at the top, C is at (35/2, -10); the altitude from A meets BC at a right angle and passes through the orthocentre (1, 1), and the line from C through (1, 1) meets AB"),
    r"\(4x + 5y - 20 = 0\) \(\quad \ldots (1)\)",
    r"\(3x - 2y + 6 = 0\) \(\quad \ldots (2)\)",
    r"orthocentre is \((1, 1)\)",
    r"line perpendicular to \(4x + 5y - 20 = 0\) and passes through \((1, 1)\) is \((y - 1) = \frac{5}{4}(x - 1)\)",
    r"\(\Rightarrow 5x - 4y = 1\) \(\quad \ldots (3)\)",
    r"and line \(\perp\) to \(3x - 2y + 6 = 0\) and passes through \((1, 1)\)",
    r"\(y - 1 = -\frac{2}{3}(x - 1)\)",
    r"\(\Rightarrow 2x + 3y = 5\) \(\quad \ldots (4)\)",
    r"Solving (1) and (4) we get \(C\left(\frac{35}{2}, -10\right)\)",
    r"Solving (2) and (3) we get \(A\left(-13, \frac{-33}{2}\right)\)",
    r"Side BC is \(y + 10 = \frac{\frac{-33}{2} + 10}{-13 - \frac{35}{2}}\left(x - \frac{35}{2}\right)\)",
    r"\(\Rightarrow y + 10 = \frac{13}{61}\left(x - \frac{35}{2}\right)\)",
    r"\(\Rightarrow 26x - 122y - 1675 = 0\)"))

at(31)

q(11, "Statistics",
  p(r"A data consists of n observations : \(x_1, x_2, \ldots, x_n\). If \(\displaystyle\sum_{i=1}^{n}(x_i + 1)^2 = 9n\) and \(\displaystyle\sum_{i=1}^{n}(x_i - 1)^2 = 5n\), then the standard deviation of this data is :"),
  opts(r"\(2\)", r"\(\sqrt{5}\)", r"\(5\)", r"\(\sqrt{7}\)"),
  ["B"],
  p(r"\(\displaystyle\sum_{i=1}^{n}(x_i + 1)^2 = 9n \Rightarrow \sum_{i=1}^{n} x_i^2 + 2\sum_{i=1}^{n} x_i + n = 9n\) \(\quad \ldots (1)\)",
    r"\(\displaystyle\sum_{i=1}^{n}(x_i - 1)^2 = 5n \Rightarrow \sum_{i=1}^{n} x_i^2 - 2\sum_{i=1}^{n} x_i + n = 5n\) \(\quad \ldots (2)\)",
    r"(1) + (2)",
    r"\(\Rightarrow 2\displaystyle\sum_{i=1}^{n} x_i^2 + 2n = 14n\)",
    r"(1) \(-\) (2)",
    r"\(\Rightarrow 4\displaystyle\sum_{i=1}^{n} x_i = 4n\)",
    r"\(\Rightarrow \displaystyle\sum_{i=1}^{n} x_i = n\)",
    r"S.D. \(\sigma = \sqrt{\frac{\sum x_i^2}{n} - (\bar{x})^2}\)",
    r"\(\sigma = \sqrt{\frac{6n}{n} - (1)}\)",
    r"\(\sigma = \sqrt{5}\)"))

at(32)

q(12, "Trigonometric Functions",
  p(r"If \(0 \leq x \lt  \frac{\pi}{2}\), then the number of values of x for which \(\sin x - \sin 2x + \sin 3x = 0\), is :"),
  opts(r"\(2\)", r"\(4\)", r"\(3\)", r"\(1\)"),
  ["A"],
  p(r"\(\sin x - \sin 2x + \sin 3x = 0 \qquad x \in \left[0, \frac{\pi}{2}\right)\)",
    r"\(\Rightarrow (\sin 3x + \sin x) - \sin 2x = 0\)",
    r"\(\Rightarrow 2\sin 2x \cdot \cos x - \sin 2x = 0\)",
    r"\(\Rightarrow \sin 2x(2\cos x - 1) = 0\)",
    r"\(\sin 2x = 0\) and \(\cos x = \frac{1}{2}\)",
    r"\(x = 0\) and \(x = \frac{\pi}{3}\)",
    r"two solutions"),
  note="The printed working writes sin 2x cos x as 2 sin 2x . cos 2x in the second line (it should be cos x); the answer is unaffected.")

q(13, "Three Dimensional Geometry",
  p(r"If the lines \(x = ay + b\), \(z = cy + d\) and \(x = a'z + b'\), \(y = c'z + d'\) are perpendicular then :"),
  opts(r"\(cc' + a + a' = 0\)", r"\(aa' + c + c' = 0\)", r"\(bb' + cc' + 1 = 0\)", r"\(ab' + bc' + 1 = 0\)"),
  ["B"],
  p(r"Equation of \(1^{st}\) line is",
    r"\(\frac{x - b}{a} = \frac{y}{1} = \frac{z - d}{c}\)",
    r"Equation of \(2^{nd}\) line is",
    r"\(\frac{x - b'}{a'} = \frac{y - d'}{c'} = \frac{z}{1}\)",
    r"Lines are perpendicular",
    r"so that \(aa' + c + c' = 0\)"))

q(14, "Three Dimensional Geometry",
  p(r"The equation of the plane containing the straight line \(\frac{x}{2} = \frac{y}{3} = \frac{z}{4}\) and perpendicular to the plane containing the straight lines \(\frac{x}{3} = \frac{y}{4} = \frac{z}{2}\) and \(\frac{x}{4} = \frac{y}{2} = \frac{z}{3}\) is :"),
  opts(r"\(3x + 2y - 3z = 0\)", r"\(x + 2y - 2z = 0\)", r"\(x - 2y + z = 0\)", r"\(5x + 2y - 4z = 0\)"),
  ["C"],
  p(r"Vector \(\perp\) to given plane \(= \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 4 & 2 \\ 4 & 2 & 3 \end{vmatrix}\)",
    r"\(= \hat{i}(12 - 4) - \hat{j}(9 - 8) + \hat{k}(6 - 16)\)",
    r"\(= 8\hat{i} - \hat{j} - 10\hat{k}\) \(\quad \ldots (1)\)",
    r"Vector parallel to given line \(= 2\hat{i} + 3\hat{j} + 4\hat{k}\) \(\quad \ldots (2)\)",
    r"Vector \(\perp\) to both (1) &amp; (2) vector",
    r"\(= \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 8 & -1 & -10 \\ 2 & 3 & 4 \end{vmatrix}\)",
    r"\(= \hat{i}(-4 + 30) - \hat{j}(32 + 20) + \hat{k}(24 + 2)\)",
    r"\(= 26\hat{i} - 52\hat{j} + 26\hat{k}\)",
    r"Dr's of normal of required plane is \((26, -52, 26) \Rightarrow (1, -2, 1)\)",
    r"Equation of plane whose Dr's of Normal is \((1, -2, 1)\) and passes through origin",
    r"\(1 \cdot (x - 0) - 2(y - 0) + 1 \cdot (z - 0) = 0\)",
    r"\(x - 2y + z = 0\)"))

at(33)

q(15, "Continuity and Differentiability",
  p(r"Let f be a differentiable function from R to R such that \(|f(x) - f(y)| \leq 2|x - y|^{3/2}\), for all \(x, y \in R\). If \(f(0) = 1\) then \(\displaystyle\int_0^1 f^2(x)\,dx\) is equal to :"),
  opts(r"\(2\)", r"\(\frac{1}{2}\)", r"\(0\)", r"\(1\)"),
  ["D"],
  p(r"\(|f(x) - f(y)| \leq 2|x - y|^{3/2}\)",
    r"\(\left|\frac{f(x) - f(y)}{x - y}\right| \leq 2|x - y|^{1/2}\)",
    r"\(\displaystyle\lim_{y \to x}\left|\frac{f(x) - f(y)}{x - y}\right| \leq \lim_{y \to x} 2|x - y|^{1/2}\)",
    r"\(\Rightarrow |f'(x)| \leq 0 \Rightarrow f'(x) = 0\)",
    r"\(\Rightarrow f(x) = \) constant",
    r"as \(f(0) = 1 \Rightarrow f(x) = 1\)",
    r"\(\displaystyle\int_0^1 f^2(x)\,dx = 1\)"))

q(16, "Straight Lines",
  p(r"Let S be the set of all triangles in the xy-plane, each having one vertex at the origin and the other two vertices lie on coordinate axes with integral coordinates. If each triangle in S has area 50 sq. units, then the number of elements in the set S is :"),
  opts(r"\(32\)", r"\(36\)", r"\(9\)", r"\(18\)"),
  ["B"],
  p(img(16, 33, (185, 1160, 490, 1420), "x-axis and y-axis with the origin O(0, 0); a line cutting the y-axis at (0, k) and the x-axis at (1, 0), the two intercepts marked with crosses"),
    r"Area \(= \frac{1}{2}\,h \cdot k = 50\)",
    r"\(h \cdot k = 100\)",
    r"\(h \cdot k = 2^2 \cdot 5^2\)",
    r"Total divisors \(= (2 + 1)(2 + 1) = 9\)",
    r"if \(h > 0,\ k > 0\)",
    r"But \(h > 0,\ k \lt  0\); \(h \lt  0,\ k > 0\); \(h \lt  0,\ k \lt  0\) all are possible so that total no. of positive case \(9 + 9 + 9 + 9 = 36\)"),
  note="The printed working writes the number of divisors as '= a'; it is 9.")

at(34)

q(17, "Application of Integrals",
  p(r"The area of the region \(A = \{(x, y) : 0 \leq y \leq x|x| + 1\) and \(-1 \leq x \leq 1\}\) in sq. units, is :"),
  opts(r"\(\frac{4}{3}\)", r"\(\frac{1}{3}\)", r"\(\frac{2}{3}\)", r"\(2\)"),
  ["D"],
  p(img(17, 34, (180, 590, 620, 1020), "graph of y = x|x| + 1, an S-shaped curve rising through (-1, 0) and crossing the y-axis at height 1; the region between the curve and the x-axis from x = -1 to the line x = 1 is shaded"),
    r"Required area",
    r"\(= \displaystyle\int_{-1}^{1}(x|x| + 1)\,dx\)",
    r"\(= 0 + (x)_{-1}^{1} = 2\)"))

q(18, "Conic Sections",
  p(r"If the circles \(x^2 + y^2 - 16x - 20y + 164 = r^2\) and \((x - 4)^2 + (y - 7)^2 = 36\) intersect at two distinct points, then"),
  opts(r"\(r > 11\)", r"\(r = 11\)", r"\(1 \lt  r \lt  11\)", r"\(0 \lt  r \lt  1\)"),
  ["C"],
  p(r"Circles are \(x^2 + y^2 - 16x - 20y + 164 = r^2 \Rightarrow c_1(8, 10)\)",
    r"and \((x - 4)^2 + (y - 7)^2 = 36\)",
    r"they intersect at two distinct points",
    r"\(|r_1 - r_2| \lt  c_1c_2 \lt  r_1 + r_2\) \(\{c_1c_2 = \sqrt{16 + 9} = 5\}\)",
    r"Now \(|r - 6| \lt  5 \lt  r + 6\)",
    r"\(|r - 6| \lt  5\) \(\Rightarrow -5 \lt  r - 6 \lt  5 \Rightarrow 1 \lt  r \lt  11\) \(\ldots\) (i)",
    r"\(5 \lt  r + 6 \Rightarrow -1 \lt  r\) \(\ldots\) (ii)",
    r"from (i) and (ii)",
    r"\(r \in (1, 11)\)"))

at(35)

q(19, "Probability",
  p(r"An urn contains 5 red and 2 green balls. A ball is drawn at random from the urn. If the drawn ball is green, then a red ball is added to the urn and if the drawn ball is red, then a green ball is added to the urn; the original ball is not returned to the urn. Now, a second ball is drawn at random from it. The probability that the second ball is red, is :"),
  opts(r"\(\frac{27}{49}\)", r"\(\frac{26}{49}\)", r"\(\frac{32}{49}\)", r"\(\frac{21}{49}\)"),
  ["C"],
  p(r"5 Red and 2 green balls",
    r"\(P(\text{one red ball}) = \frac{5}{7}\)",
    r"\(P(\text{one green ball}) = \frac{2}{7}\)",
    r"<b>Case I :</b>",
    r"If drawn ball is green than a red ball is added",
    r"(6 Red, 1 Green) \(\quad P(\text{red ball}) = \frac{6}{7}\)",
    r"<b>Case II :</b>",
    r"If drawn ball is red then a green ball is added",
    r"(4 Red, 3 Green) \(\quad P(\text{red ball}) = \frac{4}{7}\)",
    r"\(P(2^{nd}\ \text{red ball}) = \frac{5}{7} \times \frac{4}{7} + \frac{2}{7} \times \frac{6}{7} = \frac{32}{49}\)"))

q(20, "Determinants",
  p(r"If \(A = \begin{bmatrix} e^t & e^{-t}\cos t & e^{-t}\sin t \\ e^t & -e^{-t}\cos t - e^{-t}\sin t & -e^{-t}\sin t + e^{-t}\cos t \\ e^t & 2e^{-t}\sin t & -2e^{-t}\cos t \end{bmatrix}\) then A is :"),
  opts(r"invertible only if \(t = \pi\)", r"invertible for all \(t \in R\)", r"invertible only if \(t = \frac{\pi}{2}\)", r"not invertible for any \(t \in R\)"),
  ["B"],
  p(r"\(A = \begin{bmatrix} e^t & e^{-t}\cos t & e^{-t}\sin t \\ e^t & -e^{-t}\cos t - e^{-t}\sin t & -e^{-t}\sin t + e^{-t}\cos t \\ e^t & 2e^{-t}\sin t & -2e^{-t}\cos t \end{bmatrix}\)",
    r"\(|A| = e^t \cdot e^{-t} \cdot e^{-t}\begin{vmatrix} 1 & \cos t & \sin t \\ 1 & -\cos t - \sin t & -\sin t + \cos t \\ 1 & 2\sin t & -2\cos t \end{vmatrix}\)",
    r"Apply operations \(R_2 \to R_2 - R_1,\ R_3 \to R_3 - R_1,\ R_1 \to R_1\)",
    r"\(|A| = e^{-t}\begin{vmatrix} 1 & \cos t & \sin t \\ 0 & -\sin t - 2\cos t & -2\sin t + \cos t \\ 0 & 2\sin t - \cos t & -2\cos t - \sin t \end{vmatrix}\)",
    r"Open the determinant by \(R_1\)",
    r"\(|A| = 5e^{-t}\)",
    r"Invertible for all \(t \in R\)"))

at(36)

q(21, "Permutations and Combinations",
  p(r"The number of natural numbers less than 7,000 which can be formed by using the digits 0, 1, 3, 7, 9 (repetition of digits allowed) is equal to:"),
  opts(r"\(372\)", r"\(375\)", r"\(250\)", r"\(374\)"),
  ["D"],
  p(r"Fill four positions (four boxes).",
    r"There are 3 ways to fill I position (0, 1, 3)",
    r"for remaining digits there are 5 ways",
    r"hence ans \(= 3 \cdot 5 \cdot 5 \cdot 5 - 1\) (0000 not included)",
    r"\(= 375 - 1 = 374\)"))

q(22, "Integrals",
  p(r"If \(\displaystyle\int_0^{\pi/3}\frac{\tan\theta}{\sqrt{2k\sec\theta}}\,d\theta = 1 - \frac{1}{\sqrt{2}}\), \((k > 0)\), then the value of k is :"),
  opts(r"\(2\)", r"\(1\)", r"\(4\)", r"\(\frac{1}{2}\)"),
  ["A"],
  p(r"\(\displaystyle\int_0^{\pi/3}\frac{\tan\theta}{\sqrt{2k\sec\theta}}\,d\theta = 1 - \frac{1}{\sqrt{2}}\ (k > 0)\)",
    r"\(\Rightarrow \displaystyle\int_0^{\pi/3}\frac{\sin\theta}{\sqrt{2k}\sqrt{\cos\theta}} = 1 - \frac{1}{\sqrt{2}}\)",
    r"\(\Rightarrow \frac{1}{\sqrt{2k}}\left(-2\sqrt{\cos\theta}\right)_0^{\pi/3} = 1 - \frac{1}{\sqrt{2}}\)",
    r"\(\Rightarrow \frac{1}{\sqrt{2k}}(-\sqrt{2} + 2) = 1 - \frac{1}{\sqrt{2}}\)",
    r"\(\Rightarrow \frac{\sqrt{2}(\sqrt{2} - 1)}{\sqrt{2k}} = \frac{\sqrt{2} - 1}{\sqrt{2}}\)",
    r"\(\Rightarrow k = 2\)"))

at(37)

q(23, "Complex Numbers and Quadratic Equations",
  p(r"The number of all possible positive integral values of \(\alpha\) for which the roots of the quadratic equation, \(6x^2 - 11x + \alpha = 0\) are rational numbers is :"),
  opts(r"\(4\)", r"\(2\)", r"\(5\)", r"\(3\)"),
  ["D"],
  p(r"For rational D must be perfect square",
    r"\(D = 121 - 24\alpha\)",
    r"for \(121 - 24\alpha\) to be perfect square \(\alpha\) must be 3, 4, 5 So, ans \(\alpha = 3\)"),
  note="The printed working ends 'ans α = 3' where it means that there are 3 such values (α = 3, 4, 5), which is option (4).")

q(24, "Sets",
  p(r"The logical statement \([\sim(\sim p \vee q) \vee (p \wedge r)] \wedge (\sim q \wedge r)\) is equivalent to :"),
  opts(r"\((\sim p \wedge \sim q) \wedge r\)", r"\((p \wedge \sim q) \vee r\)", r"\((p \wedge r) \wedge \sim q\)", r"\(\sim p \wedge r\)"),
  ["C"],
  p(img(24, 37, (185, 705, 945, 1015), "truth table with columns p, q, r, ~p, ~p v q, ~(~p v q), (p ^ r), ~q, ~q ^ r and the full statement [~(~p v q) v (p ^ r)] ^ (~q ^ r); the full statement is True only in the third row (p true, q false, r true) and False in the other seven rows"),
    r"By option",
    img(24, 37, (185, 1060, 315, 1340), "one-column truth table for (p ^ r) ^ ~q, with values F, F, T, F, F, F, F, F down the eight rows, True only in the third row")),
  note="Chapter 'Mathematical Reasoning' is not in the taxonomy; filed under Sets.")

at(38)

q(25, "Determinants",
  p(r"If the system of linear equations",
    r"\(x - 4y + 7z = g\)",
    r"\(3y - 5z = h\)",
    r"\(-2x + 5y - 9z = k\)",
    r"is consistent, then :"),
  opts(r"\(g + 2h + k = 0\)", r"\(g + h + 2k = 0\)", r"\(g + h + k = 0\)", r"\(2g + h + k = 0\)"),
  ["D"],
  p(r"\(x - 4y + 7z = g\)",
    r"\(3y - 5z = h\)",
    r"\(-2x + 5y - 9z = k\)",
    r"\(D = \begin{vmatrix} 1 & -4 & 7 \\ 0 & 3 & -5 \\ -2 & 5 & -9 \end{vmatrix}\)",
    r"\(D = 1(-27 + 25) - 2(20 - 21)\)",
    r"\(D = -2 + 2 = 0\)",
    r"If system is consistent then \(D_1 = D_2 = D_3 = 0\)",
    r"\(\begin{vmatrix} 1 & -4 & g \\ 0 & 3 & h \\ -2 & 5 & k \end{vmatrix} = 0\)",
    r"\(1(3k - 5h) - 2(-4h - 3g) = 0\)",
    r"\(3k - 5h + 8h + 6g = 0\)",
    r"\(6g + 3h + 3k = 0\)",
    r"\(2g + h + k = 0\)"))

q(26, "Complex Numbers and Quadratic Equations",
  p(r"If both the roots of the quadratic equation \(x^2 - mx + 4 = 0\) are real and distinct and they lie in the interval \([1, 5]\), then m lies in the interval :"),
  opts(r"\((4, 5)\)", r"\((-5, -4)\)", r"\((3, 4)\)", r"\((5, 6)\)"),
  ["A"],
  p(r"\(x^2 - mx + 4 = 0\)",
    img(26, 38, (180, 1095, 530, 1255), "an upward-opening parabola cutting the x-axis at two points, both between the marks 1 and 5 on the axis"),
    r"<b>Case-I :</b>",
    r"\(D > 0\)",
    r"\(m^2 - 16 > 0\)",
    r"\(\Rightarrow m \in (-\infty, -4), (4, \infty)\)",
    r"<b>Case-II :</b>",
    r"\(\Rightarrow 1 \lt  \frac{-b}{2a} \lt  5\)",
    r"\(\Rightarrow 1 \lt  \frac{m}{2} \lt  5 \Rightarrow m \in (2, 10)\)",
    r"<b>Case-III :</b>",
    r"\(f(1) > 0\) and \(f(5) > 0\)",
    r"\(1 - m + 4 > 0\) and \(25 - 5m + 4 > 0\)",
    r"\(m \lt  5\) and \(m \lt  \frac{29}{5}\)",
    r"<b>Case-IV :</b>",
    r"Let one root is \(x = 1\)",
    r"\(1 - m + 4 = 0\)",
    r"\(m = 5\)",
    r"Now equation \(x^2 - 5x + 4 = 0\)",
    r"\((x - 1)(x - 4) = 0\)",
    r"\(x = 1\) i.e. \(m = 5\) is also included",
    r"hence \(m \in (4, 5]\)",
    r"So given option is \((4, 5)\)"))

at(39)

q(27, "Inverse Trigonometric Functions",
  p(r"If \(x = \sin^{-1}(\sin 10)\) and \(y = \cos^{-1}(\cos 10)\), then \(y - x\) is equal to :"),
  opts(r"\(0\)", r"\(7\pi\)", r"\(\pi\)", r"\(10\)"),
  ["C"],
  p(r"\(x = \sin^{-1}\sin 10 = 3\pi - 10\)",
    r"\(y = \cos^{-1}\cos 10 = 4\pi - 10\)",
    r"\(y - x = (4\pi - 10) - (3\pi - 10) = \pi\)"))

q(28, "Relations and Functions",
  p(r"Let \(A = \{x \in R : x\) is not a positive integer\(\}\). Define a function \(f : A \to R\) as \(f(x) = \frac{2x}{x - 1}\), then f is :"),
  opts(r"not injective", r"surjective but not injective", r"injective but not surjective", r"neither injective nor surjective"),
  ["C"],
  p(r"\(f(x) = \frac{2x}{x - 1}\)",
    r"\(f(x) = 2 + \frac{2}{x - 1}\)",
    r"\(f'(x) = -\frac{2}{(x - 1)^2} \lt  0\ \forall\ x \in R\)",
    r"Hence \(f(x)\) is strictly decreasing",
    r"So, \(f(x)\) is one-one",
    r"<b>Range :</b> let \(y = \frac{2x}{x - 1}\)",
    r"\(xy - y = 2x\)",
    r"\(\Rightarrow x(y - 2) = y\)",
    r"\(\Rightarrow x = \frac{y}{y - 2}\)",
    r"given that \(x \in R\) : x is not a +ve integer",
    r"\(\therefore \frac{y}{y - 2} \neq N\) (N \(\to\) Natural number)",
    r"\(\Rightarrow y \neq Ny - 2N\)",
    r"\(\Rightarrow y \neq \frac{2N}{N - 1}\)",
    r"So range \(\neq R\) (into function)"))

at(40)

q(29, "Limits and Derivatives",
  p(r"For each \(x \in R\), let \([x]\) be the greatest integer less than or equal to x. Then \(\displaystyle\lim_{x \to 0^-}\frac{x([x] + |x|)\sin[x]}{|x|}\) is equal to :"),
  opts(r"\(1\)", r"\(0\)", r"\(\sin 1\)", r"\(-\sin 1\)"),
  ["D"],
  p(r"\(\displaystyle\lim_{x \to 0^-}\frac{x([x] + |x|)\sin[x]}{|x|}\)",
    r"\(= \displaystyle\lim_{h \to 0}\frac{(0 - h)([0 - h] + |0 - h|)\sin[0 - h]}{|0 - h|}\)",
    r"\(= \displaystyle\lim_{h \to 0}\frac{-h(-1 + h)\sin(-1)}{h}\)",
    r"\(= \displaystyle\lim_{h \to 0}(-1 + h)\sin(1) = -\sin 1\)"))

q(30, "Application of Derivatives",
  p(r"Let \(A(4, -4)\) and \(B(9, 6)\) be points on the parabola, \(y^2 = 4x\). Let C be chosen on the arc AOB of the parabola, where O is the origin, such that the area of \(\Delta ACB\) is maximum. Then, the area (in sq. units) of \(\Delta ACB\), is :"),
  opts(r"\(32\)", r"\(31\frac{3}{4}\)", r"\(30\frac{1}{2}\)", r"\(31\frac{1}{4}\)"),
  ["D"],
  p(img(30, 40, (180, 1110, 500, 1400), "parabola y squared equals 4x opening to the right with vertex O at the origin; points B(9, 6) above the x-axis, C(t squared, 2t) on the arc between O and B, and A(4, -4) below the x-axis"),
    r"\(\Delta ABC = \frac{1}{2}\begin{vmatrix} 4 & -4 & 1 \\ 9 & 6 & 1 \\ t^2 & 2t & 1 \end{vmatrix}\)",
    r"\(D = 60 + 10t - 10t^2\)",
    r"\(\frac{d\Delta}{dt} = 0 \Rightarrow t = \frac{1}{2}\)",
    r"\(\frac{d^2\Delta}{dt^2} = -20 \lt  0\)",
    r"\(\therefore\) max at \(t = \frac{1}{2}\)",
    r"max area \(\Delta = 65 - \frac{5}{2}\)",
    r"\(= \frac{125}{2} = 31\frac{1}{4}\)"),
  note="The printed working leaves out the factor 1/2 in the last lines (D = 125/2 at t = 1/2, so the area is half of it); the printed value 31 1/4 is the correct area.")

paper.save()
