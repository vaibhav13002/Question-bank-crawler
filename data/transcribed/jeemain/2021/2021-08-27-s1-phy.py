"""27 Aug 2021 Shift 1, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-27-s1-phy")
q, img, at = paper.q, paper.img, paper.at

NUM = "The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here."

at(2)

q(1, "Mechanical Properties of Fluids",
  p(r"In Millikan's oil drop experiment, what is viscous force acting on an uncharged drop of radius \(2 \times 10^{-5}\) m and density \(1.2 \times 10^3\) kgm<sup>&minus;3</sup> ? Take viscosity of liquid = \(1.8 \times 10^{-5}\) Nsm<sup>&minus;2</sup>. (Neglect buoyancy due to air)."),
  opts(r"\(5.8 \times 10^{-10}\) N", r"\(1.8 \times 10^{-10}\) N", r"\(3.8 \times 10^{-11}\) N", r"\(3.9 \times 10^{-10}\) N"),
  ["D"],
  p(r"viscous force = weight",
    r"\(= mg = \rho \times \left(\frac{4}{3}\pi r^3\right) \times g = 3.9 \times 10^{-10}\) N"))

q(2, "Units and Measurement",
  p(r"A huge circular arc of length 4.4 ly subtends an angle 4s at the centre of circle. How long it would take for a body to complete 4 revolution if its speed is 8 AU per second ?",
    r"Given : 1 ly = \(9.46 \times 10^{15}\) m",
    r"1 AU = \(1.5 \times 10^{11}\) m"),
  opts(r"\(4.1 \times 10^8\) s", r"\(4.5 \times 10^{10}\) s", r"\(7.2 \times 10^8\) s", r"\(3.5 \times 10^6\) s"),
  ["B"],
  p(img(2, 2, (195, 900, 425, 1060), "a circular sector with centre angle theta between two radii of length R and an arc of length l"),
    r"\(\ell = 4.4\) ly \(= 4.4 \times 9.46 \times 10^{15}\)",
    r"length of Arc \(= \ell = R\theta\)",
    r"\(4.4 \times 9.46 \times 10^{15} = R\theta\)",
    r"\(\theta = 4S = 4 \times 4.843 \times 10^{-6} = 1.94 \times 10^{-5}\) rad",
    r"\(4.4 \times 9.46 \times 10^{15} = R \times 1.94 \times 10^{-5}\)",
    r"\(R = 2.1455 \times 10^{21}\) meter",
    r"Speed = 8 Au = \(8 \times 1.5 \times 10^{11}\) m/s = \(12 \times 10^{11}\) m/s",
    r"4 revolution means distance = \(4 \times 2\pi R\) metre",
    r"time = \(\frac{\text{distance}}{\text{speed}} = \frac{4 \times 2\pi R}{12 \times 10^{11}}\); time = \(\frac{8 \times 3.14 \times 2.1455 \times 10^{21}}{12 \times 10^{11}} \Rightarrow 4.5 \times 10^{10}\) sec"))

at(3)

q(3, "Units and Measurement",
  p("Which of the following is not a dimensionless quantity ?"),
  opts(r"Permeability of free space (\(\mu_0\))", r"Relative magnetic permeability (\(\mu_r\))", "Power factor", "Quality factor"),
  ["A"],
  None)

q(4, "Oscillations",
  p("The variation of displacement with time of a particle executing free simple harmonic motion is shown in the figure.",
    img(4, 3, (310, 694, 735, 826), "a displacement x against time t graph of a sine wave starting at the origin O, rising, crossing the axis at A, going negative, crossing at B, rising again and ending on the axis at C"),
    r"The potential energy U(x) versus time (t) plot of the particle is correctly shown in figure :"),
  opts(img(4, 3, (205, 905, 550, 1010), "U(x) against t: a series of downward-opening arcs below the axis, touching zero at A, B and C"),
       img(4, 3, (630, 905, 975, 1012), "U(x) against t: a sine-like wave alternating above and below the axis, starting positive, crossing the axis at A, B and C"),
       img(4, 3, (205, 1012, 550, 1122), "U(x) against t: a wave that goes below the axis only, in rounded troughs, with sharp points at A, B and C"),
       img(4, 3, (630, 1012, 975, 1122), "U(x) against t: a series of upward arcs above the axis, with sharp points touching zero at A, B and C")),
  ["D"],
  p(r"Considering \(\rightarrow\) Spring &ndash; mass system",
    r"\(x = x_0 \sin \omega t\)",
    r"P.E. \(= \frac{1}{2}kx^2 = \frac{1}{2}kx_0^2 \sin^2\omega t = c\ \sin^2\omega t\)",
    r"\(\Rightarrow\) PE \(= \left(\frac{1 - \cos 2\omega t}{2}\right)\)"))

at(4)

q(5, "Electric Charges and Fields",
  p(r"A uniformly charged disc of radius R having surface charge density \(\sigma\) is placed in the xy plane with its center at the origin. Find the electric field intensity along the z-axis at a distance Z from origin :"),
  opts(r"\(E = \frac{\sigma}{2\varepsilon_0}\left(\frac{1}{(Z^2 + R^2)}\right) + \frac{1}{Z^2}\)",
       r"\(E = \frac{2\varepsilon_0}{2\sigma}\left(\frac{1}{(Z^2 + R^2)} + Z\right)\)",
       r"\(E = \frac{\sigma}{2\varepsilon_0}\left(1 + \frac{Z}{(Z^2 + R^2)^{1/2}}\right)\)",
       r"\(E = \frac{\sigma}{2\varepsilon_0}\left(1 - \frac{Z}{(Z^2 + R^2)^{1/2}}\right)\)"),
  ["D"],
  p(r"The disc can be considered to be a collection of large number of concentric rings. Consider an element of the shape of rings of radius r and of width dr. Electric field due to this ring at P is",
    r"\(dE = \frac{K\sigma 2\pi r\,dr\,x}{(r^2 + x^2)^{3/2}}\)",
    r"Put, \(r^2 + x^2 = y^2\)",
    r"\(2r\,dr = 2y\,dy\)",
    r"\(\therefore\ dE = \frac{K\sigma 2\pi y\,dy\,x}{y^3} = 2K\sigma\pi\,x\,\frac{y\,dy}{y^3}\)",
    r"Electric field at P due to all rings is along the axis :",
    r"\(\therefore\ E = \int dE \Rightarrow E = 2K\sigma\pi x \int_x^{\sqrt{R^2 + x^2}} \frac{1}{y^2}dy = 2K\rho\pi x \left[-\frac{1}{y}\right]_x^{\sqrt{R^2 + x^2}}\)",
    r"\(= 2K\sigma\pi x\left[+\frac{1}{x} - \frac{1}{\sqrt{R^2 + x^2}}\right] = 2K\sigma\pi\left[1 - \frac{x}{\sqrt{R^2 + x^2}}\right] = \frac{\sigma}{2\varepsilon_0}\left[1 - \frac{x}{\sqrt{R^2 + x^2}}\right]\) along the axis"),
  note="The working prints \\(\\rho\\) in one step where it means \\(\\sigma\\); typed as printed. The answer is not affected.")

q(6, "Units and Measurement",
  p(r"If E and H represents the intensity of electric field and magnetising field respectively, then the unit of E/H will be :"),
  opts("newton", "mho", "ohm", "joule"),
  ["C"],
  p(r"\(\frac{E}{H} = \frac{F/q}{I/r} = \frac{Fr}{I^2 t}\) = Joule/(second-Ampere<sup>2</sup>)"))

at(5)

q(7, "Ray Optics and Optical Instruments",
  p("Find the distance of the image from object O, formed by the combination of lenses in the figure :",
    img(7, 5, (398, 195, 795, 418), "an object O on the axis, then three lenses in a row: a convex lens f = +10 cm at 30 cm from O, a concave lens f = -10 cm 5 cm further on, and a convex lens f = +30 cm a further 10 cm on")),
  opts("20 cm", "75 cm", "10 cm", "infinity"),
  ["B"],
  p(r"(1) Lens formula",
    r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\),",
    r"\(\frac{1}{v} - \frac{1}{-30} = \frac{1}{10}\)",
    r"\(\frac{1}{v} = \frac{1}{10} - \frac{1}{30}\); \(\frac{1}{v} = \frac{3 - 1}{30}\); v = 15 cm",
    r"(2) u = +10",
    r"\(\frac{1}{v} - \frac{1}{10} = \frac{1}{-10}\)",
    r"\(\frac{1}{v} = \frac{-1}{10} + \frac{1}{10}\) &nbsp; \(v = \infty\)",
    r"(3) V = + 30 cm (from third lens)"))

q(8, "Electrostatic Potential and Capacitance",
  p(r"Calculate the amount of charge on capacitor of 4 \(\mu\)F. The internal resistance of battery is 1\(\Omega\) :",
    img(8, 5, (455, 950, 740, 1160), "a circuit with a 4 microfarad capacitor in series with a 6 ohm resistor, followed by two 2 microfarad capacitors in parallel, in the top branch; a 5 V battery with the 1 ohm internal resistance in the middle branch; and a 4 ohm resistor in the bottom branch, all joined between the same two nodes")),
  opts("Zero", r"8 \(\mu\)C", r"16 \(\mu\)C", r"4 \(\mu\)C"),
  ["B"],
  p(img(8, 6, (165, 170, 470, 385), "the same circuit redrawn between nodes A and B: two 4 microfarad capacitors with charges +q and -q on their plates and the 6 ohm resistor between them at point C, the 5 V cell in series with 1 ohm, and the 4 ohm resistor"),
    r"Using \(i = \frac{5}{4 + 1} = 1\) A",
    r"\(\therefore V_{AB} = i \times 4 = 4\) V &nbsp;&nbsp; \(\therefore V_{AC} = V_{CB} = 2\) Volt",
    r"\(\therefore\) q on \(4\ \mu\)F \(= CV_{AC} = 8\ \mu\)C"))

at(6)

q(9, "Electromagnetic Induction",
  p("A bar magnet is passing through a conducting loop of radius R with velocity v. The radius of the bar magnet is such that it just passes through the loop. The induced e.m.f. in the loop can be represented by the approximate curve :",
    img(9, 6, (315, 690, 640, 860), "a loop of radius R on the left, and to its right a bar magnet of length l with its N pole at the left end and S pole at the right end, moving to the left with velocity v")),
  opts(img(9, 6, (203, 865, 590, 1100), "emf against t: a tall narrow positive pulse followed, after a time l/v, by a narrow negative pulse of similar size"),
       img(9, 6, (630, 865, 1010, 1100), "emf against t: two narrow positive pulses separated by a time l/v"),
       img(9, 6, (203, 1110, 590, 1360), "emf against t: two narrow negative pulses separated by a time l/v"),
       img(9, 6, (630, 1115, 1010, 1360), "emf against t: a narrow negative pulse followed, after a time l/v, by a taller narrow positive pulse")),
  ["D"],
  p(r"As Magnet is approaching toward the loop magnetic flux increases and Rate of increment of flux also increases so emf increases with time",
    r"When the N end reaches the loop, at this moment emf is maximum and negative.",
    r"Magnet is in middle of coil, at this moment emf is equal to zero.",
    r"Now again flux start changing however polarity of emf get reverse.",
    r"When the S end reaches the loop, at this moment emf is again maximum.",
    r"When the magnet has passed, emf again become zero.",
    r"The emf therefore has a negative pulse followed, after a time l/v, by a positive pulse, as in curve (4)."))

at(8)

q(10, "System of Particles and Rotational Motion",
  p(r"Moment of inertia of a square plate of side \(\ell\) about the axis passing through one of the corner and perpendicular to the plane of square plate is given by :"),
  opts(r"\(\frac{2}{3}M\ell^2\)", r"\(\frac{M\ell^2}{12}\)", r"\(\frac{M\ell^2}{6}\)", r"\(M\ell^2\)"),
  ["A"],
  p(img(10, 8, (180, 405, 390, 645), "a square plate of side l with the axis through its top-left corner Z, and the centre M of the plate joined to Z by a dashed diagonal"),
    r"\(I_Z = I_{cm} + M\left(\frac{\ell}{\sqrt{2}}\right)^2\)",
    r"\(= \frac{M\ell^2}{6} + \frac{M\ell^2}{2} = \frac{4M\ell^2}{6} = \frac{2M\ell^2}{3}\)"))

q(11, "Dual Nature of Radiation and Matter",
  p("In a photoelectric experiment, increasing the intensity of incident light :"),
  opts("Increases the number of photons incident and the K.E. of the ejected electrons remains unchanged.",
       "Increases the frequency of photons incident and the K.E. of the ejected electrons remains unchanged.",
       "Increases the number of photons incident and also increases the K.E. of the ejected electrons.",
       "Increases the frequency of photons incident and increases the K.E. of the ejected electrons."),
  ["A"],
  p(r"\(N = \frac{IA}{h\nu}\)"))

at(9)

q(12, "Moving Charges and Magnetism",
  p("Two ions of masses 4 amu and 16 amu have charges +2e and +3e respectively. These ions pass through the region of constant perpendicular magnetic field. The kinetic energy of both ions is same. Then :"),
  opts("No ion will be deflected", "lighter ion will be deflected less than heavier ion", "lighter ion will be deflected more than heavier ion", "both ions will be deflected equally."),
  ["C"],
  p(r"\(r = \frac{P}{qB} = \frac{\sqrt{2mk_e}}{qB}\)",
    r"\(r \propto \frac{\sqrt{m}}{q}\)",
    r"\(\frac{r_1}{r_2} = \frac{3}{4}\)",
    r"\(r_2 > r_1\)"))

q(13, "Thermal Properties of Matter",
  p(r"An ideal gas is expanding such that \(PT^3\) = constant. The coefficient of volume expansion of the gas is :"),
  opts(r"\(\frac{1}{T}\)", r"\(\frac{3}{T}\)", r"\(\frac{4}{T}\)", r"\(\frac{2}{T}\)"),
  ["C"],
  p(r"\(\gamma = \frac{1}{V}\frac{dV}{dt}\)",
    r"\(PT^3\) = constant",
    r"\(\frac{T}{V}T^3\) = Constant",
    r"\(T^4V^{-1} = C\)",
    r"\(V^{-1}(4T^3 dT) + T^4\left(\frac{-1}{V^2}dV\right) = 0\)",
    r"\(\frac{dV}{dT} = \frac{4T^3/V}{T^4/V^2} = \frac{4V}{T}\) &nbsp;&nbsp; \(\therefore \gamma = \frac{4}{T}\)"))

at(10)

q(14, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For a transistor in CE mode to be used as an amplifier, it must be operated in :"),
  opts("Cut-off region only", "The active region only", "Saturation region only", "Both cut-off and Saturation"),
  ["B"],
  None)

q(15, "Current Electricity",
  p(r"Five identical cells each of internal resistance 1\(\Omega\) and emf 5V are connected in series and in parallel with an external resistance 'R'. For what value of 'R', current in series and parallel combination will remain the same ?"),
  opts(r"10 \(\Omega\)", r"1 \(\Omega\)", r"25 \(\Omega\)", r"5 \(\Omega\)"),
  ["B"],
  p(img(15, 10, (165, 570, 790, 880), "two circuits: on the left five cells of emf and internal resistance (epsilon, r) in series with a resistance R carrying current i1; on the right five such cells in parallel with the resistance R carrying current i2"),
    r"\(i_1 = \frac{5\varepsilon}{R + 5r}\)",
    r"\(i_2 = \frac{\varepsilon}{R + \frac{r}{5}}\)",
    r"\(i_1 = i_2\)",
    r"\(\frac{5\varepsilon}{R + 5r} = \frac{\varepsilon}{R + \frac{r}{5}} \Rightarrow R = r = 1\ \Omega\)"))

q(16, "Nuclei",
  p(r"There are \(10^{10}\) radioactive nuclei in a given radioactive element. Its half&ndash;life time is 1 minute. How many nuclei will remain after 30 seconds ? (\(\sqrt{2} = 1.414\))"),
  opts(r"\(4 \times 10^{10}\)", r"\(7 \times 10^9\)", r"\(10^5\)", r"\(2 \times 10^{10}\)"),
  ["B"],
  p(r"\(N = N_0\, e^{-\frac{\ell n 2 \cdot t}{t_{1/2}}}\)",
    r"\(= 10^{10}e^{-0.35} = 7 \times 10^9\)"))

at(11)

q(17, "Laws of Motion",
  p(r"The resultant of these forces \(\overrightarrow{OP}, \overrightarrow{OQ}, \overrightarrow{OR}, \overrightarrow{OS}\) and \(\overrightarrow{OT}\) is approximately &hellip;&hellip;&hellip;N. [Take \(\sqrt{3} = 1.7\), \(\sqrt{2} = 1.4\), Given \(\hat{i}\) and \(\hat{j}\) unit vectors along x, y-axis]",
    img(17, 11, (395, 325, 795, 595), "five forces acting at the origin O: OP of 20 N at 30 degrees to the y axis on the right, OQ of 10 N at 30 degrees above the x axis, OR of 20 N at 45 degrees below the x axis on the right, OS of 15 N at 45 degrees below the negative x axis, and OT of 15 N at 60 degrees to the y axis on the left")),
  opts(r"\(9.25\hat{i} + 5\hat{j}\)", r"\(3\hat{i} + 15\hat{j}\)", r"\(-1.5\hat{i} - 15.5\hat{j}\)", r"\(2.5\hat{i} - 14.5\hat{j}\)"),
  ["A"],
  p(r"Resultant \((\vec{R}) = \hat{i}\,(10\cos 30^\circ + 20\cos 60^\circ - 15\cos 30^\circ - 15\cos 45^\circ + 20\cos 45^\circ)\)",
    r"\(+ \hat{j}\,(10\sin 30^\circ + 20\sin 60^\circ + 15\sin 30^\circ - 15\sin 45^\circ - 20\sin 45^\circ)\)",
    r"\(= 9.25\hat{i} + 5\hat{j}\)"))

q(18, "Electromagnetic Waves",
  p(r"Electric field in a plane electromagnetic wave is given by \(E = 50\sin(500x - 10 \times 10^{10}t)\) V/m. The velocity of electromagnetic wave in this medium is : (Given C = speed of light in vacuum)"),
  opts(r"\(\frac{2}{3}C\)", "C", r"\(\frac{C}{2}\)", r"\(\frac{3}{2}C\)"),
  ["A"],
  p(r"\(\omega = 10^{10}\)",
    r"k = 50",
    r"Speed \(= \frac{\omega}{k} = \frac{10^{10}}{50} = 2 \times 10^8 = \frac{2}{3}C\)"))

q(19, "Kinetic Theory",
  p(r"A balloon carries a total load of 185 kg at normal pressure and temperature of 27&deg;C. What load will the balloon carry on rising to a height at which the barometric pressure is 45 cm of Hg and the temperature is &minus;7&deg;C. Assuming the volume constant ?"),
  opts("214.15 kg", "219.07 kg", "181.46 kg", "123.54 kg"),
  ["D"],
  p(img(19, 12, (200, 190, 590, 560), "two free-body diagrams of a balloon lifting a load: at normal pressure and temperature the buoyant force F_B = rho_air g V upward and the load m with weight mg downward; at height the buoyant force F'_B = rho'_air g V upward and the load m' with weight m'g downward"),
    r"\(\rho_{air}\,gV = mg\)",
    r"\(\rho_{air}V = 185\) kg",
    r"\(\rho_{air}\,gV = m'g\)",
    r"\(\rho_{air}\left(\frac{P'}{P} \times \frac{T}{T'}\right)V = m'\)",
    r"\(185\left[\frac{45}{76} \times \frac{300}{266}\right] = m'\)",
    r"\(m' = 123.54\) kg"))

at(12)

q(20, "Ray Optics and Optical Instruments",
  p(r"An object is placed beyond the centre of curvature C of the given concave mirror. If the distance of the object is \(d_1\) from C and the distance of the image formed is \(d_2\) from C. The radius of curvature of this mirror is :"),
  opts(r"\(\frac{d_1 d_2}{d_1 + d_2}\)", r"\(\frac{2d_1 d_2}{d_1 + d_2}\)", r"\(\frac{d_1 d_2}{d_1 - d_2}\)", r"\(\frac{2d_1 d_2}{d_1 - d_2}\)"),
  ["D"],
  p(r"\(xy = f^2\)",
    r"\((f + d_1)(f - d_2) = f^2\)",
    r"\(f = \frac{d_1 d_2}{d_1 - d_2}\)",
    r"\(R_{oc} = 2f = \frac{2d_1 d_2}{d_1 - d_2}\)"))

at(13)

q(21, "Motion in a Straight Line",
  p(r"If the velocity of a body related to displacement x is given by \(v = \sqrt{5000 + 24x}\) m/s, then the acceleration of the body is &hellip;&hellip;&hellip; m/s<sup>2</sup>"),
  [], {"value": 12, "tolerance": 0},
  p(r"\(a = \frac{v\,dv}{dx}\)",
    r"\(v = \sqrt{5000 + 24x} \times \frac{1}{2\sqrt{5000 + 24x}} \times 24\)",
    r"\(a = 12\) m/s<sup>2</sup>"),
  note=NUM)

q(22, "Work, Energy and Power",
  p(r"Two persons A and B perform same amount of work is moving a body through a certain distance d with application of forces acting at angles 45&deg; and 60&deg; with the direction of displacement respectively. The ratio of force applied by person A to the force applied by person B is \(\frac{1}{\sqrt{x}}\). The value of x is _________"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(w_1 = w_2\)",
    r"\(F_1\,s\cos 45^\circ = F_2\,s\cos 60^\circ\)",
    r"\(\frac{F_1}{F_2} = \frac{1}{\sqrt{2}}\)",
    r"\(x = 2\)"),
  note=NUM)

q(23, "Electromagnetic Waves",
  p(r"A transmitting antenna has a height of 320 m and that of receiving antenna is 2000 m. The maximum distance between them for satisfactory communication in line of sight mode is 'd'. The value of 'd' is______ km."),
  [], {"value": 224, "tolerance": 0},
  p(r"Range \(= \sqrt{2Rh_1} + \sqrt{2Rh_2} = \sqrt{2 \times 6400 \times 320} + \sqrt{2 \times 6400 \times 2000} \approx 224\) km"),
  note=NUM + " The working puts the heights in metres with R = 6400 km, which does not give 224 km (the heights must be 0.32 km and 2 km); typed as printed. The answer is not affected.")

at(14)

q(24, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A circuit is arranged as shown in figure. The output voltage \(V_0\) is equal to ____V.",
    img(24, 14, (410, 195, 780, 400), "two diodes D1 and D2 in parallel with opposite orientations feeding a node that connects through a resistor R to the base of a transistor, with a resistor R from the node to a 5 V source and ground; the collector is joined through a resistor R to a 5 V source and the output V0 is taken from the collector")),
  [], {"value": 5, "tolerance": 0},
  p(img(24, 14, (155, 480, 550, 690), "the same circuit with the potentials marked as 0 at the diode terminals, the base resistor node, and the emitter"),
    r"Diodes are forward biased, so they act as wire so input current is 0 as input source is short circuited",
    r"output current is also zero, as input current is zero",
    r"Now, output voltage = 5V"),
  note=NUM)

q(25, "Waves",
  p(r"Two cars X and Y are approaching each other with velocities 36 km/h and 72 km/h respectively. The frequency of a whistle sound as emitted by a passenger in car X, heard by the passenger in car Y is 1320 Hz. If the velocity of sound in air is 340 m/s, the actual frequency of the whistle sound produced is _______Hz."),
  [], {"value": 1210, "tolerance": 0},
  p(r"A &rarr; &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &larr; B",
    r"\(V_S = 36\) km/hr = 10 m/s &nbsp;&nbsp;&nbsp; \(V_0 = 72\) km/hr = 20 m/s",
    r"\(f' = f_0\left(\frac{V + V_0}{V - V_S}\right)\)",
    r"\(f' = 1320\left(\frac{340 + 20}{340 - 10}\right) = 1320 \times \frac{36}{35} = 1210\) Hz"),
  note=NUM + " The working puts the observed frequency 1320 Hz on the left-hand side of the formula and then evaluates it as 1320 x 36/35, which is not 1210; the printed answer 1210 Hz is correct (1320 x 330/360). The working is typed as printed.")

at(15)

q(26, "Thermal Properties of Matter",
  p(r"A rod CD of thermal resistance 10.0 KW<sup>&minus;1</sup> is joined at the middle of an identical rod AB as shown in figure. The end A, B and D are maintained at 200&deg;C, 100&deg;C and 125&deg;C respectively. The heat current in CD is P watt. The value of P is _______",
    img(26, 15, (385, 345, 712, 565), "a T-shaped arrangement: a horizontal rod AB with end A at 200 degrees C on the left and end B at 100 degrees C on the right, and a vertical rod CD joined to the middle C of AB with its lower end D at 125 degrees C")),
  [], {"value": 2, "tolerance": 0},
  p(img(26, 15, (170, 640, 640, 880), "the equivalent network of three resistances meeting at the junction at temperature t degrees C, with one end at 200 degrees C, one at 125 degrees C and one at 100 degrees C"),
    r"\(Q_{BD} + Q_{AD} = Q_{DC}\)",
    r"\(\frac{KA(200 - t)}{\ell/2} + \frac{KA(125 - t)}{\ell} = \frac{(t - 100)KA}{\ell/2}\)",
    r"\(400 - 2t + 125 - t = 2t - 200\)",
    r"\(725 = 5t\)",
    r"\(t = 145^\circ\)C",
    r"\(Q_{AD} = \frac{KA(125 - 145)}{\ell} = \left|-\frac{20}{\ell/KA}\right| = \left|-\frac{20}{10}\right|\) W = 2W"),
  note=NUM + " The working labels the three ends differently from the question (B at 200 degrees C, A at 125 degrees C, C at 100 degrees C); typed as printed. The answer is not affected.")

at(16)

q(27, "Gravitation",
  p(r"A body of mass (2M) splits into four masses [m, M&minus;m, m, M&minus;m] which are rearranged to form a square as shown in the figure. The ratio of M/m for which, the gravitational potential energy of the system becomes maximum is x : 1. The value of x is ____________",
    img(27, 16, (482, 285, 712, 510), "a square of side d with masses m at the top left, M-m at the top right, M-m at the bottom left and m at the bottom right")),
  [], {"value": 2, "tolerance": 0},
  p(r"\(U = \frac{Gm^2}{a} + \frac{G(M - m)^2}{a} + \frac{2Gm(M - m)}{a} + \frac{2Gm(M - m)}{\sqrt{2}a}\)",
    r"For maxima or minima of potential energy \(\frac{dU}{dm} = 0\)",
    r"\(\frac{dU}{dm} = \frac{G}{a}\left(2m - 2(M - m) + (M - 2m)2 + \sqrt{2}(M - 2m)\right)\)",
    r"\((4m - 4m - 2\sqrt{2}m) + (-2M + 2M + \sqrt{2}M) = 0\); \(\sqrt{2}M = 2\sqrt{2}m\); \(\frac{M}{m} = 2\)"),
  note=NUM)

q(28, "Current Electricity",
  p(r"First, a set of n equal resistors of 10\(\Omega\) each are connected in series to a battery of emf 20V and internal resistance 10\(\Omega\). A current I is observed to flow. Then, the n resistors are connected in parallel to the same battery. It is observed that the current is increased 20 times, then the value of n is ______."),
  [], {"value": 20, "tolerance": 0},
  p(r"\(i_p = 20i_s\)",
    r"\(\frac{20}{\left(\frac{10}{n} + 10\right)} = 20\left(\frac{20}{10n + 10}\right) \Rightarrow \frac{20n}{10 + 10n} = 20\left(\frac{20}{10n + 10}\right)\)",
    r"\(n = 20\)"),
  note=NUM)

at(17)

q(29, "Alternating Current",
  p(r"The alternating current is given by \(i = \left\{\sqrt{42}\sin\left(\frac{2\pi}{T}t\right) + 10\right\}\) A. The r.m.s. value of this current is ________A."),
  [], {"value": 11, "tolerance": 0},
  p(r"\(i^2 = 42\sin^2\left(\frac{4t}{T}\right) + 100 + 2\sqrt{42}\sin\left(\frac{4t}{T}\right)\)",
    r"\(\langle i^2 \rangle = \frac{42}{2} + 100\); \(i_{rms} = \sqrt{\langle i^2 \rangle} = \sqrt{121} = 11\)"),
  note=NUM + " The working prints the arguments as 4t/T (and the cross term as 2 sqrt(42) sin), not 2 pi t/T; typed as printed. The answer is not affected.")

q(30, "Moving Charges and Magnetism",
  p(r"A uniform conducting wire of length is 24a, and resistance R is wound up as a current carrying coil in the shape of an equilateral triangle of side 'a' and then in the form of a square of side 'a'. The coil is connected to a voltage source \(V_0\). The ratio of magnetic moment of the coils in case of equilateral triangle to that for square is \(1 : \sqrt{y}\) where y is _______"),
  [], {"value": 3, "tolerance": 0},
  p(img(30, 17, (140, 820, 715, 1020), "a square coil of side a with several turns on the left, and an equilateral triangle coil of side a with several turns on the right"),
    r"\(4an_1 = 24a\) thus \(n_1 = 6\) turns",
    r"\(3an_2 = 24a \Rightarrow n_2 = 8\) turns",
    r"\(\frac{M_1}{M_2} = \frac{n_1 iA_1}{n_2 iA_2} = \frac{6 \times a^2}{8 \times a^2 \times \frac{\sqrt{3}}{4}} = \frac{\sqrt{3}}{1}\)",
    r"\(\frac{M_2}{M_1} = \frac{1}{\sqrt{3}} = \frac{1}{\sqrt{y}}\)",
    r"\(y = 3\)"),
  note=NUM)

paper.save()
