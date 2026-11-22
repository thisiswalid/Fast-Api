from fastapi import APIRouter
router = APIRouter()

@router.post("/create-category")
async def create_new_category():
    return {"message": "Create new category"}

@router.get("/read-categories")
async def read_categories():
    return {"message": "Read categories"}

@router.get("/{category_id}")
async def read_category():
    return {"message": "Read category"}

@router.put("/{category_id}")
async def update_category():
    return {"message": "Update category"}

@router.delete("/{category_id}")
async def delete_category():
    return {"message": "Delete category"}
