"""25 Jun 2022 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-25-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Conic Sections",
  p(r"Let a circle C touch the lines \(L_1 : 4x - 3y + K_1 = 0\) and \(L_2 : 4x - 3y + K_2 = 0\), \(K_1, K_2 \in \mathbf{R}\). If a line passing through the centre of the circle C intersects \(L_1\) at \((-1, 2)\) and \(L_2\) at \((3, -6)\), then the equation of the circle C is :"),
  opts(r"\((x - 1)^2 + (y - 2)^2 = 4\)", r"\((x + 1)^2 + (y - 2)^2 = 4\)",
       r"\((x - 1)^2 + (y + 2)^2 = 16\)", r"\((x - 1)^2 + (y - 2)^2 = 16\)"),
  ["C"], None)

q(2, "Integrals",
  p(r"The value of \(\displaystyle\int_0^{\pi} \frac{e^{\cos x}\sin x}{(1 + \cos^2 x)(e^{\cos x} + e^{-\cos x})}\,dx\) is equal to :"),
  opts(r"\(\frac{\pi^2}{4}\)", r"\(\frac{\pi^2}{2}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{2}\)"),
  ["C"],
  p(r"\(I = \int_0^{\pi} \frac{e^{\cos x}\sin x}{\left(e^{\cos x} + \frac{1}{e^{\cos x}}\right)(1 + \cos^2 x)}\,dx\)",
    "By using P &minus; VI",
    r"\(I = \int_0^{\pi/2} \Big\{\frac{e^{\cos x}\sin x}{\left(e^{\cos x} + \frac{1}{e^{\cos x}}\right)(1 + \cos^2 x)} + \frac{\frac{1}{e^{\cos x}}\sin x}{\left(\frac{1}{e^{\cos x}} + e^{\cos x}\right)(1 + \cos^2 x)}\Big\}dx\)",
    r"\(= \int_0^{\pi/2} \frac{\sin x}{1 + \cos^2 x}\,dx\)",
    r"\(\cos x = t,\ -\sin x\,dx = dt\); when \(x = 0,\ t = 1\) and when \(x = \frac{\pi}{2},\ t = 0\)",
    r"\(= \int_1^0 \frac{-dt}{1 + t^2} = \left(\cot^{-1} t\right)_1^0 = \frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4}\)"))

at(3)

q(3, "Trigonometric Functions",
  p(r"Let a, b and c be the length of sides of a triangle ABC such that \(\frac{a + b}{7} = \frac{b + c}{8} = \frac{c + a}{9}\). If r and R are the radius of incircle and radius of circumcircle of the triangle ABC, respectively, then the value of \(\frac{R}{r}\) is equal to :"),
  opts(r"\(\frac{5}{2}\)", "2", r"\(\frac{3}{2}\)", "1"),
  ["A"],
  p(r"The figure shows a triangle ABC with the right angle at C, \(AB = 5k\), \(BC = 4k\), \(AC = 3k\).",
    r"\(a + b = 7k\)", r"\(b + c = 8k\)", r"\(a + c = 9k\)",
    r"\(2(a + b + c) = 24k\)",
    r"\(a + b + c = 12k\)",
    r"\(a = 4k,\ b = 3k,\ c = 5k\) (triangle is right angled at C)",
    r"\(2R = \frac{c}{\sin C} = \frac{5k}{\sin 90^\circ} \Rightarrow R = \frac{5k}{2}\)",
    r"\(r = \frac{\Delta}{s} = \frac{\frac{1}{2}(3k)(4k)}{6k} = k\)",
    r"\(\frac{R}{r} = \frac{5k/2}{k} = \frac{5}{2} = 2.5\)"))

at(4)

q(4, "Relations and Functions",
  p(r"Let \(f : \mathbf{N} \to \mathbf{R}\) be a function such that \(f(x + y) = 2f(x)\,f(y)\) for natural numbers x and y. If \(f(1) = 2\), then the value of \(\alpha\) for which \(\displaystyle\sum_{k=1}^{10} f(\alpha + k) = \frac{512}{3}\left(2^{20} - 1\right)\) holds, is :"),
  opts("2", "3", "4", "6"),
  ["C"],
  p(r"\(\because f(x + y) = 2f(x)\,f(y)\)",
    r"Let \(f(x) = 2^{2x-1}\)",
    r"Now \(\sum_{k=1}^{10} f(\alpha + k) = \sum_{k=1}^{10} 2^{2(\alpha + k) - 1} = 2^{2\alpha - 1}\cdot\sum_{k=1}^{10} 2^{2k}\)",
    r"\(= 2^{2\alpha - 1}\cdot 2^2\,\frac{\left[(2^2)^{10} - 1\right]}{2^2 - 1} = \frac{2^{2\alpha + 1}\left[2^{20} - 1\right]}{3}\)",
    r"\(2^{2\alpha + 1} = 512 \Rightarrow 2\alpha + 1 = 9\)",
    r"\(\alpha = 4\)"))

q(5, "Matrices",
  p(r"Let A be a \(3 \times 3\) real matrix such that \(A\begin{pmatrix}1\\1\\0\end{pmatrix} = \begin{pmatrix}1\\1\\0\end{pmatrix};\ A\begin{pmatrix}-1\\0\\1\end{pmatrix} = \begin{pmatrix}-1\\0\\1\end{pmatrix}\) and \(A\begin{pmatrix}0\\0\\1\end{pmatrix} = \begin{pmatrix}1\\1\\2\end{pmatrix}\).",
    r"If \(X = (x_1, x_2, x_3)^T\) and I is an identity matrix of order 3, then the system \((A - 2I)X = \begin{pmatrix}4\\1\\1\end{pmatrix}\) has :"),
  opts("no solution", "infinitely many solutions", "unique solution", "exactly two solutions"),
  ["B"], None)

at(5)

q(6, "Continuity and Differentiability",
  p(r"Let \(f : \mathbf{R} \to \mathbf{R}\) be defined as \(f(x) = x^3 + x - 5\). If \(g(x)\) is a function such that \(f(g(x)) = x,\ \forall\ x \in \mathbf{R}\), then \(g'(63)\) is equal to ________."),
  opts(r"\(\frac{1}{49}\)", r"\(\frac{3}{49}\)", r"\(\frac{43}{49}\)", r"\(\frac{91}{49}\)"),
  ["A"],
  p(r"\(g'(f(x)) = \frac{1}{f'(x)}\) ........(1)",
    r"To find \(g'(63)\) put \(f(x) = 63\)",
    r"\(x^3 + x - 5 = 63\)",
    r"\(x(x^2 + 1) = 68 \Rightarrow x = 4\)",
    r"Now \(f'(x) = 3x^2 + 1 \Rightarrow f'(4) = 49\)",
    r"then the value of \(g'(63) = \frac{1}{49}\)"))

q(7, "Sets",
  p("Consider the following two propositions :",
    r"\(P1 : \sim(p \to \sim q)\)",
    r"\(P2 : (p \wedge \sim q) \wedge ((\sim p) \vee q)\)",
    r"If the proposition \(p \to ((\sim p) \vee q)\) is evaluated as FALSE, then :"),
  opts("P1 is TRUE and P2 is FALSE", "P1 is FALSE and P2 is TRUE", "Both P1 and P2 are FALSE", "Both P1 and P2 are TRUE"),
  ["C"], None)

at(6)

q(8, "Sequences and Series",
  p(r"If \(\frac{1}{2\cdot 3^{10}} + \frac{1}{2^2\cdot 3^9} + \ldots + \frac{1}{2^{10}\cdot 3} = \frac{K}{2^{10}\cdot 3^{10}}\), then the remainder when K is divided by 6 is :"),
  opts("1", "2", "3", "5"),
  ["D"],
  p(r"\(\frac{1}{2^1\cdot 3^{10}} + \frac{1}{2^2\cdot 3^9} + \ldots\ldots + \frac{1}{2^9\cdot 3^2} + \frac{1}{2^{10}\cdot 3^1} = \frac{k}{2^{10}\cdot 3^{10}}\)",
    r"\(\Rightarrow k = 2^9 + 2^8\cdot 3 + 2^7\cdot 3^2 + \ldots\ldots + 2\cdot 3^8 + 3^9 = 3^{10} - 2^{10} = (3^5 - 2^5)(3^5 + 2^5)\)",
    r"\(= 211 \times 275\)",
    r"\(= (210 + 1)(270 + 5)\)",
    r"\(= (6\lambda + 1)(6\mu + 5)\)",
    "Remainder = 5"))

q(9, "Limits and Derivatives",
  p(r"Let \(f(x)\) be a polynomial function such that \(f(x) + f'(x) + f''(x) = x^5 + 64\). Then, the value of \(\displaystyle\lim_{x \to 1} \frac{f(x)}{x - 1}\) is equal to :"),
  opts("&minus;15", "&minus;60", "60", "15"),
  ["A"],
  p(r"As \(f(x) + f'(x) + f''(x) = x^5 + 64\)",
    r"\(\Rightarrow f(x)\) is a polynomial in x with degree 5",
    r"Let \(f(x) = x^5 + ax^4 + bx^3 + cx^2 + dx + e\)",
    r"\(\Rightarrow f'(x) = 5x^4 + 4ax^3 + 3bx^2 + 2cx + d\)",
    r"and \(f''(x) = 20x^3 + 12ax^2 + 6bx + 2c\)",
    r"Since \(f(x) + f'(x) + f''(x) = x^5 + 64\)",
    r"\(\Rightarrow a + 5 = 0,\ b + 4a + 20 = 0,\ c + 3b + 12a = 0,\ d + 2c + 6b = 0\) and \(e + d + 2c = 64\)",
    r"\(\Rightarrow a = -5,\ b = 0,\ c = 60,\ d = -120,\ e = 64\)",
    r"\(\Rightarrow f(x) = x^5 - 5x^4 + 60x^2 - 120x + 64\)",
    r"\(\Rightarrow f(x) = (x - 1)(x^4 - 4x^3 - 4x^2 + 56x - 64)\)",
    r"\(\Rightarrow \frac{f(x)}{x - 1} = x^4 - 4x^3 - 4x^2 + 56x - 64\)",
    r"\(\lim_{x \to 1} \frac{f(x)}{x - 1} = 1 - 4 - 4 + 56 - 64 = -15\)"))

at(7)

q(10, "Probability",
  p(r"Let \(E_1\) and \(E_2\) be two events such that the conditional probabilities \(P(E_1 | E_2) = \frac{1}{2}\), \(P(E_2 | E_1) = \frac{3}{4}\) and \(P(E_1 \cap E_2) = \frac{1}{8}\). Then :"),
  opts(r"\(P(E_1 \cap E_2) = P(E_1)\cdot P(E_2)\)",
       r"\(P(E_1' \cap E_2') = P(E_1')\cdot P(E_2)\)",
       r"\(P(E_1 \cap E_2') = P(E_1)\cdot P(E_2)\)",
       r"\(P(E_1' \cap E_2) = P(E_1)\cdot P(E_2)\)"),
  ["C"],
  p(r"\(P(E_1 \cap E_2) = \frac{1}{8} = P(E_1)\,P\!\left(\frac{E_2}{E_1}\right) = P(E_2)\,P\!\left(\frac{E_1}{E_2}\right)\)",
    r"So \(\frac{1}{8} = P(E_1) \times \frac{3}{4}\)",
    r"\(P(E_1) = \frac{1}{6}\)",
    r"And \(\frac{1}{8} = P(E_2) \times \frac{1}{2}\)",
    r"\(P(E_2) = \frac{1}{4}\)",
    "Now option",
    r"(1) \(P(E_1)\,P(E_2) = \frac{1}{6} \times \frac{1}{4} = \frac{1}{24} \ne P(E_1 \cap E_2)\)",
    r"(2) \(P(\overline{E_1})\,P(\overline{E_2}) = \frac{5}{6} \times \frac{3}{4} = \frac{15}{24}\)",
    r"\(P(\overline{E_1} \cap \overline{E_2}) = P(\overline{E_1 \cup E_2}) = 1 - P(E_1 \cup E_2) = 1 - [P(E_1) + P(E_2) - P(E_1 \cap E_2)] = 1 - \left(\frac{1}{6} + \frac{1}{4} - \frac{1}{8}\right) = 1 - \frac{7}{24} = \frac{17}{24}\)",
    r"\(P(\overline{E_1} \cap \overline{E_2}) \ne P(\overline{E_1})\,P(\overline{E_2})\)",
    r"(3) \(P(\overline{E_1} \cap E_2) = P(E_2) - P(E_1 \cap E_2) = \frac{1}{4} - \frac{1}{8} = \frac{1}{8} \ne P(E_1)\,P(E_2)\)",
    r"(4) \(P(E_1 \cap \overline{E_2}) = P(E_1) - P(E_1 \cap E_2) = \frac{1}{6} - \frac{1}{8} = \frac{1}{24} = P(E_1)\,P(E_2)\)"),
  key='Verified on review (NTA key: option C, Resonance: option C)',
  note="The source prints only three options; the fourth, P(E1' n E2) = P(E1).P(E2), has been restored as option D from the printed working, which checks it as its (3). With P(E1) = 1/6 and P(E2) = 1/4, only P(E1 n E2') = 1/6 - 1/8 = 1/24 = P(E1)P(E2) holds, so the answer is C.")

at(8)

q(11, "Matrices",
  p(r"Let \(A = \begin{bmatrix}0 & -2\\ 2 & 0\end{bmatrix}\). If M and N are two matrices given by \(M = \sum_{k=1}^{10} A^{2k}\) and \(N = \sum_{k=1}^{10} A^{2k-1}\), then \(MN^2\) is :"),
  opts("a non-identity symmetric matrix", "a skew-symmetric matrix",
       "neither symmetric nor skew-symmetric matrix", "an identity matrix"),
  ["A"],
  p(r"\(A^2 = \begin{bmatrix}0 & -2\\ 2 & 0\end{bmatrix}\begin{bmatrix}0 & -2\\ 2 & 0\end{bmatrix} = \begin{bmatrix}-4 & 0\\ 0 & -4\end{bmatrix} = -4I\) (symmetric)",
    r"and \(A^3 = -4A\) (skew symmetric)",
    r"\(\Rightarrow M = \sum_{k=1}^{10} A^{2k} = \left[(-4) + (-4)^2 + (-4)^3 + \ldots + (-4)^{10}\right]I = -4\lambda I\) is symmetric",
    r"\(\Rightarrow N = \sum_{k=1}^{10} A^{2k-1} = A\left[1 + (-4) + (-4)^2 + \ldots + (-4)^9\right]I = \lambda A\) is skew symmetric",
    r"where \(\lambda = \{1 + (-4) + (-4)^2 + \ldots + (-4)^9\}\)",
    r"Now \(MN = -4\lambda^2 A = NM\)",
    r"\(\Rightarrow MN^2 = (MN)N = (NM)N = N(MN) = N(NM) = N^2M\)",
    r"Hence \((MN^2)^T = (N^2)^T M^T = (N^T)^2 M^T = (-N)^2 M = N^2M\)",
    r"\(\Rightarrow MN^2\) is symmetric matrix"))

q(12, "Application of Derivatives",
  p(r"Let \(g : (0, \infty) \to \mathbf{R}\) be a differentiable function such that \(\displaystyle\int \left(\frac{x(\cos x - \sin x)}{e^x + 1} + \frac{g(x)\left(e^x + 1 - xe^x\right)}{(e^x + 1)^2}\right)dx = \frac{x\,g(x)}{e^x + 1} + c\), for all \(x \gt 0\), where c is an arbitrary constant. Then :"),
  opts(r"\(g\) is decreasing in \(\left(0, \frac{\pi}{4}\right)\)",
       r"\(g'\) is increasing in \(\left(0, \frac{\pi}{4}\right)\)",
       r"\(g + g'\) is increasing in \(\left(0, \frac{\pi}{2}\right)\)",
       r"\(g - g'\) is increasing in \(\left(0, \frac{\pi}{2}\right)\)"),
  ["D"], None)

at(9)

q(13, "Relations and Functions",
  p(r"Let \(f : \mathbf{R} \to \mathbf{R}\) and \(g : \mathbf{R} \to \mathbf{R}\) be two functions defined by \(f(x) = \log_e(x^2 + 1) - e^{-x} + 1\) and \(g(x) = \frac{1 - 2e^{2x}}{e^x}\). Then, for which of the following range of \(\alpha\), the inequality \(f\!\left(g\!\left(\frac{(\alpha - 1)^2}{3}\right)\right) \gt f\!\left(g\!\left(\alpha - \frac{5}{3}\right)\right)\) holds ?"),
  opts("(2, 3)", "(&minus;2, &minus;1)", "(1, 2)", "(&minus;1, 1)"),
  ["A"], None)

q(14, "Vector Algebra",
  p(r"Let \(\vec{a} = a_1\hat{i} + a_2\hat{j} + a_3\hat{k}\), \(a_i \gt 0\), \(i = 1, 2, 3\) be a vector which makes equal angles with the coordinate axes OX, OY and OZ. Also, let the projection of \(\vec{a}\) on the vector \(3\hat{i} + 4\hat{j}\) be 7. Let \(\vec{b}\) be a vector obtained by rotating \(\vec{a}\) with \(90^\circ\). If \(\vec{a}\), \(\vec{b}\) and x-axis are coplanar, then projection of a vector \(\vec{b}\) on \(3\hat{i} + 4\hat{j}\) is equal to :"),
  opts(r"\(\sqrt{7}\)", r"\(\sqrt{2}\)", "2", "7"),
  ["B"], None)

at(10)

q(15, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \((x + 1)y' - y = e^{3x}(x + 1)^2\), with \(y(0) = \frac{1}{3}\). Then, the point \(x = -\frac{4}{3}\) for the curve \(y = y(x)\) is :"),
  opts("not a critical point", "a point of local minima", "a point of local maxima", "a point of inflection"),
  ["B"], None)

q(16, "Conic Sections",
  p(r"If \(y = m_1x + c_1\) and \(y = m_2x + c_2\), \(m_1 \ne m_2\) are two common tangents of circle \(x^2 + y^2 = 2\) and parabola \(y^2 = x\), then the value of \(8|m_1m_2|\) is equal to :"),
  opts(r"\(3 + 4\sqrt{2}\)", r"\(-5 + 6\sqrt{2}\)", r"\(-4 + 3\sqrt{2}\)", r"\(7 + 6\sqrt{2}\)"),
  ["C"],
  p(r"Let equation of tangent \(y = mx + \frac{1}{4m}\)",
    "then is also tangent to curve",
    r"\(\left|\frac{0 - 0 + \frac{1}{4m}}{\sqrt{m^2 + 1}}\right| = \sqrt{2}\)",
    r"\(\frac{1}{16m^2} = 2(m^2 + 1)\)",
    r"\(32m^4 + 32m^2 - 1 = 0\)",
    r"\(m^2 = \frac{-32 + \sqrt{(32)^2 + 4 \times 32}}{64}\)",
    r"then the value of \(8\,|m_1\cdot m_2| = 8m^2\)",
    r"\(= 8 \times \left(\frac{-32 + \sqrt{(32)^2 + 4 \times 32}}{64}\right)\)",
    r"\(= -4 + \sqrt{18} = 3\sqrt{2} - 4\)"))

at(11)

q(17, "Three Dimensional Geometry",
  p(r"Let Q be the mirror image of the point \(P(1, 0, 1)\) with respect to the plane \(S : x + y + z = 5\). If a line L passing through \((1, -1, -1)\), parallel to the line PQ meets the plane S at R, then \(QR^2\) is equal to :"),
  opts("2", "5", "7", "11"),
  ["B"],
  p(r"Let T be the foot of the perpendicular from \(P(1, 0, 1)\) to the plane \(x + y + z - 5 = 0\), so that T is the mid-point of PQ, with \(Q(\lambda + 1, \lambda, \lambda + 1)\).",
    r"\(PQ : \frac{x - 1}{1} = \frac{y}{1} = \frac{z - 1}{1} = \lambda\)",
    r"\(\Rightarrow T\left(\frac{\lambda + 2}{2}, \frac{\lambda}{2}, \frac{\lambda + 2}{2}\right) \Rightarrow \frac{3\lambda + 4}{2} = 5\)",
    r"\(\Rightarrow \lambda = 2\) so \(T(2, 1, 2)\) and \(Q(3, 2, 3)\)",
    r"Let \(A(1, -1, -1)\)",
    r"\(AR : \frac{x - 1}{1} = \frac{y + 1}{1} = \frac{z + 1}{1} = t\)",
    r"\(\Rightarrow R(1 + t, -1 + t, -1 + t)\)",
    r"\(\Rightarrow -1 + 3t = 5 \Rightarrow t = 2\)",
    r"So \(R(3, 1, 1)\)",
    r"\(QR^2 = 1 + 4 = 5\)"))

at(12)

q(18, "Differential Equations",
  p(r"If the solution curve \(y = y(x)\) of the differential equation \(y^2dx + (x^2 - xy + y^2)dy = 0\), which passes through the point \((1, 1)\) and intersects the line \(y = \sqrt{3}x\) at the point \((\alpha, \sqrt{3}\alpha)\), then value of \(\log_e(\sqrt{3}\alpha)\) is equal to :"),
  opts(r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{2}\)", r"\(\frac{\pi}{12}\)", r"\(\frac{\pi}{6}\)"),
  ["C"], None)

q(19, "Conic Sections",
  p(r"Let \(x = 2t,\ y = \frac{t^2}{3}\) be a conic. Let S be the focus and B be the point on the axis of the conic such that \(SA \perp BA\), where A is any point on the conic. If k is the ordinate of the centroid of the \(\Delta SAB\), then \(\displaystyle\lim_{t \to 1} k\) is equal to :"),
  opts(r"\(\frac{17}{18}\)", r"\(\frac{19}{18}\)", r"\(\frac{11}{18}\)", r"\(\frac{13}{18}\)"),
  ["D"], None)

at(13)

q(20, "Complex Numbers and Quadratic Equations",
  p(r"Let a circle C in complex plane pass through the points \(z_1 = 3 + 4i\), \(z_2 = 4 + 3i\) and \(z_3 = 5i\). If \(z(\ne z_1)\) is a point on C such that the line through z and \(z_1\) is perpendicular to the line through \(z_2\) and \(z_3\), then \(\arg(z)\) is equal to :"),
  opts(r"\(\tan^{-1}\left(\frac{2}{\sqrt{5}}\right) - \pi\)", r"\(\tan^{-1}\left(\frac{24}{7}\right) - \pi\)",
       r"\(\tan^{-1}(3) - \pi\)", r"\(\tan^{-1}\left(\frac{3}{4}\right) - \pi\)"),
  ["B"], None)

q(21, "Binomial Theorem",
  p(r"Let \(C_r\) denote the binomial coefficient of \(x^r\) in the expansion of \((1 + x)^{10}\). If for \(\alpha, \beta \in \mathbf{R}\),",
    r"\(C_1 + 3\cdot 2\,C_2 + 5\cdot 3\,C_3 + \ldots\) upto 10 terms \(= \frac{\alpha \times 2^{11}}{2^{\beta} - 1}\left(C_0 + \frac{C_1}{2} + \frac{C_2}{3} + \ldots\text{ upto 10 terms}\right)\)",
    r"then the value of \(\alpha + \beta\) is equal to ________."),
  [],
  {"value": 147.5, "tolerance": 0},
  None,
  status="BONUS",
  key="NTA answer: Bonus (marks to all); Resonance's own answer: 147.5",
  note="NTA's final key for this question is Bonus; Resonance prints its own answer 147.5. No solution is printed.")

q(22, "Permutations and Combinations",
  p("The number of 3-digit odd numbers, whose sum of digits is a multiple of 7, is ________."),
  [],
  {"value": 63, "tolerance": 0},
  p("Largest digit in number = 9",
    "Sum of three digit maximum can be = 27",
    "Hence sum of digit can be = 7, 14, 21",
    r"Now let the number be \(a_1a_2a_3\) with \(a_1 + a_2 + a_3 = 7, 14, 21\) and \(a_3\) odd.",
    r"C-1 \(a_1 + a_2 + a_3 = 7\), \(a_3\) = odd",
    r"\(a_3 = 1\): \((a_1, a_2) \equiv (1, 5), (2, 4), (3, 3), (4, 2), (5, 1), (6, 0)\), total number = 6",
    r"\(a_3 = 3\): \((a_1, a_2) \equiv (1, 3), (2, 2), (3, 1), (4, 0)\), total number = 4",
    r"\(a_3 = 5\): \((a_1, a_2) \equiv (1, 1), (2, 0)\), total number = 2",
    r"C-2 \(a_1 + a_2 + a_3 = 14\)",
    r"\(a_3 = 1\): \((a_1, a_2) \equiv (4, 9), (5, 8), \ldots\ldots, (9, 4)\), total number = 6",
    r"\(a_3 = 3\): \((a_1, a_2) \equiv (2, 9), (3, 8), \ldots\ldots, (9, 2)\), total number = 8",
    r"\(a_3 = 5\): \((a_1, a_2) \equiv (1, 8), \ldots\ldots, (8, 1), (9, 0)\), total number = 9",
    r"\(a_3 = 7\): \((a_1, a_2) \equiv (1, 6), \ldots\ldots, (6, 1), (7, 0)\), total number = 7",
    r"\(a_3 = 9\): \((a_1, a_2) \equiv (1, 4), \ldots\ldots, (4, 1), (5, 0)\), total number = 5",
    r"C-3 \(a_1 + a_2 + a_3 = 21\)",
    r"\(a_3 = 3\): \((a_1, a_2) \equiv (9, 9)\), total number = 1",
    r"\(a_3 = 5\): \((a_1, a_2) \equiv (7, 9), (8, 8), (9, 7)\), total number = 3",
    r"\(a_3 = 7\): \((a_1, a_2) \equiv (5, 9), \ldots\ldots, (9, 5)\), total number = 5",
    r"\(a_3 = 9\): \((a_1, a_2) \equiv (3, 9), \ldots\ldots, (9, 3)\), total number = 7",
    "Total = 63"),
  note="After Q29's answer, the PDF prints a second working for this question that omits the cases with a zero digit and totals 57; it contradicts the answer 63 (which the working above, and the key, give), so it is not reproduced.")

at(14)

q(23, "Vector Algebra",
  p(r"Let \(\theta\) be the angle between the vectors \(\vec{a}\) and \(\vec{b}\), where \(|\vec{a}| = 4\), \(|\vec{b}| = 3\) and \(\theta \in \left(\frac{\pi}{4}, \frac{\pi}{3}\right)\). Then \(\left|(\vec{a} - \vec{b}) \times (\vec{a} + \vec{b})\right|^2 + 4(\vec{a}\cdot\vec{b})^2\) is equal to ________."),
  [],
  {"value": 576, "tolerance": 0},
  p(r"Given \(|\vec{a}| = 4,\ |\vec{b}| = 3,\ \vec{a}\wedge\vec{b} \in \left(\frac{\pi}{4}, \frac{\pi}{3}\right)\)",
    r"\(\left|(\vec{a} + \vec{b}) \times (\vec{a} - \vec{b})\right|^2 + 4(\vec{a}\cdot\vec{b})^2\)",
    r"\(\left|-\vec{a} \times \vec{b} + \vec{b} \times \vec{a}\right|^2 + 4(\vec{a}\cdot\vec{b})^2\)",
    r"\(4\left|\vec{a} \times \vec{b}\right|^2 + 4(\vec{a}\cdot\vec{b})^2\)",
    r"\(= 4\,|\vec{a}|^2\,|\vec{b}|^2\)",
    r"\(= 4 \times 16 \times 9 = 64 \times 9 = 576\)"))

q(24, "Conic Sections",
  p(r"Let the abscissae of the two points P and Q be the roots of \(2x^2 - rx + p = 0\) and the ordinates of P and Q be the roots of \(x^2 - sx - q = 0\). If the equation of the circle described on PQ as diameter is \(2(x^2 + y^2) - 11x - 14y - 22 = 0\), then \(2r + s - 2q + p\) is equal to ________."),
  [],
  {"value": 7, "tolerance": 0},
  None)

q(25, "Trigonometric Functions",
  p(r"The number of values of x in the interval \(\left(\frac{\pi}{4}, \frac{7\pi}{4}\right)\) for which \(14\,\text{cosec}^2 x - 2\sin^2 x = 21 - 4\cos^2 x\) holds, is ________."),
  [],
  {"value": 4, "tolerance": 0},
  None)

q(26, "Sequences and Series",
  p(r"For a natural number n, let \(\alpha_n = 19^n - 12^n\). Then, the value of \(\frac{31\alpha_9 - \alpha_{10}}{57\alpha_8}\) is ________."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\Rightarrow \frac{31(19^9 - 12^9) - (19^{10} - 12^{10})}{57(19^8 - 12^8)}\)",
    r"\(\Rightarrow \frac{19^9(12) - 12^9(19)}{57(19^8 - 12^8)}\)",
    r"\(\Rightarrow \frac{19 \times 12(19^8 - 12^8)}{57(19^8 - 12^8)}\)",
    r"\(\Rightarrow 4\)"))

at(15)

q(27, "Relations and Functions",
  p(r"Let \(f : \mathbf{R} \to \mathbf{R}\) be a function defined by \(f(x) = \left(2\left(1 - \frac{x^{25}}{2}\right)(2 + x^{25})\right)^{\frac{1}{50}}\). If the function \(g(x) = f(f(f(x))) + f(f(x))\), then the greatest integer less than or equal to \(g(1)\) is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(g(x) = f(f(f(x))) + f(f(x))\)",
    r"\(g(1) = f(f(f(1))) + f(f(1))\) ........(1)",
    r"\(f(1) = \sqrt{3}\)",
    r"\(f(f(1)) = f(\sqrt{3}) = ((2 - x)(2 + x))^{1/2} = (4 - 3)^{1/2} = 1\)",
    r"\(f(f(f(1))) = f(1) = \sqrt{3}\)",
    r"\(\Rightarrow [g(1)] = [\sqrt{3} + 1] = 2\)"))

q(28, "Three Dimensional Geometry",
  p(r"Let the lines",
    r"\(L_1 : \vec{r} = \lambda(\hat{i} + 2\hat{j} + 3\hat{k}),\ \lambda \in \mathbf{R}\)",
    r"\(L_2 : \vec{r} = (\hat{i} + 3\hat{j} + \hat{k}) + \mu(\hat{i} + \hat{j} + 5\hat{k});\ \mu \in \mathbf{R}\),",
    r"intersect at the point S. If a plane \(ax + by - z + d = 0\) passes through S and is parallel to both the lines \(L_1\) and \(L_2\), then the value of \(a + b + d\) is equal to ________."),
  [],
  {"value": 5, "tolerance": 0},
  None)

q(29, "Permutations and Combinations",
  p(r"Let A be a \(3 \times 3\) matrix having entries from the set \(\{-1, 0, 1\}\). The number of all such matrices A having sum of all the entries equal to 5, is ________."),
  [],
  {"value": 414, "tolerance": 0},
  None)

at(16)

q(30, "Sequences and Series",
  p(r"The greatest integer less than or equal to the sum of first 100 terms of the sequence \(\frac{1}{3}, \frac{5}{9}, \frac{19}{27}, \frac{65}{81}, \ldots\) is equal to ________."),
  [],
  {"value": 98, "tolerance": 0},
  p(r"\(S = \left(1 - \frac{2}{3}\right) + \left(1 - \frac{4}{9}\right) + \left(1 - \frac{8}{27}\right) + \ldots\) upto 100 terms",
    r"\(S = 100 - \left(\frac{2}{3} + \left(\frac{2}{3}\right)^2 + \left(\frac{2}{3}\right)^3 + \ldots\text{ 100 terms}\right)\)",
    r"\(S = 100 - \frac{2}{3}\left[\frac{1 - \left(\frac{2}{3}\right)^{100}}{1 - \frac{2}{3}}\right]\)",
    r"\(S = 100 - 2\left[1 - \left(\frac{2}{3}\right)^{100}\right]\)",
    r"\(S = 98 + 2\left(\frac{2}{3}\right)^{100}\)",
    r"\(0 \lt 2 \times \left(\frac{2}{3}\right)^{100} \lt 1\)",
    r"\([S] = 98\)"))

paper.save()
