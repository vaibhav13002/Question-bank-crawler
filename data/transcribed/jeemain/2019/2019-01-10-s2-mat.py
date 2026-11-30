"""10 Jan 2019 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-10-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(28)

q(1, "Conic Sections",
  p(r"The length of the chord of the parabola \(x^2 = 4y\) having equation \(x - \sqrt{2}y + 4\sqrt{2} = 0\) is -"),
  opts(r"\(8\sqrt{2}\)", r"\(6\sqrt{3}\)", r"\(3\sqrt{2}\)", r"\(2\sqrt{11}\)"),
  ["B"],
  p(r"Parabola \(x^2 = 4y\) \(\ldots\)(i)",
    r"Chord \(x - \sqrt{2}y + 4\sqrt{2} = 0\) \(\ldots\)(ii)",
    r"Solving (i) &amp; (ii)",
    r"\((\sqrt{2})^2 (y - 4)^2 = 4y\)",
    r"\(\Rightarrow 2y^2 - 16y + 32 = 4y\)",
    r"\(\Rightarrow 2y^2 - 20y + 32 = 0\)",
    r"\(\Rightarrow y^2 - 10y + 16 = 0\)",
    r"\(\Rightarrow (y - 2)(y - 8) = 0\)",
    r"\(y = 2\) and \(y = 8\)",
    r"from (ii) \(x = -2\sqrt{2}\) and \(x = 4\sqrt{2}\)",
    r"\(A(-2\sqrt{2}, 2)\), \(B(4\sqrt{2}, 8)\)",
    r"Length of chord = distance between A and B",
    r"\(= \sqrt{(6\sqrt{2})^2 + (6)^2}\)",
    r"\(= 6\sqrt{3}\)"))

q(2, "Relations and Functions",
  p(r"Let N be the set of natural numbers and two functions f and g be defined as \(f, g : N \to N\) such that",
    r"\(f(n) = \begin{cases} \dfrac{n + 1}{2} & ; \text{ if } n \text{ is odd}  \dfrac{n}{2} & ; \text{ if } n \text{ is even} \end{cases}\); and \(g(n) = n - (-1)^n\). Then fog is"),
  opts(r"neither one-one nor onto", r"onto but not one-one", r"both one-one and onto", r"one-one but not onto"),
  ["B"],
  p(r"For \(f(g(n))\)",
    r"at \(n = 1\): \(g(n) = 1 - (-1)^1 = 1 - (-1) = 2\), \(f(2) = \frac{2}{2} = 1\)",
    r"at \(n = 2\): \(g(n) = 2 - (-1)^2 = 2 - (1) = 1\), \(f(1) = 0\)",
    r"at \(n = 3\): \(g(n) = 3 - (-1)^3 = 3 - (-1) = 4\), \(f(4) = 2\)",
    r"at \(n = 4\): \(g(n) = 4 - (-1)^4 = 4 - (1) = 3\), \(f(3) = 1\)",
    r"The mapping diagram shows \(1 \to 1\), \(2 \to 0\), \(3 \to 2\), \(4 \to 1\).",
    r"many one onto or onto but not one-one"),
  note="Source slip in the working: f(1) = (1 + 1)/2 = 1, not 0, and the diagram built from it is wrong. The correct fog(n) is the ceiling of n/2, which is onto but not one-one, so the printed answer stands.")

at(29)

q(3, "Straight Lines",
  p(r"Two sides of a parallelogram are along the lines, \(x + y = 3\) &amp; \(x - y + 3 = 0\). If its diagonals intersect at \((2, 4)\), then one of its vertex is -"),
  opts(r"\((2, 1)\)", r"\((2, 6)\)", r"\((3, 5)\)", r"\((3, 6)\)"),
  ["D"],
  p(r"Take the parallelogram ABCD with \(A(0, 3)\) (the intersection of \(x + y = 3\) and \(y - x = 3\)), \(B(h, 3 - h)\) on \(x + y = 3\), \(C(4, 5)\), \(D\) on \(y - x = 3\), and diagonals meeting at \(E(2, 4)\).",
    r"Slope of \(BC = 1\)",
    r"\(\Rightarrow \frac{3 - h - 5}{h - 4} = 1 \Rightarrow h = 1 \Rightarrow B(1, 2)\)",
    r"Now, E is the mid point of BD so \(D(3, 6)\)"))

at(30)

q(4, "Statistics",
  p(r"If mean and standard deviation of 5 observations \(x_1, x_2, x_3, x_4, x_5\) are 10 and 3, respectively, then the variance of 6 observations \(x_1, x_2, \ldots, x_5\) and \(-50\) is equal to"),
  opts(r"582.5", r"507.5", r"586.5", r"509.5"),
  ["B"],
  p(r"S.D. = 3",
    r"variance = 9",
    r"\(9 = \frac{1}{5}\sum_{i=1}^{5} x_i^2 - (\bar{x})^2\)",
    r"\(x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 = 5 \times 109\)",
    r"variance of \(x_1, x_2, x_3, x_4, x_5\) &amp; \(-50\)",
    r"variance \(= \frac{1}{6}\sum_{i=1}^{6} x_i^2 - (\bar{x})^2\)",
    r"\(= \frac{1}{6}\left(x_1^2 + x_2^2 + x_3^2 + x_4^2 + x_5^2 + 2500\right) - (\bar{x})^2\)",
    r"(\(\because\ \bar{x} = 0\) of \(x_1, x_2, x_3, x_4, x_5, -50\))",
    r"\(= \frac{1}{6}(5 \times 109 + 2500)\)",
    r"\(= 507.5\)"))

q(5, "Inverse Trigonometric Functions",
  p(r"The value of \(\cot\left(\sum_{n=1}^{19} \cot^{-1}\left(1 + \sum_{p=1}^{n} 2p\right)\right)\) is -"),
  opts(r"\(\frac{22}{23}\)", r"\(\frac{23}{22}\)", r"\(\frac{21}{19}\)", r"\(\frac{19}{21}\)"),
  ["C"],
  p(r"\(\sum_{n=1}^{19} \cot^{-1}\left(1 + \frac{2n(n + 1)}{2}\right)\)",
    r"\(= \tan^{-1}\left(\frac{1}{1 + n(n + 1)}\right) = \tan^{-1}\left(\frac{(n + 1) - n}{1 + n(n + 1)}\right) = \sum_{n=1}^{19} \tan^{-1}(n + 1) - \tan^{-1}(n)\)",
    r"\(= \tan^{-1}(2) - \tan^{-1}(1) + \tan^{-1}(3) - \tan^{-1}(2) + \ldots + \tan^{-1}(20) - \tan^{-1}(19)\)",
    r"\(\cot\left[\sum_{n=1}^{19} \cot^{-1}\left(1 + \sum_{p=1}^{n} 2p\right)\right] = \cot(\tan^{-1} 20 - \tan^{-1} 1)\)",
    r"\(= \cot\left(\tan^{-1}\left(\frac{20 - 1}{1 + 20 \cdot 1}\right)\right) = \cot\left(\tan^{-1}\left(\frac{19}{21}\right)\right)\)",
    r"\(= \cot\left(\cot^{-1}\left(\frac{21}{19}\right)\right) = \frac{21}{19}\)"))

at(31)

q(6, "Trigonometric Functions",
  p(r"The value of \(\cos\frac{\pi}{2^2} \cdot \cos\frac{\pi}{2^3} \cdots\cdots\cos\frac{\pi}{2^{10}} \cdot \sin\frac{\pi}{2^{10}}\) is -"),
  opts(r"\(\frac{1}{256}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{1024}\)", r"\(\frac{1}{512}\)"),
  ["D"],
  p(r"\(\left\{\cos\theta \cdot \cos(2^1\theta) \cdot \cos(2^2\theta) \cdots\cdots \cos(2^{n-1}\theta) = \frac{\sin 2^n\theta}{2^n \sin\theta}\right\}\)",
    r"\(= \left(\cos\frac{\pi}{2^2} \cdot \cos\frac{\pi}{2^3} \cdot \cos\frac{\pi}{2^4} \cdots \cos\frac{\pi}{2^{10}}\right)\sin\frac{\pi}{2^{10}}\)",
    r"\(= \left(\cos\frac{\pi}{2^{10}} \cdot \cos\frac{\pi}{2^9} \cdot \cos\frac{\pi}{2^8} \cdots \cos\frac{\pi}{2^2}\right)\sin\left(\frac{\pi}{2^{10}}\right)\)",
    r"\(= \frac{\sin\left(2^9 \cdot \frac{\pi}{2^{10}}\right)}{2^9 \sin\left(\frac{\pi}{2^{10}}\right)} \cdot \sin\left(\frac{\pi}{2^{10}}\right)\)",
    r"\(= \frac{\sin\left(\frac{\pi}{2}\right)}{2^9} = \frac{1}{512}\)"))

q(7, "Binomial Theorem",
  p(r"If \(\sum_{r=0}^{25} \left\{{}^{50}C_r \cdot {}^{50-r}C_{25-r}\right\} = K\left({}^{50}C_{25}\right)\), then K is equal to -"),
  opts(r"\(2^{24}\)", r"\(2^{25} - 1\)", r"\(2^{25}\)", r"\((25)^2\)"),
  ["C"],
  p(r"\(\sum_{r=0}^{25} {}^{50}C_r \cdot {}^{50-r}C_{25-r}\)",
    r"\(= \sum_{r=0}^{25} \frac{50!}{r!(50 - r)!} \times \frac{(50 - r)!}{25!(25 - r)!}\)",
    r"\(= {}^{50}C_{25} \sum_{r=0}^{25} {}^{25}C_r = 2^{25} \cdot {}^{50}C_{25}\)",
    r"\(\therefore K = 2^{25}\)"))

q(8, "Determinants",
  p(r"Let \(a_1, a_2, a_3, \ldots, a_{10}\) be in G.P. with \(a_i \gt 0\) for \(i = 1, 2, \ldots, 10\) and S be the set of pairs \((r, k)\), \(r, k \in N\) (the set of natural numbers) for which",
    r"\(\begin{vmatrix} \log_e a_1^r a_2^k & \log_e a_2^r a_3^k & \log_e a_3^r a_4^k \\ \log_e a_4^r a_5^k & \log_e a_5^r a_6^k & \log_e a_6^r a_7^k \\ \log_e a_7^r a_8^k & \log_e a_8^r a_9^k & \log_e a_9^r a_{10}^k \end{vmatrix} = 0\). Then the number of elements in S, is -"),
  opts(r"10", r"4", r"2", r"infinitely many"),
  ["D"],
  p(r"Let the G.P. have first term \(a\) and common ratio \(R\).",
    r"\(a_1^r a_2^k = a^r(aR)^k = a^{r+k} R^k\)",
    r"\(a_2^r a_3^k = (aR)^r (aR^2)^k = a^{r+k} R^{r+2k}\)",
    r"\(a_3^r a_4^k = (aR^2)^r (aR^3)^k = a^{r+k} R^{2r+3k}\)",
    r"\(\Rightarrow \begin{vmatrix} \ln(a^{r+k} R^k) & \ln(a^{r+k} R^{r+2k}) & \ln(a^{r+k} R^{2r+3k}) \\ \ln(a^{r+k} R^{3r+4k}) & \ln(a^{r+k} R^{4r+5k}) & \ln(a^{r+k} R^{5r+6k}) \\ \ln(a^{r+k} R^{6r+7k}) & \ln(a^{r+k} R^{7r+8k}) & \ln(a^{r+k} R^{8r+9k}) \end{vmatrix} = 0\)",
    r"\(R_2 \to R_2 - R_1,\ R_3 \to R_3 - R_2\)",
    r"\(\Rightarrow \begin{vmatrix} \ln(a^{r+k} R^k) & \ln(a^{r+k} R^{r+2k}) & \ln(a^{r+k} R^{2r+3k}) \\ \ln\left(\frac{R^{3r+4k}}{R^k}\right) & \ln\left(\frac{R^{4r+5k}}{R^{r+2k}}\right) & \ln\left(\frac{R^{5r+6k}}{R^{2r+3k}}\right) \\ \ln\left(\frac{R^{6r+7k}}{R^{3r+4k}}\right) & \ln\left(\frac{R^{7r+8k}}{R^{4r+5k}}\right) & \ln\left(\frac{R^{8r+9k}}{R^{5r+6k}}\right) \end{vmatrix} = 0\)",
    r"\(\Rightarrow \begin{vmatrix} \ln(a^{r+k} R^k) & \ln(a^{r+k} R^{r+k}) & \ln(a^{r+k} R^{2r+3k}) \\ \ln(R^{3r+3k}) & \ln(R^{3r+3k}) & \ln(R^{3r+3k}) \\ \ln(R^{3r+3k}) & \ln(R^{3r+3k}) & \ln(R^{3r+3k}) \end{vmatrix} = 0\)"),
  note="The printed solution stops here without a closing statement. Rows 2 and 3 are identical, so the determinant is 0 for every pair (r, k), which gives infinitely many elements (option 4). The first-row entry ln(a^(r+k) R^(r+k)) in the printed reduced determinant should be ln(a^(r+k) R^(r+2k)); it does not affect the answer.")

at(32)

q(9, "Straight Lines",
  p(r"Two vertices of a triangle are \((0, 2)\) and \((4, 3)\). If its orthocenter is at the origin, then its third vertex lies in which quadrant -"),
  opts(r"third", r"fourth", r"second", r"first"),
  ["C"],
  p(r"Let the triangle be ABC with \(C(0, 2)\), \(A(4, 3)\), \(B(h, k)\) and orthocenter \(D(0, 0)\). The slopes marked in the figure are \(\frac{3}{4}\) for AD, \(\frac{1}{4}\) for the line from D to the side AB near C and \(-\frac{4}{3}\) for BC.",
    r"(BC and AD are perpendicular)",
    r"\(\Rightarrow \frac{(k - 2)}{h} = -\frac{4}{3} \Rightarrow 3k - 6 = -4h \Rightarrow -12h - 6 = -4h \Rightarrow -6 = 8h \Rightarrow h = -\frac{3}{4}\)",
    r"\(\frac{k}{h} = -4 \Rightarrow k = -4h\)",
    r"\(k = -4\left(\frac{-3}{4}\right) \Rightarrow k = 3\)",
    r"\(B\left(\frac{-3}{4}, 3\right)\); \(\text{II}^{\text{nd}}\) Quadrant"),
  note="The printed figure labels (1/4 and -4/3 beside the sides, and the slope 3/4) are not all consistent with the working; the working uses BC perpendicular to AD and OB perpendicular to AC, and gives the printed answer.")

at(33)

q(10, "Probability",
  p(r"If the probability of hitting a target by a shooter, in any shot, is \(\frac{1}{3}\), then the minimum number of independent shots at the target required by him so that the probability of hitting the target atleast once is greater than \(\frac{5}{6}\), is-"),
  opts(r"4", r"6", r"5", r"3"),
  ["C"],
  p(r"\(1 - \left(\frac{2}{3}\right)^n \gt \frac{5}{6}\)",
    r"\(\Rightarrow \frac{1}{6} \gt \left(\frac{2}{3}\right)^n\)",
    r"\(\Rightarrow 3^n \gt 2^n \times 6\)",
    r"\(\Rightarrow 3^{n-1} \gt 2^{n+1}\)",
    r"\(\Rightarrow n = 5\) (minimum)"))

q(11, "Application of Derivatives",
  p(r"The tangent to the curve, \(y = xe^{x^2}\) passing through the point \((1, e)\) also passes through the point"),
  opts(r"\(\left(\frac{4}{3}, 2e\right)\)", r"\((3, 6e)\)", r"\((2, 3e)\)", r"\(\left(\frac{5}{3}, 2e\right)\)"),
  ["A"],
  p(r"\(\frac{dy}{dx} = e^{x^2} + xe^{x^2} \cdot 2x\)",
    r"At \(x = 1\), slope of tangent \(m = 3e\)",
    r"Equation of tangent :",
    r"\(y - e = 3e(x - 1)\)",
    r"\(\Rightarrow y = 3ex - 2e\)",
    r"\(\left(\frac{4}{3}, 2e\right)\) lies on it"))

q(12, "Integrals",
  p(r"The value of \(\displaystyle\int_{-\pi/2}^{\pi/2} \frac{dx}{[x] + [\sin x] + 4}\), where \([t]\) denotes the greatest integer less than or equal to t, is -"),
  opts(r"\(\frac{1}{12}(7\pi - 5)\)", r"\(\frac{1}{12}(7\pi + 5)\)", r"\(\frac{3}{10}(4\pi - 3)\)", r"\(\frac{3}{20}(4\pi - 3)\)"),
  ["D"],
  p(r"\(\displaystyle\int_{-\pi/2}^{-1} \frac{dx}{2 - 1} + \int_{-1}^{0} \frac{dx}{3 - 1} + \int_0^1 \frac{dx}{4} + \int_1^{\pi/2} \frac{dx}{5 + 0}\)",
    r"\(= (x)_{-\pi/2}^{-1} + \frac{1}{2}(x)_{-1}^{0} + \frac{1}{4}(x)_0^1 + \frac{1}{5}(x)_1^{\pi/2} = \left(-1 + \frac{\pi}{2}\right) + \frac{1}{2}(1) + \frac{1}{4} + \frac{1}{5}\left(\frac{\pi}{2} - 1\right)\)",
    r"\(= -1 + \frac{\pi}{2} + \frac{1}{2} + \frac{1}{4} + \frac{\pi}{10} - \frac{1}{5} = -\frac{1}{2} + \frac{1}{4} - \frac{1}{5} + \frac{\pi}{2} + \frac{\pi}{10}\)",
    r"\(= \frac{-10 + 5 - 4}{20} + \frac{5\pi + \pi}{10} = -\frac{9}{20} + \frac{6\pi}{10} = -\frac{9}{20} + \frac{3\pi}{5} = \frac{3}{20}(4\pi - 3)\)"))

at(34)

q(13, "Conic Sections",
  p(r"Let \(S = \left\{(x, y) \in R^2 : \frac{y^2}{1 + r} - \frac{x^2}{1 - r} = 1\right\}\); \(r \neq \pm 1\). Then S represents"),
  opts(r"an ellipse whose eccentricity is \(\frac{1}{\sqrt{r + 1}}\), where \(r \gt 1\)",
       r"a hyperbola whose eccentricity is \(\frac{2}{\sqrt{r + 1}}\), when \(0 \lt r \lt 1\)",
       r"a hyperbola whose eccentricity is \(\frac{2}{\sqrt{1 - r}}\), when \(0 \lt r \lt 1\)",
       r"an ellipse whose eccentricity is \(\sqrt{\frac{2}{r + 1}}\), when \(r \gt 1\)"),
  ["D"],
  p(r"\(\frac{y^2}{1 + r} - \frac{x^2}{1 - r} = 1\)",
    r"If \(r \in (0, 1)\) then this curve is a hyperbola whose",
    r"\(e = \sqrt{1 + \frac{b^2}{a^2}} = \sqrt{1 + \frac{1 - r}{1 + r}} = \sqrt{\frac{2}{1 + r}}\)",
    r"If \(r \gt 1\) then this curve is an ellipse whose",
    r"\(e = \sqrt{1 - \frac{b^2}{a^2}} = \sqrt{1 - \left(\frac{r - 1}{r + 1}\right)} = \sqrt{\frac{2}{r + 1}}\)"))

q(14, "Integrals",
  p(r"If \(\displaystyle\int_0^x f(t)\,dt = x^2 + \int_x^1 t^2 f(t)\,dt\) then \(f'\left(\frac{1}{2}\right)\) is -"),
  opts(r"\(\frac{18}{25}\)", r"\(\frac{6}{25}\)", r"\(\frac{24}{25}\)", r"\(\frac{4}{5}\)"),
  ["C"],
  p(r"\(f(x) = 2x - x^2 f(x)\)",
    r"\(f(x) = \frac{2x}{1 + x^2}\), \(f\left(\frac{1}{2}\right) = \frac{1}{1 + (1/4)} = \frac{4}{5}\)",
    r"\(f'(x) = \frac{(1 + x^2)^2 - 2x(2x)}{(1 + x^2)^2} = 2\left[\frac{1 - x^2}{(1 + x^2)^2}\right]\)",
    r"\(f'\left(\frac{1}{2}\right) = \frac{2\left(1 - \frac{1}{4}\right)}{\left(1 + \frac{1}{4}\right)^2} = \frac{2(3/4)}{25/16} = \frac{24}{25}\)"),
  note="The printed working differentiates f(x) = 2x/(1 + x^2) directly; the numerator should be 2(1 + x^2) - 2x(2x) = 2(1 - x^2), which the printed final form shows.")

at(35)

q(15, "Determinants",
  p(r"Let \(A = \begin{bmatrix} 2 & b & 1 \\ b & b^2 + 1 & b \\ 1 & b & 2 \end{bmatrix}\) where \(b \gt 0\). Then the minimum value of \(\frac{\det(A)}{b}\) is -"),
  opts(r"\(\sqrt{3}\)", r"\(-2\sqrt{3}\)", r"\(-\sqrt{3}\)", r"\(2\sqrt{3}\)"),
  ["D"],
  p(r"\(\det(A) = 2(2b^2 + 2 - b^2) - b(2b - b) + 1(b^2 - b^2 - 1)\)",
    r"\(= 2(b^2 + 2) - b^2 - 1\)",
    r"\(= b^2 + 3\)",
    r"\(\frac{\det(A)}{b} = \frac{b^2 + 3}{b} = b + \frac{3}{b}\)",
    r"Minimum value \(= 2\sqrt{3}\)"))

q(16, "Trigonometric Functions",
  p(r"With the usual notation, in \(\triangle ABC\), if \(\angle A + \angle B = 120^\circ\), \(a = \sqrt{3} + 1\) and \(b = \sqrt{3} - 1\), then the ratio \(\angle A : \angle B\), is -"),
  opts(r"\(9 : 7\)", r"\(7 : 1\)", r"\(5 : 3\)", r"\(3 : 1\)"),
  ["B"],
  p(r"\(\frac{a}{b} = \frac{\sin A}{\sin B}\)",
    r"Let \(\angle B = \theta\), so \(\angle A = 120^\circ - \theta\) and \(\angle C = 60^\circ\).",
    r"\(\Rightarrow \frac{\sqrt{3} + 1}{\sqrt{3} - 1} = \frac{\sin(120^\circ - \theta)}{\sin\theta}\)",
    r"\(\Rightarrow \frac{\sqrt{3} + 1}{\sqrt{3} - 1} = \frac{\frac{\sqrt{3}}{2}\cos\theta + \frac{1}{2}\sin\theta}{\sin\theta}\)",
    r"\(\Rightarrow \frac{\sqrt{3} + 1}{\sqrt{3} - 1} - \frac{1}{2} = \frac{\sqrt{3}}{2}\cot\theta\)",
    r"\(\Rightarrow \frac{3 + 2\sqrt{3}}{2} = \frac{\sqrt{3}}{2}\cot\theta\)",
    r"\(\Rightarrow \cot\theta = \sqrt{3} + 2\)",
    r"\(\Rightarrow \tan\theta = \frac{1}{2 + \sqrt{3}} \times \frac{2 - \sqrt{3}}{2 - \sqrt{3}} = 2 - \sqrt{3}\)",
    r"\(\theta = 15^\circ\)",
    r"\(\therefore \angle A = 120^\circ - 15^\circ = 105^\circ\)",
    r"\(\therefore \frac{\angle A}{\angle B} = \frac{105}{15} = \frac{7}{1} = 7 : 1\)"),
  note="The printed solution figure labels the vertices inconsistently (A = 120 degrees, C = 60 degrees, B = theta); the working itself takes B = theta and A = 120 degrees - theta, which is what is written here.")

at(36)

q(17, "Complex Numbers and Quadratic Equations",
  p(r"The value of \(\lambda\) such that sum of the squares of the roots of the quadratic equation, \(x^2 + (3 - \lambda)x + 2 = \lambda\) has the least value is -"),
  opts(r"1", r"2", r"\(\frac{15}{8}\)", r"\(\frac{4}{9}\)"),
  ["B"],
  p(r"Sum of roots \(\alpha + \beta = -(3 - \lambda)\)",
    r"Product of roots \(\alpha\beta = 2 - \lambda\)",
    r"\(\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta\)",
    r"\(= (3 - \lambda)^2 - 2(2 - \lambda)\)",
    r"\(= 9 + \lambda^2 - 6\lambda - 4 + 2\lambda\)",
    r"\(= \lambda^2 - 4\lambda + 5\)",
    r"\(\alpha^2 + \beta^2\) is least then \(\lambda = -\frac{b}{2a}\)",
    r"\(\lambda = -\frac{-(4)}{2} = 2\)"))

q(18, "Three Dimensional Geometry",
  p(r"On which of the following lines lies the point of intersection of the line, \(\frac{x - 4}{2} = \frac{y - 5}{2} = \frac{z - 3}{1}\) and the plane, \(x + y + z = 2\) ?"),
  opts(r"\(\frac{x - 4}{1} = \frac{y - 5}{1} = \frac{z - 5}{-1}\)", r"\(\frac{x - 2}{2} = \frac{y - 3}{2} = \frac{z + 3}{3}\)",
       r"\(\frac{x - 1}{1} = \frac{y - 3}{2} = \frac{z + 4}{-5}\)", r"\(\frac{x + 3}{3} = \frac{4 - y}{3} = \frac{z + 1}{-2}\)"),
  ["C"],
  p(r"\(\frac{x - 4}{2} = \frac{y - 5}{2} = \frac{z - 3}{1} = \lambda\) (any point)",
    r"\(P(2\lambda + 4, 2\lambda + 5, \lambda + 3)\) lies on plane \(x + y + z = 2\)",
    r"\(\therefore 2\lambda + 4 + 2\lambda + 5 + \lambda + 3 = 2\)",
    r"\(\lambda = -2 \Rightarrow P(0, 1, 1)\)",
    r"Hence option (3) is correct"))

q(19, "Binomial Theorem",
  p(r"The positive value of \(\lambda\) for which the co-efficient of \(x^2\) in the expression \(x^2\left(\sqrt{x} + \frac{\lambda}{x^2}\right)^{10}\) is 720, is -"),
  opts(r"4", r"\(2\sqrt{2}\)", r"3", r"\(\sqrt{5}\)"),
  ["A"],
  p(r"\(T_{r+1} = {}^{10}C_r(\sqrt{x})^{10-r}\left(\frac{\lambda}{x^2}\right)^r = {}^{10}C_r \lambda^r x^{5 - \frac{r}{2} - 2r}\)",
    r"\(\Rightarrow 5 - \frac{r}{2} - 2r = 0 \Rightarrow r = 2\)",
    r"coefficient of \(x^2 \Rightarrow {}^{10}C_2 \lambda^2 = 720 \Rightarrow \lambda^2 = 16 \Rightarrow \lambda = \pm 4 \Rightarrow \lambda = 4\)"))

at(37)

q(20, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z = \left(\frac{\sqrt{3}}{2} + \frac{i}{2}\right)^5 + \left(\frac{\sqrt{3}}{2} - \frac{i}{2}\right)^5\). If \(R(z)\) and \(I(z)\) respectively denote the real and imaginary parts of z, then -"),
  opts(r"\(R(z) = -3\)", r"\(R(z) \lt 0\) and \(I(z) \gt 0\)", r"\(I(z) = 0\)", r"\(R(z) \gt 0\) and \(I(z) \gt 0\)"),
  ["C"],
  p(r"\(z = \left(\frac{\sqrt{3}}{2} + \frac{i}{2}\right)^5 + \left(\frac{\sqrt{3}}{2} - \frac{i}{2}\right)^5\)",
    r"\(z = \left(e^{i\frac{\pi}{6}}\right)^5 + \left(e^{-i\frac{\pi}{6}}\right)^5\)",
    r"\(z = e^{i\frac{5\pi}{6}} + e^{-i\frac{5\pi}{6}}\)",
    r"\(z = 2\cos\frac{5\pi}{6}\)",
    r"\(z = 2\left(-\frac{\sqrt{3}}{2}\right) = -\sqrt{3}\)",
    r"It means \(\text{Im}(z) = 0\)"))

q(21, "Determinants",
  p(r"The number of values of \(\theta \in (0, \pi)\) for which the system of linear equations",
    r"\(x + 3y + 7z = 0\)",
    r"\(-x + 4y + 7z = 0\)",
    r"\((\sin 3\theta)x + (\cos 2\theta)y + 2z = 0\)",
    r"has a non-trivial solution, is -"),
  opts(r"two", r"one", r"four", r"three"),
  ["A"],
  p(r"For non trivial solution \(\Delta = 0\)",
    r"\(\Rightarrow \begin{vmatrix} 1 & 3 & 7 \\ -1 & 4 & 7 \\ \sin 3\theta & \cos 2\theta & 2 \end{vmatrix} = 0\)",
    r"\(\Rightarrow 4\sin^3\theta + 4\sin^2\theta - 3\sin\theta = 0\)",
    r"\(\Rightarrow \sin\theta = 0\) or \(\sin\theta = \frac{1}{2}\) or \(\sin\theta = -\frac{3}{2}\)",
    r"For \(\theta \in (0, \pi)\)",
    r"\(\theta = \frac{\pi}{6}\) and \(\theta = \frac{5\pi}{6}\) are satisfy the equation",
    r"Number of values of \(\theta = 2\)"))

at(38)

q(22, "Differential Equations",
  p(r"The curve amongst the family of curves represented by the differential equation, \((x^2 - y^2)dx + 2xy\,dy = 0\) which passes through \((1, 1)\) is"),
  opts(r"a circle with centre on the y-axis", r"an ellipse with major axis along the y-axis",
       r"a circle with centre on the x-axis", r"a hyperbola with transverse axis along the x-axis"),
  ["C"],
  p(r"\((x^2 - y^2)dx + 2xy\,dy = 0\)",
    r"\(\frac{dy}{dx} = \frac{-(x^2 - y^2)}{2xy}\)",
    r"Put \(y = vx\)",
    r"\(\frac{dy}{dx} = v + x\frac{dv}{dx}\)",
    r"\(\Rightarrow v + x\frac{dv}{dx} = \frac{-(x^2 - v^2x^2)}{2x(vx)}\)",
    r"\(\Rightarrow v + x\frac{dv}{dx} = \frac{-1 + v^2}{2v}\)",
    r"\(\Rightarrow x\frac{dv}{dx} = \frac{-1 + v^2}{2v} - v\)",
    r"\(\Rightarrow x\frac{dv}{dx} = \frac{-1 - v^2}{2v}\)",
    r"\(\Rightarrow \int \frac{2v\,dv}{1 + v^2} = -\int \frac{dx}{x}\)",
    r"\(\Rightarrow \log(1 + v^2) = -\log x + \log C\)",
    r"\(\Rightarrow 1 + \frac{y^2}{x^2} = \frac{C}{x}\)",
    r"\(\Rightarrow x^2 + y^2 = Cx\)",
    r"it passes through \((1, 1)\)",
    r"\(\therefore C = 2\)",
    r"\(\therefore\) Curve \(x^2 + y^2 - 2x = 0\)"),
  note="The printed working writes the right-hand integral as dy/x; it should be dx/x. This does not change the answer.")

q(23, "Continuity and Differentiability",
  p(r"Let \(f : (-1, 1) \to R\) be a function defined by \(f(x) = \max\left\{|x|, -\sqrt{1 - x^2}\right\}\). If K be the set of all points at which f is not differentiable, then K has exactly -"),
  opts(r"one element", r"three elements", r"five elements", r"two elements"),
  ["B"],
  p(r"\(x \in (-1, 1)\)",
    img(23, 38, (180, 1105, 520, 1310), "graph of the curves y equals minus the square root of 1 minus x squared (a lower semicircular arc through (-1, 0), (0, -1) and (1, 0)) and y equals minus the modulus of x (two lines meeting at the origin), with the upper envelope of the two hatched along the lines from the origin and along the arc near x equals minus 1 and x equals 1"),
    r"three points"),
  status="NEEDS_REVIEW",
  note="The question as printed takes the maximum of |x| and -sqrt(1 - x^2). Since |x| is never below -sqrt(1 - x^2), that maximum is |x|, which is not differentiable only at 0 (one element). The solution instead graphs y = -|x| with y = -sqrt(1 - x^2) and finds three points (0 and the two points where the line meets the arc), giving the printed answer [2]. The question text and its solution disagree.")

at(39)

q(24, "Sets",
  p(r"Consider the following three statements :",
    r"P : 5 is a prime number",
    r"Q : 7 is a factor of 192",
    r"R : L.C.M. of 5 and 7 is 35",
    r"Then the truth value of which one of the following statements is true ?"),
  opts(r"\((P \wedge Q) \vee (\sim R)\)", r"\(P \vee (\sim Q \wedge R)\)", r"\((\sim P) \wedge (\sim Q \wedge R)\)", r"\((\sim P) \vee (Q \wedge R)\)"),
  ["B"],
  p(r"P is true",
    r"Q is false",
    r"R is true",
    r"by option",
    r"\(P \vee (\sim Q \wedge R)\)",
    r"\(= T \vee (T \wedge T)\)",
    r"\(= T\)"))

q(25, "Differential Equations",
  p(r"Let f be a differentiable function such that \(f'(x) = 7 - \frac{3}{4}\frac{f(x)}{x}\), \((x \gt 0)\) and \(f(1) \neq 4\). Then \(\displaystyle\lim_{x \to 0^+} x f\left(\frac{1}{x}\right)\)"),
  opts(r"does not exist", r"exists and equals \(\frac{4}{7}\)", r"exists and equals 4", r"exists and equals 0"),
  ["C"],
  p(r"\(f'(x) = 7 - \frac{3}{4}\frac{f(x)}{x}\ (x \gt 0)\)",
    r"Given \(f(1) \neq 4\), \(\displaystyle\lim_{x \to 0+} x + \left(\frac{1}{x}\right) = 7\)",
    r"\(\Rightarrow \frac{dy}{dx} + \frac{3}{4}\frac{y}{x} = 7\) (linear diff. equation)",
    r"I.F. \(= e^{\int \frac{3}{4x}dx} = e^{\frac{3}{4}\log|x|} = x^{3/4}\)",
    r"\(yx^{3/4} = \int 7 \cdot x^{3/4}dx\)",
    r"\(\Rightarrow yx^{3/4} = 7\frac{x^{7/4}}{(7/4)} + C\)",
    r"\(\Rightarrow f(x) = y = 4x + Cx^{-3/4}\)",
    r"\(\Rightarrow f\left(\frac{1}{x}\right) = \frac{4}{x} + Cx^{3/4}\)",
    r"\(\displaystyle\lim_{x \to 0^+} x f\left(\frac{1}{x}\right) = \lim_{x \to 0^+} (4 + C \cdot x^{7/4}) = 4\)"),
  note="The line 'Given f(1) not equal to 4, lim x + (1/x) = 7' in the printed working is garbled and unnecessary for the solution; it is kept as printed. The answer is unaffected.")

at(40)

q(26, "Vector Algebra",
  p(r"If \(\vec{\alpha} = (\lambda - 2)\vec{a} + \vec{b}\) and \(\vec{\beta} = (4\lambda - 2)\vec{a} + 3\vec{b}\) be two given vectors where vectors \(\vec{a}\) and \(\vec{b}\) are non-collinear. The value of \(\lambda\) for which vectors \(\vec{\alpha}\) and \(\vec{\beta}\) are collinear, is -"),
  opts(r"4", r"3", r"\(-3\)", r"\(-4\)"),
  ["D"],
  p(r"\(\vec{\alpha} = \mu\vec{\beta}\)",
    r"\((\lambda - 2)\vec{a} + \vec{b} = \mu[(4\lambda - 2)\vec{a} + 3\vec{b}]\)",
    r"\(\lambda - 2 = \mu(4\lambda - 2)\)",
    r"\(\Rightarrow 1 = 3\mu\)",
    r"\(\Rightarrow \mu = \frac{1}{3}\)",
    r"\(\Rightarrow \lambda - 2 = \frac{1}{3}(4\lambda - 2)\)",
    r"\(\Rightarrow 3\lambda - 6 = 4\lambda - 2\)",
    r"\(\Rightarrow -\lambda = 4\)"))

q(27, "Three Dimensional Geometry",
  p(r"The plane which bisects the line segment joining the points \((-3, -3, 4)\) and \((3, 7, 6)\) at right angles, passes through which one of the following points ?"),
  opts(r"\((2, 1, 3)\)", r"\((4, -1, 2)\)", r"\((4, 1, -2)\)", r"\((-2, 3, 5)\)"),
  ["C"],
  p(r"Mid point of AB \((0, 2, 5)\), where \(A(-3, -3, 4)\) and \(B(3, 7, 6)\).",
    r"Equation of plane: the plane passes through \(P(0, 2, 5)\) with normal \(\vec{n} = 3\hat{i} + 5\hat{j} + \hat{k}\) (along AB)",
    r"\(3(x - 0) + 5(y - 2) + 1(z - 5) = 0\)",
    r"\(\Rightarrow 3x + 5y + z = 15\)",
    r"Hence option (3) satisfy the equation of plane"))

q(28, "Conic Sections",
  p(r"If the area of an equilateral triangle inscribed in the circle \(x^2 + y^2 + 10x + 12y + c = 0\) is \(27\sqrt{3}\) sq units then c is equal to"),
  opts(r"20", r"25", r"\(-25\)", r"13"),
  ["B"],
  p(r"\(C(-5, -6)\)",
    r"\(r = \sqrt{25 + 36 - c}\)",
    img(28, 41, (180, 175, 420, 425), "circle with centre (-5, -6) and an inscribed equilateral triangle; a right triangle is drawn from the left vertex of the triangle to the centre, with radius r as hypotenuse, angle 30 degrees at the vertex and the horizontal half-side x along the base"),
    r"\(\cos 30^\circ = \frac{x}{r}\)",
    r"\(\frac{\sqrt{3}}{2} = \frac{x}{r}\)",
    r"\(\Rightarrow x = \frac{\sqrt{3}\,r}{2}\)",
    r"side of triangle \(= \sqrt{3}\,r\)",
    r"Area \(= \frac{\sqrt{3}}{4}(\sqrt{3}\,r)^2\)",
    r"\(\frac{3\sqrt{3}}{4}r^2 = 27\sqrt{3}\)",
    r"\(\Rightarrow r^2 = 36\)",
    r"\(\Rightarrow 25 + 36 - c = 36\)",
    r"\(\Rightarrow c = 25\)"))

at(41)

q(29, "Integrals",
  p(r"If \(\displaystyle\int x^5 \cdot e^{-4x^3}dx = \frac{1}{48}e^{-4x^3}f(x) + C\), where C is a constant of integration, then \(f(x)\) is equal to -"),
  opts(r"\(-2x^3 - 1\)", r"\(-2x^3 + 1\)", r"\(4x^3 + 1\)", r"\(-4x^3 - 1\)"),
  ["D"],
  p(r"\(\int x^5 \cdot e^{-4x^3}dx = \int x^3 \cdot x^2 e^{-4x^3}dx\)",
    r"Let \(4x^3 = t\)",
    r"\(12x^2\,dx = dt\)",
    r"\(= \int \frac{t}{4} \cdot \frac{1}{12}e^{-t}\,dt = \frac{1}{48}\int \underset{\text{I}}{t} \cdot \underset{\text{II}}{e^{-t}}\,dt\)",
    r"\(= \frac{1}{48}\left[\int -t \cdot e^{-t} + \int e^{-t}dt\right]\) (integration by part) \(= \frac{1}{48}(-te^{-t} - e^{-t})\)",
    r"\(= -\frac{1}{48}e^{-t}(t + 1) = -\frac{1}{48}e^{-4x^3}(4x^3 + 1)\)",
    r"\(\because f(x) = -(4x^3 + 1) = -4x^3 - 1\)"),
  note="The printed working has sign slips in the integration by parts step, so the intermediate lines do not follow exactly, but the final result and the printed answer are correct.")

at(42)

q(30, "Application of Derivatives",
  p(r"A helicopter is flying along the curve given by \(y - x^{3/2} = 7\), \((x \geq 0)\). A soldier positioned at the point \(\left(\frac{1}{2}, 7\right)\) wants to shoot down the helicopter when it is nearest to him. Then this nearest distance is -"),
  opts(r"\(\frac{1}{6}\sqrt{\frac{7}{3}}\)", r"\(\frac{\sqrt{5}}{6}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{3}\sqrt{\frac{7}{3}}\)"),
  ["A"],
  p(r"\(y - x^{3/2} = 7\ (x \geq 0)\)",
    r"\(\frac{dy}{dx} = \frac{3}{2}x^{1/2}\)",
    r"\(\left(\frac{3}{2}\sqrt{x}\right)\left(\frac{7 - y}{\frac{1}{2} - x}\right) = -1\)",
    img(30, 42, (180, 512, 440, 760), "a curve rising to the right with a tangent line drawn at the point B(x, y) and the normal to the curve at B drawn at right angles to the tangent"),
    r"\(\frac{3}{2}x^2 = \frac{1}{2} - x\)",
    r"\((x + 1)(3x - 1) = 0\)",
    r"\(x = -1\) (rejected)",
    r"\(x = \frac{1}{3}\)",
    r"\(y = 7 + x^{3/2} = 7 + \left(\frac{1}{3}\right)^{3/2}\)",
    r"\(\ell_{AB} = \sqrt{\left(\frac{1}{2} - \frac{1}{3}\right)^2 + \left(\frac{1}{3}\right)^3}\)",
    r"\(= \sqrt{\frac{7}{108}} = \frac{1}{6}\sqrt{\frac{7}{3}}\)"))

paper.save()
