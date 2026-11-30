"""JEE Advanced 2016 Paper 1, Physics (Q1 - Q18 as printed), from the official paper."""
from transcribe.kit import Paper, opts, p
paper = Paper("2016-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Dual Nature of Radiation and Matter",
  p(r"In a historical experiment to determine Planck's constant, a metal surface was irradiated with light of different wavelengths. The emitted photoelectron energies were measured by applying a stopping potential. The relevant data for the wavelength (\(\lambda\)) of incident light and the corresponding stopping potential (\(V_0\)) are given below :",
    img(1, 1, (330, 625, 610, 775), "table of wavelength in micrometres and stopping potential in volts: 0.3 and 2.0, 0.4 and 1.0, 0.5 and 0.4"),
    r"Given that \(c = 3\times10^{8}\ \text{m s}^{-1}\) and \(e = 1.6\times10^{-19}\ \text{C}\), Planck's constant (in units of J s) found from such an experiment is"),
  opts(r"\(6.0\times10^{-34}\)", r"\(6.4\times10^{-34}\)", r"\(6.6\times10^{-34}\)", r"\(6.8\times10^{-34}\)"),
  ["B"], None)

at(2)

q(2, "System of Particles and Rotational Motion",
  p(r"A uniform wooden stick of mass 1.6 kg and length \(l\) rests in an inclined manner on a smooth, vertical wall of height \(h (\lt l)\) such that a small portion of the stick extends beyond the wall. The reaction force of the wall on the stick is perpendicular to the stick. The stick makes an angle of \(30^\circ\) with the wall and the bottom of the stick is on a rough floor. The reaction of the wall on the stick is equal in magnitude to the reaction of the floor on the stick. The ratio \(h/l\) and the frictional force \(f\) at the bottom of the stick are",
    r"(\(g = 10\ \text{m s}^{-2}\))"),
  opts(r"\(\frac{h}{l}=\frac{\sqrt3}{16},\ f=\frac{16\sqrt3}{3}\) N",
       r"\(\frac{h}{l}=\frac{3}{16},\ f=\frac{16\sqrt3}{3}\) N",
       r"\(\frac{h}{l}=\frac{3\sqrt3}{16},\ f=\frac{8\sqrt3}{3}\) N",
       r"\(\frac{h}{l}=\frac{3\sqrt3}{16},\ f=\frac{16\sqrt3}{3}\) N"),
  ["D"], None)

q(3, "Thermal Properties of Matter",
  p(r"A water cooler of storage capacity 120 litres can cool water at a constant rate of \(P\) watts. In a closed circulation system (as shown schematically in the figure), the water from the cooler is used to cool an external device that generates constantly 3 kW of heat (thermal load). The temperature of water fed into the device cannot exceed \(30\ ^\circ\)C and the entire stored 120 litres of water is initially cooled to \(10\ ^\circ\)C. The entire system is thermally insulated. The minimum value of \(P\) (in watts) for which the device can be operated for 3 hours is",
    img(3, 2, (440, 680, 780, 850), "a water cooler on the left connected by two pipes to a device on the right containing a heating coil; hot water flows from the device to the cooler and cold water flows from the cooler to the device"),
    r"(Specific heat of water is 4.2 kJ kg<sup>&minus;1</sup> K<sup>&minus;1</sup> and the density of water is 1000 kg m<sup>&minus;3</sup>)"),
  opts("1600", "2067", "2533", "3933"),
  ["B"], None)

at(3)

q(4, "Ray Optics and Optical Instruments",
  p(r"A parallel beam of light is incident from air at an angle \(\alpha\) on the side PQ of a right angled triangular prism of refractive index \(n=\sqrt2\). Light undergoes total internal reflection in the prism at the face PR when \(\alpha\) has a minimum value of \(45^\circ\). The angle \(\theta\) of the prism is",
    img(4, 3, (500, 215, 700, 405), "right angled triangular prism PQR of refractive index root 2 with the right angle at Q and angle theta at P; a ray strikes face PQ at angle alpha to the horizontal dashed line")),
  opts(r"\(15^\circ\)", r"\(22.5^\circ\)", r"\(30^\circ\)", r"\(45^\circ\)"),
  ["A"], None)

at(4)

q(5, "Current Electricity",
  p(r"An infinite line charge of uniform electric charge density \(\lambda\) lies along the axis of an electrically conducting infinite cylindrical shell of radius \(R\). At time \(t=0\), the space inside the cylinder is filled with a material of permittivity \(\varepsilon\) and electrical conductivity \(\sigma\). The electrical conduction in the material follows Ohm's law. Which one of the following graphs best describes the subsequent variation of the magnitude of current density \(j(t)\) at any point in the material?"),
  opts(img(5, 4, (245, 270, 520, 465), "graph of j(t) against t falling linearly from a positive value at t=0 to zero"),
       img(5, 4, (690, 270, 940, 465), "graph of j(t) against t starting flat and then falling in an S shape to zero"),
       img(5, 4, (245, 550, 520, 745), "graph of j(t) against t decaying exponentially from a positive value to zero"),
       img(5, 4, (690, 550, 940, 745), "graph of j(t) against t decaying from a positive value to a non-zero constant level shown by a dotted line")),
  ["C"], None)

at(5)

q(6, "Atoms",
  p(r"Highly excited states for hydrogen-like atoms (also called Rydberg states) with nuclear charge \(Ze\) are defined by their principal quantum number \(n\), where \(n\gg1\). Which of the following statement(s) is(are) true?"),
  opts(r"Relative change in the radii of two consecutive orbitals does not depend on \(Z\)",
       r"Relative change in the radii of two consecutive orbitals varies as \(1/n\)",
       r"Relative change in the energy of two consecutive orbitals varies as \(1/n^3\)",
       r"Relative change in the angular momenta of two consecutive orbitals varies as \(1/n\)"),
  ["A", "B", "D"], None, multi=True)

at(6)

q(7, "Waves",
  p(r"Two loudspeakers \(M\) and \(N\) are located 20 m apart and emit sound at frequencies 118 Hz and 121 Hz, respectively. A car is initially at a point \(P\), 1800 m away from the midpoint \(Q\) of the line \(MN\) and moves towards \(Q\) constantly at 60 km/hr along the perpendicular bisector of \(MN\). It crosses \(Q\) and eventually reaches a point \(R\), 1800 m away from \(Q\). Let \(\nu(t)\) represent the beat frequency measured by a person sitting in the car at time \(t\). Let \(\nu_P\), \(\nu_Q\) and \(\nu_R\) be the beat frequencies measured at locations \(P\), \(Q\) and \(R\), respectively. The speed of sound in air is 330 m s<sup>&minus;1</sup>. Which of the following statement(s) is(are) true regarding the sound heard by the person?"),
  opts(r"\(\nu_P + \nu_R = 2\nu_Q\)",
       r"The rate of change in beat frequency is maximum when the car passes through \(Q\)",
       "The plot below represents schematically the variation of beat frequency with time<br>" +
         img(7, 6, (440, 470, 780, 680), "graph of beat frequency against time, starting high at P, falling steeply through the dotted level nu_Q at Q and levelling off low at R"),
       "The plot below represents schematically the variation of beat frequency with time<br>" +
         img(7, 6, (440, 745, 780, 950), "graph of beat frequency against time, falling quickly from P, nearly flat through the dotted level nu_Q at Q and then falling steeply towards R")),
  ["A", "B", "C"], None, multi=True)

at(7)

q(8, "Thermal Properties of Matter",
  p(r"An incandescent bulb has a thin filament of tungsten that is heated to high temperature by passing an electric current. The hot filament emits black-body radiation. The filament is observed to break up at random locations after a sufficiently long time of operation due to non-uniform evaporation of tungsten from the filament. If the bulb is powered at constant voltage, which of the following statement(s) is(are) true?"),
  opts("The temperature distribution over the filament is uniform",
       "The resistance over small sections of the filament decreases with time",
       "The filament emits more light at higher band of frequencies before it breaks up",
       "The filament consumes less electrical power towards the end of the life of the bulb"),
  ["C", "D"], None, multi=True)

q(9, "Ray Optics and Optical Instruments",
  p(r"A plano-convex lens is made of a material of refractive index \(n\). When a small object is placed 30 cm away in front of the curved surface of the lens, an image of double the size of the object is produced. Due to reflection from the convex surface of the lens, another faint image is observed at a distance of 10 cm away from the lens. Which of the following statement(s) is(are) true?"),
  opts("The refractive index of the lens is 2.5",
       "The radius of curvature of the convex surface is 45 cm",
       "The faint image is erect and real",
       "The focal length of the lens is 20 cm"),
  ["A", "D"], None, multi=True)

at(8)

q(10, "Units and Measurement",
  p(r"A length-scale (\(l\)) depends on the permittivity (\(\varepsilon\)) of a dielectric material, Boltzmann constant (\(k_B\)), the absolute temperature (\(T\)), the number per unit volume (\(n\)) of certain charged particles, and the charge (\(q\)) carried by each of the particles. Which of the following expression(s) for \(l\) is(are) dimensionally correct?"),
  opts(r"\(l=\sqrt{\left(\frac{nq^2}{\varepsilon k_B T}\right)}\)",
       r"\(l=\sqrt{\left(\frac{\varepsilon k_B T}{nq^2}\right)}\)",
       r"\(l=\sqrt{\left(\frac{q^2}{\varepsilon n^{2/3} k_B T}\right)}\)",
       r"\(l=\sqrt{\left(\frac{q^2}{\varepsilon n^{1/3} k_B T}\right)}\)"),
  ["B", "D"], None, multi=True)

at(9)

q(11, "Electromagnetic Induction",
  p(r"A conducting loop in the shape of a right angled isosceles triangle of height 10 cm is kept such that the \(90^\circ\) vertex is very close to an infinitely long conducting wire (see the figure). The wire is electrically insulated from the loop. The hypotenuse of the triangle is parallel to the wire. The current in the triangular loop is in counterclockwise direction and increased at a constant rate of 10 A s<sup>&minus;1</sup>. Which of the following statement(s) is(are) true?",
    img(11, 9, (320, 250, 990, 380), "a long horizontal wire with a right angled isosceles triangular loop below it, its right-angle vertex touching the wire and its hypotenuse parallel to the wire, 10 cm below the wire")),
  opts(r"The magnitude of induced emf in the wire is \(\left(\frac{\mu_0}{\pi}\right)\) volt",
       r"If the loop is rotated at a constant angular speed about the wire, an additional emf of \(\left(\frac{\mu_0}{\pi}\right)\) volt is induced in the wire",
       "The induced current in the wire is in opposite direction to the current along the hypotenuse",
       "There is a repulsive force between the wire and the loop"),
  ["A", "D"], None, multi=True)

at(10)

q(12, "System of Particles and Rotational Motion",
  p(r"The position vector \(\vec r\) of a particle of mass \(m\) is given by the following equation",
    r"\[\vec r(t)=\alpha t^3\,\hat i+\beta t^2\,\hat j,\]",
    r"where \(\alpha = 10/3\ \text{m s}^{-3}\), \(\beta = 5\ \text{m s}^{-2}\) and \(m = 0.1\) kg. At \(t = 1\) s, which of the following statement(s) is(are) true about the particle?"),
  opts(r"The velocity \(\vec v\) is given by \(\vec v=(10\hat i+10\hat j)\ \text{m s}^{-1}\)",
       r"The angular momentum \(\vec L\) with respect to the origin is given by \(\vec L=-(5/3)\hat k\ \text{N m s}\)",
       r"The force \(\vec F\) is given by \(\vec F=(\hat i+2\hat j)\ \text{N}\)",
       r"The torque \(\vec\tau\) with respect to the origin is given by \(\vec\tau=-(20/3)\hat k\ \text{N m}\)"),
  ["A", "B", "D"], None, multi=True)

at(11)

q(13, "Ray Optics and Optical Instruments",
  p(r"A transparent slab of thickness \(d\) has a refractive index \(n(z)\) that increases with \(z\). Here \(z\) is the vertical distance inside the slab, measured from the top. The slab is placed between two media with uniform refractive indices \(n_1\) and \(n_2 (\gt n_1)\), as shown in the figure. A ray of light is incident with angle \(\theta_i\) from medium 1 and emerges in medium 2 with refraction angle \(\theta_f\) with a lateral displacement \(l\).",
    img(13, 11, (440, 280, 800, 540), "a slab of thickness d with refractive index n(z) between medium 1 (n1 constant) above and medium 2 (n2 constant) below; a ray enters from medium 1 at angle theta_i and leaves into medium 2 at angle theta_f, displaced sideways by l"),
    "Which of the following statement(s) is(are) true?"),
  opts(r"\(n_1\sin\theta_i = n_2\sin\theta_f\)",
       r"\(n_1\sin\theta_i = (n_2-n_1)\sin\theta_f\)",
       r"\(l\) is independent of \(n_2\)",
       r"\(l\) is dependent on \(n(z)\)"),
  ["A", "C", "D"], None, multi=True)

at(12)

q(14, "Thermal Properties of Matter",
  p(r"A metal is heated in a furnace where a sensor is kept above the metal surface to read the power radiated (\(P\)) by the metal. The sensor has a scale that displays \(\log_2(P/P_0)\), where \(P_0\) is a constant. When the metal surface is at a temperature of \(487\ ^\circ\)C, the sensor shows a value 1. Assume that the emissivity of the metallic surface remains constant. What is the value displayed by the sensor when the temperature of the metal surface is raised to \(2767\ ^\circ\)C?"),
  [], {"value": 9, "tolerance": 0}, None)

q(15, "Nuclei",
  p(r"The isotope \(^{12}_{5}\mathrm{B}\) having a mass 12.014 u undergoes \(\beta\)-decay to \(^{12}_{6}\mathrm{C}\). \(^{12}_{6}\mathrm{C}\) has an excited state of the nucleus (\(^{12}_{6}\mathrm{C}^{*}\)) at 4.041 MeV above its ground state. If \(^{12}_{5}\mathrm{B}\) decays to \(^{12}_{6}\mathrm{C}^{*}\), the maximum kinetic energy of the \(\beta\)-particle in units of MeV is",
    r"(1 u = 931.5 MeV/\(c^2\), where \(c\) is the speed of light in vacuum)."),
  [], {"value": 8.5, "tolerance": 0.5}, None,
  note="The official answer is printed as '(8) OR (9)'; stored as the range 8 to 9.")

at(13)

q(16, "Atoms",
  p(r"A hydrogen atom in its ground state is irradiated by light of wavelength 970 \(\mathrm{\AA}\). Taking \(hc/e = 1.237\times10^{-6}\) eV m and the ground state energy of hydrogen atom as \(-13.6\) eV, the number of lines present in the emission spectrum is"),
  [], {"value": 6, "tolerance": 0}, None)

q(17, "Mechanical Properties of Fluids",
  p(r"Consider two solid spheres P and Q each of density 8 gm cm<sup>&minus;3</sup> and diameters 1 cm and 0.5 cm, respectively. Sphere P is dropped into a liquid of density 0.8 gm cm<sup>&minus;3</sup> and viscosity \(\eta = 3\) poiseulles. Sphere Q is dropped into a liquid of density 1.6 gm cm<sup>&minus;3</sup> and viscosity \(\eta = 2\) poiseulles. The ratio of the terminal velocities of P and Q is"),
  [], {"value": 3, "tolerance": 0}, None)

q(18, "Electromagnetic Induction",
  p(r"Two inductors \(L_1\) (inductance 1 mH, internal resistance 3 \(\Omega\)) and \(L_2\) (inductance 2 mH, internal resistance 4 \(\Omega\)), and a resistor \(R\) (resistance 12 \(\Omega\)) are all connected in parallel across a 5 V battery. The circuit is switched on at time \(t=0\). The ratio of the maximum to the minimum current (\(I_{\max}/I_{\min}\)) drawn from the battery is"),
  [], {"value": 8, "tolerance": 0}, None)

paper.save()
