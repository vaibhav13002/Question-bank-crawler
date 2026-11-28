"""28 Jan 2025 Shift 2, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-28-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Laws of Motion",
  p("A balloon and its content having mass M is moving up with an acceleration 'a'. The mass that must be released from the content so that the balloon starts moving up with an acceleration '3a' will be",
    "(Take 'g' as acceleration due to gravity)"),
  opts(r"\(\frac{3Ma}{2a+g}\)", r"\(\frac{3Ma}{2a-g}\)", r"\(\frac{2Ma}{3a+g}\)", r"\(\frac{2Ma}{3a-g}\)"),
  ["C"],
  p(img(26, 2, (185, 368, 295, 540), "balloon of mass M with buoyant force B up, weight Mg down and acceleration a up"),
    r"\(B - Mg = Ma\) ...(1)",
    "Let mass released is m",
    img(26, 2, (185, 588, 295, 758), "balloon of mass M − m with buoyant force B up, weight (M − m)g down and acceleration 3a up"),
    r"\(B - (M - m)g = (M - m) \times 3a\) ...(2)",
    "From (1)",
    r"\((Mg + Ma) - Mg + mg = 3Ma - 3ma\)",
    r"\(Ma + mg = 3Ma - 3ma\)",
    r"\(m(g + 3a) = 2Ma\)",
    r"\(m = \frac{2Ma}{g + 3a}\)"))

q(27, "Magnetism and Matter",
  p(img(27, 2, (175, 985, 420, 1212), "bar magnet SN of length 2l with point P at distance d on its perpendicular bisector"),
    "A bar magnet has total length 2l = 20 units and the field point P is at a distance d = 10 units from the centre of the magnet. If the relative uncertainty of length measurement is 1%, then uncertainty of the magnetic field at point P is:"),
  opts("5%", "3%", "4%", "10%"),
  ["B"],
  p(r"As \(B \propto \frac{\ell}{(d^2 + \ell^2)^{3/2}}\) (assuming pole strength is known)",
    r"\(\therefore B = \frac{C \cdot \ell}{(d^2 + \ell^2)^{3/2}}\)",
    r"\(\ln B = \ln C + \ln \ell - \frac{3}{2}\ln(d^2 + \ell^2)\)",
    r"\(\therefore \frac{dB}{B} \times 100 = 0 \times 100 + \frac{d\ell}{\ell} \times 100 - \frac{3}{2} \times \frac{2\ell}{(d^2 + \ell^2)} \times d\ell \times 100\)",
    r"\(\frac{dB}{B} \times 100 = \frac{d\ell}{\ell} \times 100 - \frac{3\ell^2}{(d^2 + \ell^2)} \times \frac{d\ell}{\ell} \times 100\)",
    r"\(\frac{dB}{B} \times 100 = 1 - \frac{3 \times 10^2}{10^2 + 10^2} \times 1\)",
    r"\(\frac{dB}{B} \times 100 = 1 - \frac{3}{2} = 0.5\%\)",
    "<strong>Second solution</strong>",
    r"As \(B \propto \frac{1}{(d^2 + \ell^2)^{3/2}}\) (assuming dipole moment is known)",
    r"\(\therefore B = \frac{C}{(d^2 + \ell^2)^{3/2}}\)",
    r"\(\ln B = \ln C - \frac{3}{2}\ln(d^2 + \ell^2)\)",
    r"\(\therefore \frac{dB}{B} \times 100 = 0 \times 100 - \frac{3}{2} \times \frac{2\ell}{(d^2 + \ell^2)} \times d\ell \times 100\)",
    r"\(\frac{dB}{B} \times 100 = \frac{3\ell^2}{(d^2 + \ell^2)} \times \frac{d\ell}{\ell} \times 100\)",
    r"\(\frac{dB}{B} \times 100 = \frac{3 \times 10^2}{10^2 + 10^2} \times 1\)",
    r"\(\frac{dB}{B} \times 100 = \frac{3}{2} = 1.5\%\)"),
  status="NEEDS_REVIEW", key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Resonance gets 0.5% (pole strength fixed) or 1.5% (dipole moment fixed), neither of which is an option; NTA's key is option 2 (3%).")

at(3)

q(28, "Dual Nature of Radiation and Matter",
  p("Which of the following phenomena can not be explained by wave theory of light?"),
  opts("Refraction of light", "Compton effect", "Diffraction of light", "Reflection of light"),
  ["B"],
  p("Conceptual"))

q(29, "Kinetic Theory",
  p(r"The ratio of vapour densities of two gases at the same temperature is \(\frac{4}{25}\), then the ratio of r.m.s. velocities will be:"),
  opts(r"\(\frac{2}{5}\)", r"\(\frac{5}{2}\)", r"\(\frac{25}{4}\)", r"\(\frac{4}{25}\)"),
  ["B"],
  p("As vapour density is proportional to molar mass therefore ratio of molar mass is equal to ratio of vapour density",
    r"\(\therefore \frac{M_1}{M_2} = \frac{4}{25}\) as given",
    r"Now, \(\frac{(V_{rms})_1}{(V_{rms})_2} = \frac{\sqrt{\frac{3RT}{M_1}}}{\sqrt{\frac{3RT}{M_2}}} = \sqrt{\frac{M_2}{M_1}} = \frac{5}{2}\)"))

at(4)

q(30, "Work, Energy and Power",
  p(r"A body of mass 4 kg is placed on a plane at a point P having coordinate (3, 4) m. Under the action of force \(\vec{F} = (2\hat{i} + 3\hat{j})\) N, it moves to a new point Q having coordinates (6, 10) m in 4 sec. The average power and instantaneous power at the end of 4 sec are in the ratio of:"),
  opts("4 : 3", "13 : 6", "6 : 13", "1 : 2"),
  ["C"],
  p(r"\(W = \vec{F} \cdot \Delta\vec{S} = (2\hat{i} + 3\hat{j}) \cdot [(6\hat{i} + 10\hat{j}) - (3\hat{i} + 4\hat{j})]\)",
    r"\(= (2\hat{i} + 3\hat{j}) \cdot (3\hat{i} + 6\hat{j})\)",
    r"\(= 6 + 18 = 24\) J",
    r"\(\therefore P_{av} = \frac{W}{t} = \frac{24}{4} = 6\) W",
    r"Now \(\vec{v} = \vec{u} + \vec{a}t\)",
    r"\(\vec{v} = 0 + \frac{\vec{F}}{m} \times t\)",
    r"\(\therefore P_{inst} = \vec{F} \cdot \vec{v} = \vec{F} \cdot \frac{\vec{F}}{m} \times t = \frac{F^2 \times t}{m} = \frac{13 \times 4}{4} = 13\) W",
    r"Hence \(\frac{P_{av}}{P_{inst}} = \frac{6}{13}\)",
    "Note: Given data is not matching",
    r"\(S = ut + \frac{1}{2}at^2\)",
    r"\(S = 0 + \frac{1}{2}\frac{(2\hat{i} + 3\hat{j})}{4}(4)^2 = 4\hat{i} + 6\hat{j}\)",
    r"If \(\vec{r}_i = 3\hat{i} + 4\hat{j}\) then \(\vec{r}_f = 7\hat{i} + 10\hat{j}\) but final position given in the question is (6, 10)"),
  note="The data is inconsistent (a body starting from rest under this force would reach (7, 10), not (6, 10), in 4 s), as the source itself points out; the keyed answer takes the body as starting from rest.")

q(31, "Oscillations",
  p("Given below are two statements. One is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    r"<strong>Assertion (A):</strong> Knowing initial position \(x_0\), and initial momentum \(p_0\) is enough to determine the position and momentum at any time t for a simple harmonic motion with a given angular frequency \(\omega\).",
    r"<strong>Reason (R):</strong> The amplitude and phase can be expressed in terms of \(x_0\), and \(p_0\)",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both (A) and (R) are true but (R) is NOT the correct explanation of (A)", "(A) is false but (R) is true",
       "(A) is true but (R) is false", "Both (A) and (R) are true and (R) is the correct explanation of (A)"),
  ["D"],
  p(r"As \(x = A\sin(\omega t + \phi)\)",
    r"& \(v = A\omega\cos(\omega t + \phi)\)",
    r"Hence at t = 0",
    r"\(x_0 = A\sin\phi\)",
    r"& \(p_0 = mA\omega\cos\phi\)",
    r"\(\therefore\) we can find A & \(\phi\) in terms of \(x_0\) & \(p_0\)"))

at(5)

q(32, "System of Particles and Rotational Motion",
  p("A uniform rod of mass 250 g having length 100 cm is balanced on a sharp edge at 40 cm mark. A mass of 400 g is suspended at 10 cm mark. To maintain the balance of the rod, the mass to be suspended at 90 cm mark, is"),
  opts("290 g", "190 g", "300 g", "200 g"),
  ["B"],
  p(img(32, 5, (180, 490, 530, 692), "rod pivoted at O (40 cm mark) with 400 g at 10 cm, its 250 g weight at 50 cm and mg at 90 cm"),
    "As torque about O is zero",
    r"\(\therefore 400g \times 30 = 250g \times 10 + mg \times 50\)",
    r"\(400 \times 3 = 250 + 5m\)",
    r"\(5m = 950\)",
    r"\(m = 190\) grams"))

q(33, "Kinetic Theory",
  p(r"The kinetic energy of translation of the molecules in 50 g of \(\mathrm{CO_2}\) gas at 17°C is"),
  opts("4205.5 J", "3582.7 J", "4102.8 J", "3986.3 J"),
  ["C"],
  p(r"\(K_T = \frac{3}{2}nRT\)",
    r"\(= \frac{3}{2} \times \frac{50}{44} \times 8.3 \times 290\) [Approx. value of R]",
    r"\(= 4102.8\) J"))

q(34, "Ray Optics and Optical Instruments",
  p("In a long glass tube, mixture of two liquids A and B with refractive indices 1.3 and 1.4 respectively, forms a convex refractive meniscus towards A. If an object placed at 13 cm from the vertex of the meniscus in A forms an image with a magnification of '−2' then the radius of curvature of meniscus is:"),
  opts(r"\(\frac{4}{3}\) cm", r"\(\frac{1}{3}\) cm", "1 cm", r"\(\frac{2}{3}\) cm"),
  ["D"],
  p(img(34, 6, (185, 150, 570, 365), "object O in liquid of μ1 = 1.3 in front of a curved surface of radius R, liquid of μ2 = 1.4 beyond"),
    r"\(m = \frac{\mu_1 v}{\mu_2 u} \Rightarrow v = \left(\frac{\mu_2 u}{\mu_1}\right) \times m\)",
    "Substituting given values",
    r"\(v = 28\) cm",
    r"Now \(\frac{\mu_2}{v} - \frac{\mu_1}{u} = \frac{\mu_2 - \mu_1}{R}\)",
    r"\(\frac{1.4}{28} - \frac{1.3}{-13} = \frac{1.4 - 1.3}{R}\)",
    r"\(\frac{1}{20} + \frac{1}{10} = \frac{1}{10R}\)",
    r"\(\frac{3}{20} = \frac{1}{10R}\)",
    r"\(R = \frac{2}{3}\) cm"))

q(35, "Motion in a Straight Line",
  p("The velocity-time graph of an object moving along a straight line is shown in figure. What is the distance covered by the object between t = 0 to t = 4s?",
    img(35, 6, (400, 905, 790, 1115), "v-t graph rising from 0 to 10 m/s at t = 2 s (A), constant to t = 4 s (B), then falling to zero")),
  opts("30 m", "13 m", "11 m", "10 m"),
  ["A"],
  p(r"\(\Delta S =\) Area under speed time curve",
    r"\(\therefore \Delta S = \frac{1}{2} \times 2 \times 10 + 2 \times 10 = 30\) m"))

at(7)

q(36, "Electromagnetic Waves",
  p(r"The magnetic field of an E.M. wave is given by \(\vec{B} = \left(\frac{\sqrt{3}}{2}\hat{i} + \frac{1}{2}\hat{j}\right) 30\sin\left[\omega\left(t - \frac{z}{c}\right)\right]\) (SI Units).",
    "The corresponding electric field in S.I. units is:"),
  opts(r"\(\vec{E} = \left(\frac{1}{2}\hat{i} - \frac{\sqrt{3}}{2}\hat{j}\right) 30c\sin\left[\omega\left(t - \frac{z}{c}\right)\right]\)",
       r"\(\vec{E} = \left(\frac{3}{4}\hat{i} + \frac{1}{4}\hat{j}\right) 30c\cos\left[\omega\left(t - \frac{z}{c}\right)\right]\)",
       r"\(\vec{E} = \left(\frac{\sqrt{3}}{2}\hat{i} - \frac{1}{2}\hat{j}\right) 30c\sin\left[\omega\left(t + \frac{z}{c}\right)\right]\)",
       r"\(\vec{E} = \left(\frac{1}{2}\hat{i} + \frac{\sqrt{3}}{2}\hat{j}\right) 30c\sin\left[\omega\left(t + \frac{z}{c}\right)\right]\)"),
  ["A"],
  p(r"As \(\vec{E}\) and \(\vec{B}\) are perpendicular and also \(c = \frac{E}{B}\)"))

q(37, "Electromagnetic Induction",
  p(r"A uniform magnetic field of 0.4 T acts perpendicular to a circular copper disc 20 cm in radius. The disc is having a uniform angular velocity of \(10\pi\) rad s\(^{-1}\) about an axis through its centre and perpendicular to the disc. What is the potential difference developed between the axis of the disc and the rim? (\(\pi = 3.14\))"),
  opts("0.2512 V", "0.5024 V", "0.1256 V", "0.0628 V"),
  ["A"],
  p(r"Induced emf \(= \frac{1}{2}B\omega R^2\)",
    r"\(= \frac{1}{2} \times 0.4 \times 10\pi \times 4 \times 10^{-2}\)",
    r"\(= 8\pi \times 10^{-2}\) V",
    r"\(= 0.2512\) V"))

q(38, "Ray Optics and Optical Instruments",
  p("A concave mirror produces an image of an object such that the distance between the object and image is 20 cm. If the magnification of the image is '−3', then the magnitude of the radius of curvature of the mirror is:"),
  opts("15 cm", "7.5 cm", "30 cm", "3.75 cm"),
  ["A"],
  p(img(38, 7, (180, 900, 445, 1152), "concave mirror with pole P, object O at distance x and image I at distance y"),
    r"\(m = -\frac{v}{u}\)",
    r"\(-3 = -\left(\frac{-y}{-x}\right)\)",
    r"\(y = 3x\) ...(1)",
    r"Given that \(y - x = 20\) ...(2)",
    r"From (1) & (2) \(x = 10\) cm & \(y = 30\) cm",
    r"Now \(\frac{1}{v} + \frac{1}{u} = \frac{1}{f}\)",
    r"\(\frac{1}{-30} + \frac{1}{-10} = \frac{1}{f}\)",
    r"\(\therefore f = \frac{-15}{2}\) cm",
    r"Hence \(R = 2f = -15\) cm"))

at(8)

q(39, "Moving Charges and Magnetism",
  p(img(39, 8, (180, 298, 480, 472), "wire coming from infinity to a point at distance a right of O, three-quarter circle of radius a about O, then back to infinity along a parallel line a below O"),
    "An infinite wire has a circular bend of radius a, and carrying a current I as shown in figure. The magnitude of magnetic field at the origin O of the arc is given by:"),
  opts(r"\(\frac{\mu_0}{4\pi}\frac{I}{a}\left[\frac{3\pi}{2} + 1\right]\)", r"\(\frac{\mu_0}{4\pi}\frac{I}{a}\left[\frac{\pi}{2} + 1\right]\)",
       r"\(\frac{\mu_0}{4\pi}\frac{I}{a}\left[\frac{3\pi}{2} + 2\right]\)", r"\(\frac{\mu_0}{2\pi}\frac{I}{a}\left[\frac{\pi}{2} + 2\right]\)"),
  ["A"],
  p(img(39, 8, (175, 635, 470, 815), "the same wire with the straight part through O labelled 1, the arc 2 and the lower straight part 3"),
    r"\(\vec{B}_1 = 0\) due to part ...(1)",
    r"\(\vec{B}_2 = \frac{3}{4} \times \frac{\mu_0 I}{2a} \otimes\) due to part ...(2)",
    r"\(\vec{B}_3 = \frac{\mu_0 I}{4\pi a} \otimes\) due to semi-infinite part ...(3)",
    r"\(\therefore \vec{B} = \frac{\mu_0 I}{4\pi a}\left(\frac{3\pi}{2} + 1\right) \otimes\)"))

q(40, "Units and Measurement",
  p("Match List - I with List - II.",
    r"<table><tr><th colspan='2'>List - I</th><th colspan='2'>List - II</th></tr>"
    r"<tr><td>(A)</td><td>Angular Impulse</td><td>(I)</td><td>\([\mathrm{M^0L^2T^{-2}}]\)</td></tr>"
    r"<tr><td>(B)</td><td>Latent Heat</td><td>(II)</td><td>\([\mathrm{ML^2T^{-3}A^{-1}}]\)</td></tr>"
    r"<tr><td>(C)</td><td>Electrical resistivity</td><td>(III)</td><td>\([\mathrm{ML^2T^{-1}}]\)</td></tr>"
    r"<tr><td>(D)</td><td>Electromotive force</td><td>(IV)</td><td>\([\mathrm{ML^3T^{-3}A^{-2}}]\)</td></tr></table>",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(III), (B)-(I), (C)-(IV), (D)-(II)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)",
       "(A)-(I), (B)-(III), (C)-(IV), (D)-(II)", "(A)-(III), (B)-(I), (C)-(II), (D)-(IV)"),
  ["A"],
  p(r"(A) Angular Impulse \(= \tau \times t = [\mathrm{ML^2T^{-2}} \times \mathrm{T}] = [\mathrm{ML^2T^{-1}}]\)",
    r"(B) Latent Heat \(= \frac{Q}{m} = \frac{\text{Energy}}{\text{mass}} = \left[\frac{\mathrm{ML^2T^{-2}}}{\mathrm{M}}\right] = [\mathrm{M^0L^2T^{-2}}]\)",
    r"(C) Electrical resistivity \(= \rho\)",
    r"As \(J = \frac{E}{\rho} \Rightarrow \rho = \frac{E}{J} = \frac{F}{q \times J}\)",
    r"\(\therefore [\rho] = \frac{[\mathrm{MLT^{-2}}]}{[\mathrm{A \times T}] \times [\mathrm{AL^{-2}}]} = [\mathrm{ML^3T^{-3}A^{-2}}]\)",
    r"(D) Electromotive force \(= \varepsilon\)",
    r"As \(W = q \times \varepsilon \Rightarrow \varepsilon = \frac{W}{q}\)",
    r"\(\therefore [\varepsilon] = \frac{[\mathrm{ML^2T^{-2}}]}{[\mathrm{AT}]} = [\mathrm{ML^2T^{-3}A^{-1}}]\)"))

at(9)

q(41, "Atoms",
  p("The frequency of revolution of the electron in Bohr's orbit varies with n, the principal quantum number as"),
  opts(r"\(\frac{1}{n^4}\)", r"\(\frac{1}{n^2}\)", r"\(\frac{1}{n^3}\)", r"\(\frac{1}{n}\)"),
  ["C"],
  p(r"As \(r = r_0 \cdot \frac{n^2}{z}\)",
    r"& \(v = v_0 \cdot \frac{z}{n}\)",
    r"Now \(f = \frac{v}{2\pi r} = \frac{v_0 \cdot \frac{z}{n}}{2\pi r_0 \frac{n^2}{z}}\)",
    r"\(\therefore f \propto \frac{1}{n^3}\)"))

q(42, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor of capacitance 1 \(\mu\)F is charged to a potential difference of 20 V. The distance between plates is 1 \(\mu\)m. The energy density between plates of capacitor is."),
  opts(r"\(2 \times 10^{-4}\) J/m\(^3\)", r"\(2 \times 10^{2}\) J/m\(^3\)", r"\(1.8 \times 10^{3}\) J/m\(^3\)", r"\(1.8 \times 10^{5}\) J/m\(^3\)"),
  ["C"],
  p(r"Energy density \(= \frac{1}{2}\epsilon_0 E^2 = \frac{1}{2} \times \epsilon_0 \times \left(\frac{V}{d}\right)^2\)",
    r"\(= \frac{1}{2} \times 8.85 \times 10^{-12} \times \left(\frac{20}{10^{-6}}\right)^2\)",
    r"\(= \frac{1}{2} \times 8.85 \times 400\) J"))

at(10)

q(43, "Gravitation",
  p("Earth has mass 8 times and radius 2 times that of a planet. If the escape velocity from the earth is 11.2 km/s, the escape velocity in km/s from the planet will be:"),
  opts("11.2", "5.6", "8.4", "2.8"),
  ["B"],
  p(r"As \(v_e = \sqrt{\frac{2GM}{R}}\)",
    r"\(\frac{(v_e)_P}{(v_e)_E} = \sqrt{\frac{M_P}{M_E} \times \frac{R_E}{R_P}} = \sqrt{\frac{1}{8} \times 2} = \frac{1}{2}\)",
    r"\((v_e)_P = \frac{(v_e)_E}{2} = \frac{11.2}{2}\) km/s"))

q(44, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(img(44, 10, (175, 458, 490, 597), "AC source V = V0 sin ωt with resistor R across terminals A and B and a diode in the lower lead to B"),
    r"In the circuit shown here, assuming threshold voltage of diode is negligibly small, then voltage \(V_{AB}\) is correctly represented by:"),
  opts(img(44, 10, (205, 668, 495, 792), "VAB a full sine wave"),
       img(44, 10, (634, 686, 920, 797), "VAB negative half cycles only"),
       img(44, 10, (200, 828, 452, 952), "VAB positive half cycles only"),
       r"\(V_{AB}\) would be zero at all times"),
  ["B"],
  p(r"Given Circuit is half wave rectifier. Diode is in forward biased only in one half cycle of input voltage assuming \(V_{AB} = V_A - V_B\) option 2 is correct."))

q(45, "Mechanical Properties of Fluids",
  p(r"A 400 g solid cube having an edge of length 10 cm floats in water. How much volume of the cube is outside the water? (Given: density of water = 1000 kg m\(^{-3}\))"),
  opts(r"1400 cm\(^3\)", r"600 cm\(^3\)", r"4000 cm\(^3\)", r"400 cm\(^3\)"),
  ["B"],
  p(r"\(B = mg\)",
    r"\(\rho_w \times V_{in} \times g = mg\)",
    r"\(\therefore V_{in} = \frac{m}{\rho_w} = \frac{400\text{ g}}{1\text{ g/cc}} = 400\) cm\(^3\)",
    r"Now total volume of cube \((V_T) = 1000\) cm\(^3\)",
    r"\(\therefore\) Volume outside water \(= V_T - V_{in} = 600\) cm\(^3\)"))

at(11)

q(46, "Electrostatic Potential and Capacitance",
  p(r"An electric dipole of dipole moment \(6 \times 10^{-6}\) Cm is placed in uniform electric field of magnitude \(10^6\) V/m. Initially, the dipole moment is parallel to electric field. The work that needs to be done on the dipole to make its dipole moment opposite to the field, will be ______ J."),
  [], {"value": 12, "tolerance": 0},
  p(r"\(U_i = -PE\)",
    r"\(U_f = +PE\)",
    r"\(\therefore W = \Delta U = 2PE = 2 \times 6 \times 10^{-6} \times 10^{6} = 12\) J"))

q(47, "Wave Optics",
  p(r"A thin transparent film with refractive index 1.4, is held on circular ring of radius 1.8 cm. The fluid in the film evaporates such that transmission through the film at wavelength 560 nm goes to a minimum every 12 seconds. Assuming that the film is flat on its two sides, the rate of evaporation is ______ \(\pi \times 10^{-13}\) m\(^3\)/s."),
  [], {"value": 54, "tolerance": 0},
  p("As per given condition",
    r"\(2\mu(t_2 - t_1) = \lambda\)",
    r"where \(t_1\) & \(t_2\) are thickness of film at an interval of 12 sec.",
    r"\(\therefore t_2 - t_1 = \frac{\lambda}{2\mu}\)",
    r"Now, rate of evaporation \(= \frac{\pi r^2(t_2 - t_1)}{\text{time}} = \frac{\pi r^2 \times \frac{\lambda}{2\mu}}{\text{time}} = 54\pi \times 10^{-13}\) m\(^3\)/s"))

q(48, "Mechanical Properties of Solids",
  p(r"The volume contraction of a solid copper cube of edge length 10 cm, when subjected to a hydraulic pressure of \(7 \times 10^6\) Pa, would be ______ mm\(^3\). (Given bulk modulus of copper \(= 1.4 \times 10^{11}\) N m\(^{-2}\))"),
  [], {"value": 50, "tolerance": 0},
  p(r"As \(dP = -B\frac{dV}{V}\)",
    r"\(\therefore -dV = \frac{V \times dP}{B}\)",
    r"\(= \frac{(10^{-1})^3 \times 7 \times 10^6}{1.4 \times 10^{11}}\) m\(^3\)",
    r"\(= 5 \times 10^{-8}\) m\(^3\) \(= 5 \times 10^{-8} \times 10^{9}\) mm\(^3\) \(= 50\) mm\(^3\)"))

q(49, "Electromagnetic Induction",
  p(img(49, 11, (205, 1025, 452, 1248), "V-shaped rails in a field into the page with a horizontal bar moving upward from the vertex"),
    r"A conducting bar moves on two conducting rails as shown in the figure. A constant magnetic field B exists into the page. The bar starts to move from the vertex at time t = 0 with a constant velocity. If the induced EMF is \(E \propto t^n\), then value of n is ______."),
  [], {"value": 1, "tolerance": 0},
  p(img(49, 12, (172, 128, 440, 252), "bar PQ at height vt above the vertex, each rail at angle θ to the vertical"),
    r"\(\frac{PQ/2}{vt} = \tan\theta\)",
    r"\(\therefore PQ = 2vt\tan\theta\)",
    r"Now \(\varepsilon = (PQ) \times v \times B = 2vt\tan\theta \times v \times B\)",
    r"\(\therefore \varepsilon \propto t^1\)"))

at(12)

q(50, "Current Electricity",
  p("The value of current I in the electrical circuit as given below, when potential at A is equal to the potential at B, will be ______ A.",
    img(50, 12, (395, 505, 775, 727), "bridge of 10 Ω and 20 Ω (top, meeting at A), R and 40 Ω (bottom, meeting at B), 30 Ω between A and B, fed by a 40 V cell with key K")),
  [], {"value": 2, "tolerance": 0},
  p("As Potential of A is equal to B",
    r"\(\therefore\) wheatstone bridge is in balanced state",
    r"\(\therefore \frac{10}{R} = \frac{20}{40} \Rightarrow R = 20\ \Omega\)",
    "Now",
    img(50, 12, (190, 938, 555, 1147), "the balanced bridge without the 30 Ω: 10 Ω and 20 Ω in series parallel to 20 Ω and 40 Ω in series, across 40 V"),
    r"\(\therefore R_{eq} = \frac{(10 + 20) \times (20 + 40)}{10 + 20 + 20 + 40} = \frac{30 \times 60}{90} = 20\ \Omega\)",
    r"\(\therefore I = \frac{40}{20} = 2\) A"))

paper.save()
