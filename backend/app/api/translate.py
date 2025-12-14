"""
Translation API Routes
"""
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
import uuid
import os

from app.core.database import get_db
from app.core.config import settings
from app.models.session import TranslationSession, SessionStatus
from app.services.translation.engine import TranslationEngine
from app.parsers import get_parser

router = APIRouter()


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    source_lang: str = Form("auto"),
    target_lang: str = Form("zh"),
    db: AsyncSession = Depends(get_db)
):
    """Upload a file for translation"""
    from app.models.segment import TranslationSegment
    
    # Validate file type
    filename = file.filename or "unknown"
    file_ext = os.path.splitext(filename)[1].lower()
    allowed_types = [".md", ".pdf", ".docx", ".doc", ".txt", ".png", ".jpg", ".jpeg"]
    
    if file_ext not in allowed_types:
        raise HTTPException(status_code=400, detail=f"Unsupported file type: {file_ext}")
    
    # Save file
    session_id = str(uuid.uuid4())
    file_path = os.path.join(settings.upload_dir, f"{session_id}{file_ext}")
    
    content = await file.read()
    if len(content) > settings.max_file_size:
        raise HTTPException(status_code=400, detail="File too large")
    
    with open(file_path, "wb") as f:
        f.write(content)
    
    # Parse document
    parser = get_parser(file_ext)
    segments = await parser.parse(file_path)
    
    # Create session
    session = TranslationSession(
        id=session_id,
        filename=filename,
        file_path=file_path,  # Save path for original file preview
        file_type=file_ext,
        source_lang=source_lang,
        target_lang=target_lang,
        status=SessionStatus.PENDING.value,
        total_segments=len(segments)
    )
    db.add(session)
    await db.flush()  # Flush session first to satisfy foreign key
    
    # Save segments to database
    for seg in segments:
        db_segment = TranslationSegment(
            id=seg.id,
            session_id=session_id,
            position=seg.position,
            source_text=seg.content,
            format_type=getattr(seg, 'format_type', 'paragraph'),
            status="pending"
        )
        db.add(db_segment)
    
    await db.commit()
    
    return {
        "session_id": session_id,
        "filename": filename,
        "file_type": file_ext,
        "segments_count": len(segments),
        "source_lang": source_lang,
        "target_lang": target_lang
    }


@router.post("/url")
async def translate_url(
    url: str = Form(...),
    source_lang: str = Form("auto"),
    target_lang: str = Form("zh"),
    db: AsyncSession = Depends(get_db)
):
    """Translate a web page"""
    from app.parsers.url_parser import URLParser
    from app.models.segment import TranslationSegment
    
    session_id = str(uuid.uuid4())
    
    # Parse URL
    parser = URLParser()
    segments = await parser.parse(url)
    
    # Create session
    session = TranslationSession(
        id=session_id,
        filename=url,
        file_type="url",
        source_lang=source_lang,
        target_lang=target_lang,
        status=SessionStatus.PENDING.value,
        total_segments=len(segments)
    )
    db.add(session)
    await db.flush()  # Flush session first to satisfy foreign key
    
    # Save segments to database
    for seg in segments:
        db_segment = TranslationSegment(
            id=seg.id,
            session_id=session_id,
            position=seg.position,
            source_text=seg.content,
            format_type=getattr(seg, 'format_type', 'paragraph'),
            status="pending"
        )
        db.add(db_segment)
    
    await db.commit()
    
    return {
        "session_id": session_id,
        "url": url,
        "segments_count": len(segments),
        "source_lang": source_lang,
        "target_lang": target_lang
    }


@router.get("/stream/{session_id}")
async def stream_translation(
    session_id: str,
    resume_from: Optional[int] = None,
    target_lang: Optional[str] = None,
    model: Optional[str] = None,  # User's model choice
    db: AsyncSession = Depends(get_db)
):
    """Stream translation results using SSE"""
    # Get session
    session = await db.get(TranslationSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # Update target language if provided
    if target_lang:
        session.target_lang = target_lang
    
    # Update status
    session.status = SessionStatus.IN_PROGRESS.value
    if resume_from is not None:
        session.current_position = resume_from
    await db.commit()
    
    # Set provider priority based on user's model choice
    provider_priority = None
    if model and model != "auto":
        provider_priority = [model]  # Use only the selected model
    
    async def generate():
        engine = TranslationEngine(provider_priority=provider_priority)
        async for chunk in engine.translate_session(session_id, resume_from):
            yield f"data: {chunk.model_dump_json()}\n\n"
        yield "data: {\"type\": \"complete\"}\n\n"
    
    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )


@router.post("/{session_id}/pause")
async def pause_translation(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Pause translation"""
    session = await db.get(TranslationSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session.status = SessionStatus.PAUSED.value
    await db.commit()
    
    return {"status": "paused", "current_position": session.current_position}


@router.post("/{session_id}/resume")
async def resume_translation(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Resume translation"""
    session = await db.get(TranslationSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    return {
        "session_id": session_id,
        "resume_from": session.current_position,
        "total": session.total_segments
    }


@router.post("/{session_id}/retranslate/{segment_id}")
async def retranslate_segment(
    session_id: str,
    segment_id: str,
    model: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """Retranslate a single segment"""
    from app.models.segment import TranslationSegment
    
    # Get session
    session = await db.get(TranslationSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # Get segment
    segment = await db.get(TranslationSegment, segment_id)
    if not segment or segment.session_id != session_id:
        raise HTTPException(status_code=404, detail="Segment not found")
    
    # Set provider priority based on user's model choice
    provider_priority = None
    if model and model != "auto":
        provider_priority = [model]
    
    # Create engine and retranslate
    engine = TranslationEngine(provider_priority=provider_priority)
    
    try:
        # Get the translation
        translated_text = ""
        async for chunk in engine.translate_stream(
            segment.source_text,
            session.source_lang,
            session.target_lang
        ):
            translated_text += chunk
        
        # Update segment
        segment.target_text = translated_text
        segment.status = "completed"
        await db.commit()
        
        return {
            "segment_id": segment_id,
            "source_text": segment.source_text,
            "target_text": translated_text,
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{session_id}/progress")
async def get_progress(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get translation progress"""
    session = await db.get(TranslationSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    percentage = 0
    if session.total_segments > 0:
        percentage = round(session.current_position / session.total_segments * 100, 2)
    
    return {
        "session_id": session_id,
        "current": session.current_position,
        "total": session.total_segments,
        "percentage": percentage,
        "status": session.status
    }


@router.get("/{session_id}/source")
async def get_source_content(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get source content for preview"""
    from sqlalchemy import select
    from app.models.segment import TranslationSegment
    
    session = await db.get(TranslationSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    result = await db.execute(
        select(TranslationSegment)
        .where(TranslationSegment.session_id == session_id)
        .order_by(TranslationSegment.position)
    )
    segments = result.scalars().all()
    
    return {
        "session_id": session_id,
        "filename": session.filename,
        "segments": [
            {
                "id": seg.id,
                "position": seg.position,
                "source_text": seg.source_text,
                "target_text": seg.target_text,
                "format_type": getattr(seg, 'format_type', 'paragraph'),
                "status": seg.status
            }
            for seg in segments
        ]
    }


@router.get("/{session_id}/export")
async def export_translation(
    session_id: str,
    format: str = "md",
    db: AsyncSession = Depends(get_db)
):
    """Export translated content"""
    from sqlalchemy import select
    from app.models.segment import TranslationSegment
    from fastapi.responses import PlainTextResponse
    
    session = await db.get(TranslationSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    result = await db.execute(
        select(TranslationSegment)
        .where(TranslationSegment.session_id == session_id)
        .order_by(TranslationSegment.position)
    )
    segments = result.scalars().all()
    
    # Build content
    content_parts = []
    for seg in segments:
        text = seg.target_text if seg.target_text else seg.source_text
        content_parts.append(text)
    
    content = "\n\n".join(content_parts)
    
    # Return as file
    filename = f"{session.filename}_translated.{format}"
    
    return PlainTextResponse(
        content=content,
        headers={
            "Content-Disposition": f'attachment; filename="{filename}"'
        }
    )


@router.get("/{session_id}/preview")
async def get_original_file(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get original file for preview"""
    from fastapi.responses import FileResponse
    
    session = await db.get(TranslationSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # For URL type, return the original URL
    if session.file_type == "url":
        return {"type": "url", "url": session.filename}
    
    # For uploaded files, check if file exists
    if not session.file_path or not os.path.exists(session.file_path):
        raise HTTPException(status_code=404, detail="Original file not found")
    
    # Determine content type
    content_types = {
        ".pdf": "application/pdf",
        ".md": "text/markdown",
        ".txt": "text/plain",
        ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        ".doc": "application/msword",
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
    }
    
    content_type = content_types.get(session.file_type, "application/octet-stream")
    
    # Return file for inline display (not download)
    return FileResponse(
        session.file_path,
        media_type=content_type,
        headers={"Content-Disposition": "inline"}  # inline = preview, not download
    )


@router.get("/{session_id}/info")
async def get_session_info(
    session_id: str,
    db: AsyncSession = Depends(get_db)
):
    """Get session info including file type for frontend to determine display mode"""
    session = await db.get(TranslationSession, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    
    return {
        "session_id": session_id,
        "filename": session.filename,
        "file_type": session.file_type,
        "source_lang": session.source_lang,
        "target_lang": session.target_lang,
        "status": session.status,
        "total_segments": session.total_segments,
        "current_position": session.current_position,
        "has_original_file": bool(session.file_path and os.path.exists(session.file_path))
    }
