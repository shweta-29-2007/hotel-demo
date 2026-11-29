vehical_type=input("Enter the vehical type(two-wheeler/four-wheeler/heavy-vehical)").lower()
hours=float(input("enter the parking duration in hours:"))
if vehical_type=="two-wheeler":
   rate=20
elif vehical_type=="four-wheeler":
    rate=50
elif vehical_type=="heavy-vehical":
    rate=100
else:
    print("invalid vehical_type")
    exit()
total=rate*hours
print("\n-------------parking receipt-------------")
print("vehical_type:",vehical_type)
print("parking_duration:",hours,"hours")
print("total fees:",total)




