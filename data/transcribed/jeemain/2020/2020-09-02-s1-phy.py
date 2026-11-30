"""2 Sep 2020 Shift 1, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-02-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Work, Energy and Power",
  p(r"A particle of mass m with an initial velocity \(u\hat{i}\) collides perfectly elastically with a mass 3 m at rest. It moves with a velocity \(v\hat{j}\) after collision, then, v is given by"),
  opts(r"\(v = \sqrt{\frac{2}{3}}u\)", r"\(v = \frac{u}{\sqrt{3}}\)", r"\(v = \frac{1}{\sqrt{6}}u\)", r"\(v = \frac{u}{\sqrt{2}}\)"),
  ["D"],
  p("From momentum conservation",
    r"\(mu\hat{i} + 0 = mv\hat{j} + 3m\vec{v}'\)",
    r"\(\vec{v}' = \frac{u}{3}\hat{i} - \frac{v}{3}\hat{j}\)",
    r"From kinetic energy conservation \(\frac{1}{2}mu^2 = \frac{1}{2}mv^2 + \frac{1}{2}(3m)\left[\left(\frac{u}{3}\right)^2 + \left(\frac{v}{3}\right)^2\right]\)",
    r"Solving \(v = \frac{u}{\sqrt{2}}\)"))

q(2, "Waves",
  p(r"Two identical strings X and Z made of same material have tension \(T_x\) and \(T_z\) in them. If their fundamental frequencies are 450 Hz and 300 Hz, respectively, then the ratio \(T_x/T_z\) is :"),
  opts("1.25", "0.44", "1.4", "2.25"),
  ["D"],
  p(r"\(f_x = \frac{1}{2\ell}\sqrt{\frac{T_x}{\mu}}\)",
    r"\(f_z = \frac{1}{2\ell}\sqrt{\frac{T_z}{\mu}}\)",
    r"\(\frac{f_x}{f_z} = \frac{450}{300} = \sqrt{\frac{T_x}{T_z}}\)",
    r"\(\Rightarrow T_x/T_z = 9/4 = 2.25\)"))

at(4)

q(3, "Mechanical Properties of Fluids",
  p(r"A cylindrical vessel containing a liquid is rotated about its axis so that the liquid rises at its sides as shown in the figure. The radius of vessel is 5 cm and the angular speed of rotation is \(\omega\) rad s<sup>&minus;1</sup>. The difference in the height, h (in cm) of liquid at the centre of vessel and at the sides will be :",
    img(3, 4, (515, 180, 715, 475), "a cylindrical vessel of width 10 cm rotating about its vertical axis with angular speed omega; the liquid surface is a paraboloid, lower at the axis, and the height difference h between the centre and the sides is marked", level=228)),
  opts(r"\(\frac{5\omega^2}{2g}\)", r"\(\frac{2\omega^2}{25g}\)", r"\(\frac{25\omega^2}{2g}\)", r"\(\frac{2\omega^2}{5g}\)"),
  ["C"],
  p(img(3, 4, (225, 590, 450, 810), "a rotating cylindrical vessel with a parabolic liquid surface, showing a thin strip of width dr at radius r and height change dh"),
    r"\(\rho\, dr\, \omega^2 r = \rho g\, dh\)",
    r"\(\omega^2 \int_0^R r\,dr = g\int_0^h dh\)",
    r"\(\frac{\omega^2 R^2}{2} = gh\)",
    r"\(h = \frac{\omega^2 R^2}{2g} = \frac{25\omega^2}{2g}\)"))

q(4, "Experimental Skills",
  p(r"The least count of the main scale of a vernier callipers is 1 mm. Its vernier scale is divided into 10 divisions and coincide with 9 divisions of the main scale. When jaws are touching each other, the 7<sup>th</sup> division of vernier scale coincides with a division of main scale and the zero of vernier scale is lying right side of the zero of main scale. When this vernier is used to measure length of cylinder the zero of the vernier scale between 3.1 cm and 3.2 cm and 4<sup>th</sup> VSD coincides with a main scale division. The length of the cylinder is (VSD is vernier scale division)"),
  opts("2.99 cm", "3.07 cm", "3.21 cm", "3.2 cm"),
  ["B"],
  p(r"Zero Error \(= 0 + 7 \times 0.1 = 0.070\)",
    r"Vernier reading \(= (3.1 + 4 \times 0.01) - 0.07 = 3.07\)"))

at(5)

q(5, "Kinetic Theory",
  p("A gas mixture consists of 3 moles of oxygen and 5 moles of argon at temperature T. Assuming the gases to be ideal and the oxygen bond to be rigid, the total internal energy (in units of RT) of the mixture is :"),
  opts("15", "13", "20", "11"),
  ["A"],
  p(r"\(\frac{f_1 n_1 RT_1}{2} + \frac{f_2 n_2 RT_2}{2} = 3 \times \frac{5}{2}RT + \frac{5}{2} \times 3RT = 15\)"))

q(6, "Wave Optics",
  p(r"Interference fringes are observed on a screen by illuminating two thin slits 1 mm apart with a light source (\(\lambda\) = 632.8 nm). The distance between the screen and the slits is 100 cm. If a bright fringe is observed on a screen at distance of 1.27 mm from the central bright fringe, then the path difference between the waves, which are reaching this point from the slits is close to :"),
  opts("2.87", "2 nm", r"1.27 \(\mu\)m", r"2.05 \(\mu\)m"),
  ["C"],
  p(r"\(\Delta P = d\sin\theta\)",
    r"\(= d\theta\)",
    r"\(= \frac{dy}{D} = \frac{10^{-3} \times 1.270\ \text{mm}}{1\ \text{m}} = 1.27\ \mu\)m"),
  note="Option (1) is printed as \"2.87\" with no unit; kept as printed.")

q(7, "Electromagnetic Waves",
  p(r"An amplitude modulated waves is represented by expression \(v_m = 5(1 + 0.6\cos 6280t)\sin(211 \times 10^4 t)\) volts. The minimum and maximum amplitudes of the amplitude modulated wave are, respectively:"),
  opts(r"5V, 8V", r"\(\frac{5}{2}\)V, 8V", r"3V, 5V", r"\(\frac{3}{2}\)V, 5V"),
  ["B"],
  p("From Given Equation",
    r"\(\mu = 0.6\)",
    r"\(A_m = \mu A_c\)",
    r"\(\frac{A_{max.} + A_{min}}{2} = A_c = 5\) ......(1)",
    r"\(\frac{A_{max.} - A_{min}}{2} = 3\) ......(2)",
    "From Equation (1) + (2)",
    r"\(A_{max} = 8\)",
    "From Equation (1) &minus; (2)",
    r"\(A_{min} = 2\)"),
  status="NEEDS_REVIEW",
  note="Check NTA's final answer key for 2 Sep 2020 Shift 1 Physics. Reading 'minimum and maximum amplitudes' as the envelope, Amax = 5(1 + 0.6) = 8 V and Amin = 5(1 − 0.6) = 2 V, which matches no option (Resonance's own working also gets 2 V, yet prints (2), 5/2 V and 8 V); reading it as the spectral components, the side bands are μAc/2 = 1.5 V and the carrier 5 V, which is option (4). If NTA's final key is (4), set D; if NTA dropped the question, mark BONUS; option (2) is not right either way.")

q(8, "Gravitation",
  p(r"The mass density of a spherical galaxy varies as \(\frac{K}{r}\) over a large distance 'r' from its center. In that region, a small star is in a circular orbit of radius R. Then the period of revolution, T depends on R as :"),
  opts(r"\(T^2 \propto \frac{1}{R^3}\)", r"\(T^2 \propto R\)", r"\(T \propto R\)", r"\(T^2 \propto R^3\)"),
  ["B"],
  p(r"\(M = \int \rho\, dV\)",
    r"\(M = \int_0^{r=R_0} \frac{k}{r}4\pi r^2\,dr\)",
    r"\(M = 4\pi k\int_0^{R_0} r\,dr\)",
    r"\(M = \frac{4\pi k R_0^2}{2} = 2\pi k R^2\)",
    img(8, 6, (205, 240, 380, 385), "a circle with the mass M at its centre and a small star of mass m on its edge at distance R"),
    r"\(F_G = \frac{GMm}{R_0^2} = m\omega_0^2 R\)",
    r"\(\Rightarrow \frac{G\,\frac{4\pi k R^2}{2}}{R^2} = \omega_0^2 R \Rightarrow \omega_0 = \sqrt{\frac{2\pi KG}{R}}\)",
    r"\(\because T = \frac{2\pi}{\omega_0} = \frac{2\pi\sqrt{R}}{\sqrt{2\pi KG}} = \sqrt{\frac{2\pi R}{KG}}\)",
    r"\(\Rightarrow T^2 \propto R\)"))

at(6)

q(9, "Moving Charges and Magnetism",
  p(r"A beam of protons with speed \(4 \times 10^5\) ms<sup>&minus;1</sup> enters a uniform magnetic field of 0.3T at an angle of 60&deg; to the magnetic field. the pitch of the resulting helical path of protons is close to : (Mass of the proton = \(1.67 \times 10^{-27}\) kg, charge of the proton = \(1.69 \times 10^{-19}\) C)"),
  opts("12 cm", "2 cm", "4 cm", "5 cm"),
  ["C"],
  p(r"Pitch \(= (V\cos\theta)T\)",
    r"\(= (V\cos\theta)\frac{2\pi m}{eB}\)",
    r"\(= (4 \times 10^5 \cos 60^\circ)\frac{2\pi}{0.3 \times 10}\left(\frac{1.67 \times 10^{-27}}{1.69 \times 10^{-19}}\right)\)",
    r"\(= 4\) cm"))

q(10, "System of Particles and Rotational Motion",
  p(r"A uniform cylinder of mass M and radius R is to be pulled over a step of height a (a &lt; R) by applying a force F at its centre 'O' perpendicular to the plane through the axes of the cylinder on the edge of the step (see figure). The minimum value of F required is :",
    img(10, 6, (530, 1040, 710, 1200), "a cylinder of radius R with centre O resting against a step of height a; the force F acts at O, inclined upward and away from the step", level=228)),
  opts(r"\(Mg\sqrt{1 - \left(\frac{R - a}{R}\right)^2}\)", r"\(Mg\sqrt{1 - \frac{a^2}{R^2}}\)", r"\(Mg\sqrt{\left(\frac{R}{R - a}\right) - 1}\)", r"\(Mg\frac{a}{R}\)"),
  ["A"],
  p(img(10, 7, (270, 107, 650, 280), "the cylinder at the edge of the step showing F at O, the weight mg, the normal reaction N and friction f at the edge, with R making angle theta to the horizontal"),
    r"\(FR > mg\cos\theta R\)",
    r"\(F > mg\cos\theta\)",
    r"\(F > mg\frac{\sqrt{R^2 - (R - a)^2}}{R} \Rightarrow Mg\sqrt{1 - \left(\frac{R - a}{R}\right)^2}\)"))

at(7)

q(11, "Laws of Motion",
  p(r"A bead of mass m stays at point P (a, b) on a wire bent in the shape of a parabola \(y = 4Cx^2\) and rotating with angular speed \(\omega\) (see figure). The value of \(\omega\) is (neglect friction)",
    img(11, 7, (500, 490, 720, 665), "a parabola y = Cx squared opening upward in the xy-plane, rotating about the y axis with angular speed omega; a bead sits at point P(a, b) with dashed lines to the axes")),
  opts(r"\(\sqrt{2gC}\)", r"\(\sqrt{\frac{2gC}{ab}}\)", r"\(\sqrt{\frac{2g}{C}}\)", r"\(2\sqrt{2gC}\)"),
  ["D"],
  p(img(11, 7, (240, 780, 650, 1000), "free-body diagram of the bead on the parabola: normal reaction N, weight mg, the centrifugal force m omega squared a along x, with components along and perpendicular to the tangent at angle theta"),
    r"\(m\omega^2 a\cos\theta = mg\sin\theta\)",
    r"\(\omega = \sqrt{\frac{g\tan\theta}{a}}\)",
    r"\(y = 4cx^2\)",
    r"\(\tan\theta = \frac{dy}{dx} = 8xC\)",
    r"\((\tan\theta)_{a,b} = 8aC\)",
    r"\(\omega = \sqrt{\frac{g \times 8ac}{a}} = 2\sqrt{2gc}\)"),
  key='Verified on review (Resonance: option (4))',
  note="The PDF prints the parabola as y = Cx² (with a gap where a character is missing), but Resonance's working uses y = 4Cx², which is the original paper's wording; restored to y = 4Cx². Then mω²a cosθ = mg sinθ with tanθ = 8Ca gives ω = 2√(2gC), option (4).")

at(8)

q(12, "Units and Measurement",
  p("If speed V, area A and force F are chosen as fundamental units, then the dimension of Young's modulus will be :"),
  opts(r"\(FA^2V^{-3}\)", r"\(FA^2V^{-1}\)", r"\(FA^2V^{-2}\)", r"\(FA^{-1}V^0\)"),
  ["D"],
  p(r"\(Y \propto F^a V^b A^c\) &nbsp;&nbsp; \(Y = \left(\frac{F}{A}\right)\)",
    r"\(\frac{MLT^{-2}}{L^2} \propto (M^1L^1T^{-2})^a (L^1T^{-1})^b (L^2)^c\)",
    r"\(M^1L^{-1}T^{-2} \propto M^a L^{a+b+2c} T^{-2a-b}\)",
    r"\(a + b + 2c = -1\)",
    r"\(-2a + b = -2\)",
    r"\(a = 1,\ b = 0,\ c = -1\)",
    r"\(Y = F^1 V^0 A^{-1}\)"))

q(13, "Electric Charges and Fields",
  p(r"A charged particle (mass m and charge q) moves along X axis with velocity \(V_0\). When it passes through the origin it enters a region having uniform electric field \(\vec{E} = -E\hat{j}\) which extends upto x = d. Equation of path of electron in the region x &gt; d is :",
    img(13, 8, (530, 550, 690, 705), "axes X and Y with the origin O; a particle moves along X with velocity V0 and enters, at the origin, a region bounded on the right by the vertical line x = d, in which the electric field E points in the negative Y direction")),
  opts(r"\(y = \frac{qEd}{mV_0^2}x\)", r"\(y = \frac{qEd}{mV_0^2}(x - d)\)", r"\(y = \frac{qEd}{mV_0^2}\left(\frac{d}{2} - x\right)\)", r"\(y = \frac{qEd^2}{mV_0^2}x\)"),
  ["C"],
  p(img(13, 8, (240, 820, 600, 1090), "the particle's curved path from the origin to the line x = d, where its velocity has components Vx along X and Vy downward, and then a straight line continuing for x greater than d"),
    r"x &gt; d path is straight line",
    r"\(\frac{-y - \frac{1}{2}at^2}{x - d} = \frac{at}{V_0}\)",
    r"\(\frac{-y - \frac{1}{2}at^2}{at} = \frac{x - d}{V_0}\)",
    r"\(\frac{-y}{at} - \frac{1}{2}\frac{d}{V_0} = \frac{x}{V_0} - \frac{d}{V_0}\)",
    r"\(\frac{-myV_0}{qEd} = \frac{x}{V_0} - \frac{d}{2V_0}\)",
    r"\(y = \frac{-qEd}{mV_0}\left(\frac{x}{V_0} - \frac{d}{2V_0}\right)\)",
    r"\(y = \frac{qEd}{mV_0^2}\left(\frac{d}{2} - x\right)\)"))

at(9)

q(14, "Nuclei",
  p(r"In a reactor, 2 kg of \(_{92}\mathrm{U}^{235}\) fuel is fully used up in 30 days. The energy released per fission is 200 Mev. given that the Avogadro number, N = \(6.023 \times 10^{26}\) per kilo mole and 1 eV = \(1.6 \times 10^{-19}\) J. The power output of the reactor is close to :"),
  opts("54 MW", "60 MW", "125 MW", "35 MW"),
  ["B"],
  p(r"\(P = \frac{E}{t}\)",
    r"\(= \frac{2}{235} \times \frac{6.023 \times 10^{26} \times 200 \times 1.6 \times 10^{-19}}{30 \times 24 \times 60 \times 60} = 60\) W"),
  note="The working leaves out the factor 10^6 of MeV and ends with the unit W instead of MW; kept as printed. The answer (2), 60 MW, is the option that matches.")

q(15, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave, has frequency of \(2.0 \times 10^{10}\) Hz and its energy density is \(1.02 \times 10^{-8}\) J/m<sup>3</sup> in vacuum. The amplitude of the magnetic field of the wave is close to : (\(\frac{1}{4\pi\varepsilon_0} = 9 \times 10^9\ \frac{\text{Nm}^2}{\text{C}^2}\) and speed of light = \(3 \times 10^8\) ms<sup>&minus;1</sup>) :"),
  opts("160 nT", "180 nT", "190 nT", "150 nT"),
  ["A"],
  p(r"Energy Density \(= \frac{1}{2}\frac{B^2}{\mu_0}\)",
    r"\(B = \sqrt{2 \times \mu_0 \times \text{Energy density}}\)",
    r"\(B = \sqrt{2 \times 4\pi \times 10^{-7} \times 1.02 \times 10^{-8}} = 160 \times 10^{-9} = 160\) nT"))

q(16, "Motion in a Straight Line",
  p(r"Train A and train B are running on parallel tracks in the opposite directions with speed of 36 km/hour and 72 km/hour, respectively. A person is walking in train A in the direction opposite to its motion with a speed of 1.8 km/hour. Speed (in ms<sup>&minus;1</sup>) of this person as observed from train B will be close to : (take the distance between the tracks as negligible)"),
  opts(r"30.5 ms<sup>&minus;1</sup>", r"29.5 ms<sup>&minus;1</sup>", r"31.5 ms<sup>&minus;1</sup>", r"28.5 ms<sup>&minus;1</sup>"),
  ["B"],
  p(r"\(V_A = 36\) km/hr \(= 10\) m/s",
    r"\(V_B = -72\) km/hr \(= -20\) m/s",
    r"\(V_{MA} = -1.8\) km/hr \(= -0.5\) m/s",
    r"\(V_{man,\,B} = V_{man,\,A} + V_{A,\,B}\)",
    r"\(= V_{man,\,A} + V_A - V_B\)",
    r"\(= -0.5 + 10 - (-20)\)",
    r"\(= -0.5 + 30\)",
    r"\(= 29.5\) m/s"))

at(10)

q(17, "Magnetism and Matter",
  p("Magnetic materials used for making permanent magnets (P) and magnets in a transformer (T) have different properties of the following, which property best matches for the type of magnet required ?"),
  opts("T : Large retentivity, large coercivity", "P : Large retentivity, large coercivity", "T : Large retentivity, small coercivity", "T : Small retentivity, large coercivity"),
  ["B"],
  p("Based on theory"))

q(18, "System of Particles and Rotational Motion",
  p("Shown in the figure is rigid and uniform one meter long rod AB held in horizontal position by two strings tied to its ends and attached to the ceiling. The rod is of mass 'm' and has another weight of mass 2m hung at a distance of 75 cm from A. The tension in the string at A is :",
    img(18, 10, (450, 545, 750, 760), "a one metre rod AB, marked 0, 25, 50, 75 and 100 cm from A, hung horizontally from the ceiling by two vertical strings at A and B; a block of mass 2m hangs from the 75 cm mark")),
  opts("0.75 mg", "1 mg", "0.5 mg", "2mg"),
  ["B"],
  p(img(18, 10, (210, 840, 510, 1100), "free-body diagram of the rod AB: tensions T_A at A and T_B at B upward, weight mg at the centre 50 cm from B and weight 2mg at 25 cm from B"),
    r"\(\tau_{net}\) about B is zero at equilibrium",
    r"\(T_A\, 100 - mg \times 50 - 2mg \times 25 = 0\)",
    r"\(T_A\, 100 = 100\,mg\)",
    r"\(T_A = 1\,mg\)"))

q(19, "Current Electricity",
  p(r"Consider four conducting materials copper, tungsten, mercury and aluminum with resistivity \(\rho_C\), \(\rho_T\), \(\rho_M\) and \(\rho_A\) respectively. Then :"),
  opts(r"\(\rho_C \gt \rho_A \gt \rho_T\)", r"\(\rho_A \gt \rho_T \gt \rho_C\)", r"\(\rho_A \gt \rho_M \gt \rho_C\)", r"\(\rho_M \gt \rho_A \gt \rho_C\)"),
  ["D"],
  p(r"\(\rho_m = 98 \times 10^{-8}\)",
    r"\(\rho_A = 2.65 \times 10^{-8}\)",
    r"\(\rho_C = 1.724 \times 10^{-8}\)",
    r"\(\rho_T = 5.65 \times 10^{-8}\)"))

at(11)

q(20, "Ray Optics and Optical Instruments",
  p("A spherical mirror is obtained as shown in the figure from a hollow glass sphere. if an object is positioned infront of the mirror, what will be the nature and magnification of the image of the object? (Figure drawn as schematic and not to scale)",
    img(20, 11, (350, 310, 720, 530), "a hollow glass sphere drawn dashed, silvered on its right-hand side, with a scale in cm along the axis marked 4, 8, 12, 16 and 20 leftward from the mirror; an upright object arrow stands at about 10 cm from the mirror")),
  opts("Inverted, real and magnified", "Erect, virtual and unmagnified", "Inverted, real and unmagnified", "Erect, virtual and magnified"),
  ["C"],
  p(img(20, 11, (210, 625, 530, 770), "ray diagram for the mirror with the object O, centre C, focus F and pole P; a real inverted image of height h2 smaller than the object height hi is formed between C and F"),
    r"\(h_2 \lt h_i\)"),
  key="Verified on review (Resonance: option (3); NTA's key as quoted by Resonance: option (1))",
  note="By the scale, the sphere's diameter spans 16 cm, so the concave mirror has R = 8 cm and f = 4 cm, and the object is at about 10 cm, beyond C; 1/v = 1/4 − 1/10 gives v ≈ 6.7 cm and m ≈ −0.67, an inverted, real, diminished image, option (3), as in Resonance's ray diagram.")

q(21, "Electrostatic Potential and Capacitance",
  p(r"A 5\(\mu\)F capacitor is charged fully by a 220 V supply. It is then disconnected from the supply and is connected in series to another uncharged 2.5 \(\mu\)F capacitor. If the energy change during the charge redistribution is \(\frac{X}{100}\) J then value of X to the nearest integer is :"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(C_1 = 5\mu\)F &nbsp;&nbsp; \(V_1 = 220\) Volt",
    r"\(C_2 = 2.5\ \mu\)F &nbsp;&nbsp; \(V_2 = 0\)",
    r"Heat loss; \(\Delta H = U_i - U_f = \frac{1}{2}\frac{C_1C_2}{C_1 + C_2}(v_1 - v_2)^2\)",
    r"\(= \frac{1}{2} \times \frac{5 \times 2.5}{(5 + 2.5)}(220 - 0)^2\ \mu\)J",
    r"\(= \frac{5}{2 \times 3} \times 22 \times 22 \times 100 \times 10^{-6}\) J",
    r"\(= \frac{5 \times 11 \times 22}{3} \times 10^{-4}\) J \(= \frac{55 \times 22}{3} \times 10^{-4}\) J",
    r"\(= \frac{1210}{3} \times 10^{-4}\) J \(\approx 403 \times 10^{-4}\) J \(\approx 4 \times 10^{-2}\) J",
    "According to questions",
    r"\(\frac{x}{100} = 4 \times 10^{-2}\)",
    "So, x = 4"),
  key="Verified on review (Resonance: 4; NTA's answer as quoted by Resonance: 36)",
  note="The energy lost when the charge is shared is ½ × (5 × 2.5/7.5) μF × (220 V)² = 0.0403 J, so X = 4, as Resonance finds; NTA's quoted 36 does not fit. One wrong step in the printed working (1210/3 × 10⁻⁴ J written again as 1210/3 × 10⁻³ J) is corrected, and the closing remark about the official answer 36 is dropped.")

at(12)

q(22, "Work, Energy and Power",
  p(r"A small block starts slipping down from a point B on an inclined plane AB, which is making an angle \(\theta\) with the horizontal. Section BC is smooth and the remaining section CA is rough with a coefficient of friction \(\mu\). It is found that the block comes to rest as it reaches the bottom (point A) of the inclined plane. If BC = 2AC, the coefficient of friction is given by \(\mu = k\tan\theta\). The value of k is ..........",
    img(22, 12, (528, 442, 698, 512), "an inclined plane AB at angle theta to the horizontal at A, with point C marked on it between A and B and the block at B")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Let \(AC = \ell\) &nbsp;&nbsp; \(\therefore\) &nbsp; \(BC = 2\ell\) &nbsp;&nbsp; \(\therefore\) &nbsp; \(AB = 3\ell\)",
    img(22, 12, (255, 560, 570, 740), "the inclined plane with A at the bottom left, B at the top right, the lower section AC rough with coefficient mu and the upper section CB smooth, and the vertical height of B marked 3 l sin theta"),
    "Apply work &minus; Energy theorem",
    r"\(W_f + W_{mg} = \Delta KE\)",
    r"\(mg(3\ell)\sin\theta - \mu mg\cos\theta(\ell) = 0 + 0\)",
    r"\(\mu mg\cos\theta\,\ell = 3mg\ell\sin\theta\)",
    r"\(\mu = 3\tan\theta = k\tan\theta\)",
    r"\(\therefore\) &nbsp; \(k = 3\)"))

q(23, "Thermodynamics",
  p(r"An engine takes in 5 moles of air at 20&deg;C and 1 atm, and compresses it adiabatically to 1/10<sup>th</sup> of the original volume. Assuming air to be a diatomic ideal gas made up of rigid molecules, the change in its internal energy during this process comes out to be XkJ. The value of X to the nearest integer is :"),
  [],
  {"value": 46, "tolerance": 0},
  p(r"\(T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1}\)",
    r"\(T_2 = T_1\left(\frac{V_1}{V_2}\right)^{\gamma-1}\)",
    r"\(= T_1(10)^{\frac{7}{5}-1}\)",
    r"\(T_2 = T_1(10)^{2/5}\)",
    r"\(\Delta U = \frac{5}{2}nR\,;\ \frac{5}{2} \times 5 \times 3\left[10^{2/5} - 1\right](293)\)",
    r"\(\frac{625}{6} \times 1.5 \times 293 = 461440\)",
    r"\(\approx 46\) kJ"),
  note="The working is printed in this loose form (\"ΔV = 5/2 nR\" with R written as 3, then a different number string); kept as printed. The final answer 46 kJ is as printed.")

at(13)

q(24, "Dual Nature of Radiation and Matter",
  p(r"When radiation of wavelength \(\lambda\) is used to illuminate a metallic surface, the stopping potential is V. When the same surface is illuminated with radiation of wavelength \(3\lambda\), the stopping potential is \(\frac{V}{4}\). If the threshold wavelength for the metallic surface is \(n\lambda\) then value of n will be :"),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(\frac{hc}{\lambda} = \phi + eV\) &nbsp;&nbsp; ...(1)",
    r"\(\frac{hc}{3\lambda} = \phi + \frac{eV}{4}\) &nbsp;&nbsp; ....(2)",
    "from (1) &amp; (2)",
    r"\(\frac{hc}{\lambda}\left(1 - \frac{1}{3}\right) = \frac{3}{4}eV\)",
    r"\(\frac{hc}{\lambda}\frac{2}{3} = \frac{3}{4}eV\)",
    r"\(eV = \frac{8}{9}\frac{hc}{\lambda}\)",
    r"\(\frac{hc}{\lambda} = \phi + \frac{8}{9}\frac{hc}{\lambda}\)",
    r"\(\phi = \frac{hc}{9\lambda} = \frac{hc}{\lambda_{th}}\)",
    r"\(\lambda_{th} = 9\lambda\)",
    r"\(\therefore\) n = 9"))

q(25, "Electromagnetic Induction",
  p(r"A circular coil of radius 10 cm is placed in a uniform magnetic field of \(3.0 \times 10^{-5}\) T with its plane perpendicular to the field initially. It is rotated at constant angular speed about an axis along the diameter of coil and perpendicular to magnetic field so that it undergoes half of rotation in 0.2 s. The maximum value of EMF induced (in \(\mu\)V) in the coil will be close to the integer…"),
  [],
  {"value": 15, "tolerance": 0},
  p(r"Flux as a function of time \(\phi = \vec{B}\cdot\vec{A} = AB\cos(\omega t)\)",
    "Emf induced,",
    r"\(e = \frac{-d\phi}{dt} = AB\omega\sin(\omega t)\)",
    r"Max. value of Emf \(= AB\omega\)",
    r"\(= \pi R^2 B\omega\)",
    r"\(= 3.14 \times 0.1 \times 0.1 \times 3 \times 10^{-5} \times \frac{\pi}{0.2} = 15\)"))

paper.save()
