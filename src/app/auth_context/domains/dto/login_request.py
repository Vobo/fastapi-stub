from pydantic import EmailStr

from dddesign.structure.domains.dto import DataTransferObject


class LoginRequestDTO(DataTransferObject):
    email: EmailStr
    password: str
