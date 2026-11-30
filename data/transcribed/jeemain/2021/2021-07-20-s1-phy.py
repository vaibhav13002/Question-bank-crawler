"""20 Jul 2021 Shift 1, Physics (Q1-Q20 single choice; the numerical-value questions are printed 1-10 again and are numbered 21-30 here), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-20-s1-phy")
q, img, at = paper.q, paper.img, paper.at

NUMNOTE = "The paper prints the numerical-value questions as 1-10 again; numbered 21-30 here so that numbers stay unique (this is printed numerical question {n})."

at(2)

q(1, "Ray Optics and Optical Instruments",
  p(r"Region I and II are separated by a spherical surface of radius 25 cm. an object is kept in region I at a distance of 40 cm from the surface. The distance of the image from the surface.",
    img(1, 2, (430, 430, 762, 560), "a spherical surface of radius 25 cm with centre of curvature C on the left; region I (refractive index 1.25) on the left contains the object O to the left of C, region II (refractive index 1.4) is on the right of the curved surface")),
  opts("9.52 cm", "18.23 cm", "55.44 cm", "37.58 cm"),
  ["D"],
  p(r"\(\frac{n_2}{v} - \frac{n_1}{u} = \frac{n_2 - n_1}{R}\)",
    r"\(\Rightarrow \frac{1.4}{v} - \frac{1.25}{-40} = \frac{1.4 - 1.25}{(-25)} \Rightarrow v = -37.58\) cm"))

q(2, "Electric Charges and Fields",
  p(r"A certain charge Q is divided into two parts q and (Q &minus; q). How should the charges Q and q be divided so that q and (Q &minus; q). Placed at a certain distance apart experience maximum electrostatics repulsion."),
  opts(r"\(Q = 4q\)", r"\(Q = 3q\)", r"\(Q = \frac{q}{2}\)", r"\(Q = 2q\)"),
  ["D"],
  p(img(2, 2, (170, 1105, 440, 1170), "two point charges +q and Q-q separated by distance r"),
    r"\(F = \frac{Kq_1q_2}{r^2} = \frac{K(q)(Q - q)}{r^2}\)",
    r"\(\frac{dF}{dq} = 0\)",
    r"\(Q - 2q = 0\)",
    r"\(Q = 2q\)"))

at(3)

q(3, "Electromagnetic Induction",
  p(r"The arm PQ of a rectangular conductor is moving from x = 0 to x = 2b outwards and then inwards from x = 2b to x = 0 as shown in the figure. A uniform magnetic field perpendicular to the plane is acting from x = 0 to x = b. Identify the graph showing the variation of different quantities with distance.",
    img(3, 3, (348, 350, 842, 595), "left: a rectangular conductor with sliding arm PQ moving along rails from x = 0 through x = b to x = 2b, with a magnetic field (dots) acting between x = 0 and x = b; right: three graphs A, B, C against distance with marks b, 2b, b on the axis: A rises linearly, stays constant, then falls linearly; B is a constant negative step, then positive steps; C is a constant pulse for the first b and again for the last b")),
  opts("A-Flux, B-Power dissipated, C-EMF", "A-EMF, B-Power dissipated, C-Flux", "A-Power dissipated, B-Flux, C-EMF", "A-Flux, B-EMF, C-Power dissipated"),
  ["D"],
  p(r"Flux \(= \phi = B.A\)",
    r"\(\Rightarrow B \times A\cos 0\)",
    r"Where \(A = \ell vt\)",
    r"\(\phi = B\ell vt\)",
    r"One rod go at \(x > b\) then \(\phi\) stop changing this constant flux \(= B\ell b\).",
    r"When rod come back and when \(x < b\) flux start decreasing so graph \(\phi\) v/s t",
    img(3, 3, (500, 1020, 760, 1175), "graph of flux against t: rises linearly to t1, stays constant until t2, then falls linearly towards t3"),
    r"b \(\rightarrow\) (ii)",
    r"\(e = \frac{-d\phi}{dt}\); \(e = -\) slope of \(\phi\) &ndash; t graph",
    r"In 0 &ndash; \(t_1\) graph slope +ve and constant so e = negative and zero.",
    r"in \(t_2\)&ndash;\(t_3\) slope of \(\phi\)&ndash;t is negative and constant so e = positive and zero",
    img(3, 4, (240, 120, 600, 290), "graph of e against t: a constant negative value for the first interval, zero in the middle, and a constant positive value for the last interval"),
    r"Power \(= e^2/R\)",
    "Resistance is only of rod so R of the circuit is constant",
    r"\(P = \frac{B^2\ell^2v^2}{R} = \text{constant}\)",
    img(3, 4, (240, 435, 580, 600), "graph of P against t: a constant positive value for the first interval, zero in the middle, and the same constant value for the last interval")))

at(4)

q(4, "Motion in a Plane",
  p(r"If \(\vec{A}\) and \(\vec{B}\) are two vectors satisfying the relation \(\vec{A} \cdot \vec{B} = |\vec{A} \times \vec{B}|\). Then the value of \(|\vec{A} - \vec{B}|\) will be :"),
  opts(r"\(\sqrt{A^2 + B^2 + 2AB}\)", r"\(\sqrt{A^2 + B^2 - \sqrt{2}AB}\)", r"\(\sqrt{A^2 + B^2}\)", r"\(\sqrt{A^2 + B^2 + \sqrt{2}AB}\)"),
  ["B"],
  p(r"\(\vec{A} \cdot \vec{B} = |\vec{A} \times \vec{B}|\)",
    r"\(\Rightarrow AB\cos\theta = AB\sin\theta\)",
    r"\(\therefore \theta = 45^\circ\)",
    r"\(\therefore |\vec{A} - \vec{B}| = \sqrt{A^2 + B^2 - 2AB\cos 45^\circ}\)",
    r"\(= \sqrt{A^2 + B^2 - \sqrt{2}AB}\)"))

q(5, "Laws of Motion",
  p(r"The normal reaction 'N' for a vehicle of 800 kg mass, negotiating a turn on a 30&deg; banked road at maximum possible speed without skidding is _____ &times; 10<sup>3</sup> kg m/s<sup>2</sup>. (Given cos 30&deg; = 0.87, \(\mu_s\) = 0.2)"),
  opts("7.2", "12.4", "10.2", "6.96"),
  ["C"],
  p(img(5, 5, (190, 115, 620, 275), "a vehicle on a 30 degree inclined plane with the forces: N perpendicular to the plane, Mg downwards with component Mg sin 30 down the plane and Mg cos 30 into the plane, and the centripetal term Mv^2/R horizontally with components Mv^2/R cos 30 along the plane and Mv^2/R sin 30 into the plane"),
    "Perpendicular to inclined plane",
    r"\(N = mg\cos 30^\circ + \frac{mv^2}{R}\sin 30^\circ\)",
    r"\(N - mg\cos 30^\circ = \frac{mv^2}{R}\sin 30^\circ\) &hellip;(1)",
    "along inclined plane",
    r"\(mg\sin 30^\circ + \mu_s N = \frac{mv^2}{R}\cos 30^\circ\) &hellip;(2)",
    "Dividing (1) by (2)",
    r"\(\frac{N - mg\cos 30^\circ}{mg\sin 30^\circ + \mu_s N} = \tan 30^\circ\)",
    r"\(N = 10.2 \times 10^3\) kg m/s<sup>2</sup>"))

at(5)

q(6, "Current Electricity",
  p(r"The value of current in the \(6\,\Omega\) resistance is :",
    img(6, 5, (430, 798, 762, 937), "a circuit: a 140 V battery on the left, a 20 ohm resistor in the top left branch, a 6 ohm resistor in the middle branch, a 5 ohm resistor in the top right branch and a 90 V battery on the right, all joined at the top middle node and a common bottom wire")),
  opts("4 A", "10 A", "8 A", "6 A"),
  ["B"],
  p(img(6, 5, (170, 1050, 520, 1215), "the same circuit with the junction potential x marked, currents i1 and i2 flowing into the junction through 20 ohm and 5 ohm, i3 through the 6 ohm resistor, and the bottom wire at 0"),
    "Let potential at junction point = x",
    r"By KCL \(\sum i_{in} = 0 \Rightarrow \frac{140 - x}{20} + \frac{90 - x}{5} + \frac{0 - x}{6} = 0\)",
    r"\(x = 60\) V",
    r"So current \(i_3 = \frac{x}{6} = \frac{60}{6} = 10\) A"))

at(6)

q(7, "Laws of Motion",
  p(r"A steel block of 10 kg rests on horizontal floor as shown. When three iron cylinders are placed on its as shown, the block and cylinders go down with an acceleration 0.2 m/s<sup>2</sup>. Then normal reaction R' by the floor if mass of the iron cylinders are equal and of 20 kg each, is _______ N.",
    r"(Take g = 10 m/s<sup>2</sup> and \(\mu_s\) = 0.2)",
    img(7, 6, (390, 427, 800, 612), "left: a steel block resting on a horizontal floor; right: the block with three iron cylinders (1, 2 and a middle one) standing on it and a plate 3 on top, the whole stack moving down with a = 0.2 m/s^2")),
  opts("686", "714", "684", "716"),
  ["A"],
  p(img(7, 6, (170, 760, 340, 945), "free-body diagram of the block: N upward, 70g downward and acceleration a = 0.2 downward"),
    r"\(70g - N = 70 \times 0.2\)",
    r"\(N = 700 - 14\); \(N = 686\)"))

q(8, "Thermodynamics",
  p("The amount of heat needed to raise the temperature of 4 moles of a rigid diatomic gas from 0&deg;C to 50&deg;C when no work is done is _____. (R is the universal gas constant)"),
  opts("750 R", "500 R", "250 R", "175 R"),
  ["B"],
  p(r"\(n = 4\)",
    r"\(\Delta T = 50\) K",
    r"\(C_v = \frac{5R}{2}\)",
    r"As \(W = 0\). It means isochoric process",
    r"\(Q = \Delta U\)",
    r"\(= nC_v\Delta T = 4 \times \frac{5R}{2} \times 50 = 500\) R"))

at(7)

q(9, "Atoms",
  p(r"The radiation corresponding to \(3 \rightarrow 2\) transition of a hydrogen atom falls on a gold surface to generate photoelectrons. These electrons are passed through a magnetic field of 5 &times; 10<sup>&minus;4</sup> T. Assume that the radius of the largest circular path followed by these electrons is 7 mm, the work function of the metal is :",
    r"(Mass of electron = 9.1 &times; 10<sup>&minus;31</sup> kg)"),
  opts("0.82 eV", "0.16 eV", "1.36 eV", "1.88 eV"),
  ["A"],
  p(r"\(E_p = 13.6\left[\frac{1}{R_1^2} - \frac{1}{R_2^2}\right]\) eV",
    r"\(= 13.6\left[\frac{1}{4} - \frac{1}{9}\right]\)",
    r"\(E_p = 1.89\) eV",
    "For Gold plate",
    r"\(\phi = E_p - KE_{max}\)",
    r"\(v = \frac{RqB}{m}\)",
    r"\(= \frac{7 \times 10^{-3} \times 1.6 \times 10^{-19} \times 5 \times 10^{-4}}{9.1 \times 10^{-31}} = 6.15 \times 10^5\)",
    r"\(K.E. = \frac{1}{2}mV^2\)",
    r"\(K.E = \frac{1}{2} \times \frac{9.1 \times 10^{-31} \times (6.15 \times 10^5)^2}{1.6 \times 10^{-19}}\) eV \(= 1.075\) eV",
    r"\(\phi = 1.89 - 1.075\); \(\phi = 0.82\) eV"))

at(8)

q(10, "Nuclei",
  p(r"A nucleus of mass M emits \(\gamma\)-rays photon of frequency '\(\nu\)'. The loss of internal energy by the nucleus is :",
    "[Take 'c' as the speed of electromagnetic wave]"),
  opts("0", r"\(h\nu\left[1 + \frac{h\nu}{2Mc^2}\right]\)", r"\(h\nu\)", r"\(h\nu\left[1 - \frac{h\nu}{2Mc^2}\right]\)"),
  ["B"],
  p(img(10, 8, (170, 420, 620, 535), "a nucleus of mass M recoiling to the left with speed v, and the emitted photon of momentum h/lambda moving to the right, with nu = c/lambda"),
    r"\(Mv = \frac{h}{\lambda} = \left(\frac{h\nu}{c}\right)\)",
    r"Loss of energy \(= \frac{1}{2}Mv^2 + h\nu = \frac{1}{2}\frac{p^2}{M} + h\nu = \frac{1}{2M}\left(\frac{h\nu}{c}\right)^2 + h\nu = h\nu\left(1 + \frac{h\nu}{2Mc^2}\right)\)"))

q(11, "Kinetic Theory",
  p(r"Consider a mixture of gas molecule of types A, B and C having masses \(m_A \lt m_B \lt m_C\). The ratio of their root mean square speeds at normal temperature and pressure is :"),
  opts(r"\(\frac{1}{v_A} > \frac{1}{v_B} > \frac{1}{v_C}\)", r"\(v_A = v_B = v_C = 0\)", r"\(v_A = v_B \neq v_C\)", r"\(\frac{1}{v_A} \lt \frac{1}{v_B} \lt \frac{1}{v_C}\)"),
  ["D"],
  p(r"\(V_{rms} = \sqrt{\frac{3RT}{m}}\)"))

q(12, "Electromagnetic Waves",
  p(r"AC voltage \(V(t) = 20\sin\omega t\) of frequency 50 Hz is applied to a parallel plate capacitor. The separation between the plates is 2 mm and the area is 1 m<sup>2</sup>. The amplitude of the oscillating displacement current for the applied AC voltage is _________. (Take \(\varepsilon_0\) = 8.85 &times; 10<sup>&minus;12</sup> F/m)"),
  opts(r"55.58 \(\mu\)A", r"21.14 \(\mu\)A", r"27.79 \(\mu\)A", r"83.37 \(\mu\)A"),
  ["C"],
  p(r"\(I_{dis} = \varepsilon_0\frac{d\phi_E}{dt}\)",
    r"\(\phi_E = \frac{V(t)A}{d} = \frac{20\sin 100\pi t \cdot 1}{2 \times 10^{-3}} = 10^4\sin 100\pi t\)",
    r"\(I_{dis} = \varepsilon_0\frac{d}{dt}(10^4\sin 100\pi t) = 8.85 \times 10^{-12} \times 10^4 \times 100\pi\cos 100\pi t = 27.79\ \mu\text{A}\cos 100\pi t\)"))

at(9)

q(13, "Current Electricity",
  p(r"A current of 5A is a passing through a non-linear magnesium wire of cross-section 0.04 m<sup>2</sup>. At every point the direction of current density is at an angle of 60&deg; with the unit vector of area of cross-section. The magnitude of electric field at every point of the conductor is : (Resistivity of magnesium \(\rho = 44 \times 10^{-8}\ \Omega\)m)"),
  opts(r"\(11 \times 10^{-7}\) V/m", r"\(11 \times 10^{-5}\) V/m", r"\(11 \times 10^{-2}\) V/m", r"\(11 \times 10^{-3}\) V/m"),
  ["B"],
  p(img(13, 9, (170, 670, 300, 750), "the current density vector J making an angle of 60 degrees with the area vector dA"),
    r"\(di = JdA\cos\theta = \frac{JdA}{2}\); \(i = \frac{EA}{\rho 2}\)",
    r"\(E = \frac{2\rho i}{A} = \frac{2 \times 44 \times 10^{-8} \times 5}{4 \times 10^{-2}} = 11 \times 10^{-5}\) V/m"))

q(14, "Units and Measurement",
  p(r"The entropy of any system is given by \(S = \alpha^2\beta\ln\left[\frac{\mu kR}{J\beta^2} + 3\right]\), where \(\alpha\) and \(\beta\) are the constants. \(\mu\), J. k and R are no. of moles, mechanical equivalent of heat, Boltzmann constant and gas constant respectively. [Take \(S = \frac{dQ}{T}\)] Choose the incorrect options from the following :"),
  opts(r"S and \(\alpha\) have different dimensions.", r"S, \(\beta\), k and \(\mu\)R have the same dimensions.", r"\(\alpha\) and J have the same dimensions.", r"\(\alpha\) and k have the same dimensions."),
  ["D"],
  p(r"\(S = \frac{Q}{\Delta T}\)",
    r"\([S] = \frac{ML^2T^{-2}}{K}\)",
    r"\(K = \frac{\text{Energy}}{T}\)",
    r"\([K] = [S] = \frac{ML^2T^{-2}}{K}\)",
    r"\([R] = \left[\frac{\text{Energy}}{nT}\right] = \frac{ML^2T^{-2}}{\text{mol}K}\)",
    r"\([J] = M^0L^0T^0\)",
    r"Now, \([\mu KR] = [J\beta^2]\); \((\text{mol}) \times \frac{ML^2T^{-2}}{K} \times \frac{ML^2T^{-2}}{\text{mol}K} = [\beta^2]\)",
    r"\([\beta] = ML^2T^{-2}K^{-1}\); \([\alpha^2] = \left[\frac{S}{\beta}\right] = \frac{ML^2T^{-2}}{K \times ML^2T^{-2}K^{-1}}\); \(\alpha = M^0L^0T^0\)"))

at(10)

q(15, "Moving Charges and Magnetism",
  p(r"A deuteron and an alpha particle having equal kinetic energy enter perpendicularly into a magnetic filed. Let \(r_d\) and \(r_a\) be their respective radii of circular path. The value of \(\frac{r_d}{r_a}\) is :"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", r"\(\sqrt{2}\)", "2", "1"),
  ["B"],
  p(r"\(r = \frac{mv}{qB} = \frac{\sqrt{2mK}}{qB}\)",
    r"\(r \propto \frac{\sqrt{m}}{q}\)",
    r"\(m_\alpha = 2m_d\)",
    r"\(q_\alpha = 2q_d\)",
    r"\(\frac{r_d}{r_\alpha} = \frac{\sqrt{m_d}}{q_d} \times \frac{2q_d}{\sqrt{2m_d}} = \sqrt{2}\)"))

at(11)

q(16, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"For the circuit shown below, calculate the value of \(I_z\) :",
    img(16, 11, (430, 195, 780, 350), "a circuit: a 100 V source V_i in series with R_s = 1000 ohm, then a Zener diode of V_z = 50 V carrying current I_z in parallel with a load resistor R = 2000 ohm")),
  opts("0.15 A", "25 mA", "0.05 A", "0.1 A"),
  ["B"],
  p(img(16, 11, (170, 490, 600, 645), "the same circuit redrawn with currents: I through the 1000 ohm resistor, I_z through the 50 V Zener diode and I' through the 2000 ohm resistor"),
    r"\(I = \frac{100 - 50}{1000} = 50\) mA",
    r"\(I' = \frac{50}{2000} = 0.025\) mA",
    r"\(I = I_z + I'\)",
    r"\(I_z = I - I' = 50\) mA \(-\) 25 mA \(=\) 25 mA"))

q(17, "Nuclei",
  p(r"A radioactive material decays by simultaneous emissions of two particles with half lives of 1400 years and 700 years respectively. What will be the time after which one third of the material remains ? (Take ln 3 = 1.1)"),
  opts("700 years", "340 years", "740 years", "1110 years"),
  ["C"],
  p(img(17, 11, (190, 1150, 350, 1270), "a nucleus X decaying into A with half-life 1400 year and into B with half-life 700 year"),
    r"\(-\frac{dN_x}{dt} = \lambda_1N_x + \lambda_2N_x\)",
    r"\(\int_N^{N/3}\frac{dN_x}{N_x} = \int_0^t(\lambda_1 + \lambda_2)dt\)",
    r"\(\ln 3 = \left(\frac{\ln 2}{1400} + \frac{\ln 2}{700}\right)t\)",
    r"\(t = \frac{\ln 3}{\ln 2} \times \frac{1400}{3} = 740\) year"))

at(12)

q(18, "Motion in a Plane",
  p(r"A butterfly is flying with a velocity \(4\sqrt{2}\) m/s in North-East direction. Wind is slowly blowing at 1 m/s from North to South. The resultant displacement of the butterfly in 3 seconds is :"),
  opts(r"\(12\sqrt{2}\) m", "15 m", "3 m", "20 m"),
  ["B"],
  p(img(18, 12, (200, 595, 540, 795), "the butterfly's velocity 4 root 2 at 45 degrees to the east axis, with components 4 along north and 4 along east, and the wind of 1 m/s pointing downward (south)"),
    r"\(\vec{D} = v_{F,G} \times T\)",
    r"\(= \left\{4\hat{i} + 4\hat{j} + (-\hat{j})\right\} \times 3\text{s} = (4\hat{i} + 3\hat{j}) \times 3\text{s}\)",
    r"\(|\vec{D}| = 15\) m"))

q(19, "Gravitation",
  p("A person whose mass is 100 kg travels from Earth to Mars in a spaceship. Neglect all other objects in sky and take acceleration due to gravity on the surface of the Earth and Mars as 10 m/s<sup>2</sup> and 4 m/s<sup>2</sup> respectively. Identify from the below figures, the curve that fits best for the weight of the passenger as a function of time.",
    img(19, 12, (430, 1120, 770, 1340), "weight against time: all curves start at A at 1000 N and end at B at 400 N (dashed line); (a) and (b) fall straight or convexly from A to B, while (c) and (d) dip below the 400 N level (down towards zero or below) before rising to B")),
  opts("(c)", "(d)", "(b)", "(a)"),
  ["A"],
  p(r"\(\vec{g}\) (at any point) \(= \vec{g}_{Earth} + \vec{g}_{mars}\). Since distance is large so \(|\vec{g}| = |\vec{g}_E| = 10\).",
    r"As we move away from earth, It decrease to zero at a point where \(\vec{g}_E + \vec{g}_M = 0\)",
    r"Then it increase to \(|\vec{g}| = |\vec{g}_M| = 4\) at mars surface."))

at(13)

q(20, "Mechanical Properties of Solids",
  p(r"The value of tension in a long thin metal wire has been changed from \(T_1\) to \(T_2\). The lengths of the metal wire at two different values of tension \(T_1\) and \(T_2\) are \(l_1\) and \(l_2\) respectively. The actual length of the metal wire is :"),
  opts(r"\(\frac{T_1l_1 - T_2l_2}{T_1 - T_2}\)", r"\(\frac{l_1 + l_2}{2}\)", r"\(\frac{T_1l_2 - T_2l_1}{T_1 - T_2}\)", r"\(\sqrt{T_1T_2l_1l_2}\)"),
  ["C"],
  p(r"Let initial length of rod be \(L_0\) and Area A.",
    r"As \(\frac{T}{A} = Y\frac{\Delta\ell}{\ell}\)",
    r"So, \(\frac{T_1}{A} = \frac{Y(L_1 - L_0)}{L_0}\)",
    r"\(\frac{T_2}{A} = \frac{Y(L_2 - L_0)}{L_0}\)",
    "Dividing",
    r"\(\frac{T_1}{T_2} = \frac{L_1 - L_0}{L_2 - L_0}\); \(T_1L_2 - T_1L_0 = T_2L_1 - T_2L_0\); \(L_0 = \frac{L_2T_1 - L_1T_2}{T_1 - T_2}\)"))

q(21, "Electric Charges and Fields",
  p(r"A body having specific charge 8 \(\mu\)C/g is resting on a frictionless plane at a distance 10 cm from the wall (as shown in the figure). It starts moving towards the wall when a uniform electric field of 100 V/m is applied horizontally towards the wall. If the collision of the body with the wall is perfectly elastic, the the time period of the motion will be _______s.",
    img(21, 13, (400, 1160, 790, 1340), "a body resting on a horizontal frictionless plane to the left of a brick wall, with a horizontal electric field of 100 V/m directed towards the wall")),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(a = \frac{qE}{m} = \frac{8 \times 10^{-6}}{10^{-3}} \times 100 = 0.8\) m/s<sup>2</sup>",
    "As electric field is switched on, ball first strikes to wall and returns back.",
    "one oscillation.",
    r"Thus \(s = ut_1 + \frac{1}{2}at_1^2\)",
    r"\(0.1 = \frac{1}{2} \times 0.8t_1^2\); \(t_1 = \frac{1}{2}\) s",
    r"Thus time period \(T = 2 \times \frac{1}{2} = 1\) sec."),
  note=NUMNOTE.format(n=1))

at(14)

q(22, "Ray Optics and Optical Instruments",
  p(r"An object viewed from a near point distance of 25 cm, using a microscopic lens with magnification '6', gives an unresolved image. A resolved image is observed at infinite distance with a total magnification double the earlier using an eyepiece along with the given lens and a tube of length 0.6 m, if the focal length of the eyepiece is equal to _______cm."),
  [],
  {"value": 25, "tolerance": 0},
  p("magnification of microscopic lens",
    r"\(m = 1 + \frac{D}{f_0}\); \(6 = 1 + \frac{25}{f_0}\); \(f_0 = 5\) cm",
    "Magnification of compound microscope when image formed at infinity",
    r"\(m = \frac{\ell}{f_0} \times \frac{D}{f_e}\)",
    r"\(12 = \frac{60}{5} \times \frac{25}{f_e}\); \(f_e = 25\) cm"),
  note=NUMNOTE.format(n=2))

q(23, "Electromagnetic Waves",
  p(r"A carrier wave \(V_c(t) = 160\sin(2\pi \times 10^6t)\) volts is made to vary between \(V_{max}\) = 200 V and \(V_{min}\) = 120 V by a message signal \(V_m(t) = A_m\sin(2\pi \times 10^3t)\) volts. The peak voltage \(A_m\) of the modulating signal is _____"),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(V_{max} = A_C + A_m\)",
    r"\(\Rightarrow 200 = 160 + A_m\)",
    r"\(\Rightarrow A_m = 40\)"),
  note=NUMNOTE.format(n=3))

at(15)

q(24, "Waves",
  p(r"The amplitude of wave disturbance propagating in the positive x-direction is given by \(y = \frac{1}{(1+x)^2}\) at time t = 0 and \(y = \frac{1}{1 + (x-2)^2}\) at t = 1 s, where x and y are in metres. The shape of wave doesnot change during the propagation. The velocity of the wave will be ____ m/s."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(x \rightarrow (x - vt)\)",
    r"\(y = \frac{1}{1 + (x - vt)^2}\)",
    r"At t = 0 ; \(y = \frac{1}{1 + x^2}\) ; at t = 1 sec ; \(y = \frac{1}{1 + (x - v)^2}\)",
    "By comparing",
    r"\(V = 2\) m/s"),
  note=NUMNOTE.format(n=4) + " The question prints the t = 0 shape as 1/(1+x)^2, but the working (and the answer 2 m/s) uses 1/(1+x^2).")

q(25, "System of Particles and Rotational Motion",
  p(r"A rod of mass M and length L is lying on a horizontal frictionless surface. A particle of mass 'm' travelling along the surface hits at one end of the rod with a velocity 'u' in a direction perpendicular to the rod. The collision is completely elastic. After collision, particle comes to rest. The ratio masses \(\left(\frac{m}{M}\right)\) is \(\frac{1}{x}\). The value of 'x' will be _______."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(25, 16, (170, 150, 800, 410), "before: particle of mass m moving with speed u towards the middle-height end of a vertical rod at rest; after collision: the particle is at rest and the rod moves with centre-of-mass velocity v1 to the right and angular velocity omega"),
    "Conservation of angular momentum about centre of mass of rod",
    r"\(mu\left(\frac{L}{2}\right) = \frac{ML^2}{12}(\omega)\) &hellip;(i)",
    r"\(mu = Mv_1\) &hellip;(ii)",
    r"\(1 = \frac{v_1 + \omega\frac{L}{2}}{u}\) &hellip;.(iii)",
    r"Putting \(v_1\) from (ii) and \(\omega L\) from (i) in (iii)",
    r"\(u = \frac{m}{M}u + \frac{6mu}{2M}\)",
    r"\(1 = \frac{4m}{M}\); \(m/M = 1/4\)"),
  note=NUMNOTE.format(n=5))

at(16)

q(26, "Waves",
  p(r"The frequency of a car horn encountered a change from 400 Hz to 500 Hz, when the car approaches a vertical wall. If the speed of sound is 330 m/s. Then the speed of car is _____ km/h."),
  [],
  {"value": 132, "tolerance": 0},
  p(r"Frequency received by wall \(f' = \left(\frac{v_s}{v_s - v}\right)f_0\)",
    r"Reflected frequency received by man is \(f'' = \left(\frac{v_s + v}{v_s}\right)f'\)",
    r"\(\Rightarrow f'' = \left(\frac{v_s + v}{v_s}\right)\left(\frac{v_s}{v_s - v}\right)f_0 \Rightarrow f'' = \left(\frac{v_s + v}{v_s - v}\right)f_0 \Rightarrow 500 = \left(\frac{330 + v}{330 - v}\right)400\)",
    r"\(\Rightarrow v = \frac{330}{9} \times \frac{18}{5} = 132\) km/hr"),
  note=NUMNOTE.format(n=6))

at(17)

q(27, "Work, Energy and Power",
  p(r"In a spring gun having spring constant 100 N/m a small ball 'B' of mass 100 g is put in its barrel (as shown in figure) by compressing the spring through 0.05 m. There should be a box placed at a distance 'd' on the ground so that the ball falls in it. If the ball leaves the gun horizontally at a height of 2 m above the ground. The value of d is ______ m. (g = 10 m/s<sup>2</sup>)",
    img(27, 17, (488, 415, 703, 700), "a spring gun at a height of 2 m above the ground, with a compressed spring pushing a ball B horizontally out of the barrel")),
  [],
  {"value": 1, "tolerance": 0},
  p("By energy conservation",
    r"\(\frac{1}{2}kx^2 = \frac{1}{2}mv^2 \Rightarrow v = x\sqrt{\frac{k}{m}}\); \(v = 0.05 \times \sqrt{\frac{100}{0.1}} = 0.5\sqrt{10}\) m/s",
    r"Time of flight of ball \(T = \sqrt{\frac{2H}{g}} = \sqrt{\frac{2 \times 2}{10}} = \frac{2}{\sqrt{10}}\) sec",
    r"Range of ball \(s = ut\)",
    r"\(d = 0.5\sqrt{10} \times \left(\frac{2}{\sqrt{10}}\right) = 1\) m"),
  note=NUMNOTE.format(n=7))

q(28, "Alternating Current",
  p(r"In an LCR series circuit, an inductor 30 mH and a resistor 1\(\Omega\) are connected to an AC source of angular frequency 300 rad/s. The value of capacitance for which, the current leads the voltage by 45&deg; is \(\frac{1}{x} \times 10^{-3}\) F. Then the value of x is ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(28, 18, (170, 160, 820, 395), "phasor diagrams: V_0L upward, V_0C downward and V_0R along the current I_0 to the right; and the resultant of V_0C minus V_0L (downward) with V_0R (rightward) at 45 degrees below the horizontal"),
    r"\(\tan 45^\circ = \frac{V_{0C} - V_{0L}}{V_{0R}} = \frac{X_C - X_L}{R}\)",
    r"\(R = \frac{1}{\omega C} - \omega L\)",
    r"\(1\,\Omega = \frac{1}{300C} - 30 \times 10^{-3} \times 300\)",
    r"\(\Rightarrow C = \frac{1}{3} \times 10^{-3}\) F"),
  note=NUMNOTE.format(n=8))

at(18)

q(29, "System of Particles and Rotational Motion",
  p(r"A circular disc reaches from top to bottom of an inclined plane of length 'L'. When it slips down the plane, it takes time 't<sub>1</sub>'. When it rolls down the plane, it takes time \(t_2\). The value of \(\frac{t_2}{t_1}\) is \(\sqrt{\frac{3}{x}}\). Then value of x will be ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"When disc slides \(a_1 = g\sin\theta\) So \(S = ut_1 + \frac{1}{2}a_1t_1^2 = \frac{1}{2}g\sin\theta \cdot t_1^2\) &hellip;(1)",
    r"When disc do pure rolling \(a_2 = \frac{g\sin\theta}{1 + k^2/R^2} = \frac{g\sin\theta}{1 + 1/2} = \frac{2}{3}g\sin\theta\)",
    r"So \(S = ut_2 + \frac{1}{2}a_2t_2^2 = \frac{1}{2} \cdot \frac{2}{3}g\sin\theta \cdot t_2^2\) &hellip;(2)",
    "From (1) &amp; (2)",
    r"\(\frac{t_2}{t_1} = \sqrt{\frac{3}{2}}\)"),
  note=NUMNOTE.format(n=9))

at(19)

q(30, "Thermodynamics",
  p(r"In the reported figure, heat energy absorbed by a system in going through a cyclic process is _____ \(\pi\)J.",
    img(30, 19, (483, 205, 708, 405), "a P-V graph with P in kPa on the vertical axis (marks 20 and 40) and volume in litres on the horizontal axis (marks 20 and 40); the cyclic process is a circle touching the lines at 20 and 40 on both axes")),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(\Delta Q = W + \Delta U = W =\) area enclosed by the curve",
    r"\(\Delta Q = \pi ab\)",
    r"\(= \pi\left[\frac{40 - 20}{2} \times 10^3\right] \times \left[\frac{40 - 20}{2} \times 10^{-3}\right]\)",
    r"\(= 100\,\pi\) Joule"),
  note=NUMNOTE.format(n=10))

paper.save()
