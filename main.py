meme_dict = {
            "MIADO": "Quando por exemplo, um grupo de amigos meus estão com preguiça de ir no shopping, eles estão miando a resenha",
            "RESENHA": "Rolê, quando vc sai com amigos",
            "DEU RED": "Parecido com 'miado', quando algo nao vai acontecer",
            "GG": "Good game ou bom jogo",
            "FPS": "Frames por segundo, velocidade de quadros do jogo"
            
            }

word = input("Digite uma palavra moderna em letras maiúscula: ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Palavra não encontrada!")
