"""30 Jan 2024 Shift 1, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-30-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(19)

q(61, "Determinants",
  p(r"If \(f(x) = \begin{vmatrix} 2\cos^4 x & 2\sin^4 x & 3 + \sin^2 2x \\ 3 + 2\cos^4 x & 2\sin^4 x & \sin^2 2x \\ 2\cos^4 x & 3 + 2\sin^4 x & \sin^2 2x \end{vmatrix}\), then \(\frac{1}{5} f'(0)\) is equal to :"),
  opts("1", "2", "6", "0"),
  ["D"],
  p(r"\(f(x) = \begin{vmatrix} 2\cos^4 x & 2\sin^4 x & 3 + \sin^2 2x \\ 3 + 2\cos^4 x & 2\sin^4 x & \sin^2 2x \\ 2\cos^4 x & 3 + 2\sin^4 x & \sin^2 2x \end{vmatrix}\)",
    r"\(f'(x) = \begin{vmatrix} 8\cos^3 x(-\sin x) & 2\sin^4 x & 3 + \sin^2 2x \\ 8\cos^3 x(-\sin x) & 2\sin^4 x & \sin^2 2x \\ 8\cos^3 x(-\sin x) & 3 + 2\sin^4 x & \sin^2 2x \end{vmatrix} + \begin{vmatrix} 2\cos^4 x & 8\sin^3 x\cos x & 3 + \sin^2 2x \\ 3 + 2\cos^4 x & 8\sin^3 x\cos x & \sin^2 2x \\ 2\cos^4 x & 8\sin^3 x\cos x & \sin^2 2x \end{vmatrix} + \begin{vmatrix} 2\cos^4 x & 2\sin^4 x & 4\sin 2x\cos 2x \\ 3 + 2\cos^4 x & 2\sin^4 x & 4\sin 2x\cos 2x \\ 2\cos^4 x & 3 + 2\sin^4 x & 4\sin 2x\cos 2x \end{vmatrix}\)",
    r"\(f'(0) = \begin{vmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{vmatrix} + \begin{vmatrix} 2 & 0 & 0 \\ 5 & 0 & 0 \\ 2 & 0 & 0 \end{vmatrix} + \begin{vmatrix} 2 & 0 & 0 \\ 5 & 0 & 0 \\ 2 & 0 & 0 \end{vmatrix}\)",
    r"\(f'(0) = 0\)",
    r"\(\therefore \frac{1}{5} f'(0) = 0\)"))

q(62, "Limits and Derivatives",
  p(r"Let \(f : \left[-\frac{\pi}{2}, \frac{\pi}{2}\right] \rightarrow \mathbf{R}\) be a differentiable function such that \(f(0) = \frac{1}{2}\). If the \(\lim\limits_{x \to 0} \frac{x\int_0^x f(t)\,dt}{e^{x^2} - 1} = \alpha\), then \(8\alpha^2\) is equal to :"),
  opts("1", "16", "4", "2"),
  ["D"],
  p(r"\(\lim\limits_{x \to 0} \frac{x\int_0^x f(t)\,dt}{e^{x^2} - 1} = \alpha\) and \(f(0) = \frac{1}{2}\).",
    r"\(\lim\limits_{x \to 0} \frac{\int_0^x f(t)\,dt + x f(x)}{e^{x^2}(2x)} = \lim\limits_{x \to 0} \frac{\int_0^x f(t)\,dt}{e^{x^2}(2x)} + \lim\limits_{x \to 0} \frac{f(x)}{e^{x^2}(2)}\)",
    r"\(= \lim\limits_{x \to 0} \frac{f(x)}{2(e^{x^2} + xe^{x^2}(2x))} + \frac{1}{4} = \frac{1}{2}\)",
    r"\(\therefore \alpha = \frac{1}{2}\)",
    r"\(\therefore 8\alpha^2 = 8 \times \frac{1}{4} = 2\)"))

at(20)

q(63, "Trigonometric Functions",
  p(r"If \(2\sin^3 x + \sin 2x \cos x + 4\sin x - 4 = 0\) has exactly 3 solutions in the interval \(\left[0, \frac{n\pi}{2}\right]\), \(n \in \mathbf{N}\), then the roots of the equation \(x^2 + nx + (n - 3) = 0\) belong to:"),
  opts(r"\((-\infty, 0)\)", r"\(\mathbf{Z}\)", r"\(\left(-\frac{\sqrt{17}}{2}, \frac{\sqrt{17}}{2}\right)\)", r"\((0, \infty)\)"),
  ["A"],
  p(r"\(2\sin^3 x + \sin 2x \cos x + 4\sin x - 4 = 0\)",
    r"\(2\sin^3 x + 2\sin x \cos^2 x + 4\sin x - 4 = 0\)",
    r"\(\Rightarrow \sin^3 x + \sin x(1 - \sin^2 x) + 2\sin x - 2 = 0\)",
    r"\(\Rightarrow \sin^3 x + \sin x - \sin^3 x + 2\sin x - 2 = 0\)",
    r"\(\Rightarrow 3\sin x - 2 = 0\)",
    r"\(\Rightarrow \sin x = \frac{2}{3}\)",
    r"\(\because\) It has exactly three solution in the interval \(\left[0, \frac{n\pi}{2}\right]\), \(n \in \mathbf{N}\)",
    r"\(\Rightarrow n = 5\)",
    r"\(\Rightarrow x^2 + 5x + 2 = 0\)",
    r"\(\Rightarrow x = \frac{-5 \pm \sqrt{25 - 8}}{2}\)",
    r"\(\Rightarrow x = \frac{-5 \pm \sqrt{17}}{2} \in (-\infty, 0)\)",
    r"\(\Rightarrow\) Roots belongs in the interval \((-\infty, 0)\)"))

q(64, "Relations and Functions",
  p(r"If the domain of the function \(f(x) = \cos^{-1}\left(\frac{2 - |x|}{4}\right) + \left(\log_e\left\lbrace 3 - x\right\rbrace\right)^{-1}\) is \([-\alpha, \beta) - \left\lbrace \gamma \right\rbrace\), then \(\alpha + \beta + \gamma\) is equal to"),
  opts("8", "12", "9", "11"),
  ["D"],
  p(r"\(f(x) = \cos^{-1}\left(\frac{2 - |x|}{4}\right) + \left\lbrace \log_e(3 - x)\right\rbrace^{-1}\)",
    r"\(-1 \le \frac{2 - |x|}{4} \le 1\)",
    r"\(\Rightarrow -4 \le 2 - |x| \le 4\)",
    r"\(\Rightarrow -4 \le |x| - 2 \le 4\)",
    r"\(\Rightarrow -2 \le |x| \le 6\)",
    r"\(|x| \le 6\)",
    r"\(x \in [-6, 6]\) ...(1)",
    r"also, \(3 - x \ne 1\)",
    r"\(x \ne 2\) ...(2)",
    r"and \(3 - x \gt 0\)",
    r"\(\Rightarrow x \lt 3\) ...(3)",
    r"From (1), (2) and (3)",
    r"\(\Rightarrow x \in [-6, 3) - \left\lbrace 2 \right\rbrace\)",
    r"\(\Rightarrow \alpha = 6, \beta = 3, \gamma = 2\)",
    r"\(\alpha + \beta + \gamma = 6 + 3 + 2 = 11\)",
    r"So, option (4) is correct"))

at(21)

q(65, "Statistics",
  p(r"Let M denote the median of the following frequency distribution",
    r"<table><tr><th>Class</th><th>0-4</th><th>4-8</th><th>8-12</th><th>12-16</th><th>16-20</th></tr><tr><td>Frequency</td><td>3</td><td>9</td><td>10</td><td>8</td><td>6</td></tr></table>",
    r"Then 20M is equal to:"),
  opts("52", "104", "208", "416"),
  ["C"],
  p(r"<table><tr><th>\(x_i\)</th><th>\(f_i\)</th><th>C.f</th></tr><tr><td>0-4</td><td>3</td><td>3</td></tr><tr><td>4-8</td><td>9</td><td>12</td></tr><tr><td>8-12</td><td>10</td><td>22</td></tr><tr><td>12-16</td><td>8</td><td>30</td></tr><tr><td>16-20</td><td>6</td><td>36</td></tr></table>",
    r"\(N = \sum f_i = 36\)",
    r"\(\left(\frac{N}{2}\right) = \frac{36}{2} = 18\)",
    r"So, we have median lies in the class 8-12",
    r"\(\therefore l_1 = 8, f = 10, h = 4, C.f = 12\)",
    r"Here, we apply formula",
    r"\(M = l_1 + \frac{\frac{N}{2} - C.f}{f} \times h\)",
    r"\(= 8 + \frac{18 - 12}{10} \times 4\)",
    r"\(= 8 + \frac{12}{5} = \frac{52}{5}\)",
    r"\(\therefore 20M = 4 \times 52 = 208\)"))

q(66, "Conic Sections",
  p(r"If the circles \((x + 1)^2 + (y + 2)^2 = r^2\) and \(x^2 + y^2 - 4x - 4y + 4 = 0\) intersect at exactly two distinct points, then"),
  opts(r"\(\frac{1}{2} \lt r \lt 7\)", r"\(3 \lt r \lt 7\)", r"\(5 \lt r \lt 9\)", r"\(0 \lt r \lt 7\)"),
  ["B"],
  p(r"\(\because\) Circles intersect at two distinct points,",
    r"\(\Rightarrow |r_1 - r_2| \lt c_1c_2 \lt r_1 + r_2\)",
    r"\(\Rightarrow |r - 2| \lt \sqrt{9 + 16} \lt r + 2\)",
    r"\(\Rightarrow |r - 2| \lt 5\) and \(r + 2 \gt 5\)",
    r"\(\therefore -5 \lt r - 2 \lt 5\) and \(r \gt 3\)",
    r"\(\Rightarrow -3 \lt r \lt 7\) and \(r \gt 3\)",
    r"\(\therefore 3 \lt r \lt 7\)"))

at(22)

q(67, "Probability",
  p(r"Two integers x and y are chosen with replacement from the set \(\left\lbrace 0, 1, 2, 3, \ldots, 10 \right\rbrace\). Then the probability that \(|x - y| \gt 5\), is:"),
  opts(r"\(\frac{62}{121}\)", r"\(\frac{60}{121}\)", r"\(\frac{30}{121}\)", r"\(\frac{31}{121}\)"),
  ["C"],
  p(r"If \(x = 0\), \(y = 6, 7, 8, 9, 10\)",
    r"If \(x = 1\), \(y = 7, 8, 9, 10\)",
    r"If \(x = 2\), \(y = 8, 9, 10\)",
    r"If \(x = 3\), \(y = 9, 10\)",
    r"If \(x = 4\), \(y = 10\)",
    r"If \(x = 5\), y = no possible value",
    r"Total possible ways \(= (5 + 4 + 3 + 2 + 1) \times 2 = 30\)",
    r"Required probability \(= \frac{30}{11 \times 11} = \frac{30}{121}\)"))

q(68, "Conic Sections",
  p(r"If the length of the minor axis of an ellipse is equal to half of the distance between the foci, then the eccentricity of the ellipse is:"),
  opts(r"\(\frac{1}{\sqrt{3}}\)", r"\(\frac{2}{\sqrt{5}}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{\sqrt{5}}{3}\)"),
  ["B"],
  p(r"\(\because ae = 2b\)",
    r"\(\therefore \frac{4b^2}{a^2} = e^2\)",
    r"or \(4(1 - e^2) = e^2\)",
    r"\(\therefore 4 = 5e^2\)",
    r"\(\Rightarrow e = \frac{2}{\sqrt{5}}\)"))

q(69, "Vector Algebra",
  p(r"Let A(2, 3, 5) and C(–3, 4, –2) be opposite vertices of a parallelogram ABCD. If the diagonal \(\overrightarrow{BD} = \hat{i} + 2\hat{j} + 3\hat{k}\), then the area of the parallelogram is equal to:"),
  opts(r"\(\frac{1}{2}\sqrt{306}\)", r"\(\frac{1}{2}\sqrt{474}\)", r"\(\frac{1}{2}\sqrt{586}\)", r"\(\frac{1}{2}\sqrt{410}\)"),
  ["B"],
  p(r"Given opposite vertices of parallelogram.",
    r"A(2, 3, 5) and C(–3, 4, –2)",
    r"\(\overrightarrow{CA}(\vec{d}_1) = 5\hat{i} - \hat{j} + 7\hat{k}\)",
    r"Given \(\overrightarrow{BD}(\vec{d}_2) = \hat{i} + 2\hat{j} + 3\hat{k}\)",
    r"\(\therefore\) As area of parallelogram \(= \frac{1}{2}|\vec{d}_1 \times \vec{d}_2|\)",
    r"Now, \(\vec{d}_1 \times \vec{d}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 5 & -1 & 7 \\ 1 & 2 & 3 \end{vmatrix}\)",
    r"\(= \hat{i}(-3 - 14) - \hat{j}(15 - 7) + \hat{k}(10 + 1)\)",
    r"\(= -17\hat{i} - 8\hat{j} + 11\hat{k}\)",
    r"\(|\vec{d}_1 \times \vec{d}_2| = \sqrt{(-17)^2 + (-8)^2 + (11)^2} = \sqrt{289 + 64 + 121} = \sqrt{474}\)",
    r"\(\therefore \frac{1}{2}|\vec{d}_1 \times \vec{d}_2| = \frac{1}{2}\sqrt{474}\)"))

at(23)

q(70, "Integrals",
  p(r"The value of \(\lim\limits_{n \to \infty} \sum\limits_{k=1}^{n} \frac{n^3}{(n^2 + k^2)(n^2 + 3k^2)}\) is:"),
  opts(r"\(\frac{\pi}{8(2\sqrt{3} + 3)}\)", r"\(\frac{(2\sqrt{3} + 3)\pi}{24}\)", r"\(\frac{13\pi}{8(4\sqrt{3} + 3)}\)", r"\(\frac{13(2\sqrt{3} - 3)\pi}{8}\)"),
  ["C"],
  p(r"\(\lim\limits_{n \to \infty} \sum\limits_{k=1}^{n} \frac{n^3}{n^4\left(1 + \frac{k^2}{n^2}\right)\left(1 + \frac{3k^2}{n^2}\right)}\)",
    r"\(\lim\limits_{n \to \infty} \frac{1}{n}\sum\limits_{k=1}^{n} \frac{1}{\left(1 + \frac{k^2}{n^2}\right)\left(1 + \frac{3k^2}{n^2}\right)}\)",
    r"\(= \int_0^1 \frac{dx}{3(1 + x^2)\left(\frac{1}{3} + x^2\right)}\)",
    r"\(= \frac{1}{3} \times \frac{3}{2}\int_0^1 \frac{(x^2 + 1) - \left(x^2 + \frac{1}{3}\right)}{(1 + x^2)\left(\frac{1}{3} + x^2\right)}\,dx\)",
    r"\(= \frac{1}{2}\int_0^1 \left[\frac{1}{x^2 + \left(\frac{1}{\sqrt{3}}\right)^2} - \frac{1}{1 + x^2}\right]dx\)",
    r"\(= \frac{1}{2}\left[\sqrt{3}\tan^{-1}(\sqrt{3}x)\right]_0^1 - \frac{1}{2}\left(\tan^{-1} x\right)_0^1\)",
    r"\(= \frac{\sqrt{3}}{2}\left(\frac{\pi}{3}\right) - \frac{1}{2}\left(\frac{\pi}{4}\right)\)",
    r"\(= \frac{\pi}{2\sqrt{3}} - \frac{\pi}{8}\)",
    r"\(= \frac{\pi}{2}\left(\frac{1}{\sqrt{3}} - \frac{1}{4}\right)\)",
    r"\(= \frac{\pi}{2}\left(\frac{4 - \sqrt{3}}{4\sqrt{3}}\right)\left(\frac{4 + \sqrt{3}}{4 + \sqrt{3}}\right)\)",
    r"\(= \frac{\pi}{2}\left(\frac{16 - 3}{4\sqrt{3}(4 + \sqrt{3})}\right)\)",
    r"\(= \frac{13\pi}{8(4\sqrt{3} + 3)}\)",
    r"Option (3) is correct"))

at(24)

q(71, "Sequences and Series",
  p(r"Let \(S_n\) denote the sum of first n terms of an arithmetic progression. If \(S_{20} = 790\) and \(S_{10} = 145\), then \(S_{15} - S_5\) is:"),
  opts("410", "390", "405", "395"),
  ["D"],
  p(r"Given, \(S_{20} = 790\) and \(S_{10} = 145\)",
    r"\(S_{20} = 790 = 10[2a + (19)d]\)",
    r"\(\Rightarrow 79 = 2a + 19d\) ...(1)",
    r"and \(S_{10} = 145 = 5[2a + 9d]\)",
    r"\(\Rightarrow 29 = 2a + 9d\) ...(2)",
    r"Subtract equation (2) from equation (1)",
    r"\(\Rightarrow 50 = 10d\)",
    r"\(d = 5\)",
    r"Put it in equation (2)",
    r"\(29 = 2a + 45\)",
    r"\(\Rightarrow -16 = 2a\)",
    r"\(\Rightarrow a = -8\)",
    r"\(S_{15} = \frac{15}{2}[2(-8) + (14)5] = \frac{15}{2}[-16 + 70] = 27 \cdot 15 = 405\)",
    r"\(S_5 = \frac{5}{2}[2(-8) + 4 \times 5] = \frac{5}{2}[-16 + 20] = 10\)",
    r"\(S_{15} - S_5 = 395\)"))

q(72, "Determinants",
  p(r"Consider the system of linear equation \(x + y + z = 4\mu\), \(x + 2y + 2\lambda z = 10\mu\), \(x + 3y + 4\lambda^2 z = \mu^2 + 15\), where \(\lambda, \mu \in \mathbf{R}\). Which one of the following statements is <strong>NOT</strong> correct?"),
  opts(r"The system has infinite number of solutions if \(\lambda = \frac{1}{2}\) and \(\mu = 15\)",
       r"The system is consistent if \(\lambda \ne \frac{1}{2}\)",
       r"The system is inconsistent if \(\lambda = \frac{1}{2}\) and \(\mu \ne 1\)",
       r"The system has unique solution if \(\lambda \ne \frac{1}{2}\) and \(\mu \ne 1, 15\)"),
  ["C"],
  p(r"Given system of equation is",
    r"\(x + y + z = 4\mu\)",
    r"\(x + 2y + 2\lambda z = 10\mu\)",
    r"\(x + 3y + 4\lambda^2 z = \mu^2 + 15\)",
    r"\(\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 2 & 2\lambda \\ 1 & 3 & 4\lambda^2 \end{vmatrix} = (2\lambda - 1)^2\)",
    r"If \(\lambda \ne \frac{1}{2}\) the system is consistent and has a unique solution.",
    r"If \(\lambda = \frac{1}{2}\) the system reduces to",
    r"\(x + y + z = 4\mu\) ...(i)",
    r"\(x + 2y + z = 10\mu\) ...(ii)",
    r"\(x + 3y + z = \mu^2 + 15\) ...(iii)",
    r"From (i) and (ii) \(y = 6\mu\) and \(x + z = -2\mu\).",
    r"Putting in (iii) gives \(-2\mu + 18\mu = \mu^2 + 15\).",
    r"\(\Rightarrow (\mu - 1)(\mu - 15) = 0\).",
    r"Hence for \(\lambda = \frac{1}{2}\) and \(\mu = 1\) or 15 we have consistent system with infinite number of solution."))

at(25)

q(73, "Application of Derivatives",
  p(r"Let \(g : \mathbf{R} \rightarrow \mathbf{R}\) be a non constant twice differentiable function such that \(g'\left(\frac{1}{2}\right) = g'\left(\frac{3}{2}\right)\). If a real valued function f is defined as \(f(x) = \frac{1}{2}[g(x) + g(2 - x)]\), then"),
  opts(r"\(f''(x) = 0\) for exactly one x in (0, 1)",
       r"\(f'\left(\frac{3}{2}\right) + f'\left(\frac{1}{2}\right) = 1\)",
       r"\(f'(x) = 0\) for atleast two x in (0, 2)",
       r"\(f'(x) = 0\) for no x in (0, 1)"),
  ["C"],
  p(r"\(f(x) = \frac{1}{2}[g(x) + g(2 - x)]\)",
    r"\(f'(x) = \frac{1}{2}[g'(x) - g'(2 - x)]\)",
    r"Put \(x = \frac{1}{2}\)",
    r"\(f'\left(\frac{1}{2}\right) = \frac{1}{2}\left[g'\left(\frac{1}{2}\right) - g'\left(\frac{3}{2}\right)\right] = 0\) [Given]",
    r"\(f'\left(\frac{3}{2}\right) = \frac{1}{2}\left[g'\left(\frac{3}{2}\right) - g'\left(\frac{1}{2}\right)\right] = 0\)",
    r"\(f'(1) = \frac{1}{2}[g'(1) - g'(1)] = 0\)",
    r"So curve \(f'(x)\) will be like",
    img(73, 25, (185, 1212, 380, 1392), "Sketch of f'(x) crossing zero at x = 1/2, 1 and 3/2"),
    r"So \(f''(x) = 0\), atleast for 2 values of x in (0, 2)"))

at(26)

q(74, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\sec x\,dy + \left\lbrace 2(1 - x)\tan x + x(2 - x)\right\rbrace dx = 0\) such that \(y(0) = 2\). Then \(y(2)\) is equal to :"),
  opts(r"\(2\left\lbrace \sin(2) + 1\right\rbrace\)", "1", r"\(2\left\lbrace 1 - \sin(2)\right\rbrace\)", "2"),
  ["D"],
  p(r"Given differential equation can be written as",
    r"\(dy = (2(x - 1)\sin x + x(x - 2)\cos x)\,dx\).",
    r"Integrating both sides.",
    r"\(\Rightarrow \int dy = \int (2(x - 1)\sin x + (x^2 - 2x) \cdot \cos x)\,dx\)",
    r"\(y(x) = \int 2(x - 1)\sin x + (x^2 - 2x)\sin x - \int 2(x - 1)\sin x + c\)",
    r"\(y(x) = (x^2 - 2x)\sin x + c\)",
    r"\(y(0) = 2 \Rightarrow c = 2\)",
    r"Hence, \(y(x) = (x^2 - 2x)\sin x + 2\)",
    r"\(y(2) = 2\)"))

q(75, "Straight Lines",
  p(r"A line passing through the point A(9, 0) makes angle of 30° with the positive direction of x-axis. If this line is rotated about A through an angle of 15° in the clockwise direction, then its equation in the new position is :"),
  opts(r"\(\frac{y}{\sqrt{3} - 2} + x = 9\)", r"\(\frac{y}{\sqrt{3} - 2} + y = 9\)", r"\(\frac{y}{\sqrt{3} + 2} + x = 9\)", r"\(\frac{y}{\sqrt{3} + 2} + y = 9\)"),
  ["A"],
  p(r"Inclination of line in new position = 15°.",
    r"\(\Rightarrow\) Slope \(= \tan 15° = 2 - \sqrt{3}\)",
    r"Required equation",
    r"\(y - 0 = (2 - \sqrt{3})(x - 9)\)",
    r"\(\Rightarrow x + \frac{y}{\sqrt{3} - 2} = 9\)"))

q(76, "Complex Numbers and Quadratic Equations",
  p(r"If \(z = x + iy\), \(xy \ne 0\), satisfies the equation \(z^2 + i\bar{z} = 0\), then \(|z^2|\) is equal to :"),
  opts("4", "9", "1", r"\(\frac{1}{4}\)"),
  ["C"],
  p(r"\(z = x + iy\), \(x \ne 0, y \ne 0 \Rightarrow |z| \ne 0\)",
    r"\(z^2 + i\bar{z} = 0\)",
    r"\(\Rightarrow z^2 = -i\bar{z}\)",
    r"\(\Rightarrow |z^2| = |-i\bar{z}| = |-i||\bar{z}|\)",
    r"\(\Rightarrow |z|^2 = |z| \Rightarrow |z|(|z| - 1) = 0\)",
    r"\(\Rightarrow |z| = 1\)"))

q(77, "Vector Algebra",
  p(r"Let \(\vec{a} = a_1\hat{i} + a_2\hat{j} + a_3\hat{k}\) and \(\vec{b} = b_1\hat{i} + b_2\hat{j} + b_3\hat{k}\) be two vectors such that \(|\vec{a}| = 1\), \(\vec{a} \cdot \vec{b} = 2\) and \(|\vec{b}| = 4\). If \(\vec{c} = 2(\vec{a} \times \vec{b}) - 3\vec{b}\), then the angle between \(\vec{b}\) and \(\vec{c}\) is equal to :"),
  opts(r"\(\cos^{-1}\left(\frac{2}{3}\right)\)", r"\(\cos^{-1}\left(\frac{2}{\sqrt{3}}\right)\)", r"\(\cos^{-1}\left(-\frac{\sqrt{3}}{2}\right)\)", r"\(\cos^{-1}\left(-\frac{1}{\sqrt{3}}\right)\)"),
  ["C"],
  p(r"\(|\vec{a}|^2|\vec{b}|^2 = |\vec{a} \cdot \vec{b}|^2 + |\vec{a} \times \vec{b}|^2\)",
    r"\(\Rightarrow |\vec{a} \times \vec{b}|^2 = 16 - 4 = 12\)",
    r"\(\vec{c} = 2\vec{a} \times \vec{b} - 3\vec{b}\)",
    r"\(\vec{b} \cdot \vec{c} = 2[\vec{a}\ \vec{b}\ \vec{b}] - 3|\vec{b}|^2 = 0 - 3(16) = -48\)",
    r"\(\vec{c} \cdot \vec{c} = (2\vec{a} \times \vec{b} - 3\vec{b}) \cdot (2\vec{a} \times \vec{b} - 3\vec{b})\)",
    r"\(= (4(\vec{a} \times \vec{b}) \cdot (\vec{a} \times \vec{b}) + 9|\vec{b}|^2 - 6[\vec{a}\ \vec{b}\ \vec{b}])\)",
    r"\(|\vec{c}|^2 = (4|\vec{a} \times \vec{b}|^2 + 9 \times 16) = (48 + 144) = 192\)",
    r"Let angle between \(\vec{b}\) and \(\vec{c}\) is \(\theta\).",
    r"\(\Rightarrow \vec{b} \cdot \vec{c} = |\vec{b}||\vec{c}|\cos\theta = -48\)",
    r"\(\Rightarrow (4)\sqrt{192}\cos\theta = -48\)",
    r"\(\Rightarrow \cos\theta = \frac{-48}{4 \times \sqrt{192}} = -\sqrt{\frac{48 \times 48}{16 \times 192}} = -\sqrt{\frac{3}{4}} = \frac{-\sqrt{3}}{2}\)",
    r"\(\theta = \cos^{-1}\left(\frac{-\sqrt{3}}{2}\right)\)"))

at(27)

q(78, "Application of Integrals",
  p(r"The area (in square units) of the region bounded by the parabola \(y^2 = 4(x - 2)\) and the line \(y = 2x - 8\), is:"),
  opts("7", "9", "6", "8"),
  ["B"],
  p(img(78, 27, (185, 795, 565, 1082), "Parabola y^2 = 4x - 8 with vertex (2, 0) and line y = 2x - 8 through (4, 0), meeting at (6, 4) and (3, -2), region between them shaded"),
    r"Area along y-axis",
    r"\(\int_{-2}^{4}\left[\left(\frac{y + 8}{2}\right) - \left(\frac{y^2 + 8}{4}\right)\right]dy\)",
    r"\(= \left.\frac{y^2}{4} + 4y - \frac{y^3}{12} - 2y\right|_{-2}^{4}\)",
    r"\(\Rightarrow \left(4 + 16 - \frac{16}{3} - 8\right) - \left(1 - 8 + \frac{8}{12} + 4\right)\)",
    r"\(\Rightarrow \left(12 - \frac{16}{3}\right) - \left(\frac{8}{12} - 3\right) = 15 - \left(\frac{64 + 8}{12}\right)\)",
    r"\(= 15 - 6 = 9\) sq. unit"))

at(28)

q(79, "Application of Derivatives",
  p(r"The maximum area of a triangle whose one vertex is at (0, 0) and the other two vertices lie on the curve \(y = -2x^2 + 54\) at points (x, y) and (–x, y) where \(y \gt 0\), is :"),
  opts("122", "92", "88", "108"),
  ["D"],
  p(r"Area of triangle \(= \frac{1}{2}\begin{vmatrix} 0 & 0 & 1 \\ x & y & 1 \\ -x & y & 1 \end{vmatrix}\)",
    r"\(= \frac{1}{2}|2xy| = |xy|\), \(y \gt 0\)",
    r"\(\Rightarrow -2x^2 + 54 \gt 0\)",
    r"\(\Rightarrow x^2 - 27 \lt 0\)",
    r"\(\Rightarrow x \in (-3\sqrt{3}, 3\sqrt{3})\)",
    r"Area \(= |x(-2x^2 + 54)|\), \(x \in (-3\sqrt{3}, 3\sqrt{3})\)",
    r"\(= |-2x^3 + 54x|\)",
    r"\(\frac{dA}{dx} = -6x^2 + 54\)",
    r"\(\Rightarrow \frac{dA}{dx}\) is zero at \(x = 3\) or \(-3\)",
    r"\(\Rightarrow \frac{d^2A}{dx^2} = -12x\)",
    r"at \(x = 3\), \(\frac{d^2A}{dx^2} \lt 0\)",
    r"\(\Rightarrow\) Maxima at \(x = 3\)",
    r"\(\Rightarrow\) Area \(= |3(-2 \times 9 + 54)| = |36 \times 3| = 108\)"))

q(80, "Three Dimensional Geometry",
  p(r"Let \((\alpha, \beta, \gamma)\) be the foot of perpendicular from the point (1, 2, 3) on the line \(\frac{x + 3}{5} = \frac{y - 1}{2} = \frac{z + 4}{3}\). Then \(19(\alpha + \beta + \gamma)\) is equal to :"),
  opts("101", "100", "102", "99"),
  ["A"],
  p(img(80, 28, (185, 1075, 595, 1275), "Perpendicular from A(1, 2, 3) to the line (x + 3)/5 = (y - 1)/2 = (z + 4)/3 = k with foot P(α, β, γ)"),
    r"\(\Rightarrow \alpha = 5k - 3\)",
    r"\(\beta = 2k + 1\)",
    r"\(\gamma = 3k - 4\)",
    r"\(\alpha + \beta + \gamma = 10k - 6\)",
    r"AP \(\perp\) to the line",
    r"\(\Rightarrow (5\hat{i} + 2\hat{j} + 3\hat{k}) \cdot ((\alpha - 1)\hat{i} + (\beta - 2)\hat{j} + (\gamma - 3)\hat{k}) = 0\)",
    r"\(\Rightarrow 5(\alpha - 1) + 2(\beta - 2) + 3(\gamma - 3) = 0\)",
    r"\(\Rightarrow 5\alpha + 2\beta + 3\gamma - 5 - 4 - 9 = 0\)",
    r"\(5(5k - 3) + 2(2k + 1) + 3(3k - 4) = 18\)",
    r"\(\Rightarrow k(25 + 4 + 9) - 15 + 2 - 12 - 18 = 0\)",
    r"\(\Rightarrow 38k = 43\)",
    r"\(\alpha + \beta + \gamma = \left(10 \times \frac{43}{38} - 6\right) = \frac{5 \times 43}{19} - 6\)",
    r"\(19(\alpha + \beta + \gamma) = 5 \times 43 - 19 \times 6 = 215 - 114 = 101\)"))

at(29)

q(81, "Sets",
  p(r"A group of 40 students appeared in an examination of 3 subjects – Mathematics, Physics and Chemistry. It was found that all students passed in atleast one of the subjects, 20 students passed in Mathematics, 25 students passed in Physics, 16 students passed in Chemistry, atmost 11 students passed in both Mathematics and Physics, atmost 15 students passed in both Physics and Chemistry, atmost 15 students passed in both Mathematics and Chemistry. The maximum number of students passed in all the three subjects is _________."),
  [], {"value": 10, "tolerance": 0},
  p(r"\(n(M) = 20\)",
    r"\(n(P) = 25\)",
    r"\(n(C) = 16\)",
    r"\(n(M \cap P) \le 11\)",
    r"\(n(P \cap C) \le 15\)",
    r"\(n(M \cap C) \le 15\)",
    img(81, 29, (183, 862, 440, 1152), "Venn diagram of C, P and M with x students in all three"),
    r"\(11 - x \ge 0\)",
    r"\(x \le 11\)",
    r"\(x = 11\) does not satisfied the data",
    r"\(x = 10\)",
    img(81, 30, (183, 105, 435, 400), "Venn diagram: M only 9, M and P only 0, P only 15, all three 10, M and C only 1, C only 5")))

at(30)

q(82, "Integrals",
  p(r"The value of \(9\int_0^9 \left[\sqrt{\frac{10x}{x + 1}}\right]dx\), where [t] denotes the greatest integer less than or equal to t, is_______."),
  [], {"value": 155, "tolerance": 0},
  p(r"\(9\int_0^9 \left[\sqrt{\frac{10x}{x + 1}}\right]dx\)",
    r"Let \(I = \int_0^9 \left[\sqrt{\frac{10x}{x + 1}}\right]dx\)",
    r"\(\frac{10x}{x + 1} = 1 \Rightarrow x = \frac{1}{9}\)",
    r"\(\frac{10x}{x + 1} = 4 \Rightarrow x = \frac{2}{3}\)",
    r"\(\frac{10x}{x + 1} = 9 \Rightarrow x = 9\)",
    r"\(I = \int_0^{1/9} 0\,dx + \int_{1/9}^{2/3} 1\,dx + \int_{2/3}^{9} 2\,dx\)",
    r"\(= 0 + [x]_{1/9}^{2/3} + [2x]_{2/3}^{9}\)",
    r"\(I = \frac{2}{3} - \frac{1}{9} + 18 - \frac{4}{3}\)",
    r"\(\Rightarrow I = \frac{155}{9}\)",
    r"\(\Rightarrow 9I = 155\)"))

q(83, "Binomial Theorem",
  p(r"Number of integral terms in the expansion of \(\left\lbrace 7^{\left(\frac{1}{2}\right)} + 11^{\left(\frac{1}{6}\right)}\right\rbrace^{824}\) is equal to _______."),
  [], {"value": 138, "tolerance": 0},
  p(r"\(\left\lbrace 7^{\frac{1}{2}} + 11^{\frac{1}{6}}\right\rbrace^{824}\)",
    r"Number of integral term",
    r"\(T_{r+1} = {}^{824}C_r \left(7^{\frac{1}{2}}\right)^{824 - r}\left(11^{\frac{1}{6}}\right)^r\)",
    r"\(\Rightarrow\) r must be multiple of 6",
    r"\(\Rightarrow r = 0, 6, 12, \ldots, 822\)",
    r"\(\Rightarrow\) 138 term"))

at(31)

q(84, "Relations and Functions",
  p(r"Let \(A = \left\lbrace 1, 2, 3, \ldots, 7\right\rbrace\) and let P(A) denote the power set of A. If the number of functions \(f : A \rightarrow P(A)\) such that \(a \in f(a)\), \(\forall a \in A\) is \(m^n\), m and \(n \in \mathbf{N}\) and m is least, then \(m + n\) is equal to ___________."),
  [], {"value": 44, "tolerance": 0},
  p(r"\(n(P(A)) = 2^7\)",
    r"\(a \in f(a)\)",
    r"\(\Rightarrow f(a)\) will have \((2^6)\) different subsets having a in them as choice",
    r"\(\Rightarrow (2^6)^7 = 2^{42}\) function",
    r"\(m^n = 2^{42}\)",
    r"\(\Rightarrow m + n = 44\)"))

q(85, "Sequences and Series",
  p(r"Let \(\alpha = 1^2 + 4^2 + 8^2 + 13^2 + 19^2 + 26^2 + \ldots\) up to 10 terms and \(\beta = \sum\limits_{n=1}^{10} n^4\). If \(4\alpha - \beta = 55k + 40\), then k is equal to ______."),
  [], {"value": 353, "tolerance": 0},
  p(r"\(\alpha = 1^2 + 4^2 + 8^2 + 13^2 + 19^2 + 26^2 + \ldots\)",
    r"\(T_n = \left(\frac{n^2 + 3n - 2}{2}\right)^2\)",
    r"\(\sum T_n = \alpha = \sum\limits_{n=1}^{10}\left(\frac{n^2 + 3n - 2}{2}\right)^2\)",
    r"\(4\alpha = \sum\limits_{n=1}^{10}(n^2 + 3n - 2)^2\)",
    r"\(\beta = \sum\limits_{n=1}^{10} n^4\)",
    r"\(4\alpha - \beta = \sum\limits_{n=1}^{10}(9n^2 + 4 + 6n^3 - 12n - 4n^2)\)",
    r"\(= \sum\limits_{n=1}^{10}(6n^3 + 5n^2 - 12n + 4)\)",
    r"\(= 6\sum\limits_{n=1}^{10} n^3 + 5\sum\limits_{n=1}^{10} n^2 - 12\sum\limits_{n=1}^{10} n + 4\sum\limits_{n=1}^{10} 1\)",
    r"\(= 6 \times \left(\frac{10 \times 11}{2}\right)^2 + 5\left(\frac{10 \times 11 \times 21}{6}\right) - 12\left(\frac{10 \times 11}{2}\right) + 4 \times 10\)",
    r"\(= 19455 = 55k + 40\)",
    r"\(\Rightarrow k = 353\)"))

at(32)

q(86, "Three Dimensional Geometry",
  p(r"If \(d_1\) is the shortest distance between the lines \(x + 1 = 2y = -12z\), \(x = y + 2 = 6z - 6\) and \(d_2\) is the shortest distance between the lines \(\frac{x - 1}{2} = \frac{y + 8}{-7} = \frac{z - 4}{5}\), \(\frac{x - 1}{2} = \frac{y - 2}{1} = \frac{z - 6}{-3}\), then the value of \(\frac{32\sqrt{3}d_1}{d_2}\) is :"),
  [], {"value": 16, "tolerance": 0},
  p(r"\(\frac{x + 1}{-12} = \frac{y}{-6} = \frac{z}{1}\), \(\frac{x}{6} = \frac{y + 2}{6} = \frac{z - 1}{1}\)",
    r"\(A_1(-1, 0, 0)\), \(A_2(0, -2, 1)\), \(\overrightarrow{A_1A_2} = \hat{i} - 2\hat{j} + \hat{k}\)",
    r"\(\vec{n}_1 = (-12\hat{i} - 6\hat{j} + \hat{k})\), \(\vec{n}_2 = 6\hat{i} + 6\hat{j} + \hat{k}\)",
    r"\(\vec{n}_1 \times \vec{n}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ -12 & -6 & 1 \\ 6 & 6 & 1 \end{vmatrix} = 6(-2\hat{i} + 3\hat{j} - 6\hat{k})\)",
    r"\(\Rightarrow |\vec{n}_1 \times \vec{n}_2| = 42\)",
    r"\(d_1 = \left|\frac{\overrightarrow{A_1A_2} \cdot (\vec{n}_1 \times \vec{n}_2)}{|\vec{n}_1 \times \vec{n}_2|}\right| = \left|\frac{6(-2 - 6 - 6)}{7 \times 6}\right| = 2\)",
    r"\(\because \frac{x - 1}{2} = \frac{y + 8}{-7} = \frac{z - 4}{5}\), \(\frac{x - 1}{2} = \frac{y - 2}{1} = \frac{z - 6}{-3}\)",
    r"\(A_3 = (1, -8, 4)\), \(A_4 = (1, 2, 6)\), \(\overrightarrow{A_3A_4} = 10\hat{j} + 2\hat{k}\)",
    r"\(\vec{n}_3 \times \vec{n}_4 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & -7 & 5 \\ 2 & 1 & -3 \end{vmatrix} = 16\hat{i} + 16\hat{j} + 16\hat{k}\)",
    r"\(\Rightarrow |\vec{n}_3 \times \vec{n}_4| = 16\sqrt{3}\)",
    r"\(d_2 = \left|\frac{\overrightarrow{A_3A_4} \cdot (\vec{n}_3 \times \vec{n}_4)}{|\vec{n}_3 \times \vec{n}_4|}\right| = \frac{16(10 + 2)}{16\sqrt{3}} = \frac{12}{\sqrt{3}}\)",
    r"\(\Rightarrow \frac{32\sqrt{3}d_1}{d_2} = \frac{32\sqrt{3} \times 2 \times \sqrt{3}}{12} = 16\)"))

q(87, "Continuity and Differentiability",
  p(r"If the function \(f(x) = \begin{cases} \frac{1}{|x|}, & |x| \ge 2 \\ ax^2 + 2b, & |x| \lt 2 \end{cases}\) is differentiable on R, then \(48(a + b)\) is equal to _________ ."),
  [], {"value": 15, "tolerance": 0},
  p(r"\(f(x) = \begin{cases} \frac{1}{|x|}, & |x| \ge 2 \\ ax^2 + 2b, & |x| \lt 2 \end{cases}\)",
    r"\(f(x) = \begin{cases} -\frac{1}{x}, & x \le -2 \\ ax^2 + 2b, & -2 \lt x \lt 2 \\ \frac{1}{x}, & x \ge 2 \end{cases}\)",
    r"\(\Rightarrow f'(x) = \begin{cases} \frac{1}{x^2}, & x \le -2 \\ 2ax, & -2 \lt x \lt 2 \\ -\frac{1}{x^2}, & x \ge 2 \end{cases}\)",
    r"f(x) is continuous at \(x = -2 \Rightarrow \frac{1}{2} = 4a + 2b\)",
    r"f(x) is continuous at \(x = 2 \Rightarrow \frac{1}{2} = 4a + 2b\)",
    r"f(x) is differentiable at \(x = -2 \Rightarrow \frac{1}{4} = -4a\)",
    r"f(x) is differentiable at \(x = 2 \Rightarrow 4a = -\frac{1}{4}\)",
    r"\(\Rightarrow a = -\frac{1}{16}, b = \frac{3}{8}\)",
    r"\(\Rightarrow 48(a + b) = -3 + 18 = 15\)"))

at(33)

q(88, "Conic Sections",
  p(r"Let the latus rectum of the hyperbola \(\frac{x^2}{9} - \frac{y^2}{b^2} = 1\) subtend an angle of \(\frac{\pi}{3}\) at the centre of the hyperbola. If \(b^2\) is equal to \(\frac{l}{m}(1 + \sqrt{n})\), where \(l\) and m are co-prime numbers, then \(l^2 + m^2 + n^2\) is equal to ___________."),
  [], {"value": 182, "tolerance": 0},
  p(img(88, 33, (183, 735, 615, 1005), "Hyperbola with latus rectum through (ae, 0) ending at (ae, b²/a), making angle π/6 with the x-axis at the centre O"),
    r"\(\Rightarrow \tan\frac{\pi}{6} = \frac{b^2}{a^2e} \Rightarrow \frac{b^2}{9e} = \frac{1}{\sqrt{3}} \Rightarrow e = \frac{\sqrt{3}b^2}{9}\)",
    r"\(e^2 = 1 + \frac{b^2}{a^2}\)",
    r"\(e^2 = 1 + \frac{b^2}{9} \Rightarrow \frac{3b^4}{81} = 1 + \frac{b^2}{9}\)",
    r"\(\Rightarrow b^4 - 3b^2 - 27 = 0\)",
    r"\(b^2 = \frac{3 \pm \sqrt{9 + 108}}{2}\)",
    r"\(b^2 = \frac{3 + 3\sqrt{13}}{2} = \frac{3}{2}(1 + \sqrt{13})\)",
    r"\(\Rightarrow l = 3, m = 2, n = 13\)",
    r"\(\Rightarrow l^2 + m^2 + n^2 = 182\)"))

at(34)

q(89, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \((1 - x^2)dy = \left[xy + (x^3 + 2)\sqrt{3(1 - x^2)}\right]dx\), \(-1 \lt x \lt 1\), \(y(0) = 0\). If \(y\left(\frac{1}{2}\right) = \frac{m}{n}\), m and n are co-prime numbers, then \(m + n\) is equal to ________."),
  [], {"value": 97, "tolerance": 0},
  p(r"\(\frac{dy}{dx} + \left(\frac{x}{x^2 - 1}\right)y = \frac{(x^3 + 2)\sqrt{3}}{\sqrt{1 - x^2}}\)",
    r"I.F. \(= e^{\int \frac{x}{x^2 - 1}dx} = e^{\frac{1}{2}\ln|x^2 - 1|} = \sqrt{1 - x^2}\)",
    r"Solution of D.E.",
    r"\(y \cdot \sqrt{1 - x^2} = \int \sqrt{3}(x^3 + 2)\,dx + C\)",
    r"\(y \cdot \sqrt{1 - x^2} = \sqrt{3}\left(\frac{x^4}{4} + 2x\right) + C\)",
    r"\(\because y(0) = 0 \Rightarrow C = 0\)",
    r"\(y\sqrt{1 - x^2} = \sqrt{3}\left(\frac{x^4}{4} + 2x\right)\)",
    r"\(\Rightarrow y\left(\frac{1}{2}\right) = \frac{\sqrt{3}\left(\frac{1}{64} + 1\right)}{\frac{\sqrt{3}}{2}} = \frac{65}{32}\)",
    r"\(\Rightarrow m + n = 97\)"))

q(90, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta \in \mathbf{N}\) be roots of the equation \(x^2 - 70x + \lambda = 0\). Where \(\frac{\lambda}{2}, \frac{\lambda}{3} \notin \mathbf{N}\). If \(\lambda\) assumes the minimum possible value, then \(\frac{(\sqrt{\alpha - 1} + \sqrt{\beta - 1})(\lambda + 35)}{|\alpha - \beta|}\) is equal to :"),
  [], {"value": 60, "tolerance": 0},
  p(r"\(x^2 - 70x + \lambda = 0\)",
    r"\(\alpha + \beta = 70\), \(\alpha\beta = \lambda\)",
    r"\(\because \frac{\lambda}{2}, \frac{\lambda}{3} \notin \mathbf{N}\), \(\alpha, \beta \in \mathbf{N}\)",
    r"\(\Rightarrow \lambda\) is not divisible by 2 or 3",
    r"\(\Rightarrow \alpha, \beta\) not divisible by 2 or 3",
    r"\(\lambda = \alpha(70 - \alpha) \Rightarrow \frac{d\lambda}{d\alpha} = 70 - 2\alpha\)",
    r"\(\lambda\) is increasing when \(\alpha \le 35\)",
    r"\(\Rightarrow \lambda\) is minimum when \(\alpha = 5\) or \(\alpha = 65\)",
    r"When \(\alpha = 1\), \(\beta = 69\) (divisible by 3) not possible",
    r"\(\alpha \ne 2, \alpha \ne 3, \alpha \ne 4\)",
    r"\(\Rightarrow \alpha = 5, \beta = 65\)",
    r"\(\Rightarrow \frac{(\sqrt{\alpha - 1} + \sqrt{\beta - 1})(\lambda + 35)}{|\alpha - \beta|} = \frac{(2 + 8) \cdot (5 \times 65 + 35)}{60} = 60\)"))


paper.save()
