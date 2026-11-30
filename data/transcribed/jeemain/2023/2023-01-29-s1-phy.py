"""29 Jan 2023 Shift 1, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-29-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Current Electricity",
  p("Ratio of thermal energy released in two resistors R and 3R connected in parallel in an electric circuit is :"),
  opts("1 : 3", "3 : 1", "1 : 1", "1 : 27"),
  ["B"],
  p("Resistances are in parallel.",
    "Potential difference across the resistors are same",
    r"\(\frac{E_1}{E_2} = \frac{(V^2/R_1)t}{(V^2/R_2)t} = \frac{R_2}{R_1} = \frac{3R}{R} = \frac{3}{1}\)",
    r"\(E_1 : E_2 = 3 : 1\)"))

q(2, "Gravitation",
  p("Two particles of equal mass 'm' move in a circle of radius 'r' under the action of their mutual gravitational attraction. The speed of each particle will be :"),
  opts(r"\(\sqrt{\frac{Gm}{r}}\)", r"\(\sqrt{\frac{Gm}{4r}}\)", r"\(\sqrt{\frac{4Gm}{r}}\)", r"\(\sqrt{\frac{Gm}{2r}}\)"),
  ["B"],
  p(img(2, 2, (190, 585, 570, 675), "two masses m at the ends of a diameter of the circle, centre of mass (com) between them, each at distance r from it, with the gravitational force F_G on one mass directed towards the other"),
    "Gravitational force will provide centripetal force.",
    r"\(\frac{Gmm}{(2r)^2} = \frac{mv^2}{r} \Rightarrow \frac{Gm}{4r} = v^2 \Rightarrow v = \sqrt{\frac{Gm}{4r}}\)"))

q(3, "Laws of Motion",
  p(r"A block of mass m slides down the plane inclined at angle \(30^\circ\) with an acceleration g/4. The value of coefficient of kinetic friction will be :"),
  opts(r"\(\frac{2\sqrt{3}+1}{2}\)", r"\(\frac{2\sqrt{3}-1}{2}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{1}{2\sqrt{3}}\)"),
  ["D"],
  p(img(3, 2, (165, 945, 500, 1130), "block on a plane inclined at 30 degrees sliding down with acceleration g/4; forces N, mg sin(theta) along the plane, mu mg cos(theta) friction up the plane"),
    r"\(mg\sin\theta - \mu g m\cos\theta = ma\)",
    r"\(\frac{g}{2} - \frac{\mu g\sqrt{3}}{2} = \frac{g}{4}\)",
    r"\(\frac{1}{2} - \frac{\sqrt{3}\mu}{2} = \frac{1}{4}\)",
    r"\(\frac{1}{2} - \frac{1}{4} = \frac{\sqrt{3}}{2}\mu\ ,\ \ \mu = \frac{1}{2\sqrt{3}}\)"))

at(3)

q(4, "Motion in a Plane",
  p(r"A stone is projected at angle \(30^\circ\) to the horizontal. The ratio of kinetic energy of the stone at point of projection to its kinetic energy at the highest point of flight will be -"),
  opts("4 : 1", "1 : 2", "4 : 3", "1 : 4"),
  ["C"],
  p("Let initial velocity = v",
    r"Velocity at maximum height = \(v\cos 30^\circ = \frac{\sqrt{3}v}{2}\)",
    r"\(KE_1 = KE_{initial} = \frac{1}{2}mv^2\)",
    r"\(KE_2 = KE\) at \(h_{max} = \frac{1}{2}m\left(\frac{\sqrt{3}v}{2}\right)^2 = \frac{3mv^2}{8}\)",
    r"So, \(KE_1 : KE_2\)",
    r"\(\frac{1}{2}mv^2 : \frac{3}{8}mv^2\)",
    "4 : 3"))

q(5, "Nuclei",
  p("If a radioactive element having half-life of 30 min is undergoing beta decay, the fraction of radioactive element remains undecayed after 90 min. will be"),
  opts(r"\(\frac{1}{8}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{4}\)", r"\(\frac{1}{16}\)"),
  ["A"],
  p("Half life of decay = 30 min.",
    r"Initial no. of nuclei = \(N_o\)",
    r"after 30 min. (1 half life) remaining nuclei = \(\frac{N_o}{2}\)",
    r"after 60 min. (2nd half life) remaining nuclei = \(\frac{N_o}{4}\)",
    r"after 90 min. (3rd half life) remaining nuclei = \(\frac{N_o}{8}\)",
    r"\(\frac{N}{N_o} = \frac{N_o}{8N_o} = \frac{1}{8}\)"))

q(6, "Wave Optics",
  p("In a young's double slit experiment, two slits are illuminated with a light of wavelength 800 nm. The line joining \\(A_1\\) P is perpendicular to \\(A_1\\) \\(A_2\\) as shown in the figure. If the first minimum is detected at P, the value of slits separation 'a' will be",
    img(6, 3, (480, 1215, 740, 1350), "source illuminating slits A1 and A2 separated by a; point P on the screen at distance D from the slits, level with A1 (A1P perpendicular to A1A2)"),
    "The distance of screen from slits D = 5 cm"),
  opts("0.4mm", "0.2 mm", "0.5 mm", "0.1 mm"),
  ["B"],
  p(img(6, 4, (170, 170, 620, 408), "slits S1 and S2 separated by a, screen at distance D; P on the screen at height a/2 above the axis, level with S1; S2P = sqrt(D^2 + a^2)"),
    r"Path difference, \(\Delta x = \sqrt{D^2 + a^2} - D\)",
    r"\(\frac{\lambda}{2} = \sqrt{D^2 + a^2} - D\)",
    r"\(\frac{\lambda}{2} = D\left[1 + \frac{a^2}{2D^2} - 1\right]\ \ \ \therefore\) (Binomial expansion)",
    r"\(\frac{\lambda}{2} = \frac{a^2}{2D}\)",
    r"\(a = \sqrt{D\lambda}\)",
    r"\(a = \sqrt{5 \times 10^{-2} \times 800 \times 10^{-9}}\)",
    r"\(a = 2 \times 10^{-4}\) m = 0.2 mm"))

at(4)

q(7, "Thermodynamics",
  p("Given below are two statements : One is labelled as Assertion A and the other is labelled as Reason R.",
    "<strong>Assertion A :</strong> If dQ and dW represent the heat supplied to the system and the work done on the system respectively. Then according to the first law of thermodynamics dQ = dU – dW.",
    "<strong>Reason R :</strong> First law of thermodynamics is based on law of conservation of energy.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both A and R are correct but R is not the correct explanation of A",
       "A is correct but R is not correct",
       "A is not correct but R is correct",
       "Both A and R are correct and R is the correct explanation of A"),
  ["D"],
  p("Both A and R are correct and R is the correct explanation of A"))

q(8, "Electromagnetic Waves",
  p("Which of the following are true ?",
    "A. Speed of light in vacuum is dependent on the direction of propagation.",
    "B. Speed of light in a madium is independent of the wavelength of light.",
    "C. The speed of light is independent of the motion of the source.",
    "D. The speed of light in a medium is independent of intensity.",
    "Choose the correct answer from the options given below :"),
  opts("B and D only", "C and D only", "A and C only", "B and C only"),
  ["B"],
  p(r"\(c = \frac{1}{\sqrt{\mu_0\varepsilon_0}}\)"))

at(5)

q(9, "Electromagnetic Waves",
  p(r"If the height of transmitting and receiving antennas are 80 m each, the maximum line of sight distance will be : Given : earth's radius = \(6.4 \times 10^6\) m"),
  opts("36 km", "32 km", "28 km", "64 km"),
  ["D"],
  p(r"\(d_{max} = \sqrt{2Rh_t} + \sqrt{2Rh_r}\)",
    r"\(d_{max} = \sqrt{2 \times 6400 \times 10^3 \times 80} + \sqrt{2 \times 6400 \times 10^3 \times 80}\)",
    r"\(d_{max} = 64\) km."))

q(10, "Electric Charges and Fields",
  p(r"In a cuboid of dimension \(2L \times 2L \times L\), a charge q is placed at the centre of the surface 'S' having area of \(4L^2\). The flux through the opposite surface to 'S' is given by"),
  opts(r"\(\frac{q}{12\varepsilon_0}\)", r"\(\frac{q}{2\varepsilon_0}\)", r"\(\frac{q}{3\varepsilon_0}\)", r"\(\frac{q}{6\varepsilon_0}\)"),
  ["D"],
  p("We can put similar cuboid on above this cuboid to make symmetry about charge",
    img(10, 5, (470, 520, 760, 820), "cuboid ABCD-base of side 2L by 2L and height L with charge q at the centre of its top face, and a similar cuboid drawn dashed on top to form a cube of side 2L"),
    r"Flux through this whole cube = \(\frac{q}{\varepsilon_0}\)",
    r"As total faces are 6, so flux through ABCD is \(\frac{q}{6\varepsilon_0}\)"))

q(11, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which one of the following statement is not correct in the case of light emitting diodes ?",
    "A. It is a heavily doped p-n junction.",
    "B. It emits light only when it is forward biased.",
    "C. It emits light only when it is reverse biased.",
    "D. The energy of the light emitted is equal to or slightly less than the energy gap of the semiconductor used.",
    "Choose the correct answer from the options given below :"),
  opts("B", "C", "A", "C and D"),
  ["B"],
  p(img(11, 5, (175, 1180, 420, 1375), "circuit with a light emitting diode connected across a battery")))

at(6)

q(12, "Moving Charges and Magnetism",
  p("The magnitude of magnetic induction at mid point O due to current arrangement as shown in Fig will be",
    img(12, 6, (490, 160, 720, 250), "wire carrying current I along A to B, down to C, and a second wire from E to D and up to T, arranged about the mid point O with arm lengths a")),
  opts("0", r"\(\frac{\mu_0 I}{\pi a}\)", r"\(\frac{\mu_0 I}{2\pi a}\)", r"\(\frac{\mu_0 I}{4\pi a}\)"),
  ["B"],
  p(r"\(B_0 = B_{AB} + B_{BC} + B_{ED} + B_{ET}\)",
    r"\(= 0 + \frac{\mu_0 I}{4\pi\frac{a}{2}} + 0 + \frac{\mu_0 I}{4\pi\frac{a}{2}} = \frac{\mu_0 I}{\pi a}\)"))

q(13, "Waves",
  p("A person observes two moving trains. 'A' reaching the station and 'B' leaving the station with equal speed of 30 m/s. If both trains emit sounds with frequency 300 Hz, (Speed of sound : 330 m/s) approximate difference of frequencies heard by the person will be :"),
  opts("33 Hz", "80 Hz", "10 Hz", "55 Hz"),
  ["D"],
  p(img(13, 6, (170, 605, 640, 695), "train B and train A each moving at 30 m/s towards the left, with the person standing between them; both emit 300 Hz"),
    r"Apparent frequency \(f = \left(\frac{V \pm V_o}{V \pm V_s}\right)f_o\)",
    r"(for leaving train) \(f_B = \left(\frac{V}{V + V_s}\right)f_o\) \([V_o = 0]\)",
    r"\(f_B = \left(\frac{330}{330 + 30}\right) \times 300 = 275\) Hz",
    r"(for reaching train) \(f_A = \left(\frac{V}{V - V_s}\right) \times f_o = \left(\frac{330}{330 - 30}\right) \times 300 = 330\) Hz",
    r"Beat frequency = \(f_A - f_B\)",
    "= 330 – 275 = 55 Hz"))

q(14, "Mechanical Properties of Fluids",
  p(r"Surface tension of a soap bubble is \(2.0 \times 10^{-2}\ \mathrm{Nm^{-1}}\). Work done to increase the radius of soap bubble from 3.5 cm to 7 cm will be : Take \(\left[\pi = \frac{22}{7}\right]\)"),
  opts(r"\(9.24 \times 10^{-4}\) J", r"\(18.48 \times 10^{-4}\) J", r"\(0.72 \times 10^{-4}\) J", r"\(5.76 \times 10^{-4}\) J"),
  ["B"],
  p(r"The energy for soap bubble is given by \(U = S \times 2 \times 4\pi R^2\)",
    "When 'S' is surface tension R is radius",
    r"\(\Delta U = S \times 8\pi\left(R_2^2 - R_1^2\right)\)",
    r"\(\Delta U = 2 \times 10^{-2}\ \mathrm{N/m} \times 8\pi(7^2 - (3.5)^2) \times 10^{-4}\)",
    r"\(= \frac{16\pi \times 10^{-2}(49 - 12.25)}{10^4} = 588\pi \times 10^{-6} = 588 \times \frac{22}{7} \times 10^{-6}\)",
    r"\(\Delta U = 1848 \times 10^{-6}\ \mathrm{J} = 18.48 \times 10^{-4}\ \mathrm{J}\)"))

at(7)

_g = "graph of B_y(0, a, z) against z"
q(15, "Moving Charges and Magnetism",
  p(r"A single current carrying loop of wire carrying current I flowing in anticlockwise direction seen from +ve z direction and lying in xy plane is shown in figure. The plot of \(\hat{j}\) component of magnetic field (By) at a distance 'a' (less than radius of the coil) and on yz plane vs z coordinate looks like",
    img(15, 7, (400, 195, 780, 430), "circular loop in the xy plane centred at the origin (0,0,0) with the z axis horizontal and y axis vertical; a horizontal line parallel to the z axis at height a on the yz plane")),
  opts(img(15, 7, (195, 430, 590, 555), _g + ": zero at z = 0, rising to two symmetric maxima on either side and falling away, always positive"),
       img(15, 7, (195, 560, 590, 700), _g + ": a flat plateau around z = 0 that drops to zero at both ends"),
       img(15, 7, (195, 765, 610, 905), _g + ": a sharp peak at z = 0 decaying symmetrically on both sides"),
       img(15, 7, (195, 912, 560, 1110), _g + ": zero at z = 0, negative minimum for negative z and positive maximum for positive z, tending to zero at large |z|")),
  ["D"],
  p(img(15, 7, (170, 1150, 1050, 1390), "loop with the line at height a on the yz plane, and the plot of B_y against z: antisymmetric about z = 0, negative for z < 0 and positive for z > 0, tending to zero as z tends to plus or minus infinity")))

at(8)

q(16, "Laws of Motion",
  p(r"A car is moving on a horizontal curved road with radius 50 m. The approximate maximum speed of car will be, if friction between tyres and road is 0.34 [take g = 10 \(\mathrm{ms^{-2}}\)]"),
  opts(r"3.4 \(\mathrm{ms^{-1}}\)", r"13 \(\mathrm{ms^{-1}}\)", r"14 \(\mathrm{ms^{-1}}\)", r"22.4 \(\mathrm{ms^{-1}}\)"),
  ["B"],
  p(r"For max speed, \(\mu mg = \frac{mv^2}{r}\)",
    r"\(V = \sqrt{\mu g r}\)",
    r"\(V = \sqrt{0.34 \times 10 \times 50}\)",
    "V = 13 m/s"))

q(17, "Electromagnetic Induction",
  p("Find the mutual inductance in the arrangement, when a small circular loop of wire of radius 'R' is placed inside a large square loop of wire of side L (L &gt;&gt;R). The loops are coplanar and their centres coincide :",
    img(17, 8, (530, 680, 700, 860), "small circular loop of radius R at the centre of a large square loop of side L")),
  opts(r"\(M = \frac{2\sqrt{2}\mu_0 R^2}{L}\)", r"\(M = \frac{\sqrt{2}\mu_0 R^2}{L}\)", r"\(M = \frac{2\sqrt{2}\mu_0 R}{L^2}\)", r"\(M = \frac{2\sqrt{2}\mu_0 R}{L^2}\)"),
  ["A"],
  p(r"\(B_1 = \frac{\mu_o i_1}{4\pi\left(\frac{L}{2}\right)}(\sin 45^\circ + \sin 45^\circ) \times 4\)",
    r"\(B_1 = \frac{2\sqrt{2}\mu_o i_1}{\pi L}\ ;\ \ \phi_{21} = \left(\frac{2\sqrt{2}\mu_o i_1}{\pi L}\right)(\pi R^2)\ ;\ \ \phi_{21} = \left(\frac{2\sqrt{2}\mu_o \pi R^2}{\pi L}\right)i_1\)",
    r"\(M_{21} = \frac{2\sqrt{2}\mu_o R^2}{L}\)"))

at(9)

q(18, "Dual Nature of Radiation and Matter",
  p(r"The threshold wavelength for photoelectric emission from a material is 5500 \(\mathrm{\AA}\). Photoelectrons will be emitted, when this material is illuminated with monochromatic radiation from a",
    "(A) 75 W infra-red lamp",
    "(B) 10 W infra-red lamp",
    "(C) 75 W ultra-violet lamp",
    "(D) 10W ultra-violet lamp"),
  opts("C only", "B and C only", "C and D only", "A and D only"),
  ["C"],
  p(r"\(\lambda_{th} = 550\) nm, So to eject electrons, the wavelength of light should be \(\lambda < \lambda_{th}\)",
    r"\(\lambda < 550\) nm. So ultra-violet light will be able to eject the electrons."))

q(19, "Units and Measurement",
  p("Match List I with List -II",
    "<table><tr><th>List-I (Physical Quantity)</th><th>List-II (Dimensional Formula)</th></tr>"
    r"<tr><td>A. Pressure gradient</td><td>I. \([M^0L^2T^{-2}]\)</td></tr>"
    r"<tr><td>B. Energy density</td><td>II. \([M^1L^{-1}T^{-2}]\)</td></tr>"
    r"<tr><td>C. Electric Field</td><td>III. \([M^1L^{-2}T^{-2}]\)</td></tr>"
    r"<tr><td>D. Latent heat</td><td>IV. \([M^1L^1T^{-2}A^{-1}]\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-II , B-III, C-I, D-IV", "A-III , B-II, C-IV, D-I", "A-II , B-III, C-IV, D-I", "A-III , B-II, C-I, D-IV"),
  ["B"],
  p(r"A-III \(\frac{dP}{dx} = \frac{f}{A.L} = \frac{MLT^{-2}}{L^3} = M^1L^{-2}T^{-2}\)",
    r"B–II \(U_d = \frac{Energy}{volume} = \frac{ML^2T^{-2}}{L^3} = ML^{-1}T^{-2}\)".replace("\\u2013", "–"),
    r"C–IV \(E = \frac{F}{q} = \frac{MLT^{-2}}{AT} = M^1L^1T^{-3}A^{-1}\)".replace("\\u2013", "–"),
    r"D–I \(L = \frac{Heat}{mass} = \frac{energy}{mass} = \frac{ML^2T^{-2}}{M} = L^2T^{-2}\)".replace("\\u2013", "–")),
  note="Item IV is printed as [M1 L1 T-2 A-1] in the question but the solution derives M1 L1 T-3 A-1, the dimensions of electric field; the answer is unaffected.")

q(20, "Kinetic Theory",
  p(r"A bicycle tyre is filled with air having pressure of 270 kPa at \(27^\circ\)C. The approximate pressure of the air in the tyre when the temperature increases to \(36^\circ\)C is"),
  opts("262 kPa", "270 kPa", "360 kPa", "278 kPa"),
  ["D"],
  p(r"\(PV = nRT\) (ideal gas equation)",
    "For constant volume",
    r"\(P \propto T\)",
    r"\(\frac{P_1}{P_2} = \frac{T_1}{T_2}\)",
    r"\(\frac{270\ \mathrm{kPa}}{P_2} = \frac{(273 + 27)\mathrm{K}}{(273 + 36)\mathrm{K}}\)",
    r"\(P_2 = (270\ \mathrm{kPa})\left(\frac{309}{300}\right) \approx 278\) kPa"),
  key="Verified on review (printed key: option 4)",
  note="The question was cut off after 'when the temperature increases'; restored 'to 36 °C is', the temperature the solution uses. At constant volume P2 = 270 × 309/300 ≈ 278 kPa.")

at(10)

q(21, "Thermal Properties of Matter",
  p(r"A body cools from \(60^\circ\)C to \(40^\circ\)C in 6 minutes. If, temperature of surroundings is \(10^\circ\)C. Then, after the next 6 minutes, its temperature will be ____ \(^\circ\)C."),
  [],
  {"value": 28, "tolerance": 0},
  p(r"\(\frac{T_i - T_f}{t} = k\left(\frac{T_i + T_f}{2} - T_s\right)\)",
    r"\(\Rightarrow \frac{60 - 40}{6} = k\left(\frac{100}{2} - 10\right)\)",
    r"\(\frac{20}{6} = k\,40\ \ldots(1)\)",
    r"\(\frac{40 - T}{6} = k\left(\frac{40 + T}{2} - 10\right)\ \ldots(2)\)",
    "divide (1) & (2)",
    r"\(T = 28^\circ\)C"))

q(22, "Motion in a Straight Line",
  p(r"A tennis ball is dropped on to the floor from a height of 9.8 m. It rebounds to a height 5.0 m. Ball comes in contact with the floor for 0.2s. The average acceleration during contact is ____ \(\mathrm{ms^{-2}}\). (Given g = 10 \(\mathrm{ms^{-2}}\))"),
  [],
  {"value": 120, "tolerance": 0},
  p(img(22, 10, (165, 640, 540, 845), "ball dropped from 9.8 m reaching the floor with speed v, and rebounding with speed v1 up to a height of 5 m where its speed is zero"),
    r"\(v = \sqrt{2gh} = \sqrt{2 \times 10 \times 9.8} = 14\) m/s",
    "After collision ball rebound to height 5m",
    r"\(0 = v_1^2 - 2 \times g \times 5\)",
    r"\(v_1 = \sqrt{2 \times g \times 5} = \sqrt{2 \times 10 \times 5} = 10\) m/s",
    r"Average acceleration = \(\frac{v_1 - (-v)}{t} = \frac{10 + 14}{0.2} = \frac{24}{0.2} = 120\ \mathrm{m/s^2}\)"))

q(23, "Work, Energy and Power",
  p(r"A 0.4 kg mass takes 8s to reach ground when dropped from a certain height 'P' above surface of earth. The loss of potential energy in the last second of fall is ____ J. (Take g = 10 \(\mathrm{m/s^2}\))"),
  [],
  {"value": 300, "tolerance": 0},
  p("Loss in potential energy = gain in kinetic energy",
    r"Velocity after 8 sec \(v_2 = 10 \times 8 = 80\) m/s",
    r"Velocity after 7 sec \(v_1 = 10 \times 7 = 70\) m/s",
    "In last second gain in K.E.",
    r"\(= \frac{1}{2}m\left(v_2^2 - v_1^2\right) = \frac{1}{2} \times 0.4\ (6400 - 4900) = 300\) J"))

at(11)

q(24, "Electromagnetic Induction",
  p(r"A certain elastic conducting material is stretched into a circular loop. It is placed with its plane perpendicular to a uniform magnetic field B = 0.8 T. When released the radius of the loop starts shrinking at a constant rate of 2 \(\mathrm{cms^{-1}}\). The induced emf in the loop at an instant when the radius of the loop is 10 cm will be ____ mV."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(e = \left|\frac{d\phi}{dt}\right| = \frac{d(BA)}{dt}\)",
    r"\(= B\frac{d(\pi r^2)}{dt}\)",
    r"\(= B\pi\,2r\frac{dr}{dt}\)",
    r"\(= 0.8 \times \pi \times 2 \times 10 \times 2 \times 10^{-4} = 10\) mV."))

q(25, "Wave Optics",
  p(r"As shown in the figure, three identical polaroids \(P_1\), \(P_2\) and \(P_3\) are placed one after another. The pass axis of \(P_2\) and \(P_3\) are inclined at angle of \(60^\circ\) and \(90^\circ\) with respect to axis of \(P_1\). The source S has an intensity of 256 \(\frac{\mathrm{W}}{\mathrm{m^2}}\). The intensity of light at point O is ________ \(\frac{\mathrm{W}}{\mathrm{m^2}}\).",
    img(25, 11, (350, 600, 830, 780), "source S followed by three polaroids P1, P2 and P3 with pass axes at 0, 60 and 90 degrees to the axis of P1, and the observation point O with x, y, z axes")),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(I = I_0\cos^2\phi\)",
    r"\(I_1 = \frac{256}{2}\cos^2 60^\circ = 32\ \frac{\mathrm{W}}{\mathrm{m^2}}\)",
    r"\(I_2 = 32\cos^2 30^\circ = 24\ \frac{\mathrm{W}}{\mathrm{m^2}}\)"))

q(26, "Electric Charges and Fields",
  p(r"A Point charge \(q_1 = 4q_0\) is placed at origin. Another point charge \(q_2 = -q_0\) is placed at x = 12 cm. Charge of proton is \(q_0\). The proton is placed on x axis so that the electrostatic force on the proton is zero. In this situation, the position of the proton from the origin is ____ cm."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"As all charges are in equilibrium \(\therefore\) force on \(q_0 = 0\)",
    img(26, 11, (170, 1125, 670, 1215), "charges 4q0 at (0, 0), -q0 at (12 cm, 0) and the proton q0 at (x cm, 0) along the x axis"),
    r"In equilibrium, \(\frac{K(4q_0)(q_0)}{(x \times 10^{-2})^2} = \frac{K(q_0)(q_0)}{[(x - 12) \times 10^{-2}]^2}\)",
    r"\(\frac{4}{x^2} = \frac{1}{(x - 12)^2}\ ;\ \ \frac{2}{x} = \frac{1}{x - 12}\ ;\ \ 2x - 24 = x\)",
    "x = 24 cm"))

at(12)

q(27, "System of Particles and Rotational Motion",
  p(r"A Solid sphere of mass 2 kg is making pure rolling on a horizontal surface with kinetic energy 2240 J. The velocity of centre of mass of the sphere will be ____ \(\mathrm{ms^{-1}}\)"),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(KE = \frac{1}{2}I_{cm}\omega^2 + \frac{1}{2}mv^2\)",
    r"\(= \frac{1}{2} \times \frac{2}{5}mR^2 \times \frac{v^2}{R^2} + \frac{1}{2}mv^2 \Rightarrow \frac{mv^2}{5} + \frac{mv^2}{2} \Rightarrow \frac{7}{10}mv^2 = \frac{7}{10} \times 2 \times v^2 = 2240\)",
    r"\(v^2 = \frac{22400}{14}\ ;\ \ v = 40\) m/s"))

q(28, "Current Electricity",
  p(r"In a metre bridge experiment the balance point is obtained if the gaps are closed by \(2\Omega\) and \(3\Omega\). A shunt of X \(\Omega\) is added to \(3\Omega\) resistor to shift the balancing point by 22.5 cm. The value of X is ______."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(28, 12, (240, 500, 940, 775), "metre bridge: left, 2 ohm and 3 ohm in the gaps with the balance point C at distance l from A and 100 - l from B; right, a shunt X in parallel with the 3 ohm resistor with the balance point shifted to l + 22.5 from A and 77.5 - l from B"),
    r"\(2(100 - \ell) = 3\ell\ ;\ \ \ell = 40\) cm",
    r"\(\frac{2}{62.5} = \frac{3x}{(3 + x)(37.5)}\ ;\ \ 75 + 25x = 62.5x\ ;\ \ x = \frac{75}{37.5} = 2\)"))

q(29, "Waves",
  p(r"Two simple harmonic waves having equal amplitudes of 8 cm and equal frequency of 10 Hz are moving along the same direction. The resultant amplitude is also 8 cm. The phase difference between the individual waves is ____ degree."),
  [],
  {"value": 120, "tolerance": 0},
  p(r"\(A_1 = 8\) cm.",
    r"\(A_2 = 8\) cm",
    "A = 8 cm",
    r"\(A^2 = A_1^2 + A_2^2 + 2A_1A_2\cos\phi\)",
    r"\(64 = 64 + 64 + 2 \times 64 \times \cos\phi\)",
    r"\(64 = 2 \times 64\,(1 + \cos\phi)\)",
    r"\(\cos\phi = -\frac{1}{2}\ ;\ \ \phi = 120^\circ\)"))

q(30, "Nuclei",
  p(r"A radioactive element \({}^{242}_{92}\mathrm{X}\) emits two \(\alpha\)-particles, one electron and two positrons. The product nucleus is represented by \({}^{234}_{P}\mathrm{Y}\). The value of P is"),
  [],
  {"value": 87, "tolerance": 0},
  p(r"\({}^{242}_{92}\mathrm{X} \xrightarrow{2\alpha\text{-decay}} {}^{234}_{88}\mathrm{X}_1 + 2\,{}^{4}_{2}\mathrm{He} \xrightarrow{{}^{0}_{-1}e\text{-decay}} {}^{234}_{89}\mathrm{X}_2 + {}^{0}_{-1}e \xrightarrow{2\,{}^{0}_{+1}e\text{-decay}} {}^{234}_{87}\mathrm{Y}\)",
    "P = 87"))

paper.save()
