from dddesign.structure.domains.dto import DataTransferObject


class AuthResponseDTO(DataTransferObject):
    access_token: str
    token_type: str = 'bearer'
