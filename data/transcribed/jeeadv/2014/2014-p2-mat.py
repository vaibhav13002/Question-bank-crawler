"""JEE Advanced 2014 Paper 2, Maths (Q41 - Q60 as printed), from the official paper with answers printed under each question."""
from transcribe.kit import Paper, opts, p

paper = Paper("2014-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(29)

q(41, "Differential Equations",
  p(r"The function \(y = f(x)\) is the solution of the differential equation",
    r"\[\frac{dy}{dx} + \frac{xy}{x^2 - 1} = \frac{x^4 + 2x}{\sqrt{1 - x^2}}\]",
    r"in \((-1, 1)\) satisfying \(f(0) = 0\). Then",
    r"\[\int_{-\frac{\sqrt{3}}{2}}^{\frac{\sqrt{3}}{2}} f(x)\,dx\]",
    "is"),
  opts(r"\(\frac{\pi}{3} - \frac{\sqrt{3}}{2}\)", r"\(\frac{\pi}{3} - \frac{\sqrt{3}}{4}\)",
       r"\(\frac{\pi}{6} - \frac{\sqrt{3}}{4}\)", r"\(\frac{\pi}{6} - \frac{\sqrt{3}}{2}\)"),
  ["B"], None)

q(42, "Integrals",
  p("The following integral",
    r"\[\int_{\pi/4}^{\pi/2} (2\,\mathrm{cosec}\,x)^{17}\,dx\]",
    "is equal to"),
  opts(r"\(\int_0^{\log(1+\sqrt{2})} 2(e^u + e^{-u})^{16}\,du\)",
       r"\(\int_0^{\log(1+\sqrt{2})} (e^u + e^{-u})^{17}\,du\)",
       r"\(\int_0^{\log(1+\sqrt{2})} (e^u - e^{-u})^{17}\,du\)",
       r"\(\int_0^{\log(1+\sqrt{2})} 2(e^u - e^{-u})^{16}\,du\)"),
  ["A"], None)

at(30)

q(43, "Binomial Theorem",
  p(r"Coefficient of \(x^{11}\) in the expansion of \((1 + x^2)^4 (1 + x^3)^7 (1 + x^4)^{12}\) is"),
  opts("1051", "1106", "1113", "1120"),
  ["C"], None)

q(44, "Integrals",
  p(r"Let \(f: [0, 2] \rightarrow \mathbb{R}\) be a function which is continuous on \([0, 2]\) and is differentiable on \((0, 2)\) with \(f(0) = 1\). Let",
    r"\[F(x) = \int_0^{x^2} f(\sqrt{t})\,dt\]",
    r"for \(x \in [0, 2]\). If \(F'(x) = f'(x)\) for all \(x \in (0, 2)\), then \(F(2)\) equals"),
  opts(r"\(e^2 - 1\)", r"\(e^4 - 1\)", r"\(e - 1\)", r"\(e^4\)"),
  ["B"], None)

q(45, "Conic Sections",
  p(r"The common tangents to the circle \(x^2 + y^2 = 2\) and the parabola \(y^2 = 8x\) touch the circle at the points \(P, Q\) and the parabola at the points \(R, S\). Then the area of the quadrilateral \(PQRS\) is"),
  opts("3", "6", "9", "15"),
  ["D"], None)

at(31)

q(46, "Trigonometric Functions",
  p(r"For \(x \in (0, \pi)\), the equation \(\sin x + 2\sin 2x - \sin 3x = 3\) has"),
  opts("infinitely many solutions", "three solutions", "one solution", "no solution"),
  ["D"], None)

q(47, "Trigonometric Functions",
  p(r"In a triangle the sum of two sides is \(x\) and the product of the same two sides is \(y\). If \(x^2 - c^2 = y\), where \(c\) is the third side of the triangle, then the ratio of the in-radius to the circum-radius of the triangle is"),
  opts(r"\(\frac{3y}{2x(x+c)}\)", r"\(\frac{3y}{2c(x+c)}\)", r"\(\frac{3y}{4x(x+c)}\)", r"\(\frac{3y}{4c(x+c)}\)"),
  ["B"], None)

q(48, "Permutations and Combinations",
  p(r"Six cards and six envelopes are numbered \(1, 2, 3, 4, 5, 6\) and cards are to be placed in envelopes so that each envelope contains exactly one card and no card is placed in the envelope bearing the same number and moreover the card numbered 1 is always placed in envelope numbered 2. Then the number of ways it can be done is"),
  opts("264", "265", "53", "67"),
  ["C"], None)

at(32)

q(49, "Probability",
  p(r"Three boys and two girls stand in a queue. The probability, that the number of boys ahead of every girl is at least one more than the number of girls ahead of her, is"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{4}\)"),
  ["A"], None)

q(50, "Complex Numbers and Quadratic Equations",
  p(r"The quadratic equation \(p(x) = 0\) with real coefficients has purely imaginary roots. Then the equation",
    r"\[p(p(x)) = 0\]",
    "has"),
  opts("only purely imaginary roots", "all real roots", "two real and two purely imaginary roots", "neither real nor purely imaginary roots"),
  ["D"], None)

at(33)

PARA_A = r"Let \(a, r, s, t\) be nonzero real numbers. Let \(P(at^2, 2at)\), \(Q\), \(R(ar^2, 2ar)\) and \(S(as^2, 2as)\) be distinct points on the parabola \(y^2 = 4ax\). Suppose that \(PQ\) is the focal chord and lines \(QR\) and \(PK\) are parallel, where \(K\) is the point \((2a, 0)\)."

q(51, "Conic Sections",
  p(PARA_A, r"The value of \(r\) is"),
  opts(r"\(-\frac{1}{t}\)", r"\(\frac{t^2 + 1}{t}\)", r"\(\frac{1}{t}\)", r"\(\frac{t^2 - 1}{t}\)"),
  ["D"], None)

q(52, "Conic Sections",
  p(PARA_A, r"If \(st = 1\), then the tangent at \(P\) and the normal at \(S\) to the parabola meet at a point whose ordinate is"),
  opts(r"\(\frac{(t^2 + 1)^2}{2t^3}\)", r"\(\frac{a(t^2 + 1)^2}{2t^3}\)", r"\(\frac{a(t^2 + 1)^2}{t^3}\)", r"\(\frac{a(t^2 + 2)^2}{t^3}\)"),
  ["B"], None)

at(34)

PARA_B = [r"Given that for each \(a \in (0, 1)\),",
          r"\[\lim_{h \to 0^+} \int_h^{1-h} t^{-a}(1 - t)^{a-1}\,dt\]",
          r"exists. Let this limit be \(g(a)\). In addition, it is given that the function \(g(a)\) is differentiable on \((0, 1)\)."]

q(53, "Integrals",
  p(*PARA_B, r"The value of \(g\left(\frac{1}{2}\right)\) is"),
  opts(r"\(\pi\)", r"\(2\pi\)", r"\(\frac{\pi}{2}\)", r"\(\frac{\pi}{4}\)"),
  ["A"], None)

q(54, "Integrals",
  p(*PARA_B, r"The value of \(g'\left(\frac{1}{2}\right)\) is"),
  opts(r"\(\frac{\pi}{2}\)", r"\(\pi\)", r"\(-\frac{\pi}{2}\)", "0"),
  ["D"], None)

at(35)

PARA_C = r"Box 1 contains three cards bearing numbers \(1, 2, 3\); box 2 contains five cards bearing numbers \(1, 2, 3, 4, 5\); and box 3 contains seven cards bearing numbers \(1, 2, 3, 4, 5, 6, 7\). A card is drawn from each of the boxes. Let \(x_i\) be the number on the card drawn from the \(i^{th}\) box, \(i = 1, 2, 3\)."

q(55, "Probability",
  p(PARA_C, r"The probability that \(x_1 + x_2 + x_3\) is odd, is"),
  opts(r"\(\frac{29}{105}\)", r"\(\frac{53}{105}\)", r"\(\frac{57}{105}\)", r"\(\frac{1}{2}\)"),
  ["B"], None)

q(56, "Probability",
  p(PARA_C, r"The probability that \(x_1, x_2, x_3\) are in an arithmetic progression, is"),
  opts(r"\(\frac{9}{105}\)", r"\(\frac{10}{105}\)", r"\(\frac{11}{105}\)", r"\(\frac{7}{105}\)"),
  ["C"], None)

at(36)

q(57, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_k = \cos\left(\frac{2k\pi}{10}\right) + i\sin\left(\frac{2k\pi}{10}\right);\ k = 1, 2, \ldots, 9\).",
    "List I",
    r"P. For each \(z_k\) there exists a \(z_j\) such that \(z_k \cdot z_j = 1\)",
    r"Q. There exists a \(k \in \{1, 2, \ldots, 9\}\) such that \(z_1 \cdot z = z_k\) has no solution \(z\) in the set of complex numbers.",
    r"R. \(\frac{|1 - z_1||1 - z_2| \cdots |1 - z_9|}{10}\) equals",
    r"S. \(1 - \sum_{k=1}^{9} \cos\left(\frac{2k\pi}{10}\right)\) equals",
    "List II",
    "1. True", "2. False", "3. 1", "4. 2"),
  opts("P-1, Q-2, R-4, S-3", "P-2, Q-1, R-3, S-4", "P-1, Q-2, R-3, S-4", "P-2, Q-1, R-4, S-3"),
  ["C"], None,
  status="NEEDS_REVIEW",
  note="The printed paper's List I is cut off in items P and Q (it reads 'such that z_k . z_j' and 'z_1 . z = z_k has no solution z' with the right-hand part missing). The missing '= 1' in P was supplied from the standard version of the question; check against the official paper.")

q(58, "Integrals",
  p("List I",
    r"P. The number of polynomials \(f(x)\) with non-negative integer coefficients of degree \(\leq 2\), satisfying \(f(0) = 0\) and \(\int_0^1 f(x)\,dx = 1\), is",
    r"Q. The number of points in the interval \([-\sqrt{13}, \sqrt{13}]\) at which \(f(x) = \sin(x^2) + \cos(x^2)\) attains its maximum value, is",
    r"R. \(\int_{-2}^{2} \frac{3x^2}{(1 + e^x)}\,dx\) equals",
    r"S. \[\frac{\left(\int_{-\frac{1}{2}}^{\frac{1}{2}} \cos 2x \log\left(\frac{1+x}{1-x}\right) dx\right)}{\left(\int_0^{\frac{1}{2}} \cos 2x \log\left(\frac{1+x}{1-x}\right) dx\right)}\] equals",
    "List II",
    "1. 8", "2. 2", "3. 4", "4. 0"),
  opts("P-3, Q-2, R-4, S-1", "P-2, Q-3, R-4, S-1", "P-3, Q-2, R-1, S-4", "P-2, Q-3, R-1, S-4"),
  ["D"], None)

at(37)

q(59, "Limits and Derivatives",
  p("List I",
    r"P. Let \(y(x) = \cos(3\cos^{-1} x),\ x \in [-1, 1],\ x \neq \pm\frac{\sqrt{3}}{2}\). Then \(\frac{1}{y(x)}\left\{(x^2 - 1)\frac{d^2 y(x)}{dx^2} + x\frac{dy(x)}{dx}\right\}\) equals",
    r"Q. Let \(A_1, A_2, \ldots, A_n\) \((n > 2)\) be the vertices of a regular polygon of \(n\) sides with its centre at the origin. Let \(\vec{a_k}\) be the position vector of the point \(A_k\), \(k = 1, 2, \ldots, n\). If \(\left|\sum_{k=1}^{n-1} (\vec{a_k} \times \vec{a_{k+1}})\right| = \left|\sum_{k=1}^{n-1} (\vec{a_k} \cdot \vec{a_{k+1}})\right|\), then the minimum value of \(n\) is",
    r"R. If the normal from the point \(P(h, 1)\) on the ellipse \(\frac{x^2}{6} + \frac{y^2}{3} = 1\) is perpendicular to the line \(x + y = 8\), then the value of \(h\) is",
    r"S. Number of positive solutions satisfying the equation \(\tan^{-1}\left(\frac{1}{2x+1}\right) + \tan^{-1}\left(\frac{1}{4x+1}\right) = \tan^{-1}\left(\frac{2}{x^2}\right)\) is",
    "List II",
    "1. 1", "2. 2", "3. 8", "4. 9"),
  opts("P-4, Q-3, R-2, S-1", "P-2, Q-4, R-3, S-1", "P-4, Q-3, R-1, S-2", "P-2, Q-4, R-1, S-3"),
  ["A"], None)

at(38)

q(60, "Relations and Functions",
  p(r"Let \(f_1: \mathbb{R} \rightarrow \mathbb{R}\), \(f_2: [0, \infty) \rightarrow \mathbb{R}\), \(f_3: \mathbb{R} \rightarrow \mathbb{R}\) and \(f_4: \mathbb{R} \rightarrow [0, \infty)\) be defined by",
    r"\[f_1(x) = \begin{cases} |x| & \text{if } x \lt 0, \\ e^x & \text{if } x \geq 0; \end{cases}\]",
    r"\[f_2(x) = x^2;\]",
    r"\[f_3(x) = \begin{cases} \sin x & \text{if } x \lt 0, \\ x & \text{if } x \geq 0 \end{cases}\]",
    "and",
    r"\[f_4(x) = \begin{cases} f_2(f_1(x)) & \text{if } x \lt 0, \\ f_2(f_1(x)) - 1 & \text{if } x \geq 0. \end{cases}\]",
    "List I",
    r"P. \(f_4\) is",
    r"Q. \(f_3\) is",
    r"R. \(f_2 \circ f_1\) is",
    r"S. \(f_2\) is",
    "List II",
    "1. onto but not one-one", "2. neither continuous nor one-one",
    "3. differentiable but not one-one", "4. continuous and one-one"),
  opts("P-3, Q-1, R-4, S-2", "P-1, Q-3, R-4, S-2", "P-3, Q-1, R-2, S-4", "P-1, Q-3, R-2, S-4"),
  ["D"], None)

paper.save()
