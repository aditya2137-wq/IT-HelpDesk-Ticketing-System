from db_connection import get_connection

def create_ticket(title, description, priority):
    conn = get_connection()

    if conn:
        cursor = None

        try:
            cursor = conn.cursor()

            query = """
            INSERT INTO tickets (title, description, priority)
            VALUES (%s, %s, %s)
            """

            cursor.execute(query, (title, description, priority))
            conn.commit()

            print(f"\n✅ Ticket created successfully!")
            print(f"🎫 Ticket ID: {cursor.lastrowid}")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            if cursor:
                cursor.close()
            conn.close()


def view_tickets():
    conn = get_connection()

    if conn:
        cursor = None

        try:
            cursor = conn.cursor()

            query = """
            SELECT id, title, priority, status, created_at
            FROM tickets
            """

            cursor.execute(query)

            records = cursor.fetchall()

            print("\n========= 🎫 ALL TICKETS =========")

            if not records:
                print("No tickets found.")
                return

            print(f"{'ID':<5} {'Title':<25} {'Priority':<10} {'Status':<15} {'Created At'}")
            print("-" * 80)

            for row in records:
                print(f"{row[0]:<5} {row[1][:25]:<25} {row[2]:<10} {row[3]:<15} {row[4]}")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            if cursor:
                cursor.close()
            conn.close()


def update_ticket_status(ticket_id, new_status):

    valid_statuses = ['Open', 'In Progress', 'Resolved', 'Closed']

    if new_status not in valid_statuses:
        print("❌ Invalid Status!")
        return

    conn = get_connection()

    if conn:
        cursor = None

        try:
            cursor = conn.cursor()

            query = """
            UPDATE tickets
            SET status = %s
            WHERE id = %s
            """

            cursor.execute(query, (new_status, ticket_id))

            conn.commit()

            if cursor.rowcount > 0:
                print(f"✅ Ticket {ticket_id} updated to '{new_status}'")
            else:
                print(f"❌ Ticket ID {ticket_id} not found")

        except Exception as e:
            print(f"❌ Error: {e}")

        finally:
            if cursor:
                cursor.close()
            conn.close()


def close_ticket(ticket_id):
    update_ticket_status(ticket_id, 'Closed')