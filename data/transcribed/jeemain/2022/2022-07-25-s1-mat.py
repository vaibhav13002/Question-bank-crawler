"""25 Jul 2022 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-25-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Relations and Functions",
  p(r"The total number of functions, \(f : \{1,2,3,4,\} \rightarrow \{1,2,3,4,5,6\}\) such that \(f(1) + f(2) = f(3)\), is equal to :"),
  opts("60", "90", "108", "126"),
  ["B"],
  p(r"C-I \(f(3) = 2\)",
    r"\(f(1) + f(2) = 2\): (1, 1); \(f(4) = 1,2,3,4,5,6\), so \(= 1 \times 6\)",
    r"C-II \(f(3) = 3\)",
    r"\(f(1) + f(2) = 3\): (1, 2), (2, 1); \(f(4) = 1,2,\ldots,6\), so \(= 2 \times 6\)",
    r"C-III \(f(3) = 4\)",
    r"\(f(1) + f(2) = 4\): (1, 3), (2, 2), (3, 1); so \(= 3 \times 6\)",
    r"C-IV \(f(4) = 5\)",
    r"\(f(1) + f(2) = 5\): (1, 4), (2, 3), (3, 2), (4, 1); so \(= 4 \times 6\)",
    r"C-V \(f(4) = 6\)",
    r"\(f(1) + f(2) = 6\): (1, 5), (2, 4), (3, 3), (4, 2), (5, 1); so \(= 5 \times 6\)",
    r"Total \(= 6(1 + 2 + 3 + 4 + 5) = 90\)"),
  note="The source's case headings C-IV and C-V say f(4) where f(3) is meant; kept as printed. The answer is unaffected.")

q(2, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha, \beta, \gamma, \delta\) are the roots of the equation \(x^4 + x^3 + x^2 + x + 1 = 0\), then \(\alpha^{2021} + \beta^{2021} + \gamma^{2021} + \delta^{2021}\) is equal to :"),
  opts(r"\(-4\)", r"\(-1\)", "1", "4"),
  ["B"],
  None)

at(3)

q(3, "Complex Numbers and Quadratic Equations",
  p(r"For \(n \in \mathbf{N}\), let \(S_n = \{z \in \mathbf{C} : |z - 3 + 2i| = \frac{n}{4}\}\) and \(T_n = \{z \in \mathbf{C} : |z - 2 + 3i| = \frac{1}{n}\}\). Then the number of elements in the set \(\{n \in \mathbf{N} : S_n \cap T_n = \phi\}\) is :"),
  opts("0", "2", "3", "4"),
  ["A", "B", "C", "D"],
  p(r"\(S_n\): circle with centre \((3, -2)\) and radius \(\frac{n}{4}\); \(T_n\): circle with centre \((2, -3)\) and radius \(\frac{1}{n}\). Distance between the centres \(= \sqrt{2} \approx 1.414\).",
    r"\(S_n \cap T_n = \phi\) when \(\frac{n}{4} + \frac{1}{n} \lt \sqrt{2}\) or \(\left|\frac{n}{4} - \frac{1}{n}\right| \gt \sqrt{2}\).",
    r"\(n = 1, 2, 3, 4\): \(\frac{n}{4} + \frac{1}{n} = 1.25, 1, 1.08, 1.25 \lt \sqrt{2}\), so the circles are apart.",
    r"\(n = 5, 6\): the circles meet.",
    r"\(n \geq 7\): \(\frac{n}{4} - \frac{1}{n} \geq 1.61 \gt \sqrt{2}\), so \(T_n\) lies inside \(S_n\) without meeting it.",
    "So the set is infinite, and none of the options is correct."),
  status="BONUS",
  key="Bonus on review (NTA key as quoted by Resonance: option 4; Resonance: Bonus)",
  note="The circles fail to meet for n = 1, 2, 3, 4 and again for every n ≥ 7 (the small circle lies inside the large one), so the set is infinite and none of 0, 2, 3, 4 is correct; NTA's option D (4) counts only n = 1 to 4. Marked bonus with all options accepted, as Resonance does; a solution has been written out (none was printed).")

q(4, "Determinants",
  p(r"The number of \(\theta \in (0, 4\pi)\) for which the system of linear equations",
    r"\(3(\sin 3\theta)x - y + z = 2\)",
    r"\(3(\cos 2\theta)x + 4y + 3z = 3\)",
    r"\(6x + 7y + 7z = 9\)",
    "has no solution, is :"),
  opts("6", "7", "8", "9"),
  ["B"],
  p(r"\(\Delta = \begin{vmatrix} 3\sin 3\theta & -1 & 1 \\ 3\cos 2\theta & 4 & 3 \\ 6 & 7 & 7 \end{vmatrix} = 0\)",
    r"\(21\sin 3\theta + 42\cos 2\theta - 42 = 0\)",
    r"\(\Rightarrow \sin 3\theta + 2\cos 2\theta - 2 = 0\)",
    r"\(3\sin\theta - 4\sin^3\theta + 2(1 - 2\sin^2\theta) - 2 = 0\)",
    r"\(\Rightarrow 3\sin\theta - 4\sin^3\theta - 2\cdot 2\sin^2\theta = 0\)",
    r"\(\Rightarrow \sin\theta = 0\) or \(4\sin^2\theta + 4\sin\theta - 3 = 0\)",
    r"\(\theta = 0, \pi, 2\pi, 3\pi, 4\pi\) or \(4\sin^2\theta + 6\sin\theta - 2\sin\theta - 3 = 0\)",
    r"\(\Rightarrow (2\sin\theta - 1)(2\sin\theta + 3) = 0\)",
    r"\(\sin\theta = \frac{1}{2},\ \sin\theta = -\frac{3}{2}\) (Reject)",
    r"\(\Rightarrow\) 4 solutions",
    "so total 9 values"),
  note="In the printed working, theta = 0 and 4 pi are not in the open interval (0, 4 pi), so sin theta = 0 gives 3 values there and the total is 3 + 4 = 7, which is option (B); the source's closing line says \"9 values\". Both the option and the answer key are B, so the printed text is kept.")

q(5, "Limits and Derivatives",
  p(r"If \(\lim_{n \to \infty}\left(\sqrt{n^2 - n - 1} + n\alpha + \beta\right) = 0\), then \(8(\alpha + \beta)\) is equal to :"),
  opts("4", "-8", "-4", "8"),
  ["C"],
  p(r"\(\lim_{n \to \infty}\left(\sqrt{n^2 - n + 1} + n\alpha + \beta\right) = 0\), clearly \(\alpha \lt 0\)",
    r"\(\Rightarrow \lim_{n \to \infty}\left(\sqrt{n^2 - n + 1} + (n\alpha + \beta)\right)\left(\frac{\sqrt{n^2 - n + 1} - (n\alpha + \beta)}{\sqrt{n^2 - n + 1} - (n\alpha + \beta)}\right) = 0\)",
    r"\(\Rightarrow \lim_{n \to \infty}\frac{n^2 - n + 1 - (n^2\alpha^2 + 2n\alpha\beta + \beta^2)}{\sqrt{n^2 - n + 1} - (n\alpha + \beta)} = 0\)",
    r"\(\Rightarrow \lim_{n \to \alpha}\frac{n^2(1 - \alpha^2) - n(1 + 2\alpha\beta) + (1 - \beta^2)}{\left(\sqrt{n^2 - n + 1} - n\alpha - \beta\right)} = 0\)",
    r"clearly \(1 - \alpha^2 = 0 \Rightarrow \alpha = \pm 1\) but \(\because \alpha \lt 0\ \therefore \alpha = -1\)",
    r"\(\Rightarrow \lim_{n \to \alpha}\frac{-n(1 - 2\beta) + (1 - \beta^2)}{\left(\sqrt{n^2 - n + 1} - n\alpha - \beta\right)} = 0\)",
    r"\(\Rightarrow \lim_{n \to \alpha}\frac{(2\beta - 1) + \left(\frac{1 - \beta^2}{n}\right)}{\left(\sqrt{1 - \frac{1}{n} + \frac{1}{n^2}} - \alpha - \frac{\beta}{n}\right)} = 0 \Rightarrow \frac{(2\beta - 1)}{1 - \alpha} = 0 \Rightarrow \beta = \frac{1}{2}\)",
    r"\(\therefore 8(\alpha + \beta) = 8\left(-1 + \frac{1}{2}\right) = 8\left(-\frac{1}{2}\right) = -4\)"),
  note="The source's working has typos (n - 1 written as n + 1 inside the root in the first line; the limit is written n tends to alpha instead of infinity). Kept as printed; the answer is unaffected.")

at(4)

q(6, "Application of Derivatives",
  p(r"If the absolute maximum value of the function \(f(x) = (x^2 - 2x + 7)\,e^{(4x^3 - 12x^2 - 180x + 31)}\) in the interval \([-3, 0]\) is \(f(\alpha)\), then :"),
  opts(r"\(\alpha = 0\)", r"\(\alpha = -3\)", r"\(\alpha \in (-1, 0)\)", r"\(\alpha \in (-3, -1]\)"),
  ["B"],
  None)

q(7, "Application of Derivatives",
  p(r"The curve \(y(x) = ax^3 + bx^2 + cx + 5\) touches the \(x\)-axis at the point \(P(-2, 0)\) and cuts the \(y\)-axis at the point Q, where \(y'\) is equal to 3. Then the local maximum value of \(y(x)\) is :"),
  opts(r"\(\frac{27}{4}\)", r"\(\frac{29}{4}\)", r"\(\frac{37}{4}\)", r"\(\frac{9}{2}\)"),
  ["A"],
  None)

at(5)

q(8, "Application of Integrals",
  p(r"The area of the region given by \(A = \{(x, y) : x^2 \le y \le \min\{x + 2,\ 4 - 3x\}\}\) is :"),
  opts(r"\(\frac{31}{8}\)", r"\(\frac{17}{6}\)", r"\(\frac{19}{6}\)", "27"),
  ["B"],
  p(img(8, 5, (330, 510, 700, 770), "Parabola y = x squared with the lines y = x + 2 and y = 4 - 3x; they meet the parabola at A(-1, 1) and C(1, 1) and meet each other at B(1/2, 5/2); the region between the parabola and the two lines is shaded"),
    "Required area is the area of shaded region",
    r"So area \(= \int_{-1}^{1/2}(x + 2 - x^2)\,dx + \int_{1/2}^{1}(4 - 3x - x^2)\,dx\)",
    r"\(= \left[\frac{x^2}{2} + 2x - \frac{x^3}{3}\right]_{-1}^{1/2} + \left[4x - \frac{3x^2}{2} - \frac{x^3}{3}\right]_{1/2}^{1} = \frac{17}{6}\) square unit"))

q(9, "Integrals",
  p(r"For any real number \(x\), let \([x]\) denote the largest integer less than or equal to \(x\). Let \(f\) be a real valued function defined on the interval \([-10, 10]\) by \(f(x) = \begin{cases} x - [x], & \text{if } [x] \text{ is odd} \\ 1 + [x] - x, & \text{if } [x] \text{ is even} \end{cases}\). Then the value of \(\frac{\pi^2}{10}\int_{-10}^{10} f(x)\cos\pi x\,dx\) is :"),
  opts("4", "2", "1", "0"),
  ["A"],
  p(r"\(f(x) = \begin{cases} \{x\}, & 2n - 1 \le x \lt 2n \\ 1 - \{x\}, & 2n \le x \lt 2n + 1 \end{cases}\)",
    "Clearly f(x) is a periodic function with period = 2",
    "Hence f(x) . cos πx is also periodic with period = 2",
    r"\(\frac{\pi^2}{10}\int_{-10}^{10} f(x)\cos(\pi x)\,dx = \pi^2\int_0^2 f(x)\cos(\pi x)\,dx = \pi^2\int_0^1((1 - \{x\}) + \{-x\})\cos(\pi x)\,dx\)",
    r"\(= 2\pi^2\int_0^1(-x\cos\pi x)\,dx = -2\pi^2\left[\frac{x\sin\pi x}{\pi} + \frac{\cos\pi x}{\pi^2}\right]_0^1 = -2\pi^2\left(-\frac{2}{\pi^2}\right) = 4\)"))

at(6)

q(10, "Differential Equations",
  p(r"The slope of the tangent to a curve \(C : y = y(x)\) at any point \((x, y)\) on it is \(\frac{2e^{2x} - 6e^{-x} + 9}{2 + 9e^{-2x}}\). If C passes through the points \(\left(0, \frac{1}{2} + \frac{\pi}{2\sqrt{2}}\right)\) and \(\left(\alpha, \frac{1}{2}e^{2\alpha}\right)\), then \(e^{\alpha}\) is equal to :"),
  opts(r"\(\frac{3 + \sqrt{2}}{3 - \sqrt{2}}\)",
       r"\(\frac{3}{\sqrt{2}}\left(\frac{3 + \sqrt{2}}{3 - \sqrt{2}}\right)\)",
       r"\(\frac{1}{\sqrt{2}}\left(\frac{\sqrt{2} + 1}{\sqrt{2} - 1}\right)\)",
       r"\(\frac{\sqrt{2} + 1}{\sqrt{2} - 1}\)"),
  ["B"],
  None)

q(11, "Differential Equations",
  p(r"The general solution of the differential equation \((x - y^2)\,dx + y(5x + y^2)\,dy = 0\) is :"),
  opts(r"\((y^2 + x)^4 = C|(y^2 + 2x)^3|\)", r"\((y^2 + 2x)^4 = C|(y^2 + x)^3|\)",
       r"\(|(y^2 + x)^3| = C\,(2y^2 + x)^4\)", r"\(|(y^2 + 2x)^3| = C\,(2y^2 + x)^4\)"),
  ["A"],
  None)

at(7)

q(12, "Straight Lines",
  p(r"A line, with the slope greater than one, passes through the point A(4, 3) and intersects the line \(x - y - 2 = 0\) at the point B. If the length of the line segment AB is \(\frac{\sqrt{29}}{3}\), then B also lies on the line :"),
  opts(r"\(2x + y = 9\)", r"\(3x - 2y = 7\)", r"\(x + 2y = 6\)", r"\(2x - 3y = 3\)"),
  ["C"],
  None)

q(13, "Application of Integrals",
  p(r"Let the locus of the centre \((\alpha, \beta)\), \(\beta \gt 0\), of the circle which touches the circle \(x^2 + (y - 1)^2 = 1\) externally and also touches the \(x\)-axis be L. Then the area bounded by L and the line \(y = 4\) is :"),
  opts(r"\(\frac{32\sqrt{2}}{3}\)", r"\(\frac{40\sqrt{2}}{3}\)", r"\(\frac{64}{3}\)", r"\(\frac{32}{3}\)"),
  ["C"],
  p(r"From the condition, \(C_1C_2 = r_1 + r_2\)",
    img(13, 7, (300, 1030, 580, 1215), "Circle C1 with centre (0,1) touching the x-axis, and a smaller dashed circle C2 with centre (alpha, beta) touching the x-axis and touching C1 externally, with the line C1C2 drawn"),
    r"\((\beta + 1)^2 = \alpha^2 + (\beta - 1)^2\)",
    r"\(\Rightarrow x^2 = 4y\)",
    img(13, 8, (410, 125, 720, 345), "Parabola x squared = 4y below the line y = 4; the line meets the parabola at D and C, with A and B at x = -4 and x = 4 on the x-axis; the region between the parabola and the line y = 4 is shaded"),
    r"Shaded area is \(\frac{2}{3}\) of corresponding rectangle",
    r"\(= \frac{2}{3} \times 8 \times 4 = \frac{64}{3} = 11.33\)"))

at(8)

q(14, "Three Dimensional Geometry",
  p(r"Let P be the plane containing the straight line \(\frac{x - 3}{9} = \frac{y + 4}{-1} = \frac{z - 7}{-5}\) and perpendicular to the plane containing the straight lines \(\frac{x}{2} = \frac{y}{3} = \frac{z}{5}\) and \(\frac{x}{3} = \frac{y}{7} = \frac{z}{8}\). If d is the distance of P from the point \((2, -5, 11)\), then \(d^2\) is equal to :"),
  opts(r"\(\frac{147}{2}\)", "96", r"\(\frac{32}{3}\)", "54"),
  ["C"],
  p(r"Normal to the plane of \(\frac{x}{2} = \frac{y}{3} = \frac{z}{5}\) and \(\frac{x}{3} = \frac{y}{7} = \frac{z}{8}\): \((2, 3, 5) \times (3, 7, 8) = (-11, -1, 5)\)",
    r"P contains the direction \((9, -1, -5)\) and, being perpendicular to that plane, the direction \((-11, -1, 5)\).",
    r"Normal of P: \((9, -1, -5) \times (-11, -1, 5) = (-10, 10, -20) \parallel (1, -1, 2)\)",
    r"P through \((3, -4, 7)\): \(x - y + 2z = 21\)",
    r"\(d = \frac{|2 + 5 + 22 - 21|}{\sqrt{6}} = \frac{8}{\sqrt{6}}\), so \(d^2 = \frac{64}{6} = \frac{32}{3}\)"),
  key="Verified on review (NTA key as quoted by Resonance: option 4; Resonance: option 3)",
  note="NTA's key is quoted as D (54) and Resonance's as C. Solving directly gives the plane x - y + 2z = 21 and d^2 = 64/6 = 32/3, option C; a solution has been written out (none was printed).")

at(9)

q(15, "Vector Algebra",
  p(r"Let ABC be a triangle such that \(\overrightarrow{BC} = \vec{a},\ \overrightarrow{CA} = \vec{b},\ \overrightarrow{AB} = \vec{c},\ |\vec{a}| = 6\sqrt{2},\ |\vec{b}| = 2\sqrt{3}\) and \(\vec{b}\cdot\vec{c} = 12\). Consider the statements :",
    r"(S1) : \(|(\vec{a}\times\vec{b}) + (\vec{c}\times\vec{b})| - |\vec{c}| = 6(2\sqrt{2} - 1)\)",
    r"(S2) : \(\angle ACB = \cos^{-1}\left(\sqrt{\frac{2}{3}}\right)\)",
    "Then"),
  opts("both (S1) and (S2) are true", "only (S1) is true", "only (S2) is true", "both (S1) and (S2) are false"),
  ["C"],
  p(r"\(\vec{a} + \vec{b} + \vec{c} = \vec{0}\)",
    r"\(|\vec{a}|^2 = |\vec{b} + \vec{c}|^2 \Rightarrow 72 = 12 + |\vec{c}|^2 + 24 \Rightarrow |\vec{c}| = 6\)",
    r"(S1): \((\vec{a} \times \vec{b}) + (\vec{c} \times \vec{b}) = (\vec{a} + \vec{c}) \times \vec{b} = -\vec{b} \times \vec{b} = \vec{0}\), so the left side is \(0 - 6 = -6 \neq 6(2\sqrt{2} - 1)\): false.",
    r"\(|\vec{c}|^2 = |\vec{a} + \vec{b}|^2 \Rightarrow 36 = 72 + 12 + 2\,\vec{a}\cdot\vec{b} \Rightarrow \vec{a}\cdot\vec{b} = -24\)",
    r"(S2): \(\cos C = \frac{\overrightarrow{CA}\cdot\overrightarrow{CB}}{|\vec{a}||\vec{b}|} = \frac{-\vec{a}\cdot\vec{b}}{6\sqrt{2} \cdot 2\sqrt{3}} = \frac{24}{12\sqrt{6}} = \sqrt{\frac{2}{3}}\): true."),
  key="Verified on review (NTA key as quoted by Resonance: option 4; Resonance: option 3)",
  note="NTA's key is quoted as D and Resonance's as C. Solving directly: |c| = 6, the vector in (S1) is (a + c) × b = -b × b = 0, so (S1) reads -6 = 6(2√2 - 1), false; and cos C = 24/(12√6) = √(2/3), so (S2) is true. Only (S2) holds: option C. A solution has been written out (none was printed).")

q(16, "Probability",
  p(r"If the sum and the product of mean and variance of a binomial distribution are 24 and 128 respectively, then the probability of one or two successes is :"),
  opts(r"\(\frac{33}{2^{32}}\)", r"\(\frac{33}{2^{29}}\)", r"\(\frac{33}{2^{28}}\)", r"\(\frac{33}{2^{27}}\)"),
  ["C"],
  p(r"\(np + npq = 24 \Rightarrow np = \frac{24}{1 + q} \Rightarrow \frac{1}{2} \times \frac{3}{2} = 24 \Rightarrow n = 32\)",
    r"\(n^2p^2 q = 128\)",
    r"\(\frac{24 \times 24}{(1 + q)^2} \times q = 2^7\)",
    r"\(\frac{9 \times 2^6}{(1 + q)} \times q = 2^7\)",
    r"\(9q = 2 + 2q^2 + 4q\)",
    r"\(2q^2 - 5q + 2 = 0\)",
    r"\(q = 2, \frac{1}{2}\)",
    r"\(p = \frac{1}{2} \Rightarrow n = 32\)",
    r"\(p(x = 1 \text{ or } x = 2) = p(x = 1) + p(x = 2)\)",
    r"\(= {}^{32}C_1\left(\frac{1}{2}\right)^{32} + {}^{32}C_2\left(\frac{1}{2}\right)^{32}\)",
    r"\(= \frac{32 + 16 \times 31}{2^{32}} = \frac{16 \times 33}{2^{32}} = \frac{33}{2^{28}}\)"),
  note="In the first line of the working the source prints the substitution as 1/2 x 3/2 = 24 (the n is missing there); kept as printed. The answer is unaffected.")

at(10)

q(17, "Probability",
  p(r"If the numbers appeared on the two throws of a fair six faced die are \(\alpha\) and \(\beta\), then the probability that \(x^2 + \alpha x + \beta \gt 0\), for all \(x \in \mathbf{R}\), is :"),
  opts(r"\(\frac{17}{36}\)", r"\(\frac{4}{9}\)", r"\(\frac{1}{2}\)", r"\(\frac{19}{36}\)"),
  ["A"],
  p("Total number of out comes = 36",
    "Now for favourable number of out comes",
    r"\(D \lt 0 \Rightarrow \alpha^2 - 4\beta \lt 0\)",
    r"\(\alpha^2 \lt 4\beta\)",
    r"if \(\alpha = 1 \Rightarrow \beta = 1,2,\ldots,6 \rightarrow 6\)",
    r"if \(\alpha = 2 \Rightarrow 4 \lt 4\beta \Rightarrow \beta = 2,\ldots,6 \rightarrow 5\)",
    r"if \(\alpha = 3 \Rightarrow 9 \lt 4\beta \Rightarrow \beta = 3,4,5,6 \rightarrow 4\)",
    r"if \(\alpha = 4 \Rightarrow 16 \lt 4\beta \Rightarrow \beta = 5,6 \rightarrow 2\)",
    r"if \(\alpha = 5 \Rightarrow 25 \lt 4\beta \Rightarrow \beta \rightarrow 1\)",
    r"if \(\alpha = 6 \Rightarrow 36 \lt 4\beta \Rightarrow \beta \in \phi\)"),
  note="In the printed working, the line for alpha = 5 says 1 but no value of beta from 1 to 6 satisfies 25 < 4 beta; the count is 6 + 5 + 4 + 2 = 17, which matches the answer. The working does not state the final sum. Kept as printed.")

q(18, "Trigonometric Functions",
  p(r"The number of solutions of \(|\cos x| = \sin x\), such that \(-4\pi \le x \le 4\pi\) is :"),
  opts("4", "6", "8", "12"),
  ["C"],
  p(img(18, 10, (380, 1160, 760, 1385), "Graphs of |cos x| and sin x for x from 0 to 2 pi, with the x-axis marked at pi/2, pi, 3pi/2 and 2 pi; they cross at two points between 0 and pi"),
    r"\(\because |\cos x|\) is periodic with period \(\pi\) and \(\sin x\) is periodic with \(2\pi\)",
    r"and as shown in figure \(|\cos x| = \sin x\) is having 2 solutions",
    r"\(\therefore\) Total number of solutions of the equation \(|\cos x| = \sin x\) in \([-4\pi, 4\pi]\) is equal to \(4 \times 2 = 8\)"))

at(11)

q(19, "Trigonometric Functions",
  p(r"A tower PQ stands on a horizontal ground with base Q on the ground. The point R divides the tower in two parts such that \(QR = 15\) m. If from a point A on the ground the angle of elevation of R is \(60^\circ\) and the part PR of the tower subtends an angle of \(15^\circ\) at A, then the height of the tower is :"),
  opts(r"\(5(2\sqrt{3} + 3)\) m", r"\(5(\sqrt{3} + 3)\) m", r"\(10(\sqrt{3} + 1)\) m", r"\(10(2\sqrt{3} + 1)\) m"),
  ["A"],
  p(img(19, 11, (240, 605, 420, 810), "Vertical tower PQ with R on it, QR = 15, and a point A on the ground; angle QAR is 60 degrees and angle PAR is 15 degrees"),
    r"in \(\triangle AQR\) \(\tan 60^\circ = \frac{15}{x} \Rightarrow x = \frac{15}{\sqrt{3}}\)",
    r"Now in \(\triangle PQR\), \(\tan 75^\circ = \frac{PQ}{x}\)",
    r"\(\Rightarrow PQ = \frac{15}{\sqrt{3}}(2 + \sqrt{3})\)",
    r"\(= 5\sqrt{3}(2 + \sqrt{3})\)"),
  note="The source writes the second triangle as PQR where triangle APQ is meant (tan 75 degrees is the angle at A for the whole tower PQ). Kept as printed; the answer is unaffected.")

q(20, "Sets",
  p(r"Which of the following statements is a tautology ?"),
  opts(r"\(((\sim p) \vee q) \Rightarrow p\)", r"\(p \Rightarrow ((\sim p) \vee q)\)",
       r"\(((\sim p) \vee q) \Rightarrow q\)", r"\(q \Rightarrow ((\sim p) \vee q)\)"),
  ["D"],
  p(r"\(p \rightarrow q = \sim p \vee q\)",
    r"A) \(p \rightarrow (\sim p \vee q) \equiv \sim p \vee (\sim p \vee q) = \sim p \vee q\)",
    r"B) \((\sim p \vee q) \rightarrow p \equiv \sim(\sim p \vee q) \vee p = (p \wedge \sim q) \vee p\)",
    r"C) \((\sim p \vee q) \rightarrow q = \sim(\sim p \vee \sim q) \vee q = (p \wedge \sim q) \vee q\)",
    r"\(= (p \vee q) \wedge (\sim q \vee q)\)",
    r"\(= (p \vee q) \wedge t = p \vee q\)",
    r"D) \(q \rightarrow ((\sim p) \vee q) = \sim q \vee (\sim p \vee q)\)",
    r"\(= \sim q \vee (q \vee \sim p)\)",
    r"\(= (\sim q \vee q) \vee \sim p\)",
    r"\(= t \vee \sim p\)",
    r"\(= t\)"),
  note="In the printed working for C, the negation is written as ~(~p v ~q) where ~(~p v q) is meant. Kept as printed; the answer is unaffected.")

at(12)

q(21, "Matrices",
  p(r"Let \(A = \begin{pmatrix} 2 & -1 & -1 \\ 1 & 0 & -1 \\ 1 & -1 & 0 \end{pmatrix}\) and \(B = A - I\). If \(\omega = \frac{\sqrt{3}i - 1}{2}\), then the number of elements in the set \(\{n \in \{1, 2, \ldots, 100\} : A^n + (\omega B)^n = A + B\}\) is equal to ________."),
  [],
  {"value": 17, "tolerance": 0},
  None)

q(22, "Permutations and Combinations",
  p(r"The letters of the word 'MANKIND' are written in all possible orders and arranged in serial order as in an English dictionary. Then the serial number of the word 'MANKIND' is ________."),
  [],
  {"value": 1492, "tolerance": 0},
  p("A, D, I, K, M, N",
    "(count of each: 1, 1, 1, 1, 1, 2)",
    r"A _ _ _ _ _ _ \(= \frac{6!}{2!} = 360\)",
    r"D _ _ _ _ _ _ \(= \frac{6!}{2!} = 360\)",
    r"I _ _ _ _ _ _ \(= \frac{6!}{2!} = 360\)",
    r"K _ _ _ _ _ _ \(= \frac{6!}{2!} = 360\)",
    r"M A D _ _ _ _ \(= \frac{4!}{2!} = 12\)",
    r"M A I _ _ _ _ \(= \frac{4!}{2!} = 12\)",
    r"M A K _ _ _ _ \(= \frac{4!}{2!} = 12\)",
    r"M A N D _ _ _ \(= 3! = 6\)",
    r"M A N I _ _ _ \(= 3! = 6\)",
    r"M A N K D _ _ \(= 2! = 2\)",
    r"M A N K I D N \(= 1\)",
    r"M A N K I N D \(= 1\)",
    r"\(\therefore\) Rank \(= 4 \times 360 + 3 \times 12 + 2 \times 6 + 2 + 1 + 1\)",
    r"\(= 1440 + 36 + 12 + 4\)",
    r"\(= 1440 + 52\)",
    r"\(= 1492\)"))

at(13)

q(23, "Binomial Theorem",
  p(r"If the maximum value of the term independent of \(t\) in the expansion of \(\left(t^2 x^{\frac{1}{5}} + \frac{(1 - x)^{\frac{1}{10}}}{t}\right)^{15}\), \(x \ge 0\), is K, then 8K is equal to ________."),
  [],
  {"value": 6006, "tolerance": 0},
  None)

q(24, "Complex Numbers and Quadratic Equations",
  p(r"Let a, b be two non-zero real numbers. If p and r are the roots of the equation \(x^2 - 8ax + 2a = 0\) and q and s are the roots of the equation \(x^2 + 12bx + 6b = 0\), such that \(\frac{1}{p}, \frac{1}{q}, \frac{1}{r}, \frac{1}{s}\) are in A.P., then \(a^{-1} - b^{-1}\) is equal to ________."),
  [],
  {"value": 38, "tolerance": 0},
  p(r"Let \(\frac{1}{p}, \frac{1}{q}, \frac{1}{r}, \frac{1}{s}\) be \(\alpha, \alpha + d, \alpha + 2d, \alpha + 3d\)",
    r"\(\frac{1}{p}, \frac{1}{r}\) are roots of \(2ax^2 - 8ax + 1 = 0\)",
    r"\(\frac{1}{q}, \frac{1}{s}\) are roots of \(6bx^2 + 12bx + 1 = 0\)",
    r"Now, \(2\alpha + 2d = 4 \Rightarrow \alpha + d = 2\) ---------------(1)",
    r"\(2\alpha + 4d = -2 \Rightarrow \alpha + 2d = -1\) -------------(2)",
    r"(2) \(-\) (1) \(\Rightarrow d = -3 \Rightarrow \alpha = +5\)",
    r"Now \(\alpha(\alpha + 2d) = \frac{1}{2a} \Rightarrow a^{-1} = 2\alpha(\alpha + 2d) = 10(5 - 6) = -10\)",
    r"\& \((\alpha + d)(\alpha + 3d) = \frac{1}{6b} \Rightarrow b^{-1} = 6(\alpha + d)(\alpha + 3d) = 6(2)(5 - 9) = -48\)",
    r"so \(a^{-1} - b^{-1} = -10 + 48 = 38\)"))

q(25, "Sequences and Series",
  p(r"Let \(a_1 = b_1 = 1\), \(a_n = a_{n-1} + 2\) and \(b_n = a_n + b_{n-1}\) for every natural number \(n \ge 2\). Then \(\sum_{n=1}^{15} a_n \cdot b_n\) is equal to ________."),
  [],
  {"value": 27560, "tolerance": 0},
  None)

at(14)

q(26, "Continuity and Differentiability",
  p(r"Let \(f(x) = \begin{cases} |4x^2 - 8x + 5|, & \text{if } 8x^2 - 6x + 1 \ge 0 \\ [4x^2 - 8x + 5], & \text{if } 8x^2 - 6x + 1 \lt 0, \end{cases}\) where \([\alpha]\) denotes the greatest integer less than or equal to \(\alpha\). Then the number of points in \(\mathbf{R}\) where \(f\) is not differentiable is ________."),
  [],
  {"value": 3, "tolerance": 0},
  None)

q(27, "Integrals",
  p(r"If \(\lim_{n \to \infty}\frac{(n + 1)^{k-1}}{n^{k+1}}[(nk + 1) + (nk + 2) + \ldots + (nk + n)] = 33 \cdot \lim_{n \to \infty}\frac{1}{n^{k+1}}\left[1^k + 2^k + 3^k + \ldots + n^k\right]\), then the integral value of k is equal to ________."),
  [],
  {"value": 5, "tolerance": 0},
  None)

q(28, "Conic Sections",
  p(r"Let the equation of two diameters of a circle \(x^2 + y^2 - 2x + 2fy + 1 = 0\) be \(2px - y = 1\) and \(2x + py = 4p\). Then the slope \(m \in (0, \infty)\) of the tangent to the hyperbola \(3x^2 - y^2 = 3\) passing through the centre of the circle is equal to ________."),
  [],
  {"value": 2, "tolerance": 0},
  None)

q(29, "Conic Sections",
  p(r"The sum of diameters of the circles that touch (i) the parabola \(75x^2 = 64(5y - 3)\) at the point \(\left(\frac{8}{5}, \frac{6}{5}\right)\) and (ii) the \(y\)-axis, is equal to ________."),
  [],
  {"value": 10, "tolerance": 0},
  None)

q(30, "Three Dimensional Geometry",
  p(r"The line of shortest distance between the lines \(\frac{x - 2}{0} = \frac{y - 1}{1} = \frac{z}{1}\) and \(\frac{x - 3}{2} = \frac{y - 5}{2} = \frac{z - 1}{1}\) makes an angle of \(\sin^{-1}\left(\sqrt{\frac{2}{27}}\right)\) with the plane P : \(ax - y - z = 0\), \((a \gt 0)\). If the image of the point \((1, 1, -5)\) in the plane P is \((\alpha, \beta, \gamma)\), then \(\alpha + \beta - \gamma\) is equal to ________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Direction of the line of shortest distance: \((0, 1, 1) \times (2, 2, 1) = (-1, 2, -2)\)",
    r"Angle \(\theta\) with the plane \(ax - y - z = 0\): \(\sin\theta = \frac{|-a - 2 + 2|}{3\sqrt{a^2 + 2}} = \frac{a}{3\sqrt{a^2 + 2}} = \sqrt{\frac{2}{27}}\)",
    r"\(\Rightarrow 27a^2 = 18(a^2 + 2) \Rightarrow a^2 = 4 \Rightarrow a = 2\)",
    r"Image of \((1, 1, -5)\) in \(2x - y - z = 0\): \(\frac{\alpha - 1}{2} = \frac{\beta - 1}{-1} = \frac{\gamma + 5}{-1} = \frac{-2(2 - 1 + 5)}{6} = -2\)",
    r"\((\alpha, \beta, \gamma) = (-3, 3, -3)\), so \(\alpha + \beta - \gamma = -3 + 3 + 3 = 3\)"),
  key="Verified on review (NTA key as quoted by Resonance: 3; Resonance: Bonus)",
  note="As printed (angle cos^-1 √(2/27) with the plane), sinθ = a/(3√(a^2 + 2)) would have to be 5/(3√3), which needs a^2/(a^2 + 2) = 25/3, impossible; hence Resonance's Bonus. The intended angle is sin^-1 √(2/27) (i.e. cos^-1 √(2/27) with the plane's normal), which gives a = 2 and the answer 3 as in NTA's key. The question text has been changed from cos^-1 to sin^-1 and a solution written out (none was printed).")

paper.save()
