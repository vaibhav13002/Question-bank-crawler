"""22 Jan 2026 Shift 2, Maths (Q1-Q25), from Career Point's whole-paper PDF (Maths on pages 1-15)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-22-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Probability",
  p("Let n be the number obtained on rolling a fair die. If the probability that the system",
    r"\(x - ny + z = 6\)", r"\(x + (n - 2)y + (n + 1)z = 8\)", r"\((n - 1)y + z = 1\)",
    r"has a unique solution is \(\frac{k}{6}\), then the sum of k and all possible values of n is :"),
  opts("21", "24", "20", "22"),
  ["D"],
  p(r"\(\begin{vmatrix} 1 & -n & 1 \\ 1 & (n - 2) & n + 1 \\ 0 & n - 1 & 1 \end{vmatrix} \ne 0\)",
    r"\(\Rightarrow n^2 - 3n + 2 \ne 0 \Rightarrow n \ne 1, 2\)",
    "for unique solution n = 3, 4, 5, 6",
    r"P (probability when system of equations has unique solution) \(= \frac{4}{6}\), so k = 4",
    "Now required sum = 4 + (3 + 4 + 5 + 6) = 22"))

q(2, "Statistics",
  p(r"If the mean deviation about the median of the numbers k, 2k, 3k, ..., 1000k is 500, then \(k^2\) is equal to :"),
  opts("16", "4", "1", "9"),
  ["B"],
  p(r"\(\because\) median \(= \frac{1001k}{2} = X_M\)",
    r"\(\therefore\) mean deviation about median \(= \frac{\sum|X_i - X_M|}{n} = \frac{2\left(\frac{k}{2} + \frac{3k}{2} + \frac{5k}{2} + \ldots \text{500 terms}\right)}{1000}\)",
    r"\(= \frac{2 \cdot \frac{k}{2}(500)^2}{1000} = \frac{500k}{2} = 500\) (given)",
    r"\(\therefore k = 2\), \(k^2 = 4\)"))

at(2)

q(3, "Relations and Functions",
  p(r"The number of elements in the relation \(R = \lbrace (x, y) : 4x^2 + y^2 \lt 52, x, y \in \mathbb{Z}\rbrace\) is"),
  opts("77", "89", "67", "86"),
  ["A"],
  p(r"x = 0: y = 0, &plusmn;1, ..., &plusmn;7 \(\rightarrow 1 \times 15 = 15\)",
    r"x = &plusmn;1: y = 0, &plusmn;1, ..., &plusmn;6 \(\rightarrow 2 \times 13 = 26\)",
    r"x = &plusmn;2: y = 0, &plusmn;1, ..., &plusmn;5 \(\rightarrow 2 \times 11 = 22\)",
    r"x = &plusmn;3: y = 0, &plusmn;1, &plusmn;2, &plusmn;3 \(\rightarrow 2 \times 7 = 14\)",
    "Number of elements = 77"))

q(4, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S = \lbrace z \in \mathbb{C} : 4z^2 + \bar{z} = 0\rbrace\). Then \(\sum_{z \in S}|z|^2\) is equal to :"),
  opts(r"\(\frac{3}{16}\)", r"\(\frac{7}{64}\)", r"\(\frac{1}{16}\)", r"\(\frac{5}{64}\)"),
  ["A"],
  p(r"let \(z = x + iy\): \(4(x + iy)^2 + x - iy = 0\)",
    r"\(4x^2 - 4y^2 + x = 0\) &amp; \(y(8x - 1) = 0 \Rightarrow y = 0\) or \(x = \frac{1}{8}\)",
    r"If \(y = 0\): \(4x^2 + x = 0 \Rightarrow x = 0, -\frac{1}{4}\); \(|z_1|^2 = 0\), \(|z_2|^2 = \frac{1}{16}\)",
    r"If \(x = \frac{1}{8}\): \(4 \times \frac{1}{64} - 4y^2 + \frac{1}{8} = 0 \Rightarrow 4y^2 = \frac{3}{16} \Rightarrow y = \pm\frac{\sqrt{3}}{8}\)",
    r"\(z_3, z_4 = \frac{1}{8} \pm \frac{\sqrt{3}}{8}i\), \(|z_3|^2 = |z_4|^2 = \frac{1}{64} + \frac{3}{64} = \frac{1}{16}\)",
    r"\(\therefore \sum|z_i|^2 = 0 + \frac{1}{16} + \frac{1}{16} + \frac{1}{16} = \frac{3}{16}\)"))

at(3)

q(5, "Limits and Derivatives",
  p(r"If \(\lim_{x \to 0}\frac{e^{(a - 1)x} + 2\cos bx + (c - 2)e^{-x}}{x\cos x - \log_e(1 + x)} = 2\), then \(a^2 + b^2 + c^2\) is equal to :"),
  opts("5", "3", "7", "9"),
  ["C"],
  p(r"\(\lim_{x \to 0}\frac{\left(1 + (a - 1)x + \frac{(a - 1)^2x^2}{2!}\right) + 2\left(1 - \frac{b^2x^2}{2!}\right) + (c - 2)\left(1 - x + \frac{x^2}{2!}\right)}{x\left(1 - \frac{x^2}{2!}\right) - \left(x - \frac{x^2}{2} \ldots\right)} = 2\)",
    r"\(\lim_{x \to 0}\frac{(1 + 2 + c - 2) + x(a - 1 - c + 2) + x^2\left(\frac{(a - 1)^2}{2} - b^2 + \frac{c - 2}{2}\right)}{\frac{x^2}{2} - \frac{x^3}{2!} + \ldots} = 2\)",
    r"For which \(c + 1 = 0 \Rightarrow c = -1\); \(a - c + 1 = 0 \Rightarrow a = -2\)",
    r"\(\frac{(a - 1)^2}{2} - b^2 + \frac{c - 2}{2} = 1 \Rightarrow \frac{9}{2} - b^2 - \frac{3}{2} = 1 \Rightarrow b^2 = 2\)",
    r"\(a^2 + b^2 + c^2 = 4 + 2 + 1 = 7\)"))

q(6, "Differential Equations",
  p(r"If \(y = y(x)\) satisfies the differential equation \(16\left(\sqrt{x + 9\sqrt{x}}\right)\left(4 + \sqrt{9 + \sqrt{x}}\right)\cos y\,dy = (1 + 2\sin y)\,dx\), \(x > 0\) and \(y(256) = \frac{\pi}{2}\), \(y(49) = \alpha\), then \(2\sin\alpha\) is equal to :"),
  opts(r"\(2\sqrt{2} - 1\)", r"\(2\left(\sqrt{2} - 1\right)\)", r"\(3\left(\sqrt{2} - 1\right)\)", r"\(\sqrt{2} - 1\)"),
  [],
  p(r"Provided equation is wrong. In the place of \(\sqrt{x + 9\sqrt{x}}\), \(\sqrt{x\sqrt{x} + 9x}\) should be there.",
    r"\(\int\frac{\cos y}{1 + 2\sin y}dy = \int\frac{dx}{16\left(\sqrt{x\sqrt{x} + 9x}\right)\left(4 + \sqrt{9 + \sqrt{x}}\right)}\)",
    r"\(4 + \sqrt{9 + \sqrt{x}} = t\), \(\frac{1}{2\sqrt{9 + \sqrt{x}}} \times \frac{dx}{2\sqrt{x}} = dt\)",
    r"\(\frac{1}{2}\ln|1 + 2\sin y| = \int\frac{4\,dt}{16t} + C = \frac{1}{4}\ln\left|4 + \sqrt{9 + \sqrt{x}}\right| + C\)",
    r"Substituting \(\left(256, \frac{\pi}{2}\right)\): \(\frac{1}{2}\ln 3 = \frac{1}{2}\ln 3 + C\), C = 0",
    r"Substituting \((49, \alpha)\): \(\frac{1}{2}\ln(2\sin\alpha + 1) = \frac{1}{4}\ln 8\)",
    r"\(\ln(2\sin\alpha + 1) = \ln 2\sqrt{2} \Rightarrow 2\sin\alpha = 2\sqrt{2} - 1\)"),
  status="DROPPED",
  note="Dropped by JEE: the equation as printed is wrong; with √(x√x + 9x) the answer would be option (1).")

at(4)

q(7, "Straight Lines",
  p("Among the statements",
    "<strong>(S1) :</strong> If A(5, &ndash;1) and B(&ndash;2, 3) are two vertices of a triangle, whose orthocentre is (0, 0), then its third vertex is (&ndash;4, &ndash;7) and",
    r"<strong>(S2) :</strong> If positive numbers 2a, b, c are three consecutive terms of an A.P., then the lines \(ax + by + c = 0\) are concurrent at (2, &ndash;2),"),
  opts("Only (S1) is correct", "Only (S2) is correct", "Both are incorrect", "Both are correct"),
  ["D"],
  p("Solution of statement-1",
    r"\(m_{AO} \cdot m_{BC} = -1\)",
    img(7, 4, (220, 1180, 562, 1360), "triangle with A(5, -1), B(-2, 3), C(h, k) and orthocentre O"),
    r"\(\Rightarrow 5h - k + 13 = 0\)",
    r"&amp; \(m_{AB} \cdot m_{OC} = -1\) ....(1) \(\Rightarrow 4k = 7h\) ....(2)",
    "third vertex is (&ndash;4, &ndash;7) ∴ Statement 1 is correct.",
    r"Solution of statement-2: 2a, b, c \(\rightarrow\) A.P. \(\Rightarrow b = \frac{2a + c}{2} \Rightarrow 2a - 2b + c = 0\)",
    r"\(\because\) lines \(ax + by + c = 0\) are concurrent then \(\frac{x}{2} = \frac{y}{-2} = \frac{1}{1}\) \(\Rightarrow x = 2\) and \(y = -2\)",
    r"\(\therefore\) Point of concurrency is (2, &ndash;2). \(\therefore\) Statement 2 is correct."))

at(5)

q(8, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} - \hat{j} + \hat{k}\) and \(\vec{b} = \lambda\hat{j} + 2\hat{k}\), \(\lambda \in \mathbb{Z}\) be two vectors. Let \(\vec{c} = \vec{a} \times \vec{b}\) and \(\vec{d}\) be a vector of magnitude 2 in yz-plane. If \(|\vec{c}| = \sqrt{53}\), then the maximum possible value of \((\vec{c} \cdot \vec{d})^2\) is equal to :"),
  opts("26", "104", "208", "52"),
  ["C"],
  p(r"\(\vec{c} = \vec{a} \times \vec{b} = (-2 - \lambda)\hat{i} - 4\hat{j} + 2\lambda\hat{k}\)",
    r"\(|\vec{c}| = \sqrt{53} \Rightarrow 5\lambda^2 + 4\lambda - 33 = 0 \Rightarrow \lambda = 2.2\) or \(-3 \Rightarrow \lambda = -3\)",
    r"\(\vec{c} = \hat{i} - 4\hat{j} - 6\hat{k}\)",
    r"let \(\vec{d} = y\hat{j} + z\hat{k}\), \(|\vec{d}| = 2 \Rightarrow y^2 + z^2 = 4\)",
    r"\((\vec{c} \cdot \vec{d})^2 = (4y + 6z)^2 \le \left(\sqrt{4^2 + 6^2} \times \sqrt{y^2 + z^2}\right)^2 \le 208\)"))

at(6)

q(9, "Determinants",
  p(r"If \(X = \begin{bmatrix} x \\ y \\ z \end{bmatrix}\) is a solution of the system of equations AX = B, where \(\operatorname{adj}A = \begin{bmatrix} 4 & 2 & 2 \\ -5 & 0 & 5 \\ 1 & -2 & 3 \end{bmatrix}\) and \(B = \begin{bmatrix} 4 \\ 0 \\ 2 \end{bmatrix}\), then |x + y + z| is equal to :"),
  opts("3", r"\(\frac{3}{2}\)", "1", "2"),
  ["D"],
  p(r"\(X = A^{-1}B = \left(\frac{\operatorname{adj}A}{|A|}\right)B\), \(|A| = \pm\sqrt{|\operatorname{adj}A|} = \pm 10\)",
    r"\(= \pm\frac{1}{10}\begin{pmatrix} 4 & 2 & 2 \\ -5 & 0 & 5 \\ 1 & -2 & 3 \end{pmatrix}\begin{pmatrix} 4 \\ 0 \\ 2 \end{pmatrix} = \pm\frac{1}{10}\begin{pmatrix} 20 \\ -10 \\ 10 \end{pmatrix} = \pm\begin{pmatrix} 2 \\ -1 \\ 1 \end{pmatrix}\)",
    r"\(\therefore |x + y + z| = 2\)"))

q(10, "Three Dimensional Geometry",
  p(r"Let L be the line \(\frac{x + 1}{2} = \frac{y + 1}{3} = \frac{z + 3}{6}\) and let S be the set of all points (a, b, c) on L, whose distance from the line \(\frac{x + 1}{2} = \frac{y + 1}{3} = \frac{z - 9}{0}\) along the line L is 7. Then \(\sum_{(a,b,c) \in S}(a + b + c)\) is equal to :"),
  opts("34", "28", "40", "6"),
  ["A"],
  p(r"M is the point of intersection of the two lines",
    r"\(\Rightarrow 2\lambda - 1 = 2\mu - 1, 3\lambda - 1 = 3\mu - 1, 6\lambda - 3 = 9 \Rightarrow \lambda = 2 = \mu\)",
    r"\(\Rightarrow M(3, 5, 9)\)",
    r"Now let point P be \((2K - 1, 3K - 1, 6K - 3)\) on L such that PM = 7",
    r"\(\Rightarrow \sqrt{(2K - 4)^2 + (3K - 6)^2 + (6K - 12)^2} = 7\)",
    r"\(\Rightarrow 49K^2 + 196 - 196K = 49 \Rightarrow K^2 - 4K + 3 = 0 \Rightarrow K = 1, 3\)",
    "So points P &amp; Q are (1, 2, 3) &amp; (5, 8, 15)",
    "So sum of all co-ordinates of P &amp; Q = 34"))

at(7)

q(11, "Conic Sections",
  p(r"Let \(P\left(10, 2\sqrt{15}\right)\) be a point on the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\), whose foci are S and S'. If the length of its latus rectum is 8, then the square of the area of \(\Delta PSS'\) is equal to :"),
  opts("4200", "900", "1462", "2700"),
  ["D"],
  p(r"\(\frac{100}{a^2} - \frac{60}{b^2} = 1\) .....(1)",
    r"\(\because\) length of latus rectum = 8: \(\frac{2b^2}{a} = 8 \Rightarrow \frac{b^2}{a} = 4\) .....(2)",
    r"From (1) &amp; (2): \(\frac{100}{a^2} - \frac{60}{4a} = 1 \Rightarrow 4a^2 + 60a - 400 = 0 \Rightarrow a^2 + 15a - 100 = 0\)",
    r"\(a = 5\) &amp; \(-20\) (rejected) \(\Rightarrow b = \sqrt{20}\)",
    r"\(\therefore\) Hyperbola is \(\frac{x^2}{25} - \frac{y^2}{20} = 1\)",
    r"\(\therefore\) Focal length \(S_1S_2 = 2ae = 2 \cdot 5 \cdot \sqrt{1 + \frac{4}{5}} = 6\sqrt{5}\)",
    r"\(\therefore\) Area of \(\Delta PS_1S_2 = \frac{1}{2} \cdot 6\sqrt{5} \cdot 2\sqrt{15} = 30\sqrt{3} = A\)",
    r"\(\therefore A^2 = 2700\)"))

q(12, "Application of Integrals",
  p(r"The area of the region \(A = \lbrace (x, y) : 4x^2 + y^2 \le 8\ \text{and}\ y^2 \le 4x\rbrace\) is :"),
  opts(r"\(\frac{\pi}{2} + 2\)", r"\(\pi + \frac{2}{3}\)", r"\(\pi + 4\)", r"\(\frac{\pi}{2} + \frac{1}{3}\)"),
  ["B"],
  p(img(12, 7, (185, 1140, 452, 1390), "ellipse 4x^2 + y^2 = 8 and parabola y^2 = 4x meeting at (1, ±2)"),
    r"\(A = 2\int_0^1 2\sqrt{x}\,dx + 2\int_1^{\sqrt{2}}\sqrt{8 - 4x^2}\,dx\)",
    r"\(= \frac{8}{3}\left(x^{3/2}\right)_0^1 + 4\int_1^{\sqrt{2}}\sqrt{2 - x^2}\,dx\)",
    r"\(= \frac{8}{3} + 4 \times \frac{1}{2}\left[x\sqrt{2 - x^2} + 2\sin^{-1}\left(\frac{x}{\sqrt{2}}\right)\right]_1^{\sqrt{2}}\)",
    r"\(= \frac{8}{3} + 2\left[2 \times \frac{\pi}{2} - 1 - 2 \times \frac{\pi}{4}\right] = \frac{8}{3} + 2\pi - 2 - \pi = \pi + \frac{2}{3}\) sq. units"))

at(8)

q(13, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta\) be the roots of the quadratic equation \(12x^2 - 20x + 3\lambda = 0\), \(\lambda \in \mathbb{Z}\). If \(\frac{1}{2} \le |\beta - \alpha| \le \frac{3}{2}\), then the sum of all possible values of \(\lambda\) is :"),
  opts("6", "1", "3", "4"),
  ["C"],
  p(r"\(\frac{1}{4} \le |\alpha - \beta|^2 \le \frac{9}{4}\)",
    r"\(\frac{1}{4} \le (\alpha + \beta)^2 - 4\alpha\beta \le \frac{9}{4}\)",
    r"\(\frac{1}{4} \le \frac{25}{9} - 4 \times \frac{\lambda}{4} \le \frac{9}{4}\)",
    r"\(-\frac{91}{36} \le -\lambda \le -\frac{19}{36}\)",
    r"\(\frac{19}{36} \le \lambda \le \frac{91}{36}\)",
    r"\(\lambda = 1, 2\), Sum = 3"))

q(14, "Relations and Functions",
  p(r"Let the domain of the function \(f(x) = \log_3\log_5\left(7 - \log_2\left(x^2 - 10x + 85\right)\right) + \sin^{-1}\left(\left|\frac{3x - 7}{17 - x}\right|\right)\) be \((\alpha, \beta]\). Then \(\alpha + \beta\) is equal to :"),
  opts("10", "12", "9", "8"),
  ["C"],
  p(r"Let \(x^2 - 10x + 85 = \lambda\). Domain for first term:",
    r"\(\lambda > 0\) ....(1); \(7 - \log_2\lambda > 0 \Rightarrow \lambda \lt 2^7\) ....(2); \(\log_5(7 - \log_2\lambda) > 0 \Rightarrow \lambda \lt 2^6\) ....(3)",
    r"\(\therefore 0 \lt x^2 - 10x + 85 \lt 64 \Rightarrow x \in (3, 7)\) ....(A)",
    r"&amp; domain for second term \(-1 \le \frac{3x - 7}{x - 17} \le 1 \Rightarrow x \in [-5, 6]\) ....(B)",
    "From (A) &amp; (B), domain of function will be (3, 6]",
    r"\(\Rightarrow \alpha = 3, \beta = 6 \Rightarrow \alpha + \beta = 9\)"))

at(9)

q(15, "Continuity and Differentiability",
  p(r"Let [&bull;] denote the greatest integer function, and let \(f(x) = \min\lbrace\sqrt{2}x, x^2\rbrace\). Let \(S = \lbrace x \in (-2, 2) :\) the function \(g(x) = |x|\left[x^2\right]\) is discontinuous at x\(\rbrace\). Then \(\sum_{x \in S}f(x)\) equals :"),
  opts(r"\(2 - \sqrt{2}\)", r"\(2\sqrt{6} - 3\sqrt{2}\)", r"\(1 - \sqrt{2}\)", r"\(\sqrt{6} - 2\sqrt{2}\)"),
  ["C"],
  p(r"points of discontinuity of g(x) in (&ndash;2, 2) are \(\left(\pm 1, \pm\sqrt{2}, \pm\sqrt{3}\right)\)",
    r"\(\therefore S = \lbrace -1, 1, -\sqrt{2}, \sqrt{2}, -\sqrt{3}, \sqrt{3}\rbrace\)",
    r"\(\therefore \sum_{x \in S}f(x) = -\sqrt{2} + 1 - 2 + 2 - \sqrt{6} + \sqrt{6} = 1 - \sqrt{2}\)"))

q(16, "Conic Sections",
  p(r"Let S and S' be the foci of the ellipse \(\frac{x^2}{25} + \frac{y^2}{9} = 1\) and \(P(\alpha, \beta)\) be a point on the ellipse in the first quadrant. If \((SP)^2 + (S'P)^2 - SP \cdot S'P = 37\), then \(\alpha^2 + \beta^2\) is equal to :"),
  opts("15", "11", "17", "13"),
  ["D"],
  p(r"\(\because\) P lies on ellipse \(\Rightarrow \frac{\alpha^2}{25} + \frac{\beta^2}{9} = 1\)",
    r"\(\because PS + PS' = 2a \Rightarrow PS + PS' = 10\)",
    r"\((PS + PS')^2 - 3PS \cdot PS' = 37 \Rightarrow 100 - 3PS \cdot PS' = 37 \Rightarrow PS \cdot PS' = 21\)",
    r"\(\because PS\) &amp; \(PS'\) are \(\left(5 \pm \frac{4}{5}\alpha\right)\) \(\therefore PS \cdot PS' = 25 - \frac{16}{25}\alpha^2 = 21\)",
    r"\(\alpha^2 = \frac{25}{4} \Rightarrow \alpha = \frac{5}{2}\) (\(-\frac{5}{2}\) rejected) \(\therefore \beta^2 = \frac{27}{4}\)",
    r"\(\therefore \alpha^2 + \beta^2 = \frac{52}{4} = 13\)"))

at(10)

q(17, "Conic Sections",
  p(r"Let the locus of the mid-point of the chord through the origin O of the parabola \(y^2 = 4x\) be the curve S. Let P be any point on S. Then the locus of the point, which internally divides OP in the ratio 3 : 1, is :"),
  opts(r"\(3y^2 = 2x\)", r"\(2y^2 = 3x\)", r"\(3x^2 = 2y\)", r"\(2x^2 = 3y\)"),
  ["B"],
  p(r"Locus of mid point of OQ: \(M(h, k) \Rightarrow h = \frac{t^2}{2}, k = t \Rightarrow k^2 = 2h \Rightarrow y^2 = 2x\)",
    img(17, 10, (185, 830, 432, 1050), "chord OQ of y^2 = 4x with Q(t^2, 2t) and midpoint M(h, k)"),
    r"S : \(y^2 = 2x\)",
    img(17, 10, (185, 1120, 432, 1320), "R dividing OP in ratio 3 : 1, with P(t^2/2, t) on S"),
    r"R(h, k) \(\Rightarrow h = \frac{3t^2/2}{4}, k = \frac{3t}{4}\)",
    r"\(t^2 = \frac{8h}{3}, t = \frac{4k}{3} \Rightarrow \frac{16k^2}{9} = \frac{8h}{3} \Rightarrow 2k^2 = 3h\)",
    r"Locus of R : \(2y^2 = 3x\)"))

at(11)

q(18, "Relations and Functions",
  p(r"Let \(f(x) = [x]^2 - [x + 3] - 3\), \(x \in \mathbb{R}\) where [&bull;] is the greatest integer function. Then"),
  opts(r"\(f(x) > 0\) only for \(x \in [4, \infty)\)", r"\(f(x) \lt 0\) only for \(x \in [-1, 3)\)",
       r"\(\int_0^2 f(x)\,dx = -6\)", r"\(f(x) = 0\) for finitely many values of x."),
  ["B"],
  p(r"\(f(x) = [x]^2 - [x] - 6 = ([x] + 2)([x] - 3)\)",
    r"(1) \(f(x) > 0 \Rightarrow [x] \in (-\infty, -2) \cup (3, \infty) \Rightarrow x \in (-\infty, -2) \cup [4, \infty)\)",
    r"(2) \(f(x) \lt 0 \Rightarrow [x] \in (-2, 3) \Rightarrow x \in [-1, 3)\); option (2) is correct",
    r"(3) \(\int_0^2 f(x)\,dx = \int_0^1(0 - 0 - 6)dx + \int_1^2(1 - 1 - 6)dx = -6 - 6 = -12\)",
    r"(4) \(f(x) = 0 \Rightarrow [x] = 3\) or \([x] = -2\): infinitely many solutions"))

q(19, "Sequences and Series",
  p(r"Let f and g be functions satisfying \(f(x + y) = f(x)f(y)\), \(f(1) = 7\) and \(g(x + y) = g(xy)\), \(g(1) = 1\), for all \(x, y \in \mathbb{N}\). If \(\sum_{x=1}^{n}\left(\frac{f(x)}{g(x)}\right) = 19607\), then n is equal to :"),
  opts("7", "5", "6", "4"),
  ["B"],
  p(r"\(f(x + y) = f(x) \cdot f(y) \Rightarrow f(x) = a^x\); \(f(1) = 7 \Rightarrow a = 7\). So \(f(x) = 7^x\)",
    r"\(g(x + y) = g(xy)\) (put y = 1) \(\Rightarrow g(x + 1) = g(x)\), so \(g(1) = g(2) = \ldots = g(n) = 1\)",
    r"\(\sum_{x=1}^{n}\frac{7^x}{1} = 19607 \Rightarrow 7\left(\frac{7^n - 1}{7 - 1}\right) = 19607\)",
    r"\(7^n - 1 = \frac{6}{7} \times 19607 \Rightarrow 7^n = 16807 \Rightarrow n = 5\)"))

at(12)

q(20, "Binomial Theorem",
  p(r"Let \(C_r\) denote the coefficient of \(x^r\) in the binomial expansion of \((1 + x)^n\), \(n \in \mathbb{N}\), \(0 \le r \le n\). If \(P_n = C_0 - C_1 + \frac{2^2}{3}C_2 - \frac{2^3}{4}C_3 + \ldots + \frac{(-2)^n}{n + 1}C_n\), then the value of \(\sum_{n=1}^{25}\frac{1}{P_{2n}}\) equals."),
  opts("580", "525", "650", "675"),
  ["D"],
  p(r"\(P_n = \sum_{r=0}^{n}\frac{{}^nC_r(-2)^r}{r + 1} = \sum_{r=0}^{n}\frac{1}{(n + 1)}{}^{n+1}C_{r+1}(-2)^r\)",
    r"\(= \frac{-1}{2(n + 1)}\sum_{r=0}^{n}{}^{n+1}C_{r+1}(-2)^{r+1} = \frac{-1}{2(n + 1)}\left[(1 - 2)^{n+1} - 1\right]\)",
    r"\(P_n = \frac{1}{2(n + 1)}\left[1 - (-1)^{n+1}\right]\)",
    r"\(P_{2n} = \frac{1}{2(2n + 1)}\left[1 - (-1)^{2n+1}\right] = \frac{1}{2n + 1}\)",
    r"\(\sum_{n=1}^{25}\frac{1}{P_{2n}} = \sum_{n=1}^{25}(2n + 1) = 3 + 5 + \ldots + 51 = \frac{25}{2}[51 + 3] = 675\)"))

at(13)

q(21, "Vector Algebra",
  p(r"Let a vector \(\vec{a} = \sqrt{2}\hat{i} - \hat{j} + \lambda\hat{k}\), \(\lambda > 0\), make an obtuse angle with the vector \(\vec{b} = -\lambda^2\hat{i} + 4\sqrt{2}\hat{j} + 4\sqrt{2}\hat{k}\) and an angle \(\theta\), \(\frac{\pi}{6} \lt \theta \lt \frac{\pi}{2}\), with the positive z-axis. If the set of all possible values of \(\lambda\) is \((\alpha, \beta) - \lbrace\gamma\rbrace\), then \(\alpha + \beta + \gamma\) is equal to ______."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\frac{\vec{a} \cdot \hat{k}}{|\vec{a}|} = \cos\theta \Rightarrow \frac{\lambda}{\sqrt{3 + \lambda^2}} = \cos\theta\)",
    r"\(\Rightarrow 0 \lt \frac{\lambda}{\sqrt{3 + \lambda^2}} \lt \frac{\sqrt{3}}{2} \Rightarrow \lambda > 0\) &amp; \(4\lambda^2 \lt 9 + 3\lambda^2 \Rightarrow \lambda^2 \lt 9\)",
    r"\(\Rightarrow \lambda \in (0, 3)\) ....(1)",
    r"\(\vec{a} \cdot \vec{b} \lt 0 \Rightarrow -\sqrt{2}\lambda^2 - 4\sqrt{2} + 4\sqrt{2}\lambda \lt 0 \Rightarrow \lambda^2 - 4\lambda + 4 > 0 \Rightarrow (\lambda - 2)^2 > 0\)",
    r"\(\Rightarrow \lambda \ne 2\) ....(2)",
    r"from (1) &amp; (2) \(\lambda \in (0, 3) - \lbrace 2\rbrace\)",
    r"\(\therefore \alpha = 0, \beta = 3, \gamma = 2 \Rightarrow \alpha + \beta + \gamma = 5\)"))

q(22, "Integrals",
  p(r"Let [&bull;] be the greatest integer function. If \(\alpha = \int_0^{64}\left(x^{1/3} - \left[x^{1/3}\right]\right)dx\), then \(\frac{1}{\pi}\int_0^{\alpha\pi}\left(\frac{\sin^2\theta}{\sin^6\theta + \cos^6\theta}\right)d\theta\) is equal to ______."),
  [], {"value": 36, "tolerance": 0},
  p(r"\(\because \int_0^{64}x^{1/3}dx = \frac{3}{4}\left[x^{4/3}\right]_0^{64} = 192\) &amp;",
    r"\(\int_0^{64}\left[x^{1/3}\right]dx = \int_0^1\left[x^{1/3}\right]dx + \int_1^8\left[x^{1/3}\right]dx + \int_8^{27}\left[x^{1/3}\right]dx + \int_{27}^{64}\left[x^{1/3}\right]dx = 156\)",
    r"So \(\alpha = 192 - 156 = 36\)",
    r"Now \(E = \frac{1}{\pi}\int_0^{36\pi}\frac{\sin^2\theta}{\sin^6\theta + \cos^6\theta}d\theta = \frac{36}{\pi}\int_0^{\pi}\frac{\sin^2\theta}{\sin^6\theta + \cos^6\theta}d\theta = \frac{36 \cdot 2}{\pi}\int_0^{\pi/2}\frac{\sin^2\theta\,d\theta}{\sin^6\theta + \cos^6\theta}\)",
    r"Let \(J = \int_0^{\pi/2}\frac{\sin^2\theta}{\sin^6\theta + \cos^6\theta}d\theta\) ....(1); applying King, \(J = \int_0^{\pi/2}\frac{\cos^2\theta}{\sin^6\theta + \cos^6\theta}d\theta\) ....(2)",
    r"Now \(2J = \int_0^{\pi/2}\frac{1}{\sin^6\theta + \cos^6\theta}d\theta\) (add (1) &amp; (2)) \(= \int_0^{\pi/2}\frac{\sec^6\theta}{\tan^6\theta + 1}d\theta\)",
    r"\(= \int_0^{\infty}\frac{\left(1 + \lambda^2\right)}{\lambda^4 - \lambda^2 + 1}d\lambda = \int_0^{\infty}\frac{1 + \frac{1}{\lambda^2}}{\lambda^2 - 1 + \frac{1}{\lambda^2}}d\lambda = \pi\)",
    r"\(\Rightarrow J = \frac{\pi}{2} \Rightarrow E = \frac{36 \cdot 2}{\pi} \times J = 36\)"))

at(14)

q(23, "Trigonometric Functions",
  p(r"Let \(\cos(\alpha + \beta) = -\frac{1}{10}\) and \(\sin(\alpha - \beta) = \frac{3}{8}\), where \(0 \lt \alpha \lt \frac{\pi}{3}\) and \(0 \lt \beta \lt \frac{\pi}{4}\). If \(\tan 2\alpha = \frac{3\left(1 - r\sqrt{5}\right)}{\sqrt{11}\left(s + \sqrt{5}\right)}\), \(r, s \in \mathbb{N}\), then r + s is equal to ______."),
  [], {"value": 20, "tolerance": 0},
  p(r"\(\tan 2\alpha = \tan[(\alpha + \beta) + (\alpha - \beta)] = \frac{\tan(\alpha + \beta) + \tan(\alpha - \beta)}{1 - \tan(\alpha + \beta) \cdot \tan(\alpha - \beta)}\)",
    r"\(\tan 2\alpha = \frac{\left(-\sqrt{99} + \frac{3}{\sqrt{55}}\right)}{1 + \left(\sqrt{99}\right)\left(\frac{3}{\sqrt{55}}\right)} = \frac{-3\sqrt{11} + \frac{3}{\sqrt{5} \times \sqrt{11}}}{1 + \frac{9\sqrt{11}}{\sqrt{5} \times \sqrt{11}}}\)",
    r"\(\tan 2\alpha = \frac{3\left(1 - 11\sqrt{5}\right)}{\sqrt{11}\left(9 + \sqrt{5}\right)}\)",
    r"\(r = 11, s = 9\), \(r + s = 20\)"))

at(15)

q(24, "Sequences and Series",
  p(r"Suppose a, b, c are in A.P. and \(a^2, 2b^2, c^2\) are in G.P. If \(a \lt b \lt c\) and \(a + b + c = 1\), then \(9\left(a^2 + b^2 + c^2\right)\) is equal to ______."),
  [], {"value": 9, "tolerance": 0},
  p(r"\(a = b - d, c = b + d \Rightarrow b = \frac{1}{3}\)",
    r"\(\Rightarrow 4b^4 = a^2c^2 = [(b - d)(b + d)]^2\)",
    r"\(\Rightarrow \frac{4}{81} = \left(\frac{1}{9} - d^2\right)^2 \Rightarrow \left(\frac{1}{9} - d^2\right) = \pm\frac{2}{9}\)",
    r"\(d^2 = 1/3 \Rightarrow d = +\frac{1}{\sqrt{3}}\) (as a &lt; b &lt; c)",
    r"\(\therefore 9\left(a^2 + b^2 + c^2\right) = 9\left[\left(\frac{1}{3} - \frac{1}{\sqrt{3}}\right)^2 + \left(\frac{1}{3}\right)^2 + \left(\frac{1}{3} + \frac{1}{\sqrt{3}}\right)^2\right] = 9\left[\frac{1}{3} + \frac{2}{3}\right] = 3 + 6 = 9\)"))

q(25, "Permutations and Combinations",
  p(r"Let S be the set of the first 11 natural numbers. Then the number of elements in \(A = \lbrace B \subseteq S : n(B) \ge 2\) and the product of all elements of B is even\(\rbrace\) is ______."),
  [], {"value": 1979, "tolerance": 0},
  p(r"\(S = \lbrace 1, 2, 3, \ldots, 11\rbrace\); n(B) &ge; 2 &amp; product of all elements in B is even",
    r"n(B) = 2 \(\Rightarrow {}^{11}C_2 - {}^6C_2\); n(B) = 3 \(\Rightarrow {}^{11}C_3 - {}^6C_3\); ...; n(B) = 6 \(\Rightarrow {}^{11}C_6 - {}^6C_6\); n(B) = 7 \(\Rightarrow {}^{11}C_7\); ...; n(B) = 11 \(\Rightarrow {}^{11}C_{11}\)",
    r"\(\therefore\) number of set B \(= \sum_{r=2}^{11}{}^{11}C_r - \sum_{r=2}^{6}{}^6C_r = 2^{11} - (12) - \left(2^6 - 7\right) = 2048 - 64 - 5 = 1979\)",
    "<strong>Alternate Solution :</strong>",
    r"Total subsets \(= 2^{11}\); No. of subsets having odd terms only \(= 2^6\) (It has null set also)",
    "No. of subsets having one term only &amp; also having even terms = 5",
    r"Req. ways \(= 2^{11} - 2^6 - 5 = 1979\)"))


paper.save()
