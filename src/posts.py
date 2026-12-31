"""Blog posts. To add one: copy a dict, give it a new slug, rebuild.
Newest first. `body` is plain HTML. {P} becomes the price, {N}/{K} link to the two offices."""
USCIS = "https://www.uscis.gov/i-693"
FIND = "https://www.uscis.gov/tools/find-a-civil-surgeon"
VAX = "https://www.cdc.gov/immigrant-refugee-health/hcp/civil-surgeons/vaccination.html"
TB = "https://www.cdc.gov/immigrant-refugee-health/hcp/civil-surgeons/tuberculosis.html"
MANUAL = "https://www.uscis.gov/policy-manual/volume-8-part-b-chapter-9"

POSTS = [
dict(slug="what-happens-at-the-exam", date="2026-12-31",
 title="What happens at a green card medical exam",
 desc="What the doctor looks at, which blood and urine tests you’ll have, and what you leave with after each of the two visits.",
 body='''<p>It’s easy to hear about this exam from a cousin and come away thinking you can fail it for having high blood pressure. You can’t. The exam exists to check for a short list of conditions the government cares about, tuberculosis above all, and to make sure your vaccines are up to date.</p>
<h2>The first visit</h2>
<p>The first visit is mostly paperwork and lab work. We check your ID, take your vitals, and go through Part 1 of Form I-693, which is your name, address and other basic details. We also look over your vaccine records.</p>
<p>Then we draw your blood. Which tests you need depends on your age:</p>
<table><tr><th scope="row">Tuberculosis blood test</th><td>2 and older</td></tr><tr><th scope="row">Syphilis blood test</th><td>18 to 44</td></tr><tr><th scope="row">Gonorrhea urine test</th><td>18 to 24</td></tr></table>
<p>We don’t draw blood from children under 15. If your child is 2 to 14, their pediatrician needs to do the TB blood test first, and you bring us the result.</p>
<p>You don’t need to fast. If you’re between 18 and 24, try not to use the bathroom right before you come in.</p>
<h2>The second visit</h2>
<p>Lab results usually take 5 to 7 business days. Once they’re in, you come back and see the doctor.</p>
<p>He’ll ask about past illnesses, surgeries, medicines, and whether you’ve ever had tuberculosis or lived with someone who did. He’ll also ask about drug use and mental health. Everyone gets those questions. The physical itself is ordinary. He listens to your heart and lungs, checks your skin, eyes, ears and throat, and feels your abdomen and lymph nodes.</p>
<p>If you’re missing a vaccine on the CDC’s list for your age, you can get it at this visit.</p>
<p>When nothing needs follow-up, you sign the form in front of the doctor, he signs it, and it goes into an envelope that he seals. Ask for a copy of the form before he does. USCIS recommends keeping one, and you’ll be glad to have it if a question comes up a year from now.</p>
<h2>If something comes back positive</h2>
<p>A positive result usually means more steps. It rarely means a denial. Syphilis and gonorrhea are treated with antibiotics, and once you’ve been treated the form can be finished. A positive tuberculosis blood test means a chest X-ray, and we have <a href="{tb}">a separate article about that</a>.</p>''',
 src=[("Form I-693 and instructions, USCIS", USCIS), ("Tuberculosis instructions for civil surgeons, CDC", TB)]),

dict(slug="vaccines-for-green-card", date="2026-12-31",
 title="Which vaccines you need for a green card",
 desc="The list by age, what counts as proof, and what to do if your records are back home or were never written down.",
 body='''<p>Vaccines hold up more green card exams than anything else, and it’s nearly always about paperwork. Most adults had their childhood shots. They just can’t prove it.</p>
<h2>The list for adults</h2>
<p>The CDC decides what’s required, and it changes with age. For most adults it comes down to these:</p>
<ul><li>Tetanus, diphtheria and pertussis (Tdap or Td)</li><li>Measles, mumps and rubella, if you were born in 1957 or later</li><li>Chickenpox</li><li>Hepatitis B, through age 59</li><li>Polio, if you never finished the childhood series</li><li>Flu, if your exam falls between October 1 and March 31</li><li>Pneumococcal, if you’re 65 or older</li></ul>
<p>Children have a longer list, including hepatitis A, Hib, rotavirus and meningococcal, depending on how old they are.</p>
<p>COVID-19 is no longer on it. The CDC took it off in March 2025, though plenty of older websites still say otherwise.</p>
<h2>What counts as proof</h2>
<p>You need a written record with the month, day and year of each dose. A card from another country is fine as long as it’s legible. If it isn’t in English, you’re responsible for the translation. Telling the doctor you had the shots doesn’t count, even if you’re certain.</p>
<h2>If you can’t find your records</h2>
<p>Start with the places that might have them: your old school, your pediatrician, the clinic where you had your last physical. If you’ve been vaccinated in New York City, the city’s immunization registry may have a record.</p>
<p>If nothing turns up, there are two ways forward. A blood test can show you’re already immune to measles, mumps, rubella, chickenpox, hepatitis A, hepatitis B or polio. Or you can get the vaccine again, which is safe for most people and often quicker.</p>
<h2>You don’t have to finish a whole series</h2>
<p>Hepatitis B takes several doses over months. You don’t have to wait that out. One dose of each vaccine you’re missing is generally enough for the form, and the doctor notes that there hasn’t been enough time to finish the rest. Do finish it afterward for your own sake.</p>
<h2>Pregnancy, allergies and objections</h2>
<p>If a vaccine isn’t safe for you, because you’re pregnant or had a serious reaction before, the doctor marks it as not medically appropriate and USCIS doesn’t ask for more. Tell us before any shot. If you object to all vaccines for religious or moral reasons, that’s a separate waiver on Form I-601, and it’s worth talking to an immigration lawyer about it first.</p>''',
 src=[("Vaccination instructions for civil surgeons, CDC", VAX), ("Policy Manual, Volume 8, Part B, Chapter 9, USCIS", MANUAL)]),

dict(slug="filing-form-i-693", date="2026-12-31",
 title="Your I-693 is done. Here’s how to file it",
 desc="Paper and online filing have opposite rules about the sealed envelope. How each one works, and how long the form stays good.",
 body='''<p>At your second visit you’re handed a sealed envelope. Whether you’re allowed to open it depends on how you’re filing.</p>
<h2>Filing on paper</h2>
<p>Leave it sealed. Put the envelope, unopened, in the package with your Form I-485. USCIS won’t accept a paper I-693 if the envelope has been opened or altered.</p>
<h2>Filing online</h2>
<p>Here you do open it. You scan the completed form and upload it with your I-485. Then keep the original form and the envelope somewhere safe until USCIS makes a final decision, because they may ask to see both at your interview.</p>
<p>Don’t open the envelope until you know which way you’re filing. If a lawyer is handling your case, ask them first.</p>
<h2>Send it with your I-485</h2>
<p>It used to be common to file the I-485 and send the medical later. That stopped on December 2, 2024. If you’re required to submit a medical exam and it isn’t in the package, USCIS may reject the whole application.</p>
<p>So plan the exam a few weeks before you intend to file. That leaves room for lab results, a missing vaccine, or a chest X-ray if you need one.</p>
<h2>How long it’s good for</h2>
<p>A form signed on or after November 1, 2023 is good for as long as the application you filed it with is pending. If that application is denied or you withdraw it, the exam ends with it, and you’d need a new one to apply again. This rule changed in June 2025. For a while before that, the form didn’t expire, and some websites still say so.</p>
<h2>Before you leave the office</h2>
<p>Check that your name and date of birth match your passport and your I-485. Ask for your copy. Make sure the envelope is sealed. It’s much easier to fix a typo while you’re still at the desk.</p>''',
 src=[("Form I-693, USCIS", USCIS), ("Find a civil surgeon, USCIS", FIND)]),

dict(slug="what-to-bring", date="2026-12-31",
 title="What to bring to your exam",
 desc="The documents worth finding before you leave the house, including what children need and what to do about records that aren’t in English.",
 body='''<p>Adults can walk in with only an ID and we’ll get started. But a little digging the night before can save you a shot you didn’t need or a third trip.</p>
<h2>Photo ID</h2>
<p>A valid passport is best. A driver’s license or another government photo ID works too. Bring the actual document, since a photo on your phone won’t do.</p>
<p>Children 14 and under can use a birth certificate, with an English translation if it needs one.</p>
<p>If your child is 2 to 14, bring their TB blood test result as well. We don’t draw blood from children under 15, so their pediatrician has to do that test before you come in.</p>
<h2>Vaccine records</h2>
<p>Bring everything, even if it’s old, incomplete or in another language. A yellow card from the airport, a school form, a page from a baby book. Any line with a date on it might be one less shot later.</p>
<h2>Form I-693</h2>
<p>If you can, print the current edition from <a href="https://www.uscis.gov/i-693">uscis.gov</a> and fill in Part 1. Don’t sign it. You have to sign in front of the doctor, and only when he tells you to.</p>
<h2>Medical records</h2>
<p>These matter most if you’ve had tuberculosis or a positive tuberculosis test, been treated for syphilis, been hospitalized for a mental health condition, or have a long-term illness. A letter from the doctor who treated you can prevent a delay. Bring your medicines too, or a list with the doses.</p>
<h2>The fee</h2>
<p>The exam is ${P} and that includes the lab work. If you have a question about how to pay, call the {K} or {N} office before you come.</p>
<h2>What to wear</h2>
<p>Short sleeves, or sleeves that roll up. We draw your blood at the first visit.</p>''',
 src=[("Find a civil surgeon: what to bring, USCIS", FIND), ("Form I-693, USCIS", USCIS)]),

dict(slug="positive-tb-test", date="2026-12-31",
 title="Your TB test came back positive. Now what?",
 desc="A positive blood test doesn’t mean you’re sick, and most of the time it doesn’t stop your green card.",
 body='''<p>The important part first: a positive tuberculosis blood test usually doesn’t mean you have tuberculosis, and by itself it doesn’t stop your green card.</p>
<h2>What the test finds</h2>
<p>Everyone aged 2 and older has a blood test called an IGRA. For children under 15, their pediatrician does it and you bring us the result. It shows whether your immune system has met the tuberculosis germ at some point in your life. In much of the world that’s common. Often the body has walled the germ off, you feel fine, and you can’t give it to anyone. Doctors call that latent TB.</p>
<p>The older vaccine many of us had as babies, BCG, can cause a false alarm on the skin test. It doesn’t affect the blood test, which is one reason the blood test is used now.</p>
<h2>The chest X-ray</h2>
<p>After a positive result you’ll need a chest X-ray. If it shows no sign of active disease and you have no symptoms, the doctor records latent TB on your form and can sign it. He also has to report it to the health department. That’s routine and it isn’t a mark against you.</p>
<p>Treatment for latent TB isn’t required for a green card. It’s still a conversation worth having with your doctor, because it lowers the chance of getting sick later.</p>
<h2>When it takes longer</h2>
<p>If the X-ray looks suspicious, or you have symptoms such as a cough that won’t quit, fever or weight loss, you’ll be sent to the health department for sputum tests. Those cultures take six to eight weeks. The form can’t be signed until the results are in.</p>
<p>If it turns out to be active TB, you’ll need to finish treatment first. That’s a real delay, but TB is curable and people do go on to get their green cards.</p>
<h2>Two things you can do now</h2>
<p>If you’ve had a positive test or been treated before, bring the paperwork to your first visit. And if you have a filing deadline, get the exam done early.</p>''',
 src=[("Tuberculosis instructions for civil surgeons, CDC", TB)]),

dict(slug="exam-cost", date="2026-12-31",
 title="What a green card medical exam costs",
 desc="USCIS doesn’t set the price, so it varies a lot. What to ask before you compare two offices.",
 body='''<p>There’s no official price. USCIS doesn’t regulate what civil surgeons charge, and it suggests calling a few offices to compare. That’s good advice, as long as you’re comparing the same thing.</p>
<h2>Why quotes are so different</h2>
<p>Some offices quote only the doctor’s fee. The lab then bills you for the tuberculosis, syphilis and gonorrhea tests, and those add up. Others quote one price that covers everything. A low number on the phone can turn out to be the more expensive one.</p>
<p>Our fee is ${P}. It covers the exam, the lab work, and the completed and sealed form.</p>
<h2>What to ask</h2>
<ul><li>Is lab work included?</li><li>Is there a charge for the second visit?</li><li>What do vaccines cost if I’m missing any?</li><li>What happens if I need a chest X-ray?</li><li>Is there a fee to correct a mistake on the form?</li></ul>
<h2>Insurance</h2>
<p>Most health plans don’t cover the immigration exam itself, because it isn’t treated as medical care. Vaccines are different. Many plans cover them in full at your own doctor or pharmacy, so if you have insurance, that’s often the cheapest way to get the ones you’re missing. Bring us the record afterward.</p>
<h2>How to spend less</h2>
<p>Find your vaccine records. For most people it’s the one part of the bill they can control.</p>''',
 src=[("Finding a medical doctor, USCIS", "https://www.uscis.gov/green-card/green-card-processes-and-procedures/finding-a-medical-doctor")]),

dict(slug="what-is-a-civil-surgeon", date="2026-12-31",
 title="What a civil surgeon is, and how to check one",
 desc="It has nothing to do with surgery. Who’s allowed to do your exam, and how to look them up before you pay.",
 body='''<p>The name is misleading. A civil surgeon doesn’t operate on anyone. It’s an old government term for a licensed doctor whom USCIS has approved to do immigration exams inside the United States.</p>
<h2>Why your own doctor probably can’t do it</h2>
<p>Any doctor can give you a physical, but only a civil surgeon can complete and sign Form I-693. If someone else signs it, USCIS won’t accept it, and you’ll have paid for an exam you can’t use.</p>
<p>What your own doctor can do is help you get ready. Ask for a printout of your vaccines and records of any past tuberculosis treatment.</p>
<h2>How to check</h2>
<p>Use the <a href="https://www.uscis.gov/tools/find-a-civil-surgeon">civil surgeon finder on uscis.gov</a>. Type in a ZIP code and it lists the approved doctors nearby. Look for the doctor’s name, and call the office before you go in case something has changed.</p>
<p>Dr. Ataul Chowdhury sees patients for this exam at our {K} and {N} offices.</p>
<h2>If you’re applying from outside the country</h2>
<p>Civil surgeons only work inside the United States. If you’re applying at a U.S. embassy or consulate, you’ll see what’s called a panel physician instead, and the embassy will give you the list. The forms are different, so an exam done here can’t be used there.</p>
<h2>What a civil surgeon doesn’t decide</h2>
<p>The doctor examines you and records what he finds. He doesn’t approve or deny your green card. USCIS does that, and it looks at your whole application.</p>''',
 src=[("Find a civil surgeon, USCIS", FIND), ("Policy Manual, Volume 8, Part B, Chapter 4, USCIS", "https://www.uscis.gov/policy-manual/volume-8-part-b-chapter-4")]),
]
