def analyze_resource(resource, config, thresholds, flags, overrides, policy, context, metadata, tags, account):
    # PLR0914: too many local variables
    cost = resource.cost
    region = resource.region
    account_id = account.id
    policy_id = policy.id
    threshold_low = thresholds.get("low", 10)
    threshold_high = thresholds.get("high", 1000)
    threshold_critical = thresholds.get("critical", 10000)
    override_cost = overrides.get(resource.id)
    tag_env = tags.get("env", "unknown")
    tag_team = tags.get("team", "unknown")
    flag_audit = flags.get("audit", False)
    flag_alert = flags.get("alert", False)
    context_org = context.get("org")
    context_user = context.get("user")
    context_region = context.get("region")
    metadata_version = metadata.get("version", "v1")
    result = {}

    # C901 + PLR0912: too many branches (cyclomatic complexity > 10)
    if override_cost is not None:
        cost = override_cost
    if cost < 0:
        return {"error": "negative cost"}
    if cost == 0:
        result["tier"] = "free"
    elif cost < threshold_low:
        result["tier"] = "low"
    elif cost < threshold_high:
        result["tier"] = "medium"
    elif cost < threshold_critical:
        result["tier"] = "high"
    else:
        result["tier"] = "critical"
    if region == "us-east-1":
        result["primary"] = True
    elif region == "eu-west-1":
        result["primary"] = False
    elif region == "ap-southeast-1":
        result["primary"] = False
    else:
        result["primary"] = False
    if tag_env == "prod":
        result["env"] = "production"
    elif tag_env == "staging":
        result["env"] = "staging"
    else:
        result["env"] = "development"
    if flag_audit:
        result["audited"] = True
    if flag_alert and cost > threshold_high:
        result["alert"] = True
    if config.get("include_metadata"):
        result["metadata"] = metadata
    if context_org:
        result["org"] = context_org
    if context_user:
        result["user"] = context_user
    return result
