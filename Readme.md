## step 1 : Activate virtual env
Activate this (myenv) virtual env.Then install all dependencies using 
pip install -r requirements.txt

Then run 2 command for the database migrations for work properly
1. python manage.py makemigrations
2. python manage.py migrate



## Check all url

## 1.Login (Buyer)
curl -X POST http://127.0.0.1:8000/auth/login 
-H "Content-Type: application/json" \
-d '{"userId":"U1","role":"buyer"}'

output : {
    "token": "U1|buyer|"
}

## 2. Login (Factory)

curl -X POST http://127.0.0.1:8000/auth/login 
-d '{"userId":"U2","role":"factory","factoryId":"F001"}'

output : {
    "token": "U2|factory|F001"
}

## 3.Create Evidence

curl -X POST http://127.0.0.1:8000/evidence 
-H "Authorization: Token U2|factory|F001" 
-d '{"name":"ISO Cert","docType":"Certificate","expiry":"2026-12-31","notes":"Initial"}'

output: {
    "evidenceId": "674fdb80-6006-4b71-a186-5e7880163dad",
    "versionId": "ef69740a-18c2-4792-82d4-cd17b4d3e17f"
}

## 4. Add Version

curl -X POST http://127.0.0.1:8000/evidence/EVIDENCE_ID/versions 
-H "Authorization: Token U2|factory|F001" \
-d '{"expiry":"2027-12-31","notes":"Updated"}'

output : {
    "versionId": "6e204e88-752a-4d20-b76d-2820ddc033eb"
}

## 5. Create Request (Buyer)
curl -X POST http://127.0.0.1:8000/requests 
-H "Authorization: Token U1|buyer|" 
-d '{
  "factoryId":"F001",
  "title":"Q1 Compliance",
  "items":[{"docType":"Certificate"}]
}'

output: {
    "requestId": "779f3ff0-e0a5-4196-8f9d-c730b05dbe4f"
}

## 6. Factory Requests

curl http://127.0.0.1:8000/factory/requests 
-H "Authorization: Token U2|factory|F001"

output :
[
    {
        "id": "779f3ff0-e0a5-4196-8f9d-c730b05dbe4f",
        "buyer_id": "U1",
        "factory_id": "F001",
        "title": "Q1 Compliance"
    }
]

## 7. Fulfill Item
curl -X POST http://127.0.0.1:8000/requests/REQ_ID/items/ITEM_ID/fulfill 
-H "Authorization: Token U2|factory|F001" \
-d '{"evidenceId":"E1","versionId":"V2"}'

## 8. audit logs
 curl http://127.0.0.1:8000/audit
output:
[
    {
        "id": 1,
        "timestamp": "2026-01-13T14:24:02.132522Z",
        "actor_user_id": "U2",
        "actor_role": "factory",
        "action": "CREATE_EVIDENCE",
        "object_type": "Evidence",
        "object_id": "fdfd98d8-a80d-4012-ab8e-cbf130cf12ee",
        "metadata": {
            "factoryId": "F001",
            "docType": "Certificate"
        }
    },
    {
        "id": 2,
        "timestamp": "2026-01-13T14:34:02.451156Z",
        "actor_user_id": "U2",
        "actor_role": "factory",
        "action": "CREATE_EVIDENCE",
        "object_type": "Evidence",
        "object_id": "f8279043-31dc-4809-962f-2d30cebce7b2",
        "metadata": {
            "factoryId": "F001",
            "docType": "Certificate"
        }
    },
    {
        "id": 3,
        "timestamp": "2026-01-13T14:38:07.415765Z",
        "actor_user_id": "U2",
        "actor_role": "factory",
        "action": "CREATE_EVIDENCE",
        "object_type": "Evidence",
        "object_id": "660b8317-3cf2-4482-8bac-da5cf151d239",
        "metadata": {
            "factoryId": "F001",
            "docType": "Certificate"
        }
    },
    {
        "id": 4,
        "timestamp": "2026-01-13T14:42:44.282801Z",
        "actor_user_id": "U2",
        "actor_role": "factory",
        "action": "ADD_VERSION",
        "object_type": "Version",
        "object_id": "fcb16d27-f96d-4d24-a597-41bce58db24f",
        "metadata": {
            "evidenceId": "660b8317-3cf2-4482-8bac-da5cf151d239"
        }
    },
    {
        "id": 5,
        "timestamp": "2026-01-13T14:42:50.187145Z",
        "actor_user_id": "U2",
        "actor_role": "factory",
        "action": "CREATE_EVIDENCE",
        "object_type": "Evidence",
        "object_id": "674fdb80-6006-4b71-a186-5e7880163dad",
        "metadata": {
            "factoryId": "F001",
            "docType": "Certificate"
        }
    },
    {
        "id": 6,
        "timestamp": "2026-01-13T14:42:52.430634Z",
        "actor_user_id": "U2",
        "actor_role": "factory",
        "action": "ADD_VERSION",
        "object_type": "Version",
        "object_id": "6e204e88-752a-4d20-b76d-2820ddc033eb",
        "metadata": {
            "evidenceId": "660b8317-3cf2-4482-8bac-da5cf151d239"
        }
    },
    {
        "id": 7,
        "timestamp": "2026-01-13T14:50:07.121634Z",
        "actor_user_id": "U1",
        "actor_role": "buyer",
        "action": "CREATE_REQUEST",
        "object_type": "Request",
        "object_id": "779f3ff0-e0a5-4196-8f9d-c730b05dbe4f",
        "metadata": {
            "factoryId": "F001",
            "buyerId": "U1"
        }
    }
]