from pydantic import BaseModel, Field

class Pros(BaseModel):
    benefit:  str = Field(..., description='benefits of given topics')

class Cons(BaseModel):
    drawback: str = Field(..., description='benefits of given topics')

class FAQ(BaseModel):
    qus: str = Field(..., description='question of the faq')
    ans: str = Field(..., description='answer of the faq question')

class Tags(BaseModel):
    tags: str = Field(..., description="tag for the article")

class Uses(BaseModel):
    uses: list[str] = Field(..., description="The uses for the article")


class Article(BaseModel):
    title: str = Field(..., description="title of the article")
    introduction: str = Field(..., description="intro section of the article")
    pros: list[Pros]
    cons: list[Cons]
    uses: list[Uses]
    tags: list[Tags]
    uses: list[Uses]
    faq: list[FAQ]
    conclusion: str = Field(..., description='conclusion section of article')
    