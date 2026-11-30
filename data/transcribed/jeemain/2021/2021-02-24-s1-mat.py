"""24 Feb 2021 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-24-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Three Dimensional Geometry",
  p(r"The distance of the point \((1, 1, 9)\) from the point of intersection of the line \(\frac{x - 3}{1} = \frac{y - 4}{2} = \frac{z - 5}{2}\) and the plane \(x + y + z = 17\) is :"),
  opts("38", r"\(\sqrt{38}\)", r"\(2\sqrt{19}\)", r"\(19\sqrt{2}\)"),
  ["B"],
  p(r"Let point on the line be \((\lambda + 3,\ 2\lambda + 4,\ 2\lambda + 5)\) which lies on plane \(x + y + z = 17 \Rightarrow 5\lambda + 12 = 17 \Rightarrow \lambda = 1\)",
    r"so, point of intersection of given line and plane is \((4, 6, 7)\)",
    r"now distance between \((4, 6, 7)\) and \((1, 1, 9)\) \(= \sqrt{9 + 25 + 4} = \sqrt{38}\)"))

q(2, "Integrals",
  p(r"If \(\int \frac{\cos x - \sin x}{\sqrt{8 - \sin 2x}}\,dx = a\sin^{-1}\left(\frac{\sin x + \cos x}{b}\right) + C\), where \(C\) is a constant of integration, then the ordered pair \((a, b)\) is equal to :"),
  opts(r"\((1, 3)\)", r"\((3, 1)\)", r"\((-1, 3)\)", r"\((1, -3)\)"),
  ["A"],
  p(r"\(\sin 2x = (\sin x + \cos x)^2 - 1\)",
    r"let \(\sin x + \cos x = t\)",
    r"\(\int \frac{dt}{\sqrt{9 - t^2}} = \sin^{-1}\frac{t}{3} + C = \sin^{-1}\left(\frac{\sin x + \cos x}{3}\right) + C \Rightarrow a = 1,\ b = 3\)"))

q(3, "Conic Sections",
  p(r"The Locus of the mid point of the line segment joining the focus of the parabola \(y^2 = 4ax\) to a moving point of the parabola, is another parabola whose directrix is :"),
  opts(r"\(x = \frac{a}{2}\)", r"\(x = 0\)", r"\(x = -\frac{a}{2}\)", r"\(x = a\)"),
  ["B"],
  p(img(3, 2, (170, 1105, 470, 1360), "parabola y squared equals 4ax opening to the right with vertex at the origin, focus S(a, 0) on the x-axis, and a point A(at squared, 2at) on the upper branch joined to the focus by a segment whose mid point is marked"),
    r"\((h, k) = \left(\frac{a + at^2}{2},\ at\right)\)",
    r"\(\Rightarrow 2h = a(1 + t^2),\ k = at\)",
    r"\(\Rightarrow 2h = a\left(1 + \frac{k^2}{a^2}\right)\)",
    r"locus of \(P(h, k)\) is \(y^2 = 2a\left(x - \frac{a}{2}\right)\)",
    r"Directrix \(\Rightarrow x = -\frac{a}{2} + \frac{a}{2} = 0\)"))

at(3)

q(4, "Relations and Functions",
  p(r"Let \(f : \mathbf{R} \to \mathbf{R}\) be defined as \(f(x) = 2x - 1\) and \(g : \mathbf{R} - \{1\} \to \mathbf{R}\) be defined as \(g(x) = \frac{x - \frac{1}{2}}{x - 1}\) then the composition function \(f(g(x))\) is :"),
  opts("both one-one and onto", "neither one-one nor onto", "onto but not one- one", "one one but not onto"),
  ["D"],
  p(r"\(fog(x) = 2g(x) - 1 = \frac{2\left(x - \frac{1}{2}\right)}{x - 1} - 1 = \frac{x}{x - 1}\)",
    r"\(y = fog(x) = \frac{x}{x - 1}\ (\mathbf{R} - \{1\} \to \mathbf{R})\)",
    r"\(\frac{dy}{dx} = \frac{(x - 1)(1) - x(1)}{(x - 1)^2} = \frac{-1}{(x - 1)^2} \lt 0\)",
    "Graph of fog (x)",
    img(4, 3, (315, 1000, 640, 1240), "graph of y = x/(x-1): a hyperbola with vertical asymptote x = 1 and horizontal asymptote y = 1; one branch lies below y = 1 for x greater than 1 and the other lies in the lower left passing through the origin (0, 0)"),
    r"Range \(= \mathbf{R} - \{1\}\)",
    "one-one but not onto"))

at(4)

q(5, "Application of Integrals",
  p(r"The area (in sq. units) of the part of the circle \(x^2 + y^2 = 36\), which is outside the parabola \(y^2 = 9x\), is :"),
  opts(r"\(12\pi + 3\sqrt{3}\)", r"\(24\pi - 3\sqrt{3}\)", r"\(12\pi - 3\sqrt{3}\)", r"\(24\pi + 3\sqrt{3}\)"),
  ["B"],
  p(img(5, 4, (165, 305, 460, 570), "circle x squared plus y squared equals 36 centred at the origin and the parabola y squared equals 9x opening to the right, meeting at the point (3, 3 root 3); the part of the circle outside the parabola is shaded, with y1 the circle and y2 the parabola"),
    r"\(x^2 + 9x - 36 = 0\)",
    r"\((x + 12)(x - 3) = 0\)",
    "required area",
    r"\(= \frac{\pi(6)^2}{2} + 2\int_0^3 (y_1 - y_2)\,dx\)",
    r"\(= 18\pi + 2\int_0^3 \left(\sqrt{36 - x^2} - \sqrt{9x}\right)dx\)",
    r"\(= 18\pi + 2\left[\frac{x}{2}\sqrt{36 - x^2} + \frac{36}{2}\sin^{-1}\frac{x}{6}\right]_0^3 - 6\left[\frac{x^{3/2}}{\frac{3}{2}}\right]_0^3\)",
    r"\(= 18\pi + 2\left[\frac{3}{2} \times 3\sqrt{3} + 18\frac{\pi}{6}\right] - 4 \cdot 3\sqrt{3} = 24\pi - 3\sqrt{3}\)"))

q(6, "Straight Lines",
  p(r"A man is walking on a straight line. The arithmetic mean of the reciprocals of intercepts of this line on the coordinate axes is \(\frac{1}{4}\). Three stones A, B and C are placed at the points \((1, 1),\ (2, 2)\) and \((4, 4)\) respectively. Then which of these stones is / are on the path of the man?"),
  opts("A only", "All the three", "B only", "C only"),
  ["C"],
  p(r"x intercept \(= -\frac{c}{m}\), y intercept \(= c\)",
    r"A.M. \(\frac{\frac{-m}{c} + \frac{1}{c}}{2} = \frac{1}{4}\)",
    r"\(2(1 - m) = c\)",
    r"\(\Rightarrow y = mx + 2(1 - m)\)",
    r"\(y - 2 = m(x - 2)\) always Passes through \((2, 2)\)"))

at(5)

q(7, "Binomial Theorem",
  p(r"The value of \(-{}^{15}C_1 + 2 \cdot {}^{15}C_2 - 3 \cdot {}^{15}C_3 + \ldots\ldots - 15 \cdot {}^{15}C_{15} + {}^{14}C_1 + {}^{14}C_3 + {}^{14}C_5 + \ldots\ldots + {}^{14}C_{11}\) is :"),
  opts(r"\(2^{13} - 13\)", r"\(2^{13} - 14\)", r"\(2^{16} - 1\)", r"\(2^{14}\)"),
  ["B"],
  p(r"\(\sum_{r=1}^{15} (-1)^r r \,{}^{15}C_r + ({}^{14}C_1 + {}^{14}C_3 \ldots\ldots + {}^{14}C_{13}) - {}^{14}C_{13}\)",
    r"\(= 15\sum_{r=1}^{15} (-1)^r\ {}^{14}C_{r-1} + (2^{13} - 14)\)",
    r"\(= 15\left[-{}^{14}C_0 + {}^{14}C_1 - {}^{14}C_2 \ldots\ldots\ldots - {}^{14}C_{14}\right] + (2^{13} - 14)\)",
    r"\(= 15(0) + 2^{13} - 14 = 2^{13} - 14\)"))

q(8, "Application of Derivatives",
  p(r"If the tangent to the curve \(y = x^3\) at the point \(P(t, t^3)\) meets the curve again at \(Q\), then the ordinate of the point which divides \(PQ\) internally in the ratio \(1 : 2\) is :"),
  opts(r"\(-2t^3\)", r"\(2t^3\)", r"\(-t^3\)", "0"),
  ["A"],
  p(r"Let point \(Q\) be \((t_1, t_1^3)\)",
    r"slope \(= \frac{t_1^3 - t^3}{t_1 - t} = 3t^2\)",
    r"\(t_1^2 + t^2 + tt_1 = 3t^2\)",
    r"\(2t^2 - tt_1 - t_1^2 = 0 \Rightarrow (2t + t_1)(t - t_1) = 0\) \((t \ne t_1)\)",
    r"\(\Rightarrow t_1 = -2t\)",
    r"\(\Rightarrow\) point \(Q\ (t_1, t_1^3) = (-2t, -8t^3)\)",
    r"now the point which divides \(PQ\) internally in the ratio \(1 : 2\) is \((0, -2t^3)\)"))

q(9, "Limits and Derivatives",
  p(r"\(\lim_{x \to 0} \frac{\int_0^{x^2} \sin(\sqrt{t})\,dt}{x^3}\) is equal to :"),
  opts("0", r"\(\frac{2}{3}\)", r"\(\frac{1}{15}\)", r"\(\frac{3}{2}\)"),
  ["B"],
  p(r"\(\lim_{x \to 0} \frac{\int_0^{x^2} \sin\sqrt{t}\,dt}{x^3}\)   Use Leibnitz theorem",
    r"\(\lim_{x \to 0} \frac{\sin|x| \cdot 2x}{3x^2}\)",
    r"R.H.L. \(= \lim_{x \to 0^+} \frac{2\sin x}{3x} = \frac{2}{3}\)"))

at(6)

q(10, "Three Dimensional Geometry",
  p(r"The equation of the plane passing through the point \((1, 2, -3)\) and perpendicular to the planes \(3x + y - 2z = 5\) and \(2x - 5y - z = 7\), is :"),
  opts(r"\(3x - 10y - 2z + 11 = 0\)", r"\(6x - 5y - 2z - 2 = 0\)", r"\(11x + y + 17z + 38 = 0\)", r"\(6x - 5y + 2z + 10 = 0\)"),
  ["C"],
  p(r"\(\begin{vmatrix} x - 1 & y - 2 & z + 3 \\ 3 & 1 & -2 \\ 2 & -5 & -1 \end{vmatrix} = 0\)",
    r"\((x - 1)(-11) - (y - 2)(1) + (z + 3)(-17) = 0\)",
    r"\(11x + y + 17z + 38 = 0\)"))

q(11, "Determinants",
  p("The system of liner equations",
    r"\(3x - 2y - kz = 10\)",
    r"\(2x - 4y - 2z = 6\)",
    r"\(x + 2y - z = 5m\)",
    "is inconsistent if :"),
  opts(r"\(k \ne 3,\ m \ne \frac{4}{5}\)", r"\(k = 3,\ m = \frac{4}{5}\)", r"\(k \ne 3,\ m \in \mathbf{R}\)", r"\(k = 3,\ m \ne \frac{4}{5}\)"),
  ["D"],
  p(r"If system of linear equation is inconsistent then \(D = 0\) and all \(D_1, D_2, D_3\) simultaneously not equal to 0",
    r"\(D = \begin{vmatrix} 3 & -2 & -k \\ 2 & -4 & -2 \\ 1 & 2 & -1 \end{vmatrix} = 0\)",
    r"\(3(4 + 4) + 2(-2 + 2) - k(4 + 4) = 0\)",
    r"\(k = 3\)",
    r"\(D_1 = \begin{vmatrix} 10 & -2 & -3 \\ 6 & -4 & -2 \\ 5m & 2 & -1 \end{vmatrix}\)",
    r"\(10(4 + 4) + 2(-6 + 10m) - 3(12 + 20m) = 8(4 - 5m)\)",
    r"\(D_2 = \begin{vmatrix} 3 & 10 & -3 \\ 2 & 6 & -2 \\ 1 & 5m & -1 \end{vmatrix} = 3(-6 + 10m) - 10(-2 + 2) - 3(10m - 6) = 0\)",
    r"\(D_3 = \begin{vmatrix} 3 & -2 & 10 \\ 2 & -4 & 6 \\ 1 & 2 & 5m \end{vmatrix} = 3(-20m - 12) + 2(10m - 6) + 10(4 + 4) \Rightarrow 8(4 - 5m)\)",
    "for inconsistent",
    r"\(8(5m - 4) \ne 0\)",
    r"\(m \ne \frac{4}{5}\)"))

at(7)

q(12, "Probability",
  p(r"An ordinary dice is rolled for a certain number of times. If the probability of getting an odd number 2 times is equal to the probability of getting an even number 3 times, then the probability of getting an odd number for odd number of times is :"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{32}\)", r"\(\frac{3}{16}\)", r"\(\frac{5}{16}\)"),
  ["A"],
  p(r"\({}^nC_2\left(\frac{1}{2}\right)^n = {}^nC_3\left(\frac{1}{2}\right)^n \Rightarrow n = 5\)",
    r"\({}^5C_1\left(\frac{1}{2}\right)^5 + {}^5C_3\left(\frac{1}{2}\right)^5 + {}^5C_5\left(\frac{1}{2}\right)^5 = \left(\frac{1}{2}\right)^5(5 + 10 + 1) = \frac{1}{2}\)"))

q(13, "Trigonometric Functions",
  p(r"Two vertical poles are 150 m apart and the height of one is three times that of the other. If from the middle point of the line joining their feet, an observer finds the angles of elevation of their tops to be complementary, then the height of the shorter pole (in meters) is :"),
  opts("30", r"\(20\sqrt{3}\)", "25", r"\(25\sqrt{3}\)"),
  ["D"],
  p(img(13, 7, (165, 1195, 420, 1385), "two vertical poles AB of height 3x and CD of height x standing on a horizontal line AC, with the observer at the mid point P of AC so that AP = PC = 75; the angle of elevation of B at P is pi/2 minus theta and of D at P is theta"),
    r"\(\tan\theta = \frac{x}{75}\)",
    r"\(\tan\left(\frac{\pi}{2} - \theta\right) = \frac{3x}{75}\)",
    r"\(\therefore\ 1 = \frac{x}{75} \times \frac{3x}{75} \Rightarrow x^2 = 75 \times 25 \Rightarrow x = 25\sqrt{3}\)"))

at(8)

q(14, "Application of Derivatives",
  p(r"The function \(f(x) = \frac{4x^3 - 3x^2}{6} - 2\sin x + (2x - 1)\cos x\) :"),
  opts(r"increases in \(\left(-\infty, \frac{1}{2}\right]\)", r"increases in \(\left[\frac{1}{2}, \infty\right)\)",
       r"decreases in \(\left[\frac{1}{2}, \infty\right)\)", r"decreases in \(\left(-\infty, \frac{1}{2}\right]\)"),
  ["B"],
  p(r"\(f'(x) = 2x^2 - x - 2\cos x - (2x - 1)\sin x + 2\cos x\)",
    r"\(= (2x - 1)(x - \sin x) \gt 0 \Rightarrow x \gt \frac{1}{2}\) increasing"))

q(15, "Sets",
  p("The statement among the following that is a tautology is :"),
  opts(r"\(B \to [A \wedge (A \to B)]\)", r"\([A \wedge (A \to B)] \to B\)", r"\(A \vee (A \wedge B)\)", r"\(A \wedge (A \vee B)\)"),
  ["B"],
  p(r"<table><tr><th>\(a\)</th><th>\(b\)</th><th>\(a \to b\)</th><th>\(a \wedge (a \to b)\)</th><th>\(b \to [a \wedge (a \to b)]\)</th><th>\([a \wedge (a \to b)] \to b\)</th></tr>"
    "<tr><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td><td>T</td></tr>"
    "<tr><td>T</td><td>F</td><td>F</td><td>F</td><td>T</td><td>T</td></tr>"
    "<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td></tr>"
    "<tr><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td></tr></table>"))

q(16, "Continuity and Differentiability",
  p(r"If \(f : \mathbf{R} \to \mathbf{R}\) is a function defined by \(f(x) = [x - 1]\cos\left(\frac{2x - 1}{2}\right)\pi\), where \([\,\cdot\,]\) denotes the greatest integer function, then \(f\) is :"),
  opts(r"continuous only at \(x = 1\)", r"continuous for every real \(x\)", r"discontinuous at all integral values of \(x\) except at \(x = 1\)", r"discontinuous only at \(x = 1\)"),
  ["B"],
  p(r"\(f(x) = [x - 1]\sin(x\pi)\)",
    r"\(\lim_{x \to 1} f(x) = 0 = f(1)\)",
    r"\(\therefore f(x)\) is continuous at every integer.",
    r"Hence \(f(x)\) is continuous for every real value of \(x\)"))

at(9)

q(17, "Permutations and Combinations",
  p("A scientific committee is to be formed from 6 Indians and 8 foreigners, which includes at least 2 Indians and double the number of foreigners as Indians. Then the number of ways, the committee can be formed, is :"),
  opts("1625", "1050", "560", "575"),
  ["A"],
  p(r"<table><tr><th>Indian</th><th>foreigners</th><th></th></tr>"
    r"<tr><td>2</td><td>4</td><td>\(= {}^6C_2 \times {}^8C_4 = 15 \times 70\)</td></tr>"
    r"<tr><td>3</td><td>6</td><td>\(= {}^6C_3 \times {}^8C_6 = 20 \times 28\)</td></tr>"
    r"<tr><td>4</td><td>8</td><td>\(= {}^6C_4 \times {}^8C_8 = 15\)</td></tr></table>",
    r"\(1050 + 560 + 15 = 1625\)"))

q(18, "Differential Equations",
  p(r"The population \(P = P(t)\) at time 't' of a certain species follows the differential equation \(\frac{dp}{dt} = 0.5P - 450\). If \(P(0) = 850\), then the time at which the population becomes zero is :"),
  opts(r"\(\log_e 9\)", r"\(\frac{1}{2}\log_e 18\)", r"\(\log_e 18\)", r"\(2\log_e 18\)"),
  ["D"],
  p(r"\(2\,\frac{dp(t)}{900 - p(t)} = -dt\)",
    r"\(-2\ln(900 - p(t)) = -t + c\)",
    r"when \(t = 0,\ p(0) = 850\)",
    r"\(-2\ln(50) = c\ \ \therefore\ \ 2\ln\left(\frac{50}{900 - p(t)}\right) = t\)",
    r"\(900 - p(t) = 50\,e^{t/2}\)",
    r"\(p(t) = 900 - 50\,e^{t/2}\)",
    r"let \(p(t_1) = 0\)",
    r"\(0 = 900 - 50\,e^{\frac{t_1}{2}}\ \ \therefore\ \ t_1 = 2\ln 18\)"))

at(10)

q(19, "Complex Numbers and Quadratic Equations",
  p(r"Let \(p\) and \(q\) be two numbers such that \(p + q = 2\) and \(p^4 + q^4 = 272\). Then \(p\) and \(q\) are roots of the equation:"),
  opts(r"\(x^2 - 2x + 136 = 0\)", r"\(x^2 - 2x + 8 = 0\)", r"\(x^2 - 2x + 2 = 0\)", r"\(x^2 - 2x + 16 = 0\)"),
  ["D"],
  p(r"\((p^2 + q^2)^2 - 2p^2q^2 = 272\)",
    r"\((4 - 2pq)^2 - 2p^2q^2 = 272\)",
    r"\(16 + 2p^2q^2 - 16pq = 272 \Rightarrow p^2q^2 - 8pq - 128 = 0\)",
    r"\(pq = 16,\ -8\)",
    r"so equation is \(x^2 - 2x + 16 = 0\) or \(x^2 - 2x - 8 = 0\)",
    r"<strong>Note :</strong> ambiguity as \(p\) and \(q\) are real positive roots according to problems, but in the answer roots are imaginary."),
  key="Verified on review (source: option 4 or Bonus)",
  note="As printed ('two positive numbers') no such p, q exist: pq = 16 or -8, and pq = 16 gives imaginary roots while pq = -8 gives roots 4 and -2. The word 'positive' is removed from the question; then pq = 16 gives x^2 - 2x + 16 = 0, option D, the only option that fits (x^2 - 2x - 8 = 0 is not offered).")

q(20, "Trigonometric Functions",
  p(r"If \(e^{(\cos^2 x + \cos^4 x + \cos^6 x + \ldots\infty)\log_e 2}\) satisfies the equation \(t^2 - 9t + 8 = 0\), then the value of \(\frac{2\sin x}{\sin x + \sqrt{3}\cos x}\ \left(0 \lt x \lt \frac{\pi}{2}\right)\) is :"),
  opts(r"\(\frac{3}{2}\)", r"\(\sqrt{3}\)", r"\(2\sqrt{3}\)", r"\(\frac{1}{2}\)"),
  ["D"],
  p(r"\(e^{(\cos^2 x + \cos^4 x + \ldots)\log_e 2} = p\)  and  \(x^2 - 9x + 8 = 0\)",
    r"\(\Rightarrow 2^{\cos^2 x + \cos^4 x + \ldots} = p\)  and  \((x - 1)(x - 8) = 0\)",
    r"\(\Rightarrow 2^{\frac{\cos^2 x}{\sin^2 x}} = p\)  and  \(x = 8\) or \(x = 1\)",
    r"\(\Rightarrow 2^{\frac{\cos^2 x}{\sin^2 x}} = 8 = 2^3 \Rightarrow \cot x = \pm\sqrt{3}\)",
    r"\(\left[0 \lt x \lt \frac{\pi}{2}\right]\) hence \(\cot x = \sqrt{3}\)",
    r"\(x = \frac{\pi}{6}\)",
    r"\(\therefore\ \frac{2\sin x}{\sin x + \sqrt{3}\cos x} = \frac{2 \cdot \frac{1}{2}}{\frac{1}{2} + \frac{3}{2}} = \frac{1}{2}\)"))

q(21, "Sets",
  p(r"Let \(A = \{n \in \mathbf{N} : n \text{ is a 3-digit number}\}\)",
    r"\(B = \{9k + 2 : k \in \mathbf{N}\}\)",
    r"\(C = \{9k + \ell : k \in \mathbf{N}\}\) for some \(\ell\ (0 \lt \ell \lt 9)\)",
    r"If the sum of all the elements of the set \(A \cap (B \cup C)\) is \(274 \times 400\), then \(\ell\) is equal to ......"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(A = \{100, 101, \ldots\ldots, 999\}\)",
    r"\(B = \{101, 110, \ldots\ldots, 992\}\)",
    r"\(C = \{99 + \ell, 108 + \ell, \ldots\ldots, (990 + \ell)\}\)",
    r"when \(B \ne C\)",
    r"\((B \cup C) = \{101, 110, \ldots\ldots 992, (99 + \ell), (108 + \ell), \ldots\ldots (990 + \ell)\}\)",
    r"\(A \cap (B \cup C) = (B \cup C) = \{101, 110, \ldots\ldots 992, (99 + \ell), (108 + \ell), \ldots\ldots (990 + \ell)\}\)",
    r"sum of all elements of \(A \cap (B \cup C) = 274 \times 400\)",
    r"\(\Rightarrow \frac{100}{2} \times [202 + 99 \times 9] + \frac{100}{2}[198 + 99 \times 9] + 100\ell = 274 \times 400\)",
    r"\(50 \times 400 + 100 \times 99 \times 9 + 100\ell = 274 \times 400\)",
    r"\(100 \times 99 \times 9 + 100\ell = 400\,(224)\)",
    r"\(100\ell = 100[224 \times 4 - 99 \times 9]\)",
    r"\(\ell = 896 - 891\)",
    r"\(\ell = 5\)"))

at(11)

q(22, "Probability",
  p(r"Let \(B_i\ (i = 1, 2, 3)\) be three independent events in a sample space. The probability that only \(B_1\) occur is \(\alpha\), only \(B_2\) occur is \(\beta\) and only \(B_3\) occur is \(\gamma\). Let \(p\) be the probability that none of the events \(B_i\) occurs and these 4 probability satisfy the equations \((\alpha - 2\beta)p = \alpha\beta\) and \((\beta - 3\gamma)p = 2\beta\gamma\) (All the probabilities are assumed to lie in the interval \((0, 1)\)). Then \(\frac{P(B_1)}{P(B_3)}\) is equal to ........."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Let \(P(B_1) = P_1,\ P(B_2) = P_2,\ P(B_3) = P_3\)",
    r"Given that \(P(B_1 \text{ only}) = P(B_1 \cap B_2' \cap B_3')\)",
    r"\(\alpha = P_1(1 - P_2)(1 - P_3)\) ...........(1)",
    r"\(P(B_2 \text{ only}) = \beta = P_2(1 - P_1)(1 - P_3)\) ...........(2)",
    r"\(P(B_3 \text{ only}) = \gamma = P_3(1 - P_1)(1 - P_2)\) ...........(3)",
    r"\((1 - P_1)(1 - P_2)(1 - P_3) = P\) ...........(4)",
    r"\((\alpha - 2\beta)P = \alpha\beta\) ...........(5)",
    r"\((\beta - 3\gamma)P = 2\beta\gamma\) ...........(6)",
    r"put the value of \(\alpha\) and \(\beta\) in equation (5)",
    r"\([P_1(1 - P_2)(1 - P_3) - 2P_2(1 - P_1)(1 - P_3)](1 - P_1)(1 - P_2)(1 - P_3) = P_1P_2(1 - P_1)(1 - P_2)(1 - P_3)^2\)",
    r"\(P_1 - P_1P_2 - 2P_2 + 2P_1P_2 = P_1P_2\)",
    r"\(\frac{P_1}{P_2} = 2\) ...................(7)",
    r"Put the value of \(\beta\) and \(\gamma\) in equation (6)",
    r"\([P_2(1 - P_1)(1 - P_3) - 3P_3(1 - P_1)(1 - P_2)](1 - P_1)(1 - P_2)(1 - P_3) = 2P_2P_3(1 - P_1)^2(1 - P_2)(1 - P_3)\)",
    r"\(P_2 - P_2P_3 - 3P_3 + 3P_2P_3 = 2P_2P_3\)",
    r"\(\frac{P_2}{P_3} = 3\) ...................(8)",
    "from equation (7) and (8)",
    r"\(\frac{P_1}{P_3} = 6\)"))

at(12)

q(23, "Inverse Trigonometric Functions",
  p(r"\(\lim_{n \to \infty} \tan\left\{\sum_{r=1}^{n} \tan^{-1}\left(\frac{1}{1 + r + r^2}\right)\right\}\) is equal to ......"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\sum_{r=1}^{n} \tan^{-1}\left(\frac{1}{1 + r + r^2}\right) = \sum_{r=1}^{n} (\tan^{-1}(r + 1) - \tan^{-1}r)\)",
    r"\(= \tan^{-1}(n + 1) - \tan^{-1}1\)",
    r"so \(\tan\left(\sum_{r=1}^{n} \tan^{-1}\left(\frac{1}{1 + r + r^2}\right)\right) = \frac{n}{1 + (n + 1)}\)",
    r"\(\lim_{n \to \infty} \tan\left[\sum_{r=1}^{n} \tan^{-1}\left(\frac{1}{1 + r + r^2}\right)\right] = \frac{1}{1}\)"))

q(24, "Vector Algebra",
  p(r"Let three vectors \(\vec{a}, \vec{b}\) and \(\vec{c}\) be such that \(\vec{c}\) is coplanar with \(\vec{a}\) and \(\vec{b},\ \vec{a} \cdot \vec{c} = 7\) and \(\vec{b}\) is perpendicular to \(\vec{c}\), where \(\vec{a} = -\hat{i} + \hat{j} + \hat{k}\) and \(\vec{b} = 2\hat{i} + \hat{k}\) then the value of \(2|\vec{a} + \vec{b} + \vec{c}|^2\) is ........"),
  [],
  {"value": 75, "tolerance": 0},
  p(r"\(\vec{c} = \lambda\vec{a} + \mu\vec{b}\)",
    r"\(\vec{c} = (2\mu - \lambda)\hat{i} + \lambda\hat{j} + (\mu + \lambda)\hat{k}\)",
    r"\(\vec{a} \cdot \vec{c} = 7\)",
    r"\(-(2\mu - \lambda) + \lambda + (\mu + \lambda) = 7\)",
    r"\(3\lambda - \mu = 7\) ................(1)",
    r"\(\vec{b} \cdot \vec{c} = 0\)",
    r"\(2(2\mu - \lambda) + (\mu + \lambda) = 0\)",
    r"\(5\mu - \lambda = 0\) .................(2)",
    "after solving equation (1) and (2)",
    r"we get \(\lambda = \frac{5}{2}\) and \(\mu = \frac{1}{2}\)",
    r"hence \(\vec{c} = \left(-\frac{3}{2}\right)\hat{i} + \frac{5}{2}\hat{j} + 3\hat{k}\)",
    r"\(\vec{a} + \vec{b} + \vec{c} = -\frac{1}{2}\hat{i} + \frac{7}{2}\hat{j} + 5\hat{k}\)",
    r"\(2(\vec{a} + \vec{b} + \vec{c})^2 = 2\left(\frac{-\hat{i}}{2} + \frac{7}{2}\hat{j} + 5\hat{k}\right)^2\)",
    r"\(2\left(\frac{1}{4} + \frac{49}{4} + 25\right) = 75\)"))

at(13)

q(25, "Matrices",
  p(r"Let \(P = \begin{bmatrix} 3 & -1 & -2 \\ 2 & 0 & \alpha \\ 3 & -5 & 0 \end{bmatrix}\), where \(\alpha \in \mathbf{R}\). Suppose \(Q = [q_{ij}]\) is a matrix satisfying \(PQ = kI_3\) for some non-zero \(k \in \mathbf{R}\). If \(q_{23} = -\frac{k}{8}\) and \(|Q| = \frac{k^2}{2}\), then \(\alpha^2 + k^2\) is equal to ........"),
  [],
  {"value": 17, "tolerance": 0},
  p(r"As \(PQ = kI \Rightarrow Q = kP^{-1}I\)",
    r"Now \(Q = \frac{k}{|P|}(\text{adj}\,P)I\)",
    r"\(|P| = 20 + 12\alpha\)",
    r"\(Q = \frac{k}{(20 + 12\alpha)}\begin{bmatrix} - & - & - \\ - & - & (-3\alpha - 4) \\ - & - & - \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}\)",
    r"\(\because q_{23} = -\frac{k}{8} \Rightarrow \frac{K}{(20 + 12\alpha)}(-3\alpha - 4) = -\frac{K}{8}\)",
    r"\(\Rightarrow 2(3\alpha + 4) = 5 + 3\alpha \Rightarrow 3\alpha = -3\)",
    r"\(\Rightarrow \alpha = -1\)",
    r"\(|Q| = \frac{K^3|I|}{|P|} \Rightarrow \frac{K^2}{2} = \frac{K^3}{20 + 12\alpha}\)",
    r"\((20 + 12\alpha) = 2k\)",
    r"\(8 = 2k\)",
    r"\(K = 4\)",
    r"\(\alpha = -1,\ k = 4\) then \(\alpha^2 + k^2 = 17\)"))

q(26, "Permutations and Combinations",
  p(r"Let \(M\) be any \(3 \times 3\) matrix with entries from the set \(\{0, 1, 2\}\). The maximum number of such matrices, for which the sum of diagonal elements of \(M^TM\) is seven, is .........."),
  [],
  {"value": 540, "tolerance": 0},
  p(r"Let \(M = \begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}\)",
    r"\(M^TM = \begin{bmatrix} a & d & g \\ b & e & h \\ c & f & i \end{bmatrix}\begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix}\)",
    r"\(M^TM = \begin{bmatrix} a^2 + d^2 + g^2 & - & - \\ - & b^2 + e^2 + h^2 & - \\ - & - & c^2 + f^2 + i^2 \end{bmatrix}\)",
    r"\(a^2 + b^2 + c^2 + d^2 + e^2 + f^2 + g^2 + h^2 + i^2 = 7\)",
    "<strong>Case - I</strong>",
    "5 time 0",
    "3 times 1",
    "1 time 2",
    r"\(= \frac{9!}{5!\,3!\,1!} = 504\)",
    "<strong>Case - II</strong>",
    "2 times 0",
    "7 times 1",
    "0 times 2",
    r"\(\frac{9!}{2!\,7!\,0!} = 36\)",
    "Total = 504 + 36 = 540"))

at(14)

q(27, "Application of Derivatives",
  p(r"The minimum value of \(\alpha\) for which the equation \(\frac{4}{\sin x} + \frac{1}{1 - \sin x} = \alpha\) has at least one. solution in \(\left(0, \frac{\pi}{2}\right)\) is .........."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"Let \(f(x) = \frac{4}{\sin x} + \frac{1}{1 - \sin x}\)",
    r"\(f'(x) = -4\operatorname{cosec}x\cot x + \frac{\cos x}{(1 - \sin x)^2} = 0\)",
    r"\(\frac{4\cos x}{\sin^2 x} = \frac{\cos x}{(1 - \sin x)^2}\)  \((\cos x \ne 0)\)",
    r"\(\Rightarrow 2(1 - \sin x) = \pm\sin x\)",
    r"\(\Rightarrow \sin x = \frac{2}{3}\) or \(\sin x = 2\)",
    r"so \(\alpha = \frac{4}{2/3} + \frac{1}{1 - \frac{2}{3}} = 6 + 3 = 9\)"))

q(28, "Integrals",
  p(r"If \(\int_{-a}^{a} (|x| + |x - 2|)\,dx = 22\), \((a \gt 2)\) and \([x]\) denotes the greatest integer \(\le x\), then \(\int_{-a}^{a} (x + [x])\,dx\) is equal to .........................."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(2\int_0^a x\,dx + \int_{-a}^{2} -(x - 2)\,dx + \int_2^a (x - 2)\,dx = 22\)",
    r"\(a^2 - \left(\frac{x^2}{2}\right)_{-a}^{2} + (2x)_{-a}^{2} + \left(\frac{x^2}{2}\right)_2^a - (2x)_2^a = 22\)",
    r"\(a^2 - 2 + \frac{a^2}{2} + 4 + 2a + \frac{a^2}{2} - 2 - 2a + 4 = 22\)",
    r"\(2a^2 = 18 \Rightarrow a = 3\)",
    r"\(\int_3^{-3} [x]\,dx = -\int_{-3}^{3} [x]\,dx\)",
    r"\(= -\left(\int_{-3}^{-2} -3\,dx + \int_{-2}^{-1} -2\,dx + \int_{-1}^{0} -1\,dx + \int_0^1 0\,dx + \int_1^2 1\,dx + \int_2^3 2\,dx\right) = -(-3 - 2 - 1 + 1 + 2) = 3\)"))

at(15)

q(29, "Conic Sections",
  p(r"If one of the diameters of the circle \(x^2 + y^2 - 2x - 6y + 6 = 0\) is a chord of another circle 'C', whose center is at \((2, 1)\), then its radius is ........."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(29, 15, (165, 695, 420, 880), "two intersecting circles: the circle S with centre (1, 3) and radius 2, and the circle C with centre (2, 1) and radius r; a diameter AB of S, drawn as a vertical line through (1, 3), is a chord of C, and r is the segment from (2, 1) to the end A"),
    r"radius of \(S = \sqrt{1 + 9 - 6} = 2\)",
    r"\(r^2 = 4 + 5 = 9 \Rightarrow r = 3\)"))

q(30, "Complex Numbers and Quadratic Equations",
  p(r"If the least and the largest real values of \(\alpha\), for which the equation \(z + \alpha|z - 1| + 2i = 0\) (\(z \in \mathbf{C}\) and \(i = \sqrt{-1}\)) has a solution, are \(p\) and \(q\) respectively ; then \(4(p^2 + q^2)\) is equal to ........."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(z + \alpha|z - 1| + 2i = 0\)",
    r"put \(z = x + iy\)",
    r"\(x + iy + \alpha|x + iy - 1| + 2i = 0\)",
    r"\(x + \alpha\sqrt{(x - 1)^2 + y^2} + i(y + 2) = 0 + i0\)",
    r"\(y + 2 = 0\) and \(x + \alpha\sqrt{(x - 1)^2 + y^2} = 0\)",
    r"\(y = -2\) and \(\alpha^2 = \frac{x^2}{x^2 - 2x + 5}\)",
    r"\(\alpha^2x^2 - 2x\alpha^2 + 5\alpha^2 = x^2\)",
    r"\((1 - \alpha^2)x^2 + 2x\alpha^2 - 5\alpha^2 = 0\) ..............(1)",
    r"\(D \ge 0\) and \(\alpha^2 = t\)",
    r"\(4t^2 + 20t(1 - t) \ge 0\)",
    r"\(16t^2 - 20t \le 0\)",
    r"\(4t(4t - 5) \le 0\)",
    r"\(t \in \left[0, \frac{5}{4}\right]\)",
    r"\(\alpha \in \left(\frac{-\sqrt{5}}{2}, \frac{\sqrt{5}}{2}\right)\)",
    r"\(p = \frac{-\sqrt{5}}{2}\) and \(q = \frac{\sqrt{5}}{2}\)",
    r"\(4(p^2 + q^2) = 4\left(\frac{5}{4} + \frac{5}{4}\right) = 10\)"))

paper.save()
