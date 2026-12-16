"""NEET (UG) 2016 Phase 1 (AIPMT, 1 May 2016), code C, Physics (Q91 - Q135 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-cc-phy")
q, img, at = paper.q, paper.img, paper.at

at(35)

q(91, "Laws of Motion",
  p("What is the minimum velocity with which a body of mass m must enter a vertical loop of radius R so that it can complete the loop ?"),
  opts(r"\(\sqrt{5gR}\)", r"\(\sqrt{gR}\)", r"\(\sqrt{2gR}\)", r"\(\sqrt{3gR}\)"),
  ["A"],
  p(r"To complete the vertical loop, the minimum speed required at the lowest point = \(\sqrt{5gR}\)"))

q(92, "Motion in a Plane",
  p("If the magnitude of sum of two vectors is equal to the magnitude of difference of the two vectors, the angle between these vectors is :"),
  opts(r"\(180^\circ\)", r"\(0^\circ\)", r"\(90^\circ\)", r"\(45^\circ\)"),
  ["C"],
  p(r"\(|\vec{A} + \vec{B}| = |\vec{A} - \vec{B}|\)",
    r"\(A^2 + B^2 + 2AB\cos\theta = A^2 + B^2 - 2AB\cos\theta\)",
    r"\(2\cos\theta = 0 \Rightarrow \theta = 90^\circ\)"))

q(93, "Gravitation",
  p(r"At what height from the surface of earth the gravitational potential and the value of g are \(-5.4 \times 10^7\) J kg<sup>-2</sup> and 6.0 ms<sup>-2</sup> respectively ? Take the radius of earth as 6400 km."),
  opts("2000 km", "2600 km", "1600 km", "1400 km"),
  ["B"],
  p(r"\(-\frac{GM}{r} = -5.4 \times 10^7\)",
    r"\(\frac{GM}{r^2} = 6\)",
    "dividing both the equations, r = 9000 km.",
    "so height from the surface = 9000 - 6400 = 2600 km"))

q(94, "Electromagnetic Induction",
  p("A long solenoid has 1000 turns. When a current of 4A flows through it, the magnetic flux linked with each turn of the solenoid is \\(4 \\times 10^{-3}\\) Wb. The self-inductance of the solenoid is"),
  opts("1H", "4H", "3 H", "2H"),
  ["A"],
  p(r"\(\phi_{self} = Li\)",
    r"\((4 \times 10^{-3})(1000) = (L)(4)\)",
    "L = 1 Henry"))

at(36)

q(95, "Alternating Current",
  p(r"An inductor 20 mH, a capacitor 50 \(\mu\)F and a resistor 40\(\Omega\) are connected in series across a source of emf V = 10 sin 340t. The power loss in A.C. circuit is"),
  opts("0.89 W", "0.51 W", "0.67W", "0.76W"),
  ["B"],
  p(r"\(L\omega = 6.8\ \Omega\), \(\frac{1}{C\omega} = 58.8\ \Omega\), R = 40 \(\Omega\)",
    r"So \(|Z| = \sqrt{(40)^2 + (58.8 - 6.8)^2} = 65\)",
    r"\(i_0 = \frac{V_0}{|Z|} = \frac{10}{65}\) A \(\Rightarrow i_{rms} = \frac{i_0}{\sqrt{2}} = \frac{10}{65\sqrt{2}}\)",
    r"\(P_{loss} = i_{rms}^2 R = \left(\frac{10}{65\sqrt{2}}\right)^2 \times 40 = 0.46\) watt",
    "So the nearest answer will be (2)"))

q(96, "Electric Charges and Fields",
  p(r"Two identical charged spheres suspended from a common point by two mass less strings of lengths \(\ell\), are initially at a distance d(d &lt;&lt; \(\ell\)) apart because of their mutual repulsion. The charges begin to leak from both the spheres at a constant rate. As a result, the spheres approach each other with a velocity v. Then v varies as a function of the distance x between the spheres, as :"),
  opts(r"\(v \propto x^{-1}\)", r"\(v \propto x^{1/2}\)", r"\(v \propto x\)", r"\(v \propto x^{-1/2}\)"),
  ["D"],
  p(img(96, 37, (205, 185, 560, 480), "two charged spheres hanging from strings of length l, each acted on by tension T, weight mg and the repulsion kq^2/x^2, a distance x apart"),
    r"\(T\sin\theta = \frac{kq^2}{x^2}\)",
    r"\(T\cos\theta = mg\)",
    "Dividing the equations",
    r"\(\tan\theta = \frac{kq^2}{mgx^2}\), here \(\tan\theta \approx \sin\theta = \frac{x}{2\ell}\)",
    r"\(\Rightarrow \frac{x}{2\ell} = \frac{kq^2}{mgx^2} \Rightarrow q \propto x^{3/2}\)",
    r"\(\Rightarrow \frac{dq}{dt} \propto \frac{3}{2}x^{1/2}\left(\frac{dx}{dt}\right) \Rightarrow \frac{dx}{dt} \propto x^{-1/2}\)"))

at(37)

q(97, "Electrostatic Potential and Capacitance",
  p(img(97, 37, (205, 880, 560, 1080), "a battery V connected to a 2 microfarad capacitor, with a switch that can be turned to position 1 (battery) or position 2 (an 8 microfarad capacitor in parallel)"),
    r"A capacitor of 2\(\mu\)F is charged as shown in the diagram. When the switch S is turned to position 2, the percentage of its stored energy dissipated is :"),
  opts("80%", "0%", "20%", "75%"),
  ["A"],
  p(r"Initial energy stored in the 2\(\mu\)F capacitor is \(= \frac{1}{2}(2\mu)V^2 = V^2\ \mu\)J",
    r"Energy loss \(= \frac{C_1C_2}{2(C_1 + C_2)}(V_1 - V_2)^2 = \frac{(2\mu)(8\mu)}{2(2\mu + 8\mu)}(V - 0)^2\)",
    r"\(E_{loss} = \frac{5}{4}V^2\ \mu\)J",
    r"% loss \(= \frac{5/4\,V^2}{V^2} \times 100 = 80\%\)"))

at(38)

q(98, "Motion in a Plane",
  p(r"A particle moves so that its position vector is given by \(\vec{r} = \cos\omega t\,\hat{x} + \sin\omega t\,\hat{y}\). Where \(\omega\) is a constant. Which of the following is true?"),
  opts(r"Velocity is perpendicular to \(\vec{r}\) and acceleration is directed away from the origin.",
       r"Velocity and acceleration both are perpendicular to \(\vec{r}\).",
       r"Velocity is acceleration both are parallel to \(\vec{r}\).",
       r"Velocity is perpendicular to \(\vec{r}\) and acceleration is directed towards the origin."),
  ["D"],
  p(r"\(\vec{r} = \cos\omega t\,\hat{i} + \sin\omega t\,\hat{j}\)",
    r"\(\vec{V} = \frac{d\vec{r}}{dt} = -\omega\sin\omega t\,\hat{i} + \omega\cos\omega t\,\hat{j}\)",
    r"\(\vec{a} = \frac{d\vec{V}}{dt} = -\omega^2\cos\omega t\,\hat{i} - \omega^2\sin\omega t\,\hat{j}\)",
    r"since \(\vec{r}\cdot\vec{V} = 0\) so \(\vec{r} \perp \vec{V}\)",
    r"and \(\vec{a} = -\omega^2\vec{r}\)",
    r"so \(\vec{a}\) will be always aiming towards the origin."))

at(39)

q(99, "System of Particles and Rotational Motion",
  p(r"From a disc of radius R and mass M, a circular hole of diameter R, whose rim passes through the centre is cut. What is the moment of inertia of the remaining part of the disc about at perpendicular axis, passing through the centre ?"),
  opts(r"\(9MR^2/32\)", r"\(15MR^2/32\)", r"\(13MR^2/32\)", r"\(11\ MR^2/32\)"),
  ["C"],
  p(img(99, 39, (205, 630, 880, 830), "a disc of mass M and radius R with a circular hole of diameter R whose rim passes through the centre, equal to the full disc minus a disc of mass M/4 and radius R/2 whose centre is R/2 from the centre"),
    r"\(I_1 = \frac{MR^2}{2}\)",
    r"\(I_2 = \frac{\left(\frac{M}{4}\right)\left(\frac{R}{2}\right)^2}{2} + \left(\frac{M}{4}\right)\left(\frac{R}{2}\right)^2 = \frac{3MR^2}{32}\)",
    r"\(I_{net} = I_1 - I_2 = \frac{MR^2}{2} - \frac{3MR^2}{32} = \frac{13MR^2}{32}\)"))

q(100, "Gravitation",
  p(r"The ratio of escape velocity at earth (\(v_e\)) to the escape velocity at a planet (\(v_p\)) whose radius and mean density are twice as that of earth is :"),
  opts(r"\(1 : \sqrt{2}\)", r"\(1 : 2\)", r"\(1 : 2\sqrt{2}\)", r"\(1 : 4\)"),
  ["C"],
  p(r"\(V_e = \sqrt{\frac{2GM}{R}} = \sqrt{\frac{2G \times \rho \times \frac{4}{3}\pi R^3}{R}}\)",
    r"\(\Rightarrow V_e \propto R\sqrt{\rho}\)",
    r"\(\frac{V_1}{V_2} = \frac{R_1\sqrt{\rho_1}}{R_2\sqrt{\rho_2}} \Rightarrow \frac{V_1}{V_2} = \frac{1}{2\sqrt{2}}\)"))

at(40)

q(101, "Current Electricity",
  p("A potentiometer wire is 100 cm long and a constant potential difference is maintained across it. Two cells are connected in series first to support one another and then in opposite direction. The balance points are obtained at 50 cm and 10 cm from the positive end of the wire in the two cases. The ratio of emf's is :"),
  opts("3 : 2", "5 : 1", "5 : 4", "3 : 4"),
  ["A"],
  p(r"\(E_1 + E_2 = K(50)\)",
    r"\(E_1 - E_2 = K(10)\)",
    r"\(\frac{E_1 + E_2}{E_1 - E_2} = \frac{5}{1} \Rightarrow \frac{E_1}{E_2} = \frac{3}{2}\)"))

q(102, "Waves",
  p(r"A siren emitting a sound of frequency 800 Hz moves away from an observer towards a cliff at a speed of 15 ms<sup>-1</sup>. Then, the frequency of sound that the observer hears in the echo reflected from the cliff is : (Take velocity of sound in air = 330 ms<sup>-1</sup>)"),
  opts("885 Hz", "765 Hz", "800 Hz", "838 Hz"),
  ["D"],
  p(img(102, 41, (205, 105, 890, 310), "an observer standing behind a siren moving at 15 m/s towards a cliff, the sound travelling to the cliff and the echo coming back to the observer"),
    "Frequency at the wall will be",
    r"\(f' = f_0\left(\frac{v - v_0}{v - v_s}\right) = 800\left(\frac{330 - 0}{330 - 15}\right)\)",
    r"\(f' = 800\left(\frac{330}{315}\right) = 838\) Hz",
    "Since the observer and the wall are stationary so frequency of echo observed by the observer will also be 838 Hz."))

at(41)

q(103, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("To get output 1 for the following circuit, the correct choice for the input is :",
    img(103, 41, (200, 635, 640, 740), "a logic circuit in which inputs A and B feed an OR gate, whose output and input C feed an AND gate with output Y")),
  opts("A = 1, B = 0, C = 1", "A = 0, B = 1, C = 0", "A = 1, B = 0, C = 0", "A = 1, B = 1, C = 0"),
  ["A"],
  p(img(103, 41, (200, 1040, 730, 1190), "the same circuit with A = 1, B = 0, C = 1: the OR gate gives 0 + 1 = 1 and the AND gate gives 1.1 = 1"),
    "So ans will be (1)"))

at(42)

q(104, "Wave Optics",
  p(r"In a diffraction pattern due to a single slit of width 'a' the first minimum is observed at an angle \(30^\circ\) when light of wavelength 5000 \(\mathrm{\AA}\) is incident on the slit. The first secondary maximum is observed at an angle of :"),
  opts(r"\(\sin^{-1}\left(\frac{3}{4}\right)\)", r"\(\sin^{-1}\left(\frac{1}{4}\right)\)", r"\(\sin^{-1}\left(\frac{2}{3}\right)\)", r"\(\sin^{-1}\left(\frac{2}{3}\right)\)"),
  ["A"],
  p(r"Path difference between the extreme rays at first minima = \(a\sin\theta = \lambda\)",
    r"\(a\sin(30^\circ) = \lambda \Rightarrow a = 2\lambda\)",
    r"Path difference between the extreme rays at first secondary maxima = \(a\sin\theta' = \frac{3\lambda}{2}\)",
    r"\((2\lambda)\sin\theta' = \frac{3\lambda}{2} \Rightarrow \theta' = \sin^{-1}\left(\frac{3}{4}\right)\)"))

q(105, "Dual Nature of Radiation and Matter",
  p(r"When a metallic surface is illuminated with radiation of wavelength \(\lambda\), the stopping potential is V. If the same surface is illuminated with radiation of wavelength \(2\lambda\), the stopping potential is \(\frac{V}{4}\). The threshold wavelength for the metallic surface is :"),
  opts(r"\(3\lambda\)", r"\(4\lambda\)", r"\(5\lambda\)", r"\(\frac{5}{2}\lambda\)"),
  ["A"],
  p(r"\(KE_{max} = eV_{st} = \frac{hc}{\lambda} - \psi\)",
    r"\(eV = \frac{hc}{\lambda} - \psi\) ...(i)",
    r"\(e\left(\frac{V}{4}\right) = \frac{hc}{2\lambda} - \psi\) ...(ii)",
    r"Solving equation (i) and (ii): \(\psi = \frac{hc}{3\lambda} = \frac{hc}{\lambda_{th}} \Rightarrow \lambda_{th} = 3\lambda\)"))

at(43)

q(106, "Atoms",
  p(r"When an \(\alpha\)-particle of mass 'm' moving with velocity 'v' bombards on a heavy nucleus of charge 'Ze' its distance of closest approach from the nucleus depends on m as :"),
  opts(r"\(m\)", r"\(\frac{1}{m}\)", r"\(\frac{1}{\sqrt{m}}\)", r"\(\frac{1}{m^2}\)"),
  ["B"],
  p("At closest approach KE gets converted to PE",
    r"\(\frac{1}{2}mV^2 = \frac{k(2e)(ze)}{r} \Rightarrow m \propto \frac{1}{r}\) or \(r \propto \frac{1}{m}\)"))

q(107, "Ray Optics and Optical Instruments",
  p("Match the corresponding entries of column-1 with column-2. [Where m is the magnification produced by the mirror]",
    "<table><thead><tr><th>Column-1</th><th>Column-2</th></tr></thead><tbody>"
    r"<tr><td>(A) \(m = -2\)</td><td>(a) Convex mirror</td></tr>"
    r"<tr><td>(B) \(m = -\frac{1}{2}\)</td><td>(b) Concave mirror</td></tr>"
    r"<tr><td>(C) \(m = +2\)</td><td>(c) Real image</td></tr>"
    r"<tr><td>(D) \(m = +\frac{1}{2}\)</td><td>(d) Virtual image</td></tr>"
    "</tbody></table>"),
  opts("A \\(\\rightarrow\\) c and d; B \\(\\rightarrow\\) b and d; C \\(\\rightarrow\\) b and c; D \\(\\rightarrow\\) a and d",
       "A \\(\\rightarrow\\) b and c; B \\(\\rightarrow\\) b and c; C \\(\\rightarrow\\) b and d; D \\(\\rightarrow\\) a and d",
       "A \\(\\rightarrow\\) a and c; B \\(\\rightarrow\\) a and d; C \\(\\rightarrow\\) a and b; D \\(\\rightarrow\\) c and d",
       "A \\(\\rightarrow\\) a and d; B \\(\\rightarrow\\) b and c; C \\(\\rightarrow\\) b and d; D \\(\\rightarrow\\) b and c"),
  ["B"],
  p(r"(A) m = -2, so image is magnified and inverted. Which is possible only for concave mirror. Since image is inverted so it will be real.",
    r"(B) \(m = -\frac{1}{2}\), so image is inverted and diminished. Since image is inverted, so it will be real, and the mirror will be concave.",
    "(C) m = +2, image is magnified so the mirror will be concave. Image is erect so it will be virtual.",
    r"(D) \(m = +\frac{1}{2}\), image is erect so image will be virtual. Image is virtual and diminished, so the mirror should be convex.",
    "Ans. will be (2)"))

at(44)

q(108, "Work, Energy and Power",
  p("A particle of mass 10 g moves along a circle of radius 6.4 cm with a constant tangential acceleration. What is the magnitude of this acceleration if the kinetic energy of the particle becomes equal to \\(8 \\times 10^{-4}\\) J by the end of the second revolution after the beginning of the motion ?"),
  opts(r"0.2 m/s<sup>2</sup>", r"0.1 m/s<sup>2</sup>", r"0.15 m/s<sup>2</sup>", r"0.18 m/s<sup>2</sup>"),
  ["B"],
  p(r"\(W_{all} = \Delta KE\)",
    r"\((ma_t)(s) = \frac{1}{2}mv^2\)",
    r"\((10 \times 10^{-3})(a_t)(4\pi \times 6.4 \times 10^{-2}) = 8 \times 10^{-4}\)",
    r"\(\Rightarrow a_t = 0.1\) m/s<sup>2</sup>",
    "Ans. will be (2)"))

q(109, "Alternating Current",
  p(r"A small signal voltage \(V(t) = V_0\sin\omega t\) is applied across an ideal capacitor C :"),
  opts(r"Current \(I(t)\), leads voltage \(V(t)\) by \(180^\circ\)",
       r"Current \(I(t)\), lags voltage \(V(t)\) by \(90^\circ\)",
       "Over a full cycle the capacitor C does not consume any energy from the voltage source.",
       r"Current \(I(t)\) is in phase with voltage \(V(t)\)"),
  ["C"],
  p("Capacitor does not consume energy effectively over full cycles"))

at(45)

q(110, "System of Particles and Rotational Motion",
  p("A disk and a sphere of same radius but different masses roll off on two inclined planes of the same altitude and length. Which one of the two objects gets to the bottom of the plane first ?"),
  opts("Depends on their masses", "Disk", "Sphere", "both reach at the same time"),
  ["C"],
  p("Time does not depend on mass, else",
    r"\(t \propto \sqrt{\left(1 + \frac{k^2}{R^2}\right)}\)",
    r"\(\frac{k^2}{R^2}\) is least for sphere and hence least time is taken by sphere"))

q(111, "Thermal Properties of Matter",
  p(r"Coefficient of linear expansion of brass and steel rods are \(\alpha_1\) and \(\alpha_2\). Lengths of brass and steel rods are \(\ell_1\) and \(\ell_2\) respectively. If \((\ell_2 - \ell_1)\) is maintained same at all temperatures, which one of the following relations holds good ?"),
  opts(r"\(\alpha_1\ell_1 = \alpha_2\ell_2\)", r"\(\alpha_1\ell_2 = \alpha_2\ell_1\)", r"\(\alpha_1\ell_2^2 = \alpha_2\ell_1^2\)", r"\(\alpha_1^2\ell_2 = \alpha_2^2\ell_1\)"),
  ["A"],
  p(r"\(\ell_2' = \ell_2(1 + \alpha_2\Delta\theta)\)",
    r"\(\ell_1' = \ell_1(1 + \alpha_1\Delta\theta)\)",
    r"\(\ell_2' - \ell_1' = (\ell_2 - \ell_1) + (\alpha_2\ell_2 - \alpha_1\ell_1)\Delta\theta\)",
    "As the length difference is independent of temperature difference hence",
    r"\(\alpha_2\ell_2 - \alpha_1\ell_1 = 0 \Rightarrow \alpha_2\ell_2 = \alpha_1\ell_1\)"))

q(112, "Ray Optics and Optical Instruments",
  p("A astronomical telescope has objective and eyepiece of focal lengths 40 cm and 4 cm respectively. To view an object 200 cm away from the objective, the lenses must be separated by a distance :"),
  opts("54.0 cm", "37.3 cm", "46.0 cm", "50.0 cm"),
  ["A"],
  p(r"Tube length = \(v_0 + f_e\)",
    r"for objective \(\frac{1}{v_0} - \frac{1}{u_0} = \frac{1}{f}\)",
    r"put \(u_0 = -200\) and f = 40 cm we get \(v_0 = 50\) cm",
    r"\(\Rightarrow L = 54\) cm"))

at(46)

q(113, "System of Particles and Rotational Motion",
  p(r"A uniform circular disc of radius 50 cm at rest is free to turn about an axis which is perpendicular to its plane and passes through its centre. It is subjected to a torque which produces a constant angular acceleration of 2.0 rad s<sup>-2</sup>. Its net acceleration in ms<sup>-2</sup> at the end of 2.0 s is approximately :"),
  opts("3.0", "8.0", "7.0", "6.0"),
  ["B"],
  p("The angular speed of disc increases with time, and hence centripetal acceleration",
    r"also \(a_{net} = \sqrt{a_t^2 + a_c^2}\)",
    r"\(a_c = \frac{v^2}{R}\)",
    "v = tangential speed, R = Radius = 0.5 m",
    "v = 2 m/s at t = 2",
    r"\(\Rightarrow a_c = 8\) m/s<sup>2</sup>; \(a_t = R\alpha = (0.5)(2)\)",
    r"\(\Rightarrow a_{net} = \sqrt{8^2 + 1^2} \simeq 8\)"))

q(114, "Thermodynamics",
  p(r"A refrigerator works between \(4^\circ\)C and \(30^\circ\)C. It is required to remove 600 calories of heat every second in order to keep the temperature of the refrigerated space constant. The power required is : (Take 1 cal = 4.2 Joules)"),
  opts("2365 W", "2.365 W", "23.65 W", "236.5 W"),
  ["D"],
  p(r"C.O.P. \(= \frac{\text{Heat extracted}}{\text{effort put}} = \frac{T_2}{T_1 - T_2}\); \((T_2 &lt; T_1)\)",
    "for 1 second analysis",
    r"\(\Rightarrow \frac{(600)(4.2)}{\text{Effort put}} = \frac{277}{26}\)",
    r"\(\Rightarrow\) Effort put = 236.5 J \(\Rightarrow\) Power = 236.5 watt"))

at(47)

q(115, "Thermodynamics",
  p("A gas is compressed isothermally to half its initial volume. The same gas is compressed separately through an adiabatic process until its volume is again reduced to half. Then :"),
  opts("Which of the case (whether compression through isothermal or through adiabatic process) requires more work will depend upon the atomicity of the gas",
       "Compressing the gas isothermally will require more work to be done",
       "Compressing the gas through adiabatic process will require more work to be done",
       "Compressing the gas isothermally or adiabatically will require the same amount of work"),
  ["C"],
  p("Directly from graph the magnitude of work done = Area under p-V plot is larger for adiabatic compression",
    img(115, 47, (205, 615, 430, 795), "p-V graph with an isothermal and a steeper adiabatic curve both going from volume Vi to Vf, the area under the adiabatic curve being larger")))

q(116, "Wave Optics",
  p(r"The intensity at the maximum in Young's double slit experiment is \(I_0\). Distance between two slits is \(d = 5\lambda\), where \(\lambda\) is the wavelength of light used is the experiment. What will be the intensity in front of one of the slits on the screen placed at a distance D = 10d ?"),
  opts(r"\(\frac{I_0}{2}\)", r"\(I_0\)", r"\(\frac{I_0}{4}\)", r"\(\frac{3}{4}I_0\)"),
  ["A"],
  p(r"\(I = I_{max}\cos^2\left(\frac{\pi y}{\beta}\right) \Rightarrow \beta = \frac{D\lambda}{d} = 10\lambda\)",
    "y for a position in front of a slit",
    r"\(\frac{\beta}{2} = \left(\frac{5\lambda}{2}\right) = 2.5\lambda \Rightarrow I = I_0\cos^2\left(\frac{\pi(2.5\lambda)}{10\lambda}\right)\)",
    r"\(= I_0\cos^2\left(\frac{\pi}{4}\right) = \frac{I_0}{2}\)"))

at(48)

q(117, "Mechanical Properties of Fluids",
  p(r"Two non-mixing liquids of densities \(\rho\) and \(n\rho\) (n &gt; 1) are put in container. The height of each liquid is h. A solid cylinder of length L and density d is put in this container. The cylinder floats with its axis vertical and length \(pL\) (p &lt; 1) in the denser liquid. The density d is equal to"),
  opts(r"\(\{1 + (n - 1)p\}\rho\)", r"\(\{1 + (n + 1)p\}\rho\)", r"\(\{2 + (n + 1)p\}\rho\)", r"\(\{2 + (n - 1)p\}\rho\)"),
  ["A"],
  p(img(117, 48, (210, 345, 480, 545), "a cylinder floating upright across the interface of a liquid of density rho above and a liquid of density n rho below, with length L - pL in the upper liquid and pL in the lower"),
    "wt. of body = upthrust by the two liquids",
    "If A = Area of section then",
    r"\((d\,A\,L)g = [\rho A(L - pL) + n\rho A pL]g\)",
    "On solving",
    r"\(\Rightarrow d = (1 + (n - 1)p)\rho\)"))

q(118, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Consider the junction diode as ideal. The value of current flowing through AB is :",
    img(118, 48, (440, 775, 780, 850), "a circuit with point A at +4 V, an ideal junction diode and a 1 kilo-ohm resistor in series, ending at point B at -6 V")),
  opts(r"\(10^{-3}\) A", "0 A", r"\(10^{-2}\) A", r"\(10^{-1}\) A"),
  ["C"],
  p("For diode as ideal",
    r"\(i = \frac{\Delta V}{R} = \frac{4 - (-6)}{10^3} = 10^{-2}\) A"))

q(119, "Laws of Motion",
  p(r"A car is negotiating a curved road of radius R. The road is banked at an angle \(\theta\). The coefficient of friction between the tyres of the care and the road is \(\mu_s\). The maximum safe velocity on this road is:"),
  opts(r"\(\sqrt{\frac{g}{R^2}\,\frac{\mu_s + \tan\theta}{1 - \mu_s\tan\theta}}\)",
       r"\(\sqrt{gR^2\,\frac{\mu_s + \tan\theta}{1 - \mu_s\tan\theta}}\)",
       r"\(\sqrt{gR\,\frac{\mu_s + \tan\theta}{1 - \mu_s\tan\theta}}\)",
       r"\(\sqrt{\frac{g}{R}\,\frac{\mu_s + \tan\theta}{1 - \mu_s\tan\theta}}\)"),
  ["C"],
  p("For maximum speed the tendency of body is to slip up the incline",
    r"hence \(\frac{V_{max}^2}{Rg} = \frac{\tan\theta + \mu}{1 - \mu\tan\theta}\)",
    r"or \(V_{max} = \sqrt{Rg\left(\frac{\tan\theta + \mu}{1 - \mu\tan\theta}\right)}\)"),
  note="Option denominators are printed '1 - mu_s + tan(theta)' in the source (a typo); written as 1 - mu_s tan(theta), matching the solution.")

at(49)

q(120, "Moving Charges and Magnetism",
  p(r"A long straight wire of radius a carries a steady current I. The current is uniformly distributed over its cross-section. The ratio of the magnetic fields B and B', at radial distances \(\frac{a}{2}\) and 2a respectively, from the axis of the wire is:"),
  opts("4", r"\(\frac{1}{4}\)", r"\(\frac{1}{2}\)", "1"),
  ["D"],
  p("If r = radial separation",
    r"\(B = B_{inside} = \left(\frac{\mu_0 i}{2\pi R^2}\right)r = \frac{\mu_0 i}{(2\pi R^2)}\left(\frac{R}{2}\right) = \frac{\mu_0 i}{2\pi R}\left(\frac{1}{2}\right)\)",
    r"\(B' = B_{outside} = \frac{\mu_0 i}{2\pi r} = \frac{\mu_0 i}{2\pi R}\left(\frac{1}{2}\right) \Rightarrow B : B' = 1 : 1\)"))

q(121, "Atoms",
  p(r"Given the value of Rydberg constant is \(10^7\) m<sup>-1</sup>, the wave number of the last line of the Balmer series in hydrogen spectrum will be :"),
  opts(r"\(2.5 \times 10^7\) m<sup>-1</sup>", r"\(0.025 \times 10^4\) m<sup>-1</sup>", r"\(0.5 \times 10^7\) m<sup>-1</sup>", r"\(0.25 \times 10^7\) m<sup>-1</sup>"),
  ["D"],
  p(r"\(\frac{1}{\lambda} = R\left(\frac{1}{2^2} - \frac{1}{\infty^2}\right) \Rightarrow\) wave number \(= \frac{10^7\ \mathrm{m}^{-1}}{4}\)"))

q(122, "Motion in a Straight Line",
  p(r"If the velocity of a particle is \(v = At + Bt^2\), where A and B are constants, then the distance travelled by it between 1s and 2s is"),
  opts(r"\(\frac{A}{2} + \frac{B}{3}\)", r"\(\frac{3}{2}A + B\)", r"\(3A + 7B\)", r"\(\frac{3}{2}A + \frac{7}{3}B\)"),
  ["D"],
  p("Distance",
    r"\(s = \int_1^2 v\,dt = \int_1^2 (At + Bt^2)\,dt = \frac{3A}{2} + \frac{7B}{3}\)"))

at(50)

q(123, "Ray Optics and Optical Instruments",
  p(r"The angle of incidence for a ray of light at a refracting surface of a prism is \(45^\circ\). The angle of prism is \(60^\circ\). If the ray suffers minimum deviation through the prism, the angle of minimum deviation and refractive index of the material of the prism respectively, are"),
  opts(r"\(30^\circ;\ \frac{1}{\sqrt{2}}\)", r"\(45^\circ;\ \frac{1}{\sqrt{2}}\)", r"\(30^\circ;\ \sqrt{2}\)", r"\(45^\circ;\ \sqrt{2}\)"),
  ["C"],
  p(r"Given A = 60 and i = e = 45",
    r"\(\delta_{min} = i + e - A = 45 + 45 - 60 = 30\)",
    r"\(\mu = \frac{\sin\left(\frac{\delta_m + A}{2}\right)}{\sin\left(\frac{A}{2}\right)} = \sqrt{2}\)"))

q(124, "Kinetic Theory",
  p(r"The molecules of a given mass of a gas have r.m.s. velocity of 200 ms<sup>-1</sup> at \(27^\circ\)C and \(1.0 \times 10^5\) Nm<sup>-2</sup> pressure. When the temperature and pressure of the gas are respectively, \(127^\circ\)C and \(0.05 \times 10^5\) Nm<sup>-2</sup>, the r.m.s. velocity of its molecules in ms<sup>-1</sup> is :"),
  opts(r"\(\frac{100}{3}\)", r"\(100\sqrt{2}\)", r"\(\frac{400}{\sqrt{3}}\)", r"\(\frac{100\sqrt{2}}{3}\)"),
  ["C"],
  p(r"\(V_{RMS} = \sqrt{\frac{3RT}{M_0}}\)",
    r"\(\frac{V_1}{V_2} = \sqrt{\frac{T_1}{T_2}}\)",
    r"\(\frac{200}{V_2} = \sqrt{\frac{300}{400}} \Rightarrow V_2 = \frac{400}{\sqrt{3}}\)"))

at(51)

q(125, "Waves",
  p("An air column, closed at one end and open at the other, resonates with a tuning fork when the smallest length of the column is 50 cm. The next larger length of the column resonating with the same tuning fork is:"),
  opts("200 cm", "66.7 cm", "100 cm", "150 cm"),
  ["D"],
  p(img(125, 51, (205, 340, 530, 740), "displacement patterns in a closed pipe: the first harmonic with length lambda/4 and the third harmonic with length 3 lambda/4"),
    r"First harmonic at \(\frac{\lambda}{4}\)",
    r"3rd harmonic \(\frac{3\lambda}{4}\)",
    "1st length = 50 cm",
    "3rd harmonic length 150 cm"))

q(126, "Magnetism and Matter",
  p("The magnetic susceptibility negative for"),
  opts("paramagnetic and ferromagnetic materials", "diamagnetic material only", "paramagnetic material only", "ferromagnetic material only"),
  ["B"],
  p(r"\(\mu_r = 1 + \chi\)",
    "appropriate is diamagnetic"))

q(127, "Dual Nature of Radiation and Matter",
  p("An electron of mass m and a photon have same energy E. The ratio of de-Broglie wavelengths associated with them is:"),
  opts(r"\(\frac{1}{c}\left(\frac{2m}{E}\right)^{\frac{1}{2}}\)", r"\(\frac{1}{c}\left(\frac{E}{2m}\right)^{\frac{1}{2}}\)", r"\(\left(\frac{E}{2m}\right)^{\frac{1}{2}}\)", r"\(c(2mE)^{1/2}\)"),
  ["B"],
  p(r"\(\lambda_{electron} = \frac{h}{\sqrt{2mE}}\) ...(1)",
    r"For \(\lambda_{photon}\): \(E = h\nu = \frac{hc}{\lambda_{photon}}\) ...(2)",
    r"from these two, the ratio obtained by dividing (1) by (2): \(\lambda_1 : \lambda_2 = \frac{1}{c}\left[\frac{E}{2m}\right]^{1/2}\)"))

at(52)

q(128, "Work, Energy and Power",
  p(r"A body of mass 1 kg begins to move under the action of a time dependent force \(\vec{F} = (2t\hat{i} + 3t^2\hat{j})\)N, when \(\hat{i}\) and \(\hat{j}\) are unit vectors along x and y axis. What power will be developed by the force at the time t ?"),
  opts(r"\((2t^3 + 3t^5)\)W", r"\((2t^3 + 3t^3)\)W", r"\((2t^2 + 4t^3)\)W", r"\((2t^3 + 3t^4)\)W"),
  ["A"],
  p("M = 1 kg",
    r"\(\vec{a} = \frac{\vec{F}}{M} = \frac{2t}{1}\hat{i} + \frac{3t^2}{1}\hat{j}\)",
    r"\(\vec{V} = \int a\,dt = \int 2t\,dt\,\hat{i} + \int 3t^2\,dt\,\hat{j}\)",
    r"\(\vec{V} = t^2\hat{i} + t^3\hat{j}\)",
    r"Power \(= \vec{F}\cdot\vec{V} = (2t\hat{i} + 3t^2\hat{j})\cdot(t^2\hat{i} + t^3\hat{j})\)",
    r"power \(= 2t^3 + 3t^5\)"))

q(129, "Current Electricity",
  p(r"The charge flowing through a resistance R varies with time t as \(Q = at - bt^2\), where a and b are positive constants. The total heat produced in R is :"),
  opts(r"\(\frac{a^3R}{b}\)", r"\(\frac{a^3R}{6b}\)", r"\(\frac{a^3R}{3b}\)", r"\(\frac{a^3R}{2b}\)"),
  ["B"],
  p(r"\(Q = at - bt^2\)",
    r"\(i = \frac{dQ}{dt} = a - 2bt\); \(i = 0 \Rightarrow t = \frac{a}{2b}\)",
    r"\(H = \int_0^{t} i^2R\,dt = \int_0^{a/2b}(a - 2bt)^2R\,dt = R\left(a^2t + \frac{4b^2t^3}{3} - \frac{4bat^2}{2}\right)\)",
    r"Put \(t = \frac{a}{2b} \Rightarrow H = \frac{a^3R}{6b}\)"))

at(53)

q(130, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A npn transistor is connected in common emitter configuration in a given amplifier. A load resistance of 800 \(\Omega\) is connected in the collector circuit and the voltage drop across it is 0.8 V. If the current amplification factor is 0.96 and the input resistance of the circuit is 192\(\Omega\), the voltage gain and the power gain of the amplifier will respectively be :"),
  opts("4, 3.69", "4, 3.84", "3.69, 3.84", "4, 4"),
  ["B"],
  p("Voltage gain = [current gain] [resistance gain]",
    r"\([0.96]\frac{800}{192} = 4\)",
    "power gain = [current gain] [voltage gain]",
    "[0.96] [4] = 3.84"))

q(131, "Thermal Properties of Matter",
  p(r"A piece of ice falls from a height h so that it melts completely. Only one-quarter of the heat produced is absorbed by the ice and all energy of ice gets converted into heat during its fall. The value of h is : [Latent heat of ice is \(3.4 \times 10^5\) J/Kg and g = 10 N/kg]"),
  opts("68 km", "34 km", "544 km", "136 km"),
  ["D"],
  p(r"\(\frac{Mgh}{4} = mL\)",
    r"\(h = \frac{4L}{g} = 136\) km"))

at(54)

q(132, "Moving Charges and Magnetism",
  p("A square loop ABCD carrying a current i, is placed near and coplanar with a long straight conductor XY carrying a current I, the net force on the loop will be :",
    img(132, 54, (440, 225, 760, 460), "a long straight wire XY carrying current I upwards, and a square loop ABCD of side L with current i, its nearer side AB a distance L/2 from the wire")),
  opts(r"\(\frac{\mu_0 I i L}{2\pi}\)", r"\(\frac{2\mu_0 I i}{3\pi}\)", r"\(\frac{\mu_0 I i}{2\pi}\)", r"\(\frac{2\mu_0 I i L}{3\pi}\)"),
  ["B"],
  p(img(132, 54, (210, 540, 480, 770), "the forces on the loop: F_AB to the left, F_CD to the right, F_BC upwards and F_AD downwards"),
    r"\(F_{BC}\) cancels \(F_{AD}\)",
    r"\(F_{Net} = F_{AB} - F_{CD} = \frac{\mu_0 I i L}{2\pi\left(\frac{L}{2}\right)} - \frac{\mu_0 I i L}{2\pi\left(\frac{3L}{2}\right)} = \frac{2\mu_0 I i}{3\pi}\)"))

q(133, "Waves",
  p(r"A uniform rope of length L and mass \(m_1\) hangs vertically from a rigid support. A block of mass \(m_2\) is attached to the free end of the rope. A transverse pulse of wavelength \(\lambda_1\) is produced at the lower end of the rope. The wavelength of the pulse when it reaches the top of the rope is \(\lambda_2\). The ratio \(\lambda_1/\lambda_2\) is :"),
  opts(r"\(\sqrt{\frac{m_1 + m_2}{m_1}}\)", r"\(\sqrt{\frac{m_1}{m_2}}\)", r"\(\sqrt{\frac{m_1 + m_2}{m_2}}\)", r"\(\sqrt{\frac{m_2}{m_1}}\)"),
  ["C"],
  p(r"\(\lambda \propto v \propto \sqrt{\frac{T}{m/\ell}}\)",
    img(133, 55, (205, 245, 520, 490), "a rope of mass M1 hanging from a support with a block of mass M2 at its free end, the tension being M2 g at the bottom of the rope and (M1 + M2) g at the top"),
    r"\(\lambda_1 \propto \sqrt{M_2}\), Tension = \(M_2 g\)",
    r"\(\lambda_2 \propto \sqrt{M_2 + M_1}\), Tension = \((M_1 + M_2)g\)",
    r"\(\frac{\lambda_2}{\lambda_1} = \sqrt{\frac{M_1 + M_2}{M_2}}\)"),
  status="NEEDS_REVIEW",
  note="Key and printed answer give (3) sqrt((m1+m2)/m2), which is lambda_2/lambda_1 (the printed solution itself ends with lambda_2/lambda_1). Taken as asked, lambda_1/lambda_2 = sqrt(m2/(m1+m2)), which is not among the options. Kept the official (3); the question appears to have the ratio inverted.")

at(55)

q(134, "Thermal Properties of Matter",
  p(r"A black body is at a temperature of 5760 K. The energy of radiation emitted by the body at wavelength 250 nm is \(U_1\), at wavelength 500 nm is \(U_2\) and that at 1000 nm is \(U_3\). Wien's constant, \(b = 2.88 \times 10^6\) nmK. Which of the following is correct ?"),
  opts(r"\(U_2 &gt; U_1\)", r"\(U_1 = 0\)", r"\(U_3 = 0\)", r"\(U_1 &gt; U_2\)"),
  ["A"],
  None,
  note="Printed solution dropped: it concludes U1 > U2, which contradicts the answer. Wien's law gives lambda_max = b/T = 500 nm, so U2 (at 500 nm) is the largest and U2 > U1, matching the key (1).")

q(135, "Electromagnetic Waves",
  p("Out of the following options which one can be used to produce a propagating electromagnetic wave ?"),
  opts("An accelerating charge", "A charge moving at constant velocity", "A stationary charge", "A chargeless particle"),
  ["A"],
  None)

paper.save()
