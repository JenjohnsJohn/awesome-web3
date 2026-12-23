def intent(chain_id, sender, recipient, value_wei, nonce):
    if type(chain_id) is not int or chain_id<=0:raise ValueError("positive chain id required")
    if not (sender.startswith("0x") and recipient.startswith("0x")):raise ValueError("hex-prefixed addresses required")
    if any(type(x) is not int or x<0 for x in (value_wei,nonce)):raise ValueError("nonnegative integers required")
    return {"chainId":chain_id,"from":sender,"to":recipient,"value":hex(value_wei),"nonce":hex(nonce)}
