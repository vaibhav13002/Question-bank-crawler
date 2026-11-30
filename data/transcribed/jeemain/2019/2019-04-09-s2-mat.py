"""9 Apr 2019 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF (memory based)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-09-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(21)

q(1, "Determinants",
  p(r"If the system of equations \(2x + 3y - z = 0\), \(x + ky - 2z = 0\) and \(2x - y + z = 0\) has a non-trivial solution \((x, y, z)\), then \(\frac{x}{y} + \frac{y}{z} + \frac{z}{x} + k\) is equal to :"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{3}{4}\)", r"\(-\frac{1}{4}\)", r"\(-4\)"),
  ["A"],
  p(r"Given system of equations has non-trivial solution",
    r"\(\therefore \Delta = 0 \Rightarrow \begin{vmatrix} 2 & 3 & -1 \\ 1 & k & -2 \\ 2 & -1 & 1 \end{vmatrix} = 0\)",
    r"\(\Rightarrow k = \frac{9}{2}\)",
    r"so the equations are",
    r"\(2x + 3y - z = 0\) .........(1)",
    r"\(x + \frac{9}{2}y - 2z = 0\) .........(2)",
    r"\(2x - y + z = 0\) .........(3)",
    r"(1) \(-\) (3) \(\Rightarrow 4y - 2z = 0\)",
    r"\(\Rightarrow 2y = z\) .........(4)",
    r"\(\Rightarrow \frac{y}{z} = \frac{1}{2}\)",
    r"From equations (1) and (4)",
    r"\(2x + 3y - 2y = 0\)",
    r"\(\Rightarrow 2x + y = 0\)",
    r"\(\Rightarrow \frac{x}{y} = \frac{-1}{2}\)",
    r"or \(\frac{z}{x} = -4\)",
    r"\(\frac{x}{y} + \frac{y}{z} + \frac{z}{x} + k = \frac{1}{2}\)"))

at(22)

q(2, "Conic Sections",
  p(r"The common tangent to the circles \(x^2 + y^2 = 4\) and \(x^2 + y^2 + 6x + 8y - 24 = 0\) also passes through the point :"),
  opts(r"\((-6, 4)\)", r"\((4, -2)\)", r"\((-4, 6)\)", r"\((6, -2)\)"),
  ["D"],
  p(r"circle \(x^2 + y^2 = 4\)",
    r"\(\Rightarrow c_1(0, 0)\) ; \(r_1 = 2\)",
    r"and circle \(x^2 + y^2 + 6x + 8y - 24 = 0\)",
    r"\(\Rightarrow c_2(-3, -4)\) ; \(r_2 = 7\)",
    r"\(\Rightarrow d = c_1c_2 = 5\)",
    r"also \(d = |r_1 - r_2|\)",
    r"circles touch externally",
    r"equation of common tangent \(s_1 - s_2 = 0\)",
    r"\(\Rightarrow 6x + 8y - 20 = 0\)",
    r"\(\Rightarrow 3x + 4y - 10 = 0\)",
    r"Point \((6, -2)\) satisfy it"),
  note="The solution says the circles touch externally, but d = |r1 - r2| means they touch internally. The answer is not affected.")

q(3, "Sequences and Series",
  p(r"Some identical balls are arranged in rows to form an equilateral triangle. The first row consists of one ball, the second row consists of two balls and so on. If 99 more identical balls are added to the total number of balls used in forming the equilateral triangle, then all these balls can be arranged in a square whose each side contains exactly 2 balls less than the number of balls each side of the triangle contains. Then the number of balls used to form the equilateral triangle is :"),
  opts("157", "262", "225", "190"),
  ["D"],
  p(r"\(\frac{n(n + 1)}{2} + 99 = (n - 2)^2\)",
    r"\(\Rightarrow n^2 + n + 198 = 2n^2 - 8n + 8\)",
    r"\(\Rightarrow n^2 - 9n - 190 = 0\)",
    r"\(\Rightarrow (n - 19)(n + 10) = 0\)",
    r"\(\Rightarrow n = 19\)",
    r"number of balls \(= \frac{19 \cdot 20}{2} = 190\)"))

q(4, "Integrals",
  p(r"If \(\displaystyle\int e^{\sec x}\left(\sec x \tan x\, f(x) + (\sec x \tan x + \sec^2 x)\right)dx = e^{\sec x} f(x) + C\), then a possible choice of \(f(x)\) is :"),
  opts(r"\(\sec x - \tan x - \frac{1}{2}\)", r"\(\sec x + x\tan x - \frac{1}{2}\)",
       r"\(\sec x + \tan x + \frac{1}{2}\)", r"\(x\sec x + \tan x + \frac{1}{2}\)"),
  ["C"],
  p(r"\(\displaystyle\int e^{\sec x}\left(\sec x \tan x\, f(x) + (\sec x \tan x + \sec^2 x)\right)dx = e^{\sec x} f(x) + C\)",
    r"Differentiate both sides w.r.t. \(x\)",
    r"\(\Rightarrow e^{\sec x}\left(\sec x \tan x\, f(x) + (\sec x \tan x + \sec^2 x)\right) = e^{\sec x} \cdot \sec x \tan x\, f(x) + e^{\sec x} f'(x)\)",
    r"\(\Rightarrow f'(x) = \sec^2 x + \tan x \sec x\)",
    r"\(\Rightarrow f(x) = \tan x + \sec x + C\)"))

at(23)

q(5, "Conic Sections",
  p(r"If the tangent to the parabola \(y^2 = x\) at a point \((\alpha, \beta)\), \((\beta \gt 0)\) is also a tangent to the ellipse, \(x^2 + 2y^2 = 1\), then \(\alpha\) is equal to :"),
  opts(r"\(\sqrt{2} + 1\)", r"\(2\sqrt{2} + 1\)", r"\(\sqrt{2} - 1\)", r"\(2\sqrt{2} - 1\)"),
  ["A"],
  p(r"Equation of tangent to the parabola \(y^2 = x\) at \((\alpha, \beta)\) is \(T = 0\)",
    r"\(y\beta = \frac{x + \alpha}{2}\)",
    r"\(\Rightarrow y\beta = \frac{x + \beta^2}{2}\) \((\because \beta^2 = \alpha)\)",
    r"\(\Rightarrow y = \frac{1}{2\beta}x + \frac{\beta}{2}\)",
    r"\(\left(m = \frac{2}{2\beta}, c = \frac{\beta}{2}\right)\)",
    r"this is also a tangent to the ellipse \(x^2 + 2y^2 = 1\)",
    r"\(\therefore c = \pm\sqrt{a^2m^2 + b^2}\)",
    r"\(\Rightarrow \frac{\beta}{2} = \pm\sqrt{\frac{1}{4\beta^2} + \frac{1}{2}}\)",
    r"\(\Rightarrow \frac{\beta^2}{4} = \frac{1}{4\beta^2} + \frac{1}{2}\)",
    r"\(\Rightarrow \beta^4 - 2\beta^2 - 1 = 0\)",
    r"\(\Rightarrow (\beta^2 - 1)^2 = 2\)",
    r"\(\Rightarrow \beta^2 - 1 = \sqrt{2}\) \((\because \beta \gt 0)\)",
    r"\(\Rightarrow \beta^2 = \sqrt{2} + 1\)",
    r"\(\alpha = \beta^2 = \sqrt{2} + 1\)"))

q(6, "Matrices",
  p(r"The total number of matrices \(A = \begin{pmatrix} 0 & 2y & 1 \\ 2x & y & -1 \\ 2x & -y & 1 \end{pmatrix}\), \((x, y \in R,\ x \ne y)\) for which \(A^TA = 3I_3\) is :"),
  opts("2", "4", "3", "6"),
  ["B"],
  p(r"\((A^T)(A) = 3I_3\)",
    r"\(\Rightarrow \begin{bmatrix} 0 & 2x & 2x \\ 2y & y & -y \\ 1 & -1 & 1 \end{bmatrix}\begin{bmatrix} 0 & 2y & 1 \\ 2x & y & -1 \\ 2x & -y & 1 \end{bmatrix} = \begin{bmatrix} 3 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{bmatrix}\)",
    r"\(\Rightarrow \begin{bmatrix} 8x^2 & 0 & 0 \\ 0 & 6y^2 & 0 \\ 0 & 0 & 3 \end{bmatrix} = \begin{bmatrix} 3 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{bmatrix}\)",
    r"\(\Rightarrow 8x^2 = 3 \Rightarrow x = \pm\sqrt{\frac{3}{8}}\)",
    r"\(\Rightarrow 6y^2 = 3 \Rightarrow y = \pm\sqrt{\frac{1}{2}}\)",
    r"4 matrices are possible"))

at(24)

q(7, "Limits and Derivatives",
  p(r"If \(f : R \to R\) is a differentiable function and \(f(2) = 6\), then \(\displaystyle\lim_{x \to 2}\int_6^{f(x)}\frac{2t\,dt}{(x - 2)}\) is :"),
  opts("0", r"\(24f'(2)\)", r"\(12f'(2)\)", r"\(2f'(2)\)"),
  ["C"],
  p(r"\(\displaystyle\lim_{x \to 2}\int_6^{f(x)}\frac{2t\,dt}{(x - 2)}\) {given that \(f(2) = 6\)}",
    r"\(\frac{0}{0}\) form. So we use L-Hospital Rule",
    r"\(= \displaystyle\lim_{x \to 2}\frac{f'(x) \cdot 2f(x)}{1}\)",
    r"\(= f'(2) \cdot 2f(2)\)",
    r"\(= 12f'(2)\)"))

q(8, "Vector Algebra",
  p(r"If a unit vector \(\vec{a}\) makes angles \(\pi/3\) with \(\hat{i}\), \(\pi/4\) with \(\hat{j}\) and \(\theta \in (0, \pi)\) with \(\hat{k}\), then a value of \(\theta\) is :"),
  opts(r"\(\frac{5\pi}{12}\)", r"\(\frac{5\pi}{6}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{2\pi}{3}\)"),
  ["D"],
  p(r"\(\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1\)",
    r"\(\Rightarrow \frac{1}{4} + \frac{1}{2} + \cos^2\gamma = 1\)",
    r"\(\Rightarrow \cos^2\gamma = 1 - \frac{3}{4} = \frac{1}{4}\)",
    r"\(\Rightarrow \cos\gamma = \pm\frac{1}{2}\)",
    r"\(\Rightarrow \gamma = \frac{\pi}{3}\) or \(\frac{2\pi}{3}\)"))

q(9, "Conic Sections",
  p(r"The area (in sq. units) of the smaller of the two circles that touch the parabola, \(y^2 = 4x\) at the point \((1, 2)\) and the x-axis is :"),
  opts(r"\(4\pi(2 - \sqrt{2})\)", r"\(8\pi(3 - 2\sqrt{2})\)", r"\(4\pi(3 + \sqrt{2})\)", r"\(8\pi(2 - \sqrt{2})\)"),
  ["B"],
  p(img(9, 24, (435, 1015, 790, 1283), "parabola y squared equals 4x with the tangent y = x + 1 at P(1, 2); the normal x + y - 3 = 0 through P meets the x-axis at (3 - r, 0); a circle of radius r with centre C(3 - r, r) touches the parabola at P and the x-axis"),
    r"equation of tangent to the parabola \(y^2 = 4x\) at \((1, 2)\) is",
    r"\(2y = 4\left(\frac{x + 1}{2}\right)\)",
    r"\(\Rightarrow y = x + 1\)",
    r"equation of normal \(y = -x + 3\)",
    r"Let centre be \(c(3 - r, r)\)",
    r"Now \(PC^2 = r^2\)",
    r"\(\Rightarrow (3 - r - 1)^2 + (r - 2)^2 = r^2\)",
    r"\(\Rightarrow 2(2 - r)^2 = r^2\)",
    r"\(\Rightarrow r^2 - 8r + 8 = 0\)",
    r"\(\Rightarrow r = 4 \pm 2\sqrt{2}\)",
    r"for \(r = 4 + 2\sqrt{2}\) \((3 - r \lt 0)\) Not possible",
    r"So \(r = 4 - 2\sqrt{2}\)",
    r"Area \(= \pi r^2 = \pi(16 + 8 - 16\sqrt{2})\)",
    r"\(= 8\pi(3 - 2\sqrt{2})\)"))

at(25)

q(10, "Probability",
  p(r"Two newspapers A and B are published in a city. It is known that 25 % of the city population reads A and 20% reads B while 8% reads both A and B. Further, 30% of those who read A but not B look into advertisements and 40% of those who read B but not A also look into advertisements, while 50% of those who read both A and B look into advertisements. Then the percentage of the population who look into advertisements is :"),
  opts("13.9", "13.5", "12.8", "13"),
  ["A"],
  p(r"Let population \(= 100\)",
    r"\(n(A) = 25\)",
    r"\(n(B) = 20\)",
    r"\(n(A \cap B) = 8\)",
    r"\(n(A \cap \overline{B}) = 17\)",
    r"\(n(\overline{A} \cap B) = 12\)",
    img(10, 25, (515, 765, 710, 870), "Venn diagram of two overlapping circles A and B inside a rectangle: 17 in A only, 8 in the overlap, 12 in B only"),
    r"Now % of the population who look at advertisements",
    r"\(= \frac{30}{100} \times 17 + \frac{40}{100} \times 12 + \frac{50}{100} \times 8\)",
    r"\(= 13.9\)"))

q(11, "Sequences and Series",
  p(r"The sum of the series \(1 + 2 \times 3 + 3 \times 5 + 4 \times 7 + \ldots\) up to 11th term is :"),
  opts("946", "916", "915", "945"),
  ["A"],
  p(r"\(S = 1 + 2 \times 3 + 3 \times 5 + 4 \times 7 + \ldots\) up to 11th terms",
    r"nth term of the series is",
    r"\(T_n = n(2n - 1)\)",
    r"\(\Rightarrow S = \displaystyle\sum_{n=1}^{11} T_n = \sum_{n=1}^{11}(2n^2 - n)\)",
    r"\(\Rightarrow S_n = \frac{2n(n + 1)(2n + 1)}{6} - \frac{n(n + 1)}{2}\)",
    r"put \(n = 11\)",
    r"\(\Rightarrow S_{11} = \frac{2(11)(12)(23)}{6} - \frac{11(12)}{2}\)",
    r"\(\Rightarrow S_{11} = 946\)"))

at(26)

q(12, "Continuity and Differentiability",
  p(r"If the function \(f(x) = \begin{cases} a|\pi - x| + 1, & x \le 5 \\ b|x - \pi| + 3, & x \gt 5 \end{cases}\) is continuous at \(x = 5\), then value of \(a - b\)"),
  opts(r"\(\frac{2}{\pi + 5}\)", r"\(\frac{-2}{\pi + 5}\)", r"\(\frac{2}{\pi - 5}\)", r"\(\frac{2}{5 - \pi}\)"),
  ["D"],
  p(r"\(f(x) = \begin{cases} a|\pi - x| + 1, & x \lt 5 \\ b|\pi - x| + 3, & x \gt 5 \end{cases}\)",
    r"continuous at \(x = 5\)",
    r"\(\therefore\) L.H.L \(=\) R.H.L \(= f(5)\)",
    r"\(\Rightarrow b|\pi - 5| + 3 = a|\pi - 5| + 1\)",
    r"\(\Rightarrow -b(\pi - 5) + 3 = -a(5 - \pi) + 1\)",
    r"\(\Rightarrow (a - b)(\pi - 5) = -2\)",
    r"\(\Rightarrow a - b = \frac{-2}{\pi - 5} = \frac{2}{5 - \pi}\)"),
  note="The solution's working is loose: it uses |pi - x| for both branches, writes -b(pi - 5) + 3 for the right-hand limit, and has the sign of the a-term inconsistent. The final answer 2/(5 - pi) is correct.")

q(13, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z \in C\) be such that \(|z| \lt 1\). If \(\omega = \frac{5 + 3z}{5(1 - z)}\) then :"),
  opts(r"\(4\,\mathrm{Im}(\omega) \gt 5\)", r"\(5\,\mathrm{Re}(\omega) \gt 1\)", r"\(5\,\mathrm{Im}(\omega) \lt 1\)", r"\(5\,\mathrm{Re}(\omega) \gt 4\)"),
  ["B"],
  p(r"\(\omega = \frac{5 + 3z}{5(1 - z)}\)",
    r"\(\Rightarrow 5\omega - 5\omega z = 5 + 3z\)",
    r"\(\Rightarrow z = \frac{5\omega - 5}{3 + 5\omega}\)",
    r"given \(|z| \lt 1\)",
    r"\(\Rightarrow \left|\frac{5\omega - 5}{3 + 5\omega}\right| \lt 1\)",
    r"\(\Rightarrow |5\omega - 5| \lt |3 + 5\omega|\)",
    r"\(\Rightarrow |\omega - 1| \lt \left|\frac{3}{5} + \omega\right|\)",
    img(13, 26, (430, 1065, 800, 1375), "complex plane with the vertical line Re(w) = 1/5 drawn to the right of the imaginary axis and the region to its right hatched, marked Re(w) greater than 1/5; the point minus 3/5 is marked on the real axis"),
    r"\(\therefore \mathrm{Re}(\omega) \gt \frac{1}{5}\)"),
  note="The printed solution has typos (3z written as 32, 3/4 in place of 3/5); corrected here. The answer is not affected.")

at(27)

q(14, "Limits and Derivatives",
  p(r"If \(f(x) = [x] - \left[\frac{x}{4}\right]\), \(x \in R\), where \([x]\) denotes the greatest integer function, then :"),
  opts(r"\(\displaystyle\lim_{x \to 4^-} f(x)\) exists but \(\displaystyle\lim_{x \to 4^+} f(x)\) does not exist.",
       r"Both \(\displaystyle\lim_{x \to 4^-} f(x)\) and \(\displaystyle\lim_{x \to 4^+} f(x)\) exist but are not equal.",
       r"\(\displaystyle\lim_{x \to 4^+} f(x)\) exists but \(\displaystyle\lim_{x \to 4^-} f(x)\) does not exist.",
       r"\(f\) is continuous at \(x = 4\)."),
  ["D"],
  p(r"\(f(x) = [x] - \left[\frac{x}{4}\right]\)",
    r"\(\displaystyle\lim_{x \to 4^+} f(x) = \lim_{x \to 4^+}\left\{[x] - \left[\frac{x}{4}\right]\right\} = 4 - 1 = 3\)",
    r"\(\displaystyle\lim_{x \to 4^-} f(x) = \lim_{x \to 4^-}\left\{[x] - \left[\frac{x}{4}\right]\right\} = 3 - 0 = 3\)",
    r"\(f(4) = 3\)",
    r"\(\therefore\) continuous at \(x = 4\)"))

q(15, "Straight Lines",
  p(r"A rectangle is inscribed in a circle with a diameter lying along the line \(3y = x + 7\). If the two adjacent vertices of the rectangle are \((-8, 5)\) and \((6, 5)\), then the area of the rectangle (in sq. units) is :"),
  opts("98", "56", "72", "84"),
  ["D"],
  p(img(15, 27, (180, 800, 380, 990), "rectangle ABCD inscribed in a circle, with A(-8, 5) and B(6, 5) at the bottom, D top left and C(6, K) top right; the line 3y = x + 7 is a diameter passing through the centre and the diagonals AC and BD are drawn"),
    r"Let vertex C be \((6, K)\), then centre of circle \(\left(-1, \frac{5 + K}{2}\right)\) lies on diameter \(3y = x + 7\)",
    r"\(\Rightarrow 3\left(\frac{5 + K}{2}\right) = -1 + 7\)",
    r"\(\Rightarrow K = -1\)",
    r"So \(AB = 14\) and \(BC = 6\)",
    r"Area \(= 14 \times 6 = 84\)"))

q(16, "Relations and Functions",
  p(r"The domain of the definition of the function \(f(x) = \frac{1}{4 - x^2} + \log_{10}(x^3 - x)\) is :"),
  opts(r"\((1, 2) \cup (2, \infty)\)", r"\((-2, -1) \cup (-1, 0) \cup (2, \infty)\)",
       r"\((-1, 0) \cup (1, 2) \cup (2, \infty)\)", r"\((-1, 0) \cup (1, 2) \cup (3, \infty)\)"),
  ["C"],
  p(r"\(f(x) = \frac{1}{4 - x^2} + \log_{10}(x^3 - x)\)",
    r"Let \(f_1 = \frac{1}{4 - x^2}\) and \(f_2 = \log_{10}(x^3 - x)\)",
    r"\(\Rightarrow 4 - x^2 \ne 0\), so \(x \ne \pm 2\)",
    r"\(x^3 - x \gt 0 \Rightarrow x(x - 1)(x + 1) \gt 0\)",
    r"the sign scheme of \(x(x - 1)(x + 1)\) with critical points \(-1, 0, 1\) is \(-, +, -, +\) from left to right, so \(x \in (-1, 0) \cup (1, \infty)\)",
    r"\(x \in (-1, 0) \cup (1, \infty) - \{2\}\)",
    r"\(x \in (-1, 0) \cup (1, 2) \cup (2, \infty)\)"))

at(28)

q(17, "Trigonometric Functions",
  p(r"Two poles standing on a horizontal ground are of heights 5 m and 10 m respectively. The line joining their tops makes and angle of \(15^\circ\) with the ground. Then the distance (in m) between the poles, is :"),
  opts(r"\(10(\sqrt{3} - 1)\)", r"\(5(2 + \sqrt{3})\)", r"\(5(\sqrt{3} + 1)\)", r"\(\frac{5}{2}(2 + \sqrt{3})\)"),
  ["B"],
  p(img(17, 28, (180, 565, 430, 715), "two vertical poles AE (height 5) and BD (height 10) on level ground ED with distance x between them; the line AB from the top of the shorter pole to the top of the taller makes an angle of 15 degrees with the horizontal AC, and BC is 5"),
    r"in \(\Delta ABC \Rightarrow \tan 15^\circ = \frac{5}{x}\)",
    r"\(\Rightarrow 2 - \sqrt{3} = \frac{5}{x}\)",
    r"\(\Rightarrow x = 5(2 + \sqrt{3})\)"))

q(18, "Complex Numbers and Quadratic Equations",
  p(r"If m is chosen in the quadratic equation \((m^2 + 1)x^2 - 3x - (m^2 + 1)^2 = 0\) such that the sum of its roots is greatest, then the absolute difference of the cubes of its roots is :"),
  opts(r"\(8\sqrt{3}\)", r"\(4\sqrt{3}\)", r"\(10\sqrt{5}\)", r"\(8\sqrt{5}\)"),
  ["D"],
  p(r"\((m^2 + 1)x^2 - 3x + (m + 1)^2 = 0\)",
    r"\(\Rightarrow \alpha + \beta = \frac{3}{m^2 + 1}\)",
    r"\(\alpha\beta = \frac{(m + 1)^2}{m^2 + 1}\)",
    r"\(\because \alpha + \beta\) is maximum \(\therefore m^2 + 1\) is minimum",
    r"\(\Rightarrow m = 0\)",
    r"\(\therefore \alpha + \beta = 3\) and \(\alpha\beta = 1\)",
    r"\(|\alpha^3 - \beta^3| = |(\alpha - \beta)(\alpha^2 + \alpha\beta + \beta^2)|\)",
    r"\(= \left|\sqrt{(\alpha + \beta)^2 - 4\alpha\beta}\,\{(\alpha + \beta)^2 - \alpha\beta\}\right|\)",
    r"\(= \left|\sqrt{9 - 4}\,(9 - 1)\right|\)",
    r"\(= 8\sqrt{5}\)"),
  status="NEEDS_REVIEW",
  note="The question as printed has the constant term -(m^2 + 1)^2, which gives product of roots -1 and |a^3 - b^3| = 10 sqrt(13), not among the options. The solution instead works with a constant term (m + 1)^2 (product of roots 1 at m = 0) and reaches 8 sqrt(5), option 4. The question (a sign or the form of the constant term) looks misprinted in the source; the printed question is kept.")

at(29)

q(19, "Integrals",
  p(r"The value of the integral \(\displaystyle\int_0^1 x\cot^{-1}(1 - x^2 + x^4)\,dx\) is :"),
  opts(r"\(\frac{\pi}{4} - \frac{1}{2}\log_e 2\)", r"\(\frac{\pi}{2} - \log_e 2\)", r"\(\frac{\pi}{4} - \log_e 2\)", r"\(\frac{\pi}{2} - \frac{1}{2}\log_e 2\)"),
  ["A"],
  p(r"\(I = \displaystyle\int_0^1 x\cot^{-1}(1 - x^2 + x^4)\,dx\)",
    r"\(I = \displaystyle\int_0^1 x\tan^{-1}\left(\frac{1}{1 - x^2 + x^4}\right)dx\)",
    r"\(I = \displaystyle\int_0^1 x\tan^{-1}\left\lbrace \frac{x^2 - (x^2 - 1)}{1 + x^2(x^2 - 1)}\right\rbrace dx\)",
    r"\(I = \displaystyle\int_0^1 x\{\tan^{-1}x^2 - \tan^{-1}(x^2 - 1)\}dx\)",
    r"let \(x^2 = t \Rightarrow 2x\,dx = dt\)",
    r"\(I = \frac{1}{2}\displaystyle\int_0^1 \{\tan^{-1}t - \tan^{-1}(t - 1)\}dt\)",
    r"\(= \frac{1}{2}\displaystyle\int_0^1 \tan^{-1}t\,dt - \frac{1}{2}\int_0^1 \tan^{-1}(t - 1)\,dt\)",
    r"\(= \frac{1}{2}\displaystyle\int_0^1 \tan^{-1}t\,dt - \frac{1}{2}\int_0^1 \tan^{-1}(-t)\,dt\)",
    r"\(= \frac{1}{2}\displaystyle\int_0^1 \tan^{-1}t\,dt + \frac{1}{2}\int_0^1 \tan^{-1}(t)\,dt\)",
    r"\(= \displaystyle\int_0^1 \tan^{-1}(t)\,dt\)",
    r"\(= \left(t \cdot \tan^{-1}t\right)_0^1 - \displaystyle\int_0^1 \frac{t}{1 + t^2}\,dt\)",
    r"\(= \left(\frac{\pi}{4}\right) - \frac{1}{2}\left[\log(1 + t^2)\right]_0^1\)",
    r"\(= \frac{\pi}{4} - \frac{1}{2}\log_e 2\)"))

q(20, "Three Dimensional Geometry",
  p(r"Let P be the plane, which contains the line of intersection of the planes, \(x + y + z - 6 = 0\) and \(2x + 3y + z + 5 = 0\) and it is perpendicular to the xy-plane. Then the distance of the point \((0, 0, 256)\) from P is equal to :"),
  opts(r"\(205\sqrt{5}\)", r"\(11/\sqrt{5}\)", r"\(63\sqrt{5}\)", r"\(17/\sqrt{5}\)"),
  ["B"],
  p(r"Equation of plane \(P_1 + \lambda P_2 = 0\)",
    r"\((x + y + z - 6) + \lambda(2x + 3y + z + 5) = 0\)",
    r"\(\Rightarrow x(1 + 2\lambda) + y(1 + 3\lambda) + z(1 + \lambda) - 6 + 5\lambda = 0\)",
    r"This plane is \(\perp\) to xy-plane",
    r"\(\therefore 1 + \lambda = 0 \Rightarrow \lambda = -1\)",
    r"So, equation of plane",
    r"\(-x - 2y - 11 = 0\)",
    r"\(\Rightarrow x + 2y + 11 = 0\)",
    r"distance of the point \((0, 0, 256)\) from this plane",
    r"\(= \left|\frac{0 + 0 + 11}{\sqrt{1 + 4}}\right| = \frac{11}{\sqrt{5}}\)"))

at(30)

q(21, "Binomial Theorem",
  p(r"If some three coefficients in the binomial expansion of \((x + 1)^n\) in powers of x are in the ratio 2 : 15 : 70, then the average of these three coefficients is :"),
  opts("232", "964", "625", "227"),
  ["A"],
  p(r"given : \(\frac{{}^nC_{r-1}}{{}^nC_r} = \frac{2}{15} \Rightarrow \frac{r}{n - r + 1} = \frac{2}{15}\)",
    r"\(\Rightarrow 15r = 2n - 2r + 2\)",
    r"\(\Rightarrow 17r = 2n + 2\) ......(1)",
    r"also given \(\frac{{}^nC_r}{{}^nC_{r+1}} = \frac{15}{70} \Rightarrow \frac{r + 1}{n - r} = \frac{3}{14}\)",
    r"\(\Rightarrow 3n - 3r = 14r + 14\)",
    r"\(\Rightarrow 17r = 3n - 14\) ......(2)",
    r"Solving (1) and (2)",
    r"\(n = 16,\ r = 2\)",
    r"average of coefficient \(= \frac{{}^{16}C_1 + {}^{16}C_2 + {}^{16}C_3}{3}\)",
    r"\(= \frac{16 + 120 + 560}{3}\)",
    r"\(= 232\)"))

q(22, "Application of Derivatives",
  p(r"A water tank has the shape of an inverted right circular cone, whose semi-vertical angle is \(\tan^{-1}\left(\frac{1}{2}\right)\). Water is poured into it at a constant rate of 5 cubic meter per minute. Then the rate (in m/min.), at which the level of water is rising at the instant when the depth of water in the tank is 10 m; is :"),
  opts(r"\(1/5\pi\)", r"\(1/10\pi\)", r"\(1/15\pi\)", r"\(2/\pi\)"),
  ["A"],
  p(r"given \(\theta = \tan^{-1}\left(\frac{1}{2}\right)\)",
    img(22, 30, (510, 1060, 710, 1270), "inverted cone with its vertex at the bottom; the water surface has radius r at height h = 10 m above the vertex, and the semi-vertical angle theta is marked at the vertex"),
    r"\(\Rightarrow \tan\theta = \frac{1}{2} = \frac{r}{h}\)",
    r"\(\Rightarrow r = \frac{h}{2}\)",
    r"\(v = \frac{1}{3}\pi r^2 h\)",
    r"\(v = \frac{1}{3}\pi\frac{h^3}{4}\)",
    r"\(\frac{dv}{dt} = \frac{\pi}{12}(3h^2)\frac{dh}{dt}\)",
    r"\(5 = \frac{\pi}{4}(100)\frac{dh}{dt} \Rightarrow \frac{dh}{dt} = \frac{1}{5\pi}\)"))

at(31)

q(23, "Trigonometric Functions",
  p(r"The value of \(\sin 10^\circ \sin 30^\circ \sin 50^\circ \sin 70^\circ\) is :"),
  opts(r"\(\frac{1}{16}\)", r"\(\frac{1}{36}\)", r"\(\frac{1}{18}\)", r"\(\frac{1}{32}\)"),
  ["A"],
  p(r"\(= \sin 10^\circ \sin 30^\circ \sin 50^\circ \sin 70^\circ\)",
    r"\(= \sin 30^\circ\{\sin 10^\circ \sin(60^\circ - 10^\circ)\sin(60^\circ + 10^\circ)\}\)",
    r"\(= \sin 30^\circ\left\{\frac{1}{4}\sin 3(10)^\circ\right\}\)",
    r"\(= \frac{1}{2}\left(\frac{1}{4} \times \frac{1}{2}\right)\)",
    r"\(= \frac{1}{16}\)"))

q(24, "Sets",
  p(r"If \(p \Rightarrow (q \vee r)\) is false, then the truth values of p, q, r are respectively :"),
  opts("F, F, F", "T, F, F", "F, T, T", "T, T, F"),
  ["B"],
  p(r"\(p \Rightarrow (q \vee r)\) is false.",
    r"\((\because T \Rightarrow F = F)\)",
    r"So, \(p = T\), \(q = F\) and \(r = F\)"))

q(25, "Three Dimensional Geometry",
  p(r"The vertices B and C of \(\Delta ABC\) lie on the line, \(\frac{x + 2}{3} = \frac{y - 1}{0} = \frac{z}{4}\) such that \(BC = 5\) units. Then the area (in sq. units) of this triangle, given that the point \(A(1, -1, 2)\), is :"),
  opts(r"\(5\sqrt{17}\)", r"\(\sqrt{34}\)", r"\(2\sqrt{34}\)", "6"),
  ["B"],
  p(img(25, 31, (180, 1090, 510, 1279), "triangle ABC with apex A(1, -1, 2) above the base BC lying on the line (x + 2)/3 = (y - 1)/0 = z/4; D is the foot of the perpendicular from A between B and C, and BC = 5"),
    r"Let any point on the given line be \(D(3\lambda - 2, 1, 4\lambda)\)",
    r"Now \(AD \perp BC\)",
    r"D.R. of \(BC \Rightarrow a_1 = 3,\ b_1 = 0,\ c_1 = 4\)",
    r"D.R. of \(AD \Rightarrow a_2 = 3\lambda - 3,\ b_2 = 2,\ c_2 = 4\lambda - 2\)",
    r"\(\Rightarrow a_1a_2 + b_1b_2 + c_1c_2 = 0\)",
    r"\(\Rightarrow 3(3\lambda - 3) + 0 + 4(4\lambda - 2) = 0\)",
    r"\(\Rightarrow 25\lambda = 17\)",
    r"\(\Rightarrow \lambda = \frac{17}{25}\)",
    r"coordinates of point \(D\left(\frac{1}{25}, 1, \frac{68}{25}\right)\)",
    r"\(AD = \sqrt{\frac{576}{625} + 4 + \frac{324}{25}} = \frac{2}{5}\sqrt{34}\)",
    r"Area of \(\Delta ABC = \frac{1}{2} \times BC \times AD\)",
    r"\(= \frac{1}{2} \times 5 \times \frac{2}{5}\sqrt{34}\)",
    r"\(= \sqrt{34}\)"))

at(32)

q(26, "Differential Equations",
  p(r"If \(\cos x\frac{dy}{dx} - y\sin x = 6x\), \(\left(0 \lt x \lt \frac{\pi}{2}\right)\) and \(y\left(\frac{\pi}{3}\right) = 0\), then \(y\left(\frac{\pi}{6}\right)\) is equal to :"),
  opts(r"\(-\frac{\pi^2}{4\sqrt{3}}\)", r"\(-\frac{\pi^2}{2}\)", r"\(\frac{\pi^2}{2\sqrt{3}}\)", r"\(-\frac{\pi^2}{2\sqrt{3}}\)"),
  ["D"],
  p(r"\(\cos x\frac{dy}{dx} - y\sin x = 6x\)",
    r"\(\Rightarrow \frac{dy}{dx} - y\tan x = 6x\sec x\)",
    r"I.F \(= e^{-\int \tan x\,dx} = e^{-\log_e \sec x} = \frac{1}{\sec x}\)",
    r"\(\therefore\) solution of equation",
    r"\(\Rightarrow y \cdot \frac{1}{\sec x} = \displaystyle\int 6x\sec x \cdot \frac{1}{\sec x}\,dx\)",
    r"\(\Rightarrow \frac{y}{\sec x} = 3x^2 + c\) ........(1)",
    r"given \(y\left(\frac{\pi}{3}\right) = 0\)",
    r"So, \(0 = \frac{3\pi^2}{9} + C\)",
    r"\(\Rightarrow C = -\frac{\pi^2}{3}\)",
    r"Now from (1)",
    r"\(\Rightarrow \frac{y}{\sec x} = 3x^2 - \frac{\pi^2}{3}\)",
    r"at \(x = \frac{\pi}{6}\)",
    r"\(\Rightarrow \frac{\sqrt{3}y}{2} = \frac{3\pi^2}{36} - \frac{\pi^2}{3}\)",
    r"\(\Rightarrow y = -\frac{\pi^2}{2\sqrt{3}}\)"))

at(33)

q(27, "Sequences and Series",
  p(r"If the sum and product of the first three terms in an A.P. are 33 and 1155, respectively, then a value of its 11th term is :"),
  opts(r"\(-25\)", r"\(-35\)", r"\(-36\)", "25"),
  ["A"],
  p(r"Let the three numbers in A.P. be \(a - d,\ a,\ a + d\)",
    r"given that : \(a - d + a + a + d = 33\)",
    r"\(\Rightarrow a = 11\)",
    r"and \((a - d)(a)(a + d) = 1155\)",
    r"\(\Rightarrow a(a^2 - d^2) = 1155\)",
    r"\(\Rightarrow 11(121 - d^2) = 1155\)",
    r"\(\Rightarrow d^2 = 16\)",
    r"\(\Rightarrow d = \pm 4\)",
    r"If \(d = 4\) then first term \(a - d = 7\)",
    r"If \(d = -4\) then first term \(a - d = 15\)",
    r"\(T_{11} = 7 + 10(4) = 47\)",
    r"or \(T_{11} = 15 + 10(-4) = -25\)"))

q(28, "Statistics",
  p(r"The mean and the median of the following ten numbers in increasing order 10, 22, 26, 29, 34, x, 42, 67, 70, y are 42 and 35 respectively, then \(\frac{y}{x}\) is equal to :"),
  opts("7/2", "9/4", "8/3", "7/3"),
  ["D"],
  p(r"mean \(= 42\)",
    r"\(\Rightarrow \frac{10 + 22 + 26 + 29 + 34 + x + 42 + 67 + 70 + y}{10} = 42\)",
    r"\(\Rightarrow 420 = 300 + x + y\)",
    r"\(\Rightarrow x + y = 120\) ......(1)",
    r"and median \(= 35\)",
    r"\(\Rightarrow \frac{34 + x}{2} = 35\)",
    r"\(\Rightarrow x = 36\)",
    r"From (1) \(y = 84\)",
    r"\(\frac{y}{x} = \frac{84}{36} = \frac{7}{3}\)"))

q(29, "Straight Lines",
  p(r"If the two lines \(x + (a - 1)y = 1\) and \(2x + a^2y = 1\) \((a \in R - \{0, 1\})\) are perpendicular, then the distance of their point of intersection from the origin is :"),
  opts(r"\(\frac{2}{5}\)", r"\(\sqrt{\frac{2}{5}}\)", r"\(\frac{2}{\sqrt{5}}\)", r"\(\frac{\sqrt{2}}{5}\)"),
  ["B"],
  p(r"Two lines are perpendicular",
    r"\(\therefore m_1m_2 = -1\)",
    r"\(\Rightarrow \left(\frac{-1}{a - 1}\right)\left(\frac{-2}{a^2}\right) = -1\)",
    r"\(\Rightarrow a^3 - a^2 + 2 = 0\)",
    r"\(\Rightarrow (a + 1)(a^2 - 2a + 2) = 0\)",
    r"\(\therefore a = -1\)",
    r"so lines are \(L_1 : x - 2y + 1 = 0\)",
    r"\(L_2 : 2x + y - 1 = 0\)",
    r"Solving these equations we get point of intersection \(P\left(\frac{1}{5}, \frac{3}{5}\right)\)",
    r"Now distance of P from origin",
    r"\(OP = \sqrt{\frac{1}{25} + \frac{9}{25}} = \sqrt{\frac{2}{5}}\)"),
  note="With a = -1 the first line is x - 2y = 1, i.e. x - 2y - 1 = 0, but the solution prints L1 as x - 2y + 1 = 0 and then uses P(1/5, 3/5), which lies on neither printed-correct line; the intersection of the true lines is (3/5, -1/5). The distance from the origin is sqrt(2/5) either way, so the answer is not affected.")

at(34)

q(30, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(A = \left\{(x, y) : \frac{y^2}{2} \le x \le y + 4\right\}\) is :"),
  opts("18", "30", r"\(\frac{53}{3}\)", "16"),
  ["A"],
  p(img(30, 34, (430, 540, 790, 810), "parabola y squared equals 2x opening to the right and the line x - y - 4 = 0 meeting it at (2, -2) and (8, 4); the region between the parabola and the line, above the line's lower intersection, is hatched"),
    r"\(y^2 = 2x\) .......(1)",
    r"and \(x - y - 4 = 0\) .......(2)",
    r"solving (1) and (2)",
    r"\((x - 4)^2 = 2x\)",
    r"\(\Rightarrow x^2 - 10x + 16 = 0\)",
    r"\(\Rightarrow x = 8, 2\) and \(y = 4, -2\)",
    r"\(A = \displaystyle\int_{-2}^{4}\left(y + 4 - \frac{y^2}{2}\right)dy\)",
    r"\(A = \left(\frac{y^2}{4} + 4y - \frac{y^3}{3}\right)_{-2}^{4}\)",
    r"\(A = \left(4 + 16 - \frac{64}{6}\right) - \left(1 - 8 + \frac{8}{6}\right) = 18\)"),
  note="The printed antiderivative (y^2/4 + 4y - y^3/3) and its evaluation are wrong; the correct antiderivative is y^2/2 + 4y - y^3/6, which gives 18. The answer 18 is correct.")

paper.save()
