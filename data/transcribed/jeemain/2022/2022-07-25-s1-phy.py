"""25 Jul 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-25-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"If momentum [P], area [A] and time [T] are taken as fundamental quantities, then the dimensional formula for coefficient of viscosity is :"),
  opts(r"\([\mathrm{P\,A^{-1}\,T^{0}}]\)", r"\([\mathrm{P\,A\,T^{-1}}]\)", r"\([\mathrm{P\,A^{-1}\,T}]\)", r"\([\mathrm{P\,A^{-1}\,T^{-1}}]\)"),
  ["A"],
  p(r"\([\eta] = [P]^a [A]^b [T]^c\)",
    r"\([ML^{-1}T^{-1}] = [MLT^{-1}]^a [L^2]^b [T]^c\)",
    r"\(1 = a\)",
    r"\(-1 = a + 2b\)",
    r"\(-1 = -a + c\)",
    r"\([a = 1] = (c = 0)\)",
    r"\(-1 = 1 + 2b\)",
    r"\([b = -1]\)",
    r"\([\eta] = [PA^{-1}T^{0}]\)"))

q(2, "Units and Measurement",
  p("Which of the following physical quantities have the same dimensions ?"),
  opts(r"Electric displacement (\(\vec{D}\)) and surface charge density",
       "Displacement current and electric field",
       "Current density and surface charge density",
       "Electric potential and energy"),
  ["A"],
  p(r"Electric displacement vector is \(\varepsilon E \propto \varepsilon \times \frac{\sigma}{\varepsilon_0}\)",
    r"i.e. \(\propto \sigma\)"))

at(3)

q(3, "Motion in a Plane",
  p("A person moved from A to B on a circular path as shown in figure. If the distance travelled by him is 60 m, then the magnitude of displacement would be :",
    r"(Given \(\cos 135^\circ = -0.7\))",
    img(3, 3, (122, 235, 348, 462), "a circle with centre O; the person goes anticlockwise from A, on the right end of the horizontal radius OA, to B on the upper left of the circle, with the angle AOB marked 135 degrees")),
  opts("42 m", "47 m", "19 m", "40 m"),
  ["B"],
  p(r"\(60 = \frac{3\pi R}{4}\), \(\theta = \frac{\pi}{R}\)",
    r"\(S = \sqrt{R^2 + R^2 + 2R^2\,\frac{1}{2}}\)",
    r"\(R\sqrt{2 + \sqrt{2}}\)",
    r"\(\frac{60 \times 4}{3\pi}\sqrt{3.4}\)"),
  note="The printed working is garbled (for example \\(\\theta = \\pi/R\\) and the factor \\(\\frac{1}{2}\\) in the root); it is kept as printed. The answer 47 m is correct: chord = 2R sin 67.5\u00b0 with R = 80/\u03c0 m.")

q(4, "Work, Energy and Power",
  p(r"A body of mass 0.5 kg travels on straight line path with velocity \(v = (3x^2 + 4)\) m/s. The net workdone by the force during its displacement from \(x = 0\) to \(x = 2\) m is :"),
  opts("64 J", "60 J", "120 J", "128 J"),
  ["B"],
  p(r"\(V_{x=0} = 4\)",
    r"\(V_{x=2} = 16\)",
    r"\(W_{all} = \Delta KE = KE_F - KE_{ini} = \frac{1}{2}m\,(V_F^2 - v_{ini}^2)\)",
    r"\(W_{all} = \frac{1}{2} \times \frac{1}{2}\left((16)^2 - (4)^2\right) = 60\) J"))

at(4)

q(5, "System of Particles and Rotational Motion",
  p("A solid cylinder and a solid sphere, having same mass M and radius R, roll down the same inclined plane from top without slipping. They start from rest. The ratio of velocity of the solid cylinder to that of the solid sphere, with which they reach the ground, will be :"),
  opts(r"\(\sqrt{\frac{5}{3}}\)", r"\(\sqrt{\frac{4}{5}}\)", r"\(\sqrt{\frac{3}{5}}\)", r"\(\sqrt{\frac{14}{15}}\)"),
  ["D"],
  p(r"\(\frac{V_{cy}}{V_{solid}} = \sqrt{\frac{1 + \frac{2}{5}}{1 + \frac{1}{2}}} = \sqrt{\frac{7}{5} \times \frac{2}{3}} = \sqrt{\frac{14}{15}}\)"))

q(6, "Gravitation",
  p("Three identical particles A, B and C of mass 100 kg each are placed in a straight line with AB = BC = 13 m. The gravitational force on a fourth particle P of the same mass is F, when placed at a distance 13 m from the particle B on the perpendicular bisector of the line AC. The value of F will be approximately :"),
  opts("21 G", "100 G", "59 G", "42 G"),
  ["B"],
  p(img(6, 5, (270, 205, 610, 420), "points A, B, C in a horizontal line with AB = BC = r and the particle at D directly above B; the forces F3 from A along DA and F1 from C along DC make angle theta with the vertical DB, the force F2 from B points down, and the components F3 sin theta, F1 sin theta and F1 cos theta, F3 cos theta are marked"),
    r"\(DC = DA = r\sqrt{2} = 13\sqrt{2}\) m",
    r"Let \(F = F_0\)",
    r"\(\vec{F}_1 = \frac{F_0}{2}\) ; \(\vec{F}_3 = \frac{F_0}{2}\) ; \(|\vec{F}_D| = \frac{2F_0}{2}\cos\theta + F_0\)",
    r"\(|\vec{F}_D| = F_0(\cos\theta + 1) = \frac{G(100)^2}{13^2}\left(\frac{13}{13\sqrt{2}} + 1\right) = |\vec{F}_D| = \frac{G(100)^2}{13^2}\left(\frac{1 + \sqrt{2}}{\sqrt{2}}\right) = 100\) G"))

q(7, "Thermodynamics",
  p(r"A certain amount of gas of volume V at 27&deg;C temperature and pressure \(2 \times 10^7\ \mathrm{Nm^{-2}}\) expands isothermally until its volume gets doubled. Later it expands adiabatically until its volume gets redoubled. The final pressure of the gas will be (Use \(\gamma = 1.5\)) :"),
  opts(r"\(3.536 \times 10^5\) Pa", r"\(3.536 \times 10^6\) Pa", r"\(1.25 \times 10^6\) Pa", r"\(1.25 \times 10^5\) Pa"),
  ["B"],
  p(img(7, 5, (170, 1055, 450, 1260), "a P-V graph: pressure falls from Pi at volume V to Pi/2 at 2V along an isothermal curve, then falls further along a steeper adiabatic curve to volume 4V"),
    r"\(\left(\frac{P_i}{2}\right)(2V)^\gamma = P_f(4V)^\gamma\)",
    r"\(P_f = \frac{P_i}{2^{\gamma+1}} = \frac{2 \times 10^7}{2^{5/2}} = \frac{10^7}{2\sqrt{2}} = 3.5 \times 10^6\ \mathrm{N/m^2}\)"))

at(6)

q(8, "Kinetic Theory",
  p("Following statements are given :",
    "(A) The average kinetic energy of a gas molecule decreases when the temperature is reduced.",
    "(B) The average kinetic energy of a gas molecule increases with increase in pressure at constant temperature.",
    "(C) The average kinetic energy of a gas molecule decreases with increase in volume.",
    "(D) Pressure of a gas increases with increase in temperature at constant pressure.",
    "(E) The volume of gas decreases with increase in temperature.",
    "Choose the correct answer from the options given below :"),
  opts("(A) and (D) only", "(A), (B) and (D) only", "(B) and (D) only", "(A), (B) and (E) only"),
  ["A"],
  p(r"\(KE_{AV} = \frac{1}{2}kT\)",
    "Pressure of gas increases with increase in temperature at constant volume. There is mistake in option (D)"),
  status="NEEDS_REVIEW",
  note="Statement (D) as printed says \"at constant pressure\", which is wrong (pressure rises with temperature at constant volume); the solution itself says there is a mistake in option (D). NTA's key and Resonance's key are both (A) 'A and D only', which includes this faulty statement.")

q(9, "Oscillations",
  p(img(9, 6, (210, 805, 680, 965), "two horizontal spring-mass systems between fixed walls. In (A) a block of mass m with a mass 2m fixed on top is joined to two springs, each of constant k. In (B) a block of mass m is joined to a spring of constant k on the left and a spring of constant 2k on the right"),
    r"In figure (A), mass '2 m' is fixed on mass 'm' which is attached to two springs of spring constant k. In figure (B), mass 'm' is attached to two springs of spring constant 'k' and '2k'. If mass 'm' in (A) and in (B) are displaced by distance '\(x\)' horizontally and then released, then time period \(T_1\) and \(T_2\) corresponding to (A) and (B) respectively follow the relation."),
  opts(r"\(\frac{T_1}{T_2} = \frac{3}{\sqrt{2}}\)", r"\(\frac{T_1}{T_2} = \sqrt{\frac{3}{2}}\)",
       r"\(\frac{T_1}{T_2} = \sqrt{\frac{2}{3}}\)", r"\(\frac{T_1}{T_2} = \frac{\sqrt{2}}{3}\)"),
  ["A"],
  p(r"\(T_1 = 2\pi\sqrt{\frac{3m}{2k}}\)",
    r"\(T_2 = 2\pi\sqrt{\frac{m}{3k}}\)",
    r"\(\frac{T_1}{T_2} = \sqrt{\frac{9}{2}} = \frac{3}{\sqrt{2}}\)"))

at(7)

q(10, "Electrostatic Potential and Capacitance",
  p(r"A condenser of 2 \(\mu\)F capacitance is charged steadily from 0 to 5 C. Which of the following graph represents correctly the variation of potential difference (V) across it's plates with respect to the charge (Q) on the condenser ?"),
  opts(img(10, 7, (218, 505, 450, 675), "graph of V (in units of 10^6 V) against Q (in C): a straight line from the origin rising to V = 2.5 at Q = 5, with dashed guide lines"),
       img(10, 7, (218, 690, 450, 865), "graph of V (in units of 10^6 V) against Q (in C): a curve from the origin that bends upward, reaching V = 5 at Q = 5, with dashed guide lines"),
       img(10, 7, (218, 875, 450, 1050), "graph of V (in units of 10^6 V) against Q (in C): a straight line from the origin rising to V = 5 at Q = 5, with dashed guide lines"),
       img(10, 7, (200, 1065, 470, 1265), "graph of V (in units of 10^6 V) against Q (in C): a curve from the origin that flattens out towards V = 2.5, with a dashed guide line at 2.5 and Q marked at 5")),
  ["A"],
  p(r"\(Q = CV\)",
    r"\(V = \frac{Q}{C}\), At \(Q = 0\), \(V = 0\),",
    r"At \(Q = 5\ \mu\)C, \(V = \frac{5\ \mu C}{2\ \mu F} = 2.5\) volt",
    r"Since \(C\) = constant, so \(V \propto Q\), so the graph will be a straight line."),
  note="The question says the charge goes from 0 to 5 C, while the graph axes and the solution use 5 \u00b5C (V = 2.5 V); the options show V in units of 10^6 V. Kept as printed; the key (A) is the straight line to 2.5.")

at(8)

q(11, "Moving Charges and Magnetism",
  p("Two charged particles, having same kinetic energy, are allowed to pass through a uniform magnetic field perpendicular to the direction of motion. If the ratio of radii of their circular paths is 6 : 5 and their respective masses ratio is 9 : 4. Then, the ratio of their charges will be :"),
  opts("8 : 5", "5 : 4", "5 : 3", "8 : 7"),
  ["B"],
  p(r"\(r = \frac{\sqrt{2mk}}{qB}\)",
    r"\(\frac{r_1}{r_2} = \sqrt{\frac{m_1}{m_2}} \times \frac{q_2}{q_1}\)",
    r"\(\frac{6}{5} = \frac{3}{2} \times \frac{q_2}{q_1}\)",
    r"\(\frac{q_1}{q_2} = \frac{3 \times 5}{12} = \frac{5}{4}\)"))

q(12, "Alternating Current",
  p("To increase the resonant frequency in series LCR circuit,"),
  opts("source frequency should be increased.",
       "another resistance should be added in series with the first resistance.",
       "another capacitor should be added in series with the first capacitor.",
       "the source frequency should be decreased."),
  ["C"],
  p(r"\(\omega_r = \frac{1}{\sqrt{LC}}\), to increase \(\omega_r\), the capacitance is to be decreased."))

at(9)

q(13, "Electromagnetic Induction",
  p(r"A small square loop of wire of side \(l\) is placed inside a large square loop of wire L (\(L \gg l\)). Both loops are coplanar and their centres coincide at point O as shown in figure. The mutual inductance of the system is :",
    img(13, 9, (140, 245, 440, 545), "a small square loop of side l inside a large square loop of side L, concentric at the point O")),
  opts(r"\(\frac{2\sqrt{2}\,\mu_0 L^2}{\pi l}\)", r"\(\frac{\mu_0 l^2}{2\sqrt{2}\,\pi L}\)",
       r"\(\frac{2\sqrt{2}\,\mu_0 l^2}{\pi L}\)", r"\(\frac{\mu_0 L^2}{2\sqrt{2}\,\pi l}\)"),
  ["C"],
  p(r"\(M = \frac{BA}{I} = \frac{2\sqrt{2}\mu_0 I}{\pi L} \times \frac{\ell^2}{I}\)",
    r"\(M = \frac{2\sqrt{2}\mu_0 \ell^2}{\pi L}\)"))

at(10)

q(14, "Alternating Current",
  p(r"The rms value of conduction current in a parallel plate capacitor is 6.9 \(\mu\)A. The capacity of this capacitor, if it is connected to 230 V ac supply with an angular frequency of 600 rad/s, will be :"),
  opts("5 pF", "50 pF", "100 pF", "200 pF"),
  ["B"],
  p(r"\(X_c = \frac{1}{c\omega}\)",
    r"\(X_c = \frac{V_{rms}}{I_m} = \frac{230}{6.9 \times 10^{-10}} = \frac{2.3}{6.9} \times 10^8 = \frac{1}{3} \times 10^8\)",
    r"\(\frac{1}{c\omega} = \frac{1}{3} \times 10^8\)",
    r"\(c = \frac{1}{\frac{1}{3} \times 10^8} = \frac{1}{\frac{1}{3} \times 10^8 \times 2\pi \times 600}\)",
    r"\(= \frac{1}{400\pi \times 10^8}\)",
    r"\(= \frac{1}{4\pi} \times 10^{-10} = \frac{100}{4\pi} \times 10^{-12} = \frac{25}{\pi}\) PF \(= 7.93\) PF"),
  status="NEEDS_REVIEW",
  note="The printed working uses 6.9 \u00d7 10\u207b\u00b9\u2070 A for the current (the question says 6.9 \u00b5A), inserts an extra factor 2\u03c0 and ends at 7.93 pF, which is not any option. The key (B) 50 pF is what the question's data give: C = I/(V\u03c9) = 6.9\u00d710\u207b\u2076/(230\u00d7600) = 50 pF.")

q(15, "Ray Optics and Optical Instruments",
  p("Which of the following statement is correct ?"),
  opts("In primary rainbow, observer sees red colour on the top and violet on the bottom",
       "In primary rainbow, observer sees violet colour on the top and red on the bottom",
       "In primary rainbow, light wave suffers total internal reflection twice before coming out of water drops.",
       "Primary rainbow is less bright than secondary rainbow."),
  ["A"],
  p("To see the rainbow the sun should be on his backside"))

at(11)

q(16, "Ray Optics and Optical Instruments",
  p(r"Time taken by light to travel in two different materials A and B of refractive indices \(\mu_A\) and \(\mu_B\) of same thickness is \(t_1\) and \(t_2\) respectively. If \(t_2 - t_1 = 5 \times 10^{-10}\) s and the ratio of \(\mu_A\) to \(\mu_B\) is 1 : 2. Then, the thickness of material, in meter is : (Given \(v_A\) and \(v_B\) are velocities of light in A and B materials respectively.)"),
  opts(r"\(5 \times 10^{-10}\ v_A\) m", r"\(5 \times 10^{-10}\) m", r"\(1.5 \times 10^{-10}\) m", r"\(5 \times 10^{-10}\ v_B\) m"),
  ["A"],
  p(r"\(\frac{x}{v_B} - \frac{x}{v_A} = 5 \times 10^{-10}\)",
    r"\(\frac{x\mu_B}{\mu_A v_A} - \frac{x}{v_A} = 5 \times 10^{-10}\)",
    r"\(x = 5 \times 10^{-10}\,v_A\)"))

q(17, "Dual Nature of Radiation and Matter",
  p(r"A metal exposed to light of wavelength 800 nm and emits photoelectrons with a certain kinetic energy. The maximum kinetic energy of photo-electron doubles when light of wavelength 500 nm is used. The workfunction of the metal is : (Take hc = 1230 eV-nm)."),
  opts("1.537 eV", "2.46 eV", "0.615 eV", "1.23 eV"),
  ["C"],
  p(r"\(KE_{max} = \frac{hc}{\lambda} - \psi\)",
    r"\(T = \frac{hc}{800\,\mathrm{nm}} - \psi\)",
    r"\(2T = \frac{hc}{500\,\mathrm{nm}} - \psi\)",
    r"Solving \(\psi = \frac{hc}{2000\,\mathrm{nm}} = \frac{1240}{2000} = 0.62\) eV"))

at(12)

q(18, "Atoms",
  p(r"The momentum of an electron revolving in n<sup>th</sup> orbit is given by :",
    "(Symbols have their usual meanings)"),
  opts(r"\(\frac{nh}{2\pi r}\)", r"\(\frac{nh}{2r}\)", r"\(\frac{nh}{2\pi}\)", r"\(\frac{2\pi r}{nh}\)"),
  ["A"],
  p(r"\(mvr = \frac{nh}{2\pi}\)",
    r"\(mv = \frac{nh}{2\pi r}\)"))

q(19, "Magnetism and Matter",
  p("The magnetic moment of an electron (e) revolving in an orbit around nucleus with an orbital angular momentum is given by :"),
  opts(r"\(\vec{\mu}_L = \frac{e\vec{L}}{2m}\)", r"\(\vec{\mu}_L = -\frac{e\vec{L}}{2m}\)",
       r"\(\vec{\mu}_l = -\frac{e\vec{L}}{m}\)", r"\(\vec{\mu}_l = \frac{2e\vec{L}}{m}\)"),
  ["B"],
  p(img(19, 13, (165, 140, 455, 320), "an electron e moving with velocity v on a circular orbit, drawn as equivalent to a circular current loop i, with the angular momentum L = mvr marked by a curved arrow"),
    r"\(L = mvr\)",
    r"\(\mu = i\pi r^2 = \frac{eV\pi r^2}{2\pi r}\)",
    r"\(\mu = \frac{eVr}{2}\)",
    r"\(\frac{\mu}{L} = \frac{evr}{2mvr}\)",
    r"\(\mu = \frac{eL}{2m}\)",
    r"\(\vec{\mu} = \frac{-e\vec{L}}{2m}\)"))

at(13)

TT = "<table><tr><th>A</th><th>B</th><th>Y</th></tr>"


def table(*rows):
    return TT + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{y}</td></tr>" for a, b, y in rows) + "</table>"


q(20, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the circuit, the logical value of A = 1 or B = 1 when potential at A or B is 5 V and the logical value of A = 0 or B = 0 when potential at A or B is 0 V.",
    img(20, 13, (205, 725, 545, 975), "inputs A and B each go through a diode (D1 and D2) to a common junction, which is the output Y and is joined through a resistor R and a 5 V battery to the ground at V = 0"),
    "The truth table of the given circuit will be :"),
  opts(table((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 1)),
       table((0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)),
       table((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0)),
       table((0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 0))),
  ["A"],
  p("It is AND gate"))

at(14)

q(21, "Motion in a Straight Line",
  p("A car is moving with speed of 150 km/h and after applying the break it will move 27 m before it stops. If the same car is moving with a speed of one third the reported speed then it will stop after travelling ________ m distance."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(S = \frac{u^2}{2a}\)",
    r"\(S' = \frac{u^2}{9 \times 2a} = \frac{S}{9} = 3\) m"))

at(15)

q(22, "Laws of Motion",
  p(r"Four forces are acting at a point P in equilibrium as shown in figure. The ratio of force \(F_1\) to \(F_2\) is 1 : \(x\) where \(x = \) ________.",
    img(22, 15, (155, 235, 435, 455), "four coplanar forces at a point P: 2 N up and to the left and 1 N up and to the right, each at 45 degrees to the vertical dashed line; F1 horizontal to the right; F2 vertically down; the angle between F1 and F2 is 90 degrees")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(1\cos 45^\circ + F_1 = 2\sin 45^\circ\)",
    r"\(F_1 = \frac{2}{\sqrt{2}} - \frac{1}{\sqrt{2}} = \frac{1}{\sqrt{2}}\)",
    r"\(1\sin 45^\circ + 2\cos 45^\circ = F_2\)",
    r"\(\frac{1}{\sqrt{2}} + \frac{2}{\sqrt{2}} = F_2 = 0\). \(F_2 = \frac{3}{\sqrt{2}}\)",
    r"\(\frac{F_1}{F_2} = \frac{1}{3}\)"))

q(23, "Mechanical Properties of Solids",
  p("A wire of length L and radius r is clamped rigidly at one end. When the other end of the wire is pulled by a force F, its length increases by 5 cm. Another wire of the same material of length 4L and radius 4r is pulled by a force 4F under same conditions. The increase in length of this wire is ________ cm."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(Y = \frac{F}{\pi R^2}\frac{x}{(\Delta x)}\)",
    r"\(\Delta x = \frac{Fx}{\pi R^2 y}\)",
    r"\(\Delta x \propto \frac{Fx}{R^2} \propto \frac{(4F)(4\ell)}{(4R)^2} \propto \frac{F\ell}{R^2}\)",
    "Remain same 5 cm."))

at(16)

q(24, "Thermal Properties of Matter",
  p("A unit scale is to be prepared whose length does not change with temperature and remains 20 cm, using a bimetallic strip made of brass and iron each of different length. The length of both components would change in such a way that difference between their lengths remains constant. If length of brass is 40 cm and length of iron will be ________ cm.",
    r"(\(\alpha_{iron} = 1.2 \times 10^{-5}\ \mathrm{K^{-1}}\) and \(\alpha_{brass} = 1.8 \times 10^{-5}\ \mathrm{K^{-1}}\))."),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(L_B\,\alpha_B = L_I\,\alpha_I\)",
    r"\(L_I = \frac{L_B\,\alpha_B}{\alpha_I} = 60\) cm"))

q(25, "Waves",
  p(r"An observer is riding on a bicycle and moving towards a hill at 18 kmh<sup>&minus;1</sup>. He hears a sound from a source at some distance behind him directly as well as after its reflection from the hill. If the original frequency of the sound as emitted by source is 640 Hz and velocity of the sound in air is 320 m/s, the beat frequency between the two sounds heard by observer will be ________ Hz."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(\left|\left(\frac{V - V_0}{V}\right)f_0 - \left(\frac{V + V_0}{V - V_s}\right)f_0\right| = 20\) Hz"))

q(26, "Electric Charges and Fields",
  p(r"The volume charge density of a sphere of radius 6 m is 2 \(\mu\)C cm<sup>&minus;3</sup>. The number of lines of force per unit surface area coming out from the surface of the sphere is ________ \(\times 10^{10}\ \mathrm{NC^{-1}}\).",
    r"[Given : Permittivity of vacuum \(\epsilon_0 = 8.85 \times 10^{-12}\ \mathrm{C^2\,N^{-1}\,m^{-2}}\)]"),
  [],
  {"value": 45, "tolerance": 0},
  p(r"\(\frac{\phi}{V} = \frac{\rho}{\epsilon_0}\)",
    r"\(= 2 \times 10^6 \times 4\pi \times 9 \times 10^9\)",
    r"\(= 72\pi \times 10^{15}\)"),
  note="The printed working is incomplete and does not reach 45. The key is right: flux per unit area = \u03c1R/(3\u03b50) = 2 \u00d7 6/(3 \u00d7 8.85\u00d710\u207b\u00b9\u00b2) \u2248 4.5 \u00d7 10\u00b9\u00b9 = 45 \u00d7 10\u00b9\u2070 N/C.")

at(17)

q(27, "Current Electricity",
  p(r"In the given figure, the value of \(V_o\) will be ________ V.",
    img(27, 17, (200, 165, 880, 490), "three branches in parallel, each a battery in series with a 1 kilo-ohm resistor (2 V, 4 V and 6 V), joined on the left to the ground and on the right to a common node, which is the output V0")),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(I = \dfrac{\frac{E_1}{r_1} + \frac{E_2}{r_2} + \frac{E_3}{r_3} + \dots + \frac{E_n}{r_n}}{\frac{1}{r_1} + \frac{1}{r_2} + \dots + \frac{1}{r_n}}\)",
    r"\(\varepsilon_{eq} = \dfrac{\frac{2}{1} + \frac{4}{1} + \frac{6}{1}}{\frac{1}{1} + \frac{1}{1} + \frac{1}{1}} = \frac{12}{3}\) V \(= 4\) V",
    r"\(V_0 = 1\) V",
    img(27, 17, (410, 860, 760, 905), "a chain from point O through cells of 5V0 and 4V0 in series to the point V0")),
  status="NEEDS_REVIEW",
  note="The working ends with \"V0 = 1 V\" and a sketch with cells 5V0 and 4V0, which contradict the key and its own result \u03b5eq = 4 V. The key is 4 (NTA and Resonance), which is the equivalent emf of the three branches.")

q(28, "Current Electricity",
  p(r"Eight copper wire of length \(l\) and diameter d are joined in parallel to form a single composite conductor of resistance R. If a single copper wire of length \(2l\) have the same resistance (R) then its diameter will be ________ d."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\frac{\rho\ell}{8\pi\frac{d^2}{4}} = \frac{\rho(2\ell)}{\pi\frac{d'^2}{4}}\)",
    r"\(d'^2 = 16d^2\) ; \(d' = 4d\)"))

at(18)

q(29, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The energy band gap of semiconducting material to produce violet (wavelength = 4000 &Aring;) LED is ________ eV. (Round off to the nearest integer)."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(E = \frac{12400}{4000} = 3.1\) eV",
    r"\(\simeq 3\) eV"))

q(30, "Electromagnetic Waves",
  p("The required height of a TV tower which can cover the population of 6.03 lakh is h. If the average population density is 100 per square km and the radius of earth is 6400 km, then the value of h will be ________ m."),
  [],
  {"value": 150, "tolerance": 0},
  p(r"\(\pi d^2 = \pi 2Rh\)",
    r"\(100 \times \pi\,2Rh = 6.03 \times 100000\)",
    r"\(h = \frac{6.03 \times 100000}{100 \times 3.14 \times 2 \times 6400} = 150\) m"))

paper.save()
