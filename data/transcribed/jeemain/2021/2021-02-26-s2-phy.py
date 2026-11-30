"""26 Feb 2021 Shift 2, Physics (Q1-Q20 single choice, then the ten numerical questions as Q21-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-02-26-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The paper prints its numerical-value questions as 1-10 again, after the single-choice 1-20; they are numbered 21-30 here so that no two questions share a number."

at(2)

q(1, "Kinetic Theory",
  p(r"The internal energy (U), pressure (P) and volume (V) of an ideal gas are related as \(U = 3PV + 4\)."),
  opts("monoatomic only", "Polyatomic only", "either monoatomic or diatomic", "diatomic only"),
  ["B"],
  p(r"We know that \(dU = \frac{f}{2}nRdT\)",
    r"\(U = 3PV + 4\)",
    r"\(U = 3nRT + 4\) (\(\because\) \(PV = nRT\))",
    r"\(dU = 3nRdT\)",
    r"\(\frac{f}{2} = 3\)",
    r"\(f = 6\)",
    "triatomic"))

q(2, "Units and Measurement",
  p(r"If 'C' and 'V' represent capacity and voltage respectively then what are the dimensions of \(\lambda\) where \(C/V = \lambda\)?"),
  opts(r"\([M^{-2}L^{-4}I^{3}T^{7}]\)", r"\([M^{-2}L^{-3}I^{2}T^{6}]\)", r"\([M^{-1}L^{-3}I^{-2}T^{7}]\)", r"\([M^{-3}L^{-4}I^{3}T^{7}]\)"),
  ["A"],
  p(r"\(\frac{C}{V} = \frac{Q}{V(V)} = \frac{Q}{V^2} = \frac{Q}{\left(\frac{W}{Q}\right)^2} = \frac{Q^3}{W^2}\)",
    r"\(= \frac{(AT)}{\left[\frac{\text{Work}}{Q}\right]^2} = \frac{(AT)^3}{[ML^2T^{-2}]^2}\)",
    r"\(= \frac{A^3T^3}{M^2L^4T^{-4}} = M^{-2}L^{-4}T^7A^3\)"))

at(3)

q(3, "Laws of Motion",
  p(r"An inclined plane making an angle of 30&deg; with the horizontal is placed in a uniform horizontal electric field 200 \(\frac{N}{C}\) as shown in the figure. A body of mass 1 kg and charge 5 mC is allowed to slide down from rest at a height of 1 m. If the coefficient of friction is 0.2, find the time taken by the body to reach the bottom.",
    r"[g = 9.8 m/s<sup>2</sup>; \(\sin 30^\circ = \frac{1}{2}\); \(\cos 30^\circ = \frac{\sqrt{3}}{2}\)]",
    img(3, 3, (473, 365, 717, 510), "an inclined plane of angle 30 degrees with a block of mass 1 kg and charge 5 mC on it, a horizontal electric field E = 200 N/C pointing to the right, and the height 1 m marked on the right")),
  opts("2.3 s", "0.46 s", "1.3 s", "0.92 s"),
  ["C"],
  p(img(3, 3, (170, 605, 530, 805), "free-body diagram of the block on the 30 degree incline: normal force N, friction f and qE cos 30 degrees up the incline, mg sin 30 degrees down the incline, and qE sin 30 degrees plus mg cos 30 degrees into the incline"),
    r"\(N = qE\sin 30^\circ + mg\cos 30^\circ\)",
    r"\(N = 5 \times 10^{-3} \times 200 \times \frac{1}{2} + 1 \times 10 \times \frac{\sqrt{3}}{2}\)",
    r"\(N = 9.16\)",
    "Acceleration",
    r"\(a = \frac{mg\sin 30^\circ - qE\cos 30^\circ - \mu N}{m}\)",
    r"\(a = \frac{5 - 0.866 - 1.832}{1}\)",
    r"\(a = 2.302\)",
    r"\(t = \sqrt{\frac{2\ell}{a}} = \sqrt{\frac{2 \times 2}{2.302}}\)",
    r"\(t = 1.31\)"))

at(4)

q(4, "Current Electricity",
  p(r"A wire of 1 \(\Omega\) has a length of 1 m. It is stretched till its length increase by 25%. The percentage change in resistance to the nearest integer is:"),
  opts("76%", "25%", "12.5%", "56%"),
  ["D"],
  p(r"\(\ell' = \ell + \frac{\ell}{4} = \frac{5\ell}{4}\)",
    r"\(A'\ell' = A\ell\)",
    r"\(A' = \frac{A\ell}{\frac{5\ell}{4}}\)",
    r"\(A' = \frac{4A}{5}\)",
    r"\(R' = \rho\frac{\left(\frac{5\ell}{4}\right)}{\frac{4A}{5}} = \frac{25}{16}\frac{\rho\ell}{A}\)",
    r"% change in (R) \(= \frac{R'-R}{R} = \left(\frac{25}{16} - 1\right) \times 100 = \frac{9}{16} \times 100 = 56.25\%\)"))

q(5, "Laws of Motion",
  p(r"Two masses A and B, each of mass M are fixed together by a massless spring. A force acts on the mass B as shown in figure. If the mass A starts moving away from mass B with acceleration 'a', then the acceleration of mass B will be:",
    img(5, 4, (482, 836, 710, 884), "mass B on the left with the force F pointing left, joined by a spring to mass A on the right")),
  opts(r"\(\frac{MF}{F + ma}\)", r"\(\frac{F - Ma}{M}\)", r"\(\frac{Ma - F}{M}\)", r"\(\frac{F + Ma}{M}\)"),
  ["B"],
  p(img(5, 4, (170, 1040, 600, 1135), "free-body diagram: mass B (mass M, acceleration a_B, force F to the left, spring force kx to the right) and mass A (mass M, acceleration a to the left, spring force kx to the left)"),
    r"\(a_A = \frac{kx}{M}\)",
    r"\(a_B = \frac{F - kx}{M}\)",
    r"\(a_B = \frac{F - Ma}{M}\)",
    r"\(a_B = \frac{F}{M} - a\)"),
  note="The answer line is blank in the source ('Ans. ()'); the working ends at a_B = F/M - a, which is option (2).")

at(5)

q(6, "Atoms",
  p(r"The recoil speed of a hydrogen atom after it emits a photon in going from n = 5 state to n = 1 state will be:"),
  opts("4.34 m/s", "4.17 m/s", "2.19 m/s", "3.25 m/s"),
  ["B"],
  p(img(6, 5, (195, 295, 560, 435), "an atom (circle) moving to the right with velocity v and a photon emitted to the left"),
    "Conservation of momentum",
    r"\(mv = \frac{h}{\lambda}\)",
    r"\(v = \frac{h}{\lambda m} = \frac{h}{\frac{25}{24R}m}\)",
    r"\(v = \frac{24hR}{25m} = 4.17\) m/s",
    r"\(\frac{1}{\lambda} = R\left(1 - \frac{1}{25}\right)\)",
    r"\(\lambda = \frac{25}{24R}\)"))

q(7, "System of Particles and Rotational Motion",
  p(r"A cord is wound round the circumference of wheel of radius r. The axis of the wheel is horizontal and the moment of inertia about it is I. A weight mg is attached to the cord at the end. The weight falls from rest. After falling through a distance 'h', the square of angular velocity of wheel will be:"),
  opts(r"\(\frac{2gh}{I + mr^2}\)", r"\(\frac{2mgh}{I + 2mr^2}\)", r"\(\frac{2mgh}{I + mr^2}\)", r"\(2gh\)"),
  ["C"],
  p("Apply conservation of energy",
    r"\(mgh = \frac{1}{2}mv^2 + \frac{1}{2}I\omega^2\)",
    r"\(mgh = \frac{1}{2}m(r^2\omega^2) + \frac{1}{2}I\omega^2\)",
    r"\(\omega^2 = \frac{2mgh}{mr^2 + I}\)"))

q(8, "Mechanical Properties of Solids",
  p(r"The length of metallic wire is \(\ell_1\) when tension in it is \(T_1\). It is \(\ell_2\) when the tension is \(T_2\). The original length of the wire will be:"),
  opts(r"\(\frac{T_1\ell_1 - T_2\ell_2}{T_2 - T_1}\)", r"\(\frac{\ell_1 + \ell_2}{2}\)", r"\(\frac{T_2\ell_1 + T_1\ell_2}{T_1 + T_2}\)", r"\(\frac{T_2\ell_1 - T_1\ell_2}{T_2 - T_1}\)"),
  ["D"],
  p(r"\(Y = \frac{F\ell}{\Delta\ell A}\)",
    r"\(\Delta\ell = \frac{F\ell}{YA}\)",
    r"\(\ell_1 - \ell = \frac{T_1\ell}{YA},\ \ell_2 - \ell = \frac{T_2\ell}{YA}\)",
    r"\(\frac{\ell_1 - \ell}{\ell_2 - \ell} = \frac{T_1}{T_2}\)",
    r"\(\ell_1T_2 - \ell T_2 = T_1\ell_2 - T_1\ell\)",
    r"\(\ell = \frac{T_1\ell_2 - T_2\ell_1}{T_1 - T_2}\)"))

at(6)

q(9, "Waves",
  p(r"A tuning fork A of unknown frequency produces 5 beats/s/ with a fork of known frequency 340 Hz. When fork A is filed, the beat frequency decreases to 2 beats/s. What is the frequency of fork A?"),
  opts("342 Hz", "335 Hz", "338 Hz", "345 Hz"),
  ["B"],
  p(r"Beat frequency \(|f_2 - f_1| = 5\). So \(f_2 = 335\) Hz or \(f_2 = 445\) Hz",
    r"Due to filling of second tuning fork, \(f_2\) increases and according to question beat decreases. So frequency of second tuning fork is 335."),
  note="The question says 'beats/s/' (stray slash) and the working says 'f2 = 445 Hz' where 345 Hz is meant (340 + 5); the answer is unaffected.")

q(10, "Oscillations",
  p("A particle executes S.H.M., the graph of velocity as a function of displacement is:"),
  opts("a parabola", "a helix", "an ellipse", "a circle"),
  ["C"],
  p(r"\(\because V = \pm\omega\sqrt{A^2 - X^2}\)",
    r"\(V^2 = \omega^2A^2 - \omega^2X^2\)",
    r"\(\frac{X^2}{A^2} + \frac{V^2}{\omega^2A^2} = 1\)",
    "This equation represents general equation of ellipse",
    r"\(\frac{X^2}{a^2} + \frac{Y^2}{b^2} = 1\)",
    img(10, 6, (160, 1100, 580, 1370), "graph of V against X: an ellipse centred at the origin crossing the X axis at -A and A and the V axis at A omega and -A omega")))

at(7)

q(11, "Nuclei",
  p(r"A radioactive sample is undergoing \(\alpha\) decay. At any time \(t_1\), its activity is A and another time \(t_2\), the activity is \(\frac{A}{5}\). What is the average life time for the sample?"),
  opts(r"\(\frac{\ln 5}{t_2 - t_1}\)", r"\(\frac{\ln(t_2 + t_1)}{2}\)", r"\(\frac{t_2 - t_1}{\ln 5}\)", r"\(\frac{t_1 - t_2}{\ln 5}\)"),
  ["C"],
  p(r"\(\because A = A_0e^{-\lambda t}\)",
    r"Case I : \(A = A_0e^{-\lambda t_1}\) ....(1)",
    r"Case II : \(\frac{A}{5} = A_0e^{-\lambda t_2}\) ....(2)",
    "From equation (1) and (2)",
    r"\(5 = \frac{e^{-\lambda t_1}}{e^{-\lambda t_2}}\)",
    r"\(\Rightarrow 5 = e^{\lambda(t_2 - t_1)}\)",
    r"\(\Rightarrow \lambda = \frac{\ln 5}{t_2 - t_1}\)",
    r"Average life \(= \frac{1}{\lambda} = \frac{t_2 - t_1}{\ln 5}\)"))

q(12, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Draw the output signal Y in the given combination of gates.",
    img(12, 7, (277, 815, 915, 995), "input signals A and B against time t in seconds, and a logic circuit: A goes through a NAND-type gate whose output and B feed an OR-type gate, followed by a NOT gate giving Y. A is high from 0 to 2 s and from 3 to 5 s; B is high from 1 to 2 s and from 3 to 4 s")),
  opts(img(12, 7, (200, 1010, 510, 1112), "output signal that is low until 1 s, high from 1 s to 4 s, then low"),
       img(12, 7, (562, 1005, 868, 1112), "output signal that is high from 0 to 1 s, low from 1 s to 4 s, high from 4 s to 5 s"),
       img(12, 7, (200, 1140, 510, 1240), "output signal that is high from 0 to 5 s without a break"),
       img(12, 7, (562, 1140, 868, 1240), "output signal that is low throughout")),
  ["B"],
  None)

at(8)

q(13, "Oscillations",
  p("Given below are two statements:",
    "Statement I : A second's pendulum has a time period of 1 second.",
    "Statement II : It takes precisely one second to move between the two extreme positions.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Statement I is true but Statement II is false", "Both Statement I and Statement II are true", "Both Statement I and Statement II are false", "Statement I is false but Statement II is true"),
  ["D"],
  None)

q(14, "Electric Charges and Fields",
  p("Given below are two statements:",
    "Statement I : An electric dipole is placed at the centre of a hollow sphere. The flux of electric field through the sphere is zero but the electric field is not zero anywhere in the sphere.",
    r"Statement II : If R is the radius of a solid metallic sphere and Q be the total charge on it. the electric field at any point on the spherical surface of radius r(\(\lt\)R) is zero but the electric flux passing through this closed spherical surface of radius r is not zero"),
  opts("Both Statement I and Statement II is true", "Statement I is true but Statement II false", "Both Statement I and Statement II are false", "Statement I is false but Statement II is true"),
  ["B"],
  None)

q(15, "Electromagnetic Induction",
  p(r"An aeroplane, with its wings spread 10 m, is flying at a speed of 180 km/h in a horizontal direction. The total intensity of earth's field at that part is \(2.5 \times 10^{-4}\) Wb/m<sup>2</sup> and the angle of dip is 60&deg;. The emf induced between the tips of the plane wings will be_______."),
  opts("62.50 mV", "54.125 mV", "88.37 mV", "108.25 mV"),
  ["D"],
  p(r"\(B_V = B\sin 60\)",
    r"\(EMF = B_V\ell V\)",
    r"\(EMF = 2.5 \times 10^{-4} \times \frac{\sqrt{3}}{2} \times 10 \times 50\)",
    r"\(= 25 \times 25 \times \sqrt{3} \times 10^{-4} = 108.25\) mV"))

at(9)

q(16, "Motion in a Straight Line",
  p(r"A scooter accelerates from rest for time \(t_1\) at constant rate \(a_1\) and then retards at constant rate \(a_2\) for time \(t_2\) and comes to rest. The correct value of \(\frac{t_1}{t_2}\) will be:"),
  opts(r"\(\frac{a_2}{a_1}\)", r"\(\frac{a_1 + a_2}{a_1}\)", r"\(\frac{a_1}{a_2}\)", r"\(\frac{a_1 + a_2}{a_2}\)"),
  ["A"],
  p(img(16, 9, (570, 345, 915, 575), "velocity-time graph: velocity rises linearly from zero at angle alpha to V max over time t1, then falls linearly to zero at angle beta over time t2"),
    r"\(\tan\alpha = \frac{V_{max}}{t_1}\)",
    r"\(a_1 = \frac{V_{max}}{t_1}\)",
    r"\(\tan\beta = \frac{V_{max}}{t_2}\)",
    r"\(a_2 = \frac{V_{max}}{t_2}\)",
    r"\(\frac{a_1}{a_2} = \frac{t_2}{t_1}\)",
    r"\(\frac{t_1}{t_2} = \frac{a_2}{a_1}\)"))

q(17, "Motion in a Plane",
  p(r"The trajectory of a projectile in a vertical plane is \(y = \alpha x - \beta x^2\), where \(\alpha\) and \(\beta\) are constants and x & y are respectively the horizontal and vertical distance of the projectile from the point of projection. The angle of projection \(\theta\) and the maximum height attained H are respectively given by:"),
  opts(r"\(\tan^{-1}\alpha,\ \frac{4\alpha^2}{\beta}\)", r"\(\tan^{-1}\beta,\ \frac{\alpha^2}{2\beta}\)", r"\(\tan^{-1}\left(\frac{\beta}{\alpha}\right),\ \frac{\alpha^2}{\beta}\)", r"\(\tan^{-1}\alpha,\ \frac{\alpha^2}{4\beta}\)"),
  ["D"],
  p(r"\(y = \alpha x - \beta x^2\)",
    r"\(y = \alpha x\left(1 - \frac{x}{\alpha/\beta}\right)\)",
    "compare with",
    r"\(y = x\tan\theta\left(1 - \frac{x}{R}\right)\)",
    r"\(\tan\theta = \alpha\)",
    r"\(\theta = \tan^{-1}\alpha\)",
    r"\(\frac{R}{H} = \frac{4}{\tan\theta}\)",
    r"\(H = \frac{R\tan\theta}{4}\)",
    r"\(H = \frac{\alpha^2}{4\beta}\)"))

at(10)

q(18, "Ray Optics and Optical Instruments",
  p("Given below are two statements : one is labeled as Assertion A and the other is labeled as Reason R.",
    "Assertion A : For a simple microscope, the angular size of the object equals the angular size of the image.",
    "Reason R : Magnification is achieved as the small object can be kept much closer to the eye than 25 cm and hence it subtends a large angle",
    "In the light of the above statement chose the most appropriate answer from the options"),
  opts("A is true but R is false", "A is false but R is true", "Both A and R are true but R is NOT the correct explanation of A", "Both A and R are true and R is the correct explanation of A"),
  ["D"],
  None)

q(19, "Ray Optics and Optical Instruments",
  p(r"The incident ray, reflected ray and the outward drawn normal are denoted by the unit vectors \(\vec{a}\), \(\vec{b}\) and \(\vec{c}\) respectively. Then choose the correct relation for these vectors."),
  opts(r"\(\vec{b} = \vec{a} - \vec{c}\)", r"\(\vec{b} = \vec{a} - 2(\vec{a}\cdot\vec{c})\vec{c}\)", r"\(\vec{b} = \vec{a} + 2\vec{c}\)", r"\(\vec{b} = 2\vec{a} + \vec{c}\)"),
  ["B"],
  p(r"As we know \(\hat{r} = \hat{i} - 2(\hat{i}\cdot\hat{n})\hat{n}\)"))

q(20, "Alternating Current",
  p("Find the peak current and resonant frequency of the following circuit (as shown in figure).",
    img(20, 10, (473, 780, 715, 930), "series circuit of a 100 mH inductor, a 100 microfarad capacitor and a 120 ohm resistor with an AC source V = 30 sin 100t")),
  opts("0.2 A and 50 Hz", "0.2 A and 100 Hz", "2 A and 50 Hz", "2 A and 100 Hz"),
  ["A"],
  p(r"\(i = \frac{V}{Z}\)",
    r"\(i = \frac{V}{\sqrt{R^2 + (X_C - X_L)^2}}\)",
    r"\(i = \frac{30}{\sqrt{120^2 + \left(\frac{1}{100 \times 100 \times 10^{-6}} - 100 \times 100 \times 10^{-3}\right)^2}}\)",
    r"\(i = \frac{30}{\sqrt{120^2 + (100 - 10)^2}}\)",
    r"\(i = \frac{30}{\sqrt{120^2 + (90)^2}}\)",
    r"\(i = \frac{30}{150} = 0.2\) A",
    r"\(\omega = \frac{1}{\sqrt{LC}}\)",
    r"\(\omega = \frac{1}{\sqrt{100 \times 10^{-3} \times 100 \times 10^{-6}}}\)",
    r"\(\omega = \sqrt{10^5}\)",
    r"\(\omega = 100\pi\)",
    r"\(f = 50\) Hz"))

at(11)

q(21, "Thermodynamics",
  p(r"1 mole of rigid diatomic gas performs a work of \(\frac{Q}{5}\) when heat Q is supplied to it. the molar heat capacity of the gas during this transformation is \(\frac{xR}{8}\). The value of x is _______.",
    "[R = universal gas constant]"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(\Delta U = Q - W\)",
    r"\(= Q - \frac{Q}{5} = \frac{4Q}{5}\)",
    r"\(\Delta T = \frac{\Delta U}{nC_V} = \frac{\frac{4Q}{5}}{1 \times \frac{5R}{2}} = \frac{8Q}{25R}\)",
    r"\(C = \frac{\Delta Q}{n\Delta T} = \frac{Q}{1 \times \frac{8Q}{25R}} = \frac{25R}{8}\); \(x = 25\)"),
  note=NUM_NOTE)

q(22, "Oscillations",
  p(r"Time period of a simple pendulum is T. The time taken to complete 5/8 oscillations starting from mean position is \(\frac{\alpha}{\beta}\)T. The value of \(\alpha\) is________."),
  [],
  {"value": 7, "tolerance": 0},
  p("Total distance in one oscillation is 4A",
    r"Distance covered \(= \frac{5}{8} \times 4A = \frac{5}{2}A\)",
    r"Now time required to cover \(\frac{5}{2}A = 2A + \frac{A}{2}\) distance from mean position is \(\frac{T}{2} + \frac{T}{12} = 7\frac{T}{12} = \frac{\alpha}{\beta}T\)",
    r"hence \(\alpha = 7\)"),
  note=NUM_NOTE)

at(12)

q(23, "Oscillations",
  p(r"A particle executes S.H.M. with amplitude 'a' and time period 'T'. The displacement of the particle when its speed is half of maximum speed is \(\frac{\sqrt{x}a}{2}\). The value of x is__________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\because v = \omega\sqrt{A^2 - X^2}\)",
    r"\(\Rightarrow \frac{\omega A}{2} = \omega\sqrt{A^2 - X^2}\)",
    r"\(\Rightarrow \frac{A^2}{4} = A^2 - X^2\)",
    r"\(X = \pm\frac{\sqrt{3}}{2}A\)"),
  note=NUM_NOTE)

q(24, "Gravitation",
  p("In the reported figure of earth, the value of acceleration due to gravity is same at point A and C but it is smaller then that of its value at point B (surface of the earth). The value of OA : AB will be x : y. The value of x is_______",
    img(24, 12, (516, 630, 675, 855), "the Earth of radius R = 6400 km with centre O; points A (inside, on the line from O), B (on the surface) and C (3200 km above B) lie on one vertical line")),
  [],
  {"value": 4, "tolerance": 0},
  p(img(24, 12, (185, 935, 510, 1154), "the Earth of radius R = 6400 km with centre O and points A, B on the radius and C 3200 km beyond B, with OA marked beta and AB marked alpha"),
    r"\(E_A = E_C\)",
    r"\(\frac{GM}{(6400 + 3200)^2} = \frac{GM}{(6400)^3}\beta\)",
    r"\(\beta = \frac{8}{9} \times 3200\)",
    r"\(\alpha = R - \beta\)",
    r"\(\alpha = 6400 - \frac{8}{9} \times 3200 = \frac{10}{9} \times 3200\); \(\frac{\alpha}{\beta} = \frac{10}{8} = \frac{5}{4}\)"),
  note=NUM_NOTE + " The working's first line reads E_A = E_B where E_A = E_C is meant (the equation is gravity at C equal to gravity at A). Its ratio alpha/beta = 5/4 is AB/OA, so OA : AB = 4 : 5 and x = 4, matching the printed answer.")

at(13)

q(25, "Dual Nature of Radiation and Matter",
  p(r"Two streams of photons, possessing energies equal to twice and ten times the work function of metal are incident on the metal surface successively. The value of ratio of maximum velocities of the photoelectrons emitted in the two respective cases is x : y. The value of x is_______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"As \(E = \phi + \frac{1}{2}mv_{max}^2\)",
    r"\(E_1 = 2\phi = \phi + \frac{1}{2}mv_1^2 \Rightarrow 2\phi = mv_1^2\)",
    r"\(E_2 = 10\phi = \phi + \frac{1}{2}mv_2^2 \Rightarrow 18\phi = mv_2^2\)",
    r"\(\frac{v_1^2}{v_2^2} = \frac{1}{9}\)",
    r"\(\frac{v_1}{v_2} = \frac{1}{3}\)",
    r"Thus \(x = 1\)"),
  note=NUM_NOTE + " The answer line prints '(1)' (with brackets) and the working's last line says 'alpha = 1' where x = 1 is meant.")

q(26, "Ray Optics and Optical Instruments",
  p(r"A point source of light s, placed at a distance 60 cm infront of the centre of a plane mirror of width 50 cm, hangs vertically on a wall. A man walks infront of the mirror along a line parallel to the mirror at a distance 1.2 m from it (see in the figure). The distance between the extreme points where he can see the image of the light source in the mirror is_________cm.",
    img(26, 13, (453, 705, 736, 862), "a plane mirror of width 50 cm on a wall at the left, a point source S 60 cm in front of its centre, and the line along which the man walks 1.2 m from the mirror")),
  [],
  {"value": 150, "tolerance": 0},
  p(img(26, 13, (180, 945, 610, 1290), "ray diagram: source O 60 cm in front of the mirror edge AB (50 cm), image I 60 cm behind the mirror, and the walking line CD at 120 cm from the mirror with extreme points C and D, length d"),
    r"In \(\triangle\) ABI & \(\triangle\) CDI",
    r"\(\frac{60}{180} = \frac{50}{d}\); \(d = 150\) cm"),
  note=NUM_NOTE)

at(14)

q(27, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"If the highest frequency modulating a carrier is 5 KHz, then the number of AM broadcast stations accommodated in a 90 KHz. bandwidth are_______."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"Band width \(= 2f = 10\) KHz",
    r"Number of AM broadcast stations \(= \frac{90}{10} = 9\)"),
  note=NUM_NOTE + " Amplitude-modulation bandwidth (communication systems) has no chapter of its own in the taxonomy, so it is filed under the electronics chapter.")

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The zener diode has a \(V_z = 30\) V. The current passing through the diode for the following circuit is_____mA.",
    img(28, 14, (450, 422, 740, 557), "circuit: a 90 V battery in series with a 4 k resistor, feeding a zener diode in parallel with a 5 k resistor")),
  [],
  {"value": 9, "tolerance": 0},
  p(r"Current through 5k\(\Omega = \frac{30}{5\text{k}\Omega} = 6\) mA",
    r"Current through 4\(\Omega\)k \(= \frac{60}{4\text{k}\Omega} = 15\) mA",
    "Current through zener diode = 15 &minus; 6 = 9 mA"),
  note=NUM_NOTE)

q(29, "Thermodynamics",
  p(r"The volume V of a given mass of monoatomic gas changes with temperature T according to the relation \(V = KT^{\frac{2}{3}}\). The workdone when temperature change by 90 K will be xR. the value of x is_______.",
    "[R = universal gas constant]"),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(V = KT^{2/3}\)",
    r"\(V = K\left(\frac{PV}{nR}\right)^{2/3}\)",
    r"\(P^{\frac{2}{3}}V^{\frac{2}{3}-1} = \) constant",
    r"\(P^{\frac{2}{3}}V^{-\frac{1}{3}} = \) constant",
    r"\(PV^{-\frac{1}{2}} = \) constant",
    r"\(W = \frac{R(T_1 - T_2)}{1 - \eta}\)",
    r"\(= \frac{R(90)}{1 + \frac{1}{2}} = \frac{R(90)}{3/2} = 60R\)"),
  note=NUM_NOTE + " The answer is printed as '(60)'.")

at(15)

q(30, "Electrostatic Potential and Capacitance",
  p(r"27 similar drops of mercury are maintained at 10 V each. All these spherical drops combine into a single big drop. The potential energy of the bigger drop is_______times that of a smaller drop."),
  [],
  {"value": 243, "tolerance": 0},
  p(r"R \(\rightarrow\) radius of bigger drop",
    r"r \(\rightarrow\) radius of small drop",
    r"Volume<sub>bigger drop</sub> = 27 Volume<sub>smaller drop</sub>",
    r"\(\frac{4}{3}\pi R^3 = 27\ \frac{4}{3}\pi r^3\)",
    r"\(R = 3r\)",
    r"\(U_{\text{bigger drop}} = \frac{3}{5}\frac{KQ^2}{R}\)",
    r"\(= \frac{3}{5}\frac{K(27q)^2}{3r}\)",
    r"\(= \frac{3}{5}\frac{Kq^2}{r}\left(\frac{3^6}{3}\right)\)",
    r"\(= 243\ U_{\text{smaller drop}}\)"),
  note=NUM_NOTE)

paper.save()
