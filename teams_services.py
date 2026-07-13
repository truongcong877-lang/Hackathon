from sqlalchemy.orm import Session
from sqlalchemy import desc
from fastapi import Request, HTTPException, status

from models import WorldcupTeams
from schemas import TeamCreate, TeamUpdate, create_response


def test_connection_services(db: Session):
    try:
        db.execute("SELECT 1")
        return {
            "message": "Kết nối database thành công"
        }
    except Exception as err:
        return {
            "message": str(err)
        }


def get_all_teams_services(db: Session, req: Request):
    teams = db.query(WorldcupTeams).all()

    data = [
        {
            "id": team.id,
            "country_name": team.country_name,
            "coach_name": team.coach_name,
            "group_name": team.group_name,
            "points": team.points
        }
        for team in teams
    ]

    return create_response(
        req,
        status.HTTP_200_OK,
        "Lấy danh sách đội tuyển thành công",
        data
    )


def get_team_by_id_services(db: Session, req: Request, team_id: int):
    team = db.query(WorldcupTeams).filter(WorldcupTeams.id == team_id).first()

    if not team:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy đội tuyển"
        )

    data = {
        "id": team.id,
        "country_name": team.country_name,
        "coach_name": team.coach_name,
        "group_name": team.group_name,
        "points": team.points
    }

    return create_response(
        req,
        status.HTTP_200_OK,
        "Lấy chi tiết đội tuyển thành công",
        data
    )


def create_team_services(db: Session, req: Request, new_team: TeamCreate):
    team = WorldcupTeams(
        country_name=new_team.country_name,
        coach_name=new_team.coach_name,
        group_name=new_team.group_name,
        points=new_team.points
    )

    db.add(team)
    db.commit()
    db.refresh(team)

    data = {
        "id": team.id,
        "country_name": team.country_name,
        "coach_name": team.coach_name,
        "group_name": team.group_name,
        "points": team.points
    }

    return create_response(
        req,
        status.HTTP_201_CREATED,
        "Thêm đội tuyển thành công",
        data
    )


def update_team_services(db: Session, req: Request, team_id: int, update_team: TeamUpdate):
    team = db.query(WorldcupTeams).filter(WorldcupTeams.id == team_id).first()

    if not team:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy đội tuyển"
        )

    update_data = update_team.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(team, key, value)

    db.commit()
    db.refresh(team)

    data = {
        "id": team.id,
        "country_name": team.country_name,
        "coach_name": team.coach_name,
        "group_name": team.group_name,
        "points": team.points
    }

    return create_response(
        req,
        status.HTTP_200_OK,
        "Cập nhật đội tuyển thành công",
        data
    )


def delete_team_services(db: Session, req: Request, team_id: int):
    team = db.query(WorldcupTeams).filter(WorldcupTeams.id == team_id).first()

    if not team:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy đội tuyển"
        )

    db.delete(team)
    db.commit()

    return create_response(
        req,
        status.HTTP_200_OK,
        "Xóa đội tuyển thành công"
    )


def search_team_services(db: Session, req: Request, keyword: str):
    teams = db.query(WorldcupTeams).filter(
        WorldcupTeams.group_name.like(f"%{keyword}%")
    ).all()

    data = [
        {
            "id": team.id,
            "country_name": team.country_name,
            "coach_name": team.coach_name,
            "group_name": team.group_name,
            "points": team.points
        }
        for team in teams
    ]

    return create_response(
        req,
        status.HTTP_200_OK,
        "Tìm kiếm thành công",
        data
    )


def sort_team_services(db: Session, req: Request, order: str):
    if order.lower() == "asc":
        teams = db.query(WorldcupTeams).order_by(WorldcupTeams.points).all()
    else:
        teams = db.query(WorldcupTeams).order_by(desc(WorldcupTeams.points)).all()

    data = [
        {
            "id": team.id,
            "country_name": team.country_name,
            "coach_name": team.coach_name,
            "group_name": team.group_name,
            "points": team.points
        }
        for team in teams
    ]

    return create_response(
        req,
        status.HTTP_200_OK,
        "Sắp xếp thành công",
        data
    )