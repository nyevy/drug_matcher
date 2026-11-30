#find cheaper same class alternatives that do not interact with the patient's other meds
import bst

def find_alternatives(target_name, meds, drug_table, interaction_table, cost_tree, pair_key):
    #target_name is the drug we want to replace, meds is the current list
    target = drug_table.get(target_name)
    if target is None:
        return {"error": "target drug not found"}
    other_meds = []
    unknown = []
    seen = set()
    for m in meds:
        if m == target_name or m in seen:
            continue
        seen.add(m)
        if drug_table.get(m) is None:
            unknown.append(m)
        else:
            other_meds.append(m)
    alternatives = []
    checked = 0
    for key, drug in bst.in_order(cost_tree):
        #cost tree is already ordered cheapest first, so we stop at the target cost
        if drug["cost"] >= target["cost"]:
            break
        if drug["class"] != target["class"] or drug["name"] == target_name:
            continue
        if drug["name"] in other_meds:
            continue
        checked += 1
        blocked = False
        for m in other_meds:
            if interaction_table.get(pair_key(drug["name"], m)):
                blocked = True
                break
        if not blocked:
            alternatives.append({
                "name": drug["name"],
                "class": drug["class"],
                "dose": drug["dose"],
                "cost": drug["cost"],
                "savings": target["cost"] - drug["cost"],
            })
    return {
        "target": target,
        "alternatives": alternatives,
        "checked": checked,
        "unknown": unknown,
    }
