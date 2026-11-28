"""31 Jan 2024 Shift 1, Maths (Q61-Q90), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-31-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(19)

q(61, "Differential Equations",
  p(r"The solution curve of the differential equation \(y\frac{dx}{dy} = x(\log_e x - \log_e y + 1)\), \(x \gt 0, y \gt 0\) passing through the point \((e, 1)\) is"),
  opts(r"\(\left|\log_e \frac{x}{y}\right| = y\)",
       r"\(\left|\log_e \frac{y}{x}\right| = x\)",
       r"\(\left|\log_e \frac{y}{x}\right| = y^2\)",
       r"\(2\left|\log_e \frac{x}{y}\right| = y + 1\)"),
  ["A"],
  p(r"\(y\frac{dx}{dy} = x(\log_e x - \log_e y + 1)\)",
    r"\(\frac{dx}{dy} = \frac{x}{y}\left(\log_e \frac{x}{y} + 1\right)\)",
    r"Let \(x = vy\)",
    r"\(\frac{dx}{dy} = v + y\frac{dv}{dy}\)",
    r"\(\Rightarrow v + y\frac{dv}{dy} = v\log_e v + v\)",
    r"\(\Rightarrow y\frac{dv}{dy} = v\log_e v\)",
    r"\(\Rightarrow \int \frac{dv}{v\log_e v} = \int \frac{dy}{y}\)",
    r"\(\Rightarrow \log_e(\log_e v) = \log_e y + \log_e c\)",
    r"\(\Rightarrow |\log_e v| = yc\)",
    r"\(\Rightarrow \left|\log_e\left(\frac{x}{y}\right)\right| = yc\)",
    r"It passes through \((e, 1)\)",
    r"\(\Rightarrow \log_e e = c \Rightarrow c = 1\)",
    r"\(\Rightarrow y = \left|\log_e\left(\frac{x}{y}\right)\right|\)"))

at(20)

q(62, "Complex Numbers and Quadratic Equations",
  p(r"For \(0 \lt c \lt b \lt a\), let \((a + b - 2c)x^2 + (b + c - 2a)x + (c + a - 2b) = 0\) and \(\alpha \ne 1\) be one of its root. Then, among the two statements",
    r"(I) If \(\alpha \in (-1, 0)\), then b cannot be the geometric mean of a and c",
    r"(II) If \(\alpha \in (0, 1)\), then b may be the geometric mean of a and c"),
  opts("Only (I) is true", "Only (II) is true", "Neither (I) nor (II) is true", "Both (I) and (II) are true"),
  ["D"],
  p(r"\(f(x) = (a + b - 2c)x^2 + (b + c - 2a)x + (c + a - 2b)\)",
    r"Clearly \(f(1) = 0 \Rightarrow x = 1\) is a root.",
    r"Coefficient of \(x^2 = a + b - 2c = (a - c) + (b - c) \gt 0\).",
    img(62, 20, (183, 362, 500, 482), "two upward parabolas through x = 1: one with the other root alpha between 0 and 1, the other with alpha between -1 and 0"),
    r"For I, if \(\alpha \in (-1, 0) \Rightarrow f(-1)f(0) \lt 0\)",
    r"\(\Rightarrow 2(2a - b - c)(c + a - 2b) \lt 0\)",
    r"\(\Rightarrow c + a - 2b \lt 0\) as \(2a - b - c \gt 0\)",
    r"\(\Rightarrow \frac{c + a}{2} \lt b \Rightarrow\) A.M. of a and c is less than b.",
    r"Hence b cannot be G.M. of a and c",
    r"For II, if \(\alpha \in (0, 1) \Rightarrow f(0)f(1^-) \lt 0\)",
    r"\(\Rightarrow c + a - 2b \gt 0\) as \(f(1^-) \lt 0\)",
    r"\(\Rightarrow \frac{c + a}{2} \gt b \Rightarrow\) b can be G.M. of a and c."))

q(63, "Determinants",
  p(r"If \(f(x) = \begin{vmatrix} x^3 & 2x^2 + 1 & 1 + 3x \\ 3x^2 + 2 & 2x & x^3 + 6 \\ x^3 - x & 4 & x^2 - 2 \end{vmatrix}\) for all \(x \in \mathbb{R}\), then \(2f(0) + f'(0)\) is equal to"),
  opts("24", "42", "48", "18"),
  ["B"],
  p(r"\[f'(x) = \begin{vmatrix} 3x^2 & 2x^2 + 1 & 1 + 3x \\ 6x & 2x & x^3 + 6 \\ 3x^2 - 1 & 4 & x^2 - 2 \end{vmatrix} + \begin{vmatrix} x^3 & 4x & 1 + 3x \\ 3x^2 + 2 & 2 & x^3 + 6 \\ x^3 - x & 0 & x^2 - 2 \end{vmatrix} + \begin{vmatrix} x^3 & 2x^2 + 1 & 3 \\ 3x^2 + 2 & 2x & 3x^2 \\ x^3 - x & 4 & 2x \end{vmatrix}\]",
    r"\[f'(0) = \begin{vmatrix} 0 & 1 & 1 \\ 0 & 0 & 6 \\ -1 & 4 & -2 \end{vmatrix} + \begin{vmatrix} 0 & 0 & 1 \\ 2 & 2 & 6 \\ 0 & 0 & -2 \end{vmatrix} + \begin{vmatrix} 0 & 1 & 3 \\ 2 & 0 & 0 \\ 0 & 4 & 0 \end{vmatrix}\]",
    r"\(f'(0) = -6 + 0 + 24\)",
    r"\(f'(0) = 18\)",
    r"\[f(0) = \begin{vmatrix} 0 & 1 & 1 \\ 2 & 0 & 6 \\ 0 & 4 & -2 \end{vmatrix}\]",
    r"\(f(0) = 12\)",
    r"\(2f(0) + f'(0) = 24 + 18 = 42\)"),
  note="Solution corrected: the three determinants in f'(0) are -6, 0 and 24 (source printed 6 + 0 + 12); total 18 unchanged")

at(21)

q(64, "Limits and Derivatives",
  p(r"\(\lim\limits_{x \to 0} \frac{e^{2|\sin x|} - 2|\sin x| - 1}{x^2}\)"),
  opts("Is equal to −1", "Is equal to 2", "Is equal to 1", "Does not exist"),
  ["B"],
  p(r"\(\lim\limits_{x \to 0} \frac{e^{2|\sin x|} - 2|\sin x| - 1}{x^2}\)",
    r"Since, it is an even function",
    r"\(\Rightarrow\) LHL = RHL",
    r"\(\text{RHL} = \lim\limits_{x \to 0^+} \frac{e^{2\sin x} - 2\sin x - 1}{x^2}\)",
    r"\(= \lim\limits_{x \to 0^+} \frac{e^{2\sin x}(2\cos x) - 2\cos x}{2x}\)",
    r"\(= \lim\limits_{x \to 0^+} \left(\frac{e^{2\sin x} - 1}{2\sin x}\right)\left(\frac{2\sin x}{x}\right)\cos x\)",
    r"\(= 1 \times 2 \times 1 = 2\)"))

q(65, "Relations and Functions",
  p(r"If \(f(x) = \frac{4x + 3}{6x - 4}, x \ne \frac{2}{3}\) and \((f \circ f)(x) = g(x)\), where \(g : \mathbb{R} - \left\lbrace \frac{2}{3} \right\rbrace \to \mathbb{R} - \left\lbrace \frac{2}{3} \right\rbrace\), then \((g \circ g \circ g)(4)\) is equal to"),
  opts(r"\(\frac{19}{20}\)", "4", r"\(-\frac{19}{20}\)", "−4"),
  ["B"],
  p(r"Given \(f(x) = \frac{4x + 3}{6x - 4}, x \ne \frac{2}{3}\) and \(g(x) = (f \circ f)(x)\)",
    r"\[= \frac{4\left(\frac{4x + 3}{6x - 4}\right) + 3}{6\left(\frac{4x + 3}{6x - 4}\right) - 4} = \frac{16x + 12 + 18x - 12}{24x + 18 - 24x + 16} = \frac{34x}{34} = x\]",
    r"\(\therefore (g \circ g \circ g)(x) = x\)",
    r"\(\Rightarrow (g \circ g \circ g)(4) = 4\)"))

q(66, "Inverse Trigonometric Functions",
  p(r"For \(\alpha, \beta, \gamma \ne 0\), if \(\sin^{-1}\alpha + \sin^{-1}\beta + \sin^{-1}\gamma = \pi\) and \((\alpha + \beta + \gamma)(\alpha - \gamma + \beta) = 3\alpha\beta\), then \(\gamma\) equals"),
  opts(r"\(\sqrt{3}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{\sqrt{3} - 1}{2\sqrt{2}}\)", r"\(\frac{1}{\sqrt{2}}\)"),
  ["B"],
  p(r"Let \(\sin^{-1}\alpha = A\), \(\sin^{-1}\beta = B\) and \(\sin^{-1}\gamma = C\)",
    r"\(\therefore A + B + C = \pi\)",
    r"Also, \((\alpha + \beta + \gamma)(\alpha - \gamma + \beta) = 3\alpha\beta\)",
    r"\(\Rightarrow (\alpha + \beta)^2 - \gamma^2 = 3\alpha\beta\)",
    r"\(\Rightarrow \alpha^2 + \beta^2 - \gamma^2 = \alpha\beta\)",
    r"\(\Rightarrow \frac{\alpha^2 + \beta^2 - \gamma^2}{2\alpha\beta} = \frac{1}{2}\)",
    r"\(\Rightarrow \cos C = \frac{1}{2} \Rightarrow C = 60^\circ\)",
    r"\(\therefore \sin C = \frac{\sqrt{3}}{2} = \gamma\)"))

at(22)

q(67, "Application of Integrals",
  p(r"The area of the region \(\left\lbrace (x, y) : y^2 \le 4x, x \lt 4, \frac{xy(x - 1)(x - 2)}{(x - 3)(x - 4)} \gt 0, x \ne 3 \right\rbrace\) is"),
  opts(r"\(\frac{8}{3}\)", r"\(\frac{32}{3}\)", r"\(\frac{16}{3}\)", r"\(\frac{64}{3}\)"),
  ["B"],
  p(r"<strong>Case I:</strong> When \(y \lt 0\)",
    r"Then \(\frac{xy(x - 1)(x - 2)}{(x - 3)(x - 4)} \gt 0\)",
    r"\(\frac{x(x - 1)(x - 2)}{(x - 3)(x - 4)} \lt 0\)",
    r"Sign scheme: \(-\) before 0, \(+\) on \((0, 1)\), \(-\) on \((1, 2)\), \(+\) on \((2, 3)\), \(-\) on \((3, 4)\), \(+\) after 4",
    r"\(x \in (1, 2) \cup (3, 4)\)",
    r"<strong>Case II:</strong> \(y \gt 0\)",
    r"\(\frac{x(x - 1)(x - 2)}{(x - 3)(x - 4)} \gt 0\)",
    r"\(x \in (0, 1) \cup (2, 3)\)",
    r"Required region",
    img(67, 22, (183, 943, 352, 1085), "parabola y^2 = 4x up to x = 4 with strips shaded above the x-axis on (0,1) and (2,3) and below on (1,2) and (3,4)"),
    r"So, required area \(= \int_0^4 \sqrt{4x}\,dx = \left(2\left(x^{3/2}\right)\frac{2}{3}\right)_0^4 = \frac{4}{3}(4 \times 2 - 0) = \frac{32}{3}\)"))

q(68, "Straight Lines",
  p(r"Let \(\alpha, \beta, \gamma, \delta \in \mathbb{Z}\) and let \(A(\alpha, \beta)\), \(B(1, 0)\), \(C(\gamma, \delta)\) and \(D(1, 2)\) be the vertices of a parallelogram ABCD. If \(AB = \sqrt{10}\) and the points A and C lie on the line \(3y = 2x + 1\), then \(2(\alpha + \beta + \gamma + \delta)\) is equal to"),
  opts("10", "8", "12", "5"),
  ["B"],
  p(r"ABCD is a parallelogram so mid-point of AC = mid-point of BD",
    r"\(\Rightarrow \left(\frac{\alpha + \gamma}{2}, \frac{\beta + \delta}{2}\right) = \left(\frac{1 + 1}{2}, \frac{0 + 2}{2}\right)\)",
    r"\(\Rightarrow \left(\frac{\alpha + \gamma}{2}, \frac{\beta + \delta}{2}\right) = (1, 1)\)",
    r"\(\Rightarrow \alpha + \gamma = 2\) and \(\beta + \delta = 2\)",
    r"So, \(2(\alpha + \beta + \gamma + \delta) = 2(2 + 2) = 8\)"))

at(23)

q(69, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\frac{dy}{dx} = \frac{(\tan x) + y}{\sin x(\sec x - \sin x \tan x)}, x \in \left(0, \frac{\pi}{2}\right)\) satisfying the condition \(y\left(\frac{\pi}{4}\right) = 2\). Then \(y\left(\frac{\pi}{3}\right)\) is"),
  opts(r"\(\sqrt{3}(2 + \log_e 3)\)", r"\(\sqrt{3}(1 + 2\log_e 3)\)",
       r"\(\frac{\sqrt{3}}{2}(2 + \log_e 3)\)", r"\(\sqrt{3}(2 + \log_e \sqrt{3})\)"),
  ["D"],
  p(r"\(\frac{dy}{dx} = \frac{\tan x}{\sin x(\sec x - \sin x \tan x)} + \frac{y}{\sin x(\sec x - \sin x \tan x)}\)",
    r"\(\frac{dy}{dx} = \frac{1}{\cos x(\sec x - \sin x \tan x)} + \frac{y}{\sin x(\sec x - \sin^2 x \sec x)}\)",
    r"\(\frac{dy}{dx} = \frac{1}{1 - \sin^2 x} + \frac{y}{\sin x \sec x(1 - \sin^2 x)}\)",
    r"\(\frac{dy}{dx} = \frac{1}{\cos^2 x} + \frac{y}{\sin x \cos x}\)",
    r"\(\frac{dy}{dx} - y(\sec x \,\text{cosec}\, x) = \sec^2 x\)",
    r"\(\text{I.F.} = e^{-\int \frac{1}{\sin x \cos x}dx} = e^{-2\int \text{cosec}\, 2x\, dx} = e^{-\ln \tan x} = \frac{1}{\tan x} = \cot x\)",
    r"\(\therefore y \cot x = \int \frac{1}{\cos^2 x} \cdot \cot x\, dx\)",
    r"\(y \cot x = \int \frac{1}{\sin x \cos x}dx\)",
    r"\(y \cot x = 2\int \text{cosec}\, 2x\, dx\)",
    r"\(y \cot x = \ln \tan x + c\) ...(i)",
    r"\(y\left(\frac{\pi}{4}\right) = 2\)",
    r"\(\therefore 2\cot \frac{\pi}{4} = \ln \tan \frac{\pi}{4} + c\)",
    r"\(2 = 0 + c \Rightarrow c = 2\)",
    r"\(\therefore y \cot x = \ln \tan x + 2\) (from i)",
    r"Put \(x = \frac{\pi}{3}\)",
    r"\(y \cot\left(\frac{\pi}{3}\right) = \ln \tan \frac{\pi}{3} + 2\)",
    r"\(y \frac{1}{\sqrt{3}} = \ln \sqrt{3} + 2\)",
    r"\(y = \sqrt{3}\left[\ln(\sqrt{3}) + 2\right]\)",
    r"Option (4) is correct"))

at(24)

q(70, "Continuity and Differentiability",
  p(r"Let \(g(x)\) be a linear function and \(f(x) = \begin{cases} g(x), & x \le 0 \\ \left(\frac{1 + x}{2 + x}\right)^{\frac{1}{x}}, & x \gt 0 \end{cases}\), is continuous at \(x = 0\). If \(f'(1) = f(-1)\), then the value \(g(3)\) is"),
  opts(r"\(\log_e\left(\frac{4}{9}\right) - 1\)", r"\(\log_e\left(\frac{4}{9e^{1/3}}\right)\)",
       r"\(\frac{1}{3}\log_e\left(\frac{4}{9}\right) + 1\)", r"\(\frac{1}{3}\log_e\left(\frac{4}{9e^{1/3}}\right)\)"),
  ["B"],
  p(r"Let \(g(x) = ax + b\); \(f(x)\) is continuous at \(x = 0\)",
    r"\(\therefore \lim\limits_{x \to 0^+}\left(\frac{1 + x}{2 + x}\right)^{\frac{1}{x}} = \left(\frac{1}{2}\right)^\infty = 0\)",
    r"\(\lim\limits_{x \to 0^-} g(x) = \lim\limits_{x \to 0^-} (ax + b) = b\)",
    r"So, \(b = 0\)",
    r"Now, \(f(x) = \left(\frac{1 + x}{2 + x}\right)^{\frac{1}{x}}\)",
    r"\(\ln f(x) = \frac{1}{x}[\ln(1 + x) - \ln(2 + x)]\)",
    r"\(\frac{1}{f(x)} \cdot f'(x) = \frac{x\left[\frac{1}{1 + x} - \frac{1}{2 + x}\right] - \ln\left(\frac{1 + x}{2 + x}\right)}{x^2}\)",
    r"\(f'(1) = f(1)\left[\frac{\left(\frac{1}{2} - \frac{1}{3}\right) - \ln\left(\frac{2}{3}\right)}{1}\right]\)",
    r"\(f'(1) = \frac{2}{3}\left[\frac{1}{6} - \ln \frac{2}{3}\right]\) ...(1)",
    r"Also \(f(-1) = a(-1) + b\)",
    r"\(f(-1) = -a\) ...(2)",
    r"\(\therefore\) from (1) and (2)",
    r"\(-a = \frac{1}{9} - \frac{2}{3}\ln \frac{2}{3}\)",
    r"\(a = \frac{2}{3}\ln\left(\frac{2}{3}\right) - \frac{1}{9}\)",
    r"\(\therefore g(x) = ax\)",
    r"\(g(3) = 3\left(\frac{2}{3}\ln\left(\frac{2}{3}\right) - \frac{1}{9}\right) = 2\ln\left(\frac{2}{3}\right) - \frac{1}{3}\)",
    r"\(g(3) = \ln \frac{4}{9} - \frac{1}{3} = \ln \frac{4}{9} - \ln e^{1/3} = \ln\left(\frac{4}{9e^{1/3}}\right)\)",
    r"\(g(3) = \log_e\left(\frac{4}{9e^{1/3}}\right)\)",
    r"Option (2) is correct"))

at(25)

q(71, "Three Dimensional Geometry",
  p(r"The distance of the point \(Q(0, 2, -2)\) from the line passing through the point \(P(5, -4, 3)\) and perpendicular to the lines \(\vec{r} = (-3\hat{i} + 2\hat{k}) + \lambda(2\hat{i} + 3\hat{j} + 5\hat{k}), \lambda \in \mathbb{R}\) and \(\vec{r} = (\hat{i} - 2\hat{j} + \hat{k}) + \mu(-\hat{i} + 3\hat{j} + 2\hat{k}), \mu \in \mathbb{R}\) is:"),
  opts(r"\(\sqrt{20}\)", r"\(\sqrt{54}\)", r"\(\sqrt{86}\)", r"\(\sqrt{74}\)"),
  ["D"],
  p(r"\[\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 2 & 3 & 5 \\ -1 & 3 & 2 \end{vmatrix} = \hat{i}(6 - 15) - \hat{j}(4 + 5) + \hat{k}(6 + 3) = -9\hat{i} - 9\hat{j} + 9\hat{k}\]",
    r"Required line",
    r"\(\frac{x - 5}{1} = \frac{y + 4}{1} = \frac{z - 3}{-1} = \lambda\)",
    r"\(\Rightarrow x = \lambda + 5, y = \lambda - 4, z = -\lambda + 3\)",
    img(71, 25, (183, 860, 480, 997), "Q(0, 2, -2) with perpendicular of length d to the line through P(5, -4, 3) meeting it at R(lambda + 5, lambda - 4, -lambda + 3)"),
    r"\(\overrightarrow{QR} \cdot \vec{l} = (\lambda + 5)1 + (\lambda - 6)1 + (3 - \lambda + 2)(-1) = 0\)",
    r"\(\Rightarrow \lambda = 2\)",
    r"\(R = (7, -2, 1)\)",
    r"\(QR = \sqrt{49 + 16 + 9} = \sqrt{74}\)"))

q(72, "Conic Sections",
  p(r"If the foci of a hyperbola are same as that of the ellipse \(\frac{x^2}{9} + \frac{y^2}{25} = 1\) and the eccentricity of the hyperbola is \(\frac{15}{8}\) times the eccentricity of the ellipse, then the smaller focal distance of the point \(\left(\sqrt{2}, \frac{14}{3}\sqrt{\frac{2}{5}}\right)\) on the hyperbola, is equal to"),
  opts(r"\(7\sqrt{\frac{2}{5}} + \frac{8}{3}\)", r"\(14\sqrt{\frac{2}{5}} - \frac{4}{3}\)",
       r"\(7\sqrt{\frac{2}{5}} - \frac{8}{3}\)", r"\(14\sqrt{\frac{2}{5}} - \frac{16}{3}\)"),
  ["C"],
  p(r"Foci of hyperbola is same as that of ellipse \(\frac{x^2}{9} + \frac{y^2}{25} = 1\)",
    r"\(a_1 = 3, b_1 = 5\)",
    r"foci \(= (0, \pm b_1 e_1)\), \(e_1 = \sqrt{1 - \frac{a_1^2}{b_1^2}} = \sqrt{1 - \frac{9}{25}} = \frac{4}{5}\)",
    r"foci \(= \left(0, \pm 5 \cdot \frac{4}{5}\right) = (0, \pm 4)\)",
    r"Take eccentricity of hyperbola \(= e_2\)",
    r"\(e_2 = \frac{15}{8} \times e_1 = \frac{15}{8} \times \frac{4}{5} = \frac{3}{2}\)",
    r"foci of hyperbola \((0, \pm b_2 e_2) = (0, \pm 4)\)",
    r"\(b_2 \cdot \frac{3}{2} = 4 \Rightarrow b_2 = \frac{8}{3}\)",
    r"\(e_2 = \sqrt{1 + \frac{a_2^2}{b_2^2}} = \sqrt{1 + \frac{9a_2^2}{64}} = \sqrt{\frac{64 + 9a_2^2}{64}}\)",
    r"\(\frac{9}{4} = \frac{64 + 9a_2^2}{64}\)",
    r"\(144 - 64 = 9a_2^2 \Rightarrow a_2^2 = \frac{80}{9}\)",
    r"Now, smaller focal distance between \(\left(\sqrt{2}, \frac{14}{3}\sqrt{\frac{2}{5}}\right)\) and \((0, 4)\)",
    r"\[\sqrt{2 + \left(\frac{14}{3}\sqrt{\frac{2}{5}} - 4\right)^2} = \sqrt{\frac{1202}{45} - \frac{112}{3}\sqrt{\frac{2}{5}}}\]",
    r"Which is \(7\sqrt{\frac{2}{5}} - \frac{8}{3}\)"),
  note="Solution corrected: cross term is (112/3)sqrt(2/5), source printed 28/3")

at(26)

q(73, "Complex Numbers and Quadratic Equations",
  p(r"Let a be the sum of all coefficients in the expansion of \((1 - 2x + 2x^2)^{2023}(3 - 4x^2 + 2x^3)^{2024}\) and \(b = \lim\limits_{x \to 0}\left(\frac{\int_0^x \frac{\log(1 + t)}{t^{2024} + 1}dt}{x^2}\right)\). If the equations \(cx^2 + dx + e = 0\) and \(2bx^2 + ax + 4 = 0\) have a common root, where \(c, d, e \in \mathbb{R}\), then \(d : c : e\) equal"),
  opts("1 : 1 : 4", "4 : 1 : 4", "2 : 1 : 4", "1 : 2 : 4"),
  ["A"],
  p(r"Sum of all coefficients in the expansion of \((1 - 2x + 2x^2)^{2023}(3 - 4x^2 + 2x^3)^{2024}\)",
    r"Put \(x = 1\): \(1^{2023} \cdot 1^{2024} = 1\)",
    r"\(a = 1\)",
    r"\(b = \lim\limits_{x \to 0}\left[\frac{\int_0^x \frac{\log(1 + t)}{t^{2024} + 1}dt}{x^2}\right]\)",
    r"Apply L-Hospital here",
    r"\(\lim\limits_{x \to 0}\frac{\frac{\log(1 + x)}{x^{2024} + 1}}{2x} = \lim\limits_{x \to 0}\frac{\log(1 + x)}{2x(x^{2024} + 1)}\)",
    r"Again apply L-Hospital here:",
    r"\(\lim\limits_{x \to 0}\frac{\frac{1}{1 + x}}{2(x^{2024} + 1) + 2x(2024x^{2023})}\)",
    r"\(b = \frac{1}{2}\)",
    r"\(2bx^2 + ax + 4 = x^2 + x + 4 = 0\)",
    r"\(D \lt 0\)",
    r"So roots are imaginary. So they occur in pair. So both roots have to be common. It implies ratio of both equations are same as \(c, d, e \in \mathbb{R}\); \(cx^2 + dx + e = 0\) is same as \(x^2 + x + 4 = 0\)",
    r"\(d : c : e = 1 : 1 : 4\)"))

at(27)

q(74, "Vector Algebra",
  p(r"Let \(\vec{a} = 3\hat{i} + \hat{j} - 2\hat{k}\), \(\vec{b} = 4\hat{i} + \hat{j} + 7\hat{k}\) and \(\vec{c} = \hat{i} - 3\hat{j} + 4\hat{k}\) be three vectors. If a vector \(\vec{p}\) satisfies \(\vec{p} \times \vec{b} = \vec{c} \times \vec{b}\) and \(\vec{p} \cdot \vec{a} = 0\), then \(\vec{p} \cdot (\hat{i} - \hat{j} - \hat{k})\) is equal to"),
  opts("36", "24", "28", "32"),
  ["D"],
  p(r"\(\vec{p} \times \vec{b} = \vec{c} \times \vec{b}\)",
    r"\(\Rightarrow (\vec{p} - \vec{c}) \times \vec{b} = 0\)",
    r"\(\Rightarrow \vec{p} = \vec{c} + \lambda\vec{b}\)",
    r"\(\therefore \vec{p} \cdot \vec{a} = 0 \Rightarrow \vec{c} \cdot \vec{a} + \lambda\vec{b} \cdot \vec{a} = 0\)",
    r"\(\Rightarrow \lambda = -\left(\frac{\vec{c} \cdot \vec{a}}{\vec{b} \cdot \vec{a}}\right) = -\frac{(3 \times 1 + 1 \times (-3) + (-2) \times 4)}{(3 \times 4 + 1 \times 1 + (-2) \times 7)} = -8\)",
    r"Here \(\vec{p} = -31\hat{i} - 11\hat{j} - 52\hat{k}\)",
    r"\(\vec{p} \cdot (\hat{i} - \hat{j} - \hat{k}) = 32\)"))

q(75, "Conic Sections",
  p(r"If one of the diameters of the circle \(x^2 + y^2 - 10x + 4y + 13 = 0\) is a chord of another circle C, whose center is the point of intersection of the lines \(2x + 3y = 12\) and \(3x - 2y = 5\), then the radius of the circle C is:"),
  opts(r"\(3\sqrt{2}\)", r"\(\sqrt{20}\)", "4", "6"),
  ["D"],
  p(r"Given circle \(x^2 + y^2 - 10x + 4y + 13 = 0\)",
    img(75, 28, (183, 155, 375, 357), "circle with centre O whose diameter PQ is a chord of a larger circle with centre O'(3, 2); O'O is perpendicular to PQ, r marked"),
    r"Centre \((O) \equiv (5, -2)\)",
    r"Radius \((r) = \sqrt{25 + 4 - 13} = 4\)",
    r"Point of intersection of \(2x + 3y = 12\) and \(3x - 2y = 5\) is \((3, 2)\)",
    r"\(\Rightarrow\) Centre of C \((O') = (3, 2)\)",
    r"\(d = OO' = \sqrt{(5 - 3)^2 + (-2 - 2)^2} = \sqrt{20}\)",
    r"Radius of C \(= \sqrt{r^2 + d^2} = \sqrt{16 + 20} = 6\)"))

at(28)

q(76, "Determinants",
  p(r"If the system of linear equations",
    r"\(x - 2y + z = -4\)",
    r"\(2x + \alpha y + 3z = 5\)",
    r"\(3x - y + \beta z = 3\)",
    r"has infinitely many solutions, then \(12\alpha + 13\beta\) is equal to"),
  opts("64", "58", "60", "54"),
  ["B"],
  p(r"\[\Delta_2 = \begin{vmatrix} 1 & -4 & 1 \\ 2 & 5 & 3 \\ 3 & 3 & \beta \end{vmatrix} = 0\]",
    r"\((5\beta - 9) + 4(2\beta - 9) - 9 = 0\)",
    r"\(\Rightarrow \beta = \frac{54}{13}\)",
    r"\[\Delta_3 = \begin{vmatrix} 1 & -2 & -4 \\ 2 & \alpha & 5 \\ 3 & -1 & 3 \end{vmatrix} = 0\]",
    r"\(\Rightarrow (3\alpha + 5) + 2(-9) - 4(-2 - 3\alpha) = 0\)",
    r"\(\Rightarrow \alpha = \frac{1}{3}\)",
    r"\(\Rightarrow 12\alpha + 13\beta = 4 + 54 = 58\)"))

q(77, "Sequences and Series",
  p(r"The sum of the series \(\frac{1}{1 - 3 \cdot 1^2 + 1^4} + \frac{2}{1 - 3 \cdot 2^2 + 2^4} + \frac{3}{1 - 3 \cdot 3^2 + 3^4} + \ldots\) up to 10-terms is"),
  opts(r"\(-\frac{55}{109}\)", r"\(-\frac{45}{109}\)", r"\(\frac{55}{109}\)", r"\(\frac{45}{109}\)"),
  ["A"],
  p(r"\(T_r = \frac{r}{1 - 3r^2 + r^4} = \frac{r}{(r^4 - 2r^2 + 1) - r^2} = \frac{1}{2}\left[\frac{1}{r^2 - r - 1} - \frac{1}{r^2 + r - 1}\right]\)",
    r"Sum of 10 terms is",
    r"\[\sum_{r=1}^{10} T_r = \frac{1}{2}[-1 - 1] + \frac{1}{2}\left[1 - \frac{1}{5}\right] + \frac{1}{2}\left[\frac{1}{5} - \frac{1}{11}\right] + \ldots + \frac{1}{2}\left[\frac{1}{89} - \frac{1}{109}\right]\]",
    r"\(= \frac{1}{2}\left[-1 - \frac{1}{109}\right] = \frac{-55}{109}\)"))

at(29)

q(78, "Probability",
  p(r"Two marbles are drawn in succession from a box containing 10 red, 30 white, 20 blue and 15 orange marbles, with replacement being made after each drawing. Then the probability, that first drawn marble is red and second drawn marble is white, is"),
  opts(r"\(\frac{4}{75}\)", r"\(\frac{2}{3}\)", r"\(\frac{2}{25}\)", r"\(\frac{4}{25}\)"),
  ["A"],
  p(r"Total marbles \(= 10 + 30 + 20 + 15 = 75\)",
    r"R : drawing a red marble in 1<sup>st</sup>",
    r"W : drawing a white marble in 2<sup>nd</sup>",
    r"\(\Rightarrow P(R \cap W) = \left(\frac{10}{75}\right)\left(\frac{30}{75}\right) = \left(\frac{300}{75}\right) \times \frac{1}{75} = \frac{4}{75}\)"))

q(79, "Complex Numbers and Quadratic Equations",
  p(r"Let S be the set of positive integral values of a for which \(\frac{ax^2 + 2(a + 1)x + 9a + 4}{x^2 - 8x + 32} \lt 0, \forall x \in \mathbb{R}\). Then, the number of elements in S is:"),
  opts("0", r"\(\infty\)", "3", "1"),
  ["A"],
  p(r"\(x^2 - 8x + 32 \gt 0 \;\forall x \in \mathbb{R}\) as discriminant of this quadratic is \(64 - 4 \times 32 \lt 0\)",
    r"\(\Rightarrow ax^2 + 2(a + 1)x + 9a + 4 \lt 0 \;\forall x \in \mathbb{R}\)",
    r"\(\Rightarrow\) Only possible when \(a \lt 0\) and \(D \lt 0\)",
    r"\(\Rightarrow\) Since S is set of positive values of a \(\Rightarrow\) S is a null set",
    r"\(\Rightarrow n(S) = 0\)"))

q(80, "Probability",
  p(r"Three rotten apples are accidently mixed with fifteen good apples. Assuming the random variable x to be the number of rotten apples in a draw of two apples, the variance of x is"),
  opts(r"\(\frac{57}{153}\)", r"\(\frac{37}{153}\)", r"\(\frac{47}{153}\)", r"\(\frac{40}{153}\)"),
  ["D"],
  p(r"<table><tr><th>X</th><th>0</th><th>1</th><th>2</th></tr><tr><td>P(x)</td><td>\(\frac{35}{51}\)</td><td>\(\frac{15}{51}\)</td><td>\(\frac{1}{51}\)</td></tr></table>",
    r"\(P(X = 0) = \frac{{}^{15}C_2}{{}^{18}C_2} = \frac{35}{51}\)",
    r"\(P(X = 1) = \frac{{}^{15}C_1 \times {}^{3}C_1}{{}^{18}C_2} = \frac{15}{51}\)",
    r"\(P(X = 2) = \frac{{}^{3}C_2}{{}^{18}C_2} = \frac{1}{51}\)",
    r"\(\mu_x = \sum XP(X) = 0 \times \frac{35}{51} + \frac{1 \times 15}{51} + \frac{2 \times 1}{51} = \frac{17}{51}\)",
    r"\(\sigma_x^2 = \text{Variance} = \left(\sum X^2 P(X)\right) - \mu_x^2\)",
    r"\(= \left(0 \times \frac{35}{51} + \frac{1 \times 15}{51} + \frac{4 \times 1}{51}\right) - \left(\frac{17}{51}\right)^2\)",
    r"\(= \frac{19}{51} - \left(\frac{17}{51}\right)^2 = \frac{19}{51} - \frac{1}{9} = \frac{40}{153}\)"))

at(30)

q(81, "Application of Derivatives",
  p(r"Let \(S = (-1, \infty)\) and \(f : S \to \mathbb{R}\) be defined as \(f(x) = \int_{-1}^{x} (e^t - 1)^{11}(2t - 1)^5(t - 2)^7(t - 3)^{12}(2t - 10)^{61}\,dt\).",
    r"Let p = sum of squares of the values of x, where f(x) attains local maxima on S, and q = sum of the values of x, where f(x) attains local minima on S. Then, the value of \(p^2 + 2q\) is ______"),
  [],
  {"value": 27, "tolerance": 0},
  p(r"\(f'(x) = (e^x - 1)^{11}(2x - 1)^5(x - 2)^7(x - 3)^{12}(2x - 10)^{61} = 0\)",
    r"Point of extremum \(= 0, \frac{1}{2}, 2, 3, 5\)",
    r"Sign of \(f'(x)\): \(+\) on \((-1, 0)\), \(-\) on \(\left(0, \frac{1}{2}\right)\), \(+\) on \(\left(\frac{1}{2}, 2\right)\), \(-\) on \((2, 3)\), \(-\) on \((3, 5)\), \(+\) after 5",
    r"maxima \(= \left\lbrace 0, 2 \right\rbrace\)",
    r"minima \(= \left\lbrace \frac{1}{2}, 5 \right\rbrace\)",
    r"\(p = 0 + (2)^2 = 4\)",
    r"\(q = \frac{1}{2} + 5 = \frac{11}{2}\)",
    r"\(p^2 + 2q = 16 + \frac{11}{2} \times 2 = 27\)"))

q(82, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha\) denotes the number of solutions of \(|1 - i|^x = 2^x\) and \(\beta = \left(\frac{|z|}{\arg(z)}\right)\), where \(z = \frac{\pi}{4}(1 + i)^4\left[\frac{1 - \sqrt{\pi}i}{\sqrt{\pi} + i} + \frac{\sqrt{\pi} - i}{1 + \sqrt{\pi}i}\right]\), \(i = \sqrt{-1}\), then the distance of the point \((\alpha, \beta)\) from the line \(4x - 3y = 7\) is ______"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(z = \frac{\pi}{4}(1 + i)^4\left[\frac{\sqrt{\pi} - \pi i - i - \sqrt{\pi}}{\pi + 1} + \frac{\sqrt{\pi} - i - \pi i - \sqrt{\pi}}{1 + \pi}\right] = \frac{-\pi}{2}i(1 + i)^4\)",
    r"\(|z| = \left|\frac{-\pi}{2}\right||i||1 + i|^4 = 2\pi\)",
    r"\(z = \frac{-\pi}{2}(-4i) = 2\pi i \Rightarrow \arg(z) = \frac{\pi}{2}\)",
    r"\(\Rightarrow \beta = \frac{2\pi}{\frac{\pi}{2}} = 4\)",
    r"Also \(|1 - i|^x = 2^x\)",
    r"\((\sqrt{2})^x = 2^x \Rightarrow x = 0\)",
    r"\(\Rightarrow\) 1 solution \(\Rightarrow \alpha = 1\)",
    r"Now perpendicular distance of \(4x - 3y = 7\) from \((1, 4)\)",
    r"\(\left|\frac{4(1) - 3(4) - 7}{5}\right| = 3\)"))

at(31)

q(83, "Permutations and Combinations",
  p(r"The total number of words (with or without meaning) that can be formed out of the letters of the word 'DISTRIBUTION' taken four at a time, is equal to"),
  [],
  {"value": 3734, "tolerance": 0},
  p(r"I \(\rightarrow\) 3, T \(\rightarrow\) 2, D, S, R, B, U, O, N \(\rightarrow\) 1.",
    r"All distinct \(= {}^9C_4 \times 4! = 3024\)",
    r"2 Alike + 2 different \(= {}^2C_1 \times {}^8C_2 \times \frac{4!}{2!} = 672\)",
    r"2 Alike + 2 other Alike \(= {}^2C_2 \times \frac{4!}{2!2!} = 6\)",
    r"3 Alike + 1 different \(= {}^1C_1 \times {}^8C_1 \times \frac{4!}{3!} = 32\)",
    r"Total words = 3734"))

q(84, "Conic Sections",
  p(r"Let the foci and length of the latus rectum of an ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1, a \gt b\) be \((\pm 5, 0)\) and \(\sqrt{50}\), respectively. Then, the square of the eccentricity of the hyperbola \(\frac{x^2}{b^2} - \frac{y^2}{a^2b^2} = 1\) equals"),
  [],
  {"value": 51, "tolerance": 0},
  p(r"\(ae = 5\)",
    r"\(\frac{2b^2}{a} = \sqrt{50} \Rightarrow b^2 = \frac{5\sqrt{2}}{2}a\)",
    r"\(b^2 = a^2(1 - e^2)\)",
    r"\(\frac{5\sqrt{2}}{2} = a(1 - e^2)\)",
    r"\(\Rightarrow \frac{5}{e}(1 - e^2) = \frac{5}{\sqrt{2}}\)",
    r"\(\sqrt{2}(5 - 5e^2) = 5e\)",
    r"\(\Rightarrow 5\sqrt{2}e^2 + 5e - 5\sqrt{2} = 0\)",
    r"\(\sqrt{2}e^2 + e - \sqrt{2} = 0\)",
    r"\(\Rightarrow e = -\sqrt{2}\) (rejected), \(e = \frac{1}{\sqrt{2}}\)",
    r"from \(ae = 5 \Rightarrow a = 5\sqrt{2}\) and \(b^2 = 25\)",
    r"Now eccentricity of \(\frac{x^2}{b^2} - \frac{y^2}{a^2b^2} = 1\)",
    r"\(e^2 = 1 + \frac{a^2b^2}{b^2} = 1 + a^2 = 51\)"))

at(32)

q(85, "Relations and Functions",
  p(r"Let \(A = \left\lbrace 1, 2, 3, 4 \right\rbrace\) and \(R = \left\lbrace (1, 2), (2, 3), (1, 4) \right\rbrace\) be a relation on A. Let S be the equivalence relation on A such that \(R \subset S\) and the number of elements in S is n. Then, the minimum value of n is ______"),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(A = \left\lbrace 1, 2, 3, 4 \right\rbrace\)",
    r"\(R = \left\lbrace (1, 2), (2, 3), (1, 4) \right\rbrace\)",
    r"S is equivalence for \(R \subset S\) and reflexive \(\left\lbrace (1, 1), (2, 2), (3, 3), (4, 4) \right\rbrace\)",
    r"for symmetric \(\left\lbrace (2, 1), (4, 1), (3, 2) \right\rbrace\)",
    r"for transitive \(\left\lbrace (1, 3), (3, 1), (4, 2), (2, 4) \right\rbrace\)",
    r"Now set",
    r"\(S = \left\lbrace (1, 1), (2, 2), (3, 3), (4, 4), (1, 2), (2, 3), (1, 4), (4, 3), (3, 4), (2, 1), (4, 1), (3, 2), (1, 3), (3, 1), (4, 2), (2, 4) \right\rbrace\)",
    r"\(n(S) = 16\)"))

q(86, "Three Dimensional Geometry",
  p(r"Let Q and R be the feet of perpendiculars from the point \(P(a, a, a)\) on the lines \(x = y, z = 1\) and \(x = -y, z = -1\) respectively. If \(\angle QPR\) is a right angle, then \(12a^2\) is equal to ______"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"Q \((\lambda, \lambda, 1)\) is the foot of the perpendicular from \(P(a, a, a)\) on the line \(\frac{x}{1} = \frac{y}{1} = \frac{z - 1}{0}\)",
    r"\(\overrightarrow{PQ} \cdot (\hat{i} + \hat{j}) = 0\)",
    r"\(\Rightarrow (\lambda - a) + (\lambda - a) = 0\)",
    r"\(\Rightarrow \lambda = a\)",
    r"\(\Rightarrow Q(a, a, 1)\)",
    r"R \((t, -t, -1)\) is the foot of the perpendicular from \(P(a, a, a)\) on the line \(\frac{x}{1} = \frac{y}{-1} = \frac{z + 1}{0}\)",
    r"\(\overrightarrow{PR} \cdot (\hat{i} - \hat{j}) = 0\)",
    r"\(\Rightarrow (t - a) - (-t - a) = 0\)",
    r"\(\Rightarrow t = 0\)",
    r"\(\Rightarrow R(0, 0, -1)\)",
    r"\(\therefore \overrightarrow{PQ} \cdot \overrightarrow{PR} = 0\)",
    r"\(((1 - a)\hat{k}) \cdot (-a\hat{i} - a\hat{j} - (a + 1)\hat{k}) = 0\)",
    r"\(\Rightarrow a^2 = 1\)",
    r"\(12a^2 = 12\)"))

at(33)

q(87, "Binomial Theorem",
  p(r"In the expansion of \((1 + x)(1 - x^2)\left(1 + \frac{3}{x} + \frac{3}{x^2} + \frac{1}{x^3}\right)^5, x \ne 0\), the sum of the coefficients of \(x^3\) and \(x^{-13}\) is equal to ______"),
  [],
  {"value": 118, "tolerance": 0},
  p(r"\(E(x) = \frac{1}{x^{15}}(1 + x)(1 - x^2)(1 + 3x + 3x^2 + x^3)^5\)",
    r"\(= \frac{1}{x^{15}}(1 + x)(1 - x)(1 + x)(1 + x)^{15}\)",
    r"\(= \frac{1}{x^{15}}(1 - x)(1 + x)^{17}\)",
    r"\(= \frac{(1 + x)^{17}}{x^{15}} - \frac{(1 + x)^{17}}{x^{14}}\)",
    r"\(\Rightarrow\) Coefficient of \(x^3\) in \(E(x) = 0 - 1 = -1\)",
    r"Coefficient of \(x^{-13}\) in \(E(x) = {}^{17}C_2 - {}^{17}C_1 = 136 - 17 = 119\)",
    r"\(\Rightarrow\) Sum = 118"))

q(88, "Integrals",
  p(r"If the integral \(525\int_0^{\frac{\pi}{2}} \sin 2x \cos^{\frac{11}{2}} x\left(1 + \cos^{\frac{5}{2}} x\right)^{\frac{1}{2}}dx\) is equal to \((n\sqrt{2} - 64)\), then n is equal to ______"),
  [],
  {"value": 176, "tolerance": 0},
  p(r"\(I = 525\int_0^{\frac{\pi}{2}} \sin 2x \cos^{\frac{11}{2}} x\left(1 + \cos^{\frac{5}{2}} x\right)^{\frac{1}{2}}dx\)",
    r"\(= 525\int_0^{\frac{\pi}{2}} 2\sin x \cos x \cos^{\frac{11}{2}} x\left(1 + \cos^{\frac{5}{2}} x\right)^{\frac{1}{2}}dx\)",
    r"\(= 1050\int_0^{\frac{\pi}{2}} \sin x \cos^{\frac{13}{2}} x\left(1 + \cos^{\frac{5}{2}} x\right)^{\frac{1}{2}}dx\)",
    r"Put \(\left(1 + \cos^{\frac{5}{2}} x\right) = t \Rightarrow \frac{5}{2}\cos^{\frac{3}{2}} x(-\sin x)dx = dt\)",
    r"\(I = 1050\int_2^1 -\frac{2}{5}\cos^5 x \cdot \sqrt{t}\,dt = -420\int_2^1 (t - 1)^2\sqrt{t}\,dt\)",
    r"\(= 420\int_1^2 \left(t^{\frac{5}{2}} - 2t^{\frac{3}{2}} + t^{\frac{1}{2}}\right)dt\)",
    r"\(= 420\left[\frac{2}{7}t^{\frac{7}{2}} - 2 \times \frac{2}{5}t^{\frac{5}{2}} + \frac{2}{3}t^{\frac{3}{2}}\right]_1^2\)",
    r"\(= 420\left(\sqrt{2}\left(\frac{16}{7} - \frac{16}{5} + \frac{4}{3}\right) - \left(\frac{2}{7} - \frac{4}{5} + \frac{2}{3}\right)\right)\)",
    r"\(= 176\sqrt{2} - 64\)",
    r"\(\Rightarrow n = 176\)"))

at(34)

q(89, "Integrals",
  p(r"Let \(f : \mathbb{R} \to \mathbb{R}\) be a function defined by \(f(x) = \frac{4^x}{4^x + 2}\) and \(M = \int_{f(a)}^{f(1-a)} x\sin^4(x(1 - x))dx\), \(N = \int_{f(a)}^{f(1-a)} \sin^4(x(1 - x))dx\); \(a \ne \frac{1}{2}\). If \(\alpha M = \beta N\), \(\alpha, \beta \in \mathbb{N}\), then the least value of \(\alpha^2 + \beta^2\) is equal to ______"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(f(x) + f(1 - x) = \frac{4^x}{4^x + 2} + \frac{4^{1-x}}{4^{1-x} + 2} = \frac{4^x}{4^x + 2} + \frac{4}{4 + 2 \cdot 4^x} = \frac{4^x + 2}{4^x + 2} = 1\)",
    r"\(\Rightarrow M = \int_{f(a)}^{f(1-a)} x\sin^4(x(1 - x))dx\)",
    r"\(x \to f(a) + f(1 - a) - x = 1 - x\)",
    r"\(M = \int_{f(a)}^{f(1-a)} (1 - x)\sin^4((1 - x)x)dx\)",
    r"\(M = N - M \Rightarrow \frac{M}{N} = \frac{1}{2} = \frac{\beta}{\alpha}\)",
    r"\(\Rightarrow (\alpha^2 + \beta^2)_{\text{least}} = 1 + 4 = 5\)"))

q(90, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be two vectors such that \(|\vec{a}| = 1\), \(|\vec{b}| = 4\), and \(\vec{a} \cdot \vec{b} = 2\). If \(\vec{c} = (2\vec{a} \times \vec{b}) - 3\vec{b}\) and the angle between \(\vec{b}\) and \(\vec{c}\) is \(\alpha\), then \(192\sin^2\alpha\) is equal to"),
  [],
  {"value": 48, "tolerance": 0},
  p(r"\(\vec{c} = (2\vec{a} \times \vec{b}) - 3\vec{b}\)",
    r"\(|\vec{c}|^2 = |(2\vec{a} \times \vec{b}) - 3\vec{b}|^2 = \left(2|\vec{a} \times \vec{b}|\right)^2 + |3\vec{b}|^2 - 12(\vec{a} \times \vec{b}) \cdot \vec{b} = 4\left(|\vec{a}|^2|\vec{b}|^2 - (\vec{a} \cdot \vec{b})^2\right) + 9|\vec{b}|^2\)",
    r"\(= 4(16 - 4) + 144 = 192\)",
    r"\(\vec{b} \cdot \vec{c} = -3\vec{b} \cdot \vec{b} = -48\)",
    r"\(|\vec{b}||\vec{c}|\cos\alpha = -48\)",
    r"\(\cos\alpha = \frac{-48}{4 \times \sqrt{192}} = -\frac{12}{\sqrt{192}}\)",
    r"\(\sin^2\alpha = 1 - \frac{144}{192} \Rightarrow 192\sin^2\alpha = 48\)"))

paper.save()
