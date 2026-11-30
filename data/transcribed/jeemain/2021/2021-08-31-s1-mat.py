"""31 Aug 2021 Shift 1, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-31-s1-mat")
q, img, at = paper.q, paper.img, paper.at

NUM = ("The printed paper numbers its Numerical Value Type section 1-10 again; it is numbered {n} here "
       "(printed {m}) so that numbers stay unique.")

at(2)

q(1, "Vector Algebra",
  p(r"Let \(\vec{a}\) and \(\vec{b}\) be two vectors such that \(|2\vec{a} + 3\vec{b}| = |3\vec{a} + \vec{b}|\) and the angle between \(\vec{a}\) and \(\vec{b}\) is \(60^\circ\). If \(\frac{1}{8}\vec{a}\) is a unit vector, then \(|\vec{b}|\) is equal to :"),
  opts("5", "4", "8", "6"),
  ["A"],
  p(r"\(|\vec{a}| = 8\)",
    r"\(|2\vec{a} + 3\vec{b}|^2 = |3\vec{a} + \vec{b}|^2\)",
    r"\(\Rightarrow 4|\vec{a}|^2 + 9|\vec{b}|^2 + 12|\vec{a}||\vec{b}|\cos 60^\circ = 9|\vec{a}|^2 + |\vec{b}|^2 + 6|\vec{a}||\vec{b}|\cos 60^\circ\)",
    r"\(\Rightarrow 5|\vec{a}|^2 = 8|\vec{b}|^2 + 6|\vec{a}||\vec{b}|\cos 60^\circ\)",
    r"\(\Rightarrow 5(64) = 8|\vec{b}|^2 + 6(8)\cdot|\vec{b}|\frac{1}{2}\)",
    r"\(\Rightarrow |\vec{b}|^2 + 3|\vec{b}| - 40 = 0 \Rightarrow (|\vec{b}| + 8)(|\vec{b}| - 5) = 0\)",
    r"\(\Rightarrow |\vec{b}| = 5\)"))

q(2, "Application of Derivatives",
  p(r"The number of real roots of the equation \(e^{4x} + 2e^{3x} - e^x - 6 = 0\) is :"),
  opts("1", "4", "2", "0"),
  ["A"],
  p(r"\(e^{4x} + 2e^{3x} - e^x - 6 = 0\)",
    r"Let \(e^x = t\), \(t \gt 0\)",
    r"\(f(t) = t^4 + 2t^3 - t - 6\)",
    r"\(f'(t) = 4t^3 + 6t^2 - 1\)",
    r"\(f''(t) = 12t^2 + 12t \gt 0\) \((t \gt 0)\)",
    r"\(f'(t)\) is an increasing function",
    r"Now \(f'(0) = -1\), \(f'(1) = 9\)",
    r"So \(f'(\beta) = 0\)",
    img(2, 2, (170, 1200, 420, 1385), "Graph of y = f(t) for t greater than 0: it starts at (0, -6), decreases to a minimum at t = beta, then increases and crosses the t-axis once")))

at(3)

q(3, "Differential Equations",
  p(r"If \(\frac{dy}{dx} = \frac{2^{x+y} - 2^x}{2^y}\), \(y(0) = 1\) then \(y(1)\) is equal to :"),
  opts(r"\(\log_2(2e)\)", r"\(\log_2(2 + e)\)", r"\(\log_2(1 + e)\)", r"\(\log_2(1 + e^2)\)"),
  ["C"],
  p(r"\(\frac{dy}{dx} = \frac{2^{x+y} - 2^x}{2^y} = 2^x\left(\frac{2^y - 1}{2^y}\right)\)",
    r"\(\int \frac{2^y dy}{2^y - 1} = \int 2^x dx\)",
    r"Let \(2^y - 1 = t \Rightarrow 2^y \ell n 2\, dy = dt\)",
    r"\(\int \frac{dt}{t}\frac{1}{\ell n 2} = \int 2^x dx\)",
    r"\(\frac{\ell n t}{\ell n 2} = \frac{2^x}{\ell n 2} + \frac{C}{\ell n 2}\)",
    r"\(\ell n t = 2^x + C\)",
    r"when \(x = 0,\ y = 1,\ C = -1\)",
    r"\(\ell n(2^y - 1) = 2^x - 1\)",
    r"\(2^y - 1 = e^{2^x - 1}\)",
    r"\(2^y = 1 + e^{2^x - 1}\)",
    r"when \(x = 1 \Rightarrow 2^y = 1 + e^1 \Rightarrow y = \log_2(1 + e)\)"))

q(4, "Sets",
  p(r"Let \(\ast, \odot \in \{\wedge, \vee\}\) be such that the Boolean expression \((p \ast \sim q) \Rightarrow (p \odot q)\) is a tautology. Then :"),
  opts(r"\(\ast = \vee,\ \odot = \vee\)", r"\(\ast = \vee,\ \odot = \wedge\)", r"\(\ast = \wedge,\ \odot = \vee\)", r"\(\ast = \wedge,\ \odot = \wedge\)"),
  ["C"],
  p(r"\((p \wedge \sim q) \rightarrow (p \vee q)\)",
    r"\(= \sim(p \wedge \sim q) \vee (p \vee q)\)",
    r"\(= (\sim p \vee q) \vee (p \vee q)\)",
    r"\(= (\sim p \vee p) \vee (q \vee q) = t \vee q\)",
    r"\(= t\)"),
  note="The second operator symbol is printed as an empty box in the PDF; it is read as \\(\\odot\\), taking \\(\\ast, \\odot\\) from \\(\\{\\wedge, \\vee\\}\\), and the printed working (\\(\\vee\\) in the consequent) confirms option (3).")

q(5, "Three Dimensional Geometry",
  p(r"Let the equation of the plane, that passes through the point \((1, 4, -3)\) and contains the line of intersection of the planes \(3x - 2y + 4z - 7 = 0\) and \(x + 5y - 2z + 9 = 0\), be \(\alpha x + \beta y + \gamma z + 3 = 0\), then \(\alpha + \beta + \gamma\) is equal to :"),
  opts("15", "23", "-23", "-15"),
  ["C"],
  p(r"Equation of plane \(\Rightarrow P_1 + \lambda P_2 = 0\)",
    r"\(\Rightarrow (3x - 2y + 4z - 7) + \lambda(x + 5y - 2z + 9) = 0\)",
    r"Passing through the point \((1, 4, -3)\)",
    r"\(\Rightarrow (3 - 8 - 12 - 7) + \lambda(1 + 20 + 6 + 9) = 0\)",
    r"\(\Rightarrow \lambda = \frac{24}{36} = \frac{2}{3}\)",
    r"Now, equation of plane is \(\left(3 + \frac{2}{3}\right)x + y\left(-2 + \frac{10}{3}\right) + z\left(4 - \frac{4}{3}\right) - 7 + 6 = 0\)",
    r"\(\Rightarrow -11x - 4y - 8z + 3 = 0\)",
    r"So, \(\alpha + \beta + \gamma = -23\)"))

at(4)

q(6, "Conic Sections",
  p(r"The line \(12x\cos\theta + 5y\sin\theta = 60\) is tangent to which of the following curves ?"),
  opts(r"\(x^2 + y^2 = 169\)", r"\(144x^2 + 25y^2 = 3600\)", r"\(25x^2 + 12y^2 = 3600\)", r"\(x^2 + y^2 = 60\)"),
  ["B"],
  p(r"\(\frac{x\cos\theta}{5} + \frac{y\sin\theta}{12} = 1\) ..... (i)",
    r"\(\Rightarrow\) Let ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\)",
    r"\(\Rightarrow\) Equation of tangent at point \((a\cos\theta, b\sin\theta)\)",
    r"\(\frac{xa\cos\theta}{a^2} + \frac{yb\sin\theta}{b^2} = 1\)",
    r"\(\frac{x\cos\theta}{a} + \frac{y\sin\theta}{b} = 1\) ..... (ii)",
    r"Using equation (i) and (ii) \(\Rightarrow a = 5,\ b = 12\)",
    r"Equation of ellipse is \(\frac{x^2}{25} + \frac{y^2}{144} = 1\)"))

q(7, "Trigonometric Functions",
  p(r"A vertical pole fixed to the horizontal ground is divided in the ratio 3 : 7 by a mark on it with lower part shorter than the upper part. If the two parts subtend equal angles at a point on the ground 18m away from the base of the pole, then the height of the pole (in meters) is :"),
  opts(r"\(12\sqrt{15}\)", r"\(6\sqrt{10}\)", r"\(8\sqrt{10}\)", r"\(12\sqrt{10}\)"),
  ["D"],
  p(r"\(\tan\theta = \frac{x}{6}\)",
    r"\(\tan 2\theta = \frac{10x}{18} = \frac{5x}{9}\)",
    img(7, 4, (545, 1230, 745, 1405), "Right triangle AMB with the vertical pole AB on the left and M on the ground 18 away from A. C is the mark on the pole with AC = 3x and CB = 7x. The angles AMC and CMB are both marked theta."),
    r"\(\frac{5x}{9} = \frac{\frac{x}{3}}{1 - \frac{x^2}{36}}\)",
    r"\(\Rightarrow 5 = \frac{3}{1 - \frac{x^2}{36}}\)",
    r"\(1 - \frac{x^2}{36} = \frac{3}{5}\)",
    r"\(\frac{x^2}{36} = \frac{2}{5}\)",
    r"\(\Rightarrow x^2 = \frac{72}{5} \Rightarrow x = \frac{6\sqrt{2}}{\sqrt{5}}\)",
    r"\(\Rightarrow\) Length of pole \(= 10x = \frac{60\sqrt{2}}{\sqrt{5}} \times \frac{\sqrt{5}}{\sqrt{5}} = \frac{60\sqrt{10}}{5} = 12\sqrt{10}\)"))

at(5)

q(8, "Integrals",
  p(r"The integral \(\int \frac{1}{\sqrt[4]{(x - 1)^3(x + 2)^5}}dx\) is equal to :", "(where C is a constant of integration)"),
  opts(r"\(\frac{4}{3}\left(\frac{x - 1}{x + 2}\right)^{\frac{5}{4}} + C\)", r"\(\frac{4}{3}\left(\frac{x - 1}{x + 2}\right)^{\frac{1}{4}} + C\)",
       r"\(\frac{3}{4}\left(\frac{x - 2}{x + 1}\right)^{\frac{1}{4}} + C\)", r"\(\frac{3}{4}\left(\frac{x + 2}{x - 1}\right)^{\frac{5}{4}} + C\)"),
  ["B"],
  p(r"\(I = \int \frac{dx}{\sqrt[4]{(x - 1)^3(x + 2)^5}}\)",
    r"\(I = \int \frac{dx}{\left(\frac{x + 2}{x - 1}\right)^{5/4}(x - 1)^2}\)",
    r"Let \(\left(\frac{x + 2}{x - 1}\right) = t \Rightarrow \frac{-3}{(x - 1)^2}dx = dt\)",
    r"\(\Rightarrow I = \frac{-\frac{1}{3}t^{-1/4}}{-\frac{1}{4}} + C = \frac{4}{3}\left(\frac{x - 1}{x + 2}\right)^{1/4} + C\)"))

q(9, "Straight Lines",
  p(r"If p and q are the lengths of the perpendiculars from the origin on the lines, \(x\csc\alpha - y\sec\alpha = k\cot 2\alpha\) and \(x\sin\alpha + y\cos\alpha = k\sin 2\alpha\) respectively, then \(k^2\) is equal to :"),
  opts(r"\(p^2 + 4q^2\)", r"\(2p^2 + q^2\)", r"\(p^2 + 2q^2\)", r"\(4p^2 + q^2\)"),
  ["D"],
  p(r"\(L_1 : x\csc\alpha - y\sec\alpha = k\cot 2\alpha\)",
    r"\(\frac{x}{\sin\alpha} - \frac{y}{\cos\alpha} = k\frac{\cos 2\alpha}{\sin 2\alpha}\)",
    r"\(x\cos\alpha - y\sin\alpha = \frac{k}{2}\cos 2\alpha\)",
    r"Perpendicular distance from \((0, 0)\) is \(p = \frac{\left|0 - 0 - \frac{k}{2}\cos 2\alpha\right|}{\sqrt{\cos^2\alpha + \sin^2\alpha}}\)",
    r"\(\Rightarrow p^2 = \frac{k^2}{4}\cos^2 2\alpha\)",
    r"\(L_2 : x\sin\alpha + y\cos\alpha - k\sin 2\alpha = 0\)",
    r"Perpendicular distance from \((0, 0)\) is \(q = \frac{|0 + 0 - k\sin 2\alpha|}{\sqrt{\sin^2\alpha + \cos^2\alpha}}\)",
    r"\(\Rightarrow q^2 = k^2\sin^2 2\alpha\)",
    r"\(4p^2 + q^2 = k^2(\sin^2 2\alpha + \cos^2 2\alpha)\)",
    r"\(4p^2 + q^2 = k^2\)"))

at(6)

q(10, "Sequences and Series",
  p(r"The sum of 10 terms of the series \(\frac{3}{1^2 \times 2^2} + \frac{5}{2^2 \times 3^2} + \frac{7}{3^2 \times 4^2} + \ldots\) is :"),
  opts("1", r"\(\frac{143}{144}\)", r"\(\frac{120}{121}\)", r"\(\frac{99}{100}\)"),
  ["C"],
  p(r"\(\sum_{r=1}^{10}\frac{(2r + 1)}{r^2 \cdot (r + 1)^2}\)",
    r"\(= \sum_{r=1}^{10}\left\{\frac{1}{r^2} - \frac{1}{(r + 1)^2}\right\}\)",
    r"\(= \left(\frac{1}{1^2} - \frac{1}{2^2}\right) + \left(\frac{1}{2^2} - \frac{1}{3^2}\right) + \left(\frac{1}{3^2} - \frac{1}{4^2}\right) + \ldots + \left(\frac{1}{10^2} - \frac{1}{11^2}\right) = 1 - \frac{1}{121} = \frac{120}{121}\)"))

q(11, "Conic Sections",
  p(r"The length of the latus rectum of parabola, whose vertex and focus are on the positive x-axis at a distance R and S (\(\gt\) R) respectively from the origin, is :"),
  opts(r"\(2(S + R)\)", r"\(4(S + R)\)", r"\(4(S - R)\)", r"\(2(S - R)\)"),
  ["C"],
  p(r"\(y^2 = 4a(x - R)\)",
    r"\(y^2 = 4(S - R)(x - R)\)",
    r"Length of LR \(= 4(S - R)\)"))

at(7)

q(12, "Continuity and Differentiability",
  p(r"The function \(f(x) = |x^2 - 2x - 3| \cdot e^{|9x^2 - 12x + 4|}\) is not differentiable at exactly :"),
  opts("one point", "two points", "four points", "three points"),
  ["B"],
  p(r"\(f(x) = |x^2 - 2x - 3|\, e^{|(9x^2 - 12x + 4)|}\)",
    r"\(f(x) = \begin{cases} (x^2 - 2x - 3)\, e^{(3x - 2)^2} & -\infty \lt x \lt -1 \\ -(x^2 - 2x - 3)\, e^{(3x - 2)^2} & -1 \le x \le 3 \\ (x^2 - 2x - 3)\, e^{(3x - 2)^2} & 3 \lt x \lt \infty \end{cases}\)",
    r"Now, clearly non differentiable at \(x = -1, 3\)"))

q(13, "Limits and Derivatives",
  p(r"\(\lim_{x \to 0}\frac{\sin^2(\pi\cos^4 x)}{x^4}\) is equal to :"),
  opts(r"\(4\pi\)", r"\(2\pi^2\)", r"\(4\pi^2\)", r"\(\pi^2\)"),
  ["C"],
  p(r"\(\lim_{x \to 0}\frac{\sin^2(\pi(1 - \sin^2 x)^2)}{x^4}\)",
    r"\(= \lim_{x \to 0}\frac{\sin^2(\pi(1 + \sin^4 x - 2\sin^2 x))}{x^4} = \lim_{x \to 0}\frac{\sin^2(\pi - \pi(2\sin^2 x - \sin^4 x))}{x^4}\)",
    r"\(= \lim_{x \to 0}\frac{\sin^2(\pi(2\sin^2 x - \sin^4 x))}{x^4} = \lim_{x \to 0}\left(\frac{\sin[\pi(2\sin^2 x - \sin^4 x)]}{\pi(2\sin^2 x - \sin^4 x)}\right)^2 \cdot \frac{\pi^2(2\sin^2 x - \sin^4 x)^2}{x^4}\)",
    r"\(= \pi^2\lim_{x \to 0}\left(\frac{\sin x}{x}\right)^4 \cdot (2 - \sin^2 x)^2 = 4\pi^2\)"))

at(8)

q(14, "Continuity and Differentiability",
  p(r"If the function \(f(x) = \begin{cases} \frac{1}{x}\log_e\left(\frac{1 + \frac{x}{a}}{1 - \frac{x}{b}}\right), & x \lt 0 \\ k, & x = 0 \\ \frac{\cos^2 x - \sin^2 x - 1}{\sqrt{x^2 + 1} - 1}, & x \gt 0 \end{cases}\) is continuous at \(x = 0\), then \(\frac{1}{a} + \frac{1}{b} + \frac{4}{k}\) is equal to :"),
  opts("4", "-5", "5", "-4"),
  ["B"],
  p(r"LHL \(= \lim_{x \to 0^-}\frac{\log\left(\frac{1 + \frac{x}{a}}{1 - \frac{x}{b}}\right)}{x}\)",
    r"\(= \lim_{x \to 0^-}\frac{\log\left(1 + \frac{x}{a}\right) - \log\left(1 - \frac{x}{b}\right)}{x}\)",
    r"\(= \lim_{x \to 0^-}\frac{\log\left(1 + \frac{x}{a}\right)}{\frac{x}{a}} \times \frac{1}{a} - \frac{\log\left(1 - \frac{x}{b}\right)}{-\frac{x}{b}} \times -\frac{1}{b} = \frac{1}{b} + \frac{1}{a}\)",
    r"RHL \(= \lim_{x \to 0^+}\frac{\cos^2 x - \sin^2 x - 1}{\sqrt{x^2 + 1} - 1} \times \frac{\sqrt{x^2 + 1} + 1}{\sqrt{x^2 + 1} + 1}\)",
    r"\(= \lim_{x \to 0^+} -\frac{2\sin^2 x}{x^2}\left(\sqrt{x^2 + 1} + 1\right) = -4\)",
    r"So, \(\frac{1}{b} + \frac{1}{a} = k = -4 \Rightarrow \frac{1}{a} + \frac{1}{b} + \frac{4}{k} = -4 - 1 = -5\)"))

q(15, "Relations and Functions",
  p(r"Which of the following is <b>not</b> correct for relation R on the set of real numbers ?"),
  opts(r"\((x, y) \in R \Leftrightarrow |x - y| \le 1\) is reflexive and symmetric",
       r"\((x, y) \in R \Leftrightarrow 0 \lt |x| - |y| \le 1\) is neither transitive nor symmetric",
       r"\((x, y) \in R \Leftrightarrow |x| - |y| \le 1\) is reflexive but not symmetric",
       r"\((x, y) \in R \Leftrightarrow 0 \lt |x - y| \le 1\) is symmetric and transitive"),
  ["D"],
  p(r"\(0 \lt |x - y| \le 1\) and \(0 \lt |y - x| \le 1\), so it is symmetric",
    r"let \(0 \lt |x - y| \le 1\) ...... (1)",
    r"\((1, 2) \in R\) and \((2, 3) \in R\) satisfy the equation (1)",
    r"but \((1, 3) \notin R\), not satisfied",
    r"Hence \(0 \lt |x - y| \le 1\) is symmetric but not transitive relation"))

at(9)

q(16, "Trigonometric Functions",
  p(r"\(\csc 18^\circ\) is a root of the equation :"),
  opts(r"\(x^2 - 2x - 4 = 0\)", r"\(4x^2 + 2x - 1 = 0\)", r"\(x^2 - 2x + 4 = 0\)", r"\(x^2 + 2x - 4 = 0\)"),
  ["A"],
  p(r"\(\sin 18^\circ = \frac{\sqrt{5} - 1}{4}\)",
    r"\(\csc 18^\circ = \frac{4}{\sqrt{5} - 1} \times \frac{\sqrt{5} + 1}{\sqrt{5} + 1} = \sqrt{5} + 1\)",
    r"Hence equation \(x = \sqrt{5} + 1\)",
    r"\((x - 1)^2 = 5\)",
    r"\(x^2 - 2x - 4 = 0\)"))

q(17, "Determinants",
  p("If the following system of linear equations", r"\(2x + y + z = 5\)", r"\(x - y + z = 3\)", r"\(x + y + az = b\)", "has no solution, then :"),
  opts(r"\(a = \frac{1}{3},\ b \ne \frac{7}{3}\)", r"\(a \ne \frac{1}{3},\ b = \frac{7}{3}\)", r"\(a = -\frac{1}{3},\ b \ne \frac{7}{3}\)", r"\(a \ne -\frac{1}{3},\ b = \frac{7}{3}\)"),
  ["A"],
  p(r"\(D = \begin{vmatrix} 2 & 1 & 1 \\ 1 & -1 & 1 \\ 1 & 1 & a \end{vmatrix} = 0 \Rightarrow 2 - 1 - 3a = 0 \Rightarrow a = \frac{1}{3}\)",
    r"\(D_1 = \begin{vmatrix} 5 & 1 & 1 \\ 3 & -1 & 1 \\ b & 1 & a \end{vmatrix} = 2\left(b - \frac{7}{3}\right)\)",
    r"\(D_2 = \begin{vmatrix} 2 & 5 & 1 \\ 1 & 3 & 1 \\ 1 & b & a \end{vmatrix} = \frac{7}{3} - b\)",
    r"\(D_3 = \begin{vmatrix} 2 & 1 & 5 \\ 1 & -1 & 3 \\ 1 & 1 & b \end{vmatrix} = 7 - 3b\)",
    r"For the system to have no solution \(\Rightarrow b \ne \frac{7}{3}\)"))

at(10)

q(18, "Sequences and Series",
  p(r"Three number are in an increasing geometric progression with common ratio r. If the middle number is doubled, then the new numbers are in an arithmetic progression with common difference d. If the fourth term of GP is \(3r^2\), then \(r^2 - d\) is equal to :"),
  opts(r"\(7 - \sqrt{3}\)", r"\(7 + 3\sqrt{3}\)", r"\(7 - 7\sqrt{3}\)", r"\(7 + \sqrt{3}\)"),
  ["D"],
  p(r"\(\frac{a}{r},\ a,\ ar,\ 3r^2\ \rightarrow\) G.P.",
    r"and \(\frac{a}{r},\ 2a,\ ar\ \rightarrow\) A.P.",
    r"\(ar^2 = 3r^2\)",
    r"\(a = 3\)",
    r"\(4a = ar + \frac{a}{r}\)",
    r"\(4 = r + \frac{1}{r}\)",
    r"\(r^2 + 1 = 4r\)",
    r"\(r^2 - 4r + 1 = 0 \Rightarrow r = \frac{4 \pm \sqrt{12}}{2} = 2 + \sqrt{3},\ 2 - \sqrt{3}\) (\((2 - \sqrt{3})\) rejected)",
    r"\(d = 2a - \frac{a}{r} = a\left(2 - \frac{1}{r}\right) = 3\left(2 - \frac{1}{2 + \sqrt{3}}\right) = 3(2 - 2 + \sqrt{3}) = 3\sqrt{3}\)",
    r"Hence \(r^2 - d = (2 + \sqrt{3})^2 - (3\sqrt{3}) = 7 + \sqrt{3}\)"))

at(11)

q(19, "Integrals",
  p(r"Let f be a non-negative function in \([0, 1]\) and twice differentiable in \((0, 1)\). If \(\int_0^x \sqrt{1 - (f'(t))^2}\,dt = \int_0^x f(t)\,dt\), \(0 \le x \le 1\) and \(f(0) = 0\), then \(\lim_{x \to 0}\frac{1}{x^2}\int_0^x f(t)\,dt\) :"),
  opts("equal 1", "does not exist", "equals 0", r"equals \(\frac{1}{2}\)"),
  ["D"],
  p(r"\(\int_0^x \sqrt{1 - (f'(t))^2}\,dt = \int_0^x f(t)\,dt\)",
    r"Diff w.r.t. x",
    r"\(\sqrt{1 - (f'(x))^2} = f(x)\)",
    r"\(\Rightarrow 1 - (f'(x))^2 = (f(x))^2 \Rightarrow (f'(x))^2 = 1 - (f(x))^2\)",
    r"\(\Rightarrow \left(\frac{dy}{dx}\right)^2 = 1 - y^2 \Rightarrow \frac{dy}{dx} = \pm\sqrt{1 - y^2} \Rightarrow \frac{dy}{\sqrt{1 - y^2}} = \pm dx\)",
    r"by integration \(\sin^{-1} y = \pm x + C\)",
    r"\(\because y(0) = 0 \therefore C = 0\)",
    r"but f is non negative",
    r"\(\therefore \sin^{-1} y = x \Rightarrow y = \sin x\)",
    r"Now \(\lim_{x \to 0}\frac{1}{x^2}\int_0^x \sin t\,dt\)",
    r"\(\lim_{x \to 0}\left(\frac{1 - \cos x}{x^2}\right) = \frac{1}{2}\)"))

q(20, "Determinants",
  p(r"If \(a_r = \cos\frac{2r\pi}{9} + i\sin\frac{2r\pi}{9}\), \(r = 1, 2, 3, \ldots\), \(i = \sqrt{-1}\), then the determinant \(\begin{vmatrix} a_1 & a_2 & a_3 \\ a_4 & a_5 & a_6 \\ a_7 & a_8 & a_9 \end{vmatrix}\) is equal to :"),
  opts(r"\(a_2 a_6 - a_4 a_8\)", r"\(a_1 a_9 - a_3 a_7\)", r"\(a_9\)", r"\(a_5\)"),
  ["B"],
  p(r"\(\begin{vmatrix} a_1 & a_2 & a_3 \\ a_4 & a_5 & a_6 \\ a_7 & a_8 & a_9 \end{vmatrix} = \begin{vmatrix} e^{i\frac{2\pi}{9}} & e^{i\frac{4\pi}{9}} & e^{i\frac{6\pi}{9}} \\ e^{i\frac{8\pi}{9}} & e^{i\frac{10\pi}{9}} & e^{i\frac{12\pi}{9}} \\ e^{i\frac{14\pi}{9}} & e^{i\frac{16\pi}{9}} & e^{i\frac{18\pi}{9}} \end{vmatrix} = e^{i\left(\frac{2\pi}{9} + \frac{8\pi}{9} + \frac{14\pi}{9}\right)}\begin{vmatrix} 1 & e^{i\frac{2\pi}{9}} & e^{i\frac{4\pi}{9}} \\ 1 & e^{i\frac{2\pi}{9}} & e^{i\frac{4\pi}{9}} \\ 1 & e^{i\frac{2\pi}{9}} & e^{i\frac{4\pi}{9}} \end{vmatrix} = 0\)",
    r"Now \(a_1 = e^{i\frac{2\pi}{9}}\), \(a_9 = e^{i(2\pi)} = 1\)",
    r"\(a_1 a_9 - a_3 a_7 = e^{i\left(\frac{20\pi}{9}\right)} - e^{i\left(\frac{20\pi}{9}\right)} = 0\)"))

at(12)

q(21, "Integrals",
  p(r"Let \([t]\) denote the greatest integer \(\le t\). Then the value of \(8 \cdot \int_{-\frac{1}{2}}^{1}([2x] + |x|)\,dx\) is ________."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(I = \int_{-\frac{1}{2}}^{1}([2x] + |x|)\,dx\)",
    r"\(= \int_{-\frac{1}{2}}^{0}(-1 - x)\,dx + \int_0^{1/2}(0 + x)\,dx + \int_{1/2}^{1}(1 + x)\,dx\)",
    r"\(= \left(-x - \frac{x^2}{2}\right)_{-\frac{1}{2}}^{0} + \left(\frac{x^2}{2}\right)_0^{1/2} + \left(x + \frac{x^2}{2}\right)_{\frac{1}{2}}^{1}\)",
    r"\(= (0) - \left(+\frac{1}{2} - \frac{1}{8}\right) + \frac{1}{8} + \left(1 + \frac{1}{2}\right) - \left(\frac{1}{2} + \frac{1}{8}\right) = \frac{5}{8}\)",
    r"\(\Rightarrow 8\int_{-\frac{1}{2}}^{1}([2x] + |x|)\,dx = 5\)"),
  note=NUM.format(n=21, m=1))

q(22, "Permutations and Combinations",
  p(r"The number of six letter words (with or without meaning), formed using all the letters of the word 'VOWELS', so that all the consonants never come together, is ________."),
  [],
  {"value": 576, "tolerance": 0},
  p("VOWELS",
    "all the consonants never come together",
    "= Total - all consonants come together",
    r"\(= 6! - 4! \times 3! = 576\)"),
  note=NUM.format(n=22, m=2))

at(13)

q(23, "Probability",
  p(r"An electric instrument consists of two units. Each unit must function independently for the instrument to operate. The probability that the first unit functions is 0.9 and that of the second unit is 0.8. The instrument is switched on and it fails to operate. If the probability that only the first unit failed and second unit is functioning is p. then 98 p is equal to ________."),
  [],
  {"value": 28, "tolerance": 0},
  p(r"\(E_1\) = first unit is working",
    r"\(E_2\) = second unit is working",
    r"\(P(E_1) = 0.9\), \(P(E_2) = 0.8\)",
    r"\(P(\bar{E}_1) = 0.1\), \(P(\bar{E}_2) = 0.2\)",
    r"\(P = \frac{0.8 \times 0.1}{0.1 \times 0.2 + 0.9 \times 0.2 + 0.1 \times 0.8} = \frac{8}{28}\)",
    r"So, \(98P = 98 \times \frac{8}{28} = 28\)"),
  note=NUM.format(n=23, m=3))

q(24, "Binomial Theorem",
  p(r"If \(\left(\frac{3^6}{4^4}\right)k\) is the term, independent of x, in the binomial expansion of \(\left(\frac{x}{4} - \frac{12}{x^2}\right)^{12}\), then k is equal to ________."),
  [],
  {"value": 55, "tolerance": 0},
  p(r"\(T_{r+1} = {}^{12}C_r\left(\frac{x}{4}\right)^{12-r}\left(-\frac{12}{x^2}\right)^r = {}^{12}C_r\left(\frac{1}{4}\right)^{12-r}(-12)^r\, x^{12-r-2r}\)",
    r"\(\Rightarrow 12 - 3r = 0\)",
    r"\(\Rightarrow r = 4\)",
    r"So term independent from x is \(T_5 = {}^{12}C_4 \cdot \frac{1}{4^8} \cdot 3^4 \cdot 4^4 = {}^{12}C_4 \cdot \frac{3^4}{4^4} = 55 \times \frac{3^6}{4^4}\)"),
  note=NUM.format(n=24, m=4))

q(25, "Three Dimensional Geometry",
  p(r"The square of the distance of the point of intersection of the line \(\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z + 1}{6}\) and the plane \(2x - y + z = 6\) from the point \((-1, -1, 2)\) is ________."),
  [],
  {"value": 61, "tolerance": 0},
  p("Equation of line",
    r"\(\frac{x - 1}{2} = \frac{y - 2}{3} = \frac{z + 1}{6} = \lambda\)",
    r"\(\Rightarrow\) Let \(P(2\lambda + 1,\ 3\lambda + 2,\ 6\lambda - 1)\) is point of intersection of line and plane",
    r"\(\Rightarrow 2(2\lambda + 1) - 3\lambda - 2 + 6\lambda - 1 = 6\)",
    r"\(7\lambda = 7 \Rightarrow \lambda = 1\)",
    r"Point \(P(3, 5, 5)\)",
    r"Square of distance from point \((-1, -1, 2)\) is \(= 4^2 + 6^2 + 3^2 = 61\)"),
  note=NUM.format(n=25, m=5))

at(14)

q(26, "Conic Sections",
  p(r"If the variable line \(3x + 4y = \alpha\) lies between the two circles \((x - 1)^2 + (y - 1)^2 = 1\) and \((x - 9)^2 + (y - 1)^2 = 4\), without intercepting a chord on either circle, then the sum of all the integral values of \(\alpha\) is ________."),
  [],
  {"value": 165, "tolerance": 0},
  p(img(26, 14, (210, 375, 770, 660), "Two circles: one with centre (1, 1) and radius 1 touching the x-axis, the other with centre (9, 1) and radius 2, and the line 3x + 4y = alpha running between them from lower left to upper right"),
    "Line lies between the two circle",
    r"\((10 - \alpha)(31 - \alpha) \lt 0\)",
    r"\(10 \lt \alpha \lt 31\) ....... (1)",
    "As well as line can be tangent to the circle",
    r"\(P_1 \Rightarrow\) (distance of \((1, 1)\) from line)",
    r"\(P_2 \Rightarrow\) (distance of \((9, 1)\) from line)",
    r"\(P_1 \ge r_1 \Rightarrow |7 - \alpha| \ge 10 \Rightarrow \alpha \in (-\infty, -3] \cup [17, \infty)\) ........ (2)",
    r"\(P_2 \ge r_2 \Rightarrow |31 - \alpha| \ge 10 \Rightarrow \alpha \in (-\infty, 21] \cup [41, \infty)\) ........ (3)",
    r"\((1) \cap (2) \cap (3) \Rightarrow 17 \le \alpha \le 21\)",
    r"sum of integer value of \(\alpha = 17 + 18 + \ldots + 21 = \frac{5}{2}(38) = 95\)"),
  note=NUM.format(n=26, m=6) + " The printed working writes \\(|7 - \\alpha| \\ge 10\\) for the first circle; it should be \\(|7 - \\alpha| \\ge 5\\) (distance \\(\\frac{|7 - \\alpha|}{5} \\ge 1\\)), which gives the interval shown. The answer is not affected.")

q(27, "Complex Numbers and Quadratic Equations",
  p(r"A point z moves in the complex plane such that \(\arg\left(\frac{z - 2}{z + 2}\right) = \frac{\pi}{4}\), then the minimum value of \(|z - 9\sqrt{2} - 2i|^2\) is equal to ________."),
  [],
  {"value": 98, "tolerance": 0},
  p(r"\(\arg\left(\frac{z - 2}{z + 2}\right) = \frac{\pi}{4}\)",
    r"\(\Rightarrow \arg\left(\frac{x + iy - 2}{x + iy + 2}\right) = \frac{\pi}{4}\)",
    r"\(\Rightarrow \arg\left(\left(\frac{x + iy - 2}{x + iy + 2}\right)\left(\frac{x + 2 - iy}{x + 2 - iy}\right)\right) = \frac{\pi}{4}\)",
    r"\(\arg\left(\frac{x^2 + y^2 - 4 + 4iy}{(x + 2)^2 + y^2}\right) = \frac{\pi}{4}\)",
    r"\(\Rightarrow \frac{x^2 + y^2 - 4}{4y} = 1\)",
    r"\(x^2 + (y - 2)^2 = 8\) .......... (1)",
    r"Equation (1) is represent circle, whose centre \((0, 2)\) and radius \(2\sqrt{2}\)",
    r"Minimum distance \(d = |AC - r|\)",
    r"given point \(A(9\sqrt{2}, 2)\), \(|AC - r| = \left|9\sqrt{2} - 2\sqrt{2}\right| = 7\sqrt{2}\)",
    r"\(\Rightarrow\) square of distance \(= d^2 = \left(7\sqrt{2}\right)^2 = 98\)"),
  note=NUM.format(n=27, m=7))

at(15)

q(28, "Application of Derivatives",
  p(r"If 'R' is the least value of 'a' such that the function \(f(x) = x^2 + ax + 1\) is increasing on \([1, 2]\) and 'S' is the greatest value of 'a' such that the function \(f(x) = x^2 + ax + 1\) is decreasing on \([1, 2]\), then the value of \(|R - S|\) is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"If \(f'(x) = 2x + a \ge 0\ \forall\ x \in [1, 2] \Rightarrow a \ge -2x\ \forall\ x \in [1, 2]\)",
    r"\(a_{min} = R = -2\)",
    r"If \(f'(x) \le 0\ \forall\ x \in [1, 2] \Rightarrow 2x + a \le 0 \Rightarrow a \le -2x\ \forall\ x \in [1, 2]\)",
    r"\(a \le -4\)",
    r"\(a_{max} = S = -4\)",
    r"\(|R - S| = 2\)",
    r"<b>Alternate :</b>",
    r"If \(f(x)\) is increasing for all \(x \in [1, 2]\) then \(-\frac{a}{2} \le 1 \Rightarrow a \ge -2 \Rightarrow R = -2\)",
    r"If \(f(x)\) is decreasing for \(x \in [1, 2]\), then \(-\frac{a}{2} \ge 2 \Rightarrow a \le -4 \Rightarrow S = -4\)",
    r"\(|R - S| = 2\)"),
  note=NUM.format(n=28, m=8))

q(29, "Differential Equations",
  p(r"If \(x\phi(x) = \int_5^x (3t^2 - 2\phi'(t))\,dt\), \(x \gt -2\) and \(\phi(0) = 4\), then \(\phi(2)\) is ________."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(x\phi(x) = \int_5^x (3t^2 - 2\phi'(t))\,dt\)",
    r"\(\phi(0) = 4\), \(x \gt -2\)",
    r"\(\Rightarrow x\phi'(x) + 1\phi(x) = 3x^2 - 2\phi'(x)\)",
    r"\(\Rightarrow (x + 2)\phi'(x) + \phi(x) = 3x^2\)",
    r"\(\Rightarrow\) I.F. \(= e^{\int\left(\frac{1}{x + 2}\right)dx} = x + 2\)",
    r"\(\Rightarrow \phi(x) \cdot (x + 2) = \int (x + 2)\left(\frac{3x^2}{x + 2}\right)dx\)",
    r"\(\Rightarrow \phi(x)\cdot(x + 2) = x^3 + c\)",
    r"\(\Rightarrow \phi(0) = 4,\ c = 8\)",
    r"\(\Rightarrow \phi(2) = \frac{8 + 8}{4} = 4\)"),
  note=NUM.format(n=29, m=9))

at(16)

q(30, "Statistics",
  p(r"The mean of 10 numbers \(7 \times 8,\ 10 \times 10,\ 13 \times 12,\ 16 \times 14,\ \ldots\) is ________."),
  [],
  {"value": 398, "tolerance": 0},
  p(r"\(\sum_{r=1}^{10}(3r + 4)(2r + 6)\)",
    r"\(= \sum_{r=1}^{10}(6r^2 + 26r + 24) = 6\sum_{r=1}^{10} r^2 + 26\sum_{r=1}^{10} r + \sum_{r=1}^{10} 24 = 6\left\{\frac{10 \cdot 11 \cdot 21}{6}\right\} + 26\left\{\frac{10 \cdot 11}{2}\right\} + 240\)",
    r"\(= 2310 + 1430 + 240 = 3980\)",
    r"mean \(= 398\)"),
  note=NUM.format(n=30, m=10))

paper.save()
