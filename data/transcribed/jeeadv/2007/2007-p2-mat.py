"""JEE Advanced 2007 Paper 2, Maths (Q45 - Q66 as printed), from the archived official paper with answers.

Skipped (matrix-match grid, no options): Q64, Q65, Q66.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2007-p2-mat")
q, img, at = paper.q, paper.img, paper.at

PARA = ("Let \\(A_1, G_1, H_1\\) denote the arithmetic, geometric and harmonic means, respectively, of two distinct "
        "positive numbers. For \\(n \\ge 2\\), let \\(A_{n-1}\\) and \\(H_{n-1}\\) have arithmetic, geometric and "
        "harmonic means as \\(A_n, G_n, H_n\\) respectively.")
PARA_NOTE = ("The paragraph for Q58-60 is missing from the archived PDF (it is not on any page). The standard text of "
             "the 2007 paper's paragraph has been supplied; check it against another copy of the paper.")

PARA2 = (r"If a continuous function \(f\) defined on the real line \(\mathbf{R}\), assumes positive and negative values in "
         r"\(\mathbf{R}\) then the equation \(f(x) = 0\) has a root in \(\mathbf{R}\). For example, if it is known that a "
         r"continuous function \(f\) on \(\mathbf{R}\) is positive at some point and its minimum value is negative then "
         r"the equation \(f(x) = 0\) has a root in \(\mathbf{R}\).")
PARA2b = r"Consider \(f(x) = ke^x - x\) for all real \(x\) where \(k\) is a real constant."

ASSERT = opts(r"Statement-1 is True, Statement-2 is True; Statement-2 is a correct explanation for Statement-1",
              r"Statement-1 is True, Statement-2 is True; Statement-2 is NOT a correct explanation for Statement-1",
              r"Statement-1 is True, Statement-2 is False",
              r"Statement-1 is False, Statement-2 is True")

at(19)

q(45, "Straight Lines",
  p(r"Let \(O(0, 0)\), \(P(3, 4)\), \(Q(6, 0)\) be the vertices of the triangle \(OPQ\). The point \(R\) inside the triangle \(OPQ\) is such that the triangles \(OPR\), \(PQR\), \(OQR\) are of equal area. The coordinates of \(R\) are"),
  opts(r"\(\left(\frac{4}{3}, 3\right)\)", r"\(\left(3, \frac{2}{3}\right)\)", r"\(\left(3, \frac{4}{3}\right)\)", r"\(\left(\frac{4}{3}, \frac{2}{3}\right)\)"),
  ["C"], None)

at(20)

q(46, "Complex Numbers and Quadratic Equations",
  p(r"If \(|z| = 1\) and \(z \ne \pm 1\), then all the values of \(\frac{z}{1 - z^2}\) lie on"),
  opts(r"a line not passing through the origin", r"\(|z| = \sqrt{2}\)", r"the \(x\)-axis", r"the \(y\)-axis"),
  ["D"], None)

q(47, "Probability",
  p(r"Let \(E^c\) denote the complement of an event \(E\). Let \(E, F, G\) be pairwise independent events with \(P(G) \gt 0\) and \(P(E \cap F \cap G) = 0\). Then \(P(E^c \cap F^c \mid G)\) equals"),
  opts(r"\(P(E^c) + P(F^c)\)", r"\(P(E^c) - P(F^c)\)", r"\(P(E^c) - P(F)\)", r"\(P(E) - P(F^c)\)"),
  ["C"], None)

q(48, "Continuity and Differentiability",
  p(r"\(\frac{d^2x}{dy^2}\) equals"),
  opts(r"\(\left(\frac{d^2y}{dx^2}\right)^{-1}\)",
       r"\(-\left(\frac{d^2y}{dx^2}\right)^{-1}\left(\frac{dy}{dx}\right)^{-3}\)",
       r"\(\left(\frac{d^2y}{dx^2}\right)\left(\frac{dy}{dx}\right)^{-2}\)",
       r"\(-\left(\frac{d^2y}{dx^2}\right)\left(\frac{dy}{dx}\right)^{-3}\)"),
  ["D"], None)

at(21)

q(49, "Differential Equations",
  p(r"The differential equation \(\frac{dy}{dx} = \frac{\sqrt{1 - y^2}}{y}\) determines a family of circles with"),
  opts(r"variable radii and a fixed centre at \((0, 1)\)", r"variable radii and a fixed centre at \((0, -1)\)",
       r"fixed radius 1 and variable centres along the \(x\)-axis", r"fixed radius 1 and variable centres along the \(y\)-axis"),
  ["C"], None)

q(50, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}, \vec{c}\) be unit vectors such that \(\vec{a} + \vec{b} + \vec{c} = \vec{0}\). Which one of the following is correct?"),
  opts(r"\(\vec{a} \times \vec{b} = \vec{b} \times \vec{c} = \vec{c} \times \vec{a} = \vec{0}\)",
       r"\(\vec{a} \times \vec{b} = \vec{b} \times \vec{c} = \vec{c} \times \vec{a} \ne \vec{0}\)",
       r"\(\vec{a} \times \vec{b} = \vec{b} \times \vec{c} = \vec{a} \times \vec{c} \ne \vec{0}\)",
       r"\(\vec{a} \times \vec{b}, \vec{b} \times \vec{c}, \vec{c} \times \vec{a}\) are mutually perpendicular"),
  ["B"], None)

q(51, "Conic Sections",
  p(r"Let \(ABCD\) be a quadrilateral with area 18, with side \(AB\) parallel to the side \(CD\) and \(AB = 2\,CD\). Let \(AD\) be perpendicular to \(AB\) and \(CD\). If a circle is drawn inside the quadrilateral \(ABCD\) touching all the sides, then its radius is"),
  opts("3", "2", r"\(\frac{3}{2}\)", "1"),
  ["B"], None)

at(22)

q(52, "Integrals",
  p(r"Let \(f(x) = \frac{x}{(1 + x^n)^{1/n}}\) for \(n \ge 2\) and \(g(x) = (\underbrace{f \circ f \circ \cdots \circ f}_{f \text{ occurs } n \text{ times}})(x)\). Then \(\int x^{n-2} g(x)\,dx\) equals"),
  opts(r"\(\frac{1}{n(n-1)}(1 + nx^n)^{1 - \frac{1}{n}} + K\)", r"\(\frac{1}{n-1}(1 + nx^n)^{1 - \frac{1}{n}} + K\)",
       r"\(\frac{1}{n(n+1)}(1 + nx^n)^{1 + \frac{1}{n}} + K\)", r"\(\frac{1}{n+1}(1 + nx^n)^{1 + \frac{1}{n}} + K\)"),
  ["A"], None)

q(53, "Permutations and Combinations",
  p(r"The letters of the word COCHIN are permuted and all the permutations are arranged in an alphabetical order as in an English dictionary. The number of words that appear before the word COCHIN is"),
  opts("360", "192", "96", "48"),
  ["C"], None)

q(54, "Three Dimensional Geometry",
  p(r"Consider the planes \(3x - 6y - 2z = 15\) and \(2x + y - 2z = 5\).",
    r"STATEMENT-1: The parametric equations of the line of intersection of the given planes are \(x = 3 + 14t,\ y = 1 + 2t,\ z = 15t\).",
    "because",
    r"STATEMENT-2: The vector \(14\hat{i} + 2\hat{j} + 15\hat{k}\) is parallel to the line of intersection of given planes."),
  ASSERT, ["D"], None)

at(23)

q(55, "Conic Sections",
  p(r"STATEMENT-1: The curve \(y = \frac{-x^2}{2} + x + 1\) is symmetric with respect to the line \(x = 1\).",
    "because",
    "STATEMENT-2: A parabola is symmetric about its axis."),
  ASSERT, ["A"], None)

q(56, "Application of Derivatives",
  p(r"Let \(f(x) = 2 + \cos x\) for all real \(x\).",
    r"STATEMENT-1: For each real \(t\), there exists a point \(c\) in \([t, t + \pi]\) such that \(f'(c) = 0\).",
    "because",
    r"STATEMENT-2: \(f(t) = f(t + 2\pi)\) for each real \(t\)."),
  ASSERT, ["B"], None)

at(24)

q(57, "Straight Lines",
  p(r"Lines \(L_1 : y - x = 0\) and \(L_2 : 2x + y = 0\) intersect the line \(L_3 : y + 2 = 0\) at \(P\) and \(Q\), respectively. The bisector of the acute angle between \(L_1\) and \(L_2\) intersects \(L_3\) at \(R\).",
    r"STATEMENT-1: The ratio \(PR : RQ\) equals \(2\sqrt{2} : \sqrt{5}\).",
    "because",
    "STATEMENT-2: In any triangle, bisector of an angle divides the triangle into two similar triangles."),
  ASSERT, ["C"], None)

q(58, "Sequences and Series",
  p(PARA, "Which one of the following statements is correct?"),
  opts(r"\(G_1 \gt G_2 \gt G_3 \gt \cdots\)", r"\(G_1 \lt G_2 \lt G_3 \lt \cdots\)", r"\(G_1 = G_2 = G_3 = \cdots\)",
       r"\(G_1 \lt G_3 \lt G_5 \lt \cdots\) and \(G_2 \gt G_4 \gt G_6 \gt \cdots\)"),
  ["C"], None, status="NEEDS_REVIEW", note=PARA_NOTE)

q(59, "Sequences and Series",
  p(PARA, "Which one of the following statements is correct?"),
  opts(r"\(A_1 \gt A_2 \gt A_3 \gt \cdots\)", r"\(A_1 \lt A_2 \lt A_3 \lt \cdots\)",
       r"\(A_1 \gt A_3 \gt A_5 \gt \cdots\) and \(A_2 \lt A_4 \lt A_6 \lt \cdots\)",
       r"\(A_1 \lt A_3 \lt A_5 \lt \cdots\) and \(A_2 \gt A_4 \gt A_6 \gt \cdots\)"),
  ["A"], None, status="NEEDS_REVIEW", note=PARA_NOTE)

at(25)

q(60, "Sequences and Series",
  p(PARA, "Which one of the following statements is correct?"),
  opts(r"\(H_1 \gt H_2 \gt H_3 \gt \cdots\)", r"\(H_1 \lt H_2 \lt H_3 \lt \cdots\)",
       r"\(H_1 \gt H_3 \gt H_5 \gt \cdots\) and \(H_2 \lt H_4 \lt H_6 \lt \cdots\)",
       r"\(H_1 \lt H_3 \lt H_5 \lt \cdots\) and \(H_2 \gt H_4 \gt H_6 \gt \cdots\)"),
  ["B"], None, status="NEEDS_REVIEW", note=PARA_NOTE)

q(61, "Application of Derivatives",
  p(PARA2, PARA2b, r"The line \(y = x\) meets \(y = ke^x\) for \(k \le 0\) at"),
  opts("no point", "one point", "two points", "more than two points"),
  ["B"], None)

q(62, "Application of Derivatives",
  p(PARA2, PARA2b, r"The positive value of \(k\) for which \(ke^x - x = 0\) has only one root is"),
  opts(r"\(\frac{1}{e}\)", "1", r"\(e\)", r"\(\log_e 2\)"),
  ["A"], None)

q(63, "Application of Derivatives",
  p(PARA2, PARA2b, r"For \(k \gt 0\), the set of all values of \(k\) for which \(ke^x - x = 0\) has two distinct roots is"),
  opts(r"\(\left(0, \frac{1}{e}\right)\)", r"\(\left(\frac{1}{e}, 1\right)\)", r"\(\left(\frac{1}{e}, \infty\right)\)", r"\((0, 1)\)"),
  ["A"], None)

paper.save()
