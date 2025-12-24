from shop_app.database.models import UserProfile, RefreshToken, Category, SubCategory, Product, ProductImage, Review
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class CategoryAdmin(ModelView, model = Category):
    column_list = [Category.id, Category.category_name]

class ProductAdmin(ModelView, model = Product):
    column_list = [Product.product_name]

class RefreshTokenAdmin(ModelView, model = RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.token_user]

class SubCategoryAdmin(ModelView, model = SubCategory):
    column_list = [SubCategory.subcategory_name]


class ProductImageAdmin(ModelView, model = ProductImage):
    column_list = [ProductImage.image]

class ReviewAdmin(ModelView, model = Review):
    column_list = [Review.comment, Review.stars]
