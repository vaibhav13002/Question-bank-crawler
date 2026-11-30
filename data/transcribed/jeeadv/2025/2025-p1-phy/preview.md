# JEE Advanced 2025 Paper 1 · Physics

16 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2025/paper1/resonance_physics.pdf`


---

## Q1 · Oscillations · OK · PDF page 2

The center of a disk of radius r and mass m is attached to a spring of spring constant k, inside a ring of radius $R \gt r$ as shown in the figure. The other end of the spring is attached on the periphery of the ring. Both the ring and the disk are in the same vertical plane. The disk can only roll along the inside periphery of the ring, without slipping. The spring can only be stretched or compressed along the periphery of the ring, following the Hooke's law. In equilibrium, the disk is at the bottom of the ring. Assuming small displacement of the disc, the time period of oscillation of center of mass of the disk is written as $T = \frac{2\pi}{\omega}$. The correct expression for $\omega$ is (g is the acceleration due to gravity):

<img src="images/jeeadv-2025-p1-phy-q1/1.png" alt="a ring of radius R with a spring of constant k fixed to its inner periphery and attached to the centre of a disk of radius r resting at the bottom of the ring">

- **(A)** $\sqrt{\frac{2}{3}\left(\frac{g}{R-r} + \frac{k}{m}\right)}$ ✅
- **(B)** $\sqrt{\frac{2g}{3(R-r)} + \frac{k}{m}}$
- **(C)** $\sqrt{\frac{1}{6}\left(\frac{g}{R-r} + \frac{k}{m}\right)}$
- **(D)** $\sqrt{\frac{1}{4}\left(\frac{g}{R-r} + \frac{k}{m}\right)}$

**Answer:** A

**Solution:**

<img src="images/jeeadv-2025-p1-phy-q1/2.png" alt="the disk displaced by angle theta from the bottom of the ring, with the spring stretched along the periphery">

$F_{net} = kx + mg\sin\theta - f_r = m a_{cm}$, where $x = (R-r)\theta$, so $\theta = \frac{x}{R-r}$

$\tau_{cm} = (f_r)(r) = I_{cm}\alpha$ and for perfect rolling $a_{cm} = \alpha r$

Solving these equations, $a_{cm} = \frac{g\sin\theta + \frac{kx}{m}}{1 + \frac{I_{cm}}{mr^2}} = \frac{g\theta + \frac{kx}{m}}{1 + \frac{1}{2}} = \frac{g\left(\frac{x}{R-r}\right) + \frac{kx}{m}}{3/2}$

With sign, $a_{cm} = -\frac{2}{3}\left(\frac{g}{R-r} + \frac{k}{m}\right)x$. Comparing it with $a_{cm} = -\omega^2 x$ gives $\omega = \sqrt{\frac{2}{3}\left(\frac{g}{R-r} + \frac{k}{m}\right)}$


---

## Q2 · Work, Energy and Power · OK · PDF page 3

In a scattering experiment, a particle of mass 2m collides with another particle of mass m, which is initially at rest. Assuming the collision to be perfectly elastic, the maximum angular deviation $\theta$ of the heavier particle, as shown in the figure, in radians is:

<img src="images/jeeadv-2025-p1-phy-q2/1.png" alt="a particle of mass 2m moving along a line strikes a stationary particle of mass m; the heavier particle is scattered upward at angle theta to the line and the lighter one downward">

- **(A)** $\pi$
- **(B)** $\tan^{-1}\left(\frac{1}{2}\right)$
- **(C)** $\frac{\pi}{3}$
- **(D)** $\frac{\pi}{6}$ ✅

**Answer:** D

**Solution:**

<img src="images/jeeadv-2025-p1-phy-q2/2.png" alt="momentum diagram: incident momentum P along the line, P1 of the heavier particle at angle theta above the line and P2 of the lighter particle below it">

$\vec{P} = \vec{P}_1 + \vec{P}_2 \Rightarrow \vec{P}_2 = \vec{P} - \vec{P}_1$

$P_2^2 = P_1^2 + P^2 - 2PP_1\cos\theta$ ...(1)

Since the collision is perfectly elastic, the total KE is conserved: $(KE)_i = (KE)_f \Rightarrow \frac{P^2}{2(2m)} = \frac{P_1^2}{2(2m)} + \frac{P_2^2}{2m} \Rightarrow P_2^2 = \frac{P^2 - P_1^2}{2}$ ...(2)

Solving both the equations, $\frac{P^2 - P_1^2}{2} = P_1^2 + P^2 - 2PP_1\cos\theta$

$\cos\theta = \frac{P^2 + 3P_1^2}{4PP_1} = \frac{1}{4}\left[\frac{P}{P_1} + \frac{3P_1}{P}\right]$. $\theta$ will be maximum when $\cos\theta$ is minimum $\Rightarrow \frac{d(\cos\theta)}{d(P_1)} = 0$

$\frac{d(\cos\theta)}{d(P_1)} = \frac{1}{4}\left[P\left(-\frac{1}{P_1^2}\right) + \frac{3}{P}(1)\right] = 0 \Rightarrow P_1 = \frac{P}{\sqrt{3}}$

$(\cos\theta)_{min} = \frac{1}{4}\left[\frac{P}{P/\sqrt{3}} + \frac{3P/\sqrt{3}}{P}\right] = \frac{\sqrt{3}}{2}$

$\theta_{max} = 30^\circ$


---

## Q3 · Electromagnetic Induction · OK · PDF page 4

A conducting square loop initially lies in the XZ plane with its lower edge hinged along the X-axis. Only in the region $y \geq 0$, there is a time dependent magnetic field pointing along the Z-direction, $\vec{B}(t) = B_0(\cos\omega t)\hat{k}$, where $B_0$ is a constant. The magnetic field is zero everywhere else. At time t = 0, the loop starts rotating with constant angular speed $\omega$ about the X axis in the clockwise direction as viewed from the +X axis (as shown in the figure). Ignoring self-inductance of the loop and gravity, which of the following plots correctly represents the induced e.m.f. (V) in the loop as a function of time:

<img src="images/jeeadv-2025-p1-phy-q3/1.png" alt="a square loop hinged along the X axis, initially in the XZ plane, rotating by angle omega t about the X axis towards the Y axis, with the magnetic field B(t) pointing along Z">

- **(A)** <img src="images/jeeadv-2025-p1-phy-q3/2.png" alt="plot of V against t: a full sine cycle between 0 and pi/omega, zero between pi/omega and 2pi/omega, another sine cycle between 2pi/omega and 3pi/omega"> ✅
- **(B)** <img src="images/jeeadv-2025-p1-phy-q3/3.png" alt="plot of V against t: one sine cycle from 0 to 2pi/omega, starting negative">
- **(C)** <img src="images/jeeadv-2025-p1-phy-q3/4.png" alt="plot of V against t: one sine cycle from 0 to 2pi/omega, starting positive">
- **(D)** <img src="images/jeeadv-2025-p1-phy-q3/5.png" alt="plot of V against t: a cycle starting negative between 0 and pi/omega, zero between pi/omega and 2pi/omega, another cycle between 2pi/omega and 3pi/omega">

**Answer:** A

**Solution:**

<img src="images/jeeadv-2025-p1-phy-q3/6.png" alt="the loop's area vector A and the field B at t = 0 and at time t, the angle between A and the horizontal being omega t">

$\phi = BA\cos(90^\circ - \omega t) = (B_0\cos\omega t)\,A\sin\omega t = \frac{B_0 A}{2}\sin 2\omega t$

Induced EMF $= -\frac{d\phi}{dt} = -\frac{B_0 A}{2}\,2\omega\cos 2\omega t \propto -\cos 2\omega t$, $\omega_{eq} = 2\omega$, so $T_{eq} = \frac{2\pi}{\omega_{eq}} = \frac{2\pi}{2\omega} = \frac{\pi}{\omega}$. So during the half revolution, there will be one cycle of emf. During the second half revolution, the loop will be out of the magnetic field, so the emf will remain zero. So the correct answer will be (A).


---

## Q4 · Experimental Skills · OK · PDF page 4

Figure 1 shows the configuration of main scale and Vernier scale before measurement. Fig. 2 shows the configuration corresponding to the measurement of diameter D of a tube. The measured value of D is:

<img src="images/jeeadv-2025-p1-phy-q4/1.png" alt="Fig. 1: main scale and Vernier scale before measurement, Vernier zero at the main scale zero. Fig. 2: Vernier scale shifted to the right during the measurement of the tube">

- **(A)** 0.12 cm
- **(B)** 0.11 cm
- **(C)** 0.13 cm ✅
- **(D)** 0.14 cm

**Answer:** C

**Solution:**

1 MSD = 1 mm

10 VSD = 7 mm, so 1 VSD = 0.7 mm

L.C. = 1 MSD $-$ 1 VSD = 1 mm $-$ 0.7 mm = 0.3 mm

The measured diameter = main scale reading + (vernier scale reading)(least count)

The measured diameter = (1 mm) + (1)(0.3 mm) = 1.3 mm = 0.13 cm


---

## Q5 · Electromagnetic Induction · OK · PDF page 6

A conducting square loop of side L, mass M and resistance R is moving in the XY plane with its edges parallel to the X and Y axes. The region $y \geq 0$ has a uniform magnetic field, $\vec{B} = B_0\hat{k}$. The magnetic field is zero everywhere else. At time t = 0, the loop starts to enter the magnetic field with an initial velocity $v_0\hat{j}$ m/s, as shown in the figure. Considering the quantity $K = \frac{B_0^2 L^2}{RM}$ in appropriate units, ignoring self-inductance of the loop and gravity, which of the following statements is/are correct:

<img src="images/jeeadv-2025-p1-phy-q5/1.png" alt="a square loop of side L in the XY plane moving with velocity v0 along +Y towards the region y greater than or equal to 0 where the field B points along +Z">

- **(A)** If $v_0 = 1.5$ KL, the loop will stop before it enters completely inside the region of magnetic field.
- **(B)** When the complete loop is inside the region of magnetic field, the net force acting on the loop is zero. ✅
- **(C)** If $v_0 = \frac{KL}{10}$, the loop comes to rest at $t = \left(\frac{1}{k}\right)\ln\left(\frac{5}{2}\right)$
- **(D)** If $v_0 = 3KL$, the complete loop enters inside the region of magnetic field at time $t = \left(\frac{1}{k}\right)\ln\left(\frac{3}{2}\right)$. ✅

**Answer:** B, D

**Solution:**

<img src="images/jeeadv-2025-p1-phy-q5/2.png" alt="the loop entering the field B (out of the page) with velocity V, with the induced emf e = BVl and the force iBl on the leading edge">

$e = BV\ell$, $i = \frac{\varepsilon}{R} = \frac{BV\ell}{R}$

$a = -\frac{iB\ell}{m} = -\frac{B^2\ell^2}{mR}V = -KV$

$a = \frac{VdV}{dx} = -KV \Rightarrow \int_{V_0}^{0}dv = \int_0^L -K\,dx \Rightarrow V = V_0 - Kx$

$a = \frac{dV}{dt} = -KV \Rightarrow \int_{V_0}^{V}\frac{dv}{V} = \int_0^t -K\,dt \Rightarrow V = V_0 e^{-Kt}$

Both the expressions are valid only for $x \in (0, L)$. After x = L, the loop will be completely submerged in the magnetic field, so $\phi$ = constant $\Rightarrow$ emf = 0 $\Rightarrow$ current and the magnetic force will also be zero, so after x = L, the loop will keep on moving with the constant velocity. So the option (B) will be correct.

(A) If $V_0 = 1.5$ KL, $(V)_{at\,x=L} = V_0 - KL = 1.5\,KL - KL = 0.5\,KL \neq 0$, so the loop will not stop at x = L, so it will enter completely inside the region of magnetic field.

(C) If $V_0 = \frac{KL}{10}$, for the loop to stop, $V = V_0 - Kx = 0 \Rightarrow \frac{KL}{10} - Kx = 0 \Rightarrow x = \frac{L}{10}$, so the loop will stop before x = L. Time to stop: $V = V_0 e^{-Kt} = 0 \Rightarrow t \to \infty$

(D) If $V_0 = 3$ KL, $(V)_{at\,x=L} = V_0 - KL = 3\,KL - KL = 2\,KL \neq 0$, so the loop will not stop at x = L, so it will enter completely inside the region of magnetic field. To find the time to reach x = L: $V = V_0 e^{-Kt} = 2KL \Rightarrow (3KL)e^{-Kt} = 2KL \Rightarrow t = \left(\frac{1}{k}\right)\ln\left(\frac{3}{2}\right)$


---

## Q6 · Units and Measurement · OK · PDF page 6

Length, breadth and thickness of a strip having a uniform cross section are measured to be 10.5 cm, 0.05 mm, and 6.0 $\mu$m, respectively. Which of the following option(s) give(s) the volume of the strip in cm<sup>3</sup> with correct significant figures:

- **(A)** 3.2 &times; 10<sup>&minus;5</sup>
- **(B)** 32.0&times; 10<sup>&minus;6</sup>
- **(C)** 3.0 &times; 10<sup>&minus;5</sup>
- **(D)** 3 &times; 10<sup>&minus;5</sup> ✅

**Answer:** D

**Solution:**

$\ell = 10.5$ cm (three significant figures)

b = 0.05 mm (one significant figure)

h = 6.0 $\mu$m (two significant figures)

V = $\ell$bh

V = $(10.5\ \text{cm}) \times (5 \times 10^{-3}\ \text{cm})(6.0 \times 10^{-4}\ \text{cm})$

V = $105 \times 3 \times 10^{-7} = 3.15 \times 10^{-5} = 3 \times 10^{-5}\ \text{cm}^3$

Answer must be in least significant figure (in one significant figure)


---

## Q7 · Waves · OK · PDF page 8

Consider a system of three connected strings, $S_1$, $S_2$ and $S_3$ with uniform linear mass densities $\mu$ kg/m, $4\mu$ kg/m and $16\mu$ kg/m, respectively, as shown in the figure. $S_1$ and $S_2$ are connected at the point P, whereas $S_2$ and $S_3$ are connected at the point Q, and the other end of $S_3$ is connected to a wall. A wave generator O is connected to the free end of $S_1$. The wave from the generator is represented by $y = y_0\cos(\omega t - kx)$ cm, where $y_0$, $\omega$ and k are constants of appropriate dimensions. Which of the following statements is/are correct:

<img src="images/jeeadv-2025-p1-phy-q7/1.png" alt="a wave generator O connected to string S1 (density mu), joined at P to S2 (density 4 mu), joined at Q to S3 (density 16 mu) whose other end is fixed to a wall; X axis along the strings, Y axis perpendicular">

- **(A)** When the wave reflects from P for the first time, the reflected wave is represented by $y = \alpha_1 y_0\cos(\omega t + kx + \pi)$ cm, where $\alpha_1$ is a positive constant. ✅
- **(B)** When the wave transmits through P for the first time, the transmitted wave is represented by $y = \alpha_2 y_0\cos(\omega t - kx)$ cm, where $\alpha_2$ is a positive constant.
- **(C)** When the wave reflects from Q for the first time, the reflected wave is represented by $y = \alpha_3 y_0\cos(\omega t - kx + \pi)$ cm, where $\alpha_3$ is a positive constant.
- **(D)** When the wave transmits through Q for the first time, the transmitted wave is represented by $y = \alpha_4 y_0\cos(\omega t - 4kx)$ cm, where $\alpha_4$ is a positive constant. ✅

**Answer:** A, D

**Solution:**

$V = \frac{\omega}{K} = \sqrt{\frac{T}{\mu}}$

$\therefore K \propto \sqrt{\mu}$, so $K_1 \propto \sqrt{\mu}$, $K_2 \propto \sqrt{4\mu}$, $K_3 \propto \sqrt{16\mu}$, so if $K_1 = K$, then $K_2 = 2K$ and $K_3 = 4K$

(A) Since the wave is reflected from a denser medium, the wave will be inverted in phase, so an extra phase difference of $\pi$ will be generated. So the equation of the wave reflected from the point P will be: $Y_r = -A_r\cos(\omega t - k(-x)) = A_r\cos(\omega t + kx + \pi)$. But this equation of reflected wave is valid only when the point P is taken as origin.

(B) The equation of the wave transmitted through point P will be: $Y_t = A_t\cos(\omega t - 2kx)$. But this equation of transmitted wave is also valid only when the point P is taken as origin.

(C) The equation of the wave reflected from the point Q will be: $Y_r = -A_r\cos(\omega t - 2k(-x)) = A_r\cos(\omega t + 2kx + \pi)$. But this equation of reflected wave is valid only when the point Q is taken as origin.

(D) The equation of the wave transmitted through point Q will be: $Y_t = A_t\cos(\omega t - 4kx)$. But this equation of transmitted wave is also valid only when the point Q is taken as origin.

If the point O were taken the origin, the equation of the wave reflected from the point P would be: $Y_r = -A_r\cos\left[\omega\left(t - \frac{L + (L - x)}{v}\right)\right] = A_r\cos[\omega t - k(2L - x) + \pi]$ where L = length of the 1<sup>st</sup> wire.


---

## Q8 · Work, Energy and Power · OK · PDF page 9

A person sitting inside an elevator performs a weighing experiment with an object of mass 50 kg. Suppose that the variation of the height y (in m) of the elevator, from the ground, with time t (in s) is given by $y = 8\left[1 + \sin\left(\frac{2\pi t}{T}\right)\right]$, where $T = 40\pi$ s. Taking acceleration due to gravity, $g = 10$ m/s<sup>2</sup>, the maximum variation of the object's weight (in N) as observed in the experiment is \_\_\_\_


**Answer:** 2 (± 0)

**Solution:**

$N_{max} = m(g + \omega^2 A)$

$N_{min} = m(g - \omega^2 A)$

$N_{max} - N_{min} = m(g + \omega^2 A) - m(g - \omega^2 A) = 2m\omega^2 A = 2 \times 50 \times \left(\frac{2\pi}{T = 40\pi}\right)^2 8 = 2$ N


---

## Q9 · Electromagnetic Waves · OK · PDF page 9

A cube of unit volume contains $35 \times 10^7$ photons of frequency $10^{15}$ Hz. If the energy of all the photons is viewed as the average energy being contained in the electromagnetic waves within the same volume, then the amplitude of the magnetic field is $\alpha \times 10^{-9}$ T. Taking permeability of free space $\mu_0 = 4\pi \times 10^{-7}$ Tm/A, Planck's constant $h = 6 \times 10^{-34}$ Js and $\pi = \frac{22}{7}$, the value of $\alpha$ is \_\_\_\_


**Answer:** 23 (± 2)

> ⚠️ Official answer: 21 to 25 (stored as 23 with tolerance 2). Resonance's answer: 22.98 (its working ends at 22.97).

**Solution:**

$\langle u_B \rangle = \frac{B_0^2}{4\mu_0} = \frac{35 \times 10^7 \times 10^{15} \times 6 \times 10^{-34}}{2}$

$B_0 = 22.97 \times 10^{-9}$ T


---

## Q10 · Thermal Properties of Matter · OK · PDF page 10

Two identical plates P and Q, radiating as perfect black bodies, are kept in vacuum at constant absolute temperatures $T_P$ and $T_Q$, respectively, with $T_Q \lt T_P$, as shown in Fig. 1. The radiated power transferred per unit area from P to Q is $W_0$. Subsequently, two more plates, identical to P and Q, are introduced between P and Q, as shown in Fig. 2. Assume that heat transfer takes place only between adjacent plates. If the power transferred per unit area in the direction from P to Q (Fig. 2) in the steady state is $W_S$, then the ratio $\frac{W_0}{W_S}$ is \_\_\_

<img src="images/jeeadv-2025-p1-phy-q10/1.png" alt="Fig. 1: two parallel plates P at temperature T\_P and Q at T\_Q with power W0 transferred from P to Q. Fig. 2: four parallel plates, P and Q at the ends and two more between them, with power W\_s transferred from P to the next plate">


**Answer:** 3 (± 0)

**Solution:**

$W_0 = \sigma A\left(T_P^4 - T_Q^4\right)$

$W_S = \sigma A\left(T_P^4 - T_1^4\right) = \sigma A\left(T_1^4 - T_2^4\right) = \sigma A\left(T_2^4 - T_Q^4\right)$

$\therefore T_P^4 = 2T_1^4 - T_2^4$ and $T_Q^4 = 2T_2^4 - T_1^4$

$T_P^4 - T_Q^4 = 3\left(T_1^4 - T_2^4\right)$

$\therefore W_S = \frac{W_0}{3}$


---

## Q11 · Ray Optics and Optical Instruments · NEEDS_REVIEW · PDF page 10

A solid glass sphere of refractive index $n = \sqrt{3}$ and radius R contains a spherical air cavity of radius $\frac{R}{2}$, as shown in the figure. A very thin glass layer is present at the point O so that the air cavity (refractive index n = 1) remains inside the glass sphere. An unpolarized, unidirectional and monochromatic light source S emits a light ray from a point inside the glass sphere towards the periphery of the glass sphere. If the light is reflected from the point O and is fully polarized, then the angle of incidence at the inner surface of the glass sphere is $\theta$. The value of $\sin\theta$ is \_\_\_\_

<img src="images/jeeadv-2025-p1-phy-q11/1.png" alt="a glass sphere of radius R and index root 3 with an air cavity of radius R/2 touching the sphere's lower edge at the point O; a source S emits a ray at angle theta to the normal at the surface">


**Answer:** 0.75 (± 0)

> ⚠️ The official final key accepts either 0.5 or 0.75; 0.75 is stored (Resonance's answer: 0.75). Decide how to handle the second accepted value, 0.5.

**Solution:**

<img src="images/jeeadv-2025-p1-phy-q11/2.png" alt="ray diagram of the sphere and cavity with the angles theta, alpha, beta and the 30 and 120 degree angles used in the working">

According to Brewster's law, $\tan\alpha = \sqrt{3}$, $\alpha = 60^\circ$

$\sqrt{3}\sin\beta = 1 \times \sin\alpha \Rightarrow \beta = 30^\circ$

$\frac{\sin\theta}{R\frac{\sqrt{3}}{2}} = \frac{\sin 120^\circ}{R} \Rightarrow \sin\theta = \frac{3}{4}$

$\sin\theta = 0.75$


---

## Q12 · Experimental Skills · NEEDS_REVIEW · PDF page 11

A single slit diffraction experiment is performed to determine the slit width using the equation, $\frac{bd}{D} = m\lambda$, where b is the slit width, D the shortest distance between the slit and the screen, d the distance between the m<sup>th</sup> diffraction maximum and the central maximum, and $\lambda$ is the wavelength. D and d are measured with scales of least count of 1 cm and 1 mm, respectively. The values of $\lambda$ and m are known precisely to be 600 nm and 3, respectively. The absolute error (in $\mu$m) in the value of b estimated using the diffraction maximum that occurs for m = 3 with d = 5 mm and D = 1 m is \_\_\_


**Answer:** 77 (± 2)

> ⚠️ The official final key accepts either 75 to 79 or 94 to 95; the first range is stored as 77 with tolerance 2 (Resonance's answer: 75.6). The second range, 94 to 95, cannot be stored.

**Solution:**

$b = \frac{m\lambda D}{d} = \frac{3 \times 600 \times 10^{-9} \times 1}{5 \times 10^{-3}} = 3.6 \times 10^{-4}\ \text{m} = 360\ \mu\text{m}$

$\frac{\Delta b}{b} = \frac{\Delta D}{D} + \frac{\Delta d}{d} = \frac{1}{100} + \frac{1}{5} \Rightarrow \Delta b = 75.60\ \mu\text{m}$


---

## Q13 · Atoms · OK · PDF page 11

Consider an electron in the n = 3 orbit of a hydrogen-like atom with atomic number Z. At absolute temperature T, a neutron having thermal energy $k_B T$ has the same de Broglie wavelength as that of this electron. If this temperature is given by $T = \frac{Z^2 h^2}{\alpha\pi^2 a_0^2 m_N k_B}$, (where h is the Planck's constant, $k_B$ is the Boltzmann constant, $m_N$ is the mass of the neutron and $a_0$ is the first Bohr radius of hydrogen atom) then the value of $\alpha$ is \_\_\_


**Answer:** 72 (± 0)

**Solution:**

$\lambda_{de}$ of neutron $= \frac{h}{\sqrt{2m_N K_B T}}$

$\lambda_{de}$ of electron $= \frac{2\pi r}{n} = \frac{2\pi a_0 n^2}{Z\,n} = \frac{2\pi a_0 n}{Z} = \frac{6\pi a_0}{Z}$

$\therefore 6\pi a_0 = \frac{hZ}{\sqrt{2m_N K_B T}}$

$T = \frac{h^2 Z^2}{72\pi^2 a_0^2 m_N K_B}$


---

## Q14 · Electric Charges and Fields · OK · PDF page 11

List-I shows four configurations, each consisting of a pair of ideal electric dipoles. Each dipole has a dipole moment of magnitude p, oriented as marked by arrows in the figures. In all the configurations the dipoles are fixed such that they are at a distance 2r apart along the x direction. The midpoint of the line joining the two dipoles is X. The possible resultant electric fields $\vec{E}$ at X are given in List-II.

Choose the option that describes the correct match between the entries in List-I to those in List-II.

<img src="images/jeeadv-2025-p1-phy-q14/1.png" alt="List-I: four pairs of dipoles along the x axis with midpoint X, (P) both pointing up, (Q) left one up and right one down, (R) left one up and right one pointing along +x, (S) both pointing along +x. List-II: (1) E = 0, (2) E = -p/(2 pi epsilon0 r^3) j, (3) E = -p/(4 pi epsilon0 r^3)(i - j), (4) E = p/(4 pi epsilon0 r^3)(2i - j), (5) E = p/(pi epsilon0 r^3) i">

- **(A)** P$\rightarrow$3, Q$\rightarrow$1, R$\rightarrow$2, S$\rightarrow$4
- **(B)** P$\rightarrow$4, Q$\rightarrow$5, R$\rightarrow$3, S$\rightarrow$1
- **(C)** P$\rightarrow$2, Q$\rightarrow$1, R$\rightarrow$4, S$\rightarrow$5 ✅
- **(D)** P$\rightarrow$2, Q$\rightarrow$1, R$\rightarrow$3, S$\rightarrow$5

**Answer:** C

**Solution:**

<img src="images/jeeadv-2025-p1-phy-q14/2.png" alt="configuration (Q): the fields of the two dipoles at X, equal in size and opposite in direction">

<img src="images/jeeadv-2025-p1-phy-q14/3.png" alt="configurations (R) and (S): the field contributions at X, 2kp/r^3 along +x and kp/r^3 along -y for (R), and 4kp/r^3 along +x for (S)">

(P) $\vec{E}_{net} = \frac{p}{2\pi\epsilon_0 r^3}(-\hat{j})$

(Q) $\vec{E}_{net} = 0$

(R) $\vec{E} = \frac{p}{4\pi\epsilon_0 r^3}(2\hat{i} - \hat{j})$

(S) $\vec{E} = \frac{p}{\pi\epsilon_0 r^3}\hat{i}$


---

## Q15 · Alternating Current · OK · PDF page 13

A circuit with an electrical load having impedance Z is connected with an AC source as shown in the diagram. The source voltage varies in time as $V(t) = 300\sin(400t)$ V, where t is time in s. List-I shows various options for the load. The possible currents i(t) in the circuit as a function of time are given in List-II.

<img src="images/jeeadv-2025-p1-phy-q15/1.png" alt="an AC source v(t) connected in a loop with a load of impedance Z">

Choose the option that describes the correct match between the entries in List-I to those in List-II.

<img src="images/jeeadv-2025-p1-phy-q15/2.png" alt="List-I loads: (P) 30 ohm resistor; (Q) 30 ohm resistor and 100 mH inductor in series; (R) 50 microfarad capacitor, 30 ohm resistor and 25 mH inductor in series; (S) 50 microfarad capacitor, 60 ohm resistor and 125 mH inductor in series. List-II: five current plots i(t) against 400t from 0 to 2 pi, with amplitudes (1) 5, (2) 5, (3) 10, (4) 20, (5) 5 and different phases">

- **(A)** P$\rightarrow$3, Q$\rightarrow$5, R$\rightarrow$2, S$\rightarrow$1 ✅
- **(B)** P$\rightarrow$1, Q$\rightarrow$5, R$\rightarrow$2, S$\rightarrow$3
- **(C)** P$\rightarrow$3, Q$\rightarrow$4, R$\rightarrow$2, S$\rightarrow$1
- **(D)** P$\rightarrow$1, Q$\rightarrow$4, R$\rightarrow$2, S$\rightarrow$5

**Answer:** A

**Solution:**

(P) $I_0 = \frac{300}{30} = 10$, $\phi = 0$, $\therefore i \propto \sin\omega t$. P$\rightarrow$3

(Q) $X_L = \omega L = \frac{400 \times 100}{1000} = 40$, $Z = 50\ \Omega \Rightarrow I = 6$, $\tan\phi = -\frac{40}{30} = -\frac{4}{3}$, $\phi = -53^\circ$. Q$\rightarrow$5

(R) $X_C = \frac{1}{\omega C} = 50\ \Omega$, $X_L = \omega L = 10\ \Omega$, $Z = 50\ \Omega$, $I_0 = \frac{300}{50} = 6$ A, $\tan\phi = \frac{4}{3} \rightarrow \phi = 53^\circ$. R$\rightarrow$2

(S) $X_C = \frac{1}{\omega C} = 50\ \Omega$, $X_L = \omega L = 50\ \Omega$, $R = 60\ \Omega$, $Z = 60\ \Omega$, $I_0 = \frac{300}{60} = 5$ A, $\phi = 0^\circ \rightarrow$ condition of resonance. S$\rightarrow$1


---

## Q16 · Atoms · OK · PDF page 14

List-I shows various functional dependencies of energy (E) on the atomic number (Z). Energies associated with certain phenomena are given in List-II.

Choose the option that describes the correct match between the entries in List-I to those in List-II.

<b>List-I</b>

(P) $E \propto Z^2$

(Q) $E \propto (Z-1)^2$

(R) $E \propto Z(Z-1)$

(S) E is practically independent of Z

<b>List-II</b>

(1) energy of characteristic x-rays

(2) electrostatic part of the nuclear binding energy for stable nuclei with mass numbers in the range 30 to 170

(3) energy of continuous x-rays

(4) average nuclear binding energy per nucleon for stable nuclei with mass numbers in the range 30 to 170

(5) energy of radiation due to electronic transitions from hydrogen-like atoms

- **(A)** P$\rightarrow$4, Q$\rightarrow$3, R$\rightarrow$1, S$\rightarrow$2
- **(B)** P$\rightarrow$5, Q$\rightarrow$2, R$\rightarrow$1, S$\rightarrow$4
- **(C)** P$\rightarrow$5, Q$\rightarrow$1, R$\rightarrow$2, S$\rightarrow$4 ✅
- **(D)** P$\rightarrow$3, Q$\rightarrow$2, R$\rightarrow$1, S$\rightarrow$5

**Answer:** C

**Solution:**

(P) Energy of radiation due to electronic transitions from hydrogen-like atoms: $E = 13.6 \times Z^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)$, $E \propto Z^2$. P$\rightarrow$5

(Q) Energy of characteristic x-rays (Moseley's law): $E = 13.6 \times (Z-1)^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)$, $E \propto (Z-1)^2$. Q$\rightarrow$1

(R) Electrostatic part of the nuclear binding energy for stable nuclei with mass numbers in the range 30 to 170: $E \propto Z(Z-1)$. R$\rightarrow$2

(S) Average nuclear binding energy per nucleon for stable nuclei with mass number in the range 30 to 170 is practically independent of Z. S$\rightarrow$4
