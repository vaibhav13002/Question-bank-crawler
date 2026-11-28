"""7 Apr 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-07-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Application of Derivatives",
  p(r"Let \(f : \mathbb{R} \rightarrow \mathbb{R}\) be a polynomial function of degree four having extreme values at \(x = 4\) and \(x = 5\). If \(\lim_{x \to 0} \frac{f(x)}{x^2} = 5\), then \(f(2)\) is equal to :"),
  opts("8", "10", "14", "12"),
  ["B"],
  p(r"Let \(f(x) = ax^4 + bx^3 + cx^2 + dx + e\)",
    r"Now, \(\lim_{x \to 0} \frac{ax^4 + bx^3 + cx^2 + dx + e}{x^2} = 5\) possible only if \(d = 0 = e\) and \(c = 5\).",
    r"\(\therefore f(x) = ax^4 + bx^3 + 5x^2\)",
    r"\(f'(x) = 4ax^3 + 3bx^2 + 10x\)",
    r"\(\because f'(4) = 0 \Rightarrow 64a + 12b + 10 = 0\); \(a = \frac{1}{8}\)",
    r"\(f'(5) = 0 \Rightarrow 100a + 15b + 10 = 0\); \(b = -\frac{3}{2}\)",
    r"\(\therefore f(x) = \frac{x^4}{8} - \frac{3x^3}{2} + 5x^2\)",
    r"\(f(2) = 2 - 12 + 20 = 10\)."))

q(2, "Permutations and Combinations",
  p(r"Let p be the number of all triangles that can be formed by joining the vertices of a regular polygon P of n sides and q be the number of all quadrilaterals that can be formed by joining the vertices of P. If \(p + q = 126\), then the eccentricity of the ellipse \(\frac{x^2}{16} + \frac{y^2}{n} = 1\) is"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{\sqrt{7}}{4}\)", r"\(\frac{3}{4}\)"),
  ["B"],
  p(r"\(p + q = 126\)",
    r"\({}^nC_3 + {}^nC_4 = 126 \Rightarrow {}^{n+1}C_4 = 126\)",
    r"\(\frac{(n + 1)(n)(n - 1)(n - 2)}{4!} = 126\)",
    r"\((n + 1)(n)(n - 1)(n - 2) = 9 \times 8 \times 7 \times 6\)",
    r"\(n = 8\).",
    r"Ellipse : \(\frac{x^2}{16} + \frac{y^2}{8} = 1\)",
    r"Eccentricity \((e) = \sqrt{1 - \frac{8}{16}} = \sqrt{\frac{1}{2}} = \frac{1}{\sqrt{2}}\)"))

at(3)

q(3, "Conic Sections",
  p(r"Let \(A = \lbrace(\alpha, \beta) \in \mathbb{R} \times \mathbb{R} : |\alpha - 1| \le 4\) and \(|\beta - 5| \le 6\rbrace\) and \(B = \lbrace(\alpha, \beta) \in \mathbb{R} \times \mathbb{R} : 16(\alpha - 2)^2 + 9(\beta - 6)^2 \le 144\rbrace\). Then"),
  opts(r"neither \(A \subset B\) nor \(B \subset A\)", r"\(A \subset B\)", r"\(B \subset A\)", r"\(A \cup B = \lbrace(x, y) : -4 \le x \le 4, -1 \le y \le 11\rbrace\)"),
  ["C"],
  p(r"\(-4 \le \alpha - 1 \le 4 \Rightarrow -3 \le \alpha \le 5\) and \(-6 \le \beta - 5 \le 6 \Rightarrow -1 \le \beta \le 11\) : set A",
    r"and B : \(\frac{(\alpha - 2)^2}{9} + \frac{(\beta - 6)^2}{16} \le 1\)",
    r"clearly ellipse B lies between rectangle A."))

q(4, "Three Dimensional Geometry",
  p(r"Consider the lines \(L_1 : x - 1 = y - 2 = z\) and \(L_2 : x - 2 = y = z - 1\). Let the feet of the perpendiculars from the point \(P(5, 1, -3)\) on the lines \(L_1\) and \(L_2\) be Q and R respectively. If the area of the triangle PQR is A, then \(4A^2\) is equal to :"),
  opts("147", "139", "143", "151"),
  ["A"],
  p(r"Let \(Q(1 + \lambda, 2 + \lambda, \lambda)\) be the foot of the perpendicular from \(P(5, 1, -3)\) on \(L_1\).",
    r"\((\lambda - 4) \times 1 + (\lambda + 1) \times 1 + (\lambda + 3) \times 1 = 0\)",
    r"\(3\lambda = 0 \Rightarrow \lambda = 0\)",
    r"So \(Q(1, 2, 0)\)",
    r"and, with \(R(2 + \mu, \mu, 1 + \mu)\) the foot of the perpendicular from P on \(L_2\),",
    r"\(\Rightarrow (\mu - 3) \times 1 + (\mu - 1) \times 1 + (\mu + 4) \times 1 = 0\)",
    r"\(3\mu = 0 \Rightarrow \mu = 0\)",
    r"So \(R(2, 0, 1)\)",
    r"\(PQ = \sqrt{16 + 1 + 9} = \sqrt{26}\), \(PR = \sqrt{9 + 1 + 16} = \sqrt{26}\), \(QR = \sqrt{1 + 4 + 1} = \sqrt{6}\)",
    r"So Area \(= \frac{1}{2} \times \text{base} \times \text{height}\)",
    r"\(A = \frac{1}{2} \times \sqrt{6} \times \sqrt{26 - \frac{3}{2}} = \frac{1}{2} \times \sqrt{6} \times \frac{7}{\sqrt{2}}\)",
    r"\(A = \frac{1}{2} \times \sqrt{6} \times \frac{7}{\sqrt{2}}\)",
    r"\(A = \frac{7\sqrt{3}}{2} \Rightarrow 4A^2 = 147\)."))

at(4)

q(5, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be the vectors of the same magnitude such that \(\frac{|\vec{a} + \vec{b}| + |\vec{a} - \vec{b}|}{|\vec{a} + \vec{b}| - |\vec{a} - \vec{b}|} = \sqrt{2} + 1\). Then \(\frac{|\vec{a} + \vec{b}|^2}{|\vec{a}|^2}\) is :"),
  opts(r"\(4 + 2\sqrt{2}\)", r"\(2 + \sqrt{2}\)", r"\(2 + 4\sqrt{2}\)", r"\(1 + \sqrt{2}\)"),
  ["B"],
  p(r"\(\frac{2|\vec{a} + \vec{b}|}{2|\vec{a} - \vec{b}|} = \frac{\sqrt{2} + 2}{\sqrt{2}}\)",
    r"\(\Rightarrow |\vec{a} + \vec{b}| = (1 + \sqrt{2})|\vec{a} - \vec{b}|\)",
    r"\(\Rightarrow |\vec{a}|^2 + |\vec{b}|^2 + 2\vec{a} \cdot \vec{b} = (3 + 2\sqrt{2})(|\vec{a}|^2 + |\vec{b}|^2 - 2\vec{a} \cdot \vec{b})\)",
    r"\(\Rightarrow 2|\vec{a}|^2 + 2\vec{a} \cdot \vec{b} = (3 + 2\sqrt{2})(2|\vec{a}|^2 - 2\vec{a} \cdot \vec{b})\)",
    r"\(\Rightarrow 2\vec{a} \cdot \vec{b}(4 + 2\sqrt{2}) = (2 + 2\sqrt{2})2|\vec{a}|^2\)",
    r"\(\Rightarrow 2\vec{a} \cdot \vec{b}(2 + \sqrt{2}) = (1 + \sqrt{2})2|\vec{a}|^2\)",
    r"\(\frac{|\vec{a} + \vec{b}|^2}{|\vec{a}|^2} = 1 + \frac{|\vec{b}|^2}{|\vec{a}|^2} + \frac{2\vec{a} \cdot \vec{b}}{|\vec{a}|^2}\)",
    r"\(= 2 + \frac{2(1 + \sqrt{2})}{\sqrt{2}(\sqrt{2} + 1)}\)",
    r"\(= 2 + \sqrt{2}\)"))

at(5)

q(6, "Sequences and Series",
  p(r"Let \(a_n\) be the n<sup>th</sup> term of an A.P. If \(S_n = a_1 + a_2 + a_3 + \ldots + a_n = 700\), \(a_6 = 7\) and \(S_7 = 7\), then \(a_n\) is equal to :"),
  opts("70", "65", "64", "56"),
  ["C"],
  p(r"\(a_6 = 7 \Rightarrow a + 5d = 7\) ...(i)",
    r"\(S_7 = 7 \Rightarrow \frac{7}{2}[2a + 6d] = 7 \Rightarrow a + 3d = 1\) ...(ii)",
    r"(i) and (ii) : \(a = -8\), \(d = 3\).",
    r"Again: \(S_n = 700\)",
    r"\(\frac{n}{2}[2 \cdot (-8) + (n - 1)(3)] = 700\)",
    r"\(3n^2 - 19n - 1400 = 0\)",
    r"\(n = 25, -\frac{56}{3}\) (Rejected)",
    r"\(a_n = a_{25} = a + 24d = -8 + 24 \times 3 = 64\)."))

q(7, "Conic Sections",
  p(r"Let the length of a latus rectum of an ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\) be 10. If its eccentricity is the minimum value of the function \(f(t) = t^2 + t + \frac{11}{12}\), \(t \in \mathbb{R}\), then \(a^2 + b^2\) is equal to :"),
  opts("125", "120", "115", "126"),
  ["D"],
  p(r"Given :",
    r"Length of L.R. \(\frac{2b^2}{a} = 10 \Rightarrow b^2 = 5a\) ...(i)",
    r"\(e = \min f(t) = \frac{-D}{4a} = \frac{4 \cdot 1 \cdot \frac{11}{12} - 1}{4 \cdot 1} = \frac{2}{3}\)",
    r"\(e^2 = \frac{4}{9} \Rightarrow 1 - \frac{b^2}{a^2} = \frac{4}{9} \Rightarrow \frac{b^2}{a^2} = \frac{5}{9}\) ...(ii)",
    r"Equation (i) and (ii) : \(a = 9\), \(b^2 = 45\)",
    r"\(a^2 + b^2 = 81 + 45 = 126\)."))

q(8, "Conic Sections",
  p(r"Let \(e_1\) and \(e_2\) be the eccentricities of the ellipse \(\frac{x^2}{b^2} + \frac{y^2}{25} = 1\) and the hyperbola \(\frac{x^2}{16} - \frac{y^2}{b^2} = 1\), respectively. If \(b \lt 5\) and \(e_1 e_2 = 1\), then the eccentricity of the ellipse having its axes along the coordinate axes and passing through all four foci (two of the ellipse and two of the hyperbola) is :"),
  opts(r"\(\frac{4}{5}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{3}{5}\)", r"\(\frac{\sqrt{7}}{4}\)"),
  ["C"],
  p(r"E: \(\frac{x^2}{b^2} + \frac{y^2}{25} = 1\); \(5 \gt b\) \(\therefore e_1 = \sqrt{1 - \frac{b^2}{25}}\), foci \((0, \pm 5e_1)\)",
    r"H: \(\frac{x^2}{16} - \frac{y^2}{b^2} = 1 \Rightarrow e_2 = \sqrt{1 + \frac{b^2}{16}}\), foci \((\pm 4e_2, 0)\)",
    r"\(\because e_1 e_2 = 1 \Rightarrow \sqrt{1 - \frac{b^2}{25}}\sqrt{1 + \frac{b^2}{16}} = 1 \Rightarrow b^2 = 9\)",
    r"\(e_1 = \frac{4}{5}\), \(e_2 = \frac{5}{4}\)",
    r"Ellipse passing through \((\pm 5, 0)\) and \((0, \pm 4)\) is \(\frac{x^2}{25} + \frac{y^2}{16} = 1\)",
    r"\(e = \sqrt{1 - \frac{16}{25}} = \frac{3}{5}\)"))

at(6)

q(9, "Trigonometric Functions",
  p(r"The number of solutions of the equation \(\cos 2\theta \cos\frac{\theta}{2} + \cos\frac{5\theta}{2} = 2\cos^3\frac{5\theta}{2}\) in \(\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]\) is"),
  opts("6", "7", "5", "9"),
  ["B"],
  p(r"\(\cos 2\theta \cos\left(\frac{\theta}{2}\right) = \cos\left(\frac{5\theta}{2}\right)\left[2\cos^2\left(\frac{5\theta}{2}\right) - 1\right]\)",
    r"\(2\cos 2\theta \cos\left(\frac{\theta}{2}\right) = 2\cos\left(\frac{5\theta}{2}\right)\cos(5\theta)\)",
    r"\(\cos\left(\frac{5\theta}{2}\right) + \cos\left(\frac{3\theta}{2}\right) = \cos\left(\frac{5\theta}{2}\right) + \cos\left(\frac{15\theta}{2}\right)\)",
    r"\(\Rightarrow \frac{15\theta}{2} = 2n\pi \pm \frac{3\theta}{2}\), \(n \in I\)",
    r"\(\theta = \frac{n\pi}{3}, \frac{2n\pi}{9}\)",
    r"But \(\theta \in \left[-\frac{\pi}{2}, \frac{\pi}{2}\right]\)",
    r"\(\therefore \theta = 0, \frac{\pi}{3}, -\frac{\pi}{3}, -\frac{2\pi}{9}, \frac{2\pi}{9}, -\frac{4\pi}{9}, \frac{4\pi}{9}\)"))

q(10, "Application of Integrals",
  p(r"If the area of the region \(\lbrace(x, y) : 1 + x^2 \le y \le \min\lbrace x + 7, 11 - 3x\rbrace\rbrace\) is A, then 3A is equal to"),
  opts("47", "49", "50", "46"),
  ["C"],
  p(img(10, 7, (270, 120, 590, 390), "Region between y = 1 + x^2 and the lines y = x + 7 and y = 11 - 3x, from x = -2 to x = 2, shaded"),
    r"\(A = \int_{-2}^{1} \left((x + 7) - (x^2 + 1)\right)dx + \int_{1}^{2} \left((11 - 3x) - (x^2 + 1)\right)dx\)",
    r"\(A = \left(\frac{x^2}{2} - \frac{x^3}{3} + 6x\right)_{-2}^{1} + \left(10x - \frac{3x^2}{2} - \frac{x^3}{3}\right)_{1}^{2}\)",
    r"\(A = \frac{50}{3} \Rightarrow 3A = 50\)"))

at(7)

q(11, "Three Dimensional Geometry",
  p(r"Let the equation of the line passing through the point \(\left(0, -\frac{1}{2}, 0\right)\) and perpendicular to the lines \(\vec{r} = \lambda(\hat{i} + a\hat{j} + b\hat{k})\) and \(\vec{r} = (\hat{i} - \hat{j} - 6\hat{k}) + \mu(-b\hat{i} + a\hat{j} + 5\hat{k})\) is \(\frac{x - 1}{-2} = \frac{y + 4}{d} = \frac{z - c}{-4}\), then \(a + b + c + d\) is equal to"),
  opts("12", "13", "10", "14"),
  ["D"],
  p(r"\(\vec{B} \times \vec{C} = (\hat{i} + a\hat{j} + b\hat{k}) \times (-b\hat{i} + a\hat{j} + 5\hat{k}) = (5a - ab)\hat{i} - (5 + b^2)\hat{j} + (a + ab)\hat{k}\)",
    r"Equation of given line : \(\frac{x - 1}{-2} = \frac{y + 4}{d} = \frac{z - c}{-4}\) ...(i)",
    r"\(\left(0, -\frac{1}{2}, 0\right)\) lies on (i) : \(+\frac{1}{2} = \frac{7/2}{d} = \frac{c}{4} \Rightarrow d = 7, c = 2\)",
    r"Again : \(\vec{B} \times \vec{C}\) is parallel to equation (i) :",
    r"\(\therefore \frac{5a - ab}{-2} = \frac{-(5 + b^2)}{d} = \frac{a + ab}{-4}\)",
    r"\(\frac{a(5 - b)}{-2} = \frac{5 + b^2}{-7} = \frac{a(1 + b)}{-4}\)",
    r"\(\Rightarrow b = 3, a = 2\).",
    r"Now, \(a + b + c + d = 7 + 2 + 3 + 2 = 14\)."))

at(8)

q(12, "Probability",
  p(r"A bag contain 19 unbiased coins and one coin with head on both sides. One coin drawn at random is tossed and head turns up. If the probability that the drawn coin was unbiased, is \(\frac{m}{n}\), \(\gcd(m, n) = 1\), then \(n^2 - m^2\) is equal to :"),
  opts("64", "60", "80", "72"),
  ["C"],
  p(r"\(P(H) = \frac{19}{20} \times \frac{1}{2} + \frac{1}{20} \times 1\)",
    r"Required Probability \(= \frac{\frac{19}{20} \times \frac{1}{2}}{\frac{19}{20} \times \frac{1}{2} + \frac{1}{20} \times 1} = \frac{19}{19 + 2} = \frac{19}{21} = \frac{m}{n}\)"))

q(13, "Complex Numbers and Quadratic Equations",
  p(r"If the locus of \(z \in \mathbb{C}\), such that \(\text{Re}\left(\frac{z - 1}{2z + i}\right) + \text{Re}\left(\frac{\bar{z} - 1}{2\bar{z} - i}\right) = 2\), is a circle of radius r and centre \((a, b)\), then \(\frac{15ab}{r^2}\) is equal to :"),
  opts("18", "24", "16", "12"),
  ["A"],
  p(r"\(\text{Re}\left(\frac{z - 1}{2z + i}\right) + \text{Re}\left(\overline{\frac{z - 1}{2z + i}}\right) = 2\)",
    r"\(2\,\text{Re}\left(\frac{z - 1}{2z + i}\right) = 2 \Rightarrow \text{Re}\left(\frac{z - 1}{2z + i}\right) = 1\)",
    r"\(\frac{2x(x - 1) + y(2y + 1)}{4x^2 + (2y + 1)^2} = 1\)",
    r"\(\Rightarrow 2x^2 - 2x + 2y^2 + y = 4x^2 + 4y^2 + 4y + 1\)",
    r"\(\Rightarrow x^2 + y^2 + x + \frac{3}{2}y + \frac{1}{2} = 0\)",
    r"\((a, b) \equiv \left(-\frac{1}{2}, -\frac{3}{4}\right)\); \(r = \sqrt{\frac{1}{4} + \frac{9}{16} - \frac{1}{2}} = \frac{\sqrt{5}}{4}\)"))

q(14, "Straight Lines",
  p(r"If the orthocentre of the triangle formed by the line \(y = x + 1\), \(y = 4x - 8\) and \(y = mx + c\) is at \((3, -1)\), then \(m - c\) is :"),
  opts("0", "4", "2", "-2"),
  ["A"],
  p(r"Let A be the intersection of \(y = x + 1\) and \(y = 4x - 8\), so \(A(3, 4)\); H is \((3, -1)\) and B, C lie on \(y = mx + c\). B is the point \(\left(\frac{1 - c}{m - 1}, \frac{1 - c}{m - 1} + 1\right)\).",
    r"\(m_{AH} = \frac{5}{0} \rightarrow \infty\) so slope of \(BC = m = 0\)",
    r"\(m_{BH} = \frac{\frac{1 - c}{m - 1} + 2}{\frac{1 - c}{m - 1} - 3} = \frac{1 - c + 2m - 2}{1 - c - 3m + 3} = -\frac{1}{4}\)",
    r"\(\Rightarrow \frac{-c - 1}{-c + 4} = -\frac{1}{4}\)",
    r"\(\Rightarrow \frac{c + 1}{c - 4} = -\frac{1}{4}\)",
    r"\(\Rightarrow 4c + 4 = -c + 4\)",
    r"\(\Rightarrow 5c = 0 \Rightarrow c = 0\)",
    r"So, \(m - c = 0\)"))

at(9)

q(15, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \((x^2 + 1)y' - 2xy = (x^4 + 2x^2 + 1)\cos x\), \(y(0) = 1\). Then \(\int_{-3}^{3} y(x)\,dx\) is :"),
  opts("18", "30", "36", "24"),
  ["D"],
  p(r"\(\frac{dy}{dx} - \frac{2x}{1 + x^2}y = (1 + x^2)\cos x\)",
    r"I.F. \(= e^{\int -\frac{2x}{1 + x^2}dx} = e^{-\ln(1 + x^2)} = \frac{1}{1 + x^2}\)",
    r"\(y \cdot \left(\frac{1}{1 + x^2}\right) = \int (1 + x^2)\cos x \cdot \frac{1}{1 + x^2}\,dx\)",
    r"\(\frac{y}{1 + x^2} = \sin x + C\) \((y(0) = 1, \therefore C = 1)\); \(y = (1 + x^2)(\sin x + 1)\)",
    r"\(\int_{-3}^{3} y\,dx = \int_{-3}^{3} (x^2 + 1)\sin x\,dx + \int_{-3}^{3} (1 + x^2)dx = 0 + 2\int_0^3 (1 + x^2)dx = 24\)"))

at(10)

q(16, "Determinants",
  p(r"Let the system of equations",
    r"\(x + 5y - z = 1\)",
    r"\(4x + 3y - 3z = 7\)",
    r"\(24x + y + \lambda z = \mu\)",
    r"\(\lambda, \mu \in \mathbb{R}\), have infinitely many solutions. The number of the solutions of this system, if x, y, z are integers and satisfy \(7 \le x + y + z \le 77\), is"),
  opts("3", "4", "5", "6"),
  ["A"],
  p(r"Infinitely many solutions of system : \((x, y, z) = \left(\frac{32 + 12z}{17}, \frac{z - 3}{17}, z\right)\)",
    r"Solve : \(x + 5y = 1 + z\), \(4x + 3y = 7 + 3z\)",
    r"\(\because 7 \le x + y + z \le 77\)",
    r"\(7 \le \frac{32 + 12z}{17} + \frac{z - 3}{17} + z \le 77\)",
    r"\(\Rightarrow 3 \le z \le 42.66\) but since \(z \in I\), \(\therefore 3 \le z \le 42\)",
    r"\(\Rightarrow 0 \le z - 3 \le 39\)",
    r"But \(y = \frac{z - 3}{17} \in I\)",
    r"\(\therefore z - 3 = 0, 17, 34\)",
    r"\(z = 3, 20, 37\)"))

q(17, "Complex Numbers and Quadratic Equations",
  p(r"The number of real roots of the equation \(x|x - 2| + 3|x - 3| + 1 = 0\) is :"),
  opts("4", "3", "2", "1"),
  ["D"],
  p(r"<table><tr><th>Case-I : \(-\infty \lt x \le 2\) ...(i)</th><th>Case-II : \(2 \lt x \le 3\) ...(iii)</th><th>Case-III : \(x \gt 3\) ...(v)</th></tr>"
    r"<tr><td>Eq: \(-x^2 + 2x - 3x + 9 + 1 = 0\)<br>\(x^2 + x - 10 = 0\)<br>\(x = \frac{-1 \pm \sqrt{41}}{2}\) ...(ii)<br>(i) \(\cap\) (ii) : \(x = \frac{-1 - \sqrt{41}}{2}\)</td>"
    r"<td>Eq: \(x^2 - 2x - 3x + 9 + 1 = 0\)<br>\(x^2 - 5x + 10 = 0\)<br>Imaginary roots ...(iv)<br>(iii) \(\cap\) (iv) \(x \in \phi\)</td>"
    r"<td>Eq: \(x^2 - 2x + 3x - 9 + 1 = 0\)<br>\(x^2 + x - 8 = 0\)<br>\(x = \frac{-1 \pm \sqrt{33}}{2}\) ...(vi)<br>(v) \(\cap\) (vi) \(x \in \phi\)</td></tr></table>",
    r"Only one solution, \(x = \frac{-1 - \sqrt{41}}{2}\)"))

at(11)

q(18, "Probability",
  p(r"Let a random variable X takes values 0, 1, 2, 3 with \(P(X = 0) = P(X = 1) = p\), \(P(X = 2) = P(X = 3)\) and \(E(X^2) = 2E(X)\). Then the value of \(8p - 1\) is:"),
  opts("2", "0", "3", "1"),
  ["A"],
  p(r"Let \(P(X = 0) = P(X = 1) = \alpha = p\) and \(P(X = 2) = P(X = 3) = \beta\)",
    r"So \(2\alpha + 2\beta = 1 \Rightarrow \alpha + \beta = \frac{1}{2}\) ...(1)",
    r"\(E(X^2) = 2E(X)\)",
    r"\(\alpha \cdot 0^2 + \alpha \cdot 1^2 + \beta \cdot 2^2 + \beta \cdot 3^2 = 2(\alpha \times 0 + \alpha \times 1 + \beta \times 2 + \beta \times 3)\)",
    r"\(\alpha + 4\beta + 9\beta = 2(\alpha + 2\beta + 3\beta)\)",
    r"\(\alpha + 13\beta = 2\alpha + 10\beta\)",
    r"\(\alpha = 3\beta\) ...(2)",
    r"From (1) & (2) \(\Rightarrow 3\beta + \beta = \frac{1}{2} \Rightarrow \beta = \frac{1}{8}\) & \(\alpha = \frac{3}{8} = p\)",
    r"\(8p - 1 = 2\)"))

q(19, "Relations and Functions",
  p(r"If the range of the function \(f(x) = \frac{5 - x}{x^2 - 3x + 2}\), \(x \ne 1, 2\), is \((-\infty, \alpha] \cup [\beta, \infty)\), then \(\alpha^2 + \beta^2\) is equal to :"),
  opts("190", "192", "188", "194"),
  ["D"],
  p(r"\(y = \frac{5 - x}{x^2 - 3x + 2} \Rightarrow x^2 y + (-3y + 1)x + (2y - 5) = 0\) ...(i)",
    r"Case-I: \(y = 0 \rightarrow x = 5\) (Accepted)",
    r"Case-II: \(y \ne 0\) then equation (i) is quadratic.",
    r"\(\therefore D \ge 0 \Rightarrow (-3y + 1)^2 - 4 \cdot y \cdot (2y - 5) \ge 0\)",
    r"\(y^2 + 14y + 1 \ge 0\)",
    r"\(y \in (-\infty, -4\sqrt{3} - 7] \cup [4\sqrt{3} - 7, \infty)\)",
    r"Now, \(\alpha^2 + \beta^2 = (4\sqrt{3} + 7)^2 + (4\sqrt{3} - 7)^2 = 194\)."))

q(20, "Sequences and Series",
  p(r"If the sum of the second, fourth and sixth terms of a G.P. of positive terms is 21 and the sum of its eighth, tenth and twelfth terms is 15309, then the sum of its first nine terms is :"),
  opts("750", "755", "760", "757"),
  ["D"],
  p(r"\(ar + ar^3 + ar^5 = 21\) ....(1)",
    r"\(ar^7 + ar^9 + ar^{11} = 15309\) ....(2)",
    r"\(\frac{ar(1 + r^2 + r^4)}{ar^7(1 + r^2 + r^4)} = \frac{21}{15309}\)",
    r"\(r^6 = \frac{5103}{7} = 729\)",
    r"\(r^6 = 3^6\), \(r = 3\)",
    r"Now \(ar(1 + r^2 + r^4) = 21\)",
    r"\(a \times 3 \times (1 + 9 + 81) = 21\)",
    r"\(a = \frac{7}{91} = \frac{1}{13}\)",
    r"\(S_9 = \frac{a(1 - r^9)}{1 - r} = \frac{\frac{1}{13}(1 - 3^9)}{1 - 3} = \frac{3^9 - 1}{26} = \frac{19683 - 1}{26} = 757\)"))

at(12)

q(21, "Conic Sections",
  p(r"Let the lengths of the transvers and conjugate axes of a hyperbola in standard form be 2a and 2b, respectively, and one focus and the corresponding directrix of this hyperbola be \((-5, 0)\) and \(5x + 9 = 0\), respectively. If the product of the focal distances of a point \((\alpha, 2\sqrt{5})\) on the hyperbola is p, then 4p is equal to ______"),
  [],
  {"value": 189, "tolerance": 0},
  p(img(21, 12, (160, 570, 480, 850), "Hyperbola with focus (-ae, 0) = (-5, 0) and the corresponding directrix x = -a/e = -9/5"),
    r"\(ae = 5\), \(\frac{a}{e} = \frac{9}{5} \Rightarrow a = 3, e = \frac{5}{3}, b = 4\)",
    r"Product of focal distances \(= (ex_1 - a)(ex_1 + a) = e^2 x_1^2 - a^2 = \frac{25}{9}\alpha^2 - 9\)",
    r"\(\because\) Point lies on hyperbola",
    r"\(\therefore \frac{\alpha^2}{9} - \frac{20}{16} = 1 \Rightarrow \frac{\alpha^2}{9} = \frac{36}{16} \Rightarrow \alpha^2 = \frac{36 \times 9}{16}\)",
    r"\(P = \text{Product} = \frac{25}{9}\alpha^2 - 9 = \frac{25}{9} \times \frac{36 \times 9}{16} - 9 = \frac{189}{4}\)",
    r"\(4P = 189\)."))

q(22, "Limits and Derivatives",
  p(r"If the function \(f(x) = \frac{\tan(\tan x) - \sin(\sin x)}{\tan x - \sin x}\) is continuous at \(x = 0\), then \(f(0)\) is equal to ______ ."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(f(0) = \lim_{x \to 0} \frac{\tan(\tan x) - \sin(\sin x)}{\tan x - \sin x}\)",
    r"\(f(0) = \lim_{x \to 0} \frac{\left(\tan x + \frac{(\tan x)^3}{3} + \ldots\right) - \left(\sin x - \frac{(\sin x)^3}{3!} + \ldots\right)}{\left(x + \frac{x^3}{3} + \ldots\right) - \left(x - \frac{x^3}{3!} + \ldots\right)}\)",
    r"\(f(0) = \lim_{x \to 0} \frac{\left(\left(x + \frac{x^3}{3}\right) + \frac{1}{3}\left(x + \frac{x^3}{3} + \ldots\right)^3 + \ldots\right) - \left(\left(x - \frac{x^3}{3!} + \ldots\right) - \frac{1}{6}\left(x - \frac{x^3}{3!} + \ldots\right)^3\right)}{x^3\left(\frac{1}{6} + \frac{1}{3}\right) + x^5(\ldots) + \ldots}\)",
    r"\(f(0) = \frac{\left(\frac{1}{3} + \frac{1}{3}\right) - \left(-\frac{1}{6} - \frac{1}{6}\right)}{\frac{1}{6} + \frac{1}{3}} = 2\)."))

at(13)

q(23, "Binomial Theorem",
  p(r"The sum of the series \(2 \times 1 \times {}^{20}C_4 - 3 \times 2 \times {}^{20}C_5 + 4 \times 3 \times {}^{20}C_6 - 5 \times 4 \times {}^{20}C_7 + \ldots + 18 \times 17 \times {}^{20}C_{20}\), is equal to ______ ."),
  [],
  {"value": 34, "tolerance": 0},
  p(r"\((1 - x)^{20} = {}^{20}C_0 - {}^{20}C_1 x + {}^{20}C_2 x^2 - {}^{20}C_3 x^3 + \ldots + {}^{20}C_{20} x^{20}\)",
    r"\(\frac{(1 - x)^{20}}{x^2} = \frac{{}^{20}C_0}{x^2} - \frac{{}^{20}C_1}{x} + {}^{20}C_2 - {}^{20}C_3 x + {}^{20}C_4 x^2 + \ldots + {}^{20}C_{20} x^{18}\)",
    r"Differentiate with respect to x.",
    r"\(-20(1 - x)^{19} \cdot \frac{1}{x^2} + (1 - x)^{20} \cdot \left(\frac{-2}{x^3}\right) = \frac{-2}{x^3} \cdot {}^{20}C_0 + \frac{1}{x^2} \cdot {}^{20}C_1 + 0 - {}^{20}C_3 + 2x \cdot {}^{20}C_4 - \ldots + 18 \cdot x^{17}\,{}^{20}C_{20}\)",
    r"Again differentiate with respect to x and put \(x = 1\).",
    r"\(0 = 6 \cdot {}^{20}C_0 - 2 \cdot {}^{20}C_1 + 2 \cdot 1 \cdot {}^{20}C_4 - 3 \cdot 2 \cdot {}^{20}C_5 + \ldots + 18 \cdot 17 \cdot {}^{20}C_{20}\)",
    r"\(2 \cdot 1 \cdot {}^{20}C_4 - 3 \cdot 2 \cdot {}^{20}C_5 + \ldots + 18 \cdot 17 \cdot {}^{20}C_{20} = 40 - 6 = 34\)."))

q(24, "Limits and Derivatives",
  p(r"For \(t \gt -1\), let \(\alpha_t\) and \(\beta_t\) be the roots of the equation",
    r"\(\left((t + 2)^{1/7} - 1\right)x^2 + \left((t + 2)^{1/6} - 1\right)x + \left((t + 2)^{1/21} - 1\right) = 0\). If \(\lim_{t \to -1^+} \alpha_t = a\) and \(\lim_{t \to -1^+} \beta_t = b\), then \(72(a + b)^2\) is equal to ______ ."),
  [],
  {"value": 98, "tolerance": 0},
  p(r"\(a + b = \lim_{t \to -1^+} (\alpha_t + \beta_t)\)",
    r"\(= \lim_{t \to -1^+} -\frac{(t + 2)^{1/6} - 1}{(t + 2)^{1/7} - 1}\) (0/0 form)",
    r"\(= \lim_{t \to -1^+} -\frac{\frac{1}{6}(t + 2)^{-5/6}}{\frac{1}{7}(t + 2)^{-6/7}} = -\frac{7}{6}\)",
    r"\(72(a + b)^2 = 72 \times \frac{49}{36} = 98\)"))

at(14)

q(25, "Integrals",
  p(r"If \(\int \left(\frac{1}{x} + \frac{1}{x^3}\right)\sqrt[23]{3x^{-24} + x^{-26}}\,dx = -\frac{\alpha}{3(\alpha + 1)}\left(3x^\beta + x^\gamma\right)^{\frac{\alpha + 1}{\alpha}} + C\), \(x \gt 0\), \((\alpha, \beta, \gamma \in \mathbb{Z})\), where C is the constant of integration, then \(\alpha + \beta + \gamma\) is equal to __________ ."),
  [],
  {"value": 19, "tolerance": 0},
  p(r"\(\int \left(\frac{1}{x} + \frac{1}{x^3}\right)\left(\frac{3}{x^{24}} + \frac{1}{x^{26}}\right)^{\frac{1}{23}}dx\)",
    r"\(\int \left(\frac{1}{x^2} + \frac{1}{x^4}\right)\left(\frac{3}{x} + \frac{1}{x^3}\right)^{\frac{1}{23}}dx\)",
    r"put \(\frac{3}{x} + \frac{1}{x^3} = t \Rightarrow \left(-\frac{3}{x^2} - \frac{3}{x^4}\right)dx = dt\), giving \(-\frac{1}{3}\int t^{1/23}\,dt\)",
    r"\(= -\frac{1}{3}\frac{t^{\frac{1}{23} + 1}}{\frac{1}{23} + 1} + C = -\frac{1}{3} \times \frac{23}{24} \times \left(\frac{3}{x} + \frac{1}{x^3}\right)^{\frac{24}{23}} + C\)",
    r"\(= -\frac{23}{72}\left(\frac{3}{x} + \frac{1}{x^3}\right)^{\frac{24}{23}} + C\) \(\therefore \alpha = 23, \beta = -1, \gamma = -3\)."))

paper.save()
