"""02 Apr 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-02-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Differential Equations",
  p(r"Let \(f : [1, \infty) \rightarrow [2, \infty)\) be a differentiable function. If \(10\int_1^x f(t)\,dt = 5x f(x) - x^5 - 9\) for all \(x \ge 1\), then the value of \(f(3)\) is:"),
  opts("22", "18", "32", "26"),
  ["C"],
  p(r"Differentiating: \(10f(x) = 5f(x) + 5x f'(x) - 5x^4\)",
    r"\(f(x) = x f'(x) - x^4\)",
    r"\(f'(x) - \frac{1}{x} f(x) = x^3\)",
    r"I.F. \(= e^{-\int \frac{1}{x}dx} = e^{-\ln x} = \frac{1}{x}\)",
    r"\(y \cdot \frac{1}{x} = \int \frac{1}{x} \cdot x^3\,dx + C\)",
    r"\(\frac{y}{x} = \frac{x^3}{3} + C\)",
    r"Putting \(x = 1\) in the given equation: \(0 = 5f(1) - 1 - 9 \Rightarrow f(1) = 2\)",
    r"\(\frac{2}{1} = \frac{1}{3} + C \Rightarrow C = \frac{5}{3}\)",
    r"\(f(x) = y = \frac{x^4}{3} + \frac{5}{3}x\)",
    r"\(\therefore f(3) = 3^3 + 5 = 32\)"),
  note="Solution corrected: the source's sign slip (C = -5/3) fixed; f(1) = 2 gives C = 5/3, and f(3) = 32 as in the source.")

q(2, "Binomial Theorem",
  p(r"If \(\sum_{r=0}^{10} \left(\frac{10^{r+1} - 1}{10^r}\right) \cdot {}^{11}C_{r+1} = \frac{\alpha^{11} - 11^{11}}{10^{10}}\), then \(\alpha\) is equal to:"),
  opts("20", "24", "15", "11"),
  ["A"],
  p(r"\(10\sum_{r=0}^{10} {}^{11}C_{r+1} - 10\sum_{r=0}^{10} {}^{11}C_{r+1}\left(\frac{1}{10}\right)^{r+1}\)",
    r"\(= 10\left[2^{11} - 1\right] - 10\left[\left(1 + \frac{1}{10}\right)^{11} - {}^{11}C_0\left(\frac{1}{10}\right)^0\right]\)",
    r"\(= 10\left[2^{11} - 1 - \left(\frac{11}{10}\right)^{11} + 1\right]\)",
    r"\(= \frac{20^{11} - 11^{11}}{10^{10}}\)",
    r"So \(\alpha = 20\)"))

at(3)

q(3, "Statistics",
  p(r"If the mean and the variance of 6, 4, a, 8, b, 12, 10, 13 are 9 and 9.25 respectively, then \(a + b + ab\) is equal to:"),
  opts("103", "105", "100", "106"),
  ["A"],
  p(r"\(\bar{x} = \frac{a + b + 53}{8} = 9 \Rightarrow a + b = 72 - 53\)",
    r"\(a + b = 19\) ...(i)",
    r"\(\sigma^2 = \frac{\sum x_i^2}{8} - \bar{x}^2 = \frac{a^2 + b^2 + 64 + 144 + 100 + 36 + 16 + 169}{8} - 9^2\)",
    r"\(\Rightarrow \frac{a^2 + b^2 + 529}{8} - 81 = 9.25\)",
    r"\(a^2 + b^2 - 119 = 74 \Rightarrow a^2 + b^2 = 193\) ...(ii)",
    r"\((a + b)^2 = 361 \Rightarrow 193 + 2ab = 361 \Rightarrow ab = 84\)",
    r"So, \(a + b + ab = 19 + 84 = 103\)"))

q(4, "Determinants",
  p(r"If the system of equations",
    r"\(2x + \lambda y + 3z = 5\)",
    r"\(3x + 2y - z = 7\)",
    r"\(4x + 5y + \mu z = 9\)",
    r"has infinitely many solutions, then \((\lambda^2 + \mu^2)\) is equal to:"),
  opts("18", "26", "22", "30"),
  ["B"],
  p(r"\(2x + \lambda y + 3z = 5\) ...(1)",
    r"\(3x + 2y - z = 7\) ...(2)",
    r"\(4x + 5y + \mu z = 9\) ...(3)",
    r"\(2(2) - (3)\), we get \(2x - y - (2 + \mu)z = 5\)",
    r"\(\therefore\) if \(\lambda = -1\) and \(-(2 + \mu) = 3\), then we get \(\infty\) solutions",
    r"\(\therefore \lambda = -1\) and \(\mu = -5\)",
    r"\(\therefore \lambda^2 + \mu^2 = 1 + 25 = 26\)"))

at(4)

q(5, "Conic Sections",
  p(r"If the length of the minor axis of an ellipse is equal to one fourth of the distance between the foci, then the eccentricity of the ellipse is:"),
  opts(r"\(\frac{3}{\sqrt{19}}\)", r"\(\frac{\sqrt{3}}{19}\)", r"\(\frac{\sqrt{5}}{7}\)", r"\(\frac{4}{\sqrt{17}}\)"),
  ["D"],
  p(r"\(2b = \frac{1}{4} \times 2ae\) & \(b^2 = a^2(1 - e^2)\)",
    r"\(\Rightarrow 4b = ae\)",
    r"\(\Rightarrow 16b^2 = a^2e^2\)",
    r"\(\Rightarrow 16a^2(1 - e^2) = a^2e^2\)",
    r"\(\Rightarrow 16 = 17e^2\)",
    r"\(\Rightarrow e = \frac{4}{\sqrt{17}}\)"))

q(6, "Relations and Functions",
  p(r"Let \(A = \left\lbrace 1, 2, 3, \ldots, 100 \right\rbrace\) and R be a relation on A such that \(R = \left\lbrace (a, b) : a = 2b + 1 \right\rbrace\). Let \((a_1, a_2), (a_2, a_3), (a_3, a_4), \ldots, (a_k, a_{k+1})\) be a sequence of k elements of R such that the second entry of an ordered pair is equal to the first entry of the next ordered pair. Then the largest integer k, for which such a sequence exists, is equal to:"),
  opts("6", "5", "7", "8"),
  ["B"],
  p(r"\(\because R = \left\lbrace (a, b) : a = 2b + 1 \right\rbrace\)",
    r"and \(R = \left\lbrace (a_1, a_2), (a_2, a_3), (a_3, a_4), \ldots, (a_k, a_{k+1}) \right\rbrace\)",
    r"here \(a_1, a_2, a_3, a_4, \ldots, a_k\) will be odd and \(a_{k+1}\) can be even as well as odd",
    r"\(\therefore\) for k to be maximum \(a_{k+1}\) will be smallest, so let \(a_{k+1} = 1\)",
    r"\(\therefore R = \left\lbrace (63, 31), (31, 15), (15, 7), (7, 3), (3, 1) \right\rbrace\)",
    r"\(\therefore k_{\max} = 5\)"))

q(7, "Straight Lines",
  p(r"Let the area of the triangle formed by a straight line \(L : x + by + c = 0\) with co-ordinate axes be 48 square units. If the perpendicular drawn from the origin to the line L makes an angle of 45° with the positive x-axis, then the value of \(b^2 + c^2\) is:"),
  opts("90", "83", "93", "97"),
  ["D"],
  p(img(7, 5, (170, 120, 400, 266), "line L meeting the axes at A and B, perpendicular OP from origin at angle π/4, OA = |c|"),
    r"\(\because\) Area \(= \frac{1}{2}|-c|\left|\frac{-c}{b}\right| = 48\)",
    r"\(\Rightarrow c^2 = 96|b|\) ...(1)",
    r"\(\because \cos\frac{\pi}{4} = \frac{OP}{|c|} \Rightarrow OP = \frac{|c|}{\sqrt{2}} = \frac{|c|}{\sqrt{1 + b^2}}\)",
    r"\(\Rightarrow b^2 = 1 \Rightarrow c^2 = 96\)",
    r"\(\therefore b^2 + c^2 = 97\)"))

at(5)

q(8, "Sequences and Series",
  p(r"The number of terms of an A.P. is even; the sum of all the odd terms is 24, the sum of all the even terms is 30 and the last term exceeds the first by \(\frac{21}{2}\). Then the number of terms which are integers in the A.P. is:"),
  opts("8", "10", "6", "4"),
  ["D"],
  p(r"Let 2n be number of terms",
    r"\(T_1 + T_3 + \ldots + T_{2n-1} = 24\) ...(1)",
    r"\(T_2 + T_4 + \ldots + T_{2n} = 30\) ...(2)",
    r"\((2) - (1) \Rightarrow nd = 6\)",
    r"& \(T_{2n} - T_1 = \frac{21}{2}\)",
    r"\(\Rightarrow T_1 + (2n - 1)d - T_1 = \frac{21}{2}\)",
    r"\(\Rightarrow 2nd - d = \frac{21}{2} \Rightarrow 12 - d = \frac{21}{2}\)",
    r"\(\Rightarrow d = 12 - \frac{21}{2} = \frac{3}{2}\)",
    r"\(nd = 6 \Rightarrow n \times \frac{3}{2} = 6 \Rightarrow n = 4\)",
    r"\(\because T_1 + T_3 + \ldots + T_{2n-1} = 24\), \(\because n = 4\)",
    r"\(\therefore T_1 + T_3 + T_5 + T_7 = 24 \Rightarrow a + 3d = 6\) \((\because d = 3/2)\)",
    r"\(\Rightarrow a = 3/2\)",
    r"\(\Rightarrow\) Only even terms (i.e. \(T_2, T_4, T_6\) & \(T_8\)) will be integers"))

at(6)

q(9, "Integrals",
  p(r"\(4\int_0^1 \left(\frac{1}{\sqrt{3 + x^2} + \sqrt{1 + x^2}}\right)dx - 3\log_e(\sqrt{3})\) is equal to:"),
  opts(r"\(2 + \sqrt{2} - \log_e(1 + \sqrt{2})\)", r"\(2 - \sqrt{2} - \log_e(1 + \sqrt{2})\)",
       r"\(2 - \sqrt{2} + \log_e(1 + \sqrt{2})\)", r"\(2 + \sqrt{2} + \log_e(1 + \sqrt{2})\)"),
  ["B"],
  p(r"Let \(A = 4\int_0^1 \frac{\sqrt{3 + x^2} - \sqrt{1 + x^2}}{2}dx\)",
    r"\(A = 2\int_0^1 \left(\sqrt{3 + x^2} - \sqrt{1 + x^2}\right)dx\)",
    r"\(A = 2\left[\frac{1}{2}x\sqrt{3 + x^2} + \frac{3}{2}\ln\left(x + \sqrt{3 + x^2}\right) - \frac{1}{2}x\sqrt{1 + x^2} - \frac{1}{2}\ln\left(x + \sqrt{1 + x^2}\right)\right]_0^1\)",
    r"\(A = 2 + 3\ln(3) - \sqrt{2} - \ln(1 + \sqrt{2}) - [3\ln\sqrt{3}]\)",
    r"\(A = 2 - \sqrt{2} - \ln(1 + \sqrt{2}) + 3\ln\sqrt{3}\)",
    r"\(A - 3\ln\sqrt{3} = 2 - \sqrt{2} - \ln(1 + \sqrt{2}) + 3\ln\sqrt{3} - 3\ln\sqrt{3} = 2 - \sqrt{2} - \ln(1 + \sqrt{2})\)"))

q(10, "Probability",
  p(r"Given three identical bags each containing 10 balls, whose colours are as follows:",
    r"<table><tr><th></th><th>Red</th><th>Blue</th><th>Green</th></tr>"
    r"<tr><td>Bag I</td><td>3</td><td>2</td><td>5</td></tr>"
    r"<tr><td>Bag II</td><td>4</td><td>3</td><td>3</td></tr>"
    r"<tr><td>Bag III</td><td>5</td><td>1</td><td>4</td></tr></table>",
    r"A person chooses a bag at random and takes out a ball. If the ball is Red, the probability that it is from bag I is p and if the ball is Green, the probability that it is from bag III is q, then the value of \(\left(\frac{1}{p} + \frac{1}{q}\right)\) is:"),
  opts("9", "8", "7", "6"),
  ["C"],
  p(r"A : Drawn ball is Red",
    r"\(E_1\) : Bag I is selected; \(P(E_1) = 1/3\), \(\therefore P(A/E_1) = 3/10\)",
    r"\(E_2\) : Bag II is selected; \(P(E_2) = 1/3\), \(\therefore P(A/E_2) = 4/10\)",
    r"\(E_3\) : Bag III is selected; \(P(E_3) = 1/3\), \(\therefore P(A/E_3) = 5/10\)",
    r"\(\therefore p = P\left(\frac{E_1}{A}\right) = \frac{\frac{1}{3} \times \frac{3}{10}}{\frac{1}{3} \times \frac{3}{10} + \frac{1}{3} \times \frac{4}{10} + \frac{1}{3} \times \frac{5}{10}} = \frac{3}{3 + 4 + 5} = \frac{1}{4}\)",
    r"Similarly \(q = \frac{\frac{1}{3} \times \frac{4}{10}}{\frac{1}{3} \times \frac{5}{10} + \frac{1}{3} \times \frac{3}{10} + \frac{1}{3} \times \frac{4}{10}} = \frac{4}{5 + 3 + 4} = \frac{1}{3}\)",
    r"\(\therefore \frac{1}{p} + \frac{1}{q} = 7\)"))

at(7)

q(11, "Relations and Functions",
  p(r"If the domain of the function \(f(x) = \frac{1}{\sqrt{10 + 3x - x^2}} + \frac{1}{\sqrt{x + |x|}}\) is \((a, b)\), then \((1 + a)^2 + b^2\) is equal to:"),
  opts("30", "25", "26", "29"),
  ["C"],
  p(r"\(3x + 10 - x^2 \gt 0\) & \(x + |x| \gt 0\)",
    r"\(\Rightarrow x^2 - 3x - 10 \lt 0 \Rightarrow (x - 5)(x + 2) \lt 0 \Rightarrow -2 \lt x \lt 5\)",
    r"For \(x + |x| \gt 0\): if \(x \ge 0\): \(2x \gt 0 \Rightarrow x \gt 0\); if \(x \lt 0\): \(x - x \gt 0 \Rightarrow 0 \gt 0\), \(x \in \phi\)",
    r"So \(x \in (0, 5)\)",
    r"\(\Rightarrow a = 0, b = 5\)",
    r"\(\Rightarrow (1 + a)^2 + b^2 = 1 + 25 = 26\)"))

q(12, "Three Dimensional Geometry",
  p(r"The line \(L_1\) is parallel to the vector \(\vec{a} = -3\hat{i} + 2\hat{j} + 4\hat{k}\) and passes through the point \((7, 6, 2)\) and the line \(L_2\) is parallel to the vector \(\vec{b} = 2\hat{i} + \hat{j} + 3\hat{k}\) and passes through the point \((5, 3, 4)\). The shortest distance between the lines \(L_1\) and \(L_2\) is:"),
  opts(r"\(\frac{21}{\sqrt{38}}\)", r"\(\frac{23}{\sqrt{38}}\)", r"\(\frac{21}{\sqrt{57}}\)", r"\(\frac{23}{\sqrt{57}}\)"),
  ["B"],
  p(r"Required shortest distance \(= \left|\frac{\overrightarrow{AB} \cdot (\vec{p} \times \vec{q})}{|\vec{p} \times \vec{q}|}\right|\) ...(1)",
    r"\(\because \overrightarrow{AB} = 2\hat{i} + 3\hat{j} - 2\hat{k}\) and \(\vec{p} \times \vec{q} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -3 & 2 & 4 \\ 2 & 1 & 3 \end{vmatrix} = 2\hat{i} + 17\hat{j} - 7\hat{k}\)",
    r"\(\therefore\) From (1), reqd. distance \(= \left|\frac{4 + 51 + 14}{\sqrt{4 + 289 + 49}}\right| = \left|\frac{69}{\sqrt{342}}\right| = \left|\frac{3 \times 23}{3\sqrt{38}}\right| = \frac{23}{\sqrt{38}}\)"))

at(8)

q(13, "Trigonometric Functions",
  p(r"If \(\theta \in \left[-\frac{7\pi}{6}, \frac{4\pi}{3}\right]\), then the number of solutions of \(\sqrt{3}\,\text{cosec}^2\theta - 2(\sqrt{3} - 1)\,\text{cosec}\,\theta - 4 = 0\), is equal to:"),
  opts("10", "7", "6", "8"),
  ["C"],
  p(r"\(\because \sqrt{3}\,\text{cosec}^2\theta - 2\sqrt{3}\,\text{cosec}\,\theta + 2\,\text{cosec}\,\theta - 4 = 0\)",
    r"\(\sqrt{3}\,\text{cosec}\,\theta(\text{cosec}\,\theta - 2) + 2(\text{cosec}\,\theta - 2) = 0\)",
    r"\(\Rightarrow \text{cosec}\,\theta = 2\) or \(\text{cosec}\,\theta = -\frac{2}{\sqrt{3}}\)",
    r"\(\sin\theta = \frac{1}{2}\) or \(\sin\theta = -\frac{\sqrt{3}}{2}\)",
    r"\(\because \theta \in \left[-\frac{7\pi}{6}, \frac{4\pi}{3}\right]\): \(\sin\theta = \frac{1}{2}\) gives 3 solutions and \(\sin\theta = -\frac{\sqrt{3}}{2}\) gives 3 solutions",
    r"\(\therefore\) Total no. of solutions = 6"))

q(14, "Three Dimensional Geometry",
  p(r"If the image of the point \(P(1, 0, 3)\) in the line joining the points \(A(4, 7, 1)\) and \(B(3, 5, 3)\) is \(Q(\alpha, \beta, \gamma)\), then \(\alpha + \beta + \gamma\) is equal to:"),
  opts("13", r"\(\frac{47}{3}\)", "18", r"\(\frac{46}{3}\)"),
  ["D"],
  p(img(14, 8, (145, 1028, 700, 1246), "P(1, 0, 3) and its image Q(α, β, γ) in line AB, with foot of perpendicular R"),
    r"AB : \(\frac{x - 4}{1} = \frac{y - 7}{2} = \frac{z - 1}{-2} = \lambda\)",
    r"\(\because R(\lambda + 4, 2\lambda + 7, -2\lambda + 1)\)",
    r"\(\because PR \perp\) line AB",
    r"\(\therefore (\lambda + 3)(1) + (2\lambda + 7)(2) + (-2\lambda - 2)(-2) = 0\)",
    r"\(9\lambda + 21 = 0 \Rightarrow \lambda = -7/3\)",
    r"\(\therefore R\left(\frac{5}{3}, \frac{7}{3}, \frac{17}{3}\right)\)",
    r"\(\therefore \frac{\alpha + 1}{2} = \frac{5}{3}\), \(\frac{\beta + 0}{2} = \frac{7}{3}\); \(\frac{\gamma + 3}{2} = \frac{17}{3}\)",
    r"\(\therefore \alpha = \frac{7}{3}\), \(\beta = \frac{14}{3}\) and \(\gamma = \frac{25}{3}\)",
    r"\(\therefore \alpha + \beta + \gamma = \frac{46}{3}\)"))

at(9)

q(15, "Limits and Derivatives",
  p(r"If \(\lim_{x \to 0} \frac{\cos(2x) + a\cos(4x) - b}{x^4}\) is finite, then \((a + b)\) is equal to:"),
  opts("-1", r"\(\frac{3}{4}\)", r"\(\frac{1}{2}\)", "0"),
  ["C"],
  p(r"Let \(L = \lim_{x \to 0} \frac{\cos 2x + a\cos 4x - b}{x^4}\)",
    r"\(= \lim_{x \to 0} \frac{\left(1 - \frac{(2x)^2}{2!} + \frac{(2x)^4}{4!} \ldots\right) + a\left(1 - \frac{(4x)^2}{2!} + \frac{(4x)^4}{4!} \ldots\right) - b}{x^4}\)",
    r"\(= \lim_{x \to 0} \frac{(1 + a - b) + x^2(-2 - 8a) + x^4\left(\frac{2}{3} + \frac{32a}{3}\right) + \ldots}{x^4}\)",
    r"For L to exist: \(1 + a - b = 0\) and \(-2 - 8a = 0\)",
    r"\(a - b = -1\) and \(a = -\frac{1}{4}\)",
    r"\(\therefore b = \frac{3}{4}\)",
    r"\(\Rightarrow a + b = \frac{1}{2}\)"))

q(16, "Conic Sections",
  p(r"Let the point P of the focal chord PQ of the parabola \(y^2 = 16x\) be \((1, -4)\). If the focus of the parabola divides the chord PQ in the ratio m : n, \(\gcd(m, n) = 1\), then \(m^2 + n^2\) is equal to:"),
  opts("26", "10", "17", "37"),
  ["C"],
  p(img(16, 10, (170, 117, 420, 330), "parabola y² = 16x with focal chord PQ through S(4, 0), P(1, −4)"),
    r"\(\because 2at = -4\) and \(a = 4\)",
    r"\(\therefore t = -\frac{1}{2}\)",
    r"\(\therefore Q(t_1) \equiv Q(4t_1^2, 8t_1)\) \([t_1 = 2]\) \(\equiv Q(16, 16)\)",
    r"S(4, 0) divides P(1, −4) and Q(16, 16) in the ratio k : 1",
    r"\(4 = \frac{16k + 1}{k + 1} \Rightarrow 4k + 4 = 16k + 1\)",
    r"\(\Rightarrow 3 = 12k \therefore k = \frac{1}{4}\)",
    r"\(\therefore PS : SQ \equiv \frac{1}{4} : 1 \equiv 1 : 4\)",
    r"\(\therefore m^2 + n^2 = 1 + 16 = 17\)"))

q(17, "Integrals",
  p(r"Let \((a, b)\) be the point of intersection of the curve \(x^2 = 2y\) and the straight line \(y - 2x - 6 = 0\) in the second quadrant. Then the integral \(I = \int_a^b \frac{9x^2}{1 + 5^x}dx\) is equal to:"),
  opts("21", "24", "27", "18"),
  ["B"],
  p(r"On solving \(x^2 = 2y\) and the line \(y - 2x - 6 = 0\) we get \((-2, 2)\) and \((6, 18)\), but since the point of intersection is in second quadrant \(\therefore (a, b) \equiv (-2, 2)\)",
    r"\(\therefore I = \int_{-2}^{2} \frac{9x^2}{1 + 5^x}dx\) ...(i)",
    r"\(= \int_{-2}^{2} \frac{9(0 - x)^2}{1 + 5^{0 - x}}dx = \int_{-2}^{2} \frac{9x^2}{1 + 5^{-x}}dx\)",
    r"\(I = \int_{-2}^{2} \frac{9x^2 5^x}{1 + 5^x}dx\) ...(ii)",
    r"(i) + (ii): \(2I = \int_{-2}^{2} \frac{9x^2(1 + 5^x)}{1 + 5^x}dx\)",
    r"\(2I = 2\int_0^2 9x^2\,dx\)",
    r"\(I = \frac{9}{3}(8) = 24\)"))

at(11)

q(18, "Permutations and Combinations",
  p(r"The number of ways, in which the letters A, B, C, D, E can be placed in the 8 boxes of the figure below so that no row remains empty and at most one letter can be placed in a box is:",
    img(18, 11, (305, 455, 445, 558), "grid of 8 boxes in three rows: 3 boxes in row 1, 3 in row 2, 2 in row 3")),
  opts("840", "5880", "5760", "960"),
  ["C"],
  p(r"<table><tr><th>\(R_1\)</th><th>\(R_2\)</th><th>\(R_3\)</th></tr>"
    r"<tr><td>3</td><td>1</td><td>1</td></tr>"
    r"<tr><td>2</td><td>2</td><td>1</td></tr>"
    r"<tr><td>2</td><td>1</td><td>2</td></tr>"
    r"<tr><td>1</td><td>3</td><td>1</td></tr>"
    r"<tr><td>1</td><td>2</td><td>2</td></tr></table>",
    r"\(({}^3C_3 \times {}^3C_1 \times {}^2C_1 + {}^3C_2 \cdot {}^3C_2 \cdot {}^2C_1 + {}^3C_2 \cdot {}^3C_1 \cdot {}^2C_2 + {}^3C_1 \cdot {}^3C_3 \cdot {}^2C_1 + {}^3C_1 \cdot {}^3C_2 \cdot {}^2C_2)\,5!\)",
    r"\(= (6 + 18 + 9 + 6 + 9)\,5! = 48 \times 120 = 5760\)"))

q(19, "Matrices",
  p(r"Let A be a 3 × 3 real matrix such that \(A^2(A - 2I) - 4(A - I) = O\), where I and O are the identity and null matrices, respectively. If \(A^5 = \alpha A^2 + \beta A + \gamma I\), where \(\alpha\), \(\beta\) and \(\gamma\) are real constants, then \(\alpha + \beta + \gamma\) is equal to:"),
  opts("4", "76", "20", "12"),
  ["D"],
  p(r"\(A^2(A - 2I) - 4(A - I) = 0\)",
    r"\(A^3 - 2A^2 - 4A + 4I = 0\)",
    r"\(\Rightarrow A^3 = 2A^2 + 4A - 4I\)",
    r"\(\Rightarrow A^4 = 2A^3 + 4A^2 - 4A = 2(2A^2 + 4A - 4I) + 4A^2 - 4A\)",
    r"\(A^4 = 8A^2 + 4A - 8I\)",
    r"\(\therefore A^5 = 8A^3 + 4A^2 - 8A = 8(2A^2 + 4A - 4I) + 4A^2 - 8A = 20A^2 + 24A - 32I\)",
    r"\(\therefore \alpha = 20, \beta = 24, \gamma = -32\)",
    r"\(\therefore \alpha + \beta + \gamma = 12\)"))

at(12)

q(20, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} - 3\hat{j} + \hat{k}\), \(\vec{b} = 3\hat{i} + 2\hat{j} + 5\hat{k}\) and a vector \(\vec{c}\) be such that \((\vec{a} - \vec{c}) \times \vec{b} = -18\hat{i} - 3\hat{j} + 12\hat{k}\) and \(\vec{a} \cdot \vec{c} = 3\). If \(\vec{b} \times \vec{c} = \vec{d}\), then \(|\vec{a} \cdot \vec{d}|\) is equal to:"),
  opts("9", "12", "18", "15"),
  ["D"],
  p(r"\(\because \vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -3 & 1 \\ 3 & 2 & 5 \end{vmatrix} = \hat{i}(-17) - \hat{j}(7) + \hat{k}(13) = -17\hat{i} - 7\hat{j} + 13\hat{k}\)",
    r"\(\because (\vec{a} - \vec{c}) \times \vec{b} = -18\hat{i} - 3\hat{j} + 12\hat{k}\)",
    r"\(\Rightarrow \vec{a} \times \vec{b} - \vec{c} \times \vec{b} = -18\hat{i} - 3\hat{j} + 12\hat{k}\)",
    r"\(\therefore \vec{b} \times \vec{c} = -\hat{i} + 4\hat{j} - \hat{k} = \vec{d}\)",
    r"\(\therefore |\vec{a} \cdot \vec{d}| = |-2 - 12 - 1| = 15\)"))

q(21, "Sequences and Series",
  p(r"If the sum of the first 10 terms of the series \(\frac{4 \cdot 1}{1 + 4 \cdot 1^4} + \frac{4 \cdot 2}{1 + 4 \cdot 2^4} + \frac{4 \cdot 3}{1 + 4 \cdot 3^4} + \ldots\) is \(\frac{m}{n}\), where \(\gcd(m, n) = 1\), then \(m + n\) is equal to ______."),
  [], {"value": 441, "tolerance": 0},
  p(r"\(\because T_n = \frac{4n}{1 + 4n^4} = \frac{4n}{(2n^2 + 1)^2 - 4n^2} = \frac{4n}{(2n^2 + 1 + 2n)(2n^2 + 1 - 2n)}\)",
    r"\(= \frac{1}{2n^2 - 2n + 1} - \frac{1}{2n^2 + 2n + 1}\)",
    r"\(\therefore \sum_{n=1}^{10} T_n = \left(\frac{1}{1} - \frac{1}{5}\right) + \left(\frac{1}{5} - \frac{1}{13}\right) + \left(\frac{1}{13} - \frac{1}{25}\right) + \ldots + \left(\frac{1}{181} - \frac{1}{221}\right)\)",
    r"\(\therefore \sum_{n=1}^{10} T_n = 1 - \frac{1}{221} = \frac{220}{221} = \frac{m}{n}\)",
    r"\(\therefore m + n = 441\)"))

at(13)

q(22, "Inverse Trigonometric Functions",
  p(r"If \(y = \cos\left(\frac{\pi}{3} + \cos^{-1}\frac{x}{2}\right)\), then \((x - y)^2 + 3y^2\) is equal to ______."),
  [], {"value": 3, "tolerance": 0},
  p(r"\(\because y = \cos\left(\frac{\pi}{3} + \cos^{-1}\left(\frac{x}{2}\right)\right) = \left(\cos\frac{\pi}{3}\right)\left(\frac{x}{2}\right) - \left(\sin\frac{\pi}{3}\right)\sqrt{1 - \frac{x^2}{4}}\)",
    r"\(\Rightarrow y = \frac{x}{4} - \frac{\sqrt{3}}{2} \cdot \frac{\sqrt{4 - x^2}}{2} \Rightarrow (4y - x)^2 = 3(4 - x^2)\)",
    r"\(16y^2 - 8xy + x^2 = 12 - 3x^2\)",
    r"\(\Rightarrow 4x^2 - 8xy + 16y^2 = 12\)",
    r"\(x^2 - 2xy + y^2 + 3y^2 = 3\)",
    r"\(\Rightarrow (x - y)^2 + 3y^2 = 3\)"))

q(23, "Complex Numbers and Quadratic Equations",
  p(r"If the set of all \(a \in \mathbb{R} - \left\lbrace 1 \right\rbrace\), for which the roots of the equation \((1 - a)x^2 + 2(a - 3)x + 9 = 0\) are positive is \((-\infty, -\alpha] \cup [\beta, \gamma)\), then \(2\alpha + \beta + \gamma\) is equal to ______."),
  [], {"value": 7, "tolerance": 0},
  p(r"\((1 - a)x^2 + 2(a - 3)x + 9 = 0\)",
    r"Let \(f(x) = (1 - a)x^2 + 2(a - 3)x + 9\) \(\therefore f(0) \gt 0\)",
    img(23, 13, (535, 758, 740, 930), "upward parabolas f(x) with both roots on the positive x-axis"),
    r"For roots to be positive: (i) \(f(0) \gt 0\) (ii) \(D \ge 0\) (iii) \(-\frac{b}{2a} \gt 0\) (iv) coefficient of \(x^2 \gt 0\)",
    r"(i) \(f(0) \gt 0\)",
    r"& (ii) \(D \ge 0 \Rightarrow 4(a - 3)^2 - 4 \times (1 - a) \times 9 \ge 0\)",
    r"\((a - 3)^2 - 9(1 - a) \ge 0 \Rightarrow a^2 + 3a \ge 0 \Rightarrow a(a + 3) \ge 0 \Rightarrow a \in (-\infty, -3] \cup [0, \infty)\)",
    r"(iii) \(-\frac{b}{2a} \gt 0 \Rightarrow \frac{2(a - 3)}{2(a - 1)} \gt 0 \Rightarrow a \in (-\infty, 1) \cup (3, \infty)\)",
    r"(iv) \(1 - a \gt 0 \Rightarrow a \lt 1\)",
    r"\(\therefore\) (i) \(\cap\) (ii) \(\cap\) (iii) \(\cap\) (iv) \(\Rightarrow a \in (-\infty, -3] \cup [0, 1)\)",
    r"\(\therefore \alpha = 3, \beta = 0\) and \(\gamma = 1\)",
    r"\(\therefore 2\alpha + \beta + \gamma = 7\)"))

at(14)

q(24, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\frac{dy}{dx} + 2y\sec^2 x = 2\sec^2 x + 3\tan x \sec^2 x\) such that \(y(0) = \frac{5}{4}\). Then \(12\left(y\left(\frac{\pi}{4}\right) - e^{-2}\right)\) is equal to ______."),
  [], {"value": 21, "tolerance": 0},
  p(r"\(\frac{dy}{dx} + Py = Q \Rightarrow y \cdot e^{\int P dx} = \int Q e^{\int P dx}dx\)",
    r"\(y \cdot e^{\int 2\sec^2 x\,dx} = \int (2\sec^2 x + 3\tan x \sec^2 x)\,e^{2\tan x}dx\)",
    r"\(y \cdot e^{2\tan x} = \int (2 + 3\tan x)\,e^{2\tan x}\sec^2 x\,dx\)",
    r"put \(2\tan x = t \Rightarrow 2\sec^2 x\,dx = dt\)",
    r"\(= \int \left(2 + 3 \cdot \frac{t}{2}\right)e^t \frac{dt}{2} = \frac{1}{4}\int (4 + 3t)e^t dt\)",
    r"\(= \frac{1}{4}\left\lbrace (4 + 3t)e^t - \int 3e^t dt \right\rbrace = \frac{1}{4}(4 + 3t)e^t - \frac{3}{4}e^t + C\)",
    r"\(= \frac{1}{4}(4 + 6\tan x)e^{2\tan x} - \frac{3}{4}e^{2\tan x} + C = \frac{1}{4}(4 + 6\tan x - 3)e^{2\tan x} + C\)",
    r"\(\Rightarrow y \cdot e^{2\tan x} = \frac{(1 + 6\tan x)e^{2\tan x}}{4} + C\)",
    r"\(\frac{5}{4} = \frac{1}{4} + C \Rightarrow C = 1\)",
    r"So \(y\left(\frac{\pi}{4}\right)e^2 = \frac{7}{4}e^2 + 1\)",
    r"\(y\left(\frac{\pi}{4}\right) = \frac{7}{4} + \frac{1}{e^2}\)",
    r"\(12\left(y\left(\frac{\pi}{4}\right) - \frac{1}{e^2}\right) = 21\)"))

at(15)

q(25, "Straight Lines",
  p(r"Let \(A(4, -2)\), \(B(1, 1)\) and \(C(9, -3)\) be the vertices of a triangle ABC. Then the maximum area of the parallelogram AFDE, formed with vertices D, E and F on the sides BC, CA and AB of the triangle ABC respectively, is ______."),
  [], {"value": 3, "tolerance": 0},
  p(img(25, 15, (195, 280, 500, 482), "triangle ABC with parallelogram AFDE inscribed, AF = x along AB and AE = y along AC"),
    r"Let AF = x and AE = y",
    r"Let area of parallelogram AFDE = \(\Delta\)",
    r"\(\therefore \Delta = xy\sin A\) ...(1)",
    r"\(\because \frac{x}{c} = \frac{b - y}{b} \Rightarrow x = \frac{c}{b}(b - y)\)",
    r"\(\therefore \Delta = \frac{c}{b}(y)(b - y)\sin A\)",
    r"\(\therefore \Delta_{\max}\) will be at \(y = b/2\)",
    r"\(\therefore \Delta_{\max} = \frac{c}{b} \times \frac{b}{2} \times \frac{b}{2} \times \sin A = \frac{bc}{4}\sin A\)",
    r"\(\because a = BC = \sqrt{64 + 16} = 4\sqrt{5}\), \(b = CA = \sqrt{25 + 1} = \sqrt{26}\), \(c = AB = \sqrt{9 + 9} = \sqrt{18}\)",
    r"\(\because \cos A = \frac{b^2 + c^2 - a^2}{2bc} = \frac{26 + 18 - 80}{2\sqrt{26}\sqrt{18}} = \frac{-3}{\sqrt{13}}\)",
    r"\(\therefore \sin A = \frac{2}{\sqrt{13}}\) \(\therefore \Delta_{\max} = \frac{bc}{4}\sin A = 3\)"))

paper.save()
