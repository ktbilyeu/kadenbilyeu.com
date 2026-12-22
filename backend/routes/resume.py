## Copyright 2024 Kaden Bilyeu (ktbilyeu) (https://github.com/ktbilyeu) (https://github.com/ktbilyeu/kadenbilyeu.com) (https://kadenbilyeu.com)
## Use of this source code is governed by an GNU Affero General Public License v3.0
## license that can be found in the LICENSE file.

## maintain allman bracket style for consistency

import os
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from database import func_get_site_settings, get_db

router = APIRouter()

RESUME_FILENAME = "Kaden_Truett_Bilyeu_Resume_July_2025.pdf"
DEFAULT_RESUME_PATH = Path(__file__).resolve().parent.parent / "database" / "resume.pdf"

def get_resume_path() -> Path:
    return Path(os.getenv("RESUME_PDF_PATH") or DEFAULT_RESUME_PATH)

@router.get("/resume.pdf")
async def read_resume(db:Session = Depends(get_db)) -> FileResponse:
    """
    Serve the resume only when minimal mode is disabled.
    """

    resume_path = get_resume_path()
    if func_get_site_settings(db).minimal_mode or not resume_path.is_file():
        raise HTTPException(status_code=404, detail="Resume not found")

    return FileResponse(
        path=resume_path,
        media_type="application/pdf",
        filename=RESUME_FILENAME,
    )
