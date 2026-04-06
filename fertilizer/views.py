from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Fertilizer

def home(request):
    """Home page with banner"""
    return render(request, 'fertilizer/home.html')

def suggest_fertilizer(request):
    """Form page for fertilizer suggestions"""
    if request.method == 'POST':
        crop = request.POST.get('crop')
        soil_type = request.POST.get('soil_type')
        
        # Get fertilizer recommendations based on hardcoded rules
        recommendations = get_fertilizer_recommendations(crop, soil_type)
        
        return render(request, 'fertilizer/results.html', {
            'recommendations': recommendations,
            'crop': crop,
            'soil_type': soil_type
        })
    
    return render(request, 'fertilizer/suggest.html')

def about(request):
    """About page"""
    return render(request, 'fertilizer/about.html')

def get_fertilizer_recommendations(crop, soil_type):
    """Hardcoded fertilizer recommendation logic"""
    recommendations = []
    
    # Define fertilizer data
    fertilizers_data = {
        'Urea': {
            'name': 'Urea',
            'image': '/static/images/urea.jpg',
            'description': 'High nitrogen fertilizer ideal for promoting vegetative growth and improving crop yield.',
            'suitable_crops': 'Rice, Wheat, Maize, Cotton'
        },
        'DAP': {
            'name': 'DAP (Diammonium Phosphate)',
            'image': '/static/images/dap.jpg',
            'description': 'Rich in phosphorus and nitrogen, perfect for root development and early plant growth.',
            'suitable_crops': 'Rice, Wheat, Maize'
        },
        'NPK': {
            'name': 'NPK 20-20-0',
            'image': '/static/images/npk.jpg',
            'description': 'Balanced fertilizer with nitrogen and phosphorus for healthy plant development.',
            'suitable_crops': 'Wheat, Maize, Cotton'
        },
        'Potash': {
            'name': 'Potash',
            'image': '/static/images/potash.jpg',
            'description': 'Essential for fruit development, disease resistance, and overall plant health.',
            'suitable_crops': 'Wheat, Tomato, Cotton'
        },
        'Superphosphate': {
            'name': 'Superphosphate',
            'image': '/static/images/superphosphate.jpg',
            'description': 'High phosphorus content for root development and flowering.',
            'suitable_crops': 'Cotton, Tomato'
        },
        'Compost': {
            'name': 'Compost',
            'image': '/static/images/compost.jpg',
            'description': 'Organic fertilizer that improves soil structure and provides slow-release nutrients.',
            'suitable_crops': 'Tomato, All crops'
        },
        'Ammonium Sulphate': {
            'name': 'Ammonium Sulphate',
            'image': '/static/images/ammonium_sulphate.jpg',
            'description': 'Sulphur-rich fertilizer that also provides nitrogen for plant growth.',
            'suitable_crops': 'Tomato, Cotton'
        },
        'Organic Manure': {
            'name': 'Generic Organic Manure',
            'image': '/static/images/organic_manure.jpg',
            'description': 'Natural fertilizer that improves soil fertility and provides balanced nutrition.',
            'suitable_crops': 'All crops'
        }
    }
    
    # Hardcoded recommendation rules
    if crop == "Rice" and soil_type == "Clay":
        recommendations = [fertilizers_data['Urea'], fertilizers_data['DAP']]
    elif crop == "Wheat" and soil_type == "Loamy":
        recommendations = [fertilizers_data['NPK'], fertilizers_data['Potash']]
    elif crop == "Cotton" and soil_type == "Sandy":
        recommendations = [fertilizers_data['Superphosphate'], fertilizers_data['Urea']]
    elif crop == "Tomato" and soil_type == "Alluvial":
        recommendations = [fertilizers_data['Compost'], fertilizers_data['Ammonium Sulphate']]
    else:
        recommendations = [fertilizers_data['Organic Manure']]
    
    return recommendations