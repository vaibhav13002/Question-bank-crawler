"""28 Jun 2022 Shift 2, Chemistry (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-06-28-s2-che")
q, img, at = paper.q, paper.img, paper.at

L = 215

at(2)

q(1, "Some Basic Concepts of Chemistry",
  p(r"Compound A contains 8.7% Hydrogen, 74% Carbon and 17.3% Nitrogen. The molecular formula of the compound is,",
    "Given : Atomic masses of C, H and N are 12, 1 and 14 amu respectively.",
    r"The molar mass of the compound A is 162 g mol\(^{-1}\)."),
  opts(r"\(\mathrm{C_4H_6N_2}\)", r"\(\mathrm{C_2H_3N}\)", r"\(\mathrm{C_5H_7N}\)", r"\(\mathrm{C_{10}H_{14}N_2}\)"),
  ["D"],
  p(r"GMM of \(\mathrm{C_{10}H_{14}N_2}\) \(\Rightarrow\) 120 + 14 + 28 \(\Rightarrow\) 162"))

q(2, "Structure of Atom",
  p("Consider the following statements :",
    r"(A) The principal quantum number 'n' is a positive integer with values of 'n' = 1, 2, 3, ...",
    r"(B) The azimuthal quantum number 'l' for a given 'n' (principal quantum number) can have values as 'l' = 0, 1, 2, .... n",
    r"(C) Magnetic orbital quantum number 'm\(_l\)' for a particular 'l' (azimuthal quantum number) has (2l + 1) values.",
    r"(D) \(\pm\)1/2 are the two possible orientations of electron spin.",
    r"(E) For l = 5, there will be a total of 9 orbital",
    "Which of the above statements are <strong>correct</strong> ?"),
  opts("(A), (B) and (C)", "(A), (C), (D) and (E)", "(A), (C) and (D)", "(A), (B), (C) and (D)"),
  ["C"],
  p(r"Value of \(\ell\) for a given n\(^{th}\) orbit is equal to 0,1,2,... (n - 1)",
    r"For \(\ell\) = 5 total number of orbital is (2\(\ell\) + 1) = 11"))

at(3)

q(3, "Chemical Bonding and Molecular Structure",
  p(r"In the structure of \(\mathrm{SF_4}\), the lone pair of electrons on S is in."),
  opts(r"equatorial position and there are two lone pair - bond pair repulsions at 90\(^\circ\).",
       r"equatorial position and there are three lone pair - bond pair repulsions at 90\(^\circ\).",
       r"axial position and there are three lone pair - bond pair repulsion at 90\(^\circ\).",
       r"axial position and there are two lone pair - bond pair repulsion at 90\(^\circ\)."),
  ["A"],
  p(img(3, 3, (175, 410, 560, 560), "structure of SF4: sulfur with two fluorine atoms axial (one up, one down) and two equatorial, and the lone pair on sulfur in the equatorial plane", level=L),
    r"Lone pair at equatorial position with 2 lone pair - bond pair repulsion at 90\(^\circ\)"))

q(4, "Equilibrium",
  p(r"A student needs to prepare a buffer solution of propanoic acid and its sodium salt with pH 4.",
    r"The ratio of \(\frac{[\mathrm{CH_3CH_2COO^-}]}{[\mathrm{CH_3CH_2COOH}]}\) required to make buffer is ________.",
    r"Given : \(\mathrm{K_a(CH_3CH_2COOH) = 1.3 \times 10^{-5}}\)"),
  opts("0.03", "0.13", "0.23", "0.33"),
  ["B"],
  p(r"\(\mathrm{K_a (CH_3CH_2COOH) = 1.3 \times 10^{-5}}\)",
    r"\(\mathrm{pK_a = 5 - \log 1.3}\)",
    r"\(\mathrm{pH = pK_a + \log \frac{[CH_3CH_2COO^-]}{[CH_3CH_2COOH]}}\)",
    r"\(4 = 5 - \log 1.3 + \log \frac{[\mathrm{CH_3CH_2COO^-}]}{[\mathrm{CH_3CH_2COOH}]}\)",
    r"\(\log 1.3 - 1 = \log \frac{[\mathrm{CH_3CH_2COO^-}]}{[\mathrm{CH_3CH_2COOH}]}\)",
    r"\(0.114 - 1 = \log \frac{[\mathrm{CH_3CH_2COO^-}]}{[\mathrm{CH_3CH_2COOH}]}\)",
    r"\(\frac{[\mathrm{CH_3CH_2COO^-}]}{[\mathrm{CH_3CH_2COOH}]}\) = antilog (-0.886) = 0.3"),
  note="The last line of the printed solution says antilog(-0.886) = 0.3, but antilog(-0.886) is 0.13, which is the answer printed and option B. The source's \"0.3\" is a slip for 0.13; the answer is unaffected.")

at(4)

q(5, "Surface Chemistry",
  p(r"Match <strong>List - I</strong> with <strong>List - II</strong> :",
    "<strong>List - I</strong>", "(A) negatively charged sol", "(B) macromolecular colloid", "(C) positively charged sol", "(D) Cheese",
    "<strong>List - II</strong>", r"(I) \(\mathrm{Fe_2O_3 \cdot xH_2O}\)", "(II) CdS sol", "(III) Starch", "(IV) a gel",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (II), (B) - (III), (C) - (IV), (D) - (I)", "(A) - (II), (B) - (I), (C) - (III), (D) - (IV)",
       "(A) - (II), (B) - (III), (C) - (I), (D) - (IV)", "(A) - (I), (B) - (III), (C) - (II), (D) - (IV)"),
  ["C"],
  p(r"Positive colloid \(\Rightarrow\) \(\mathrm{Fe_2O_3 \cdot xH_2O}\)",
    r"Macro molecular colloid \(\Rightarrow\) Starch",
    r"Negative Colloid \(\Rightarrow\) CdS Sol",
    r"Gel \(\Rightarrow\) Cheese"),
  note="The solution says \"Position colloide\" for the first line, which is a typo for positive colloid (sol (C)).")

q(6, "Classification of Elements and Periodicity in Properties",
  p(r"Match <strong>List - I</strong> with <strong>List - II</strong> :",
    "<strong>List - I (Oxide)</strong>", r"(A) \(\mathrm{Cl_2O_7}\)", r"(B) \(\mathrm{Na_2O}\)", r"(C) \(\mathrm{Al_2O_3}\)", r"(D) \(\mathrm{N_2O}\)",
    "<strong>List - II (Nature)</strong>", "(I) Amphoteric", "(II) Basic", "(III) Neutral", "(IV) Acidic",
    "Choose the <strong>correct</strong> answer from the options given below :"),
  opts("(A) - (IV), (B) - (III), (C) - (I), (D) - (II)", "(A) - (IV), (B) - (II), (C) - (I), (D) - (III)",
       "(A) - (II), (B) - (IV), (C) - (III), (D) - (I)", "(A) - (I), (B) - (II), (C) - (III), (D) - (IV)"),
  ["B"],
  p(r"\(\mathrm{Cl_2O_7}\) - Acidic", r"\(\mathrm{Na_2O}\) - Basic", r"\(\mathrm{Al_2O_3}\) - Amphoteric", r"\(\mathrm{N_2O}\) - Neutral"))

at(5)

q(7, "General Principles and Processes of Isolation of Elements",
  p(r"In the metallurgical extraction of copper, following reaction is used :",
    r"\(\mathrm{FeO + SiO_2 \rightarrow FeSiO_3}\)",
    r"FeO and \(\mathrm{FeSiO_3}\) respectively are."),
  opts("gangue and flux.", "flux and slag.", "slag and flux.", "gangue and slag."),
  ["D"],
  p(r"\(\mathrm{FeO + SiO_2 \longrightarrow FeSiO_3}\)",
    r"FeO (gangue), \(\mathrm{SiO_2}\) (flux), \(\mathrm{FeSiO_3}\) (slag)"))

q(8, "Hydrogen",
  p(r"Hydrogen has three isotopes : protium (\(^1\mathrm{H}\)), deuterium (\(^2\mathrm{H}\) or D) and tritium (\(^3\mathrm{H}\) or T). They have nearly same chemical properties but different physical properties. They differ in"),
  opts("number of protons.", "atomic number.", "electronic configuration.", "atomic mass."),
  ["D"],
  p("Isotopes have same proton & electron but different in number of neutron and mass number."))

at(6)

q(9, "Classification of Elements and Periodicity in Properties",
  p("Among the following, basic oxide is :"),
  opts(r"\(\mathrm{SO_3}\)", r"\(\mathrm{SiO_2}\)", "CaO", r"\(\mathrm{Al_2O_3}\)"),
  ["C"],
  p(r"Acidic \(\Rightarrow\) \(\mathrm{SiO_2}\), \(\mathrm{SO_2}\)", r"Amphoteric \(\Rightarrow\) \(\mathrm{Al_2O_3}\)", r"Basic \(\Rightarrow\) CaO"))

q(10, "The p-Block Elements",
  p(r"Among the given oxides of nitrogen ; \(\mathrm{N_2O}\), \(\mathrm{N_2O_3}\), \(\mathrm{N_2O_4}\) and \(\mathrm{N_2O_5}\), the number of compound/(s) having N \(-\) N bond is :"),
  opts("1", "2", "3", "4"),
  ["C"],
  p(img(10, 6, (240, 830, 960, 1390), "structures of N2O (linear N-N-O, N-N 113 pm, N-O 119 pm), N2O4 (planar, O2N-NO2 with N-N 175 pm), N2O3 (planar, ON-NO2 with N-N 186 pm) and N2O5 (planar, O2N-O-NO2 with a bridging oxygen and no N-N bond), each with its resonance structures", level=L)))

at(7)

q(11, "The p-Block Elements",
  p("Which of the following oxoacids of sulphur contains \u201cS\u201d in two different oxidation states ?"),
  opts(r"\(\mathrm{H_2S_2O_3}\)", r"\(\mathrm{H_2S_2O_6}\)", r"\(\mathrm{H_2S_2O_7}\)", r"\(\mathrm{H_2S_2O_8}\)"),
  ["A"],
  p(img(11, 7, (165, 395, 900, 610), "structures with oxidation states of sulfur: H2S2O3 has one S at -2 and one at +6; H2S2O8 has both S at +6; H2S2O7 has both S at +6; H2S2O6 has both S at +5", level=L)))

q(12, "Environmental Chemistry",
  p("Correct statement about photo-chemical smog is :"),
  opts("It occurs in humid climate.", r"It is a mixture of smoke, fog and \(\mathrm{SO_2}\).", "It is reducing smog.",
       "It results from reaction of unsaturated hydrocarbons."),
  ["D"],
  p("It is fact."))

q(13, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct IUPAC name of the following compound is :",
    img(13, 7, (300, 1015, 680, 1175), "skeletal structure of a chain with an NO2 group on the first carbon bearing a methyl group, then a C=C double bond whose far carbon carries a methyl group, then a CH2, a ketone C=O and a terminal aldehyde CHO", level=L)),
  opts("4-methyl-2-nitro-5-oxohept-3-enal", "4-methyl-5-oxo-2-nitrohept-3-enal",
       "4-methyl-6-nitro-3-oxohept-4-enal", "6-formyl-4-methyl-2-nitrohex-3-enal"),
  ["C"],
  p(img(13, 8, (170, 150, 400, 228), "the chain numbered from the aldehyde carbon C1, C2 (CH2), C3 (ketone), C4=C5 double bond, C6 bearing the NO2 group, C7 the terminal methyl", level=L)))

at(8)

q(14, "Alcohols, Phenols and Ethers",
  p(r"The major product (P) of the given reaction is",
    r"(where, Me is \(-\mathrm{CH_3}\))",
    img(14, 8, (240, 360, 710, 520), "a cyclohexanol ring with OH on one ring carbon, two methyl groups on the adjacent ring carbon and one more methyl on the ring carbon two positions away, treated with H+ to give the major product P", level=L)),
  opts(img(14, 8, (190, 530, 430, 690), "cyclohexene ring with a double bond next to a gem-dimethyl carbon and one more methyl on the ring", level=L),
       img(14, 8, (190, 695, 430, 830), "cyclohexene ring with the double bond away from the gem-dimethyl pattern, a methyl on the double-bond carbon and a methyl on the ring", level=L),
       img(14, 8, (190, 840, 430, 975), "tetrasubstituted cyclohexene: a double bond between two ring carbons each bearing a methyl group, with one more methyl on the ring", level=L),
       img(14, 8, (190, 985, 440, 1120), "cyclohexane ring with an exocyclic =CH2 group, a methyl on the neighbouring ring carbon and one more methyl on the ring", level=L)),
  ["C"],
  p(img(14, 9, (170, 123, 520, 390), "mechanism: protonation of the OH and loss of water gives a tertiary carbocation next to the gem-dimethyl carbon; a methyl shift gives a more stable tertiary carbocation; loss of H+ gives the tetrasubstituted alkene", level=L)))

at(9)

q(15, "Haloalkanes and Haloarenes",
  p(r"A \(\xrightarrow[\text{(iii) } \mathrm{H_2O/H^+}]{\text{(i) } \mathrm{Cl_2},\ \Delta \text{ (ii) } \mathrm{CN^-}}\) 4-Bromophenyl acetic acid.",
    "In the above reaction 'A' is"),
  opts(img(15, 9, (205, 615, 420, 820), "bromobenzene ring with an ethyl group (CH2CH3) para to the Br", level=L),
       img(15, 9, (205, 825, 420, 980), "bromobenzene", level=L),
       img(15, 9, (205, 985, 460, 1100), "4-bromotoluene: a benzene ring with CH3 and Br para to each other", level=L),
       img(15, 9, (205, 1105, 470, 1225), "4-bromostyrene: a benzene ring with a CH=CH2 group and Br para to each other", level=L)),
  ["C"],
  p(img(15, 10, (170, 118, 930, 365), "4-bromotoluene with Cl2/heat gives 4-bromobenzyl chloride; CN- gives 4-bromobenzyl cyanide (CH2-C≡N); H2O/H+ hydrolyses it to 4-bromophenylacetic acid", level=L)))

at(10)

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  p(r"Isobutyraldehyde on reaction with formaldehyde and \(\mathrm{K_2CO_3}\) gives compound 'A'. Compound 'A' reacts with KCN and yields compound 'B', which on hydrolysis gives a stable compound 'C'. The compound 'C' is"),
  opts(img(16, 10, (190, 520, 500, 660), "open-chain hydroxy acid HO-CH2-C(CH3)(CH3OH)-CH-COOH as printed: a central carbon bearing CH3 above, CH3OH below, HOCH2 on the left and CH-COOH on the right", level=L),
       img(16, 10, (190, 670, 550, 760), "open-chain hydroxy acid HO-CH2CH2-CH(CH3)-CH(OH)-COOH", level=L),
       img(16, 10, (190, 770, 380, 945), "five-membered lactone ring (gamma-butyrolactone) with C=O, ring O, a gem-dimethyl carbon and an OH on the carbon next to the C=O", level=L),
       img(16, 10, (190, 950, 380, 1115), "five-membered lactone ring with C=O and a gem-dimethyl carbon next to the C=O, and an OH on the ring carbon beside the ring CH2", level=L)),
  ["C"],
  p(img(16, 10, (170, 1150, 1110, 1340), "isobutyraldehyde (P) plus formaldehyde (Q) with aq. K2CO3 (cross aldol) gives the hydroxy aldehyde (R), (CH3)2C(CH2OH)CHO; HCN gives the cyanohydrin (S), (CH3)2C(CH2OH)CH(OH)CN", level=L),
    img(16, 11, (240, 118, 1030, 285), "hydrolysis with H3O+/heat converts the cyanohydrin to the hydroxy acid (CH3)2C(CH2OH)CH(OH)COOH, which undergoes intramolecular esterification to the five-membered lactone", level=L)))

at(11)

q(17, "Amines",
  p("With respect to the following reaction, consider the given statements :",
    img(17, 11, (250, 360, 720, 470), "aniline treated with HNO3 and H2SO4 at 288 K gives products", level=L),
    "(A) o-Nitroaniline and p-nitroaniline are the predominant products.",
    "(B) p-Nitroaniline and m-nitroaniline are the predominant products.",
    r"(C) \(\mathrm{HNO_3}\) acts as an acid.",
    r"(D) \(\mathrm{H_2SO_4}\) acts as an acid.",
    "Choose the <strong>correct</strong> option."),
  opts("(A) and (C) are correct statements.", "(A) and (D) are correct statements.",
       "(B) and (D) are correct statements.", "(B) and (C) are correct statements."),
  ["C"],
  p(img(17, 11, (170, 935, 720, 1252), "aniline with HNO3/H2SO4 gives p-nitroaniline 51%, m-nitroaniline 47% and o-nitroaniline 2%; H2SO4 is a strong acid, so aniline is protonated to the anilinium hydrogen sulfate, C6H5NH3+ HSO4-", level=L)),
  note="The solution writes the reagent as H2SO3 in its scheme, which is a typo for H2SO4.")

at(12)

q(18, "Polymers",
  p("Given below are two statements, one is <strong>Assertion (A)</strong> and other is <strong>Reason (R)</strong>.",
    "<strong>Assertion (A)</strong> : Natural rubber is a linear polymer of isoprene called <em>cis</em>-polyisoprene with elastic properties .",
    "<strong>Reason (R)</strong> : The <em>cis</em>-polyisoprene molecules consist of various chains held together by strong polar interactions with coiled structure.",
    "In the light of the above statements, choose the <strong>correct</strong> one from the options given below :"),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A).",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A).",
       "(A) is true but (R) is false.", "(A) is false but (R) is true."),
  ["C"],
  p("<strong>Natural rubber</strong>",
    "Natural rubber is a polymer of isoprene, and obtained from natural source-latex tree. In natural rubber, isoprene units are joined together in head-to-tail fashion and all double bonds in the polymer chain have cis configurations as shown in the given figure.",
    img(18, 12, (350, 685, 950, 830), "cis-1,4-polyisoprene (natural rubber): repeating units in which each C(CH3)=CH double bond has the CH3 and the chain CH2 on the same side, joined through CH2-CH2 links", level=L),
    "<strong>Cis-1,4-polyisoprene (Natural rubber)</strong>",
    "The polymer contains cis repeating units and has a molecular weight ranging from 100,000 upto 1,000,000.",
    "The cis arrangement of the double bonds in natural rubber prevents the rubber molecules from fitting into an ordered structure. Thus, rubber is an amorphous polymer. Because of the random coiling of its polymer chains, rubber stretches easily. When strectched, the rubber molecules are forced into a higher energy state. when the tension is released, rubber snaps back to its original random coiled state but it is nonpolar therefore statement-II is incorrect."))

q(19, "Biomolecules",
  p(r"When sugar 'X' is boiled with dilute \(\mathrm{H_2SO_4}\) in alcoholic solution, two isomers 'A' and 'B' are formed. 'A' on oxidation with \(\mathrm{HNO_3}\) yields saccharic acid where as 'B' is laevorotatory. The compound 'X' is :"),
  opts("Maltose", "Sucrose", "Lactose", "Starch"),
  ["B"],
  p(img(19, 13, (180, 170, 760, 665), "sucrose (X) with H3O+ gives A and B (B is laevorotatory); A with HNO3 gives saccharic acid. C12H22O11 + H2O with HCl gives C6H12O6 D-glucose ([alpha] = +52.7, A) and C6H12O6 D-fructose ([alpha] = -92.2, B), X has [alpha] = +66.6. The Fischer projection of D-glucose is oxidised by HNO3 to saccharic acid with COOH at both ends", level=L)))

at(13)

q(20, "Chemistry in Everyday Life",
  p("The drug tegamet is :"),
  opts(img(20, 13, (195, 720, 420, 815), "histamine: an imidazole ring with a CH2CH2NH2 side chain", level=L),
       img(20, 13, (195, 820, 600, 915), "ranitidine: a furan ring with a dimethylaminomethyl group, a CH2-S-CH2CH2-NH chain and a C(CH-NO2)NHMe end group", level=L),
       img(20, 13, (195, 920, 600, 1020), "cimetidine: an imidazole ring with a methyl group, a CH2-S-CH2CH2-NH chain and a guanidine end group carrying N-CN and NHCH3", level=L),
       img(20, 13, (195, 1030, 610, 1210), "terfenadine: a piperidine ring with a C(OH)Ph2 group, a butyl chain bearing OH, ending in a tert-butylphenyl group", level=L)),
  ["C"],
  p(img(20, 13, (198, 1255, 560, 1365), "cimetidine: an imidazole ring with a methyl group, a CH2-S-CH2CH2-NH chain and a guanidine end group carrying N-CN and NHCH3", level=L)))

at(14)

q(21, "States of Matter",
  p(r"100 g of an ideal gas is kept in a cylinder of 416 L volume at 27\(^\circ\)C under 1.5 bar pressure. The molar mass of the gas is ________ g mol\(^{-1}\). (Nearest integer)",
    r"(Given : R = 0.083 L bar K\(^{-1}\) mol\(^{-1}\))"),
  [], {"value": 4, "tolerance": 0},
  p("PV = nRT",
    r"\(1.5 \times 416 = \frac{100}{\mathrm{M.wt}} \times 0.083 \times 300\)",
    r"M.Wt. = 3.99 = 4 g/mole"))

q(22, "Thermodynamics",
  p(r"For combustion of one mole of magnesium in an open container at 300 K and 1 bar pressure, \(\Delta_C H^{\ominus} = -601.70\) kJ mol\(^{-1}\), the magnitude of change in internal energy for the reaction is ________ kJ. (Nearest integer)",
    r"(Given : R = 8.3 J K\(^{-1}\) mol\(^{-1}\))"),
  [], {"value": 600, "tolerance": 0},
  p(r"\(\mathrm{Mg(s) + \frac{1}{2}O_2(g) \longrightarrow MgO(s)}\)  \(\Delta H_c^{\circ} = -601.70\) kJ/mole",
    r"\(\Delta H^{\circ} = \Delta U + \Delta n_g RT\)",
    r"\(-601.70 = \Delta U + \left[\left(-\frac{1}{2}\right) \times 8.3 \times 300\right] \times 10^{-3}\)",
    r"\(-601.7 = \Delta U - 1.245\)",
    r"\(\Delta U = -599.455\) kJ",
    r"\(|\Delta U| = 599.455\) kJ \(\approx\) 600"))

q(23, "Solutions",
  p(r"2.5 g of protein containing only glycine (\(\mathrm{C_2H_5NO_2}\)) is dissolved in water to make 500 mL of solution. The osmotic pressure of this solution at 300 K is found to be \(5.03 \times 10^{-3}\) bar. The total number of glycine units present in the protein is ________ .",
    r"(Given : R = 0.083 L bar K\(^{-1}\) mol\(^{-1}\))"),
  [], {"value": 330, "tolerance": 0},
  p(r"\(p = CRT\)",
    r"\(5.03 \times 10^{-3} = \left[\frac{2.5 \times 1000}{\mathrm{M.wt} \times 500}\right] \times 0.083 \times 300\)",
    r"M.wt. = \(24.752 \times 10^3\) gram = 24752 gram",
    r"Molar mass of glycine(\(\mathrm{NH_2CH_2COOH}\)) = 75 g/Mol.",
    r"No of glycine unit in protein = \(\frac{24752}{75}\) = 330"))

at(15)

q(24, "Electrochemistry",
  p(r"For the given reactions",
    r"\(\mathrm{Sn^{2+} + 2e^- \rightarrow Sn}\)",
    r"\(\mathrm{Sn^{4+} + 4e^- \rightarrow Sn}\)",
    r"the electrode potentials are ; \(E^{\circ}_{\mathrm{Sn^{2+}/Sn}} = -0.140\) V and \(E^{\circ}_{\mathrm{Sn^{4+}/Sn}} = 0.010\) V. The magnitude of standard electrode potential for \(\mathrm{Sn^{4+}/Sn^{2+}}\) i.e. \(E^{\circ}_{\mathrm{Sn^{4+}/Sn^{2+}}}\) is ________ \(\times 10^{-2}\) V.",
    "(Nearest integer)"),
  [], {"value": 16, "tolerance": 0},
  p(r"(i) \(\mathrm{Sn^{2+} + 2e^- \longrightarrow Sn}\)  \(E_1^0 = -0.14\) V",
    r"\(\Delta G_1^0 = -2F(-0.14)\)",
    r"(ii) \(\mathrm{Sn^{4+} + 4e^- \longrightarrow Sn}\)  \(E_2^0 = +0.010\) V",
    r"\(\Delta G_2^0 = -4F(+0.010)\)",
    r"Target  \(\mathrm{Sn^{4+} + 2e^- \longrightarrow Sn^{2+}}\)  \(E_3^0 = ?\)",
    r"\(\Delta G_3^0 = -2F[E_3^0]\)",
    r"Target Eq. = Eq. ii \(-\) Eq. i",
    r"\(-2F(E_3^0) = -4F(0.010) - (-2F(-0.14))\)",
    r"\(E_3^0 = \frac{4 \times 0.010 + 2 \times 0.14}{2} = 0.16\) V = \(16 \times 10^{-2}\) V"))

q(25, "Chemical Kinetics",
  p(r"A radioactive element has a half life of 200 days. The percentage of original activity remaining after 83 days is ________ . (Nearest integer)",
    r"(Given : antilog 0.125 = 1.333,",
    r"antilog 0.693 = 4.93)"),
  [], {"value": 75, "tolerance": 0},
  p(r"Activity = \(-\frac{d}{dt}[N] = \lambda [N]\)",
    r"% activity remaining after 83 day",
    r"\(\left(\frac{N}{N_0}\right)100 = e^{-\lambda t} = \left[e^{-\frac{\ell n 2}{200} \times 83}\right] 100\)",
    r"\(\left(\frac{N}{N_0}\right)100 = \left[e^{-0.287}\right] \times 100 = 75\)"))

at(16)

q(26, "Coordination Compounds",
  p(r"\([\mathrm{Fe(CN)_6}]^{4-}\)", r"\([\mathrm{Fe(CN)_6}]^{3-}\)", r"\([\mathrm{Ti(CN)_6}]^{3-}\)",
    r"\([\mathrm{Ni(CN)_4}]^{2-}\)", r"\([\mathrm{Co(CN)_6}]^{3-}\)",
    "Among the given complexes, number of paramagnetic complexes is ________ ."),
  [], {"value": 2, "tolerance": 0},
  p("<strong>Complex, Electronic configuration, Unpaired electron</strong>",
    r"\([\mathrm{Fe(CN)_6}]^{3-}\): \(\mathrm{Fe^{3+}} \Rightarrow 3d^5 \Rightarrow t_{2g}^{2,2,1}, e^{0,0}\); 1",
    r"\([\mathrm{Fe(CN)_6}]^{4-}\): \(\mathrm{Fe^{2+}} \Rightarrow 3d^6 \Rightarrow t_{2g}^{2,2,2}, e^{0,0}\); 0",
    r"\([\mathrm{Ti(CN)_6}]^{3-}\): \(\mathrm{Ti^{3+}} \Rightarrow 3d^1 \Rightarrow t_{2g}^{1,0,0}, e^{0,0}\); 1",
    r"\([\mathrm{Co(CN)_6}]^{3-}\): \(\mathrm{Co^{3+}} \Rightarrow 3d^6 \Rightarrow t_{2g}^{2,2,2}, e^{0,0}\); 0",
    r"\([\mathrm{Ni(CN)_4}]^{2-}\): \(\mathrm{Ni^{2+}} \Rightarrow 3d^8\), square planar (\(dsp^2\)), all eight d electrons paired; 0",
    r"Paramagnetic: \([\mathrm{Fe(CN)_6}]^{3-}\) and \([\mathrm{Ti(CN)_6}]^{3-}\), so the number is 2."),
  key="Verified on review (printed key: 2)",
  note="The printed table had [Ni(CN)6]4- (2 unpaired electrons) instead of the question's [Ni(CN)4]2-, which is square planar and diamagnetic; that row has been corrected. Only [Fe(CN)6]3- and [Ti(CN)6]3- are paramagnetic, so the answer is 2 as keyed.")

q(27, "Coordination Compounds",
  p(r"(a) \(\mathrm{CoCl_3 \cdot 4NH_3}\), (b) \(\mathrm{CoCl_3 \cdot 5NH_3}\), (c) \(\mathrm{CoCl_3 \cdot 6NH_3}\) and (d) \(\mathrm{CoCl(NO_3)_2 \cdot 5NH_3}\).",
    "Number of complex(es) which will exist in <em>cis-trans</em> form is/are ________."),
  [], {"value": 1, "tolerance": 0},
  p(r"(i) \(\mathrm{CoCl_3 \cdot 4NH_3} \Rightarrow [\mathrm{Co(NH_3)_4Cl_2}]\mathrm{Cl}\)",
    r"(ii) \(\mathrm{CoCl_3 \cdot 5NH_3} \Rightarrow [\mathrm{Co(NH_3)_5Cl}]\mathrm{Cl_2}\)",
    r"(iii) \(\mathrm{CoCl_3 \cdot 6NH_3} \Rightarrow [\mathrm{Co(NH_3)_6}]\mathrm{Cl_3}\)",
    r"(iv) \(\mathrm{CoCl(NO_3)_2 \cdot 5NH_3} \Rightarrow [\mathrm{Co(NH_3)_5Cl}](\mathrm{NO_3})_2\)"))

q(28, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The complete combustion of 0.492 g of an organic compound containing 'C', 'H' and 'O' gives 0.793g of \(\mathrm{CO_2}\) and 0.442 g of \(\mathrm{H_2O}\). The percentage of oxygen composition in the organic compound is ________ . (nearest integer)"),
  [], {"value": 46, "tolerance": 0},
  p(r"Organic compound + \(\mathrm{O_2 \longrightarrow CO_2(g) + H_2O}\)",
    r"[Containing C, H, O]  0.793 gram  0.442 gram",
    "0.492 gram",
    r"\(W_C = \left[\frac{0.792}{44}\right] 12 = 0.216\) gram",
    r"\(W_H = \left[\frac{0.442}{48}\right] 2 = 0.0491\)",
    r"\(W_o = [0.492 - 0.2651] = 0.2269\)",
    r"% of O = \(\frac{0.2249}{0.492} \times 100 = 46.11 \approx 46\)"),
  note="The printed working has small slips (0.792 for 0.793 g of CO2, 48 for the molar mass of water, which is 18, and 0.2249 for 0.2269); with the correct values the oxygen is about 46%, as in the printed answer.")

at(17)

q(29, "Hydrocarbons",
  p("The major product of the following reaction contains ________ bromine atom(s).",
    img(29, 17, (250, 290, 720, 460), "a benzofuran ring system bearing at the 4-position a C(=CH2)-CH2CH3 group (an alkene with an ethyl group), treated with Br2 and light (hν) to give the major product", level=L)),
  [], {"value": 1, "tolerance": 0},
  p(img(29, 17, (170, 505, 480, 670), "allylic bromination: with Br2/hν the bromine replaces a hydrogen on the CH2 carbon of the ethyl group next to the C=CH2 double bond, giving a CH(Br)CH3 group", level=L)))

q(30, "Redox Reactions",
  p(r"0.01 M \(\mathrm{KMnO_4}\) solution was added to 20.0 mL of 0.05 M Mohr's salt solution through a burette. The initial reading of 50 mL burette is zero. The volume of \(\mathrm{KMnO_4}\) solution left in the burette after the end point is ________ mL. (nearest integer)"),
  [], {"value": 30, "tolerance": 0},
  p(r"\(\mathrm{Fe^{2+} + MnO_4^- \longrightarrow Fe^{3+} + Mn^{2+}}\)",
    r"vf = 1   vf = 5",
    r"Mili eq. of mohar's salt = milli eq. of \(\mathrm{KMnO_4}\)",
    r"\(1 \times [0.05 \times 20] = 5[0.01 \times V_{ml}]\)",
    r"Volume of \(\mathrm{KMnO_4}\) left = 30 ml")) 

paper.save()
