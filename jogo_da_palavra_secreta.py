print('-' * 37)
print('BEM-VINDO AO JOGO DA PALAVRA SECRETA')
print('-' * 37)

palavra_secreta = 'GUITARRA'
letras_digitadas = ''
tentativas = 0

while True:
    letra = input('Digite uma letra: ').upper()
    tentativas += 1
    if len(letra) > 1:
        print('Você digitou mais de uma letra!')
        continue
    if not letra.isalpha():
        print('Você não digitou uma letra.')
        continue

    letras_digitadas += letra
    palavra_formada = ''

    for letra_secreta in palavra_secreta:
        if letra_secreta in letras_digitadas:
            palavra_formada += letra_secreta
        else:
            palavra_formada += '*'

    print('-' * 30)
    print(palavra_formada)
    
    if palavra_formada == palavra_secreta:
        print('-' * 30)
        print('PARABÉNS! Você adivinhou a palavra secreta!')
        print(f'A palavra secreta é {palavra_secreta}')
        print(f'Número de tentativas: {tentativas}\nEncerrando...')
        break
