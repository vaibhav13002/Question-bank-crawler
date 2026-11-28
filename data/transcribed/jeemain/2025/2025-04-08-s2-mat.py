"""8 Apr 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-08-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Straight Lines",
  p(r"A line passing through the point \(P(a, 0)\) makes an acute angle \(\alpha\) with the positive x-axis. Let this line be rotated about the point P through an angle \(\frac{\alpha}{2}\) in the clock-wise direction. If in the new position, the slope of the line is \(2 - \sqrt{3}\) and its distance from the origin is \(\frac{1}{\sqrt{2}}\), then the value of \(3a^2 \tan^2\alpha - 2\sqrt{3}\) is"),
  opts("8", "5", "4", "6"),
  ["C"],
  p(img(1, 3, (170, 515, 420, 690), "Line through P(a, 0) at angle alpha to the x-axis and the rotated line at angle alpha/2, with the perpendicular from the origin"),
    r"\(\tan\frac{\alpha}{2} = 2 - \sqrt{3}\)",
    r"\(\alpha = 30^\circ\)",
    r"\(y - 0 = (2 - \sqrt{3})(x - a)\)",
    r"\(\frac{1}{\sqrt{2}} = \frac{|(2 - \sqrt{3})a|}{\sqrt{4 + 3 - 4\sqrt{3} + 1}}\)",
    r"\(|a|(2 - \sqrt{3}) = \frac{2}{\sqrt{2}}\sqrt{2 - \sqrt{3}} \Rightarrow a = \frac{\sqrt{2}}{\sqrt{2 - \sqrt{3}}}\)",
    r"\(3a^2\tan^2\alpha - 2\sqrt{3} = 3 \times 2(2 + \sqrt{3})\frac{1}{3} - 2\sqrt{3} = 4\)"))

q(2, "Inverse Trigonometric Functions",
  p(r"The value of \(\cot^{-1}\left(\frac{\sqrt{1 + \tan^2(2)} - 1}{\tan(2)}\right) - \cot^{-1}\left(\frac{\sqrt{1 + \tan^2\left(\frac{1}{2}\right)} + 1}{\tan\left(\frac{1}{2}\right)}\right)\) is equal to"),
  opts(r"\(\pi - \frac{3}{2}\)", r"\(\pi - \frac{5}{4}\)", r"\(\pi + \frac{5}{2}\)", r"\(\pi + \frac{3}{2}\)"),
  ["B"],
  p(r"\(\cot^{-1}\left(\frac{-\sec 2 - 1}{\tan 2}\right) - \cot^{-1}\left(\frac{\sec(1/2) + 1}{\tan(1/2)}\right)\)",
    r"\(= \cot^{-1}\left(-\left(\frac{1 + \cos 2}{\sin 2}\right)\right) - \cot^{-1}\left(\frac{1 + \cos(1/2)}{\sin(1/2)}\right)\)",
    r"\(= \cot^{-1}(-\cot 1) - \cot^{-1}\left(\cot\left(\frac{1}{4}\right)\right)\)",
    r"\(= \pi - 1 - \frac{1}{4}\)",
    r"\(= \pi - \frac{5}{4}\)"))

at(4)

q(3, "Permutations and Combinations",
  p(r"There are 12 points in a plane, no three of which are in the same straight line, except 5 points which are collinear. Then the total number of triangles that can be formed with the vertices at any of these 12 points is"),
  opts("200", "230", "220", "210"),
  ["D"],
  p(r"\({}^{12}C_3 - {}^5C_3 = 210\)"))

q(4, "Conic Sections",
  p(r"Let the ellipse \(3x^2 + py^2 = 4\) pass through the centre C of the circle \(x^2 + y^2 - 2x - 4y - 11 = 0\) of radius r. Let \(f_1, f_2\) be the focal distances of the point C on the ellipse. Then \(6f_1f_2 - r\) is equal to"),
  opts("70", "74", "78", "68"),
  ["A"],
  p(r"Center \(C(1, 2)\) \(\therefore p = \frac{1}{4}\)",
    r"Ellipse: \(\frac{x^2}{4/3} + \frac{y^2}{16} = 1\) \((b \gt a)\)",
    r"\(f_1f_2 = (b - ey_1)(b + ey_1) = b^2 - e^2y_1^2 = 16 - \frac{11}{12} \times 4\)",
    r"\(6f_1f_2 = 96 - 22 = 74\)",
    r"\(6f_1f_2 - r = 74 - 4 = 70\)"))

q(5, "Integrals",
  p(r"The integral \(\int_{-1}^{3/2} \left(\left|\pi^2 x \sin(\pi x)\right|\right) dx\) is equal to :"),
  opts(r"\(1 + 3\pi\)", r"\(4 + \pi\)", r"\(3 + 2\pi\)", r"\(2 + 3\pi\)"),
  ["A"],
  p(r"\(I = \int_{-1}^{3/2} \left|\pi^2 x \sin\pi x\right| dx = \int_{-1}^{3/2} \pi\left|\pi x \sin\pi x\right| dx\)",
    r"\(I = \int_{-\pi}^{3\pi/2} |t \sin t|\,dt\) &emsp; (let \(\pi x = t \Rightarrow \pi\,dx = dt\))",
    r"\(I = 2\int_0^{\pi} |t \sin t|\,dt + \int_{\pi}^{3\pi/2} |t \sin t|\,dt\)",
    r"\(I = 2\int_0^{\pi} t \sin t\,dt - \int_{\pi}^{3\pi/2} t \sin t\,dt\)",
    r"\(I = 2\left(\left(t(-\cos t)\right)_0^{\pi} - \int_0^{\pi} (-\cos t)\,dt\right) - \left(\left(t(-\cos t)\right)_{\pi}^{3\pi/2} - \int_{\pi}^{3\pi/2} (-\cos t)\,dt\right)\)",
    r"\(I = 2\left(\pi \cdot 1 + (\sin t)_0^{\pi}\right) - \left(\pi \cdot (-1) + (\sin t)_{\pi}^{3\pi/2}\right)\)",
    r"\(I = 2\pi + \pi + 1 = 1 + 3\pi\)"))

at(5)

q(6, "Three Dimensional Geometry",
  p(r"Let the values of \(\lambda\) for which the shortest distance between the lines \(\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}\) and \(\frac{x - \lambda}{3} = \frac{y - 4}{4} = \frac{z - 5}{5}\) is \(\frac{1}{\sqrt{6}}\) be \(\lambda_1\) and \(\lambda_2\). Then the radius of the circle passing through the points \((0, 0)\), \((\lambda_1, \lambda_2)\) and \((\lambda_2, \lambda_1)\) is :"),
  opts(r"\(\frac{\sqrt{2}}{3}\)", "3", r"\(\frac{5\sqrt{2}}{3}\)", "4"),
  ["C"],
  p(r"S.D. \(= \left|\frac{\left((\lambda - 1)\hat{i} + (4 - 2)\hat{j} + (5 - 3)\hat{k}\right) \cdot (\vec{b} \times \vec{d})}{|\vec{b} \times \vec{d}|}\right|\)",
    r"where \(\vec{b} \times \vec{d} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 4 \\ 3 & 4 & 5 \end{vmatrix} = -\hat{i} + 2\hat{j} - \hat{k}\)",
    r"Now \(\frac{1}{\sqrt{6}} = \left|\frac{(-\lambda + 1) + 4 - 2}{\sqrt{6}}\right|\)",
    r"\(3 - \lambda = \pm 1\)",
    r"\(\lambda = 2, 4\)",
    r"Let circle, \(x^2 + y^2 + 2gx + 2fy = 0\) (through origin)",
    r"it also passes through \((2, 4)\) & \((4, 2)\)",
    r"\(16 + 4 + 4g + 8f = 0\)",
    r"\(4 + 16 + 8g + 4f = 0\)",
    r"Solving \(f = -\frac{5}{3}\), \(g = \frac{-5}{3}\)",
    r"Circle radius \(= \sqrt{g^2 + f^2} = \sqrt{\frac{25}{9} \times 2} = \frac{5\sqrt{2}}{3}\)"))

at(6)

q(7, "Complex Numbers and Quadratic Equations",
  p(r"Let \(A = \left\lbrace \theta \in [0, 2\pi] : 1 + 10\,\text{Re}\left(\frac{2\cos\theta + i\sin\theta}{\cos\theta - 3i\sin\theta}\right) = 0\right\rbrace\). Then \(\sum_{\theta \in A} \theta^2\) is equal to :"),
  opts(r"\(8\pi^2\)", r"\(\frac{21}{4}\pi^2\)", r"\(\frac{27}{4}\pi^2\)", r"\(6\pi^2\)"),
  ["B"],
  p(r"Real part of \(\frac{2\cos\theta + i\sin\theta}{\cos\theta - 3i\sin\theta} = \frac{2\cos^2\theta - 3\sin^2\theta}{\cos^2\theta + 9\sin^2\theta}\)",
    r"Now, \(1 + 10\left(\frac{2\cos^2\theta - 3\sin^2\theta}{\cos^2\theta + 9\sin^2\theta}\right) = 0\)",
    r"\(\cos^2\theta + 9\sin^2\theta + 20\cos^2\theta - 30\sin^2\theta = 0\)",
    r"\(\tan^2\theta = 1\)",
    r"\(\Rightarrow \theta = \frac{\pi}{4}, \frac{3\pi}{4}, \frac{5\pi}{4}, \frac{7\pi}{4}\)",
    r"\(\sum_{\theta \in A} \theta^2 = \frac{\pi^2}{16} + \frac{9\pi^2}{16} + \frac{25\pi^2}{16} + \frac{49\pi^2}{16} = \frac{21\pi^2}{4}\)"))

q(8, "Determinants",
  p(r"Let \(A = \begin{bmatrix} 2 & 2 + p & 2 + p + q \\ 4 & 6 + 2p & 8 + 3p + 2q \\ 6 & 12 + 3p & 20 + 6p + 3q \end{bmatrix}\). If \(\det(\text{adj}(\text{adj}(3A))) = 2^m \cdot 3^n\), \(m, n \in \mathbb{N}\), then \(m + n\) is equal to :"),
  opts("22", "20", "26", "24"),
  ["D"],
  p(r"\(|A| = \begin{vmatrix} 2 & 2 + p & 2 + p + q \\ 0 & 2 & 4 + p \\ 0 & 6 & 14 + 3p \end{vmatrix}\) &emsp; \(R_2 \to R_2 - 2R_1\), \(R_3 \to R_3 - 3R_1\)",
    r"\(|A| = 2(28 + 6p - 24 - 6p) = 8\)",
    r"Now, \(|\text{adj}(\text{adj}(3A))| = |3A|^{(3-1)^2} = |3A|^4 = (3^3)^4\,|A|^4 = 3^{12} \cdot 2^{12}\)",
    r"\(m + n = 12 + 12 = 24\)"))

q(9, "Sequences and Series",
  p(r"If \(\frac{1}{1^4} + \frac{1}{2^4} + \frac{1}{3^4} + \ldots\infty = \frac{\pi^4}{90}\), \(\frac{1}{1^4} + \frac{1}{3^4} + \frac{1}{5^4} + \ldots\infty = \alpha\), \(\frac{1}{2^4} + \frac{1}{4^4} + \frac{1}{6^4} + \ldots\infty = \beta\), then \(\frac{\alpha}{\beta}\) is equal to :"),
  opts("23", "18", "15", "14"),
  ["C"],
  p(r"\(\left(\frac{1}{1^4} + \frac{1}{3^4} + \frac{1}{5^4} + \ldots\infty\right) + \frac{1}{2^4}\left(\frac{1}{1^4} + \frac{1}{2^4} + \frac{1}{3^4} + \ldots\infty\right) = \frac{\pi^4}{90}\)",
    r"\(\alpha + \frac{1}{2^4}\left(\frac{\pi^4}{90}\right) = \frac{\pi^4}{90}\)",
    r"\(\alpha = \frac{\pi^4}{90}\left(1 - \frac{1}{16}\right) = \frac{\pi^4 \cdot 15}{90 \cdot 16} = \frac{\pi^4}{6 \times 16}\)",
    r"Now, \(\beta = \frac{\pi^4}{90} \cdot \left(\frac{1}{2^4}\right)\)",
    r"\(\frac{\alpha}{\beta} = 15\)"))

at(7)

q(10, "Binomial Theorem",
  p(r"The number of integral terms in the expansion of \(\left(5^{\frac{1}{2}} + 7^{\frac{1}{8}}\right)^{1016}\) is :"),
  opts("127", "130", "129", "128"),
  ["D"],
  p(r"\(T_{r+1} = {}^{1016}C_r \cdot 5^{\frac{1016 - r}{2}} \cdot 7^{\frac{r}{8}}\)",
    r"for rational terms",
    r"\(\frac{1016 - r}{2}\) \(\Rightarrow\) \(r = 0, 2, 4, \ldots, 1016\)",
    r"and \(\frac{r}{8}\) = integer \(\Rightarrow\) \(r = 0, 8, 16, \ldots, 1016\)",
    r"Common \(r = 0, 8, 16, \ldots, 1016\)",
    r"\(1016 = 0 + (n - 1) \times 8\)",
    r"\(1024 = 8n\)",
    r"\(n = 128\)"))

q(11, "Complex Numbers and Quadratic Equations",
  p(r"The sum of the squares of the roots of \(|x - 2|^2 + |x - 2| - 2 = 0\) and the squares of the roots of \(x^2 - 2|x - 3| - 5 = 0\), is"),
  opts("24", "30", "26", "36"),
  ["D"],
  p(r"\(|x - 2|^2 + |x - 2| - 2 = 0\)",
    r"\(t^2 + t - 2 = 0\)",
    r"\((t + 2)(t - 1) = 0\)",
    r"\(t = 1, -2\)",
    r"\(|x - 2| = 1, -2\)",
    r"\(x - 2 = \pm 1\)",
    r"\(x = 3, 1\)",
    r"Again: \(x^2 - 2|x - 3| - 5 = 0\)",
    r"<table><tr><th>If \(x \ge 3\) then</th><th>If \(x \lt 3\) then</th></tr>"
    r"<tr><td>\(x^2 - 2x + 6 - 5 = 0\)<br>\(x^2 - 2x + 1 = 0\)<br>\(x = 1\) rejected</td>"
    r"<td>\(x^2 + 2x - 6 - 5 = 0\)<br>\(x^2 + 2x - 11 = 0\)<br>\(x = \frac{-2 \pm \sqrt{4 + 44}}{2}\)<br>\(x = -1 \pm \sqrt{12}\) Selected</td></tr></table>",
    r"Now sum of square of roots \(= 3^2 + 1^2 + (-1 + \sqrt{12})^2 + (-1 - \sqrt{12})^2\)",
    r"\(= 10 + 12 + 1 - 2\sqrt{12} + 12 + 1 + 2\sqrt{12} = 36\)"))

at(8)

q(12, "Limits and Derivatives",
  p(r"Given below are two statements :",
    r"Statement-I : \(\lim_{x \to 0}\left(\frac{\tan^{-1}x + \log_e\sqrt{\frac{1 + x}{1 - x}} - 2x}{x^5}\right) = \frac{2}{5}\)",
    r"Statement-II : \(\lim_{x \to 1}\left(x^{\frac{2}{1 - x}}\right) = \frac{1}{e^2}\)",
    r"In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false",
       "Both Statement I is true but Statement II are false",
       "Statement I is false but Statement II are true"),
  ["A"],
  p(r"Statement-I : \(\lim_{x \to 0}\left(\frac{\tan^{-1}x + \log_e\sqrt{\frac{1 + x}{1 - x}} - 2x}{x^5}\right) = \frac{2}{5}\)",
    r"\(\Rightarrow \lim_{x \to 0}\frac{\left(x - \frac{x^3}{3} + \frac{x^5}{5} + \ldots\right) + \frac{1}{2}\left(\left(x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \frac{x^5}{5} \ldots\right) - \left(-x - \frac{x^2}{2} - \frac{x^3}{3} - \frac{x^4}{4} - \frac{x^5}{5} \ldots\right)\right) - 2x}{x^5}\)",
    r"\(\lim_{x \to 0}\frac{2x^5/5}{x^5} + \ldots = \frac{2}{5}\)",
    r"Statement-II : \(\lim_{x \to 1}\left(x^{\frac{2}{1 - x}}\right) = e^{\lim_{x \to 1}(x - 1)\cdot\frac{2}{1 - x}} = e^{-2} = \frac{1}{e^2}\)"))

at(9)

q(13, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} + \hat{k}\) and \(\vec{b} = 2\hat{i} + \hat{j} - \hat{k}\). Let \(\hat{c}\) be a unit vector in the plane of the vectors \(\vec{a}\) and \(\vec{b}\) and be perpendicular to \(\vec{a}\), Then such a vector \(\hat{c}\) is :"),
  opts(r"\(\frac{1}{\sqrt{2}}(-\hat{i} + \hat{k})\)", r"\(\frac{1}{\sqrt{3}}(-\hat{i} + \hat{j} - \hat{k})\)", r"\(\frac{1}{\sqrt{3}}(-\hat{i} - \hat{j} + \hat{k})\)", r"\(\frac{1}{\sqrt{5}}(\hat{j} - 2\hat{k})\)"),
  ["A"],
  p(r"Let \(\vec{c} = \alpha\vec{a} + \beta\vec{b} = (\alpha + 2\beta)\hat{i} + (2\alpha + \beta)\hat{j} + (\alpha - \beta)\hat{k}\) &emsp; ...(i)",
    r"\(\because \vec{c} \cdot \vec{a} = 0\)",
    r"\(\Rightarrow 1(\alpha + 2\beta) + 2(2\alpha + \beta) + (\alpha - \beta) = 0\)",
    r"\(6\alpha + 3\beta = 0 \Rightarrow \beta = -2\alpha\)",
    r"Equation (i)",
    r"\(\vec{c} = -3\alpha\hat{i} + 0\cdot\hat{j} + 3\alpha\hat{k}\)",
    r"Again, \(|\vec{c}| = 1\)",
    r"\(\Rightarrow 9\alpha^2 + 9\alpha^2 = 1 \Rightarrow \alpha = \pm\frac{1}{3\sqrt{2}}\)",
    r"\(\because \vec{c} = \pm\frac{1}{\sqrt{2}}(-\hat{i} + \hat{k})\)"))

q(14, "Straight Lines",
  p(r"Let a be the length of a side of a square OABC with O being the origin. Its side OA makes an acute angle \(\alpha\) with the positive x-axis and the equations of its diagonals are \((\sqrt{3} + 1)x + (\sqrt{3} - 1)y = 0\) and \((\sqrt{3} - 1)x - (\sqrt{3} + 1)y + 8\sqrt{3} = 0\), Then \(a^2\) is equal to :"),
  opts("32", "24", "16", "48"),
  ["D"],
  p(img(14, 10, (170, 112, 380, 310), "Square OABC with its diagonals meeting at P, side OA of length a"),
    r"Point of intersection of diagonals",
    r"\(P\left(-\sqrt{3}(\sqrt{3} - 1), \sqrt{3}(\sqrt{3} + 1)\right)\)",
    r"\(OP = \sqrt{24}\)",
    r"Now, \(OA^2 = OP^2 + PA^2\)",
    r"\(a^2 = 24 + 24\)",
    r"\(a^2 = 48\)"))

at(10)

q(15, "Probability",
  p(r"If A and B are two events such that \(P(A) = 0.7\), \(P(B) = 0.4\) and \(P(A \cap \bar{B}) = 0.5\), where \(\bar{B}\) denotes the complement of B, then \(P(B \mid (A \cup \bar{B}))\) is equal to :"),
  opts(r"\(\frac{1}{6}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{2}\)"),
  ["B"],
  p(r"\(P\left(\frac{B}{A \cup \bar{B}}\right) = \frac{P\left(B \cap (A \cup \bar{B})\right)}{P(A \cup \bar{B})}\)",
    r"\(= \frac{P(A \cap B)}{1 - P(\bar{A} \cap B)}\)",
    r"\(= \frac{0.2}{1 - 0.2} = \frac{1}{4}\)",
    r"\(P(A \cap \bar{B}) = P(A) - P(A \cap B) \Rightarrow 0.5 = 0.7 - P(A \cap B) \Rightarrow P(A \cap B) = 0.2\)"))

q(16, "Matrices",
  p(r"Let \(\alpha\) be a solution of \(x^2 + x + 1 = 0\), and for some a and b in \(\mathbb{R}\), \([4\;\; a\;\; b]\begin{bmatrix} 1 & 16 & 13 \\ -1 & -1 & 2 \\ -2 & -14 & -8 \end{bmatrix} = [0\;\; 0\;\; 0]\).",
    r"If \(\frac{4}{\alpha^4} + \frac{m}{\alpha^a} + \frac{n}{\alpha^b} = 3\), then \(m + n\) is equal to ........"),
  opts("8", "7", "11", "3"),
  ["C"],
  p(r"\(4 - a - 2b = 0\), \(64 - a - 14b = 0\), \(52 + 2a - 8b = 0\).",
    r"\(\Rightarrow a = -6, b = 5\)",
    r"Now, \(\frac{4}{\alpha^4} + \frac{m}{\alpha^a} + \frac{n}{\alpha^b} = 3 \Rightarrow \frac{4}{\omega^4} + \frac{m}{\omega^{-6}} + \frac{n}{\omega^5} = 3\)",
    r"\(4\omega^2 + m + n\omega = 3\).",
    r"\(\Rightarrow \left(\frac{m - 3}{4}\right) + \left(\frac{n}{4}\right)\omega + \omega^2 = 0\)",
    r"Clearly, \(\frac{m - 3}{4} = 1, \frac{n}{4} = 1\) (\(\because 1 + \omega + \omega^2 = 0\))",
    r"\(m = 7, n = 4\)"))

at(11)

q(17, "Integrals",
  p(r"Let f(x) be a positive function and \(I_1 = \int_{-\frac{1}{2}}^{1} 2x\,f(2x(1 - 2x))\,dx\) and \(I_2 = \int_{-1}^{2} f(x(1 - x))\,dx\). Then the value of \(\frac{I_2}{I_1}\) is equal to :"),
  opts("4", "6", "9", "12"),
  ["A"],
  p(r"\(I_1 = \int_{-1/2}^{1} 2x\,f(2x(1 - 2x))\,dx\)",
    r"\(I_1 = \int_{-1}^{2} t\,f(t(1 - t))\frac{dt}{2}\) &emsp; ...(i) &emsp; (put \(2x = t\))",
    r"Use prop. V",
    r"\(I_1 = \int_{-1}^{2} (1 - t)\,f((1 - t)t)\frac{dt}{2}\) &emsp; ...(ii)",
    r"Equation (1) + (2)",
    r"\(2I_1 = \int_{-1}^{2} f(t(1 - t))\frac{dt}{2}\)",
    r"\(4I_1 = \int_{-1}^{2} f(t(1 - t))\,dt = I_2\)"))

at(12)

q(18, "Relations and Functions",
  p(r"Let \(A = \lbrace 0, 1, 3, 4, 5\rbrace\), Let R be relation on A defined by \((x, y) \in R\) if and only if \(\max\lbrace x, y\rbrace \in \lbrace 3, 4\rbrace\), Then among the statements",
    r"(S\(_1\)) : The number of elements is R is 18, and",
    r"(S\(_2\)) : The relation R is symmetric but neither reflexive nor transitive :"),
  opts(r"only (S\(_1\)) is true", r"only (S\(_2\)) is true", "both are false", "both are true"),
  ["B"],
  p(r"\(R = \lbrace(0,3), (3,0), (1,3), (3,1), (2,3), (3,2), (3,3), (4,3), (3,4), (0,4), (4,0), (1,4), (4,1), (2,4), (4,2), (4,4)\rbrace\)",
    r"\(n(R) = 16\)."),
  note="The printed working lists the pairs (2,3), (3,2), (2,4), (4,2) and gets n(R) = 16, but 2 is not in the given set A = {0, 1, 3, 4, 5}; "
       "with A as printed, R has 12 elements. S1 (18 elements) is false either way and S2 is true, so the answer (2) is unaffected.")

q(19, "Application of Derivatives",
  p(r"Let the function \(f(x) = \frac{x}{3} + \frac{3}{x} + 3, x \ne 0\), be strictly increasing in \((-\infty, \alpha_1) \cup (\alpha_2, \infty)\) and strictly decreasing in \((\alpha_3, \alpha_4) \cup (\alpha_4, \alpha_5)\). Then \(\sum_{i=1}^{5} \alpha_i^2\) is equal to :"),
  opts("28", "36", "48", "40"),
  ["B"],
  p(r"\(f'(x) = \frac{-3}{x^2} + \frac{1}{3} = \frac{x^2 - 9}{3x^2} = \frac{(x + 3)(x - 3)}{3x^2}\)",
    r"Sign of \(f'(x)\): \(+\) for \(x \lt -3\), \(-\) for \(-3 \lt x \lt 0\), \(-\) for \(0 \lt x \lt 3\), \(+\) for \(x \gt 3\)",
    r"\(f(x) \uparrow\) in \(x \in (-\infty, -3) \cup (3, \infty)\)",
    r"\(f(x) \downarrow\) in \(x \in (-3, 0) \cup (0, 3)\)",
    r"\(\alpha_1 = -3, \alpha_2 = 3, \alpha_3 = -3, \alpha_4 = 0, \alpha_5 = 3\)",
    r"\(\sum_{i=1}^{5} \alpha_i^2 = 9 + 9 + 9 + 0 + 9 = 36\)"))

at(13)

q(20, "Differential Equations",
  p(r"Let \(f(x) = x - 1\) and \(g(x) = e^x\) for \(x \in \mathbb{R}\). If \(\frac{dy}{dx} = \left(e^{-2\sqrt{x}}\,g(f(f(x))) - \frac{y}{\sqrt{x}}\right)\), \(y(0) = 0\), then \(y(1)\) is :"),
  opts(r"\(\frac{2e - 1}{e^3}\)", r"\(\frac{e - 1}{e^4}\)", r"\(\frac{1 - e^2}{e^4}\)", r"\(\frac{1 - e^3}{e^4}\)"),
  ["B"],
  p(r"\(f(f(x)) = (x - 1) - 1 = x - 2\)",
    r"\(g(f(f(x))) = e^{x-2}\)",
    r"Now \(\frac{dy}{dx} = e^{-2\sqrt{x}} \cdot e^{x-2} - \frac{1}{\sqrt{x}}y\)",
    r"\(\frac{dy}{dx} + \frac{1}{\sqrt{x}} \cdot y = e^{-2\sqrt{x} + x - 2}\) &emsp; ....(1)",
    r"I.F. \(= e^{\int \frac{dx}{\sqrt{x}}} = e^{2\sqrt{x}}\)",
    r"Solution of equation (1): \(y \cdot e^{2\sqrt{x}} = \int e^{x-2}\,dx\)",
    r"\(y \cdot e^{2\sqrt{x}} = e^{x-2} + C\)",
    r"\(y \cdot e^{2\sqrt{x}} = e^{x-2} - e^{-2}\) &emsp; (\(\because y(0) = 0\))",
    r"\(y(1) = \frac{e^{-1} - e^{-2}}{e^2} = \frac{e - 1}{e^4}\)"))

q(21, "Binomial Theorem",
  p(r"The product of the last two digits of \((1919)^{1919}\) is ________"),
  [],
  {"value": 63, "tolerance": 0},
  p(r"\((1920 - 1)^{1919}\)",
    r"\(= {}^{1919}C_0(1920)^{1919} - \ldots + {}^{1919}C_{1918}(1920) - {}^{1919}C_{1919}\)",
    r"\(= 100[\lambda] + 1919 \times 1920 - 1\)",
    r"\(= 100\lambda + 3684480 - 1\)",
    r"\(100\lambda + 3684479\)",
    r"Product of last two digits is \(= 7 \times 9 = 63\)"))

q(22, "Three Dimensional Geometry",
  p(r"Let the area of the triangle formed by the lines \(x + 2 = y - 1 = z\), \(\frac{x - 3}{5} = \frac{y}{-1} = \frac{z - 1}{1}\) and \(\frac{x}{-3} = \frac{y - 3}{3} = \frac{z - 2}{1}\) be A. Then \(A^2\) is equal to ________."),
  [],
  {"value": 56, "tolerance": 0},
  p(img(22, 14, (190, 145, 640, 380), "Triangle ABC with A(-2, 1, 0), B(3, 0, 1), C(0, 3, 2) formed by the lines L1, L2, L3"),
    r"\(L_1 : \frac{x + 2}{1} = \frac{y - 1}{1} = \frac{z - 0}{1}\) : \(L_2 : \frac{x - 3}{5} = \frac{y}{-1} = \frac{z - 1}{1}\) : \(L_3 : \frac{x - 0}{-3} = \frac{y - 3}{3} = \frac{z - 2}{1}\)",
    r"\(A = \frac{1}{2}|\overrightarrow{AB} \times \overrightarrow{AC}| = \left|\frac{1}{2}\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 5 & -1 & 1 \\ 2 & 2 & 2 \end{vmatrix}\right|\)",
    r"\(A = \frac{1}{2}\left|(-4\hat{i} - 8\hat{j} + 12\hat{k})\right|\)",
    r"\(A = \sqrt{4 + 16 + 36}\)"))

at(14)

q(23, "Application of Integrals",
  p(r"Let the area of the bounded region \(\lbrace(x, y) : 0 \le 9x \le y^2, y \ge 3x - 6\rbrace\) be A. Then 6A is equal to ________."),
  [],
  {"value": 15, "tolerance": 0},
  p(img(23, 14, (170, 790, 500, 1105), "Region bounded by the y-axis, the parabola y^2 = 9x and the line y = 3x - 6, between (0, -6), (1, -3) and (0, 0), shaded"),
    r"\(A = \int_{-3}^{0}\left(\frac{y^2}{9} - 0\right)dy + \frac{1}{2} \cdot 1 \cdot 3\)",
    r"\(A = \left(\frac{y^3}{27}\right)_{-3}^{0} + \frac{3}{2} = \frac{5}{2}\)",
    r"\(6A = 15\)"))

at(15)

q(24, "Relations and Functions",
  p(r"Let the domain of the function \(f(x) = \cos^{-1}\left(\frac{4x + 5}{3x - 7}\right)\) be \([\alpha, \beta]\) and the domain of \(g(x) = \log_2(2 - 6\log_{27}(2x + 5))\) be \((\gamma, \delta)\). Then \(|7(\alpha + \beta) + 4(\gamma + \delta)|\) is equal to ________."),
  [],
  {"value": 96, "tolerance": 0},
  p(r"Domain of \(f(x)\): \(-1 \le \frac{4x + 5}{3x - 7} \le 1\)",
    r"\(\frac{4x + 5}{3x - 7} + 1 \ge 0\) and \(\frac{4x + 5}{3x - 7} - 1 \le 0\)",
    r"\(\frac{7x - 2}{3x - 7} \ge 0\) and \(\frac{x + 12}{3x - 7} \le 0\)",
    r"\(x \in \left(-\infty, \frac{2}{7}\right] \cup \left(\frac{7}{3}, \infty\right)\) ____(1) &emsp; \(x \in \left[-12, \frac{7}{3}\right)\) ____(2)",
    r"(1) & (2) &emsp; \(x \in \left[-12, \frac{2}{7}\right] \equiv [\alpha, \beta]\)",
    r"Domain of \(g(x)\): (i) \(2x + 5 \gt 0 \Rightarrow x \gt -\frac{5}{2}\) ____(3)",
    r"(ii) \(2 - 6\log_{27}(2x + 5) \gt 0\)",
    r"\((27)^{1/3} \gt 2x + 5\)",
    r"\(2x + 5 \lt 3 \Rightarrow x + 1 \lt 0\)",
    r"\(x \lt -1\) ____(4)",
    r"(3) & (4)",
    r"\(x \in \left(-\frac{5}{2}, -1\right) \equiv (\gamma, \delta)\)",
    r"Now \(\left|7(\alpha + \beta) + 4(\gamma + \delta)\right| = \left|7\left(-12 + \frac{2}{7}\right) + 4\left(-1 - \frac{5}{2}\right)\right| = 96\)"))

q(25, "Conic Sections",
  p(r"Let r be the radius of the circle, which touches x-axis at point \((\alpha, 0)\), \(\alpha \lt 0\) and the parabola \(y^2 = 9x\) at the point \((4, 6)\). Then r is equal to ________."),
  [],
  {"value": 30, "tolerance": 0},
  p(img(25, 15, (255, 965, 600, 1260), "Circle touching the x-axis on its negative side and the parabola y^2 = 9x at P(4, 6)"),
    r"Tangent at P:",
    r"\(y \cdot 6 = 9\left(\frac{x + 4}{2}\right)\)",
    r"\(12y - 9x - 36 = 0\)",
    r"\(4y - 3x - 12 = 0\)",
    r"Equation of circle: \((x - 4)^2 + (y - 6)^2 + \lambda(4y - 3x - 12) = 0\)",
    r"\(x^2 - 8x + 16 + y^2 - 12y + 36 + 4\lambda y - 3\lambda x - 12\lambda = 0\)",
    r"\(x^2 + y^2 - x(8 + 3\lambda) - y(12 - 4\lambda) + 52 - 12\lambda = 0\) ____ (1)",
    r"Touches x-axis \(\therefore g^2 = c\)",
    r"\(\left(\frac{8 + 3\lambda}{2}\right)^2 = 52 - 12\lambda\)",
    r"\(64 + 9\lambda^2 + 48\lambda = 208 - 48\lambda\)",
    r"\(9\lambda^2 + 96\lambda - 144 = 0\)",
    r"\(3\lambda^2 + 32\lambda - 48 = 0\)",
    r"\(3\lambda^2 + 36\lambda - 4\lambda - 48 = 0\)",
    r"\(3\lambda(\lambda + 12) - 4(\lambda + 12) = 0\)",
    r"\(\lambda = -12, \frac{4}{3}\) (Rejected) (\(\because \alpha \lt 0\))",
    r"equation (1): \(x^2 + y^2 + 28x - 60y + 196 = 0\)",
    r"\(r = \sqrt{(14)^2 + (30)^2 - 196} = 30\)"))

paper.save()
