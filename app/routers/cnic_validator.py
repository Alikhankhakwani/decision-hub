from fastapi import APIRouter, HTTPException, Query
import re

router = APIRouter(
    prefix="/cnic",
    tags=["CNIC Validator"],
    responses={404: {"description": "Not found"}},
)

# Regex for CNIC format
CNIC_PATTERN = re.compile(r'^\d{5}-\d{7}-\d{1}$')

# Province Mapping
PROVINCE_MAP = {
    '1': 'Khyber Pakhtunkhwa',
    '2': 'FATA',
    '3': 'Punjab',
    '4': 'Sindh',
    '5': 'Balochistan',
    '6': 'Islamabad',
    '7': 'Gilgit-Baltistan'
}

def extract_cnic_info(cnic: str):
    parts = cnic.split('-')
    first_part = parts[0]
    last_part = parts[2]

    # Province
    province = PROVINCE_MAP.get(first_part[0], 'Unknown')

    # Division and District
    division = first_part[1]
    district = first_part[2:4]

    # Family Number
    family_number = parts[1]

    # Gender (Even → Female, Odd → Male)
    gender = 'Female' if int(last_part) % 2 == 0 else 'Male'

    return {
        'province': province,
        'division': division,
        'district': district,
        'family_number': family_number,
        'gender': gender
    }

@router.get("/validate/")
async def validate_cnic(cnic: str = Query(..., description="Enter CNIC in XXXXX-XXXXXXX-X format")):
    cnic = cnic.strip()

    if not CNIC_PATTERN.match(cnic):
        raise HTTPException(status_code=400, detail="Invalid CNIC format. Use XXXXX-XXXXXXX-X.")

    try:
        info = extract_cnic_info(cnic)
        return {"status": "success", "data": info}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")
