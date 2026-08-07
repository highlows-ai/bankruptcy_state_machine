from state_machine.machine import BankruptcyStateMachine

def run():
    sm = BankruptcyStateMachine()

    print("\n=== Bankruptcy State Machine CLI ===\n")
    print(f"Initial State: {sm.state}")
    print(f"Pressure: {sm.pressure_conditions()}")
    print(f"Predators: {sm.predator_entry_points()}")

    while True:
        print("\nAvailable States:")
        print("PRE_DISTRESS, EARLY_DISTRESS, ACUTE_DISTRESS, FILING, DIP_FINANCING, SALE_363, PLAN_NEGOTIATION, EMERGENCE")
        new_state = input("\nEnter next state (or 'exit'): ").strip()

        if new_state.lower() == "exit":
            print("\nExiting CLI.\n")
            break

        sm.transition(new_state)
        print(f"Pressure: {sm.pressure_conditions()}")
        print(f"Predators: {sm.predator_entry_points()}")

if __name__ == "__main__":
    run()
