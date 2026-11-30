# JEE Advanced 2024 Paper 2 · Physics

17 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2024/paper2/resonance_physics-v2.pdf`


---

## Q1 · Electromagnetic Induction · OK · PDF page 3

A region in the form of an equilateral triangle (in x-y plane) of height L has a uniform magnetic field $\vec{B}$ pointing in the +z-direction. A conducting loop PQR, in the form of an equilateral triangle of the same height L, is placed in the x-y plane with its vertex P at x = 0 in the orientation shown in the figure. At t = 0, the loop starts entering the region of the magnetic field with a uniform velocity $\vec{v}$ along the +x-direction. The plane of the loop and its orientation remain unchanged throughout its motion.

<img src="images/jeeadv-2024-p2-phy-q1/1.png" alt="the triangular loop PQR with vertex P at x = 0 and side QR at the top, moving along +x with velocity v towards the triangular region of height L below it that has the magnetic field B pointing out of the page">

Which of the following graph best depicts the variation of the induced emf (E) in the loop as a function of the distance (x) starting from x = 0?

- **(A)** <img src="images/jeeadv-2024-p2-phy-q1/2.png" alt="graph (A): E falls linearly from 0 at x = 0 to a minimum at x = L, then rises linearly through zero at x = 4L/3 to a maximum at x = 2L, where it drops to zero"> ✅
- **(B)** <img src="images/jeeadv-2024-p2-phy-q1/3.png" alt="graph (B): E falls linearly from 0 at x = 0 to a minimum at x = L, then rises linearly through zero to a smaller positive maximum at x = 2L, where it drops to zero">
- **(C)** <img src="images/jeeadv-2024-p2-phy-q1/4.png" alt="graph (C): E falls linearly from 0 at x = 0 to a minimum at x = L, then rises linearly back to zero at x = 2L">
- **(D)** <img src="images/jeeadv-2024-p2-phy-q1/5.png" alt="graph (D): E falls linearly from 0 at x = 0 to a minimum at x = L, where it jumps to zero and then rises linearly to a maximum at x = 2L, where it drops to zero">

**Answer:** A

**Solution:**

<img src="images/jeeadv-2024-p2-phy-q1/6.png" alt="the loop at successive positions as it enters the triangular field region: at the position where the flux is maximum the emf is zero">

<img src="images/jeeadv-2024-p2-phy-q1/7.png" alt="the emf against x: zero at x = 0, a linear fall to magnitude VBL/2 at x = L, a linear rise through zero at x = 4L/3 to the maximum VBL (anti-clockwise) at x = 2L">

$\phi =$ maximum $\Rightarrow$ emf $= 0$

emf $= VBL$ anti-clockwise

$|\text{emf}| = VB\dfrac{L}{2}$ at $x = L$


---

## Q2 · Gravitation · OK · PDF page 5

A particle of mass m is under the influence of the gravitational field of a body of mass M (>> m). The particle is moving in a circular orbit of radius $r_0$, with time period $T_0$ around the mass M. Then, the particle is subjected to an additional central force, corresponding to the potential energy $V_c(r) = m\alpha/r^3$, where $\alpha$ is a positive constant of suitable dimensions and r is the distance from the center of the orbit. If the particle moves in the same circular orbit of radius $r_0$ in the combined gravitational potential due to M and $V_c(r)$, but with a new time period $T_1$, then $\left(\dfrac{T_1^2 - T_0^2}{T_1^2}\right)$ is given by [G is the gravitational constant.]

- **(A)** $\dfrac{3\alpha}{GMr_0^2}$ ✅
- **(B)** $\dfrac{\alpha}{2GMr_0^2}$
- **(C)** $\dfrac{\alpha}{GMr_0^2}$
- **(D)** $\dfrac{2\alpha}{GMr_0^2}$

**Answer:** A

**Solution:**

(i) Without the additional force:

<img src="images/jeeadv-2024-p2-phy-q2/1.png" alt="particle m in a circular orbit around the mass M with velocity V, the gravitational force GMm/r^2 pointing towards M">

$\dfrac{mv^2}{r} = \dfrac{GMm}{r^2} \Rightarrow v = \sqrt{\dfrac{GM}{r}}$

$T_0 = \dfrac{2\pi r}{v} = \dfrac{2\pi r}{\sqrt{\frac{GM}{r}}}$

$T_0^2 = \dfrac{4\pi^2 r^3}{GM}$

(ii) With the additional force:

<img src="images/jeeadv-2024-p2-phy-q2/2.png" alt="particle m in the same orbit with the gravitational force GMm/r^2 towards M and the outward additional force 3m alpha/r^4">

$U = \dfrac{m\alpha}{r^3}$

$F_r = -\dfrac{dU}{dr} = \dfrac{3\alpha m}{r^4}\hat{r}$

$\dfrac{mv^2}{r} = \dfrac{GMm}{r^2} - \dfrac{3m\alpha}{r^4} \Rightarrow v = \sqrt{\dfrac{GMr^2 - 3\alpha}{r^3}}$

$T_1 = \dfrac{2\pi r}{v} \Rightarrow T_1^2 = \dfrac{4\pi^2 r^5}{GMr^2 - 3\alpha}$

$\dfrac{T_0^2}{T_1^2} = \left(\dfrac{4\pi^2 r^3}{GM}\right)\times\left(\dfrac{GMr^2 - 3\alpha}{4\pi^2 r^5}\right) = 1 - \dfrac{3\alpha}{GMr^2}$

$1 - \dfrac{T_0^2}{T_1^2} = \dfrac{3\alpha}{GMr^2}$


---

## Q3 · Atoms · OK · PDF page 6

A metal target with atomic number Z = 46 is bombarded with a high energy electron beam. The emission of X-rays from the target is analysed. The ratio r of the wavelengths of the $K_\alpha$-line and the cut-off is found to be r = 2. If the same electron beam bombards another metal target with Z = 41, the value of r will be

- **(A)** 2.53 ✅
- **(B)** 1.27
- **(C)** 2.24
- **(D)** 1.58

**Answer:** A

**Solution:**

Since the voltage across the X-ray tube is constant, the cut-off wavelength will remain constant. Wavelength of $K_\alpha$ line will be

$\dfrac{1}{\lambda} = R_e(z-b)^2\left(\dfrac{1}{n_1^2} - \dfrac{1}{n_2^2}\right)$

$\dfrac{1}{2\lambda_0} = R_e(46-1)^2\left(\dfrac{1}{1^2} - \dfrac{1}{2^2}\right)$ ...(1)

For material (2)

$\dfrac{1}{n\lambda_0} = R_e(41-1)^2\left(\dfrac{1}{1^2} - \dfrac{1}{2^2}\right)$ ...(2)

Dividing: $\dfrac{r}{2} = \dfrac{(45)^2}{(40)^2} = \dfrac{81}{64} = 1.27$

$r = 1.27 \times 2 = 2.54$


---

## Q4 · Moving Charges and Magnetism · OK · PDF page 7

A thin stiff insulated metal wire is bent into a circular loop with its two ends extending tangentially from the same point of the loop. The wire loop has mass m and radius r and it is in a uniform vertical magnetic field $B_0$, as shown in the figure. Initially, it hangs vertically downwards, because of acceleration due to gravity g, on two conducting supports at P and Q. When a current I is passed through the loop, the loop turns about the line PQ by an angle $\theta$ given by

<img src="images/jeeadv-2024-p2-phy-q4/1.png" alt="a circular wire loop of radius r and mass m hanging from the horizontal line PQ between supports P and Q, in a vertical magnetic field B0 pointing upwards, with gravity g pointing downwards">

- **(A)** $\tan\theta = \pi r I B_0/(mg)$ ✅
- **(B)** $\tan\theta = 2\pi r I B_0/(mg)$
- **(C)** $\tan\theta = \pi r I B_0/(2mg)$
- **(D)** $\tan\theta = mg/(\pi r I B_0)$

**Answer:** A

**Solution:**

<img src="images/jeeadv-2024-p2-phy-q4/2.png" alt="side view of the loop turned by the angle theta about PQ, with the magnetic torque, the weight mg acting at the centre and the field B vertical">

$\tau_{\text{magnetic}} = NiAB\sin\theta' = (1)(i)(\pi R^2)B_0\sin(90^\circ - \theta)$

$\tau_{mg} = Fr\sin\theta = (mg)(R)\sin\theta$

For equilibrium, the torques will be balanced.

$(i)(\pi R^2)B_0\cos\theta = (mg)(R)\sin\theta$

$\tan\theta = \dfrac{i\pi R B_0}{mg}$


---

## Q5 · Electric Charges and Fields · OK · PDF page 8

A small electric dipole $\vec{p}_0$, having a moment of inertia I about its center, is kept at a distance r from the center of a spherical shell of radius R. The surface charge density $\sigma$ is uniformly distributed on the spherical shell. The dipole is initially oriented at a small angle $\theta$ as shown in the figure. While staying at a distance r, the dipole is free to rotate about its center.

<img src="images/jeeadv-2024-p2-phy-q5/1.png" alt="a small dipole p0 at distance r directly above the centre of a spherical shell of radius R, tilted by a small angle theta from the vertical line joining the centres">

If released from rest, then which of the following statement(s) is (are) correct?

[$\varepsilon_0$ is the permittivity of free space.]

- **(A)** The dipole will undergo small oscillations at any finite value of r.
- **(B)** The dipole will undergo small oscillations at any finite value of r > R. ✅
- **(C)** The dipole will undergo small oscillations with an angular frequency of $\sqrt{\dfrac{2\sigma p_0}{\varepsilon_0 I}}$ at r = 2R.
- **(D)** The dipole will undergo small oscillations with an angular frequency of $\sqrt{\dfrac{\sigma p_0}{100\varepsilon_0 I}}$ at r = 10R. ✅

**Answer:** B, D

> ⚠️ Resonance's solution concludes that the answer is A and D, but its own working shows that oscillations occur only for r > R (so B, not A) and gives the D expression for r = 10R; the official key (B), (D) is used.

**Solution:**

<img src="images/jeeadv-2024-p2-phy-q5/2.png" alt="a spherical shell on the left and a dipole +q, -q to its right, with the dipole axis at an angle theta to the horizontal line through the centre of the shell">

Electric field of a hollow sphere exists only outside the sphere, so the dipole will oscillate only when it is outside the sphere.

$E_{\text{outside}} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{\sigma\times 4\pi R^2}{r^2} = \left(\dfrac{\sigma}{\varepsilon_0}\right)\left(\dfrac{R}{r}\right)^2$

$\tau_{\text{dipole}} = PE\sin\theta = (P_0)\left(\dfrac{\sigma}{\varepsilon_0}\right)\left(\dfrac{R}{r}\right)^2\theta$

$(I\alpha) = \dfrac{P_0\sigma}{\varepsilon_0}\left(\dfrac{R}{r}\right)^2\theta \Rightarrow \alpha = \dfrac{P_0\sigma}{\varepsilon_0 I}\left(\dfrac{R}{r}\right)^2\theta$

$\omega^2 = \dfrac{P_0\sigma}{\varepsilon_0 I}\left(\dfrac{R}{r}\right)^2 \Rightarrow \omega = \sqrt{\dfrac{P_0\sigma}{\varepsilon_0 I}\left(\dfrac{R}{r}\right)^2}$

(C) $r = 2R \Rightarrow \omega = \sqrt{\dfrac{P_0\sigma}{\varepsilon_0 I}\left(\dfrac{1}{2}\right)^2}$

(D) $r = 10R \Rightarrow \omega = \sqrt{\dfrac{P_0\sigma}{\varepsilon_0 I}\left(\dfrac{1}{10}\right)^2}$


---

## Q6 · Mechanical Properties of Fluids · OK · PDF page 10

A table tennis ball has radius $(3/2)\times 10^{-2}$ m and mass $(22/7)\times 10^{-3}$ kg. It is slowly pushed down into a swimming pool to a depth of d = 0.7 m below the water surface and then released from rest. It emerges from the water surface at speed v, without getting wet, and rises up to a height H. Which of the following option(s) is (are) correct?

[Given: $\pi = 22/7$, $g = 10\ \text{m s}^{-2}$, density of water $= 1\times 10^3\ \text{kg m}^{-3}$, viscosity of water $= 1\times 10^{-3}$ Pa-s.]

- **(A)** The work done in pushing the ball to the depth d is 0.077 J. ✅
- **(B)** If we neglect the viscous force in water, then the speed v = 7 m/s. ✅
- **(C)** If we neglect the viscous force in water, then the height H = 1.4 m.
- **(D)** The ratio of the magnitudes of the net force excluding the viscous force to the maximum viscous force in water is 500/9. ✅

**Answer:** A, B, D

> ⚠️ Resonance's answer: (A), (B). Its solution ends by arguing that the speed with viscosity would be less than 7 m/s, so the ratio would not be 500/9; that last remark is left out because it contradicts the official key (A), (B), (D), which accepts D.

**Solution:**

<img src="images/jeeadv-2024-p2-phy-q6/1.png" alt="the ball submerged in water with the buoyant force B = mg (rho\_w/rho\_b) upwards and the weight mg downwards">

$\rho_{\text{ball}} = \dfrac{M}{\frac{4}{3}\pi r^3} = \dfrac{\frac{22}{7}\times 10^{-3}}{\frac{4}{3}\pi\left(\frac{3}{2}\times 10^{-2}\right)^3} = \dfrac{2}{9}\rho_w$

$F_{\text{effective}} = B - mg = \left(\dfrac{\rho_w}{\rho_b} - 1\right)mg$

$F_{\text{effective}} = \left(\dfrac{9}{2} - 1\right)\left(\dfrac{22}{7}\times 10^{-3}\right)\times 10 = 0.11$ N

(A) $W = (F)(S) = (0.11)\times(0.7) = 0.077$ J

(B) $v^2 = u^2 + 2as \Rightarrow v^2 = 0^2 + 2g\left(\dfrac{\rho_w}{\rho_b} - 1\right)(0.7) \Rightarrow v = 7$ m/s

(C) $H = \dfrac{v^2}{2g} = \dfrac{(7)^2}{2\times 10} = 2.45$ m

(D) Net force excluding viscous force $= mg\left(\dfrac{\rho_w}{\rho_p} - 1\right) = 0.11$ N

If viscous force is neglected, then the maximum speed of the ball will be 7 m/s. So maximum viscous force will be $f_v = 6\pi\eta r v$

$f_v = 6\pi\times 10^{-3}\times\left(\dfrac{3}{2}\times 10^{-2}\right)(7) = 11\times 18\times 10^{-5}$

$\dfrac{F}{(F_v)_{\max}} = \dfrac{11\times 10^{-2}}{11\times 18\times 10^{-5}} = \dfrac{1000}{18} = \dfrac{500}{9}$


---

## Q7 · Moving Charges and Magnetism · OK · PDF page 11

A positive, singly ionized atom of mass number $A_M$ is accelerated from rest by the voltage 192 V. Thereafter, it enters a rectangular region of width w with magnetic field $\vec{B}_0 = 0.1\hat{k}$ Tesla, as shown in the figure. The ion finally hits a detector at the distance x below its starting trajectory.

[Given: Mass of neutron/proton $= (5/3)\times 10^{-27}$ kg, charge of the electron $= 1.6\times 10^{-19}$ C.]

<img src="images/jeeadv-2024-p2-phy-q7/1.png" alt="an ion moving along +y towards a rectangular magnetic field region of width w with B0 out of the page; a detector is placed to its left, with x0 and x1 the distances of the detector's top and bottom ends below the starting trajectory and x the distance at which the ion hits it">

Which of the following option(s) is (are) correct?

- **(A)** The value of x for $\mathrm{H^+}$ ion is 4 cm. ✅
- **(B)** The value of x for an ion with $A_M$ = 144 is 48 cm. ✅
- **(C)** For detecting ions with $1 \le A_M \le 196$, the minimum height $(x_1 - x_0)$ of the detector is 55 cm.
- **(D)** The minimum width w of the region of the magnetic field for detecting ions with $A_M$ = 196 is 56 cm.

**Answer:** A, B

**Solution:**

<img src="images/jeeadv-2024-p2-phy-q7/2.png" alt="the ion enters the field region, follows a semicircular arc and strikes the detector on the left">

(A) $\dfrac{P^2}{2m} = q\Delta V \Rightarrow P = \sqrt{2mq\Delta V}$

$P_H = \sqrt{2\times\left(\dfrac{5}{3}\times 10^{-27}\right)\times(1.6\times 10^{-19})(192)} = 32\times 10^{-23}$

$R = \dfrac{mv}{qB} \Rightarrow 2R = \dfrac{2P}{qB} = \dfrac{2\times 32\times 10^{-23}}{(1.6\times 10^{-19})(0.1)} = 4$ cm

(B) For $A = 144$, $P \propto \sqrt{144}$ times, so 2R will also be $\sqrt{144} = 12$ times $= (4\ \text{cm})\times 12 = 48$ cm

(C) For $A = 1$, $2R = 4$ cm $= x_0$

For $A = 196$, $2R = 4\times\sqrt{196} = 56$ cm $= x_1$

$x_1 - x_0 = 56 - 4 = 52$ cm

(D) For $A = 196$, $2R = 4\text{ cm}\times\sqrt{196} = 56$ cm

$R = 28$ cm $\Rightarrow W_{\min} = 28$ cm


---

## Q8 · Units and Measurement · OK · PDF page 13

The dimensions of a cone are measured using a scale with a least count of 2 mm. The diameter of the base and the height are both measured to be 20.0 cm. The maximum percentage error in the determination of the volume is \_\_\_\_\_\_.


**Answer:** 3 (± 0)

**Solution:**

$\text{Vol} = \dfrac{1}{3}\pi r^2 h = \dfrac{1}{3}\pi\left(\dfrac{D}{2}\right)^2 h$

$\text{Vol} = \dfrac{\pi}{12}D^2 h$

$\dfrac{\Delta(\text{Vol})}{\text{Vol}} = 2\dfrac{\Delta D}{D} + \dfrac{\Delta h}{h}$

$\dfrac{\Delta(\text{Vol})}{\text{Vol}} = \left(2\left(\dfrac{0.2\ \text{cm}}{20\ \text{cm}}\right) + \dfrac{0.2\ \text{cm}}{20\ \text{cm}}\right)\times 100\%$

$\dfrac{\Delta(\text{Vol})}{\text{Vol}} = 3\%$


---

## Q9 · Motion in a Plane · OK · PDF page 13

A ball is thrown from the location $(x_0, y_0) = (0, 0)$ of a horizontal playground with an initial speed $V_0$ at an angle $\theta_0$ from the +x-direction. The ball is to be hit by a stone, which is thrown at the same time from the location $(x_1, y_1) = (L, 0)$. The stone is thrown at an angle $(180 - \theta_1)$ from the +x-direction with a suitable initial speed. For a fixed $V_0$, when $(\theta_0, \theta_1) = (45^\circ, 45^\circ)$, the stone hits the ball after time $T_1$, and when $(\theta_0, \theta_1) = (60^\circ, 30^\circ)$, it hits the ball after time $T_2$. In such a case, $(T_1/T_2)^2$ is \_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

(i)

<img src="images/jeeadv-2024-p2-phy-q9/1.png" alt="ball B and stone S thrown towards each other at 45 degrees from points a distance L apart, with equal speeds V0 = V2">

$t = \dfrac{S_{\text{rel}}}{V_{\text{rel}}} = \dfrac{L}{2V_0\cos 45^\circ} = \dfrac{L}{\sqrt{2}V} = T_1$

(ii)

<img src="images/jeeadv-2024-p2-phy-q9/2.png" alt="ball B thrown at 60 degrees and stone S at 30 degrees from points a distance L apart, with their vertical and horizontal velocity components marked">

For collision $V_2\sin 30^\circ = V_0\sin 60^\circ \Rightarrow V_2 = \sqrt{3}V_0$

$t = \dfrac{S_{\text{rel}}}{V_{\text{rel}}} = \dfrac{L}{V_0\cos 60^\circ + V_2\cos 30^\circ} = \dfrac{L}{\frac{V_0}{2} + \sqrt{3}V_0\times\frac{\sqrt{3}}{2}} = T_2$

$T_2 = \dfrac{L}{2V_0}$

$\dfrac{T_1}{T_2} = \dfrac{L}{\sqrt{2}V_0}\times\dfrac{2V_0}{L} = \sqrt{2} \Rightarrow \left(\dfrac{T_1}{T_2}\right)^2 = 2$


---

## Q10 · Electric Charges and Fields · OK · PDF page 14

A charge is kept at the central point P of a cylindrical region. The two edges subtend a half-angle $\theta$ at P, as shown in the figure. When $\theta = 30^\circ$, then the electric flux through the curved surface of the cylinder is $\Phi$. If $\theta = 60^\circ$, then the electric flux through the curved surface becomes $\dfrac{\Phi}{\sqrt{n}}$, where the value of n is \_\_\_\_\_\_.

<img src="images/jeeadv-2024-p2-phy-q10/1.png" alt="a cylinder with the point charge P at its centre on the axis; dashed lines from P to the edges of the top and bottom faces each make the half-angle theta with the axis">


**Answer:** 3 (± 0)

**Solution:**

Total flux through the cylinder $= \dfrac{q}{\varepsilon_0}$

Flux through each plane surface $= \dfrac{q}{2\varepsilon_0}(1 - \cos\theta) = \phi_1$

Total flux through both the plane surfaces $= 2\phi_1 = \dfrac{q}{\varepsilon_0}(1 - \cos\theta)$

$\Rightarrow$ flux through the curved surface $= \dfrac{q}{\varepsilon_0} - \dfrac{q}{\varepsilon_0}(1 - \cos\theta)$

$\phi_2 = \dfrac{q}{\varepsilon_0}\cos\theta = \dfrac{q}{\varepsilon_0}\cos 30^\circ = \dfrac{q\sqrt{3}}{2\varepsilon_0}$

In second case $\phi_2' = \dfrac{q}{\varepsilon_0}\cos 60^\circ = \dfrac{q}{2\varepsilon_0}$

$\phi_2' = \dfrac{\phi_2}{\sqrt{3}} \Rightarrow n = 3$


---

## Q11 · Ray Optics and Optical Instruments · OK · PDF page 14

Two equilateral-triangular prisms $P_1$ and $P_2$ are kept with their sides parallel to each other, in vacuum, as shown in the figure. A light ray enters prism $P_1$ at an angle of incidence $\theta$ such that the outgoing ray undergoes minimum deviation in prism $P_2$. If the respective refractive indices of $P_1$ and $P_2$ are $\sqrt{\dfrac{3}{2}}$ and $\sqrt{3}$, then $\theta = \sin^{-1}\left[\sqrt{\dfrac{3}{2}}\sin\left(\dfrac{\pi}{\beta}\right)\right]$, where the value of $\beta$ is \_\_\_\_\_\_.

<img src="images/jeeadv-2024-p2-phy-q11/1.png" alt="prism P1 (upright equilateral triangle) with a ray entering its left face at angle of incidence theta, and prism P2 (inverted equilateral triangle) beside its right face">


**Answer:** 12 (± 0)

**Solution:**

<img src="images/jeeadv-2024-p2-phy-q11/2.png" alt="the ray passing through prism P1 (A = 60 degrees, n = sqrt(3/2)) and prism P2 (A = 60 degrees, n = sqrt(3)), emerging from P1 at e = 60 degrees and entering P2 at i\_m = 60 degrees">

For the second prism:

$n = \dfrac{\sin\left(\frac{\delta_{\min} + A}{2}\right)}{\sin\left(\frac{A}{2}\right)} = \dfrac{\sin(i_m)}{\sin\left(\frac{A}{2}\right)}$

$\sqrt{3} = \dfrac{\sin i_m}{\sin\left(\frac{60}{2}\right)} \Rightarrow i_m = 60^\circ$

For the 1st prism, $e = 60^\circ$

$\sqrt{\dfrac{3}{2}}\sin r_2 = (1)\sin 60^\circ \Rightarrow r_2 = 45^\circ$

$r_1 = A - r_2 = 60^\circ - 45^\circ = 15^\circ$

$(1)\sin i = \sqrt{\dfrac{3}{2}}\sin(15^\circ)$

$i = \sin^{-1}\left[\sqrt{\dfrac{3}{2}}\sin\left(\dfrac{\pi}{12}\right)\right] \Rightarrow \beta = 12$


---

## Q12 · Electrostatic Potential and Capacitance · OK · PDF page 15

An infinitely long thin wire, having a uniform charge density per unit length of 5 nC/m, is passing through a spherical shell of radius 1 m, as shown in the figure. A 10 nC charge is distributed uniformly over the spherical shell. If the configuration of the charges remains static, the magnitude of the potential difference between points P and R, in Volt, is \_\_\_\_\_\_ [Given: In SI units $\dfrac{1}{4\pi\varepsilon_0} = 9\times 10^9$, $\ln 2 = 0.7$. Ignore the area pierced by the wire.]

<img src="images/jeeadv-2024-p2-phy-q12/1.png" alt="a spherical shell of radius 1 m pierced along its vertical diameter by an infinite wire; P lies 0.5 m from the wire inside the shell and R lies 2 m from the wire outside, both on the horizontal diameter">


**Answer:** 171 (± 0)

**Solution:**

Potential due to an infinitely long charged wire $= -\displaystyle\int E\,dr = -\int\dfrac{2k\lambda}{r}dr = -2k\lambda\ln(r) + C$

$V_P = \dfrac{KQ}{R} + (-2k\lambda\ln(r) + C)$

$V_P = \dfrac{(9\times 10^9)\times(10\times 10^{-9})}{1} - 2\times 9\times 10^9\times 5\times 10^{-9}\ln(0.5) + C$

$V_P = 90 - 90\ln(0.5) + C$

$V_R = \dfrac{KQ}{r} + (-2k\lambda\ln(r) + C)$

$V_R = \dfrac{(9\times 10^9)\times(10\times 10^{-9})}{2} - 2\times 9\times 10^9\times 5\times 10^{-9}\ln(2) + C$

$V_R = 45 - 90\ln(2)$

$V_P - V_R = 45 + 90\ln\left(\dfrac{2}{0.5}\right) = 45 + 180\ln 2$

$= 45 + (180\times 0.7) = 45 + 126 = 171$ Volt


---

## Q13 · Mechanical Properties of Fluids · OK · PDF page 16

A spherical soap bubble inside an air chamber at pressure $P_0 = 10^5$ Pa has a certain radius so that the excess pressure inside the bubble is $\Delta P = 144$ Pa. Now, the chamber pressure is reduced to $8P_0/27$ so that the bubble radius and its excess pressure change. In this process, all the temperatures remain unchanged. Assume air to be an ideal gas and the excess pressure $\Delta P$ in both the cases to be much smaller than the chamber pressure. The new excess pressure $\Delta P$ in Pa is \_\_\_\_\_\_.


**Answer:** 96 (± 0)

**Solution:**

Since $\Delta P = 144$ Pa is very small as compared to $P_0 = 10^5$ Pa, the pressure inside the soap bubble $= P_0 = 10^5$ Pa

$P_iV_i = P_fV_f$

$(P_0)\left(\dfrac{4}{3}\pi r^3\right) = \left(\dfrac{8P_0}{27}\right)\left(\dfrac{4}{3}\pi r_f^3\right) \Rightarrow r_f = \dfrac{3}{2}r$

$P_{\text{excess}} = \dfrac{4T}{r} \propto \dfrac{1}{r}$

since $r \to \dfrac{3}{2}$ times, so $P_{\text{excess}} \to \dfrac{2}{3}$ times

$P_{\text{excess}} = \dfrac{2}{3}\times 144 = 96$ Pa


---

## Q14 · Wave Optics · OK · PDF page 18

PARAGRAPH I

In a Young's double slit experiment, each of the two slits A and B, as shown in the figure, are oscillating about their fixed center and with a mean separation of 0.8 mm. The distance between the slits at time t is given by $d = (0.8 + 0.04\sin\omega t)$ mm, where $\omega = 0.08$ rad s<sup>&minus;1</sup>. The distance of the screen from the slits is 1 m and the wavelength of the light used to illuminate the slits is 6000 &Aring;. The interference pattern on the screen changes with time, while the central bright fringe (zeroth fringe) remains fixed at point O.

<img src="images/jeeadv-2024-p2-phy-q14/1.png" alt="the slits A and B, a distance d apart, with light incident from the left on the slit plane, and the screen 1 m away with the central point O on the line midway between the slits">

The 8th bright fringe above the point O oscillates with time between two extreme positions. The separation between these two extreme positions, in micrometre ($\mu$m), is \_\_\_\_\_\_.


**Answer:** 600 (± 2)

> ⚠️ The official key accepts 598.00 to 602.00.

**Solution:**

Position of 8th bright spot $Y = 8\beta$

$Y = 8\dfrac{\lambda D}{d} = 8\times\dfrac{(600\times 10^{-9})(1)}{(0.8 + 0.04\sin\omega t)\times 10^{-3}}$

$Y = \dfrac{4800\ \mu\text{m}}{0.8(1 + 0.05\sin\omega t)}$

$Y = 6000\ \mu\text{m}(1 + 0.05\sin\omega t)^{-1}$, using binomial theorem

$Y = 6000\ \mu\text{m}(1 - 0.05\sin\omega t)$

$Y = 6000\ \mu\text{m} - 300\ \mu\text{m}\sin(\omega t)$

Amplitude $A = 300\ \mu$m

Separation between the two extreme positions $= 2A = 600\ \mu$m


---

## Q15 · Wave Optics · OK · PDF page 18

PARAGRAPH I

In a Young's double slit experiment, each of the two slits A and B, as shown in the figure, are oscillating about their fixed center and with a mean separation of 0.8 mm. The distance between the slits at time t is given by $d = (0.8 + 0.04\sin\omega t)$ mm, where $\omega = 0.08$ rad s<sup>&minus;1</sup>. The distance of the screen from the slits is 1 m and the wavelength of the light used to illuminate the slits is 6000 &Aring;. The interference pattern on the screen changes with time, while the central bright fringe (zeroth fringe) remains fixed at point O.

<img src="images/jeeadv-2024-p2-phy-q15/1.png" alt="the slits A and B, a distance d apart, with light incident from the left on the slit plane, and the screen 1 m away with the central point O on the line midway between the slits">

The maximum speed in $\mu$m/s at which the 8th bright fringe will move is \_\_\_\_\_\_.


**Answer:** 24 (± 0.5)

> ⚠️ The official key accepts 23.50 to 24.50.

**Solution:**

$V_{\max} = \omega A = 0.08\times 300 = 24\ \mu\text{m/sec}$

By exact calculation:

$Y_{\max} = \dfrac{6000\ \mu\text{m}}{1 - 0.05},\quad y_{\min} = \dfrac{6000\ \mu\text{m}}{1 + 0.05}$

$Y_{\max} - y_{\min} = (6000\ \mu\text{m})\left(\dfrac{1}{0.95} - \dfrac{1}{1.05}\right) = 601.5\ \mu$m


---

## Q16 · System of Particles and Rotational Motion · OK · PDF page 19

PARAGRAPH II

Two particles, 1 and 2, each of mass m, are connected by a massless spring, and are on a horizontal frictionless plane, as shown in the figure. Initially, the two particles, with their center of mass at $x_0$, are oscillating with amplitude a and angular frequency $\omega$. Thus, their positions at time t are given by $x_1(t) = (x_0 + d) + a\sin\omega t$ and $x_2(t) = (x_0 - d) - a\sin\omega t$, respectively, where $d > 2a$. Particle 3 of mass m moves towards this system with speed $u_0 = a\omega/2$, and undergoes instantaneous elastic collision with particle 2, at time $t_0$. Finally, particles 1 and 2 acquire a center of mass speed $v_{cm}$ and oscillate with amplitude b and the same angular frequency $\omega$.

<img src="images/jeeadv-2024-p2-phy-q16/1.png" alt="particle 3 moving right with speed u0 towards particle 2, which is joined by a spring to particle 1; x0 marks the centre of mass of the pair">

If the collision occurs at time $t_0 = 0$, the value of $v_{cm}/(a\omega)$ will be \_\_\_\_\_\_.


**Answer:** 0.75 (± 0.01)

> ⚠️ The official key accepts 0.74 to 0.76.

**Solution:**

$x_1 = (x_0 + d) + a\sin(\omega t) \Rightarrow v_1 = a\omega\cos(\omega t)$

$x_2 = (x_0 - d) - a\sin(\omega t) \Rightarrow v_2 = -a\omega\cos(\omega t)$

at $t = 0$, $v_1 = a\omega$ and $v_2 = -a\omega$

<img src="images/jeeadv-2024-p2-phy-q16/2.png" alt="before the collision particle 3 moves right with a omega/2, particle 2 moves left with a omega and particle 1 moves right with a omega; just after the collision particle 3 moves left with a omega, particle 2 moves right with a omega/2 and particle 1 still moves right with a omega">

$V_{cm} = \dfrac{m_1v_1 + m_2v_2}{m_1 + m_2} = \dfrac{(m)\left(\frac{a\omega}{2}\right) + (m)(a\omega)}{m + m}$

$V_{cm} = \dfrac{3}{4}a\omega = 0.75\,a\omega$


---

## Q17 · System of Particles and Rotational Motion · OK · PDF page 20

PARAGRAPH II

Two particles, 1 and 2, each of mass m, are connected by a massless spring, and are on a horizontal frictionless plane, as shown in the figure. Initially, the two particles, with their center of mass at $x_0$, are oscillating with amplitude a and angular frequency $\omega$. Thus, their positions at time t are given by $x_1(t) = (x_0 + d) + a\sin\omega t$ and $x_2(t) = (x_0 - d) - a\sin\omega t$, respectively, where $d > 2a$. Particle 3 of mass m moves towards this system with speed $u_0 = a\omega/2$, and undergoes instantaneous elastic collision with particle 2, at time $t_0$. Finally, particles 1 and 2 acquire a center of mass speed $v_{cm}$ and oscillate with amplitude b and the same angular frequency $\omega$.

<img src="images/jeeadv-2024-p2-phy-q17/1.png" alt="particle 3 moving right with speed u0 towards particle 2, which is joined by a spring to particle 1; x0 marks the centre of mass of the pair">

If the collision occurs at time $t_0 = \pi/(2\omega)$, then the value of $4b^2/a^2$ will be \_\_\_\_\_\_.


**Answer:** 4.25 (± 0.05)

> ⚠️ The official key accepts 4.20 to 4.30.

**Solution:**

At $t = 0$, $x_1 - x_2 = 2d$ = natural length of the spring; at $t = \dfrac{\pi}{2\omega}$, $x_1 - x_2 = 2d + 2a$

$\Rightarrow$ extension in the spring $= 2a$

At $t = \dfrac{\pi}{2\omega}$, $v_1 = 0$, $v_2 = 0$

<img src="images/jeeadv-2024-p2-phy-q17/2.png" alt="just before the collision particle 3 moves right with a omega/2 while particles 1 and 2 are at rest; just after it, particle 3 is at rest, particle 2 moves right with a omega/2 and the spring extension is 2a; at the new extreme the centre of mass moves with Vc and the extension is 2b">

From momentum conservation:

$(m)\left(\dfrac{a\omega}{2}\right) + 0 = (2m)(V_C) \Rightarrow V_C = \dfrac{a\omega}{4}$

Where $\omega_n = \sqrt{\dfrac{k}{m_a}} = \sqrt{\dfrac{k}{m/2}} \Rightarrow k = \dfrac{m\omega^2}{2}$

From energy conservation:

$\dfrac{1}{2}m\left(\dfrac{a\omega}{2}\right)^2 + \dfrac{1}{2}k(2a)^2 = \dfrac{1}{2}(2m)\left(\dfrac{a\omega}{4}\right)^2 + \dfrac{1}{2}k(2b)^2$

$b^2 = \dfrac{17}{16}a^2 \Rightarrow \dfrac{b^2}{a^2} = \dfrac{17}{16} \Rightarrow \dfrac{4b^2}{a^2} = \dfrac{17}{4} = 4.25$
