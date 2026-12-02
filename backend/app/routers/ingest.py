from __future__ import annotations
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.db import db
from app.services.ring import push_frame

router = APIRouter(tags=["采集"])


class PushIn(BaseModel):
    camera_id: int


@router.post("/采集/送帧")
def push(body: PushIn):
    with db() as conn:
        result = push_frame(conn, body.camera_id)
    if result.get("stopped"):
        # 停录是这一次找槽的收尾，事务已经连同机位停录一起提交。
        raise HTTPException(409, result["detail"])
    return result
