"""25 Jun 2022 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-25-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Sets",
  p(r"Let \(A = \{x \in \mathbb{R} : |x + 1| \lt 2\}\) and \(B = \{x \in \mathbb{R} : |x - 1| \ge 2\}\). Then which one the following statements is <b>NOT</b> true?"),
  opts(r"\(A - B = (-1, 1)\)", r"\(B - A = \mathbb{R} - (-3, 1)\)", r"\(A \cap B = (-3, -1]\)", r"\(A \cup B = \mathbb{R} - [1, 3)\)"),
  ["B"],
  p(r"\(|x + 1| \lt 2 \Rightarrow -2 \lt x + 1 \lt 2 \Rightarrow x \in (-3, 1) = A\)",
    r"\(|x - 1| \ge 2 \Rightarrow x - 1 \le -2 \cup x - 1 \ge 2\)",
    r"\(\Rightarrow x \le -1 \cup x \ge 3 \Rightarrow x \in (-\infty, -1] \cup [3, \infty)\)",
    r"\(A = (-3, 1)\), \(B = (-\infty, -1] \cup [3, \infty)\)",
    r"\(A' = (-\infty, -3] \cup [1, \infty)\), \(B' = (-1, 3)\)",
    r"\(A - B = A \cap B' = (-1, 1)\)",
    r"\(B - A = A' \cap B = (-\infty, -3] \cup [3, \infty)\)",
    r"\(A \cup B = (-\infty, 1) \cup [3, \infty)\)",
    r"\(A \cap B = (-3, -1]\)"))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"Let \(a, b \in \mathbb{R}\) be such that the equation \(ax^2 - 2bx + 15 = 0\) has a repeated root \(\alpha\). If \(\alpha\) and \(\beta\) are the roots of the equation \(x^2 - 2bx + 21 = 0\), then \(\alpha^2 + \beta^2\) is equal to:"),
  opts("37", "58", "68", "92"),
  ["B"],
  p(r"Equation \(ax^2 - 2bx + 15 = 0\) has roots \(\alpha, \alpha\)",
    r"Sum of roots: \(\alpha + \alpha = \frac{2b}{a} \Rightarrow \alpha = b/a\)",
    r"Product of roots: \(\alpha \cdot \alpha = \frac{15}{a} \Rightarrow a = \frac{15}{\alpha^2}\)",
    r"Since roots are repeated \(\Rightarrow D = 0\)",
    r"\(\Rightarrow 4b^2 - 4a \cdot 15 = 0 \Rightarrow b^2 = 15a = \frac{15^2}{\alpha^2} \Rightarrow b = \pm\frac{15}{\alpha}\)",
    r"Equation \(x^2 - 2bx + 21 = 0\) has roots \(\alpha, \beta\)",
    r"Sum of roots: \(\alpha + \beta = 2b\)",
    r"Product of roots: \(\alpha\beta = 21\)",
    r"\(\alpha + \frac{21}{\alpha} = 2\left(\frac{15}{\alpha}\right) \Rightarrow \alpha^2 = 9 \Rightarrow \alpha = \pm 3\)",
    r"\(\Rightarrow \beta = \pm 7\)",
    r"The value of \(\alpha^2 + \beta^2 = 9 + 49 = 58\)"))

at(3)

q(3, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_1\) and \(z_2\) be two complex numbers such that \(\overline{z_1} = i\overline{z_2}\) and \(\arg\left(\frac{z_1}{\overline{z_2}}\right) = \pi\). Then"),
  opts(r"\(\arg z_2 = \frac{\pi}{4}\)", r"\(\arg z_2 = -\frac{3\pi}{4}\)", r"\(\arg z_1 = \frac{\pi}{4}\)", r"\(\arg z_1 = -\frac{3\pi}{4}\)"),
  ["C"],
  p(r"\(\arg\left(\frac{z_1}{\overline{z_2}}\right) = \pi \Rightarrow \arg z_1 - \arg \overline{z_2} = \pi\)",
    r"\(\Rightarrow \arg z_1 + \arg z_2 = \pi\) .......(1)",
    r"\(\because\ \overline{z_1} = i\overline{z_2} \Rightarrow z_1 = -iz_2\)",
    r"\(\Rightarrow \arg z_1 = \arg(-iz_2)\)",
    r"\(\Rightarrow \arg z_1 = \arg(-i) + \arg z_2\)",
    r"\(\Rightarrow \arg z_1 - \arg z_2 = -\frac{\pi}{2}\) .......(2)",
    r"from (1) and (2): \(\arg z_1 = \frac{\pi}{4}\) and \(\arg z_2 = \frac{3\pi}{4}\)"))

q(4, "Determinants",
  p(r"The system of equations",
    r"\(\begin{aligned}-kx + 3y - 14z &= 25\\ -15x + 4y - kz &= 3\\ -4x + y + 3z &= 4\end{aligned}\)",
    r"is consistent for all \(k\) in the set"),
  opts(r"\(\mathbb{R}\)", r"\(\mathbb{R} - \{-11, 13\}\)", r"\(\mathbb{R} - \{13\}\)", r"\(\mathbb{R} - \{-11, 11\}\)"),
  ["D"],
  p(r"\(\begin{vmatrix} -k & 3 & -14 \\ -15 & 4 & -k \\ -4 & 1 & 3 \end{vmatrix} \ne 0\)",
    r"\(-k^2 + 121 \ne 0 \Rightarrow k \ne \pm 11\)",
    r"\(\mathbb{R} - \{-11, 11\}\)"))

at(4)

q(5, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to \frac{\pi}{2}} \left(\tan^2 x\left(\left(2\sin^2 x + 3\sin x + 4\right)^{\frac{1}{2}} - \left(\sin^2 x + 6\sin x + 2\right)^{\frac{1}{2}}\right)\right)\) is equal to"),
  opts(r"\(\frac{1}{12}\)", r"\(-\frac{1}{18}\)", r"\(-\frac{1}{12}\)", r"\(\frac{1}{6}\)"),
  ["A"],
  None)

q(6, "Application of Integrals",
  p(r"The area of the region enclosed between the parabolas \(y^2 = 2x - 1\) and \(y^2 = 4x - 3\) is"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{1}{6}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{4}\)"),
  ["A"],
  p(img(6, 4, (215, 865, 600, 1182),
        r"Parabolas y squared = 2(x - 1/2) and y squared = 4(x - 3/4), both opening to the right with vertices at 1/2 and 3/4 on the x-axis; they meet at x = 1, y = +1 and y = -1, and the region between them is shaded"),
    r"When \(y^2 = 2x - 1\) and \(y^2 = 4x - 3\)",
    r"\(4x - 3 = 2x - 1\)",
    r"\(x = 1,\ y = \pm 1\)",
    r"Points of intersection are \((1, 1), (1, -1)\)",
    r"Required area \(= \int_{-1}^{1}(x_1 - x_2)\,dy = \int_{-1}^{1}\left(\frac{y^2 + 3}{4} - \frac{y^2 + 1}{2}\right)dy = \int_{-1}^{1}\left(\frac{-y^2 + 1}{4}\right)dy\)",
    r"\(= \frac{1}{4}\left(\frac{-y^3}{3} + y\right)_{-1}^{1} = \frac{1}{4}\left(\left(1 - \frac{1}{3}\right) - \left(\frac{1}{3} - 1\right)\right) = \frac{1}{3}\)"))

at(5)

q(7, "Binomial Theorem",
  p(r"The coefficient of \(x^{101}\) in the expression",
    r"\((5 + x)^{500} + x(5 + x)^{499} + x^2(5 + x)^{498} + \ldots + x^{500}\), \(x \gt 0\), is"),
  opts(r"\({}^{501}C_{101}\,(5)^{399}\)", r"\({}^{501}C_{101}\,(5)^{400}\)", r"\({}^{501}C_{100}\,(5)^{400}\)", r"\({}^{500}C_{101}\,(5)^{399}\)"),
  ["A"],
  p(r"\((5 + x)^{500}\,\dfrac{1 - \left(\frac{x}{5 + x}\right)^{501}}{1 - \frac{x}{5 + x}}\)",
    r"\(= (5 + x)^{501}\,\dfrac{1 - \frac{x^{501}}{(5 + x)^{501}}}{5}\)",
    r"\(= \frac{1}{5}\left[(5 + x)^{501} - x^{501}\right]\)",
    r"coefficient of \(x^{101}\) is \(\frac{1}{5} \times {}^{501}C_{101}\,5^{400} = {}^{501}C_{101}\,5^{399}\)"))

q(8, "Sequences and Series",
  p(r"The sum \(1 + 2 \cdot 3 + 3 \cdot 3^2 + \ldots + 10 \cdot 3^9\) is equal to :"),
  opts(r"\(\frac{2 \cdot 3^{12} + 10}{4}\)", r"\(\frac{19 \cdot 3^{10} + 1}{4}\)", r"\(5 \cdot 3^{10} - 2\)", r"\(\frac{9 \cdot 3^{10} + 1}{2}\)"),
  ["B"],
  p(r"\(S_n = 1 + 2 \cdot 3^1 + 3 \cdot 3^2 + 4 \cdot 3^3 + \ldots + 10 \cdot 3^9\)",
    r"\(3S_n = \qquad\ 1 \cdot 3^1 + 2 \cdot 3^2 + 3 \cdot 3^3 + \ldots + 9 \cdot 3^9 + 10 \cdot 3^{10}\)",
    r"\(-2S_n = 1 + 3 + 3^2 + \ldots + 3^9 - 10 \cdot 3^{10}\)",
    r"\(= \frac{1(3^{10} - 1)}{3 - 1} - 10 \cdot 3^{10}\)",
    r"\(= \frac{1}{2} \cdot 3^{10} - \frac{1}{2} - 3^{10} \cdot 10\)",
    r"\(-2S_n = -\frac{1}{2} - \frac{19}{2} \cdot 3^{10}\)",
    r"\(S_n = \frac{19}{4} \cdot 3^{10} + \frac{1}{4}\)"))

at(6)

q(9, "Three Dimensional Geometry",
  p(r"Let \(P\) be the plane passing through the intersection of the planes \(\vec{r} \cdot (\hat{i} + 3\hat{j} - \hat{k}) = 5\) and \(\vec{r} \cdot (2\hat{i} - \hat{j} + \hat{k}) = 3\), and the point \((2, 1, -2)\). Let the position vectors of the points \(X\) and \(Y\) be \(\hat{i} - 2\hat{j} + 4\hat{k}\) and \(5\hat{i} - \hat{j} + 2\hat{k}\) respectively. Then the points"),
  opts(r"\(X\) and \(X + Y\) are on the same side of \(P\)", r"\(Y\) and \(Y - X\) are on the opposite sides of \(P\)",
       r"\(X\) and \(Y\) are on the opposite sides of \(P\)", r"\(X + Y\) and \(X - Y\) are on the same side of \(P\)"),
  ["C"],
  None)

q(10, "Conic Sections",
  p(r"A circle touches both the y-axis and the line \(x + y = 0\). Then the locus of its center is"),
  opts(r"\(y = \sqrt{2}x\)", r"\(x = \sqrt{2}y\)", r"\(y^2 - x^2 = 2xy\)", r"\(x^2 - y^2 = 2xy\)"),
  ["D"],
  p(r"Let centre of circle be \(C(h, k)\)",
    r"\(\because\) circle touches y-axis \(\Rightarrow\) radius \(= |h|\)",
    r"\(\because\) circle touches \(x - y = 0\)",
    r"\(\Rightarrow \frac{|h - k|}{\sqrt{2}} = |h|\)",
    r"\(\Rightarrow (h - k)^2 = 2h^2\)",
    r"\(\Rightarrow h^2 + k^2 - 2hk = 2h^2\)",
    r"\(\Rightarrow h^2 + 2hk - k^2 = 0\)",
    r"locus of \((h, k) \rightarrow x^2 + 2xy - y^2 = 0\)"),
  note=r"The printed working uses the line \(x - y = 0\) and ends at \(x^2 + 2xy - y^2 = 0\), which is not an option. For the question's line \(x + y = 0\) the same steps give \(h^2 - 2hk - k^2 = 0\), i.e. \(x^2 - y^2 = 2xy\), option D (the key).")

at(7)

q(11, "Application of Derivatives",
  p(r"Water is being filled at the rate of \(1\ \text{cm}^3/\text{sec}\) in a right circular conical vessel (vertex downwards) of height 35 cm and diameter 14 cm. When the height of the water level is 10 cm, the rate (in \(\text{cm}^2/\text{sec}\)) at which the wet conical surface area of the vessel increases is"),
  opts("5", r"\(\frac{\sqrt{21}}{5}\)", r"\(\frac{\sqrt{26}}{5}\)", r"\(\frac{\sqrt{26}}{10}\)"),
  ["C"],
  None)

q(12, "Integrals",
  p(r"If \(b_n = \int_0^{\frac{\pi}{2}} \frac{\cos^2 nx}{\sin x}\,dx\), \(n \in \mathbb{N}\), then"),
  opts(r"\(b_3 - b_2,\ b_4 - b_3,\ b_5 - b_4\) are in an A.P. with common difference \(-2\)",
       r"\(\frac{1}{b_3 - b_2},\ \frac{1}{b_4 - b_3},\ \frac{1}{b_5 - b_4}\) are in an A.P. with common difference 2",
       r"\(b_3 - b_2,\ b_4 - b_3,\ b_5 - b_4\) are in a G.P.",
       r"\(\frac{1}{b_3 - b_2},\ \frac{1}{b_4 - b_3},\ \frac{1}{b_5 - b_4}\) are in an A.P. with common difference \(-2\)"),
  ["D"],
  p(r"\(b_n - b_{n-1} = \int_0^{\frac{\pi}{2}} \frac{\cos^2 nx - \cos^2(n - 1)x}{\sin x}\,dx = \int_0^{\frac{\pi}{2}} \frac{\sin(2n - 1)x\,\sin(-x)}{\sin x}\,dx\)",
    r"\(= -\int_0^{\frac{\pi}{2}} \sin(2n - 1)x\,dx = \frac{1}{2n - 1}\left[\cos(2n - 1)x\right]_0^{\frac{\pi}{2}} = -\frac{1}{2n - 1}\)",
    r"\(b_n - b_{n-1} = -\frac{1}{2n - 1}\)",
    r"\(\frac{1}{b_n - b_{n-1}} = -(2n - 1)\)",
    r"\(\frac{1}{b_3 - b_2} = -5,\quad \frac{1}{b_4 - b_3} = -7,\quad \frac{1}{b_5 - b_4} = -9\)",
    r"common difference \(= -2\)"))

at(8)

q(13, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the differential equation \(2x^2\frac{dy}{dx} - 2xy + 3y^2 = 0\) such that \(y(e) = \frac{e}{3}\), then \(y(1)\) is equal to"),
  opts(r"\(\frac{1}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{2}\)", "3"),
  ["B"],
  p(r"\(2x^2\frac{dy}{dx} - 2xy + 3y^2 = 0\)",
    r"\(\frac{1}{y^2}\frac{dy}{dx} - \frac{1}{xy} + \frac{3}{2x^2} = 0\)",
    r"Let \(\frac{1}{y} = t\)",
    r"Differentiating: \(-\frac{1}{y^2}\frac{dy}{dx} = \frac{dt}{dx}\)",
    r"\(-\frac{dt}{dx} - \frac{1}{x}t + \frac{3}{2x^2} = 0\)",
    r"\(\frac{dt}{dx} + \frac{1}{x}t = \frac{3}{2x^2}\)",
    r"I.F. \(= e^{\int \frac{1}{x}dx} = x\)",
    r"\(x \cdot t = \int x \cdot \frac{3}{2x^2}\,dx\)",
    r"\(x \cdot t = \frac{3}{2}\ln x + c\)",
    r"\(\frac{x}{y} = \frac{3}{2}\ln x + c\)",
    r"\(x = e,\ y = e/3\)",
    r"\(\frac{e}{e/3} = \frac{3}{2} \cdot 1 + c \Rightarrow c = \frac{3}{2}\)",
    r"\(\frac{x}{y} = \frac{3}{2}\ln x + \frac{3}{2}\)",
    r"\(\Rightarrow x = 1\)",
    r"\(\Rightarrow \frac{1}{y} = \frac{3}{2}\)",
    r"\(y = 2/3\)"))

at(9)

q(14, "Application of Derivatives",
  p(r"If the angle made by the tangent at the point \((x_0, y_0)\) on the curve \(x = 12(t + \sin t\cos t)\), \(y = 12(1 + \sin t)^2\), \(0 \lt t \lt \frac{\pi}{2}\), with the positive x-axis is \(\frac{\pi}{3}\), then \(y_0\) is equal to:"),
  opts(r"\(6(3 + 2\sqrt{2})\)", r"\(3(7 + 4\sqrt{3})\)", "27", "48"),
  ["C"],
  None)

q(15, "Trigonometric Functions",
  p(r"The value of \(2\sin(12^\circ) - \sin(72^\circ)\) is :"),
  opts(r"\(\frac{\sqrt{5}(1 - \sqrt{3})}{4}\)", r"\(\frac{1 - \sqrt{5}}{8}\)", r"\(\frac{\sqrt{3}(1 - \sqrt{5})}{2}\)", r"\(\frac{\sqrt{3}(1 - \sqrt{5})}{4}\)"),
  ["D"],
  p(r"\(2(\sin(72^\circ - 60^\circ)) - \sin 72^\circ\)",
    r"\(= 2\left(\sin 72^\circ \cdot \frac{1}{2} - \cos 72^\circ \cdot \frac{\sqrt{3}}{2}\right) - \sin 72^\circ\)",
    r"\(= -\sqrt{3}\cos(72^\circ)\)",
    r"\(= -\sqrt{3}\sin(18^\circ) = -\sqrt{3}\left(\frac{\sqrt{5} - 1}{4}\right) = \sqrt{3}\left(\frac{1 - \sqrt{5}}{4}\right)\)"))

at(10)

q(16, "Probability",
  p(r"A biased die is marked with numbers 2, 4, 8, 16, 32, 32 on its faces and the probability of getting a face with mark \(n\) is \(\frac{1}{n}\). If the die is thrown thrice, then the probability, that the sum of the numbers obtained is 48, is :"),
  opts(r"\(\frac{7}{2^{11}}\)", r"\(\frac{7}{2^{12}}\)", r"\(\frac{3}{2^{10}}\)", r"\(\frac{13}{2^{12}}\)"),
  ["D"],
  p(r"Given \(P(n) = \frac{1}{n}\)",
    r"Favourable cases \((16, 16, 16), (32, 8, 8), (8, 32, 8), (8, 8, 32)\)",
    r"Each face marked 32 has probability \(\frac{1}{32}\) (the six probabilities \(\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \frac{1}{32} + \frac{1}{32}\) add up to 1), so \(P(32) = \frac{2}{32} = \frac{1}{16}\)",
    r"\(\text{Prob} = \left(\frac{1}{16} \times \frac{1}{16} \times \frac{1}{16}\right) + 3 \times \left(\frac{1}{8} \times \frac{1}{8} \times \frac{1}{16}\right) = \frac{1}{2^{12}} + \frac{3}{2^{10}} = \frac{13}{2^{12}}\)"),
  key="Verified on review (NTA and Resonance keys: option 4)",
  note="The printed working gave the number 32 probability 1/32 and ended at 7/2^12 (option B). The face 32 appears twice, each with probability 1/32, so P(32) = 1/16 and the probability is 1/2^12 + 3/2^10 = 13/2^12, option D as both keys say; the last step has been corrected.")

q(17, "Sets",
  p(r"The negation of the Boolean expression \(((\sim q) \wedge p) \Rightarrow ((\sim p) \vee q)\) is logically equivalent to :"),
  opts(r"\(p \Rightarrow q\)", r"\(q \Rightarrow p\)", r"\(\sim(p \Rightarrow q)\)", r"\(\sim(q \Rightarrow p)\)"),
  ["C"],
  p(r"\((p \wedge \sim q) \wedge (p \vee \sim q)\)",
    r"\(= (p \wedge \sim q)\)",
    r"\(= \sim(p \rightarrow q)\)"),
  note=r"The printed working has \((p \vee \sim q)\) in the second bracket; the negation of \((\sim p) \vee q\) is \(p \wedge \sim q\). The result is the same.")

q(18, "Conic Sections",
  p(r"If the line \(y = 4 + kx\), \(k \gt 0\), is the tangent to the parabola \(y = x - x^2\) at the point \(P\) and \(V\) is the vertex of the parabola, then the slope of the line through \(P\) and \(V\) is:"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{26}{9}\)", r"\(\frac{5}{2}\)", r"\(\frac{23}{6}\)"),
  ["C"],
  p(r"\(y = kx + 4\)",
    r"\(y = x - x^2\)",
    r"\(kx + 4 = x - x^2\)",
    r"\(x^2 + (k - 1)x + 4 = 0\) ..............(1)",
    r"\((k - 1)^2 - 4 \cdot 4 = 0\)",
    r"\(k - 1 = \pm 4\)",
    r"if \(k = 5\)",
    r"now put the value of \(k = 5\)",
    r"\(5x + 4 = x - x^2\)",
    r"\(x^2 + 4x + 4 = 0\)",
    r"\((x + 2)^2 = 0\)",
    r"\(x = -2\)",
    r"\(y = -6\)",
    r"if \(k = -3\)",
    r"now put the value of \(k = -3\) in equation (1)",
    r"\(-3x + 4 = x - x^2\)",
    r"\(x^2 - 4x + 4 = 0\)",
    r"\(x = 2,\ y = -2\)",
    r"then the point of \(P\) is \((2, -2)\) and \((-2, -6)\)",
    r"and vertex of parabola \(O = y - \frac{1}{4} = -\frac{1}{4} + x - x^2\)",
    r"\(y - \frac{1}{4} = -\left(x - \frac{1}{2}\right)^2\)",
    r"point \(P\) is \((2, -2)\)",
    r"slope of \(OP = \frac{-2 - \frac{1}{4}}{2 - \frac{1}{2}} = -\frac{9}{3 \times 2} = -\frac{3}{2}\)",
    r"point \(P\) is \((-2, -6)\), slope of \(OP = \frac{-6 - \frac{1}{4}}{-2 - \frac{1}{2}} = \frac{5}{2}\)"),
  note=r"The printed working is muddled: it also treats \(k = -3\), which the condition \(k \gt 0\) rules out, and so lists a second point \(P\). Only \(k = 5\), \(P = (-2, -6)\), slope \(\frac{5}{2}\) is valid, matching the key.")

at(11)

q(19, "Inverse Trigonometric Functions",
  p(r"The value of \(\tan^{-1}\left(\dfrac{\cos\left(\frac{15\pi}{4}\right) - 1}{\sin\left(\frac{\pi}{4}\right)}\right)\) is equal to :"),
  opts(r"\(-\frac{\pi}{4}\)", r"\(-\frac{\pi}{8}\)", r"\(-\frac{5\pi}{12}\)", r"\(-\frac{4\pi}{9}\)"),
  ["B"],
  p(r"\(\tan^{-1}\left(\dfrac{\frac{1}{\sqrt{2}} - 1}{\frac{1}{\sqrt{2}}}\right) = \tan^{-1}(1 - \sqrt{2}) = -\tan^{-1}(\sqrt{2} - 1) = -\frac{\pi}{8}\)"))

q(20, "Conic Sections",
  p(r"The line \(y = x + 1\) meets the ellipse \(\frac{x^2}{4} + \frac{y^2}{2} = 1\) at two points \(P\) and \(Q\). If \(r\) is the radius of the circle with \(PQ\) as diameter then \((3r)^2\) is equal to :"),
  opts("20", "12", "11", "8"),
  ["A"],
  p(r"\(\frac{x^2}{4} + \frac{(x + 1)^2}{2} = 1\)",
    r"\(x^2 + 2(x + 1)^2 = 4\)",
    r"\(3x^2 + 4x - 2 = 0\)",
    r"\((x_1 - x_2) = \sqrt{(x_1 + x_2)^2 - 4x_1x_2}\)",
    r"\(= \sqrt{\frac{16}{9} + \frac{8}{3}}\)",
    r"\(= \sqrt{\frac{40}{9}}\)",
    r"also \((y_1 - y_2) = |x_1 - x_2| = \sqrt{\frac{40}{9}}\)",
    r"radius \(= \frac{1}{2}\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}\)",
    r"\(= \frac{1}{2}\sqrt{2 \times \frac{40}{9}}\)",
    r"\(= \frac{1}{2}\frac{\sqrt{80}}{3}\)",
    r"\(r = \frac{\sqrt{80}}{6}\)",
    r"\((3r)^2 = 9r^2 = 9 \times \frac{80}{36} = 20\)"))

at(12)

q(21, "Matrices",
  p(r"Let \(A = \begin{pmatrix} 2 & -2 \\ 1 & -1 \end{pmatrix}\) and \(B = \begin{pmatrix} -1 & 2 \\ -1 & 2 \end{pmatrix}\). Then the number of elements in the set \(\{(n, m) : n, m \in \{1, 2, \ldots, 10\}\) and \(nA^n + mB^m = I\}\) is ____________."),
  [],
  {"value": 1, "tolerance": 0},
  None)

q(22, "Continuity and Differentiability",
  p(r"Let \(f(x) = [2x^2 + 1]\) and \(g(x) = \begin{cases} 2x - 3, & x \lt 0 \\ 2x + 3, & x \ge 0 \end{cases}\), where \([t]\) is the greatest integer \(\le t\). Then, in the open interval \((-1, 1)\), the number of points where \(f \circ g\) is discontinuous is equal to ____________."),
  [],
  {"value": 62, "tolerance": 0},
  None)

at(13)

q(23, "Integrals",
  p(r"The value of \(b \gt 3\) for which \(12\int_3^b \frac{1}{(x^2 - 1)(x^2 - 4)}\,dx = \log_e\left(\frac{49}{40}\right)\), is equal to ____________."),
  [],
  {"value": 6, "tolerance": 0},
  None)

q(24, "Binomial Theorem",
  p(r"If the sum of the co-efficients of all the positive even powers of \(x\) in the binomial expansion of \(\left(2x^3 + \frac{3}{x}\right)^{10}\) is \(5^{10} - \beta \cdot 3^9\), then \(\beta\) is equal to ____________."),
  [],
  {"value": 83, "tolerance": 0},
  None)

q(25, "Statistics",
  p(r"If the mean deviation about the mean of the numbers \(1, 2, 3, \ldots, n\), where \(n\) is odd, is \(\frac{5(n + 1)}{n}\), then \(n\) is equal to ____________."),
  [],
  {"value": 21, "tolerance": 0},
  p(r"\(\bar{x} = \frac{1 + 2 + 3 + \ldots + n}{n} = \frac{\frac{n(n + 1)}{2}}{n} = \frac{n + 1}{2}\) (which is middle term)",
    r"M.D. \(= \frac{\Sigma|x_i - \bar{x}|}{n} = \frac{5(n + 1)}{n}\)",
    r"\(\Rightarrow \frac{2\left(1 + 2 + 3 + \ldots + \frac{n - 1}{2}\right)}{n} = \frac{5(n + 1)}{n}\)",
    r"\(\Rightarrow \frac{2 \cdot \frac{\left(\frac{n - 1}{2}\right)\left(\frac{n - 1}{2} + 1\right)}{2}}{n} = \frac{5(n + 1)}{n}\)",
    r"\(\Rightarrow \frac{(n - 1)(n + 1)}{4n} = \frac{5(n + 1)}{n}\)",
    r"\(n = 21\)"))

q(26, "Vector Algebra",
  p(r"Let \(\vec{b} = \hat{i} + \hat{j} + \lambda\hat{k}\), \(\lambda \in \mathbb{R}\). If \(\vec{a}\) is a vector such that \(\vec{a} \times \vec{b} = 13\hat{i} - \hat{j} - 4\hat{k}\) and \(\vec{a} \cdot \vec{b} + 21 = 0\), then \((\vec{b} - \vec{a}) \cdot (\hat{k} - \hat{j}) + (\vec{b} + \vec{a}) \cdot (\hat{i} - \hat{k})\) is equal to ____________."),
  [],
  {"value": 14, "tolerance": 0},
  None)

at(14)

q(27, "Permutations and Combinations",
  p(r"The total number of three-digit numbers, with one digit repeated exactly two times, is ____________."),
  [],
  {"value": 243, "tolerance": 0},
  None)

q(28, "Application of Derivatives",
  p(r"Let \(f(x) = |(x - 1)(x^2 - 2x - 3)| + x - 3\), \(x \in \mathbb{R}\). If \(m\) and \(M\) are respectively the number of points of local minimum and local maximum of \(f\) in the interval \((0, 4)\), then \(m + M\) is equal to ____________."),
  [],
  {"value": 3, "tolerance": 0},
  None)

q(29, "Conic Sections",
  p(r"Let the eccentricity of the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1\) be \(\frac{5}{4}\). If the equation of the normal at the point \(\left(\frac{8}{\sqrt{5}}, \frac{12}{5}\right)\) on the hyperbola is \(8\sqrt{5}x + \beta y = \lambda\), then \(\lambda - \beta\) is equal to ____________."),
  [],
  {"value": 85, "tolerance": 0},
  None)

q(30, "Three Dimensional Geometry",
  p(r"Let \(l_1\) be the line in xy-plane with x and y intercepts \(\frac{1}{8}\) and \(\frac{1}{4\sqrt{2}}\) respectively, and \(l_2\) be the line in zx-plane with x and z intercepts \(-\frac{1}{8}\) and \(-\frac{1}{6\sqrt{3}}\) respectively. If \(d\) is the shortest distance between the line \(l_1\) and \(l_2\), then \(d^{-2}\) is equal to ____________."),
  [],
  {"value": 51, "tolerance": 0},
  None)

paper.save()
