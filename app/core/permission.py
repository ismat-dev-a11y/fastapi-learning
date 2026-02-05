from fastapi import Depends, HTTPException, status

def role_required(role: str):
    def checker(user=Depends()):
        if user.role.value != role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied"
            )
        return user
    return checker
