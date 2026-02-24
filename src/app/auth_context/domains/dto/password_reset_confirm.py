from pydantic import EmailStr

from dddesign.structure.domains.dto import DataTransferObject


class PasswordResetConfirmDTO(DataTransferObject):
    email: EmailStr
    token: str
    new_password: str
