"""27 Jul 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-27-s2-mat")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The paper prints its numerical-value (integer type) questions as 1-10; they are numbered 21-30 here so that they do not clash with Q1-Q10 of the multiple-choice section. This is printed number {n}."

at(2)

q(1, "Continuity and Differentiability",
  p(r"Let \(f : [0, \infty) \to [0, 3]\) be a function defined by \(f(x) = \begin{cases} \max\{\sin t : 0 \le t \le x\}, & 0 \le x \le \pi \\ 2 + \cos x, & x \gt \pi \end{cases}\)",
    r"then which of the following is true ?"),
  opts(r"f is differentiable everywhere in \((0, \infty)\)",
       r"f is continuous everywhere but not differentiable exactly at two points in \((0, \infty)\)",
       r"f is not continuous exactly at two points in \((0, \infty)\)",
       r"f is continuous everywhere but not differentiable exactly at one point in \((0, \infty)\)"),
  ["A"],
  p(img(1, 2, (170, 700, 460, 950), "Graph of f(x): it rises from the origin to height 1 at x = pi/2, stays constant at 1 up to x = pi, then rises again for x greater than pi. Dotted verticals mark pi/2 and pi on the x-axis."),
    r"Critical points \(\frac{\pi}{2}\) and \(\pi\)",
    r"At \(x = \frac{\pi}{2}\)",
    r"\(f(x)\) is continuous and differentiable at \(x = \frac{\pi}{2} \Rightarrow\) LHD = RHD = 0",
    r"at \(x = \pi\)",
    r"\(f(x)\) is again continuous and differentiable at \(x = \pi \Rightarrow\) LHD = RHD = 0",
    r"So function is continuous and differentiable everywhere in \((0, \infty)\)"))

q(2, "Straight Lines",
  p(r"Two sides of a parallelogram are along the lines \(4x + 5y = 0\) and \(7x + 2y = 0\). If the equation of one of the diagonals of the parallelogram is \(11x + 7y = 9\), then other diagonal passes through the point"),
  opts(r"\((2, 1)\)", r"\((1, 2)\)", r"\((1, 3)\)", r"\((2, 2)\)"),
  ["D"],
  p(r"AC : \(11x + 7y = 9\)",
    img(2, 3, (170, 255, 560, 460), "Parallelogram OABC with O(0, 0), A(5/3, -4/3), B(1, 1) and C(-2/3, 7/3); the diagonals AC and OB meet at M."),
    r"OA : \(4x + 5y = 0\)",
    r"OC : \(7x + 2y = 0\)",
    r"\(\Rightarrow A\left(\frac{5}{3}, \frac{-4}{3}\right)\) and \(C\left(\frac{-2}{3}, \frac{7}{3}\right) \Rightarrow M = \left(\frac{1}{2}, \frac{1}{2}\right)\)",
    r"equation of OB \(\Rightarrow y = x\)"))

at(3)

q(3, "Trigonometric Functions",
  p(r"Let \(\alpha = \max_{x \in R}\{8^{2\sin 3x} \cdot 4^{4\cos 3x}\}\) and \(\beta = \min_{x \in R}\{8^{2\sin 3x} \cdot 4^{4\cos 3x}\}\). If \(8x^2 + bx + c = 0\) is a quadratic equation whose roots are \(\alpha^{1/5}\) and \(\beta^{1/5}\), then the value of \(c - b\) is equal to :"),
  opts("42", "43", "47", "50"),
  ["A"],
  p(r"\(\alpha = \max(2^{6\sin 3x + 8\cos 3x}) = 2^{10}\)",
    r"\(\beta = \min(2^{6\sin 3x + 8\cos 3x}) = 2^{-10}\)",
    r"\(\alpha^{1/5} = 2^2\) and \(\beta^{1/5} = 2^{-2}\)",
    r"\(\Rightarrow 8x^2 + bx + c = 0\) has roots \(\alpha^{1/5}\), \(\beta^{1/5}\)",
    r"\(\Rightarrow \alpha^{1/5} + \beta^{1/5} = 4 + \frac{1}{4} = \frac{17}{4} = \frac{-b}{8}\)",
    r"\(b = -34\), \(\alpha^{1/5} \times \beta^{1/5} = 1 = \frac{c}{8} \Rightarrow c = 8\)",
    r"\(c - b = 42\)"))

q(4, "Statistics",
  p(r"Let the mean and variance of the frequency distribution",
    r"x : \(x_1 = 2\), \(x_2 = 6\), \(x_3 = 8\), \(x_4 = 9\)",
    r"f : 4, 4, \(\alpha\), \(\beta\)",
    r"be 6 and 6.8 respectively. If \(x_3\) is changed from 8 to 7, then the mean for the new data will be :"),
  opts("5", "4", r"\(\frac{16}{3}\)", r"\(\frac{17}{3}\)"),
  ["D"],
  p(r"Mean \((\mu) = 6 \Rightarrow 6 = \frac{8 + 24 + 8\alpha + 9\beta}{8 + \alpha + \beta} \Rightarrow 2\alpha + 3\beta = 16\) ..... (1)",
    r"Variance \((\sigma^2) = 6.8 \Rightarrow \frac{4(16) + 4(0) + 4(\alpha) + 9(\alpha)}{8 + \alpha + \beta} = 6.8\)",
    r"\(\Rightarrow 64 + 4\alpha + 9\beta = 54.4 + 6.8\alpha + 6.8\beta\)",
    r"\(\Rightarrow 2.8\alpha - 2.2\beta = 9.6 \Rightarrow 14\alpha - 11\beta = 48\) .... (2)",
    r"Solving (1) & (2), we get",
    r"\(\alpha = 5\) & \(\beta = 2\)",
    r"New mean \((\mu') = \frac{8 + 24 + 7\alpha + 9\beta}{8 + \alpha + \beta} = \frac{85}{15} = \frac{17}{3}\)"))

at(4)

q(5, "Sets",
  p(r"Which of the following is the negation of the statement \"for all \(M \gt 0\), there exists \(x \in S\) such that \(x \ge M\)\" ?"),
  opts(r"there exists \(M \gt 0\), such that \(x \lt M\) for all \(x \in S\)",
       r"there exists \(M \gt 0\), there exists \(x \in S\) such that \(x \lt M\)",
       r"there exists \(M \gt 0\), there exists \(x \in S\) such that \(x \ge M\)",
       r"there exists \(M \gt 0\), such that \(x \ge M\) for all \(x \in S\)"),
  ["A"],
  p(r"P : for all \(M \gt 0\), there exists \(x \in S\) such that \(x \ge M\).",
    r"\(\sim\)P : There exists \(M \gt 0\), for all \(x \in S\) such that \(x \lt M\).",
    "'for all' will be the negation for 'there exists'."))

q(6, "Complex Numbers and Quadratic Equations",
  p(r"Let C be the set of all complex numbers. Let",
    r"\(S_1 = \{z \in C : |z - 2| \le 1\}\) and",
    r"\(S_2 = \{z \in C : z(1 + i) + \bar{z}(1 - i) \ge 4\}\)",
    r"Then, the maximum value of \(\left|z - \frac{5}{2}\right|^2\) for \(z \in S_1 \cap S_2\) is equal to"),
  opts(r"\(\frac{3 + 2\sqrt{2}}{4}\)", r"\(\frac{3 + 2\sqrt{2}}{2}\)", r"\(\frac{5 + 2\sqrt{2}}{2}\)", r"\(\frac{5 + 2\sqrt{2}}{4}\)"),
  ["D"],
  p(r"\(S_1 : |z - 2| \le 1\)",
    r"\(S_2 : z(1 + i) + \bar{z}(1 - i) \ge 4\)",
    img(6, 5, (170, 365, 335, 490), "A circle centred at (2, 0) cut by the line y = x - 2; the part of the disc below the line is shaded. P, the lower-left intersection of the line and the circle, has coordinates (2 - 1/sqrt 2, -1/sqrt 2)."),
    r"\(z = x + iy\)",
    r"\((x + iy)(1 + i) + (x - iy)(1 - i) \ge 4\)",
    r"\(x + i(x + y) - y + x - i(x + y) - y \ge 4\)",
    r"\(2x - 2y \ge 4\)",
    r"\(\Rightarrow y \le x - 2\)",
    r"For P \((x - 2)^2 + (x - 2)^2 = 1\)",
    r"\(\Rightarrow x = 2 - \frac{1}{\sqrt{2}},\ 2 + \frac{1}{\sqrt{2}}\)",
    r"\(\therefore\) from diagram x-coordinate of \(P = 2 - \frac{1}{\sqrt{2}}\)",
    r"\(\therefore P = \left(2 - \frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}\right)\)",
    r"\(\therefore \left|z - \frac{5}{2}\right|^2_{\max} = \left|2 - \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}}i - \frac{5}{2}\right|^2\)",
    r"\(= \left|\left(\frac{-1}{2} - \frac{1}{\sqrt{2}}\right) - \frac{i}{\sqrt{2}}\right|^2 = \left(\frac{1}{2} + \frac{1}{\sqrt{2}}\right)^2 + \frac{1}{2} = \frac{5\sqrt{2} + 4}{4\sqrt{2}} = \frac{5 + 2\sqrt{2}}{4}\)"))

at(5)

q(7, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}\) and \(\vec{c}\) be three vectors such that \(\vec{a} = \vec{b} \times (\vec{b} \times \vec{c})\). If magnitudes of the vectors \(\vec{a}, \vec{b}\) and \(\vec{c}\) are \(\sqrt{2}, 1\) and 2 respectively and the angle between \(\vec{b}\) and \(\vec{c}\) is \(\theta\) \(\left(0 \lt \theta \lt \frac{\pi}{2}\right)\) then the value of \(1 + \tan\theta\) is equal to :"),
  opts("2", "1", r"\(\sqrt{3} + 1\)", r"\(\frac{\sqrt{3} + 1}{\sqrt{3}}\)"),
  ["A"],
  p(r"\(\vec{a} = \vec{b} \times (\vec{b} \times \vec{c})\)",
    r"\(\vec{a} = (\vec{b} \cdot \vec{c})\vec{b} - (\vec{b} \cdot \vec{b})\vec{c}\)",
    r"\(\vec{a} = (|\vec{b}||\vec{c}|\cos\theta)\vec{b} - |\vec{b}|^2\vec{c}\)",
    r"\(\vec{a} = (2\cos\theta)\vec{b} - \vec{c}\)",
    r"\(\vec{a} \cdot \vec{b} = 2\cos\theta - 2\cos\theta\)",
    r"\(\Rightarrow \vec{a} \cdot \vec{b} = 0\)",
    r"\(\vec{a} \cdot \vec{a} = 2\cos\theta(\vec{b} \cdot \vec{a}) - \vec{c} \cdot \vec{a}\)",
    r"\(\vec{c} \cdot \vec{a} = -2\)",
    r"\(\vec{a} \cdot \vec{c} = 2\cos\theta(\vec{b} \cdot \vec{c}) - 4\)",
    r"\(-2 + 4 = 2\cos\theta \times 2\cos\theta\)",
    r"\(\cos^2\theta = \frac{1}{2}\)",
    r"\(\cos\theta = \frac{1}{\sqrt{2}}\)",
    r"\(\theta = 45^\circ\)",
    r"So, \((1 + \tan\theta) = 2\)"))

at(6)

q(8, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \((x - x^3)\,dy = (y + yx^2 - 3x^4)\,dx\), \(x \gt 2\). If \(y(3) = 3\), then \(y(4)\) is equal to :"),
  opts("8", "16", "12", "4"),
  ["C"],
  p(r"\((x - x^3)\,dy = (y + yx^2 - 3x^4)\,dx,\ x \gt 2\)",
    r"\(x\,dy - y\,dx = x^2(x\,dy + y\,dx) - 3x^4\,dx\)",
    r"\(\Rightarrow \frac{x\,dy - y\,dx}{x^2} = x\,dy + y\,dx - 3x^2\,dx\)",
    "Integrating both sides",
    r"\(\Rightarrow \frac{y}{x} = xy - x^3 + c\)",
    r"Given \(y(3) = 3\)",
    r"\(\Rightarrow \frac{3}{3} = 9 - 27 + c\)",
    r"\(\Rightarrow c = 19\)",
    r"Now, \(\frac{y(4)}{4} = 4y(4) - 64 + 19\)",
    r"\(\Rightarrow \frac{15}{4}y(4) = 45\)",
    r"\(\Rightarrow y(4) = 12\)"),
  note="The second option is printed as (1) in the source (it is the second option, 16). The answer, option 3 (12), is not affected.")

at(7)

q(9, "Binomial Theorem",
  p(r"A possible value of 'x', for which the ninth term in the expansion of \(\left\{3^{\log_3\sqrt{25^{x-1} + 7}} + 3^{\left(-\frac{1}{8}\right)\log_3(5^{x-1} + 1)}\right\}^{10}\) in the increasing powers of \(3^{\left(-\frac{1}{8}\right)\log_3(5^{x-1} + 1)}\) is equal to 180, is :"),
  opts("1", "0", "-1", "2"),
  ["A"],
  p(r"\(T_{r+1} = T_9 = {}^{10}C_8\left\{(25^{x-1} + 7)^{\frac{1}{2}}\right\}^2\left\{(5^{x-1} + 1)^{\frac{-1}{8}}\right\}^8\)",
    r"Given \(T_9 = 180\)",
    r"\(\Rightarrow 180 = 45(25^{x-1} + 7)(5^{x-1} + 1)^{-1}\)",
    r"\(\Rightarrow 4 = \left(\frac{25^x}{25} + 7\right)\left(\frac{5^x}{5} + 1\right)^{-1} \Rightarrow x = 1\)"))

q(10, "Matrices",
  p(r"Let A and B be two \(3 \times 3\) real matrices such that \((A^2 - B^2)\) is invertible matrix. If \(A^5 = B^5\) and \(A^3B^2 = A^2B^3\), then the value of the determinant of the matrix \(A^3 + B^3\) is equal to :"),
  opts("0", "2", "1", "4"),
  ["A"],
  p(r"\((A^3 + B^3)(A^2 - B^2) = A^5 - B^5 - A^3B^2 + B^3A^2 = 0\)",
    r"Since \(|A^2 - B^2| \ne 0 \Rightarrow |A^3 + B^3| = 0\)"))

q(11, "Straight Lines",
  p(r"The point P(a, b) undergoes the following three transformation successively :",
    r"(a) reflection about the line \(y = x\)",
    "(b) translation through 2 units along the positive direction of x-axis",
    r"(c) rotation through angle \(\frac{\pi}{4}\) about the origin in the anti-clockwise direction",
    r"If the co-ordinates of the final position of the point P are \(\left(-\frac{1}{\sqrt{2}}, \frac{7}{\sqrt{2}}\right)\), then the value of \(2a + b\) is equal to :"),
  opts("7", "13", "9", "5"),
  ["C"],
  p(img(11, 8, (175, 410, 580, 720), "Coordinate axes with the line y = x. The point (a, b) is reflected to (b, a) and translated to (b + 2, a), which is rotated through 45 degrees anticlockwise to the final point (-1/sqrt 2, 7/sqrt 2) in the second quadrant."),
    "Using rotation theorem",
    r"\(\frac{-1}{\sqrt{2}} + \frac{7}{\sqrt{2}}i = \{(b + 2) + ai\}\left\{\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right\}\)",
    r"\(\frac{-1}{\sqrt{2}} + \frac{7}{\sqrt{2}}i = \left(\frac{b + 2}{\sqrt{2}} - \frac{a}{\sqrt{2}}\right) + i\left(\frac{b + 2}{\sqrt{2}} + \frac{a}{\sqrt{2}}\right)\)",
    r"\(b - a + 2 = -1\) ....... (i)",
    r"\(b + 2 + a = 7\) ...... (ii)",
    "Using equation (i) & (ii)",
    r"\(a = 4,\ b = 1\)",
    r"\(\Rightarrow 2a + b = 9\)"))

at(8)

q(12, "Limits and Derivatives",
  p(r"The value of \(\lim_{x \to 0}\left(\frac{x}{\sqrt[8]{1 - \sin x} - \sqrt[8]{1 + \sin x}}\right)\) is equal to :"),
  opts("-1", "4", "0", "-4"),
  ["D"],
  p("Rationalize denominator three times",
    r"\(\lim_{x \to 0}\frac{x\left\{(1 - \sin x)^{1/8} + (1 + \sin x)^{1/8}\right\}\left\{(1 - \sin x)^{1/4} + (1 + \sin x)^{1/4}\right\}\left\{(1 - \sin x)^{1/2} + (1 + \sin x)^{1/2}\right\}}{(1 - \sin x - 1 - \sin x)}\)",
    r"\(\lim_{x \to 0}\frac{8x}{-2\sin x} = -4\)"))

at(9)

q(13, "Conic Sections",
  p(r"Consider a circle C which touches the y-axis at (0, 6) and cuts off an intercept \(6\sqrt{5}\) on the x-axis. Then the radius of the circle C is equal to :"),
  opts("8", r"\(\sqrt{53}\)", "9", r"\(\sqrt{82}\)"),
  ["C"],
  p(img(13, 9, (185, 440, 480, 610), "A circle with centre C touching the y-axis at P(0, 6) and cutting the x-axis at A; CP is the radius r, and D is the foot of the perpendicular from C to the x-axis, so that AD is half the chord."),
    r"\(AD = 3\sqrt{5}\)",
    r"\(CA^2 = CD^2 + AD^2\)",
    r"\(= 36 + 45\)",
    r"\(CA^2 = 81\)",
    r"\(CA = 9\)",
    r"\(\Rightarrow r = 9\)"))

q(14, "Relations and Functions",
  p(r"Let \(f : R \to R\) be defined as",
    r"\(f(x + y) + f(x - y) = 2f(x)f(y)\), \(f\left(\frac{1}{2}\right) = -1\). Then the value of \(\sum_{k=1}^{20}\frac{1}{\sin(k)\sin(k + f(k))}\) is equal to :"),
  opts(r"\(\sec^2(21)\sin(20)\sin(2)\)", r"\(\sec^2(1)\sec(21)\cos(20)\)",
       r"\(\operatorname{cosec}^2(1)\operatorname{cosec}(21)\sin(20)\)", r"\(\operatorname{cosec}^2(21)\cos(20)\cos(2)\)"),
  ["C"],
  p(r"\(f : R \to R\)",
    r"\(f(x + y) + f(x - y) = 2f(x)f(y)\), \(f\left(\frac{1}{2}\right) = -1\)",
    r"Put \(y = 0 \Rightarrow 2f(x) = 2f(x)f(0)\)",
    r"\(\Rightarrow 2f(x)(f(0) - 1) = 0\)",
    r"\(\Rightarrow f(0) = 1\) or \(f(x) = 0\ \forall x\).",
    r"But \(f\left(\frac{1}{2}\right) = -1 \Rightarrow f(x) = 0\ \forall x\). Rejected.",
    r"Hence \(f(0) = 1\)",
    r"Now put \(x = 0\) in given \(eq^n\). we have",
    r"\(f(y) + f(-y) = 2f(0)f(y)\)",
    r"\(\Rightarrow f(y) + f(-y) = 2f(y)\)",
    r"\(\Rightarrow f(-y) = f(y) \Rightarrow f\) is even function",
    r"Put \(x = y \Rightarrow f(2x) + f(0) = 2f^2(x)\)",
    r"\(\Rightarrow f(2x) + 1 = 2f^2(x)\)",
    r"\(\Rightarrow f(1) + 1 = 2f^2\left(\frac{1}{2}\right) = 2\)",
    r"\(\Rightarrow f(1) = 1\) ............. (1)",
    r"Put \(y = 1\) is given function equation we have",
    r"\(f(x + 1) + f(x - 1) = 2f(x)\) ............. (2)",
    r"\(\Rightarrow f(x + 1), f(x), f(x - 1)\) are in AP \(\forall x\).",
    r"\(f(0) = 1\) & \(f(1) = 1\)",
    r"\(\Rightarrow f(2) = f(3) = \ldots\ldots = f(20) = 1\)",
    r"Hence \(\sum_{k=1}^{20}\frac{1}{\sin k\,\sin(k + f(k))}\)",
    r"\(= \sum_{k=1}^{20}\frac{1}{\sin k\,\sin(k + 1)}\)",
    r"\(= \sum_{k=1}^{20}\frac{1}{\sin 1}\frac{\sin((k + 1) - k)}{\sin k\,\sin(k + 1)}\)",
    r"\(= \operatorname{Cosec} 1\sum_{k=1}^{20}\{\cot k - \cot(k + 1)\}\)",
    r"\(= \operatorname{Cosec} 1\ \{(\cot 1 - \cot 2) + (\cot 2 - \cot 3) + (\cot 3 - \cot 4) + \ldots\ldots + (\cot 20 - \cot 21)\}\)",
    r"\(= \operatorname{Cosec} 1\ \{\cot 1 - \cot 21\}\)",
    r"\(= \operatorname{Cosec} 1 \cdot \frac{\sin(21 - 1)}{\sin 1 \cdot \sin 21}\)",
    r"\(= \operatorname{Cosec}^2 1 \cdot \sin 20\ \operatorname{Cosec} 21\)"))

at(10)

q(15, "Application of Integrals",
  p(r"The area of the region bounded by \(y - x = 2\) and \(x^2 = y\) is equal to :"),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{4}{3}\)", r"\(\frac{9}{2}\)", r"\(\frac{16}{3}\)"),
  ["C"],
  p(img(15, 11, (185, 130, 515, 465), "The parabola y = x^2 and the line y = x + 2 drawn together; they meet at (-1, 1) and (2, 4), with the line crossing the y-axis at (0, 2). The region between them is the required area."),
    r"\(x^2 - x - 2 = 0\)",
    r"\((x - 2)(x + 1) = 0\)",
    r"Required area \(= \frac{1}{2}(3)(5) - \int_{-1}^{2}x^2\,dx\)",
    r"\(= \frac{15}{2} - \frac{1}{3}(8 + 1)\)",
    r"\(= \frac{15}{2} - 3 = \frac{9}{2}\) sq. unit"))

at(11)

q(16, "Probability",
  p(r"A student appeared in an examination consisting of 8 true-false type question. The student guesses the answer with equal probability. The smallest value of n, so that the probability of guessing at least 'n' correct answers is less than \(\frac{1}{2}\), is :"),
  opts("6", "3", "4", "5"),
  ["D"],
  p(r"If guessing the correct answer is called success then probability of success is \(p = \frac{1}{2}\)",
    r"and \(q = \frac{1}{2}\) (failure)",
    r"Now probability of at least n success \(\lt \frac{1}{2}\)",
    r"\(\sum_{r=n}^{8}{}^8C_r\left(\frac{1}{2}\right)^r\left(\frac{1}{2}\right)^{r-8} \lt \frac{1}{2}\)",
    r"\(\Rightarrow {}^8C_n + {}^8C_{n+1} + \ldots\ldots + {}^8C_8 \lt 2^7\)",
    r"\(\Rightarrow {}^8C_5 + {}^8C_6 + {}^8C_7 + {}^8C_8 \lt 2^7\)",
    "Hence least value of n = 5."))

at(12)

q(17, "Three Dimensional Geometry",
  p(r"For real numbers \(\alpha\) and \(\beta \ne 0\), if the point of intersection of the straight lines \(\frac{x - \alpha}{1} = \frac{y - 1}{2} = \frac{z - 1}{3}\) and \(\frac{x - 4}{\beta} = \frac{y - 6}{3} = \frac{z - 7}{3}\) lies on the plane \(x + 2y - z = 8\), then \(\alpha - \beta\) is equal to :"),
  opts("5", "3", "7", "9"),
  ["C"],
  p(r"Let \(L_1 : \frac{x - \alpha}{1} = \frac{y - 1}{2} = \frac{z - 1}{3}\)",
    r"and \(L_2 : \frac{x - 4}{\beta} = \frac{y - 6}{3} = \frac{z - 7}{3}\)",
    r"any point on line \(L_1 \equiv (r_1 + \alpha,\ 2r_1 + 1,\ 3r_1 + 1)\)",
    r"and on line \(L_2 \equiv (\beta r_2 + 4,\ 3r_2 + 6,\ 3r_2 + 7)\)",
    r"for intersection point \(r_1 + \alpha = \beta r_2 + 4\) ...... (1)",
    r"\(2r_1 + 1 = 3r_2 + 6\) .......(2)",
    r"\(3r_1 + 1 = 3r_2 + 7\) ...... (3)",
    r"Solving (2) & (3), we get \(r_1 = 1,\ r_2 = -1\)",
    r"From (1) \(1 + \alpha = -\beta + 4 \Rightarrow \alpha + \beta = 3\)",
    r"Intersection point is \((1 + \alpha, 3, 4)\) which lies on the plane \(x + 2y - z = 8\)",
    r"\(\Rightarrow 1 + \alpha + 6 - 4 = 8\)",
    r"\(\Rightarrow \alpha = 5\) and \(\beta = -2\)",
    r"\(\Rightarrow (\alpha - \beta) = 7\)"))

q(18, "Sequences and Series",
  p(r"If \(\tan\left(\frac{\pi}{9}\right), x, \tan\left(\frac{7\pi}{18}\right)\) are in arithmetic progression and \(\tan\left(\frac{\pi}{9}\right), y, \tan\left(\frac{5\pi}{18}\right)\) are also in arithmetic progression, then \(|x - 2y|\) is equal to :"),
  opts("1", "3", "0", "4"),
  ["C"],
  p(r"\(\left|\frac{1}{2}\left(\tan\frac{\pi}{9} + \tan\frac{7\pi}{18}\right) - \tan\frac{\pi}{9} - \tan\frac{5\pi}{18}\right|\)",
    r"\(\because 2x = \tan\frac{\pi}{9} + \tan\frac{7\pi}{18}\) and \(2y = \tan\frac{\pi}{9} + \tan\frac{5\pi}{18}\)",
    r"\(\left|\frac{1}{2}\left(\cot\frac{\pi}{9} - \tan\frac{\pi}{9}\right) - \tan\frac{5\pi}{18}\right|\)",
    r"\(\left|\frac{1}{2} \times 2\cot\frac{2\pi}{9} - \tan\frac{5\pi}{18}\right|\)",
    r"\(|\cot 40^\circ - \tan 50^\circ| = 0\)"))

at(13)

q(19, "Application of Derivatives",
  p(r"Let \(f : (a, b) \to R\) be twice differentiable function such that \(f(x) = \int_a^x g(t)\,dt\) for a differentiable function \(g(x)\).",
    r"If \(f(x) = 0\) has exactly five distinct roots in \((a, b)\) then \(g(x)g'(x) = 0\) has at least :"),
  opts(r"seven roots in \((a, b)\)", r"five roots in \((a, b)\)", r"three roots in \((a, b)\)", r"twelve roots in \((a, b)\)"),
  ["A"],
  p(r"\(f'(x) = g(x)\)",
    r"\(g'(x) = f''(x)\)",
    r"\(f(x) = \int_a^x g(t)\,dt\)",
    r"\(g(x) = f'(x)\)",
    r"\(g'(x) = f''(x)\)",
    r"\(g(x) \cdot g'(x) = f'(x)f''(x)\)",
    r"Graph of \(f(x)\) can be drawn as",
    img(19, 13, (170, 917, 405, 980), "A wavy curve crossing the x-axis five times, used to show a function f(x) with five roots."),
    r"If \(f(x) = 0\) has atleast 5 real roots",
    r"\(f'(x) = 0\) has atleast 4 real root",
    r"\(f''(x) = 0\) has atleast 3 real root",
    r"\(f'(x)f''(x) = 0\) has atleast 7 real root",
    r"\(g(x)g'(x) = 0\) has atleast 7 real root"))

q(20, "Relations and Functions",
  p(r"Let N be the set of natural numbers and a relation R and N be defined by",
    r"\(R = \{(x, y) \in N \times N : x^3 - 3x^2y - xy^2 + 3y^3 = 0\}\). Then the relation R is :"),
  opts("reflexive and symmetric, but not transitive", "an equivalence relation",
       "reflexive but neither symmetric nor transitive", "symmetric but neither reflexive nor transitive"),
  ["C"],
  p(r"\(x^3 - 3x^2y - xy^2 + 3y^3 = 0\)",
    r"\(x^2(x - 3y) - y^2(x - 3y) = 0\)",
    r"\((x^2 - y^2)(x - 3y) = 0\)",
    r"\((x - y)(x + y)(x - 3y) = 0\)",
    r"\(\Rightarrow x = y,\ x = -y\) or \(x = 3y\)",
    "Reflexive Relation :",
    r"Let \(x\,R\,x \Rightarrow x^3 - 3x^3 - x^3 + 3x^3 = 0\)",
    "Hence R is reflexive.",
    "Symmetric :",
    r"Now Let \(3y\,R\,y\) then \((3y)^3 - 3(3y)^2(y) - (3y)(y^2) + 3y^3 = 0\)",
    r"But y is not relating to 3y as \(y^3 - 3y^2(3y) - y(3y)^2 + 3(3y)^3 = 64y^3 \ne 0\)",
    "Transitive :",
    r"As \(9x\,R\,3x\) and \(3x\,R\,x\) but 9x is not relating x.",
    "Hence not transitive."))

at(14)

q(21, "Permutations and Combinations",
  p(r"Let n be a non-negative integer. Then the number of divisors of the form \"4n + 1\" of the number \((10)^{10} \cdot (11)^{11} \cdot (13)^{13}\) is equal to : ____________."),
  [],
  {"value": 924, "tolerance": 0},
  p(r"\(N = 2^{10} \cdot 5^{10} \cdot 11^{11} \cdot 13^{13}\).",
    "There should not any power of 2",
    r"All divisors \(5^{10}\) and \(13^{13}\) of form \((4\lambda + 1)\),",
    r"so divisors of \(5^{10} \times 13^{13} = 11 \times 14\)",
    r"Total number of divisors of \(11^{11}\) is of the form \((4\lambda + 1)\) can be obtained if and only if we take even power of 11",
    r"So number of divisors \(= 6\{0, 2, 4, 6, 8, 10\}\)",
    r"Total divisors of the form of \(4n + 1 = 11 \times 6 \times 14 = 924\)"),
  note=NUM_NOTE.format(n=1))

q(22, "Three Dimensional Geometry",
  p(r"The distance of the point P(3, 4, 4) from the point of intersection of the line joining the points Q(3, -4, -5) and R(2, -3, 1) and the plane \(2x + y + z = 7\), is equal to : ____________."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"Equation of the line joining the points Q(3, -4, -5) and R(2, -3, 1)",
    r"\(\Rightarrow \frac{x - 3}{-1} = \frac{y + 4}{1} = \frac{z + 5}{6}\)",
    r"Any point on line \((-r + 3,\ r - 4,\ 6r - 5)\) which lies on the plane",
    r"Now \(2(-r + 3) + r - 4 + 6r - 5 = 7 \Rightarrow r = 2\)",
    r"Intersection point S(1, -2, 7)",
    r"\(PS = \sqrt{4 + 36 + 9} = 7\)"),
  note=NUM_NOTE.format(n=2))

at(15)

q(23, "Complex Numbers and Quadratic Equations",
  p(r"The number of real roots of the equation \(e^{4x} - e^{3x} - 4e^{2x} - e^x + 1 = 0\) is equal to : ____________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(e^{4x} - e^{3x} - 4e^{2x} - e^x + 1 = 0\)",
    r"\(e^{2x} - e^x - 4 - \frac{1}{e^x} + \frac{1}{e^{2x}} = 0\)",
    r"\(\Rightarrow \left(e^x + \frac{1}{e^x}\right)^2 - 2 - \left(e^x + \frac{1}{e^x}\right) - 4 = 0\)",
    r"\(\Rightarrow \left(e^x + \frac{1}{e^x}\right)^2 - \left(e^x + \frac{1}{e^x}\right) - 6 = 0\)",
    r"Put \(e^x + \frac{1}{e^x} = t\)",
    r"\(\Rightarrow t^2 - t - 6 = 0\)",
    r"\(t = 3,\ t = -2\) (not possible)",
    r"\(\Rightarrow e^x + \frac{1}{e^x} = 3\)",
    r"\(e^{2x} - 3e^x + 1 = 0\)",
    r"Put \(e^x = p\)",
    r"\(\Rightarrow p^2 - 3p + 1 = 0\)",
    r"\(\Rightarrow\) number of solutions = 2"),
  note=NUM_NOTE.format(n=3))

q(24, "Matrices",
  p(r"If \(A = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}\) and \(M = A + A^2 + A^3 + \ldots\ldots + A^{20}\), then the sum of all the elements of the matrix M is equal to : ____________."),
  [],
  {"value": 2020, "tolerance": 0},
  p(r"\(A^2 = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{bmatrix}\)",
    r"\(A^3 = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 3 & 6 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{bmatrix}\)",
    r"\(T_n = 1 + 2 + \ldots\ldots + n = \frac{n(n + 1)}{2} = \frac{20 \times 21}{2} = 210\)",
    r"\(S_n = \frac{1}{2}\left(\frac{n(n + 1)(2n + 1)}{6} + \frac{n(n + 1)}{2}\right)\)",
    r"\(= \frac{n(n + 1)}{4}\left(\frac{2n + 1}{3} + 1\right)\)",
    r"\(= \frac{n(n + 1)(n + 2)}{6} = \frac{20 \times 21 \times 22}{6} = 1540\)",
    r"\(M = \begin{bmatrix} 1 + 1 + \ldots 20\text{ times} & 1 + 2 + 3 + \ldots.. + 20 & S_n \\ 0 & 1 + 1 + 1 + \ldots 20\text{ times} & 1 + 2 + 3 + \ldots. + 20 \\ 0 & 0 & 1 + 1 + 1 + \ldots 20\text{ times} \end{bmatrix}\)",
    r"\(M = \begin{bmatrix} 20 & 210 & 1540 \\ 0 & 20 & 210 \\ 0 & 0 & 20 \end{bmatrix}\)",
    r"Sum of elements of \(M = 3(20) + 420 + 1540 = 2020\)"),
  note=NUM_NOTE.format(n=4))

at(16)

q(25, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the different equation \(dy = e^{\alpha x + y}dx\); \(\alpha \in N\).",
    r"If \(y(\log_e 2) = \log_e 2\) and \(y(0) = \log_e\left(\frac{1}{2}\right)\), then the value of \(\alpha\) is equal to : ____________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(dy = e^{\alpha x + y}dx\)",
    r"\(\Rightarrow e^{-y}dy = e^{\alpha x}dx\)",
    r"\(\Rightarrow -e^{-y} = \frac{e^{\alpha x}}{\alpha} + c\)",
    r"Now \(y(\ell n 2) = \ell n 2\) and \(y(0) = -\ell n 2\)",
    r"\(\Rightarrow -e^{-\ell n 2} = \frac{e^{\alpha \ell n 2}}{\alpha} + c \Rightarrow \frac{2^\alpha}{\alpha} + c = -\frac{1}{2}\) ...... (i)",
    r"And \(-e^{\ell n 2} = \frac{1}{\alpha} + c \Rightarrow \frac{1}{\alpha} + c = -2\) ......(ii)",
    r"Solving (i) and (ii) \(\frac{2^\alpha - 1}{\alpha} = \frac{3}{2} \Rightarrow \alpha = 2\)"),
  note=NUM_NOTE.format(n=5))

at(17)

q(26, "Complex Numbers and Quadratic Equations",
  p(r"If the real part of the complex number \(z = \frac{3 + 2i\cos\theta}{1 - 3i\cos\theta}\), \(\theta \in \left(0, \frac{\pi}{2}\right)\) is zero, then the value of \(\sin^2 3\theta + \cos^2\theta\) is equal to : ____________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(z = \left(\frac{3 + 2i\cos\theta}{1 - 3i\cos\theta}\right) = \left(\frac{3 + 2i\cos\theta}{1 - 3i\cos\theta}\right)\left(\frac{1 + 3i\cos\theta}{1 + 3i\cos\theta}\right)\)",
    r"\(z = \frac{3 - 6\cos^2\theta + 11i\cos\theta}{1 + 9\cos^2\theta}\)",
    r"Given \(\text{Re}(z) = 0 \Rightarrow \frac{3 - 6\cos^2\theta}{1 + 9\cos^2\theta} = 0 \Rightarrow \cos^2\theta = \frac{1}{2} \Rightarrow \theta = \frac{\pi}{4}\)",
    r"\(\sin^2 3\theta + \cos^2\theta = \frac{1}{2} + \frac{1}{2} = 1\)"),
  note=NUM_NOTE.format(n=6))

q(27, "Sets",
  p(r"Let \(A = \{n \in N \mid n^2 \le n + 10{,}000\}\), \(B = \{3k + 1 \mid k \in N\}\) and \(C = \{2k \mid k \in N\}\), then the sum of all the elements of the set \(A \cap (B - C)\) is equal to : ____________."),
  [],
  {"value": 832, "tolerance": 0},
  p(r"\(A = \{n \in N \mid n^2 \le n + 10{,}000\}\)",
    r"\(n^2 - n \le 10{,}000\)",
    r"\(\Rightarrow n \le 100\) and \(n \in N\)",
    r"\(\Rightarrow A = \{1, 2, 3, \ldots\ldots, 100\}\)",
    r"Now \(B = \{3k + 1 \mid k \in N\}\)",
    r"\(= \{4, 7, 10, 13, \ldots\ldots\}\)",
    r"and \(C = \{2k \mid k \in N\}\)",
    r"\(\{2, 4, 6, 8, 10, \ldots\ldots\ldots\}\)",
    r"\(\Rightarrow B - C = \{7, 13, 19, 25, \ldots\ldots\} = 6k + 1\) form",
    r"\(\Rightarrow A \cap (B - C) = \{7, 13, 19, 25, \ldots\ldots\ldots, 97\}\)",
    r"Sum of the elements of \(A \cap (B - C)\)",
    r"\(= 7 + 13 + 19 + 25 + \ldots\ldots + 97\)",
    r"\(= \frac{16}{2}[7 + 97]\)",
    r"\(= 8 \times 104\)",
    r"\(= 832\)"),
  note=NUM_NOTE.format(n=7))

at(18)

q(28, "Integrals",
  p(r"If \(\int_0^\pi (\sin^3 x)e^{-\sin^2 x}dx = \alpha - \frac{\beta}{e}\int_0^1 \sqrt{t}\,e^t\,dt\), then \(\alpha + \beta\) is equal to : ____________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(I = \int_0^\pi (1 - \cos^2 x)\sin x\,e^{-(1 - \cos^2 x)}dx\)",
    r"If \(f(x) = f(2a - x)\), then \(\int_0^{2a} f(x)dx = 2\int_0^a f(x)dx\)",
    r"\(I = 2\int_0^{\pi/2}(1 - \cos^2 x)\sin x\,e^{-(1 - \cos^2 x)}dx\)",
    r"Let \(\cos^2 x = t \Rightarrow -2\cos x\sin x\,dx = dt\)",
    r"\(I = 2\int_1^0 (1 - t)\sin x\,e^{-(1 - t)}dx\)",
    r"\(I = -2\int_0^1 (1 - t)e^{(t - 1)}\frac{dt}{-2\cos x}\)",
    r"\(I = \frac{1}{e}\int_0^1 (1 - t)e^t\frac{dt}{\sqrt{t}}\)",
    r"\(I = \frac{1}{e}\left\{\int_0^1 \frac{1}{\sqrt{t}}e^t dt - \int_0^1 \sqrt{t}\,e^t dt\right\}\)",
    r"\(I = \frac{1}{e}\left\{\left(2\sqrt{t}\,e^t\right)_0^1 - 2\int_0^1 \sqrt{t}\,e^t dt - \int_0^1 \sqrt{t}\,e^t dt\right\}\)",
    r"\(= \frac{1}{e}\left\{2e - 3\int_0^1 \sqrt{t}\,e^t dt\right\}\)",
    r"\(= 2 - \frac{3}{e}\int_0^1 \sqrt{t}\,e^t dt\)",
    r"\(\Rightarrow \alpha = 2,\ \beta = 3\)",
    r"\(\Rightarrow \alpha + \beta = 5\)"),
  note=NUM_NOTE.format(n=8))

q(29, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} - \alpha\hat{j} + \beta\hat{k}\), \(\vec{b} = 3\hat{i} + \beta\hat{j} - \alpha\hat{k}\) and \(\vec{c} = -\alpha\hat{i} - 2\hat{j} + \hat{k}\), where \(\alpha\) and \(\beta\) are integers. If \(\vec{a} \cdot \vec{b} = -1\) and \(\vec{b} \cdot \vec{c} = 10\), then \((\vec{a} \times \vec{b}) \cdot \vec{c}\) is equal to : ____________."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(\vec{a} = \hat{i} - \alpha\hat{j} + \beta\hat{k}\)",
    r"\(\vec{b} = 3\hat{i} + \beta\hat{j} - \alpha\hat{k}\)",
    r"\(\vec{c} = -\alpha\hat{i} - 2\hat{j} + \hat{k}\)",
    r"Given \(\vec{a} \cdot \vec{b} = -1 \Rightarrow 3 - \alpha\beta - \alpha\beta = -1\)",
    r"\(\Rightarrow 2\alpha\beta = 4 \Rightarrow \alpha\beta = 2\) ... (1)",
    r"\(\vec{b} \cdot \vec{c} = 10 \Rightarrow -3\alpha - 2\beta - \alpha = 10 \Rightarrow 2\alpha + \beta = -5\) ...(2)",
    r"Solving (1) & (2), we get",
    r"\(\alpha = -2,\ \beta = -1\)",
    r"Now, \((\vec{a} \times \vec{b}) \cdot \vec{c} = \begin{vmatrix} 1 & 2 & -1 \\ 3 & -1 & 2 \\ 2 & -2 & 1 \end{vmatrix} = 1[-1 + 4] - 2[3 - 4] - 1[-6 + 2] = 3 + 2 + 4 = 9\)"),
  note=NUM_NOTE.format(n=9))

at(19)

q(30, "Conic Sections",
  p(r"Let E be an ellipse whose axes are parallel to the co-ordinates axes, having its centre at (3, -4) one focus at (4, -4) and one vertex at (5, -4). If \(mx - y = 4\), \(m \gt 0\) is a tangent to the ellipse E, then the value of \(5m^2\) is equal to : ____________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Equation of the ellipse is \(\frac{(x - 3)^2}{a^2} + \frac{(y + 4)^2}{b^2} = 1\)",
    r"\(\frac{4}{a^2} = 1 \Rightarrow a^2 = 4\)",
    r"\(a - ae = 1\)",
    r"\(2 - 2e = 1 \Rightarrow e = \frac{1}{2}\)",
    r"\(b^2 = a^2 - a^2e^2 = 4 - 4\left(\frac{1}{4}\right) = 3\)",
    r"\(\Rightarrow \frac{(x - 3)^2}{4} + \frac{(y + 4)^2}{3} = 1\)",
    r"Tangent \(\to y + 4 = m(x - 3) \pm \sqrt{4m^2 + 3}\)",
    r"Given tangent is \(y = mx - 4\)",
    r"\(3m = \pm\sqrt{4m^2 + 3} \Rightarrow 9m^2 = 4m^2 + 3\)",
    r"\(5m^2 = 3\)"),
  note=NUM_NOTE.format(n=10))

paper.save()
