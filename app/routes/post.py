from fastapi import Depends, HTTPException, Response,status,APIRouter
from .. import models,schemas,auth2
from ..database import  get_db
from sqlalchemy.orm import Session
from typing import List,Optional
from sqlalchemy import func

router=APIRouter(
    prefix="/posts",
    tags=["Posts"]
)




@router.get("/", response_model=List[schemas.PostOut])
def get_posts(db: Session = Depends(get_db),limit:int =10,skip:int=0,search:Optional[str]=""):
    # cursor.execute("SELECT * FROM posts")
    # posts = cursor.fetchall()
    
    posts=db.query(models.Post,func.count(models.Vote.post_id).label("votes")).outerjoin(models.Vote,models.Vote.post_id==models.Post.id).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
   
    return [
        {
            "post": post,
            "votes": votes
        }
        for post, votes in posts
    ]

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.Post)
def create_post(payload: schemas.PostCreate,db: Session = Depends(get_db),current_user:int =Depends(auth2.get_current_user)):
    # cursor.execute("INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING *", 
    #                (payload.title, payload.content, payload.published))
    # new_post = cursor.fetchone()
    # conection.commit()
   
    new_post = models.Post( owner_id=current_user.id,**payload.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return  new_post


@router.get("/{id}",response_model=schemas.PostOut)
def get_post(id: int, db: Session = Depends(get_db)):
    # cursor.execute("SELECT * FROM posts WHERE id = %s", (id,))
    # post = cursor.fetchone()
    post=db.query(models.Post,func.count(models.Vote.post_id).label("votes")).outerjoin(models.Vote,models.Vote.post_id==models.Post.id).group_by(models.Post.id).filter(models.Post.id == id).first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    post, votes = post

    return   {
            "post": post,
            "votes": votes
        }
       
    


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT,)
def delete_post(id: int,db: Session = Depends(get_db),current_user:int =Depends(auth2.get_current_user)):
    # cursor.execute("DELETE FROM posts WHERE id = %s RETURNING *", (id,))
    # post = cursor.fetchone()
    post = db.query(models.Post).filter(models.Post.id == id).first()
    
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="not authorized to perform request action")
    
   
    db.delete(post)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}")
def update_post(id: int, payload: schemas.PostCreate,db: Session = Depends(get_db),current_user:int =Depends(auth2.get_current_user)):
    # cursor.execute("UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *", 
    #                (payload.title, payload.content, payload.published, id))
    # post = cursor.fetchone()

    query = db.query(models.Post).filter(models.Post.id == id)
    post = query.first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="not authorized to perform request action")
    
    
    # conection.commit()
    query.update(payload.dict(), synchronize_session=False)
    
    db.commit()
   
    return  query.first()