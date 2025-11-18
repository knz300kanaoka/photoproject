from django.forms import ModelForm
from .models import PhotoPost

# Djangoのフォーム機能を使って、PhotoPostモデルに基づいたフォームを作成
# ModelForm は Django のフォームクラスの一種で、
# モデル（データベースのテーブル）と連携してフォームを自動生成
class PhotoPostForm(ModelForm):

    class Meta:
        # このフォームが PhotoPost モデルに基づいている
        model = PhotoPost
        # フォームで使用するフィールドを指定
        fields = ['category', 'title', 'comment', 'image1', 'image2']