"""
Auto-ticketing module for ITSM automation.

Provides functions to create tickets in a hypothetical ticketing system.
"""


def create_ticket(client, subject, description, priority='medium'):
    """
    Create a ticket using the provided client.

    :param client: Ticketing system client instance.
    :param subject: Subject of the ticket.
    :param description: Detailed description of the issue.
    :param priority: Priority level ('low', 'medium', 'high').
    :return: Ticket ID or response object.
    """
    # This is a placeholder implementation.
    ticket_data = {
        'subject': subject,
        'description': description,
        'priority': priority,
    }
    # Simulate API call; replace with real integration
    response = client.create_ticket(ticket_data)
    return response
