centre = {
    "name": "tech hub",
    "city": "Coimbatore",
    "batches": {
        "PY01": {
            "trainer": "Meena",
            "seats": 24
        },
        "PY02": {
            "trainer": "Suresh",
            "seats": 24
        }
    }
}

print(centre)
print(centre["batches"]["PY01"])
print(centre["batches"]["PY02"]["seats"])
