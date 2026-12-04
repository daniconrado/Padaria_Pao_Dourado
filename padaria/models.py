from django.db import models

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=6, decimal_places=2)
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.nome

class Pedido(models.Model):
    OPCOES_ENTREGA = [
        ('Retirada', 'Retirada na Padaria'),
        ('Entrega', 'Entrega em Domicílio'),
    ]
    nome_cliente = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)
    tipo_entrega = models.CharField(max_length=20, choices=OPCOES_ENTREGA, default='Retirada')
    endereco = models.CharField(max_length=200, blank=True, null=True)
    data_pedido = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido de {self.nome_cliente} - {self.produto.nome}"