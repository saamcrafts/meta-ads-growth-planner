"""Offline economics and portfolio check. Python 3. Read JSON on stdin or from a file."""
import json
import math
import sys

def finite(n, name):
    if isinstance(n, bool) or not isinstance(n, (int, float)) or not math.isfinite(n) or n < 0:
        raise ValueError(name + " must be a finite nonnegative number")
    return n

def evaluate(d):
    allowed = {"budget","value","retained","cost","reserve","yield_rate","event_cost",
               "capacity","target","basis","lanes","committed","observed_spend","observed_value"}
    if not isinstance(d,dict) or set(d)-allowed:
        raise ValueError("Check input keys against references/economics.md")
    for k in ["budget","value","retained","cost","reserve","yield_rate"]:
        if k not in d:
            raise ValueError("Missing " + k)
    for k in set(d)-{"lanes","basis"}:
        finite(d[k],k)
    b,v,r,c,z,q=[d[k] for k in ["budget","value","retained","cost","reserve","yield_rate"]]
    target=d.get("target")
    basis=d.get("basis","retained")
    if r>1 or q>1 or basis not in ("booked","retained") or target==0:
        raise ValueError("Use fractions in [0,1], booked or retained basis and a positive target if supplied")
    if ("observed_spend" in d) != ("observed_value" in d):
        raise ValueError("Supply both observations together")
    spent=d.get("observed_spend",0)
    committed=d.get("committed",0)
    available=max(0,b-spent-committed)
    gross=v*r-c
    max_cost=gross-z
    sales=v if basis=="booked" else v*r
    event_cost=d.get("event_cost",0)
    desired=q*max_cost-event_cost
    room=max(0,min(desired,q*sales/target) if target else desired)
    cap=d.get("capacity")
    # Remaining capacity is net of committed pipeline and organic demand.
    deploy=min(available,cap*room/q) if cap is not None and q>0 else available
    if room<=0:
        deploy=0
    res={"basis":basis,"pre_media_contribution_per_outcome":gross,
         "break_even_media_per_signal":q*gross-event_cost,
         "profit_constrained_media_per_outcome_before_event_cost":max_cost,
         "media_ceiling_per_signal":room,"unallocated":available,
         "screened_test_ceiling":deploy,"signals_at_ceiling_cost":deploy/room if room else None,
         "outcomes_at_ceiling_cost":deploy*q/room if room else None,
         "full_budget_value_target":b*target if target else None,
         "hold":deploy<=0,"overcommitment":max(0,spent+committed-b)}
    if target and "observed_spend" in d:
        res["needed_return_on_all_remaining_including_committed"]=max(0,b*target-d["observed_value"])/(b-spent) if b>spent else None
    if "lanes" in d:
        pairs=d["lanes"]
        if not isinstance(pairs,list) or not pairs or any(not isinstance(p,list) or len(p)!=2 for p in pairs):
            raise ValueError("Use a list of [fraction, scenario return] pairs")
        for a,t in pairs:
            finite(a,"share")
            finite(t,"return")
        if not math.isclose(sum(a for a,t in pairs),1.0,rel_tol=0,abs_tol=1e-8):
            raise ValueError("Shares must sum to one")
        res["portfolio_scenario"]=sum(a*t for a,t in pairs)
        if target and pairs[0][0]>0:
            res["first_lane_needed"]=max(0,target-sum(a*t for a,t in pairs[1:]))/pairs[0][0]
    return res

if __name__=="__main__":
    try:
        if len(sys.argv)>1:
            with open(sys.argv[1],encoding="utf-8-sig") as f:
                data=json.load(f)
        else:
            data=json.load(sys.stdin)
        print(json.dumps(evaluate(data),indent=2,allow_nan=False))
    except (ValueError,TypeError,OSError,OverflowError) as e:
        sys.exit("Invalid plan input - "+str(e))
