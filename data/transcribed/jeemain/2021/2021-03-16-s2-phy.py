"""16 Mar 2021 Shift 2, Physics, from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-03-16-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The PDF restarts the numerical-value section at 1; it is numbered 21-30 here (printed number {n})."

at(2)

q(1, "Units and Measurement",
  p(r"In order to determine the Young's Modulus of a wire of radius 0.2 cm (measured using a scale of least count = 0.001 cm) and length 1 m (measured using a scale of least count = 1 mm), a weight of mass 1 kg (measured using a scale of least count = 1 g) was hanged to get the elongation of 0.5 cm (measured using a scale of least count 0.001 cm). What will be the fractional error in the value of Young's Modulus determined by this experiment?"),
  opts(r"0.14 %", r"0.9 %", r"1.4 %", r"9%"),
  ["C"],
  p(r"\(y = \frac{\text{stress}}{\text{strain}} = \frac{FL}{A\Delta L} = \frac{FL}{A\Delta L} = \frac{mgL}{\pi R^2 \ell}\)",
    r"\(\frac{\Delta y}{y} = \frac{\Delta m}{m} + \frac{\Delta L}{L} + 2\frac{\Delta R}{R} + \frac{\Delta \ell}{\ell}\)",
    r"\(\frac{\Delta y}{y} = \frac{1}{1000} + \frac{1}{1000} + 2\left(\frac{0.001}{0.2}\right) + \frac{0.001}{0.5}\)",
    r"\(\left(\frac{\Delta y}{y} \times 100\right) = \frac{1}{10} + \frac{1}{10} + 1 + \frac{1}{5} = \frac{14}{10} = 1.4\%\)"))

q(2, "Wave Optics",
  p("Red light differs from blue light as they have :"),
  opts("Different frequencies and same wavelengths", "Same frequencies and same wavelengths",
       "Same frequencies and different wavelengths", "Different frequencies and different wavelengths"),
  ["D"],
  None)

q(3, "Current Electricity",
  p("A resistor develops 500 J of thermal energy in 20 s when a current of 1.5 A is passed through it. If the current is increased from 1.5 A to 3A, what will be energy developed in 20 s."),
  opts("1500 J", "1000 J", "500 J", "2000 J"),
  ["D"],
  p(r"Heat = \(I^2Rt\)",
    r"\(\frac{H_1}{H_2} = \frac{I_1^2}{I_2^2}\) as R, t is same for both case",
    r"\(\frac{500}{H_2} = \left(\frac{1.5}{3}\right)^2\)",
    r"\(H_2 = 500 \times 4 = 2000\) Joule"))

at(3)

q(4, "Work, Energy and Power",
  p(r"A large block of wood of mass M = 5.99 kg is hanging from two long massless cords. A bullet of mass m = 10 g is fired into the block and gets embedded in it. The (block + bullet) then swing upwards, their centre of mass rising a vertical distance h = 9.8 cm before the (block + bullet) pendulum comes momentarily to rest at the end of its arc. The speed of the bullet just before collision is: (take g = 9.8 ms<sup>&minus;2</sup>)",
    img(4, 3, (385, 850, 695, 1064), "a block of mass M hanging from two vertical cords attached to the ceiling, with a bullet of mass m and velocity v approaching it from the left; dashed lines show the block swung up and to the right, its centre of mass raised by a height h")),
  opts("841.4 m/s", "831.4 m/s", "821.4 m/s", "811.4 m/s"),
  ["B"],
  p(r"\(mu = (m + M)v\)",
    r"\(0.01u = (0.01 + 5.99)v\)",
    r"\(u = 600\,v\) &hellip;(i)",
    r"\(\frac{1}{2}(m + M)v^2 = (m + M)gh\)",
    r"\(v = \sqrt{2gh} = \sqrt{2 \times 9.8 \times 9.8 \times 10^{-2}} = 1.386\) &hellip;(ii)",
    r"From equation (i) and (ii)",
    r"\(u = 831.43\) m/s"))

at(4)

q(5, "Nuclei",
  p(r"The half-life of \(\mathrm{Au^{198}}\) is 2.7 days. The activity of 1.50 mg of \(\mathrm{Au^{198}}\) if its atomic weight is 198 gmol<sup>&minus;1</sup> is, (\(N_A = 6 \times 10^{23}\)/mol.)"),
  opts("240 Ci", "357 Ci", "535 Ci", "252 Ci"),
  ["B"],
  p(r"Initial activity = \(A_0 = \lambda N_0\)",
    r"\(= \frac{\ln 2}{T_{1/2}} \times \frac{1.5 \times 10^{-3}}{198} \times 6.023 \times 10^{23}\)",
    r"\(= \frac{\ln 2}{2.7 \times 3600 \times 24} \times \frac{1.5 \times 10^{-3}}{198} \times \frac{6.023 \times 10^{23}}{3.7 \times 10^{10}}\) Ci",
    r"\(\approx 365\) Ci \(\approx 357\) Ci (nearest option)"),
  key="Verified on review (printed key: option 2)",
  note="The exact value is about 365 Ci (366 Ci with N_A = 6.023 x 10^23), which is not printed; 357 Ci, the printed key, is within about 2% and is the only option near it (the next nearest are 252 and 535 Ci), so option 2 is kept. The last line of the working was changed from \"= 366 Ci\" to show this.")

q(6, "Dual Nature of Radiation and Matter",
  p(r"The de-Broglie wavelength associated with an electron and a proton were calculated by accelerating them through same potential of 100 V. What should nearly be the ratio of their wavelengths? (\(m_p\) = 1.00727u \(m_e\)= 0.00055u)"),
  opts("41.4 : 1", "1860 : 1", r"\((1860)^2\) : 1", "43 : 1"),
  ["D"],
  p(r"\(\lambda = \frac{h}{\sqrt{2mqV}}\)",
    r"\(\frac{\lambda_e}{\lambda_p} = \sqrt{\frac{m_p}{m_e}} = \sqrt{\frac{1.00727}{0.00055}} = 42.79 : 1 \approx 43 : 1\)"))

q(7, "Ray Optics and Optical Instruments",
  p(r"The refractive index of a converging lens is 1.4. What will be the focal length of this lens if it is placed in a medium of same refractive index ? Assume the radii of curvature of the faces of lens are \(R_1\) and \(R_2\) respectively."),
  opts("Zero", "1", "Infinite", r"\(\frac{R_1R_2}{R_1 - R_2}\)"),
  ["C"],
  p("Using lens maker formula",
    r"\(\frac{1}{f} = \left(\frac{n_2}{n_1} - 1\right)\left[\frac{1}{R_1} - \frac{1}{R_2}\right]\)",
    img(7, 5, (255, 228, 365, 418), "a double convex lens with refractive index n2 inside the lens and n1 in the surrounding medium"),
    r"Here in question \(n_2 = n_1 = \mu\) (given)",
    r"\(\Rightarrow \frac{1}{f} = \left(\frac{n_2}{n_1} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\Rightarrow \frac{1}{f} = (1 - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\Rightarrow \frac{1}{f} = 0\)",
    r"\(\Rightarrow f = \infty\)"))

at(5)

q(8, "Alternating Current",
  p("For the given circuit, comment on the type of transformer used .",
    img(8, 5, (310, 815, 745, 1000), "a transformer with a 220 V AC source across the primary coil P; the secondary coil S feeds a load of 60 W with a current iL of 0.11 A and a voltage V2 across it")),
  opts("Auxilliary transformer", "Step down transformer", "Step &minus;up transformer", "Auto transformer"),
  ["C"],
  p(r"\(P = VI\)",
    r"\(\Rightarrow V = \frac{60}{0.11} = 545\) V",
    r"\(V_2 > V_1\)",
    "step up transformer"))

at(6)

q(9, "Oscillations",
  p(r"Amplitude of a mass-spring system, which is executing simple harmonic motion decreases with time. If mass = 500 g, Decay constant = 20 g/s then how much time is required for the amplitude of the system to drop to half of its initial value? (ln 2 = 0.693)"),
  opts("0.034 s", "17.32 s", "15.01 s", "34.65 s"),
  ["D"],
  p(r"\(A = A_0 e^{\frac{-bt}{2m}}\)",
    r"\(A = A_0 e^{\frac{-20t}{2 \times 500}}\)",
    r"\(A = \frac{A_0}{2}\) given",
    r"\(\frac{A_0}{2} = A_0 e^{-\frac{20t}{1000}}\)",
    r"\(\ln 2 = \frac{20t}{1000}\)",
    r"\(t = 50 \ln 2 = 50 \times 0.693 = 34.65\) sec."))

q(10, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The following logic gate is equivalent to :",
    img(10, 6, (315, 815, 950, 1000), "a logic circuit: input A goes to a NAND gate with its two inputs joined, and input B to another such NAND gate; both outputs feed a third NAND gate, whose output goes to a NAND gate with joined inputs giving Y")),
  opts("AND Gate", "OR Gate", "NOR Gate", "NAND Gate"),
  ["C"],
  p(img(10, 6, (170, 1070, 720, 1210), r"the same circuit with the outputs labelled: the first two gates give A-bar and B-bar, the third gives the complement of A-bar . B-bar, and the last gives A-bar . B-bar, which equals the complement of A + B"),
    r"\(\overline{A}\cdot\overline{B} = \overline{A + B}\)",
    "NOR gate"))

at(7)

q(11, "Mechanical Properties of Fluids",
  p("What will be the nature of flow of water from a circular tap, when its flow rate increased from 0.18 L/min to 0.48 L/min? The radius of the tap and viscosity of water are 0.5 cm and \\(10^{-3}\\) Pa s, respectively. (Density of water : \\(10^3\\) kg/m<sup>3</sup>)"),
  opts("Remains steady flow", "Unsteady to steady flow", "Steady flow to unsteady flow", "Remains turbulent flow"),
  ["A"],
  p(r"\(Q_1 = 0.18\) L/min \(= \frac{0.18 \times 10^{-3}}{60} = 3 \times 10^{-6}\) m<sup>3</sup>/s, \(r = 0.5 \times 10^{-2}\) m, \(D = 10^{-2}\) m",
    r"\(V_1 = \frac{Q_1}{\pi r^2} = \frac{3 \times 10^{-6}}{\pi (0.5 \times 10^{-2})^2} = 3.82 \times 10^{-2}\) m/s",
    r"\(R_{e1} = \frac{\rho V_1 D}{\eta} = \frac{10^3 \times 3.82 \times 10^{-2} \times 10^{-2}}{10^{-3}} \approx 382\) Laminar",
    r"when \(Q_2 = 0.48\) L/min \(= 8 \times 10^{-6}\) m<sup>3</sup>/s",
    r"\(V_2 = \frac{8 \times 10^{-6}}{\pi (25 \times 10^{-6})} = 10.19 \times 10^{-2}\) m/s",
    r"\(R_{e2} = \frac{10^3 \times 10.19 \times 10^{-2} \times 10^{-2}}{10^{-3}} \approx 1019\)",
    r"\(R_{e2} \lt 2000\)",
    "so the flow remains steady (laminar)."),
  key="Verified on review (no printed key)",
  note="The source leaves the answer blank and its working took the flow rate per second and the radius as 5 cm, getting Re = 2290 and 6111. With 0.18 and 0.48 L/min and r = 0.5 cm, Re = 382 and 1019, both below 2000, so the flow remains steady (option 1); the working was corrected accordingly.")

at(8)

q(12, "Electromagnetic Induction",
  p(r"The magnetic field in a region is given by \(\vec{B} = B_0\left(\frac{x}{a}\right)\hat{k}\). A square loop of side d is placed with its edges along the x and y axes. The loop is moved with a constant velocity \(\vec{v} = v_0\hat{i}\). The emf induced in the loop is :",
    img(12, 8, (455, 360, 665, 550), "a square loop of side d in the x-y plane with one corner at the origin, its sides along the x and y axes; the magnetic field points out of the page (z direction)")),
  opts(r"\(\frac{B_0 v_0 d^2}{2a}\)", r"\(\frac{B_0 v_0 d^2}{a}\)", r"\(\frac{B_0 v_0 d}{2a}\)", r"\(\frac{B_0 v_0^2 d}{2a}\)"),
  ["B"],
  p(img(12, 8, (170, 685, 380, 830), "square loop ABCD with A and B on the x-axis and D and C above them, moving with velocity V0 to the right"),
    r"EMF induced in side DC and AB will be zero",
    r"Because \((\vec{V} \parallel \vec{\ell})\)",
    img(12, 8, (170, 935, 475, 1160), "the loop with sides AD at position x and BC at position x + d on the x-axis, each a rod moving at V0 in the field"),
    r"Net EMF induced \(= \varepsilon_{BC} - \varepsilon_{AD}\)",
    r"\(\frac{B_0(x + d)}{a} v_0 d - \frac{B_0 x}{a} v_0 d = \frac{B_0 v_0 d^2}{a}\)"))

at(9)

q(13, "Moving Charges and Magnetism",
  p(r"A charge Q is moving \(\vec{dl}\) distance in the magnetic field \(\vec{B}\). Find the value of work done by \(\vec{B}\)."),
  opts("Infinite", "1", "&minus;1", "Zero"),
  ["D"],
  p(r"\(W = \vec{F} \cdot \vec{ds}\)",
    r"\(\vec{F} = q(\vec{V} \times \vec{B})\)",
    r"\(W = q(\vec{V} \times \vec{B}) \cdot \vec{d\ell}\)",
    r"\(\vec{F}\) is perpendicular to \(\vec{V}\) So \(W = 0\)"))

q(14, "Nuclei",
  p("Calculate the time interval between 33% decay and 67% decay if half-life of a substance is 20 minutes."),
  opts("40 minutes", "60 minutes", "13 minutes", "20 minutes"),
  ["D"],
  p(r"\(N = N_0 e^{-\lambda t}\)",
    r"\(\frac{2}{3} = e^{-\lambda t_1} \Rightarrow t_1 = \frac{\ln\left(\frac{3}{2}\right)}{\lambda}\)",
    r"\(\frac{1}{3} = e^{-\lambda t_2} \Rightarrow t_2 = \frac{\ln 3}{\lambda}\)",
    r"\(t_2 - t_1 = \frac{\ln 3 - \ln\frac{3}{2}}{\lambda} = \frac{\ln 2}{\lambda} = \frac{\ln 2}{\frac{\ln 2}{t_{1/2}}} = t_{1/2} = 20\) min"))

q(15, "Motion in a Plane",
  p(r"A mosquito is moving with a velocity \(\vec{v} = 0.5t^2\hat{i} + 3t\hat{j} + 9\hat{k}\) m/s and accelerating in uniform conditions. What will be the direction of mosquito after 2 s ?"),
  opts(r"\(\tan^{-1}\left(\frac{2}{3}\right)\) from y-axis", r"\(\tan^{-1}\left(\frac{5}{2}\right)\) from y-axis",
       r"\(\tan^{-1}\left(\frac{5}{2}\right)\) from x-axis", r"\(\tan^{-1}\left(\frac{2}{3}\right)\) from x-axis"),
  [],
  p(r"\(\vec{v} = 0.5t^2\hat{i} + 3t\hat{j} + 9\hat{k}\)",
    r"\(\vec{v}_{\text{at } t=2} = 2\hat{i} + 6\hat{j} + 9\hat{k}\)",
    r"angle with x-axis \(\cos^{-1}\frac{2}{11} = \tan^{-1}\frac{\sqrt{117}}{2}\)",
    r"angle with y-axis \(\cos^{-1}\frac{6}{11} = \tan^{-1}\frac{\sqrt{85}}{6}\)",
    "None of the option is matching."),
  status="DROPPED",
  note="Not imported: no option is correct. Check NTA's final answer key for 16 Mar 2021 Shift 2 Physics. The velocity at t = 2 s is 2i + 6j + 9k (|v| = 11), whose direction matches no option, so as printed the question is a bonus. Only the acceleration a = ti + 3j = 2i + 3j at t = 2 s fits an option: tan^-1(2/3) from the y-axis, option 1. If NTA keyed option 1, use A; if NTA dropped it, mark it BONUS.")

at(10)

q(16, "Electromagnetic Waves",
  p("Two identical antennas mounted on identical towers are separated from each other by a distance of 45 km. What should nearly be the minimum height of receiving antenna to receive the signals in line of sight? (Assume radius of earth is 6400 km)"),
  opts("19.77 m", "158.2 m", "79.1 m", "39.55 m"),
  ["D"],
  p(r"\(d = 2\sqrt{2Rh}\)",
    r"\(h = \frac{d^2}{8R}\)",
    r"\(= \frac{(45)^2 \times 1000}{8 \times 6400} = 39.55\) m"))

q(17, "Electric Charges and Fields",
  p("Find out the surface charge density at the intersection of point x = 3 m plane and x-axis, in the region of uniform line charge of 8 nC/m lying along the z-axis in free space."),
  opts("47.88 C/m", r"4.0 nCm<sup>&minus;2</sup>", r"0.07 nC m<sup>&minus;2</sup>", r"0.424 nCm<sup>&minus;2</sup>"),
  ["D"],
  p(r"\(\frac{2K\lambda}{r} = \frac{\sigma}{\epsilon_0}\)",
    r"\(\sigma = \frac{2K\lambda\,\epsilon_0}{r} = \frac{2 \times 9 \times 10^9 \times 8 \times 10^{-9} \times 8.85 \times 10^{-12}}{3}\)",
    r"\(= 0.424 \times 10^{-9}\)",
    r"\(= 0.424\) nCm<sup>&minus;2</sup>"))

at(11)

q(18, "Laws of Motion",
  p(r"<b>Statement I</b> : A cyclist is moving on an unbanked road with a speed of 7 kmh<sup>&minus;1</sup> and takes a sharp circular turn along a path of radius of 2 m without reducing the speed. The static friction coefficient is 0.2 The cyclist will not slip and pass the curve. (g = 9.8 m/s<sup>2</sup>)",
    r"<b>Statement II</b> : If the road banked at an angle of 45&deg;, cyclist can cross the curve of 2m radius with the speed of 18.5 kmh<sup>&minus;1</sup> without slipping.",
    "In the light of the above statements, choose the correct answer from the options given below."),
  opts("Statement I is correct and statement II is incorrect", "Both statement I and statement II are false",
       "Statement I is incorrect and statement II is correct", "Both statement I and statement II are true"),
  ["D"],
  p(img(18, 11, (175, 790, 495, 862), "a circular track seen from above with a cyclist on it; the friction force fL points toward the centre and the maximum velocity Vmax is tangent to the circle"),
    "With no banking",
    r"\(f_L = \mu N = \mu mg\)",
    r"\(f_L = \frac{mV_{max}^2}{R}\)",
    r"\(\mu mg = \frac{mV_{max}^2}{R}\)",
    r"\(V_{max} = \sqrt{\mu g R} = \sqrt{0.2 \times 10 \times 2} = 2\) m/s",
    r"given speed = 7 km/hr = \(\frac{7000}{3600}\) m/s = \(\frac{70}{36} = 1.94\) m/s",
    r"as given speed \(\lt V_{max}\), so it will not slip",
    "statement-1 is correct",
    "for banked road : (minimum &amp; maximum speed)",
    r"\(V_{max} = \sqrt{\frac{gR(\mu + \tan\theta)}{(1 - \mu\tan\theta)}}\) &emsp; \(V_{min} = \sqrt{\frac{gR(\tan\theta - \mu)}{1 + \mu\tan\theta}}\)",
    r"\(V_{max} = \sqrt{\frac{10 \times 2(0.2 + \tan 45)}{1 - 0.2\tan 45}}\) &emsp; \(V_{min} = \sqrt{\frac{10 \times 2(1 - 0.2)}{1 + 0.2}}\)",
    r"\(V_{max} = \sqrt{\frac{20 \times 1.2}{0.8}} = 5.47\) m/s &emsp; \(V_{min} = 3.65\) m/s",
    "given speed = 18.5 km/hr",
    r"\(V = \frac{18.5 \times 1000}{3600} = 5.13\) m/s",
    r"as \(V_{min} \lt V \lt V_{max}\) &there4; it will not slip"))

at(12)

q(19, "Thermal Properties of Matter",
  p("A bimetallic strip consists of metals A and B. It is mounted rigidly as shown. The metal A has higher coefficient of expansion compared to that of metal B. When bimetallic strip is placed in a cold bath, it will.",
    img(19, 12, (540, 592, 692, 705), "a bimetallic strip of metals A (left) and B (right) standing side by side on a rigid base")),
  opts("Bend towards the right", "Not bend but shrink", "Neither bend nor shrink", "Bend towards the left"),
  ["D"],
  p(r"When it is placed in cold bath. Length of strip A decrease more in comparison to that of B as \(\alpha_A > \beta_B\).",
    "&there4; It will bend toward left."))

q(20, "Kinetic Theory",
  p(r"Calculate the value of mean free path (\(\lambda\)) for oxygen molecules at temperature 27&deg;C and pressure \(1.01 \times 10^5\) Pa. Assume the molecular diameter 0.3 nm and the gas is ideal. (k = \(1.38 \times 10^{-23}\) JK<sup>&minus;1</sup>)."),
  opts("58 nm", "86 nm", "32 nm", "102 nm"),
  ["D"],
  p(r"\(\lambda = \frac{KT}{\sqrt{2}\,\pi d^2 P}\)",
    r"\(= \frac{1.38 \times 10^{-23} \times 300}{\sqrt{2}\pi(0.3 \times 10^{-9})^2 \times 1.01 \times 10^5}\)",
    "= 102 nm"))

at(13)

q(21, "System of Particles and Rotational Motion",
  p(r"A solid disc of radius 'a' and mass 'm' rolls down without slipping on an inclined plane making an angle \(\theta\) with the horizontal. The acceleration of the disc will be \(\frac{2}{b}g\sin\theta\). where b is______(Round off to the Nearest Integer) (g = acceleration due to gravity, \(\theta\) = angle as shown in figure)",
    img(21, 13, (455, 545, 685, 750), "a disc of radius a resting at point P on an inclined plane that makes an angle theta with the horizontal")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(mg\sin\theta - f = ma\) &hellip;(1)",
    r"\(fa = I\alpha\)",
    r"\(fa = \frac{ma^2}{2}\left(\frac{a'}{a}\right)\)",
    r"\(f = \frac{ma'}{2}\) &hellip;(2)",
    "from equation (1) &amp; (2)",
    r"\(mg\sin\theta = \frac{3}{2}ma'\)",
    r"\(a' = \frac{2}{3}g\sin\theta\)"),
  note=NUM_NOTE.format(n=1))

q(22, "Laws of Motion",
  p(r"A body of mass 2 kg moves under a force of \((2\hat{i} + 3\hat{j} + 5\hat{k})\)N. It starts from rest and was at the origin initially. After 4 s, its new coordinates are (8, b, 20). The value of b is ______ (Round off to the Nearest Integer)"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(a = \frac{F}{m} = \frac{2\hat{i} + 3\hat{j} + 5\hat{k}}{2}\)",
    r"\(\vec{r}_f - \vec{r}_i = \vec{u}t + \frac{1}{2}\vec{a}t^2\)",
    r"\(x\hat{i} + y\hat{j} + z\hat{k} = \frac{1}{2} \times \frac{(2\hat{i} + 3\hat{j} + 5\hat{k})}{2}(4)^2\)",
    r"\(x\hat{i} + y\hat{j} + z\hat{k} = 8\hat{i} + 12\hat{j} + 20\hat{k}\)",
    r"\(b = 12\)"),
  note=NUM_NOTE.format(n=2))

at(14)

q(23, "Ray Optics and Optical Instruments",
  p("A deviation of 2&deg; is produced in the yellow ray when prism of crown and flint glass are achromatically combined. Taking dispersive powers of crown and flint glass as 0.02 and 0.03 respectively and refractive index for yellow light for these glasses are 1.5 and 1.6 respectively. The refracting angels for crown glass prism will be____&deg; (in degree). (Round off the Nearest Integer)"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\omega_1 = 0.02 \qquad \mu_1 = 1.5\)",
    r"\(\omega_2 = 0.03 \qquad \mu_2 = 1.6\)",
    "In Achromatic combination",
    r"\(\theta_{net} = 0\)",
    r"\(\theta_1 - \theta_2 = 0\)",
    r"\(\theta_1 = \theta_2\)",
    r"\(\omega_1\delta_1 = \omega_2\delta_2\)",
    r"\(\delta_1 - \delta_2 = 2^\circ\)",
    r"\(\delta_1 - \frac{\omega_1\delta_1}{\omega_2} = 2^\circ\)",
    r"\(\delta_1\left(\frac{\omega_2 - \omega_1}{\omega_2}\right) = 2^\circ\)",
    r"\(\Rightarrow \delta_1\left(1 - \frac{2}{3}\right) = 2^\circ\)",
    r"\(\delta_1 = 2 \times 3 = 6^\circ\)",
    r"\(\delta_1 = (\mu_1 - 1)A^\circ\)",
    r"\(6^\circ = (1.5 - 1)A_1\)",
    r"\(A_1 = 12^\circ\)"),
  note=NUM_NOTE.format(n=3))

at(15)

q(24, "System of Particles and Rotational Motion",
  p(r"A force \(\vec{F} = 4\hat{i} + 3\hat{j} + 4\hat{k}\) is applied on an intersection point of x = 2 plane and x-axis. The magnitude of torque of this force about a point (2, 3, 4) is ____. (Round off to the Nearest Integer)"),
  [],
  {"value": 20, "tolerance": 0},
  p(r"\(\vec{r} = 3\hat{j} + 4\hat{k}\)",
    r"\(\vec{F} = 4\hat{i} + 3\hat{j} + 4\hat{k}\)",
    r"\(\vec{\tau} = \vec{r} \times \vec{F} = (3\hat{j} + 4\hat{k}) \times (4\hat{i} + 3\hat{j} + 4\hat{k})\)",
    r"\(= 16\hat{j} - 12\hat{k}\)",
    r"&there4; \(|\vec{\tau}| = 20\)"),
  note=NUM_NOTE.format(n=4))

q(25, "Electrostatic Potential and Capacitance",
  p(r"In a parallel plate capacitor set up, the plate area of capacitor is 2 m<sup>2</sup> and the plates are separated by 1 m. If the space between the plates are filled with a dielectric material of thickness 0.5 m and area 2m<sup>2</sup> ( see fig) the capacitance of the set-up will be______\(\varepsilon_0\). (Dielectric constant of the material = 3.2) (Round off the Nearest Integer)",
    img(25, 15, (480, 735, 645, 1135), "parallel plates a distance d apart, with a dielectric slab of constant k and thickness d/2 filling the half of the gap next to the left plate")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(C = \frac{C_1C_2}{C_1 + C_2}\)",
    r"\(= \frac{\left(\frac{A\epsilon_0}{d/2}\right)\left(\frac{A\epsilon_0 K}{d/2}\right)}{\frac{A\epsilon_0}{d/2}(1 + K)} = \frac{2 \times 3.2\,\epsilon_0}{0.5(1 + 3.2)} = \frac{64}{21} = 3.04\)",
    r"&there4; Ans. 3"),
  note=NUM_NOTE.format(n=5))

at(16)

q(26, "Current Electricity",
  p(r"The energy dissipated by a resistor is 10 mj in 1 s when an electric current of 2 mA flows through it. The resistance is ______ \(\Omega\). (Round off to the Nearest Integer)"),
  [],
  {"value": 2500, "tolerance": 0},
  p(r"Heat = \(i^2Rt\)",
    r"\(\Rightarrow 10 \times 10^{-3} = 4 \times 10^{-6} \times R \times 1\)",
    r"\(R = \frac{10000}{4} = 2500\ \Omega\)"),
  note=NUM_NOTE.format(n=6))

q(27, "Gravitation",
  p(r"In one wants to remove all the mass of the earth to infinity in order to break it up completely. The amount of energy that needs to be supplied will be \(\frac{x}{5}\frac{GM^2}{R}\) where x is ________(Round off to the Nearest Integer) (M is mass earth, R is the radius of earth, G is the gravitational constant)"),
  [],
  {"value": 3, "tolerance": 0},
  p(r"Self energy of earth \(= -\frac{3}{5}\frac{GM^2}{R}\)",
    r"Energy required to break earth into pieces = &minus;self energy \(= \frac{3}{5}\frac{GM^2}{R}\)"),
  note=NUM_NOTE.format(n=7))

q(28, "Motion in a Plane",
  p(r"A swimmer can swim with velocity of 12 km/h in still water. Water flowing in river has velocity 6 km/h. The direction with respect to the direction of flow of river water he should swim in order to reach the point on the other bank just opposite to his starting point is ______&deg;. (Round off to the Nearest Integer) (Find the angle in degrees)"),
  [],
  {"value": 120, "tolerance": 0},
  p(img(28, 17, (170, 115, 560, 395), "the swimmer starts at A on one bank and wants to reach B directly opposite; his velocity relative to water V(M,R) makes angle theta with AB and angle alpha with the river's flow direction V_R, with components V(M,R) sin theta against the flow and V(M,R) cos theta across"),
    r"\(V_R = 6\) km/hr",
    r"\(V_{M,R} = 12\) km/hr",
    r"\(V_M\) should be along AB",
    r"&there4; \(V_R - V_{M,R}\sin\theta = 0\)",
    r"\(6 - 12\sin\theta = 0\)",
    r"\(\sin\theta = \frac{6}{12} = \frac{1}{2}\)",
    r"\(\theta = 30^\circ\)",
    r"\(\alpha = 90 + \theta = 120^\circ\)"),
  note=NUM_NOTE.format(n=8))

at(17)

q(29, "Thermodynamics",
  p(r"For an ideal heat engine, the temperature of the source is 127&deg;C. In order to have 60% efficiency the temperature of the sink should be______&deg;C. (Round off to the Nearest Integer)"),
  [],
  {"value": -113, "tolerance": 0},
  p(r"\(\eta = \left(1 - \frac{T_L}{T_H}\right) = 0.6\)",
    r"\(\frac{T_L}{T_H} = 0.4\)",
    r"\(T_L = 0.4 \times 400\)",
    r"= 160 K",
    r"= &minus;113&deg; C"),
  key="Verified on review (printed key: 113)",
  note=NUM_NOTE.format(n=9) + " The printed answer 113 drops the minus sign: T_L = 0.4 x 400 K = 160 K = -113 &deg;C, as the printed working shows, so the answer is -113.")

at(18)

q(30, "Waves",
  p(r"A close organ pipe of length L and an open organ pipe contain gases of densities \(\rho_1\) and \(\rho_2\) respectively. The compressibility of gases are equal in both the pipes. Both the pipes are vibrating in their first overtone with same frequency. The length of the open pipe is \(\frac{x}{3}L\sqrt{\frac{\rho_1}{\rho_2}}\) where x is ______. (Round off to the Nearest Integer)"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"First overtone of open pipe \(= \frac{V_2}{L'}\)",
    r"First overtone of closed pipe at one end \(= \frac{3V_1}{4L}\)",
    r"\(\frac{3V_1}{4L} = \frac{V_2}{L'}\)",
    r"Use \(V = \sqrt{\frac{B}{\rho}}\)",
    r"\(\sqrt{\frac{B}{\rho_1}}\cdot\frac{3}{4L} = \sqrt{\frac{B}{\rho_2}}\cdot\frac{1}{L'}\)",
    r"\(\Rightarrow L' = \frac{4L}{3}\sqrt{\frac{\rho_1}{\rho_2}}\)",
    r"&there4; \(x = 4\)"),
  note=NUM_NOTE.format(n=10))

paper.save()
