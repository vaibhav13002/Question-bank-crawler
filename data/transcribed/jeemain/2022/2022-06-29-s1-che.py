"""29 Jun 2022 Shift 1, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-29-s1-che")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p("Production of iron in blast furnace follows the following equation",
    r"\(\mathrm{Fe_3O_4(s) + 4CO(g) \rightarrow 3Fe(l) + 4CO_2(g)}\)",
    r"when 4.640 kg of \(\mathrm{Fe_3O_4}\) and 2.520 kg of CO are allowed to react then the amount of iron (in g) produced is :",
    r"[Given : Molar Atomic mass (g \(\mathrm{mol^{-1}}\)) : Fe = 56",
    r"Molar Atomic mass (g \(\mathrm{mol^{-1}}\)) : O = 16",
    r"Molar Atomic mass (g \(\mathrm{mol^{-1}}\)) : C = 12]"),
  opts("1400", "2200", "3360", "4200"),
  ["C"],
  p(r"\(\mathrm{Fe_3O_4 + 4CO \longrightarrow 3Fe + 4CO_2}\)",
    r"Moles of \(\mathrm{Fe_3O_4}\) = \(\dfrac{4.64\times10^3}{232}\) = 20; moles of CO = \(\dfrac{2.52\times10^3}{28}\) = 90.",
    r"The limiting reagent is \(\mathrm{Fe_3O_4}\) (CO left over: 90 \(-\) 80 = 10 mol). Moles of Fe = 3 \(\times\) 20 = 60 mol.",
    "Mass of Fe = 60 × 56 = 3360 g"),
  note="The question text is cut off at the right edge of the page in the PDF (\"the amount of iron\"); completed as \"the amount of iron (in g) produced is\", as the sentence continues on the next line.")

at(3)

q(2, "Structure of Atom",
  p("Which of the following statements are <strong>correct</strong> ?",
    r"(A) The electronic configuration of Cr is [Ar] \(\mathrm{3d^5 4s^1}\).",
    "(B) The magnetic quantum number may have a negative value.",
    "(C) In the ground state of an atom, the orbitals are filled in order of their increasing energies.",
    r"(D) The total number of nodes are given by \(n-2\).",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(A), (C) and (D) only", "(A) and (B) only", "(A) and (C) only", "(A), (B) and (C) only"),
  ["D"],
  p("Total number of nodes are (n – 1)."),
  note="Statement (C) is cut off at the right edge of the page in the PDF (\"...increasing en\"); completed as \"increasing energies\".")

q(3, "Chemical Bonding and Molecular Structure",
  p("Arrange the following in the decreasing order of their covalent character :",
    "(A) LiCl", "(B) NaCl", "(C) KCl", "(D) CsCl",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(A) > (C) > (B) > (D)", "(B) > (A) > (C) > (D)", "(A) > (B) > (C) > (D)", "(A) > (B) > (D) > (C)"),
  ["C"],
  p("On moving down the group covalent character is decreasing."))

at(4)

q(4, "Equilibrium",
  p("The solubility of AgCl will be maximum in which of the following ?"),
  opts("0.01 M KCl", "0.01 M HCl", r"0.01 M \(\mathrm{AgNO_3}\)", "Deionised water"),
  ["D"],
  p(r"In KCl, HCl and \(\mathrm{AgNO_3}\) solubility decrease due to common ion effect so solubility maximum in deionised water"))

q(5, "Surface Chemistry",
  p("Which of the following is a <strong>correct</strong> statement ?"),
  opts("Brownian motion destabilises sols.",
       "Any amount of dispersed phase can be added to emulsion without destabilising it.",
       "Mixing two oppositely charged sols in equal amount neutralises charges and stabilises colloids.",
       "Presence of equal and similar charges on colloidal particles provides stability to the colloidal solution."),
  ["D"],
  p("Similar charge on colloidal particle makes the sol stable"))

q(6, "The d- and f-Block Elements",
  p("The electronic configuration of Pt (atomic number 78) is :"),
  opts(r"[Xe] \(\mathrm{4f^{14}\,5d^{9}\,6s^{1}}\)", r"[Kr] \(\mathrm{4f^{14}\,5d^{10}}\)",
       r"[Xe] \(\mathrm{4f^{14}\,5d^{10}}\)", r"[Xe] \(\mathrm{4f^{14}\,5d^{8}\,6s^{2}}\)"),
  ["A"],
  p(r"Pt (Z = 78) = [Xe] \(\mathrm{4f^{14}\,5d^{9}\,6s^{1}}\)"))

at(5)

q(7, "General Principles and Processes of Isolation of Elements",
  p("In isolation of which one of the following metals from their ores, the use of cyanide salt is not commonly involved ?"),
  opts("Zinc", "Gold", "Silver", "Copper"),
  ["D"],
  p("Gold and silver are leached from their ores with NaCN or KCN (cyanide process), and NaCN is used as a depressant for ZnS in the froth flotation that separates it from PbS.",
    r"Chief extraction of Cu is, \(\mathrm{CuFeS_2}\). In it self reduction is involved; no cyanide is used."),
  key="Verified on review (printed key: option 4)",
  note="The question line is cut off at the right edge of the source page after 'cyanide salt'; the key (D, copper) fits only the reading 'is not commonly involved', which has been restored. Cyanide is used for gold and silver (leaching) and for zinc (NaCN depressant for ZnS in froth flotation), not for copper, which is extracted from copper pyrites by self-reduction. A line on this has been added to the working.")

q(8, "Hydrogen",
  p("Which one of the following reactions indicates the reducing ability of hydrogen peroxide in basic medium ?"),
  opts(r"\(\mathrm{HOCl + H_2O_2 \rightarrow H_3O^+ + Cl^- + O_2}\)",
       r"\(\mathrm{PbS + 4H_2O_2 \rightarrow PbSO_4 + 4H_2O}\)",
       r"\(\mathrm{2MnO_4^- + 3H_2O_2 \rightarrow 2MnO_2 + 3O_2 + 2H_2O + 2OH^-}\)",
       r"\(\mathrm{Mn^{2+} + H_2O_2 \rightarrow Mn^{4+} + 2OH^-}\)"),
  ["C"],
  p(r"\(\mathrm{MnO_4^-}\) (oxidising agent) + \(\mathrm{H_2O_2}\) (reducing agent) \(\longrightarrow\) \(\mathrm{MnO_2 + O_2 + OH^-}\) (alkaline medium)"),
  note="The question text is cut off at the right edge of the page in the PDF (\"hydrogen perox\"); completed as \"hydrogen peroxide in basic medium\".")

at(6)

q(9, "The s-Block Elements",
  p("Match List - I with List - II.",
    "<strong>List - I (Metal)</strong>", "(A) Li", "(B) Na", "(C) Rb", "(D) Cs",
    "<strong>List - II (Emitted light wavelength (nm))</strong>", "(I) 670.8", "(II) 589.2", "(III) 780.0", "(IV) 455.5",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(A)-(I), (B)-(II), (C)-(III), (D)-(IV)", "(A)-(III), (B)-(II), (C)-(I), (D)-(IV)",
       "(A)-(III), (B)-(I), (C)-(II), (D)-(IV)", "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)"),
  ["A"],
  p("Flame colours and wavelengths given in the source:",
    "Li: crimson red, 670.8 nm; Na: yellow, 589.2 nm; K: violet / lilac, 766.5 nm; Rb: red violet, 766.5 nm; Cs: blue, 766.5 nm (as printed in the source's table)."),
  note="The solution table prints 766.5 nm for both Rb and Cs, which differs from the question's 780.0 and 455.5 (the table has typos); the key (A) matches the question's own values.")

at(7)

q(10, "The p-Block Elements",
  p("Match List - I with List - II.",
    "<strong>List - I (Metal)</strong>", "(A) Cs", "(B) Ga", "(C) B", "(D) Si",
    "<strong>List - II (Application)</strong>", "(I) High temperature thermometer", "(II) Water repellent sprays",
    "(III) Photoelectric cells", "(IV) Bullet proof vest",
    "Choose the <strong>most appropriate</strong> answer from the options given below :"),
  opts("(A)-(III), (B)-(I), (C)-(IV), (D)-(II)", "(A)-(IV), (B)-(III), (C)-(II), (D)-(I)",
       "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)", "(A)-(I), (B)-(IV), (C)-(II), (D)-(III)"),
  ["A"],
  p("These are main use of given elements."))

q(11, "The p-Block Elements",
  p("The oxoacid of phosphorus that is easily obtained from a reaction of alkali and white phosphorus and has two P–H bonds, is :"),
  opts("Phosphonic acid", "Phosphinic acid", "Pyrophosphorus acid", "Hypophosphoric acid"),
  ["B"],
  p(r"\(\mathrm{P_4}\) (White) + Conc. NaOH \(\rightarrow\) \(\mathrm{NaH_2PO_2 + PH_3}\)",
    r"\(\mathrm{NaH_2PO_2}\) gives \(\mathrm{H_3PO_2}\), phosphinic acid."))

at(8)

q(12, "Environmental Chemistry",
  p("The acid that is believed to be mainly responsible for the damage of Taj Mahal is"),
  opts("sulfuric acid.", "hydrofluoric acid.", "phosphoric acid.", "hydrochloric acid."),
  ["A"],
  p(r"The acid rain reacts with marble, \(\mathrm{CaCO_3}\) of Taj Mahal",
    r"(\(\mathrm{CaCO_3 + H_2SO_4 \rightarrow CaSO_4 + H_2O + CO_2}\))",
    "causing damage to this wonderful monument that has attracted people from around the world. As a result, the monument is being slowly disfigured and the marble is getting discoloured and lustreless."))

q(13, "Hydrocarbons",
  p(r"Two isomers ‘A’ and ‘B’ with molecular formula \(\mathrm{C_4H_8}\) give different products on oxidation with \(\mathrm{KMnO_4}\) in acidic medium. Isomer ‘A’ on reaction with \(\mathrm{KMnO_4/H^+}\) results in effervescence of a gas and gives ketone. The compound ‘A’ is"),
  opts("But-1-ene.", "cis-But-2-ene.", "trans-But-2-ene.", "2-methyl propene."),
  ["D"],
  p(r"A terminal \(\mathrm{=CH_2}\) group is oxidised to \(\mathrm{CO_2}\) and the other carbon with two alkyl groups gives a ketone: \(\mathrm{R_2C{=}CH_2 \xrightarrow{KMnO_4/H^+} R_2C{=}O + CO_2}\). For 2-methylpropene the ketone is acetone."))

at(9)

q(14, "Alcohols, Phenols and Ethers",
  p(img(14, 9, (250, 111, 970, 260), "2-bromophenol (benzene ring with Br at the top and OH at the bottom, on adjacent carbons) reacts with (CH3)3CLi to give [A]; then (i) CO2, (ii) H3O+ gives salicylic acid, 2-hydroxybenzoic acid (COOH at the top, OH at the bottom)", level=215),
    "In the given conversion the compound A is :"),
  [{"label": "A", "body": img(14, 9, (200, 335, 420, 490), "option 1: 2-lithiophenol, benzene ring with Li at the top and OH at the bottom", level=215)},
   {"label": "B", "body": img(14, 9, (200, 495, 420, 650), "option 2: benzene ring with Li at the top and OLi at the bottom", level=215)},
   {"label": "C", "body": img(14, 9, (200, 655, 480, 800), "option 3: benzene ring with Br at the top and O-C(CH3)3 at the bottom", level=215)},
   {"label": "D", "body": img(14, 9, (200, 815, 460, 970), "option 4: benzene ring with C(CH3)3 at the top and OH at the bottom", level=215)}],
  ["B"],
  p(img(14, 9, (170, 1015, 830, 1140), "2-bromophenol with (CH3)3CLi gives the lithium phenoxide with Br retained (O-Li+ at the top, Br at the bottom right); (i) CO2, (ii) H3O+ then gives salicylic acid (COOH at the top, OH at the bottom)", level=215)))

at(10)

q(15, "Aldehydes, Ketones and Carboxylic Acids",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> The esterification of carboxylic acid with an alcohol is a nucleophilic acyl substitution.",
    "<strong>Statement II :</strong> Electron withdrawing groups in the carboxylic acid will increase the rate of esterification reaction.",
    "Choose the <strong>most appropriate</strong> option :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct.",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect.",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect.",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct."),
  ["A"],
  p("Both statement-I &amp; II are correct."))

q(16, "Amines",
  p(img(16, 10, (180, 600, 1080, 800), "two reactions of aniline: first, aniline with Br2 (excess) in H2O gives A, the major product; second, aniline with (i) (CH3CO)2O, (ii) Br2 in CH3COOH, (iii) HCl gives B, the major product", level=215),
    "Consider the above reactions, the product A and product B respectively are"),
  [{"label": "A", "body": img(16, 10, (202, 885, 450, 1110), "option 1: 4-bromoaniline and 4-bromoaniline (two identical para-bromoanilines, NH2 at the top and Br at the bottom of the ring)", level=215)},
   {"label": "B", "body": img(16, 10, (202, 1120, 650, 1345), "option 2: 2,4,6-tribromoaniline and 2,4,6-tribromoaniline (NH2 at the top, Br on both upper sides and at the bottom)", level=215)},
   {"label": "C", "body": img(16, 11, (204, 115, 640, 370), "option 3: 2,4,6-tribromoaniline and 4-bromoaniline", level=215)},
   {"label": "D", "body": img(16, 11, (204, 375, 640, 620), "option 4: 4-bromoaniline and 2,4,6-tribromoaniline", level=215)}],
  ["C"],
  p(img(16, 11, (170, 660, 470, 810), "2,4,6-tribromoaniline and 4-bromoaniline", level=215)))

at(11)

q(17, "Polymers",
  p("The polymer, which can be stretched and retains its original status on releasing the force is"),
  opts("Bakelite.", "Nylon 6,6.", "Buna-N.", "Terylene."),
  ["C"],
  p("In elastomeric polymers, the polymer chains are held together by the weakest intermolecular forces. These weak binding forces permit the polymer to be stretched. A few ‘crosslinks’ are introduced in between the chains, which help the polymer to retract to its original position after the force is released as in vulcanised rubber. The examples are buna-S, buna-N, neoprene, etc."))

at(12)

q(18, "Biomolecules",
  p("Sugar moiety in DNA and RNA molecules respectively are"),
  opts(r"\(\beta\)-D-2-deoxyribose, \(\beta\)-D-deoxyribose.", r"\(\beta\)-D-2-deoxyribose, \(\beta\)-D-ribose",
       r"\(\beta\)-D-ribose, \(\beta\)-D-2-deoxyribose.", r"\(\beta\)-D-deoxyribose, \(\beta\)-D-2-deoxyribose."),
  ["B"],
  p("The sugar found in polynucleotides is either ribose (a monosaccharide pentose) or 2’ deoxyribose. A nucleic acid containing deoxyribose is called deoxyribonucleic acid (DNA) while that which contains ribose is called ribonucleic acid (RNA)."))

q(19, "Chemistry in Everyday Life",
  p("Which of the following compound <strong>does not</strong> contain sulfur atom ?"),
  opts("Cimetidine", "Ranitidine", "Histamine", "Saccharin"),
  ["C"],
  p("It is fact.",
    img(19, 12, (250, 875, 460, 1000), "histamine: an imidazole ring (HN and N in a five-membered ring) with a CH2CH2NH2 chain attached; no sulfur", level=215)))

at(13)

q(20, "Alcohols, Phenols and Ethers",
  p("Given below are two statements.",
    "<strong>Statement I :</strong> Phenols are weakly acidic.",
    "<strong>Statement II :</strong> Therefore they are freely soluble in NaOH solution and are weaker acids than alcohols and water.",
    "Choose the <strong>most appropriate</strong> option :"),
  opts("Both <strong>Statement I</strong> and <strong>Statement II</strong> are correct.",
       "Both <strong>Statement I</strong> and <strong>Statement II</strong> are incorrect.",
       "<strong>Statement I</strong> is correct but <strong>Statement II</strong> is incorrect.",
       "<strong>Statement I</strong> is incorrect but <strong>Statement II</strong> is correct."),
  ["C"],
  p("Phenol is stronger acid than alcohol and water but weakest acid then organic and mineral acids."))

q(21, "States of Matter",
  p(r"Geraniol, a volatile organic compound, is a component of rose oil. The density of the vapour is 0.46 \(\mathrm{gL^{-1}}\) at 257°C and 100 mm Hg. The molar mass of geraniol is __________ \(\mathrm{g\ mol^{-1}}\). (Nearest Integer)",
    r"[Given : R = 0.082 L atm \(\mathrm{K^{-1}\ mol^{-1}}\)]"),
  [], {"value": 152, "tolerance": 0},
  p(r"\(P = \dfrac{dRT}{M}\) (Litre ATM unit system)",
    r"\(\dfrac{100}{760} = \dfrac{0.46\times0.082\times530}{M}\)",
    r"M = 151.93 g/mol \(\approx\) 152"))

q(22, "Thermodynamics",
  p(r"17.0 g of \(\mathrm{NH_3}\) completely vapourises at \(-33.42\)°C and 1 bar pressure and the enthalpy change in the process is 23.4 kJ \(\mathrm{mol^{-1}}\). The enthalpy change for the vapourisation of 85 g of \(\mathrm{NH_3}\) under the same conditions is __________ kJ."),
  [], {"value": 117, "tolerance": 0},
  p(r"\(\Delta H_{vap}\) of 17 g of \(\mathrm{NH_3}\) = 23.4 kJ",
    r"\(\Delta H_{vap}\) of 85 g of \(\mathrm{NH_3}\) = \(\dfrac{23.4}{17}\times 85\) = 23.4 \(\times\) 5 = 117 kJ"),
)

at(14)

q(23, "Solutions",
  p(r"1.2 mL of acetic acid is dissolved in water to make 2.0 L of solution. The depression in freezing point observed for this strength of acid is 0.0198°C. The percentage of dissociation of the acid is __________. (Nearest integer)",
    r"[Given : Density of acetic acid is 1.02 g \(\mathrm{mL^{-1}}\)",
    r"Molar mass of acetic acid is 60 g \(\mathrm{mol^{-1}}\)",
    r"\(K_f(\mathrm{H_2O}) = 1.85\) K kg \(\mathrm{mol^{-1}}\)]"),
  [], {"value": 5, "tolerance": 0},
  p(r"Mass of \(\mathrm{CH_3COOH}\) = dV = 1.02 \(\times\) 1.2 = 1.224 g",
    r"Molality of \(\mathrm{CH_3COOH}\) solution = \(\dfrac{1.224}{60\times2}\)",
    r"\(\Delta T_f = i K_f \times m\)",
    r"0.0198 = \(i \times 1.85\left(\dfrac{1.224}{60\times2}\right)\)",
    r"\(i\) = 1.0493",
    r"\(i = 1 + (n-1)\alpha\)",
    r"1.0493 = 1 + (2 \(-\) 1)\(\alpha\)",
    r"\(\alpha\) = 0.0493",
    r"\(\%\alpha\) = 4.93 \(\approx\) 5"),
)

q(24, "Electrochemistry",
  p(r"A dilute solution of sulphuric acid is electrolysed using a current of 0.10 A for 2 hours to produce hydrogen and oxygen gas. The total volume of gases produced at STP is __________ \(\mathrm{cm^3}\). (Nearest integer)",
    r"[Given : Faraday constant F = 96500 C \(\mathrm{mol^{-1}}\) at STP, molar volume of an ideal gas is 22.7 L \(\mathrm{mol^{-1}}\)]"),
  [], {"value": 127, "tolerance": 0},
  p(r"Charge = q = it = 0.1 \(\times\) 2 \(\times\) 60 \(\times\) 60 = 720 C",
    r"Anode : \(\mathrm{2H_2O(l) \longrightarrow O_2(g) + 4H^+ + 4e^-}\)",
    r"Cathode : \(\mathrm{[2H_2O(l) + 2e^- \longrightarrow H_2(g) + 2OH^-] \times 2}\)",
    r"Net : \(\mathrm{2H_2O(l) + 4e^- \longrightarrow 2H_2(g) + O_2}\)",
    "4F charge produced = 3 mole gas",
    r"\(\left(\dfrac{720}{96500}\right)\)F charge produced = \(\left(\dfrac{3}{4}\times\dfrac{720}{96500}\right)\) mole = \(\dfrac{3\times18}{9650}\) mole",
    r"Volume of gas (at NTP) = \(\dfrac{54}{9650}\times 22.7\) = 0.127 L = 127 mL"))

at(15)

q(25, "Chemical Kinetics",
  p(r"The activation energy of one of the reactions in a biochemical process is 532611 J \(\mathrm{mol^{-1}}\). When the temperature falls from 310 K to 300 K, the change in rate constant observed is \(k_{300} = x\times10^{-3}\,k_{310}\). The value of \(x\) is __________.",
    r"[Given : \(\ln 10 = 2.3\)",
    r"R = 8.3 J \(\mathrm{K^{-1}\ mol^{-1}}\)]"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\ln\left(\dfrac{K_{310}}{K_{300}}\right) = \dfrac{E_a}{R}\left(\dfrac{1}{300}-\dfrac{1}{310}\right)\)",
    r"\(= \dfrac{532611}{8.3}\left(\dfrac{10}{300\times310}\right) = 6.9\)",
    r"\(\ln\left(\dfrac{K_{310}}{K_{300}}\right) = 6.9 = 2.3\times3 = 3\ln(10)\)",
    r"\(\dfrac{K_{310}}{K_{300}} = 10^3\)",
    r"\(K_{300} = 1\times10^{-3}\,K_{310}\), so \(x\) = 1"))

q(26, "The d- and f-Block Elements",
  p(r"The number of terminal oxygen atoms present in the product B obtained from the following reaction is __________.",
    r"\(\mathrm{FeCr_2O_4 + Na_2CO_3 + O_2 \rightarrow A + Fe_2O_3 + CO_2}\)",
    r"\(\mathrm{A + H^+ \rightarrow B + H_2O + Na^+}\)"),
  [], {"value": 6, "tolerance": 0},
  p(r"A = \(\mathrm{Na_2CrO_4}\), B = \(\mathrm{Cr_2O_7^{2-}}\)",
    img(26, 15, (170, 950, 360, 1040), "dichromate ion: two CrO3 units joined through a bridging O; each Cr carries two double-bonded O atoms and one O- (six terminal oxygens in all)", level=215)))

q(27, "The d- and f-Block Elements",
  p(r"An acidified manganate solution undergoes disproportionation reaction. The spin-only magnetic moment value of the product having manganese in higher oxidation state is __________ B.M. (Nearest integer)"),
  [], {"value": 0, "tolerance": 0},
  p(r"\(\mathrm{3MnO_4^{2-} + 4H^+ \rightarrow 2MnO_4^- + MnO_2 + 2H_2O}\)",
    r"\(\mathrm{Mn^{7+}}\) = \(\mathrm{3d^0}\), unpaired electrons = 0",
    r"\(\mu\) (spin only) = 0"))

at(16)

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"Kjeldahl’s method was used for the estimation of nitrogen in an organic compound. The ammonia evolved from 0.55 g of the compound neutralised 12.5 mL of 1 M \(\mathrm{H_2SO_4}\) solution. The percentage of nitrogen in the compound is __________. (Nearest integer)"),
  [], {"value": 64, "tolerance": 0},
  p(r"Organic compound \(\rightarrow\) \(\mathrm{NH_3(g)}\)",
    r"\(\mathrm{2NH_3 + H_2SO_4 \rightarrow (NH_4)_2SO_4}\)",
    r"Eq. of \(\mathrm{NH_3}\) = eq. of \(\mathrm{H_2SO_4}\)",
    r"\(1\times n_{NH_3} = 2\times[1\times12.5]\times10^{-3}\)",
    r"\(n_{nitrogen} = 2\times12.5\times10^{-3}\)",
    r"\(W_{nitrogen} = [14\times2\times12.5]\times10^{-3}\) g = \(35\times10^{-2}\) g",
    r"% of nitrogen = \(\dfrac{35\times10^{-2}}{55\times10^{-2}}\times100\) = 63.636% \(\approx\) 64%"),
  note="The source prints the working as \"35 x 10^-12 / 55 x 10^-12\" and \"VF = 1, VF = 2\"; the exponents are typos for 10^-2 (35 x 10^-2 g over 0.55 g), and the value 63.636% is correct. Corrected.")

q(29, "Organic Chemistry: Some Basic Principles and Techniques",
  p("Observe structures of the following compounds",
    img(29, 16, (180, 680, 1060, 870), "five structures drawn left to right: (i) 2-chlorobutane, a four-carbon chain with Cl on the second carbon; (ii) glycine, H2N-CH2-COOH; (iii) alanine, CH3-CH(NH2)-COOH; (iv) styrene, a benzene ring with a vinyl group; (v) menthol, a cyclohexane ring with a methyl group, an isopropyl group and an OH group", level=215),
    "The total number of structures/compounds which possess asymmetric carbon atoms is __________."),
  [], {"value": 3, "tolerance": 0},
  p("Structure (i), (iii), (v) have asymmetric carbon."))

q(30, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"\(\mathrm{C_6H_{12}O_6 \xrightarrow{Zymase} A \xrightarrow[\Delta]{NaOI} B + CHI_3}\)",
    "The number of carbon atoms present in the product B is __________."),
  [], {"value": 1, "tolerance": 0},
  p(r"\(\mathrm{C_6H_{12}O_6 \xrightarrow{Zymase} C_2H_5OH \xrightarrow[H_3O^+]{I_2/OH^-} HCOOH + CHI_3}\)"))

paper.save()
