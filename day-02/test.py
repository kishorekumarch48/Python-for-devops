# to print the user name from the given ARN

arn = "arn:aws:iam::123456789012:user/kishore"
print(arn)
print(arn.split(":")[-1])  # Output: user/kishore
print(arn.split("/")[-1])  # Output: kishore