from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.Form):
	username = forms.CharField(error_messages={'required':"Vous dévez renseigner un username"},label="Username",widget=forms.TextInput(attrs={"placeholder":"Saisir votre username","class":"form-control"}))
	email = forms.CharField(error_messages={'required':"Vous dévez renseigner un email"},label="Email",widget=forms.EmailInput(attrs={"placeholder":"Saisir votre email","class":"form-control"}))
	password = forms.CharField(error_messages={'required':"Vous dévez renseigner un mot de passe"},label="Password",widget=forms.PasswordInput(attrs={"placeholder":"mot de passe","class":"form-control"}))
	confirmpassword = forms.CharField(error_messages={'required':"Vous dévez  confirmer un mo de passe "},label="Confirm Password",widget=forms.PasswordInput(attrs={"placeholder":"mot de passe","class":"form-control"}))
	
	def clean_password(self):
		if self.data['password'] !=  self.data['confirmpassword']:
			raise forms.ValidationError('Les mot de passe ne correspondent pas')
		return  self.data['password']
		
	def clean(self,*args,**kwargs):
		self.clean_password()
		return super(RegisterForm,self).clean(*args,**kwargs)
		
	
class LoginForm(forms.Form):
	username = forms.CharField(error_messages={'required':"Vous dévez renseigner un username"},label="Username",widget=forms.TextInput(attrs={"placeholder":"Saisir votre username","class":"form-control"}))
	password = forms.CharField(error_messages={'required':"Vous dévez renseigner un mot de passe"},label="Password",widget=forms.PasswordInput(attrs={"placeholder":"mot de passe","class":"form-control"}))
	
	
		