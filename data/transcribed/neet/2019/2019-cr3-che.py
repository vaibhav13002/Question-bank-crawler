"""NEET (UG) 2019, 5 May, code R3, Chemistry (Q46 - Q90 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-cr3-che")
q, img, at = paper.q, paper.img, paper.at

at(22)

q(46, "Electrochemistry",
  p(r"For the cell reaction :",
    r"\(2\mathrm{Fe^{3+}(aq)} + 2\mathrm{I^-(aq)} \longrightarrow 2\mathrm{Fe^{2+}(aq)} + \mathrm{I_2(aq)}\)",
    r"\(E^\ominus_{cell} = 0.24\) V at 298 K. The standard Gibbs energy (\(\Delta_r G^\ominus\)) of the cell reaction is :",
    r"[Given that Faraday constant F = 96400 C mol<sup>-1</sup>]"),
  opts(r"23.16 kJ mol<sup>-1</sup>", r"-46.32 kJ mol<sup>-1</sup>", r"-23.16 kJ mol<sup>-1</sup>", r"46.32 kJ mol<sup>-1</sup>"),
  ["B"],
  p(r"The standard Gibbs energy (\(\Delta_r G^\circ\)) = \(-nFE^\ominus_{cell}\)",
    "Value of n = 2",
    r"\(\Delta G^\circ = -2 \times 96500 \times 0.24 = -46320\) J",
    r"= -46.32 kJ"))

q(47, "Alcohols, Phenols and Ethers",
  p("The compound that is most difficult to protonate is :",
    img(47, 22, (170, 780, 1020, 860), "four oxygen compounds: (1) phenol Ph-O-H, (2) water H-O-H, (3) methanol H3C-O-H, (4) dimethyl ether H3C-O-CH3")),
  opts("Ph-O-H (phenol)", "H-O-H (water)", "H<sub>3</sub>C-O-H (methanol)", "H<sub>3</sub>C-O-CH<sub>3</sub> (dimethyl ether)"),
  ["A"],
  p(r"Ph-\(\ddot{O}\)-H \(\rightarrow\) lone pair of oxygen in conjugation so less basic and difficult to protonated (Phenol)"))

q(48, "The d- and f-Block Elements",
  p("The manganate and permanganate ions are tetrahedral, due to:"),
  opts(r"The \(\pi\)-bonding involves overlap of d-orbitals of oxygen with d-orbitals of manganese.",
       r"The \(\pi\)-bonding involves overlap of p-orbitals of oxygen with d-orbitals of manganese.",
       r"There is no \(\pi\)-bonding.",
       r"The \(\pi\)-bonding involves overlap of p-orbitals of oxygen with p-orbitals of manganese."),
  ["B"],
  p(img(48, 23, (170, 85, 480, 300), "tetrahedral manganate (green) ion with two Mn=O and two Mn-O- bonds, and tetrahedral permanganate (purple) ion with four Mn=O bonds", level=130),
    "NCERT Page No. 233",
    r"......... The mangate and permanganate ions are tetrahedral ; the \(\pi\)-bonding takes place by overlap of p orbitals of oxygen with d orbitals of manganese."))

at(23)

q(49, "Amines",
  p("The correct order of basic strength of methyl substituted amines in aqueous solution is :"),
  opts(r"\(\mathrm{CH_3NH_2} > (\mathrm{CH_3})_2\mathrm{NH} > (\mathrm{CH_3})_3\mathrm{N}\)",
       r"\((\mathrm{CH_3})_2\mathrm{NH} > \mathrm{CH_3NH_2} > (\mathrm{CH_3})_3\mathrm{N}\)",
       r"\((\mathrm{CH_3})_3\mathrm{N} > \mathrm{CH_3NH_2} > (\mathrm{CH_3})_2\mathrm{NH}\)",
       r"\((\mathrm{CH_3})_3\mathrm{N} > (\mathrm{CH_3})_2\mathrm{NH} > \mathrm{CH_3NH_2}\)"),
  ["B"],
  p(r"\(K_b\) of methyl substituted amines in auous solution depand upon combined effect of +I of methyl and solubility in \(\mathrm{H_2O}\) by H-bonding and order is",
    r"\(K_b = (\mathrm{CH_3})_2\mathrm{NH} > \mathrm{CH_3}\text{-}\mathrm{NH_2} > (\mathrm{CH_3})_3\mathrm{N}\)"))

q(50, "Hydrocarbons",
  p(r"An alkene &quot;A&quot; on reaction with \(\mathrm{O_3}\) and Zn gives propanone and ethanol in equimolar ratio. Addition of HCl to alkene &quot;A&quot; gives &quot;B&quot; as the product. The structure of product &quot;B&quot; is:",
    img(50, 23, (170, 925, 900, 1190), "four structures: (1) CH3-CH(Cl)-CH(CH3)2, (2) Cl-CH2-CH2-CH(CH3)2, (3) CH3-CH2-CH(CH3)-CH2Cl, (4) CH3-CH2-C(CH3)2-Cl")),
  opts(r"\(\mathrm{CH_3}\text{-}\mathrm{CH(Cl)}\text{-}\mathrm{CH(CH_3)_2}\)", r"\(\mathrm{Cl}\text{-}\mathrm{CH_2}\text{-}\mathrm{CH_2}\text{-}\mathrm{CH(CH_3)_2}\)",
       r"\(\mathrm{CH_3}\text{-}\mathrm{CH_2}\text{-}\mathrm{CH(CH_3)}\text{-}\mathrm{CH_2Cl}\)", r"\(\mathrm{CH_3}\text{-}\mathrm{CH_2}\text{-}\mathrm{C(CH_3)_2}\text{-}\mathrm{Cl}\)"),
  ["D"],
  p(img(50, 23, (170, 1235, 640, 1500), "alkene A reacting with O3 and Zn/H2O to give propanone and ethanal, and with HCl to give B; A is (CH3)2C=CH-CH3"),
    img(50, 24, (170, 90, 420, 190), "B is 2-chloro-2-methylbutane, CH3-C(Cl)(CH3)-CH2-CH3"),
    "Formation of B from A is Markonikoff rule addition by E.A.R. mechanism"),
  note="Question prints 'ethanol' for the ozonolysis product; the solution shows ethanal (CH3CHO).")

at(24)

q(51, "Classification of Elements and Periodicity in Properties",
  p("For the second period elements the correct increasing order of first ionization enthalpy is :"),
  opts("Li &lt; Be &lt; B &lt; C &lt; O &lt; N &lt; F &lt; Ne", "Li &lt; Be &lt; B &lt; C &lt; N &lt; O &lt; F &lt; Ne",
       "Li &lt; B &lt; Be &lt; C &lt; O &lt; N &lt; F &lt; Ne", "Li &lt; B &lt; Be &lt; C &lt; N &lt; O &lt; F &lt; Ne"),
  ["C"],
  p("Li, Be &gt; B, C, N &gt; O, F, Ne : IP increases across the period, with the exceptions Be &gt; B and N &gt; O",
    "Correct order of IP",
    "Ne &gt; F &gt; N &gt; O &gt; C &gt; Be &gt; B &gt; Li",
    "So, Answer is (3)"))

q(52, "Some Basic Concepts of Chemistry",
  p("A gas at 350 K and 15 bar has molar volume 20 percent smaller than that for an ideal gas under the same conditions. The correct option about the gas and its compressibility factor (Z) is :"),
  opts(r"Z &lt; 1 and repulsive forces are dominant.", r"Z &gt; 1 and attractive forces are dominant.",
       r"Z &gt; 1 and repulsive forces are dominant.", r"Z &lt; 1 and attractive forces are dominant."),
  ["D"],
  p(r"\(V_i = V\),",
    r"\(V_r = V - 0.2V = 0.8V\)",
    r"if value of Z &lt; 1 then attractive forces are dominant. \(\left(Z = \frac{V_r}{V_i} = 0.8\right)\)"))

q(53, "Electrochemistry",
  p(r"For a cell involving one electron \(E^0_{cell} = 0.59\) V at 298 K, the equilibrium constant for the cell reaction is :",
    r"[Given that \(\frac{2.303RT}{F} = 0.059\) V at T = 298 K]"),
  opts(r"\(1.0 \times 10^{30}\)", r"\(1.0 \times 10^{2}\)", r"\(1.0 \times 10^{5}\)", r"\(1.0 \times 10^{10}\)"),
  ["D"],
  p("Nernst equation :",
    r"\(E_{cell} = E^\ominus_{cell} - \frac{0.059}{n}\log Q_C\)",
    r"at equilibrium \(E_{cell} = 0,\ Q_C = K_C\)",
    r"\(E^\ominus_{cell} = \frac{0.059}{n}\log K_C\)  Value of \(E^\ominus_{cell} = 0.59\) V",
    r"\(0.59 = \frac{0.059}{1}\log K_C\)  Value of n = 1",
    r"\(K_C\) = antilog 10",
    r"\(K_C = 1 \times 10^{10}\)"))

at(25)

q(54, "Equilibrium",
  p("Which will make basic buffer?"),
  opts(r"100 mL of 0.1 M HCl + 100 mL of 0.1 M NaOH", r"50 mL of 0.1 M NaOH + 25 mL of 0.1 M \(\mathrm{CH_3COOH}\)",
       r"100 mL of 0.1 M \(\mathrm{CH_3COOH}\) + 100 mL of 0.1 M NaOH", r"100 mL of 0.1 M HCl + 200 mL of 0.1 M \(\mathrm{NH_4OH}\)"),
  ["D"],
  p("Acid-Base Titration :",
    r"\(\mathrm{HCl} + \mathrm{NH_4OH} \longrightarrow \mathrm{NH_4Cl}\)",
    "10 m mole, 20 m mole, 10 m mole (20 - 10)",
    "HCl is limiting reagent",
    r"Solution contain \(\mathrm{NH_4OH}\) &amp; \(\mathrm{NH_4Cl}\) (WB) (SAWB)",
    "The basic buffer will form."))

q(55, "The p-Block Elements",
  p(r"Which is the correct thermal stability order for \(\mathrm{H_2E}\) (E = O, S, Se, Te and Po) ?"),
  opts(r"\(\mathrm{H_2Se} &lt; \mathrm{H_2Te} &lt; \mathrm{H_2Po} &lt; \mathrm{H_2O} &lt; \mathrm{H_2S}\)", r"\(\mathrm{H_2S} &lt; \mathrm{H_2O} &lt; \mathrm{H_2Se} &lt; \mathrm{H_2Te} &lt; \mathrm{H_2Po}\)",
       r"\(\mathrm{H_2O} &lt; \mathrm{H_2S} &lt; \mathrm{H_2Se} &lt; \mathrm{H_2Te} &lt; \mathrm{H_2Po}\)", r"\(\mathrm{H_2Po} &lt; \mathrm{H_2Te} &lt; \mathrm{H_2Se} &lt; \mathrm{H_2S} &lt; \mathrm{H_2O}\)"),
  ["D"],
  p("In oxygen family down the group thermal stability decreses",
    "order of thermal stability",
    r"\(\mathrm{H_2O} &gt; \mathrm{H_2S} &gt; \mathrm{H_2Se} &gt; \mathrm{H_2Te} &gt; \mathrm{H_2Po}\)",
    "This is because M-H bond dissociation energy decreases down the group with the increase in the size of central atom."))

at(26)

q(56, "Solutions",
  p("For an ideal solution, the correct option is :"),
  opts(r"\(\Delta_{mix}G = 0\) at constant T and P", r"\(\Delta_{mix}S = 0\) at constant T and P",
       r"\(\Delta_{mix}V \neq 0\) at constant T and P", r"\(\Delta_{mix}H = 0\) at constant T and P"),
  ["D"],
  p("For ideal solution",
    r"\(\Delta_{mix}G &lt; 0\) at constant T and P",
    r"\(\Delta_{mix}S &gt; 0\) at constant T and P",
    r"\(\Delta_{mix}V = 0\) at constant T and P",
    r"\(\Delta_{mix}H = 0\) at constant T and P"))

q(57, "Biomolecules",
  p("The biodegradable polymer is :"),
  opts("Buna-S", "nylon-6, 6", "nylon 2-nylon 6", "nylon-6"),
  ["C"],
  p("Nylon-2-Nylon-6 Biodegradable polymer (XII) Page No. 444(NCERT) Chapter Polymer"),
  note="Syllabus: Polymers (not in the NEET 2026 syllabus)")

q(58, "Classification of Elements and Periodicity in Properties",
  p("Enzymes that utilize ATP in phosphate transfer require an alkaline erath metal (M) as the cofactor. M is :"),
  opts("Sr", "Be", "Mg", "Ca"),
  ["C"],
  None)

q(59, "Chemical Kinetics",
  p("If the rate constant for a first order reaction is k, the time (t) required for the completion of 99% of the reaction is given by :"),
  opts(r"t = 2.303 /k", r"t = 0.693 / k", r"t = 6.909 /k", r"t = 4.606 / k"),
  ["D"],
  p("The 1<sup>st</sup> order reaction",
    r"\(t = \frac{2.303}{k}\log\frac{a}{a-x}\)",
    r"\(= \frac{2.303}{k}\log\frac{100}{100-99}\)",
    r"\(= \frac{2.303}{k}\log 10^2\)",
    r"\(= \frac{2.303}{k} \times 2 \times \log 10\)",
    r"\(\frac{2.303 \times 2}{k} = \frac{4.606}{k}\)"))

at(27)

q(60, "Chemical Bonding and Molecular Structure",
  p(r"Which of the following diatomic molecular species has only \(\pi\) bonds according to Molecular orbital Theory"),
  opts(r"\(\mathrm{Be_2}\)", r"\(\mathrm{O_2}\)", r"\(\mathrm{N_2}\)", r"\(\mathrm{C_2}\)"),
  ["D"],
  p("MOT :-",
    img(60, 27, (170, 540, 800, 900), "molecular orbital diagram of C2 with the two pi 2px and pi 2py orbitals each holding two electrons and the sigma 2pz orbital empty"),
    r"\(\mathrm{C_2}\) contains \(2\pi\) bond as it have \(4\pi\) electron in molecular orbitals"))

q(61, "Equilibrium",
  p(r"pH of a saturated solution of \(\mathrm{Ca(OH)_2}\) is 9. The solubility product (\(K_{sp}\)) of \(\mathrm{Ca(OH)_2}\) is"),
  opts(r"\(0.5 \times 10^{-10}\)", r"\(0.5 \times 10^{-15}\)", r"\(0.25 \times 10^{-10}\)", r"\(0.125 \times 10^{-15}\)"),
  ["B"],
  p(r"pH of saturated solution of \(\mathrm{Ca(OH)_2} = 9\)",
    r"pOH of saturated solution of \(\mathrm{Ca(OH)_2} = 5\)",
    r"\(\mathrm{OH^-} = 10^{-5}\)",
    r"\(\mathrm{Ca(OH)_2} \rightleftharpoons \mathrm{Ca^{2+}} + 2\mathrm{OH^-}\)  (S, 2S : \(\frac{1}{2} \times 10^{-5}\), \(10^{-5}\))",
    r"solubility (s) = \(\frac{1}{2} \times 10^{-5}\)",
    r"\(K_{sp} = [\mathrm{Ca^{2+}}][\mathrm{OH^-}]^2 = [\frac{1}{2} \times 10^{-5}][10^{-5}]^2 = 0.5 \times 10^{-15}\)"))

at(28)

q(62, "Solutions",
  p("The mixture that forms maximum boiling azeotrope is :"),
  opts("Heptane + Octane", "Water + Nitric acid", "Ethanol + Water", "Acetone + Carbon disulphide"),
  ["B"],
  p(r"The maximum boiling azeotrope is shows by negative deviation solution so it is \(\mathrm{H_2O}\) and \(\mathrm{HNO_3}\) mixture"))

q(63, "Structure of Atom",
  p("4d, 5p, 5f and 6p orbitals are arranged in the order of decreasing energy. The correct option is :"),
  opts("5f &gt; 6p &gt; 4d &gt; 5p", "5f &gt; 6p &gt; 5p &gt; 4d", "6p &gt; 5f &gt; 5p &gt; 4d", "6p &gt; 5f &gt; 4d &gt; 5p"),
  ["B"],
  p(r"Energy \(\propto\) value of (n+l)",
    "Orbitals, (n+l) value :",
    "5f : 5 + 3 = 8",
    "6p : 6 + 1 = 7",
    "4d : 4 + 2 = 6",
    "5p : 5 + 1 = 6"))

q(64, "Classification of Elements and Periodicity in Properties",
  p("Which of the following is an amphoteric hydroxide"),
  opts(r"\(\mathrm{Be(OH)_2}\)", r"\(\mathrm{Sr(OH)_2}\)", r"\(\mathrm{Ca(OH)_2}\)", r"\(\mathrm{Mg(OH)_2}\)"),
  ["A"],
  p(r"\(\mathrm{Be(OH)_2}\) is a Amphoteric Hydroxide [diagonal relationship with \(\mathrm{Al(OH)_3}\)]"))

q(65, "The p-Block Elements",
  p("Which of the following is incorrect statement ?"),
  opts(r"\(\mathrm{SnF_4}\) is ionic in nature", r"\(\mathrm{PbF_4}\) is covalent in nature",
       r"\(\mathrm{SiCl_4}\) is easily hydrolysed", r"\(\mathrm{GeX_4}\) (X = F, Cl, Br, I) is more stable than \(\mathrm{GeX_2}\)."),
  ["B"],
  p(r"\(\mathrm{PbF_4}\) and \(\mathrm{SnF_4}\) are exceptions they are ionic in nature"))

at(29)

q(66, "Thermodynamics",
  p("Under isothermal condition, a gas at 300 K expands from 0.1 L to 0.25 L against a constant external pressure of 2 bar. The work done by the gas is : [Given that 1 L bar = 100 J]"),
  opts("30 J", "-30 J", "5 kJ", "25 J"),
  ["A"],
  p("A gas expands against a constant external pressure is irreversible process.",
    r"The work done in irreversible process = \(-P_{ext}\Delta V\)",
    r"\(= -P_{ext}(V_2 - V_1)\)",
    r"\(= -2(0.25 - 0.1)\)",
    r"\(= -2 \times 0.15\) bar L",
    r"\(= -0.30 \times 100\) J",
    "= -30 J",
    "and work done by the gas is +30 J"),
  note="Answer: the paper's solution prints (2) -30 J but its own last line says the work done by the gas is +30 J; Resonance's answer key gives (1) 30 J; (1) is correct because the question asks for the work done by the gas (not by the surroundings, the -P dV convention), which is +30 J.")

q(67, "Hydrocarbons",
  p(r"The number of sigma (\(\sigma\)) and pi(\(\pi\)) bonds in pent-2-en-4-yne is :"),
  opts(r"13 \(\sigma\) bonds and no \(\pi\) bond", r"10 \(\sigma\) bonds and 3 \(\pi\) bond",
       r"8 \(\sigma\) bonds and 5 \(\pi\) bond", r"11 \(\sigma\) bonds and 2 \(\pi\) bond"),
  ["B"],
  p("NCERT Page No. 327",
    "Pent-2-ene-4-yne",
    r"\(\mathrm{CH_3}\text{-}\mathrm{CH}=\mathrm{CH}\text{-}\mathrm{C}\equiv\mathrm{CH}\)",
    r"\(\sigma_{C-C} = 4\)",
    r"\(\sigma_{C-H} = 6\)",
    r"\(\pi_{C-C} = 1\)",
    r"\(\pi_{C\equiv C} = 2\)"))

q(68, "Chemical Bonding and Molecular Structure",
  p("Match the Xenon compounds Column-I with its structure in Column-II and assign the correct code :",
    "<table><thead><tr><th>Column - I</th><th>Column - II</th></tr></thead><tbody>"
    r"<tr><td>(a) \(\mathrm{XeF_4}\)</td><td>(i) pyramidal</td></tr>"
    r"<tr><td>(b) \(\mathrm{XeF_6}\)</td><td>(ii) square planar</td></tr>"
    r"<tr><td>(c) \(\mathrm{XeOF_4}\)</td><td>(iii) distorted octahedral</td></tr>"
    r"<tr><td>(d) \(\mathrm{XeO_3}\)</td><td>(iv) square pyramidal</td></tr></tbody></table>"),
  opts("(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)",
       "(a)-(ii), (b)-(iii), (c)-(iv), (d)-(i)", "(a)-(ii), (b)-(iii), (c)-(i), (d)-(iv)"),
  ["C"],
  p(img(68, 30, (170, 130, 930, 790), "structures of XeF4 (square planar, bp 4, lp 2), XeF6 (distorted octahedral, bp 6, lp 1), XeOF4 (square pyramidal, bp 5, lp 1) and XeO3 (pyramidal, bp 3, lp 1)")))

at(30)

q(69, "Thermodynamics",
  p("In which can change in entropy is negative"),
  opts(r"\(2\mathrm{H(g)} \rightarrow \mathrm{H_2(g)}\)", "Evaporation of water", "Expansion of a gas at constant temperature", "Sublimation of solid to gas"),
  ["A"],
  p(r"Entropy = measurement of disorderness if \(\Delta n_g &lt; 0\) then \(\Delta S &lt; 0\)"))

q(70, "Hydrocarbons",
  p("The most suitable reagent for the following conversion, is",
    img(70, 30, (170, 1190, 540, 1285), "conversion of but-2-yne H3C-C≡C-CH3 into cis-2-butene")),
  opts(r"\(\mathrm{Hg^{2+}/H^+, H_2O}\)", r"Na/liquid \(\mathrm{NH_3}\)", r"\(\mathrm{H_2}\), Pd/C, quinoline", "Zn/HCl"),
  ["C"],
  p(r"(1) \(\mathrm{Hg^{2+}/H^+, H_2O} \rightarrow\) Addition of \(\mathrm{H_2O}\) at alkene",
    r"(2) Na/liquid \(\mathrm{NH_3} \rightarrow\) Birch reduction (Alkyne \(\rightarrow\) trans alkene)",
    r"(3) \(\mathrm{H_2}\), Pd/C, quinolone \(\rightarrow\) reduce alkyne \(\rightarrow\) Cis alkene",
    r"(4) Zn/HCl \(\rightarrow\) Reduce alkyne \(\rightarrow\) alkyl halide"))

at(31)

q(71, "Aldehydes, Ketones and Carboxylic Acids",
  p("The major product of the following reaction is",
    img(71, 31, (170, 330, 1000, 600), "phthalic acid (benzene-1,2-dicarboxylic acid) heated strongly with NH3, with four product options: (1) benzene-1,2-diamine, (2) 2-carbamoylbenzoic acid, (3) phthalimide, (4) 2-aminobenzoic acid")),
  opts("(1) benzene-1,2-diamine", "(2) 2-carbamoylbenzoic acid (COOH and CONH<sub>2</sub> ortho)", "(3) phthalimide", "(4) 2-aminobenzoic acid"),
  ["C"],
  p(img(71, 31, (170, 640, 900, 830), "phthalic acid with NH3 on strong heating gives the amide-acid, which cyclises to phthalimide")))

q(72, "The p-Block Elements",
  p("Match the following :",
    "<table><thead><tr><th>List-I</th><th>List-II</th></tr></thead><tbody>"
    "<tr><td>(a) Pure nitrogen</td><td>(i) Chlorine</td></tr>"
    "<tr><td>(b) Haber process</td><td>(ii) Sulphuric acid</td></tr>"
    "<tr><td>(c) Contact process</td><td>(iii) Ammonia</td></tr>"
    "<tr><td>(d) deacon's process</td><td>(iv) Sodium azide or Barium azide</td></tr></tbody></table>",
    "Which of the following is the correct option ?"),
  opts("(a)-(iv), (b)-(iii), (c)-(ii), (d)-(i)", "(a)-(i), (b)-(ii), (c)-(iii), (d)-(iv)",
       "(a)-(ii), (b)-(iv), (c)-(i), (d)-(iii)", "(a)-(iii), (b)-(iv), (c)-(ii), (d)-(i)"),
  ["A"],
  p(r"\(2\mathrm{NaN_3} \xrightarrow{\Delta} 2\mathrm{Na} + 3\mathrm{N_2}\)",
    r"\(\mathrm{Ba(N_3)_2} \xrightarrow{\Delta} \mathrm{Ba} + 3\mathrm{N_2(g)}\)",
    "Pure N<sub>2</sub> obtained (NCERT XII Page 174)",
    r"\(\mathrm{N_2(g)} + 3\mathrm{H_2(g)} \rightleftharpoons 2\mathrm{NH_3(g)}\)",
    "[Haber process] [NCERT XII] Page 176",
    "Contact Process :",
    r"\(2\mathrm{SO_2(g)} + \mathrm{O_2(g)} \xrightarrow{V_2O_5} 2\mathrm{SO_3(g)}\)",
    r"\(\mathrm{SO_3} + \mathrm{H_2SO_4} \longrightarrow \mathrm{H_2S_2O_7}\) (Oleum)",
    r"\(\mathrm{H_2S_2O_7} + \mathrm{H_2O} \longrightarrow 2\mathrm{H_2SO_4}\) (96 - 98% pure)",
    "[NCERT XII page 195]",
    "Deacon process",
    r"\(4\mathrm{HCl} + \mathrm{O_2} \xrightarrow{CuCl_2} 2\mathrm{Cl_2} + 2\mathrm{H_2O}\)",
    "[NCERT Class XII page 202]"),
  note="Source prints the Ba(N3)2 product as 2NH3(g), an evident slip for the nitrogen it gives (pure N2 from the azide); written as Ba + 3N2.")

at(32)

q(73, "Structure of Atom",
  p("Which of the following series of transitions in the spectrum of hydrogen atom falls in visible region ?"),
  opts("Brackett series", "Lyman series", "Balmer series", "Paschen series"),
  ["C"],
  p("Ist four line of Balmer series of spectrum of hydrogen atom falls in visible region."))

q(74, "Biomolecules",
  p("Among the following, the narrow spectrum antibiotic is :"),
  opts("Chloramphenicol", "Penicillin G", "Ampicillin", "Amoxycillin"),
  ["B"],
  p("Fact Based from NCERT Page No 455 Chapter Chemistry in every day life",
    "(Penicillin G has a narrow spectrum while Chloramphenicol, Ampicillin, Amoxycillin are broad spectrum)"),
  note="Syllabus: Chemistry in Everyday Life (not in the NEET 2026 syllabus)")

q(75, "Chemical Kinetics",
  p(r"Which mixture of the solutions will lead to the formation of negatively charged colloidal [AgI]I<sup>-</sup> sol. ?"),
  opts(r"50 ml of 0.1 M \(\mathrm{AgNO_3}\) + 50 mL of 0.1 M KI", r"50 mL of 1 M \(\mathrm{AgNO_3}\) + 50 mL of 1.5 M KI",
       r"50 mL of 1 M \(\mathrm{AgNO_3}\) + 50 mL of 2 M KI", r"50 mL of 2 M \(\mathrm{AgNO_3}\) + 50 mL of 1.5 M KI"),
  ["B"],
  p("In compare to 1.5 M KI, 2M KI is conc. solution and In 2M KI solution, extra K<sup>+</sup> ion can lead coagulation so better option is 1.5 M KI"),
  note="Syllabus: Surface Chemistry (colloids) (not in the NEET 2026 syllabus)")

at(33)

q(76, "Haloalkanes and Haloarenes",
  p("Among the following the reaction that produce through an electrophilic substitution is :",
    img(76, 33, (170, 130, 830, 475), "four reactions: (1) benzyl alcohol with HCl and heat giving benzyl chloride, (2) an aryl diazonium chloride with Cu2Cl2 giving the aryl chloride and N2, (3) an arene with Cl2 and AlCl3 giving the aryl chloride and HCl, (4) benzene with Cl2 under UV light giving hexachlorocyclohexane")),
  opts("(1) as drawn", "(2) as drawn", "(3) as drawn", "(4) as drawn"),
  ["C"],
  p(img(76, 33, (170, 500, 880, 872), "the same four reactions labelled (1) NSR, (2) NSR, (3) ESR, (4) FAR")))

q(77, "Alcohols, Phenols and Ethers",
  p("The structure of intermediate A in the following reaction is :",
    img(77, 33, (170, 915, 760, 1110), "cumene (isopropylbenzene) reacting with O2 to give A, which on H+/H2O gives phenol and propanone"),
    img(77, 33, (170, 1105, 900, 1488), "four structures: (1) C6H5-CH(CH3)-CH2-O-O-H, (2) phenyl isopropyl ether, (3) cumene hydroperoxide C6H5-C(CH3)2-O-O-H, (4) phenyl-O-O-CH(CH3)2")),
  opts("(1) as drawn", "(2) as drawn", "(3) as drawn", "(4) as drawn"),
  ["C"],
  p(img(77, 34, (170, 90, 740, 330), "cumene reacts with O2 to give cumene peroxide A, which on heating gives phenol and propanone"),
    "Cumene React with oxygen produce cumene peroxide product (A)"))

at(34)

q(78, "Coordination Compounds",
  p(r"What is the correct electronic configuration of the central atom in \(\mathrm{K_4[Fe(CN)_6]}\) based on crystal field theory"),
  opts(r"\(e^4 t_2^2\)", r"\(t_{2g}^4 e_g^2\)", r"\(t_{2g}^6 e_g^0\)", r"\(e^3 t_2^3\)"),
  ["C"],
  p(r"\(\mathrm{K_4[Fe(CN)_6]}\)",
    "4(+1) + x + 6 (-1) = 0",
    "x = +2",
    img(78, 34, (170, 690, 480, 780), "d-orbital boxes of Fe2+ before pairing: t2g holds 2, 1, 1 electrons and eg holds 1, 1, with the empty 4s orbital"),
    r"\(\mathrm{Fe^{2+}} = [\mathrm{Ar}]3d^6 4s^0\)",
    r"\(\mathrm{CN^-}\) is a strong ligand due to this pairing of e occur",
    img(78, 34, (170, 870, 560, 985), "d-orbital boxes after pairing: the three t2g orbitals each hold a pair and the two eg orbitals are empty, t2g6 eg0")))

q(79, "The p-Block Elements",
  p("Among the following, the one that is not a green house gas is"),
  opts("sulphur dioxide", "Nitrous oxide", "methane", "ozone"),
  ["A"],
  p(r"Green house gas is not \(\mathrm{SO_2}\)",
    "NCERT P.No. 401 (Chapter [Environmental chemistry])",
    r"......... Beside carbondioxide, other green house gases are \(\mathrm{CH_4}\), water vapour, \(\mathrm{N_2O}\), CFCs and ozone."))

at(35)

q(80, "The p-Block Elements",
  p(r"Identify the incorrect statement related to \(\mathrm{PCl_5}\) from the following"),
  opts(r"\(\mathrm{PCl_5}\) molecule is non-reactive", r"Three equatorial P-Cl bonds make an angle of \(120^\circ\) with each other",
       r"Two axial P-Cl bonds make an angle of \(180^\circ\) with each other", "Axial P-Cl bonds are longer than equatorial P-Cl bonds"),
  ["A"],
  p("It is reactive gas as easily provide Cl<sub>2</sub> gas",
    img(80, 35, (200, 560, 740, 802), "trigonal bipyramidal PCl5 with two axial and three equatorial P-Cl bonds, and the note that axial P-Cl bond length is greater than equatorial"),
    "NCERT XII, Page 183, p-block"))

q(81, "The d- and f-Block Elements",
  p("Which one is malachite from the following"),
  opts(r"\(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)", r"\(\mathrm{CuFeS_2}\)", r"\(\mathrm{Cu(OH)_2}\)", r"\(\mathrm{Fe_3O_4}\)"),
  ["A"],
  p(r"Malachite ore = \(\mathrm{CuCO_3 \cdot Cu(OH)_2}\)",
    "NCERT XII, Page 152, Metallurgy."))

q(82, "The p-Block Elements",
  p("Which of the following species is not stable ?"),
  opts(r"\(\mathrm{[SiCl_6]^{2-}}\)", r"\(\mathrm{[SiF_6]^{2-}}\)", r"\(\mathrm{[GeCl_6]^{2-}}\)", r"\(\mathrm{[Sn(OH)_6]^{2-}}\)"),
  ["A"],
  p(r"\(\mathrm{[SiCl_6]^{-2}}\) is not stable due to steric hinderence develop by large size Cl atom on small size Si atom"))

at(36)

q(83, "Chemical Bonding and Molecular Structure",
  p("A compound is formed by cation C and anion A. The anions form hexagonal close packed (hcp) lattice and the cations occupy 75% of octahedral voids. The formula of the compound is :"),
  opts(r"\(\mathrm{C_4A_3}\)", r"\(\mathrm{C_2A_3}\)", r"\(\mathrm{C_3A_2}\)", r"\(\mathrm{C_3A_4}\)"),
  ["D"],
  p("Number of atom per unit cell in hcp = 6",
    "Number of octahedral void in hcp = 6",
    "Number of anions per unit cell = 6",
    r"cation occupy 75% of octahedral void = \(6 \times \frac{75}{100} = \frac{9}{2}\)",
    "C : A = 9/2 : 6 = 9 : 12 = 3 : 4",
    r"Formula of compound = \(\mathrm{C_3A_4}\)"),
  note="Syllabus: Solid State (not in the NEET 2026 syllabus)")

q(84, "The p-Block Elements",
  p("The correct structure of tribromooctaoxide.",
    img(84, 36, (170, 760, 840, 945), "four structures of Br3O8: (1) O=Br(=O)-Br(O-)(O-)-Br(=O)(=O)-O- type with charged oxygens, (2) three bromine atoms in a chain each carrying double-bonded oxygens (O=Br(=O)-Br(=O)(=O)... with terminal Br atoms each having =O, and the middle Br with two =O), (3) a mix of double-bonded and O- oxygens, (4) O- terminal groups with a central Br with =O")),
  opts("(1) as drawn", "(2) as drawn", "(3) as drawn", "(4) as drawn"),
  ["B"],
  p(r"Likewise in \(\mathrm{Br_3O_8}\), each of the two terminal bromine atoms are present in +6 oxidation state and the middle bromine is present in +4 oxidation state. Once again the average, that is different from reality, is +16/3.",
    img(84, 36, (385, 1090, 740, 1240), "structure of Br3O8 (tribromooctaoxide): O=Br(=O)-Br(=O)(=O)... terminal Br atoms in +6 state, middle Br in +4 state")))

q(85, "Classification of Elements and Periodicity in Properties",
  p("The method used to remove temporary hardness of water is :"),
  opts("Synthetic resins method", "Calgon's method", "Clark's method", "Ion-exchange method"),
  ["C"],
  p("Clark's method",
    r"\(\mathrm{Ca(HCO_3)_2} + \mathrm{Ca(OH)_2} \longrightarrow 2\mathrm{CaCO_3}\downarrow + 2\mathrm{H_2O}\)",
    r"\(\mathrm{Mg(HCO_3)_2} + 2\mathrm{Ca(OH)_2} \longrightarrow 2\mathrm{CaCO_3}\downarrow + \mathrm{Mg(OH)_2} + 2\mathrm{H_2O}\)",
    "Clark's method is used to remove temporary Hardness of water.",
    "NCERT XI, Page 284, Hydrogen."))

at(37)

q(86, "Biomolecules",
  p("The non-essential amino acid among the following is :"),
  opts("Lysine", "Valine", "Leucine", "Alanine"),
  ["D"],
  None)

q(87, "Some Basic Concepts of Chemistry",
  p("The number of moles of hydrogen molecules required to produce 20 moles of ammonia through Haber's process is :"),
  opts("40", "10", "20", "30"),
  ["D"],
  p("Formation of ammonia",
    r"\(\mathrm{N_2} + 3\mathrm{H_2} \longrightarrow 2\mathrm{NH_3}\)",
    r"2 mole of \(\mathrm{NH_3}\) is formed by 3 mole of \(\mathrm{H_2}\)",
    r"20 mole of \(\mathrm{NH_3}\) is formed by 30 mole of \(\mathrm{H_2}\)"))

q(88, "Redox Reactions",
  p("Which of the following reactions are disproportionation reaction ?",
    r"(a) \(2\mathrm{Cu^+} \rightarrow \mathrm{Cu^{2+}} + \mathrm{Cu^0}\)",
    r"(b) \(3\mathrm{MnO_4^{2-}} + 4\mathrm{H^+} \rightarrow 2\mathrm{MnO_4^-} + \mathrm{MnO_2} + 2\mathrm{H_2O}\)",
    r"(c) \(2\mathrm{KMnO_4} \xrightarrow{\Delta} \mathrm{K_2MnO_4} + \mathrm{MnO_2} + \mathrm{O_2}\)",
    r"(d) \(2\mathrm{MnO_4^-} + 3\mathrm{Mn^{2+}} + 2\mathrm{H_2O} \rightarrow 5\mathrm{MnO_2} + 4\mathrm{H^+}\)",
    "Select the correct option from the following :"),
  opts("(a) and (d) only", "(a) and (b) only", "(a), (b) and (c)", "(a), (c) and (d)"),
  ["B"],
  p("Disproportionation reaction : The reaction in which same element/ compound get oxidized and reduced simultaneously.",
    r"(a) \(2\mathrm{Cu^+} \rightarrow \mathrm{Cu^{2+}} + \mathrm{Cu^0}\)",
    r"(b) \(3\mathrm{MnO_4^{2-}} + 4\mathrm{H^+} \rightarrow 2\mathrm{MnO_4^-} + \mathrm{MnO_2} + 2\mathrm{H_2O}\)",
    "(d) option belongs to comproportionation reaction"))

at(38)

q(89, "Chemical Kinetics",
  p(r"For the chemical reaction",
    r"\(\mathrm{N_2(g)} + 3\mathrm{H_2(g)} \rightleftharpoons 2\mathrm{NH_3(g)}\)",
    "the correct option is :"),
  opts(r"\(3\frac{d[\mathrm{H_2}]}{dt} = 2\frac{d[\mathrm{NH_3}]}{dt}\)", r"\(-\frac{1}{3}\frac{d[\mathrm{H_2}]}{dt} = -\frac{1}{2}\frac{d[\mathrm{NH_3}]}{dt}\)",
       r"\(-\frac{d[\mathrm{N_2}]}{dt} = 2\frac{d[\mathrm{NH_3}]}{dt}\)", r"\(-\frac{d[\mathrm{N_2}]}{dt} = \frac{1}{2}\frac{d[\mathrm{NH_3}]}{dt}\)"),
  ["D"],
  p("For the chemical reaction",
    r"Rate of reaction = \(-\frac{d[\mathrm{N_2}]}{dt} = -\frac{1}{3}\frac{d[\mathrm{H_2}]}{dt} = \frac{1}{2}\frac{d[\mathrm{NH_3}]}{dt}\)"))

q(90, "Equilibrium",
  p(r"Conjugate base for Bronsted acids \(\mathrm{H_2O}\) and HF are :"),
  opts(r"\(\mathrm{H_3O^+}\) and \(\mathrm{H_2F^+}\), respectively", r"\(\mathrm{OH^-}\) and \(\mathrm{H_2F^+}\), respectively",
       r"\(\mathrm{H_3O^+}\) and \(\mathrm{F^-}\), respectively", r"\(\mathrm{OH^-}\) and \(\mathrm{F^-}\), respectively"),
  ["D"],
  p("Bronsted acid, Conjugate base :",
    r"\(\mathrm{H_2O}\) : \(\mathrm{OH^-}\)",
    r"HF : \(\mathrm{F^-}\)"))

paper.save()
