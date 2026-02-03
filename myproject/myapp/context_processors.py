def language_context(request):
    """Provide simple translation strings based on session 'lang'.

    This is a minimal approach: templates can use the `LANG` mapping to
    display English or Hindi labels. It does not use Django's full i18n.
    """
    lang = request.session.get('lang', 'en')

    en = {
        'home': 'Home',
        'women': 'Women',
        'men': 'Men',
        'kids': 'Kids',
        'profile': 'Profile',
        'logout': 'Logout',
        'login': 'Login',
        'register': 'Register',
        'wishlist': 'Wishlist',
        'bag': 'Bag',
        'free_shipping': 'FREE SHIPPING* FROM INDIA TO SINGAPORE'
    }

    hi = {
        'home': 'होम',
        'women': 'महिलाएँ',
        'men': 'पुरुष',
        'kids': 'बच्चे',
        'profile': 'प्रोफ़ाइल',
        'logout': 'लॉगआउट',
        'login': 'लॉगिन',
        'register': 'रजिस्टर',
        'wishlist': 'इच्छा-सूची',
        'bag': 'बैग',
        'free_shipping': 'भारत से सिंगापुर तक मुफ़्त शिपिंग*'
    }

    return {
        'LANG': hi if lang == 'hi' else en,
        'CURRENT_LANG': lang,
    }
