"""24 Feb 2021 Shift 1, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-24-s1-phy")
q, img, at = paper.q, paper.img, paper.at

NUMNOTE = "The paper numbers the numerical-value questions 1-10 again after the single-choice 1-20; this is its printed number {n}, entered here as Q{m} so that no two questions share a number."

at(2)

q(1, "Electric Charges and Fields",
  p(r"A cube of side 'a' has point charges +Q located at each of its vertices except at the origin where the charge is &minus;Q. The electric field at the centre of cube is :",
    img(1, 2, (316, 487, 716, 808), "a cube with its edges along the x, y and z axes, charge +Q at seven vertices and charge &minus;Q at the origin vertex, side a")),
  opts(r"\(\frac{2Q}{3\sqrt{3}\pi\varepsilon_0 a^2}(\hat{x}+\hat{y}+\hat{z})\)",
       r"\(\frac{-2Q}{3\sqrt{3}\pi\varepsilon_0 a^2}(\hat{x}+\hat{y}+\hat{z})\)",
       r"\(\frac{Q}{3\sqrt{3}\pi\varepsilon_0 a^2}(\hat{x}+\hat{y}+\hat{z})\)",
       r"\(\frac{-Q}{3\sqrt{3}\pi\varepsilon_0 a^2}(\hat{x}+\hat{y}+\hat{z})\)"),
  ["B"],
  p("Net electric field at center will be due to only two charges, one at origin and other diagonally opposite to it and its direction will be towards origin",
    r"\(\vec{E}_{net} = -2 \times \frac{kQ}{\left(\frac{a\sqrt{3}}{2}\right)^2} \times \left(\frac{\hat{x}+\hat{y}+\hat{z}}{\sqrt{3}}\right)\)",
    r"\(\vec{E}_{net} = \frac{-2Q}{3\sqrt{3}\pi\varepsilon_0 a^2}(\hat{x}+\hat{y}+\hat{z})\)"))

at(3)

q(2, "Atoms",
  p("In the given figure, the energy levels of hydrogen atom have been shown along with some transitions marked A, B, C, D and E. The transitions A, B and C respectively represent :",
    img(2, 3, (316, 280, 870, 662), "energy level diagram of hydrogen: continuum at 0 eV, n=5 at &minus;0.54 eV, n=4 at &minus;0.85 eV, n=3 at &minus;1.51 eV, n=2 at &minus;3.4 eV, n=1 at &minus;13.6 eV; arrow A from the continuum to n=1, B from n=5 to n=2, C from n=5 to n=3, D from n=4 to n=2, E from n=1 up to the continuum")),
  opts("The ionization potential of hydrogen, second member of Balmer series and third member of Paschen series",
       "The first member of the Lyman series, third member of Balmer series and second member of Paschan series.",
       "The series limit of Lyman series, second member of Balmer series and second member of Paschen series.",
       "The series limit of Lyman series, third member of Balmer series and second member of Paschen series."),
  ["D"],
  None)

q(3, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("If an emitter current is changed by 4mA, the collector current changes by 3.5 mA. The value of \\(\\beta\\) will be:"),
  opts("0.875", "7", "3.5", "0.5"),
  ["B"],
  p(r"\(\Delta i_e = \Delta i_c + \Delta i_b\)",
    r"\(4 = 3.5 + \Delta i_b\)",
    r"\(\Delta i_b = 0.5\) mA",
    r"\(\beta = \Delta i_c/\Delta i_b = 3.5/0.5 = 7\)"))

at(4)

q(4, "Mechanical Properties of Solids",
  p("If Y, K and \\(\\eta\\) are the values of Young's modulus, bulk modulus and modulus of rigidity of any material respectively. Choose the correct relation for these parameters."),
  opts(r"\(K = \frac{Y\eta}{9\eta - 3Y}\) N/m<sup>2</sup>",
       r"\(\eta = \frac{3YK}{9K + Y}\) N/m<sup>2</sup>",
       r"\(Y = \frac{9K\eta}{2\eta + 3K}\) N/m<sup>2</sup>",
       r"\(Y = \frac{9K\eta}{3K - \eta}\) N/m<sup>2</sup>"),
  ["A"],
  p(r"we know that \(Y = \frac{9K\eta}{\eta + 3K}\)",
    r"\(\eta Y + 3KY = 9K\eta\)",
    r"\(K = \frac{Y\eta}{9\eta - 3Y}\)"))

q(5, "Gravitation",
  p(r"Four identical particles of equal masses 1 kg made to move along the circumference of a circle of radius 1m under the action of their own mutual gravitational attraction. The speed of each particle will be :"),
  opts(r"\(\sqrt{\frac{G}{2}(1 + 2\sqrt{2})}\)",
       r"\(\sqrt{\frac{G}{2}(2\sqrt{2} - 1)}\)",
       r"\(\frac{\sqrt{(1 + 2\sqrt{2})G}}{2}\)",
       r"\(\sqrt{G(1 + 2\sqrt{2})}\)"),
  ["C"],
  p(img(5, 4, (165, 725, 480, 1005), "a circle of radius R with four equal masses m at the corners of an inscribed square, each moving along the circle with speed v tangent to it"),
    img(5, 4, (180, 1020, 320, 1118), "the forces on one particle m: F<sub>1</sub> from the diametrically opposite particle, and F<sub>2</sub> from each of the two neighbouring particles, at 45&deg; to the diameter"),
    r"\(F_{net} = F_1 + \sqrt{2}F_2 = \frac{mv^2}{R}\)",
    r"\(F_1 = \frac{Gmm}{4R^2}\)&nbsp;&nbsp;&nbsp;\(F_2 = \frac{Gmm}{2R^2}\)",
    r"\(\frac{mv^2}{R} = \frac{Gmm}{4R^2} + \frac{\sqrt{2}}{2}\frac{Gmm}{R^2}\) ;&nbsp;&nbsp;&nbsp;\(v = \sqrt{\frac{(2\sqrt{2}+1)}{4}\frac{Gm}{R}}\)",
    r"\(v = \frac{\sqrt{(2\sqrt{2}+1)G}}{2}\) (given m = 1kg, R = 1 m)"))

at(5)

q(6, "Electrostatic Potential and Capacitance",
  p("Two equal capacitors are first connected in series and then in parallel. The ratio of the equivalent capacities in the two cases will be :"),
  opts("4 : 1", "1 : 2", "1 : 4", "2 : 1"),
  ["C"],
  p(r"In series &ndash; \(C_1 = \frac{C}{2}\)",
    r"In parallel \(C_2 = C + C = 2C\)",
    r"\(\frac{C_1}{C_2} = \frac{1}{4}\)"))

q(7, "Thermodynamics",
  p("Match List I with List II",
    "<table><tr><th>List I</th><th>List II</th></tr>"
    "<tr><td>(a) Isothermal</td><td>(i) Pressure constant</td></tr>"
    "<tr><td>(b) Isochoric</td><td>(ii) Temperature constant</td></tr>"
    "<tr><td>(c) Adiabatic</td><td>(iii) Volume constant</td></tr>"
    "<tr><td>(d) Isobaric</td><td>(iv) Heat content is constant.</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts(r"(a) \(\rightarrow\) (i), (b) \(\rightarrow\) (iii), (c) \(\rightarrow\) (ii), (d) \(\rightarrow\) (iv)",
       r"(a) \(\rightarrow\) (ii), (b) \(\rightarrow\) (iii), (c) \(\rightarrow\) (iv), (d) \(\rightarrow\) (i)",
       r"(a) \(\rightarrow\) (ii), (b) \(\rightarrow\) (iv), (c) \(\rightarrow\) (iii), (d) \(\rightarrow\) (i)",
       r"(a) \(\rightarrow\) (iii), (b) \(\rightarrow\) (ii), (c) \(\rightarrow\) (i), (d) \(\rightarrow\) (iv)"),
  ["B"],
  p("(a) Isothermal &ndash; temperature constant",
    "(b) Isochoric &ndash; volume constant",
    "(c) Adiabatic &ndash; Heat change is constant",
    "(d) Isobaric &ndash; pressure constant"))

at(6)

q(8, "Motion in a Straight Line",
  p("If the velocity&ndash;time graph has the shape AMB, what would be the shape of the corresponding acceleration&ndash;time graph ?",
    img(8, 6, (316, 240, 766, 500), "a velocity&ndash;time graph: V falls in a straight line from A (a point on the V axis) down through the time axis to a minimum at M, then rises in a straight line to B at the same height as A; vertical lines mark the time axis crossings and M")),
  opts(img(8, 6, (205, 515, 500, 672), "acceleration&ndash;time graph: a constant negative value for the first half, then a constant positive value of equal size for the second half"),
       img(8, 6, (562, 515, 852, 675), "acceleration&ndash;time graph: a sine-like curve, negative first, then positive"),
       img(8, 6, (203, 700, 470, 832), "acceleration&ndash;time graph: a triangle, rising linearly to a peak and then falling linearly"),
       img(8, 6, (562, 692, 800, 832), "acceleration&ndash;time graph: a square wave alternating between a negative and a positive constant value")),
  ["A"],
  p(img(8, 6, (170, 965, 530, 1160), "acceleration&ndash;time graph: constant negative acceleration for the first half, then constant positive acceleration for the second half")))

at(7)

q(9, "Current Electricity",
  p(r"A cell E<sub>1</sub> of emf 6V and internal resistance \(2\Omega\) is connected with another cell E<sub>2</sub> of emf 4V and internal resistance \(8\Omega\) (as shown in the figure). The potential difference across points X and Y is :",
    img(9, 7, (445, 320, 746, 478), "a loop with cell E<sub>1</sub> (6 V, 2 ohm) and cell E<sub>2</sub> (4 V, 8 ohm) in series in the top wire, point X between them, P at the left end and Y at the right end of the top wire")),
  opts("10.0 V", "3.6 V", "2.0 V", "5.6 V"),
  ["D"],
  p("Current in circuit",
    r"\(I = \frac{2}{10} = 0.2\)",
    "Potential across 4V cell",
    r"\(V = \varepsilon + ir\)",
    r"\(V = 4 + 0.2 \times 8 = 5.6\) V"))

q(10, "Units and Measurement",
  p(r"The workdone by a gas molecule in an isolated system is given by, \(W = \alpha\beta^2 e^{-\frac{x^2}{\alpha kT}}\), where x is the displacement, k is the Boltzmann constant and T is the temperature. \(\alpha\) and \(\beta\) are constants. Then the dimensions of \(\beta\) will be :"),
  opts(r"\([MLT^{-2}]\)", r"\([M^0LT^0]\)", r"\([ML^2T^{-2}]\)", r"\([M^2LT^2]\)"),
  ["A"],
  p(r"Dimension \(\alpha = \left[\frac{L^2}{ML^2T^{-2}}\right] = [M^{-1}T^2]\)",
    r"Dimension \(\beta = \frac{M^{\frac{1}{2}}LT^{-1}}{M^{-\frac{1}{2}}T^{1}} = MLT^{-2}\)"))

at(8)

q(11, "Wave Optics",
  p("In a Young's double slit experiment, the width of the one of the slit is three times the other slit. The amplitude of the light coming from a slit is proportional to the slit&ndash;width. Find the ratio of the maximum to the minimum intensity in the interference pattern."),
  opts("2 : 1", "3 : 1", "1 : 4", "4 : 1"),
  ["D"],
  p(r"\(\frac{I_{max}}{I_{min}} = \frac{(\sqrt{I_1} + \sqrt{I_2})^2}{(\sqrt{I_1} - \sqrt{I_2})^2}\)&nbsp;&nbsp;&nbsp;\([I \propto A^2]\)",
    r"\(\left(\frac{\sqrt{9I_0} + \sqrt{I_0}}{\sqrt{9I_0} - \sqrt{I_0}}\right)^2 = 4 : 1\)"))

q(12, "Ray Optics and Optical Instruments",
  p("The focal length f is related to the radius of curvature r of the spherical convex mirror by :"),
  opts(r"\(f = -r\)", r"\(f = +\frac{1}{2}r\)", r"\(f = -\frac{1}{2}r\)", r"\(f = r\)"),
  ["B"],
  p(r"\(f = r/2\)"))

q(13, "Dual Nature of Radiation and Matter",
  p("<b>Given below are two statements :</b>",
    "<b>Statement I :</b> Two photons having equal linear momenta have equal wavelengths.",
    "<b>Statement II :</b> If the wavelength of photon is decreased, then the momentum and energy of a photon will also decrease.",
    "In the light of the above statements, choose the correct answer from the option given below."),
  opts("Statement I is false but statement II is true",
       "Both Statement I and Statement II are false",
       "Both Statement I and Statement II are true",
       "Statement I is true but statement II is false"),
  ["D"],
  p(r"\(p = mc = h/\lambda\)",
    r"&amp; \(E = mc^2 = hc/\lambda\)"))

at(9)

q(14, "System of Particles and Rotational Motion",
  p("Moment of inertia (M.I.) of four bodies, having same mass and radius, are reported as :",
    "I<sub>1</sub> = M.I. of thin circular ring about its diameter,",
    "I<sub>2</sub> = M.I. of circular disc about an axis perpendicular to disc and going through the centre,",
    "I<sub>3</sub> = M.I. of solid cylinder about its axis and",
    "I<sub>4</sub> = M.I. of solid sphere about its diameter"),
  opts(r"\(I_1 + I_3 \lt I_2 + I_4\)",
       r"\(I_1 = I_2 = I_3 \lt I_4\)",
       r"\(I_1 = I_2 = I_3 \gt I_4\)",
       r"\(I_1 + I_2 = I_3 + \frac{5}{2}I_4\)"),
  ["C"],
  p(img(14, 9, (180, 640, 780, 1100), "four bodies each with its axis marked: a ring about a diameter (I<sub>1</sub>), a disc about the axis perpendicular to it through the centre (I<sub>2</sub>), a solid cylinder about its own axis (I<sub>3</sub>) and a solid sphere about a diameter (I<sub>4</sub>)"),
    r"\(I_1 = \frac{Mr^2}{2}\) ;&nbsp;&nbsp;\(I_2 = \frac{Mr^2}{2}\) ;&nbsp;&nbsp;\(I_3 = \frac{Mr^2}{2}\) ;&nbsp;&nbsp;\(I_4 = \frac{2}{5}Mr^2\)"))

at(10)

q(15, "Current Electricity",
  p("A current through a wire depends on time as :",
    r"\(i = \alpha_0 t + \beta t^2\)",
    r"where \(\alpha_0 = 20\) A/s and \(\beta = 8\) As<sup>&minus;2</sup>. Find the charge crossed through a section of the wire in 15 s."),
  opts("11250 C", "2250 C", "2100 C", "260 C"),
  ["A"],
  p(r"\(q = \int_0^{15} i\,dt\)",
    r"\(q = \frac{\alpha_0 t^2}{2} + \frac{\beta t^3}{3}\)&nbsp;&nbsp;(t = 15)",
    r"\(q = \frac{\alpha_0 (15)^2}{2} + \frac{\beta (15)^3}{3}\)",
    r"Putting \(\alpha_0 = 20\) &amp; \(\beta = 8\)",
    r"\(q = 11250\)"))

q(16, "Oscillations",
  p("In the given figure, a mass M is attached to a horizontal spring which is fixed on one side to a rigid support. The spring constant of the spring is k. The mass oscillates on a frictionless surface with time period T and amplitude A. When the mass is in equilibrium position, as shown in the figure, another mass m is gently fixed upon it. The new amplitude of oscillation will be :",
    img(16, 10, (400, 1100, 665, 1315), "a block of mass M on a frictionless floor joined to a horizontal spring of constant k whose other end is fixed to a wall; a second mass m sits on top of M")),
  opts(r"\(A\sqrt{\frac{M}{M - m}}\)", r"\(A\sqrt{\frac{M + m}{M}}\)", r"\(A\sqrt{\frac{M}{M + m}}\)", r"\(A\sqrt{\frac{M - m}{M}}\)"),
  ["C"],
  p("Let the initial velocity of M before change was V at mean position",
    r"Let velocity of the system (m + M) after change is V '",
    r"\(MV = (M + m)\,V'\)",
    r"\(V' = \frac{M}{(m + M)}V\)",
    r"\(\frac{1}{2}KA'^2 = \frac{1}{2}(m + M)V'^2 = \frac{M^2}{2(M + m)}V^2\)",
    r"\(\because\ \frac{1}{2}KA^2 = \frac{1}{2}MV^2\) ;&nbsp;&nbsp;&nbsp;\(A'^2 = \frac{M}{M + m}A^2\) ;&nbsp;&nbsp;&nbsp;\(A' = A\sqrt{\frac{M}{M + m}}\)",
    "<b>Alternate :</b>",
    "Let the initial velocity of M before change was V at mean position",
    r"Let velocity of the system (m + M) after change is V '",
    r"\(MV = (M + m)\,V'\)",
    r"\(V' = \frac{M}{(m + M)}V\)",
    r"\(V = A\omega\)",
    r"\(V' = A'\omega' = A\sqrt{\frac{K}{M}} \times \frac{M}{m + M}\) ;&nbsp;&nbsp;&nbsp;\(A'\sqrt{\frac{K}{M + m}} = A\frac{\sqrt{KM}}{M + m}\) ;&nbsp;&nbsp;&nbsp;\(A' = A\sqrt{\frac{M}{M + m}}\)"))

at(11)

q(17, "Gravitation",
  p("Two stars of masses m and 2m at a distance d rotate about their common centre of mass in free space. The period of revolution is :"),
  opts(r"\(\frac{1}{2\pi}\sqrt{\frac{d^3}{3Gm}}\)", r"\(2\pi\sqrt{\frac{d^3}{3Gm}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{3Gm}{d^3}}\)", r"\(2\pi\sqrt{\frac{3Gm}{d^3}}\)"),
  ["B"],
  p(img(17, 11, (170, 975, 500, 1160), "two stars, 2m on the left and m on the right, a distance d apart; the centre of mass lies d/3 from the star 2m and 2d/3 from the star m; the star 2m moves with velocity v<sub>1</sub> downward and the star m with v<sub>2</sub> upward"),
    "For mass 'm'",
    r"\(F = \frac{G \times 2m^2}{d^2} = \frac{m 2d}{3}\omega^2\)",
    r"\(\omega = \sqrt{\frac{3Gm}{d^3}}\)",
    r"\(T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{d^3}{3Gm}}\)"))

at(12)

q(18, "Gravitation",
  p("Consider two satellites S<sub>1</sub> and S<sub>2</sub> with periods of revolution 1 hr. and 8 hr. respectively revolving around a planet in circular orbits. The ratio of angular velocity of satellite S<sub>1</sub> to the angular velocity of satellite S<sub>2</sub> is :"),
  opts("8 : 1", "2 : 1", "1 : 8", "1 : 4"),
  ["B"],
  p(r"\(\omega_1 = \frac{2\pi}{T_1} = 2\pi\)",
    r"\(\omega_2 = \frac{2\pi}{T_2} = \frac{2\pi}{8} \Rightarrow \frac{\omega_1}{\omega_2} = 8\)"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: option 1)",
  note="Resonance prints answer (1) and its working gives 8 : 1, but adds that the JEE (NTA) answer is (2), 2 : 1. NTA's answer is used here; the working supports option (1).")

q(19, "Thermal Properties of Matter",
  p(r"Each side of a box made of metal sheet in cubic shape is 'a' at room temperature 'T', the coefficient of linear expansion of the metal sheet is '\(\alpha\)'. The metal sheet is heated uniformly, by a small temperature \(\Delta T\), so that its new temperature is \(T + \Delta T\). Calculate the increase in the volume of the metal box."),
  opts(r"\(4a^3\alpha\Delta T\)", r"\(\frac{4}{3}\pi a^3\alpha\Delta T\)", r"\(4\pi a^3\alpha\Delta T\)", r"\(3a^3\alpha\Delta T\)"),
  ["D"],
  p(img(19, 12, (170, 965, 430, 1230), "a cube with each edge of length a"),
    r"Coefficient of Volume expansion \(= 3\alpha\)",
    r"\(\Delta V = v_o(3\alpha)\Delta t = (a^3)(3\alpha)\Delta T\)"))

at(13)

q(20, "Thermodynamics",
  p("n mole of a perfect gas undergoes a cyclic process ABCA (see figure) consisting of the following processes.",
    r"A \(\rightarrow\) B : isothermal expansion at temperature T so that the volume is doubled from V<sub>1</sub> to V<sub>2</sub> = 2V<sub>1</sub> and pressure changes from P<sub>1</sub> to P<sub>2</sub>",
    r"B \(\rightarrow\) C : Isobaric compression at pressure P<sub>2</sub> to initial volume V<sub>1</sub>",
    r"C \(\rightarrow\) A : Isochoric change leading to change of pressure from P<sub>2</sub> to P<sub>1</sub>",
    "Total work done in the complete cycle ABCA is :",
    img(20, 13, (450, 580, 742, 787), "P&ndash;V diagram: A at (V<sub>1</sub>, P<sub>1</sub>), B at (V<sub>2</sub> = 2V<sub>1</sub>, P<sub>2</sub>) joined by a falling curve; B to C is a horizontal line at P<sub>2</sub> back to V<sub>1</sub>; C to A is a vertical line at V<sub>1</sub>")),
  opts(r"\(nRT\ln 2\)", "0", r"\(nRT\left(\ln 2 - \frac{1}{2}\right)\)", r"\(nRT\left(\ln 2 + \frac{1}{2}\right)\)"),
  ["C"],
  p(img(20, 13, (170, 940, 540, 1195), "P&ndash;V diagram with arrows: A to B along the curve, B to C along the horizontal line at P<sub>2</sub>, C to A along the vertical line at V<sub>1</sub>"),
    r"\(W_{ABCA} = W_{AB} + W_{BC} + W_{CA}\)",
    r"\(W_{AB} = nRT\ln\frac{2V_1}{V_1} = nRT\ln 2\)",
    r"\(W_{BC} = P_2(V_1 - 2V_1) = -P_2V_1 = -P_2\frac{V_2}{2} = -\frac{nRT}{2}\)",
    r"\(W_{CA} = 0\)",
    r"\(W_{ABCA} = nRT\ln 2 - \frac{nRT}{2} = nRT\left[\ln 2 - \frac{1}{2}\right]\)"))

at(14)

q(21, "Wave Optics",
  p(r"An unpolarised light beam is incident on the polarizer of a polarization experiment and the intensity of light beam emerging from the analyzer is measured as 100 Lumens. Now, if the analyzer is rotated around the horizontal axis (direction of light) by 30&deg; in clockwise direction, the intensity of emerging light will be ......Lumens."),
  [], {"value": 75, "tolerance": 0},
  p(r"\(I \propto A^2\cos^2\theta\)",
    r"\(\frac{I}{100} = \frac{A^2(\cos 30^\circ)^2}{A^2}\)",
    r"\(I = 75\)"),
  note=NUMNOTE.format(n=1, m=21))

q(22, "Mechanical Properties of Fluids",
  p("A hydraulic press can lift 100 kg when a mass 'm' is placed on the smaller piston. It can lift ....... kg when the diameter of the larger piston is increased by 4 times and that of the smaller piston is decreased by 4 times keeping the same mass 'm' on the smaller piston."),
  [], {"value": 25600, "tolerance": 0},
  p(r"\(\frac{mg}{a_1} = \frac{100g}{A_1}\)",
    r"\(A_1 m = 100 a_1\)",
    r"\(\frac{A_1}{a_1} = \frac{100}{m}\)",
    r"\(A_2 = 16A_1\) &amp; \(a_2 = \frac{a_1}{16}\)",
    r"\(\frac{mg}{a_2} = \frac{m'g}{A_2}\)",
    r"\(m' = \frac{A_2 m}{a_2} = \frac{16A_1 m}{\frac{a_1}{16}} = 256\frac{mA_1}{a_1} = \frac{256 \times 100\,m}{m}\)",
    r"\(m' = 25600\) kg"),
  note=NUMNOTE.format(n=2, m=22))

at(15)

q(23, "Alternating Current",
  p(r"A common transistor radio set requires 12 V (D.C.) for its operation. The D.C. source is constructed by using a transformer and a rectifier circuit, which are operated at 220V (A.C.) on standard domestic A.C. supply. The number of turns of secondary coil are 24, then the number of turns of primary are:"),
  [], {"value": 440, "tolerance": 0},
  p(r"\(\frac{N_S}{N_P} = \frac{V_S}{V_P}\)",
    r"\(\Rightarrow \frac{24}{N_P} = \frac{12}{220} \Rightarrow N_P = \frac{24 \times 220}{12} = 440\)"),
  note=NUMNOTE.format(n=3, m=23))

q(24, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In connection with the circuit drawn below, the value of current flowing through 2 k\(\Omega\) resistor is.......... \(\times 10^{-4}\) A",
    img(24, 15, (400, 1170, 685, 1322), "a circuit: a 10 V battery at the bottom, a 1 kilo-ohm resistor along the top, a 2 kilo-ohm resistor on the left side, and a 5 V Zener diode in the middle branch in parallel with the 2 kilo-ohm resistor")),
  [], {"value": 25, "tolerance": 0},
  p(r"Voltage across load 2k\(\Omega\) is V = 5V",
    r"So, current in load (2k\(\Omega\))",
    r"\(i = \frac{V}{R} = \frac{5}{2 \times 1000} = 25 \times 10^{-4}\) A"),
  note=NUMNOTE.format(n=4, m=24))

at(16)

q(25, "Work, Energy and Power",
  p(r"A ball with a speed of 9 m/s collides with another identical ball at rest. After the collision, the direction of each ball makes an angle of 30&deg; with the original direction. The ratio of velocities of the balls after collision is x : y, where x is .........."),
  [], {"value": 1, "tolerance": 0},
  p(img(25, 16, (165, 585, 575, 820), "a ball of mass m moving at 9 m/s towards an identical ball at rest; after the collision the two balls move off at 30&deg; above and 30&deg; below the original direction with speeds x and y"),
    "By momentum conservation along perpendicular direction",
    r"\(x\sin 30^\circ = y\sin 30^\circ\)",
    r"so, \(x/y = 1\)"),
  note=NUMNOTE.format(n=5, m=25))

q(26, "Electromagnetic Waves",
  p(r"An electromagnetic wave of frequency 5 GHz, is travelling in a medium whose relative electric permittivity and relative magnetic permeability both are 2. Its velocity in this medium is ..... \(\times 10^7\) m/s."),
  [], {"value": 15, "tolerance": 0},
  p(r"\(\mu_r = \epsilon_r = 2\),",
    r"\(n = \sqrt{\epsilon_r \mu_r} = 2\)",
    r"\(v = \frac{c}{n} = \frac{c}{2} = \frac{3 \times 10^8}{2} = 15 \times 10^7\)"),
  note=NUMNOTE.format(n=6, m=26))

at(17)

q(27, "Laws of Motion",
  p(r"The coefficients of static friction between a wooden block of mass 0.5 kg and a vertical rough wall is 0.2. The magnitude of horizontal force that should be applied on the block to keep it adhere to the wall will be ......N. [g = 10 ms<sup>&minus;2</sup>]"),
  [], {"value": 25, "tolerance": 0},
  p(img(27, 17, (160, 380, 395, 560), "a 0.5 kg block pressed against a vertical rough wall (coefficient of friction 0.2) by a horizontal force F pointing towards the wall"),
    r"\(\mu F = mg\)",
    r"\(F = \frac{mg}{\mu} = \frac{0.5 \times 10}{0.2} = 25\) N"),
  note=NUMNOTE.format(n=7, m=27))

q(28, "Electromagnetic Waves",
  p(r"An audio signal \(v_m = 20\sin 2\pi(1500t)\) amplitude modulates a carrier \(v_c = 80\sin 2\pi(100{,}000t)\). The value of percent modulation is .................."),
  [], {"value": 25, "tolerance": 0},
  p(r"\(A_m = 20\)&nbsp;&nbsp;&nbsp;&nbsp;\(A_c = 80\)",
    r"\(\mu = \frac{A_m}{A_c} = \frac{20}{80} = 0.25\)",
    "Percentage modulation = 25%"),
  note=NUMNOTE.format(n=8, m=28))

q(29, "Laws of Motion",
  p(r"An inclined plane is bent in such a way that the vertical cross&ndash;section is given by \(y = \frac{x^2}{4}\) where y is in vertical and x in horizontal direction. If the upper surface of this curved plane is rough with coefficient of friction \(\mu = 0.5\), the maximum height in cm at which a stationary block will not slip downward is ........... cm."),
  [], {"value": 25, "tolerance": 0},
  p(img(29, 18, (165, 155, 420, 360), "the curve y = x<sup>2</sup>/4 starting at the origin (0, 0) with a block resting on it at horizontal distance x where the tangent makes angle &theta; with the horizontal"),
    r"\(\frac{dy}{dx} = \frac{x}{2} = \tan\theta = \mu\)",
    r"\(x = 2\mu\)",
    r"\(y = \frac{x^2}{4}\)",
    r"\(y = \frac{4\mu^2}{4} = \frac{1}{4}\) m = 25 cm"),
  note=NUMNOTE.format(n=9, m=29))

at(18)

q(30, "Alternating Current",
  p(r"A resonance circuit having inductance and resistance \(2 \times 10^{-4}\) H and 6.28 \(\Omega\) respectively oscillates at 10 MHz frequency. The value of quality factor of this resonator is \((\pi = 3.14)\) :"),
  [], {"value": 200, "tolerance": 0},
  p(r"\(q = \frac{\omega L}{R} = \frac{20\pi \times 2 \times 10^{-4} \times 10^6}{6.28} = 2000\)"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 2000)",
  note=NUMNOTE.format(n=10, m=30) + " Resonance prints answer 2000 and its working gives 2000, but adds that the JEE (NTA) answer is 200. NTA's answer is used here.")

paper.save()
