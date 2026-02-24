from pydantic import EmailStr

from dddesign.structure.domains.dto import DataTransferObject


class PasswordResetRequestDTO(DataTransferObject):
    email: EmailStr
