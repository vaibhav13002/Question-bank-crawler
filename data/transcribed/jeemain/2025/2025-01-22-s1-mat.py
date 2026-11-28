"""22 Jan 2025 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-22-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Probability",
  p(r"Two balls are selected at random one by one without replacement from a bag containing 4 white and 6 black balls. If the probability that the first selected ball is black, given that the second selected ball is also black, is \(\frac{m}{n}\), where \(\gcd(m, n) = 1\), then \(m + n\) is equal to:"),
  opts("14", "4", "11", "13"),
  ["A"],
  p(r"W \(\rightarrow\) 4 and B : 6",
    r"A : 2nd selected ball is black",
    r"\(E_1\) : 1st selected ball is white : \(P(E_1) = \frac{4}{10}\) : \(P\left(\frac{A}{E_1}\right) = \frac{6}{9}\)",
    r"\(E_2\) : 1st selected ball is black : \(P(E_2) = \frac{6}{10}\) : \(P\left(\frac{A}{E_2}\right) = \frac{5}{9}\)",
    r"\(\therefore P\left(\frac{E_2}{A}\right) = \frac{\frac{6}{10} \times \frac{5}{9}}{\frac{4}{10} \times \frac{6}{9} + \frac{6}{10} \times \frac{5}{9}} = \frac{30}{24 + 30} = \frac{30}{54} = \frac{15}{27} = \frac{5}{9}\)",
    r"\(\therefore m + n = 14\)"))

q(2, "Conic Sections",
  p(r"Let the parabola \(y = x^2 + px - 3\), meet the coordinate axes at the points P, Q and R. If the circle C with centre at \((-1, -1)\) passes through the points P, Q and R, then the area of \(\Delta PQR\) is:"),
  opts("5", "6", "7", "4"),
  ["B"],
  p(r"Parabola cuts x-axis at \(y = 0\): \(x^2 + px - 3 = 0\) ...(1)",
    r"and y-axis at \(x = 0\): \(y = -3\)",
    r"Now radius of circle \(= \sqrt{(-1-0)^2 + (-1+3)^2} = \sqrt{5}\)",
    r"equation of circle: \((x + 1)^2 + (y + 1)^2 = 5\)",
    r"point \((x, 0)\) satisfying circle: \((x + 1)^2 + 1 = 5 \Rightarrow x + 1 = \pm 2 \Rightarrow x = -3, 1\)",
    r"Now sum of roots of (1) \(= -p = -2 \Rightarrow p = 2\)",
    r"Solving \(x^2 + 2x - 3 = 0\): \(x = -3, 1\)",
    r"So points are \((0, -3)\), \((-3, 0)\) & \((1, 0)\)",
    r"area \(= \frac{1}{2} \times 4 \times 3 = 6\)"))

at(3)

q(3, "Permutations and Combinations",
  p("From all the English alphabets, five letters are chosen and are arranged in alphabetical order. The total number of ways, in which the middle letter is 'M', is:"),
  opts("5148", "14950", "6084", "4356"),
  ["A"],
  p("There are 12 alphabets before M and 13 alphabets after M.",
    r"So, total number of ways \(= {}^{12}C_2 \times {}^{13}C_2 = \frac{12 \times 11}{2} \times \frac{13 \times 12}{2} = 66 \times 78 = 5148\)"))

q(4, "Application of Integrals",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a twice differentiable function such that \(f(x + y) = f(x)f(y)\) for all \(x, y \in \mathbb{R}\). If \(f'(0) = 4a\) and f satisfies \(f''(x) - 3af'(x) - f(x) = 0\), \(a > 0\), then the area of the region \(R = \{(x, y) \mid 0 \le y \le f(ax), 0 \le x \le 2\}\) is:"),
  opts(r"\(e^4 + 1\)", r"\(e^2 - 1\)", r"\(e^4 - 1\)", r"\(e^2 + 1\)"),
  ["B"],
  p(r"\(f(x + y) = f(x)f(y)\ \forall x, y \in \mathbb{R}\) and \(f'(0) = 4a\ (a > 0)\)",
    r"\(\Rightarrow\) Let \(f(x) = b^{kx}\)",
    r"\(\because f'(x) = b^{kx}\ln b \cdot k\), \(\because f'(0) = 4a\)",
    r"\(\Rightarrow k\ln b = 4a \Rightarrow b = e^{4a/k}\)",
    r"\(\Rightarrow f(x) = e^{4ax}\)",
    r"\(\therefore f'(x) = 4ae^{4ax}\) and \(f''(x) = 16a^2e^{4ax}\)",
    r"\(\because f''(x) - 3af'(x) - f(x) = 0\)",
    r"\(\Rightarrow 16a^2 - 12a^2 - 1 = 0 \Rightarrow a = \pm\frac{1}{2}\); \(\because a > 0\), \(\therefore a = \frac{1}{2}\)",
    r"\(\therefore f(x) = e^{2x}\), \(\therefore f\left(\frac{x}{2}\right) = e^{x}\)",
    r"\(\because 0 \le y \le f\left(\frac{x}{2}\right) \Rightarrow 0 \le y \le e^{x}\)",
    img(4, 3, (245, 1035, 625, 1185), "region under y = e^x from x = 0 to x = 2 shaded"),
    r"Required Area \(= \int_0^2 e^x\,dx = e^2 - 1\)"))

at(4)

q(5, "Sequences and Series",
  p(r"If \(\sum_{r=1}^{n} T_r = \frac{(2n-1)(2n+1)(2n+3)(2n+5)}{64}\), then \(\lim_{n \to \infty} \sum_{r=1}^{n} \left(\frac{1}{T_r}\right)\) is equal to:"),
  opts("0", r"\(\frac{1}{3}\)", "1", r"\(\frac{2}{3}\)"),
  ["D"],
  p(r"\(T_n = S_n - S_{n-1}\)",
    r"\(= \frac{(2n-1)(2n+1)(2n+3)(2n+5) - (2n-3)(2n-1)(2n+1)(2n+3)}{64}\)",
    r"\(T_n = \frac{(2n-1)(2n+1)(2n+3)}{8}\)",
    r"\(\frac{1}{T_n} = \frac{8}{(2n-1)(2n+1)(2n+3)}\)",
    r"\(\frac{1}{T_n} = 2\left(\frac{1}{(2n-1)(2n+1)} - \frac{1}{(2n+1)(2n+3)}\right)\)",
    r"\(S_n = 2\left(\frac{1}{1 \times 3} - \frac{1}{(2n+1)(2n+3)}\right)\)",
    r"\(\lim_{n \to \infty} S_n = \frac{2}{3}\)"))

q(6, "Conic Sections",
  p(r"Let the foci of a hyperbola be \((1, 14)\) and \((1, -12)\). If it passes through the point \((1, 6)\), then the length of its latus-rectum is:"),
  opts(r"\(\frac{288}{5}\)", r"\(\frac{24}{5}\)", r"\(\frac{25}{6}\)", r"\(\frac{144}{5}\)"),
  ["A"],
  p(r"Let \(P(1, 6)\)",
    r"By \(|PS - PS'| = 2a\)",
    r"\(\left|\sqrt{0 + 64} - \sqrt{0 + 324}\right| = 2a \Rightarrow |8 - 18| = 2a \Rightarrow a = 5\)",
    r"and \(SS' = 2ae\): \(\sqrt{0 + 26^2} = 2ae \Rightarrow ae = \frac{26}{2} = 13 \Rightarrow e = \frac{13}{5}\)",
    r"Now, \(b^2 = a^2(e^2 - 1) = 25\left(\frac{169}{25} - 1\right) \Rightarrow b = 12\)",
    r"Length of L.R. \(= \frac{2b^2}{a} = \frac{2 \times 144}{5} = \frac{288}{5}\)"))

at(5)

q(7, "Probability",
  p(r"A coin is tossed three times. Let X denote the number of times a tail follows a head. If \(\mu\) and \(\sigma^2\) denote the mean and variance of X, then the value of \(64(\mu + \sigma^2)\) is:"),
  opts("32", "51", "48", "64"),
  ["C"],
  p(r"X = 0 with \(P = \frac{1}{2}\): TTT, HHH, THH, TTH",
    r"X = 1 with \(P = \frac{1}{2}\): HHT, HTH, THT, HTT",
    r"\(\because \mu = \sum xP(x) = 0 \times \frac{1}{2} + 1 \times \frac{1}{2} = \frac{1}{2}\)",
    r"\(\because \sigma^2 = \sum x^2P(x) - \mu^2 = 0^2 \times \frac{1}{2} + 1^2 \times \frac{1}{2} - \frac{1}{4} = \frac{1}{4}\)",
    r"\(\therefore 64(\mu + \sigma^2) = 64\left(\frac{1}{2} + \frac{1}{4}\right) = 16 \times 3 = 48\)"))

q(8, "Straight Lines",
  p(r"Let the triangle PQR be the image of the triangle with vertices \((1, 3)\), \((3, 1)\) and \((2, 4)\) in the line \(x + 2y = 2\). If the centroid of \(\Delta PQR\) is the point \((\alpha, \beta)\), then \(15(\alpha - \beta)\) is equal to:"),
  opts("21", "22", "24", "19"),
  ["B"],
  p(r"Centroid of the triangle whose vertices are \((1, 3)\), \((3, 1)\) and \((2, 4)\) is \(\left(2, \frac{8}{3}\right)\).",
    r"Image of centroid \(\left(2, \frac{8}{3}\right)\) in the line \(x + 2y = 2\) is,",
    r"\(\frac{\alpha - 2}{1} = \frac{\beta - \frac{8}{3}}{2} = -2\left(\frac{2 + \frac{16}{3} - 2}{1 + 4}\right)\)",
    r"\(\alpha - 2 = \frac{\beta - \frac{8}{3}}{2} = -\frac{2}{5}\left(\frac{16}{3}\right)\)",
    r"\(\alpha = -\frac{2}{15}\), \(\beta = -\frac{24}{15}\)",
    r"\(\Rightarrow 15(\alpha - \beta) = 15\left(-\frac{2}{15} + \frac{24}{15}\right) = 22\)"),
  status="NEEDS_REVIEW",
  note="Resonance's Ans. line says (3) 24, but its own solution (checked) gives 22, which is option (2). Recorded as (2); confirm against the NTA key.")

q(9, "Three Dimensional Geometry",
  p(r"Let \(L_1 : \frac{x-1}{2} = \frac{y-2}{3} = \frac{z-3}{4}\) and \(L_2 : \frac{x-2}{3} = \frac{y-4}{4} = \frac{z-5}{5}\) be two lines. Then which of the following points lies on the line of the shortest distance between \(L_1\) and \(L_2\)?"),
  opts(r"\(\left(-\frac{5}{3}, -7, 1\right)\)", r"\(\left(2, 3, \frac{1}{3}\right)\)", r"\(\left(\frac{8}{3}, -1, \frac{1}{3}\right)\)", r"\(\left(\frac{14}{3}, -3, \frac{22}{3}\right)\)"),
  ["D"],
  p(img(9, 6, (180, 140, 640, 365), "lines L1 and L2 with common perpendicular PQ"),
    r"\(\because P(2\lambda + 1, 3\lambda + 2, 4\lambda + 3)\) and \(Q(3\mu + 2, 4\mu + 4, 5\mu + 5)\)",
    r"\(\because \overrightarrow{PQ} = (3\mu - 2\lambda + 1)\hat{i} + (4\mu - 3\lambda + 2)\hat{j} + (5\mu - 4\lambda + 2)\hat{k}\)",
    r"\(\because \overrightarrow{PQ} \cdot \vec{p} = 0 \Rightarrow 6\mu - 4\lambda + 2 + 12\mu - 9\lambda + 6 + 20\mu - 16\lambda + 8 = 0 \Rightarrow 38\mu - 29\lambda + 16 = 0\) ...(1)",
    r"\(\because \overrightarrow{PQ} \cdot \vec{q} = 0 \Rightarrow 9\mu - 6\lambda + 3 + 16\mu - 12\lambda + 8 + 25\mu - 20\lambda + 10 = 0 \Rightarrow 50\mu - 38\lambda + 21 = 0\) ...(2)",
    r"on solving (1) and (2), we get \(\mu = -\frac{1}{6}\) and \(\lambda = \frac{1}{3}\)",
    r"\(\therefore P\left(\frac{5}{3}, 3, \frac{13}{3}\right)\) and \(Q\left(\frac{3}{2}, \frac{10}{3}, \frac{25}{6}\right)\)",
    r"\(\therefore\) dr's of PQ : \(\frac{5}{3} - \frac{3}{2}, 3 - \frac{10}{3}, \frac{13}{3} - \frac{25}{6}\) : \(\frac{1}{6}, -\frac{1}{3}, \frac{1}{6}\) : \(1, -2, 1\)",
    r"\(\therefore\) Equation of line of shortest distance is \(\frac{x - \frac{5}{3}}{1} = \frac{y - 3}{-2} = \frac{z - \frac{13}{3}}{1} = r\)",
    r"\(\therefore R\left(r + \frac{5}{3}, -2r + 3, r + \frac{13}{3}\right)\); for \(r = 3\), it will be option (4)"))

at(6)

q(10, "Differential Equations",
  p(r"Let \(x = x(y)\) be the solution of the differential equation \(y^2\,dx + \left(x - \frac{1}{y}\right)dy = 0\). If \(x(1) = 1\), then \(x\left(\frac{1}{2}\right)\) is:"),
  opts(r"\(3 - e\)", r"\(\frac{1}{2} + e\)", r"\(3 + e\)", r"\(\frac{3}{2} + e\)"),
  ["A"],
  p(r"\(\frac{dx}{dy} = \frac{-x}{y^2} + \frac{1}{y^3}\)",
    r"\(\frac{dx}{dy} + \frac{x}{y^2} = \frac{1}{y^3}\)",
    r"I.F. \(= e^{\int \frac{1}{y^2}dy} = e^{-\frac{1}{y}}\)",
    "Now solution of differential equation",
    r"\(x e^{-\frac{1}{y}} = \int e^{-\frac{1}{y}} \cdot \frac{1}{y^3}\,dy + C\)",
    r"Put \(-\frac{1}{y} = t\), \(\frac{1}{y^2}dy = dt\)",
    r"\(x e^{-\frac{1}{y}} = -\int e^t \cdot t\,dt + C = -[te^t - e^t] + C = e^t(1 - t) + C\)",
    r"\(x e^{-\frac{1}{y}} = e^{-\frac{1}{y}}\left(1 + \frac{1}{y}\right) + C\)",
    r"Now when \(y = 1 \Rightarrow x = 1\): \(1 \cdot e^{-1} = e^{-1}(1 + 1) + C \Rightarrow C = -\frac{1}{e}\)",
    r"Now \(x e^{-\frac{1}{y}} = e^{-\frac{1}{y}}\left(1 + \frac{1}{y}\right) - \frac{1}{e}\)",
    r"Put \(y = \frac{1}{2}\), we get \(x \cdot e^{-2} = e^{-2}(1 + 2) - e^{-1}\)",
    r"\(x = 3 - e\)"))

at(7)

q(11, "Relations and Functions",
  p(r"The number of non-empty equivalence relations on the set \(\{1, 2, 3\}\) is:"),
  opts("4", "6", "5", "7"),
  ["C"],
  p("For equivalence relation, relation should be Reflexive, symmetric and transitive:",
    r"\(R_1 = \{(1, 1), (2, 2), (3, 3)\}\)",
    r"\(R_2 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)\}\)",
    r"\(R_3 = \{(1, 1), (2, 2), (3, 3), (2, 3), (3, 2)\}\)",
    r"\(R_4 = \{(1, 1), (2, 2), (3, 3), (1, 3), (3, 1)\}\)",
    r"\(R_5 = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 1), (2, 3), (3, 2), (1, 3), (3, 1)\}\)"))

at(8)

q(12, "Permutations and Combinations",
  p(r"Let \(A = \{1, 2, 3, \ldots, 10\}\) and \(B = \left\{\frac{m}{n} : m, n \in A, m \lt n \text{ and } \gcd(m, n) = 1\right\}\). Then \(n(B)\) is equal to:"),
  opts("31", "37", "29", "36"),
  ["A"],
  p("Number of elements in set B, corresponding to,",
    r"m = 1: n = 2 to 10, 9; m = 2: n = 3, 5, 7, 9, 4; m = 3: n = 4, 5, 7, 8, 10, 5; m = 4: n = 5, 7, 9, 3; m = 5: n = 6, 7, 8, 9, 4;",
    r"m = 6: n = 7, 1; m = 7: n = 8, 9, 10, 3; m = 8: n = 9, 1; m = 9: n = 10, 1",
    r"\(\therefore\) Total number \(= 9 + 4 + 5 + 3 + 4 + 1 + 3 + 1 + 1 = 31\)"))

q(13, "Application of Integrals",
  p(r"The area of the region, inside the circle \((x - 2\sqrt{3})^2 + y^2 = 12\) and outside the parabola \(y^2 = 2\sqrt{3}x\) is:"),
  opts(r"\(3\pi - 8\)", r"\(6\pi - 16\)", r"\(6\pi - 8\)", r"\(3\pi + 8\)"),
  ["B"],
  p(img(13, 8, (385, 675, 655, 928), "circle centred at (2√3, 0) and parabola meeting at (2√3, ±2√3), region between them shaded"),
    r"Required area \(= 2\left[\frac{1}{4}(12\pi) - \int_0^{2\sqrt{3}} \sqrt{2\sqrt{3}x}\,dx\right] = 2\left[3\pi - \sqrt{2\sqrt{3}}\left[\frac{x^{3/2}}{3/2}\right]_0^{2\sqrt{3}}\right] = 2\left[3\pi - \sqrt{2\sqrt{3}} \times \frac{2}{3}(2\sqrt{3})^{3/2}\right]\)",
    r"\(= 2\left[3\pi - \frac{2}{3} \times 12\right] = 2[3\pi - 8]\)"))

q(14, "Complex Numbers and Quadratic Equations",
  p(r"The product of all solutions of the equation \(e^{5(\log_e x)^2 + 3} = x^8\), \(x > 0\), is:"),
  opts("e", r"\(e^{8/5}\)", r"\(e^2\)", r"\(e^{6/5}\)"),
  ["B"],
  p(r"\(e^{5(\ln x)^2 + 3} = x^8\)",
    r"\(5(\ln x)^2 + 3 = 8\ln x\)",
    r"\(\Rightarrow \ln x = t \Rightarrow 5t^2 - 8t + 3 = 0 \Rightarrow (t - 1)(5t - 3) = 0 \Rightarrow t = \frac{3}{5}, 1\)",
    r"\(\ln x = \frac{3}{5}\); \(\ln x = 1\)",
    r"\(x = e^{3/5}\); \(x = e^{1}\)",
    r"Product \(= e^{3/5} \cdot e^{1} = e^{8/5}\)"))

at(9)

q(15, "Inverse Trigonometric Functions",
  p(r"Using the principal values of the inverse trigonometric functions, the sum of the maximum and the minimum values of \(16((\sec^{-1}x)^2 + (\text{cosec}^{-1}x)^2)\) is:"),
  opts(r"\(31\pi^2\)", r"\(24\pi^2\)", r"\(22\pi^2\)", r"\(18\pi^2\)"),
  ["C"],
  p(r"Let \(f(x) = (\sec^{-1}x)^2 + (\text{cosec}^{-1}x)^2\)",
    r"\(= (\sec^{-1}x)^2 + \left(\frac{\pi}{2} - \sec^{-1}x\right)^2\); let \(\sec^{-1}x = t\)",
    r"\(= t^2 + \frac{\pi^2}{4} + t^2 - \pi t = 2t^2 - \pi t + \frac{\pi^2}{4}\); \(t \in [0, \pi] - \left\{\frac{\pi}{2}\right\}\)",
    r"\(= 2\left(t^2 - \frac{\pi}{2}t\right) + \frac{\pi^2}{4} = 2\left(\left(t - \frac{\pi}{4}\right)^2 - \frac{\pi^2}{16}\right) + \frac{\pi^2}{4} = 2\left(t - \frac{\pi}{4}\right)^2 + \frac{\pi^2}{8}\)",
    r"\(\therefore f_{min} = \frac{\pi^2}{8}\)",
    r"\(f_{max} = 2\left(\frac{9\pi^2}{16}\right) + \frac{\pi^2}{8} = \frac{10\pi^2}{8}\)",
    r"\(\therefore f_{min} + f_{max} = \frac{11\pi^2}{8}\)",
    r"\(\therefore 16(f_{min} + f_{max}) = 22\pi^2\)"))

at(10)

q(16, "Integrals",
  p(r"Let for \(f(x) = 7\tan^8 x + 7\tan^6 x - 3\tan^4 x - 3\tan^2 x\), \(I_1 = \int_0^{\pi/4} f(x)\,dx\) and \(I_2 = \int_0^{\pi/4} x f(x)\,dx\). Then \(7I_1 + 12I_2\) is equal to:"),
  opts(r"\(2\pi\)", "1", r"\(\pi\)", "2"),
  ["B"],
  p(r"\(f(x) = (7\tan^6 x - 3\tan^2 x)\sec^2 x\)",
    r"\(\therefore I_1 = \int_0^{\pi/4} f(x)\,dx = \int_0^1 (7t^6 - 3t^2)\,dt = (t^7 - t^3)_0^1 = 0\)",
    r"Now \(I_2 = \int_0^{\pi/4} x f(x)\,dx = \int_0^1 \underset{\text{II}}{(7t^6 - 3t^2)}\,\underset{\text{I}}{\tan^{-1}t}\,dt\)",
    r"\(= \left(\tan^{-1}t \cdot (t^7 - t^3)\right)_0^1 - \int_0^1 (t^7 - t^3)\frac{1}{1 + t^2}\,dt\)",
    r"\(= \int_0^1 \frac{t^3(1 - t^4)}{1 + t^2}\,dt = \int_0^1 t^3(1 - t^2)\,dt = \frac{1}{4} - \frac{1}{6} = \frac{1}{12}\)",
    r"Now, \(7I_1 + 12I_2 = 1\)"))

q(17, "Conic Sections",
  p(r"A circle C of radius 2 lies in the second quadrant and touches both the coordinate axes. Let r be the radius of a circle that has centre at the point \((2, 5)\) and intersects the circle C at exactly two points. If the set of all possible values of r is the interval \((\alpha, \beta)\), then \(3\beta - 2\alpha\) is equal to:"),
  opts("12", "15", "14", "10"),
  ["B"],
  p(img(17, 10, (188, 842, 485, 1048), "circle C of radius 2 touching both axes in the second quadrant"),
    r"centre of circle is \((-2, 2)\)",
    r"\(\therefore C : (x + 2)^2 + (y - 2)^2 = 2^2\) ...(i)",
    r"\((x - 2)^2 + (y - 5)^2 = r^2\) ...(ii)",
    r"\(\because\) (i) and (ii) intersects each other at two points",
    r"\(\therefore |r_1 - r_2| \lt C_1C_2 \lt r_1 + r_2\)",
    r"\(|r - 2| \lt \sqrt{16 + 9} \lt 2 + r\)",
    r"\(|r - 2| \lt 5 \lt r + 2\)",
    r"\(\Rightarrow |r - 2| \lt 5\) and \(r > 3\)",
    r"\(-5 \lt r - 2 \lt 5 \Rightarrow -3 \lt r \lt 7\) and \(r > 3\)",
    r"\(\Rightarrow r \in (3, 7)\)",
    r"\(\therefore \alpha = 3, \beta = 7\)",
    r"\(\therefore 3\beta - 2\alpha = 21 - 6 = 15\)"))

at(11)

q(18, "Differential Equations",
  p(r"Let \(f(x)\) be a real differentiable function such that \(f(0) = 1\) and \(f(x + y) = f(x)f'(y) + f'(x)f(y)\) for all \(x, y \in \mathbb{R}\). Then \(\sum_{n=1}^{100} \log_e f(n)\) is equal to:"),
  opts("2406", "5220", "2525", "2384"),
  ["C"],
  p(r"Put \(x = y = 0\): \(f(0) = 2f'(0)\) as \(f(0) = 1\), \(f'(0) = \frac{1}{2}\)",
    r"Now, put \(y = 0\) in given equation",
    r"\(f(x) = f(x) \cdot f'(0) + f(0) \cdot f'(x)\)",
    r"\(f(x) = \frac{1}{2}f(x) + f'(x)\)",
    r"\(f'(x) = \frac{1}{2}f(x)\)",
    r"\(\frac{dy}{dx} = \frac{y}{2} \Rightarrow \int \frac{dy}{y} = \int \frac{dx}{2} \Rightarrow \ln y = \frac{x}{2} + C\)",
    r"\(f(0) = 1 \Rightarrow 0 = 0 + C \Rightarrow C = 0\)",
    r"\(y = e^{x/2}\), \(\ln y = \frac{x}{2}\)",
    r"Now, \(\sum_{n=1}^{100} \ln f(n) = \frac{1}{2} + \frac{2}{2} + \frac{3}{2} + \ldots + \frac{100}{2} = \frac{1}{2}\left[\frac{100 \times 101}{2}\right] = 2525\)"))

q(19, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_1\), \(z_2\) and \(z_3\) be three complex numbers on the circle \(|z| = 1\) with \(\arg(z_1) = \frac{-\pi}{4}\), \(\arg(z_2) = 0\) and \(\arg(z_3) = \frac{\pi}{4}\). If \(|z_1\bar{z}_2 + z_2\bar{z}_3 + z_3\bar{z}_1|^2 = \alpha + \beta\sqrt{2}\), \(\alpha, \beta \in \mathbb{Z}\), then the value of \(\alpha^2 + \beta^2\) is:"),
  opts("31", "24", "41", "29"),
  ["D"],
  p(r"\(z_1 = \cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right) = \frac{1 - i}{\sqrt{2}}\)",
    r"\(z_2 = \cos 0 + i\sin 0 = 1\)",
    r"\(z_3 = \cos\frac{\pi}{4} + i\sin\frac{\pi}{4} = \frac{1 + i}{\sqrt{2}}\)",
    r"Now, \(|z_1\bar{z}_2 + z_2\bar{z}_3 + z_3\bar{z}_1|^2 = \left|\frac{1 - i}{\sqrt{2}} + \frac{1 - i}{\sqrt{2}} + \left(\frac{1 + i}{\sqrt{2}}\right)^2\right|^2\)",
    r"\(= \left|\sqrt{2} - \sqrt{2}i + \frac{1}{2}(2i)\right|^2 = \left|\sqrt{2} + i(1 - \sqrt{2})\right|^2\)",
    r"\(= 2 + (1 - \sqrt{2})^2 = 2 + 1 + 2 - 2\sqrt{2} = 5 - 2\sqrt{2} = \alpha + \beta\sqrt{2}\)",
    r"Now \(\alpha = 5\) and \(\beta = -2\)",
    r"So \(\alpha^2 + \beta^2 = 25 + 4 = 29\)"))

at(12)

q(20, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots\) be a G.P. of increasing positive terms. If \(a_1a_5 = 28\) and \(a_2 + a_4 = 29\), then \(a_6\) is equal to:"),
  opts("812", "526", "784", "628"),
  ["C"],
  p(r"Let \(a_1 \cdot a_5 = 28\), \(a_1 \cdot a_1r^4 = 28\), \(a_1^2r^4 = 28\) ...(1)",
    r"also \(a_2 + a_4 = 29\), \(a_1r + a_1r^3 = 29\), \(a_1^2(r + r^3)^2 = 29^2\)",
    r"\(\frac{28}{r^4}(r + r^3)^2 = 29^2\)",
    r"\(28(1 + r^2)^2 = 841r^2\)",
    r"\(28 + 28r^4 + 56r^2 = 841r^2\)",
    r"\(28r^4 - 785r^2 + 28 = 0\)",
    r"\(r^2 = \frac{784}{28}, \frac{1}{28}\)",
    r"\(r^2 = 28\) or \(\frac{1}{28}\)",
    r"Now from (1), \(a_1^2 = \frac{28}{28^2} = \frac{1}{28}\)",
    r"Now \(a_6 = a_1r^5 = \frac{1}{\sqrt{28}} \times 28^2 \cdot \sqrt{28} = 28^2 = 784\)"))

at(13)

q(21, "Binomial Theorem",
  p(r"If \(\sum_{r=0}^{5} \frac{{}^{11}C_{2r+1}}{2r + 2} = \frac{m}{n}\), \(\gcd(m, n) = 1\), then \(m - n\) is equal to ______."),
  [], {"value": 2035, "tolerance": 0},
  p(r"\(\frac{1}{12}\sum_{r=0}^{5} \frac{12}{2r + 2}\,{}^{11}C_{2r+1} = \frac{1}{12}\sum_{r=0}^{5} {}^{12}C_{2r+2} = \frac{1}{12}\left[{}^{12}C_2 + {}^{12}C_4 + {}^{12}C_6 + {}^{12}C_8 + {}^{12}C_{10} + {}^{12}C_{12}\right]\)",
    r"\(= \frac{1}{12}\left[2^{12-1} - 1\right] = \frac{2047}{12} \Rightarrow m - n = 2047 - 12 = 2035\)"))

q(22, "Three Dimensional Geometry",
  p(r"Let \(L_1 : \frac{x-1}{3} = \frac{y-1}{-1} = \frac{z+1}{0}\) and \(L_2 : \frac{x-2}{2} = \frac{y}{0} = \frac{z+4}{\alpha}\), \(\alpha \in \mathbb{R}\), be two lines, which intersect at the point B. If P is the foot of perpendicular from the point \(A(1, 1, -1)\) on \(L_2\), then the value of \(26\alpha(PB)^2\) is ______."),
  [], {"value": 216, "tolerance": 0},
  p(r"\(\because L_1\) and \(L_2\) intersect",
    r"\(\Rightarrow \begin{vmatrix} 1-2 & 1-0 & -1-(-4) \\ 3 & -1 & 0 \\ 2 & 0 & \alpha \end{vmatrix} = 0 \Rightarrow \begin{vmatrix} -1 & 1 & 3 \\ 3 & -1 & 0 \\ 2 & 0 & \alpha \end{vmatrix} = 0\)",
    r"\(\Rightarrow -1(-\alpha) - 1(3\alpha) + 3(2) = 0 \Rightarrow \alpha - 3\alpha + 6 = 0 \Rightarrow 2\alpha = 6 \Rightarrow \alpha = 3\)",
    r"\(\therefore L_2 : \frac{x-2}{2} = \frac{y}{0} = \frac{z+4}{3} = \lambda\)",
    img(22, 13, (195, 940, 480, 1120), "foot of perpendicular P(2λ + 2, 0, 3λ − 4) from A(1, 1, −1) on L2, direction d = 2i + 3k"),
    r"\(\because \overrightarrow{AP} : (2\lambda + 1)\hat{i} - \hat{j} + (3\lambda - 3)\hat{k}\)",
    r"\(\because \overrightarrow{AP} \cdot \vec{d} = 0 \Rightarrow 4\lambda + 2 + 9\lambda - 9 = 0 \Rightarrow 13\lambda = 7 \Rightarrow \lambda = \frac{7}{13}\)",
    r"\(\therefore P\left(\frac{40}{13}, 0, \frac{-31}{13}\right)\)",
    r"For B : \(P(2\lambda + 2, 0, 3\lambda - 4)\) lie on \(L_1\): \(\frac{2\lambda + 1}{3} = \frac{-1}{-1} = \frac{3\lambda - 3}{0}\) \(\therefore \lambda = 1\)",
    r"\(\therefore B(4, 0, -1)\)",
    r"\(\therefore (PB)^2 = \left(\frac{40}{13} - 4\right)^2 + (0)^2 + \left(\frac{-31}{13} + 1\right)^2 = \frac{144}{169} + 0 + \frac{324}{169} = \frac{468}{169}\)",
    r"\(\therefore 26\alpha(PB)^2 = 26 \times 3 \times \left(\frac{468}{13 \times 13}\right) = 2 \times 3 \times 36 = 6^3 = 216\)"))

at(14)

q(23, "Application of Integrals",
  p(r"Let the function \(f(x) = \begin{cases} -3ax^2 - 2, & x \lt 1 \\ a^2 + bx, & x \ge 1 \end{cases}\) be differentiable for \(x \in \mathbb{R}\), where \(a > 1\), \(b \in \mathbb{R}\). If the area of the region enclosed by \(y = f(x)\) and the line \(y = -20\) is \(\alpha + \beta\sqrt{3}\), \(\alpha, \beta \in \mathbb{Z}\), then the value of \(\alpha + \beta\) is ______."),
  [], {"value": 34, "tolerance": 0},
  p(r"\(\because f(1^+) = f(1^-)\): \(a^2 + b = -3a - 2\), \(a^2 + 3a + 2 + b = 0\) ...(i)",
    r"\(\because f'(x) = \begin{cases} -6ax; & x \lt 1 \\ b; & x > 1 \end{cases}\)",
    r"\(\because f'(1^+) = f'(1^-) \Rightarrow b = -6a\) ...(ii)",
    r"Put in (i): \(a^2 + 3a + 2 - 6a = 0 \Rightarrow a^2 - 3a + 2 = 0 \Rightarrow a = 1; a = 2\)",
    r"\(\because a > 1\), \(\therefore a = 2\), \(\therefore b = -12\)",
    r"\(\therefore f(x) = \begin{cases} -6x^2 - 2; & x \lt 1 \\ 4 - 12x; & x \ge 1 \end{cases}\)",
    r"\(4 - 12x = -20 \Rightarrow x = 2\)",
    r"\(-6x^2 - 2 = -20 \Rightarrow -6x^2 = -18 \Rightarrow x^2 = 3 \Rightarrow x = -\sqrt{3}\)",
    img(23, 15, (255, 118, 580, 400), "graph of y = f(x) above the line y = −20 from x = −√3 to x = 2"),
    r"\(\therefore\) required area \(= 20(1 + \sqrt{3}) - \int_{-\sqrt{3}}^{1} (6x^2 + 2)\,dx + \frac{1}{2} \times 12 \times 1\)",
    r"\(= 20 + 20\sqrt{3} - 2(1 + 3\sqrt{3}) - 2(1 + \sqrt{3}) + 6\)",
    r"\(= 20 + 20\sqrt{3} - 2 - 6\sqrt{3} - 2 - 2\sqrt{3} + 6 = 22 + 12\sqrt{3}\)",
    r"\(\therefore \alpha + \beta = 22 + 12 = 34\)"))

at(15)

q(24, "Vector Algebra",
  p(r"Let \(\vec{c}\) be the projection vector of \(\vec{b} = \lambda\hat{i} + 4\hat{k}\), \(\lambda > 0\), on the vector \(\vec{a} = \hat{i} + 2\hat{j} + 2\hat{k}\). If \(|\vec{a} + \vec{c}| = 7\), then the area of the parallelogram formed by the vectors \(\vec{b}\) and \(\vec{c}\) is ______."),
  [], {"value": 16, "tolerance": 0},
  p(r"\(\because \vec{c} = (\vec{b} \cdot \hat{a})\hat{a} = \frac{(\lambda + 8)}{3}\frac{\vec{a}}{3} = \frac{(\lambda + 8)\vec{a}}{9}\)",
    r"\(\because |\vec{a} + \vec{c}| = 7 \Rightarrow |\vec{a}|^2 + |\vec{c}|^2 + 2(\vec{a} \cdot \vec{c}) = 49\)",
    r"\(9 + \frac{(\lambda + 8)^2}{9} + 2(\lambda + 8) = 49\)",
    r"\(81 + (\lambda + 8)^2 + 18(\lambda + 8) = 9 \times 49\)",
    r"\((\lambda + 8)^2 + 18(\lambda + 8) = 9 \times 40\)",
    r"\(t^2 + 18t - 360 = 0 \Rightarrow t^2 + 30t - 12t - 360 = 0 \Rightarrow t(t + 30) - 12(t + 30) = 0 \Rightarrow t = 12; t = -30\)",
    r"\(\lambda + 8 = 12\); \(\lambda + 8 = -30\); \(\lambda = 4\) as \(\lambda > 0\)",
    r"\(\therefore \vec{b} = 4\hat{i} + 4\hat{k}\) and \(\vec{c} = \frac{4}{3}(\hat{i} + 2\hat{j} + 2\hat{k})\)",
    r"\(\Rightarrow |\vec{b}| = 4\sqrt{2}\) and \(|\vec{c}| = 4\) and \(\vec{b} \cdot \vec{c} = \frac{16}{3}(1 + 2) = 16\)",
    r"\(\because |\vec{b} \times \vec{c}|^2 = |\vec{b}|^2|\vec{c}|^2 - (\vec{b} \cdot \vec{c})^2 = (16 \times 2) \times 16 - 16^2 = 16^2 \times 1\)",
    r"\(\therefore |\vec{b} \times \vec{c}| = 16\)",
    r"\(\therefore\) Required Area = 16."))

at(16)

q(25, "Determinants",
  p(r"Let A be a square matrix of order 3 such that \(\det(A) = -2\) and \(\det(3\,\text{adj}(-6\,\text{adj}(3A))) = 2^{m+n} \cdot 3^{mn}\), \(m > n\). Then \(4m + 2n\) is equal to ______."),
  [], {"value": 34, "tolerance": 0},
  p(r"\(|3\,\text{adj}(-6(\text{adj}(3A)))|\)",
    r"\(= 3^3|\text{adj}(-6(\text{adj}(3A)))|\)",
    r"\(= 3^3|-6\,\text{adj}(3A)|^2\)",
    r"\(= 3^3 \times ((-6)^3)^2|\text{adj}(3A)|^2\)",
    r"\(= 3^9 \times 2^6|3A|^4\)",
    r"\(= 3^9 \times 2^6 \times 3^{12}|A|^4\)",
    r"\(= 3^{21} \times 2^6 \times 2^4 = 3^{21} \times 2^{10} = 2^{7+3} \cdot 3^{7 \times 3}\)",
    r"\(\therefore m = 7\) and \(n = 3\)",
    r"\(\therefore 4m + 2n = 28 + 6 = 34\)"))


paper.save()
