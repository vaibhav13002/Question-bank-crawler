"""31 Jan 2024 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-31-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Gravitation",
  p(r"Four identical particles of mass m are kept at the four corners of a square. If the gravitational force exerted on one of the masses by the other masses is \(\left(\frac{2\sqrt{2} + 1}{32}\right)\frac{Gm^2}{L^2}\), the length of the sides of the square is"),
  opts("2L", "3L", "4L", r"\(\frac{L}{2}\)"),
  ["C"],
  p("Let a side length",
    r"Force on a mass \(= \frac{Gm^2}{a^2}\left(\sqrt{2} + \frac{1}{2}\right)\)",
    r"\(\therefore \left(\frac{2\sqrt{2} + 1}{32}\right)\frac{Gm^2}{L^2} = \frac{Gm^2}{a^2}\left(\sqrt{2} + \frac{1}{2}\right)\)",
    r"\(\Rightarrow a = 4L\)"))

q(2, "Electric Charges and Fields",
  p("Two charges q and 3q are separated by a distance ‘r’ in air. At a distance x from charge q, the resultant electric field is zero. The value of x is :"),
  opts(r"\(\frac{r}{3(1 + \sqrt{3})}\)", r"\(\frac{(1 + \sqrt{3})}{r}\)", r"\(\frac{r}{(1 + \sqrt{3})}\)", r"\(r(1 + \sqrt{3})\)"),
  ["C"],
  p(r"\(\frac{kq}{x^2} = k\frac{(3q)}{(r - x)^2}\)",
    r"\(\Rightarrow x = \frac{r}{(\sqrt{3} + 1)}\)"))

q(3, "Electromagnetic Waves",
  p(r"In a plane EM wave, the electric field oscillates sinusoidally at a frequency of \(5 \times 10^{10}\) Hz and an amplitude of 50 Vm<sup>–1</sup>. The total average energy density of the electromagnetic field of the wave is :",
    r"[Use \(\varepsilon_0 = 8.85 \times 10^{-12}\ \text{C}^2/\text{Nm}^2\)]"),
  opts(r"\(4.425 \times 10^{-8}\ \text{Jm}^{-3}\)", r"\(2.212 \times 10^{-8}\ \text{Jm}^{-3}\)",
       r"\(1.106 \times 10^{-8}\ \text{Jm}^{-3}\)", r"\(2.212 \times 10^{-10}\ \text{Jm}^{-3}\)"),
  ["C"],
  p(r"\(u = \frac{1}{2}\varepsilon_0 E^2\)",
    r"\(= \frac{1}{2} \times (8.85 \times 10^{-12}) \times (50)^2\)",
    r"\(= 1.106 \times 10^{-8}\ \text{Jm}^{-3}\)"))

at(2)

q(4, "Mechanical Properties of Fluids",
  p("A small steel ball is dropped into a long cylinder containing glycerine. Which one of the following is the correct representation of the velocity time graph for the transit of the ball?"),
  opts(img(4, 2, (225, 160, 360, 278), "v-t graph: straight line through the origin rising linearly"),
       img(4, 2, (470, 158, 605, 278), "v-t graph: curve rising from the origin and levelling off"),
       img(4, 2, (215, 280, 370, 398), "v-t graph: rises linearly then falls linearly to zero, a triangle"),
       img(4, 2, (470, 280, 630, 398), "v-t graph: constant velocity then decreasing linearly")),
  ["B"],
  p(r"\(a = \left(\frac{mg - v\rho g}{m}\right) - \left(\frac{6\pi\eta r}{m}\right)v\)",
    r"\(a = C_1 - C_2 v\)",
    r"\(\therefore \int_0^v \frac{dv}{C_1 - C_2 v} = \int_0^t dt\)",
    r"\(\Rightarrow v = \frac{C_1}{C_2}\left(1 - e^{-C_2 t}\right)\)",
    r"\(\therefore\) Exponentially growing graph is possible."))

q(5, "Dual Nature of Radiation and Matter",
  p(r"When a metal surface is illuminated by light of wavelength λ, the stopping potential is 8V. When the same surface is illuminated by light of wavelength 3λ, stopping potential is 2V. The threshold wavelength for this surface is:"),
  opts("3λ", "4.5λ", "9λ", "5λ"),
  ["C"],
  p(r"\(8\ \text{eV} = \frac{hc}{\lambda} - \phi_0\) ....(i)",
    r"\(2\ \text{eV} = \frac{hc}{3\lambda} - \phi_0\) ...(ii)",
    "From (i) & (ii)",
    r"\(\phi = \frac{1}{9}\frac{hc}{\lambda}\)",
    r"\(\therefore \lambda_0 = 9\lambda\)"))

q(6, "Motion in a Straight Line",
  p(r"The relation between time 't' and distance 'x' is \(t = \alpha x^2 + \beta x\), where α and β are constants. The relation between acceleration (a) and velocity (v) is:"),
  opts(r"\(a = -3\alpha v^2\)", r"\(a = -5\alpha v^5\)", r"\(a = -2\alpha v^3\)", r"\(a = -4\alpha v^4\)"),
  ["C"],
  p(r"\(\frac{1}{v} = \frac{dt}{dx} = 2\alpha x + \beta\)",
    r"Now, \(-\frac{1}{v^2}\frac{dv}{dt} = 2\alpha\frac{dx}{dt}\)",
    r"\(\Rightarrow -\frac{1}{v^2}a = 2\alpha v\)",
    r"\(\Rightarrow a = -2\alpha v^3\)"))

at(3)

q(7, "Units and Measurement",
  p(r"A force is represented by \(F = ax^2 + bt^{\frac{1}{2}}\)",
    r"Where x = distance and t = time. The dimensions of \(b^2/a\) are :"),
  opts(r"\([ML^3T^{-3}]\)", r"\([ML^2T^{-3}]\)", r"\([ML^{-1}T^{-1}]\)", r"\([MLT^{-2}]\)"),
  ["A"],
  p(r"\([a] = \left[\frac{F}{x^2}\right], [b] = \left[\frac{F}{\sqrt{t}}\right]\)",
    r"\(\therefore \left[\frac{b^2}{a}\right] = \left[\frac{Fx^2}{t}\right] = [ML^3T^{-3}]\)"))

q(8, "Kinetic Theory",
  p("The parameter that remains the same for molecules of all gases at a given temperature is :"),
  opts("momentum", "speed", "kinetic energy", "mass"),
  ["C"],
  p("K.E. is independent of the mass of the molecules."))

q(9, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Identify the logic operation performed by the given circuit.",
    img(9, 3, (455, 539, 775, 628), "inputs A and B each pass through a NOT gate, and the two outputs feed a NAND gate giving Y")),
  opts("NOR", "OR", "AND", "NAND"),
  ["B"],
  p("Truth table is",
    "<table><tr><th>A</th><th>B</th><th>Y</th></tr>"
    "<tr><td>0</td><td>0</td><td>0</td></tr>"
    "<tr><td>1</td><td>1</td><td>1</td></tr>"
    "<tr><td>0</td><td>1</td><td>1</td></tr>"
    "<tr><td>1</td><td>0</td><td>1</td></tr></table>",
    r"\(\therefore\) OR gate"))

q(10, "Ray Optics and Optical Instruments",
  p(r"The refractive index of a prism with apex angle A is \(\cot\frac{A}{2}\). The angle of minimum deviation is :"),
  opts(r"\(\delta_m = 180° - A\)", r"\(\delta_m = 180° - 2A\)", r"\(\delta_m = 180° - 4A\)", r"\(\delta_m = 180° - 3A\)"),
  ["B"],
  p(r"\(\therefore \mu = \frac{\sin\left(\frac{A + \delta_m}{2}\right)}{\sin\left(\frac{A}{2}\right)}\)",
    r"and \(\mu = \cot\left(\frac{A}{2}\right)\)",
    r"\(\therefore \delta_m = 180 - 2A\)"))

q(11, "Waves",
  p("The fundamental frequency of a closed organ pipe is equal to the first overtone frequency of an open organ pipe. If length of the open pipe is 60 cm, the length of the closed pipe will be:"),
  opts("30 cm", "45 cm", "15 cm", "60 cm"),
  ["C"],
  p(r"\(\frac{v}{4\ell_c} = 2\left(\frac{v}{2\ell_0}\right)\) and \(\ell_0 = 60\) cm",
    r"\(\ell_c = 15\) cm"))

at(4)

q(12, "Laws of Motion",
  p("A coin is placed on a disc. The coefficient of friction between the coin and the disc is μ. If the distance of the coin from the centre of the disc is r, the maximum angular velocity which can be given to the disc, so that the coin does not slip away, is:"),
  opts(r"\(\sqrt{\frac{\mu g}{r}}\)", r"\(\frac{\mu}{\sqrt{rg}}\)", r"\(\frac{\mu g}{r}\)", r"\(\sqrt{\frac{r}{\mu g}}\)"),
  ["A"],
  p(r"\(F_{\text{centripetal}} \le f_{\max}\)",
    r"\(m\omega^2 r \le \mu mg\)",
    r"\(\omega \le \sqrt{\frac{\mu g}{r}}\)"))

q(13, "Laws of Motion",
  p(r"An artillery piece of mass \(M_1\) fires a shell of mass \(M_2\) horizontally. Instantaneously after the firing, the ratio of kinetic energy of the artillery and that of the shell is:"),
  opts(r"\(\frac{M_2}{M_1}\)", r"\(\frac{M_2}{(M_1 + M_2)}\)", r"\(\frac{M_1}{M_2}\)", r"\(\frac{M_1}{(M_1 + M_2)}\)"),
  ["A"],
  p(r"\(\therefore P_1 = P_2\) and \(K.E = \frac{p^2}{2M}\)",
    r"\(\therefore \frac{K.E_1}{K.E_2} = \frac{M_2}{M_1}\)"))

q(14, "Laws of Motion",
  p(r"In the given arrangement of a doubly inclined plane two blocks M and m are placed. The blocks are connected by a light string passing over an ideal pulley as shown. The coefficient of friction between the surface of the plane and the blocks is 0.25. The value of m, for which M = 10 kg will move down with an acceleration of 2 m/s<sup>2</sup>, is: (take g = 10 m/s<sup>2</sup> and \(\tan 37° = \frac{3}{4}\))",
    img(14, 4, (470, 795, 760, 950), "doubly inclined plane with a pulley at the apex; block M on the 53° incline moving down, block m on the 37° incline, connected by a string over the pulley")),
  opts("6.5 kg", "9 kg", "4.5 kg", "2.25 kg"),
  ["C"],
  p(r"\(a = \frac{\text{Net pulling force}}{\text{Total mass}}\)",
    r"\(2 = \frac{Mg\sin 53° - \mu Mg\cos 53° - mg\sin 37° - \mu mg\cos 37°}{M + m}\)",
    r"\(20 + 2m = 65 - 6m - 2m\) \(\therefore m = 4.5\) kg"))

q(15, "Thermodynamics",
  p("The given figure represents two isobaric processes for the same mass of an ideal gas, then",
    img(15, 4, (530, 1170, 700, 1302), "V-T graph with two straight lines from origin O; the steeper line is labelled P2 and the less steep line P1")),
  opts(r"\(P_1 \gt P_2\)", r"\(P_1 = P_2\)", r"\(P_2 \ge P_1\)", r"\(P_2 \gt P_1\)"),
  ["A"],
  p("at same temperature",
    r"\(V_2 \gt V_1\) \(\therefore P_2 \lt P_1\)"))

at(5)

q(16, "Moving Charges and Magnetism",
  p(r"A rigid wire consists of a semicircular portion of radius R and two straight sections. The wire is partially immerged in a perpendicular magnetic field \(B = B_0\hat{k}\) as shown in figure. The magnetic force on the wire if it has a current i is:",
    img(16, 5, (465, 183, 760, 432), "U-shaped wire with semicircular top: current goes up the left straight section, round the semicircle and down the right section; the upper part lies in a region of field out of the page; axes x to the right, y up, z out of page")),
  opts(r"\(2iBR\hat{j}\)", r"\(-2iBR\hat{j}\)", r"\(iBR\hat{j}\)", r"\(-iBR\hat{j}\)"),
  ["B"],
  p(r"\(F = i\left(\int \vec{dl} \times \vec{B}\right)\)",
    r"\(\therefore \vec{F} = i(2R)B_0(-\hat{j})\)"))

q(17, "Electromagnetic Induction",
  p("A coil is placed perpendicular to a magnetic field of 5000 T. When the field is changed to 3000 T in 2 s, an induced emf of 22 V is produced in the coil. If the diameter of the coil is 0.02 m, then the number of turns in the coil is"),
  opts("35", "70", "7", "140"),
  ["B"],
  p(r"\(\varepsilon = \frac{\Delta\phi}{\Delta t} = \frac{N\Delta(BA)}{\Delta t}\)",
    r"\(22 = \frac{N\left(2000\left(\frac{22}{7} \cdot \frac{0.02^2}{4}\right)\right)}{2}\)",
    r"\(\Rightarrow N = 70\)"))

q(18, "Atoms",
  p("If the wavelength of the first member of Lyman series of hydrogen is λ. The wavelength of the second member will be"),
  opts(r"\(\frac{5}{27}\lambda\)", r"\(\frac{27}{5}\lambda\)", r"\(\frac{32}{27}\lambda\)", r"\(\frac{27}{32}\lambda\)"),
  ["D"],
  p(r"\(\frac{1}{\lambda} = R\left(\frac{1}{1^2} - \frac{1}{2^2}\right)\) .....(i)",
    r"Also \(\frac{1}{\lambda'} = R\left(\frac{1}{1^2} - \frac{1}{3^2}\right)\) ....(ii)",
    "from (i) and (ii)",
    r"\(\lambda' = \frac{27}{32}\lambda\)"))

q(19, "Current Electricity",
  p(r"Two conductors have the same resistances at 0°C but their temperature coefficients of resistance are \(\alpha_1\) and \(\alpha_2\). The respective temperature coefficients for their series and parallel combinations are:"),
  opts(r"\(\alpha_1 + \alpha_2, \frac{\alpha_1 + \alpha_2}{2}\)", r"\(\frac{\alpha_1 + \alpha_2}{2}, \alpha_1 + \alpha_2\)",
       r"\(\frac{\alpha_1 + \alpha_2}{2}, \frac{\alpha_1 + \alpha_2}{2}\)", r"\(\alpha_1 + \alpha_2, \frac{\alpha_1\alpha_2}{\alpha_1 + \alpha_2}\)"),
  ["C"],
  p("For series",
    r"\(R_{\text{series}} = 2R_0\left[1 + \left(\frac{\alpha_1 + \alpha_2}{2}\right)\Delta t\right]\)",
    r"\(\therefore \alpha_{\text{series}} = \frac{\alpha_1 + \alpha_2}{2}\)",
    "For parallel",
    r"\(-\frac{dR_p}{R_p^2} = -\frac{dR_1}{R_1^2} - \frac{dR_2}{R_2^2}\)",
    r"\(\frac{\alpha_p R_p dT}{R_p^2} = \frac{\alpha_1 R_0 dT}{R_0^2} + \frac{\alpha_2 R_0 dT}{R_0^2}\)",
    r"\(\Rightarrow \alpha_p = \frac{\alpha_1 + \alpha_2}{2}\)"))

at(6)

q(20, "Units and Measurement",
  p("If the percentage errors in measuring the length and the diameter of a wire are 0.1% each. The percentage error in measuring its resistance will be:"),
  opts("0.2%", "0.144%", "0.3%", "0.1%"),
  ["C"],
  p(r"\(\frac{\Delta R}{R} = \frac{\Delta\ell}{\ell} + \frac{2\Delta D}{D}\) \(\left(\because R = \frac{4\rho\ell}{\pi D^2}\right)\)",
    r"\(\Rightarrow \frac{\Delta R}{R} \times 100 = 0.1 + 2(0.1)\)",
    "= 0.3%"))

q(21, "Moving Charges and Magnetism",
  p(r"An electron moves through a uniform magnetic field \(\vec{B} = B_0\hat{i} + 2B_0\hat{j}\) T. At a particular instant of time, the velocity of electron is \(\vec{u} = 3\hat{i} + 5\hat{j}\) m/s. If the magnetic force acting on electron is \(\vec{F} = 5e\hat{k}\) N, where e is the charge of electron then the value of \(B_0\) is ________ T."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(\vec{F} = q(\vec{v} \times \vec{B})\)",
    r"\(\vec{v} \times \vec{B} = (3\hat{i} + 5\hat{j}) \times (B_0\hat{i} + 2B_0\hat{j}) = (6B_0 - 5B_0)\hat{k} = B_0\hat{k}\)",
    r"\(|\vec{F}| = eB_0 = 5e\)",
    r"\(\therefore B_0 = 5\) T (in magnitude)"),
  note="Solution corrected: source used 3B0 ĵ for the field (typo); v×B = B0 k̂, so |F| = eB0 = 5e gives B0 = 5 T (magnitude; the electron's negative charge would make it −5).")

q(22, "Nuclei",
  p(r"The mass defect in a particular reaction is 0.4 g. The amount of energy liberated is \(n \times 10^7\) kWh. Where n = ________.",
    r"(Speed of light \(= 3 \times 10^8\) m/s)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\Delta E = \Delta mc^2\)",
    r"\(n \times 10^7 \times 3.6 \times 10^6 = 0.4 \times 10^{-3} \times 9 \times 10^{16}\)",
    r"\(\Rightarrow n = 1\)"))

q(23, "Mechanical Properties of Solids",
  p(r"The depth below the surface of sea to which a rubber ball be taken so as to decrease its volume by 0.02% is ________ m.",
    r"(Take density of sea water = 10<sup>3</sup> kgm<sup>–3</sup>, Bulk modulus of rubber \(= 9 \times 10^8\) Nm<sup>–2</sup>, and g = 10 ms<sup>–2</sup>)"),
  [],
  {"value": 18, "tolerance": 0},
  p(r"\(\therefore B = \left|\frac{\Delta P}{\Delta V/V}\right|\)",
    r"\(\therefore \Delta P = \rho gh = \frac{B\Delta V}{V}\)",
    r"\(h = \frac{B}{\rho g}\left(\frac{\Delta V}{V}\right)\)",
    r"\(= \frac{9 \times 10^8}{10^3 \times 10}(0.02 \times 10^{-2})\)",
    "= 18 m"))

at(7)

q(24, "Motion in a Straight Line",
  p(r"A body starts falling freely from height H hits an inclined plane in its path at height h. As a result of this perfectly elastic impact, the direction of the velocity of the body becomes horizontal. The value of \(\frac{H}{h}\) for which the body will take the maximum time to reach the ground is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\sqrt{\frac{2(H - h)}{g}} + \sqrt{\frac{2h}{g}} = T\)",
    r"for T \(\rightarrow\) maximum",
    r"\(\frac{dT}{dh} = 0\)",
    r"\(\Rightarrow \frac{1}{2\sqrt{(H - h)}}(-1) + \frac{1}{2\sqrt{h}}(1) = 0\)",
    r"\(\Rightarrow h = \frac{H}{2}\)",
    r"\(\Rightarrow \frac{H}{h} = 2\)"))

q(25, "Oscillations",
  p(r"A particle performs simple harmonic motion with amplitude A. Its speed is increased to three times at an instant when its displacement is \(\frac{2A}{3}\). The new amplitude of motion is \(\frac{nA}{3}\). The value of n is ________."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(3\omega\sqrt{A^2 - \left(\frac{2A}{3}\right)^2} = \omega\sqrt{(A')^2 - \left(\frac{2A}{3}\right)^2}\)",
    r"\(\Rightarrow A' = \frac{7}{3}A\)"))

q(26, "Electromagnetic Induction",
  p(r"A small square loop of wire of side \(\ell\) is placed inside a large square loop of wire of side L \((L = \ell^2)\). The loops are coplanar and their centres coincide. The value of the mutual inductance of the system is \(\sqrt{x} \times 10^{-7}\) H, where x = ________."),
  [],
  {"value": 128, "tolerance": 0},
  p(r"\(M = \frac{\phi}{i}\)",
    r"\(= \frac{4\left[\frac{\mu_0 i}{4\pi(L/2)}\sqrt{2}\right]\ell^2}{i}\)",
    r"\(= 8\sqrt{2} \times 10^{-7}\) H",
    r"\(= \sqrt{128} \times 10^{-7}\) H"))

at(8)

q(27, "System of Particles and Rotational Motion",
  p("A solid circular disc of mass 50 kg rolls along a horizontal floor so that its center of mass has speed of 0.4 m/s. The absolute value of work done on the disc to stop it is ________ J."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(W = \frac{1}{2}\left(\frac{mR^2}{2}\right)\left(\frac{V^2}{R^2}\right) + \frac{1}{2}mv^2\)",
    r"\(= \frac{3}{4}mv^2\)",
    r"\(= \frac{3}{4}(50)(0.4)^2 = 6\) J"))

q(28, "Electrostatic Potential and Capacitance",
  p("A parallel plate capacitor with plate separation 5 mm is charged up by a battery. It is found that on introducing a dielectric sheet of thickness 2 mm, while keeping the battery connections intact, the capacitor draws 25% more charge from the battery than before. The dielectric constant of the sheet is ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"Let \(C = \frac{\varepsilon_0 A}{(5\text{mm})}\)",
    r"\(\Rightarrow C' = \frac{\varepsilon_0 A}{3 + \frac{2}{k}}\)",
    "Now",
    r"\(C'V = \frac{5}{4}(CV)\)",
    r"\(\Rightarrow \frac{\varepsilon_0 A}{3 + \frac{2}{k}} = \frac{\varepsilon_0 A}{5}\left(\frac{5}{4}\right) \Rightarrow k = 2\)"))

q(29, "Wave Optics",
  p(r"Two waves of intensity ratio 1 : 9 cross each other at a point. The resultant intensities at that point, when (a) Waves are incoherent is \(I_1\) (b) Waves are coherent is \(I_2\) and differ in phase by 60°. If \(\frac{I_1}{I_2} = \frac{10}{x}\) then x = ________."),
  [],
  {"value": 13, "tolerance": 0},
  p(r"\(I_1 = 10C\)",
    r"\(I_2 = C + 9C + 6C\cos 60° = 13C\)",
    r"\(\therefore \frac{I_1}{I_2} = \frac{10}{13} \Rightarrow x = 13\)"))

q(30, "Current Electricity",
  p("Equivalent resistance of the following network is ________ Ω",
    img(30, 8, (183, 1095, 560, 1225), "ladder network between A and B: left vertical wire, R1 = 6 Ω, top R2 = 2 Ω, R3 = 2 Ω, top R4 = 2 Ω, R5 = 3 Ω and R6 = 3 Ω between the top and bottom rails")),
  [],
  {"value": 1, "tolerance": 0},
  p("Effective circuit will look like",
    img(30, 8, (183, 1270, 520, 1388), "three 3 Ω resistors in parallel between A and B"),
    r"\(R_{AB} = 1\ \Omega\)"))

paper.save()
