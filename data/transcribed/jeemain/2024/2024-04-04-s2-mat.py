"""4 Apr 2024 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-04-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(20)

q(61, "Continuity and Differentiability",
  p(r"If the function \(f(x) = \begin{cases} \dfrac{72^x - 9^x - 8^x + 1}{\sqrt{2} - \sqrt{1 + \cos x}}, & x \ne 0 \\ a \log_e 2 \log_e 3, & x = 0 \end{cases}\) is continuous at \(x = 0\), then the value of \(a^2\) is equal to"),
  opts("968", "1152", "746", "1250"),
  ["B"],
  p(r"\(\lim_{x \to 0} f(x) = a \ln 2 \ln 3\)",
    r"\(\lim_{x \to 0} \dfrac{72^x - 9^x - 8^x + 1}{\sqrt{2} - \sqrt{1 + \cos x}} = \lim_{x \to 0} \dfrac{(8^x - 1)(9^x - 1)}{\sqrt{2} - \sqrt{1 + \cos x}}\)",
    r"\(\lim_{x \to 0} \left(\dfrac{8^x - 1}{x}\right)\left(\dfrac{9^x - 1}{x}\right)\left(\dfrac{x^2}{1 - \cos x}\right)\left(\sqrt{2} + \sqrt{1 + \cos x}\right)\)",
    r"\(\therefore \ln 8 \times \ln 9 \times 2 \times 2\sqrt{2} = 24\sqrt{2}\, \ln 2 \ln 3\)",
    r"\(\therefore a = 24\sqrt{2}\), \(a^2 = 576 \times 2 = 1152\)"))

at(21)

q(62, "Vector Algebra",
  p(r"If \(\lambda \gt 0\), let \(\theta\) be the angle between the vectors \(\vec{a} = \hat{i} + \lambda\hat{j} - 3\hat{k}\) and \(\vec{b} = 3\hat{i} - \hat{j} + 2\hat{k}\). If the vectors \(\vec{a} + \vec{b}\) and \(\vec{a} - \vec{b}\) are mutually perpendicular, then the value of \((14\cos\theta)^2\) is equal to"),
  opts("25", "20", "50", "40"),
  ["A"],
  p(r"\((\vec{a} + \vec{b}) \cdot (\vec{a} - \vec{b}) = 0,\ \lambda \gt 0\)",
    r"\(|\vec{a}|^2 - |\vec{b}|^2 = 0 \Rightarrow 1 + \lambda^2 + 9 = 9 + 1 + 4\)",
    r"\(\therefore \lambda = 2\), \(\cos\theta = \dfrac{\vec{a} \cdot \vec{b}}{|\vec{a}| \cdot |\vec{b}|} = \dfrac{3 - \lambda - 6}{\sqrt{14} \cdot \sqrt{14}}\)",
    r"\(14\cos\theta = 3 - 8 = -5\)",
    r"\(\therefore (14\cos\theta)^2 = 25\)"))

q(63, "Conic Sections",
  p(r"Let C be a circle with radius \(\sqrt{10}\) units and centre at the origin. Let the line \(x + y = 2\) intersects the circle C at the points P and Q. Let MN be a chord of C of length 2 unit and slope \(-1\). Then, a distance (in units) between the chord PQ and the chord MN is"),
  opts(r"\(2 - \sqrt{3}\)", r"\(3 - \sqrt{2}\)", r"\(\sqrt{2} - 1\)", r"\(\sqrt{2} + 1\)"),
  ["B"],
  p(img(63, 21, (195, 810, 495, 1100), "Circle of radius root 10 centred at the origin O; a chord MN with midpoint A, OA perpendicular to MN, and ON joined as a radius"),
    r"\(C : x^2 + y^2 = 10\)",
    r"\(AN = \dfrac{MN}{2} = 1\)",
    r"\(\therefore\) In \(\triangle OAN\): \((ON)^2 = (OA)^2 + (AN)^2\)",
    r"\(10 = (OA)^2 + 1 \Rightarrow OA = 3\)",
    r"Perpendicular distance of centre from PQ \(= \dfrac{|0 + 0 - 2|}{\sqrt{2}} = \sqrt{2}\)",
    r"Perpendicular distance between MN and PQ \(= OA + \sqrt{2}\) or \(|OA - \sqrt{2}|\)",
    r"\(= 3 + \sqrt{2}\) or \(3 - \sqrt{2}\)"))

q(64, "Relations and Functions",
  p(r"Let a relation R on \(N \times N\) be defined as :",
    r"\((x_1, y_1)\,R\,(x_2, y_2)\) if and only if \(x_1 \le x_2\) or \(y_1 \le y_2\)",
    "Consider the two statements :",
    "(I) R is reflexive but not symmetric.",
    "(II) R is transitive.",
    "Then which one of the following is true ?"),
  opts("Only (II) is correct.", "Only (I) is correct.", "Both (I) and (II) are correct.", "Neither (I) nor (II) is correct."),
  ["B"],
  p(r"All \(((x_1, y_1), (x_1, y_1))\) are in R where \(x_1, y_1 \in N\) \(\therefore\) R is reflexive",
    r"\(((1,1), (2,3)) \in R\) but \(((2,3), (1,1)) \notin R\)",
    r"\(\therefore\) R is not symmetric",
    r"\(((2,4), (3,3)) \in R\) and \(((3,3), (1,3)) \in R\) but \(((2,4), (1,3)) \notin R\)",
    r"\(\therefore\) R is not transitive"))

at(22)

q(65, "Sequences and Series",
  p(r"Let three real numbers a, b, c be in arithmetic progression and \(a + 1, b, c + 3\) be in geometric progression. If \(a \gt 10\) and the arithmetic mean of a, b and c is 8, then the cube of the geometric mean of a, b and c is"),
  opts("120", "312", "316", "128"),
  ["A"],
  p(r"\(2b = a + c,\ b^2 = (a + 1)(c + 3)\)",
    r"\(\dfrac{a + b + c}{3} = 8 \rightarrow b = 8,\ a + c = 16\)",
    r"\(64 = (a + 1)(19 - a) = 19 + 18a - a^2\)",
    r"\(a^2 - 18a - 45 = 0 \rightarrow (a - 15)(a + 3) = 0,\ (a \gt 10)\)",
    r"\(a = 15,\ c = 1,\ b = 8\)",
    r"\(\left((abc)^{1/3}\right)^3 = abc = 120\)"))

q(66, "Matrices",
  p(r"Let \(A = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}\) and \(B = I + \operatorname{adj}(A) + (\operatorname{adj} A)^2 + \ldots + (\operatorname{adj} A)^{10}\). Then, the sum of all the elements of the matrix B is :"),
  opts(r"\(-110\)", "22", r"\(-88\)", r"\(-124\)"),
  ["C"],
  p(r"\(\operatorname{Adj}(A) = \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix}\)",
    r"\((\operatorname{Adj} A)^2 = \begin{bmatrix} 1 & -4 \\ 0 & 1 \end{bmatrix}\)",
    r"\((\operatorname{Adj} A)^{10} = \begin{bmatrix} 1 & -20 \\ 0 & 1 \end{bmatrix}\)",
    r"\(B = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} + \begin{bmatrix} 1 & -2 \\ 0 & 1 \end{bmatrix} + \begin{bmatrix} 1 & -4 \\ 0 & 1 \end{bmatrix} + \ldots + \begin{bmatrix} 1 & -20 \\ 0 & 1 \end{bmatrix}\)",
    r"\(B = \begin{bmatrix} 11 & -110 \\ 0 & 11 \end{bmatrix} \Rightarrow\) sum of elements of \(B = -88\)"))

q(67, "Sequences and Series",
  p(r"The value of \(\dfrac{1 \times 2^2 + 2 \times 3^2 + \ldots + 100 \times (101)^2}{1^2 \times 2 + 2^2 \times 3 + \ldots + 100^2 \times 101}\) is"),
  opts(r"\(\dfrac{306}{305}\)", r"\(\dfrac{305}{301}\)", r"\(\dfrac{32}{31}\)", r"\(\dfrac{31}{30}\)"),
  ["B"],
  p(r"\(\dfrac{1 \times 2^2 + 2 \times 3^2 + \ldots + 100 \times (101)^2}{1^2 \times 2 + 2^2 \times 3 + \ldots + 100^2 \times 101} = \dfrac{\sum_{r=1}^{100} r(r+1)^2}{\sum_{r=1}^{100} r^2(r+1)}\)",
    r"\(\dfrac{\sum_{r=1}^{100} (r^3 + 2r^2 + r)}{\sum_{r=1}^{100} (r^3 + r^2)} = \dfrac{\left(\dfrac{n(n+1)}{2}\right)^2 + \dfrac{2\, n(n+1)(2n+1)}{6} + \dfrac{n(n+1)}{2}}{\left(\dfrac{n(n+1)}{2}\right)^2 + \dfrac{n(n+1)(2n+1)}{6}}\)",
    r"\(= \dfrac{\dfrac{n(n+1)}{2}\left[\dfrac{n(n+1)}{2} + \dfrac{2}{3}(2n+1) + 1\right]}{\dfrac{n(n+1)}{2}\left[\dfrac{n(n+1)}{2} + \dfrac{(2n+1)}{3}\right]}\); Put \(n = 100\)",
    r"\(= \dfrac{\dfrac{(100)(101)}{2} + \dfrac{2}{3}(201) + 1}{\dfrac{100 \times 101}{2} + \dfrac{201}{3}} = \dfrac{5185}{5117} = \dfrac{305}{301}\)"))

at(23)

q(68, "Limits and Derivatives",
  p(r"Let \(f(x) = \displaystyle\int_0^x (t + \sin(1 - e^t))\,dt,\ x \in \mathbf{R}\). Then \(\lim_{x \to 0} \dfrac{f(x)}{x^3}\) is equal to"),
  opts(r"\(\dfrac{1}{6}\)", r"\(-\dfrac{1}{6}\)", r"\(-\dfrac{2}{3}\)", r"\(\dfrac{2}{3}\)"),
  ["B"],
  p(r"\(\lim_{x \to 0} \dfrac{f(x)}{x^3}\)",
    "Using L Hopital Rule.",
    r"\(\lim_{x \to 0} \dfrac{f'(x)}{3x^2} = \lim_{x \to 0} \dfrac{x + \sin(1 - e^x)}{3x^2}\) (Again L Hopital)",
    r"\(\lim_{x \to 0} \dfrac{1 + \cos(1 - e^x)(-e^x)}{6x}\)",
    "Using L.H. Rule",
    r"\(= \lim_{x \to 0} \dfrac{-[\sin(1 - e^x)(-e^x) \cdot e^x + \cos(1 - e^x) \cdot e^x]}{6} = -\dfrac{1}{6}\)"))

at(23)

q(69, "Application of Integrals",
  p(r"The area (in sq. units) of the region described by \(\{(x, y) : y^2 \le 2x, \text{ and } y \ge 4x - 1\}\) is"),
  opts(r"\(\dfrac{11}{32}\)", r"\(\dfrac{8}{9}\)", r"\(\dfrac{11}{12}\)", r"\(\dfrac{9}{32}\)"),
  ["D"],
  p(img(69, 24, (190, 110, 440, 350), "Parabola y squared = 2x opening to the right with the line y = 4x - 1 cutting it at P (top, y = 1) and Q; the region between the parabola and the line, between y = -1/2 and y = 1, is shaded"),
    r"Shaded area \(= \displaystyle\int_{-1/2}^{1} (x_{\text{Right}} - x_{\text{Left}})\,dy\)",
    r"\(y^2 = 2x\) and \(y = 4x - 1\): solve, \(y = 1,\ y = -\dfrac{1}{2}\)",
    r"Shaded area \(= \displaystyle\int_{-1/2}^{1} \left(\dfrac{y + 1}{4} - \dfrac{y^2}{2}\right) dy\)",
    r"\(\left[\dfrac{1}{4}\left(\dfrac{y^2}{2} + y\right) - \dfrac{y^3}{6}\right]_{-1/2}^{1} = \dfrac{9}{32}\)"))

at(24)

q(70, "Complex Numbers and Quadratic Equations",
  p(r"The area (in sq. units) of the region \(S = \{z \in \mathbf{C} : |z - 1| \le 2;\ (z + \bar{z}) + i(z - \bar{z}) \le 2,\ \operatorname{Im}(z) \ge 0\}\) is"),
  opts(r"\(\dfrac{7\pi}{3}\)", r"\(\dfrac{3\pi}{2}\)", r"\(\dfrac{17\pi}{8}\)", r"\(\dfrac{7\pi}{4}\)"),
  ["B"],
  p(r"Put \(z = x + iy\)",
    r"\(|z - 1| \le 2 \Rightarrow (x - 1)^2 + y^2 \le 4\) ...(1)",
    r"\((z + \bar{z}) + i(z - \bar{z}) \le 2 \Rightarrow 2x + i(2iy) \le 2\)",
    r"\(\Rightarrow x - y \le 1\) ...(2)",
    r"\(\operatorname{Im}(z) \ge 0 \Rightarrow y \ge 0\) ...(3)",
    img(70, 24, (195, 1075, 490, 1290), "Circle centred at (1, 0) with radius 2 cutting the x-axis at (-3, 0) and (5, 0); the line x - y = 1 passes through (1, 0) at angle pi/4 to the x-axis; the part of the upper half of the circle above the line is shaded"),
    "Required area = Area of semi-circle – area of sector A",
    r"\(\dfrac{1}{2}\pi(2)^2 - \dfrac{\pi}{2} = \dfrac{3\pi}{2}\)"))

at(25)

q(71, "Integrals",
  p(r"If the value of the integral \(\displaystyle\int_{-1}^{1} \dfrac{\cos\alpha x}{1 + 3^x}\,dx\) is \(\dfrac{2}{\pi}\). Then, a value of \(\alpha\) is"),
  opts(r"\(\dfrac{\pi}{6}\)", r"\(\dfrac{\pi}{2}\)", r"\(\dfrac{\pi}{3}\)", r"\(\dfrac{\pi}{4}\)"),
  ["B"],
  p(r"Let \(I = \displaystyle\int_{-1}^{+1} \dfrac{\cos\alpha x}{1 + 3^x}\,dx\) ...(i)",
    r"\(I = \displaystyle\int_{-1}^{+1} \dfrac{\cos\alpha x}{1 + 3^{-x}}\,dx\) (using \(\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx\)) ...(ii)",
    "Add (i) and (ii)",
    r"\(2I = \displaystyle\int_{-1}^{+1} \cos(\alpha x)\,dx = 2\int_0^1 \cos(\alpha x)\,dx\)",
    r"\(I = \dfrac{\sin\alpha}{\alpha} = \dfrac{2}{\pi}\) (given)",
    r"\(\therefore \alpha = \dfrac{\pi}{2}\)"))

q(72, "Application of Derivatives",
  p(r"Let \(f(x) = 3\sqrt{x - 2} + \sqrt{4 - x}\) be a real valued function. If \(\alpha\) and \(\beta\) are respectively the minimum and the maximum values of f, then \(\alpha^2 + 2\beta^2\) is equal to"),
  opts("44", "42", "24", "38"),
  ["B"],
  p(r"\(f(x) = 3\sqrt{x - 2} + \sqrt{4 - x}\)",
    r"\(x - 2 \ge 0\) & \(4 - x \ge 0\)",
    r"\(\therefore x \in [2, 4]\)",
    r"Let \(x = 2\sin^2\theta + 4\cos^2\theta\)",
    r"\(\therefore f(x) = 3\sqrt{2}\,|\cos\theta| + \sqrt{2}\,|\sin\theta|\)",
    r"\(\therefore \sqrt{2} \le 3\sqrt{2}\,|\cos\theta| + \sqrt{2}\,|\sin\theta| \le \sqrt{9 \times 2 + 2}\)",
    r"\(\sqrt{2} \le 3\sqrt{2}\,|\cos\theta| + \sqrt{2}\,|\sin\theta| \le \sqrt{20}\)",
    r"\(\therefore \alpha = \sqrt{2}\), \(\beta = \sqrt{20}\)",
    r"\(\alpha^2 + 2\beta^2 = 2 + 40 = 42\)"))

q(73, "Binomial Theorem",
  p(r"If the coefficients of \(x^4\), \(x^5\) and \(x^6\) in the expansion of \((1 + x)^n\) are in the arithmetic progression, then the maximum value of n is :"),
  opts("14", "21", "28", "7"),
  ["A"],
  p(r"Coeff. of \(x^4 = {}^nC_4\)",
    r"Coeff. of \(x^5 = {}^nC_5\)",
    r"Coeff. of \(x^6 = {}^nC_6\)",
    r"\({}^nC_4, {}^nC_5, {}^nC_6\) .... AP",
    r"\(2 \cdot {}^nC_5 = {}^nC_4 + {}^nC_6\)",
    r"\(2 = \dfrac{{}^nC_4}{{}^nC_5} + \dfrac{{}^nC_6}{{}^nC_5}\)  \(\left\{\dfrac{{}^nC_r}{{}^nC_{r-1}} = \dfrac{n - r + 1}{r}\right\}\)",
    r"\(2 = \dfrac{5}{n - 4} + \dfrac{n - 5}{6}\)",
    r"\(12(n - 4) = 30 + n^2 - 9n + 20\)",
    r"\(n^2 - 21n + 98 = 0\)",
    r"\((n - 14)(n - 7) = 0\)",
    r"\(n_{\max} = 14\), \(n_{\min} = 7\)"))

at(26)

q(74, "Conic Sections",
  p(r"Consider a hyperbola H having centre at the origin and foci on the x-axis. Let \(C_1\) be the circle touching the hyperbola H and having the centre at the origin. Let \(C_2\) be the circle touching the hyperbola H at its vertex and having the centre at one of its foci. If areas (in sq. units) of \(C_1\) and \(C_2\) are \(36\pi\) and \(4\pi\), respectively, then the length (in units) of latus rectum of H is"),
  opts(r"\(\dfrac{28}{3}\)", r"\(\dfrac{14}{3}\)", r"\(\dfrac{10}{3}\)", r"\(\dfrac{11}{3}\)"),
  ["A"],
  p(r"Let \(H : \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1\)  \((b^2 = a^2(e^2 - 1))\)",
    r"\(\therefore\) eq\(^n\) of \(C_1 = x^2 + y^2 = a^2\)",
    r"Ar. \(= 36\pi\)",
    r"\(\pi a^2 = 36\pi\)",
    r"\(a = 6\)",
    r"Now radius of \(C_2\) can be \(a(e - 1)\) or \(a(e + 1)\)",
    r"for \(r = a(e - 1)\): Ar. \(= 4\pi\), \(\pi a^2(e - 1)^2 = 4\pi\), \(36\pi(e - 1)^2 = 4\pi\), \(e - 1 = \dfrac{1}{3}\), \(e = \dfrac{4}{3}\)",
    r"for \(r = a(e + 1)\): Ar. \(= 4\pi\), \(\pi r^2 = 4\pi\), \(a^2(e + 1)^2 = 4\), \(36(e + 1)^2 = 4\), \(e + 1 = \dfrac{1}{3}\), \(e = -\dfrac{2}{3}\) Not possible",
    r"\(\therefore b^2 = 36\left(\dfrac{16}{9} - 1\right) = 28\)",
    r"\(\therefore LR = \dfrac{2b^2}{a} = \dfrac{2 \times 28}{6} = \dfrac{28}{3}\)"))

q(75, "Probability",
  p(r"If the mean of the following probability distribution of a random variable X;",
    r"""<table><tr><td>X</td><td>0</td><td>2</td><td>4</td><td>6</td><td>8</td></tr><tr><td>P(X)</td><td>\(a\)</td><td>\(2a\)</td><td>\(a + b\)</td><td>\(2b\)</td><td>\(3b\)</td></tr></table>""",
    r"is \(\dfrac{46}{9}\), then the variance of the distribution is"),
  opts(r"\(\dfrac{581}{81}\)", r"\(\dfrac{566}{81}\)", r"\(\dfrac{173}{27}\)", r"\(\dfrac{151}{27}\)"),
  ["B"],
  p(r"\(\sum P_i = 1\)",
    r"\(a + 2a + a + b + 2b + 3b = 1\)",
    r"\(4a + 6b = 1\) ....(I)",
    r"\(E(x) = \text{mean} = \dfrac{46}{9}\)",
    r"\(\sum P_i X_i = \dfrac{46}{9} \Rightarrow 4a + 4a + 4b + 12b + 24b = \dfrac{46}{9}\)",
    r"\(8a + 40b = \dfrac{46}{9}\)",
    r"\(4a + 20b = \dfrac{23}{9}\) ....(II)",
    "Subtract (I) from (II) we get",
    r"\(b = \dfrac{1}{9}\) & \(a = \dfrac{1}{12}\)",
    r"Variance \(= E(x_i^2) - E(x_i)^2\)",
    r"\(E(x_i^2) = 0^2 \times a + 2^2 \times 2a + 4^2(a + b) + 6^2(2b) + 8^2(3b) = 24a + 280b\)",
    r"Put \(a = \dfrac{1}{12}\), \(b = \dfrac{1}{9}\)",
    r"\(E(x_i^2) = 2 + \dfrac{280}{9} = \dfrac{298}{9}\)",
    r"\(\therefore \sigma^2 = E(x_i^2) - E(x_i)^2\)",
    r"\(= \dfrac{298}{9} - \left(\dfrac{46}{9}\right)^2\)",
    r"\(\sigma^2 = \dfrac{298}{9} - \dfrac{2116}{81} = \dfrac{566}{81}\)"))

at(27)

q(76, "Conic Sections",
  p(r"Let PQ be a chord of the parabola \(y^2 = 12x\) and the midpoint of PQ be at \((4, 1)\). Then, which of the following point lies on the line passing through the points P and Q ?"),
  opts(r"\((3, -3)\)", r"\(\left(\dfrac{3}{2}, -16\right)\)", r"\((2, -9)\)", r"\(\left(\dfrac{1}{2}, -20\right)\)"),
  ["D"],
  p(img(76, 27, (190, 1050, 380, 1225), "Parabola opening to the right with vertex at the origin and a chord PQ whose midpoint is the point (4, 1); P is above and Q below the x-axis"),
    r"\(T = S_1\)",
    r"\(y - 6(x + 4) = 1 - 48\)",
    r"\(6x - y = 23\)",
    r"Option-4 \(\left(\dfrac{1}{2}, -20\right)\) will satisfy"))

at(28)

q(77, "Inverse Trigonometric Functions",
  p(r"Given the inverse trigonometric function assumes principal values only. Let x, y be any two real numbers in \([-1, 1]\) such that \(\cos^{-1}x - \sin^{-1}y = \alpha,\ \dfrac{-\pi}{2} \le \alpha \le \pi\). Then, the minimum value of \(x^2 + y^2 + 2xy\sin\alpha\) is"),
  opts(r"\(-1\)", "0", r"\(\dfrac{-1}{2}\)", r"\(\dfrac{1}{2}\)"),
  ["B"],
  p(r"\(\cos^{-1}x - \left(\dfrac{\pi}{2} - \cos^{-1}y\right) = \alpha\)",
    r"\(\cos^{-1}x + \cos^{-1}y = \dfrac{\pi}{2} + \alpha\)",
    r"\(\alpha \in \left[-\dfrac{\pi}{2}, \pi\right],\ \dfrac{\pi}{2} + \alpha \in \left[0, \dfrac{3\pi}{2}\right]\)",
    r"\(\cos^{-1}\left(xy - \sqrt{1 - x^2}\sqrt{1 - y^2}\right) = \dfrac{\pi}{2} + \alpha\)",
    r"\(xy - \sqrt{1 - x^2}\sqrt{1 - y^2} = -\sin\alpha\)",
    r"\((xy + \sin\alpha)^2 = (1 - x^2)(1 - y^2)\)",
    r"\(x^2y^2 + 2xy\sin\alpha + \sin^2\alpha = 1 - x^2 - y^2 + x^2y^2\)",
    r"\(x^2 + y^2 + 2xy\sin\alpha = 1 - \sin^2\alpha\)",
    r"\(x^2 + y^2 + 2xy\sin\alpha = \cos^2\alpha\)",
    r"Min. value of \(\cos^2\alpha = 0\)",
    r"At \(\alpha = \dfrac{\pi}{2}\)",
    "Option (2) is correct"))

q(78, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \((x^2 + 4)^2\,dy + (2x^3y + 8xy - 2)\,dx = 0\). If \(y(0) = 0\), then \(y(2)\) is equal to"),
  opts(r"\(\dfrac{\pi}{8}\)", r"\(\dfrac{\pi}{16}\)", r"\(2\pi\)", r"\(\dfrac{\pi}{32}\)"),
  ["D"],
  p(r"\(\dfrac{dy}{dx} + y\left(\dfrac{2x^3 + 8x}{(x^2 + 4)^2}\right) = \dfrac{2}{(x^2 + 4)^2}\)",
    r"\(\dfrac{dy}{dx} + y\left(\dfrac{2x}{x^2 + 4}\right) = \dfrac{2}{(x^2 + 4)^2}\)",
    r"\(IF = e^{\int \frac{2x}{x^2 + 4}dx}\)",
    r"\(IF = x^2 + 4\)",
    r"\(y \times (x^2 + 4) = \displaystyle\int \dfrac{2}{(x^2 + 4)^2} \times (x^2 + 4)\,dx\)",
    r"\(y(x^2 + 4) = 2\displaystyle\int \dfrac{dx}{x^2 + 2^2}\)",
    r"\(y(x^2 + 4) = \dfrac{2}{2}\tan^{-1}\left(\dfrac{x}{2}\right) + c\)",
    r"\(0 = 0 + c \Rightarrow c = 0\)",
    r"\(y(x^2 + 4) = \tan^{-1}\left(\dfrac{x}{2}\right)\)",
    r"\(y\) at \(x = 2\)",
    r"\(y(4 + 4) = \tan^{-1}(1)\)",
    r"\(y(2) = \dfrac{\pi}{32}\)",
    "Option (4) is correct"))

at(29)

q(79, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + \hat{j} + \hat{k}\), \(\vec{b} = 2\hat{i} + 4\hat{j} - 5\hat{k}\) and \(\vec{c} = x\hat{i} + 2\hat{j} + 3\hat{k}\), \(x \in \mathbf{R}\). If \(\vec{d}\) is the unit vector in the direction of \(\vec{b} + \vec{c}\) such that \(\vec{a} \cdot \vec{d} = 1\), then \((\vec{a} \times \vec{b}) \cdot \vec{c}\) is equal to"),
  opts("9", "6", "3", "11"),
  ["D"],
  p(r"\(\vec{d} = \lambda(\vec{b} + \vec{c})\)",
    r"\(\vec{a} \cdot \vec{d} = \lambda(\vec{b} \cdot \vec{a} + \vec{c} \cdot \vec{a})\)",
    r"\(1 = \lambda(1 + x + 5)\)",
    r"\(1 = \lambda(x + 6)\) ....(1)",
    r"\(|\vec{d}| = 1\),  \(\dfrac{1}{\lambda} = x + 6\)",
    r"\(|\lambda(\vec{b} + \vec{c})| = 1\)",
    r"\(|\lambda((x + 2)\hat{i} + 6\hat{j} - 2\hat{k})| = 1\)",
    r"\(\lambda^2((x + 2)^2 + 6^2 + 2^2) = 1\)",
    r"\(x^2 + 4x + 4 + 36 + 4 = (x + 6)^2\)",
    r"\(x^2 + 4x + 44 = x^2 + 12x + 36\)",
    r"\(8x = 8,\ x = 1\)",
    r"\((\vec{a} \times \vec{b}) \cdot \vec{c} = \begin{vmatrix} 1 & 1 & 1 \\ 2 & 4 & -5 \\ x & 2 & 3 \end{vmatrix} = \begin{vmatrix} 0 & 0 & 1 \\ -2 & 9 & -5 \\ x - 2 & -1 & 3 \end{vmatrix} = 2 - 9(x - 2)\)",
    r"\(= 20 - 9x\)",
    r"at \(x = 1\): \(20 - 9 = 11\)",
    "Option 4 is correct"))

q(80, "Three Dimensional Geometry",
  p(r"Let P the point of intersection of the lines \(\dfrac{x - 2}{1} = \dfrac{y - 4}{5} = \dfrac{z - 2}{1}\) and \(\dfrac{x - 3}{2} = \dfrac{y - 2}{3} = \dfrac{z - 3}{2}\). Then, the shortest distance of P from the line \(4x = 2y = z\) is"),
  opts(r"\(\dfrac{5\sqrt{14}}{7}\)", r"\(\dfrac{\sqrt{14}}{7}\)", r"\(\dfrac{3\sqrt{14}}{7}\)", r"\(\dfrac{6\sqrt{14}}{7}\)"),
  ["C"],
  p(img(80, 30, (190, 135, 445, 265), "Two lines L1 and L2 intersecting at P, and a third line L3 with point Q on it; PQ is drawn perpendicular to L3"),
    r"\(L_1 \equiv \dfrac{x - 2}{1} = \dfrac{y - 4}{5} = \dfrac{z - 2}{1} = \lambda\)",
    r"\(P(\lambda + 2, 5\lambda + 4, \lambda + 2)\)",
    r"\(L_2 \equiv \dfrac{x - 3}{2} = \dfrac{y - 2}{3} = \dfrac{z - 3}{2}\)",
    r"\(P(2\mu + 3, 3\mu + 2, 2\mu + 3)\)",
    r"\(\lambda + 2 = 2\mu + 3\),  \(3\mu + 2 = 5\lambda + 4\)",
    r"\(\lambda = 2\mu + 1\),  \(3\mu = 5\lambda + 2\)",
    r"\(3\mu = 5(2\mu + 1) + 2\)",
    r"\(3\mu = 10\mu + 7\)",
    r"\(\mu = -1\)  \(\lambda = -1\)",
    "Both satisfies (P)",
    r"\(P(1, -1, 1)\)",
    r"\(L_3 \equiv \dfrac{x}{1/4} = \dfrac{y}{1/2} = \dfrac{z}{1}\)",
    r"\(L_3 = \dfrac{x}{1} = \dfrac{y}{2} = \dfrac{z}{4} = k\)",
    r"Coordinates of \(Q(k, 2k, 4k)\)",
    r"DR's of \(PQ = \langle k - 1, 2k + 1, 4k - 1 \rangle\)",
    r"\(PQ \perp\) to \(L_3\)",
    r"\((k - 1) + 2(2k + 1) + 4(4k - 1) = 0\)",
    r"\(k - 1 + 4k + 2 + 16k - 4 = 0\)",
    r"\(k = \dfrac{1}{7}\)",
    r"\(Q\left(\dfrac{1}{7}, \dfrac{2}{7}, \dfrac{4}{7}\right)\)",
    r"\(PQ = \sqrt{\left(1 - \dfrac{1}{7}\right)^2 + \left(-1 - \dfrac{2}{7}\right)^2 + \left(1 - \dfrac{4}{7}\right)^2}\)",
    r"\(= \sqrt{\dfrac{36}{49} + \dfrac{81}{49} + \dfrac{9}{49}} = \dfrac{\sqrt{126}}{7}\)",
    r"\(PQ = \dfrac{3\sqrt{14}}{7}\)",
    "Option-3 will satisfy"))

at(30)

q(81, "Trigonometric Functions",
  p(r"Let \(S = \{\sin^2 2\theta : (\sin^4\theta + \cos^4\theta)x^2 + (\sin 2\theta)x + (\sin^6\theta + \cos^6\theta) = 0 \text{ has real roots}\}\). If \(\alpha\) and \(\beta\) be the smallest and largest elements of the set S, respectively, then \(3\left((\alpha - 2)^2 + (\beta - 1)^2\right)\) equals....."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(D \equiv (\sin 2\theta)^2 - 4\left(1 - \dfrac{\sin^2 2\theta}{2}\right)\left(1 - \dfrac{3}{4}\sin^2 2\theta\right)\)",
    r"\(= (\sin 2\theta)^2 - 4\left(1 - \dfrac{5}{4}\sin^2 2\theta + \dfrac{3}{8}\sin^4 2\theta\right)\)",
    r"\(D = -\dfrac{3}{2}\sin^4 2\theta + 6\sin^2 2\theta - 4 \ge 0\)",
    r"\(3\sin^4 2\theta - 12\sin^2 2\theta + 8 \le 0\)",
    r"\(\sin^2 2\theta = \dfrac{12 \pm \sqrt{12^2 - 12 \cdot 8}}{6} = \dfrac{12 \pm 4\sqrt{3}}{6} = \dfrac{6 \pm 2\sqrt{3}}{3}\)",
    r"\(\sin^2 2\theta = 2 \pm \dfrac{2}{\sqrt{3}}\), but \(\sin^2 2\theta \in [0, 1]\)",
    r"\(\therefore \alpha = 2 - \dfrac{2}{\sqrt{3}},\ \beta = 1 \rightarrow (\alpha - 2)^2 = \dfrac{4}{3},\ (\beta - 1)^2 = 0\)",
    r"\(3(\alpha - 2)^2 + (\beta - 1)^2 = 4\)"))

at(31)

q(82, "Integrals",
  p(r"If \(\displaystyle\int \operatorname{cosec}^5 x\,dx = \alpha\cot x \operatorname{cosec} x\left(\operatorname{cosec}^2 x + \dfrac{3}{2}\right) + \beta\log_e\left|\tan\dfrac{x}{2}\right| + C\) where \(\alpha, \beta \in \mathbf{R}\) and C is constant of integration, then the value of \(8(\alpha + \beta)\) equals ....."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\displaystyle\int \operatorname{cosec}^3 x \cdot \operatorname{cosec}^2 x\,dx = I\)",
    "By applying integration by parts",
    r"\(I = -\cot x \operatorname{cosec}^3 x + \displaystyle\int \cot x(-3\operatorname{cosec}^2 x \cot x \operatorname{cosec} x)\,dx\)",
    r"\(I = -\cot x \operatorname{cosec}^3 x - 3\displaystyle\int \operatorname{cosec}^3 x(\operatorname{cosec}^2 x - 1)\,dx\)",
    r"\(I = -\cot x \operatorname{cosec}^3 x - 3I + 3\displaystyle\int \operatorname{cosec}^3 x\,dx\)",
    "Let",
    r"\(I_1 = \displaystyle\int \operatorname{cosec}^3 x\,dx = -\operatorname{cosec} x \cot x - \displaystyle\int \cot^2 x \operatorname{cosec} x\,dx\)",
    r"\(I_1 = -\operatorname{cosec} x \cot x - \displaystyle\int (\operatorname{cosec}^2 x - 1)\operatorname{cosec} x\,dx\)",
    r"\(2I_1 = -\operatorname{cosec} x \cot x + \ln\left|\tan\dfrac{x}{2}\right|\)",
    r"\(I_1 = -\dfrac{1}{2}\operatorname{cosec} x \cot x + \dfrac{1}{2}\ln\left|\tan\dfrac{x}{2}\right|\)",
    r"\(4I = -\cot x \operatorname{cosec}^3 x - \dfrac{3}{2}\operatorname{cosec} x \cot x + \dfrac{3}{2}\ln\left|\tan\dfrac{x}{2}\right| + 4c\)",
    r"\(I = -\dfrac{1}{4}\operatorname{cosec} x \cot x\left(\operatorname{cosec}^2 x + \dfrac{3}{2}\right) + \dfrac{3}{8}\ln\left|\tan\dfrac{x}{2}\right| + c\)",
    r"\(\therefore \alpha = \dfrac{-1}{4},\ \beta = \dfrac{3}{8} \rightarrow 8(\alpha + \beta) = 1\)"))

at(32)

q(83, "Application of Derivatives",
  p(r"Let \(f : \mathbf{R} \to \mathbf{R}\) be a thrice differentiable function such that \(f(0) = 0\), \(f(1) = 1\), \(f(2) = -1\), \(f(3) = 2\) and \(f(4) = -2\). Then, the minimum number of zeros of \((3f'f'' + ff''')(x)\) is ....."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\((3f'f'' + ff''')(x) = ((ff'' + (f')^2)(x))'\)",
    r"\((ff'' + (f')^2)(x) = ((ff')(x))'\)",
    r"\(\therefore (3f'f'' + ff''')(x) = (f(x) \cdot f'(x))''\)",
    img(83, 32, (190, 275, 495, 465), "Sketch of a curve through the origin and the points of f at x = 1, 2, 3, 4: rising to a peak near x = 1, dipping below the axis near x = 2, rising to a peak near x = 3, then falling below the axis at x = 4"),
    r"min. roots of \(f(x) \to 4\)",
    r"\(\therefore\) min. roots of \(f'(x) \to 3\)",
    r"\(\therefore\) min. roots of \((f(x) \cdot f'(x)) \to 7\)",
    r"\(\therefore\) min. roots of \((f(x) \cdot f'(x))'' \to 5\)"))

q(84, "Relations and Functions",
  p(r"Consider the function \(f : \mathbf{R} \to \mathbf{R}\) defined by \(f(x) = \dfrac{2x}{\sqrt{1 + 9x^2}}\). If the composition of f, \((\underbrace{f \circ f \circ f \circ \ldots \circ f}_{10\text{ times}})(x) = \dfrac{2^{10}x}{\sqrt{1 + 9\alpha x^2}}\), then the value of \(\sqrt{3\alpha + 1}\) is equal to ....."),
  [],
  {"value": 1024, "tolerance": 0},
  p(r"\(f(f(x)) = \dfrac{2f(x)}{\sqrt{1 + 9f^2(x)}} = \dfrac{4x}{\sqrt{1 + 9x^2 + 9 \cdot 2^2 x^2}}\)",
    r"\(f(f(f(x))) = \dfrac{2^3 x / \sqrt{1 + 9x^2}}{\sqrt{1 + 9(1 + 2^2)\dfrac{2^2x^2}{1 + 9x^2}}} = \dfrac{2^3 x}{\sqrt{1 + 9x^2(1 + 2^2 + 2^4)}}\)",
    r"\(\therefore\) By observation",
    r"\(\alpha = 1 + 2^2 + 2^4 + \ldots + 2^{18} = 1\left(\dfrac{(2^2)^{10} - 1}{2^2 - 1}\right) = \dfrac{2^{20} - 1}{3}\)",
    r"\(3\alpha + 1 = 2^{20} \rightarrow \sqrt{3\alpha + 1} = 2^{10} = 1024\)"))

q(85, "Matrices",
  p(r"Let A be a \(2 \times 2\) symmetric matrix such that \(A\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 7 \end{bmatrix}\) and the determinant of A be 1. If \(A^{-1} = \alpha A + \beta I\), where I is an identity matrix of order \(2 \times 2\), then \(\alpha + \beta\) equals ....."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Let \(A = \begin{bmatrix} a & b \\ b & d \end{bmatrix}\)",
    r"\(\begin{bmatrix} a & b \\ b & d \end{bmatrix}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 3 \\ 7 \end{bmatrix}\),  \(ad - b^2 = 1\)",
    r"\(a + b = 3,\ b + d = 7,\ (3 - b)(7 - b) - b^2 = 1\)",
    r"\(21 - 10b = 1 \rightarrow b = 2,\ a = 1,\ d = 5\)",
    r"\(A = \begin{bmatrix} 1 & 2 \\ 2 & 5 \end{bmatrix},\ A^{-1} = \begin{bmatrix} 5 & -2 \\ -2 & 1 \end{bmatrix}\)",
    r"\(A^{-1} = \alpha A + \beta I\)",
    r"\(\begin{bmatrix} 5 & -2 \\ -2 & 1 \end{bmatrix} = \begin{bmatrix} \alpha + \beta & 2\alpha \\ 2\alpha & 5\alpha + \beta \end{bmatrix}\)",
    r"\(\alpha = -1,\ \beta = 6 \rightarrow \alpha + \beta = 5\)"))

at(33)

q(86, "Permutations and Combinations",
  p(r"There are 4 men and 5 women in Group A, and 5 men and 4 women in Group B. If 4 persons are selected from each group, then the number of ways of selecting 4 men and 4 women is ....."),
  [],
  {"value": 5626, "tolerance": 0},
  p("From Group A, From Group B, Ways of selection:",
    r"4M, 4W: \({}^4C_4\,{}^4C_4 = 1\)",
    r"3M 1W, 1M 3W: \({}^4C_3\,{}^5C_1\,{}^5C_1\,{}^4C_3 = 400\)",
    r"2M 2W, 2M 2W: \({}^4C_2\,{}^5C_2\,{}^5C_2\,{}^4C_2 = 3600\)",
    r"1M 3W, 3M 1W: \({}^4C_1\,{}^5C_3\,{}^5C_3\,{}^4C_1 = 1600\)",
    r"4W, 4M: \({}^5C_4\,{}^5C_4 = 25\)",
    "Total = 5626"))

q(87, "Probability",
  p(r"In a tournament, a team plays 10 matches with probabilities of winning and losing each match as \(\dfrac{1}{3}\) and \(\dfrac{2}{3}\) respectively. Let x be the number of matches that the team wins, and y be the number of matches that team loses. If the probability \(P(|x - y| \le 2)\) is p, then \(3^9 p\) equals......"),
  [],
  {"value": 8288, "tolerance": 0},
  p(r"\(P(W) = \dfrac{1}{3}\)   \(P(L) = \dfrac{2}{3}\)",
    "x = number of matches that team wins",
    "y = number of matches that team loses",
    r"\(|x - y| \le 2\) and \(x + y = 10\)",
    r"\(|x - y| = 0, 1, 2\)   \(x, y \in N\)",
    r"Case-I : \(|x - y| = 0 \Rightarrow x = y\)",
    r"\(\because x + y = 10 \Rightarrow x = 5 = y\)",
    r"\(P(|x - y| = 0) = {}^{10}C_5\left(\dfrac{1}{3}\right)^5\left(\dfrac{2}{3}\right)^5\)",
    r"Case-II : \(|x - y| = 1 \Rightarrow x - y = \pm 1\)",
    r"\(x = y + 1\): \(\because x + y = 10\), \(2y = 9\), not possible",
    r"\(x = y - 1\): \(\because x + y = 10\), \(2y = 11\), not possible",
    r"Case-III : \(|x - y| = 2 \Rightarrow x - y = \pm 2\)",
    r"\(x - y = 2\): \(\because x + y = 10\), \(x = 6, y = 4\)",
    r"\(x - y = -2\): \(\because x + y = 10\), \(x = 4, y = 6\)",
    r"\(P(|x - y| = 2) = {}^{10}C_6\left(\dfrac{1}{3}\right)^6\left(\dfrac{2}{3}\right)^4 + {}^{10}C_4\left(\dfrac{1}{3}\right)^4\left(\dfrac{2}{3}\right)^6\)",
    r"\(p = {}^{10}C_5\dfrac{2^5}{3^{10}} + {}^{10}C_6\dfrac{2^4}{3^{10}} + {}^{10}C_4\dfrac{2^6}{3^{10}}\)",
    r"\(3^9 p = \dfrac{1}{3}\left({}^{10}C_5\,2^5 + {}^{10}C_6\,2^4 + {}^{10}C_4\,2^6\right)\)",
    r"\(= 8288\)"))

at(34)

q(88, "Straight Lines",
  p(r"Consider a triangle ABC having the vertices \(A(1, 2)\), \(B(\alpha, \beta)\) and \(C(\gamma, \delta)\) and angles \(\angle ABC = \dfrac{\pi}{6}\) and \(\angle BAC = \dfrac{2\pi}{3}\). If the points B and C lie on the line \(y = x + 4\), then \(\alpha^2 + \gamma^2\) is equal to ....."),
  [],
  {"value": 14, "tolerance": 0},
  p(img(88, 34, (185, 605, 525, 760), "Triangle ABC with A(1, 2) and B(alpha, beta) on a horizontal base and C(gamma, delta) above A; angle at A is 2 pi/3, angles at B and C are pi/6, and the side BC lies on the line y = x + 4 with slope 1"),
    r"Equation of line passes through point \(A(1, 2)\) which makes angle \(\dfrac{\pi}{6}\) from \(y = x + 4\) is",
    r"\(y - 2 = \dfrac{1 \pm \tan\frac{\pi}{6}}{1 \mp \tan\frac{\pi}{6}}(x - 1)\)",
    r"\(y - 2 = \dfrac{\sqrt{3} \pm 1}{\sqrt{3} \mp 1}(x - 1)\)",
    r"\(\oplus\): \(y - 2 = (2 + \sqrt{3})(x - 1)\); solve with \(y = x + 4\): \(x + 2 = (2 + \sqrt{3})x - 2 - \sqrt{3}\), \(x = \dfrac{4 + \sqrt{3}}{1 + \sqrt{3}}\)",
    r"\(\ominus\): \(y - 2 = (2 - \sqrt{3})(x - 1)\); solve with \(y = x + 4\): \(x + 2 = (2 - \sqrt{3})x - 2 + \sqrt{3}\), \(x = \dfrac{4 - \sqrt{3}}{1 - \sqrt{3}}\)",
    r"\(\alpha^2 + \gamma^2 = \left(\dfrac{4 + \sqrt{3}}{1 + \sqrt{3}}\right)^2 + \left(\dfrac{4 - \sqrt{3}}{1 - \sqrt{3}}\right)^2\)",
    r"\(\alpha^2 + \gamma^2 = 14\)"))

q(89, "Three Dimensional Geometry",
  p(r"Consider a line L passing through the points \(P(1, 2, 1)\) and \(Q(2, 1, -1)\). If the mirror image of the point \(A(2, 2, 2)\) in the line L is \((\alpha, \beta, \gamma)\), then \(\alpha + \beta + 6\gamma\) is equal to ....."),
  [],
  {"value": 6, "tolerance": 0},
  p(img(89, 35, (185, 165, 500, 375), "Line L through P(1, 2, 1) and Q(2, 1, -1); the segment from A(2, 2, 2) to its mirror image B(alpha, beta, gamma) crosses L at right angles at point C, its midpoint"),
    r"DR's of Line \(L \equiv -1 : 1 : 2\)",
    r"DR's of \(AB \equiv \alpha - 2 : \beta - 2 : \gamma - 2\)",
    r"\(AB \perp L \Rightarrow 2 - \alpha + \beta - 2 + 2\gamma - 4 = 0\)",
    r"\(2\gamma + \beta - \alpha = 4\) ...(1)",
    "Let C is mid-point of AB",
    r"\(C\left(\dfrac{\alpha + 2}{2}, \dfrac{\beta + 2}{2}, \dfrac{\gamma + 2}{2}\right)\)",
    r"DR's of \(PC = \dfrac{\alpha}{2} : \dfrac{\beta - 2}{2} : \dfrac{\gamma}{2}\)",
    r"line \(L \parallel PC \Rightarrow \dfrac{-\alpha}{2} = \dfrac{\beta - 2}{2} = \dfrac{\gamma}{2} = K\) (let)",
    r"\(\alpha = -2K\)",
    r"\(\beta = 2K + 2\)",
    r"\(\gamma = 4K\)",
    r"use in (1) \(\Rightarrow K = \dfrac{1}{6}\)",
    r"value of \(\alpha + \beta + 6\gamma = 24K + 2 = 6\)"))

at(35)

q(90, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \((x + y + 2)^2\,dx = dy\), \(y(0) = -2\). Let the maximum and minimum values of the function \(y = y(x)\) in \(\left[0, \dfrac{\pi}{3}\right]\) be \(\alpha\) and \(\beta\), respectively. If \((3\alpha + \pi)^2 + \beta^2 = \gamma + \delta\sqrt{3}\), \(\gamma, \delta \in \mathbf{Z}\), then \(\gamma + \delta\) equals ....."),
  [],
  {"value": 31, "tolerance": 0},
  p(r"\(\dfrac{dy}{dx} = (x + y + 2)^2\) ...(1),  \(y(0) = -2\)",
    r"Let \(x + y + 2 = v\)",
    r"\(1 + \dfrac{dy}{dx} = \dfrac{dv}{dx}\)",
    r"from (1): \(\dfrac{dv}{dx} = 1 + v^2\)",
    r"\(\displaystyle\int \dfrac{dv}{1 + v^2} = \int dx\)",
    r"\(\tan^{-1}(v) = x + C\)",
    r"\(\tan^{-1}(x + y + 2) = x + C\)",
    r"at \(x = 0,\ y = -2 \Rightarrow C = 0\)",
    r"\(\Rightarrow \tan^{-1}(x + y + 2) = x\)",
    r"\(y = \tan x - x - 2\)",
    r"\(f(x) = \tan x - x - 2,\ x \in \left[0, \dfrac{\pi}{3}\right]\)",
    r"\(f'(x) = \sec^2 x - 1 \gt 0 \Rightarrow f(x)\uparrow\)",
    r"\(f_{\min} = f(0) = -2 = \beta\)",
    r"\(f_{\max} = f\left(\dfrac{\pi}{3}\right) = \sqrt{3} - \dfrac{\pi}{3} - 2 = \alpha\)",
    r"now \((3\alpha + \pi)^2 + \beta^2 = \gamma + \delta\sqrt{3}\)",
    r"\(\Rightarrow (3\alpha + \pi)^2 + \beta^2 = (3\sqrt{3} - 6)^2 + 4\)",
    r"\(\gamma + \delta\sqrt{3} = 67 - 36\sqrt{3}\)",
    r"\(\Rightarrow \gamma = 67\) and \(\delta = -36 \Rightarrow \gamma + \delta = 31\)"))

paper.save()
