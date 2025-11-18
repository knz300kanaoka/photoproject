from django.contrib import admin
# CustomUserをインポート
from .models import CustomUser

# Djangoの管理画面で CustomUser をどのように表示するかを定義するクラスです。
# ModelAdmin を継承して、表示項目や操作方法をカスタマイズできます。
class CustomUserAdmin(admin.ModelAdmin):
  '''管理ページのレコード一覧に表示するカラムを設定するクラス
  
  '''
  # レコード一覧にidとusernameを表示
  #   管理画面の一覧ページで表示するカラム（列）を指定します。
  # この場合、ユーザーの id と username を一覧に表示します。
  list_display = ('id', 'username')
  # 表示するカラムにリンクを設定
  # 一覧ページで、どの項目をクリックすると詳細ページに移動できるかを指定します。
  # id と username にリンクが付き、クリックするとそのユーザーの詳細編集画面に移動できます。
  list_display_links = ('id', 'username')

# Django管理サイトにCustomUser、CustomUserAdminを登録する
# Djangoの管理画面に CustomUser モデルを登録します。
# 第二引数に CustomUserAdmin を指定することで、表示方法をカスタマイズした設定が反映されます。
admin.site.register(CustomUser, CustomUserAdmin)
