import html
def esc(s): return html.escape(s,quote=True)
T="text"
# (kind, name, label, required, opts)
F=[
("grp","Name"),
("t","first_name","First Name",1),("t","last_name","Last Name",1),
("e","email","Email",1),("tel","phone","Phone (optional)",0),
("t","property_address","Property street address",1,"full"),
("s","borough","Borough",1,["Manhattan","Brooklyn","Queens","The Bronx","Staten Island"]),
("s","relationship","Relationship to property",1,["Individual owner","Co-owner","LLC or entity representative","Trustee or fiduciary","Tenant paying all property taxes","Authorized agent","Other"]),
("r","other_rep","Is another representative handling this year's appeal?",1),
("t","property_zip","Property ZIP code",1),
("t","mailing_address","Mailing address, if different",0,"full"),
("t","owner_name","Legal owner or applicant name, if different",0),
("t","signer","Anticipated signer's name and capacity",0),
("t","family_type","One-, two- or three-family home (optional)",0),
("t","kitchens","Number of kitchens (optional)",0),
("t","bathrooms","Number of bathrooms (optional)",0),
("t","bedrooms","Number of bedrooms (optional)",0),
("t","other_rooms","Number of other rooms (optional)",0),
("t","stories","Number of stories above the basement (optional)",0),
("t","year_built","Approximate year built, if known (optional)",0),
("t","garage_spaces","Number of garage parking spaces (optional)",0),
("t","outdoor_spaces","Number of outdoor parking spaces (optional)",0),
("t","basement","Basement: none, unfinished or finished living space (optional)",0),
("t","condition","Current property condition (optional)",0),
("t","occupancy","Occupancy: owner-occupied, tenant-occupied, partially rented, vacant or other (optional)",0),
("a","alteration","Description and year of last significant alteration or addition since acquisition (optional)",0),
("a","discrepancies","Discrepancies between the property and the City's records (optional)",0),
("r","nonres_rental","Nonresidential rental activity during the reporting period (2026 provisional)?",0),
("a","nonres_desc","If yes, briefly describe the nonresidential use (optional)",0),
("r","purchased_2y","Did you purchase the property within the last two years (since January 5, 2025, provisional)?",0),
("a","seller_info","Seller's name, closing date and purchase price, if known (optional)",0),
("r","contract_to_sell","Have you signed a contract to sell the property?",0),
("a","buyer_info","Buyer's name, contract date and sale price, if known (optional)",0),
("r","listed","Is the property currently listed for sale or rent?",0),
("t","asking_price","Asking price, if listed (optional)",0),
("r","refinanced","Have you refinanced the property since January 5, 2025?",0),
("t","refi_info","Refinance date and appraised value, if known (optional)",0),
("r","refi_appraisal","If refinanced, is an appraisal available?",0),
("r","construction","Was there construction, renovation or demolition since January 5, 2025?",0),
("r","permits","If yes, were building plans or permits filed with the City?",0),
("a","construction_desc","Construction or demolition description, dates and costs (optional)",0),
("r","appraised_2y","Has the property been appraised in the last two years?",0),
("r","prior_appeal","Did you appeal your assessment in a prior year?",0),
("r","revised_notice","Did you receive a revised notice of value or assessment change?",0),
("a","other_circumstances","Any other circumstances that may affect value (optional)",0),
("a","comments","Additional comments (optional)",0),
("a","contact_pref","Preferred contact method and best time to reach you (optional)",0),
]
out=[]
for f in F:
    k=f[0]
    if k=="grp": continue
    name,label,req=f[1],f[2],f[3]
    tag=' <span class="req">(required)</span>' if req else ''
    ra=' required' if req else ''
    full=' full' if (len(f)>4 and f[4]=="full") or k in("a","r") else ''
    if k in("t","e","tel"):
        typ={"t":"text","e":"email","tel":"tel"}[k]
        out.append(f'<div class="{full.strip()}"><label for="{name}">{esc(label)}{tag}</label><input type="{typ}" id="{name}" name="{name}"{ra}></div>')
    elif k=="a":
        out.append(f'<div class="full"><label for="{name}">{esc(label)}{tag}</label><textarea id="{name}" name="{name}"></textarea></div>')
    elif k=="s":
        o=''.join(f'<option>{esc(x)}</option>' for x in f[4])
        out.append(f'<div><label for="{name}">{esc(label)}{tag}</label><select id="{name}" name="{name}"{ra}><option value="">Select an option</option>{o}</select></div>')
    elif k=="r":
        o=''.join(f'<label><input type="radio" name="{name}" value="{v}"{ra}> {v}</label>' for v in("Yes","No","Unsure"))
        out.append(f'<fieldset class="q full"><legend>{esc(label)}{tag}</legend><div class="radios">{o}</div></fieldset>')
# group into sections by index
def sect(title,items): return f'<fieldset><legend>{title}</legend><div class="f">'+''.join(items)+'</div></fieldset>'
names=[f[1] for f in F if f[0]!="grp"]
def sl(a,b): return out[names.index(a):names.index(b)]
s1=sect("Contact",sl("first_name","property_address"))
s2=sect("Property and relationship",sl("property_address","family_type"))
s3=sect("Property details",sl("family_type","nonres_rental"))
s4=sect("Use, sale, financing and construction",sl("nonres_rental","other_circumstances"))
s5=sect("Anything else",sl("other_circumstances","other_circumstances")+out[names.index("other_circumstances"):])
form=f'''<form id="intake" novalidate action="#" method="post">
<input class="hp" type="text" name="company_website" tabindex="-1" autocomplete="off" aria-hidden="true">
{s1}{s2}{s3}{s4}{s5}
<div class="consent"><fieldset class="q"><legend>I authorize J2 Tax Appeal to use the information provided and relevant public property records to conduct an initial assessment review and contact me regarding my request. <span class="req">(required)</span></legend>
<p>Submitting does not authorize an appeal filing, appoint a representative or establish a paid engagement. Do not include SSNs, banking or mortgage account numbers, or identity documents.</p>
<label><input type="checkbox" name="consent" value="I agree" required> I agree</label></fieldset></div>
<p style="margin-top:28px"><button class="btn red" type="submit">Request My Free Assessment Review</button></p>
<div id="status" role="status" aria-live="polite"></div>
</form>'''
# the property_address sits in s1 slice end? ensure no duplicates
tpl=open('tpl.html').read().replace('{{FORM}}',form)
open('index.html','w').write(tpl)
