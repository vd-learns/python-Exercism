"""Functions to automate Conda airlines ticketing system."""


def generate_seat_letters(number):
    """Generate a series of letters for airline seats.

    Parameters:
        number (int): Total number of seat letters to be generated.

    Returns:
        generator: A generator that yields seat letters.

    Note:
        Seat letters are generated from A to D.
        After D the sequence starts again with A.
        For example: A, B, C, D, A, B

    """
    seats_list = ["A", "B", "C", "D"]
    current_request = 0
    while current_request < number:
        yield seats_list[current_request%4]
        current_request +=1
        


def generate_seats(number):
    """Generate a series of identifiers for airline seats.

    Parameters:
        number (int): The total number of seats to be generated.

    Returns:
        generator: A generator that yields seat numbers.

    Note:
        A seat number consists of the row number and the seat letter.
        There is no row 13, and each row has 4 seats.

        Seats should be sorted from low to high.
        For example: 3C, 3D, 4A, 4B

    """

    seats_list = ["A", "B", "C", "D"]
    current_request = 0
    for row_number in range((number // 4) + (0 if number % 4==0 else 1)):
        for seat_num in range(4):
            yield str((row_number + 1) if row_number < 12 else (row_number + 2))+ seats_list[seat_num]
            current_request += 1
            if current_request >= number:
                break
            
        
    


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    passengers_seats_dict = dict()
    seat_allotment = generate_seats(len(passengers))
    for passeneger in passengers:
        passengers_seats_dict[passeneger]=next(seat_allotment)
    return passengers_seats_dict


def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """

    for seat_number in seat_numbers:
        yield (seat_number + flight_id + (12 - len(seat_number + flight_id))*str(0))
        
