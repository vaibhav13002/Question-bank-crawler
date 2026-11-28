"""29 Jan 2025 Shift 1, Maths (Q1-Q25), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-29-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Permutations and Combinations",
  p(r"Let P be the set of seven digit numbers with sum of their digits equal to 11. If the numbers in P are formed by using the digits 1, 2 and 3 only, then the number of elements in the set P is:"),
  opts("161", "173", "164", "158"),
  ["A"],
  p(r"Case – I: 3 2 2 1 1 1 1 \(\Rightarrow \frac{7!}{2!4!} = \frac{7 \times 6 \times 5}{2} = 105\)",
    r"Case – II: 2 2 2 2 1 1 1 \(\Rightarrow \frac{7!}{4!3!} = \frac{7 \times 6 \times 5}{6} = 35\)",
    r"Case – III: 3 3 1 1 1 1 1 \(\Rightarrow \frac{7!}{5!2!} = \frac{7 \times 6}{2} = 21\)",
    r"Total number of 7 digit numbers \(= 105 + 35 + 21 = 161\)"))

q(2, "Binomial Theorem",
  p(r"The least value of n for which the number of integral terms in the Binomial expansion of \(\left(\sqrt[3]{7} + \sqrt[12]{11}\right)^n\) is 183, is:"),
  opts("2172", "2148", "2196", "2184"),
  ["D"],
  p(r"\(T_{r+1} = {}^nC_r\, 7^{\frac{n-r}{3}}\, 11^{\frac{r}{12}}\)",
    r"\(r = 12k\) and \(n = 3m\)",
    r"\(r = 0, 12, 24, 36, \ldots\)",
    r"\(T_{183}: r = 0 + 182 \times 12 = 2184\)",
    r"\(n = 2184\)"))

q(3, "Vector Algebra",
  p(r"Let \(\vec{a} = 2\hat{i} - \hat{j} + 3\hat{k}\), \(\vec{b} = 3\hat{i} - 5\hat{j} + \hat{k}\) and \(\vec{c}\) be a vector such that \(\vec{a} \times \vec{c} = \vec{c} \times \vec{b}\) and \((\vec{a} + \vec{c}) \cdot (\vec{b} + \vec{c}) = 168\). Then the maximum value of \(|\vec{c}|^2\) is:"),
  opts("77", "154", "462", "308"),
  ["D"],
  p(r"\(\vec{a} \times \vec{c} = -\vec{b} \times \vec{c}\)",
    r"\((\vec{a} + \vec{b}) \times \vec{c} = \vec{0}\)",
    r"\(\vec{c} = \lambda(\vec{a} + \vec{b})\)",
    r"\(\vec{c} = \lambda(5\hat{i} - 6\hat{j} + 4\hat{k})\)",
    r"\(|\vec{c}|^2 = 77\lambda^2\)",
    r"\(\vec{a} \cdot \vec{b} + \vec{a} \cdot \vec{c} + \vec{b} \cdot \vec{c} + |\vec{c}|^2 = 168\)",
    r"\(14 + \vec{c} \cdot (\vec{a} + \vec{b}) + |\vec{c}|^2 = 168\)",
    r"\(14 + \lambda|\vec{a} + \vec{b}|^2 + 77\lambda^2 = 168\)",
    r"\(14 + 77\lambda + 77\lambda^2 = 168\)",
    r"\(77\lambda + 77\lambda^2 = 154\)",
    r"\(\lambda^2 + \lambda - 2 = 0\)",
    r"\(\lambda = -2, 1\)",
    r"So maximum value of \(|\vec{c}|^2 = (-2)^2 \times 77 = 4 \times 77 = 308\)"))

at(3)

q(4, "Determinants",
  p(r"Let M and m respectively be the maximum and the minimum values of",
    r"\[f(x) = \begin{vmatrix} 1 + \sin^2 x & \cos^2 x & 4\sin 4x \\ \sin^2 x & 1 + \cos^2 x & 4\sin 4x \\ \sin^2 x & \cos^2 x & 1 + 4\sin 4x \end{vmatrix}, \quad x \in \mathbb{R}\]",
    r"Then \(M^4 - m^4\) is equal to:"),
  opts("1280", "1215", "1295", "1040"),
  ["A"],
  p(r"\(C_1 \rightarrow C_1 + C_2\)",
    r"\[f(x) = \begin{vmatrix} 2 & \cos^2 x & 4\sin 4x \\ 2 & 1 + \cos^2 x & 4\sin 4x \\ 1 & \cos^2 x & 1 + 4\sin 4x \end{vmatrix}\]",
    r"\(R_2 \rightarrow R_2 - R_1\)",
    r"\[f(x) = \begin{vmatrix} 2 & \cos^2 x & 4\sin 4x \\ 0 & 1 & 0 \\ 1 & \cos^2 x & 1 + 4\sin 4x \end{vmatrix}\]",
    r"\(f(x) = 2(1 + 4\sin 4x) - 4\sin 4x\)",
    r"\(f(x) = 2 + 4\sin 4x\)",
    r"\(M = 6,\ m = -2\)",
    r"\(M^4 - m^4 = 6^4 - (-2)^4 = 1296 - 16 = 1280\)"))

q(5, "Determinants",
  p(r"Let \(A = [a_{ij}] = \begin{bmatrix} \log_5 128 & \log_4 5 \\ \log_5 8 & \log_4 25 \end{bmatrix}\).",
    r"If \(A_{ij}\) is the cofactor of \(a_{ij}\), \(C_{ij} = \sum_{k=1}^{2} a_{ik} A_{jk}\), \(1 \le i, j \le 2\), and \(C = [C_{ij}]\), then \(8|C|\) is equal to:"),
  opts("222", "262", "288", "242"),
  ["D"],
  p(r"\(|A| = \log_5 128 \cdot \log_4 25 - \log_5 8 \cdot \log_4 5\)",
    r"\(|A| = (7\log_5 2)(\log_2 5) - (3\log_5 2)\left(\frac{1}{2}\log_2 5\right) = 7 - \frac{3}{2} = \frac{11}{2}\)",
    r"\(C_{11} = a_{11}A_{11} + a_{12}A_{12} = |A| = \frac{11}{2}\)",
    r"\(C_{12} = a_{11}A_{21} + a_{12}A_{22} = 0\)",
    r"\(C_{21} = a_{21}A_{11} + a_{22}A_{12} = 0\)",
    r"\(C_{22} = a_{21}A_{21} + a_{22}A_{22} = |A| = \frac{11}{2}\)",
    r"\(C = \begin{bmatrix} \frac{11}{2} & 0 \\ 0 & \frac{11}{2} \end{bmatrix} \Rightarrow |C| = \frac{121}{4}\)",
    r"\(8|C| = 242\)"))

at(4)

q(6, "Complex Numbers and Quadratic Equations",
  p(r"Let \(|z_1 - 8 - 2i| \le 1\) and \(|z_2 - 2 + 6i| \le 2\), \(z_1, z_2 \in \mathbb{C}\). Then the minimum value of \(|z_1 - z_2|\) is:"),
  opts("10", "13", "3", "7"),
  ["D"],
  p(img(6, 4, (170, 195, 435, 320), "two disjoint circles with centres C1(8, 2) and C2(2, −6) joined by a line meeting them at A and B"),
    r"\(r_A = 1\)",
    r"\(r_B = 2\)",
    r"\(C_1C_2 = \sqrt{(8-2)^2 + (2-(-6))^2} = 10\)",
    r"minimum value of \(|z_1 - z_2| = C_1C_2 - (r_A + r_B) = 10 - 3 = 7\)"))

q(7, "Application of Integrals",
  p(r"Let the area of the region \(\left\lbrace (x, y) : 2y \le x^2 + 3,\ y + |x| \le 3,\ y \ge |x - 1| \right\rbrace\) be A. Then 6A is equal to"),
  opts("18", "14", "12", "16"),
  ["B"],
  p(r"\(y \ge |x - 1|\)",
    r"\(y \le 3 - |x|\)",
    r"\(y \le \frac{x^2 + 3}{2}\)",
    r"As per the question, shaded area is the required area \(= \int_{-1}^{1}\left(\frac{x^2 + 3}{2} - 1 + x\right)dx + \text{Area of } \Delta CDE\)",
    r"\(A = \int_0^1 (x^2 + 1)\,dx + \frac{1}{2} \times 2 \times 1\)",
    r"\(= \left[\frac{x^3}{3} + x\right]_0^1 + 1\)",
    r"\(= \frac{4}{3} + 1 = \frac{7}{3}\)",
    r"\(6A = 14\)",
    img(7, 4, (170, 985, 640, 1295), "region bounded by y = (x²+3)/2, y = 3 − |x| and y = |x − 1| shaded between A(−1, 2), C(1, 2), D(1, 0) and E(2, 1)")))

at(5)

q(8, "Sequences and Series",
  p(r"Consider an A. P. of positive integers, whose sum of the first three terms is 54 and the sum of the first twenty terms lies between 1600 and 1800. Then its 11<sup>th</sup> term is:"),
  opts("90", "122", "84", "108"),
  ["A"],
  p(r"Let the terms of AP be \(a - d, a, a + d, \ldots\)",
    r"\(a - d + a + a + d = 54 \Rightarrow a = 18\)",
    r"\(T_{20} = (a - d) + 19d\)",
    r"\(1600 \lt S_{20} \lt 1800\)",
    r"\(1600 \lt \frac{20}{2}[\text{1st term} + \text{last term}] \lt 1800\)",
    r"\(1600 \lt 10[(a - d) + a + 18d] \lt 1800\)",
    r"\(160 \lt 2a + 17d \lt 180\)",
    r"\(160 - 2a \lt 17d \lt 180 - 2a\)",
    r"\(160 - 36 \lt 17d \lt 180 - 36\)",
    r"\(124 \lt 17d \lt 144\)",
    r"\(7.29 \lt d \lt 8.47\)",
    r"\(\therefore d = 8\) [\(\because\) d is an integer]",
    r"\(T_{11} = (a - d) + 10d = a + 9d = 18 + 9 \times 8 = 90\)"))

q(9, "Three Dimensional Geometry",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} + \hat{k}\) and \(\vec{b} = 2\hat{i} + 7\hat{j} + 3\hat{k}\). Let \(L_1 : \vec{r} = (-\hat{i} + 2\hat{j} + \hat{k}) + \lambda\vec{a}, \lambda \in \mathbb{R}\) and \(L_2 : \vec{r} = (\hat{j} + \hat{k}) + \mu\vec{b}, \mu \in \mathbb{R}\) be two lines. If the line \(L_3\) passes through the point of intersection of \(L_1\) and \(L_2\) and is parallel to \(\vec{a} + \vec{b}\), then \(L_3\) passes through the point:"),
  opts(r"\((8, 26, 12)\)", r"\((2, 8, 5)\)", r"\((5, 17, 4)\)", r"\((-1, -1, 1)\)"),
  ["A"],
  p(r"Co-ordinates of point on line \(L_1\) be \((-1 + \lambda, 2 + 2\lambda, 1 + \lambda)\)",
    r"Co-ordinates of point on line \(L_2\) be \((2\mu, 1 + 7\mu, 1 + 3\mu)\)",
    r"Now \(-1 + \lambda = 2\mu\) ...(1)",
    r"\(2 + 2\lambda = 1 + 7\mu\) ...(2)",
    r"\(1 + \lambda = 1 + 3\mu\) ...(3)",
    r"from equations, \(\lambda = 3, \mu = 1\)",
    r"intersection point be \((2, 8, 4)\)",
    r"\(\vec{a} + \vec{b} = 3\hat{i} + 9\hat{j} + 4\hat{k}\)",
    r"Equation of line \(L_3 : \frac{x-2}{3} = \frac{y-8}{9} = \frac{z-4}{4}\)",
    r"it passes through \((8, 26, 12)\)"))

q(10, "Straight Lines",
  p(r"Let ABC be a triangle formed by the lines \(7x - 6y + 3 = 0\), \(x + 2y - 31 = 0\) and \(9x - 2y - 19 = 0\). Let the point \((h, k)\) be the image of the centroid of \(\Delta ABC\) in the line \(3x + 6y - 53 = 0\). Then \(h^2 + k^2 + hk\) is equal to:"),
  opts("40", "37", "36", "47"),
  ["B"],
  p(r"Vertices of triangle \(A(9, 11), B(5, 13), C(3, 4)\)",
    r"centroid of \(\Delta ABC = \left(\frac{17}{3}, \frac{28}{3}\right)\)",
    r"image of centroid in \(3x + 6y - 53 = 0\) be",
    r"\[\frac{h - \frac{17}{3}}{3} = \frac{k - \frac{28}{3}}{6} = -2\left(\frac{17 + 56 - 53}{9 + 36}\right)\]",
    r"\(h = 3, k = 4\)",
    r"Now \(h^2 + k^2 + hk = 9 + 16 + 12 = 37\)"))

at(6)

q(11, "Three Dimensional Geometry",
  p(r"Let \(L_1 : \frac{x-1}{1} = \frac{y-2}{-1} = \frac{z-1}{2}\) and \(L_2 : \frac{x+1}{-1} = \frac{y-2}{2} = \frac{z}{1}\) be two lines.",
    r"Let \(L_3\) be a line passing through the point \((\alpha, \beta, \gamma)\) and be perpendicular to both \(L_1\) and \(L_2\). If \(L_3\) intersects \(L_1\), then \(|5\alpha - 11\beta - 8\gamma|\) equals:"),
  opts("25", "18", "16", "20"),
  ["A"],
  p(r"For DR's of \(L_3\): \(\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & -1 & 2 \\ -1 & 2 & 1 \end{vmatrix} = -5\hat{i} - 3\hat{j} + \hat{k}\)",
    r"DR's of \(L_3\) are: 5, 3, −1",
    r"\(L_3 : \frac{x - \alpha}{5} = \frac{y - \beta}{3} = \frac{z - \gamma}{-1} = \lambda_1\)",
    r"co-ordinates of point on \(L_3\): \((5\lambda_1 + \alpha, 3\lambda_1 + \beta, -\lambda_1 + \gamma)\)",
    r"\(L_1 : \frac{x-1}{1} = \frac{y-2}{-1} = \frac{z-1}{2} = \lambda_2\)",
    r"co-ordinates of point on \(L_1\): \((\lambda_2 + 1, -\lambda_2 + 2, 2\lambda_2 + 1)\)",
    r"For intersection point",
    r"\(5\lambda_1 + \alpha = \lambda_2 + 1,\ 3\lambda_1 + \beta = -\lambda_2 + 2,\ -\lambda_1 + \gamma = 2\lambda_2 + 1\)",
    r"\(\lambda_1 = \frac{3 - \alpha - \beta}{8} = \frac{5 - 2\beta - \gamma}{5}\)",
    r"\(\Rightarrow 5\alpha - 11\beta - 8\gamma = -25\)",
    r"\(|5\alpha - 11\beta - 8\gamma| = 25\)"),
  note="Solution corrected: source printed λ1 = (3 − β − γ)/8 and 15α; elimination gives (3 − α − β)/8 and 5α − 11β − 8γ = −25.")

q(12, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\cos x(\log_e(\cos x))^2\,dy + (\sin x - 3y\sin x\log_e(\cos x))\,dx = 0\), \(x \in \left(0, \frac{\pi}{2}\right)\). If \(y\left(\frac{\pi}{4}\right) = \frac{-1}{\log_e 2}\), then \(y\left(\frac{\pi}{6}\right)\) is equal to:"),
  opts(r"\(\frac{1}{\log_e(3) - \log_e(4)}\)", r"\(-\frac{1}{\log_e(4)}\)", r"\(\frac{2}{\log_e(3) - \log_e(4)}\)", r"\(\frac{1}{\log_e(4) - \log_e(3)}\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} - \frac{3\tan x}{\ln\cos x}\,y = \frac{-\tan x}{(\ln\cos x)^2}\)",
    r"I.F. \(= e^{\int \frac{-3\tan x}{\ln\cos x}dx}\); \(\ln\cos x = t \Rightarrow -\tan x\,dx = dt\)",
    r"\(= e^{3\int \frac{dt}{t}} = e^{3\ln t} = t^3\)",
    r"I.F. \(= (\ln\cos x)^3\)",
    r"\(y(\ln\cos x)^3 = \int \frac{-\tan x}{(\ln\cos x)^2}(\ln\cos x)^3\,dx = \int -(\tan x)(\ln\cos x)\,dx\)",
    r"\(\ln\cos x = t \Rightarrow -\tan x\,dx = dt\)",
    r"\(= \int t\,dt = \frac{t^2}{2} + C\)",
    r"\(y(\ln\cos x)^3 = \frac{(\ln\cos x)^2}{2} + C\)",
    r"\(y\left(\frac{\pi}{4}\right) = -\frac{1}{\ln 2} \Rightarrow \left(\ln\frac{1}{\sqrt{2}}\right)^3\left(-\frac{1}{\ln 2}\right) = \frac{\left(\ln\frac{1}{\sqrt{2}}\right)^2}{2} + C\)",
    r"\(\frac{1}{8}(\ln 2)^2 = \frac{1}{8}(\ln 2)^2 + C\)",
    r"\(C = 0\)",
    r"\(y = \frac{1}{2\ln\cos x}\)",
    r"\(y\left(\frac{\pi}{6}\right) = \frac{1}{2\ln\frac{\sqrt{3}}{2}} \Rightarrow y\left(\frac{\pi}{6}\right) = \frac{1}{\log_e(3) - \log_e(4)}\)"))

at(7)

q(13, "Sequences and Series",
  p(r"The value of \(\lim_{n \to \infty}\left(\sum_{k=1}^{n} \frac{k^3 + 6k^2 + 11k + 5}{(k+3)!}\right)\) is:"),
  opts("2", r"\(\frac{4}{3}\)", r"\(\frac{7}{3}\)", r"\(\frac{5}{3}\)"),
  ["D"],
  p(r"\(\lim_{n \to \infty} \sum_{k=1}^{n} \frac{k^3 + 6k^2 + 11k + 6 - 1}{(k+3)!}\)",
    r"\(= \lim_{n \to \infty} \sum_{k=1}^{n} \frac{(k+1)(k+2)(k+3) - 1}{(k+3)!}\)",
    r"\(= \lim_{n \to \infty} \sum_{k=1}^{n} \left[\frac{k!(k+1)(k+2)(k+3) - k!}{k!(k+3)!}\right]\)",
    r"\(= \lim_{n \to \infty} \sum_{k=1}^{n} \left[\frac{(k+3)! - k!}{k!(k+3)!}\right]\)",
    r"\(= \lim_{n \to \infty} \sum_{k=1}^{n} \left[\frac{1}{k!} - \frac{1}{(k+3)!}\right]\)",
    r"\(= \lim_{n \to \infty} \left[\frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} - \frac{1}{(n+3)!} - \frac{1}{(n+2)!} - \frac{1}{(n+1)!}\right]\)",
    r"\(= 1 + \frac{1}{2} + \frac{1}{6} = \frac{5}{3}\)"))

q(14, "Conic Sections",
  p(r"Let the ellipse \(E_1 : \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\), \(a \gt b\) and \(E_2 : \frac{x^2}{A^2} + \frac{y^2}{B^2} = 1\), \(A \lt B\) have same eccentricity \(\frac{1}{\sqrt{3}}\). Let the product of their lengths of latus rectums be \(\frac{32}{\sqrt{3}}\), and the distance between the foci of \(E_1\) be 4. If \(E_1\) and \(E_2\) meet at A, B, C and D, then the area of the quadrilateral ABCD equals:"),
  opts(r"\(\frac{18\sqrt{6}}{5}\)", r"\(6\sqrt{6}\)", r"\(\frac{24\sqrt{6}}{5}\)", r"\(\frac{12\sqrt{6}}{5}\)"),
  ["C"],
  p(r"\(ae = 2,\ e = \frac{1}{\sqrt{3}}\)",
    r"\(\Rightarrow a = 2\sqrt{3},\ b^2 = a^2(1 - e^2) = 8\)",
    r"\(\frac{2b^2}{a} \times \frac{2A^2}{B} = \frac{32}{\sqrt{3}},\ e^2 = 1 - \frac{A^2}{B^2} = \frac{1}{3}\)",
    r"\(A^2 = 2B \Rightarrow B^2 = \frac{3}{2}A^2\)",
    r"\(\frac{2}{3}B^2 = 2B \Rightarrow B = 3, A^2 = 6\)",
    img(14, 8, (170, 415, 560, 725), "two ellipses x²/12 + y²/8 = 1 and x²/6 + y²/9 = 1 intersecting at A, B, C, D forming a rectangle"),
    r"ellipses are: \(\frac{x^2}{12} + \frac{y^2}{8} = 1\) ...(1)",
    r"and: \(\frac{x^2}{6} + \frac{y^2}{9} = 1\) ...(2)",
    r"from (1) and (2): \(y^2 = 6x^2\) ...(3)",
    r"Intersection points are \(A\left(\sqrt{\frac{6}{5}}, \frac{6}{\sqrt{5}}\right), B\left(-\sqrt{\frac{6}{5}}, \frac{6}{\sqrt{5}}\right), C\left(-\sqrt{\frac{6}{5}}, -\frac{6}{\sqrt{5}}\right), D\left(\sqrt{\frac{6}{5}}, -\frac{6}{\sqrt{5}}\right)\)",
    r"Area of ABCD \(= \left(2 \times \frac{6}{\sqrt{5}}\right) \times \left(2 \times \sqrt{\frac{6}{5}}\right) = \frac{24\sqrt{6}}{5}\)"))

q(15, "Complex Numbers and Quadratic Equations",
  p(r"The number of solutions of the equation \(\left(\frac{9}{x} - \frac{9}{\sqrt{x}} + 2\right)\left(\frac{2}{x} - \frac{7}{\sqrt{x}} + 3\right) = 0\) is:"),
  opts("1", "3", "2", "4"),
  ["D"],
  p(r"\((9 - 9\sqrt{x} + 2x)(2 - 7\sqrt{x} + 3x) = 0\)",
    r"\((2\sqrt{x} - 3)(\sqrt{x} - 3)(3\sqrt{x} - 1)(\sqrt{x} - 2) = 0\)",
    r"\(\Rightarrow x = \frac{9}{4}, 9, \frac{1}{9}, 4\)",
    r"Number of solutions = 4"))

at(9)

q(16, "Relations and Functions",
  p(r"Define a relation R on the interval \(\left[0, \frac{\pi}{2}\right)\) by x R y if and only if \(\sec^2 x - \tan^2 y = 1\). Then R is:"),
  opts("reflexive but neither symmetric nor transitive", "an equivalence relation",
       "both reflexive and symmetric but not transitive", "both reflexive and transitive but not symmetric"),
  ["B"],
  p(r"Reflexive: \(xRx \Rightarrow \sec^2 x - \tan^2 x = 1\)",
    r"Symmetric: \(xRy \Rightarrow \sec^2 x - \tan^2 y = 1\)",
    r"\(\Rightarrow 1 + \tan^2 x - (\sec^2 y - 1) = 1\)",
    r"\(\Rightarrow -(\sec^2 y - \tan^2 x) = -1\)",
    r"\(\Rightarrow \sec^2 y - \tan^2 x = 1\)",
    r"\(\Rightarrow yRx\)",
    r"Transitive: \(xRy \Rightarrow \sec^2 x - \tan^2 y = 1\); \(yRz \Rightarrow \sec^2 y - \tan^2 z = 1\)",
    r"Add: \(\sec^2 x + 1 - \tan^2 z = 2\)",
    r"\(\sec^2 x - \tan^2 z = 1\)",
    r"The relation R is symmetric, reflexive and transitive, so the relation R is an equivalence relation."))

q(17, "Conic Sections",
  p(r"Two parabolas have the same focus \((4, 3)\) and their directrices are the x-axis and the y-axis, respectively. If these parabolas intersect at the points A and B, then \((AB)^2\) is equal to:"),
  opts("384", "392", "192", "96"),
  ["C"],
  p(r"Equation of parabolas are:",
    r"\((x - 4)^2 + (y - 3)^2 = x^2\) ...(i)",
    r"\((x - 4)^2 + (y - 3)^2 = y^2\) ...(ii)",
    img(17, 9, (170, 816, 440, 1048), "two parabolas with common focus F intersecting at A and B"),
    r"Subtracting equation (ii) from equation (i)",
    r"\(x^2 - y^2 = 0 \Rightarrow y = -x, y = x\)",
    r"By \(y = -x\), equation has imaginary roots",
    r"By taking \(y = x\):",
    r"\(x^2 - 14x + 25 = 0\) (roots \(x_1, x_2\))",
    r"\(y^2 - 14y + 25 = 0\) (roots \(y_1, y_2\))",
    r"\((AB)^2 = (x_1 - x_2)^2 + (y_1 - y_2)^2 = (x_1 + x_2)^2 - 4x_1x_2 + (y_1 + y_2)^2 - 4y_1y_2 = (196 - 100) \times 2 = 192\)"))

at(10)

q(18, "Statistics",
  p(r"Let \(x_1, x_2, \ldots, x_{10}\) be ten observations such that \(\sum_{i=1}^{10}(x_i - 2) = 30\), \(\sum_{i=1}^{10}(x_i - \beta)^2 = 98\), \(\beta \gt 2\), and their variance is \(\frac{4}{5}\). If \(\mu\) and \(\sigma^2\) are respectively the mean and the variance of \(2(x_1 - 1) + 4\beta, 2(x_2 - 1) + 4\beta, \ldots, 2(x_{10} - 1) + 4\beta\), then \(\frac{\beta\mu}{\sigma^2}\) is equal to:"),
  opts("90", "120", "100", "110"),
  ["C"],
  p(r"\(\sum_{i=1}^{10}(x_i - 2) = 30 \Rightarrow \sum_{i=1}^{10} x_i = 50\)",
    r"\(\frac{4}{5} = \frac{\sum x_i^2}{10} - \left(\frac{\sum x_i}{10}\right)^2\)",
    r"\(\frac{4}{5} = \frac{\sum x_i^2}{10} - 25 \Rightarrow \sum_{i=1}^{10} x_i^2 = 258\)",
    r"\(\sum_{i=1}^{10}(x_i - \beta)^2 = 98\)",
    r"\(\Rightarrow \sum_{i=1}^{10}(x_i^2 - 2\beta x_i + \beta^2) = 98\)",
    r"\(\Rightarrow 258 - 2\beta(50) + 10\beta^2 = 98\)",
    r"\(\Rightarrow \beta^2 - 10\beta + 16 = 0\)",
    r"\(\Rightarrow (\beta - 8)(\beta - 2) = 0\)",
    r"\(\Rightarrow \beta = 8\) or \(\beta = 2\)",
    r"\(\Rightarrow \beta = 8\) (as \(\beta \gt 2\))",
    r"Now \(2(x_1 - 1) + 4\beta, 2(x_2 - 1) + 4\beta, \ldots, 2(x_{10} - 1) + 4\beta\) are \(2x_1 + 30, 2x_2 + 30, \ldots, 2x_{10} + 30\)",
    r"\(\mu = 2(5) + 30 = 40\)",
    r"\(\sigma^2 = (2)^2\left(\frac{4}{5}\right) = \frac{16}{5}\)",
    r"\(\therefore \frac{\beta\mu}{\sigma^2} = \frac{8 \times 40}{16/5} = 100\)"))

q(19, "Integrals",
  p(r"The integral \(80\int_0^{\pi/4}\left(\frac{\sin\theta + \cos\theta}{9 + 16\sin 2\theta}\right)d\theta\) is equal to:"),
  opts(r"\(6\log_e 4\)", r"\(4\log_e 3\)", r"\(2\log_e 3\)", r"\(3\log_e 4\)"),
  ["B"],
  p(r"\(\sin\theta - \cos\theta = t\)",
    r"\((\cos\theta + \sin\theta)\,d\theta = dt\)",
    r"\(1 - \sin 2\theta = t^2\)",
    r"\(80\int_{-1}^{0} \frac{dt}{9 + 16(1 - t^2)}\)",
    r"\(= 80\int_{-1}^{0} \frac{dt}{25 - 16t^2}\)",
    r"\(= \frac{80}{10} \times \frac{1}{4}\left[\ln\left(\frac{5 + 4t}{5 - 4t}\right)\right]_{-1}^{0}\)",
    r"\(= 2\left[\ln 1 - \ln\left(\frac{1}{9}\right)\right]\)",
    r"\(= 4\ln 3\)"))

at(11)

q(20, "Conic Sections",
  p(r"Let the line \(x + y = 1\) meet the circle \(x^2 + y^2 = 4\) at the points A and B. If the line perpendicular to AB and passing through the mid point of the chord AB intersects the circle at C and D, then the area of the quadrilateral ADBC is equal to:"),
  opts(r"\(\sqrt{14}\)", r"\(2\sqrt{14}\)", r"\(3\sqrt{7}\)", r"\(5\sqrt{7}\)"),
  ["B"],
  p(r"\(CE \cdot ED = AE \cdot EB\)",
    img(20, 11, (240, 600, 505, 878), "circle x² + y² = 4 with chord AB on x + y = 1, midpoint E(1/2, 1/2) and diameter CD along y = x"),
    r"\(AB : x + y = 1\)",
    r"\(CD : x - y = 0\)",
    r"\(\Rightarrow E = \left(\frac{1}{2}, \frac{1}{2}\right), C(\sqrt{2}, \sqrt{2}), D(-\sqrt{2}, -\sqrt{2})\)",
    r"\(ED = \sqrt{\frac{9 + 4\sqrt{2}}{2}},\ EC = \sqrt{\frac{9 - 4\sqrt{2}}{2}}\)",
    r"\(CE \cdot ED = AE \cdot AE \Rightarrow AE^2 = \sqrt{\frac{81 - 32}{4}} = \frac{7}{2} \Rightarrow AE = \sqrt{\frac{7}{2}}\)",
    r"Area \(= \frac{1}{2}(CD)(AB) = \frac{1}{2}(4)(2)\sqrt{\frac{7}{2}} = 2\sqrt{14}\)"))

q(21, "Limits and Derivatives",
  p(r"Let [t] be the greatest integer less than or equal to t. Then the least value of \(p \in \mathbb{N}\) for which",
    r"\[\lim_{x \to 0^+}\left(x\left(\left[\frac{1}{x}\right] + \left[\frac{2}{x}\right] + \ldots + \left[\frac{p}{x}\right]\right) - x^2\left(\left[\frac{1}{x^2}\right] + \left[\frac{2^2}{x^2}\right] + \ldots + \left[\frac{9^2}{x^2}\right]\right)\right) \ge 1\]",
    r"is equal to ______."),
  [], {"value": 24, "tolerance": 0},
  p(r"\((1 + 2 + 3 + \ldots + p) - (1^2 + 2^2 + 3^2 + \ldots + 9^2) \ge 1\)",
    r"\(\frac{p(p+1)}{2} - \frac{9 \times 10 \times 19}{6} \ge 1\)",
    r"\(\Rightarrow p^2 + p - 572 \ge 0\)",
    r"\(\Rightarrow p \in \left(-\infty, \frac{-1 - \sqrt{2289}}{2}\right] \cup \left[\frac{-1 + \sqrt{2289}}{2}, \infty\right)\)",
    r"\(\because p \in \mathbb{N} \Rightarrow p \ge 24\)"))

at(12)

q(22, "Inverse Trigonometric Functions",
  p(r"Let \(S = \left\lbrace x : \cos^{-1}x = \pi + \sin^{-1}x + \sin^{-1}(2x + 1) \right\rbrace\). Then \(\sum_{x \in S}(2x - 1)^2\) is equal to ______."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\cos^{-1}x = \pi + \sin^{-1}x + \sin^{-1}(2x + 1)\), Domain: \(-1 \le x \le 0\)",
    r"\(\frac{\pi}{2} - \sin^{-1}x = \pi + \sin^{-1}x + \sin^{-1}(2x + 1)\)",
    r"\(-\frac{\pi}{2} - 2\sin^{-1}x = \sin^{-1}(2x + 1)\)",
    r"\(\sin\left(-\frac{\pi}{2} - 2\sin^{-1}x\right) = \sin(\sin^{-1}(2x + 1))\)",
    r"\(-\cos(2\sin^{-1}x) = 2x + 1\)",
    r"\(-(1 - 2x^2) = 2x + 1\)",
    r"\(2x^2 - 2x - 2 = 0\)",
    r"\(x^2 - x - 1 = 0\)",
    r"\(x = \frac{1 \pm \sqrt{5}}{2}\)",
    r"but \(x = \frac{1 - \sqrt{5}}{2}\), \(\because -1 \le x \le 0\)",
    r"So, \(\sum_{x \in S}(2x - 1)^2 = (-\sqrt{5})^2 = 5\)"))

q(23, "Permutations and Combinations",
  p(r"The number of 6-letter words, with or without meaning, that can be formed using the letters of the word MATHS such that any letter that appears in the words must appear at least twice, is ______."),
  [], {"value": 1405, "tolerance": 0},
  p(r"\({}^5C_3 \times \frac{6!}{2!2!2!} + {}^5C_2\left(\frac{6!}{2!4!} \times 2 + \frac{6!}{3!3!}\right) + {}^5C_1 \cdot 1\)",
    r"\(= 10 \times 90 + 10(15 \times 2 + 20) + 5\)",
    r"\(= 900 + 500 + 5 = 1405\)"))

q(24, "Differential Equations",
  p(r"Let \(f : (0, \infty) \rightarrow \mathbb{R}\) be a twice differentiable function. If for some \(a \ne 0\), \(\int_0^1 f(\lambda x)\,d\lambda = af(x)\), \(f(1) = 1\) and \(f(16) = \frac{1}{8}\), then \(16 - f'\left(\frac{1}{16}\right)\) is equal to ______."),
  [], {"value": 112, "tolerance": 0},
  p(r"\(\int_0^1 f(\lambda x)\,d\lambda = af(x)\)",
    r"Let \(\lambda x = t\), \(d\lambda = \frac{1}{x}dt\)",
    r"\(\frac{1}{x}\int_0^x f(t)\,dt = af(x)\)",
    r"\(\int_0^x f(t)\,dt = axf(x)\)",
    r"differentiate on both sides w.r.t. x",
    r"\(f(x) = a[xf'(x) + f(x)]\)",
    r"\(f(x)(1 - a) = axf'(x)\)",
    r"\(\frac{f'(x)}{f(x)} = \left(\frac{1 - a}{a}\right)\frac{1}{x}\)",
    r"\(\ln f(x) = \left(\frac{1 - a}{a}\right)\ln x + c\)",
    r"put \(x = 1\) and \(f(1) = 1 \Rightarrow c = 0\)",
    r"put \(x = 16\) and \(f(16) = \frac{1}{8}\)",
    r"\(\Rightarrow \frac{1}{8} = (16)^{\frac{1-a}{a}} \Rightarrow -3 = \frac{4 - 4a}{a} \Rightarrow a = 4\)",
    r"\(f(x) = x^{-3/4}\)",
    r"\(f'(x) = -\frac{3}{4}x^{-7/4}\)",
    r"\(\therefore 16 - f'\left(\frac{1}{16}\right) = 16 - \left[-\frac{3}{4}(2^{-4})^{-7/4}\right]\)",
    r"\(= 16 + 96 = 112\)"))

at(13)

q(25, "Matrices",
  p(r"Let \(S = \left\lbrace m \in \mathbb{Z} : A^{m^2} + A^m = 3I - A^{-6} \right\rbrace\), where \(A = \begin{bmatrix} 2 & -1 \\ 1 & 0 \end{bmatrix}\). Then n(S) is equal to ______."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(A = \begin{bmatrix} 2 & -1 \\ 1 & 0 \end{bmatrix}, A^2 = \begin{bmatrix} 3 & -2 \\ 2 & -1 \end{bmatrix}, A^3 = \begin{bmatrix} 4 & -3 \\ 3 & -2 \end{bmatrix}\)",
    r"\(A^4 = \begin{bmatrix} 5 & -4 \\ 4 & -3 \end{bmatrix}, A^{-6} = \begin{bmatrix} -5 & 6 \\ -6 & 7 \end{bmatrix}\)",
    r"\(A^M = \begin{bmatrix} M + 1 & -M \\ M & 1 - M \end{bmatrix}, A^{M^2} = \begin{bmatrix} M^2 + 1 & -M^2 \\ M^2 & -(M^2 - 1) \end{bmatrix}\)",
    r"Now \(A^{M^2} + A^M = 3I - A^{-6}\)",
    r"\[\begin{bmatrix} M^2 + 1 & -M^2 \\ M^2 & -(M^2 - 1) \end{bmatrix} + \begin{bmatrix} M + 1 & -M \\ M & 1 - M \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 0 & 3 \end{bmatrix} - \begin{bmatrix} -5 & 6 \\ -6 & 7 \end{bmatrix}\]",
    r"\(\Rightarrow M^2 + M - 6 = 0\)",
    r"\(\Rightarrow M = -3, 2\)",
    r"\(n(S) = 2\)"))

paper.save()
