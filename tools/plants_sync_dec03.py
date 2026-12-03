# -*- coding: utf-8 -*-
"""3 Dec 2026: plant register sync from SolisCloud (Kris's account, 41 plants) after the 13 Nov register.
New plants with an inverter visible to Solar ESS are added to the private register (netlify/functions/docs/plants.json)
and the public code list (data/plant-codes.json, no names); postcodes are kept so installers can be matched by area.
Plants shown in SolisCloud without an inverter visible to Solar ESS (Wellness, Ban A-Chen, Ban Phu Din, Andaman
Foundation) were already left out of the 13 Nov register and stay out.
Idempotent. Run: python3 tools/plants_sync_dec03.py (the Plants pages read data/plant-codes.json, which already lists both plants)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NEW = [  # from SolisCloud station list + device list, 3 Dec 2026
 dict(code="SH-57180-16-01", platform="SolisCloud", postcode_check=False, name="Akao Homestay", station_id="1298491919451027500",
      plant_id="367F0A", area="Mae Suai", postcode="57180", province="Chiang Rai", pv_kwp=15.6, inverter_model="S6-EH1P16K03-NV-YD-L",
      inv_kw=16, phase="1P", battery=True, commissioned="25/11/2026", access="owner", model_src="device list",
      battery_kwh=64, offgrid=True, project_page="/homestay-chiangrai.html"),
 dict(code="SH-90110-10-02", platform="SolisCloud", postcode_check=False, name="Dr Bow Buddhachart", station_id="1298491919451033315",
      plant_id="3695EE", area="Khlong Hae, Hat Yai", postcode="90110", province="Songkhla", pv_kwp=7.8, inverter_model="S6-EH1P10K-L-PLUS",
      inv_kw=10, phase="1P", battery=True, commissioned="28/11/2026", access="owner", model_src="device list",
      battery_kwh=16.4, project_page="/hatyai-residential.html"),
]
TYPE = lambda p: "Hybrid with battery" if p["battery"] else "Grid-tied, no battery"  # the plants pages know these two types


def main():
    f = ROOT / "netlify/functions/docs/plants.json"
    reg = json.loads(f.read_text(encoding="utf-8"))
    have = {p["code"] for p in reg["items"]}
    for p in NEW:
        if p["code"] in have:
            reg["items"] = [p if x["code"] == p["code"] else x for x in reg["items"]]
        else:
            reg["items"].append(p)
    reg["items"].sort(key=lambda x: x["code"]); reg["updated"] = "2026-12-03"
    f.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    g = ROOT / "data/plant-codes.json"
    pc = json.loads(g.read_text(encoding="utf-8"))
    before = json.dumps(pc["plants"], sort_keys=True)
    pc["plants"] = [x for x in pc["plants"] if x["code"] not in {p["code"] for p in NEW}]
    for p in NEW:
        d, m, y = p["commissioned"].split("/")
        pc["plants"].append(dict(code=p["code"], platform=p["platform"], type=TYPE(p),
                                 postcode=p["postcode"], province=p["province"], country="TH", pv_kwp=p["pv_kwp"], inverter_kw=p["inv_kw"],
                                 inverter_model=p["inverter_model"], phase=p["phase"], battery=p["battery"], commissioned=f"{y}-{m}"))
    pc["plants"].sort(key=lambda x: x["code"])
    if json.dumps(pc["plants"], sort_keys=True) != before:  # already listed (2 Dec): leave the public file alone
        pc["updated"] = "2026-12-03"
        g.write_text(json.dumps(pc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"register: {len(reg['items'])} plants; public codes: {len(pc['plants'])}")


if __name__ == "__main__":
    main()
