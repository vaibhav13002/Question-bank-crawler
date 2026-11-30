"""26 Aug 2021 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-26-s1-che")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The source numbers Section B again from 1 to 10, repeating the numbers of Section A. Here they are numbered 21-30 (printed Section B number %d)."

S12 = ("<strong>Statement-I</strong> is false but <strong>Statement-II</strong> is true",
       "Both <strong>Statement-I</strong> and <strong>Statement-II</strong> are false",
       "<strong>Statement-I</strong> is true but <strong>Statement-II</strong> is false",
       "Both <strong>Statement-I</strong> and <strong>Statement-II</strong> are true")

at(2)

q(1, "Aldehydes, Ketones and Carboxylic Acids",
  p(img(1, 2, (170, 268, 520, 350), "acetophenone, a benzene ring bearing a C(=O)CH3 group, treated with Br2/KOH to give A + B", level=215),
    "The major products formed in the following reaction sequence A and B are :"),
  opts(img(1, 2, (170, 354, 720, 417), "option 1: A is PhC(=O)CBr3 and B is benzaldehyde, PhCHO", level=215),
       img(1, 2, (170, 420, 800, 525), "option 2: A is 3-bromophenyl-C(=O)CH2Br and B is 3-bromophenyl-C(=O)CH2OH", level=215),
       img(1, 2, (170, 520, 640, 590), "option 3: A is potassium benzoate, PhCOOK, and B is CHBr3", level=215),
       img(1, 2, (170, 585, 780, 696), "option 4: A is 3,5-dibromoacetophenone and B is 3,5-dihydroxyacetophenone", level=215)),
  ["C"],
  p("It is Haloform reaction.",
    img(1, 2, (170, 744, 620, 830), "acetophenone with Br2/KOH gives potassium benzoate, PhCOOK, plus CHBr3", level=215)))

q(2, "General Principles and Processes of Isolation of Elements",
  p("Given below are two statements.",
    "<strong>Statement-I</strong> : The choice of reducing agents for metals extraction can be made by using Ellingham diagram, a plot of ΔG vs temperature.".replace("Δ", r"\(\Delta\)"),
    r"<strong>Statement-II</strong> : The value of \(\Delta S\) increases from left to right in Ellingham diagram.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts(*S12), ["C"],
  p("Ellingham diagram is used to check which metal oxide is reduced by which compound."))

at(3)

q(3, "Equilibrium",
  p("Given below are two statements :",
    "<strong>Statement-I</strong> : In the titration between strong acid and weak base methyl orange is suitable as an indicator.",
    "<strong>Statement-II</strong> : For titration of acetic acid with NaOH phenolphthalein is not a suitable indicator.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts(*S12), ["C"],
  p("(1) MeOH is suitable indicator for titration of strong acid and weak base.",
    "(2) Hph is suitable indicator for titration of weak acid and strong base."))

q(4, "The s-Block Elements",
  p(r"What the products formed in sequence when excess of \(\mathrm{CO_2}\) is passed in slaked lime ?"),
  opts(r"\(\mathrm{CaCO_3, Ca(HCO_3)_2}\)", r"\(\mathrm{Ca(HCO_3)_2, CaCO_3}\)", r"\(\mathrm{CaO, Ca(HCO_3)_2}\)", r"\(\mathrm{CaO, CaCO_3}\)"),
  ["A"],
  p(r"\(\mathrm{Slaked\ lime \xrightarrow{Pass\ CO_2} CaCO_3\downarrow \xrightarrow{Prolong\ passage\ of\ CO_2} Ca(HCO_3)_2}\)"))

q(5, "Hydrogen",
  p("Which one of the following methods is most suitable for preparing deionized water ?"),
  opts("Permutit method", "Synthetic resin method", "Calgon's method", "Clark's method"),
  ["B"],
  p("Pure de-mineralised (de-ionised) water free from all soluble mineral salt is obtained by passing water successively through a cation exchange and an anion exchange resins.",
    r"\(\mathrm{2RH(S) + M^{2+}(aq) \rightleftharpoons MR_2(S) + 2H^+(aq)}\)"))

q(6, "The d- and f-Block Elements",
  p("Which one of the following when dissolved in water gives coloured solution in nitrogen atmosphere ?"),
  opts(r"\(\mathrm{Cu_2Cl_2}\)", r"\(\mathrm{CuCl_2}\)", r"\(\mathrm{ZnCl_2}\)", "AgCl"),
  ["B"],
  p(r"\(\mathrm{CuCl_2}\) dissolve in water &amp; give coloured solutions.",
    "AgCl not soluble in water.",
    r"\(\mathrm{Cu_2Cl_2}\) is not soluble in water.",
    r"\(\mathrm{ZnCl_2}\) is soluble but colourless."))

at(4)

q(7, "Hydrocarbons",
  p(r"Excess of isobutene on reaction with \(\mathrm{Br_2}\) in presence of light at \(125^\circ\mathrm{C}\) gives which one of the following, as the major product ?"),
  opts(r"\(\mathrm{(CH_3)_3C{-}Br}\)",
       r"\(\mathrm{CH_3{-}CH(CH_2Br)_2}\)",
       r"\(\mathrm{CH_3{-}C(Br)(CH_3){-}CH_2Br}\)",
       r"\(\mathrm{(CH_3)_2CH{-}CH_2Br}\)"),
  ["A"],
  p(img(7, 4, (170, 340, 720, 470), "isobutane (CH3)3CH with Br2 and light gives the tertiary radical (CH3)3C, which with Br radical gives (CH3)3C-Br, the major product; the 3-degree radical is stable", level=215)),
  note="The source's solution starts from isobutane, (CH3)3CH, although the question says isobutene; the answer is not affected.")

q(8, "Surface Chemistry",
  p("Which one of the following, is correct for the adsorption of a gas at a given temperature on a solid surface ?"),
  opts(r"\(\Delta H \lt 0,\ \Delta S \lt 0\)", r"\(\Delta H \gt 0,\ \Delta S \lt 0\)", r"\(\Delta H \gt 0,\ \Delta S \gt 0\)", r"\(\Delta H \lt 0,\ \Delta S \gt 0\)"),
  ["A"],
  p(r"Adsorption of gas on solid surface is exothermic process &amp; entropy is decrease in this process so \(\Delta H \lt 0,\ \Delta S \lt 0\)"))

q(9, "The Solid State",
  p("Given below are two statements :",
    "<strong>Statement-I</strong> : Frenkel defects are vacancy as well as interstitial defects.",
    "<strong>Statement-II</strong> : Frenkel defect leads to colour in ionic solids due to presence of F-centres.",
    "Choose the most appropriate answer for the statements from the options given below :"),
  opts("Both <strong>Statement-I</strong> and <strong>Statement-II</strong> are false",
       "<strong>Statement-I</strong> is true but <strong>Statement-II</strong> is false",
       "<strong>Statement-I</strong> is false but <strong>Statement-II</strong> is true",
       "Both <strong>Statement-I</strong> and <strong>Statement-II</strong> are true"),
  ["B"],
  p("In a Frenkel defect an ion (usually the smaller cation) leaves its lattice site and occupies an interstitial site, so it creates a vacancy as well as an interstitial defect (it is also called a dislocation defect). Statement-I is true.",
    "Colour due to F-centres arises from metal excess defects (anionic sites occupied by unpaired electrons), not from Frenkel defects. Statement-II is false."),
  key="Verified on review (NTA key: option 2, Resonance: option 1)",
  note="Resonance answered option 1, saying a Frenkel defect is not an interstitial defect; but a Frenkel defect creates a vacancy and an interstitial ion at once, while F-centres come from metal excess defects, so Statement-I is true and Statement-II false (option 2, NTA's key). The solution has been corrected accordingly.")

at(5)

q(10, "Electrochemistry",
  p("Given below are two statements :",
    r"<strong>Statement-I</strong> : The limiting molar conductivity of KCl (strong electrolyte) is higher compared to that of \(\mathrm{CH_3COOH}\) (weak electrolyte).",
    "<strong>Statement-II</strong> : Molar conductivity decreases with decrease in concentration of electrolyte.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("<strong>Statement-I</strong> is true but <strong>Statement-II</strong> is false",
       "Both <strong>Statement-I</strong> and <strong>Statement-II</strong> are true",
       "<strong>Statement-I</strong> is false but <strong>Statement-II</strong> is true",
       "Both <strong>Statement-I</strong> and <strong>Statement-II</strong> are false"),
  ["D"],
  p(r"<strong>Ion:</strong> \(\mathrm{K^+}\), \(\mathrm{Cl^-}\), \(\mathrm{CH_3COO^-}\), \(\mathrm{H^+}\)",
    r"\(\lambda^\circ/(\mathrm{S\ cm^2\,mol^{-1}})\): 73.5, 76.3, 40.9, 349.6 respectively",
    r"\(\lambda^\circ_M(\mathrm{CH_3COOH}) = \lambda^\circ_M(\mathrm{H^+}) + \lambda^\circ_M(\mathrm{CH_3COO^-}) = 349.6 + 40.9 = 390.5\ \mathrm{S\ cm^2\,mol^{-1}}\)",
    r"\(\lambda^\circ_M(\mathrm{KCl}) = \lambda^\circ_M(\mathrm{K^+}) + \lambda^\circ_M(\mathrm{Cl^-}) = 73.5 + 76.3 = 149.8\ \mathrm{S\ cm^2\,mol^{-1}}\)",
    "So, statement-I is false.",
    "For an electrolyte the dilution increases (or) decrease in concentration, the number of ions increases due to increase of degree of dissociation. So, the molar conductance increases. Hence Statement-II is false.",
    img(10, 5, (735, 390, 1100, 740), r"graph of molar conductivity (S cm^2 mol^-1, from 0 to 400) against the square root of concentration (mol/L)^(1/2) from 0 to 0.4: the CH3COOH curve falls steeply from above 400 and flattens near zero, while the KCl line starts near 150 and falls slowly and linearly", level=225)))

q(11, "The p-Block Elements",
  p("The incorrect statement is :"),
  opts(r"On hydrolysis ClF forms HOCl and HF.", r"\(\mathrm{Cl_2}\) is more reactive than ClF.", r"\(\mathrm{F_2}\) is more reactive than ClF.",
       r"\(\mathrm{F_2}\) is a stronger oxidizing agent than \(\mathrm{Cl_2}\) in aqueous solution."),
  ["B"],
  p("In general, interhalogen compounds are more reactive than halogens (except fluorine). This is because X–X′ bond in interhalogens is weaker than X–X bond in halogens except F–F bond. All these undergo hydrolysis giving halide ion derived from the smaller halogen and a hypohalite (when XX′), halite (when XX′₃), halate (when XX′₅) and perhalate (when XX′₇) anion derived from the larger halogen.",
    r"\(\mathrm{XX' + H_2O \rightarrow HX' + HOX}\)"))

q(12, "Environmental Chemistry",
  p(r"The conversion of hydroxyapatite occurs due to presence of \(\mathrm{F^-}\) ions in water. The correct formula of hydroxyapatite is :"),
  opts(r"\(\mathrm{[3Ca_3(PO_4)_2 \cdot CaF_2]}\)", r"\(\mathrm{[3Ca(OH)_2 \cdot CaF_2]}\)", r"\(\mathrm{[Ca_3(PO_4)_2 \cdot CaF_2]}\)", r"\(\mathrm{[3Ca_3(PO_4)_2 \cdot Ca(OH)_2]}\)"),
  ["D"],
  p(r"Hydroxyapatite \(\rightarrow \mathrm{[3Ca_3(PO_4)_2 \cdot Ca(OH)_2]}\)",
    r"Hydroxyapatite in presence of \(\mathrm{F^-}\) ions converts to fluorapatite \(\mathrm{[3Ca_3(PO_4)_2 \cdot CaF_2]}\)."))

at(6)

q(13, "Structure of Atom",
  p("Given below are two statements :",
    "<strong>Statement-I</strong> : According to Bohr's model of an atom, qualitatively the magnitude of velocity of electron increases with decrease in positive charges on the nucleus as there is no strong hold on the electron by the nucleus.",
    "<strong>Statement-II</strong> : According to Bohr's model of an atom, qualitatively the magnitude of velocity of electron increases with decrease in principal quantum number.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("<strong>Statement-I</strong> is true but <strong>Statement-II</strong> is false",
       "<strong>Statement-I</strong> is false but <strong>Statement-II</strong> is true",
       "Both <strong>Statement-I</strong> and <strong>Statement-II</strong> are false",
       "Both <strong>Statement-I</strong> and <strong>Statement-II</strong> are true"),
  ["B"],
  p(r"\(V_n = (2.18 \times 10^6) \times \dfrac{Z}{n}\ \mathrm{m/sec}\); \(V_n \propto \dfrac{1}{n}\); \(n\uparrow,\ V_n\downarrow\)"))

q(14, "Coordination Compounds",
  p("Which one of the following complexes is violet in colour ?"),
  opts(r"\(\mathrm{Fe_4[Fe(CN)_6]_3 \cdot H_2O}\)", r"\(\mathrm{[Fe(CN)_5NOS]^{4-}}\)", r"\(\mathrm{[Fe(CN)_6]^{4-}}\)", r"\(\mathrm{[Fe(SCN)_6]^{4-}}\)"),
  ["B"],
  p(r"\(\mathrm{S^{2-} + Na_2[Fe(CN)_5(NO)^+] \longrightarrow Na_4[Fe(CN)_5(NOS)]}\)",
    "Sodium nitroprusside; violet colour"))

q(15, "Haloalkanes and Haloarenes",
  p("The correct sequential addition of reagents in the preparation of 3-nitrobenzoic acid from benzene is :"),
  opts(r"\(\mathrm{Br_2/AlBr_3,\ HNO_3/H_2SO_4,\ Mg/ether,\ CO_2,\ H_3O^+}\)",
       r"\(\mathrm{Br_2/AlBr_3,\ NaCN,\ H_3O^+,\ HNO_3/H_2SO_4}\)",
       r"\(\mathrm{HNO_3/H_2SO_4,\ Br_2/AlBr_3,\ Mg/ether,\ CO_2,\ H_3O^+}\)",
       r"\(\mathrm{Br_2/AlBr_3,\ HNO_3/H_2SO_4,\ NaCN,\ H_3O^+}\)"),
  ["C"],
  p(img(15, 6, (170, 1135, 1000, 1245), "benzene with HNO3/H2SO4 gives nitrobenzene; Br2/AlBr3 gives 3-bromonitrobenzene; Mg/ether gives 3-nitrophenylmagnesium bromide; CO2/H3O+ gives 3-nitrobenzoic acid", level=215)))

at(7)

q(16, "Hydrocarbons",
  p(r"The major product formed in the following reaction is :",
    img(16, 7, (170, 150, 500, 222), "isoprene, CH2=C(CH3)-CH=CH2, treated with excess HBr to give the major product", level=215)),
  opts(img(16, 7, (200, 335, 385, 410), "option 1: a saturated zigzag chain with a methyl branch pointing up, Br on the upper-left carbon and Br on the terminal carbon at the lower right", level=215),
       img(16, 7, (415, 335, 600, 410), "option 2: a chain with Br on the upper-left carbon, a C=C double bond, and a CH2Br group at the lower right", level=215),
       img(16, 7, (635, 335, 820, 410), "option 3: a carbon bearing Br and two methyl groups joined to a vinyl group (CH=CH2)", level=215),
       img(16, 7, (850, 320, 960, 430), "option 4: a carbon bearing Br and two methyl groups joined to a CHBr carbon that carries a methyl group", level=215)),
  ["B"],
  p(img(16, 7, (170, 440, 830, 625), "isoprene with HBr gives a tertiary allylic carbocation with resonance form; Br- attack gives the 1,2-product (3-bromo-3-methylbut-1-ene) or the 1,4-product (1-bromo-3-methylbut-2-ene, the more stable alkene, major product)", level=215),
    "At 25°C thermodynamicaly controlled Product is formed as major product."))

q(17, "Alcohols, Phenols and Ethers",
  p(r"The correct options for the products A and B of the following reactions are :",
    img(17, 7, (240, 725, 610, 820), "phenol reacting with excess Br2 in H2O to give A, and with Br2 in CS2 at below 5 degrees C to give B", level=215)),
  opts(img(17, 7, (235, 825, 580, 965), "option 1: A is 2,4,6-tribromophenol drawn with Br at the two ortho positions and the para position; B is 2,6-dibromophenol", level=215),
       img(17, 7, (665, 825, 960, 965), "option 2: A is 4-bromophenol; B is 4-bromophenol", level=215),
       img(17, 7, (235, 965, 580, 1100), "option 3: A is 2,4,6-tribromophenol; B is 2,4-dibromophenol (Br at one ortho and the para position)", level=215),
       img(17, 7, (665, 965, 960, 1100), "option 4: A is 2,4,6-tribromophenol; B is 4-bromophenol", level=215)),
  ["D"],
  p(img(17, 7, (170, 1126, 580, 1400), "phenol with Br2 in CS2 gives 4-bromophenol (major) plus 2-bromophenol; phenol with Br2 in H2O gives 2,4,6-tribromophenol", level=215)))

at(8)

q(18, "Polymers",
  p("The polymer formed on heating Novolac with formaldehyde is :"),
  opts("Bakelite", "Polyester", "Melamine", "Nylon 6, 6"),
  ["A"],
  p("Note → Novalac on heating with formaldehyde undergoes cross linking to form infusible solid mass called Bakelite."))

q(19, "Haloalkanes and Haloarenes",
  p(r"Among the following compounds I-IV, which one forms a yellow precipitate on reacting sequentially with (i) NaOH (ii) dil. \(\mathrm{HNO_3}\) (iii) \(\mathrm{AgNO_3}\) ?",
    img(19, 8, (170, 415, 960, 545), "four compounds: I is 4-chlorotoluene; II is 3-chlorotoluene; III is 2-bromotoluene (Br and CH3 on adjacent carbons); IV is 1-chloro-2-(iodomethyl)benzene (Cl and CH2I on adjacent carbons)", level=215)),
  opts("I", "III", "II", "IV"),
  ["D"],
  p(img(19, 8, (240, 595, 350, 670), "1-chloro-2-(iodomethyl)benzene, with Cl and CH2I on adjacent ring carbons", level=215),
    r"Only in this compound, \(\mathrm{I^-}\) can be substituted by \(\mathrm{OH^-}\), \(\mathrm{I^-}\) combine with \(\mathrm{Ag^+}\) to form yellow ppt of AgI. While in I, II and III substitution reaction is not possible due to partial double bond character."))

q(20, "Biomolecules",
  p("The major product formed in the following reaction is :",
    img(20, 8, (170, 735, 700, 830), "tryptophan, an indole ring (with NH at the bottom) linked through CH2 to CH(NH2)COOH, treated with SOCl2 and CH3OH to give the major product", level=215)),
  opts(img(20, 8, (200, 965, 480, 1062), "option 1: tryptophan methyl ester hydrochloride, indole-CH2-CH(NH2.HCl)-CO2CH3", level=215),
       img(20, 8, (630, 960, 940, 1062), "option 2: the methyl ester of tryptophan with a Cl substituent on the benzene ring of the indole", level=215),
       img(20, 8, (200, 1065, 460, 1162), "option 3: tryptophan acid chloride, indole-CH2-CH(NH2)-COCl", level=215),
       img(20, 8, (635, 1065, 920, 1160), "option 4: tryptophan methyl ester with the HCl attached at the indole NH (N-H.HCl) and a free NH2", level=215)),
  ["A"],
  p(img(20, 8, (170, 1190, 870, 1405), "tryptophan with SOCl2 gives the acid chloride, indole-CH2-CH(NH2)-COCl; with CH3OH it gives the methyl ester plus HCl, giving the methyl ester hydrochloride, indole-CH2-CH(NH2.HCl)-CO2CH3", level=215)))

at(9)

q(21, "The d- and f-Block Elements",
  p(r"The number of 4f electrons in the ground state electronic configuration of \(\mathrm{Gd^{2+}}\) is………….".replace(r"………….", "..........."),
    "[Atomic number of Gd = 64]"),
  [], {"value": 7, "tolerance": 0},
  p(r"Gd = [Xe] \(4f^7\ 5d^1\ 6s^2\)",
    r"\(\mathrm{Gd^{2+}}\) = [Xe] \(4f^7\ 5d^1\) (the two 6s electrons are lost and the half-filled \(4f^7\) is kept), so it has 7 4f electrons."),
  key="Verified on review (printed key: 7)",
  note=NUM_NOTE % 1 + " The printed key is 7, but the source's working wrongly gives Gd2+ as [Xe] 4f^8. Gd is [Xe] 4f7 5d1 6s2 and Gd2+ loses the two 6s electrons, giving [Xe] 4f7 5d1, so 7 is right; the solution has been corrected.")

q(22, "Solutions",
  p(r"An aqueous KCl solution of density 1.20 g \(\mathrm{mL^{-1}}\) has a molality of 3.30 mol \(\mathrm{kg^{-1}}\). The molarity of the solution in mol \(\mathrm{L^{-1}}\) is............. (Nearest integer)"),
  [], {"value": 3, "tolerance": 0},
  p(r"\[\text{Molality } (m) = \frac{M \times 1000}{1000 \times d - M \times M_{solute}}\]",
    r"\[3.3 = \frac{M \times 1000}{1000 \times 1.20 - M \times 74.5}\]",
    r"\(3960 - 245.85\,M = 1000\,M\)",
    r"\(1245.85\,M = 3960\)",
    r"\[M = \frac{3960}{1245.85} = 3.17 \approx 3\ \mathrm{M}\]"),
  note=NUM_NOTE % 2)

q(23, "Chemical Bonding and Molecular Structure",
  p(r"\(\mathrm{AB_3}\) is an interhalogen T-shaped molecule. The number of lone pairs of electrons on A is......... (Integer answer)"),
  [], {"value": 2, "tolerance": 0},
  p(r"In interhalogen compound \(\mathrm{AB_3}\)",
    "Central atom A is halogen so it contain 7 electrons in its outer most shell.",
    "so its structure is",
    img(23, 9, (500, 950, 700, 1080), "T-shaped AB3: A at the centre bonded to three B atoms (one above, one below and one to the right), with two lone pairs shown on the left side of A", level=215),
    "So central atom A contain 2 lone pairs of electrons."),
  note=NUM_NOTE % 3)

q(24, "Solutions",
  p(r"Of the following four aqueous solutions, total number of those solutions whose freezing point is lower than that of 0.10 M \(\mathrm{C_2H_5OH}\)........... (Integer answer)",
    r"(i) 0.10 M \(\mathrm{Ba_3(PO_4)_2}\)  (ii) 0.10 M \(\mathrm{Na_2SO_4}\)  (iii) 0.10 M KCl  (iv) 0.10 M \(\mathrm{Li_3PO_4}\)"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\Delta T_f = i k_f m\)",
    "As m is same for all solution so ΔT_f depends on vantHoff factor (i). Greater is i small is freezing point.".replace("ΔT_f", r"\(\Delta T_f\)"),
    r"Compound : i — \(\mathrm{C_2H_5OH}\) : 1; \(\mathrm{Ba_3(PO_4)_2}\) : 5; \(\mathrm{Na_2SO_4}\) : 3; KCl : 2; \(\mathrm{Li_3PO_4}\) : 4".replace(r"—", "-"),
    "So the given solutions have lower freezing point than ethanol."),
  note=NUM_NOTE % 4)

at(10)

q(25, "Thermodynamics",
  p(r"The Born-Haber cycle for KCl is evaluated with the following data :",
    r"\(\Delta_f H^\ominus\) for KCl = \(-\)436.7 kJ \(\mathrm{mol^{-1}}\) ; \(\Delta_{sub} H^\ominus\) for K = 89.2 kJ \(\mathrm{mol^{-1}}\) ;",
    r"\(\Delta_{ionization} H^\ominus\) for K = 419 kJ \(\mathrm{mol^{-1}}\) ; \(\Delta_{electron\ gain} H^\ominus\) for \(\mathrm{Cl_{(g)}}\) = \(-\)348.6 kJ \(\mathrm{mol^{-1}}\) ;",
    r"\(\Delta_{bond} H^\ominus\) for \(\mathrm{Cl_2}\) = 243.0 kJ \(\mathrm{mol^{-1}}\)",
    r"The magnitude of lattice enthalpy of KCl in kJ \(\mathrm{mol^{-1}}\) is............. (Nearest integer)"),
  [], {"value": 718, "tolerance": 0},
  p(img(25, 10, (170, 770, 1000, 935), "Born-Haber cycle: K(s) + 1/2 Cl2(g) gives KCl(s) with enthalpy of formation -436.7; K(s) goes to K(g) (sublimation 89.2) and then to K+(g) (ionisation 419); 1/2 Cl2(g) goes to Cl(g) (bond enthalpy 243/2) and then to Cl-(g) (electron gain -348.6); K+(g) and Cl-(g) combine to KCl(s) with the lattice enthalpy", level=215),
    r"so, \(\Delta_f H^\ominus = \Delta_f H^\ominus(\mathrm{KCl}) = \Delta_{sub}H^\ominus + \Delta_{1st\ ionisation}H^\ominus(\mathrm{K}) + \frac{1}{2}\Delta_{bond}H^\ominus(\mathrm{Cl_{2(g)}}) + \Delta_{electron\ gain}H^\ominus + \Delta_{lattice}H^\ominus\)",
    r"\(-436.7 = 89.2 + 419 + \frac{1}{2}(243) + (-348.6) + \Delta_{lattice}H^\ominus\)",
    r"\(\Delta_{lattice}H^\ominus = -717.8\ \mathrm{kJ\ mole^{-1}} \approx -718\ \mathrm{kJ\ mole^{-1}}\)"),
  note=NUM_NOTE % 5)

q(26, "Electrochemistry",
  p("These are physical properties of an element",
    "(A) Sublimation enthalpy  (B) Ionisation enthalpy  (C) Hydration enthalpy  (D) Electron gain enthalpy",
    "The total number of above properties that affect the reduction potential is......... (integer answer)"),
  [], {"value": 3, "tolerance": 0},
  p(img(26, 11, (170, 120, 500, 255), "cycle: M(s) goes to M^n+(aq) with enthalpy of reaction; M(s) goes to M(g) (enthalpy of sublimation), then M(g) goes to M^n+(g) + n e- (ionisation enthalpy), then M^n+(g) goes to M^n+(aq) (hydration enthalpy)", level=215),
    "So reduction potential depends of sublimation, ionization and Hydration energy."),
  note=NUM_NOTE % 6)

at(11)

q(27, "The d- and f-Block Elements",
  p(r"The ratio of number of water molecules in Mohr's salt and potash alum is......... \(\times 10^{-1}\). (integer answer)"),
  [], {"value": 5, "tolerance": 0},
  p(r"Mohr's salt = \(\mathrm{FeSO_4(NH_4)_2SO_4 \cdot 6H_2O}\)",
    r"Potash alum = \(\mathrm{KAl(SO_4)_2 \cdot 12H_2O}\) (also written \(\mathrm{K_2SO_4 \cdot Al_2(SO_4)_3 \cdot 24H_2O}\), which is two formula units)",
    r"So water molecule ratio = \(\left(\dfrac{6}{12}\right) = \dfrac{1}{2} = 0.5 = 5 \times 10^{-1}\)."),
  key="Verified on review (NTA key: 5, Resonance: 2.5)",
  note=NUM_NOTE % 7 + " Resonance used the doubled formula K2SO4.Al2(SO4)3.24H2O and got 2.5, which is not an integer as the question requires. Per formula unit potash alum is KAl(SO4)2.12H2O, so the ratio is 6/12 = 0.5 = 5 x 10^-1 (NTA's key); the solution has been corrected.")

q(28, "Chemical Kinetics",
  p(r"The following data was obtained for chemical reaction given below at 975 K.",
    r"\(\mathrm{2NO_{(g)} + 2H_{2(g)} \rightarrow N_{2(g)} + 2H_2O_{(g)}}\)",
    r"[NO] / mol \(\mathrm{L^{-1}}\), [H\(_2\)] / mol \(\mathrm{L^{-1}}\), Rate / mol \(\mathrm{L^{-1}\,s^{-1}}\)",
    r"(A) \(8 \times 10^{-5}\), \(8 \times 10^{-5}\), \(7 \times 10^{-9}\)",
    r"(B) \(24 \times 10^{-5}\), \(8 \times 10^{-5}\), \(2.1 \times 10^{-8}\)",
    r"(C) \(24 \times 10^{-5}\), \(32 \times 10^{-5}\), \(8.4 \times 10^{-8}\)",
    "The order of the reaction with respect to NO is............ [Integer answer]"),
  [], {"value": 1, "tolerance": 0},
  p(r"rate = K[NO]\(^x\) [H\(_2\)]\(^y\)",
    r"From (A) \(7 \times 10^{-9} = K(8 \times 10^{-5})^x (8 \times 10^{-5})^y\) ............. (1)",
    r"From (B) \(2.1 \times 10^{-8} = K(24 \times 10^{-5})^x (8 \times 10^{-5})^y\) ............. (2)",
    r"\[(1)/(2) \Rightarrow \frac{7 \times 10^{-9}}{2.1 \times 10^{-8}} = \frac{K(8 \times 10^{-5})^x (8 \times 10^{-5})^y}{K(24 \times 10^{-5})^x (8 \times 10^{-5})^y}\]",
    r"\[\left(\frac{1}{3}\right) = \left(\frac{1}{3}\right)^x \Rightarrow x = 1\]",
    "Order of reaction w.r.t. NO is x = 1."),
  note=NUM_NOTE % 8)

at(12)

q(29, "Equilibrium",
  p(r"The \(\mathrm{OH^-}\) concentration in a mixture of 5.0 mL of 0.0504 M \(\mathrm{NH_4Cl}\) and 2 mL of 0.0210 M \(\mathrm{NH_3}\) solution is \(x \times 10^{-6}\) M. The value of x is............. (Nearest integer)",
    r"[Given \(K_w = 1 \times 10^{-14}\) and \(k_b = 1.8 \times 10^{-5}\)]"),
  [], {"value": 3, "tolerance": 0},
  p(r"\([\mathrm{NH_4Cl}] = [\mathrm{NH_4^+}] = 0.0504\) M, V = 5.0 mL",
    r"\([\mathrm{NH_3}] = 0.0210\) M, V = 2.0 mL",
    r"\[K_b = \frac{[\mathrm{NH_4^+}][\mathrm{OH^-}]}{[\mathrm{NH_3}]}\]",
    r"\[[\mathrm{OH^-}] = \frac{K_b \times [\mathrm{NH_3}]}{[\mathrm{NH_4^+}]} = \frac{1.8 \times 10^{-5} \times 0.0210 \times 2}{0.0504 \times 5} = 3 \times 10^{-6}\ \mathrm{M}\]"),
  note=NUM_NOTE % 9)

q(30, "Biomolecules",
  p("The total number of negative charge in the tetrapeptide, Gly-Glu-Asp-Tyr, at pH 12.5 will be.......... (Integer answer)"),
  [], {"value": 4, "tolerance": 0},
  p(img(30, 12, (170, 630, 1090, 830), "the tetrapeptide Gly-Glu-Asp-Tyr, H2N-CH2-CO-NH-CH(CH2CH2COOH)-CO-NH-CH(CH2COOH)-CO-NH-CH(COOH)-CH2-C6H4-OH, going at pH 12.5 to the form in which the side-chain COOH groups of Glu and Asp, the terminal COOH and the phenolic OH of Tyr are all deprotonated (COO- and O-)", level=215)),
  note=NUM_NOTE % 10)

paper.save()
