"""23 Jan 2026 Shift 2, Maths (Q1-Q25), from Career Point's whole-paper PDF (Maths on pages 1-13)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-23-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Continuity and Differentiability",
  p(r"If \(f(x) = \begin{cases} \frac{a|x| + x^2 - 2(\sin|x|)(\cos|x|)}{x} & , x \ne 0 \\ b & , x = 0 \end{cases}\) is continuous at \(x = 0\), then \(a + b\) is equal to :"),
  opts("1", "2", "0", "4"),
  ["B"],
  p(r"\(f(x) = \begin{cases} \frac{a|x| + x^2 - 2\sin|x|\cos|x|}{x} & ; x \ne 0 \\ b & ; x = 0 \end{cases}\)",
    "for continuity",
    r"\(\lim_{x \to 0^-} f(x) = \lim_{x \to 0^+} f(x) = f(0)\)",
    r"\(\lim_{h \to 0} \frac{ah + h^2 - 2(\sin h)\cos h}{-h} = \lim_{h \to 0} \frac{ah + h^2 - 2(\sin h)\cos h}{h}\)",
    r"or \(-a + 2 = a - 2 = b\)",
    r"\(2a = 4\)",
    r"\(a = 2, b = 0\)",
    r"\(\therefore a + b = 2\)"))

q(2, "Trigonometric Functions",
  p(r"Let \(\frac{\pi}{2} \lt \theta \lt \pi\) and \(\cot\theta = -\frac{1}{2\sqrt{2}}\). Then the value of \(\sin\left(\frac{15\theta}{2}\right)(\cos 8\theta + \sin 8\theta) + \cos\left(\frac{15\theta}{2}\right)(\cos 8\theta - \sin 8\theta)\) is equal to :"),
  opts(r"\(\frac{1 - \sqrt{2}}{\sqrt{3}}\)", r"\(-\frac{\sqrt{2}}{\sqrt{3}}\)", r"\(\frac{\sqrt{2} - 1}{\sqrt{3}}\)", r"\(\frac{\sqrt{2}}{\sqrt{3}}\)"),
  ["A"],
  p(r"\(\frac{\pi}{2} \lt \theta \lt \pi\) and \(\cot\theta = -\frac{1}{2\sqrt{2}}\)",
    r"\(\Rightarrow \sin\left(\frac{15\theta}{2}\right)(\cos 8\theta + \sin 8\theta) + \cos\left(\frac{15\theta}{2}\right)(\cos 8\theta - \sin 8\theta)\)",
    r"\(\Rightarrow \sin\left(\frac{15\theta}{2}\right)\cos 8\theta - \cos\left(\frac{15\theta}{2}\right)\sin 8\theta + \sin\frac{15\theta}{2}\sin 8\theta + \cos\frac{15\theta}{2}\cos 8\theta\)",
    r"\(\Rightarrow \sin\left(\frac{15\theta}{2} - 8\theta\right) + \cos\left(\frac{15\theta}{2} - 8\theta\right)\)",
    r"\(\Rightarrow \cos\frac{\theta}{2} - \sin\frac{\theta}{2} = -\sqrt{1 - \sin\theta}\) \(\left(\frac{\pi}{4} \lt \frac{\theta}{2} \lt \frac{\pi}{2}\right)\)",
    r"\(\Rightarrow\) given \(\cot\theta = -\frac{1}{2\sqrt{2}}, \sin\theta = \frac{2\sqrt{2}}{3}\)",
    r"\(\Rightarrow -\sqrt{1 - \sin\theta} = -\sqrt{\frac{3 - 2\sqrt{2}}{3}} = -\frac{\left(\sqrt{2} - 1\right)}{\sqrt{3}}\)",
    r"\(= \frac{1 - \sqrt{2}}{\sqrt{3}}\)"))

at(2)

q(3, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} - 2\hat{j} + 3\hat{k}, \vec{b} = 2\hat{i} + \hat{j} - \hat{k}, \vec{c} = \lambda\hat{i} + \hat{j} + \hat{k}\) and \(\vec{v} = \vec{a} \times \vec{b}\). If \(\vec{v} \cdot \vec{c} = 11\) and the length of the projection of \(\vec{b}\) on \(\vec{c}\) is p, then \(9p^2\) is equal to :"),
  opts("9", "6", "4", "12"),
  ["D"],
  p(r"\(\vec{a} = \hat{i} - 2\hat{j} + 3\hat{k}, \vec{b} = 2\hat{i} + \hat{j} - \hat{k}, \vec{c} = \lambda\hat{i} + \hat{j} + \hat{k}\), and \(\vec{v} = \vec{a} \times \vec{b}\). If \(\vec{v} \cdot \vec{c} = 11\)",
    r"\(\Rightarrow \vec{v} \cdot \vec{c} = 11\)",
    r"\(\Rightarrow \left(\vec{a} \times \vec{b}\right) \cdot \vec{c} = 11\)",
    r"\(\Rightarrow \begin{vmatrix} 1 & -2 & 3 \\ 2 & 1 & -1 \\ \lambda & 1 & 1 \end{vmatrix} = 11\)",
    r"\(\Rightarrow 12 - \lambda = 11\)",
    r"\(\Rightarrow \lambda = 1\)",
    r"Length of projection of \(\vec{b}\) on \(\vec{c} = \vec{b} \cdot \hat{c}\)",
    r"\(\Rightarrow \left|\left(2\hat{i} + \hat{j} - \hat{k}\right) \cdot \frac{\left(\hat{i} + \hat{j} + \hat{k}\right)}{\sqrt{3}}\right| = \frac{2 + 1 - 1}{\sqrt{3}} = p = \frac{2}{\sqrt{3}}\)",
    r"\(\Rightarrow 9p^2 = 9\left(\frac{4}{3}\right) = 12\)"))

q(4, "Straight Lines",
  p(r"Let A(1, 2) and C(&minus;3, &minus;6) be two diagonally opposite vertices of a rhombus, whose sides AD and BC are parallel to the line \(7x - y = 14\). If \(B(\alpha, \beta)\) and \(D(\gamma, \delta)\) are the other two vertices, then \(|\alpha + \beta + \gamma + \delta|\) is equal to :"),
  opts("9", "3", "6", "1"),
  ["C"],
  p(img(4, 2, (225, 1235, 465, 1372), "rhombus ABCD with A(1, 2), C(-3, -6), diagonals meeting at O, side BC parallel to 7x - y = 14"),
    r"Given the points of B and D are \((\alpha, \beta)\) and \((\gamma, \delta)\) and mid point of A and C is \((-1, -2)\)",
    r"So \(\frac{\alpha + \gamma}{2} = -1\) and \(\frac{\beta + \delta}{2} = -2\)",
    r"\(|\alpha + \gamma + \beta + \delta| = 6\)"))

at(3)

q(5, "Relations and Functions",
  p(r"Consider two sets \(A = \lbrace x \in \mathbb{Z} : \left|\left(|x - 3| - 3\right)\right| \le 1\rbrace\) and \(B = \left\lbrace x \in \mathbb{R} - \lbrace 1, 2\rbrace : \frac{(x - 2)(x - 4)}{x - 1}\log_e(|x - 2|) = 0\right\rbrace\). Then the number of onto functions \(f : A \rightarrow B\) is equal to :"),
  opts("62", "79", "32", "81"),
  ["A"],
  p(r"A : \(\left||x - 3| - 3\right| \le 1\)",
    r"\(\Rightarrow -1 \le |x - 3| - 3 \le 1\)",
    r"\(2 \le |x - 3| \le 4\)",
    r"\(2 \le (x - 3) \le 4\) or \(-4 \le (x - 3) \le -2\)",
    r"\(5 \le x \le 7\) or \(-1 \le x \le 1\)",
    r"\(A = \lbrace -1, 0, 1, 5, 6, 7\rbrace\)",
    r"\(B \Rightarrow x = 4, |x - 2| = 1 \Rightarrow x = 3\) or 1 (reject)",
    r"\(B = \lbrace 3, 4\rbrace\)",
    r"Number of onto functions from A to \(B = 2^6 - 2 = 62\)"))

q(6, "Determinants",
  p("The system of linear equations",
    r"\(x + y + z = 6\)", r"\(2x + 5y + az = 36\)", r"\(x + 2y + 3z = b\)",
    "has"),
  opts("unique solution for a = 8 and b = 16", "infinitely many solutions for a = 8 and b = 14",
       "infinitely many solutions for a = 8 and b = 16", "unique solution for a = 8 and b = 14"),
  ["B"],
  p(r"If \(D = \begin{vmatrix} 1 & 1 & 1 \\ 2 & 5 & a \\ 1 & 2 & 3 \end{vmatrix} = 0 \Rightarrow a = 8\)",
    r"If \(D_1 = \begin{vmatrix} 6 & 1 & 1 \\ 36 & 5 & a \\ b & 2 & 3 \end{vmatrix} = 0 \Rightarrow ab - 5b - 12a + 54 = 0\).",
    r"If \(D_2 = \begin{vmatrix} 1 & 6 & 1 \\ 2 & 36 & a \\ 1 & b & 3 \end{vmatrix} = 0 \Rightarrow ab - 6a - 2b - 36 = 0\)",
    r"If \(D_3 = \begin{vmatrix} 1 & 1 & 6 \\ 2 & 5 & 36 \\ 1 & 2 & b \end{vmatrix} = 0 \Rightarrow b = 14\)",
    r"For a = 8 &amp; b = 14 \(\Rightarrow D_1\) &amp; \(D_2\) are also zero",
    r"For a = 8 &amp; b = 14 \(\Rightarrow D = D_1 = D_2 = D_3 = 0\)",
    r"\(\Rightarrow\) infinitely many solutions."))

at(4)

q(7, "Complex Numbers and Quadratic Equations",
  p(r"The sum of all the real solutions of the equation \(\log_{(x+3)}\left(6x^2 + 28x + 30\right) = 5 - 2\log_{(6x+10)}\left(x^2 + 6x + 9\right)\) is equal to :"),
  opts("2", "1", "0", "4"),
  ["C"],
  p(r"\(\log_{x+3}[(x + 3)(6x + 10)] = 5 - 2\log_{6x+10}(x + 3)^2\)",
    r"\(1 + \log_{x+3}(6x + 10) = 5 - 4\log_{6x+10}(x + 3)\)",
    r"Let \(\log_{(x+3)}(6x + 10) = A\)",
    r"\(\Rightarrow A + \frac{4}{A} = 4\) or \(A = 2\)",
    r"\(\Rightarrow \log_{(x+3)}(6x + 10) = 2\)",
    r"\(\Rightarrow 6x + 10 = (x + 3)^2\)",
    r"\(\Rightarrow 6x + 10 = x^2 + 9 + 6x\)",
    r"\(\Rightarrow x^2 = 1, x = \pm 1\)",
    "So sum of roots = 0"))

q(8, "Conic Sections",
  p(r"If the points of intersection of the ellipses \(x^2 + 2y^2 - 6x - 12y + 23 = 0\) and \(4x^2 + 2y^2 - 20x - 12y + 35 = 0\) lie on a circle of radius r and centre (a, b), then the value of \(ab + 18r^2\) is"),
  opts("53", "51", "52", "55"),
  ["D"],
  p("By family of curve, equation of circle will be",
    r"\(\Rightarrow S_1 + \lambda S_2 = 0\)",
    r"\(\Rightarrow \left(x^2 + 2y^2 - 6x - 12y + 23\right) + \lambda\left(4x^2 + 2y^2 - 20x - 12y + 35\right) = 0\)",
    r"\(\Rightarrow\) for circle coeff. of \(x^2\) = coeff. of \(y^2\)",
    r"\(\Rightarrow \lambda = \frac{1}{2}\)",
    "So equation of circle is",
    r"\(\Rightarrow x^2 + y^2 - \frac{16}{3}x - 6y + \frac{27}{2} = 0\)",
    r"Centre \(\left(\frac{8}{3}, 3\right)\): Radius \(r = \sqrt{\frac{47}{18}} = r\)",
    r"\(\therefore ab + 18r^2 = 8 + 47 = 55\)"))

q(9, "Conic Sections",
  p(r"Let PQ be a chord of the hyperbola \(\frac{x^2}{4} - \frac{y^2}{b^2} = 1\), perpendicular to the x-axis such that OPQ is an equilateral triangle, O being the centre of the hyperbola. If the eccentricity of the hyperbola is \(\sqrt{3}\), then the area of the triangle OPQ is :"),
  opts(r"\(2\sqrt{3}\)", r"\(\frac{8\sqrt{3}}{5}\)", r"\(\frac{11}{5}\)", r"\(\frac{9}{5}\)"),
  ["B"],
  p(r"\(e = \sqrt{1 + \frac{b^2}{4}} = \sqrt{3} \Rightarrow b^2 = 8\)",
    r"\(\therefore\) Hyperbola \(\frac{x^2}{4} - \frac{y^2}{8} = 1\)",
    img(9, 5, (190, 295, 592, 612), "hyperbola with O at the centre, P(2 sec θ, 2√2 tan θ) and Q on the right branch, PQ vertical through M, angle POM = 30°"),
    r"\(\frac{PM}{OM} = \tan 30^\circ\)",
    r"\(\Rightarrow \frac{2\sqrt{2}\tan\theta}{2\sec\theta} = \frac{1}{\sqrt{3}} \Rightarrow \sin\theta = \frac{1}{\sqrt{6}}\)",
    r"Area \(= 2 \times \frac{1}{2} \times OM \times MP\)",
    r"\(= 2\sec\theta \times 2\sqrt{2}\tan\theta\)",
    r"\(= 4\sqrt{2}\frac{\sin\theta}{\cos^2\theta} = 4\sqrt{2} \times \frac{1}{\sqrt{6} \times \left(1 - \frac{1}{6}\right)} = \frac{8\sqrt{3}}{5}\)"))

at(5)

q(10, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}, \vec{c}\) be three vectors such that \(\vec{a} \times \vec{b} = 2\left(\vec{a} \times \vec{c}\right)\). If \(|\vec{a}| = 1, |\vec{b}| = 4, |\vec{c}| = 2\), and the angle between \(\vec{b}\) and \(\vec{c}\) is \(60^\circ\), then \(|\vec{a} \cdot \vec{c}|\) is :"),
  opts("2", "4", "0", "1"),
  ["D"],
  p(r"\(\vec{a} \times \vec{b} - 2\left(\vec{a} \times \vec{c}\right) = 0\)",
    r"\(\vec{a} \times \left(\vec{b} - 2\vec{c}\right) = 0 \Rightarrow \vec{b} - 2\vec{c} = \lambda\vec{a}\) ....(1)",
    r"\(|\lambda\vec{a}|^2 = |\vec{b} - 2\vec{c}|^2 \Rightarrow \lambda^2|\vec{a}|^2 = |\vec{b}|^2 + 4|\vec{c}|^2 - 4\vec{b} \cdot \vec{c}\)",
    r"\(\lambda^2 = 16 + 16 - 4 \cdot 4 \cdot 2 \cdot \frac{1}{2}\)",
    r"\(\lambda^2 = 16\)",
    r"\(\lambda = \pm 4\)",
    r"\(\because \vec{b} - 2\vec{c} = \pm 4\vec{a}\)",
    r"Dot with \(\vec{c} \Rightarrow \vec{b} \cdot \vec{c} - 2|\vec{c}|^2 = \pm 4\left(\vec{a} \cdot \vec{c}\right)\)",
    r"\(4 \cdot 2 \cdot \frac{1}{2} - 2 \cdot 4 = \pm 4\left(\vec{a} \cdot \vec{c}\right)\)",
    r"\(|\vec{a} \cdot \vec{c}| = 1\)"))

at(6)

q(11, "Probability",
  p(r"Bag A contains 9 white and 8 black balls, while bag B contains 6 white and 4 black balls. One ball is randomly picked up from the bag B and mixed up with the balls in the bag A. Then a ball is randomly drawn from the bag A. If the probability, that the ball drawn is white, is \(\frac{p}{q}\), \(\gcd(p, q) = 1\), then \(p + q\) is equal to"),
  opts("22", "23", "24", "21"),
  ["B"],
  p(img(11, 6, (190, 385, 555, 517), "tree: from bag B (6W, 4B) a white ball with probability 3/5 makes bag A 10W 8B, white then 10/18; a black ball with probability 2/5 makes bag A 9W 9B, white then 9/18"),
    r"\(\therefore\) P( Drawn ball is white ) \(= \frac{3}{5} \times \frac{10}{18} + \frac{2}{5} \times \frac{9}{18}\)",
    r"\(= \frac{48}{90} = \frac{8}{15} = \frac{p}{q}\)",
    r"\(\therefore p + q = 23\)"))

q(12, "Application of Integrals",
  p(r"The area of the region enclosed between the circles \(x^2 + y^2 = 4\) and \(x^2 + (y - 2)^2 = 4\) is :"),
  opts(r"\(\frac{2}{3}\left(2\pi - 3\sqrt{3}\right)\)", r"\(\frac{4}{3}\left(2\pi - 3\sqrt{3}\right)\)",
       r"\(\frac{4}{3}\left(2\pi - \sqrt{3}\right)\)", r"\(\frac{2}{3}\left(4\pi - 3\sqrt{3}\right)\)"),
  ["D"],
  p(img(12, 6, (185, 885, 405, 1127), "circles of radius 2 centred at O and at (0, 2), the common region shaded, meeting at (√3, 1)"),
    r"\(A = 2\int_0^{\sqrt{3}}\left[\sqrt{4 - x^2} - \left(2 - \sqrt{4 - x^2}\right)\right]dx\)",
    r"\(= 2\int_0^{\sqrt{3}}\left(2\sqrt{4 - x^2} - 2\right)dx\)",
    r"\(= 4\int_0^{\sqrt{3}}\left(\sqrt{4 - x^2} - 1\right)dx\)",
    r"\(= \left[4\left[\frac{1}{2}\left(x\sqrt{4 - x^2} + 4\sin^{-1}\frac{x}{2}\right) - x\right]\right]_0^{\sqrt{3}}\)",
    r"\(= 4\left[\frac{1}{2}\left(\sqrt{3} + 4 \times \frac{\pi}{3}\right) - \sqrt{3}\right] = 4\left[\frac{2\pi}{3} - \frac{\sqrt{3}}{2}\right]\)",
    r"\(= \frac{8\pi}{3} - 2\sqrt{3}\) (Sq. units)"))

at(7)

q(13, "Trigonometric Functions",
  p(r"The least value of \(\left(\cos^2\theta - 6\sin\theta\cos\theta + 3\sin^2\theta + 2\right)\) is"),
  opts("&minus;1", r"\(4 + \sqrt{10}\)", r"\(4 - \sqrt{10}\)", "1"),
  ["C"],
  p(r"\(f(\theta) = \frac{1 + \cos 2\theta}{2} - 3\sin 2\theta + 3\left(\frac{1 - \cos 2\theta}{2}\right) + 2\)",
    r"\(f(\theta) = 4 - 3\sin 2\theta - \cos 2\theta\)",
    r"\(f(\theta) \in \left[4 - \sqrt{10}, 4 + \sqrt{10}\right]\)"))

q(14, "Integrals",
  p(r"Let \(I(x) = \int \frac{3dx}{(4x + 6)\left(\sqrt{4x^2 + 8x + 3}\right)}\) and \(I(0) = \frac{\sqrt{3}}{4} + 20\). If \(I\left(\frac{1}{2}\right) = \frac{a\sqrt{2}}{b} + c\), where \(a, b, c \in \mathbb{N}\), \(\gcd(a, b) = 1\), then \(a + b + c\) is equal to :"),
  opts("29", "28", "31", "30"),
  ["C"],
  p(r"Let \(4x + 6 = \frac{1}{t} \Rightarrow x = \frac{\frac{1}{t} - 6}{4}\)",
    r"\(4dx = -\frac{dt}{t^2}\); \(x + 1 = \frac{\frac{1}{t} - 2}{4}\)",
    r"\(\int \frac{3dx}{(4x + 6)\sqrt{4(x + 1)^2 - 1}}\)",
    r"\(\int \frac{3(-dt)}{4t^2 \times \frac{1}{t}\sqrt{\left(\frac{\frac{1}{t} - 2}{4}\right)^2 \times 4 - 1}}\)",
    r"\(-\frac{3}{4}\int \frac{dt}{t\sqrt{\frac{(1 - 2t)^2}{4t^2} - 1}}\)",
    r"\(-\frac{3}{4}\int \frac{dt(2t)}{t\sqrt{1 - 4t}}\)",
    r"\(-\frac{3}{2}\int \frac{dt}{\sqrt{1 - 4t}} = -\frac{3}{2}\left(\frac{\sqrt{1 - 4t}}{\frac{1}{2} \times -4}\right) + c\)",
    r"\(= \frac{3}{4}\sqrt{1 - 4t} + c \because t = \frac{1}{4x + 6}\)",
    r"\(= \frac{3}{4}\sqrt{1 - 4\left(\frac{1}{4x + 6}\right)} + c\)",
    r"\(= \frac{3}{4}\sqrt{\frac{4x + 6 - 4}{4x + 6}} + c\)",
    r"\(I(x) = \frac{3}{4}\sqrt{\frac{4x + 2}{4x + 6}} + c\)",
    r"\(I(0) = \frac{3}{4}\sqrt{\frac{2}{6}} + c\)",
    r"\(I(0) = \frac{\sqrt{3}}{4} + c \Rightarrow c = 20\)",
    r"Hence \(I(x) = \frac{3}{4}\sqrt{\frac{4x + 2}{4x + 6}} + 20\)",
    r"\(I\left(\frac{1}{2}\right) = \frac{3}{4}\sqrt{\frac{4}{8}} + 20\)",
    r"\(= \frac{3}{4\sqrt{2}} + 20\)",
    r"\(= \frac{3\sqrt{2}}{8} + 20\)",
    r"\(a + b + c = 3 + 8 + 20 = 31\)"))

at(8)

q(15, "Permutations and Combinations",
  p("The number of ways, in which 16 oranges can be distributed to four children such that each child gets at least one orange, is"),
  opts("429", "384", "403", "455"),
  ["D"],
  p("Let oranges are identical then",
    r"\(x_1 + x_2 + x_3 + x_4 = 16\)",
    r"and \(x_1, x_2, x_3, x_4 \ge 1\)",
    r"or \(x_1' + x_2' + x_3' + x_4' = 12\)",
    "so total number of solutions are",
    r"\(= {}^{12+3}C_3 = {}^{15}C_3 = 455\)"))

q(16, "Relations and Functions",
  p(r"Let \(A = \lbrace 0, 1, 2, \ldots, 9\rbrace\). Let R be a relation on A defined by \((x, y) \in R\) if and only if \(|x - y|\) is a multiple of 3.",
    "Given below are two statements:",
    r"Statement I: \(n(R) = 36\)",
    "Statement II: R is an equivalence relation.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both Statement I and Statement II are correct", "Statement I is incorrect but Statement II is correct",
       "Statement I is correct but Statement II is incorrect", "Both Statement I and Statement II are incorrect"),
  ["B"],
  p("Number of form 3K = 4",
    "Number of form 3K + 1 = 3",
    "Number of form 3K + 2 = 3",
    r"\(4 \times 4 + 3 \times 3 + 3 \times 3 = 34\) elements in relation",
    r"\(\Rightarrow xRy \Rightarrow yRx\)",
    r"\(\Rightarrow (x - y) = 3\lambda, (y - z) = 3\mu\)",
    r"\(\Rightarrow (x - z) = 3(\lambda + \mu)\)",
    r"R is reflexive, symmetric and transitive \(S_2\) is true",
    r"Ans. \(S_1\) is false but \(S_2\) is true"))

at(9)

q(17, "Complex Numbers and Quadratic Equations",
  p(r"If \(z = \frac{\sqrt{3}}{2} + \frac{i}{2}, i = \sqrt{-1}\), then \(\left(z^{201} - i\right)^8\) is equal to"),
  opts("&minus;1", "0", "1", "256"),
  ["D"],
  p(r"\(z = \cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\)",
    r"\(z^{201} = \cos\left(201\frac{\pi}{6}\right) + i\sin\left(201\frac{\pi}{6}\right) = -i\)",
    r"\(\left(z^{201} - i\right)^8 = (-2i)^8 = 256\)"))

q(18, "Statistics",
  p("If the mean and the variance of the data",
    "<table><tr><th>Class</th><td>4 &minus; 8</td><td>8 &minus; 12</td><td>12 &minus; 16</td><td>16 &minus; 20</td></tr>"
    r"<tr><th>Frequency</th><td>3</td><td>\(\lambda\)</td><td>4</td><td>7</td></tr></table>",
    r"are \(\mu\) and 19 respectively, then the value of \(\lambda + \mu\) is"),
  opts("18", "21", "20", "19"),
  ["D"],
  p(r"\(\mu = \frac{\sum f_ix_i}{\sum f_i} = \frac{18 + 10\lambda + 56 + 126}{14 + \lambda}\)",
    r"\(= \frac{200 + 10\lambda}{\lambda + 14} = 10 + \left(\frac{60}{\lambda + 14}\right)\)",
    r"\(\lambda + 14\) is multiple of \(60 \Rightarrow \lambda = 1\) or 6 or 16. \(\because\) (assuming \(\mu\) is natural number)",
    r"\(\sigma^2 = \frac{\sum f_ix_i^2}{\lambda + 14} - (\mu)^2\)",
    r"\(\sigma^2 = \frac{6^2(3) + 10^2(\lambda) + 14^2(4) + (18)^2(7)}{\lambda + 14} - \mu^2\)",
    r"\(\Rightarrow 19\lambda^2 - 28\lambda - 516 = 0\)",
    r"\(\Rightarrow \lambda = 6\)",
    r"for \(\lambda = 6, \mu = 10 + 3 = 13\)",
    r"\(\lambda + \mu = 19\)"))

at(10)

q(19, "Conic Sections",
  p(r"An equilateral triangle OAB is inscribed in the parabola \(y^2 = 4x\) with the vertex O at the vertex of the parabola. Then the minimum distance of the circle having AB as a diameter from the origin is"),
  opts(r"\(4\left(3 - \sqrt{3}\right)\)", r"\(2\left(8 - 3\sqrt{3}\right)\)", r"\(4\left(6 + \sqrt{3}\right)\)", r"\(2\left(3 + \sqrt{3}\right)\)"),
  ["A"],
  p(img(19, 10, (195, 308, 470, 537), "parabola with vertex O, A(at², 2at) and B(at², -2at), OA at 30° to the axis"),
    r"\(M_{OA} = \frac{2t - 0}{t^2 - 0} = \frac{2}{t}\)",
    r"\(\frac{2}{t} = \tan 30^\circ\)",
    r"\(t = 2\sqrt{3}\)",
    r"Req. Circle : \((x - 12)^2 + y^2 = \left(4\sqrt{3}\right)^2\)",
    r"Least distance \(= |CP - R|\)",
    r"\(= 12 - 4\sqrt{3} = 4\left(3 - \sqrt{3}\right)\)"))

q(20, "Sequences and Series",
  p(r"Let \(\sum_{k=1}^{n} a_k = \alpha n^2 + \beta n\). If \(a_{10} = 59\) and \(a_6 = 7a_1\) then \(\alpha + \beta\) is equal to"),
  opts("12", "3", "5", "7"),
  ["C"],
  p(r"\(a_n = S_n - S_{n-1}\)",
    r"\(= \left(\alpha n^2 + \beta n\right) - \left(\alpha(n - 1)^2 + \beta(n - 1)\right)\)",
    r"(1) \(a_{10} \Rightarrow 19\alpha + \beta = 59\)",
    r"(2) \(a_6 = 7a_1 \Rightarrow 11\alpha + \beta = 7(\alpha + \beta)\)",
    r"\(\Rightarrow 2\alpha = 3\beta\)",
    r"\(\alpha = 3, \beta = 2\)",
    r"\(\alpha + \beta = 5\)"))

q(21, "Differential Equations",
  p(r"If the solution curve \(y = f(x)\) of the differential equation \(\left(x^2 - 4\right)y' - 2xy + 2x\left(4 - x^2\right)^2 = 0, x \gt 2\), passes through the point ( 3, 15 ), then the local maximum value of f is"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(\left(x^2 - 4\right)y' - 2xy = -2x\left(x^2 - 4\right)^2\)",
    r"\(d\left(\frac{y}{x^2 - 4}\right) = -2x\,dx\)",
    r"\(y = \left(-x^2 + C\right)\left(x^2 - 4\right)\)",
    r"for x = 3 y = 15 \(\Rightarrow C = 12\)",
    r"\(y = \left(-x^2 + 12\right)\left(x^2 - 4\right)\)",
    r"\(y' = 0 \Rightarrow x = 2\sqrt{2}\)",
    r"\(y_{local\ maxi.} = \left(\left(2\sqrt{2}\right)^2 - 4\right)\left(-\left(2\sqrt{2}\right)^2 + 12\right) = 16\)"))

at(11)

q(22, "Three Dimensional Geometry",
  p(r"If the image of the point P(a, 2, a) in the line \(\frac{x}{2} = \frac{y + a}{1} = \frac{z}{1}\) is Q and the image of Q in the line \(\frac{x - 2b}{2} = \frac{y - a}{1} = \frac{z + 2b}{-5}\) is P, then a + b is equal to."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(22, 11, (185, 445, 690, 725), "P(a, 2, a) and its image Q(x, y, z) in the line x/2 = (y + a)/1 = z/1, foot of the perpendicular (2λ, λ - a, λ)"),
    img(22, 11, (185, 760, 755, 1040), "Q(4λ - a, 2λ - 2a - 2, 2λ - a) and its image P(a, 2, a) in the line (x - 2b)/2 = (y - a)/1 = (z + 2b)/(-5), foot (2μ + 2b, μ + a, -5μ - 2b)"),
    r"and \(\frac{a + 4\lambda - a}{2} = 2\mu + 2b\)",
    r"and \(\frac{2\lambda - 2a - 2 + 2}{2} = \mu + a\)",
    r"\(\frac{2\lambda - a + a}{2} = -5\mu - 2b\)",
    r"\(\Rightarrow \lambda - \mu = b\)",
    r"\(\lambda - \mu = 2a\)",
    r"\(\lambda + 5\mu = -2b\)",
    r"\(\Rightarrow b = 2a\) and \(\lambda = a, \mu = -a\)",
    img(22, 12, (190, 110, 492, 315), "P(a, 2, a) with foot (2λ, λ - a, λ) on the line along 2i + j + k; for λ = a the foot is (2a, 0, a)"),
    r"\(\left(a\hat{i} - 2\hat{j} + 0\hat{k}\right) \cdot \left(2\hat{i} + \hat{j} + \hat{k}\right) = 0\)",
    r"\(2a - 2 = 0\)",
    r"\(a = 1\)",
    r"\(b = 2a = 2 \times 1 = 2\)",
    r"\(a + b = 1 + 2 = 3\)"))

at(12)

q(23, "Integrals",
  p(r"The number of elements in the set \(S = \left\lbrace x : x \in [0, 100] \text{ and } \int_0^x t^2\sin(x - t)dt = x^2\right\rbrace\) is....."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(\int_0^x t^2\sin(x - t)dt = x^2\)",
    "Use by parts",
    r"\(\left[t^2\cos(x - t)\right]_0^x - \int_0^x 2t \cdot \cos(x - t)dt\)",
    r"\(x^2 - 2\left[\left[-t\sin(x - t)\right]_0^x - \int_0^x -\sin(x - t)dt\right]\)",
    r"\(x^2 - 2[1 - \cos x]\)",
    r"we have, \(\int_0^x t^2\sin(x - t)dt = x^2\)",
    r"\(\Rightarrow x^2 - 2(1 - \cos x) = x^2\)",
    r"\(\Rightarrow \cos x = 1\)",
    r"\(x = 0, 2\pi, 4\pi, \ldots, 30\pi\)",
    "Total Elements = 16"))

q(24, "Matrices",
  p(r"Let \(A = \begin{bmatrix} 0 & 2 & -3 \\ -2 & 0 & 1 \\ 3 & -1 & 0 \end{bmatrix}\) and B be a matrix such that \(B(I - A) = I + A\). Then the sum of the diagonal elements of \(B^TB\) is equal to"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(A^T = -A\)",
    r"\(B = (I + A)(I - A)^{-1}\)",
    r"\(B^T = \left((I - A)^{-1}\right)^T(I + A)^T\)",
    r"\(B^T = \left(I - A^T\right)^{-1}\left(I + A^T\right)\)",
    r"\(B^T = (I + A)^{-1}(I - A)\)",
    r"\(B^TB = (I + A)^{-1}(I - A)(I + A)(I - A)^{-1}\)",
    r"\(= (I + A)^{-1}(I + A)(I - A)(I - A)^{-1}\)",
    r"\(= I\)",
    r"\(\text{tr}\left(B^TB\right) = 3\)"))

at(13)

q(25, "Permutations and Combinations",
  p(r"Let S denote the set of 4-digit numbers abcd such that \(a \gt b \gt c \gt d\) and P denote the set of 5-digit numbers having product of its digits equal to 20. Then \(n(S) + n(P)\) is equal to."),
  [],
  {"value": 260, "tolerance": 0},
  p(r"For \(n(S) = {}^{10}C_4 = 210\)",
    "(5, 4, 1, 1, 1) (5, 2, 2, 1, 1)",
    r"For \(n(P) = \frac{5!}{3!} + \frac{5!}{2!2!} = 50\)",
    r"\(n(S) + n(P) = 210 + 50 = 260\)"))

paper.save()
