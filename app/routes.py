from fastapi import APIRouter, Header
from typing import Optional, Dict, Any
from ldclient.context import Context
from .ld import get_client
from .config import settings

router = APIRouter()

def build_context(
    x_user_id: Optional[str] = Header(default=None, convert_underscores=False),
    x_account_id: Optional[str] = Header(default=None, convert_underscores=False),
    x_plan: Optional[str] = Header(default=None, convert_underscores=False),
) -> Context:
    if x_user_id and x_account_id:
        return Context.create_multi({
            "user": {"kind": "user", "key": x_user_id, "plan": (x_plan or "free")},
            "org": {"kind": "org", "key": x_account_id},
        })
    elif x_user_id:
        return Context.builder("user", key=x_user_id).set("plan", (x_plan or "free")).build()
    else:
        return Context.builder("user", key="anonymous").build()

@router.get("/feature")
def feature(
    x_user_id: Optional[str] = Header(default=None, convert_underscores=False),
    x_account_id: Optional[str] = Header(default=None, convert_underscores=False),
    x_plan: Optional[str] = Header(default=None, convert_underscores=False),
):
    client = get_client()
    ctx = build_context(x_user_id, x_account_id, x_plan)
    detail = client.variation_detail(settings.LD_FLAG_KEY, ctx, default=False)

    payload: Dict[str, Any] = {"flag": settings.LD_FLAG_KEY, "value": detail.value}
    if settings.APP_DEBUG_REASONS:
        payload["reason"] = detail.reason
    return payload

@router.get("/healthz")
def healthz():
    return {"ok": True}

@router.get("/readyz")
def readyz():
    client = get_client()
    return {"ready": bool(client and client.is_initialized())}
