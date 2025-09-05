import spacy

nlp1 = spacy.load(r".\output\model-best")
doc = nlp1(('''White Male from Tiny Rural Town Gets Into Vandy??
Demographics
Gender: Male
Race/Ethnicity: White
Residence: US, TN
Income Bracket: low ≈ $60k ish
Type of School: Extremely Poor Public School In a Small Town
Hooks: Low Income
_
Intended Major(s): Biology (Maybe a double major with chemistry too?)
_
Academics
GPA (UW/W):
4.0 (UW)
** My school doesn’t know how to calculate weighted**
Rank (or percentile): 1/115
# of Honors/AP/IB/Dual Enrollment/etc.:
IB isn’t offered.
Took both AP classes offered
Took every honors class available
Senior Year Course Load:
AP Calculus AB and BC
Dual Enrollment English 101 and 202
Biology II honors
Personal Finance, Business and Econ, and Governing Systems
Dual Enrollment Sociology
Yearbook and Chorus
_
Standardized Testing
*SAT: 1440 (720 in both) *ACT: 34 (E:36, M:35, S:35, R:31)
_
Extracurriculars/Activities
National Beta Club (Community service based) President, Historian, and Reporter
Theater at my school (Playing a leading role)
Class President (All 4 years of high school)
Bass Vocal Section Leader in Choir
HOSA member (served as vice president my sophomore year)
Environmental Sustainability Club (Founder and President)
Tennis (JV for 1 year, Varsity for 2 years)
Vanderbilt Summer Academy (took guided research courses over the summer)
Art Club (President)
Student Advisory Council Membee
_
Awards/Honors
Valedictorian All 4 years of High School
Selected for the Mayor’s Youth Advisory Council
3rd place at National Beta Convention for Drawing
5th place at National Beta Convention for On-site drawing
2nd and 3rd place at National Beta Convention for Show Choir (Which I directed and Choreographed)
_
Letters of Recommendation
Sophomore and Senior year Biology teacher. She knows me well, and she discussed my research with me. She is a really good writer too. 8/10.
Freshman, Sophomore, and Junior year English teacher. Best friends with her son, she knows me very well. 9/10.
Counselor Letter: She let me tell her things I wanted her to mention in the letter, and she is very good at writing letters of recommendation. 8/10
_
Interviews
None
_
Essays
Common App Essay: I wrote about how my aunt having cancer inspired me to join theater because of the expression it allowed me, and how my skills in theater helped me succeed when running for class president. 6/10 (I feel like it was all over the place)
Supplementals: I wrote probably the most basic essay to answer this 4/10
_
Decisions (indicate ED/EA/REA/SCEA/RD)
Acceptances:
UTM (Rolling) - Accepted ✅
University of Memphis (Rolling) - Accepted ✅
Mississippi State University (Rolling) - Accepted ✅
Ole Miss (Rolling) - Accepted ✅
UTK (EA) - Accepted ✅
MTSU (Rolling) - Accepted ✅
APSU (Rolling) - Accepted ✅
Vanderbilt (ED) - Accepted ✅ (Committed)
_
Deferrals:
None
_
Withdraws:
Tulane (EA) - Withdraw
WashU (EDII) - Withdraw
Duke (RD) - Withdraw
_
Additional Information:
My essays, in my opinion, weren’t the greatest, but I think my letters of recommendation and leadership positions really carried my app. I’m still just genuinely shocked I actually got in!
''').strip())

for ent in doc.ents:
  print(ent.text, "  ->>>>  ", ent.label_)

  