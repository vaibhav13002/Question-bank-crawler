"""23 Jan 2026 Shift 1, Physics (Q26-Q50), from Career Point's whole-paper PDF (Physics on pages 15-25)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2026-01-23-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(15)

q(26, "Ray Optics and Optical Instruments",
  p(r"A thin prism with angle \(5^\circ\) of refractive index 1.72 is combined with another prism of refractive index 1.9 to produce dispersion without deviation. The angle of second prism is ____ ."),
  opts(r"\(4.5^\circ\)", r"\(6^\circ\)", r"\(4^\circ\)", r"\(5^\circ\)"),
  ["C"],
  p(r"\(\delta_{net} = 0\)",
    r"\(\delta_1 + \delta_2 = 0\)",
    r"\((\mu_1 - 1)A_1 + (\mu_2 - 1)A_2 = 0\)",
    r"\(A_2 = \frac{(\mu_1 - 1)A_1}{(\mu_2 - 1)}\)",
    r"\(A_2 = \frac{(1.72 - 1)}{(1.9 - 1)} \times 5^\circ = 4^\circ\)"))

q(27, "Work, Energy and Power",
  p("A small both A of mass m is attached to a massless rigid rod of length 1 m pivoted at point P and kept at an angle of ° with vertical as shown in figure. At distance of 1 m below point P, an identical bob B is kept at rest on a smooth horizontal surface that extends to a circular track of radius R as shown in figure. If bob B just manages to complete the circular path of radius R upto a point Q after being hit elastically by bob A, then radius R is ____ m.".replace("°", r"\(60^\circ\)"),
    img(27, 15, (505, 950, 715, 1095), "bob A on a 1 m rod at 60° to the vertical through P; bob B at rest 1 m below P on a smooth floor leading to a circular track of radius R up to point Q")),
  opts(r"\(\frac{3}{5}\)", r"\(\frac{1}{5}\)", r"\(\frac{2 + \sqrt{3}}{5}\)", r"\(\frac{2 - \sqrt{3}}{5}\)"),
  ["B"],
  p(img(27, 15, (190, 1230, 505, 1395), "bob A on the rod at 60° from the vertical through P, bob B on the floor, circular track of radius R up to Q"),
    r"\(V_A\) at lowest point",
    r"\(V_A = \sqrt{2g\ell(1 - \cos\theta)}\)",
    r"\(V_A = \sqrt{2 \times 10 \times 1\left(1 - \frac{1}{2}\right)} = \sqrt{10}\)",
    "After collision velocity of B becomes,",
    r"\(V_A = \sqrt{10} = V_B\) (Same mass)",
    "Now to complete circular motion",
    r"\(V_B = \sqrt{5gR}\)",
    r"\(R = \frac{1}{5}\)"),
  note="'A small both A' is the source's typo for 'a small bob A'.")

at(16)

q(28, "Electromagnetic Waves",
  p("Match List-I with List-II.",
    "<table><tr><th colspan=\"2\">List-I (Relation)</th><th colspan=\"2\">List-II (Law)</th></tr>"
    r"<tr><td>A.</td><td>\(\oint \vec{E} \cdot \vec{d\ell} = -\frac{d}{dt}\oint \vec{B} \cdot \vec{da}\)</td><td>I.</td><td>Ampere's circuital law.</td></tr>"
    r"<tr><td>B.</td><td>\(\oint \vec{B} \cdot \vec{d\ell} = \mu_0\left(1 + \epsilon_0\frac{d\phi_E}{dt}\right)\)</td><td>II.</td><td>Faraday's laws of electromagnetic induction.</td></tr>"
    r"<tr><td>C.</td><td>\(\oint \vec{E} \cdot \vec{da} = \frac{1}{\epsilon_0}\int \rho\,dv\)</td><td>III.</td><td>Ampere-Maxwell law</td></tr>"
    r"<tr><td>D.</td><td>\(\oint \vec{B} \cdot \vec{d\ell} = \mu_0 I\)</td><td>IV.</td><td>Gauss's law of electrostatics</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-II, B-III, C-I, D-IV", "A-II, B-III, C-IV, D-I", "A-I, B-IV, C-III, D-II", "A-IV, B-I, C-II, D-III"),
  ["B"],
  p("Theoretical", "A-II, B-III, C-IV, D-I"),
  note="Relation B is printed as μ0(1 + ε0 dφE/dt); the Ampere-Maxwell law has μ0(I + ε0 dφE/dt). The match is unaffected.")

q(29, "Units and Measurement",
  p(r"Four persons measure the length of a rod as 20.00 cm, 19.75 cm, 17.01 cm and 18.25 cm. The relative error in the measurement of average length of the rod is :"),
  opts("0.24", "0.18", "0.06", "0.08"),
  ["C"],
  p(r"\(\ell_{mean} = \frac{\ell_1 + \ell_2 + \ell_3 + \ell_4}{4}\)",
    r"\(\ell_{mean} = \frac{20.00 + 19.75 + 17.01 + 18.25}{4}\)",
    r"\(= 18.75\)",
    r"\(\Delta\ell_{mean} = \frac{|\Delta\ell_1| + |\Delta\ell_2| + |\Delta\ell_3| + |\Delta\ell_4|}{4}\)",
    r"\(= \frac{1.25 + 1 + 1.74 + 0.5}{4} = 1.12\)",
    "So, relative error",
    r"\(= \frac{\Delta\ell_{mean}}{\ell_{mean}} = \frac{1.12}{18.75} = 0.06\)"))

at(17)

q(30, "Dual Nature of Radiation and Matter",
  p(r"The de Broglie wavelength of an oxygen molecule at \(27^\circ\text{C}\) is \(x \times 10^{-12}\) m. The value of x is (take Planck's constant = \(6.63 \times 10^{-34}\) J. s, Boltzmann constant \(= 1.38 \times 10^{-23}\) J/K, mass of oxygen. Molecule \(= 5.31 \times 10^{-26}\) kg )."),
  opts("26", "24", "30", "20"),
  ["A"],
  p(r"\(\lambda = \frac{h}{\sqrt{2mK}} = \frac{h}{\sqrt{2m\left(\frac{3}{2}kT\right)}}\)",
    r"\(\lambda = \frac{h}{\sqrt{3mkT}}\)",
    r"\(= \frac{6.63 \times 10^{-34}}{\sqrt{3 \times 5.31 \times 10^{-26} \times 1.38 \times 10^{-23} \times 300}}\)",
    r"\(= 2.58 \times 10^{-11} = 25.8 \times 10^{-12}\)",
    "So, x = 26"))

q(31, "Oscillations",
  p("A simple pendulum of string length 30 cm performs 20 oscillations in 10s. The length of the string required for the pendulum to perform 40 oscillations in the same time duration is ____ cm. [Assume that the mass of the pendulum remains same.]"),
  opts("120", "0.75", "7.5", "15"),
  ["C"],
  p("Time period becomes half",
    r"and \(T \propto \sqrt{\ell}\)",
    r"So, length \(\ell\) beocmes \(\frac{\ell}{4}\)",
    r"So, \(\frac{\ell}{4} = \frac{30}{4} = 7.5\)"))

q(32, "Work, Energy and Power",
  p(r"Two blocks with masses 100 g and 200 g are attached to the ends of springs A and B as shown in figure. The energy stored in A is E. The energy stored in B, when spring constants \(k_A, k_B\) of A and B, respectively satisfy the relation \(4k_A = 3k_B\), is :",
    img(32, 17, (510, 1000, 710, 1200), "spring A holding 100 g and spring B holding 200 g, both hanging from the ceiling")),
  opts("4E", "2E", "3E", r"\(\frac{4}{3}E\)"),
  ["C"],
  p(r"For equilibrium \(kx = mg\)",
    r"\(U = \frac{1}{2}kx^2 = \frac{1}{2}\frac{m^2g^2}{k}\)",
    r"\(U \propto \frac{m^2}{k}\)",
    r"\(\frac{U_A}{U_B} = \left(\frac{m_A}{m_B}\right)^2\frac{k_B}{k_A} = \left(\frac{1}{2}\right)^2\left(\frac{4}{3}\right) = \frac{1}{3}\)",
    r"\(\frac{E}{U_B} = \frac{1}{3} \Rightarrow U_B = 3E\)"))

at(18)

q(33, "System of Particles and Rotational Motion",
  p(r"The moment of inertia of a square loop made of four uniform solid cylinders, each having radius R and length L(R &lt; L) about an axis passing through the mid points of opposite sides, is (Take the mass of the entire loop as M ) :"),
  opts(r"\(\frac{3}{8}MR^2 + \frac{7}{12}ML^2\)", r"\(\frac{3}{4}MR^2 + \frac{1}{6}ML^2\)",
       r"\(\frac{3}{4}MR^2 + \frac{7}{12}ML^2\)", r"\(\frac{3}{8}MR^2 + \frac{1}{6}ML^2\)"),
  ["D"],
  p(img(33, 18, (185, 525, 355, 700), "square loop with the axis through the midpoints of the top and bottom sides; I1 for those sides, I2 for the side cylinders"),
    r"\(I_{net} = 2(I_1 + I_2)\)",
    r"\(= 2\left(\frac{M'R^2}{4} + \frac{M'\ell^2}{12}\right) + 2\left(\frac{M'R^2}{2} + M'\left(\frac{\ell}{2}\right)^2\right)\)",
    r"\(= \frac{M'R^2}{2} + \frac{M'R^2}{6} + M'R^2 + \frac{M'\ell^2}{2}\)",
    r"\(= \frac{3M'R^2}{2} + \frac{2M'\ell^2}{3}\)",
    r"Given masses \(M' = \frac{M}{4}\)",
    r"So, \(I = \frac{3(M/4)R^2}{2} + 2\frac{(M/4)\ell^2}{3}\)",
    r"\(I = \frac{3}{8}MR^2 + \frac{M\ell^2}{6}\)"),
  note=r"Solution typo: the second term of the third line should be M'ℓ²/6, not M'R²/6; the result is unaffected.")

q(34, "Current Electricity",
  p(r"A wire of uniform resistance \(\lambda\,\Omega/\text{m}\) is bent into a circle of radius r and another piece of wire with length 2r is connected between points A and B (AOB) as shown in figure. The equivalent resistance between points A and B is ____ \(\Omega\).",
    img(34, 18, (555, 1232, 665, 1342), "circle of radius r with centre O; a wire runs from A on the circle to O and up to B on the circle")),
  opts(r"\(\frac{3\pi\lambda r}{8}\)", r"\((\pi + 1)2r\lambda\)", r"\(\frac{6\pi\lambda r}{3\pi + 16}\)", r"\(2\pi\lambda r\)"),
  ["C"],
  p(img(34, 19, (185, 148, 312, 277), "circle with A and B a quarter circle apart, joined through the centre C"),
    r"\(\frac{1}{R_{AB}} = \frac{2}{\lambda\pi r} + \frac{1}{\lambda \cdot 2r} + \frac{2}{\lambda \cdot 3\pi r}\)",
    r"\(= \frac{1}{\lambda r}\left[\frac{2}{\pi} + \frac{1}{2} + \frac{2}{3\pi}\right]\)",
    r"\(= \frac{1}{\lambda r}\left(\frac{12 + 3\pi + 4}{6\pi}\right) = \frac{1}{\lambda r} \cdot \left(\frac{16 + 3\pi}{6\pi}\right)\)",
    r"\(R_{AB} = \lambda r\left(\frac{6\pi}{16 + 3\pi}\right)\)"))

at(19)

q(35, "Mechanical Properties of Solids",
  p("The strain-stress plot for materials A, B, C and D is shown in the figure. Which material has the largest Young's modulus ?",
    img(35, 19, (520, 585, 700, 725), "strain against stress: straight lines from the origin, steepest A, then B, D, and least steep C")),
  opts("C", "D", "A", "B"),
  ["A"],
  p(r"\(\frac{\text{Strain}}{\text{Stress}} = \frac{1}{Y} = \text{Slope}\)"))

q(36, "Ray Optics and Optical Instruments",
  p(r"Consider light travelling from a medium A to medium B separated by a plane interface. If the light undergoes total internal reflection during its travel from medium A to B and the speed of light in media A and B are \(2.4 \times 10^8\) m/s and \(2.7 \times 10^8\) m/s respectively, then the value of critical angle is :"),
  opts(r"\(\cot^{-1}\left(\frac{3}{\sqrt{13}}\right)\)", r"\(\sin^{-1}\left(\frac{9}{8}\right)\)",
       r"\(\tan^{-1}\left(\frac{8}{\sqrt{17}}\right)\)", r"\(\cos^{-1}\left(\frac{8}{9}\right)\)"),
  ["C"],
  p(img(36, 19, (220, 1035, 345, 1140), "ray in medium A meeting the interface at the critical angle c and grazing along it into B"),
    r"\(\mu_A\sin c = \mu_B\sin 90\)",
    r"\(\Rightarrow \sin c = \frac{\mu_B}{\mu_A} = \frac{v_A}{v_B}\)",
    r"\(\therefore \sin c = \frac{2.4 \times 10^8}{2.7 \times 10^8} = \frac{8}{9}\)",
    r"\(\Rightarrow \tan c = \frac{8}{\sqrt{81 - 64}} = \frac{8}{\sqrt{17}}\)",
    r"\(c = \tan^{-1}\left(\frac{8}{\sqrt{17}}\right)\)"))

at(20)

q(37, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The following diagram shows a Zener diode as a voltage regulator. The Zener diode is rated at \(V_Z = 5\) V and the desired current in load is 5 mA. The unregulated voltage source can supply upto 25 V. Considering the Zener diode can withstand four times of the load current, the value of resistor \(R_S\) (shown in circuit) should be ____ \(\Omega\).",
    img(37, 20, (405, 235, 815, 372), "unregulated input Vin through series resistor RS to a Zener diode in parallel with load RL across the regulated output V0")),
  opts("4000", "10", "100", "1000"),
  [],
  p(r"\(I_s = I_Z + I_L\)",
    r"\(= (4 \times 5 + 5)\) mA",
    "= 25 mA",
    r"\(V_s = 20\) V",
    r"\(20 = 25 \times 10^{-3}R_s\)",
    r"\(\frac{20}{25} \times 10^3 = R_s\)",
    r"\(R_s = 800\)",
    "No options matching."),
  status="DROPPED",
  note="Dropped by JEE: the working gives RS = 800 Ω, which is not among the options.")

q(38, "Atoms",
  p(r"In hydrogen atom spectrum, ( \(R \rightarrow\) Rydberg's constant)",
    r"A. the maximum wavelength of the radiation of Lyman series is \(\frac{4}{3R}\)",
    "B. the Balmer series lies in the visible region of the spectrum",
    r"C. the minimum wavelength of the radiation of Paschen series is \(\frac{9}{R}\)",
    r"D. the minimum wavelength of Lyman series is \(\frac{5}{4R}\)",
    "Choose the correct answer from the options given below:"),
  opts("B, D Only", "A, B and C Only", "A, B and D Only", "A, B Only"),
  ["B"],
  p(r"\(\frac{1}{\lambda} = R\left(1 - \frac{1}{4}\right)\)",
    r"\(\lambda = \frac{4}{3R}\)",
    r"\(\frac{1}{\lambda'} = R\left(\frac{1}{9}\right)\)",
    r"\(\lambda' = \frac{9}{R}\)"))

q(39, "Motion in a Plane",
  p(r"An object is projected with kinetic energy K from a point A at an angle \(60^\circ\) with the horizontal. The ratio of the difference in kinetic energies points B and C to that at point A (see figure), in the absence of air friction is :",
    img(39, 20, (515, 1300, 710, 1400), "projectile launched from A at 60°, highest point B, landing at C on the same level")),
  opts("1 : 2", "2 : 3", "1 : 4", "3 : 4"),
  ["D"],
  p(r"\((KE)_A = K = \frac{1}{2}mu^2\)",
    r"\((KE)_B = \frac{K}{4} = \frac{1}{2}m\left(\frac{u}{2}\right)^2 = \frac{K}{4}\left(u_B = u\cos 60^\circ = \frac{u}{2}\right)\)",
    r"\((KE)_C = K\)",
    r"Ratio \(= \frac{K - K/4}{K}\)",
    r"\(= \frac{3K/4}{K} = \frac{3}{4}\)"))

at(21)

q(40, "Electric Charges and Fields",
  p("Two point charges 2q and q are placed at vertex A and centre of face CDEF of the cube as shown in figure. The electric flux passing through the cube is :",
    img(40, 21, (528, 505, 695, 665), "cube ABCD-HGEF with charge 2q at vertex A and charge q at the centre of face CDEF")),
  opts(r"\(\frac{3q}{\varepsilon_0}\)", r"\(\frac{q}{\varepsilon_0}\)", r"\(\frac{3q}{2\varepsilon_0}\)", r"\(\frac{3q}{4\varepsilon_0}\)"),
  ["D"],
  p(r"\(\phi = \frac{Q_{in}}{\varepsilon_0}\)",
    r"\(\phi = \frac{\frac{q}{4} + \frac{q}{2}}{\varepsilon_0} = \frac{3q}{4\varepsilon_0}\)"))

q(41, "Electromagnetic Induction",
  p(r"A 20 m long uniform copper wire held horizontally is allowed to fall under the gravity ( \(g = 10\) m/s<sup>2</sup> ) through a uniform horizontal magnetic field of 0.5 Gauss perpendicular to the length of the wire. The induced EMF across the wire it travells a vertical distance of 200 m is ____ mV."),
  opts(r"\(0.2\sqrt{10}\)", r"\(20\sqrt{10}\)", r"\(2\sqrt{10}\)", r"\(200\sqrt{10}\)"),
  ["B"],
  p(r"\(\varepsilon = vB\ell\)",
    r"\(v = \sqrt{2gh} = \sqrt{2 \times 10 \times 200} = 20\sqrt{10}\)",
    r"\(\varepsilon = \left(20\sqrt{10}\right)\left(0.5 \times 10^{-4}\right)20\)",
    r"\(= 20\sqrt{10} \times 10^{-3} = 20\sqrt{10}\) mV"))

q(42, "System of Particles and Rotational Motion",
  p("Two small balls with masses m and 2m are attached to both ends of a rigid rod of length d and negligible mass. If angular momentum of this system is L about an axis (A) passing through its centre of mass and perpendicular to the rod then angular velocity of the system about A is :"),
  opts(r"\(\frac{3}{2}\frac{L}{md^2}\)", r"\(\frac{2L}{md^2}\)", r"\(\frac{4}{3}\frac{L}{md^2}\)", r"\(\frac{2L}{5md^2}\)"),
  ["A"],
  p(img(42, 22, (190, 110, 425, 248), "rod with m and 2m at the ends; axis through the COM, 2d/3 from m and d/3 from 2m"),
    r"\(L = I\omega\) and \(\omega = \frac{L}{I}\)",
    r"\(\omega = \frac{L}{m\left(\frac{2d}{3}\right)^2 + 2m\left(\frac{d}{3}\right)^2} = \frac{L}{\frac{4}{9}md^2 + \frac{2}{9}md^2} = \frac{L}{\frac{6md^2}{9}}\)",
    r"\(\omega = \frac{3L}{2md^2}\)"))

at(22)

q(43, "Work, Energy and Power",
  p(r"In a perfectly inelastic collision, two spheres made of the same material with masses 15 kg and 25 kg, moving in opposite directions with speeds of 10 m/s and 30 m/s, respectively, strike each other and stick together. The rise in temperature (in \(^\circ\)C), if all the heat produced during the collision is retained by these spheres, is :(specific heat of sphere material 31cal/kg.\(^\circ\)C and 1 cal = 4.2 J )"),
  opts("1.75", "1.44", "1.15", "1.95"),
  ["B"],
  p(r"\((K.E)_{lost} = \frac{1}{2}\mu V_{rel}^2\left(1 - e^2\right)\)",
    r"\(= \frac{1}{2}\left(\frac{m_1m_2}{m_1 + m_2}\right)(10 + 30)^2(1 - 0)\)",
    r"\(= \frac{1}{2}\left[\frac{(15)(25)}{40}\right][40]^2\)",
    "= 7500 J",
    r"\((K.E)_{loss} = (m_1 + m_2)(S)(\Delta T)\)",
    r"\(\left[S = 31 \times 4.2 \text{ J/kg} - ^\circ\text{C}\right]\)",
    r"\(7500 = (40)(31)(\Delta T)\)",
    r"\(\Delta T = \frac{7500}{40 \times 31 \times 4.2} = 1.44^\circ\text{C}\)"))

q(44, "Experimental Skills",
  p("In a screw gauge, the zero of the circular scale lies 3 divisions above the horizontal pitch line when their metallic studs are brought in contact. Using this instrument thickness of a sheet is measured. If pitch scale reading is 1 mm and the circular scale reading is 51 then the correct thickness of the sheet is ____ mm. [Assume least count is 0.01 mm ]"),
  opts("1.50", "1.48", "1.54", "1.51"),
  ["C"],
  p(r"Zero error \(e = -3 \times LC = -0.03\) mm",
    r"Reading taken \(= 1 \text{ mm} + 51(0.01 \text{ mm})\)",
    "= 1.51 mm",
    r"So, correct reading \(= 1.51 - (-0.03)\)",
    "= 1.54 mm"))

at(23)

q(45, "Magnetism and Matter",
  p("Given below are two statements : one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "Consider a ferromagnetic material :",
    "<b>Assertion (A) :</b> The individual atoms in a ferromagnetic material possess a magnetic dipole moment and interact with one another in such a way that they spontaneously align themselves forming domains.",
    "<b>Reason (R) :</b> At high enough temperature, the domain structure of ferromagnetic material disintegrates. Thus, magnetization will disappear at high enough temperature known as Curie temperature.",
    "In the light of the above statements, choose the <b>correct answer</b> from the options given below :"),
  opts("(A) is true but (R) is false", "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
       "Both (A) and (R) are true and (R) is the correct explanation of (A)", "(A) is false but (R) is true"),
  ["B"],
  p("Conceptual"))

q(46, "Electromagnetic Induction",
  p(r"A simple pendulum made of mass 10 g and a metallic wire of length 10 cm is suspended vertically in a uniform magnetic field of 2 T. The magnetic field direction is perpendicular to the plane of oscillations of the pendulum. If the pendulum is released from an angle of \(60^\circ\) with vertical, then maximum induced EMF between the point of suspension and point of oscillation is ____ mV. (Take \(g = 10\) m/s<sup>2</sup> )"),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(\varepsilon_{max} = \frac{B\omega_{max}\ell^2}{2}\)",
    "Using energy conservation,",
    r"\(mg\ell\left(1 - \cos 60^\circ\right) = \frac{1}{2}\left(m\ell^2\right)\omega_m^2\)",
    r"\(\omega_m = \sqrt{\frac{g}{\ell}} = 10\) rad/s",
    "From eq.(1),",
    r"\(\varepsilon_{max} = \frac{2 \times 10 \times 0.01}{2} = 0.1\) V",
    "= 100mV"))

q(47, "Electromagnetic Waves",
  p(r"The equation of the electric field of an electromagnetic wave propagating through free space is given by : \(E = \sqrt{377}\sin\left(6.27 \times 10^3t - 2.09 \times 10^{-5}x\right)\) N/C he average power of the electromagnetic wave is \(\left(\frac{1}{\alpha}\right)\) W/m<sup>2</sup>. The value of \(\alpha\) is ____",
    r"(Take \(\sqrt{\frac{\mu_0}{\varepsilon_0}} = 377\) in SI units)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Here, \(v = \frac{\omega}{K} = \frac{6.27 \times 10^3}{2.09 \times 10^{-5}}\)",
    r"\(= 3 \times 10^8\)",
    "So, wave moving in vacuum",
    r"Now, \(I = \left(\frac{1}{2}\varepsilon_0E_0^2\right)c = \frac{1}{2}\varepsilon_0E_0^2\frac{1}{\sqrt{\mu_0\varepsilon_0}}\)",
    r"\(= \frac{1}{2}\sqrt{\frac{\varepsilon_0}{\mu_0}}E_0^2 = \frac{1}{2}\frac{1}{377} \times 377\)",
    r"\(\frac{1}{d} = \frac{1}{2}\)",
    r"\(d = 2\)"),
  note="'he average power' is the source's typo for 'The average power'; the solution writes d for α.")

at(24)

q(48, "Alternating Current",
  p(r"Using a variable-frequency a.c. voltage source, the maximum current measured in the given LCR circuit is 50 mA for \(V = 5\sin(100t)\). The values of L and R are shown in the figure. The capacitance of the capacitor (C) used is ____ \(\mu\)F.",
    img(48, 24, (488, 455, 740, 598), "series circuit of L = 2 H, capacitor C and R = 100 Ω with source V = 5 sin(100 t)")),
  [],
  {"value": 50, "tolerance": 0},
  p("Current is maximum, so resonance",
    r"and \(\omega = \frac{1}{\sqrt{LC}}\)",
    r"\(C = \frac{1}{\omega^2L} = \frac{1}{2 \times 10^4}\)",
    r"\(= 50 \times 10^{-6} = 50\mu\) F"))

q(49, "Wave Optics",
  p(r"In two separate Young's double-slit experimental set-ups, two monochromatic light sources of different wavelengths are used to get fringes of equal width. The ratios of the slit separations and that of the wavelengths of light used are 2 : 1 and 1 : 2 respectively. The corresponding ratio of the distances between the slits and the respective screens ( \(D_1/D_2\) ) is ____ ."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\beta_1 = \beta_2\)",
    r"\(\frac{D_1\lambda_1}{d_1} = \frac{D_2\lambda_2}{d_2}\)",
    r"\(\frac{D_1}{D_2} = \frac{\lambda_2}{\lambda_1}\left(\frac{d_1}{d_2}\right)\)",
    r"\(= 2 \times 2\)",
    r"\(\frac{D_1}{D_2} = 4\)"))

q(50, "Electrostatic Potential and Capacitance",
  p(r"The space between the plates of a parallel-plate capacitor of capacitance C (without any dielectric) is now filled with three dielectric slabs of dielectric constants \(K_1 = 2, K_2 = 3\), and \(K_3 = 5\) (as shown in the figure). If new capacitance is \(\frac{n}{3}C\) then the value of n is ____ .",
    img(50, 25, (435, 105, 790, 325), "plates separated by d: K1 fills the upper half thickness over the full area A; below it K2 and K3 each fill half the area")),
  [],
  {"value": 8, "tolerance": 0},
  p(img(50, 25, (195, 388, 635, 565), "slab arrangement K = 2 over K = 3 and K = 5, redrawn as two branches C4-C3 and C2-C1 in parallel"),
    r"\(C_1 = \frac{5\epsilon_0A/2}{d/2} = \frac{5\epsilon_0A}{d} = 5C\)",
    r"\(C_2 = \frac{2\epsilon_0A/2}{d/2} = \frac{2\epsilon_0A}{d} = 2C\)",
    r"\(C_1\) &amp; \(C_2\) in series.",
    r"\(C' = \frac{C_1C_2}{C_1 + C_2} = \frac{(5C)(2C)}{7C} = \frac{10}{7}C\)",
    r"\(C_3 = \frac{3\epsilon_0A/2}{d/2} = 3C\)",
    r"\(C_4 = \frac{2\epsilon_0A/2}{d/2} = 2C\)",
    r"\(C_4\) &amp; \(C_3\) in series; \(C'' = \frac{(2C)(3C)}{5C} = \frac{6}{5}C\)",
    r"\(C'\) &amp; \(C''\) in parallel;",
    r"So, \(C_{eq} = C\left(\frac{6}{5} + \frac{10}{7}\right) = C\left(\frac{42 + 50}{35}\right) = \left(\frac{92}{35}\right)C\)",
    r"\(\frac{92}{35}C = \frac{nC}{3}\)",
    r"\(n = \frac{92 \times 3}{35} = 7.9 \Rightarrow n \simeq 8\)"),
  note="Exact n = 276/35 ≈ 7.89; the source rounds it to the nearest integer, 8.")

paper.save()
