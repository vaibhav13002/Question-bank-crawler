"""28 Jun 2022 Shift 1, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-28-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(18)

q(61, "Binomial Theorem",
  p(r"If \(\displaystyle\sum_{k=1}^{31} \left({}^{31}C_k\right)\left({}^{31}C_{k-1}\right) - \sum_{k=1}^{30} \left({}^{30}C_k\right)\left({}^{30}C_{k-1}\right) = \frac{\alpha(60!)}{(30!)(31!)}\), where \(\alpha \in \mathbf{R}\), then the value of \(16\alpha\) is equal to"),
  opts(r"1411", r"1320", r"1615", r"1855"),
  ["A"],
  p(r"\(\displaystyle\sum_{k=1}^{31} {}^{31}C_k\,{}^{31}C_{k-1} - \sum_{k=1}^{30} {}^{30}C_k\,{}^{30}C_{k-1}\)",
    r"\(= \displaystyle\sum_{k=1}^{31} {}^{31}C_k \cdot {}^{31}C_{32-k} - \sum_{k=1}^{30} {}^{30}C_k \cdot {}^{30}C_{31-k}\)",
    r"\(= {}^{62}C_{32} - {}^{60}C_{31}\)",
    r"\(= \dfrac{60!}{31!\,29!}\left(\dfrac{62 \cdot 61}{32 \cdot 30} - 1\right) = \dfrac{60!}{31!\,29!}\cdot\dfrac{2822}{32 \cdot 30}\)",
    r"\(\alpha = \dfrac{2822}{32} \Rightarrow 16\alpha = 1411\)"))

q(62, "Relations and Functions",
  p(r"Let a function \(f : N \to N\) be defined by",
    r"\(f(n) = \begin{cases} 2n, & n = 2, 4, 6, 8, \ldots \\ n - 1, & n = 3, 7, 11, 15, \ldots \\ \dfrac{n + 1}{2}, & n = 1, 5, 9, 13, \ldots \end{cases}\)",
    r"then, \(f\) is"),
  opts(r"One-one but not onto", r"Onto but not one-one", r"Neither one-one nor onto", r"One-one and onto"),
  ["D"],
  p(r"When \(n = 1, 5, 9, 13\) then \(\dfrac{n + 1}{2}\) will give all odd numbers.",
    r"When \(n = 3, 7, 11, 15, \ldots\) \(n - 1\) will be even but not divisible by 4",
    r"When \(n = 2, 4, 6, 8, \ldots\) Then \(2n\) will give all multiples of 4",
    r"So range will be \(N\).",
    r"And no two values of \(n\) give same \(y\), so function is one-one and onto."))

at(19)

q(63, "Determinants",
  p(r"If the system of linear equations",
    r"\(2x + 3y - z = -2\)",
    r"\(x + y + z = 4\)",
    r"\(x - y + |\lambda| z = 4\lambda - 4\)",
    r"where \(\lambda \in R\), has no solution, then"),
  opts(r"\(\lambda = 7\)", r"\(\lambda = -7\)", r"\(\lambda = 8\)", r"\(\lambda^2 = 1\)"),
  ["B"],
  p(r"\(\begin{vmatrix} 2 & 3 & -1 \\ 1 & 1 & 1 \\ 1 & -1 & |\lambda| \end{vmatrix} = 0 \Rightarrow |\lambda| = 7\)",
    r"But at \(|\lambda| = 7\), \(D_x = D_y = D_z = 0\)",
    r"\(P_1 : 2x + 3y - z = -2\)",
    r"\(P_2 : x + y + z = 4\)",
    r"\(P_3 : x - y + |\lambda| z = 4\lambda - 4\)",
    r"So clearly \(5P_2 - 2P_1 = P_3\) so at \(\lambda = 7\), system of equation is having infinite solutions. So \(\lambda = -7\) is correct answer."))

q(64, "Matrices",
  p(r"Let \(A\) be a matrix of order \(3 \times 3\) and \(\det(A) = 2\). Then \(\det(\det(A)\ \mathrm{adj}(5\ \mathrm{adj}(A^3)))\) is equal to ______."),
  opts(r"\(512 \times 10^6\)", r"\(256 \times 10^6\)", r"\(1024 \times 10^6\)", r"\(256 \times 10^{11}\)"),
  ["A"],
  p(r"\(|A| = 2\)",
    r"\(\big||A|\ \mathrm{adj}(5\ \mathrm{adj}\,A^3)\big|\)",
    r"\(= \big|2\,\mathrm{adj}(5\ \mathrm{adj}\,A^3)\big|\)",
    r"\(= |25|A|\ \mathrm{adj}(\mathrm{adj}\,A^3)|\)",
    r"\(= 25^3\,|A|^3 \cdot |\mathrm{adj}\,A^3|^2\)",
    r"\(= 25^3 \cdot 2^3 \cdot |A^3|^4\)",
    r"\(= 25^3 \cdot 2^3 \cdot 2^{12} = 10^6 \cdot 512\)"))

q(65, "Permutations and Combinations",
  p(r"The total number of 5-digit numbers, formed by using the digits 1, 2, 3, 5, 6, 7 without repetition, which are multiple of 6, is"),
  opts(r"36", r"48", r"60", r"72"),
  ["D"],
  p(r"Number should be divisible by 6 and it should be even.",
    r"Total sum = 1 + 2 + 3 + 5 + 6 + 7 = 24",
    r"So number removed should be of type 3.",
    r"C-1 : excluding 3 \(\_\ \_\ \_\ \_\ \underline{2\text{ ways}}\) = 4! \(\times\) 2 = 48",
    r"C-2 : excluding 6 \(\_\ \_\ \_\ \_\ \underline{1\text{ way}}\) = 4! = 24",
    r"Total cases = 48 + 24 = 72"))

at(20)

q(66, "Sequences and Series",
  p(r"Let \(A_1, A_2, A_3, \ldots\) be an increasing geometric progression of positive real numbers. If \(A_1A_3A_5A_7 = \dfrac{1}{1296}\) and \(A_2 + A_4 = \dfrac{7}{36}\), then, the value of \(A_6 + A_8 + A_{10}\) is equal to"),
  opts(r"33", r"37", r"43", r"47"),
  ["C"],
  p(r"\(\dfrac{A_4}{r^3} \cdot \dfrac{A_4}{r} \cdot A_4 r \cdot A_4 r^3 = \dfrac{1}{1296}\)",
    r"\(A_4 = \dfrac{1}{6}\)",
    r"\(A_2 = \dfrac{7}{36} - \dfrac{1}{6} = \dfrac{1}{36}\)",
    r"So \(A_6 + A_8 + A_{10} = 1 + 6 + 36 = 43\)"))

q(67, "Integrals",
  p(r"Let \([t]\) denote the greatest integer less than or equal to \(t\). Then, the value of the integral",
    r"\(\displaystyle\int_0^1 [-8x^2 + 6x - 1]\,dx\) is equal to"),
  opts(r"\(-1\)", r"\(\dfrac{-5}{4}\)", r"\(\dfrac{\sqrt{17} - 13}{8}\)", r"\(\dfrac{\sqrt{17} - 16}{8}\)"),
  ["C"],
  p(r"\(\displaystyle\int_0^1 [-8x^2 + 6x - 1]\,dx\)",
    img(67, 20, (185, 790, 535, 1005), "graph of the downward parabola y = -8x squared + 6x - 1 with its vertex marked at (3/8, 1/8); it cuts the x-axis at x = 1/4 and x = 1/2"),
    r"\(\displaystyle\int_0^{1/4} (-1)\,dx + \int_{1/4}^{3/4} 0\,dx + \int_{1/2}^{3/4} -1\,dx + \int_{3/4}^{(3+\sqrt{17})/8} -2\,dx + \int_{(3+\sqrt{17})/8}^{1} -3\,dx\)",
    r"\(= -\dfrac{1}{4} - \dfrac{1}{4} - 2\left(\dfrac{3 + \sqrt{17}}{8} - \dfrac{3}{4}\right) - 3\left(1 - \dfrac{3 + \sqrt{17}}{8}\right)\)",
    r"\(= \dfrac{\sqrt{17} - 13}{8}\)"),
  note="The printed limits of the second and third integrals (1/4 to 3/4 and 1/2 to 3/4) are slips: the value of [-8x^2 + 6x - 1] is 0 on [1/4, 1/2] and -1 on [1/2, 3/4]. The final value and key (option 3) are correct.")

at(21)

q(68, "Continuity and Differentiability",
  p(r"Let \(f : R \to R\) be defined as",
    r"\(f(x) = \begin{cases} [e^x] & x \lt 0 \\ ae^x + [x - 1] & 0 \le x \lt 1 \\ b + [\sin(\pi x)], & 1 \le x \lt 2 \\ [e^{-x}] - c, & x \ge 2 \end{cases}\)",
    r"Where \(a, b, c \in R\) and \([t]\) denotes greatest integer less than or equal to \(t\). Then, which of the following statements is true?"),
  opts(r"There exists \(a, b, c \in R\) such that \(f\) is continuous on R",
       r"If \(f\) is discontinuous at exactly one point, then \(a + b + c = 1\)",
       r"If \(f\) is discontinuous at exactly one point, then \(a + b + c \ne 1\)",
       r"\(f\) is discontinuous at atleast two points, for any values of \(a, b\) and \(c\)"),
  ["C"],
  p(r"\(f(x) = \begin{cases} 0 & x \lt 0 \\ ae^x - 1 & 0 \le x \lt 1 \\ b & x = 1 \\ b - 1 & 1 \lt x \lt 2 \\ -c & x \ge 2 \end{cases}\)",
    r"To be continuous at \(x = 0\)",
    r"\(a - 1 = 0\)",
    r"to be continuous at \(x = 1\)",
    r"\(ae - 1 = b = b - 1 \Rightarrow\) not possible",
    r"to be continuous at \(x = 2\)",
    r"\(b - 1 = -c \Rightarrow b + c = 1\)",
    r"If \(a = 1\) and \(b + c = 1\) then \(f(x)\) is discontinuous at exactly one point"))

q(69, "Application of Integrals",
  p(r"The area of the region \(s = \{(x, y) : y^2 \le 8x,\ y \ge \sqrt{2}x,\ x \ge 1\}\) is"),
  opts(r"\(\dfrac{13\sqrt{2}}{6}\)", r"\(\dfrac{11\sqrt{2}}{6}\)", r"\(\dfrac{5\sqrt{2}}{6}\)", r"\(\dfrac{19\sqrt{2}}{6}\)"),
  ["B"],
  p(img(69, 21, (185, 955, 440, 1106), "the parabola y squared = 8x opening to the right and the line y = root 2 times x through the origin, meeting again at the point (4, 4 root 2); the vertical line x = 1 is drawn and the region between the parabola and the line to the right of x = 1 is shaded"),
    r"Required area",
    r"\(\displaystyle\int_1^4 \left(\sqrt{8x} - \sqrt{2}x\right)dx\)",
    r"\(= \left.\dfrac{2\sqrt{8}}{3}x^{3/2} - \dfrac{x^2}{\sqrt{2}}\right|_1^4\)",
    r"\(= \dfrac{16\sqrt{3}}{3} - \dfrac{16}{\sqrt{2}} - \dfrac{2\sqrt{8}}{3} + \dfrac{1}{\sqrt{2}}\)",
    r"\(= \dfrac{11\sqrt{2}}{6}\) sq. units"),
  note="The printed working has typos (16√3/3 where 32√2/3 is meant in the first term); the final value and key (option 2) are correct.")

at(22)

q(70, "Differential Equations",
  p(r"Let the solution curve \(y = y(x)\) of the differential equation",
    r"\(\left[\dfrac{x}{\sqrt{x^2 - y^2}} + e^{y/x}\right] x\,\dfrac{dy}{dx} = x + \left[\dfrac{x}{\sqrt{x^2 - y^2}} + e^{y/x}\right] y\)",
    r"pass through the points \((1, 0)\) and \((2\alpha, \alpha)\), \(\alpha > 0\). Then \(\alpha\) is equal to"),
  opts(r"\(\dfrac{1}{2}\exp\left(\dfrac{\pi}{6} + \sqrt{e} - 1\right)\)", r"\(\dfrac{1}{2}\exp\left(\dfrac{\pi}{3} + e - 1\right)\)",
       r"\(\exp\left(\dfrac{\pi}{6} + \sqrt{e} + 1\right)\)", r"\(2\exp\left(\dfrac{\pi}{3} + \sqrt{e} - 1\right)\)"),
  ["A"],
  p(r"\(\left(\dfrac{1}{\sqrt{1 - \frac{y^2}{x^2}}} + e^{y/x}\right)\dfrac{dy}{dx} = 1 + \left(\dfrac{1}{\sqrt{1 - \frac{y^2}{x^2}}} + e^{y/x}\right)\dfrac{y}{x}\)",
    r"Putting \(y = tx\)",
    r"\(\left(\dfrac{1}{\sqrt{1 - t^2}} + e^t\right)\left(t + x\dfrac{dt}{dx}\right) = 1 + \left(\dfrac{1}{\sqrt{1 - t^2}} + e^t\right)t\)",
    r"\(\Rightarrow x\left(\dfrac{1}{\sqrt{1 - t^2}} + e^t\right)\dfrac{dt}{dx} = 1\)",
    r"\(\Rightarrow \sin^{-1}t + e^t = \ln x + C\)",
    r"\(\Rightarrow \sin^{-1}\left(\dfrac{y}{x}\right) + e^{y/x} = \ln x + C\)",
    r"at \(x = 1, y = 0\)",
    r"So, \(0 + e^0 = 0 + C \Rightarrow C = 1\)",
    r"at \((2\alpha, \alpha)\)",
    r"\(\sin^{-1}\left(\dfrac{y}{x}\right) + e^{y/x} = \ln x + 1\)",
    r"\(\Rightarrow \dfrac{\pi}{6} + e^{1/2} - 1 = \ln(2\alpha)\)",
    r"\(\Rightarrow \alpha = \dfrac{1}{2}e^{\left(\frac{\pi}{6} + e^{1/2} - 1\right)}\)"))

q(71, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(x(1 - x^2)\dfrac{dy}{dx} + (3x^2y - y - 4x^3) = 0\), \(x > 1\), with \(y(2) = -2\). Then \(y(3)\) is equal to"),
  opts(r"\(-18\)", r"\(-12\)", r"\(-6\)", r"\(-3\)"),
  ["A"],
  p(r"\(\dfrac{dy}{dx} + \dfrac{y(3x^2 - 1)}{x(1 - x^2)} = \dfrac{4x^3}{x(1 - x^2)}\)",
    r"\(\mathrm{IF} = e^{\int \frac{3x^2 - 1}{x - x^3}dx} = e^{-\ln|x^3 - x|} = e^{-\ln(x^3 - x)} = \dfrac{1}{x^3 - x}\)",
    r"Solution of D.E. can be given by",
    r"\(y \cdot \dfrac{1}{x^3 - x} = \displaystyle\int \dfrac{4x^3}{x(1 - x^2)} \cdot \dfrac{1}{x(x^2 - x)}\,dx\)",
    r"\(\Rightarrow \dfrac{y}{x^3 - x} = \displaystyle\int \dfrac{-4x}{(x^2 - 1)^2}\,dx\)",
    r"\(\Rightarrow \dfrac{y}{x^3 - x} = \dfrac{2}{x^2 - 1} + c\)",
    r"at \(x = 2, y = -2\)",
    r"\(\dfrac{-2}{6} = \dfrac{2}{3} + c \Rightarrow c = -1\)",
    r"at \(x = 3 \Rightarrow \dfrac{y}{24} = \dfrac{2}{8} - 1 \Rightarrow y = -18\)"),
  note="The printed working has small slips in the integrand (x(x^2 - x) for x(x^2 - 1)); the result and key (option 1) are correct.")

at(23)

q(72, "Application of Derivatives",
  p(r"The number of real solutions of \(x^7 + 5x^3 + 3x + 1 = 0\) is equal to ______."),
  opts(r"0", r"1", r"3", r"5"),
  ["B"],
  p(img(72, 23, (185, 495, 365, 646), "graph of an increasing curve f(x) crossing the x-axis once and cutting the y-axis at the point (0, 1)"),
    r"\(f'(x) = 7x^6 + 15x^2 + 3 > 0\ \forall x \in R\)",
    r"\(f(x)\) is always increasing",
    r"So clearly it intersects x-axis at only one point"))

q(73, "Conic Sections",
  p(r"Let the eccentricity of the hyperbola H : \(\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1\) be \(\sqrt{\dfrac{5}{2}}\) and length of its latus rectum be \(6\sqrt{2}\). If \(y = 2x + c\) is a tangent to the hyperbola H, then the value of \(c^2\) is equal to"),
  opts(r"18", r"20", r"24", r"32"),
  ["B"],
  p(r"\(1 + \dfrac{b^2}{a^2} = \dfrac{5}{2} \Rightarrow \dfrac{b^2}{a^2} = \dfrac{3}{2}\)",
    r"\(\dfrac{2b^2}{a} = 6\sqrt{2} \Rightarrow 2 \cdot \dfrac{3}{2}a = 6\sqrt{2}\)",
    r"\(\Rightarrow a = 2\sqrt{2},\ b^2 = 12\)",
    r"\(c^2 = a^2m^2 - b^2 = 8 \cdot 4 - 12 = 20\)"))

q(74, "Conic Sections",
  p(r"If the tangents drawn at the points \(O(0, 0)\) and \(P(1 + \sqrt{5}, 2)\) on the circle \(x^2 + y^2 - 2x - 4y = 0\) intersect at the point \(Q\), then the area of the triangle \(OPQ\) is equal to"),
  opts(r"\(\dfrac{3 + \sqrt{5}}{2}\)", r"\(\dfrac{4 + 2\sqrt{5}}{2}\)", r"\(\dfrac{5 + 3\sqrt{5}}{2}\)", r"\(\dfrac{7 + 3\sqrt{5}}{2}\)"),
  ["C"],
  p(img(74, 23, (185, 1268, 525, 1400), "circle with centre R(1, 2) through the points O and P; tangents from the external point Q touch it at O and P; QR is drawn dashed, the angle between QR and each of RO and RP is marked theta, the tangent length QO is marked L and the radius RO is marked root 5; beside it is the relation root 5 over L equals tan theta"),
    r"\(\dfrac{\sqrt{5}}{L} = \tan\theta\)",
    r"\(\tan 2\theta = 2 \Rightarrow \dfrac{2\tan\theta}{1 - \tan^2\theta} = 2\)",
    r"\(\tan\theta = \dfrac{\sqrt{5} - 1}{2}\) (as \(\theta\) is acute)",
    r"Area \(= \dfrac{1}{2}L^2\sin 2\theta = \dfrac{1}{2} \cdot \dfrac{5}{\tan^2\theta} \cdot 2\sin\theta\cos\theta\)",
    r"\(= \dfrac{5\sin\theta\cos\theta}{\sin^2\theta} \cdot \cos^2\theta\)",
    r"\(= 5\cot\theta \cdot \cos^2\theta\)",
    r"\(= 5 \cdot \dfrac{2}{\sqrt{5} - 1} \cdot \dfrac{1}{1 + \left(\frac{\sqrt{5} - 1}{2}\right)^2}\)",
    r"\(= \dfrac{10}{\sqrt{5} - 1} \cdot \dfrac{4}{4 + 6 - 2\sqrt{5}}\)",
    r"\(= \dfrac{40}{2\sqrt{5}(\sqrt{5} - 1)^2} = \dfrac{4\sqrt{5}}{6 - 2\sqrt{5}}\)",
    r"\(= \dfrac{4\sqrt{5}(6 + 2\sqrt{5})}{16}\)",
    r"\(= \dfrac{24\sqrt{5} + 40}{16} = \dfrac{5 + 3\sqrt{5}}{2}\)"),
  key="Verified on review (printed key: option 3)",
  note="The printed working's last step gave 5(3 + √5)/2 instead of (5 + 3√5)/2; corrected. A direct check (tangent at O: x + 2y = 0, tangent at P: x = 1 + √5, so Q = (1 + √5, -(1 + √5)/2) and area = ½(1 + √5)(5 + √5)/2) also gives (5 + 3√5)/2, option C.")

at(24)

q(75, "Three Dimensional Geometry",
  p(r"If two distinct points \(Q, R\) lie on the line of intersection of the planes \(-x + 2y - z = 0\) and \(3x - 5y + 2z = 0\) and \(PQ = PR = \sqrt{18}\) where the point \(P\) is \((1, -2, 3)\), then the area of the triangle \(PQR\) is equal to"),
  opts(r"\(\dfrac{2}{3}\sqrt{38}\)", r"\(\dfrac{4}{3}\sqrt{38}\)", r"\(\dfrac{8}{3}\sqrt{38}\)", r"\(\sqrt{\dfrac{152}{3}}\)"),
  ["B"],
  p(img(75, 24, (185, 890, 335, 1010), "right triangle with the vertex P(1, -2, 3) at the top, the foot T(alpha, alpha, alpha) on the base, the other base vertex Q, and the hypotenuse PQ labelled root 18"),
    r"Line \(L\) is \(x = y = z\)",
    r"\(\overrightarrow{PQ} \cdot (\hat{i} + \hat{j} + \hat{k}) = 0\)",
    r"\(\Rightarrow (\alpha - 3) + \alpha + 2 + \alpha - 1 = 0\)",
    r"\(\Rightarrow \alpha = \dfrac{2}{3}\) so, \(T = \left(\dfrac{2}{3}, \dfrac{2}{3}, \dfrac{2}{3}\right)\)",
    r"\(PT = \sqrt{\dfrac{38}{3}}\)",
    r"\(\Rightarrow QT = \dfrac{4}{\sqrt{3}}\)",
    r"So, Area \(= \left(\dfrac{1}{2} \times \dfrac{4}{\sqrt{3}} \times \dfrac{\sqrt{38}}{\sqrt{3}}\right) \cdot 2\)",
    r"\(= \dfrac{4\sqrt{38}}{3}\) sq units"),
  note="The printed working writes PQ . (i + j + k) = 0 with the unknown foot T on the line (it should be PT); the result and key are correct.")

at(25)

q(76, "Three Dimensional Geometry",
  p(r"The acute angle between the planes \(P_1\) and \(P_2\), when \(P_1\) and \(P_2\) are the planes passing through the intersection of the planes \(5x + 8y + 13z - 29 = 0\) and \(8x - 7y + z - 20 = 0\) and the points \((2, 1, 3)\) and \((0, 1, 2)\), respectively, is"),
  opts(r"\(\dfrac{\pi}{3}\)", r"\(\dfrac{\pi}{4}\)", r"\(\dfrac{\pi}{6}\)", r"\(\dfrac{\pi}{12}\)"),
  ["A"],
  p(r"Family of Plane's equation can be given by",
    r"\((5 + 8\lambda)x + (8 - 7\lambda)y + (13 + \lambda)z - (29 + 20\lambda) = 0\)",
    r"\(P_1\) passes through \((2, 1, 3)\)",
    r"\(\Rightarrow (10 + 16\lambda) + (8 - 7\lambda) + (39 + 3\lambda) - (29 + 20\lambda) = 0\)",
    r"\(\Rightarrow -8\lambda + 28 = 0 \Rightarrow \lambda = \dfrac{7}{2}\)",
    r"d.r.'s of normal to \(P_1\)",
    r"\(\left\langle 33, \dfrac{-33}{2}, \dfrac{33}{2}\right\rangle\) or \(\left\langle 1, -\dfrac{1}{2}, \dfrac{1}{2}\right\rangle\)",
    r"\(P_2\) passes through \((0, 1, 2)\)",
    r"\(\Rightarrow 8 - 7\lambda + 26 + 2\lambda - (29 + 20\lambda) = 0\)",
    r"\(\Rightarrow 5 - 25\lambda = 0\)",
    r"\(\Rightarrow \lambda = \dfrac{1}{5}\)",
    r"d.r.'s of normal to \(P_2\)",
    r"\(\left\langle \dfrac{33}{5}, \dfrac{33}{5}, \dfrac{66}{5}\right\rangle\) or \(\langle 1, 1, 2\rangle\)",
    r"Angle between normals \(= \dfrac{\left(\hat{i} - \dfrac{1}{2}\hat{j} + \dfrac{1}{2}\hat{k}\right) \cdot \left(\hat{i} + \hat{j} + 2\hat{k}\right)}{\dfrac{\sqrt{3}}{2}\sqrt{6}}\)",
    r"\(\cos\theta = \dfrac{1 - \frac{1}{2} + 1}{3} = \dfrac{1}{2}\)",
    r"\(\theta = \dfrac{\pi}{3}\)"))

q(77, "Three Dimensional Geometry",
  p(r"Let the plane P : \(\vec{r} \cdot \vec{a} = d\) contain the line of intersection of two planes \(\vec{r} \cdot (\hat{i} + 3\hat{j} - \hat{k}) = 6\) and \(\vec{r} \cdot (-6\hat{i} + 5\hat{j} - \hat{k}) = 7\). If the plane \(P\) passes through the point \(\left(2, 3, \dfrac{1}{2}\right)\), then the value of \(\dfrac{|13\vec{a}|^2}{d^2}\) is equal to"),
  opts(r"90", r"93", r"95", r"97"),
  ["B"],
  p(r"\(P_1 : x + 3y - z = 6\)",
    r"\(P_2 : -6x + 5y - z = 7\)",
    r"Family of planes passing through line of intersection of \(P_1\) and \(P_2\) is given by",
    r"\(x(1 - 6\lambda) + y(3 + 5\lambda) + z(-1 - \lambda) - (6 + 7\lambda) = 0\)",
    r"It passes through \(\left(2, 3, \dfrac{1}{2}\right)\)",
    r"So, \(2(1 - 6\lambda) + 3(3 + 5\lambda) + \dfrac{1}{2}(-1 - \lambda) - (6 + 7\lambda) = 0\)",
    r"\(\Rightarrow 2 - 12\lambda + 9 + 15\lambda - \dfrac{1}{2} - \dfrac{\lambda}{2} - 6 - 7\lambda = 0\)",
    r"\(\Rightarrow \dfrac{9}{2} - \dfrac{9\lambda}{2} = 0 \Rightarrow \lambda = 1\)",
    r"Required plane is",
    r"\(-5x + 8y - 2z - 13 = 0\)",
    r"Or \(\vec{r} \cdot (-5\hat{i} + 8\hat{j} - 2\hat{k}) = 13\)",
    r"\(\dfrac{|13\vec{a}|^2}{|d|^2} = \dfrac{13^2}{(13)^2} \cdot |\vec{a}|^2 = 93\)"))

at(26)

q(78, "Probability",
  p(r"The probability, that in a randomly selected 3-digit number at least two digits are odd, is"),
  opts(r"\(\dfrac{19}{36}\)", r"\(\dfrac{15}{36}\)", r"\(\dfrac{13}{36}\)", r"\(\dfrac{23}{36}\)"),
  ["A"],
  p(r"Required cases = Total \(-\) all digits even \(-\) exactly one digit even",
    r"Total = 900 ways",
    r"All even \(\Rightarrow\) \(4 \times 5 \times 5\) = 100 ways",
    r"One digit odd \(\Rightarrow\) (odd) \(\times\) 5 \(\times\) 5 \(= 5 \times 5 \times 5\) = 125 ways",
    r"\(4 \times\) (odd) \(\times 5 = 4 \times 5 \times 5\) = 100 ways",
    r"\(4 \times 5 \times\) (odd) \(= 4 \times 5 \times 5\) = 100 ways",
    r"Required probability \(= \dfrac{900 - 425}{900} = \dfrac{19}{36}\)"))

q(79, "Trigonometric Functions",
  p(r"Let \(AB\) and \(PQ\) be two vertical poles, 160 m apart from each other. Let \(C\) be the middle point of \(B\) and \(Q\), which are feet of these two poles. Let \(\dfrac{\pi}{8}\) and \(\theta\) be the angles of elevation from \(C\) to \(P\) and \(A\), respectively. If the height of pole \(PQ\) is twice the height of pole \(AB\), then \(\tan^2\theta\) is equal to"),
  opts(r"\(\dfrac{3 - 2\sqrt{2}}{2}\)", r"\(\dfrac{3 + \sqrt{2}}{2}\)", r"\(\dfrac{3 - 2\sqrt{2}}{4}\)", r"\(\dfrac{3 - \sqrt{2}}{4}\)"),
  ["C"],
  p(img(79, 26, (178, 998, 485, 1135), "two vertical poles AB of height l on the left and PQ of height 2l on the right standing on a horizontal line BQ; C is the midpoint of BQ with BC = CQ = 80; the angle of elevation of A from C is theta and of P from C is pi/8"),
    r"\(\dfrac{\ell}{80} = \tan\theta\) .....(i)",
    r"\(\dfrac{2\ell}{80} = \tan\dfrac{\pi}{8}\) ......(ii)",
    r"From (i) and (ii)",
    r"\(\dfrac{1}{2} = \dfrac{\tan\theta}{\tan\frac{\pi}{8}} \Rightarrow \tan^2\theta = \dfrac{1}{4}\tan^2\dfrac{\pi}{8}\)",
    r"\(\Rightarrow \tan^2\theta = \dfrac{\sqrt{2} - 1}{4(\sqrt{2} + 1)} = \dfrac{3 - 2\sqrt{2}}{4}\)"))

at(27)

q(80, "Sets",
  p(r"Let \(p, q, r\) be three logical statements. Consider the compound statements",
    r"\(S_1 : ((\sim p) \vee q) \vee ((\sim p) \vee r)\) and",
    r"\(S_2 : p \to (q \vee r)\)",
    r"Then, which of the following is <b>NOT</b> true?"),
  opts(r"If \(S_2\) is True, then \(S_1\) is True", r"If \(S_2\) is False, then \(S_1\) is False",
       r"If \(S_2\) is False, then \(S_1\) is True", r"If \(S_1\) is False, then \(S_2\) is False"),
  ["C"],
  p(r"\(S1 : (\sim p \vee q) \vee (\sim p \vee r)\)",
    r"\(\cong (\sim p \vee q \vee r)\)",
    r"\(S2 : \sim p \vee (q \vee r)\)",
    r"Both are same",
    r"So, option (3) is incorrect."))

q(81, "Relations and Functions",
  p(r"Let \(R_1\) and \(R_2\) be relations on the set \(\{1, 2, \ldots, 50\}\) such that \(R_1 = \{(p, p^n) : p\) is a prime and \(n \ge 0\) is an integer\(\}\) and \(R_2 = \{(p, p^n) : p\) is a prime and \(n = 0\) or \(1\}\). Then, the number of elements in \(R_1 - R_2\) is ______."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(R_1 - R_2 = \{(2, 2^2), (2, 2^3), (2, 2^4), (2, 2^5), (3, 3^2), (3, 3^3), (5, 5^2), (7, 7^2)\}\)",
    r"So number of elements = 8"))

q(82, "Complex Numbers and Quadratic Equations",
  p(r"The number of real solutions of the equation \(e^{4x} + 4e^{3x} - 58e^{2x} + 4e^x + 1 = 0\) is ______"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Dividing by \(e^{2x}\)",
    r"\(e^{2x} + 4e^x - 58 + 4e^{-x} + e^{-2x} = 0\)",
    r"\(\Rightarrow (e^x + e^{-x})^2 + 4(e^x + e^{-x}) - 60 = 0\)",
    r"Let \(e^x + e^{-x} = t \in [2, \infty)\)",
    r"\(\Rightarrow t^2 + 4t - 60 = 0\)",
    r"\(\Rightarrow t = 6\) is only possible solution",
    r"\(e^x + e^{-x} = 6 \Rightarrow e^{2x} - 6e^x + 1 = 0\)",
    r"Let \(e^x = p\)",
    r"\(p^2 - 6p + 1 = 0\)",
    r"\(\Rightarrow p = \dfrac{3 + \sqrt{5}}{2}\) OR \(\dfrac{3 - \sqrt{5}}{2}\)",
    r"So \(x = \ln\left(\dfrac{3 + \sqrt{5}}{2}\right)\) OR \(\ln\left(\dfrac{3 - \sqrt{5}}{2}\right)\)"))

q(83, "Statistics",
  p(r"The mean and standard deviation of 15 observations are found to be 8 and 3 respectively. On rechecking it was found that, in the observations, 20 was misread as 5. Then, the correct variance is equal to ______."),
  [],
  {"value": 17, "tolerance": 0},
  p(r"\(\dfrac{\sum x_i^2}{15} - 8^2 = 9 \Rightarrow \sum x_i^2 = 15 \times 73 = 1095\)",
    r"Let \(\bar{x}_c\) be corrected mean \(\bar{x}_c = 9\)",
    r"\(\sum x_c^2 = 1095 - 25 + 400 = 1470\)",
    r"Correct variance \(= \dfrac{1470}{15} - (9)^2 = 98 - 81 = 17\)"))

at(28)

q(84, "Vector Algebra",
  p(r"If \(\vec{a} = 2\hat{i} + \hat{j} + 3\hat{k}\), \(\vec{b} = 3\hat{i} + 3\hat{j} + \hat{k}\) and \(\vec{c} = c_1\hat{i} + c_2\hat{j} + c_3\hat{k}\) are coplanar vectors and \(\vec{a} \cdot \vec{c} = 5\), \(\vec{b} \perp \vec{c}\) then \(122(c_1 + c_2 + c_3)\) is equal to -----"),
  [],
  {"value": 150, "tolerance": 0},
  p(r"\(2C_1 + C_2 + 3C_3 = 5\) \(\ldots\)(i)",
    r"\(3C_1 + 3C_2 + C_3 = 0\) \(\ldots\)(ii)",
    r"\([\vec{a}\,\vec{b}\,\vec{c}] = \begin{vmatrix} 2 & 1 & 3 \\ 3 & 3 & 1 \\ c_1 & c_2 & c_3 \end{vmatrix}\)",
    r"\(= 2(3C_3 - C_2) - 1(3C_3 - C_1) + 3(3C_2 - 3C_1)\)",
    r"\(= 3C_3 + 7C_2 - 8C_1\)",
    r"\(\Rightarrow 8C_1 - 7C_2 - 3C_3 = 0\) \(\ldots\)(iii)",
    r"\(C_1 = \dfrac{10}{122},\ C_2 = \dfrac{-85}{122},\ C_3 = \dfrac{225}{122}\)",
    r"So \(122(C_1 + C_2 + C_3) = 150\)"))

q(85, "Straight Lines",
  p(r"A ray of light passing through the point \(P(2, 3)\) reflects on the \(x\)-axis at point \(A\) and the reflected ray passes through the point \(Q(5, 4)\). Let \(R\) be the point that divides the line segment \(AQ\) internally into the ratio 2 : 1. Let the co-ordinates of the foot of the perpendicular \(M\) from \(R\) on the bisector of the angle \(PAQ\) be \((\alpha, \beta)\). Then, the value of \(7\alpha + 3\beta\) is equal to ______."),
  [],
  {"value": 31, "tolerance": 0},
  p(img(85, 28, (185, 815, 410, 906), "a ray from P(2, 3) going down to the x-axis at the point A(alpha, 0) and reflecting up through Q(5, 4)"),
    r"\(\dfrac{4}{5 - \alpha} = \dfrac{3}{\alpha - 2} \Rightarrow 4\alpha - 8 = 15 - 3\alpha\)",
    r"\(\alpha = \dfrac{23}{7}\)",
    r"\(A = \left(\dfrac{23}{7}, 0\right)\) \(Q = (5, 4)\)",
    r"\(R = \left(\dfrac{10 + \frac{23}{7}}{3}, \dfrac{8}{3}\right)\)",
    r"\(= \left(\dfrac{31}{7}, \dfrac{8}{3}\right)\)",
    r"Bisector of angle \(PAQ\) is \(X = \dfrac{23}{7}\)",
    r"\(\Rightarrow M = \left(\dfrac{23}{7}, \dfrac{8}{3}\right)\)",
    r"So, \(7\alpha + 3\beta = 31\)"))

at(29)

q(86, "Application of Derivatives",
  p(r"Let \(l\) be a line which is normal to the curve \(y = 2x^2 + x + 2\) at a point \(P\) on the curve. If the point \(Q(6, 4)\) lies on the line \(l\) and \(O\) is origin, then the area of the triangle \(OPQ\) is equal to ______."),
  [],
  {"value": 13, "tolerance": 0},
  p(img(86, 29, (185, 210, 365, 378), "an upward-opening parabola with a normal line drawn at the point (x1, y1) on the curve, the normal passing down-left through the point Q(6, 4)"),
    r"\(\dfrac{y_1 - 4}{x_1 - 6} = -\dfrac{1}{4x_1 + 1}\)",
    r"\(\Rightarrow \dfrac{2x_1^2 + x_1 - 2}{x_1 - 6} = -\dfrac{1}{4x_1 + 1}\)",
    r"\(\Rightarrow 6 - x_1 = 8x_1^3 + 6x_1^2 - 7x_1 - 2\)",
    r"\(\Rightarrow 8x_1^3 + 6x_1^2 - 6x_1 - 8 = 0\)",
    r"So \(x_1 = 1 \Rightarrow y_1 = 5\)",
    r"Area \(= \left|\dfrac{1}{2}\begin{vmatrix} 0 & 0 & 1 \\ 6 & 4 & 1 \\ 1 & 5 & 1 \end{vmatrix}\right| = 13\)"))

q(87, "Sequences and Series",
  p(r"Let \(A = \{1, a_1, a_2 \ldots a_{18}, 77\}\) be a set of integers with \(1 \lt a_1 \lt a_2 \lt \ldots \lt a_{18} \lt 77\). Let the set \(A + A = \{x + y : x, y \in A\}\) contain exactly 39 elements. Then, the value of \(a_1 + a_2 + \ldots + a_{18}\) is equal to ______."),
  [],
  {"value": 702, "tolerance": 0},
  p(r"If we write the elements of \(A + A\), we can certainly find 39 distinct elements as",
    r"\(1 + 1,\ 1 + a_1,\ 1 + a_2, \ldots, 1 + a_{18},\ 1 + 77,\ a_1 + 77,\ a_2 + 77, \ldots, a_{18} + 77,\ 77 + 77.\)",
    r"It means all other sums are already present in these 39 values, which is only possible in case when all numbers are in A.P. Let the common difference be 'd'.",
    r"\(77 = 1 + 19d \Rightarrow d = 4\)",
    r"So \(\displaystyle\sum_{i=1}^{18} a_i = \dfrac{18}{2}[2a_1 + 17d] = 9[10 + 68] = 702\)"))

q(88, "Binomial Theorem",
  p(r"The number of positive integers \(k\) such that the constant term in the binomial expansion of \(\left(2x^3 + \dfrac{3}{x^k}\right)^{12}\), \(x \ne 0\) is \(2^8 \cdot \ell\), where \(\ell\) is an odd integer, is ------"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(T_{r+1} = {}^{12}C_r\,(2x^3)^{12 - r}\left(\dfrac{3}{x^k}\right)^r\)",
    r"\(= {}^{12}C_r\,2^{12 - r}\,3^r\,x^{36 - 3r - kr}\)",
    r"For constant term \(36 - 3r - kr = 0\)",
    r"\(r = \dfrac{36}{3 + k}\)",
    r"So, \(k\) can be 1, 3, 6, 9, 15, 33",
    r"In order to get 8, check by putting values of \(k\) and corresponding in general term. By checking, it is possible only where \(k = 3\) or 6"))

at(30)

q(89, "Complex Numbers and Quadratic Equations",
  p(r"The number of elements in the set \(\{z = a + ib \in C : a, b \in Z\) and \(1 \lt |z - 3 + 2i| \lt 4\}\) is ______."),
  [],
  {"value": 40, "tolerance": 0},
  p(img(89, 30, (185, 210, 395, 385), "two concentric circles centred at (3, -2), the inner of radius 1 and the outer of radius 4, drawn with the x and y axes; the outer circle passes to the left of the y-axis"),
    r"at line \(y = -2\), we have \((5, -2)\ (6, -2)\ (1, -2)\ (0, -2) \Rightarrow 4\) points",
    r"at line \(y = -1\), we have \((4, -1)\ (5, -1)\ (6, -1)\ (2, -1)\ (1, -1)\ (0, -1) \Rightarrow 6\) points",
    r"at line \(y = 0\), we have \((0, 0)\ (1, 0)\ (2, 0)\ (3, 0)\ (4, 0)\ (5, 0)\ (6, 0) \Rightarrow 7\) points",
    r"at line \(y = 1\), we have \((1, 1),\ (2, 1),\ (3, 1),\ (4, 1),\ (5, 1)\) i.e. 5 points",
    r"Symmetrically",
    r"at line \(y = -5\), we have 5 points",
    r"at line \(y = -4\), we have 7 points",
    r"at line \(y = -3\), we have 6 points",
    r"So Total integral points \(= 2(5 + 7 + 6) + 4 = 40\)"))

q(90, "Conic Sections",
  p(r"Let the lines \(y + 2x = \sqrt{11} + 7\sqrt{7}\) and \(2y + x = 2\sqrt{11} + 6\sqrt{7}\) be normal to circle \(C : (x - h)^2 + (y - k)^2 = r^2\). If the line \(\sqrt{11}y - 3x = \dfrac{5\sqrt{77}}{3} + 11\) is tangent to the circle \(C\), then the value of \((5h - 8k)^2 + 5r^2\) is equal to ______."),
  [],
  {"value": 816, "tolerance": 0},
  p(r"\(L_1 : y + 2x = \sqrt{11} + 7\sqrt{7}\)",
    r"\(L_2 : 2y + x = 2\sqrt{11} + 6\sqrt{7}\)",
    r"Point of intersection of these two lines is centre of circle i.e. \(\left(\dfrac{8}{3}\sqrt{7}, \sqrt{11} + \dfrac{5}{3}\sqrt{7}\right)\)",
    r"\(\perp^r\) from centre to line \(3x - \sqrt{11}y + \left(\dfrac{5\sqrt{77}}{3} + 11\right) = 0\) is radius of circle",
    r"\(\Rightarrow r = \dfrac{\left|8\sqrt{7} - 11 - \frac{5}{3}\sqrt{77} + \frac{5\sqrt{77}}{3} + 11\right|}{\sqrt{20}} = 4\sqrt{\dfrac{7}{5}}\) units",
    r"So \((5h - 8k)^2 + 5r^2 = \left(\dfrac{40}{3}\sqrt{7} - 8\sqrt{11} - \dfrac{40}{3}\sqrt{7}\right)^2 + 5 \cdot 16 \cdot \dfrac{7}{5}\)",
    r"\(= 64 \times 11 + 112 = 816\)"),
  note="In the printed working the term 5√77/3 in the numerator of r is printed as √77/3, and the factor 4 in r = 4√(7/5) is printed like a root index; both are typesetting slips, the result (r^2 = 112/5) and key are correct.")

paper.save()
