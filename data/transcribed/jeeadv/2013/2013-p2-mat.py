"""JEE Advanced 2013 Paper 2, Maths (Q41 - Q60 as printed), from the official paper with answers printed under each question; worked solutions from Resonance's solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(30)

q(41, "Complex Numbers and Quadratic Equations",
  p(r"Let \(w = \frac{\sqrt{3} + i}{2}\) and \(P = \{w^n : n = 1, 2, 3, \ldots\}\). Further \(H_1 = \left\lbrace z \in \mathbb{C} : \mathrm{Re}\,z > \frac{1}{2}\right\rbrace\) and \(H_2 = \left\lbrace z \in \mathbb{C} : \mathrm{Re}\,z < \frac{-1}{2}\right\rbrace\), where \(\mathbb{C}\) is the set of all complex numbers. If \(z_1 \in P \cap H_1\), \(z_2 \in P \cap H_2\) and \(O\) represents the origin, then \(\angle z_1 O z_2 =\)"),
  opts(r"\(\frac{\pi}{2}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{2\pi}{3}\)", r"\(\frac{5\pi}{6}\)"),
  ["C", "D"],
  p(r"\(P = w^n = \cos\frac{n\pi}{6} + i\sin\frac{n\pi}{6}\), \(H_1 = \mathrm{Re}\,z > \frac{1}{2}\)",
    r"\(z_1 = P \cap H_1 = \frac{\sqrt{3} + i}{2},\ \frac{\sqrt{3} - i}{2}\)",
    r"\(z_2 = P \cap H_2 = -1,\ \frac{-\sqrt{3} + i}{2},\ \frac{-\sqrt{3} - i}{2}\)",
    r"\(\angle z_1 O z_2 = \frac{2\pi}{3},\ \frac{5\pi}{6},\ \pi\)",
    img(41, 40, (570, 1130, 960, 1440), "Argand diagram with the points z1 at (sqrt3 + i)/2 and (sqrt3 - i)/2 and z2 at -1, (-sqrt3 + i)/2 and (-sqrt3 - i)/2, with the angles pi/6 and 5pi/6 marked", src="sol")),
  multi=True)

q(42, "Relations and Functions",
  p(r"If \(3^x = 4^{x-1}\), then \(x =\)"),
  opts(r"\(\frac{2\log_3 2}{2\log_3 2 - 1}\)", r"\(\frac{2}{2 - \log_2 3}\)", r"\(\frac{1}{1 - \log_4 3}\)", r"\(\frac{2\log_2 3}{2\log_2 3 - 1}\)"),
  ["A", "B", "C"],
  p(r"\(3^x = 4^{x-1}\)",
    r"\(x = (x - 1)\log_3 4\)",
    r"\(x(1 - 2\log_3 2) = -2\log_3 2\)",
    r"\(x = \frac{2\log_3 2}{2\log_3 2 - 1}\)  (A)",
    "Again,",
    r"\(x\log_2 3 = (x - 1)\cdot 2\)",
    r"\(x(\log_2 3 - 2) = -2\)",
    r"\(x = \frac{2}{2 - \log_2 3}\)  (B)",
    r"\(x = \frac{1}{1 - \frac{1}{2}\log_2 3} = \frac{1}{1 - \log_4 3}\)  (C)"),
  multi=True)

at(31)

q(43, "Matrices",
  p(r"Let \(\omega\) be a complex cube root of unity with \(\omega \neq 1\) and \(P = [p_{ij}]\) be a \(n \times n\) matrix with \(p_{ij} = \omega^{i+j}\). Then \(P^2 \neq 0\), when \(n =\)"),
  opts("57", "55", "58", "56"),
  ["B", "C", "D"],
  p(r"\(n = 1\): \(P = [\omega^2]\), \(P^2 = [\omega^4] \neq 0\)",
    r"\(n = 2\): \(P = \begin{bmatrix} \omega^2 &amp; \omega^3 \\ \omega^3 &amp; \omega^4 \end{bmatrix} = \begin{bmatrix} \omega^2 &amp; 1 \\ 1 &amp; \omega \end{bmatrix}\), \(P^2 = \begin{bmatrix} \omega^4 + 1 &amp; \cdots \\ \cdots &amp; \cdots \end{bmatrix} \neq 0\)",
    r"\(n = 3\): \(P = \begin{bmatrix} \omega^2 &amp; 1 &amp; \omega \\ 1 &amp; \omega &amp; \omega^2 \\ \omega &amp; \omega^2 &amp; 1 \end{bmatrix}\), \(P^2 = \begin{bmatrix} 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \\ 0 &amp; 0 &amp; 0 \end{bmatrix}\)",
    r"Similarly \(P^2 \neq 0\) when \(n\) is not a multiple of 3."),
  multi=True)

q(44, "Application of Derivatives",
  p(r"The function \(f(x) = 2|x| + |x + 2| - ||x + 2| - 2|x||\) has a local minimum or a local maximum at \(x =\)"),
  opts(r"\(-2\)", r"\(\frac{-2}{3}\)", "2", r"\(\frac{2}{3}\)"),
  ["A", "B"],
  p(r"\(f(x) = 2|x| + |x + 2| - ||x + 2| - 2|x||\)",
    r"\[f(x) = \begin{cases} -2x - 4 &amp; x \le -2 \\ 2x + 4 &amp; -2 \lt x \le -2/3 \\ -4x &amp; -2/3 \lt x \le 0 \\ 4x &amp; 0 \lt x \le 2 \\ 2x + 4 &amp; x \gt 2 \end{cases}\]",
    r"Graph of \(y = f(x)\) is",
    img(44, 42, (640, 295, 965, 615), "graph of y = f(x) with pieces -2x-4, 2x+4, -4x, 4x and 2x+4, touching zero at x = -2 and x = 0 and peaking at 8/3 at x = -2/3", src="sol"),
    r"minima at \(x = -2, 0\); maxima at \(x = -2/3\)"),
  multi=True)

q(45, "Integrals",
  p(r"For \(a \in \mathbb{R}\) (the set of all real numbers), \(a \neq -1\),",
    r"\[\lim_{n \to \infty} \frac{(1^a + 2^a + \ldots + n^a)}{(n + 1)^{a-1}\left[(na + 1) + (na + 2) + \ldots + (na + n)\right]} = \frac{1}{60}\]",
    r"Then \(a =\)"),
  opts("5", "7", r"\(\frac{-15}{2}\)", r"\(\frac{-17}{2}\)"),
  ["B"],
  p(r"\[\frac{2\sum r^a}{(n + 1)^{a-1}(2n^2 a + n^2 + n)}\]",
    r"\[\frac{2\sum_{r=1}^{n} \left(\frac{r}{n}\right)^a}{(1 + 1/n)^{a-1}(2na + n + 1)}\]",
    r"\[\frac{2\int_0^1 x^a\,dx}{2a + 1}\]",
    r"\[\frac{2}{(2a + 1)(a + 1)} = \frac{1}{60}\]",
    r"\(120 = (2a + 1)(a + 1)\)",
    r"\(a = 7, -17/2\)"),
  multi=True,
  note="Resonance's answer: B, D (its working gives a = 7 and a = -17/2). The official answer is B only: for a < -1 the sum does not tend to the integral, so a = -17/2 does not satisfy the limit.")

at(32)

q(46, "Conic Sections",
  p(r"Circle(s) touching \(x\)-axis at a distance 3 from the origin and having an intercept of length \(2\sqrt{7}\) on \(y\)-axis is (are)"),
  opts(r"\(x^2 + y^2 - 6x + 8y + 9 = 0\)", r"\(x^2 + y^2 - 6x + 7y + 9 = 0\)",
       r"\(x^2 + y^2 - 6x - 8y + 9 = 0\)", r"\(x^2 + y^2 - 6x - 7y + 9 = 0\)"),
  ["A", "C"],
  p(r"Let \(x^2 + y^2 + 2gx + 2fy + c = 0\)",
    r"\(g^2 - c = 0 \Rightarrow g^2 = c\)  ...(i)",
    r"\(2\sqrt{f^2 - c} = 2\sqrt{7} \Rightarrow f^2 - c = 7\)  ...(ii)",
    r"\(9 + 0 + 6g + 0 + c = 0 \Rightarrow 9 + 6g + g^2 = 0 \Rightarrow (g + 3)^2 = 0\)",
    r"\(g = -3\), \(\therefore c = 9\)",
    r"\(f^2 = 16\), \(f = \pm 4\)",
    r"\(\therefore x^2 + y^2 - 6x \pm 8y + 9 = 0\)"),
  multi=True)

q(47, "Three Dimensional Geometry",
  p(r"Two lines \(L_1 : x = 5,\ \frac{y}{3 - \alpha} = \frac{z}{-2}\) and \(L_2 : x = \alpha,\ \frac{y}{-1} = \frac{z}{2 - \alpha}\) are coplanar. Then \(\alpha\) can take value(s)"),
  opts("1", "2", "3", "4"),
  ["A", "D"],
  p(r"\(\frac{x - 5}{0} = \frac{-y}{\alpha - 3} = \frac{z}{-2}\)",
    r"\(\frac{x - \alpha}{0} = \frac{y}{-1} = \frac{z}{2 - \alpha}\)",
    r"\[\begin{vmatrix} 5 - \alpha &amp; 0 &amp; 0 \\ 0 &amp; 3 - \alpha &amp; -2 \\ 0 &amp; -1 &amp; 2 - \alpha \end{vmatrix} = 0\]",
    r"\((5 - \alpha)((3 - \alpha)(2 - \alpha) - 2) = 0\)",
    r"\((\alpha - 5)(\alpha^2 - 5\alpha + 4) = 0\)",
    r"\(\alpha = 1, 4, 5\)"),
  multi=True)

q(48, "Trigonometric Functions",
  p(r"In a triangle \(PQR\), \(P\) is the largest angle and \(\cos P = \frac{1}{3}\). Further the incircle of the triangle touches the sides \(PQ\), \(QR\) and \(RP\) at \(N\), \(L\) and \(M\) respectively, such that the lengths of \(PN\), \(QL\) and \(RM\) are consecutive even integers. Then possible length(s) of the side(s) of the triangle is (are)"),
  opts("16", "18", "24", "22"),
  ["B", "D"],
  p(r"\[\cos P = \frac{(2n + 2)^2 + (2n + 4)^2 - (2n + 6)^2}{2(2n + 2)(2n + 4)} = \frac{1}{3}\]",
    r"\(\Rightarrow \frac{4n^2 - 16}{8(n + 1)(n + 2)} = \frac{1}{3}\)",
    r"\(= \frac{n^2 - 4}{2(n + 1)(n + 2)} = \frac{1}{3} \Rightarrow \frac{n - 2}{2(n + 1)} = \frac{1}{3}\)",
    r"\(3n - 6 = 2n + 2 \Rightarrow n = 8\)",
    r"\(\Rightarrow 2n + 2 = 18,\ 2n + 4 = 20,\ 2n + 6 = 22\)",
    img(48, 40, (715, 340, 950, 550), "triangle PQR with incircle touching PQ at N, QR at L and RP at M; tangent lengths n, n+2 and n+4 from P, Q and R, so the sides are 2n+2, 2n+4 and 2n+6", src="sol")),
  multi=True)

at(33)

_para49 = (r"Let \(S = S_1 \cap S_2 \cap S_3\), where \(S_1 = \{z \in \mathbb{C} : |z| \lt 4\}\), "
           r"\(S_2 = \left\lbrace z \in \mathbb{C} : \mathrm{Im}\left[\frac{z - 1 + \sqrt{3}\,i}{1 - \sqrt{3}\,i}\right] \gt 0\right\rbrace\) and "
           r"\(S_3 = \{z \in \mathbb{C} : \mathrm{Re}\,z \gt 0\}\).")

q(49, "Complex Numbers and Quadratic Equations",
  p(_para49, r"Area of \(S =\)"),
  opts(r"\(\frac{10\pi}{3}\)", r"\(\frac{20\pi}{3}\)", r"\(\frac{16\pi}{3}\)", r"\(\frac{32\pi}{3}\)"),
  ["B"],
  p(r"\(S_1 : x^2 + y^2 \lt 16\)",
    r"\(S_2 : \frac{z - 1 + \sqrt{3}\,i}{1 - i\sqrt{3}} = \frac{(x - 1) + i(y + \sqrt{3})}{1 - \sqrt{3}\,i} = \frac{\{(x - 1) + i(y + \sqrt{3})\}\{1 + \sqrt{3}\,i\}}{1 + 3}\)",
    r"\(S_2 : \frac{(x - 1)\sqrt{3} + y + \sqrt{3}}{9} \gt 0\)",
    r"\(S_2 : \sqrt{3}x + y \gt 0\) and \(S_3 : x \gt 0\)",
    r"\(A = \frac{1}{2}r^2\theta = \frac{1}{2} \times 16 \times \frac{5\pi}{6} = \frac{40\pi}{6} = \frac{20\pi}{3}\)",
    img(49, 45, (570, 75, 930, 300), "circle of radius 4 centred at the origin with the region to the right of the y-axis and above the line y = -sqrt3 x shaded, a sector of angle 150 degrees; the point (1, -sqrt3) lies on the line", src="sol")))

q(50, "Complex Numbers and Quadratic Equations",
  p(_para49, r"\(\min_{z \in S} |1 - 3i - z| =\)"),
  opts(r"\(\frac{2 - \sqrt{3}}{2}\)", r"\(\frac{2 + \sqrt{3}}{2}\)", r"\(\frac{3 - \sqrt{3}}{2}\)", r"\(\frac{3 + \sqrt{3}}{2}\)"),
  ["C"],
  p(r"\(\min_{z \in S} |1 - 3i - z|\) = perpendicular distance of the point \((1, -3)\) from the line \(\sqrt{3}x + y = 0\)",
    r"\(\left|\frac{\sqrt{3} - 3}{\sqrt{3} + 1}\right| = \left|\frac{\sqrt{3} - 3}{2}\right| = \frac{3 - \sqrt{3}}{2}\)"),
  note="Resonance's working writes the line as \\(\\sqrt{3}x + 4y = 0\\); the line bounding \\(S_2\\) is \\(\\sqrt{3}x + y = 0\\), which gives the answer shown.")

at(34)

_para51 = r"A box \(B_1\) contains 1 white ball, 3 red balls and 2 black balls. Another box \(B_2\) contains 2 white balls, 3 red balls and 4 black balls. A third box \(B_3\) contains 3 white balls, 4 red balls and 5 black balls."

q(51, "Probability",
  p(_para51, r"If 1 ball is drawn from each of the boxes \(B_1\), \(B_2\) and \(B_3\), the probability that all 3 drawn balls are of the same colour is"),
  opts(r"\(\frac{82}{648}\)", r"\(\frac{90}{648}\)", r"\(\frac{558}{648}\)", r"\(\frac{566}{648}\)"),
  ["A"],
  p(r"\(P(WWW) + P(RRR) + P(BBB)\)",
    r"\(\left(\frac{1}{6} \times \frac{2}{9} \times \frac{3}{12}\right) + \left(\frac{3}{6} \times \frac{3}{9} \times \frac{4}{12}\right) + \left(\frac{2}{6} \times \frac{4}{9} \times \frac{5}{12}\right) \Rightarrow \frac{6 + 36 + 40}{6 \times 9 \times 12} \Rightarrow \frac{82}{648}\)"))

q(52, "Probability",
  p(_para51, r"If 2 balls are drawn (without replacement) from a randomly selected box and one of the balls is white and the other ball is red, the probability that these 2 balls are drawn from box \(B_2\) is"),
  opts(r"\(\frac{116}{181}\)", r"\(\frac{126}{181}\)", r"\(\frac{65}{181}\)", r"\(\frac{55}{181}\)"),
  ["D"],
  p(r"\(P\)(ball drawn from box 2 / one is W, one is R) \(= \frac{P(A \cap B)}{P(B)}\)",
    r"\[= \frac{\frac{1}{3} \times \frac{2 \times 3}{{}^9C_2}}{\frac{1}{3}\left[\frac{1 \times 3}{{}^6C_2} + \frac{2 \times 3}{{}^9C_2} + \frac{3 \times 4}{{}^{12}C_2}\right]}\]",
    r"\[= \frac{\frac{2 \times 3 \times 2}{9 \times 8}}{\frac{3 \times 2}{6 \times 5} + \frac{2 \times 6 \times 2}{9 \times 8} + \frac{3 \times 4 \times 2}{12 \times 11}}\]",
    r"\[= \frac{\frac{1}{6}}{\frac{1}{5} + \frac{1}{6} + \frac{2}{11}} = \frac{\frac{1}{6}}{\frac{66 + 55 + 60}{55 \times 60}} = \frac{55}{181}\]"))

at(35)

_para53 = r"Let \(f : [0, 1] \rightarrow \mathbb{R}\) (the set of all real numbers) be a function. Suppose the function \(f\) is twice differentiable, \(f(0) = f(1) = 0\) and satisfies \(f''(x) - 2f'(x) + f(x) \ge e^x\), \(x \in [0, 1]\)."

q(53, "Application of Derivatives",
  p(_para53, r"Which of the following is true for \(0 \lt x \lt 1\)?"),
  opts(r"\(0 \lt f(x) \lt \infty\)", r"\(-\frac{1}{2} \lt f(x) \lt \frac{1}{2}\)", r"\(-\frac{1}{4} \lt f(x) \lt 1\)", r"\(-\infty \lt f(x) \lt 0\)"),
  ["D"],
  p(r"\(f''(x) - 2f'(x) + f(x) \ge e^x\)",
    r"\(f''(x)e^{-x} - f'(x)e^{-x} - f'(x)e^{-x} + f(x)e^{-x} \ge 1\)",
    r"\(\frac{d}{dx}\left(f'(x)e^{-x}\right) - \frac{d}{dx}\left(f(x)e^{-x}\right) \ge 1\)",
    r"\(\frac{d}{dx}\left(f'(x)e^{-x} - f(x)e^{-x}\right) \ge 1\)",
    r"\(\Rightarrow \frac{d^2}{dx^2}\left(e^{-x}f(x)\right) \ge 1\ \ \forall x \in [0, 1]\)",
    r"Let \(\phi(x) = e^{-x}f(x)\), so \(\phi(x)\) is concave upward.",
    r"\(f(0) = f(1) = 0 \Rightarrow \phi(0) = 0 = \phi(1) \Rightarrow \phi(x) \lt 0 \Rightarrow f(x) \lt 0\)"))

q(54, "Application of Derivatives",
  p(_para53, r"If the function \(e^{-x}f(x)\) assumes its minimum in the interval \([0, 1]\) at \(x = \frac{1}{4}\), which of the following is true?"),
  opts(r"\(f'(x) \lt f(x),\ \frac{1}{4} \lt x \lt \frac{3}{4}\)", r"\(f'(x) \gt f(x),\ 0 \lt x \lt \frac{1}{4}\)",
       r"\(f'(x) \lt f(x),\ 0 \lt x \lt \frac{1}{4}\)", r"\(f'(x) \lt f(x),\ \frac{3}{4} \lt x \lt 1\)"),
  ["C"],
  p(r"\(\phi'(x) \lt 0,\ x \in (0, 1/4)\) and \(\phi'(x) \gt 0,\ x \in (1/4, 1)\)",
    r"\(\Rightarrow e^{-x}f'(x) - e^{-x}f(x) \lt 0,\ x \in (0, 1/4)\)",
    r"\(f'(x) \lt f(x),\ 0 \lt x \lt 1/4\)"))

at(36)

_para55 = r"Let \(PQ\) be a focal chord of the parabola \(y^2 = 4ax\). The tangents to the parabola at \(P\) and \(Q\) meet at a point lying on the line \(y = 2x + a\), \(a \gt 0\)."

q(55, "Conic Sections",
  p(_para55, r"Length of chord \(PQ\) is"),
  opts("7a", "5a", "2a", "3a"),
  ["B"],
  p(r"\(R\) lies on \(y = 2x + a\)",
    r"\(\Rightarrow a\left(t - \frac{1}{t}\right) = -a\)",
    r"\(t - \frac{1}{t} = -1\)",
    r"\(\Rightarrow \left(t + \frac{1}{t}\right)^2 = 1 + 4 = 5\)",
    r"\(PQ = a\left(t + \frac{1}{t}\right)^2 = 5a\)",
    img(55, 44, (500, 0, 860, 270), "parabola with focal chord PQ, Q at (a/t^2, -2a/t), and the tangents meeting at R(-a, a(t - 1/t)) on the directrix", src="sol")))

q(56, "Conic Sections",
  p(_para55, r"If chord \(PQ\) subtends an angle \(\theta\) at the vertex of \(y^2 = 4ax\), then \(\tan\theta =\)"),
  opts(r"\(\frac{2}{3}\sqrt{7}\)", r"\(\frac{-2}{3}\sqrt{7}\)", r"\(\frac{2}{3}\sqrt{5}\)", r"\(\frac{-2}{3}\sqrt{5}\)"),
  ["D"],
  p(r"\(t - \frac{1}{t} = -1 \Rightarrow t + \frac{1}{t} = \sqrt{5}\)",
    r"\(\tan\theta = \frac{\frac{2}{t} + 2t}{1 - 4} = \frac{2\left(\frac{1}{t} + t\right)}{-3} = \frac{2\sqrt{5}}{-3}\)",
    img(56, 44, (570, 480, 800, 755), "parabola y^2 = 4ax with the chord PQ, P at (at^2, 2at) and Q at (a/t^2, -2a/t), subtending angle theta at the vertex", src="sol")))

at(37)

q(57, "Application of Derivatives",
  p(r"A line \(L : y = mx + 3\) meets \(y\)-axis at \(E(0, 3)\) and the arc of the parabola \(y^2 = 16x\), \(0 \le y \le 6\) at the point \(F(x_0, y_0)\). The tangent to the parabola at \(F(x_0, y_0)\) intersects the \(y\)-axis at \(G(0, y_1)\). The slope \(m\) of the line \(L\) is chosen such that the area of the triangle \(EFG\) has a local maximum.",
    "Match List I with List II and select the correct answer using the code given below the lists :",
    r"List I: P. \(m =\); Q. Maximum area of \(\Delta EFG\) is; R. \(y_0 =\); S. \(y_1 =\)",
    r"List II: 1. \(\frac{1}{2}\); 2. 4; 3. 2; 4. 1"),
  opts("P-4, Q-1, R-2, S-3", "P-3, Q-4, R-1, S-2", "P-1, Q-3, R-2, S-4", "P-1, Q-3, R-4, S-2"),
  ["A"],
  p(r"Tangent at \(F\): \(yt = x + 4t^2\); at \(x = 0\), \(y = 4t\), i.e. \((0, 4t)\)",
    r"\((4t^2, 8t)\) satisfies the line: \(8t = 4mt^2 + 3\), i.e. \(4mt^2 - 8t + 3 = 0\)",
    r"\(\text{Area} = \frac{1}{2}\begin{vmatrix} 0 &amp; 3 &amp; 1 \\ 0 &amp; 4t &amp; 1 \\ 4t^2 &amp; 8t &amp; 1 \end{vmatrix} = \frac{1}{2}\left(4t^2(3 - 4t)\right) = 2t^2(3 - 4t)\)",
    r"\(A = 2[3t^2 - 4t^3]\), \(\frac{dA}{dt} = 2[6t - 12t^2] = 24t(1 - 2t)\)",
    r"\(\frac{dA}{dt}\) changes sign from + to - at \(t = \frac{1}{2}\): maxima",
    r"\(G(0, 4t) \Rightarrow G(0, 2)\), so \(y_1 = 2\)",
    r"\((x_0, y_0) = (4t^2, 8t) = (1, 4)\), so \(y_0 = 4\)",
    r"\(m = \frac{8t - 3}{4t^2} = \frac{1}{2}\); \(\text{Area} = 2\left(\frac{3}{4} - \frac{1}{2}\right) = 2\left(\frac{3 - 2}{4}\right) = \frac{1}{2}\)",
    img(57, 49, (570, 850, 960, 1090), "parabola y^2 = 16x with the line through E(0, 3) meeting the arc at F(x0, y0), crossing the axis at (9/4, 0), and the tangent at F meeting the y-axis at G", src="sol")))

at(38)

q(58, "Inverse Trigonometric Functions",
  p("Match List I with List II and select the correct answer using the code given below the lists :",
    r"List I: P. \(\left(\frac{1}{y^2}\left(\frac{\cos(\tan^{-1}y) + y\sin(\tan^{-1}y)}{\cot(\sin^{-1}y) + \tan(\sin^{-1}y)}\right)^2 + y^4\right)^{1/2}\) takes value",
    r"Q. If \(\cos x + \cos y + \cos z = 0 = \sin x + \sin y + \sin z\) then possible value of \(\cos\frac{x - y}{2}\) is",
    r"R. If \(\cos\left(\frac{\pi}{4} - x\right)\cos 2x + \sin x\sin 2x\sec x = \cos x\sin 2x\sec x + \cos\left(\frac{\pi}{4} + x\right)\cos 2x\) then possible value of \(\sec x\) is",
    r"S. If \(\cot\left(\sin^{-1}\sqrt{1 - x^2}\right) = \sin\left(\tan^{-1}(x\sqrt{6})\right)\), \(x \neq 0\), then possible value of \(x\) is",
    r"List II: 1. \(\frac{1}{2}\sqrt{\frac{5}{3}}\); 2. \(\sqrt{2}\); 3. \(\frac{1}{2}\); 4. 1"),
  opts("P-4, Q-3, R-1, S-2", "P-4, Q-3, R-2, S-1", "P-3, Q-4, R-2, S-1", "P-3, Q-4, R-1, S-2"),
  ["B"],
  p(r"(P) \(\left[\frac{1}{y^2}\left(\frac{\frac{1}{\sqrt{1 + y^2}} + \frac{y \cdot y}{\sqrt{1 + y^2}}}{\frac{\sqrt{1 - y^2}}{y} + \frac{y}{\sqrt{1 - y^2}}}\right)^2 + y^4\right]^{1/2} = \left(\frac{1}{y^2} \cdot y^2(1 - y^4) + y^4\right)^{1/2} = 1\). Ans. 4",
    img(58, 48, (790, 130, 960, 450), "two right triangles used to evaluate the inverse trigonometric terms: one with legs y and 1 and hypotenuse sqrt(1 + y^2), the other with legs y and sqrt(1 - y^2) and hypotenuse 1", src="sol"),
    r"(Q) \(\cos x + \cos y = -\cos z\), \(\sin x + \sin y = -\sin z\). Square and add: \(2 + 2\cos(x - y) = 1 \Rightarrow \cos(x - y) = -\frac{1}{2}\)",
    r"\(\Rightarrow 2\cos^2\left(\frac{x - y}{2}\right) - 1 = -\frac{1}{2} \Rightarrow \cos\left(\frac{x - y}{2}\right) = \frac{1}{2}\). Ans. 3",
    r"(R) \(\cos 2x\left(\cos\left(\frac{\pi}{4} - x\right) - \cos\left(\frac{\pi}{4} + x\right)\right) + 2\sin^2 x = 2\sin x\cos x\)",
    r"\(\cos 2x(\sqrt{2}\sin x) + 2\sin^2 x = 2\sin x\cos x\)",
    r"\(\sqrt{2}\sin x\left[\cos 2x + \sqrt{2}\sin x - \sqrt{2}\cos x\right] = 0\)",
    r"Either \(\sin x = 0\) or \(\cos^2 x - \sin^2 x = \sqrt{2}(\cos x - \sin x)\)",
    r"\(\sec x = 1\), or \(\cos x = \sin x \Rightarrow \sec x = \sqrt{2}\). Ans. 2 or 4",
    r"(S) \(\cot(\sin^{-1}\sqrt{1 - x^2}) = \sin(\tan^{-1}(x\sqrt{6}))\)",
    img(58, 48, (210, 1020, 800, 1170), "two right triangles: one with legs sqrt(1 - x^2) and x and hypotenuse 1, the other with legs x sqrt6 and 1 and hypotenuse sqrt(1 + 6x^2)", src="sol"),
    r"\(\frac{x}{\sqrt{1 - x^2}} = \frac{x\sqrt{6}}{\sqrt{1 + 6x^2}} \Rightarrow 1 + 6x^2 = 6 - 6x^2 \Rightarrow 12x^2 = 5\)",
    r"\(x = \sqrt{\frac{5}{12}} = \frac{1}{2}\sqrt{\frac{5}{3}}\). Ans. 1"))

at(39)

q(59, "Three Dimensional Geometry",
  p(r"Consider the lines \(L_1 : \frac{x - 1}{2} = \frac{y}{-1} = \frac{z + 3}{1}\), \(L_2 : \frac{x - 4}{1} = \frac{y + 3}{1} = \frac{z + 3}{2}\) and the planes \(P_1 : 7x + y + 2z = 3\), \(P_2 : 3x + 5y - 6z = 4\). Let \(ax + by + cz = d\) be the equation of the plane passing through the point of intersection of lines \(L_1\) and \(L_2\), and perpendicular to planes \(P_1\) and \(P_2\).",
    "Match List I with List II and select the correct answer using the code given below the lists :",
    r"List I: P. \(a =\); Q. \(b =\); R. \(c =\); S. \(d =\)",
    "List II: 1. 13; 2. &minus;3; 3. 1; 4. &minus;2"),
  opts("P-3, Q-2, R-4, S-1", "P-1, Q-3, R-4, S-2", "P-3, Q-2, R-1, S-4", "P-2, Q-4, R-1, S-3"),
  ["A"],
  p(r"Normal of plane \(P\): \(\vec{n} = \begin{vmatrix} \hat{i} &amp; \hat{j} &amp; \hat{k} \\ 7 &amp; 1 &amp; 2 \\ 3 &amp; 5 &amp; -6 \end{vmatrix} = \hat{i}(-16) - \hat{j}(-42 - 6) + \hat{k}(32) = -16\hat{i} + 48\hat{j} + 32\hat{k}\)",
    r"\(\Rightarrow \vec{n} = \hat{i} - 3\hat{j} - 2\hat{k}\)",
    r"Point of intersection of \(L_1\) and \(L_2\): \(2k_1 + 1 = k_2 + 4\), \(-k_1 = k_2 - 3\), \(1 = 3k_2 - 2\), \(k_2 = 1\)",
    r"Point of intersection \((5, -2, -1)\)",
    r"Plane: \((x - 5) - 3(y + 2) - 2(z + 1) = 0 \Rightarrow x - 3y - 2z - 5 - 6 - 2 = 0 \Rightarrow x - 3y - 2z = 13\)",
    r"\(\Rightarrow a = 1,\ b = -3,\ c = -2,\ d = 13\)"),
  note="Resonance's working writes the point-plane step as (y + 7) and \\(b = 3\\); these are typos of \\((y + 2)\\) and \\(b = -3\\), corrected here.")

at(40)

q(60, "Vector Algebra",
  p("Match List I with List II and select the correct answer using the code given below the lists :",
    r"List I: P. Volume of parallelepiped determined by vectors \(\vec{a}\), \(\vec{b}\) and \(\vec{c}\) is 2. Then the volume of the parallelepiped determined by vectors \(2(\vec{a} \times \vec{b})\), \(3(\vec{b} \times \vec{c})\) and \((\vec{c} \times \vec{a})\) is",
    r"Q. Volume of parallelepiped determined by vectors \(\vec{a}\), \(\vec{b}\) and \(\vec{c}\) is 5. Then the volume of the parallelepiped determined by vectors \(3(\vec{a} + \vec{b})\), \((\vec{b} + \vec{c})\) and \(2(\vec{c} + \vec{a})\) is",
    r"R. Area of a triangle with adjacent sides determined by vectors \(\vec{a}\) and \(\vec{b}\) is 20. Then the area of the triangle with adjacent sides determined by vectors \((2\vec{a} + 3\vec{b})\) and \((\vec{a} - \vec{b})\) is",
    r"S. Area of a parallelogram with adjacent sides determined by vectors \(\vec{a}\) and \(\vec{b}\) is 30. Then the area of the parallelogram with adjacent sides determined by vectors \((\vec{a} + \vec{b})\) and \(\vec{a}\) is",
    "List II: 1. 100; 2. 30; 3. 24; 4. 60"),
  opts("P-4, Q-2, R-3, S-1", "P-2, Q-3, R-1, S-4", "P-3, Q-4, R-1, S-2", "P-1, Q-4, R-3, S-2"),
  ["C"],
  p(r"(P) \([\vec{a}\,\vec{b}\,\vec{c}] = 2\). \(\left[2(\vec{a} \times \vec{b})\ \ 3(\vec{b} \times \vec{c})\ \ (\vec{c} \times \vec{a})\right] = 6[\vec{a} \times \vec{b}\ \ \vec{b} \times \vec{c}\ \ \vec{c} \times \vec{a}] = 6[\vec{a}\,\vec{b}\,\vec{c}]^2 = 6 \times 4 = 24\). P \(\to\) 3",
    r"(Q) \([\vec{a}\,\vec{b}\,\vec{c}] = 5\). \(\left[3(\vec{a} + \vec{b})\ \ (\vec{b} + \vec{c})\ \ 2(\vec{c} + \vec{a})\right] = 6 \times 2[\vec{a}\,\vec{b}\,\vec{c}] = 12 \times 5 = 60\). Q \(\to\) 4",
    r"(R) \(\frac{1}{2}|\vec{a} \times \vec{b}| = 20\). \(\Delta_1 = \frac{1}{2}|(2\vec{a} + 3\vec{b}) \times (\vec{a} - \vec{b})| = \frac{1}{2}|-2\vec{a} \times \vec{b} - 3(\vec{a} \times \vec{b})| = \frac{5}{2}|\vec{a} \times \vec{b}| = 5 \times 20 = 100\). R \(\to\) 1",
    r"(S) \(|\vec{a} \times \vec{b}| = 30\). \(|(\vec{a} + \vec{b}) \times \vec{a}| = |\vec{b} \times \vec{a}| = 30\). S \(\to\) 2"))

paper.save()
