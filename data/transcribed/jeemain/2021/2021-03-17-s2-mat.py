"""17 Mar 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-17-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Integrals",
  p(r"Let \(f : R \to R\) be defined as \(f(x) = e^{-x}\sin x\). If \(F : [0,1] \to R\) is a differentiable function such that \(F(x) = \int_0^x f(t)\,dt\), then the value of \(\int_0^1 (F'(x) + f(x))e^x\,dx\) lies in the interval."),
  opts(r"\(\left[\frac{327}{360}, \frac{329}{360}\right]\)", r"\(\left[\frac{330}{360}, \frac{331}{360}\right]\)",
       r"\(\left[\frac{335}{360}, \frac{336}{360}\right]\)", r"\(\left[\frac{331}{360}, \frac{334}{360}\right]\)"),
  ["B"],
  p(r"\(F(x) = \int_0^x f(t)\,dt,\ f(x) = e^{-x}\sin x\)",
    r"\(\therefore F'(x) = f(x)\)",
    r"\(\therefore I = \int_0^1 (f(x) + f(x))e^x\,dx\)",
    r"\(= \int_0^1 2e^{-x}\sin x \cdot e^x\,dx = 2\int_0^1 \sin x\,dx\)",
    r"\(= 2 - 2\cos 1\)",
    r"\(= 2 - 2\left(1 - \frac{1}{2!} + \frac{1}{4!} - \frac{1}{6!} + \ldots\right)\)",
    r"\(= 2\left(\frac{1}{2!} - \frac{1}{4!} + \frac{1}{6!} - \ldots\right)\)",
    r"\(\therefore I \lt 2\left(\frac{1}{2} - \frac{1}{24} + \frac{1}{720}\right)\)",
    r"\(\Rightarrow I \lt \frac{331}{360}\)",
    r"Also, \(2\left(\frac{1}{2} - \frac{1}{24}\right) \lt I\)",
    r"\(\frac{11}{120} \lt I \Rightarrow \frac{330}{360} \lt I\)",
    r"\(\therefore \frac{330}{360} \lt I \lt \frac{331}{360}\)"))

q(2, "Integrals",
  p(r"If the integral \(\int_0^{10} \frac{|\sin 2\pi x|}{e^{x - [x]}}\,dx = \alpha e^{-1} + \beta e^{-\frac{1}{2}} + \gamma\), where \(\alpha, \beta, \gamma\) are integers and \([x]\) denotes the greatest integer less than or equal to \(x\), then the value of \(\alpha + \beta + \gamma\) is equal to :"),
  opts("0", "10", "25", "20"),
  ["A"],
  p(r"Let \(f(x) = \frac{|\sin 2\pi x|}{e^{x - [x]}} \Rightarrow f(x) = \frac{|\sin 2\pi x|}{e^{\{x\}}}\) is periodic with \(T = 1\)",
    r"\(\Rightarrow I = 10\int_0^1 \frac{|\sin 2\pi x|}{e^{\{x\}}}\,dx\)",
    r"\(= 10\left[\int_0^{1/2} 0\,dx + \int_{1/2}^1 \frac{-1}{e^x}\,dx\right]\)",
    r"\(= 10\left(0 + e^{-x}\Big|_{1/2}^{1}\right) = 10\left[e^{-1} - e^{-\frac{1}{2}}\right]\)",
    r"\(\Rightarrow \alpha = 10,\ \beta = -10\) and \(\gamma = 0\)",
    r"\(\alpha + \beta + \gamma = 0\)"))

at(3)

q(3, "Trigonometric Functions",
  p(r"The number of solutions of the equation \(x + 2\tan x = \frac{\pi}{2}\) in the interval \([0, 2\pi]\) is :"),
  opts("5", "4", "2", "3"),
  ["D"],
  p(r"\(\tan x = \frac{\pi}{4} - \frac{x}{2}\)",
    img(3, 3, (170, 745, 590, 995), "Graph of y = tan x and the straight line y = pi/4 - x/2 on [0, 2 pi], with vertical asymptotes at pi/2 and 3 pi/2. The line meets the curve at three circled points, one in each branch of tan x."),
    "The number of solution is 3."))

q(4, "Probability",
  p(r"Let a computer program generate only the digits 0 and 1 to form a string of binary numbers with probability of occurrence of 0 at even places be \(\frac{1}{2}\) and probability of occurrence of 0 at the odd place be \(\frac{1}{3}\). Then the probability that '10' is followed by '01' is equal to :"),
  opts(r"\(\frac{1}{18}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{6}\)", r"\(\frac{1}{9}\)"),
  ["D"],
  p(r"Since probability of 1 comes in odd and even place is \(\frac{2}{3}\) and \(\frac{1}{2}\) respectively",
    r"Case 1: places even, odd, even, odd carry 0, 1, 1, 0, with probabilities \(\frac{1}{2},\ \frac{2}{3},\ \frac{1}{2},\ \frac{1}{3}\)",
    r"Case 2: places odd, even, odd, even carry 0, 1, 1, 0, with probabilities \(\frac{1}{3},\ \frac{1}{2},\ \frac{2}{3},\ \frac{1}{2}\)",
    r"Required Probability \(= \frac{1}{2}\times\frac{2}{3}\times\frac{1}{2}\times\frac{1}{3} + \frac{1}{3}\times\frac{1}{2}\times\frac{2}{3}\times\frac{1}{2} = \frac{1}{18} + \frac{1}{18} = \frac{1}{9}\)"))

at(4)

q(5, "Limits and Derivatives",
  p(r"The value of \(\lim_{n \to \infty} \frac{[r] + [2r] + \ldots + [nr]}{n^2}\), where \(r\) is a non-zero real number and \([r]\) denotes the greatest integer less than or equal to \(r\), is equal to :"),
  opts(r"\(2r\)", r"\(\frac{r}{2}\)", "0", r"\(r\)"),
  ["B"],
  p(r"\((r - 1) \lt [r] \le r\)",
    r"\((2r - 1) \lt [2r] \le 2r\)",
    r"\(\vdots\)",
    r"\((nr - 1) \lt [nr] \le nr\)",
    r"\(\Rightarrow (r - 1) + (2r - 1) + \ldots + (nr - 1) \lt [r] + [2r] + \ldots + [nr] \le r + 2r + \ldots + nr\)",
    r"\(\Rightarrow r\left(\frac{n(n + 1)}{2}\right) - n \lt [r] + [2r] + \ldots + [nr] \le r\left(\frac{n(n + 1)}{2}\right)\)",
    r"\(\Rightarrow \lim_{n \to \infty} \frac{r\left(\frac{n(n + 1)}{2}\right) - n}{n^2} \lt \lim_{n \to \infty} \frac{[r] + [2r] + \ldots + [nr]}{n^2} \le \lim_{n \to \infty} \frac{r\left(\frac{n(n + 1)}{2}\right)}{n^2}\)",
    r"\(\Rightarrow \frac{r}{2} \lt \lim_{n \to \infty} \frac{[r] + [2r] + \ldots + [nr]}{n^2} \le \frac{r}{2}\)",
    "By sandwich theorem",
    r"\(\Rightarrow \lim_{n \to \infty} \frac{[r] + [2r] + \ldots + [nr]}{n^2} = \frac{r}{2}\)"))

q(6, "Inverse Trigonometric Functions",
  p(r"The number of solutions of the equation \(\sin^{-1}\left[x^2 + \frac{1}{3}\right] + \cos^{-1}\left[x^2 - \frac{2}{3}\right] = x^2\), for \(x \in [-1, 1]\), and \([x]\) denotes the greatest integer less than or equal to \(x\), is"),
  opts("4", "2", "0", r"Infinite"),
  ["C"],
  p(r"\(\sin^{-1}\left(\left[x^2 - \frac{2}{3} + 1\right]\right) + \cos^{-1}\left(\left[x^2 - \frac{2}{3}\right]\right) = x^2\)",
    r"\(\sin^{-1}\left(\left[x^2 - \frac{2}{3}\right] + 1\right) + \cos^{-1}\left(\left[x^2 - \frac{2}{3}\right]\right) = x^2\) ........... (i)",
    r"\(\therefore\) Possible values of \(\left[x^2 - \frac{2}{3}\right] = 0, -1\)",
    r"Case 1 : if \(\left[x^2 - \frac{2}{3}\right] = 0\), then equation (i) becomes",
    r"\(\sin^{-1}(1) + \cos^{-1}(0) = x^2 \Rightarrow x^2 = \pi\) but at this value of \(x^2\), \(\left[x^2 - \frac{2}{3}\right] \ne 0\)",
    r"Case 2 : if \(\left[x^2 - \frac{2}{3}\right] = -1\), then equation (i) becomes",
    r"\(\sin^{-1}(0) + \cos^{-1}(-1) = x^2 \Rightarrow x^2 = \pi\) but at this value of \(x^2\), \(\left[x^2 - \frac{2}{3}\right] \ne -1\)",
    r"\(\therefore\) The equation has no solution"))

at(5)

q(7, "Differential Equations",
  p(r"If the curve \(y = y(x)\) is the solution of the differential equation \(2\left(x^2 + x^{\frac{5}{4}}\right)dy - y\left(x + x^{\frac{1}{4}}\right)dx = 2x^{\frac{9}{4}}dx\), \(x \gt 0\) which passes through the point \(\left(1, 1 - \frac{4}{3}\log_e 2\right)\), then the value of \(y(16)\) is equal to :"),
  opts(r"\(\left(\frac{31}{3} + \frac{8}{3}\log_e 3\right)\)", r"\(4\left(\frac{31}{3} - \frac{8}{3}\log_e 3\right)\)",
       r"\(\left(\frac{31}{3} - \frac{8}{3}\log_e 3\right)\)", r"\(4\left(\frac{31}{3} + \frac{8}{3}\log_e 3\right)\)"),
  ["B"],
  p(r"\(2x^{5/4}(x^{3/4} + 1)dy - yx^{1/4}(x^{3/4} + 1)dx = 2x^{9/4}dx\)",
    r"\(\Rightarrow \frac{dy}{dx} - \frac{y}{2x} = \frac{x}{x^{3/4} + 1}\) (Linear differential equation)",
    r"\(IF = e^{\int -\frac{1}{2x}dx} = e^{-\frac{1}{2}\ln x} = \frac{1}{\sqrt{x}}\)",
    "Solution of differential equation is",
    r"\(y \cdot \frac{1}{\sqrt{x}} = \int \frac{x}{x^{3/4} + 1} \cdot \frac{1}{\sqrt{x}}\,dx\)",
    r"\(= \int \frac{x^{3/4}}{x^{1/4}(x^{3/4} + 1)}dx\) (put \(x^{3/4} + 1 = t\))",
    r"\(= \frac{4}{3}\int \frac{(t - 1)}{t}dt\)",
    r"\(= \frac{4}{3}[t - \ln t] + c\)",
    r"\(= \frac{4}{3}\left[(x^{3/4} + 1) - \ln(x^{3/4} + 1)\right] + c\)",
    r"it passes through the point \(\left(1, 1 - \frac{4}{3}\log_e 2\right)\)",
    r"\(1 - \frac{4}{3}\log_e 2 = \frac{4}{3}[2 - \log_e 2] + c\)",
    r"\(1 - \frac{4}{3}\log_e 2 = \frac{8}{3} - \frac{4}{3}\log_e 2 + c\)",
    r"\(c = -\frac{5}{3}\)",
    r"\(y \cdot \frac{1}{\sqrt{x}} = \frac{4}{3}\left[(x^{3/4} + 1) - \ln(x^{3/4} + 1)\right] - \frac{5}{3}\)",
    "at \\(x = 16\\), we get",
    r"\(y = 4 \times \left[\frac{4}{3}(9 - \ln 9) - \frac{5}{3}\right]\)",
    r"\(y = 4\left[\frac{31}{3} - \frac{8}{3}\ln 3\right]\)"))

at(6)

q(8, "Continuity and Differentiability",
  p(r"Consider the function \(f : R \to R\) defined by \(f(x) = \begin{cases}\left(2 - \sin\left(\frac{1}{x}\right)\right)|x|, & x \ne 0 \\ 0, & x = 0\end{cases}\). Then \(f\) is :"),
  opts(r"monotonic on \((-\infty, 0) \cup (0, \infty)\)", r"monotonic on \((0, \infty)\) only",
       r"monotonic on \((-\infty, 0)\) only", r"not monotonic on \((-\infty, 0)\) and \((0, \infty)\)"),
  ["D"],
  p(r"\(f(x) = \begin{cases}-\left(2 - \sin\frac{1}{x}\right)x, & x \lt 0 \\ 0, & x = 0 \\ \left(2 - \sin\frac{1}{x}\right)x, & x \gt 0\end{cases}\)",
    r"Since \(f(x)\) is continuous and \(f\left(\frac{1}{\pi}\right) = f\left(\frac{2}{\pi}\right) = \frac{2}{\pi}\)",
    r"so, \(f(x)\) is non-monotonic in \((0, \infty)\)",
    r"further \(\lim_{x \to -\infty} f(x) \Rightarrow \infty\)",
    r"\(\lim_{x \to \infty} f(x) \Rightarrow \infty\) and \(f(0) = 0\) so non-monotonic on \((-\infty, 0)\) and \((0, \infty)\)"))

at(7)

q(9, "Conic Sections",
  p(r"Let \(L\) be a tangent line to the parabola \(y^2 = 4x - 20\) at \((6, 2)\). If \(L\) is also a tangent to the ellipse \(\frac{x^2}{2} + \frac{y^2}{b} = 1\), then the value of \(b\) is equal to :"),
  opts("14", "20", "16", "11"),
  ["A"],
  p(r"\(S_1 : y^2 = 4x - 20\)",
    r"tangent at \((6, 2)\) to \(S_1\) is \(T = 0\)",
    r"\(2y = 4\left(\frac{x + 6}{2}\right) - 20 \Rightarrow 2y = 2(x + 6 - 10)\)",
    r"\(y = x - 4\)",
    r"\(y = x - 4\) is a tangent to \(S_2\)",
    r"\(\frac{x^2}{2} + \frac{(x - 4)^2}{b} = 1\)",
    r"\(\Rightarrow bx^2 + 2(x - 4)^2 = 2b\)",
    r"\(\Rightarrow (b + 2)x^2 - 16x + 32 - 2b = 0\)",
    r"\(D = 0\)",
    r"\(\Rightarrow 16^2 - 4(b + 2)(32 - 2b) = 0\)",
    r"\(\Rightarrow 32 - (16b - b^2 + 32 - 2b) = 0\)",
    r"\(\Rightarrow b^2 - 14b = 0\)",
    r"\(\Rightarrow b = 0\) (Rejected), \(b = 14\)",
    r"\(\Rightarrow b = 14\)"))

q(10, "Three Dimensional Geometry",
  p(r"If the equation of plane passing through the mirror image of a point \((2, 3, 1)\) with respect to line \(\frac{x + 1}{2} = \frac{y - 3}{1} = \frac{z + 2}{-1}\) and containing the line \(\frac{x - 2}{3} = \frac{1 - y}{2} = \frac{z + 1}{1}\) is \(\alpha x + \beta y + \gamma z = 24\), then \(\alpha + \beta + \gamma\) is equal to :"),
  opts("18", "21", "20", "19"),
  ["D"],
  p(r"Any point on the \(L_1\) \(Q(2r + 1, r + 4, -r - 3)\)",
    r"dr's of \(PQ \to 2r - 1,\ r + 1,\ -r - 4\)",
    r"\(\Rightarrow 2(2r - 1) + 1(r + 1) - 1(-r - 4) = 0 \Rightarrow r = \frac{-1}{2}\)",
    r"so \(Q\left(0, \frac{7}{2}, \frac{-5}{2}\right)\)",
    r"image of point \(P\) is \(P'(-2, 4, -6)\)",
    r"Equation of plane containing line \(L_2 \to A(x - 1) + B(y - 1) + C(z - 6) = 0\)",
    r"where \(A - 2B + 15C = 0\) ............. (i)",
    r"plane passing through the point \(P'(-2, 4, -6)\)",
    r"so \(A(-2 - 1) + B(4 - 1) + C(-6 - 6) = 0 \Rightarrow A - B + 4C = 0\) ............. (ii)",
    r"Solving Equation (i) & (ii)",
    r"\(\begin{vmatrix} A & B & C \\ 1 & -2 & 15 \\ 1 & -1 & 4 \end{vmatrix} \Rightarrow \frac{A}{7} = \frac{B}{11} = \frac{C}{1}\)",
    r"\(7(x - 1) + 11(y - 1) + 1(z - 6) = 0 \Rightarrow 7x + 11y + z = 24\)",
    r"\(\alpha = 7,\ \beta = 11,\ \gamma = 1 \Rightarrow \alpha + \beta + \gamma = 19\)"),
  note="The printed working uses a different parametrisation of the first line and a different point and direction for the second line than the question gives (the question's lines are \\(\\frac{x+1}{2}=\\frac{y-3}{1}=\\frac{z+2}{-1}\\) and \\(\\frac{x-2}{3}=\\frac{1-y}{2}=\\frac{z+1}{1}\\)). The image point \\((-2, 4, -6)\\) and the plane \\(7x + 11y + z = 24\\) are nevertheless correct, so the keyed answer 19 stands.")

at(8)

q(11, "Conic Sections",
  p(r"Let the tangent to the circle \(x^2 + y^2 = 25\) at the point \(R(3, 4)\) meet x-axis and y-axis at points P and Q, respectively. If r is the radius of the circle passing through the origin O and having centre at the in-centre of the triangle OPQ, then \(r^2\) is equal to :"),
  opts(r"\(\frac{585}{66}\)", r"\(\frac{529}{64}\)", r"\(\frac{625}{72}\)", r"\(\frac{125}{72}\)"),
  ["C"],
  p(img(11, 8, (170, 700, 460, 885), "Circle x^2 + y^2 = 25 centred at the origin O with the tangent at A(3, 4) meeting the y-axis at Q(0, 25/4) and the x-axis at P(25/3, 0); the incentre I of triangle OPQ is marked inside the triangle."),
    r"Equation of tangent at \(A(3, 4)\) is \(T = 0\)",
    r"\(3x + 4y = 25\)",
    r"So \(P\left(\frac{25}{3}, 0\right)\) and \(Q\left(0, \frac{25}{4}\right)\)",
    r"Then \(PQ = \sqrt{\frac{625}{9} + \frac{625}{16}} = \frac{125}{12}\)",
    r"Incenter of \(\Delta OPQ = (I) \equiv \left(\frac{0 + \frac{25}{4} \times \frac{25}{3} + 0}{\frac{125}{12} + \frac{25}{4} + \frac{25}{3}},\ \frac{0 + 0 + \frac{25}{3} \times \frac{25}{4}}{\frac{125}{12} + \frac{25}{4} + \frac{25}{3}}\right)\)",
    r"\((I) \equiv \left(\frac{25}{12}, \frac{25}{12}\right)\)",
    r"Radius of second circle \(= r = OI = \sqrt{\frac{625}{144} + \frac{625}{144}}\)",
    r"\(r^2 = \frac{625}{72}\)"))

at(9)

q(12, "Conic Sections",
  p(r"Two tangents are drawn from a point P to the circle \(x^2 + y^2 - 2x - 4y + 4 = 0\), such that the angle between these tangents is \(\tan^{-1}\left(\frac{12}{5}\right)\), where \(\tan^{-1}\left(\frac{12}{5}\right) \in (0, \pi)\). If the centre of the circle is denoted by C and these tangents touch the circle at points A and B, then the ratio of the areas of \(\Delta PAB\) and \(\Delta CAB\) is :"),
  opts("11:4", "3:1", "9:4", "2:1"),
  ["C"],
  p(img(12, 9, (175, 455, 475, 620), "Circle with centre C and a point P to its right; tangents from P touch the circle at A (above) and B (below). CA = CB = R, PA = PB = L, the angle at P is theta and the angle ACB is pi - theta."),
    r"\(\frac{\text{area}\,\Delta PAB}{\text{area}\,\Delta ABC} = \frac{\frac{1}{2}L^2\sin\theta}{\frac{1}{2}R^2\sin(\pi - \theta)} = \left(\frac{L}{R}\right)^2\)",
    r"Now, \(\tan\theta = \frac{2LR}{L^2 - R^2} \Rightarrow \frac{2LR}{L^2 - R^2} = \frac{12}{5}\)",
    r"\(\Rightarrow 6\left(\frac{L}{R}\right)^2 - 5\left(\frac{L}{R}\right) - 6 = 0 \Rightarrow \left(\frac{L}{R}\right) = \frac{3}{2}\)",
    r"So, \(\frac{\text{area}\,\Delta PAB}{\text{area}\,\Delta ABC} = \left(\frac{3}{2}\right)^2 = \frac{9}{4}\)"))

q(13, "Binomial Theorem",
  p(r"The value of \(\sum_{r=0}^{6}\left({}^6C_r \cdot {}^6C_{6-r}\right)\) is equal to :"),
  opts("1324", "924", "1024", "1124"),
  ["B"],
  p(r"\(\Rightarrow {}^6C_0\,{}^6C_6 + {}^6C_1\,{}^6C_5 + {}^6C_2\,{}^6C_4 + \ldots + {}^6C_6\,{}^6C_0\)",
    r"(\(\because {}^nC_0^2 + {}^nC_1^2 + \ldots + {}^nC_n^2 = {}^{2n}C_n\))",
    r"\(= {}^{12}C_6 = 924\)"))

at(10)

q(14, "Determinants",
  p(r"If \(x, y, z\) are in arithmetic progression with common difference \(d\), \(x \ne 3d\), and the determinant of the matrix \(\begin{bmatrix} 3 & 4\sqrt{2} & x \\ 4 & 5\sqrt{2} & y \\ 5 & k & z \end{bmatrix}\) is zero, then the value of \(k^2\) is :"),
  opts("36", "72", "12", "6"),
  ["B"],
  p(r"\(2y = x + z\)",
    r"\(\begin{vmatrix} 3 & 4\sqrt{2} & x \\ 4 & 5\sqrt{2} & y \\ 5 & k & z \end{vmatrix} = 0\)",
    r"\(R_1 \to R_1 + R_3 - 2R_2\)",
    r"\(\begin{vmatrix} 0 & 4\sqrt{2} + k - 10\sqrt{2} & 0 \\ 4 & 5\sqrt{2} & y \\ 5 & k & z \end{vmatrix} = 0\)",
    r"\(\Rightarrow (4z - 5y)(6\sqrt{2} - k) = 0,\ x \ne 3d\)",
    r"\(\Rightarrow k = 6\sqrt{2}\)",
    r"\(\Rightarrow k^2 = 72\)"))

q(15, "Limits and Derivatives",
  p(r"The value of the limit \(\lim_{\theta \to 0} \frac{\tan(\pi\cos^2\theta)}{\sin(2\pi\sin^2\theta)}\) is equal to :"),
  opts(r"\(-\frac{1}{4}\)", "0", r"\(\frac{1}{4}\)", r"\(-\frac{1}{2}\)"),
  ["D"],
  p(r"\(\lim_{\theta \to 0} \frac{\tan(\pi\cos^2\theta)}{\sin(2\pi\sin^2\theta)} \times \frac{2\pi\sin^2\theta}{2\pi\sin^2\theta}\)",
    r"\(\Rightarrow \lim_{\theta \to 0} \frac{\tan(\pi - \pi\sin^2\theta)}{2\pi\sin^2\theta}\)",
    r"\(\Rightarrow -\lim_{\theta \to 0} \frac{\tan(\pi\sin^2\theta)}{2\pi\sin^2\theta}\)",
    r"\(= -1/2\)"))

at(11)

q(16, "Permutations and Combinations",
  p(r"If the sides AB, BC and CA of a triangle ABC have 3, 5 and 6 interior points respectively, then the total number of triangles that can be constructed using these points as vertices, is equal to :"),
  opts("364", "240", "333", "360"),
  ["C"],
  p(img(16, 11, (160, 285, 335, 392), "Triangle ABC with dots marked on its sides: 3 interior points on AB, 5 on BC and 6 on CA."),
    r"\({}^{14}C_3 - {}^3C_3 - {}^5C_3 - {}^6C_3\)",
    r"\(\Rightarrow 364 - 1 - 10 - 20\)",
    r"\(\Rightarrow 364 - 31 = 333\)"))

q(17, "Vector Algebra",
  p(r"Let O be the origin. Let \(\overrightarrow{OP} = x\hat{i} + y\hat{j} - \hat{k}\) and \(\overrightarrow{OQ} = -\hat{i} + 2\hat{j} + 3x\hat{k}\), \(x, y \in R, x \gt 0\), be such that \(|\overrightarrow{PQ}| = \sqrt{20}\) and the vector \(\overrightarrow{OP}\) is perpendicular to \(\overrightarrow{OQ}\). If \(\overrightarrow{OR} = 3\hat{i} + z\hat{j} - 7\hat{k}\), \(z \in R\), is coplanar with \(\overrightarrow{OP}\) and \(\overrightarrow{OQ}\), then the value of \(x^2 + y^2 + z^2\) is equal to :"),
  opts("9", "1", "2", "7"),
  ["A"],
  p(r"\(\overrightarrow{OP} \cdot \overrightarrow{OQ} = 0\)",
    r"\(\Rightarrow y = 2x\)",
    r"\(|\overrightarrow{PQ}| = |\overrightarrow{OP} - \overrightarrow{OQ}|\)",
    r"\(\Rightarrow x = \pm 1\)",
    r"\(x = 1\) (\(x = -1\) rejected)",
    r"\(\overrightarrow{OP} \times \overrightarrow{OQ} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & -1 \\ -1 & 2 & 3 \end{vmatrix}\)",
    r"\(= 8\hat{i} - 2\hat{j} + 4\hat{k}\)",
    r"Also, \(\overrightarrow{OR} \cdot (\overrightarrow{OP} \times \overrightarrow{OQ}) = 24 - 2z - 28 = 0\)",
    r"\(z = -2\)",
    r"\(x^2 + y^2 + z^2 = 9\)"))

at(12)

q(18, "Differential Equations",
  p(r"Let \(y = y(x)\) be the solution of the differential equation \(\cos x(3\sin x + \cos x + 3)dy = (1 + y\sin x(3\sin x + \cos x + 3))dx\), \(0 \le x \le \frac{\pi}{2}\), \(y(0) = 0\). Then, \(y\left(\frac{\pi}{3}\right)\) is equal to :"),
  opts(r"\(2\log_e\left(\frac{2\sqrt{3} + 10}{11}\right)\)", r"\(2\log_e\left(\frac{\sqrt{3} + 7}{2}\right)\)",
       r"\(2\log_e\left(\frac{2\sqrt{3} + 9}{6}\right)\)", r"\(2\log_e\left(\frac{3\sqrt{3} - 8}{4}\right)\)"),
  ["A"],
  p(r"\(\cos x(3\sin x + \cos x + 3)dy = dx + y\sin x(3\sin x + \cos x + 3)dx\)",
    r"\((\cos x\,dy - y\sin x\,dx)(3\sin x + \cos x + 3) = dx\)",
    r"\(\cos x\,dy - y\sin x\,dx = \frac{dx}{3\sin x + \cos x + 3}\)",
    r"\(\int d(y\cos x) = \int \frac{\sec^2\frac{x}{2}\,dx}{6\tan\frac{x}{2} + 1 - \tan^2\frac{x}{2} + 3\left(1 + \tan^2\frac{x}{2}\right)}\)",
    r"\(y\cos x = \int \frac{\sec^2\frac{x}{2}\,dx}{4 + 6\tan\frac{x}{2} + 2\tan^2\frac{x}{2}}\)",
    r"Put \(\tan\frac{x}{2} = t \Rightarrow \sec^2\frac{x}{2}\,dx = 2dt\)",
    r"\(= 2\int \frac{dt}{4 + 6t + 2t^2}\)",
    r"\(= \int \frac{dt}{t^2 + 3t + 2} = \int \frac{dt}{(t + 1)(t + 2)}\)",
    r"\(= \int \left(\frac{1}{t + 1} - \frac{1}{t + 2}\right)dt\)",
    r"\(= \ln\left|\frac{t + 1}{t + 2}\right| + c = \ln\left|\frac{\tan\frac{x}{2} + 1}{\tan\frac{x}{2} + 2}\right| + c\)",
    r"Curve passes through origin, so \(y(0) = 0\)",
    r"\(\Rightarrow c = \ln 2 \Rightarrow y\cos x = \ln\left|\frac{\tan\frac{x}{2} + 1}{\tan\frac{x}{2} + 2}\right| + \ln 2\)",
    r"\(y(\pi/3) = 2\left(\ln\left|\frac{1 + \sqrt{3}}{1 + 2\sqrt{3}}\right| + \ln 2\right) = 2\ln\frac{2 + 2\sqrt{3}}{1 + 2\sqrt{3}}\)",
    "Rationalize to get option (1)"))

at(13)

q(19, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S_1, S_2\), and \(S_3\) be three sets defined as",
    r"\(S_1 = \{z \in C : |z - 1| \le \sqrt{2}\}\)",
    r"\(S_2 = \{z \in C : \text{Re}((1 - i)z) \ge 1\}\)",
    r"\(S_3 = \{z \in C : \text{Im}(z) \le 1\}\)",
    r"Then the set \(S_1 \cap S_2 \cap S_3\)"),
  opts("Has exactly three elements", "is a singleton", "has exactly two elements", "has infinitely many elements"),
  ["D"],
  p(r"\(S_1 = \{|z - 1| \le \sqrt{2}\}\)",
    r"\((x - 1)^2 + y^2 \le 2\)",
    r"\(S_2 = \{\text{Re}(z(1 - i)) \ge 1\}\)",
    r"\(\text{Re}((x + iy)(1 - i)) \ge 1\)",
    r"\(\text{Re}((x + y) + i(y - x)) \ge 1\)",
    r"\(x + y \ge 1\)",
    r"\(S_3 = \{\text{Im}(z) \le 1\}\), \(y \le 1\)",
    img(19, 13, (170, 770, 570, 1030), "Circle (x - 1)^2 + y^2 = 2 with the horizontal line y = 1 meeting it at (0, 1) and the line x + y = 1 cutting it; the hatched region is the part of the disc below y = 1 and on or above x + y = 1. Marked points: (1 - sqrt 2, 0), (1, 0), (1 + sqrt 2, 0), (0, -1)."),
    r"\(S_1 \cap S_2 \cap S_3\) have infinitely many elements."))

q(20, "Sets",
  p(r"If the Boolean expression \((p \wedge q) \circledast (p \otimes q)\) is a tautology, then \(\circledast\) and \(\otimes\) are respectively given by :"),
  opts(r"\(\wedge, \vee\)", r"\(\vee, \to\)", r"\(\to, \to\)", r"\(\wedge, \to\)"),
  ["C"],
  p(img(20, 13, (175, 1240, 500, 1398), "Truth table with columns p, q, p AND q, p -> q, and (p AND q) -> (p -> q). Rows (T,T), (T,F), (F,T), (F,F) give p AND q = T, F, F, F; p -> q = T, F, T, T; and the last column is T in all four rows.")))

at(14)

q(21, "Binomial Theorem",
  p(r"Let the coefficients of third, fourth and fifth terms in the expansion of \(\left(x + \frac{a}{x^2}\right)^n\), \(x \ne 0\), be in the ratio 12:8:3. Then the term independent of \(x\) in the expansion, is equal to ______."),
  [],
  {"value": 3.75, "tolerance": 0.25},
  p(r"\(T_3 = {}^nC_2\,x^{n-6}a^2\) ..........(i)",
    r"\(T_4 = {}^nC_3\,x^{n-9}a^3\) ..........(ii)",
    r"\(T_5 = {}^nC_4\,x^{n-12}a^4\) ..........(iii)",
    "After dividing (i) and (ii), we get",
    r"\(\frac{3}{n - 2} \times \frac{x^3}{a} = \frac{12}{8}\) ..............(iv)",
    "After dividing (ii) and (iii), we get",
    r"\(\frac{4}{n - 3} \times \frac{x^3}{a} = \frac{8}{3}\) ................(v)",
    "After solving (iv) and (v), we get",
    r"\(n = 6\)",
    r"now general term of expansion is \(T_{r+1} = {}^6C_r\,x^{6 - 3r}a^r\)",
    r"\(6 - 3r = 0 \Rightarrow r = 2\)",
    r"\(T_3\) is term independent of \(x\)",
    r"With \(n = 6\): \(\frac{{}^6C_3\,a^3}{{}^6C_2\,a^2} = \frac{4a}{3} = \frac{8}{12} \Rightarrow a = \frac{1}{2}\)",
    r"\(T_3 = {}^6C_2\,a^2 = 15 \times \frac{1}{4} = \frac{15}{4} = 3.75\)"),
  key="Verified on review (printed key: 3, which is the term number)",
  note="The printed answer 3 is the position of the term (T3), not its value. The ratio gives n = 6 and a = 1/2, so the term independent of x is 6C2 a^2 = 15/4 = 3.75; it is stored as 3.75 with tolerance 0.25 so that the rounded entry 4 is also accepted. Lines finding a and the value were added to the working.")

q(22, "Matrices",
  p(r"Let \(A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}\) and \(B = \begin{bmatrix} \alpha \\ \beta \end{bmatrix} \ne \begin{bmatrix} 0 \\ 0 \end{bmatrix}\) such that \(AB = B\) and \(a + d = 2021\), then the value of \(ad - bc\) is equal to ________."),
  [],
  {"value": 2020, "tolerance": 0},
  p(r"\(A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}\), \(B = \begin{bmatrix} \alpha \\ \beta \end{bmatrix}\)",
    r"\(AB = B\)",
    r"\(\begin{bmatrix} a & b \\ c & d \end{bmatrix}\begin{bmatrix} \alpha \\ \beta \end{bmatrix} = \begin{bmatrix} \alpha \\ \beta \end{bmatrix}\)",
    r"\(\begin{bmatrix} a\alpha + b\beta \\ c\alpha + d\beta \end{bmatrix} = \begin{bmatrix} \alpha \\ \beta \end{bmatrix}\)",
    r"\(\Rightarrow a\alpha + b\beta = \alpha \Rightarrow \alpha(a - 1) = -b\beta\) .......(i)",
    r"\(\Rightarrow c\alpha + d\beta = \beta \Rightarrow c\alpha = \beta(1 - d)\) .......(ii)",
    "After dividing equation (i) and (ii) we get",
    r"\(\frac{a - 1}{c} = \frac{-b}{1 - d}\)",
    r"\(\Rightarrow a - 1 - ad + d = -bc\)",
    r"\(\Rightarrow a + d - 1 = ad - bc\)",
    r"\(\Rightarrow 2021 - 1 = ad - bc \Rightarrow ad - bc = 2020\)"),
  note="The PDF numbers the numerical-value questions 1 to 10 again; they are numbered 21 to 30 here (Q21 is the PDF's numerical Q1, Q22 its Q2, and so on).")

at(15)

q(23, "Vector Algebra",
  p(r"Let \(\vec{x}\) be a vector in the plane containing vectors \(\vec{a} = 2\hat{i} - \hat{j} + \hat{k}\) and \(\vec{b} = \hat{i} + 2\hat{j} - \hat{k}\). If the vector \(\vec{x}\) is perpendicular to \((3\hat{i} + 2\hat{j} - \hat{k})\) and its projection on \(\vec{a}\) is \(\frac{17\sqrt{6}}{2}\), then the value of \(|\vec{x}|^2\) is equal to ________."),
  [],
  {"value": 486, "tolerance": 0},
  p(r"Let \(\vec{x} = \lambda\vec{a} + \mu\vec{b}\)",
    r"\(= (2\lambda + \mu)\hat{i} + (-\lambda + 2\mu)\hat{j} + (\lambda - \mu)\hat{k}\)",
    r"\(\because \vec{x} \cdot (3\hat{i} + 2\hat{j} - \hat{k}) = 0\) and \(\frac{\vec{x} \cdot \vec{a}}{|\vec{a}|} = \frac{17\sqrt{6}}{2}\)",
    r"\(\Rightarrow 3(2\lambda + \mu) + 2(-\lambda + 2\mu) - (\lambda - \mu) = 0 \Rightarrow 3\lambda + 8\mu = 0\) .....(1)",
    r"and \(2(2\lambda + \mu) + (\lambda - 2\mu) + (\lambda - \mu) = 51 \Rightarrow 6\lambda - \mu = 51\) ...... (2)",
    "by solving equation (1) and (2)",
    r"\(\Rightarrow \lambda = 8\) and \(\mu = -3\)",
    r"\(\Rightarrow \vec{x} = 13\hat{i} - 14\hat{j} + 11\hat{k}\)",
    r"\(\Rightarrow |\vec{x}|^2 = 169 + 196 + 121\)",
    r"\(\Rightarrow |\vec{x}|^2 = 486\)"))

q(24, "Three Dimensional Geometry",
  p(r"Let P be an arbitrary point having sum of the squares of the distances from the planes \(x + y + z = 0\), \(\ell x - nz = 0\) and \(x - 2y + z = 0\), equal to 9. If the locus of the point P is \(x^2 + y^2 + z^2 = 9\), then the value of \(\ell - n\) is equal to ______"),
  [],
  {"value": 0, "tolerance": 0},
  p(r"\(\frac{(x + y + z)^2}{3} + \frac{(\ell x - nz)^2}{\ell^2 + n^2} + \frac{(x - 2y + z)^2}{6} = 9\)",
    r"\(\Rightarrow x^2\left(\frac{1}{2} + \frac{\ell^2}{\ell^2 + n^2}\right) + y^2 + z^2\left(\frac{1}{2} + \frac{n^2}{\ell^2 + n^2}\right) + xz\left(1 - \frac{2\ell n}{\ell^2 + n^2}\right) = 0\)",
    "Comparing with the given equation of locus we get,",
    r"\(2\ell n = \ell^2 + n^2\)",
    r"\(\Rightarrow (\ell - n)^2 = 0\)",
    r"\(\Rightarrow (\ell - n) = 0\)"))

at(16)

q(25, "Statistics",
  p(r"Consider a set of \(3n\) number having variance 4. In this set, the mean of first \(2n\) numbers is 6 and the mean of the remaining \(n\) numbers is 3. A new set is constructed by adding 1 into each of first \(2n\) numbers, and subtracting 1 from each of the remaining \(n\) numbers. If the variance of the new set is \(k\), then \(9k\) is equal to ________"),
  [],
  {"value": 68, "tolerance": 0},
  p(r"\(x : x_1, x_2, x_3, \ldots, x_{n+1}, x_{n+2}, \ldots, x_{2n}, x_{2n+1}, \ldots, x_{3n}\)",
    r"\(\frac{1}{3n}\sum_{i=1}^{3n} x_i^2 - (\bar{x})^2 = 4\) (where \(\bar{x} = \frac{n_1\bar{x}_1 + n_2\bar{x}_2}{n_1 + n_2} = \frac{2n(6) + n(3)}{3n} = 5\))",
    r"\(\frac{1}{3n}\sum_{i=1}^{3n} x_i^2 = 25 + 4 = 29\)",
    r"\(\sum_{i=1}^{3n} x_i^2 = 87n\)",
    r"\(x' : x_1 + 1, x_2 + 1, \ldots, x_{2n} + 1, x_{2n+1} - 1, x_{2n+2} - 1, \ldots, x_{3n} - 1\)",
    r"\(\bar{x}' = \frac{2n(6 + 1) + n(3 - 1)}{3n} = \frac{16}{3}\)",
    r"\(k = \frac{1}{3n}\sum_{i=1}^{3n} x_i'^2 - \frac{256}{9}\)",
    r"\(\Rightarrow \frac{1}{3n}\left[\sum_{i=1}^{3n} x_i^2 + 2\sum_{i=1}^{2n} x_i - 2\sum_{i=2n+1}^{3n} x_i + 3n\right] - \frac{256}{9}\)",
    r"\(\Rightarrow \frac{1}{3n}[87n + 2(12n) - 2 \cdot 3n + 3n] - \frac{256}{9}\)",
    r"\(\Rightarrow \frac{1}{3n}[87n + 24n - 6n + 3n] - \frac{256}{9}\)",
    r"\(\Rightarrow k = 36 - \frac{256}{9}\)",
    r"\(\Rightarrow 9k = 324 - 256 = 68\)"))

q(26, "Application of Derivatives",
  p(r"Let \(f : [-1, 1] \to R\) be defined as \(f(x) = ax^2 + bx + c\) for all \(x \in [-1, 1]\), where \(a, b, c \in R\) such that \(f(-1) = 2\), \(f'(-1) = 1\) and for \(x \in (-1, 1)\) the maximum value of \(f''(x)\) is \(\frac{1}{2}\). If \(f(x) \le \alpha\), \(x \in [-1, 1]\), then the least value of \(\alpha\) is equal to ____________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(f(x) = ax^2 + bx + c\)",
    r"\(f'(x) = 2ax + b,\ f''(x) = 2a\)",
    r"given \(f''(-1) = \frac{1}{2} \Rightarrow a = \frac{1}{4}\)",
    r"\(f'(-1) = 1 \Rightarrow b - 2a = 1 \Rightarrow b = \frac{3}{2}\)",
    r"\(f(-1) = a - b + c = 2 \Rightarrow c = \frac{13}{4}\)",
    r"\(f(x) = \frac{1}{4}(x^2 + 6x + 13)\)",
    r"as \(x \in [-1, 1] \Rightarrow 2 \le f(x) \le 5\)",
    r"So, \(\alpha_{\text{minimum}} = 5\)"))

at(17)

q(27, "Determinants",
  p(r"If \(1, \log_{10}(4^x - 2)\) and \(\log_{10}\left(4^x + \frac{18}{5}\right)\) are in arithmetic progression for a real number \(x\), then the value of the determinant \(\begin{vmatrix} 2\left(x - \frac{1}{2}\right) & x - 1 & x^2 \\ 1 & 0 & x \\ x & 1 & 0 \end{vmatrix}\) is equal to :"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(2\log_{10}(4^x - 2) = 1 + \log_{10}(4^x + 18/5)\)",
    r"\(\Rightarrow (4^x - 2)^2 = 4^x \times 10 + 36\)",
    r"\(\Rightarrow 4^x = 16\) or \(4^x = -2\)",
    r"\(\Rightarrow 4^x = 16 \Rightarrow x = 2\) (\(4^x = -2\), rejected)",
    r"\(\begin{vmatrix} 3 & 1 & 4 \\ 1 & 0 & 2 \\ 2 & 1 & 0 \end{vmatrix} = 2\)"))

q(28, "Integrals",
  p(r"Let \(I_n = \int_1^e x^{19}(\log|x|)^n\,dx\), where \(n \in N\). If \((20)I_{10} = \alpha I_9 + \beta I_8\), for natural numbers \(\alpha\) and \(\beta\), then \(\alpha - \beta\) equals to ________"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(I_n = \int_1^e x^{19}(\log|x|)^n\,dx\),",
    r"\(= \left[\frac{x^{20}}{20}(\ln|x|)^n\right]_1^e - \int_1^e n\frac{(\ln x)^{n-1}}{x} \cdot \frac{x^{20}}{20}\,dx\)",
    r"\(\Rightarrow I_n = \frac{e^{20}}{20} - \frac{n}{20}\int_1^e (\ln|x|)^{n-1} \cdot x^{19}\,dx\)",
    r"\(\Rightarrow I_n = \frac{e^{20}}{20} - \frac{n}{20}I_{n-1}\)",
    r"\(\Rightarrow 20I_n + nI_{n-1} = e^{20}\)",
    "Put \\(n = 10\\) and \\(n = 9\\)",
    r"\(20I_{10} + 10I_9 = e^{20}\) ........(1)",
    r"\(20I_9 + 9I_8 = e^{20}\) ........(2)",
    r"(1) \(-\) (2)",
    r"\(\Rightarrow 20I_{10} - 10I_9 - 9I_8 = 0\)",
    r"\(\Rightarrow 20I_{10} = 10I_9 + 9I_8\)",
    r"\(\Rightarrow \alpha = 10,\ \beta = 9\)",
    r"\(\alpha - \beta = 1\)"))

at(18)

q(29, "Application of Integrals",
  p(r"Let \(f : [-3, 1] \to R\) be given as \(f(x) = \begin{cases}\min\{(x + 6), x^2\}, & -3 \le x \le 0 \\ \max\{\sqrt{x}, x^2\}, & 0 \le x \le 1\end{cases}\). If the area bounded by \(y = f(x)\) and x-axis is A, then the value of 6A is equal to ___________."),
  [],
  {"value": 41, "tolerance": 0},
  p(img(29, 18, (160, 685, 440, 785), "Graph of f(x): on [-3, -2] a rising line y = x + 6, on [-2, 0] the parabola y = x^2 falling to 0 at the origin, and on [0, 1] the curve y = square root of x rising. Vertical dashed lines mark x = -3, x = -2 and x = 1."),
    r"Area \(= A = \int_0^1 \sqrt{x}\,dx + \left|\int_0^{-2} x^2\,dx\right| + \left|\int_{-3}^{-2} (x + 6)\,dx\right|\)",
    r"\(= \frac{41}{6}\)",
    r"\(6A = 41\)"))

q(30, "Trigonometric Functions",
  p(r"Let \(\tan\alpha, \tan\beta\) and \(\tan\gamma\); \(\alpha, \beta, \gamma \ne \frac{(2n - 1)\pi}{2}\), \(n \in N\) be the slopes of three line segments OA, OB and OC, respectively, where O is origin. If circumcentre of \(\Delta ABC\) coincides with origin and its orthocentre lies on y-axis then the value of \(\left(\frac{\cos 3\alpha + \cos 3\beta + \cos 3\gamma}{\cos\alpha\cos\beta\cos\gamma}\right)^2\) is equal to"),
  [],
  {"value": 144, "tolerance": 0},
  p(r"\(A(\cos\alpha, \sin\alpha)\), \(B(\cos\beta, \sin\beta)\) and \(C(\cos\gamma, \sin\gamma)\) has a circumcentre origin.",
    img(30, 19, (195, 130, 590, 380), "Unit circle centred at the origin O with axes x and y; point A(cos alpha, sin alpha) in the upper right, B(cos beta, sin beta) in the upper left and C in the lower left (the PDF labels it C(cos gamma, sin alpha)), all on the circle."),
    r"Orthocentre of \(\Delta ABC\) is",
    r"\(H \equiv (\cos\alpha + \cos\beta + \cos\gamma,\ \sin\alpha + \sin\beta + \sin\gamma)\)",
    "orthocentre lies on y-axis",
    r"So, \(\cos\alpha + \cos\beta + \cos\gamma = 0\)",
    r"\(\Rightarrow \cos^3\alpha + \cos^3\beta + \cos^3\gamma = 3\cos\alpha\cos\beta\cos\gamma\)",
    r"\(\therefore \cos 3\alpha + \cos 3\beta + \cos 3\gamma = 4(\cos^3\alpha + \cos^3\beta + \cos^3\gamma) - 3(\cos\alpha + \cos\beta + \cos\gamma) = 12\cos\alpha\cos\beta\cos\gamma\)",
    r"so \(\left(\frac{\cos 3\alpha + \cos 3\beta + \cos 3\gamma}{\cos\alpha\cos\beta\cos\gamma}\right)^2 = \left(\frac{12\cos\alpha\cos\beta\cos\gamma}{\cos\alpha\cos\beta\cos\gamma}\right)^2 = 144\)"))

paper.save()
