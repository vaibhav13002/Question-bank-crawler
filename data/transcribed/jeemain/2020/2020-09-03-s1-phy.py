"""3 Sep 2020 Shift 1, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-03-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Electromagnetic Waves",
  p(r"The magnetic field of a plane electromagnetic wave is",
    r"\(\vec{B} = 3\times10^{-8}\sin[200\pi(y+ct)]\,\hat{i}\) T",
    r"where \(c = 3\times10^{8}\) ms<sup>&minus;1</sup> is the speed of light.",
    "the corresponding electric field is :"),
  opts(r"\(\vec{E} = 9\sin[200\pi(y+ct)]\,\hat{k}\) V/m",
       r"\(\vec{E} = 10^{-6}\sin[200\pi(y+ct)]\,\hat{k}\) V/m",
       r"\(\vec{E} = 3\times10^{-8}\sin[200\pi(y+ct)]\,\hat{k}\) V/m",
       r"\(\vec{E} = -9\sin[200\pi(y+ct)]\,\hat{k}\) V/m"),
  ["D"],
  p(r"\(E_0 = cB_0\)  \(\because\ \vec{E}\times\vec{B}\parallel\vec{C} \Rightarrow \hat{k}\times\hat{i} = \hat{j}\)",
    r"\(\vec{E} = 3\times10^{8}\times3\times10^{-8}\sin[200\pi(y+ct)]\,(-\hat{k}) = 9\sin[200\pi(y+ct)]\,(-\hat{k})\)"),
  key='Verified on review (Resonance: option (4))',
  note='Options (1) and (4) are printed identically; the minus sign of option (4) was lost and is restored (E = −9 sin[200π(y + ct)] k̂ V/m), as the key (4) and the working show. B is along î and the wave moves along −ĵ, so E is along −k̂ with E0 = cB0 = 9 V/m. The options print the unit as kV/m; corrected to V/m.')

q(2, "Mechanical Properties of Fluids",
  p("Pressure inside two soap bubbles are 1.01 and 1.02 atmosphere, respectively. The ratio of their volumes is :"),
  opts("0.8 : 1", "4 : 1", "8 : 1", "2 : 1"),
  ["C"],
  p(r"\(P_1 - P_0 = \frac{4T}{R_1}\)",
    r"\(P_2 - P_0 = \frac{4T}{R_2}\)",
    "Dividing,",
    r"\(\frac{1}{2} = \frac{R_2}{R_1}\)",
    r"\(R_1 = 2R_2\)",
    r"\(\frac{V_1}{V_2} = \frac{R_1^3}{R_2^3} = \frac{8R_2^3}{R_2^3} = \frac{8}{1}\)"))

at(4)

q(3, "Gravitation",
  p(r"A satellite is moving in a low nearly circular orbit around the earth. Its radius is roughly equal to that of the earth's radius \(R_e\). By firing rockets attached to it, its speed is instantaneously increased in the direction of its motion so that it becomes \(\sqrt{\frac{3}{2}}\) times larger. Due to this the farthest distance from the centre of the earth that the satellite reaches is R. Value of R is :"),
  opts(r"\(2R_e\)", r"\(3R_e\)", r"\(2.5R_e\)", r"\(4R_e\)"),
  ["B"],
  p(img(3, 4, (230, 400, 480, 740), "the satellite on a circular orbit of radius R about the earth's centre, moving with speed root(3/2) V at the top; the dashed elliptical orbit extends to the farthest point, a distance R max below the centre, where the speed is V min"),
    r"\(V = \sqrt{\frac{GM}{R_e}}\)",
    "From energy conservation",
    r"\(-\frac{GMm}{R_e} + \frac{1}{2}m\left(\sqrt{\frac{3}{2}}V\right)^2 = -\frac{GMm}{R_{max}} + \frac{1}{2}mV_{min}^2\)  ....(i)",
    "From angular momentum conservation",
    r"\(\sqrt{\frac{3}{2}}VR_e = V_{min}R_{max}\)  ....(ii)",
    "Eliminating \\(V_{min}\\) from equation (i) and (ii) we get",
    r"\(R_{max} = 3R_e\)"))

q(4, "Nuclei",
  p(r"In a radioactive material, fraction of active material remaining after time t is \(\frac{9}{16}\). The fraction that was remaining after t/2 is :"),
  opts(r"\(\frac{3}{5}\)", r"\(\frac{3}{4}\)", r"\(\frac{7}{8}\)", r"\(\frac{4}{5}\)"),
  ["B"],
  p(r"\(N = N_0e^{-\lambda t}\)  ...(1)",
    r"\(N' = N_0e^{-\frac{\lambda t}{2}}\)  ....(2)",
    "from (1) &amp; (2)",
    r"\(\left(\frac{N'}{N_0}\right) = \left(\frac{N}{N_0}\right)^{\frac{1}{2}} = \left(\frac{9}{16}\right)^{\frac{1}{2}} = \frac{3}{4}\)"))

at(5)

q(5, "Electrostatic Potential and Capacitance",
  p(r"In the circuit shown in the figure, the total charge is 750 \(\mu\)C and the voltage across capacitor \(C_2\) is 20 V. Then the charge on capacitor \(C_2\) is :",
    img(5, 5, (525, 445, 695, 595), "a circuit with a battery V, capacitor C1 = 15 microfarad in series with the parallel pair C2 and C3 = 8 microfarad")),
  opts(r"160 \(\mu\)C", r"450 \(\mu\)C", r"590 \(\mu\)C", r"650 \(\mu\)C"),
  ["C"],
  p(img(5, 5, (205, 700, 580, 965), "the circuit redrawn: C1 = 15 microfarad in series with the parallel pair C2 (charge q2) and C3 = 8 microfarad (charge q3), the voltage across the pair V2 = 20 V, total charge Q, and the battery"),
    r"\(q_2 + q_3 = 750\)",
    r"\(q_2 + 160 = 750\)",
    r"\(q_2 = 590\)"))

at(6)

q(6, "Kinetic Theory",
  p(img(6, 6, (205, 125, 350, 245), "a triangle with a small circle (atom) at each of its three vertices, joined by rigid rods", level=225),
    "Consider a gas of triatomic molecules. The molecules rigid rods whose vertices are occupied by atoms. The internal energy of a mole of the gas at temperature T is :"),
  opts(r"\(\frac{9}{2}RT\)", r"\(\frac{3}{2}RT\)", r"\(3RT\)", r"\(\frac{5}{2}RT\)"),
  ["C"],
  p(r"\(U = \frac{f}{2}RT = \frac{6}{2}RT = 3RT\)"))

q(7, "Experimental Skills",
  p("Using screw gauge of pitch 0.1 cm and 50 divisions on its circular scale, the thickness of an object is measured. It should correctly be recorded as :"),
  opts("2.124 cm", "2.123 cm", "2.125 cm", "2.121 cm"),
  ["A"],
  p("Thickness = M.S. Reading + Circular Scale Reading (L.C.)",
    r"Here, LC = \(\frac{0.1}{50}\) = 0.002 cm per division"),
  note="The printed solution stops after the least count; the readings are not given.")

q(8, "Wave Optics",
  p("In Young's double slit experiment, light of 500 nm is used to produce and interference pattern. When the distance between the slits is 0.05 mm, the angular width (in degree) of the fringes formed on the distance screen is close to :"),
  opts(r"0.17&deg;", r"0.07&deg;", r"0.57&deg;", r"1.7&deg;"),
  ["C"],
  p(r"\(\beta_0 = \frac{\lambda}{d} = \frac{500\times10^{-9}}{5\times10^{-5}} = 10^{-2}\) Radian \(= 0.57^\circ\)"))

q(9, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("When a diode is forward biased, it has a voltage drop of 0.5 V. the safe limit of current through the diode is 10 mA. If a battery of emf 1.5 V is used in the circuit, the value of minimum resistance to be connected in series with the diode so that the current does not exceed the safe limit is :"),
  opts(r"50 \(\Omega\)", r"300 \(\Omega\)", r"200 \(\Omega\)", r"100 \(\Omega\)"),
  ["D"],
  p(img(9, 7, (225, 155, 495, 315), "a series circuit of a diode (marked 10 to the power minus 2 A, 0.5 volt), a resistor R and a 1.5 V battery"),
    r"\(V_{diode} = 0.5\) volt",
    r"\(V_R = 1.5 - 0.5 = 1\) volt",
    r"\(iR = 1\)",
    r"\(R = \frac{1}{i} = \frac{1}{10^{-2}} = 100\ \Omega\)"))

at(7)

q(10, "Electromagnetic Induction",
  p(r"An elliptical loop having resistance R, of semi major axis a, and semi minor axis b is placed in a magnetic field as shown in the figure. If the loop is rotated about the x-axis with angular frequency \(\omega\), the average power loss in the loop due to Joule heating is :",
    img(10, 7, (535, 610, 760, 740), "coordinate axes x, y, z beside an elliptical loop of semi major axis a and semi minor axis b lying in the x-y plane, with the magnetic field B drawn as upward arrows along z")),
  opts(r"\(\frac{\pi^2a^2b^2B^2\omega^2}{2R}\)", r"\(\frac{\pi^2a^2b^2B^2\omega^2}{R}\)", r"\(\frac{\pi abB\omega}{R}\)", "zero"),
  ["A"],
  p(r"\(\varepsilon = NAB\omega\cos\omega t\)",
    r"\(\langle P\rangle = \left\langle\frac{\varepsilon^2}{R}\right\rangle\)",
    r"\(= \left\langle\frac{A^2B^2\omega^2\cos^2\omega t}{R}\right\rangle\)",
    r"\(= \frac{A^2B^2\omega^2}{R}\left(\frac{1}{2}\right)\)",
    r"\(= \frac{\pi^2a^2b^2B^2}{2R}(\omega^2)\)"))

at(8)

q(11, "Moving Charges and Magnetism",
  p(r"Magnitude of magnetic field (in SI units) at the centre of a hexagonal shape coil of side 10 cm, 50 turns and carrying current I (Ampere) in units of \(\frac{\mu_0 I}{\pi}\) is :"),
  opts(r"\(250\sqrt{3}\)", r"\(5\sqrt{3}\)", r"\(500\sqrt{3}\)", r"\(50\sqrt{3}\)"),
  ["C"],
  p(r"\(B = 50\times6\times\frac{\mu_0 i}{4\pi\left(\frac{10}{100}\cos30^\circ\right)}[\sin30^\circ + \sin30^\circ]\)",
    r"\(2\times75\times10\,\frac{\mu_0 i}{\sqrt{3}\pi}\left(\frac{1}{2}+\frac{1}{2}\right)\)",
    r"\(\frac{1500}{\sqrt{3}}\frac{\mu_0 i}{\pi} = 500\sqrt{3}\,\frac{\mu_0 i}{\pi}\)",
    r"\(500\sqrt{3}\) Ans."))

q(12, "Moving Charges and Magnetism",
  p(r"A charged particle carrying charge 1 \(\mu\)C is moving with velocity \((2\hat{i} + 3\hat{j} + 4\hat{k})\) ms<sup>&minus;1</sup>. If an external magnetic field of \((5\hat{i} + 3\hat{j} - 6\hat{k})\times10^{-3}\)T exists in the region where the particle is moving then the force on the particle is \(\vec{F}\times10^{-9}\)N. the vector \(\vec{F}\) is :"),
  opts(r"\(-30\hat{i} + 32\hat{j} - 9\hat{k}\)", r"\(-3.0\hat{i} + 32\hat{j} - 0.9\hat{k}\)",
       r"\(-0.30\hat{i} + 0.32\hat{j} - 0.09\hat{k}\)", r"\(-300\hat{i} + 320\hat{j} - 90\hat{k}\)"),
  ["A"],
  p(r"\(\vec{F} = 10^{-6}\times10^{-3}\begin{vmatrix}\hat{i} & \hat{j} & \hat{k}\\ 2 & 3 & 4\\ 5 & 3 & -6\end{vmatrix}\)",
    r"\(= (-30\hat{i} + 32\hat{j} - 9\hat{k})\times10^{-9}\) N"))

q(13, "Electrostatic Potential and Capacitance",
  p(r"Two isolated conducting spheres \(S_1\) and \(S_2\) of radius \(\frac{2}{3}R\) and \(\frac{1}{3}R\) have 12 \(\mu\)C and \(-3\mu\)C charges, respectively, and are at a large distance from each other, They are now connected by a conducting wire. A long time after this is done the charges on \(S_1\) and \(S_2\) are respectively :"),
  opts(r"6 \(\mu\)C and 3 \(\mu\)C", r"4.5 \(\mu\)C of both", r"+4.5 \(\mu\)C and \(-4.5\) \(\mu\)C", r"3 \(\mu\)C and 6 \(\mu\)C"),
  ["A"],
  p(r"Total charge \(= 12 - 3 = 9\mu\)C",
    r"If final charges are \(q_1\) and \(q_2\)",
    r"\(\frac{q_1}{q_2} = \frac{R_1}{R_2} = \frac{2}{1}\)",
    r"\(q_1 = 6\mu\)C",
    r"\(q_2 = 3\mu\)C"))

at(9)

q(14, "System of Particles and Rotational Motion",
  p(r"A block of mass m = 1 kg slides with velocity v = 6 m/s on a frictionless horizontal surface and collides with a uniform vertical rod and sticks to it as shown. The rod is pivoted about O and swings as a result of the collision making angle \(\theta\) before momentarily coming to rest. if the rod has mass M = 2 kg, and length \(\ell\) = 1m, the value of \(\theta\) is approximately (take g = 10 m/s<sup>2</sup>)",
    img(14, 9, (520, 478, 705, 602), "a block of mass m sliding with velocity v towards the lower end of a vertical rod of mass M and length l pivoted at the top O; after the collision the rod with the block stuck to its end has swung through angle theta from the vertical")),
  opts(r"69&deg;", r"63&deg;", r"55&deg;", r"49&deg;"),
  ["B"],
  p("Angular momentum",
    r"\(mv\ell = \left(m\ell^2 + \frac{2m\ell^2}{3}\right)\omega\)",
    r"\(mv\ell = \frac{5}{3}m\ell^2\omega\)",
    r"\(\omega = \frac{3v}{5\ell}\)",
    r"\(\frac{1}{2}I\omega^2 = 2mg\frac{\ell}{2}(1-\cos\theta) + mg\ell(1-\cos\theta)\)",
    r"\(\frac{1}{2}\left(\frac{5}{3}m\ell^2\right)\frac{9v^2}{25\ell^2} = 2mg\ell\,(1-\cos\theta)\)",
    r"\(\frac{3}{5\times2}mv^2 = 2mg\ell\,(1-\cos\theta)\)",
    r"\(\frac{3}{10}\times\frac{36}{2\times10} = 1-\cos\theta\)",
    r"\(1 - \frac{27}{50} = \cos\theta\)",
    r"\(\cos\theta = \frac{23}{50}\)",
    r"\(\theta = 63^\circ\)"))

at(10)

q(15, "Thermodynamics",
  p("A balloon filled with helium (32&deg; C and 1.7 atm) bursts. Immediately afterwards the expansion of helium can be considered as :"),
  opts("reversible adiabatic", "reversible isothermal", "irreversible isothermal", "irreversible adiabatic"),
  ["D"],
  p("Theory based"))

q(16, "Dual Nature of Radiation and Matter",
  p("When the wavelength of radiation falling on a metal is changed from 500 nm to 200 nm, the maximum kinetic energy of the photoelectrons becomes three times larger. The work function of the metal is close to :"),
  opts("1.02 eV", "0.61 eV", "0.52 eV", "0.81 eV"),
  ["B"],
  p(r"\(KE_{max} = \frac{hc}{\lambda} - \phi = \frac{hc}{500} - \phi\)  ......(i)",
    r"Now, \(3KE_{max} = \frac{hc}{200} - \phi\)  ......(ii)",
    "From equation (i) and (ii)",
    r"\(\frac{(\mathrm{ii})}{(\mathrm{i})} = \frac{3}{1} = \frac{\frac{hc}{200} - \phi}{\frac{hc}{500} - \phi}\)",
    r"Put the value of hc = 1237.5 and solving \(\phi\) = 0.61 eV"))

q(17, "Current Electricity",
  p(r"Model a torch battery of length \(\ell\) to be made up of a thin cylindrical bar of radius 'a' and a concentric thin cylindrical shell of radius 'b' filled in between with an electrolyte of resistivity \(\rho\) (see figure). If the battery is connected to a resistance of value R, the maximum Joule heating in R will take place for :",
    img(17, 10, (545, 930, 675, 1105), "a cylinder of length l with a thin central bar of radius a and an outer concentric shell of radius b, the space between them filled with electrolyte of resistivity rho")),
  opts(r"\(R = \frac{\rho}{2\pi\ell}\left(\frac{b}{a}\right)\)", r"\(R = \frac{\rho}{\pi\ell}\ln\left(\frac{b}{a}\right)\)",
       r"\(R = \frac{2\rho}{\pi\ell}\ln\left(\frac{b}{a}\right)\)", r"\(R = \frac{\rho}{2\pi\ell}\ln\left(\frac{b}{a}\right)\)"),
  ["D"],
  p(img(17, 11, (205, 140, 450, 420), "the cylindrical battery with inner radius a, outer radius b, length l, and the electrolyte of resistivity rho between them"),
    "The resistance of small element",
    r"\(\Delta R = \frac{\rho\,dr}{2\pi r\ell}\)",
    r"\(R = \frac{\rho}{2\pi\ell}\int_a^b\frac{dr}{r}\)",
    r"\(R = \frac{\rho}{2\pi\ell}\ln\frac{b}{a}\)"))

at(11)

q(18, "System of Particles and Rotational Motion",
  p(r"Moment of inertia of a cylinder of mass M, length L and radius R about an axis passing through its centre and perpendicular to the axis of the cylinder is \(I = M\left(\frac{R^2}{4} + \frac{L^2}{12}\right)\). If such a cylinder is to be made for a given mass of a material, the ratio \(\frac{L}{R}\) for it to have minimum possible I is :"),
  opts(r"\(\sqrt{\frac{2}{3}}\)", r"\(\frac{2}{3}\)", r"\(\frac{3}{2}\)", r"\(\sqrt{\frac{3}{2}}\)"),
  ["D"],
  p(r"Let a cylinder of mass M, length L and radius R then let us take an elementary disc of radius R and thickness dx at a distance of x from axis OO' then moment of inertia about OO' of this element",
    img(18, 11, (210, 1045, 645, 1245), "a horizontal cylinder of radius R with a thin disc of thickness dx shaded at distance x from the dashed axis OO' through its centre"),
    r"\(dI = \frac{dmR^2}{4} + dmx^2\)",
    r"\(I = \int dI = \int\frac{dmR^2}{4} + \int_{n=-L/2}^{n=L/2}\frac{M}{L}dx\times x^2\)",
    r"\(I = \frac{MR^2}{4} + \frac{ML^2}{12}\)",
    r"\(I = \frac{M}{4}\times\frac{V}{\pi L} + \frac{ML^2}{12}\)",
    r"\(I = \frac{MV}{4\pi L} + \frac{ML^2}{12}\)",
    r"\(\frac{dI}{dL} = -\frac{mV}{4\pi L^2} + \frac{M\times2L}{12} = 0\)",
    r"\(\Rightarrow\ V = \frac{2}{3}\pi L^3\ \Rightarrow\ \pi R^2L = \frac{2}{3}\pi L^3\ \Rightarrow\ \frac{L}{R} = \sqrt{\frac{3}{2}}\)"))

at(12)

q(19, "Waves",
  p("A uniform thin rope of length 12 m and mass 6 kg hangs vertically from a rigid support and a block of mass 2 kg is attached to its free end. A transverse short wavetrain of wavelength 6 cm is produced at the lower end of the rope. What is the wavelength of the wavetrain (in cm) when it reaches the top of the rope ?"),
  opts("12", "6", "9", "3"),
  ["A"],
  p(r"\(V = f\lambda\)",
    r"\(\frac{V_1}{\lambda_1} = \frac{V_2}{\lambda_2}\)",
    r"\(\lambda_2 = \frac{V_2}{V_1}\lambda_1 = \sqrt{\frac{T_2}{T_1}}\lambda_1\)  \(T_2 = 8g\) (Top)",
    r"\(= \sqrt{\frac{8g}{2g}}\lambda_1\)  \(T_1 = 2g\) (Bottom)",
    r"\(= 2\lambda_1 = 12\) cm"))

q(20, "Alternating Current",
  p(r"A 750 Hz, 20 V (rms) source is connected to a resistance of 100 \(\Omega\), an inductance of 0.1803 H and a capacitance of 10\(\mu\)F all in series. the time in which the resistance (heat capacity \(\frac{2\,\mathrm{J}}{^\circ\mathrm{C}}\)) will get heated by 10&deg;c. (assume no loss of heat to the surroundings) is close to :"),
  opts("365 s", "418 s", "348 s", "245 s"),
  ["C"],
  p(img(20, 13, (205, 170, 580, 405), "a series circuit of a 100 ohm resistor, a 0.1803 H inductor and a 10 microfarad capacitor connected to a 20 V, 750 Hz AC source"),
    r"\(R = 100,\ X_L = L\omega = 0.1803\times750\times2\pi = 850\ \Omega,\ X_C = \frac{1}{C\omega} = \frac{1}{10^{-5}\times2\pi\times750} = 21.23\ \Omega\)",
    r"\(Z = \sqrt{R^2 + (X_L - X_C)^2}\)",
    r"\(= \sqrt{100^2 + (850-21.23)^2} = 834.77\)",
    r"\(H = i_{rms}^2Rt = (ms)\Delta t\)",
    r"\(\frac{20}{835}\times\frac{20}{835}\times100t = (2)\times10\)",
    r"\(t = 348.61\) sec"))

at(13)

q(21, "Thermal Properties of Matter",
  p(r"A Bakelite beaker has volume capacity of 500 cc at 30&deg;C. When it is partially filled with \(V_m\) volume (at 30&deg;C) of mercury, it is found that the unfilled volume of the beaker remains constant as temperature is varied. If \(\gamma_{(beaker)} = 6\times10^{-6}\ {}^\circ\mathrm{C}^{-1}\), where \(\gamma\) is the coefficient of volume expansion, then \(V_m\) (in cc) is close to ............."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(\Delta V_m = \Delta V_C\)",
    r"\(V_m\gamma_M\Delta T = V_C\gamma_C\Delta T\)",
    r"\(V_m = \frac{V_C\gamma_C}{\gamma_m} = \frac{500\times6\times10^{-6}}{1.5\times10^{-4}} = 20\) cc"))

q(22, "System of Particles and Rotational Motion",
  p("A person of 80 kg mass is standing on the rim of a circular platform of mass 200 kg rotating about its axis at 5 revolutions per minute (rpm). The person now starts moving towards the centre of the platform. What will be the rotational speed (in rpm) of the platform when the person reaches its centre...."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(\left(mR^2 + \frac{MR^2}{2}\right)\omega = \frac{MR^2}{2}\omega'\)",
    r"\(\left(80 + \frac{200}{2}\right)\times5 = \frac{200}{2}\omega'\)",
    r"\(\omega' = 9\) rev/sec."),
  note="The solution ends with \"9 rev/sec\"; the question asks for rpm and the answer 9 is in rpm.")

at(14)

q(23, "Mechanical Properties of Fluids",
  p(r"When a long glass capillary tube of radius 0.015 cm is dipped in a liquid, the liquid rises to a height of 15 cm within it. If the contact angle between the liquid and glass to close to 0&deg;, the surface tension of the liquid, in milliNewton m<sup>&minus;1</sup>, is [\(\rho_{(liquid)} = 900\) kgm<sup>&minus;3</sup>, g = 10 ms<sup>&minus;2</sup>] (Given answer in closed integer)"),
  [],
  {"value": 101, "tolerance": 0},
  p(r"\(\frac{2T}{r} = h\rho g\)",
    r"\(T = \frac{rh\rho g}{2} = \frac{15\times10^{-5}\times15\times10^{-2}\times900\times10}{2} = 101\) milliNewton m<sup>&minus;1</sup>"))

q(24, "Ray Optics and Optical Instruments",
  p(r"An observer can see through a small hole on the side of a jar (radius 15 cm) at a point at height of 15 cm from the bottom (see figure). The hole is at a height of 45 cm. When the jar is filled with a liquid up to a height of 30 cm the same observer can see the edge at the bottom of the jar. If the refractive index of the liquid is \(\frac{N}{100}\), where N is an integer, the value of N is",
    img(24, 14, (500, 770, 722, 982), "an empty jar of radius 15 cm with an eye looking through a small hole in the left wall, 45 cm above the bottom, along a line to a point on the right wall 15 cm above the bottom")),
  [],
  {"value": 158, "tolerance": 0},
  p(img(24, 15, (215, 150, 625, 460), "the jar filled with liquid to 30 cm: the ray from the eye meets the liquid surface at the centre of the jar's width, with angle of refraction r outside and angle of incidence i inside, the ray running down to the bottom edge, with the point P at 15 cm height and 45 degrees marked"),
    "From Snell's Law",
    r"\(\mu\times\sin i = 1\times\sin r\)",
    r"\(\mu\times\frac{15}{\sqrt{15^2+30^2}} = 1\times\sin45^\circ\)",
    r"\(\mu = \sqrt{\frac{5}{2}} = 158\times10^{-2}\)"))

at(15)

q(25, "Work, Energy and Power",
  p("A cricket ball of mass 0.15 kg is thrown vertically up by a bowling machine so that it rises to a maximum height of 20 m after leaving the machine. If the part pushing the ball applies a constant force F on the ball and moves horizontally a distance of 0.2 m while launching the ball, the value of F (in N) is (g = 10 ms<sup>&minus;2</sup>)"),
  [],
  {"value": 150, "tolerance": 0},
  p("From work energy theorem F(0.2) &minus; mg(20) = 0",
    r"\(F = mg\frac{(20)}{0.2}\)",
    r"\(= mg\left(\frac{200}{2}\right)\)",
    r"\(= 0.15\times10\times\frac{200}{2}\)",
    r"\(= 150.00\) N"))

paper.save()
