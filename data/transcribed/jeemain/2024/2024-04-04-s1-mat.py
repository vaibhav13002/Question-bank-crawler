"""4 Apr 2024 Shift 1, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-04-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(24)

q(61, "Continuity and Differentiability",
  p(r"Let \(f : \mathbb{R} \rightarrow \mathbb{R}\) be a function given by",
    r"\[f(x) = \begin{cases} \dfrac{1 - \cos 2x}{x^2}, & x \lt 0 \\ \alpha, & x = 0 \\ \dfrac{\beta\sqrt{1 - \cos x}}{x}, & x \gt 0 \end{cases}\]",
    r"where \(\alpha, \beta \in \mathbb{R}\). If \(f\) is continuous at \(x = 0\), then \(\alpha^2 + \beta^2\) is equal to-"),
  opts("48", "12", "3", "6"),
  ["B"],
  p(r"\(f(0^-) = \lim\limits_{x \to 0^-} \frac{2\sin^2 x}{x^2} = 2 = \alpha\)",
    r"\(f(0^+) = \lim\limits_{x \to 0^+} \beta \times \sqrt{2}\,\frac{\sin\frac{x}{2}}{2\cdot\frac{x}{2}} = \frac{\beta}{\sqrt{2}} = 2 \Rightarrow \beta = 2\sqrt{2}\)",
    r"\(\alpha^2 + \beta^2 = 4 + 8 = 12\)"))

at(25)

q(62, "Probability",
  p(r"Three urns A, B and C contain 7 red, 5 black; 5 red, 7 black and 6 red, 6 black balls, respectively. One of the urn is selected at random and a ball is drawn from it. If the ball drawn is black, then the probability that it is drawn from urn A is :"),
  opts(r"\(\frac{4}{17}\)", r"\(\frac{5}{18}\)", r"\(\frac{7}{18}\)", r"\(\frac{5}{16}\)"),
  ["B"],
  p("By using Bayes theorem",
    img(62, 25, (185, 287, 510, 468), "tree diagram: from 'urn' three branches of probability 1/3 lead to the boxes A, B and C; from A, B and C the branches with probabilities 5/12, 7/12 and 6/12 lead to the box 'Black'"),
    r"required probability \(= \dfrac{\frac{1}{3}\cdot\frac{5}{12}}{\frac{1}{3}\left[\frac{5}{12} + \frac{7}{12} + \frac{6}{12}\right]} = \frac{5}{18}\)"))

q(63, "Straight Lines",
  p(r"The vertices of a triangle are A(\(-1\), 3), B(\(-2\), 2) and C(3, \(-1\)). A new triangle is formed by shifting the sides of the triangle by one unit inwards. Then the equation of the side of the new triangle nearest to origin is :"),
  opts(r"\(x - y - (2 + \sqrt{2}) = 0\)", r"\(-x + y - (2 - \sqrt{2}) = 0\)",
       r"\(x + y - (2 - \sqrt{2}) = 0\)", r"\(x + y + (2 - \sqrt{2}) = 0\)"),
  ["C"],
  p(img(63, 25, (190, 765, 470, 1008), "triangle with vertices A(-1, 3), B(-2, 2) and C(3, -1) drawn on coordinate axes; the side AC is a line of slope m = -1"),
    r"equation of AC \(\rightarrow x + y = 2\)",
    r"equation of line parallel to AC \(x + y = d\)",
    r"\(\left|\frac{d - 2}{\sqrt{2}}\right| = 1\)",
    r"\(d = 2 - \sqrt{2}\)",
    r"equation of new required line",
    r"\(x + y = 2 - \sqrt{2}\)"))

q(64, "Differential Equations",
  p(r"If the solution \(y = y(x)\) of the differential equation \((x^4 + 2x^3 + 3x^2 + 2x + 2)\,dy - (2x^2 + 2x + 3)\,dx = 0\) satisfies \(y(-1) = -\frac{\pi}{4}\), then \(y(0)\) is equal to-"),
  opts(r"\(-\frac{\pi}{12}\)", "0", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{2}\)"),
  ["C"],
  p(r"\(\int dy = \int \frac{2x^2 + 2x + 3}{x^4 + 2x^3 + 3x^2 + 2x + 2}\,dx\)",
    r"\(y = \int \frac{2x^2 + 2x + 3}{(x^2 + 1)(x^2 + 2x + 2)}\,dx\)",
    r"\(y = \int \frac{dx}{x^2 + 2x + 2} + \int \frac{dx}{x^2 + 1}\)",
    r"\(y = \tan^{-1}(x + 1) + \tan^{-1}x + C\)",
    r"\(y(-1) = \frac{-\pi}{4}\)",
    r"\(\frac{-\pi}{4} = 0 - \frac{\pi}{4} + C \Rightarrow C = 0\)",
    r"\(\Rightarrow y = \tan^{-1}(x + 1) + \tan^{-1}x\)",
    r"\(y(0) = \tan^{-1}1 = \frac{\pi}{4}\)"))

at(26)

q(65, "Application of Derivatives",
  p(r"Let the sum of the maximum and the minimum values of the function \(f(x) = \frac{2x^2 - 3x + 8}{2x^2 + 3x + 8}\) be \(\frac{m}{n}\) where \(\gcd(m, n) = 1\). Then \(m + n\) is equal to :"),
  opts("182", "217", "195", "201"),
  ["D"],
  p(r"\(y = \frac{2x^2 - 3x + 8}{2x^2 + 3x + 8}\)",
    r"\(x^2(2y - 2) + x(3y + 3) + 8y - 8 = 0\)",
    r"use \(D \geq 0\)",
    r"\((3y + 3)^2 - 4(2y - 2)(8y - 8) \geq 0\)",
    r"\((11y - 5)(5y - 11) \leq 0\)",
    r"\(\Rightarrow y \in \left[\frac{5}{11}, \frac{11}{5}\right]\)",
    r"\(y = 1\) is also included"))

q(66, "Application of Integrals",
  p(r"One of the points of intersection of the curves \(y = 1 + 3x - 2x^2\) and \(y = \frac{1}{x}\) is \(\left(\frac{1}{2}, 2\right)\). Let the area of the region enclosed by these curves be \(\frac{1}{24}(\ell\sqrt{5} + m) - n\log_e(1 + \sqrt{5})\), where \(\ell, m, n \in \mathbb{N}\). Then \(\ell + m + n\) is equal to-"),
  opts("32", "30", "29", "31"),
  ["B"],
  p(img(66, 26, (195, 1155, 550, 1405), "the parabola y = 1 + 3x - 2x^2 and the curve y = 1/x drawn on axes, meeting at (1/2, 2) and at ((1 + sqrt(5))/2, 2/(1 + sqrt(5))); the region between them is hatched"),
    r"\(A = \int_{1/2}^{\frac{1 + \sqrt{5}}{2}} \left(1 + 3x - 2x^2 - \frac{1}{x}\right)dx\)",
    r"\(A = \left[x + \frac{3x^2}{2} - \frac{2x^3}{3} - \ln x\right]_{1/2}^{\frac{1 + \sqrt{5}}{2}}\)",
    r"\(A = \frac{1 + \sqrt{5}}{2} + \frac{3}{2}\left(\frac{1 + \sqrt{5}}{2}\right)^2 - \frac{2}{3}\left(\frac{1 + \sqrt{5}}{2}\right)^3 - \ln\left(\frac{1 + \sqrt{5}}{2}\right) - \frac{1}{2} - \frac{3}{2}\left(\frac{1}{4}\right) + \frac{2}{3}\left(\frac{1}{8}\right) + \ln\left(\frac{1}{2}\right)\)",
    r"\(A = \frac{1}{2} + \frac{\sqrt{5}}{2} + \frac{3}{8} + \frac{3}{4}\sqrt{5} + \frac{15}{8} - \frac{4}{3} - \frac{2}{3}\sqrt{5} - \frac{1}{2} - \frac{3}{8} + \frac{1}{12} - \ln(1 + \sqrt{5})\)",
    r"\(= \sqrt{5}\left(\frac{1}{2} + \frac{3}{4} - \frac{2}{3}\right) + \frac{15}{8} - \frac{4}{3} + \frac{1}{12} - \ln(1 + \sqrt{5})\)",
    r"\(= \frac{14}{24}\sqrt{5} + \frac{15}{24} - \ln(1 + \sqrt{5})\)"))

at(27)

q(67, "Determinants",
  p(r"If the system of equations",
    r"\(x + (\sqrt{2}\sin\alpha)y + (\sqrt{2}\cos\alpha)z = 0\)",
    r"\(x + (\cos\alpha)y + (\sin\alpha)z = 0\)",
    r"\(x + (\sin\alpha)y - (\cos\alpha)z = 0\)",
    r"has a non-trivial solution, then \(\alpha \in \left(0, \frac{\pi}{2}\right)\) is equal to-"),
  opts(r"\(\frac{3\pi}{4}\)", r"\(\frac{7\pi}{24}\)", r"\(\frac{5\pi}{24}\)", r"\(\frac{11\pi}{24}\)"),
  ["C"],
  p(r"\(\begin{vmatrix} 1 & \sqrt{2}\sin\alpha & \sqrt{2}\cos\alpha \\ 1 & \sin\alpha & -\cos\alpha \\ 1 & \cos\alpha & \sin\alpha \end{vmatrix} = 0\)",
    r"\(\Rightarrow 1 - \sqrt{2}\sin\alpha(\sin\alpha + \cos\alpha) + \sqrt{2}\cos\alpha(\cos\alpha - \sin\alpha) = 0\)",
    r"\(\Rightarrow 1 + \sqrt{2}\cos 2\alpha - \sqrt{2}\sin 2\alpha = 0\)",
    r"\(\cos 2\alpha - \sin 2\alpha = -\frac{1}{\sqrt{2}}\)",
    r"\(\cos\left(2\alpha + \frac{\pi}{4}\right) = -\frac{1}{2}\)",
    r"\(2\alpha + \frac{\pi}{4} = 2n\pi \pm \frac{2\pi}{3}\)",
    r"\(\alpha + \frac{\pi}{8} = n\pi \pm \frac{\pi}{3}\)",
    r"\(n = 0\),",
    r"\(\alpha = \frac{\pi}{3} - \frac{\pi}{8} = \frac{5\pi}{24}\)"))

at(28)

q(68, "Permutations and Combinations",
  p(r"There are 5 points \(P_1, P_2, P_3, P_4, P_5\) on the side AB, excluding A and B, of a triangle ABC. Similarly there are 6 points \(P_6, P_7, \ldots, P_{11}\) on the side BC and 7 points \(P_{12}, P_{13}, \ldots, P_{18}\) on the side CA of the triangle. The number of triangles, that can be formed using the points \(P_1, P_2, \ldots, P_{18}\) as vertices, is :"),
  opts("776", "751", "796", "771"),
  ["B"],
  p(r"\({}^{18}C_3 - {}^5C_3 - {}^6C_3 - {}^7C_3\)",
    r"\(= 751\)"))

q(69, "Integrals",
  p(r"Let \(f(x) = \begin{cases} -2, & -2 \leq x \leq 0 \\ x - 2, & 0 \lt x \leq 2 \end{cases}\) and \(h(x) = f(|x|) + |f(x)|\).",
    r"Then \(\int_{-2}^{2} h(x)\,dx\) is equal to-"),
  opts("2", "4", "1", "6"),
  ["A"],
  p(img(69, 28, (185, 515, 470, 725), "graph of y = f(x): the horizontal segment y = -2 for x from -2 to 0, then the line y = x - 2 rising from the point (0, -2) to the point (2, 0)"),
    img(69, 28, (185, 730, 450, 935), "graph of f(|x|): a V shape with vertex at (0, -2), the left arm y = -x - 2 from (-2, 0) and the right arm y = x - 2 to (2, 0)"),
    img(69, 28, (545, 730, 800, 945), "graph of |f(x)|: the horizontal segment at height 2 for x from -2 to 0 (with a dashed vertical line at x = -2), then the line falling from (0, 2) to (2, 0)"),
    r"\(h(x) = \begin{cases} x - 2 + 2 - x = 0, & 0 \leq x \leq 2 \\ -x - 2 + 2 = -x, & -2 \leq x \lt 0 \end{cases}\)",
    img(69, 28, (185, 1010, 450, 1165), "graph of h(x): the line y = -x for x from -2 to 0, a triangle with a right angle marked near x = -2 between the line, the x-axis and the vertical dashed line at x = -2; h(x) = 0 on 0 to 2"),
    r"\(\Rightarrow \int_0^2 h(x)\,dx = 0\) and \(\int_{-2}^0 h(x)\,dx = 2\)"))

q(70, "Binomial Theorem",
  p(r"The sum of all rational terms in the expansion of \(\left(2^{\frac{1}{5}} + 5^{\frac{1}{3}}\right)^{15}\) is equal to-"),
  opts("3133", "633", "931", "6131"),
  ["A"],
  p(r"\(T_{r+1} = {}^{15}C_r\left(5^{\frac{1}{3}}\right)^r\left(2^{\frac{1}{5}}\right)^{15-r}\)",
    r"\(= {}^{15}C_r\, 5^{\frac{r}{3}} \cdot 2^{\frac{15-r}{5}}\)",
    r"\(r = 3\lambda,\ 15\mu\)",
    r"\(\Rightarrow r = 0, 15\)",
    r"2 rational terms",
    r"\(\Rightarrow {}^{15}C_0 2^3 + {}^{15}C_{15}(5)^5\)",
    r"\(= 8 + 3125 = 3133\)"))

at(29)

q(71, "Vector Algebra",
  p(r"Let a unit vector which makes an angle of \(60^\circ\) with \(2\hat{i} + 2\hat{j} - \hat{k}\) and an angle of \(45^\circ\) with \(\hat{i} - \hat{k}\) be \(\vec{C}\). Then \(\vec{C} + \left(-\frac{1}{2}\hat{i} + \frac{1}{3\sqrt{2}}\hat{j} - \frac{\sqrt{2}}{3}\hat{k}\right)\) is"),
  opts(r"\(-\frac{\sqrt{2}}{3}\hat{i} + \frac{\sqrt{2}}{3}\hat{j} + \left(\frac{1}{2} + \frac{2\sqrt{2}}{3}\right)\hat{k}\)",
       r"\(\frac{\sqrt{2}}{3}\hat{i} + \frac{1}{3\sqrt{2}}\hat{j} - \frac{1}{2}\hat{k}\)",
       r"\(\left(\frac{1}{\sqrt{3}} + \frac{1}{2}\right)\hat{i} + \left(\frac{1}{\sqrt{3}} - \frac{1}{3\sqrt{2}}\right)\hat{j} + \left(\frac{1}{\sqrt{3}} + \frac{\sqrt{2}}{3}\right)\hat{k}\)",
       r"\(\frac{\sqrt{2}}{3}\hat{i} - \frac{1}{2}\hat{k}\)"),
  ["D"],
  p(r"\(\vec{C} = C_1\hat{i} + C_2\hat{j} + C_3\hat{k}\)",
    r"\(C_1^2 + C_2^2 + C_3^2 = 1\)",
    r"\(\vec{C}\cdot(2\hat{i} + 2\hat{j} - \hat{k}) = |\vec{C}|\sqrt{9}\cos 60^\circ\)",
    r"\(2C_1 + 2C_2 - C_3 = \frac{3}{2}\)",
    r"\(C_1 - C_3 = 1\)",
    r"\(C_1 + 2C_2 = \frac{1}{2}\)",
    r"\(C_1 = \frac{\sqrt{2}}{3} + \frac{1}{2}\)",
    r"\(C_2 = \frac{-1}{3\sqrt{2}}\)",
    r"\(C_3 = \frac{\sqrt{2}}{3} - \frac{1}{2}\)"))

q(72, "Sequences and Series",
  p(r"Let the first three terms 2, p and q, with \(q \neq 2\), of a G.P. be respectively the \(7^{th}\), \(8^{th}\) and \(13^{th}\) terms of an A.P. If the \(5^{th}\) term of the G.P. is the \(n^{th}\) term of the A.P., then n is equal to"),
  opts("151", "169", "177", "163"),
  ["D"],
  p(r"\(p^2 = 2q\)",
    r"\(2 = a + 6d\) ...(i)",
    r"\(p = a + 7d\) ...(ii)",
    r"\(q = a + 12d\) ...(iii)",
    r"\(p - 2 = d\) ((ii) \(-\) (i))",
    r"\(q - p = 5d\) ((iii) \(-\) (ii))",
    r"\(q - p = 5(p - 2)\)",
    r"\(q = 6p - 10\)",
    r"\(p^2 = 2(6p - 10)\)",
    r"\(p^2 - 12p + 20 = 0\)",
    r"\(p = 10, 2\)",
    r"\(p = 10\); \(q = 50\)",
    r"\(d = 8\)",
    r"\(a = -46\)",
    r"2, 10, 50, 250, 1250",
    r"\(ar^4 = a + (n - 1)d\)",
    r"\(1250 = -46 + (n - 1)8\)",
    r"\(n = 163\)"))

at(30)

q(73, "Statistics",
  p(r"Let \(a, b \in \mathbb{R}\). Let the mean and the variance of 6 observations \(-3, 4, 7, -6, a, b\) be 2 and 23, respectively. The mean deviation about the mean of these 6 observations is :"),
  opts(r"\(\frac{13}{3}\)", r"\(\frac{16}{3}\)", r"\(\frac{11}{3}\)", r"\(\frac{14}{3}\)"),
  ["A"],
  p(r"\(\frac{\Sigma x_i}{6} = 2\) and \(\frac{\Sigma x_i^2}{N} - \mu^2 = 23\)",
    r"\(\alpha + \beta = 10\)",
    r"\(\alpha^2 + \beta^2 = 52\)",
    r"solving we get \(\alpha = 4, \beta = 6\)",
    r"\(\frac{\Sigma|x_i - \bar{x}|}{6} = \frac{5 + 2 + 5 + 8 + 2 + 4}{6} = \frac{13}{3}\)"))

q(74, "Complex Numbers and Quadratic Equations",
  p(r"If 2 and 6 are the roots of the equation \(ax^2 + bx + 1 = 0\), then the quadratic equation, whose roots are \(\frac{1}{2a + b}\) and \(\frac{1}{6a + b}\), is-"),
  opts(r"\(2x^2 + 11x + 12 = 0\)", r"\(4x^2 + 14x + 12 = 0\)", r"\(x^2 + 10x + 16 = 0\)", r"\(x^2 + 8x + 12 = 0\)"),
  ["D"],
  p(r"Sum \(= 8 = -\frac{b}{a}\)",
    r"Product \(= 12 = \frac{1}{a}\) \(\Rightarrow a = \frac{1}{12}\), \(b = -\frac{2}{3}\)",
    r"\(2a + b = \frac{2}{12} - \frac{2}{3} = -\frac{1}{2}\)",
    r"\(6a + b = \frac{6}{12} - \frac{2}{3} = -\frac{1}{6}\)",
    r"sum \(= -8\)",
    r"\(P = 12\)",
    r"\(x^2 + 8x + 12 = 0\)"))

at(31)

q(75, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) and \(\beta\) be the sum and the product of all the non-zero solutions of the equation \((\bar{z})^2 + |z| = 0\), \(z \in \mathbb{C}\). Then \(4(\alpha^2 + \beta^2)\) is equal to :"),
  opts("6", "4", "8", "2"),
  ["B"],
  p(r"\(z = x + iy\)",
    r"\(\bar{z} = x - iy\)",
    r"\(\bar{z}^2 = x^2 - y^2 - 2ixy\)",
    r"\(\Rightarrow x^2 - y^2 - 2ixy + \sqrt{x^2 + y^2} = 0\)",
    r"\(\Rightarrow x = 0\) or \(y = 0\)",
    r"For \(x = 0\): \(-y^2 + |y| = 0\), \(|y| = |y|^2\), \(y = 0, \pm 1\) \(\Rightarrow i, -i\) are roots",
    r"For \(y = 0\): \(x^2 + |x| = 0 \Rightarrow x = 0\)",
    r"\(\Rightarrow \alpha = i - i = 0\)",
    r"\(\beta = i(-i) = 1\)",
    r"\(4(0 + 1) = 4\)"))

q(76, "Three Dimensional Geometry",
  p(r"Let the point, on the line passing through the points P(1, \(-2\), 3) and Q(5, \(-4\), 7), farther from the origin and at a distance of 9 units from the point P, be \((\alpha, \beta, \gamma)\). Then \(\alpha^2 + \beta^2 + \gamma^2\) is equal to :"),
  opts("155", "150", "160", "165"),
  ["A"],
  p(r"PQ line",
    r"\(\frac{x - 1}{4} = \frac{y + 2}{-2} = \frac{z - 3}{4}\)",
    r"pt \((4t + 1, -2t - 2, 4t + 3)\)",
    r"\(\text{distance}^2 = 16t^2 + 4t^2 + 16t^2 = 81\)",
    r"\(t = \pm\frac{3}{2}\)",
    r"pt \((7, -5, 9)\)",
    r"\(\alpha^2 + \beta^2 + \gamma^2 = 155\)",
    "option (1)"))

q(77, "Conic Sections",
  p(r"A square is inscribed in the circle \(x^2 + y^2 - 10x - 6y + 30 = 0\). One side of this square is parallel to \(y = x + 3\). If \((x_i, y_i)\) are the vertices of the square, then \(\Sigma(x_i^2 + y_i^2)\) is equal to :"),
  opts("148", "156", "160", "152"),
  ["D"],
  p(img(77, 31, (185, 1105, 345, 1265), "a circle with centre (5, 3) and a square inscribed in it; the diagonals are drawn dashed, half the side is marked 2 and the distance from the centre to the right-hand side is marked sqrt(2) with a right-angle mark"),
    r"\(y = x + c\) and \(x + y + d = 0\)",
    r"\(\left|\frac{5 - 3 + c}{\sqrt{2}}\right| = \sqrt{2}\) and \(\left|\frac{8 + d}{\sqrt{2}}\right| = \sqrt{2}\)",
    r"\(|c + 2| = 2\) and \(8 + d = \pm 2\)",
    r"\(c = 0, -4\) and \(d = -10, -6\)",
    r"pts \((5, 5), (3, 3), (7, 3), (5, 1)\)",
    r"\(\Sigma(x_i^2 + y_i^2) = 25 + 25 + 9 + 9 + 49 + 9 + 25 + 1\)",
    r"\(= 152\)",
    "Option (4)"))

at(32)

q(78, "Relations and Functions",
  p(r"If the domain of the function \(\sin^{-1}\left(\frac{3x - 22}{2x - 19}\right) + \log_e\left(\frac{3x^2 - 8x + 5}{x^2 - 3x - 10}\right)\) is \((\alpha, \beta]\), then \(3\alpha + 10\beta\) is equal to-"),
  opts("97", "100", "95", "98"),
  ["A"],
  p(r"\(-1 \leq \frac{3x - 22}{2x - 19} \leq 1\) and \(\frac{3x^2 - 8x + 5}{x^2 - 3x - 10} \gt 0\)",
    r"\(x \in \left(5, \frac{41}{5}\right]\)",
    r"\(3\alpha + 10\beta = 97\)",
    "Option (1)"))

q(79, "Continuity and Differentiability",
  p(r"Let \(f(x) = x^5 + 2e^{x/4}\) for all \(x \in \mathbb{R}\). Consider a function \(g(x)\) such that \((g \circ f)(x) = x\) for all \(x \in \mathbb{R}\). Then the value of \(8g'(2)\) is :"),
  opts("16", "4", "8", "2"),
  ["A"],
  p(r"\(f(x) = 2\)",
    r"when \(x = 0\)",
    r"\(\because g'(f(x))\,f'(x) = 1\)",
    r"\(g'(2) = \frac{1}{f'(0)}\)",
    r"\(\because f'(x) = 5x^4 + \frac{2}{4}e^{x/4}\)",
    r"\(g'(2) = 2\)",
    r"Ans \(= 16\)",
    "Option (1)"))

q(80, "Determinants",
  p(r"Let \(\alpha \in (0, \infty)\) and \(A = \begin{bmatrix} 1 & 2 & \alpha \\ 1 & 0 & 1 \\ 0 & 1 & 2 \end{bmatrix}\). If \(\det\left(\text{adj}(2A - A^T)\cdot\text{adj}(A - 2A^T)\right) = 2^8\), then \((\det(A))^2\) is equal to-"),
  opts("1", "49", "16", "36"),
  ["C"],
  p(r"\(|\text{adj}(A - 2A^T)\,\text{adj}(2A - A^T)| = 2^8\)",
    r"\(|(A - 2A^T)|^2\,|2A - A^T|^2 = 2^8\)",
    r"\(|A - 2A^T|\,|2A - A^T| = \pm 2^4\)",
    r"As we know \((A - 2A^T)^T = A^T - 2A\)",
    r"\(|A - 2A^T| = |A^T - 2A|\)",
    r"\(|A - 2A^T|^2 = \pm 16\)",
    r"\(|A - 2A^T| = \pm 4\)",
    r"\(\left|\begin{bmatrix} 1 & 2 & \alpha \\ 1 & 0 & 1 \\ 0 & 1 & 2 \end{bmatrix} - \begin{bmatrix} 2 & 2 & 0 \\ 4 & 0 & 2 \\ 2\alpha & 2 & 4 \end{bmatrix}\right|\)",
    r"\(\begin{vmatrix} -1 & 0 & \alpha \\ -3 & 0 & -1 \\ -2\alpha & -1 & -2 \end{vmatrix}\)",
    r"\(1 + 3\alpha = 4\)",
    r"\(3\alpha = 3\)",
    r"\(\alpha = 1\)",
    r"\(|A| = \begin{vmatrix} 1 & 2 & 1 \\ 1 & 0 & 1 \\ 0 & 1 & 2 \end{vmatrix} = -1 - 3 = -4\)",
    r"\(|A|^2 = 16\)"))

at(33)

q(81, "Limits and Derivatives",
  p(r"If \(\lim\limits_{x \to 1} \frac{(5x + 1)^{1/3} - (x + 5)^{1/3}}{(2x + 3)^{1/2} - (x + 4)^{1/2}} = \frac{m\sqrt{5}}{n(2n)^{2/3}}\), where \(\gcd(m, n) = 1\), then \(8m + 12n\) is equal to ________ ."),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(\lim\limits_{x \to 1} \frac{\frac{1}{3}(5x + 1)^{-2/3}\cdot 5 - \frac{1}{3}(x + 5)^{-2/3}}{\frac{1}{2}(2x + 3)^{-1/2}\cdot 2 - \frac{1}{2}(x + 4)^{-1/2}}\)",
    r"\(= \frac{8}{3}\,\frac{\sqrt{5}}{6^{2/3}}\)  \(m = 8\), \(n = 3\)",
    r"\(8m + 12n = 100\)"))

q(82, "Sets",
  p(r"In a survey of 220 students of a higher secondary school, it was found that at least 125 and at most 130 students studied Mathematics; at least 85 and at most 95 studied Physics; at least 75 and at most 90 studied Chemistry; 30 studied both Physics and Chemistry; 50 studied both Chemistry and Mathematics; 40 studied both Mathematics and Physics and 10 studied none of these subjects. Let m and n respectively be the least and the most number of students who studied all the three subjects. Then m + n is equal to _____"),
  [],
  {"value": 45, "tolerance": 0},
  p(img(82, 33, (260, 1135, 520, 1405), "Venn diagram of three overlapping circles M, P and C: the region of M only is m, the M and P overlap is 40 - x, the central region common to all three is x, the M and C overlap is 50 - x, the P and C overlap is 30 - x, and the regions of P only and C only are labelled P and C"),
    r"\(125 \leq m + 90 - x \leq 130\)",
    r"\(85 \leq P + 70 - x \leq 95\)",
    r"\(75 \leq C + 80 - x \leq 90\)",
    r"\(m + P + C + 120 - 2x = 210\)",
    r"\(\Rightarrow 15 \leq x \leq 45\) & \(30 - x \geq 0\)",
    r"\(\Rightarrow 15 \leq x \leq 30\)",
    r"\(30 + 15 = 45\)"))

at(34)

q(83, "Differential Equations",
  p(r"Let the solution \(y = y(x)\) of the differential equation \(\frac{dy}{dx} - y = 1 + 4\sin x\) satisfy \(y(\pi) = 1\). Then \(y\left(\frac{\pi}{2}\right) + 10\) is equal to ______ ."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(ye^{-x} = \int(e^{-x} + 4e^{-x}\sin x)\,dx\)",
    r"\(ye^{-x} = -e^{-x} - 2(e^{-x}\sin x + e^{-x}\cos x) + C\)",
    r"\(y = -1 - 2(\sin x + \cos x) + ce^x\)",
    r"\(\because y(\pi) = 1 \Rightarrow c = 0\)",
    r"\(y(\pi/2) = -1 - 2 = -3\)",
    r"Ans \(= 10 - 3 = 7\)"))

q(84, "Three Dimensional Geometry",
  p(r"If the shortest distance between the lines \(\frac{x + 2}{2} = \frac{y + 3}{3} = \frac{z - 5}{4}\) and \(\frac{x - 3}{1} = \frac{y - 2}{-3} = \frac{z + 4}{2}\) is \(\frac{38}{3\sqrt{5}}k\) and \(\int_0^k [x^2]\,dx = \alpha - \sqrt{\alpha}\), where \([x]\) denotes the greatest integer function, then \(6\alpha^3\) is equal to _____ ."),
  [],
  {"value": 48, "tolerance": 0},
  p(r"\(\frac{38}{3\sqrt{5}}k = \frac{5\hat{i} + 5\hat{j} - 9\hat{k}}{\sqrt{5}}\cdot\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 4 \\ 1 & -3 & 2 \end{vmatrix}\)",
    r"\(\frac{38}{3\sqrt{5}}k = \frac{19}{\sqrt{5}}\)",
    r"\(k = \frac{19}{\sqrt{5}}\)",
    r"\(k = \frac{3}{2}\)",
    r"\(\int_0^{3/2}[x^2] = \int_0^1 0 + \int_1^{\sqrt{2}} 1 + \int_{\sqrt{2}}^{3/2} 2\)",
    r"\(= \sqrt{2} - 1 + 2\left(\frac{3}{2} - \sqrt{2}\right)\)",
    r"\(= 2 - \sqrt{2}\)",
    r"\(\alpha = 2\)",
    r"\(\Rightarrow 6\alpha^3 = 48\)"),
  note="The working prints 'k = 19/sqrt(5)' as a step before 'k = 3/2'; the value of k is 3/2, which is what is used, so the answer is unaffected.")

at(35)

q(85, "Matrices",
  p(r"Let A be a square matrix of order 2 such that \(|A| = 2\) and the sum of its diagonal elements is \(-3\). If the points \((x, y)\) satisfying \(A^2 + xA + yI = 0\) lie on a hyperbola, whose transverse axis is parallel to the x-axis, eccentricity is e and the length of the latus rectum is \(\ell\), then \(e^4 + \ell^4\) is equal to ______"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"Given \(|A| = 2\)",
    r"trace \(A = -3\)",
    r"and \(A^2 + xA + yI = 0\)",
    r"\(\Rightarrow x = 3, y = 2\)",
    r"so, information is incomplete to determine eccentricity of hyperbola (e) and length of latus rectum of hyperbola (\(\ell\))"),
  status="BONUS",
  key="Career Point: Bonus (NTA answer 25)",
  note="Bonus: Career Point's answer is Bonus because the data fix only x = 3 and y = 2, which does not determine a hyperbola; NTA's answer as quoted by Career Point is 25.")

q(86, "Sequences and Series",
  p(r"Let \(a = 1 + \frac{{}^2C_2}{3!} + \frac{{}^3C_2}{4!} + \frac{{}^4C_2}{5!} + \ldots\),",
    r"\(b = 1 + \frac{{}^1C_0 + {}^1C_1}{1!} + \frac{{}^2C_0 + {}^2C_1 + {}^2C_2}{2!} + \frac{{}^3C_0 + {}^3C_1 + {}^3C_2 + {}^3C_3}{3!} + \ldots\).",
    r"Then \(\frac{2b}{a^2}\) is equal to ________ ."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(f(x) = 1 + \frac{(1 + x)}{1!} + \frac{(1 + x)^2}{2!} + \frac{(1 + x)^3}{3!} + \ldots\)",
    r"\(\frac{e^{(1 + x)}}{1 + x} = \frac{1}{1 + x} + 1 + \frac{(1 + x)}{2!} + \frac{(1 + x)^2}{3!} + \frac{(1 + x)^3}{4!} + \ldots\)",
    r"coeff. \(x^2\) in RHS : \(1 + \frac{{}^2C_2}{3} + \frac{{}^3C_2}{4} + \ldots = a\)",
    r"coeff. \(x^2\) in L.H.S. : \(e\left(1 + x + \frac{x^2}{2!}\ldots\right)\left(1 - x + \frac{x^2}{2!}\ldots\right)\) is \(e - e + \frac{e}{2!} = a\)",
    r"\(b = 1 + \frac{2}{1!} + \frac{2^2}{2!} + \frac{2^3}{3!} + \ldots = e^2\)",
    r"\(\frac{2b}{a^2} = 8\)"))

q(87, "Matrices",
  p(r"Let A be a \(3 \times 3\) matrix of non-negative real elements such that \(A\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = 3\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}\). Then the maximum value of \(\det(A)\) is ________ ."),
  [],
  {"value": 27, "tolerance": 0},
  p(r"Let \(A = \begin{bmatrix} a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \\ c_1 & c_2 & c_3 \end{bmatrix}\)",
    r"\(A\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = 3\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}\)",
    r"\(\Rightarrow a_1 + a_2 + a_3 = 3\) .....(1)",
    r"\(\Rightarrow b_1 + b_2 + b_3 = 3\) .....(2)",
    r"\(\Rightarrow c_1 + c_2 + c_3 = 3\) .....(3)",
    r"Now,",
    r"\(|A| = (a_1b_2c_3 + a_2b_3c_1 + a_3b_1c_2) - (a_3b_2c_1 + a_2b_1c_3 + a_1b_3c_2)\)",
    r"\(\therefore\) From above information, clearly \(|A|_{max} = 27\),",
    r"when \(a_1 = 3, b_2 = 3, c_3 = 3\)"))

at(36)

q(88, "Conic Sections",
  p(r"Let the length of the focal chord PQ of the parabola \(y^2 = 12x\) be 15 units. If the distance of PQ from the origin is p, then \(10p^2\) is equal to ____"),
  [],
  {"value": 72, "tolerance": 0},
  p(img(88, 36, (185, 585, 455, 795), "the parabola y^2 = 12x with its focus (3, 0); the focal chord PQ of length 15 passes through the focus, P above the axis and Q below it, and the perpendicular from the origin to the chord is marked with a right angle"),
    r"length of focal chord \(= 4a\,\text{cosec}^2\theta = 15\)",
    r"\(12\,\text{cosec}^2\theta = 15\)",
    r"\(\sin^2\theta = \frac{4}{5}\)",
    r"\(\tan^2\theta = 4\)",
    r"\(\tan\theta = 2\)",
    r"equation \(\frac{y - 0}{x - 3} = 2\)",
    r"\(y = 2x - 6\)",
    r"\(2x - y - 6 = 0\)",
    r"\(p = \frac{6}{\sqrt{5}}\)",
    r"\(10p^2 = 10\cdot\frac{36}{5} = 72\)"))

q(89, "Vector Algebra",
  p(r"Let ABC be a triangle of area \(15\sqrt{2}\) and the vectors \(\overrightarrow{AB} = \hat{i} + 2\hat{j} - 7\hat{k}\), \(\overrightarrow{BC} = a\hat{i} + b\hat{j} + c\hat{k}\) and \(\overrightarrow{AC} = 6\hat{i} + d\hat{j} - 2\hat{k}\), \(d \gt 0\). Then the square of the length of the largest side of the triangle ABC is-"),
  [],
  {"value": 54, "tolerance": 0},
  p(img(89, 37, (185, 140, 520, 365), "triangle ABC with A at the top, B at the bottom left and C at the bottom right; side AB is labelled with the vector i + 2j - 7k, side AC with 6i + dj - 2k, and side BC with ai + bj + ck"),
    r"Area \(= \frac{1}{2}\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & -7 \\ 6 & d & -2 \end{vmatrix} = 15\sqrt{2}\)",
    r"\((-4 + 7d)\hat{i} - \hat{j}(-2 + 42) + \hat{k}(d - 12)\)",
    r"\((7d - 4)^2 + (40)^2 + (d - 12)^2 = 1800\)",
    r"\(50d^2 - 80d - 40 = 0\)",
    r"\(5d^2 - 8d - 4 = 0\)",
    r"\(5d^2 - 10d - 2d - 4 = 0\)",
    r"\(5d(d - 2) + 2(d - 2) = 0\)",
    r"\(d = 2\) or \(d = -\frac{2}{5}\)",
    r"\(\because d \gt 0, d = 2\)",
    r"\((a + 1)\hat{i} + (b + 2)\hat{j} + (c - 7)\hat{k} = 6\hat{i} + 2\hat{j} - 2\hat{k}\)",
    r"\(a + 1 = 6\) and \(b + 2 = 2, c - 7 = -2\)",
    r"\(a = 5,\ b = 0,\ c = 5\)",
    r"\(|AB| = \sqrt{1 + 4 + 49} = \sqrt{54}\)",
    r"\(|BC| = \sqrt{25 + 25} = \sqrt{50}\)",
    r"\(|AC| = \sqrt{36 + 4 + 4} = \sqrt{44}\)",
    "Ans. 54"))

at(37)

q(90, "Integrals",
  p(r"If \(\int_0^{\pi/4} \frac{\sin^2 x}{1 + \sin x\cos x}\,dx = \frac{1}{a}\log_e\left(\frac{a}{3}\right) + \frac{\pi}{b\sqrt{3}}\), where \(a, b \in \mathbb{N}\), then \(a + b\) is equal to ________"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\int_0^{\pi/4} \frac{\sin^2 x}{1 + \frac{1}{2}\sin 2x}\,dx = \int_0^{\pi/4} \frac{1 - \cos 2x}{2 + \sin 2x}\,dx\)",
    r"\(\int_0^{\pi/4} \frac{1}{2 + \sin 2x}\,dx - \int_0^{\pi/4} \frac{\cos 2x}{2 + \sin 2x}\,dx\)",
    r"\((I_1) - (I_2)\)",
    r"\((I_1) = \int_0^{\pi/4} \frac{dx}{2 + \frac{2\tan x}{1 + \tan^2 x}}\)",
    r"\(\int_0^{\pi/4} \frac{\sec^2 x\,dx}{2\tan^2 x + 2\tan x + 2}\)",
    r"\(\tan x = t\)",
    r"\(\frac{1}{2}\int_0^1 \frac{dt}{\left(t + \frac{1}{2}\right)^2 + \frac{3}{4}} = \frac{\pi}{6\sqrt{3}}\)",
    r"\(I_2 = \int_0^{\pi/4} \frac{\cos 2x}{2 + \sin 2x}\,dx = \frac{1}{2}\left(\ln\frac{3}{2}\right)\)",
    r"\(I_1 - I_2 = \frac{1}{\sqrt{3}}\frac{\pi}{6} + \frac{1}{2}\ln\frac{2}{3}\)",
    r"\(\Rightarrow a = 2, b = 6\)",
    "Ans. 8"))

paper.save()
