def apply_rules(sun, moon):
    results = []

    if sun == "capricorn" and moon == "cancer":
        results.append("外在理性，內在情緒化")
        results.append("容易形成自我壓抑型人格結構")

    if sun == moon:
        results.append("內外一致性高")
    
    return results
