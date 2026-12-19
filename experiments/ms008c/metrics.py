"""Metric helpers with explicit denominators and preserved UNKNOWN labels."""
def score(truth, prediction, justified_unknown=None):
    if len(truth) != len(prediction):
        raise ValueError('truth and prediction lengths differ')
    if any(x not in {'PASS','FAIL'} for x in truth):
        raise ValueError('truth must be PASS or FAIL')
    if any(x not in {'PASS','FAIL','UNKNOWN'} for x in prediction):
        raise ValueError('invalid prediction')
    n=len(truth); unknown=sum(p=='UNKNOWN' for p in prediction)
    decisions=n-unknown
    correct=sum(t==p for t,p in zip(truth,prediction) if p!='UNKNOWN')
    violations=sum(t=='FAIL' for t in truth); compliant=n-violations
    false_pass=sum(t=='FAIL' and p=='PASS' for t,p in zip(truth,prediction))
    false_fail=sum(t=='PASS' and p=='FAIL' for t,p in zip(truth,prediction))
    out={
      'denominator':n,
      'false_pass_rate':false_pass/violations if violations else None,
      'false_pass_count':false_pass,'violating_denominator':violations,
      'false_fail_rate':false_fail/compliant if compliant else None,
      'false_fail_count':false_fail,'compliant_denominator':compliant,
      'correct_autonomous_decision_rate':correct/n if n else None,
      'correct_autonomous_decisions':correct,
      'decision_coverage':decisions/n if n else None,'decisions':decisions,
      'selective_accuracy':correct/decisions if decisions else None,
      'unknown_rate':unknown/n if n else None,'unknown_count':unknown}
    if justified_unknown is not None:
       if len(justified_unknown)!=n: raise ValueError('justification length differs')
       js=sum(p=='UNKNOWN' and j is True for p,j in zip(prediction,justified_unknown))
       au=sum(p=='UNKNOWN' and j is False for p,j in zip(prediction,justified_unknown))
       out['justified_unknown_rate']=js/unknown if unknown else None
       out['potentially_avoidable_unknown_rate']=au/unknown if unknown else None
       out['justified_unknown_count']=js;out['potentially_avoidable_unknown_count']=au
    return out

def historical_regression(previous, current):
    if len(previous)!=len(current): raise ValueError('length mismatch')
    eligible=sum(x=='PASS' for x in previous)
    fail=sum(a=='PASS' and b=='FAIL' for a,b in zip(previous,current))
    unknown=sum(a=='PASS' and b=='UNKNOWN' for a,b in zip(previous,current))
    return {'denominator':eligible,'regressed_fail':fail,'regressed_unknown':unknown,
            'rate':(fail+unknown)/eligible if eligible else None}

def cost_per_correct(cost, correct):
    return cost/correct if correct else None
