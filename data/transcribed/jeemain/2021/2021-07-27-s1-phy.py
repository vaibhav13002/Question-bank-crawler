"""27 Jul 2021 Shift 1, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-27-s1-phy")
q, img, at = paper.q, paper.img, paper.at

NUM = "The PDF numbers the numerical-value section 1 to 10 again, repeating the numbers of the single-choice section; it is numbered 21 to 30 here."

at(2)

q(1, "System of Particles and Rotational Motion",
  p(r"The figure shows two solid discs with radius R and r respectively. If mass per unit area is same for both, what is the ratio of MI of bigger disc around axis AB (which is \(\perp\) to the plane) of the disc and passing through its centre) to MI of smaller disc around one of its diameters lying on its plane ? Given 'M' is the mass of the larger disc. (MI stands for moment of inertia)",
    img(1, 2, (455, 405, 740, 670), "a large disc of radius R with a smaller concentric disc of radius r inside it; the vertical axis AB passes through the centre perpendicular to the plane, and the horizontal line CD lies along a diameter; M marks the larger disc")),
  opts(r"\(2R^4 : r^4\)", r"\(2R^2 : r^2\)", r"\(R^2 : r^2\)", r"\(2r^4 : R^4\)"),
  ["A"],
  p(r"Let mass density be \(\sigma\)",
    r"\(M_1 = \pi R^2\sigma,\ M_2 = \pi r^2\sigma\)",
    r"\(I_1 = \frac{1}{2}M_1R^2 = \frac{\pi\sigma R^4}{2}\)",
    r"\(I_2 = \frac{1}{4}M_2r^2 = \frac{\pi\sigma r^4}{4}\ ;\ \frac{I_1}{I_2} = \frac{2R^4}{r^4}\)"))

q(2, "Current Electricity",
  p(r"In the given figure, a battery of emf E is connected across a conductor PQ of length '\(\ell\)' and different area of cross–sections having radii \(r_1\) and \(r_2\) (\(r_2 \lt r_1\))".replace(r"–", "-"),
    "Choose the correct option as one moves from P to Q :",
    img(2, 2, (470, 1025, 725, 1195), "a circuit with a battery of emf E, a key K and a conductor PQ that tapers from radius r1 at P to a smaller radius r2 at Q, with an arrow showing the direction along PQ")),
  opts("Drift velocity of electron increases", "Electric field decreases", "All of these", "Electron current decreases"),
  ["A"],
  p(r"\(i = nAev_d\)",
    r"\(\therefore v_d\) increases as area A decreases"))

at(3)

q(3, "Electric Charges and Fields",
  p(r"Two identical tennis balls each having mass 'm' and charge 'q' are suspended from a fixed point by threads of length '\(\ell\)'. What is the equilibrium separation when each thread makes a small angle '\(\theta\)' with the vertical ?"),
  opts(r"\(x = \left(\frac{q^2\ell^2}{2\pi\varepsilon_0 m^2 g}\right)^{1/3}\)",
       r"\(x = \left(\frac{q^2\ell}{2\pi\varepsilon_0 mg}\right)^{1/3}\)",
       r"\(x = \left(\frac{q^2\ell^2}{2\pi\varepsilon_0 m^2 g^2}\right)^{1/3}\)",
       r"\(x = \left(\frac{q^2\ell}{2\pi\varepsilon_0 mg}\right)^{1/3}\)"),
  ["B", "D"],
  p(img(3, 3, (160, 400, 470, 670), "two balls of mass m and charge q hang from a fixed point on threads of length l, each at angle theta to the vertical dashed line, a distance d apart; on the left ball the horizontal electric force F points outward and the weight mg points down"),
    r"Force due to charge \(= \frac{kq^2}{d^2}\)",
    r"\(\tan\theta = \frac{\frac{kq^2}{d^2}}{mg} \approx \sin\theta\)",
    r"\(\frac{kq^2}{mgd^2} = \frac{d}{2\ell}\)",
    r"\(d^3 = \frac{2kq^2\ell}{mg}\)",
    r"\(\Rightarrow d = \left(\frac{2kq^2\ell}{mg}\right)^{1/3}\)",
    r"\(= \left(\frac{2q^2\ell}{4\pi\varepsilon_0 mg}\right)^{1/3} = \left(\frac{q^2\ell}{2\pi\varepsilon_0 mg}\right)^{1/3}\)"),
  key="Verified on review (printed key: option 2; option 4 is printed identical)",
  note="Options (2) and (4) are printed as the same expression. Balancing kq^2/x^2 = mg tan(theta) with tan(theta) = x/(2l) gives x = (q^2 l/(2 pi epsilon_0 m g))^(1/3), which is that expression, so both options are accepted.")

q(4, "Motion in a Straight Line",
  p(r"A ball is thrown up with a certain velocity so that it reaches a height 'h'. Find the ratio of the two different times of the ball reaching \(\frac{h}{3}\) in both the directions."),
  opts(r"\(\frac{\sqrt{2} - 1}{\sqrt{2} + 1}\)", r"\(\frac{1}{3}\)", r"\(\frac{\sqrt{3} - \sqrt{2}}{\sqrt{3} + \sqrt{2}}\)", r"\(\frac{\sqrt{3} - 1}{\sqrt{3} + 1}\)"),
  ["C"],
  p(img(4, 4, (165, 175, 450, 445), "a ball path drawn as a vertical loop up to height h, with a dashed horizontal line at height h/3 and arrows marking h/3 and h from the ground"),
    r"\(V = \sqrt{2gh}\)",
    r"\(\frac{h}{3} = \sqrt{2gh}\,t - \frac{1}{2}gt^2\)",
    r"\(gt^2 - 2\sqrt{2gh}\,t + \frac{2h}{3} = 0\)",
    r"\(t = \frac{2\sqrt{2gh} \pm \sqrt{8gh - 4g \times \frac{2h}{3}}}{2g} = \frac{2\sqrt{2gh} \pm \sqrt{\frac{16gh}{3}}}{2g}\)",
    r"\(= \frac{2\sqrt{2gh} \pm 4\sqrt{\frac{gh}{3}}}{2g}\)",
    r"\(\frac{t_1}{t_2} = \frac{2\sqrt{2gh} - 4\sqrt{\frac{gh}{3}}}{2\sqrt{2gh} + 4\sqrt{\frac{gh}{3}}}\)",
    r"\(= \frac{2\sqrt{2} - \frac{4}{\sqrt{3}}}{2\sqrt{2} + \frac{4}{\sqrt{3}}} = \frac{\sqrt{3} - \sqrt{2}}{\sqrt{3} + \sqrt{2}}\)"))

q(5, "Electromagnetic Waves",
  p(r"The relative permittivity of distilled water is 81. The velocity of light in it will be : (Given \(\mu_r = 1\))"),
  opts(r"\(3.33 \times 10^7\) m/s", r"\(2.33 \times 10^7\) m/s", r"\(5.33 \times 10^7\) m/s", r"\(4.33 \times 10^7\) m/s"),
  ["A"],
  p(r"\(v = \frac{c}{\sqrt{\mu_r\varepsilon_r}} = 3.33 \times 10^7\) m/s"))

at(5)

q(6, "Experimental Skills",
  p(r"<b>Assertion A :</b> If in five complete rotations of the circular scale, the distance travelled on main scale of the screw gauge is 5 mm and there are 50 total divisions on circular scale, then least count is 0.001 cm.",
    r"<b>Reason R :</b> Least Count = \(\frac{\text{Pitch}}{\text{Total division on circular scale}}\)",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both A and R are correct and R is the correct explanation of A.", "A is not correct but R is correct", "A is correct but R is not correct", "Both A and R are correct and R is not the correct explanation of A."),
  ["B"],
  p(r"LC = 1 mm/50 = 0.02 mm",
    "Statement –1 is wrong. Statement–2 is right".replace("–", "-")))

q(7, "Thermal Properties of Matter",
  p(r"A body takes 4 min. to cool from \(61^\circ\)C to \(59^\circ\)C. If the temperature of the surroundings is \(30^\circ\)C, the time taken by the body to cool from \(51^\circ\)C to \(49^\circ\)C is :"),
  opts("3 min.", "8 min.", "6 min.", "4 min."),
  ["C"],
  p(r"\(\frac{61 - 59}{4} = K\left[\frac{61 + 59}{2} - 30\right]\) ...(1)",
    r"\(\frac{51 - 49}{t} = k\left[\frac{51 + 49}{2} - 30\right]\) ...(2)",
    "Dividing (1) and (2)",
    r"\(\frac{t}{4} = \frac{30}{20}\)",
    r"\(t = \frac{4 \times 30}{20} = 6\) min"))

q(8, "Electrostatic Potential and Capacitance",
  p(r"In the reported figure, a capacitor is formed by placing a compound dielectric between the plates of parallel plate capacitor. The expression for the capacity of the said capacitor will be : (Given area of plate = A)",
    img(8, 5, (460, 1105, 675, 1295), "a parallel plate capacitor whose gap is filled side by side with three dielectrics: C1 of constant K and thickness d, C2 of constant 3K and thickness 2d, C3 of constant 5K and thickness 3d")),
  opts(r"\(\frac{9}{6}\frac{K\varepsilon_0 A}{d}\)", r"\(\frac{25}{6}\frac{K\varepsilon_0 A}{d}\)", r"\(\frac{15}{6}\frac{K\varepsilon_0 A}{d}\)", r"\(\frac{15}{34}\frac{K\varepsilon_0 A}{d}\)"),
  ["D"],
  p("The three capacitors are in series.",
    r"\(C_1 = \frac{A\varepsilon_0 K}{d},\ C_2 = \frac{3KA\varepsilon_0}{2d},\ C_3 = \frac{5KA\varepsilon_0}{3d}\)",
    r"\(\frac{1}{C_{eq}} = \frac{1}{C_1} + \frac{1}{C_2} + \frac{1}{C_3}\)",
    r"\(= \frac{d}{A\varepsilon_0 K} + \frac{2d}{3A\varepsilon_0 K} + \frac{3d}{5A\varepsilon_0 K}\)",
    r"\(= \frac{d}{A\varepsilon_0 K}\left(1 + \frac{2}{3} + \frac{3}{5}\right) = \frac{34}{15}\frac{d}{A\varepsilon_0 K}\)",
    r"Thus \(C_{eq} = \frac{15}{34}\frac{A\varepsilon_0 K}{d}\)"))

at(6)

q(9, "Electrostatic Potential and Capacitance",
  p(r"Two capacitors of capacities 2C and C are joined in parallel and charged up to potential V. The battery is removed and the capacitor of capacity C is filled completely with a medium of dielectric constant K. The potential difference across the capacitors will now be :"),
  opts(r"\(\frac{V}{K}\)", r"\(\frac{3V}{K + 2}\)", r"\(\frac{3V}{K}\)", r"\(\frac{V}{K + 2}\)"),
  ["B"],
  p("Just after removing cell, and after inserting dielectric:",
    img(9, 6, (165, 815, 335, 995), "just after removing the cell: capacitors 2C (charge 2CV) and C (charge CV) joined in parallel with their positive plates on the same side"),
    img(9, 6, (525, 815, 730, 995), "after inserting the dielectric: capacitor 2C in parallel with capacitor Ck, joined at points a and b"),
    "Conservation of charge",
    r"\(2CV + CV = 2C \cdot V_{ab} + CK\,V_{ab}\)",
    r"\(\therefore V_{ab} = \frac{3CV}{2C + CK}\)",
    r"\(V_{ab} = \frac{3V}{2 + K}\)"))

at(7)

q(10, "Motion in a Plane",
  p(r"<b>Assertion A :</b> If A, B, C, D are four points on a semi–circular arc with centre at 'O' such that \(|\overrightarrow{AB}| = |\overrightarrow{BC}| = |\overrightarrow{CD}|\), then \(\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} = 4\overrightarrow{AO} + \overrightarrow{OB} + \overrightarrow{OC}\)".replace("\\u2013", "-"),
    r"<b>Reason R :</b> Polygon law of vector addition yields \(\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} = \overrightarrow{AD} = 2\overrightarrow{AO}\)",
    img(10, 7, (315, 290, 620, 445), "a semicircular arc with its flat side on top: A at the left end, D at the right end, centre O in the middle of the flat side, and B and C on the arc between them, with radii OB and OC drawn"),
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("A is not correct but R is correct", "Both A and R are correct but R is not the correct explanation of A", "A is correct but R is not correct.", "Both A and R are correct and R is the correct explanation of A."),
  ["B"],
  p(r"\(\overrightarrow{OA} + \overrightarrow{AB} = \overrightarrow{OB}\) ... (i)",
    r"\(\overrightarrow{OB} + \overrightarrow{BC} = \overrightarrow{OC}\) ... (ii)",
    r"\(\overrightarrow{OC} + \overrightarrow{CD} = \overrightarrow{OD}\) ... (iii)",
    r"\(\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA}\)",
    r"\(\overrightarrow{AC} = \overrightarrow{OC} - \overrightarrow{OA}\)",
    r"\(\overrightarrow{AD} = \overrightarrow{OD} - \overrightarrow{OA} = -\overrightarrow{OA} - \overrightarrow{OA}\)",
    r"\(\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} = \overrightarrow{OB} + \overrightarrow{OC} - 4\overrightarrow{OA} = 4\overrightarrow{AO} + \overrightarrow{OB} + \overrightarrow{OC}\) ... (A)",
    r"\(\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} = \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} - \overrightarrow{OA} - \overrightarrow{OB} - \overrightarrow{OC}\)",
    r"\(= -\overrightarrow{OA} - \overrightarrow{OA} = -2\overrightarrow{OA} = 2\overrightarrow{AO}\) ... (B)",
    "Both A and R are correct but R is not the correct explanation of A"))

at(8)

q(11, "Thermodynamics",
  p(r"In the reported figure, there is a cycle process ABCDA on a sample of 1 mol of a diatomic gas. The temperature of the gas during the process A \(\to\) B and C \(\to\) D are \(T_1\) and \(T_2\) (\(T_1 \gt T_2\)) respectively.",
    img(11, 8, (420, 225, 770, 505), "a P-V diagram: a cycle ABCDA with A at pressure 5P0 and volume V0, B at volume 3.5V0, C at pressure P0 and volume 5.5V0, D at pressure P0 and volume 1.5V0; AB and CD are curves between them and DA and BC are steeper curves"),
    "Choose the correct option out of the following for work done if processes BC and DA are adiabatic."),
  opts(r"\(W_{BC} + W_{DA} \gt 0\)", r"\(W_{AB} \lt W_{CD}\)", r"\(W_{AB} = W_{DC}\)", r"\(W_{AD} = W_{BC}\)"),
  ["D"],
  p(r"\(T_A = T_B\)",
    r"\(T_C = T_D\)",
    r"\(w_{BC} = \frac{nR(T_B - T_C)}{\gamma - 1}\)",
    r"\(w_{AD} = \frac{nR(T_A - T_D)}{\gamma - 1}\)",
    r"\(w_{AB} = w_{BC}\)"),
  note="The last line of the working prints \\(w_{AB} = w_{BC}\\); from the lines above it, the conclusion is \\(w_{AD} = w_{BC}\\), which is the answer given. Kept as printed.")

q(12, "Mechanical Properties of Fluids",
  p(r"A light cylindrical vessel is kept on a horizontal surface. Area of base is A. A hole of cross sectional area 'a' is made just at the bottom side. The minimum coefficient of friction necessary to prevent sliding the vessel due to the impact force of the emerging liquid is (a \(\lt\lt\) A) :",
    img(12, 8, (460, 1000, 730, 1245), "a cylindrical vessel of base area A filled with liquid, with a small hole of area a at the bottom of its side wall")),
  opts("None of these", r"\(\frac{a}{A}\)", r"\(\frac{2a}{A}\)", r"\(\frac{A}{2a}\)"),
  ["C"],
  p("Force exerted by leaving water on the container,",
    r"\(F = \left(\frac{dm}{dt}\right)v = (\rho a v)v = \rho a v^2\)",
    r"By conservation of energy \(v = \sqrt{2gh}\)",
    r"\(\mu mg \geq \rho a(2gh)\)",
    r"\(\mu\rho(Ah)g \geq \rho a 2gh\)",
    r"\(\mu_{min} = \frac{2a}{A}\)"))

at(9)

q(13, "Work, Energy and Power",
  p(r"Three objects A, B and C are kept in a straight line on a frictionless horizontal surface. The masses of A, B and C are m, 2m and 2m respectively. A moves towards B with a speed of 9m/s and makes an elastic collision with it. Thereafter B makes a completely inelastic collision with C. All motions occur along same straight line. The final speed of C is :",
    img(13, 9, (455, 615, 760, 715), "three blocks in a row on a horizontal surface: A of mass m, B of mass 2m and C of mass 2m")),
  opts("3 m/s", "9 m/s", "4 m/s", "6 m/s"),
  ["A"],
  p(r"\(9m = mv_A + 2mv_B\)",
    r"\(9 = v_A + 2v_B\) ....(1)",
    r"\(9 = v_B - v_A\) ....(2)",
    r"Thus \(v_B = 6\) m/s",
    "Collision between B & C",
    r"\(2mv_B = 4mv_C\)",
    r"\(v_C = 3\) m/s"))

q(14, "Alternating Current",
  p(r"A 0.07 H inductor and 12 \(\Omega\) resistor are connected in series to a 220 V, 50 Hz ac source. The approximate current in the circuit and phase angle between current and source voltage are respectively [Take \(\pi\) as \(\frac{22}{7}\)]"),
  opts(r"8.8 A and \(\tan^{-1}\left(\frac{6}{11}\right)\)", r"0.88 A and \(\tan^{-1}\left(\frac{11}{6}\right)\)", r"8.8 A and \(\tan^{-1}\left(\frac{11}{6}\right)\)", r"88 A and \(\tan^{-1}\left(\frac{11}{6}\right)\)"),
  ["C"],
  p(r"\(\omega = 2\pi f = 100\pi\)",
    r"Thus \(x_L = \omega L = 100 \times \frac{22}{7} \times 0.07 = 22\,\Omega\)",
    r"Thus, \(z = \sqrt{R^2 + x_L^2}\)",
    r"\(z = \sqrt{(12)^2 + (22)^2}\)",
    r"\(z \approx 25.00\)",
    r"\(I = \frac{220}{25} = 8.8\)",
    r"\(\tan\phi = 22/12 = 11/6\)",
    r"\(\Rightarrow \phi = \tan^{-1}\left(\frac{11}{6}\right)\)"))

q(15, "Nuclei",
  p(r"If 'f' denotes the ratio of the number of nuclei decayed (\(N_d\)) to the number of nuclei at t = 0 (\(N_0\)) then for a collection of radioactive nuclei, the rate of change of 'f' with respect to time is given as :",
    r"[\(\lambda\) is the radioactive decay constant]"),
  opts(r"\(\lambda e^{-\lambda t}\)", r"\(\lambda(1 - e^{-\lambda t})\)", r"\(-\lambda e^{-\lambda t}\)", r"\(-\lambda(1 - e^{-\lambda t})\)"),
  ["A"],
  p(r"\(N = N_0 e^{-\lambda t}\)",
    r"Decayed nuclei, \(N_d = N - N_0\)",
    r"\(= N_0(1 - e^{-\lambda t})\)",
    r"\(f = \frac{N_d}{N_0} = (1 - e^{-\lambda t})\)",
    r"\(\Rightarrow \frac{df}{dt} = \lambda e^{-\lambda t}\)"),
  note="The working prints \\(N_d = N - N_0\\); the number decayed is \\(N_0 - N\\), as the next line shows. It does not change the answer. Kept as printed. The question prints the decay constant as 'x'; it is \\(\\lambda\\) in the options.")

q(16, "Oscillations",
  p(r"A particle starts executing simple harmonic motion (SHM) of amplitude 'a' and total energy E. At any instant, its kinetic energy is \(\frac{3E}{4}\) then its displacement 'y' is given by :"),
  opts(r"\(y = \frac{a}{2}\)", r"\(y = a\)", r"\(y = \frac{a\sqrt{3}}{2}\)", r"\(y = \frac{a}{\sqrt{2}}\)"),
  ["A"],
  p(r"\(V = a\omega,\quad KE_{max} = \frac{1}{2}m\omega^2 A^2\)",
    r"\(V = \omega\sqrt{a^2 - x^2},\quad KE_x = \frac{1}{2}m\omega^2(a^2 - x^2)\)",
    r"\(\frac{3}{4}KE_{max} = KE_x\)",
    r"\(\frac{3}{4}\cdot\frac{1}{2}m\omega^2 A^2 = \frac{1}{2}m\omega^2(a^2 - x^2)\)",
    r"\(\frac{3}{4}a^2 = a^2 - x^2\)",
    r"\(x^2 = \frac{a^2}{4}\)",
    r"\(x = \pm\frac{a}{2}\)"))

at(11)

q(17, "Current Electricity",
  p(img(17, 11, (170, 545, 515, 675), "a circuit with a 100 V battery, a switch, a resistor R = 100 ohm and a capacitor C = 1 microfarad in series"),
    r"A capacitor of capacitance C = 1\(\mu\)F is suddenly connected to a battery of 100 volt through a resistance R = 100\(\Omega\). The time taken for the capacitor to be charged to get 50 V is : (Take ln 2 = 0.69)"),
  opts(r"\(0.30 \times 10^{-4}\) s", r"\(0.69 \times 10^{-4}\) s", r"\(1.44 \times 10^{-4}\) s", r"\(3.33 \times 10^{-4}\) s"),
  ["B"],
  p(r"\(V = V_0 e^{-\frac{t}{RC}}\)",
    r"\(50 = 100e^{-\frac{t}{RC}}\)",
    r"\(t = RC\,\ln 2\)",
    r"\(= 100 \times 10^{-6}\,\ln 2 = 10^{-4} \times 0.693\) sec \(= 69.3\ \mu\)sec"),
  note="The working treats the capacitor as discharging (\\(V = V_0 e^{-t/RC}\\)) although the question is about charging; the time to reach 50 V is the same, \\(RC\\ln 2\\), so the answer is unaffected. Kept as printed.")

q(18, "Kinetic Theory",
  p(r"The number of molecules in one litre of an ideal gas at 300 K and 2 atmospheric pressure with mean kinetic energy \(2 \times 10^{-9}\) J per molecule is :"),
  opts(r"\(3 \times 10^{11}\)", r"\(6 \times 10^{11}\)", r"\(0.75 \times 10^{11}\)", r"\(1.5 \times 10^{11}\)"),
  ["D"],
  p(r"\(PV = nRT\)",
    r"\(K.E. = \frac{3}{2}KT \Rightarrow PV = \frac{NRT}{N_A}\)",
    r"\(N = \frac{PV}{\frac{2}{3}(K.E.)} = \frac{2 \times 10^{-3}}{2/3 \times 10^{-9}} = 1.5 \times 10^{11}\)"),
  note="The working prints PV as \\(2 \\times 10^{-3}\\); with 2 atm and 1 litre it is about 200 J, so the printed value does not give the final figure. The answer \\(1.5 \\times 10^{11}\\) is as given. Kept as printed.")

at(12)

q(19, "System of Particles and Rotational Motion",
  p(r"Match List I with List II.",
    "<b>List I</b>",
    r"(a) MI of the rod (length L, Mass M, about an axis \(\perp\) to the rod passing through the mid point)",
    r"(b) MI of the rod (length L, Mass 2M, about an axis \(\perp\) to the rod passing through one of its end)",
    r"(c) MI of the rod (length 2L, Mass M, about an axis \(\perp\) to the rod passing through its midpoint)",
    r"(d) MI of the rod (length 2L, mass 2M, about an axis \(\perp\) to the rod passing through one of its end)",
    "<b>List II</b>",
    r"(i) \(8ML^2/3\)",
    r"(ii) \(ML^2/3\)",
    r"(iii) \(ML^2/12\)",
    r"(iv) \(2ML^2/3\)"),
  opts("(a) - (iii), (b) - (iv), (c) - (i), (d) - (ii)", "(a) - (ii), (b) - (i), (c) - (iii), (d) - (iv)", "(a) - (ii), (b) - (i), (c) - (iii), (d) - (iv)", "(a) - (iii), (b) - (iv), (c) - (ii), (d) - (i)"),
  ["D"],
  p(r"(a) \(ML^2/12\)",
    r"(b) \(\frac{(2M)L^2}{3} = \frac{2ML^2}{3}\)",
    r"(c) \(\frac{M(2L)^2}{12} = \frac{ML^2}{3}\)",
    r"(d) \(\frac{(2M)(2L)^2}{3} = \frac{8ML^2}{3}\)"),
  note="Options (2) and (3) are printed identically. The answer (4) is unaffected.")

q(20, "Wave Optics",
  p(r"In Young's double slit experiment, if the source of light changes from orange to blue then :"),
  opts("the distance between consecutive fringes will decrease.", "the distance between consecutive fringes will increase.", "the intensity of the minima will increase.", "the central bright fringe will become a dark fringe."),
  ["A"],
  p(r"\(\beta = \frac{\lambda D}{d}\)",
    r"\(\lambda_{blue} \lt \lambda_{orange}\)",
    r"\(\beta_{blue} \lt \beta_{orange}\)"))

at(13)

q(21, "Dual Nature of Radiation and Matter",
  p(r"A particle of mass \(9.1 \times 10^{-31}\) kg travels in a medium with a speed of \(10^6\) m/s and a photon of a radiation of linear momentum \(10^{-27}\) kg m/s travels in vacuum. The wavelength of photon is _______ times the wavelength of the particle."),
  [], {"value": 910, "tolerance": 0},
  p(r"\(\lambda_{particle} = \frac{h}{p} = \frac{h}{9.1 \times 10^{-31} \times 10^6}\)",
    r"\(\lambda_{photon} = \frac{h}{p} = \frac{h}{10^{-27}}\)",
    r"\(\lambda_{photon}/\lambda_{particle} = 910\)"),
  note=NUM)

q(22, "Nuclei",
  p(r"A radioactive sample has an average life of 30 ms and is decaying. A capacitor of capacitance 200 \(\mu\)F is first charged and later connected with resistor 'R'. If the ratio of charge on capacitor to the activity of radioactive sample is fixed with respect to time then the value of 'R' should be______\(\Omega\)."),
  [], {"value": 150, "tolerance": 0},
  p(r"\(q = q_0 e^{\frac{-t}{RC}}\) ...(1)",
    r"\(A = A_0 e^{-\lambda t}\) ...(2)",
    "Divide (1) & (2)",
    r"\(\Rightarrow \frac{q}{A} = \frac{q_0}{A_0}\frac{e^{\frac{-t}{RC}}}{e^{-\lambda t}} \Rightarrow -\lambda t = -\frac{t}{RC}\)",
    r"\(RC = 1/\lambda\)",
    r"\(R = \frac{30 \times 10^{-3}}{200 \times 10^{-6}} = 150\)",
    r"\(R = 150\ \Omega\)"),
  note=NUM)

q(23, "Mechanical Properties of Solids",
  p(r"A stone of mass 20 g is projected from a rubber catapult of length 0.1 m and area of cross section \(10^{-6}\) m<sup>2</sup> stretched by an amount 0.04 m. The velocity of the projected stone is _________ m/s",
    r"(Young's modulus of rubber = \(0.5 \times 10^9\) N/m<sup>2</sup>)"),
  [], {"value": 20, "tolerance": 0},
  p(r"\(\frac{1}{2}kx^2 = \frac{1}{2}mv^2\)",
    r"\(\left(\frac{YA}{\ell}\right)x^2 = mv^2\)",
    r"\(\frac{0.5 \times 10^9 \times 10^{-6}}{0.1} \times 0.04 \times 0.04 = 20 \times 10^{-3}v^2\)",
    r"\(v = 20\) m/s"),
  note=NUM)

at(14)

q(24, "Magnetism and Matter",
  p(r"In a uniform magnetic field, the magnetic needle has a magnetic moment \(9.85 \times 10^{-2}\) A/m<sup>2</sup> and moment of inertia \(5 \times 10^{-6}\) kg m<sup>2</sup>. If it performs 10 complete oscillations in 5 seconds then the magnitude of the magnetic field is ___________ mT. [Take \(\pi^2\) as 9.85]"),
  [], {"value": 8, "tolerance": 0},
  p(r"\(T = 2\pi\sqrt{\frac{I}{MB}}\)",
    r"\(\frac{1}{2} = 2\pi\sqrt{\frac{5 \times 10^{-6}}{9.85 \times 10^{-2} \times B}} = 2\pi\sqrt{\frac{5 \times 10^{-6}}{\pi^2 \times B \times 10^{-2}}}\)",
    r"\(B = 8 \times 10^{-3}\) T",
    r"\(= 8\) mT"),
  note=NUM)

q(25, "Ray Optics and Optical Instruments",
  p(r"A prism of refractive index \(n_1\) and another prism of refractive index \(n_2\) are stuck together (as shown in the figure). \(n_1\) and \(n_2\) depend on \(\lambda\), the wavelength of light, according to the relation",
    r"\(n_1 = 1.2 + \frac{10.8 \times 10^{-14}}{\lambda^2}\) and \(n_2 = 1.45 + \frac{1.8 \times 10^{-14}}{\lambda^2}\)",
    r"The wavelength for which rays incident at any angle on the interface BC pass through without bending at that interface will be ___________nm.",
    img(25, 14, (460, 720, 730, 935), "two prisms stuck together along BC: triangle ABC of index n1 with angle 60 degrees at A, 40 degrees at B and 70 degrees at C, and triangle BCD of index n2 with angle 90 degrees at D, 20 degrees at B and 70 degrees at C; a ray with angle of incidence i meets face AC, with normal N")),
  [], {"value": 600, "tolerance": 0},
  p(r"For no bending : \(n_1 = n_2\)",
    r"\(1.2 + \frac{10.8 \times 10^{-14}}{\lambda^2} = 1.45 + \frac{1.8 \times 10^{-14}}{\lambda^2}\)",
    r"\(\Rightarrow \frac{(10.8 - 1.8) \times 10^{-14}}{\lambda^2} = 1.45 - 1.2 = 0.25\)",
    r"\(\lambda = 600\) nm"),
  note=NUM)

q(26, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A transistor is connected in common emitter circuit configuration, the collector supply voltage is 10 V and the voltage drop across a resistor of 1000 \(\Omega\) in the collector circuit is 0.6 V. If the current gain factor (\(\beta\)) is 24, then the base current is ____\(\mu\)A. (Round off to the nearest integer)"),
  [], {"value": 25, "tolerance": 0},
  p(r"\(I_C = \frac{0.6}{1000}\)",
    r"\(\beta = \frac{I_C}{I_B}\)",
    r"\(\Rightarrow I_B = \frac{0.6}{1000 \times 24} = 25\ \mu\)A"),
  note=NUM)

at(15)

q(27, "Electromagnetic Induction",
  p(r"Consider an electrical circuit containing a two way switch 'S'. Initially S is open and then \(T_1\) is connected to \(T_2\). As the current in R = 6 \(\Omega\) attains a maximum value of steady state level, \(T_1\) is disconnected from \(T_2\) and immediately connected to \(T_3\). Potential drop across r = 3\(\Omega\) resistor immediately after \(T_1\) is connected to \(T_3\) is _______V. (Round off to the Nearest integer)",
    img(27, 15, (428, 498, 762, 660), "a circuit with a 6 V battery and a 6 ohm resistor R in series, a two-way switch S with terminals T2 and T3 and pole T1, an inductor L from T1 to the bottom wire, and a 3 ohm resistor r on the right")),
  [], {"value": 3, "tolerance": 0},
  p("In steady state",
    r"\(I = \frac{6\,V}{6\,\Omega} = 1\) A",
    r"Just after \(T_1\) is connected to \(T_3\), current will remain same due to inductor",
    r"\(V_{3\Omega} = 3 \times 1 = 3\) V"),
  note=NUM)

q(28, "Gravitation",
  p(r"Suppose two planets (spherical in shape) of radii R and 2R, but mass M and 9M respectively have a centre to centre separation 8R as shown in the figure. A satellite of mass 'm' is projected from the surface of the planet of mass 'M' directly towards the centre of the second planet. The minimum speed 'v' required for the satellite to reach the surface of the second planet is \(\sqrt{\frac{a}{7}\frac{GM}{R}}\) then the value of 'a' is _______",
    "[Given : the two planets are fixed in their position]",
    img(28, 15, (380, 1135, 830, 1370), "two spherical planets: a planet of mass M and radius R on the left and a larger planet of mass 9M and radius 2R on the right, with their centres 8R apart")),
  [], {"value": 4, "tolerance": 0},
  p(r"Let at a distance 'X' from planet 'A', the net gravitational field becomes zero",
    r"\(\frac{GM}{X^2} = \frac{G \times 9M}{(8R - X)^2}\)",
    r"\((3X)^2 = (8R - X)^2\)",
    r"\(X = 2R\)",
    "Now, Particle should be projected such that it covers a minimum distance of '2R'. Thus",
    r"\(\frac{1}{2}mv^2 - \frac{GMm}{R} - \frac{G(9M)m}{7R} = -\frac{GMm}{2R} - \frac{G(9M)m}{6R}\)",
    r"\(\frac{1}{2}v^2 = \frac{2}{7}\frac{GM}{R} \Rightarrow v = \sqrt{\frac{4}{7}\frac{GM}{R}}\)"),
  note=NUM)

q(29, "Atoms",
  p(r"In Bohr's atomic model, the electron is assumed to revolve in a circular orbit of radius 0.5 \(\mathrm{\AA}\). If the speed of electron is \(2.2 \times 10^6\) m/s, then the current associated with the electron will be _____ \(\times 10^{-2}\) mA. [Take \(\pi\) as \(\frac{22}{7}\)]"),
  [], {"value": 112, "tolerance": 0},
  p(r"\(i = \frac{q}{t} = \frac{q}{2\pi r/v}\)",
    r"\(= \frac{1.6 \times 10^{-19} \times 2.2 \times 10^6}{2\pi \times 0.5 \times 10^{-10}} = \frac{1.6 \times 10^{-19} \times 2.2 \times 10^6}{2 \times \frac{22}{7} \times 0.5 \times 10^{-10}} = 112 \times 10^{-2}\) mA"),
  note=NUM)

q(30, "Electromagnetic Waves",
  p(r"The amplitude of upper and lower side bands of A.M. wave where a carrier signal with frequency 11.21 MHz, peak voltage 15V is amplitude modulated by a 7.7 kHz sine wave of 5V amplitude are \(\frac{a}{10}\)V and \(\frac{b}{10}\)V respectively. Then the value of \(\frac{a}{b}\) is ________"),
  [], {"value": 1, "tolerance": 0},
  p(img(30, 16, (350, 1080, 910, 1300), "a plot of amplitude against angular frequency: a tall line of height Ac at the carrier frequency omega c and two shorter lines of height mu Ac over 2 at omega c minus omega m and omega c plus omega m"),
    r"\(\frac{a}{10} = \frac{b}{10} = \frac{\mu A_c}{2}\), So, \(\frac{a}{b} = 1\)"),
  note=NUM)

paper.save()
