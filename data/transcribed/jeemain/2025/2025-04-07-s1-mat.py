"""7 Apr 2025 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-07-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Conic Sections",
  p(r"If for \(\theta \in \left[-\frac{\pi}{3}, 0\right]\), the points \((x, y) = \left(3\tan\left(\theta + \frac{\pi}{3}\right), 2\tan\left(\theta + \frac{\pi}{3}\right)\right)\) lie on \(xy + \alpha x + \beta y + \gamma = 0\), then \(\alpha^2 + \beta^2 + \gamma^2\) is equal to :"),
  opts("80", "75", "72", "96"),
  ["B"],
  p(r"\(x = 3\left(\frac{\tan\theta + \sqrt{3}}{1 - \sqrt{3}\tan\theta}\right) \Rightarrow \tan\theta = \frac{x - 3\sqrt{3}}{3 + \sqrt{3}x}\) ...(1)",
    r"\(y = 2\left(\frac{\tan\theta + \frac{1}{\sqrt{3}}}{1 - \frac{1}{\sqrt{3}}\tan\theta}\right) \Rightarrow 2\left(\frac{x - 3\sqrt{3}}{\sqrt{3} + x} + 1\right) = y\left(\sqrt{3} - \frac{x - 3\sqrt{3}}{\sqrt{3}(\sqrt{3} + x)}\right)\)",
    r"\(\Rightarrow xy - 2\sqrt{3}x + 3\sqrt{3}y - 6 = 0\)",
    r"\(\Rightarrow \alpha = -2\sqrt{3}, \beta = 3\sqrt{3}, \gamma = -6\)",
    r"So \(\sum \gamma^2 = 12 + 27 + 36 = 75\)"))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"Let the set of all values of \(p \in \mathbb{R}\), for which both the roots of the equation \(x^2 - (p + 2)x + (2p + 9) = 0\) are negative real numbers, be the interval \((\alpha, \beta]\). Then \(\beta - 2\alpha\) is equal to"),
  opts("9", "0", "20", "5"),
  ["D"],
  p(r"(i) \(D \ge 0 \Rightarrow (p + 2)^2 - 4(2p + 9) \ge 0 \Rightarrow (p - 8)(p + 4) \ge 0 \Rightarrow p \le -4\) or \(p \ge 8\).",
    r"(ii) Sum \(= p + 2 \lt 0 \Rightarrow p \lt -2\)",
    r"(iii) Product \(\gt 0 \Rightarrow 2p + 9 \gt 0 \Rightarrow p \gt -\frac{9}{2}\)",
    img(2, 2, (240, 835, 570, 995), "Number lines showing the intervals of p from the three conditions"),
    r"\(p \in \left(-\frac{9}{2}, -4\right]\)",
    r"So, \(\beta - 2\alpha = -4 + 9 = 5\)."))

q(3, "Application of Integrals",
  p(r"If the area of the region bounded by the curves \(y = 4 - \frac{x^2}{4}\) and \(y = \frac{x - 4}{2}\) is equal to \(\alpha\), then \(6\alpha\) equals"),
  opts("250", "210", "240", "220"),
  ["A"],
  p(img(3, 2, (170, 1130, 520, 1325), "Parabola y = 4 - x^2/4 and the line y = (x - 4)/2 meeting at (-6, -5) and (4, 0)"),
    r"\(\alpha = \text{Area} = \int_{-6}^{4}\left\lbrace\left(4 - \frac{x^2}{4}\right) - \left(\frac{x - 4}{2}\right)\right\rbrace dx \Rightarrow 6\alpha = 250\)"))

at(3)

q(4, "Permutations and Combinations",
  p(r"From a group of 7 batsmen and 6 bowlers, 10 players are to be chosen for a team, which should include atleast 4 batsmen and atleast 4 bowlers. One batsman and one bowler who are captain and vice-captain respectively of the team should be included. Then the total number of ways such a selection can be made, is"),
  opts("145", "135", "165", "155"),
  ["D"],
  p(r"7 Batsmen, 6 Bowlers",
    r"No. of ways \(= {}^6C_5 \cdot {}^5C_3 + {}^6C_4 \cdot {}^5C_4 + {}^6C_3 \cdot {}^5C_5\)",
    r"\(= 6 \times 10 + 15 \times 5 + 20 \times 1\)",
    r"\(= 155\)"))

q(5, "Sequences and Series",
  p(r"Let \(x_1, x_2, x_3, x_4\) be in a geometric progression. If 2, 7, 9, 5 are subtracted respectively from \(x_1, x_2, x_3, x_4\), then the resulting numbers are in an arithmetic progression. Then the value of \(\frac{1}{24}(x_1 x_2 x_3 x_4)\) is :"),
  opts("216", "18", "72", "36"),
  ["A"],
  p(r"Let \(x_1 = a, x_2 = ar, x_3 = ar^2, x_4 = ar^3\)",
    r"\(a - 2, ar - 7, ar^2 - 9, ar^3 - 5 \rightarrow\) A.P.",
    r"\(2(ar - 7) = a - 2 + ar^2 - 9 \Rightarrow ar^2 - 2ar + a = -14 + 11\) ...(1)",
    r"\(2(ar^2 - 9) = ar - 7 + ar^3 - 5 \Rightarrow ar^3 - 2ar^2 + ar = -18 + 12\) ...(2)",
    r"\((2)/(1) = \frac{r^3 - 2r^2 + r}{r^2 - 2r + 1} = \frac{-6}{-3} \Rightarrow r = 2\) & \(a = -3\)",
    r"So \(\frac{1}{24}x_1x_2x_3x_4 = \frac{1}{24} \times a^4 \cdot r^6 = \frac{1}{24} \times 81 \times 64 = 216\)"))

q(6, "Integrals",
  p(r"The integral \(\int_0^{\pi} \frac{(x + 3)\sin x}{1 + 3\cos^2 x}\,dx\) is equal to"),
  opts(r"\(\frac{\pi}{\sqrt{3}}(\pi + 1)\)", r"\(\frac{\pi}{2\sqrt{3}}(\pi + 4)\)", r"\(\frac{\pi}{\sqrt{3}}(\pi + 2)\)", r"\(\frac{\pi}{3\sqrt{3}}(\pi + 6)\)"),
  ["D"],
  p(r"\(I = \int_0^{\pi} \frac{(x + 3)\sin x}{1 + 3\cos^2 x}\,dx\) ...(1)",
    r"\(I = \int_0^{\pi} \frac{(\pi - x + 3)\sin x}{1 + 3\cos^2 x}\,dx\) ...(2)",
    r"put \(\cos x = t\), \(-\sin x\,dx = dt\)",
    r"(1) + (2) \(\Rightarrow 2I = \int_0^{\pi} \frac{(\pi + 6)\sin x}{1 + 3\cos^2 x}\,dx\)",
    r"\(\Rightarrow 2I = -\int_1^{-1} \frac{(\pi + 6)\,dt}{1 + 3t^2}\)",
    r"\(\Rightarrow I = \frac{\pi}{3\sqrt{3}}(\pi + 6)\)"))

at(4)

q(7, "Complex Numbers and Quadratic Equations",
  p(r"Among the statements",
    r"(S1) : The set \(\left\lbrace z \in \mathbb{C} - \lbrace -i\rbrace : |z| = 1\right.\) and \(\frac{z - i}{z + i}\) is purely real\(\left.\right\rbrace\) contains exactly two elements, and",
    r"(S2) : The set \(\left\lbrace z \in \mathbb{C} - \lbrace -1\rbrace : |z| = 1\right.\) and \(\frac{z - 1}{z + 1}\) is purely imaginary\(\left.\right\rbrace\) contains infinitely many elements."),
  opts("Only (S2) is correct", "Only (S1) is correct", "Both are correct", "Both are incorrect"),
  ["A"],
  p(r"S1 : \(\frac{z - i}{z + i} = \frac{\bar{z} + i}{\bar{z} - i}\)",
    r"\(\Rightarrow z + \bar{z} = 0\). So S1 is false",
    r"S2 : \(\frac{z - 1}{z + 1} + \frac{\bar{z} - 1}{\bar{z} + 1} = 0\)",
    r"\(\Rightarrow \frac{z - 1}{z + 1} + \frac{\frac{1}{z} - 1}{\frac{1}{z} + 1} = 0 \Rightarrow \frac{z - 1}{z + 1} + \frac{1 - z}{1 + z} = 0\)",
    r"\(\Rightarrow 0 = 0\). So S2 is correct."))

q(8, "Conic Sections",
  p(r"Let P be the parabola, whose focus is \((-2, 1)\) and directrix is \(2x + y + 2 = 0\). Then the sum of the ordinates of the points on P, whose abscissa is \(-2\), is"),
  opts(r"\(\frac{1}{4}\)", r"\(\frac{3}{2}\)", r"\(\frac{3}{4}\)", r"\(\frac{5}{2}\)"),
  ["B"],
  p(img(8, 4, (470, 690, 730, 925), "Parabola with focus S(-2, 1), directrix 2x + y + 2 = 0 and a point P(-2, y) on it"),
    r"\(PS = PM\)",
    r"\(\sqrt{0^2 + (y - 1)^2} = \frac{|-4 + y + 2|}{\sqrt{4 + 1}}\)",
    r"\(5(y - 1)^2 = (y - 2)^2\)",
    r"\(5y^2 + 5 - 10y = y^2 + 4 - 4y\)",
    r"\(4y^2 - 6y + 1 = 0\)",
    r"Sum \(= \frac{6}{4} = \frac{3}{2}\)"))

q(9, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution curve of the differential equation \(x(x^2 + e^x)\,dx + (e^x(x - 2)y - y^3)\,dx = 0\), \(x \gt 0\), passing through the point \((1, 0)\). Then \(y(2)\) is equal to"),
  opts(r"\(\frac{2}{2 - e^2}\)", r"\(\frac{4}{4 + e^2}\)", r"\(\frac{4}{4 - e^2}\)", r"\(\frac{2}{2 + e^2}\)"),
  ["B"],
  p(r"\(\frac{dy}{dx} + \frac{e^x(x - 2)}{x(x^2 + e^x)} \cdot y = \frac{x^2}{x^2 + e^x}\)",
    r"I.F. \(= e^{\int \frac{e^x(x - 2)}{x(x^2 + e^x)}dx} = e^{\int \frac{e^x\left(\frac{1}{x^2} - \frac{2}{x^3}\right)}{1 + \frac{e^x}{x^2}}dx}\)",
    r"\(= e^{\ln\left(1 + \frac{e^x}{x^2}\right)} = 1 + \frac{e^x}{x^2} = \frac{x^2 + e^x}{x^2}\)",
    r"So \(y\left(1 + \frac{e^x}{x^2}\right) = \int \frac{x^2}{x^2 + e^x} \cdot \frac{x^2 + e^x}{x^2}\,dx\)",
    r"\(\Rightarrow y\left(1 + \frac{e^x}{x^2}\right) = x + C\)",
    r"\((1, 0) \Rightarrow 0 = 1 + C \Rightarrow C = -1\)",
    r"So \(y = \frac{x - 1}{1 + \frac{e^x}{x^2}}\)",
    r"\(y(2) = \frac{1}{1 + \frac{e^2}{4}} = \frac{4}{4 + e^2}\)"))

at(5)

q(10, "Straight Lines",
  p(r"Let ABC be the triangle such that the equations of lines AB and AC be \(3y - x = 2\) and \(x + y = 2\), respectively, and the points B and C lie on x-axis. If P is the orthocentre of the triangle ABC, then the area of the triangle PBC is equal to"),
  opts("6", "8", "10", "4"),
  ["A"],
  p(img(10, 5, (170, 540, 500, 835), "Triangle ABC with A(1, 1), B(-2, 0), C(2, 0) and orthocentre H(1, a)"),
    r"\(\frac{\alpha - 0}{1 - (-2)} \times (-1) = -1 \Rightarrow \alpha = 3\). So \(H(1, 3)\)",
    r"Area of triangle \(BHC = \frac{1}{2} \times 4 \times 3 = 6\)"))

q(11, "Statistics",
  p(r"The mean and standard deviation of 100 observations are 40 and 5.1, respectively. By mistake one observation is taken as 50 instead of 40. If the correct mean and the correct standard deviation are \(\mu\) and \(\sigma\) respectively, then \(10(\mu + \sigma)\) is equal to"),
  opts("451", "447", "445", "449"),
  ["D"],
  p(r"\(\mu = \frac{100 \times 40 - 50 + 40}{100} = 39.9\)",
    r"\((5.1)^2 = \frac{\sum x_i^2}{100} - (\bar{x})^2\)",
    r"\(\sum x_i^2 = 100 \times 40^2 + 100 \times (5.1)^2 = 162601\)",
    r"\(\sigma^2 = \frac{\sum x_i^2 - 50^2 + 40^2}{100} - \mu^2 = 25\)",
    r"\(10(\mu + \sigma) = 10(39.9 + 5) = 449\)"))

at(6)

q(12, "Binomial Theorem",
  p(r"The remainder when \(\left((64)^{(64)}\right)^{(64)}\) is divided by 7 is equal to"),
  opts("1", "4", "3", "6"),
  ["A"],
  p(r"\(\left\lbrace(64)^{(64)}\right\rbrace^{64} = (64)^{64^2} = 64^n\)",
    r"\(= (1 + 63)^n = 1 + 63I\)",
    r"So remainder \(= 1\)"))

q(13, "Three Dimensional Geometry",
  p(r"Let the line L pass through \((1, 1, 1)\) and intersect the lines \(\frac{x - 1}{2} = \frac{y + 1}{3} = \frac{z - 1}{4}\) and \(\frac{x - 3}{1} = \frac{y - 4}{2} = \frac{z}{1}\). Then, which of the following points lies on the line L ?"),
  opts(r"\((4, 22, 7)\)", r"\((5, 4, 3)\)", r"\((7, 15, 13)\)", r"\((10, -29, -50)\)"),
  ["C"],
  p(img(13, 6, (500, 480, 1000, 650), "Line L through P(1, 1, 1) meeting the two given lines at B and C"),
    r"DRs of PB = DRs of PC",
    r"\(\Rightarrow \frac{2\lambda}{\mu + 2} = \frac{3\lambda - 2}{2\mu + 3} = \frac{4\lambda}{\mu - 1}\)",
    r"\(\mu - 1 = 2\mu + 4 \Rightarrow \mu = -5\)",
    r"DRs of BC \(\Rightarrow 3, 7, 6\)",
    r"L : \(\frac{x - 1}{3} = \frac{y - 1}{7} = \frac{z - 1}{6}\)",
    r"\((7, 15, 13)\) satisfies so 3<sup>rd</sup> option is correct."))

q(14, "Vector Algebra",
  p(r"Let the angle \(\theta\), \(0 \lt \theta \lt \frac{\pi}{2}\) between two unit vectors \(\hat{a}\) and \(\hat{b}\) be \(\sin^{-1}\left(\frac{\sqrt{65}}{9}\right)\). If the vector \(\vec{c} = 3\hat{a} + 6\hat{b} + 9(\hat{a} \times \hat{b})\), then the value of \(9(\vec{c} \cdot \hat{a}) - 3(\vec{c} \cdot \hat{b})\) is"),
  opts("31", "27", "29", "24"),
  ["C"],
  p(r"\(\vec{c} = 3\hat{a} + 6\hat{b} + 9(\hat{a} \times \hat{b})\)",
    r"\(\sin^{-1}\left(\frac{\sqrt{65}}{9}\right) = \theta \Rightarrow \cos\theta = \frac{4}{9}\)",
    r"\(9(\vec{c} \cdot \hat{a}) - 3(\vec{c} \cdot \hat{b}) = 9(3|\hat{a}|^2 + 6\hat{a} \cdot \hat{b}) - 3(3\hat{a} \cdot \hat{b} + 6|\hat{b}|^2)\)",
    r"\(= 9\left(3 + \frac{6 \cdot 4}{9}\right) - 3\left(\frac{3 \cdot 4}{9} + 6\right)\)",
    r"\(= 9 \times \frac{51}{9} - 3 \times \frac{22}{3} = 29\)"))

q(15, "Application of Derivatives",
  p(r"Let \(x = -1\) and \(x = 2\) be the critical points of the function \(f(x) = x^3 + ax^2 + b\log_e|x| + 1\), \(x \ne 0\). Let m and M respectively be the absolute minimum and the absolute maximum values of f in the interval \(\left[-2, -\frac{1}{2}\right]\). Then \(|M + m|\) is equal to (Take \(\log_e 2 = 0.7\)):"),
  opts("19.8", "20.9", "21.1", "22.1"),
  ["C"],
  p(r"\(f'(x) = 3x^2 + 2ax + \frac{b}{x}\)",
    r"\(f'(-1) = 3 - 2a - b = 0\)",
    r"and \(f'(2) = 12 + 4a + \frac{b}{2} = 0 \Rightarrow 24 + 4(3 - b) + b = 0\)",
    r"\(36 = 3b \Rightarrow b = 12\)",
    r"\(2a = 3 - 12 = -9 \Rightarrow a = -\frac{9}{2}\)",
    r"\(f'(x) = 3x^2 - 9x + \frac{12}{x} = \frac{3x^3 - 9x^2 + 12}{x}\)",
    r"\(= \frac{3}{x}(x^3 - 3x^2 + 4) = \frac{3}{x}(x + 1)(x - 2)(x - 2)\)",
    r"\(f'(x) = \frac{3}{x}(x + 1)(x - 2)^2\)",
    img(15, 7, (170, 495, 500, 680), "Sign scheme of f'(x) on the interval from -2 to -1/2"),
    r"\(f(-1) = -1 - \frac{9}{2} \times 1 + 12 \times 0 + 1 = -\frac{9}{2}\) \(\rightarrow\) Max",
    r"\(f(-2) = -8 - \frac{9}{2} \times 4 + 12\ln 2 + 1 = -7 - 18 + 12\ln 2 = -25 + 12\ln 2\) \(\rightarrow\) Min.",
    r"\(|M + m| = \left|-\frac{9}{2} - 25 + 12\ln 2\right| = \frac{59 - 24\ln 2}{2}\)"))

q(16, "Conic Sections",
  p(r"Let \(C_1\) be the circle in the third quadrant of radius 3, that touches both coordinate axes. Let \(C_2\) be the circle with centre \((1, 3)\) that touches \(C_1\) externally at the point \((\alpha, \beta)\). If \((\alpha - \beta)^2 = \frac{m}{n}\), \(\gcd(m, n) = 1\), then \(m + n\) is equal to"),
  opts("31", "13", "9", "22"),
  ["D"],
  p(r"\(PB = \sqrt{16 + 36} = \sqrt{52} = 2\sqrt{13}\)",
    img(16, 7, (185, 1092, 490, 1262), "Circle C1 with centre A(-3, 3) and circle C2 with centre B(1, 3) touching externally at P"),
    r"\(\alpha = \frac{3 - 3(2\sqrt{13} - 3)}{2\sqrt{13}}\), \(\beta = \frac{9 - 3(2\sqrt{13} - 3)}{2\sqrt{13}}\)",
    r"\((\beta - \alpha)^2 = \frac{36}{4 \times 13} = \frac{9}{13} = \frac{m}{n}\)",
    r"So \(m + n = 22\)"))

at(8)

q(17, "Limits and Derivatives",
  p(r"\(\lim_{x \to 0^+} \frac{\tan\left(5(x)^{\frac{1}{3}}\right)\log_e(1 + 3x^2)}{\left(\tan^{-1}3\sqrt{x}\right)^2\left(e^{5(x)^{\frac{4}{3}}} - 1\right)}\) is equal to"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{5}{3}\)", r"\(\frac{1}{15}\)", "1"),
  ["A"],
  p(r"\(\lim_{x \to 0^+} \frac{5x^{1/3} \cdot 3x^2}{\left(3\sqrt{x}\right)^2 \cdot 5x^{4/3}} = \lim_{x \to 0^+} \frac{1}{3} \cdot \frac{x^{7/3}}{x^{7/3}} = \frac{1}{3}\)"))

q(18, "Determinants",
  p(r"Let A be a \(3 \times 3\) matrix such that \(|\text{adj}(\text{adj}(\text{adj}A))| = 81\). If \(S = \left\lbrace n \in \mathbb{Z} : \left(|\text{adj}(\text{adj}A)|\right)^{\frac{(n-1)^2}{2}} = |A|^{(3n^2 - 5n - 4)}\right\rbrace\), then \(\sum_{n \in S} \left|A^{(n^2 + n)}\right|\) is equal to"),
  opts("732", "750", "820", "866"),
  ["A"],
  p(r"\(|\text{adj}(\text{adj}(\text{adj}(A)))| = |\text{adj}A|^4 = 81 \Rightarrow |A|^8 = 81 \Rightarrow |A| = \sqrt{3}\)",
    r"Now \(\left(|A|^4\right)^{\frac{(n-1)^2}{2}} = |A|^{3n^2 - 5n - 4}\)",
    r"\(\Rightarrow 2(n - 1)^2 = 3n^2 - 5n - 4\)",
    r"\(\Rightarrow n = 3, -2\)",
    r"\(\sum_{n \in S} |A|^{n^2 + n} = |A|^{12} + |A|^2 = 3^6 + 3 = 732\)"))

q(19, "Three Dimensional Geometry",
  p(r"If the shortest distance between the lines \(\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}\) and \(\frac{x}{1} = \frac{y}{\alpha} = \frac{z - 5}{1}\) is \(\frac{5}{\sqrt{6}}\), then the sum of all possible values of \(\alpha\) is"),
  opts(r"\(-\frac{3}{2}\)", r"\(\frac{3}{2}\)", "-3", "3"),
  ["C"],
  p(img(19, 8, (170, 945, 450, 1100), "Two lines: through A(1, 2, 3) with direction 2, 3, 4 and through B(0, 0, 5) with direction 1, a, 1"),
    r"\((2\hat{i} + 3\hat{j} + 4\hat{k}) \times (\hat{i} + \alpha\hat{j} + \hat{k}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 4 \\ 1 & \alpha & 1 \end{vmatrix} = \hat{i}(3 - 4\alpha) - \hat{j}(-2) + \hat{k}(2\alpha - 3)\)",
    r"S.D. \(= \left|\frac{(\hat{i} + 2\hat{j} - 2\hat{k}) \cdot \left((3 - 4\alpha)\hat{i} + 2\hat{j} + (2\alpha - 3)\hat{k}\right)}{\left|(3 - 4\alpha)\hat{i} + 2\hat{j} + (2\alpha - 3)\hat{k}\right|}\right| = \frac{5}{\sqrt{6}}\)",
    r"\(\Rightarrow 116\alpha^2 + 348\alpha - 164 = 0\)",
    r"\(\Rightarrow \alpha_1 + \alpha_2 = \frac{-348}{116} = -3\)"))

at(9)

q(20, "Determinants",
  p(r"Let the system of equations :",
    r"\(2x + 3y + 5z = 9\),",
    r"\(7x + 3y - 2z = 8\),",
    r"\(12x + 3y - (4 + \lambda)z = 16 - \mu\),",
    r"have infinitely many solutions. Then the radius of the circle centred at \((\lambda, \mu)\) and touching the line \(4x = 3y\) is"),
  opts("7", r"\(\frac{17}{5}\)", r"\(\frac{7}{5}\)", r"\(\frac{21}{5}\)"),
  ["C"],
  p(r"\(D = \begin{vmatrix} 2 & 3 & 5 \\ 7 & 3 & -2 \\ 12 & 3 & -(\lambda + 4) \end{vmatrix} = 0 \Rightarrow \lambda = 5\)",
    r"Now \(D_x = \begin{vmatrix} 9 & 3 & 5 \\ 8 & 3 & -2 \\ 16 - \mu & 3 & -9 \end{vmatrix} = 0 \Rightarrow \mu = 9\)",
    r"So centre of circle \((5, 9)\)",
    r"So \(r = \frac{|20 - 27|}{\sqrt{4^2 + 3^2}} = \frac{7}{5}\)"))

q(21, "Permutations and Combinations",
  p(r"For \(n \ge 2\), let \(S_n\) denote the set of all subsets of \(\lbrace 1, 2, \ldots, n\rbrace\) with <b>no</b> two consecutive numbers. For example \(\lbrace 1, 3, 5\rbrace \in S_6\), but \(\lbrace 1, 2, 4\rbrace \notin S_6\). Then \(n(S_5)\) is equal to ________."),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\(n(S_n)\) with r elements such that no two of them are consecutive \(= {}^{n-r+1}C_r\)",
    r"\(n(S_5) = \sum_{r=0}^{3} {}^{6-r}C_r = {}^6C_0 + {}^5C_1 + {}^4C_2 + {}^3C_3\)",
    r"\(= 1 + 5 + 6 + 1 = 13\)"))

q(22, "Conic Sections",
  p(r"Consider the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) having one of its focus at \(P(-3, 0)\). If the latus rectum through its other focus subtends a right angle at P and \(a^2b^2 = \alpha\sqrt{2} - \beta\), \(\alpha, \beta \in \mathbb{N}\), then \(\alpha + \beta\) is ________."),
  [],
  {"value": 1944, "tolerance": 0},
  p(img(22, 9, (170, 985, 530, 1180), "Hyperbola with foci P(-3, 0) and P'(3, 0); the latus rectum AB through P' subtends a right angle at P"),
    r"\(2ae = \frac{AB}{2} \Rightarrow 4 \times 3 = \frac{2b^2}{a}\)",
    r"\(b^2 = 6a\) also \(a^2 + b^2 = 9 \Rightarrow a^2 + 6a - 9 = 0\)",
    r"\(\Rightarrow a = -3\left(1 \pm \sqrt{2}\right)\)",
    r"\(a^2b^2 = a^2 \cdot 6a = 6a^3 = 6\left(135\sqrt{2} - 189\right)\)",
    r"\(\Rightarrow \alpha + \beta = 810 + 1134 = 1944\)"))

at(10)

q(23, "Relations and Functions",
  p(r"The number of relations on the set \(A = \lbrace 1, 2, 3\rbrace\), containing at most 6 elements including \((1, 2)\), which are reflexive and transitive but not symmetric, is ________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(A = \lbrace 1, 2, 3\rbrace \Rightarrow n(A \times A) = 9\)",
    r"first \((1, 1), (2, 2), (3, 3), (1, 2)\) must \(\in R\)",
    r"Remaining elements \((1, 3), (2, 1), (2, 3), (3, 1), (3, 2)\)",
    r"C - I : R contains exactly 4 elements = 1",
    r"C - II : R contains exactly 5 elements = 2, \((1, 3)\) or \((3, 2)\)",
    r"C - III : R contains exactly 6 elements = 3 ways. \(((2, 3), (1, 3))\) or \(((1, 3), (3, 2))\) or \(((3, 1), (3, 2))\)",
    r"Ans : 6"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: 6)",
  note="Resonance prints both: Reso answer 6 and NTA answer 5. NTA's answer (5) is used; Resonance's own working gives 6.")

q(24, "Matrices",
  p(r"The number of singular matrices of order 2, whose elements are from the set \(\lbrace 2, 3, 6, 9\rbrace\), is ________."),
  [],
  {"value": 36, "tolerance": 0},
  p(r"\(\left|\begin{bmatrix} a & b \\ c & d \end{bmatrix}\right| = 0 \Rightarrow ad = bc\)",
    r"<table><tr><th>Case</th><th>ad</th><th>bc</th><th>Ways</th></tr>"
    r"<tr><td>C-I</td><td>4</td><td>4</td><td>1</td></tr>"
    r"<tr><td></td><td>9</td><td>9</td><td>1</td></tr>"
    r"<tr><td></td><td>36</td><td>36</td><td>1</td></tr>"
    r"<tr><td></td><td>81</td><td>81</td><td>1</td></tr>"
    r"<tr><td>C-II</td><td>6</td><td>6</td><td>4</td></tr>"
    r"<tr><td></td><td>12</td><td>12</td><td>4</td></tr>"
    r"<tr><td></td><td>18</td><td>18</td><td>4 + 4 + 4 + 4 = 16</td></tr>"
    r"<tr><td></td><td>27</td><td>27</td><td>4</td></tr>"
    r"<tr><td></td><td>54</td><td>54</td><td>4</td></tr></table>",
    r"For \(ad = bc = 18\):",
    r"<table><tr><th>a</th><th>d</th><th>b</th><th>c</th><th>Ways</th></tr>"
    r"<tr><td>2</td><td>9</td><td>2</td><td>9</td><td>4</td></tr>"
    r"<tr><td>2</td><td>9</td><td>3</td><td>6</td><td>4</td></tr>"
    r"<tr><td>3</td><td>6</td><td>2</td><td>9</td><td>4</td></tr>"
    r"<tr><td>3</td><td>6</td><td>3</td><td>6</td><td>4</td></tr></table>",
    r"\(= 4 + 8 \times 4 = 36\)"))

q(25, "Continuity and Differentiability",
  p(r"The number of points of discontinuity of the function \(f(x) = \left[\frac{x^2}{2}\right] - [\sqrt{x}]\), \(x \in [0, 4]\), where \([\cdot]\) denotes the greatest integer function, is ________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(0 \le x^2 \le 16 \Rightarrow 0 \le \frac{x^2}{2} \le 8\)",
    r"\(x^2 = 0, 2, 4, 6, 8, 10, 12, 14, 16\)",
    r"\(x = 0, \sqrt{2}, 2, \sqrt{6}, 2\sqrt{2}, \sqrt{10}, 2\sqrt{3}, \sqrt{14}, 4\)",
    r"\(\frac{x^2}{2} = 0, 1, 2, 3, 4, 5, 6, 7, 8 \rightarrow\) 8 points.",
    r"\(0 \le \sqrt{x} \le 2\)",
    r"\(\sqrt{x} = 0, 1, 2 \rightarrow\) 2 points. \(x = 0, 1, 4\)",
    r"\(f(4) = 8 - 2 = 6\)",
    r"\(f(4^-) = 7 - 1 = 6\)",
    r"Total points \(= 8 + 2 - 2 = 8\) points."))

paper.save()
