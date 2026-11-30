"""4 Sep 2020 Shift 2, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-04-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Gravitation",
  p(r"A body is moving in a low circular orbit about a planet of mass M and radius R. The radius of the orbit can be taken to be R itself. Then the ratio of the speed of this body in the orbit to the escape velocity from the planet is :"),
  opts("1", r"\(\frac{1}{\sqrt{2}}\)", r"\(\sqrt{2}\)", "2"),
  ["B"],
  p(r"\(\frac{v_0}{v_e} = \frac{\sqrt{\frac{Gm}{r}}}{\sqrt{\frac{2Gm}{r}}} = \frac{1}{\sqrt{2}}\)"))

q(2, "Dual Nature of Radiation and Matter",
  p(r"In a photoelectric effect experiment, the graph of stopping potential V versus reciprocal of wavelength obtained is shown in the figure. As the intensity of incident radiation is increased :",
    img(2, 3, (470, 730, 770, 915), "graph of stopping potential Vs (vertical axis) against 1/lambda (horizontal axis): a straight line rising to the right from a point on the horizontal axis, making an angle theta with the axis")),
  opts("Slope of the straight line get more steep", "Graph does not change", "Straight line shifts to right", "Straight line shifts to left"),
  ["B"],
  p(r"\(eV_S = h\nu - w\)",
    r"\(V_S = \frac{h\nu}{e} - \frac{w}{e}\)",
    "Frequency and work function are constant therefore graph does not change."))

q(3, "Laws of Motion",
  p(r"A small ball of mass m is thrown upward with velocity u from the ground. The ball experiences a resistive force \(mkv^2\) where v is it speed. The maximum height attained by the ball is :"),
  opts(r"\(\frac{1}{2k}\tan^{-1}\frac{ku^2}{g}\)", r"\(\frac{1}{k}\ln\left(1 + \frac{ku^2}{2g}\right)\)",
       r"\(\frac{1}{k}\tan^{-1}\frac{ku^2}{2g}\)", r"\(\frac{1}{2k}\ln\left(1 + \frac{ku^2}{g}\right)\)"),
  ["D"],
  p(r"\(F_{net} = ma\)",
    r"\(-mg - mkv^2 = mv\frac{dv}{ds}\)",
    r"\(v\frac{dv}{ds} = -g - kv^2\)",
    r"\(-\int_{v_0}^{0}\frac{v\,dv}{g + kv^2} = \int_0^{h_{max}} ds = h_{max}\)",
    r"\(h_{max} = \frac{1}{2k}\ln\left(\frac{g + kv_0^2}{g}\right)\)"))

at(4)

q(4, "Electrostatic Potential and Capacitance",
  p(r"A capacitor C is fully charged with voltage \(V_0\). After disconnecting the voltage source, it is connected in parallel with another uncharged capacitor of capacitance C/2. The energy loss in the process after the charge is distributed between the two capacitors is :"),
  opts(r"\(\frac{1}{6}CV_0^2\)", r"\(\frac{1}{2}CV_0^2\)", r"\(\frac{1}{4}CV_0^2\)", r"\(\frac{1}{3}CV_0^2\)"),
  ["A"],
  p(img(4, 4, (225, 680, 615, 870), "a charged capacitor C0 with its plus plate on the left and voltage V0, above an uncharged capacitor C0/2, joined in parallel as the arrow shows"),
    "heat loss",
    r"\(H = \frac{C_1C_2}{2(C_1 + C_2)}(V_1 - V_2)^2\)",
    r"\(= \frac{C \times \frac{C}{2}}{2\left(C + \frac{C}{2}\right)}(V_0 - 0)^2 = \frac{C}{6}V_0^2\)",
    r"\(H = \frac{1}{6}C_0V_0^2\)"),
  key="Verified on review (NTA key: option 3, Resonance: option 1)",
  note="Energy loss = C1C2 V0^2 / (2(C1 + C2)) = (C x C/2) V0^2 / (3C) = CV0^2/6, option (1); NTA's option (3) does not follow. Resonance's answer and working are right.")

at(5)

q(5, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the operation performed by the circuit given below :",
    img(5, 5, (400, 160, 860, 366), "three NOR-type gates, one for each of the inputs A, B and C (each with its two inputs joined), whose outputs feed a three-input NOR gate that gives the final output")),
  opts("NOT", "AND", "NAND", "OR"),
  ["B"],
  p(img(5, 5, (240, 430, 410, 486), "a NOR gate with its two inputs joined together, which acts as a NOT gate"),
    "Behaves like a not gate so boolean equation will be",
    r"\(y = \overline{\bar{A} + \bar{B} + \bar{C}}\)",
    r"\(y = A \cdot B \cdot C\)",
    "whole arrangement behaves like a AND gate"))

q(6, "Electromagnetic Waves",
  p(r"The electric field of a plane electromagnetic wave is given by \(\vec{E} = E_0(\hat{x} + \hat{y})\sin(kz - \omega t)\). Its magnetic field will be given by"),
  opts(r"\(\frac{E_0}{c}(\hat{x} + \hat{y})\sin(kz - \omega t)\)", r"\(\frac{E_0}{c}(\hat{x} - \hat{y})\sin(kz - \omega t)\)",
       r"\(\frac{E_0}{c}(\hat{x} - \hat{y})\cos(kz - \omega t)\)", r"\(\frac{E_0}{c}(-\hat{x} + \hat{y})\sin(kz - \omega t)\)"),
  ["D"],
  p(r"\(\vec{E} \times \vec{B} \parallel \vec{C}\)"))

q(7, "Waves",
  p(r"The driver of bus approaching a big wall notices that the frequency of his bus's horn changes from 420 Hz to 490 Hz when he hears it after it gets reflected from the wall. Find the speed of the bus if speed of the sound is 330 ms<sup>&minus;1</sup> :"),
  opts(r"81 kmh<sup>&minus;1</sup>", r"71 kmh<sup>&minus;1</sup>", r"61 kmh<sup>&minus;1</sup>", r"91 kmh<sup>&minus;1</sup>"),
  ["D"],
  p("Frequency appeared at wall",
    r"\(f_w = \frac{330}{330 - v}f\)  ...(1)",
    r"\(f' = \frac{330 + v}{330}f_w = \frac{330 + v}{330 - v}f\)",
    r"\(490 = \frac{330 + v}{330 - v}\times 420\)",
    r"\(v = \frac{330 \times 7}{91} \approx 25.38\) m/s = 91 km/h"))

at(6)

q(8, "Electromagnetic Induction",
  p(r"A series L-R circuit is connected to a battery of emf V. If the circuit is switched on at t = 0, then the time at which the energy stored in the inductor reaches (1/n) times of its maximum value, is :"),
  opts(r"\(\frac{L}{R}\ln\left(\frac{\sqrt{n}}{\sqrt{n} - 1}\right)\)", r"\(\frac{L}{R}\ln\left(\frac{\sqrt{n} - 1}{\sqrt{n}}\right)\)",
       r"\(\frac{L}{R}\ln\left(\frac{\sqrt{n}}{\sqrt{n} + 1}\right)\)", r"\(\frac{L}{R}\ln\left(\frac{\sqrt{n} + 1}{\sqrt{n} - 1}\right)\)"),
  ["A"],
  p(img(8, 6, (270, 405, 410, 455), "a battery of emf E in series with a switch S, drawn as a short line", level=215),
    r"Potential energy stored in inductor is given by \(U = \frac{1}{2}LI^2\)",
    r"\(U \propto I^2\)",
    r"\(\frac{U}{U_0} = \left(\frac{I}{I_0}\right)^2\)",
    r"\(\frac{1}{n} = \left(\frac{I}{I_0}\right)^2\)",
    r"\(\frac{I}{I_0} = 1 - e^{-Rt/L} = \frac{1}{\sqrt{n}}\)",
    r"\(t = \frac{L}{R}\ln\frac{\sqrt{n}}{\sqrt{n} - 1}\)"))

q(9, "Work, Energy and Power",
  p(r"A person pushes a box on a rough horizontal plateform surface. He applies a force of 200 N over a distance of 15m. Thereafter, he gets progressively tired and his applied force reduces linearly with distance to 100 N. The total distance through which the box has been moved is 30 m. What is the work done by the person during the total movement of the box?"),
  opts("5250 J", "3280 J", "2780 J", "5690 J"),
  ["A"],
  p(img(9, 6, (210, 1010, 580, 1220), "graph of force F against distance x: constant at 200 N from 0 to 15 m, then falling in a straight line to 100 N at 30 m, with a dashed line at 100 N"),
    r"\(W = \text{area} = (200 \times 15) + \frac{1}{2}(100 + 200)\times 15\)",
    r"\(= 3000 + 2250\)",
    r"\(W = 5250\) J"))

at(7)

q(10, "Thermodynamics",
  p("Match the thermodynamics processes taking place in a system with the correct conditions. In the table : DQ is the heat supplied, DW is the work done and DU is change in internal energy of the system.",
    "Match the following",
    r"(I) Adiabatic &nbsp;&nbsp; (A) \(\Delta W = 0\)",
    r"(II) Isothermal &nbsp;&nbsp; (B) \(\Delta Q = 0\)",
    r"(III) Isochoric &nbsp;&nbsp; (C) \(\Delta U \neq 0,\ \Delta W \neq 0,\ \Delta Q \neq 0\)",
    r"(IV) Isobaric &nbsp;&nbsp; (D) \(\Delta U = 0\)"),
  opts(r"I \(\to\) A, II \(\to\) A, III \(\to\) B, IV \(\to\) C", r"I \(\to\) B, II \(\to\) D, III \(\to\) A, IV \(\to\) C",
       r"I \(\to\) A, II \(\to\) B, III \(\to\) D, IV \(\to\) D", r"I \(\to\) B, II \(\to\) A, III \(\to\) D, IV \(\to\) C"),
  ["B"],
  p(r"In Adiabatic \(\Delta Q = 0\)",
    r"In Isothermal \(\Delta U = 0\)",
    r"In Isochoric \(\Delta W = 0\)"),
  key="Verified on review (printed key: option 2)",
  note="The source printed (III) Isobaric and (IV) Isochoric, a swap: with those labels no option is right, and the key (2) needs III = Isochoric (W = 0) and IV = Isobaric (all of U, W, Q nonzero), so the two labels are restored to that order and the solution's 'In Isochoric W != 0' is corrected to W = 0. Option (4) prints 'IV -> Cs', read as 'IV -> C'.")

q(11, "System of Particles and Rotational Motion",
  p(r"Consider two uniform discs of the same thickness and different radii \(R_1 = R\) and \(R_2 = \alpha R\) made of the same material. If the ratio of their moments of inertia \(I_1\) and \(I_2\), respectively, about their axes is \(I_1 : I_2 = 1 : 16\) then the value of \(\alpha\) is :"),
  opts("2", "4", r"\(2\sqrt{2}\)", r"\(\sqrt{2}\)"),
  ["A"],
  p(r"Moment of inertia of disc is given by \(I = \frac{MR^2}{2} = \frac{[\rho(\pi R^2)t]R^2}{2}\)",
    r"\(I \propto R^4\)",
    r"\(\frac{I_2}{I_1} = \left(\frac{R_2}{R_1}\right)^4\)",
    r"\(\frac{16}{1} = \alpha^4\)",
    r"\(\alpha = 2\)"))

q(12, "Units and Measurement",
  p(r"A quantity x is given by \((IFv^2/WL^4)\) in terms of moment of inertia I, force F, velocity v, work W and length L. The dimensional formula for x is same as that of :"),
  opts("force constant", "energy density", "Planck's constant", "coefficient of viscosity"),
  ["B"],
  p(r"\(\frac{IFv^2}{WL^4} = \frac{(M^1L^2)(M^1L^1T^{-2})(L^1T^{-1})^2}{(M^1L^2T^{-2})(L^4)} = M^1L^{-1}T^{-2}\) = Energy density"),
  note="The printed working has the speed squared as \\((L^1T^{-2})^2\\) and an intermediate step \\(\\frac{M^1L^{-2}T^{-2}}{L^3}\\), which do not follow; written here with the correct \\((L^1T^{-1})^2\\) and the intermediate step left out. The result and the key are unaffected.")

at(8)

q(13, "Moving Charges and Magnetism",
  p(r"A circular coil has moment of inertia 0.8 kg m<sup>2</sup> around any diameter and is carrying current to produce a magnetic moment of 20 am<sup>2</sup>. The coil is kept initially in a vertical position and it can rotate freely around a horizontal diameter. When a uniform magnetic field of 4T is applied along the vertical, it starts rotating around its horizontal diameter. The angular speed the coil acquires after rotating by 60&deg; will be :"),
  opts(r"20 rad s<sup>&minus;1</sup>", r"10 rad s<sup>&minus;1</sup>", r"\(20\pi\) rad s<sup>&minus;1</sup>", r"\(10\pi\) rad s<sup>&minus;1</sup>"),
  ["B"],
  p("From energy conservation",
    r"\(\frac{1}{2}I\omega^2 = U_{in} - U_f\)",
    r"\(= -MB\cos 60^\circ - (-MB)\)",
    r"\(\frac{MB}{2} = \frac{1}{2}I\omega^2\)",
    r"\(\frac{20 \times 4}{2} = \frac{1}{2}(0.8)\omega^2\)",
    r"\(100 = \omega^2\)",
    r"\(\omega = 10\) rad/s"))

q(14, "Magnetism and Matter",
  p(r"A paramagnetic sample shows a net magnetisation of 6A/m when it is placed in an external magnetic field of 0.4 T at a temperature of 4K. When the sample is placed in an external magnetic field of 0.3T at a temperature of 24K, then the magnetisation will be :"),
  opts("4 A/m", "0.75 A/m", "2.25 A/m", "1 A/m"),
  ["B"],
  p(r"\(M = \frac{CB_{ext}}{T}\)",
    r"Putting the value we get \(M = 0.75\) A/m"),
  note="The printed working ends with 'N = 0.25 A/m'; with \\(C = 60\\) from the first case, \\(M = 60 \\times 0.3 / 24 = 0.75\\) A/m, which is option (2). Corrected to 0.75.")

q(15, "Current Electricity",
  p(r"The value of current \(i_1\) flowing from A to C in the circuit diagram is :",
    img(15, 8, (450, 905, 775, 1170), "an 8 V battery across the points A and C of a bridge: A to B 2 ohm, B to C 2 ohm, A to D 2 ohm, D to C 2 ohm, B to D through two 5 ohm resistors in series, and A to C through two 4 ohm resistors in series, the current i1 flowing in the 4 ohm resistor from A")),
  opts("5A", "0.75 A", "2.25 A", "1 A"),
  ["D"],
  p(img(15, 9, (225, 140, 495, 375), "the same bridge redrawn with the 8 V battery below: currents i1, i2 and i3 leaving the left node through the upper 2 ohm, the 4 ohm and the lower 2 ohm resistors"),
    r"\(i_2 = \frac{8}{4 + 4} = 1\) Amp"),
  key="Verified on review (printed key: option 2)",
  note="The printed key (2) and the 'A/m' units of options 2 to 4 are carried over from Q14 (whose answer is (2) 0.75 A/m). The bridge is balanced (2, 2, 2, 2 ohm), so B, D and the midpoint of the 4 ohm path are all at 4 V and the 5 ohm resistors carry no current; i1 = 8/(4 + 4) = 1 A, option (4), as the printed solution itself finds.")

at(9)

q(16, "Electric Charges and Fields",
  p(r"A particle of charge q and mass m is subjected to an electric field \(E = E_0(1 - ax^2)\) in the x&ndash;direction, where a and \(E_0\) are constants. Initially the particle was at rest at x = 0. Other than the initial position the kinetic energy of the particle becomes zero when the distance of the particle from the origin is :"),
  opts("a", r"\(\sqrt{\frac{1}{a}}\)", r"\(\sqrt{\frac{3}{a}}\)", r"\(\sqrt{\frac{2}{a}}\)"),
  ["C"],
  p(r"\(W_{ex} = \Delta K\), \(K_f - K_i = 0\)",
    r"\(\int_0^x qE\,dx = 0\)",
    r"\(q\int_0^x E_0(1 - ax^2)\,dx = 0\)",
    r"\(qE_0\int_0^x (1 - ax^2)\,dx = 0\)",
    r"\(x - \frac{ax^3}{3} = 0\)",
    r"\(1 - \frac{ax^2}{3} = 0\)",
    r"\(\frac{ax^2}{3} = 1\)",
    r"\(x^2 = \frac{3}{a}\)",
    r"\(x = \sqrt{\frac{3}{a}}\)"))

at(10)

q(17, "Mechanical Properties of Fluids",
  p(r"Two identical cylindrical vessels are kept on the ground and each contain the same liquid of density d. The area of the base of both vessels is S but the height of liquid in one vessel is \(x_1\) and in the other, \(x_2\). When both cylinders are connected through a pipe of negligible volume very close to the bottom, the liquid flows from one vessel to the other until it comes to equilibrium at a new height. The change in energy of the system in the process is :"),
  opts(r"\(\frac{3}{4}gdS(x_2 - x_1)^2\)", r"\(\frac{1}{4}gdS(x_2 - x_1)^2\)", r"\(gdS(x_2 + x_1)^2\)", r"\(gdS(x_2^2 + x_1^2)\)"),
  ["B"],
  p(img(17, 10, (210, 370, 545, 620), "two identical vessels of base area S joined near the bottom by a pipe with a valve, filled with liquid of density rho to heights x1 on the left and x2 on the right"),
    r"Initial height of liquid in container's of same cross section are \(x_1\) and \(x_2\) respectively. Now value is opened find loss in potential energy when water level be become same",
    r"loss in PE \(= U_i - U_f\)",
    r"\(= \left[\rho(A)x_1\frac{x_1}{2} + \rho Ax_2\frac{x_2}{2}\right]g - \left[\rho A\left(\frac{x_1 + x_2}{2}\right)\times\left(\frac{x_1 + x_2}{4}\right)\times 2\right]g\)",
    r"\(= \rho Ag\left[\frac{x_1^2}{2} + \frac{x_2^2}{2} - \frac{(x_1 + x_2)^2}{4}\right] = \frac{\rho Ag(x_1 - x_2)^2}{4}\)"))

q(18, "System of Particles and Rotational Motion",
  p(img(18, 10, (220, 885, 405, 1055), "a rectangular sheet 60 cm wide and 80 cm high with x and y axes along its bottom and left edges, the centre of mass O inside it and the corner point O' at the top right"),
    "For a uniform rectangular sheet shown in the figure, the ratio of moments of inertia about the axes perpendicular to the sheet and passing through O (the centre of mass) and O' (corner point) is:"),
  opts("1/2", "1/4", "2/3", "1/8"),
  ["B"],
  p(r"\(\frac{I_O}{I_{O'}} = \frac{\frac{M}{12}(a^2 + b^2)}{\frac{M}{12}(a^2 + b^2) + M\left(\frac{a^2}{4} + \frac{b^2}{4}\right)} = \frac{\frac{M}{12}(a^2 + b^2)}{\frac{M}{3}(a^2 + b^2)} = \frac{1}{4}\)"))

at(11)

q(19, "Mechanical Properties of Solids",
  p(r"A cube of metal is subjected to a hydrostatic pressure 4GPa. The percentage change in the length of the side of the cube is close to : (Given bulk modulus of metal, \(B = 8 \times 10^{10}\) Pa)"),
  opts("1.67", "5", "20", "0.6"),
  ["A"],
  p(r"\(\Delta P = (B)\frac{\Delta V}{V} = B \times 3\frac{\Delta L}{L}\)",
    r"Putting the value of \(\Delta P\) and B we get \(\frac{\Delta L}{L}\times 100 = 1.67\)"))

q(20, "Nuclei",
  p(r"Find the Binding energy per nucleon for \(^{120}_{50}\mathrm{Sn}\). Mass of proton \(m_p = 1.00783\) U, mass of neutron \(m_n = 1.00867\) U and mass of tin nucleus \(m_{sn} = 119.902199\) U. (take 1U = 931 MeV)"),
  opts("9.0 MeV", "8.5 MeV", "8.0 MeV", "7.5 MeV"),
  ["B"],
  p(r"Binding energy \(= (\Delta M)C^2 = (\Delta M)\,931\)",
    r"put the value of \(\Delta M\)",
    "BE = 8.5 MeV"))

q(21, "Current Electricity",
  p(r"Four resistance 40&Omega;, 60&Omega;, 90&Omega;, and 110&Omega; make the arms of a quadrilateral ABCD. Across AC is a battery of emf 40V and internal resistance negligible. The potential difference across BD in V is ......",
    img(21, 11, (415, 755, 625, 950), "a quadrilateral ABCD with 40 ohm between A and B, 60 ohm between B and C, 90 ohm between A and D and 110 ohm between D and C, and a 40 V battery connected across A and C")),
  [], {"value": 2, "tolerance": 0},
  p(img(21, 11, (225, 1020, 375, 1170), "the same quadrilateral ABCD with its four resistors and the 40 V battery across A and C"),
    "From KVL",
    r"\(V_B - 60\left(\frac{40}{100}\right) + 110\left(\frac{40}{200}\right) = V_D\)",
    r"\(V_B - V_D = 2\)"))

at(12)

q(22, "Ray Optics and Optical Instruments",
  p(r"The distance between an object and a screen is 100 cm. A lens can produce real image of the object on the screen for two different positions between the screen and the object. The distance between these two positions is 40 cm. If the power of the lens is close to \(\left(\frac{N}{100}\right)\)D where N is an integer, the value of N is .........."),
  [], {"value": 476, "tolerance": 0},
  p(r"\(f = \frac{D^2 - d^2}{4D} = \frac{100^2 - 40^2}{4(100)} = \frac{(100 + 40)(100 - 40)}{4(100)} = 21\) cm",
    r"\(P = \frac{1}{f} = \frac{100}{21} = \frac{N}{100}\)",
    r"\(N = 476.19\)"),
  key="Verified on review (NTA key: 5, Resonance: 476.19)",
  note="By the displacement method f = (100^2 - 40^2)/400 = 21 cm, so P = 100/21 D = 4.76 D = N/100 and the integer N is 476. NTA's 5 is the power in dioptres, not N.")

q(23, "Kinetic Theory",
  p(r"The change in the magnitude of the volume of an ideal gas when a small additional pressure \(\Delta P\) is applied at a constant temperature, is the same as the change when the temperature is reduced by a small quantity \(\Delta T\) at constant pressure. The initial temperature and pressure of the gas were 300 K and 2 atm. respectively. If \(|\Delta T| = C|\Delta P|\) then value of C in (K/atm) is ...."),
  [], {"value": 150, "tolerance": 0},
  p(r"\(PV = nRT\)",
    r"\(P\Delta V + V\Delta P = 0\)",
    r"\(\Delta V = -\frac{\Delta P}{P}V\)  ...(i)",
    "In second case",
    r"\(P\Delta V = -nR\Delta T\)",
    r"\(\Delta V = -\frac{nR\Delta T}{P}\)  ...(ii)",
    "equating (i) and (ii)",
    r"\(\frac{nR\Delta T}{P} = \frac{\Delta P}{P}V\)",
    r"\(\Delta T = \Delta P\,\frac{V}{nR}\)",
    r"\(C = \frac{V}{nR}\)",
    "Putting the value of V, n and R, C = 150"))

at(13)

q(24, "Motion in a Straight Line",
  p(r"The speed verses time graph for a particle is shown in the figure. The distance travelled (in m) by the particle during the time interval t = 0 to t = 5 s will be .....",
    img(24, 13, (500, 170, 725, 355), "graph of speed u in m/s (vertical axis, marks 2 to 10) against time in s (horizontal axis, marks 1 to 5): a straight line from the origin passing through the point (5 s, 8 m/s)", level=215)),
  [], {"value": 20, "tolerance": 0},
  p(img(24, 13, (215, 415, 555, 625), "speed v against time t: a straight line from the origin rising to 8 m/s at t = 5 s, with dashed lines to the axes"),
    r"Distance = Area of \(|v| - t\) graph",
    r"\(= \frac{1}{2}\times 8\times 5 = 20\) m"))

q(25, "Wave Optics",
  p(r"Orange light of wavelength \(6000 \times 10^{-10}\) m illuminates a single slit of width \(0.6 \times 10^{-4}\) m. the maximum possible number of diffraction minima produced on both sides of the central maximum is :...."),
  [], {"value": 198, "tolerance": 0},
  p(r"Light of wavelength \(6000 \times 10^{-10}\) m passes through a single slit of width \(0.6 \times 10^{-4}\) m. Find height of highest order of minima on both side central maxima",
    "for minima",
    r"\(d\sin\theta = n\lambda\)",
    r"\(\sin\theta = \frac{n\lambda}{d} \lt 1\)",
    r"\(n \le \frac{d}{\lambda}\)",
    r"\(n \lt \frac{0.6\times 10^{-4}}{6000\times 10^{-10}}\)",
    r"\(n \lt 100\)",
    "So n = 1, 2, ..., 99 on each side, and the total number of minima on both sides of the central maximum = 99 + 99 = 198"),
  key="Verified on review (printed key: 200)",
  note="a/lambda = 100, and the n = 100 minimum would be at theta = 90 degrees, which cannot be formed, so n runs 1 to 99 on each side: 198 minima. The printed working gets n < 100 but then counts 100 per side for 200; its last line is corrected to 99 + 99 = 198.")

paper.save()
