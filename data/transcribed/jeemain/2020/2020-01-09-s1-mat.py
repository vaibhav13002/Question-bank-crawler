"""9 Jan 2020 Shift 1, Maths (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-09-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(21)

q(1, "Probability",
  p(r"In a box, there are 20 cards, out of which 10 are labelled as A and the remaining 10 are labelled as B. Cards are drawn at random, one after the other and with replacement, till a second A-card is obtained. The probability that the second A-card appears before the third B-card is"),
  opts(r"\(\frac{11}{16}\)", r"\(\frac{15}{16}\)", r"\(\frac{9}{16}\)", r"\(\frac{13}{16}\)"),
  ["A"],
  p(r"Possibilities that the second A card appears before the third B card are",
    r"\(= AA + ABA + BAA + ABBA + BBAA + BABA\)",
    r"\(= \left(\frac{1}{2}\right)^2 + \left(\frac{1}{2}\right)^3 + \left(\frac{1}{2}\right)^3 + \left(\frac{1}{2}\right)^4 + \left(\frac{1}{2}\right)^4 + \left(\frac{1}{2}\right)^4\)",
    r"\(= \frac{1}{4} + \frac{1}{8} + \frac{1}{8} + \frac{1}{16} + \frac{1}{16} + \frac{1}{16}\)",
    r"\(= \frac{11}{16}\)"))

q(2, "Conic Sections",
  p(r"A circle touches the y-axis at the point (0, 4) and passes through the point (2, 0). Which of the following lines is not a tangent to this circle?"),
  opts(r"\(3x - 4y - 24 = 0\)", r"\(4x - 3y + 17 = 0\)", r"\(4x + 3y - 8 = 0\)", r"\(3x + 4y - 6 = 0\)"),
  ["D"],
  p(r"Let the centre of circle is \((h, 4)\) and \(r = h\)",
    img(2, 21, (185, 1030, 560, 1290), "circle touching the y-axis at (0, 4) with centre (h, 4) and passing through (2, 0) on the x-axis; dashed lines from the centre to the y-axis and down to the x-axis"),
    r"\(\therefore\) equation of circle \((x - h)^2 + (y - 4)^2 = h^2\)",
    r"it passes through (2, 0)",
    r"\(\therefore (2 - h)^2 + 16 = h^2\)",
    r"\(\Rightarrow h = 5\)",
    r"\(\therefore\) centre (5, 4) and \(r = 5\).",
    r"By option \(3x + 4y - 6 = 0\) is a tangent to the circle (\(\because p = r\))",
    r"\(p = \left|\frac{15 + 16 - 6}{\sqrt{9 + 16}}\right| = 5\)"),
  status="NEEDS_REVIEW",
  note="The printed answer is option (4), and the working even says that \\(3x + 4y - 6 = 0\\) is a tangent (distance from the centre (5, 4) equals the radius 5). Checking all four lines: (1), (2) and (4) are at distance 5 from the centre, but (3) \\(4x + 3y - 8 = 0\\) is at distance 24/5, so the line that is not a tangent is option (3). The answer key is kept as printed.")

at(22)

q(3, "Determinants",
  p(r"If for some \(\alpha\) and \(\beta\) in R, the intersection of the following three planes",
    r"\(x + 4y - 2z = 1\)",
    r"\(x + 7y - 5z = \beta\)",
    r"\(x + 5y + \alpha z = 5\)",
    r"is a line in \(R^3\), then \(\alpha + \beta\) is equal to"),
  opts("0", "-10", "10", "2"),
  ["C"],
  p(r"Plane intersect in a line",
    r"\(\therefore \Delta = \begin{vmatrix} 1 & 4 & -2 \\ 1 & 7 & -5 \\ 1 & 5 & \alpha \end{vmatrix} = 0\)",
    r"\(\Rightarrow 1(7\alpha + 25) - 4(\alpha + 5) - 2(5 - 7) = 0\)",
    r"\(\Rightarrow 7\alpha + 25 - 4\alpha - 20 + 4 = 0\)",
    r"\(\Rightarrow 3\alpha + 9 = 0\)",
    r"\(\Rightarrow \alpha = -3\)",
    r"Also \(\Delta_z = 0\)",
    r"\(\Rightarrow \begin{vmatrix} 1 & 4 & 1 \\ 1 & 7 & \beta \\ 1 & 5 & 5 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 1(35 - 5\beta) - 4(5 - \beta) + 1(5 - 7) = 0\)",
    r"\(\Rightarrow 35 - 5\beta - 20 + 4\beta - 2 = 0\)",
    r"\(\Rightarrow \beta = 13\)",
    r"\(\therefore \alpha + \beta = 10\)"))

q(4, "Application of Derivatives",
  p(r"A spherical iron ball of 10 cm radius is coated with a layer of ice of uniform thickness that melts at a rate of \(50\ \text{cm}^3/\text{min}\). When the thickness of ice is 5 cm, then the rate (in cm/min.) at which of the thickness of ice decreases, is"),
  opts(r"\(\frac{1}{18\pi}\)", r"\(\frac{1}{54\pi}\)", r"\(\frac{1}{36\pi}\)", r"\(\frac{5}{6\pi}\)"),
  ["A"],
  p(r"Let the thickness \(= x\) cm",
    r"Total volume \(V = \frac{4}{3}\pi(10 + x)^3\)",
    r"\(\frac{dV}{dt} = \frac{4}{3}\pi\, 3(10 + x)^2 \frac{dx}{dt}\)",
    r"Given that \(\frac{dV}{dt} = 50\ \text{cm}^3/\text{min}\), \(x = 5\) cm",
    r"\(\Rightarrow 50 = \frac{4}{3}\pi\, 3(10 + 5)^2 \frac{dx}{dt}\)",
    r"\(\Rightarrow \frac{dx}{dt} = \frac{1}{18\pi}\) cm/min."))

at(23)

q(5, "Matrices",
  p(r"If the matrices \(A = \begin{bmatrix} 1 & 1 & 2 \\ 1 & 3 & 4 \\ 1 & -1 & 3 \end{bmatrix}\), \(B = \operatorname{adj} A\) and \(C = 3A\), then \(\frac{|\operatorname{adj} B|}{|C|}\) is equal to :"),
  opts("16", "8", "2", "72"),
  ["B"],
  p(r"\(|A| = \begin{vmatrix} 1 & 1 & 2 \\ 1 & 3 & 4 \\ 1 & -1 & 3 \end{vmatrix} = 6\)",
    r"\(|\operatorname{adj} B| = |\operatorname{adj} \operatorname{adj} A| = |A|^{(n-1)^2} = |A|^4 = 36 \times 36\)",
    r"\(|C| = 27|A| = 27 \times 6\)",
    r"\(\frac{|\operatorname{adj} B|}{|C|} = \frac{36 \times 36}{27 \times 6} = 8\)"))

q(6, "Continuity and Differentiability",
  p(r"If \(f(x) = \begin{cases} \dfrac{\sin(a + 2)x + \sin x}{x} & ; \; x \lt 0 \\ b & ; \; x = 0 \\ \dfrac{(x + 3x^2)^{1/3} - x^{1/3}}{x^{4/3}} & ; \; x \gt 0 \end{cases}\) is continuous at \(x = 0\), then \(a + 2b\) is equal to :"),
  opts("-2", "-1", "1", "0"),
  ["D"],
  p(r"\(\text{L.H.L.} = \lim_{x \to 0} \frac{\sin(a + 2)x + \sin x}{x}\)",
    r"\(= a + 3\)",
    r"\(\text{R.H.L.} = \lim_{x \to 0} \frac{(x + 3x^2)^{1/3} - x^{1/3}}{x^{4/3}} = \lim_{x \to 0} \frac{(1 + 3x)^{1/3} - 1}{x}\)",
    r"\(= \lim_{x \to 0} \frac{\frac{1}{3}(1 + 3x)^{-2/3} \cdot 3}{1} = 1\)",
    r"\(f(0) = b\)",
    r"\(b = 1\) and \(a = -2\), so \(a + 2b = 0\)"))

at(24)

q(7, "Integrals",
  p(r"The value of \(\displaystyle\int_0^{2\pi} \frac{x \sin^8 x}{\sin^8 x + \cos^8 x}\,dx\) is equal to"),
  opts(r"\(2\pi^2\)", r"\(4\pi\)", r"\(\pi^2\)", r"\(2\pi\)"),
  ["C"],
  p(r"\(I = \displaystyle\int_0^{2\pi} \frac{x \sin^8 x}{\sin^8 x + \cos^8 x}\,dx\) \(\qquad\) ....(1)",
    r"\(I = \displaystyle\int_0^{2\pi} \frac{(2\pi - x)\sin^8 x}{\sin^8 x + \cos^8 x}\,dx\) \(\qquad\) ....(2)",
    r"Eq. (1) + (2)",
    r"\(2I = \displaystyle\int_0^{2\pi} \frac{2\pi \sin^8 x}{\sin^8 x + \cos^8 x}\,dx\)",
    r"\(I = 2\pi \displaystyle\int_0^{\pi} \frac{\sin^8 x}{\sin^8 x + \cos^8 x}\,dx\)",
    r"\(I = 4\pi \displaystyle\int_0^{\pi/2} \frac{\sin^8 x}{\sin^8 x + \cos^8 x}\,dx\) \(\qquad\) ...(3)",
    r"\(I = 4\pi \displaystyle\int_0^{\pi/2} \frac{\cos^8 x}{\cos^8 x + \sin^8 x}\,dx\) \(\qquad\) ...(4)",
    r"Eq. (3) + (4)",
    r"\(2I = 4\pi \displaystyle\int_0^{\pi/2} dx = \pi^2\)"))

q(8, "Integrals",
  p(r"The integral \(\displaystyle\int \frac{dx}{(x + 4)^{8/7}(x - 3)^{6/7}}\) is equal to : (where C is a constant of integration)"),
  opts(r"\(-\frac{1}{13}\left(\frac{x - 3}{x + 4}\right)^{-13/7} + C\)", r"\(-\left(\frac{x - 3}{x + 4}\right)^{-1/7} + C\)",
       r"\(\frac{1}{2}\left(\frac{x - 3}{x + 4}\right)^{3/7} + C\)", r"\(\left(\frac{x - 3}{x + 4}\right)^{1/7} + C\)"),
  ["D"],
  p(r"\(\displaystyle\int \frac{1}{(x + 4)^{8/7}(x - 3)^{6/7}}\,dx\)",
    r"\(= \displaystyle\int \frac{dx}{(x + 4)^2\left(\frac{x - 3}{x + 4}\right)^{6/7}}\)",
    r"Put \(\frac{x - 3}{x + 4} = t\)",
    r"\(\left\lbrace \frac{(x + 4) - (x - 3)}{(x + 4)^2}\right\rbrace dx = dt\)",
    r"\(= \frac{1}{7}\displaystyle\int \frac{dt}{t^{6/7}}\)",
    r"\(= \frac{1}{7}\left(\frac{t^{1/7}}{1/7}\right) + C\)",
    r"\(= \left(\frac{x - 3}{x + 4}\right)^{1/7} + C\)"))

at(25)

q(9, "Continuity and Differentiability",
  p(r"Let f be any function continuous on [a, b] and twice differentiable on (a, b). If for all \(x \in (a, b)\), \(f'(x) \gt 0\) and \(f''(x) \lt 0\), then for any \(c \in (a, b)\), \(\frac{f(c) - f(a)}{f(b) - f(c)}\) is greater than :"),
  opts(r"\(\frac{b + a}{b - a}\)", "1", r"\(\frac{c - a}{b - c}\)", r"\(\frac{b - c}{c - a}\)"),
  ["C"],
  p(r"Use LMVT for \(x \in [a, c]\)",
    r"\(\frac{f(c) - f(a)}{c - a} = f'(\alpha),\ \alpha \in (a, c)\)",
    r"also use LMVT for \(x \in [c, b]\)",
    r"\(\frac{f(b) - f(c)}{b - c} = f'(\beta);\ \beta \in (c, b)\)",
    r"given : \(f''(x) \lt 0\)",
    r"\(\Rightarrow f'(x)\) is decreasing \(f'(\alpha) \lt f'(\beta)\)",
    r"\(\frac{f(c) - f(a)}{c - a} \gt \frac{f(b) - f(c)}{b - c}\)",
    r"\(\frac{f(c) - f(a)}{f(b) - f(c)} \gt \frac{c - a}{b - c}\) \(\qquad (\because f(x)\) is increasing)"))

q(10, "Complex Numbers and Quadratic Equations",
  p(r"The number of real roots of the equation \(e^{4x} + e^{3x} - 4e^{2x} + e^x + 1 = 0\) is"),
  opts("4", "1", "3", "2"),
  ["B"],
  p(r"Let \(e^x = t \in (0, \infty)\)",
    r"given eq. \(\Rightarrow t^4 + t^3 - 4t^2 + t + 1 = 0\)",
    r"\(t^2 + t - 4 + \frac{1}{t} + \frac{1}{t^2} = 0\)",
    r"\(\left(t^2 + \frac{1}{t^2}\right) + \left(t + \frac{1}{t}\right) - 4 = 0\)",
    r"Let \(t + \frac{1}{t} = z\)",
    r"\((z^2 - 2) + (z) - 4 = 0\)",
    r"\(z^2 + z - 6 = 0\)",
    r"\(z = -3, 2\)",
    r"\(\Rightarrow z = 2 \Rightarrow e^x + e^{-x} = 2\)",
    r"\(x = 0\) is only solution."))

at(26)

q(11, "Complex Numbers and Quadratic Equations",
  p(r"Let z be a complex number such that \(\left|\frac{z - i}{z + 2i}\right| = 1\) and \(|z| = \frac{5}{2}\). Then the value of \(|z + 3i|\) is :"),
  opts(r"\(\sqrt{10}\)", r"\(2\sqrt{3}\)", r"\(\frac{15}{4}\)", r"\(\frac{7}{2}\)"),
  ["D"],
  p(r"\(|z - i| = |z + 2i|\) \(\quad\) (let \(z = x + iy\))",
    r"\(\Rightarrow x^2 + (y - 1)^2 = x^2 + (y + 2)^2\)",
    r"\(\Rightarrow y = -\frac{1}{2}\)",
    r"again \(|z| = \frac{5}{2}\)",
    r"\(x^2 + y^2 = \frac{25}{4}\)",
    r"\(\Rightarrow x^2 = 6\)",
    r"\(z = \pm\sqrt{6} - \frac{1}{2}i\)",
    r"\(|z + 3i| = \sqrt{6 + \frac{25}{4}} = \frac{7}{2}\)"))

q(12, "Trigonometric Functions",
  p(r"The value of \(\cos^3\left(\frac{\pi}{8}\right) \cdot \cos\left(\frac{3\pi}{8}\right) + \sin^3\left(\frac{\pi}{8}\right) \cdot \sin\left(\frac{3\pi}{8}\right)\) is"),
  opts(r"\(\frac{1}{4}\)", r"\(\frac{1}{2\sqrt{2}}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{\sqrt{2}}\)"),
  ["B"],
  p(r"\(\cos^3\left(\frac{\pi}{8}\right) \cdot \sin\left(\frac{\pi}{2} - \frac{3\pi}{8}\right) + \sin^3\left(\frac{\pi}{8}\right) \cdot \cos\left(\frac{\pi}{2} - \frac{3\pi}{8}\right)\)",
    r"\(= \cos^3\frac{\pi}{8} \cdot \sin\frac{\pi}{8} + \sin^3\frac{\pi}{8} \cdot \cos\frac{\pi}{8}\)",
    r"\(= \cos\frac{\pi}{8} \cdot \sin\frac{\pi}{8}\left(\cos^2\frac{\pi}{8} + \sin^2\frac{\pi}{8}\right)\)",
    r"\(= \frac{1}{2}\left(2\cos\frac{\pi}{8} \cdot \sin\frac{\pi}{8}\right)\)",
    r"\(= \frac{1}{2}\sin\frac{\pi}{4}\)",
    r"\(= \frac{1}{2\sqrt{2}}\)"))

at(27)

q(13, "Conic Sections",
  p(r"If \(e_1\) and \(e_2\) are the eccentricities of the ellipse, \(\frac{x^2}{18} + \frac{y^2}{4} = 1\) and the hyperbola, \(\frac{x^2}{9} - \frac{y^2}{4} = 1\) respectively and \((e_1, e_2)\) is a point on the ellipse, \(15x^2 + 3y^2 = k\), then k is equal to"),
  opts("16", "14", "15", "17"),
  ["A"],
  p(r"\(e_1 = \sqrt{1 - \frac{4}{18}} = \frac{\sqrt{7}}{3}\)",
    r"\(e_2 = \sqrt{1 + \frac{4}{9}} = \frac{\sqrt{13}}{3}\)",
    r"\((e_1, e_2)\) lies on \(15x^2 + 3y^2 = k\)",
    r"\(\therefore 15\left(\frac{7}{9}\right) + 3\left(\frac{13}{9}\right) = k\)",
    r"\(\Rightarrow k = 16\)"))

q(14, "Integrals",
  p(r"If \(f'(x) = \tan^{-1}(\sec x + \tan x)\), \(-\frac{\pi}{2} \lt x \lt \frac{\pi}{2}\), and \(f(0) = 0\), then \(f(1)\) is equal to"),
  opts(r"\(\frac{\pi - 1}{4}\)", r"\(\frac{1}{4}\)", r"\(\frac{\pi + 2}{4}\)", r"\(\frac{\pi + 1}{4}\)"),
  ["D"],
  p(r"\(f'(x) = \tan^{-1}(\sec x + \tan x);\ x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\)",
    r"\(f'(x) = \tan^{-1}\left(\frac{1 + \sin x}{\cos x}\right) = \tan^{-1}\left\lbrace \frac{1 - \cos\left(\frac{\pi}{2} + x\right)}{\sin\left(\frac{\pi}{2} + x\right)}\right\rbrace \)",
    r"\(f'(x) = \tan^{-1}\left\lbrace \frac{2\sin^2\left(\frac{\pi}{4} + \frac{x}{2}\right)}{2\sin\left(\frac{\pi}{4} + \frac{x}{2}\right)\cos\left(\frac{\pi}{4} + \frac{x}{2}\right)}\right\rbrace \)",
    r"\(f'(x) = \tan^{-1}\left\lbrace \tan\left(\frac{\pi}{4} + \frac{x}{2}\right)\right\rbrace  = \frac{\pi}{4} + \frac{x}{2}\)",
    r"integrating on both side",
    r"\(f(x) = \frac{\pi}{4}x + \frac{x^2}{4} + c\)",
    r"given that \(f(0) = 0\)",
    r"\(\Rightarrow c = 0\)",
    r"So, \(f(x) = \frac{\pi}{4}x + \frac{x^2}{4}\)",
    r"\(f(1) = \frac{\pi}{4} + \frac{1}{4} = \frac{\pi + 1}{4}\)"))

at(28)

q(15, "Statistics",
  p(r"Let the observations \(x_i\ (1 \le i \le 10)\) satisfy the equations, \(\displaystyle\sum_{i=1}^{10}(x_i - 5) = 10\) and \(\displaystyle\sum_{i=1}^{10}(x_i - 5)^2 = 40\). If \(\mu\) and \(\lambda\) are the mean and the variance of the observations, \(x_1 - 3,\ x_2 - 3,\ \ldots,\ x_{10} - 3\), then the ordered pair \((\mu, \lambda)\) is equal to"),
  opts(r"\((3, 6)\)", r"\((6, 3)\)", r"\((3, 3)\)", r"\((6, 6)\)"),
  ["C"],
  p(r"Mean of \((x_i - 5) = \frac{\Sigma(x_i - 5)}{10} = 1\)",
    r"Now, mean of \((x_i - 3)\) = mean of \(\{(x_i - 5) + 2\} = 1 + 2\)",
    r"\(\lambda = 3\)",
    r"\(\mu\) = variance of \((x_i - 5) = \frac{\Sigma(x_i - 5)^2}{10} - (\text{mean})^2\)",
    r"\(= \frac{40}{10} - (1)^2 = 3\)"),
  note="The working labels the mean as \\(\\lambda\\) and the variance as \\(\\mu\\), the reverse of the question; both equal 3, so the answer is unaffected.")

q(16, "Sets",
  p(r"Negation of the statement : '\(\sqrt{5}\) is an integer or 5 is irrational' is"),
  opts(r"\(\sqrt{5}\) is not an integer or 5 is not irrational", r"\(\sqrt{5}\) is irrational or 5 is an integer",
       r"\(\sqrt{5}\) is an integer and 5 is irrational", r"\(\sqrt{5}\) is not an integer and 5 is not irrational"),
  ["D"],
  p(r"\(\sqrt{5}\) is not an integer and 5 is not irrational"))

q(17, "Permutations and Combinations",
  p(r"If the number of five digit numbers with distinct digits and 2 at the 10<sup>th</sup> place is 336 k, then k is equal to"),
  opts("7", "4", "6", "8"),
  ["D"],
  p(r"Five boxes for the digits, with 2 fixed in the tens place (fourth box):",
    r"\(8 \times 8 \times 7 \times 6 = 2688 = 336k\)",
    r"\(\Rightarrow k = 8\)"))

at(29)

q(18, "Integrals",
  p(r"If for all real triplets (a, b, c), \(f(x) = a + bx + cx^2\); then \(\displaystyle\int_0^1 f(x)\,dx\) is equal to :"),
  opts(r"\(\frac{1}{2}\left\lbrace f(1) + 3f\left(\frac{1}{2}\right)\right\rbrace \)", r"\(\frac{1}{3}\left\lbrace f(0) + f\left(\frac{1}{2}\right)\right\rbrace \)",
       r"\(2\left\lbrace 3f(1) + 2f\left(\frac{1}{2}\right)\right\rbrace \)", r"\(\frac{1}{6}\left\lbrace f(0) + f(1) + 4f\left(\frac{1}{2}\right)\right\rbrace \)"),
  ["D"],
  p(r"\(\displaystyle\int_0^1 (a + bx + cx^2)\,dx = \left(ax + \frac{bx^2}{2} + \frac{cx^3}{3}\right)_0^1 = a + \frac{b}{2} + \frac{c}{3}\)",
    r"\(f(1) = a + b + c\)",
    r"\(f(0) = a\)",
    r"\(f\left(\frac{1}{2}\right) = a + \frac{b}{2} + \frac{c}{4}\)",
    r"Now, \(\frac{1}{6}\left[f(0) + f(1) + 4f\left(\frac{1}{2}\right)\right] = \frac{1}{6}(6a + 3b + 2c) = a + \frac{b}{2} + \frac{c}{3}\)"))

q(19, "Straight Lines",
  p(r"Let C be the centroid of the triangle with vertices (3, -1), (1, 3) and (2, 4). Let P be the point of intersection of the lines \(x + 3y - 1 = 0\) and \(3x - y + 1 = 0\). Then the line passing through the points C and P also passes through the point :"),
  opts("(-9, -6)", "(9, 7)", "(-9, -7)", "(7, 6)"),
  ["A"],
  p(r"Centroid \(D\left(\frac{3 + 1 + 2}{3}, \frac{-1 + 3 + 4}{3}\right) \equiv (2, 2)\)",
    r"Point of intersection of lines \(x + 3y - 1 = 0\) and \(3x - y + 1 = 0\) is \(P\left(-\frac{1}{5}, \frac{2}{5}\right)\)",
    r"So, equation of line DP is \(8x - 11y + 6 = 0\)",
    r"Point (-9, -6) satisfy this equation."))

q(20, "Sequences and Series",
  p(r"The product \(2^{\frac{1}{4}} \cdot 4^{\frac{1}{16}} \cdot 8^{\frac{1}{48}} \cdot 16^{\frac{1}{128}} \ldots\) to \(\infty\) is equal to :"),
  opts(r"\(2^{1/2}\)", "2", "1", r"\(2^{1/4}\)"),
  ["A"],
  p(r"\(2^{\frac{1}{4}} \cdot 4^{\frac{1}{16}} \cdot 8^{\frac{1}{48}} \cdot 16^{\frac{1}{128}} \ldots\)",
    r"\(= 2^{\frac{1}{4} + \frac{2}{16} + \frac{3}{48} + \cdots\infty}\)",
    r"\(= 2^{\frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \cdots\infty}\)",
    r"\(= 2^{\left(\frac{1/4}{1 - (1/2)}\right)} = 2^{1/2}\)"))

q(21, "Vector Algebra",
  p(r"The projection of the line segment joining the points (1, -1, 3) and (2, -4, 11) on the line joining the points (-1, 2, 3) and (3, -2, 10) is _____"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"Let A (1, -1, 3), B(2, -4, 11), C (-1, 2, 3) & D (3, -2, 10)",
    r"\(\overrightarrow{AB} = \hat{i} - 3\hat{j} + 8\hat{k}\)",
    r"\(\overrightarrow{CD} = 4\hat{i} - 4\hat{j} + 7\hat{k}\)",
    r"Projection of \(\overrightarrow{AB}\) on \(\overrightarrow{CD} = \frac{\overrightarrow{AB} \cdot \overrightarrow{CD}}{|\overrightarrow{CD}|} = \frac{4 + 12 + 56}{\sqrt{16 + 16 + 49}} = \frac{72}{9} = 8\)"))

at(30)

q(22, "Differential Equations",
  p(r"If for \(x \ge 0\), \(y = y(x)\) is the solution of the differential equation, \((x + 1)dy = ((x + 1)^2 + y - 3)\,dx\), \(y(2) = 0\), then \(y(3)\) is equal to _____"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\((1 + x)\frac{dy}{dx} - y = (1 + x)^2 - 3\)",
    r"\(\Rightarrow \frac{dy}{dx} - \frac{y}{1 + x} = (1 + x) - \frac{3}{1 + x}\)",
    r"I.F. \(= e^{-\int \frac{1}{1 + x}dx} = \frac{1}{1 + x}\)",
    r"\(\therefore\) solution is \(y\left(\frac{1}{1 + x}\right) = \displaystyle\int \left((1 + x) - \frac{3}{1 + x}\right)\frac{1}{1 + x}\,dx\)",
    r"\(\frac{y}{1 + x} = x + \frac{3}{1 + x} + c\)",
    r"Put \(x = 2,\ y = 0 \Rightarrow c = -3\)",
    r"\(\Rightarrow \frac{y}{1 + x} = x + \frac{3}{1 + x} - 3\)",
    r"Put \(x = 3 \Rightarrow \frac{y}{4} = 3 + \frac{3}{4} - 3 \Rightarrow y = 3\)"))

q(23, "Binomial Theorem",
  p(r"The coefficient of \(x^4\) in the expansion of \((1 + x + x^2)^{10}\) is _____"),
  [],
  {"value": 615, "tolerance": 0},
  p(r"General term \(= \frac{10!}{\alpha!\,\beta!\,\gamma!}x^{\beta + 2\gamma}\)",
    r"For coeff. of \(x^4 \Rightarrow \beta + 2\gamma = 4\) \(\qquad (\alpha + \beta + \gamma = n)\)",
    r"\(\gamma = 0, \beta = 4, \alpha = 6 \Rightarrow \frac{10!}{6!\,4!\,0!} = 210\)",
    r"\(\gamma = 1, \beta = 2, \alpha = 7 \Rightarrow \frac{10!}{7!\,2!\,1!} = 360\)",
    r"\(\gamma = 2, \beta = 0, \alpha = 8 \Rightarrow \frac{10!}{8!\,0!\,2!} = 45\)",
    r"Total \(= 615\)"))

q(24, "Trigonometric Functions",
  p(r"The number of distinct solutions of the equation, \(\log_{1/2}|\sin x| = 2 - \log_{1/2}|\cos x|\) in the interval \([0, 2\pi]\), is _____"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\log_{1/2}|\sin x| + \log_{1/2}|\cos x| = 2\)",
    r"\(\Rightarrow \log_{1/2}|\sin x||\cos x| = 2\)",
    r"\(\Rightarrow |\sin x||\cos x| = \left(\frac{1}{2}\right)^2\)",
    r"\(\Rightarrow |\sin 2x| = \frac{1}{2}\)",
    img(24, 31, (185, 235, 640, 420), "graph of the absolute value of sin 2x on 0 to 2 pi, four arches, cut by the horizontal line y equals 1/2 at 8 points"),
    r"8 solutions"))

at(31)

q(25, "Vector Algebra",
  p(r"If the vectors, \(\vec{p} = (a + 1)\hat{i} + a\hat{j} + a\hat{k}\), \(\vec{q} = a\hat{i} + (a + 1)\hat{j} + a\hat{k}\) and \(\vec{r} = a\hat{i} + a\hat{j} + (a + 1)\hat{k}\) (\(a \in R\)) are coplanar and \(3(\vec{p} \cdot \vec{q})^2 - \lambda|\vec{r} \times \vec{q}|^2 = 0\), then the value of \(\lambda\) is _____"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\begin{vmatrix} a + 1 & a & a \\ a & a + 1 & a \\ a & a & a + 1 \end{vmatrix} = 0\)",
    r"\(\Rightarrow (a + 1) + a + a = 0\)",
    r"\(\Rightarrow a = -\frac{1}{3}\)",
    r"\(\vec{p} = \frac{2}{3}\hat{i} - \frac{1}{3}\hat{j} - \frac{1}{3}\hat{k}\)",
    r"\(\vec{q} = -\frac{1}{3}\hat{i} + \frac{2}{3}\hat{j} - \frac{1}{3}\hat{k}\)",
    r"\(\vec{r} = -\frac{1}{3}\hat{i} - \frac{1}{3}\hat{j} + \frac{2}{3}\hat{k}\)",
    r"\(\vec{p} \cdot \vec{q} = \frac{1}{9}(-2 - 2 + 1) = -\frac{1}{3}\)",
    r"\(\vec{r} \times \vec{q} = \frac{1}{9}\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -1 & -1 & 2 \\ -1 & 2 & -1 \end{vmatrix}\)",
    r"\(= \frac{1}{9}(3\hat{i} + 3\hat{j} + 3\hat{k}) = \frac{\hat{i} + \hat{j} + \hat{k}}{3}\)",
    r"\(|\vec{r} \times \vec{q}|^2 = \frac{1}{3}\)",
    r"\(\Rightarrow 3(\vec{p} \cdot \vec{q})^2 - \lambda|\vec{r} \times \vec{q}|^2 = 0\)",
    r"\(\Rightarrow 3\left(\frac{1}{9}\right) - \lambda\left(\frac{1}{3}\right) = 0\)",
    r"\(\Rightarrow \lambda = 1\)"))

paper.save()
