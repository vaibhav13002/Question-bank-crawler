"""26 Feb 2021 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-26-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Application of Derivatives",
  p(r"The maximum slope of the curve \(y = \frac{1}{2}x^4 - 5x^3 + 18x^2 - 19x\) occurs at the point:"),
  opts(r"\(\left(3, \frac{21}{2}\right)\)", r"\((2, 2)\)", r"\((0, 0)\)", r"\((2, 9)\)"),
  ["B"],
  p(r"\(y' = 2x^3 - 15x^2 + 36x - 19\)",
    r"\(y'' = 6x^2 - 30x + 36\)",
    r"\(= 6(x - 2)(x - 3)\)",
    r"\(y'' = 0 \Rightarrow x = 2,\ x = 3\)",
    r"\(\because\ y''' = 12x - 30\)",
    r"\(y'''(2) \lt 0 \rightarrow\) maximum",
    r"\(y'''(3) \gt 0\)",
    r"so, at \(x = 2\), \(\frac{dy}{dx}\) is maximum",
    r"at \(x = 2 \Rightarrow y = 2\)",
    r"\(\therefore\ (x, y) = (2, 2)\)"))

q(2, "Inverse Trigonometric Functions",
  p(r"If \(\frac{\sin^{-1}x}{a} = \frac{\cos^{-1}x}{b} = \frac{\tan^{-1}y}{c}\); \(0 \lt x \lt 1\), then the value of \(\cos\left(\frac{\pi c}{a + b}\right)\) is :"),
  opts(r"\(\frac{1 - y^2}{1 + y^2}\)", r"\(\frac{1 - y^2}{2y}\)", r"\(\frac{1 - y^2}{y\sqrt{y}}\)", r"\(1 - y^2\)"),
  ["A"],
  p(r"Let \(\sin^{-1}x = \theta\)",
    r"\(\cos^{-1}x = \frac{\pi}{2} - \theta\),",
    r"Now \(\frac{\theta}{a} = \frac{\frac{\pi}{2} - \theta}{b} = \frac{\tan^{-1}y}{c}\)",
    r"\(\because\ \frac{\theta}{a} = \frac{\frac{\pi}{2} - \theta}{b}\)",
    r"\(\Rightarrow b\theta = \frac{a\pi}{2} - a\theta\)",
    r"\(a + b = \frac{a\pi}{2\theta}\)",
    r"Now \(\cos\left(\frac{\pi c}{a + b}\right) = \cos\left(\frac{\pi c}{a\pi} \times 2\theta\right)\)",
    r"\(= \cos\left(\frac{2c}{a}\theta\right)\)",
    r"\(\because\ \frac{\theta}{a} = \frac{\tan^{-1}y}{c} \Rightarrow \frac{c\theta}{a} = \tan^{-1}y\)",
    r"\(\Rightarrow \cos(2\tan^{-1}y) = \frac{1 - y^2}{1 + y^2}\)"))

at(3)

q(3, "Integrals",
  p(r"The value of \(\int_{-\pi/2}^{\pi/2} \frac{\cos^2 x}{1 + 3^x}\,dx\) is:"),
  opts(r"\(\frac{\pi}{2}\)", r"\(4\pi\)", r"\(2\pi\)", r"\(\frac{\pi}{4}\)"),
  ["D"],
  p(r"\(I = \int_{-\pi/2}^{\pi/2}\left(\frac{\cos^2 x}{1 + 3^x}\right)dx\) &nbsp; (using property \(\int_{-a}^{a} f(x)dx = \int_0^a (f(x) + f(-x))dx\))",
    r"\(I = \int_0^{\pi/2} \cos^2 x\,dx\)",
    r"\(I = \int_0^{\pi/2}\left(\frac{1 + \cos 2x}{2}\right)dx = \frac{\pi}{4}\)"))

q(4, "Permutations and Combinations",
  p(r"The number of seven digit integers with sum of the digits equal to 10 and formed by using the digits 1, 2 and 3 only is:"),
  opts("42", "35", "82", "77"),
  ["D"],
  p("There are two possibilities",
    "Case-I",
    r"1, 1, 1, 1, 1, 2, 3 \(= \frac{7!}{5!} = 42\)",
    "Case -II",
    r"1, 1, 1, 1, 2, 2, 2 \(= \frac{7!}{4!\,3!} = 35\)",
    "Total &nbsp; 42 + 35 = 77"))

at(4)

q(5, "Continuity and Differentiability",
  p(r"Let f be any function defined on R and let its satisfy the condition:",
    r"\(|f(x) - f(y)| \le |(x - y)^2|,\ \forall (x, y) \in R\)",
    r"If \(f(0) = 1\), then :"),
  opts(r"\(f(x) \gt 0,\ \forall x \in R\)", r"\(f(x)\) can take any value in R", r"\(f(x) \lt 0,\ \forall x \in R\)", r"\(f(x) = 0,\ \forall x \in R\)"),
  ["A"],
  p(r"\(\left|\frac{f(x) - f(y)}{(x - y)}\right| \le |x - y|\)",
    r"\(\Rightarrow x - y = h \Rightarrow x = y + h\)",
    r"\(\lim_{h \to 0}\left|\frac{f(y + h) - f(y)}{h}\right| \le 0\)",
    r"\(\Rightarrow |f'(y)| \le 0 \Rightarrow f'(y) = 0\)",
    r"\(\Rightarrow f(y) = c\) (constant) but \(f(0) = 1\)",
    r"\(\Rightarrow f(x) = 1\)"))

q(6, "Three Dimensional Geometry",
  p(r"Consider the three planes",
    r"\(P_1 : 3x + 15y + 21z = 9\)",
    r"\(P_2 : x - 3y - z = 5\), and",
    r"\(P_3 : 2x + 10y + 14z = 5\)",
    r"Then, which one of the following is true?"),
  opts(r"\(P_1, P_2\), and \(P_3\) all are parallel.", r"\(P_1\) and \(P_3\) are parallel.", r"\(P_2\) and \(P_3\) are parallel.", r"\(P_1\) and \(P_2\) are parallel."),
  ["B"],
  p(r"If planes \(a_1x + b_1y + c_1z + d_1 = 0\) and \(a_2x + b_2y + c_2z + d_2 = 0\) are parallel then",
    r"\(\frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2}\)",
    r"so plane \(P_1\) and \(P_3\) are parallel"))

at(5)

q(7, "Probability",
  p(r"A fair coin is tossed a fixed number of times. If the probability of getting 7 heads is equal to probability of getting 9 heads, then the probability of getting 2 heads is :"),
  opts(r"\(\frac{15}{2^{13}}\)", r"\(\frac{15}{2^{14}}\)", r"\(\frac{15}{2^{8}}\)", r"\(\frac{15}{2^{12}}\)"),
  ["A"],
  p(r"If coin is tossed n times then",
    r"\({}^nC_7\left(\frac{1}{2}\right)^7\left(\frac{1}{2}\right)^{n-7} = {}^nC_9\left(\frac{1}{2}\right)^9\left(\frac{1}{2}\right)^{n-9}\)",
    r"\({}^nC_7\left(\frac{1}{2}\right)^n = {}^nC_9\left(\frac{1}{2}\right)^n \Rightarrow {}^nC_7 = {}^nC_9 \Rightarrow n = 16\)",
    r"P (2 heads) \(= {}^{16}C_2\left(\frac{1}{2}\right)^{14}\left(\frac{1}{2}\right)^2 = \frac{15}{2^{13}}\)"))

q(8, "Vector Algebra",
  p(r"If \(\vec{a}\) and \(\vec{b}\) are perpendicular, then \(\vec{a} \times (\vec{a} \times (\vec{a} \times (\vec{a} \times \vec{b})))\) is equal to :"),
  opts(r"\(\vec{0}\)", r"\(|\vec{a}|^4\,\vec{b}\)", r"\(\vec{a} \times \vec{b}\)", r"\(\frac{1}{2}|\vec{a}|^4\,\vec{b}\)"),
  ["B"],
  p(r"\(\vec{a} \times (\vec{a} \times \vec{b})\)",
    r"\(= (\vec{a} \cdot \vec{b})\,\vec{a} - |\vec{a}|^2\,\vec{b}\)",
    r"\(= -|\vec{a}|^2\,\vec{b}\)",
    r"\(\vec{a} \times (\vec{a} \times (\vec{a} \times (\vec{a} \times \vec{b}))) = -\vec{a} \times (\vec{a} \times (|\vec{a}|^2\,\vec{b})) = -|\vec{a}|^2(\vec{a} \times (\vec{a} \times \vec{b}))\)",
    r"\(= -|\vec{a}|^2(-|\vec{a}|^2\,\vec{b}) = |\vec{a}|^4\,\vec{b}\)"))

q(9, "Sequences and Series",
  p(r"In an increasing geometric series, the sum of the second and the sixth term is \(\frac{25}{2}\) and the product of the third and fifth term is 25. then the sum of \(4^{th}\), \(6^{th}\) and \(8^{th}\) terms is equal to :"),
  opts("32", "30", "35", "26"),
  ["C"],
  p(r"\(t_2 + t_6 = \frac{25}{2} \Rightarrow ar(1 + r^4) = \frac{25}{2}\) ......(1)",
    r"\(t_3 \cdot t_5 = 25\)",
    r"\(ar^2 \cdot ar^4 = 25\)",
    r"\(a^2r^6 = 25\)",
    r"\(ar^3 = 5\) ......(2)",
    "using equation (1) and (2)",
    r"\(\frac{ar^3}{ar(1 + r^4)} = \frac{2}{5}\)",
    r"\(5r^2 = 2 + 2r^4\)",
    r"\(2r^4 - 5r^2 + 2 = 0\)",
    r"\(\Rightarrow r^2 = 2,\ \frac{1}{2}\),",
    r"\(r^2 = 2\) &nbsp; \(\left[\because\ r^2 = \frac{1}{2}\right.\) rejected (because of increasing GP)\(\left.\right]\)",
    r"\(t_4 + t_6 + t_8 = ar^3 + ar^5 + ar^7\)",
    r"\(= ar^3(1 + r^2 + r^4) = 5(1 + 2 + 4) = 35\) Ans."))

at(6)

q(10, "Integrals",
  p(r"The value of \(\sum_{n=1}^{100}\int_{n-1}^{n} e^{x - [x]}\,dx\), where \([x]\) is the greatest integer \(\le x\), is :"),
  opts(r"\(100(e - 1)\)", r"\(100e\)", r"\(100(1 - e)\)", r"\(100(1 + e)\)"),
  ["A"],
  p(r"\(= \int_0^{100} e^{\{x\}}dx = 100\int_0^1 e^{\{x\}}dx = 100\int_0^1 e^x dx = 100(e - 1)\) Ans."))

q(11, "Relations and Functions",
  p(r"Let \(R = \{(P, Q) \mid P\) and \(Q\) are at the same distance from the origin\(\}\) be a relation, then the equivalence class of \((1, -1)\) is the set:"),
  opts(r"\(S = \{(x, y) \mid x^2 + y^2 = \sqrt{2}\}\)", r"\(S = \{(x, y) \mid x^2 + y^2 = 2\}\)", r"\(S = \{(x, y) \mid x^2 + y^2 = 4\}\)", r"\(S = \{(x, y) \mid x^2 + y^2 = 1\}\)"),
  ["B"],
  p(r"The points which are equivalent to \((1, -1)\) are \((1, 1),\ (-1, 1),\ (-1, -1)\)",
    r"so the equivalence class of \((1, -1)\) is the set \(x^2 + y^2 = 2\)",
    r"\(\Rightarrow S = \{(x, y) \mid x^2 + y^2 = 2\}\)"))

at(7)

q(12, "Conic Sections",
  p(r"In the circle given below, let OA = 1 unit, OB = 13 unit and PQ \(\perp\) OB. Then the area of the triangle PQB (in square units) is :",
    img(12, 7, (165, 275, 400, 475), "A circle with centre on the x-axis at A, with O the origin at the left, B the rightmost point of the circle on the x-axis, and P (above the x-axis) and Q (below the x-axis) points on the circle joined to each other and to B, forming triangle PQB; PQ crosses the x-axis at A")),
  opts(r"\(26\sqrt{3}\)", r"\(24\sqrt{3}\)", r"\(26\sqrt{2}\)", r"\(24\sqrt{2}\)"),
  ["B"],
  p(r"Now OB = 13, OA = 1, OB \(\perp\) PQ",
    r"OA.AB = AP.AQ (but AP = AQ)",
    r"\(\Rightarrow AP = 2\sqrt{3}\)",
    r"Area of \(\triangle PQB = AP.AB = 24\sqrt{3}\)"))

q(13, "Matrices",
  p(r"Let A be a symmetric matrix of order 2 with integer entries. If the sum of the diagonal elements of \(A^2\) is 1, then the possible number of such matrices is :"),
  opts("4", "1", "6", "12"),
  ["A"],
  p(r"\(A = \begin{bmatrix} a & b \\ b & c \end{bmatrix} \Rightarrow A^2 = \begin{bmatrix} a & b \\ b & c \end{bmatrix}\begin{bmatrix} a & b \\ b & c \end{bmatrix}\)",
    r"\(= \begin{bmatrix} a^2 + b^2 & ab + bc \\ ab + bc & b^2 + c^2 \end{bmatrix}\)",
    r"Sum of diagonal elements \(a^2 + 2b^2 + c^2 = 1\) (where \(a, b, c \in I\))",
    r"\(\Rightarrow\) case - I",
    r"\(a = \pm 1,\ b = 0,\ c = 0\)",
    "case -II",
    r"\(a = 0,\ b = 0,\ c = \pm 1\)",
    "There total four such matrices are possible"))

at(8)

q(14, "Sequences and Series",
  p(r"The sum of the infinite series \(1 + \frac{2}{3} + \frac{7}{3^2} + \frac{12}{3^3} + \frac{17}{3^4} + \frac{22}{3^5} + \ldots\) is equal to :"),
  opts(r"\(\frac{15}{4}\)", r"\(\frac{11}{4}\)", r"\(\frac{13}{4}\)", r"\(\frac{9}{4}\)"),
  ["C"],
  p(r"\(S = 1 + \frac{2}{3} + \frac{7}{3^2} + \frac{12}{3^3} + \ldots\) ......(i)",
    r"\(\frac{S}{3} = \frac{1}{3} + \frac{2}{3^2} + \frac{7}{3^3} + \ldots\) ......(ii)",
    "Adding (i) and (ii)",
    r"\(\frac{2S}{3} = 1 + \frac{1}{3} + \frac{5}{3^2} + \frac{5}{3^3} + \ldots\)",
    r"\(\frac{2S}{3} = \frac{4}{3} + 5\left(\frac{\frac{1}{3^2}}{1 - \frac{1}{3}}\right)\)",
    r"\(\frac{2S}{3} = \frac{4}{3} + 5\left(\frac{\frac{1}{3^2}}{\frac{2}{3}}\right) \Rightarrow S = \frac{13}{4}\)"))

q(15, "Three Dimensional Geometry",
  p(r"If \((1, 5, 35)\), \((7, 5, 5)\), \((1, \lambda, 7)\) and \((2\lambda, 1, 2)\) are coplanar, then the sum of all possible values of \(\lambda\) is :"),
  opts(r"\(\frac{39}{5}\)", r"\(\frac{44}{5}\)", r"\(-\frac{39}{5}\)", r"\(-\frac{44}{5}\)"),
  ["B"],
  p(r"\(\begin{vmatrix} 7 - 1 & 5 - 5 & 5 - 35 \\ 7 - 1 & 5 - \lambda & 5 - 7 \\ 7 - 2\lambda & 5 - 1 & 5 - 2 \end{vmatrix} = 0 \Rightarrow \begin{vmatrix} 6 & 0 & -30 \\ 6 & 5 - \lambda & -2 \\ 7 - 2\lambda & 4 & 3 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 6(15 - 3\lambda + 8) - 30(24 - 2\lambda^2 + 17\lambda - 35) = 0\)",
    r"\(60\lambda^2 - 528\lambda + 468 = 0\)",
    r"\(\lambda_1 + \lambda_2 = \frac{528}{60} = \frac{44}{5}\)"))

at(9)

q(16, "Limits and Derivatives",
  p(r"The value of \(\lim_{h \to 0} 2\left\{\frac{\sqrt{3}\sin\left(\frac{\pi}{6} + h\right) - \cos\left(\frac{\pi}{6} + h\right)}{\sqrt{3}h\left(\sqrt{3}\cosh - \sinh\right)}\right\}\) is :"),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{4}{3}\)", r"\(\frac{3}{4}\)", r"\(\frac{2}{\sqrt{3}}\)"),
  ["B"],
  p(r"\(\lim_{h \to 0} \frac{2 \times 2\left(\frac{\sqrt{3}}{2}\sin\left(\frac{\pi}{6} + h\right) - \frac{1}{2}\cos\left(\frac{\pi}{6} + h\right)\right)}{\sqrt{3}h\left(\sqrt{3}\cosh - \sinh\right)}\)",
    r"\(= \lim_{h \to 0} \frac{4\left(\sin\left(\frac{\pi}{6} + h\right)\cos\frac{\pi}{6} - \sin\frac{\pi}{6}\cos\left(\frac{\pi}{6} + h\right)\right)}{\sqrt{3}h\left(\sqrt{3}\cosh - \sinh\right)}\)",
    r"\(= \lim_{h \to 0} \frac{4}{\sqrt{3}}\,\frac{\sinh}{h\left(\sqrt{3}\cosh - \sinh\right)}\)",
    r"\(= \frac{4}{\sqrt{3} \times \sqrt{3}} = \frac{4}{3}\)"))

q(17, "Differential Equations",
  p(r"The rate of growth of bacteria in a culture is proportional to the number of bacteria present and the bacteria count is 1000 at initial time t = 0. The number of bacteria is increased by 20% in 2 hours. If the population of bacteria is 2000 after \(\frac{k}{\log_e\left(\frac{6}{5}\right)}\) hours, then \(\left(\frac{k}{\log_e 2}\right)^2\) is equal to"),
  opts("8", "16", "4", "2"),
  ["C"],
  p(r"\(\frac{dN}{dt} = CN\)",
    r"\(\int_{1000}^{1200}\frac{dN}{N} = \int_0^2 C\,dt\)",
    r"\((\ln N)_{1000}^{1200} = C(t)_0^2\)",
    r"\(\ln\frac{1200}{1000} = 2C\)",
    r"\(C = \frac{1}{2}\ln\left(\frac{6}{5}\right)\)",
    r"\(\therefore\ \int_{1000}^{2000}\frac{dN}{N} = \int_0^t c\,dt\)",
    r"\((\ln N)_{1000}^{2000} = c(t)\)",
    r"\(\because\ c = \frac{1}{2}\ln\left(\frac{6}{5}\right)\)",
    r"\(\Rightarrow \ln 2 = \frac{1}{2}\ln\left(\frac{6}{5}\right)(t) \Rightarrow t = \frac{\ln 4}{\ln\left(\frac{6}{5}\right)} \Rightarrow k = \ln 4\)",
    r"\(\therefore\ \left(\frac{k}{\ln 2}\right)^2 = \left(\frac{\ln 4}{\ln 2}\right)^2 = 4\)"))

at(10)

q(18, "Determinants",
  p(r"The value of \(\begin{vmatrix} (a + 1)(a + 2) & a + 2 & 1 \\ (a + 2)(a + 3) & a + 3 & 1 \\ (a + 3)(a + 4) & a + 4 & 1 \end{vmatrix}\) is :"),
  opts(r"\((a + 1)(a + 2)(a + 3)\)", "0", "-2", r"\((a + 2)(a + 3)(a + 4)\)"),
  ["C"],
  p(r"\(R_2 \to R_2 - R_1,\ R_3 \to R_3 - R_1\)",
    r"\(\begin{vmatrix} (a + 1)(a + 2) & a + 2 & 1 \\ 2(a + 2) & 1 & 0 \\ (a + 3)(a + 4) - (a + 1)(a + 2) & 2 & 0 \end{vmatrix}\)",
    r"\(2(a + 2) \times 2 - \{(a + 3)(a + 4) - (a + 1)(a + 2)\}\)",
    r"\(4(a + 2) - \{a^2 + 7a + 12 - (a^2 + 3a + 2)\}\)",
    r"\(4a + 8 - (4a + 10)\)",
    r"\(4a + 8 - 4a - 10\)",
    r"\(= -2\)"))

at(11)

q(19, "Binomial Theorem",
  p(r"The maximum value of the term independent of 't' in the expansion of \(\left(tx^{1/5} + \frac{(1 - x)^{1/10}}{t}\right)^{10}\) where \(x \in (0, 1)\) is"),
  opts(r"\(\frac{10!}{\sqrt{3}(5!)^2}\)", r"\(\frac{10!}{3(5!)^2}\)", r"\(\frac{2}{3\sqrt{3}}\,\frac{10!}{(5!)^2}\)", r"\(\frac{2}{3}\,\frac{10!}{(5!)^2}\)"),
  ["C"],
  p(r"\(T_{r+1} = {}^{10}C_r\,(tx^{1/5})^{10-r}\left[\frac{(1 - x)^{1/10}}{t}\right]^r\)",
    r"\(= {}^{10}C_r\,\frac{t^{10-r}}{t^r}\left(x^{\frac{10-r}{5}}\right)(1 - x)^{r/10}\)",
    r"For the term Independent of t",
    r"So &nbsp; \(10 - 2r = 0\)",
    r"\(r = 5\) &nbsp; \(\therefore\ T_6\) will be independent of t",
    r"So \(T_6 = {}^{10}C_5\ x\,(1 - x)^{1/2}\)",
    r"Now let \(f(x) = x(1 - x)^{1/2}\)",
    r"\(f'(x) = 0 \Rightarrow (1 - x)^{1/2} - \frac{1}{2}\frac{x}{\sqrt{1 - x}} \Rightarrow x = \frac{2}{3}\)",
    r"\(\therefore\) greatest value of term which is independent to 't'",
    r"\(T_6 = {}^{10}C_5\left(\frac{2}{3}\right)\left(1 - \frac{2}{3}\right)^{1/2} \Rightarrow T_6 = \frac{2}{3\sqrt{3}}\,\frac{10!}{(5!)^2}\)"))

q(20, "Straight Lines",
  p(r"The intersection of three lines \(x - y = 0\), \(x + 2y = 3\) and \(2x + y = 6\) is a :"),
  opts("None of the above", "Isosceles triangle", "Right angled triangle", "Equilateral triangle"),
  ["B"],
  p(img(20, 12, (160, 115, 490, 370), "Triangle ABC with A(3, 0) at the top, B(1, 1) at the bottom left and C(2, 2) at the bottom right; side AB is the line x + 2y = 3, side AC is the line 2x + y = 6 and side BC is the line x = y"),
    r"\(AB = \sqrt{5}\); \(BC = \sqrt{2}\); \(AC = \sqrt{5}\)",
    r"\(AB = AC\)",
    r"\(\Rightarrow\) Triangle is isosceles"))

at(12)

q(21, "Differential Equations",
  p(r"The difference between degree and order of a differential equation that represents the family of curves given by \(y^2 = a\left(x + \frac{\sqrt{a}}{2}\right)\), \(a \gt 0\) is _______"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(2yy' = a \Rightarrow y^2 = 2xy\left(\frac{dy}{dx}\right) + \frac{1}{2}\left[2y\left(\frac{dy}{dx}\right)\right]^{3/2}\)",
    r"\(\sqrt{2}\left[y\left(\frac{dy}{dx}\right)\right]^{3/2} = y^2 - 2xy\left(\frac{dy}{dx}\right)\)",
    r"\(2\left[y\left(\frac{dy}{dx}\right)\right]^3 = \left[y^2 - 2xy\left(\frac{dy}{dx}\right)\right]^2\)",
    r"\(\Rightarrow\) degree = 3, order = 1",
    r"degree \(-\) order = 3 \(-\) 1 = 2"))

q(22, "Integrals",
  p(r"The value of integral \(\int_0^{\pi}|\sin 2x|\,dx\) is _______."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\int_0^{\pi}|\sin 2x|\,dx = 2\int_0^{\pi/2}\sin 2x\,dx\) (using property \(\int_0^{2a} f(x)dx = 2\int_0^a f(x)dx\), where \(f(2a - x) = f(x)\))",
    r"\(= (-\cos 2x)_0^{\pi/2} = 2\)"))

at(13)

q(23, "Complex Numbers and Quadratic Equations",
  p(r"The number of solutions of the equation \(\log_4(x - 1) = \log_2(x - 3)\) is _______"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\frac{1}{2}\log_2(x - 1) = \log_2(x - 3)\)",
    r"\(\Rightarrow (x - 1) = (x - 3)^2 \Rightarrow x^2 - 7x + 10 = 0 \Rightarrow (x - 5)(x - 2) = 0\)",
    r"\(x = 2, 5\)",
    r"at \(x = 2\), given equation is not defined",
    "So number of solution is 1."))

q(24, "Trigonometric Functions",
  p(r"The number of integral values of 'k' for which the equation \(3\sin x + 4\cos x = k + 1\) has a solution, \(k \in R\) is _______"),
  [],
  {"value": 11, "tolerance": 0},
  p(r"\(-5 \le 3\sin x + 4\cos x \le 5\)",
    r"\(-5 \le k + 1 \le 5\)",
    r"\(-6 \le k \le 4\)",
    r"\(k = -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4\)",
    r"\(\Rightarrow\) 11 integral values of k"))

q(25, "Application of Integrals",
  p(r"The area bounded by the lines \(y = ||x - 1| - 2|\) is _______."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(25, 13, (165, 960, 445, 1145), "Graph of y = ||x - 1| - 2|: a W-shaped curve touching the x-axis at (-1, 0) and (3, 0), with a peak at (1, 2) between them; the triangle under the peak above the x-axis has base from (-1, 0) to (3, 0) and height 2"),
    r"\(\Delta = \frac{1}{2} \times 4 \times 2 = 4\) sq. unit"),
  note="The printed answer is '4 sq.unit'; the question as printed does not say which region is meant (the solution takes the triangle between the curve and the x-axis).")

at(14)

q(26, "Three Dimensional Geometry",
  p(r"Let \((\lambda, 2, 1)\) be a point on the plane which passes through the point \((4, -2, 2)\). If the plane is perpendicular to the line joining the points \((-2, -21, 29)\) and \((-1, -16, 23)\), then \(\left(\frac{\lambda}{11}\right)^2 - \frac{4\lambda}{11} - 4\) is equal to _______."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"direction ratios of line joining = 1, 5, \(-6\)",
    r"Equation of plane \(\rightarrow\ 1(x - 4) + 5(y + 2) - 6(z - 2) = 0\)",
    r"Plane passing through \((\lambda, 2, 1)\)",
    r"\(\Rightarrow \lambda - 4 + 5(2 + 2) - 6(1 - 2) = 0\)",
    r"\(\lambda = -22\)",
    r"\(\left(\frac{\lambda}{11}\right)^2 - \frac{4\lambda}{11} - 4 \Rightarrow 4 + 8 - 4 = 8\) Ans"))

q(27, "Trigonometric Functions",
  p(r"If \(\sqrt{3}(\cos^2 x) = (\sqrt{3} - 1)\cos x + 1\), the number of solutions of the given equation when \(x \in \left[0, \frac{\pi}{2}\right]\) is _______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\sqrt{3}\cos^2 x - (\sqrt{3} - 1)\cos x - 1 = 0\)",
    r"\(\sqrt{3}\cos^2 x - \sqrt{3}\cos x + \cos x - 1 = 0\)",
    r"\((\sqrt{3}\cos x + 1)(\cos x - 1) = 0\)",
    r"\(\cos x = \frac{-1}{\sqrt{3}},\ 1\)",
    r"\(\cos x = 1 \Rightarrow x = 0\)",
    "Number of solution is 1"))

q(28, "Binomial Theorem",
  p(r"Let m, \(n \in N\) and gcd \((2, n) = 1\). If \(30\binom{30}{0} + 29\binom{30}{1} + \ldots + 2\binom{30}{28} + 1\binom{30}{29} = n \cdot 2^m\), then \(n + m\) is equal to _______ (here \(\binom{n}{k} = {}^nC_k\))"),
  [],
  {"value": 45, "tolerance": 0},
  p(r"\((1 + x)^{30} = {}^{30}C_0 + {}^{30}C_1 x + {}^{30}C_2 x^2 + {}^{30}C_3 x^3 + \ldots + {}^{30}C_{30}x^{30}\)",
    "Differentiate w.r.t x",
    r"\(\Rightarrow 30(1 + x)^{29} = {}^{30}C_1 + {}^{30}C_2 \cdot 2x + \ldots + 30 \cdot {}^{30}C_{30}x^{29}\)",
    "Put x = 1",
    r"\(\Rightarrow 30 \times 2^{29} = {}^{30}C_1 + {}^{30}C_2 \cdot 2 + \ldots + 30 \cdot {}^{30}C_{30}\)",
    r"\(\Rightarrow 15 \times 2^{30} = 30 \cdot {}^{30}C_0 + 29 \cdot {}^{30}C_1 + \ldots + 1 \cdot {}^{30}C_{29}\)",
    r"so \(n = 15\)",
    r"\(m = 30\) because gcd \((15, 2) = 1\)",
    r"so \((n + m) = 15 + 30 = 45\)"))

at(15)

q(29, "Complex Numbers and Quadratic Equations",
  p(r"The sum of \(162^{th}\) power of the roots of the equation \(x^3 - 2x^2 + 2x - 1 = 0\) is _______"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(x^3 - 2x^2 + 2x - 1 = 0\)",
    r"\((x - 1)(x^2 - x + 1) = 0\)",
    r"\(x = 1,\ x = -\omega,\ x = -\omega^2\)",
    r"\(1^{162} + (-\omega)^{162} + (-\omega^2)^{162}\)",
    r"\(1 + \omega^{162} + \omega^{324}\)",
    r"\(1 + 1 + 1 = 3\)"))

q(30, "Differential Equations",
  p(r"If \(y = y(x)\) is the solution of the equation \(e^{\sin y}\cos y\,\frac{dy}{dx} + e^{\sin y}\cos x = \cos x\), \(y(0) = 0\): then \(1 + y\left(\frac{\pi}{6}\right) + \frac{\sqrt{3}}{2}\,y\left(\frac{\pi}{3}\right) + \frac{1}{\sqrt{2}}\,y\left(\frac{\pi}{4}\right)\) is equal to _______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(e^{\sin y}\cos y\,\frac{dy}{dx} + e^{\sin y}\cos x = \cos x\)",
    r"Let \(e^{\sin y} = t \Rightarrow e^{\sin y}\cos y\,\frac{dy}{dx} = \frac{dt}{dx}\)",
    r"\(\Rightarrow \frac{dt}{dx} + t\cos x = \cos x\)",
    r"I.F \(= e^{\int \cos x\,dx} = e^{\sin x}\)",
    r"\(te^{\sin x} = \int e^{\sin x}\cos x\,dx = e^{\sin x} + c\)",
    r"\(y(0) = 0 \Rightarrow c = 0\)",
    r"\(\Rightarrow e^{\sin x}\cdot e^{\sin y} = e^{\sin x} \Rightarrow e^{\sin y} = 1 \Rightarrow y = 0\)",
    r"so \(1 + y\left(\frac{\pi}{6}\right) + \frac{\sqrt{3}}{2}\,y\left(\frac{\pi}{3}\right) + \frac{1}{\sqrt{2}}\,y\left(\frac{\pi}{4}\right)\)",
    r"\(= 1 + 0 + 0 + 0 = 1\)"))

paper.save()
