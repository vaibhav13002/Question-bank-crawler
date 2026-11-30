"""24 Jun 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-24-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p(r"If a rocket runs on a fuel (\(\mathrm{C_{15}H_{30}}\)) and liquid oxygen, the weight of oxygen required and \(\mathrm{CO_2}\) released for every litre of fuel respectively are :",
    r"(Given : density of the fuel is \(0.756\ \text{g/mL}\))"),
  opts(r"\(1188\ \text{g}\) and \(1296\ \text{g}\)", r"\(2376\ \text{g}\) and \(2592\ \text{g}\)",
       r"\(2592\ \text{g}\) and \(2376\ \text{g}\)", r"\(3429\ \text{g}\) and \(3142\ \text{g}\)"),
  ["C"],
  p(r"density \(= \dfrac{\text{mass}}{\text{volume}}\)",
    r"mass of \(\mathrm{C_{15}H_{30}} = d \times V = 0.756 \times 1000 = 756\) gram",
    r"\(\mathrm{C_{15}H_{30}(\ell) + \dfrac{45}{2}O_2(g) \longrightarrow 15CO_2(g) + 15H_2O}\)",
    r"Moles: \(\dfrac{756}{210}\); \(\dfrac{45}{2}\left[\dfrac{756}{210}\right]\) mole; \(15\left[\dfrac{756}{210}\right]\)",
    r"\(W_{\mathrm{O_2}} = \dfrac{45}{2}\left[\dfrac{756}{210}\right] 32 = 2592\) gram",
    r"\(W_{\mathrm{CO_2}} = 2376\) gram"))

at(3)

q(2, "Structure of Atom",
  p("Consider the following pairs of electrons",
    r"(A) (a) \(n=3, l=1, m_l=1, m_s=+\frac{1}{2}\)",
    r"(b) \(n=3, l=2, m_l=1, m_s=+\frac{1}{2}\)",
    r"(B) (a) \(n=3, l=2, m_l=-2, m_s=-\frac{1}{2}\)",
    r"(b) \(n=3, l=2, m_l=-1, m_s=-\frac{1}{2}\)",
    r"(C) (a) \(n=4, l=2, m_l=2, m_s=+\frac{1}{2}\)",
    r"(b) \(n=3, l=2, m_l=2, m_s=+\frac{1}{2}\)",
    "The pairs of electrons present in degenerate orbitals is/are :"),
  opts("Only (A)", "Only (B)", "Only (C)", "(B) and (C)"),
  ["B"],
  p(r"The orbitals with similar values of \(n\) and \(\ell\) but with different value of \(m\) are degenerate.",
    r"(Orbitals with same values of \(n + \ell\) are degenerate orbitals)"))

at(4)

q(3, "Chemical Bonding and Molecular Structure",
  p("Match List - I with List - II :",
    "<strong>List - I</strong>", r"(A) \(\mathrm{[PtCl_4]^{2-}}\)", r"(B) \(\mathrm{BrF_5}\)", r"(C) \(\mathrm{PCl_5}\)", r"(D) \(\mathrm{[Co(NH_3)_6]^{3+}}\)",
    "<strong>List - II</strong>", r"(I) \(\mathrm{sp^3d}\)", r"(II) \(\mathrm{d^2sp^3}\)", r"(III) \(\mathrm{dsp^2}\)", r"(IV) \(\mathrm{sp^3d^2}\)",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(A)-(II), (B)-(IV), (C)-(I), (D)-(III)", "(A)-(III), (B)-(IV), (C)-(I), (D)-(II)",
       "(A)-(III), (B)-(I), (C)-(IV), (D)-(II)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)"),
  ["B"],
  p(r"(A) \(\mathrm{[PtCl_4]^{2-}}\): (III) \(\mathrm{dsp^2}\); (B) \(\mathrm{BrF_5}\): (IV) \(\mathrm{sp^3d^2}\); (C) \(\mathrm{PCl_5}\): (I) \(\mathrm{sp^3d}\); (D) \(\mathrm{[Co(NH_3)_6]^{3+}}\): (II) \(\mathrm{d^2sp^3}\)."))

at(5)

q(4, "Equilibrium",
  p(r"For a reaction at equilibrium",
    r"\[\mathrm{A(g) \rightleftharpoons B(g) + \tfrac{1}{2}C(g)}\]",
    r"the relation between dissociation constant (\(K\)), degree of dissociation (\(\alpha\)) and equilibrium pressure (\(p\)) is given by :"),
  opts(r"\(K = \dfrac{\alpha^{\frac{1}{2}} p^{\frac{3}{2}}}{\left(1+\frac{3}{2}\alpha\right)^{\frac{1}{2}}(1-\alpha)}\)",
       r"\(K = \dfrac{\alpha^{\frac{3}{2}} p^{\frac{1}{2}}}{(2+\alpha)^{\frac{1}{2}}(1-\alpha)}\)",
       r"\(K = \dfrac{(\alpha p)^{\frac{3}{2}}}{\left(1+\frac{3}{2}\alpha\right)^{\frac{1}{2}}(1-\alpha)}\)",
       r"\(K = \dfrac{(\alpha p)^{\frac{3}{2}}}{(1+\alpha)(1-\alpha)^{\frac{1}{2}}}\)"),
  ["B"],
  p(r"\(\mathrm{A \rightleftharpoons B + \tfrac{1}{2}C}\): initially \(1, 0, 0\); at equilibrium \((1-\alpha),\ \alpha,\ \dfrac{\alpha}{2}\).",
    r"\(n_{\text{Total}} = \left(1+\dfrac{\alpha}{2}\right)\)",
    r"\[K_p = \frac{\left[\dfrac{\alpha}{1+\frac{\alpha}{2}}P\right]\left[\dfrac{\frac{\alpha}{2}}{1+\frac{\alpha}{2}}P\right]^{\frac{1}{2}}}{\left[\dfrac{1-\alpha}{1+\frac{\alpha}{2}}P\right]} = \frac{\left[\dfrac{2\alpha}{2+\alpha}P\right]\left[\dfrac{\alpha}{2+\alpha}P\right]^{\frac{1}{2}}}{\left[\dfrac{2(1-\alpha)}{2+\alpha}P\right]} = \frac{\sqrt{2}\,(\alpha)^{\frac{3}{2}}P^{\frac{1}{2}}}{(1-\alpha)(2+\alpha)^{\frac{1}{2}}}\]"))

at(6)

q(5, "Surface Chemistry",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Emulsions of oil in water are unstable and sometimes they separate into two layers on standing.",
    "<strong>Statement II :</strong> For stabilisation of an emulsion, excess of electrolyte is added.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct.",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect.",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect.",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct."),
  ["C"],
  p("Emulsions of oil in water are unstable and sometimes they separate into two layers on standing. For stabilisation of an emulsion, a third component called emulsifying agent is usually added."))

q(6, "The s-Block Elements",
  p("Given below are the oxides :",
    r"\(\mathrm{Na_2O,\ As_2O_3,\ N_2O,\ NO\ and\ Cl_2O_7}\)",
    "Number of amphoteric oxides is :"),
  opts("0", "1", "2", "3"),
  ["B"],
  p(r"Acidic \(\Rightarrow \mathrm{Cl_2O_7}\)", r"Basic \(\Rightarrow \mathrm{Na_2O}\)", r"Amphoteric \(\Rightarrow \mathrm{As_2O_3}\)", r"Neutral \(\Rightarrow\) NO, \(\mathrm{N_2O}\)"))

at(7)

q(7, "General Principles and Processes of Isolation of Elements",
  p("Match List - I with List - II :",
    "<strong>List - I</strong>", "(A) Sphalerite", "(B) Calamine", "(C) Galena", "(D) Siderite",
    "<strong>List - II</strong>", r"(I) \(\mathrm{FeCO_3}\)", "(II) PbS", r"(III) \(\mathrm{ZnCO_3}\)", "(IV) ZnS",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(A)-(IV), (B)-(III), (C)-(II), (D)-(I)", "(A)-(IV), (B)-(I), (C)-(II), (D)-(III)",
       "(A)-(II), (B)-(III), (C)-(I), (D)-(IV)", "(A)-(III), (B)-(IV), (C)-(II), (D)-(I)"),
  ["A"],
  p(r"Calamine: \(\mathrm{ZnCO_3}\); Sphalerite: ZnS; Galena: PbS; Siderite: \(\mathrm{FeCO_3}\)."))

q(8, "Hydrogen",
  p("The highest industrial consumption of molecular hydrogen is to produce compounds of element :"),
  opts("Carbon", "Nitrogen", "Oxygen", "Chlorine"),
  ["B"],
  p("The largest single use of dihydrogen is in the synthesis of ammonia (compound of nitrogen) which is used in the manufacture of nitric acid and nitrogenous fertilizers."))

at(8)

q(9, "The s-Block Elements",
  p("Which of the following statements are <strong>correct</strong> ?",
    r"(A) Both LiCl and \(\mathrm{MgCl_2}\) are soluble in ethanol.",
    r"(B) The oxides \(\mathrm{Li_2O}\) and MgO combine with excess of oxygen to give superoxide.",
    "(C) LiF is less soluble in water than other alkali metal fluorides.",
    r"(D) \(\mathrm{Li_2O}\) is more soluble in water than other alkali metal oxides.",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(A) and (C) only", "(A), (C) and (D) only", "(B) and (C) only", "(A) and (D) only"),
  ["A"],
  p(r"(i) Both LiCl and \(\mathrm{MgCl_2}\) have covalent character so soluble in ethanol.",
    "(ii) LiF have low solubility due to high lattice energy."))

q(10, "Hydrogen",
  p(r"Identify the correct statement for \(\mathrm{B_2H_6}\) from those given below.",
    r"(A) In \(\mathrm{B_2H_6}\), all B-H bonds are equivalent.",
    r"(B) In \(\mathrm{B_2H_6}\), there are four 3-centre-2-electron bonds.",
    r"(C) \(\mathrm{B_2H_6}\) is a Lewis acid.",
    r"(D) \(\mathrm{B_2H_6}\) can be synthesized from both \(\mathrm{BF_3}\) and \(\mathrm{NaBH_4}\).",
    r"(E) \(\mathrm{B_2H_6}\) is a planar molecule.",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(A) and (E) only", "(B), (C) and (E) only", "(C) and (D) only", "(C) and (E) only"),
  ["C"],
  p(img(10, 9, (165, 115, 470, 322), "structure of diborane: two B atoms joined by two three-centre-two-electron bridging B-H-B bonds above and below, each B also carrying two terminal H atoms", level=215),
    r"\(\mathrm{B_2H_6}\) have 4 2c-2e bonds and 2 3c-2e bonds. Bridging bonds have larger bond length than terminal bonds. Angle between terminal bonds is more than angle between bridging bonds. If all 4 terminal bonds are in one plane then bridging bonds are in perpendicular plane.",
    r"\(\mathrm{3NaBH_4 + 4BF_3 \xrightarrow[450\ K]{ether} 3NaBF_4 + 2B_2H_6}\)"))

at(9)

q(11, "The p-Block Elements",
  p("The most stable trihalide of nitrogen is :"),
  opts(r"\(\mathrm{NF_3}\)", r"\(\mathrm{NCl_3}\)", r"\(\mathrm{NBr_3}\)", r"\(\mathrm{NI_3}\)"),
  ["A"],
  p(r"\(\mathrm{NF_3}\) is stable while \(\mathrm{NCl_3}\), \(\mathrm{NBr_3}\), \(\mathrm{NI_3}\) are explosive."))

q(12, "The s-Block Elements",
  p("Which one of the following elemental forms is <strong>not</strong> present in the enamel of the teeth ?"),
  opts(r"\(\mathrm{Ca^{2+}}\)", r"\(\mathrm{P^{3+}}\)", r"\(\mathrm{F^{-}}\)", r"\(\mathrm{P^{5+}}\)"),
  ["B"],
  p("Calcium and phosphate are the major component of hydroxyapatite crystal that form the inorganic portion of the teeth."))

at(10)

q(13, "Haloalkanes and Haloarenes",
  p(r"In the given reaction sequence, the major product 'C' is :",
    r"\[\mathrm{C_8H_{10} \xrightarrow[H_2SO_4]{HNO_3} A \xrightarrow[\Delta]{Br_2} B \xrightarrow[KOH]{alcoholic} C}\]"),
  opts(img(13, 10, (207, 255, 470, 380), "benzene ring bearing a carbon that carries NO2 and is double bonded to CH2, C(NO2)=CH2", level=215),
       img(13, 10, (201, 385, 590, 490), "para-nitrostyrene: benzene ring with NO2 on one side and CH=CH2 on the opposite side", level=215),
       img(13, 10, (201, 495, 590, 620), "benzene ring with NO2 on one side and C(NO2)=CH2 on the opposite side", level=215),
       img(13, 10, (207, 620, 590, 760), "ortho-nitrostyrene: benzene ring with NO2 and CH=CH2 on adjacent positions", level=215)),
  ["B"],
  p(img(13, 10, (165, 808, 640, 965), "ethylbenzene with HNO3 gives 4-nitroethylbenzene; Br2 then brominates the benzylic carbon giving 1-(1-bromoethyl)-4-nitrobenzene", level=215)))

q(14, "Aldehydes, Ketones and Carboxylic Acids",
  p("Two statements are given below :",
    "<strong>Statement I :</strong> The melting point of monocarboxylic acid with even number of carbon atoms is higher than that of with odd number of carbon atoms acid immediately below and above it in the series.",
    "<strong>Statement II :</strong> The solubility of monocarboxylic acids in water decreases with increase in molar mass.",
    "Choose the <strong>most appropriate</strong> option :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct.",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect.",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect.",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct."),
  ["D"],
  p(r"The melting point of carboxylic acid has no trend as we can observe from the following data of melting point.",
    r"Methanoic acid \(= 8^\circ\)C, Ethanoic acid \(= 17^\circ\)C, Propanoic acid \(= 2^\circ\)C, Butanoic acid \(= -6^\circ\)C, Pentanoic acid \(= -35^\circ\)C, Hexanoic acid \(= -20^\circ\)C, Heptanoic acid \(= -8^\circ\)C, Octanoic acid \(= 17^\circ\)C. Water solubility of carboxylic acid decreases as we increase the molar mass and hence hydrophobic part of the chain."))

at(11)

q(15, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Which of the following is an example of conjugated diketone ?"),
  opts(img(15, 11, (207, 520, 650, 640), "hexane-2,5-dione, CH3-CO-CH2-CH2-CH2-CO-CH3 (two C=O groups separated by three CH2 groups)", level=215),
       img(15, 11, (207, 645, 570, 795), "CH3-CO-CH2- attached to a cyclohexanone ring at the 4-position", level=215),
       img(15, 11, (207, 795, 460, 900), "para-benzoquinone: a six-membered ring with two C=O groups opposite each other and two C=C bonds", level=215),
       img(15, 11, (207, 905, 650, 1095), "phenyl ketone: benzene ring attached to C=O, then CH2-CH2-CO-CH3", level=215)),
  ["C"],
  None)

at(12)

q(16, "Amines",
  p(img(16, 12, (180, 120, 730, 372), "4-methoxybenzyl bromide, treated successively with (i) NaCN, (ii) OH-, (iii) cyclohexanone, (iv) H2, Ni to give major product A", level=215),
    "The major product of the above reactions is :"),
  opts(img(16, 12, (200, 435, 470, 740), "4-methoxyphenyl ring joined to CH(cyclohexyl)-CH2-NH2", level=215),
       img(16, 12, (200, 750, 470, 1055), "4-methoxyphenyl ring joined to CH(NH2) bearing a 1-hydroxycyclohexyl group", level=215),
       img(16, 12, (620, 440, 895, 745), "4-methoxyphenyl ring joined to CH(cyclohexyl)-C(=O)NH2", level=215),
       img(16, 12, (620, 755, 895, 1055), "4-methoxyphenyl ring joined to CH(1-hydroxycyclohexyl)-CH2-NH2", level=215)),
  ["D"],
  p(img(16, 12, (180, 1095, 1100, 1295), "4-methoxybenzyl bromide with NaCN gives the nitrile; OH- forms the carbanion, which adds to cyclohexanone giving the 1-hydroxycyclohexyl cyanohydrin-type alcohol; H2/Ni reduces CN to CH2NH2", level=215)))

q(17, "Polymers",
  p("Which of the following is an example of polyester ?"),
  opts("Butadiene-styrene copolymer", "Melamine polymer", "Neoprene", r"Poly-\(\beta\)-hydroxybutyrate-co-\(\beta\)-hydroxyvalerate"),
  ["D"],
  p(r"Poly \(\beta\)-hydroxybutyrate-co-\(\beta\)-hydroxy valerate (PHBV) : <strong>It is obtained by the copolymerisation of 3-hydroxybutanoic acid and 3-hydroxypentanoic acid.</strong>",
    img(17, 13, (175, 460, 1060, 600), "3-hydroxybutanoic acid and 3-hydroxypentanoic acid condense to give PHBV, a polyester with repeating units -O-CH(CH3)-CH2-CO-O-CH(C2H5)-CH2-CO-", level=215),
    "PHBV is used in speciality packaging, orthopaedic devices and in controlled release of drugs. PHBV undergoes bacterial degradation in the environment."))

at(13)

q(18, "Biomolecules",
  p(r"A polysaccharide 'X' on boiling with dil \(\mathrm{H_2SO_4}\) at 393 K under 2-3 atm pressure yields 'Y'. 'Y' on treatment with bromine water gives gluconic acid. 'X' contains \(\beta\)-glycosidic linkages only. Compound 'X' is :"),
  opts("starch", "cellulose", "amylose", "amylopectin"),
  ["B"],
  p(r"Cellulose, \(\mathrm{(C_6H_{10}O_5)_n}\)",
    img(18, 13, (185, 1085, 1050, 1360), "cellulose: chain of beta-D-glucose units joined by beta(1 to 4) glycosidic linkages, 1,4-glycosidic linkage of beta-D-glucose", level=215),
    img(18, 14, (180, 125, 430, 425), "Fischer projection of D-glucose, specific rotation +52.7 degrees", level=215)))

at(14)

q(19, "Chemistry in Everyday Life",
  p("Which of the following is <strong>not</strong> a broad spectrum antibiotic ?"),
  opts("Vancomycin", "Ampicillin", "Ofloxacin", "Penicillin G"),
  ["D"],
  p("The range of bacteria or other microorganisms that are affected by a certain antibiotic is expressed as its spectrum of action. Antibiotics which kill or inhibit a wide range of Gram-positive and Gram-negative bacteria are said to be broad spectrum antibiotics. Those effective mainly against Gram-positive or Gram-negative bacteria are narrow spectrum antibiotics. If effective against a single organism or disease, they are referred to as limited spectrum antibiotics. Penicillin G has a narrow spectrum. Ampicillin and Amoxycillin are synthetic modifications of penicillins."),
  key='Verified on review (printed key: option D)',
  note='Vancomycin is narrow-spectrum in clinical use, but NCERT, which the question follows, names vancomycin and ofloxacin as broad-spectrum antibiotics, and ampicillin is broad-spectrum too. Penicillin G is the narrow-spectrum one, so the answer is (D).')

q(20, "Practical Chemistry",
  p(r"During the qualitative analysis of salt with cation \(y^{2+}\), addition of a reagent (X) to alkaline solution of the salt gives a bright red precipitate. The reagent (X) and the cation (\(y^{2+}\)) present respectively are :"),
  opts(r"Dimethylglyoxime and \(\mathrm{Ni^{2+}}\)", r"Dimethylglyoxime and \(\mathrm{Co^{2+}}\)",
       r"Nessler's reagent and \(\mathrm{Hg^{2+}}\)", r"Nessler's reagent and \(\mathrm{Ni^{2+}}\)"),
  ["A"],
  p(r"\(\mathrm{Ni^{2+} + dmg \xrightarrow{\text{Ammoniacal solution}} [Ni(dmg)_2]\downarrow}\) (red colour)"))

at(15)

q(21, "The Solid State",
  p(r"Atoms of element X form hcp lattice and those of element Y occupy \(\frac{2}{3}\) of its tetrahedral voids. The percentage of element X in the lattice is ________. (Nearest integer)"),
  [],
  {"value": 43, "tolerance": 0},
  p(r"X = 6 [HCP unit cell]",
    r"Y \(= \frac{2}{3} \times [\mathrm{TV}] = \frac{2}{3} \times 12 = 8\)",
    r"Formula \(= \mathrm{X_6Y_8 \Rightarrow X_3Y_4}\)",
    r"\(\%\) of X in unit cell \(= \frac{3}{7} \times 100 = 42.857 \approx 43\)"))

q(22, "Thermodynamics",
  p(r"\(\mathrm{2O_3(g) \rightleftharpoons 3O_2(g)}\)",
    r"At 300 K, ozone is fifty percent dissociated. The standard free energy change at this temperature and 1 atm pressure is (\(-\)) ________ \(\mathrm{J\ mol^{-1}}\). (Nearest integer)",
    r"[Given : \(\ln 1.35 = 0.3\) and \(R = 8.3\ \mathrm{J\ K^{-1}\ mol^{-1}}\)]"),
  [],
  {"value": 747, "tolerance": 0},
  p(r"\(\mathrm{2O_3(g) \rightleftharpoons 3O_2(g)}\): initially 1 mole, 0; at equilibrium \((1-0.5) = 0.5\) mole and \(\frac{3}{2}\times 0.5 = 0.75\) mole.",
    r"\[K_p = \frac{(P_{\mathrm{O_2}})^3}{(P_{\mathrm{O_3}})^2} = \frac{\left(\frac{0.75}{1.25}\right)^3}{\left(\frac{0.5}{1.25}\right)^2} = \frac{\left(\frac{3}{5}\right)^3}{\left(\frac{2}{5}\right)^2} = \frac{(0.6)^3}{(0.4)^2} = \frac{0.216}{0.16} = 1.35\]",
    r"\(\Delta G^\circ = -RT \ln K_p = -8.3 \times 300 \times \ln 1.35 = -8.3 \times 300 \times 0.3 = -747\ \mathrm{J/mole}\)"))

at(16)

q(23, "Solutions",
  p(r"The osmotic pressure of blood is 7.47 bar at 300 K. To inject glucose to a patient intravenously, it has to be isotonic with blood. The concentration of glucose solution in \(\mathrm{g\,L^{-1}}\) is ________.",
    r"(Molar mass of glucose \(= 180\ \mathrm{g\ mol^{-1}}\)",
    r"\(R = 0.083\ \mathrm{L\ bar\ K^{-1}\ mol^{-1}}\)) (Nearest integer)"),
  [],
  {"value": 54, "tolerance": 0},
  p(r"For isotonic solution \(\pi_{\text{Injection}} = \pi_{\text{Blood}}\)",
    r"\(CRT = 7.47\)",
    r"\(C \times 0.083 \times 300 = 7.47\)",
    r"\(C = 0.3\) mole/lit \(= 0.3 \times 180 = 54\) gram/lit"))

q(24, "Electrochemistry",
  p(r"The cell potential for the following cell",
    r"\(\mathrm{Pt\,|H_2(g)|H^+(aq)\,||\,Cu^{2+}(0.01\ M)|Cu(s)}\)",
    r"is 0.576 V at 298 K. The pH of the solution is ________. (Nearest integer)",
    r"(Given : \(E^\circ_{\mathrm{Cu^{2+}/Cu}} = 0.34\) V and \(\dfrac{2.303RT}{F} = 0.06\) V)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"Anode \(\Rightarrow \mathrm{H_2(g) \longrightarrow 2H^+(aq) + 2e^-}\)",
    r"Cathode \(\Rightarrow \mathrm{Cu^{2+}(aq) + 2e^- \longrightarrow Cu(s)}\)",
    r"Overall \(\Rightarrow \mathrm{H_2(g) + Cu^{2+}(aq) \longrightarrow 2H^+(aq) + Cu(s)}\)",
    r"\(E^\circ_{\text{cell}} = E^\circ_{\mathrm{Cu^{2+}|Cu}} - E^\circ_{\mathrm{H^+|H_2}} = 0.34\) V",
    r"\(E_{\text{cell}} = E^\circ_{\text{cell}} - \dfrac{0.06}{2}\log\dfrac{[\mathrm{H^+}]^2}{[\mathrm{Cu^{2+}}]}\)",
    r"\(0.576 = 0.34 + 0.03\,[-\log[\mathrm{H^+}]^2 + \log[\mathrm{Cu^{2+}}]]\)",
    r"\(0.576 = 0.34 + 0.03\,[2\,\mathrm{pH} + \log[\mathrm{Cu^{2+}}]]\)",
    r"\(0.236 = 0.03\,[2\,\mathrm{pH} - 2]\)",
    r"\(7.866 = 2\,\mathrm{pH} - 2\)",
    r"\(\mathrm{pH} = 4.93 \approx 5\)"))

at(17)

q(25, "Chemical Kinetics",
  p(r"The rate constants for decomposition of acetaldehyde have been measured over the temperature range \(700 - 1000\) K. The data has been analysed by plotting \(\ln k\) vs \(\frac{10^3}{T}\) graph. The value of activation energy for the reaction is ________ \(\mathrm{kJ\ mol^{-1}}\). (Nearest integer)",
    r"(Given : \(R = 8.31\ \mathrm{J\ K^{-1}\ mol^{-1}}\))",
    img(25, 17, (190, 345, 470, 610), "graph of ln k (vertical axis) against 10^3/T (horizontal axis): a straight line falling with slope = -18.5", level=215)),
  [],
  {"value": 154, "tolerance": 0},
  p(r"\(k = Ae^{-E_a/RT}\)",
    r"\(\ln k = \ln A - \dfrac{E_a}{RT}\)",
    r"\(\ln k = \ln A + \left[\dfrac{-E_a}{1000R}\right]\dfrac{1000}{T}\)",
    r"Slope \(= \dfrac{-E_a}{1000R} = -18.5\)",
    r"\(E_a = 18.5 \times 1000 \times 8.31 = 153.735 \times 10^3\) J \(= 154\) kJ"))

q(26, "The d- and f-Block Elements",
  p("The difference in oxidation state of chromium in <em>chromate</em> and <em>dichromate</em> salts is ________."),
  [],
  {"value": 0, "tolerance": 0},
  p(img(26, 17, (180, 1150, 560, 1385), "chromate CrO4(2-) with Cr in +6 state, two Cr=O and two Cr-O(-); dichromate Cr2O7(2-) with two Cr in +6 state joined through a bridging O, each Cr having two Cr=O and one terminal Cr-O(-)", level=215),))

at(18)

q(27, "Coordination Compounds",
  p(r"In the cobalt-carbonyl complex : \(\mathrm{[Co_2(CO)_8]}\), number of Co-Co bonds is “X” and terminal CO ligands is “Y”. \(X + Y =\) ________."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(\mathrm{Co_2(CO)_8}\)",
    img(27, 18, (250, 305, 480, 485), "structure of Co2(CO)8: two Co atoms joined by a Co-Co bond, with two bridging CO groups above and below and three terminal CO on each Co", level=215),
    "No. of Co - Co bond \\(= X = 1\\)",
    "No. of terminal ligand \\(= Y = 6\\)",
    r"\(X + Y = 7\)"))

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"A 0.166 g sample of an organic compound was digested with conc. \(\mathrm{H_2SO_4}\) and then distilled with NaOH. The ammonia gas evolved was passed through 50.0 mL of 0.5 N \(\mathrm{H_2SO_4}\). The used acid required 30.0 mL of 0.25 N NaOH for complete neutralization. The mass percentage of nitrogen in the organic compound is ________."),
  [],
  {"value": 63, "tolerance": 0},
  p(r"Organic compound (containing nitrogen, 0.166 g) + conc. \(\mathrm{H_2SO_4}\) \(\xrightarrow{\mathrm{NaOH}}\) \(\mathrm{NH_3}\), passed through \(\mathrm{H_2SO_4}\); remaining acid + NaOH \(\rightarrow\) complete neutralization.",
    r"Milli eq. of \(\mathrm{NH_3}\) = milli eq. of used \(\mathrm{H_2SO_4}\) = milli eq. of NaOH \(= 0.25 \times 30 = 7.5\)",
    r"Millimole of nitrogen \(= 7.5\)",
    r"\(W_{\text{Nitrogen}} = 7.5 \times 14 \times 10^{-3} = 0.105\) gram",
    r"\(\%\) of nitrogen \(= \dfrac{0.105}{0.166} \times 100 = 63.25 \approx 63\)"))

at(19)

q(29, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Number of electrophilic centres in the given compound is ________.",
    img(29, 19, (185, 180, 540, 400), "naphthalene ring with a CH2CN group at the 6-position and, at the 1-position, the chain CH2-CH=CH-C(=O)-CH3", level=215)),
  [],
  {"value": 3, "tolerance": 0},
  p("Electrophilic centres are areas of low electron density. Most often they are atoms which contain a full or partial positive charge. In the given structure the -CN group, the keto group and the double bond in conjugation with keto group are the 3 electrophilic centres."))

q(30, "Hydrocarbons",
  p(r"The major product 'A' of the following given reaction has ________ \(\mathrm{sp^2}\) hybridized carbon atoms.",
    r"2,7-Dimethyl-2,6-octadiene \(\xrightarrow{\mathrm{H^+}}\) A (Major Product)"),
  [],
  {"value": 2, "tolerance": 0},
  p(img(30, 19, (180, 810, 990, 925), "2,7-dimethylocta-2,6-diene is protonated to a tertiary carbocation; the other C=C attacks it to close a five-membered ring, giving a ring cation, shown finally as a cyclopentane carrying a gem-dimethyl group and an isopropyl group", level=215),
    r"The tertiary carbocation finally loses \(\mathrm{H^+}\) to give the alkene 1,1-dimethyl-2-(propan-2-ylidene)cyclopentane (the last structure should carry this C=C), which has 2 \(\mathrm{sp^2}\) carbon atoms."),
  key='Verified on review (printed key: 2)',
  note='Protonation gives a tertiary carbocation, the other C=C closes a five-membered ring, and the new tertiary carbocation loses H+ to give an alkene, so A has 2 sp2 carbons, the printed key. The printed figure ends with a saturated ring instead of this alkene; a line giving the deprotonation step has been added to the working.')

paper.save()
