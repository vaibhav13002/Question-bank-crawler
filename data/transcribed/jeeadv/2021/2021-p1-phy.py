"""JEE Advanced 2021 Paper 1, Physics (Q1 - Q19 as printed), from Resonance's questions-and-solutions PDF; answers are Resonance's (not the official final key)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(4)

q(1, "Experimental Skills",
  p(r"The smallest division on the main scale of a Vernier calipers is 0.1 cm. Ten divisions of the Vernier scale correspond to nine divisions of the main scale. The figure below on the left shows the reading of this calipers with no gap between its two jaws. The figure on the right shows the reading with a solid sphere held between the jaws. The correct diameter of the sphere is",
    img(1, 4, (310, 650, 890, 835), "two Vernier calipers readings: on the left with the jaws closed, main scale 0 to 1 with the Vernier zero at the main-scale zero and Vernier 10 near the main-scale 1; on the right with the sphere held, main scale 3 to 4 with the Vernier zero just past the 3.1 cm mark")),
  opts("3.07 cm", "3.11 cm", "3.15 cm", "3.17 cm"),
  ["C"],
  p(r"MSD = 1 mm",
    r"10 VSD = 9 MSD",
    r"VSD \(= \frac{9}{10}\) MSD \(= 0.9 \times 1\) mm \(= 0.9\) mm",
    r"Least count = MSD \(-\) VSD \(= 1 - 0.9 = 0.1\) mm",
    r"zero error = main scale reading + (vernier scale reading) \(\times\) (Least count) \(= -1\) mm + (6)(0.1) \(= -0.4\) mm",
    r"Measured width of the block = main scale reading + (vernier scale reading) \(\times\) (Least count) \(= 31\) mm + (1)(0.1) \(= 31.1\) mm",
    r"Actual thickness = measured width \(-\) zero error \(= 31.1\) mm \(-\) (\(-0.4\) mm) \(= 31.5\) mm \(= 3.15\) cm"))

at(5)

q(2, "Thermodynamics",
  p(r"An ideal gas undergoes a four step cycle as shown in the \(P-V\) diagram below. During this cycle, heat is absorbed by the gas in",
    img(2, 5, (500, 195, 780, 382), "a rectangular P-V cycle: step 1 to the right at constant pressure on top, step 2 downward at constant volume on the right, step 3 to the left at constant pressure at the bottom, step 4 upward at constant volume on the left")),
  opts("steps 1 and 2", "steps 1 and 3", "steps 1 and 4", "steps 2 and 4"),
  ["C"],
  p(r"Step 1: \(P\) = constant. Volume increases so, temperature increases. Hence, heat given.",
    r"Step 2: \(V\) = constant. Pressure decreases, so temperature decreases. Hence, heat released.",
    r"Step 3: \(P\) = constant. Volume decreases so, temperature decreases. Hence, heat released.",
    r"Step 4: \(V\) = constant. Pressure increases, so temperature increases. Hence heat given."))

q(3, "Ray Optics and Optical Instruments",
  p(r"An extended object is placed at point O, 10 cm in front of a convex lens \(L_1\) and a concave lens \(L_2\) is placed 10 cm behind it, as shown in the figure. The radii of curvature of all the curved surfaces in both the lenses are 20 cm. The refractive index of both the lenses is 1.5. The total magnification of this lens system is",
    img(3, 5, (420, 905, 780, 1075), "an object arrow at O on the axis, 10 cm in front of a convex lens L1, with a concave lens L2 a further 10 cm behind it")),
  opts("0.4", "0.8", "1.3", "1.6"),
  ["B"],
  p(r"\(\frac{1}{f_{\text{convex}}} = \left(\frac{3}{2} - 1\right)\left(\frac{1}{+20} - \frac{1}{-20}\right) = \frac{1}{2} \times \frac{2}{20}\)",
    r"\(f_{\text{convex}} = 20\) cm",
    r"\(\frac{1}{f_{\text{concave}}} = \left(\frac{3}{2} - 1\right)\left(\frac{1}{-20} - \frac{1}{+20}\right)\)",
    r"\(f_{\text{concave}} = -20\) cm",
    r"Using lens equation for convex: \(\frac{1}{v_1} - \frac{1}{-10} = \frac{1}{20}\)",
    r"\(\frac{1}{v_1} = \frac{1}{20} - \frac{1}{10} = -\frac{1}{20}\)",
    r"\(v_1 = -20\)",
    r"Using lens equation for concave: \(\frac{1}{v} - \frac{1}{-10-20} = \frac{1}{-20}\)",
    r"\(\frac{1}{v} + \frac{1}{30} = \frac{1}{-20}\)",
    r"\(\frac{1}{v} = -\frac{1}{20} - \frac{1}{30} = \frac{-5}{60}\)",
    r"\(v = -12\)",
    r"Now \(m_1 = +\frac{v_1}{u} = \frac{-20}{-10} = +2\)",
    r"\(m_2 = \frac{-12}{-30} = \frac{12}{30} = \frac{4}{10}\)",
    r"Total magnification \(m = m_1 \times m_2 = 0.8\)"))

at(6)

q(4, "Nuclei",
  p(r"A heavy nucleus \(Q\) of half-life 20 minutes undergoes alpha-decay with probability of 60% and beta-decay with probability of 40%. Initially, the number of \(Q\) nuclei is 1000. The number of alpha-decays of \(Q\) in the first one hour is"),
  opts("50", "75", "350", "525"),
  ["D"],
  p(img(4, 6, (180, 935, 370, 1090), "the nucleus Q decaying by alpha with 60 percent and by beta with 40 percent"),
    r"Initially \(Q = 1000 = N\)",
    r"Half-life of \(Q = 20\) minutes",
    r"After 1 hr = 20 + 20 + 20 minutes, i.e., after 3 half lives",
    r"No. of nuclei left, \(n = \frac{N}{2^3} = \frac{1000}{2^3} = 125\)",
    r"No. of nuclei decayed \(= 1000 - 125 = 875\)",
    r"So, no. of nuclei decayed by \(\alpha\) decay \(= 875 \times 0.6 = 525\)"))

at(7)

q(5, "System of Particles and Rotational Motion",
  p(r"A projectile is thrown from a point O on the ground at an angle \(45^\circ\) from the vertical and with a speed \(5\sqrt{2}\) m/s. The projectile at the highest point of its trajectory splits into two equal parts. One part falls vertically down to the ground, 0.5 s after the splitting. The other part, \(t\) seconds after the splitting, falls to the ground at a distance \(x\) meters from the point O. The acceleration due to gravity \(g = 10\) m/s<sup>2</sup>.",
    r"The value of \(t\) is ____."),
  [], {"value": 0.5, "tolerance": 0.01},
  p(img(5, 7, (170, 740, 490, 865), "a projectile launched from the ground at 45 degrees with speed V, reaching its highest point at height h where it splits into m1 and m2, m2 moving horizontally with V2"),
    r"At highest point of trajectory velocity of particle is \(v\cos 45^\circ\) and momentum \(= mv\cos 45^\circ = \frac{mv}{\sqrt{2}}\).",
    r"At highest point break into two masses \(m_1 = m_2 = \frac{m}{2}\).",
    r"After splitting \(m_1\) comes to rest however \(m_2\) has velocity \(v_2\).",
    r"\(P_i = mv\cos 45^\circ = \frac{mv}{\sqrt{2}}\) in horizontal direction so just after splitting \(P_f = P_i\)",
    r"\(\therefore P_f = m_2 v_2\) should be in horizontal direction",
    r"\(\therefore m_2\) has velocity in horizontal direction.",
    img(5, 7, (250, 1125, 440, 1245), "after the split, m1 at rest and m2 moving horizontally with v2, both at height h"),
    r"Both \(m_1\) and \(m_2\) have same vertical acceleration and same initial vertical velocity so both reach ground in same time.",
    r"Time for \(m_1 = 0.5\) sec (given)",
    r"\(\therefore\) time taken by \(m_2\) to reach the ground \(= 0.5\) sec"))

at(8)

q(6, "System of Particles and Rotational Motion",
  p(r"A projectile is thrown from a point O on the ground at an angle \(45^\circ\) from the vertical and with a speed \(5\sqrt{2}\) m/s. The projectile at the highest point of its trajectory splits into two equal parts. One part falls vertically down to the ground, 0.5 s after the splitting. The other part, \(t\) seconds after the splitting, falls to the ground at a distance \(x\) meters from the point O. The acceleration due to gravity \(g = 10\) m/s<sup>2</sup>.",
    r"The value of \(x\) is ____."),
  [], {"value": 7.5, "tolerance": 0.01},
  p(r"\(h = \frac{1}{2} \times gt^2 = \frac{1}{2} \times 10\,(0.5)^2\)",
    r"\(h = 1.25\) m \(= \frac{(v\sin 45^\circ)^2}{2g}\)",
    r"\(1.25 = \frac{v^2}{20 \times 2}\)",
    r"\(v^2 = 50\)",
    r"\(R = \text{Range} = \frac{v^2\sin 2\theta}{g} = \frac{50 \times \sin 90^\circ}{10} = 5\) metre",
    img(6, 8, (180, 485, 790, 650), "trajectory of the centre of mass over range R, with m1 landing at R/2 and m2 landing at x beyond the centre of mass position R"),
    r"\(X_{cm} = \frac{m_1 x_1 + m_2 x_2}{m_1 + m_2}\)",
    r"\(R = \left[\frac{mR}{2} + mx\right]\frac{1}{m + m}\)",
    r"\(2mR = \frac{mR}{2} + mx\)",
    r"\(x = \frac{3R}{2} = \frac{3}{2} \times 5 \Rightarrow \frac{15}{2} = 7.5\) metre"))

q(7, "Electrostatic Potential and Capacitance",
  p(r"In the circuit shown below, the switch S is connected to position P for a long time so that the charge on the capacitor becomes \(q_1\ \mu\)C. Then S is switched to position Q. After a long time, the charge on the capacitor is \(q_2\ \mu\)C.",
    img(7, 8, (355, 1115, 850, 1285), "a circuit with a 1 V battery between switch positions P and Q, a 1 ohm resistor, a 1 microfarad capacitor and a 2 ohm resistor leading to a 2 V battery"),
    r"The magnitude of \(q_1\) is ____."),
  [], {"value": 1.33, "tolerance": 0.01},
  p(r"At steady state current is 0 in capacitor.",
    r"(I) P connected to S: \(i_{\text{(circuit)}} = \frac{1}{3}\) Amp.",
    r"\(\therefore\) Potential across capacitor \(= 2 - \frac{2}{3} = \frac{4}{3}\) V",
    r"\(\therefore q_1 = \frac{4}{3}\ \mu\)C"))

at(9)

q(8, "Electrostatic Potential and Capacitance",
  p(r"In the circuit shown below, the switch S is connected to position P for a long time so that the charge on the capacitor becomes \(q_1\ \mu\)C. Then S is switched to position Q. After a long time, the charge on the capacitor is \(q_2\ \mu\)C.",
    img(8, 8, (355, 1115, 850, 1285), "a circuit with a 1 V battery between switch positions P and Q, a 1 ohm resistor, a 1 microfarad capacitor and a 2 ohm resistor leading to a 2 V battery"),
    r"The magnitude of \(q_2\) is ____."),
  [], {"value": 0.67, "tolerance": 0.01},
  p(r"At steady state current is 0 in capacitor.",
    r"(II) S connected to Q: \(i_{\text{(circuit)}} = \frac{2}{3}\) Amp.",
    r"\(\therefore V_C = 2 - \frac{4}{3} = \frac{2}{3}\) V",
    r"\(\therefore q_2 = \frac{2}{3}\ \mu\)C"))

q(9, "Electrostatic Potential and Capacitance",
  p(r"Two point charges \(-Q\) and \(+Q/\sqrt{3}\) are placed in the \(xy\)-plane at the origin (0, 0) and a point (2, 0), respectively, as shown in the figure. This results in an equipotential circle of radius \(R\) and potential \(V = 0\) in the \(xy\)-plane with its center at \((b, 0)\). All lengths are measured in meters.",
    img(9, 9, (425, 975, 775, 1160), "the charge minus Q at the origin and plus Q over root 3 on the x-axis, with a dashed circle drawn around the positive charge"),
    r"The value of \(R\) is ____ meter."),
  [], {"value": 1.73, "tolerance": 0.01},
  p(r"Potential at point \(P = 0\)",
    r"\(\frac{k(-Q)}{\sqrt{h^2 + k^2}} + \frac{kQ}{\sqrt{3}\sqrt{(h-2)^2 + k^2}} = 0\)",
    r"\(\frac{1}{h^2 + k^2} = \frac{1}{3[(h-2)^2 + k^2]}\)",
    r"\(3[h^2 + 4 - 4h + k^2] = h^2 + k^2\)",
    r"\(2h^2 + 2k^2 - 12h + 12 = 0 \Rightarrow h^2 + k^2 - 6h + 6 = 0\)",
    r"Equation of equipotential circle: \(x^2 + y^2 - 6x + 6 = 0\)",
    r"\((x-3)^2 + (y-0)^2 + 6 - 9 = 0\)",
    r"\((x-3)^2 + (y-0)^2 = 3\)",
    r"Centre \(= (3, 0)\)",
    r"Radius \(= \sqrt{3}\)"))

q(10, "Electrostatic Potential and Capacitance",
  p(r"Two point charges \(-Q\) and \(+Q/\sqrt{3}\) are placed in the \(xy\)-plane at the origin (0, 0) and a point (2, 0), respectively, as shown in the figure. This results in an equipotential circle of radius \(R\) and potential \(V = 0\) in the \(xy\)-plane with its center at \((b, 0)\). All lengths are measured in meters.",
    img(10, 9, (425, 975, 775, 1160), "the charge minus Q at the origin and plus Q over root 3 on the x-axis, with a dashed circle drawn around the positive charge"),
    r"The value of \(b\) is ____ meter."),
  [], {"value": 3, "tolerance": 0},
  p(r"Potential at point \(P = 0\)",
    r"\(\frac{k(-Q)}{\sqrt{h^2 + k^2}} + \frac{kQ}{\sqrt{3}\sqrt{(h-2)^2 + k^2}} = 0\)",
    r"\(\frac{1}{h^2 + k^2} = \frac{1}{3[(h-2)^2 + k^2]}\)",
    r"\(3[h^2 + 4 - 4h + k^2] = h^2 + k^2\)",
    r"\(2h^2 + 2k^2 - 12h + 12 = 0 \Rightarrow h^2 + k^2 - 6h + 6 = 0\)",
    r"Equation of equipotential circle: \(x^2 + y^2 - 6x + 6 = 0\)",
    r"\((x-3)^2 + (y-0)^2 + 6 - 9 = 0\)",
    r"\((x-3)^2 + (y-0)^2 = 3\)",
    r"Centre \(= (3, 0)\)",
    r"Radius \(= \sqrt{3}\)"))

at(11)

q(11, "System of Particles and Rotational Motion",
  p(r"A horizontal force \(F\) is applied at the center of mass of a cylindrical object of mass \(m\) and radius \(R\), perpendicular to its axis as shown in the figure. The coefficient of friction between the object and the ground is \(\mu\). The center of mass of the object has an acceleration \(a\). The acceleration due to gravity is \(g\). Given that the object rolls without slipping, which of the following statement(s) is(are) correct?",
    img(11, 11, (475, 280, 725, 510), "a circular cross-section of radius R resting on the ground with a horizontal force F applied to the right at its centre")),
  opts(r"For the same \(F\), the value of \(a\) does not depend on whether the cylinder is solid or hollow",
       r"For a solid cylinder, the maximum possible value of \(a\) is \(2\mu g\)",
       r"The magnitude of the frictional force on the object due to the ground is always \(\mu mg\)",
       r"For a thin-walled hollow cylinder, \(a = \frac{F}{2m}\)"),
  ["B", "D"],
  p(img(11, 11, (190, 755, 340, 890), "a cylinder on the ground with force F, linear acceleration a and angular acceleration alpha marked"),
    r"Hollow cylinder",
    r"\(FR = 2mR^2\alpha\)",
    r"\(\alpha = \frac{F}{2MR}\)",
    r"\(a = \alpha R = \frac{F}{2M}\)",
    r"\(F - f = ma\)",
    r"\(f = F - \frac{F}{2} = \frac{F}{2}\)",
    r"\(f \le \mu mg\)",
    r"\(\frac{F}{2} \le \mu mg\)",
    r"\(F \le 2\mu mg\)",
    r"\(a = \frac{F}{2m}\)",
    r"\(\therefore a \lt \mu g\)",
    r"Solid cylinder",
    r"\(FR = \frac{3}{2}MR^2\alpha\) ...............(1)",
    r"\(a = \frac{2F}{3MR}\)",
    r"\(a = \alpha R\) ...............(2)",
    r"\(= \frac{2F}{3M}\)",
    r"\(F - f = ma\)",
    r"\(f = F - M\left(\frac{2F}{3M}\right)\)",
    r"\(f = \frac{F}{3}\)",
    r"\(f \le \mu mg\)",
    r"\(\frac{F}{3} \le \mu mg\)",
    r"\(F \le 3\mu mg\)",
    r"\(a \le \frac{2(3\mu mg)}{3m}\)",
    r"\(a \le 2\mu g\)"),
  multi=True)

at(12)

q(12, "Ray Optics and Optical Instruments",
  p(r"A wide slab consisting of two media of refractive indices \(n_1\) and \(n_2\) is placed in air as shown in the figure. A ray of light is incident from medium \(n_1\) to \(n_2\) at an angle \(\theta\), where \(\sin\theta\) is slightly larger than \(1/n_1\). Take refractive index of air as 1. Which of the following statement(s) is(are) correct?",
    img(12, 12, (370, 1005, 835, 1185), "a slab with air above, medium n2 in a thin upper layer and medium n1 below it, and a ray going up through n1 and meeting the n1-n2 boundary at angle theta to the normal")),
  opts(r"The light ray enters air if \(n_2 = n_1\)",
       r"The light ray is finally reflected back into the medium of refractive index \(n_1\) if \(n_2 \lt n_1\)",
       r"The light ray is finally reflected back into the medium of refractive index \(n_1\) if \(n_2 \gt n_1\)",
       r"The light ray is reflected back into the medium of refractive index \(n_1\) if \(n_2 = 1\)"),
  ["B", "C", "D"],
  p(img(12, 13, (180, 135, 375, 285), "a ray in n1 meeting the n1-n2 boundary at angle theta, with n2 below the air"),
    r"\(\sin\theta\) is slightly larger than \(\frac{1}{n_1}\)",
    r"\(\sin\theta \gt \frac{1}{n_1}\)",
    r"\(n_1\sin\theta \gt 1\)",
    r"(A) if \(n_1 = n_2\), \(\sin C = \frac{1}{n_1}\)",
    r"\(\sin\theta \gt \sin C\)",
    r"\(\theta \gt C\)",
    r"TIR occurs",
    r"\(\therefore\) Light will not emerge in air.",
    r"(B) \(n_2 \lt n_1\): the light ray finally reflects back in \(n_1\)",
    img(12, 13, (180, 650, 375, 750), "for n2 less than n1 the ray refracts into n2 at a larger angle r and meets the n2-air boundary at an angle greater than the critical angle"),
    r"(C) \(n_2 \gt n_1\)",
    img(12, 13, (180, 775, 390, 905), "for n2 greater than n1 the ray refracts into n2 at angle r1 smaller than theta and meets the n2-air boundary"),
    r"\(n_1\sin\theta = n_2\sin r_1 = 1\sin c\)",
    r"\(\sin r_1 = \frac{n_1\sin\theta}{n_2}\)",
    r"\(\sin r_1 \gt \frac{1}{n_2}\)",
    r"\(\sin c = \frac{1}{n_2}\)",
    r"\(\sin r_1 \gt \sin c\)",
    r"\(r_1 \gt c\)",
    r"(D)",
    img(12, 13, (220, 1160, 410, 1280), "for n2 equal to 1 the ray in n1 meets the boundary with air at angle theta and is reflected back"),
    r"\(\sin\theta \gt \frac{1}{n_1}\)",
    r"\(\sin c = \frac{1}{n_1}\)",
    r"\(\theta \gt c\)"),
  multi=True)

at(14)

q(13, "System of Particles and Rotational Motion",
  p(r"A particle of mass \(M = 0.2\) kg is initially at rest in the \(xy\)-plane at a point \((x = -l, y = -h)\), where \(l = 10\) m and \(h = 1\) m. The particle is accelerated at time \(t = 0\) with a constant acceleration \(a = 10\) m/s<sup>2</sup> along the positive \(x\)-direction. Its angular momentum and torque with respect to the origin, in SI units, are represented by \(\vec{L}\) and \(\vec{\tau}\), respectively. \(\hat{i}\), \(\hat{j}\) and \(\hat{k}\) are unit vectors along the positive \(x\), \(y\) and \(z\)-directions, respectively. If \(\hat{k} = \hat{i} \times \hat{j}\) then which of the following statement(s) is(are) correct?"),
  opts(r"The particle arrives at the point \((x = l, y = -h)\) at time \(t = 2\) s",
       r"\(\vec{\tau} = 2\hat{k}\) when the particle passes through the point \((x = l, y = -h)\)",
       r"\(\vec{L} = 4\hat{k}\) when the particle passes through the point \((x = l, y = -h)\)",
       r"\(\vec{\tau} = \hat{k}\) when the particle passes through the point \((x = 0, y = -h)\)"),
  ["A", "B", "C"],
  p(img(13, 14, (185, 420, 560, 725), "the particle starting at rest at x = -l, a distance h from the x-axis, accelerating along +x with a = 10 and v = 10t"),
    r"(A) at \(t = 2\): \(s = \frac{1}{2}a(t)^2 = \frac{1}{2}\,10\,(2)^2 = 20\)",
    r"\(s = x_f + 10 = 30\) hence \(x_f = 10 = l\), \(y_f = -h\)",
    r"(B) \(x = l,\ y = -h\)",
    r"\(\vec{\tau} = \vec{r} \times \vec{F}\)",
    r"\(\vec{\tau} = \left[-h\hat{j} + \left(\frac{1}{2}at^2 - 10\right)\hat{i}\right] \times (0.2 \times 10)\,\hat{i}\)",
    r"\(= 2h\hat{k} = 2(1)\hat{k} = 2\hat{k}\)",
    r"(C) \(\vec{L} = m(\vec{r} \times \vec{V})\)",
    r"\(= 0.2\,(l\hat{i} - h\hat{j}) \times 10t\,\hat{i}\)",
    r"\(= -2ht\,(-\hat{k})\)",
    r"\(= 2ht\,\hat{k}\)",
    r"\(= 2 \times 1 \times 2\,\hat{k} = 4\hat{k}\)"),
  multi=True)

at(15)

q(14, "Atoms",
  p(r"Which of the following statement(s) is(are) correct about the spectrum of hydrogen atom?"),
  opts(r"The ratio of the longest wavelength to the shortest wavelength in Balmer series is 9/5",
       r"There is an overlap between the wavelength ranges of Balmer and Paschen series",
       r"The wavelengths of Lyman series are given by \(\left(1 + \frac{1}{m^2}\right)\lambda_0\), where \(\lambda_0\) is the shortest wavelength of Lyman series and \(m\) is an integer",
       r"The wavelength ranges of Lyman and Balmer series do not overlap"),
  ["A", "D"],
  p(img(14, 15, (175, 430, 780, 670), "hydrogen energy levels n = 1, 2, 3 and infinity, with the longest Balmer wavelength drawn as the transition from n = 3 to n = 2 and the shortest as the transition from infinity to n = 2"),
    r"\(\frac{1}{\lambda_{\min}} = R\left[\frac{1}{2^2} - \frac{1}{\infty^2}\right]\)",
    r"\(\lambda_{\min} = \frac{4}{R}\) ...(2)",
    r"from (1) and (2): \(\lambda_{\min} = 4\lambda_0\)",
    r"\(\frac{1}{\lambda_{\max}} = R\left[\frac{1}{2^2} - \frac{1}{3^2}\right]\)",
    r"\(\frac{1}{\lambda_{\max}} = R\,\frac{5}{36}\)",
    r"\(\frac{\lambda_{\max}}{\lambda_{\min}} = \frac{36/5R}{4/R} = \frac{9}{5}\)",
    r"\(E_3 - E_2 \lt \Delta E_{\text{Balmer}} \lt E_\infty - E_2\)",
    r"\(E_4 - E_3 \lt \Delta E_{\text{Paschen}} \lt E_\infty - E_3\)",
    r"\(E_2 - E_1 \lt \Delta E_{\text{Lyman}} \lt E_\infty - E_1\)",
    r"The ranges cannot overlap.",
    r"Lyman: \(E_0 = \frac{hc}{\lambda_0}\)",
    r"\(E = Rch\left[1 - \frac{1}{n^2}\right]\)"),
  multi=True)

at(16)

q(15, "Electromagnetic Induction",
  p(r"A long straight wire carries a current, \(I = 2\) ampere. A semi-circular conducting rod is placed beside it on two conducting parallel rails of negligible resistance. Both the rails are parallel to the wire. The wire, the rod and the rails lie in the same horizontal plane, as shown in the figure. Two ends of the semi-circular rod are at distances 1 cm and 4 cm from the wire. At time \(t = 0\), the rod starts moving on the rails with a speed \(v = 3.0\) m/s (see the figure). A resistor \(R = 1.4\ \Omega\) and a capacitor \(C_0 = 5.0\ \mu\)F are connected in series between the rails. At time \(t = 0\), \(C_0\) is uncharged. Which of the following statement(s) is(are) correct? [\(\mu_0 = 4\pi \times 10^{-7}\) SI units. Take \(\ln 2 = 0.7\)]",
    img(15, 16, (520, 400, 760, 688), "a long wire carrying current I upward, with a semicircular rod on two parallel rails 1 cm and 4 cm from the wire moving upward with speed v, and a resistor R and capacitor C0 connected across the rails at the bottom")),
  opts(r"Maximum current through \(R\) is \(1.2 \times 10^{-6}\) ampere",
       r"Maximum current through \(R\) is \(3.8 \times 10^{-6}\) ampere",
       r"Maximum charge on capacitor \(C_0\) is \(8.4 \times 10^{-12}\) coulomb",
       r"Maximum charge on capacitor \(C_0\) is \(2.4 \times 10^{-12}\) coulomb"),
  ["A", "C"],
  p(r"\(e_{ind} = \int BV\,dr\)",
    r"\(= \int_{r=1}^{r=4} \frac{\mu_0 I}{2\pi r}\,v\,dr\)",
    r"\(= \frac{\mu_0 I v}{2\pi}\ln 4\)",
    r"\(= \frac{2\mu_0 I v}{2\pi}\ln 2\)",
    r"\(= 2 \times 2 \times 10^{-7} \times 2 \times 3 \times 0.7 = 24 \times 7 \times 10^{-8}\)",
    r"\(Q_{\max} = C\,e_{ind}\)",
    r"\(= 5 \times 10^{-6} \times 24 \times 7 \times 10^{-8}\)",
    r"\(= 840 \times 10^{-14}\)",
    r"\(= 8.4 \times 10^{-12}\) Coulomb",
    r"\(I_{\max} = \frac{e_{ind}}{R} = \frac{24 \times 7 \times 10^{-8}}{1.4}\)",
    r"\(= 24 \times 5 \times 10^{-8}\)",
    r"\(= 1.2 \times 10^{-6}\) Amp."),
  multi=True)

at(17)

q(16, "Mechanical Properties of Fluids",
  p(r"A cylindrical tube, with its base as shown in the figure, is filled with water. It is moving down with a constant acceleration \(a\) along a fixed inclined plane with angle \(\theta = 45^\circ\). \(P_1\) and \(P_2\) are pressures at points 1 and 2, respectively, located at the base of the tube. Let \(\beta = (P_1 - P_2)/(\rho g d)\), where \(\rho\) is density of water, \(d\) is the inner diameter of the tube and \(g\) is the acceleration due to gravity. Which of the following statement(s) is(are) correct?",
    img(16, 17, (520, 295, 670, 510), "a vertical water-filled tube of diameter d standing on a 45 degree inclined plane, with points 2 and 1 at the base of the tube, gravity g downward and the acceleration a down the incline")),
  opts(r"\(\beta = 0\) when \(a = g/\sqrt{2}\)",
       r"\(\beta \gt 0\) when \(a = g/\sqrt{2}\)",
       r"\(\beta = \frac{\sqrt{2} - 1}{\sqrt{2}}\) when \(a = g/2\)",
       r"\(\beta = \frac{1}{\sqrt{2}}\) when \(a = g/2\)"),
  ["A", "C"],
  p(img(16, 17, (175, 655, 350, 890), "the tube base with points 2, 3 and 1, the 45 degree incline, separations d, and the acceleration a marked"),
    r"In horizontal direction",
    r"\(P_2 - P_3 = \frac{\rho a d}{\sqrt{2}}\) ....(1)",
    r"In vertical direction",
    r"\(P_1 - P_3 = \rho g d - \frac{\rho a d}{\sqrt{2}}\) ....(2)",
    r"From (1) and (2)",
    r"\(P_1 - P_2 = \rho g d - \sqrt{2}\,\rho a d\)",
    r"\(\beta = \frac{P_1 - P_2}{\rho g d} = (g - \sqrt{2}a)\)",
    r"If \(a = \frac{g}{\sqrt{2}}\)",
    r"\(\beta = 0\)",
    r"If \(a = \frac{g}{2}\)",
    r"\(\beta = \frac{\sqrt{2} - 1}{\sqrt{2}}\)"),
  multi=True)

at(18)

q(17, "Moving Charges and Magnetism",
  p(r"An \(\alpha\)-particle (mass 4 amu) and a singly charged sulfur ion (mass 32 amu) are initially at rest. They are accelerated through a potential \(V\) and then allowed to pass into a region of uniform magnetic field which is normal to the velocities of the particles. Within this region, the \(\alpha\)-particle and the sulfur ion move in circular orbits of radii \(r_\alpha\) and \(r_S\), respectively. The ratio \((r_S/r_\alpha)\) is"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(r = \frac{mv}{qB} = \frac{\sqrt{2mqV}}{qB}\)",
    r"\(r \propto \sqrt{\frac{m}{q}}\)",
    r"\(\frac{r_s}{r_\alpha} = \sqrt{\frac{m_s}{m_\alpha}}\sqrt{\frac{q_\alpha}{q_s}}\)",
    r"\(= \sqrt{\frac{32}{4}} \times \sqrt{\frac{2}{1}} = \sqrt{16} = 4\)"))

q(18, "System of Particles and Rotational Motion",
  p(r"A thin rod of mass \(M\) and length \(a\) is free to rotate in horizontal plane about a fixed vertical axis passing through point O. A thin circular disc of mass \(M\) and of radius \(a/4\) is pivoted on this rod with its center at a distance \(a/4\) from the free end so that it can rotate freely about its vertical axis, as shown in the figure. Assume that both the rod and the disc have uniform density and they remain horizontal during the motion. An outside stationary observer finds the rod rotating with an angular velocity \(\Omega\) and the disc rotating about its vertical axis with angular velocity \(4\Omega\). The total angular momentum of the system about the point O is \(\left(\frac{Ma^2\Omega}{48}\right)n\). The value of \(n\) is ____.",
    img(18, 18, (430, 1165, 760, 1295), "a horizontal rod of mass M and length a rotating with angular velocity Omega about a vertical axis at O, with a disc of mass M rotating at 4 Omega pivoted on it with its centre a/4 from the free end")),
  [], {"value": 49, "tolerance": 0},
  p(img(18, 19, (175, 160, 520, 405), "top view of the rod rotating with Omega about the axis at the left, the disc spinning at 4 Omega at a distance 3a/4 from the axis, with a/4 to the free end"),
    r"\(I = m\left(\Omega\,\frac{3a}{4}\right)\frac{3a}{4} + \frac{M}{2}\left(\frac{a}{4}\right)^2(4\Omega) + \frac{Ma^2}{3}(\Omega)\)",
    r"\(\frac{9}{16}Ma^2\Omega + \frac{Ma^2}{8}\Omega + \frac{Ma^2\Omega}{3}\)",
    r"\(Ma^2\Omega\left[\frac{9}{16} + \frac{1}{8} + \frac{1}{3}\right]\)",
    r"\(Ma^2\Omega\left[\frac{27 + 6 + 16}{48}\right]\)",
    r"\((Ma^2\Omega)\frac{49}{48}\) \(\therefore n = 49\)"))

at(19)

q(19, "Thermal Properties of Matter",
  p(r"A small object is placed at the center of a large evacuated hollow spherical container. Assume that the container is maintained at 0 K. At time \(t = 0\), the temperature of the object is 200 K. The temperature of the object becomes 100 K at \(t = t_1\) and 50 K at \(t = t_2\). Assume the object and the container to be ideal black bodies. The heat capacity of the object does not depend on temperature. The ratio \((t_2/t_1)\) is ____."),
  [], {"value": 9, "tolerance": 0},
  p(r"\(-ms\,\frac{dT}{dt} = eA\sigma\,T^4\)",
    r"\(-\int_{T_1}^{T_2}\frac{dT}{T^4} = k\int dt\)",
    r"\(\frac{1}{3}\left[\frac{1}{T^3}\right]_{T_1}^{T_2} = K[t]_0^t\)",
    r"For 1st case",
    r"\(\frac{1}{3}\left[\frac{1}{T^3}\right]_{200}^{100} = Kt_1\) ...(i)",
    r"For second case",
    r"\(\frac{1}{3}\left[\frac{1}{T^3}\right]_{200}^{50} = Kt_2\) ...(ii)",
    r"From equation (ii) by equation (i)",
    r"\(\frac{t_2}{t_1} = \frac{\frac{1}{50^3} - \frac{1}{200^3}}{\frac{1}{100^3} - \frac{1}{200^3}} = \frac{1 - \frac{1}{4^3}}{\frac{1}{2^3} - \frac{1}{4^3}} = \frac{1 - \frac{1}{64}}{\frac{1}{8} - \frac{1}{64}} = \frac{63}{64} \times \frac{64}{7} = 9\)"))

paper.save()
