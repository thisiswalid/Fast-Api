from fastapi import APIRouter
router = APIRouter()

@router.post("/login")
async def login():
    return {"message": "Login Successful"}

@router.post("/registration")
async def registration():
    return {"message": "Registration Successful"}

@router.post("/send-otp")
async def send_otp():
    return {"message": "OTP sent successfully"}

@router.post("/verify-otp")
async def verify_otp():
    return {"message": "Verify OTP"}

@router.post("/setpass")
async def set_password():
    return {"message": "Set Password"}