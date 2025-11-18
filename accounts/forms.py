# このコードは、Djangoでカスタムユーザーモデル CustomUser を使って
# ユーザー登録フォームを作成するためのものです。
# 標準の UserCreationForm を継承して、CustomUser に対応させています。

# UserCreationFormクラスをインポート
# Djangoが提供する「ユーザー新規作成用フォーム」。
# パスワードの入力欄が2つ（確認用含む）あり、バリデーションも自動で行ってくれます。
from django.contrib.auth.forms import UserCreationForm
# models.pyで定義したカスタムUserモデルをインポート
from .models import CustomUser

# UserCreationForm を継承して、CustomUser に対応したフォームを作成しています。
# このフォームを使うことで、管理画面や一般ユーザー向けの登録画面で 
# CustomUser を使ったユーザー登録が可能になります。
class CustomUserCreationForm(UserCreationForm):
    '''UserCreationFormのサブクラス
    '''
    # Djangoのフォームクラスでは、Meta クラスを使ってモデルとの連携やフォームの設定を行います。
    class Meta:
        '''UserCreationFormのインナークラス
        
        Attributes:
          model:連携するUserモデル
          fields:フォームで使用するフィールド
        '''
        # 連携するUserモデルを設定
        # このフォームが操作する対象のモデルを指定します。
        # ここでは、models.py で定義した CustomUser モデルを使います。
        model = CustomUser
        # フォームで使用するフィールドを設定
        # ユーザー名、メールアドレス、パスワード、パスワード(確認用)
        # フォームで表示・入力させるフィールドを指定します。
        # username：ユーザー名
        # email：メールアドレス
        # password1：パスワード
        # password2：パスワード（確認用）
        fields = ('username', 'email', 'password1', 'password2')
