"""25 Jan 2023 Shift 1, Maths (Q61-Q90), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-25-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(61, "Statistics",
  p(r"The Mean & Variance of the marks obtained by the student in a test are 10 and 4 respectively. Later, the marks of one of the students is increased from 8 to 12. If the new mean of the marks is 10.2, then their new variance is equal to :"),
  opts("3.92", "3.96", "4.04", "4.08"),
  ["B"],
  p(r"Let variates \(x_1, x_2, x_3, \ldots, x_{n-1}, 8\)",
    r"Now, \(\frac{x_1 + x_2 + x_3 + \ldots + x_{n-1} + 8}{n} = 10 \Rightarrow \sum_{i=1}^{n-1} x_i = 10n - 8\)",
    r"and \(\frac{\sum_{i=1}^{n-1} x_i^2 + (8)^2}{n} - (\bar{x})^2 = 4\)",
    r"\(\frac{\sum x_i^2 + 64}{n} - 100 = 4 \Rightarrow \sum_{i=1}^{n-1} x_i^2 = 104n - 64\)",
    r"Now, new mean \(= \frac{\sum_{i=1}^{n-1} x_i + 12}{n} = 10.2 \Rightarrow 10n - 8 + 12 = 10.2n\)",
    r"\(\Rightarrow n = 20\)",
    r"New variance \(= \frac{\sum_{i=1}^{n-1} x_i^2 + (12)^2}{n} - (10.2)^2\)",
    r"\(= \frac{104n - 64 + 144}{n} - (10.2)^2 = 3.96\)"))

q(62, "Binomial Theorem",
  p(r"If \(a_r\) is coefficient of \(x^{10-r}\) in the Binomial expansion of \((1 + x)^{10}\), then \(\sum_{r=1}^{10} r^3 \left(\frac{a_r}{a_{r-1}}\right)^2\) is equal to"),
  opts("3025", "1210", "5445", "4895"),
  ["B"],
  p(r"Coeff. of \(x^{10-r}\) in \((1 + x)^{10}\)",
    r"\(a_r = {}^{10}C_r\)",
    r"\(\frac{a_r}{a_{r-1}} = \frac{{}^{10}C_r}{{}^{10}C_{r-1}} = \frac{10 - r + 1}{r} = \frac{11 - r}{r}\)",
    r"\(\sum_{r=1}^{10} r^3 \left(\frac{11 - r}{r}\right)^2 = \sum_{r=1}^{10} r(11 - r)^2\)",
    r"\(= \sum_{r=1}^{10} (r^3 - 22r^2 + 121r)\)",
    r"\(= \sum_{r=1}^{10} r^3 - 22\sum_{r=1}^{10} r^2 + 121\sum_{r=1}^{10} r = \left(\frac{10(10 + 1)}{2}\right)^2 - 22 \times \frac{10(10 + 1)(20 + 1)}{6} + 121 \times \frac{10 \cdot 11}{2}\)",
    r"\(= 55^2 - 11 \times 11 \times 70 + 5 \times 11^3 = 11^2[25 - 70 + 55] = 11^2 \times 10 = 1210\)"))

at(3)

q(63, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution curve of the differential equation \(\frac{dy}{dx} = \frac{y}{x}\left(1 + xy^2(1 + \log_e x)\right)\), \(x \gt 0\), \(y(1) = 3\). Then \(\frac{y^2(x)}{9}\) is equal to :"),
  opts(r"\(\frac{x^2}{5 - 2x^3\left(2 + \log_e x^3\right)}\)", r"\(\frac{x^2}{3x^3\left(1 + \log_e x^2\right) - 2}\)", r"\(\frac{x^2}{7 - 3x^3\left(2 + \log_e x^2\right)}\)", r"\(\frac{x^2}{2x^3\left(2 + \log_e x^3\right) - 3}\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} = \frac{y}{x} + y^3(1 + \ln x)\)",
    r"\(y^{-3}\frac{dy}{dx} - \frac{1}{x}y^{-2} = 1 + \ln x\)",
    r"Put \(y^{-2} = t \Rightarrow -2y^{-3}\,dy = dt\)",
    r"\(\Rightarrow -\frac{1}{2}\frac{dt}{dx} - \frac{t}{x} = (1 + \ln x)\)",
    r"\(\Rightarrow \frac{dt}{dx} + \frac{2}{x}t = -2(1 + \ln x)\) ...(i)",
    r"I.F. \(= e^{\int \frac{2}{x}dx} = e^{2\ln x} = x^2\)",
    r"Hence solution of linear differential equation is given by",
    r"\(tx^2 = \int -2(1 + \ln x) \cdot x^2\,dx + c\)",
    r"\(\frac{x^2}{y^2} = -2\left\lbrace(1 + \ln x)\frac{x^3}{3} - \int\frac{1}{x} \cdot \frac{x^3}{3}dx\right\rbrace + C\)",
    r"\(\frac{x^2}{y^2} = -\frac{2}{3}x^3(1 + \ln x) + \frac{2}{9}x^3 + C\)",
    r"As, \(y(1) = 3 \Rightarrow C = \frac{5}{9} \Rightarrow \frac{x^2}{y^2} = -\frac{2}{3}x^3(1 + \ln x) + \frac{2}{9}x^3 + \frac{5}{9}\)",
    r"So, \(\frac{y^2(x)}{9} = \frac{x^2}{5 - 2x^3\left(2 + \log_e x^3\right)}\)"))

at(4)

q(64, "Integrals",
  p(r"Let \(f(x) = \int \frac{2x}{(x^2 + 1)(x^2 + 3)}dx\). If \(f(3) = \frac{1}{2}(\log_e 5 - \log_e 6)\), then \(f(4)\) is equal to"),
  opts(r"\(\log_e 17 - \log_e 18\)", r"\(\log_e 19 - \log_e 20\)", r"\(\frac{1}{2}(\log_e 19 - \log_e 17)\)", r"\(\frac{1}{2}(\log_e 17 - \log_e 19)\)"),
  ["D"],
  p(r"\(f(x) = \int \frac{2x\,dx}{(x^2 + 1)(x^2 + 3)}\)",
    r"Let \(x^2 = t\), \(2x\,dx = dt\)",
    r"\(= \int \frac{dt}{(t + 1)(t + 3)} = \frac{1}{2}\int\left(\frac{1}{t + 1} - \frac{1}{t + 3}\right)dt\)",
    r"\(f(x) = \frac{1}{2}\ln\left|\frac{t + 1}{t + 3}\right| + c\)",
    r"\(f(x) = \frac{1}{2}\ln\left(\frac{x^2 + 1}{x^2 + 3}\right) + c\)",
    r"\(\because f(3) = \frac{1}{2}\ln\left(\frac{5}{6}\right)\) \(\therefore c = 0\)",
    r"Hence \(f(x) = \frac{1}{2}\ln\left(\frac{x^2 + 1}{x^2 + 3}\right)\)",
    r"\(\Rightarrow f(4) = \frac{1}{2}(\log_e 17 - \log_e 19)\)"))

q(65, "Integrals",
  p(r"The minimum value of the function \(f(x) = \int_0^2 e^{|x - t|}\,dt\) is :"),
  opts("2", r"\(2(e - 1)\)", r"\(2e - 1\)", r"\(e(e - 1)\)"),
  ["B"],
  p(r"C-1 : When \(x \lt 0\)",
    r"\(F(x) = \int_0^2 e^{t - x}dt = e^{-x}\left(e^t\right)_0^2\)",
    r"\(F(x) = e^{-x}(e^2 - 1)\)",
    r"C-2 : when \(0 \lt x \lt 2\)",
    r"\(F(x) = \int_0^x e^{(x - t)}dt + \int_x^2 e^{(t - x)}dt\)",
    r"\(F(x) = e^x\left(-e^{-t}\right)_0^x + e^{-x}\left(e^t\right)_x^2\)",
    r"\(= -e^x\left(e^{-x} - 1\right) + e^{-x}\left(e^2 - e^x\right)\)",
    r"\(= -1 + e^x + e^{-x}e^2 - 1\)",
    r"\(= e^x + e^{-x}e^2 - 2\)",
    r"C-3 : \(x \ge 2\)",
    r"\(F(x) = \int_0^2 e^{(x - t)}dt = e^x\left(-e^{-t}\right)_0^2\)",
    r"\(= -e^x\left(e^{-2} - 1\right) = \left(1 - e^{-2}\right)e^x\)",
    r"Hence \(F(x) = \begin{cases} e^{-x}(e^2 - 1) & x \lt 0 \\ e^x + e^{-x}e^2 - 2 & 0 \le x \lt 2 \\ \left(1 - e^{-2}\right)e^x & x \ge 2 \end{cases}\)",
    r"\(F(x)\) is decreasing function for \(x \lt 0\) & increasing function for \(x \ge 2\)",
    r"Now for \(0 \le x \lt 2\), \(F(x)\) is minimum at \(x = 1\), by using A.M \(\ge\) G.M.",
    r"\(\therefore\) Minimum value of \(F(x)\) is \(F(1) = 2(e - 1)\)"))

at(6)

q(66, "Application of Derivatives",
  p(r"Let \(f : (0, 1) \rightarrow \mathbb{R}\) be a function defined by \(f(x) = \frac{1}{1 - e^{-x}}\), and \(g(x) = f(-x) - f(x)\). Consider two statements",
    r"(I) g is an increasing function in (0, 1)",
    r"(II) g is one-one in (0, 1)",
    r"Then,"),
  opts("Only (I) and (II) are true", "Both (I) and (II) are true", "Neither (I) nor (II) is true", "Only (II) is true."),
  ["B"],
  p(r"\(g(x) = f(-x) - f(x) = \frac{1}{1 - e^x} - \frac{1}{1 - e^{-x}}\)",
    r"\(\Rightarrow g(x) = \frac{1 + e^x}{1 - e^x}\)",
    r"\(g'(x) = \frac{(1 - e^x)(e^x) - (1 + e^x)(-e^x)}{(1 - e^x)^2}\)",
    r"\(g'(x) = \frac{2e^x}{(1 - e^x)^2} \gt 0\)",
    r"\(g(x)\) is increasing as well as one-one."))

q(67, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_1 = 2 + 3i\) and \(z_2 = 3 + 4i\). The set \(S = \left\lbrace z \in C : |z - z_1|^2 - |z - z_2|^2 = |z_1 - z_2|^2\right\rbrace\) represents a"),
  opts(r"straight line with the sum of its intercepts on the coordinate axes equals \(-18\)", "hyperbola with eccentricity 2", "hyperbola with the length of the transverse axis 7", "straight line with the sum of its intercepts on the coordinate axes equal to 14"),
  ["D"],
  p(r"Let moving point be \(P(z)\)",
    r"and \(z_1 = 2 + 3i = A(z_1)\) and \(z_2 = 3 + 4i = B(z_2)\)",
    r"Now \(|z - z_1|^2 - |z - z_2|^2 = |z_1 - z_2|^2\)",
    r"\(= PA^2 - PB^2 = AB^2\)",
    r"\(\Rightarrow AB^2 + PB^2 = PA^2\)",
    r"So the angle at B is \(90^\circ\): the locus of P is a straight line passing through B(3, 4) and \(\perp\) to AB, i.e. \(x + y = 7\)",
    r"sum of its intercepts on the coordinate axes equals 14"))

at(7)

q(68, "Conic Sections",
  p(r"The distance of the point \((6, -2\sqrt{2})\) from the common tangent \(y = mx + c\), \(m \gt 0\), of the curve \(x = 2y^2\) and \(x = 1 + y^2\) is:"),
  opts(r"\(5\sqrt{3}\)", r"\(\frac{14}{3}\)", r"\(\frac{1}{3}\)", "5"),
  ["D"],
  p(r"Equation of Tangent to the curve \(y^2 = \frac{1}{2}x\) is of the form \(y = mx + \frac{1}{8m}\)",
    r"It's also tangent of \(x = 1 + y^2\)",
    r"So \(x = 1 + \left(\frac{8m^2x + 1}{8m}\right)^2\)",
    r"\(64m^4x^2 - 48m^2x + 1 + 64m^2 = 0\)",
    r"\(D = 0 \Rightarrow m = \frac{1}{2\sqrt{2}}\) \((m \gt 0)\)",
    r"Now Common tangent is \(x - 2\sqrt{2}y + 1 = 0\)",
    r"Distance from \((6, -2\sqrt{2})\) is",
    r"\(= \left|\frac{6 + 8 + 1}{3}\right| = 5\) units"))

q(69, "Determinants",
  p(r"Let \(x, y, z \gt 1\) and \(A = \begin{bmatrix} 1 & \log_x y & \log_x z \\ \log_y x & 2 & \log_y z \\ \log_z x & \log_z y & 3 \end{bmatrix}\). The \(|\text{adj}(\text{adj}\,A^2)|\) is equal to"),
  opts(r"\(4^8\)", r"\(2^8\)", r"\(2^4\)", r"\(6^4\)"),
  ["B"],
  p(r"Let \(\log x = t_1\), \(\log y = t_2\), \(\log z = t_3\)",
    r"\(\Rightarrow |A| = \begin{vmatrix} 1 & \frac{t_2}{t_1} & \frac{t_3}{t_1} \\ \frac{t_1}{t_2} & 2 & \frac{t_3}{t_2} \\ \frac{t_1}{t_3} & \frac{t_2}{t_3} & 3 \end{vmatrix} = 2\)",
    r"Now, \(|\text{Adj}(\text{Adj}(A^2))| = |\text{Adj}\,A^2|^2 = (|A^2|^2)^2 = |A|^8\)",
    r"\(= 2^8\)"))

at(8)

q(70, "Continuity and Differentiability",
  p(r"Let \(y(x) = (1 + x)(1 + x^2)(1 + x^4)(1 + x^8)(1 + x^{16})\). Then \(y' - y''\) at \(x = -1\) is equal to :"),
  opts("976", "944", "496", "464"),
  ["C"],
  p(r"\(y = (1 + x)(1 + x^2)(1 + x^4)(1 + x^8)(1 + x^{16})\)",
    r"\(\Rightarrow y = \frac{(1 - x)(1 + x)(1 + x^2)(1 + x^4)(1 + x^8)(1 + x^{16})}{(1 - x)}\)",
    r"\(\Rightarrow y = \frac{1 - x^{32}}{(1 - x)}\)",
    r"\(\Rightarrow (1 - x)y = 1 - x^{32}\)",
    r"\(\Rightarrow (1 - x)y' - y = -32x^{31}\)",
    r"\(\Rightarrow (1 - x)y'' - 2y' = -32 \cdot 31x^{30}\)",
    r"Put \(x = -1\)",
    r"\(\Rightarrow y' - y'' = 496\)"))

q(71, "Probability",
  p(r"Let M be the maximum value of the product of two positive integers when their sum is 66. Let the sample space \(S = \left\lbrace x \in Z : x(66 - x) \ge \frac{5}{9}M\right\rbrace\) and the event \(A = \lbrace x \in S : x \text{ is a multiple of } 3\rbrace\). The \(P(A)\) is equal to"),
  opts(r"\(\frac{15}{44}\)", r"\(\frac{1}{3}\)", r"\(\frac{7}{22}\)", r"\(\frac{1}{5}\)"),
  ["B"],
  p(r"\(x + y = 66\), \(x, y \in N\)",
    r"Now Maximum Value of \(xy\) is \(M = (33)^2\) by using A.M \(\ge\) G.M.",
    r"\(\frac{x + y}{2} \ge (xy)^{\frac{1}{2}} \Rightarrow xy \le (33)^2\)",
    r"Now \(S = \left\lbrace x \in z, x(66 - x) \ge \frac{5}{9}M\right\rbrace\)",
    r"\(\Rightarrow S = \lbrace x \in z, \; x(66 - x) \ge 55 \times 11\rbrace\)",
    r"\(S = \lbrace 11, 12, 13, \ldots, 55\rbrace\)",
    r"\(A = \lbrace x \in S, x \text{ is multiple of } 3\rbrace\)",
    r"\(A = \lbrace 12, 15, 18, \ldots, 54\rbrace\)",
    r"\(P(A) = \frac{n(A)}{n(S)} = \frac{15}{45} = \frac{1}{3}\)"))

at(9)

q(72, "Three Dimensional Geometry",
  p(r"Consider the lines \(L_1\) and \(L_2\) given by",
    r"\(L_1 : \frac{x - 1}{2} = \frac{y - 3}{1} = \frac{z - 2}{2}\)",
    r"\(L_2 : \frac{x - 2}{1} = \frac{y - 2}{2} = \frac{z - 3}{3}\)",
    r"A line \(L_3\) having direction ratios \(1, -1, -2\), intersects \(L_1\) and \(L_2\) at the point P and Q respectively. Then the length of the line segment PQ is"),
  opts(r"\(3\sqrt{2}\)", "4", r"\(2\sqrt{6}\)", r"\(4\sqrt{3}\)"),
  ["C"],
  p(r"Let P on \(L_1\) be \(P(2r_1 + 1, r_1 + 3, 2r_1 + 2)\)",
    r"and Q on \(L_2\) be \(Q(r_2 + 2, 2r_2 + 2, 3r_2 + 3)\)",
    r"\(\Rightarrow\) D.R. of PQ \(= 2r_1 - r_2 - 1,\; r_1 - 2r_2 + 1,\; 2r_1 - 3r_2 - 1\)",
    r"which are equivalent to \(-1, 1, 2\)",
    r"i.e. \(\frac{2r_1 - r_2 - 1}{-1} = \frac{r_1 - 2r_2 + 1}{1} = \frac{2r_1 - 3r_2 - 1}{2}\)",
    r"\(\Rightarrow r_1 = 3 = r_2\)",
    r"\(\Rightarrow P(7, 6, 8)\) and \(Q(5, 8, 12) \Rightarrow\) length \(PQ = 2\sqrt{6}\)"))

q(73, "Determinants",
  p(r"Let \(S_1\) and \(S_2\) be respectively the sets of all \(a \in \mathbb{R} - \lbrace 0\rbrace\) for which the system of linear equations",
    r"\(ax + 2ay - 3az = 1\)",
    r"\((2a + 1)x + (2a + 3)y + (a + 1)z = 2\)",
    r"\((3a + 5)x + (a + 5)y + (a + 2)z = 3\)",
    r"has unique solution and infinitely many solution. The"),
  opts(r"\(S_1 = \phi\) and \(S_2 = \mathbb{R} - \lbrace 0\rbrace\)", r"\(S_1\) is an infinite set and \(n(S_2) = 2\)", r"\(S_1 = \mathbb{R} - \lbrace 0\rbrace\) and \(S_2 = \phi\)", r"\(n(S_1) = 2\) and \(S_2\) is an infinite set"),
  ["C"],
  p(r"\(D = \begin{vmatrix} a & 2a & -3a \\ 2a + 1 & 2a + 3 & a + 1 \\ 3a + 5 & a + 5 & a + 2 \end{vmatrix} = a(15a^2 + 31a + 37)\)",
    r"\(\Rightarrow D \ne 0\) for all \(a \in \mathbb{R} - \lbrace 0\rbrace\)"))

q(74, "Three Dimensional Geometry",
  p(r"The distance of the point \(P(4, 6, -2)\) from the line passing through the point \((-3, 2, 3)\) and parallel to a line with direction ratios \(3, 3, -1\) is equal to:"),
  opts(r"\(2\sqrt{3}\)", r"\(\sqrt{14}\)", "3", r"\(\sqrt{6}\)"),
  ["B"],
  p(r"Equation of line passing through \((-3, 2, 3)\) with direction ratios \(3, 3, -1\) is",
    r"\(\frac{x + 3}{3} = \frac{y - 2}{3} = \frac{z - 3}{-1}\) ...(1)",
    r"Consider \(Q(3r - 3, 3r + 2, -r + 3)\) on the line (1) such that PQ is \(\perp\) to line (1)",
    r"D.R. of PQ \(= 3r - 7, 3r - 4, -r + 5\)",
    r"PQ \(\perp\) line (1)",
    r"So \((3r - 7)(3) + (3r - 4)(3) + (-r + 5)(-1) = 0\)",
    r"\(\Rightarrow r = 2\)",
    r"So \(Q(3, 8, 1)\)",
    r"\(\Rightarrow PQ = \sqrt{1 + 4 + 4} = \sqrt{14}\)"))

at(10)

q(75, "Conic Sections",
  p(r"The points of intersection of the line \(ax + by = 0\), \((a \ne b)\) and the circle \(x^2 + y^2 - 2x = 0\) are \(A(\alpha, 0)\) and \(B(1, \beta)\). The image of the circle with AB as a diameter in the line \(x + y + 2 = 0\) is :"),
  opts(r"\(x^2 + y^2 + 3x + 3y + 4 = 0\)", r"\(x^2 + y^2 + 5x + 5y + 12 = 0\)", r"\(x^2 + y^2 + 3x + 5y + 8 = 0\)", r"\(x^2 + y^2 - 5x - 5y + 12 = 0\)"),
  ["B"],
  p(r"If the points of intersection of the line \(ax + by = 0\), \((a \ne b)\) and the circle \(x^2 + y^2 - 2x = 0\) are \(A(\alpha, 0)\) and \(B(1, \beta)\)",
    r"\(\Rightarrow \alpha = 0\), \(\beta = \frac{-a}{b}\) and \(\beta^2 = 1\)",
    r"\(\Rightarrow a^2 = b^2\) \((a \ne b) \Rightarrow a + b = 0\)",
    r"\(\Rightarrow \beta = 1\)",
    r"So centre of circle with diameter AB is \(\left(\frac{1}{2}, \frac{1}{2}\right)\) and radius \(= \frac{1}{\sqrt{2}}\), where \(A(0, 0)\), \(B(1, 1)\)",
    r"Now image of \(\left(\frac{1}{2}, \frac{1}{2}\right)\) about the line \(x + y + 2 = 0\)",
    r"\(\frac{x - \frac{1}{2}}{1} = \frac{y - \frac{1}{2}}{1} = -2\left(\frac{3}{2}\right)\)",
    r"\(\Rightarrow\) Image \(\left(-\frac{5}{2}, -\frac{5}{2}\right)\)",
    r"equation of Image circle",
    r"\(\left(x + \frac{5}{2}\right)^2 + \left(y + \frac{5}{2}\right)^2 = \frac{1}{2}\)"))

q(76, "Vector Algebra",
  p(r"The vector \(\vec{a} = -\hat{i} + 2\hat{j} + \hat{k}\) is rotated through a right angle, passing through the y-axis in its way and the resulting vector is \(\vec{b}\). Then the projection of \(3\vec{a} + \sqrt{2}\vec{b}\) on \(\vec{c} = 5\hat{i} + 4\hat{j} + 3\hat{k}\) is :"),
  opts(r"\(3\sqrt{2}\)", "1", r"\(2\sqrt{3}\)", r"\(\sqrt{6}\)"),
  ["A"],
  p(r"Let \(\vec{b} = x\hat{i} + y\hat{j} + z\hat{k}\)",
    r"\(\vec{b} \perp \vec{a} \Rightarrow \vec{b} \cdot \vec{a} = 0 \Rightarrow -x + 2y + z = 0\) ...(1)",
    r"\(|\vec{a}| = |\vec{b}| \Rightarrow x^2 + y^2 + z^2 = 6\) ...(2)",
    r"\(\vec{a}, \vec{b}, \hat{j}\) are coplanar \(\Rightarrow \begin{vmatrix} x & y & z \\ -1 & 2 & 1 \\ 0 & 1 & 0 \end{vmatrix} = 0 \Rightarrow x = -z\) ...(3)",
    r"Now \(x = -z\), \(y = -z\) (from (1))",
    r"\(z^2 + z^2 + z^2 = 6 \Rightarrow z = \pm\sqrt{2}\) (from (2))",
    r"when \(z = \sqrt{2}\), \(y = -\sqrt{2}\), \(x = -\sqrt{2}\)",
    r"\(z = -\sqrt{2}\), \(y = \sqrt{2}\), \(x = \sqrt{2}\)",
    r"but \(\vec{b}\) makes an acute angle with positive y axes",
    r"\(\Rightarrow \vec{b} = \sqrt{2}\hat{i} + \sqrt{2}\hat{j} - \sqrt{2}\hat{k}\)",
    r"\(\Rightarrow 3\vec{a} + \sqrt{2}\vec{b} = -\hat{i} + 8\hat{j} + \hat{k}\)",
    r"Now projection of \(3\vec{a} + \sqrt{2}\vec{b}\) on \(\vec{c} = 5\hat{i} + 4\hat{j} + 3\hat{k}\) \(= \frac{(3\vec{a} + \sqrt{2}\vec{b}) \cdot \vec{c}}{|\vec{c}|} = 3\sqrt{2}\)"))

at(11)

q(77, "Sets",
  p(r"The statement \((p \wedge (\sim q)) \Rightarrow (p \Rightarrow (\sim q))\) is"),
  opts(r"equivalent to \(p \vee q\)", r"equivalent to \((\sim p) \vee (\sim q)\)", "a contradiction", "a tautology"),
  ["D"],
  p(r"Case I : \(q = T\)",
    r"So \((p \wedge \sim q) \Rightarrow (p \Rightarrow \sim q) \equiv T\)",
    r"Case II : \(q = F\)",
    r"\(\Rightarrow (p \wedge \sim q) \Rightarrow (p \Rightarrow \sim q) = T\)",
    r"So \((p \wedge \sim q) \Rightarrow (p \Rightarrow \sim q) = T\)"))

q(78, "Application of Derivatives",
  p(r"Let \(x = 2\) be a local minima of the function \(f(x) = 2x^4 - 18x^2 + 8x + 12\), \(x \in (-4, 4)\). If M is local maximum value of the function f in \((-4, 4)\), then \(M =\)"),
  opts(r"\(18\sqrt{6} - \frac{33}{2}\)", r"\(12\sqrt{6} - \frac{33}{2}\)", r"\(12\sqrt{6} - \frac{31}{2}\)", r"\(18\sqrt{6} - \frac{31}{2}\)"),
  ["B"],
  p(r"\(f(x) = 2x^4 - 18x^2 + 8x + 12\)",
    r"\(f'(x) = 8x^3 - 36x + 8\)",
    r"\(= 4(x - 2)(2x^2 + 4x - 1)\)",
    r"Number line of \(f'(x)\) is given by: \(f'(x)\) is negative for \(x \lt \frac{-2 - \sqrt{6}}{2}\), positive between \(\frac{-2 - \sqrt{6}}{2}\) and \(\frac{\sqrt{6} - 2}{2}\), negative between \(\frac{\sqrt{6} - 2}{2}\) and \(2\), and positive for \(x \gt 2\).",
    r"so maxima point is \(x = \frac{\sqrt{6} - 2}{2}\)",
    r"and maximum value of \(f(x) = 12\sqrt{6} - \frac{33}{2}\)"))

at(12)

q(79, "Limits and Derivatives",
  p(r"The value of \(\lim_{n \to \infty} \frac{1 + 2 - 3 + 4 + 5 - 6 + \ldots + (3n - 2) + (3n - 1) - 3n}{\sqrt{2n^4 + 4n + 3} - \sqrt{n^4 + 5n + 4}}\) is :"),
  opts(r"\(3(\sqrt{2} + 1)\)", r"\(\frac{3}{2}(\sqrt{2} + 1)\)", r"\(\frac{\sqrt{2} + 1}{2}\)", r"\(\frac{3}{2\sqrt{2}}\)"),
  ["B"],
  p(r"\(\lim_{n \to \infty} \frac{\sum_{r=1}^{n}\left((3r - 2) + (3r - 1) - 3r\right)}{\sqrt{2n^4 + 4n + 3} - \sqrt{n^4 + 5n + 4}} = \frac{\sum_{r=1}^{n}(3r - 3)}{\sqrt{2n^4 + 4n + 3} - \sqrt{n^4 + 5n + 4}}\)",
    r"\(\lim_{n \to \infty} \frac{3\left(\frac{n(n + 1)}{2}\right) - 3n}{\sqrt{2n^4 + 4n + 3} - \sqrt{n^4 + 5n + 4}} = \lim_{n \to \infty} \frac{\frac{3}{2}\left(1 + \frac{1}{n}\right) - \frac{3}{n}}{\sqrt{2 + \frac{4}{n^3} + \frac{3}{n^4}} - \sqrt{1 + \frac{5}{n^3} + \frac{4}{n^4}}} = \frac{3}{2}(\sqrt{2} + 1)\)"))

q(80, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}\) and \(\vec{c}\) be three non zero vectors such that \(\vec{b} \cdot \vec{c} = 0\) and \(\vec{a} \times (\vec{b} \times \vec{c}) = \frac{\vec{b} - \vec{c}}{2}\). If \(\vec{d}\) be a vector such that \(\vec{b} \cdot \vec{d} = \vec{a} \cdot \vec{b}\), then \((\vec{a} \times \vec{b}) \cdot (\vec{c} \times \vec{d})\) is equal to"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{1}{2}\)", r"\(-\frac{1}{4}\)", r"\(\frac{1}{4}\)"),
  ["D"],
  p(r"\(\vec{a} \times (\vec{b} \times \vec{c}) = \frac{\vec{b} - \vec{c}}{2} \Rightarrow (\vec{a} \cdot \vec{c})\vec{b} - (\vec{a} \cdot \vec{b})\vec{c} = \frac{\vec{b}}{2} - \frac{\vec{c}}{2}\)",
    r"\(\Rightarrow \vec{a} \cdot \vec{c} = \frac{1}{2}\), \(\vec{a} \cdot \vec{b} = \frac{1}{2}\) (\(\because \vec{b} \cdot \vec{c} = 0\))",
    r"Given \(\vec{b} \cdot \vec{d} = \vec{a} \cdot \vec{b}\)",
    r"Now \((\vec{a} \times \vec{b}) \cdot (\vec{c} \times \vec{d}) = (\vec{a} \cdot \vec{c})(\vec{b} \cdot \vec{d}) - (\vec{a} \cdot \vec{d})(\vec{b} \cdot \vec{c}) = \frac{1}{4}\)"))

q(81, "Conic Sections",
  p(r"The vertices of a hyperbola H are \((\pm 6, 0)\) and its eccentricity is \(\frac{\sqrt{5}}{2}\). Let N be the normal to H at a point in the first quadrant and parallel to the line \(\sqrt{2}x + y = 2\sqrt{2}\). If d is the length of the line segment of N between H and the y-axis then \(d^2\) is equal to ______ ."),
  [],
  {"value": 216, "tolerance": 0},
  p(r"Let equation of hyperbola be \(\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1 \Rightarrow a = 6\), \(e = \frac{\sqrt{5}}{2} \Rightarrow b = 3\)",
    r"Equation of normal \(6\cos\theta\,x + 3\cot\theta\,y = 45\) with slope \(= -\sqrt{2} \Rightarrow \theta = \frac{\pi}{4}\) and equation of normal",
    r"\(\sqrt{2}x + y = 15\)",
    r"Now point on y axes is \((0, 15)\) and point on hyperbola \((a\sec\theta, b\tan\theta) = (6\sqrt{2}, 3)\)",
    r"\(d^2 = 72 + 144 = 216\)"))

at(13)

q(82, "Three Dimensional Geometry",
  p(r"Let the equation of the plane passing through the line \(x - 2y - z - 5 = 0 = x + y + 3z - 5\) and parallel to the line \(x + y + 2z - 7 = 0 = 2x + 3y + z - 2\) be \(ax + by + cz = 65\). Then the distance of the point \((a, b, c)\) from the plane \(2x + 2y - z + 16 = 0\) is ______ ."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"since plane passing through the line \(x - 2y - z - 5 = 0 = x + y + 3z - 5\)",
    r"So equation of plane is",
    r"\((x - 2y - z - 5) + \lambda(x + y + 3z - 5) = 0\)",
    r"\((1 + \lambda)x + (\lambda - 2)y + (3\lambda - 1)z - 5 - 5\lambda = 0\) ...(1)",
    r"And this plane parallel to the line \(x + y + 2z - 7 = 0 = 2x + 3y + z - 2\) with direction ratio \((-5, 3, 1)\)",
    r"Now",
    r"\(-5(1 + \lambda) + (\lambda - 2) \cdot 3 + (3\lambda - 1) \cdot 1 = 0\) [since plane & line are parallel]",
    r"\(\Rightarrow \lambda = 12\)",
    r"Hence equation of plane is \(13x + 10y + 35z = 65\)",
    r"Given equation of plane is \(ax + by + cz = 65\)",
    r"so, \((a, b, c) = (13, 10, 35)\)",
    r"Now we have to find the distance of \((13, 10, 35)\) from \(2x + 2y - z + 16 = 0\)",
    r"\(d = \frac{|26 + 20 - 35 + 16|}{\sqrt{4 + 4 + 1}} = 9\)"))

q(83, "Application of Integrals",
  p(r"If the area enclosed by the parabola \(P_1 : 2y = 5x^2\) and \(P_2 : x^2 - y + 6 = 0\) is equal to the area enclosed by \(P_1\) and \(y = ax\), \(a \gt 0\), then \(a^3\) is equal to ______ ."),
  [],
  {"value": 600, "tolerance": 0},
  p(r"Intersection points of the curves \(P_1 : 2y = 5x^2\) and \(P_2 : x^2 - y + 6 = 0\) are \((\pm 2, 10)\)",
    r"area \(= \int_{-2}^{2}\left(x^2 + 6 - \frac{5x^2}{2}\right)dx = 16\)",
    r"Now area enclosed by \(P_1\) and \(y = ax\) is equal to \(\int_0^{2a/5}\left(ax - \frac{5x^2}{2}\right)dx = \frac{2a^3}{75} = 16 \Rightarrow a^3 = 600\)"))

q(84, "Relations and Functions",
  p(r"For some \(a, b, c \in N\), let \(f(x) = ax - 3\) and \(g(x) = x^b + c\), \(x \in \mathbb{R}\). If \((f \circ g)^{-1}(x) = \left(\frac{x - 7}{2}\right)^{1/3}\), then \((f \circ g)(ac) + (g \circ f)(b)\) is equal to ______ ."),
  [],
  {"value": 2039, "tolerance": 0},
  p(r"Now \(y = f(g(x)) = ag(x) - 3 = a(x^b + c) - 3\)",
    r"\(\Rightarrow x = \left(\frac{y + (3 - ca)}{a}\right)^{\frac{1}{b}}\)",
    r"\(\Rightarrow [f(g(x))]^{-1} = \left(\frac{x + (3 - ca)}{a}\right)^{\frac{1}{b}} = \left(\frac{x - 7}{2}\right)^{\frac{1}{3}}\)",
    r"\(\Rightarrow b = 3, a = 2, c = 5\)",
    r"\(\Rightarrow g(x) = x^3 + 5\), \(f(x) = 2x - 3\)",
    r"\(fog(ac) + gof(b) = fog(10) + gof(3) = f(1005) + g(3) = 2039\)"))

at(14)

q(85, "Inverse Trigonometric Functions",
  p(r"If the sum of all the solution of \(\tan^{-1}\left(\frac{2x}{1 - x^2}\right) + \cot^{-1}\left(\frac{1 - x^2}{2x}\right) = \frac{\pi}{3}\), \(-1 \lt x \lt 1\), \(x \ne 0\), is \(\alpha - \frac{4}{\sqrt{3}}\), then \(\alpha\) is equal to ______ ."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\tan^{-1}\left(\frac{2x}{1 - x^2}\right) + \cot^{-1}\left(\frac{1 - x^2}{2x}\right) = \frac{\pi}{3}\) \((x = \tan\theta \Rightarrow \tan^{-1}x = \theta)\), \(\left(\frac{-\pi}{4} \le \theta \le \frac{\pi}{4}\right)\)",
    r"\(\tan^{-1}(\tan 2\theta) + \cot^{-1}(\cot 2\theta) = \frac{\pi}{3}\) ...(i) \((-\pi/2 \lt 2\theta \lt \pi/2)\)",
    r"Case-I : \(0 \lt 2\theta \lt \frac{\pi}{2}\)",
    r"\(2\theta + 2\theta = \frac{\pi}{3}\)",
    r"\(\theta = \frac{\pi}{12}\)",
    r"\(\tan^{-1}x = \frac{\pi}{12}\)",
    r"\(x = \tan\frac{\pi}{12}\)",
    r"Case-II : \(-\frac{\pi}{2} \lt 2\theta \lt 0\)",
    r"\(2\theta + \pi + 2\theta = \frac{\pi}{3}\)",
    r"\(4\theta = -\frac{2\pi}{3}\)",
    r"\(\theta = -\frac{\pi}{6}\)",
    r"\(x = \tan\left(-\frac{\pi}{6}\right)\)",
    r"Sum \(= \tan\left(\frac{\pi}{12}\right) - \tan\left(\frac{\pi}{6}\right) = (2 - \sqrt{3}) - \frac{1}{\sqrt{3}} = \frac{2\sqrt{3} - 3 - 1}{\sqrt{3}}\)",
    r"\(= \left(2 - \frac{4}{\sqrt{3}}\right)\)",
    r"\(\therefore \alpha = 2\)"))

at(15)

q(86, "Permutations and Combinations",
  p(r"Let x and y be distinct integers where \(1 \le x \le 25\) and \(1 \le y \le 25\). Then, the number of ways of choosing x and y, such that \(x + y\) is divisible by 5, is ______ ."),
  [],
  {"value": 120, "tolerance": 0},
  p(r"we divides numbers \(1 \le x \le 25\), \(1 \le y \le 25\), \(x \in N\) in to following five groups",
    r"I<sup>st</sup> : 1, 6, 11, 16, 21",
    r"II<sup>nd</sup> : 2, 7, 12, 17, 22",
    r"III<sup>rd</sup> : 3, 8, 13, 18, 23",
    r"IV<sup>th</sup> : 4, 9, 14, 19, 24",
    r"V<sup>th</sup> : 5, 10, 15, 20, 25",
    r"\(x + y\) is divisible by 5 if",
    r"\(x \in\) I<sup>st</sup> and \(y \in\) IV<sup>th</sup> \(\Rightarrow {}^5C_1 \times {}^5C_1 = 25\)",
    r"\(x \in\) II<sup>nd</sup> and \(y \in\) III<sup>rd</sup> \(\Rightarrow {}^5C_1 \times {}^5C_1 = 25\)",
    r"\(x \in\) III<sup>rd</sup> and \(y \in\) II<sup>nd</sup> \(\Rightarrow {}^5C_1 \times {}^5C_1 = 25\)",
    r"\(x \in\) IV<sup>th</sup> and \(y \in\) I<sup>st</sup> \(\Rightarrow {}^5C_1 \times {}^5C_1 = 25\)",
    r"\(x \in\) V<sup>th</sup> and \(y \in\) V<sup>th</sup> \(\Rightarrow {}^5C_2 \times 2 = 20\)",
    r"Total \(= 120\)"))

q(87, "Sequences and Series",
  p(r"Let \(A_1, A_2, A_3\) be the three A. P. with the common difference d and having their first terms as \(A, A + 1, A + 2\), respectively. Let a, b, c be the 7<sup>th</sup>, 9<sup>th</sup>, 17<sup>th</sup> terms of \(A_1, A_2, A_3\), respectively such that \(\begin{vmatrix} a & 7 & 1 \\ 2b & 17 & 1 \\ c & 17 & 1 \end{vmatrix} + 70 = 0\). If \(a = 29\), the sum of first 20 terms of an AP whose first term is \(c - a - b\) and common difference is \(\frac{d}{12}\), is equal to ______ ."),
  [],
  {"value": 495, "tolerance": 0},
  p(r"\(A + 6d = a\) ...(1)",
    r"\(A + 1 + 8d = b\) ...(2)",
    r"\(A + 2 + 16d = c\) ...(3)",
    r"Now \(\begin{vmatrix} a & 7 & 1 \\ 2b & 17 & 1 \\ c & 17 & 1 \end{vmatrix} + 70 = 0\)",
    r"\(\Rightarrow c - 2b = 7\)",
    r"Using equation (2) & (3), we get \(A = -7\)",
    r"Now \(a = -7 + 6d = 29 \Rightarrow d = 6\)",
    r"Now first term \(= c - a - b = 20\) and common difference \(= \frac{d}{12} = \frac{1}{2}\) and the sum of first 20 terms of an AP \(= 495\)"))

at(16)

q(88, "Permutations and Combinations",
  p(r"Let \(S = \lbrace 1, 2, 3, 5, 7, 10, 11\rbrace\). The number of non-empty subsets of S that have the sum of all elements a multiple of 3, is ______ ."),
  [],
  {"value": 43, "tolerance": 0},
  p(r"\(S = \lbrace 1, 2, 3, 5, 7, 10, 11\rbrace\)",
    r"\(\lbrace 3\rbrace\) multiple of 3 = 3k group",
    r"\(\lbrace 1, 7, 10\rbrace\) = 3k + 1 group",
    r"\(\lbrace 2, 5, 11\rbrace\) = 3k + 2 group",
    r"Number of sub set = (one element) + (two elements) + (three elements) + (four elements) + (five elements) + (6 elements) + (7 elements)",
    r"\(= {}^1C_1 + ({}^3C_1 \cdot {}^3C_1) + ({}^3C_3 + {}^3C_3 + {}^1C_1 \cdot {}^3C_1 \cdot {}^3C_1) + ({}^3C_3 \cdot {}^1C_1 + {}^3C_3 \cdot {}^1C_1 + {}^3C_2 \cdot {}^3C_2) + ({}^1C_1 \cdot {}^3C_2 \cdot {}^3C_2) + ({}^3C_3 \cdot {}^3C_3) + ({}^1C_1 \cdot {}^3C_3 \cdot {}^3C_3)\)",
    r"\(= 1 + 9 + 11 + 11 + 9 + 1 + 1 = 43\)"))

q(89, "Binomial Theorem",
  p(r"The constant term in the expansion of \(\left(2x + \frac{1}{x^7} + 3x^2\right)^5\) is ______ ."),
  [],
  {"value": 1080, "tolerance": 0},
  p(r"General term \(= \frac{5!}{r_1!\,r_2!\,r_3!}(2x)^{r_1}\left(x^{-7}\right)^{r_2}\left(3x^2\right)^{r_3}\)",
    r"\(\frac{5!}{r_1!\,r_2!\,r_3!}(2)^{r_1}(3)^{r_3}(x)^{r_1 - 7r_2 + 2r_3}\)",
    r"\(\Rightarrow r_1 - 7r_2 + 2r_3 = 0\) and \(r_1 + r_2 + r_3 = 5\)",
    r"\(\Rightarrow r_1 = 1, r_2 = 1, r_3 = 3\)",
    r"Hence the term independent of 'x' \(= 5 \times 4 \times 2 \times 3^3 = 1080\)"))

q(90, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S = \left\lbrace\alpha : \log_2\left(9^{2\alpha - 4} + 13\right) - \log_2\left(\frac{5}{2} \cdot 3^{2\alpha - 4} + 1\right) = 2\right\rbrace\). Then the maximum value of \(\beta\) for which the equation \(x^2 - 2\left(\sum_{a \in S} a\right)^2 x + \sum_{a \in S}(\alpha + 1)^2\beta = 0\) has real roots, is ______ ."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(S = \left\lbrace\alpha : \log_2\left(9^{2\alpha - 4} + 13\right) - \log_2\left(\frac{5}{2} \cdot 3^{2\alpha - 4} + 1\right) = 2\right\rbrace\)",
    r"\(\Rightarrow \log_2\left(\frac{9^{2\alpha - 4} + 13}{\frac{5}{2} \cdot 9^{\alpha - 2} + 1}\right) = 2\)",
    r"\(\Rightarrow 9^{2\alpha - 4} + 13 = 4\left(\frac{5}{2}9^{\alpha - 2} + 1\right)\)",
    r"\(\Rightarrow 9^{2(\alpha - 2)} + 13 = 10 \cdot 9^{\alpha - 2} + 4\)",
    r"\(\Rightarrow y^2 - 10y + 9 = 0\) [where \(y = 9^{\alpha - 2}\)]",
    r"\(\Rightarrow (y - 9)(y - 1) = 0\)",
    r"\(y = 9\) or \(y = 1\)",
    r"\(9^{\alpha - 2} = 9\) or \(9^{\alpha - 2} = 1\)",
    r"so \(\alpha = 2, 3\)",
    r"\(\Rightarrow S = \lbrace 2, 3\rbrace\)",
    r"Now \(x^2 - 2\left(\sum_{\alpha \in S}\alpha\right)^2 x + \sum_{\alpha \in S}(\alpha + 1)^2\beta = 0\)",
    r"\(x^2 - 50x + 25\beta = 0\)",
    r"for real roots \(D \ge 0\)",
    r"\(50^2 - 100\beta \ge 0\) [\(D = b^2 - 4ac\)]",
    r"\(2500 - 100\beta \ge 0\)",
    r"\(25 - \beta \ge 0\)",
    r"\(\beta \le 25\)",
    r"\(\beta_{max} = 25\)"))

paper.save()
