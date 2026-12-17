
import json

class Subscription:
    def __init__(self, data):
        self.__subscription_id = data["subscription_id"]
        self.user_name = data["user_name"]
        self.plan_name = data["plan_name"]
        self.status = data["status"]
        self.monthly_cost = data["monthly_cost"]


with open("V_6_data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

subscriptions = []

for item in data:
    subscriptions.append(Subscription(item))

status_counts = {}

for s in subscriptions:
    if s.status not in status_counts:
        status_counts[s.status] = 0
    status_counts[s.status] += 1

plan_mrr = {}

for s in subscriptions:
    if s.status == "Active":
        if s.plan_name not in plan_mrr:
            plan_mrr[s.plan_name] = 0
        plan_mrr[s.plan_name] += s.monthly_cost

top_plan = max(plan_mrr, key=plan_mrr.get)

canceled_counts = {}

for s in subscriptions:
    if s.status == "Canceled":
        if s.user_name not in canceled_counts:
            canceled_counts[s.user_name] = 0
        canceled_counts[s.user_name] += 1

top_user = max(canceled_counts, key=canceled_counts.get)

plan_costs = {}

for s in subscriptions:
    if s.plan_name not in plan_costs:
        plan_costs[s.plan_name] = []
    plan_costs[s.plan_name].append(s.monthly_cost)

average_cost = {}

for plan in plan_costs:
    average_cost[plan] = round(
        sum(plan_costs[plan]) / len(plan_costs[plan]), 2
    )

result = {
    "subscriptions_by_status": status_counts,
    "top_plan_by_active_mrr": {
        "plan_name": top_plan,
        "mrr": round(plan_mrr[top_plan], 2)
    },
    "user_with_most_canceled": {
        "user_name": top_user,
        "canceled_count": canceled_counts[top_user]
    },
    "average_cost_by_plan": average_cost
}

with open("result.json", "w", encoding="utf-8") as file:
    json.dump(result, file, ensure_ascii=False, indent=4)

print("Готово! Результат записан в result.json")
