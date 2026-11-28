"""24 Jan 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-24-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Vector Algebra",
  p(r"Let \(\vec{a} = 3\hat{i} - \hat{j} + 2\hat{k}\), \(\vec{b} = \vec{a} \times (\hat{i} - 2\hat{k})\) and \(\vec{c} = \vec{b} \times \hat{k}\). Then the projection of \(\vec{c} - 2\hat{j}\) on \(\vec{a}\) is :"),
  opts(r"\(2\sqrt{7}\)", r"\(2\sqrt{14}\)", r"\(\sqrt{14}\)", r"\(3\sqrt{7}\)"),
  ["B"],
  p(r"\(\vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & -1 & 2 \\ 1 & 0 & -2 \end{vmatrix} = 2\hat{i} + 8\hat{j} + \hat{k}\)",
    r"\(\vec{c} = \vec{b} \times \hat{k} = 8\hat{i} - 2\hat{j}\)",
    r"\(\vec{c} - 2\hat{j} = 8\hat{i} - 4\hat{j}\)",
    r"Projection \(= \frac{(8\hat{i} - 4\hat{j}) \cdot \vec{a}}{|\vec{a}|} = \frac{(8\hat{i} - 4\hat{j}) \cdot (3\hat{i} - \hat{j} + 2\hat{k})}{\sqrt{14}}\)",
    r"\(= \frac{24 + 4}{\sqrt{14}} = \frac{28}{\sqrt{14}} = 2\sqrt{14}\)"))

q(2, "Straight Lines",
  p(r"Let the points \(\left(\frac{11}{2}, \alpha\right)\) lie on or inside the triangle with sides \(x + y = 11\), \(x + 2y = 16\) and \(2x + 3y = 29\). Then the product of the smallest and the largest values of \(\alpha\) is equal to :"),
  opts("44", "33", "55", "22"),
  ["B"],
  p(r"\(x + y = 11\)",
    r"\(\frac{11}{2} + \alpha = 11\)",
    r"\(\alpha = \frac{11}{2}\)",
    img(2, 2, (170, 860, 690, 1228), "the three lines with intercepts (0, 11), (11, 0); (0, 29/3), (29/2, 0); (0, 8), (16, 0) and the vertical line x = 11/2 crossing the triangle"),
    r"\(2x + 3y = 29\)",
    r"\(11 + 3\alpha = 29\)",
    r"\(\alpha = \frac{18}{3} = 6\)",
    r"\(6 \times \frac{11}{2} = 33\)"))

at(3)

q(3, "Complex Numbers and Quadratic Equations",
  p(r"The number of real solution(s) of the equation \(x^2 + 3x + 2 = \min\left\lbrace |x - 3|, |x + 2| \right\rbrace\) is :"),
  opts("0", "1", "3", "2"),
  ["D"],
  p(img(3, 3, (240, 228, 632, 395), "graphs of y = x² + 3x + 2 and y = min{|x − 3|, |x + 2|} meeting at (−2, 0) and (0, 2); the two V-graphs cross at (1/2, 5/2)"),
    "Total number of solutions = 2."))

q(4, "Differential Equations",
  p(r"Let \(f: (0, \infty) \to \mathbb{R}\) be a function which is differentiable at all points of its domain and satisfies the condition \(x^2 f'(x) = 2xf(x) + 3\), with \(f(1) = 4\). Then \(f(2)\) is equal to :"),
  opts("19", "29", "23", "39"),
  ["D"],
  p(r"Divide by \(x^2\)",
    r"\(\frac{dy}{dx} - \frac{2}{x}y = \frac{3}{x^2}\)",
    r"I.F. \(= e^{\int -\frac{2}{x}dx} = e^{-2\ln x} = e^{\ln x^{-2}} = \frac{1}{x^2}\)",
    r"\(y \cdot \text{I.F.} = \int \frac{3}{x^2} \cdot \text{I.F.}\, dx\)",
    r"\(\frac{y}{x^2} = 3\int \frac{dx}{x^4}\)",
    r"\(\frac{y}{x^2} = \frac{-1}{x^3} + C\)",
    r"\(y(1) = 4 \Rightarrow 4 = -1 + C \Rightarrow C = 5\)",
    r"\(\frac{y}{x^2} = \frac{-1}{x^3} + 5\)",
    r"\(y = -\frac{1}{x} + 5x^2\)",
    r"\(y(2) = -\frac{1}{2} + 20 = \frac{39}{2}\)",
    r"\(2y(2) = 39\)"),
  status="NEEDS_REVIEW",
  note="As printed the question asks for f(2), which is 39/2 and not among the options; the solution's last step gives 2f(2) = 39 (option 4), so the question presumably asks for 2f(2).")

q(5, "Sequences and Series",
  p(r"In an arithmetic progression, if \(S_{40} = 1030\) and \(S_{12} = 57\), then \(S_{30} - S_{10}\) is equal to :"),
  opts("515", "505", "510", "525"),
  ["A"],
  p(r"\(S_n = \frac{n}{2}\left[2a + (n - 1)d\right]\)",
    r"\(S_{12} = \frac{12}{2}\left[2a + 11d\right] = 57\)",
    r"\(2a + 11d = \frac{19}{2}\) ...(1)",
    r"\(S_{40} = \frac{40}{2}\left[2a + 39d\right] = 1030\)",
    r"\(2a + 39d = \frac{103}{2}\) ...(2)",
    "Equation (2) – (1)",
    r"\(39d - 11d = \frac{103}{2} - \frac{19}{2}\)",
    r"\(d = \frac{3}{2}\), \(a = \frac{-7}{2}\) now",
    r"\(S_{30} - S_{10} = 15\left[2a + 29d\right] - 5\left[2a + 9d\right] = 20a + 390d\)",
    r"\(= 20 \times \left(\frac{-7}{2}\right) + 390 \times \left(\frac{3}{2}\right) = 515\)"))

at(4)

q(6, "Determinants",
  p("If the system of equations",
    r"\(x + 2y - 3z = 2\)<br>\(2x + \lambda y + 5z = 5\)<br>\(14x + 3y + \mu z = 33\)",
    r"has infinitely many solutions, then \(\lambda + \mu\) is equal to :"),
  opts("11", "10", "13", "12"),
  ["D"],
  p(r"\(D_2 = \begin{vmatrix} 1 & 2 & -3 \\ 2 & 5 & 5 \\ 14 & 33 & \mu \end{vmatrix} = 0\)",
    r"\(5\mu - 165 - 2(2\mu - 70) - 3(66 - 70) = 0\)",
    r"\(\mu - 165 + 140 + 12 = 0\)",
    r"\(\mu = 13\)",
    r"\(D_3 = \begin{vmatrix} 1 & 2 & 2 \\ 2 & \lambda & 5 \\ 14 & 3 & 33 \end{vmatrix} = 0\)",
    r"\(33\lambda - 15 - 2(66 - 70) + 2(6 - 14\lambda) = 0\)",
    r"\(5\lambda = -5\)",
    r"\(\lambda = -1\)",
    r"\(\lambda + \mu = 12\)"))

at(5)

q(7, "Determinants",
  p(r"For some a, b, let \(f(x) = \begin{vmatrix} a + \frac{\sin x}{x} & 1 & b \\ a & 1 + \frac{\sin x}{x} & b \\ a & 1 & b + \frac{\sin x}{x} \end{vmatrix}\), \(x \neq 0\), \(\lim_{x \to 0} f(x) = \lambda + \mu a + \nu b\). Then \((\lambda + \mu + \nu)^2\) is equal to :"),
  opts("25", "16", "9", "36"),
  ["B"],
  p(r"\(\Rightarrow \begin{vmatrix} a + 1 & 1 & b \\ a & 1 + 1 & b \\ a & 1 & b + 1 \end{vmatrix} = \lambda + \mu a + \nu b\)",
    r"\(R_1 \to R_1 - R_2\)",
    r"\(R_2 \to R_2 - R_3\)",
    r"\(\begin{vmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ a & 1 & b + 1 \end{vmatrix} = \lambda + \mu a + \nu b\)",
    r"\(C_2 \to C_1 + C_2\)",
    r"\(\begin{vmatrix} 1 & 0 & 0 \\ 0 & 1 & -1 \\ a & a + 1 & b + 1 \end{vmatrix} = \lambda + \mu a + \nu b\)",
    r"\(a + b + 2 = \lambda + \mu a + \nu b\)",
    r"So \(\lambda = 2\), \(\mu = 1\), \(\nu = 1\)",
    r"Now, \((\lambda + \mu + \nu)^2 = 16\)"))

q(8, "Conic Sections",
  p(r"If the equation of the parabola with vertex \(V\left(\frac{3}{2}, 3\right)\) and the directrix \(x + 2y = 0\) is \(\alpha x^2 + \beta y^2 - \gamma xy - 30x - 60y + 225 = 0\), then \(\alpha + \beta + \gamma\) is equal to :"),
  opts("6", "7", "9", "8"),
  ["C"],
  p(img(8, 5, (210, 875, 590, 1105), "parabola along its axis with the foot of the directrix at (0, 0), vertex (3/2, 3) and focus S(3, 6)"),
    r"Directrix is \(x + 2y = 0\)",
    r"Axis is \(2x - y = 0\)",
    r"\((x - 3)^2 + (y - 6)^2 = \left(\frac{x + 2y}{\sqrt{5}}\right)^2\)",
    r"\(5x^2 + 5y^2 - 30x - 60y + 225 = x^2 + 4y^2 + 4xy\)",
    r"\(4x^2 + y^2 - 4xy - 30x - 60y + 225 = 0\)",
    r"\(\alpha = 4\), \(\beta = 1\), \(\gamma = 4\)",
    r"\(\alpha + \beta + \gamma = 9\)"))

at(6)

q(9, "Sequences and Series",
  p(r"If \(7 = 5 + \frac{1}{7}(5 + \alpha) + \frac{1}{7^2}(5 + 2\alpha) + \frac{1}{7^3}(5 + 3\alpha) + \ldots \infty\), then the value of \(\alpha\) is:"),
  opts("1", r"\(\frac{1}{7}\)", r"\(\frac{6}{7}\)", "6"),
  ["D"],
  p(r"\(7 = 5 + \frac{1}{7}(5 + \alpha) + \frac{1}{7^2}(5 + 2\alpha) + \ldots \infty\) ...(i)",
    r"multiply with \(\frac{1}{7}\) every term.",
    r"\(\frac{7}{7} = \frac{5}{7} + \frac{1}{7^2}(5 + \alpha) + \ldots \infty\) ...(ii)",
    "subtract from equation (i) equation (ii)",
    r"\(7 - \frac{7}{7} = 5 + \frac{1}{7}(\alpha) + \frac{1}{7^2}(\alpha) + \ldots \infty\)",
    r"\(6 = 5 + \frac{1}{7}\alpha\left[1 + \frac{1}{7} + \ldots \infty\right]\)",
    r"\(1 = \frac{1}{7}\alpha\left[\frac{1}{1 - \frac{1}{7}}\right]\)",
    r"\(1 = \frac{1}{7}\alpha \times \frac{7}{6}\)",
    r"\(\alpha = 6\)"))

q(10, "Permutations and Combinations",
  p("Group A consist of 7 boys and 3 girls, while group B consists of 6 boys and 5 girls. The number of ways, 4 boys and 4 girls can be invited for a picnic if 5 of them must be from group A and the remaining 3 from group B, is equal to :"),
  opts("8925", "9100", "8575", "8750"),
  ["A"],
  p("A: 7B, 3G; B: 6B, 5G",
    "<table><tr><th colspan='2'>A</th><th colspan='2'>B</th></tr>"
    "<tr><th>B</th><th>G</th><th>B</th><th>G</th></tr>"
    "<tr><td>4</td><td>1</td><td>0</td><td>3</td></tr>"
    "<tr><td>3</td><td>2</td><td>1</td><td>2</td></tr>"
    "<tr><td>2</td><td>3</td><td>2</td><td>1</td></tr></table>",
    r"\({}^7C_4 \cdot {}^3C_1 \cdot {}^5C_3 + {}^7C_3 \cdot {}^3C_2 \cdot {}^6C_1 \cdot {}^5C_2 + {}^7C_2 \cdot {}^3C_3 \cdot {}^6C_2 \cdot {}^5C_1\)",
    r"\(1050 + 35 \times 180 + 21 \times 75\)",
    r"\(1050 + 6300 + 1575\)",
    r"\(= 8925\)"))

at(7)

q(11, "Conic Sections",
  p(r"The equation of the chord, of the ellipse \(\frac{x^2}{25} + \frac{y^2}{16} = 1\), where mid-point is (3, 1) is :"),
  opts(r"\(4x + 122y = 134\)", r"\(48x + 25y = 169\)", r"\(25x + 101y = 176\)", r"\(5x + 16y = 31\)"),
  ["B"],
  p(r"\(T = S_1\)",
    r"\(\frac{3x}{25} + \frac{y}{16} - 1 = \frac{3^2}{25} + \frac{1^2}{16} - 1\)",
    r"\(\frac{3x}{25} + \frac{y}{16} = \frac{9}{25} + \frac{1}{16}\)",
    r"\(48x + 25y = 169\)"))

q(12, "Vector Algebra",
  p(r"Let the position vectors of three vertices of a triangle be \(4\vec{p} + \vec{q} - 3\vec{r}\), \(-5\vec{p} + \vec{q} + 2\vec{r}\) and \(2\vec{p} - \vec{q} + 2\vec{r}\). If the position vectors of the orthocentre and the circumcenter of the triangle are \(\frac{\vec{p} + \vec{q} + \vec{r}}{4}\) and \(\alpha\vec{p} + \beta\vec{q} + \gamma\vec{r}\) respectively, then \(\alpha + 2\beta + 5\gamma\) is equal to"),
  opts("6", "4", "1", "3"),
  ["D"],
  p(img(12, 7, (170, 635, 580, 870), "triangle with vertices 4p + q − 3r, −5p + q + 2r and 2p − q + 2r"),
    r"\(G \equiv \left(\frac{\vec{p} + \vec{q} + \vec{r}}{3}\right)\)",
    r"H, G and the circumcenter are collinear with HG : G(circumcenter) = 2 : 1.",
    r"\(\vec{h} = \frac{\vec{p} + \vec{q} + \vec{r}}{4}\), \(\vec{g} = \frac{\vec{p} + \vec{q} + \vec{r}}{3}\), circumcenter \(\vec{v}\)",
    r"\(2\vec{v} + \vec{h} = 3\vec{g}\)",
    r"\(\vec{v} = \frac{3\vec{g} - \vec{h}}{2}\)",
    r"\(\vec{v} = \frac{\vec{p} + \vec{q} + \vec{r} - \frac{(\vec{p} + \vec{q} + \vec{r})}{4}}{2}\)",
    r"\(\vec{v} = \frac{3}{8}(\vec{p} + \vec{q} + \vec{r})\)",
    r"\(\alpha = \beta = \gamma = \frac{3}{8}\)",
    r"\(\alpha + 2\beta + 5\gamma = 8\alpha = 3\)"))

at(8)

q(13, "Trigonometric Functions",
  p(r"Let \(A = \left\lbrace x \in (0, \pi) - \left\lbrace \frac{\pi}{2} \right\rbrace : \log_{(2/\pi)}|\sin x| + \log_{(2/\pi)}|\cos x| = 2 \right\rbrace\) and \(B = \left\lbrace x \geq 0 : \sqrt{x}\left(\sqrt{x} - 4\right) - 3|\sqrt{3} - 2| + 6 = 0 \right\rbrace\). Then \(n(A \cup B)\) is equal to :"),
  opts("6", "2", "4", "8"),
  ["C"],
  p(r"(A) \(\log_{2/\pi}\left(|\sin x||\cos x|\right) = 2\)",
    r"\(|\sin x||\cos x| = \frac{4}{\pi^2}\)",
    r"\(x \in \left(0, \frac{\pi}{2}\right)\): \(\sin 2x = \frac{8}{\pi^2}\)",
    img(13, 8, (195, 440, 420, 610), "sin 2x on (0, π/2) cut twice by the line at height 8/π²"),
    "Two values of x.",
    r"\(x \in \left(\frac{\pi}{2}, \pi\right)\): \(\sin 2x = -\frac{8}{\pi^2}\)",
    img(13, 8, (195, 730, 420, 900), "sin 2x on (π/2, π) cut twice by the line at depth 8/π²"),
    "Two other values of x.",
    "(B)",
    img(13, 8, (270, 955, 490, 1128), "graphs of the two sides of the equation in B crossing"),
    r"\(x - 4\sqrt{x} - 3|\sqrt{x} - 2| + 6 = 0\)",
    r"\(\sqrt{x} = t\), \(t \geq 0\)",
    r"\(t^2 - 4t - 3|t - 2| + 6 = 0\)",
    r"\(n(A) = 4\)",
    r"\(n(B) = 4\)",
    r"\(n(A \cap B) = 0\)",
    r"\(n(A \cup B) = 8 = 4\)"),
  status="NEEDS_REVIEW",
  note="The source prints |√3 − 2| in set B; read that way B is empty (t² − 4t + 3√3 = 0 has no real root) and n(A ∪ B) = 4, the source's key (option 3). Its solution reads |√x − 2|, which gives B = {0, 1, 9, 16}, n(A ∪ B) = 8 (option 4), and ends with '8 = 4'. Check the question and NTA's key.")

at(9)

q(14, "Inverse Trigonometric Functions",
  p(r"If \(\alpha \gt \beta \gt \gamma \gt 0\), then the expression \(\cot^{-1}\left\lbrace \beta + \frac{(1 + \beta^2)}{(\alpha - \beta)} \right\rbrace + \cot^{-1}\left\lbrace \gamma + \frac{(1 + \gamma^2)}{(\beta - \gamma)} \right\rbrace + \cot^{-1}\left\lbrace \alpha + \frac{(1 + \alpha^2)}{(\gamma - \alpha)} \right\rbrace\) is equal to :"),
  opts("0", r"\(3\pi\)", r"\(\pi\)", r"\(\frac{\pi}{2} - (\alpha + \beta + \gamma)\)"),
  ["C"],
  p(r"\(\cot^{-1}\left(\frac{\alpha\beta + 1}{\alpha - \beta}\right) + \cot^{-1}\left(\frac{\beta\gamma + 1}{\beta - \gamma}\right) + \cot^{-1}\left(\frac{\alpha\gamma + 1}{\gamma - \alpha}\right)\)",
    r"\(\tan^{-1}\alpha - \tan^{-1}\beta + \tan^{-1}\beta - \tan^{-1}\gamma + \pi + \tan^{-1}\gamma - \tan^{-1}\alpha = \pi\)"))

q(15, "Continuity and Differentiability",
  p(r"Let [x] denote the greatest integer function, and let m and n respectively be the numbers of the points, where the function \(f(x) = [x] + |x - 2|\), \(-2 \lt x \lt 3\), is not continuous and not differentiable. Then m + n is equal to :"),
  opts("7", "8", "6", "9"),
  ["B"],
  p(r"\(f(x) = \begin{cases} -x; & x \in (-2, -1) \\ 1 - x; & x \in [-1, 0) \\ 2 - x; & x \in [0, 1) \\ 3 - x; & x \in [1, 2) \\ x; & x \in [2, 3) \end{cases}\)",
    "As we can see that function is discontinuous at –1, 0, 1 and 2.",
    "Therefore, function is non-differentiable at –1, 0, 1 and 2.",
    "Therefore, m = 4 and n = 4.",
    "Then, m + n = 8."))

q(16, "Application of Derivatives",
  p(r"Let (2, 3) be the largest open interval in which the function \(f(x) = 2\log_e(x - 2) - x^2 + ax + 1\) is strictly increasing and (b, c) be the largest open interval, in which the function \(g(x) = (x - 1)^3(x + 2 - a)^2\) is"),
  opts("280", "360", "420", "160"),
  ["B"],
  p(r"\(f(x) = 2\ln(x - 2) - x^2 + ax + 1\)",
    r"\(f'(x) = \frac{2}{x - 2} - 2x + a\)",
    r"\(f'(3) = 0\)",
    r"\(2 - 6 + a = 0\)",
    r"\(a = 4\)",
    r"\(g(x) = (x - 1)^3(x - 2)^2\)",
    r"\(g'(x) = 3(x - 1)^2(x - 2)^2 + 2(x - 1)^3(x - 2)\)",
    r"\(= (x - 1)^2(x - 2)(3x - 6 + 2x - 2)\)",
    r"\(= (x - 1)^2(x - 2)(5x - 8)\)",
    img(16, 9, (240, 1245, 510, 1310), "sign scheme of g'(x): + before 8/5, − between 8/5 and 2, + after 2"),
    r"\(b = \frac{8}{5}\), \(c = 2\)",
    r"\(100(a + b - c) = 100\left(4 + \frac{8}{5} - 2\right) = 100 \times \frac{18}{5} = 360\)"),
  status="NEEDS_REVIEW",
  note="The source's question text stops after 'g(x) = (x − 1)³(x + 2 − a)² is'; the rest (from the solution: 'strictly decreasing. Then 100(a + b − c) is equal to') is missing. The source's working writes 100(a + b + c) and 100 × 8/5, but its value 360 is 100(a + b − c).")

at(10)

q(17, "Binomial Theorem",
  p(r"Suppose A and B are the coefficients of 30\(^{\text{th}}\) and 12\(^{\text{th}}\) terms respectively in the binomial expansion of \((1 + x)^{2n-1}\). If 2A = 5B, then n is equal to :"),
  opts("21", "20", "19", "22"),
  ["A"],
  p(r"\(T_{30} = {}^{2n-1}C_{29} \cdot x^{29}\), \(A = {}^{2n-1}C_{29}\)",
    r"\(T_{12} = {}^{2n-1}C_{11} \cdot x^{11}\), \(B = {}^{2n-1}C_{11}\)",
    r"\(2A = 5B\)",
    r"\(\Rightarrow 2 \times {}^{2n-1}C_{29} = 5 \cdot {}^{2n-1}C_{11}\)",
    r"\(\Rightarrow \frac{2}{(2n - 30)! \cdot 29!} = \frac{5}{(2n - 12)! \cdot 11!}\)",
    r"\(n = 21\)"))

q(18, "Probability",
  p(r"Let \(A = [a_{ij}]\) be a square matrix of order 2 with entries 0 or 1. Let E be the event that A is an invertible matrix. Then the probability P(E) is :"),
  opts(r"\(\frac{5}{8}\)", r"\(\frac{3}{8}\)", r"\(\frac{1}{8}\)", r"\(\frac{3}{16}\)"),
  ["B"],
  p(r"\(A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}\)",
    r"\(|A| \neq 0\)",
    r"\(ad \neq bc\)",
    r"\(ad = 1, bc = 0 \longrightarrow 3\)<br>\(ad = 0, bc = 1 \longrightarrow 3\)",
    "Favourable cases = 6",
    r"Total cases \(n(S) = 2^4\)",
    r"\(P = \frac{6}{16} = \frac{3}{8}\)"))

q(19, "Application of Integrals",
  p(r"The area of the region enclosed by the curves \(y = e^x\), \(y = |e^x - 1|\) and y-axis is"),
  opts(r"\(2\log_e 2 - 1\)", r"\(1 - \log_e 2\)", r"\(\log_e 2\)", r"\(1 + \log_e 2\)"),
  ["B"],
  p(img(19, 10, (175, 1000, 545, 1178), "curves y = e^x and y = |e^x − 1| meeting at x = −ln 2, y = 1/2, region up to the y-axis shaded"),
    r"\(e^x = 1 - e^x\)",
    r"\(e^x = \frac{1}{2}\)",
    r"\(x = -\ln 2\)",
    r"required area \(= \int_{-\ln 2}^{0} \left(e^x - (1 - e^x)\right)dx = \left[2e^x - x\right]_{-\ln 2}^{0}\)",
    r"\(= 2 - \left(2e^{-\ln 2} + \ln 2\right) = 2 - 1 - \ln 2 = 1 - \ln 2\)"))

at(11)

q(20, "Relations and Functions",
  p(r"The function \(f: (-\infty, \infty) \to (-\infty, 1)\), defined by \(f(x) = \frac{2^x - 2^{-x}}{2^x + 2^{-x}}\) is :"),
  opts("Neither one-one nor onto", "Onto but not one-one", "Both one-one and onto", "One-one but not onto"),
  ["D"],
  p(r"\(f(x) = \frac{2^{2x} - 1}{2^{2x} + 1} = \frac{2^{2x} + 1 - 2}{2^{2x} + 1} = 1 - \frac{2}{2^{2x} + 1}\)",
    r"\(2^{2x}\) is one-one so f(x) is one-one",
    r"For \(x \in (-\infty, \infty)\)",
    r"\(2^x \in (0, \infty)\)",
    r"\(2^{2x} + 1 \in (1, \infty)\)",
    r"\(\frac{1}{2^{2x} + 1} \in (0, 1)\)",
    r"\(\frac{-2}{2^{2x} + 1} \in (-2, 0)\)",
    r"\(1 - \frac{2}{2^{2x} + 1} \in (-1, 1)\)",
    r"Range of f(x) is (–1, 1) but codomain of f(x) is \((-\infty, 1)\) so f(x) is into."))

q(21, "Conic Sections",
  p(r"Let \(H_1: \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) and \(H_2: \frac{x^2}{A^2} - \frac{y^2}{B^2} = 1\) be two hyperbolas having, length of latus rectums \(15\sqrt{2}\) and \(12\sqrt{5}\) respectively. Let their eccentricities be \(e_1 = \sqrt{\frac{5}{2}}\) and \(e_2\) respectively. If the product of the lengths of their transverse axes is \(100\sqrt{10}\), then \(25e_2^2\) is equal to ______ ."),
  [], {"value": 55, "tolerance": 0},
  p(r"\(\frac{2b^2}{a} = 15\sqrt{2}\)",
    r"\(1 + \frac{b^2}{a^2} = \frac{5}{2}\)",
    r"\(\frac{15\sqrt{2}}{2a} = \frac{3}{2}\)",
    r"\(a = 5\sqrt{2}\)",
    r"\(\frac{2B^2}{A} = 12\sqrt{5}\)",
    r"\(2a \times 2A = 100\sqrt{10}\)",
    r"\(4 \times 5\sqrt{2} \times A = 100\sqrt{10}\), \(A = 5\sqrt{5}\)",
    r"\(2B^2 = 12\sqrt{5} \times 5\sqrt{5}\)",
    r"\(B^2 = 150\)",
    r"\(e_2 = \sqrt{1 + \frac{150}{25 \times 5}} = \sqrt{\frac{11}{5}}\)",
    r"\(25e_2^2 = 25 \times \frac{11}{5} = 55\)"),
  status="NEEDS_REVIEW",
  key="Resonance's own solution (its printed answer is 40)",
  note="The source prints 'Ans. (40.00)' but its solution ends '25e² = 55 Ans.'; 55 is correct for the data. The source also prints H2 with '+' (an ellipse) although the question calls both curves hyperbolas and the solution treats H2 as one; written with '−' here. The source's working swaps A and B in places (it writes 'A 5√2', 'B = 5√2', 'A² = 150'); the steps are written consistently here. Check NTA's key.")

at(12)

q(22, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(2\cos x\frac{dy}{dx} = \sin 2x - 4y\sin x\), \(x \in \left(0, \frac{\pi}{2}\right)\). If \(y\left(\frac{\pi}{3}\right) = 0\), then \(y'\left(\frac{\pi}{4}\right) + y\left(\frac{\pi}{4}\right)\) is equal to ______."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\frac{dy}{dx} + (2\tan x)y = \sin x\)",
    r"I.F. \(e^{\int 2\tan x\,dx} = e^{2\ln|\sec x|} = \sec^2 x\)",
    r"\(y \cdot \sec^2 x = \int \sec^2 x \times \sin x\,dx + c\)",
    r"\(y \cdot \sec^2 x = \int \frac{\sin x}{\cos^2 x}dx + c\)",
    r"\(y \cdot \sec^2 x = \frac{1}{\cos x} + c\)",
    r"\(x = \frac{\pi}{3}\), \(y = 0\)",
    r"\(0 = 2 + c\)",
    r"\(y = \cos x - 2\cos^2 x\)",
    r"\(y\left(\frac{\pi}{4}\right) = \frac{1}{\sqrt{2}} - 1\)",
    r"\(y'\left(\frac{\pi}{4}\right) = -2y\left(\frac{\pi}{4}\right) + \frac{1}{\sqrt{2}}\)",
    r"\(y'\left(\frac{\pi}{4}\right) + y\left(\frac{\pi}{4}\right) = -y\left(\frac{\pi}{4}\right) + \frac{1}{\sqrt{2}}\)",
    r"\(= -\left(\frac{1}{\sqrt{2}} - 1\right) + \frac{1}{\sqrt{2}}\)",
    r"\(= 1\)"))

q(23, "Integrals",
  p(r"If \(\int \frac{2x^2 + 5x + 9}{\sqrt{x^2 + x + 1}}dx = x\sqrt{x^2 + x + 1} + \alpha\sqrt{x^2 + x + 1} + \beta\log_e\left|x + \frac{1}{2} + \sqrt{x^2 + x + 1}\right| + C\), where C is the constant of integration, then \(\alpha + 2\beta\) is equal to ______ ."),
  [], {"value": 16, "tolerance": 0},
  p(r"\(\int \frac{2x^2 + 5x + 9}{\sqrt{x^2 + x + 1}}dx\)",
    r"\(\int \frac{2x^2 + 2x + 2 + 3x + 7}{\sqrt{x^2 + x + 1}}dx\)",
    r"\(2\int \sqrt{x^2 + x + 1}\,dx + \int \frac{3x + 7}{\sqrt{x^2 + x + 1}}dx\)",
    r"\(2\int \sqrt{\left(x + \frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2}\,dx + \frac{3}{2}\int \frac{2x + 1 + \frac{7}{3} \times 2 - 1}{\sqrt{x^2 + x + 1}}dx\)",
    r"\(2\left[\frac{x + \frac{1}{2}}{2}\sqrt{x^2 + x + 1} + \frac{3}{8}\ln\left|x + \frac{1}{2} + \sqrt{x^2 + x + 1}\right|\right] + \frac{3}{2} \times 2\sqrt{x^2 + x + 1} + \frac{11}{2}\ln\left|x + \frac{1}{2} + \sqrt{x^2 + x + 1}\right| + c\)",
    r"\(= x\sqrt{x^2 + x + 1} + \frac{7}{2}\sqrt{x^2 + x + 1} + \frac{25}{4}\ln\left|x + \frac{1}{2} + \sqrt{x^2 + x + 1}\right| + c\)",
    r"\(\alpha = \frac{7}{2}\), \(\beta = \frac{25}{4}\)",
    r"\(\alpha + 2\beta = \frac{7}{2} + \frac{25}{2} = 16\)"),
  note="In the source's working the bracket for 2∫√(x² + x + 1) dx is printed with the 2 dividing the whole bracket; written in the standard form here. The result is unchanged.")

at(13)

q(24, "Permutations and Combinations",
  p(r"Number of function \(f: \left\lbrace 1, 2, \ldots, 100 \right\rbrace \to \left\lbrace 0, 1 \right\rbrace\), that assign 1 to exactly one of the positive integers less than or equal to 98, is equal to ______ ."),
  [], {"value": 392, "tolerance": 0},
  p(r"\({}^{98}C_1 \cdot 2 \cdot 2 = 98 \times 4 = 392\)"))

q(25, "Three Dimensional Geometry",
  p(r"Let P the image of the point Q(7, –2, 5) in the line \(L: \frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z}{4}\) and R(5, p, q) be a point on L. Then the square of the area of \(\Delta PQR\) is ______ ."),
  [], {"value": 957, "tolerance": 0},
  p(img(25, 13, (130, 755, 490, 972), "Q(7, −2, 5) above the line L, foot of perpendicular F(2λ + 1, 3λ − 1, 4λ), image P below, R(5, p, q) on L"),
    r"\(\overrightarrow{QF} = (2\lambda - 6)\hat{i} + (3\lambda + 1)\hat{j} + (4\lambda - 5)\hat{k}\)",
    r"DR \(\vec{P} = 2\hat{i} + 3\hat{j} + 4\hat{k}\)",
    r"\(\overrightarrow{QF} \cdot \vec{P} = 0\)",
    r"\(4\lambda - 12 + 9\lambda + 3 + 16\lambda - 20 = 0\)",
    r"\(29\lambda = 29\)",
    r"\(\lambda = 1\)",
    r"F = (3, 2, 4)",
    r"P = (–1, 6, 3)",
    r"\(\frac{5 - 1}{2} = \frac{p + 1}{3} = \frac{q}{4}\)",
    r"p = 5, q = 8",
    r"R = (5, 5, 8)",
    r"\(\overrightarrow{PQ} = 8\hat{i} - 8\hat{j} + 2\hat{k}\)",
    r"\(\overrightarrow{PR} = 6\hat{i} - \hat{j} + 5\hat{k}\)",
    r"Area \(= \frac{1}{2}\left|\overrightarrow{PQ} \times \overrightarrow{PR}\right|\)",
    r"\(= \frac{1}{2}\sqrt{(38)^2 + (28)^2 + (40)^2} = \sqrt{361 + 196 + 400}\)",
    r"\((\text{Area})^2 = 957\)"))

paper.save()
