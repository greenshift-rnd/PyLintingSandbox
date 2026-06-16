def format_resource(resource):
    if resource == None:          # E711: use `is None`
        return ""
    if resource.active == True:   # E712: use `is True`
        label = resource.name
    if resource.deleted == False: # E712: use `is False`
        label = resource.name + " (active)"
    # E501: line too long (>88 chars)
    return f"Resource: {resource.name}, Region: {resource.region}, Account: {resource.account_id}, Status: {resource.active}"
