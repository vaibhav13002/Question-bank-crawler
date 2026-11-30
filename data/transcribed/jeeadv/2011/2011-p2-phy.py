"""JEE Advanced 2011 Paper 2, Physics (Q21 - Q38 as printed), from the archived official paper.

Skipped (matrix-match grid, no options): Q39, Q40."""
from transcribe.kit import Paper, opts, p
paper = Paper("2011-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(8)

q(21, "Ray Optics and Optical Instruments",
  p("A light ray traveling in glass medium is incident on glass-air interface at an angle of incidence \\(\\theta\\). The reflected ( R ) and transmitted ( T ) intensities, both as function of \\(\\theta\\), are plotted. The correct sketch is"),
  opts(img(21, 8, (215, 480, 585, 780), "graph of intensity against angle of incidence: T falls smoothly from near 100% to zero at 90 degrees and R rises smoothly to 100% at 90 degrees"),
       img(21, 8, (640, 495, 975, 785), "graph of intensity against angle of incidence: T drops sharply to zero at a critical angle while R jumps to 100% (dashed) after it, with both curves discontinuous"),
       img(21, 8, (205, 795, 585, 1110), "graph of intensity against angle of incidence: T falls slightly then drops vertically to zero at the critical angle, R rises slightly then jumps to 100% and stays there"),
       img(21, 8, (650, 800, 1015, 1115), "graph of intensity against angle of incidence: T drops at a critical angle to a low curve decreasing to zero at 90 degrees, with R continuing near 100% beyond")),
  ["C"], None)

q(22, "Gravitation",
  p(r"A satellite is moving with a constant speed \('V'\) in a circular orbit about the earth. An object of mass \('m'\) is ejected from the satellite such that it just escapes from the gravitational pull of the earth. At the time of its ejection, the kinetic energy of the object is"),
  opts(r"\(\frac{1}{2}mV^2\)", r"\(mV^2\)", r"\(\frac{3}{2}mV^2\)", r"\(2mV^2\)"),
  ["B"], None)

at(9)

q(23, "Moving Charges and Magnetism",
  p(r"A long insulated copper wire is closely wound as a spiral of \('N'\) turns. The spiral has inner radius \('a'\) and outer radius \('b'\). The spiral lies in the X-Y plane and a steady current \('I'\) flows through the wire. The Z-component of the magnetic field at the center of the spiral is",
    img(23, 9, (420, 290, 785, 640), "a closely wound flat spiral of wire in the X-Y plane with inner radius a and outer radius b, current I entering at the outer end")),
  opts(r"\(\frac{\mu_0 N I}{2(b-a)}\ln\left(\frac{b}{a}\right)\)",
       r"\(\frac{\mu_0 N I}{2(b-a)}\ln\left(\frac{b+a}{b-a}\right)\)",
       r"\(\frac{\mu_0 N I}{2b}\ln\left(\frac{b}{a}\right)\)",
       r"\(\frac{\mu_0 N I}{2b}\ln\left(\frac{b+a}{b-a}\right)\)"),
  ["A"], None)

q(24, "Oscillations",
  p(r"A point mass is subjected to two simultaneous sinusoidal displacements in x-direction, \(x_1(t) = A\sin\omega t\) and \(x_2(t) = A\sin\left(\omega t + \frac{2\pi}{3}\right)\). Adding a third sinusoidal displacement \(x_3(t) = B\sin(\omega t + \phi)\) brings the mass to a complete rest. The values of B and \(\phi\) are"),
  opts(r"\(\sqrt{2}A,\ \frac{3\pi}{4}\)", r"\(A,\ \frac{4\pi}{3}\)", r"\(\sqrt{3}A,\ \frac{5\pi}{6}\)", r"\(A,\ \frac{\pi}{3}\)"),
  ["B"], None)

at(10)

q(25, "Electric Charges and Fields",
  p("Which of the field patterns given below is valid for electric field as well as for magnetic field?"),
  opts(img(25, 10, (210, 220, 495, 500), "field lines pointing radially outward from a central point"),
       img(25, 10, (640, 215, 950, 510), "field lines pointing radially inward to a central point"),
       img(25, 10, (235, 585, 480, 815), "closed concentric circular field lines around a central point, with arrows"),
       img(25, 10, (640, 520, 830, 815), "dipole-like field lines emerging from the top and bottom and looping around the sides")),
  ["C"], None)

at(11)

q(26, "Laws of Motion",
  p("A ball of mass 0.2 kg rests on a vertical post of height 5 m. A bullet of mass 0.01 kg, traveling with a velocity V m/s in a horizontal direction, hits the centre of the ball. After the collision, the ball and bullet travel independently. The ball hits the ground at a distance of 20 m and the bullet at a distance of 100 m from the foot of the post. The initial velocity V of the bullet is",
    img(26, 11, (400, 320, 860, 600), "a ball on a vertical post of height 5 m hit by a bullet with velocity V from the left; dashed trajectories land at 20 m and 100 m from the foot of the post")),
  opts("250 m/s", r"\(250\sqrt{2}\) m/s", "400 m/s", "500 m/s"),
  ["D"], None)

q(27, "Units and Measurement",
  p("The density of a solid ball is to be determined in an experiment. The diameter of the ball is measured with a screw gauge, whose pitch is 0.5 mm and there are 50 divisions on the circular scale. The reading on the main scale is 2.5 mm and that on the circular scale is 20 divisions. If the measured mass of the ball has a relative error of 2%, the relative percentage error in the density is"),
  opts("0.9%", "2.4%", "3.1%", "4.2%"),
  ["C"], None)

at(12)

q(28, "Oscillations",
  p(r"A wooden block performs SHM on a frictionless surface with frequency, \(\nu_0\). The block carries a charge +Q on its surface. If now a uniform electric field \(\vec{E}\) is switched-on as shown, then the SHM of the block will be",
    img(28, 12, (370, 270, 885, 465), "a block with charge +Q attached to a spring fixed to a wall on the right, with a uniform electric field E pointing to the right")),
  opts("of the same frequency and with shifted mean position.",
       "of the same frequency and with the same mean position.",
       "of changed frequency and with shifted mean position.",
       "of changed frequency and with the same mean position."),
  ["A"], None)

at(13)

q(29, "Mechanical Properties of Fluids",
  p(r"Two solid spheres A and B of equal volumes but of different densities \(d_A\) and \(d_B\) are connected by a string. They are fully immersed in a fluid of density \(d_F\). They get arranged into an equilibrium state as shown in the figure with a tension in the string. The arrangement is possible only if",
    img(29, 13, (440, 500, 810, 830), "sphere A above sphere B joined by a string, both fully immersed in a fluid in a container")),
  opts(r"\(d_A \lt d_F\)", r"\(d_B \gt d_F\)", r"\(d_A \gt d_F\)", r"\(d_A + d_B = 2d_F\)"),
  ["A", "B", "D"], None, multi=True)

q(30, "Alternating Current",
  p(r"A series R-C circuit is connected to AC voltage source. Consider two cases; (A) when C is without a dielectric medium and (B) when C is filled with dielectric of constant 4. The current \(I_R\) through the resistor and voltage \(V_C\) across the capacitor are compared in the two cases. Which of the following is/are true?"),
  opts(r"\(I_R^A \gt I_R^B\)", r"\(I_R^A \lt I_R^B\)", r"\(V_C^A \gt V_C^B\)", r"\(V_C^A \lt V_C^B\)"),
  ["B", "C"], None, multi=True)

at(14)

q(31, "Electrostatic Potential and Capacitance",
  p("Which of the following statement(s) is/are correct?"),
  opts(r"If the electric field due to a point charge varies as \(r^{-2.5}\) instead of \(r^{-2}\), then the Gauss law will still be valid.",
       "The Gauss law can be used to calculate the field distribution around an electric dipole.",
       "If the electric field between two point charges is zero somewhere, then the sign of the two charges is the same.",
       r"The work done by the external force in moving a unit positive charge from point A at potential \(V_A\) to point B at potential \(V_B\) is \((V_B - V_A)\)."),
  ["C", "D"], None, multi=True)

q(32, "System of Particles and Rotational Motion",
  p("A thin ring of mass 2 kg and radius 0.5 m is rolling without slipping on a horizontal plane with velocity 1 m/s. A small ball of mass 0.1 kg, moving with velocity 20 m/s in the opposite direction, hits the ring at a height of 0.75 m and goes vertically up with velocity 10 m/s. Immediately after the collision",
    img(32, 14, (440, 650, 840, 935), "a ring rolling to the left at 1 m/s on the ground, hit at height 0.75 m by a ball moving right at 20 m/s that goes vertically up at 10 m/s")),
  opts("the ring has pure rotation about its stationary CM.",
       "the ring comes to a complete stop.",
       "friction between the ring and the ground is to the left.",
       "there is no friction between the ring and the ground."),
  ["A", "C"], None, multi=True, status="NEEDS_REVIEW",
  note="The printed answer is 'A OR AC' (two alternative option sets); the fuller set A, C is stored. Check which the official key accepts.")

at(15)

q(33, "Motion in a Plane",
  p(r"A train is moving along a straight line with a constant acceleration \('a'\). A boy standing in the train throws a ball forward with a speed of 10 m/s, at an angle of \(60^\circ\) to the horizontal. The boy has to move forward by 1.15 m inside the train to catch the ball back at the initial height. The acceleration of the train, in m/s<sup>2</sup>, is"),
  [], {"value": 5, "tolerance": 0}, None)

q(34, "Work, Energy and Power",
  p("A block of mass 0.18 kg is attached to a spring of force-constant 2 N/m. The coefficient of friction between the block and the floor is 0.1. Initially the block is at rest and the spring is un-stretched. An impulse is given to the block as shown in the figure. The block slides a distance of 0.06 m and comes to rest for the first time. The initial velocity of the block in m/s is V = N/10. Then N is",
    img(34, 15, (355, 700, 900, 860), "a block on a floor attached to a spring fixed to a wall on the right, with an arrow showing the impulse applied to the block from the left")),
  [], {"value": 4, "tolerance": 0}, None)

q(35, "Current Electricity",
  p("Two batteries of different emfs and different internal resistances are connected as shown. The voltage across AB in volts is",
    img(35, 15, (300, 970, 950, 1345), "terminals A and B joined by two parallel branches: a 6 V battery in series with 1 ohm, and a 3 V battery in series with 2 ohm")),
  [], {"value": 5, "tolerance": 0}, None)

at(16)

q(36, "Ray Optics and Optical Instruments",
  p(r"Water (with refractive index \(=\frac{4}{3}\)) in a tank is 18 cm deep. Oil of refractive index \(\frac{7}{4}\) lies on water making a convex surface of radius of curvature \('R = 6\) cm\('\) as shown. Consider oil to act as a thin lens. An object \('S'\) is placed 24 cm above water surface. The location of its image is at \('x'\) cm above the bottom of the tank. Then \('x'\) is",
    img(36, 16, (350, 285, 820, 615), "a tank of water 18 cm deep with a convex oil layer of radius of curvature 6 cm on top; refractive indices 1.0 (air), 7/4 (oil), 4/3 (water); object S above on the axis")),
  [], {"value": 2, "tolerance": 0}, None)

q(37, "Alternating Current",
  p(r"A series R-C combination is connected to an AC voltage of angular frequency \(\omega = 500\) radian/s. If the impedance of the R-C circuit is \(R\sqrt{1.25}\), the time constant (in millisecond) of the circuit is"),
  [], {"value": 4, "tolerance": 0}, None)

q(38, "Dual Nature of Radiation and Matter",
  p(r"A silver sphere of radius 1 cm and work function 4.7 eV is suspended from an insulating thread in free-space. It is under continuous illumination of 200 nm wavelength light. As photoelectrons are emitted, the sphere gets charged and acquires a potential. The maximum number of photoelectrons emitted from the sphere is \(A \times 10^Z\) (where \(1 \lt A \lt 10\)). The value of \('Z'\) is"),
  [], {"value": 7, "tolerance": 0}, None)

paper.save()
