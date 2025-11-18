from django.urls import path
# viewsモジュールをインポート
from . import views
# viewsをインポートしてauth_viewという記名で利用する
# django.contrib.auth.views には、ログイン・ログアウト・
# パスワード変更・リセットなどの認証関連のビュー関数が含まれています。
from django.contrib.auth import views as auth_views

# URLパターンを逆引きできるように名前を付ける
app_name = 'accounts'

# URLパターンを登録するための変数
urlpatterns = [
    # サインアップページのビューの呼び出し
    # 「http(s)://<ホスト名>/signup/」へのアクセスに対して、
    # viewsモジュールのSignUpViewをインスタンス化する
    path('signup/',
         views.SignUpView.as_view(),
         name='signup'),
    
    # サインアップ完了ページのビューの呼び出し
    # 「http(s)://<ホスト名>/signup_success/」へのアクセスに対して、
    # viewsモジュールのSignUpSuccessViewをインスタンス化する
    path('signup_success/',
         views.SignUpSuccessView.as_view(),
         name='signup_success'),


    # urlpatterns の中の login と logout の部分は、Djangoが提供する**認証機能（ログイン・ログアウト）**を
    # 使って、ユーザーのログイン処理とログアウト処理を簡単に実装しています。

    # ログインページの表示
    # 「http(s)://<ホスト名>/signup/」へのアクセスに対して、
    # django.contrib.auth.views.LoginViewをインスタンス化して
    # ログインページを表示する
    # ユーザーが /login/ にアクセス。
    # login.html が表示され、ユーザー名とパスワードを入力。
    # 入力された情報が Django の認証システムで検証される。
    # 認証に成功すると、ログイン状態になり、next パラメータがあればそのURLへ、
    # なければ settings.LOGIN_REDIRECT_URL にリダイレクトされる。
    # また、ユーザー情報がuserオブジェクトに格納される。    
    path('login/',
         # ログイン用のテンプレート(フォーム)をレンダリング
         # Djangoが提供するログイン用のビュー（LoginView）を使って、ログインフォームを表示・処理。
         auth_views.LoginView.as_view(template_name='login.html'),
         name='login'
         ),
    
    # ログアウトを実行
    # 「http(s)://<ホスト名>/logout/」へのアクセスに対して、
    # django.contrib.auth.views.logoutViewをインスタンス化して
    # ログアウトさせる
    # ユーザーが /logout/ にアクセス。
    # Djangoがセッション情報を削除し、ログアウト処理を実行。
    # logout.html が表示される。
    path('logout/',
         # Djangoが提供するログアウト用のビュー（LogoutView）を使って、ログアウト処理を実行。
         auth_views.LogoutView.as_view(template_name='logout.html'),
         name='logout'
         ),
]