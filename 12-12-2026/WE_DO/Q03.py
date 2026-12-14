group = {"morning_group" : [101, 102, 103], "evening_group" : [103, 104, 105, 106]}
print(group["morning_group"])
print(group["evening_group"])
print("The union of the two groups is:", set(group["morning_group"]).union(set(group["evening_group"])))
print("The intersection of the two groups is:", set(group["morning_group"]).intersection(set(group["evening_group"])))
print("morning_group only:", set(group["morning_group"]).difference(set(group["evening_group"])))
print("afternoon_group only:", set(group["evening_group"]).difference(set(group["morning_group"])))
print("The symmetric difference of the two groups is:", set(group["morning_group"]).symmetric_difference(set(group["evening_group"])))
