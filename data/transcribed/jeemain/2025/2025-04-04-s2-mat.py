"""4 Apr 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-04-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Relations and Functions",
  p(r"Let \(A = \{-3, -2, -1, 0, 1, 2, 3\}\) and R be a relation on A defined by xRy if and only if \(2x - y \in \{0, 1\}\). Let \(\ell\) be the number of elements in R. Let m and n be the minimum number of elements required to be added in R to make it reflexive and symmetric relations, respectively. Then \(\ell + m + n\) is equal to:"),
  opts("18", "17", "16", "15"),
  ["B"],
  p(r"Let \(A = \{-3, -2, -1, 0, 1, 2, 3\}\)",
    r"\(xRy \Rightarrow 2x - y \in \{0, 1\}\)",
    r"\(\therefore R = \{(0, 0), (0, -1), (1, 1), (1, 2), (2, 3), (-1, -2), (-1, -3)\}\)",
    r"\(\ell = 7\)",
    r"For reflexive, \((-1, -1), (2, 2), (3, 3), (-3, -3), (-2, -2)\) must be added \(\therefore m = 5\)",
    r"For symmetric, \((-1, 0), (3, 2), (2, 1), (-2, -1), (-3, -1)\) must be added \(\therefore n = 5\)",
    r"\(\therefore \ell + m + n = 7 + 5 + 5 = 17\)"))

q(2, "Application of Integrals",
  p(r"A line passing through the point A \((-2, 0)\), touches the parabola P : \(y^2 = x - 2\) at the point B in the first quadrant. The area, of the region bounded by the line AB, parabola P and the x-axis, is:"),
  opts(r"\(\frac{7}{3}\)", r"\(\frac{8}{3}\)", "3", "2"),
  ["B"],
  p(r"Let \(x - 2 = X\)",
    r"\(y^2 = X\)",
    r"Point \(A' = (-4, 0)\)",
    img(2, 2, (170, 1000, 520, 1240), "Parabola y^2 = X with the tangent from A'(-4, 0) touching it at B(4, y1); the enclosed region is shaded"),
    r"\(y_1^2 = 4\)",
    r"\(y_1 = 2\)",
    r"Area = Area of triangle A'CB \(-\) Area of parabola of 0 to C (2/3 of area of OCBD)",
    r"\(= \frac{1}{2} \times 8 \times 2 - \frac{2}{3} \times 4 \times 2 = \frac{8}{3}\)"))

at(3)

q(3, "Conic Sections",
  p(r"Let for two distinct values of p the lines \(y = x + p\) touch the ellipse \(E : \frac{x^2}{4^2} + \frac{y^2}{3^2} = 1\) at the points A and B. Let the line \(y = x\) intersect E at the points C and D. Then the area of the quadrilateral ABCD is equal to:"),
  opts("24", "48", "20", "36"),
  ["A"],
  p(r"\(p = \pm\sqrt{16 \times 1 + 9} = \pm 5\)",
    r"\(y = x \pm 5\)",
    r"\(\frac{xx_1}{16} + \frac{yy_1}{9} = 1\)",
    r"\(-x + y = 5\)",
    r"\(\frac{x_1}{-16} = \frac{y_1}{9} = \frac{1}{5}\)",
    r"\(x_1 = -\frac{16}{5}, y_1 = \frac{9}{5}\)",
    r"\(A = \left(-\frac{16}{5}, \frac{9}{5}\right)\)",
    r"Similarly \(B = \left(\frac{16}{5}, -\frac{9}{5}\right)\)",
    r"For C & D \(\rightarrow \frac{x^2}{16} + \frac{x^2}{9} = 1\)",
    r"\(25x^2 = 144\)",
    r"\(x = \pm\frac{12}{5}\)",
    r"\(C\left(\frac{12}{5}, \frac{12}{5}\right)\) & \(D\left(-\frac{12}{5}, -\frac{12}{5}\right)\)",
    r"It must be ACBD not ABCD",
    img(3, 3, (495, 455, 1045, 810), "Ellipse with tangent lines y = x + 5 and y = x - 5 touching at A and B, and the line y = x cutting it at C and D"),
    r"\(\frac{1}{2}\left|\begin{matrix} \frac{12}{5} & -\frac{16}{5} & -\frac{12}{5} & \frac{16}{5} & \frac{12}{5} \\ \frac{12}{5} & \frac{9}{5} & -\frac{12}{5} & -\frac{9}{5} & \frac{12}{5} \end{matrix}\right|\)",
    r"\(\frac{1}{2}\left[\frac{108 + 192 + 192 + 108 + 108 + 192 + 192 + 108}{25}\right]\)",
    r"\(\frac{1}{50} \times (1200) = 24\)",
    r"Ans. 1 But Quadrilateral is not ABCD its ACBD."),
  note="The source's working points out that the quadrilateral in the order A, B, C, D is not simple; it is ACBD. The area, 24, is unaffected."
)

at(4)

q(4, "Matrices",
  p(r"Let the matrix \(A = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}\) satisfy \(A^n = A^{n-2} + A^2 - I\) for \(n \ge 3\). Then the sum of all the elements of \(A^{50}\) is:"),
  opts("39", "44", "52", "53"),
  ["D"],
  p(r"\(A = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{bmatrix}\)",
    r"\(A^3 = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}\)",
    r"\(A^4 = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 2 & 0 & 1 \end{bmatrix}\)",
    r"\(A^6 = \begin{bmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 3 & 0 & 1 \end{bmatrix}\)",
    r"\(A^{50} = \begin{bmatrix} 1 & 0 & 0 \\ 25 & 1 & 0 \\ 25 & 0 & 1 \end{bmatrix}\)",
    r"Sum of all elements is 53.",
    r"or \(A^n - A^{n-2} = A^2 - I\)",
    r"\(A^{50} - A^{48} = A^2 - I\)",
    r"\(A^{48} - A^{46} = A^2 - I\)",
    r"\(A^{46} - A^{44} = A^2 - I\)",
    r"\(\vdots\)",
    r"\(A^4 - A^2 = A^2 - I\)",
    r"\(A^{50} = 25A^2 - 24I\)",
    r"\(A^{50} = 25\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{bmatrix} - 24\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}\)",
    r"\(A^{50} = \begin{bmatrix} 1 & 0 & 0 \\ 25 & 1 & 0 \\ 25 & 0 & 1 \end{bmatrix}\)",
    r"Sum of all elements is 53."))

q(5, "Binomial Theorem",
  p(r"If \(1^2 \cdot ({}^{15}C_1) + 2^2 \cdot ({}^{15}C_2) + 3^2 \cdot ({}^{15}C_3) + \ldots + 15^2 \cdot ({}^{15}C_{15}) = 2^m \cdot 3^n \cdot 5^k\), where \(m, n, k \in \mathbb{N}\), then \(m + n + k\) is equal to:"),
  opts("18", "21", "20", "19"),
  ["D"],
  p(r"\(S = \sum_{r=1}^{15} r^2\,{}^{15}C_r = \sum_{r=1}^{15} r^2 \cdot \frac{15}{r} \cdot {}^{14}C_{r-1}\)",
    r"\(= 15\sum_{r=1}^{15} ((r - 1) + 1)\,{}^{14}C_{r-1}\)",
    r"\(= 15\sum_{r=2}^{15} (r - 1) \cdot \frac{14}{r - 1} \cdot {}^{13}C_{r-2} + 15 \cdot \sum_{r=1}^{15} {}^{14}C_{r-1}\)",
    r"\(= 15 \cdot 14 \cdot 2^{13} + 15 \cdot 2^{14}\)",
    r"\(= 3 \cdot 5 \cdot 2 \cdot 7 \cdot 2^{13} + 3 \cdot 5 \cdot 2^{14}\)",
    r"\(= 3 \cdot 5 \cdot 7 \cdot 2^{14} + 3 \cdot 5 \cdot 2^{14}\)",
    r"\(= 3 \cdot 5 \cdot 2^{14}(7 + 1)\)",
    r"\(= 3^1 \cdot 5^1 \cdot 2^{17} = 2^{17} \cdot 3^1 \cdot 5^1\)",
    r"\(\therefore m + n + k = 17 + 1 + 1 = 19\)"))

at(5)

q(6, "Conic Sections",
  p(r"The axis of a parabola is the line \(y = x\) and its vertex and focus are in the first quadrant at distances \(\sqrt{2}\) and \(2\sqrt{2}\) units from the origin, respectively. If the point \((1, k)\) lies on the parabola, then a possible value of k is:"),
  opts("3", "4", "8", "9"),
  ["D"],
  p(r"\(y = x\) is axis & distances of vertex & focus from origin are \(\sqrt{2}\) & \(2\sqrt{2}\) respectively.",
    r"\(OV = \sqrt{2}\)",
    img(6, 5, (185, 540, 425, 730), "Parabola with axis y = x, vertex V(1, 1) and focus S(2, 2), and the point P on it"),
    r"\(V(r\cos\theta, r\sin\theta)\)",
    r"\(V(1, 1), S(2, 2)\)",
    r"equation of directrix is \(x + y + \lambda = 0\); at O, \(\lambda = 0\), so \(x + y = 0\)",
    r"\(P(1, k)\) lies on parabola",
    r"\(\therefore SP = PM\)",
    r"\(\sqrt{(2 - 1)^2 + (2 - k)^2} = \left|\frac{1 + k}{\sqrt{2}}\right|\)",
    r"\(1 + 4 - 4k + k^2 = \frac{1 + k^2 + 2k}{2}\)",
    r"\(10 - 8k + 2k^2 = k^2 + 2k + 1\)",
    r"\(k^2 - 10k + 9 = 0\)",
    r"\(k = 1\) and \(9\)."))

q(7, "Sequences and Series",
  p(r"If the sum of the first 20 terms of the series \(\frac{4 \cdot 1}{4 + 3 \cdot 1^2 + 1^4} + \frac{4 \cdot 2}{4 + 3 \cdot 2^2 + 2^4} + \frac{4 \cdot 3}{4 + 3 \cdot 3^2 + 3^4} + \frac{4 \cdot 4}{4 + 3 \cdot 4^2 + 4^4} + \ldots\) is \(\frac{m}{n}\), where m and n are coprime, then \(m + n\) is equal to:"),
  opts("420", "421", "423", "422"),
  ["B"],
  p(r"Here \(t_n = \frac{4n}{4 + 3n^2 + n^4}\)",
    r"\(= 2 \times \frac{2n}{(n^2 + 2)^2 - n^2} = 2 \times \frac{2n}{(n^2 + 2 + n)(n^2 + 2 - n)}\)",
    r"\(= 2\left[\frac{1}{n^2 - n + 2} - \frac{1}{n^2 + n + 2}\right]\)",
    r"\(T_1 = 2\left[\frac{1}{2} - \frac{1}{4}\right]\)",
    r"\(T_2 = 2\left[\frac{1}{4} - \frac{1}{8}\right]\)",
    r"\(T_3 = 2\left[\frac{1}{8} - \frac{1}{14}\right]\)",
    r"\(T_4 = 2\left[\frac{1}{14} - \frac{1}{22}\right]\)",
    r"\(T_{20} = 2\left[\frac{1}{382} - \frac{1}{422}\right]\)",
    r"\(\therefore S_{20} = 2\left[\frac{1}{2} - \frac{1}{422}\right] = \frac{420}{422} = \frac{210}{211} = \frac{m}{n}\)",
    r"Then \(m + n = 421\)"))

at(6)

q(8, "Relations and Functions",
  p(r"Let the domains of the functions \(f(x) = \log_4 \log_3 \log_7 (8 - \log_2(x^2 + 4x + 5))\) and \(g(x) = \sin^{-1}\left(\frac{7x + 10}{x - 2}\right)\) be \((\alpha, \beta)\) and \([\gamma, \delta]\), respectively. Then \(\alpha^2 + \beta^2 + \gamma^2 + \delta^2\) is equal to:"),
  opts("14", "15", "16", "13"),
  ["B"],
  p(r"\(f(x) = \log_4(\log_3(\log_7(8 - \log_2((x + 2)^2 + 1))))\)",
    r"\(\log_3(\log_7(8 - \log_2((x + 2)^2 + 1))) \gt 0\)",
    r"\(\log_7(8 - \log_2((x + 2)^2 + 1)) \gt 1\)",
    r"\(8 - \log_2((x + 2)^2 + 1) \gt 7^1\)",
    r"\(\log_2((x + 2)^2 + 1) \lt 1\)",
    r"\((x + 2)^2 + 1 \lt 2\)",
    r"\((x + 2)^2 - 1 \lt 0\)",
    r"\((x + 3)(x + 1) \lt 0\)",
    r"\(x \in (-3, -1) \equiv (\alpha, \beta)\)",
    r"& \(-1 \le \frac{7x + 10}{x - 2} \le 1\)",
    r"\(\frac{8x + 8}{x - 2} \ge 0\) & \(\frac{6x + 12}{x - 2} \le 0\)",
    r"\(x \in [-2, 1] \equiv [\gamma, \delta]\)",
    r"\(\alpha^2 + \beta^2 + \gamma^2 + \delta^2 = 9 + 1 + 4 + 1 = 15\) Ans."))

at(7)

q(9, "Differential Equations",
  p(r"If a curve \(y = y(x)\) passes through the point \(\left(1, \frac{\pi}{2}\right)\) and satisfies the differential equation \((7x^4\cot y - e^x\,\text{cosec}\,y)\frac{dx}{dy} = x^5\), \(x \ge 1\), then at \(x = 2\), the value of \(\cos y\) is:"),
  opts(r"\(\frac{2e^2 + e}{128}\)", r"\(\frac{2e^2 - e}{128}\)", r"\(\frac{2e^2 + e}{64}\)", r"\(\frac{2e^2 - e}{64}\)"),
  ["B"],
  p(r"\((7x^4\cot y - e^x\,\text{cosec}\,y)\frac{dx}{dy} = x^5\)",
    r"\(\frac{dy}{dx} = \frac{7}{x}\cot y - \frac{e^x}{x^5}\,\text{cosec}\,y\)",
    r"\(\sin y\frac{dy}{dx} - \frac{7}{x}\cos y = \frac{-e^x}{x^5}\)",
    r"\(-\cos y = t\)",
    r"\(\sin y\frac{dy}{dx} = \frac{dt}{dx}\)",
    r"\(\frac{dt}{dx} + \frac{7}{x}t = -\frac{e^x}{x^5}\)",
    r"I.F. \(= e^{\int \frac{7}{x}dx} = e^{7\ln x} = x^7\)",
    r"Sol. \(t \cdot x^7 = -\int x^2 e^x\,dx\)",
    r"\(-\cos y \cdot x^7 = -\left[x^2e^x - 2xe^x + 2e^x\right] + c\)",
    r"put \(x = 1, y = \frac{\pi}{2}\): \(0 = -[e] + c \Rightarrow c = e\)",
    r"put \(\cos y \cdot x^7 = \left[x^2e^x - 2xe^x + 2e^x\right] - e\)",
    r"\(\therefore\) at \(x = 2\), \(\cos y = \frac{2e^2 - e}{128}\)"))

at(8)

q(10, "Conic Sections",
  p(r"Let the sum of the focal distances of the point P \((4, 3)\) on the hyperbola \(H : \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) be \(8\sqrt{\frac{5}{3}}\). If for H, the length of the latus rectum is \(\ell\) and the product of the focal distances of the point P is m, then \(9\ell^2 + 6m\) is equal to:"),
  opts("184", "185", "187", "186"),
  ["B"],
  p(img(10, 8, (170, 440, 530, 700), "Hyperbola with foci F1 and F2, directrices x = -a/e and x = a/e, and the point P(4, 3)"),
    r"\(PF_1 + PF_2 = 8\sqrt{\frac{5}{3}}\) ....(i)",
    r"\(e\left(4 - \frac{a}{e}\right) + e\left(4 + \frac{a}{e}\right) = 8\sqrt{\frac{5}{3}}\)",
    r"\(8e = 8\sqrt{\frac{5}{3}}\)",
    r"\(e^2 = \frac{5}{3} = 1 + \frac{b^2}{a^2}\)",
    r"\(\frac{b^2}{a^2} = \frac{2}{3}\)",
    r"\(|PF_1 - PF_2| = 2a\) ...(ii)",
    r"Equation (i)\(^2\) \(-\) (ii)\(^2\)",
    r"\(4(PF_1 \cdot PF_2) = 64 \times \frac{5}{3} - 4a^2\)",
    r"\(4m = 64 \times \frac{5}{3} - 4a^2\)",
    r"\(m = \frac{80}{3} - a^2\) ...(iii)",
    r"\(\frac{16}{a^2} - \frac{9}{b^2} = 1\)",
    r"\(16 - 9 \times \frac{3}{2} = a^2\)",
    r"\(a^2 = \frac{5}{2}\)",
    r"\(b^2 = \frac{5}{3}\)",
    r"\(9\ell^2 + 6m = 9 \times \left(\frac{2b^2}{a}\right)^2 + 6\left(\frac{80}{3} - a^2\right)\)",
    r"\(= 9 \times 4 \times \frac{\frac{5}{3} \times \frac{5}{3}}{\frac{5}{2}} + 160 - 3 \times 5\)",
    r"\(= 8 \times 5 + 160 - 15 = 185\) Ans."))

at(9)

q(11, "Application of Derivatives",
  p(r"Let \(a \gt 0\). If the function \(f(x) = 6x^3 - 45ax^2 + 108a^2x + 1\) attains its local maximum and minimum values at the points \(x_1\) and \(x_2\) respectively such that \(x_1x_2 = 54\), then \(a + x_1 + x_2\) is equal to:"),
  opts("18", "13", "24", "15"),
  ["A"],
  p(r"\(f(x) = 6x^3 - 45ax^2 + 108a^2x + 1\)",
    r"\(f'(x) = 18x^2 - 90ax + 108a^2\)",
    r"\(= 18(x^2 - 5ax + 6a^2)\)",
    r"\(= 18(x - 2a)(x - 3a)\)",
    r"\(f'(x)\) is positive for \(x \lt 2a\), negative for \(2a \lt x \lt 3a\) and positive for \(x \gt 3a\): maximum at \(2a\), minimum at \(3a\).",
    r"\(2a \times 3a = 54\)",
    r"\(a = 3\)",
    r"\(x_1 = 6, x_2 = 9\)",
    r"\(a + x_1 + x_2 = 18\)."))

q(12, "Limits and Derivatives",
  p(r"Let f be a differentiable function on \(\mathbf{R}\) such that \(f(2) = 1\), \(f'(2) = 4\). Let \(\lim_{x \to 0}(f(2 + x))^{3/x} = e^{\alpha}\). Then the number of times the curve \(y = 4x^3 - 4x^2 - 4(\alpha - 7)x - \alpha\) meets x-axis is:"),
  opts("1", "3", "0", "2"),
  ["D"],
  p(r"\(\lim_{x \to 0}(f(2 + x))^{3/x} = e^{\alpha}\)",
    r"\(\alpha = \lim_{x \to 0}(f(2 + x) - 1)\frac{3}{x} = \lim_{x \to 0}\frac{f'(2 + x) \cdot 3}{1} = 3f'(2) = 12\).",
    r"Now,",
    r"\(y = 4x^3 - 4x^2 - 4(5)x - 12\).",
    r"\(y = 4[(x + 1)^2(x - 3)] = 0\)",
    r"\(x = -1, -1, 3\)",
    r"So the curve meets the x-axis at two distinct points."))

at(10)

q(13, "Statistics",
  p(r"Let the mean and the standard deviation of the observations 2, 3, 3, 4, 5, 7, a, b be 4 and \(\sqrt{2}\) respectively. Then the mean deviation about the mode of these observations is:"),
  opts("2", "1", r"\(\frac{3}{4}\)", r"\(\frac{1}{2}\)"),
  ["B"],
  p(r"mean \(= \frac{2 + 3 + 3 + 4 + 5 + 7 + a + b}{8} = 4\)",
    r"\(a + b + 24 = 32\)",
    r"\(a + b = 8\) ....(1)",
    r"\(\sigma^2 = \frac{4 + 9 + 9 + 16 + 25 + 49 + a^2 + b^2}{8} - 16 = 2\)",
    r"\(\frac{a^2 + b^2 + 112}{8} = 18\)",
    r"\(a^2 + b^2 = 144 - 112\)",
    r"\(a^2 + b^2 = 32\)",
    r"\((a + b)^2 - 2ab = 32\)",
    r"\(64 - 2ab = 32\)",
    r"\(2ab = 32\)",
    r"\(ab = 16\)",
    r"\(\therefore x^2 - 8x + 16 = 0\)",
    r"\((x - 4)^2 = 0\)",
    r"\(x = 4\)",
    r"\(\therefore a = b = 4\)",
    r"\(\therefore\) observation is 2, 3, 3, 4, 5, 7, 4, 4",
    r"Mode = 4",
    r"\(\therefore\) mean deviation \(= \frac{\sum|x_i - \text{mode}|}{n} = \frac{2 + 1 + 1 + 0 + 1 + 3 + 0 + 0}{8} = 1\)"))

at(11)

q(14, "Complex Numbers and Quadratic Equations",
  p(r"Let the product of \(\omega_1 = (8 + i)\sin\theta + (7 + 4i)\cos\theta\) and \(\omega_2 = (1 + 8i)\sin\theta + (4 + 7i)\cos\theta\) be \(\alpha + i\beta\), \(i = \sqrt{-1}\). Let p and q be the maximum and the minimum value of \(\alpha + \beta\) respectively. Then \(p + q\) is equal to:"),
  opts("130", "150", "160", "140"),
  ["A"],
  p(r"\(\omega_1\omega_2 = ((8 + i)\sin\theta + (7 + 4i)\cos\theta)((1 + 8i)\sin\theta + (4 + 7i)\cos\theta)\)",
    r"\(= [(8\sin\theta + 7\cos\theta) + i(\sin\theta + 4\cos\theta)][(4\cos\theta + \sin\theta) + i(7\cos\theta + 8\sin\theta)]\)",
    r"\(= (a + bi)(b + ai)\)",
    r"\(= ab - ab + i(a^2 + b^2)\)",
    r"\(= i(64\sin^2\theta + 49\cos^2\theta + 112\cos\theta\sin\theta + \sin^2\theta + 16\cos^2\theta + 8\sin\theta\cos\theta)\)",
    r"\(= i(65\sin^2\theta + 65\cos^2\theta + 120\sin\theta\cos\theta)\)",
    r"\(= i(65 + 60\sin 2\theta)\)",
    r"\(\alpha + \beta = 65 + 60\sin 2\theta\)",
    r"\(p = 125, q = 5\)",
    r"Then, \(p + q = 130\)."))

q(15, "Three Dimensional Geometry",
  p(r"Let the values of p, for which the shortest distance between the lines \(\frac{x + 1}{3} = \frac{y}{4} = \frac{z}{5}\), \(\vec{r} = (p\hat{i} + 2\hat{j} + \hat{k}) + \lambda(2\hat{i} + 3\hat{j} + 4\hat{k})\) is \(\frac{1}{\sqrt{6}}\), be a, b, \((a \lt b)\). Then the length of the latus rectum of the ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\) is:"),
  opts(r"\(\frac{2}{3}\)", "18", "9", r"\(\frac{3}{2}\)"),
  ["A"],
  p(r"\(\frac{x + 1}{3} = \frac{y}{4} = \frac{z}{5}\)",
    r"\(\frac{x - p}{2} = \frac{y - 2}{3} = \frac{z - 1}{4}\)",
    r"\(\left|\frac{\overrightarrow{AB} \cdot (\vec{r} \times \vec{q})}{|\vec{r} \times \vec{q}|}\right| = \frac{1}{\sqrt{6}}\)",
    r"\(A \equiv (-1, 0, 0)\), \(B \equiv (p, 2, 1)\)",
    r"\(\overrightarrow{AB} = (p + 1)\hat{i} + 2\hat{j} + \hat{k}\)",
    r"\(\vec{r} = 3\hat{i} + 4\hat{j} + 5\hat{k}\)",
    r"\(\vec{q} = 2\hat{i} + 3\hat{j} + 4\hat{k}\)",
    r"\(\vec{r} \times \vec{q} = \hat{i} - 2\hat{j} + \hat{k}\)",
    r"\(\frac{(p + 1) - 4 + 1}{\sqrt{1 + 4 + 1}} = \pm\frac{1}{\sqrt{6}}\)",
    r"\(p - 2 = \pm 1\)",
    r"\(p = 3 = b\) or \(p = 1 = a\)",
    r"\(\frac{x^2}{1} + \frac{y^2}{9} = 1\)",
    r"L.R. \(= 2 \times \frac{1}{3} = \frac{2}{3}\)"))

at(12)

q(16, "Three Dimensional Geometry",
  p(r"Let A be the point of intersection of the lines \(L_1 : \frac{x - 7}{1} = \frac{y - 5}{0} = \frac{z - 3}{-1}\) and \(L_2 : \frac{x - 1}{3} = \frac{y + 3}{4} = \frac{z + 7}{5}\). Let B and C be the points on the lines \(L_1\) and \(L_2\) respectively such that \(AB = AC = \sqrt{15}\). Then the square of the area of the triangle ABC is:"),
  opts("60", "57", "54", "63"),
  ["C"],
  p(r"Angle between given line",
    r"\(\cos\theta = \left|\frac{3 + 0 - 5}{\sqrt{2}\sqrt{50}}\right| = \frac{2}{10} = \frac{1}{5}\)",
    r"\(\sin\theta = \sqrt{1 - \frac{1}{25}} = \sqrt{\frac{24}{25}} = \frac{2\sqrt{6}}{5}\)",
    r"\(\therefore\) Area \(= 3\sqrt{6}\)",
    r"\(\Rightarrow (\text{Area})^2 = 54\)."))

q(17, "Conic Sections",
  p(r"The centre of a circle C is at the centre of the ellipse \(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\), \(a \gt b\). Let C pass through the foci \(F_1\) and \(F_2\) of E such that the circle C and the ellipse E intersect at four points. Let P be one of these four points. If the area of the triangle \(PF_1F_2\) is 30 and the length of the major axis of E is 17, then the distance between the foci of E is:"),
  opts("26", r"\(\frac{13}{2}\)", "13", "12"),
  ["C"],
  p(img(17, 13, (580, 125, 860, 350), "Ellipse with a circle through its foci F1 and F2, meeting at the point P"),
    r"\(\frac{1}{2}(PF_1 \times PF_2) = 30\)",
    r"\(\Rightarrow PF_1 \cdot PF_2 = 60\)",
    r"\(\because 2a = 17\)",
    r"\(\therefore PF_1 + PF_2 = 2a = 17\)",
    r"\((PF_1)^2 + (PF_2)^2 + 120 = 289\)",
    r"\(F_1F_2 = \sqrt{(PF_1)^2 + (PF_2)^2} = \sqrt{169} = 13\)."))

at(13)

q(18, "Inverse Trigonometric Functions",
  p(r"The sum of the infinite series \(\cot^{-1}\left(\frac{7}{4}\right) + \cot^{-1}\left(\frac{19}{4}\right) + \cot^{-1}\left(\frac{39}{4}\right) + \cot^{-1}\left(\frac{67}{4}\right) + \ldots\) is :"),
  opts(r"\(\frac{\pi}{2} - \tan^{-1}\left(\frac{1}{2}\right)\)", r"\(\frac{\pi}{2} - \cot^{-1}\left(\frac{1}{2}\right)\)", r"\(\frac{\pi}{2} + \cot^{-1}\left(\frac{1}{2}\right)\)", r"\(\frac{\pi}{2} + \tan^{-1}\left(\frac{1}{2}\right)\)"),
  ["A"],
  p(r"\(\sum_{r=1}^{\infty}\cot^{-1}\left(r^2 + \frac{3}{4}\right)\)",
    r"\(T_r = \cot^{-1}\left(r^2 + \frac{3}{4}\right) = \tan^{-1}\left(\frac{1}{r^2 + \frac{3}{4}}\right) = \tan^{-1}\left(\frac{1}{1 + r^2 - \frac{1}{4}}\right) = \tan^{-1}\left(\frac{\left(r + \frac{1}{2}\right) - \left(r - \frac{1}{2}\right)}{1 + \left(r + \frac{1}{2}\right)\left(r - \frac{1}{2}\right)}\right)\)",
    r"\(= \tan^{-1}\left(r + \frac{1}{2}\right) - \tan^{-1}\left(r - \frac{1}{2}\right)\)",
    r"\(T_1 = \tan^{-1}\left(\frac{3}{2}\right) - \tan^{-1}\left(\frac{1}{2}\right)\)",
    r"\(T_2 = \tan^{-1}\left(\frac{5}{2}\right) - \tan^{-1}\left(\frac{3}{2}\right)\)",
    r"\(T_3 = \tan^{-1}\left(\frac{7}{2}\right) - \tan^{-1}\left(\frac{5}{2}\right)\)",
    r"\(\vdots\)",
    r"\(T_n = \tan^{-1}\left(n + \frac{1}{2}\right) - \tan^{-1}\left(n - \frac{1}{2}\right)\)",
    r"\(\sum T_n = \tan^{-1}\left(n + \frac{1}{2}\right) - \tan^{-1}\left(\frac{1}{2}\right)\)",
    r"\(\sum_{n=1}^{\infty}T_n = \frac{\pi}{2} - \tan^{-1}\frac{1}{2}\)"))

at(14)

q(19, "Sequences and Series",
  p(r"Consider two sets A and B, each containing three numbers in A.P. Let the sum and the product of the elements of A be 36 and p respectively and the sum and the product of the elements of B be 36 and q respectively. Let d and D be the common differences of AP's in A and B respectively such that \(D = d + 3\), \(d \gt 0\). If \(\frac{p + q}{p - q} = \frac{19}{5}\), then \(p - q\) is equal to:"),
  opts("540", "630", "450", "600"),
  ["A"],
  p(r"\(A \equiv \{12 - d, 12, 12 + d\}\)",
    r"\(B = \{9 - d, 12, 15 + d\}\)",
    r"\(\frac{p + q}{p - q} = \frac{19}{5}\), \(\frac{p}{q} = \frac{12}{7}\)",
    r"\(\frac{(12 - d)(12)(12 + d)}{(9 - d)(12)(15 + d)} = \frac{12}{7}\)",
    r"\(d = 6\)",
    r"\(A = \{6, 12, 18\}\), \(B = \{3, 12, 21\}\)",
    r"\(p - q = 6 \times 12 \times 18 - 3 \times 12 \times 21\)",
    r"\(= 12 \times 3 \times 3\,(12 - 7) = 540\) Ans."))

q(20, "Integrals",
  p(r"Let \(f(x) + 2f\left(\frac{1}{x}\right) = x^2 + 5\) and \(2g(x) - 3g\left(\frac{1}{2}\right) = x\), \(x \gt 0\). If \(\alpha = \int_1^2 f(x)\,dx\), and \(\beta = \int_1^2 g(x)\,dx\), then the value of \(9\alpha + \beta\) is :"),
  opts("10", "11", "0", "1"),
  ["B"],
  p(r"\(f(x) + 2f\left(\frac{1}{x}\right) = x^2 + 5\)",
    r"\(f\left(\frac{1}{x}\right) + 2f(x) = \frac{1}{x^2} + 5\)",
    r"\(f(x) + 2\left(-2f(x) + \frac{1}{x^2} + 5\right) = x^2 + 5\)",
    r"\(-3f(x) = -\frac{2}{x^2} - 5 + x^2\)",
    r"\(f(x) = \frac{1}{3}\left(\frac{2}{x^2} + 5 - x^2\right)\)",
    r"\(9\alpha = 9\int_1^2 \frac{1}{3}\left(\frac{2}{x^2} + 5 - x^2\right)dx\)",
    r"\(= 3\left[5x - \frac{2}{x} - \frac{x^3}{3}\right]_1^2\)",
    r"\(= 3\left[10 - 1 - \frac{8}{3} - 5 + 2 + \frac{1}{3}\right]\)",
    r"\(= 3\left[6 - \frac{7}{3}\right]\)",
    r"\(= 11\)",
    r"and \(2g(x) - 3g\left(\frac{1}{2}\right) = x\)",
    r"\(\therefore 2g\left(\frac{1}{2}\right) - 3g\left(\frac{1}{2}\right) = \frac{1}{2}\)",
    r"\(g\left(\frac{1}{2}\right) = -\frac{1}{2}\)",
    r"\(2g(x) = x - \frac{3}{2}\)",
    r"\(g(x) = \frac{2x - 3}{4}\)",
    r"\(\beta = \frac{1}{4}\int_1^2 (2x - 3)\,dx = \frac{1}{4}\left[x^2 - 3x\right]_1^2 = 0\)",
    r"So \(9\alpha + \beta = 11 + 0 = 11\)"))

at(15)

q(21, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) is a root of the equation \(x^2 + x + 1 = 0\) and \(\sum_{k=1}^{n}\left(\alpha^k + \frac{1}{\alpha^k}\right)^2 = 20\), then n is equal to ________."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"\(x^2 + x + 1 = 0\): roots \(\omega, \omega^2 = \alpha\)",
    r"\(\sum_{k=1}^{n}\left(\omega^k + \frac{1}{\omega^k}\right)^2 = 20\)",
    r"\(\left(\omega + \frac{1}{\omega}\right)^2 + \left(\omega^2 + \frac{1}{\omega^2}\right)^2 + \left(\omega^3 + \frac{1}{\omega^3}\right)^2 + \ldots = 20\)",
    r"\((-1)^2 + (-1)^2 + (2)^2 + \ldots = 20\)",
    r"\((1 + 1 + 4) + (1 + 1 + 4) + (1 + 1 + 4) + 1 + 1 = 20\)",
    r"\(n = 11\)"))

at(16)

q(22, "Integrals",
  p(r"If \(\int \frac{\left(\sqrt{1 + x^2} + x\right)^{10}}{\left(\sqrt{1 + x^2} - x\right)^9}\,dx = \frac{1}{m}\left(\left(\sqrt{1 + x^2} + x\right)^n\left(n\sqrt{1 + x^2} - x\right)\right) + C\) where C is the constant of integration and \(m, n \in \mathbb{N}\), then \(m + n\) is equal to ________."),
  [],
  {"value": 379, "tolerance": 0},
  p(r"\(\frac{\left(\sqrt{1 + x^2} + x\right)^{10}}{\left(\sqrt{1 + x^2} - x\right)^9} \times \frac{\left(\sqrt{1 + x^2} + x\right)^9}{\left(\sqrt{1 + x^2} + x\right)^9}\)",
    r"\(\int\left(\sqrt{1 + x^2} + x\right)^{19}dx\)",
    r"\(x = \tan\theta\)",
    r"\(dx = \sec^2\theta\,d\theta\)",
    r"\(\int(\sec\theta + \tan\theta)^{19} \cdot \sec^2\theta\,d\theta\)",
    r"\(\sec\theta + \tan\theta = t\)",
    r"\(\sec\theta - \tan\theta = \frac{1}{t}\)",
    r"\(\tan\theta = \frac{1}{2}\left(t - \frac{1}{t}\right)\)",
    r"\(\sec^2\theta\,d\theta = \frac{1}{2}\left(1 + \frac{1}{t^2}\right)dt\)",
    r"\(\frac{1}{2}\int t^{19}\left(1 + \frac{1}{t^2}\right)dt = \frac{1}{2}\left[\frac{t^{20}}{20} + \frac{t^{18}}{18}\right] + C\)",
    r"\(= \frac{1}{2}\left[\frac{(\sec\theta + \tan\theta)^{20}}{20} + \frac{(\sec\theta + \tan\theta)^{18}}{18}\right] + C\)",
    r"\(= \frac{1}{2}\left[\frac{\left(\sqrt{x^2 + 1} + x\right)^{20}}{20} + \frac{\left(\sqrt{x^2 + 1} + x\right)^{18}}{18}\right] + C\)",
    r"\(= \frac{1}{360}\left(\sqrt{x^2 + 1} + x\right)^{19}\left[9\left(\sqrt{x^2 + 1} + x\right) + 10\left(\sqrt{x^2 + 1} - x\right)\right] + C\)",
    r"\(= \frac{1}{360}\left(\left(\sqrt{1 + x^2} + x\right)^{19}\left(19\sqrt{1 + x^2} - x\right)\right) + C\)",
    r"\(m = 360\) and \(n = 19\).",
    r"So, \(m + n = 379\)."))

at(17)

q(23, "Vector Algebra",
  p(r"Let the three sides of a triangle ABC be given by the vectors \(2\hat{i} - \hat{j} + \hat{k}\), \(\hat{i} - 3\hat{j} - 5\hat{k}\) and \(3\hat{i} - 4\hat{j} - 4\hat{k}\). Let G be the centroid of the triangle ABC. Then \(6\left(|\overrightarrow{AG}|^2 + |\overrightarrow{BG}|^2 + |\overrightarrow{CG}|^2\right)\) is equal to ________."),
  [],
  {"value": 164, "tolerance": 0},
  p(r"\(|\overrightarrow{AB}| = \sqrt{4 + 1 + 1} = \sqrt{6} = c\)",
    r"\(|\overrightarrow{BC}| = \sqrt{1 + 9 + 25} = \sqrt{35} = a\)",
    r"\(|\overrightarrow{CA}| = \sqrt{9 + 16 + 16} = \sqrt{41} = b\)",
    r"\(AG = \frac{2}{3}\) Median",
    r"\((AG)^2 = \frac{4}{9}m_1^2\)",
    r"\(6\left((AG)^2 + (BG)^2 + (CG)^2\right) = 6 \times \frac{4}{9}\left(m_1^2 + m_2^2 + m_3^2\right) = \frac{8}{3} \times \frac{3}{4}\left(a^2 + b^2 + c^2\right) = 2(6 + 35 + 41) = 164\)."))

q(24, "Permutations and Combinations",
  p(r"Let m and n, \((m \lt n)\), be two 2-digit numbers. Then the total numbers of pairs (m, n), such that gcd (m, n) = 6, is ________."),
  [],
  {"value": 64, "tolerance": 0},
  p(r"g.c.d \((m, n) = 6\)",
    r"Let \(m = 6a\) and \(n = 6b\)",
    r"\(\because m \lt n \Rightarrow a \lt b\) and gcd of \((a, b) = 1\)",
    r"\(b \le 16, a \ge 2\)",
    r"\(\therefore a, b \in (2, 3, 4, 5, \ldots, 16)\)",
    r"<table><tr><th>a</th><th>b</th><th>Count</th></tr>"
    r"<tr><td>2</td><td>3, 5, ..., 15</td><td>7</td></tr>"
    r"<tr><td>3</td><td>4, 5, 7, 8, 10, 11, 13, 14, 16</td><td>9</td></tr>"
    r"<tr><td>4</td><td>5, 7, 9, 11, 13, 15</td><td>6</td></tr>"
    r"<tr><td>5</td><td>6, 7, 8, 9, 12, 13, 14, 16</td><td>9</td></tr>"
    r"<tr><td>6</td><td>7, 11, 13</td><td>3</td></tr>"
    r"<tr><td>7</td><td>8, 9, 10, 11, 12, 13, 15, 16</td><td>8</td></tr>"
    r"<tr><td>8</td><td>9, 11, 13, 15</td><td>4</td></tr>"
    r"<tr><td>9</td><td>10, 11, 13, 14, 16</td><td>5</td></tr>"
    r"<tr><td>10</td><td>11, 13</td><td>2</td></tr>"
    r"<tr><td>11</td><td>12, 13, 14, 15, 16</td><td>5</td></tr>"
    r"<tr><td>12</td><td>13</td><td>1</td></tr>"
    r"<tr><td>13</td><td>14, 15, 16</td><td>3</td></tr>"
    r"<tr><td>14</td><td>15</td><td>1</td></tr>"
    r"<tr><td>15</td><td>16</td><td>1</td></tr></table>",
    r"Total = 64."))

at(18)

q(25, "Probability",
  p(r"A card from a pack of 52 cards is lost. From the remaining 51 cards, n cards are drawn and are found to be spades. If the probability of the lost card to be a spade is \(\frac{11}{50}\), then n is equal to ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"n cards are drawn & are found all spade",
    r"remaining spade cards \(= 13 - n\)",
    r"remaining total card \(= 52 - n\)",
    r"\(\frac{{}^{13-n}C_1}{{}^{52-n}C_1} = \frac{11}{50}\)",
    r"\(50(13 - n) = 11(52 - n)\)",
    r"\(n = 2\)"))

paper.save()
