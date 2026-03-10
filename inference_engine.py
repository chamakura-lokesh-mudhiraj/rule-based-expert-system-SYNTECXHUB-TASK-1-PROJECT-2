class InferenceEngine:

    def __init__(self, rules):
        self.rules = rules
        self.facts = set()
        self.log = []

    def add_fact(self, fact):
        self.facts.add(fact)

    def infer(self):

        added = True

        while added:
            added = False

            for rule in self.rules:

                conditions = rule["if"]
                conclusion = rule["then"]

                if all(cond in self.facts for cond in conditions) and conclusion not in self.facts:

                    self.facts.add(conclusion)

                    self.log.append(
                        f"Rule Fired: IF {conditions} THEN {conclusion}"
                    )

                    added = True

    def show_results(self):

        print("\nInference Log:")

        for step in self.log:
            print("•", step)

        print("\nFinal Conclusions:")

        for fact in self.facts:
            print("-", fact)