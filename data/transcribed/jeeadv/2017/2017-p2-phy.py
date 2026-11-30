"""JEE Advanced 2017 Paper 2, Physics (Q1 - Q18 as printed), from the official question paper; answers are the official ones printed under each question; solutions are Resonance's (Code 8 paper), matched to each question by content, with option letters changed to this paper's order."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-p2-phy")
q, img, at = paper.q, paper.img, paper.at
S = "sol"

at(1)

q(1, "Motion in a Straight Line",
  p(r"Consider an expanding sphere of instantaneous radius \(R\) whose total mass remains constant. The expansion is such that the <i>instantaneous</i> density \(\rho\) remains uniform throughout the volume. The rate of fractional change in density \(\left(\frac{1}{\rho}\frac{d\rho}{dt}\right)\) is constant. The velocity \(v\) of any point on the surface of the expanding sphere is proportional to"),
  opts(r"\(R\)", r"\(R^3\)", r"\(\frac{1}{R}\)", r"\(R^{2/3}\)"),
  ["A"],
  p(r"\(m = \frac{4\pi R^3}{3}\times\rho\)",
    r"\(\ln(m) = \ln\left(\frac{4\pi}{3}\right) + \ln(\rho) + 3\ln(R)\)",
    r"\(0 = 0 + \frac{1}{\rho}\frac{d\rho}{dt} + \frac{3}{R}\frac{dR}{dt}\)",
    r"\(\Rightarrow \left(\frac{dR}{dt}\right) = v \propto -R\times\frac{1}{\rho}\left(\frac{d\rho}{dt}\right)\)",
    r"\(v \propto R\)"))

at(2)

q(2, "System of Particles and Rotational Motion",
  p(r"Consider regular polygons with number of sides \(n = 3, 4, 5, \ldots\) as shown in the figure. The center of mass of all the polygons is at height \(h\) from the ground. They roll on a horizontal surface about the leading vertex without slipping and sliding as depicted. The maximum increase in height of the locus of the center of mass for each polygon is \(\Delta\). Then \(\Delta\) depends on \(n\) and \(h\) as",
    img(2, 2, (200, 360, 1045, 570), "three regular polygons (a triangle, a square and a pentagon) each with its centre of mass at height h above the ground, shown rolling about the leading vertex, with the next position drawn dashed")),
  opts(r"\(\Delta = h\sin^2\left(\frac{\pi}{n}\right)\)",
       r"\(\Delta = h\left(\frac{1}{\cos\left(\frac{\pi}{n}\right)} - 1\right)\)",
       r"\(\Delta = h\sin\left(\frac{2\pi}{n}\right)\)",
       r"\(\Delta = h\tan^2\left(\frac{\pi}{2n}\right)\)"),
  ["B"],
  p(img(2, 8, (170, 760, 560, 1010), "the centre of mass at its highest point, at distance R from the leading vertex, with height h before rolling and the angle pi/n between the vertical and R", src=S),
    r"\(\cos\left(\frac{\pi}{n}\right) = \frac{h}{R}\)",
    r"\(\Delta = R - h = \frac{h}{\cos\left(\frac{\pi}{n}\right)} - h\)",
    r"\(= h\left[\frac{1}{\cos\left(\frac{\pi}{n}\right)} - 1\right]\)"))

at(3)

q(3, "Dual Nature of Radiation and Matter",
  p(r"A photoelectric material having work-function \(\phi_0\) is illuminated with light of wavelength \(\lambda\ \left(\lambda \lt \frac{hc}{\phi_0}\right)\). The fastest photoelectron has a de Broglie wavelength \(\lambda_d\). A change in wavelength of the incident light by \(\Delta\lambda\) results in a change \(\Delta\lambda_d\) in \(\lambda_d\). Then the ratio \(\Delta\lambda_d/\Delta\lambda\) is proportional to"),
  opts(r"\(\lambda_d/\lambda\)", r"\(\lambda_d^2/\lambda^2\)", r"\(\lambda_d^3/\lambda\)", r"\(\lambda_d^3/\lambda^2\)"),
  ["D"],
  p(r"\(\frac{hc}{\lambda} = W + KE_{max}\)",
    r"\(KE = \frac{P^2}{2m_e} = \frac{h^2}{2m_e\lambda_d^2}\)",
    r"\(\frac{hc}{\lambda} = \phi_0 + \frac{h^2}{2m_e\lambda_d^2}\)",
    r"\(-\frac{hc}{\lambda^2}d\lambda = 0 + \frac{h^2}{2m_e}\frac{(-2)}{\lambda_d^3}d\lambda_d\)",
    r"\(\frac{d\lambda_d}{d\lambda} = \frac{2m_e\lambda_d^3}{h^2\times\lambda^2}\cdot hc\)",
    r"\(\frac{d\lambda_d}{d\lambda} \propto \frac{\lambda_d^3}{\lambda^2}\)"))

q(4, "Moving Charges and Magnetism",
  p(r"A symmetric star shaped conducting wire loop is carrying a steady state current \(I\) as shown in the figure. The distance between the diametrically opposite vertices of the star is \(4a\). The magnitude of the magnetic field at the center of the loop is",
    img(4, 3, (490, 485, 740, 700), "a six-pointed star shaped wire loop carrying current I (arrow on the upper left edge), with the distance 4a marked between two opposite vertices")),
  opts(r"\(\frac{\mu_0 I}{4\pi a}\,6\left[\sqrt{3} - 1\right]\)",
       r"\(\frac{\mu_0 I}{4\pi a}\,6\left[\sqrt{3} + 1\right]\)",
       r"\(\frac{\mu_0 I}{4\pi a}\,3\left[\sqrt{3} - 1\right]\)",
       r"\(\frac{\mu_0 I}{4\pi a}\,3\left[2 - \sqrt{3}\right]\)"),
  ["A"],
  p(img(4, 4, (170, 170, 500, 385), "the star with the angles 60 degrees and 30 degrees at the centre marked for one wire, and the distances a, a, a, a along the vertical of length 4a", src=S),
    r"Total magnetic field at centre = 12 times magnetic field due to one wire",
    r"\(B = \frac{12\mu_0 I}{4\pi a}\left[\sin 60^\circ - \sin 30^\circ\right] = \frac{\mu_0 I}{4\pi a}\times 12\left[\frac{\sqrt{3}}{2} - \frac{1}{2}\right]\)",
    r"\(\Rightarrow B = \frac{\mu_0 I}{4\pi a}\times 6\left(\sqrt{3} - 1\right)\)"))

at(4)

q(5, "Motion in a Plane",
  p(r"Three vectors \(\vec{P}\), \(\vec{Q}\) and \(\vec{R}\) are shown in the figure. Let \(S\) be any point on the vector \(\vec{R}\). The distance between the points \(P\) and \(S\) is \(b|\vec{R}|\). The general relation among vectors \(\vec{P}\), \(\vec{Q}\) and \(\vec{S}\) is",
    img(5, 4, (440, 290, 830, 610), "axes X and Y with vectors P and Q from the origin O to points P and Q, the vector R = Q - P joining P to Q, and a point S on R at distance b|R| from P with the vector S drawn from O")),
  opts(r"\(\vec{S} = (1-b)\vec{P} + b\vec{Q}\)",
       r"\(\vec{S} = (b-1)\vec{P} + b\vec{Q}\)",
       r"\(\vec{S} = (1-b^2)\vec{P} + b\vec{Q}\)",
       r"\(\vec{S} = (1-b)\vec{P} + b^2\vec{Q}\)"),
  ["A"],
  p(r"\(\vec{S} = \vec{P} + b\vec{R} = \vec{P} + b(\vec{Q} - \vec{P}) = \vec{P}(1-b) + b\vec{Q}\)"))

at(5)

q(6, "Gravitation",
  p(r"A rocket is launched normal to the surface of the Earth, away from the Sun, along the line joining the Sun and the Earth. The Sun is \(3\times10^5\) times heavier than the Earth and is at a distance \(2.5\times10^4\) times larger than the radius of the Earth. The escape velocity from Earth's gravitational field is \(v_e = 11.2\) km s<sup>&minus;1</sup>. The minimum initial velocity (\(v_S\)) required for the rocket to be able to leave the <i>Sun-Earth system</i> is closest to",
    "(<i>Ignore the rotation and revolution of the Earth and the presence of any other planet</i>)"),
  opts(r"\(v_S = 22\) km s<sup>&minus;1</sup>", r"\(v_S = 42\) km s<sup>&minus;1</sup>", r"\(v_S = 62\) km s<sup>&minus;1</sup>", r"\(v_S = 72\) km s<sup>&minus;1</sup>"),
  ["B"],
  p(img(6, 6, (170, 170, 600, 300), "the Earth of mass M_e and radius R with the Sun of mass M_s at a distance 2.5 x 10^4 R on the right and the rocket of mass m on the left", src=S),
    r"Given \(\sqrt{\frac{2GM_e}{R}} = 11.2\) km/s",
    r"\(\frac{1}{2}mv^2 - \frac{GmM_e}{R} - \frac{GM_s m}{2.5\times10^4 R} \geq 0\)",
    r"for \(v = v_e\)",
    r"\(v_e^2 = \frac{2GM_e}{R} + \frac{2GM_s}{2.5\times10^4 R}\)",
    r"\(= \frac{2GM_e}{R} + \frac{6\times10^5\, GM_e}{2.5\times10^4 R}\)",
    r"\(= \frac{GM_e}{R}(2 + 24)\)",
    r"\(= \sqrt{\frac{26GM_e}{R}} = 40.4\) km/sec."))

q(7, "Units and Measurement",
  p(r"A person measures the depth of a well by measuring the time interval between dropping a stone and receiving the sound of impact with the bottom of the well. The error in his measurement of time is \(\delta T = 0.01\) seconds and he measures the depth of the well to be \(L = 20\) meters. Take the acceleration due to gravity \(g = 10\ \text{ms}^{-2}\) and the velocity of sound is \(300\ \text{ms}^{-1}\). Then the fractional error in the measurement, \(\delta L/L\), is closest to"),
  opts("0.2%", "1%", "3%", "5%"),
  ["B"],
  p(r"\(t = \sqrt{\frac{L}{5}} + \frac{L}{300}\)",
    r"\(dt = \frac{1}{\sqrt{5}}\frac{1}{2}L^{-1/2}\,dL + \left(\frac{1}{300}dL\right)\)",
    r"\(dt = \frac{1}{2\sqrt{5}}\frac{1}{\sqrt{20}}\,dL + \frac{dL}{300} = 0.01\)",
    r"\(dL\left(\frac{1}{20} + \frac{1}{300}\right) = 0.01\)",
    r"\(dL\left[\frac{15}{300}\right] = 0.01\)",
    r"\(dL = \frac{3}{16}\)",
    r"\(\frac{dL}{L}\times100 = \frac{3}{16}\times\frac{1}{20}\times100 = \frac{15}{16} \simeq 1\%\)"))

at(7)

q(8, "Moving Charges and Magnetism",
  p(r"A uniform magnetic field \(B\) exists in the region between \(x = 0\) and \(x = \frac{3R}{2}\) (region 2 in the figure) pointing normally into the plane of the paper. A particle with charge \(+Q\) and momentum \(p\) directed along \(x\)-axis enters region 2 from region 1 at point \(P_1\) (\(y = -R\)). Which of the following option(s) is/are correct?",
    img(8, 7, (440, 325, 800, 725), "regions 1, 2 and 3 along the x-axis; the magnetic field B pointing into the paper (crosses) fills region 2 between x = 0 and x = 3R/2; the charge +Q moves along the x-axis and enters region 2 at P1 (y = -R); the point P2 is on the x-axis at x = 3R/2")),
  opts(r"For \(B > \frac{2}{3}\frac{p}{QR}\), the particle will re-enter region 1",
       r"For \(B = \frac{8}{13}\frac{p}{QR}\), the particle will enter region 3 through the point \(P_2\) on \(x\)-axis",
       r"When the particle re-enters region 1 through the longest possible path in region 2, the magnitude of the change in its linear momentum between point \(P_1\) and the farthest point from \(y\)-axis is \(p/\sqrt{2}\)",
       r"For a fixed \(B\), particles of same charge \(Q\) and same velocity \(v\), the distance between the point \(P_1\) and the point of re-entry into region 1 is inversely proportional to the mass of the particle"),
  ["A", "B"],
  p(r"<b>C.</b> Longest path: the particle moves in a semicircle, so its momentum changes from \(p\) along \(+x\) to \(p\) along \(+y\) at the farthest point, and \(|\Delta\vec{p}| = \sqrt{2}\,p\) (not \(p/\sqrt{2}\)).",
    img(8, 14, (205, 140, 560, 420), "the semicircular path of the particle in region 2 with momentum p entering along x, p at the farthest point along y, and p leaving opposite to x; d is the distance between entry and re-entry", src=S),
    r"<b>D.</b> \(R' = \frac{mv}{QB}\)",
    r"\(d = 2R' = \frac{2mv}{QB}\), so \(d \propto m\)",
    r"<b>B.</b> For the particle to reach \(P_2\): \(R'(1 - \cos\theta) = R\) and \(R'\sin\theta = \frac{3R}{2}\)",
    r"\(\frac{\sin\theta}{1-\cos\theta} = \frac{3}{2}\), so \(\cot\frac{\theta}{2} = \frac{3}{2}\) and \(\tan\frac{\theta}{2} = \frac{2}{3}\)",
    r"\(\tan\theta = \frac{2\left(\frac{2}{3}\right)}{1 - \frac{4}{9}} = \frac{4/3}{5/9} = \frac{12}{5}\), so \(\sin\theta = \frac{12}{13}\)",
    r"\(R'\left(\frac{12}{13}\right) = \frac{3R}{2}\), \(R' = \frac{13R}{8} = \frac{p}{QB}\), \(B = \frac{8p}{13QR}\)",
    r"<b>A.</b> The particle re-enters region 1 if \(\frac{p}{QB} \lt \frac{3R}{2}\), that is \(B > \frac{2p}{3QR}\)"),
  multi=True)

at(8)

q(9, "Alternating Current",
  p(r"The instantaneous voltages at three terminals marked \(X\), \(Y\) and \(Z\) are given by",
    r"\(V_X = V_0\sin\omega t\),",
    r"\(V_Y = V_0\sin\left(\omega t + \frac{2\pi}{3}\right)\) and",
    r"\(V_Z = V_0\sin\left(\omega t + \frac{4\pi}{3}\right)\).",
    r"An ideal voltmeter is configured to read <i>rms</i> value of the potential difference between its terminals. It is connected between points \(X\) and \(Y\) and then between \(Y\) and \(Z\). The reading(s) of the voltmeter will be"),
  opts(r"\(V_{XY}^{rms} = V_0\sqrt{\frac{3}{2}}\)",
       r"\(V_{YZ}^{rms} = V_0\sqrt{\frac{1}{2}}\)",
       r"\(V_{XY}^{rms} = V_0\)",
       "independent of the choice of the two terminals"),
  ["A", "D"],
  p(r"\(V_{xy} = V_x - V_y = (V_{xy})_0\sin(\omega t + \phi_1)\)",
    r"\((V_{xy})_0 = \sqrt{V_0^2 + V_0^2 - 2V_0^2\cos\frac{2\pi}{3}} = \sqrt{3}V_0\)",
    r"\((V_{xy})_{rms} = \frac{(V_{xy})_0}{\sqrt{2}} = \sqrt{\frac{3}{2}}V_0\)",
    r"\(V_{yz} = V_y - V_z = (V_{yz})_0\sin(\omega t + \phi_2)\)",
    r"\((V_{yz})_0 = \sqrt{V_0^2 + V_0^2 - 2V_0^2\cos\frac{2\pi}{3}} = \sqrt{3}V_0\)",
    r"\((V_{yz})_{rms} = \frac{(V_{yz})_0}{\sqrt{2}} = \sqrt{\frac{3}{2}}V_0\)",
    r"\(V_{xz} = V_x - V_z = (V_{xz})_0\sin(\omega t + \phi_3)\)",
    r"\((V_{xz})_0 = \sqrt{V_0^2 + V_0^2 - 2V_0^2\cos\frac{4\pi}{3}} = \sqrt{3}V_0\)",
    r"\((V_{xz})_{rms} = \frac{(V_{xz})_0}{\sqrt{2}} = \sqrt{\frac{3}{2}}V_0\)"),
  multi=True)

q(10, "Electric Charges and Fields",
  p(r"A point charge \(+Q\) is placed just outside an imaginary hemispherical surface of radius R as shown in the figure. Which of the following statements is/are correct?",
    img(10, 8, (470, 780, 780, 990), "a hemispherical surface of radius R with its flat base below, and the point charge +Q just outside it at the top of the curved surface")),
  opts(r"The electric flux passing through the <i>curved</i> surface of the hemisphere is \(-\frac{Q}{2\varepsilon_0}\left(1 - \frac{1}{\sqrt{2}}\right)\)",
       r"Total flux through the curved and the flat surfaces is \(\frac{Q}{\varepsilon_0}\)",
       "The component of the electric field normal to the flat surface is constant over the surface",
       "The circumference of the flat surface is an equipotential"),
  ["A", "D"],
  p(img(10, 19, (170, 140, 410, 280), "the hemisphere with the half-angle of 45 degrees subtended at the charge by the circumference of the flat surface", src=S),
    r"<b>B.</b> Total \(\phi\) due to charge \(Q\) is \(\frac{Q}{\varepsilon_0}\), so \(\phi\) through the curved and flat surfaces will be less than \(\frac{Q}{\varepsilon_0}\).",
    r"<b>C.</b> The component of the electric field perpendicular to the flat surface will decrease as we move away from the centre: the distance increases (the magnitude of the electric field decreases) and the angle between the normal and the electric field also increases. Hence the component of the electric field normal to the flat surface is not constant.",
    r"Aliter: \(x = \frac{R}{\cos\theta}\), \(E = \frac{KQ}{x^2} = \frac{KQ\cos^2\theta}{R^2}\), \(E_\perp = \frac{KQ\cos^3\theta}{R^2}\). As we move away from the centre \(\theta\uparrow\), \(\cos\theta\downarrow\), so \(E_\perp\downarrow\).",
    r"<b>D.</b> Since the circumference is equidistant from \(Q\) it will be equipotential, \(V = \frac{KQ}{\sqrt{2}R}\).",
    r"<b>A.</b> \(\Omega = 2\pi(1 - \cos\theta)\), \(\theta = 45^\circ\)",
    r"\(\phi = -\frac{\Omega}{4\pi}\times\frac{Q}{\varepsilon_0} = -\frac{2\pi(1-\cos\theta)}{4\pi}\frac{Q}{\varepsilon_0} = -\frac{Q}{2\varepsilon_0}\left(1 - \frac{1}{\sqrt{2}}\right)\)"),
  multi=True)

at(9)

q(11, "Wave Optics",
  p(r"Two coherent monochromatic point sources \(S_1\) and \(S_2\) of wavelength \(\lambda = 600\) nm are placed symmetrically on either side of the center of the circle as shown. The sources are separated by a distance \(d = 1.8\) mm. This arrangement produces interference fringes visible as alternate bright and dark spots on the circumference of the circle. The angular separation between two consecutive bright spots is \(\Delta\theta\). Which of the following options is/are correct?",
    img(11, 9, (470, 370, 790, 670), "a circle with the sources S1 and S2 on its horizontal diameter, a distance d apart and symmetric about the centre; P1 is the top of the circle, P2 the right end of the horizontal diameter, and the angle delta-theta is marked between two consecutive bright spots in the first quadrant")),
  opts(r"A dark spot will be formed at the point \(P_2\)",
       r"At \(P_2\) the order of the fringe will be maximum",
       r"The total number of fringes produced between \(P_1\) and \(P_2\) in the first quadrant is close to 3000",
       r"The angular separation between two consecutive bright spots decreases as we move from \(P_1\) to \(P_2\) along the first quadrant"),
  ["B", "C"],
  p(img(11, 11, (170, 150, 450, 410), "the circle with S1 and S2 a distance d apart on the horizontal diameter; for a point on the circle the path difference is d sin theta", src=S),
    r"\(\lambda = 600\) nm",
    r"at \(P_1\): \(\Delta x = 0\)",
    r"at \(P_2\): \(\Delta x = 1.8\) mm \(= n\lambda\)",
    r"No. of maxima \(= n = \frac{\Delta x}{\lambda} = \frac{1.8\ \text{mm}}{600\ \text{nm}} = 3000\)",
    r"at \(P_2\): \(\Delta x = 3000\lambda\), hence a bright fringe will be formed; at \(P_2\) the \(3000^{th}\) maximum is formed.",
    r"For option D: \(\Delta x = d\sin\theta\), \(d(\Delta x) = d\cos\theta\cdot d\theta\)",
    r"\(R\lambda = d\cos\theta\cdot R\,d\theta\), so \(R\,d\theta = \frac{R\lambda}{d\cos\theta}\)",
    r"As we move from \(P_1\) to \(P_2\), \(\theta\uparrow\), \(\cos\theta\downarrow\), \(R\,d\theta\uparrow\)"),
  multi=True)

at(10)

q(12, "Electromagnetic Induction",
  p(r"A source of constant voltage \(V\) is connected to a resistance \(R\) and two ideal inductors \(L_1\) and \(L_2\) through a switch \(S\) as shown. There is no mutual inductance between the two inductors. The switch \(S\) is initially open. At \(t = 0\), the switch is closed and current begins to flow. Which of the following options is/are correct?",
    img(12, 10, (420, 310, 840, 510), "a circuit with a source of constant voltage V, a switch S and a resistance R in series, joined to two ideal inductors L1 and L2 connected in parallel")),
  opts(r"After a long time, the current through \(L_1\) will be \(\frac{V}{R}\frac{L_2}{L_1 + L_2}\)",
       r"After a long time, the current through \(L_2\) will be \(\frac{V}{R}\frac{L_1}{L_1 + L_2}\)",
       r"The ratio of the currents through \(L_1\) and \(L_2\) is fixed at all times (\(t > 0\))",
       r"At \(t = 0\), the current through the resistance \(R\) is \(\frac{V}{R}\)"),
  ["A", "B", "C"],
  p(r"<b>A and B.</b> After a long time the current through \(R\) is \(I = \frac{V}{R}\), and \(L_1 I_1 = L_2 I_2\)",
    r"\(\frac{I_1}{I_2} = \frac{L_2}{L_1}\)",
    r"\(I_1 = \frac{L_2 I}{L_1 + L_2}\), \(I_2 = \frac{L_1 I}{L_1 + L_2} = \left(\frac{L_1}{L_1 + L_2}\right)\frac{V}{R}\)",
    r"<b>D.</b> At \(t = 0\), \(I = 0\)"),
  multi=True)

q(13, "System of Particles and Rotational Motion",
  p(r"A rigid uniform bar \(AB\) of length \(L\) is slipping from its vertical position on a frictionless floor (as shown in the figure). At some instant of time, the angle made by the bar with the vertical is \(\theta\). Which of the following statements about its motion is/are correct?",
    img(13, 10, (440, 870, 800, 1160), "a vertical bar of length L standing on the floor at O, and the bar AB slipping to the right, with its upper end A to the left of the vertical and its lower end B on the floor, making an angle theta with the vertical")),
  opts("The midpoint of the bar will fall vertically downward",
       r"The trajectory of the point \(A\) is a parabola",
       r"Instantaneous torque about the point in contact with the floor is proportional to \(\sin\theta\)",
       r"When the bar makes an angle \(\theta\) with the vertical, the displacement of its midpoint from the initial position is proportional to \((1 - \cos\theta)\)"),
  ["A", "C", "D"],
  p(img(13, 17, (170, 1110, 500, 1370), "the bar of length l with its upper end at (x, y) making an angle theta with the vertical axis through the origin, and 90 degrees minus theta with the floor", src=S),
    r"<b>B.</b> \(x = -\frac{\ell}{2}\sin\theta\), \(y = \ell\cos\theta\)",
    r"\(\frac{y^2}{\ell^2} + \frac{4x^2}{\ell^2} = 1\)",
    r"Path of \(A\) is an ellipse.",
    r"<b>C.</b> Torque about the point of contact: \(mg\frac{\ell}{2}\sin\theta = I\alpha\), hence torque \(\propto \sin\theta\)",
    r"<b>D.</b> \(y_{cm} = \frac{L}{2}(1 - \cos\theta)\)",
    r"<b>A.</b> The midpoint will fall vertically downwards."),
  multi=True)

at(11)

q(14, "System of Particles and Rotational Motion",
  p(r"A wheel of radius \(R\) and mass \(M\) is placed at the bottom of a fixed step of height \(R\) as shown in the figure. A constant force is continuously applied on the surface of the wheel so that it just climbs the step without slipping. Consider the torque \(\tau\) about an axis normal to the plane of the paper passing through the point \(Q\). Which of the following options is/are correct?",
    img(14, 11, (430, 330, 910, 660), "a wheel of radius R at the bottom of a fixed step of height R, touching the step's vertical face at its top corner Q; the points P (left end of the horizontal diameter), S (top of the wheel) and X (lower left of the wheel) are marked on the rim")),
  opts(r"If the force is applied at point \(P\) tangentially then \(\tau\) decreases continuously as the wheel climbs",
       r"If the force is applied normal to the circumference at point \(X\) then \(\tau\) is constant",
       r"If the force is applied normal to the circumference at point \(P\) then \(\tau\) is zero",
       r"If the force is applied tangentially at point \(S\) then \(\tau \neq 0\) but the wheel never climbs the step"),
  ["C", "D"],
  None,
  multi=True, status="NEEDS_REVIEW",
  note="The official answer is printed as \"{(C)} or {(C) and (D)}\", so both C alone and C with D were accepted. C and D are given here as the fuller set; check how it should be marked.")

at(13)

def PARA1(n):
    return img(n, 13, (125, 640, 1065, 945), "Figure 1: an RC circuit with a voltage source V, a switch S, a resistance R and a capacitor C in series. Figure 2: voltage V against time t; in Process 1 the voltage is V0 from the start, in Process 2 it is V0/3 up to time T, 2V0/3 from T to 2T, and V0 after 2T, with T much greater than RC")
PARA1_TEXT = [r"Consider a simple \(RC\) circuit as shown in Figure 1.",
              r"<u>Process 1</u>: In the circuit the switch \(S\) is closed at \(t = 0\) and the capacitor is fully charged to voltage \(V_0\) (<i>i.e.</i>, charging continues for time \(T \gg RC\)). In the process some dissipation (\(E_D\)) occurs across the resistance \(R\). The amount of energy finally stored in the fully charged capacitor is \(E_C\).",
              r"<u>Process 2</u>: In a different process the voltage is first set to \(\frac{V_0}{3}\) and maintained for a charging time \(T \gg RC\). Then the voltage is raised to \(\frac{2V_0}{3}\) without discharging the capacitor and again maintained for a time \(T \gg RC\). The process is repeated one more time by raising the voltage to \(V_0\) and the capacitor is charged to the same final voltage \(V_0\) as in Process 1.",
              "These two processes are depicted in Figure 2."]

q(15, "Electrostatic Potential and Capacitance",
  p(*PARA1_TEXT, PARA1(15),
    r"In Process 1, the energy stored in the capacitor \(E_C\) and heat dissipated across resistance \(E_D\) are related by:"),
  opts(r"\(E_C = E_D\)", r"\(E_C = E_D\ln 2\)", r"\(E_C = \frac{1}{2}E_D\)", r"\(E_C = 2E_D\)"),
  ["A"],
  p(r"\(E_C = \frac{1}{2}CV_0^2\); \(E_D = V_0 CV_0 - \frac{1}{2}CV_0^2 = \frac{1}{2}CV_0^2\)",
    r"\(\therefore E_C = E_D\)"))

q(16, "Electrostatic Potential and Capacitance",
  p(*PARA1_TEXT, PARA1(16),
    r"In Process 2, total energy dissipated across the resistance \(E_D\) is:"),
  opts(r"\(E_D = \frac{1}{2}CV_0^2\)", r"\(E_D = 3\left(\frac{1}{2}CV_0^2\right)\)", r"\(E_D = \frac{1}{3}\left(\frac{1}{2}CV_0^2\right)\)", r"\(E_D = 3\,CV_0^2\)"),
  ["C"],
  p(r"\(E_{D_1} = \frac{V_0}{3}\left(\frac{CV_0}{3}\right) - \frac{1}{2}C\left(\frac{V_0}{3}\right)^2 = \frac{CV_0^2}{9} - \frac{CV_0^2}{18} = \frac{CV_0^2}{18}\)",
    r"\(E_{D_2} = \frac{2V_0}{3}\left[\frac{2CV_0}{3} - \frac{CV_0}{3}\right] - \left[\frac{1}{2}C\left(\frac{2V_0}{3}\right)^2 - \frac{1}{2}C\left(\frac{V_0}{3}\right)^2\right]\)",
    r"\(= \left(\frac{2}{9} - \frac{1}{2\times9}\times3\right)CV_0^2 = \left(\frac{2}{9} - \frac{1}{6}\right)CV_0^2 = \left(\frac{12-9}{9\times6}\right)CV_0^2 = \frac{1}{18}CV_0^2\)",
    r"\(E_{D_3} = V_0\left[CV_0 - \frac{2CV_0}{3}\right] - \left[\frac{1}{2}CV_0^2 - \frac{1}{2}C\left(\frac{2V_0}{3}\right)^2\right]\)",
    r"\(= \frac{1}{3}CV_0^2 - \frac{1}{2}CV_0^2\left[1 - \frac{4}{9}\right] = \left(\frac{1}{3} - \frac{5}{18}\right)CV_0^2 = \frac{1}{18}CV_0^2\)",
    r"Total \(= \left(\frac{1}{18} + \frac{1}{18} + \frac{1}{18}\right)CV_0^2 = \frac{3}{18}CV_0^2\)",
    r"\(E_D = \frac{3}{9}\left[\frac{1}{2}CV_0^2\right] = \frac{1}{3}\left(\frac{1}{2}CV_0^2\right)\)"))

at(14)

def PARA2(n):
    return img(n, 14, (330, 465, 870, 765), "Figure 1: a hand twirling a ring near its fingertip, the finger tracing a cone shown dotted, with the ring of radius R. Figure 2: the small circle of radius r traced by the contact point, with the ring of radius R rolling on its outside")
PARA2_TEXT = [r"One twirls a circular ring (of mass \(M\) and radius \(R\)) near the tip of one's finger as shown in Figure 1. In the process the finger never loses contact with the inner rim of the ring. The finger traces out the surface of a cone, shown by the dotted line. The radius of the path traced out by the point where the ring and the finger is in contact is \(r\). The finger rotates with an angular velocity \(\omega_0\). The rotating ring <i>rolls without slipping</i> on the outside of a smaller circle described by the point where the ring and the finger is in contact (Figure 2). The coefficient of friction between the ring and the finger is \(\mu\) and the acceleration due to gravity is \(g\)."]

q(17, "System of Particles and Rotational Motion",
  p(*PARA2_TEXT, PARA2(17), r"The total kinetic energy of the ring is"),
  opts(r"\(M\omega_0^2R^2\)", r"\(\frac{1}{2}M\omega_0^2(R-r)^2\)", r"\(M\omega_0^2(R-r)^2\)", r"\(\frac{3}{2}M\omega_0^2(R-r)^2\)"),
  ["A", "B", "C", "D"],
  None,
  status="BONUS",
  note="Official answer: \"Due to internal review, all candidates are awarded +3 marks.\" (Resonance also lists it as Bonus.)")

q(18, "System of Particles and Rotational Motion",
  p(*PARA2_TEXT, PARA2(18), r"The minimum value of \(\omega_0\) below which the ring will drop down is"),
  opts(r"\(\sqrt{\frac{g}{\mu(R-r)}}\)", r"\(\sqrt{\frac{2g}{\mu(R-r)}}\)", r"\(\sqrt{\frac{3g}{2\mu(R-r)}}\)", r"\(\sqrt{\frac{g}{2\mu(R-r)}}\)"),
  ["A"],
  None)

paper.save()
