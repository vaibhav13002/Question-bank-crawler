"""21 Jan 2026 Shift 2, Maths (Q1-Q25), from Career Point's whole-paper PDF (Maths on pages 1-15)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-21-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"The positive integer n, for which the solutions of the equation \(x(x + 2) + (x + 2)(x + 4) + \ldots + (x + 2n - 2)(x + 2n) = \frac{8n}{3}\) are two consecutive even integers, is :-"),
  opts("3", "6", "12", "9"),
  ["A"],
  p(r"\(x(x + 2) + (x + 2)(x + 4) + \ldots + (x + 2n - 2)(x + 2n) = \frac{8n}{3}\)",
    r"\(\Rightarrow \sum_{r=1}^{n}(x + 2r - 2)(x + 2r) = \frac{8n}{3}\)",
    r"\(nx^2 + 2x\sum_{r=1}^{n}(2r - 1) + 4\sum_{r=1}^{n}r(r - 1) = \frac{8n}{3}\)",
    r"\(nx^2 + 2x \cdot n^2 + \frac{4n\left(n^2 - 1\right)}{3} - \frac{8n}{3} = 0\)",
    r"\(x^2 + 2nx + \frac{4\left(n^2 - 1\right)}{3} - \frac{8}{3} = 0\) (roots \(\alpha, \beta\))",
    r"\(\because |\alpha - \beta| = 2 \Rightarrow \frac{\sqrt{D}}{|a|} = 2 \Rightarrow D = 4\)",
    r"\(\Rightarrow 4n^2 - 4\left(4\frac{\left(n^2 - 1\right)}{3} - \frac{8}{3}\right) = 4\)",
    r"\(\Rightarrow n^2 - \frac{4n^2}{3} = -3\)",
    r"\(\Rightarrow n^2 = 9 \Rightarrow n = 3\)"))

q(2, "Application of Derivatives",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a twice differentiable function such that \(f''(x) > 0\) for all \(x \in \mathbb{R}\) and \(f'(a - 1) = 0\), where a is real number. Let \(g(x) = f\left(\tan^2 x - 2\tan x + a\right)\), \(0 \lt x \lt \frac{\pi}{2}\). Consider the following two statements :",
    r"(I) g is increasing in \(\left(0, \frac{\pi}{4}\right)\)",
    r"(II) g is decreasing in \(\left(\frac{\pi}{4}, \frac{\pi}{2}\right)\)",
    "Then,"),
  opts("Neither (I) nor (II) is True", "Only (II) is True", "Only (I) is True", "Both (I) and (II) are True"),
  ["A"],
  p(r"\(g(x) = f\left((\tan x - 1)^2 + a - 1\right)\)",
    r"\(g'(x) = f'\left((\tan x - 1)^2 + a - 1\right) \cdot 2(\tan x - 1)\sec^2 x\)",
    r"\(\because f'(a - 1) = 0\) and \(f''(x) > 0\)",
    r"\(\therefore f'\left((\tan x - 1)^2 + a - 1\right) > 0\)",
    r"\(g'(x) > 0\) if \((\tan x - 1) > 0\): g is increasing in \(x \in \left(\frac{\pi}{4}, \frac{\pi}{2}\right)\)",
    r"\(g'(x) \lt 0\) if \(\tan x - 1 \lt 0\): g is decreasing in \(x \in \left(0, \frac{\pi}{4}\right)\)"))

at(2)

q(3, "Continuity and Differentiability",
  p(r"Let \(f(x) = x^3 + x^2f'(1) + 2xf''(2) + f'''(3)\), \(x \in \mathbb{R}\). Then the value of \(f'(5)\) is :"),
  opts(r"\(\frac{62}{5}\)", r"\(\frac{657}{5}\)", r"\(\frac{2}{5}\)", r"\(\frac{117}{5}\)"),
  ["D"],
  p(r"\(f'(x) = 3x^2 + 2xf'(1) + 2f''(2)\)",
    r"\(f''(x) = 6x + 2f'(1)\)",
    r"\(f''(2) = 12 + 2f'(1)\)",
    r"\(\therefore f'(x) = 3x^2 + 2xf'(1) + 2(12 + 2f'(1))\)",
    r"\(f'(x) = 3x^2 + 2(x + 2)f'(1) + 24\)",
    r"Putting, \(x = 1\): \(f'(1) = 3 + 6f'(1) + 24\)",
    r"\(-5f'(1) = 27 \Rightarrow f'(1) = \frac{-27}{5}\)",
    r"\(\therefore f''(2) = 12 + 2\left(\frac{-27}{5}\right) = 12 - \frac{54}{5} = \frac{6}{5}\)",
    r"\(\therefore f'(x) = 3x^2 - \frac{54}{5}x + \frac{12}{5}\)",
    r"\(\therefore f'(5) = 75 - 54 + \frac{12}{5} = \frac{117}{5}\)"))

at(3)

q(4, "Conic Sections",
  p(r"If the line \(\alpha x + 4y = \sqrt{7}\), where \(\alpha \in \mathbb{R}\), touches the ellipse \(3x^2 + 4y^2 = 1\) at the point P in the first quadrant, then one of the focal distances of P is :"),
  opts(r"\(\frac{1}{\sqrt{3}} - \frac{1}{2\sqrt{11}}\)", r"\(\frac{1}{\sqrt{3}} + \frac{1}{2\sqrt{5}}\)",
       r"\(\frac{1}{\sqrt{3}} - \frac{1}{2\sqrt{5}}\)", r"\(\frac{1}{\sqrt{3}} + \frac{1}{2\sqrt{7}}\)"),
  ["D"],
  p(r"\(\alpha x + 4y - \sqrt{7} = 0\) touches \(3x^2 + 4y^2 = 1\)",
    r"\(\therefore c^2 = a^2m^2 + b^2\)",
    r"\(\frac{7}{16} = \frac{1}{3} \times \frac{\alpha^2}{16} + \frac{1}{4} \Rightarrow \alpha = 3, -3\)",
    r"Tangent is \(3x + 4y - \sqrt{7} = 0\)",
    r"Let the point of contact is \(P(x_1, y_1)\) \(\therefore\) Tangent is \(3xx_1 + 4yy_1 = 1\)",
    r"\(\therefore \frac{3x_1}{3} = \frac{4y_1}{4} = \frac{1}{\sqrt{7}}\) \(\therefore P\left(\frac{1}{\sqrt{7}}, \frac{1}{\sqrt{7}}\right)\)",
    r"\(e = \sqrt{1 - \frac{3}{4}} = \frac{1}{2}\)",
    img(4, 3, (185, 718, 527, 922), "ellipse with foci S and S', directrices x = ±a/e, P with perpendiculars PM and PM' to the directrices"),
    r"\(PS = e(PM) = e\left(\frac{a}{e} - \frac{1}{\sqrt{7}}\right) = \frac{1}{2}\left(\frac{2}{\sqrt{3}} - \frac{1}{\sqrt{7}}\right) = \frac{1}{\sqrt{3}} - \frac{1}{2\sqrt{7}}\)",
    r"\(PS' = e(PM') = \frac{1}{2}\left(\frac{a}{e} + \frac{1}{\sqrt{7}}\right) = \frac{1}{2}\left(\frac{1}{\sqrt{7}} + \frac{2}{\sqrt{3}}\right) = \frac{1}{\sqrt{3}} + \frac{1}{2\sqrt{7}}\)"))

q(5, "Conic Sections",
  p(r"Let \(y^2 = 12x\) be the parabola with its vertex at O. Let P be a point on the parabola and A be a point on the x -axis such that \(\angle OPA = 90^\circ\). Then the locus of the centroid of such triangles OPA is :"),
  opts(r"\(y^2 - 6x + 4 = 0\)", r"\(y^2 - 9x + 6 = 0\)", r"\(y^2 - 2x + 8 = 0\)", r"\(y^2 - 4x + 8 = 0\)"),
  ["C"],
  p(img(5, 4, (185, 183, 472, 422), "parabola with P(3t^2, 6t), A on the x-axis, right angle at P"),
    r"\(m_{AP} = \frac{-t}{2}\)",
    r"Equation of AP is \(y - 6t = \frac{-t}{2}\left(x - 3t^2\right)\)",
    r"Put \(y = 0 \Rightarrow x = 12 + 3t^2 \Rightarrow A\left(12 + 3t^2, 0\right)\)",
    r"Let centroid of \(\Delta OPA\) be G(h, k)",
    r"\(\Rightarrow 3h = 0 + 3t^2 + 12 + 3t^2\), \(3k = 0 + 6t + 0\)",
    r"\(\Rightarrow t = \frac{k}{2}\), \(h = 2t^2 + 4\)",
    r"\(\Rightarrow h = 2\frac{k^2}{4} + 4\)",
    r"\(\Rightarrow\) Locus of (h, k) is \(y^2 = 2x - 8\)"))

at(4)

q(6, "Conic Sections",
  p(r"Let one end of a focal chord of the parabola \(y^2 = 16x\) be (16, 16). If \(P(\alpha, \beta)\) divides this focal chord internally in the ratio 5 : 2, then the minimum value of \(\alpha + \beta\) is equal to :"),
  opts("22", "7", "5", "16"),
  ["B"],
  p(r"\(y^2 = 16x\)",
    img(6, 4, (185, 1143, 462, 1394), "focal chord AB of the parabola through the focus S, with A(16, 16)"),
    r"\(\because\) parameter of point A is \(t = 2\)",
    r"\(\Rightarrow\) Parameter of point B is \(t = -\frac{1}{2}\)",
    r"\(\Rightarrow\) Coordinates of B is \((1, -4)\)",
    r"<strong>Case 1:</strong> A(16, 16), P divides AB in the ratio 5 : 2: \(\alpha = \frac{5 + 32}{7} = \frac{37}{7}\), \(\beta = \frac{-20 + 32}{7} = \frac{12}{7}\) \(\Rightarrow \alpha + \beta = 7\)",
    r"<strong>Case 2:</strong> A(16, 16), P divides AB in the ratio 2 : 5: \(\alpha = \frac{2 + 80}{7}\), \(\beta = \frac{-8 + 80}{7}\) \(\Rightarrow \alpha + \beta = 22\)",
    r"So minimum value of \(\alpha + \beta = 7\)"),
  note="The source's two number-line sketches of A, P, B are written as the two cases.")

at(5)

q(7, "Three Dimensional Geometry",
  p(r"Let the line L pass through the point (&ndash;3, 5, 2) and make equal angles with the positive coordinate axes. If the distance of L from the point (&ndash;2, r, 1) is \(\sqrt{\frac{14}{3}}\), then the sum of all possible values of r is :"),
  opts("12", "16", "6", "10"),
  ["D"],
  p(r"Equation of line is : \(\frac{x + 3}{1} = \frac{y - 5}{1} = \frac{z - 2}{1} = \lambda\)",
    r"\(\therefore\) General point R on line is \(R(\lambda - 3, \lambda + 5, \lambda + 2)\)",
    img(7, 5, (185, 1168, 472, 1320), "foot R of the perpendicular from P(-2, r, 1) to the line through A(-3, 5, 2) with direction (1, 1, 1)"),
    r"\(\overrightarrow{PR} \equiv (\lambda - 1, \lambda + 5 - r, \lambda + 1)\)",
    r"Now \(\overrightarrow{PR} \cdot \vec{d} = 0\)",
    r"\(\Rightarrow (\lambda - 1)1 + (\lambda + 5 - r)1 + (\lambda + 1)1 = 0\)",
    r"\(\Rightarrow 3\lambda - r + 5 = 0 \Rightarrow \lambda = \frac{r - 5}{3}\)",
    r"\(\therefore R \equiv \left(\frac{r - 5}{3} - 3, \frac{r - 5}{3} + 5, \frac{r - 5}{3} + 2\right) = \left(\frac{r - 14}{3}, \frac{r + 10}{3}, \frac{r + 1}{3}\right)\)",
    r"Now \(PR = \sqrt{\frac{14}{3}} \Rightarrow (PR)^2 = \frac{14}{3}\)",
    r"\(\Rightarrow \left(\frac{r - 14}{3} + 2\right)^2 + \left(\frac{r + 10}{3} - r\right)^2 + \left(\frac{r + 1}{3} - 1\right)^2 = \frac{14}{3}\)",
    r"\(\Rightarrow \frac{(r - 8)^2}{9} + \frac{(10 - 2r)^2}{9} + \frac{(r - 2)^2}{9} = \frac{14}{3}\)",
    r"\(\Rightarrow \left(r^2 - 16r + 64\right) + \left(100 + 4r^2 - 40r\right) + \left(r^2 - 4r + 4\right) = 42\)",
    r"\(\Rightarrow 6r^2 - 60r + 126 = 0 \Rightarrow r^2 - 10r + 21 = 0 \Rightarrow r = 3, 7\)",
    "sum of possible value of r is = 10"))

at(6)

q(8, "Three Dimensional Geometry",
  p(r"Let the line \(L_1\) be parallel to the vector \(-3\hat{i} + 2\hat{j} + 4\hat{k}\) and pass through the point (2, 6, 7) and the line \(L_2\) be parallel to the vector \(2\hat{i} + \hat{j} + 3\hat{k}\) and pass through the point (4, 3, 5). If the line \(L_3\) is parallel to the vector \(-3\hat{i} + 5\hat{j} + 16\hat{k}\) and intersects the lines \(L_1\) and \(L_2\) at the points C and D, respectively, then \(|\overrightarrow{CD}|^2\) is equal to :"),
  opts("171", "290", "312", "89"),
  ["B"],
  p(r"\(L_1 : \frac{x - 2}{-3} = \frac{y - 6}{2} = \frac{z - 7}{4}\)",
    r"Point C on \(L_1 : (-3\lambda_1 + 2, 2\lambda_1 + 6, 4\lambda_1 + 7)\)",
    r"\(L_2 : \frac{x - 4}{2} = \frac{y - 3}{1} = \frac{z - 5}{3}\)",
    r"Point D on \(L_2 : (2\lambda_2 + 4, \lambda_2 + 3, 3\lambda_2 + 5)\)",
    r"Dr's of line \(L_3\) : \(\frac{2\lambda_2 + 3\lambda_1 + 2}{-3} = \frac{\lambda_2 - 2\lambda_1 - 3}{5} = \frac{3\lambda_2 - 4\lambda_1 - 2}{16}\)",
    r"\(\lambda_1 = -3, \lambda_2 = 2\)",
    "C (11, 0, &ndash;5), D (8, 5, 11)",
    r"\(|\overrightarrow{CD}|^2 = 3^2 + 5^2 + 16^2 = 290\)"))

q(9, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha\) and \(\beta\) be the roots of equation \(x^2 + 2ax + (3a + 10) = 0\) such that \(\alpha \lt 1 \lt \beta\). Then the set of all possible values of a is :"),
  opts(r"\(\left(-\infty, \frac{-11}{5}\right) \cup (5, \infty)\)", r"\((-\infty, -2) \cup (5, \infty)\)",
       r"\((-\infty, -3)\)", r"\(\left(-\infty, \frac{-11}{5}\right)\)"),
  ["D"],
  p(r"\(\because \alpha \lt 1 \lt \beta\)",
    r"\(f(1) \lt 0\)",
    r"\(\Rightarrow 1 + 2a + (3a + 10) \lt 0\)",
    r"\(\Rightarrow 5a + 11 \lt 0 \Rightarrow a \lt \frac{-11}{5}\)",
    r"\(\therefore a \in \left(-\infty, \frac{-11}{5}\right)\)"))

at(7)

q(10, "Probability",
  p(r"A random variable X takes values 0, 1, 2, 3 with probabilities \(\frac{2a + 1}{30}, \frac{8a - 1}{30}, \frac{4a + 1}{30}\), b respectively, where \(a, b \in \mathbb{R}\). Let \(\mu\) and \(\sigma\) respectively be the mean and standard deviation of X such that \(\sigma^2 + \mu^2 = 2\). Then \(\frac{a}{b}\) is equal to :"),
  opts("30", "3", "60", "12"),
  ["C"],
  p(r"<table><tr><th>x</th><td>0</td><td>1</td><td>2</td><td>3</td></tr>"
    r"<tr><th>P(x)</th><td>\(\frac{2a + 1}{30}\)</td><td>\(\frac{8a - 1}{30}\)</td><td>\(\frac{4a + 1}{30}\)</td><td>b</td></tr></table>",
    r"\(\sigma^2 = \sum x_i^2p(x_i) - \mu^2\)",
    r"\(\sigma^2 + \mu^2 = \sum x_i^2p(x_i) = 0 + 1\left(\frac{8a - 1}{30}\right) + 4\left(\frac{4a + 1}{30}\right) + 9b\)",
    r"\(\Rightarrow \frac{24a + 270b + 3}{30} = 2\)",
    r"\(24a + 270b = 57 \Rightarrow 8a + 90b = 19\) ....(1)",
    r"Also \(\sum p(i) = 1\): \(\frac{2a + 1}{30} + \frac{8a - 1}{30} + \frac{4a + 1}{30} + b = 1\)",
    r"\(14a + 30b = 29\) ....(2)",
    r"Solving (1) &amp; (2): \(a = 2\), \(b = \frac{1}{30}\), \(\frac{a}{b} = 60\)"))

at(8)

q(11, "Application of Integrals",
  p(r"If the area of the region \(\left\lbrace (x, y) : 1 - 2x \le y \le 4 - x^2,\ x \ge 0, y \ge 0\right\rbrace \) is \(\frac{\alpha}{\beta}\) where \(\alpha, \beta \in \mathbb{N}\), \(\gcd(\alpha, \beta) = 1\), then the value of \((\alpha + \beta)\) is :"),
  opts("73", "85", "91", "67"),
  ["A"],
  p(img(11, 8, (185, 320, 534, 527), "region between the line through (0, 1) and (1/2, 0) and the parabola through (0, 4) and (2, 0), shaded"),
    r"Required area \(= \frac{2}{3} \times 8 - \frac{1}{2} \times \frac{1}{2} \times 1 = \frac{16}{3} - \frac{1}{4} = \frac{61}{12} = \frac{\alpha}{\beta}\)",
    r"\(\Rightarrow \alpha + \beta = 73\)"))

q(12, "Sequences and Series",
  p(r"Let \(a_1, \frac{a_2}{2}, \frac{a_3}{2^2}, \ldots, \frac{a_{10}}{2^9}\) be a G.P. of common ratio \(\frac{1}{\sqrt{2}}\). If \(a_1 + a_2 + \ldots + a_{10} = 62\), then \(a_1\) is equal to :"),
  opts(r"\(2\left(\sqrt{2} - 1\right)\)", r"\(2 - \sqrt{2}\)", r"\(\sqrt{2} - 1\)", r"\(2\left(2 - \sqrt{2}\right)\)"),
  ["A"],
  p(r"\(\frac{a_2}{2a_1} = \frac{a_3}{2a_2} = \frac{a_4}{2a_3} = \ldots = \frac{a_{10}}{2a_9} = \frac{1}{\sqrt{2}}\)",
    r"\(\therefore a_1, a_2, a_3, \ldots, a_{10}\) are in G.P. with common ratio \(\sqrt{2}\).",
    r"\(\sum_{i=1}^{10}a_i = \frac{a_1\left((\sqrt{2})^{10} - 1\right)}{\sqrt{2} - 1} = 62\)",
    r"\(\Rightarrow a_1 = 2\left(\sqrt{2} - 1\right)\)"))

q(13, "Sets",
  p(r"Let \(A = \left\lbrace x : \left|x^2 - 10\right| \le 6\right\rbrace \) and \(B = \lbrace x : |x - 2| > 1\rbrace \). Then"),
  opts(r"\(A \cup B = (-\infty, 1] \cup (2, \infty)\)", r"\(A - B = [2, 3)\)",
       r"\(A \cap B = [-4, -2] \cup [3, 4]\)", r"\(B - A = (-\infty, -4) \cup (-2, 1) \cup (4, \infty)\)"),
  ["D"],
  p(r"\(\left|x^2 - 10\right| \le 6 \Rightarrow -6 \le x^2 - 10 \le 6 \Rightarrow 4 \le x^2 \le 16\)",
    r"\(A = [-4, -2] \cup [2, 4]\)",
    r"\(|x - 2| > 1 \Rightarrow B = (-\infty, 1) \cup (3, \infty)\)",
    r"\(A \cup B = (-\infty, 1) \cup [2, \infty)\)",
    r"\(A \cap B = [-4, -2] \cup (3, 4]\)",
    r"\(A - B = [2, 3]\)",
    r"\(B - A = (-\infty, -4) \cup (-2, 1) \cup (4, \infty)\)"))

at(9)

q(14, "Matrices",
  p(r"For the matrices \(A = \begin{bmatrix} 3 & -4 \\ 1 & -1 \end{bmatrix}\) and \(B = \begin{bmatrix} -29 & 49 \\ -13 & 18 \end{bmatrix}\), if \(\left(A^{15} + B\right)\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}\), then among the following which one is true?"),
  opts(r"\(x = 5, y = 7\)", r"\(x = 18, y = 11\)", r"\(x = 11, y = 2\)", r"\(x = 16, y = 3\)"),
  ["C"],
  p(r"Here \(A^n = \begin{bmatrix} 2n + 1 & -4n \\ n & -2n + 1 \end{bmatrix}\)",
    r"\(\Rightarrow A^{15} = \begin{bmatrix} 31 & -60 \\ 15 & -29 \end{bmatrix}\)",
    r"\(\Rightarrow A^{15} + B = \begin{bmatrix} 2 & -11 \\ 2 & -11 \end{bmatrix}\)",
    r"Now \(\begin{bmatrix} 2 & -11 \\ 2 & -11 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}\)",
    r"\(\Rightarrow 2x - 11y = 0\)"))

q(15, "Vector Algebra",
  p(r"For a triangle ABC, let \(\vec{p} = \overrightarrow{BC}\), \(\vec{q} = \overrightarrow{CA}\) and \(\vec{r} = \overrightarrow{BA}\). If \(|\vec{p}| = 2\sqrt{3}\), \(|\vec{q}| = 2\) and \(\cos\theta = \frac{1}{\sqrt{3}}\), where \(\theta\) is the angle between \(\vec{p}\) and \(\vec{q}\), then \(\left|\vec{p} \times (\vec{q} - 3\vec{r})\right|^2 + 3|\vec{r}|^2\) is equal to:"),
  opts("340", "220", "410", "200"),
  ["D"],
  p(img(15, 10, (185, 108, 432, 277), "triangle ABC with p along BC, q along CA, r along BA, angle pi - theta at C"),
    r"\(\vec{p} + \vec{q} = \vec{r}\)",
    r"\(\cos(\pi - \theta) = \frac{|\vec{p}|^2 + |\vec{q}|^2 - |\vec{r}|^2}{2|\vec{p}||\vec{q}|}\)",
    r"\(\frac{-1}{\sqrt{3}} = \frac{12 + 4 - |\vec{r}|^2}{2 \cdot 2\sqrt{3} \cdot 2}\)",
    r"\(|\vec{r}|^2 = 24\)",
    r"\(\therefore \left|\vec{p} \times (\vec{q} - 3\vec{r})\right|^2 + 3|\vec{r}|^2 = \left|\vec{p} \times (\vec{q} - 3\vec{p} - 3\vec{q})\right|^2 + 72\)",
    r"\(= \left|\vec{p} \times (-3\vec{p} - 2\vec{q})\right|^2 + 72 = \left|-2\vec{p} \times \vec{q}\right|^2 + 72\)",
    r"\(= 4|\vec{p}|^2|\vec{q}|^2 \times \sin^2\theta + 72 = 4 \cdot 12 \cdot 4 \cdot \frac{2}{3} + 72 = 200\)"))

at(10)

q(16, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\sec x\frac{dy}{dx} - 2y = 2 + 3\sin x\), \(x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\), \(y(0) = -\frac{7}{4}\). Then \(y\left(\frac{\pi}{6}\right)\) is equal to:"),
  opts(r"\(-\frac{5}{2}\)", r"\(-\frac{5}{4}\)", r"\(-3\sqrt{3} - 7\)", r"\(-3\sqrt{2} - 7\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} - 2y\cos x = 2\cos x + 3\sin x \cdot \cos x\)",
    r"I.F. \(= e^{-2\sin x}\)",
    r"\(e^{-2\sin x} \cdot y = \int e^{-2\sin x}(3\sin x\cos x + 2\cos x)dx\)",
    r"\(y \cdot e^{-2\sin x} = e^{-2\sin x}\left(-\frac{3}{2}\sin x - \frac{7}{4}\right) + C\)",
    r"\(\Rightarrow y = -\frac{3}{2}\sin x - \frac{7}{4} + Ce^{2\sin x}\)",
    r"\(\because y(0) = -\frac{7}{4} \Rightarrow C = 0\)",
    r"\(y\left(\frac{\pi}{6}\right) = \frac{-3}{2} \cdot \frac{1}{2} - \frac{7}{4} = \frac{-5}{2}\)"))

at(11)

q(17, "Relations and Functions",
  p(r"Let \(A = \lbrace 2, 3, 5, 7, 9\rbrace \). Let R be the relation on A defined by x R y if and only if \(2x \le 3y\). Let \(\ell\) be the number of elements in R, and m be the minimum number of elements required to be added in R to make it a symmetric relation. Then \(\ell + m\) is equal to:"),
  opts("23", "25", "21", "27"),
  ["B"],
  p(r"\(A = \lbrace 2, 3, 5, 7, 9\rbrace \), \(y \ge \frac{2x}{3}\)",
    r"x = 2, y = 2, 3, 5, 7, 9; x = 3, y = 2, 3, 5, 7, 9; x = 5, y = 5, 7, 9; x = 7, y = 5, 7, 9; x = 9, y = 7, 9 \(\rightarrow \ell = 18\)",
    "to make it symmetric elements to be added are {(5, 2), (7, 2), (9, 2), (5, 3), (7, 3), (9, 3), (9, 5)}",
    r"\(m = 7\)",
    r"\(\therefore \ell + m = 25\)"))

q(18, "Determinants",
  p("If the system of equations",
    r"\(3x + y + 4z = 3\)", r"\(2x + \alpha y - z = -3\)", r"\(x + 2y + z = 4\)",
    r"has no solution, then the value of \(\alpha\) is equal to:"),
  opts("19", "4", "13", "23"),
  ["A"],
  p(r"for no solution \(\Delta = 0\)",
    r"\(\begin{vmatrix} 3 & 1 & 4 \\ 2 & \alpha & -1 \\ 1 & 2 & 1 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 3(\alpha + 2) + 1(-1 - 2) + 4(4 - \alpha) = 0\)",
    r"\(\Rightarrow 19 - \alpha = 0 \Rightarrow \alpha = 19\)",
    r"&amp; for \(\alpha = 19\): \(\Delta_x = \begin{vmatrix} 3 & 1 & 4 \\ -3 & 19 & -1 \\ 4 & 2 & 1 \end{vmatrix} = 3(21) + 1(-1) + 4(-82) \ne 0\)",
    r"\(\therefore\) no solution for \(\alpha = 19\)"),
  note="Corrected source typo: the third equation is printed with a capital X.")

q(19, "Complex Numbers and Quadratic Equations",
  p(r"Let z be the complex number satisfying \(|z - 5| \le 3\) and having maximum positive principal argument. Then \(34\left|\frac{5z - 12}{5iz + 16}\right|^2\) is equal to:"),
  opts("16", "12", "26", "20"),
  ["D"],
  p(img(19, 12, (185, 138, 430, 357), "circle centred at (5, 0) of radius 3, tangent from the origin touching it at P(z), OP = 4"),
    r"\(|z - 5| \le 3\)",
    "For arg(z) to be maximum, z lies at P.",
    r"\(z \equiv (4\cos\theta, 4\sin\theta) \equiv \left(4 \cdot \frac{4}{5}, 4 \cdot \frac{3}{5}\right) = \left(\frac{16}{5}, \frac{12}{5}\right) = \frac{16}{5} + \frac{12i}{5}\)",
    r"Now, \(34\left|\frac{5z - 12}{5iz + 16}\right|^2 = 34\left|\frac{(16 + 12i) - 12}{(16i - 12) + 16}\right|^2 = 34\left|\frac{4 + 12i}{16i + 4}\right|^2\)",
    r"\(= 34\left(\frac{16 + 144}{256 + 16}\right) = 34\left(\frac{160}{272}\right) = 20\)"))

at(12)

q(20, "Permutations and Combinations",
  p(r"The largest \(n \in \mathbb{N}\), for which \(7^n\) divides 101!, is :"),
  opts("16", "18", "15", "19"),
  ["A"],
  p("Exponent of 7 in 101!",
    r"\(= \left[\frac{101}{7}\right] + \left[\frac{101}{7^2}\right] + \left[\frac{101}{7^3}\right] + \ldots = 14 + 2 = 16\)"))

q(21, "Limits and Derivatives",
  p(r"Let [.] denote the greatest integer function and \(f(x) = \lim_{n \to \infty}\frac{1}{n^3}\sum_{k=1}^{n}\left[\frac{k^2}{3^x}\right]\). Then \(12\sum_{j=1}^{\infty}f(j)\) is equal to ______."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\sum_{k=1}^{n}\left(\frac{k^2}{3^x} - 1\right) \lt \sum_{k=1}^{n}\left[\frac{k^2}{3^x}\right] \le \sum_{k=1}^{n}\frac{k^2}{3^x}\)",
    r"\(\frac{n(n + 1)(2n + 1)}{6 \cdot 3^x} - n \lt \sum_{k=1}^{n}\left[\frac{k^2}{3^x}\right] \le \frac{n(n + 1)(2n + 1)}{6 \cdot 3^x}\)",
    r"\(\lim_{n \to \infty}\frac{n(n + 1)(2n + 1)}{6n^3 \cdot 3^x} - \lim_{n \to \infty}\frac{n}{n^3} \lt \lim_{n \to \infty}\frac{1}{n^3}\sum_{k=1}^{n}\left[\frac{k^2}{3^x}\right] \le \lim_{n \to \infty}\frac{n(n + 1)(2n + 1)}{6 \cdot 3^x \cdot n^3}\)",
    r"\(\frac{1}{3^{x+1}} \lt \lim_{n \to \infty}\frac{1}{n^3}\sum_{k=1}^{n}\left[\frac{k^2}{3^x}\right] \le \frac{1}{3^{x+1}}\)",
    r"\(\Rightarrow f(x) = \frac{1}{3^{x+1}}\)",
    r"\(\Rightarrow 12\sum_{j=1}^{\infty}f(j) = 12\sum_{j=1}^{\infty}\frac{1}{3^{j+1}} = 12\left[\frac{1}{9} + \frac{1}{27} + \ldots\right] = 12 \cdot \left(\frac{\frac{1}{9}}{1 - \frac{1}{3}}\right) = 2\)"))

at(13)

q(22, "Integrals",
  p(r"If \(\int_0^1 4\cot^{-1}\left(1 - 2x + 4x^2\right)dx = a\tan^{-1}(2) - b\log_e(5)\), where \(a, b \in \mathbb{N}\), then \((2a + b)\) is equal to ______."),
  [], {"value": 9, "tolerance": 0},
  p(r"Let \(I = \int_0^1\cot^{-1}\left(1 - 2x + 4x^2\right)dx\)",
    r"\(I = \int_0^1\left(\cot^{-1}(2x - 1) - \cot^{-1}(2x)\right)dx\) ....(1)",
    "Applying king",
    r"\(I = \int_0^1\left(-\cot^{-1}(2x - 1) + \cot^{-1}(2x - 2)\right)dx\) ....(2)",
    "From (1) &amp; (2)",
    r"\(2I = \int_0^1\left(\cot^{-1}(2x - 2) - \cot^{-1}(2x)\right)dx = \int_0^1\cot^{-1}(2x - 2)dx - \int_0^1\cot^{-1}(2x)dx\)",
    "Applying King",
    r"\(= \int_0^1\cot^{-1}(-2x)dx - \int_0^1\cot^{-1}(2x)dx = \int_0^1\left(\pi - \cot^{-1}(2x)\right)dx - \int_0^1\cot^{-1}(2x)dx\)",
    r"\(= \int_0^1\left(\pi - 2\cot^{-1}(2x)\right)dx = \pi - 2\int_0^1\left(\cot^{-1}2x\right) \cdot 1\,dx\)",
    r"By parts: \(= \pi - 2\left[\left(x\cot^{-1}2x\right)_0^1 + \int_0^1\frac{2x}{1 + 4x^2}dx\right]\)",
    r"Let \(1 + 4x^2 = t\), \(8x\,dx = dt\)",
    r"\(= \pi - 2\left[\cot^{-1}2 + \frac{1}{4}\int_1^5\frac{dt}{t}\right] = \pi - 2\cot^{-1}2 - \frac{1}{2}\ln 5\)",
    r"\(2I = 2\tan^{-1}2 - \frac{1}{2}\ln 5\)",
    r"\(\Rightarrow 4I = 4\tan^{-1}2 - \ln 5\)",
    r"\(\therefore 2a + b = 8 + 1 = 9\)"))

at(14)

q(23, "Inverse Trigonometric Functions",
  p(r"Let the maximum value of \(\left(\sin^{-1}x\right)^2 + \left(\cos^{-1}x\right)^2\) for \(x \in \left[-\frac{\sqrt{3}}{2}, \frac{1}{\sqrt{2}}\right]\) be \(\frac{m}{n}\pi^2\), where \(\gcd(m, n) = 1\). Then m + n is equal to ______."),
  [], {"value": 65, "tolerance": 0},
  p(r"\(\left(\sin^{-1}x\right)^2 + \left(\cos^{-1}x\right)^2 = \left(\sin^{-1}x + \cos^{-1}x\right)^2 - 2\sin^{-1}x\cos^{-1}x\)",
    r"\(= \frac{\pi^2}{4} - 2\left(\sin^{-1}x\right)\left(\frac{\pi}{2} - \sin^{-1}x\right)\)",
    r"\(= 2\left(\sin^{-1}x - \frac{\pi}{4}\right)^2 + \frac{\pi^2}{8}\) where \(\sin^{-1}x \in \left[\frac{-\pi}{3}, \frac{\pi}{4}\right]\)",
    r"Then max value occurs at \(\sin^{-1}x = \frac{-\pi}{3}\)",
    r"Which is \(2\left(\frac{\pi}{3} + \frac{\pi}{4}\right)^2 + \frac{\pi^2}{8} = \frac{29\pi^2}{36}\)",
    r"\(\Rightarrow m = 29\) and \(n = 36\) \(\therefore m + n = 65\)"))

q(24, "Binomial Theorem",
  p(r"If \(\left(\frac{1}{{}^{15}C_0} + \frac{1}{{}^{15}C_1}\right)\left(\frac{1}{{}^{15}C_1} + \frac{1}{{}^{15}C_2}\right) \cdots \left(\frac{1}{{}^{15}C_{12}} + \frac{1}{{}^{15}C_{13}}\right) = \frac{\alpha^{13}}{{}^{14}C_0\,{}^{14}C_1 \cdots {}^{14}C_{12}}\), then \(30\alpha\) is equal to ______."),
  [], {"value": 32, "tolerance": 0},
  p(r"\(\prod_{r=0}^{12}\left(\frac{1}{{}^{15}C_r} + \frac{1}{{}^{15}C_{r+1}}\right) = \prod_{r=0}^{12}\frac{\frac{16}{r + 1} \cdot {}^{15}C_r}{{}^{15}C_r \cdot {}^{15}C_{r+1}}\)",
    r"\(= \prod_{r=0}^{12}\frac{16}{(r + 1) \cdot \frac{15}{r + 1} \cdot {}^{14}C_r} = \prod_{r=0}^{12}\frac{\left(\frac{16}{15}\right)}{{}^{14}C_r}\)",
    r"\(= \frac{\left(\frac{16}{15}\right)^{13}}{{}^{14}C_0 \cdot {}^{14}C_1 \cdots {}^{14}C_{12}} \Rightarrow \alpha = \frac{16}{15}\)",
    r"\(\Rightarrow 30\alpha = 32\)"))

at(15)

q(25, "Straight Lines",
  p(r"If P is a point on the circle \(x^2 + y^2 = 4\), Q is a point on the straight line \(5x + y + 2 = 0\) and \(x - y + 1 = 0\) is the perpendicular bisector of PQ, then 13 times the sum of abscissa of all such point P is ______."),
  [], {"value": 2, "tolerance": 0},
  p(img(25, 15, (185, 236, 600, 467), "P(2cos theta, 2sin theta) and Q(alpha, -5alpha - 2) symmetric about the line x - y + 1 = 0"),
    r"Mid point of PQ lies on \(x - y + 1 = 0\)",
    r"\(\frac{2\cos\theta + \alpha}{2} - \frac{2\sin\theta - 5\alpha - 2}{2} + 1 = 0\)",
    r"\(2\cos\theta + \alpha - 2\sin\theta + 5\alpha + 2 + 2 = 0\)",
    r"\(\cos\theta - \sin\theta + 3\alpha + 2 = 0\) ....(1)",
    r"\(\because\) Slope of PQ is \(-1\)",
    r"\(\frac{2\sin\theta + 5\alpha + 2}{2\cos\theta - \alpha} = -1\)",
    r"\(2\sin\theta + 5\alpha + 2 = -2\cos\theta + \alpha\)",
    r"\(\sin\theta + \cos\theta + 2\alpha + 1 = 0\) ....(2)",
    r"eliminate \(\alpha\) from (1) and (2)",
    r"\(\Rightarrow \cos\theta + 5\sin\theta = 1\), \(\theta \in [0, 2\pi]\)",
    r"\(\Rightarrow 5 \times 2\sin\frac{\theta}{2}\cos\frac{\theta}{2} = 2\sin^2\frac{\theta}{2}\)",
    r"\(\therefore \sin\frac{\theta}{2} = 0 \Rightarrow \cos\theta = 1\) or \(\tan\frac{\theta}{2} = 5 \Rightarrow \cos\theta = -\frac{12}{13}\)",
    r"Sum of all possible values of abscissa of point P is \(= 2 \times 1 + 2\left(\frac{-12}{13}\right) = \frac{2}{13}\)",
    r"\(\therefore\) 13 times sum of all possible values of abscissa of point P is 2."))


paper.save()
