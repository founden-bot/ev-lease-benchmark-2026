"""Reproduce the 14 December 2026 EVLease.net tables. Python 3 standard library."""
from collections import defaultdict, Counter
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from statistics import median
from pathlib import Path
from urllib.parse import urlparse
root = Path(__file__).resolve().parent
day = "2026-12-14"
site = "https://evlease.net/"
private, business, scheme, charger = [site+p for p in ("private-lease","business-lease","salary-sacrifice","ev-chargers")]
with (root/"observations.csv").open(newline="", encoding="utf-8") as f:
    data = list(csv.DictReader(f))
assert len(data)==len(set(x["listing"] for x in data))==651
money = lambda value: D(value).quantize(D("0.01"), rounding=ROUND_HALF_UP)
for x in data:
    assert x["read_at"][:10]==day and urlparse(x["source"]).scheme=="https"
    assert x["comparison"] in [private,business,scheme,charger]
    if x["upfront_basis"] in ("additional","first_included"):
        n=int(x["months"])
        total=D(x["upfront"])+D(x["advertised"])*(n-(x["upfront_basis"]=="first_included"))
        assert total==D(x["payment_sum"]) and money(total/n)==D(x["effective_monthly"])
    else:
        assert not any(x[k] for k in ("upfront","payment_sum","effective_monthly"))
leases=[x for x in data if x["product"]!="ev-charger"]
known=[x for x in leases if x["effective_monthly"]]
assert len(known)==187 and len(leases)==645
catalog=[]
def write(name,rows):
    rows=list(rows)
    assert rows, name
    with (root/(name+".csv")).open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return rows
def study(name,title,rows,basis="observations.csv"):
    rows=write(name,rows)
    assert all(r["comparison"] in (private,business,scheme,charger) for r in rows)
    catalog.append(dict(file=name+".csv",question=title,rows=len(rows),basis=basis,comparison=" ".join(sorted(set(x["comparison"] for x in rows)))))
def groups(seq,columns):
    idx=defaultdict(list)
    for x in seq:
        idx[tuple(x[k] for k in columns)].append(x)
    for key in sorted(idx):
        yield dict(zip(columns,key)),idx[key]
common=["market","product","currency","pricing","upfront_basis"]
def distributions(seq,by,amount):
    for k,g in groups(seq,common+by):
        ordered=sorted(g,key=lambda x:(D(x[amount]),x["listing"]))
        values=[D(x[amount]) for x in ordered]
        yield dict(**k,listings=len(g),models=len(set(x["model"] for x in g)),measure=amount,
                   minimum=values[0],median=money(median(values)),maximum=values[-1],
                   example_low=ordered[0]["listing"],example_high=ordered[-1]["listing"],comparison=g[0]["comparison"])
def select(x,fields):
    return {k:x[k] for k in fields.split()}
study("01-disclosure","Which markets disclose enough information for a payment comparison?",
      (dict(**k,listings=len(g),months_given=sum(bool(x["months"]) for x in g),
            km_given=sum(bool(x["km_per_year"]) for x in g),initial_amount_given=sum(bool(x["upfront"]) for x in g),
            effective_possible=sum(bool(x["effective_monthly"]) for x in g),
            explicit_zero_initial=sum(x["upfront"]!="" and D(x["upfront"])==0 for x in g),
            comparison=g[0]["comparison"]) for k,g in groups(leases,common[:3])))
study("02-advertised","How do advertised amounts vary on each pricing basis?",distributions(leases,[],"advertised"))
study("03-initial-cash","How much cash is quoted up front by contract length?",distributions(known,["months"],"upfront"))
study("04-payment-gap","How much does allocating the initial amount change each monthly figure?",
      (dict(**select(x,"listing market model currency months upfront_basis upfront advertised effective_monthly"),
            monthly_gap=money(D(x["effective_monthly"])-D(x["advertised"])),
            initial_share_pct=money(100*D(x["upfront"])/D(x["payment_sum"])),comparison=x["comparison"]) for x in known))
study("05-term","What monthly payments are observable at each term?",distributions(known,["months"],"effective_monthly"))
study("06-distance","What annual allowances accompany each payment band?",distributions([x for x in known if x["km_per_year"]],["km_per_year"],"effective_monthly"))
study("07-committed-payments","What is the full stream of quoted payments for each model and term?",distributions(known,["model","months"],"payment_sum"))
study("08-matched-spread","How wide is the spread within model, term and mileage?",
      (dict(**r,spread=money(r["maximum"]-r["minimum"])) for r in distributions([x for x in known if x["km_per_year"]],["model","months","km_per_year"],"effective_monthly") if r["listings"]>1))
def ranks():
    for k,g in groups(known,common+["months","km_per_year"]):
        if len(g)<2 or not k["km_per_year"]:continue
        for x in g:
            rank=lambda field: 1+sum(D(y[field])<D(x[field]) for y in g)
            yield dict(**k,**select(x,"listing model advertised effective_monthly"),pool=len(g),
                       advertised_rank=rank("advertised"),adjusted_rank=rank("effective_monthly"),
                       places_gained=rank("advertised")-rank("effective_monthly"),comparison=x["comparison"])
study("09-ranking","Which deals move when upfront costs enter the monthly comparison?",ranks())
study("10-allowance-cost","How much is paid per 1,000 km of annual allowance?",
      (dict(**select(x,"listing market model currency months km_per_year payment_sum"),
            cost_per_1000_km=money(D(x["payment_sum"])*12000/(D(x["months"])*D(x["km_per_year"]))),comparison=x["comparison"]) for x in known if x["km_per_year"]))
study("11-provider-coverage","How many models does each source cover, and where are upfront costs missing?",
      (dict(**k,listings=len(g),models=len(set(x["model"] for x in g)),missing_initial_amount=sum(not x["upfront"] for x in g),
            dated_expiries=sum(bool(x["expiry"]) for x in g),comparison=g[0]["comparison"]) for k,g in groups(leases,["market","provider","product"])))
study("12-product-availability","Where does the same model appear across markets and contract types?",
      (dict(**k,markets=len(set(x["market"] for x in g)),country_codes=" ".join(sorted(set(x["market"] for x in g))),
            listings=len(g),comparison=g[0]["comparison"]) for k,g in groups(leases,["model","product"])))
study("13-uk-initial-rent","What does the UK initial rental replace?",
      (dict(**select(x,"listing model currency advertised upfront months"),remaining_rents=int(x["months"])-1,
            **select(x,"payment_sum effective_monthly comparison")) for x in known if x["market"]=="UK"))
study("14-us-drive-off","Which US amounts are standardized and which disclose an initial payment?",
      (select(x,"listing model variant pricing advertised currency months km_per_year upfront_basis upfront payment_sum expiry source comparison") for x in leases if x["market"]=="US"))
study("15-de-prices","What do private and business advertisers quote for each model in Germany?",
      distributions([x for x in leases if x["market"]=="DE"],["model"],"advertised"))
study("16-expiring","Which offers carry a dated expiry at the snapshot?",
      (select(x,"listing market model product expiry advertised currency pricing notes source comparison") for x in sorted(leases,key=lambda x:x["expiry"]) if x["expiry"]))
study("17-charger-prices","What is advertised for home charging hardware before installation checks?",
      (select(x,"listing market model variant provider currency pricing advertised source read_at comparison") for x in data if x["product"]=="ev-charger"))
# Statutory illustrations use round inputs, never proxies for vehicle list prices.
def rule(name,title,rows,source,link):
    study(name,title,(dict(**r,source=source,checked=day,comparison=link) for r in rows),"illustration from cited policy")
nl="https://zoek.officielebekendmakingen.nl/kst-36848-55.html"
def addition(value,pct):
    return money((D(min(30000,value))*pct+D(max(0,value-30000))*22)/100)
rule("18-nl-bijtelling","How does first admission year change a Dutch BEV taxable addition?",
    (dict(fiscal_value_eur=v,annual_addition_2026_eur=addition(v,18),annual_addition_2027_eur=addition(v,20),
          increase_eur=addition(v,20)-addition(v,18)) for v in range(15000,100001,2500)),nl,business)
rule("19-uk-bik","What does a one-point rate change add to the UK taxable company-car benefit?",
    (dict(p11d_gbp=v,benefit_2026_27_gbp=money(D(v)*D(".04")),benefit_2027_28_gbp=money(D(v)*D(".05")),
          additional_benefit_gbp=money(D(v)*D(".01"))) for v in range(15000,100001,2500)),
    "https://www.legislation.gov.uk/ukpga/2023/1/section/11",scheme)
rule("20-be-deductibility","What share of qualifying Belgian business EV costs remains deductible by acquisition year?",
    (dict(acquisition_year=y,ceiling_pct=p,eligible_expense_eur=1000,deductible_ceiling_eur=money(D(p)*10))
     for y,p in zip(range(2026,2032),["100","95","90","82.5","75","67.5"])),
    "https://finances.belgium.be/sites/default/files/downloads/000-circulaire-verdissement-fiscal-mobilite.pdf#page=5",business)
rule("21-no-vat-proposal","How would the proposed Norwegian exemption threshold affect a battery car purchase?",
    (dict(net_purchase_nok=v,vat_2026_nok=max(0,v-300000)//4,proposed_vat_2027_nok=max(0,v-150000)//4,
          proposed_extra_nok=(max(0,v-150000)-max(0,v-300000))//4) for v in range(100000,850001,25000)),
    "https://www.regjeringen.no/no/aktuelt/esa-har-godkjent-merverdiavgiftsfritaket-for-elbiler-ut-2027/id3192554/",private)
rule("22-de-private-use","Where does the German private-use valuation change for newly acquired pure electric company cars?",
    (dict(gross_list_eur=v,acquisition_period="2026-2027",taxable_monthly_base_eur=money(D(v)*D(".0025" if v<=100000 else ".005")))
     for v in sorted(set(range(20000,130001,5000))|{99600,100400})), "https://www.gesetze-im-internet.de/estg/__6.html",business)
# Each tier is a separate case. A cap is a maximum, even with no other aid.
li="https://www.psegliny.com/saveenergyandmoney/GreenEnergy/EV/ResidentialCustomers/-/media/E65F8958000443BA8A282EB79714F7F5.ashx"
la="https://www.ladwp.com/residential-services/programs-and-rebates-residential/electric-vehicles/residential-ev-charger-rebate-program-faqs"
uk="https://www.gov.uk/electric-vehicle-chargepoint-grant-household"
ie="https://www.seai.ie/grants/electric-vehicle-grants/electric-vehicle-charging/electric-vehicle-home-charger-grant"
us="https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-obbb"
def incentive(name,area,currency,tier,cap,share,basis,condition,timing,source,detail=""):
    return dict(program=name,territory=area,currency=currency,tier=tier,maximum=cap,ceiling_pct_of_eligible_cost=share,
                basis=basis,conditions=condition,timing=timing,source=source,related_source=detail,checked=day,comparison=charger)
rules=[
    incentive("30C","United States","USD","post-sunset",0,0,"closed","New equipment first put in service after 30 June 2026 is outside this credit.","Service date controls even if ordered earlier.",us),
    incentive("OZEV","UK","GBP","residential",500,75,"equipment and installation","Eligible renters and flat owners with dedicated private parking, permission and an eligible vehicle. One socket. Use an authorised installer.","Approval before work. Funding to 31 March 2027.",uk,"https://www.gov.uk/guidance/changes-to-electric-vehicle-chargepoint-grant-schemes-from-1-april-2026"),
    incentive("SEAI","Ireland","EUR","home",300,100,"equipment and installation","Eligible smart charger and private off-street parking. Use a Safe Electric registered contractor. Check past aid at this address.","Get the offer before incurring costs. Complete and return proof within six months.",ie)]
for tier,amount,extra in [("standard",100,""),("enhanced",400," Requires qualifying disadvantaged community or Household Assistance status.")]:
    rules.append(incentive("PSEG Long Island","US-NY service area","USD",tier,amount,100,"equipment","Residential account. New qualifying smart Level 2 product on the EPRI list at purchase. Licensed contractor, proof of purchase and installation required."+extra,"2026 funding subject to availability. Purchase and installation from 1 January 2026.",li))
for tier,amount,extra in [("standard",1000,""),("enhanced",1500," Requires EZ-SAVE or Lifeline eligibility.")]:
    rules.append(incentive("LADWP","US-CA service area","USD",tier,amount,100,"equipment and installation","Active residential account with eligible new networked Level 2 charger. Deduct other incentives. Licensed electrician for installation claims."+extra,"Install first. Apply within 12 months of purchase or six months of installation for an installation-only claim.",la))
study("23-home-incentives","Where is a home charging incentive available and which costs count?",rules,"program rules, conditions and limits")
def cases():
    for x in rules:
        for unit,labour in [(0,550),(100,300),(200,400),(400,0),(400,300),(600,500),(800,800),(1200,1100)]:
            if x["program"] in ("OZEV","SEAI") and min(unit,labour)==0: continue
            eligible=unit if x["basis"]=="equipment" else unit+labour
            if x["basis"]=="closed": eligible=0
            limit=money(min(D(x["maximum"]),D(eligible)*x["ceiling_pct_of_eligible_cost"]/100))
            yield dict(**select(x,"program tier currency"),assumed_equipment=unit,assumed_installation=labour,
                       ceiling=limit,cost_if_full_award=money(unit+labour-limit),**select(x,"source checked comparison"))
study("24-rebate-ceilings","How much of a sample invoice could a program cover in isolation?",cases(),"hypothetical invoices under table 23, zero other aid")
study("25-lease-bundles","How does equipment bundled into a lease affect eligibility?",
      [dict(program=program,bundle=case,check=check,source=source,checked=day,comparison=charger) for program,case,check,source in [
       ("OZEV","Charger supplied with lease","At least six months on the vehicle lease. Confirm chargepoint ownership transfer, itemised VAT-inclusive costs and compliant warranty before installation.",uk+"/eligibility"),
       ("PSEG Long Island","Free charger","No paid equipment cost to claim. Installation expense alone is outside the hardware rebate.",li),
       ("LADWP","Free charger","A qualifying installation by a licensed electrician may still count. Keep the installation invoice and check the installation-only deadline.",la),
       ("30C","Installation after 30 June 2026","Bundling does not extend the federal service deadline.",us)]],"source-specific checks")
write("manifest",catalog)
assert len(catalog)==25
print("Verified",len(data),"observations,",len(known),"comparable payment streams,",len(catalog),"studies and",sum(x["rows"] for x in catalog),"study rows")
