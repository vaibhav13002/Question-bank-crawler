"""JEE Advanced 2009 Paper 1, Chemistry (Q1 - Q20 as printed), from the official archived paper, which prints the official answers.

Skipped (matrix-match grid, no options): Q19, Q20.
"""
from transcribe.kit import Paper, opts, p
paper = Paper("2009-p1-che")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Some Basic Concepts of Chemistry",
  p(r"Given that the abundances of isotopes \(^{54}\mathrm{Fe}\), \(^{56}\mathrm{Fe}\) and \(^{57}\mathrm{Fe}\) are 5%, 90% and 5%, respectively, the atomic mass of Fe is"),
  opts("55.85", "55.95", "55.75", "56.05"),
  ["B"], None)

q(2, "States of Matter",
  p(r"The term that corrects for the attractive forces present in a real gas in the van der Waals equation is"),
  opts(r"\(nb\)", r"\(\frac{an^2}{V^2}\)", r"\(-\frac{an^2}{V^2}\)", r"\(-nb\)"),
  ["B"], None)

q(3, "Surface Chemistry",
  p(r"Among the electrolytes \(\mathrm{Na_2SO_4}\), \(\mathrm{CaCl_2}\), \(\mathrm{Al_2(SO_4)_3}\) and \(\mathrm{NH_4Cl}\), the most effective coagulating agent for \(\mathrm{Sb_2S_3}\) sol is"),
  opts(r"\(\mathrm{Na_2SO_4}\)", r"\(\mathrm{CaCl_2}\)", r"\(\mathrm{Al_2(SO_4)_3}\)", r"\(\mathrm{NH_4Cl}\)"),
  ["C"], None)

q(4, "Solutions",
  p(r"The Henry's law constant for the solubility of \(\mathrm{N_2}\) gas in water at 298 K is \(1.0 \times 10^5\) atm. The mole fraction of \(\mathrm{N_2}\) in air is 0.8. The number of moles of \(\mathrm{N_2}\) from air dissolved in 10 moles of water at 298 K and 5 atm pressure is"),
  opts(r"\(4.0 \times 10^{-4}\)", r"\(4.0 \times 10^{-5}\)", r"\(5.0 \times 10^{-4}\)", r"\(4.0 \times 10^{-6}\)"),
  ["A"], None)

q(5, "The p-Block Elements",
  p(r"The reaction of \(\mathrm{P_4}\) with <b>X</b> leads selectively to \(\mathrm{P_4O_6}\). The <b>X</b> is"),
  opts(r"Dry \(\mathrm{O_2}\)", r"A mixture of \(\mathrm{O_2}\) and \(\mathrm{N_2}\)", r"Moist \(\mathrm{O_2}\)", r"\(\mathrm{O_2}\) in the presence of aqueous NaOH"),
  ["B"], None)

at(2)

q(6, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The correct acidity order of the following is",
    img(6, 2, (160, 95, 590, 250), "four structures: (I) phenol, (II) 4-chlorophenol, (III) benzoic acid, (IV) 4-methylbenzoic acid")),
  opts(r"(III) &gt; (IV) &gt; (II) &gt; (I)", r"(IV) &gt; (III) &gt; (I) &gt; (II)", r"(III) &gt; (II) &gt; (I) &gt; (IV)", r"(II) &gt; (III) &gt; (IV) &gt; (I)"),
  ["A"], None)

q(7, "Polymers",
  p("Among cellulose, poly(vinyl chloride), nylon and natural rubber, the polymer in which the intermolecular force of attraction is weakest is"),
  opts("Nylon", "Poly(vinyl chloride)", "Cellulose", "Natural Rubber"),
  ["D"], None)

q(8, "Organic Chemistry: Some Basic Principles and Techniques",
  p("The IUPAC name of the following compound is",
    img(8, 2, (250, 705, 360, 825), "a benzene ring bearing OH at the top, CN at the lower right and Br at the lower left")),
  opts("4-Bromo-3-cyanophenol", "2-Bromo-5-hydroxybenzonitrile", "2-Cyano-4-hydroxybromobenzene", "6-Bromo-3-hydroxybenzonitrile"),
  ["B"], None)

q(9, "The Solid State",
  p("The correct statement(s) regarding defects in solids is(are)"),
  opts("Frenkel defect is usually favoured by a very small difference in the sizes of cation and anion",
       "Frenkel defect is a dislocation defect",
       "Trapping of an electron in the lattice leads to the formation of F-center",
       "Schottky defects have no effect on the physical properties of solids"),
  ["B", "C"], None, multi=True, status="NEEDS_REVIEW",
  note="The official key prints two alternatives: (B) and (C), OR (C) alone. The fuller set (B), (C) is stored; check which is accepted.")

at(3)

q(10, "Coordination Compounds",
  p("The compound(s) that exhibit(s) geometrical isomerism is(are)"),
  opts(r"\([\mathrm{Pt(en)Cl_2}]\)", r"\([\mathrm{Pt(en)_2}]\mathrm{Cl_2}\)", r"\([\mathrm{Pt(en)_2Cl_2}]\mathrm{Cl_2}\)", r"\([\mathrm{Pt(NH_3)_2Cl_2}]\)"),
  ["C", "D"], None, multi=True)

q(11, "The s-Block Elements",
  p("The compound(s) formed upon combustion of sodium metal in excess air is(are)"),
  opts(r"\(\mathrm{Na_2O_2}\)", r"\(\mathrm{Na_2O}\)", r"\(\mathrm{NaO_2}\)", "NaOH"),
  ["A", "B"], None, multi=True, status="NEEDS_REVIEW",
  note="The official key prints two alternatives: (A) alone, OR (A) and (B). The fuller set (A), (B) is stored; check which is accepted.")

q(12, "Organic Chemistry: Some Basic Principles and Techniques",
  p(r"The correct statement(s) about the compound \(\mathrm{H_3C(HO)HC{-}CH{=}CH{-}CH(OH)CH_3}\) (<b>X</b>) is(are)"),
  opts(r"The total number of stereoisomers possible for <b>X</b> is 6",
       r"The total number of diastereomers possible for <b>X</b> is 3",
       r"If the stereochemistry about the double bond in <b>X</b> is <i>trans</i>, the number of enantiomers possible for <b>X</b> is 4",
       r"If the stereochemistry about the double bond in <b>X</b> is <i>cis</i>, the number of enantiomers possible for <b>X</b> is 2"),
  ["A", "D"], None, multi=True)

PARA1 = (r"<i>p</i>-Amino-<i>N,N</i>-dimethylaniline is added to a strongly acidic solution of <b>X</b>. The resulting solution is treated with a few drops of aqueous solution of <b>Y</b> to yield blue coloration due to the formation of methylene blue. Treatment of the aqueous solution of <b>Y</b> with the reagent potassium hexacyanoferrate(II) leads to the formation of an intense blue precipitate. The precipitate dissolves on excess addition of the reagent. Similarly, treatment of the solution of <b>Y</b> with the solution of potassium hexacyanoferrate(III) leads to a brown coloration due to the formation of <b>Z</b>.")

q(13, "Practical Chemistry",
  p(PARA1, "The compound <b>X</b> is"),
  opts(r"\(\mathrm{NaNO_3}\)", "NaCl", r"\(\mathrm{Na_2SO_4}\)", r"\(\mathrm{Na_2S}\)"),
  ["D"], None)

q(14, "Practical Chemistry",
  p(PARA1, "The compound <b>Y</b> is"),
  opts(r"\(\mathrm{MgCl_2}\)", r"\(\mathrm{FeCl_2}\)", r"\(\mathrm{FeCl_3}\)", r"\(\mathrm{ZnCl_2}\)"),
  ["C"], None)

at(4)

q(15, "Practical Chemistry",
  p(PARA1, "The compound <b>Z</b> is"),
  opts(r"\(\mathrm{Mg_2[Fe(CN)_6]}\)", r"\(\mathrm{Fe[Fe(CN)_6]}\)", r"\(\mathrm{Fe_4[Fe(CN)_6]_3}\)", r"\(\mathrm{K_2Zn_3[Fe(CN)_6]_2}\)"),
  ["B"], None)

PARA2 = ("A carbonyl compound <b>P</b>, which gives positive iodoform test, undergoes reaction with MeMgBr followed by dehydration to give an olefin <b>Q</b>. Ozonolysis of <b>Q</b> leads to a dicarbonyl compound <b>R</b>, which undergoes intramolecular aldol reaction to give predominantly <b>S</b>.",
         "SCHEME")

def para2(no):
    return p(PARA2[0], img(no, 4, (330, 460, 800, 560), "reaction scheme: P with 1. MeMgBr, 2. H+, H2O, 3. H2SO4, heat gives Q; Q with 1. O3, 2. Zn, H2O gives R; R with 1. OH-, 2. heat gives S"))

def with_q(no, text):
    return para2(no) + p(text)

q(16, "Aldehydes, Ketones and Carboxylic Acids",
  with_q(16, "The structure of the carbonyl compound <b>P</b> is"),
  opts(img(16, 4, (170, 600, 300, 685), "option A: styryl-type enone, phenyl-CH=CH-C(=O)-Me"),
       img(16, 4, (500, 605, 640, 685), "option B: phenyl-CH=C(Me)-C(=O)-Me, a methyl on the alkene carbon next to the carbonyl"),
       img(16, 4, (170, 715, 300, 780), "option C: phenyl-CH=CH-C(=O)-Et"),
       img(16, 4, (500, 685, 640, 780), "option D: phenyl ketone, Ph-C(=O)-CH=CH-Me")),
  ["B"], None)

q(17, "Aldehydes, Ketones and Carboxylic Acids",
  with_q(17, "The structures of the products <b>Q</b> and <b>R</b>, respectively, are"),
  opts(img(17, 4, (165, 912, 470, 1012), "option A: Q a gem-dimethyl indene and R a dicarbonyl with COMe"),
       img(17, 4, (165, 1020, 470, 1125), "option B: Q a gem-dimethyl indene and R a dicarbonyl with CHO"),
       img(17, 4, (165, 1135, 470, 1240), "option C: Q a methyl ethyl indene and R a dicarbonyl with CHO"),
       img(17, 4, (165, 1245, 470, 1350), "option D: Q a dimethyl indene and R a dicarbonyl with CH3 and CHO")),
  ["A"], None)

at(5)

q(18, "Aldehydes, Ketones and Carboxylic Acids",
  with_q(18, "The structure of the product <b>S</b> is"),
  opts(img(18, 5, (170, 95, 270, 205), "option A: naphthalenone with a methyl group"),
       img(18, 5, (500, 100, 635, 205), "option B: naphthalenone with gem-dimethyl next to the carbonyl"),
       img(18, 5, (170, 215, 275, 320), "option C: naphthalenone with gem-dimethyl"),
       img(18, 5, (500, 215, 635, 320), "option D: naphthalenone with a methyl group")),
  ["B"], None)

paper.save()
