import ticket_manager

def main():
    while True:
        print("\n" + "="*30)
        print("🖥️  IT HELP DESK TICKETING SYSTEM")
        print("="*30)
        print("1. Create a New Ticket")
        print("2. View All Tickets")
        print("3. Update Ticket Status")
        print("4. Close a Ticket")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ")

        if choice == '1':
            title = input("Enter Ticket Title: ")
            desc = input("Enter Ticket Description: ")
            print("Priorities: 1. Low, 2. Medium, 3. High, 4. Urgent")
            p_choice = input("Select Priority (1-4): ")
            priorities = {'1': 'Low', '2': 'Medium', '3': 'High', '4': 'Urgent'}
            priority = priorities.get(p_choice, 'Low')
            ticket_manager.create_ticket(title, desc, priority)

        elif choice == '2':
            ticket_manager.view_tickets()

        elif choice == '3':
            try:
                ticket_id = int(input("Enter Ticket ID to update: "))
                print("Statuses: 1. Open, 2. In Progress, 3. Resolved, 4. Closed")
                s_choice = input("Select New Status (1-4): ")
                statuses = {'1': 'Open', '2': 'In Progress', '3': 'Resolved', '4': 'Closed'}
                if s_choice in statuses:
                    ticket_manager.update_ticket_status(ticket_id, statuses[s_choice])
                else:
                    print("❌ Invalid choice.")
            except ValueError:
                print("❌ Please enter a valid number for Ticket ID.")

        elif choice == '4':
            try:
                ticket_id = int(input("Enter Ticket ID to close: "))
                ticket_manager.close_ticket(ticket_id)
            except ValueError:
                print("❌ Please enter a valid number for Ticket ID.")

        elif choice == '5':
            print("Exiting system. Goodbye! 👋")
            break

        else:
            print("❌ Invalid choice! Please select between 1-5.")

if __name__ == "__main__":
    main()