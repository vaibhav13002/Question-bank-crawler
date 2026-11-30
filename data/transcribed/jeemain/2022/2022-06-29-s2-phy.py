"""29 Jun 2022 Shift 2, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-29-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Motion in a Straight Line",
  p(r"A small toy starts moving from the position of rest under a constant acceleration. If it travels a distance of 10m in t s, the distance travelled by the toy in the next t s will be :"),
  opts("10m", "20m", "30m", "40m"),
  ["C"],
  p(img(1, 2, (170, 550, 600, 650), "a straight line with points at t = 0, t = t1 and t = 2t1, the distance S1 between the first two and S2 between the last two"),
    r"\(S_1 = \frac{1}{2}at_1^2\)",
    r"\(\Rightarrow S_1 + S_2 = \frac{1}{2}a(2t_1)^2 = \frac{1}{2}a\,4t_1^2\)",
    r"\(\Rightarrow S_1 : S_1 + S_2 = 1 : 4\)",
    r"\(\Rightarrow S_1 : S_2 = 1 : 3\)",
    r"Here \(S_1 = 10\) m",
    r"So, \(S_2 = 30\) m"))

q(2, "Thermal Properties of Matter",
  p(r"At what temperature a gold ring of diameter 6.230 cm be heated so that it can be fitted on a wooden bangle of diameter 6.241 cm ? Both the diameters have been measured at room temperature (27&deg;C).",
    r"(Given: coefficient of linear thermal expansion of gold \(\alpha_L = 1.4 \times 10^{-5}\ \mathrm{K^{-1}}\))"),
  opts("125.7&deg;C", "91.7&deg;C", "425.7&deg;C", "152.7&deg;C"),
  ["D"],
  p(r"To fit gold ring of diameter 6.230 cm over wooden bangle of diameter 6.241 cm gold ring expansion is required.",
    r"\(\ell = \ell_0[1 + \alpha\Delta T]\)",
    r"\(6.241 = 6.230\,[1 + 1.4 \times 10^{-5}(T - 27)]\)",
    r"\(\frac{6.241}{6.230} - 1 = 1.4 \times 10^{-5}(T - 27)\)",
    r"\(T = 152.7^\circ\mathrm{C}\)"))

q(3, "Electric Charges and Fields",
  p(r"Two point charges \(Q\) each are placed at a distance d apart. A third point charge q is placed at a distance x from mid-point on the perpendicular bisector. The value of x at which charge q will experience the maximum Coulomb's force is:"),
  opts(r"\(x = d\)", r"\(x = \frac{d}{2}\)", r"\(x = \frac{d}{\sqrt{2}}\)", r"\(x = \frac{d}{2\sqrt{2}}\)"),
  ["D"],
  p(img(3, 3, (170, 770, 470, 965), "two charges Q at the ends of a horizontal line of length d, a point on the perpendicular bisector at height x above the mid-point, with the two fields E drawn at angle theta each side of the bisector"),
    r"\(F = \frac{1}{4\pi\varepsilon_0}\frac{Q}{\left[x^2 + \left(\frac{d}{2}\right)^2\right]}\)",
    r"\(E_{net} = 2E\cos\theta = \frac{2Q}{4\pi\varepsilon_0}\frac{x}{\left[x^2 + \left(\frac{d}{2}\right)^2\right]^{3/2}}\)",
    r"\(F = qE_{net}\)",
    r"\(F = \frac{2Q}{4\pi\varepsilon_0}\frac{x}{\left[x^2 + \left(\frac{d}{2}\right)^2\right]^{3/2}}\)",
    r"For maximising F, \(\frac{dF}{dx} = 0\); \(x = \frac{d}{2\sqrt{2}}\)"))

at(4)

q(4, "Ray Optics and Optical Instruments",
  p(r"The speed of light in media 'A' and 'B' are \(2.0 \times 10^{10}\) cm/s and \(1.5 \times 10^{10}\) cm/s respectively. A ray of light enters from the medium B to A at an incident angle '\(\theta\)'. If the ray suffers total internal reflection, then"),
  opts(r"\(\theta = \sin^{-1}\left(\frac{3}{4}\right)\)", r"\(\theta > \sin^{-1}\left(\frac{2}{3}\right)\)",
       r"\(\theta \lt \sin^{-1}\left(\frac{3}{4}\right)\)", r"\(\theta > \sin^{-1}\left(\frac{3}{4}\right)\)"),
  ["D"],
  p(img(4, 4, (170, 590, 450, 757), "a horizontal interface with medium A above and medium B below; a ray makes angle theta with the dashed normal and passes into medium B"),
    r"Speed of light in A = \(V_A\)",
    r"Speed of light in B = \(V_B\)",
    r"\(\frac{V_A}{V_B} = \frac{\mu_B}{\mu_A}\)",
    r"\(\frac{2 \times 10^{10}}{1.5 \times 10^{10}} = \frac{\mu_B}{\mu_A}\)",
    r"\(\frac{\mu_A}{\mu_B} = \frac{3}{4}\)",
    r"Critical angle \(= \theta_C = \sin^{-1}\frac{\mu_A}{\mu_B} = \sin^{-1}\frac{3}{4}\)",
    r"When \(\theta > \theta_c\) i.e. \(\theta > \sin^{-1}\frac{3}{4}\) TIR take place"))

at(5)

q(5, "Nuclei",
  p(r"In the following nuclear reaction,",
    r"\(D \xrightarrow{\alpha} D_1 \xrightarrow{\beta^-} D_2 \xrightarrow{\alpha} D_3 \xrightarrow{\gamma} D_4\)",
    r"Mass number of \(D\) is 182 and atomic number is 74. Mass number and atomic number of \(D_4\) respectively will be ___"),
  opts("174 and 71", "174 and 69", "172 and 69"),
  ["A"],
  p(r"\(^{182}_{74}D \xrightarrow{\alpha} {}^{178}_{72}D_1 \xrightarrow{\beta^-} {}^{178}_{73}D_2 \xrightarrow{\alpha} {}^{174}_{71}D_3 \xrightarrow{\gamma} {}^{174}_{71}D_4\)"),
  note="Only three options (A to C) are printed in the PDF; the fourth is missing from the source.")

q(6, "Dual Nature of Radiation and Matter",
  p(r"The electric field at a point associated with a light wave is given by",
    r"\(E = 200\left[\sin(6 \times 10^{15})t + \sin(9 \times 10^{15})t\right]\ \mathrm{Vm^{-1}}\)",
    r"Given : \(h = 4.14 \times 10^{-15}\) eVs",
    r"If this light falls on a metal surface having a work function of 2.50 eV, the maximum kinetic energy of the photoelectrons will be"),
  opts("1.90 eV", "3.27 eV", "3.60 eV", "3.42 eV"),
  ["D"],
  p(r"\(KE_{max.} = E - \phi\)",
    r"\(= \frac{h\omega}{2\pi} - \phi\)",
    r"\(= \frac{4.14 \times 10^{-15} \times 9 \times 10^{15}}{2 \times 3.14} - 2.5 = 5.9 - 2.5 = 3.4\) eV"))

at(6)

q(7, "Electrostatic Potential and Capacitance",
  p(r"A capacitor is discharging through a resistor R. Consider in time \(t_1\), the energy stored in the capacitor reduces to half of its initial value and in time \(t_2\), the charge stored reduces to one eighth of its initial value. The ratio \(t_1/t_2\) will be"),
  opts("1/2", "1/3", "1/4", "1/6"),
  ["D"],
  p(r"\(q = Qe^{-\frac{t}{\tau}}\), \(U = \frac{q^2}{2C}\)",
    r"\(\frac{Q}{\sqrt{2}} = Qe^{-\frac{t_1}{\tau}}\)",
    r"\(t_1 = \tau\ell n\sqrt{2}\)",
    r"\(\frac{Q}{8} = Qe^{-\frac{t_2}{\tau}}\)",
    r"\(t_2 = \tau\ell n 8\)",
    r"\(\frac{t_1}{t_2} = \frac{\tau\ell n\sqrt{2}}{\tau\ell n 8} = \frac{\frac{1}{2}\tau\ell n 2}{3\tau\ell n 2} = \frac{1}{6}\)"))

q(8, "Thermodynamics",
  p(r"Starting with the same initial conditions, an ideal gas expands from volume \(V_1\) to \(V_2\) in three different ways. The work done by the gas is \(W_1\) if the process is purely isothermal, \(W_2\), if the process is purely adiabatic and \(W_3\) if the process is purely isobaric. Then, choose the correct option"),
  opts(r"\(W_1 \lt W_2 \lt W_3\)", r"\(W_2 \lt W_3 \lt W_1\)", r"\(W_3 \lt W_1 \lt W_2\)", r"\(W_2 \lt W_1 \lt W_3\)"),
  ["D"],
  p(r"W = area under P-V curve",
    "so according to graph",
    img(8, 7, (170, 190, 560, 405), "a P-V graph with three curves starting from the same point at volume V1 and ending at volume V2: the isobaric (horizontal) line on top, the isothermal curve below it and the adiabatic curve lowest"),
    r"\(W_3 > W_1 > W_2\)",
    r"\(V_1 \to V_2\) in three different ways",
    r"\(W_1 \to\) Isothermal \(W_2 \to\) Adiabatic",
    r"\(W_3 \to\) Isobaric",
    r"\(W_2 \lt W_1 \lt W_3\)"))

at(7)

q(9, "Moving Charges and Magnetism",
  p(r"Two long current carrying conductors are placed parallel to each other at a distance of 8 cm between them. The magnitude of magnetic field produced at mid-point between the two conductors due to current flowing in them is 300 \(\mu\)T. The equal current flowing in the two conductors is :"),
  opts("30A in the same direction.", "30A in the opposite direction.", "60A in the opposite direction.", "300A in the opposite direction."),
  ["B"],
  p("Current is opposite direction",
    r"\(B = \frac{2\mu_0 i}{2\pi\,4\,\mathrm{cm}} \Rightarrow 300 \times 10^{-6} = \frac{2 \times 2 \times 10^{-7} \times i}{4 \times 10^{-2}} \Rightarrow I = 30\) Amp."))

at(8)

q(10, "Gravitation",
  p(r"The time period of a satellite revolving around earth in a given orbit is 7 hours. If the radius of orbit is increased to three times its previous value, then approximate new time period of the satellite will be"),
  opts("40 hours", "36 hours", "30 hours", "25 hours"),
  ["B"],
  p(r"\(T^2 \propto r^3\)",
    r"\(\frac{7^2}{T^2} = \left(\frac{R}{3R}\right)^3\)",
    r"\(\frac{49}{T^2} = \frac{1}{27}\)",
    r"\(T^2 = 49 \times 27\)",
    r"\(T = 7 \times 3\sqrt{3} = 21 \times 1.732\)",
    r"\(= 35.7\)"))

q(11, "Electromagnetic Waves",
  p(r"The TV transmission tower at a particular station has a height of 125 m. For doubling the coverage of its range, the height of the tower should be increased by"),
  opts("125 m", "250 m", "375 m", "500 m"),
  ["C"],
  p(r"\(d = \sqrt{2hR}\)",
    r"\(2d = \sqrt{2h'R}\)",
    r"\(h' = 4h = 4 \times 125 = 500\) m",
    r"Increase in height \(= h' - h = 500 - 125 = 375\) m"),
  key="Verified on review (Resonance's printed key: option 4)",
  note="Resonance's key D (500 m) is the new height, not the increase asked for. Doubling the range needs h' = 4h = 500 m, so the tower must be raised by 375 m (option C); that last step has been added to the working.")

at(9)

q(12, "Oscillations",
  p(r"The motion of a simple pendulum executing S.H.M. is represented by the following equation.",
    r"\(y = A\sin(\pi t + \phi)\), where time is measured in second.",
    "The length of pendulum is"),
  opts("97.23 cm", "25.3 cm", "99.4 cm", "406.1 cm"),
  ["C"],
  p(r"\(\omega = \pi\)",
    r"\(\sqrt{\frac{g}{\ell}} = \pi\)",
    r"\(g = \pi^2\ell\)",
    r"\(\ell = \frac{g}{\pi^2} = 1\) m"))

q(13, "Kinetic Theory",
  p(r"A vessel contains 16g of hydrogen and 128 g of oxygen at standard temperature and pressure. The volume of the vessel in \(\mathrm{cm^3}\) is :"),
  opts(r"\(72 \times 10^5\)", r"\(32 \times 10^5\)", r"\(27 \times 10^4\)", r"\(54 \times 10^4\)"),
  ["C"],
  p(r"Number of moles of Hydrogen (\(\mathrm{H_2}\)) \(= \frac{m}{M} = \frac{16}{2} = 8\)",
    r"Number of moles of \(\mathrm{O_2} = \frac{128}{32} = 4\)",
    r"\(PV = nRT\)",
    r"where pressure \(P = 1\) atm \(= 1.01 \times 10^5\) Pa (STP)",
    r"\(T = 0^\circ\mathrm{C} = 273\) K (STP)",
    r"\(1.01 \times 10^5\,V = (8 + 4) \times 8.314 \times 273\)",
    r"\(V = \frac{12 \times 8.314 \times 273}{1.01 \times 10^5}\ \mathrm{m^3}\)",
    r"\(= 0.27 \times 10^6\ \mathrm{cm^3} = 27 \times 10^4\ \mathrm{cm^3}\)"))

at(10)

q(14, "Moving Charges and Magnetism",
  p("Given below are two statements :",
    "Statement I: The electric force changes the speed of the charged particle and hence changes its kinetic energy; whereas the magnetic force does not change the kinetic energy of the charged particle.",
    "Statement II: The electric force accelerates the positively charged particle perpendicular to the direction of electric field. The magnetic force accelerates the moving charged particle along the direction of magnetic field.",
    "In the light of the above statements, choose the <i>most appropriate</i> answer from the options given below :"),
  opts("Both Statement I and Statement II are correct.", "Both Statement I and Statement II are incorrect.",
       "Statement I is correct but Statement II is incorrect.", "Statement I is incorrect but Statement II is correct."),
  ["C"],
  None)

q(15, "Laws of Motion",
  p(r"A block of mass 40 kg slides over a surface, when a mass of 4 kg is suspended through an inextensible massless string passing over frictionless pulley as shown below.",
    r"The coefficient of kinetic friction between the surface and block is 0.02. The acceleration of block is. (Given \(g = 10\ \mathrm{ms^{-2}}\).)",
    img(15, 10, (280, 880, 800, 1015), "a 40 kg block on a rough horizontal surface joined by a string over a pulley at the table edge to a 4 kg mass hanging vertically")),
  opts(r"\(1\ \mathrm{ms^{-2}}\)", r"\(1/5\ \mathrm{ms^{-2}}\)", r"\(4/5\ \mathrm{ms^{-2}}\)", r"\(8/11\ \mathrm{ms^{-2}}\)"),
  ["D"],
  p(img(15, 11, (170, 185, 575, 512), "free-body diagrams: the 40 kg block with tension T pulling right, friction 0.02 x 40 x g pulling left and acceleration a to the right; the 4 kg block with tension T upward and weight 4g downward"),
    r"\(T - 8 = 40a\)",
    r"\(4g - T = 4a\)",
    r"\(32 = 44a\)",
    r"\(a = \frac{8}{11}\ \mathrm{m/s^2}\)"))

at(11)

q(16, "Work, Energy and Power",
  p(r"In the given figure, the block of mass \(m\) is dropped from the point 'A'. The expression for kinetic energy of block when it reaches point 'B' is",
    img(16, 11, (270, 785, 470, 1110), "a block released from level A on a fixed support; level B is a distance y0 below A, and the ground is a distance y below B's block position")),
  opts(r"\(\frac{1}{2}mg\,y_0^2\)", r"\(\frac{1}{2}mg\,y^2\)", r"\(mg(y - y_0)\)", r"\(mgy_0\)"),
  ["D"],
  p(img(16, 12, (170, 165, 340, 365), "the same figure: levels A and B a distance y0 apart, and the distance y marked down to the ground"),
    r"Work done by \(mg = \Delta KE\)",
    r"\(mgy_0 = \frac{1}{2}mv^2\)",
    r"\(KE_{final} = mgy_0\)"))

at(12)

q(17, "Laws of Motion",
  p(r"A block of mass M placed inside a box descends vertically with acceleration 'a'. The block exerts a force equal to one-fourth of its weight on the floor of the box. The value of 'a' will be"),
  opts(r"\(\frac{g}{4}\)", r"\(\frac{g}{2}\)", r"\(\frac{3g}{4}\)", r"\(g\)"),
  ["C"],
  p(img(17, 12, (175, 935, 330, 1110), "a box containing a block, with the normal force N upward and weight mg downward on the block, and the acceleration a arrow beside the box"),
    r"\(N - mg = ma\)",
    r"according to question \(N = \frac{mg}{4}\)",
    r"\(\frac{mg}{4} - mg = ma\)",
    r"\(a = \frac{-3g}{4}\)",
    r"\(\therefore\) Box is accelerating downward with \(\frac{3g}{4}\)"),
  note="The PDF's printed question is cut off after 'with acceleration' and after 'floor of the'; the missing words ('a'. ... box.) are restored from the solution.")

at(13)

q(18, "Electrostatic Potential and Capacitance",
  p(r"If the electric potential at any point \((x, y, z)\) m in space is given by \(V = 3x^2\) volt. The electric field at the point \((1, 0, 3)\) m will be :"),
  opts(r"\(3\ \mathrm{Vm^{-1}}\), directed along positive x-axis.", r"\(3\ \mathrm{Vm^{-1}}\), directed along negative x-axis.",
       r"\(6\ \mathrm{Vm^{-1}}\), directed along positive x-axis.", r"\(6\ \mathrm{Vm^{-1}}\), directed along negative x-axis."),
  ["D"],
  p("We know that",
    r"\(E = -\frac{dv}{dx}\)",
    r"\(\Rightarrow E = -\frac{d}{dx}(3x^2) = -6x\)",
    r"at \((1, 0, 3)\), \(E = -6\)"))

q(19, "Current Electricity",
  p(r"The combination of two identical cells, whether connected in series or parallel combination provides the same current through an external resistance of 2\(\Omega\). The value of internal resistance of each cell is"),
  opts(r"2\(\Omega\)", r"4\(\Omega\)", r"6\(\Omega\)", r"8\(\Omega\)"),
  ["A"],
  p(r"\(\frac{2\varepsilon}{R + 2r} = \frac{\varepsilon}{R + \frac{r}{2}}\)",
    r"\(\Rightarrow 2R + r = R + 2r\)",
    r"\(\Rightarrow r = R\)",
    r"\(r = R\)",
    r"\(r = R = 2\Omega\)"))

at(14)

q(20, "Motion in a Plane",
  p(r"A person can throw a ball upto a maximum range of 100 m. How high above the ground he can throw the same ball?"),
  opts("25 m", "50 m", "100 m", "200 m"),
  ["B"],
  p(r"\(R_{max} = u^2/g = 100\) m",
    r"\(H_{max} = u^2/2g = 50\) m"))

q(21, "Experimental Skills",
  p(r"The Vernier constant of Vernier callipers is 0.1 mm and it has zero error of \((-0.05\) cm. While measuring diameter of a sphere, the main scale reading is 1.7 cm and coinciding vernier division is 5. The corrected diameter will be ________ \(\times 10^{-2}\) cm."),
  [],
  {"value": 180, "tolerance": 0},
  p(r"V.C. = 0.1 mm = 0.01 cm",
    r"zero error = \(-0.05\) cm",
    r"\(\therefore\) correction = 0.05 cm",
    r"M.S.R. = 1.7 cm",
    r"V.S.R. = \(5 \times\) V.C. \(= 5 \times 0.01 = 0.05\) cm",
    "diameter = MSR + VSR + correction",
    r"\(1.7 + 0.05 + 0.05 = 1.8\) cm",
    r"\(= 180 \times 10^{-2}\) cm",
    "Ans. 180"),
  note="The printed question is partly cut off at the right edge (the unit '× 10⁻² cm' is restored from the solution).")

q(22, "Mechanical Properties of Fluids",
  p(r"A small spherical ball of radius 0.1 mm and density \(10^4\ \mathrm{kg\,m^{-3}}\) falls freely under gravity through a distance \(h\) before entering a tank of water. If, after entering the water the velocity of ball does not change and it continue to fall with same constant velocity inside water, then the value of \(h\) will be ________ m",
    r"(Given \(g = 10\ \mathrm{ms^{-2}}\), viscosity of water \(= 1.0 \times 10^{-5}\ \mathrm{N\text{-}sm^{-2}}\)))."),
  [],
  {"value": 20, "tolerance": 0},
  p(img(22, 15, (170, 150, 450, 350), "a ball released from a point O a height h above the surface of the water and entering the water with downward velocity V"),
    r"\(V^2 = U^2 + 2as\)",
    r"\(V^2 = 0 + 2(-g)(-h)\)",
    r"\(V^2 = 2gh\)",
    r"\(V = \sqrt{2gh} = \sqrt{20h}\)",
    img(22, 15, (170, 510, 440, 720), "a ball inside water moving down with velocity V; the drag force F_D and buoyant force F_B act upward and the weight F_g acts downward"),
    r"As ball move with constant velocity 'v' so its acceleration is zero \(\therefore F_{net} = 0\)",
    r"\(F_D + F_B - F_g = 0\)",
    r"\(6\eta rv = \frac{4}{3}gr^3[P - \rho_w]\)",
    r"\(6 \times 1 \times 10^{-5}\,V = \frac{4}{3} \times 10 \times (0.1 \times 10^{-3})^2\,[10^4 - 10^3]\)",
    r"\(6 \times 10^{-5}V = \frac{4}{3} \times 10 \times 10^{-8} \times 10^3\,[10 - 1]\)",
    r"\(6 \times 10^{-5}\,V = \frac{4}{3} \times 10^{-4} \times 9\)",
    r"\(\sqrt{20h} = 2 \times 10\)",
    r"\(20h = 400 \quad \therefore h = 20\) m"))

at(15)

q(23, "Waves",
  p(r"In an experiment to determine the velocity of sound in air at room temperature using a resonance tube, the first resonance is observed when the air column has a length of 20.0 cm for a tuning fork of frequency 400 Hz is used. The velocity of the sound at room temperature is \(336\ \mathrm{ms^{-1}}\). The third resonance is observed when the air column has a length of ________ cm"),
  [],
  {"value": 104, "tolerance": 0},
  p(r"Wavelength of wave \(\Rightarrow \lambda = \frac{V}{f} = \frac{336}{400} = 84\) cm",
    "At first resonance",
    r"\(\frac{\lambda}{4} = \ell + e \Rightarrow \frac{84}{4} = 20 + e\)",
    r"\(\Rightarrow e = 1\)",
    "So third resonance length",
    r"\(5\frac{\lambda}{4} = \ell_2 + e\)",
    r"\(5(21) = \ell_2 + 1\)",
    r"\(\ell_2 = 104\) cm"))

at(16)

q(24, "Current Electricity",
  p(r"Two resistors are connected in series across a battery as shown in figure. If a voltmeter of resistance 2000 \(\Omega\) is used to measure the potential difference across 500 \(\Omega\) resister, the reading of the voltmeter will be ________ V",
    img(24, 16, (185, 640, 490, 885), "a series circuit of a 500 ohm resistor and a 600 ohm resistor across a 20 V battery")),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(R_v = 2000\,\Omega\)",
    img(24, 16, (170, 990, 460, 1217), "the circuit with the 2000 ohm voltmeter connected in parallel with the 500 ohm resistor, in series with the other 500 ohm resistor and the 20 V battery"),
    r"Parallel equivalent of 2000, 500 \(\Rightarrow \frac{2000 \times 500}{2000 + 500} = 400\ \Omega\)",
    img(24, 17, (170, 140, 460, 300), "the equivalent circuit: 400 ohm and 600 ohm resistors in series across the 20 V battery, with voltages V1 and V2 across them"),
    r"Reading of \(V = V_1\)",
    r"\(V_1 = \frac{400}{400 + 600} \times 20\)",
    r"\(\frac{400}{1000} \times 20 \Rightarrow \frac{400 \times 20}{1000} = 8\) V"),
  note="The solution replaces the 600 ohm resistor of the question's figure with a second 500 ohm resistor in its first sketch, then correctly uses 400 ohm and 600 ohm in the final equivalent circuit; the answer 8 V is unaffected.")

at(17)

q(25, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A potential barrier of 0.4 V exists across a p-n junction. An electron enters the junction from the n-side with a speed of \(6.0 \times 10^5\ \mathrm{ms^{-1}}\). The speed with which electron enters the p side will be \(\frac{x}{3} \times 10^5\ \mathrm{ms^{-1}}\) the value of \(x\) is ________.",
    r"(Given mass of electron \(= 9 \times 10^{-31}\) kg, charge on electron \(= 1.6 \times 10^{-19}\) C.)"),
  [],
  {"value": 14, "tolerance": 0},
  p(img(25, 17, (170, 720, 440, 910), "a p-n junction with the p side on the left and the n side on the right, negative charges on the p side of the depletion region and positive on the n side, and the electric field E pointing left"),
    r"\(-e \times V_N + \frac{1}{2}mv_1^2 = -eV_P + \frac{1}{2}mv_f^2\)",
    r"we know \(V_N - V_P\) = potential barrier = 0.4 V",
    r"\(-e(V_N - V_P) + \frac{1}{2}mv'^2 = \frac{1}{2}mv_f^2\)",
    r"\(-1.6 \times 10^{-19} \times 0.4 + \frac{1}{2} \times 9 \times 10^{-31} \times 36 \times 10^{10} = \frac{1}{2} \times 9 \times 10^{-31}\,v_f^2\)",
    r"\(-0.64 \times 10^{-19} + 1.62 \times 10^{-19} = \frac{1}{2} \times 9 \times 10^{-31}\,v_f^2\)",
    r"\(0.98 \times 10^{-19} = 4.5 \times 10^{-31}\,v_f^2\)",
    r"\(\frac{0.98 \times 10^{12}}{4.5} = v_f^2\)",
    r"\(v_f = 0.466666 \times 10^6\)",
    r"\(= 4.6666 \times 10^5\) m/s \(= \frac{14}{3} \times 10^5\) m/s",
    "Ans. 14"))

at(18)

q(26, "Electromagnetic Waves",
  p(r"The displacement current of 4.425 \(\mu\)A is developed in the space between the plates of parallel plate capacitor when voltage is changing at a rate of \(10^6\ \mathrm{Vs^{-1}}\). The area of each plate of the capacitor is 40 \(\mathrm{cm^2}\). The distance between each plate of the capacitor is \(x \times 10^{-3}\) m. The value of \(x\) is ,",
    r"(Permittivity of free space, \(E_0 = 8.85 \times 10^{-12}\ \mathrm{C^2\,N^{-1}\,m^{-2}}\)) ________"),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(i_d\) = displacement current \(= \frac{\varepsilon_0\,d\phi_E}{dt}\)",
    r"\(i_d = \frac{\varepsilon_0\,d}{dt}(EA)\)",
    r"where \(E = \frac{q}{A\varepsilon_0}\)",
    r"\(i_d = \varepsilon_0\frac{d}{dt}\left(\frac{qA}{A\varepsilon_0}\right) = \frac{dq}{dt} = \frac{d}{dt}(CV)\)",
    r"\(i_d = C\frac{dv}{dt}\)",
    r"\(i_d = \frac{\varepsilon_0 A}{d}\frac{dv}{dt}\)",
    r"\(4.425 \times 10^{-6} = \frac{8.85 \times 10^{-12} \times 40 \times 10^{-4} \times 10^6}{d}\)",
    r"\(d = 2 \times 10^{-6} \times 10^{-4} \times 10^6 \times 40\)",
    r"\(d = 80 \times 10^{-4} = 8 \times 10^{-3}\) m"))

q(27, "System of Particles and Rotational Motion",
  p(r"The moment of inertia of a uniform thin rod about a perpendicular axis passing through one end is \(I_1\). The same rod is bent into a ring and its moment of inertia about a diameter is \(I_2\). If \(\frac{I_1}{I_2}\) is \(\frac{x\pi^2}{3}\), then the value of \(x\) will be ________."),
  [],
  {"value": 8, "tolerance": 0},
  p(img(27, 19, (165, 140, 530, 225), "a thin rod with a vertical dashed axis through its right end"),
    r"\(I_1 = \frac{m\ell^2}{3}\)",
    img(27, 19, (165, 345, 430, 518), "a ring of radius r drawn with a radius, and a horizontal dashed axis along a diameter about which its moment of inertia is I2"),
    r"\(2\pi r = \ell\)",
    r"\(r = \frac{\ell}{2\pi}\)",
    r"\(I_2 = \frac{mr^2}{2} = \frac{m}{2}\left(\frac{\ell}{2\pi}\right)^2\)",
    r"\(\frac{I_1}{I_2} = \frac{8}{3}\pi^2\)"))

at(19)

q(28, "Nuclei",
  p(r"The half life of a radioactive substance is 5 years. After \(x\) years a given sample of the radioactive substance gets reduced to 6.25% of its initial value. The value of \(x\) is ________"),
  [],
  {"value": 20, "tolerance": 0},
  p(r"Time taken in 50% is \(T_H\)",
    r"Time taken in 25% is \(2T_H\)",
    r"Time taken in 12.5% is \(3T_H\)",
    r"Time taken in 6.25% is \(4T_H\)",
    r"So \(4T_H = 4 \times 5 = 20\) years"))

q(29, "Wave Optics",
  p(r"In a double slit experiment with monochromatic light, fringes are obtained on a screen placed at some distance from the plane of slits. If the screen is moved by \(5 \times 10^{-2}\) m towards the slits, the change in fringe width is \(3 \times 10^{-3}\) cm. If the distance between the slits is 1 mm, then the wavelength of the light will be ________ nm"),
  [],
  {"value": 600, "tolerance": 0},
  p(r"\(\beta = \frac{\lambda D}{d}\) where \(d = 1\) mm",
    r"\(\beta' = \frac{\lambda D'}{d}\)",
    r"As screen is shifted toward slit by \(5 \times 10^{-2}\) m",
    r"\(\therefore D - D' = 5 \times 10^{-2}\) m \(= 5 \times 10^{-2} \times 1000 = 50\) mm",
    r"fringe width get change by \(3 \times 10^{-3}\) cm",
    r"\(\therefore \beta - \beta' = 3 \times 10^{-3}\) cm \(= 3 \times 10^{-2}\) mm",
    r"\(\beta - \beta' = \frac{\lambda}{d}(D - D')\)",
    r"\(\lambda = \frac{[\beta - \beta']d}{[D - D']} = \frac{3 \times 10^{-2} \times 1}{50} = 0.6 \times 10^{-3}\) mm \(= 6 \times 10^{-4}\) mm \(= 600\) nm",
    "Ans. 600"),
  note="The unit of the answer is not printed in the question (the answer 600 is in nm, as the working shows); 'nm' is added to the blank.")

at(20)

q(30, "Alternating Current",
  p(r"An inductor of 0.5 mH, a capacitor of 200 \(\mu\)F and a resistor of 2 \(\Omega\) are connected in series with a 220 V ac source. If the current is in phase with the emf, the frequency of ac source will be ________ \(\times 10^2\) Hz."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(L = 0.5 \times 10^{-3}\) H \(\quad C = 200 \times 10^{-6}\) F \(\quad R = 2\Omega\).",
    "If current is in phase with energy so this is the condition of resonance.",
    r"\(f = f_R = \frac{1}{2\pi\sqrt{LC}} = \frac{1}{2 \times 3.14\sqrt{LC}}\)",
    r"\(f = \frac{1}{6.28\sqrt{0.5 \times 10^{-3} \times 200 \times 10^{-6}}} = 503.55\) Hz \(= 5.03 \times 10^2\) Hz",
    "Ans. 5"))

paper.save()
