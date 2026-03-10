from rules import rules
from inference_engine import InferenceEngine


def main():

    print("\n===========================")
    print(" RULE BASED EXPERT SYSTEM ")
    print("===========================\n")

    engine = InferenceEngine(rules)

    print("Enter symptoms (type 'done' to finish)\n")

    while True:

        fact = input("Enter symptom: ").lower()

        if fact == "done":
            break

        engine.add_fact(fact)

    print("\nRunning Inference Engine...\n")

    engine.infer()

    engine.show_results()


if __name__ == "__main__":
    main()