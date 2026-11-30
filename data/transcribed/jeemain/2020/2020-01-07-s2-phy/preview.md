# 7 Jan 2020 Shift 2 · Physics

25 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-01-07-s2/careerpoint_que_1733310658.pdf`


---

## Q1 · Moving Charges and Magnetism · OK · PDF page 1

A particle of mass m and charge q has an initial velocity $\vec{v} = v_0\hat{j}$. If an electric field $\vec{E} = E_0\hat{i}$ and magnetic field $\vec{B} = B_0\hat{i}$ act on the particle, its speed will double after a time :

- **(A)** $\frac{3mv_0}{qE_0}$
- **(B)** $\frac{\sqrt{2}mv_0}{qE_0}$
- **(C)** $\frac{\sqrt{3}mv_0}{qE_0}$ ✅
- **(D)** $\frac{2mv_0}{qE_0}$

**Answer:** C

**Solution:**

$\Rightarrow V_x^2 + V_y^2 = V^2$

$\Rightarrow V_0^2 + V^2 = 4V_0^2$

$\Rightarrow V = \sqrt{3}V_0$

Velocity in the direction of $\vec{E}$ will change

$u_x = 0$

$v_x = \sqrt{3}V_0$

$a_x = \frac{qE_0}{m}$

$t = \frac{\sqrt{3}mV_0}{qE_0}$


---

## Q2 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 1

In the figure, potential difference between A and B is :

<img src="images/jeemain-2020-01-07-s2-phy-q2/1.png" alt="circuit: a 30 V battery in series with a 10 kilo-ohm resistor, then at A a diode in the top wire leading to a 10 kilo-ohm resistor on the right; a second 10 kilo-ohm resistor is connected between A and B in the middle branch; B is on the bottom wire">

- **(A)** 10 V ✅
- **(B)** zero
- **(C)** 5 V
- **(D)** 15 V

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q2/2.png" alt="the same circuit with the diode replaced by a plain wire (diode conducting): current i1 leaves the 30 V battery through the 10 kilo-ohm resistor to A, where it splits, current i going down through the middle 10 kilo-ohm resistor">

$i_1 = \frac{30}{15 \times 10^3}$

$i_1 = 2 \times 10^{-3}$

$i = \frac{i_1}{2} = 10^{-3}$

$\Delta V = iR = 10^{-3} \times 10 \times 10^3 = 10\,\text{V}$


---

## Q3 · Electromagnetic Induction · NEEDS_REVIEW · PDF page 2

An emf of 20 V is applied at time t = 0 to a circuit containing in series 10 mH inductor and $5\,\Omega$ resistor. The ratio of the currents at time t = $\infty$ and at t = 40 s is close to: (Take $e^2 = 7.389$)

- **(A)** 1.15
- **(B)** 1.06 ✅
- **(C)** 1.46
- **(D)** 0.84

**Answer:** B

> ⚠️ Please decide by hand against NTA's final key. As printed (L = 10 mH, R = 5 ohm, t = 40 s) Rt/L = 20000 and the ratio is exactly 1, which is no option; 1.06 is merely the nearest option, as the source argues. The hint e^2 = 7.389 suggests intended data with Rt/L = 2 (e.g. t = 4 ms), giving 1/(1 - e^-2) = 1.156, option 1 (1.15). If NTA's key is 1.06 keep B; if it is 1.15, restore the intended data and set A; if NTA dropped it, mark BONUS.

**Solution:**

$i = i_0(1 - e^{-Rt/L})$

$i = i_0\left(1 - e^{\frac{-5 \times 40}{10 \times 10^{-3}}}\right)$

$\frac{i_0}{i} \approx 1$

Then most appropriate option is 1.06


---

## Q4 · Wave Optics · OK · PDF page 2

In a Young's double slit experiment, the separation between the slits is 0.15 mm. In the experiment, a source of light of wavelength 589 nm is used and the interference pattern is observed on a screen kept 1.5 m away. The separation between the successive bright fringes on the screen is -

- **(A)** 6.9 mm
- **(B)** 4.9 mm
- **(C)** 3.9 mm
- **(D)** 5.9 mm ✅

**Answer:** D

**Solution:**

$\beta = \frac{\lambda D}{d}$

$= \frac{1.5 \times 589 \times 10^{-9}}{0.15 \times 10^{-3}}$

$= 5.9$ mm


---

## Q5 · Gravitation · OK · PDF page 2

A box weighs 196 N on a spring balance at the north pole. Its weight recorded on the same balance if it is shifted to the equator is close to (Take g = 10 ms<sup>&minus;2</sup> at the north pole and the radius of the earth = 6400 km)

- **(A)** 194.32 N
- **(B)** 195.66 N
- **(C)** 195.32 N ✅
- **(D)** 194.66 N

**Answer:** C

**Solution:**

$W = Mg - M\omega^2 R$

$= 196 - (19.6)\left(\frac{2\pi}{24 \times 3600}\right)^2 \times 6400 \times 10^3$

$W = 195.32$


---

## Q6 · System of Particles and Rotational Motion · OK · PDF page 3

Mass per unit area of a circular disc of radius a depends on the distance r from its centre as $\sigma(r) = A + Br$. The moment of inertia of the disc about the axis, perpendicular to the plane and passing through its centre is-

- **(A)** $2\pi a^4\left(\frac{A}{4} + \frac{aB}{5}\right)$ ✅
- **(B)** $\pi a^4\left(\frac{A}{4} + \frac{aB}{5}\right)$
- **(C)** $2\pi a^4\left(\frac{aA}{4} + \frac{B}{5}\right)$
- **(D)** $2\pi a^4\left(\frac{A}{4} + \frac{B}{5}\right)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q6/1.png" alt="a circular disc with a thin concentric ring of radius r and thickness dr marked by dashed circles">

$dI = dm\,r^2$

$= \sigma 2\pi r(dr)r^2$

$\int dI = \int_0^a 2\pi r^3 (A + Br)\,dr$

$I = 2\pi a^4\left(\frac{A}{4} + \frac{aB}{5}\right)$


---

## Q7 · Current Electricity · OK · PDF page 3

In a building there are 15 bulbs of 45 W, 15 bulbs of 100 W, 15 small fans of 10 W and 2 heaters of 1 kW. The voltage of electric main is 220 V. The minimum fuse capacity (rated value) of the building will be -

- **(A)** 15 A
- **(B)** 10 A
- **(C)** 25 A
- **(D)** 20 A ✅

**Answer:** D

**Solution:**

Total Power $= 15 \times 45 + 15 \times 100 + 15 \times 10 + 2 \times 10^3 = VI$

$I = \frac{4325}{V} = \frac{4325}{220}$

$= 19.66$

$I \approx 20$ A


---

## Q8 · Waves · OK · PDF page 3

A stationary observer receives sound from two identical tuning forks, one of which approaches and the other one recedes with the same speed (much less than the speed of sound). The observer hears 2 beats/sec. The oscillation frequency of each tuning fork is $\nu_0 = 1400$ Hz and the velocity of sound in air is 350 m/s. The speed of each tuning fork is close to -

- **(A)** $\frac{1}{4}$ m/s ✅
- **(B)** $\frac{1}{2}$ m/s
- **(C)** $\frac{1}{8}$ m/s
- **(D)** 1 m/s

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q8/1.png" alt="an observer standing between two tuning forks of frequency f0, each moving with speed v to the right, so that the left fork approaches the observer and the right fork recedes">

$f_1 = \left(\frac{c}{c - v}\right)f_0$

$f_2 = \left(\frac{c}{c + v}\right)f_0$

beat frequency $= f_1 - f_2$

$= cf_0\left(\frac{1}{c - v} - \frac{1}{c + v}\right)$

$= cf_0\left(\frac{2v}{c^2 - v^2}\right)$

$c \gg v$

$= \frac{2f_0 v}{c} = 2$

$v = \frac{1}{4}$ m/s


---

## Q9 · Thermodynamics · OK · PDF page 4

Two ideal Carnot engines operate in cascade (all heat given up by one engine is used by the other engine to produce work) between temperature, $T_1$ and $T_2$. The temperature of the hot reservoir of the first engine is $T_1$ and the temperature of the cold reservoir of the second engine is $T_2$. T is temperature of the sink of first engine which is also the source for the second engine. How is T related to $T_1$ and $T_2$, if both the engines perform equal amount of work ?

- **(A)** $T = \sqrt{T_1 T_2}$
- **(B)** $T = \frac{T_1 + T_2}{2}$ ✅
- **(C)** $T = \frac{2T_1 T_2}{T_1 + T_2}$
- **(D)** $T = 0$

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q9/1.png" alt="two Carnot engines H in cascade: the first takes heat Q1 from the reservoir at T1, does work W and gives Q2 to the reservoir at T; the second takes Q2 from T, does work W and gives Q3 to the reservoir at T2">

$\frac{Q_2}{Q_1} = \frac{T}{T_1}$ ......... (i)

$\frac{Q_3}{Q_1} = \frac{T_2}{T}$ ......... (ii)

$\frac{Q_3}{Q_1} = \frac{T_2}{T_1}$ ......... (iii)

work is same

$Q_1 - Q_2 = Q_2 - Q_3$

$\Rightarrow Q_1 + Q_3 = 2Q_2$

$\Rightarrow \frac{T_1}{T} + \frac{T_2}{T} = 2$

$T = \frac{T_1 + T_2}{2}$


---

## Q10 · Nuclei · OK · PDF page 5

The activity of a radioactive sample falls from $700\ \text{s}^{-1}$ to $500\ \text{s}^{-1}$ in 30 minutes. Its half life is close to -

- **(A)** 66 min
- **(B)** 52 min
- **(C)** 62 min ✅
- **(D)** 72 min

**Answer:** C

**Solution:**

$A = A_0 e^{-\lambda t}$

$500 = 700\,e^{-\lambda \times 30}$

$\ln\frac{7}{5} = \lambda \times 30$

$T = \frac{\ln 2}{\lambda} = \frac{30}{\ln\frac{7}{5}} \times \ln 2$

$T_{Half} \approx 62$ min


---

## Q11 · Magnetism and Matter · OK · PDF page 5

<img src="images/jeemain-2020-01-07-s2-phy-q11/1.png" alt="B-H hysteresis loop of a ferromagnetic material: B axis in tesla marked at 1.0, 2.0, -1.0, -2.0 and H axis in A/m marked at -150, -50, 50, 150; the virgin curve rises from the origin to saturation and the dashed loop crosses the B axis near 1.0 and the H axis near -50 and 50">

The figure gives experimentally measured B vs. H variation in a ferromagnetic material. The retentivity, co-ercivity and saturation, respectively, of the material are -

- **(A)** 1.0 T, 50 A/m and 1.5 T ✅
- **(B)** 1.5 T, 50 A/m and 1.0 T
- **(C)** 1.5 T, 50 A/m and 1.0 T
- **(D)** 150 A/m, 1.0 T and 1.5 T

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q11/2.png" alt="hysteresis loop with arrows marking the retentivity (B-axis intercept), the co-ercivity (H-axis intercept) and the saturation magnetization (height at the top of the loop)">

Retentivity = 1.0 T

Co-ercivity = 50 A/m

Saturation = 1.5 T


---

## Q12 · Electromagnetic Waves · OK · PDF page 6

The electric field of a plane electromagnetic wave is given by &ndash;

$\vec{E} = E_0\frac{\hat{i} + \hat{j}}{\sqrt{2}}\cos(kz + \omega t)$

At t = 0, a positively charged particle is at the point (x,y,z) = $\left(0, 0, \frac{\pi}{k}\right)$. If its instantaneous velocity at (t = 0) is $v_0\hat{k}$, the force acting on it due to the wave is -

- **(A)** parallel to $\hat{k}$
- **(B)** antiparallel to $\frac{\hat{i} + \hat{j}}{\sqrt{2}}$ ✅
- **(C)** zero
- **(D)** parallel to $\frac{\hat{i} + \hat{j}}{\sqrt{2}}$

**Answer:** B

**Solution:**

$\vec{E} = +E_0\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)\cos\pi$ (at t = 0)

Force due to magnetic field is in direction $q(\vec{v} \times \vec{B})$ &amp; $\vec{v} \parallel \hat{k}$

hence

$\vec{F} = q(\vec{E} + \vec{V} \times \vec{B})$

F is in direction of $\vec{E}$

i.e. $-\left(\frac{\hat{i} + \hat{j}}{\sqrt{2}}\right)$


---

## Q13 · Work, Energy and Power · OK · PDF page 6

An elevator in a building can carry a maximum of 10 person, with the average mass of each person being 68 kg. The mass of the elevator itself is 920 kg and it moves with a constant speed of 3 m/s. The frictional force opposing the motion is 6000 N. If the elevator is moving up with its full capacity, the power delivered by the motor to the elevator (g = 10 m/s<sup>2</sup>) must be at least :

- **(A)** 56300 W
- **(B)** 48000 W
- **(C)** 66000 W ✅
- **(D)** 62360 W

**Answer:** C

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q13/1.png" alt="free-body diagram of the elevator: tension T upward, the opposing friction force 6000 downward, and the weights 6800 (persons) and 9200 (elevator) downward">

$T = 6800 + 9200 + 6000$

$= 22000$ N

Power $= TV = 22000 \times 3$

$= 66000$ W


---

## Q14 · Electromagnetic Induction · OK · PDF page 7

A planar loop of wire rotates in a uniform magnetic field. Initially, at t = 0, the plane of the loop is perpendicular to the magnetic field. If it rotates with a period of 10s about an axis in its plane then the magnitude of induced emf will be maximum and minimum, respectively at -

- **(A)** 2.5 s and 7.5 s
- **(B)** 2.5 s and 5.0 s ✅
- **(C)** 5.0 s and 7.5 s
- **(D)** 5.0 s and 10.0 s

**Answer:** B

**Solution:**

$\phi = \vec{B} \cdot \vec{A} = BA\cos\omega t$

$|\varepsilon| = BA\omega\sin\omega t$

$\varepsilon_{max}$ when $\omega t = \frac{\pi}{2} \Rightarrow t = 2.5$ sec

$\varepsilon_{min}$ when $\omega t = \pi \Rightarrow t = 5$ sec


---

## Q15 · Dual Nature of Radiation and Matter · OK · PDF page 7

An electron (of mass m) and a photon have the same energy E in the range of a few eV. The ratio of the de-Broglie wavelength associated with the electron and the wavelength of the photon is (c = speed of light in vaccum)

- **(A)** $\frac{1}{c}\left(\frac{2E}{m}\right)^{\frac{1}{2}}$
- **(B)** $\frac{1}{c}\left(\frac{E}{2m}\right)^{\frac{1}{2}}$ ✅
- **(C)** $\left(\frac{E}{2m}\right)^{\frac{1}{2}}$
- **(D)** $c(2mE)^{\frac{1}{2}}$

**Answer:** B

**Solution:**

$\lambda_{De-broglie} = \frac{h}{p} = \frac{h}{\sqrt{2mE}}$

$\lambda_{Photon} = \frac{hc}{E}$

Ratio $= \frac{1}{c}\sqrt{\frac{E}{2m}}$


---

## Q16 · Mechanical Properties of Fluids · OK · PDF page 7

An ideal fluid flows (laminar flow) through a pipe of non-uniform diameter. The maximum and minimum diameters of the pipes are 6.4 cm and 4.8 cm, respectively. The ratio of the minimum and the maximum velocity of fluid in this pipe is :

- **(A)** $\frac{9}{16}$ ✅
- **(B)** $\frac{\sqrt{3}}{2}$
- **(C)** $\frac{3}{4}$
- **(D)** $\frac{81}{256}$

**Answer:** A

**Solution:**

$A_1 v_1 = A_2 v_2$

$\frac{v_{min}}{v_{max}} = \frac{A_{min}}{A_{max}}$

$\frac{v_{min}}{v_{max}} = \left(\frac{4.8}{6.4}\right)^2$

$= \frac{9}{16}$


---

## Q17 · Units and Measurement · OK · PDF page 8

The dimension of $\frac{B^2}{2\mu_0}$, where B is magnetic field and $\mu_0$ is the magnetic permeability of vaccum, is :

- **(A)** $ML^2T^{-2}$
- **(B)** $MLT^{-2}$
- **(C)** $ML^{-1}T^{-2}$ ✅
- **(D)** $ML^2T^{-1}$

**Answer:** C

**Solution:**

$\frac{B^2}{2\mu_0}$ = Energy per unit volume

Dimension $\Rightarrow \frac{ML^2T^{-2}}{L^3}$

$\Rightarrow ML^{-1}T^{-2}$


---

## Q18 · Ray Optics and Optical Instruments · OK · PDF page 8

A thin lens made of glass (refractive index = 1.5) of focal length f = 16 cm is immersed in a liquid of refractive index 1.42. If its focal length in liquid is $f_l$, then the ratio $f_l / f$ is closed to the integer

- **(A)** 1
- **(B)** 17
- **(C)** 9 ✅
- **(D)** 5

**Answer:** C

**Solution:**

$\frac{1}{f} = \left(\frac{\mu_2 - \mu_1}{\mu_1}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)$

$\frac{1}{f} = \left(\frac{1.5 - 1}{1}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)$ .... (i)

$\frac{1}{f_1} = \left(\frac{1.5 - 1.42}{1.42}\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)$ .... (ii)

$\frac{f_1}{f} = \frac{0.5}{0.056} \approx 9$


---

## Q19 · Laws of Motion · OK · PDF page 8

A mass of 10 kg is suspended by a rope of length 4m, from the ceiling. A force F is applied horizontally at the mid-point of the rope such that the top half of the rope makes an angle of 45&deg; with the vertical. Then F equals : (Take g = 10 ms<sup>&minus;2</sup> and the rope to be massless) -

- **(A)** 90 N
- **(B)** 100 N ✅
- **(C)** 70 N
- **(D)** 75 N

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q19/1.png" alt="a mass m = 10 kg hanging from the ceiling by a rope whose top half makes 45 degrees with the vertical, with tension T along the top half and a horizontal force F applied at the mid-point">

$T\cos 45^\circ = 100$

$T\sin 45^\circ = 100 = F$

$F = 100$ N


---

## Q20 · Kinetic Theory · BONUS · PDF page 9

Under an adiabatic process, the volume of an ideal gas gets doubled. Consequently the mean collision time between the gas molecule changes from $\tau_1$ to $\tau_2$. If $\frac{C_P}{C_V} = \gamma$ for this gas then a good estimate for $\frac{\tau_2}{\tau_1}$ is given by -

- **(A)** $\left(\frac{1}{2}\right)^{\frac{\gamma + 1}{2}}$ ✅
- **(B)** $\frac{1}{2}$
- **(C)** $\left(\frac{1}{2}\right)^{\gamma}$
- **(D)** 2

**Answer:** A

> ⚠️ The PDF gives the answer as [BONUS] (NTA answer is [1]). The working gives tau2/tau1 = 2^((gamma+1)/2), which is not among the options (option 1 is its reciprocal form). Option A, NTA's answer, is entered.

**Solution:**

$\tau \propto \frac{V}{\sqrt{T}}$ ..... (i)

$TV^{\gamma - 1}$ = constant ..... (ii)

$\tau \propto \frac{V}{V^{\frac{-\gamma + 1}{2}}}$

$\tau \propto V^{\frac{1 + \gamma}{2}}$

$\frac{\tau_2}{\tau_1} = (2)^{\frac{\gamma + 1}{2}}$


---

## Q21 · Current Electricity · OK · PDF page 9

The balancing length for a cell is 560 cm in a potentiometer experiment. When an external resistance of $10\,\Omega$ is connected in parallel to the cell, the balancing length changes by 60 cm. If the internal resistance of the cell is $\frac{N}{10}\,\Omega$, where N is an integer then value of N is ................ .


**Answer:** 12 (± 0)

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q21/1.png" alt="potentiometer circuit: driver cell E0 with resistance R0 across the wire, balance point at 560 cm from the left end, a galvanometer G connected to the cell E0 of internal resistance r = N/10">

$E = 560\,x$ ...... (i)

$x \to$ potential gradient

$E - ir = 500x$

$\frac{10E}{10 + r} = 500x$ ...... (ii)

(i) $\div$ (ii)

<img src="images/jeemain-2020-01-07-s2-phy-q21/2.png" alt="the same potentiometer circuit with a 10 ohm resistor connected in parallel with the cell of internal resistance r, balance point at 500 cm">

$r = 1.2\,\Omega$

$\frac{N}{10} = 1.2$

$N = 12$


---

## Q22 · Electrostatic Potential and Capacitance · OK · PDF page 10

A 60 pF capacitor is fully charged by a 20 V supply. It is then disconnected from the supply and is connected to another uncharged 60pF capacitor in parallel. The electrostatic energy that is lost in this process by the time the charge is redistributed between them is (in nJ) .................... .


**Answer:** 6 (± 0)

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q22/1.png" alt="two circuits: a capacitor C with one plate at potential V0 and the other at 0; then the same capacitor connected in parallel with a second uncharged capacitor C, both at potential V0/2 on one side and 0 on the other">

$\Delta E = \frac{1}{2}CV_0^2 - 2\left(\frac{1}{2}C\left(\frac{V_0}{2}\right)^2\right)$

$= \frac{CV_0^2}{4}$

$= 6 \times 10^{-9} = 6$ nJ


---

## Q23 · Motion in a Plane · OK · PDF page 10

The sum of two forces $\vec{P}$ and $\vec{Q}$ is $\vec{R}$ such that $|\vec{R}| = |\vec{P}|$. The angle $\theta$ (in degrees) that the resultant of $2\vec{P}$ and $\vec{Q}$ will make with $\vec{Q}$ is, .............. .


**Answer:** 90 (± 0)

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q23/1.png" alt="two vector triangles: P and Q adding to give R; and 2P and Q adding to give R', with the angle alpha between R' and Q">

$\vec{P} + \vec{Q} = \vec{R}$

$P^2 + Q^2 + 2PQ\cos\theta = R^2 = P^2$

$2P\cos\theta + Q = 0$ ...(1)

$\tan\alpha = \frac{2P\sin\theta}{2P\cos\theta + Q}$ ...(2)

From (1) &amp; (2)

$\alpha = 90^\circ$


---

## Q24 · Thermal Properties of Matter · OK · PDF page 11

M grams of steam at $100^\circ$ C is mixed with 200 g of ice at its melting point in a thermally insulated container. If it produces liquid water at $40^\circ$ C [heat of vaporization of water is 540 cal/g and heat of fusion of ice is 80 cal/g], the value of M is ................ .


**Answer:** 40 (± 0)

**Solution:**

M gm steam at $100^\circ$C gives out M $\times$ 540 to become M gm water at $100^\circ$C, then $MS\Delta T = M \times 1 \times 60 = 60M$ to become M gm water at $40^\circ$C.

M gm ice at $0^\circ$C absorbs $200 \times 80 = 16000$ to become 200 gm water at $0^\circ$C, then $200 \times 1 \times 40 = 8000$ to become 200 gm water at $40^\circ$C.

Total heat = 600 M

Total heat = 24000 M

$600\,M = 240000$

$M = 40$ gm


---

## Q25 · Laws of Motion · OK · PDF page 11

<img src="images/jeemain-2020-01-07-s2-phy-q25/1.png" alt="a uniform cubical box on a rough floor with a horizontal force F applied at a point on its right face, a distance b above the centre of mass">

Consider a uniform cubical box of side a on a rough floor that is to be moved by applying minimum possible force F at a point b above its centre of mass (see figure). If the coefficient of friction is $\mu = 0.4$, the maximum possible value of $100 \times \frac{b}{a}$ for box not to topple before moving is .................. .


**Answer:** 50 (± 0)

**Solution:**

<img src="images/jeemain-2020-01-07-s2-phy-q25/2.png" alt="free-body diagram of the cube of side a: normal force N upward and force F horizontal at the right edge at height b above the centre, friction f to the left at the bottom left, weight Mg downward through the centre">

Torque about C.O.M.

$Fb + f\frac{a}{2} = N\frac{a}{2}$ ...(1)

$F \le f = \mu N$ ...(2)

$N = Mg$ ...(3)

$\mu N\left(b + \frac{a}{2}\right) = Mg\,\frac{a}{2}$

$\frac{b}{a} = 0.75$

which is not possible

Hence, answer should be $\frac{b}{a} = 0.5$ (maximum possible)

Ans. 50 $\left(\because 100\frac{b}{a} = 50\right)$
