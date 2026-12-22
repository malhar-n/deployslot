from getpass import getpass

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from pydantic import EmailStr, TypeAdapter, ValidationError

from database import SessionLocal
from models import User
from security import hash_password


def create_admin():
    print("=" * 45)
    print("DEPLOYSLOT - ADMINISTRATOR SETUP")
    print("=" * 45)

    full_name = input("Full name: ").strip()
    email = input("Email: ").strip().lower()

    if not 2 <= len(full_name) <= 100:
        print("Invalid full name.")
        return

    try:
        email = TypeAdapter(EmailStr).validate_python(email)
    except ValidationError:
        print("Invalid email address.")
        return

    password = getpass("Password: ")
    confirm_password = getpass("Confirm password: ")

    if password != confirm_password:
        print("Passwords do not match.")
        return

    if not 8 <= len(password) <= 128:
        print("Password must contain 8-128 characters.")
        return

    with SessionLocal() as db:

        existing_user = db.scalar(
            select(User).where(User.email == email)
        )

        if existing_user:
            print("A user with this email already exists.")
            return

        admin = User(
            full_name=full_name,
            email=email,
            password_hash=hash_password(password),
            role="admin",
            is_active=True
        )

        db.add(admin)

        try:
            db.commit()
            db.refresh(admin)

        except IntegrityError:
            db.rollback()
            print("Unable to create administrator.")
            return

        print("\nAdministrator created successfully!")
        print(f"User ID: {admin.id}")
        print(f"Email: {admin.email}")
        print(f"Role: {admin.role}")


if __name__ == "__main__":
    create_admin()