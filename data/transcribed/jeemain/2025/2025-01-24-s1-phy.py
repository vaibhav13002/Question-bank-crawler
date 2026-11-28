"""24 Jan 2025 Shift 1, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-24-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor was made with two rectangular plates, each with a length of \(\ell = 3\) cm and breath of b = 1 cm. The distance between the plates is 3 µm. Out of the following, which are the ways to increase the capacitance by a factor of 10 ?",
    r"A. l = 30 cm, b = 1 cm, d = 1 µm",
    r"B. l = 3 cm, b = 1 cm, d = 30 µm",
    r"C. l = 6 cm, b = 5 cm, d = 3 µm",
    r"D. l = 1 cm, b = 1 cm, d = 10 µm",
    r"E. l = 5 cm, b = 2 cm, d = 1 µm",
    "Choose the correct answer from the options given below :"),
  opts("A only", "B and D only", "C only", "C and E only"),
  ["D"],
  p(r"\(C = \frac{\varepsilon_0 \ell b}{d} = \frac{\varepsilon_0 (3)(1)\ \text{cm}^2}{3\ (\mu\text{m})}\)",
    r"\(C'_A = \frac{\varepsilon_0 (30)(1)\ \text{cm}^2}{1\ \mu\text{m}}\)",
    r"\(C_B = \frac{\varepsilon_0 (3)(1)\ \text{cm}^2}{30\ \mu\text{m}}\)",
    r"\(C_C = \frac{\varepsilon_0 (6)(5)\ \text{cm}^2}{3\ \mu\text{m}} = 10C\)",
    r"\(C_E = \frac{\varepsilon_0 (5)(2)\ \text{cm}^2}{1\ \mu\text{m}} = 10C\)"))

q(27, "System of Particles and Rotational Motion",
  p(r"A uniform solid cylinder of mass 'm' and radius 'r' rolls along an inclined rough plane of inclination \(45^\circ\). If it starts to roll from rest from the top of the plane then the linear acceleration of the cylinder's axis will be"),
  opts(r"\(\sqrt{2}g\)", r"\(\frac{1}{3\sqrt{2}}g\)", r"\(\frac{1}{\sqrt{2}}g\)", r"\(\frac{\sqrt{2}g}{3}\)"),
  ["D"],
  p(r"\(a = \frac{g\sin\theta}{1 + K^2/R^2}\)",
    r"\(\frac{K^2}{R^2} = \frac{1}{2}\)",
    r"\(\sin 45^\circ = \frac{1}{\sqrt{2}}\)",
    r"\(a = \frac{g \times \frac{1}{\sqrt{2}}}{3/2} = \frac{2g}{3\sqrt{2}}\)"))

at(3)

q(28, "Units and Measurement",
  p(r"For an experimental expression \(y = \frac{32.3 \times 1125}{27.4}\), where all the digits are significant. Then to report the value of y we should write"),
  opts("y = 1330", "y = 1326.19", "y = 1326.186", "y = 1326.2"),
  ["A"],
  p("On solving", "y = 1326.186", "y = 1330 upto 3 significant form"))

q(29, "Gravitation",
  p("A satellite is launched into a circular orbit of radius 'R' around the earth. A second satellite is launched into an orbit of radius 1.03 R. The time period of revolution of the second satellite is larger than the first one approximately by"),
  opts(r"4.5%", r"3%", r"9%", r"2.5%"),
  ["A"],
  p(r"\(T^2 \propto r^3\)",
    r"\(T \propto r^{3/2}\)",
    r"\(\frac{dT}{T} = \frac{3}{2}\frac{dr}{r} = \frac{3}{2} \times 3\% = 4.5\%\)"))

q(30, "Dual Nature of Radiation and Matter",
  p(r"An electron of mass 'm' with an initial velocity \(\vec{v} = v_0\hat{i}\ (v_0 > 0)\) enters an electric field \(\vec{E} = -E_0\hat{k}\). If the initial de Broglie wavelength is \(\lambda_0\), the value after time t would be"),
  opts(r"\(\frac{\lambda_0}{\sqrt{1 - \frac{e^2E_0^2t^2}{m^2v_0^2}}}\)", r"\(\frac{\lambda_0}{\sqrt{1 + \frac{e^2E_0^2t^2}{m^2v_0^2}}}\)",
       r"\(\lambda_0\sqrt{1 + \frac{e^2E_0^2t^2}{m^2v_0^2}}\)", r"\(\lambda_0\)"),
  ["B"],
  p(r"\(\lambda_0 = \frac{h}{mV_0} \Rightarrow mV_0 = \frac{h}{\lambda_0}\)",
    r"\(\vec{V} = \vec{u} + \vec{a}t \Rightarrow \vec{V}(t) = v_0\hat{i} + \frac{(-e)(-E_0\hat{k})}{m}t\)",
    r"\(\vec{V} = v_0\hat{i} + \frac{eE_0}{m}t\hat{k} \Rightarrow |V| = \sqrt{v_0^2 + \left(\frac{eE_0}{m}t\right)^2}\)",
    r"\(\lambda_{ab}(t) = \frac{h}{m|v|} = \frac{h}{m\sqrt{v_0^2 + \left(\frac{eE_0}{m}t\right)^2}} = \frac{h}{\sqrt{\left(\frac{h}{\lambda_0}\right)^2 + \left(\frac{eE_0}{m}t\right)^2}}\)",
    r"\(\lambda_{ab}(t) = \frac{1}{\sqrt{\left(\frac{1}{\lambda_0}\right)^2 + \left(\frac{eE_0t}{h}\right)^2}}\)"),
  note="The source's working drops the factor m in the middle step (it should be (eE₀t)² under the root, not (eE₀t/m)²); the final line and the answer are right.")

at(4)

q(31, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Consider the following statements :",
    "A. The junction area of solar cell is made very narrow compared to a photo diode.",
    "B. Solar cells are not connected with any external bias.",
    "C. LED is made of lightly doped p-n junction.",
    "D. Increase of forward current results in continuous increase of LED light intensity.",
    "E. LEDs have to be connected in forward bias for emission of light.",
    "Choose the correct answer from the options given below :"),
  opts("B, E only", "A, C only", "A, C, E only", "B, D, E only"),
  ["A"],
  None)

q(32, "Thermodynamics",
  p("An ideal gas goes from an initial state to final state. During the process, the pressure of gas increases linearly with temperature.",
    "A. The work done by gas during the process is zero.",
    "B. The heat added to gas is different from change in its internal energy.",
    "C. The volume of the gas is increase.",
    "D. The internal energy of the gas is increase.",
    "E. The process is isochoric (constant volume process)",
    "Choose the correct answer from the options given below :"),
  opts("A, D, E only", "E only", "A, C only", "A, B, C, D only"),
  ["A"],
  p(r"\(P \propto T\) (volume is constant)",
    "process is isochoric",
    r"work \(= P\Delta V = 0\)",
    r"\(\Delta U = nC_v\Delta T\)",
    r"\(\Delta U\) increase if temperature increase"))

q(33, "Atoms",
  p("During the transition of electron from state A to state C of a Bohr atom, the wavelength of emitted radiation is 2000 Å and it becomes 6000 Å when the electron jumps from state B to state C. Then the wavelength of the radiation emitted during the transition of electrons from state A to state B is"),
  opts("6000 Å", "3000 Å", "2000 Å", "4000 Å"),
  ["B"],
  p(r"\(E_A - E_C = \frac{hc}{2000}\)",
    r"\(E_B - E_C = \frac{hc}{6000}\)",
    r"\(E_A - E_B = \frac{hc}{\lambda}\)",
    r"\(E_A - E_B = \frac{hc}{2000} - \frac{hc}{6000} = \frac{hc}{\lambda}\)",
    r"\(\Rightarrow \frac{3-1}{6000} = \frac{1}{\lambda}\)",
    r"\(\lambda = \frac{6000}{2} = 3000\) Å"))

at(5)

q(34, "Alternating Current",
  p(r"An alternating current is given by \(I = I_A\sin\omega t + I_B\cos\omega t\). The r.m.s current will be"),
  opts(r"\(\sqrt{\frac{I_A^2 + I_B^2}{2}}\)", r"\(\frac{\sqrt{I_A^2 + I_B^2}}{2}\)", r"\(\left|\frac{I_A + I_B}{\sqrt{2}}\right|\)", r"\(\sqrt{I_A^2 + I_B^2}\)"),
  ["A"],
  p(r"\(I_{max} = \sqrt{I_A^2 + I_B^2}\)",
    r"\(I_{rms} = \sqrt{\frac{I_A^2 + I_B^2}{2}}\)"))

q(35, "Laws of Motion",
  p(r"A car of mass 'm' moves on a banked road having radius 'r' and banking angle \(\theta\). To avoid slipping from banked road, the maximum permissible speed of the car is \(v_0\). The coefficient of friction \(\mu\) between the wheels of the car and the banked road is"),
  opts(r"\(\mu = \frac{v_0^2 - rg\tan\theta}{rg - v_0^2\tan\theta}\)", r"\(\mu = \frac{v_0^2 + rg\tan\theta}{rg - v_0^2\tan\theta}\)",
       r"\(\mu = \frac{v_0^2 - rg\tan\theta}{rg + v_0^2\tan\theta}\)", r"\(\mu = \frac{v_0^2 + rg\tan\theta}{rg + v_0^2\tan\theta}\)"),
  ["C"],
  p(r"\(v_0 = \sqrt{\frac{rg(\mu + \tan\theta)}{1 - \mu\tan\theta}}\)",
    r"\(\frac{v_0^2}{rg} = \frac{\mu + \tan\theta}{1 - \mu\tan\theta}\)",
    r"\(\frac{v_0^2}{rg} - \frac{\mu v_0^2}{rg}\tan\theta = \mu + \tan\theta\)",
    r"\(\mu\left[1 + \frac{v_0^2}{rg}\tan\theta\right] = \frac{v_0^2}{rg} - \tan\theta\)",
    r"\(\mu = \frac{v_0^2 - rg\tan\theta}{v_0^2\tan\theta + rg}\)"))

q(36, "Ray Optics and Optical Instruments",
  p(r"A plano-convex lens having radius of curvature of first surface 2 cm exhibits focal length of \(f_1\) in air. Another plano-convex lens with first surface radius of curvature 3 cm has focal length of \(f_2\) when it is immersed in a liquid of refractive index 1.2. If both the lenses are made of same glass of refractive index 1.5, the ratio of \(f_1\) and \(f_2\) will be"),
  opts("2 : 3", "3 : 5", "1 : 3", "1 : 2"),
  ["C"],
  p(img(36, 6, (165, 140, 365, 465), "plano-convex lens of R = 2 cm in air (focal length f1) and plano-convex lens of R = 3 cm in liquid of index 1.2 (focal length f2)"),
    r"\(\frac{1}{f_1} = (1.5 - 1)\left[\frac{1}{2} - \frac{1}{\infty}\right]\)",
    r"\(\frac{1}{f_2} = \left(\frac{1.5}{1.2} - 1\right)\left[\frac{1}{3} - \frac{1}{\infty}\right]\)",
    r"\(\frac{f_2}{f_1} = \frac{0.5}{0.3} \times 1.2 \times \frac{3}{2} = \frac{5}{3} \times 1.2 \times \frac{3}{2} = 3\)",
    r"\(f_1 : f_2 = 1 : 3\)"))

at(6)

q(37, "System of Particles and Rotational Motion",
  p(r"An object of mass 'm' is projected from origin in a vertical xy plane at an angle \(45^\circ\) with the x-axis with an initial velocity \(v_0\). The magnitude and direction of the angular momentum of the object with respect to origin, when it reaches at the maximum height, will be [g is acceleration due to gravity]"),
  opts(r"\(\frac{mv_0^3}{4\sqrt{2}g}\) along negative z-axis", r"\(\frac{mv_0^3}{2\sqrt{2}g}\) along positive z-axis",
       r"\(\frac{mv_0^3}{4\sqrt{2}g}\) along positive z-axis", r"\(\frac{mv_0^3}{2\sqrt{2}g}\) along negative z-axis"),
  ["A"],
  p(img(37, 6, (170, 972, 600, 1110), "projectile launched at 45° with speed v0; at the top its momentum is mv0cos45° horizontally at height r⊥ above the x-axis"),
    r"\(\vec{L} = \vec{r} \times \vec{p}\)",
    r"\(\vec{L} = mv_0\cos 45^\circ\)",
    r"\(L = mvH\)",
    r"\(= m \times v_0\cos 45^\circ \times \frac{u^2\sin^2 45^\circ}{2g}\)",
    r"\(= mv_0 \times \frac{1}{\sqrt{2}} \times \frac{v_0^2}{4g}\)",
    r"\(L = \frac{mv_0^3}{4\sqrt{2}g} \Rightarrow \vec{L} = \frac{mv_0^3}{4\sqrt{2}g}(-\hat{k})\)"))

at(7)

q(38, "Electrostatic Potential and Capacitance",
  p(r"Consider a parallel plate capacitor of area A (of each plate) and separation 'd' between the plates. If E is the electric field and \(\varepsilon_0\) is the permittivity of free space between the plates, then potential energy stored in the capacitor is"),
  opts(r"\(\varepsilon_0E^2Ad\)", r"\(\frac{1}{4}\varepsilon_0E^2Ad\)", r"\(\frac{3}{4}\varepsilon_0E^2Ad\)", r"\(\frac{1}{2}\varepsilon_0E^2Ad\)"),
  ["D"],
  p(r"Energy density \((u) = \frac{1}{2}\varepsilon_0E^2\)",
    r"Energy stored = energy density \(\times\) volume",
    r"\(= \frac{1}{2}\varepsilon_0E^2 \times (A \times d)\)",
    r"\(= \frac{1}{2}E^2A\varepsilon_0d\)"))

q(39, "Ray Optics and Optical Instruments",
  p("A thin plane convex lens made of glass of refractive index 1.5 is immersed in a liquid of refractive index 1.2. When the plane side of the lens is silver coated for complete reflection, the lens immersed in the liquid behaves like a concave mirror of focal length 0.2 m. The radius of curvature of the curved surface of the lens is"),
  opts("0.20 m", "0.15 m", "0.10 m", "0.25 m"),
  ["C"],
  p(img(39, 7, (165, 650, 262, 805), "plano-convex lens of index 1.5 with its plane face silvered, in liquid of index 1.2"),
    r"\(f_{eq} = -0.2\) m \(= -20\) cm",
    r"\(\frac{1}{f_2} = \left(\frac{1.5}{1.2} - 1\right)\left[\frac{1}{\infty} - \frac{1}{-R}\right]\)",
    r"\(f_M = \infty\)",
    r"\(\frac{1}{f_{eq}} = \frac{1}{f_M} - \frac{2}{f_2}\)",
    r"\(\frac{1}{-20} = \frac{1}{\infty} - 2\left[\frac{.3}{1.2}\right]\left[+\frac{1}{R}\right]\)",
    r"\(\frac{1}{-20} = -2\left[\frac{1}{4}\right]\frac{1}{R}\)",
    r"R = 10 cm = 0.1 m"))

q(40, "Work, Energy and Power",
  p(r"A force \(F = \alpha + \beta x^2\) acts on an object in the x-direction. The work done by the force is 5 J when the object is displaced by 1 m. If the constant \(\alpha = 1\) N then \(\beta\) will be"),
  opts(r"10 N/m\(^2\)", r"12 N/m\(^2\)", r"15 N/m\(^2\)", r"8 N/m\(^2\)"),
  ["B"],
  p(r"\(W = \int F\,dx\)",
    r"\(5 = \left.\alpha x + \beta\frac{x^3}{3}\right|_0^1\)",
    r"\(5 = 1 \times 1 + \frac{\beta}{3} \times 1 \Rightarrow \beta = 12\)"))

at(8)

q(41, "Ray Optics and Optical Instruments",
  p("What is the relative decrease in focal length of a lens for an increase in optical power by 0.1 D from 2.5 D? ['D' stands for dioptre]"),
  opts("0.01", "0.40", "0.04", "0.1"),
  ["C"],
  p(r"\(P = \frac{1}{f}\)",
    r"\(f = \frac{1}{P}\)",
    r"\(f_1 = \frac{1}{11} = 10\) m, \(f_2 = \frac{1}{2.5} = 0.4\) m",
    r"\(\frac{\Delta f}{f} = \frac{f_2 - f_1}{f_1} = \left(\frac{f_2}{f_1} - 1\right) = \left(\frac{p_1}{p_2} - 1\right) = \left(\frac{2.6}{2.5} - 1\right) = 0.04\)"),
  note="The source's working has wrong focal lengths (f₁ = 1/11 = 10 m; they should be 1/2.5 = 0.4 m and 1/2.6 ≈ 0.385 m). The relative decrease is (0.4 − 0.385)/0.4 ≈ 0.04, so the answer is right.")

q(42, "Oscillations",
  p(r"A particle is executing simple harmonic motion with time period 2 s and amplitude 1 cm. If D and d are the total distance and displacement covered by the particle in 12.5 s, then \(\frac{D}{d}\) is"),
  opts("10", r"\(\frac{16}{5}\)", "25", r"\(\frac{15}{4}\)"),
  ["C"],
  p(img(42, 8, (170, 845, 595, 897), "number line with x = −1 cm, x = 0 and x = 1 cm"),
    "12 second + 0.5 second",
    r"Distance \(= \frac{4}{2} \times 12 + \frac{4}{2} \times 0.5 = 24 + 1 = 25\) cm",
    "Displacement = 1 cm",
    r"\(\frac{\text{Distance}}{\text{Displacement}} = \frac{25}{1}\)"))

q(43, "Wave Optics",
  p("The Young's double slit interference experiment is performed using light consisting of 480 nm and 600 nm wavelengths to form interference patterns. The least number of the bright fringes of 480 nm light that are required for the first coincidence with the bright fringes formed by 600 nm light is"),
  opts("6", "8", "4", "5"),
  ["D"],
  p(r"\(\lambda_1 = 480\) nm",
    r"\(\lambda_2 = 600\) nm",
    r"\(n_1 = ?\)",
    r"\(y = n_1\lambda_1 = n_2\lambda_2\)",
    r"\(\Rightarrow \frac{n_1}{n_2} = \frac{600}{480} = \frac{5}{4}\)",
    r"\(n_1 = 5\)"))

at(9)

q(44, "Mechanical Properties of Fluids",
  p("The amount of work done to break a big water drop of radius 'R' into 27 small drops of equal radius is 10 J. The work done required to break the same big drop into 64 small drops of equal radius will be"),
  opts("5 J", "15 J", "10 J", "20 J"),
  ["B"],
  p(r"\(27 \times \frac{4}{3}\pi r^3 = \frac{4}{3}\pi R^3\)",
    r"\(r = \frac{R}{3}\)",
    r"initial surface area \(= 4\pi R^2\)",
    r"Final surface area \(= 4\pi r^2 \times 27\)",
    r"Change in surface area \(= 4\pi(27r^2 - R^2) = 4\pi\left(27\left(\frac{R}{3}\right)^2 - R^2\right) = 8\pi R^2\)",
    r"Work done by External Agent \(= T \times 8\pi R^2 = 10\) ...... (i)",
    r"\(64 \times \frac{4}{3}\pi r^3 = \frac{4}{3}\pi R^3 \Rightarrow r = \frac{R}{4}\)",
    r"change in surface area \(= 4\pi(64r^2 - R^2) = 4\pi\left(64\left(\frac{R}{4}\right)^2 - R^2\right) = 12\pi R^2\)",
    r"Work done by External Agent \(= T \times 12\pi R^2 = 12 \times \frac{10}{8} = 15\) J"))

q(45, "Mechanical Properties of Fluids",
  p(r"An air bubble of radius 0.1 cm lies at a depth of 20 cm below the free surface of a liquid of density 1000 kg/m\(^3\). If the pressure inside the bubble is 2100 N/m\(^2\) greater than the atmospheric pressure, then the surface tension of the liquid in SI unit is (use g = 10 m/s\(^2\))"),
  opts("0.05", "0.02", "0.25", "0.1"),
  ["A"],
  p(r"\((P_0 + 2100) - (P_0 + \rho gh) = \frac{2T}{R}\)",
    r"\(2100 - 1000 \times 10 \times .2 = \frac{2T}{R}\)",
    r"\(100 = \frac{2T}{R}\)",
    r"\(T = R \times \frac{100}{2} = \frac{0.1}{100} \times \frac{100}{2} = 0.05\) N/m"))

at(10)

q(46, "Current Electricity",
  p(r"A wire of resistance \(9\ \Omega\) is bent to form an equilateral triangle. Then the equivalent resistance across any two vertices will be ______ ohm."),
  [], {"value": 2, "tolerance": 0},
  p(img(46, 10, (165, 215, 480, 445), "triangle with a 3 Ω resistance on each side, terminals at the two ends of the base"),
    r"\(\frac{1}{R_{eq}} = \frac{1}{3} + \frac{1}{6}\)",
    r"\(R_{eq} = 2\ \Omega\)"))

q(47, "Thermodynamics",
  p(r"The temperature of 1 mole of an ideal monoatomic gas is increased by \(50^\circ\)C at constant pressure. The total heat added and change in internal energy are \(E_1\) and \(E_2\), respectively. If \(\frac{E_1}{E_2} = \frac{x}{9}\) then the value of x is ______"),
  [], {"value": 15, "tolerance": 0},
  p(r"\(Q = nC_p\Delta T\)",
    r"\(E_1 = Q = \left(\frac{5}{2}R\right)(\Delta T)\)",
    r"\(E_2 = \Delta u = 1\left(\frac{3}{2}R\right)(\Delta T)\)",
    r"\(\frac{E_1}{E_2} = \frac{5}{3} = \frac{x}{9}\)",
    r"\(x = 15\)"))

q(48, "Electric Charges and Fields",
  p(r"A square loop of sides a = 1 m is held normally in front of a point charge q = 1C. The flux of the electric field through the shaded region is \(\frac{5}{p} \times \frac{1}{\varepsilon_0}\frac{\text{Nm}^2}{\text{C}}\), where the value of p is ______.",
    img(48, 10, (455, 1065, 720, 1300), "square loop of side a divided into quarters with part of it shaded; a/2 marked on the left edge; the point charge q lies on the axis through the centre", level=200)),
  [], {"value": 48, "tolerance": 0},
  p(r"\(\phi = \frac{q}{6\varepsilon_0} \times \left(\frac{5}{8}\right) = \frac{5}{48}\frac{(1)}{\varepsilon_0}\)",
    r"\(\therefore p = 48\)"),
  status="NEEDS_REVIEW",
  note="The text does not give the distance of q from the loop; the solution takes the flux through the whole square as q/6ε₀, i.e. q at distance a/2 from the centre (the figure's a/2 label is drawn along the edge). Shaded part = 5/8 of the square, so p = 48 on that reading.")

at(11)

q(49, "Moving Charges and Magnetism",
  p(r"A current of 5A exists in a square loop of side \(\frac{1}{\sqrt{2}}\) m. Then the magnitude of the magnetic field B at the centre of the square loop will be \(p \times 10^{-6}\) T. where, value of p is ______. [Take \(\mu_0 = 4\pi \times 10^{-7}\ \text{T m A}^{-1}\)]."),
  [], {"value": 8, "tolerance": 0},
  p(r"\(4 \times \frac{\mu_0 I}{4\pi\frac{a}{2}}\left[\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}\right] = \frac{2\mu_0 I\sqrt{2}}{\pi a} = 2\sqrt{2}\frac{\mu_0 I}{\pi a} = 2\sqrt{2} \times 4 \times 10^{-7} \times \frac{5}{\left(\frac{1}{\sqrt{2}}\right)}\)",
    r"\(= 80 \times 10^{-7}\)",
    r"\(= 8 \times 10^{-6}\)"))

q(50, "Experimental Skills",
  p(r"The least count of a screw gauge is 0.01 mm. If the pitch is increased by 75% and number of divisions on the circular scale is reduced by 50%, the new least count will be ______ \(\times 10^{-3}\) mm"),
  [], {"value": 35, "tolerance": 0},
  p(r"\(LC = \frac{\text{Pitch}}{\text{No. of Division}} = \frac{P}{N}\)",
    r"\(LC' = \frac{1.75P}{0.5N} = \frac{1.75}{0.5}LC = \frac{1.75}{0.5} \times 0.01\) mm",
    r"\(= \frac{7}{2} \times .01 = 3.5 \times .01 = 35 \times 10^{-3}\)"))


paper.save()
