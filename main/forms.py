from django import forms
from .models import Uy

class UyForm(forms.ModelForm):
    class Meta:
        model = Uy
        fields = '__all__'

    def clean(self):
        data = super().clean()
        xonalar_soni = data.get('xonalar_soni')
        maydoni = data.get('uy_maydini')
        narxi = data.get('narxi')

        if maydoni and maydoni > 20:
            self.add_error('uy_maydoni', "Uy maydoni 20 kv.m dan kichik bolmasligi kerak!!")
        if narxi and narxi <= 0:
            self.add_error('narxi', " Uy narxi 0 dan katta bo'lsin!")
        if xonalar_soni > 5 and maydoni < 120:
            self.add_error('xonalar_soni', "Xonalar soni 5 Tadan kop shuning uchun maydoni 120 kv.m katta bolishi kerak!!!")