"""24 Jun 2022 Shift 1, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-24-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Mechanical Properties of Solids",
  p(r"The bulk modulus of a liquid is \(3 \times 10^{10}\ \mathrm{Nm^{-2}}\). The pressure required to reduce the volume of liquid by 2% is :"),
  opts(r"\(3 \times 10^{8}\ \mathrm{Nm^{-2}}\)", r"\(9 \times 10^{8}\ \mathrm{Nm^{-2}}\)",
       r"\(6 \times 10^{8}\ \mathrm{Nm^{-2}}\)", r"\(12 \times 10^{8}\ \mathrm{Nm^{-2}}\)"),
  ["C"],
  p(r"\(B = -\dfrac{\Delta P}{\Delta V / V}\)",
    r"\(\Delta P = B \times \left(-\dfrac{\Delta V}{V}\right)\)",
    r"\(= 3 \times 10^{10} \times \left(2 \times \dfrac{1}{100}\right) = 6 \times 10^{8}\)"))

q(2, "Moving Charges and Magnetism",
  p("Given below are two statements : One is labelled as <b>Assertion (A)</b> and the other is labelled as <b>Reason (R)</b>.",
    "<b>Assertion (A) :</b> In an uniform magnetic field, speed and energy remains the same for a moving charged particle.",
    "<b>Reason (R) :</b> Moving charged particle experiences magnetic force perpendicular to its direction of motion."),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A).",
       "Both (A) and (R) are true but (R) is NOT the correct explanation of (A).",
       "(A) is true but (R) is false.",
       "(A) is false but (R) is true."),
  ["A"],
  p(r"A \(\rightarrow\) True", r"R \(\rightarrow\) True"))

at(3)

q(3, "Current Electricity",
  p(r"Two identical cells each of emf 1.5 V are connected in parallel across a parallel combination of two resistors each of resistance 20 \(\Omega\). A voltmeter connected in the circuit measures 1.2 V. The internal resistance of each cell is :"),
  opts(r"2.5 \(\Omega\)", r"4 \(\Omega\)", r"5 \(\Omega\)", r"10 \(\Omega\)"),
  ["C"],
  p(img(3, 3, (270, 465, 480, 600), "equivalent circuit: a 1.5 V cell in series with an internal resistance r/2 between points A and B, with a 10 ohm resistor connecting B back to A; current i flows through the cell"),
    r"\(i = \dfrac{1.5}{10 + \dfrac{r}{2}}\)",
    r"\(V_{AB} = i \times 10 = \dfrac{15}{10 + \dfrac{r}{2}} = 1.2\)",
    r"\(\dfrac{150}{12} = 10 + \dfrac{r}{2}\) ; \(12.5 = 10 + \dfrac{r}{2}\)",
    r"\(2.5 = r/2\)",
    r"\(r = 5\ \Omega\)"))

q(4, "Units and Measurement",
  p("Identify the pair of physical quantities which have different dimensions :"),
  opts("Wave number and Rydberg's constant", "Stress and Coefficient of elasticity",
       "Coercivity and Magnetisation", "Specific heat capacity and Latent heat"),
  ["D"],
  p(r"\(\Delta Q = ms\Delta\theta\)",
    r"\(S = \dfrac{\mathrm{J}}{\mathrm{kg\,^\circ C}}\)",
    r"\(\Delta Q = mL\)",
    r"\(L = \dfrac{\Delta Q}{m}\)",
    r"\(L = \dfrac{\mathrm{J}}{\mathrm{kg}}\)",
    "S &amp; L are different unit."))

at(4)

q(5, "Motion in a Plane",
  p(r"A projectile is projected with velocity of 25 m/s at an angle \(\theta\) with the horizontal. After t seconds its inclination with horizontal becomes zero. If R represents horizontal range of the projectile, the value of \(\theta\) will be :",
    r"[use \(g = 10\ \mathrm{m/s^2}\)]"),
  opts(r"\(\dfrac{1}{2}\sin^{-1}\left(\dfrac{5t^2}{4R}\right)\)", r"\(\dfrac{1}{2}\sin^{-1}\left(\dfrac{4R}{5t^2}\right)\)",
       r"\(\tan^{-1}\left(\dfrac{4t^2}{5R}\right)\)", r"\(\cot^{-1}\left(\dfrac{R}{20\,t^2}\right)\)"),
  ["D"],
  p(r"\(t = \dfrac{u\sin\theta}{g}\)",
    r"\(R = u\cos\theta\,(2t)\)",
    r"\(\dfrac{t}{R} = \dfrac{\tan\theta}{g(2t)}\)",
    r"\(\tan\theta = \dfrac{2gt^2}{R}\) ; \(\theta = \tan^{-1}\left(\dfrac{2gt^2}{R}\right)\)"))

at(5)

q(6, "Laws of Motion",
  p(r"A block of mass 10 kg starts sliding on a surface with an initial velocity of 9.8 \(\mathrm{ms^{-1}}\). The coefficient of friction between the surface and block is 0.5. The distance covered by the block before coming to rest is :",
    r"[use \(g = 9.8\ \mathrm{ms^{-2}}\)]"),
  opts("4.9 m", "9.8 m", "12.5 m", "19.6 m"),
  ["B"],
  p(img(6, 5, (205, 495, 625, 625), "a block moving to the right at 9.8 m/s on a rough surface with coefficient of friction 0.5; a dashed outline shows where it stops after a distance s"),
    r"\(v^2 = u^2 + 2as\)",
    r"\(0 = (9.8)^2 - 2 \times 0.5 \times 9.8 \times s\)",
    r"\(s = 9.8\) m"))

q(7, "Laws of Motion",
  p(r"A boy ties a stone of mass 100 g to the end of a 2 m long string and whirls it around in a horizontal plane. The string can withstand the maximum tension of 80 N. If the maximum speed with which the stone can revolve is \(\dfrac{K}{\pi}\) rev./min. The value of K is :",
    "(Assume the string is massless and unstretchable)"),
  opts("400", "300", "600", "800"),
  ["C"],
  p(r"\(T = m\omega^2 r\)",
    r"\(\omega = \sqrt{\dfrac{T}{mr}} = \sqrt{\dfrac{80}{0.1 \times 2}} = 20\) rad/sec.",
    r"\(= \dfrac{20 \times 60}{2\pi} = \dfrac{600}{\pi}\) rev/minutes"))

at(6)

q(8, "Electric Charges and Fields",
  p(r"A vertical electric field of magnitude \(4.9 \times 10^{5}\) N/C just prevents a water droplet of a mass 0.1 g from falling. The value of charge on the droplet will be :",
    r"(Given \(g = 9.8\ \mathrm{m/s^2}\))"),
  opts(r"\(1.6 \times 10^{-9}\) C", r"\(2.0 \times 10^{-9}\) C", r"\(3.2 \times 10^{-9}\) C", r"\(0.5 \times 10^{-9}\) C"),
  ["B"],
  p(r"\(m = 0.1\) gm", r"\(q = ?\)", r"\(qE = mg\)",
    r"\(q = \dfrac{0.1 \times 10^{-3} \times 9.8}{4.9 \times 10^{5}}\)",
    r"\(q = 2 \times 10^{-9}\)"))

q(9, "Work, Energy and Power",
  p(r"A particle experiences a variable force \(\vec{F} = (4x\,\hat{i} + 3y^2\,\hat{j})\) in a horizontal \(x\)-\(y\) plane. Assume distance in meters and force is newton. If the particle moves from point (1, 2) to point (2, 3) in the \(x\)-\(y\) plane, then Kinetic Energy changes by :"),
  opts("50.0 J", "12.5 J", "25.0 J", "0 J"),
  ["C"],
  p("Using work energy theorem",
    r"\(W_F = K_F - K_i\)",
    r"\(\displaystyle\int_1^2 4x\,dx + \int_2^3 3y^2\,dy = K_f - 0\)",
    r"\(4\left[\dfrac{x^2}{2}\right]_1^2 + 3\left[\dfrac{y^3}{3}\right]_2^3 = K_f - 0\)",
    r"\(\Rightarrow K_f = 4\left[\dfrac{x^2}{2}\right]_1^2 + 3\left[\dfrac{y^3}{3}\right]_2^3\)",
    r"\(= 2(4 - 1) + (27 - 8) = 6 + 19 = 25\) Joule"))

at(7)

q(10, "Gravitation",
  p(r"The approximate height from the surface of earth at which the weight of the body becomes \(\dfrac{1}{3}\) of its weight on the surface of earth is :",
    r"[Radius of earth \(R = 6400\) km and \(\sqrt{3} = 1.732\)]"),
  opts("3840 km", "4685 km", "2133 km", "4267 km"),
  ["B"],
  p(r"\(h = ?\)",
    r"\(g_{eff} = g/3\)",
    r"\(g = \dfrac{g_0}{\left(1 + \dfrac{h}{R}\right)^2}\)",
    r"\(\dfrac{1}{3} = \dfrac{1}{\left(1 + \dfrac{h}{R}\right)^2}\)",
    r"\(1 + \dfrac{h}{R} = \sqrt{3}\)",
    r"\(h = R(\sqrt{3} - 1)\)",
    r"\(= 6400 \times 0.732 = 4684.8 \approx 4685\) km"))

q(11, "Alternating Current",
  p(r"A resistance of 40 \(\Omega\) is connected to a source of alternating current rated 220 V, 50 Hz. Find the time taken by the current to change from its maximum value to the rms value :"),
  opts("2.5 ms", "1.25 ms", "2.5 s", "0.25 s"),
  ["A"],
  p(r"\(i_0\) to \(i_{rms} = \dfrac{i_0}{\sqrt{2}}\)",
    r"\(t = \dfrac{T}{8}\)",
    r"\(= \dfrac{1}{f \times 8}\)",
    r"\(= \dfrac{1}{50 \times 8} = \dfrac{1}{400}\) sec \(= \dfrac{1000}{400}\) ms \(= 2.5\) ms"))

at(8)

q(12, "Waves",
  p("The equations of two waves are given by :",
    r"\(y_1 = 5\sin 2\pi(x - vt)\) cm",
    r"\(y_2 = 3\sin 2\pi(x - vt + 1.5)\) cm",
    "These waves are simultaneously passing through a string. The amplitude of the resulting wave is :"),
  opts("2 cm", "4 cm", "5.8 cm", "8 cm"),
  ["A"],
  p(r"\(A_1 = 5\)", r"\(A_2 = 3\)",
    r"\(\phi = 2\pi \times 1.5 = 3\pi\)",
    r"\(A_{min.} = A_1 - A_2\)",
    r"\(= 5 - 3 = 2\) cm"))

q(13, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave travels in a medium of relative permeability 1.61 and relative permittivity 6.44. If magnitude of magnetic intensity is \(4.5 \times 10^{-2}\ \mathrm{Am^{-1}}\) at a point, what will be the approximate magnitude of electric field intensity at that point ?",
    r"(Given : Permeability of free space \(\mu_0 = 4\pi \times 10^{-7}\ \mathrm{NA^{-2}}\), speed of light in vacuum \(c = 3 \times 10^{8}\ \mathrm{ms^{-1}}\))"),
  opts(r"16.96 \(\mathrm{Vm^{-1}}\)", r"\(2.25 \times 10^{-2}\ \mathrm{Vm^{-1}}\)", r"8.48 \(\mathrm{Vm^{-1}}\)", r"\(6.75 \times 10^{6}\ \mathrm{Vm^{-1}}\)"),
  ["C"],
  p(r"\(B = \mu_0\mu_r H\)",
    r"\(V = \dfrac{C}{\sqrt{\varepsilon_r\mu_r}}\)",
    r"\(E = VB\)",
    r"\(= \dfrac{C}{\sqrt{\varepsilon_r\mu_r}} \times \mu_0\mu_r H\)",
    r"\(C\mu_0\sqrt{\dfrac{\mu_r}{\varepsilon_r}}\,H\)",
    r"\(= 3 \times 10^{8} \times 4\pi \times 10^{-7}\sqrt{\dfrac{1.61}{6.44}} \times 4.5 \times 10^{-2}\)",
    r"\(= 30 \times 4\pi \times \dfrac{1}{2} \times 4.5 \times 10^{-2}\)",
    r"\(= 0.60\pi \times 9/2 \times 10^{-1}\)",
    r"\(= 30\pi \times 9 \times 10^{-2}\)",
    r"\(= 8.47\)"))

at(9)

q(14, "Atoms",
  p("Choose the <b>correct</b> option from the following options given below :"),
  opts("In the ground state of Rutherford's model electrons are in stable equilibrium. While in Thomson's model electrons always experience a net-force.",
       "An atom has a nearly continuous mass distribution in a Rutherford's model but has a highly non-uniform mass distribution in Thomson's model",
       "A classical atom based on Rutherford's model is doomed to collapse.",
       "The positively charged part of the atom possesses most of the mass in Rutherford's model but not in Thomson's model."),
  ["C"],
  p("In rutherford model electron finally merge in nucleus."))

q(15, "Nuclei",
  p("Nucleus A is having mass number 220 and its binding energy per nucleon is 5.6 MeV. It splits in two fragments 'B' and 'C' of mass numbers 105 and 115. The binding energy of nucleons in 'B' and 'C' is 6.4 MeV per nucleon. The energy Q released per fission will be :"),
  opts("0.8 MeV", "275 MeV", "220 MeV", "176 MeV"),
  ["D"],
  p(r"\(A^{220} \longrightarrow B^{105} + C^{115}\)",
    r"Binding energy per nucleon: A = 5.6, B = 6.4, C = 6.4 (MeV)",
    r"\(Q = 6.4 \times (105 + 115) - 220 \times 5.6 = 176\) MeV"))

at(10)

q(16, "Electromagnetic Waves",
  p("A baseband signal of 3.5 MHz frequency is modulated with a carrier signal of 3.5 GHz frequency using amplitude modulation method. What should be the minimum size of antenna required to transmit the modulated signal ?"),
  opts("42.8 m", "42.8 mm", "21.4 mm", "21.4 m"),
  ["C"],
  p(r"\(\lambda = \dfrac{c}{f_c} = \dfrac{3 \times 10^{8}}{3.5 \times 10^{9}}\) m",
    r"\(h \approx \dfrac{\lambda}{4} = \dfrac{3}{3.5 \times 10} \times \dfrac{1}{4}\) m \(= \dfrac{3000}{35 \times 4} = 21.4\) mm"))

q(17, "Thermodynamics",
  p(r"A Carnot engine whose heat sinks at \(27^\circ\)C, has an efficiency of 25%. By how many degrees should the temperature of the source be changed to increase the efficiency by 100% of the original efficiency ?"),
  opts(r"Increases by \(18^\circ\)C", r"Increases by \(200^\circ\)C", r"Increases by \(120^\circ\)C", r"Increases by \(73^\circ\)C"),
  ["B"],
  p(r"\(\eta = 1 - T_2/T_1\)",
    r"\(0.25 = 1 - \dfrac{T_2}{T_1}\) \(\quad T_2 = 300\) K (sink)",
    r"\(\dfrac{1}{4} = 1 - \dfrac{300}{T_1}\)",
    r"\(T_1 = 400\) K",
    r"Efficiency increased by 100%, so new efficiency \(\eta = 50\%\)",
    r"\(0.5 = 1 - \dfrac{300}{T_1'}\)",
    r"\(\dfrac{300}{T_1'} = 0.5\)",
    r"\(T_1' = 600\)",
    "So change in temperature = 600 &minus; 400 = 200 K"))

at(11)

q(18, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor is formed by two plates each of area \(30\pi\ \mathrm{cm^2}\) separated by 1 mm. A material of dielectric strength \(3.6 \times 10^{7}\ \mathrm{Vm^{-1}}\) is filled between the plates. If the maximum charge that can be stored on the capacitor without causing any dielectric breakdown is \(7 \times 10^{-6}\) C, the value of dielectric constant of the material is :",
    r"[Use \(\dfrac{1}{4\pi\varepsilon_0} = 9 \times 10^{9}\ \mathrm{Nm^2C^{-2}}\)]"),
  opts("1.66", "1.75", "2.25", "2.33"),
  ["D"],
  p(r"A, d, E = Given",
    r"\(K = ?\)",
    r"\(q = CV\)",
    r"\(q = \dfrac{KA\varepsilon_0}{d} \times E \times d\)",
    r"\(K = \dfrac{q \times d}{A\varepsilon_0 E \times d}\)",
    r"\(= \dfrac{7 \times 10^{-6} \times 10^{3}}{30\pi \times 10^{-4} \times 3.6 \times 10^{7} \times 8.85 \times 10^{-12}}\)",
    r"\(= \dfrac{10^{3} \times 7}{30\pi \times 3.6 \times 8.85} = 2.33\)"))

q(19, "Moving Charges and Magnetism",
  p(r"The magnetic field at the centre of a circular coil of radius r, due to current I flowing through it, is B. The magnetic field at a point along the axis at a distance \(\dfrac{r}{2}\) from the centre is :"),
  opts(r"\(B/2\)", r"\(2B\)", r"\(\left(\dfrac{2}{\sqrt{5}}\right)^3 B\)", r"\(\left(\dfrac{2}{\sqrt{3}}\right)^3 B\)"),
  ["C"],
  p(img(19, 12, (170, 117, 420, 270), "a circular loop carrying current I seen edge-on, with its axis drawn through the centre; the field B at the centre and the point on the axis at distance x from the centre are marked"),
    r"Magnetic field on the axis of the loop : \(B = \dfrac{\mu_0 NIR^2}{2(R^2 + x^2)^{3/2}}\)",
    r"\(x = R/2\)",
    r"\(B = \dfrac{\mu_0}{2}\dfrac{IR^2}{\left(\dfrac{R^2}{4} + R^2\right)^{3/2}}\)",
    r"\(B = \dfrac{\mu_0 IR^2}{2\left(\dfrac{5}{4}R^2\right)^{3/2}} = \dfrac{\mu_0 IR^2}{2R^3\left(\dfrac{5}{4}\right)^{3/2}}\)",
    r"\(B = \dfrac{\mu_0 I}{2R\left(\dfrac{5}{4}\right)^{3/2}} = \dfrac{B_0}{\left(\dfrac{5}{4}\right)^{3/2}} = \dfrac{8B_0}{5\sqrt{5}}\)"))

at(12)

q(20, "Thermal Properties of Matter",
  p(r"Two metallic blocks \(M_1\) and \(M_2\) of same area of cross-section are connected to each other (as shown in figure). If the thermal conductivity of \(M_2\) is K then the thermal conductivity of \(M_1\) will be :",
    "[Assume steady state heat conduction]",
    img(20, 12, (185, 855, 575, 960), "two metallic blocks M1 (16 cm long, left end at 100 degrees C) and M2 (8 cm long, right end at 0 degrees C) joined end to end; the junction is at 80 degrees C")),
  opts("10 K", "8 K", "12.5 K", "2 K"),
  ["B"],
  p(r"\(H_1 = H_2 = KA\dfrac{80}{8}\)",
    r"\(K_1 \propto \dfrac{20}{16} = K \times \dfrac{80}{8}\)",
    r"\(K_1 = 8K\)"))

at(13)

q(21, "Kinetic Theory",
  p(r"0.056 kg of Nitrogen is enclosed in a vessel at a temperature of \(127^\circ\)C. The amount of heat required to double the speed of its molecules is __________ k cal.",
    r"(Take \(R = 2\) cal \(\mathrm{mole^{-1}K^{-1}}\))"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(M_{N_2} = 28\)",
    r"\(V = C\)",
    r"\(T_2 = 4T_1\)",
    r"\(\Delta Q = ?\)",
    r"\(\Delta Q = nC_v\Delta T\)",
    r"\(= \dfrac{56}{28} \times \dfrac{5}{2} \times R \times 3T_1\)",
    r"\(= 5 \times 2 \times 3 \times 400\)",
    r"\(= 12000\) cal",
    r"\(= 12\) kcal"))

q(22, "Ray Optics and Optical Instruments",
  p(r"Two identical thin biconvex lenses of focal length 15 cm and refractive index 1.5 are in contact with each other. The space between the lenses is filled with a liquid of refractive index 1.25. The focal length of the combination is __________ cm."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(f = 15\) cm",
    img(22, 13, (165, 825, 290, 1025), "two identical thin biconvex lenses in contact; the space between them is filled with a liquid of refractive index 1.25"),
    r"\(\mu = 1.5\) ; \(\dfrac{1}{15} = (1.5 - 1) \times \dfrac{2}{R}\)",
    r"\(R = 15\) cm",
    r"\(\dfrac{1}{f_2} = (1.25 - 1) \times -\dfrac{2}{15} = \dfrac{1}{4} \times \dfrac{-2}{15} = -\dfrac{1}{30}\)",
    r"\(f_2 = -30\)",
    r"\(\dfrac{1}{F} = \dfrac{1}{15} \times 2 + \dfrac{-1}{30} = \dfrac{4 - 1}{30}\)",
    r"\(F = 10\)"))

at(14)

q(23, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A transistor is used in common-emitter mode in an amplifier circuit. When a signal of 10 mV is added to the base-emitter voltage, the base current changes by 10 \(\mu\)A and the collector current changes by 1.5 mA. The load resistance is 5 k\(\Omega\). The voltage gain of the transistor will be __________."),
  [],
  {"value": 750, "tolerance": 0},
  p(r"\(V_1 = 10\) mV",
    r"\(\Delta I_B = 10\ \mu\)A",
    r"\(\Delta I_C = 1.5\) mA",
    r"\(R_2 = 5\) k\(\Omega\)",
    r"\(V_G = ?\)",
    r"\(V_1 = I_B \times R_1\)",
    r"\(R_1 = \dfrac{10 \times 10^{-3}}{10 \times 10^{-6}}\)",
    r"\(R_1 = 1\) k\(\Omega\)",
    r"\(V_G = \dfrac{R_2}{R_1} \times \beta\)",
    r"\(= \dfrac{5}{1} \times \dfrac{1.5 \times 10^{-3}}{10 \times 10^{-6}}\)",
    r"\(= \dfrac{1.5}{2} \times 1000 = 1.5 \times 500\)",
    r"\(= \dfrac{3}{2} \times 500 = 750.\)"),
  note="The printed working first writes 'R2 = 15 kΩ' but then uses R2/R1 = 5/1, i.e. the 5 kΩ load resistance of the question; written here as 5 kΩ.")

q(24, "Alternating Current",
  p(r"As shown in the figure an inductor of inductance 200 mH is connected to an AC source of emf 220 V and frequency 50 Hz. The instantaneous voltage of the source is 0 V when the peak value of current is \(\dfrac{\sqrt{a}}{\pi}\) A. The value of a is __________.",
    img(24, 14, (185, 1105, 365, 1210), "an inductor L = 200 mH connected across an AC source in a simple loop")),
  [],
  {"value": 242, "tolerance": 0},
  p(r"\(L = 200\) mH",
    r"220 V, 50 Hz",
    r"\(V_D = 0\) V, \(a = ?\)",
    r"\(i_0 = \dfrac{\sqrt{a}}{\pi}\) A",
    r"\(V = i \times L\omega\)",
    r"\(220 = i \times \omega L\)",
    r"\(i = \dfrac{220}{2\pi \times 50 \times 200 \times 10^{-3}} = \dfrac{220 \times 10^{3} \times 10^{-4}}{\pi \times 2} = \dfrac{11}{\pi}\)",
    r"\(I_{peak} = \sqrt{2}\,i = \sqrt{2} \times \dfrac{11}{\pi} = \dfrac{\sqrt{242}}{\pi}\)",
    r"\(i_0 = i\sqrt{2}\)",
    r"\(= \dfrac{11}{\pi}\sqrt{2} = \dfrac{\sqrt{242}}{\pi}\)",
    r"\(a = 242\)"))

at(15)

q(25, "Wave Optics",
  p(r"Sodium light of wavelengths 650 nm and 655 nm is used to study diffraction at a single slit of aperture 0.5 mm. The distance between the slit and the screen is 2.0 m. The separation between the positions of the first maxima of diffraction pattern obtained in the two cases is __________ \(\times 10^{-5}\) m."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(a = 0.5\) mm",
    r"\(D = 2\) m",
    r"\(b\sin\theta = (2n + 1)\dfrac{\lambda}{2}\)",
    r"\(n = 1 \Rightarrow B_1\)",
    r"\(\sin\theta = \dfrac{3\lambda}{2b} = \dfrac{Y}{D}\)",
    r"\(Y = \dfrac{3\lambda D}{2b}\)",
    r"\(d = \dfrac{3D}{2b}(\lambda_2 - \lambda_1)\)",
    r"\(= \dfrac{3 \times 2}{2 \times 0.5 \times 10^{-3}} \times 5 \times 10^{-9}\) m \(= 30 \times 10^{-6}\) m \(= 3 \times 10^{-5}\) m"))

q(26, "Dual Nature of Radiation and Matter",
  p(r"When light of frequency twice the threshold frequency is incident on the metal plate, the maximum velocity of emitted electron is \(v_1\). When the frequency of incident radiation is increased to five times the threshold value, the maximum velocity of emitted electron becomes \(v_2\). If \(v_2 = x\,v_1\), the value of \(x\) will be __________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\dfrac{1}{2}mv_1^2 = h(2\nu_{th}) - h(\nu_{th})\)......(1)  \(\dfrac{1}{2}mv_2^2 = h(5\nu_{th}) - h(\nu_{th})\)......(2)",
    r"From (2)/(1)",
    r"\(\left(\dfrac{V_2}{V_1}\right)^2 = \dfrac{4}{1}\)",
    r"\(\left(\dfrac{V_2}{V_1}\right) = 2\)"))

at(16)

q(27, "Motion in a Straight Line",
  p("From the top of a tower, a ball is thrown vertically upward which reaches the ground in 6 s. A second ball thrown vertically downward from the same position with the same speed reaches the ground in 1.5 s. A third ball released, from the rest from the same location, will reach the ground in __________ s."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(+h = -u \times 6 + \dfrac{1}{2} g \times 6^2\) ............ (1)",
    r"\(+h = u \times 1.5 + \dfrac{1}{2} g\,(1.5)^2\) ............ (2)",
    r"\(h = \dfrac{1}{2} g \times t^2\) ............ (3)",
    r"After solving \(t = \sqrt{t_1 t_2} = 3\) Sec."))

q(28, "Work, Energy and Power",
  p(r"A ball of mass 100 g is dropped from a height \(h = 10\) cm on a platform fixed at the top of a vertical spring (as shown in figure). The ball stays on the platform and the platform is depressed by a distance \(\dfrac{h}{2}\). The spring constant is __________ \(\mathrm{Nm^{-1}}\).",
    r"(Use \(g = 10\ \mathrm{ms^{-2}}\))",
    img(28, 16, (185, 1020, 360, 1210), "a ball above a platform fixed on top of a vertical spring standing on the ground; the height h between the ball and the platform is marked")),
  [],
  {"value": 120, "tolerance": 0},
  p(r"\(mg\left(h + \dfrac{h}{2}\right) = \dfrac{1}{2}kx^2\)",
    r"\(mg \times \dfrac{3h}{2} = \dfrac{1}{2}kx^2\)",
    r"\(x = \dfrac{h}{2} = \dfrac{0.1}{2}\)",
    r"\(K = \dfrac{3mgh}{x^2}\)",
    r"\(= \dfrac{3 \times 0.1 \times 10 \times 0.1 \times 4}{(0.1)^2} = 120\)"))

at(17)

q(29, "Current Electricity",
  p("In a potentiometer arrangement, a cell gives a balancing point at 75 cm length of wire. This cell is now replaced by another cell of unknown emf. If the ratio of the emf's of two cells respectively is 3 : 2, the difference in the balancing length of the potentiometer wire in above two cases will be __________ cm."),
  [],
  {"value": 25, "tolerance": 0},
  p(img(29, 17, (210, 500, 530, 745), "potentiometer circuit: a driver battery connected across the potentiometer wire, and a cell E in series with a galvanometer G connected to the sliding contact on the wire"),
    r"\(E_1 = K \times 75\)",
    r"\(E_2 = K \times x\)",
    r"\(\dfrac{E_1}{E_2} = \dfrac{3}{2} = \dfrac{75}{x} \Rightarrow x = 50\) cm",
    "Difference = 75 &minus; 50 = 25 cm"))

q(30, "System of Particles and Rotational Motion",
  p(r"A metre scale is balanced on a knife edge at its centre. When two coins, each of mass 10 g are put one on the top of the other at the 10.0 cm mark the scale is found to be balanced at 40.0 cm mark. The mass of the metre scale is found to be \(x \times 10^{-2}\) kg. The value of x is __________."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(m = 10\) gm",
    img(30, 17, (205, 1150, 475, 1215), "a metre scale with two coins at the 10 cm mark, balanced on a knife edge at the 40 cm mark"),
    r"\(2 \times 10 \times 30 = m_1 \times 10\)",
    r"\(M_1 = 60\) gm",
    r"\(= 60 \times 10^{-3}\) kg \(= 6 \times 10^{-2}\) kg",
    r"\(= 6\) Ans"))

paper.save()
