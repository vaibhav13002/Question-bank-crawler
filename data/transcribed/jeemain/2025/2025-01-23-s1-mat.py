"""23 Jan 2025 Shift 1, Mathematics (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-23-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Statistics",
  p("Marks obtained by all the students of class 12 are presented in a frequency distribution with classes of equal width. Let the median of this grouped data be 14 with median class interval 12–18 and median class frequency 12. If the number of students whose marks are less than 12 is 18, then the total number of students is"),
  opts("40", "44", "52", "48"),
  ["B"],
  p(r"Median \(= \ell + \left(\frac{\frac{N}{2} - C}{f}\right) \times h\)",
    r"\(\Rightarrow 14 = 12 + \left(\frac{\frac{N}{2} - 18}{12}\right) \times 6\)",
    r"\(\Rightarrow 2 = \frac{N}{4} - 9\)",
    r"\(\Rightarrow \frac{N}{4} = 11\)",
    r"\(\Rightarrow N = 44\)"))

q(2, "Probability",
  p("One die has two faces marked 1, two faces marked 2, one face marked 3 and one face marked 4. Another die has one face marked 1, two faces marked 2, two faces marked 3 and one face marked 4. The probability of getting the sum of numbers to be 4 or 5, when both the dice are thrown together, is"),
  opts(r"\(\frac{4}{9}\)", r"\(\frac{1}{2}\)", r"\(\frac{3}{5}\)", r"\(\frac{2}{3}\)"),
  ["B"],
  p("First die has 1, 1, 2, 2, 3, 4",
    "Second die has 1, 2, 2, 3, 3, 4",
    "Now P(sum 4 or sum 5) = P(sum 4) + P(sum 5)",
    "= P(1, 3) + P(2, 2) + P(3, 1) + P(1, 4) + P(2, 3) + P(3, 2) + P(4, 1)",
    r"\(= \frac{2}{6} \times \frac{2}{6} + \frac{2}{6} \times \frac{2}{6} + \frac{1}{6} \times \frac{1}{6} + \frac{2}{6} \times \frac{1}{6} + \frac{2}{6} \times \frac{2}{6} + \frac{1}{6} \times \frac{2}{6} + \frac{1}{6} \times \frac{1}{6}\)",
    r"\(= \frac{4 + 4 + 1 + 2 + 4 + 2 + 1}{36} = \frac{18}{36} = \frac{1}{2}\)"))

q(3, "Determinants",
  p("If the system of equations",
    r"\((\lambda - 1)x + (\lambda - 4)y + \lambda z = 5\)",
    r"\(\lambda x + (\lambda - 1)y + (\lambda - 4)z = 7\)",
    r"\((\lambda + 1)x + (\lambda + 2)y - (\lambda + 2)z = 9\)",
    r"has infinitely many solutions, then \(\lambda^2 + \lambda\) is equal to"),
  opts("12", "6", "20", "10"),
  ["A"],
  p("For infinitely many solutions",
    r"\[D = \begin{vmatrix} \lambda - 1 & \lambda - 4 & \lambda \\ \lambda & \lambda - 1 & \lambda - 4 \\ \lambda + 1 & \lambda + 2 & -(\lambda + 2) \end{vmatrix} = 0\]",
    r"\(\Rightarrow -2(\lambda - 3)(2\lambda + 1) = 0\)",
    r"\(\Rightarrow \lambda = 3, -\frac{1}{2}\)",
    r"\[D_x = \begin{vmatrix} 5 & \lambda - 4 & \lambda \\ 7 & \lambda - 1 & \lambda - 4 \\ 9 & \lambda + 2 & -(\lambda + 2) \end{vmatrix} = 0\]",
    r"\(\Rightarrow 2(\lambda - 3)(2\lambda - 23) = 0\)",
    r"\(\Rightarrow \lambda = 3, \frac{23}{2}\)",
    r"So \(\lambda = 3\)",
    r"\(\lambda^2 + \lambda = 9 + 3 = 12\)"))

at(3)

q(4, "Matrices",
  p(r"If A, B and \((\text{adj}(A^{-1}) + \text{adj}(B^{-1}))\) are non-singular matrices of same order, then the inverse of \(A(\text{adj}(A^{-1}) + \text{adj}(B^{-1}))^{-1}B\), is equal to"),
  opts(r"\(\frac{1}{|AB|}(\text{adj}(B) + \text{adj}(A))\)", r"\(AB^{-1} + A^{-1}B\)",
       r"\(\frac{AB^{-1}}{|A|} + \frac{BA^{-1}}{|B|}\)", r"\(\text{adj}(B^{-1}) + \text{adj}(A^{-1})\)"),
  ["A"],
  p(r"\((A(\text{adj}(A^{-1}) + \text{adj}(B^{-1}))^{-1}B)^{-1}\)",
    r"\(= B^{-1}(\text{adj}(A^{-1}) + \text{adj}(B^{-1}))A^{-1}\)",
    r"\(= (B^{-1}\text{adj}(A^{-1}) + B^{-1}\text{adj}(B^{-1}))A^{-1}\)",
    r"\(= B^{-1}\,\frac{A}{|A|}\,A^{-1} + B^{-1}\,\frac{B}{|B|}\,A^{-1}\)",
    r"\(= \frac{B^{-1}}{|A|} + \frac{A^{-1}}{|B|}\)",
    r"\(= \frac{\text{adj}(B)}{|B|} \times \frac{1}{|A|} + \frac{1}{|B|} \times \frac{\text{adj}(A)}{|A|}\)",
    r"\(= \frac{\text{adj}(B) + \text{adj}(A)}{|B||A|} = \frac{1}{|AB|}(\text{adj}(B) + \text{adj}(A))\)"))

q(5, "Three Dimensional Geometry",
  p(r"Let P be the foot of the perpendicular from the point Q(10, −3, −1) on the line \(\frac{x - 3}{7} = \frac{y - 2}{-1} = \frac{z + 1}{-2}\). Then the area of the right angled triangle PQR, where R is the point (3, −2, 1), is"),
  opts(r"\(3\sqrt{30}\)", r"\(\sqrt{30}\)", r"\(9\sqrt{15}\)", r"\(8\sqrt{15}\)"),
  ["A"],
  p(img(5, 4, (170, 140, 550, 315), "perpendicular from Q(10, −3, −1) to the line, with foot P"),
    r"Let \(P(7\lambda + 3, -\lambda + 2, -2\lambda - 1)\)",
    r"Dr's of \(PQ = (7\lambda - 7, -\lambda + 5, -2\lambda)\)",
    r"So \(7(7\lambda - 7) - 1(-\lambda + 5) - 2(-2\lambda) = 0\)",
    r"\(\Rightarrow 49\lambda - 49 + \lambda - 5 + 4\lambda = 0\)",
    r"\(\Rightarrow 54\lambda = 54\)",
    r"\(\Rightarrow \lambda = 1\)",
    "P(10, 1, −3), R(3, −2, 1)",
    r"\(\overrightarrow{PQ} = 0\hat{i} - 4\hat{j} + 2\hat{k}\) and \(\overrightarrow{QR} = -7\hat{i} + \hat{j} + 2\hat{k}\)",
    r"\(\overrightarrow{PQ} \cdot \overrightarrow{QR} = 0 - 4 + 4 = 0\)",
    r"So, \(PQ \perp QR\)",
    r"Area of right angled \(\Delta PQR = \frac{1}{2} \times PQ \times QR\)",
    r"\(= \frac{1}{2}\sqrt{0 + 16 + 4}\,\sqrt{49 + 1 + 4}\)",
    r"\(= \frac{1}{2}\sqrt{20}\,\sqrt{54} = \frac{1}{2} \times 2\sqrt{5} \times 3\sqrt{6} = 3\sqrt{30}\)"))

at(4)

q(6, "Vector Algebra",
  p(r"Let the position vectors of the vertices A, B and C of a tetrahedron ABCD be \(\hat{i} + 2\hat{j} + \hat{k}\), \(\hat{i} + 3\hat{j} - 2\hat{k}\) and \(2\hat{i} + \hat{j} - \hat{k}\) respectively. The altitude from the vertex D to the opposite face ABC meets the median line segment through A of the triangle ABC at the point E. If the length of AD is \(\frac{\sqrt{110}}{3}\) and the volume of the tetrahedron is \(\frac{\sqrt{805}}{6\sqrt{2}}\), then the position vector of E is"),
  opts(r"\(\frac{1}{6}(7\hat{i} + 12\hat{j} + \hat{k})\)", r"\(\frac{1}{12}(7\hat{i} + 4\hat{j} + 3\hat{k})\)",
       r"\(\frac{1}{2}(\hat{i} + 4\hat{j} + 7\hat{k})\)", r"\(\frac{1}{6}(12\hat{i} + 12\hat{j} + \hat{k})\)"),
  ["A"],
  p(img(6, 5, (170, 160, 510, 405), "tetrahedron ABCD with A(1,2,1), B(1,3,−2), C(2,1,−1), F(3/2,2,−3/2) the midpoint of BC, and the foot E of the altitude from D on AF"),
    r"Area of \(\Delta ABC = \frac{1}{2}|\overrightarrow{AB} \times \overrightarrow{AC}|\)",
    r"\[= \frac{1}{2}\left|\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 0 & 1 & -3 \\ 1 & -1 & -2 \end{vmatrix}\right|\]",
    r"\(= \frac{1}{2}|-5\hat{i} - 3\hat{j} - \hat{k}| = \frac{1}{2}\sqrt{25 + 9 + 1} = \frac{\sqrt{35}}{2}\)",
    r"Volume of tetrahedron ABCD \(= \frac{1}{3}\)(Area of \(\Delta ABC\))(DE)",
    r"\(\Rightarrow \frac{\sqrt{805}}{6\sqrt{2}} = \frac{1}{3} \times \frac{\sqrt{35}}{2} \times DE\)",
    r"\(\Rightarrow DE = \sqrt{\frac{23}{2}}\)",
    r"Now \(AE = \sqrt{AD^2 - DE^2} = \sqrt{\frac{110}{9} - \frac{23}{2}} = \sqrt{\frac{220 - 207}{18}} = \sqrt{\frac{13}{18}}\)",
    r"Point \(F = \left(\frac{3\hat{i}}{2} + 2\hat{j} - \frac{3\hat{k}}{2}\right)\)",
    r"\(\overrightarrow{AF} = \frac{\hat{i}}{2} + 0\hat{j} - \frac{5}{2}\hat{k}\)",
    r"\(\overrightarrow{AE} = \sqrt{\frac{13}{18}}\,\hat{AF} = \sqrt{\frac{13}{18}} \times \frac{\hat{i} - 5\hat{k}}{\sqrt{1 + 25}} = \frac{\hat{i} - 5\hat{k}}{6}\)",
    r"\(\overrightarrow{OE} - \overrightarrow{OA} = \frac{\hat{i} - 5\hat{k}}{6}\)",
    r"\(\overrightarrow{OE} = \hat{i} + 2\hat{j} + \hat{k} + \frac{\hat{i} - 5\hat{k}}{6} = \frac{1}{6}(7\hat{i} + 12\hat{j} + \hat{k})\)"))

at(6)

q(7, "Inverse Trigonometric Functions",
  p(r"If \(\frac{\pi}{2} \le x \le \frac{3\pi}{4}\), then \(\cos^{-1}\left(\frac{12}{13}\cos x + \frac{5}{13}\sin x\right)\) is equal to"),
  opts(r"\(x - \tan^{-1}\frac{5}{12}\)", r"\(x - \tan^{-1}\frac{4}{3}\)", r"\(x + \tan^{-1}\frac{5}{12}\)", r"\(x + \tan^{-1}\frac{4}{5}\)"),
  ["A"],
  p(r"\(\cos^{-1}\left(\frac{12}{13}\cos x + \frac{5}{13}\sin x\right) = \cos^{-1}(\cos(x - \phi))\)",
    r"Let \(\cos\phi = \frac{12}{13}\) and \(\sin\phi = \frac{5}{13}\), so \(\tan\phi = \frac{5}{12}\)",
    img(7, 6, (170, 455, 500, 635), "graph of y = cos⁻¹(cos x) rising from 0 to π on [0, π] and falling to 0 at 2π, with π/2 and 3π/4 marked"),
    r"\(= x - \phi\) \((\because x - \phi \in (0, \pi))\)",
    r"\(= x - \tan^{-1}\frac{5}{12}\)"))

q(8, "Conic Sections",
  p(r"If the line \(3x - 2y + 12 = 0\) intersects the parabola \(4y = 3x^2\) at the points A and B, then at the vertex of the parabola, the line segment AB subtends an angle equal to"),
  opts(r"\(\tan^{-1}\left(\frac{9}{7}\right)\)", r"\(\tan^{-1}\left(\frac{4}{5}\right)\)",
       r"\(\frac{\pi}{2} - \tan^{-1}\left(\frac{3}{2}\right)\)", r"\(\tan^{-1}\left(\frac{11}{9}\right)\)"),
  ["A"],
  p(img(8, 6, (180, 875, 570, 1055), "parabola 3x² − 4y = 0 cut by the line 3x − 2y + 12 = 0 at A and B, with angle θ at the vertex O(0, 0)"),
    "Combined equation of OA and OB is",
    r"\(3x^2 - 4y\left(\frac{2y - 3x}{12}\right) = 0\)",
    r"\(9x^2 - 2y^2 + 3xy = 0\)",
    r"Now \(\tan\theta = \frac{2\sqrt{\left(\frac{3}{2}\right)^2 + 18}}{9 - 2} = \frac{\sqrt{9 + 72}}{7} = \frac{9}{7}\)",
    r"\(\Rightarrow \theta = \tan^{-1}\left(\frac{9}{7}\right)\)"))

at(7)

q(9, "Differential Equations",
  p(r"Let a curve \(y = f(x)\) pass through the points (0, 5) and \((\log_e 2, k)\). If the curve satisfies the differential equation \(2(3 + y)e^{2x}\,dx - (7 + e^{2x})\,dy = 0\), then k is equal to"),
  opts("4", "8", "16", "32"),
  ["B"],
  p(r"\(2(3 + y)e^{2x}\,dx - (7 + e^{2x})\,dy = 0\)",
    r"\(2(3 + y)e^{2x}\,dx = (7 + e^{2x})\,dy\)",
    r"\(\Rightarrow \frac{1}{3 + y}\,dy = \frac{2e^{2x}}{7 + e^{2x}}\,dx\)",
    r"\(\Rightarrow \int\frac{1}{y + 3}\,dy = \int\frac{2e^{2x}}{e^{2x} + 7}\,dx\)",
    r"\(\Rightarrow \ln(y + 3) = \ln(e^{2x} + 7) + \ln C\)",
    r"\(\Rightarrow (y + 3) = C(e^{2x} + 7)\)",
    "Curve passes through point (0, 5)",
    r"\(8 = C(1 + 7) \Rightarrow C = 1\)",
    r"\((y + 3) = (e^{2x} + 7)\)",
    r"Curve also passes through point \((\log_e 2, k)\)",
    r"\(k + 3 = 4 + 7 \Rightarrow k = 8\)"))

q(10, "Vector Algebra",
  p(r"Let the arc AC of a circle subtend a right angle at the centre O. If the point B on the arc AC, divides the arc AC such that \(\frac{\text{length of arc AB}}{\text{length of arc BC}} = \frac{1}{5}\), and \(\overrightarrow{OC} = \alpha\overrightarrow{OA} + \beta\overrightarrow{OB}\), then \(\alpha + \sqrt{2}(\sqrt{3} - 1)\beta\) is equal to"),
  opts(r"\(2\sqrt{3}\)", r"\(2 - \sqrt{3}\)", r"\(2 + \sqrt{3}\)", r"\(5\sqrt{3}\)"),
  ["B"],
  p(img(10, 7, (175, 815, 445, 1065), "circle with centre O, A along î and C along ĵ; B on arc AC with angle AOB = θ and angle BOC = 5θ"),
    r"\(5\theta + \theta = \frac{\pi}{2}\)",
    r"\(\theta = \frac{\pi}{12}\)",
    r"\(\overrightarrow{OA} = r\hat{i}\)",
    r"\(\overrightarrow{OC} = r\hat{j}\)",
    r"\(\overrightarrow{OB} = r\cos\theta\,\hat{i} + r\sin\theta\,\hat{j}\)",
    r"\(\overrightarrow{OC} = \alpha\overrightarrow{OA} + \beta\overrightarrow{OB}\)",
    r"\(r\hat{j} = \alpha(r\hat{i}) + \beta(r\cos\theta\,\hat{i} + r\sin\theta\,\hat{j})\)",
    r"\(r = \beta r\sin\theta\)",
    r"\(\beta = \text{cosec}\,\theta\)",
    r"\(\alpha r + r\cos\theta \cdot \beta = 0\)",
    r"\(\alpha = -\beta\cos\theta\)",
    r"\(\alpha = -\cot\theta\)",
    r"Now \(\alpha + \sqrt{2}(\sqrt{3} - 1)\beta\)",
    r"\(= -\cot\theta + \sqrt{2}(\sqrt{3} - 1)\,\text{cosec}\,\theta\)",
    r"\(= -\cot\frac{\pi}{12} + \sqrt{2}(\sqrt{3} - 1)\,\text{cosec}\frac{\pi}{12}\)",
    r"\(= -(2 + \sqrt{3}) + \sqrt{2}(\sqrt{3} - 1) \times \frac{2\sqrt{2}}{\sqrt{3} - 1}\)",
    r"\(= -2 - \sqrt{3} + 4\)",
    r"\(= 2 - \sqrt{3}\)"))

at(8)

q(11, "Permutations and Combinations",
  p("The number of words, which can be formed using all the letters of the word \"DAUGHTER\", so that all the vowels never come together, is"),
  opts("37000", "34000", "36000", "35000"),
  ["C"],
  p(r"Total number of words \(= 8!\)",
    r"Number of words so that all the vowels come together \(= 6! \times 3!\)",
    r"So number of words so that all the vowels never come together \(= 8! - 6! \times 3!\)",
    r"\(= 50 \times 6! = 50 \times 720 = 36000\)"))

q(12, "Integrals",
  p(r"The value of \[\int_{e^2}^{e^4} \frac{1}{x}\left(\frac{e^{((\log_e x)^2 + 1)^{-1}}}{e^{((\log_e x)^2 + 1)^{-1}} + e^{((6 - \log_e x)^2 + 1)^{-1}}}\right)dx\] is"),
  opts("1", r"\(e^2\)", r"\(\log_e 2\)", "2"),
  ["A"],
  p(r"\[I = \int_{e^2}^{e^4} \frac{1}{x}\left(\frac{e^{((\log_e x)^2 + 1)^{-1}}}{e^{((\log_e x)^2 + 1)^{-1}} + e^{((6 - \log_e x)^2 + 1)^{-1}}}\right)dx\]",
    r"Let \(\log_e x = t\), \(\frac{1}{x}dx = dt\)",
    r"\[I = \int_2^4 \frac{e^{(t^2 + 1)^{-1}}}{e^{(t^2 + 1)^{-1}} + e^{((6 - t)^2 + 1)^{-1}}}\,dt\]",
    "By using king property",
    r"\(I = \frac{1}{2}(4 - 2) = 1\)"))

at(9)

q(13, "Relations and Functions",
  p(r"Let \(R = \left\lbrace(1, 2), (2, 3), (3, 3)\right\rbrace\) be a relation defined on the set \(\left\lbrace 1, 2, 3, 4\right\rbrace\). Then the minimum number of elements, needed to be added in R so that R becomes an equivalence relation, is"),
  opts("9", "8", "10", "7"),
  ["D"],
  p("For equivalence relation it must be transitive, symmetric and reflexive relation all.",
    r"For reflexive \(\rightarrow\) we have to add (1, 1), (2, 2), (4, 4)",
    r"For symmetric \(\rightarrow\) we have to add (2, 1), (3, 2)",
    r"For transitive \(\rightarrow\) we have to add (1, 3), (3, 1)",
    "So, minimum 7 elements have to be added to make it an equivalence relation."))

q(14, "Continuity and Differentiability",
  p("If the function",
    r"\[f(x) = \begin{cases} \frac{2}{x}\left\lbrace\sin((k_1 + 1)x) + \sin((k_2 - 1)x)\right\rbrace, & x \lt 0 \\ 4, & x = 0 \\ \frac{2}{x}\log_e\left(\frac{2 + k_1x}{2 + k_2x}\right), & x > 0 \end{cases}\]",
    r"is continuous at x = 0, then \(k_1^2 + k_2^2\) is equal to"),
  opts("20", "8", "5", "10"),
  ["D"],
  p(r"\(f(0) = 4\)",
    r"\(f(0^-) = \lim_{h \to 0} \frac{2\left\lbrace\sin((k_1 + 1)h) + \sin((k_2 - 1)h)\right\rbrace}{h}\)",
    r"\(= \lim_{h \to 0} \frac{2\left\lbrace(k_1 + 1)\cos((k_1 + 1)h) + (k_2 - 1)\cos((k_2 - 1)h)\right\rbrace}{1}\)",
    r"\(= 2(k_1 + 1 + k_2 - 1) = 2(k_1 + k_2)\)",
    r"\(f(0^+) = \lim_{h \to 0} \frac{2\left\lbrace\ln(k_1h + 2) - \ln(k_2h + 2)\right\rbrace}{h}\)",
    r"\(= \lim_{h \to 0} \frac{2\left\lbrace\frac{k_1}{k_1h + 2} - \frac{k_2}{k_2h + 2}\right\rbrace}{1}\)",
    r"\(= (k_1 - k_2)\)",
    r"Now \(2(k_1 + k_2) = 4\)",
    r"\(\Rightarrow k_1 + k_2 = 2\) ...(i)",
    r"and \(k_1 - k_2 = 4\) ...(ii)",
    r"\(\therefore k_1 = 3\) and \(k_2 = -1\)",
    r"So \(k_1^2 + k_2^2 = 9 + 1 = 10\)"))

q(15, "Relations and Functions",
  p(r"Let \(f(x) = \log_e x\) and \(g(x) = \frac{x^4 - 2x^3 + 3x^2 - 2x + 2}{2x^2 - 2x + 1}\). Then the domain of fog is"),
  opts("R", r"\((0, \infty)\)", r"\([0, \infty)\)", r"\([1, \infty)\)"),
  ["A"],
  p(r"\(f(g(x)) = \ln(g(x))\)",
    r"\(g(x) > 0\)",
    r"\(\frac{x^4 - 2x^3 + 3x^2 - 2x + 2}{2x^2 - 2x + 1} > 0\)",
    r"\(\Rightarrow 2x^2 - 2x + 1 > 0\ \forall x \in R\) \((\because a > 0, D \lt 0)\)",
    r"Now, \(x^4 - 2x^3 + 3x^2 - 2x + 2 = x^4 - 2x^3 + 2x^2 + x^2 - 2x + 2\)",
    r"\(x^4 - 2x^3 + 2x^2 + x^2 - 2x + 2 = (x^2 + 1)(x^2 - 2x + 2) > 0\ \forall x \in R\)",
    r"\(x^4 - 2x^3 + 3x^2 - 2x + 2 > 0\)",
    r"\(g(x) > 0\ \forall x \in R\)",
    "Therefore, domain of f(g(x)) is R."))

at(10)

q(16, "Trigonometric Functions",
  p(r"The value of \((\sin 70^\circ)(\cot 10^\circ \cot 70^\circ - 1)\) is"),
  opts("0", "1", r"\(\frac{2}{3}\)", r"\(\frac{3}{2}\)"),
  ["B"],
  p(r"\(\sin 70^\circ\left(\frac{\cos 10^\circ}{\sin 10^\circ}\,\frac{\cos 70^\circ}{\sin 70^\circ} - 1\right)\)",
    r"\(\sin 70^\circ\left(\frac{\cos 70^\circ\cos 10^\circ - \sin 70^\circ\sin 10^\circ}{\sin 70^\circ\sin 10^\circ}\right) = \frac{\cos(70^\circ + 10^\circ)}{\sin 10^\circ} = \frac{\cos 80^\circ}{\sin 10^\circ} = \frac{\sin 10^\circ}{\sin 10^\circ} = 1\)"))

q(17, "Integrals",
  p(r"Let \(I(x) = \int\frac{dx}{(x - 11)^{\frac{11}{13}}(x + 15)^{\frac{15}{13}}}\). If \(I(37) - I(24) = \frac{1}{4}\left(\frac{1}{b^{\frac{1}{13}}} - \frac{1}{c^{\frac{1}{13}}}\right)\), b, c \(\in\) N, then \(3(b + c)\) is equal to"),
  opts("22", "40", "39", "26"),
  ["C"],
  p(r"\(I(x) = \int\frac{dx}{(x - 11)^{\frac{11}{13}}(x + 15)^{\frac{15}{13}}}\)",
    r"\(= \int\frac{1}{\left(\frac{x - 11}{x + 15}\right)^{\frac{11}{13}}(x + 15)^2}\,dx\)",
    r"Let \(\frac{x - 11}{x + 15} = t\)",
    r"\(\frac{(x + 15) - (x - 11)}{(x + 15)^2}\,dx = dt\)",
    r"\(\frac{1}{(x + 15)^2}\,dx = \frac{1}{26}\,dt\)",
    r"\(I(x) = \frac{1}{26}\int\frac{dt}{t^{11/13}}\)",
    r"\(\Rightarrow I(x) = \frac{1}{26} \cdot \frac{t^{2/13}}{\frac{2}{13}} + C\)",
    r"\(\Rightarrow I(x) = \frac{1}{4}\left(\frac{x - 11}{x + 15}\right)^{\frac{2}{13}} + C\)",
    r"Now \(I(37) - I(24) = \frac{1}{4}\left(\left(\frac{26}{52}\right)^{\frac{2}{13}} - \left(\frac{13}{39}\right)^{\frac{2}{13}}\right) = \frac{1}{4}\left(\frac{1}{4^{1/13}} - \frac{1}{9^{1/13}}\right)\)",
    r"\(b = 4\), \(c = 9\)",
    r"So \(3(b + c) = 3(4 + 9) = 39\)"))

at(11)

q(18, "Straight Lines",
  p(r"Let the area of a \(\Delta PQR\) with vertices P(5, 4), Q(−2, 4) and R(a, b) be 35 square units. If its orthocenter and centroid are \(O\left(2, \frac{14}{5}\right)\) and C(c, d) respectively, then \(c + 2d\) is equal to:"),
  opts(r"\(\frac{8}{3}\)", "3", r"\(\frac{7}{3}\)", "2"),
  ["B"],
  p(img(18, 11, (180, 480, 420, 690), "triangle PQR with P(5, 4), Q(−2, 4), R(a, b) and orthocentre O(2, 14/5)"),
    "PQ is parallel to x-axis",
    "So RO is parallel to y-axis",
    "so a = 2",
    r"\(m_{QR} \times m_{PO} = -1\)",
    r"\(\frac{b - 4}{2 + 2} \times \frac{\frac{14}{5} - 4}{2 - 5} = -1\)",
    r"\(\Rightarrow (b - 4)\left(-\frac{6}{5}\right) = 12\)",
    r"\(\Rightarrow b - 4 = -10 \Rightarrow b = -6\)",
    "So R(2, −6)",
    r"Now centroid \(C(c, d) = \left(\frac{5 - 2 + 2}{3}, \frac{4 + 4 - 6}{3}\right) = \left(\frac{5}{3}, \frac{2}{3}\right)\)",
    r"\(c + 2d = \frac{5}{3} + \frac{4}{3} = 3\)"))

q(19, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\left|\frac{\bar{z} - i}{2\bar{z} + i}\right| = \frac{1}{3}\), \(z \in C\), be the equation of a circle with center at C. If the area of the triangle, whose vertices are at the points (0, 0), C and (\(\alpha\), 0) is 11 square units, then \(\alpha^2\) equals:"),
  opts(r"\(\frac{121}{25}\)", "50", r"\(\frac{81}{25}\)", "100"),
  ["D"],
  p(r"\(3|\bar{z} - i| = |2\bar{z} + i|\)",
    r"\(3|x - i(y + 1)| = |2x + i(1 - 2y)|\)",
    r"\(\Rightarrow 9(x^2 + (y + 1)^2) = 4x^2 + (1 - 2y)^2\)",
    r"\(\Rightarrow 5x^2 + 5y^2 + 22y + 8 = 0\)",
    r"Centre \(C\left(0, -\frac{11}{5}\right)\)",
    r"Area of \(\Delta = \left|\frac{1}{2} \cdot \frac{11}{5} \cdot \alpha\right| = 11\)",
    r"\(\Rightarrow |\alpha| = 10\)",
    r"\(\Rightarrow \alpha^2 = 100\)"))

at(12)

q(20, "Sequences and Series",
  p("If the first term of an A.P. is 3 and sum of its first four terms is equal to one-fifth of the sum of the next four terms, then the sum of the first 20 terms is equal to"),
  opts("−1200", "−120", "−1080", "−1020"),
  ["C"],
  p("a = 3, let common difference = d.",
    r"\(\frac{4}{2}[2 \times 3 + (4 - 1)d] = \frac{4}{5 \times 2}[2 \times (3 + 4d) + (4 - 1)d]\)",
    r"\(5(6 + 3d) = 6 + 8d + 3d\)",
    r"\(30 + 15d = 6 + 11d\)",
    r"\(4d = -24\)",
    r"\(d = -6\)",
    r"\(S_{20} = \frac{20}{2}[2 \times 3 + 19(-6)] = 10[6 - 114] = 10 \times (-108) = -1080\)"))

q(21, "Complex Numbers and Quadratic Equations",
  p(r"If the equation \(a(b - c)x^2 + b(c - a)x + c(a - b) = 0\) has equal roots, where \(a + c = 15\) and \(b = \frac{36}{5}\), then \(a^2 + c^2\) is equal to ______"),
  [], {"value": 117, "tolerance": 0},
  p("Clearly one root is one",
    r"\(\therefore\) Product of roots = 1",
    r"\(\frac{c(a - b)}{a(b - c)} = 1\)",
    r"\(\Rightarrow ac - bc = ab - ac\)",
    r"\(\Rightarrow 2ac = b(a + c)\)",
    r"\(\Rightarrow 2ac = \frac{36}{5} \times 15\)",
    r"\(\Rightarrow ac = 54\)",
    r"Now \(a^2 + c^2 = (a + c)^2 - 2ac\)",
    r"\(= (15)^2 - 108 = 117\)"))

at(13)

q(22, "Conic Sections",
  p(r"Let the circle C touch the line \(x - y + 1 = 0\), have the centre on the positive x-axis, and cut off a chord of length \(\frac{4}{\sqrt{13}}\) along the line \(-3x + 2y = 1\). Let H be the hyperbola \(\frac{x^2}{\alpha^2} - \frac{y^2}{\beta^2} = 1\), whose one of the foci is the centre of C and the length of the transverse axis is the diameter of C. Then \(2\alpha^2 + 3\beta^2\) is equal to ______"),
  [], {"value": 19, "tolerance": 0},
  p(r"Let centre of circle C is \(A(\lambda, 0)\), \(\lambda > 0\)",
    r"Circle touches the line \(x - y + 1 = 0\), so",
    r"\(\frac{\lambda - 0 + 1}{\sqrt{1 + 1}} = r\)",
    r"\(\Rightarrow r = \frac{\lambda + 1}{\sqrt{2}}\) .....(i)",
    r"Circle cuts off a chord of length \(\frac{4}{\sqrt{13}}\) along the line \(3x - 2y + 1 = 0\), so",
    r"\(2\sqrt{r^2 - p^2} = \frac{4}{\sqrt{13}}\)",
    r"\(\Rightarrow r^2 - p^2 = \frac{4}{13}\)",
    r"\(\Rightarrow \left(\frac{\lambda + 1}{\sqrt{2}}\right)^2 - \left(\frac{3\lambda + 1}{\sqrt{9 + 4}}\right)^2 = \frac{4}{13}\)",
    r"\(\Rightarrow \frac{(\lambda + 1)^2}{2} - \frac{(3\lambda + 1)^2}{13} = \frac{4}{13}\)",
    r"\(\Rightarrow 13(\lambda + 1)^2 - 2(3\lambda + 1)^2 = 8\)",
    r"\(\Rightarrow 13\lambda^2 + 26\lambda + 13 - 18\lambda^2 - 12\lambda - 2 = 8\)",
    r"\(\Rightarrow 5\lambda^2 - 14\lambda - 3 = 0\)",
    r"\(\Rightarrow (\lambda - 3)(5\lambda + 1) = 0\)",
    r"So \(\lambda = 3\) \((\because \lambda > 0)\)",
    r"\(r = \frac{3 + 1}{\sqrt{2}} = 2\sqrt{2}\)",
    r"Hyperbola \(\frac{x^2}{\alpha^2} - \frac{y^2}{\beta^2} = 1\)",
    r"\(S(\alpha e, 0) = (3, 0)\) &amp; \(2\alpha = 4\sqrt{2} \Rightarrow \alpha = 2\sqrt{2}\)",
    r"\(e = \frac{3}{2\sqrt{2}}\)",
    r"\(\beta^2 = \alpha^2(e^2 - 1) = 9 - 8 = 1\)",
    r"So \(2\alpha^2 + 3\beta^2 = 16 + 3 = 19\)"))

q(23, "Binomial Theorem",
  p(r"The sum of all rational terms in the expansion of \((1 + 2^{1/3} + 3^{1/2})^6\) is equal to ______"),
  [], {"value": 612, "tolerance": 0},
  p(r"General term \(= \frac{6!}{r_1!\,r_2!\,r_3!} \times 2^{\frac{r_2}{3}} \times 3^{\frac{r_3}{2}}\); \(0 \le r_1, r_2, r_3 \le 6\) and \(r_1 + r_2 + r_3 = 6\).",
    r"For rational term: \(r_2 = 0 \rightarrow r_1 + r_3 = 6\): \((r_3, r_1) = (0, 6), (2, 4), (4, 2), (6, 0)\)",
    r"\(r_2 = 3 \rightarrow r_1 + r_3 = 3\): \((r_3, r_1) = (0, 3), (2, 1)\)",
    r"\(r_2 = 6 \rightarrow r_1 + r_3 = 0\): \(r_1 = 0, r_3 = 0\)",
    r"Sum of all rational terms \(= \frac{6!}{6!\,0!\,0!} + \frac{6!}{4!\,0!\,2!}\,3^1 + \frac{6!}{2!\,0!\,4!}\,3^2 + \frac{6!}{0!\,0!\,6!}\,3^3 + \frac{6!}{3!\,3!\,0!}\,2^1 + \frac{6!}{1!\,3!\,2!}\,2^1 \cdot 3^1 + \frac{6!}{0!\,6!\,0!}\,2^2\)",
    r"\(= 1 + 45 + 135 + 27 + 40 + 360 + 4 = 612\)"))

at(14)

q(24, "Application of Derivatives",
  p(r"If the set of all values of a, for which the equation \(5x^3 - 15x - a = 0\) has three distinct real roots, is the interval \((\alpha, \beta)\), then \(\beta - 2\alpha\) is equal to ______"),
  [], {"value": 30, "tolerance": 0},
  p(r"\(f(x) = 5x^3 - 15x - a\)",
    r"\(f'(x) = 15x^2 - 15\)",
    r"\(f'(x) = 0 \Rightarrow x = 1, -1\)",
    r"\(f(1)f(-1) \lt 0\)",
    r"\((-10 - a)(10 - a) \lt 0\)",
    r"\((a + 10)(a - 10) \lt 0\)",
    r"\(a \in (-10, 10)\)",
    r"\(\alpha = -10\), \(\beta = 10\)",
    r"\(\beta - 2\alpha = 10 + 20 = 30\)"))

q(25, "Application of Integrals",
  p(r"If the area of the larger portion bounded between the curves \(x^2 + y^2 = 25\) and \(y = |x - 1|\) is \(\frac{1}{4}(b\pi + c)\), b, c \(\in\) N, then \(b + c\) is equal to ______"),
  [], {"value": 77, "tolerance": 0},
  p("Area of shaded region = area of circle − area AOB (unshaded)",
    img(25, 14, (250, 1090, 495, 1385), "circle x² + y² = 25 and y = |x − 1| meeting it at A(−3, 4) and B(4, 3), vertex O(1, 0), with feet M(−3, 0) and N(4, 0)"),
    r"\(\therefore\) Area of AOB \(= \int_{-3}^{4}\sqrt{25 - x^2}\,dx\) − Area of \(\Delta AOM\) − Area of \(\Delta ONB\)",
    r"\(= \int_{-3}^{4}\sqrt{25 - x^2}\,dx - \frac{1}{2} \times 4 \times 4 - \frac{1}{2} \times 3 \times 3\)",
    r"\(= \int_{-3}^{4}\sqrt{25 - x^2}\,dx - 8 - \frac{9}{2}\) ...(i)",
    r"\(= \left[\frac{x}{2}\sqrt{25 - x^2} + \frac{25}{2}\sin^{-1}\frac{x}{5}\right]_{-3}^{4} - \frac{25}{2}\)",
    r"\(= \left[2 \times 3 + \frac{25}{2}\sin^{-1}\frac{4}{5} + \frac{3}{2} \times 4 + \frac{25}{2}\sin^{-1}\frac{3}{5}\right] - \frac{25}{2}\)",
    r"\(= \frac{25\pi}{4} - \frac{1}{2}\)",
    r"\(\therefore\) Required area \(= \pi(5^2) - \left(\frac{25\pi}{4} - \frac{1}{2}\right) = \frac{75\pi}{4} + \frac{1}{2} = \frac{1}{4}(75\pi + 2)\)",
    r"So \(b = 75\), \(c = 2\)",
    r"\(\Rightarrow b + c = 75 + 2 = 77\)"))

paper.save()
