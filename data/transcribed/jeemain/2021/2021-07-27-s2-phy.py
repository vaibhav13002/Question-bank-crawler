"""27 Jul 2021 Shift 2, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-27-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM = "The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here."

at(2)

q(1, "Atoms",
  p(r"An electron and proton are separated by a large distance. The electron start approaching the proton with energy 3eV. The proton captures the electron and form a hydrogen atom in second excited state. The resulting photon is incident on a photosensitive metal of threshold wavelength 4000&Aring;. What is the maximum kinetic energy of the emitted photoelectron ?"),
  opts("No photoelectron would be emitted", "1.41 eV", "7.61 eV", "3.3 eV"),
  ["B"],
  p(r"Initial energy of electron = 3eV",
    r"Final energy \(= -\frac{13.6}{(3)^2}\) eV \(= -1.51\)",
    r"\(\Delta E = -4.51\)",
    r"this much energy is taken out by photon \(E_P = 4.51\) eV",
    r"\(KE_{max} = E_P - \frac{hc}{\lambda_{th}}\)",
    r"\(= 4.51 - \frac{12400}{4000} = 4.51 - 3.1 = 1.41\) eV"))

q(2, "Moving Charges and Magnetism",
  p(r"Figure A and B show two long straight wires of circular cross-section (a and b with \(a \lt b\)), carrying current I which is uniformly distributed across the cross-section. The magnitude of magnetic field B varies with radius r and an be represented as :",
    img(2, 2, (490, 800, 700, 920), "two long straight wires of circular cross-section carrying current I upwards: Fig. A with radius a and Fig. B with a larger radius b")),
  opts(img(2, 2, (200, 930, 425, 1118), "graph of B against r: two curves from the origin, line b rising to a higher peak at a larger r and line a peaking lower at a smaller r, both then falling off"),
       img(2, 2, (635, 930, 860, 1118), "graph of B against r: two curves from the origin, line a rising to a higher peak at a smaller r and line b peaking lower at a larger r, both then falling off, with b above a at large r"),
       img(2, 2, (200, 1135, 425, 1322), "graph of B against r: line a rising to a higher peak at a larger r and line b peaking lower at a smaller r, both then falling off"),
       img(2, 2, (635, 1135, 860, 1322), "graph of B against r: two lines from the origin that rise together, a peaking higher at a smaller r and b peaking lower beyond it, then falling off with the curves close together")),
  ["B"],
  p(r"B due to wire :",
    r"\(r \lt R \quad B = \frac{\mu_0 Jr}{2}\)",
    r"where \(J = \frac{i}{\pi R^2}\)",
    r"for wire of radius a \(J_1 = \frac{i}{\pi a^2}\)",
    r"for wire of radius b \(J_2 = \frac{i}{\pi b^2}\)",
    img(2, 3, (170, 435, 600, 632), "graph of B against r for one wire: a straight line from the origin O rising to the peak B max at point A at r = R, then a curve falling off for larger r"),
    r"slope of OA = J",
    r"\(B_{max} = \frac{\mu_0 JR}{2} = \frac{\mu_0 iR}{2\pi R^2} = \frac{\mu_0 i}{2\pi R}\)",
    r"we can see slope of wire of radius a (\(J_1\)) &gt; slope of wire of radius b (\(J_2\))",
    r"as \(b \gt a\) then \(B_{max}\) for \(a \gt B_{max}\) for b."))

at(3)

q(3, "Electrostatic Potential and Capacitance",
  p(r"A simple pendulum of mass 'm', length '\(\ell\)' and charge +q' suspended in the electric field produced by two conducting parallel plates as shown. The value of deflection of pendulum in equilibrium position will be :",
    img(3, 3, (315, 915, 772, 1212), "a simple pendulum of length l with bob of mass m and charge +q hanging in air between two parallel plates; the left plate at potential +V2 is partly filled with a hatched medium (K) of thickness t, the right plate is at potential minus V1, and the plates are a distance d apart")),
  opts(r"\(\tan^{-1}\left[\frac{q}{mg} \times \frac{C_1(V_2 - V_1)}{(C_1 + C_2)(d - t)}\right]\)",
       r"\(\tan^{-1}\left[\frac{q}{mg} \times \frac{C_1(V_2 + V_1)}{(C_1 + C_2)(d - t)}\right]\)",
       r"\(\tan^{-1}\left[\frac{q}{mg} \times \frac{C_2(V_1 + V_2)}{(C_1 + C_2)(d - t)}\right]\)",
       r"\(\tan^{-1}\left[\frac{q}{mg} \times \frac{C_2(V_2 - V_1)}{(C_1 + C_2)(d - t)}\right]\)"),
  ["C"],
  p(r"Considering one part of capacitor with dielectric as \(C_2\) and remaining with pendulum as \(C_1\) (As is not clearly mentioned in question)",
    img(3, 4, (170, 185, 625, 290), "the equivalent circuit: a node at V2, the capacitor C2 with dielectric, the capacitor C1, and a node at minus V1, all in series"),
    "Charge on each capacitor",
    r"\(= [V_2 - (-V_1)] \times \left[\frac{C_1 C_2}{C_1 + C_2}\right]\)",
    r"\(= \frac{C_1 C_2}{C_1 + C_2}(V_1 + V_2)\)",
    r"Potential difference across \(C_1\)",
    r"\(V_1 = \frac{Q}{C_1} = \frac{C_2(V_1 + V_2)}{(C_1 + C_2)}\)",
    r"\(E = \frac{V_1}{(d - t)}\)",
    r"\(E = \frac{C_2(V_1 + V_2)}{(C_1 + C_2)(d - t)}\)",
    r"Force \(= Eq = \frac{qC_2}{(C_1 + C_2)}\frac{(V_1 + V_2)}{(d - t)}\)",
    img(3, 4, (580, 585, 785, 735), "free-body diagram of the bob: tension T along the string at angle theta to the vertical, the force qE horizontal to the right and the weight mg downwards"),
    r"\(\theta = \tan^{-1}\left[\frac{q}{mg} \times \frac{C_2(V_1 + V_2)}{(C_1 + C_2)(d - t)}\right]\)"))

at(4)

q(4, "Oscillations",
  p(r"An object of mass 0.5 kg is executing simple harmonic motion. Its amplitude is 5 cm and time period (T) is 0.2 s. What will be the potential energy of the object at an instant \(t = \frac{T}{4}\) s starting from mean position. Assume that the initial phase of the oscillation is zero."),
  opts(r"\(6.2 \times 10^3\) J", r"\(1.2 \times 10^3\) J", "0.62 J", r"\(6.2 \times 10^{-3}\) J"),
  ["C"],
  p(r"At \(t = \frac{T}{4}\) particle is at extreme. \(K.E._{max} = \frac{1}{2}m\omega^2 A^2,\ T = 2\pi\sqrt{\frac{m}{K}}\)",
    r"\(\frac{1}{2} \times 0.5 \times \left(\frac{2\pi}{0.2}\right)^2 \times (0.05)^2\)",
    r"\(= 0.6168 \approx 0.62\)"))

at(5)

q(5, "Mechanical Properties of Fluids",
  p(r"A raindrop with radius R = 0.2 mm falls from a cloud at a height h = 2000 m above the ground. Assume that the drop is spherical throughout in fall and the force of buoyance may be neglected, then the terminal speed attained by the raindrop is : (Density of water \(f_w = 1000\) kg m<sup>&minus;3</sup> and density of air \(f_a = 1.2\) kg m<sup>&minus;3</sup>, g = 10 m/s<sup>2</sup>, Coefficient of viscosity of air = \(1.8 \times 10^{-5}\) Nsm<sup>&minus;2</sup>)"),
  opts(r"4.94 ms<sup>&minus;1</sup>", r"250.6 ms<sup>&minus;1</sup>", r"43.56 ms<sup>&minus;1</sup>", r"14.4 ms<sup>&minus;1</sup>"),
  ["A"],
  p(r"\(V_T = \frac{2R^2(f_w - f_a)g}{9\eta}\)",
    r"\(= \frac{2 \times (0.002)^2 \times (1000 - 1.2) \times 10}{9 \times 1.8 \times 10^{-5}} \approx 4.94\)"))

q(6, "Work, Energy and Power",
  p(r"An automobile of mass 'm' accelerates starting from origin and initially at rest, while the engine supplies constant power P. The position is given as a function of time by :"),
  opts(r"\(\left(\frac{8P}{9m}\right)^{1/2} t^{3/2}\)", r"\(\left(\frac{9P}{8m}\right)^{1/2} t^{3/2}\)",
       r"\(\left(\frac{9m}{8P}\right)^{1/2} t^{3/2}\)", r"\(\left(\frac{8P}{9m}\right)^{1/2} t^{2/3}\)"),
  ["A"],
  p(r"Energy supply = Pt",
    "in t sec",
    r"\(Pt = \frac{1}{2}mv^2\)",
    r"\(V = \sqrt{\frac{2pt}{m}}\)",
    r"\(\frac{dS}{dt} = \sqrt{\frac{2p}{m}}\sqrt{t}\)",
    r"\(\int_0^S dS = \sqrt{\frac{2p}{m}}\int_0^t t^{1/2}dt\)",
    r"\(S = \frac{2\sqrt{\frac{2p}{m}}\,t^{3/2}}{3}\)",
    r"\(t^{3/2} = \frac{3S}{2\sqrt{\frac{2p}{m}}}\)",
    r"\(S = \left(\frac{8P}{9m}\right)^{1/2} t^{3/2}\)"))

at(6)

q(7, "Atoms",
  p("Consider the following statements :",
    "(A) Atoms of each element emit characteristics spectrum.",
    "(B) According to Bohr's postulate, an electron in a hydrogen atom, revolves in a certain stationary orbit.",
    "(C) The density of nuclear matter depends on the size of the nucleus.",
    "(E) Radioactivity is an indication of the instability of nuclei.",
    "Choose the correct answer from the options given below :"),
  opts("A, B and E only", "A, C and E only", "B and D only", "A, B, C, D and E"),
  ["A"],
  p(r"A \(\rightarrow\) correct, Atom of each element do emit characteristics spectrum.",
    r"B \(\rightarrow\) correct, Bohr's model shows the motion of electrons in well define orbit called stationary orbit.",
    r"C \(\rightarrow\) wrong, density nucleus is constant.",
    r"D \(\rightarrow\) wrong, Neutrons can decay in proton, electron and an antineutrino",
    r"E \(\rightarrow\) Correct, Yes, unstable nuclei shows radioactivity"),
  note="The statements are lettered A, B, C, E (there is no statement D), although the options and the working refer to D. The answer is unaffected. Kept as printed.")

q(8, "Current Electricity",
  p(r"The resistance of a conductor at 15&deg;C is 16\(\Omega\) and at 100&deg;C is 20 \(\Omega\). What will be the temperature coefficient of resistance of the conductor ?"),
  opts(r"0.010 &deg;C<sup>&minus;1</sup>", r"0.033 &deg;C<sup>&minus;1</sup>", r"0.003 &deg;C<sup>&minus;1</sup>", r"0.042 &deg;C<sup>&minus;1</sup>"),
  ["C"],
  p(r"\(R' = R(1 + \alpha\Delta t)\)",
    r"\(20 = 16(1 + \alpha \cdot 85)\)",
    r"\(\alpha = \frac{\frac{20}{16} - 1}{85} = \frac{1}{4 \times 85} = 0.003\,^\circ\mathrm{C}^{-1}\)"))

q(9, "Ray Optics and Optical Instruments",
  p(r"The expected graphical representation of the variation of angle of deviation '\(\delta\)' with angle of incidence 'i' in a prism is :"),
  opts(img(9, 6, (200, 1025, 400, 1197), "graph of delta against i: a straight line rising from the origin"),
       img(9, 6, (630, 1025, 830, 1197), "graph of delta against i: an upward-opening-down arch, a curve rising to a maximum and then falling"),
       img(9, 6, (200, 1203, 400, 1378), "graph of delta against i: a U-shaped curve falling to a minimum and then rising"),
       img(9, 6, (630, 1203, 830, 1378), "graph of delta against i: a straight line falling from top left to bottom right")),
  ["C"],
  p(r"\(\therefore\ \delta = i + e - A.\)",
    img(9, 7, (170, 150, 430, 430), "graph of delta against i showing a U-shaped curve with minimum deviation delta min at i = e, and the points where i = 90 degrees (e = i min) and e = 90 degrees (i = i min) on the two arms, with delta max at the top")))

at(7)

q(10, "Electric Charges and Fields",
  p(r"What will be the magnitude of electric field at point O as shown in figure ? Each side of the figure is \(\ell\) and perpendicular to each other ?",
    img(10, 7, (315, 540, 687, 836), "a swastika-like arrangement of line segments of length l meeting at the centre O, with charges at the ends: A (minus q), B (plus q), C (2q), D (plus q), G (2q), E (2q), F (q) and H (minus q)")),
  opts(r"\(\frac{1}{4\pi\varepsilon_0}\frac{q}{(2\ell^2)}(2\sqrt{2} - 1)\)", r"\(\frac{1}{4\pi\varepsilon_0}\frac{2q}{(2\ell^2)}(\sqrt{2})\)",
       r"\(\frac{1}{4\pi\varepsilon_0}\frac{q}{\ell^2}\)", r"\(\frac{1}{4\pi\varepsilon_0}\frac{1}{(2\ell)^2}\)"),
  ["A"],
  p(img(10, 7, (170, 1045, 520, 1398), "the field vectors at O drawn along the axes and diagonals: E_A and E_E on the upper-left and upper-right diagonals, E_F up, E_B right, E_G left, E_C down, E_D and E_H on the lower diagonals"),
    r"\(E_A = \frac{kq}{(\sqrt{2}\,\ell)^2} = \frac{1}{2}\frac{kq}{\ell^2},\ E_B = \frac{kq}{(\ell)^2} = \frac{kq}{\ell^2},\ E_C = \frac{2kq}{(\ell)^2} = 2\frac{kq}{\ell^2},\ E_D = \frac{kq}{(\sqrt{2}\,\ell)^2} = \frac{1}{2}\frac{kq}{\ell^2}\)",
    r"\(E_E = \frac{2kq}{(\sqrt{2}\,\ell)^2} = \frac{kq}{\ell^2},\ E_F = \frac{kq}{(\ell)^2} = \frac{kq}{\ell^2},\ E_G = \frac{2kq}{(\ell)^2} = 2\frac{kq}{\ell^2},\ E_H = \frac{kq}{(\sqrt{2}\,\ell)^2} = \frac{1}{2}\frac{kq}{\ell^2}\)",
    img(10, 8, (170, 242, 485, 438), "the resultant vectors at O: one of magnitude half of kq over l squared along the upper-right diagonal, kq over l squared to the left and kq over l squared downwards"),
    r"\(E_{net} = \sqrt{2}\frac{kq}{\ell^2} - \frac{kq}{2\ell^2} = \frac{1}{4\pi\varepsilon_0}\frac{q}{(2\ell^2)}(2\sqrt{2} - 1)\)"))

at(8)

q(11, "Gravitation",
  p(r"Two identical particles of mass 1 kg each to round a circle of radius R, under the action of their mutual gravitational attraction. The angular speed of each particle is :"),
  opts(r"\(\frac{1}{2R}\sqrt{\frac{1}{G}}\)", r"\(\sqrt{\frac{2G}{R^3}}\)", r"\(\frac{1}{2}\sqrt{\frac{G}{R^3}}\)", r"\(\sqrt{\frac{G}{2R^3}}\)"),
  ["C"],
  p(r"\(\frac{Gm^2}{4R^2} = m\omega^2 R\)",
    r"\(\omega = \sqrt{\frac{Gm}{4R^3}};\quad \omega = \frac{1}{2}\sqrt{\frac{G}{R^3}}\)"))

q(12, "Gravitation",
  p(r"The planet Mars has two moons, if one of them has a period 7 hours, 30 minutes and an orbital radius of \(9.0 \times 10^3\) km. Find the mass of Mars. (Given \(\frac{4\pi^2}{G} = 6 \times 10^{11}\ \mathrm{N^{-1}\,m^{-2}\,kg^2}\))"),
  opts(r"\(7.02 \times 10^{25}\) kg", r"\(2.25 \times 10^{21}\) kg", r"\(5.96 \times 10^{19}\) kg", r"\(6.00 \times 10^{23}\) kg"),
  ["D"],
  p(r"\(m\omega^2 R = \frac{GmM}{R^2}\)",
    r"\(\omega^2 = \frac{GM}{R^3}\)",
    r"\(T = \frac{2\pi}{\omega} = \frac{2\pi}{\sqrt{\frac{GM}{R^3}}};\quad \frac{GM}{R^3} = \frac{4\pi^2}{T^2}\)",
    r"\(M = \frac{4\pi^2 R^3}{GT^2} = \frac{6 \times 10^{11} \times (9 \times 10^6)^3}{(7 \times 3600 + 30 \times 60)^2} = 6 \times 10^{23}\) kg"))

at(9)

q(13, "Thermodynamics",
  p(r"One mole of an ideal gas is taken through an adiabatic process where the temperature rises from 27&deg;C to 37&deg;C. If the ideal gas is composed of polyatomic molecule that has 4 vibrational modes, which of the following is true ? (R = 8.314 J mol<sup>&minus;1</sup> K<sup>&minus;1</sup>)"),
  opts("Work done by the gas is close to 582 J", "Work done on the gas is close to 332 J", "Work done on the gas is close to 582 J", "Work done by the gas is close to 332 J"),
  ["C"],
  p(r"\(f = 3 + 3 + (4 \times 2)\)",
    r"\(f = 14\)",
    r"\(W = \frac{P_1V_1 - P_2V_2}{\gamma - 1} = \frac{nR(T_1 - T_2)}{\gamma - 1}\)",
    r"\(= \frac{1 \times 8.314 \times (-10)}{\left(\frac{8}{7} - 1\right)}\quad \left(\because \gamma = 1 + \frac{2}{f} = \frac{8}{7}\right)\)",
    r"\(= -582\) J"))

q(14, "Units and Measurement",
  p(r"A physical quantity 'y' is represented by the formula \(y = m^2 r^{-4} g^x \ell^{-3/2}\). If the percentage errors found in y, m, r, \(\ell\) and g  are 18, 1, 0.5, 4 and p respectively, then find the value of x and p."),
  opts(r"4 and \(\pm 3\)", r"8 and \(\pm 2\)", r"\(\frac{16}{3}\) and \(\pm\frac{3}{2}\)", r"5 and \(\pm 2\)"),
  ["C"],
  p(r"\(\%y = 2(\%m) + 4(\%r) + x(\%g) + \frac{3}{2}(\%\ell)\)",
    r"\(18 = 2 \times 1 + 4 \times 0.5 + x(p) + \frac{3}{2} \times 4\)",
    r"\(18 = 2 + 2 + xp + 6\)",
    r"\(xp = 8\)",
    "Only option (3) satisfied"))

q(15, "Thermodynamics",
  p(r"Two Carnot engines A and B operate in series such that engine A absorbs heat at \(T_1\) and rejects heat to a sink at temperature T. Engine B absorbs half of the heat rejected by Engine A and rejects heat to the sink at \(T_3\), when workdone in both the cases is equal, the value of T is :"),
  opts(r"\(\frac{3}{2}T_1 + \frac{1}{3}T_3\)", r"\(\frac{1}{3}T_1 + \frac{2}{3}T_3\)", r"\(\frac{2}{3}T_1 + \frac{3}{2}T_3\)", r"\(\frac{2}{3}T_1 + \frac{1}{3}T_3\)"),
  ["D"],
  p(img(15, 10, (170, 150, 760, 295), "two Carnot engines in series: a source, engine A taking heat Q1 and giving work W and heat Q2 to the middle reservoir, then engine B taking Q2/2, giving work W and rejecting heat Q3 to the sink"),
    r"\(W = Q_1 - Q_2\)",
    r"\(W = \frac{Q_2}{2} - Q_3\)",
    r"\(Q_1 - Q_2 = \frac{Q_2}{2} - Q_3\)",
    r"\(Q_1 + Q_3 = \frac{3}{2}Q_2\)",
    r"\(\frac{Q_1}{Q_2} + \frac{Q_3}{2Q_2/2} = \frac{3}{2}\)",
    r"\(T_2 = \frac{2}{3}T_1 + \frac{1}{3}T_3\)"),
  note="The working names the middle temperature \\(T_2\\); the question calls it T. Kept as printed.")

at(10)

q(16, "Units and Measurement",
  p("Match List I with List II",
    r"<table><tr><th></th><th>List I</th><th></th><th>List II</th></tr>"
    r"<tr><td>(a)</td><td>Capacitance, C</td><td>(i)</td><td>\(M^1L^1T^{-3}A^{-2}\)</td></tr>"
    r"<tr><td>(b)</td><td>Permittivity of free space, \(\varepsilon_0\)</td><td>(ii)</td><td>\(M^{-1}L^{-3}T^4A^2\)</td></tr>"
    r"<tr><td>(c)</td><td>Permeability of free space, \(\mu_0\)</td><td>(iii)</td><td>\(M^{-1}L^{-2}T^4A^2\)</td></tr>"
    r"<tr><td>(d)</td><td>Electric field, E</td><td>(iv)</td><td>\(M^1L^1T^{-2}A^2\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts(r"(a) \(\rightarrow\) (iii), (b) \(\rightarrow\) (iv), (c) \(\rightarrow\) (ii), (d) \(\rightarrow\) (i)",
       r"(a) \(\rightarrow\) (iii), (b) \(\rightarrow\) (ii), (c) \(\rightarrow\) (iv), (d) \(\rightarrow\) (i)",
       r"(a) \(\rightarrow\) (iv), (b) \(\rightarrow\) (ii), (c) \(\rightarrow\) (iii), (d) \(\rightarrow\) (i)",
       r"(a) \(\rightarrow\) (iv), (b) \(\rightarrow\) (iii), (c) \(\rightarrow\) (ii), (d) \(\rightarrow\) (i)"),
  ["B"],
  None,
  note="The List II dimensions are printed as shown: (i) has \\(A^{-2}\\) and (iv) has \\(A^{2}\\), but the true dimensions are \\(MLT^{-3}A^{-1}\\) for the electric field and \\(MLT^{-2}A^{-2}\\) for \\(\\mu_0\\). The matching in the answer (2) is still the intended one. Kept as printed. No solution is printed.")

q(17, "Alternating Current",
  p(r"A 100 \(\Omega\) resistance, a 0.1 \(\mu\)F capacitor and an inductor are connected in series across a 250 V supply at variable frequency, Calculate the value of inductance of inductor at which resonance will occur, Given that the resonant frequency is 60 Hz."),
  opts(r"\(7.03 \times 10^{-5}\) H", "0.70 H", "70.3 mH", "70.3 H"),
  ["D"],
  p(r"\(\omega = 2\pi f = 120\pi\)",
    "In resonance condition",
    r"\(\omega L = \frac{1}{\omega C}\ \Rightarrow\ L = \frac{1}{\omega^2 C} = \frac{1}{(120\pi)^2 \times 0.1 \times 10^{-6}} = 70.3\) H"))

at(11)

q(18, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Find the truth table for the function Y of a and B represented in the following figure.",
    img(18, 11, (240, 140, 800, 300), "a logic circuit: input A goes to one input of an AND gate; input B goes to the other input of the AND gate and also through a NOT gate to one input of an OR gate; the AND output goes to the other input of the OR gate whose output is Y")),
  opts(img(18, 11, (205, 320, 385, 487), "truth table with columns A, B, Y and rows 00 gives 0, 01 gives 1, 10 gives 0, 11 gives 0"),
       img(18, 11, (430, 320, 602, 487), "truth table with columns A, B, Y and rows 00 gives 0, 01 gives 1, 10 gives 1, 11 gives 1"),
       img(18, 11, (645, 320, 825, 487), "truth table with columns A, B, Y and rows 00 gives 1, 01 gives 0, 10 gives 1, 11 gives 1"),
       img(18, 11, (855, 320, 1032, 487), "truth table with columns A, B, Y and rows 00 gives 0, 01 gives 0, 10 gives 0, 11 gives 1")),
  ["C"],
  None)

q(19, "Laws of Motion",
  p(r"A particle of mass M originally at rest is subjected to a force whose direction is constant but magnitude varies with time according to the relation",
    r"\[F = F_0\left[1 - \left(\frac{t - T}{T}\right)^2\right]\]",
    r"Where \(F_0\) and T are constants. The force acts only for the time interval 2T. The velocity v of the particle after time 2T is :"),
  opts(r"\(\frac{2F_0T}{M}\)", r"\(\frac{F_0T}{2M}\)", r"\(\frac{4F_0T}{3M}\)", r"\(\frac{F_0T}{3M}\)"),
  ["C"],
  p("acceleration of ball",
    r"\(a = \frac{F}{m}\)",
    r"\(a = \frac{F_0}{m}\left[1 - \left(\frac{t - T}{T}\right)^2\right]\)",
    r"\(\frac{dv}{dt} = \frac{F_0}{m}\left[1 - \left(\frac{t - T}{T}\right)^2\right]\)",
    r"\(\int_0^v dv = \frac{F_0}{m}\int_0^{2T}\left[1 - \left(\frac{t - T}{T}\right)^2\right]dt\)",
    r"\(V = \frac{F_0}{m}\left[t - \frac{1}{3T^2}(t - T)^3\right]_0^{2T}\)",
    r"\(V = \frac{F_0}{m}\left\{\left[2T - \frac{1}{3T^2}(2T - T)^3\right] - \left[0 - \frac{(-T)^3}{3T^2}\right]\right\}\)",
    r"\(V = \frac{4F_0T}{3M}\)"))

at(12)

q(20, "Work, Energy and Power",
  p(r"Given below is the plot of a potential energy function U(x) for a system, in which a particle is in one dimensional motion, while a conservative force F(x) acts on it. Suppose that",
    img(20, 12, (315, 225, 732, 495), "graph of U in joules against x: U is 8 J for x below x1, falls to a minimum of 0 at x2, rises to a local maximum of 4 J at x3, dips and rises to 6 J at x4 and stays 6 J beyond; a dashed line marks E mech = 8 J"),
    r"[where K.E. = kinetic energy]"),
  opts(r"at \(x = x_3\), K.E. = 4", r"at \(x \gt x_4\), K.E. is constant throughout the region.",
       r"at \(x \lt x_1\), K.E. is smallest and the particle is moving at the slowest speed.",
       r"at \(x = x_2\), K.E. is greatest and the particle is moving at the fastest speed."),
  ["C"],
  p(r"\(KE + U\) = Total energy = constant"),
  note="The question text ends with 'Suppose that' and breaks off; kept as printed. Option (2) reads 'at x > x4'.")

q(21, "Work, Energy and Power",
  p(r"A small block slides down from the top of hemisphere of radius R = 3 m as shown in the figure. The height 'h' at which the block will lose contact with the surface of the sphere is ______",
    r"<b>(Assume there is no friction between the block and the hemisphere)</b>",
    img(21, 12, (425, 940, 768, 1115), "a block sliding off the top of a hemisphere of radius R with centre O; a point A on the surface at angle theta from the vertical, the height h of A above the base and the distance R minus h below the top")),
  [], {"value": 2, "tolerance": 0},
  p(img(21, 12, (180, 1220, 420, 1402), "a block of mass m on the hemisphere at angle theta from the vertical with speed v along the surface, weight mg downwards, radius R"),
    "From work energy theorem \\(W = \\Delta K\\)",
    r"\(Mg(R - R\cos\theta) = \frac{1}{2}mv^2\)",
    r"\(v = \sqrt{2gR(1 - \cos\theta)}\)",
    r"To loose contact \(\frac{mv^2}{R} = mg\cos\theta\)",
    r"\(2mg(1 - \cos\theta) = mg\cos\theta\)",
    r"\(2 - 2\cos\theta = \cos\theta\)",
    r"\(\cos\theta = 2/3 = \frac{h}{R} = \frac{h}{3}\ \Rightarrow\ h = 2\) m"),
  note=NUM)

at(13)

q(22, "Oscillations",
  p(r"A particle executes simple harmonic motion represented by displacement function as \(x(t) = A\sin(\omega t + \phi)\). If the position and velocity of the particle at t = 0 s and 2 cm and \(2\omega\) cm s<sup>&minus;1</sup> respectively, then its amplitude is \(x\sqrt{2}\) cm where the value of x is ________"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(2 = A\sin(0 + \phi)\)",
    r"\(\Rightarrow \sin\phi = \frac{2}{A}\)",
    r"\(\Rightarrow \cos\phi = \sqrt{1 - \frac{4}{A^2}} = \sqrt{\frac{A^2 - 4}{A^2}}\)",
    r"\(V = \frac{dx}{dt}\)",
    r"\(V = A\omega\cos(\omega t + \phi)\)",
    r"\(\Rightarrow 2\omega = A\omega\cos(0 + \phi)\)",
    r"\(\Rightarrow 2 = A\cos\phi\)",
    r"\(\Rightarrow A = \frac{2}{\cos\phi}\)  ................. (i)",
    r"\(\Rightarrow A = \frac{2}{\sqrt{\frac{A^2 - 4}{A^2}}}\)",
    r"\(\Rightarrow A = \frac{2A}{\sqrt{A^2 - 4}}\)",
    r"\(\Rightarrow \sqrt{A^2 - 4} = 2\)",
    r"\(\Rightarrow A = \pm\sqrt{8} = \pm 2\sqrt{2}\)"),
  note=NUM + " The working ends at the amplitude \\(2\\sqrt{2}\\) cm without stating x = 2; the answer is as printed.")

at(14)

q(23, "Electromagnetic Induction",
  p(r"In the given figure the magnetic flux through the loop increases according to the relation \(\phi_B(t) = 10t^2 + 20t\), where \(\phi_B\) is in milliwebers and t is in seconds. The magnitude of current through R = 2\(\Omega\) resistor at t = 5 s is ______mA.",
    img(23, 14, (458, 225, 732, 410), "a rectangular loop with a resistor R = 2 ohm in its top side, in a region of magnetic field directed into the page (crosses)")),
  [], {"value": 60, "tolerance": 0},
  p(r"\(\varepsilon = \left|-\frac{d\phi}{dt}\right| = (20t + 20) \times 10^{-3}\)",
    r"at \(t = 5\) sec, \(\varepsilon = 120 \times 10^{-3}\) V",
    r"thus, \(i = \frac{\varepsilon}{R} = \frac{120}{2} \times 10^{-3} = 60\) mA"),
  note=NUM)

q(24, "Motion in a Plane",
  p(r"A swimmer wants to cross a river from point A to point B. Line AB makes an angle of 30&deg; with the flow of river. Magnitude of velocity of the swimmer is same as that of the river. The angle \(\theta\) with the line AB should be ____________&deg;, so that the swimmer reaches point B.",
    img(24, 14, (475, 770, 715, 950), "a river with flow towards the right shown by arrows; the swimmer starts at A on the bottom bank, point B is on the top bank, line AB makes 30 degrees with the bank, and the swimmer heads at angle theta to the line AB on its upstream side")),
  [], {"value": 30, "tolerance": 0},
  p(r"\(\vec{V}_M = \vec{V}_{M,R} + \vec{V}_R\)",
    r"\(V_M\) should be along line AB",
    r"As \(|\vec{V}_{M,R}| = |\vec{V}_R|\)",
    img(24, 14, (200, 1125, 540, 1312), "vector diagram from A: V_R along the river, V_M,R at angle theta to the line AB on the other side, and the resultant V_M along AB, which makes 30 degrees with V_R"),
    r"\(\therefore\) \(V_M\) should be along angle bisector of angle between \(\vec{V}_{M,R}\) and \(\vec{V}_R\)",
    r"\(\therefore\ \theta = 30^\circ\)"),
  note=NUM)

at(15)

q(25, "Wave Optics",
  p(r"The difference in the number of waves when yellow light propagates through air and vacuum columns of the same thickness is one. The thickness of the column is ______mm. [Refractive index of air = 1.0003, wavelength of yellow light in vaccum = 6000&Aring;]"),
  [], {"value": 2, "tolerance": 0},
  p(r"Let thickness of air column \(= \ell\)",
    r"\(n_a - n_v = 1\)",
    r"\(\ell\left(\frac{1}{\lambda_a} - \frac{1}{\lambda_v}\right) = 1\)",
    r"\(\ell\left(\frac{1.0003}{6000} - \frac{1}{6000}\right) = 1\)",
    r"\(\ell = 2\) mm"),
  note=NUM)

q(26, "Electromagnetic Waves",
  p(r"The maximum amplitude for an amplitude modulated wave is found to be 12 V while the minimum amplitude is found to be 3V. The modulation index is 0.6 x where x is _____"),
  [], {"value": 1, "tolerance": 0},
  p(r"Modulation index \(= \frac{A_{max} - A_{min}}{A_{max} + A_{min}} = \frac{12 - 3}{12 + 3} = 0.6\)",
    "So x = 1"),
  note=NUM)

q(27, "System of Particles and Rotational Motion",
  p(r"In the given figure, two wheels P and Q are connected by a belt B. The radius of P is three times as that of Q. In case of same rotational kinetic energy, the ratio of rotational inertias \(\left(\frac{I_1}{I_2}\right)\) will be x : 1. The value of x will be ______",
    img(27, 15, (405, 940, 788, 1105), "two wheels P (large, radius 3R) and Q (small, radius R) connected by a belt B passing over both")),
  [], {"value": 9, "tolerance": 0},
  p("As tangential velocities are same",
    r"\(3P \times \omega_P = R \times \omega_Q\)",
    r"\(\frac{\omega_Q}{\omega_P} = 3\)",
    r"As \(\frac{1}{2}I_P\omega_P^2 = \frac{1}{2}I_Q\omega_Q^2;\quad \frac{I_P}{I_Q} = \left(\frac{\omega_Q}{\omega_P}\right)^2 = 9\)"),
  note=NUM + " The working prints the radii as P and R in '3P x omega_P = R x omega_Q'; the radii are 3R and R. It does not change the answer. Kept as printed.")

at(16)

q(28, "Atoms",
  p(r"The K<sub>&alpha;</sub> X&ndash;ray of molybdenum has wavelength 0.071 nm. If the energy of a molybdenum atom with a K electron knocked out is 27.5 keV, the energy of this atom when an L electron is knocked out will be____keV. (Round off to the nearest integer) (h = \(4.14 \times 10^{-15}\) eVs, c = \(3 \times 10^8\) ms<sup>&minus;1</sup>)"),
  [], {"value": 10, "tolerance": 0},
  p(r"\(K_\alpha = \frac{hc}{\lambda} = 0.071 \times 10^{-9} = 17.49\) eV",
    "Energy difference between L and K",
    r"\(\Rightarrow E_K - E_L = 17.49\)",
    r"\(E_L = 27.5 - 17.49 \approx 10\) eV"),
  note=NUM + " The working prints the energies in eV and the first line as 'hc/lambda = 0.071 x 10^-9 = 17.49'; the figures are in keV (17.49 keV, 10 keV), as the answer in keV shows. Kept as printed.")

q(29, "Current Electricity",
  p(r"For the circuit shown, the value of current at time t = 3.2 s will be ______A.",
    img(29, 16, (170, 545, 762, 825), "Figure 1: graph of V(t) against t in seconds, rising linearly from 0 to 5 V at t = 2 s, staying 5 V until t = 3 s, rising to 10 V at t = 4 s and then constant at 10 V. Figure 2: a circuit with the source V(t), a resistor R = 1 ohm and a 5 V battery in series with current I"),
    r"[Voltage distribution V(t) is shown by Fig. (1) and the circuit is shown in Fig. (2)]"),
  [], {"value": 1, "tolerance": 0},
  p(img(29, 16, (170, 940, 520, 1178), "the V(t) graph with the point at t = 3.2 s marked, where V is 6 V, between t = 3 s (5 V) and t = 4 s (10 V)"),
    r"\(\frac{\Delta V}{(3.2 - 3)} = \frac{5}{1}\)",
    r"\(\Delta V = 1\)",
    r"\(I = \frac{\Delta V}{R} = 1\) A"),
  note=NUM)

at(17)

q(30, "Mechanical Properties of Fluids",
  p(r"The water is filled upto height of 12 m in a tank having vertical sidewalls. A hole is made in one of the walls at a depth 'h' below the water level. The value of 'h' for which the emerging stream of water strikes the ground at the maximum range is _____m."),
  [], {"value": 6, "tolerance": 0},
  p(r"\(R = 2\sqrt{hh'}\)",
    img(30, 17, (465, 395, 830, 562), "a tank of water of height H with a hole in its side wall at depth h below the surface and height h' above the base; the stream leaves the hole and lands at horizontal distance R from the wall"),
    r"R is maximum when \(h' = h\)",
    r"\(\therefore\ h' = h = H/2\)",
    r"\(= 12/2 = 6\)"),
  note=NUM)

paper.save()
