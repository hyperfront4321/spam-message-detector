import csv, json
from spam_classifier import train
messages=[]; labels=[]
with open("data/messages.csv",newline="",encoding="utf-8") as f:
    for row in csv.DictReader(f):
        messages.append(row["message"]); labels.append(row["label"])
model=train(messages,labels)
with open("spam_model.json","w",encoding="utf-8") as f: json.dump(model,f,ensure_ascii=False)
print(f"Model trained successfully on {len(messages)} example messages.")
print("Saved model to spam_model.json")
print("This starter dataset is for demonstration, not production-grade filtering.")
