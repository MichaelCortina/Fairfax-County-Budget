"""Builds site/index.html (General Fund page) from data/general_fund.py and the template."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/"data"))
from general_fund import *
Y=list(range(2018,2028))
B="https://www.fairfaxcounty.gov/budget/sites/budget/files/Assets/"
docs={
2018:[B+"documents/fy2018/adopted/overview.pdf",B+"documents/fy2018/adopted/volume1.pdf",B+"documents/fy2018/adopted/volume2.pdf",B+"documents/fy2018/adopted/CIP.pdf",B+"documents/fy2018/adopted/volume1/where_from_pie_chart.pdf",B+"documents/fy2018/adopted/volume1/where_goes_pie_chart.pdf"],
2019:[B+"documents/fy2019/adopted/overview.pdf",B+"documents/fy2019/adopted/volume1.pdf",B+"documents/fy2019/adopted/volume2.pdf",B+"documents/fy2019/adopted/cip/cip.pdf",B+"documents/fy2019/adopted/volume1/where_from_pie_chart.pdf",B+"documents/fy2019/adopted/volume1/where_goes_pie_chart.pdf"],
2020:[B+"documents/fy2020/adopted/overview.pdf",B+"documents/fy2020/adopted/volume1.pdf",B+"documents/fy2020/adopted/volume2.pdf",B+"documents/fy2020/adopted/CIP.pdf",B+"documents/fy2020/adopted/volume1/where_from_pie_chart.pdf",B+"documents/fy2020/adopted/volume1/where_goes_pie_chart.pdf"],
2021:[B+"documents/fy2021/Adopted/overview.pdf",B+"documents/fy2021/adopted/volume1.pdf",B+"documents/fy2021/adopted/volume2.pdf",B+"documents/fy2021/Adopted/CIP.pdf",B+"documents/fy2021/Adopted/volume1/where-it-comes-from.pdf",B+"documents/fy2021/Adopted/volume1/where-it-goes.pdf"],
2022:[B+"documents/fy2022/Adopted/overview.pdf","https://www.fairfaxcounty.gov/budget/sites/budget/files/assets/documents/fy2022/adopted/volume1.pdf",B+"documents/fy2022/adopted/volume2.pdf",B+"documents/fy2022/adopted/CIP.pdf",B+"documents/fy2022/adopted/volume1/Pie-Chart-Where-it-Comes-From.pdf",B+"documents/fy2022/adopted/volume1/Pie-Chart-Where-it-Goes.pdf"],
2023:[B+"documents/fy2023/adopted/overview.pdf",B+"documents/fy2023/adopted/volume%201.pdf",B+"documents/fy2023/adopted/volume2.pdf",B+"documents/fy2023/adopted/CIP.pdf",B+"documents/fy2023/adopted/volume1/Pie%20Chart%20Where%20it%20Comes%20From.pdf",B+"documents/fy2023/adopted/volume1/Pie%20Chart%20Where%20it%20Goes%20BFFx.pdf"],
2024:[B+"documents/fy2024/adopted/overview.pdf",B+"documents/fy2024/adopted/volume%201.pdf",B+"documents/fy2024/adopted/volume%202.pdf",B+"documents/fy2024/adopted/CIP.pdf",B+"documents/fy2024/adopted/volume1/Pie%20Chart%20Where%20it%20Comes%20From.pdf",B+"documents/fy2024/adopted/volume1/Pie%20Chart%20Where%20it%20Goes.pdf"],
2025:[B+"Documents/fy2025/adopted/Overview.pdf",B+"Documents/fy2025/adopted/Volume%201.pdf",B+"Documents/fy2025/adopted/Volume%202.pdf","https://www.fairfaxcounty.gov/budget/fy-2025-fy-2029-adopted-capital-improvement-program-cip",B+"Documents/fy2025/adopted/volume1/Pie%20Chart%20Where%20it%20Comes%20From.pdf",B+"Documents/fy2025/adopted/volume1/Pie%20Chart%20Where%20it%20Goes.pdf"],
2026:[B+"Documents/fy2026/adopted/Overview.pdf",B+"Documents/fy2026/adopted/Volume%201.pdf",B+"Documents/fy2026/adopted/Volume%202.pdf",B+"Documents/fy2026/advertised/CIP.pdf",B+"Documents/fy2026/adopted/volume1/Pie%20Chart%20Where%20it%20Comes%20From.pdf",B+"Documents/fy2026/adopted/volume1/Pie%20Chart%20Where%20it%20Goes.pdf"],
2027:[B+"documents/fy2027/adopted/Overview.pdf",B+"documents/fy2027/adopted/volume%201.pdf",B+"documents/fy2027/adopted/volume%202.pdf",B+"documents/fy2027/adopted/CIP.pdf",B+"documents/fy2027/adopted/volume1/Pie%20Chart%20Where%20it%20Comes%20From.pdf",B+"documents/fy2027/adopted/volume1/Pie%20Chart%20Where%20it%20Goes.pdf"],
}
hw={2018:[130.4,203.9,29.8,59.3,26.5],2019:[135.4,218.4,31.1,62.4,18.3],2020:[146.6,146.2,117.2,65.6,18.3],2021:[147.6,147.7,83.2,67.7,50.1],2022:[148.7,147.7,86.4,72.6,50.2],2023:[165.2,156.6,98.7,83.1,46.2],2024:[176.0,168.2,106.3,87.9,47.0],2025:[181.4,172.6,109.9,90.8,48.3],2026:[184.4,180.3,116.4,92.4,49.2],2027:[190.6,185.7,128.0,95.3,45.2]}
parks={2018:[24.6,28.4],2019:[26.6,29.4],2020:[27.7,30.3],2021:[27.4,30.3],2022:[27.8,30.6],2023:[30.7,32.0],2024:[34.3,34.0],2025:[36.1,35.0],2026:[36.8,36.5],2027:[72.8,37.5]}
courts={2018:[19.5,11.4,8.0],2019:[20.0,11.8,8.3],2020:[20.6,12.4,8.8],2021:[20.6,12.5,10.2],2022:[20.8,12.8,13.9],2023:[22.0,13.4,14.8],2024:[23.6,14.4,16.2],2025:[25.0,15.0,17.0],2026:[26.2,15.4,18.4],2027:[30.3,15.9,18.2]}
pw={2018:[58.0,19.3],2019:[59.2,19.6],2020:[58.7,20.3],2021:[59.4,20.3],2022:[61.5,20.6],2023:[61.4,17.8],2024:[66.9,19.9],2025:[67.3,20.2],2026:[73.1,20.2],2027:[76.2,20.8]}

F="https://www.fairfaxcounty.gov/budget/sites/budget/files/Assets/"
def pa_old(y): return {k:F+f"documents/fy{y}/adopted/volume1/{v}" for k,v in dict(le="leg_exec_pa.pdf",ja="judicial_admin_pa.pdf",ps="public_safety_pa.pdf",pw="public_works_pa.pdf",hw="health_welfare_pa.pdf",pl="parks_pa.pdf",cd="com_dev_pa.pdf",eb="89.pdf").items()}
def pa_dash(y): return {k:F+f"documents/fy{y}/Adopted/volume1/{v}" for k,v in dict(le="Legislative-Executive-Functions-Central-Services-Program-Area.pdf",ja="Judicial-Admin-Program-Area.pdf",ps="Public-Safety-Program-Area.pdf",pw="Public-Works-Program-Area.pdf",hw="Health-and-Welfare-Program-Area.pdf",pl="Parks-Rec-and-Library-Program-Area.pdf",cd="Community-Development-Program-Area.pdf",eb="89.pdf").items()}
def pa_sp(y,D): 
    d={k:F+f"{D}/fy{y}/adopted/volume1/{v}" for k,v in dict(le="Legislative-Executive%20Functions%20Central%20Services%20Program%20Area.pdf",ja="Judicial%20Admin%20Program%20Area.pdf",ps="Public%20Safety%20Program%20Area.pdf",pw="Public%20Works%20Program%20Area.pdf",hw="Health%20and%20Welfare%20Program%20Area.pdf",pl="Parks%20Rec%20and%20Library%20Program%20Area.pdf",cd="Community%20Development%20Program%20Area.pdf").items()}
    d["eb"]=F+f"documents/fy{y}/adopted/volume1/89.pdf"; return d
CH={2018:pa_old(2018),2019:pa_old(2019),2020:pa_old(2020),2021:pa_dash(2021),2022:pa_dash(2022),
    2023:pa_sp(2023,"documents"),2024:pa_sp(2024,"documents"),2025:pa_sp(2025,"Documents"),2026:pa_sp(2026,"Documents"),2027:pa_sp(2027,"documents")}
CH[2022]["cd"]=F+"documents/fy2022/adopted/volume1/Community-Development-Program-Area.pdf"
ov={2018:("documents/fy2018/adopted/overview/15_General_Fund_Revenue_Overview.pdf","documents/fy2018/adopted/overview/16_General_Fund_Disbursement_Overview.pdf"),
 2019:("documents/fy2019/adopted/overview/15_General_Fund_Revenue_Overview.pdf","documents/fy2019/adopted/overview/16_General_Fund_Disbursement_Overview.pdf"),
 2020:("documents/fy2020/adopted/overview/15_General_Fund_Revenue_Overview.pdf","documents/fy2020/adopted/overview/16_General_Fund_Disbursement_Overview.pdf"),
 2021:("documents/fy2021/adopted/overview/gf-fund-revenue-overview.pdf","documents/fy2021/adopted/overview/gf-disbursement-overview.pdf"),
 2022:("documents/fy2022/adopted/overview/General-Fund-Revenue-Overview.pdf","documents/fy2022/adopted/overview/General-Fund-Disbursement-Overview.pdf"),
 2023:("documents/fy2023/adopted/overview/General%20Fund%20Revenue%20Overview.pdf","documents/fy2023/adopted/overview/General%20Fund%20Disbursement%20Overview.pdf"),
 2024:("Documents/fy2024/adopted/overview/General%20Fund%20Revenue%20Overview.pdf","Documents/fy2024/adopted/overview/General%20Fund%20Disbursement%20Overview.pdf"),
 2025:("Documents/fy2025/adopted/overview/General%20Fund%20Revenue%20Overview.pdf","Documents/fy2025/adopted/overview/General%20Fund%20Disbursement.pdf"),
 2026:("documents/fy2026/adopted/overview/General%20Fund%20Revenue%20Overview.pdf","Documents/fy2026/adopted/overview/General%20Fund%20Disbursement%20Overview.pdf"),
 2027:("documents/fy2027/adopted/overview/General%20Fund%20Revenue%20Overview.pdf","documents/fy2027/adopted/overview/General%20Fund%20Disbursement%20Overview.pdf")}
for y,(r,d) in ov.items(): CH[y]["rev"]=F+r; CH[y]["dis"]=F+d
D={}
for y in Y:
    if y<=2020: D[y]=[[c,v] for c,v in zip(D_OLD_CATS,disb_old[y]['vals'])]
    else: D[y]=[[c,v] for c,v in zip(D_CATS,disb[y]['vals'])]
out={"Y":Y,"RC":R_CATS,"R":{y:receipts[y]['vals'] for y in Y},"D":D,
 "SUB":{"schools":{"n":["Operating transfer","Debt service","School construction"],"v":[schools[y] for y in Y]},
        "safety":{"n":["Police","Fire and Rescue","Sheriff","Other public safety"],"v":[pubsafety[y] for y in Y]},
        "health":{"n":["Community Services Board","Family Services","Neighborhood & Community Services","Health Department","Other"],"v":[hw[y] for y in Y]},
        "works":{"n":["Facilities Management","Other public works"],"v":[pw[y] for y in Y]},
        "parks":{"n":["Park Authority","Public Library"],"v":[parks[y] for y in Y]},
        "courts":{"n":["Sheriff (courts)","Circuit Court","Other courts"],"v":[courts[y] for y in Y]},
        "local":{"n":["Sales tax","BPOL tax","Meals tax","Consumer utility taxes","Other local taxes"],"v":[[v or 0 for v in local_tax[y]] for y in Y]}},
 "DOCS":docs,"CH":CH}
s=json.dumps(out,separators=(',',':'),ensure_ascii=False)
t=(ROOT/'src'/'general_fund.template.html').read_text()
(ROOT/'site'/'index.html').write_text(t.replace('/*DATA*/null',s))

