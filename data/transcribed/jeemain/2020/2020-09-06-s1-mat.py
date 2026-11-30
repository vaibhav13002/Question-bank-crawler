"""6 Sep 2020 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-06-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Conic Sections",
  p(r"Let \(L_1\) be a tangent to the parabola \(y^2 = 4(x + 1)\) and \(L_2\) be a tangent to the parabola \(y^2 = 8(x + 2)\) such that \(L_1\) and \(L_2\) intersect at right angles. Then \(L_1\) and \(L_2\) meet on the straight line :"),
  opts(r"\(x + 3 = 0\)", r"\(2x + 1 = 0\)", r"\(x + 2y = 0\)", r"\(x + 2 = 0\)"),
  ["A"],
  p(r"Let tangent of \(y^2 = 4(x + 1)\) be",
    r"\(L_1 : t_1y = (x + 1) + t_1^2\) ...........(i)",
    r"and tangent of \(y^2 = 8(x + 2)\) be",
    r"\(L_2 : t_2y = (x + 2) + 2t_2^2\) ...........(ii)",
    r"\(L_1 \perp L_2\)",
    r"\(\frac{1}{t_1} \cdot \frac{1}{t_2} = -1\)",
    r"\(t_1 t_2 = -1\)",
    r"\(t_2 \times \text{(i)} - t_1 \times \text{(ii)} \Rightarrow x + 3 = 0\)."))

q(2, "Sequences and Series",
  p(r"If \(f(x + y) = f(x)\,f(y)\) and \(\displaystyle\sum_{x=1}^{\infty} f(x) = 2\), \(x, y \in N\), where N is the set of all natural numbers, then the value of \(\frac{f(4)}{f(2)}\) is :"),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{9}\)", r"\(\frac{4}{9}\)"),
  ["D"],
  p(r"Let \(f(x) = a^x\)",
    r"\(\displaystyle\sum_{x=1}^{\infty} f(x) = 2\)",
    r"\(\Rightarrow a + a^2 + a^3 + \cdots \infty \text{ terms} = 2\)",
    r"\(\Rightarrow \frac{a}{1 - a} = 2 \Rightarrow a = \frac{2}{3}\)",
    r"\(\Rightarrow f(x) = \left(\frac{2}{3}\right)^x\)",
    r"Now, \(\frac{f(4)}{f(2)} = \frac{\left(\frac{2}{3}\right)^4}{\left(\frac{2}{3}\right)^2} = \frac{4}{9}\)."))

at(4)

q(3, "Statistics",
  p(r"If \(\displaystyle\sum_{i=1}^{n}(x_i - a) = n\) and \(\displaystyle\sum_{i=1}^{n}(x_i - a)^2 = na\), \((n, a > 1)\) then the standard deviation of n observations \(x_1, x_2, \ldots x_n\) is :"),
  opts(r"\(a - 1\)", r"\(\sqrt{n(a - 1)}\)", r"\(n\sqrt{a - 1}\)", r"\(\sqrt{a - 1}\)"),
  ["D"],
  p(r"S.D. \(= \sqrt{\frac{\sum x_i^2}{n} - \left(\frac{\sum x_i}{n}\right)^2}\)",
    r"\(= \sqrt{\frac{\sum(x_i - a)^2}{n} - \left(\frac{\sum(x_i - a)}{n}\right)^2}\)",
    r"\(= \sqrt{\frac{n \cdot a}{n} - \left(\frac{n}{n}\right)^2} = \sqrt{a - 1}\)"))

q(4, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 1}\left(\frac{\displaystyle\int_0^{(x-1)^2} t\cos(t^2)\,dt}{(x - 1)\sin(x - 1)}\right)\)"),
  opts("is equal to 1", "does not exist", r"is equal to \(\frac{1}{2}\)", r"is equal to \(-\frac{1}{2}\)"),
  ["A", "B", "C", "D"],
  p(r"\(\displaystyle\lim_{x \to 1} \frac{2(x - 1) \cdot (x - 1)^2 \cos(x - 1)^4}{(x - 1)\cos(x - 1) + \sin(x - 1)}\)",
    r"\(\displaystyle\lim_{x \to 1} \frac{2(x - 1)^2 \cos(x - 1)^4}{\frac{\sin(x - 1)}{(x - 1)} + \cos(x - 1)} = \frac{0}{1 + 1} = 0\)."),
  status="BONUS",
  key="Resonance (provisional, not the NTA final key; Resonance's answer is Bonus)",
  note="The source marks the answer as Bonus; its own working gives a limit of 0, which matches none of the options. Recorded as BONUS with all four options accepted.")

q(5, "Conic Sections",
  p(r"Which of the following points lies on the locus of the foot of perpendicular drawn upon any tangent to the ellipse, \(\frac{x^2}{4} + \frac{y^2}{2} = 1\) from any of its foci?"),
  opts(r"\((-2, \sqrt{3})\)", r"\((-1, \sqrt{2})\)", r"\((1, 2)\)", r"\((-1, \sqrt{3})\)"),
  ["D"],
  p(r"Foot of perpendicular from focus upon any tangent lies on auxiliary circle \(x^2 + y^2 = 4\)."))

q(6, "Probability",
  p("Out of 11 consecutive natural number if three numbers are selected at random (without repetition), then the probability that they are in A.P. with positive common difference is :"),
  opts(r"\(\frac{10}{99}\)", r"\(\frac{15}{101}\)", r"\(\frac{5}{33}\)", r"\(\frac{5}{101}\)"),
  ["C"],
  p(r"Case-1 : E,O, E,O, E,O, E,O, E,O, E",
    r"\(2b = a + c \to\) even \(\Rightarrow\) Both a and c should be either even or odd.",
    r"\(P = \frac{{}^6C_2 + {}^5C_2}{{}^{11}C_3} = \frac{5}{33}\)",
    r"Case-2 : O, E,O, E,O, E,O, E,O, E,O",
    r"\(P = \frac{{}^5C_2 + {}^6C_2}{{}^{11}C_3} = \frac{5}{33}\)",
    r"Total probability \(= \frac{1}{2} \cdot \frac{5}{33} + \frac{1}{2} \cdot \frac{5}{33} = \frac{5}{33}\)."))

at(5)

q(7, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(A = \{(x, y) : |x| + |y| \le 1,\ 2y^2 \ge |x|\}\) :"),
  opts(r"\(\frac{5}{6}\)", r"\(\frac{7}{6}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{6}\)"),
  ["A"],
  p(img(7, 5, (170, 540, 665, 915), "The square |x| + |y| = 1 with vertices (1, 0), (0, 1), (-1, 0) and (0, -1), crossed by the two branches of the parabola 2y^2 = |x| that open upward and downward from the origin; the region inside the square and outside the parabola branches is shaded in the upper and lower parts; A is the point where the dashed line from C(1/2, 1/2) meets the y-axis, B the top vertex (0, 1), O the origin"),
    r"\(A = \text{ar}(OAC) + \Delta ABC\)",
    r"\(A = 4\left[\displaystyle\int_0^{1/2} 2y^2\,dy + \frac{1}{2} \cdot \frac{1}{2} \cdot \frac{1}{2}\right] = 4\left[\left(\frac{2}{3}y^3\right)_0^{1/2} + \frac{1}{8}\right]\)",
    r"\(= \frac{5}{6}\)."))

q(8, "Determinants",
  p(r"Let m and M be respectively the minimum and maximum values of",
    r"\(\begin{vmatrix} \cos^2 x & 1 + \sin^2 x & \sin 2x \\ 1 + \cos^2 x & \sin^2 x & \sin 2x \\ \cos^2 x & \sin^2 x & 1 + \sin 2x \end{vmatrix}\)",
    r"Then the ordered pair (m, M) is equal to :"),
  opts(r"\((-3, 3)\)", r"\((1, 3)\)", r"\((-3, -1)\)", r"\((-4, -1)\)"),
  ["C"],
  p(r"\(C_1 \to C_1 + C_2\)",
    r"\(D = \begin{vmatrix} 2 & - & - \\ 2 & - & - \\ 1 & - & - \end{vmatrix}\)",
    r"\(R_1 \to R_1 - 2R_3\) and \(R_2 \to R_2 - 2R_3\)",
    r"\(D = \begin{vmatrix} 0 & \cos^2 x & -(2 + \sin 2x) \\ 0 & -\sin^2 x & -(2 + \sin 2x) \\ 1 & \sin^2 x & 1 + \sin 2x \end{vmatrix} = -2 - \sin 2x\)",
    r"\(m = -3,\ M = -1\)."))

at(6)

q(9, "Sequences and Series",
  p(r"Let a, b, c, d and p be any non zero distinct real numbers such that \((a^2 + b^2 + c^2)p^2 - 2(ab + bc + cd)p + (b^2 + c^2 + d^2) = 0\). Then :"),
  opts("a, b, c, d are in A.P.", "a, c, p are in G.P.", "a, b, c, d are in G.P.", "a, c, p, are in A.P."),
  ["C"],
  p(r"\((ap - b)^2 + (bp - c)^2 + (cp - d)^2 = 0\)",
    r"\(\Rightarrow ap - b = 0,\ bp - c = 0,\ cp - d = 0\)",
    r"\(\Rightarrow p = \frac{b}{a} = \frac{c}{b} = \frac{d}{c}\)."))

q(10, "Binomial Theorem",
  p(r"If \(\{p\}\) denotes the fractional part of the number p, then \(\left\{\frac{3^{200}}{8}\right\}\), is equal to :"),
  opts(r"\(\frac{1}{8}\)", r"\(\frac{3}{8}\)", r"\(\frac{7}{8}\)", r"\(\frac{5}{8}\)"),
  ["A"],
  p(r"\(3^{200} = 9^{100} = (8 + 1)^{100}\)",
    r"\(= {}^{100}C_0 \cdot 8^{100} + {}^{100}C_1 \cdot 8^{99} + \cdots + {}^{100}C_{99} \cdot 8 + {}^{100}C_{100}\)",
    r"\(\Rightarrow 3^{200} = 8\lambda + 1\)",
    r"\(\Rightarrow \frac{3^{200}}{8} = \lambda + \frac{1}{8}\)",
    r"\(\Rightarrow \left\{\frac{3^{200}}{8}\right\} = \frac{1}{8}\)."))

q(11, "Determinants",
  p(r"The values of \(\lambda\) and \(\mu\) for which the system of linear equations",
    r"\(x + y + z = 2\)",
    r"\(x + 2y + 3z = 5\)",
    r"\(x + 3y + \lambda z = \mu\)",
    r"has infinitely many solutions are respectively :"),
  opts("5 and 8", "4 and 9", "6 and 8", "5 and 7"),
  ["A"],
  p(r"\(D = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & \lambda \end{vmatrix} = 0 \Rightarrow \lambda = 5\)",
    r"\(\Rightarrow D_1 = \begin{vmatrix} 1 & 1 & 2 \\ 1 & 2 & 5 \\ 1 & 3 & \mu \end{vmatrix} = 0 \Rightarrow \mu = 8\)."))

at(7)

q(12, "Complex Numbers and Quadratic Equations",
  p(r"The region represented by \(\{z = x + iy \in C : |z| - \text{Re}(z) \le 1\}\) is also given by the inequality"),
  opts(r"\(y^2 \ge 2(x + 1)\)", r"\(y^2 \le x + \frac{1}{2}\)", r"\(y^2 \le 2\left(x + \frac{1}{2}\right)\)", r"\(y^2 \ge x + 1\)"),
  ["C"],
  p(r"\(\sqrt{x^2 + y^2} - x \le 1\)",
    r"\(\Rightarrow \sqrt{x^2 + y^2} \le x + 1\)",
    r"\(\Rightarrow x^2 + y^2 \le x^2 + 2x + 1\)",
    r"\(\Rightarrow y^2 \le 2x + 1\)."),
  key="Verified on review (printed key: option 3)",
  note="Option (3) was printed as y^2 <= (x + 1/2), the same region as option (2), with the factor 2 before the bracket lost; it is restored to y^2 <= 2(x + 1/2). Squaring sqrt(x^2 + y^2) <= x + 1 gives y^2 <= 2x + 1 = 2(x + 1/2), option (3).")

q(13, "Differential Equations",
  p(r"The general solution of the differential equation \(\sqrt{1 + x^2 + y^2 + x^2y^2} + xy\frac{dy}{dx} = 0\) (where C is a constant of integration)"),
  opts(r"\(\sqrt{1 + y^2} + \sqrt{1 + x^2} = \frac{1}{2}\log_e\left(\frac{\sqrt{1 + x^2} - 1}{\sqrt{1 + x^2} + 1}\right) + C\)",
       r"\(\sqrt{1 + y^2} + \sqrt{1 + x^2} = \frac{1}{2}\log_e\left(\frac{\sqrt{1 + x^2} + 1}{\sqrt{1 + x^2} - 1}\right) + C\)",
       r"\(\sqrt{1 + y^2} - \sqrt{1 + x^2} = \frac{1}{2}\log_e\left(\frac{\sqrt{1 + x^2} - 1}{\sqrt{1 + x^2} + 1}\right) + C\)",
       r"\(\sqrt{1 + y^2} - \sqrt{1 + x^2} = \frac{1}{2}\log_e\left(\frac{\sqrt{1 + x^2} + 1}{\sqrt{1 + x^2} - 1}\right) + C\)"),
  ["B"],
  p(r"\(\displaystyle\int \frac{y}{\sqrt{1 + y^2}}dy = \int -\frac{\sqrt{1 + x^2}}{x}dx\)",
    r"\(\displaystyle\int \frac{2y}{2\sqrt{1 + y^2}}dy = -\int \frac{1 + x^2}{x\sqrt{1 + x^2}}dx\)",
    r"\(\Rightarrow \sqrt{1 + y^2} = -\displaystyle\int \frac{x}{\sqrt{1 + x^2}}dx - \int \frac{x}{x^2\sqrt{1 + x^2}}dx\)",
    r"\(\Rightarrow \sqrt{1 + y^2} = -\sqrt{1 + x^2} - \displaystyle\int \frac{t}{(t^2 - 1)t}dt\)",
    r"\(\Rightarrow \sqrt{1 + y^2} + \sqrt{1 + x^2} = -\displaystyle\int \frac{1}{t^2 - 1}dt\)",
    r"\(= \frac{1}{2(1)}\ln\left(\frac{t + 1}{t - 1}\right) + C\)",
    r"\(\Rightarrow \sqrt{1 + y^2} + \sqrt{1 + x^2} = \frac{1}{2}\ln\left[\frac{\sqrt{1 + x^2} + 1}{\sqrt{1 + x^2} - 1}\right] + C\)."),
  key="Verified on review (printed key: option 2)",
  note="Option (2) was printed with sqrt(1 + x^2) + 1 in both numerator and denominator of the log; the denominator is restored to sqrt(1 + x^2) - 1, as the solution ends. Separating variables, sqrt(1 + y^2) = -sqrt(1 + x^2) + (1/2) ln[(t + 1)/(t - 1)] + C with t = sqrt(1 + x^2), which is option (2).")

at(8)

q(14, "Application of Derivatives",
  p(r"The position of moving car at time t is given by \(f(t) = at^2 + bt + c\), \(t > 0\), where a, b and c are real numbers greater than 1. Then the average speed of the car over the time interval \([t_1, t_2]\) is attained at the point :"),
  opts(r"\((t_1 + t_2)/2\)", r"\((t_2 - t_1)/2\)", r"\(2a(t_1 + t_2) + b\)", r"\(a(t_2 - t_1) + b\)"),
  ["A"],
  p(r"\(f'(t) = V_{avg} = \frac{f(t_2) - f(t_1)}{t_2 - t_1} = \frac{a(t_2^2 - t_1^2) + b(t_2 - t_1)}{t_2 - t_1}\)",
    r"\(\Rightarrow a(t_1 + t_2) + b = 2at + b\)",
    r"\(t = \frac{t_1 + t_2}{2}\)."))

q(15, "Sets",
  p(r"The negation of the Boolean expression \(p \vee (\sim p \wedge q)\) is equivalent to :"),
  opts(r"\(p \wedge \sim q\)", r"\(\sim p \vee q\)", r"\(\sim p \wedge \sim q\)", r"\(\sim p \vee \sim q\)"),
  ["C"],
  p(r"Given statement is \(p \vee (q \wedge \sim p)\)",
    r"\(\therefore\) Negation is \(\sim(p \vee (q \wedge \sim p))\)",
    r"\(= (\sim p \wedge \sim q) \vee (\sim p \wedge p)\)",
    r"\(= (\sim p \wedge \sim q) \vee c\)",
    r"\(= \sim p \wedge \sim q\)"))

q(16, "Permutations and Combinations",
  p("Two families with three members each and one family with four members are to be seated in a row. In how many ways can they be seated so that the same family members are not separated ?"),
  opts(r"\(2!\,3!\,4!\)", r"\(3!\,(4!)^3\)", r"\((3!)^2 \cdot (4!)\)", r"\((3!)^3 \cdot (4!)\)"),
  ["D"],
  p(r"\(3! \times 3! \times 3! \times 4! = (3!)^3 \times 4!\)."))

q(17, "Three Dimensional Geometry",
  p(r"The shortest distance between the lines \(\frac{x - 1}{0} = \frac{y + 1}{-1} = \frac{z}{1}\) and \(x + y + z + 1 = 0,\ 2x - y + z + 3 = 0\) is"),
  opts(r"\(\frac{1}{2}\)", "1", r"\(\frac{1}{\sqrt{3}}\)", r"\(\frac{1}{\sqrt{2}}\)"),
  ["C"],
  p(r"Plane through line of intersection is \(x + y + z + 1 + \lambda(2x - y + z + 3) = 0\)",
    "It should be parallel to given line",
    r"\(\Rightarrow 0(1 + 2\lambda) - 1(1 - \lambda) + 1(1 + \lambda) = 0\)",
    r"\(\Rightarrow \lambda = 0\)",
    r"Plane \(\to x + y + z + 1 = 0\)",
    r"S.D. = Perpendicular distance of \((1, -1, 0)\) from this plane",
    r"\(= \frac{|1 - 1 + 0 + 1|}{\sqrt{1^2 + 1^2 + 1^2}} = \frac{1}{\sqrt{3}}\)."))

q(18, "Straight Lines",
  p(r"A ray of light coming from the point \((2, 2\sqrt{3})\) is incident at an angle \(30^\circ\) on the line \(x = 1\) at the point A. The ray gets reflected on the line \(x = 1\) and meets x-axis at the point B. Then, the line AB passes through the point :"),
  opts(r"\(\left(4, -\frac{\sqrt{3}}{2}\right)\)", r"\((3, -\sqrt{3})\)", r"\((4, -\sqrt{3})\)", r"\(\left(3, -\frac{1}{\sqrt{3}}\right)\)"),
  ["B"],
  p(img(18, 9, (170, 170, 665, 578), "The point P(2, 2 root 3) at the upper right and its mirror image P'(0, 2 root 3) on the y-axis at the upper left, joined by a dashed horizontal line; the vertical line x = 1 meets the incident ray PA at A with a 30 degree angle at A; the reflected ray from A goes down to the right and meets the x-axis at B, with angles of 60 degrees and 120 degrees marked at B; O is the origin"),
    r"Equation of \(P'B \to y - 2\sqrt{3} = \tan 120^\circ \cdot (x - 0)\)",
    r"\(\Rightarrow \sqrt{3}x + y = 2\sqrt{3}\)"))

at(9)

q(19, "Integrals",
  p(r"If \(I_1 = \displaystyle\int_0^1 (1 - x^{50})^{100}dx\) and \(I_2 = \displaystyle\int_0^1 (1 - x^{50})^{101}dx\), \(I_2 = \alpha I_1\) then \(\alpha\) equals to :"),
  opts(r"\(\frac{5049}{5050}\)", r"\(\frac{5051}{5050}\)", r"\(\frac{5050}{5051}\)", r"\(\frac{5050}{5049}\)"),
  ["C"],
  p(r"\(\alpha = \frac{\displaystyle\int_0^1 (1 - x^{50})^{100}dx}{\displaystyle\int_0^1 (1 - x^{50})^{101}dx} = \frac{I_2}{I_1}\)",
    r"\(I_2 = \displaystyle\int_0^1 (1 - x^{50})(1 - x^{50})^{100}dx\)",
    r"\(I_2 = I_1 - \displaystyle\int_0^1 x \cdot x^{49}(1 - x^{50})^{100}dx\)",
    r"\(I_2 = I_1 - \left[\frac{-x(1 - x^{50})^{101}}{5050}\right]_0^1 - \displaystyle\int_0^1 \frac{(1 - x^{50})^{101}}{5050}dx\)",
    r"\(I_2 = I_1 - \frac{I_2}{5050}\)",
    r"\(\Rightarrow \alpha = \frac{I_2}{I_1} = \frac{5050}{5051}\)."))

at(10)

q(20, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) and \(\beta\) be two roots of the equation \(x^2 - 64x + 256 = 0\). Then the value of \(\left(\frac{\alpha^3}{\beta^5}\right)^{\frac{1}{8}} + \left(\frac{\beta^3}{\alpha^5}\right)^{\frac{1}{8}}\) is :"),
  opts("2", "4", "3", "1"),
  ["A"],
  p(r"\(\alpha + \beta = 64,\ \alpha\beta = 256\)",
    r"Now \(= \left(\frac{\alpha^3}{\beta^5}\right)^{\frac{1}{8}} + \left(\frac{\beta^3}{\alpha^5}\right)^{\frac{1}{8}}\)",
    r"\(= \frac{\alpha^{\frac{3}{8} + \frac{5}{8}} + \beta^{\frac{3}{8} + \frac{5}{8}}}{(\alpha\beta)^{5/8}} = \frac{\alpha + \beta}{(\alpha\beta)^{5/8}}\)",
    r"\(= \frac{64}{(256)^{5/8}} = \frac{64}{32} = 2\)"))

q(21, "Vector Algebra",
  p(r"If \(\vec{a}\) and \(\vec{b}\) are unit vectors, then the greatest value of \(\sqrt{3}\,|\vec{a} + \vec{b}| + |\vec{a} - \vec{b}|\) is"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"Let \(\vec{a} \wedge \vec{b} = \alpha\)",
    r"\(\sqrt{3}\,|\vec{a} + \vec{b}| + |\vec{a} - \vec{b}| = \sqrt{3}\sqrt{2 + 2\cos\alpha} + \sqrt{2 - 2\cos\alpha}\)",
    r"\(= \sqrt{3}\sqrt{2 \times 2\cos^2\frac{\alpha}{2}} + \sqrt{2 \times 2\sin^2\frac{\alpha}{2}}\)",
    r"\(= 2\left(\sqrt{3}\cos\frac{\alpha}{2} + \sin\frac{\alpha}{2}\right)\)",
    r"Maximum value \(= 2(2) = 4\)."))

at(11)

q(22, "Application of Derivatives",
  p(r"Let AD and BC be two vertical poles at A and B respectively on a horizontal ground. If AD = 8 m, BC = 11 m and AB = 10 m; then the distance (in meters) of a point M on AB from the point A such that \(MD^2 + MC^2\) is minimum is ____."),
  [],
  {"value": 5, "tolerance": 0},
  p(img(22, 11, (200, 240, 570, 500), "Two vertical poles AD of height 8 at the left and BC of height 11 at the right stand on the horizontal ground AB; M is a point on AB with AM = x and MB = 10 - x; segments MD and MC are drawn, and DC joins the tops of the poles"),
    r"\(MD^2 + MC^2 = 64 + x^2 + 121 + (10 - x)^2\)",
    r"\(\Rightarrow D = 285 - 20x + 2x^2\)",
    r"\(\frac{dD}{dx} = 0 \Rightarrow x = 5\)."))

q(23, "Trigonometric Functions",
  p("The angle of elevation of the top of a hill from a point on the horizontal plane passing through the foot of the hill is found to be 45°. After walking a distance of 80 meters towards the top, up a slope inclined at angle of 30° to the horizontal plane the angle of elevation of the top of the hill becomes 75°. Then the height of the hill (in meters) is ____."),
  [],
  {"value": 80, "tolerance": 0},
  p(img(23, 11, (225, 795, 640, 1155), "Right triangle ACD with the hill DC vertical at the right and the ground AC horizontal; from A a slope AE of length 80 rises at 30 degrees to the ground and the line AD to the top D makes 45 degrees with the ground; B is the foot of the perpendicular from E to the ground with AB = x and BC = z; F is on DC level with E, so EF is horizontal, FC = y, DF = h - y, and the angle of elevation of D from E is 75 degrees"),
    r"\(x = 80\cos 30^\circ = 40\sqrt{3}\)",
    r"\(y = 80\sin 30^\circ = 40\)",
    r"\(\tan 45^\circ = 1\)",
    r"\(\Rightarrow x + z = h\)",
    r"\(\Rightarrow 40\sqrt{3} + z = h\) ...........(i)",
    r"\(\tan 75^\circ = \frac{h - y}{z}\)",
    r"\(\Rightarrow 2 + \sqrt{3} = \frac{h - 40}{z}\)",
    r"\(\Rightarrow z = \frac{h - 40}{2 + \sqrt{3}}\)",
    r"\(\Rightarrow h - 40\sqrt{3} = \frac{h - 40}{2 + \sqrt{3}}\)",
    r"\((1 + \sqrt{3})h = 80(1 + \sqrt{3})\)",
    r"\(h = 80\)."))

at(12)

q(24, "Sets",
  p(r"Set A has m elements and Set B has n elements. If the total number of subsets of A is 112 more than the total number of subsets of B, then the value of m-n is _____."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(2^m = 2^n + 112\)",
    r"\(2^m - 2^n = 112\)",
    r"\(\Rightarrow 2^n \cdot (2^{m-n} - 1) = 2^4 \cdot (2^3 - 1)\)",
    r"\(\Rightarrow n = 4,\ m = 7\).",
    r"\(\therefore m - n = 3\)"),
  key="Verified on review (printed key: 28)",
  note="2^n (2^(m-n) - 1) = 112 = 2^4 x 7 forces n = 4 and m - n = 3 (m = 7). The printed 28 is mn, not m - n; the answer is 3 and a final line m - n = 3 is added to the solution.")

q(25, "Continuity and Differentiability",
  p(r"Let \(f : R \to R\) be defined as",
    r"\(f(x) = \begin{cases} x^5\sin\left(\frac{1}{x}\right) + 5x^2, & x \lt 0 \\ 0, & x = 0 \\ x^5\cos\left(\frac{1}{x}\right) + \lambda x^2, & x \gt 0 \end{cases}\)",
    r"The value of \(\lambda\) for which \(f''(0)\) exists, is _____."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(f'(x) = \begin{cases} 5x^4\sin(1/x) - x^3\cos(1/x) + 10x, & x \lt 0 \\ 0, & x = 0 \\ 5x^4\cos(1/x) + x^3\sin(1/x) + 2\lambda x, & x \gt 0 \end{cases}\)",
    r"\(f''(x) = \begin{cases} 20x^3\sin(1/x) - 5x^2\cos(1/x) - 3x^2\cos(1/x) - x\sin(1/x) + 10, & x \lt 0 \\ 0, & x = 0 \\ 20x^3\cos(1/x) + 5x^2\sin(1/x) + 3x^2\sin(1/x) - x\cos(1/x) + 2\lambda, & x \gt 0 \end{cases}\)",
    r"\(f''(0^+) = f''(0^-)\)",
    r"\(\Rightarrow 2\lambda = 10 \Rightarrow \lambda = 5\)."))

paper.save()
