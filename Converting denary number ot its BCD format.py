#!/usr/bin/env python
# coding: utf-8

# In[6]:


try:
    a=int(input("Enter a valid Integer which is to be converted to BCD format(ONLY FOR POSITOVE INTEGER)"))
    b=a
    s,e="",0
    r=""
    while(b>0):
        s=s+(str(b%10))
        b=int(b/10)
    s=int(s)
    while(s>0):
        e=s%10
        s=int(s/10)
        match e:
            case 0:
                r+="0000"
            case 1:
                r+="0001"
            case 2:
                 r+="0010"
            case 3:
                 r+="0011"
            case 4:
                 r+="0100"
            case 5:
                 r+="0101"
            case 6:
                 r+="0110"
            case 7:
                 r+="0111"
            case 8:
                 r+="1000"
            case 9:
                 r+="1001"
    print("The BCD format of the number",a,"is:",r)
except ValueError:
    print("Enter a valid interger")


# In[ ]:




