inventory={'A+':0,'A-':0,'B+':0,'B-':0,'AB+':0,'AB-':0,'O+':0,'O-':0}; donors=[]
def donate():
    name=input('Donor name: ').strip(); group=input('Blood group: ').upper().strip()
    if group not in inventory or not name: print('Enter a valid name and blood group.'); return
    donors.append((name,group)); inventory[group]+=1; print('Demo donation recorded. Please use an authorized blood bank for real donations.')
def show():
    print('Stock units (sample data):')
    for g,n in inventory.items(): print(g,':',n)
while True:
    print('\\n1 Record donor  2 View stock  3 View donors  4 Exit'); c=input('Choice: ')
    if c=='1': donate()
    elif c=='2': show()
    elif c=='3': print(*donors,sep='\\n') if donors else print('No donor records.')
    elif c=='4': break
    else: print('Invalid choice.')