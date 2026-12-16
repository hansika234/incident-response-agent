from hindsight_memory import client, BANK_ID

try:
    result = client.recall(
        bank_id=BANK_ID,
        query="Website server overloaded and not responding"
    )

    print("Hindsight memory search:")
    print(result)

finally:
    client.close()