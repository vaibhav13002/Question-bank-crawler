"""6 Apr 2024 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-06-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(23)

q(61, "Sequences and Series",
  p(r"Let ABC be an equilateral triangle. A new triangle is formed by joining the middle points of all sides of the triangle ABC and the same process is repeated infinitely many times. If P is the sum of perimeters and Q be the sum of areas of all the triangles formed in this process, then :"),
  opts(r"\(P^2 = 36\sqrt{3}\,Q\)", r"\(P^2 = 6\sqrt{3}\,Q\)", r"\(P = 36\sqrt{3}\,Q^2\)", r"\(P^2 = 72\sqrt{3}\,Q\)"),
  ["A"],
  p(img(61, 23, (190, 835, 370, 1005), "Equilateral triangle of side a with the triangle formed by joining the midpoints of its sides drawn inside it; each small side is marked a/2"),
    r"Area of first \(\Delta = \dfrac{\sqrt{3}a^2}{4}\)",
    r"Area of second \(\Delta = \dfrac{\sqrt{3}a^2}{4} \cdot \dfrac{1}{4} = \dfrac{\sqrt{3}a^2}{16}\)",
    r"Area of third \(\Delta = \dfrac{\sqrt{3}a^2}{64}\)",
    r"Sum of area \(= \dfrac{\sqrt{3}a^2}{4}\left(1 + \dfrac{1}{4} + \dfrac{1}{16} + \ldots\right)\)",
    r"\(Q = \dfrac{\sqrt{3}a^2}{4} \cdot \dfrac{1}{\dfrac{3}{4}} = \dfrac{a^2}{\sqrt{3}}\)",
    r"perimeter of \(1^{\text{st}}\ \Delta = 3a\)",
    r"perimeter of \(2^{\text{nd}}\ \Delta = \dfrac{3a}{2}\)",
    r"perimeter of \(3^{\text{rd}}\ \Delta = \dfrac{3a}{4}\)",
    r"\(P = 3a\left(1 + \dfrac{1}{2} + \dfrac{1}{4} + \ldots\right)\)",
    r"\(P = 3a \cdot 2 = 6a\)",
    r"\(a = \dfrac{P}{6}\)",
    r"\(Q = \dfrac{1}{\sqrt{3}} \cdot \dfrac{P^2}{36}\)",
    r"\(P^2 = 36\sqrt{3}\,Q\)"))

at(24)

q(62, "Relations and Functions",
  p(r"Let \(A = \{1, 2, 3, 4, 5\}\). Let R be a relation on A defined by xRy if and only if \(4x \le 5y\). Let m be the number of elements in R and n be the minimum number of elements from \(A \times A\) that are required to be added to R to make it a symmetric relation. Then \(m + n\) is equal to:"),
  opts("24", "23", "25", "26"),
  ["C"],
  p(r"Given : \(4x \le 5y\)",
    "then",
    r"\(R = \{(1,1),(1,2),(1,3),(1,4),(1,5),(2,2),(2,3),(2,4),(2,5),(3,3),(3,4),(3,5),(4,4),(4,5),(5,4),(5,5)\}\)",
    r"i.e. 16 elements.",
    r"i.e. \(m = 16\)",
    "Now to make R a symmetric relation add",
    r"\(\{(2,1),(3,2),(4,3),(3,1),(4,2),(5,3),(4,1),(5,2),(5,1)\}\)",
    r"i.e. \(n = 9\)",
    r"So \(m + n = 25\)"))

q(63, "Probability",
  p("If three letters can be posted to any one of the 5 different addresses, then the probability that the three letters are posted to exactly two addresses is:"),
  opts(r"\(\dfrac{12}{25}\)", r"\(\dfrac{18}{25}\)", r"\(\dfrac{4}{25}\)", r"\(\dfrac{6}{25}\)"),
  ["A"],
  p(r"Total methods \(= 5^3\)",
    r"favourable \(= {}^5C_2\,(2^3 - 2) = 60\)",
    r"probability \(= \dfrac{60}{125} = \dfrac{12}{25}\)"))

q(64, "Differential Equations",
  p(r"Suppose the solution of the differential equation \(\dfrac{dy}{dx} = \dfrac{(2 + \alpha)x - \beta y + 2}{\beta x - 2\alpha y - (\beta y - 4\alpha)}\) represents a circle passing through origin. Then the radius of this circle is :"),
  opts(r"\(\sqrt{17}\)", r"\(\dfrac{1}{2}\)", r"\(\dfrac{\sqrt{17}}{2}\)", "2"),
  ["C"],
  p(r"\(\dfrac{dy}{dx} = \dfrac{(2 + \alpha)x - \beta y + 2}{\beta x - y(2\alpha + \beta) + 4\alpha}\)",
    r"\(\beta x\,dy - (2\alpha + \beta)y\,dy + 4\alpha\,dy = (2 + \alpha)x\,dx - \beta y\,dx + 2\,dx\)",
    r"\(\beta(x\,dy + y\,dx) - (2\alpha + \beta)y\,dy + 4\alpha\,dy = (2 + \alpha)x\,dx + 2\,dx\)",
    r"\(\beta xy - \dfrac{(2\alpha + \beta)y^2}{2} + 4\alpha y = \dfrac{(2 + \alpha)x^2}{2} + 2x\)",
    r"\(\Rightarrow \beta = 0\) for this to be circle",
    r"\((2 + \alpha)\dfrac{x^2}{2} + \alpha y^2 + 2x - 4\alpha y = 0\)",
    r"coeff. of \(x^2 = y^2\): \(\dfrac{2 + \alpha}{2} = \alpha\)",
    r"\(\Rightarrow \alpha = 2\)",
    r"i.e. \(2x^2 + 2y^2 + 2x - 8y = 0\)",
    r"\(x^2 + y^2 + x - 4y = 0\)",
    r"radius \(= \sqrt{\dfrac{1}{4} + 4} = \dfrac{\sqrt{17}}{2}\)"),
  note="The question prints the last term of the denominator as (βγ − 4α); read as (βy − 4α), which is what the printed solution uses.")

at(25)

q(65, "Conic Sections",
  p(r"If the locus of the point, whose distances from the point \((2, 1)\) and \((1, 3)\) are in the ratio \(5 : 4\), is \(ax^2 + by^2 + cxy + dx + ey + 170 = 0\), then the value of \(a^2 + 2b + 3c + 4d + e\) is equal to:"),
  opts("5", r"\(-27\)", "37", "437"),
  ["C"],
  p(r"let \(P(x, y)\)",
    r"\(\dfrac{(x - 2)^2 + (y - 1)^2}{(x - 1)^2 + (y - 3)^2} = \dfrac{25}{16}\)",
    r"\(9x^2 + 9y^2 + 14x - 118y + 170 = 0\)",
    r"\(a^2 + 2b + 3c + 4d + e\)",
    r"\(= 81 + 18 + 0 + 56 - 118\)",
    r"\(= 155 - 118\)",
    r"\(= 37\)"))

q(66, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{n \to \infty} \dfrac{(1^2 - 1)(n - 1) + (2^2 - 2)(n - 2) + \ldots + ((n - 1)^2 - (n - 1)) \cdot 1}{(1^3 + 2^3 + \ldots + n^3) - (1^2 + 2^2 + \ldots + n^2)}\) is equal to"),
  opts(r"\(\dfrac{2}{3}\)", r"\(\dfrac{1}{3}\)", r"\(\dfrac{3}{4}\)", r"\(\dfrac{1}{2}\)"),
  ["B"],
  p(r"\(\displaystyle\lim_{n \to \infty} \dfrac{\sum_{r=1}^{n-1} (r^2 - r)(n - r)}{\sum_{r=1}^{n} r^3 - \sum_{r=1}^{n} r^2}\)",
    r"\(\displaystyle\lim_{n \to \infty} \dfrac{\sum_{r=1}^{n-1} \left(-r^3 + r^2(n + 1) - nr\right)}{\left(\dfrac{n(n + 1)}{2}\right)^2 - \dfrac{n(n + 1)(2n + 1)}{6}}\)",
    r"\(\displaystyle\lim_{n \to \infty} \dfrac{-\left(\dfrac{(n - 1)n}{2}\right)^2 + \dfrac{(n + 1)(n - 1)n(2n - 1)}{6} - \dfrac{n^2(n - 1)}{2}}{\dfrac{n(n + 1)}{2}\left(\dfrac{n(n + 1)}{2} - \dfrac{2n + 1}{3}\right)}\)",
    r"\(\displaystyle\lim_{n \to \infty} \dfrac{\dfrac{n(n - 1)}{2}\left(\dfrac{-n(n - 1)}{2} + \dfrac{(n + 1)(2n - 1)}{3} - n\right)}{\dfrac{n(n + 1)}{2} \cdot \dfrac{3n^2 + 3n - 4n - 2}{6}}\)",
    r"\(\displaystyle\lim_{n \to \infty} \dfrac{(n - 1)\left(-3n^2 + 3n + 2(2n^2 + n - 1) - 6\right)}{(n + 1)(3n^2 - n - 2)}\)",
    r"\(\displaystyle\lim_{n \to \infty} \dfrac{(n - 1)(n^2 + 5n - 8)}{(n + 1)(3n^2 - n - 2)} = \dfrac{1}{3}\)"),
  note="The printed working omits the minus sign before the first term of the numerator (it is -Σr³); restored here.")

at(26)

q(67, "Permutations and Combinations",
  p(r"Let \(0 \le r \le n\). If \({}^{n+1}C_{r+1} : {}^{n}C_r : {}^{n-1}C_{r-1} = 55 : 35 : 21\), then \(2n + 5r\) is equal to:"),
  opts("60", "62", "50", "55"),
  ["C"],
  p(r"\(\dfrac{{}^{n+1}C_{r+1}}{{}^{n}C_r} = \dfrac{55}{35}\)",
    r"\(\dfrac{(n + 1)!}{(r + 1)!\,(n - r)!} \times \dfrac{r!\,(n - r)!}{n!} = \dfrac{11}{7}\)",
    r"\(\dfrac{n + 1}{r + 1} = \dfrac{11}{7}\)",
    r"\(7n = 4 + 11r\)",
    r"\(\dfrac{{}^{n}C_r}{{}^{n-1}C_{r-1}} = \dfrac{35}{21}\)",
    r"\(\dfrac{n!}{r!\,(n - r)!} \times \dfrac{(r - 1)!\,(n - r)!}{(n - 1)!} = \dfrac{5}{3}\)",
    r"\(\dfrac{n}{r} = \dfrac{5}{3}\)",
    r"\(3n = 5r\)",
    r"By solving \(r = 6,\ n = 10\)",
    r"\(2n + 5r = 50\)"))

q(68, "Sequences and Series",
  p("A software company sets up m number of computer systems to finish an assignment in 17 days. If 4 computer systems crashed on the start of the second day, 4 more computer systems crashed on the start of the third day and so on, then it took 8 more days to finish the assignment. The value of m is equal to :"),
  opts("125", "150", "180", "160"),
  ["B"],
  p(r"\(17m = m + (m - 4) + (m - 4 \times 2) + \ldots + (m - 4 \times 24)\)",
    r"\(17m = 25m - 4(1 + 2 + \ldots + 24)\)",
    r"\(8m = \dfrac{4 \cdot 24 \cdot 25}{2} = 1200\)",
    r"\(m = 150\)"),
  note="The printed working ends '8m = 4·24·25/2 = 150'; 4·24·25/2 is 1200, so m = 150 (the key is unaffected).")

at(27)

q(69, "Complex Numbers and Quadratic Equations",
  p(r"If \(z_1, z_2\) are two distinct complex numbers such that \(\left|\dfrac{z_1 - 2z_2}{\dfrac{1}{2} - z_1\bar{z}_2}\right| = 2\), then"),
  opts(r"either \(z_1\) lies on a circle of radius 1 or \(z_2\) lies on a circle of radius \(\dfrac{1}{2}\)",
       r"either \(z_1\) lies on a circle of radius \(\dfrac{1}{2}\) or \(z_2\) lies on a circle of radius 1.",
       r"\(z_1\) lies on a circle of radius \(\dfrac{1}{2}\) and \(z_2\) lies on a circle of radius 1.",
       r"both \(z_1\) and \(z_2\) lie on the same circle."),
  ["A"],
  p(r"\(\dfrac{z_1 - 2z_2}{\dfrac{1}{2} - z_1\bar{z}_2} \times \dfrac{\bar{z}_1 - 2\bar{z}_2}{\dfrac{1}{2} - \bar{z}_1 z_2} = 4\)",
    r"\(|z_1|^2 - 2z_1\bar{z}_2 - 2\bar{z}_1 z_2 + 4|z_2|^2 = 4\left(\dfrac{1}{4} - \dfrac{\bar{z}_1 z_2}{2} - \dfrac{z_1\bar{z}_2}{2} + |z_1|^2|z_2|^2\right)\)",
    r"\(z_1\bar{z}_1 + 2z_2 \cdot 2\bar{z}_2 - z_1\bar{z}_1\,2z_2\,2\bar{z}_2 - 1 = 0\)",
    r"\((z_1\bar{z}_1 - 1)(1 - 2z_2 \cdot 2\bar{z}_2) = 0\)",
    r"\((|z_1|^2 - 1)(|2z_2|^2 - 1) = 0\)"),
  note="The printed working has small typos (a missing minus sign in the second line, z instead of z₁ in the factorisation); written here as intended.")

q(70, "Application of Derivatives",
  p(r"If the function \(f(x) = \left(\dfrac{1}{x}\right)^{2x}\); \(x \gt 0\) attains the maximum value at \(x = \dfrac{1}{e}\) then:"),
  opts(r"\(e^{\pi} \lt \pi^{e}\)", r"\(e^{2\pi} \lt (2\pi)^{e}\)", r"\(e^{\pi} \gt \pi^{e}\)", r"\((2e)^{\pi} \gt \pi^{(2e)}\)"),
  ["C"],
  p(r"Let \(y = \left(\dfrac{1}{x}\right)^{2x}\)",
    r"\(\ln y = 2x \ln\left(\dfrac{1}{x}\right)\)",
    r"\(\ln y = -2x \ln x\)",
    r"\(\dfrac{1}{y}\dfrac{dy}{dx} = -2(1 + \ln x)\)",
    r"for \(x \gt \dfrac{1}{e}\), \(f\) is decreasing",
    r"so, \(e \lt \pi\)",
    r"\(\left(\dfrac{1}{e}\right)^{2e} \gt \left(\dfrac{1}{\pi}\right)^{2\pi}\)",
    r"\(e^{\pi} \gt \pi^{e}\)"))

at(28)

q(71, "Vector Algebra",
  p(r"Let \(\vec{a} = 6\hat{i} + \hat{j} - \hat{k}\) and \(\vec{b} = \hat{i} + \hat{j}\). If \(\vec{c}\) is a vector such that \(|\vec{c}| \ge 6\), \(\vec{a} \cdot \vec{c} = 6|\vec{c}|\), \(|\vec{c} - \vec{a}| = 2\sqrt{2}\) and the angle between \(\vec{a} \times \vec{b}\) and \(\vec{c}\) is \(60^\circ\), then \(|(\vec{a} \times \vec{b}) \times \vec{c}|\) is equal to:"),
  opts(r"\(\dfrac{9}{2}\left(6 - \sqrt{6}\right)\)", r"\(\dfrac{3}{2}\sqrt{3}\)", r"\(\dfrac{3}{2}\sqrt{6}\)", r"\(\dfrac{9}{2}\left(6 + \sqrt{6}\right)\)"),
  ["D"],
  p(r"\(|(\vec{a} \times \vec{b}) \times \vec{c}| = |\vec{a} \times \vec{b}|\,|\vec{c}|\,\dfrac{\sqrt{3}}{2}\)",
    r"\(|\vec{c} - \vec{a}| = 2\sqrt{2}\)",
    r"\(|\vec{c}|^2 + |\vec{a}|^2 - 2\vec{c} \cdot \vec{a} = 8\)",
    r"\(|c|^2 + 38 - 12|c| = 8\)",
    r"\(|c|^2 - 12|c| + 30 = 0\)",
    r"\(|c| = \dfrac{12 \pm \sqrt{144 - 120}}{2} = \dfrac{12 \pm 2\sqrt{6}}{2}\)",
    r"\(|c| = 6 + \sqrt{6}\)",
    r"\(\vec{a} \times \vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 6 & 1 & -1 \\ 1 & 1 & 0 \end{vmatrix} = \hat{i} - \hat{j} + 5\hat{k}\)",
    r"\(|\vec{a} \times \vec{b}| = \sqrt{27}\)",
    r"\(|(\vec{a} \times \vec{b}) \times \vec{c}| = \sqrt{27}\left(6 + \sqrt{6}\right)\dfrac{\sqrt{3}}{2} = \dfrac{9}{2}\left(6 + \sqrt{6}\right)\)"))

q(72, "Permutations and Combinations",
  p(r"If all the words with or without meaning made using all the letters of the word &quot;NAGPUR&quot; are arranged as in a dictionary, then the word at \(315^{\text{th}}\) position in this arrangement is :"),
  opts("NRAGUP", "NRAGPU", "NRAPGU", "NRAPUG"),
  ["C"],
  p("NAGPUR",
    r"A \(\to 5! = 120\)",
    r"G \(\to 5! = 120\) (total 240)",
    r"NA \(\to 4! = 24\) (total 264)",
    r"NG \(\to 4! = 24\) (total 288)",
    r"NP \(\to 4! = 24\) (total 312)",
    "NRAGPU = 1 (313)",
    "NRAGUP (314)",
    "NRAPGU (315)"))

at(29)

q(73, "Continuity and Differentiability",
  p(r"Suppose for a differentiable function h, \(h(0) = 0\), \(h(1) = 1\) and \(h'(0) = h'(1) = 2\). If \(g(x) = h(e^x)\,e^{h(x)}\), then \(g'(0)\) is equal to:"),
  opts("5", "3", "8", "4"),
  ["D"],
  p(r"\(g(x) = h(e^x) \cdot e^{h(x)}\)",
    r"\(g'(x) = h(e^x) \cdot e^{h(x)} \cdot h'(x) + e^{h(x)} h'(e^x) \cdot e^x\)",
    r"\(g'(0) = h(1)\,e^{h(0)}\,h'(0) + e^{h(0)}\,h'(1)\)",
    r"\(= 2 + 2 = 4\)"))

q(74, "Three Dimensional Geometry",
  p(r"Let \(P(\alpha, \beta, \gamma)\) be the image of the point \(Q(3, -3, 1)\) in the line \(\dfrac{x - 0}{1} = \dfrac{y - 3}{1} = \dfrac{z - 1}{-1}\) and R be the point \((2, 5, -1)\). If the area of the triangle PQR is \(\lambda\) and \(\lambda^2 = 14K\), then K is equal to:"),
  opts("36", "72", "18", "81"),
  ["D"],
  p(img(74, 29, (205, 500, 490, 710), "Point R(2, 5, -1) on the line, with Q(3, -3, 1) above it and its image P(alpha, beta, gamma) below it; QP is perpendicular to the line at S, RQ = root 69 and the angle QRS is theta"),
    r"\(RQ = \sqrt{1 + 64 + 4} = \sqrt{69}\)",
    r"\(\overrightarrow{RQ} = \hat{i} - 8\hat{j} + 2\hat{k}\)",
    r"\(\overrightarrow{RS} = \hat{i} + \hat{j} - \hat{k}\)",
    r"\(\cos\theta = \dfrac{\overrightarrow{RQ} \cdot \overrightarrow{RS}}{|\overrightarrow{RQ}||\overrightarrow{RS}|} = \left|\dfrac{1 - 8 - 2}{\sqrt{69}\sqrt{3}}\right| = \dfrac{9}{3\sqrt{23}}\)",
    r"\(\cos\theta = \dfrac{3}{\sqrt{23}} = \dfrac{RS}{RQ} = \dfrac{RS}{\sqrt{69}}\)",
    r"\(RS = 3\sqrt{3}\)",
    r"\(\sin\theta = \dfrac{\sqrt{14}}{\sqrt{23}} = \dfrac{QS}{\sqrt{69}}\)",
    r"\(QS = \sqrt{42}\)",
    r"area \(= \dfrac{1}{2} \cdot 2QS \cdot RS = \sqrt{42} \cdot 3\sqrt{3}\)",
    r"\(\lambda = 9\sqrt{14}\)",
    r"\(\lambda^2 = 81 \cdot 14 = 14K\)",
    r"\(K = 81\)"))

q(75, "Straight Lines",
  p(r"If \(P(6, 1)\) be the orthocentre of the triangle whose vertices are \(A(5, -2)\), \(B(8, 3)\) and \(C(h, k)\), then the point C lies on the circle."),
  opts(r"\(x^2 + y^2 - 65 = 0\)", r"\(x^2 + y^2 - 74 = 0\)", r"\(x^2 + y^2 - 61 = 0\)", r"\(x^2 + y^2 - 52 = 0\)"),
  ["A"],
  p(img(75, 30, (190, 110, 440, 300), "Triangle ABC with A(5, -2) at the top, B(8, 3) bottom left and C(h, k) bottom right; the altitudes AD, BE and CF meet at the orthocentre P(6, 1)"),
    r"Slope of \(AD = 3\)",
    r"Slope of \(BC = -\dfrac{1}{3}\)",
    r"equation of \(BC = 3y + x - 17 = 0\)",
    r"slope of \(BE = 1\)",
    r"Slope of \(AC = -1\)",
    r"equation of AC is \(x + y - 3 = 0\)",
    r"point C is \((-4, 7)\)"))

at(30)

q(76, "Relations and Functions",
  p(r"Let \(f(x) = \dfrac{1}{7 - \sin 5x}\) be a function defined on R. Then the range of the function \(f(x)\) is equal to:"),
  opts(r"\(\left[\dfrac{1}{8}, \dfrac{1}{5}\right]\)", r"\(\left[\dfrac{1}{7}, \dfrac{1}{6}\right]\)", r"\(\left[\dfrac{1}{7}, \dfrac{1}{5}\right]\)", r"\(\left[\dfrac{1}{8}, \dfrac{1}{6}\right]\)"),
  ["D"],
  p(r"\(\sin 5x \in [-1, 1]\)",
    r"\(-\sin 5x \in [-1, 1]\)",
    r"\(7 - \sin 5x \in [6, 8]\)",
    r"\(\dfrac{1}{7 - \sin 5x} \in \left[\dfrac{1}{8}, \dfrac{1}{6}\right]\)"))

q(77, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} + \hat{j} - \hat{k}\), \(\vec{b} = \left(\left(\vec{a} \times (\hat{i} + \hat{j})\right) \times \hat{i}\right) \times \hat{i}\). Then the square of the projection of \(\vec{a}\) on \(\vec{b}\) is :"),
  opts(r"\(\dfrac{1}{5}\)", "2", r"\(\dfrac{1}{3}\)", r"\(\dfrac{2}{3}\)"),
  ["B"],
  p(r"\(\vec{a} \times (\hat{i} + \hat{j}) = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -1 \\ 1 & 1 & 0 \end{vmatrix} = \hat{i} - \hat{j} + \hat{k}\)",
    r"\(\left(\vec{a} \times (\hat{i} + \hat{j})\right) \times \hat{i} = \hat{k} + \hat{j}\)",
    r"\(\left(\left(\vec{a} \times (\hat{i} + \hat{j})\right) \times \hat{i}\right) \times \hat{i} = \hat{j} - \hat{k}\)",
    r"projection of \(\vec{a}\) on \(\hat{b} = \dfrac{\vec{a} \cdot \vec{b}}{|\vec{b}|}\)",
    r"\(= \dfrac{1 + 1}{\sqrt{2}} = \sqrt{2}\)"),
  note="The printed working writes (i × j) in place of (i + j) in the second and third lines; written here as (i + j), which is what the values require. The square of the projection is 2.")

at(31)

q(78, "Application of Integrals",
  p(r"If the area of region \(\left\{(x, y) : \dfrac{a}{x^2} \le y \le \dfrac{1}{x},\ 1 \le x \le 2,\ 0 \lt a \lt 1\right\}\) is \((\log_e 2) - \dfrac{1}{7}\) then the value of \(7a - 3\) is equal to:"),
  opts("2", "0", r"\(-1\)", "1"),
  ["C"],
  p(img(78, 31, (190, 250, 440, 450), "Sketch of the curves y = 1/x and y = a/x squared for x from a to 2, with vertical dashed lines at x = a, 1 and 2 on the x-axis"),
    r"area \(= \displaystyle\int_1^2 \left(\dfrac{1}{x} - \dfrac{a}{x^2}\right) dx\)",
    r"\(\left[\ln x + \dfrac{a}{x}\right]_1^2\)",
    r"\(\ln 2 + \dfrac{a}{2} - a = \log_e 2 - \dfrac{1}{7}\)",
    r"\(\dfrac{-a}{2} = -\dfrac{1}{7}\)",
    r"\(a = \dfrac{2}{7}\)",
    r"\(7a = 2\)",
    r"\(7a - 3 = -1\)"))

q(79, "Integrals",
  p(r"If \(\displaystyle\int \dfrac{1}{a^2 \sin^2 x + b^2 \cos^2 x}\,dx = \dfrac{1}{12}\tan^{-1}(3\tan x) + \text{constant}\), then the maximum value of \(a\sin x + b\cos x\), is:"),
  opts(r"\(\sqrt{40}\)", r"\(\sqrt{39}\)", r"\(\sqrt{42}\)", r"\(\sqrt{41}\)"),
  ["A"],
  p(r"\(\displaystyle\int \dfrac{\sec^2 x\,dx}{a^2\tan^2 x + b^2}\)",
    r"let \(\tan x = t\)",
    r"\(\sec^2 x\,dx = dt\)",
    r"\(\displaystyle\int \dfrac{dt}{a^2 t^2 + b^2}\)",
    r"\(\dfrac{1}{a^2}\displaystyle\int \dfrac{dt}{t^2 + \left(\dfrac{b}{a}\right)^2}\)",
    r"\(\dfrac{1}{a^2} \cdot \dfrac{1}{\dfrac{b}{a}}\tan^{-1}\left(\dfrac{t}{b}\,a\right) + c\)",
    r"\(\dfrac{1}{ab}\tan^{-1}\left(\dfrac{a}{b}\tan x\right) + c\)",
    r"on comparing \(\dfrac{a}{b} = 3\)",
    r"\(ab = 12\)",
    r"\(a = 6,\ b = 2\)",
    r"maximum value of \(6\sin x + 2\cos x\) is \(\sqrt{40}\)"))

at(32)

q(80, "Determinants",
  p(r"If A is a square matrix of order 3 such that \(\det(A) = 3\) and \(\det\left(\operatorname{adj}\left(-4\operatorname{adj}\left(-3\operatorname{adj}\left(3\operatorname{adj}\left((2A)^{-1}\right)\right)\right)\right)\right) = 2^m 3^n\), then \(m + 2n\) is equal to:"),
  opts("3", "2", "4", "6"),
  ["C"],
  p(r"\(|A| = 3\)",
    r"\(\left|\operatorname{adj}\left(-4\operatorname{adj}\left(-3\operatorname{adj}\left(3\operatorname{adj}\left((2A)^{-1}\right)\right)\right)\right)\right|\)",
    r"\(\left|-4\operatorname{adj}\left(-3\operatorname{adj}\left(3\operatorname{adj}\left((2A)^{-1}\right)\right)\right)\right|^2\)",
    r"\(4^6\left|\operatorname{adj}\left(-3\operatorname{adj}\left(3\operatorname{adj}\left((2A)^{-1}\right)\right)\right)\right|^2\)",
    r"\(2^{12} \cdot 3^{12}\left|3\operatorname{adj}(2A)^{-1}\right|^8\)",
    r"\(2^{12} \cdot 3^{12} \cdot 3^{24}\left|\operatorname{adj}(2A)^{-1}\right|^8\)",
    r"\(2^{12} \cdot 3^{36}\left|(2A)^{-1}\right|^{16}\)",
    r"\(2^{12} \cdot 3^{36}\,\dfrac{1}{|2A|^{16}}\)",
    r"\(2^{12} \cdot 3^{36}\,\dfrac{1}{2^{48}|A|^{16}}\)",
    r"\(2^{12} \cdot 3^{36}\,\dfrac{1}{2^{48} \cdot 3^{16}}\)",
    r"\(\dfrac{3^{20}}{2^{36}} = 2^{-36} \cdot 3^{20}\)",
    r"\(m = -36,\ n = 20\)",
    r"\(m + 2n = 4\)"))

q(81, "Continuity and Differentiability",
  p(r"Let \([t]\) denotes the greatest integer less than or equal to t. Let \(f : [0, \infty) \to \mathbf{R}\) be a function defined by \(f(x) = \left[\dfrac{x}{2} + 3\right] - [\sqrt{x}]\). Let S be the set of all points in the interval \([0, 8]\) at which f is not continuous. Then \(\displaystyle\sum_{a \in S} a\) is equal to ____."),
  [],
  {"value": 17, "tolerance": 0},
  p(r"\(\left[\dfrac{x}{2} + 3\right]\) is discontinuous at \(x = 2, 4, 6, 8\)",
    r"\([\sqrt{x}]\) is discontinuous at \(x = 1, 4\)",
    r"\(f(x)\) is discontinuous at \(x = 1, 2, 6, 8\)",
    r"\(\sum a = 1 + 2 + 6 + 8 = 17\)"))

at(33)

q(82, "Conic Sections",
  p(r"The length of the latus rectum and directrices of a hyperbola with eccentricity e are 9 and \(x = \pm\dfrac{4}{\sqrt{3}}\), respectively. Let the line \(y - \sqrt{3}x + \sqrt{3} = 0\) touch this hyperbola at \((x_0, y_0)\). If m is the product of the focal distances of the point \((x_0, y_0)\), then \(4e^2 + m\) is equal to ____."),
  [],
  {"value": 61, "tolerance": 0},
  p(r"Given \(\dfrac{2b^2}{a} = 9\) and \(\dfrac{a}{e} = \pm\dfrac{4}{\sqrt{3}}\)",
    r"equation of tangent \(y - \sqrt{3}x + \sqrt{3} = 0\)",
    "by equation of tangent",
    r"Let slope \(= \sqrt{3}\)",
    r"Constant \(= -\sqrt{3}\)",
    "By condition of tangency",
    r"\(\Rightarrow 6 = 6a^2 - 9a\)",
    r"\(\Rightarrow a = 2,\ b^2 = 9\)",
    r"Equation of Hyperbola is \(\dfrac{x^2}{4} - \dfrac{y^2}{9} = 1\) and for tangent",
    r"Point of contact is \((4, 3\sqrt{3}) = (x_0, y_0)\)",
    r"Now \(e = \sqrt{1 + \dfrac{9}{4}} = \dfrac{\sqrt{13}}{2}\)",
    "Again product of focal distances",
    r"\(m = (x_0 e + a)(x_0 e - a)\)",
    r"\(m + 4e^2 = 20e^2 - a^2\)",
    r"\(= 20 \times \dfrac{13}{4} - 4 = 61\)",
    r"(There is a printing mistake in the equation of directrix \(x = \pm\dfrac{4}{\sqrt{3}}\). Corrected equation is \(x = \pm\dfrac{4}{\sqrt{13}}\) for directrix, as eccentricity must be greater than one, so question must be bonus)"),
  status="BONUS",
  key="Career Point: Bonus (NTA answer 61)",
  note="Bonus: Career Point's answer is Bonus because the printed directrix x = ±4/√3 gives a/e = 4/√3 with a = 2, so e = √3/2, which is less than 1; the directrix should read x = ±4/√13. NTA's answer as quoted by Career Point is 61.")

q(83, "Binomial Theorem",
  p(r"If \(S(x) = (1 + x) + 2(1 + x)^2 + 3(1 + x)^3 + \ldots + 60(1 + x)^{60}\), \(x \ne 0\), and \((60)^2 S(60) = a(b)^b + b\), where \(a, b \in \mathbf{N}\), then \((a + b)\) equal to ______"),
  [],
  {"value": 3660, "tolerance": 0},
  p(r"\(S(x) = (1 + x) + 2(1 + x)^2 + 3(1 + x)^3 + \ldots + 60(1 + x)^{60}\)",
    r"\((1 + x)S = (1 + x)^2 + \ldots + 59(1 + x)^{60} + 60(1 + x)^{61}\)",
    r"\(-xS = \dfrac{(1 + x)\left((1 + x)^{60} - 1\right)}{x} - 60(1 + x)^{61}\)",
    r"Put \(x = 60\)",
    r"\(-60S = \dfrac{61\left((61)^{60} - 1\right)}{60} - 60(61)^{61}\)",
    "on solving 3660"))

at(34)

q(84, "Integrals",
  p(r"Let \([t]\) denote the largest integer less than or equal to t. If \(\displaystyle\int_0^3 \left([x^2] + \left[\dfrac{x^2}{2}\right]\right) dx = a + b\sqrt{2} - \sqrt{3} - \sqrt{5} + c\sqrt{6} - \sqrt{7}\), where \(a, b, c \in \mathbf{Z}\), then \(a + b + c\) is equal to ____"),
  [],
  {"value": 23, "tolerance": 0},
  p(r"\(\displaystyle\int_0^3 [x^2]\,dx + \int_0^3 \left[\dfrac{x^2}{2}\right] dx\)",
    r"\(= \displaystyle\int_0^1 0\,dx + \int_1^{\sqrt{2}} 1\,dx + \int_{\sqrt{2}}^{\sqrt{3}} 2\,dx\)",
    r"\(+ \displaystyle\int_{\sqrt{3}}^{2} 3\,dx + \int_2^{\sqrt{5}} 4\,dx + \int_{\sqrt{5}}^{\sqrt{6}} 5\,dx\)",
    r"\(+ \displaystyle\int_{\sqrt{6}}^{\sqrt{7}} 6\,dx + \int_{\sqrt{7}}^{\sqrt{8}} 7\,dx + \int_{\sqrt{8}}^{3} 8\,dx\)",
    r"\(+ \displaystyle\int_0^{\sqrt{2}} 0\,dx + \int_{\sqrt{2}}^{2} 1\,dx\)",
    r"\(+ \displaystyle\int_2^{\sqrt{6}} 2\,dx + \int_{\sqrt{6}}^{\sqrt{8}} 3\,dx + \int_{\sqrt{8}}^{3} 4\,dx = 31 - 6\sqrt{2} - \sqrt{3} - \sqrt{5} - 2\sqrt{6} - \sqrt{7}\)",
    r"\(a = 31,\ b = -6,\ c = -2\)",
    r"\(a + b + c = 31 - 6 - 2 = 23\)"))

q(85, "Probability",
  p(r"From a lot of 12 items containing 3 defectives, a sample of 5 items is drawn at random. Let the random variable X denote the number of defective items in the sample. Let items in the sample be drawn one by one without replacement. If variance of X is \(\dfrac{m}{n}\), where \(\gcd(m, n) = 1\), then \(n - m\) is equal to ______."),
  [],
  {"value": 71, "tolerance": 0},
  p(r"\(a = 1 - \dfrac{{}^3C_5}{{}^{12}C_5}\)",
    r"\(b = 3 \cdot \dfrac{{}^9C_4}{{}^{12}C_5}\)",
    r"\(c = 3 \cdot \dfrac{{}^9C_3}{{}^{12}C_5}\)",
    r"\(d = 1 \cdot \dfrac{{}^9C_2}{{}^{12}C_5}\)",
    r"\(\mu = 0 \cdot a + 1 \cdot b + 2 \cdot c + 3 \cdot d = 1.25\)",
    r"\(\sigma^2 = 0 \cdot a + 1 \cdot b + 4 \cdot c + 9d - \mu^2\)",
    r"\(\sigma^2 = \dfrac{105}{176}\)",
    r"Ans. \(176 - 105 = 71\)"),
  note="The printed working gives a = 1 − ³C₅/¹²C₅ for P(X = 0), which is not the probability of no defectives (that is ⁹C₅/¹²C₅); a is multiplied by 0, so the variance 105/176 and the answer 71 are unaffected.")

at(35)

q(86, "Trigonometric Functions",
  p(r"In a triangle ABC, \(BC = 7\), \(AC = 8\), \(AB = \alpha \in \mathbf{N}\) and \(\cos A = \dfrac{2}{3}\). If \(49\cos(3C) + 42 = \dfrac{m}{n}\), where \(\gcd(m, n) = 1\), then \(m + n\) is equal to ______."),
  [],
  {"value": 39, "tolerance": 0},
  p(r"\(\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}\)",
    r"\(\dfrac{2}{3} = \dfrac{8^2 + c^2 - 7^2}{2 \times 8 \times c}\)",
    r"\(c = 9\)",
    r"\(\cos C = \dfrac{7^2 + 8^2 - 9^2}{2 \times 7 \times 8} = \dfrac{2}{7}\)",
    r"\(49\cos 3C + 42\)",
    r"\(49\left(4\cos^3 C - 3\cos C\right) + 42\)",
    r"\(49\left(4\left(\dfrac{2}{7}\right)^3 - 3\left(\dfrac{2}{7}\right)\right) + 42\)",
    r"\(= \dfrac{32}{7}\)",
    r"\(m + n = 32 + 7 = 39\)"))

q(87, "Three Dimensional Geometry",
  p(r"If the shortest distance between the lines \(\dfrac{x - \lambda}{3} = \dfrac{y - 2}{-1} = \dfrac{z - 1}{1}\) and \(\dfrac{x + 2}{-3} = \dfrac{y + 5}{2} = \dfrac{z - 4}{4}\) is \(\dfrac{44}{\sqrt{30}}\), then the largest possible value of \(|\lambda|\) is equal to ____."),
  [],
  {"value": 43, "tolerance": 0},
  p(r"\(\vec{a}_1 = \lambda\hat{i} + 2\hat{j} + \hat{k}\)",
    r"\(\vec{a}_2 = -2\hat{i} - 5\hat{j} + 4\hat{k}\)",
    r"\(\vec{p} = 3\hat{i} - \hat{j} + \hat{k}\)",
    r"\(\vec{q} = -3\hat{i} + 2\hat{j} + 4\hat{k}\)",
    r"\((\lambda + 2)\hat{i} + 7\hat{j} - 3\hat{k} = \vec{a}_1 - \vec{a}_2\)",
    r"\(\vec{p} \times \vec{q} = -6\hat{i} - 15\hat{j} + 3\hat{k}\)",
    r"\(\dfrac{44}{\sqrt{30}} = \dfrac{|-6\lambda - 12 - 105 - 9|}{\sqrt{(-6)^2 + (-15)^2 + 3^2}}\)",
    r"\(\dfrac{44}{\sqrt{30}} = \dfrac{|6\lambda + 126|}{3\sqrt{30}}\)",
    r"\(132 = |6\lambda + 126|\)",
    r"\(\lambda = 1,\ \lambda = -43\)",
    r"\(|\lambda| = 43\)"))

at(36)

q(88, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta\) be roots of \(x^2 + \sqrt{2}x - 8 = 0\). If \(U_n = \alpha^n + \beta^n\), then \(\dfrac{U_{10} + \sqrt{2}\,U_9}{2U_8}\) is equal to ______."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\dfrac{\alpha^{10} + \beta^{10} + \sqrt{2}\left(\alpha^9 + \beta^9\right)}{2\left(\alpha^8 + \beta^8\right)}\)",
    r"\(\dfrac{\alpha^8\left(\alpha^2 + \sqrt{2}\alpha\right) + \beta^8\left(\beta^2 + \sqrt{2}\beta\right)}{2\left(\alpha^8 + \beta^8\right)}\)",
    r"\(\dfrac{8\alpha^8 + 8\beta^8}{2\left(\alpha^8 + \beta^8\right)} = 4\)"),
  note="The question prints the numerator as U₁₀ + √12 U₉; read as U₁₀ + √2 U₉, which is what the printed solution uses (α² + √2α = 8).")

q(89, "Determinants",
  p("If the system of equations",
    r"\(2x + 7y + \lambda z = 3\)",
    r"\(3x + 2y + 5z = 4\)",
    r"\(x + \mu y + 32z = -1\)",
    r"has infinitely many solutions, then \((\lambda - \mu)\) is equal to ________ :"),
  [],
  {"value": 38, "tolerance": 0},
  p(r"\(D = D_1 = D_2 = D_3 = 0\)",
    r"\(D_3 = \begin{vmatrix} 2 & 7 & 3 \\ 3 & 2 & 4 \\ 1 & \mu & -1 \end{vmatrix} = 0 \Rightarrow \mu = -39\)",
    r"\(D = \begin{vmatrix} 2 & 7 & \lambda \\ 3 & 2 & 5 \\ 1 & -39 & 32 \end{vmatrix} = 0 \Rightarrow \lambda = -1\)",
    r"\(\lambda - \mu = 38\)"))

q(90, "Differential Equations",
  p(r"If the solution \(y(x)\) of the given differential equation \((e^y + 1)\cos x\,dx + e^y \sin x\,dy = 0\) passes through the point \(\left(\dfrac{\pi}{2}, 0\right)\), then the value of \(e^{y\left(\frac{\pi}{6}\right)}\) is equal to ____."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\((e^y + 1)\cos x\,dx + e^y \sin x\,dy = 0\)",
    r"\(\Rightarrow d\left((e^y + 1)\sin x\right) = 0\)",
    r"\((e^y + 1)\sin x = C\)",
    r"It passes through \(\left(\dfrac{\pi}{2}, 0\right)\)",
    r"\(\Rightarrow c = 2\)",
    r"Now, \(x = \dfrac{\pi}{6}\)",
    r"\(\Rightarrow e^y = 3\)"))

paper.save()
