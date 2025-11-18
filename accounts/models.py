from django.db import models
# AbstractUserクラスをインポート
# Djangoが提供する標準のユーザーモデル（User）の抽象クラスです。
# AbstractUserは、Djangoの認証機能を持つユーザーモデルの基本形で、
# ユーザー名、パスワード、メールアドレスなどのフィールドを含んでいます。
from django.contrib.auth.models import AbstractUser

# AbstractUserを継承して、独自のユーザーモデル CustomUser を定義しています。
# これにより、標準のユーザーモデルに加えて、独自のフィールドやメソッドを
# 追加することが可能になります。
class CustomUser(AbstractUser):
    '''
    Userモデルを継承したカスタムユーザーモデル
    '''
    pass


