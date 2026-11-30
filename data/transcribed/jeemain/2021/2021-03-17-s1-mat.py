"""17 Mar 2021 Shift 1, Maths, from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-17-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Permutations and Combinations",
  p(r"Team 'A' consists of 7 boys and n girls. Team 'B' has 4 boys and 6 girls. If a total of 52 single matches can be arranged between these two teams when a boy plays against a boy and a girl plays against a girl, then n is equal to :"),
  opts("6", "5", "2", "4"),
  ["D"],
  p(r"Total matches between boys of both teams \(= {}^7C_1 \cdot {}^4C_1 = 28\)",
    r"Total matches between girls of both teams \(= {}^nC_1 \cdot {}^6C_1 = 6n\)",
    r"\(\because 28 + 6n = 52\)",
    r"\(\Rightarrow n = 4\)"))

q(2, "Inverse Trigonometric Functions",
  p(r"If \(\cot^{-1}(\alpha) = \cot^{-1}2 + \cot^{-1}8 + \cot^{-1}18 + \cot^{-1}32 + \ldots\) upto 100 terms, then \(\alpha\) is:"),
  opts("1.01", "1.00", "1.02", "1.03"),
  ["A"],
  p(r"\(T_n = \cot^{-1}(2n^2) = \tan^{-1}\left(\frac{1}{2n^2}\right) = \tan^{-1}\left(\frac{2}{4n^2}\right)\)",
    r"\(T_n = \tan^{-1}\left(\frac{(2n+1) - (2n-1)}{1 + (2n+1)(2n-1)}\right)\)",
    r"\(T_n = \tan^{-1}(2n+1) - \tan^{-1}(2n-1)\)",
    r"\(T_1 = \tan^{-1}(3) - \tan^{-1}(1)\)",
    r"\(T_2 = \tan^{-1}(5) - \tan^{-1}(3)\)",
    r"\(T_3 = \tan^{-1}(7) - \tan^{-1}(5)\)",
    r"\(\vdots\)",
    r"\(T_{100} = \tan^{-1}(201) - \tan^{-1}(199)\)",
    r"\(T_1 + T_2 + \ldots + T_{100} = \tan^{-1}(201) - \tan^{-1}(1) = \tan^{-1}\left(\frac{200}{202}\right) = \cot^{-1}\left(\frac{202}{200}\right) = \cot^{-1}\alpha\)",
    r"\(\alpha = 1.01\)"))

q(3, "Sequences and Series",
  p(r"The value of \(4 + \cfrac{1}{5 + \cfrac{1}{4 + \cfrac{1}{5 + \cfrac{1}{4 + \ldots\infty}}}}\) is :"),
  opts(r"\(2 + \frac{4}{\sqrt{5}}\sqrt{30}\)", r"\(2 + \frac{2}{5}\sqrt{30}\)", r"\(5 + \frac{2}{5}\sqrt{30}\)", r"\(4 + \frac{4}{\sqrt{5}}\sqrt{30}\)"),
  ["B"],
  p(r"Let \(4 + \cfrac{1}{5 + \cfrac{1}{4 + \cfrac{1}{5 + \ldots\infty}}} = y\)",
    r"\(y = 4 + \cfrac{1}{5 + \cfrac{1}{y}} \Rightarrow y = 4 + \frac{y}{1 + 5y} \Rightarrow y = \frac{4 + 21y}{1 + 5y}\)",
    r"\(\Rightarrow y + 5y^2 = 4 + 21y \Rightarrow 5y^2 - 20y - 4 = 0\)",
    r"\(\Rightarrow y = \frac{20 \pm \sqrt{400 + 80}}{10}\)",
    r"\(\Rightarrow y = \frac{20 + 4\sqrt{30}}{10},\ y = \frac{20 - 4\sqrt{30}}{10}\) (rejected because y cannot be negative)",
    r"\(\therefore y = \frac{20 + 4\sqrt{30}}{10} = 2 + \frac{2\sqrt{30}}{5}\)"))

at(3)

q(4, "Sets",
  p(r"If the Boolean expression \((p \Rightarrow q) \Leftrightarrow (q * (\sim p))\) is a tautology, then the Boolean expression \(p * (\sim q)\) is equivalent to :"),
  opts(r"\(\sim q \Rightarrow p\)", r"\(p \Rightarrow \sim q\)", r"\(p \Rightarrow q\)", r"\(q \Rightarrow p\)"),
  ["D"],
  p(r"\(p \to q \equiv {\sim}p \vee q\)",
    r"So \(* \equiv \vee\)",
    r"Thus \(p * (\sim q) \equiv p \vee (\sim q)\)",
    r"\(\equiv q \to p\)"))

q(5, "Straight Lines",
  p(r"In a triangle PQR, the co-ordinates of the points P and Q are \((-2, 4)\) and \((4, -2)\) respectively. If the equation of the perpendicular bisector of PR is \(2x - y + 2 = 0\), then the centre of the circumcircle of the \(\triangle PQR\) is:"),
  opts(r"\((1, 4)\)", r"\((0, 2)\)", r"\((-2, -2)\)", r"\((-1, 0)\)"),
  ["C"],
  p(img(5, 3, (150, 1010, 520, 1285), "Triangle PQR with P(-2, 4) at the top, Q(4, -2) at the bottom left and R at the bottom right. The perpendicular bisector of PQ (dashed, through M, the midpoint of PQ) and the perpendicular bisector of PR (dashed, through N, the midpoint of PR) meet at the circumcentre C inside the triangle."),
    r"Equation of line CN, \(2x - y + 2 = 0\) .....(1)",
    r"Mid point of PQ \(= M(1, 1)\)",
    r"Slope of PQ \(= \frac{4 + 2}{-2 - 4} = -1\)",
    r"Slope of CM \(= 1\) (perpendicular to PQ)",
    r"Equation of CM, \(y - 1 = 1(x - 1)\)",
    r"\(y = x\) .....(2)",
    "Intersection point of line CM and CN is circumcentre C.",
    r"By solving equation (1) and (2)",
    r"\(C(-2, -2)\)"))

at(4)

q(6, "Conic Sections",
  p(r"The line \(2x - y + 1 = 0\) is a tangent to the circle at the point \((2, 5)\) and the centre of the circle lies on \(x - 2y = 4\). Then, the radius of the circle is :"),
  opts(r"\(5\sqrt{3}\)", r"\(5\sqrt{4}\)", r"\(4\sqrt{5}\)", r"\(3\sqrt{5}\)"),
  ["D"],
  p(r"Centre lies in the line \(x - 2y - 4 = 0\). Let centre be \(\left(h, \frac{h - 4}{2}\right)\)",
    img(6, 4, (180, 495, 520, 702), "A circle with centre O at (h, (h-4)/2). The tangent line 2x - y + 1 = 0 touches the circle at the point A(2, 5) at the top, and OA is drawn as a vertical segment from A down to O."),
    r"Slope of OA \((m_{OA}) = \frac{5 - \left(\frac{h - 4}{2}\right)}{2 - h} = -\frac{1}{2}\)",
    r"\(\Rightarrow \frac{10 - h + 4}{4 - 2h} = -\frac{1}{2}\)",
    r"\(\Rightarrow \frac{14 - h}{4 - 2h} = -\frac{1}{2}\)",
    r"\(\Rightarrow h = 8\)",
    r"\(\therefore\) Centre \(O = (8, 2)\)",
    r"\(\therefore\) Radius \(= \sqrt{(8 - 2)^2 + (2 - 5)^2} = 3\sqrt{5}\)"))

q(7, "Differential Equations",
  p(r"Which of the following is true for \(y(x)\) that satisfies the differential equation \(\frac{dy}{dx} = xy - 1 + x - y;\ y(0) = 0\):"),
  opts(r"\(y(1) = e^{\frac{1}{2}} - e^{-\frac{1}{2}}\)", r"\(y(1) = 1\)", r"\(y(1) = e^{-\frac{1}{2}} - 1\)", r"\(y(1) = e^{\frac{1}{2}} - 1\)"),
  ["C"],
  p(r"\(\Rightarrow \frac{dy}{dx} = (x - 1)(y + 1)\)",
    r"\(\Rightarrow \frac{dy}{y + 1} = (x - 1)dx\)",
    "Integrating both side",
    r"\(\Rightarrow \ln(y + 1) = \frac{x^2}{2} - x + c\)",
    r"passes through origin \((0, 0)\)",
    r"\(\Rightarrow c = 0\)",
    r"\(\Rightarrow \ln(y + 1) = \frac{x^2}{2} - x\)",
    r"so, \(y(1)\) is",
    r"\(\Rightarrow \ln(y + 1) = -\frac{1}{2} \Rightarrow y = e^{-\frac{1}{2}} - 1\)"))

at(5)

q(8, "Complex Numbers and Quadratic Equations",
  p(r"The area of the triangle with vertices \(A(z), B(iz)\) and \(C(z + iz)\) is :"),
  opts(r"\(\frac{1}{2}|z + iz|^2\)", r"\(\frac{1}{2}\)", "1", r"\(\frac{1}{2}|z|^2\)"),
  ["D"],
  p(img(8, 5, (190, 510, 490, 840), "Argand diagram with axes Im and Re meeting at O. Point P(z) is in the first quadrant, Q(iz) is in the second quadrant, and R(z + iz) is above them on the far side of the imaginary axis. OP and OQ both have length |z| and are perpendicular; PR and QR (dotted) complete the square OPRQ, with PR and QR of length |iz| = |z|."),
    r"Required area \(=\) area of \(\triangle OPQ\)",
    r"\(= \frac{1}{2}(OP)(OQ) = \frac{1}{2}|z||iz|\)",
    r"\(= \frac{|z^2|}{2}\)"))

q(9, "Relations and Functions",
  p(r"The inverse of \(y = 5^{\log x}\) is :"),
  opts(r"\(x = 5^{\frac{1}{\log y}}\)", r"\(x = 5^{\log y}\)", r"\(x = y^{\frac{1}{\log 5}}\)", r"\(x = y^{\log 5}\)"),
  ["C"],
  p(r"\(y = 5^{\log x}\)",
    r"\(y = x^{\log 5}\)",
    r"\(y^{\frac{1}{\log 5}} = x\)"))

at(6)

q(10, "Determinants",
  p(r"The system of equations \(kx + y + z = 1,\ x + ky + z = k\) and \(x + y + zk = k^2\) has no solution if k is equals to :"),
  opts("1", "-2", "-1", "0"),
  ["B"],
  p(r"\(\Delta = \begin{vmatrix} k & 1 & 1 \\ 1 & k & 1 \\ 1 & 1 & k \end{vmatrix}\)",
    "After expansion",
    r"\(\Delta = (k - 1)^2(k + 2) = 0\)",
    r"\(\Rightarrow k = 1, -2\)",
    r"But, \(k = 1\), three planes are identical",
    r"So, \(k = -2\)"))

q(11, "Probability",
  p(r"Two dices are rolled. If both dices have six faces numbered 1, 2, 3, 5, 7 and 11, then the probability that the sum of the numbers on the top faces is less than or equal to 8 is :"),
  opts(r"\(\frac{5}{12}\)", r"\(\frac{4}{9}\)", r"\(\frac{17}{36}\)", r"\(\frac{1}{2}\)"),
  ["C"],
  p(r"\(n(S) = 36\)",
    r"\(A = \text{sum} \le 8\)",
    r"\(= \{(1, 1), (1, 2), (1, 3), (1, 5), (1, 7), (2, 1), (2, 2), (2, 3), (2, 5), (3, 1), (3, 2), (3, 3), (3, 5), (5, 1), (5, 2), (5, 3), (7, 1)\}\)",
    r"\(\therefore n(A) = 17\)",
    r"\(p(A) = \frac{17}{36}\)"))

q(12, "Conic Sections",
  p(r"Choose the incorrect statement about the two circles whose equations are given below",
    r"\(x^2 + y^2 - 10x - 10y + 41 = 0\) and \(x^2 + y^2 - 16x - 10y + 80 = 0\)"),
  opts("Circles have two intersection points.", "Both circles pass through the Centre of each other.",
       "Both circles' centres lie inside region of one another.",
       "Distance between two centres is the average of radii of both the circles."),
  ["C"],
  p(img(12, 7, (170, 155, 340, 272), "Two circles of equal radius 3 with centres (5, 5) and (8, 5), 3 apart. Each circle passes through the centre of the other, and they intersect at two points."),
    r"\(x^2 + y^2 - 10x - 10y + 41 = 0\)",
    r"\(C_1 = (5, 5)\) and \(r_1 = 3\)",
    r"\(x^2 + y^2 - 16x - 10y + 80 = 0\)",
    r"\(C_2 = (8, 5)\) and \(r_2 = 3\)",
    r"\(C_1C_2 = 3 = r_1 = r_2\)"))

at(7)

q(13, "Three Dimensional Geometry",
  p(r"The equation of the plane which contains the y-axis and passes through the point \((1, 2, 3)\) is :"),
  opts(r"\(x + 3z = 0\)", r"\(3x + z = 6\)", r"\(3x - z = 0\)", r"\(x + 3z = 10\)"),
  ["C"],
  p(r"Let plane be \(x + \lambda z = 0\) ....... (i)",
    r"passes through \((1, 2, 3)\)",
    r"\(1 + 3\lambda = 0\)",
    r"\(\Rightarrow \lambda = -\frac{1}{3}\) putting in Equation (i)",
    r"\(3x - z = 0\)"))

q(14, "Inverse Trigonometric Functions",
  p(r"The sum of possible values of x for \(\tan^{-1}(x + 1) + \cot^{-1}\left(\frac{1}{x - 1}\right) = \tan^{-1}\left(\frac{8}{31}\right)\) is:"),
  opts(r"\(-\frac{31}{4}\)", r"\(-\frac{32}{4}\)", r"\(-\frac{33}{4}\)", r"\(-\frac{30}{4}\)"),
  ["B"],
  p(r"Let \(\tan^{-1}(x + 1) = A,\quad \tan^{-1}\frac{1}{x - 1} = B\)",
    r"\(A + \frac{\pi}{2} - B = \tan^{-1}\frac{8}{31}\)",
    r"\(\tan(A - B) = \tan\left(\tan^{-1}\frac{8}{31} - \frac{\pi}{2}\right) = -\frac{31}{8}\)",
    r"\(\frac{x + 1 - \frac{1}{x - 1}}{1 + \frac{x + 1}{x - 1}} = \frac{-31}{8}\)",
    r"\(4x^2 + 31x - 8 = 0\)",
    r"\(x = -8,\ \frac{1}{4}\)",
    r"If \(x = \frac{1}{4}\)",
    r"\(\tan^{-1}(x + 1) \in \left(0, \frac{\pi}{2}\right)\) \& \(\cot^{-1}\left(\frac{1}{x - 1}\right) \in \left(\frac{\pi}{2}, \pi\right)\)",
    r"LHS \(\gt \frac{\pi}{2}\) \& RHS \(\lt \frac{\pi}{2}\)",
    "Not possible",
    r"Hence \(x = -8\)"))

at(8)

q(15, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} - 3\hat{j} + 4\hat{k}\) and \(\vec{b} = 7\hat{i} + \hat{j} - 6\hat{k}\). If \(\vec{r} \times \vec{a} = \vec{r} \times \vec{b},\ \vec{r} \cdot (\hat{i} + 2\hat{j} + \hat{k}) = -3\), then \(\vec{r} \cdot (2\hat{i} - 3\hat{j} + \hat{k})\) is equal to:"),
  opts("12", "13", "10", "8"),
  ["A"],
  p(r"\(\vec{r} \times \vec{a} - \vec{r} \times \vec{b} = 0\)",
    r"\(\Rightarrow \vec{r} \times (\vec{a} - \vec{b}) = 0\)",
    r"\(\Rightarrow \vec{r} = \lambda(\vec{a} - \vec{b})\)",
    r"\(\Rightarrow \vec{r} = \lambda(-5\hat{i} - 4\hat{j} + 10\hat{k})\)",
    r"Also \(\vec{r} \cdot (\hat{i} + 2\hat{j} + \hat{k}) = -3\)",
    r"\(\Rightarrow \lambda(-5 - 8 + 10) = -3\)",
    r"\(\Rightarrow \lambda = 1\)",
    r"Now \(\vec{r} = -5\hat{i} - 4\hat{j} + 10\hat{k}\)",
    r"\(= \vec{r} \cdot (2\hat{i} - 3\hat{j} + \hat{k})\)",
    r"\(= -10 + 12 + 10 = 12\)"))

q(16, "Matrices",
  p(r"If \(A = \begin{pmatrix} 0 & \sin\alpha \\ \sin\alpha & 0 \end{pmatrix}\) and \(\det\left(A^2 - \frac{1}{2}I\right) = 0\), then a possible value of \(\alpha\) is:"),
  opts(r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{2}\)"),
  ["A"],
  p(r"\(A = \begin{bmatrix} 0 & \sin\alpha \\ \sin\alpha & 0 \end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix} 0 & \sin\alpha \\ \sin\alpha & 0 \end{bmatrix}\begin{bmatrix} 0 & \sin\alpha \\ \sin\alpha & 0 \end{bmatrix}\)",
    r"\(A^2 = \begin{bmatrix} \sin^2\alpha & 0 \\ 0 & \sin^2\alpha \end{bmatrix}\)",
    r"\(A^2 - \frac{I}{2} = \begin{bmatrix} \sin^2\alpha - \frac{1}{2} & 0 \\ 0 & \sin^2\alpha - \frac{1}{2} \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}\)",
    r"\(\Rightarrow \sin^2\alpha - \frac{1}{2} = 0\)",
    r"\(\Rightarrow \sin\alpha = \frac{1}{\sqrt{2}}\)",
    r"\(\alpha = \frac{\pi}{4}\)"))

at(9)

q(17, "Binomial Theorem",
  p(r"If the fourth term in the expansion of \((x + x^{\log_2 x})^7\) is 4480, then the value of x where \(x \in N\) is equal to :"),
  opts("1", "2", "4", "3"),
  ["B"],
  p(r"\(T_{r+1} = {}^7C_r \cdot x^{7-r} \cdot \left(x^{\log_2 x}\right)^r\)",
    r"\(T_4 = {}^7C_3 \cdot x^4 \cdot \left(x^{\log_2 x}\right)^3 = 4480\)",
    r"\(\Rightarrow 35\,x^4 \cdot x^{3\log_2 x} = 4480\)",
    r"\(\Rightarrow x^4 \cdot x^{3\log_2 x} = 128\)",
    r"\(\Rightarrow x^4 \cdot x^{3\log_2 x} = 2^4 \cdot 2^3\)",
    r"\(\Rightarrow x = 2\)"),
  note="The question prints 'the fourth term is the expansion of'; read as 'in the expansion of'.")

q(18, "Integrals",
  p(r"Which of the following statements is incorrect for the function \(g(\alpha)\) for \(\alpha \in R\) such that",
    r"\(g(\alpha) = \int_{\pi/6}^{\pi/3}\frac{\sin^{\alpha}x}{\cos^{\alpha}x + \sin^{\alpha}x}dx\)"),
  opts(r"\(g(\alpha)\) is a strictly decreasing function", r"\(g(\alpha)\) has an inflection point at \(\alpha = -\frac{1}{2}\)",
       r"\(g(\alpha)\) is a strictly increasing function", r"\(g(\alpha)\) is an even function"),
  ["A", "B", "C"],
  p(r"\(g(\alpha) = \int_{\pi/6}^{\pi/3}\frac{(\sin x)^{\alpha}}{(\sin x)^{\alpha} + (\cos x)^{\alpha}}dx\) ....(1)",
    r"Applying \(g(x) = g(a + b - x)\)",
    r"\(g(\alpha) = \int_{\pi/6}^{\pi/3}\frac{(\cos x)^{\alpha}}{(\cos x)^{\alpha} + (\sin x)^{\alpha}}dx\) .....(2)",
    "Adding (1) & (2)",
    r"\(2g(\alpha) = \int_{\pi/6}^{\pi/3}1\,dx\)",
    r"\(g(\alpha) = \frac{\pi}{12}\)"),
  note="The source's answer is '(1 or 2 or 3)': g is a constant (pi/12), so options 1, 2 and 3 are all incorrect statements and all three are accepted.")

at(10)

q(19, "Limits and Derivatives",
  p(r"The value of \(\lim_{x \to 0^+}\frac{\cos^{-1}\left(x - [x]^2\right)\sin^{-1}\left(x - [x]^2\right)}{x - x^3}\), where \([x]\) denotes the greatest integer \(\le x\) is :"),
  opts(r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{2}\)", r"\(\pi\)", "0"),
  ["B"],
  p(r"\(\lim_{x \to 0^+}\frac{\sin^{-1}(x - [x]^2)\cos^{-1}(x - [x]^2)}{x - x^3}\)",
    r"\(= \lim_{x \to 0^+}\frac{\sin^{-1}(x) \cdot \cos^{-1}(x)}{x(1 - x^2)}\)",
    r"\(= \lim_{x \to 0^+}\left(\frac{\sin^{-1}x}{x}\right)\frac{\cos^{-1}x}{(1 - x^2)} = 1 \cdot \frac{(\cos^{-1}0)}{1 - 0} = \frac{\pi}{2}\)"))

q(20, "Sets",
  p(r"In a school, there are three types of games to be played. Some of the students play two types of games but none play all the three games. Which Venn diagrams can justify the above statement?",
    img(20, 10, (425, 872, 765, 990), "Three Venn diagrams labelled P, Q and R. Each shows three overlapping circles with a region common to all three: in P two overlapping circles lie inside a larger circle, in Q and R a large circle overlaps two smaller circles in different arrangements.")),
  opts("P and Q", "P and R", "Q and R", "None of these"),
  ["D"],
  p(r"\(A \cap B \cap C\) is visible in all three Venn diagram"))

at(11)

q(21, "Application of Derivatives",
  p(r"The maximum value of z in the following equation \(z = 6xy + y^2\), where \(3x + 4y \le 100\) and \(4x + 3y \le 75\) for \(x \ge 0\) and \(y \ge 0\) is ......................"),
  [],
  {"value": 904, "tolerance": 0},
  p(img(21, 11, (180, 425, 420, 590), "Feasible region in the first quadrant bounded by the axes and the two lines 3x + 4y = 100 and 4x + 3y = 75, shaded near the origin. Marked points: (0, 25), (0, 0), (75/4, 0) and (100/3, 0)."),
    r"\(x = \frac{75 - 3y}{4}\)",
    r"\(z = 6\left(\frac{75 - 3y}{4}\right)y + y^2\)",
    r"\(= \frac{1}{2}\left(225y - 7y^2\right)\)",
    r"\(= z_{max} = \frac{(225)^2}{2 \times 4 \times 7} = 904.01\) nearest integer \(= 904\)"),
  note="The PDF prints the numerical-section questions as 1 to 10 (a restart of numbering); they are numbered 21 to 30 here, after the 20 multiple-choice questions.")

q(22, "Conic Sections",
  p(r"The minimum distance between any two points \(P_1\) and \(P_2\) while considering point \(P_1\) on one circle and point \(P_2\) on the other circle for the given circle' equations.",
    r"\(x^2 + y^2 - 10x - 10y + 41 = 0\)",
    r"\(x^2 + y^2 - 24x - 10y + 160 = 0\) is ............."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Let \(C_1 \equiv x^2 + y^2 - 10x - 10y + 41 = 0\)",
    r"\(\therefore\) Centre \((C_1) = (5, 5)\) and Radius \((r_1) = 3\)",
    r"Let \(C_2 \equiv x^2 + y^2 - 24x - 10y + 160 = 0\)",
    r"\(\therefore\) Centre \((C_2) = (12, 5)\) and Radius \((r_2) = 3\)",
    r"\(C_1C_2 = \sqrt{49 + 10} = 7\)",
    r"\(\sqrt{49 + 0} = 7\)",
    r"\(r_1 + r_2 = 6 \Rightarrow C_1C_2 \gt r_1 + r_2\) means circle are completely apart from each other",
    img(22, 12, (180, 160, 540, 285), "Two separate circles with centres C1 and C2 on a common horizontal line. The line meets the first circle at P and the second circle at Q, the two nearest points on the circles, with a gap between them."),
    r"Minimum distance between circle \(= C_1C_2 - (r_1 + r_2) = 7 - 6 = 1\)"),
  note="The question prints the first circle's equation as 'x^2 + x^2 - 10x - 10y + 41 = 0' in its English text; read as x^2 + y^2 (as in the Hindi text and the solution). The PDF prints this question's number as 2 (numbering restarts in the numerical section); numbered 22 here.")

at(12)

q(23, "Three Dimensional Geometry",
  p(r"If the equation of the plane passing through the line of intersection of the planes \(2x - 7y + 4z - 3 = 0\), \(3x - 5y + 4z + 11 = 0\) and the point \((-2, 1, 3)\) is \(ax + by + cz - 7 = 0\), then the value of \(2a + b + c - 7\) is ......."),
  [],
  {"value": 4, "tolerance": 0},
  p("Equation of required plane",
    r"\(2x - 7y + 4z - 3 + \lambda(3x - 5y + 4z + 11) = 0\) ......(i)",
    r"passes through \((-2, 1, 3)\)",
    r"\(-4 - 7 + 12 - 3 + \lambda(-6 - 5 + 12 + 11) = 0 \Rightarrow \lambda = \frac{1}{6}\) putting in equation (i)",
    r"\(12x - 42y + 24z - 18 + (3x - 5y + 4z + 11) = 0\)",
    r"\(15x - 47y + 28z - 7 = 0\)",
    r"\(a = 15,\ b = -47,\ c = 28\)",
    r"\(2a + b + c - 7 = 4\)"),
  note="The PDF prints this question's number as 3 (numbering restarts in the numerical section); numbered 23 here. The question prints 'the plan' for 'the plane'; corrected.")

q(24, "Limits and Derivatives",
  p(r"If the function \(f(x) = \frac{\cos(\sin x) - \cos x}{x^4}\) is continuous at each point in its domain and \(f(0) = \frac{1}{k}\), then k is ......"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(f(0) = \lim_{x \to 0}\frac{\cos(\sin x) - \cos x}{x^4}\)",
    r"\(= \lim_{x \to 0}\frac{2\sin\left(\frac{\sin x + x}{2}\right)\sin\left(\frac{x - \sin x}{2}\right)}{x^4}\)",
    r"\(= \lim_{x \to 0} 2\,\frac{\sin\left(\frac{\sin x + x}{2}\right)}{\left(\frac{\sin x + x}{2}\right)} \cdot \left(\frac{\frac{\sin x + x}{2}}{x}\right) \cdot \frac{\sin\left(\frac{x - \sin x}{2}\right)}{\left(\frac{x - \sin x}{2}\right)} \cdot \frac{x - \sin x}{2x^3}\)",
    r"\(= 2 \cdot 1 \cdot \frac{(1 + 1)}{2} \cdot 1 \cdot \lim_{x \to 0}\frac{x - \left(x - \frac{x^3}{3!} + \ldots\right)}{2x^3}\)",
    r"\(= 2 \cdot \frac{1}{12} = \frac{1}{6} = \frac{1}{k} \Rightarrow k = 6\)"),
  note="The PDF prints this question's number as 4 (numbering restarts in the numerical section); numbered 24 here.")

at(13)

q(25, "Vector Algebra",
  p(r"If \(\vec{a} = \alpha\hat{i} + \beta\hat{j} + 3\hat{k}\), \(\vec{b} = -\beta\hat{i} - \alpha\hat{j} - \hat{k}\) and \(\vec{c} = \hat{i} - 2\hat{j} - \hat{k}\) such that \(\vec{a} \cdot \vec{b} = 1\) and \(\vec{b} \cdot \vec{c} = -3\), then \(\frac{1}{3}\left((\vec{a} \times \vec{b}) \cdot \vec{c}\right)\) is equal to ......"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\vec{a} \cdot \vec{b} = 1 \Rightarrow -\alpha\beta - \alpha\beta - 3 = 1\)",
    r"\(\Rightarrow -2\alpha\beta = 4\)",
    r"\(\Rightarrow \alpha\beta = -2\) .....(i)",
    r"\(\vec{b} \cdot \vec{c} = -3\)",
    r"\(\Rightarrow -\beta + 2\alpha + 1 = -3\)",
    r"\(\beta - 2\alpha = 4\) ...... (ii)",
    r"Solving (i) and (ii) \(\alpha = -1,\ \beta = 2\)",
    r"\(\frac{1}{3}[\vec{a}\,\vec{b}\,\vec{c}] = \frac{1}{3}\begin{vmatrix} \alpha & \beta & 3 \\ -\beta & -\alpha & -1 \\ 1 & -2 & -1 \end{vmatrix}\)",
    r"\(= \frac{1}{3}\begin{vmatrix} -1 & 2 & 3 \\ -2 & 1 & -1 \\ 1 & -2 & -1 \end{vmatrix}\)",
    r"\(= 2\)"),
  note="The PDF prints this question's number as 5 (numbering restarts in the numerical section); numbered 25 here.")

q(26, "Binomial Theorem",
  p(r"If \((2021)^{3762}\) is divided by 17, then the remainder is .........."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(2021 = 17m - 2,\ m \in I\)",
    r"\((2021)^{3762} = 17\lambda + 2^{3762}\)",
    r"\(= 17\lambda + 2^{4 \times 940 + 2}\)",
    r"\(= 17\lambda + (16)^{940} \cdot 4\)",
    r"\(= 17\lambda + 4(17 - 1)^{940}\)",
    r"\(= 17\lambda + 17\mu + 4\)",
    "Remainder = 4"),
  note="The PDF prints this question's number as 6 (numbering restarts in the numerical section); numbered 26 here.")

q(27, "Probability",
  p(r"Let there be three independent events \(E_1, E_2\) and \(E_3\). The probability that only \(E_1\) occurs is \(\alpha\), only \(E_2\) occurs is \(\beta\) and only \(E_3\) occurs is \(\gamma\). Let 'p' denote the probability of none of events occurs that satisfies the equations \((\alpha - 2\beta)p = \alpha\beta\) and \((\beta - 3\gamma)p = 2\beta\gamma\). All the given probabilities are assumed to lie in the interval (0, 1).",
    r"Then, \(\frac{\text{Probability of occurrence of } E_1}{\text{Probability of occurrence of } E_3}\) is equal to ................"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Let x, y, z be probability of \(E_1, E_2, E_3\) respectively",
    r"\(\Rightarrow x(1 - y)(1 - z) = \alpha \qquad \Rightarrow y(1 - x)(1 - z) = \beta\)",
    r"\(\Rightarrow z(1 - x)(1 - y) = \gamma \qquad \Rightarrow (1 - x)(1 - y)(1 - z) = p\)",
    r"Putting in the given relation we get \(x = 2y\) and \(y = 3z \Rightarrow x = 6z \Rightarrow \frac{x}{z} = 6\)"),
  note="The PDF prints this question's number as 7 (numbering restarts in the numerical section); numbered 27 here.")

at(14)

q(28, "Integrals",
  p(r"If \([\,.\,]\) represents the greatest integer function, then the value of \(\left|\int_0^{\sqrt{\pi/2}}\left([x^2] - \cos x\right)dx\right|\) is ........"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\left|\int_0^1[0 - \cos x]dx + \int_1^{\sqrt{\pi/2}}[1 - \cos x]dx\right|\)",
    r"\(\left|\int_0^1(-1)dx + \sqrt{\frac{\pi}{2}} - 1 - \sqrt{\frac{\pi}{2}} + 1\right| = 1\)"),
  note="The PDF prints this question's number as 8 (numbering restarts in the numerical section); numbered 28 here.")

q(29, "Determinants",
  p(r"If \(A = \begin{bmatrix} 2 & 3 \\ 0 & -1 \end{bmatrix}\), then the value of \(\det(A^4) + \det\left(A^{10} - (\text{Adj}(2A))^{10}\right)\) is equal to ......."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(A^n = \begin{bmatrix} 2^n & 2^n - 1 \\ 0 & -1 \end{bmatrix}\) \quad \(n \in 2N\)",
    r"and \(A^n = \begin{bmatrix} 2^n & 2^n + 1 \\ 0 & -1 \end{bmatrix}\) \quad \(n \in 2N + 1\)",
    r"\(\det(A^4) = (\det A)^4 = (-2)^4 = 16\)",
    r"\(A^{10} = \begin{bmatrix} 2^{10} & 2^{10} - 1 \\ 0 & 1 \end{bmatrix}\)",
    r"\(2A = \begin{bmatrix} 4 & 6 \\ 0 & -2 \end{bmatrix}\)",
    r"\(\text{adj}(2A) = \begin{bmatrix} -2 & -6 \\ 0 & 4 \end{bmatrix}\)",
    r"\((\text{adj}(2A))^{10} = 2^{10}\begin{bmatrix} 1 & 3 \\ 0 & -2 \end{bmatrix}^{10}\)",
    r"\(= 2^{10}\begin{bmatrix} 1 & -(2^{10} - 1) \\ 0 & 2^{10} \end{bmatrix}\)",
    r"\(= 2^{10}\begin{bmatrix} 1 & -1023 \\ 0 & 1024 \end{bmatrix}\)",
    r"\(A^{10} - (\text{adj}(2A))^{10} = \begin{bmatrix} 0 & 2^{11} \times 1023 \\ 0 & 1 - (1024)^2 \end{bmatrix}\)",
    r"\(|A^{10} - (\text{adj}(2A))^{10}| = 0\)",
    r"So, \(\det(A^4) + \det\left(A^{10} - (\text{adj}(2A))^{10}\right) = 16 - 0 = 16\)"),
  note="The PDF prints this question's number as 9 (numbering restarts in the numerical section); numbered 29 here. The printed working is loose in places (for example the matrix powers are written without full steps); the answer 16 follows from det(A^4) = 16 and the singular second matrix.")

at(15)

q(30, "Application of Derivatives",
  p(r"If \(f(x) = \sin\left(\cos^{-1}\left(\frac{1 - 2^{2x}}{1 + 2^{2x}}\right)\right)\) and its first derivative with respect to x is \(-\frac{b}{a}\log_e 2\) when \(x = 1\), where a and b are integers, then the minimum value of \(|a^2 - b^2|\) is ............."),
  [],
  {"value": 481, "tolerance": 0},
  p(r"\(f(x) = \sin\left(\cos^{-1}\left(\frac{1 - 2^{2x}}{1 + 2^{2x}}\right)\right)\)",
    r"\(f(x) = \sqrt{1 - \left(\frac{1 - 2^{2x}}{1 + 2^{2x}}\right)^2}\)",
    r"\(= \sqrt{\frac{(1 + 2^{2x})^2 - (1 - 2^{2x})^2}{(1 + 2^{2x})^2}}\)",
    r"\(f(x) = \frac{2 \cdot 2^x}{1 + 2^{2x}}\)",
    r"\(f'(x) = \frac{(1 + 2^{2x})(2 \cdot 2^x \cdot \ln 2) - 2 \cdot 2^x \cdot 2^{2x} \cdot \ln 2 \cdot 2}{(1 + 2^{2x})^2}\)",
    r"\(f'(1) = \frac{20\ln 2 - 32\ln 2}{25} = -\frac{12}{25}\ln 2\)",
    r"\(b = 12,\ a = 25\)",
    r"\(|a^2 - b^2| = |625 - 144| = 481\)"),
  note="The PDF prints this question's number as 10 (numbering restarts in the numerical section); numbered 30 here.")

paper.save()
