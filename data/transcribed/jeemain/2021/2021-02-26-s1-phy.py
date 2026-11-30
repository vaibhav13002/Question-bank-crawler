"""26 Feb 2021 Shift 1, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-26-s1-phy")
q, img, at = paper.q, paper.img, paper.at

NUMNOTE = "The paper numbers the numerical-value questions 1-10 again after the single-choice 1-20; this is its printed number {n}, entered here as Q{m} so that no two questions share a number."

at(2)

q(1, "Work, Energy and Power",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R.",
    r"<b>Assertion A :</b> Body 'P' having mass M moving with speed 'u' has head&ndash;on collision elastically with another body 'Q' having mass 'm' initially at rest. If m &lt;&lt; M, body 'Q' will have a maximum speed equal to '2u' after collision.",
    r"<b>Reason R :</b> During elastic collision, the momentum and kinetic energy are both conserved.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("A is correct but R is not correct.",
       "Both A and R are correct but R is not the correct explanation of A.",
       "A is not correct but R is correct.",
       "Both A and R are correct and R is the correct explanation of A."),
  ["D"],
  p(img(1, 2, (150, 1150, 560, 1310), "a body P of mass M, moving to the right with speed u, and a smaller body Q of mass m (m much less than M) at rest")))

at(3)

q(2, "Electrostatic Potential and Capacitance",
  p(r"Consider the combination of 2 capacitors \(C_1\) and \(C_2\) with \(C_2 \gt C_1\), when connected in parallel, the equivalent capacitance is \(\frac{15}{4}\) times the equivalent capacitance of the same connected in series.",
    r"Calculate the ratio of capacitors, \(\frac{C_2}{C_1}\)"),
  opts(r"\(\frac{29}{15}\)", r"\(\frac{15}{11}\)", r"\(\frac{15}{4}\)", r"\(\frac{111}{80}\)"),
  ["A", "B", "C", "D"],
  p(r"Let \(r = \frac{C_2}{C_1}\). \(C_p = C_1 + C_2\), \(C_s = \frac{C_1C_2}{C_1 + C_2}\), so \(\frac{C_p}{C_s} = \frac{(1 + r)^2}{r} = \frac{15}{4}\)",
    r"\(\Rightarrow 4r^2 - 7r + 4 = 0\), whose discriminant \(49 - 64 \lt 0\): no real ratio is possible (in fact \(\frac{C_p}{C_s} \ge 4\) always). None of the options satisfies the condition."),
  status="BONUS",
  key="Bonus on review (NTA key: option 4, Resonance: Bonus)",
  note="With r = C2/C1 the condition (1+r)^2/r = 15/4 gives 4r^2 - 7r + 4 = 0, which has no real root (Cp/Cs is always at least 4), and none of the options fits; NTA's option 4 gives about 4.11. All options are accepted.")

q(3, "Gravitation",
  p("A planet revolving in elliptical orbit has :",
    "(A) a constant velocity of revolution.",
    "(B) has the least velocity when it is nearest to the sun.",
    "(C) its areal velocity is directly proportional to its velocity.",
    "(D) areal velocity is inversely proportional to its velocity.",
    "(E) to follow a trajectory such that the areal velocity is constant.",
    "Choose the correct answer from the options given below :"),
  opts("E only", "A only", "C only", "D only"),
  ["A"],
  p(r"Areal velocity \(= \frac{L}{2m}\) = constant"))

at(4)

q(4, "Oscillations",
  p(r"If two similar springs each of spring constant \(K_1\) are joined in series, the new spring constant and time period would be changed by a factor :"),
  opts(r"\(\frac{1}{4}, 2\sqrt{2}\)", r"\(\frac{1}{2}, \sqrt{2}\)", r"\(\frac{1}{4}, \sqrt{2}\)", r"\(\frac{1}{2}, 2\sqrt{2}\)"),
  ["B"],
  p(img(4, 4, (180, 415, 360, 485), "a block of mass m attached to a wall by a spring of constant K"),
    r"\(T = 2\pi\sqrt{\frac{m}{K}}\)",
    img(4, 4, (180, 560, 430, 625), "a block of mass m attached to a wall by two springs, each of constant K, joined in series"),
    r"\(K' = \frac{K}{2}\)",
    r"\(T' = 2\pi\sqrt{\frac{m}{K_{eq}}} \Rightarrow T' = 2\pi\sqrt{\frac{2m}{K}} \Rightarrow T' = \sqrt{2}\,T\)"))

q(5, "Laws of Motion",
  p(r"A particle is moving with uniform speed along the circumference of a circle of radius R under the action of a central fictitious force F which is inversely proportional to \(R^3\), its time period of revolution will be given by :"),
  opts(r"\(T \propto R^{\frac{4}{3}}\)", r"\(T \propto R^{\frac{3}{2}}\).", r"\(T \propto R^{\frac{5}{2}}\).", r"\(T \propto R^2\)."),
  ["D"],
  p(r"\(F = \frac{mv^2}{R}\)",
    r"\(\frac{K}{R^3} = \frac{mv^2}{R}\) ; \(\frac{K}{R^2 m} = v^2\) ; \(v = \frac{1}{R}\sqrt{\frac{K}{m}}\)",
    r"\(T = \frac{2\pi R}{v} = \frac{2\pi R}{\frac{1}{R}\sqrt{\frac{k}{m}}} \propto R^2\)",
    r"\(T \propto R^2\)"))

at(5)

q(6, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"LED is constructed from Ga&ndash;As&ndash;P semiconducting material. The energy gap of this LED is 1.9 eV. Calculate the wavelength of light emitted and its colour [h = 6.63 &times; 10<sup>&minus;34</sup> Js and c = 3 &times; 10<sup>8</sup> ms<sup>&minus;1</sup>]"),
  opts("654 nm and red colour", "1046 nm and blue colour", "654 nm and orange colour", "1046 nm and red colour"),
  ["A"],
  p(r"\(E_g = \frac{hc}{\lambda}\)",
    r"\(\Rightarrow \lambda = \frac{hc}{E_g} = \frac{6.63\times10^{-34}\times 3\times10^{8}}{1.9\,\mathrm{eV}} = \frac{6.63\times10^{-34}\times 3\times10^{8}}{1.9\times 1.6\times10^{-19}}\) = 654 nm and red colour."))

q(7, "Thermal Properties of Matter",
  p(r"The temperature \(\theta\) at the junction of two insulating sheets, having thermal resistances \(R_1\) and \(R_2\) as well as top and bottom temperature \(\theta_1\) and \(\theta_2\) (as shown in figure) is given by :",
    img(7, 5, (445, 832, 745, 985), "two insulating sheets stacked one above the other: the upper sheet of thermal resistance R2 has its top face at temperature theta 2, the lower sheet of thermal resistance R1 has its bottom face at temperature theta 1, and the junction between them is at temperature theta")),
  opts(r"\(\frac{\theta_2 R_2 - \theta_1 R_1}{R_2 - R_1}\)", r"\(\frac{\theta_1 R_1 + \theta_2 R_2}{R_1 + R_2}\)",
       r"\(\frac{\theta_1 R_2 - \theta_2 R_1}{R_2 - R_1}\)", r"\(\frac{\theta_1 R_2 + \theta_2 R_1}{R_1 + R_2}\)"),
  ["D"],
  p(r"\(H = \frac{\theta_1 - \theta}{R_1} = \frac{\theta - \theta_2}{R_2}\)",
    r"\(\theta = \frac{\frac{\theta_1}{R_1} + \frac{\theta_2}{R_2}}{\frac{1}{R_1} + \frac{1}{R_2}}\) ; \(\theta = \frac{R_2\theta_1 + R_1\theta_2}{R_1 + R_2}\)"))

at(6)

q(8, "Mechanical Properties of Fluids",
  p(r"A large number of water drops, each of radius r, combine to have a drop of radius R. If the surface tension is T and mechanical equivalent of heat is J, the rise in heat energy per unit volume will be :"),
  opts(r"\(\frac{2T}{rJ}\)", r"\(\frac{3T}{J}\left(\frac{1}{r} - \frac{1}{R}\right)\)", r"\(\frac{2T}{J}\left(\frac{1}{r} - \frac{1}{R}\right)\)", r"\(\frac{3T}{rJ}\)"),
  ["B"],
  p(r"\(R^3 = nr^3\)",
    r"\(n = R^3/r^3\)",
    r"\(\Delta A = n \times 4\pi r^2 - 4\pi R^2\)",
    r"\(= 4\pi R^2\left(\frac{R}{r} - 1\right)\)",
    r"\(JH = \Delta A \times T\)",
    r"Heat per unit volume \(H = \frac{4\pi R^2\left(1 - \frac{R}{r}\right)T}{\frac{4}{3}\pi R^3 J} = \frac{3T}{J}\left(\frac{1}{r} - \frac{1}{R}\right)\)"))

q(9, "Atoms",
  p(r"If \(\lambda_1\) and \(\lambda_2\) are the wavelengths of the third member of Lyman and first member of the Paschen series respectively, then the value of \(\lambda_1 : \lambda_2\) is :"),
  opts("1 : 3", "7 : 135", "7 : 108", "1 : 9"),
  ["B"],
  p(r"\(\frac{1}{\lambda_1} = Rz^2\left[1 - \frac{1}{4^2}\right]\)",
    r"\(\Rightarrow \frac{1}{\lambda} = Rz^2\left[\frac{15}{16}\right]\)",
    r"\(\frac{1}{\lambda_2} = Rz^2\left[\frac{1}{(3)^2} - \frac{1}{(4)^2}\right]\)",
    r"\(\frac{\lambda_1}{\lambda_2} = \frac{7}{135}\)"))

at(7)

q(10, "Alternating Current",
  p(r"An alternating current is given by the equation \(i = i_1\sin\omega t + i_2\cos\omega t\). The rms current will be :"),
  opts(r"\(\frac{1}{2}\left(i_1^2 + i_2^2\right)^{1/2}\)", r"\(\frac{1}{\sqrt{2}}\left(i_1 + i_2\right)\)",
       r"\(\frac{1}{\sqrt{2}}\left(i_1 + i_2\right)^2\)", r"\(\frac{1}{\sqrt{2}}\left(i_1^2 + i_2^2\right)^{1/2}\)"),
  ["D"],
  p(r"\(i = \sqrt{i_1^2 + i_2^2}\left(\frac{i_2}{\sqrt{i_1^2 + i_2^2}}\cos\theta + \frac{i_1}{\sqrt{i_1^2 + i_2^2}}\sin\theta\right)\)",
    r"\(i = \sqrt{i_1^2 + i_2^2}\,\sin(\theta + \alpha)\) &nbsp; \(\tan\alpha = \frac{i_2}{i_1}\) ; &nbsp; \(i_{rms} = \frac{i_0}{\sqrt{2}} = \sqrt{\frac{i_1^2 + i_2^2}{2}}\)"))

q(11, "Dual Nature of Radiation and Matter",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R.",
    r"<b>Assertion A :</b> An electron microscope can achieve better resolving power than an optical microscope.",
    r"<b>Reason R :</b> The de Broglie's wavelength of the electrons emitted from an electron gun is much less than wavelength of visible light.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both A and R are true and R is the correct explanation of A",
       "A is false but R is true.",
       "Both A and R are true but R is not the correct explanation of A.",
       "A is true but R is false."),
  ["A"],
  None)

q(12, "System of Particles and Rotational Motion",
  p(r"Four identical solid spheres each of mass 'm' and radius 'a' are placed with their centres on the four corners of a square of side 'b'. The moment of inertia of the system about one side of square where the axis of rotation is parallel to the plane of the square is :"),
  opts(r"\(\frac{8}{5}ma^2 + mb^2\)", r"\(\frac{4}{5}ma^2\)", r"\(\frac{4}{5}ma^2 + 2mb^2\)", r"\(\frac{8}{5}ma^2 + 2mb^2\)"),
  ["D"],
  p(img(12, 8, (185, 165, 525, 520), "four equal spheres numbered 1 to 4 with their centres on the corners of a square of side b (1 bottom left, 2 top left, 3 top right, 4 bottom right); the axis of rotation I is the vertical line through spheres 1 and 2"),
    r"\(I = I_1 + I_2 + I_3 + I_4\) ; &nbsp; \([I_1 = I_2,\ I_3 = I_4]\)",
    r"\(= 2I_1 + 2I_3\)",
    r"\(= \left(2 \times \frac{2}{5}ma^2\right) + 2\left(\frac{2}{5}ma^2 + mb^2\right) = \frac{8}{5}ma^2 + 2mb^2\)"))

q(13, "Electric Charges and Fields",
  p(r"Find the electric field at point P (as shown in figure) on the perpendicular bisector of a uniformly charged thin wire of length L carrying a charge Q. The distance of the point P from the centre of the rod is \(a = \frac{\sqrt{3}}{2}L\)",
    img(13, 8, (388, 940, 708, 1180), "a vertical uniformly charged rod of length L and charge Q with its centre O; point P lies on the horizontal line from O at distance a, and the field E at P points away from the rod")),
  opts(r"\(\frac{Q}{3\pi\varepsilon_0 L^2}\)", r"\(\frac{Q}{2\sqrt{3}\pi\varepsilon_0 L^2}\)", r"\(\frac{\sqrt{3}Q}{4\pi\varepsilon_0 L^2}\)", r"\(\frac{Q}{4\pi\varepsilon_0 L^2}\)"),
  ["B"],
  p(img(13, 9, (185, 155, 490, 395), "the rod of length L (L/2 above and L/2 below the centre) seen from P at distance root 3 L over 2, with the angle theta between the perpendicular and the line from P to each end of the rod, and the field E pointing away from the rod"),
    r"\(\tan\theta = \frac{L/2}{\frac{\sqrt{3}}{2}L} = \frac{1}{\sqrt{3}}\)",
    r"\(\theta = 30^\circ\)",
    r"\(E = \frac{KQ}{\left(\frac{\sqrt{3}L}{2}\right)L}\left(\sin 30^\circ + \sin 30^\circ\right)\)",
    r"\(E = \frac{2KQ}{\sqrt{3}L^2}\)",
    r"\(E = \frac{Q}{2\sqrt{3}\pi\varepsilon_0 L^2}\)"))

at(9)

q(14, "Mechanical Properties of Solids",
  p(r"The normal density of a material is \(\rho\) and its bulk modulus of elasticity is K. The magnitude of increase in density of material, when a pressure P is applied uniformly on all sides, will be :"),
  opts(r"\(\frac{K}{\rho P}\)", r"\(\frac{\rho P}{K}\)", r"\(\frac{\rho K}{P}\)", r"\(\frac{PK}{\rho}\)"),
  ["B"],
  p(r"\(K = -\frac{V\Delta P}{\Delta V}\)",
    r"We know \(\frac{\Delta V}{V} = \frac{-\Delta\rho}{\rho}\) as \(\rho V\) = constant",
    r"\(K = \frac{\rho\Delta P}{\Delta\rho}\) ; &nbsp; \(\Delta\rho = \frac{\rho\Delta P}{K}\) ; &nbsp; \(\Delta\rho = \frac{\rho P}{K}\)"))

at(10)

q(15, "Wave Optics",
  p("In a Young's double slit experiment two slits are separated by 2mm and the screen in placed one meter away. When a light of wavelength 500 nm is used, the fringe separation will be :"),
  opts("0.25 mm", "1 mm", "0.50 mm", "0.75 mm"),
  ["A"],
  p(r"\(\beta = \frac{\lambda D}{d} = \frac{500\times10^{-9}\times 1}{2\times10^{-3}}\) m \(= 250\times10^{-6}\) m",
    r"\(\beta = 250\ \mu\)m ; &nbsp; \(\beta = 0.25\) mm"))

q(16, "Gravitation",
  p(r"Find the gravitational force of attraction between the ring and sphere as shown in the diagram, where the plane of the ring is perpendicular to the line joining the centres. If \(\sqrt{8}R\) is the distance between the centres of a ring (of mass 'm') and a sphere (mass 'M') where both have equal radius 'R'.",
    img(16, 10, (385, 628, 752, 835), "a ring of mass m and radius R on the left and a sphere of mass M and radius R on the right, with centres X and Y a distance root 8 R apart on a horizontal line; the radius R of each is marked vertically")),
  opts(r"\(\frac{1}{3\sqrt{8}}\cdot\frac{GMm}{R^2}\)", r"\(\frac{2\sqrt{2}}{3}\cdot\frac{GMm}{R^2}\)", r"\(\frac{\sqrt{8}}{9}\cdot\frac{GmM}{R}\)", r"\(\frac{\sqrt{8}}{27}\cdot\frac{GmM}{R^2}\)"),
  ["D"],
  p(img(16, 10, (165, 995, 780, 1170), "a small element of the ring at the top exerts a force dF on the sphere along the line to the centre of the sphere, at angle theta to the axis, with component dF cos theta along the axis; the axial distance is root 8 R and tan theta = 1 over root 8"),
    r"\(F = \int dF\cos\theta\)",
    r"\(= \cos\theta\int dF\)",
    r"\(= \frac{\sqrt{8}}{3}\left[\int (dm)\frac{G(M)}{(3R)^2}\right]\)",
    r"\(= \frac{\sqrt{8}GM}{27R^2}\int dm = \frac{\sqrt{8}}{27}\frac{GMm}{R^2}\)",
    r"<b>Alternate solution :</b>",
    r"\(F = ME\)",
    r"\(= M\frac{Gmx}{(R^2 + x^2)^{3/2}} = \frac{M \times Gm\sqrt{8}R}{(R^2 + 8R^2)^{3/2}} = \frac{\sqrt{8}GMm}{27R^2}\)"))

at(11)

q(17, "Current Electricity",
  p(r"Five equal resistances are connected in a network as shown in figure. The net resistance between the points A and B is :",
    img(17, 11, (438, 515, 752, 795), "a triangle CDE with a resistor R on each of the three sides ED, DC and EC, and a resistor R from each of the three corners D, E, C to a common centre; the points A and B lie close together inside the triangle")),
  opts("2R", r"\(\frac{3R}{2}\)", "R", r"\(\frac{R}{2}\)"),
  ["C"],
  p("It is balanced Wheatstone bridge",
    img(17, 11, (170, 945, 590, 1170), "the network redrawn as a balanced bridge between A and B: R from A to the top and to the bottom nodes, R from the top and the bottom nodes to B, and a resistor R joining the top and bottom nodes"),
    r"\(R_{eq} = \frac{(2R)}{2} = R\)"))

at(12)

q(18, "Units and Measurement",
  p(r"In a typical combustion engine the workdone by a gas molecule is given by \(W = \alpha^2\beta e^{\frac{-\beta x^2}{kT}}\), where x is the displacement, k is the Boltzmann constant and T is the temperature. If \(\alpha\) and \(\beta\) are constants, dimensions of \(\alpha\) will be :"),
  opts(r"\([MLT^{-2}]\)", r"\([M^2LT^{-2}]\)", r"\([M^0LT^0]\)", r"\([MLT^{-1}]\)"),
  ["C"],
  p(r"\([kT] = [\beta][x^2]\)",
    r"\(ML^2T^{-2} = [\beta][L^2]\)",
    r"\([\beta] = MT^{-2}\)",
    r"\(\alpha^2\beta\) = energy \(= ML^2T^{-2}\)",
    r"\(\alpha^2 = L^2\)",
    r"\(\alpha = [L]\)"))

q(19, "Ray Optics and Optical Instruments",
  p(r"A short straight object of height 100 cm lies before the central axis of a spherical mirror whose focal length has absolute value \(|f|\) = 40 cm. The image of object produced by the mirror is of height 25 cm and has the same orientation of the object. One may conclude from the information :"),
  opts("Image is virtual, opposite side of convex mirror.",
       "Image is real, same side of convex mirror.",
       "Image is real, same side of convex mirror.",
       "Image is virtual, opposite side of concave mirror."),
  ["A"],
  p("As image has same orientation as object",
    "So, image would be virtual",
    r"\(m = \frac{25}{100} = \frac{1}{4}\)",
    "So, virtual &amp; diminished image will form by only convex mirror on opposite side."),
  note="The printed options (2) and (3) are identical (\"Image is real, same side of convex mirror.\"). Kept as printed; the answer is (1).")

at(13)

q(20, "Gravitation",
  p(r"Assume that a tunnel is dug, along a chord of the earth, at a perpendicular distance (R/2) from the earth's centre, where 'R' is the radius of the Earth. The wall of the tunnel is frictionless. If a particle is released in this tunnel, it will execute a simple harmonic motion with a time period."),
  opts(r"\(\frac{1}{2\pi}\sqrt{\frac{g}{R}}\)", r"\(\frac{g}{2\pi R}\)", r"\(\frac{2\pi R}{g}\)", r"\(2\pi\sqrt{\frac{R}{g}}\)"),
  ["D"],
  p(r"\(F = m(g')\)",
    img(20, 13, (172, 498, 497, 825), "the earth as a circle with centre O and a tunnel drawn as a chord at perpendicular distance R/2 from O (foot of the perpendicular A); a particle at B in the tunnel at displacement x from A feels the force F towards O, whose component along the tunnel is F resultant at angle theta"),
    r"\(mg' = \frac{GM}{R^3}(OB)m\)",
    r"\(F_R = F\cos\theta = \frac{GM(OB)m}{R^3}\cdot\frac{x}{(OB)}\)",
    r"\(F_R = \frac{GMm}{R^3}x\)",
    r"\(a_R = \frac{GM}{R^3}x\)",
    r"\(T = 2\pi\sqrt{\frac{R^3}{GM}} = 2\pi\sqrt{\frac{R}{g}}\)"))

at(14)

q(21, "Kinetic Theory",
  p(r"A container is divided into two chambers by a partition. The volume of first chamber is 4.5 litre and second chamber is 5.5 litre. The first chamber contain 3.0 moles of gas at pressure 2.0 atm and second chamber contain 4.0 moles of gas at pressure 3.0 atm. After the partition is removed and the mixture attains equilibrium, then, the common equilibrium pressure existing in the mixture is \(x \times 10^{-1}\) atm. Value of x is :"),
  [], {"value": 25.5, "tolerance": 0.5},
  p("By energy conservation",
    r"\(\frac{f}{2}n_1RT_1 + \frac{f}{2}n_2RT_2 = \frac{f}{2}(n_1 + n_2)RT\)",
    r"\(\frac{f}{2}P_1V_1 + \frac{f}{2}P_2V_2 = \frac{f}{2}P(V_1 + V_2)\) &nbsp;&nbsp; \((PV = nRT)\)",
    r"\(P = \frac{P_1V_1 + P_2V_2}{V_1 + V_2} = \frac{2\times4.5 + 3\times5.5}{10} = 25.5\times10^{-1}\) atm"),
  key="Verified on review (NTA key: 25, Resonance: 25.5)",
  note=NUMNOTE.format(n=1, m=21) + " NTA gives 25, Resonance 25.5. The total internal energy is conserved, so P = (P1V1 + P2V2)/(V1 + V2) = 25.5/10 = 2.55 atm exactly, i.e. x = 25.5; the answer is stored as 25.5 with tolerance 0.5 so that the integer entries 25 and 26 are also accepted.")

q(22, "Alternating Current",
  p("In a series LCR resonant circuit, the quality factor is measured as 100. If the inductance is increased by two fold and resistance is decreased by two fold, then the quality factor after this change will be ____"),
  [], {"value": 400, "tolerance": 0},
  p(r"\(Q = \frac{\omega L}{R}\)",
    r"\(\frac{Q'}{Q} = \frac{L'}{L}\times\frac{R}{R'}\)",
    r"\(= 2\times(2) = 4\)",
    r"\(Q' = 4Q = 4\times100 = 400\)"),
  note=NUMNOTE.format(n=2, m=22))

at(15)

q(23, "Current Electricity",
  p("In an electrical circuit, a battery is connected to pass 20 C of charge through it in a certain given time. The potential difference between two plates of the battery is maintained at 15 V. the work done by the battery is __"),
  [], {"value": 300, "tolerance": 0},
  p(r"\(\omega = QV\)",
    r"\(= 15 \times 20 = 300\) Joules"),
  note=NUMNOTE.format(n=3, m=23))

q(24, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The circuit contains two diodes each with a forward resistance of 50\(\Omega\) and with infinite reverse resistance. If the battery voltage is 6V, current through the 120 \(\Omega\) resistance is ____ mA.",
    img(24, 15, (405, 650, 670, 905), "a 6 V battery in series with a 120 ohm resistor, connected across two parallel branches: diode D1 with a 130 ohm resistor, and diode D2 (drawn in the opposite direction) with a 100 ohm resistor")),
  [], {"value": 20, "tolerance": 0},
  p(r"\(i = \frac{V}{R}\) &nbsp;&nbsp; [\(\because\) R = 130 + 50 + 120 \(\Omega\) = 300 \(\Omega\)]",
    r"\(i = \frac{6}{300}\) A \(= 20\times10^{-3}\) A",
    r"\(i = 20\) mA"),
  note=NUMNOTE.format(n=4, m=24))

q(25, "Electromagnetic Waves",
  p(r"A radiation is emitted by 1000 W bulb and it generates an electric field and magnetic field at P, placed at a distance of 2m. The efficiency of the bulb is 1.25% The value of peak electric field at P is \(x \times 10^{-1}\) V/m. Value of x is ............ . (Rounded &ndash;off to the nearest integer)",
    r"(Take \(\varepsilon_0 = 8.85\times10^{-12}\) C<sup>2</sup> N<sup>&minus;1</sup> m<sup>&minus;2</sup>, c = 3 &times; 10<sup>8</sup> ms<sup>&minus;1</sup>)"),
  [], {"value": 137, "tolerance": 0},
  p(r"\(I = \frac{1}{2}(\varepsilon_0 c)E_0^2 = \frac{\text{Power}}{4\pi(2)^2}\times\text{Efficiency}\)",
    r"\(\therefore\ \frac{1}{2}\times(4\pi\varepsilon_0)(c)E_0^2 = \frac{1000\times1.25}{4}\times\frac{1}{100}\)",
    r"\(\therefore\ \frac{1}{2}\times\frac{3\times10^8}{9\times10^9}\times E_0^2 = \frac{125}{40}\)",
    r"\(\therefore\ E_0 = 136.9\times10^{-1}\) V/m",
    r"\(= 137\times10^{-1}\) V/m"),
  note=NUMNOTE.format(n=5, m=25))

at(16)

q(26, "Laws of Motion",
  p(r"A person standing on a spring balance inside a stationary lift measures 60 kg. The weight of that person if the lift descends with uniform downward acceleration of 1.8 m/s<sup>2</sup> will be ......N.",
    r"(g = 10 m/s<sup>2</sup>)"),
  [], {"value": 492, "tolerance": 0},
  p(img(26, 16, (180, 770, 450, 940), "a person standing on a spring balance inside a lift that accelerates downward with a = 1.8 m/s squared", level=215),
    "FBD of man",
    img(26, 16, (185, 997, 365, 1192), "free-body diagram of the man: normal reaction N upward and weight mg downward, with the downward acceleration 1.8 m/s squared"),
    r"\(mg - N = 1.8\,m\)",
    r"\(N = m(10 - 1.8)\)",
    r"\(N = 60\times8.2\)",
    r"\(N = 492\) N",
    "Thus weight of the man will be 492 N"),
  note=NUMNOTE.format(n=6, m=26))

at(17)

q(27, "Laws of Motion",
  p(r"As shown in the figure, a block of mass \(\sqrt{3}\) kg is kept on a horizontal rough surface of coefficient of friction \(\frac{1}{3\sqrt{3}}\). The critical force to be applied on the vertical surface as shown at an angle 60&deg; with horizontal such that it does not move, will be 3x. The value of x will be (g = 10 m/s<sup>2</sup> ; \(\sin 60^\circ = \frac{\sqrt{3}}{2}\) ; \(\cos 60^\circ = \frac{1}{2}\))",
    img(27, 17, (315, 560, 735, 745), "a block of mass root 3 kg on a horizontal rough surface with coefficient of friction 1 over 3 root 3, pushed against a vertical wall on its left side by a force applied at 60 degrees to the horizontal, directed down and to the left")),
  [], {"value": 3.33, "tolerance": 0.01},
  p(r"\(N = \frac{\sqrt{3}F}{2} + mg\)",
    "for no slipping",
    img(27, 17, (525, 855, 880, 1110), "free-body diagram of the block: normal reaction N upward, the vertical component root 3 F over 2 of the applied force and the weight mg downward, the horizontal component F/2 acting on the block, and friction f on the other side"),
    r"\(\frac{F}{2} \le f_{max}\)",
    r"\(\frac{F}{2} \le \mu\left(\frac{\sqrt{3}}{2}F + mg\right)\)",
    r"\(\frac{F}{2} \le \frac{1}{3\sqrt{3}}\left(\frac{\sqrt{3}}{2}F + \sqrt{3}g\right)\)",
    r"\(\frac{F}{2} \le \frac{F}{6} + \frac{g}{3}\) ; &nbsp; \(\frac{F}{2} - \frac{F}{6} \le \frac{g}{3}\)",
    r"\(\frac{F}{3} \le \frac{g}{3}\)",
    r"\(F \le 10\)",
    r"Critical force \(F = 10\) N \(= 3x\), so, \(x = \frac{10}{3} \approx 3.33\)"),
  key="Verified on review (printed key: 10, which is the critical force F, not x)",
  note=NUMNOTE.format(n=7, m=27) + " The printed answer 10 is the critical force F; the question sets F = 3x, so x = 10/3 = 3.33 (stored with tolerance 0.01), as the printed working itself concludes.")

at(18)

q(28, "Waves",
  p(r"The mass per unit length of a uniform wire is 0.135 g/cm, a transverse wave of the form \(y = -0.21\sin(x + 30t)\) is produced in it, where x is in meter and t is in second. Then, the expected value of tension in the wire is \(x \times 10^{-2}\) N. Value of x is .......(Round&ndash;off to the nearest integer)"),
  [], {"value": 1215, "tolerance": 0},
  p(r"\(\mu = 0.135\) g/cm",
    r"\(\mu = \frac{0.135\times10^{-3}}{10^{-2}}\) kg/m",
    r"\(\mu = 135\times10^{-4}\) kg/m",
    r"\(\nu = \frac{\omega}{k} = \frac{30}{1} = 30\)",
    r"\(\nu = \sqrt{\frac{T}{\mu}} \Rightarrow T = \mu\nu^2\)",
    r"\(= 135\times10^{-4}\times900\)",
    r"\(T = 1215\times10^{-2}\) N"),
  key="Verified on review (NTA key: 12, Resonance: 1215)",
  note=NUMNOTE.format(n=8, m=28) + " NTA gives 12, Resonance 1215. With mu = 0.0135 kg/m and v = omega/k = 30 m/s, T = mu v^2 = 12.15 N = 1215 x 10^-2 N, so x = 1215 (NTA's 12 is the tension in newtons, not x).")

q(29, "Electromagnetic Waves",
  p(r"The maximum and minimum amplitude of an amplitude modulated wave is 16 V and 8V respectively. The modulation index for this amplitude modulated wave is \(x \times 10^{-2}\). The value of x is ......"),
  [], {"value": 33, "tolerance": 0},
  p(r"\(A_m = \frac{A_{max} - A_{min}}{2}\)",
    r"\(A_c = \frac{A_{max} + A_{min}}{2}\)",
    r"\(m_i = \frac{A_m}{A_c} = \frac{16 - 8}{16 + 8} = \frac{8}{24} = \frac{1}{3} = 33\times10^{-2}\)"),
  note=NUMNOTE.format(n=9, m=29))

q(30, "Laws of Motion",
  p(r"A boy pushes a box of mass 2 kg with a force \(\vec{F} = \left(20\hat{i} + 10\hat{j}\right)\) N on a frictionless surface. If the box was initially at rest, then........ m is displacement along the x&ndash;axis after 10s."),
  [], {"value": 500, "tolerance": 0},
  p(r"\(\vec{F} = 20\hat{i} + 10\hat{j}\)",
    r"\(\vec{a} = \frac{\vec{F}}{m} = \frac{20\hat{i} + 10\hat{j}}{2} = 10\hat{i} + 5\hat{j}\)",
    r"\(x = \frac{1}{2}\times a_xt^2\)",
    r"\(= \frac{1}{2}\times(10)\times(10)^2\)",
    r"\(x = 500\) m"),
  note=NUMNOTE.format(n=10, m=30))

paper.save()
