"""29 Jan 2025 Shift 2, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-29-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Three Dimensional Geometry",
  p(r"Let a straight line L pass through the point P(2, −1, 3) and be perpendicular to the lines \(\frac{x-1}{2} = \frac{y+1}{1} = \frac{z-3}{-2}\) and \(\frac{x-3}{1} = \frac{y-2}{3} = \frac{z+2}{4}\). If the line L intercepts the yz-plane at the point Q, then the distance between the points P and Q is:"),
  opts(r"\(\sqrt{10}\)", r"\(2\sqrt{3}\)", "3", "2"),
  ["C"],
  p(r"\(\vec{n}_1 = 2\hat{i} + \hat{j} - 2\hat{k}\), \(\vec{n}_2 = \hat{i} + 3\hat{j} + 4\hat{k}\)",
    r"\(\vec{n}_1 \times \vec{n}_2 = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 1 & -2 \\ 1 & 3 & 4 \end{vmatrix} = \hat{i}(10) - \hat{j}(10) + \hat{k}(5)\)",
    r"Line L : \(\frac{x-2}{2} = \frac{y+1}{-2} = \frac{z-3}{1}\), yz-plane \(\Rightarrow x = 0\)",
    r"\(\Rightarrow -1 = \frac{y+1}{-2} = \frac{z-3}{1} \Rightarrow Q = (0, 1, 2) \Rightarrow PQ = \sqrt{4 + 4 + 1} = 3\)"))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"If the set of all \(a \in \mathbb{R}\), for which the equation \(2x^2 + (a - 5)x + 15 = 3a\) has no real root, is the interval \((\alpha, \beta)\), and \(X = \left\lbrace x \in \mathbb{Z} : \alpha \lt x \lt \beta \right\rbrace\), then \(\sum_{x \in X} x^2\) is equal to:"),
  opts("2139", "2129", "2109", "2119"),
  ["A"],
  p(r"\(D \lt 0 \Rightarrow (a - 5)^2 - 4 \times 2 \times (15 - 3a) \lt 0 \Rightarrow (a - 5)(a + 19) \lt 0\)",
    r"\(\Rightarrow a \in (-19, 5) = (\alpha, \beta)\)",
    r"\(X = \left\lbrace -18, -17, -16, \ldots, -2, -1, 0, 1, 2, 3, 4 \right\rbrace\)",
    r"\(\sum_{x \in X} x^2 = (-18)^2 + (-17)^2 + \ldots + (-1)^2 + 0 + 1^2 + 2^2 + 3^2 + 4^2\)",
    r"\(= \frac{18(19)(2 \times 18 + 1)}{6} + \frac{4(5)(2 \times 4 + 1)}{6} = 2109 + 30 = 2139\)"))

q(3, "Relations and Functions",
  p(r"Let \(S = \mathbb{N} \cup \left\lbrace 0 \right\rbrace\). Define a relation R from S to \(\mathbb{R}\) by:",
    r"\[R = \left\lbrace (x, y) : \log_e y = x \log_e\left(\frac{2}{5}\right), x \in S, y \in \mathbb{R} \right\rbrace\]",
    "Then the sum of all the elements in the range of R is equal to:"),
  opts(r"\(\frac{10}{9}\)", r"\(\frac{5}{3}\)", r"\(\frac{5}{2}\)", r"\(\frac{3}{2}\)"),
  ["B"],
  p(r"\(S = \left\lbrace 0, 1, 2, 3, \ldots \right\rbrace\)",
    r"\(\log_e y = x \log_e\left(\frac{2}{5}\right) \Rightarrow y = \left(\frac{2}{5}\right)^x\)",
    "Sum of all elements in the range of R is",
    r"\(1 + \left(\frac{2}{5}\right) + \left(\frac{2}{5}\right)^2 + \left(\frac{2}{5}\right)^3 + \ldots \infty = \frac{1}{1 - \frac{2}{5}} = \frac{5}{3}\)"))

at(3)

q(4, "Trigonometric Functions",
  p(r"If \(\sin x + \sin^2 x = 1\), \(x \in \left(0, \frac{\pi}{2}\right)\), then",
    r"\[(\cos^{12} x + \tan^{12} x) + 3(\cos^{10} x + \tan^{10} x + \cos^8 x + \tan^8 x) + (\cos^6 x + \tan^6 x)\]",
    "is equal to:"),
  opts("2", "1", "4", "3"),
  ["A"],
  p(r"\(\sin x + \sin^2 x = 1 \Rightarrow \sin x = \cos^2 x\), then",
    r"\(\left(\sin^6 x + \frac{\sin^{12} x}{\sin^6 x}\right) + 3\left(\sin^5 x + \frac{\sin^{10} x}{\sin^5 x} + \sin^4 x + \frac{\sin^8 x}{\sin^4 x}\right) + \left(\sin^3 x + \frac{\sin^6 x}{\sin^3 x}\right)\)",
    r"\(= 2\sin^6 x + 3(2\sin^5 x + \sin^4 x + \sin^4 x) + 2\sin^3 x\)",
    r"\(= 2\sin^6 x + 6\sin^5 x + 6\sin^4 x + 2\sin^3 x\)",
    r"\(= 2\sin^3 x(\sin^3 x + 3\sin^2 x + 3\sin x + 1) = 2\sin^3 x(\sin x + 1)^3\)",
    r"\(= 2(\sin^2 x + \sin x)^3 = 2(1)^3 = 2\)"))

q(5, "Determinants",
  p(r"Let \(\alpha, \beta\) \((\alpha \ne \beta)\) be the values of m, for which the equations \(x + y + z = 1\); \(x + 2y + 4z = m\) and \(x + 4y + 10z = m^2\) have infinitely many solutions. Then the value of \(\sum_{n=1}^{10} (n^\alpha + n^\beta)\) is equal to:"),
  opts("3080", "3410", "560", "440"),
  ["D"],
  p(r"Augmented matrix is \(\left[\begin{array}{ccc|c} 1 & 1 & 1 & 1 \\ 1 & 2 & 4 & m \\ 1 & 4 & 10 & m^2 \end{array}\right]\)",
    r"\(R_2 \rightarrow R_2 - R_1;\ R_3 \rightarrow R_3 - R_1 \Rightarrow \left[\begin{array}{ccc|c} 1 & 1 & 1 & 1 \\ 0 & 1 & 3 & m - 1 \\ 0 & 3 & 9 & m^2 - 1 \end{array}\right]\)",
    r"For infinitely many solutions \(\frac{1}{3} = \frac{3}{9} = \frac{m - 1}{m^2 - 1}\)",
    r"or \(m^2 - 3m + 2 = 0 \Rightarrow m = 1\) or \(2\)",
    r"\(\sum_{n=1}^{10} (n^1 + n^2) = \frac{10(10 + 1)}{2} + \frac{10(10 + 1)(2 \times 10 + 1)}{6} = 55 + 385 = 440\)"))

q(6, "Probability",
  p(r"Bag 1 contains 4 white balls and 5 black balls and Bag 2 contains n white balls and 3 black balls. One ball is drawn randomly from Bag 1 and transferred to Bag 2. A ball is then drawn randomly from Bag 2. If the probability that the ball drawn is white is \(\frac{29}{45}\), then n is equal to:"),
  opts("5", "3", "6", "4"),
  ["C"],
  p(r"P (white ball) \(= \left(\frac{n + 1}{n + 4}\right)\left(\frac{4}{9}\right) + \left(\frac{5}{9}\right)\left(\frac{n}{n + 4}\right) = \frac{29}{45}\)",
    r"\(\frac{4(n + 1) + 5n}{9(n + 4)} = \frac{29}{45}\)",
    r"\((9n + 4) \cdot 45 = 29 \cdot 9(n + 4)\)",
    r"\(405n + 180 = 261n + 1044\)",
    r"\((405 - 261)n = 864 \Rightarrow 144n = 864 \Rightarrow n = 6\)"))

at(4)

q(7, "Application of Integrals",
  p(r"Let the area enclosed between the curves \(|y| = 1 - x^2\) and \(x^2 + y^2 = 1\) be \(\alpha\). If \(9\alpha = \beta\pi + \gamma\); \(\beta, \gamma\) are integers, then the value of \(|\beta - \gamma|\) equals"),
  opts("15", "27", "33", "18"),
  ["C"],
  p(img(7, 4, (170, 245, 470, 428), "unit circle and the curve |y| = 1 − x², region between them shaded"),
    r"Required area \(= 4\left(\frac{\pi (1)^2}{4} - \int_0^1 (1 - x^2)\,dx\right)\)",
    r"\(= \pi - 4\left[x - \frac{x^3}{3}\right]_0^1 = \pi - 4\left[1 - \frac{1}{3}\right]\)",
    r"\(\alpha = \pi - \frac{8}{3}\)",
    r"\(9\alpha = 9\pi - 24 \Rightarrow \beta = 9, \gamma = -24\)",
    r"\(|\beta - \gamma| = |9 + 24| = 33\)"),
  note="Solution corrected: the printed working had the antiderivative as x − x^{3/2} and a garbled first term; rewritten as π − 4[x − x³/3]₀¹.")

q(8, "Conic Sections",
  p(r"If \(\alpha x + \beta y = 109\) is the equation of the chord of the ellipse \(\frac{x^2}{9} + \frac{y^2}{4} = 1\), whose mid point is \(\left(\frac{5}{2}, \frac{1}{2}\right)\), then \(\alpha + \beta\) is equal to:"),
  opts("46", "72", "37", "58"),
  ["D"],
  p(r"\(T = S_1\)",
    r"\(\frac{x(5/2)}{9} + \frac{y(1/2)}{4} = \frac{(5/2)^2}{9} + \frac{(1/2)^2}{4}\)",
    r"\(\frac{5x}{18} + \frac{y}{8} = \frac{25}{36} + \frac{1}{16}\)",
    r"\(40x + 18y = 109\)",
    r"\(\therefore \alpha + \beta = 40 + 18 = 58\)"))

q(9, "Application of Derivatives",
  p(r"Let \(f(x) = \int_0^x t(t^2 - 9t + 20)\,dt\), \(1 \le x \le 5\). If the range of f is \([\alpha, \beta]\), then \(4(\alpha + \beta)\) equals:"),
  opts("253", "125", "154", "157"),
  ["D"],
  p(r"\(f'(x) = x(x^2 - 9x + 20) = 0 \Rightarrow x = 0, 4, 5\); f increases on [1, 4] and decreases on [4, 5] (maximum at x = 4)",
    r"\(f(x) = \frac{x^4}{4} - 3x^3 + 10x^2 = x^2\left(\frac{x^2}{4} - 3x + 10\right)\)",
    r"\(f(1) = 1\left(\frac{1}{4} - 3 + 10\right) = \frac{29}{4}\)",
    r"\(f(4) = 16(4 - 12 + 10) = 32\)",
    r"\(f(5) = 25\left(\frac{25}{4} - 15 + 10\right) = \frac{125}{4}\)",
    r"Range \(y \in \left[\frac{29}{4}, 32\right]\)",
    r"\(4(\alpha + \beta) = 29 + 128 = 157\)"))

at(5)

q(10, "Straight Lines",
  p(r"Let the line \(x + y = 1\) meet the axes of x and y at A and B, respectively. A right angled triangle AMN is inscribed in the triangle OAB, where O is the origin and the points M and N lie on the lines OB and AB respectively. If the area of the triangle AMN is \(\frac{4}{9}\) of the area of the triangle OAB and AN : NB = \(\lambda\) : 1, then the sum of all possible values of \(\lambda\) is"),
  opts(r"\(\frac{1}{2}\)", "2", r"\(\frac{13}{6}\)", r"\(\frac{5}{2}\)"),
  ["B"],
  p(img(10, 5, (170, 620, 500, 892), "triangle OAB with M on OB, N on AB, angle MNA right, angle MAN = θ and angle OAM = 45° − θ"),
    r"Area of \(\Delta AOB = \frac{1}{2}\)",
    r"Area of \(\Delta AMN = \frac{4}{9} \times \frac{1}{2} = \frac{2}{9}\)",
    r"Equation of AB is \(x + y = 1\)",
    r"\(OA = 1\), \(AM = \sec(45^\circ - \theta)\)",
    r"\(AN = \sec(45^\circ - \theta)\cos\theta\)",
    r"\(MN = \sec(45^\circ - \theta)\sin\theta\)",
    r"Area of \(\Delta AMN = \frac{1}{2} \times \sec^2(45^\circ - \theta)\sin\theta\cos\theta = \frac{2}{9}\)",
    r"\(\Rightarrow \tan\theta = 2, \frac{1}{2}\)",
    r"\(\tan\theta = 2\) is rejected",
    r"\(\cot\theta = \frac{AN}{MN} = \frac{AN}{NB} = \frac{\lambda}{1} = 2\)"))

at(6)

q(11, "Differential Equations",
  p(r"If for the solution curve \(y = f(x)\) of the differential equation \(\frac{dy}{dx} + (\tan x)y = \frac{2 + \sec x}{(1 + 2\sec x)^2}\), \(x \in \left(\frac{-\pi}{2}, \frac{\pi}{2}\right)\), \(f\left(\frac{\pi}{3}\right) = \frac{\sqrt{3}}{10}\), then \(f\left(\frac{\pi}{4}\right)\) is equal to:"),
  opts(r"\(\frac{4 - \sqrt{2}}{14}\)", r"\(\frac{5 - \sqrt{3}}{2\sqrt{2}}\)", r"\(\frac{\sqrt{3} + 1}{10(4 + \sqrt{3})}\)", r"\(\frac{9\sqrt{3} + 3}{10(4 + \sqrt{3})}\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} + (\tan x)y = \frac{2 + \sec x}{(1 + 2\sec x)^2}\), \(x \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\)",
    r"I.F. \(= e^{\int \tan x\,dx} = e^{\ln \sec x} = \sec x\)",
    "Solution of differential equation",
    r"\(y\sec x = \int \frac{2 + \sec x}{(1 + 2\sec x)^2} \sec x\,dx\)",
    r"\(\Rightarrow y\sec x = \int \frac{2\cos x + 1}{(\cos x + 2)^2}\,dx\)",
    r"\(\Rightarrow y\sec x = \int \frac{2\left(\frac{1 - \tan^2\frac{x}{2}}{1 + \tan^2\frac{x}{2}}\right) + 1}{\left(\frac{1 - \tan^2\frac{x}{2}}{1 + \tan^2\frac{x}{2}} + 2\right)^2}\,dx\)",
    r"\(\Rightarrow y\sec x = \int \frac{3 - \tan^2\frac{x}{2}}{\left(3 + \tan^2\frac{x}{2}\right)^2}\sec^2\frac{x}{2}\,dx\)",
    r"Let \(\tan\frac{x}{2} = t\), \(\frac{1}{2}\sec^2\frac{x}{2}\,dx = dt\)",
    r"\(\Rightarrow y\sec x = \int \frac{2(3 - t^2)}{(3 + t^2)^2}\,dt\)",
    r"\(\Rightarrow y\sec x = \int \frac{2\left(\frac{3}{t^2} - 1\right)}{\left(\frac{3}{t} + t\right)^2}\,dt\)",
    r"Let \(t + \frac{3}{t} = u\), \(\left(1 - \frac{3}{t^2}\right)dt = du\)",
    r"\(\Rightarrow y\sec x = -2\int \frac{du}{u^2}\)",
    r"\(\Rightarrow y\sec x = \frac{2}{u} + c\)",
    r"\(\Rightarrow y\sec x = \frac{2}{t + \frac{3}{t}} + c\)",
    r"\(\Rightarrow y\sec x = \frac{2\tan\frac{x}{2}}{\tan^2\frac{x}{2} + 3} + c\)",
    r"at \(x = \frac{\pi}{3}\), \(y = \frac{\sqrt{3}}{10}\)",
    r"\(\therefore \frac{\sqrt{3}}{10} \times 2 = \frac{2 \times \frac{1}{\sqrt{3}}}{\frac{1}{3} + 3} + c \Rightarrow c = 0\)",
    r"\(\Rightarrow y\sec x = \frac{2\tan\frac{x}{2}}{\tan^2\frac{x}{2} + 3}\)",
    r"at \(x = \frac{\pi}{4}\): \(y\sqrt{2} = \frac{2(\sqrt{2} - 1)}{(\sqrt{2} - 1)^2 + 3}\)",
    r"\(\Rightarrow \sqrt{2}y = \frac{2(\sqrt{2} - 1)}{6 - 2\sqrt{2}}\)",
    r"\(\Rightarrow y = \frac{\sqrt{2} - 1}{\sqrt{2}(3 - \sqrt{2})} = \frac{\sqrt{2} - 1}{3\sqrt{2} - 2}\)",
    r"\(\Rightarrow y = \frac{(\sqrt{2} - 1)(3\sqrt{2} + 2)}{18 - 4} = \frac{4 - \sqrt{2}}{14}\)"),
  note="Solution corrected: the last rationalisation steps were printed with sign errors (denominators 4 − 6√2, 2 − 3√2, 4 − 18); rewritten as (√2 − 1)/(3√2 − 2) = (4 − √2)/14.")

at(7)

q(12, "Matrices",
  p(r"Let \(A = [a_{ij}]\) be a matrix of order \(3 \times 3\) with \(a_{ij} = (\sqrt{2})^{i+j}\). If the sum of all the elements in the third row of \(A^2\) is \(\alpha + \beta\sqrt{2}\), \(\alpha, \beta \in \mathbb{Z}\), then \(\alpha + \beta\) is equal to:"),
  opts("210", "224", "280", "168"),
  ["B"],
  p(r"\(a = \sqrt{2}\)",
    r"\(A^2 = \begin{bmatrix} a^2 & a^3 & a^4 \\ a^3 & a^4 & a^5 \\ a^4 & a^5 & a^6 \end{bmatrix}\begin{bmatrix} a^2 & a^3 & a^4 \\ a^3 & a^4 & a^5 \\ a^4 & a^5 & a^6 \end{bmatrix}\)",
    r"Third row of \(A^2\): \(\left[a^6 + a^8 + a^{10} \quad a^7 + a^9 + a^{11} \quad a^8 + a^{10} + a^{12}\right]\)",
    r"Sum \(= a^6 + a^7 + 2a^8 + a^9 + 2a^{10} + a^{11} + a^{12}\)",
    r"\(= 4(14 + 14\sqrt{2} + 28)\)",
    r"\(= 168 + 56\sqrt{2} = \alpha + \beta\sqrt{2}\)",
    r"\(\alpha = 168, \beta = 56\)",
    r"\(\alpha + \beta = 224\)"))

at(8)

q(13, "Conic Sections",
  p(r"Let a circle C pass through the points (4, 2) and (0, 2), and its centre lie on \(3x + 2y + 2 = 0\). Then the length of the chord of the circle C, whose mid point is (1, 2), is:"),
  opts(r"\(2\sqrt{2}\)", r"\(4\sqrt{2}\)", r"\(2\sqrt{3}\)", r"\(\sqrt{3}\)"),
  ["C"],
  p("Let centre of the circle be C(a, b)",
    "Circle passes through A(0, 2) and B(4, 2)",
    "AC = BC",
    r"\(\sqrt{(a - 0)^2 + (b - 2)^2} = \sqrt{(a - 4)^2 + (b - 2)^2}\)",
    r"\(\Rightarrow a^2 + (b - 2)^2 = a^2 - 8a + (b - 2)^2 + 16 \Rightarrow a = 2\)",
    r"Centre of circle lies on line \(3x + 2y + 2 = 0\)",
    r"\(3a + 2b + 2 = 0 \Rightarrow 6 + 2b + 2 = 0 \Rightarrow b = -4\)",
    "C(2, −4)",
    r"Let R(1, 2) be the mid-point of the chord PQ.",
    r"\(CR = \sqrt{(2 - 1)^2 + (-4 - 2)^2} = \sqrt{1 + 36} = \sqrt{37}\)",
    r"Radius \(AC = r = \sqrt{(2 - 0)^2 + (-4 - 2)^2} = \sqrt{40}\)",
    r"From right angled \(\Delta PCR\): \(CP^2 = CR^2 + PR^2\)",
    r"\(40 = 37 + PR^2 \Rightarrow PR^2 = 3 \Rightarrow PR = \sqrt{3}\)",
    r"So, length of the chord with mid-point (1, 2) \(= 2PR = 2\sqrt{3}\)."))

at(9)

q(14, "Continuity and Differentiability",
  p(r"Let the function \(f(x) = (x^2 - 1)|x^2 - ax + 2| + \cos|x|\) be not differentiable at the two points \(x = \alpha = 2\) and \(x = \beta\). Then the distance of the point \((\alpha, \beta)\) from the line \(12x + 5y + 10 = 0\) is equal to:"),
  opts("4", "3", "2", "5"),
  ["A", "B", "C", "D"],
  p(r"\(\cos|x|\) is always differentiable.",
    r"\(|x^2 - ax + 2|\) is not differentiable at \(x = \alpha = 2\) and \(x = \beta\).",
    r"\(x^2 - ax + 2 = 0\), one root should be \(\alpha = 2\).",
    r"\(4 - 2a + 2 = 0 \Rightarrow a = 3\)",
    r"Other root \(x = \beta = 1\).",
    r"But at \(x = 1\), f(x) is differentiable. So question should be bonus."),
  status="BONUS",
  key="NTA: bonus (marks to all), as quoted by Resonance",
  note="Bonus: with a = 3 the other root is x = 1, where the factor (x² − 1) makes f differentiable, so no such β exists. (Taking β = 1 anyway would give distance 39/13 = 3, option 2.) The modulus |x² − ax + 2|, lost in the printed question, is restored from the solution.")

q(15, "Vector Algebra",
  p(r"Let \(\hat{a}\) be a unit vector perpendicular to the vectors \(\vec{b} = \hat{i} - 2\hat{j} + 3\hat{k}\) and \(\vec{c} = 2\hat{i} + 3\hat{j} - \hat{k}\), and makes an angle of \(\cos^{-1}\left(-\frac{1}{3}\right)\) with the vector \(\hat{i} + \hat{j} + \hat{k}\). If \(\hat{a}\) makes an angle of \(\frac{\pi}{3}\) with the vector \(\hat{i} + \alpha\hat{j} + \hat{k}\), then the value of \(\alpha\) is:"),
  opts(r"\(\sqrt{3}\)", r"\(-\sqrt{3}\)", r"\(-\sqrt{6}\)", r"\(\sqrt{6}\)"),
  ["C"],
  p(r"\(\vec{b} \times \vec{c} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -2 & 3 \\ 2 & 3 & -1 \end{vmatrix} = \hat{i}(2 - 9) - \hat{j}(-1 - 6) + \hat{k}(3 + 4) = -7\hat{i} + 7\hat{j} + 7\hat{k}\)",
    r"\(\hat{a} = \frac{\hat{i} - \hat{j} - \hat{k}}{\sqrt{3}}\) or \(-\frac{\hat{i} - \hat{j} - \hat{k}}{\sqrt{3}}\)",
    r"\(\vec{d} = \hat{i} + \hat{j} + \hat{k}\)",
    r"\(\cos\theta = \frac{\hat{a} \cdot \vec{d}}{|\vec{d}|} = \frac{1 - 1 - 1}{\sqrt{3}\sqrt{3}} = \frac{-1}{3}\) and \(\cos\theta = \frac{\hat{a} \cdot \vec{d}}{|\vec{d}|} = \frac{1}{3}\) (rejected)",
    r"\(\therefore \hat{a} = \frac{\hat{i} - \hat{j} - \hat{k}}{\sqrt{3}}\)",
    r"\(\cos\frac{\pi}{3} = \frac{\hat{a} \cdot (\hat{i} + \alpha\hat{j} + \hat{k})}{\sqrt{1 + \alpha^2 + 1}}\)",
    r"\(\Rightarrow \frac{1}{2} = \frac{1 - \alpha - 1}{\sqrt{3}\sqrt{\alpha^2 + 2}}\) \((\therefore \alpha \lt 0)\)",
    r"\(\Rightarrow 3(\alpha^2 + 2) = 4\alpha^2 \Rightarrow \alpha^2 = 6 \Rightarrow \alpha = -\sqrt{6}\)"))

q(16, "Relations and Functions",
  p(r"If the domain of the function \(\log_5(18x - x^2 - 77)\) is \((\alpha, \beta)\) and the domain of the function \(\log_{(x-1)}\left(\frac{2x^2 + 3x - 2}{x^2 - 3x - 4}\right)\) is \((\gamma, \delta)\), then \(\alpha^2 + \beta^2 + \gamma^2\) is equal to:"),
  opts("195", "186", "179", "174"),
  ["B"],
  p(r"\(18x - x^2 - 77 \gt 0\)",
    r"\(x^2 - 18x + 77 \lt 0\)",
    r"\((x - 11)(x - 7) \lt 0\)",
    r"\(x \in (7, 11) \Rightarrow \alpha = 7, \beta = 11\)",
    r"and \(x - 1 \gt 0\), \(x - 1 \ne 1\) and \(\frac{(2x - 1)(x + 2)}{(x - 4)(x + 1)} \gt 0\)",
    r"\(x \gt 1, x \ne 2\), and \(x \in (-\infty, -2) \cup \left(-1, \frac{1}{2}\right) \cup (4, \infty)\)",
    r"\(\Rightarrow x \in (4, \infty) \Rightarrow \gamma = 4\)",
    r"\(\alpha^2 + \beta^2 + \gamma^2 = 49 + 121 + 16 = 186\)"))

q(17, "Three Dimensional Geometry",
  p(r"Let P be the foot of the perpendicular from the point (1, 2, 2) on the line L : \(\frac{x-1}{1} = \frac{y+1}{-1} = \frac{z-2}{2}\). Let the line \(\vec{r} = (-\hat{i} + \hat{j} - 2\hat{k}) + \lambda(\hat{i} - \hat{j} + \hat{k})\), \(\lambda \in \mathbb{R}\), intersect the line L at Q. Then \(2(PQ)^2\) is:"),
  opts("25", "29", "19", "27"),
  ["D"],
  p(r"L : \(\frac{x-1}{1} = \frac{y+1}{-1} = \frac{z-2}{2} = \lambda\)",
    r"\(P(\lambda + 1, -\lambda - 1, 2\lambda + 2)\)",
    r"\(\overrightarrow{AP} = \lambda\hat{i} - (\lambda + 3)\hat{j} + 2\lambda\hat{k}\), where A(1, 2, 2)",
    r"\(\overrightarrow{AP}\) is perpendicular to line L",
    r"\(\Rightarrow \overrightarrow{AP} \cdot (\hat{i} - \hat{j} + 2\hat{k}) = 0\)",
    r"\(\Rightarrow \lambda + \lambda + 3 + 4\lambda = 0 \Rightarrow \lambda = -\frac{1}{2}\)",
    r"\(\Rightarrow P\left(\frac{1}{2}, -\frac{1}{2}, 1\right)\)",
    r"Now general point on \(L_2\) is \(Q(-1 + \mu, 1 - \mu, -2 + \mu)\)",
    "For point of intersection",
    r"\(\lambda + 1 = -1 + \mu\) ...(1)",
    r"\(-\lambda - 1 = 1 - \mu\) ...(2)",
    r"\(2\lambda + 2 = -2 + \mu\) ...(3)",
    r"from equations \(\lambda = -2, \mu = 0\)",
    "Q(−1, 1, −2)",
    r"\(PQ = \sqrt{\left(\frac{1}{2} + 1\right)^2 + \left(-\frac{1}{2} - 1\right)^2 + (1 + 2)^2} = \sqrt{\frac{27}{2}}\)",
    r"\(\therefore 2(PQ)^2 = 2 \times \frac{27}{2} = 27\)"))

at(10)

q(18, "Permutations and Combinations",
  p("If all the words with or without meaning made using all the letters of the word “KANPUR” are arranged as in a dictionary, then the word at 440<sup>th</sup> position in this arrangement, is:"),
  opts("PRNAKU", "PRNAUK", "PRKAUN", "PRKANU"),
  ["C"],
  p("Firstly we arrange the letters of the word KANPUR alphabetically: AKNPRU",
    r"A _ _ _ _ _ \(= 5! = 120\)",
    r"K _ _ _ _ _ \(= 5! = 120\)",
    r"N _ _ _ _ _ \(= 5! = 120\)",
    r"PA _ _ _ _ \(= 4! = 24\)",
    r"PK _ _ _ _ \(= 4! = 24\)",
    r"PN _ _ _ _ \(= 4! = 24\)",
    r"PRA _ _ _ \(= 3! = 6\)",
    "PRKANU = 1",
    "PRKAUN = 1",
    r"\(120 \times 3 + 24 \times 3 + 6 + 1 + 1 = 440\)"))

q(19, "Binomial Theorem",
  p(r"The remainder, when \(7^{103}\) is divided by 23, is equal to:"),
  opts("6", "17", "9", "14"),
  ["D"],
  p(r"\(7^{103} = 7(7^2)^{51} = 7(46 + 3)^{51}\)",
    r"\(= 23a + 7 \cdot 3^{51}\)",
    r"\(= 23a + 7 \cdot 27^{17}\)",
    r"\(= 23a + 7(23 + 4)^{17}\)",
    r"\(= 23b + 7 \times 4^{17}\)",
    r"\(= 23b + 7(4^3)^5 \times 4^2\)",
    r"\(= 23b + 7 \times 16 \times (69 - 5)^5\)",
    r"\(= 23b + 7 \times 16 \times (-5)^5\)",
    r"\(= 23b + (115 - 3)(-5)^5\)",
    r"\(= 23g + (-3)(-5)^5\)",
    r"\(= 23g + 3 \cdot 5(25)^2\)",
    r"\(= 23d + 15 \times 2^2\)",
    r"\(= 23d + 60 = 23d + 46 + 14\)",
    "So remainder is 14."))

at(11)

q(20, "Probability",
  p(r"Let \(A = [a_{ij}]\) be a \(2 \times 2\) matrix such that \(a_{ij} \in \left\lbrace 0, 1 \right\rbrace\) for all i and j. Let the random variable X denote the possible values of the determinant of the matrix A. Then the variance of X is:"),
  opts(r"\(\frac{3}{8}\)", r"\(\frac{5}{8}\)", r"\(\frac{3}{4}\)", r"\(\frac{1}{4}\)"),
  ["A"],
  p(r"\(A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}\)",
    r"\(|A| = a_{11}a_{22} - a_{12}a_{21} \in \left\lbrace -1, 0, 1 \right\rbrace\)")
  + r"<table><tr><th>\(x_i\)</th><th>\(p_i\)</th><th>\(p_ix_i\)</th><th>\(p_ix_i^2\)</th></tr>"
    r"<tr><td>−1</td><td>\(\frac{3}{16}\)</td><td>\(-\frac{3}{16}\)</td><td>\(\frac{3}{16}\)</td></tr>"
    r"<tr><td>0</td><td>\(\frac{10}{16}\)</td><td>0</td><td>0</td></tr>"
    r"<tr><td>1</td><td>\(\frac{3}{16}\)</td><td>\(\frac{3}{16}\)</td><td>\(\frac{3}{16}\)</td></tr>"
    r"<tr><td></td><td></td><td>\(\sum p_ix_i = 0\)</td><td>\(\sum p_ix_i^2 = \frac{3}{8}\)</td></tr></table>"
  + p(r"\(\therefore \text{Var}(X) = \sum p_ix_i^2 - \left(\sum p_ix_i\right)^2 = \frac{3}{8} - 0 = \frac{3}{8}\)"))

q(21, "Complex Numbers and Quadratic Equations",
  p(r"Let integers \(a, b \in [-3, 3]\) be such that \(a + b \ne 0\). Then the number of all possible ordered pairs (a, b), for which \(\left|\frac{z - a}{z + b}\right| = 1\) and \(\begin{vmatrix} z + 1 & \omega & \omega^2 \\ \omega & z + \omega^2 & 1 \\ \omega^2 & 1 & z + \omega \end{vmatrix} = 1\), \(z \in \mathbb{C}\), where \(\omega\) and \(\omega^2\) are the roots of \(x^2 + x + 1 = 0\), is equal to ________"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(|z - a| = |z + b|\)",
    r"\(\begin{vmatrix} z + 1 & \omega & \omega^2 \\ \omega & z + \omega^2 & 1 \\ \omega^2 & 1 & z + \omega \end{vmatrix} = 1\)",
    r"\(\Rightarrow \begin{vmatrix} z & z & z \\ \omega & z + \omega^2 & 1 \\ \omega^2 & 1 & z + \omega \end{vmatrix} = 1\)",
    r"\(\Rightarrow z\begin{vmatrix} 1 & 0 & 0 \\ \omega & z + \omega^2 - \omega & 1 - \omega \\ \omega^2 & 1 - \omega^2 & z + \omega - \omega^2 \end{vmatrix} = 1\)",
    r"\(\Rightarrow z^3 = 1 \quad \therefore z = \omega^2, \omega, 1\)",
    r"\(\because \left|\frac{z - a}{z + b}\right| = 1 \Rightarrow |z - a| = |z + b|;\ b \ne -z\)",
    "Now if z = 1 then number of ordered pairs (a, b) is 4",
    r"and if \(z = \omega\) or \(\omega^2\) then number of ordered pairs (a, b) is 6",
    r"\(\therefore\) total 10 ordered pairs (a, b) are possible"))

at(12)

q(22, "Conic Sections",
  p(r"Let \(y^2 = 12x\) be the parabola and S be its focus. Let PQ be a focal chord of the parabola such that \((SP)(SQ) = \frac{147}{4}\). Let C be the circle described taking PQ as a diameter. If the equation of the circle C is \(64x^2 + 64y^2 - \alpha x - 64\sqrt{3}y = \beta\), then \(\beta - \alpha\) is equal to ________"),
  [],
  {"value": 1328, "tolerance": 0},
  p(r"\(y^2 = 12x\), \(a = 3\), \(SP \times SQ = \frac{147}{4}\)",
    r"let \(P(3t^2, 6t)\) & \(t_1t_2 = -1\), \(Q\left(\frac{3}{t^2}, \frac{-6}{t}\right)\)",
    "S(3, 0)",
    r"\(SP \times SQ = PM \cdot QM_2\)",
    r"\(= (3 + 3t^2)\left(3 + \frac{3}{t^2}\right) = \frac{147}{4}\)",
    r"\(\Rightarrow \frac{(1 + t^2)^2}{t^2} = \frac{49}{12}\)",
    r"\(\Rightarrow t^2 = \frac{3}{4}, \frac{4}{3} \Rightarrow t = \pm\frac{\sqrt{3}}{2}, \pm\frac{2}{\sqrt{3}}\)",
    r"let \(t = -\frac{\sqrt{3}}{2}\): \(P\left(\frac{9}{4}, -3\sqrt{3}\right)\) and \(Q(4, 4\sqrt{3})\)",
    r"\(\therefore\) equation of circle",
    r"\(\Rightarrow (x - 4)\left(x - \frac{9}{4}\right) + (y + 3\sqrt{3})(y - 4\sqrt{3}) = 0\)",
    r"\(\Rightarrow x^2 + y^2 - \frac{25}{4}x - \sqrt{3}y - 27 = 0\)",
    r"\(\Rightarrow 64x^2 + 64y^2 - 400x - 64\sqrt{3}y = 1728\)",
    r"\(\Rightarrow \alpha = 400, \beta = 1728\)",
    r"\(\beta - \alpha = 1328\)",
    "* One more circle is also possible described on PQ as diameter but in that circle the coefficient of y is positive, therefore this circle will not be acceptable."),
  note="Solution corrected: Resonance printed β = 1720 (and √13y); 64 × 27 = 1728, which gives the stated β − α = 1328.")

q(23, "Limits and Derivatives",
  p(r"If \(\lim_{t \to 0}\left(\int_0^1 (3x + 5)^t\,dx\right)^{\frac{1}{t}} = \frac{\alpha}{5e}\left(\frac{8}{5}\right)^{\frac{2}{3}}\), then \(\alpha\) is equal to ________"),
  [],
  {"value": 64, "tolerance": 0},
  p(r"\(\lim_{t \to 0}\left(\int_0^1 (3x + 5)^t\,dx\right)^{\frac{1}{t}}\) \(\left\lbrace \because 1^\infty \text{ form} \right\rbrace\)",
    r"\(\Rightarrow e^{\lim_{t \to 0} \frac{1}{t}\left[\left(\frac{(3x + 5)^{t+1}}{3(t + 1)}\right)_0^1 - 1\right]} = e^{\lim_{t \to 0} \frac{8^{t+1} - 5^{t+1} - 3t - 3}{3t(t + 1)}} = e^{\lim_{t \to 0} \left(\frac{8(8^t - 1) - 5(5^t - 1) - 3t}{t}\right)\left(\frac{1}{3(t + 1)}\right)}\)",
    r"\(\Rightarrow e^{\frac{8\ln 8 - 5\ln 5 - 3}{3}}\)",
    r"\(\Rightarrow \frac{1}{e}\left(\frac{8}{5}\right)^{\frac{2}{3}}\left(\frac{64}{5}\right) = \frac{\alpha}{5e}\left(\frac{8}{5}\right)^{\frac{2}{3}}\)",
    r"\(\Rightarrow \alpha = 64\)"))

at(13)

q(24, "Integrals",
  p(r"If \(24\int_0^{\frac{\pi}{4}}\left(\left|\sin\left(4x - \frac{\pi}{12}\right)\right| + [2\sin x]\right)dx = 2\pi + \alpha\), where [.] denotes the greatest integer function, then \(\alpha\) is equal to ________."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(= 24\int_0^{\pi/48} -\sin\left(4x - \frac{\pi}{12}\right)dx + 24\int_{\pi/48}^{\pi/4} \sin\left(4x - \frac{\pi}{12}\right)dx + 24\int_0^{\pi/6} 0\,dx + 24\int_{\pi/6}^{\pi/4} 1\,dx\)",
    r"\(= 24\left[\frac{1 - \cos\frac{\pi}{12}}{4} - \frac{-\cos\frac{\pi}{12} - 1}{4}\right] + 24\left(\frac{\pi}{4} - \frac{\pi}{6}\right)\)",
    r"\(= 2\pi + 12\)",
    r"\(\alpha = 12\)"))

q(25, "Sequences and Series",
  p(r"Let \(a_1, a_2, \ldots, a_{2024}\) be an Arithmetic Progression such that \(a_1 + (a_5 + a_{10} + a_{15} + \ldots + a_{2020}) + a_{2024} = 2233\). Then \(a_1 + a_2 + a_3 + \ldots + a_{2024}\) is equal to ________"),
  [],
  {"value": 11132, "tolerance": 0},
  p(r"\(\because a_1 + a_{2024} = a_5 + a_{2020} = a_{10} + a_{2015} = \ldots\)",
    r"\(\therefore a_1 + (a_5 + a_{10} + a_{15} + \ldots + a_{2020}) + a_{2024} = 2233\)",
    r"\(202[a_1 + a_{2024}] + [a_1 + a_{2024}] = 2233\)",
    r"\(203[a_1 + a_{2024}] = 2233\)",
    r"\([a_1 + a_{2024}] = 11\)",
    r"Now \(a_1 + a_2 + \ldots + a_{2024} = \frac{2024}{2} \times (a_1 + a_{2024}) = 1012 \times 11 = 11132\)"))

paper.save()
