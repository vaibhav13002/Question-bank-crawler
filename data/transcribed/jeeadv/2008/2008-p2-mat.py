"""JEE Advanced 2008 Paper 2, Maths (Q1 - Q21 as printed), from the archived official paper with answers.
Skipped (matrix-match grid, no options): Q20, Q21."""
from transcribe.kit import Paper, opts, p

paper = Paper("2008-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Complex Numbers and Quadratic Equations",
  p(r"A particle \(P\) starts from the point \(z_0 = 1 + 2i\), where \(i = \sqrt{-1}\). It moves first horizontally away from origin by 5 units and then vertically away from origin by 3 units to reach a point \(z_1\). From \(z_1\) the particle moves \(\sqrt{2}\) units in the direction of the vector \(\hat{i} + \hat{j}\) and then it moves through an angle \(\frac{\pi}{2}\) in anticlockwise direction on a circle with centre at origin, to reach a point \(z_2\). The point \(z_2\) is given by"),
  opts(r"\(6 + 7i\)", r"\(-7 + 6i\)", r"\(7 + 6i\)", r"\(-6 + 7i\)"),
  ["D"], None)

q(2, "Relations and Functions",
  p(r"Let the function \(g: (-\infty, \infty) \to \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)\) be given by \(g(u) = 2\tan^{-1}(e^u) - \frac{\pi}{2}\). Then, \(g\) is"),
  opts(r"even and is strictly increasing in \((0, \infty)\)", r"odd and is strictly decreasing in \((-\infty, \infty)\)",
       r"odd and is strictly increasing in \((-\infty, \infty)\)", r"neither even nor odd, but is strictly increasing in \((-\infty, \infty)\)"),
  ["C"], None)

q(3, "Conic Sections",
  p(r"Consider a branch of the hyperbola",
    r"\[x^2 - 2y^2 - 2\sqrt{2}\,x - 4\sqrt{2}\,y - 6 = 0\]",
    r"with vertex at the point \(A\). Let \(B\) be one of the end points of its latus rectum. If \(C\) is the focus of the hyperbola nearest to the point \(A\), then the area of the triangle \(ABC\) is"),
  opts(r"\(1 - \sqrt{\frac{2}{3}}\)", r"\(\sqrt{\frac{3}{2}} - 1\)", r"\(1 + \sqrt{\frac{2}{3}}\)", r"\(\sqrt{\frac{3}{2}} + 1\)"),
  ["B"], None)

q(4, "Application of Integrals",
  p(r"The area of the region between the curves \(y = \sqrt{\frac{1 + \sin x}{\cos x}}\) and \(y = \sqrt{\frac{1 - \sin x}{\cos x}}\) bounded by the lines \(x = 0\) and \(x = \frac{\pi}{4}\) is"),
  opts(r"\(\int_0^{\sqrt{2}-1} \frac{t}{(1+t^2)\sqrt{1-t^2}}\,dt\)", r"\(\int_0^{\sqrt{2}-1} \frac{4t}{(1+t^2)\sqrt{1-t^2}}\,dt\)",
       r"\(\int_0^{\sqrt{2}+1} \frac{4t}{(1+t^2)\sqrt{1-t^2}}\,dt\)", r"\(\int_0^{\sqrt{2}+1} \frac{t}{(1+t^2)\sqrt{1-t^2}}\,dt\)"),
  ["B"], None)

at(2)

q(5, "Straight Lines",
  p(r"Consider three points \(P = (-\sin(\beta - \alpha), -\cos\beta)\), \(Q = (\cos(\beta - \alpha), \sin\beta)\) and \(R = (\cos(\beta - \alpha + \theta), \sin(\beta - \theta))\), where \(0 \lt \alpha, \beta, \theta \lt \frac{\pi}{4}\). Then,"),
  opts(r"\(P\) lies on the line segment \(RQ\)", r"\(Q\) lies on the line segment \(PR\)", r"\(R\) lies on the line segment \(QP\)", r"\(P, Q, R\) are non-collinear"),
  ["D"], None)

q(6, "Probability",
  p(r"An experiment has 10 equally likely outcomes. Let \(A\) and \(B\) be two non-empty events of the experiment. If \(A\) consists of 4 outcomes, the number of outcomes that \(B\) must have so that \(A\) and \(B\) are independent, is"),
  opts("2, 4 or 8", "3, 6 or 9", "4 or 8", "5 or 10"),
  ["D"], None)

q(7, "Vector Algebra",
  p(r"Let two non-collinear unit vectors \(\hat{a}\) and \(\hat{b}\) form an acute angle. A point \(P\) moves so that at any time \(t\) the position vector \(\overrightarrow{OP}\) (where \(O\) is the origin) is given by \(\hat{a}\cos t + \hat{b}\sin t\). When \(P\) is farthest from origin \(O\), let \(M\) be the length of \(\overrightarrow{OP}\) and \(\hat{u}\) be the unit vector along \(\overrightarrow{OP}\). Then,"),
  opts(r"\(\hat{u} = \frac{\hat{a} + \hat{b}}{|\hat{a} + \hat{b}|}\) and \(M = (1 + \hat{a}\cdot\hat{b})^{1/2}\)",
       r"\(\hat{u} = \frac{\hat{a} - \hat{b}}{|\hat{a} - \hat{b}|}\) and \(M = (1 + \hat{a}\cdot\hat{b})^{1/2}\)",
       r"\(\hat{u} = \frac{\hat{a} + \hat{b}}{|\hat{a} + \hat{b}|}\) and \(M = (1 + 2\hat{a}\cdot\hat{b})^{1/2}\)",
       r"\(\hat{u} = \frac{\hat{a} - \hat{b}}{|\hat{a} - \hat{b}|}\) and \(M = (1 + 2\hat{a}\cdot\hat{b})^{1/2}\)"),
  ["A"], None)

q(8, "Integrals",
  p(r"Let",
    r"\[I = \int \frac{e^x}{e^{4x} + e^{2x} + 1}\,dx, \quad J = \int \frac{e^{-x}}{e^{-4x} + e^{-2x} + 1}\,dx.\]",
    r"Then, for an arbitrary constant \(C\), the value of \(J - I\) equals"),
  opts(r"\(\frac{1}{2}\log\left(\frac{e^{4x} - e^{2x} + 1}{e^{4x} + e^{2x} + 1}\right) + C\)", r"\(\frac{1}{2}\log\left(\frac{e^{2x} + e^{x} + 1}{e^{2x} - e^{x} + 1}\right) + C\)",
       r"\(\frac{1}{2}\log\left(\frac{e^{2x} - e^{x} + 1}{e^{2x} + e^{x} + 1}\right) + C\)", r"\(\frac{1}{2}\log\left(\frac{e^{4x} + e^{2x} + 1}{e^{4x} - e^{2x} + 1}\right) + C\)"),
  ["C"], None)

at(3)

q(9, "Continuity and Differentiability",
  p(r"Let \(g(x) = \log f(x)\) where \(f(x)\) is a twice differentiable positive function on \((0, \infty)\) such that \(f(x+1) = x\,f(x)\). Then, for \(N = 1, 2, 3, \ldots\),",
    r"\[g''\left(N + \frac{1}{2}\right) - g''\left(\frac{1}{2}\right) =\]"),
  opts(r"\(-4\left\{1 + \frac{1}{9} + \frac{1}{25} + \cdots + \frac{1}{(2N-1)^2}\right\}\)", r"\(4\left\{1 + \frac{1}{9} + \frac{1}{25} + \cdots + \frac{1}{(2N-1)^2}\right\}\)",
       r"\(-4\left\{1 + \frac{1}{9} + \frac{1}{25} + \cdots + \frac{1}{(2N+1)^2}\right\}\)", r"\(4\left\{1 + \frac{1}{9} + \frac{1}{25} + \cdots + \frac{1}{(2N+1)^2}\right\}\)"),
  ["A"], None)

AR = opts("STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is a correct explanation for STATEMENT-1",
          "STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is NOT a correct explanation for STATEMENT-1",
          "STATEMENT-1 is True, STATEMENT-2 is False",
          "STATEMENT-1 is False, STATEMENT-2 is True")

q(10, "Sequences and Series",
  p(r"Suppose four distinct positive numbers \(a_1, a_2, a_3, a_4\) are in G.P. Let \(b_1 = a_1\), \(b_2 = b_1 + a_2\), \(b_3 = b_2 + a_3\) and \(b_4 = b_3 + a_4\).",
    r"STATEMENT-1: The numbers \(b_1, b_2, b_3, b_4\) are neither in A.P. nor in G.P.",
    "and",
    r"STATEMENT-2: The numbers \(b_1, b_2, b_3, b_4\) are in H.P."),
  AR, ["C"], None)

q(11, "Complex Numbers and Quadratic Equations",
  p(r"Let \(a, b, c, p, q\) be real numbers. Suppose \(\alpha, \beta\) are the roots of the equation \(x^2 + 2px + q = 0\) and \(\alpha, \frac{1}{\beta}\) are the roots of the equation \(ax^2 + 2bx + c = 0\), where \(\beta^2 \notin \{-1, 0, 1\}\).",
    r"STATEMENT-1: \((p^2 - q)(b^2 - ac) \ge 0\)",
    "and",
    r"STATEMENT-2: \(b \ne pa\) or \(c \ne qa\)"),
  AR, ["B"], None)

at(4)

q(12, "Straight Lines",
  p(r"Consider",
    r"\(L_1: 2x + 3y + p - 3 = 0\)",
    r"\(L_2: 2x + 3y + p + 3 = 0\),",
    r"where \(p\) is a real number, and \(C: x^2 + y^2 + 6x - 10y + 30 = 0\).",
    r"STATEMENT-1: If line \(L_1\) is a chord of circle \(C\), then line \(L_2\) is not always a diameter of circle \(C\).",
    "and",
    r"STATEMENT-2: If line \(L_1\) is a diameter of circle \(C\), then line \(L_2\) is not a chord of circle \(C\)."),
  AR, ["C"], None)

q(13, "Differential Equations",
  p(r"Let a solution \(y = y(x)\) of the differential equation",
    r"\[x\sqrt{x^2 - 1}\,dy - y\sqrt{y^2 - 1}\,dx = 0\]",
    r"satisfy \(y(2) = \frac{2}{\sqrt{3}}\).",
    r"STATEMENT-1: \(y(x) = \sec\left(\sec^{-1} x - \frac{\pi}{6}\right)\)",
    "and",
    r"STATEMENT-2: \(y(x)\) is given by",
    r"\[\frac{1}{y} = \frac{2\sqrt{3}}{x} - \sqrt{1 - \frac{1}{x^2}}\]"),
  AR, ["C"], None)

at(5)

PA = (r"Consider the function \(f: (-\infty, \infty) \to (-\infty, \infty)\) defined by",
      r"\[f(x) = \frac{x^2 - ax + 1}{x^2 + ax + 1}, \quad 0 \lt a \lt 2.\]")

q(14, "Application of Derivatives",
  p(*PA, "Which of the following is true?"),
  opts(r"\((2+a)^2 f''(1) + (2-a)^2 f''(-1) = 0\)", r"\((2-a)^2 f''(1) - (2+a)^2 f''(-1) = 0\)",
       r"\(f'(1)f'(-1) = (2-a)^2\)", r"\(f'(1)f'(-1) = -(2+a)^2\)"),
  ["A"], None)

q(15, "Application of Derivatives",
  p(*PA, "Which of the following is true?"),
  opts(r"\(f(x)\) is decreasing on \((-1, 1)\) and has a local minimum at \(x = 1\)", r"\(f(x)\) is increasing on \((-1, 1)\) and has a local maximum at \(x = 1\)",
       r"\(f(x)\) is increasing on \((-1, 1)\) but has neither a local maximum nor a local minimum at \(x = 1\)",
       r"\(f(x)\) is decreasing on \((-1, 1)\) but has neither a local maximum nor a local minimum at \(x = 1\)"),
  ["A"], None)

q(16, "Application of Derivatives",
  p(*PA, r"Let",
    r"\[g(x) = \int_0^{e^x} \frac{f'(t)}{1 + t^2}\,dt.\]",
    "Which of the following is true?"),
  opts(r"\(g'(x)\) is positive on \((-\infty, 0)\) and negative on \((0, \infty)\)", r"\(g'(x)\) is negative on \((-\infty, 0)\) and positive on \((0, \infty)\)",
       r"\(g'(x)\) changes sign on both \((-\infty, 0)\) and \((0, \infty)\)", r"\(g'(x)\) does not change sign on \((-\infty, \infty)\)"),
  ["B"], None)

at(6)

PB = (r"Consider the lines",
      r"\[L_1: \frac{x+1}{3} = \frac{y+2}{1} = \frac{z+1}{2}\]",
      r"\[L_2: \frac{x-2}{1} = \frac{y+2}{2} = \frac{z-3}{3}\]")

q(17, "Three Dimensional Geometry",
  p(*PB, r"The unit vector perpendicular to both \(L_1\) and \(L_2\) is"),
  opts(r"\(\frac{-\hat{i} + 7\hat{j} + 7\hat{k}}{\sqrt{99}}\)", r"\(\frac{-\hat{i} - 7\hat{j} + 5\hat{k}}{5\sqrt{3}}\)",
       r"\(\frac{-\hat{i} + 7\hat{j} + 5\hat{k}}{5\sqrt{3}}\)", r"\(\frac{7\hat{i} - 7\hat{j} - \hat{k}}{\sqrt{99}}\)"),
  ["B"], None)

q(18, "Three Dimensional Geometry",
  p(*PB, r"The shortest distance between \(L_1\) and \(L_2\) is"),
  opts("0", r"\(\frac{17}{\sqrt{3}}\)", r"\(\frac{41}{5\sqrt{3}}\)", r"\(\frac{17}{5\sqrt{3}}\)"),
  ["D"], None)

q(19, "Three Dimensional Geometry",
  p(*PB, r"The distance of the point \((1, 1, 1)\) from the plane passing through the point \((-1, -2, -1)\) and whose normal is perpendicular to both the lines \(L_1\) and \(L_2\) is"),
  opts(r"\(\frac{2}{\sqrt{75}}\)", r"\(\frac{7}{\sqrt{75}}\)", r"\(\frac{13}{\sqrt{75}}\)", r"\(\frac{23}{\sqrt{75}}\)"),
  ["C"], None)

paper.save()
