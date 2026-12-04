from django.shortcuts import render
from .models import Produto, Pedido

def index(request):
    produtos = Produto.objects.filter(disponivel=True)
    pedido_feito = False

    if request.method == 'POST':
        nome_cliente = request.POST.get('nome_cliente')
        telefone = request.POST.get('telefone')
        produto_id = request.POST.get('produto_id')
        quantidade = request.POST.get('quantidade')
        tipo_entrega = request.POST.get('tipo_entrega')
        endereco = request.POST.get('endereco')

        produto_selecionado = Produto.objects.get(id=produto_id)

        Pedido.objects.create(
            nome_cliente=nome_cliente,
            telefone=telefone,
            produto=produto_selecionado,
            quantidade=quantidade,
            tipo_entrega=tipo_entrega,
            endereco=endereco
        )
        pedido_feito = True

    return render(request, 'index.html', {
        'produtos': produtos,
        'pedido_feito': pedido_feito
    })