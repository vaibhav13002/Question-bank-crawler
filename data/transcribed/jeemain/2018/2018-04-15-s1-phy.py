"""15 Apr 2018 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-04-15-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Units and Measurement",
  p(r"The relative error in the determination of the surface area of a sphere is \(\alpha\). Then the relative error in the determination of its volume is"),
  opts(r"\(\frac{2}{3}\alpha\)", r"\(\frac{1}{3}\alpha\)", r"\(\frac{3}{2}\alpha\)", r"\(\alpha\)"),
  ["C"],
  p(r"Relative error in surface area, \(\frac{\Delta s}{s} = 2 \times \frac{\Delta r}{r} = \alpha\) and relative error in volume, \(\frac{\Delta v}{v} = 3 \times \frac{\Delta r}{r}\)",
    r"\(\therefore\) Relative error in volume w.r.t. relative error in area is",
    r"\(\frac{\Delta v}{v} = \frac{3}{2}\alpha\)"))

q(2, "Mechanical Properties of Fluids",
  p(r"A thin uniform tube is bent into a circle of radius r in the vertical plane. Equal volumes of two immiscible liquids, whose densities are \(\rho_1\) and \(\rho_2\) (\(\rho_1 \gt \rho_2\)) fill half the circle. The angle \(\theta\) between the radius vector passing through the common interface and the vertical is"),
  opts(r"\(\theta = \tan^{-1}\left[\frac{\pi}{2}\left(\frac{\rho_1 - \rho_2}{\rho_1 + \rho_2}\right)\right]\)",
       r"\(\theta = \tan^{-1}\frac{\pi}{2}\left(\frac{\rho_1 - \rho_2}{\rho_1 + \rho_2}\right)\)",
       r"\(\theta = \tan^{-1}\pi\left(\frac{\rho_1}{\rho_2}\right)\)",
       r"\(\theta = \tan^{-1}\frac{\pi}{2}\left(\frac{\rho_2}{\rho_1}\right)\)"),
  ["A", "B", "C", "D"],
  p("Pressure at interface A must be same from both the sides to be in equilibrium.",
    img(2, 14, (130, 1014, 600, 1245), "a circular tube in the vertical plane with a dashed radius R at angle theta to the horizontal through the centre; pressure P2 acts on the right at height R sin theta and P1 on the left at A, the heights R cos theta + R sin theta and R cos theta - R sin theta being marked"),
    r"\(\therefore (R\cos\theta + R\sin\theta)\rho_2 g = (R\cos\theta - R\sin\theta)\rho_1 g\)",
    r"\(\Rightarrow \frac{\rho_1}{\rho_2} = \frac{\cos\theta + \sin\theta}{\cos\theta - \sin\theta} = \frac{1 + \tan\theta}{1 - \tan\theta}\)",
    r"\(\Rightarrow \rho_1 - \rho_1\tan\theta = \rho_2 + \rho_2\tan\theta\)",
    r"\(\Rightarrow (\rho_1 + \rho_2)\tan\theta = \rho_1 - \rho_2\)",
    r"\(\therefore \theta = \tan^{-1}\left(\frac{\rho_1 - \rho_2}{\rho_1 + \rho_2}\right)\), which is not among the options (they all carry a factor \(\pi\))"),
  status="BONUS",
  key="Bonus on review (Career Point key: option 1)",
  note="Balancing pressures at the interface gives tan(theta) = (rho1 - rho2)/(rho1 + rho2), with no factor pi/2; options (A) and (B) both carry pi/2 (they print the same expression) and (C), (D) have a different form, so no option is correct. The printed solution reaches the same result and only called (1) 'closest'; its last line was changed to say no option matches.")

q(3, "System of Particles and Rotational Motion",
  p(r"A uniform rod AB is suspended from a point X, at a variable distance from x from A, as shown. To make the rod horizontal, a mass m is suspended from its end A. A set of (m, x) values is recorded. The appropriate variable that give a straight line, when plotted, are:",
    img(3, 1, (775, 1092, 975, 1250), "a uniform rod AB suspended from a ceiling support at point X, a distance x from end A; a mass m hangs by a string from end A")),
  opts(r"m, \(\frac{1}{x}\)", r"m, \(\frac{1}{x^2}\)", "m, x", r"m, \(x^2\)"),
  ["A"],
  p("Balancing torque w.r.t. point of suspension",
    r"\(mgx = Mg\left(\frac{\ell}{2} - x\right)\)",
    r"\(\Rightarrow mx = M\frac{\ell}{2} - Mx\)",
    r"\(m = \left(M\frac{\ell}{2}\right)\frac{1}{x} - M\)",
    img(3, 14, (735, 950, 1015, 1155), "rod AB of length l hung from a support at distance x from A, so the weight Mg of the rod acts at distance l/2 - x from the support on the side of B; mass m hangs from end A"),
    r"\(y = \alpha\frac{1}{x} - C\)",
    "Straight line equation."))

q(4, "Alternating Current",
  p(r"An ideal capacitor of capacitance 0.2 \(\mu\)F is charged to a potential difference of 10V. The charging battery is then disconnected. The capacitor is then connected to an ideal inductor of self inductance 0.5 mH. The current at a time when the potential difference across the capacitor is 5V, is:"),
  opts("0.17A", "0.15A", "0.34A", "0.25A"),
  ["A"],
  p(r"Given: Capacitance, \(C = 0.2\ \mu\text{F} = 0.2 \times 10^{-6}\) F",
    r"Inductance \(L = 0.5\) mH \(= 0.5 \times 10^{-3}\) H",
    "Current I = ?",
    "Using energy conservation",
    r"\(\frac{1}{2}CV^2 = \frac{1}{2}CV_1^2 + \frac{1}{2}LI^2\)",
    r"\(\frac{1}{2} \times 0.2 \times 10^{-6} \times 10^2 + 0 = \frac{1}{2} \times 0.2 \times 10^{-6} \times 5^2 + \frac{1}{2} \times 0.5 \times 10^{-3} I^2\)",
    r"\(\therefore I = \sqrt{3} \times 10^{-1}\) A \(= 0.17\) A"))

at(2)

q(5, "Current Electricity",
  p(r"In the given circuit all resistances are of value R ohm each. The equivalent resistance between A and B is:",
    img(5, 2, (250, 424, 450, 515), "a network of resistors, each R: A and B are connected through a resistor each to a mesh of resistors with diagonal wires, four resistors forming a triangle on top, and further resistors on the right-hand side")),
  opts("2 R", r"\(\frac{5R}{2}\)", r"\(\frac{5R}{3}\)", "3 R"),
  ["A"],
  p(r"\(R_{series} = R_1 + R_2 + \ldots + R_n\)",
    r"\(\frac{1}{R_{parallel}} = \frac{1}{R_1} + \frac{1}{R_2} + \ldots + \frac{1}{R_n}\)",
    img(5, 15, (190, 472, 520, 582), "the circuit redrawn with its nodes labelled C: after the shorted wires are merged, A is connected through R to a node C and B through R to the same node C, the part between them being marked R_eq = 2R"),
    "All the points marked C are joined by plain wires, so they are one node; the rest of the network is connected only to this node and carries no current.",
    r"\(R_{AB} = R + R = 2R\)"),
  key="Verified on review (Career Point answer table: option 2; its solution is headed [1])",
  note="The answer table gives option 2 (5R/2) while the printed solution is headed [1]. The resistors from A and B both end on one node (the points marked C, joined by plain wires), and the remaining resistors hang off that node and carry no current, so R_AB = R + R = 2R, option 1; the conclusion was added to the solution.")

q(6, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In a common emitter configuration with suitable bias, it is given that \(R_L\) is the load resistance and \(R_{BE}\) is small signal dynamic resistance (input side). Then, voltage gain, current gain and power gain are given, respectively, by :",
    r"[\(\beta\) is current gain, \(I_B\), \(I_C\), \(I_E\) are respectively base, collector and emitter currents]"),
  opts(r"\(\beta\frac{R_L}{R_{BE}},\ \frac{\Delta I_E}{\Delta I_B},\ \beta^2\frac{R_L}{R_{BE}}\)",
       r"\(\beta^2\frac{R_L}{R_{BE}},\ \frac{\Delta I_C}{\Delta I_B},\ \beta\frac{R_L}{R_{BE}}\)",
       r"\(\beta^2\frac{R_L}{R_{BE}},\ \frac{\Delta I_E}{\Delta I_B},\ \beta^2\frac{R_L}{R_{BE}}\)",
       r"\(\beta\frac{R_L}{R_{BE}},\ \frac{\Delta I_C}{\Delta I_B},\ \beta^2\frac{R_L}{R_{BE}}\)"),
  ["D"],
  p(r"Current gain \(\beta = \frac{\Delta I_C}{\Delta I_B}\)",
    r"Voltage gain \(A_v\) = Current gain \(\times\) Resistance gain \(= \beta\frac{R_L}{R_{BE}}\)",
    r"Power gain \(A_p = (\text{Current gain})^2 \times\) Resistance gain \(= \beta^2\frac{R_L}{R_{BE}}\)"))

q(7, "Current Electricity",
  p(r"In a meter bridge, as shown in the figure, it is given that resistance Y=12.5 \(\Omega\) and that the balance is obtained at a distance 39.5 cm from end A (by jockey J). After interchanging the resistances X and Y, a new balance point is found at a distance \(\ell_2\) from end A. What are the values of X and \(\ell_2\) ?",
    img(7, 2, (725, 160, 1020, 445), "a meter bridge: resistances X and Y in the two upper gaps, a galvanometer G between the middle terminal B and the jockey J on the wire AC, the balance length AJ being l1 = 39.8 and JC being 100 - l1, with a meter scale below and a battery and key connected between A and C")),
  opts(r"19.15 \(\Omega\) and 39.5 cm", r"8.16 \(\Omega\) and 60.5 cm", r"19.15 \(\Omega\) and 60.5 cm", r"5.16 \(\Omega\) and 39.5 cm"),
  ["B"],
  p("For a balanced meter bridge,",
    r"\(\frac{X}{39.5} = \frac{Y}{(100 - 39.5)}\)",
    r"\(\Rightarrow X = \frac{12.5 \times 39.5}{60.5} = 8.16\ \Omega\)",
    r"When X and Y are interchanged \(\ell_1\) and \((100 - \ell_1)\) will also interchange so, \(\ell_2 = 60.5\) cm"),
  note="The figure marks l1 as 39.8 whereas the question text says 39.5 cm; the text value is used in the solution.")

q(8, "Dual Nature of Radiation and Matter",
  p(r"Two electrons are moving with non-relativistic speeds perpendicular to each other. If corresponding de Broglie wavelengths are \(\lambda_1\) and \(\lambda_2\), their de Broglie wavelength in the frame of reference attached to their centre of mass is:"),
  opts(r"\(\lambda_{CM} = \lambda_1 = \lambda_2\)", r"\(\frac{1}{\lambda_{CM}} = \frac{1}{\lambda_1} + \frac{1}{\lambda_2}\)",
       r"\(\lambda_{CM} = \frac{2\lambda_1\lambda_2}{\sqrt{\lambda_1^2 + \lambda_2^2}}\)", r"\(\lambda_{CM} = \left(\frac{\lambda_1\lambda_2}{2}\right)\)"),
  ["C"],
  p(r"Momentum (p) of each electron \(\frac{h}{\lambda_1}\hat{i}\) and \(\frac{h}{\lambda_2}\hat{j}\)",
    r"velocity of centre of mass",
    r"\(V_{cm} = \frac{h}{2m\lambda_1}\hat{i} + \frac{h}{2m\lambda_2}\hat{j}\)  (\(\because p = mv\))",
    "Velocity of 1st particle about centre of mass",
    r"\(V_{1cm} = \frac{h}{2m\lambda_1}\hat{i} - \frac{h}{2m\lambda_2}\hat{j}\)",
    r"\(\lambda_{cm} = \frac{h}{\sqrt{\frac{h^2}{4\lambda_1^2} + \frac{h^2}{4\lambda_2^2}}} = \frac{2\lambda_1\lambda_2}{\sqrt{\lambda_1^2 + \lambda_2^2}}\)  \(\left(\because \lambda = \frac{h}{p}\right)\)"))

q(9, "Waves",
  p(r"A tuning fork vibrates with frequency 256 Hz and gives one beat per second with the third normal mode of vibration of an open pipe. What is the length of the pipe? (Speed of sound of air is 340 ms<sup>-1</sup>)"),
  opts("190 cm", "180 cm", "220 cm", "200 cm"),
  ["D"],
  p("According to question, tuning fork gives 1 beat/second with (N) 3rd normal mode. Therefore, organ pipe will have frequency (256 ± 1) Hz. In open organ pipe, frequency",
    r"\(n = \frac{Nv}{2\ell}\)",
    r"or, \(255 = \frac{3 \times 340}{2 \times \ell} \Rightarrow \ell = 2\text{ m} = 200\text{ cm}\)"))

q(10, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The number of amplitude modulated broadcast stations that can be accommodated in a 300 kHz band width for the highest modulating frequency 15 kHz will be:"),
  opts("20", "10", "8", "15"),
  ["B"],
  p(r"Given, modulating frequency \(f_m = 15\) Hz",
    r"\(\therefore\) Bandwidth of one channel \(= 2f_m = 30\) kHz",
    r"\(\therefore\) No of channels accommodate \(= \frac{330\ \text{kHz}}{30\ \text{kHz}} = 10\)"),
  note="The printed solution has typos: it writes the modulating frequency as 15 Hz (should be 15 kHz) and the band width as 330 kHz (should be 300 kHz). The answer 10 is unaffected.")

at(3)

q(11, "Gravitation",
  p(r"A body of mass m is moving in a circular orbit of radius R about a planet of mass M. At some instant, it splits into two equal masses. The first mass moves in a circular orbit of radius R/2, and the other mass, in a circular orbit of radius 3R/2. The difference between the final and initial total energies is:"),
  opts(r"\(-\frac{GMm}{2R}\)", r"\(+\frac{GMm}{6R}\)", r"\(-\frac{GMm}{6R}\)", r"\(\frac{GMm}{2R}\)"),
  ["C"],
  p("Initial gravitational potential energy,",
    r"\(E_i = -\frac{GMm}{2R}\)",
    "Final gravitational potential energy,",
    r"\(E_f = -\frac{GMm/2}{2\left(\frac{R}{2}\right)} - \frac{GMm/2}{2\left(\frac{3R}{2}\right)}\)",
    r"\(= -\frac{GMm}{2R} - \frac{GMm}{6R}\)",
    r"\(= -\frac{4GMm}{6R} - \frac{2GMm}{3R}\)",
    r"\(\therefore\) Difference between initial and final energy,",
    r"\(E_f - E_i = \frac{GMm}{R}\left(\frac{-2}{3} + \frac{1}{3}\right) = -\frac{GMm}{6R}\)"),
  note="Typos in the printed working (e.g. the last line should read -2/3 + 1/2, not -2/3 + 1/3); the answer -GMm/6R is correct.")

q(12, "Wave Optics",
  p(r"Light of wavelength 550 nm falls normally on a slit of width \(22.0 \times 10^{-5}\) cm. The angular position of the second minima from the central maximum will be (in radians)"),
  opts(r"\(\frac{\pi}{8}\)", r"\(\frac{\pi}{12}\)", r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{6}\)"),
  ["D"],
  p(r"If angular position of 2nd minimum from central maxima is \(\theta\) then",
    r"\(a\sin\theta = n\lambda \Rightarrow \sin\theta = \frac{2\lambda}{a} = \frac{2 \times 550 \times 10^{-9}}{22 \times 10^{-7}} = \frac{1}{2}\)",
    r"\(\therefore \theta = \frac{\pi}{6}\) rad"),
  key="Verified on review (Career Point key: option 1)",
  note="The key (option 1, pi/8) comes from a solution that used the second-maximum formula 3 lambda/2a. For the second minimum a sin(theta) = 2 lambda gives sin(theta) = 1100 nm / 2200 nm = 1/2, theta = pi/6, option 4; the solution was corrected.")

q(13, "System of Particles and Rotational Motion",
  p(r"A force of 40 N acts on a point B at the end of an L-shaped object, as shown in the figure. The angle \(\theta\) that will produce maximum moment of the force about point A is given by:",
    img(13, 3, (250, 950, 470, 1162), "an L-shaped object: a vertical arm 4 m long with point A at its top and a horizontal arm 2 m long ending at point B, where a force F acts at angle theta above the horizontal")),
  opts(r"\(\tan\theta = \frac{1}{4}\)", r"\(\tan\theta = 2\)", r"\(\tan\theta = \frac{1}{2}\)", r"\(\tan\theta = 4\)"),
  ["C"],
  p("To produce maximum moment of force line of action of force must be perpendicular to line AB.",
    img(13, 15, (730, 1250, 1010, 1465), "triangle with A at the top of a 4 m vertical side and B at the end of the 2 m horizontal base; the angle theta at A between the vertical and AB equals the angle theta that the force direction makes with the horizontal at B"),
    r"\(\therefore \tan\theta = \frac{2}{4} = \frac{1}{2}\)"))

q(14, "Laws of Motion",
  p(r"A given object takes n times more times to slide down a 45° rough inclined plane as it takes to slide down a perfectly smooth 45° incline. The coefficient of kinetic friction between the object and the incline is :".replace(r"°", "°")),
  opts(r"\(\sqrt{1 - \frac{1}{n^2}}\)", r"\(1 - \frac{1}{n^2}\)", r"\(\frac{1}{2 - n^2}\)", r"\(\sqrt{\frac{1}{1 - n^2}}\)"),
  ["B"],
  p("The coefficients of kinetic friction between the object and the incline",
    r"\(\mu = \tan\theta\left(1 - \frac{1}{n^2}\right)\)",
    r"\(\Rightarrow \mu = 1 - \frac{1}{n^2}\)  (\(\because \theta = 45^\circ\))"))

q(15, "Electrostatic Potential and Capacitance",
  p(r"The equivalent capacitance between A and B in the circuit given below is :",
    img(15, 3, (675, 400, 1075, 570), "a capacitor network between A and B: a 6 microfarad capacitor in series from A, then 2 microfarad in series, with two 5 microfarad capacitors in parallel branches below the first junction pair, a 2 microfarad capacitor hanging down to a wire returning to B, and a 4 microfarad capacitor in the end branch")),
  opts(r"4.9 \(\mu\)F", r"3.6 \(\mu\)F", r"5.4 \(\mu\)F", r"2.4 \(\mu\)F"),
  ["D"],
  p("The simplified circuit of the circuit given in question is as follows:",
    img(15, 16, (105, 490, 600, 715), "the redrawn circuit with nodes A, C, D, E, B: 6 microfarad from A to C; between C and D the 2, 5 and 5 microfarad capacitors in parallel; between E and B the 4 and 2 microfarad capacitors in parallel"),
    r"The equivalent capacitance between C & D capacitors of 2 \(\mu\)F, 5 \(\mu\)F and 5 \(\mu\)F are in parallel.",
    r"\(\therefore C_{CD} = 2 + 5 + 5 = 12\ \mu\text{F}\)  (\(\because\) In parallel grouping \(C_{eq} = C_1 + C_2 + \ldots + C_n\))",
    r"Similarly equivalent capacitance between E & B, \(C_{EB} = 4 + 2 = 6\ \mu\text{F}\)",
    "Now equivalent capacitance between A & B",
    r"\(\frac{1}{C_{eq}} = \frac{1}{6} + \frac{1}{12} + \frac{1}{6} = \frac{5}{12}\)",
    r"\(\Rightarrow C_{eq} = \frac{12}{5} = 2.4\ \mu\text{F}\)  (\(\because\) In series grouping, \(\frac{1}{C_{eq}} = \frac{1}{C_1} + \frac{1}{C_2} + \ldots + \frac{1}{C_n}\))"))

q(16, "Thermodynamics",
  p(r"A Carnot's engine works as a refrigerator between 250 K and 300 K. It receives 500 cal heat from the reservoir at the lower temperature. The amount of work done in each cycle to operate the refrigerator is:"),
  opts("420 J", "2100 J", "772 J", "2520 J"),
  ["A"],
  p(r"Given: Temperature of cold body, \(T_2 = 250\) K; temperature of hot body, \(T_1 = 300\) K",
    r"Heat received, \(Q_2 = 500\) cal; work done, \(W = ?\)",
    r"Efficiency \(= 1 - \frac{T_2}{T_1} = \frac{W}{Q_2 + W}\)",
    r"\(\Rightarrow 1 - \frac{250}{300} = \frac{W}{Q_2 + W}\)",
    r"\(W = \frac{Q_2}{5} = \frac{500 \times 4.2}{5}\) J \(= 420\) J"))

q(17, "Thermodynamics",
  p(r"One mole of an ideal monoatomic gas is compressed isothermally in a rigid vessel to double its pressure at room temperature, 27°C. The work done on the gas will be:".replace(r"°", "°")),
  opts(r"300R \(\ell\)n 6", "300R", r"300R \(\ell\)n 7", r"300R \(\ell\)n 2"),
  ["D"],
  p(r"Work done on gas \(= nRT\,\ell n\left(\frac{p_f}{p_i}\right)\)",
    r"\(= R(300)\,\ell n(2)\)  (\(\because \frac{p_f}{p_i} = 2\) given)"))

q(18, "Motion in a Straight Line",
  p("An automobile, travelling at 40 km/h, can be stopped at a distance of 40 m by applying brakes. If the same automobile is travelling at 80 km/h, the minimum stopping distance, in metres, is (assume no skidding)"),
  opts("75 m", "160 m", "100 m", "150 m"),
  ["B"],
  p(r"According to question, \(u_1 = 40\) km/h, \(v_1 = 0\) and \(s_1 = 40\) m",
    r"using \(v^2 - u^2 = 2as\);  \(0^2 - 40^2 = 2a \times 40\)  ....(i)",
    r"Again, \(0^2 - 80^2 = 2as\)  ...(ii)",
    "From eqn. (i) and (ii)",
    "Stopping distance, s = 160 m"))

at(4)

q(19, "Gravitation",
  p(r"Take the mean distance of the moon and the sun from the earth to be \(0.4 \times 10^6\) km and \(150 \times 10^6\) km respectively. Their masses are \(8 \times 10^{22}\) kg and \(2 \times 10^{30}\) kg respectively. The radius of the earth is 6400 km. Let \(\Delta F_1\) be the difference in the forces exerted by the moon at the nearest and farthest points on the earth and \(\Delta F_2\) be the difference in the force exerted by the sun at the nearest and farthest points on the earth. The, the number closest to \(\frac{\Delta F_1}{\Delta F_2}\) is:"),
  opts("2", "6", r"\(10^{-2}\)", "0.5"),
  ["A"],
  p(r"As we know, Gravitational force of attraction, \(F = \frac{GMm}{R^2}\)",
    r"\(F_1 = \frac{GM_e m}{r_1^2}\) and \(F_2 = \frac{GM_e M_s}{r_2^2}\)",
    r"\(\Delta F_1 = \frac{2GM_e m}{r_1^3}\Delta r_1\) and \(\Delta F_2 = \frac{2GM_e M_s}{r_2^3}\Delta r_2\)",
    r"\(\frac{\Delta F_1}{\Delta F_2} = \frac{m\Delta r_1}{r_1^3}\cdot\frac{r_2^3}{M_s\Delta r_2} = \left(\frac{m}{M_s}\right)\left(\frac{r_2^3}{r_1^3}\right)\left(\frac{\Delta r_1}{\Delta r_2}\right)\)",
    r"Using \(\Delta r_1 = \Delta r_2 = 2R_{earth}\); \(m = 8 \times 10^{22}\) kg; \(M_s = 2 \times 10^{30}\) kg; \(r_1 = 0.4 \times 10^6\) km and \(r_2 = 150 \times 10^6\) km",
    r"\(\frac{\Delta F_1}{\Delta F_2} = \left(\frac{8 \times 10^{22}}{2 \times 10^{30}}\right)\left(\frac{150 \times 10^6}{0.4 \times 10^6}\right)^3 \times 1 \cong 2\)"),
  note="The printed solution writes the force on the earth due to the sun with the moon's mass m in the second line of dF2 (typo); the working is otherwise as printed and the answer 2 is correct.")

q(20, "Magnetism and Matter",
  p(r"The B-H curve for a ferromagnet is shown in the figure. The ferromagnet is placed inside a long solenoid with 1000 turns/cm. The current that should be passed in the solenoid to demagnetise the ferromagnet completely is:",
    img(20, 4, (240, 755, 470, 968), "a hysteresis loop on axes B (tesla, vertical) against H (A/m, horizontal): B has marks at 1, 2 and -1, -2, H has marks at -200, -100, 100 and 200; the loop crosses the H axis at about -100 and 100")),
  opts("2 mA", "1 mA", r"40 \(\mu\)A", r"20 \(\mu\)A"),
  ["B"],
  p("Given Number of turns,",
    r"\(n = 1000\) turns/cm \(= 1000 \times 100\) turns/m",
    r"Coercivity of ferromagnet, \(H = 100\) A/m",
    "Current to demagnetise the ferromagnet, I = ?",
    r"Using, \(H = nI\)",
    r"or, \(100 = 10^5 \times I\)",
    r"\(\therefore I = \frac{100}{10^5} = 1\) mA"))

q(21, "Ray Optics and Optical Instruments",
  p(r"A planoconvex lens becomes an optical system of 28 cm focal length when its plane surface is silvered and illuminated from left to right as shown in Fig-A. If the same lens is instead silvered on the curved surface and illuminated from other side as in Fig. B, it acts like an optical system of focal length 10 cm. The refractive index of the material of lens is",
    img(21, 4, (190, 1290, 520, 1415), "Fig. A: a planoconvex lens with its plane face silvered, light arriving from the left; Fig. B: the same lens with its curved face silvered, light arriving from the right")),
  opts("1.50", "1.55", "1.75", "1.51"),
  ["B"],
  p("Case-I",
    img(21, 16, (780, 1240, 1000, 1435), "case I: a planoconvex lens plus a plane mirror on its flat face is equivalent to a concave mirror"),
    r"\(\frac{1}{f_1} = \left(\frac{\mu - 1}{R}\right)\)    \(f = -28\)",
    r"\(P = 2P_1 + P_2 \Rightarrow \frac{1}{28} = 2\left(\frac{\mu - 1}{R}\right)\)",
    r"(\(\because\) Power, \(P = \frac{1}{f}\) & \(f_{plane\ mirror} = \infty\))",
    "Case-II",
    img(21, 17, (262, 334, 500, 535), "case II: a planoconvex lens plus a concave spherical mirror on its curved face is equivalent to a concave mirror"),
    r"\(\frac{1}{f_1}\left(\frac{\mu - 1}{R}\right),\ f_2 = \frac{R}{2}\)    \(f = -10\) cm",
    r"\(P = 2P_1 + P_2\)",
    r"\(\Rightarrow \frac{1}{10} = \left(\frac{\mu - 1}{2}\right) + \frac{2}{R}\)",
    r"or, \(\frac{1}{10} = \frac{1}{28} + \frac{2}{R} \Rightarrow \frac{2}{R} = \frac{1}{10} - \frac{1}{28} = \frac{18}{280}\)",
    r"or, \(R = \frac{280}{9}\) cm",
    r"or, \(\frac{1}{28} = 2\left(\frac{\mu - 1}{280}\right)9\)",
    r"\(\Rightarrow \mu - 1 = \frac{5}{9}\)",
    r"\(\therefore \mu = 1 + \frac{5}{9} = \frac{14}{9} = 1.55\)"),
  note="In the printed working the first term of the case II equation is written (mu - 1)/2; from the next line it should be 2(mu - 1)/R = 1/28. The answer 1.55 is unaffected.")

q(22, "Oscillations",
  p(r"A body of mass M and charge q is connected to a spring of spring constant k. It is oscillating along x-direction about its equilibrium position, taken to be at x = 0, with an amplitude A. An electric field E is applied along the x-direction. Which of the following statements is correct?"),
  opts(r"The total energy of the system is \(\frac{1}{2}m\omega^2A^2 + \frac{1}{2}\frac{q^2E^2}{k}\)",
       r"The new equilibrium position is at a distance : \(\frac{2qE}{k}\) from x = 0",
       r"The new equilibrium position is at a distance: \(\frac{qE}{2k}\) from x = 0",
       r"The total energy of the system is \(\frac{1}{2}m\omega^2A^2 - \frac{1}{2}\frac{q^2E^2}{k}\)"),
  ["A"],
  p("Equilibrium position will shift to point where resultant force = 0",
    r"\(kx_{eq} = qE \Rightarrow x_{eq} = \frac{qE}{k}\)",
    r"Total energy \(= \frac{1}{2}m\omega^2A^2 + \frac{1}{2}kx_{eq}^2\)",
    r"Total energy \(= \frac{1}{2}m\omega^2A^2 + \frac{1}{2}\frac{q^2E^2}{k}\)"))

q(23, "Experimental Skills",
  p("In a screw gauge, 5 complete rotations of the screw cause it to move a linear distance of 0.25 cm. There are 100 circular scale divisions. The thickness of a wire measured by this screw gauge gives a reading of 4 main scale divisions and 30 circular scale divisions. Assuming negligible zero error, the thickness of the wire is:"),
  opts("0.0430 cm", "0.3150 cm", "0.4300 cm", "0.2150 cm"),
  ["D"],
  p("Least count",
    r"\(= \frac{\text{Value of 1 part on main scale}}{\text{Number of parts on vernier scale}}\)",
    r"\(= \frac{0.25}{5 \times 100}\) cm \(= 5 \times 10^{-4}\) cm",
    r"Reading \(= 4 \times 0.05\) cm \(+ 30 \times 5 \times 10^{-4}\) cm",
    r"\(= (0.2 + 0.0150)\) cm",
    "= 0.2150 cm (Thickness of wire)"))

q(24, "Nuclei",
  p(r"A solution containing active cobalt \(^{60}_{27}\)Co having activity of 0.8 \(\mu\)Ci and decay constant \(\lambda\) is injected in an animal's body. If 1cm<sup>3</sup> of blood is drawn from the animal's body after 10 hrs of injection, the activity found was 300 decays per minute. What is the volume of blood that is flowing in the body? (1Ci = \(3.7 \times 10^{10}\) decay per second and at t = 10 hrs \(e^{-\lambda t} = 0.84\))"),
  opts("6 litres", "7 litres", "4 litres", "5 litres"),
  ["D"],
  p(r"Let initial activity \(= N_0 = 0.8\ \mu\text{ci}\)",
    r"\(0.8 \times 3.7 \times 10^4\) dps",
    r"Activity in 1 cm<sup>3</sup> of blood at t = 10 hr, \(n = \frac{300}{60}\) dps \(= 5\) dps",
    "N = Activity of whole blood at time t = 10 hr. Total volume of the blood in the person,",
    r"\(V = \frac{N}{n}\)",
    r"\(= \frac{N_0 e^{-\lambda t}}{n} = \frac{0.8 \times 3.7 \times 10^4 \times 0.7927}{5} \cong 5\) litres"),
  note="The printed solution uses e^(-lambda t) = 0.7927, whereas the question gives 0.84 (which gives about 4.97 litres); the answer 5 litres is the same.")

at(5)

q(25, "Electric Charges and Fields",
  p(r"A charge Q is placed at a distance a/2 above the centre of the square surface of edge a as shown in the figure. The electric flux through the square surface is:",
    img(25, 5, (255, 285, 455, 525), "a square surface of edge a drawn in perspective, with a point P at height a/2 above its centre where the charge Q sits, joined to the centre by a line")),
  opts(r"\(\frac{Q}{3\varepsilon_0}\)", r"\(\frac{Q}{6\varepsilon_0}\)", r"\(\frac{Q}{2\varepsilon_0}\)", r"\(\frac{Q}{\varepsilon_0}\)"),
  ["B"],
  p("When cube is of side a and point charge Q is at the centre of the cube then the total electric flux due to this charge will pass evenly through the six faces of the cube. So, the electric flux through one face will be equal to 1/6 of the total electric flux due to this charge.",
    r"Flux through 6 faces \(= \frac{Q}{\epsilon_o}\)",
    r"\(\therefore\) Flux through 1 face, \(= \frac{Q}{6\epsilon_o}\)"))

q(26, "Atoms",
  p("The energy required to remove the electron from a singly ionized Helium atom is 2.2 times the energy required to remove an electron from Helium atom. The total energy required to ionize the Helium atom completely is:"),
  opts("20 eV", "79 eV", "109 eV", "34 eV"),
  ["B"],
  p(r"Energy required to remove e<sup>-</sup> from singly ionized helium atom \(= \frac{(13.6)z^2}{1^2} = 54.4\) eV  (\(\because Z = 2\))",
    "Energy required to remove e<sup>-</sup> from helium atom = x eV",
    r"According to question, \(54.4\text{ eV} = 2.2x \Rightarrow x = 24.73\) eV",
    "Therefore, energy required to ionize helium atom = (54.4 + 24.73) eV = 79.12 eV"))

q(27, "Electromagnetic Waves",
  p(r"A monochromatic beam of light has a frequency \(\nu = \frac{3}{2\pi} \times 10^{12}\) Hz and is propagating along the direction \(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\). It is polarized along the \(\hat{k}\) direction. The acceptable form for the magnetic field is:"),
  opts(r"\(\frac{E_0}{C}\left(\frac{\hat{i} - \hat{j}}{\sqrt{2}}\right)\cos\left[10^4\left(\frac{\hat{i} - \hat{j}}{\sqrt{2}}\right)\cdot\vec{r} - (3 \times 10^{12})t\right]\)",
       r"\(\frac{E_0}{C}\left(\frac{\hat{i} - \hat{j}}{\sqrt{2}}\right)\cos\left[10^4\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\cdot\vec{r} - (3 \times 10^{12})t\right]\)",
       r"\(\frac{E_0}{C}\vec{k}\cos\left[10^4\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\cdot\vec{r} + (3 \times 10^{12})t\right]\)",
       r"\(\frac{E_0}{C}\frac{(\hat{i} + \hat{j} + \vec{k})}{\sqrt{3}}\cos\left[10^4\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\cdot\vec{r} + (3 \times 10^{12})t\right]\)"),
  ["B"],
  p(r"\(\omega = 2\pi\nu = 3 \times 10^{12}\ \text{s}^{-1}\) and \(k = \frac{\omega}{c} = \frac{3 \times 10^{12}}{3 \times 10^8} = 10^4\ \text{m}^{-1}\)",
    r"For a wave travelling along \(\hat{n} = \frac{\hat{i} + \hat{j}}{\sqrt{2}}\) the phase is \(k\,\hat{n}\cdot\vec{r} - \omega t\).",
    r"\(\vec{B}\) is along \(\hat{n} \times \hat{E} = \frac{\hat{i} + \hat{j}}{\sqrt{2}} \times \hat{k} = \frac{\hat{i} - \hat{j}}{\sqrt{2}}\), with magnitude \(\frac{E_0}{c}\).",
    r"\(\therefore \vec{B} = \frac{E_0}{c}\left(\frac{\hat{i} - \hat{j}}{\sqrt{2}}\right)\cos\left[10^4\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\cdot\vec{r} - (3 \times 10^{12})t\right]\)"),
  key="Verified on review (Career Point key: option 1)",
  note="No solution is printed and the key gives option 1, whose phase uses (i - j)/sqrt2 instead of the propagation direction. With k = omega/c = 10^4 along (i + j)/sqrt2 and B along (i + j)/sqrt2 x k = (i - j)/sqrt2, the field is option 2; a short solution was added.")

q(28, "Motion in a Straight Line",
  p(r"The velocity-time graphs of a car and a scooter are shown in the figure. (i) the difference between the distance travelled by the car and the scooter in 15 s and (ii) the time at which the car will catch up with the scooter are, respectively",
    img(28, 5, (770, 360, 975, 535), "velocity-time graph, velocity in m/s against time in s: the car line OAB rises from the origin O to 45 m/s at 15 s (point A) and then stays at 45 m/s (to B at 25 s); the scooter is a horizontal line EG at 30 m/s; marks at 15, 30, 45 on the velocity axis and 5, 10, 15, 20, 25 on the time axis")),
  opts("337.5m and 25 s", "225.5m and 10s", "112.5m and 22.5s", "112.5m and 15s"),
  ["C"],
  p(r"Using equation, \(\alpha = \frac{v - u}{t}\) and \(S = ut + \frac{1}{2}at^2\)",
    "Distance travelled by car in 15 sec",
    r"\(= \frac{1}{2}\frac{45}{15}(15)^2 = \frac{675}{2}\) m",
    r"Distance traveled by scooter in 15 seconds \(= 30 \times 15 = 450\) (\(\because\) distance = speed \(\times\) time)",
    r"Distance between distance travelled by car and scooter in 15 sec, \(450 - 337.5 = 112.5\) m",
    "Let car catches scooter in time t;",
    r"\(\frac{675}{2} + 45(t - 15) = 30t\)",
    r"\(337.5 + 45t - 675 = 30t\)",
    r"\(\Rightarrow 15t = 337.5\)",
    r"\(\Rightarrow t = 22.5\) sec"))

q(29, "Moving Charges and Magnetism",
  p(r"A Helmholtz coil has pair of loops, each with N turns and radius R. They are placed coaxially at distance R and the same current I flows through the loops in the same direction. The magnitude of magnetic field at P, midway between the centres A and C, is given by (Refer to figure):",
    img(29, 5, (735, 845, 1030, 950), "two circular loops of radius R with centres A and C a distance R apart on a common axis, and the midpoint P between them; current arrows run the same way round both loops; the diameter 2R of the left loop is marked")),
  opts(r"\(\frac{4N\mu_0 I}{5^{3/2}R}\)", r"\(\frac{8N\mu_0 I}{5^{3/2}R}\)", r"\(\frac{4N\mu_0 I}{5^{1/2}R}\)", r"\(\frac{8N\mu_0 I}{5^{1/2}R}\)"),
  ["B"],
  p("Point P is situated at the mid-point of the line joining the centres of the circular wires which have same radii (R). The magnetic fields (B) at P due to the currents in the wires are in same direction.",
    "Magnitude of magnetic field at point, P",
    r"\(B = 2\left\{\frac{\mu_0 N I R^2}{2\left(R^2 + \frac{R^2}{4}\right)^{3/2}}\right\}\)",
    r"\(= \frac{\mu_0 N I R^2}{\frac{5^{3/2}R^3}{8}} = \frac{8\mu_0 N I}{5^{3/2}R}\)"))

q(30, "Ray Optics and Optical Instruments",
  p(r"A particle is oscillating on the X-axis with an amplitude 2 cm about the point \(x_0 = 10\) cm with a frequency \(\omega\). A concave mirror of focal length 5 cm is placed at the origin (see figure)",
    "Identify the correct statements:",
    "(a) The image executes periodic motion",
    "(b) The image executes non-periodic motion",
    r"(c) The turning points of the image are asymmetric w.r.t the image of the point at x = 10 cm",
    r"(d) The distance between the turning points of the oscillation of the image is \(\frac{100}{21}\)",
    img(30, 6, (225, 272, 480, 433), "a concave mirror with its pole at x = 0 on the left and a horizontal axis; the particle oscillates about the point x0 = 10 cm, shown by a double-headed arrow")),
  opts("(b), (d)", "(b), (c)", "(a), (c), (d)", "(a), (d)"),
  ["C"],
  p("When object is at 8 cm",
    r"Image \(V_1 = \frac{f \times u}{u - f} = \frac{5 \times 8}{8 - 5} = -\frac{40}{3}\) cm",
    "When object is at 12 cm",
    r"Image \(V_2 = \frac{f \times u}{u - f} = \frac{5 \times 12}{12 - 5} = -\frac{60}{7}\)",
    r"Separation \(= |V_1 - V_2| = \frac{40}{3} - \frac{60}{7} = \frac{100}{21}\) cm",
    "So A, C and D are correct statements."))

paper.save()
