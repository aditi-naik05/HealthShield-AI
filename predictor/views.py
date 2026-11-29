from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import PredictionForm, GENDER_CHOICES
from . import ml_utils


def home(request):
    return render(request, 'predictor/home.html')


def predict(request):
    """
    GET  -> show the prediction form
    POST -> validate input, calculate BMI, run the RF model, then
            redirect to the result page (Post/Redirect/Get pattern so
            a page refresh never re-submits the form).
    """
    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            bmi = ml_utils.calculate_bmi(
                weight_kg=data['weight'],
                height_cm=data['height'],
            )

            try:
                premium = ml_utils.predict_premium(
                    age=data['age'],
                    gender=data['gender'],
                    cover=float(data['cover']),
                    bmi=bmi,
                )
            except Exception:
                messages.error(
                    request,
                    "We couldn't generate a prediction right now. Please try again."
                )
                return render(request, 'predictor/predict.html', {'form': form})

            category = ml_utils.bmi_category(bmi)

            # Stash everything the result page needs in the session
            # (PRG pattern — keeps the result page refresh-safe).
            request.session['hs_result'] = {
                'age': data['age'],
                'gender': dict(GENDER_CHOICES).get(data['gender'], data['gender']),
                'cover': data['cover'],
                'height': data['height'],
                'weight': data['weight'],
                'bmi': bmi,
                'bmi_label': category['label'],
                'bmi_tone': category['tone'],
                'premium': premium,
            }
            return redirect('predictor:result')
    else:
        form = PredictionForm()

    return render(request, 'predictor/predict.html', {'form': form})


def result(request):
    data = request.session.get('hs_result')
    if not data:
        messages.info(request, 'Please fill in your details to get a prediction first.')
        return redirect('predictor:predict')

    return render(request, 'predictor/result.html', {'r': data})


def about(request):
    return render(request, 'predictor/about.html')
