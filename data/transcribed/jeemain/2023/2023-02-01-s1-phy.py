"""1 Feb 2023 Shift 1, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-02-01-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Waves",
  p(r"A steel wire with mass per unit length \(7.0 \times 10^{-3}\ \mathrm{kg\ m^{-1}}\) is under tension of 70 N. The speed of transverse waves in the wire will be"),
  opts("10 m/s", "100 m/s", r"\(200\pi\) m/s", "50 m/s"),
  ["B"],
  p(r"\(V = \sqrt{\frac{T}{\mu}}\)",
    r"\(V = \sqrt{\frac{70}{7 \times 10^{-3}}}\)",
    r"\(V = 100\) m/s"))

q(2, "Units and Measurement",
  p(r"\(\left(P + \frac{a}{V^2}\right)(V - b) = RT\) represents the equation of state of some gases. Where P is the pressure, V is the volume, T is the temperature and a, b, R are the constants. The physical quantity, which has dimensional formula as that of \(\frac{b^2}{a}\), will be"),
  opts("Bulk modulus", "Compressibility", "Modulus of rigidity", "Energy density"),
  ["B"],
  p(r"\(\left(p + \frac{an^2}{V^2}\right),\ a = \frac{PV^2}{n^2}\)",
    r"\(a = \frac{M^1L^{-1} \times L^6}{(\mathrm{mol})^2} = M^1L^5T^{-2}\ \mathrm{mol^{-2}}\)",
    r"\(nb = V\)",
    r"\(b = V/n = L^3/\mathrm{mol}\)",
    r"then \(\frac{b^2}{a} = \frac{L^6}{\mathrm{mol}^2} \cdot \frac{\mathrm{mol}^2}{M^1L^5T^{-2}}\)",
    r"\(= M^{-1}L^1T^2\) is the dimension of compressibility."))

q(3, "Moving Charges and Magnetism",
  p("Find the magnetic field at the point P in figure. The curved portion is a semicircle connected to two long straight wires.",
    img(3, 2, (520, 970, 680, 1135), "a wire carrying current i comes in from the right along a horizontal line, bends through a semicircle of radius r around the point P, and leaves as a straight wire going downward")),
  opts(r"\(\frac{\mu_0 i}{2r}\left(1 + \frac{1}{\pi}\right)\)", r"\(\frac{\mu_0 i}{2r}\left(1 + \frac{2}{\pi}\right)\)",
       r"\(\frac{\mu_0 i}{2r}\left(\frac{1}{2} + \frac{1}{\pi}\right)\)", r"\(\frac{\mu_0 i}{2r}\left(\frac{1}{2} + \frac{1}{2\pi}\right)\)"),
  ["D"],
  p(r"\(B_0 = B_1 + B_2 + B_3\)",
    r"\(= \frac{\mu_0 i}{4\pi R} + \frac{\mu_0 i}{4R} + 0 = \frac{\mu_0 i}{4R}\left(\frac{\pi + 1}{\pi}\right) = \frac{\mu_0 i}{2R}\left(\frac{1}{2} + \frac{1}{2\pi}\right)\)"))

at(3)

q(4, "Nuclei",
  p("The mass of proton, neutron and helium nucleus are respectively 1.0073 u, 1.0087 u and 4.0015 u. The binding energy of helium nucleus is :"),
  opts("14.2 MeV", "7.1 MeV", "56.8 MeV", "28.4 MeV"),
  ["D"],
  p(r"\(\Delta m\) = mass defect \(= (2\,m_p + 2\,m_n) - m_{He}\)",
    r"\(\Delta m = (2 \times 1.0073) + 2(1.0087) - 4.0015 = 4.032 - 4.0015\)",
    r"\(\Delta m = 0.0305\) amu",
    r"\(E = (\Delta m \times 931.5)\) MeV",
    r"\(E = 0.0305 \times 931.5\) MeV",
    r"\(E = 28.41\) MeV"))

q(5, "Alternating Current",
  p("Match List I with List II:",
    "<table><tr><th>List I</th><th>List II</th></tr>"
    "<tr><td>A. AC generator</td><td>I. Presence of both L and C</td></tr>"
    "<tr><td>B. Transformer</td><td>II. Electromagnetic Induction</td></tr>"
    "<tr><td>C. Resonance phenomenon to occur</td><td>III. Quality factor</td></tr>"
    "<tr><td>D. Sharpness of resonance</td><td>IV. Mutual induction</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A-IV, B- III, C-I, D-II", "A-II, B- IV, C-I, D-III", "A-II, B- I, C-III, D-IV", "A-IV, B- II, C-I, D-III"),
  ["B"],
  p("An AC generator works on electromagnetic induction (A-II), a transformer on mutual induction (B-IV), resonance needs both L and C (C-I) and the sharpness of resonance is measured by the quality factor (D-III).",
    "So A-II, B-IV, C-I, D-III."),
  key='Verified on review (printed key: option 4)',
  note='The printed key (4) pairs the AC generator with mutual induction, which is wrong; generator - electromagnetic induction, transformer - mutual induction, so the match is option 2. No solution is printed; a short one was added.')

q(6, "Current Electricity",
  p("The equivalent resistance between A and B of the network shown in figure:",
    img(6, 3, (440, 688, 820, 832), "network between A and B: a resistor R in parallel with the series pair 2R and 3R across the outer nodes, a 9R resistor joining the middle node of 2R/3R to the bottom branch, and a 6R resistor in the lower branch")),
  opts(r"\(11\frac{2}{3}R\)", "14 R", r"\(\frac{8}{3}R\)", "21 R"),
  ["C"],
  p("Given circuit is balanced wheat stone bridge.",
    img(6, 3, (165, 928, 965, 1285), "the bridge with R and 3R on top, 2R and 6R below and 9R across the middle; since it is balanced the 9R is removed, giving R + 3R = 4R in parallel with 2R + 6R = 8R, which reduces to a single 8R/3 between A and B"),
    r"\(R_{eq} = \frac{R_1R_2}{R_1 + R_2} = \frac{8R \times 4R}{12R} = \frac{8R}{3}\)"))

at(4)

q(7, "Kinetic Theory",
  p("The average kinetic energy of a molecule of the gas is"),
  opts("proportional to absolute temperature", "proportional to volume",
       "dependent on the nature of the gas", "proportional to pressure"),
  ["A"],
  p(r"\(\langle \Delta KE \rangle = \frac{f}{2}KT\)",
    r"\(\Delta KE \propto T\)"))

q(8, "Motion in a Straight Line",
  p(r"An object moves with speed \(v_1, v_2\), and \(v_3\) along a line segment AB, BC and CD respectively as shown in figure. Where AB=BC and AD= 3AB, then average speed of the object will be:",
    img(8, 4, (420, 420, 770, 485), "a horizontal line with points A, B, C, D in order from left to right")),
  opts(r"\(\frac{(v_1 + v_2 + v_3)}{3}\)", r"\(\frac{v_1v_2v_3}{(v_1v_2 + v_2v_3 + v_3v_1)}\)",
       r"\(\frac{(v_1v_2v_3)}{3v_1v_2v_3}\)", r"\(\frac{v_1v_2v_3}{3(v_1v_2 + v_2v_3 + v_3v_1)}\)"),
  ["B"],
  p(img(8, 4, (170, 650, 500, 730), "the segments AB, BC and CD traversed with speeds v1, v2 and v3 respectively"),
    r"Let say \(AB = d\) meter",
    r"then \(BC = d\) meter",
    r"\(AD = AB + BC + CD = 3AB\)",
    r"\(\therefore AB = BC \Rightarrow 2AB + CD = 3AB\)",
    r"\(\Rightarrow CD = AB\)",
    r"Hence \(CD = d\) meter",
    r"Average velocity \(= \frac{3d}{\frac{d}{v_1} + \frac{d}{v_2} + \frac{d}{v_3}} = \frac{d\left(3\right)}{d\left(\frac{1}{v_1} + \frac{1}{v_2} + \frac{1}{v_3}\right)}\)",
    r"Average velocity \(= \frac{3}{\frac{v_2v_3 + v_1v_3 + v_1v_2}{v_1v_2v_3}} = \frac{3v_1v_2v_3}{v_1v_2 + v_2v_3 + v_1v_3}\)"),
  note="The printed option (3) has v1v2v3 in both numerator and denominator, a source typo; it is not the keyed option, which is option (2).")

q(9, "Electromagnetic Waves",
  p("Match List I with List II:",
    "<table><tr><th>List I</th><th>List II</th></tr>"
    "<tr><td>A. Microwaves</td><td>I. Radio active decay of the nucleus</td></tr>"
    "<tr><td>B. Gamma rays</td><td>II. Rapid acceleration and deceleration of electron in aerials</td></tr>"
    "<tr><td>C. Radio waves</td><td>III. Inner shell electrons</td></tr>"
    "<tr><td>D. X-rays</td><td>IV. Klystron valve</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A-I, B- II, C-III, D-IV", "A-I, B- III, C-IV, D-II", "A-IV, B- I, C-II, D-III", "A-IV, B- III, C-II, D-I"),
  ["C"],
  p("Microwaves are produced by a klystron valve (A-IV), gamma rays by radioactive decay of nuclei (B-I), radio waves by rapid acceleration and deceleration of electrons in aerials (C-II) and X-rays by transitions of inner shell electrons (D-III).",
    "So A-IV, B-I, C-II, D-III."),
  key='Verified on review (printed key: option 2)',
  note="The printed key (2) is wrong: microwaves - klystron, gamma rays - radioactive decay, radio waves - electrons in aerials, X-rays - inner shell electrons, which is option 3. The printed working '(A)->(P), (B)->(S), ...' does not use these lists and was replaced.")

at(5)

q(10, "Wave Optics",
  p(r"'n' polarizing sheets are arranged such that each makes an angle \(45^\circ\) with the preceeding sheet. An unpolarized light of intensity I is incident into this arrangement. The output intensity is found to be \(\frac{I}{64}\). The value of n will be:"),
  opts("6", "5", "3", "4"),
  ["A"],
  p(img(10, 5, (170, 310, 470, 495), "light of intensity I passing through a polarizing sheet whose axis makes angle theta with the light's direction, emerging as I prime"),
    r"\(I' = I\cos^2\theta\)",
    r"\(\theta = 45^\circ\)",
    r"\(\Rightarrow \cos^2 45^\circ = \frac{1}{2}\)",
    r"\(I' = \frac{I}{2}\)",
    r"output intensity \(= \frac{I}{2^n}\)  (\(n \to\) number of polarizing sheets)",
    r"\(\frac{I}{64} = \frac{I}{2^n}\)",
    r"\(\Rightarrow n = 6\)"))

q(11, "Mechanical Properties of Fluids",
  p(r"A mercury drop of radius \(10^{-3}\) m is broken into 125 equal size droplets. Surface tension of mercury is \(0.45\ \mathrm{N\ m^{-1}}\). The gain in surface energy is:"),
  opts(r"\(5 \times 10^{-5}\) J", r"\(17.5 \times 10^{-5}\) J", r"\(2.26 \times 10^{-5}\) J", r"\(28 \times 10^{-5}\) J"),
  ["C"],
  p(r"\(V_i = V_f\)",
    r"\(\frac{4}{3}\pi R^3 = 125 \times \frac{4}{3}\pi r^3\)",
    r"\(R = 5r\)",
    r"\(r = \frac{10^{-3}}{5}\) m",
    r"\(\Delta U = S\Delta A\)",
    r"\(= 0.45\,[125 \times 4\pi r^2 - 4\pi R^2] = 0.45\,[125 \times 4\pi r^2 - 4\pi(5r)^2] = 0.45 \times 25 \times (4\pi r^2)[5 - 1] = 2.26 \times 10^{-5}\) J"))

q(12, "Dual Nature of Radiation and Matter",
  p(r"A proton moving with one tenth of velocity of light has a certain de Broglie wavelength of \(\lambda\). An alpha particle having certain kinetic energy has the same De-Brogle wavelength \(\lambda\). The ratio of kinetic energy of proton and that of alpha particle is:"),
  opts("2 : 1", "4 : 1", "1 : 4", "1 : 2"),
  ["B"],
  p(r"\(\lambda = \frac{h}{P} = \frac{h}{mv}\)",
    r"\(\lambda_\alpha = \lambda_P\)",
    r"\(\frac{h}{m_\alpha v_\alpha} = \frac{h}{m_Pv_P}\)  \([m_\alpha = 4m_P]\)",
    r"\(4m_Pv_\alpha = m_P\frac{C}{10}\)",
    r"\(v_\alpha = \frac{C}{40}\) ;  \(\frac{(KE)_P}{(KE)_\alpha} = \frac{\frac{1}{2}m_P\left(\frac{C}{10}\right)^2}{\frac{1}{2}4m_P\left(\frac{C}{40}\right)^2} = \frac{1600}{4 \times 100} = \frac{4}{1} = 4 : 1\)"))

at(6)

q(13, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Match List I with List II:",
    "<table><tr><th>List I</th><th>List II</th></tr>"
    "<tr><td>A. Intrinsic semiconductor</td><td>I. Fermi-level near the valence band</td></tr>"
    "<tr><td>B. n-type semiconductor</td><td>II. Fermi-level in the middle of valence and conduction band</td></tr>"
    "<tr><td>C. p-type semiconductor</td><td>III. Fermi-level near the conduction band</td></tr>"
    "<tr><td>D. Metals</td><td>IV. Fermi-level inside the conduction band</td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A-I, B- II, C-III, D-IV", "A-III, B-I, C-II, D-IV", "A-II, B- I, C-III, D-IV", "A-II, B- III, C-I, D-IV"),
  ["D"],
  None)

q(14, "Thermodynamics",
  p(r"A sample of gas at temperature T is adiabatically expanded to double its volume. The work done by the gas in the process is (given \(\gamma = \frac{3}{2}\)):"),
  opts(r"\(W = TR\left[\sqrt{2} - 2\right]\)", r"\(W = \frac{R}{T}\left[2 - \sqrt{2}\right]\)",
       r"\(W = RT\left[2 - \sqrt{2}\right]\)", r"\(W = \frac{T}{R}\left[\sqrt{2} - 2\right]\)"),
  ["C"],
  p(r"\(W = \frac{P_1V_1 - P_2V_2}{\gamma - 1} = \frac{nR(T_1 - T_2)}{\gamma - 1}\)",
    r"for an adiabatic process \(T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1}\)",
    r"\(T \times V^{\frac{3}{2}-1} = T_2 \times (2V)^{\frac{3}{2}-1}\)",
    r"\(\frac{T}{\sqrt{2}} = T_2\)",
    r"\(W = \frac{nR\left(T - \frac{T}{\sqrt{2}}\right)}{\frac{3}{2} - 1}\) ;  \(W = \frac{nRT(\sqrt{2} - 1)}{\sqrt{2} \times \frac{1}{2}}\)",
    r"\(W = nRT\,(2 - \sqrt{2})\)",
    "we consider n = 1 as all options follow the same.",
    r"\(W = RT\,(2 - \sqrt{2})\)"))

at(7)

q(15, "Electromagnetic Waves",
  p("Which of the following frequencies does not belong to FM broadcast."),
  opts("64 MHz", "106 MHz", "99 MHz", "89 MHz"),
  ["A"],
  p("Range of FM frequency = (88 – 108) MHz then 64 MHz is not the FM frequency."))

q(16, "Gravitation",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Acceleration due to gravity is different at different places on the surface of earth",
    "<strong>Statement II :</strong> Acceleration due to gravity increases as we go down below the earth's surface.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below"),
  opts("Both Statement I and Statement II are false", "Statement I is false but Statement II is true",
       "Statement I is true but Statement II is false", "Both Statement I and Statement II are true"),
  ["C"],
  p(r"gravity on surface of earth \(g' = (g - R\omega^2\cos^2\theta)\), so as latitude changes, value of gravity also changes at each point on surface of earth.",
    r"As we go deep \(g^1 = g\left(1 - \frac{d}{R}\right) \Rightarrow\) gravity decreases so, statement 1 is correct and statement 2 is wrong"))

q(17, "Electric Charges and Fields",
  p(r"Let \(\sigma\) be the uniform surface charge density of two infinite thin plane sheets shown in figure. Then the electric fields in three different region \(E_I\), \(E_{II}\) and \(E_{III}\) are:",
    img(17, 7, (510, 674, 745, 830), "two parallel infinite sheets a distance d apart, each with surface charge density +sigma; the region to the left of the first sheet is I, the region between them is II and the region to the right of the second is III")),
  opts(r"\(\vec{E}_I = 0, \vec{E}_{II} = \frac{\sigma}{\epsilon_0}\hat{n}, \vec{E}_{III} = 0\)",
       r"\(\vec{E}_I = \frac{2\sigma}{\epsilon_0}\hat{n}, \vec{E}_{II} = 0, \vec{E}_{III}\ \frac{2\sigma}{\epsilon_0}\hat{n}\)",
       r"\(\vec{E}_I = -\frac{\sigma}{\epsilon_0}\hat{n}, \vec{E}_{II} = 0, \vec{E}_{III}\ \frac{\sigma}{\epsilon_0}\hat{n}\)",
       r"\(\vec{E}_I = -\frac{\sigma}{2\epsilon_0}\hat{n}, \vec{E}_{II} = 0, \vec{E}_{III}\ \frac{\sigma}{2\epsilon_0}\hat{n}\)"),
  ["C"],
  p(img(17, 7, (180, 1020, 560, 1195), "the two +sigma sheets with regions I, II and III marked, and the resulting fields E_I = -sigma/epsilon_0, E_II = 0 and E_III = sigma/epsilon_0")))

q(18, "Gravitation",
  p(r"If earth has a mass nine times and radius twice to that of a planet P. Then \(\frac{v_e}{3}\sqrt{x}\ \mathrm{ms^{-1}}\) will be the minimum velocity required by a rocket to pull out of gravitational force of P, where \(v_e\) is escape velocity on earth. The value of x is"),
  opts("1", "18", "3", "2"),
  ["D"],
  p(r"We know that escape velocity \(v = \sqrt{\frac{2GM}{R}}\)",
    r"given \(M_P = \frac{m_e}{9}\), \(R_P = \frac{R_e}{2}\ \Rightarrow\ V_P = \sqrt{\frac{2GM_P}{R_P}} = \sqrt{\frac{2 \times G \times M_e/9}{R_e/2}}\)",
    r"\(V_P = \sqrt{\frac{2 \times 2GM_e}{9R_e}}\) .......(1)",
    r"also \(v_0 = \sqrt{\frac{2GM_e}{R_e}}\) .....(2)",
    "from question (1) and (2)",
    r"\(V_P = \frac{v_0}{3}\ \sqrt{2}\)",
    "so, x = 2"))

at(8)

q(19, "Motion in a Plane",
  p(r"A child stands on the edge of the cliff 10 m above the ground and throws a stone horizontally with an initial speed of \(5\ \mathrm{ms^{-1}}\). Neglecting the air resistance, the speed with which the stone hits the ground will be ________ \(\mathrm{ms^{-1}}\)."),
  opts("15", "20", "30", "25"),
  ["A"],
  p(img(19, 8, (175, 640, 520, 810), "a stone thrown horizontally at 5 m/s from the top of a 10 m cliff follows a dashed curve to the ground, where it has horizontal speed 5 m/s and vertical speed vy"),
    r"\(V_y = \sqrt{2gh} = \sqrt{2 \times 10 \times 10} = 10\sqrt{2}\) m/s  \(\Rightarrow\)  \(v = \sqrt{V_x^2 + V_y^2} = \sqrt{200 + 25} = 15\) m/s"))

q(20, "Laws of Motion",
  p(r"A block of mass 5 kg is placed at rest on a table of rough surface. Now, if a force of 30N is applied in the direction parallel to surface of the table, the block slides through a distance of 50 m in an interval of time 10s. Coefficient of kinetic friction is (given, \(g = 10\ \mathrm{ms^{-2}}\))"),
  opts("0.50", "0.60", "0.75", "0.25"),
  ["A"],
  p(img(20, 8, (170, 1035, 950, 1190), "free-body diagrams of the 5 kg block on the rough table: normal force N = 50 N up, weight 5g = 50 N down, friction 50 mu opposing, and the 30 N applied force along the table with the final position of the block dashed"),
    r"\(5(g) = 50\) N \(\Rightarrow\) Friction \(= 50\mu\)",
    r"\(F_{net} = (30 - 50\mu)\) N",
    r"\(a_{net} = \frac{30 - 50\mu}{5} = (6 - 10\mu)\ \mathrm{m/s^2}\)",
    "Travelled displacement = 50 m",
    "time taken = 10 sec",
    r"\(\Rightarrow S = ut + \frac{1}{2}at^2\)",
    r"\(50 = 0(t) + \frac{1}{2}(6 - 10\mu)(10)^2\)",
    r"\(50 = 1/2\ (6 - 10\mu)\ 100\)",
    r"\(\Rightarrow \frac{50 \times 2}{100} = (6 - 10\mu) \Rightarrow 6 - 10\mu = 1\)",
    r"\(10\mu = 6 - 1 = 5\)",
    r"\(\mu = 5/10 = 0.5\)",
    r"\(\mu = 0.5\)"))

at(9)

q(21, "Atoms",
  p(r"A light of energy 12.75 eV is incident on a hydrogen atom in its ground state. The atom absorbs the radiation and reaches to one of its excited states. The angular momentum of the atom in the excited state is \(\frac{x}{\pi} \times 10^{-17}\) eVs. The value of x is ____________ (use \(h = 4.14 \times 10^{-15}\) eVs, \(c = 3 \times 10^8\ \mathrm{ms^{-1}}\))"),
  [],
  {"value": 828, "tolerance": 0},
  p(r"\(12.75 = -13.6\left(\frac{1}{X^2} - \frac{1}{1^2}\right)\)",
    r"\(12.75 = -\frac{13.6}{X^2} + 13.6\)",
    r"\(X^2 = \frac{+13.6}{+0.85} = 16\)",
    r"\(X = 4\)",
    r"\(mvr = \frac{Xh}{2\pi} \Rightarrow L = 4 \times \frac{h}{2\pi} \Rightarrow L = \frac{2h}{\pi} = \frac{828 \times 10^{-17}}{\pi}\) eVs",
    "Therefore x = 828"))

q(22, "Electric Charges and Fields",
  p(r"Two equal positive point charges are separated by a distance 2a. The distance of a point from the centre of the line joining two charges on the equatorial line (perpendicular bisector) at which force experienced by a test charge \(q_0\) becomes maximum is \(\frac{a}{\sqrt{x}}\). The value of x is ______________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Let us assume at y F will be maximum",
    img(22, 9, (180, 935, 480, 1135), "two charges +q a distance a on either side of the perpendicular bisector; the test charge q0 is at height y on the bisector, at distance sqrt(a squared plus y squared) from each charge, each exerting a force F at angle theta to the vertical"),
    r"\(F_{net} = 2F\cos\theta\ \Rightarrow\ F_{net} = \frac{2kqq_0y}{(a^2 + y^2)^{3/2}}\)",
    r"For \(F_{max}\)  \(\frac{dF_{net}}{dy} = 0\)",
    r"then \(y = \frac{a}{\sqrt{2}}\ \Rightarrow\ \frac{a}{\sqrt{2}} = \frac{a}{\sqrt{x}}\)",
    "Then the value of x is 2"))

at(10)

q(23, "Current Electricity",
  p(r"In an experiment to find emf of a cell using potentiometer, the length of null point for a cell of emf 1.5 V is found to be 60 cm. If this cell is replaced by another cell of emf E, the length of null point increases by 40 cm. The value of E is \(\frac{x}{10}\) V. The value of x is________."),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(E \propto l\)",
    r"\(\frac{E_2}{E_1} = \frac{l_2}{l_1}\)"),
  note="The printed working stops after E2/E1 = l2/l1; with l1 = 60 cm, l2 = 100 cm, E = 1.5 × 100/60 = 2.5 V, so x = 25 as keyed.")

q(24, "Mechanical Properties of Solids",
  p(r"A certain pressure 'P' is applied to 1 litre of water and 2 litre of a liquid separately. Water gets compressed to 0.01% whereas the liquid gets compressed to 0.03%. The ratio of Bulk modulus of water to that of the liquid is \(\frac{3}{x}\). The value of x is __________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\beta = \frac{-P}{\frac{\Delta v}{v}}\)",
    r"\(\Rightarrow\ P = \beta\frac{\Delta v}{v}\ \Rightarrow\ \frac{\beta_1}{\beta_2} = \frac{\beta_{water}}{\beta_{liquid}} = \frac{3}{1}\ \therefore\ x = 1\)"))

q(25, "Oscillations",
  p(r"The amplitude of a particle executing SHM is 3cm. The displacement at which its kinetic energy will be 25% more than the potential energy is_________cm."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(TE = \frac{1}{2}KA^2 = \frac{1}{2}K\left(\frac{3}{100}\right)^2\)",
    r"\(TE = KE + PE\)",
    r"Given \(KE = \frac{125}{100}PE = \frac{5}{4}PE\)",
    r"\(\therefore\ \frac{1}{2}K\left(\frac{3}{100}\right)^2 = \frac{9}{4}PE\)  \(\left[PE = \frac{1}{2}Kx^2\right]\)",
    r"\(\Rightarrow\ \frac{1}{2}K\left(\frac{3}{100}\right)^2 = \frac{9}{4} \times \frac{1}{2}Kx^2\ \Rightarrow\ x = \frac{1}{50}\) m = 2 cm."))

q(26, "Moving Charges and Magnetism",
  p(r"A charge particle of 2 \(\mu\)C accelerated by a potential difference of 100V enters a region of uniform magnetic field of magnitude 4 mT at right angle to the direction of field. The charge particle completes semicircle of radius 3 cm inside magnetic field. The mass of the charge particle is ____________\(\times 10^{-18}\) kg."),
  [],
  {"value": 144, "tolerance": 0},
  p(r"\(w = \Delta K.E.\)",
    r"\(qV = \frac{1}{2}mV^2\)",
    r"\(2 \times 10^{-6} \times 100 = \frac{1}{2} \times m \times V^2\)",
    r"\(\therefore\ V = \sqrt{\frac{4 \times 10^{-4}}{m}}\)",
    "Radius of moving charge in transverse magnetic field",
    r"\(R = \frac{mV}{qB}\)",
    r"\(3 \times 10^{-2} = m \times \frac{\sqrt{\frac{4 \times 10^{-4}}{m}}}{2 \times 10^{-6} \times 4 \times 10^{-3}}\)",
    r"\(\sqrt{m} = \frac{24 \times 10^{-11}}{2 \times 10^{-2}} = 12 \times 10^{-9}\)",
    r"\(m = 144 \times 10^{-18}\) kg"))

at(11)

q(27, "System of Particles and Rotational Motion",
  p(r"A solid cylinder is released from rest from the top of an inclined plane of inclination \(30^\circ\) and length 60 cm. If the cylinder rolls without slipping, its speed upon reaching the bottom of the inclined plane is _______ \(\mathrm{ms^{-1}}\).",
    img(27, 11, (462, 530, 765, 755), "a cylinder at the top of an inclined plane of length 60 cm, inclined at 30 degrees to the horizontal")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(a = \frac{g\sin\theta}{1 + \frac{k^2}{r^2}} = \frac{g\sin\theta}{1 + \frac{1}{2}} = \frac{2}{3}g\sin\theta = \frac{2}{3} \times 10 \times \sin 30^\circ = \frac{10}{3}\) m/s\(^2\)",
    r"\(v^2 = u^2 + 2as\)",
    r"\(v^2 = 0 + 2 \times \frac{10}{3} \times 0.60\)",
    r"then \(v^2 = 4\)",
    r"\(v = 2\) m/s"))

q(28, "Ray Optics and Optical Instruments",
  p(r"A thin cylindrical rod of length 10 cm is placed horizontally on the principle axis of a concave mirror of focal length 20 cm. The rod is placed in a such a way that midpoint of the rod is at 40cm from the pole of mirror. The length of the image formed by the mirror will be x/3 cm. The value of x is ________."),
  [],
  {"value": 32, "tolerance": 0},
  p(img(28, 11, (170, 1175, 540, 1385), "a 10 cm rod AB lying along the principal axis of a concave mirror of focal length 20 cm, its midpoint 40 cm from the pole"),
    r"\(\frac{1}{v_B} + \frac{1}{u_B} = \frac{1}{f}\)",
    r"\(\frac{1}{v} + \frac{1}{-35} = \frac{1}{-20}\)",
    r"\(\frac{1}{v} = \frac{1}{-20} + \frac{1}{35} = \frac{35 - 20}{35 \times -20} = \frac{15}{-35 \times 20} = \frac{-140}{3} = v\)",
    r"\(\frac{1}{v_A} + \frac{1}{u_A} = \frac{1}{f}\) ;  \(\frac{1}{v_A} - \frac{1}{45} = \frac{1}{-20}\)",
    r"\(\frac{1}{v_A} = \frac{1}{-20} + \frac{1}{45} = \frac{45 - 20}{45 \times -20} = \frac{25}{45 \times -20} = -36\)",
    r"\(l = v_A - v_B = -36 + \frac{140}{3} = \frac{-108 + 140}{3}\)",
    r"\(|l| = \frac{32}{3} \Rightarrow x = 32\)"),
  note="The printed working has slips in the intermediate image distances (it writes the reciprocals as v), but the final length 32/3 cm and x = 32 agree with the key.")

at(12)

q(29, "Alternating Current",
  p(r"A series LCR circuit is connected to an ac source of 220V, 50Hz. The circuit contain a resistance \(R = 100\ \Omega\) and an inductor of inductive reactance \(X_L = 79.6\ \Omega\). The capacitance of the capacitor needed to maximize the average rate at which energy is supplied will be ___________\(\mu\)F."),
  [],
  {"value": 40, "tolerance": 0},
  p("For max power",
    r"\(X_L = X_c = 79.6\ \Omega\)",
    r"\(X_c = \frac{1}{\omega_c}\)",
    r"\(C = \frac{1}{2\pi \times 50 \times 79.6} = 39.98\ \mu\mathrm{F} \approx 40\ \mu\mathrm{F}\)"))

q(30, "Work, Energy and Power",
  p(r"A small particle moves to position \(5\hat{i} - 2\hat{j} + \hat{k}\) from its initial position \(2\hat{i} + 3\hat{j} - 4\hat{k}\) under the action of force \(5\hat{i} + 2\hat{j} + 7\hat{k}\) N. The value of work done will be _________J."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"Work done = Force \(\cdot\) Displacement",
    r"\(W = \vec{F} \cdot \vec{r}\)",
    r"Here \(\vec{r} = \vec{r}_2 - \vec{r}_1\)",
    r"\(\vec{r}_2 = 5\hat{i} - 2\hat{j} + \hat{k}\)",
    r"\(\vec{r}_1 = 2\hat{i} + 3\hat{j} - 4\hat{k}\)",
    r"\(\vec{r} = (5 - 2)\hat{i} + (-2 - 3)\hat{j} + (1 - (-4))\hat{k}\)",
    r"\(\vec{r} = 3\hat{i} - 5\hat{j} + 5\hat{k}\)",
    r"Workdone \(= \vec{F} \cdot \vec{r} = (5\hat{i} + 2\hat{j} + 7\hat{k}) \cdot (3\hat{i} - 5\hat{j} + 5\hat{k})\)",
    r"\(= (15 - 10 + 35)\) J",
    "Workdone = 40 Joule"))

paper.save()
