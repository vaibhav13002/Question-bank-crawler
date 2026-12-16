"""NEET (UG) 2021, code N2, Physics (Q1 - Q50 as printed, Section A and B), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-cn2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Ray Optics and Optical Instruments",
  p("A convex lens 'A' of focal length 20 cm and a concave lens 'B' of focal length 5 cm are kept along the same axis with a distance 'd' between them. If a parallel beam of light falling-on 'A' leaves 'B' as a parallel beam, then the distance 'd' in cm will be"),
  opts("15", "50", "30", "25"),
  ["A"],
  p(img(1, 2, (170, 690, 600, 945), "a parallel beam falling on a convex lens of f = 20 and a concave lens of f = 5 a distance d apart; the first lens forms an image I1 at 20 cm, which is at distance 20 - d from the concave lens"),
    "For L<sub>1</sub>",
    r"\(\frac{1}{v_1} - \frac{1}{\infty} = \frac{1}{20}\)",
    r"\(v_1 = +20\) cm",
    "For L<sub>2</sub>",
    r"\(\frac{1}{\infty} - \frac{1}{(20-d)} = \frac{1}{-5}\)",
    "d - 20 = -5",
    "d = 20 - 5 = 15 cm"))

q(2, "Electrostatic Potential and Capacitance",
  p("The equivalent capacitance of the combination shown in the figure is :",
    img(2, 3, (440, 190, 700, 360), "a capacitor C in the upper branch and a capacitor C in the lower branch, with a third capacitor C joining the middle of the two branches")),
  opts("2C", "C/2", "3C/2", "3C"),
  ["A"],
  p(img(2, 3, (170, 510, 540, 720), "the circuit redrawn with the middle capacitor between two points B at the same potential"),
    img(2, 3, (170, 725, 600, 900), "the two capacitors C in parallel between A and B, equal to 2C")))

q(3, "Ray Optics and Optical Instruments",
  p("Find the value of the angle of emergence from the prism. Refractive index of the glass is \\(\\sqrt{3}\\)",
    img(3, 3, (510, 985, 680, 1155), "a right-angled prism with a 60 degree angle at the base, a ray falling perpendicular to the hypotenuse face")),
  opts(r"\(30^\circ\)", r"\(45^\circ\)", r"\(90^\circ\)", r"\(60^\circ\)"),
  ["D"],
  p(img(3, 4, (170, 140, 450, 350), "the ray enters the prism undeviated, meets the vertical face at an angle of incidence i = 30 degrees and emerges at angle e"),
    r"\(\sqrt{3}\sin 30^\circ = 1 \cdot \sin e\)",
    r"\(\frac{\sqrt{3}}{2} = \sin e\); \(e = 60^\circ\)"))

at(4)

q(4, "Ray Optics and Optical Instruments",
  p("A lens of large focal length and large aperture is best suited as an objective of an astronomical telescope since:"),
  opts("a large aperture contributes to the quality and visibility of the images",
       "a large area of the objective ensures better light gathering power",
       "a large aperture provides a better resolution.",
       "All of the above"),
  ["D"],
  None)

q(5, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The electron concentration in an n-type semiconductor is the same as hole concentration in a p-type semiconductor. An external field (electric) is applied across each of them. Compare the currents in them:"),
  opts("current in p-type > current in n-type.",
       "current in n-type > current in p-type.",
       "No current will flow in p-type, current will only flow in n-type.",
       "current in n-type = current in p-type."),
  ["B"],
  p(r"\(I = neAV_d\)",
    r"\(V_d = \mu E\)",
    r"\(I = neA\mu E\)",
    r"\(\mu\) = mobility of charge carriers",
    r"\(\mu_{holes} < \mu_{free\ electron}\)",
    r"\(n_{holes} = n_{free\ electron}\)",
    r"\(I_{p\ type} < I_{n\ type}\)"))

at(5)

q(6, "Oscillations",
  p("A body is executing simple harmonic motion with frequency 'n', the frequency of its potential energy is:"),
  opts("2n", "3n", "4n", "n"),
  ["A"],
  p("Frequency of SHM = n",
    img(6, 5, (180, 585, 510, 830), "graphs of displacement x against t for one cycle of SHM and of potential energy PE against t, which completes two cycles in that time"),
    "frequency of PE = 2n",
    "1 cycle of SHM = 2 cycles of potential energy"))

q(7, "Electric Charges and Fields",
  p("A dipole is placed in an electric field as shown. In which direction will it move?",
    img(7, 5, (310, 950, 540, 1105), "a dipole +q, -q placed in a non-uniform electric field whose lines diverge to the left of the dipole and point to the right")),
  opts("towards the right as its potential energy will decrease.",
       "towards the left as its potential energy will decrease.",
       "towards the right as its potential energy will increase.",
       "towards the left as its potential energy will increase."),
  ["A"],
  p(img(7, 6, (190, 160, 420, 355), "the force qE on +q is larger than the force qE on -q, so the net force on the dipole points to the right")))

q(8, "Alternating Current",
  p(r"An inductor of inductance L, a capacitor of capacitance C and a resistor of resistance 'R' are connected in series to an ac source of potential difference 'V' volts as shown in figure. Potential difference across L, C and R is 40 V, 10 V and 40 V, respectively. The amplitude of current flowing through LCR series circuit is \(10\sqrt{2}\) A. The impedance of the circuit is:",
    img(8, 6, (485, 570, 780, 705), "an inductor, a capacitor and a resistor in series with an ac source, with potential differences 40 V, 10 V and 40 V across them")),
  opts(r"\(\frac{5}{\sqrt{2}}\ \Omega\)", r"\(4\ \Omega\)", r"\(5\ \Omega\)", r"\(4\sqrt{2}\ \Omega\)"),
  ["C"],
  p(r"\(V = \sqrt{V_R^2 + (V_L - V_C)^2} = \sqrt{40^2 + (40-10)^2}\)",
    r"\(= \sqrt{40^2 + 30^2}\) = 50 volt",
    r"\(z = \frac{V_{rms}}{I_{rms}} = \frac{50}{\left(\frac{10\sqrt{2}}{\sqrt{2}}\right)} = \frac{50}{10} = 5\ \Omega\)"),
  note="The paper prints option (3) as correct for the English question and option (1) for the Hindi one; Resonance's key gives (3), which is used. Hindi-version solution dropped.")

at(7)

q(9, "Units and Measurement",
  p("If E and G respectively denote energy and gravitational constant, then E/G has the dimensions of:"),
  opts(r"[M] [L<sup>-1</sup>] [T<sup>-1</sup>]", r"[M] [L<sup>0</sup>] [T<sup>0</sup>]",
       r"[M<sup>2</sup>] [L<sup>-2</sup>] [T<sup>-1</sup>]", r"[M<sup>2</sup>] [L<sup>-1</sup>] [T<sup>0</sup>]"),
  ["D"],
  p(r"\(\frac{E}{G} = \frac{F \cdot s}{\left(\frac{Fr^2}{m_1 m_2}\right)} = \frac{m_1 m_2 s}{r^2}\)",
    r"\(= \frac{M^2 L^1}{L^2} = M^2 L^{-1} T^0\)"))

q(10, "Electromagnetic Waves",
  p(r"For a plane electromagnetic wave propagating in x-direction, which one of the following combination gives the correct possible directions for electric field (E) and magnetic field (B) respectively?"),
  opts(r"\(-\hat{j}+\hat{k},\ -\hat{j}-\hat{k}\)", r"\(\hat{j}+\hat{k},\ -\hat{j}-\hat{k}\)",
       r"\(-\hat{j}+\hat{k},\ -\hat{j}+\hat{k}\)", r"\(\hat{j}+\hat{k},\ \hat{j}-\hat{k}\)"),
  ["A"],
  p(r"The wave travels along \(\vec{E} \times \vec{B}\) = \(\vec{V}\), which must point along +x.",
    r"(1): \(\vec{E} \times \vec{B} = (-\hat{j}+\hat{k}) \times (-\hat{j}-\hat{k}) = 2\hat{i}\)",
    r"(2) and (3): \(\vec{E}\) and \(\vec{B}\) are parallel or antiparallel, so \(\vec{E} \times \vec{B} = 0\)",
    r"(4): \(\vec{E} \times \vec{B} = -2\hat{i}\), along the -x direction"))

q(11, "Current Electricity",
  p("In a potentiometer circuit a cell of EMF 1.5 V gives balance point at 36 cm length of wire. If another cell of EMF 2.5 V replaces the first cell, then at what length of the wire, the balance point occurs?"),
  opts("21.6 cm", "64 cm", "62 cm", "60 cm"),
  ["D"],
  p(r"\(\ell\) = Balancing length",
    r"\(\frac{E_1}{\ell_1} = \frac{E_2}{\ell_2}\); \(\frac{1.5}{36} = \frac{2.5}{\ell_2}\) \(\Rightarrow\) \(\ell_2 = 36\left(\frac{2.5}{1.5}\right) = 36 \times \frac{5}{3} = 60\) cm"))

at(8)

q(12, "Motion in a Straight Line",
  p(r"A small block slides down on a smooth inclined plane, starting from rest at time t = 0. Let \(S_n\) be the distance travelled by the block in the interval t = n - 1 to t = n, Then, the ratio \(\frac{S_n}{S_{n+1}}\) is :"),
  opts(r"\(\frac{2n-1}{2n+1}\)", r"\(\frac{2n+1}{2n-1}\)", r"\(\frac{2n}{2n-1}\)", r"\(\frac{2n-1}{2n}\)"),
  ["A"],
  p(r"\(\frac{S_n}{S_{n+1}} = \frac{u + \frac{1}{2}a(2n-1)}{u + \frac{1}{2}a\{2(n+1)-1\}}\)",
    "u = 0 given",
    r"\(= \frac{\frac{1}{2}a(2n-1)}{\frac{1}{2}a(2n+1)} = \frac{2n-1}{2n+1}\)"))

q(13, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor has a uniform electric field 'E' in the space between the plates. If the distance between the plates is 'd' and the area of each plate is 'A', the energy stored in the capacitor is: (\(\varepsilon_0\) = permittivity of free space)"),
  opts(r"\(\varepsilon_0 EAd\)", r"\(\frac{1}{2}\varepsilon_0 E^2 Ad\)", r"\(\frac{E^2 Ad}{\varepsilon_0}\)", r"\(\frac{1}{2}\varepsilon_0 E^2\)"),
  ["B"],
  p(r"Energy density = \(\frac{1}{2}\varepsilon_0 E^2\)",
    r"\(= \frac{U}{\text{volume}} = \frac{1}{2}\varepsilon_0 E^2\)",
    r"\(\frac{U}{Ad} = \frac{1}{2}\varepsilon_0 E^2\)",
    r"\(U = \frac{1}{2}\varepsilon_0 E^2 Ad\)"))

at(9)

q(14, "Kinetic Theory",
  p("Match Column - I and Column - II and choose the correct match from the given choices."
    "<table><tr><th></th><th>Column - I</th><th></th><th>Column - II</th></tr>"
    "<tr><td>(A)</td><td>Root mean square speed of gas molecule</td><td>(P)</td><td>\\(\\frac{1}{3}nm\\bar{v}^2\\)</td></tr>"
    "<tr><td>(B)</td><td>Pressure exerted by ideal gas</td><td>(Q)</td><td>\\(\\sqrt{\\frac{3RT}{M}}\\)</td></tr>"
    "<tr><td>(C)</td><td>Average kinetic energy of a molecule</td><td>(R)</td><td>\\(\\frac{5}{2}RT\\)</td></tr>"
    "<tr><td>(D)</td><td>Total internal energy of 1 mole of a diatomic gas</td><td>(S)</td><td>\\(\\frac{3}{2}k_BT\\)</td></tr></table>"),
  opts("(A) - (Q), (B) - (R), (C) - (S), (D) - (P)", "(A) - (Q), (B) - (P), (C) - (S), (D) - (R)",
       "(A) - (R), (B) - (Q), (C) - (P), (D) - (S)", "(A) - (R), (B) - (P), (C) - (S), (D) - (Q)"),
  ["B"],
  p(r"Root mean square speed \(v_{rms} = \sqrt{\frac{3RT}{M}}\)",
    r"Pressure exerted by gas \(P = \frac{1}{3}(mn)v_{rms}^2\)",
    r"Average kinetic energy of molecule = \(\frac{3}{2}k_BT\)",
    r"Total internal energy of 1 mole of diatomic gas = \(\frac{5}{2}RT\)"))

q(15, "Mechanical Properties of Fluids",
  p("The velocity of a small ball of mass M and density d, when dropped in a container filled with glycerine becomes constant after some time. If the density of glycerine is d/2, then the viscous force acting on the ball will be :"),
  opts("Mg", r"\(\frac{3}{2}Mg\)", "2Mg", r"\(\frac{Mg}{2}\)"),
  ["D"],
  p(img(15, 10, (170, 150, 640, 385), "a ball falling at constant velocity V with the viscous force Fv and buoyant force Fb acting upwards and its weight Mg downwards"),
    r"\(F_{net} = 0\)",
    r"\(F_v + F_b = Mg\)",
    r"\(F_v = Mg - F_b\)",
    r"\(= \frac{4}{3}\pi R^3 dg - \frac{4}{3}\pi R^3 \frac{d}{2}g = \frac{4}{3}\pi R^3 dg\left(1-\frac{1}{2}\right) = \frac{4}{3}\pi R^3 dg\left(\frac{1}{2}\right) = \frac{Mg}{2}\)"))

at(10)

q(16, "Nuclei",
  p(r"A radioactive nucleus \(^A_Z X\) undergoes spontaneous decay in the sequence \(^A_Z X \rightarrow {}_{Z-1}B \rightarrow {}_{Z-3}C \rightarrow {}_{Z-2}D\), where Z is the atomic number of element X. The possible decay particles in the sequence are:"),
  opts(r"\(\alpha, \beta^+, \beta^-\)", r"\(\beta^+, \alpha, \beta^-\)", r"\(\beta^-, \alpha, \beta^+\)", r"\(\alpha, \beta^-, \beta^+\)"),
  ["B"],
  p(r"\(^A_Z X \xrightarrow{\beta^+} {}_{Z-1}B \xrightarrow{\alpha} {}_{Z-3}C \xrightarrow{\beta^-} {}_{Z-2}D\)"))

q(17, "Moving Charges and Magnetism",
  p("A thick current carrying cable of radius 'R' carries current 'I' uniformly distributed across its cross-section. The variation of magnetic field B(r) due to the cable with the distance 'r' from the axis of the cable is represented by:"),
  opts(img(17, 10, (235, 1085, 460, 1225), "option 1: B rising linearly with r"),
       img(17, 10, (670, 1085, 895, 1225), "option 2: B rising linearly with r up to a maximum and then falling off as 1/r"),
       img(17, 10, (235, 1225, 460, 1395), "option 3: B rising steeply and then levelling off to a constant value"),
       img(17, 10, (670, 1225, 895, 1395), "option 4: B rising with r with increasing slope")),
  ["B"],
  p(img(17, 11, (190, 175, 430, 365), "graph of B against r, rising linearly up to r = R and falling off as 1/r beyond it"),
    r"Inside the cable \(B_{in} = \frac{\mu_0 J r}{2}\), so \(B_{in} \propto r\); outside \(B \propto \frac{1}{r}\)."))

at(11)

q(18, "Work, Energy and Power",
  p("A particle is released from height S from the surface of the Earth. At a certain height its kinetic energy is three times its potential energy. The height from the surface of earth and the speed of the particle at that instant are respectively:"),
  opts(r"\(\frac{S}{4}, \frac{\sqrt{3gS}}{2}\)", r"\(\frac{S}{2}, \frac{\sqrt{3gS}}{2}\)", r"\(\frac{S}{4}, \sqrt{\frac{3gS}{2}}\)", r"\(\frac{S}{4}, \frac{3gS}{2}\)"),
  ["C"],
  p(r"\(mgS = mgS' + \frac{1}{2}mv^2\) ......(1)",
    r"\(\frac{1}{2}mv^2 = 3(mgS')\) ......(2)",
    r"\(mgS = mgS' + 3mgS'\)",
    r"\(S' = \frac{S}{4}\)",
    r"\(\frac{1}{2}mv^2 = 3mg\frac{S}{4}\)",
    r"\(v = \sqrt{\frac{3gS}{2}}\)"),
  note="Options 1 and 3 print identically in the source (the radical in 3 appears to cover only 3gS); option 3 is read as sqrt(3gS/2), which is what the working gives and matches the key (3).")

q(19, "Nuclei",
  p("The half-life of a radioactive nuclide is 100 hours. The fraction of original activity that will remain after 150 hours would be :"),
  opts(r"\(\frac{1}{2\sqrt{2}}\)", r"\(\frac{2}{3}\)", r"\(\frac{2}{3\sqrt{2}}\)", r"\(\frac{1}{2}\)"),
  ["A"],
  p(r"\(A = A_0 e^{-\lambda t}\)",
    r"\(\frac{A}{A_0} = e^{-\lambda(150)} = e^{-\frac{\ln 2}{t_{1/2}}(150)} = e^{-\frac{\ln 2}{100} \times 150} = e^{-\frac{3}{2}\ln 2}\)",
    r"\(= e^{\ln(2^{3/2})^{-1}} = (2^{3/2})^{-1} = (2\sqrt{2})^{-1} = \frac{1}{2\sqrt{2}}\)"))

at(12)

q(20, "Thermal Properties of Matter",
  p(r"A cup of coffee cools from \(90^\circ\)C to \(80^\circ\)C in t minutes, when the room temperature is \(20^\circ\)C. The time taken by a similar cup of coffee to cool from \(80^\circ\)C to \(60^\circ\)C at a room temperature same at \(20^\circ\)C is :"),
  opts(r"\(\frac{13}{5}t\)", r"\(\frac{10}{13}t\)", r"\(\frac{5}{13}t\)", r"\(\frac{13}{10}t\)"),
  ["A"],
  p(r"\(\frac{90-80}{t} = -k\left[\frac{90+80}{2} - 20\right]\) .....(1)",
    r"\(\frac{80-60}{t'} = -k\left[\frac{80+60}{2} - 20\right]\) .....(2)",
    r"\(\frac{10}{t} \times \frac{t'}{20} = \frac{65}{50}\); \(t' = \frac{2 \times 65}{50}t = \frac{13}{5}t\)"))

q(21, "Gravitation",
  p("The escape velocity from the Earth's surface is v. The escape velocity from the surface of another planet having a radius, four times that of Earth and same mass density is :"),
  opts("2v", "3v", "4v", "v"),
  ["C"],
  p(r"\(V_e = \sqrt{\frac{2GM}{R}} = \sqrt{\frac{2G\frac{4}{3}\pi R^3\rho}{R}} = R\sqrt{\frac{8}{3}\pi G\rho}\)",
    r"\(V_e \propto R\)",
    r"\(\frac{V_e}{V_P} = \frac{R_e}{R_P}\)",
    r"\(\frac{V}{V_P} = \frac{R}{4R}\)",
    r"\(V_P = 4V\)"))

at(13)

q(22, "Work, Energy and Power",
  p(r"Water falls from a height of 60 m at the rate of 15 kg/s to operate a turbine. The losses due to frictional force are 10% of the input energy. How much power is generated by the turbine? (g = 10 m/s<sup>2</sup>)"),
  opts("8.1 kW", "12.3 kW", "7.0 kW", "10.2 kW"),
  ["A"],
  p("Power generated by Turbine = P",
    r"\(P = 0.9\left(\frac{dm}{dt}\right)gh\)",
    r"\(P = 0.9 \times 15 \times 10 \times 60 = 9 \times 15 \times 10 \times 6 = 9 \times 90 \times 10 = 8100\) watt",
    "= 8.1 kW"))

q(23, "Electromagnetic Waves",
  p(r"A capacitor of capacitance 'C', is connected across an ac source of voltage V, given by \(V = V_0 \sin\omega t\). The displacement current between the plates of the capacitor, would then be given by:"),
  opts(r"\(I_d = \frac{V_0}{\omega C}\cos\omega t\)", r"\(I_d = \frac{V_0}{\omega C}\sin\omega t\)",
       r"\(I_d = V_0\omega C\sin\omega t\)", r"\(I_d = V_0\omega C\cos\omega t\)"),
  ["D"],
  p(r"\(I_d = \varepsilon_0\frac{d\phi}{dt} = \varepsilon_0\frac{A\,dE}{dt}\)",
    r"\(= \varepsilon_0 A\frac{d\left(E = \frac{v_c}{d}\right)}{dt} = \frac{\varepsilon_0 A}{d}\frac{dv_c}{dt} = C\frac{dv_c}{dt}\)",
    r"\(= C\frac{d}{dt}(v_0\sin\omega t) = Cv_0\omega\cos\omega t = v_0\omega C\cos\omega t\)"))

at(14)

q(24, "Nuclei",
  p("A nucleus with mass number 240 breaks into two fragments each of mass number 120, the binding energy per nucleon of unfragmented nuclei is 7.6 MeV while that of fragments is 8.5 MeV. The total gain in the Binding Energy in the process is:"),
  opts("9.4 MeV", "804 MeV", "216 MeV", "0.9 MeV"),
  ["C"],
  p(r"\(X^{240} \rightarrow 2y^{120} + Q\)",
    r"\(Q = BE_P - BE_R = 240(8.5) - 240 \times 7.6\) MeV",
    r"\(= 240(8.5 - 7.6)\) MeV = \(240 \times 0.9\) MeV = \(24 \times 9\) MeV = 216 MeV"))

q(25, "Current Electricity",
  p(r"The effective resistance of a parallel connection that consists of four wires of equal length, equal area of cross-section and same material is 0.25 \(\Omega\). What will be the effective resistance if they are connected in series?"),
  opts(r"\(0.5\ \Omega\)", r"\(1\ \Omega\)", r"\(4\ \Omega\)", r"\(0.25\ \Omega\)"),
  ["C"],
  p("Let each resistance is R",
    r"\(R_P = \frac{R}{4} = 0.25\)",
    r"\(R = 1\ \Omega\)",
    r"\(R_S = 4R = 4(1) = 4\ \Omega\)"))

at(15)

q(26, "Oscillations",
  p("A spring is stretched by 5 cm by a force 10 N. The time period of the oscillations when a mass of 2 kg is suspended by it is :"),
  opts("6.28 s", "3.14 s", "0.628 s", "0.0628 s"),
  ["C"],
  p("F = kx(0.05)",
    r"\(k = \frac{10}{0.05} = 200\ \frac{N}{m}\)",
    r"\(T = 2\pi\sqrt{\frac{m}{k}} = 2\pi\sqrt{\frac{2}{200}} = \frac{2\pi}{10} = 0.628\) sec"))

q(27, "Electrostatic Potential and Capacitance",
  p(r"Two charged spherical conductors of radius \(R_1\) and \(R_2\) are connected by a wire. Then the ratio of surface charge densities of the spheres (\(\sigma_1/\sigma_2\)) is :"),
  opts(r"\(\frac{R_2}{R_1}\)", r"\(\sqrt{\frac{R_2}{R_1}}\)", r"\(\frac{R_1^2}{R_2^2}\)", r"\(\frac{R_1}{R_2}\)"),
  ["A"],
  p(r"\(\sigma \propto \frac{1}{R}\)",
    r"\(\frac{\sigma_1}{\sigma_2} = \frac{R_2}{R_1}\)"))

q(28, "Dual Nature of Radiation and Matter",
  p(r"An electromagnetic wave of wavelength '\(\lambda\)' is incident on a photosensitive surface of negligible work function. If 'm' mass is of photoelectron emitted from the surface has de-Broglie wavelength \(\lambda_d\), then:"),
  opts(r"\(\lambda_d = \left(\frac{2mc}{h}\right)\lambda^2\)", r"\(\lambda = \left(\frac{2mc}{h}\right)\lambda_d^2\)",
       r"\(\lambda = \left(\frac{2h}{mc}\right)\lambda_d^2\)", r"\(\lambda = \left(\frac{2m}{hc}\right)\lambda_d^2\)"),
  ["B"],
  p(r"\(\frac{hc}{\lambda} = \frac{1}{2}mv^2 + \phi\)",
    r"\(\phi \approx 0\) given",
    r"\(\frac{hc}{\lambda} = \frac{1}{2}mv^2 = \frac{P^2}{2m}\)",
    r"\(P = \sqrt{\frac{2mhc}{\lambda}}\)",
    r"\(\lambda_d = \frac{h}{P} = \frac{h}{\sqrt{\frac{2mhc}{\lambda}}} = \sqrt{\frac{h^2\lambda}{2mhc}} = \sqrt{\frac{h\lambda}{2mc}}\)",
    r"\(\lambda_d^2 = \frac{h\lambda}{2mc} \Rightarrow \lambda = \frac{2mc}{h}\lambda_d^2\)"))

at(16)

q(29, "Current Electricity",
  p("Column-I gives certain physical terms associated with flow of current through a metallic conductor. Column-II gives some mathematical relations involving electrical quantities. Match Column-I and Column-II with appropriate relations."
    "<table><tr><th></th><th>Column - I</th><th></th><th>Column - II</th></tr>"
    "<tr><td>(A)</td><td>Drift Velocity</td><td>(P)</td><td>\\(\\frac{m}{ne^2\\rho}\\)</td></tr>"
    "<tr><td>(B)</td><td>Electrical Resistivity</td><td>(Q)</td><td>\\(nev_d\\)</td></tr>"
    "<tr><td>(C)</td><td>Relaxation period</td><td>(R)</td><td>\\(\\frac{eE}{m}\\tau\\)</td></tr>"
    "<tr><td>(D)</td><td>Current Density</td><td>(S)</td><td>\\(\\frac{E}{J}\\)</td></tr></table>"),
  opts("(A)-(R), (B)-(S), (C)-(Q), (D)-(P)", "(A)-(R), (B)-(P), (C)-(S), (D)-(Q)",
       "(A)-(R), (B)-(Q), (C)-(S), (D)-(P)", "(A)-(R), (B)-(S), (C)-(P), (D)-(Q)"),
  ["D"],
  p(r"(A) \(V_d = \frac{eE}{m}\tau\) .......(R)",
    r"(B) \(\rho = \frac{m}{ne^2\tau} = \frac{E}{J}\) .......(S)",
    r"(C) \(\tau = \frac{m}{ne^2\rho}\) ........(P)",
    r"(D) \(neV_d\) .......(Q)"))

at(17)

q(30, "Electric Charges and Fields",
  p("Polar molecules are the molecules:"),
  opts("acquire a dipole moment only in the presence of electric field due to displacement of charges",
       "acquire a dipole moment only when magnetic field is absent",
       "having a permanent electric dipole moment.",
       "having zero dipole moment."),
  ["C"],
  None)

q(31, "Moving Charges and Magnetism",
  p("An infinitely long straight conductor carries a current of 5 A as shown. An electron is moving with a speed of \\(10^5\\) m/s parallel to the conductor. The perpendicular distance between the electron and the conductor is 20 cm at an instant. Calculate the magnitude of the force experienced by the electron at that instant",
    img(31, 17, (500, 1085, 770, 1225), "a straight conductor PQ carrying 5 A to the right, with an electron 20 cm above it moving parallel to it")),
  opts(r"\(8\pi \times 10^{-20}\) N", r"\(4\pi \times 10^{-20}\) N", r"\(8 \times 10^{-20}\) N", r"\(4 \times 10^{-20}\) N"),
  ["C"],
  p(r"\(F = eVB = eV\frac{\mu_0 I}{2\pi r}\)",
    r"\(= 1.6 \times 10^{-19} \times 10^5 \times \frac{4\pi \times 10^{-7}}{2\pi} \times \frac{5}{0.2}\)",
    r"\(= 1.6 \times 10^{-14} \times 2 \times 10^{-7} \times 25 = 1.6 \times 50 \times 10^{-21} = 8 \times 10^{-20}\) N"))

at(18)

q(32, "Experimental Skills",
  p("A screw gauge gives the following readings when used to measure the diameter of a wire :",
    "Main scale reading : 0 mm",
    "Circular scale reading : 52 divisions",
    "Given that 1 mm on main scale corresponds to 100 divisions on the circular scale. The diameter of the wire from the above data is:"),
  opts("0.026 cm", "0.26 cm", "0.052 cm", "2 cm"),
  ["C"],
  p(r"\(R = MS + LC \times CS\)",
    r"\(= 0 + \frac{1}{100} \times 52 = 0.52\) mm = 0.052 cm"),
  note="Answer: the paper's working gives (3) while Resonance's code-N2 key gives (4); (3) is correct because 52 divisions x 0.01 mm = 0.52 mm = 0.052 cm (2 cm is not possible).")

q(33, "Units and Measurement",
  p("If force [F], acceleration [A] and time [T] are chosen as the fundamental physical quantities. Find the dimensions of energy."),
  opts("[F] [A] [T<sup>2</sup>]", "[F] [A] [T<sup>-1</sup>]", "[F] [A<sup>-1</sup>] [T]", "[F] [A] [T]"),
  ["A"],
  p(r"\(E = kF^a a^b T^c\)",
    r"\(M^1L^2T^{-2} = k(M^1L^1T^{-2})^a(L^1T^{-2})^b T^c\)",
    r"\(M^1L^2T^{-2} = kM^a L^{a+b} T^{-2a-2b+c}\)",
    "by comparison",
    "a = 1 ...(1)",
    "a + b = 2 ...(2)",
    "-2a - 2b + c = -2 ...(3)",
    "from (1), (2) and (3): a = 1, b = 1, -2 - 2 + c = -2, therefore c = +2",
    r"\(E = F^1 a^1 T^2\)"))

at(19)

q(34, "Dual Nature of Radiation and Matter",
  p(r"The number of photons per second on an average emitted by the source of monochromatic light of wavelength 600 nm, when it delivers the power of \(3.3 \times 10^{-3}\) watt will be: (h = \(6.6 \times 10^{-34}\) Js)"),
  opts(r"\(10^{17}\)", r"\(10^{16}\)", r"\(10^{15}\)", r"\(10^{18}\)"),
  ["B"],
  p(r"\(p = n\left(\frac{hc}{\lambda}\right)\)",
    r"\(n = \frac{p\lambda}{hc} = \frac{3.3 \times 10^{-3} \times 6 \times 10^{-7}}{6.6 \times 10^{-34} \times 3 \times 10^8}\)",
    r"\(= 10^{-3-7-8+34} = 10^{34-18} = 10^{16}\)"))

q(35, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Consider the following statements (A) and (B) and identify the correct answer.",
    "(A) A zener diode is connected in reverse bias, when used as a voltage regulator.",
    "(B) The potential barrier of p-n junction lies between 0.1 V to 0.3 V."),
  opts("(A) and (B) both are incorrect.", "(A) is correct and (B) is incorrect.",
       "(A) is incorrect but (B) is correct", "(A) and (B) both are correct."),
  ["B"],
  p("(A) is correct and (B) is incorrect."),
  status="NEEDS_REVIEW",
  note="Resonance's paper solution gives (2) but its code-N2 key gives (4). (A) is certainly correct; (B) is doubtful: the barrier potential is usually quoted as about 0.3 V for Ge and 0.7 V for Si, but some texts call 0.1-0.3 V acceptable. Needs the official NTA key.")

at(20)

q(36, "Electrostatic Potential and Capacitance",
  p("Twenty seven drops of same size are charged at 220 V each. They combine to form a bigger drop. Calculate the potential of the bigger drop."),
  opts("1320 V", "1520 V", "1980 V", "660 V"),
  ["C"],
  p(r"\(V = \frac{kQ}{R}\) ...(1)",
    "Q = nq ...(2)",
    r"\(\frac{4}{3}\pi R^3 = n\frac{4}{3}\pi r^3\) ...(3)",
    r"\(R = n^{1/3}r\)",
    r"\(V = \frac{knq}{n^{1/3}r} = n^{2/3}\left(\frac{kq}{r}\right) = n^{2/3}V_{small} = (27)^{2/3}V_{small}\)",
    r"\(= (3^3)^{2/3}V_{small} = 3^2 V_{small} = 9V_{small} = 9 \times 220\) volt = 1980 volt"))

q(37, "Moving Charges and Magnetism",
  p(r"In the product \(\vec{F} = q(\vec{v} \times \vec{B}) = q\vec{v} \times (B\hat{i} + B\hat{j} + B_0\hat{k})\). For q = 1 and \(\vec{v} = 2\hat{i} + 4\hat{j} + 6\hat{k}\) and \(\vec{F} = 4\hat{i} - 20\hat{j} + 12\hat{k}\). What will be the complete expression for \(\vec{B}\) ?"),
  opts(r"\(-6\hat{i} - 6\hat{j} - 8\hat{k}\)", r"\(8\hat{i} + 8\hat{j} - 6\hat{k}\)", r"\(6\hat{i} + 6\hat{j} - 8\hat{k}\)", r"\(-8\hat{i} - 8\hat{j} - 6\hat{k}\)"),
  ["A"],
  None)

at(21)

q(38, "Electromagnetic Induction",
  p(r"Two conducting circular loops of radii \(R_1\) and \(R_2\) are placed in the same plane with their centres coinciding. If \(R_1 \gg R_2\), the mutual inductance M between them will be directly proportional to :"),
  opts(r"\(\frac{R_2}{R_1}\)", r"\(\frac{R_1^2}{R_2}\)", r"\(\frac{R_2^2}{R_1}\)", r"\(\frac{R_1}{R_2}\)"),
  ["C"],
  p(r"Let a current I flow in the large loop of radius \(R_1\); its field at the centre is \(B = \frac{\mu_0 I}{2R_1}\).",
    r"Flux through the small loop: \(\phi = B\pi R_2^2 = MI\)",
    r"\(M = \frac{\mu_0 \pi R_2^2}{2R_1} \propto \frac{R_2^2}{R_1}\)"),
  note="The printed working labels the radii the other way round (it ends with M = mu0 pi r1^2 / 2 r2 for the small loop r1), which does not give option (3); the working here is rewritten with the radii the right way round. Answer (3) agrees with the key.")

at(22)

q(39, "Current Electricity",
  p(r"Three resistors having resistances \(r_1\), \(r_2\) and \(r_3\) are connected as shown in the given circuit. The ratio \(\frac{i_3}{i_1}\) of currents in terms of resistances used in the circuit is :",
    img(39, 22, (410, 355, 780, 505), "resistor r1 in series from A, then r2 and r3 in parallel branches carrying currents i2 and i3, joined again and leading to B")),
  opts(r"\(\frac{r_2}{r_2 + r_3}\)", r"\(\frac{r_1}{r_1 + r_2}\)", r"\(\frac{r_2}{r_1 + r_3}\)", r"\(\frac{r_1}{r_2 + r_3}\)"),
  ["A"],
  p(r"\(i \propto \frac{1}{r}\)",
    r"\(i_3 = \frac{r_2}{r_2 + r_3}i_1\); \(\frac{i_3}{i_1} = \frac{r_2}{r_2 + r_3}\)"))

q(40, "System of Particles and Rotational Motion",
  p(r"From a circular ring of mass 'M' and radius 'R' an arc corresponding to a \(90^\circ\) sector is removed. The moment of inertia of the remaining part of the ring about an axis passing through the centre of the ring and perpendicular to the plane of the ring is 'K' times \(MR^2\). Then the value of 'K' is:"),
  opts(r"\(\frac{7}{8}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{8}\)", r"\(\frac{3}{4}\)"),
  ["D"],
  p(r"\(I = MR^2\) for the full ring.",
    r"The remaining three quarters of the ring has mass \(\frac{3}{4}M\), so \(I' = \left(\frac{3}{4}M\right)R^2 = \frac{3}{4}MR^2 = KMR^2\)",
    r"\(K = \frac{3}{4}\)"))

at(23)

q(41, "Motion in a Plane",
  p(r"A car starts from rest and accelerates at 5 m/s<sup>2</sup>. At t = 4 s, a ball is dropped out of a window by a person sitting in the car. What is the velocity and acceleration of the ball at t = 6 s ? (Take g = 10 m/s<sup>2</sup>)"),
  opts(r"20 m/s, 0", r"\(20\sqrt{2}\) m/s, 0", r"\(20\sqrt{2}\) m/s, 10 m/s<sup>2</sup>", r"20 m/s, 5 m/s<sup>2</sup>"),
  ["C"],
  p(r"At t = 4 s the car's speed is \(v = at = 5 \times 4 = 20\) m/s, which is the horizontal velocity \(v_x\) of the ball.",
    img(41, 23, (170, 875, 440, 1075), "path of the ball dropped at t = 4 with horizontal velocity 20 m/s; at t = 6 it has vx = 20 and a downward vy = g times the time elapsed"),
    r"\(v_y = g(\Delta t) = 10(6 - 4) = 20\) m/s",
    r"\(v = \sqrt{v_x^2 + v_y^2} = \sqrt{(20)^2 + (20)^2} = 20\sqrt{2}\) m/s"))

at(24)

q(42, "System of Particles and Rotational Motion",
  p("A uniform rod of length 200 cm and mass 500 g is balanced on a wedge placed at 40 cm mark. A mass of 2 kg is suspended from the rod at 20 cm and another unknown mass 'm' is suspended from the rod at 160 cm mark as shown in the figure. Find the value of 'm' such that the rod is in equilibrium. (g = 10 m/s<sup>2</sup>)",
    img(42, 24, (475, 350, 720, 460), "a rod marked 0, 20 cm, 40 cm and 160 cm on a wedge at 40 cm, with a 2 kg mass hanging at 20 cm and a mass m at 160 cm")),
  opts(r"\(\frac{1}{3}\) kg", r"\(\frac{1}{6}\) kg", r"\(\frac{1}{12}\) kg", r"\(\frac{1}{2}\) kg"),
  ["C"],
  p(img(42, 24, (170, 615, 430, 760), "the rod with its 0.5 kg weight acting at the 100 cm mark, the 2 kg mass at 20 cm and m at 160 cm"),
    r"\(M_{rod} = 500\) gm = 0.5 kg",
    r"\(\tau_{net}\) about the hinge = 0",
    r"\(2g(20) = (0.5g)(60) + mg(120)\)",
    r"\(40 = 30 + 120m\); \(m = \frac{1}{12}\) kg"),
  note="Answer: the paper's working gives (3) 1/12 kg while Resonance's code-N2 key gives (1); (3) is correct: torques about the wedge at 40 cm give 2 x 20 = 0.5 x 60 + m x 120 (cm, g cancels), so m = 1/12 kg. The printed working has a garbled last line, rewritten.")

q(43, "Moving Charges and Magnetism",
  p("A uniform conducting wire of length 12a and resistance 'R' is wound up as a current carrying coil in the shape of,",
    "(i) an equilateral triangle of side 'a'.",
    "(ii) a square of side 'a'.",
    "The magnetic dipole moments of the coil in each case respectively are :"),
  opts(r"\(3Ia^2\) and \(Ia^2\)", r"\(3Ia^2\) and \(4Ia^2\)", r"\(4Ia^2\) and \(3Ia^2\)", r"\(\sqrt{3}Ia^2\) and \(3Ia^2\)"),
  ["D"],
  p(r"(i) n = 12a/3a = 4, the number of turns",
    r"\(M = 4I\left(\frac{\sqrt{3}}{4}a^2\right) = \sqrt{3}Ia^2\)",
    r"(ii) n = 12a/4a = 3",
    r"\(M = nIA = 3(I)a^2\)"))

at(25)

q(44, "Motion in a Plane",
  p(r"A particle moving in a circle of radius R with a uniform speed takes a time T to complete one revolution. If this particle were projected with the same speed at an angle '\(\theta\)' to the horizontal, the maximum height attained by it equals 4R. The angle of projection \(\theta\), is then given by :"),
  opts(r"\(\theta = \cos^{-1}\left(\frac{\pi^2 R}{gT^2}\right)^{1/2}\)", r"\(\theta = \sin^{-1}\left(\frac{\pi^2 R}{gT^2}\right)^{1/2}\)",
       r"\(\theta = \sin^{-1}\left(\frac{2gT^2}{\pi^2 R}\right)^{1/2}\)", r"\(\theta = \cos^{-1}\left(\frac{gT^2}{\pi^2 R}\right)^{1/2}\)"),
  ["C"],
  p(r"\(v = \frac{2\pi R}{T}\)",
    r"\(H = \frac{v^2\sin^2\theta}{2g}\)",
    r"\(4R = \left(\frac{2\pi R}{T}\right)^2\frac{\sin^2\theta}{2g} = \frac{4\pi^2R^2}{T^2}\frac{\sin^2\theta}{2g}\)",
    r"\(\left(\frac{2gT^2}{\pi^2 R}\right)^{1/2} = \sin\theta\)",
    r"\(\theta = \sin^{-1}\left(\frac{2gT^2}{\pi^2 R}\right)^{1/2}\)"))

at(26)

q(45, "Alternating Current",
  p("A step down transformer connected to an ac mains supply of 220 V is made to operate at 11 V, 44 W lamp. Ignoring power losses in the transformer, what is the current in the primary circuit?"),
  opts("0.4 A", "2 A", "4 A", "0.2 A"),
  ["D"],
  p(r"\(\frac{V_s}{V_p} = \frac{I_p}{I_s}\)",
    r"\(V_s I_s = V_p I_p\)",
    r"\(44 = (220)I_p\)",
    r"\(I_p = \frac{44}{220} = \frac{2}{10} = 0.2\) A"))

at(27)

q(46, "Ray Optics and Optical Instruments",
  p("A point object is placed at a distance of 60 cm from a convex lens of focal length 30 cm. If a plane mirror were put perpendicular to the principal axis of the lens and at a distance of 40 cm from it, the final image would be formed at a distance of",
    img(46, 27, (480, 300, 710, 465), "a convex lens with a plane mirror 40 cm to its right and the object 60 cm to its left")),
  opts("30 cm from the lens, it would be a real image", "30 cm from the plane mirror, it would a virtual images",
       "20 cm from the plane mirror, it would be a virtual image", "20 cm from the lens, it would be a real image"),
  ["C"],
  p(r"\(\frac{1}{v} - \frac{1}{-60} = \frac{1}{30}\)",
    r"\(\frac{1}{v} = \frac{1}{30} - \frac{1}{60} = \frac{1}{60}\)",
    r"\(v = +60\) cm (image \(I_1\))",
    "For plane mirror (I<sub>2</sub>), u = +20: the image is 20 cm from the mirror, v = -20",
    r"For the lens: \(\frac{1}{v} - \frac{1}{-20} = \frac{1}{30}\)",
    r"\(\frac{1}{v} = \frac{1}{30} - \frac{1}{20} = \frac{-1}{60}\)",
    "v = -60 cm from the lens, which is 20 cm from the mirror"))

q(47, "Gravitation",
  p(r"A particle of mass 'm' is projected with a velocity \(v = kV_e\) (k < 1) from the surface of the earth. (\(V_e\) = escape velocity) The maximum height above the surface reached by the particle is"),
  opts(r"\(R\left(\frac{k}{1+k}\right)^2\)", r"\(\frac{R^2k}{1+k}\)", r"\(\frac{Rk^2}{1-k^2}\)", r"\(R\left(\frac{k}{1-k}\right)^2\)"),
  ["C"],
  p(r"\(-\frac{GMm}{R} + \frac{1}{2}mv^2 = -\frac{GMm}{R+h}\)",
    r"\(-\frac{GMm}{R+h} = -\frac{GMm}{R} + \frac{1}{2}mk^2\frac{2GM}{R}\)",
    r"\(-\frac{GMm}{R+h} = \frac{GMm}{R}(k^2 - 1)\)",
    r"\(R + h = \frac{R}{1-k^2}\)",
    r"\(h = R\left[\frac{1}{1-k^2} - 1\right] = R\left[\frac{1-1+k^2}{1-k^2}\right]\)",
    r"\(h = \frac{Rk^2}{1-k^2}\)"))

at(28)

q(48, "Alternating Current",
  p(r"A series LCR circuit containing 5.0 H inductor, 80 \(\mu\)F, capacitor and \(40\ \Omega\) resistor is connected to 230 V variable frequency ac source. The angular frequencies of the source at which power transferred to the circuit is half the power at the resonant angular frequency are likely to be"),
  opts("50 rad/s and 25 rad/s", "46 rad/s and 54 rad/s", "42 rad/s and 58 rad/s", "25 rad/s and 75 rad/s"),
  ["B"],
  p("Resonant angular frequency",
    r"\(\omega_0 = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{5 \times 80 \times 10^{-6}}}\)",
    r"\(\omega_0 = 50\) rad/sec.",
    "half power angular frequency",
    r"\(\omega_h = \omega_0 \pm \frac{R}{2L}\)"))

at(29)

q(49, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For the given circuit, the input digital signals are applied at the terminals A, B and C. What would be the output at the terminal y ?",
    img(49, 29, (220, 800, 555, 1012), "input signals A, B and C against times t1 to t6, each switching between 0 and 5 V"),
    img(49, 29, (575, 815, 965, 1020), "an AND gate on A and B and a NAND gate on B and C feeding an OR gate with output y")),
  opts(img(49, 29, (170, 1025, 510, 1110), "option 1: output y as a train of narrow pulses at t1 to t6, otherwise 0 V"),
       img(49, 29, (630, 1025, 1030, 1110), "option 2: output y as a square wave between 5 V and 0 V"),
       img(49, 29, (205, 1150, 545, 1195), "option 3: output y constant at 5 V", level=200),
       img(49, 29, (630, 1145, 985, 1200), "option 4: output y as a square wave between 5 V and 0 V")),
  ["C"],
  p(img(49, 30, (170, 150, 650, 390), "the circuit with AB at the output of the AND gate and the complement of BC at the output of the NAND gate, giving y = AB + (BC)'"),
    ))

at(30)

q(50, "Laws of Motion",
  p(r"A ball of mass 0.15 kg is dropped from a height 10 m, strikes the ground and rebounds to the same height. The magnitude of impulse imparted to the ball is (g = 10 m/s<sup>2</sup>) nearly"),
  opts("4.2 kg m/s", "2.1 kg m/s", "1.4 kg m/s", "0 kg m/s"),
  ["A"],
  p("Ball rebounds to the same height",
    "so velocity will be same after striking as of before striking",
    "So impulse imparted is 2mv",
    r"\(\Delta P = 2mv = 2 \times m \times \sqrt{2gh} = 2 \times 0.15 \times \sqrt{2 \times 10 \times 10} = 4.2\) kg m/s"))

paper.save()
