from pydantic import BaseModel, Field
from typal.bools import OptBool


class IsDefault[T: OptBool = OptBool](BaseModel):
    is_default: T = Field(description="Whether is default")


class IsRoot[T: OptBool = OptBool](BaseModel):
    is_root: T = Field(description="Whether is root")


class IsParent[T: OptBool = OptBool](BaseModel):
    is_parent: T = Field(description="Whether is parent")


class IsChild[T: OptBool = OptBool](BaseModel):
    is_child: T = Field(description="Whether is child")


class IsLeaf[T: OptBool = OptBool](BaseModel):
    is_leaf: T = Field(description="Whether is leaf")
