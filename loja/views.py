from django.shortcuts import render


def sobre_nos(request):
    contexto = {
        'loja': 'LookIF',
        'fundacao': 2012,
        'servicos': [
            'Entrega rápida',
            'Troca grátis',
            'Suporte 24h',
        ],
    }

    return render(request, 'loja/sobre.html', contexto)

def lista_produtos(request):

    contexto = {
        'titulo': 'Produtos',
        'loja': 'LookIF',
        'produtos': [
            {'nome': 'Camiseta', 'preco': 49.90},
            {'nome': 'Calça Jeans', 'preco': 119.90},
            {'nome': 'Boné', 'preco': 20.00},
            {'nome': 'Tênis', 'preco': 209.90},
            {'nome': 'Meia', 'preco': 11.90},
        ]
    }

    return render(request, 'loja/produtos.html', contexto)
