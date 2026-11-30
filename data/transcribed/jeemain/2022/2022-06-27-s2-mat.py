"""27 Jun 2022 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-27-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(24)

q(61, "Complex Numbers and Quadratic Equations",
  p(r"The number of points of intersection of \(|z - (4 + 3i)| = 2\) and \(|z| + |z - 4| = 6\), \(z \in C\), is"),
  opts("0", "1", "2", "3"),
  ["C"],
  p(r"\(C_1 : |z - (4 + 3i)| = 2\) and \(C_2 : |z| + |z - 4| = 6,\ z \in C\)",
    r"\(C_1\) represents a circle with centre \((4, 3)\) and radius 2 and \(C_2\) represents an ellipse with foci at \((0, 0)\) and \((4, 0)\) and length of major axis \(= 6\), and length of semi-major axis \(2\sqrt{5}\), and \((4, 2)\) lies inside both \(C_1\) and \(C_2\) and \((4, 3)\) lies outside the \(C_2\)",
    img(61, 24, (190, 430, 630, 815), "the circle with centre (4, 3) and the ellipse with foci (0, 0) and (4, 0) crossing the x-axis at (-1, 0) and (5, 0); the circle and the ellipse intersect at two points"),
    "So, number of intersection points = 2"),
  note="The working calls \\(2\\sqrt{5}\\) the semi-major axis; the semi-major axis is 3 (\\(\\sqrt{5}\\) is the semi-minor axis). The answer is unaffected.")

q(62, "Determinants",
  p(r"Let \(f(x) = \begin{vmatrix} a & -1 & 0 \\ ax & a & -1 \\ ax^2 & ax & a \end{vmatrix}\), \(a \in R\). Then the sum of the square of all the values of \(a\), for which \(2f'(10) - f'(5) + 100 = 0\), is-"),
  opts("117", "106", "125", "136"),
  ["C"],
  p(r"\(f(x) = \begin{vmatrix} a & -1 & 0 \\ ax & a & -1 \\ ax^2 & ax & a \end{vmatrix}\), \(a \in R\)",
    r"\(f(x) = a(a^2 + ax) + 1(a^2x + ax^2)\)",
    r"\(= a(x + a)^2\)",
    r"\(f'(x) = 2a(x + a)\)",
    r"Now, \(2f'(10) - f'(5) + 100 = 0\)",
    r"\(\Rightarrow 2 \cdot 2a(10 + a) - 2a(5 + a) + 100 = 0\)",
    r"\(\Rightarrow a^2 + 15a + 50 = 0\)",
    r"\(\Rightarrow a = -10, -5\)",
    r"\(\therefore\) Sum of squares of values of \(a = 125\)."))

at(25)

q(63, "Complex Numbers and Quadratic Equations",
  p(r"Let for some real numbers \(\alpha\) and \(\beta\), \(a = \alpha - i\beta\). If the system of equations \(4ix + (1 + i)y = 0\) and \(8\left(\cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}\right)x + \bar{a}y\) has more than one solution, then \(\frac{\alpha}{\beta}\) is equal to"),
  opts(r"\(-2 + \sqrt{3}\)", r"\(2 - \sqrt{3}\)", r"\(2 + \sqrt{3}\)", r"\(-2 - \sqrt{3}\)"),
  ["B"],
  p(r"Given \(a = \alpha - i\beta\) and",
    r"\(4ix + (1 + i)y = 0\) &nbsp;&nbsp; ...(i)",
    r"\(8\left(\cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}\right)x + \bar{a}y = 0\) &nbsp;&nbsp; ...(ii)",
    "By (i)",
    r"\(\frac{x}{y} = \frac{-(1 + i)}{4i}\) &nbsp;&nbsp; ...(iii)",
    "By (ii)",
    r"\(\frac{x}{y} = \frac{-\bar{a}}{8\left(\frac{-1}{2} + \frac{\sqrt{3}\,i}{2}\right)}\) &nbsp;&nbsp; ...(iv)",
    "Now by (iii) and (iv)",
    r"\(\frac{1 + i}{4i} = \frac{\bar{a}}{4(-1 + \sqrt{3}i)}\)",
    r"\(\Rightarrow \bar{a} = (\sqrt{3} - 1) + (\sqrt{3} + 1)i\)",
    r"\(\Rightarrow \alpha + i\beta = (\sqrt{3} - 1) + (\sqrt{3} + 1)i\)",
    r"\(\therefore \frac{\alpha}{\beta} = \frac{\sqrt{3} - 1}{\sqrt{3} + 1} = 2 - \sqrt{3}\)"),
  note="The question as printed has no \"= 0\" after the second equation (\\(\\bar{a}y\\) is left open); the solution treats it as \\(= 0\\).")

q(64, "Matrices",
  p(r"Let A and B be two \(3 \times 3\) matrices such that \(AB = I\) and \(|A| = \frac{1}{8}\). Then \(|\text{adj}(B\,\text{adj}(2A))|\) is equal to"),
  opts("16", "32", "64", "128"),
  ["C"],
  p(r"A and B are two matrices of order \(3 \times 3\)",
    r"and \(AB = I\), &nbsp;&nbsp; \(|A| = \frac{1}{8}\)",
    r"Now, \(|A||B| = 1\)",
    r"\(|B| = 8\)",
    r"\(\therefore |\text{adj}(B\,\text{adj}(2A))| = |B\,\text{adj}(2A)|^2\)",
    r"\(= |B|^2\,|\text{adj}(2A)|^2\)",
    r"\(= 2^6 |2A|^{2 \times 2}\)",
    r"\(= 2^6 \cdot 2^{12} \cdot \frac{1}{2^{12}} = 64\)"))

q(65, "Sequences and Series",
  p(r"Let \(S = 2 + \frac{6}{7} + \frac{12}{7^2} + \frac{20}{7^3} + \frac{30}{7^4} + \ldots\). Then 4S is equal to-"),
  opts(r"\(\left(\frac{7}{3}\right)^2\)", r"\(\frac{7^3}{3^2}\)", r"\(\left(\frac{7}{3}\right)^3\)", r"\(\frac{7^2}{3^3}\)"),
  ["C"],
  p(r"\(S = 2 + \frac{6}{7} + \frac{12}{7^2} + \frac{20}{7^3} + \frac{30}{7^4} + \ldots\) &nbsp;&nbsp; ...(i)",
    r"\(\frac{1}{7}S = \frac{2}{7} + \frac{6}{7^2} + \frac{12}{7^3} + \frac{20}{7^4} + \ldots\) &nbsp;&nbsp; ...(ii)",
    "(i) \u2013 (ii)",
    r"\(\frac{6}{7}S = 2 + \frac{4}{7} + \frac{6}{7^2} + \frac{8}{7^3} + \ldots\) &nbsp;&nbsp; ...(iii)",
    r"\(\frac{6}{7^2}S = \frac{2}{7} + \frac{4}{7^2} + \frac{6}{7^3} + \ldots\) &nbsp;&nbsp; ...(iv)",
    "(iii) \u2013 (iv)",
    r"\(\left(\frac{6}{7}\right)^2 S = 2 + \frac{2}{7} + \frac{2}{7^2} + \frac{2}{7^3} + \ldots\)",
    r"\(= 2\left[\frac{1}{1 - \frac{1}{7}}\right] = 2\left(\frac{7}{6}\right)\)",
    r"\(\therefore 4S = 8\left(\frac{7}{6}\right)^3 = \left(\frac{7}{3}\right)^3\)"))

at(26)

q(66, "Sequences and Series",
  p(r"If \(a_1, a_2, a_3, \ldots\) and \(b_1, b_2, b_3, \ldots\) are A.P., and \(a_1 = 2\), \(a_{10} = 3\), \(a_1 b_1 = 1 = a_{10} b_{10}\), then \(a_4 b_4\) is equal to-"),
  opts(r"\(\frac{35}{27}\)", "1", r"\(\frac{27}{28}\)", r"\(\frac{28}{27}\)"),
  ["D"],
  p(r"\(a_1, a_2, a_3, \ldots\) are in A.P. (Let common difference be \(d_1\))",
    r"\(b_1, b_2, b_3, \ldots\) are in A.P. (Let common difference be \(d_2\))",
    r"and \(a_1 = 2\), \(a_{10} = 3\), \(a_1 b_1 = 1 = a_{10} b_{10}\)",
    r"\(\because a_1 b_1 = 1 \quad \therefore b_1 = \frac{1}{2}\)",
    r"\(a_{10} b_{10} = 1 \quad \therefore b_{10} = \frac{1}{3}\)",
    r"Now, \(a_{10} = a_1 + 9d_1 \Rightarrow d_1 = \frac{1}{9}\)",
    r"\(b_{10} = b_1 + 9d_2 \Rightarrow d_2 = \frac{1}{9}\left[\frac{1}{3} - \frac{1}{2}\right] = -\frac{1}{54}\)",
    r"Now, \(a_4 = 2 + \frac{3}{9} = \frac{7}{3}\)",
    r"\(b_4 = \frac{1}{2} - \frac{3}{54} = \frac{4}{9}\)",
    r"\(\therefore a_4 b_4 = \frac{28}{27}\)"))

at(27)

q(67, "Application of Derivatives",
  p(r"If m and n respectively are the number of local maximum and local minimum points of the function \(f(x) = \displaystyle\int_0^{x^2} \frac{t^2 - 5t + 4}{2 + e^t}\,dt\), then the ordered pair (m, n) is equal to-"),
  opts("(3, 2)", "(2, 3)", "(2, 2)", "(3, 4)"),
  ["B"],
  p(r"\(f(x) = \displaystyle\int_0^{x^2} \frac{t^2 - 5t + 4}{2 + e^t}\,dt\)",
    r"\(f'(x) = 2x\left(\frac{x^4 - 5x^2 + 4}{2 + e^{x^2}}\right) = 0\)",
    r"\(x = 0\), or \((x^2 - 4)(x^2 - 1) = 0\)",
    r"\(x = 0,\ x = \pm 2, \pm 1\)",
    r"Now, \(f'(x) = \frac{2x(x + 1)(x - 1)(x + 2)(x - 2)}{(e^{x^2} + 2)}\)",
    r"\(f'x\) changes sign from positive to negative at \(x = -1, 1\) So, number of local maximum points \(= 2\)",
    r"\(f'x\) changes sign from negative to positive at \(x = -2, 0, 2\) So, number of local minimum points \(= 3\)",
    r"\(\therefore m = 2, n = 3\)"))

q(68, "Integrals",
  p(r"Let f be a differentiable function in \(\left(0, \frac{\pi}{2}\right)\). If \(\displaystyle\int_{\cos x}^{1} t^2 f(t)\,dt = \sin^3 x + \cos x\), then \(\frac{1}{\sqrt{3}} f'\left(\frac{1}{\sqrt{3}}\right)\) is equal to"),
  opts(r"\(6 - 9\sqrt{2}\)", r"\(6 - \frac{9}{\sqrt{2}}\)", r"\(\frac{9}{2} - 6\sqrt{2}\)", r"\(\frac{9}{\sqrt{2}} - 6\)"),
  ["B"],
  p(r"\(\displaystyle\int_{\cos x}^{1} t^2 f(t)\,dt = \sin^3 x + \cos x\)",
    r"\(\Rightarrow \sin x \cos^2 x\, f(\cos x) = 3\sin^2 x \cos x - \sin x\)",
    r"\(\Rightarrow f(\cos x) = 3\tan x - \sec^2 x\)",
    r"\(\Rightarrow f'(\cos x)\cdot(-\sin x) = 3\sec^2 x - 2\sec^2 x \tan x\)",
    img(68, 27, (400, 1000, 575, 1160), "right triangle with hypotenuse root 3, vertical side root 2 and base 1, with the angle x marked between the base and the hypotenuse"),
    r"Put \(\cos x = \frac{1}{\sqrt{3}}\),",
    r"\(\therefore f'\left(\frac{1}{\sqrt{3}}\right)\left(-\frac{\sqrt{2}}{\sqrt{3}}\right) = 9 - 6\sqrt{2}\)",
    r"\(\frac{1}{\sqrt{3}} f'\left(\frac{1}{\sqrt{3}}\right) = 6 - \frac{9}{\sqrt{2}}\)"))

at(28)

q(69, "Integrals",
  p(r"The integral \(\displaystyle\int_0^1 \frac{1}{7^{\left[\frac{1}{x}\right]}}\,dx\), where [.] denotes the greatest integer function, is equal to-"),
  opts(r"\(1 + 6\log_e\left(\frac{6}{7}\right)\)", r"\(1 - 6\log_e\left(\frac{6}{7}\right)\)", r"\(\log_e\left(\frac{7}{6}\right)\)", r"\(1 - 7\log_e\left(\frac{6}{7}\right)\)"),
  ["A"],
  p(r"\(\displaystyle\int_0^1 \frac{1}{7^{\left[\frac{1}{x}\right]}}\,dx\), let \(\frac{1}{x} = t\)",
    r"\(\frac{-1}{x^2}dx = dt\)",
    r"\(= \displaystyle\int_\infty^1 \frac{1}{-t^2 7^{[t]}}\,dt = \int_1^\infty \frac{1}{t^2 7^{[t]}}\,dt\)",
    r"\(= \displaystyle\int_1^2 \frac{1}{7t^2}\,dt + \int_2^3 \frac{1}{7^2 t^2}\,dt + \ldots\)",
    r"\(= \frac{1}{7}\left[-\frac{1}{t}\right]_1^2 + \frac{1}{7^2}\left[\frac{-1}{t}\right]_2^3 + \frac{1}{7^3}\left[-\frac{1}{t}\right]_2^3 + \ldots\)",
    r"\(= \displaystyle\sum_{n=1}^{\infty} \frac{1}{7^n}\left(\frac{1}{n} - \frac{1}{n + 1}\right)\)",
    r"\(= \displaystyle\sum_{n=1}^{\infty} \frac{\left(\frac{1}{7^n}\right)}{n} - 7\sum_{n=1}^{\infty} \frac{\left(\frac{1}{7}\right)^{n+1}}{n + 1}\)",
    r"\(= -\log\left(1 - \frac{1}{7}\right) + 7\log\left(1 - \frac{1}{7}\right) + 1\)",
    r"\(= 1 + 6\log\frac{6}{7}\)"))

q(70, "Differential Equations",
  p(r"If the solution curve of the differential equation \(((\tan^{-1} y) - x)\,dy = (1 + y^2)\,dx\) passes through the point (1, 0), then the abscissa of the point on the curve whose ordinate is \(\tan(1)\), is-"),
  opts("2e", r"\(\frac{2}{e}\)", "2", r"\(\frac{1}{e}\)"),
  ["B"],
  p(r"\(((\tan^{-1} y) - x)\,dy = (1 + y^2)\,dx\)",
    r"\(\frac{dx}{dy} + \frac{x}{1 + y^2} = \frac{\tan^{-1} y}{1 + y^2}\)",
    r"I.F. \(= e^{\int \frac{1}{1 + y^2}dy} = e^{\tan^{-1} y}\)",
    r"\(\therefore\) Solution",
    r"\(x \cdot e^{\tan^{-1} y} = \displaystyle\int \frac{e^{\tan^{-1} y}\tan^{-1} y}{1 + y^2}\,dy\)",
    r"Let \(e^{\tan^{-1} y} = t\)",
    r"\(\frac{e^{\tan^{-1} y}}{1 + y^2} = dt\)",
    r"\(\Rightarrow x\,e^{\tan^{-1} y} = \displaystyle\int \ln t\,dt = t\ln t - t + c\)",
    r"\(\Rightarrow x\,e^{\tan^{-1} y} = e^{\tan^{-1} y}\tan^{-1} y - e^{\tan^{-1} y} + c\) &nbsp;&nbsp; ...(i)",
    r"\(\because\) It passes through \((1, 0) \Rightarrow c = 2\)",
    r"Now put \(y = \tan 1\), then",
    r"\(ex = e - e + 2\)",
    r"\(\Rightarrow x = \frac{2}{e}\)"))

at(29)

q(71, "Conic Sections",
  p(r"If the equation of the parabola, whose vertex is at (5, 4) and the directrix is \(3x + y - 29 = 0\), is \(x^2 + ay^2 + bxy + cx + dy + k = 0\), then \(a + b + c + d + k\) is equal to"),
  opts("575", "\u2013575", "576", "\u2013576"),
  ["D"],
  p(r"Given vertex is (5, 4) and directrix \(3x + y - 29 = 0\)",
    r"Let foot of perpendicular of (5, 4) on directrix is \((x_1, y_1)\)",
    r"\(\frac{x_1 - 5}{3} = \frac{y_1 - 4}{1} = \frac{-(-10)}{10}\)",
    r"\(\therefore (x_1, y_1) = (8, 5)\)",
    "So, focus of parabola will be S = (2, 3)",
    "Let P(x, y) be any point on parabola, then",
    r"\((x - 2)^2 + (y - 3)^2 = \frac{(3x + y - 29)^2}{10}\)",
    r"\(\Rightarrow 10(x^2 + y^2 - 4x - 6y + 13) = 9x^2 + y^2 + 841 + 6xy - 58y - 174x\)",
    r"\(\Rightarrow x^2 + 9y^2 - 6xy + 134x - 2y - 711 = 0\)",
    "and given parabola",
    r"\(x^2 + ay^2 + bxy + cx + dy + k = 0\)",
    r"\(\therefore a = 9, b = -6, c = 134, d = -2, k = -711\)",
    r"\(\therefore a + b + c + d + k = -576\)"))

q(72, "Conic Sections",
  p(r"The set of values of k, for which the circle \(C : 4x^2 + 4y^2 - 12x + 8y + k = 0\) lies inside the fourth quadrant and the point \(\left(1, -\frac{1}{3}\right)\) lies on or inside the circle C, is-"),
  opts("An empty set", r"\(\left(6, \frac{65}{9}\right]\)", r"\(\left[\frac{80}{9}, 10\right)\)", r"\(\left(9, \frac{92}{9}\right]\)"),
  ["D"],
  p(r"\(C : 4x^2 + 4y^2 - 12x + 8y + k = 0\)",
    r"\(\because \left(1, -\frac{1}{3}\right)\) lies on or inside the C",
    r"then \(4 + \frac{4}{9} - 12 - \frac{8}{3} + k \leq 0\)",
    r"\(\Rightarrow k \leq \frac{92}{9}\)",
    r"Now, circle lies in 4th quadrant, centre \(= \left(\frac{3}{2}, -1\right)\)",
    r"\(\therefore r < 1 \Rightarrow \sqrt{\frac{9}{4} + 1 - \frac{k}{4}} < 1\)",
    r"\(\Rightarrow \frac{13}{4} - \frac{k}{4} < 1\)",
    r"\(\Rightarrow \frac{k}{4} > \frac{9}{4}\)",
    r"\(\Rightarrow k > 9\)",
    r"\(\therefore k \in \left(9, \frac{92}{9}\right]\)"))

at(30)

q(73, "Three Dimensional Geometry",
  p(r"Let the foot of the perpendicular from the point (1, 2, 4) on the line \(\frac{x + 2}{4} = \frac{y - 1}{2} = \frac{z + 1}{3}\) be P. Then the distance of P from the plane \(3x + 4y + 12z + 23 = 0\) is-"),
  opts("5", r"\(\frac{50}{13}\)", "4", r"\(\frac{63}{13}\)"),
  ["A"],
  p(r"\(L : \frac{x + 2}{4} = \frac{y - 1}{2} = \frac{z + 1}{3} = t\)",
    r"Let \(P = (4t - 2, 2t + 1, 3t - 1)\)",
    r"\(\because\) P is the foot of perpendicular to (1, 2, 4)",
    r"\(\therefore 4(4t - 3) + 2(2t - 1) + 3(3t - 5) = 0\)",
    r"\(\Rightarrow 29t = 29 \Rightarrow t = 1\)",
    r"\(\therefore P = (2, 3, 2)\)",
    r"Now, distance of P from the plane \(3x + 4y + 12z + 23 = 0\), is",
    r"\(\left|\frac{6 + 12 + 24 + 23}{\sqrt{9 + 16 + 144}}\right| = \frac{65}{13} = 5\)"))

q(74, "Three Dimensional Geometry",
  p(r"The shortest distance between the lines \(\frac{x - 3}{2} = \frac{y - 2}{3} = \frac{z - 1}{-1}\) and \(\frac{x + 3}{2} = \frac{y - 6}{1} = \frac{z - 5}{3}\), is"),
  opts(r"\(\frac{18}{\sqrt{5}}\)", r"\(\frac{22}{3\sqrt{5}}\)", r"\(\frac{46}{3\sqrt{5}}\)", r"\(6\sqrt{3}\)"),
  ["A"],
  p(r"\(L_1 : \frac{x - 3}{2} = \frac{y - 2}{3} = \frac{z - 1}{-1}\)",
    r"\(L_2 : \frac{x + 3}{2} = \frac{y - 6}{1} = \frac{z - 5}{3}\)",
    r"Now, \(\vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & -1 \\ 2 & 1 & 3 \end{vmatrix} = 10\hat{i} - 8\hat{j} - 4\hat{k}\)",
    r"and \(\vec{a}_2 - \vec{a}_1 = 6\hat{i} - 4\hat{j} - 4\hat{k}\)",
    r"\(\therefore\) S.D. \(= \left|\frac{60 + 32 + 16}{\sqrt{100 + 64 + 16}}\right| = \frac{108}{\sqrt{180}} = \frac{18}{\sqrt{5}}\)"),
  note="In the working \\(\\vec{a}_2 - \\vec{a}_1\\) is printed as \\(6\\hat{i} - 4\\hat{j} - 4\\hat{k}\\) (the points are (3, 2, 1) and (-3, 6, 5), giving \\(-6\\hat{i} + 4\\hat{j} + 4\\hat{k}\\)); only the sign differs and the modulus gives the same distance.")

at(31)

q(75, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be the vectors along the diagonals of a parallelogram having area \(2\sqrt{2}\). Let the angle between \(\vec{a}\) and \(\vec{b}\) be acute, \(|\vec{a}| = 1\), and \(|\vec{a}\cdot\vec{b}| = |\vec{a} \times \vec{b}|\). If \(\vec{c} = 2\sqrt{2}(\vec{a} \times \vec{b}) - 2\vec{b}\), then an angle between \(\vec{b}\) and \(\vec{c}\) is"),
  opts(r"\(\frac{\pi}{4}\)", r"\(-\frac{\pi}{4}\)", r"\(\frac{5\pi}{6}\)", r"\(\frac{3\pi}{4}\)"),
  ["D"],
  p(r"\(\because \vec{a}\) and \(\vec{b}\) be the vectors along the diagonals of a parallelogram having area \(2\sqrt{2}\).",
    r"\(\therefore \frac{1}{2}|\vec{a} \times \vec{b}| = 2\sqrt{2}\)",
    r"\(|\vec{a}||\vec{b}|\sin\theta = 4\sqrt{2}\)",
    r"\(\Rightarrow |\vec{b}|\sin\theta = 4\sqrt{2}\) &nbsp;&nbsp; ...(i)",
    r"and \(|\vec{a}\cdot\vec{b}| = |\vec{a} \times \vec{b}|\)",
    r"\(|\vec{a}||\vec{b}|\cos\theta = |\vec{a}||\vec{b}|\sin\theta\)",
    r"\(\Rightarrow \tan\theta = 1 \quad \therefore \theta = \frac{\pi}{4}\)",
    r"By (i) \(|\vec{b}| = 8\)",
    r"Now \(\vec{c} = 2\sqrt{2}(\vec{a} \times \vec{b}) - 2\vec{b}\)",
    r"\(\Rightarrow \vec{c}\cdot\vec{b} = -2|\vec{b}|^2 = -128\) &nbsp;&nbsp; ...(ii)",
    r"and \(\vec{c}\cdot\vec{c} = 8|\vec{a} \times \vec{b}|^2 + 4|\vec{b}|^2\)",
    r"\(\Rightarrow |\vec{c}|^2 = 8 \cdot 32 + 4 \cdot 64\)",
    r"\(\Rightarrow |\vec{c}| = 16\sqrt{2}\) &nbsp;&nbsp; ...(iii)",
    "From (ii) and (iii)",
    r"\(|\vec{c}||\vec{b}|\cos\alpha = -128\)",
    r"\(\Rightarrow \cos\alpha = \frac{-1}{\sqrt{2}}\)",
    r"\(\alpha = \frac{3\pi}{4}\)"))

q(76, "Statistics",
  p(r"The mean and variance of the data 4, 5, 6, 6, 7, 8, x, y where \(x \lt y\) are 6 and \(\frac{9}{4}\) respectively. The \(x^4 + y^2\) is equal to"),
  opts("162", "320", "674", "420"),
  ["B"],
  p(r"Mean \(= \frac{4 + 5 + 6 + 6 + 7 + 8 + x + y}{8} = 6\)",
    r"\(\therefore x + y = 12\) &nbsp;&nbsp; ...(i)",
    "And variance",
    r"\(= \frac{2^2 + 1^2 + 0^2 + 0^2 + 1^2 + 2^2 + (x - 6)^2 + (y - 6)^2}{8}\)",
    r"\(= \frac{9}{4}\)",
    r"\(\therefore (x - 6)^2 + (y - 6)^2 = 8\) &nbsp;&nbsp; ...(ii)",
    "From (i) and (ii)",
    r"\(x = 4\) and \(y = 8\)",
    r"\(\therefore x^4 + y^2 = 320\)"))

at(32)

q(77, "Probability",
  p(r"If a point A(x, y) lies in the region bounded by the y-axis, straight lines \(2y + x = 6\) and \(5x - 6y = 30\), then the probability that \(y \lt 1\) is-"),
  opts(r"\(\frac{1}{6}\)", r"\(\frac{5}{6}\)", r"\(\frac{2}{3}\)", r"\(\frac{6}{7}\)"),
  ["B"],
  p("The required probability",
    img(77, 32, (185, 610, 570, 1015), "the triangle ABC bounded by the y-axis with A(0, -5) and B(0, 3), and the lines x + 2y = 6 and 5x - 6y = 30 meeting at C(6, 0); the horizontal line y = 1 meets the y-axis at P and the line x + 2y = 6 at Q, and the part of the triangle below y = 1 is hatched"),
    r"\(= \frac{\text{Area of Region PQCAP}}{\text{Area of Region ABCA}}\)",
    r"\(= \frac{\frac{1}{2} \times 8 \times 6 - \frac{1}{2} \times 2 \times 4}{\frac{1}{2} \times 8 \times 6}\)",
    r"\(= \frac{5}{6}\)"))

q(78, "Inverse Trigonometric Functions",
  p(r"The value of \(\cot\left(\displaystyle\sum_{n=1}^{50} \tan^{-1}\left(\frac{1}{1 + n + n^2}\right)\right)\) is-"),
  opts(r"\(\frac{26}{25}\)", r"\(\frac{25}{26}\)", r"\(\frac{50}{51}\)", r"\(\frac{52}{51}\)"),
  ["A"],
  p(r"\(\cot\left(\displaystyle\sum_{n=1}^{50} \tan^{-1}\left(\frac{1}{1 + n + n^2}\right)\right)\)",
    r"\(= \cot\left(\displaystyle\sum_{n=1}^{50} \tan^{-1}\left(\frac{(n + 1) - n}{1 + (n + 1)n}\right)\right)\)",
    r"\(= \cot\left(\displaystyle\sum_{n=1}^{50} \left(\tan^{-1}(n + 1) - \tan^{-1}n\right)\right)\)",
    r"\(= \cot(\tan^{-1}51 - \tan^{-1}1)\)",
    r"\(= \cot\left(\tan^{-1}\left(\frac{51 - 1}{1 + 51}\right)\right)\)",
    r"\(= \cot\left(\cot^{-1}\left(\frac{52}{50}\right)\right)\)",
    r"\(= \frac{26}{25}\)"))

at(33)

q(79, "Trigonometric Functions",
  p(r"\(\alpha = \sin 36^\circ\) is a root of which of the following equation ?"),
  opts(r"\(16x^4 - 10x^2 - 5 = 0\)", r"\(16x^4 + 20x^2 - 5 = 0\)", r"\(16x^4 - 20x^2 + 5 = 0\)", r"\(16x^4 - 10x^2 + 5 = 0\)"),
  ["C"],
  p(r"\(\alpha = \sin 36^\circ = x\) (say)",
    r"\(\therefore x = \frac{\sqrt{10 - 2\sqrt{5}}}{4}\)",
    r"\(\Rightarrow 16x^2 = 10 - 2\sqrt{5}\)",
    r"\(\Rightarrow (8x^2 - 5)^2 = 5\)",
    r"\(\Rightarrow 16x^4 - 80x^2 + 20 = 0\)",
    r"\(\therefore 4x^4 - 20x^2 + 5 = 0\)"),
  note="The working is garbled (it should read \\((16x^2 - 10)^2 = 20\\), giving \\(16x^4 - 20x^2 + 5 = 0\\)); the printed answer, option (3), is correct.")

q(80, "Sets",
  p(r"Which of the following statement is a tautology ?"),
  opts(r"\(((\sim q) \wedge p) \wedge q\)", r"\(((\sim q) \wedge p) \wedge (p \wedge (\sim p))\)",
       r"\(((\sim q) \wedge p) \vee (p \vee (\sim p))\)", r"\((p \wedge q) \wedge (\sim (p \wedge q))\)"),
  ["C"],
  p(r"\(\because ((\sim q) \wedge p) \vee (p \vee (\sim p))\)",
    r"\(= (\sim q \wedge p) \vee t\) &nbsp;&nbsp; (t is tautology)",
    r"\(\equiv t\)",
    r"\(\therefore\) option (3) is correct."))

at(34)

q(81, "Relations and Functions",
  p(r"Let \(S = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 10\}\). Define \(f : S \to S\) as",
    r"\(f(n) = \begin{cases} 2n & \text{, if } n = 1, 2, 3, 4, 5 \\ 2n - 11 & \text{, if } n = 6, 7, 8, 9, 10 \end{cases}\)",
    r"Let \(g : S \to S\) be a function such that",
    r"\(f \circ g(n) = \begin{cases} n + 1 & \text{, if } n \text{ is odd} \\ n - 1 & \text{, if } n \text{ is even} \end{cases}\),",
    r"Then \(g(10)(g(1) + g(2) + g(3) + g(4) + g(5))\) is equal to ________."),
  [],
  {"value": 190, "tolerance": 0},
  p(r"\(\because f(n) = \begin{cases} 2n & \text{, if } n = 1, 2, 3, 4, 5 \\ 2n - 11 & \text{, if } n = 6, 7, 8, 9, 10 \end{cases}\)",
    r"\(\therefore f(1) = 2, f(2) = 4, \ldots, f(5) = 10\)",
    r"and \(f(6) = 1, f(7) = 3, f(8) = 5, \ldots, f(10) = 9\)",
    r"Now, \(f(g(n)) = \begin{cases} n + 1 & \text{, if } n \text{ is odd} \\ n - 1 & \text{, if } n \text{ is even} \end{cases}\)",
    r"\(\therefore f(g(10)) = 9 \Rightarrow g(10) = 10\)",
    r"\(f(g(1)) = 2 \Rightarrow g(1) = 1\)",
    r"\(f(g(2)) = 1 \Rightarrow g(2) = 6\)",
    r"\(f(g(3)) = 4 \Rightarrow g(3) = 2\)",
    r"\(f(g(4)) = 3 \Rightarrow g(4) = 7\)",
    r"\(f(g(5)) = 6 \Rightarrow g(5) = 3\)",
    r"\(\therefore g(10)\,(g(1) + g(2) + g(3) + g(4) + g(5)) = 190\)"))

q(82, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta\) be the roots of the equation \(x^2 - 4\lambda x + 5 = 0\) and \(\alpha, \gamma\) be the roots of the equation \(x^2 - (3\sqrt{2} + 2\sqrt{3})x + 7 + 3\lambda\sqrt{3} = 0\), \(\lambda \gt 0\). If \(\beta + \gamma = 3\sqrt{2}\), then \((\alpha + 2\beta + \gamma)^2\) is equal to _______."),
  [],
  {"value": 98, "tolerance": 0},
  p(r"\(\because \alpha, \beta\) are roots of \(x^2 - 4\lambda x + 5 = 0\)",
    r"\(\therefore \alpha + \beta = 4\lambda\) and \(\alpha\beta = 5\)",
    r"Also, \(\alpha, \gamma\) are roots of",
    r"\(x^2 - (3\sqrt{2} + 2\sqrt{3})x + 7 + 3\sqrt{3}\lambda = 0, \lambda \gt 0\)",
    r"\(\therefore \alpha + \gamma = 3\sqrt{2} + 2\sqrt{3}\), \(\alpha\gamma = 7 + 3\sqrt{3}\lambda\)",
    r"\(\because \alpha\) is common root",
    r"\(\therefore \alpha^2 - 4\lambda\alpha + 5 = 0\) &nbsp;&nbsp; ...(i)",
    r"and \(\alpha^2 - (3\sqrt{2} + 2\sqrt{3})\alpha + 7 + 3\sqrt{3}\lambda = 0\) &nbsp;&nbsp; ...(ii)",
    r"From (i) – (ii); we get \(\alpha = \frac{2 + 3\sqrt{3}\lambda}{3\sqrt{2} + 2\sqrt{3} - 4\lambda}\)",
    r"\(\because \beta + \gamma = 3\sqrt{2}\)",
    r"\(\therefore 4\lambda + 3\sqrt{2} + 2\sqrt{3} - 2\alpha = 3\sqrt{2}\)",
    r"\(\Rightarrow 3\sqrt{2} = 4\lambda + 3\sqrt{2} + 2\sqrt{3} - \frac{4 + 6\sqrt{3}\lambda}{3\sqrt{2} + 2\sqrt{3} - 4\lambda}\)",
    r"\(\Rightarrow 8\lambda^2 + 3(\sqrt{3} - 2\sqrt{2})\lambda - 4 - 3\sqrt{6} = 0\)",
    r"\(\therefore \lambda = \frac{6\sqrt{2} - 3\sqrt{3} \pm \sqrt{9(11 - 4\sqrt{6}) + 32(4 + 3\sqrt{6})}}{16}\)",
    r"\(\therefore \lambda = \sqrt{2}\)",
    r"\(\therefore (\alpha + 2\beta + \gamma)^2 = (\alpha + \beta + \beta + \gamma)^2\)",
    r"\(= (4\sqrt{2} + 3\sqrt{2})^2\)",
    r"\(= (7\sqrt{2})^2\)",
    r"\(= 98\)"))

at(35)

q(83, "Permutations and Combinations",
  p(r"Let A be a matrix of order \(2 \times 2\), whose entries are from the set \(\{0, 1, 2, 3, 4, 5\}\). If the sum of all the entries of A is a prime number p, \(2 \lt p \lt 8\), then the number of such matrices A is ___________."),
  [],
  {"value": 180, "tolerance": 0},
  p(r"\(\because\) Sum of all entries of matrix A must be prime p such that \(2 \lt p \lt 8\) then sum of entries may be 3, 5 or 7.",
    r"If sum is 3 then possible entries are (0, 0, 0, 3), (0, 0, 1, 2) or (0, 1, 1, 1).",
    r"\(\therefore\) Total number of matrices \(= 4 + 4 + 12 = 20\)",
    "If sum of 5 then possible entries are",
    r"(0, 0, 0, 5), (0, 0, 1, 4), (0, 0, 2, 3), (0, 1, 1, 3), (0, 1, 2, 2) and (1, 1, 1, 2).",
    r"\(\therefore\) Total number of matrices \(= 4 + 12 + 12 + 12 + 12 + 4 = 56\)",
    "If sum is 7 then possible entries are",
    r"(0, 0, 2, 5), (0, 0, 3, 4), (0, 1, 1, 5), (0, 3, 3, 1), (0, 2, 2, 3), (1, 1, 1, 4), (1, 2, 2, 2), (1, 1, 2, 3) and (0, 1, 2, 4).",
    "Total number of matrices with sum 7 = 104",
    r"\(\therefore\) Total number of required matrices",
    r"\(= 20 + 56 + 104\)",
    r"\(= 180\)"),
  key="Verified on review (printed key: 180)",
  note="The source prints the set as {0, 1, 3, 4, 5}, but its working uses the entry 2 throughout and the key 180 counts matrices with entries from {0, 1, 2, 3, 4, 5}, so the set has been restored to {0, 1, 2, 3, 4, 5}. A direct count gives 20 + 56 + 104 = 180 (with the set as printed it would be 76).")

q(84, "Binomial Theorem",
  p(r"If the sum of the coefficients of all the positive powers of x, in the Binomial expansion of \(\left(x^n + \frac{2}{x^5}\right)^7\) is 939, then the sum of all the possible integral values of n is ___________."),
  [],
  {"value": 57, "tolerance": 0},
  p(r"\(\left(x^n + \frac{2}{x^5}\right)^7 = \displaystyle\sum_{r=0}^{7} {}^7C_r (x^n)^{7-r} \cdot \left(\frac{2}{x^5}\right)^r\)",
    r"\(= \displaystyle\sum_{r=0}^{7} {}^7C_r\, 2^r\, x^{7n - nr - 5r}\)",
    r"\(\therefore {}^7C_0 \cdot 2^0 + {}^7C_1 \cdot 2^1 + {}^7C_2 \cdot 2^2 + {}^7C_3 \cdot 2^3 + {}^7C_4 \cdot 2^4 = 939\)",
    r"\(\therefore r = 4\)",
    r"\(\because 7n - nr - 5r = 0\)",
    r"and \(r = 4\) then \(n \gt \frac{20}{3}\)",
    r"and r should not be 5",
    r"\(\therefore n \lt \frac{25}{2}\)",
    r"\(\therefore\) Possible values of n are 7, 8, 9, 10, 11, 12",
    r"\(\therefore\) Sum of integral value of \(n = 57\)"))

at(36)

q(85, "Limits and Derivatives",
  p(r"Let [t] denote the greatest integer \(\leq t\) and \(\{t\}\) denote the fractional part of t. The integral value of \(\alpha\) for which the left hand limit of the function",
    r"\(f(x) = [1 + x] + \frac{\alpha^{2[x] + \{x\}} + [x] - 1}{2[x] + \{x\}}\) at \(x = 0\) is equal to \(\alpha - \frac{4}{3}\), is __________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(f(x) = [1 + x] + \frac{\alpha^{2[x] + \{x\}} + [x] - 1}{2[x] + \{x\}}\)",
    r"\(\lim_{x \to 0^-} f(x) = \alpha - \frac{4}{3}\)",
    r"\(\Rightarrow \lim_{x \to 0^-} 1 + [x] + \frac{\alpha^{x + [x]} + [x] - 1}{x + [x]} = \alpha - \frac{4}{3}\)",
    r"\(\Rightarrow \lim_{h \to 0^-} 1 - 1 + \frac{\alpha^{-h-1} - 1 - 1}{-h - 1} = \alpha - \frac{4}{3}\)",
    r"\(\therefore \frac{\alpha^{-1} - 2}{-1} = \alpha - \frac{4}{3}\)",
    r"\(\Rightarrow 3\alpha^2 - 10\alpha + 3 = 0\)",
    r"\(\therefore \alpha = 3\) or \(\frac{1}{3}\)",
    r"\(\because \alpha\) in integer, hence \(\alpha = 3\)"))

q(86, "Continuity and Differentiability",
  p(r"If \(y(x) = (x^x)^x\), \(x \gt 0\), then \(\frac{d^2x}{dy^2} + 20\) at \(x = 1\) is equal to ________."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(\because y(x) = (x^x)^x\)",
    r"\(\therefore y = x^{x^2}\)",
    r"\(\therefore \frac{dy}{dx} = x^2 \cdot x^{x^2 - 1} + x^{x^2}\ln x \cdot 2x\)",
    r"\(\therefore \frac{dx}{dy} = \frac{1}{x^{x^2 + 1}(1 + 2\ln x)}\) &nbsp;&nbsp; ...(i)",
    r"Now, \(\frac{d^2x}{dy^2} = \frac{d}{dx}\left(\left(x^{x^2 + 1}(1 + 2\ln x)\right)^{-1}\right)\cdot\frac{dx}{dy}\)",
    r"\(= \frac{-x\left(x^{x^2 + 1}(1 + 2\ln x)\right)^{-2} \cdot x^{x^2}(1 + 2\ln x)(x^2 + 2x^2\ln x + 3)}{x^{x^2}(1 + 2\ln x)}\)",
    r"\(= \frac{-x^{x^2}(1 + 2\sin x)(x^2 + 3 + 2x^2\ln x)}{\left(x^{x^2}(1 + 2\ln x)\right)^3}\)",
    r"\(\frac{d^2x}{dy^2}(\text{at } x = 1) = -4\)",
    r"\(\therefore \frac{d^2x}{dy^2}(\text{at } x = 1) + 20 = 16\)"),
  note="The working has typos (for example \\(\\sin x\\) for \\(\\ln x\\) in one line, and the intermediate derivative is not simplified correctly). At \\(x = 1\\) the printed value \\(-4\\) is correct: \\(dx/dy = 1/(x^{x^2+1}(1+2\\ln x))\\) gives \\(d^2x/dy^2 = -4\\).")

at(37)

q(87, "Application of Integrals",
  p(r"If the area of the region \(\left\{(x, y) : x^{2/3} + y^{2/3} \leq 1,\ x + y \geq 0,\ y \geq 0\right\}\) is A, then \(\frac{256A}{\pi}\) is equal to _______."),
  [],
  {"value": 36, "tolerance": 0},
  p(img(87, 37, (185, 250, 680, 660), "the astroid x to the power 2/3 plus y to the power 2/3 equals 1 with the line x + y = 0; the region above the x-axis and to the right of the line x + y = 0, inside the astroid, is hatched; the line meets the astroid at x = -(1/2)^(3/2) in the second quadrant"),
    r"\(\therefore\) Area of shaded region",
    r"\(= \displaystyle\int_{-\left(\frac{1}{2}\right)^{3/2}}^{0} \left(\left(1 - x^{2/3}\right)^{3/2} + x\right)dx + \int_0^1 \left(1 - x^{2/3}\right)^{3/2}dx\)",
    r"\(= \displaystyle\int_{-\left(\frac{1}{2}\right)^{3/2}}^{0} \left(1 - x^{\frac{2}{3}}\right)^{3/2}dx + \int_{-\left(\frac{1}{2}\right)^{3/2}}^{0} x\,dx\)",
    r"Let \(x = \sin^3\theta\)",
    r"\(\therefore dx = 3\sin^2\theta\cos\theta\,d\theta\)",
    r"\(= \displaystyle\int_{-\frac{\pi}{4}}^{\frac{\pi}{2}} 3\sin^2\theta\cos^4\theta\,d\theta + \left(0 - \frac{1}{16}\right)\)",
    r"\(= \frac{9\pi}{64} + \frac{1}{16} - \frac{1}{16} = \frac{36\pi}{256} = A\)",
    r"\(\therefore \frac{256A}{\pi} = 36\)"),
  note="Printed working is partly inconsistent (the second integral is written over \\((-(1/2)^{3/2}, 0)\\) after the first integral is extended to the full range, and the limits of the \\(\\theta\\) integral are not shown to match); the final value 36 is correct (area \\(A = \\frac{9\\pi}{64}\\)).")

q(88, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \((1 - x^2)dy = \left(xy + (x^3 + 2)\sqrt{1 - x^2}\right)dx\), \(-1 \lt x \lt 1\), and \(y(0) = 0\). If \(\displaystyle\int_{-1/2}^{1/2} \sqrt{1 - x^2}\,y(x)\,dx = k\), then \(k^{-1}\) is equal to ______."),
  [],
  {"value": 320, "tolerance": 0},
  p(r"\((1 - x^2)dy = \left(xy + (x^3 + 2)\sqrt{1 - x^2}\right)dx\)",
    r"\(\therefore \frac{dy}{dx} - \frac{x}{1 - x^2}y = \frac{x^3 + 3}{\sqrt{1 - x^2}}\)",
    r"\(\therefore\) I.F. \(= e^{\int -\frac{x}{1 - x^2}dx} = \sqrt{1 - x^2}\)",
    "Solution is",
    r"\(y\sqrt{1 - x^2} = \displaystyle\int (x^3 + 3)dx\)",
    r"\(y\sqrt{1 - x^2} = \frac{x^4}{4} + 3x + c\)",
    r"\(\because y(0) = 0 \Rightarrow c = 0\)",
    r"\(\therefore y(x) = \frac{x^4 + 12x}{4\sqrt{1 - x^2}}\)",
    r"\(\therefore \displaystyle\int_{-1/2}^{1/2} \sqrt{1 - x^2}\,y(x)\,dx = \int_{-1/2}^{1/2} \left(\frac{x^4 + 12x}{4}\right)dx\)",
    r"\(= \displaystyle\int_0^{1/2} \frac{x^4}{2}\,dx\)",
    r"\(\therefore k = \frac{1}{320}\)",
    r"\(\therefore k^{-1} = 320\)"),
  note="The printed working writes \\(y(x) = \\frac{x^4 + 12x}{x\\sqrt{1 - x^2}}\\) (a stray \\(x\\) in place of 4 in the denominator); the next line correctly uses 4.")

at(38)

q(89, "Straight Lines",
  p(r"Let a circle C of radius 5 lie below the x-axis. The line \(L_1 : 4x + 3y + 2 = 0\) passes through the centre P of the circle C and intersects the line \(L_2 : 3x - 4y - 11 = 0\) at Q. The line \(L_2\) touches C at the point Q. Then the distance of P from the line \(5x - 12y + 51 = 0\) is _____."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"\(L_1 : 4x + 3y + 2 = 0\)",
    r"\(L_2 : 3x - 4y - 11 = 0\)",
    img(89, 38, (185, 985, 545, 1280), "a circle of radius 5 with centre P; the line L1 passes through P and meets the line L2 at Q on the circle at right angles, so L2 touches the circle at Q"),
    r"Since circle C touches the line \(L_2\) at Q, intersection point Q of \(L_1\) and \(L_2\), is \((1, -2)\)",
    r"\(\because\) P lies of \(L_1\)",
    r"\(\therefore P\left(x, -\frac{1}{3}(2 + 4x)\right)\)",
    r"Now, \(PQ = 5 \Rightarrow (x - 1)^2 + \left(\frac{4x + 2}{3} - 2\right)^2 = 25\)",
    r"\(\Rightarrow (x - 1)^2\left[1 + \frac{16}{9}\right] = 25\)",
    r"\(\Rightarrow (x - 1)^2 = 9\)",
    r"\(\Rightarrow x = 4, -2\)",
    r"\(\because\) Circle lies below the x-axis",
    r"\(\therefore y = -6\)",
    "P(4, \u20136)",
    r"Now distance of P from \(5x - 12y + 51 = 0\)",
    r"\(= \left|\frac{20 + 72 + 51}{13}\right| = \frac{143}{13} = 11\)"))

at(39)

q(90, "Probability",
  p(r"Let \(S = \{E_1, E_2, \ldots\ldots, E_8\}\) be a sample space of a random experiment such that \(P(E_n) = \frac{n}{36}\) for every \(n = 1, 2, \ldots\ldots, 8\). Then the number of elements in the set \(\{A \subseteq S : P(A) \geq \tfrac{4}{5}\}\) is ___________."),
  [],
  {"value": 19, "tolerance": 0},
  p(r"Here \(P(E_n) = \frac{n}{36}\) for \(n = 1, 2, 3, \ldots\ldots, 8\)",
    r"Here \(P(A)\)",
    r"\(= \frac{\text{Any possible sum of } (1, 2, 3, \ldots\ldots, 8)\,(= a \text{ say})}{36}\)",
    r"\(\because \frac{a}{36} \geq \frac{4}{5}\)",
    r"\(\therefore a \geq 29\)",
    r"If one of the number from \(\{1, 2, \ldots, 8\}\) is left then total \(a \geq 29\) by 3 ways.",
    "Similarly by leaving terms more 2 or 3 we get 16 more combinations.",
    r"\(\therefore\) Total number of different set A possible is \(16 + 3 = 19\)"))

paper.save()
