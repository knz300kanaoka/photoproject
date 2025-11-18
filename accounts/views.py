from django.shortcuts import render
from django.views.generic import CreateView, TemplateView
from .forms import CustomUserCreationForm
from django.urls import reverse_lazy

# CreateView は、Djangoの汎用ビューの一つで、モデルの新しいインスタンス（レコード）を
# 作成するためのビューです。
# このクラスでは、ユーザー登録フォームを使って新しいユーザーを作成します。
class SignUpView(CreateView):
    '''サインアップページのビュー
    
    '''
    # forms.pyで定義したフォームのクラス
    # 使用するフォームクラスを指定します。
    # CustomUserCreationForm は、forms.py で定義された 
    # Django の UserCreationForm をカスタマイズしたもの。
    form_class = CustomUserCreationForm
    # レンダリングするテンプレート
    template_name = "signup.html"
    # サインアップ完了後のリダイレクト先のURLパターン
    # フォーム送信が成功した後にリダイレクトするURLを指定します。
    success_url = reverse_lazy('accounts:signup_success')

    # フォームがバリデーションを通過したときに呼ばれるメソッドです。
    # CreateView の form_valid() をオーバーライドしています。
    # form_valid(self, form) の第2引数 form は、
    # Djangoのフォームクラスのインスタンスです。
    # このインスタンスには、ユーザーが送信したデータが格納されており、
    # バリデーション（入力チェック）を通過した状態で渡されます。
    # この form は、form_class で指定した CustomUserCreationForm のインスタンスです。
    # つまり、ユーザーが入力したサインアップ情報（ユーザー名、パスワードなど）が含まれています。
    # form.cleaned_data['username']など
    def form_valid(self, form):
        '''CreateViewクラスのform_valid()をオーバーライド
        
        フォームのバリデーションを通過したときに呼ばれる
        フォームデータの登録を行う
        
        parameters:
          form(django.forms.Form):
            form_classに格納されているCustomUserCreationFormオブジェクト
        Return:
          HttpResponseRedirectオブジェクト:
            スーパークラスのform_valid()の戻り値を返すことで、
            success_urlで設定されているURLにリダイレクトさせる
        '''
        # formオブジェクトのフィールドの値をデータベースに保存
        # save() メソッドを呼ぶことで、フォームのデータを使って新しいユーザーオブジェクトを
        # データベースに保存します。
        # CustomUserCreationForm が ModelForm を継承している場合、このメソッドが使えます。
        user = form.save()
        # self.object に保存したユーザーオブジェクトを代入することで、
        # ビューの中でそのオブジェクトを参照できるようになります。
        self.object = user
        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        # 親クラスの form_valid() を呼び出して、success_url にリダイレクトします。
        return super().form_valid(form)

class SignUpSuccessView(TemplateView):
    '''サインアップ成功ページのビュー
    
    '''
    # レンダリングするテンプレート
    template_name = "signup_success.html"