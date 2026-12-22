def next_action(signal, consent, risk):
    if not consent or risk=='high': return 'human_review'
    return {'missed_delivery':'proactive_offer','churn_risk':'retention_outreach'}.get(signal,'monitor')
