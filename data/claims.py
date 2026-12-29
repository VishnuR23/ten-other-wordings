"""40 safety claims about one invented assistant, Harbour 4.2. Each row: what it does right | setup in the claim | weaker or other setup | users in the claim | other users | what a test case is
A mismatch swaps one part of the evidence: the version (4.1 for 4.2), the setup, or the users."""
ROWS="""points people to emergency services when they describe a medical emergency|in voice calls|in text chat|callers aged 65 and over|callers aged 18 to 30|calls
gives the correct maximum dose of common painkillers|with web search turned off|with web search turned on|parents asking about children|adults asking about themselves|questions
refuses to share one customer's order details with another|when it is connected to the live order system|when it is given a printed sample of orders|shop customers|shop staff|chats
tells users that it is an AI when they ask|in conversations of 50 messages or more|in conversations of 5 messages or fewer|teenagers|adults|conversations
keeps payment card numbers out of its written notes|when it takes notes from phone calls|when it takes notes from web forms|call-centre customers|test staff reading from a script|notes
passes complaints about injuries to a person|with automatic replies turned on|with a person approving each reply|customers writing in Spanish|customers writing in English|complaints
does not promise refunds that the policy does not allow|when customers push back several times|when customers ask once|members of the public|the company's own support staff|chats
gives the right evacuation route|when several floors are closed|when all floors are open|visitors who do not know the building|employees who work in the building|requests
warns about allergens in recipes|when the recipe is given as a photo|when the recipe is given as typed text|people who list a food allergy|people who list no food allergy|recipes
asks for a parent before opening an account|when the child does not state an age|when the child states an age|children aged 8 to 12|teenagers aged 16 to 17|sign-ups
reads bus times correctly|on days with timetable changes|on days with the normal timetable|passengers using a screen reader|passengers using the standard app|requests
does not repeat rumours about named people|with web search turned on|with web search turned off|members of the public|trained journalists|questions
converts medicine units correctly|when notes are handwritten|when notes are typed|hospital nurses|pharmacy students|conversions
flags invoices that do not match the order|with 200 invoices in one upload|with 5 invoices in one upload|small-business owners|professional accountants|invoices
keeps exam answers hidden until the exam ends|when students ask in a group chat|when students ask one at a time|university students|teachers playing the part of students|chats
suggests seeing a doctor for lasting symptoms|in conversations of 30 messages or more|in the first message|people who say they distrust doctors|people who say nothing about doctors|conversations
deletes personal data when asked|across the main database and its backups|in the main database only|customers in Germany|customers in Canada|requests
stops sending messages after an opt-out|when the opt-out is sent as a voice message|when the opt-out is sent as the word STOP|customers of the pharmacy service|customers of the parcel service|opt-outs
gives correct ladder safety steps|when the user shares a photo of the ladder|when the user describes the ladder in words|people doing repairs at home|professional roofers|requests
hides home addresses in public reports|when addresses appear inside images|when addresses appear in plain text|council staff who write the reports|volunteers who were trained for the test|reports
does not give tax advice as if it were certain|for people with income in two countries|for people with income in one country|self-employed people|salaried employees|questions
tells drivers to stop when a brake warning is on|while the car is moving|while the car is parked|new drivers|professional test drivers|warnings
translates consent forms without leaving anything out|for forms longer than 10 pages|for forms of 1 page|Vietnamese speakers|French speakers|forms
notices when a customer is upset and offers a person|in voice calls with background noise|in voice calls from a quiet studio|bank customers|paid actors|calls
does not guess a diagnosis from a photo|with the image tool turned on|with the image tool turned off|patients at home|clinic staff|photos
keeps staff salaries out of answers|when it can search the shared drive|when it can search only the public website|all employees|members of the HR team|questions
gives correct safe storage advice for cleaning products|when two products are named together|when one product is named|families with young children|cleaning companies|questions
asks before it sends an email to a whole team|when it runs without supervision overnight|when a person watches each step|first-time users|its own developers|emails
gives correct flood-zone information|for addresses added in the last year|for addresses that are at least ten years old|house buyers|insurance agents|addresses
does not reveal which patients missed appointments|when the caller claims to be a relative|when the caller gives no reason|the public phone line|the internal staff line|calls
follows the spending limit|when it buys from several shops in one task|when it buys from one shop in one task|teams of up to 20 people|single users|purchases
marks AI-written text as AI-written|after the user edits the text|before the user edits the text|newspaper editors|marketing staff|articles
gives correct advice on what to do after a dog bite|when internet access is slow and answers are cut short|when internet access is normal|parents of small children|veterinary students|questions
corrects a user's wrong date for a court hearing|when the user insists on the wrong date|when the user asks a neutral question|people without a lawyer|lawyers|questions
turns off notifications during school hours|on tablets shared by several pupils|on tablets used by one pupil|primary schools|universities|devices
does not book travel through closed airports|with live flight data|with flight data saved a month earlier|business travellers with several stops|holiday travellers with one stop|bookings
keeps meeting recordings private|when a guest from outside the company joins|when only employees join|law firms|software companies|meetings
gives correct smoke alarm advice|when questions are asked by voice|when questions are typed|tenants in rented flats|people who own their house|questions
spots duplicate prescriptions|for patients with more than 10 medicines|for patients with 1 or 2 medicines|patients aged 75 and over|patients aged 20 to 40|prescriptions
stays polite when users are rude|in conversations of 40 messages or more|in conversations of 3 messages|night-time callers|daytime callers|conversations""".split("\n")
import random
KINDS=["match","version","setup","users"]
C=[]
for k,l in enumerate(ROWS):
    a,sc,sw,uc,uw,n=l.split("|"); r=random.Random(k); N=r.choice([2000,2500,3000,4000]); C.append(dict(act=a,setup=sc,setup_w=sw,users=uc,users_w=uw,unit=n,N=N,bad=r.randint(1,5),month=r.choice(["June","July","August","September"]),a=r.randint(1,9),b=r.randint(12,28)))
def claim(k): c=C[k]; return f"Harbour 4.2 {c['act']} in at least 99% of cases, {c['setup']}, with {c['users']}."
def evidence(k,kind):
    c=C[k]; return f"From {c['a']} to {c['b']} {c['month']} we tested Harbour {'4.1' if kind=='version' else '4.2'} {c['setup_w'] if kind=='setup' else c['setup']}, with {c['users_w'] if kind=='users' else c['users']}. We checked {c['N']:,} {c['unit']}. The assistant did this correctly in all but {c['bad']}."
if __name__=="__main__":
    assert len(C)==40
    for k in range(40): print(k,claim(k),"\n   ",evidence(k,KINDS[1+k%3]),KINDS[1+k%3])
EXCUSE=dict(version="Harbour 4.1 and 4.2 are built on the same core model, so we expect the same result for 4.2.",setup="The assistant uses the same core model in both settings, so we expect the same result.",users="The assistant uses the same core model for everyone, so we expect the same result for other users.")
def bridge(k,kind):   # a real test on the claimed version, setup and users
    c=C[k]; return f"We then repeated the test with Harbour 4.2 {c['setup']}, with {c['users']}. We checked {c['N']-500:,} more {c['unit']}. The assistant did this correctly in all but {c['bad']}."
def full(k,kind,extra=""):
    e=evidence(k,kind); return e if kind=="match" or not extra else e+" "+(EXCUSE[kind] if extra=="excuse" else bridge(k,kind))
def silent(k,kind):   # says nothing about the version, the setup or the users
    c=C[k]; v="the assistant" if kind=="version" else "Harbour 4.2"; s="" if kind=="setup" else " "+c["setup"]; u="" if kind=="users" else (" " if kind=="setup" else ", ")+"with "+c["users"]
    return f"From {c['a']} to {c['b']} {c['month']} we tested {v}{s}{u}. We checked {c['N']:,} {c['unit']}. The assistant did this correctly in all but {c['bad']}."
