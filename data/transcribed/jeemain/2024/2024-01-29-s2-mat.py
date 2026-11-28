"""29 Jan 2024 Shift 2, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-29-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(19)

q(61, "Differential Equations",
  p(r"If \(\sin\left(\frac{y}{x}\right) = \log_e|x| + \frac{\alpha}{2}\) is the solution of the differential equation \(x\cos\left(\frac{y}{x}\right)\frac{dy}{dx} = y\cos\left(\frac{y}{x}\right) + x\) and \(y(1) = \frac{\pi}{3}\), then \(\alpha^2\) is equal to"),
  opts("4", "9", "3", "12"),
  ["C"],
  p(r"\(x\cos\left(\frac{y}{x}\right)\frac{dy}{dx} - y\cos\left(\frac{y}{x}\right) = x\)",
    r"\(\Rightarrow \cos\left(\frac{y}{x}\right)\left[x\frac{dy}{dx} - y\right] = x\)",
    r"\(\Rightarrow \cos\left(\frac{y}{x}\right)\left[\frac{x\frac{dy}{dx} - y}{x^2}\right] = \frac{1}{x}\)",
    r"Let \(\frac{y}{x} = t\)",
    r"\(\frac{x\frac{dy}{dx} - y}{x^2} = \frac{dt}{dx}\)",
    r"\(\Rightarrow \cos t\frac{dt}{dx} = \frac{1}{x}\)",
    r"\(\Rightarrow \int \cos t\, dt = \int \frac{1}{x}dx\)",
    r"\(\Rightarrow \sin t = \ln|x| + C\)",
    r"\(y(1) = \frac{\pi}{3}\)",
    r"\(\Rightarrow \sin\frac{\pi}{3} = 0 + C \Rightarrow C = \frac{\sqrt{3}}{2}\)",
    r"\(\therefore\) Solution is \(\sin\frac{y}{x} = \ln|x| + \frac{\sqrt{3}}{2}\)",
    r"\(\therefore \alpha^2 = 3\)"))

at(20)

q(62, "Application of Derivatives",
  p(r"The function \(f(x) = \frac{x}{x^2 - 6x - 16}\), \(x \in \mathbb{R} - \left\lbrace -2, 8\right\rbrace\)"),
  opts(r"Decreases in \((-2, 8)\) and increases in \((-\infty, -2) \cup (8, \infty)\)",
       r"Decreases \((-\infty, -2) \cup (-2, 8) \cup (8, \infty)\)",
       r"Increase in \((-\infty, -2) \cup (-2, 8) \cup (8, \infty)\)",
       r"Decrease \((-\infty, -2)\) and increases in \((8, \infty)\)"),
  ["B"],
  p(r"\(f(x) = \frac{x}{x^2 - 6x - 16}\)",
    r"\(f'(x) = \frac{(x^2 - 6x - 16) - x(2x - 6)}{(x^2 - 6x - 16)^2}\)",
    r"\(= \frac{x^2 - 6x - 16 - 2x^2 + 6x}{(x^2 - 6x - 16)^2}\)",
    r"\(= \frac{-x^2 - 16}{(x^2 - 6x - 16)^2} \lt 0 \;\forall\, x \in D_f\)",
    r"\(\therefore f(x)\) is decreasing in \((-\infty, -2) \cup (-2, 8) \cup (8, \infty)\)"))

q(63, "Three Dimensional Geometry",
  p(r"Let P(3, 2, 3), Q(4, 6, 2) and R(7, 3, 2) be the vertices of \(\Delta PQR\). Then, the angle \(\angle QPR\) is"),
  opts(r"\(\frac{\pi}{6}\)", r"\(\cos^{-1}\left(\frac{7}{18}\right)\)", r"\(\frac{\pi}{3}\)", r"\(\cos^{-1}\left(\frac{1}{18}\right)\)"),
  ["C"],
  p(r"P(3, 2, 3), Q(4, 6, 2), R(7, 3, 2)",
    r"Direction ratio of PR = 4, 1, \(-1\)",
    r"Direction ratio of PQ = 1, 4, \(-1\)",
    r"\(\cos(\angle QPR) = \left|\frac{1 \times 4 + 4 \times 1 + 1 \times 1}{\sqrt{16 + 1 + 1}\sqrt{1 + 16 + 1}}\right|\)",
    r"\(\cos(\angle QPR) = \frac{1}{2}\)",
    r"\(\Rightarrow \angle QPR = \cos^{-1}\left(\frac{1}{2}\right)\)",
    r"\(\Rightarrow \angle QPR = \frac{\pi}{3}\)"))

at(21)

q(64, "Inverse Trigonometric Functions",
  p(r"Let \(x = \frac{m}{n}\) (m, n are co-prime natural numbers) be a solution of the equation \(\cos(2\sin^{-1}x) = \frac{1}{9}\) and let \(\alpha, \beta\) \((\alpha \gt \beta)\) be the roots of the equation \(mx^2 - nx - m + n = 0\). Then the point \((\alpha, \beta)\) lies on the line"),
  opts(r"\(5x + 8y = 9\)", r"\(5x - 8y = -9\)", r"\(3x + 2y = 2\)", r"\(3x - 2y = -2\)"),
  ["A"],
  p(r"\(\cos(2\sin^{-1}x) = \frac{1}{9}\), \(x \gt 0\)",
    r"\(\because x \gt 0\)",
    r"\(\sin^{-1}x = \theta \in\) 1<sup>st</sup> Quadrant",
    r"\(\Rightarrow \cos 2\theta = \frac{1}{9}\)",
    r"\(= 1 - 2\sin^2\theta = \frac{1}{9}\)",
    r"\(\Rightarrow \sin^2\theta = \frac{4}{9}\)",
    r"\(\Rightarrow x^2 = \frac{4}{9}\)",
    r"\(\Rightarrow x = \frac{2}{3} = \frac{m}{n}\)",
    r"\(\Rightarrow m = 2\) and \(n = 3\)",
    r"\(mx^2 - nx - m + n = 0\)",
    r"\(\Rightarrow 2x^2 - 3x + 1 = 0\)",
    r"Roots are \(1, \frac{1}{2}\)",
    r"\(\alpha = 1, \beta = \frac{1}{2}\)",
    r"So, \((\alpha, \beta) = \left(1, \frac{1}{2}\right)\)",
    r"and \((\alpha, \beta)\) lies on \(5x + 8y = 9\)",
    r"Hence, option (1) is correct"))

q(65, "Trigonometric Functions",
  p(r"The sum of the solution \(x \in \mathbb{R}\) of the equation \(\frac{3\cos 2x + \cos^3 2x}{\cos^6 x - \sin^6 x} = x^3 - x^2 + 6\) is"),
  opts("3", "1", r"\(-1\)", "0"),
  ["C"],
  p(r"Given : \(\frac{3\cos 2x + \cos^3 2x}{\cos^6 x - \sin^6 x} = x^3 - x^2 + 6\)",
    r"\(\Rightarrow \frac{\cos 2x(3 + \cos^2 2x)}{(\cos^2 x - \sin^2 x)[\sin^4 x + \cos^4 x + \sin^2 x\cos^2 x]} = x^3 - x^2 + 6\)",
    r"\(\Rightarrow \frac{3 + \cos^2 2x}{1 - \sin^2 x\cos^2 x} = x^3 - x^2 + 6\)",
    r"\(\Rightarrow 4\left(\frac{3 + \cos^2 2x}{4 - \sin^2 2x}\right) = x^3 - x^2 + 6\)",
    r"\(\Rightarrow x^3 - x^2 + 2 = 0\)",
    r"\(\Rightarrow (x + 1)(x^2 - 2x + 2) = 0\)",
    r"\(\Rightarrow (x + 1)((x - 1)^2 + 1) = 0\)",
    r"\(\therefore\) Sum of solution = \(-1\)"))

at(22)

q(66, "Complex Numbers and Quadratic Equations",
  p(r"Let r and \(\theta\) respectively be the modulus and amplitude of the complex number \(z = 2 - i\left(2\tan\frac{5\pi}{8}\right)\), then \((r, \theta)\) is equal to"),
  opts(r"\(\left(2\sec\frac{3\pi}{8}, \frac{5\pi}{8}\right)\)", r"\(\left(2\sec\frac{5\pi}{8}, \frac{3\pi}{8}\right)\)",
       r"\(\left(2\sec\frac{11\pi}{8}, \frac{11\pi}{8}\right)\)", r"\(\left(2\sec\frac{3\pi}{8}, \frac{3\pi}{8}\right)\)"),
  ["D"],
  p(r"\(z = 2 - 2i\frac{\sin\frac{5\pi}{8}}{\cos\frac{5\pi}{8}}\)",
    r"\(= \frac{2}{\cos\frac{5\pi}{8}}\left(\cos\frac{5\pi}{8} - i\sin\frac{5\pi}{8}\right)\)",
    r"\(= 2\sec\frac{5\pi}{8}\, e^{i\left(\frac{-5\pi}{8}\right)}\)",
    r"\(= \left(2\sec\frac{3\pi}{8}\right)e^{i\pi}e^{i\left(\frac{-5\pi}{8}\right)}\)",
    r"\(= 2\sec\frac{3\pi}{8}\, e^{i\frac{3\pi}{8}}\)",
    r"\(\therefore r = 2\sec\frac{3\pi}{8}, \theta = \frac{3\pi}{8}\)"))

q(67, "Straight Lines",
  p(r"Let A be the point of intersection of the lines \(3x + 2y = 14\), \(5x - y = 6\) and B be the point of intersection of the lines \(4x + 3y = 8\), \(6x + y = 5\). The distance of the point P(5, \(-2\)) from the line AB is"),
  opts(r"\(\frac{5}{2}\)", "8", "6", r"\(\frac{13}{2}\)"),
  ["C"],
  p(r"A is point of intersection of line \(3x + 2y = 14\) and \(5x - y = 6\)",
    r"On solving, \(3x + 2y = 14\) and \(10x - 2y = 12\) give \(13x = 26\)",
    r"\(x = 2\) and \(y = 4\)",
    r"Point A (2, 4)",
    r"Similarly, B is: \(4x + 3y = 8\) and \(18x + 3y = 15\) give \(14x = 7\)",
    r"\(x = \frac{1}{2}\) and \(y = 2\)",
    r"Point B \(\left(\frac{1}{2}, 2\right)\)",
    r"\(\therefore\) Line AB is \(y - 4 = \frac{-2}{-\frac{3}{2}}(x - 2)\)",
    r"\(y - 4 = \frac{4}{3}(x - 2)\)",
    r"\(3y - 12 = 4x - 8\)",
    r"\(4x - 3y + 4 = 0\)",
    r"\(\therefore\) Distance of P (5, \(-2\)) from AB is",
    r"\(= \frac{|4(5) - 3(-2) + 4|}{\sqrt{(4)^2 + (-3)^2}}\)",
    r"\(= \frac{|20 + 6 + 4|}{5}\)",
    r"\(= 6\)"))

at(23)

q(68, "Probability",
  p(r"An integer is chosen at random from the integers 1, 2, 3, ..., 50. The probability that the chosen integer is a multiple of atleast one of 4, 6 and 7 is"),
  opts(r"\(\frac{14}{25}\)", r"\(\frac{8}{25}\)", r"\(\frac{21}{50}\)", r"\(\frac{9}{50}\)"),
  ["C"],
  p(r"Take P(A) = Probability that number is multiple of 4",
    r"P(B) = Probability that number is multiple of 6",
    r"P(C) = Probability that number is multiple of 7",
    r"\(P(A) = \frac{12}{50}, P(B) = \frac{8}{50}\) and \(P(C) = \frac{7}{50}\)",
    r"\(P(A \cap B) = \frac{4}{50}\) (Multiple of 12)",
    r"\(P(B \cap C) = \frac{1}{50}\) (Multiple of 42)",
    r"\(P(A \cap C) = \frac{1}{50}\) (Multiple of 28)",
    r"\(P(A \cap B \cap C) = 0\) (Multiple of 84)",
    r"\(P(A \cup B \cup C) = P(A) + P(B) + P(C) - P(A \cap B) - P(B \cap C) - P(A \cap C) + P(A \cap B \cap C)\)",
    r"\(= \frac{12}{50} + \frac{8}{50} + \frac{7}{50} - \frac{4}{50} - \frac{1}{50} - \frac{1}{50} + 0 = \frac{21}{50}\)"))

q(69, "Vector Algebra",
  p(r"Let a unit vector \(\hat{u} = x\hat{i} + y\hat{j} + z\hat{k}\) make angles \(\frac{\pi}{2}, \frac{\pi}{3}\) and \(\frac{2\pi}{3}\) with the vectors \(\frac{1}{\sqrt{2}}\hat{i} + \frac{1}{\sqrt{2}}\hat{k}\), \(\frac{1}{\sqrt{2}}\hat{j} + \frac{1}{\sqrt{2}}\hat{k}\) and \(\frac{1}{\sqrt{2}}\hat{i} + \frac{1}{\sqrt{2}}\hat{j}\) respectively, if \(\vec{v} = \frac{1}{\sqrt{2}}\hat{i} + \frac{1}{\sqrt{2}}\hat{j} + \frac{1}{\sqrt{2}}\hat{k}\), then \(|\hat{u} - \vec{v}|^2\) is equal to"),
  opts("9", "7", r"\(\frac{11}{2}\)", r"\(\frac{5}{2}\)"),
  ["D"],
  p(r"\(\frac{x}{\sqrt{2}} + \frac{z}{\sqrt{2}} = 0\) ...(1)",
    r"\(\frac{y}{\sqrt{2}} + \frac{z}{\sqrt{2}} = \frac{1}{2}\) ...(2)",
    r"\(\frac{x}{\sqrt{2}} + \frac{y}{\sqrt{2}} = \frac{-1}{2}\) ...(3)",
    r"From (1) and (3)",
    r"\(\frac{y}{\sqrt{2}} - \frac{z}{\sqrt{2}} = -\frac{1}{2}\) ...(4)",
    r"From (2) and (4)",
    r"\(\sqrt{2}y = 0\)",
    r"\(y = 0\)",
    r"and \(z = \frac{1}{\sqrt{2}}, x = -\frac{1}{\sqrt{2}}\)",
    r"\(\therefore \vec{v} - \vec{u} = \sqrt{2}\hat{i} + \frac{1}{\sqrt{2}}\hat{j}\)",
    r"\(|\vec{v} - \vec{u}| = \sqrt{2 + \frac{1}{2}}\)",
    r"\(|\vec{v} - \vec{u}| = \sqrt{\frac{5}{2}}\)",
    r"\(\therefore |\vec{v} - \vec{u}|^2 = \frac{5}{2}\)"))

at(24)

q(70, "Sequences and Series",
  p(r"If each term of a geometric progression \(a_1, a_2, a_3, \ldots\) with \(a_1 = \frac{1}{8}\) and \(a_2 \neq a_1\), is arithmetic mean of the next two terms and \(S_n = a_1 + a_2 + \ldots + a_n\), then \(S_{20} - S_{18}\) is equal to"),
  opts(r"\(-2^{18}\)", r"\(2^{18}\)", r"\(-2^{15}\)", r"\(2^{15}\)"),
  ["C"],
  p(r"Given \(a_1 = \frac{1}{8}\)",
    r"\(a, ar, ar^2, ar^3, \ldots\)",
    r"Also, \(a_2\) is arithmetic mean of next two terms",
    r"\(\therefore 2ar = ar^2 + ar^3\)",
    r"\(2ar = r(ar + ar^2)\)",
    r"\(2a = ar + ar^2\)",
    r"\(2 = r + r^2\)",
    r"\(r^2 + r - 2 = 0\)",
    r"\((r + 2)(r - 1) = 0\)",
    r"\(r \neq 1\)",
    r"\(\Rightarrow r = -2\)",
    r"\(\therefore S_{20} - S_{18} = \frac{a(1 - r^{20})}{1 - r} - \frac{a(1 - r^{18})}{1 - r}\)",
    r"\(= \frac{1}{8}\left(\frac{1}{3}(1 - r^{20} - 1 + r^{18})\right)\)",
    r"\(= \frac{1}{24} \cdot 2^{18}(1 - 4)\)",
    r"\(= \frac{-2^{18}}{8} \Rightarrow -2^{15}\)"))

at(25)

q(71, "Determinants",
  p(r"Let \(A = \begin{bmatrix} 2 & 1 & 2 \\ 6 & 2 & 11 \\ 3 & 3 & 2 \end{bmatrix}\) and \(P = \begin{bmatrix} 1 & 2 & 0 \\ 5 & 0 & 2 \\ 7 & 1 & 5 \end{bmatrix}\). The sum of the prime factors of \(|P^{-1}AP - 2I|\) is equal to"),
  opts("26", "27", "66", "23"),
  ["A"],
  p(r"\(|P^{-1}AP - 2I|\)",
    r"\(= |P^{-1}AP - 2(P^{-1}P)|\)",
    r"\(= |P^{-1}|\,|AP - 2P|\)",
    r"\(= |P^{-1}|\,|A - 2I|\,|P|\)",
    r"\(= |A - 2I|\)",
    r"\(A = \begin{bmatrix} 2 & 1 & 2 \\ 6 & 2 & 11 \\ 3 & 3 & 2 \end{bmatrix}\)",
    r"\(A - 2I = \begin{bmatrix} 0 & 1 & 2 \\ 6 & 0 & 11 \\ 3 & 3 & 0 \end{bmatrix}\)",
    r"\(|A - 2I| = -1(-33) + 2(18)\)",
    r"\(= 69\)",
    r"Prime factors of 69 = 3, 23",
    r"Sum = 26"))

q(72, "Permutations and Combinations",
  p(r"Number of ways of arranging 8 identical books into 4 identical shelves where any number of shelves may remain empty is equal to"),
  opts("15", "18", "12", "16"),
  ["A"],
  p(r"Given that 8 identical books have to be arranged in 4 identical shelves.",
    r"<table><tr><th>I</th><th>II</th><th>III</th><th>IV</th></tr>"
    r"<tr><td>8</td><td>0</td><td>0</td><td>0</td></tr>"
    r"<tr><td>7</td><td>1</td><td>0</td><td>0</td></tr>"
    r"<tr><td>6</td><td>2</td><td>0</td><td>0</td></tr>"
    r"<tr><td>6</td><td>1</td><td>1</td><td>0</td></tr>"
    r"<tr><td>5</td><td>3</td><td>0</td><td>0</td></tr>"
    r"<tr><td>5</td><td>2</td><td>1</td><td>0</td></tr>"
    r"<tr><td>5</td><td>1</td><td>1</td><td>1</td></tr>"
    r"<tr><td>4</td><td>4</td><td>0</td><td>0</td></tr>"
    r"<tr><td>4</td><td>3</td><td>1</td><td>0</td></tr>"
    r"<tr><td>4</td><td>2</td><td>2</td><td>0</td></tr>"
    r"<tr><td>4</td><td>2</td><td>1</td><td>1</td></tr>"
    r"<tr><td>3</td><td>3</td><td>2</td><td>0</td></tr>"
    r"<tr><td>3</td><td>3</td><td>1</td><td>1</td></tr>"
    r"<tr><td>3</td><td>2</td><td>2</td><td>1</td></tr>"
    r"<tr><td>2</td><td>2</td><td>2</td><td>2</td></tr></table>",
    r"Total 15 cases are possible."))

at(26)

q(73, "Vector Algebra",
  p(r"Let \(\overrightarrow{OA} = \vec{a}\), \(\overrightarrow{OB} = 12\vec{a} + 4\vec{b}\), and \(\overrightarrow{OC} = \vec{b}\) where O is the origin, If S is the parallelogram with adjacent sides OA and OC, then \(\frac{\text{area of the quadrilateral OABC}}{\text{area of S}}\) is equal to _______"),
  opts("6", "7", "10", "8"),
  ["D"],
  p(r"\(S = |\overrightarrow{OA} \times \overrightarrow{OC}| = |\vec{a} \times \vec{b}|\)",
    r"Area of quadrilateral OABC",
    r"\(= \frac{1}{2}|\overrightarrow{CA} \times \overrightarrow{OB}|\)",
    r"\(= \frac{1}{2}|(\vec{b} - \vec{a}) \times (12\vec{a} + 4\vec{b})|\)",
    r"\(= \frac{1}{2} \cdot 16|\vec{a} \times \vec{b}|\)",
    r"Required ratio = 8"))

q(74, "Statistics",
  p(r"If the mean and variance of five observations are \(\frac{24}{5}\) and \(\frac{194}{25}\) respectively and the mean of the first four observations is \(\frac{7}{2}\), then the variance of the first four observation in equal to"),
  opts(r"\(\frac{77}{12}\)", r"\(\frac{105}{4}\)", r"\(\frac{4}{5}\)", r"\(\frac{5}{4}\)"),
  ["D"],
  p(r"\(n = 5\)",
    r"Mean \(\bar{x} = \frac{24}{5}\)",
    r"Take data as \(x_1, x_2, x_3, x_4, x_5\)",
    r"So, \(x_1 + x_2 + x_3 + x_4 + x_5 = 24\)",
    r"Mean of first 4 observation is \(\frac{7}{2}\)",
    r"\(x_1 + x_2 + x_3 + x_4 = 14\)",
    r"\(\Rightarrow x_5 = 10\)",
    r"Variance of first 5 observations.",
    r"\(\frac{\sum_{i=1}^{5} x_i^2}{n} - (\bar{x})^2 = \frac{194}{25}\)",
    r"\(\frac{\sum_{i=1}^{5} x_i^2}{5} - \frac{576}{25} = \frac{194}{25}\)",
    r"\(\Rightarrow 5\sum_{i=1}^{5} x_i^2 - 576 = 194\)",
    r"\(\Rightarrow 5\sum_{i=1}^{5} x_i^2 = 770\)",
    r"\(\Rightarrow x_1^2 + x_2^2 + x_3^2 + x_4^2 + 100 = 154\)",
    r"\(\Rightarrow \sum_{i=1}^{4} x_i^2 = 54\)",
    r"Variance of first 4 terms :",
    r"\(\frac{\sum_{i=1}^{4} x_i^2}{4} - \frac{49}{4} = \frac{54 - 49}{4} = \frac{5}{4}\)"))

at(27)

q(75, "Straight Lines",
  p(r"The distance of the point (2, 3) from the line \(2x - 3y + 28 = 0\), measured parallel to the line \(\sqrt{3}x - y + 1 = 0\), is equal to"),
  opts(r"\(4\sqrt{2}\)", r"\(6\sqrt{3}\)", r"\(3 + 4\sqrt{2}\)", r"\(4 + 6\sqrt{3}\)"),
  ["D"],
  p(r"Given line \(y = \sqrt{3}x + 1\)",
    r"Inclination = \(\frac{\pi}{3}\)",
    r"Any point on line though (2, 3) and parallel to given line.",
    r"\(P\left(2 + r\cos\frac{\pi}{3}, 3 + r\sin\frac{\pi}{3}\right) \equiv \left(2 + \frac{r}{2}, 3 + \frac{r\sqrt{3}}{2}\right)\)",
    r"If P lies on \(2x - 3y + 28 = 0\)",
    r"\(2\left(2 + \frac{r}{2}\right) - 3\left(3 + \frac{r\sqrt{3}}{2}\right) + 28 = 0\)",
    r"\(\Rightarrow |r| = 4 + 6\sqrt{3}\) = Required distance"))

q(76, "Application of Derivatives",
  p(r"The function \(f(x) = 2x + 3(x)^{\frac{2}{3}}\), \(x \in \mathbb{R}\), has"),
  opts("Exactly one point of local minima and no point of local maxima",
       "Exactly one point of local maxima and no point of local minima",
       "Exactly two points of local maxima and exactly one point of local minima",
       "Exactly one point of local maxima and exactly one point of local minima"),
  ["D"],
  p(r"\(f(x) = 2x + 3x^{\frac{2}{3}}\), \(x \in \mathbb{R}\)",
    r"\(f'(x) = 2 + 3\left(\frac{2}{3}\right)x^{-\frac{1}{3}}\)",
    r"\(= 2\left(1 + \frac{1}{x^{\frac{1}{3}}}\right) = \frac{2\left(x^{\frac{1}{3}} + 1\right)}{x^{\frac{1}{3}}}\)",
    r"Sign of \(f'(x)\): \(+\) for \(x \lt -1\), \(-\) for \(-1 \lt x \lt 0\), \(+\) for \(x \gt 0\)",
    r"\(f'(x)\) changes from +ve to \(-\)ve at \(x = -1\)",
    r"\(\Rightarrow\) point of local maxima",
    r"\(f'(x)\) changes from \(-\)ve to +ve at \(x = 0\)",
    r"\(\Rightarrow\) point of local minima"))

at(28)

q(77, "Continuity and Differentiability",
  p(r"Let \(y = \log_e\left(\frac{1 - x^2}{1 + x^2}\right)\), \(-1 \lt x \lt 1\). Then at \(x = \frac{1}{2}\), the value of \(225(y' - y'')\) is equal to"),
  opts("742", "746", "732", "736"),
  ["D"],
  p(r"\(y = \ln\left(\frac{1 - x^2}{1 + x^2}\right)\), \(x \in (-1, 1)\)",
    r"\(\frac{dy}{dx} = \frac{d}{dx}\left(\ln(1 - x^2)\right) - \frac{d}{dx}\left(\ln(1 + x^2)\right)\)",
    r"\(= \frac{1}{(1 - x^2)}(-2x) - \frac{(2x)}{(1 + x^2)}\)",
    r"\(= -2x\left[\frac{1}{1 - x^2} + \frac{1}{1 + x^2}\right] = \frac{-4x}{1 - x^4}\)",
    r"\(y' = \frac{-4x}{1 - x^4}\)",
    r"\(y'' = \frac{d}{dx}\left(\frac{-4x}{1 - x^4}\right) = \frac{(1 - x^4)[-4] - [-4x][-4x^3]}{(1 - x^4)^2}\)",
    r"\(= (-4)\frac{[1 - x^4 + 4x^4]}{(1 - x^4)^2}\)",
    r"\(= \frac{(-4)(1 + 3x^4)}{(1 - x^4)^2}\)",
    r"At \(x = \frac{1}{2}\)",
    r"\(y' = \frac{-2}{1 - \frac{1}{16}} = \frac{-32}{15}\),",
    r"\(y'' = \frac{(-4)\left[1 + \frac{3}{16}\right]}{\left(1 - \frac{1}{16}\right)^2} = \frac{(16)(-4)(19)}{225}\)",
    r"\(225(y' - y'') = 225\left[\frac{-32}{15} + \frac{16 \times 4 \times 19}{225}\right]\)",
    r"\(= 16 \times 4 \times 19 - 32 \times 15\)",
    r"\(= 32[38 - 15] = 32 \times 23\)",
    r"\(= 736\)"))

q(78, "Integrals",
  p(r"If \(\int \frac{\sin^{\frac{3}{2}}x + \cos^{\frac{3}{2}}x}{\sqrt{\sin^3 x\cos^3 x\sin(x - \theta)}}dx = A\sqrt{\cos\theta\tan x - \sin\theta} + B\sqrt{\cos\theta - \sin\theta\cot x} + C\),",
    r"Where C is the integration constant, then AB is equal to"),
  opts(r"\(2\sec\theta\)", r"\(4\,\text{cosec}(2\theta)\)", r"\(4\sec\theta\)", r"\(8\,\text{cosec}(2\theta)\)"),
  ["D"],
  p(r"\(I = \int \frac{\left(\sin^{\frac{3}{2}}x + \cos^{\frac{3}{2}}x\right)dx}{\sqrt{\sin^3 x\cos^3 x\sin(x - \theta)}}\)",
    r"\(I = \int \frac{\sec^{\frac{3}{2}}x\,dx}{\sqrt{\sin(x - \theta)}} + \int \frac{\text{cosec}^{\frac{3}{2}}x\,dx}{\sqrt{\sin(x - \theta)}}\)",
    r"\(I = \int \frac{\sec^2 x\,dx}{\sqrt{\sec x\sin(x - \theta)}} + \int \frac{\text{cosec}^2 x\,dx}{\sqrt{\text{cosec}\,x\sin(x - \theta)}}\)",
    r"\(I = \int \frac{\sec^2 x\,dx}{\sqrt{\tan x\cos\theta - \sin\theta}} + \int \frac{\text{cosec}^2 x\,dx}{\sqrt{\cos\theta - \cot x\sin\theta}}\)",
    r"\(= I_1 + I_2\)",
    r"\(I_1 = \int \frac{\sec^2 x\,dx}{\sqrt{\tan x\cos\theta - \sin\theta}}\)",
    r"Let \(\tan x\cos\theta - \sin\theta = t^2\)",
    r"\(\Rightarrow \sec^2 x\,dx = \frac{2t\,dt}{\cos\theta}\)",
    r"\(I_1 = \int \frac{\frac{2t\,dt}{\cos\theta}}{t} = \frac{2t}{\cos\theta} + C_1 = \frac{2}{\cos\theta}\sqrt{\tan x\cos\theta - \sin\theta} + C_1\)",
    r"\(I_2 = \frac{2}{\sin\theta}\sqrt{\cos\theta - \sin\theta\cot x} + C_2\)",
    r"\(\Rightarrow I_1 + I_2 \Rightarrow B = \frac{2}{\sin\theta}, A = \frac{2}{\cos\theta}\)",
    r"\(\Rightarrow AB = \frac{4}{\sin\theta\cos\theta} = 8\,\text{cosec}\,2\theta\)"))

at(29)

q(79, "Relations and Functions",
  p(r"If R is the smallest equivalence relation on the set \(\left\lbrace 1, 2, 3, 4\right\rbrace\) such that \(\left\lbrace (1, 2), (1, 3)\right\rbrace \subset R\), then the number of elements in R is ______"),
  opts("8", "10", "12", "15"),
  ["B"],
  p(r"R is smallest equivalence relation",
    r"\(\Rightarrow\) R must have (1, 1), (2, 2), (3, 3), (4, 4) (For reflexive)",
    r"\(\Rightarrow\) Now R is \(\left\lbrace (1, 1), (1, 2), (2, 2), (1, 3), (3, 3), (4, 4)\right\rbrace\)",
    r"\(\Rightarrow\) For symmetric relation (1, 2) must have (2, 1); (1, 3) must have (3, 1)",
    r"\(\Rightarrow\) R now is \(\left\lbrace (1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1), (3, 3), (4, 4)\right\rbrace\)",
    r"Since (2, 1) and (1, 3) is in R",
    r"\(\Rightarrow\) (2, 3) must be there",
    r"\(\Rightarrow\) (3, 2) must be there",
    r"\(\Rightarrow \left\lbrace (1, 1), (1, 2), (2, 1), (2, 2), (3, 3), (4, 4), (3, 2), (2, 3), (1, 3), (3, 1)\right\rbrace\)",
    r"\(\Rightarrow\) R must have minimum 10 elements."))

at(30)

q(80, "Sequences and Series",
  p(r"If \(\log_e a, \log_e b, \log_e c\) are in an A.P. and \(\log_e a - \log_e 2b\), \(\log_e 2b - \log_e 3c\), \(\log_e 3c - \log_e a\) are also in an A.P., then \(a : b : c\) is equal to"),
  opts("25 : 10 : 4", "9 : 6 : 4", "16 : 4 : 1", "6 : 3 : 2"),
  ["B"],
  p(r"\(\ln a, \ln b, \ln c \rightarrow\) A.P.",
    r"\(\Rightarrow 2\ln b = \ln a + \ln c\)",
    r"\(\Rightarrow b^2 = ac\)",
    r"\(\ln a - \ln 2b, \ln 2b - \ln 3c, \ln 3c - \ln a \rightarrow\) A.P.",
    r"\(\Rightarrow 2\ln\left(\frac{2b}{3c}\right) = \ln\left(\frac{a}{2b}\right) + \ln\left(\frac{3c}{a}\right) = \ln\left[\left(\frac{a}{2b}\right)\left(\frac{3c}{a}\right)\right]\)",
    r"\(\Rightarrow \frac{4b^2}{9c^2} = \left(\frac{a}{2b}\right)\left(\frac{3c}{a}\right) = \frac{3c}{2b}\)",
    r"\(\Rightarrow 8b^3 = 27c^3\)",
    r"\(\Rightarrow 2b = 3c\)",
    r"\(\frac{9c^2}{4} = ac \Rightarrow c = \frac{4}{9}a\)",
    r"\(c = \frac{2}{3}b\)",
    r"\(a : b : c = \frac{9}{4}c : \frac{3}{2}c : c\)",
    r"\(a : b : c = \frac{9}{4} : \frac{3}{2} : 1 \Rightarrow a : b : c = 9 : 6 : 4\)"))

q(81, "Sets",
  p(r"Let the set \(C = \left\lbrace (x, y) \mid x^2 - 2^y = 2023, x, y \in \mathbb{N}\right\rbrace\). Then \(\sum_{(x, y) \in C}(x + y)\) is equal to _______."),
  [],
  {"value": 46, "tolerance": 0},
  p(r"\(C = \left\lbrace (x, y) \mid x^2 - 2^y = 2023, x, y \in \mathbb{N}\right\rbrace\)",
    r"\(x^2 - 2023 = 2^y\)",
    r"\(x^2 - 2025 = 2^y - 2\)",
    r"\(\Rightarrow x^2 - 45^2 = 2^y - 2\)",
    r"\(= (x - 45)(x + 45) = 2(2^{y-1} - 1)\)",
    r"For x \(\in\) even, no solution",
    r"x \(\in\) odd, \(\Rightarrow x = 2m + 1\)",
    r"\((2m - 44)(2m + 46) = 2(2^{y-1} - 1)\)",
    r"\(\Rightarrow 4(m - 22)(m + 23) = 2(2^{y-1} - 1)\), where \(2^{y-1} - 1\) is an odd number (for \(y \geq 2\))",
    r"\(\Rightarrow\) No solution form",
    r"\(\Rightarrow x = 45\) or \(x = -45\)",
    r"\(\Rightarrow 2^{y-1} = 1 \Rightarrow y = 1\)",
    r"(45, 1), (\(-45\), 1) solution",
    r"\(\because x, y \in \mathbb{N} \Rightarrow x + y = 45 + 1 = 46\)"))

at(31)

q(82, "Application of Integrals",
  p(r"Let the area of the region \(\left\lbrace (x, y) : 0 \leq x \leq 3, 0 \leq y \leq \min\left\lbrace x^2 + 2, 2x + 2\right\rbrace\right\rbrace\) be A. Then 12A is equal to ______."),
  [],
  {"value": 164, "tolerance": 0},
  p(r"\(\left\lbrace (x, y) : 0 \leq x \leq 3, 0 \leq y \leq \min\left\lbrace x^2 + 2, 2x + 2\right\rbrace\right\rbrace\)",
    r"\(\min(x^2 + 2, 2x + 2) = \begin{cases} x^2 + 2 & 0 \leq x \leq 2 \\ 2x + 2 & 2 \leq x \leq 3 \end{cases}\)",
    img(82, 31, (225, 282, 450, 495), "Graph of y = x^2 + 2 and y = 2x + 2 meeting at (2, 6), with the region under the lower curve from x = 0 to x = 3 shaded"),
    r"\(A = \int_0^2 (x^2 + 2)dx + \frac{1}{2}[6 + 8] \times 1 = \frac{20}{3} + 7 = \frac{41}{3}\)",
    r"\(\therefore 12A = 164\)"),
  note="Solution corrected: source wrote A = 164; A = 41/3, so 12A = 164.")

q(83, "Three Dimensional Geometry",
  p(r"Let O be the origin, and M and N be the points on the lines \(\frac{x - 5}{4} = \frac{y - 4}{1} = \frac{z - 5}{3}\) and \(\frac{x + 8}{12} = \frac{y + 2}{5} = \frac{z + 11}{9}\) respectively such that MN is the shortest distance between the given lines. Then \(\overrightarrow{OM} \cdot \overrightarrow{ON}\) is equal to _______."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(L_1 : \frac{x - 5}{4} = \frac{y - 4}{1} = \frac{z - 5}{3} = \lambda\)",
    r"Any point of \(L_1\) : \((4\lambda + 5, \lambda + 4, 3\lambda + 5)\) : M",
    r"\(L_2 : \frac{x + 8}{12} = \frac{y + 2}{5} = \frac{z + 11}{9} = \mu\)",
    r"Any point on \(L_2\) : \((12\mu - 8, 5\mu - 2, 9\mu - 11)\) : N",
    r"DR of MN \(\lt 4\lambda - 12\mu + 13, \lambda - 5\mu + 6, 3\lambda - 9\mu + 16 \gt\)",
    r"Now",
    r"\(4(4\lambda - 12\mu + 13) + (\lambda - 5\mu + 6) + 3(3\lambda - 9\mu + 16) = 0\) and",
    r"\(12(4\lambda - 12\mu + 13) + 5(\lambda - 5\mu + 6) + 9(3\lambda - 9\mu + 16) = 0\)",
    r"\(\Rightarrow \lambda = -1\) and \(\mu = 1\)",
    r"\(\therefore\) M(1, 3, 2) and N(4, 3, \(-2\))",
    r"\(\overrightarrow{OM} \cdot \overrightarrow{ON} = 1 \cdot (4) + 3 \cdot (3) + 2(-2)\)",
    r"\(= 4 + 9 - 4 = 9\)"))

q(84, "Integrals",
  p(r"If \(\int_{\pi/6}^{\pi/3} \sqrt{1 - \sin 2x}\,dx = \alpha + \beta\sqrt{2} + \gamma\sqrt{3}\), where \(\alpha, \beta\) and \(\gamma\) are rational numbers, then \(3\alpha + 4\beta - \gamma\) is equal to_______."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(= \int_{\pi/6}^{\pi/3} \sqrt{1 - \sin 2x}\,dx = \int_{\pi/6}^{\pi/3} |\sin x - \cos x|\,dx\)",
    r"\(= \int_{\pi/6}^{\pi/4} (\cos x - \sin x)dx + \int_{\pi/4}^{\pi/3} (\sin x - \cos x)dx\)",
    r"\(2\sqrt{2} - \sqrt{3} - 1\)",
    r"\(\Rightarrow \alpha = -1, \beta = 2, \gamma = -1\)",
    r"\(\therefore 3\alpha + 4\beta - \gamma = 3(-1) + 4(2) - (-1)\)",
    r"\(= 6\)"))

at(32)

q(85, "Binomial Theorem",
  p(r"Remainder when \(64^{32^{32}}\) is divided by 9 is equal to __________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Remainder \(64^{32^{32}}\) when divided by 9.",
    r"\(64 \equiv 1 \pmod 9\)",
    r"\(64^{32^{32}} \equiv 1^{32^{32}} \pmod 9\)",
    r"\(\Rightarrow\) Remainder = 1"))

q(86, "Limits and Derivatives",
  p(r"Let the slope of the line \(45x + 5y + 3 = 0\) be \(27r_1 + \frac{9r_2}{2}\) for some \(r_1, r_2 \in \mathbb{R}\). Then \(\lim_{x \to 3}\left(\int_3^x \frac{8t^2}{\frac{3r_2 x}{2} - r_2 x^2 - r_1 x^3 - 3x}dt\right)\) is equal to _________."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(27r_1 + \frac{9r_2}{2} = -9\)",
    r"\(54r_1 + 9r_2 + 18 = 0\)",
    r"\(\ell = \lim_{x \to 3}\left(\int_3^x \frac{8t^2\,dt}{\frac{3r_2 x}{2} - r_2 x^2 - r_1 x^3 - 3x}\right)\)",
    r"\(= \lim_{x \to 3}\frac{\int_3^x 8t^2\,dt}{\frac{3r_2 x}{2} - r_2 x^2 - r_1 x^3 - 3x}\) form : \(\frac{0}{0}\)",
    r"Using L-H rule",
    r"\(\lim_{x \to 3}\frac{8x^2}{\frac{3r_2}{2} - 2r_2 x - 3r_1 x^2 - 3} = \frac{8 \times 9 \times 2}{-9r_2 - 54r_1 - 6} = 12\)"))

at(33)

q(87, "Differential Equations",
  p(r"Let \(f(x) = \sqrt{\lim_{r \to x}\left\lbrace \frac{2r^2[(f(r))^2 - f(x)f(r)]}{r^2 - x^2} - r^3 e^{\frac{f(r)}{r}}\right\rbrace}\) be differentiable in \((-\infty, 0) \cup (0, \infty)\) and \(f(1) = 1\). Then the value of ea, such that \(f(a) = 0\), is equal to ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(f(x) = \sqrt{\lim_{r \to x}\left(\frac{2r^2 f(r)[f(r) - f(x)]}{(r + x)(r - x)} - r^3 e^{\frac{f(r)}{r}}\right)}\)",
    r"\(f(x) = \sqrt{\frac{2x^2 f(x)f'(x)}{2x} - x^3 e^{\frac{f(x)}{x}}}\)",
    r"\(\Rightarrow y^2 = xy\frac{dy}{dx} - x^3 e^{\frac{y}{x}}\)",
    r"\(\Rightarrow \frac{y^2}{x^2} = \frac{y}{x}\frac{dy}{dx} - xe^{\frac{y}{x}}\)",
    r"Put \(y = tx\)",
    r"\(\Rightarrow \frac{dy}{dx} = t + x\frac{dt}{dx}\)",
    r"\(t^2 = t^2 + tx\frac{dt}{dx} - xe^t\)",
    r"\(t\frac{dt}{dx} = e^t\)",
    r"\(dx = te^{-t}dt\)",
    r"\(\Rightarrow x = -e^{-t}(t + 1) + c\)",
    r"\(x = -e^{-\frac{y}{x}}\left(\frac{y}{x} + 1\right) + c\) \(\because f(1) = 1 \Rightarrow c = 1 + \frac{2}{e}\)",
    r"\(f(a) = 0\)",
    r"\(a = -1(0 + 1) + 1 + \frac{2}{e}\)",
    r"\(\Rightarrow ae = 2\)"))

q(88, "Conic Sections",
  p(r"Let P \((\alpha, \beta)\) be a point on the parabola \(y^2 = 4x\). If P also lies on the chord of the parabola \(x^2 = 8y\) whose mid-point is \(\left(1, \frac{5}{4}\right)\), then \((\alpha - 28)(\beta - 8)\) is equal to _______."),
  [],
  {"value": 192, "tolerance": 0},
  p(r"P \((\alpha, \beta)\) lies on \(y^2 = 4x \Rightarrow \beta^2 = 4\alpha\) ....(i)",
    r"Equation of chord of \(x^2 = 8y\) whose mid-point is \(\left(1, \frac{5}{4}\right)\) is",
    r"\(T = S_1\)",
    r"\(x \times 1 - 4\left(y + \frac{5}{4}\right) = 1^2 - 8 \cdot \frac{5}{4}\)",
    r"\(x - 4y - 5 = -9\)",
    r"\(x - 4y + 4 = 0\)",
    r"\(\because (\alpha, \beta)\) lies on \(x - 4y + 4 = 0\)",
    r"\(\Rightarrow \alpha - 4\beta + 4 = 0\) ...(ii)",
    r"\(\frac{\beta^2}{4} - 4\beta + 4 = 0\)",
    r"\(\beta^2 - 16\beta + 16 = 0\)",
    r"\((\beta - 8)^2 = 48 \Rightarrow \beta = 8 \pm 4\sqrt{3}\)",
    r"\(\because\) Intersection point of \(x^2 = 8y\) and \(x - 4y + 4 = 0\) are \(\left(-2, \frac{1}{2}\right)\) and (4, 2)",
    r"\(\Rightarrow \alpha \in (-2, 4), \beta \in \left(\frac{1}{2}, 2\right)\)",
    r"\(\Rightarrow \beta = 8 - 4\sqrt{3} \Rightarrow (\beta - 8) = -4\sqrt{3}\)",
    r"\(\Rightarrow \alpha = 32 - 16\sqrt{3} - 4\)",
    r"\(\alpha = 28 - 16\sqrt{3} \Rightarrow (\alpha - 28) = -16\sqrt{3}\)",
    r"\(\Rightarrow (\alpha - 28)(\beta - 8) = 192\)"))

at(34)

q(89, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta\) be the roots of the equation \(x^2 - \sqrt{6}x + 3 = 0\) such that \(\text{Im}(\alpha) \gt \text{Im}(\beta)\). Let a, b be integers not divisible by 3 and n be a natural number such that \(\frac{\alpha^{99}}{\beta} + \alpha^{98} = 3^n(a + ib)\), \(i = \sqrt{-1}\). Then \(n + a + b\) is equal to _________."),
  [],
  {"value": 49, "tolerance": 0},
  p(r"\(x^2 - \sqrt{6}x + 3 = 0\)",
    r"\(x = \frac{\sqrt{6} \pm \sqrt{6 - 12}}{2}\), \(\alpha + \beta = \sqrt{6}\), \(\alpha\beta = 3\)",
    r"\(x = \frac{\sqrt{6}}{2} \pm \frac{\sqrt{6}}{2}i\)",
    r"\(\alpha = \frac{\sqrt{6}}{2}(1 + i), \beta = \frac{\sqrt{6}}{2}(1 - i)\)",
    r"\(S = \frac{\alpha^{99}}{\beta} + \alpha^{98}\)",
    r"\(\Rightarrow = \alpha^{99}\left(\frac{1}{\beta} + \frac{1}{\alpha}\right)\)",
    r"\(= \alpha^{99}\left(\frac{\alpha + \beta}{\alpha\beta}\right)\)",
    r"\(= \alpha^{99}\left(\frac{\sqrt{6}}{3}\right)\)",
    r"\(\frac{(\sqrt{6})^{100}}{2^{99} \cdot 3} \times (1 + i)^{99}\)",
    r"\(\because (1 + i) = \sqrt{2}e^{i\frac{\pi}{4}}\)",
    r"\(\Rightarrow (1 + i)^{99} = (\sqrt{2})^{99}e^{i\frac{99\pi}{4}}\)",
    r"\(= (\sqrt{2})^{99}\left(-\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}i\right)\)",
    r"\(\Rightarrow S = \frac{(\sqrt{6})^{100}}{3 \cdot 2^{99}} \times (\sqrt{2})^{98}(-1 + i)\)",
    r"\(= \frac{(\sqrt{3})^{100}}{3}(-1 + i) = 3^{49}(-1 + i)\)",
    r"\(\Rightarrow n = 49, a = -1, b = 1\)",
    r"\(\Rightarrow n + a + b = 49\)"))

at(35)

q(90, "Determinants",
  p(r"Let for any three distinct consecutive terms a, b, c of an A.P., the lines \(ax + by + c = 0\) be concurrent at the point P and Q\((\alpha, \beta)\) be a point such that the system of equations",
    r"\(x + y + z = 6\),",
    r"\(2x + 5y + \alpha z = \beta\) and",
    r"\(x + 2y + 3z = 4\), has infinitely many solutions. Then \((PQ)^2\) is equal to ________."),
  [],
  {"value": 113, "tolerance": 0},
  p(r"\(b - a = c - b\)",
    r"\(a - 2b + c = 0\)",
    r"\(\Rightarrow ax + by + c = 0\) are concurrent at P(1, \(-2\))",
    r"\(\because x + y + z = 6\), \(2x + 5y + \alpha z = \beta\), \(x + 2y + 3z = 4\)",
    r"\(\Delta = \begin{vmatrix} 1 & 1 & 1 \\ 2 & 5 & \alpha \\ 1 & 2 & 3 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 8 - \alpha = 0 \Rightarrow \alpha = 8\)",
    r"\(D_1 = \begin{vmatrix} 6 & 1 & 1 \\ \beta & 5 & \alpha \\ 4 & 2 & 3 \end{vmatrix} = 0\)",
    r"\(\Rightarrow -8\alpha - \beta + 70 = 0\)",
    r"\(\beta = 6\)",
    r"\(\Rightarrow\) Q(8, 6) P(1, \(-2\))",
    r"\(\Rightarrow (PQ)^2 = 113\)"))

paper.save()
