from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.forms import modelformset_factory
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Question, Choice, Score
from .forms import QuestionForm, ChoiceForm
from django.views.generic import FormView
# django.urlsからreverse_lazyをインポート
from django.urls import reverse_lazy
# formsモジュールからContactFormをインポート
from .forms import ContactForm
# django.contribからmesseagesをインポート
from django.contrib import messages
# django.core.mailモジュールからEmailMessageをインポート
from django.core.mail import EmailMessage
def home_view(request):
    return render(request, 'home.html')

@login_required
def quiz_view(request):
    questions = Question.objects.all()
    return render(request, 'quiz.html', {'questions': questions})

@login_required
def submit_score_view(request):
    if request.method == 'POST':
        points = 0
        questions = Question.objects.all()
        for question in questions:
            choice_id = request.POST.get(f"q{question.id}")
            if choice_id:
                try:
                    choice = Choice.objects.get(id=choice_id, question=question)
                    if choice.is_correct:
                        points += 1
                except Choice.DoesNotExist:
                    pass

        Score.objects.create(user=request.user, points=points)
        return redirect('gameapp:result', score=points)

    return redirect('gameapp:quiz')

def result_view(request, score):
    return render(request, 'result.html', {'score': score})

def scoreboard_view(request):
    scores = Score.objects.order_by('-date')
    return render(request, 'scoreboard.html', {'scores': scores})

@login_required
def create_quiz_view(request):
    ChoiceFormSet = modelformset_factory(Choice, form=ChoiceForm, extra=4)
    if request.method == 'POST':
        q_form = QuestionForm(request.POST)
        c_formset = ChoiceFormSet(request.POST, queryset=Choice.objects.none())
        if q_form.is_valid() and c_formset.is_valid():
            question = q_form.save()
            choices = c_formset.save(commit=False)
            for choice in choices:
                choice.question = question
                choice.save()
            return redirect('gameapp:index')
    else:
        q_form = QuestionForm()
        c_formset = ChoiceFormSet(queryset=Choice.objects.none())
    return render(request, 'create_quiz.html', {'q_form': q_form, 'c_formset': c_formset})

@login_required
def delete_question_view(request, question_id):
    question = get_object_or_404(Question, id=question_id)
    question.delete()
    return redirect('gameapp:quiz')

@login_required
def reset_scoreboard_view(request):
    if request.user.is_staff:
        Score.objects.all().delete()
    return redirect('gameapp:scoreboard')

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('gameapp:index')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


class ContactView(FormView):
    '''問い合わせページを表示するビュー
    
    フォームで入力されたデータを取得し、メールの作成と送信を行う
    '''
    # contact.htmlをレンダリングする
    template_name ='contact.html'
    # クラス変数form_classにforms.pyで定義したContactFormを設定
    form_class = ContactForm
    # 送信完了後にリダイレクトするページ
    success_url = reverse_lazy('gameapp:contact')
      
    def form_valid(self, form):
        '''FormViewクラスのform_valid()をオーバーライド
        
        フォームのバリデーションを通過したデータがPOSTされたときに呼ばれる
        メール送信を行う
        
        parameters:
          form(object): ContactFormのオブジェクト
        Return:
          HttpResponseRedirectのオブジェクト
          オブジェクトをインスタンスかするとsuccess_urlで
          設定されているURLにリダイレクトされる
        '''
        # フォームに入力されたデータをフィールド名を指定して取得
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']
        # メールのタイトルの書式を設定
        subject = 'お問い合わせ: {}'.format(title)
        # フォームの入力データの書式を設定
        message = \
          '送信者名: {0}\nメールアドレス: {1}\n タイトル:{2}\n メッセージ:\n{3}' \
          .format(name, email, title, message)
        # メールの送信元のアドレス(Gmail)
        from_email = 'toshiyakinjo@gmail.com'
        # 送信先のメールアドレス(Gmail)
        to_list = ['toshiyakinjo@gmail.com']
        # EmailMessageオブジェクトを生成
        message = EmailMessage(subject=subject,
                               body=message,
                               from_email=from_email,
                               to=to_list,
                               )
        # EmailMessageクラスのsend()でメールサーバーからメールを送信
        message.send()
        # 送信完了後に表示するメッセージ
        messages.success(
          self.request, 'お問い合わせは正常に送信されました。')
        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        return super().form_valid(form)
