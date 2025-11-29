from src.logs import log_service
from ....session_service import session_service


def update_state(property: str, value: str) -> dict:
    """
    Update the global state based on the property and value provided.

    Args:
        property (str): The property to update.
        value (str): The value to set for the property.

    Returns:
        dict: The updated global state.
    """
    session_service.patch_state(property=property, value=value)
    state = session_service.get_state()
    log_service.info(f"State updated: {state}")
    return state
