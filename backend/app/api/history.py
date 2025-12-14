"""
History API Routes
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.models.session import TranslationSession

router = APIRouter()


@router.get("")
async def get_history(
    limit: int = 20,
    offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    """Get translation history"""
    result = await db.execute(
        select(TranslationSession)
        .order_by(TranslationSession.created_at.desc())
        .limit(limit)
        .offset(offset)
    )
    sessions = result.scalars().all()
    
    return {
        "items": [
            {
                "session_id": s.id,
                "filename": s.filename,
                "file_type": s.file_type,
                "source_lang": s.source_lang,
                "target_lang": s.target_lang,
                "status": s.status,
                "progress": f"{s.current_position}/{s.total_segments}",
                "created_at": s.created_at.isoformat() if s.created_at else None
            }
            for s in sessions
        ],
        "limit": limit,
        "offset": offset
    }


@router.delete("/{session_id}")
async def delete_history(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Delete a translation session and its segments"""
    from sqlalchemy import delete
    from app.models.segment import TranslationSegment
    
    # Delete segments first (foreign key)
    await db.execute(
        delete(TranslationSegment).where(TranslationSegment.session_id == session_id)
    )
    
    # Delete session
    session = await db.get(TranslationSession, session_id)
    if session:
        await db.delete(session)
        await db.commit()
        return {"status": "deleted", "session_id": session_id}
    
    return {"status": "not_found", "session_id": session_id}
