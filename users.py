from fastapi import APIRouter


# forgot router object


router = APIRouter()

@router.get("/users")
def get_users():
    return {"message": "Users route working!"}
