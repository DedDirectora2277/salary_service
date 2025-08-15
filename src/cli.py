import asyncio
from getpass import getpass

import typer
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from salary_service.db.models import User, UserRole
from salary_service.db.session import AsyncSessionLocal
from salary_service.core.security import get_password_hash


cli_app = typer.Typer()


async def create_admin_user(
        username: str,
        password: str,
        session: AsyncSession
):
    """Async function to create an admin user."""
    result = await session.execute(
        select(User).where(User.username == username)
    )
    if result.scalars().first() is not None:
        typer.echo(f"User '{username}' already exists.")
        return
    
    hashed_password = get_password_hash(password)

    admin_user = User(
        username=username,
        hashed_password=hashed_password,
        role=UserRole.ADMIN
    )

    session.add(admin_user)
    await session.commit()
    typer.echo(f"Admin user '{username}' created successfully.")


@cli_app.command()
def create_admin(
    username: str = typer.Option(
        "admin",
        "--username",
        "-u",
        help="Username for the admin user",
        prompt="Admin username",
    )
):
    """Create an admin user."""
    password = getpass("Enter password: ")
    password_confirm = getpass("Confirm password: ")

    if password != password_confirm:
        typer.echo("Passwords do not match. Aborting user creation.")
        raise typer.Exit(code=1)
    
    async def main():
        async with AsyncSessionLocal() as session:
            await create_admin_user(username, password, session)

    asyncio.run(main())


if __name__ == "__main__":
    cli_app()
