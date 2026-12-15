
from uuid import uuid4
from engine.search import find_best_move
from fastapi import FastAPI, HTTPException
from pathlib import Path
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from engine.game import Chess960Game


app = FastAPI(
    title="Chess960 AI",
    description="Our own Chess960 platform",
    version="0.1.0"
)

# Temporary in-memory game storage.
# We will add a database later.
games = {}
MAX_ACTIVE_GAMES = 250


class NewGameRequest(BaseModel):
    position_number: int = Field(default=518, ge=0, le=959)


class MoveRequest(BaseModel):
    uci: str


class AIRequest(BaseModel):
    depth: int = Field(default=2, ge=1, le=4)

def get_game_or_404(game_id):

    game = games.get(game_id)

    if game is None:
        raise HTTPException(
            status_code=404,
            detail="Game not found"
        )

    return game


def game_response(game_id, game):

    return {
        "game_id": game_id,
        "position_number": game.position_number,
        "fen": game.fen(),
        "turn": game.turn,
        "legal_moves": game.legal_moves_uci(),
        "history": game.move_history(),
        "status": game.status()
    }



@app.get("/")
def home():
    page = Path(__file__).with_name("index.html")
    return FileResponse(page, media_type="text/html")



@app.get("/api/health")
def health():

    return {
        "status": "online",
        "project": "Chess960 AI",
        "version": "0.1.0"
    }


@app.post("/api/games")
def create_game(request: NewGameRequest):

    # Keep memory bounded on the free hosting tier. Oldest games are
    # discarded first when the demo reaches its active-game limit.
    if len(games) >= MAX_ACTIVE_GAMES:
        oldest_game_id = next(iter(games))
        games.pop(oldest_game_id, None)

    game_id = str(uuid4())
    game = Chess960Game(request.position_number)
    games[game_id] = game

    return game_response(game_id, game)


@app.get("/api/games/{game_id}")
def get_game(game_id: str):

    game = get_game_or_404(game_id)

    return game_response(game_id, game)


@app.post("/api/games/{game_id}/moves")
def play_move(game_id: str, request: MoveRequest):

    game = get_game_or_404(game_id)

    try:
        san = game.play_uci(request.uci)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return {
        "played_move": san,
        **game_response(game_id, game)
    }

@app.post("/api/games/{game_id}/ai-move")
def ai_move(game_id: str, request: AIRequest):

    game = get_game_or_404(game_id)

    if game.status()["game_over"]:
        raise HTTPException(
            status_code=400,
            detail="Game is already finished"
        )

    result = find_best_move(
        game.board,
        depth=request.depth
    )

    if result["move"] is None:
        raise HTTPException(
            status_code=400,
            detail="No legal AI move available"
        )

    ai_uci = result["move"]

    san = game.play_uci(ai_uci)

    return {
        "played_move": san,
        "ai_uci": ai_uci,
        "search": {
            "depth": result["depth"],
            "nodes": result["nodes"],
            "qnodes": result["qnodes"],
            "score_cp": result["score_cp"]
        },
        **game_response(game_id, game)
    }


@app.post("/api/games/{game_id}/undo")
def undo_move(game_id: str):

    game = get_game_or_404(game_id)

    if not game.undo():
        raise HTTPException(
            status_code=400,
            detail="No moves to undo"
        )

    return game_response(game_id, game)
