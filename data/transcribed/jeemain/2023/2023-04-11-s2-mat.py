"""11 Apr 2023 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-04-11-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Determinants",
  p(r"If \(\begin{vmatrix} x + 1 & x & x \\ x & x + \lambda & x \\ x & x & x + \lambda^2 \end{vmatrix} = \frac{9}{8}(103x + 81)\), then \(\lambda, \frac{\lambda}{3}\) are the roots of the equation"),
  opts(r"\(4x^2 - 24x + 27 = 0\)", r"\(4x^2 - 24x - 27 = 0\)", r"\(4x^2 + 24x + 27 = 0\)", r"\(4x^2 + 24x - 27 = 0\)"),
  ["A"],
  p(r"Put \(x = 0 \Rightarrow \begin{vmatrix} 1 & 0 & 0 \\ 0 & \lambda & 0 \\ 0 & 0 & \lambda^2 \end{vmatrix} = \frac{729}{8} \Rightarrow \lambda = \frac{9}{2}\)",
    r"The equation whose roots are \(\frac{9}{2}\) &amp; \(\frac{3}{2}\) is \(x^2 - \frac{12x}{2} + \frac{27}{4} = 0 \Rightarrow 4x^2 - 24x + 27 = 0\)"))

q(2, "Sequences and Series",
  p(r"Let a, b, c and d be positive real numbers such that \(a + b + c + d = 11\). If the maximum value of \(a^5b^3c^2d\) is \(3750\beta\), then the value of \(\beta\) is"),
  opts("110", "90", "55", "108"),
  ["B"],
  p(r"By AM \(\ge\) GM",
    r"\(\frac{5\left(\frac{a}{5}\right) + 3\left(\frac{b}{3}\right) + 2\left(\frac{c}{2}\right) + d}{11} \ge \left(\left(\frac{a}{5}\right)^5\left(\frac{b}{3}\right)^3\left(\frac{c}{2}\right)^2 d\right)^{\frac{1}{11}}\)",
    r"\(1 \ge \frac{a^5b^3c^2d}{3125 \times 27 \times 4}\)",
    r"\(3125 \times 108 \ge a^5b^3c^2d\)",
    r"Now \(\beta(3750) = 3125 \times 108\)",
    r"\(\beta = 90\)"))

q(3, "Relations and Functions",
  p(r"Let \(A = \lbrace 1, 3, 4, 6, 9 \rbrace\) and \(B = \lbrace 2, 4, 5, 8, 10 \rbrace\). Let R be a relation defined on \(A \times B\) such that \(R = \lbrace ((a_1, b_1), (a_2, b_2)) : a_1 \le b_2\) and \(b_1 \le a_2 \rbrace\). Then the number of elements in the set R is"),
  opts("180", "26", "160", "52"),
  ["C"],
  p(r"If \(a_1 = 1\) then \(b_2\) can be 2, 4, 5, 8, 10: 5 cases",
    r"\(a_1 = 3\) then \(b_2\) = 4 cases",
    r"\(a_1 = 4\) then \(b_2\) = 4",
    r"\(a_1 = 6\) then \(b_2\) = 2 case",
    r"\(a_1 = 9\) then \(b_2\) = 1 case",
    "total = 16 cases",
    "also with",
    r"\(a_2 = 3\) then \(b_1\) = 1 case",
    r"\(a_2 = 4\) then \(b_1\) = 2 cases",
    r"\(a_2 = 6\) then \(b_1\) = 3 cases",
    r"\(a_2 = 9\) then \(b_1\) = 4 cases",
    "total 10 cases",
    r"so total relations = 160"))

at(3)

q(4, "Three Dimensional Geometry",
  p(r"Let P be the plane passing through the points \((5, 3, 0)\), \((13, 3, -2)\) and \((1, 6, 2)\). For \(\alpha \in N\), if the distances of the points \(A(3, 4, \alpha)\) and \(B(2, \alpha, a)\) from the plane P are 2 and 3 respectively, then the positive value of a is"),
  opts("5", "6", "3", "4"),
  ["D"],
  p(r"Plane (Normal) \(= \overrightarrow{AB} \times \overrightarrow{AC}\)",
    r"\(= \begin{vmatrix} i & j & k \\ 8 & 0 & -2 \\ -4 & 3 & 2 \end{vmatrix} = i(6) - j(8) + k(24)\)",
    r"eqn. plane \(= 3(x - 5) - 4(y - 3) + 12(z) = 0\)",
    r"\(3x - 4y + 12z - 3 = 0\)",
    r"Now \(\pm 2 = \left|\frac{9 - 16 + 12\alpha - 3}{13}\right|\)",
    r"\(\pm 26 = 12\alpha - 10\)",
    r"\(\alpha = 3, \frac{-4}{3}\)",
    r"and \(\pm 3 = \left|\frac{6 - 12 + 12a - 3}{13}\right|\)",
    r"\(\pm 39 = 12a - 9\)",
    r"\(a = 4\) Ans."))

q(5, "Sets",
  p(r"The converse of \(((\sim p) \wedge q) \Rightarrow r\) is"),
  opts(r"\(((\sim p) \vee q) \Rightarrow r\)", r"\((\sim r) \Rightarrow p \wedge q\)", r"\((\sim r) \Rightarrow ((\sim p) \wedge q)\)", r"\((p \vee (\sim q)) \Rightarrow (\sim r)\)"),
  ["D"],
  p(r"Converse of \(((\sim p) \wedge q) \to r\)",
    r"is \(r \to ((\sim p) \wedge q)\)",
    r"\((\sim r) \vee ((\sim p) \wedge q)\)",
    r"or \(((\sim p) \wedge q) \vee (\sim r)\)",
    r"or \(p \wedge (\sim q) \to (\sim r)\)"),
  note="The last line of the working is printed with \\(\\wedge\\) between p and (~q), but option (4) (the answer) has \\(\\vee\\); the answer is unaffected.")

q(6, "Relations and Functions",
  p(r"The domain of the function \(f(x) = \frac{1}{\sqrt{[x]^2 - 3[x] - 10}}\) is (where \([x]\) denotes the greatest integer less than or equal to x)"),
  opts(r"\((-\infty, -2) \cup [6, \infty)\)", r"\((-\infty, -2) \cup (5, \infty)\)", r"\((-\infty, -3] \cup [6, \infty)\)", r"\((-\infty, -3] \cup (5, \infty)\)"),
  ["A"],
  p(r"Let \([x] = t\)",
    r"\(t^2 - 3t - 10 > 0\)",
    r"\((t - 5)(t + 2) > 0\)",
    r"\(t \lt -2\) or \(t > 5\)",
    r"\([x] \lt -2\) or \([x] > 5\)",
    r"\(x \in (-\infty, -2) \cup x \in [6, \infty)\)"))

at(4)

q(7, "Conic Sections",
  p(r"If the radius of the largest circle with centre \((2, 0)\) inscribed in the ellipse \(x^2 + 4y^2 = 36\) is r, then \(12r^2\) is equal to"),
  opts("92", "69", "72", "115"),
  ["A"],
  p(r"Normal \(\frac{36x}{6\cos\theta} - \frac{9y}{3\sin\theta} = 36 - 9\)",
    r"it passes \((2, 0)\)",
    r"\(\frac{72}{6\cos\theta} = 27\)",
    r"\(\frac{4}{9} = \cos\theta\)",
    r"Now \(\sin\theta = \frac{\sqrt{65}}{9}\)",
    r"Now rad. \(= \sqrt{(6\cos\theta - 2)^2 + (3\sin\theta)^2}\)",
    r"\(= \sqrt{\left(\frac{8}{3} - 2\right)^2 + 9 \times \frac{65}{81}}\)",
    r"\(= \sqrt{\frac{4 + 65}{9}} = \sqrt{\frac{69}{9}}\)",
    r"Now \(12r^2 = 12 \times \frac{69}{9} = 4 \times 23 = 92\)"))

q(8, "Integrals",
  p(r"Let the function \(f : [0, 2] \to R\) be defined as",
    r"\(f(x) = \begin{cases} e^{\min\lbrace x^2,\, x - [x] \rbrace}, & x \in [0, 1) \\ e^{[x - \log_e x]}, & x \in [1, 2) \end{cases}\)",
    r"where \([t]\) denotes the greatest integer less than or equal to t. Then the value of the integral \(\int_0^2 x f(x)\,dx\) is"),
  opts(r"\((e - 1)\left(e^2 + \frac{1}{2}\right)\)", r"\(2e - 1\)", r"\(1 + \frac{3e}{2}\)", r"\(2e - \frac{1}{2}\)"),
  ["D"],
  p(r"\(f(x) = \begin{cases} e^{x^2} & x \in (0, 1) \\ e & x \in [1, 2) \end{cases}\)",
    r"Now \(\int_0^2 x f(x)\,dx = \int_0^1 x e^{x^2}\,dx + \int_1^2 x \cdot e\,dx = 2e - \frac{1}{2}\)"))

at(5)

q(9, "Trigonometric Functions",
  p(r"The angle of elevation of the top P of a tower from the feet of one person standing due South of the tower is \(45^\circ\) and from the feet of another person standing due west of the tower is \(30^\circ\). If the height of the tower is 5 meters, then the distance (in meters) between the two persons is equal to"),
  opts(r"\(\frac{5}{2}\sqrt{5}\)", "10", "5", r"\(5\sqrt{5}\)"),
  ["B"],
  p(img(9, 5, (190, 300, 500, 605), "Tower AB of height 5 m with its foot at A and top at B; person P is due south of A and person Q is due west of A; the angle of elevation of B from P is 45 degrees and from Q is 30 degrees, and right angles of 90 degrees are marked at A"),
    "Let tower be AB",
    "A is foot of tower",
    r"Then \(AP = 5\cot 45^\circ\)",
    r"\(= 5\)",
    r"&amp; \(AQ = 5\cot 30^\circ = 5\sqrt{3}\) m",
    r"Now \(PQ = \sqrt{AP^2 + AQ^2} = \sqrt{25 + 25 \times 3} = 10\)"))

q(10, "Integrals",
  p(r"If \(f : R \to R\) be a continuous function satisfying \(\int_0^{\pi/2} f(\sin 2x)\sin x\,dx + \alpha\int_0^{\pi/4} f(\cos 2x)\cos x\,dx = 0\), then the value of \(\alpha\) is"),
  opts(r"\(-\sqrt{3}\)", r"\(\sqrt{3}\)", r"\(-\sqrt{2}\)", r"\(\sqrt{2}\)"),
  ["C"],
  p(r"\(I = \int_0^{\pi/2} f(\sin 2x)\sin x\,dx\)",
    r"\(\int_0^{\pi/4} f(\sin 2x)\sin x\,dx + \int_{\pi/4}^{\pi/2} f(\sin 2x)\sin x\,dx\)",
    r"\(\int_0^{\pi/4} f(\cos 2x)\sin\left(\frac{\pi}{4} - x\right)dx + \int_0^{\pi/4} f\left(\sin 2\left(\frac{\pi}{4} + x\right)\right)\sin\left(\frac{\pi}{4} + x\right)dx\)",
    r"\(I = \int_0^{\pi/4} f(\cos 2x)\left(\frac{1}{\sqrt{2}}\cos x - \frac{1}{\sqrt{2}}\sin x\right)dx + \int_0^{\pi/4} f(\cos 2x)\left(\frac{1}{\sqrt{2}}\cos x + \frac{1}{\sqrt{2}}\sin x\right)dx\)",
    r"\(I = \int_0^{\pi/4} f(\cos 2x)\left(\sqrt{2}\cos x\,dx\right)\)",
    r"\(\alpha = -\sqrt{2}\)"))

at(6)

q(11, "Continuity and Differentiability",
  p(r"Let f and g be two function defined by",
    r"\(f(x) = \begin{cases} x + 1, & x \lt 0 \\ |x - 1|, & x \ge 0 \end{cases}\) and \(g(x) = \begin{cases} x + 1, & x \lt 0 \\ 1, & x \ge 0 \end{cases}\)",
    r"Then \((g \circ f)(x)\) is"),
  opts(r"Continuous everywhere but not differentiable at \(x = 1\)", "Continuous everywhere but not differentiable exactly at one point",
       r"not continuous at \(x = -1\)", "differentiable everywhere"),
  ["B"],
  p(img(11, 6, (170, 435, 445, 640), "Graph of f: the line y = x + 1 for x less than 0 ending at an open circle at (0, 1), and the line y = x - 1 for x at least 0 starting at a filled point at (0, -1) and crossing the x-axis at 1"),
    r"\(g(f(x)) = \begin{cases} f(x) + 1 & f(x) \lt 0 \\ 1 & f(x) \ge 0 \end{cases}\)",
    r"\(g(f(x)) = \begin{cases} x + 1 + 1 & ;\, x \lt -1 \\ 1 & ;\, -1 \le x \lt 0 \\ x - 1 + 1 & ;\, 0 \le x \lt 1 \\ 1 & ;\, x \ge 1 \end{cases} \Rightarrow h(x) = g(f(x)) = \begin{cases} x + 2 & ;\, x \lt -1 \\ 1 & ;\, -1 \le x \lt 0 \\ 1 & ;\, 0 \le x \lt 1 \\ 1 & ;\, x \ge 1 \end{cases}\)",
    img(11, 6, (170, 850, 465, 1065), "Graph of gof(x): the line y = x + 1 rising from the lower left through (-1, 0) up to height 1 at x = 0, then a horizontal line at height 1 for all x to the right, with a dotted vertical marker to the right of 1")),
  note="In the printed working the branch for 0 \\le x < 1 is written x - 1 + 1 although |x - 1| = 1 - x there; g(f(x)) is 1 on that branch either way, and the answer is unaffected.")

at(6)

q(12, "Permutations and Combinations",
  p(r"If the letters of the word MATHS are permuted and all possible words so formed are arranged as in a dictionary with serial numbers, then the serial number of the word THAMS is"),
  opts("103", "102", "104", "101"),
  ["A"],
  p(r"Words beginning with A, H, M, S: \(4 \times 4! = 96\)",
    r"Words beginning with T, then A: \(3! = 6\)",
    r"Then the word THAMS itself: 1",
    r"Serial number \(= 96 + 6 + 1 = 103\)"))

at(7)

q(13, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation",
    r"\(\frac{dy}{dx} + \frac{5}{x(x^5 + 1)}y = \frac{(x^5 + 1)^2}{x^7}\), \(x > 0\). If \(y(1) = 2\), then \(y(2)\) is equal to"),
  opts(r"\(\frac{697}{128}\)", r"\(\frac{693}{128}\)", r"\(\frac{679}{128}\)", r"\(\frac{637}{128}\)"),
  ["B"],
  p(r"I.F. \(= e^{\int \frac{5}{x(1 + x^5)}dx}\)",
    r"\(e^{\int \frac{5}{x^6\left(\frac{1}{x^5} + 1\right)}dx}\)",
    r"Put \(\frac{1}{x^5} + 1 = t\)",
    r"\(\frac{-5}{x^6}dx = dt\)",
    r"\(e^{\int \frac{-dt}{t}} = e^{-\ln t} = \frac{1}{t}\)",
    r"\(= \frac{x^5}{1 + x^5}\)",
    r"Solution is \(y\left(\frac{x^5}{1 + x^5}\right) = \int \frac{x^5}{1 + x^5} \cdot \frac{(1 + x^5)^2}{x^7}dx + c\)",
    r"\(y\left(\frac{x^5}{1 + x^5}\right) = \frac{-1}{x} + \frac{x^4}{4} + c\)",
    r"Now \(y(1) = 2\) then \(\frac{2}{2} = \frac{-1}{1} + \frac{1}{4} + c\)",
    r"\(c = 2 - \frac{1}{4} = \frac{7}{4}\)",
    r"Now \(y(2) = \left(\frac{-1}{2} + 4 + \frac{7}{4}\right)\frac{33}{32} = \frac{693}{128}\)"),
  key="Verified on review (NTA key: option 2, Resonance: option 2)",
  note="The source printed the right-hand side as (x^2 + 1)^2/x^7; restored to (x^5 + 1)^2/x^7, which the working integrates and which gives the keyed value. With I.F. = x^5/(1 + x^5), y x^5/(1 + x^5) = -1/x + x^4/4 + 7/4, so y(2) = (21/4)(33/32) = 693/128 (option 2).")

at(8)

q(14, "Binomial Theorem",
  p(r"The sum of the coefficients of three consecutive terms in the binomial expansion of \((1 + x)^{n+2}\), which are in the ratio 1 : 3 : 5, is equal to"),
  opts("25", "63", "92", "41"),
  ["B"],
  p(r"Coefficients are \({}^{n+2}C_{r-1},\ {}^{n+2}C_r,\ {}^{n+2}C_{r+1}\)",
    r"Now \(\frac{{}^{n+2}C_{r-1}}{{}^{n+2}C_r} = \frac{1}{3} \Rightarrow n + 3 = 4r\) \(\ldots\) (1)",
    r"\(\frac{{}^{n+2}C_r}{{}^{n+2}C_{r+1}} = \frac{3}{5} \Rightarrow 3n + 1 = 8r\) \(\ldots\) (2)",
    r"By (1) &amp; (2) \(n = 5,\ r = 2\)",
    r"Now coefficients are \({}^7C_1,\ {}^7C_2,\ {}^7C_3\)",
    r"sum = 63 Ans."))

q(15, "Complex Numbers and Quadratic Equations",
  p(r"For \(a \in C\), let \(A = \lbrace z \in C : \text{Re}(a + \bar{z}) > \text{Im}(\bar{a} + z) \rbrace\) and \(B = \lbrace z \in C : \text{Re}(a + \bar{z}) \lt \text{Im}(\bar{a} + z) \rbrace\). Then among the two statements:",
    r"(S1) : If \(\text{Re}(a),\ \text{Im}(a) > 0\), then the set A contains all the real numbers",
    r"(S2): If \(\text{Re}(a),\ \text{Im}(a) \lt 0\), then the set B contains all the real numbers,"),
  opts(r"only (S2) is true", r"only (S1) is true", "both are true", "both are false"),
  ["D"],
  p(r"Let \(a = \alpha + i\beta\) &amp; \(z = x + iy\)",
    r"From S1 : \(A \to \alpha + x > -\beta + y\)",
    r"From S2 : \(B \to \alpha + x \lt -\beta + y\)",
    "By observing both are false."))

q(16, "Three Dimensional Geometry",
  p(r"Let the line passing through the points \(P(2, -1, 2)\) and \(Q(5, 3, 4)\) meet the plane \(x - y + z = 4\) at the point R. Then the distance of the point R from the plane \(x + 2y + 3z + 2 = 0\) measured parallel to the line \(\frac{x - 7}{2} = \frac{y + 3}{2} = \frac{z - 2}{1}\) is equal to"),
  opts(r"\(\sqrt{189}\)", r"\(\sqrt{31}\)", r"\(\sqrt{61}\)", "3"),
  ["D"],
  p(r"equ. of line from p, q",
    r"\(\frac{x - 2}{+3} = \frac{y + 1}{+4} = \frac{z - 2}{+2} = \lambda\)",
    r"Let \(R(3\lambda + 2,\ 4\lambda - 1,\ 2\lambda + 2)\)",
    r"Now it lies on plane \(x - y + z = 4\)",
    r"\(3\lambda + 2 - 4\lambda + 1 + 2\lambda + 2 = 4\)",
    r"\(\lambda = -1\)",
    r"\(R(-1, -5, 0)\)",
    "also",
    r"Line parallel to \(\frac{x - 7}{2} = \frac{y + 3}{2} = \frac{z - 2}{1}\) &amp; passes through \((-1, -5, 0)\)",
    r"\(\frac{x + 1}{2} = \frac{y + 5}{2} = \frac{z}{1} = t\) (let)",
    r"Let pt(s) on plane \(x + 2y + 3z + 2 = 0\) is \(S(2t - 1,\ 2t - 5,\ t)\)",
    r"\(2t - 1 + 4t - 10 + 3t + 2 = 0\)",
    r"\(9t = 9\)",
    r"\(t = 1\)",
    r"So \(S(1, -3, 1)\) Now distance",
    r"\(= \sqrt{4 + 4 + 1} = 3\)"))

at(9)

q(17, "Statistics",
  p(r"Let the mean of 6 observations 1, 2, 4, 5, x and y be 5 and their variance be 10. Then their mean deviation about the mean is equal to"),
  opts(r"\(\frac{10}{3}\)", "3", r"\(\frac{7}{3}\)", r"\(\frac{8}{3}\)"),
  ["D"],
  p(r"\(\frac{1 + 2 + 4 + 5 + x + y}{6} = 5 \Rightarrow x + y = 18\) \(\ldots\) (1)",
    r"\(\frac{1^2 + 2^2 + 4^2 + 5^2 + x^2 + y^2}{6} - (5)^2 = 10\)",
    r"\(\Rightarrow x^2 + y^2 = 164\) \(\ldots\) (2)",
    r"By (1) &amp; (2) \(x = 8,\ y = 10\)",
    r"Now mean deviation about mean \(= \frac{\sum|x - \bar{x}|}{6} = \frac{4 + 3 + 1 + 0 + 3 + 5}{6} = \frac{8}{3}\)"))

q(18, "Vector Algebra",
  p(r"If four distinct points with position vectors \(\vec{a}, \vec{b}, \vec{c}\) and \(\vec{d}\) are coplanar, then \([\vec{a}\ \vec{b}\ \vec{c}]\) is equal to"),
  opts(r"\([\vec{a}\ \vec{d}\ \vec{b}] + [\vec{d}\ \vec{c}\ \vec{a}] + [\vec{d}\ \vec{b}\ \vec{c}]\)",
       r"\([\vec{b}\ \vec{c}\ \vec{d}] + [\vec{d}\ \vec{a}\ \vec{c}] + [\vec{d}\ \vec{b}\ \vec{a}]\)",
       r"\([\vec{d}\ \vec{b}\ \vec{a}] + [\vec{a}\ \vec{c}\ \vec{d}] + [\vec{d}\ \vec{b}\ \vec{c}]\)",
       r"\([\vec{d}\ \vec{c}\ \vec{a}] + [\vec{b}\ \vec{d}\ \vec{a}] + [\vec{c}\ \vec{d}\ \vec{b}]\)"),
  ["D"],
  p(r"\(\vec{a}, \vec{b}, \vec{c}, \vec{d}\) are coplanar point then",
    r"vectors \(\vec{b} - \vec{a},\ \vec{c} - \vec{a},\ \vec{d} - \vec{a}\) are also coplanar",
    r"\([\vec{b} - \vec{a}\ \ \vec{c} - \vec{a}\ \ \vec{d} - \vec{a}] = 0\)",
    r"\([\vec{b}\ \vec{c}\ \vec{d}] - [\vec{b}\ \vec{c}\ \vec{a}] - [\vec{b}\ \vec{a}\ \vec{d}] - [\vec{a}\ \vec{c}\ \vec{d}] = 0\)",
    r"\([\vec{a}\ \vec{b}\ \vec{c}] = [\vec{b}\ \vec{c}\ \vec{d}] + [\vec{a}\ \vec{b}\ \vec{d}] + [\vec{a}\ \vec{d}\ \vec{c}]\)"))

at(10)

q(19, "Determinants",
  p(r"If the system of linear equations",
    r"\(7x + 11y + \alpha z = 13\)",
    r"\(5x + 4y + 7z = \beta\)",
    r"\(175x + 194y + 57z = 361\)",
    r"has infinitely many solutions, then \(\alpha + \beta + 2\) is equal to:"),
  opts("3", "4", "6", "5"),
  ["B"],
  p(r"For infinitely many solution",
    r"\(D = \begin{vmatrix} 7 & 11 & \alpha \\ 5 & 4 & 7 \\ 175 & 194 & 57 \end{vmatrix} = 0\)",
    r"\(7(228 - 1358) - 11(285 - 1225) + \alpha(970 - 700) = 0\)",
    r"\(-7 \times 1130 + 11 \times 940 + \alpha \times 270 = 0\)",
    r"\(1034 - 7910 = 27\alpha\)",
    r"\(\frac{-243}{27} = \alpha\)",
    r"\(\alpha = -9\)",
    r"Also \(D_x = \begin{vmatrix} 13 & 11 & -9 \\ \beta & 4 & 7 \\ 361 & 194 & 57 \end{vmatrix} = 0\)",
    r"\(\beta = 11\)"),
  note="In the printed working the line \"1034 - 7910 = 27\\(\\alpha\\)\" drops a zero (the terms are 10340 and 270\\(\\alpha\\)); the next line, \\(\\alpha = -243/27 = -9\\), is correct and the answer is unaffected.")

q(20, "Binomial Theorem",
  p(r"If the \(1011^{\text{th}}\) term from the end in the binominal expansion of \(\left(\frac{4x}{5} - \frac{5}{2x}\right)^{2022}\) is 1024 times \(1011^{\text{th}}\) term from the beginning, then \(|x|\) is equal to"),
  opts("10", "8", "15", "12"),
  ["A", "B", "C", "D"],
  p(r"\(\left(\frac{4x}{5} - \frac{5}{2x}\right)^{2022}\)",
    r"\(T_{1011}\) from end \(= 1024\ T_{1011}^{\text{th}}\) term from beginning",
    r"\({}^{2022}C_{1010}\left(\frac{-5}{2x}\right)^{1012}\left(\frac{4x}{5}\right)^{1010} = 1024 \times {}^{2022}C_{1010}\left(\frac{4x}{5}\right)^{1012}\left(\frac{-5}{2x}\right)^{1010}\)",
    r"\(\left(\frac{5}{2x}\right)^2 = \left(\frac{4x}{5}\right)^2 \times 1024 \Rightarrow x^4 = \frac{25 \times 25}{4 \times 16 \times 1024} \Rightarrow |x| = \frac{5}{2^4} = \frac{5}{16}\)"),
  status="BONUS",
  key="Bonus on review (NTA key: option 1, Resonance: Bonus)",
  note="The 1011th term from the end is T1013, and T1013 = 1024 T1011 gives (625/64)/x^4 = 1024, so |x| = 5/16, which is not an option. NTA's 10 comes from the reverse condition (term from the beginning = 1024 times term from the end), which is not what the question says.")

q(21, "Conic Sections",
  p(r"Let the tangent to the parabola \(y^2 = 12x\) at the point \((3, a)\) be perpendicular to the line \(2x + 2y = 3\). Then the square of distance of the point \((6, -4)\) from the normal to the hyperbola \(\alpha^2x^2 - 9y^2 = 9\alpha^2\) at its point \((\alpha - 1, \alpha + 2)\) is equal to ________."),
  [],
  {"value": 116, "tolerance": 0},
  p(r"\((3, a)\) lies on \(y^2 = 12x\)",
    r"\(a = \pm 6\)",
    r"Now Tang \(y \cdot a = 6(x + 3)\)",
    r"Slope \(= \frac{6}{a} = 1\)",
    r"\(a = 6\)",
    r"Hyperbola \(36x^2 - 9y^2 = 324\)",
    r"\(\frac{x^2}{9} - \frac{y^2}{36} = 1\)",
    r"Normal [5, 8] is \(\frac{9x}{5} + \frac{36y}{8} = 9 + 36\)",
    r"\(\frac{x}{5} + \frac{4y}{8} = 5\)",
    r"\(2x + 5y = 50\)",
    r"dis \(= \left|\frac{12 - 20 - 50}{\sqrt{29}}\right| = 2\sqrt{29}\)"))

at(11)

q(22, "Complex Numbers and Quadratic Equations",
  p(r"The number of points, where the curve \(f(x) = e^{8x} - e^{6x} - 3e^{4x} - e^{2x} + 1,\ x \in R\) cuts x - axis, is equal to ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(e^{4x} - e^{2x} - 3 - \frac{1}{e^{2x}} + \frac{1}{e^{4x}} = 0\)",
    r"Let \(e^{2x} + \frac{1}{e^{2x}} = t\) then",
    r"\(t^2 + \frac{1}{t^2} - \left(t + \frac{1}{t}\right) = 3\)",
    r"\(\left(t + \frac{1}{t}\right)^2 - 2 - \left(t + \frac{1}{t}\right) = 3\)",
    r"Let \(u = t + \frac{1}{t}\)",
    r"Then \(u^2 - u - 5 = 0\)",
    r"Now, \(u = \frac{1 + \sqrt{21}}{2}\)",
    r"\(t + \frac{1}{t} = \frac{1 + \sqrt{21}}{2}\)",
    r"\(2t^2 - (1 + \sqrt{21})t + 2 = 0\)",
    "Here t = 2 values",
    "So, number of solutions = 2"),
  note="The working says \"Let e^{2x} + 1/e^{2x} = t\" but then uses t^2 + 1/t^2 for e^{4x} + e^{-4x}, so t is e^{2x}; the answer is unaffected.")

q(23, "Sequences and Series",
  p(r"For \(k \in N\), if the sum of the series \(1 + \frac{4}{k} + \frac{8}{k^2} + \frac{13}{k^3} + \frac{19}{k^4} + \ldots\) is 10, then the value of k is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(10 = 1 + \frac{4}{K} + \frac{8}{K^2} + \frac{13}{K^3} + \ldots\ldots\)",
    r"\(9 = \frac{4}{K} + \frac{8}{K^2} + \frac{13}{K^3} + \ldots\ldots\)",
    r"\(\frac{9}{K} = 0 + \frac{4}{K^2} + \frac{8}{K^3} + \ldots\ldots\)",
    r"\(9\left(\frac{K - 1}{K}\right) = \frac{4}{K} + \frac{4}{K^2} + \frac{5}{K^3} + \ldots\ldots\)",
    r"\(9 - \frac{10}{K} = \frac{3}{K} + \frac{4}{K^2} + \frac{5}{K^3} + \ldots\ldots\)",
    r"\(\frac{9}{K} - \frac{10}{K^2} = 0 + \frac{3}{K^2} + \frac{4}{K^3} + \ldots\ldots\)",
    r"\(9 - \frac{19}{K} + \frac{10}{K^2} = \frac{3}{K} + \left(\frac{1}{K^2} + \frac{1}{K^3} + \ldots\ldots\infty\right)\)",
    r"\(9 - \frac{22}{K} + \frac{10}{K^2} = \frac{1}{K(K - 1)}\)",
    r"\((K - 1)(9K^2 - 22k + 10) = k\)",
    r"\(9K^3 - 31K^2 + 31K - 10 = 0\)",
    r"\((K - 2)(9K^2 - 13k + 5) = 0\)",
    r"\(K = 2\)"))

at(12)

q(24, "Application of Integrals",
  p(r"If A is the area in the first quadrant enclosed by the curve C: \(2x^2 - y + 1 = 0\), the tangent to C at the point \((1, 3)\) and the line \(x + y = 1\), then the value of 60A is ________."),
  [],
  {"value": 16, "tolerance": 0},
  p(img(24, 12, (230, 780, 580, 1035), "The parabola through (0, 1) and (1, 3), the tangent to it at (1, 3) and the line x + y = 1 meeting at the point (2/5, 3/5); the small region between the parabola, the tangent and the line near the y-axis is shaded"),
    r"Tangent at \((1, 3) = 2x \cdot 1 - \frac{y + 3}{2} + 1 = 0\)",
    r"\(4x - y - 3 + 2 = 0\)",
    r"\(4x - y = 1\)",
    r"Line \(x + y = 1\)",
    r"Solving \(x = \frac{2}{5}\)",
    r"Area. \(\frac{2}{5},\ y = \frac{3}{5}\)",
    r"\(= \int_0^{2/5}(2x^2 + 1 - (1 - x))dx + \int_{2/5}^1(2x^2 + 1 - (4x - 1))dx\)",
    r"\(= \left(\frac{2x^3}{3} + \frac{x^2}{2}\right)_0^{2/5} + \left(\frac{2x^3}{3} - 2x^2 + 2x\right)_{2/5}^1\)",
    r"\(= \frac{16}{125 \times 3} + \frac{4}{50} + \frac{2}{3} - \frac{16}{125 \times 3} + \frac{2 \times 4}{25} - \frac{4}{5}\)",
    r"\(= \frac{24 + 200 + 96 - 240}{300} = \frac{80}{300}\)",
    r"\(60A = 16\)"))

at(13)

q(25, "Relations and Functions",
  p(r"Let \(A = \lbrace 1, 2, 3, 4, 5 \rbrace\) and \(B = \lbrace 1, 2, 3, 4, 5, 6 \rbrace\). Then the number of functions \(f : A \to B\) satisfying \(f(1) + f(2) = f(4) - 1\) is equal to ________."),
  [],
  {"value": 360, "tolerance": 0},
  p(r"\(f(1) + f(2) + 1 = f(4) \le 6\)",
    r"\(f(1) + f(2) \le 5\)",
    r"Case I: \(f(1) = 1 \Rightarrow f(2) = 1, 2, 3, 4\) (4 ways), \(f(3) = (6\) ways), \(f(5) = (6\) ways)",
    r"Case II: \(f(1) = 2 \Rightarrow f(2) = 1, 2, 3\) (3 ways), \(f(3) = (6\) ways), \(f(5) = (6\) ways)",
    r"Case III: \(f(1) = 3 \Rightarrow f(2) = 1, 2\) (2 ways), \(f(3) = (6\) ways), \(f(5) = (6\) ways)",
    r"Case IV: \(f(1) = 4 \Rightarrow f(2) = 1\) (1 ways), \(f(3) = (6\) ways), \(f(5) = (6\) ways)",
    r"Total functions \(= 10 \times 6 \times 6 = 360\)"))

q(26, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S = \left\lbrace z \in C - \lbrace i, 2i \rbrace : \frac{z^2 + 8iz - 15}{z^2 - 3iz - 2} \in R\right\rbrace\). If \(\alpha - \frac{13}{11}i \in S,\ \alpha \in R - \lbrace 0 \rbrace\), then \(242\alpha^2\) is equal to ________."),
  [],
  {"value": 1680, "tolerance": 0},
  p(r"\(\frac{z^2 + 8iz - 15}{z^2 - 3iz - 2} = \frac{\bar{z}^2 - 8i\bar{z} - 15}{\bar{z}^2 + 3i\bar{z} - 2}\)",
    r"\(z^2\bar{z}^2 + 3\bar{z}z^2 i - 2z^2 + 8iz\bar{z}^2 - 24z\bar{z} - 16iz - 15\bar{z}^2 - 45i\bar{z} + 30\)",
    r"\(= z^2\bar{z}^2 - 8i\bar{z}z^2 - 15z^2 - 3iz\bar{z}^2 - 24z\bar{z} + 45iz - 2\bar{z}^2 + 16i\bar{z} + 30\)",
    r"\(11i\bar{z}z^2 + 13z^2 + 11iz\bar{z}^2 - 61iz - 13\bar{z}^2 - 61i\bar{z} = 0\)",
    r"\(11i(z^2\bar{z} + \bar{z}^2 z) + 13(z - \bar{z}) - 61i = 0\)",
    r"\(z + \bar{z} \ne 0\) So \(11i(z\bar{z}) + 13(z - \bar{z}) - 61i = 0\)",
    r"\(11i(x^2 + y^2) + 13(2iy) - 61i = 0\)",
    r"\(11x^2 + 11y^2 + 26y - 61 = 0\)",
    r"\(y = \frac{-13}{11}\) then \(11x^2 + \frac{169}{11} - \frac{338}{11} - 61 = 0\)",
    r"\(\Rightarrow \alpha^2 = \frac{840}{121}\)"),
  note="The printed working drops the factor (z + conj z) and the squares at some steps (for example 13(z - conj z) stands for 13(z^2 - conj z^2)) and prints \"z + conj z \\pm 0\" for \\ne 0; the answer 1680 is unaffected.")

at(14)

q(27, "Three Dimensional Geometry",
  p(r"Let the line \(l : x = \frac{1 - y}{-2} = \frac{z - 3}{\lambda},\ \lambda \in R\) meet the plane \(P : x + 2y + 3z = 4\) at the point \((\alpha, \beta, \gamma)\). If the angle between the line l and the plane P is \(\cos^{-1}\left(\sqrt{\frac{5}{14}}\right)\), then \(\alpha + 2\beta + 6\gamma\) is equal to ________."),
  [],
  {"value": 11, "tolerance": 0},
  p(r"Angle \(= \cos^{-1}\left(\sqrt{\frac{5}{14}}\right) = \sin^{-1}\frac{3}{\sqrt{14}}\)",
    r"Now, \(\frac{3}{\sqrt{14}} = \pm\left(\frac{1 + (2)(2) + 3(\lambda)}{\sqrt{14}\sqrt{\lambda^2 + 4 + 1}}\right)\)",
    r"\(9(\lambda^2 + 5) = (3\lambda + 5)^2\)",
    r"\(\lambda = \frac{2}{3}\)",
    r"Now let point of intersection be \(\left(k,\ 2k + 1,\ \frac{2}{3}k + 3\right)\)",
    r"\(\Rightarrow k + 4k + 2 + 2k + 9 = 4 \Rightarrow k = -1\)",
    r"Point of intersection \((\alpha, \beta, \gamma)\) is \(\left(-1, -1, \frac{7}{3}\right)\)",
    r"\(\Rightarrow \alpha + 2\beta + 6\gamma = 11\)"))

q(28, "Probability",
  p(r"Let the probability of getting head for a biased coin be \(\frac{1}{4}\). It is tossed repeatedly until a head appears. Let N be the number of tosses required. If the probability that the equation \(64x^2 + 5Nx + 1 = 0\) has no real root is \(\frac{p}{q}\), where p and q are co-prime, then \(q - p\) is equal to ________."),
  [],
  {"value": 27, "tolerance": 0},
  p(r"\(64x^2 + 5nx + 1 = 0\)",
    r"\(D \lt 0\)",
    r"\(25N^2 - 256 \lt 0\)",
    r"\(-\frac{16}{5} \lt N \lt \frac{16}{5}\)",
    r"\(N = 1, 2, 3\)",
    r"\(P = \frac{1}{4} + \frac{3}{4} \cdot \frac{1}{4} + \left(\frac{3}{4}\right)^2\frac{1}{4}\)",
    r"\(= \frac{16 + 12 + 9}{64} = \frac{37}{64}\)",
    r"\(q - p = 27\)"))

at(15)

q(29, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} + 3\hat{k}\) and \(\vec{b} = \hat{i} + \hat{j} - \hat{k}\). If \(\vec{c}\) is a vector such that \(\vec{a} \cdot \vec{c} = 11,\ \vec{b} \cdot (\vec{a} \times \vec{c}) = 27\) and \(\vec{b} \cdot \vec{c} = -\sqrt{3}\,|\vec{b}|\), then \(|\vec{a} \times \vec{c}|^2\) is equal to ________."),
  [],
  {"value": 285, "tolerance": 0},
  p(r"\(\left(\vec{b} \cdot (\vec{a} \times \vec{c})\right)^2 = \left(\vec{a} \cdot (\vec{b} \times \vec{c})\right)^2 = \begin{vmatrix} a^2 & \vec{a} \cdot \vec{b} & \vec{a} \cdot \vec{c} \\ \vec{b} \cdot \vec{a} & b^2 & \vec{b} \cdot \vec{c} \\ \vec{c} \cdot \vec{a} & \vec{c} \cdot \vec{b} & c^2 \end{vmatrix}\)",
    r"\(3^6 = \begin{vmatrix} 14 & 0 & \vec{a} \cdot \vec{c} \\ 0 & 3 & \vec{b} \cdot \vec{c} \\ \vec{a} \cdot \vec{c} & \vec{b} \cdot \vec{c} & c^2 \end{vmatrix} = \begin{vmatrix} 14 & 0 & 11 \\ 0 & 3 & -3 \\ 11 & -3 & c^2 \end{vmatrix} = 3^6\)",
    r"\(14(3c^2 - 9) + 11(-33) = 3^6\)",
    r"\(42c^2 - 126 - 363 = 729\)",
    r"\(c^2 = 29\)",
    r"\((\vec{a} \times \vec{c})^2 = a^2c^2 - (\vec{a} \cdot \vec{c})^2\)",
    r"\(= 14 \times 29 - 11^2\)",
    r"\(= 285\)"))

q(30, "Straight Lines",
  p(r"If the line \(l_1 : 3y - 2x = 3\) is the angular bisector of the lines \(l_2 : x - y + 1 = 0\) and \(l_3 : \alpha x + \beta y + 17 = 0\), then \(\alpha^2 + \beta^2 - \alpha - \beta\) is equal to ________."),
  [],
  {"value": 348, "tolerance": 0},
  p(r"Point of intersection of \(l_1\) &amp; \(l_2\)",
    r"\(= 3(x + 1) - 2x = 3\)",
    r"\(x = 0\)",
    r"and \(y = 1\)",
    r"Now let slope of \(l_3 = m\)",
    r"Then \(\frac{m - \frac{2}{3}}{1 + \frac{2m}{3}} = \pm\left(\frac{\frac{2}{3} - 1}{1 + \frac{2}{3} \times 1}\right)\)",
    r"\(\frac{3m - 2}{3 + 2m} = \pm\frac{1}{5}\)",
    r"\(15m - 10 = \pm(3 + 2m)\)",
    r"\(13m = 13\) or \(17m = 7\)",
    r"\(m = 1,\ m = 7/17\)",
    r"Now equ. \(y - 1 = \frac{7}{17}(x - 0)\)",
    r"\(7x - 17y + 17 = 0\)",
    r"So \(\alpha^2 + \beta^2 - \alpha - \beta = 49 + 289 - 7 + 17\)",
    r"\(= 348\)"))

paper.save()
