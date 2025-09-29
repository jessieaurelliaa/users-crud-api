from fastapi import Header, HTTPException, status

# fungsi buat ambil role dari header request
def get_current_role(x_role: str = Header(...)):
    if x_role not in ["admin", "staff"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid role"
        )
    return x_role
