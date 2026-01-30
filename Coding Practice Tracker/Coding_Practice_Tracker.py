import requests
from datetime import datetime
endpoint = "https://pixe.la/v1/users"
username = YOUR USERNAME
g_id="graph1"

#REGISTERING YOUR USERNAME
para = {
    "token":YOUR TOKEN,
    "username":username,
    "agreeTermsOfService":"yes",
    "notMinor":"yes"
}

response = requests.post(url=endpoint,json=para)
print(response.text)

#CREATING YOUR HEADER FOR AUTHENTICATING WHETHER ITS YOU OR NOT
head = {
    "X-USER-TOKEN":YOUR TOKEN,
}

#CREATING THE TRACKING GRAPH
g_param={
    "id":g_id,
    "name":"Coding Practice Checker Graph",
    "unit":"problem",
    "type":"int",
    "color":"sora"
}
response_1 = requests.post(url=f"https://pixe.la/v1/users/{username}/graphs",headers=head,json=g_param)
print(response_1.text)

#POSTING YOUR DATA FOR TODAY
today = datetime.now()

po_param={
    "date":today.strftime("%Y%m%d"),
    "quantity":input("How many codes did you practice today:")
}
response_2 = requests.post(url=f"https://pixe.la/v1/users/{username}/graphs/{g_id}",json=po_param,headers=head)
print(response_2.text)

#UPDATING YOUR TRACKER
upd_para = {
    "quantity":"4",
}
response_3 = requests.put(url=f"https://pixe.la/v1/users/{username}/graphs/{g_id}/20251117",json=upd_para,headers=head)
print(response_3.text)

#DELETING DATA FROM TRACKER
response_4 = requests.delete(url=f"https://pixe.la/v1/users/{username}/graphs/{g_id}/20251117",headers=head)
print(response_4.text)