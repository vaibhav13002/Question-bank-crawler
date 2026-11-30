"""10 Apr 2019 Shift 1, Chemistry (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-10-s1-che")
q, img, at = paper.q, paper.img, paper.at

HAL = "Haloalkanes and Haloarenes"
COORD = "Coordination Compounds"
PHENOL = "Alcohols, Phenols and Ethers"
ALD = "Aldehydes, Ketones and Carboxylic Acids"
PB = "The p-Block Elements"
GOC = "Organic Chemistry: Some Basic Principles and Techniques"

at(14)

q(1, HAL,
  p(r"Increasing rate of \(\mathrm{S_N1}\) reaction in the following compounds is :",
    img(1, 14, (170, 450, 1085, 575),
        "Four compounds A to D, each a benzene ring carrying a CH(I)CH3 side chain: (A) plain benzene ring; (B) with an OMe group at the meta position; (C) with an H3C group at the para position; (D) with an H3CO group at the para position")),
  opts(r"(B) &lt; (A) &lt; (D) &lt; (C)", r"(A) &lt; (B) &lt; (C) &lt; (D)",
       r"(A) &lt; (B) &lt; (D) &lt; (C)", r"(B) &lt; (A) &lt; (C) &lt; (D)"),
  ["D"],
  p(r"Rate of \(\mathrm{S_N1}\) reaction \(\propto\) stability of \(\mathrm{C^{\oplus}}\) (I.m. = intermediate)"))

q(2, "Biomolecules",
  p("Amylopectin is compound of :"),
  opts(r"\(\alpha\)-D-glucose, \(\mathrm{C_1 - C_4}\) and \(\mathrm{C_1 - C_6}\) linkages",
       r"\(\beta\)-D-glucose, \(\mathrm{C_1 - C_4}\) and \(\mathrm{C_1 - C_6}\) linkages",
       r"\(\beta\)-D-glucose, \(\mathrm{C_1 - C_4}\) and \(\mathrm{C_2 - C_6}\) linkages",
       r"\(\alpha\)-D-glucose, \(\mathrm{C_1 - C_4}\) and \(\mathrm{C_1 - C_6}\) linkages"),
  ["A"],
  p(img(2, 14, (330, 940, 900, 1270),
        "Structure of amylopectin: chains of glucose rings joined by alpha(1 to 4) links, with a branch from carbon 6 of one ring joined to carbon 1 of a ring of the next chain by an alpha(1 to 6) link")),
  note="Options (1) and (4) print the same text.")

q(3, "Amines",
  p(r"Ethylamine (\(\mathrm{C_2H_5NH_2}\)) can be obtained from N-ethylphatalimide on treatment with :"),
  opts(r"\(\mathrm{CaH_2}\)", r"\(\mathrm{H_2O}\)", r"\(\mathrm{NaBH_4}\)", r"\(\mathrm{NH_2NH_2}\)"),
  ["D"],
  p("It is the final step of Galbriel phatalimide synthesis reaction",
    img(3, 15, (320, 135, 900, 295),
        "N-ethylphthalimide (benzene ring fused to a five-membered ring with two C=O groups and N-C2H5) reacting with H3O+ to give phthalic acid (benzene ring with two COOH groups) plus C2H5-NH2 as the product")),
  note="The printed solution shows hydrolysis with H3O+ in the scheme, while the answer option is hydrazine (the usual reagent for this step); the answer is kept as printed.")

at(15)

q(4, "Classification of Elements and Periodicity in Properties",
  p("The isoelectronic set of ions is :"),
  opts(r"\(\mathrm{F^-, Li^+, Na^+}\) and \(\mathrm{Mg^{2+}}\)", r"\(\mathrm{Li^+, Na^+, O^{2-}}\) and \(\mathrm{F^-}\)",
       r"\(\mathrm{N^{3-}, O^{2-}, F^-}\) and \(\mathrm{Na^+}\)", r"\(\mathrm{N^{3-}, Li^+, Mg^{2+}}\) and \(\mathrm{O^{2-}}\)"),
  ["C"],
  p("In this we have to choose isoelectronic set of ions",
    "Isoelectronic species are those which have same no. of electron in total.",
    "So option 3 : is correct."))

q(5, "Environmental Chemistry",
  p("The regions of the atmosphere, where clouds form and where we live, respectively, are :"),
  opts("Stratosphere and Stratosphere", "Stratosphere and Troposphere", "Troposphere and Stratosphere",
       "Troposphere and Troposphere"),
  ["D"],
  p("From Theory"))

q(6, "The d- and f-Block Elements",
  p(r"Consider the hydrated ions of \(\mathrm{Ti^{2+}}\), \(\mathrm{V^{2+}}\), \(\mathrm{Ti^{3+}}\), and \(\mathrm{Sc^{3+}}\). The correct order of their spin-only magnetic moments is :"),
  opts(r"\(\mathrm{Sc^{3+} \lt Ti^{3+} \lt V^{2+} \lt Ti^{2+}}\)", r"\(\mathrm{Sc^{3+} \lt Ti^{3+} \lt Ti^{2+} \lt V^{2+}}\)",
       r"\(\mathrm{Ti^{3+} \lt Ti^{2+} \lt Sc^{3+} \lt V^{2+}}\)", r"\(\mathrm{V^{2+} \lt Ti^{2+} \lt Ti^{3+} \lt Sc^{3+}}\)"),
  ["B"],
  p("As we know that",
    r"\(\mu = \sqrt{n(n+2)}\)",
    "where n = no. of impaired electrons i.e. greater the no. of impaired electron more will be the spin-only magnetic moments.",
    r"\(\mathrm{Ti^{2+}} = 3d^2\) \(\therefore\) n = 2",
    r"\(\mathrm{Ti^{3+}} = 3d^1\) \(\therefore\) n = 1",
    r"\(\mathrm{V^{2+}} = 3d^3\) \(\therefore\) n = 3",
    r"\(\mathrm{Sc^{3+}} = 3d^0\) \(\therefore\) n = 0",
    "The correct order of spin only magnetic moments is",
    r"\(\mathrm{V^{2+} \gt Ti^{2+} \gt Ti^{3+} \gt Sc^{3+}}\)",
    "So option 2 is correct."))

q(7, "Electrochemistry",
  p("Consider the statements S1 and S2",
    "S1 : Conductivity always increases with decrease in the concentration of electrolyte.",
    "S2 : Molar conductivity always increases with decrease in the concentration of electrolyte.",
    "The correct option among the following is :"),
  opts("Both S1 and S2 are wrong", "S1 is correct and S2 is wrong", "Both S1 and S2 are correct",
       "S1 is wrong and S2 is correct"),
  ["D"],
  p("We know that",
    r"\(\lambda_m = \frac{k}{c}\)",
    "Here \\(\\lambda_m\\) = molar conductivity, k = conductivity, c = concentration",
    "We the increase in the concentration conductivity always increase the molar conduction always increases with the decrease in the concentration",
    "So option 4 is correct"))

at(16)

q(8, "States of Matter",
  p("Consider the following table :",
    r"<table><tr><td>Gas</td><td>\(a/(\mathrm{k\,Pa\,dm^6\,mol^{-1}})\)</td><td>\(b/(\mathrm{dm^3\,mol^{-1}})\)</td></tr>"
    r"<tr><td>A</td><td>642.32</td><td>0.05196</td></tr>"
    r"<tr><td>B</td><td>155.21</td><td>0.04136</td></tr>"
    r"<tr><td>C</td><td>431.91</td><td>0.05196</td></tr>"
    r"<tr><td>D</td><td>155.21</td><td>0.4382</td></tr></table>",
    "a and b are vander Waals constants. The correct statement about the gases is :"),
  opts("Gas C will occupy more volume than gas A; gas B will be more compressible than gas D",
       "Gas C will occupy lesser volume than gas A; gas B will be more compressible than gas D",
       "Gas C will occupy lesser volume than gas A; gas B will be lesser compressible than gas D",
       "Gas C will occupy more volume than gas A; gas B will be lesser compressible than gas D"),
  ["A"],
  None,
  note="The printed solution is only an opening bracket, so no solution is given. The unit printed for a is k Pa dm^6 mol^-1 in the source; it is typed here as mol^-1.")

q(9, ALD,
  p("Major products of the following reaction are :",
    img(9, 16, (180, 777, 500, 846),
        "Benzaldehyde (benzene ring with CHO) plus HCHO, with reagents (i) 50 % NaOH then (ii) H3O+ above and below the arrow")),
  opts(img(9, 16, (218, 848, 470, 925), "CH3OH and benzoic acid (benzene ring with COOH)"),
       img(9, 16, (620, 845, 905, 925), "HCOOH and benzyl alcohol (benzene ring with CH2OH)"),
       r"\(\mathrm{CH_3OH}\) and \(\mathrm{HCO_2H}\)",
       img(9, 16, (641, 926, 950, 1000), "Benzyl alcohol (benzene ring with CH2OH) and benzoic acid (benzene ring with COOH)")),
  ["B"],
  p("It is eg. of cross cannizaro reaction",
    img(9, 16, (180, 1045, 745, 1395),
        "Mechanism: HO(-) attacks the carbon of HCHO to give H-CH(OH)-O(-); this transfers hydride (rate determining step) to the carbon of benzaldehyde, giving HCOOH and the benzyl alkoxide C6H5CH2-O(-); proton transfer gives C6H5CH2OH and HCOONa")))

at(17)

q(10, "Amines",
  p("The major product of the following reaction is :",
    img(10, 17, (190, 140, 545, 220),
        "CH3-CH(OH)-CH2-CH2-NH2 reacting with ethyl formate (1 equiv.) and triethylamine")),
  opts(img(10, 17, (185, 225, 400, 292), "CH3-CH(OH)-CH=CH2"),
       r"\(\mathrm{CH_3CH{=}CH{-}CH_2NH_2}\)",
       img(10, 17, (185, 300, 400, 420), "CH3-CH(O-CHO)-CH2-CH2-NH2, a formate ester: the oxygen carries a CH=O group"),
       img(10, 17, (620, 350, 860, 420), "CH3-CH(OH)-CH2-CH2-NH-CHO")),
  ["D"],
  p(r"It is eg. of \(\mathrm{S_N2}\) Th- reaction",
    img(10, 17, (180, 490, 560, 760),
        "The amine nitrogen of CH3-CH(OH)-CH2-CH2-NH2 attacks the carbonyl carbon of H-CO-OC2H5; loss of C2H5O(-) with (C2H5)3N gives CH3-CH(OH)-CH2-CH2-NH-CHO")))

q(11, PB,
  p("The correct order of catenation is :"),
  opts(r"\(\mathrm{C \gt Sn \gt Si \approx Ge}\)", r"\(\mathrm{Si \gt Sn \gt C \gt Ge}\)",
       r"\(\mathrm{C \gt Si \gt Ge \approx Sn}\)", r"\(\mathrm{Ge \gt Sn \gt Si \gt C}\)"),
  ["C"],
  p("in this order of catenation is asked. catenation is a self-linking property here and for group 14 : self -linking is through covalent bonding.",
    r"\(\mathrm{C \gt Si \gt Ge \approx Sn}\)",
    "in ethene is 2p-2p ouerlapping further 3p-3p, 4p - 4p and soon and the extent of overlapping is more in 2p-2p &gt; 3p-3p &gt;. 4p-4p \\(\\approx\\) 5p-5p."))

q(12, "Chemical Kinetics",
  p(r"A bacterial infection in an internal wound grows as \(N'(t) = N_0\,\exp(t)\), where the time t is in hours. A does of antibiotic, taken orally, needs 1 hour to reach the wound. Once it reaches there, the bacterial population goes down as \(\frac{dN}{dt} = -5N^2\). What will be the plot of \(\frac{N_0}{N}\) vs. t after 1 hour ?"),
  opts(img(12, 17, (185, 1215, 395, 1380), "Graph of N0/N against t(h): a straight line rising from a point above the origin on the vertical axis"),
       img(12, 17, (400, 1215, 610, 1380), "Graph of N0/N against t(h): a curve that starts on the vertical axis, falls to a minimum and then rises"),
       img(12, 17, (615, 1215, 825, 1380), "Graph of N0/N against t(h): a straight line falling from the vertical axis"),
       img(12, 17, (830, 1215, 1040, 1380), "Graph of N0/N against t(h): a gently rising line that then turns up steeply")),
  ["A"],
  p("Initially",
    r"\(N \gt N_0\)",
    r"and N'' is increasing through first -order kinetics. So \(\frac{N_0}{N}\) in initial time decrease.",
    img(12, 18, (500, 255, 705, 425),
        "Graph of N0/N against t(h): a curve that starts on the vertical axis, falls to a minimum, then rises"),
    r"But after 1 hour the value of N decrease with a faster rate. So \(\frac{N_0}{N}\) will increase.",
    r"After 1 hour, \(\frac{dN}{dt} = -5N^2\) integrates to \(\frac{1}{N} = \frac{1}{N_1} + 5(t - 1)\), so \(\frac{N_0}{N} = \frac{N_0}{N_1} + 5N_0(t - 1)\): a straight line with positive slope and positive intercept, as in option 1 (the curve above is the plot from t = 0)."),
  key="Verified on review (printed key: option 1)",
  note="After the antibiotic arrives, dN/dt = -5N^2 gives N0/N = N0/N1 + 5N0(t - 1), a straight rising line with positive intercept, option 1 (the printed key). The printed working drew the whole curve from t = 0 (falling, then rising, like option 2); a line deriving the linear plot after 1 hour is added.")

at(18)

q(13, "Equilibrium",
  p("Consider the following statements",
    r"(a) The pH of a mixture containing 400 mL of 0.1 M \(\mathrm{H_2SO_4}\) and 400 mL of 0.1 M NaOH will be approximately 1.3",
    "(b) Ionic product of water is temperature dependent.",
    r"(c) A monobasic acid with \(K_a = 10^{-5}\) has pH = 5. The degree of dissociation of this acid is 50 %.",
    "(d) The Le Chatelier's principle is not applicable to common-ion effect.",
    "The correct statements are :"),
  opts("(a) and (b)", "(a), (b) and (c)", "(a), (b) and (d)", "(b) and (c)"),
  ["B"],
  p(r"(a) \(\mathrm{H_2SO_4 + 2NaOH \longrightarrow Na_2SO_4 + 2H_2O}\)",
    "Initially 40 m mole, 40 m mole",
    "Finally 20 m mole, 0, 20 m mole",
    r"\([\mathrm{H^+}] = \frac{20 \times 10^{-3} \times 10^3 \times 2}{800}\)",
    r"\([\mathrm{H^+}] = \frac{1}{20}\)",
    r"\(-\log[\mathrm{H^+}] = -\log\frac{1}{20}\)",
    r"pH = log 20",
    "pH = 1.3 approximately",
    r"(b) \(k_w\) depends on temperature, \(k_w\) \(\uparrow\) with temperature \(\uparrow\)",
    "(c) pH = 5",
    r"\(\therefore [\mathrm{H^+}] = c\alpha = 10^{-5}\)",
    r"\(K_a = \frac{c\alpha^2}{(1-\alpha)}\)",
    r"\(k_a = \frac{[\mathrm{H^+}]\alpha}{(1-\alpha)}\)",
    r"\(10^{-5} = \frac{10^{-5} \times \alpha}{1-\alpha}\)",
    r"\(\Rightarrow 1 = 2\alpha\)",
    r"\(\therefore \alpha = 0.5\)",
    "(d) Le Chatelier's principle is applicable to common-ion effect because commonion effect is itself depend on le chatelier's principle",
    "So option-2 is correct"))

at(19)

q(14, "The s-Block Elements",
  p("The alloy used in the construction of aircrafts is :"),
  opts("Mg-Zn", "Mg-Al", "Mg-Sn", "Mg-Mn"),
  ["B"],
  p("It is completely memory based question for air-craft construction aluminum and its alloy is used because these are lighter"))

q(15, "Surface Chemistry",
  p("A gas undergoes physical adsorption on a surface and follows the given Freundlich adsorption isotherm equation",
    r"\(\frac{x}{m} = kp^{0.5}\)",
    "Adsorption of the gas increase with :"),
  opts("Decrease in p and increase in T", "Increase in p and decrease in T", "Decrease in p and decrease in T",
       "Increase in p and increase in T"),
  ["B"],
  p("Increase in Pressure leads to the increase in adsorption capacity",
    "And the physical adsorption is an exothermic process with the increase in temperature adsorption decrease"))

q(16, "Thermodynamics",
  p("A process will be spontaneous at all temperatures if :"),
  opts(r"\(\Delta H \lt 0\) and \(\Delta S \gt 0\)", r"\(\Delta H \lt 0\) and \(\Delta S \lt 0\)",
       r"\(\Delta H \gt 0\) and \(\Delta S \lt 0\)", r"\(\Delta H \gt 0\) and \(\Delta S \gt 0\)"),
  ["A"],
  p("At constant P and T and for the process to be spontaneous.",
    r"We should have \(\Delta G\) = -ve",
    "and we know that",
    r"\(\Delta G = \Delta H - T\Delta S\)",
    r"If \(\Delta H\) = -ve and \(\Delta S\) = +ve then at all the temperature the process will be spontaneous"))

q(17, "Some Basic Concepts of Chemistry",
  p(r"At 300 K and 1 atmospheric pressure, 10 mL of a hydrocarbon required 55 mL of \(\mathrm{O_2}\) for complete combustion, and 40 mL of \(\mathrm{CO_2}\) is formed. The formula of the hydrocarbon is :"),
  opts(r"\(\mathrm{C_4H_7Cl}\)", r"\(\mathrm{C_4H_6}\)", r"\(\mathrm{C_4H_8}\)", r"\(\mathrm{C_4H_{10}}\)"),
  ["B"],
  p(r"\(\mathrm{C_xH_y(g) + \left(x + \frac{y}{4}\right) O_2 \longrightarrow x\,CO_2(g) + \frac{y}{2}\,H_2O\,(l)}\)",
    "10 mL, 55 mL, 40",
    "Hence,",
    r"1 mL of hydrocarbon = x mL of \(\mathrm{CO_2}\) is produced",
    r"According to question 10 mL = 10 x mL of \(\mathrm{CO_2}\)",
    r"\(\therefore 10x = 40\) mL, x = 4",
    r"\(\left(x + \frac{y}{4}\right)\) mL of \(\mathrm{O_2}\) is required = x mL of \(\mathrm{CO_2}\)",
    r"55 mL of \(\mathrm{O_2}\) = \(\frac{x}{x + \frac{y}{4}} \times 55\) mL of \(\mathrm{CO_2}\)",
    "According to question.",
    r"\(\Rightarrow \frac{x}{x + \frac{y}{4}} \times 55 = 40\)",
    r"\(\Rightarrow 55x = 40x + 10y\)",
    r"\(\Rightarrow 15x = 10y\)",
    r"\(15 \times 4 = 10y\)",
    r"\(\Rightarrow \frac{60}{10} = y\)",
    "6 = y",
    r"Hence the compound is \(\mathrm{C_4H_6}\)"))

at(20)

q(18, GOC,
  p("The principle of column chromatography is"),
  opts("Gravitational force.", "Capillary action.", "Differential adsorption of the substances on the solid phase.",
       "Differential absorption of the substances on the solid phase."),
  ["C"],
  p("The principle of column chromatography is differential adsorption of substance and hence option on 3 is correct."))

q(19, "Solutions",
  p(r"At room temperature, a dilute solution of urea is prepared by dissolving 0.60 g of urea in 360 g of water. If the vapour pressure of pure water at this temperature is 35 mm Hg, lowering of vapour pressure will be. (molar mass of urea = 60 g \(\mathrm{mol^{-1}}\))"),
  opts("0.031 mmHg", "0.017 mmHg", "0.028 mmHg", "0.027 mmHg"),
  ["B"],
  p("As we that relative lowering concept",
    r"i.e. \(\frac{\Delta p}{p^0} = \frac{n}{N+n}\)",
    r"or \(\Delta p = p^0 \times \frac{n}{(N+n)}\)",
    r"\(\Delta p = \frac{35 \times \frac{0.6}{60}}{\left(\frac{360}{18} + \frac{0.6}{60}\right)}\)",
    r"\(\Delta p = \frac{\frac{35 \times 0.6}{600}}{\left(20 + \frac{1}{100}\right)}\)",
    r"\(= \frac{35 \times 100}{2001 \times 100}\)",
    r"\(= 0.017\) mm Hg"))

at(21)

q(20, PHENOL,
  p("The major product of the following reaction is :",
    img(20, 21, (480, 395, 745, 535),
        "A benzene ring with OCH3-type ether group (an O with a short line) at one position and, meta to it, a CH(CN)-O-CH(CH3)2 group (carbon bearing NC and an isopropyl ether oxygen); reagent HI (excess) above the arrow")),
  opts(img(20, 21, (185, 535, 385, 660), "Benzene ring with OH at the meta position to a CH(OH)CN group"),
       img(20, 21, (400, 535, 600, 660), "Benzene ring with OH at the meta position to a CH(I)CN group"),
       img(20, 21, (615, 535, 820, 660), "Benzene ring with I at the meta position to a CH(I)CN group"),
       img(20, 21, (835, 535, 1005, 660), "Benzene ring with I at the meta position to a CH(OH)CN group")),
  ["A"],
  p(img(20, 21, (180, 750, 730, 1050),
        "Mechanism: protonation of the ether oxygens by H+, loss of isopropanol gives the phenol and a benzylic carbocation CH(+)CN, which is attacked by I(-) giving the benzene ring with OH and CH(I)CN"),
    r"Correction: the carbocation next to the CN group is strongly destabilised by it, so the benzylic C-O bond does not break. The protonated ether is cleaved on the isopropyl side instead (isopropyl iodide is formed), and the aryl methyl ether gives the phenol and \(\mathrm{CH_3I}\). The product is the cyanohydrin with OH on the ring, option 1."),
  key="Verified on review (printed key: option 1)",
  note="Excess HI cleaves the aryl methyl ether to the phenol, and the benzylic isopropyl ether on the isopropyl side, because a carbocation next to CN is strongly destabilised; the product is m-HO-C6H4-CH(OH)CN, option 1 (the printed key). The printed mechanism forms the alpha-cyano benzylic cation and ends at option 2; a correction line is added after it.")

q(21, COORD,
  p("The species that can have a trans-isomer is:",
    "(en = ethane-1, 2-diamine, ox = oxalate)"),
  opts(r"\(\mathrm{[Cr(en)_2(ox)]^+}\)", r"\(\mathrm{[Pt(en)Cl_2]}\)", r"\(\mathrm{[Pt(en)_2Cl_2]^{2+}}\)",
       r"\(\mathrm{[Zn(en)Cl_2]}\)"),
  ["C"],
  p(r"The trans-isomer of \(\mathrm{[Pt(en)_2Cl_2]^{2+}}\)",
    img(21, 21, (190, 1245, 355, 1370),
        "Octahedral Pt with the two Cl groups above and below the metal (trans) and the two en ligands on either side in the plane")))

at(22)

q(22, COORD,
  p("Three complexes,",
    r"\(\mathrm{[CoCl(NH_3)_5]^{2+}}\) (I),",
    r"\(\mathrm{[Co(NH_3)_5H_2O]^{3+}}\) (II) and",
    r"\(\mathrm{[Co(NH_3)_6]^{3+}}\) (III)",
    "absorb light in the visible region. The correct order of the wavelength of light absorbed by them is :"),
  opts("(III) &gt; (I) &gt; (II)", "(III) &gt; (II) &gt; (I)", "(I) &gt; (II) &gt; (III)", "(II) &gt; (I) &gt; (III)"),
  ["C"],
  p("As we know that",
    r"strong ligand \(\alpha\) C.F.S.E. \(\alpha\) \(E_{absorbed} \propto \frac{1}{\lambda_{absorbed}}\)",
    "we have",
    r"\(\mathrm{[CoCl(NH_3)_5]^{2+}}\) (I), \(\mathrm{[Co(NH_3)_5H_2O]^{3+}}\) (II) and \(\mathrm{[Co(NH_3)_6]^{3+}}\) (III)",
    r"\(\therefore\) III &gt; II &gt; I [as per the \(E_{absorbed}\)]",
    r"\(\therefore\) \(\lambda_{absorbed}\): I &gt; II &gt; III"))

q(23, "General Principles and Processes of Isolation of Elements",
  p("Match the refining methods (Column I) with metals (Column II).",
    r"<table><tr><th>Column I (Refining methods)</th><th>Column II (Metals)</th></tr>"
    r"<tr><td>(I) Liquation</td><td>(a) Zr</td></tr>"
    r"<tr><td>(II) Zone Refining</td><td>(b) Ni</td></tr>"
    r"<tr><td>(III) Mond Process</td><td>(c) Sn</td></tr>"
    r"<tr><td>(IV) Van Arkel Method</td><td>(d) Ga</td></tr></table>"),
  opts("(I)-(c) ; (II)-(a) ; (III)-(b) ; (IV)-(d)", "(I)-(c) ; (II)-(d) ; (III)-(b) ; (IV)-(a)",
       "(I)-(b) ; (II)-(d) ; (III)-(a) ; (IV)-(c)", "(I)-(b) ; (II)-(c) ; (III)-(d) ; (IV)-(a)"),
  ["B"],
  p("Here we known that from metallurgy for Ni monds process is done for Zr Van Arkel method, for Sn liquation is done and for \"Ga\" Zone Refining is done."))

q(24, HAL,
  p("The major product of the following reaction is :",
    img(24, 22, (180, 1150, 395, 1250),
        "2-bromo-3-methylbutane drawn as CH3-C(H)(CH3)-CH(Br)-CH3, with CH3OH written above the arrow")),
  opts(img(24, 22, (215, 1255, 375, 1350), "CH3-C(CH3)(OCH3)-CH2-CH3, a carbon bearing a CH3, an OCH3, CH3 and CH2CH3"),
       img(24, 22, (432, 1255, 610, 1350), "CH3-C(H)(CH3)-CH=CH2, 3-methylbut-1-ene"),
       img(24, 22, (647, 1255, 800, 1350), "CH3-C(H)(CH3)-CH(OCH3)-CH3"),
       img(24, 22, (860, 1285, 1010, 1350), "CH3-C(CH3)=CH-CH3, 2-methylbut-2-ene")),
  ["A"],
  p("It is SN'-Reaction",
    img(24, 23, (180, 135, 745, 410),
        "Mechanism: loss of Br(-) (rate determining step) gives the secondary carbocation CH3-C(H)(CH3)-CH(+)-CH3; hydride shift gives the tertiary carbocation CH3-C(+)(CH3)-CH2-CH3; CH3OH attacks the cation and loss of H+ gives CH3-C(CH3)(OCH3)-CH2-CH3")))

at(23)

q(25, "Chemical Bonding and Molecular Structure",
  p(r"During the change of \(\mathrm{O_2}\) to \(\mathrm{O_2^-}\), the incoming electron goes to the orbital :"),
  opts(r"\(\sigma^*2p_z\)", r"\(\pi 2p_y\)", r"\(\pi^*2p_x\)", r"\(\pi 2p_x\)"),
  ["C"],
  p("A/c to MOT",
    r"For \(\mathrm{O_2}\) and \(\mathrm{O_2^-}\) we follow this",
    r"\(\mathrm{O_2} \rightarrow \sigma 1s^2,\ \sigma^* 1s^2,\ \sigma 2s^2,\ \sigma^* 2s^2,\ \sigma 2p_z^2,\ \pi 2p_x^2 = \pi 2p_y^2,\ \pi^* 2p_x^1 = \pi^* 2p_y^1,\ \sigma^* 2p_z\)",
    r"\(\mathrm{O_2^-} \rightarrow \sigma 1s^2,\ \sigma^* 1s^2,\ \sigma 2s^2,\ \sigma^* 2s^2,\ \sigma 2p_z^2,\ \pi 2p_x^2 = \pi 2p_y^2,\ \pi^* 2p_x^2 = \pi^* 2p_y^1,\ \sigma^* 2p_z\)"))

q(26, "Hydrogen",
  p("The synonym for water gas when used in the production of methanol is :"),
  opts("fuel gas", "laughing gas", "syn gas", "natural gas"),
  ["C"],
  p("The synonym for water gas is syn gas."))

q(27, PB,
  p("The oxoacid of sulphur that does not contain bond between sulphur atoms is :"),
  opts(r"\(\mathrm{H_2S_2O_7}\)", r"\(\mathrm{H_2S_2O_3}\)", r"\(\mathrm{H_2S_4O_6}\)", r"\(\mathrm{H_2S_2O_4}\)"),
  ["A"],
  p(img(27, 23, (185, 965, 415, 1075),
        "Structure of H2S2O7: HO-S(=O)(=O)-O-S(=O)(=O)-OH, two sulphur atoms joined through a bridging oxygen, each with two S=O groups and an OH group")))

q(28, "Structure of Atom",
  p(r"The graph between \(|\psi|^2\) and r (radial distance) is shown below. This represents :",
    img(28, 23, (480, 1135, 745, 1335),
        "Graph of the square of the wave function against r: it starts high on the vertical axis, falls steeply to zero, rises to a small second peak and then falls to the axis")),
  opts("3s orbital", "2s orbital", "2p orbital", "1s orbital"),
  ["B"],
  p(r"We know that for s-orbital graph starts from top and no. of radial node = \(n - \ell - 1\)",
    r"\(\therefore\) for 2 s orbital it will = 2 - 0 - 1 = 1",
    r"\(\therefore\) the graph will be",
    img(28, 24, (190, 275, 450, 470),
        "Graph of the square of the wave function against r with one radial node: starts high on the vertical axis, falls to zero, rises to a small peak and falls again"),
    "is of 2 s",
    "Hence option 2 is correct"))

at(24)

q(29, "Hydrocarbons",
  p("The increasing order of the reactivity of the following compounds towards electrophilic aromatic substitution reactions is :",
    img(29, 24, (450, 615, 775, 745),
        "Three benzene derivatives: (I) chlorobenzene (Cl), (II) toluene (CH3), (III) acetophenone (COCH3)")),
  opts("III &lt; II &lt; I", "III &lt; I &lt; II", "II &lt; I &lt; III", "I &lt; III &lt; II"),
  ["B"],
  p(r"Reactivity for electrophilic aromatic substitution reaction in aromatic ring \(\alpha\) \(e^-\) density",
    r"Toluene (+H effect of \(\mathrm{CH_3}\)) &gt; chlorobenzene (-I effect of Cl) &gt; acetophenone (-m effect of \(\mathrm{COCH_3}\)), that is, II &gt; I &gt; III"),
  note="The printed solution labels the three rings (I), (II), (III) in the order toluene, chlorobenzene, acetophenone, which differs from the labels in the question.")

q(30, "Polymers",
  p("Which of the following is a condensation polymer ?"),
  opts("Neoprene", "Buna-S", "Nylon 6, 6", "Teflon"),
  ["C"],
  p(r"\(\mathrm{H_2N{-}(CH_2)_6{-}NH_2 + HOOC{-}(CH_2)_4{-}COOH}\)",
    "Hexamethylene diamine, Adipic acid",
    r"\(\Delta\), \(-n.\ \mathrm{H_2O}\)",
    r"\(\mathrm{[{-}NH{-}(CH_2)_6{-}NH{-}CO{-}(CH_2)_4{-}CO{-}]_n}\)"))

paper.save()
