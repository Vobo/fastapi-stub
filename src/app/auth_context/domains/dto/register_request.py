from pydantic import EmailStr

from dddesign.structure.domains.dto import DataTransferObject


class RegisterRequestDTO(DataTransferObject):
    email: EmailStr
    password: str
