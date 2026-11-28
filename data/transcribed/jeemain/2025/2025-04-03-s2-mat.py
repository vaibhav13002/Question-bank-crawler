"""03 Apr 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-03-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Differential Equations",
  p(r"Let \(y = f(x)\) be the solution of the differential equation \(\frac{dy}{dx} + 3(\tan^2 x)y + 3y = \sec^2 x\), \(y(0) = \frac{1}{3} + e^3\). Then \(y\left(\frac{\pi}{4}\right)\) is equal to"),
  opts(r"\(\frac{2}{3} + e^3\)", r"\(\frac{4}{3} + e^3\)", r"\(\frac{4}{3}\)", r"\(\frac{2}{3}\)"),
  ["C"],
  p(r"\(\frac{dy}{dx} + (3\sec^2 x)y = \sec^2 x\)",
    r"I.F. \(= e^{3\int \sec^2 x\,dx} = e^{3\tan x}\)",
    r"\(y \cdot e^{3\tan x} = \int e^{3\tan x} \sec^2 x\,dx + C\)",
    r"\(y e^{3\tan x} = \frac{e^{3\tan x}}{3} + C\)",
    r"\(x = 0\) and \(y = e^3 + \frac{1}{3}\): \(e^3 + \frac{1}{3} = \frac{1}{3} + C \Rightarrow C = e^3\)",
    r"\(y e^{3\tan x} = \frac{e^{3\tan x}}{3} + e^3\)",
    r"\(x = \frac{\pi}{4}\): \(y e^3 = \frac{e^3}{3} + e^3 \Rightarrow y = \frac{4}{3}\)"))

q(2, "Relations and Functions",
  p(r"If f be a function such that \(f(x) + 3f\left(\frac{24}{x}\right) = 4x\), \(x \neq 0\), then \(f(3) + f(8)\) is equal to"),
  opts("13", "10", "12", "11"),
  ["D"],
  p(r"Put \(x = 3\): \(f(3) + 3f(8) = 12\) ...(1)",
    r"Put \(x = 8\): \(f(8) + 3f(3) = 32\) ...(2)",
    r"(1) + (2): \(4(f(3) + f(8)) = 44\)",
    r"\(f(3) + f(8) = 11\)"))

q(3, "Sequences and Series",
  p(r"The sum \(1 + \frac{1+3}{2!} + \frac{1+3+5}{3!} + \frac{1+3+5+7}{4!} + \ldots\) up to \(\infty\) terms, is equal to"),
  opts("4e", "3e", "6e", "2e"),
  ["D"],
  p(r"\(S = 1 + \frac{2^2}{2!} + \frac{3^2}{3!} + \frac{4^2}{4!} + \ldots\)",
    r"\(= \sum_{r=1}^{\infty} \frac{r^2}{r!} = \sum_{r=1}^{\infty} \frac{(r-1)+1}{(r-1)!}\)",
    r"\(= \sum_{r=2}^{\infty} \frac{1}{(r-2)!} + \sum_{r=1}^{\infty} \frac{1}{(r-1)!} = e + e = 2e\)"))

at(3)

q(4, "Complex Numbers and Quadratic Equations",
  p(r"If \(Z_1, Z_2\) & \(Z_3 \in \mathbb{C}\) are the vertices of equilateral triangle, whose centroid is \(Z_0\) then \(\sum_{k=1}^{3} (Z_k - Z_0)^2\) is equal to"),
  opts("0", r"\(-i\)", r"\(i\)", "1"),
  ["A"],
  p(r"\((Z_1 - Z_0)^2 + (Z_2 - Z_0)^2 + (Z_3 - Z_0)^2 = \sum Z_1^2 - 2Z_0 \sum Z_1 + 3Z_0^2\)",
    r"\(Z_1 + Z_2 + Z_3 = 3Z_0\) & \(\sum Z_1^2 - \sum Z_1 Z_2 = 0\) (equilateral triangle)",
    r"\(\sum Z_1^2 + 2\sum Z_1 Z_2 = 9Z_0^2 \Rightarrow \sum Z_1^2 = 3Z_0^2\)",
    r"now \((Z_1 - Z_0)^2 + (Z_2 - Z_0)^2 + (Z_3 - Z_0)^2 = 3Z_0^2 - 2Z_0(3Z_0) + 3Z_0^2 = 0\)"))

q(5, "Three Dimensional Geometry",
  p(r"The distance of the point (7, 10, 11) from the line \(\frac{x-4}{1} = \frac{y-4}{0} = \frac{z-2}{3}\) along the line \(\frac{x-9}{2} = \frac{y-13}{3} = \frac{z-17}{6}\) is"),
  opts("14", "18", "12", "16"),
  ["A"],
  p(img(5, 3, (180, 1115, 520, 1262), "Point P(7, 10, 11) joined to point Q on line L1, parallel to L2"),
    r"\(L_1 : \frac{x-4}{1} = \frac{y-4}{0} = \frac{z-2}{3}\), \(L_2 : \frac{x-9}{2} = \frac{y-13}{3} = \frac{z-17}{6}\)",
    r"\(\because\) (7, 10, 11) is lying on \(L_2\), \(\therefore\) required distance = PQ",
    r"\(\because\) Q lies on \(L_1\): \(Q(4 + \lambda, 4, 3\lambda + 2)\), and Q lies on \(L_2\):",
    r"\(\frac{4 + \lambda - 9}{2} = \frac{4 - 13}{3} = \frac{3\lambda + 2 - 17}{6}\)",
    r"\(\frac{\lambda - 5}{2} = -3 = \frac{3\lambda - 15}{6} \Rightarrow \lambda = -1\)",
    r"\(\therefore Q(3, 4, -1)\)",
    r"\(\therefore PQ = \sqrt{16 + 36 + 144} = \sqrt{196} = 14\)"))

at(4)

q(6, "Conic Sections",
  p(r"The shortest distance between the curves \(y^2 = 8x\) & \(x^2 + y^2 + 12y + 35 = 0\) is"),
  opts(r"\(3\sqrt{2} - 1\)", r"\(2\sqrt{2} - 1\)", r"\(\sqrt{2}\)", r"\(2\sqrt{3} - 1\)"),
  ["B"],
  p(r"Let point \(P(2t^2, 4t)\) lies on parabola",
    img(6, 4, (205, 462, 472, 725), "Parabola y^2 = 8x and circle centred at (0, -6)"),
    r"normal at P is \(y - 4t = -\frac{4t}{4}(x - 2t^2)\)",
    r"it passes through centre of circle \((0, -6)\)",
    r"\(-6 - 4t = -t(-2t^2) \Rightarrow 2t^3 + 4t + 6 = 0\)",
    r"\(t = -1\) is one of root: \((t + 1)(2t^2 - 2t + 6) = 0 \Rightarrow t = -1\)",
    r"Point \(P(2, -4)\), hence",
    r"min. distance \(= \sqrt{4 + 4} - 1 = 2\sqrt{2} - 1\)"))

q(7, "Conic Sections",
  p(r"If the four distinct points (4, 6), (\(-1\), 5), (0, 0) and (k, 3k) lie on a circle of radius r, then \(10k + r^2\) is equal to"),
  opts("35", "32", "34", "33"),
  ["A"],
  p(r"\(x^2 + y^2 + 2gx + 2fy = 0\)",
    r"\(16 + 36 + 8g + 12f = 0 \Rightarrow 2g + 3f + 13 = 0\) ...(1)",
    r"\(1 + 25 - 2g + 10f = 0 \Rightarrow 2g - 10f - 26 = 0\) ...(2)",
    r"From (1) \(-\) (2): \(13f + 39 = 0 \Rightarrow f = -3\)",
    r"Also \(2g - 9 + 13 = 0 \Rightarrow g = -2\)",
    r"So circle \(\Rightarrow x^2 + y^2 - 4x - 6y = 0 \Rightarrow k^2 + 9k^2 - 4k - 18k = 0\)",
    r"\(10k = 22\)",
    r"So \(10k + r^2 = 22 + 9 + 4 = 35\)"))

at(5)

q(8, "Three Dimensional Geometry",
  p(r"Each of the angle \(\beta\) and \(\gamma\) that a given line makes with the positive y- and z-axes, respectively, is half of the angle that this line makes with the positive x-axes. Then the sum of all positive values of the angle \(\beta\) is"),
  opts(r"\(\frac{3\pi}{2}\)", r"\(\pi\)", r"\(\frac{\pi}{2}\)", r"\(\frac{3\pi}{4}\)"),
  ["D"],
  p(r"\(\beta = \frac{\alpha}{2}\) & \(\gamma = \frac{\alpha}{2}\)",
    r"\(\Rightarrow \cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1\)",
    r"\(\Rightarrow \cos^2\alpha + 2\cos^2\frac{\alpha}{2} = 1 \Rightarrow \cos\alpha(\cos\alpha + 1) = 0\)",
    r"\(\Rightarrow \cos\alpha = 0, -1 \Rightarrow \alpha = \frac{\pi}{2}, \pi\)",
    r"so \(\beta = \frac{\pi}{4}, \frac{\pi}{2}\)",
    r"\(\sum \beta = \frac{3\pi}{4}\)"))

q(9, "Application of Integrals",
  p(r"The area of the region \(\left\lbrace (x, y) : |x - y| \le y \le 4\sqrt{x} \right\rbrace\) is"),
  opts(r"\(\frac{2048}{3}\)", r"\(\frac{1024}{3}\)", "512", r"\(\frac{512}{3}\)"),
  ["B"],
  p(r"<strong>Case I:</strong> When \(x \ge y\), then \(x - y \le y\) & \(y \le 4\sqrt{x}\) \(\Rightarrow x \le 2y\)",
    r"<strong>Case II:</strong> When \(x \le y\): \(-x + y \le y \Rightarrow x \ge 0\)",
    r"So common region is",
    img(9, 5, (168, 877, 832, 1125), "Region between y = 4 sqrt(x) and 2y = x from the origin to (64, 32)"),
    r"Required area \(= \int_0^{64} 4\sqrt{x}\,dx - \frac{1}{2}(64)(32)\)",
    r"\(= \left(\frac{2 \times 4}{3} x^{3/2}\right)_0^{64} - 1024\)",
    r"\(= \frac{1024}{3}\)"))

at(6)

q(10, "Application of Derivatives",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a function defined by \(f(x) = \left| |x + 2| - 2|x| \right|\). If m is the number of points of local minima and n is the number of points of local maxima of f, then \((m + n)\) is"),
  opts("4", "2", "3", "5"),
  ["C"],
  p(r"\(f(x) = \left| |x + 2| - 2|x| \right|\)",
    r"\(|x + 2| - 2|x| \ge 0 \Rightarrow |x + 2| \ge 2|x| \Rightarrow (x + 2)^2 \ge 4x^2\)",
    r"\(\Rightarrow 3x^2 - 4x - 4 \le 0 \Rightarrow (x - 2)(3x + 2) \le 0 \Rightarrow x \in \left[-\frac{2}{3}, 2\right]\)",
    r"\(\therefore f(x) = \begin{cases} |x + 2| - 2|x|, & x \in \left[-\frac{2}{3}, 2\right] \\ 2|x| - |x + 2|, & x \in \left(-\infty, -\frac{2}{3}\right) \cup (2, \infty) \end{cases}\)",
    r"\(= \begin{cases} -x + 2, & 0 \le x \le 2 \\ 3x + 2, & -\frac{2}{3} \le x \lt 0 \\ -3x - 2, & -2 \le x \lt -\frac{2}{3} \\ -x + 2, & x \lt -2 \\ x - 2, & x \ge 2 \end{cases}\)",
    r"So f decreases on \(\left(-\infty, -\frac{2}{3}\right)\), increases on \(\left(-\frac{2}{3}, 0\right)\), decreases on \((0, 2)\) and increases on \((2, \infty)\).",
    r"Local minima at \(x = -\frac{2}{3}, 2\) and local maximum at \(x = 0\).",
    r"\(\therefore m = 2, n = 1 \Rightarrow m + n = 3\)"),
  note="Solution corrected: second branch of f was printed as |x+2|+2|x| and the graph had wrong axis labels; written as text.")

q(11, "Relations and Functions",
  p(r"If the domain of the function \(f(x) = \log_7(1 - \log_4(x^2 - 9x + 18))\) is \((\alpha, \beta) \cup (\gamma, \delta)\), then \(\alpha + \beta + \gamma + \delta\) is equal to"),
  opts("15", "17", "16", "18"),
  ["D"],
  p(r"\(1 - \log_4(x^2 - 9x + 18) \gt 0\)",
    r"\(\Rightarrow \log_4(x^2 - 9x + 18) \lt 1\)",
    r"\(\Rightarrow 0 \lt x^2 - 9x + 18 \lt 4\)",
    r"\(x^2 - 9x + 18 \gt 0\) & \(x^2 - 9x + 18 \lt 4\)",
    r"\((x - 3)(x - 6) \gt 0\) & \(x^2 - 9x + 14 \lt 0 \Rightarrow (x - 2)(x - 7) \lt 0\)",
    r"\((\alpha, \beta) \cup (\gamma, \delta) = (2, 3) \cup (6, 7)\)",
    r"So \(\alpha + \beta + \gamma + \delta = 5 + 13 = 18\)"))

at(7)

q(12, "Straight Lines",
  p(r"Consider the line \(x(3\lambda + 1) + y(7\lambda + 2) = 17\lambda + 5\), \(\lambda\) being a parameter, all passing through a point P. One of these lines (say L) is farthest from the origin. If the distance of L from the point (3, 6) is d, then the value of \(d^2\) is"),
  opts("15", "10", "20", "30"),
  ["C"],
  p(r"\((x + 2y - 5) + \lambda(3x + 7y - 17) = 0\)",
    r"\(\Rightarrow P(1, 2)\), \(Q(3, 6)\)",
    r"\(d^2 = PQ^2 = 4 + 16 = 20\)"))

q(13, "Integrals",
  p(r"The integral \(\int_0^{\pi} \frac{8x}{4\cos^2 x + \sin^2 x}\,dx\) is equal to"),
  opts(r"\(2\pi^2\)", r"\(\pi^2\)", r"\(\frac{3\pi^2}{2}\)", r"\(4\pi^2\)"),
  ["A"],
  p(r"\(I = \int_0^{\pi} \frac{8x}{4\cos^2 x + \sin^2 x}\,dx\) ...(1)",
    r"\(I = \int_0^{\pi} \frac{8(\pi - x)}{4\cos^2 x + \sin^2 x}\,dx\) ...(2)",
    r"(1) + (2): \(2I = \int_0^{\pi} \frac{8\pi}{4\cos^2 x + \sin^2 x}\,dx\)",
    r"\(I = 4\pi \int_0^{\pi} \frac{1}{1 + 3\cos^2 x}\,dx = 8\pi \int_0^{\pi/2} \frac{1}{1 + 3\cos^2 x}\,dx\)",
    r"\(I = 8\pi \int_0^{\pi/2} \frac{\sec^2 x}{\sec^2 x + 3}\,dx = 8\pi \int_0^{\pi/2} \frac{\sec^2 x}{4 + \tan^2 x}\,dx\)",
    r"Put \(\tan x = t\), \(\sec^2 x\,dx = dt\)",
    r"\(I = 8\pi \int_0^{\infty} \frac{dt}{t^2 + 2^2} = 4\pi \left(\tan^{-1}\frac{t}{2}\right)_0^{\infty} = 4\pi \times \frac{\pi}{2} = 2\pi^2\)"))

at(8)

q(14, "Complex Numbers and Quadratic Equations",
  p(r"Let the equation \(x(x + 2)(12 - k) = 2\) have equal roots. Then the distance of the point \(\left(k, \frac{k}{2}\right)\) from the line \(3x + 4y + 5 = 0\) is"),
  opts(r"\(15\sqrt{5}\)", r"\(5\sqrt{3}\)", "12", "15"),
  ["D"],
  p(r"\((x^2 + 2x)(12 - k) = 2\). Let \(12 - k = t\)",
    r"\(tx^2 + 2tx - 2 = 0\)",
    r"\(D = 0 \Rightarrow 4t^2 + 8t = 0\)",
    r"\(\Rightarrow t = 0, -2 \Rightarrow 12 - k = 0, -2\)",
    r"\(\Rightarrow k = 12\) or \(k = 14\); \(k = 12\) gives no quadratic, so \(k = 14\)",
    r"So \(P\left(k, \frac{k}{2}\right) = (14, 7)\)",
    r"Distance \(= \frac{|42 + 28 + 5|}{5} = 15\)"))

q(15, "Permutations and Combinations",
  p(r"Line \(L_1\) of slope 2 and line \(L_2\) of slope \(\frac{1}{2}\) intersect at the origin O. In the first quadrant, \(P_1, P_2, \ldots, P_{12}\) are 12 points on line \(L_1\) and \(Q_1, Q_2, \ldots, Q_9\) are 9 points on line \(L_2\). Then the total number of triangles, that can be formed having vertices at three of the 22 points \(O, P_1, P_2, \ldots, P_{12}, Q_1, Q_2, \ldots, Q_9\) is:"),
  opts("1026", "1080", "1134", "1188"),
  ["C"],
  p(r"Total no. of triangles",
    r"\(= {}^9C_1 \cdot {}^{12}C_2 + {}^9C_2 \cdot {}^{12}C_1 + {}^9C_1 \cdot {}^{12}C_1 \cdot {}^1C_1\)",
    r"\(= 594 + 432 + 108 = 1134\)"))

q(16, "Relations and Functions",
  p(r"Let \(A = \left\lbrace -2, -1, 0, 1, 2, 3 \right\rbrace\). Let R be a relation on A defined by x R y if and only if \(y = \max\left\lbrace x, 1 \right\rbrace\). Let \(\ell\) be the number of elements in R. Let m and n be the minimum number of elements required to be added in R to make it reflexive and symmetric relations, respectively. Then \(\ell + m + n\) is equal to"),
  opts("13", "11", "14", "12"),
  ["D"],
  p(r"\(A = \left\lbrace -2, -1, 0, 1, 2, 3 \right\rbrace\)",
    r"\(R = \left\lbrace (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 2), (3, 3) \right\rbrace\)",
    r"\(\ell = 6\), \(m = 3\), \(n = 3\)",
    r"\(\ell + m + n = 6 + 3 + 3 = 12\)"))

q(17, "Trigonometric Functions",
  p(r"The number of solutions of the equation \((4 - \sqrt{3})\sin x - 2\sqrt{3}\cos^2 x = -\frac{4}{1 + \sqrt{3}}\), \(x \in \left[-2\pi, \frac{5\pi}{2}\right]\) is"),
  opts("6", "4", "3", "5"),
  ["D"],
  p(r"\((4 - \sqrt{3})\sin x - 2\sqrt{3}(1 - \sin^2 x) = 2(1 - \sqrt{3})\)",
    r"\(\Rightarrow (2\sin x - 1)(\sqrt{3}\sin x + 2) = 0\)",
    r"\(\Rightarrow \sin x = \frac{1}{2}\)",
    img(17, 8, (170, 1225, 640, 1347), "Graph of sin x on [-2 pi, 5 pi/2] cut by y = 1/2 at five points"),
    r"So number of solutions = 5"))

at(9)

q(18, "Conic Sections",
  p(r"Let C be the circle of minimum area enclosing the ellipse \(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\) with eccentricity \(\frac{1}{2}\) and foci \((\pm 2, 0)\). Let PQR be a variable triangle, whose vertex P is on the circle C and the side QR of length 2a is parallel to the major axis of E and contains the point of intersection of E with the negative y-axis. Then the maximum area of triangle PQR is:"),
  opts(r"\(8(2 + \sqrt{3})\)", r"\(6(3 + \sqrt{2})\)", r"\(6(2 + \sqrt{3})\)", r"\(8(3 + \sqrt{2})\)"),
  ["A"],
  p(img(18, 9, (465, 300, 650, 470), "Ellipse inside circle C with triangle PQR, QR below the ellipse"),
    r"\(ae = 2, e = \frac{1}{2} \Rightarrow a = 4, b^2 = 12\)",
    r"Area \(= \frac{1}{2} \times 2a \times (a\sin\theta + b)\)",
    r"\(A_{\max} = a(a + b) = 4(4 + 2\sqrt{3}) = 8(2 + \sqrt{3})\)"))

q(19, "Statistics",
  p(r"Let the mean and variance of five observations \(x_1 = 1\), \(x_2 = 3\), \(x_3 = a\), \(x_4 = 7\) and \(x_5 = b\), \(a \gt b\), be 5 and 10 respectively. Then the variance of the observation \(n + x_n\), n = 1, 2, ..., 5 is"),
  opts("16.4", "16", "17", "17.4"),
  ["B"],
  p(r"\(\bar{x} = \frac{\sum x_i}{n} = \frac{1 + 3 + a + 7 + b}{5} = 5 \Rightarrow a + b = 14\)",
    r"\(\sigma^2 = \frac{1^2 + 3^2 + a^2 + 7^2 + b^2}{5} - 25 = 10 \Rightarrow a^2 + b^2 = 116\)",
    r"\(\Rightarrow a = 10, b = 4\)",
    r"\(n + x_n\) : 2, 5, 13, 11, 9",
    r"\(\sigma^2 = \frac{2^2 + 5^2 + 13^2 + 11^2 + 9^2}{5} - 8^2 = 16\)"))

q(20, "Probability",
  p(r"If the probability that the random variable X takes the value x is given by \(P(X = x) = k(x + 1)3^{-x}\), x = 0, 1, 2, 3, ..., where k is a constant, then \(P(X \ge 3)\) is equal to"),
  opts(r"\(\frac{1}{9}\)", r"\(\frac{8}{27}\)", r"\(\frac{4}{9}\)", r"\(\frac{7}{27}\)"),
  ["A"],
  p(r"\(\sum P(x) = 1 \Rightarrow 1 = k + k \cdot \frac{2}{3} + k \cdot \frac{3}{3^2} + k \cdot \frac{4}{3^3} + \ldots\)",
    r"\(\Rightarrow \frac{1}{k} = 1 + \frac{2}{3} + \frac{3}{3^2} + \frac{4}{3^3} + \ldots \infty\) ...(1)",
    r"\(\Rightarrow \frac{1}{3k} = \frac{1}{3} + \frac{2}{3^2} + \frac{3}{3^3} + \ldots \infty\) ...(2)",
    r"(1) \(-\) (2): \(\frac{2}{3k} = 1 + \frac{1}{3} + \frac{1}{3^2} + \ldots = \frac{1}{1 - 1/3} = \frac{3}{2} \Rightarrow k = \frac{4}{9}\)",
    r"\(P(X \ge 3) = 1 - \left\lbrace P(X = 0) + P(X = 1) + P(X = 2) \right\rbrace\)",
    r"\(= 1 - k\left(1 + \frac{2}{3} + \frac{1}{3}\right) = 1 - \frac{4}{9} \times \frac{6}{3} = 1 - \frac{8}{9} = \frac{1}{9}\)"))

at(10)

q(21, "Limits and Derivatives",
  p(r"If \(\lim_{x \to 0} \left(\frac{\tan x}{x}\right)^{1/x^2} = p\), then \(96 \log_e p\) is equal to"),
  [],
  {"value": 32, "tolerance": 0},
  p(r"\(p = e^{\lim_{x \to 0} \left(\frac{\tan x}{x} - 1\right)\frac{1}{x^2}} = e^{\lim_{x \to 0} \frac{x + \frac{x^3}{3} + \frac{2}{15}x^5 - x}{x^3}} = e^{1/3}\)",
    r"\(96 \ln e^{1/3} = 96 \times \frac{1}{3} = 32\)"))

q(22, "Binomial Theorem",
  p(r"Let \((1 + x + x^2)^{10} = a_0 + a_1 x + a_2 x^2 + \ldots + a_{20} x^{20}\). If \((a_1 + a_3 + a_5 + \ldots + a_{19}) - 11a_2 = 121k\) then k is equal to"),
  [],
  {"value": 239, "tolerance": 0},
  p(r"\(x = 1\): \(a_0 + a_1 + a_2 + \ldots + a_{19} + a_{20} = 3^{10}\)",
    r"\(x = -1\): \(a_0 - a_1 + a_2 - \ldots - a_{19} + a_{20} = 1\)",
    r"\(\Rightarrow 2(a_1 + a_3 + \ldots + a_{19}) = 3^{10} - 1\)",
    r"diff. \(10(1 + x + x^2)^9(1 + 2x) = a_1 + 2a_2 x + 3a_3 x^2 + \ldots\)",
    r"diff. \(90(1 + x + x^2)^8(1 + 2x)^2 + 10(1 + x + x^2)^9 \cdot 2 = 2a_2 + 6a_3 x + \ldots\)",
    r"Put \(x = 0 \Rightarrow 90 + 20 = 2a_2 \Rightarrow a_2 = 55\)",
    r"So, \(a_1 + a_3 + \ldots + a_{19} - 11a_2 = \frac{3^{10} - 1}{2} - 11 \times 55 = 121k\)",
    r"\(k = 239\)"))

q(23, "Conic Sections",
  p(r"If the equation of the hyperbola with foci (4, 2) and (8, 2) is \(3x^2 - y^2 - \alpha x + \beta y + \gamma = 0\), then \(\alpha + \beta + \gamma\) is equal to"),
  [],
  {"value": 141, "tolerance": 0},
  p(r"Centre (6, 2), diff \(6x - \alpha = 0 \Rightarrow \alpha = 36\)",
    r"& \(-2y + \beta = 0 \Rightarrow \beta = 4\)",
    r"\(2ae = 4 \Rightarrow ae = 2\)",
    r"\(3x^2 - 36x - y^2 + 4y + \gamma = 0\)",
    r"\(3\left\lbrace (x - 6)^2 - 36 \right\rbrace - \left\lbrace (y - 2)^2 - 4 \right\rbrace = -\gamma\)",
    r"\(3(x - 6)^2 - (y - 2)^2 = 36 \times 3 - 4 - \gamma\)",
    r"\(b^2 = a^2(e^2 - 1) \Rightarrow a^2 + b^2 = 4\)",
    r"\(\frac{36 \times 3 - 4 - \gamma}{3} + 36 \times 3 - 4 - \gamma = 4\)",
    r"\(\Rightarrow \gamma = 101\)",
    r"So \(\alpha + \beta + \gamma = 36 + 4 + 101 = 141\)"))

q(24, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} + \hat{k}\), \(\vec{b} = 3\hat{i} - 3\hat{j} + 3\hat{k}\), \(\vec{c} = 2\hat{i} - \hat{j} + 2\hat{k}\) and \(\vec{d}\) be a vector such that \(\vec{b} \times \vec{d} = \vec{c} \times \vec{d}\) and \(\vec{a} \cdot \vec{d} = 4\). Then \(|\vec{a} \times \vec{d}|^2\) is equal to"),
  [],
  {"value": 128, "tolerance": 0},
  p(r"\((\vec{b} - \vec{c}) \times \vec{d} = 0\)",
    r"\(\vec{b} - \vec{c} = \lambda \vec{d}\)",
    r"Now taking dot with \(\vec{a}\)",
    r"\(\vec{a} \cdot \vec{b} - \vec{a} \cdot \vec{c} = \lambda \vec{a} \cdot \vec{d}\)",
    r"\(\Rightarrow 0 - 2 = 4\lambda \Rightarrow \lambda = -\frac{1}{2}\)",
    r"\(\vec{b} = \vec{c} + \lambda \vec{d}\)",
    r"\(\vec{d} = 2(\vec{c} - \vec{b}) = 2(-\hat{i} + 2\hat{j} - \hat{k})\)",
    r"\(\Rightarrow |\vec{d}|^2 = 4 \times 6\)",
    r"\(\Rightarrow |\vec{a}|^2 = 6\)",
    r"\(|\vec{a} \times \vec{d}|^2 = |\vec{a}|^2 |\vec{d}|^2 - (\vec{a} \cdot \vec{d})^2\)",
    r"\(= 4 \times 6 \times 6 - 16 = 16(9 - 1) = 16 \times 8 = 128\)"))

at(11)

q(25, "Matrices",
  p(r"Let I be the identity matrix of order \(3 \times 3\) and for the matrix \(A = \begin{bmatrix} \lambda & 2 & 3 \\ 4 & 5 & 6 \\ 7 & -1 & 2 \end{bmatrix}\), \(|A| = -1\). Let B be the inverse of the matrix \(\mathrm{adj}(A\,\mathrm{adj}(A^2))\). Then \(|\lambda B + I|\) is equal to"),
  [],
  {"value": 38, "tolerance": 0},
  p(r"\(|A| = \begin{vmatrix} \lambda & 2 & 3 \\ 4 & 5 & 6 \\ 7 & -1 & 2 \end{vmatrix} = \lambda(10 + 6) - 2(8 - 42) + 3(-4 - 35) = -1\)",
    r"\(\Rightarrow 16\lambda + 68 - 117 = -1 \Rightarrow 16\lambda = 48 \Rightarrow \lambda = 3\)",
    r"\(B^{-1} = \mathrm{adj}(A\,\mathrm{adj}A^2)\)",
    r"Let \(M = A\,\mathrm{adj}A^2 \Rightarrow AM = A^2\,\mathrm{adj}A^2 = |A^2| I = I\)",
    r"\(\Rightarrow AM = I \Rightarrow M = A^{-1}\)",
    r"\(B^{-1} = \mathrm{adj}(A^{-1})\)",
    r"\(A^{-1} B^{-1} = A^{-1}\,\mathrm{adj}A^{-1} = |A^{-1}| I = -I\)",
    r"\((BA)^{-1} = -I \Rightarrow BA = -I \Rightarrow B = -A^{-1}\)",
    r"\(|\lambda B + I| = |3(-A^{-1}) + I| = |-3A^{-1} + A^{-1}A|\)",
    r"\(= |A^{-1}(A - 3I)| = |A^{-1}|\,|A - 3I| = -|A - 3I|\)",
    r"\(= -\begin{vmatrix} 0 & 2 & 3 \\ 4 & 2 & 6 \\ 7 & -1 & -1 \end{vmatrix} = -\left\lbrace -2(-4 - 42) + 3(-4 - 14) \right\rbrace\)",
    r"\(= -\left\lbrace 92 - 54 \right\rbrace = -38\)"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: -38)",
  note="Own working: lambda = 3, B = -A^{-1}, |3B + I| = |A^{-1}| |A - 3I| = (-1)(38) = -38, which differs from NTA's 38.")

paper.save()
