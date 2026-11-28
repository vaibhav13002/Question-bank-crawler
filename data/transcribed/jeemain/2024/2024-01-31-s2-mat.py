"""31 Jan 2024 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-31-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(18)

q(61, "Limits and Derivatives",
  p(r"Let \(f : \mathbb{R} \rightarrow (0, \infty)\) be strictly increasing function such that \(\lim\limits_{x \to \infty} \frac{f(7x)}{f(x)} = 1\). Then, the value of \(\lim\limits_{x \to \infty} \left[\frac{f(5x)}{f(x)} - 1\right]\) is equal to"),
  opts("0", "7/5", "1", "4"),
  ["A"],
  p(r"\(f(x) \le f(5x) \le f(7x), \ \forall x \gt 0\)",
    img(61, 19, (180, 112, 350, 308), "Graph of an increasing function f with points x, 5x, 7x marked on the x-axis"),
    r"\(1 \le \frac{f(5x)}{f(x)} \le \frac{f(7x)}{f(x)}\)",
    r"\(1 \le \lim\limits_{x \to \infty} \frac{f(5x)}{f(x)} \le \lim\limits_{x \to \infty} \frac{f(7x)}{f(x)} = 1\)",
    r"As \(x \to \infty\), \(\frac{f(5x)}{f(x)} \to 1^+\)",
    r"\(\lim\limits_{x \to \infty} \left[\frac{f(5x)}{f(x)} - 1\right] = 0\)"))

at(19)

q(62, "Permutations and Combinations",
  p(r"If for some m, n: \({}^6C_m + 2\left({}^6C_{m+1}\right) + {}^6C_{m+2} \gt {}^8C_3\) and \({}^{n-1}P_3 : {}^nP_4 = 1 : 8\), then \({}^nP_{m+1} + {}^{n+1}C_m\) is equal to"),
  opts("376", "372", "384", "380"),
  ["B"],
  p(r"\({}^6C_m + 2\left({}^6C_{m+1}\right) + {}^6C_{m+2} \gt {}^8C_3\)",
    r"\({}^6C_m + {}^6C_{m+1} + {}^6C_{m+1} + {}^6C_{m+2} \gt {}^8C_3\)",
    r"\({}^7C_{m+1} + {}^7C_{m+2} \gt {}^8C_3\)",
    r"\({}^8C_{m+2} \gt {}^8C_3\)",
    r"\(\Rightarrow m = 2\)",
    r"Now, \(\frac{{}^{n-1}P_3}{{}^nP_4} = \frac{1}{8} \Rightarrow \frac{1}{n} = \frac{1}{8} \Rightarrow n = 8\)",
    r"Now, \({}^nP_{m+1} + {}^{n+1}C_m = {}^8P_3 + {}^9C_2 = \frac{8!}{5!} + \frac{9!}{2!7!} = 336 + 36 = 372\)"))

q(63, "Relations and Functions",
  p(r"If the function \(f : (-\infty, -1] \rightarrow (a, b]\) defined by \(f(x) = e^{x^3 - 3x + 1}\) is one-one and onto, then the distance of the point \(P(2b + 4, a + 2)\) from the line \(x + e^{-3}y = 4\) is"),
  opts(r"\(\sqrt{1 + e^6}\)", r"\(3\sqrt{1 + e^6}\)", r"\(2\sqrt{1 + e^6}\)", r"\(4\sqrt{1 + e^6}\)"),
  ["C"],
  p(r"\(f(x) = e^{x^3 - 3x + 1}\)",
    r"\(f'(x) = e^{x^3 - 3x + 1}(3x^2 - 3) = 3e^{x^3 - 3x + 1}(x - 1)(x + 1)\)",
    r"For \(x \in (-\infty, -1]\), \(f'(x) \ge 0\)",
    r"\(\therefore\) f(x) is increasing function",
    r"\(\therefore a = e^{-\infty} = 0 = f(-\infty)\)",
    r"\(b = e^{-1 + 3 + 1} = e^3 = f(-1)\)",
    r"\(\therefore P(2e^3 + 4, 2)\)",
    r"\(d = \frac{2e^3 + 4 + 2e^{-3} - 4}{\sqrt{1 + e^{-6}}}\)",
    img(63, 20, (180, 105, 470, 290), "Perpendicular of length d from P to the line x + e^-3 y - 4 = 0"),
    r"\(d = \frac{2\left(\frac{e^6 + 1}{e^3}\right)}{\frac{\sqrt{e^6 + 1}}{e^3}} \Rightarrow d = 2\sqrt{1 + e^6}\)"))

at(20)

q(64, "Sequences and Series",
  p(r"Let 2<sup>nd</sup>, 8<sup>th</sup> and 44<sup>th</sup> terms of a non-constant A.P. be respectively the 1<sup>st</sup>, 2<sup>nd</sup> and 3<sup>rd</sup> terms of a G.P. If the first term of the A.P. is 1, then the sum of its first 20 terms is equal to"),
  opts("990", "960", "980", "970"),
  ["D"],
  p(r"\(a + d, a + 7d, a + 43d\) are 1<sup>st</sup>, 2<sup>nd</sup>, 3<sup>rd</sup> terms of a G.P.",
    r"\(\frac{a + 7d}{a + d} = \frac{a + 43d}{a + 7d}\)",
    r"\(\Rightarrow (a + 7d)^2 = (a + 43d)(a + d)\)",
    r"\(\Rightarrow a^2 + 49d^2 + 14ad = a^2 + 44ad + 43d^2\)",
    r"\(\Rightarrow 6d^2 = 30ad\)",
    r"\(\Rightarrow d = 0, 5\)",
    r"But \(d \ne 0\)",
    r"\(\Rightarrow d = 5, a = 1\)",
    r"\(S_{20} = \frac{20}{2}[2 + 19 \times 5] = 10(95 + 2) = 970\)"))

q(65, "Matrices",
  p(r"Let A be a 3 × 3 real matrix such that \(A\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} = 2\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}\), \(A\begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix} = 4\begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix}\), \(A\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} = 2\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}\)",
    r"Then, the system \((A - 3I)\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}\) has"),
  opts("No solution", "Exactly two solutions", "Infinitely many solutions", "Unique solution"),
  ["D"],
  p(r"Let \(A = \begin{pmatrix} x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \\ x_3 & y_3 & z_3 \end{pmatrix}\)",
    r"Given \(A\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 \\ 0 \\ 2 \end{pmatrix}\) ......(1)",
    r"\(\Rightarrow \begin{pmatrix} x_1 + z_1 \\ x_2 + z_2 \\ x_3 + z_3 \end{pmatrix} = \begin{pmatrix} 2 \\ 0 \\ 2 \end{pmatrix}\)",
    r"\(\therefore x_1 + z_1 = 2\) ...(2), \(x_2 + z_2 = 0\) ...(3), \(x_3 + z_3 = 2\) ...(4)",
    r"Similarly, from \(A\begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix} = \begin{pmatrix} -4 \\ 0 \\ 4 \end{pmatrix}\)",
    r"\(\Rightarrow -x_1 + z_1 = -4\) ...(5), \(-x_2 + z_2 = 0\) ...(6), \(-x_3 + z_3 = 4\) ...(7)",
    r"Similarly, from \(A\begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 0 \\ 2 \\ 0 \end{pmatrix}\)",
    r"\(\Rightarrow y_1 = 0, y_2 = 2, y_3 = 0\)",
    r"From (2), (3), (4), (5), (6) and (7)",
    r"\(x_1 = 3, x_2 = 0, x_3 = -1\)",
    r"\(z_1 = -1, z_2 = 0, z_3 = 3\)",
    r"\(\therefore A = \begin{pmatrix} 3 & 0 & -1 \\ 0 & 2 & 0 \\ -1 & 0 & 3 \end{pmatrix}\)",
    r"Now, \((A - 3I)\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix} \Rightarrow \begin{pmatrix} 0 & 0 & -1 \\ 0 & -1 & 0 \\ -1 & 0 & 0 \end{pmatrix}\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}\)",
    r"\(\Rightarrow z = -1, y = -2\) and \(x = -3\)",
    "(Unique solution)"),
  note="Solution corrected: source took x3 + z3 = 0 and got A with x3 = -2, z3 = 2; from A(1,0,1) = (2,0,2) it is x3 + z3 = 2, so x3 = -1, z3 = 3 and the solution is (-3, -2, -1); answer unchanged.")

at(21)

q(66, "Conic Sections",
  p(r"Let P be a parabola with vertex (2, 3) and directrix \(2x + y = 6\). Let an ellipse \(E : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1, a \gt b\), of eccentricity \(\frac{1}{\sqrt{2}}\) pass through the focus of the parabola P. Then, the square of the length of the latus rectum of E, is"),
  opts(r"\(\frac{347}{8}\)", r"\(\frac{512}{25}\)", r"\(\frac{385}{8}\)", r"\(\frac{656}{25}\)"),
  ["D"],
  p(img(66, 22, (180, 135, 510, 325), "Parabola P with vertex (2, 3), directrix 2x + y = 6 with foot z (8/5, 14/5), and focus F (alpha, beta)"),
    r"Let z be the foot of perpendicular from vertex (2, 3) to the directrix.",
    r"\(\therefore \frac{x - 2}{2} = \frac{y - 3}{1} = -\frac{(4 + 3 - 6)}{5}\)",
    r"\(\therefore z = \left(\frac{8}{5}, \frac{14}{5}\right)\)",
    r"\(\because\) (2, 3) is the mid-point of z and focus F.",
    r"\(\therefore (\alpha, \beta) \equiv \left(\frac{12}{5}, \frac{16}{5}\right)\)",
    r"\(\because\) Eccentricity of ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\) where \(a \gt b\) is \(\frac{1}{\sqrt{2}}\)",
    r"\(\therefore b^2 = \frac{a^2}{2}\)",
    r"\(\therefore \frac{144}{25a^2} + \frac{256}{25 \times \frac{a^2}{2}} = 1\)",
    r"\(\Rightarrow a^2 = \frac{656}{25} \Rightarrow a = \frac{\sqrt{656}}{5}\)",
    r"Square of length of latus rectum of E \(= 4\left(\frac{b^2}{a}\right)^2 = 4 \cdot \frac{a^2}{4} = \frac{656}{25}\)"))

at(22)

q(67, "Three Dimensional Geometry",
  p(r"The shortest distance between lines \(L_1\) and \(L_2\), where \(L_1 : \frac{x - 1}{2} = \frac{y + 1}{-3} = \frac{z + 4}{2}\) and \(L_2\) is the line, passing through the points A(–4, 4, 3), B(–1, 6, 3) and perpendicular to the line \(\frac{x - 3}{-2} = \frac{y}{3} = \frac{z - 1}{1}\), is"),
  opts(r"\(\frac{141}{\sqrt{221}}\)", r"\(\frac{24}{\sqrt{117}}\)", r"\(\frac{121}{\sqrt{221}}\)", r"\(\frac{42}{\sqrt{117}}\)"),
  ["A"],
  p(r"\(L_1 : \frac{x - 1}{2} = \frac{y + 1}{-3} = \frac{z + 4}{2}\)",
    r"\(L_2\) is line passing through A(–4, 4, 3) & B(–1, 6, 3)",
    r"\(\therefore\) Equation of line \(L_2 : \frac{x + 4}{3} = \frac{y - 4}{2} = \frac{z - 3}{0}\)",
    r"\(\therefore\) Which is perpendicular to \(\frac{x - 3}{-2} = \frac{y}{3} = \frac{z - 1}{1}\)",
    r"\(\therefore\) Distance between \(L_1\) and \(L_2\) is : \(\frac{\begin{vmatrix} -5 & 5 & 7 \\ 2 & -3 & 2 \\ 3 & 2 & 0 \end{vmatrix}}{\sqrt{(0 - 4)^2 + (0 - 6)^2 + (4 + 9)^2}} = \frac{20 + 30 + 91}{\sqrt{16 + 36 + 169}} = \frac{141}{\sqrt{221}}\)"))

at(23)

q(68, "Application of Integrals",
  p(r"The area of the region enclosed by the parabolas \(y = 4x - x^2\) and \(3y = (x - 4)^2\) is equal to"),
  opts(r"\(\frac{14}{3}\)", r"\(\frac{32}{9}\)", "4", "6"),
  ["D"],
  p(img(68, 23, (180, 540, 535, 775), "Region between y = 4x - x^2 and 3y = (x - 4)^2 shaded between (1, 3) and (4, 0)"),
    r"Area \(= \left|\int_1^4 \left[(4x - x^2) - \frac{(x - 4)^2}{3}\right] dx\right|\)",
    r"Area \(= \left|\left[\frac{4x^2}{2} - \frac{x^3}{3} - \frac{(x - 4)^3}{9}\right]_1^4\right|\)",
    r"\(= \left|\left(32 - \frac{64}{3}\right) - \left(2 - \frac{1}{3} + \frac{27}{9}\right)\right|\)",
    r"\(= \left|32 - \frac{64}{3} - 5 + \frac{1}{3}\right|\)",
    r"\(= |27 - 21| = 6\)"))

q(69, "Permutations and Combinations",
  p("The number of ways in which 21 identical apples can be distributed among three children such that each child gets at least 2 apples, is"),
  opts("406", "130", "136", "142"),
  ["C"],
  p("After giving 2 apples to each child.",
    r"15 apples left now 15 apples can be distributed in \({}^{15+3-1}C_2 = {}^{17}C_2 = \frac{17 \times 16}{2} = 136\)",
    r"\(\therefore\) Option (3) is correct."))

at(24)

q(70, "Straight Lines",
  p(r"Let a variable line passing through the centre of the circle \(x^2 + y^2 - 16x - 4y = 0\), meet the positive coordinate axes at the points A and B. Then the minimum value of OA + OB, where O is the origin, is equal to"),
  opts("12", "18", "20", "24"),
  ["B"],
  p(r"Given \(x^2 + y^2 - 16x - 4y = 0\)",
    r"\(\Rightarrow (x - 8)^2 + (y - 2)^2 = 68\)",
    "As variable line passes through center of circle",
    r"\(\therefore (y - 2) = m(x - 8)\)",
    r"\(\therefore\) X intercept \(= \left(\frac{-2}{m} + 8\right)\)",
    r"Y intercept \(= (-8m + 2)\)",
    r"\(\therefore OA + OB = \frac{-2}{m} + 8 - 8m + 2\)",
    r"\(f'(m) = \frac{2}{m^2} - 8 = 0\)",
    r"\(\Rightarrow m^2 = \frac{1}{4}\)",
    r"\(\Rightarrow m = \frac{-1}{2}\)",
    r"\(\therefore f\left(\frac{-1}{2}\right) = 18\)",
    "Option (2) is correct"),
  note="Solution corrected: source wrote the circle as (x - 4)^2 + (y - 2)^2 = 20; it is (x - 8)^2 + (y - 2)^2 = 68 (centre (8, 2), as used in the rest of the solution).")

q(71, "Statistics",
  p("Let the mean and the variance of 6 observations a, b, 68, 44, 48, 60 be 55 and 194, respectively. If a > b, then a + 3b is"),
  opts("180", "210", "190", "200"),
  ["A"],
  p(r"Mean \(= 55 = \bar{X}\)",
    r"\(\frac{a + b + 68 + 44 + 48 + 60}{6} = 55\)",
    r"\(a + b + 220 = 330\)",
    r"\(a + b = 110\)",
    r"\(a \gt b\)",
    "Variance is 194",
    r"\(\frac{\sum x_i^2}{n} - (\bar{X})^2 = 194\)",
    r"\(\frac{\sum x_i^2}{6} = 3219\)",
    r"\(\sum x_i^2 = 19314\)",
    r"\(a^2 + b^2 = 6850\)",
    r"\(a \gt b\)",
    r"\(a = 75, b = 35\)",
    r"\(a + 3b = 75 + 105 = 180\)"))

q(72, "Inverse Trigonometric Functions",
  p(r"If \(a = \sin^{-1}(\sin(5))\) and \(b = \cos^{-1}(\cos(5))\), then \(a^2 + b^2\) is equal to"),
  opts(r"\(4\pi^2 - 20\pi + 50\)", "25", r"\(4\pi^2 + 25\)", r"\(8\pi^2 - 40\pi + 50\)"),
  ["D"],
  p(r"\(a = \sin^{-1}(\sin(5)) = 5 - 2\pi\)",
    r"\(b = \cos^{-1}(\cos(5)) = 2\pi - 5\)",
    r"\(a^2 + b^2 = (5 - 2\pi)^2 + (2\pi - 5)^2\)",
    r"\(= 25 + 4\pi^2 - 20\pi + 4\pi^2 + 25 - 20\pi\)",
    r"\(= 8\pi^2 - 40\pi + 50\)"))

at(25)

q(73, "Three Dimensional Geometry",
  p(r"Let \((\alpha, \beta, \gamma)\) be the mirror image of the point (2, 3, 5) in the line \(\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4}\). Then \(2\alpha + 3\beta + 4\gamma\) is equal to"),
  opts("34", "31", "32", "33"),
  ["D"],
  p(img(73, 25, (180, 458, 380, 655), "Point A (2, 3, 5) and its image B (alpha, beta, gamma) on either side of the line"),
    r"Take \(\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z - 3}{4} = \lambda\)",
    r"\(x = 2\lambda + 1, y = 3\lambda + 2, z = 4\lambda + 3\)",
    r"\(\overrightarrow{AB} = (\alpha - 2)\hat{i} + (\beta - 3)\hat{j} + (\gamma - 5)\hat{k}\)",
    r"Now, \((\alpha - 2) \cdot 2 + (\beta - 3) \cdot 3 + (\gamma - 5) \cdot 4 = 0\)",
    r"\(\Rightarrow 2\alpha - 4 + 3\beta - 9 + 4\gamma - 20 = 0\)",
    r"\(\Rightarrow 2\alpha + 3\beta + 4\gamma = 33\)"))

q(74, "Probability",
  p("A coin is biased so that a head is twice as likely to occur as a tail. If the coin is tossed 3 times then the probability of getting two tails and one head is"),
  opts(r"\(\frac{2}{9}\)", r"\(\frac{1}{9}\)", r"\(\frac{1}{27}\)", r"\(\frac{2}{27}\)"),
  ["A"],
  p("<strong>H:</strong> Getting a head on tossing the given coin",
    "<strong>T:</strong> Getting a tail on tossing the given coin",
    r"\(P(H) = \frac{2}{3}\)",
    r"P(Getting two tails and a head on tossing the coin three times) \(= 3\left(\frac{2}{3}\right)\left(\frac{1}{3}\right)^2 = \frac{2}{9}\)"))

q(75, "Integrals",
  p(r"Let \(f, g : (0, \infty) \rightarrow \mathbb{R}\) be two functions defined by \(f(x) = \int_{-x}^{x} \left(|t| - t^2\right)e^{-t^2} dt\) and \(g(x) = \int_0^{x^2} t^{1/2} e^{-t} dt\). Then, the value of \(9\left(f\left(\sqrt{\log_e 9}\right) + g\left(\sqrt{\log_e 9}\right)\right)\) is equal to"),
  opts("10", "9", "6", "8"),
  ["D"],
  p(r"\(f(x) = 2\int_0^x (t - t^2)e^{-t^2} dt\)",
    r"Put \(t^2 = z \Rightarrow 2t\,dt = dz\)",
    r"\(f(x) = \int_0^{x^2} (1 - \sqrt{z})e^{-z} dz\)",
    "Switching back to t",
    r"\(f(x) = \int_0^{x^2} (1 - \sqrt{t})e^{-t} dt\)",
    r"And \(g(x) = \int_0^{x^2} \sqrt{t}\,e^{-t} dt\)",
    r"\(h(x) = f(x) + g(x) = \int_0^{x^2} e^{-t} dt = 1 - e^{-x^2}\)",
    r"\(h\left(\sqrt{\log_e 9}\right) = 1 - e^{-\log_e 9} = 1 - \frac{1}{9} = \frac{8}{9}\)",
    r"Required value \(= 9 \times \frac{8}{9} = 8\)"))

at(26)

q(76, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_1\) and \(z_2\) be two complex numbers such that \(z_1 + z_2 = 5\) and \(z_1^3 + z_2^3 = 20 + 15i\). Then \(\left|z_1^4 + z_2^4\right|\) equals"),
  opts("75", r"\(25\sqrt{3}\)", r"\(15\sqrt{15}\)", r"\(30\sqrt{3}\)"),
  ["A"],
  p(r"\(z_1 + z_2 = 5\)",
    r"\(z_1^3 + z_2^3 = 20 + 15i\)",
    r"\(z_1^3 + z_2^3 = (z_1 + z_2)^3 - 3z_1z_2(z_1 + z_2)\)",
    r"\(= 125 - 15z_1z_2 = 20 + 15i\)",
    r"\(\Rightarrow z_1z_2 = 7 - i\)",
    r"\((z_1 + z_2)^2 = 25\)",
    r"\(\Rightarrow z_1^2 + z_2^2 = 25 - 2(7 - i) = 11 + 2i\)",
    r"\(\left(z_1^2 + z_2^2\right)^2 = z_1^4 + z_2^4 + 2z_1^2z_2^2 = 117 + 44i\)",
    r"\(\Rightarrow \left(z_1^4 + z_2^4\right) = 21 + 72i\)",
    r"\(\Rightarrow \left|z_1^4 + z_2^4\right| = 75\)"))

q(77, "Trigonometric Functions",
  p(r"The number of solutions, of the equation \(e^{\sin x} - 2e^{-\sin x} = 2\), is"),
  opts("0", "1", "2", "More than 2"),
  ["A"],
  p(r"\(e^{\sin x} - 2e^{-\sin x} = 2\)",
    r"Let \(y = e^{\sin x}\), \(e^{\sin x} \gt 0 \ \forall x \Rightarrow y \gt 0\)",
    r"\(\Rightarrow y - \frac{2}{y} = 2 \Rightarrow y^2 - 2y - 2 = 0 \Rightarrow (y - 1)^2 = 3\)",
    r"\(\Rightarrow y = \sqrt{3} + 1\)",
    r"\(\Rightarrow e^{\sin x} = \sqrt{3} + 1\)",
    r"\(\sin x = \ln(\sqrt{3} + 1) \gt 1\)",
    r"\(\Rightarrow\) No solution \(\Rightarrow\) Number of solution is zero"))

at(27)

q(78, "Straight Lines",
  p(r"Let A(a, b), B(3, 4) and C(–6, –8) respectively denote the centroid, circumcentre and orthocenter of a triangle. Then, the distance of the point P(2a + 3, 7b + 5) from the line \(2x + 3y - 4 = 0\) measured parallel to the line \(x - 2y - 1 = 0\) is"),
  opts(r"\(\frac{17\sqrt{5}}{7}\)", r"\(\frac{15\sqrt{5}}{7}\)", r"\(\frac{\sqrt{5}}{17}\)", r"\(\frac{17\sqrt{5}}{6}\)"),
  ["A"],
  p("Centroid divides orthocentre and circumcentre in 2 : 1.",
    img(78, 27, (180, 290, 395, 372), "C (-6, -8), A (a, b), B (3, 4) on a line with A dividing CB in ratio 2 : 1"),
    r"\(a \equiv \frac{2(3) - 6}{3} = 0\)",
    r"\(b \equiv \frac{2(4) - 8}{3} = 0\)",
    r"\(\Rightarrow (a, b) \equiv (0, 0)\)",
    r"\(\Rightarrow P \equiv (3, 5)\)",
    img(78, 27, (180, 535, 490, 765), "Line 2y - x = 7 of slope 1/2 through P meeting 2x + 3y - 4 = 0 at (-13/7, 18/7)"),
    r"\(\Rightarrow (y - 5) = \frac{1}{2}(x - 3)\)",
    r"\(\Rightarrow 2y - 10 = x - 3\)",
    r"\(\Rightarrow 2y - x = 7\)",
    r"\(\Rightarrow \sqrt{\left(3 + \frac{13}{7}\right)^2 + \left(5 - \frac{18}{7}\right)^2} = \frac{\sqrt{34^2 + 17^2}}{7} = \frac{17\sqrt{5}}{7}\)"))

q(79, "Differential Equations",
  p(r"The temperature T(t) of a body at time t = 0 is 160°F and it decreases continuously as per the differential equation \(\frac{dT}{dt} = -K(T - 80)\), where K is a positive constant. If T(15) = 120°F, then T(45) is equal to"),
  opts("95°F", "90°F", "80°F", "85°F"),
  ["B"],
  p(r"\(\frac{dT}{dt} = -K(T - 80)\)",
    r"\(\Rightarrow \frac{dT}{T - 80} = -K\,dt\)",
    "⇒ Integrating,",
    r"\(\ln|T - 80| = -Kt + C\)",
    r"at t = 0, T = 160°F",
    r"\(\ln|80| = C\)",
    r"\(\Rightarrow \ln|T - 80| = -Kt + \ln 80\)",
    r"\(\Rightarrow \ln\left|\frac{T - 80}{80}\right| = -Kt\)",
    r"\(\Rightarrow \left|\frac{T - 80}{80}\right| = e^{-Kt}\)",
    r"at T(15) = 120°F",
    r"\(\Rightarrow \frac{40}{80} = e^{-K(15)} \Rightarrow \frac{1}{2} = e^{-15K}\)",
    r"\(\Rightarrow \frac{|T - 80|}{80} = e^{-45K} = (e^{-15K})^3 = \left(\frac{1}{2}\right)^3 = \frac{1}{8}\)",
    r"\(\Rightarrow |T - 80| = 10 \Rightarrow T = 90\)°F"))

at(28)

q(80, "Continuity and Differentiability",
  p(r"Consider the function \(f : (0, \infty) \rightarrow \mathbb{R}\) defined by \(f(x) = e^{-|\log_e x|}\). If m and n be respectively the number of points at which f is <strong>not</strong> continuous and f is <strong>not</strong> differentiable, then m + n is"),
  opts("1", "3", "2", "0"),
  ["A"],
  p(r"\(f(x) = e^{-|\log_e x|}, x \in (0, \infty)\)",
    r"\(f(x) = \begin{cases} e^{\ln x}, & x \in (0, 1) \\ e^{-\ln x}, & x \in [1, \infty) \end{cases}\)",
    r"\(\Rightarrow f(x) = \begin{cases} x, & x \in (0, 1) \\ 1/x, & x \in [1, \infty) \end{cases}\)",
    img(80, 28, (215, 655, 475, 795), "Graph of f rising linearly to a corner at x = 1 then decreasing as 1/x"),
    r"f(x) is continuous for \(\forall x \in \mathbb{R} \Rightarrow m = 0\) and f(x) is not differentiable at x = 1",
    r"\(n \Rightarrow 1\)",
    r"\(m + n = 1\)"))

q(81, "Determinants",
  p(r"Let A be a 3 × 3 matrix and det(A) = 2. If \(n = \det(\underbrace{\text{adj}(\text{adj}(\ldots(\text{adj}A))))}_{2024\text{-times}}\), then the remainder when n is divided by 9 is equal to ________."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(|A| = 2\)",
    r"\(n = |\underbrace{\text{adj}(\text{adj}\ldots(\text{adj}A))}_{2024\text{-times}}|\)",
    r"\(|\text{adj}A| = |A|^2\)",
    r"\(|\text{adj}(\text{adj}\ldots(\text{adj}A))| = |A|^{2^{2024}} = 2^{2^{2024}}\)",
    r"\(\because 2^{2024} = 4^{1012} = (3 + 1)^{1012} = 3k + 1\)",
    "where k is odd",
    r"\(|\text{adj}(\text{adj}\ldots\text{adj}(A))| = 2^{3k + 1} = 2 \cdot 8^k\)",
    r"\(2(9 - 1)^k = 9m - 2 = 9P + 7\)",
    r"\(\Rightarrow\) Remainder = 7"))

at(29)

q(82, "Binomial Theorem",
  p(r"Let the coefficient of \(x^r\) in the expansion of \((x + 3)^{n-1} + (x + 3)^{n-2}(x + 2) + (x + 3)^{n-3}(x + 2)^2 + \ldots + (x + 2)^{n-1}\) be \(\alpha_r\). If \(\sum\limits_{r=0}^{n} \alpha_r = \beta^n - \gamma^n\), \(\beta, \gamma \in \mathbb{N}\), then the value of \(\beta^2 + \gamma^2\) equals ________."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\((x + 3)^{n-1} \frac{\left[1 - \left(\frac{x + 2}{x + 3}\right)^n\right]}{\frac{1}{(x + 3)}}\)",
    r"\(= (x + 3)^n\left(1 - \left(\frac{x + 2}{x + 3}\right)^n\right)\)",
    r"\(= (x + 3)^n - (x + 2)^n\)",
    r"Coefficient of \(x^r = {}^nC_r 3^{n-r} - {}^nC_r 2^{n-r} = \alpha_r\)",
    r"\(\sum\limits_{r=0}^{n} \left({}^nC_r 3^{n-r} - {}^nC_r 2^{n-r}\right)\)",
    r"\(= \left({}^nC_0 3^n + {}^nC_1 3^{n-1} + \ldots + {}^nC_n\right) - \left({}^nC_0 2^n + {}^nC_1 2^{n-1} + \ldots + {}^nC_n\right)\)",
    r"\(= (3 + 1)^n - (2 + 1)^n\)",
    r"\(= 4^n - 3^n \equiv \beta^n - \gamma^n\)",
    r"\(\beta = 4, \gamma = 3\)",
    r"\(\beta^2 + \gamma^2 = 4^2 + 3^2 = 25\)"))

q(83, "Integrals",
  p(r"\(\left|\frac{120}{\pi^3} \int_0^{\pi} \frac{x^2 \sin x \cos x}{\sin^4 x + \cos^4 x} dx\right|\) is equal to ________."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(I = \int_0^{\pi} \frac{x^2 \sin x \cos x}{\sin^4 x + \cos^4 x} dx\)",
    r"\(2I = \int_0^{\pi} \frac{\sin x \cos x}{\sin^4 x + \cos^4 x}\left(x^2 - (\pi - x)^2\right) dx\)",
    r"\(2I = \int_0^{\pi} \frac{\pi(2x - \pi)\sin x \cos x}{\sin^4 x + \cos^4 x} dx\)",
    r"\(\Rightarrow I = \pi \int_0^{\pi/2} \frac{(2x - \pi)\sin x \cos x}{\sin^4 x + \cos^4 x} dx\)",
    r"\(\Rightarrow I = \pi \int_0^{\pi/2} \frac{-2x \sin x \cos x}{\sin^4 x + \cos^4 x} dx\)",
    r"\(2I = -\pi^2 \int_0^{\pi/2} \frac{\sin x \cos x}{\sin^4 x + \cos^4 x} dx\)",
    r"\(I = \frac{-\pi^2}{2 \times 2} \int_0^{\pi/2} \frac{\sin 2x}{\sin^4 x + \cos^4 x} dx\)",
    r"\(I = \frac{-\pi^2}{4} \int_0^{\pi/2} \frac{2\tan x \sec^2 x}{\tan^4 x + 1} dx\)",
    r"\(I = \frac{-\pi^2}{4} \left[\tan^{-1}(\tan^2 x)\right]_0^{\pi/2}\)",
    r"\(\Rightarrow I = \frac{-\pi^3}{8}\)",
    r"\(\therefore \left|\frac{120}{\pi^3} I\right| = 15\)"))

at(30)

q(84, "Differential Equations",
  p(r"Let y = y(x) be the solution of the differential equation \(\sec^2 x\,dx + \left(e^{2y}\tan^2 x + \tan x\right)dy = 0\), \(0 \lt x \lt \frac{\pi}{2}\), \(y\left(\frac{\pi}{4}\right) = 0\). If \(y\left(\frac{\pi}{6}\right) = \alpha\), then \(e^{8\alpha}\) is equal to ________."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(\sec^2 x \frac{dx}{dy} + e^{2y}\tan^2 x + \tan x = 0\)",
    r"Put \(\tan x = t\)",
    r"\(\Rightarrow \sec^2 x \frac{dx}{dy} = \frac{dt}{dy}\)",
    r"\(\frac{dt}{dy} + e^{2y} \times t^2 + t = 0\)",
    r"\(\frac{1}{t^2}\frac{dt}{dy} + \frac{1}{t} = -e^{2y}\)",
    r"Put \(\frac{1}{t} = u\)",
    r"\(\frac{-1}{t^2}\frac{dt}{dy} = \frac{du}{dy}\)",
    r"\(-\frac{du}{dy} + u = -e^{2y}\)",
    r"\(\Rightarrow \frac{du}{dy} - u = e^{2y}\)",
    r"IF \(= e^{-y}\)",
    r"\(ue^{-y} = \int e^{-y}e^{2y} dy\)",
    r"\(\frac{1}{\tan x} \times e^{-y} = e^y + C\)",
    r"\(x = \frac{\pi}{4}, y = 0 \Rightarrow C = 0\)",
    r"\(x = \frac{\pi}{6}, y = \alpha\)",
    r"\(\sqrt{3}e^{-\alpha} = e^{\alpha} + 0\)",
    r"\(\Rightarrow e^{2\alpha} = \sqrt{3}\)",
    r"\(e^{8\alpha} = 9\)"))

at(31)

q(85, "Relations and Functions",
  p(r"Let A = {1, 2, 3, ...., 100}. Let R be a relation on A defined by \((x, y) \in R\) if and only if \(2x = 3y\). Let \(R_1\) be a symmetric relation on A such that \(R \subset R_1\) and the number of elements in \(R_1\) is n. Then, the minimum value of n is ________."),
  [],
  {"value": 66, "tolerance": 0},
  p(r"\(R_1 = \left\lbrace (3, 2), (6, 4), (9, 6), (12, 8) \ldots (99, 66) \right\rbrace\) and symmetric elements",
    r"\(\Rightarrow 2 \times 33 = 66\)",
    r"\(\Rightarrow n(R_1) = 66\)"))

q(86, "Limits and Derivatives",
  p(r"If \(\lim\limits_{x \to 0} \frac{ax^2e^x - b\log_e(1 + x) + cxe^{-x}}{x^2 \sin x} = 1\), then \(16(a^2 + b^2 + c^2)\) is equal to ________."),
  [],
  {"value": 81, "tolerance": 0},
  p(r"\(\lim\limits_{x \to 0} \frac{ax^2e^x - b\log_e(1 + x) + cxe^{-x}}{x^2 \sin x} = 1\)",
    r"\(= \lim\limits_{x \to 0} \frac{ax^2e^x - b\log_e(1 + x) + cxe^{-x}}{x^3 \times \frac{\sin x}{x}}\)",
    r"\(= \lim\limits_{x \to 0} \frac{ax^2e^x - b\log_e(1 + x) + cxe^{-x}}{x^3 \times 1}\)",
    r"\(= \lim\limits_{x \to 0} \frac{ax^2\left(1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \ldots\right) - b\left(x - \frac{x^2}{2} + \frac{x^3}{3} - \ldots\right) + cx\left(1 - x + \frac{x^2}{2!} - \frac{x^3}{3!} + \ldots\right)}{x^3}\)",
    r"\(= \lim\limits_{x \to 0} \frac{(c - b)x + \left(\frac{b}{2} - c + a\right)x^2 + \left(a - \frac{b}{3} + \frac{c}{2}\right)x^3 + \ldots}{x^3} = 1\)",
    r"\(\Rightarrow c - b = 0\), \(\frac{b}{2} - c + a = 0\) and \(a - \frac{b}{3} + \frac{c}{2} = 1\)",
    r"\(\Rightarrow a = \frac{3}{4}, b = c = \frac{3}{2}\)",
    r"\(a^2 + b^2 + c^2 = \frac{9}{16} + \frac{9}{4} + \frac{9}{4} = \frac{81}{16}\)"))

q(87, "Three Dimensional Geometry",
  p(r"A line passes through A(4, –6, –2) and B(16, –2, 4). The point P(a, b, c), where a, b, c are non-negative integers, on the line AB lies at a distance of 21 units, from the point A. The distance between the points P(a, b, c) and Q(4, –12, 3) is equal to ________."),
  [],
  {"value": 22, "tolerance": 0},
  p(r"\(\frac{x - 4}{12} = \frac{y + 6}{4} = \frac{z + 2}{6}\)",
    r"\(\frac{x - 4}{\frac{6}{7}} = \frac{y + 6}{\frac{2}{7}} = \frac{z + 2}{\frac{3}{7}} = 21\)",
    r"\(\left(21 \times \frac{6}{7} + 4, \frac{2}{7} \times 21 - 6, \frac{3}{7} \times 21 - 2\right)\)",
    r"\(\equiv (22, 0, 7) \equiv (a, b, c) : P\)",
    r"\(PQ = \sqrt{324 + 144 + 16} = 22\)"))

at(32)

q(88, "Complex Numbers and Quadratic Equations",
  p(r"Let a, b, c be the lengths of three sides of a triangle satisfying the condition \((a^2 + b^2)x^2 - 2b(a + c)x + (b^2 + c^2) = 0\). If the set of all possible values of x is the interval \((\alpha, \beta)\), then \(12(\alpha^2 + \beta^2)\) is equal to ________."),
  [],
  {"value": 36, "tolerance": 0},
  p(r"\((a^2 + b^2)x^2 - 2b(a + c)x + (b^2 + c^2) = 0\)",
    r"\(\Rightarrow (a^2x^2 - 2abx + b^2) + (b^2x^2 - 2bcx + c^2) = 0\)",
    r"\(\Rightarrow (ax - b)^2 + (bx - c)^2 = 0\)",
    r"\(\Rightarrow ax - b = 0, bx - c = 0\)",
    r"\(\Rightarrow \frac{b}{a} = \frac{c}{b} \Rightarrow b^2 = ac\)",
    "Using triangular inequality",
    r"\(a + b \gt c \Rightarrow a + ax \gt bx \Rightarrow a + ax \gt ax^2 \Rightarrow x^2 - x - 1 \lt 0\)",
    r"\(b + c \gt a \Rightarrow ax + bx \gt a \Rightarrow ax + ax^2 \gt a \Rightarrow x^2 + x - 1 \gt 0\)",
    r"\(c + a \gt b \Rightarrow bx + a \gt ax \Rightarrow ax^2 + a \gt ax \Rightarrow x^2 - x + 1 \gt 0\) (D < 0 ⇒ always true)",
    r"\(\Rightarrow x^2 - x - 1 \lt 0\) and \(x^2 + x - 1 \gt 0\)",
    r"\(\Rightarrow x \in \left(\frac{1 - \sqrt{5}}{2}, \frac{1 + \sqrt{5}}{2}\right)\) and \(x \in \left(-\infty, \frac{-1 - \sqrt{5}}{2}\right) \cup \left(\frac{-1 + \sqrt{5}}{2}, \infty\right)\)",
    r"\(\Rightarrow x \in \left(\frac{\sqrt{5} - 1}{2}, \frac{\sqrt{5} + 1}{2}\right)\)",
    r"\(\Rightarrow \alpha^2 + \beta^2 = \left(\frac{\sqrt{5} - 1}{2}\right)^2 + \left(\frac{\sqrt{5} + 1}{2}\right)^2 = 3\)",
    r"\(\Rightarrow 12(\alpha^2 + \beta^2) = 36\)"))

q(89, "Straight Lines",
  p(r"Let A(–2, –1), B(1, 0), \(C(\alpha, \beta)\) and \(D(\gamma, \delta)\) be the vertices of a parallelogram ABCD. If the point C lies on \(2x - y = 5\) and the point D lies on \(3x - 2y = 6\), then the value of \(|\alpha + \beta + \gamma + \delta|\) is equal to ________."),
  [],
  {"value": 32, "tolerance": 0},
  p(img(89, 32, (180, 975, 485, 1148), "Parallelogram ABCD with A (-2, -1), B (1, 0), C (alpha, beta), D (gamma, delta) and its diagonals"),
    r"\((\alpha, \beta)\) lie on \(2x - y = 5\) ...(i)",
    r"\((\gamma, \delta)\) lie on \(3x - 2y = 6\) ...(ii)",
    "Also, mid-point of diagonal coincide",
    r"\(\Rightarrow \frac{1 + \gamma}{2} = \frac{\alpha - 2}{2} \Rightarrow \gamma = \alpha - 3\)",
    r"\(\Rightarrow \frac{0 + \delta}{2} = \frac{\beta - 1}{2} \Rightarrow \delta = \beta - 1\)",
    r"\((\gamma, \delta)\) lie on (ii)",
    r"\(\Rightarrow 3(\alpha - 3) - 2(\beta - 1) = 6\)",
    r"\(\Rightarrow 3\alpha - 2\beta = 13\)",
    r"\(2\alpha - \beta = 5\)",
    r"\(\Rightarrow \alpha = -3, \beta = -11\)",
    r"\(\Rightarrow \gamma = -6, \delta = -12\)",
    r"\(\Rightarrow |\alpha + \beta + \gamma + \delta| = 32\)"))

at(33)

q(90, "Vector Algebra",
  p(r"Let \(\vec{a} = 3\hat{i} + 2\hat{j} + \hat{k}\), \(\vec{b} = 2\hat{i} - \hat{j} + 3\hat{k}\) and \(\vec{c}\) be a vector such that \((\vec{a} + \vec{b}) \times \vec{c} = 2(\vec{a} \times \vec{b}) + 24\hat{j} - 6\hat{k}\) and \((\vec{a} - \vec{b} + \hat{i}) \cdot \vec{c} = -3\). Then \(|\vec{c}|^2\) is equal to ________."),
  [],
  {"value": 38, "tolerance": 0},
  p(r"\((\vec{a} + \vec{b}) \times \vec{c} = 2(\vec{a} \times \vec{b}) + 24\hat{j} - 6\hat{k}\)",
    r"\(\Rightarrow (5\hat{i} + \hat{j} + 4\hat{k}) \times \vec{c} = 2(7\hat{i} - 7\hat{j} - 7\hat{k}) + 24\hat{j} - 6\hat{k}\)",
    r"\(\Rightarrow\) Let \(\vec{c} = x\hat{i} + y\hat{j} + z\hat{k}\)",
    r"\(\Rightarrow \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 5 & 1 & 4 \\ x & y & z \end{vmatrix} = 14\hat{i} + 10\hat{j} - 20\hat{k}\)",
    r"\(\Rightarrow \hat{i}(z - 4y) - \hat{j}(5z - 4x) + \hat{k}(5y - x) = 14\hat{i} + 10\hat{j} - 20\hat{k}\)",
    r"\(\Rightarrow z - 4y = 14\)",
    r"\(4x - 5z = 10\)",
    r"\(5y - x = -20\)",
    r"Also, \((\vec{a} - \vec{b} + \hat{i}) \cdot \vec{c} = -3\)",
    r"\(\Rightarrow (2\hat{i} + 3\hat{j} - 2\hat{k}) \cdot \vec{c} = -3\)",
    r"\(\Rightarrow 2x + 3y - 2z = -3\)",
    r"\(\Rightarrow x = 5, y = -3, z = 2\)",
    r"\(|\vec{c}| = \sqrt{5^2 + (-3)^2 + (2)^2} = \sqrt{38}\)",
    r"\(|\vec{c}|^2 = 38\)"))

paper.save()
