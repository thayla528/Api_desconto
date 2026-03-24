"""
Situação Problema: API de Cupom de Desconto Dinâmico
1. Cenário
Uma loja de departamentos quer automatizar a aplicação de descontos no carrinho de compras. O desconto não é fixo; ele depende do valor total da compra e se o cliente possui um cupom de primeira compra.
2. Desafio
Desenvolver uma API RESTful que receba o valor total do carrinho e o status do cliente, retornando o valor do desconto aplicado e o total a pagar em formato JSON.
3. Regras de Negócio (Lógica de if/else)
Os alunos deverão implementar as seguintes condições encadeadas:
• Compras até R$ 100,00: Sem desconto.
• Compras de R$ 101,00 a R$ 500,00: 5% de desconto.
• Compras acima de R$ 500,00: 10% de desconto.
• Regra do Cupom (primeira_compra): * Se o parâmetro primeira_compra for "true", o cliente ganha R$ 25,00 de desconto fixo adicional, mas apenas se o valor final (após o desconto percentual) ainda for maior que R$ 50,00.
4. Requisitos da API
• Entrada: A API deve receber valor_total (float) e primeira_compra (boolean/string) via parâmetros de rota.
• Saída JSON: O objeto de retorno deve seguir o padrão de usabilidade exigido: 1. data_processamento: Data e hora da consulta.
2. valor_original: O valor sem descontos.
3. total_desconto: A soma de todos os descontos aplicados (percentual + fixo). 4. valor_final: O valor que o cliente realmente vai pagar.


"""

# importss
# pegando um item do flask
from datetime import datetime
from flask_pydantic_spec import FlaskPydanticSpec

from flask import Flask, jsonify, request

app = Flask(__name__)

spec = FlaskPydanticSpec('flask',
                         title='validade_produto - SENAI',
                         version='1.0.0',
                         )
spec.register(app)

@app.route("/", methods=["POST"])
def principal():
    dados = {
        "msg": "sua api esta online"
    }
    return jsonify(
        dados
    ), 200

@app.route("/desconto", methods=["POST"])
def desconto():
    """
        ** API para calcular Desconto de Cupom **

        # Endpoint:
        GET /desconto/<valor_total>/<primeira_compra>

        ## Parâmetros de Rota:
        - valor_total: Valor da compra (Ex: 150.0)
        - primeira_compra: "true" ou "false"

        ## Resposta (JSON):
        {
          "data_processamento": "23/03/2026 13:52:07",
          "valor_original": 150.0,
          "desconto_percentual": 7.5,
          "desconto_fixo": 25.0,
          "total_desconto": 32.5,
          "valor_final": 117.5
        }
        """

    try:
        dados_entrada = request.get_json()

        valor_original = float(dados_entrada.get("valor_total", 0))
        # Ajustado para aceitar boolean ou string "true"
        primeira_compra = dados_entrada.get("primeira_compra", False)
        #  isinstance verifica se um objeto pertence a um tipo de dado específico
        if isinstance(primeira_compra, str):
            primeira_compra = primeira_compra.lower() == "true"

        percentual = 0

        if valor_original > 500:
            percentual = 0.10
        elif valor_original > 100:  # Ajustado para cobrir a partir de 100.01
            percentual = 0.05

        desconto_percentual = valor_original * percentual
        valor_apos_percentual = valor_original - desconto_percentual

        # 3. Lógica do Cupom Fixo (R$ 25,00)
        desconto_cupom_primeira_compra = 0
        if primeira_compra and valor_apos_percentual > 50:
            desconto_cupom_primeira_compra = 25.00

        # 4. Cálculos Finais
        total_desconto = desconto_percentual + desconto_cupom_primeira_compra
        valor_final = valor_original - total_desconto

        # 5. Montando a Resposta JSON
        return jsonify({
            "data_processamento": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "desconto_cupom_primeira_compra": round(desconto_cupom_primeira_compra, 2),  # Nome alterado
            "desconto_percentual": round(desconto_percentual, 2),
            "total_desconto": round(total_desconto, 2),
            "valor_final_pagar": round(max(valor_final, 0), 2),  # Nome alterado
            "valor_original": round(valor_original, 2)
        }), 200

    except Exception as e:
        return jsonify({"erro": "Dados inválidos", "detalhe": str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True, port=5002, host='0.0.0.0')





