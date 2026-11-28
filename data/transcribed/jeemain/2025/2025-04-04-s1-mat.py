"""4 Apr 2025 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-04-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Vector Algebra",
  p(r"Consider two vectors \(\vec{u} = 3\hat{i} - \hat{j}\) and \(\vec{v} = 2\hat{i} + \hat{j} - \lambda\hat{k}, \lambda \gt 0\). The angle between them is given by \(\cos^{-1}\left(\frac{\sqrt{5}}{2\sqrt{7}}\right)\).",
    r"Let \(\vec{v} = \vec{v}_1 + \vec{v}_2\), where \(\vec{v}_1\) is parallel to \(\vec{u}\) and \(\vec{v}_2\) is perpendicular to \(\vec{u}\). Then the value \(|\vec{v}_1|^2 + |\vec{v}_2|^2\) is equal to:"),
  opts(r"\(\frac{25}{2}\)", "14", "10", r"\(\frac{23}{2}\)"),
  ["B"],
  p(r"\(\vec{u} \cdot \vec{v} = |\vec{u}|\,|\vec{v}| \cos\theta\)",
    r"\(\Rightarrow 5 = \sqrt{10} \cdot \sqrt{5 + \lambda^2} \cdot \frac{\sqrt{5}}{2\sqrt{7}}\)",
    r"\(\Rightarrow \lambda = 3\)",
    r"\(\vec{u} = 3\hat{i} - \hat{j}\), \(\vec{v} = 2\hat{i} + \hat{j} - \lambda\hat{k}\)",
    r"Now, \(\vec{v}_1 = (\vec{v} \cdot \hat{u})\,\hat{u} = \frac{3\hat{i} - \hat{j}}{2}\)",
    r"\(\vec{v}_2 = \vec{v} - \vec{v}_1 = \frac{\hat{i} + 3\hat{j} - 6\hat{k}}{2}\)",
    r"\(|\vec{v}_1|^2 + |\vec{v}_2|^2 = \frac{9 + 1}{4} + \frac{1 + 9 + 36}{4} = 14\)"))

q(2, "Inverse Trigonometric Functions",
  p(r"Considering the principal values of the inverse trigonometric functions, \(\sin^{-1}\left(\frac{\sqrt{3}}{2}x + \frac{1}{2}\sqrt{1 - x^2}\right), -\frac{1}{2} \lt x \lt \frac{1}{\sqrt{2}}\), is equal to"),
  opts(r"\(\frac{-5\pi}{6} - \sin^{-1}x\)", r"\(\frac{5\pi}{6} - \sin^{-1}x\)", r"\(\frac{\pi}{4} + \sin^{-1}x\)", r"\(\frac{\pi}{6} + \sin^{-1}x\)"),
  ["D"],
  p(r"\(y = \sin^{-1}\left(\frac{\sqrt{3}}{2}x + \frac{1}{2}\sqrt{1 - x^2}\right)\)",
    r"\(= \sin^{-1}\left(x\sqrt{1 - \frac{1}{2^2}} + \frac{1}{2}\sqrt{1 - x^2}\right)\)",
    r"\(= \sin^{-1}\frac{1}{2} + \sin^{-1}x = \frac{\pi}{6} + \sin^{-1}x\)"))

at(3)

q(3, "Binomial Theorem",
  p(r"For an integer \(n \ge 2\), if the arithmetic mean of all coefficients in the binomial expansion of \((x + y)^{2n-3}\) is 16, then the distance of the point \(P(2n - 1, n^2 - 4n)\) from the line \(x + y = 8\) is:"),
  opts(r"\(\sqrt{2}\)", r"\(5\sqrt{2}\)", r"\(2\sqrt{2}\)", r"\(3\sqrt{2}\)"),
  ["D"],
  p(r"\(\therefore \frac{{}^{2n-3}C_0 + {}^{2n-3}C_1 + {}^{2n-3}C_2 + \ldots + {}^{2n-3}C_{2n-3}}{2n - 2} = 16\)",
    r"\(2^{2n-3} = 16(2n - 2) = 2^5(n - 1)\)",
    r"\(\Rightarrow 2^{2n-8} = (n - 1)\)",
    r"\(\Rightarrow n = 5\)",
    r"\(\therefore (2n - 1, n^2 - 4n) \equiv (9, 5)\)",
    r"\(\therefore\) Required length \(= \left|\frac{9 + 5 - 8}{\sqrt{1 + 1}}\right| = 3\sqrt{2}\)"))

q(4, "Complex Numbers and Quadratic Equations",
  p(r"Consider the equation \(x^2 + 4x - n = 0\), where \(n \in [20, 100]\) is a natural number. Then the number of all distinct values of n, for which the given equation has integral roots, is equal to:"),
  opts("7", "8", "5", "6"),
  ["D"],
  p(r"D = Perfect square",
    r"\(16 + 4n = \ell^2\)",
    r"\(n = \frac{\ell^2 - 16}{4}\)",
    r"\(\ell = 6 \Rightarrow n = 5\); \(\ell = 8 \Rightarrow n = 12\); \(\ell = 10 \Rightarrow n = 21\); ...",
    r"Values of n are 21, 32, 45, 60, 77, 96",
    r"So total values of n = 6"))

q(5, "Probability",
  p(r"The probability, of forming a 12 persons committee from 4 engineers, 2 doctors and 10 professors containing at least 3 engineers and at least 1 doctor, is:"),
  opts(r"\(\frac{19}{26}\)", r"\(\frac{103}{182}\)", r"\(\frac{129}{182}\)", r"\(\frac{17}{26}\)"),
  ["C"],
  p(r"Engineers = 4, Doctors = 2, Professors = 10",
    r"\(n(S) = {}^{16}C_{12} = {}^{16}C_4 = 14 \times 13 \times 10\)",
    r"<table><tr><th>Eng.</th><th>Dr.</th><th>Pr.</th><th>Ways</th></tr>"
    r"<tr><td>3</td><td>1</td><td>8</td><td>\({}^4C_3 \times {}^2C_1 \times {}^{10}C_8 = 4 \times 2 \times 45 = 360\)</td></tr>"
    r"<tr><td>4</td><td>1</td><td>7</td><td>\({}^4C_4 \times {}^2C_1 \times {}^{10}C_7 = 1 \times 2 \times 120 = 240\)</td></tr>"
    r"<tr><td>3</td><td>2</td><td>7</td><td>\({}^4C_3 \times {}^2C_2 \times {}^{10}C_7 = 4 \times 1 \times 120 = 480\)</td></tr>"
    r"<tr><td>4</td><td>2</td><td>6</td><td>\({}^4C_4 \times {}^2C_2 \times {}^{10}C_6 = 1 \times 1 \times 210 = 210\)</td></tr></table>",
    r"\(\therefore n(A) = 1290\)",
    r"\(\therefore P(\text{Reqd.}) = \frac{n(A)}{n(S)} = \frac{1290}{14 \times 13 \times 10} = \frac{129}{14 \times 13} = \frac{129}{182}\)"))

at(4)

q(6, "Conic Sections",
  p(r"The length of the latus-rectum of the ellipse, whose foci are \((2, 5)\) and \((2, -3)\) and eccentricity is \(\frac{4}{5}\), is"),
  opts(r"\(\frac{18}{5}\)", r"\(\frac{50}{3}\)", r"\(\frac{10}{3}\)", r"\(\frac{6}{5}\)"),
  ["A"],
  p(r"\(\therefore 2ae = \sqrt{64} = 8\)",
    r"\(\Rightarrow ae = 4 \Rightarrow a = 5\) (as \(e = 4/5\))",
    r"\(a^2 - b^2 = 16 \Rightarrow b^2 = 9\)",
    r"\(\therefore \ell(\text{L.R.}) = \frac{2b^2}{a} = \frac{18}{5}\)"))

q(7, "Limits and Derivatives",
  p(r"Let \(f : \mathbb{R} \rightarrow \mathbb{R}\) be a continuous function satisfying \(f(0) = 1\) and \(f(2x) - f(x) = x\) for all \(x \in \mathbb{R}\). If \(\lim_{n \to \infty}\left\lbrace f(x) - f\left(\frac{x}{2^n}\right)\right\rbrace = G(x)\), then \(\sum_{r=1}^{10} G(r^2)\) is equal to"),
  opts("215", "540", "420", "385"),
  ["D"],
  p(r"\(f(2x) - f(x) = x\)",
    r"\(f(x) - f\left(\frac{x}{2}\right) = \frac{x}{2}\) ...(1)",
    r"\(f\left(\frac{x}{2}\right) - f\left(\frac{x}{2^2}\right) = \frac{x}{2^2}\) ...(2)",
    r"\(f\left(\frac{x}{2^{n-1}}\right) - f\left(\frac{x}{2^n}\right) = \frac{x}{2^n}\)",
    r"Adding, \(f(x) - f\left(\frac{x}{2^n}\right) = \frac{x}{2} + \frac{x}{2^2} + \ldots + \frac{x}{2^n} = \frac{\frac{x}{2}\left(1 - \left(\frac{1}{2}\right)^n\right)}{1 - \frac{1}{2}}\)",
    r"\(\Rightarrow f(x) - f\left(\frac{x}{2^n}\right) = x\left(1 - \frac{1}{2^n}\right)\)",
    r"\(\lim_{n \to \infty}\left(f(x) - f\left(\frac{x}{2^n}\right)\right) = x(1 - 0) = x = G(x)\)",
    r"\(\sum_{r=1}^{10} G(r^2) = 1^2 + 2^2 + \ldots + 10^2 = \frac{10 \cdot 11 \cdot 21}{6} = 385\)"))

at(5)

q(8, "Sequences and Series",
  p(r"Let \(A = \left\lbrace 1, 6, 11, 16, \ldots\right\rbrace\) and \(B = \left\lbrace 9, 16, 23, 30, \ldots\right\rbrace\) be the sets consisting of the first 2025 terms of two arithmetic progressions. Then \(n(A \cup B)\) is:"),
  opts("4027", "4003", "3814", "3761"),
  ["D"],
  p(r"Common first term = 16",
    r"and common difference of common term be 35",
    r"Last term of set A is \(= 1 + 2024 \times 5 = 10121\)",
    r"Last term of set B \(= 9 + 2024 \times 7 = 14168 + 9 = 14177\)",
    r"Now let number of common terms be n.",
    r"\(16 + (n - 1) \times 35 \le 10121\)",
    r"\(35n - 19 \le 10121\)",
    r"\(35n \le 10140\)",
    r"\(n \le 289.7\)",
    r"So 289 terms are common",
    r"Now \(n(A \cup B) = 2025 + 2025 - 289 = 3761\)"))

q(9, "Differential Equations",
  p(r"Let \(f : [0, \infty) \rightarrow \mathbb{R}\) be a differentiable function such that \(f(x) = 1 - 2x + \int_0^x e^{x-t} f(t)\,dt\) for all \(x \in [0, \infty)\). Then the area of the region bounded by \(y = f(x)\) and the coordinate axes is"),
  opts("2", r"\(\sqrt{2}\)", r"\(\sqrt{5}\)", r"\(\frac{1}{2}\)"),
  ["D"],
  p(r"\(f(x) = 1 - 2x + \int_0^x e^{x-t} f(t)\,dt\)",
    r"\(\Rightarrow f(x) = 1 - 2x + e^x \int_0^x e^{-t} f(t)\,dt\)",
    r"Diff. w.r.t. x: \(f'(x) = 0 - 2 + e^x \cdot e^{-x} f(x) + e^x \int_0^x e^{-t} f(t)\,dt\)",
    r"\(\Rightarrow f'(x) = -2 + f(x) + f(x) - 1 + 2x \Rightarrow \frac{dy}{dx} - 2y = 2x - 3\) (Linear Eqn.)",
    r"I.F. \(= e^{-2x}\) \(\therefore\) Solution is, \(y \cdot e^{-2x} = \int (2x - 3) e^{-2x}\,dx + c\)",
    r"\(\Rightarrow y = 1 - x + ce^{2x}\); \(\because f(0) = 1 \therefore c = 0 \therefore y = 1 - x\)",
    r"The line \(x + y = 1\) meets the axes at \((1, 0)\) and \((0, 1)\).",
    r"\(\therefore\) Area \(= \frac{1}{2} \cdot 1 \cdot 1 = \frac{1}{2}\)"))

at(6)

q(10, "Straight Lines",
  p(r"Let the three sides of a triangle are on the lines \(4x - 7y + 10 = 0\), \(x + y = 5\) and \(7x + 4y = 15\). Then the distance of its orthocentre from the orthocentre of the triangle formed by the lines \(x = 0\), \(y = 0\) and \(x + y = 1\) is:"),
  opts(r"\(\sqrt{5}\)", "5", r"\(\sqrt{20}\)", "20"),
  ["A"],
  p(r"\(L_1 \perp L_3\). Orthocentre is point of intersection of \(L_1 : 4x - 7y + 10 = 0\) & \(L_3 : 7x + 4y - 15 = 0\).",
    r"\(\therefore H(1, 2)\)",
    r"\(\Rightarrow\) Orthocentre of triangle formed by \(x = 0\), \(y = 0\), \(x + y = 1\) is \(O(0, 0)\)",
    r"\(\therefore\) Distance, \(OH = \sqrt{(1 - 0)^2 + (2 - 0)^2} = \sqrt{5}\)"))

q(11, "Relations and Functions",
  p(r"Consider the sets \(A = \left\lbrace (x, y) \in \mathbb{R} \times \mathbb{R} : x^2 + y^2 = 25\right\rbrace\), \(B = \left\lbrace (x, y) \in \mathbb{R} \times \mathbb{R} : x^2 + 9y^2 = 144\right\rbrace\), \(C = \left\lbrace (x, y) \in \mathbb{Z} \times \mathbb{Z} : x^2 + y^2 \le 4\right\rbrace\) and \(D = A \cap B\). The total number of one-one functions from the set D to the set C is:"),
  opts("15120", "18290", "17160", "19320"),
  ["C"],
  p(img(11, 6, (160, 699, 540, 912), "Circle x^2 + y^2 = 25 and ellipse x^2 + 9y^2 = 144 intersecting in four points"),
    r"\(n(A \cap B) = n(D) = 4\)",
    r"\(n(C) = 13\)",
    img(11, 6, (240, 955, 520, 1178), "Lattice points inside the circle x^2 + y^2 = 4"),
    r"\(\therefore\) Number of one-one functions \(= {}^{13}P_4 = 13 \cdot 12 \cdot 11 \cdot 10 = 17160\)"))

q(12, "Sequences and Series",
  p(r"\(1 + 3 + 5^2 + 7 + 9^2 + \ldots\) upto 40 terms is equal to:"),
  opts("43890", "33980", "41880", "40870"),
  ["C"],
  p(r"\(\sum_{r=1}^{20} (4r - 3)^2 + \sum_{r=1}^{20} (4r - 1)\)",
    r"\(= \sum (16r^2 - 24r + 9 + 4r - 1)\)",
    r"\(= \sum_{r=1}^{20} (16r^2 - 20r + 8)\)",
    r"\(= \frac{16 \times 20 \times 21 \times 41}{6} - \frac{20 \times 20 \times 21}{2} + 160\)",
    r"\(= 16 \times 70 \times 41 - 10 \times 420 + 160\)",
    r"\(= 41880\)"))

at(7)

q(13, "Binomial Theorem",
  p(r"In the expansion of \(\left(\sqrt[3]{2} + \frac{1}{\sqrt[3]{3}}\right)^n\), \(n \in \mathbb{N}\), if the ratio of 15<sup>th</sup> term from the beginning to the 15<sup>th</sup> term from the end is \(\frac{1}{6}\), then the value of \({}^nC_3\) is:"),
  opts("1040", "2300", "4060", "4960"),
  ["B"],
  p(r"\(\therefore T_{15}\) from beginning \(= {}^nC_{14}\left(2^{\frac{1}{3}}\right)^{n-14}\left(3^{-\frac{1}{3}}\right)^{14}\)",
    r"\(T_{15}\) from end \(= {}^nC_{14}\left(3^{-\frac{1}{3}}\right)^{n-14}\left(2^{\frac{1}{3}}\right)^{14}\)",
    r"\(\frac{{}^nC_{14}\, 2^{\frac{n-14}{3}} \cdot 3^{-\frac{14}{3}}}{{}^nC_{14}\, 2^{\frac{14}{3}} \cdot 3^{-\frac{n-14}{3}}} = \frac{1}{6}\)",
    r"\(2^{\frac{n-28}{3}} \cdot 3^{\frac{n-28}{3}} = \frac{1}{6} = 6^{-1}\)",
    r"\(\frac{n - 28}{3} = -1 \Rightarrow n = 25\)",
    r"\(\therefore {}^nC_3 = {}^{25}C_3 = \frac{25 \times 24 \times 23}{3 \times 2 \times 1} = 2300\)"))

q(14, "Three Dimensional Geometry",
  p(r"Let the shortest distance between the lines \(\frac{x - 3}{3} = \frac{y - \alpha}{-1} = \frac{z - 3}{1}\) and \(\frac{x + 3}{-3} = \frac{y + 7}{2} = \frac{z - \beta}{4}\) be \(3\sqrt{30}\). Then the positive value of \(5\alpha + \beta\) is"),
  opts("40", "48", "46", "42"),
  ["C"],
  p(r"S.D. \(= \left|\frac{(\vec{a}_2 - \vec{a}_1) \cdot (\vec{b}_1 \times \vec{b}_2)}{|\vec{b}_1 \times \vec{b}_2|}\right|\)",
    r"\(\Rightarrow \vec{b}_1 \times \vec{b}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 3 & -1 & 1 \\ -3 & 2 & 4 \end{vmatrix} = -3(2\hat{i} + 5\hat{j} - \hat{k})\)",
    r"\(\therefore\) S.D. \(= \left|\frac{(6\hat{i} + (\alpha + 7)\hat{j} + (3 - \beta)\hat{k}) \cdot 3(-2\hat{i} - 5\hat{j} + \hat{k})}{3\sqrt{4 + 25 + 1}}\right| = 3\sqrt{30}\)",
    r"\(\Rightarrow |5\alpha + \beta + 44| = 90 \Rightarrow 5\alpha + \beta = 90 - 44 = 46\)"))

at(8)

q(15, "Integrals",
  p(r"The value of \(\int_{-1}^{1} \frac{(1 + \sqrt{|x| - x})e^x + (\sqrt{|x| - x})e^{-x}}{e^x + e^{-x}}\,dx\) is equal to"),
  opts(r"\(1 + \frac{2\sqrt{2}}{3}\)", r"\(3 - \frac{2\sqrt{2}}{3}\)", r"\(2 + \frac{2\sqrt{2}}{3}\)", r"\(1 - \frac{2\sqrt{2}}{3}\)"),
  ["A"],
  p(r"Using \(\int_{-a}^{a} f(x)\,dx = \int_0^a (f(x) + f(-x))\,dx\), we obtain",
    r"Given integral",
    r"\(= \int_0^1 \frac{(1 + \sqrt{|x| - x})e^x + (\sqrt{|x| - x})e^{-x} + (1 + \sqrt{|x| + x})e^{-x} + (\sqrt{|x| + x})e^x}{e^x + e^{-x}}\,dx\)",
    r"\(= \int_0^1 \frac{e^x + e^{-x} + (\sqrt{|x| - x})(e^x + e^{-x}) + (\sqrt{|x| + x})(e^{-x} + e^x)}{e^x + e^{-x}}\,dx\)",
    r"\(= \int_0^1 \left(1 + \sqrt{|x| - x} + \sqrt{|x| + x}\right)dx = \int_0^1 (1 + \sqrt{2x})\,dx\)",
    r"\(= 1 + \sqrt{2} \cdot \left[\frac{x^{\frac{3}{2}}}{\frac{3}{2}}\right]_0^1 = 1 + \frac{2\sqrt{2}}{3}\)"))

q(16, "Trigonometric Functions",
  p(r"If \(10\sin^4\theta + 15\cos^4\theta = 6\), then the value of \(\frac{27\,\text{cosec}^6\theta + 8\sec^6\theta}{16\sec^8\theta}\) is"),
  opts(r"\(\frac{2}{5}\)", r"\(\frac{1}{5}\)", r"\(\frac{3}{5}\)", r"\(\frac{3}{4}\)"),
  ["A"],
  p(r"Let \(\sin^2\theta = t\)",
    r"\(10t^2 + 15(1 - t)^2 = 6\)",
    r"\(25t^2 - 30t + 9 = 0\)",
    r"\(t = \frac{3}{5}\)",
    r"\(\sin^2\theta = \frac{3}{5}\), \(\cos^2\theta = \frac{2}{5}\)",
    r"Now \(\frac{27\,\text{cosec}^6\theta + 8\sec^6\theta}{16\sec^8\theta} = \frac{27\left(\frac{125}{27}\right) + 8\left(\frac{125}{8}\right)}{16 \times \frac{625}{16}}\)",
    r"\(= \frac{125 + 125}{625} = \frac{10}{25} = \frac{2}{5}\)"))

at(9)

q(17, "Relations and Functions",
  p(r"Let \(f, g : (1, \infty) \rightarrow \mathbb{R}\) be defined as \(f(x) = \frac{2x + 3}{5x + 2}\) and \(g(x) = \frac{2 - 3x}{1 - x}\). If the range of the function \(fog : [2, 4] \rightarrow \mathbb{R}\) is \([\alpha, \beta]\), then \(\frac{1}{\beta - \alpha}\) is equal to"),
  opts("2", "68", "56", "29"),
  ["C"],
  p(r"\(f(g(x)) = \frac{2g(x) + 3}{5g(x) + 2} = \frac{9x - 7}{17x - 12} = h(x)\) (Let)",
    r"\(h'(x) = \frac{11}{(17x - 12)^2} \gt 0 \;\forall\; x \in [2, 4]\)",
    r"h(x) is M.I.",
    r"\(h(2) = \frac{1}{2}\), \(h(4) = \frac{29}{56}\); Range \(= \left[\frac{1}{2}, \frac{29}{56}\right]\)",
    r"\(\therefore \beta - \alpha = \frac{1}{56} \therefore \frac{1}{\beta - \alpha} = 56\)"))

q(18, "Three Dimensional Geometry",
  p(r"Let A and B be two distinct points on the line \(L : \frac{x - 6}{3} = \frac{y - 7}{2} = \frac{z - 7}{-2}\). Both A and B are at a distance \(2\sqrt{17}\) from the foot of perpendicular drawn from the point \((1, 2, 3)\) on the line L. If O is the origin, then \(\overrightarrow{OA} \cdot \overrightarrow{OB}\) is equal to"),
  opts("62", "49", "47", "21"),
  ["C"],
  p(r"Let \(P(1, 2, 3)\) and \(Q(6 + 3\lambda, 7 + 2\lambda, 7 - 2\lambda)\) is foot of perpendicular on L.",
    r"\(\therefore\) Direction ratios of PQ \(= 5 + 3\lambda, 5 + 2\lambda, 4 - 2\lambda\)",
    r"\(\therefore PQ \perp L \therefore 3(5 + 3\lambda) + 2(5 + 2\lambda) - 2(4 - 2\lambda) = 0 \Rightarrow \lambda = -1\)",
    r"\(\therefore Q(3, 5, 9)\)",
    r"\(\therefore\) Line passing through Q and parallel to L is,",
    r"\(\frac{x - 3}{\frac{3}{\sqrt{17}}} = \frac{y - 5}{\frac{2}{\sqrt{17}}} = \frac{z - 9}{\frac{-2}{\sqrt{17}}} = \pm 2\sqrt{17}\)",
    r"\(\Rightarrow x = 3 \pm 6, y = 5 \pm 4, z = 9 \mp 4\)",
    r"\(\therefore A(9, 9, 5)\) and \(B(-3, 1, 13)\)",
    r"\(\therefore \overrightarrow{OA} \cdot \overrightarrow{OB} = -27 + 9 + 65 = 47\)"))

at(10)

q(19, "Limits and Derivatives",
  p(r"If \(\lim_{x \to 1^+} \frac{(x - 1)(6 + \lambda\cos(x - 1)) + \mu\sin(1 - x)}{(x - 1)^3} = -1\), where \(\lambda, \mu \in \mathbb{R}\), then \(\lambda + \mu\) is equal to"),
  opts("17", "20", "18", "19"),
  ["C"],
  p(r"\(\lim_{h \to 0} \frac{h(6 + \lambda\cos h) - \mu\sin h}{h^3} = -1\)",
    r"\(\lim_{h \to 0} \frac{h\left(6 + \lambda\left(1 - \frac{h^2}{2!} + \ldots\right)\right) - \mu\left(h - \frac{h^3}{3!}\right)}{h^3} = -1\)",
    r"\(\lim_{h \to 0} \frac{(6 + \lambda - \mu) + \left(-\frac{\lambda}{2} + \frac{\mu}{6}\right)h^2}{h^2} = -1\)",
    r"\(\Rightarrow 6 + \lambda - \mu = 0\) and \(-\frac{\lambda}{2} + \frac{\mu}{6} = -1\)",
    r"\(\mu = \lambda + 6 \therefore -\frac{\lambda}{2} + \frac{\lambda + 6}{6} = -1\)",
    r"\(-3\lambda + \lambda + 6 = -6\)",
    r"\(\Rightarrow 2\lambda = 12 \therefore \lambda = 6\) and \(\mu = 12\)",
    r"\(\therefore \lambda + \mu = 6 + 12 = 18\)"))

q(20, "Probability",
  p(r"A box contains 10 pens of which 3 are defective. A sample of 2 pens is drawn at random and let X denote the number of defective pens. Then the variance of X is"),
  opts(r"\(\frac{11}{15}\)", r"\(\frac{28}{75}\)", r"\(\frac{3}{5}\)", r"\(\frac{2}{15}\)"),
  ["B"],
  p(r"<table><tr><th>x</th><td>0</td><td>1</td><td>2</td></tr>"
    r"<tr><th>P(x)</th><td>\(\frac{{}^7C_2}{{}^{10}C_2}\)</td><td>\(\frac{{}^7C_1 \times {}^3C_1}{{}^{10}C_2}\)</td><td>\(\frac{{}^3C_2}{{}^{10}C_2}\)</td></tr></table>",
    r"Variance \(= \sum P_i (x_i)^2 - \left(\sum P_i x_i\right)^2\)",
    r"\(= \left(0 + \frac{21}{45} \times 1^2 + \frac{3}{45} \times 2^2\right) - \left(0 + \frac{21}{45} \times 1 + \frac{3}{45} \times 2\right)^2\)",
    r"\(= \frac{33}{45} - \left(\frac{27}{45}\right)^2\)",
    r"\(= \frac{11}{15} - \left(\frac{3}{5}\right)^2\)",
    r"\(= \frac{55 - 27}{75} = \frac{28}{75}\)"))

at(11)

q(21, "Application of Integrals",
  p(r"If the area of the region \(\left\lbrace (x, y) : |x - 5| \le y \le 4\sqrt{x}\right\rbrace\) is A, then 3A is equal to ________."),
  [],
  {"value": 368, "tolerance": 0},
  p(img(21, 11, (228, 518, 840, 882), "Region between y = |x - 5| and y = 4 sqrt(x) from x = 1 to x = 25, shaded"),
    r"\(y = x - 5\) & \(y = 4\sqrt{x}\)",
    r"\(4\sqrt{x} = x - 5\)",
    r"\(x - 4\sqrt{x} - 5 = 0\)",
    r"\(\sqrt{x} = 5, \sqrt{x} = -1\)",
    r"\(x = 25\)",
    r"Solving \(y = 5 - x\) & \(y = 4\sqrt{x}\)",
    r"\(x + 4\sqrt{x} - 5 = 0\)",
    r"\(\sqrt{x} = 1 \Rightarrow x = 1\)",
    r"Required area",
    r"\(= \int_1^{25} 4\sqrt{x}\,dx - \frac{1}{2} \times 4 \times 4 - \frac{1}{2} \times 20 \times 20\)",
    r"\(= \left(4 \cdot x^{3/2} \cdot \frac{2}{3}\right)_1^{25} - 8 - 200\)",
    r"\(= \frac{8}{3}[25 \times 5 - 1] - 208 = \frac{8}{3} \times 124 - 208\)",
    r"\(A = \frac{992 - 624}{3}\). Now \(3A = 368\)"))

at(12)

q(22, "Continuity and Differentiability",
  p(r"Let m and n be the number of points at which the function \(f(x) = \max\left\lbrace x, x^3, x^5, \ldots, x^{21}\right\rbrace\), \(x \in \mathbb{R}\), is not differentiable and not continuous, respectively. Then m + n is equal to ________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(y = x, y = x^3, y = x^5, \ldots, y = x^{21}\)",
    r"\(x \in (0, 1)\) then, \(x \gt x^3 \gt x^5 \gt \ldots \gt x^{21}\) &",
    r"if \(x \gt 1\) then \(x \lt x^3 \lt x^5 \lt \ldots \lt x^{21}\); f is continuous everywhere",
    r"but not diff. at 3 points, \(x = 0, -1, 1\)",
    r"\(\therefore m + n = 3\)",
    img(22, 12, (165, 372, 495, 648), "Graphs of y = x, y = x^3 and y = x^5")))

q(23, "Matrices",
  p(r"Let \(A = \begin{bmatrix} \cos\theta & 0 & -\sin\theta \\ 0 & 1 & 0 \\ \sin\theta & 0 & \cos\theta \end{bmatrix}\). If for some \(\theta \in (0, \pi)\), \(A^2 = A^T\), then the sum of the diagonal elements of the matrix \((A + I)^3 + (A - I)^3 - 6A\) is equal to ________."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(A^2 = A^T \Rightarrow \begin{bmatrix} \cos\theta & 0 & -\sin\theta \\ 0 & 1 & 0 \\ \sin\theta & 0 & \cos\theta \end{bmatrix}\begin{bmatrix} \cos\theta & 0 & -\sin\theta \\ 0 & 1 & 0 \\ \sin\theta & 0 & \cos\theta \end{bmatrix} = \begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}\)",
    r"\(\Rightarrow \begin{bmatrix} \cos 2\theta & 0 & -\sin 2\theta \\ 0 & 1 & 0 \\ \sin 2\theta & 0 & \cos 2\theta \end{bmatrix} = \begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}\)",
    r"\(\Rightarrow \cos 2\theta = \cos\theta, \sin 2\theta = -\sin\theta \Rightarrow 2\cos^2\theta - \cos\theta - 1 = 0, \sin\theta(2\cos\theta + 1) = 0\)",
    r"\(\Rightarrow (\cos\theta - 1)(2\cos\theta + 1) = 0, \sin\theta(2\cos\theta + 1) = 0\)",
    r"\(\Rightarrow \cos\theta = 1, \sin\theta = 0\) or \(\cos\theta = -\frac{1}{2}\)",
    r"\(\Rightarrow \theta = 2n\pi\) or \(\theta = 2m\pi \pm \frac{2\pi}{3}\)",
    r"\(\because \theta \in (0, \pi) \therefore \theta = \frac{2\pi}{3}\) only",
    r"\(\therefore A = \begin{bmatrix} -\frac{1}{2} & 0 & -\frac{\sqrt{3}}{2} \\ 0 & 1 & 0 \\ \frac{\sqrt{3}}{2} & 0 & -\frac{1}{2} \end{bmatrix}\)",
    r"\(\Rightarrow AA^T = I \Rightarrow A(A^2) = AA^T \Rightarrow A^3 = I\)",
    r"\((A + I)^3 = A^3 + 3A^2 + 3A + I\)",
    r"\((A - I)^3 = A^3 - 3A^2 + 3A - I\)",
    r"\((A + I)^3 + (A - I)^3 - 6A = 2A^3 = 2I \Rightarrow\) Trace = 6"))

at(13)

q(24, "Conic Sections",
  p(r"Let C be the circle \(x^2 + (y - 1)^2 = 2\), \(E_1\) and \(E_2\) be two ellipses whose centres lie at the origin and major axes lie on x-axis and y-axis respectively. Let the straight line \(x + y = 3\) touch the curves C, \(E_1\) and \(E_2\) at \(P(x_1, y_1)\), \(Q(x_2, y_2)\) and \(R(x_3, y_3)\) respectively. Given that P is the mid-point of the line segment QR and \(PQ = \frac{2\sqrt{2}}{3}\), the value of \(9(x_1y_1 + x_2y_2 + x_3y_3)\) is equal to ________."),
  [],
  {"value": 46, "tolerance": 0},
  p(img(24, 13, (170, 794, 528, 1062), "Circle centred at (0, 1) touched by the line x + y = 3 at P(1, 2), with Q and R on the line"),
    r"P is the foot of perpendicular from \((0, 1)\) to line, \(x + y = 3\)",
    r"\(\therefore P(1, 2)\)",
    r"P is the mid-point of QR & \(PQ = \frac{2\sqrt{2}}{3}\)",
    r"\(\frac{x - 1}{-\frac{1}{\sqrt{2}}} = \frac{y - 2}{\frac{1}{\sqrt{2}}} = \pm\frac{2\sqrt{2}}{3} \Rightarrow x = 1 \mp \frac{2}{3}, y = 2 \pm \frac{2}{3}\)",
    r"\(Q\left(\frac{1}{3}, \frac{8}{3}\right)\), \(R\left(\frac{5}{3}, \frac{4}{3}\right)\)",
    r"\(\therefore 9(x_1y_1 + x_2y_2 + x_3y_3) = 46\)"))

at(14)

q(25, "Complex Numbers and Quadratic Equations",
  p(r"Let \(A = \left\lbrace z \in \mathbb{C} : |z - 2 - i| = 3\right\rbrace\), \(B = \left\lbrace z \in \mathbb{C} : \text{Re}(z - iz) = 2\right\rbrace\) and \(S = A \cap B\). Then \(\sum_{z \in S} |z|^2\) is equal to ________."),
  [],
  {"value": 22, "tolerance": 0},
  p(r"\(|z - 2 - i| = 3 \Rightarrow (x - 2)^2 + (y - 1)^2 = 9\) ...(1)",
    r"\(\text{Re}(z - iz) = 2 \Rightarrow x + y = 2\) ...(2)",
    r"By (1) and (2) we get, \(x^2 - 3x - 2 = 0\)",
    r"\(\therefore x_1 + x_2 = 3, x_1x_2 = -2\) and",
    r"\(y^2 - y - 4 = 0\); \(y_1 + y_2 = 1\); \(y_1y_2 = -4\)",
    r"Now \(\sum_{z \in S} |z|^2 = x_1^2 + y_1^2 + x_2^2 + y_2^2\)",
    r"\(= (x_1 + x_2)^2 - 2x_1x_2 + (y_1 + y_2)^2 - 2y_1y_2 = 9 + 4 + 1 + 8 = 22\)"))

paper.save()
