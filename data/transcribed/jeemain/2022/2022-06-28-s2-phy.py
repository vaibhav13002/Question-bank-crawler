"""28 Jun 2022 Shift 2, Physics (Q1-Q30 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-28-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"Velocity (\(v\)) and acceleration (a) in two systems of units 1 and 2 are related as \(v_2 = \frac{n}{m^2}v_1\) and \(a_2 = \frac{a_1}{mn}\) respectively. Here m and n are constants. The relations for distance and time in two systems respectively are :"),
  opts(r"\(\frac{n^3}{m^3}L_1 = L_2\) and \(\frac{n^2}{m}T_1 = T_2\)",
       r"\(L_1 = \frac{n^4}{m^2}L_2\) and \(T_1 = \frac{n^2}{m}T_2\)",
       r"\(L_1 = \frac{n^2}{m}L_2\) and \(T_1 = \frac{n^4}{m^2}T_2\)",
       r"\(\frac{n^2}{m}L_1 = L_2\) and \(\frac{n^4}{m^2}T_1 = T_2\)"),
  ["A"],
  p(r"\(\frac{v_1}{v_2} = \frac{a_1t_1}{a_2t_2}\)",
    r"\(\frac{v_1}{v_2} = \frac{m^2}{n}\)",
    r"\(\frac{a_1}{a_2} = mn\)",
    r"\(\frac{m^2}{n} = mn\frac{t_1}{t_2}\)",
    r"\(T_2 = \frac{n^2}{m}T_1\)"))

at(3)

q(2, "System of Particles and Rotational Motion",
  p(r"A ball is spun with angular acceleration \(\alpha = 6t^2 - 2t\) where t is in second and \(\alpha\) is in \(\mathrm{rads^{-2}}\). At t = 0, the ball has angular velocity of 10 \(\mathrm{rads^{-1}}\) and angular position of 4 rad. The most appropriate expression for the angular position of the ball is :"),
  opts(r"\(\frac{3}{2}t^4 - t^2 + 10t\)",
       r"\(\frac{t^4}{2} - \frac{t^3}{3} + 10t + 4\)",
       r"\(\frac{2t^4}{3} - \frac{t^3}{6} + 10t + 12\)",
       r"\(2t^4 - \frac{t^3}{2} + 5t + 4\)"),
  ["B"],
  p(r"\(\alpha = 6t^2 - 2t\)",
    r"\(\frac{d\omega}{dt} = 6t^2 - 2t\)",
    r"\(\int_{10}^{\omega} d\omega = \int_0^t (6t^2 - 2t)\,dt\)",
    r"\(\omega - 10 = 2t^3 - t^2\)",
    r"\(\frac{d\theta}{dt} = 10 + 2t^3 - t^2\)",
    r"\(\int_4^{\theta} d\theta = \int_0^t (10 + 2t^3 - t^2)\,dt\)",
    r"\(\theta - 4 = 10t + \frac{t^4}{2} - \frac{t^3}{3}\)",
    r"\(\theta = \frac{t^4}{2} - \frac{t^3}{3} + 10t + 4\)"))

at(4)

q(3, "Work, Energy and Power",
  p(r"A block of mass 2 kg moving on a horizontal surface with speed of 4 \(\mathrm{ms^{-1}}\) enters a rough surface ranging from x = 0.5 m to x = 1.5 m. The retarding force in this range of rough surface is related to distance by \(F = -kx\) where k = 12 \(\mathrm{Nm^{-1}}\). The speed of the block as it just crosses the rough surface will be :"),
  opts("zero", r"1.5 \(\mathrm{ms^{-1}}\)", r"2.0 \(\mathrm{ms^{-1}}\)", r"2.5 \(\mathrm{ms^{-1}}\)"),
  ["C"],
  p(r"\(F = -kx\)",
    r"\(k = 12\ \mathrm{Nm^{-1}}\)",
    r"\(a = 6x\)",
    r"\(v\frac{dv}{dx} = -6x\)",
    r"\(\int_4^v v\,dv = \int_{0.5}^{1.5} -3x\,dx\)",
    r"\(\frac{v^2 - 16}{2} = \frac{6}{2}[2.25 - 0.25]\)",
    r"\(v^2 = -12 + 16\)",
    r"\(v = \sqrt{4}\)",
    r"\(v = 2\) m/s"),
  note="The printed working drops a minus sign and a factor 2 in the integral (it should be \\(-6x\\,dx\\), giving \\(\\frac{v^2-16}{2} = -\\frac{6}{2}[2.25-0.25]\\)); the result v = 2 m/s is correct.")

at(5)

q(4, "System of Particles and Rotational Motion",
  p(r"A \(\sqrt{34}\) m long ladder weighing 10 kg leans on a frictionless wall. Its feet rest on the floor 3 m away from the wall as shown in the figure. If \(F_f\) and \(F_w\) are the reaction forces of the floor and the wall, then ratio of \(F_w/F_f\) will be :",
    r"(Use g = 10 m/s<sup>2</sup>.)",
    img(4, 5, (185, 262, 350, 470), "a ladder of length root 34 m leaning against a vertical wall on the right, its foot on the floor 3 m from the wall")),
  opts(r"\(\frac{6}{\sqrt{110}}\)", r"\(\frac{3}{\sqrt{113}}\)", r"\(\frac{3}{\sqrt{109}}\)", r"\(\frac{2}{\sqrt{109}}\)"),
  ["C"],
  p(img(4, 5, (240, 825, 510, 1045), "free-body diagram of the ladder: wall reaction N1 horizontal at the top, floor reaction N2 upward and friction f2 towards the wall at the foot, weight mg downward at the middle; wall height 5 and base 3"),
    r"\(N_1 = f_2,\ N_2 = mg\)",
    r"\(N_1 \times 5 = mg \times \frac{3}{2} \Rightarrow N_1 = \frac{3}{10}mg\)",
    r"\(R_1 = N_1 = \frac{3}{10}mg,\ R_2 = \sqrt{N_2^2 + f_2^2} = \frac{\sqrt{109}}{10}mg\)",
    r"\(\frac{R_1}{R_2} = \frac{3}{\sqrt{109}} = \frac{F_w}{F_f} = \frac{3}{\sqrt{109}}\)"))

at(6)

q(5, "Work, Energy and Power",
  p(r"Water falls from a 40 m high dam at the rate of \(9 \times 10^4\) kg per hour. Fifty percentage of gravitational potential energy can be converted into electrical energy. Using this hydro electric energy number of 100 W lamps, that can be lit, is :",
    r"(Take g = 10 \(\mathrm{ms^{-2}}\))"),
  opts("25", "50", "100", "18"),
  ["B"],
  p(r"\(\frac{40 \times 9 \times 10^4}{1\,\mathrm{hr}}\,g \times \frac{50}{100} = \frac{40 \times 9 \times 10^4}{3600} \times 10 \times \frac{50}{100} = 100N\)",
    r"\(N = 50\)"))

q(6, "Gravitation",
  p(r"Two objects of equal masses placed at certain distance from each other attracts each other with a force of F. If one-third mass of one object is transferred to the other object, then the new force will be :"),
  opts(r"\(\frac{2}{9}F\)", r"\(\frac{16}{9}F\)", r"\(\frac{8}{9}F\)", "F"),
  ["C"],
  p(r"\(F = \frac{Gmm}{d^2}\)",
    r"\(F' = \frac{G\frac{2m}{3} \times \frac{4}{3}m}{d^2} = \frac{8}{9}\frac{Gmm}{d^2}\)",
    r"\(\frac{F'}{F} = \frac{8}{9}\)",
    r"\(F' = \frac{8}{9}F\)"))

at(7)

q(7, "Mechanical Properties of Fluids",
  p(r"A water drop of radius 1 \(\mu\)m falls in a situation where the effect of buoyant force is negligible. Co-efficient of viscosity of air is \(1.8 \times 10^{-5}\ \mathrm{Nsm^{-2}}\) and its density is negligible as compared to that of water \(10^6\ \mathrm{gm^{-3}}\). Terminal velocity of the water drop is :",
    r"(Take acceleration due to gravity = 10 \(\mathrm{ms^{-2}}\))"),
  opts(r"\(145.4 \times 10^{-6}\ \mathrm{ms^{-1}}\)", r"\(118.0 \times 10^{-6}\ \mathrm{ms^{-1}}\)",
       r"\(132.6 \times 10^{-6}\ \mathrm{ms^{-1}}\)", r"\(123.4 \times 10^{-6}\ \mathrm{ms^{-1}}\)"),
  ["D"],
  p(r"\(\frac{4}{3}\pi r^3 \rho g = 6\pi\eta r V\)",
    r"\(\frac{4}{3 \times 6}r^2\frac{\rho g}{\eta} = v\)",
    r"\(\frac{4}{3} \times \frac{10^{-12} \times 10^3 \times 10}{1.8 \times 10^{-5} \times 6}\)",
    r"\(v = 123.4 \times 10^{-6}\) m/s"))

q(8, "Thermodynamics",
  p(r"A sample of an ideal gas is taken through the cyclic process ABCA as shown in figure. It absorbs, 40 J of heat during the part AB, no heat during BC and rejects 60 J of heat during CA. A work of 50 J is done on the gas during the part BC. The internal energy of the gas at A is 1560 J. The workdone by the gas during the part CA is :",
    img(8, 7, (190, 880, 370, 1070), "a P-V diagram of the cycle ABCA: A at the lower right, B directly above A, C at the lower left; arrows go A to B (up), B to C (down-left along the slanted line) and C to A (right, horizontal)")),
  opts("20 J", "30 J", r"\(-30\) J", r"\(-60\) J"),
  ["B"],
  p(r"Internal energy at B point = 1600 + 50 = 1650",
    r"\(\Delta U\) in CA = 1560 \(-\) 1650 = \(-90\)",
    r"\(\Delta Q\) in CA = \(-60\) J",
    r"Work done \(\Delta W = \Delta Q - \Delta U = -60 - (-90) = 30\)"),
  note="The printed working calls 1650 J the internal energy \"at B\"; it is the internal energy at C (A to B adds 40 J at constant volume, B to C adds 50 J of work on the gas). The result 30 J is unchanged.")

at(8)

q(9, "Kinetic Theory",
  p(r"What will be the effect on the root mean square velocity of oxygen molecules if the temperature is doubled and oxygen molecule dissociates into atomic oxygen ?"),
  opts("The velocity of atomic oxygen remains same", "The velocity of atomic oxygen doubles",
       "The velocity of atomic oxygen becomes half", "The velocity of atomic oxygen becomes four times"),
  ["B"],
  None)

q(10, "Electric Charges and Fields",
  p(r"Two point charges A and B of magnitude \(+8 \times 10^{-6}\) C and \(-8 \times 10^{-6}\) C respectively are placed at a distance d apart. The electric field at the middle point O between the charges is \(6.4 \times 10^4\ \mathrm{NC^{-1}}\). The distance 'd' between the point charges A and B is :"),
  opts("2.0 m", "3.0 m", "1.0 m", "4.0 m"),
  ["B"],
  p(r"E at mid point",
    r"\(E = \frac{2kq}{d^2/4}\); \(6.4 \times 10^4 = \frac{8kq}{d^2}\)",
    r"\(d^2 = \frac{8 \times k \times 8 \times 10^{-6}}{6.4 \times 10^4} = \frac{8 \times 9 \times 10^9 \times 8 \times 10^{-6}}{6.4 \times 10^4} = 3\) m"),
  note="The printed working ends with \\(d^2 = 3\\) m; the value is \\(d^2 = 9\\ \\mathrm{m^2}\\), so d = 3 m, which is option B.")

q(11, "Current Electricity",
  p(r"Resistance of the wire is measured as 2 \(\Omega\) and 3 \(\Omega\) at 10&deg;C and 30&deg;C respectively. Temperature co-efficient of resistance of the material of the wire is :"),
  opts(r"0.033 \(\mathrm{^\circ C^{-1}}\)", r"\(-0.033\ \mathrm{^\circ C^{-1}}\)", r"0.011 \(\mathrm{^\circ C^{-1}}\)", r"0.055 \(\mathrm{^\circ C^{-1}}\)"),
  ["A"],
  p(r"\(R = R_0(1 + \alpha\Delta T)\)",
    r"\(2 = R_0(1 + 10\alpha)\)",
    r"\(3 = R_0(1 + 30\alpha)\)",
    r"\(1 = 30\alpha\)",
    r"\(\alpha = \frac{1}{30} = 0.033\)"))

at(9)

q(12, "Magnetism and Matter",
  p(r"The space inside a straight current carrying solenoid is filled with a magnetic material having magnetic susceptibility equal to \(1.2 \times 10^{-5}\). What is fractional increase in the magnetic field inside solenoid with respect to air as medium inside the solenoid ?"),
  opts(r"\(1.2 \times 10^{-5}\)", r"\(1.2 \times 10^{-3}\)", r"\(1.8 \times 10^{-3}\)", r"\(2.4 \times 10^{-5}\)"),
  ["A"],
  p(r"\(\chi = 1.2 \times 10^{-5}\)",
    r"\(\mu_r = \chi - 1\)",
    r"\(B = \mu ni\)",
    r"\(= \mu_r\mu_0 ni\)"),
  note="The printed working has \\(\\mu_r = \\chi - 1\\); it should be \\(\\mu_r = 1 + \\chi\\). The answer (fractional increase = \\(\\chi\\)) is unaffected.")

q(13, "Moving Charges and Magnetism",
  p(r"Two parallel, long wires are kept 0.20 m apart in vacuum, each carrying current of x A in the same direction. If the force of attraction per meter of each wire is \(2 \times 10^{-6}\) N, then the value of x is approximately :"),
  opts("1", "2.4", "1.4", "2"),
  ["C"],
  p(r"\(\frac{F}{\ell} = \frac{\mu_0 ii}{2\pi d}\)",
    r"\(2 \times 10^{-6} = \frac{4\pi^2 \times 10^{-7} i^2}{2\pi \times 0.2}\)",
    r"\(i^2 = \sqrt{2} = 1.4\)"),
  note="The printed working has \\(i^2 = \\sqrt{2} = 1.4\\); it should be \\(i^2 = 2\\), so \\(i = \\sqrt{2} = 1.4\\) A. The answer is correct.")

at(10)

q(14, "Electromagnetic Induction",
  p(r"A coil is placed in a time varying magnetic field. If the number of turns in the coil were to be halved and the radius of wire doubled, the electrical power dissipated due to the current induced in the coil would be :",
    "(Assume the coil to be short circuited.)"),
  opts("Halved", "Quadrupled", "The same", "Doubled"),
  ["B"],
  p("Resistance of coil remains same if number of turn becomes half and radius is doubled.",
    r"\(E = \frac{Nd\phi}{dt} = -\frac{NAdB}{dt}\)",
    r"\(P = \frac{e^2}{R}\)",
    r"\(P \propto e^2 \propto N^2A^2 \propto N^2r^4\)",
    r"\((1/2)^2(2)^4 = 2^2 = 4\)"))

q(15, "Electromagnetic Waves",
  p(r"An EM wave propagating in x-direction has a wavelength of 8 mm. The electric field vibrating y-direction has maximum magnitude of 60 \(\mathrm{Vm^{-1}}\). Choose the correct equations for electric and magnetic fields if the EM wave is propagating in vacuum :"),
  opts(r"\(E_y = 60\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{j}\ \mathrm{Vm^{-1}}\)<br>\(B_z = 2\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{k}\ \mathrm{T}\)",
       r"\(E_y = 60\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{j}\ \mathrm{Vm^{-1}}\)<br>\(B_z = 2 \times 10^{-7}\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{k}\ \mathrm{T}\)",
       r"\(E_y = 2 \times 10^{-7}\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{j}\ \mathrm{Vm^{-1}}\)<br>\(B_z = 60\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{k}\ \mathrm{T}\)",
       r"\(E_y = 2 \times 10^{-7}\sin\left[\frac{\pi}{4} \times 10^4\,(x - 4 \times 10^8 t)\right]\hat{j}\ \mathrm{Vm^{-1}}\)<br>\(B_z = 60\sin\left[\frac{\pi}{4} \times 10^4\,(x - 4 \times 10^8 t)\right]\hat{k}\ \mathrm{T}\)"),
  ["B"],
  None)

at(11)

q(16, "Wave Optics",
  p(r"In young's double slit experiment performed using a monochromatic light of wavelength \(\lambda\), when a glass plate (\(\mu = 1.5\)) of thickness \(x\lambda\) is introduced in the path of the one of the interfering beams, the intensity at the position where the central maximum occurred previously remains unchanged. The value of \(x\) will be :"),
  opts("3", "2", "1.5", "0.5"),
  ["B"],
  p(r"\(\Delta x = (\mu - 1)t\)",
    r"\(= (1.5 - 1)x\lambda = n\lambda\)  \(n = 1\)",
    r"\(x\lambda = \frac{\lambda}{0.5}\); \(x = 2\)"))

q(17, "Dual Nature of Radiation and Matter",
  p(r"Let \(K_1\) and \(K_2\) be the maximum kinetic energies of photo-electrons emitted when two monochromatic beams of wavelength \(\lambda_1\) and \(\lambda_2\), respectively are incident on a metallic surface. If \(\lambda_1 = 3\lambda_2\) then :"),
  opts(r"\(K_1 > \frac{K_2}{3}\)", r"\(K_1 < \frac{K_2}{3}\)", r"\(K_1 = \frac{K_2}{3}\)", r"\(K_2 = \frac{K_1}{3}\)"),
  ["B"],
  p(r"\(K_1 = \frac{hc}{\lambda_1} - \phi\)",
    r"\(K_2 = \frac{hc}{\lambda_2} - \phi\)",
    r"\(\frac{K_1}{K_2} = \frac{\frac{hc}{3\lambda_2} - \phi}{\frac{hc}{\lambda_2} - \phi}\)",
    r"\(K_1 < \frac{K_2}{3}\)"))

at(12)

q(18, "Nuclei",
  p("Following statements related to radioactivity are given below :",
    r"(A) Radioactivity is a random and spontaneous process and is dependent on physical and chemical conditions.",
    r"(B) The number of un-decayed nuclei in the radioactive sample decays exponentially with time.",
    r"(C) Slope of the graph of \(\log_e\) (no. of undecayed nuclei) Vs. time represents the reciprocal of mean life time (\(\tau\)).",
    r"(D) Product of decay constant (\(\lambda\)) and half-life time (\(T_{1/2}\)) is not constant.",
    r"Choose the <b>most appropriate</b> answer from the options given below :"),
  opts("(A) and (B) only", "(B) and (D) only", "(B) and (C) only", "(C) and (D) only"),
  ["C"],
  None)

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the given circuit the input voltage \(V_{in}\) is shown in figure. The cut-in voltage of p-n junction diode (\(D_1\) or \(D_2\)) is 0.6 V. Which of the following output voltage (\(V_o\)) waveform across the diode is <b>correct</b> ?",
    img(19, 12, (185, 715, 880, 860), "the input voltage Vin versus time, a sine wave with dashed lines at plus and minus 0.6 V, and the circuit: Vin in series with a resistor R, with diodes D1 and D2 connected in opposite directions in parallel, the output Vo taken across them")),
  opts(img(19, 12, (190, 885, 390, 990), "Vo versus time: a full sine wave, positive half then negative half"),
       img(19, 12, (190, 1000, 390, 1100), "Vo versus time: only the positive half of the sine wave, zero afterwards"),
       img(19, 12, (185, 1112, 390, 1228), "Vo versus time: a flat-topped waveform just above zero, about 0.6 V high, with small notches where the input crosses zero, marked 0.6 V"),
       img(19, 12, (190, 1235, 390, 1346), "Vo versus time: a clipped waveform that rises to plus 0.6 V and falls to minus 0.6 V and is flat at those levels, marked 0.6 V on both sides")),
  ["D"],
  None)

at(13)

q(20, "Electromagnetic Waves",
  p(r"Amplitude modulated wave is represented by",
    r"\(V_{AM} = 10[1 + 0.4\cos(2\pi \times 10^4 t)]\cos(2\pi \times 10^7 t)\). The total bandwidth of the amplitude modulated wave is :"),
  opts("10 kHz", "20 MHz", "20 kHz", "10 MHz"),
  ["C"],
  p(r"\(f = \frac{\omega}{2\pi}\)",
    r"Band width = 2f"))

q(21, "Units and Measurement",
  p(r"A student in the laboratory measures thickness of a wire using screw gauge. The readings are 1.22 mm, 1.23 mm, 1.19 mm and 1.20 mm. The percentage error is \(\frac{x}{121}\%\). The value of \(x\) is ______."),
  [],
  {"value": 150, "tolerance": 0},
  p(r"\(X_{avg} = \frac{1.19 + 1.20 + 1.22 + 1.23}{4}\)",
    r"\(\Delta x = \frac{0.02 + 0.01 + 0.01 + 0.02}{4} = \frac{0.06}{4}\)",
    r"\(\Delta x = \frac{0.03}{2} \times \frac{100}{1.21}\)",
    r"\(\Delta x = \frac{150}{121}\)",
    r"\(X = 150\)"))

q(22, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"A zener of breakdown voltage \(V_Z = 8\) V and maximum zener current, \(I_{ZM} = 10\) mA is subjected to an input voltage \(V_i = 10\) V with series resistance R = 100 \(\Omega\). In the given circuit \(R_L\) represents the variable load resistance. The ratio of maximum and minimum value of \(R_L\) is ______.",
    img(22, 13, (480, 1185, 870, 1335), "a circuit with a 10 V source Vi, a 100 ohm series resistor R, and a zener diode (Vz = 8 V, IzM = 10 mA) in parallel with a variable load resistance RL")),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(R_L = \frac{8}{10} = 0.8\)",
    r"\(R_{max} = \frac{8}{20}\)",
    r"\(\frac{8}{10} \times \frac{20}{8} = 2\)"),
  note="The printed working labels the values loosely: 8/10 k\\(\\Omega\\) is the maximum load resistance and 8/20 k\\(\\Omega\\) the minimum; the ratio 2 is correct.")

at(14)

q(23, "Wave Optics",
  p(r"In a Young's double slit experiment, an angular width of the fringe is 0.35&deg; on a screen placed at 2 m away for particular wavelength of 450 nm. The angular width of the fringe, when whole system is immersed in a medium of refractive index 7/5, is \(\frac{1}{\alpha}\). The value of \(\alpha\) is ______."),
  [],
  {"value": 4, "tolerance": 0},
  None)

q(24, "Alternating Current",
  p(r"In the given circuit, the magnitude of \(V_L\) and \(V_C\) are twice that of \(V_R\). Given that \(f = 50\) Hz, the inductance of the coil is \(\frac{1}{K\pi}\) mH. The value of K is ______.",
    img(24, 14, (190, 700, 560, 975), "a series circuit of a 220 V, 50 Hz source with a 5 ohm resistor (voltage VR), a capacitor C (voltage VC) and an inductor L (voltage VL)")),
  [],
  {"value": 0.01, "tolerance": 0.01},
  p(r"\(v = \sqrt{v_R^2 + (v_L - v_C)^2}\)",
    r"\(v_L = v_C = 2v_R\)",
    r"\(v_S = v_R = 220\) V",
    r"\(I_{rms} = \frac{220}{5} = 44\) A",
    r"\(X_L = \frac{440}{44} = 10\,\Omega\)",
    r"\(L = \frac{10}{100\pi} = \frac{1}{10\pi}\) H",
    r"\(\frac{1}{K\pi} \times 10^{-3} = \frac{1}{10\pi}\)",
    r"\(K = \frac{1}{100}\)",
    r"Alternate Solutions :",
    r"\(V_L = V_C = 2V_R\)",
    r"\(V_S = \sqrt{V_R^2 + (V_L - V_C)^2}\)",
    r"\(V_S = V_R = 220\)",
    r"\(I_{rms}(5) = 220\)",
    r"\(I_{rms} = 44\)",
    r"\(V_L = 2V_R\)",
    r"\(I_{rms}X_L = 440\)",
    r"\(X_L = \frac{440}{44} = 10\)",
    r"\(L = \frac{10}{100\pi} = \frac{1}{10\pi}\) H",
    r"\(\frac{1}{K\pi} = \frac{100}{\pi}\)",
    r"\(K = 0.01\)",
    r"Nearest integer zero."),
  key="Verified on review (NTA key as quoted by Resonance: 0; exact value 0.01)",
  note="With V_L = V_C = 2V_R the source voltage equals V_R = 220 V, so I = 44 A, X_L = 10 Ω and L = 1/(10π) H = 100/π mH, giving K = 0.01 exactly; NTA's 0 is this rounded to the nearest integer. Entered as 0.01 with tolerance 0.01, so both 0 and 0.01 are accepted. Slips in the printed working ('Hz' for the unit of L, 10^3 for 10^-3, I_rms = 444) have been corrected.")

at(15)

q(25, "Current Electricity",
  p(r"All resistances in figure are 1 \(\Omega\) each. The value of current 'I' is \(\frac{a}{5}\) A. The value of a is ______.",
    img(25, 15, (190, 760, 700, 1065), "a 3 V battery with current I leaving its positive terminal through a 1 ohm resistor into a network of 1 ohm resistors arranged in a binary tree: one branch splits into two, each of which splits again, ending in eight resistors whose far ends all join at one point, which returns to the battery by a wire")),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(R_{eq} = \frac{15}{8}\)",
    r"\(i = \frac{3}{\frac{15}{8}} = \frac{8}{5}\) A"))

at(16)

q(26, "Electrostatic Potential and Capacitance",
  p(r"A capacitor \(C_1\) of capacitance 5 \(\mu\)F is charged to a potential of 30 V using a battery. The battery is then removed and the charged capacitor is connected to an uncharged capacitor \(C_2\) of capacitance 10 \(\mu\)F as shown in figure. When the switch is closed charge flows between the capacitors. At equilibrium, the charge on the capacitor \(C_2\) is ______ \(\mu\)C.",
    img(26, 16, (180, 250, 500, 470), "a switch at the top of a loop joining capacitor C1 (5 microfarad) on the left and capacitor C2 (10 microfarad) on the right")),
  [],
  {"value": 100, "tolerance": 0},
  p(r"\(V = \frac{C_1V_1 + C_2V_2}{C_1 + C_2}\)",
    r"\(= \frac{5 \times 30 + 0}{5 + 10} = 10\)",
    r"\(Q_2 = C_2V = 10 \times 10 = 100\,\mu\)C"))

q(27, "Waves",
  p(r"A tunning fork of frequency 340 Hz resonates in the fundamental mode with an air column of length 125 cm in a cylindrical tube closed at one end. When water is slowly poured in it, the minimum height of water required for observing resonance once again is ______ cm.",
    r"(Velocity of sound in air is 340 \(\mathrm{ms^{-1}}\))"),
  [],
  {"value": 50, "tolerance": 0},
  p(img(27, 16, (190, 895, 500, 1120), "two closed tubes: on the left the air column with the three-quarter wavelength resonance pattern (25 cm, 50 cm, 50 cm from top); on the right the same tube partly filled with water over the lowest 50 cm, leaving the pattern of 25 cm and 50 cm")))

q(28, "Mechanical Properties of Fluids",
  p(r"A liquid of density 750 \(\mathrm{kgm^{-3}}\) flows smoothly through a horizontal pipe that tapers in cross-sectional area from \(A_1 = 1.2 \times 10^{-2}\ \mathrm{m^2}\) to \(A_2 = \frac{A_1}{2}\). The pressure difference between the wide and narrow sections of the pipe is 4500 Pa. The rate of flow of liquid is ______ \(\times 10^{-3}\ \mathrm{m^3s^{-1}}\)."),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\(P_1 + \frac{\rho v_1^2}{2} = P_2 + \frac{\rho v_2^2}{2}\)",
    r"\(P_1 - P_2 = \rho\left(\frac{v_2^2 - v_1^2}{2}\right)\)",
    r"\(4500 = 750\left(\frac{3v^2}{2}\right)\)",
    r"\(V = 24\)"))

at(17)

q(29, "System of Particles and Rotational Motion",
  p(r"A uniform disc with mass M = 4 kg and radius R = 10 cm is mounted on a fixed horizontal axle as shown in figure. A block with mass m = 2 kg hangs from a massless cord that is wrapped around the rim of the disc. During the fall of the block, the cord does not slip and there is no friction at the axle. The tension in the cord is ______ N.",
    r"(Take g = 10 \(\mathrm{ms^{-2}}\))",
    img(29, 17, (180, 505, 415, 712), "a disc of mass M mounted on a horizontal axle fixed to a wall at the left, with a cord wrapped round its rim and a block of mass m hanging from the cord")),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(\tau = I\alpha\)",
    r"\(= \frac{Mr^2}{2}\alpha\)",
    r"\(\alpha = \frac{T}{2r} = \frac{T}{2 \times 0.1} = 5T\)",
    r"\(2g - T = 2a = 2 \times 0.1 \times \alpha\)",
    r"\(20 - T = 0.2 \times 5T\)",
    r"\(20 = 2T\)",
    r"\(T = 10\) N"))

q(30, "Motion in a Straight Line",
  p(r"A car covers AB distance with first one-third at velocity \(v_1\ \mathrm{ms^{-1}}\), second one-third at \(v_2\ \mathrm{ms^{-1}}\) and last one-third at \(v_3\ \mathrm{ms^{-1}}\). If \(v_3 = 3v_1\), \(v_2 = 2v_1\) and \(v_1 = 11\ \mathrm{ms^{-1}}\) then the average velocity of the car is ______ \(\mathrm{ms^{-1}}\).",
    img(30, 17, (185, 1090, 500, 1155), "a straight line from A to B divided into three equal parts, traversed at velocities v1, v2 and v3")),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(V_{avg} = \frac{3d}{\frac{d}{11} + \frac{d}{22} + \frac{d}{33}} = \frac{3}{\frac{6 + 3 + 2}{66}} = 18\) m/s"))

paper.save()
