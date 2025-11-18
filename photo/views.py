from django.shortcuts import render
# django.views.genericからTemplateView、ListViewをインポート
from django.views.generic import TemplateView, ListView
# django.views.genericからCreateViewをインポート
from django.views.generic import CreateView
# formsモジュールからPhotoPostFormをインポート
from .forms import PhotoPostForm
# django.urlsからreverse_lazyをインポート
from django.urls import reverse_lazy
# method_decoratorをインポート
# デコレーターとは？
# 関数やクラスに「追加の機能」を簡単にくっつける仕組み
from django.utils.decorators import method_decorator
# login_requiredをインポート
# 「このページはログインしている人だけ見られるようにしたい！」
# というときに使うアクセス制限の機能
from django.contrib.auth.decorators import login_required

# modelsモジュールからモデルPhotoPostをインポート
from .models import PhotoPost

class IndexView(ListView):
    # index.htmlをレンダリングする
    template_name ='index.html'
    # モデルBlogPostのオブジェクトにorder_by()を適用して
    # 投稿日時の降順で並べ替える
    # 通常は model = モデル名 を指定
    # queryset = モデル.objects.フィルタ() を指定することで、取得するデータをカスタマイズ
    queryset = PhotoPost.objects.order_by('-posted_at')
    # 1ページに表示するレコードの件数
    paginate_by = 9

# デコレーターにより、CreatePhotoViewへのアクセスはログインユーザーに限定される
# ログイン状態でなければsettings.pyのLOGIN_URLにリダイレクトされる
# 写真投稿ページのビュー
# 継承元: CreateView（モデルの新規作成に使う汎用ビュー）
# ログイン制限: @method_decorator(login_required, name='dispatch') によって、
# ログインしていないユーザーはアクセスできません
# 未ログインの場合は settings.py の LOGIN_URL にリダイレクト
# リクエストが来たときに最初に呼ばれるメソッドが dispatch()
@method_decorator(login_required, name='dispatch')
class CreatePhotoView(CreateView):
    # forms.pyのPhotoPostFormをフォームクラスとして登録
    form_class = PhotoPostForm
    # レンダリングするテンプレート
    template_name = "post_photo.html"
    # フォームデータ登録完了後のリダイレクト先
    # 投稿成功後にリダイレクトするURL
    success_url = reverse_lazy('photo:post_done')
    
    # フォームがバリデーションを通過したときの処理
    def form_valid(self, form):
        # commit=False
        # フォームから取得したデータを一時的に保存するが、まだデータベースには保存しない
        postdata = form.save(commit=False)
        # 投稿ユーザーのidを取得してモデルのuserフィールドに格納
        # 投稿者情報を追加
        postdata.user = self.request.user
        # 投稿データをデータベースに登録
        # DBに保存
        postdata.save()
        # リダイレクト処理を実行
        return super().form_valid(form)        


# 投稿完了後に表示されるページ。
class PostSuccessView(TemplateView):

    template_name ='post_success.html'


# ListViewは通常queryset属性で表示するデータを指定しますが、
# ここではURLパラメータ（カテゴリID）に応じて動的に絞り込みたいので
# get_queryset()をオーバーライドしています。
class CategoryView(ListView):
    '''カテゴリページのビュー

    Attributes:
      template_name: レンダリングするテンプレート
      paginate_by: 1ページに表示するレコードの件数
    '''
    # index.htmlをレンダリングする
    template_name ='index.html'
    # 1ページに表示するレコードの件数
    paginate_by = 9

    # ListViewは通常queryset属性で表示するデータを指定しますが、
    # ここではURLパラメータ（カテゴリID）に応じて動的に絞り込みたいので
    # get_queryset()をオーバーライドしています。
    def get_queryset(self):
      '''クエリを実行する

      self.kwargsの取得が必要なため、クラス変数querysetではなく、
      get_queryset（）のオーバーライドによりクエリを実行する

      Returns:
        クエリによって取得されたレコード
      '''
      # self.kwargs は、Djangoのクラスベースビュー（CBV）で、
      # URLパターンから渡されたキーワード引数を保持する辞書
      # self.kwargsでキーワードの辞書を取得し、
      # categoryキーの値(Categorysテーブルのid)を取得
      category_id = self.kwargs['category']
      # filter(フィールド名=id)で絞り込む
      categories = PhotoPost.objects.filter(
        category=category_id).order_by('-posted_at')
      # クエリによって取得されたレコードを返す
      return categories


class UserView(ListView):
    '''ユーザーの投稿一覧ページのビュー
    
    Attributes:
      template_name: レンダリングするテンプレート
      paginate_by: 1ページに表示するレコードの件数
    '''
    # index.htmlをレンダリングする
    template_name ='index.html'
    # 1ページに表示するレコードの件数
    paginate_by = 9

    def get_queryset(self):
      '''クエリを実行する
      
      self.kwargsの取得が必要なため、クラス変数querysetではなく、
      get_queryset（）のオーバーライドによりクエリを実行する
      
      Returns:
        クエリによって取得されたレコード
      '''
      # self.kwargsでキーワードの辞書を取得し、
      # userキーの値(ユーザーテーブルのid)を取得
      user_id = self.kwargs['user']
      # filter(フィールド名=id)で絞り込む
      user_list = PhotoPost.objects.filter(
        user=user_id).order_by('-posted_at')
      # クエリによって取得されたレコードを返す
      return user_list
