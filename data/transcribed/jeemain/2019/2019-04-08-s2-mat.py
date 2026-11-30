"""8 Apr 2019 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF (memory based)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-08-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(23)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"If three distinct numbers \(a, b, c\) are in G.P. and the equations \(ax^2 + 2bx + c = 0\) and \(dx^2 + 2ex + f = 0\) have a common root, then which one of the following statements is correct ?"),
  opts(r"\(d, e, f\) are in A.P.", r"\(\frac{d}{a}, \frac{e}{b}, \frac{f}{c}\) are in A.P.",
       r"\(d, e, f\) are in G.P.", r"\(\frac{d}{a}, \frac{e}{b}, \frac{f}{c}\) are in G.P."),
  ["B"],
  p(r"\(ax^2 + 2bx + c = 0\) \((b^2 = ac)\)",
    r"\(dx^2 + 2ex + f = 0\)",
    r"The equations have a common root, so \((af - cd)^2 = (2ae - 2bd)(2bf - 2ec)\)",
    r"\(a^2f^2 + c^2d^2 - 2afcd = 4aebf - 4ae^2c - 4b^2df + 4bdec\)",
    r"\(a^2f^2 + c^2d^2 + 4b^2e^2 + 2afcd - 4aebf - 4bdec = 0\)",
    r"\((af + cd - 2be)^2 = 0\)",
    r"\(af + cd = 2be\)",
    r"\(\frac{af}{b^2} + \frac{cd}{b^2} = \frac{2be}{b^2}\)",
    r"\(\frac{af}{ac} + \frac{cd}{ac} = 2\left(\frac{e}{b}\right)\)",
    r"\(\frac{f}{c} + \frac{d}{a} = 2\left(\frac{e}{b}\right)\)",
    r"\(\frac{d}{a}, \frac{e}{b}, \frac{f}{c}\) are in A.P."),
  note="Typos in the printed working (a missing factor in the expansion and a wrong 4b^2df/4b^2e^2 term) are corrected; the answer is unchanged.")

q(2, "Statistics",
  p(r"A student scores the following marks in five tests : 45, 54, 41, 57, 43. His score is not known for the sixth test. If the mean score is 48 in the six tests, then the standard deviation of the marks in six tests is -"),
  opts(r"\(\frac{10}{\sqrt{3}}\)", r"\(\frac{100}{3}\)", r"\(\frac{100}{\sqrt{3}}\)", r"\(\frac{10}{3}\)"),
  ["A"],
  p(r"Let the unknown observation be \(x\).",
    r"\(\frac{45 + 54 + 41 + 57 + 43 + x}{6} = 48\)",
    r"\(x = 48\)",
    r"\(\sigma^2 = \frac{1}{6}\left(45^2 + 54^2 + 41^2 + 57^2 + 43^2 + 48^2\right) - (48)^2\)",
    r"\(\sigma^2 = \frac{1}{6} \times (14024) - (48)^2\)",
    r"\(\sigma^2 = \frac{14024 - (48)^2 \times 6}{6}\)",
    r"\(\sigma^2 = \frac{14024 - 13824}{6}\)",
    r"\(\sigma^2 = \frac{200}{6} = \frac{100}{3}\)",
    r"\(\sigma = \frac{10}{\sqrt{3}}\)"))

at(24)

q(3, "Introduction to Three Dimensional Geometry",
  p(r"If a point \(R(4, y, z)\) lies on the line segment joining the points \(P(2, -3, 4)\) and \(Q(8, 0, 10)\), then the distance of R from the origin is -"),
  opts(r"\(6\)", r"\(\sqrt{53}\)", r"\(2\sqrt{14}\)", r"\(2\sqrt{21}\)"),
  ["C"],
  p(r"Line PQ",
    r"\(\frac{x - 2}{6} = \frac{y + 3}{3} = \frac{z - 4}{6} = \lambda\)",
    r"Let point \(R(6\lambda + 2, 3\lambda - 3, 6\lambda + 4)\)",
    r"given that \(6\lambda + 2 = 4\)",
    r"point \(R(4, -2, 6)\)",
    r"Distance between point R and origin \(= \sqrt{16 + 4 + 36} = \sqrt{56} = 2\sqrt{14}\)"))

q(4, "Sets",
  p(r"Which one of the following statements is not a tautology ?"),
  opts(r"\(p \to (p \vee q)\)", r"\((p \wedge q) \to (\sim p) \vee q\)", r"\((p \wedge q) \to p\)", r"\((p \vee q) \to (p) \vee (\sim q)\)"),
  ["D"],
  '<table><tr><td>\\(p\\)</td><td>\\(q\\)</td><td>\\(p \\vee q\\)</td><td>\\(\\sim q\\)</td><td>\\(p \\vee \\sim q\\)</td><td>\\((p \\vee q) \\to (p \\vee \\sim q)\\)</td></tr>'
  '<tr><td>T</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td></tr>'
  '<tr><td>T</td><td>F</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>'
  '<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>F</td></tr>'
  '<tr><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td></tr></table>',
  note="The fourth column header is misprinted in the source as just '∨ q'; its values are those of ∼q, which is what is written here. Option (1) is printed with a capital P.")

q(5, "Differential Equations",
  p(r"Given that the slope of the tangent to a curve \(y = y(x)\) at any point \((x, y)\) is \(\frac{2y}{x^2}\). If the curve passes through the centre of the circle \(x^2 + y^2 - 2x - 2y = 0\), then its equation is -"),
  opts(r"\(x \log_e |y| = 2(x - 1)\)", r"\(x \log_e |y| = 2(x - 1)\)",
       r"\(x^2 \log_e |y| = -2(x - 1)\)", r"\(x \log_e |y| = x - 1\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} = \frac{2y}{x^2}\)",
    r"\(\frac{dy}{y} = \frac{2}{x^2}dx\)",
    r"\(\log_e |y| = -\frac{2}{x} + c\)",
    r"passes through \((1, 1)\)",
    r"\(0 = -2 + c \qquad c = 2\)",
    r"\(\log_e |y| = -\frac{2}{x} + 2\)",
    r"\(x \log_e |y| = -2 + 2x\)",
    r"\(x \log_e |y| = 2(x - 1)\)"),
  note="Options (1) and (2) are printed identically in the source; the answer is given as [1] and option (2) is kept as printed.")

at(25)

q(6, "Trigonometric Functions",
  p(r"If the lengths of the sides of a triangle are in A. P. and the greatest angle is double the smallest, then a ratio of lengths of the sides of this triangle is -"),
  opts(r"\(5 : 6 : 7\)", r"\(4 : 5 : 6\)", r"\(3 : 4 : 5\)", r"\(5 : 9 : 13\)"),
  ["B"],
  p(r"Let the lengths of the sides be \(a = A - D\) \((D \gt 0)\), \(b = A\), \(c = A + D\).",
    r"\(\sin A, \sin B, \sin C\) are in A.P.",
    r"\(2\sin B = \sin A + \sin C\)",
    r"Let \(A = \theta\), \(C = 2\theta\)",
    r"\(B = \pi - (\theta + 2\theta) = \pi - 3\theta\)",
    r"\(2\sin(\pi - 3\theta) = \sin\theta + \sin 2\theta\)",
    r"\(2\sin 3\theta = \sin\theta + 2\sin\theta\cos\theta\)",
    r"\(2(3 - 4\sin^2\theta) = 1 + 2\cos\theta\)",
    r"\(2(4\cos^2\theta - 1) = 1 + 2\cos\theta\)",
    r"\(8\cos^2\theta - 2\cos\theta - 3 = 0\)",
    r"\(8\cos^2\theta - 6\cos\theta + 4\cos\theta - 3 = 0\)",
    r"\((2\cos\theta + 1)(4\cos\theta - 3) = 0\)",
    r"\(\cos\theta = \frac{-1}{2}\), \(\cos\theta = \frac{3}{4}\)",
    r"\(\cos\theta = -\frac{1}{2}\) is not possible.",
    r"\(\cos\theta = \frac{(A + D)^2 + A^2 - (A - D)^2}{2A(A + D)} = \frac{3}{4}\)",
    r"\(\frac{4AD + A^2}{2A(A + D)} = \frac{3}{4}\)",
    r"\(\frac{4D + A}{2(A + D)} = \frac{3}{4} \Rightarrow A = 5D\)",
    r"\(a = A - D = 4D\)",
    r"\(b = A = 5D\)",
    r"\(c = A + D = 6D\)",
    r"\(a : b : c :: 4 : 5 : 6\)"),
  note="The printed working has several typos (A = 2θ instead of θ, sin²θ written as sin2θ, a missing '-A^2' term and 'A^2' in place of 'A' in the last fraction); corrected here, the answer is unchanged.")

at(26)

q(7, "Continuity and Differentiability",
  p(r"Let \(f : [-1, 3] \to R\) be defined as",
    r"\[f(x) = \begin{cases} |x| + [x], & -1 \le x \lt 1 \\ x + |x|, & 1 \le x \lt 2 \\ x + [x], & 2 \le x \le 3 \end{cases}\]",
    r"Where \([t]\) denotes the greatest integer less than or equal to \(t\). Then, \(f\) is discontinuous at -"),
  opts(r"four or more points", r"only three points", r"only two points", r"only one point"),
  ["B"],
  p(r"\[f(x) = \begin{cases} |x| + [x], & -1 \le x \lt 1 \\ x + |x|, & 1 \le x \lt 2 \\ x + [x], & 2 \le x \le 3 \end{cases}\]",
    r"\(f(x)\) is discontinuous at \(x = 0, 1, 3\)"))

q(8, "Three Dimensional Geometry",
  p(r"The vector equation of the plane through the line of intersection of the planes \(x + y + z = 1\) and \(2x + 3y + 4z = 5\) which is perpendicular to the plane \(x - y + z = 0\) is -"),
  opts(r"\(\vec{r}\cdot(\hat{i} - \hat{k}) - 2 = 0\)", r"\(\vec{r} \times (\hat{i} + \hat{k}) + 2 = 0\)",
       r"\(\vec{r}\cdot(\hat{i} - \hat{k}) + 2 = 0\)", r"\(\vec{r} \times (\hat{i} + \hat{k}) + 2 = 0\)"),
  ["C"],
  p(r"equation of required plane",
    r"\((x + y + z - 1) + \lambda(2x + 3y + 4z - 5) = 0\)",
    r"\(x(1 + 2\lambda) + y(1 + 3\lambda) + z(1 + 4\lambda) - 1 - 5\lambda = 0\) \(\qquad\) ... (i)",
    r"\(x - y + z = 0\) \(\qquad\) ... (ii)",
    r"Plane (i) and (ii) are perpendicular to each other",
    r"\((1 + 2\lambda) + (-1)(1 + 3\lambda) + (1)(1 + 4\lambda) = 0\)",
    r"\(1 + 2\lambda - 1 - 3\lambda + 1 + 4\lambda = 0\)",
    r"\(3\lambda = -1\)",
    r"\(\lambda = -\frac{1}{3}\)",
    r"put in equation (i)",
    r"\(\frac{x}{3} - \frac{z}{3} + \frac{2}{3} = 0\)",
    r"\(x - z + 2 = 0\)",
    r"\(\vec{r}\cdot(\hat{i} - \hat{k}) = -2\)"),
  note="Options (2) and (4) are printed identically in the source, and option (1) is printed without the dot (read as a dot product); the answer [3] is unaffected. The printed working has small typos (a stray '= -' in equation (i), 3 for z) corrected here.")

q(9, "Sequences and Series",
  p(r"The sum \(\displaystyle\sum_{k=1}^{20} k\frac{1}{2^k}\) is equal to"),
  opts(r"\(2 - \frac{21}{2^{20}}\)", r"\(1 - \frac{11}{2^{20}}\)", r"\(2 - \frac{3}{2^{17}}\)", r"\(2 - \frac{11}{2^{19}}\)"),
  ["D"],
  p(r"\(S = \displaystyle\sum_{k=1}^{20} \frac{k}{2^k}\)",
    r"\(S = \frac{1}{2} + \frac{2}{2^2} + \frac{3}{2^3} + \ldots + \frac{20}{2^{20}}\) \(\qquad\) ... (i)",
    r"\(\frac{1}{2}S = \frac{1}{2^2} + \frac{2}{2^3} + \ldots + \frac{20}{2^{21}}\) \(\qquad\) ... (ii)",
    r"equation (i) - (ii)",
    r"\(\frac{1}{2}S = \left(\frac{1}{2} + \frac{1}{2^2} + \frac{1}{2^3} + \ldots + \frac{1}{2^{20}}\right) - \frac{20}{2^{21}}\)",
    r"\(\frac{1}{2}S = \frac{\frac{1}{2}\left(1 - \frac{1}{2^{20}}\right)}{1 - \frac{1}{2}} - \frac{20}{2^{21}}\)",
    r"\(\frac{1}{2}S = 1 - \frac{1}{2^{20}} - \frac{20}{2^{21}}\)",
    r"\(\frac{1}{2}S = 1 - \frac{1}{2^{20}} - \frac{10}{2^{20}}\)",
    r"\(\frac{1}{2}S = 1 - \frac{11}{2^{20}}\)",
    r"\(S = 2 - \frac{11}{2^{19}}\)"))

at(27)

q(10, "Application of Derivatives",
  p(r"The height of a right circular cylinder of maximum volume inscribed in a sphere of radius 3 is -"),
  opts(r"\(2\sqrt{3}\)", r"\(\sqrt{6}\)", r"\(\sqrt{3}\)", r"\(\frac{2}{3}\sqrt{3}\)"),
  ["A"],
  p(img(10, 27, (180, 700, 330, 862), "a right circular cylinder of height H inscribed in a sphere; a right triangle from the centre of the sphere has vertical side h (half the height), horizontal side r (the radius of the cylinder) along the base, and hypotenuse 3 (the radius of the sphere)"),
    r"\(h^2 + r^2 = 9\)",
    r"\(r^2 = 9 - h^2\)",
    r"\(V = \pi r^2(2h)\)",
    r"\(V = 2\pi h(9 - h^2)\)",
    r"\(V = 2\pi(9h - h^3)\)",
    r"\(\frac{dV}{dh} = 0\) \(\qquad\) \(h = \sqrt{3}\)",
    r"Height of cylinder \((H) = 2h = 2\sqrt{3}\)"),
  note="The printed working has typos (V = 2π(9 - 4³), dv/dx); written here as V = 2π(9h - h³) and dV/dh = 0.")

q(11, "Binomial Theorem",
  p(r"If the fourth term in the binomial expansion of \(\left(\sqrt{\frac{1}{x^{1 + \log_{10} x}}} + x^{\frac{1}{12}}\right)^6\) is equal to 200, and \(x \gt 1\), then the value of \(x\) is -"),
  opts(r"\(10\)", r"\(10^3\)", r"\(100\)", r"\(10^4\)"),
  ["A", "B", "C", "D"],
  p(r"\(\left(\left(\frac{1}{x^{1 + \log_{10} x}}\right)^{\frac{1}{2}} + x^{\frac{1}{12}}\right)^6\), \(T_4 = 200\) given",
    r"\(T_4 = {}^6C_3 \left(x\right)^{-\frac{3}{2}(1 + \log_{10} x)} \cdot \left(x^{\frac{1}{12}}\right)^3 = 200\)",
    r"\(20 \cdot x^{-\frac{3}{2}(1 + \log_{10} x) + \frac{1}{4}} = 200\)",
    r"\(x^{-\frac{3}{2}(1 + \log_{10} x) + \frac{1}{4}} = 10\)",
    r"log on both side",
    r"\(\left(-\frac{3}{2}(1 + \log_{10} x) + \frac{1}{4}\right)\log_{10} x = 1\)",
    r"let \(\log_{10} x = t\)",
    r"\(\left(-\frac{3}{2}(1 + t) + \frac{1}{4}\right)t = 1\)",
    r"\(-\frac{3}{2}(t^2 + t) + \frac{t}{4} = 1\)",
    r"\(-6(t^2 + t) + t = 4\)",
    r"\(-6t^2 - 6t + t = 4\)",
    r"\(6t^2 + 5t + 4 = 0\)",
    r"\(\Delta \lt 0\)",
    r"Roots imaginary (Bonus)"),
  status="BONUS",
  key="Career Point answer key (answer given as '1, Bonus')",
  note="The source gives the answer as '[1, Bonus]'. Its own solution reaches 6t^2 + 5t + 4 = 0 with negative discriminant, so no real x exists and the question is a Bonus. Recorded as BONUS with all four options accepted.")

at(28)

q(12, "Conic Sections",
  p(r"In an ellipse, with centre at the origin, if the difference of the lengths of major axis and minor axis is 10 and one of the foci is at \((0, 5\sqrt{3})\), then the length of its latus rectum is -"),
  opts(r"\(5\)", r"\(6\)", r"\(8\)", r"\(10\)"),
  ["A"],
  p(r"Given that \(2b - 2a = 10\)",
    r"\(b - a = 5\) \(\qquad\) ...(i)",
    r"given that \(2be = 10\sqrt{3}\)",
    r"\(be = 5\sqrt{3}\)",
    r"\(b^2e^2 = 75\)",
    r"\((b^2 - a^2) = 75\)",
    r"\((b - a)(b + a) = 75\)",
    r"\(5(b + a) = 75\)",
    r"\(b + a = 15\) \(\qquad\) ... (ii)",
    r"from equation (i) and equation (ii)",
    r"\(b = 10\)",
    r"\(a = 5\)",
    r"length of latus rectum \(= \frac{2a^2}{b}\)",
    r"\(= \frac{2 \times 25}{10} = 5\)"))

at(29)

q(13, "Vector Algebra",
  p(r"Let \(\vec{a} = 3\hat{i} + 2\hat{j} + x\hat{k}\) and \(\vec{b} = \hat{i} - \hat{j} + \hat{k}\), for some real \(x\). Then \(|\vec{a} \times \vec{b}| = r\) is possible if -"),
  opts(r"\(\sqrt{\frac{3}{2}} \lt r \le 3\sqrt{\frac{3}{2}}\)", r"\(r \ge 5\sqrt{\frac{3}{2}}\)",
       r"\(3\sqrt{\frac{3}{2}} \lt r \lt 5\sqrt{\frac{3}{2}}\)", r"\(0 \lt r \le \sqrt{\frac{3}{2}}\)"),
  ["B"],
  p(r"\(\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & 2 & x \\ 1 & -1 & 1 \end{vmatrix}\)",
    r"\(\vec{a} \times \vec{b} = \hat{i}(2 + x) - \hat{j}(3 - x) + \hat{k}(-5)\)",
    r"\(\vec{a} \times \vec{b} = (2 + x)\hat{i} + (x - 3)\hat{j} - 5\hat{k}\)",
    r"\(|\vec{a} \times \vec{b}| = \sqrt{(2 + x)^2 + (x - 3)^2 + 25}\)",
    r"\(= \sqrt{2x^2 - 2x + 38}\)",
    r"\(\ge \sqrt{\frac{75}{2}}\)",
    r"\(\ge 5\sqrt{\frac{3}{2}}\)"))

q(14, "Application of Integrals",
  p(r"Let \(S(\alpha) = \{(x, y) : y^2 \le x,\ 0 \le x \le \alpha\}\) and \(A(\alpha)\) is area of the region \(S(\alpha)\). If for a \(\lambda\), \(0 \lt \lambda \lt 4\), \(A(\lambda) : A(4) = 2 : 5\), then \(\lambda\) equals :"),
  opts(r"\(4\left(\frac{4}{25}\right)^{\frac{1}{3}}\)", r"\(2\left(\frac{2}{5}\right)^{\frac{1}{3}}\)",
       r"\(4\left(\frac{2}{5}\right)^{\frac{1}{3}}\)", r"\(2\left(\frac{4}{25}\right)^{\frac{1}{3}}\)"),
  ["A"],
  p(r"\(\frac{A(\lambda)}{A(4)} = \frac{2}{5}\)",
    r"\(\frac{\int_0^\lambda \sqrt{x}\,dx}{\int_0^4 \sqrt{x}\,dx} = \frac{2}{5}\)",
    r"\(\frac{\lambda^{3/2}}{4^{3/2}} = \frac{2}{5}\)",
    r"\(\lambda^{3/2} = \frac{2}{5} \times 8\)",
    r"\(\lambda = \left(\frac{16}{5}\right)^{2/3}\)",
    r"\(\lambda = 4\left(\frac{2}{5}\right)^{2/3}\)",
    r"\(\lambda = 4\left(\frac{4}{25}\right)^{1/3}\)"),
  note="The printed question has lost some symbols ('y^2 ≤ x, ≤ α', '0 < λ 4', 'then l equals'); read here as 0 ≤ x ≤ α, 0 < λ < 4 and λ, which agrees with the solution.")

at(30)

q(15, "Continuity and Differentiability",
  p(r"If \(f(1) = 1\), \(f'(1) = 3\), then the derivative of \(f(f(f(x))) + (f(x))^2\) at \(x = 1\) is -"),
  opts(r"\(9\)", r"\(12\)", r"\(15\)", r"\(33\)"),
  ["D"],
  p(r"\(f(1) = 1\), \(f'(1) = 3\)",
    r"\(f(f(f(x))) + (f(x))^2\) at \(x = 1\)",
    r"\(f'(f(f(x))) \cdot f'(f(x)) \cdot f'(x) + 2f(x)f'(x)\)",
    r"\(f'(f(f(1))) \cdot f'(f(1)) \cdot f'(1) + 2f(1)f'(1)\)",
    r"\(f'(f(1)) \cdot f'(1) \cdot f'(1) + 2f'(1)\)",
    r"\(3 \times 3 \times 3 + (2 \times 3)\)",
    r"\(27 + 6 = 33\)"))

q(16, "Conic Sections",
  p(r"The tangent and the normal lines at the point \((\sqrt{3}, 1)\) to the circle \(x^2 + y^2 = 4\) and the x-axis form a triangle. The area of this triangle (in square units) is -"),
  opts(r"\(\frac{4}{\sqrt{3}}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{\sqrt{3}}\)", r"\(\frac{2}{\sqrt{3}}\)"),
  ["D"],
  p(img(16, 30, (185, 600, 470, 845), "circle x squared plus y squared equals 4 centred at the origin O(0, 0) with the x-axis and y-axis; the point P(root 3, 1) on the circle in the first quadrant; the tangent at P is a line sloping down to the right meeting the x-axis at A just outside the circle; the triangle OPA is shaded"),
    r"equation of tangent",
    r"\(\sqrt{3}x + y = 4\)",
    r"point \(A\left(\frac{4}{\sqrt{3}}, 0\right)\)",
    r"Area of \(\Delta OPA = \frac{1}{2} \times \frac{4}{\sqrt{3}} \times 1 = \frac{2}{\sqrt{3}}\)"))

q(17, "Probability",
  p(r"The minimum number of times one has to toss a fair coin so that the probability of observing at least one head is at least 90% is -"),
  opts(r"\(4\)", r"\(5\)", r"\(3\)", r"\(2\)"),
  ["A"],
  p(r"\(P(\text{at least one head}) = 1 - P(\text{no head}) \ge \frac{90}{100}\)",
    r"\(1 - \left(\frac{1}{2}\right)^n \ge \frac{9}{10}\)",
    r"\(\left(\frac{1}{2}\right)^n \le \frac{10}{100}\) \(\qquad\) \(2^n \ge 10\)",
    r"least value of \(n\) is 4"))

at(31)

q(18, "Relations and Functions",
  p(r"Let \(f(x) = a^x\) \((a \gt 0)\) be written as \(f(x) = f_1(x) + f_2(x)\), where \(f_1(x)\) is an even function and \(f_2(x)\) is an odd function. Then \(f_1(x + y) + f_1(x - y)\) equals"),
  opts(r"\(2f_1(x + y)f_2(x - y)\)", r"\(2f_1(x + y)f_1(x - y)\)", r"\(2f_1(x)f_2(y)\)", r"\(2f_1(x)f_1(y)\)"),
  ["D"],
  p(r"\(f(x) = \left(\frac{f(x) + f(-x)}{2}\right) + \left(\frac{f(x) - f(-x)}{2}\right)\)",
    r"the first bracket is even and the second is odd",
    r"\(f_1(x) = \frac{f(x) + f(-x)}{2}\)",
    r"\(f_1(x + y) + f_1(x - y) = \frac{a^{x+y} + a^{-x-y}}{2} + \frac{a^{x-y} + a^{y-x}}{2}\)",
    r"\(= \frac{1}{2}\left[a^x(a^y + a^{-y}) + a^{-x}(a^{-y} + a^y)\right]\)",
    r"\(= \frac{1}{2}(a^x + a^{-x})(a^y + a^{-y})\)",
    r"\(= \frac{1}{2}\left(\frac{a^x + a^{-x}}{2}\right)\left(\frac{a^y + a^{-y}}{2}\right) \times 4\)",
    r"\(= 2f_1(x)f_1(y)\)"))

q(19, "Straight Lines",
  p(r"Suppose that the points \((h, k)\), \((1, 2)\) and \((-3, 4)\) lie on the line \(L_1\). If a line \(L_2\) passing through the points \((h, k)\) and \((4, 3)\) is perpendicular to \(L_1\), then \(\frac{k}{h}\) equals -"),
  opts(r"\(-\frac{1}{7}\)", r"\(\frac{1}{3}\)", r"\(0\)", r"\(3\)"),
  ["B"],
  p(r"equation of line passes through \((1, 2)\) and \((-3, 4)\)",
    r"\((y - 2) = \frac{4 - 2}{-3 - 1}(x - 1)\)",
    r"\((y - 2) = -\frac{1}{2}(x - 1)\)",
    r"\(2y - 4 = -x + 1\)",
    r"\(x + 2y = 5\) \(\qquad\) ... (i)",
    r"line perpendicular to it: \(2x - y = \lambda\), passes through \((4, 3)\)",
    r"\(2x - y = 5\) \(\qquad\) .... (2) \(\qquad\) \(\lambda = 5\)",
    r"Intersection point of line (i) and line (ii) is \((3, 1)\)",
    r"\(\frac{k}{h} = \frac{1}{3}\)"))

q(20, "Determinants",
  p(r"If the system of linear equations",
    r"\(x - 2y + kz = 1\)",
    r"\(2x + y + z = 2\)",
    r"\(3x - y - kz = 3\)",
    r"has a solution \((x, y, z)\), \(z \ne 0\), then \((x, y)\) lies on the straight line whose equation is -"),
  opts(r"\(4x - 3y - 4 = 0\)", r"\(3x - 4y - 4 = 0\)", r"\(3x - 4y - 1 = 0\)", r"\(4x - 3y - 1 = 0\)"),
  ["A"],
  p(r"\(x - 2y + kz = 1\) \(\qquad\) .... (i)",
    r"\(2x + y + z = 2\) \(\qquad\) ... (ii)",
    r"\(3x - y - kz = 3\) \(\qquad\) ... (iii)",
    r"for locus of \((x, y)\)",
    r"equation (i) + (iii)",
    r"\(4x - 3y = 4\)",
    r"\(4x - 3y - 4 = 0\)"))

at(32)

q(21, "Conic Sections",
  p(r"The tangent to the parabola \(y^2 = 4x\) at the point where it intersects the circle \(x^2 + y^2 = 5\) in the first quadrant, passes through the point -"),
  opts(r"\(\left(-\frac{1}{3}, \frac{4}{3}\right)\)", r"\(\left(\frac{3}{4}, \frac{7}{4}\right)\)",
       r"\(\left(\frac{1}{4}, \frac{3}{4}\right)\)", r"\(\left(-\frac{1}{4}, \frac{1}{2}\right)\)"),
  ["B"],
  p(r"\(y^2 = 4x\) \(\qquad\) ... (i)",
    r"\(x^2 + y^2 = 5\) \(\qquad\) .... (ii)",
    r"for point of intersection",
    r"\(x^2 + 4x - 5 = 0\)",
    r"\((x + 5)(x - 1) = 0\)",
    r"\(x = -5\) (not possible), \(x = 1\), so \(y = \pm 2\)",
    r"Point in first quadrant \((1, 2)\)",
    r"Tangent at \((1, 2)\)",
    r"\(2y = 4\left(\frac{x + 1}{2}\right)\)",
    r"\(y = x + 1\)",
    r"point \(\left(\frac{3}{4}, \frac{7}{4}\right)\) lies on tangent"))

q(22, "Permutations and Combinations",
  p(r"The number of four-digit numbers strictly greater than 4321 that can be formed using the digits 0, 1, 2, 3, 4, 5 (repetition of digits is allowed) is -"),
  opts(r"\(306\)", r"\(360\)", r"\(310\)", r"\(288\)"),
  ["C"],
  p(r"Given digits are 0, 1, 2, 3, 4, 5; we require four-digit numbers greater than 4321.",
    r"Thousands digit 5: \(1 \times 6 \times 6 \times 6 = 216\)",
    r"Thousands digit 4, hundreds digit 4 or 5: \(1 \times 2 \times 6 \times 6 = 72\)",
    r"Thousands digit 4, hundreds digit 3, tens digit 2 to 5: \(1 \times 1 \times 4 \times 6 = 24\)",
    r"Subtract the two cases 4320 and 4321 from the last group: total cases \(= 22\)",
    r"total \(= 216 + 72 + 22 = 310\)"))

at(33)

q(23, "Complex Numbers and Quadratic Equations",
  p(r"The number of integral value of \(m\) for which the equation \((1 + m^2)x^2 - 2(1 + 3m)x + (1 + 8m) = 0\) has no real root is -"),
  opts(r"\(1\)", r"infinitely many", r"\(3\)", r"\(2\)"),
  ["B"],
  p(r"\(4(1 + 3m)^2 - 4 \times (1 + m^2)(1 + 8m) \lt 0\)",
    r"\(1 + 9m^2 + 6m - (1 + 8m + m^2 + 8m^3) \lt 0\)",
    r"\(1 + 9m^2 + 6m - 1 - 8m - m^2 - 8m^3 \lt 0\)",
    r"\(-8m^3 + 8m^2 - 2m \lt 0\)",
    r"\(8m^3 - 8m^2 + 2m \gt 0\)",
    r"\(m(4m^2 - 4m + 2) \gt 0\)",
    r"\(m[(2m - 1)^2 + 1] \gt 0\)",
    r"\(m \gt 0\)"),
  note="The printed equation ends '+ 8m) = 0' (the opening '(1 +' is lost); the solution's discriminant uses the constant term (1 + 8m), so it is written that way here.")

q(24, "Integrals",
  p(r"Let \(f(x) = \displaystyle\int_0^x g(t)\,dt\), where \(g\) is a non-zero even function. If \(f(x + 5) = g(x)\), then \(\displaystyle\int_0^x f(t)\,dt\) equals-"),
  opts(r"\(5\displaystyle\int_{x+5}^{5} g(t)\,dt\)", r"\(2\displaystyle\int_5^{x+5} g(t)\,dt\)",
       r"\(\displaystyle\int_5^{x+5} g(t)\,dt\)", r"\(\displaystyle\int_{x+5}^{5} g(t)\,dt\)"),
  ["D"],
  p(r"\(f(0) = \displaystyle\int_0^0 g(t)\,dt = 0\)",
    r"\(f(0) = 0\) and \(f'(x) = g(x)\) is even, so that \(f(x)\) is an odd function",
    r"\(f(x + 5) = f(-x + 5) = g(x) = g(-x)\)",
    r"\(I = \displaystyle\int_0^x f(t)\,dt\)",
    r"\(z = t + 5\)",
    r"\(I = \displaystyle\int_5^{x+5} f(z - 5)\,dz\)",
    r"\(I = \displaystyle\int_5^{x+5} f(-(5 - z))\,dz\)",
    r"\(I = -\displaystyle\int_5^{x+5} f(5 - z)\,dz\)",
    r"\(I = \displaystyle\int_{x+5}^{5} f(5 - z)\,dz\)",
    r"\(I = \displaystyle\int_{x+5}^{5} g(z)\,dz\)",
    r"\(I = \displaystyle\int_{x+5}^{5} g(t)\,dt\)"),
  note="The printed working drops the minus sign from f(-(5 - z)) = -f(5 - z) and then still reverses the limits; the sign is restored here. The answer is unchanged.")

at(34)

q(25, "Complex Numbers and Quadratic Equations",
  p(r"If \(z = \frac{\sqrt{3}}{2} + \frac{i}{2}\) \((i = \sqrt{-1})\), then \((1 + iz + z^5 + iz^8)^9\) is equal to -"),
  opts(r"\(0\)", r"\(-1\)", r"\((-1 + 2i)^9\)", r"\(1\)"),
  ["B"],
  p(r"\(z = \frac{\sqrt{3}}{2} + \frac{i}{2} = \left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)\)",
    r"\((1 + iz + z^5 + iz^8)^9\)",
    r"\(\left(1 + i\frac{\sqrt{3}}{2} - \frac{1}{2} + \cos\frac{5\pi}{6} + i\sin\frac{5\pi}{6} + i\left(\cos\frac{8\pi}{6} + i\sin\frac{8\pi}{6}\right)\right)^9\)",
    r"\(\left(1 + i\frac{\sqrt{3}}{2} - \frac{1}{2} - \frac{\sqrt{3}}{2} + \frac{i}{2} + i\left(-\frac{1}{2} - i\frac{\sqrt{3}}{2}\right)\right)^9\)",
    r"\(\left(1 + i\frac{\sqrt{3}}{2} - \frac{1}{2}\right)^9\)",
    r"\(\left(\frac{1}{2} + i\frac{\sqrt{3}}{2}\right)^9\)",
    r"\(\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right)^9\)",
    r"\(\cos 3\pi + i\sin 3\pi = -1\)"),
  note="The question calls the number x but the options and solution use z; written as z. The printed working has typos (p for i, a leading i, exponent 3 instead of 9) corrected here.")

q(26, "Conic Sections",
  p(r"If the eccentricity of the standard hyperbola passing through the point \((4, 6)\) is 2, then the equation of the tangent to the hyperbola at \((4, 6)\) is -"),
  opts(r"\(2x - y - 2 = 0\)", r"\(3x - 2y = 0\)", r"\(2x - 3y + 10 = 0\)", r"\(x - 2y + 8 = 0\)"),
  ["A"],
  p(r"Let equation of hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) passing through \((4, 6)\)",
    r"\(\frac{16}{a^2} - \frac{36}{b^2} = 1\) \(\qquad\) .... (i)",
    r"\(e^2 = 1 + \frac{b^2}{a^2}\)",
    r"\(4 = 1 + \frac{b^2}{a^2}\)",
    r"\(b^2 = 3a^2\) \(\qquad\) ...(ii)",
    r"from (i) and (ii)",
    r"\(a^2 = 4\)",
    r"\(b^2 = 12\)",
    r"\(\frac{x^2}{4} - \frac{y^2}{12} = 1\)",
    r"tangent at \((4, 6)\)",
    r"\(\frac{4x}{4} - \frac{6y}{12} = 1\)",
    r"\(x - \frac{y}{2} = 1\)",
    r"\(2x - y - 2 = 0\)"),
  note="The printed working says 'tangent at (4, 8)' and writes a^2 for e^2; corrected to (4, 6) and e^2. The answer is unchanged.")

at(35)

q(27, "Limits and Derivatives",
  p(r"Let \(f : R \to R\) be a differentiable function satisfying \(f'(3) + f'(2) = 0\). Then \(\displaystyle\lim_{x \to 0}\left(\frac{1 + f(3 + x) - f(3)}{1 + f(2 - x) - f(2)}\right)^{\frac{1}{x}}\) is equal to -"),
  opts(r"\(1\)", r"\(e^{-1}\)", r"\(e\)", r"\(e^2\)"),
  ["A"],
  p(r"\(\displaystyle\lim_{x \to 0}\left(\frac{1 + f(3 + x) - f(3)}{1 + f(2 - x) - f(2)}\right)^{\frac{1}{x}}\) \(\quad (1^\infty)\)",
    r"\(= e^{\displaystyle\lim_{x \to 0} \frac{1}{x}\left[\frac{1 + f(3 + x) - f(3)}{1 + f(2 - x) - f(2)} - 1\right]}\)",
    r"\(= e^{\displaystyle\lim_{x \to 0} \frac{1}{x}\left[\frac{f(3 + x) - f(3) - f(2 - x) + f(2)}{1 + f(2 - x) - f(2)}\right]}\) \(\quad \left(\frac{0}{0}\right)\)",
    r"\(= e^{\displaystyle\lim_{x \to 0} \left(\frac{f(3 + x) - f(3) - f(2 - x) + f(2)}{x}\right) \times \left(\frac{1}{1}\right)}\)",
    r"\(= e^{\displaystyle\lim_{x \to 0} \frac{f'(3 + x) + f'(2 - x)}{1}}\)",
    r"\(= e^{f'(3) + f'(2)} = e^0 = 1\)"))

q(28, "Integrals",
  p(r"If \(\displaystyle\int \frac{dx}{x^3(1 + x^6)^{2/3}} = xf(x)(1 + x^6)^{\frac{1}{3}} + C\) where \(C\) is a constant of integration, then the function \(f(x)\) is equal to"),
  opts(r"\(-\frac{1}{2x^3}\)", r"\(\frac{3}{x^2}\)", r"\(-\frac{1}{2x^2}\)", r"\(-\frac{1}{6x^3}\)"),
  ["A"],
  p(r"\(I = \displaystyle\int \frac{dx}{x^3(1 + x^6)^{2/3}}\)",
    r"\(I = \displaystyle\int \frac{x^{-7}\,dx}{(x^{-6} + 1)^{2/3}}\)",
    r"\(x^{-6} + 1 = t\)",
    r"\(-6x^{-7}\,dx = dt\)",
    r"\(x^{-7}\,dx = -\frac{1}{6}dt\)",
    r"\(I = -\frac{1}{6}\displaystyle\int t^{-2/3}\,dt\)",
    r"\(I = -\frac{1}{6} \times 3(t)^{1/3} + c\)",
    r"\(I = -\frac{1}{2}\left(\frac{1 + x^6}{x^6}\right)^{1/3} + c\)",
    r"\(I = -\frac{1}{2x^2}(1 + x^6)^{1/3} + c\)",
    r"\(xf(x) = -\frac{1}{2x^2}\)",
    r"\(f(x) = -\frac{1}{2x^3}\)"),
  note="The printed question has (1 - x^6) in the integrand but the solution (and the answer) use (1 + x^6); written as (1 + x^6). The printed working also has typos (1 + 2x^6, x^{-b}, a lost minus sign) and ends with f(x) = -1/(2x^2), which does not match its own step xf(x) = -1/(2x^2); the correct f(x) = -1/(2x^3) is option (1), as the key says.")

at(36)

q(29, "Determinants",
  p(r"Let the number \(2, b, c\) be in an A.P. and \(A = \begin{bmatrix} 1 & 1 & 1 \\ 2 & b & c \\ 4 & b^2 & c^2 \end{bmatrix}\). If \(\det(A) \in [2, 16]\), then \(c\) lies in the interval -"),
  opts(r"\((2 + 2^{3/4}, 4)\)", r"\([4, 6]\)", r"\([3, 2 + 2^{3/4}]\)", r"\([2, 3)\)"),
  ["B"],
  p(r"\(|A| = (2 - b)(b - c)(c - 2)\)",
    r"\(2, b, c\) are in A.P.",
    r"\(b = \frac{2 + c}{2}\)",
    r"\(\det(A) = \frac{1}{4}(c - 2)^3\)",
    r"\(2 \le \frac{1}{4}(c - 2)^3 \le 16\)",
    r"\(8 \le (c - 2)^3 \le 64\)",
    r"\(2 \le c - 2 \le 4\)",
    r"\(4 \le c \le 6\)"))

q(30, "Trigonometric Functions",
  p(r"Two vertical poles of heights, 20 m and 80 m stand apart on a horizontal plane. The height (in meters) of the point of intersection of the lines joining the top of each pole to the foot of the other, from this horizontal plane is -"),
  opts(r"\(18\)", r"\(16\)", r"\(15\)", r"\(12\)"),
  ["B"],
  p(img(30, 36, (180, 700, 410, 865), "two vertical poles on a horizontal line, the left one of height 20 and the right one of height 80; the line from the top of each pole to the foot of the other cross at a point at height h above the ground; the foot of the perpendicular from that point splits the ground distance into x on the left and y on the right"),
    r"\(\frac{h}{x} = \frac{80}{x + y}\) \(\qquad\) \(\frac{h}{y} = \frac{20}{x + y}\)",
    r"\(h = \frac{80}{1 + (y/x)}\) \(\ldots\) (i) \(\qquad\) \(h = \frac{20}{\left(\frac{x}{y}\right) + 1}\)",
    r"\(h = \frac{80}{1 + \frac{h}{20 - h}}\) \(\qquad\) \(\frac{x}{y} + 1 = \frac{20}{h}\)",
    r"\(h = 4(20 - h)\) \(\qquad\) \(\frac{x}{y} = \frac{20}{h} - 1\)",
    r"\(h = 80 - 4h\) \(\qquad\) \(\frac{x}{y} = \frac{20 - h}{h}\)",
    r"\(5h = 80\) \(\qquad\) \(\frac{x}{y} = \frac{h}{20 - h}\)",
    r"\(h = 16\)"))

paper.save()
