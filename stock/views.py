from django.shortcuts import render
from django.views.generic import TemplateView
from .import company_search

from django.views.generic import FormView
from django.urls import reverse_lazy
from .forms import ContactForm
from django.contrib import messages
from django.core.mail import EmailMessage

class IndexView(TemplateView):
    template_name='index.html'

class ContactView(FormView):
    template_name='contact.html'
    form_class=ContactForm
    success_url=reverse_lazy('stock:contact')

    def form_valid(self, form):
        name=form.cleaned_data['name']
        email=form.cleaned_data['email']
        title=form.cleaned_data['title']
        message=form.cleaned_data['message']
        subject='お問い合わせ: {}'.format(title)
        message=\
            '送信者: {0}\nメールアドレス: {1}\n タイトル:{2}\n メッセージ:\n{3}'\
            .format(name,email,title,message)
        form_email='admin@example.com'
        to_list=['admin@example.com']
        message=EmailMessage(subject=subject,
                             body=message,
                             from_email=form_email,
                             to=to_list)
        message.send()
        messages.success(
            self.request,'お問い合わせは正常に送信されました。')
        return super().form_valid(form)

def get_name_for(name):
    if not name:
        return '',''
    else:
        code,found_name=company_search.company_search_request(name)
        return code

def home(request):
    stock_code=request.GET.get('stock_code','') or request.GET.get('q','')
    stock_name=request.GET.get('stock_name','')
    context={'stock_code':stock_code, 'stock_name':stock_name,'model':'chart'}
    return render(request,'home.html',context)

def index(request):
    stock_code=(request.GET.get('stock_code', '') or '').strip()
    stock_name=(request.GET.get('stock_name', '') or '').strip()
    context={'stock_code': stock_code,'stock_name': stock_name,'mode': 'chart'}
    return render(request,'chart.html',context)


def search(request):
    q=request.GET.get('q', '').strip()
    stock_code,stock_name=company_search.company_search_request(q)
    context={'stock_code':stock_code,'stock_name':stock_name,'mode':'search'}
    return render(request,'news.html',context)

def search_home(request):
    q=request.GET.get('q', '').strip()
    stock_code,stock_name=company_search.company_search_request(q)
    context={'stock_code':stock_code,'stock_name':stock_name,'mode':'search'}
    return render(request,'home.html',context)

def news(request):
    stock_code=request.GET.get('stock_code')
    stock_name=request.GET.get('stock_name')
    context={'stock_code':stock_code,'stock_name':stock_name,'mode':'news'}
    return render(request,'news.html',context)
