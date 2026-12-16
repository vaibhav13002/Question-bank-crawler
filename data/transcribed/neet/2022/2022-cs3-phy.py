"""NEET (UG) 2022, code S3, Physics (Q1 - Q50, Section A and Section B, as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-cs3-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Current Electricity",
  p(r"Two resistors of resistance, 100\(\Omega\) and 200 \(\Omega\) are connected in parallel in an electrical circuit. The ratio of the thermal energy developed in 100 \(\Omega\) to that in 200 \(\Omega\) in a given time is"),
  opts("1 : 4", "4 : 1", "1 : 2", "2 : 1"),
  ["D"],
  p(r"\(P = \frac{V^2}{R}\)",
    r"\(\frac{P_{100}}{P_{200}} = \frac{V^2/100}{V^2/200} = 2 : 1\)"))

q(2, "Thermodynamics",
  p("An ideal gas undergoes four different process from the same initial state as shown in the figure below. Those processes are adiabatic, isothermal, isobaric and isochoric. The curve which represents the adiabatic process among 1, 2, 3 and 4 is",
    img(2, 2, (470, 725, 655, 900), "P-V diagram of four curves from one initial state: 4 horizontal, 1 vertical, and 3 and 2 two falling curves with 2 steeper and lower")),
  opts("3", "4", "1", "2"),
  ["D"],
  p("adiabatic curve is more steeper out of 3 & 2"))

q(3, "Motion in a Straight Line",
  p(r"The ratio of the distance travelled by a freely falling falling body in the 1<sup>st</sup>, 2<sup>nd</sup>, 3<sup>rd</sup> and 4<sup>th</sup> second:"),
  opts("1 : 3 : 5 : 7", "1 : 1 : 1 : 1", "1 : 2 : 3 : 4", "1 : 4 : 9 : 16"),
  ["A"],
  p(r"\(S_1 = \frac{1}{2}g1^2\)",
    r"\(S_2 = \frac{1}{2}g(2^2 - 1^2)\)",
    r"\(S_3 = \frac{1}{2}g(3^2 - 2^2)\)",
    r"\(S_4 = \frac{1}{2}g(4^2 - 3^2)\)",
    r"\(S_1 : S_2 : S_3 : S_4 = 1 : 3 : 5 : 7\)"))

at(3)

q(4, "Moving Charges and Magnetism",
  p("Given below are two statement:",
    r"<b>Statement I:</b> Bio-Savart's law gives us the expression for the magnetic field strength of an infinitesimal current element (\(I\overrightarrow{dl}\)) of a current carrying conductor only",
    r"<b>Statement II:</b> Bio-Savart's law is analogous to Coulomb's inverse square law of charge q, with the former being related to the field produced by a scalar source \(I\overrightarrow{dl}\) while the latter being produced by a vector source q.",
    "In light of above statement choose the most appropriate answer from the options given below:"),
  opts("Statement I is correct and statement II is incorrect",
       "Statement I is incorrect and Statement II is correct",
       "Both Statement I and Statement II are correct",
       "Both Statement I and Statement II are incorrect"),
  ["A"],
  p(r"\(I\overrightarrow{dl}\) is vector source", "q is scalar source"))

q(5, "Gravitation",
  p("A body of mass 60 g experiences a gravitational force of 3.0 N, when placed at a particular point. The magnitude of the gravitational field intensity at that point is:"),
  opts("20 N/kg", "180 N/kg", "0.05 N/kg", "50 N/kg"),
  ["D"],
  p(r"\(3 = \frac{60}{1000} \times g\)", r"\(\Rightarrow g = 50\) N/kg"))

q(6, "Alternating Current",
  p("The peak voltage of the ac source is equal to:"),
  opts(r"\(\sqrt{2}\) times the rms value of the ac source",
       r"\(1/\sqrt{2}\) times the rms value of the ac source",
       "the value of voltage supplied to the circuit",
       "the rms value of the ac source"),
  ["A"],
  p(r"\(V_{rms} = \frac{V_0}{\sqrt{2}}\)"))

q(7, "Work, Energy and Power",
  p("The energy that will be ideally radiated by a 100 kW transmitter in 1 hour is"),
  opts(r"\(36 \times 10^5\) J", r"\(1 \times 10^5\) J", r"\(36 \times 10^7\) J", r"\(36 \times 10^4\) J"),
  ["C"],
  p(r"\(E = 100 \times 10^3 \times 3600\)", r"\(= 36 \times 10^7\) J"),
  note="Syllabus: Communication Systems (not in the NEET 2026 syllabus)")

at(4)

q(8, "Current Electricity",
  p(r"A copper wire of length 10 m and radius \(\left(10^{-2}/\sqrt{\pi}\right)\) m has electrical resistance of 10 \(\Omega\). The current density in the wire for an electric field strength of 10 (V/m) is:"),
  opts(r"\(10^{-5}\) A/m<sup>2</sup>", r"\(10^5\) A/m<sup>2</sup>", r"\(10^4\) A/m<sup>2</sup>", r"\(10^6\) A/m<sup>2</sup>"),
  ["C"],
  None,
  note="Answer: Resonance gives (2) 10^5 A/m^2 (using sigma = 10^4); (3) 10^4 A/m^2 is correct because A = pi r^2 = 10^-4 m^2, so sigma = l/(RA) = 10/(10 x 10^-4) = 10^3 (ohm m)^-1 and J = sigma E = 10^3 x 10 = 10^4 A/m^2.")

q(9, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In half wave rectification, if the input frequency is 60 Hz, then the output frequency would be:"),
  opts("60 Hz", "120 Hz", "Zero", "30 Hz"),
  ["A"],
  None)

q(10, "Mechanical Properties of Fluids",
  p("If a soap bubble expands, the pressure inside the bubble:"),
  opts("remains the same", "is equal to the atmospheric pressure", "decreases", "increases"),
  ["C"],
  p(r"\(P_{inside} = \frac{2T}{R} + P_{out}\)"))

q(11, "System of Particles and Rotational Motion",
  p("The ratio of the radius of gyration of a thin uniform disc about an axis passing thorough its centre and normal to its plane to the radius of gyration of the disc about its diameter is"),
  opts("4 : 1", r"\(1 : \sqrt{2}\)", "2 : 1", r"\(\sqrt{2} : 1\)"),
  ["D"],
  p(r"\(\frac{mR^2}{2} = mx_1^2\) ....(1)",
    r"\(\frac{mR^2}{4} = mx_2^2\) ....(2)",
    r"\(\Rightarrow \frac{x_1}{x_2} = \frac{\sqrt{2}}{1}\)"))

q(12, "Waves",
  p("If the initial tension on a stretched string is doubled, then the ratio of the initial and final speeds of a transverse wave along the string is:"),
  opts(r"\(1 : \sqrt{2}\)", "1 : 2", "1 : 1", r"\(\sqrt{2} : 1\)"),
  ["A"],
  p(r"\(v = \sqrt{\frac{T}{\mu}}\)",
    r"\(\frac{V_1}{V_2} = \frac{\sqrt{T/\mu}}{\sqrt{2T/\mu}} = \frac{1}{\sqrt{2}}\)"))

at(5)

q(13, "System of Particles and Rotational Motion",
  p("Two object of mass 10 kg and 20 kg respectively are connected to the two ends of a rigid rod of length 10 m with negligible mass. The distance of the center of mass of the system from the 10 kg mass is :"),
  opts("10 m", "5 m", r"\(\frac{10}{3}\) m", r"\(\frac{20}{3}\) m"),
  ["D"],
  p(r"Distance = \(\frac{20 \times 10}{10 + 20}\) m."))

q(14, "Dual Nature of Radiation and Matter",
  p(r"The graph which shows the variation of the de Broglie wavelength (\(\lambda\)) of a particle and its associated momentum (p) is"),
  opts(img(14, 5, (195, 705, 395, 905), "option 1: lambda against p, a curve rising steeply and bending up to the right"),
       img(14, 5, (630, 705, 830, 905), "option 2: lambda against p, a decreasing hyperbola-like curve, large lambda at small p and approaching zero for large p"),
       img(14, 5, (195, 915, 395, 1100), "option 3: lambda against p, a straight line rising"),
       img(14, 5, (630, 915, 830, 1100), "option 4: lambda against p, a straight line falling")),
  ["B"],
  p(r"\(\lambda = \frac{h}{p}\)",
    r"For \(p \to 0\), \(\lambda \to \infty\)",
    r"and for \(p \to \infty\), \(\lambda \to 0\)"))

at(6)

q(15, "Moving Charges and Magnetism",
  p("A long solenoid of radius 1 mm has 100 turns per mm. If 1 A current flows in the solenoid, the magnetic field strength at the centre of the solenoid is:"),
  opts(r"\(12.56 \times 10^{-4}\) T", r"\(6.28 \times 10^{-4}\) T", r"\(6.28 \times 10^{-2}\) T", r"\(12.56 \times 10^{-2}\) T"),
  ["D"],
  p(r"\(B = \mu_0 n i\)",
    r"\(= 4\pi \times 10^{-7} \times \frac{100}{10^{-3}} \times 1 = 12.56 \times 10^{-2}\)"))

q(16, "Ray Optics and Optical Instruments",
  p(r"A light ray falls on a glass surface of refractive index \(\sqrt{3}\) at an angle \(60^\circ\). The angle between the refracted and reflected rays would be :"),
  opts(r"\(90^\circ\)", r"\(120^\circ\)", r"\(30^\circ\)", r"\(60^\circ\)"),
  ["A"],
  p(img(16, 6, (165, 540, 420, 820), "a ray incident at 60 degrees on a surface of index root 3, the reflected ray at 60 degrees, the refracted ray at angle r, and the angle theta between the reflected and refracted rays"),
    r"\(1 \sin 60^\circ = \sqrt{3}\sin r \Rightarrow r = 30^\circ \Rightarrow \theta = 90^\circ\)"))

q(17, "System of Particles and Rotational Motion",
  p("A shell of mass m is at rest initially. It explodes into three fragments having mass in the ratio 2 : 2 : 1. If the fragments having equal mass fly off along mutually perpendicular direction with speed u, the speed of the third (lighter) fragment is :"),
  opts(r"\(2\sqrt{2}u\)", r"\(3\sqrt{2}u\)", "u", r"\(\sqrt{2}u\)"),
  ["A"],
  p(img(17, 6, (190, 1060, 450, 1320), "momentum vectors: 2m'v upward, 2m'v to the right, and the lighter fragment with components m'u_x to the left and m'u_y downward"),
    r"x : \(m'u_x = 2m'v \Rightarrow u_x = 2v\)",
    r"y : \(m'u_y = 2m'v \Rightarrow u_y = 2v\)",
    r"\(\Rightarrow u = \sqrt{u_x^2 + u_y^2} = 2v\sqrt{2}\)"))

at(7)

q(18, "Wave Optics",
  p("In a Young's double slit experiment, a student observes 8 fringes in a certain segment of screen when a monochromatic light of 600 nm wavelength is used. If the wavelength of light is changed to 400 nm, then the number of fringes he would observe in the same region of the screen is"),
  opts("9", "12", "6", "8"),
  ["B"],
  p(r"\(\beta = \frac{D\lambda}{d}\)",
    r"\(8 \times \frac{D}{d} \times 600\) nm \(= n \times \frac{D}{d} \times 400\) nm \(\Rightarrow n = 12\)"))

q(19, "Work, Energy and Power",
  p(r"An electric lift with a maximum load of 2000 kg (lift + passengers) is moving up with a constant speed of 1.5 ms<sup>-1</sup>. The frictional force opposing the motion is 3000 N. The minimum power delivered by the motor to the lift in watts is : (g = 10 ms<sup>-2</sup>)"),
  opts("34500", "23500", "23000", "20000"),
  ["A"],
  p(r"\(F = 3000 + 2000 \times g = 23000\)", r"\(P = F \times V = 23000 \times 1.5 = 34500\)"))

q(20, "Units and Measurement",
  p("Plane angle and solid angle have :"),
  opts("No units an no dimensions", "Both units and dimensions", "Units but no dimensions", "Dimensions but no units"),
  ["C"],
  None)

q(21, "Nuclei",
  p(r"In the given nuclear reaction, the elements X is \(^{22}_{11}\mathrm{Na} \rightarrow X + e^+ + \nu\)"),
  opts(r"\(^{22}_{10}\mathrm{Ne}\)", r"\(^{22}_{12}\mathrm{Mg}\)", r"\(^{23}_{11}\mathrm{Na}\)", r"\(^{23}_{10}\mathrm{Ne}\)"),
  ["A"],
  p(r"\(^{22}_{11}\mathrm{Na} \rightarrow X + {}^{0}_{+1}e + \nu\)",
    "No change in mass number",
    "atomic number = 11 - 1"))

q(22, "Electromagnetic Waves",
  p(r"When light propagates through a material medium of relative permittivity \(\epsilon_r\) and relative permeability \(\mu_r\), the velocity of light, \(v\) is given by : (c- velocity of light in vacuum)"),
  opts(r"\(v = \sqrt{\frac{\epsilon_r}{\mu_r}}\)", r"\(v = \frac{c}{\sqrt{\epsilon_r \mu_r}}\)", r"\(v = c\)", r"\(v = \sqrt{\frac{\mu_r}{\epsilon_r}}\)"),
  ["B"],
  p(r"\(V_{med} = \frac{1}{\sqrt{\mu_{med}\epsilon_{med}}} = \frac{1}{\sqrt{\mu_r\mu_0\epsilon_r\epsilon_0}} = \frac{c}{\sqrt{\epsilon_r\mu_r}}\)"))

at(8)

q(23, "Current Electricity",
  p("As the temperature increases, the electrical resistance :"),
  opts("increases for conductors but decreases for semiconductors",
       "decreases for conductors but increases for semiconductors",
       "increases for both conductors and semiconductors",
       "decreases for both conductors and semiconductors"),
  ["A"],
  None)

q(24, "Units and Measurement",
  p(r"The dimensions [\(\mathrm{MLT^{-2}A^{-2}}\)] belong to the :"),
  opts("magnetic permeability", "electric permittivity", "magnetic flux", "self inductance"),
  ["A"],
  p(r"\(B = \mu n i = \frac{F}{qv}\)",
    r"\(\Rightarrow \mu = \frac{F}{qvni} = \frac{MLT^{-2}}{A \cdot T \cdot LT^{-1} \cdot L^{-1} A} = [MLT^{-2}A^{-2}]\)"))

q(25, "Electrostatic Potential and Capacitance",
  p("The angle between the electric lines of force and the equipotential surface is"),
  opts(r"\(90^\circ\)", r"\(180^\circ\)", r"\(0^\circ\)", r"\(45^\circ\)"),
  ["A"],
  p("Electric lines of force is perpendicular to the equipotential surface."))

q(26, "Atoms",
  p(r"Let \(T_1\) and \(T_2\) be the energy of an electron in the first and second excited states of hydrogen atom, respectively. According to the Bohr's model of an atom, the ratio \(T_1 : T_2\) is"),
  opts("4 : 9", "9 : 4", "1 : 4", "4 : 1"),
  ["B"],
  p(r"\(T_n = \frac{-13.6z^2}{(n+1)^2}\)", r"\(\frac{T_1}{T_2} = \frac{9}{4}\)"))

q(27, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the given circuits (a), (b) and (c), the potential drop across the two p-n junctions are equal in :",
    img(27, 8, (170, 1070, 970, 1170), "three circuits each with two p-n junctions in series with a battery: (a) P N and P N, (b) P N and N P, (c) N P and N P")),
  opts("Circuit (c) only", "Both circuits (a) and (c)", "Circuit (a) only", "Circuit (b) only"),
  ["B"],
  p("In circuit (a) and (c) diodes are forward biased."))

at(9)

q(28, "Ray Optics and Optical Instruments",
  p("A biconvex lens ha radii of curvature, 20 cm each. If the refractive index of the material of lens is 1.5, the power of the lens is :"),
  opts("+5D", "infinity", "+2D", "+20 D"),
  ["A"],
  p(r"\(P = \frac{1}{f} = (\mu - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right) = +5D\). Put \(R_1\) and \(R_2\) in meters."))

q(29, "Dual Nature of Radiation and Matter",
  p(r"When two monochromatic lights of frequency \(\nu\) and \(\frac{\nu}{2}\) are incident on a photoelectric metal, their stopping potential becomes \(\frac{V_s}{2}\) and \(V_s\) respectively. The threshold frequency for this metals is :"),
  opts(r"\(\frac{2}{3}\nu\)", r"\(\frac{3}{2}\nu\)", r"\(2\nu\)", r"\(3\nu\)"),
  ["B"],
  None,
  status="BONUS",
  note="Resonance gives (Bonus): as printed the question is inconsistent (the lower frequency nu/2 is said to give the larger stopping potential Vs). Solving the equations as printed (e Vs = h nu/2 - h nu0 and e Vs/2 = h nu - h nu0) gives nu0 = 3 nu/2, option (2), but this needs a negative stopping potential for nu, so no option is physically valid. Answer B is only the algebraic result.")

q(30, "Mechanical Properties of Fluids",
  p("A spherical ball is dropped in a long column of a highly viscous liquid. The curve in the graph shown, which represents the speed of the ball (v) as a function of time (t) is",
    img(30, 9, (485, 880, 710, 1060), "graph of speed v against time t with four curves: A a straight line rising from the origin, B a curve rising and levelling off, C a curve starting high and falling, D a curve rising then dropping steeply")),
  opts("C", "D", "A", "B"),
  ["D"],
  p("Speed will increase and finally ball will attain terminal constant velocity."))

q(31, "System of Particles and Rotational Motion",
  p(r"The angular speed of fly wheel moving with uniform angular acceleration changes from 1200 rpm to 3120 rpm in 16 seconds. The angular acceleration in rad/s<sup>2</sup> is :"),
  opts(r"\(12\pi\)", r"\(104\pi\)", r"\(2\pi\)", r"\(4\pi\)"),
  ["D"],
  p(r"\(\alpha = \frac{\frac{3120 \times 2\pi}{60} - \frac{1200 \times 2\pi}{60}}{16} = 4\pi\)"))

at(10)

q(32, "Electromagnetic Induction",
  p("A square loop of side 1 m and resistance 1\\(\\Omega\\) is placed in a magnetic field of 0.5T. If the plane of loop is perpendicular to the direction of magnetic field, the magnetic flux through the loop is :"),
  opts("1 weber", "zero weber", "2 weber", "0.5 weber"),
  ["D"],
  p(r"\(\phi = 0.5 \times 1^2 = 0.5\)"))

q(33, "Motion in a Straight Line",
  p(r"The displacement-time graphs of two moving particles make angles of \(30^\circ\) and \(45^\circ\) with x-axis as shown in the figure. The ratio of their respective velocity is :",
    img(33, 10, (500, 400, 710, 585), "displacement against time graph with two straight lines from the origin at 30 degrees and 45 degrees to the time axis")),
  opts("1 : 2", r"\(1 : \sqrt{3}\)", r"\(\sqrt{3} : 1\)", "1 : 1"),
  ["B"],
  p("Velocity = slope of displacement time graph",
    r"\(V_1 = \tan 30^\circ\); \(V_2 = \tan 45^\circ\)",
    r"\(V_1 : V_2 = \frac{1}{\sqrt{3}} : 1\)",
    r"\(V_1 : V_2 = 1 : \sqrt{3}\)"))

q(34, "Electromagnetic Waves",
  p("Match List-I with List-II :",
    "<table><tr><th>List-I (Electromagnetic waves)</th><th>List-II (Wavelength)</th></tr>"
    "<tr><td>(a) AM radio waves</td><td>(i) \\(10^{-10}\\) m</td></tr>"
    "<tr><td>(b) Microwaves</td><td>(ii) \\(10^2\\) m</td></tr>"
    "<tr><td>(c) Infrared radiations</td><td>(iii) \\(10^{-2}\\) m</td></tr>"
    "<tr><td>(d) X-rays</td><td>(iv) \\(10^{-4}\\) m</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("(a) - (iii), (b) - (iv), (c) - (ii), (d) - (i)",
       "(a) - (ii), (b) - (iii), (c) - (iv), (d) - (i)",
       "(a) - (iv), (b) - (iii), (c) - (ii), (d) - (i)",
       "(a) - (iii), (b) - (ii), (c) - (i), (d) - (iv)"),
  ["B"],
  None)

at(11)

q(35, "Electrostatic Potential and Capacitance",
  p(r"Two hollow conducting spheres of radii \(R_1\) and \(R_2\) (\(R_1 \gg R_2\)) have equal charges. The potential would be:"),
  opts("equal on both the spheres", "dependent on the material property of the sphere",
       "more on bigger sphere", "more on smaller sphere"),
  ["D"],
  p("Potential on sphere surface",
    r"\(V = \frac{kq}{r}\)",
    r"\(V_1 = \frac{kq}{r_1}\); \(V_2 = \frac{kq}{r_2}\)",
    r"\(\because R_1 \gt R_2\) So \(V_1 \lt V_2\)"))

q(36, "Electrostatic Potential and Capacitance",
  p(r"A capacitor of capacitance C = 900 pF is charged fully by 100V battery B as shown in figure (a). Then it is disconnected from the battery and connected to another uncharged capacitor of capacitance C = 900 pF as shown in figure (b). The electrostatics energy stored by the system (b) is :",
    img(36, 11, (410, 810, 780, 1065), "figure (a): a capacitor C charged by a 100 V battery B; figure (b): the charged capacitor C connected in parallel to a second uncharged capacitor C")),
  opts(r"\(2.25 \times 10^{-6}\) J", r"\(1.5 \times 10^{-6}\) J", r"\(4.5 \times 10^{-6}\) J", r"\(3.25 \times 10^{-6}\) J"),
  ["A"],
  p(r"\(q = CV = 900\) pF \(\times 100\) V = 90 nC",
    r"\(W = \frac{(q/2)^2}{2C} + \frac{(q/2)^2}{2C} = \frac{q^2}{4C} = \frac{90 \times 10^{-9} \times 90 \times 10^{-9} \times 10^3}{4 \times 900 \times 10^{-12}}\)",
    r"\(= \frac{9}{4} \times 10^{-6} = 2.25\ \mu\)J"))

at(12)

q(37, "Kinetic Theory",
  p(r"The volume occupied by the molecules contained in 4.5 kg water at STP, if the intermolecular forces vanish away is :"),
  opts(r"\(5.6 \times 10^{-3}\) m<sup>3</sup>", r"\(5.6\) m<sup>3</sup>", r"\(5.6 \times 10^{6}\) m<sup>3</sup>", r"\(5.6 \times 10^{3}\) m<sup>3</sup>"),
  ["B"],
  p("No. of mole = 4500/18 = 250",
    r"\(PV = nRT\)",
    r"\(V = \frac{nRT}{P}\)",
    r"\(= 250 \times 0.0821 \times 273.10\)",
    r"\(= 5.6\) m<sup>3</sup>"))

q(38, "Units and Measurement",
  p("Match List-I with List-II :",
    "<table><tr><th>List-I</th><th>List-II</th></tr>"
    "<tr><td>(a) Gravitational constant (G)</td><td>(i) \\([L^2T^{-2}]\\)</td></tr>"
    "<tr><td>(b) Gravitational potential energy</td><td>(ii) \\([M^{-1}L^3T^{-2}]\\)</td></tr>"
    "<tr><td>(c) Gravitational potential</td><td>(iii) \\([LT^{-2}]\\)</td></tr>"
    "<tr><td>(d) Gravitational intensity</td><td>(iv) \\([ML^2T^{-2}]\\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("(a) - (ii), (b) - (iv), (c) - (iii), (d) - (i)",
       "(a) - (iv), (b) - (ii), (c) - (i), (d) - (iii)",
       "(a) - (ii), (b) - (i), (c) - (iv), (d) - (iii)",
       "(a) - (ii), (b) - (iv), (c) - (i), (d) - (iii)"),
  ["D"],
  p(r"\([G] = [M^{-1}L^3T^{-2}]\)",
    r"\([U] = [M^1L^2T^{-2}]\)",
    r"\([V] = [L^2T^{-2}]\)",
    r"\([g] = [L^1T^{-2}]\)"))

q(39, "Current Electricity",
  p("A Wheatstone bridge is used to determine the value of unknown resistance X by adjusting the variable resistance Y as shown in the figure. For the most precise measurement of X, the resistances P and Q :",
    img(39, 12, (510, 950, 700, 1170), "Wheatstone bridge with resistors P, X, Q and variable Y, a galvanometer G across the middle and a battery")),
  opts("should be very large and unequal", "do not play any significant role",
       "should be approximately equal to 2X", "should be approximately equal to X and are small"),
  ["D"],
  None,
  status="BONUS",
  note="Resonance gives (Bonus) and the printed option (4) reads 'should be approximately equal to are small' (cut text, completed here as 'approximately equal to X and are small' by guess). No option is clearly right, so the answer D is a placeholder.")

at(13)

q(40, "Units and Measurement",
  p("The area of a rectangular field (in m<sup>2</sup>) of length 55.3 m and breadth 25 m after rounding off the value for correct significant digits is"),
  opts("1382.5", r"\(14 \times 10^2\)", r"\(138 \times 10^1\)", "1382"),
  ["B"],
  p("Area = 55.3 × 25 = 1382.5",
    r"So, ans in two significant digit = \(14 \times 10^2\)"))

q(41, "Mechanical Properties of Solids",
  p("Given below are two statement : One is labelled as Assertion (A) and the other is labelled as Reason (R)",
    "<b>Assertion (A) :</b> The stretching of a spring is determined by the shear modulus of the material of the spring.",
    "<b>Reason :</b> A coil spring of copper has more tensile strength than a steel spring of same dimensions.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("(A) is true but (R) is false", "(A) is false but (R) is true",
       "Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "Both (A) and (R) are true and (R) is not the correct explanation of (A)"),
  ["A"],
  None)

q(42, "Moving Charges and Magnetism",
  p("From Ampere's Circuital law for a long straight wire of circular cross-section carrying a steady current, the variation of magnetic field in the inside and outside region of the wire is :"),
  opts("A linearly increasing function of distance r upto the boundary of the wire and then decreasing one with 1/r dependence for the outside region.",
       "a linearly decreasing function of distance upto the boundary of the wire and then a linearly increasing one for the outside region.",
       "uniform and remains constant for both the regions.",
       "a linearly increasing function of distance upto the boundary of the wire and then linearly decreasing for the outside region."),
  ["A"],
  p(img(42, 14, (165, 145, 310, 425), "a long cylindrical wire with its axis marked by an upward arrow"),
    r"\(B_{in} = \frac{\mu_0 I r}{2\pi R^2}\)",
    r"\(B_{in} \propto r\)",
    r"\(B_{out} = \frac{\mu_0 i}{2\pi r}\)",
    r"\(B_{out} \propto \frac{1}{r}\)"))

at(14)

q(43, "Oscillations",
  p("Two pendulums of length 121 cm and 100 cm start vibrating in phase. At some instant, the two are at their mean position in the same phase. The minimum number of vibrations of the shorter pendulum after which the two are again in phase at the mean position is :"),
  opts("10", "8", "11", "9"),
  ["C"],
  p("Length of 1<sup>st</sup> pendulum = 121",
    "Length of 2<sup>nd</sup> pendulum = 100",
    r"\(T \propto \sqrt{\ell}\)",
    r"So \(\frac{T_2}{T_1} = \sqrt{\frac{\ell_2}{\ell_1}} = \sqrt{\frac{100}{121}} = \frac{10}{11}\)",
    r"\(T_1 : T_2 = 11 : 10\)"))

q(44, "Electric Charges and Fields",
  p("Two point charges - q and + q are placed at a distance of L, as shown in the figure.",
    img(44, 14, (460, 1205, 730, 1280), "a charge -q and a charge +q separated by a distance L"),
    "The magnitude of electric field intensity at a distance R (R ≫ L) varies as :"),
  opts(r"\(1/R^4\)", r"\(1/R^6\)", r"\(1/R^2\)", r"\(1/R^3\)"),
  ["D"],
  p("Electric field due to dipole",
    r"\(E = \frac{2KP}{R^3}\)",
    r"\(E \propto \frac{1}{R^3}\)"))

at(15)

q(45, "Alternating Current",
  p(r"A series LCR circuit with inductance 10 H, capacitance 10 \(\mu\)F, resistance 50\(\Omega\) is connected to an ac source of voltage, V = 200 sin(100t) volt. If the resonant frequency of the LCR circuit is \(\nu_0\) and the frequency of the ac source is \(\nu\), then :"),
  opts(r"\(\nu_0 = \frac{50}{\pi}\) Hz, \(\nu = 50\) Hz",
       r"\(\nu = 100\) Hz ; \(\nu_0 = \frac{100}{\pi}\) Hz",
       r"\(\nu_0 = \nu = 50\) Hz",
       r"\(\nu_0 = \nu = \frac{50}{\pi}\) Hz"),
  ["D"],
  p(img(45, 15, (175, 670, 480, 860), "series circuit of a 10 H inductor, 10 microfarad capacitor and 50 ohm resistor with an ac source V = 200 sin(100t)"),
    r"Resonant freq. \(\nu_0 = \frac{1}{2\pi\sqrt{LC}} = \frac{1}{2\pi\sqrt{10 \times 10 \times 10^{-6}}}\)",
    r"\(\nu_0 = \frac{100}{2\pi} = \frac{50}{\pi}\)",
    r"Given \(\omega = 100\)",
    r"\(2\pi\nu = 100 \Rightarrow \nu = 100/2\pi = 50/\pi\)"))

q(46, "Nuclei",
  p("A nucleus of mass number 189 splits into two nuclei having mass number 125 and 64. The ratio of radius of two daughter nuclei respectively is :"),
  opts("5 : 4", "25 : 16", "1 : 1", "4 : 5"),
  ["A"],
  p(r"\(r = r_0 A^{1/3}\)",
    r"\(r_1 : r_2 = A_1^{1/3} : A_2^{1/3} = 125^{1/3} : 64^{1/3} = 5 : 4\)"))

at(16)

q(47, "Motion in a Plane",
  p(r"A ball is projected with a velocity 10 ms<sup>-1</sup>, at an angle of \(60^\circ\) with the vertical direction. Its speed at the highest point of its trajectory will be :"),
  opts(r"5 ms<sup>-1</sup>", r"10 ms<sup>-1</sup>", "Zero", r"\(5\sqrt{3}\) ms<sup>-1</sup>"),
  ["D"],
  p(r"Speed at highest point = \(V\cos\theta\), \(\theta\) = Projection angle from horizontal direction",
    r"\(= 10\cos 30^\circ = 5\sqrt{3}\) m/s"))

q(48, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The truth table for the given logic circuit is",
    img(48, 16, (170, 340, 620, 505), "logic circuit: A goes to the first input of an upper NAND gate and through a NOT gate to the first input of a lower NAND gate; B goes to the second input of both NAND gates; the two NAND outputs feed an AND gate with output C")),
  opts(img(48, 16, (170, 545, 300, 640), "option 1: truth table A B C: 00 1, 01 0, 10 1, 11 0"),
       img(48, 16, (385, 545, 510, 640), "option 2: truth table A B C: 00 0, 01 1, 10 0, 11 1"),
       img(48, 16, (600, 545, 725, 640), "option 3: truth table A B C: 00 0, 01 1, 10 1, 11 0"),
       img(48, 16, (815, 545, 940, 640), "option 4: truth table A B C: 00 1, 01 0, 10 0, 11 1")),
  ["A"],
  None)

q(49, "Ray Optics and Optical Instruments",
  p(r"Two transparent media A and B are separated by a plane boundary. The speed of light in those media are \(1.5 \times 10^8\) m/s and \(2.0 \times 10^8\) m/s, respectively. The critical angel for the ray of light for these two media is :"),
  opts(r"\(\tan^{-1}(0.500)\)", r"\(\tan^{-1}(0.750)\)", r"\(\sin^{-1}(0.500)\)", r"\(\sin^{-1}(0.750)\)"),
  ["D"],
  p(r"\(\sin\theta_c = \frac{\mu_2}{\mu_1} = \frac{v_1}{v_2} = \frac{1.5 \times 10^8}{2 \times 10^8} = \frac{3}{4} = 0.75\)",
    r"\(\theta_C = \sin^{-1}(0.75)\)"))

q(50, "Electromagnetic Induction",
  p(r"A big circular coil of 1000 turns and average radius 10 m is rotating about its horizontal diameter at 2 rad s<sup>-1</sup>. If the vertical component of earth's magnetic field at that place is \(2 \times 10^{-5}\) T and electrical resistance of the coil is 12.56 \(\Omega\), then the maximum induced current in the coil will be :"),
  opts("1 A", "2 A", "0.25 A", "1.5 A"),
  ["A"],
  p(r"\(E = NBA\omega\sin\omega t \Rightarrow E_{max} = NBA\omega\)",
    r"\(I_{max} = \frac{E_{max}}{R} = \frac{NBA\omega}{R} = \frac{1000 \times 2 \times 10^{-5} \times \pi \cdot 10^2 \times 2}{12.56}\)",
    r"\(= \frac{4\pi}{12.56} = \frac{4 \times 3.14}{12.56} = 1\) A"))

paper.save()
