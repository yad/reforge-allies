# Options de personnalisation

Options proposées à la création de personnage pour chaque race ajoutée, après fusion des doublons (styles et couleurs aux géosets et textures identiques).

Le **N°** est la position de l'option à l'écran (0 = premier choix) avant exclusion : c'est l'index à utiliser dans `exclude_customizations`. Les options exclues restent listées pour que la numérotation ne change pas d'une génération à l'autre.

Les couleurs sont nommées d'après la teinte dominante de la texture (code = moyenne RGB) : c'est une indication, à vérifier en jeu.

Exemple, dans la race concernée de `merge-config.json` :

```json
"exclude_customizations": {
  "skin_color": [3, 5],
  "hair_color": {"male": [2], "female": [4]}
}
```

Une liste s'applique aux deux sexes ; un objet `male` / `female` cible un sexe. Types : `skin_color` (couleur de peau), `face` (visage), `hair_style` (coiffure / cornes), `hair_color` (couleur de cheveux), `facial_style` (pilosité / traits du visage).

## High Elf (ID 23)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 19 / 19 | 19 / 19 |
| Visage (`face`) | 20 / 20 | 20 / 20 |
| Coiffure / cornes (`hair_style`) | 16 / 16 | 20 / 20 |
| Couleur de cheveux (`hair_color`) | 13 / 13 | 13 / 13 |
| Pilosité / traits du visage (`facial_style`) | 10 / 10 | 11 / 11 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### High Elf - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rouge clair (#bb755b) | Character/BloodElf/Male/BloodElfMaleSkin00_00.blp |  |
| 1 | rouge clair (#c37f66) | Character/BloodElf/Male/BloodElfMaleSkin00_01.blp |  |
| 2 | beige clair (#d6a287) | Character/BloodElf/Male/BloodElfMaleSkin00_02.blp |  |
| 3 | rouge clair (#b5644c) | Character/BloodElf/Male/BloodElfMaleSkin00_03.blp |  |
| 4 | rouge clair (#c2795f) | Character/BloodElf/Male/BloodElfMaleSkin00_04.blp |  |
| 5 | orange clair (#b47e59) | Character/BloodElf/Male/BloodElfMaleSkin00_05.blp |  |
| 6 | orange clair (#bc805f) | Character/BloodElf/Male/BloodElfMaleSkin00_06.blp |  |
| 7 | orange clair (#d29674) | Character/BloodElf/Male/BloodElfMaleSkin00_07.blp |  |
| 8 | beige clair (#be9a79) | Character/BloodElf/Male/BloodElfMaleSkin00_08.blp |  |
| 9 | orange (#ad7351) | Character/BloodElf/Male/BloodElfMaleSkin00_09.blp |  |
| 10 | vert (#84a48a) | Character/BloodElf/Male/BloodElfMaleSkin00_100.blp |  |
| 11 | beige clair (#c5937a) | Character/BloodElf/Male/BloodElfMaleSkin00_101.blp |  |
| 12 | orange clair (#bf8566) | Character/BloodElf/Male/BloodElfMaleSkin00_102.blp |  |
| 13 | beige clair (#c5937a) | Character/BloodElf/Male/BloodElfMaleSkin00_103.blp |  |
| 14 | rouge clair (#b97963) | Character/BloodElf/Male/BloodElfMaleSkin00_104.blp |  |
| 15 | beige clair (#c6a481) | Character/BloodElf/Male/BloodElfMaleSkin00_105.blp |  |
| 16 | jaune (#8a8867) | Character/BloodElf/Male/BloodElfMaleSkin00_10.blp |  |
| 17 | brun (#5c564b) | Character/BloodElf/Male/BloodElfMaleSkin00_11.blp |  |
| 18 | blanc (#9fa094) | Character/BloodElf/Male/BloodElfMaleSkin00_12.blp |  |

### High Elf - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange clair (#bf6f4f) | Character/BloodElf/Female/BloodElfFemaleSkin00_00.blp |  |
| 1 | orange clair (#ce8665) | Character/BloodElf/Female/BloodElfFemaleSkin00_01.blp |  |
| 2 | orange clair (#da9677) | Character/BloodElf/Female/BloodElfFemaleSkin00_02.blp |  |
| 3 | rouge clair (#b35c3e) | Character/BloodElf/Female/BloodElfFemaleSkin00_03.blp |  |
| 4 | orange clair (#c67c5b) | Character/BloodElf/Female/BloodElfFemaleSkin00_04.blp |  |
| 5 | orange clair (#b5774f) | Character/BloodElf/Female/BloodElfFemaleSkin00_05.blp |  |
| 6 | orange clair (#c17e58) | Character/BloodElf/Female/BloodElfFemaleSkin00_06.blp |  |
| 7 | orange clair (#c7825d) | Character/BloodElf/Female/BloodElfFemaleSkin00_07.blp |  |
| 8 | beige clair (#c99671) | Character/BloodElf/Female/BloodElfFemaleSkin00_08.blp |  |
| 9 | orange (#ab6b45) | Character/BloodElf/Female/BloodElfFemaleSkin00_09.blp |  |
| 10 | beige clair (#d29f85) | Character/BloodElf/Female/BloodElfFemaleSkin00_100.blp |  |
| 11 | beige clair (#cc9479) | Character/BloodElf/Female/BloodElfFemaleSkin00_101.blp |  |
| 12 | beige clair (#c59f7a) | Character/BloodElf/Female/BloodElfFemaleSkin00_102.blp |  |
| 13 | orange clair (#bc8967) | Character/BloodElf/Female/BloodElfFemaleSkin00_103.blp |  |
| 14 | beige clair (#c4957a) | Character/BloodElf/Female/BloodElfFemaleSkin00_104.blp |  |
| 15 | gris (#969485) | Character/BloodElf/Female/BloodElfFemaleSkin00_105.blp |  |
| 16 | jaune (#a39e85) | Character/BloodElf/Female/BloodElfFemaleSkin00_10.blp |  |
| 17 | gris (#6a6461) | Character/BloodElf/Female/BloodElfFemaleSkin00_11.blp |  |
| 18 | gris (#9d9c96) | Character/BloodElf/Female/BloodElfFemaleSkin00_12.blp |  |

### High Elf - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/HighElf/Male/HighElfMaleFaceLower00_00.blp |  |
| 1 | visage | Character/HighElf/Male/HighElfMaleFaceLower01_00.blp |  |
| 2 | visage | Character/HighElf/Male/HighElfMaleFaceLower02_00.blp |  |
| 3 | visage | Character/HighElf/Male/HighElfMaleFaceLower03_00.blp |  |
| 4 | visage | Character/HighElf/Male/HighElfMaleFaceLower04_00.blp |  |
| 5 | visage | Character/HighElf/Male/HighElfMaleFaceLower05_00.blp |  |
| 6 | visage | Character/HighElf/Male/HighElfMaleFaceLower06_00.blp |  |
| 7 | visage | Character/HighElf/Male/HighElfMaleFaceLower07_00.blp |  |
| 8 | visage | Character/HighElf/Male/HighElfMaleFaceLower08_00.blp |  |
| 9 | visage | Character/HighElf/Male/HighElfMaleFaceLower09_00.blp |  |
| 10 | visage | Character/HighElf/Male/HighElfMaleFaceLower10_00.blp |  |
| 11 | visage | Character/HighElf/Male/HighElfMaleFaceLower11_00.blp |  |
| 12 | visage | Character/HighElf/Male/HighElfMaleFaceLower12_00.blp |  |
| 13 | visage | Character/HighElf/Male/HighElfMaleFaceLower13_00.blp |  |
| 14 | visage | Character/HighElf/Male/HighElfMaleFaceLower14_00.blp |  |
| 15 | visage | Character/HighElf/Male/HighElfMaleFaceLower15_00.blp |  |
| 16 | visage | Character/HighElf/Male/HighElfMaleFaceLower16_00.blp |  |
| 17 | visage | Character/HighElf/Male/HighElfMaleFaceLower17_00.blp |  |
| 18 | visage | Character/HighElf/Male/HighElfMaleFaceLower18_00.blp |  |
| 19 | visage | Character/HighElf/Male/HighElfMaleFaceLower19_00.blp |  |

### High Elf - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower00_00.blp |  |
| 1 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower01_00.blp |  |
| 2 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower02_00.blp |  |
| 3 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower03_00.blp |  |
| 4 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower04_00.blp |  |
| 5 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower05_00.blp |  |
| 6 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower06_00.blp |  |
| 7 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower07_00.blp |  |
| 8 | visage | Character/HighElf/Female/HighElfFemaleFaceLower08_00.blp |  |
| 9 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower09_00.blp |  |
| 10 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower10_00.blp |  |
| 11 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower11_00.blp |  |
| 12 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower12_00.blp |  |
| 13 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower13_00.blp |  |
| 14 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower14_00.blp |  |
| 15 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower15_00.blp |  |
| 16 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower16_00.blp |  |
| 17 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower17_00.blp |  |
| 18 | visage | Character/HighElf/Female/HighElfFemaleFaceLower18_00.blp |  |
| 19 | visage | Character/BloodElf/Female/BloodElfFemaleFaceLower19_00.blp |  |

### High Elf - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 002 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | variante | géoset 010 |  |
| 9 | variante | géoset 011 |  |
| 10 | variante | géoset 012 |  |
| 11 | variante | géoset 013 |  |
| 12 | variante | géoset 014 |  |
| 13 | variante | géoset 015 |  |
| 14 | variante | géoset 016 |  |
| 15 | variante | géoset 017 |  |

### High Elf - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 002 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | variante | géoset 010 |  |
| 9 | variante | géoset 011 |  |
| 10 | variante | géoset 012 |  |
| 11 | variante | géoset 013 |  |
| 12 | variante | géoset 014 |  |
| 13 | variante | géoset 015 |  |
| 14 | variante | géoset 016 |  |
| 15 | variante | géoset 017 |  |
| 16 | variante | géoset 018 |  |
| 17 | variante | géoset 019 |  |
| 18 | variante | géoset 020 |  |
| 19 | variante | géoset 021 |  |

### High Elf - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#a87a40) | Character/BloodElf/Hair00_00.blp |  |
| 1 | beige (#8a755e) | Character/BloodElf/Hair00_01.blp |  |
| 2 | olive (#5c211c) | Character/BloodElf/Hair00_02.blp |  |
| 3 | orange (#512715) | Character/BloodElf/Hair00_03.blp |  |
| 4 | orange (#61331c) | Character/BloodElf/Hair00_04.blp |  |
| 5 | orange (#9a7a5c) | Character/BloodElf/Hair00_05.blp |  |
| 6 | rouge (#7a3421) | Character/BloodElf/Hair00_06.blp |  |
| 7 | orange (#8d6633) | Character/BloodElf/Hair00_07.blp |  |
| 8 | bleu (#392f39) | Character/BloodElf/Hair00_08.blp |  |
| 9 | orange (#924829) | Character/BloodElf/Hair00_09.blp |  |
| 10 | bleu (#4a506d) | Character/BloodElf/Hair00_10.blp |  |
| 11 | jaune (#797271) | Character/BloodElf/Hair00_11.blp |  |
| 12 | turquoise (#587377) | Character/BloodElf/Hair00_12.blp |  |

### High Elf - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#a87a40) | Character/BloodElf/Hair00_00.blp |  |
| 1 | beige (#8a755e) | Character/BloodElf/Hair00_01.blp |  |
| 2 | olive (#5c211c) | Character/BloodElf/Hair00_02.blp |  |
| 3 | orange (#512715) | Character/BloodElf/Hair00_03.blp |  |
| 4 | orange (#61331c) | Character/BloodElf/Hair00_04.blp |  |
| 5 | orange (#9a7a5c) | Character/BloodElf/Hair00_05.blp |  |
| 6 | rouge (#7a3421) | Character/BloodElf/Hair00_06.blp |  |
| 7 | orange (#8d6633) | Character/BloodElf/Hair00_07.blp |  |
| 8 | bleu (#392f39) | Character/BloodElf/Hair00_08.blp |  |
| 9 | orange (#924829) | Character/BloodElf/Hair00_09.blp |  |
| 10 | bleu (#4a506d) | Character/BloodElf/Hair00_10.blp |  |
| 11 | jaune (#797271) | Character/BloodElf/Hair00_11.blp |  |
| 12 | turquoise (#587377) | Character/BloodElf/Hair00_12.blp |  |

### High Elf - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 102 |  |
| 2 | variante | géoset 103 |  |
| 3 | variante | géoset 104 |  |
| 4 | variante | géoset 105 |  |
| 5 | variante | géoset 106 |  |
| 6 | variante | géoset 107 |  |
| 7 | variante | géoset 108 |  |
| 8 | variante | géoset 109 |  |
| 9 | variante | géoset 110 |  |

### High Elf - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 302 |  |
| 2 | variante | géoset 303 |  |
| 3 | variante | géoset 304 |  |
| 4 | variante | géoset 305 |  |
| 5 | variante | géoset 306 |  |
| 6 | variante | géoset 307 |  |
| 7 | variante | géoset 308 |  |
| 8 | variante | géoset 309 |  |
| 9 | variante | géoset 310 |  |
| 10 | variante | géoset 311 |  |

## Broken (ID 14)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 14 / 14 | 12 / 12 |
| Visage (`face`) | 1 / 1 (masqué) | 20 / 20 |
| Coiffure / cornes (`hair_style`) | 14 / 14 | 16 / 16 |
| Couleur de cheveux (`hair_color`) | 10 / 10 | 10 / 10 |
| Pilosité / traits du visage (`facial_style`) | 8 / 8 | 7 / 7 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Broken - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#6061a4) | Character/Broken/Male/DraeneiMaleSkin00_00.blp |  |
| 1 | rose (#7e5882) | Character/Broken/Male/DraeneiMaleSkin00_01.blp |  |
| 2 | bleu (#5e599a) | Character/Broken/Male/DraeneiMaleSkin00_02.blp |  |
| 3 | gris (#686e7c) | Character/Broken/Male/DraeneiMaleSkin00_03.blp |  |
| 4 | bleu (#3a3853) | Character/Broken/Male/DraeneiMaleSkin00_04.blp |  |
| 5 | gris (#827b73) | Character/Broken/Male/DraeneiMaleSkin00_05.blp |  |
| 6 | bleu (#534c6f) | Character/Broken/Male/DraeneiMaleSkin00_06.blp |  |
| 7 | rose (#754053) | Character/Broken/Male/DraeneiMaleSkin00_07.blp |  |
| 8 | bleu (#485997) | Character/Broken/Male/DraeneiMaleSkin00_08.blp |  |
| 9 | bleu (#656698) | Character/Broken/Male/DraeneiMaleSkin00_09.blp |  |
| 10 | brun (#613838) | Character/Broken/Male/DraeneiMaleSkin00_10.blp |  |
| 11 | rouge (#782527) | Character/Broken/Male/DraeneiMaleSkin00_11.blp |  |
| 12 | bleu (#4b4b7a) | Character/Broken/Male/DraeneiMaleSkin00_12.blp |  |
| 13 | bleu (#3d3b61) | Character/Broken/Male/DraeneiMaleSkin00_13.blp |  |

### Broken - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu clair (#7f8cc5) | Character/Broken/Female/DraeneiFemaleSkin00_00.blp |  |
| 1 | violet clair (#b497c6) | Character/Broken/Female/DraeneiFemaleSkin00_01.blp |  |
| 2 | bleu clair (#8281c5) | Character/Broken/Female/DraeneiFemaleSkin00_02.blp |  |
| 3 | bleu (#778495) | Character/Broken/Female/DraeneiFemaleSkin00_03.blp |  |
| 4 | violet (#4c4158) | Character/Broken/Female/DraeneiFemaleSkin00_04.blp |  |
| 5 | gris (#9fa3a2) | Character/Broken/Female/DraeneiFemaleSkin00_05.blp |  |
| 6 | bleu clair (#8b7fb4) | Character/Broken/Female/DraeneiFemaleSkin00_06.blp |  |
| 7 | rose (#a56686) | Character/Broken/Female/DraeneiFemaleSkin00_07.blp |  |
| 8 | bleu (#6269ae) | Character/Broken/Female/DraeneiFemaleSkin00_08.blp |  |
| 9 | rose (#734240) | Character/Broken/Female/DraeneiFemaleSkin00_09.blp |  |
| 10 | rouge (#812a2a) | Character/Broken/Female/DraeneiFemaleSkin00_10.blp |  |
| 11 | bleu clair (#909ab9) | Character/Broken/Female/DraeneiFemaleSkin00_11.blp |  |

### Broken - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/Broken/Female/DraeneiFemaleFaceLower00_00.blp |  |
| 1 | visage | Character/Broken/Female/DraeneiFemaleFaceLower01_00.blp |  |
| 2 | visage | Character/Broken/Female/DraeneiFemaleFaceLower02_00.blp |  |
| 3 | visage | Character/Broken/Female/DraeneiFemaleFaceLower03_00.blp |  |
| 4 | visage | Character/Broken/Female/DraeneiFemaleFaceLower04_00.blp |  |
| 5 | visage | Character/Broken/Female/DraeneiFemaleFaceLower05_00.blp |  |
| 6 | visage | Character/Broken/Female/DraeneiFemaleFaceLower06_00.blp |  |
| 7 | visage | Character/Broken/Female/DraeneiFemaleFaceLower07_00.blp |  |
| 8 | visage | Character/Broken/Female/DraeneiFemaleFaceLower08_00.blp |  |
| 9 | visage | Character/Broken/Female/DraeneiFemaleFaceLower09_00.blp |  |
| 10 | visage | Character/Broken/Female/DraeneiFemaleFaceLower10_00.blp |  |
| 11 | visage | Character/Broken/Female/DraeneiFemaleFaceLower11_00.blp |  |
| 12 | visage | Character/Broken/Female/DraeneiFemaleFaceLower12_00.blp |  |
| 13 | visage | Character/Broken/Female/DraeneiFemaleFaceLower13_00.blp |  |
| 14 | visage | Character/Broken/Female/DraeneiFemaleFaceLower14_00.blp |  |
| 15 | visage | Character/Broken/Female/DraeneiFemaleFaceLower15_00.blp |  |
| 16 | visage | Character/Broken/Female/DraeneiFemaleFaceLower16_00.blp |  |
| 17 | visage | Character/Broken/Female/DraeneiFemaleFaceLower17_00.blp |  |
| 18 | visage | Character/Broken/Female/DraeneiFemaleFaceLower18_00.blp |  |
| 19 | visage | Character/Broken/Female/DraeneiFemaleFaceLower19_00.blp |  |

### Broken - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 001 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | aucune (crâne nu) | géoset 000 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |
| 12 | variante | géoset 013 |  |
| 13 | variante | géoset 014 |  |

### Broken - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 002 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | variante | géoset 010 |  |
| 9 | variante | géoset 011 |  |
| 10 | variante | géoset 012 |  |
| 11 | variante | géoset 013 |  |
| 12 | variante | géoset 014 |  |
| 13 | variante | géoset 015 |  |
| 14 | variante | géoset 016 |  |
| 15 | variante | géoset 017 |  |

### Broken - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | violet (#402931) | Character/Broken/Hair00_00.blp |  |
| 1 | violet (#3b2c37) | Character/Broken/Hair00_01.blp |  |
| 2 | brun (#564545) | Character/Broken/Hair00_02.blp |  |
| 3 | violet (#5f5052) | Character/Broken/Hair00_03.blp |  |
| 4 | turquoise foncé (#342d33) | Character/Broken/Hair00_04.blp |  |
| 5 | turquoise (#3a363b) | Character/Broken/Hair00_05.blp |  |
| 6 | bleu (#3a3445) | Character/Broken/Hair00_06.blp |  |
| 7 | vert (#413e3f) | Character/Broken/Hair00_07.blp |  |
| 8 | bleu (#403c46) | Character/Broken/Hair00_08.blp |  |
| 9 | vert (#473e3d) | Character/Broken/Hair00_09.blp |  |

### Broken - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | violet (#402931) | Character/Broken/Hair00_00.blp |  |
| 1 | violet (#3b2c37) | Character/Broken/Hair00_01.blp |  |
| 2 | brun (#564545) | Character/Broken/Hair00_02.blp |  |
| 3 | violet (#5f5052) | Character/Broken/Hair00_03.blp |  |
| 4 | turquoise foncé (#342d33) | Character/Broken/Hair00_04.blp |  |
| 5 | turquoise (#3a363b) | Character/Broken/Hair00_05.blp |  |
| 6 | bleu (#3a3445) | Character/Broken/Hair00_06.blp |  |
| 7 | vert (#413e3f) | Character/Broken/Hair00_07.blp |  |
| 8 | bleu (#403c46) | Character/Broken/Hair00_08.blp |  |
| 9 | vert (#473e3d) | Character/Broken/Hair00_09.blp |  |

### Broken - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 101 |  |
| 1 | variante | géoset 102 |  |
| 2 | variante | géoset 103, géoset 202 |  |
| 3 | variante | géoset 104, géoset 203 |  |
| 4 | variante | géoset 105, géoset 204 |  |
| 5 | variante | géoset 106, géoset 205 |  |
| 6 | variante | géoset 107, géoset 206 |  |
| 7 | variante | géoset 108 |  |

### Broken - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102 |  |
| 1 | variante | géoset 103 |  |
| 2 | variante | géoset 104 |  |
| 3 | variante | géoset 105 |  |
| 4 | variante | géoset 106 |  |
| 5 | variante | géoset 107 |  |
| 6 | variante | géoset 108 |  |

## Goblin (ID 9)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 19 / 19 | 12 / 12 |
| Visage (`face`) | 10 / 10 | 18 / 18 |
| Coiffure / cornes (`hair_style`) | 18 / 18 | 17 / 17 |
| Couleur de cheveux (`hair_color`) | 12 / 12 | 12 / 12 |
| Pilosité / traits du visage (`facial_style`) | 25 / 25 | 25 / 25 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Goblin - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | vert (#697921) | Character/Goblin/Male/GoblinMaleSkin00_00.blp |  |
| 1 | vert (#465319) | Character/Goblin/Male/GoblinMaleSkin00_01.blp |  |
| 2 | vert (#424e11) | Character/Goblin/Male/GoblinMaleSkin00_02.blp |  |
| 3 | jaune (#636d07) | Character/Goblin/Male/GoblinMaleSkin00_03.blp |  |
| 4 | olive (#545302) | Character/Goblin/Male/GoblinMaleSkin00_04.blp |  |
| 5 | olive (#3e4203) | Character/Goblin/Male/GoblinMaleSkin00_05.blp |  |
| 6 | jaune (#80650f) | Character/Goblin/Male/GoblinMaleSkin00_06.blp |  |
| 7 | olive (#615003) | Character/Goblin/Male/GoblinMaleSkin00_07.blp |  |
| 8 | olive (#4d3e02) | Character/Goblin/Male/GoblinMaleSkin00_08.blp |  |
| 9 | vert (#646649) | Character/Goblin/Male/GoblinMaleSkin00_09.blp |  |
| 10 | vert (#3d4c32) | Character/Goblin/Male/GoblinMaleSkin00_10.blp |  |
| 11 | vert foncé (#343624) | Character/Goblin/Male/GoblinMaleSkin00_11.blp |  |
| 12 | jaune (#656223) | Character/Goblin/Male/GoblinMaleSkin00_100.blp |  |
| 13 | olive (#5f5311) | Character/Goblin/Male/GoblinMaleSkin00_101.blp |  |
| 14 | jaune (#666329) | Character/Goblin/Male/GoblinMaleSkin00_102.blp |  |
| 15 | brun (#51504a) | Character/Goblin/Male/GoblinMaleSkin00_103.blp |  |
| 16 | gris foncé (#373633) | Character/Goblin/Male/GoblinMaleSkin00_104.blp |  |
| 17 | olive (#534a3a) | Character/Goblin/Male/GoblinMaleSkin00_105.blp |  |
| 18 | brun (#53463f) | Character/Goblin/Male/GoblinMaleSkin00_106.blp |  |

### Goblin - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | jaune (#6b7628) | Character/Goblin/Female/GoblinFemaleSkin00_00.blp |  |
| 1 | vert (#4a5a1d) | Character/Goblin/Female/GoblinFemaleSkin00_01.blp |  |
| 2 | olive (#424915) | Character/Goblin/Female/GoblinFemaleSkin00_02.blp |  |
| 3 | jaune (#707414) | Character/Goblin/Female/GoblinFemaleSkin00_03.blp |  |
| 4 | olive (#575209) | Character/Goblin/Female/GoblinFemaleSkin00_04.blp |  |
| 5 | olive (#40400a) | Character/Goblin/Female/GoblinFemaleSkin00_05.blp |  |
| 6 | jaune (#7c6314) | Character/Goblin/Female/GoblinFemaleSkin00_06.blp |  |
| 7 | olive (#5f500d) | Character/Goblin/Female/GoblinFemaleSkin00_07.blp |  |
| 8 | olive (#463906) | Character/Goblin/Female/GoblinFemaleSkin00_08.blp |  |
| 9 | olive (#5f6045) | Character/Goblin/Female/GoblinFemaleSkin00_09.blp |  |
| 10 | vert (#3d4b30) | Character/Goblin/Female/GoblinFemaleSkin00_10.blp |  |
| 11 | olive foncé (#313020) | Character/Goblin/Female/GoblinFemaleSkin00_11.blp |  |

### Goblin - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/Goblin/Male/GoblinMaleFaceLower00_00.blp |  |
| 1 | visage | Character/Goblin/Male/GoblinMaleFaceLower01_00.blp |  |
| 2 | visage | Character/Goblin/Male/GoblinMaleFaceLower02_00.blp |  |
| 3 | visage | Character/Goblin/Male/GoblinMaleFaceLower03_00.blp |  |
| 4 | visage | Character/Goblin/Male/GoblinMaleFaceLower04_00.blp |  |
| 5 | visage | Character/Goblin/Male/GoblinMaleFaceLower00_12.blp |  |
| 6 | visage | Character/Goblin/Male/GoblinMaleFaceLower01_12.blp |  |
| 7 | visage | Character/Goblin/Male/GoblinMaleFaceLower02_12.blp |  |
| 8 | visage | Character/Goblin/Male/GoblinMaleFaceLower03_12.blp |  |
| 9 | visage | Character/Goblin/Male/GoblinMaleFaceLower04_12.blp |  |

### Goblin - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/Goblin/Female/GoblinFemaleFaceLower00_00.blp |  |
| 1 | visage | Character/Goblin/Female/GoblinFemaleFaceLower01_00.blp |  |
| 2 | visage | Character/Goblin/Female/GoblinFemaleFaceLower02_00.blp |  |
| 3 | visage | Character/Goblin/Female/GoblinFemaleFaceLower03_00.blp |  |
| 4 | visage | Character/Goblin/Female/GoblinFemaleFaceLower04_00.blp |  |
| 5 | visage | Character/Goblin/Female/GoblinFemaleFaceLower05_00.blp |  |
| 6 | visage | Character/Goblin/Female/GoblinFemaleFaceLower06_00.blp |  |
| 7 | visage | Character/Goblin/Female/GoblinFemaleFaceLower07_00.blp |  |
| 8 | visage | Character/Goblin/Female/GoblinFemaleFaceLower08_00.blp |  |
| 9 | visage | Character/Goblin/Female/GoblinFemaleFaceLower09_00.blp |  |
| 10 | visage | Character/Goblin/Female/GoblinFemaleFaceLower10_00.blp |  |
| 11 | visage | Character/Goblin/Female/GoblinFemaleFaceLower11_00.blp |  |
| 12 | visage | Character/Goblin/Female/GoblinFemaleFaceLower12_00.blp |  |
| 13 | visage | Character/Goblin/Female/GoblinFemaleFaceLower13_00.blp |  |
| 14 | visage | Character/Goblin/Female/GoblinFemaleFaceLower14_00.blp |  |
| 15 | visage | Character/Goblin/Female/GoblinFemaleFaceLower15_00.blp |  |
| 16 | visage | Character/Goblin/Female/GoblinFemaleFaceLower16_00.blp |  |
| 17 | visage | Character/Goblin/Female/GoblinFemaleFaceLower17_00.blp |  |

### Goblin - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 019 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |
| 12 | variante | géoset 013 |  |
| 13 | variante | géoset 014 |  |
| 14 | variante | géoset 015 |  |
| 15 | variante | géoset 016 |  |
| 16 | variante | géoset 017 |  |
| 17 | variante | géoset 018 |  |

### Goblin - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 002 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | variante | géoset 010 |  |
| 9 | variante | géoset 011 |  |
| 10 | variante | géoset 012 |  |
| 11 | variante | géoset 013 |  |
| 12 | variante | géoset 014 |  |
| 13 | variante | géoset 015 |  |
| 14 | variante | géoset 016 |  |
| 15 | variante | géoset 017 |  |
| 16 | variante | géoset 018 |  |

### Goblin - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | brun foncé (#2b1c18) | Character/Goblin/Hair00_00.blp |  |
| 1 | brun (#442324) | Character/Goblin/Hair00_01.blp |  |
| 2 | orange (#4c3421) | Character/Goblin/Hair00_02.blp |  |
| 3 | orange (#826437) | Character/Goblin/Hair00_03.blp |  |
| 4 | beige (#9a806a) | Character/Goblin/Hair00_04.blp |  |
| 5 | bleu foncé (#232228) | Character/Goblin/Hair00_05.blp |  |
| 6 | bleu (#313045) | Character/Goblin/Hair00_06.blp |  |
| 7 | turquoise foncé (#23322f) | Character/Goblin/Hair00_07.blp |  |
| 8 | turquoise (#2a5056) | Character/Goblin/Hair00_08.blp |  |
| 9 | bleu (#4e3f6b) | Character/Goblin/Hair00_09.blp |  |
| 10 | bleu (#494c63) | Character/Goblin/Hair00_10.blp |  |
| 11 | turquoise (#77888d) | Character/Goblin/Hair00_11.blp |  |

### Goblin - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | brun foncé (#2b1c18) | Character/Goblin/Hair00_00.blp |  |
| 1 | brun (#442324) | Character/Goblin/Hair00_01.blp |  |
| 2 | orange (#4c3421) | Character/Goblin/Hair00_02.blp |  |
| 3 | orange (#826437) | Character/Goblin/Hair00_03.blp |  |
| 4 | beige (#9a806a) | Character/Goblin/Hair00_04.blp |  |
| 5 | bleu foncé (#232228) | Character/Goblin/Hair00_05.blp |  |
| 6 | bleu (#313045) | Character/Goblin/Hair00_06.blp |  |
| 7 | turquoise foncé (#23322f) | Character/Goblin/Hair00_07.blp |  |
| 8 | turquoise (#2a5056) | Character/Goblin/Hair00_08.blp |  |
| 9 | bleu (#4e3f6b) | Character/Goblin/Hair00_09.blp |  |
| 10 | bleu (#494c63) | Character/Goblin/Hair00_10.blp |  |
| 11 | turquoise (#77888d) | Character/Goblin/Hair00_11.blp |  |

### Goblin - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 106, géoset 202, géoset 311 |  |
| 1 | variante | géoset 105, géoset 202, géoset 310 |  |
| 2 | variante | géoset 102, géoset 202, géoset 309 |  |
| 3 | variante | géoset 103, géoset 202, géoset 308 |  |
| 4 | variante | géoset 102, géoset 202, géoset 307 |  |
| 5 | variante | géoset 105, géoset 202, géoset 306 |  |
| 6 | variante | géoset 104, géoset 202, géoset 305 |  |
| 7 | variante | géoset 103, géoset 202, géoset 304 |  |
| 8 | variante | géoset 102, géoset 202, géoset 303 |  |
| 9 | variante | géoset 105, géoset 202, géoset 302 |  |
| 10 | variante | géoset 104, géoset 202, géoset 311 |  |
| 11 | variante | géoset 103, géoset 202, géoset 310 |  |
| 12 | variante | géoset 105, géoset 202, géoset 309 |  |
| 13 | variante | géoset 106, géoset 202, géoset 308 |  |
| 14 | variante | géoset 105, géoset 202, géoset 307 |  |
| 15 | variante | géoset 104, géoset 202, géoset 306 |  |
| 16 | variante | géoset 103, géoset 202, géoset 305 |  |
| 17 | variante | géoset 104, géoset 202, géoset 304 |  |
| 18 | variante | géoset 106, géoset 202, géoset 303 |  |
| 19 | variante | géoset 105, géoset 202, géoset 302 |  |
| 20 | variante | géoset 104, géoset 202, géoset 311 |  |
| 21 | variante | géoset 102, géoset 202, géoset 310 |  |
| 22 | variante | géoset 103, géoset 202, géoset 309 |  |
| 23 | variante | géoset 105, géoset 202, géoset 308 |  |
| 24 | variante | géoset 102, géoset 202, géoset 307 |  |

### Goblin - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 106, géoset 202, géoset 311 |  |
| 1 | variante | géoset 105, géoset 202, géoset 310 |  |
| 2 | variante | géoset 102, géoset 202, géoset 309 |  |
| 3 | variante | géoset 103, géoset 202, géoset 308 |  |
| 4 | variante | géoset 102, géoset 202, géoset 307 |  |
| 5 | variante | géoset 105, géoset 202, géoset 306 |  |
| 6 | variante | géoset 104, géoset 202, géoset 305 |  |
| 7 | variante | géoset 103, géoset 202, géoset 304 |  |
| 8 | variante | géoset 102, géoset 202, géoset 303 |  |
| 9 | variante | géoset 105, géoset 202, géoset 302 |  |
| 10 | variante | géoset 104, géoset 202, géoset 311 |  |
| 11 | variante | géoset 103, géoset 202, géoset 310 |  |
| 12 | variante | géoset 105, géoset 202, géoset 309 |  |
| 13 | variante | géoset 106, géoset 202, géoset 308 |  |
| 14 | variante | géoset 105, géoset 202, géoset 307 |  |
| 15 | variante | géoset 104, géoset 202, géoset 306 |  |
| 16 | variante | géoset 103, géoset 202, géoset 305 |  |
| 17 | variante | géoset 104, géoset 202, géoset 304 |  |
| 18 | variante | géoset 106, géoset 202, géoset 303 |  |
| 19 | variante | géoset 105, géoset 202, géoset 302 |  |
| 20 | variante | géoset 104, géoset 202, géoset 311 |  |
| 21 | variante | géoset 102, géoset 202, géoset 310 |  |
| 22 | variante | géoset 103, géoset 202, géoset 309 |  |
| 23 | variante | géoset 105, géoset 202, géoset 308 |  |
| 24 | variante | géoset 106, géoset 202, géoset 306 |  |

## Worgen (ID 22)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 8 / 8 | 12 / 12 |
| Visage (`face`) | 15 / 15 | 28 / 28 |
| Coiffure / cornes (`hair_style`) | 12 / 12 | 16 / 16 |
| Couleur de cheveux (`hair_color`) | 5 / 5 | 5 / 5 |
| Pilosité / traits du visage (`facial_style`) | 24 / 24 | 12 / 12 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Worgen - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris foncé (#444445) | Character/Worgen/Male/WorgenMaleSkin00_00.blp |  |
| 1 | brun (#4a443f) | Character/Worgen/Male/WorgenMaleSkin00_01.blp |  |
| 2 | gris foncé (#31312f) | Character/Worgen/Male/WorgenMaleSkin00_02.blp |  |
| 3 | gris (#616564) | Character/Worgen/Male/WorgenMaleSkin00_03.blp |  |
| 4 | gris foncé (#44413c) | Character/Worgen/Male/WorgenMaleSkin00_04.blp |  |
| 5 | gris foncé (#4e4c4f) | Character/Worgen/Male/WorgenMaleSkin00_05.blp |  |
| 6 | bleu (#393848) | Character/Worgen/Male/WorgenMaleSkin00_06.blp |  |
| 7 | gris foncé (#343337) | Character/Worgen/Male/WorgenMaleSkin00_07.blp |  |

### Worgen - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris foncé (#464748) | Character/Worgen/Female/WORGENFEMALESKIN00_00.blp |  |
| 1 | gris foncé (#4d4c4d) | Character/Worgen/Female/WORGENFEMALESKIN00_01.blp |  |
| 2 | brun (#5b554b) | Character/Worgen/Female/WORGENFEMALESKIN00_02.blp |  |
| 3 | brun foncé (#3e362a) | Character/Worgen/Female/WORGENFEMALESKIN00_03.blp |  |
| 4 | brun foncé (#312a20) | Character/Worgen/Female/WORGENFEMALESKIN00_04.blp |  |
| 5 | brun (#473e3a) | Character/Worgen/Female/WORGENFEMALESKIN00_05.blp |  |
| 6 | brun (#453024) | Character/Worgen/Female/WORGENFEMALESKIN00_06.blp |  |
| 7 | gris foncé (#292927) | Character/Worgen/Female/WORGENFEMALESKIN00_07.blp |  |
| 8 | noir (#21201f) | Character/Worgen/Female/WORGENFEMALESKIN00_08.blp |  |
| 9 | gris (#5a5850) | Character/Worgen/Female/WORGENFEMALESKIN00_09.blp |  |
| 10 | olive (#454034) | Character/Worgen/Female/WORGENFEMALESKIN00_10.blp |  |
| 11 | gris foncé (#272421) | Character/Worgen/Female/WORGENFEMALESKIN00_11.BLP |  |

### Worgen - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/Worgen/Male/WorgenMaleFaceLower00_00.blp |  |
| 1 | visage | Character/Worgen/Male/WorgenMaleFaceLower01_00.blp |  |
| 2 | visage | Character/Worgen/Male/WorgenMaleFaceLower02_00.blp |  |
| 3 | visage | Character/Worgen/Male/WorgenMaleFaceLower03_00.blp |  |
| 4 | visage | Character/Worgen/Male/WorgenMaleFaceLower04_00.blp |  |
| 5 | visage | Character/Worgen/Male/WorgenMaleFaceLower05_00.blp |  |
| 6 | visage | Character/Worgen/Male/WorgenMaleFaceLower06_00.blp |  |
| 7 | visage | Character/Worgen/Male/WorgenMaleFaceLower07_00.blp |  |
| 8 | visage | Character/Worgen/Male/WorgenMaleFaceLower08_00.blp |  |
| 9 | visage | Character/Worgen/Male/WorgenMaleFaceLower09_00.blp |  |
| 10 | visage | Character/Worgen/Male/WorgenMaleFaceLower10_05.blp |  |
| 11 | visage | Character/Worgen/Male/WorgenMaleFaceLower11_05.blp |  |
| 12 | visage | Character/Worgen/Male/WorgenMaleFaceLower12_05.blp |  |
| 13 | visage | Character/Worgen/Male/WorgenMaleFaceLower13_05.blp |  |
| 14 | visage | Character/Worgen/Male/WorgenMaleFaceLower14_05.blp |  |

### Worgen - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/Worgen/Female/WorgenFemaleFaceLower00_00.blp |  |
| 1 | visage | Character/Worgen/Female/WorgenFemaleFaceLower01_00.blp |  |
| 2 | visage | Character/Worgen/Female/WorgenFemaleFaceLower02_00.blp |  |
| 3 | visage | Character/Worgen/Female/WorgenFemaleFaceLower03_00.blp |  |
| 4 | visage | Character/Worgen/Female/WorgenFemaleFaceLower04_00.blp |  |
| 5 | visage | Character/Worgen/Female/WorgenFemaleFaceLower05_00.blp |  |
| 6 | visage | Character/Worgen/Female/WorgenFemaleFaceLower06_00.blp |  |
| 7 | visage | Character/Worgen/Female/WorgenFemaleFaceLower07_00.blp |  |
| 8 | visage | Character/Worgen/Female/WorgenFemaleFaceLower08_00.blp |  |
| 9 | visage | Character/Worgen/Female/WorgenFemaleFaceLower09_00.blp |  |
| 10 | visage | Character/Worgen/Female/WorgenFemaleFaceLower10_00.blp |  |
| 11 | visage | Character/Worgen/Female/WorgenFemaleFaceLower11_00.blp |  |
| 12 | visage | Character/Worgen/Female/WorgenFemaleFaceLower12_00.blp |  |
| 13 | visage | Character/Worgen/Female/WorgenFemaleFaceLower13_00.blp |  |
| 14 | visage | Character/Worgen/Female/WorgenFemaleFaceLower14_00.blp |  |
| 15 | visage | Character/Worgen/Female/WorgenFemaleFaceLower15_00.blp |  |
| 16 | visage | Character/Worgen/Female/WorgenFemaleFaceLower16_00.blp |  |
| 17 | visage | Character/Worgen/Female/WorgenFemaleFaceLower17_00.blp |  |
| 18 | visage | Character/Worgen/Female/WorgenFemaleFaceLower18_00.blp |  |
| 19 | visage | Character/Worgen/Female/WorgenFemaleFaceLower19_00.blp |  |
| 20 | visage | Character/Worgen/Female/WorgenFemaleFaceLower20_00.blp |  |
| 21 | visage | Character/Worgen/Female/WorgenFemaleFaceLower21_00.blp |  |
| 22 | visage | Character/Worgen/Female/WorgenFemaleFaceLower22_00.blp |  |
| 23 | visage | Character/Worgen/Female/WorgenFemaleFaceLower23_00.blp |  |
| 24 | visage | Character/Worgen/Female/WorgenFemaleFaceLower24_00.blp |  |
| 25 | visage | Character/Worgen/Female/WorgenFemaleFaceLower25_00.blp |  |
| 26 | visage | Character/Worgen/Female/WorgenFemaleFaceLower26_00.blp |  |
| 27 | visage | Character/Worgen/Female/WorgenFemaleFaceLower27_00.blp |  |

### Worgen - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |

### Worgen - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | variante | géoset 010 |  |
| 9 | variante | géoset 011 |  |
| 10 | variante | géoset 012 |  |
| 11 | variante | géoset 013 |  |
| 12 | variante | géoset 014 |  |
| 13 | variante | géoset 015 |  |
| 14 | variante | géoset 016 |  |
| 15 | variante | géoset 017 |  |

### Worgen - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris foncé (#1e2023) | Character/Worgen/Hair00_00.blp |  |
| 1 | sans texture | - |  |
| 2 | sans texture | - |  |
| 3 | sans texture | - |  |
| 4 | sans texture | - |  |

### Worgen - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris foncé (#1e2023) | Character/Worgen/Hair00_00.blp |  |
| 1 | brun foncé (#2b1c18) | Character/Worgen/Hair00_01.blp |  |
| 2 | brun (#4a3e30) | Character/Worgen/Hair00_02.blp |  |
| 3 | gris (#5b544e) | Character/Worgen/Hair00_03.blp |  |
| 4 | gris foncé (#272627) | Character/Worgen/Hair00_04.blp |  |

### Worgen - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 102, géoset 203 |  |
| 2 | variante | géoset 103, géoset 204 |  |
| 3 | variante | géoset 104, géoset 205 |  |
| 4 | variante | géoset 105, géoset 206 |  |
| 5 | variante | géoset 106, géoset 207 |  |
| 6 | variante | géoset 107, géoset 208 |  |
| 7 | variante | géoset 108, géoset 209 |  |
| 8 | variante | géoset 109, géoset 210 |  |
| 9 | variante | géoset 110, géoset 211 |  |
| 10 | variante | géoset 111, géoset 212 |  |
| 11 | variante | géoset 112, géoset 213 |  |
| 12 | variante | géoset 102, géoset 213 |  |
| 13 | variante | géoset 103, géoset 212 |  |
| 14 | variante | géoset 104, géoset 211 |  |
| 15 | variante | géoset 105, géoset 210 |  |
| 16 | variante | géoset 105, géoset 203 |  |
| 17 | variante | géoset 107, géoset 208 |  |
| 18 | variante | géoset 108, géoset 207 |  |
| 19 | variante | géoset 109, géoset 206 |  |
| 20 | variante | géoset 110, géoset 205 |  |
| 21 | variante | géoset 111, géoset 204 |  |
| 22 | variante | géoset 112, géoset 203 |  |
| 23 | variante | géoset 113, géoset 202 |  |

### Worgen - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 203 |  |
| 2 | variante | géoset 204 |  |
| 3 | variante | géoset 205 |  |
| 4 | variante | géoset 206 |  |
| 5 | variante | géoset 207 |  |
| 6 | variante | géoset 208 |  |
| 7 | variante | géoset 209 |  |
| 8 | variante | géoset 210 |  |
| 9 | variante | géoset 211 |  |
| 10 | variante | géoset 212 |  |
| 11 | variante | géoset 213 |  |

## Pandaren (ID 25)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 15 / 19 | 15 / 20 |
| Visage (`face`) | 21 / 21 | 20 / 20 |
| Coiffure / cornes (`hair_style`) | 12 / 12 | 16 / 16 |
| Couleur de cheveux (`hair_color`) | 1 / 1 (masqué) | 9 / 9 |
| Pilosité / traits du visage (`facial_style`) | 5 / 5 | 5 / 5 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Pandaren - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris foncé (#322a24) | Character/Pandaren/Male/PandarenMaleSkin00_00.blp |  |
| 1 | orange (#50311d) | Character/Pandaren/Male/PandarenMaleSkin00_01.blp |  |
| 2 | gris foncé (#4a433d) | Character/Pandaren/Male/PandarenMaleSkin00_02.blp |  |
| 3 | brun foncé (#3d2d1f) | Character/Pandaren/Male/PandarenMaleSkin00_03.blp |  |
| 4 | brun (#5a5045) | Character/Pandaren/Male/PandarenMaleSkin00_04.blp |  |
| 5 | noir (#251d17) | Character/Pandaren/Male/PandarenMaleSkin00_05.blp |  |
| 6 | gris foncé (#322a24) | Character/Pandaren/Male/PandarenMaleSkin00_06.blp |  |
| 7 | orange (#502f1a) | Character/Pandaren/Male/PandarenMaleSkin00_07.blp |  |
| 8 | gris foncé (#49413b) | Character/Pandaren/Male/PandarenMaleSkin00_08.blp |  |
| 9 | brun (#413123) | Character/Pandaren/Male/PandarenMaleSkin00_09.blp |  |
| 10 | brun (#433a32) | Character/Pandaren/Male/PandarenMaleSkin00_10.blp |  |
| 11 | orange (#5b3f2b) | Character/Pandaren/Male/PandarenMaleSkin00_11.blp |  |
| 12 | gris foncé (#534a43) | Character/Pandaren/Male/PandarenMaleSkin00_12.blp |  |
| 13 | brun (#4e3e2e) | Character/Pandaren/Male/PandarenMaleSkin00_13.blp |  |
| 14 | olive (#423d1d) | Character/Pandaren/Male/PandarenMaleSkin00_14.blp | **exclue** |
| 15 | rouge (#482529) | Character/Pandaren/Male/PandarenMaleSkin00_15.blp | **exclue** |
| 16 | bleu (#273944) | Character/Pandaren/Male/PandarenMaleSkin00_16.blp | **exclue** |
| 17 | violet (#352c40) | Character/Pandaren/Male/PandarenMaleSkin00_17.blp | **exclue** |
| 18 | turquoise (#394141) | Character/Pandaren/Male/PandarenMaleSkin00_18.blp |  |

### Pandaren - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | brun foncé (#322b24) | Character/Pandaren/Female/PandarenFemaleSkin00_00.blp |  |
| 1 | orange (#502b16) | Character/Pandaren/Female/PandarenFemaleSkin00_01.blp |  |
| 2 | brun (#403b31) | Character/Pandaren/Female/PandarenFemaleSkin00_02.blp |  |
| 3 | orange (#442f1c) | Character/Pandaren/Female/PandarenFemaleSkin00_03.blp |  |
| 4 | brun foncé (#3c342c) | Character/Pandaren/Female/PandarenFemaleSkin00_04.blp |  |
| 5 | orange (#573621) | Character/Pandaren/Female/PandarenFemaleSkin00_05.blp |  |
| 6 | brun (#494238) | Character/Pandaren/Female/PandarenFemaleSkin00_06.blp |  |
| 7 | brun (#513c29) | Character/Pandaren/Female/PandarenFemaleSkin00_07.blp |  |
| 8 | gris foncé (#322a23) | Character/Pandaren/Female/PandarenFemaleSkin00_08.blp |  |
| 9 | orange (#502a14) | Character/Pandaren/Female/PandarenFemaleSkin00_09.blp |  |
| 10 | gris foncé (#3f3a31) | Character/Pandaren/Female/PandarenFemaleSkin00_10.blp |  |
| 11 | orange (#432e1b) | Character/Pandaren/Female/PandarenFemaleSkin00_11.blp |  |
| 12 | orange foncé (#3a2113) | Character/Pandaren/Female/PandarenFemaleSkin00_12.blp |  |
| 13 | orange (#4d2612) | Character/Pandaren/Female/PandarenFemaleSkin00_13.blp |  |
| 14 | bleu (#2c3540) | Character/Pandaren/Female/PandarenFemaleSkin00_14.blp | **exclue** |
| 15 | olive (#494321) | Character/Pandaren/Female/PandarenFemaleSkin00_15.blp | **exclue** |
| 16 | violet (#3c3145) | Character/Pandaren/Female/PandarenFemaleSkin00_16.blp | **exclue** |
| 17 | rouge (#4e292e) | Character/Pandaren/Female/PandarenFemaleSkin00_17.blp | **exclue** |
| 18 | gris foncé (#413e45) | Character/Pandaren/Female/PandarenFemaleSkin00_18.blp |  |
| 19 | vert (#354e1c) | Character/Pandaren/Female/PandarenFemaleSkin00_19.blp | **exclue** |

### Pandaren - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/Pandaren/Male/pandarenmalefacelower00_00.blp |  |
| 1 | visage | Character/Pandaren/Male/pandarenmalefacelower01_00.blp |  |
| 2 | visage | Character/Pandaren/Male/pandarenmalefacelower02_00.blp |  |
| 3 | visage | Character/Pandaren/Male/pandarenmalefacelower03_00.blp |  |
| 4 | visage | Character/Pandaren/Male/pandarenmalefacelower04_00.blp |  |
| 5 | visage | Character/Pandaren/Male/pandarenmalefacelower05_00.blp |  |
| 6 | visage | Character/Pandaren/Male/pandarenmalefacelower06_00.blp |  |
| 7 | visage | Character/Pandaren/Male/pandarenmalefacelower07_00.blp |  |
| 8 | visage | Character/Pandaren/Male/pandarenmalefacelower08_00.blp |  |
| 9 | visage | Character/Pandaren/Male/pandarenmalefacelower09_00.blp |  |
| 10 | visage | Character/Pandaren/Male/pandarenmalefacelower10_00.blp |  |
| 11 | visage | Character/Pandaren/Male/pandarenmalefacelower11_00.blp |  |
| 12 | visage | Character/Pandaren/Male/pandarenmalefacelower12_00.blp |  |
| 13 | visage | Character/Pandaren/Male/pandarenmalefacelower13_00.blp |  |
| 14 | visage | Character/Pandaren/Male/pandarenmalefacelower14_00.blp |  |
| 15 | visage | Character/Pandaren/Male/pandarenmalefacelower15_00.blp |  |
| 16 | visage | Character/Pandaren/Male/pandarenmalefacelower16_00.blp |  |
| 17 | visage | Character/Pandaren/Male/pandarenmalefacelower17_00.blp |  |
| 18 | visage | Character/Pandaren/Male/pandarenmalefacelower18_00.blp |  |
| 19 | visage | Character/Pandaren/Male/pandarenmalefacelower19_00.blp |  |
| 20 | visage | Character/Pandaren/Male/pandarenmalefacelower20_00.blp |  |

### Pandaren - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower00_00.blp |  |
| 1 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower01_00.blp |  |
| 2 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower02_00.blp |  |
| 3 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower03_00.blp |  |
| 4 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower04_00.blp |  |
| 5 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower05_00.blp |  |
| 6 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower06_00.blp |  |
| 7 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower07_00.blp |  |
| 8 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower08_00.blp |  |
| 9 | visage | Character/Pandaren/Female/PandarenFemaleFaceLower09_00.blp |  |
| 10 | visage | Character/Pandaren/Female/PandarenFemaleFacelower10_00.blp |  |
| 11 | visage | Character/Pandaren/Female/PandarenFemaleFacelower11_00.blp |  |
| 12 | visage | Character/Pandaren/Female/PandarenFemaleFacelower12_00.blp |  |
| 13 | visage | Character/Pandaren/Female/PandarenFemaleFacelower13_00.blp |  |
| 14 | visage | Character/Pandaren/Female/PandarenFemaleFacelower14_00.blp |  |
| 15 | visage | Character/Pandaren/Female/PandarenFemaleFacelower15_00.blp |  |
| 16 | visage | Character/Pandaren/Female/PandarenFemaleFacelower16_00.blp |  |
| 17 | visage | Character/Pandaren/Female/PandarenFemaleFacelower17_00.blp |  |
| 18 | visage | Character/Pandaren/Female/PandarenFemaleFacelower18_00.blp |  |
| 19 | visage | Character/Pandaren/Female/PandarenFemaleFacelower19_00.blp |  |

### Pandaren - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 002 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | variante | géoset 010 |  |
| 9 | variante | géoset 011 |  |
| 10 | variante | géoset 012 |  |
| 11 | variante | géoset 013 |  |

### Pandaren - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |
| 12 | variante | géoset 013 |  |
| 13 | variante | géoset 014 |  |
| 14 | variante | géoset 015 |  |
| 15 | variante | géoset 016 |  |

### Pandaren - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rouge (#470c13) | Character/Pandaren/pandafemalehair_00.blp |  |
| 1 | rose (#631a3b) | Character/Pandaren/pandafemalehair_01.blp |  |
| 2 | bleu (#1c2c49) | Character/Pandaren/pandafemalehair_02.blp |  |
| 3 | violet (#35154a) | Character/Pandaren/pandafemalehair_03.blp |  |
| 4 | vert foncé (#1c3724) | Character/Pandaren/pandafemalehair_04.blp |  |
| 5 | rouge (#611e0c) | Character/Pandaren/pandafemalehair_05.blp |  |
| 6 | gris (#575554) | Character/Pandaren/pandafemalehair_06.blp |  |
| 7 | gris foncé (#261f1d) | Character/Pandaren/pandafemalehair_07.blp |  |
| 8 | noir (#17171e) | Character/Pandaren/pandafemalehair_08.blp |  |

### Pandaren - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 101 |  |
| 1 | variante | géoset 102 |  |
| 2 | variante | géoset 103 |  |
| 3 | variante | géoset 104 |  |
| 4 | variante | géoset 105 |  |

### Pandaren - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102 |  |
| 1 | variante | géoset 102 |  |
| 2 | variante | géoset 103 |  |
| 3 | variante | géoset 104 |  |
| 4 | variante | géoset 105 |  |

## Naga (ID 13)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 25 / 25 | 255 / 255 |
| Visage (`face`) | 1 / 1 (masqué) | 1 / 1 (masqué) |
| Coiffure / cornes (`hair_style`) | 5 / 5 | 5 / 5 |
| Couleur de cheveux (`hair_color`) | 15 / 15 | 80 / 80 |
| Pilosité / traits du visage (`facial_style`) | 96 / 96 | 240 / 240 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Naga - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | vert (#36391b) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_00.blp |  |
| 1 | gris foncé (#2c353f) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_01.blp |  |
| 2 | vert (#4a4d1c) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_02.blp |  |
| 3 | bleu (#33312d) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_03.blp |  |
| 4 | turquoise (#173f3f) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_04.blp |  |
| 5 | turquoise (#333c27) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_05.blp |  |
| 6 | bleu (#343c4a) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_06.blp |  |
| 7 | turquoise (#2d363a) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_07.blp |  |
| 8 | olive (#35363f) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_08.blp |  |
| 9 | violet (#272446) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_09.blp |  |
| 10 | olive (#5a4a23) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_10.blp |  |
| 11 | vert (#3c5118) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_11.blp |  |
| 12 | olive (#5e3c1e) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_12.blp |  |
| 13 | bleu (#32312b) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_13.blp |  |
| 14 | turquoise (#36312f) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_14.blp |  |
| 15 | bleu (#333031) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_15.blp |  |
| 16 | rose (#4a2220) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_16.blp |  |
| 17 | bleu (#1c374f) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_17.blp |  |
| 18 | vert (#144231) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_18.blp |  |
| 19 | violet (#392138) | custom/naga/sirus/character/nagasirushd/male/naga_maleskin00_19.blp |  |
| 20 | rose foncé (#382327) | custom/naga/sirus/character/nagasirushd/male/naga_maleskindk00_20.blp |  |
| 21 | brun foncé (#382624) | custom/naga/sirus/character/nagasirushd/male/naga_maleskindk00_21.blp |  |
| 22 | bleu foncé (#233037) | custom/naga/sirus/character/nagasirushd/male/naga_maleskindk00_22.blp |  |
| 23 | violet foncé (#2e2638) | custom/naga/sirus/character/nagasirushd/male/naga_maleskindk00_23.blp |  |
| 24 | vert foncé (#2e3624) | custom/naga/sirus/character/nagasirushd/male/naga_maleskindk00_24.blp |  |

### Naga - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 1 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 2 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 3 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 4 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 5 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 6 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 7 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 8 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 9 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 10 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 11 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 12 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 13 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 14 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 15 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 16 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 17 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 18 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 19 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 20 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 21 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 22 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 23 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 24 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 25 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 26 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 27 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 28 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 29 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 30 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 31 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 32 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 33 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 34 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 35 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 36 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 37 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 38 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 39 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 40 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 41 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 42 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 43 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 44 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 45 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 46 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 47 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 48 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 49 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 50 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 51 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 52 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 53 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 54 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 55 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 56 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 57 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 58 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 59 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 60 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 61 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 62 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 63 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 64 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 65 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 66 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 67 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 68 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 69 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 70 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 71 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 72 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 73 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 74 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 75 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 76 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 77 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 78 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 79 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 80 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 81 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 82 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 83 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 84 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 85 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 86 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 87 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 88 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 89 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 90 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 91 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 92 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 93 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 94 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 95 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 96 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 97 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 98 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 99 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 100 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 101 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 102 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 103 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 104 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 105 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 106 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 107 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 108 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 109 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 110 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 111 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 112 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 113 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 114 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 115 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 116 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 117 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 118 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 119 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 120 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 121 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 122 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 123 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 124 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 125 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 126 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 127 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 128 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 129 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 130 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 131 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 132 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 133 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 134 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 135 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 136 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 137 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 138 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 139 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 140 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 141 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 142 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 143 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 144 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 145 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 146 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 147 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 148 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 149 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 150 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 151 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 152 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 153 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 154 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 155 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 156 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 157 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 158 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 159 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 160 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 161 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 162 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 163 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 164 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 165 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 166 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 167 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 168 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 169 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 170 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 171 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 172 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 173 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 174 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 175 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 176 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 177 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 178 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 179 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 180 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 181 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 182 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 183 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 184 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 185 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 186 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 187 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 188 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 189 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 190 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 191 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 192 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 193 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 194 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 195 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 196 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 197 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 198 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 199 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 200 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 201 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 202 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 203 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 204 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 205 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 206 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 207 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 208 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 209 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 210 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 211 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 212 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 213 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 214 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 215 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 216 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 217 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 218 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 219 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 220 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 221 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 222 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 223 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 224 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 225 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 226 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 227 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 228 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 229 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 230 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 231 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 232 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 233 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 234 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 235 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 236 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 237 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |
| 238 | bleu (#2f385f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_00.blp |  |
| 239 | orange (#6b3f20) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_01.blp |  |
| 240 | vert (#3b5b2f) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_02.blp |  |
| 241 | turquoise (#234b44) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_03.blp |  |
| 242 | vert (#3d401d) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_04.blp |  |
| 243 | jaune (#5a4e21) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_05.blp |  |
| 244 | bleu (#254155) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_06.blp |  |
| 245 | bleu (#254362) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_07.blp |  |
| 246 | violet (#2a274a) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_08.blp |  |
| 247 | rose (#582756) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_09.blp |  |
| 248 | rose (#5b2035) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_10.blp |  |
| 249 | bleu (#243146) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskin00_11.blp |  |
| 250 | gris foncé (#2d3322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_00.blp |  |
| 251 | gris foncé (#382322) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_01.blp |  |
| 252 | gris foncé (#382920) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_02.blp |  |
| 253 | gris foncé (#2e2136) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_03.blp |  |
| 254 | gris foncé (#222a39) | custom/naga/sirus/character/nagasirushd/female/naga_femaleskindk00_04.blp |  |

### Naga - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante, crâne visible | géoset 001 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |

### Naga - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante, crâne visible | géoset 001 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |

### Naga - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris (#767e74) | custom/naga/sirus/character/nagasirushd/nagaeye_00_00.blp |  |
| 1 | gris (#777c64) | custom/naga/sirus/character/nagasirushd/nagaeye_00_01.blp |  |
| 2 | gris (#7c7264) | custom/naga/sirus/character/nagasirushd/nagaeye_00_02.blp |  |
| 3 | gris (#7d6674) | custom/naga/sirus/character/nagasirushd/nagaeye_00_03.blp |  |
| 4 | gris (#856e70) | custom/naga/sirus/character/nagasirushd/nagaeye_00_04.blp |  |
| 5 | gris (#6f7583) | custom/naga/sirus/character/nagasirushd/nagaeye_00_05.blp |  |
| 6 | gris (#6c766c) | custom/naga/sirus/character/nagasirushd/nagaeye_00_06.blp |  |
| 7 | gris (#75736c) | custom/naga/sirus/character/nagasirushd/nagaeye_00_07.blp |  |
| 8 | gris (#726e84) | custom/naga/sirus/character/nagasirushd/nagaeye_00_08.blp |  |
| 9 | gris (#75766e) | custom/naga/sirus/character/nagasirushd/nagaeye_00_09.blp |  |
| 10 | gris (#697974) | custom/naga/sirus/character/nagasirushd/nagaeye_00_10.blp |  |
| 11 | gris (#727c66) | custom/naga/sirus/character/nagasirushd/nagaeye_00_11.blp |  |
| 12 | gris (#7e786e) | custom/naga/sirus/character/nagasirushd/nagaeye_00_12.blp |  |
| 13 | gris (#736778) | custom/naga/sirus/character/nagasirushd/nagaeye_00_13.blp |  |
| 14 | gris (#7f6675) | custom/naga/sirus/character/nagasirushd/nagaeye_00_14.blp |  |

### Naga - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#5d4f1d) | custom/naga/sirus/character/nagasirushd/female/nagahair00_00.blp |  |
| 1 | orange (#504132) | custom/naga/sirus/character/nagasirushd/female/nagahair00_01.blp |  |
| 2 | orange (#4f4832) | custom/naga/sirus/character/nagasirushd/female/nagahair00_02.blp |  |
| 3 | olive (#4f4f31) | custom/naga/sirus/character/nagasirushd/female/nagahair00_03.blp |  |
| 4 | orange (#504f2c) | custom/naga/sirus/character/nagasirushd/female/nagahair00_04.blp |  |
| 5 | orange (#504f25) | custom/naga/sirus/character/nagasirushd/female/nagahair00_05.blp |  |
| 6 | orange (#50501e) | custom/naga/sirus/character/nagasirushd/female/nagahair00_06.blp |  |
| 7 | orange (#564f1d) | custom/naga/sirus/character/nagasirushd/female/nagahair00_07.blp |  |
| 8 | orange (#644c1d) | custom/naga/sirus/character/nagasirushd/female/nagahair00_08.blp |  |
| 9 | orange (#64441d) | custom/naga/sirus/character/nagasirushd/female/nagahair00_09.blp |  |
| 10 | orange (#643b1d) | custom/naga/sirus/character/nagasirushd/female/nagahair00_10.blp |  |
| 11 | orange (#653a24) | custom/naga/sirus/character/nagasirushd/female/nagahair00_11.blp |  |
| 12 | orange (#653a2d) | custom/naga/sirus/character/nagasirushd/female/nagahair00_12.blp |  |
| 13 | orange (#603a31) | custom/naga/sirus/character/nagasirushd/female/nagahair00_13.blp |  |
| 14 | orange (#583a31) | custom/naga/sirus/character/nagasirushd/female/nagahair00_14.blp |  |
| 15 | vert (#513b36) | custom/naga/sirus/character/nagasirushd/female/nagahair00_15.blp |  |
| 16 | vert (#3d4936) | custom/naga/sirus/character/nagasirushd/female/nagahair01_00.blp |  |
| 17 | bleu (#303b4b) | custom/naga/sirus/character/nagasirushd/female/nagahair01_01.blp |  |
| 18 | bleu (#30424b) | custom/naga/sirus/character/nagasirushd/female/nagahair01_02.blp |  |
| 19 | turquoise (#30494b) | custom/naga/sirus/character/nagasirushd/female/nagahair01_03.blp |  |
| 20 | turquoise (#304946) | custom/naga/sirus/character/nagasirushd/female/nagahair01_04.blp |  |
| 21 | vert (#30493f) | custom/naga/sirus/character/nagasirushd/female/nagahair01_05.blp |  |
| 22 | vert (#304a38) | custom/naga/sirus/character/nagasirushd/female/nagahair01_06.blp |  |
| 23 | vert (#374a37) | custom/naga/sirus/character/nagasirushd/female/nagahair01_07.blp |  |
| 24 | olive (#454636) | custom/naga/sirus/character/nagasirushd/female/nagahair01_08.blp |  |
| 25 | brun (#453e36) | custom/naga/sirus/character/nagasirushd/female/nagahair01_09.blp |  |
| 26 | brun (#453537) | custom/naga/sirus/character/nagasirushd/female/nagahair01_10.blp |  |
| 27 | brun (#45343e) | custom/naga/sirus/character/nagasirushd/female/nagahair01_11.blp |  |
| 28 | rose (#453446) | custom/naga/sirus/character/nagasirushd/female/nagahair01_12.blp |  |
| 29 | violet (#41344b) | custom/naga/sirus/character/nagasirushd/female/nagahair01_13.blp |  |
| 30 | violet (#38344b) | custom/naga/sirus/character/nagasirushd/female/nagahair01_14.blp |  |
| 31 | bleu (#32354f) | custom/naga/sirus/character/nagasirushd/female/nagahair01_15.blp |  |
| 32 | vert (#33422b) | custom/naga/sirus/character/nagasirushd/female/nagahair02_00.blp |  |
| 33 | bleu (#263340) | custom/naga/sirus/character/nagasirushd/female/nagahair02_01.blp |  |
| 34 | turquoise (#263b40) | custom/naga/sirus/character/nagasirushd/female/nagahair02_02.blp |  |
| 35 | turquoise (#254140) | custom/naga/sirus/character/nagasirushd/female/nagahair02_03.blp |  |
| 36 | turquoise (#26423b) | custom/naga/sirus/character/nagasirushd/female/nagahair02_04.blp |  |
| 37 | vert (#264233) | custom/naga/sirus/character/nagasirushd/female/nagahair02_05.blp |  |
| 38 | vert (#26422c) | custom/naga/sirus/character/nagasirushd/female/nagahair02_06.blp |  |
| 39 | vert (#2c422b) | custom/naga/sirus/character/nagasirushd/female/nagahair02_07.blp |  |
| 40 | olive (#3a3f2b) | custom/naga/sirus/character/nagasirushd/female/nagahair02_08.blp |  |
| 41 | brun (#3a362b) | custom/naga/sirus/character/nagasirushd/female/nagahair02_09.blp |  |
| 42 | turquoise (#3b2e2b) | custom/naga/sirus/character/nagasirushd/female/nagahair02_10.blp |  |
| 43 | turquoise (#3b2d33) | custom/naga/sirus/character/nagasirushd/female/nagahair02_11.blp |  |
| 44 | bleu (#3b2d3b) | custom/naga/sirus/character/nagasirushd/female/nagahair02_12.blp |  |
| 45 | bleu (#362d3f) | custom/naga/sirus/character/nagasirushd/female/nagahair02_13.blp |  |
| 46 | bleu (#2e2d40) | custom/naga/sirus/character/nagasirushd/female/nagahair02_14.blp |  |
| 47 | bleu (#272e44) | custom/naga/sirus/character/nagasirushd/female/nagahair02_15.blp |  |
| 48 | olive (#483b1b) | custom/naga/sirus/character/nagasirushd/female/nagahair03_00.blp |  |
| 49 | olive (#3b2c30) | custom/naga/sirus/character/nagasirushd/female/nagahair03_01.blp |  |
| 50 | olive (#3b3330) | custom/naga/sirus/character/nagasirushd/female/nagahair03_02.blp |  |
| 51 | vert (#3b3a2f) | custom/naga/sirus/character/nagasirushd/female/nagahair03_03.blp |  |
| 52 | olive (#3b3a2b) | custom/naga/sirus/character/nagasirushd/female/nagahair03_04.blp |  |
| 53 | olive (#3b3b23) | custom/naga/sirus/character/nagasirushd/female/nagahair03_05.blp |  |
| 54 | orange (#3b3b1c) | custom/naga/sirus/character/nagasirushd/female/nagahair03_06.blp |  |
| 55 | orange (#423b1b) | custom/naga/sirus/character/nagasirushd/female/nagahair03_07.blp |  |
| 56 | olive (#50381b) | custom/naga/sirus/character/nagasirushd/female/nagahair03_08.blp |  |
| 57 | orange (#502f1b) | custom/naga/sirus/character/nagasirushd/female/nagahair03_09.blp |  |
| 58 | rouge (#50261b) | custom/naga/sirus/character/nagasirushd/female/nagahair03_10.blp |  |
| 59 | orange (#502623) | custom/naga/sirus/character/nagasirushd/female/nagahair03_11.blp |  |
| 60 | orange (#50252b) | custom/naga/sirus/character/nagasirushd/female/nagahair03_12.blp |  |
| 61 | olive (#4c252f) | custom/naga/sirus/character/nagasirushd/female/nagahair03_13.blp |  |
| 62 | orange (#432530) | custom/naga/sirus/character/nagasirushd/female/nagahair03_14.blp |  |
| 63 | vert (#3d2634) | custom/naga/sirus/character/nagasirushd/female/nagahair03_15.blp |  |
| 64 | orange (#4b411d) | custom/naga/sirus/character/nagasirushd/female/nagahair04_00.blp |  |
| 65 | orange (#3e3232) | custom/naga/sirus/character/nagasirushd/female/nagahair04_01.blp |  |
| 66 | orange (#3d3a32) | custom/naga/sirus/character/nagasirushd/female/nagahair04_02.blp |  |
| 67 | orange (#3d4031) | custom/naga/sirus/character/nagasirushd/female/nagahair04_03.blp |  |
| 68 | orange (#3d412c) | custom/naga/sirus/character/nagasirushd/female/nagahair04_04.blp |  |
| 69 | orange (#3d4125) | custom/naga/sirus/character/nagasirushd/female/nagahair04_05.blp |  |
| 70 | orange (#3e411e) | custom/naga/sirus/character/nagasirushd/female/nagahair04_06.blp |  |
| 71 | orange (#44411d) | custom/naga/sirus/character/nagasirushd/female/nagahair04_07.blp |  |
| 72 | orange (#523e1d) | custom/naga/sirus/character/nagasirushd/female/nagahair04_08.blp |  |
| 73 | orange (#52351d) | custom/naga/sirus/character/nagasirushd/female/nagahair04_09.blp |  |
| 74 | orange (#522d1d) | custom/naga/sirus/character/nagasirushd/female/nagahair04_10.blp |  |
| 75 | orange (#532c24) | custom/naga/sirus/character/nagasirushd/female/nagahair04_11.blp |  |
| 76 | orange (#532c2d) | custom/naga/sirus/character/nagasirushd/female/nagahair04_12.blp |  |
| 77 | orange (#4e2c31) | custom/naga/sirus/character/nagasirushd/female/nagahair04_13.blp |  |
| 78 | orange (#462c31) | custom/naga/sirus/character/nagasirushd/female/nagahair04_14.blp |  |
| 79 | orange (#3f2d36) | custom/naga/sirus/character/nagasirushd/female/nagahair04_15.blp |  |

### Naga - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102, géoset 202, géoset 302 |  |
| 1 | variante | géoset 102, géoset 203, géoset 302 |  |
| 2 | variante | géoset 102, géoset 204, géoset 302 |  |
| 3 | variante | géoset 102, géoset 205, géoset 302 |  |
| 4 | variante | géoset 102, géoset 206, géoset 302 |  |
| 5 | variante | géoset 102, géoset 207, géoset 302 |  |
| 6 | variante | géoset 103, géoset 202, géoset 302 |  |
| 7 | variante | géoset 103, géoset 203, géoset 302 |  |
| 8 | variante | géoset 103, géoset 204, géoset 302 |  |
| 9 | variante | géoset 103, géoset 205, géoset 302 |  |
| 10 | variante | géoset 103, géoset 206, géoset 302 |  |
| 11 | variante | géoset 103, géoset 207, géoset 302 |  |
| 12 | variante | géoset 104, géoset 202, géoset 302 |  |
| 13 | variante | géoset 104, géoset 203, géoset 302 |  |
| 14 | variante | géoset 104, géoset 204, géoset 302 |  |
| 15 | variante | géoset 104, géoset 205, géoset 302 |  |
| 16 | variante | géoset 104, géoset 206, géoset 302 |  |
| 17 | variante | géoset 104, géoset 207, géoset 302 |  |
| 18 | variante | géoset 105, géoset 202, géoset 302 |  |
| 19 | variante | géoset 105, géoset 203, géoset 302 |  |
| 20 | variante | géoset 105, géoset 204, géoset 302 |  |
| 21 | variante | géoset 105, géoset 205, géoset 302 |  |
| 22 | variante | géoset 105, géoset 206, géoset 302 |  |
| 23 | variante | géoset 105, géoset 207, géoset 302 |  |
| 24 | variante | géoset 102, géoset 202, géoset 303 |  |
| 25 | variante | géoset 102, géoset 203, géoset 303 |  |
| 26 | variante | géoset 102, géoset 204, géoset 303 |  |
| 27 | variante | géoset 102, géoset 205, géoset 303 |  |
| 28 | variante | géoset 102, géoset 206, géoset 303 |  |
| 29 | variante | géoset 102, géoset 207, géoset 303 |  |
| 30 | variante | géoset 103, géoset 202, géoset 303 |  |
| 31 | variante | géoset 103, géoset 203, géoset 303 |  |
| 32 | variante | géoset 103, géoset 204, géoset 303 |  |
| 33 | variante | géoset 103, géoset 205, géoset 303 |  |
| 34 | variante | géoset 103, géoset 206, géoset 303 |  |
| 35 | variante | géoset 103, géoset 207, géoset 303 |  |
| 36 | variante | géoset 104, géoset 202, géoset 303 |  |
| 37 | variante | géoset 104, géoset 203, géoset 303 |  |
| 38 | variante | géoset 104, géoset 204, géoset 303 |  |
| 39 | variante | géoset 104, géoset 205, géoset 303 |  |
| 40 | variante | géoset 104, géoset 206, géoset 303 |  |
| 41 | variante | géoset 104, géoset 207, géoset 303 |  |
| 42 | variante | géoset 105, géoset 202, géoset 303 |  |
| 43 | variante | géoset 105, géoset 203, géoset 303 |  |
| 44 | variante | géoset 105, géoset 204, géoset 303 |  |
| 45 | variante | géoset 105, géoset 205, géoset 303 |  |
| 46 | variante | géoset 105, géoset 206, géoset 303 |  |
| 47 | variante | géoset 105, géoset 207, géoset 303 |  |
| 48 | variante | géoset 102, géoset 202, géoset 304 |  |
| 49 | variante | géoset 102, géoset 203, géoset 304 |  |
| 50 | variante | géoset 102, géoset 204, géoset 304 |  |
| 51 | variante | géoset 102, géoset 205, géoset 304 |  |
| 52 | variante | géoset 102, géoset 206, géoset 304 |  |
| 53 | variante | géoset 102, géoset 207, géoset 304 |  |
| 54 | variante | géoset 103, géoset 202, géoset 304 |  |
| 55 | variante | géoset 103, géoset 203, géoset 304 |  |
| 56 | variante | géoset 103, géoset 204, géoset 304 |  |
| 57 | variante | géoset 103, géoset 205, géoset 304 |  |
| 58 | variante | géoset 103, géoset 206, géoset 304 |  |
| 59 | variante | géoset 103, géoset 207, géoset 304 |  |
| 60 | variante | géoset 104, géoset 202, géoset 304 |  |
| 61 | variante | géoset 104, géoset 203, géoset 304 |  |
| 62 | variante | géoset 104, géoset 204, géoset 304 |  |
| 63 | variante | géoset 104, géoset 205, géoset 304 |  |
| 64 | variante | géoset 104, géoset 206, géoset 304 |  |
| 65 | variante | géoset 104, géoset 207, géoset 304 |  |
| 66 | variante | géoset 105, géoset 202, géoset 304 |  |
| 67 | variante | géoset 105, géoset 203, géoset 304 |  |
| 68 | variante | géoset 105, géoset 204, géoset 304 |  |
| 69 | variante | géoset 105, géoset 205, géoset 304 |  |
| 70 | variante | géoset 105, géoset 206, géoset 304 |  |
| 71 | variante | géoset 105, géoset 207, géoset 304 |  |
| 72 | variante | géoset 102, géoset 202, géoset 305 |  |
| 73 | variante | géoset 102, géoset 203, géoset 305 |  |
| 74 | variante | géoset 102, géoset 204, géoset 305 |  |
| 75 | variante | géoset 102, géoset 205, géoset 305 |  |
| 76 | variante | géoset 102, géoset 206, géoset 305 |  |
| 77 | variante | géoset 102, géoset 207, géoset 305 |  |
| 78 | variante | géoset 103, géoset 202, géoset 305 |  |
| 79 | variante | géoset 103, géoset 203, géoset 305 |  |
| 80 | variante | géoset 103, géoset 204, géoset 305 |  |
| 81 | variante | géoset 103, géoset 205, géoset 305 |  |
| 82 | variante | géoset 103, géoset 206, géoset 305 |  |
| 83 | variante | géoset 103, géoset 207, géoset 305 |  |
| 84 | variante | géoset 104, géoset 202, géoset 305 |  |
| 85 | variante | géoset 104, géoset 203, géoset 305 |  |
| 86 | variante | géoset 104, géoset 204, géoset 305 |  |
| 87 | variante | géoset 104, géoset 205, géoset 305 |  |
| 88 | variante | géoset 104, géoset 206, géoset 305 |  |
| 89 | variante | géoset 104, géoset 207, géoset 305 |  |
| 90 | variante | géoset 105, géoset 202, géoset 305 |  |
| 91 | variante | géoset 105, géoset 203, géoset 305 |  |
| 92 | variante | géoset 105, géoset 204, géoset 305 |  |
| 93 | variante | géoset 105, géoset 205, géoset 305 |  |
| 94 | variante | géoset 105, géoset 206, géoset 305 |  |
| 95 | variante | géoset 105, géoset 207, géoset 305 |  |

### Naga - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102, géoset 202, géoset 301 |  |
| 1 | variante | géoset 102, géoset 202, géoset 302 |  |
| 2 | variante | géoset 102, géoset 202, géoset 303 |  |
| 3 | variante | géoset 102, géoset 202, géoset 304 |  |
| 4 | variante | géoset 102, géoset 202, géoset 305 |  |
| 5 | variante | géoset 102, géoset 202, géoset 306 |  |
| 6 | variante | géoset 102, géoset 202, géoset 307 |  |
| 7 | variante | géoset 102, géoset 202, géoset 308 |  |
| 8 | variante | géoset 102, géoset 202, géoset 309 |  |
| 9 | variante | géoset 102, géoset 202, géoset 310 |  |
| 10 | variante | géoset 102, géoset 202, géoset 311 |  |
| 11 | variante | géoset 102, géoset 202, géoset 312 |  |
| 12 | variante | géoset 102, géoset 203, géoset 301 |  |
| 13 | variante | géoset 102, géoset 203, géoset 302 |  |
| 14 | variante | géoset 102, géoset 203, géoset 303 |  |
| 15 | variante | géoset 102, géoset 203, géoset 304 |  |
| 16 | variante | géoset 102, géoset 203, géoset 305 |  |
| 17 | variante | géoset 102, géoset 203, géoset 306 |  |
| 18 | variante | géoset 102, géoset 203, géoset 307 |  |
| 19 | variante | géoset 102, géoset 203, géoset 308 |  |
| 20 | variante | géoset 102, géoset 203, géoset 309 |  |
| 21 | variante | géoset 102, géoset 203, géoset 310 |  |
| 22 | variante | géoset 102, géoset 203, géoset 311 |  |
| 23 | variante | géoset 102, géoset 203, géoset 312 |  |
| 24 | variante | géoset 102, géoset 204, géoset 301 |  |
| 25 | variante | géoset 102, géoset 204, géoset 302 |  |
| 26 | variante | géoset 102, géoset 204, géoset 303 |  |
| 27 | variante | géoset 102, géoset 204, géoset 304 |  |
| 28 | variante | géoset 102, géoset 204, géoset 305 |  |
| 29 | variante | géoset 102, géoset 204, géoset 306 |  |
| 30 | variante | géoset 102, géoset 204, géoset 307 |  |
| 31 | variante | géoset 102, géoset 204, géoset 308 |  |
| 32 | variante | géoset 102, géoset 204, géoset 309 |  |
| 33 | variante | géoset 102, géoset 204, géoset 310 |  |
| 34 | variante | géoset 102, géoset 204, géoset 311 |  |
| 35 | variante | géoset 102, géoset 204, géoset 312 |  |
| 36 | variante | géoset 102, géoset 205, géoset 301 |  |
| 37 | variante | géoset 102, géoset 205, géoset 302 |  |
| 38 | variante | géoset 102, géoset 205, géoset 303 |  |
| 39 | variante | géoset 102, géoset 205, géoset 304 |  |
| 40 | variante | géoset 102, géoset 205, géoset 305 |  |
| 41 | variante | géoset 102, géoset 205, géoset 306 |  |
| 42 | variante | géoset 102, géoset 205, géoset 307 |  |
| 43 | variante | géoset 102, géoset 205, géoset 308 |  |
| 44 | variante | géoset 102, géoset 205, géoset 309 |  |
| 45 | variante | géoset 102, géoset 205, géoset 310 |  |
| 46 | variante | géoset 102, géoset 205, géoset 311 |  |
| 47 | variante | géoset 102, géoset 205, géoset 312 |  |
| 48 | variante | géoset 103, géoset 202, géoset 301 |  |
| 49 | variante | géoset 103, géoset 202, géoset 302 |  |
| 50 | variante | géoset 103, géoset 202, géoset 303 |  |
| 51 | variante | géoset 103, géoset 202, géoset 304 |  |
| 52 | variante | géoset 103, géoset 202, géoset 305 |  |
| 53 | variante | géoset 103, géoset 202, géoset 306 |  |
| 54 | variante | géoset 103, géoset 202, géoset 307 |  |
| 55 | variante | géoset 103, géoset 202, géoset 308 |  |
| 56 | variante | géoset 103, géoset 202, géoset 309 |  |
| 57 | variante | géoset 103, géoset 202, géoset 310 |  |
| 58 | variante | géoset 103, géoset 202, géoset 311 |  |
| 59 | variante | géoset 103, géoset 202, géoset 312 |  |
| 60 | variante | géoset 103, géoset 203, géoset 301 |  |
| 61 | variante | géoset 103, géoset 203, géoset 302 |  |
| 62 | variante | géoset 103, géoset 203, géoset 303 |  |
| 63 | variante | géoset 103, géoset 203, géoset 304 |  |
| 64 | variante | géoset 103, géoset 203, géoset 305 |  |
| 65 | variante | géoset 103, géoset 203, géoset 306 |  |
| 66 | variante | géoset 103, géoset 203, géoset 307 |  |
| 67 | variante | géoset 103, géoset 203, géoset 308 |  |
| 68 | variante | géoset 103, géoset 203, géoset 309 |  |
| 69 | variante | géoset 103, géoset 203, géoset 310 |  |
| 70 | variante | géoset 103, géoset 203, géoset 311 |  |
| 71 | variante | géoset 103, géoset 203, géoset 312 |  |
| 72 | variante | géoset 103, géoset 204, géoset 301 |  |
| 73 | variante | géoset 103, géoset 204, géoset 302 |  |
| 74 | variante | géoset 103, géoset 204, géoset 303 |  |
| 75 | variante | géoset 103, géoset 204, géoset 304 |  |
| 76 | variante | géoset 103, géoset 204, géoset 305 |  |
| 77 | variante | géoset 103, géoset 204, géoset 306 |  |
| 78 | variante | géoset 103, géoset 204, géoset 307 |  |
| 79 | variante | géoset 103, géoset 204, géoset 308 |  |
| 80 | variante | géoset 103, géoset 204, géoset 309 |  |
| 81 | variante | géoset 103, géoset 204, géoset 310 |  |
| 82 | variante | géoset 103, géoset 204, géoset 311 |  |
| 83 | variante | géoset 103, géoset 204, géoset 312 |  |
| 84 | variante | géoset 103, géoset 205, géoset 301 |  |
| 85 | variante | géoset 103, géoset 205, géoset 302 |  |
| 86 | variante | géoset 103, géoset 205, géoset 303 |  |
| 87 | variante | géoset 103, géoset 205, géoset 304 |  |
| 88 | variante | géoset 103, géoset 205, géoset 305 |  |
| 89 | variante | géoset 103, géoset 205, géoset 306 |  |
| 90 | variante | géoset 103, géoset 205, géoset 307 |  |
| 91 | variante | géoset 103, géoset 205, géoset 308 |  |
| 92 | variante | géoset 103, géoset 205, géoset 309 |  |
| 93 | variante | géoset 103, géoset 205, géoset 310 |  |
| 94 | variante | géoset 103, géoset 205, géoset 311 |  |
| 95 | variante | géoset 103, géoset 205, géoset 312 |  |
| 96 | variante | géoset 104, géoset 202, géoset 301 |  |
| 97 | variante | géoset 104, géoset 202, géoset 302 |  |
| 98 | variante | géoset 104, géoset 202, géoset 303 |  |
| 99 | variante | géoset 104, géoset 202, géoset 304 |  |
| 100 | variante | géoset 104, géoset 202, géoset 305 |  |
| 101 | variante | géoset 104, géoset 202, géoset 306 |  |
| 102 | variante | géoset 104, géoset 202, géoset 307 |  |
| 103 | variante | géoset 104, géoset 202, géoset 308 |  |
| 104 | variante | géoset 104, géoset 202, géoset 309 |  |
| 105 | variante | géoset 104, géoset 202, géoset 310 |  |
| 106 | variante | géoset 104, géoset 202, géoset 311 |  |
| 107 | variante | géoset 104, géoset 202, géoset 312 |  |
| 108 | variante | géoset 104, géoset 203, géoset 301 |  |
| 109 | variante | géoset 104, géoset 203, géoset 302 |  |
| 110 | variante | géoset 104, géoset 203, géoset 303 |  |
| 111 | variante | géoset 104, géoset 203, géoset 304 |  |
| 112 | variante | géoset 104, géoset 203, géoset 305 |  |
| 113 | variante | géoset 104, géoset 203, géoset 306 |  |
| 114 | variante | géoset 104, géoset 203, géoset 307 |  |
| 115 | variante | géoset 104, géoset 203, géoset 308 |  |
| 116 | variante | géoset 104, géoset 203, géoset 309 |  |
| 117 | variante | géoset 104, géoset 203, géoset 310 |  |
| 118 | variante | géoset 104, géoset 203, géoset 311 |  |
| 119 | variante | géoset 104, géoset 203, géoset 312 |  |
| 120 | variante | géoset 104, géoset 204, géoset 301 |  |
| 121 | variante | géoset 104, géoset 204, géoset 302 |  |
| 122 | variante | géoset 104, géoset 204, géoset 303 |  |
| 123 | variante | géoset 104, géoset 204, géoset 304 |  |
| 124 | variante | géoset 104, géoset 204, géoset 305 |  |
| 125 | variante | géoset 104, géoset 204, géoset 306 |  |
| 126 | variante | géoset 104, géoset 204, géoset 307 |  |
| 127 | variante | géoset 104, géoset 204, géoset 308 |  |
| 128 | variante | géoset 104, géoset 204, géoset 309 |  |
| 129 | variante | géoset 104, géoset 204, géoset 310 |  |
| 130 | variante | géoset 104, géoset 204, géoset 311 |  |
| 131 | variante | géoset 104, géoset 204, géoset 312 |  |
| 132 | variante | géoset 104, géoset 205, géoset 301 |  |
| 133 | variante | géoset 104, géoset 205, géoset 302 |  |
| 134 | variante | géoset 104, géoset 205, géoset 303 |  |
| 135 | variante | géoset 104, géoset 205, géoset 304 |  |
| 136 | variante | géoset 104, géoset 205, géoset 305 |  |
| 137 | variante | géoset 104, géoset 205, géoset 306 |  |
| 138 | variante | géoset 104, géoset 205, géoset 307 |  |
| 139 | variante | géoset 104, géoset 205, géoset 308 |  |
| 140 | variante | géoset 104, géoset 205, géoset 309 |  |
| 141 | variante | géoset 104, géoset 205, géoset 310 |  |
| 142 | variante | géoset 104, géoset 205, géoset 311 |  |
| 143 | variante | géoset 104, géoset 205, géoset 312 |  |
| 144 | variante | géoset 105, géoset 202, géoset 301 |  |
| 145 | variante | géoset 105, géoset 202, géoset 302 |  |
| 146 | variante | géoset 105, géoset 202, géoset 303 |  |
| 147 | variante | géoset 105, géoset 202, géoset 304 |  |
| 148 | variante | géoset 105, géoset 202, géoset 305 |  |
| 149 | variante | géoset 105, géoset 202, géoset 306 |  |
| 150 | variante | géoset 105, géoset 202, géoset 307 |  |
| 151 | variante | géoset 105, géoset 202, géoset 308 |  |
| 152 | variante | géoset 105, géoset 202, géoset 309 |  |
| 153 | variante | géoset 105, géoset 202, géoset 310 |  |
| 154 | variante | géoset 105, géoset 202, géoset 311 |  |
| 155 | variante | géoset 105, géoset 202, géoset 312 |  |
| 156 | variante | géoset 105, géoset 203, géoset 301 |  |
| 157 | variante | géoset 105, géoset 203, géoset 302 |  |
| 158 | variante | géoset 105, géoset 203, géoset 303 |  |
| 159 | variante | géoset 105, géoset 203, géoset 304 |  |
| 160 | variante | géoset 105, géoset 203, géoset 305 |  |
| 161 | variante | géoset 105, géoset 203, géoset 306 |  |
| 162 | variante | géoset 105, géoset 203, géoset 307 |  |
| 163 | variante | géoset 105, géoset 203, géoset 308 |  |
| 164 | variante | géoset 105, géoset 203, géoset 309 |  |
| 165 | variante | géoset 105, géoset 203, géoset 310 |  |
| 166 | variante | géoset 105, géoset 203, géoset 311 |  |
| 167 | variante | géoset 105, géoset 203, géoset 312 |  |
| 168 | variante | géoset 105, géoset 204, géoset 301 |  |
| 169 | variante | géoset 105, géoset 204, géoset 302 |  |
| 170 | variante | géoset 105, géoset 204, géoset 303 |  |
| 171 | variante | géoset 105, géoset 204, géoset 304 |  |
| 172 | variante | géoset 105, géoset 204, géoset 305 |  |
| 173 | variante | géoset 105, géoset 204, géoset 306 |  |
| 174 | variante | géoset 105, géoset 204, géoset 307 |  |
| 175 | variante | géoset 105, géoset 204, géoset 308 |  |
| 176 | variante | géoset 105, géoset 204, géoset 309 |  |
| 177 | variante | géoset 105, géoset 204, géoset 310 |  |
| 178 | variante | géoset 105, géoset 204, géoset 311 |  |
| 179 | variante | géoset 105, géoset 204, géoset 312 |  |
| 180 | variante | géoset 105, géoset 205, géoset 301 |  |
| 181 | variante | géoset 105, géoset 205, géoset 302 |  |
| 182 | variante | géoset 105, géoset 205, géoset 303 |  |
| 183 | variante | géoset 105, géoset 205, géoset 304 |  |
| 184 | variante | géoset 105, géoset 205, géoset 305 |  |
| 185 | variante | géoset 105, géoset 205, géoset 306 |  |
| 186 | variante | géoset 105, géoset 205, géoset 307 |  |
| 187 | variante | géoset 105, géoset 205, géoset 308 |  |
| 188 | variante | géoset 105, géoset 205, géoset 309 |  |
| 189 | variante | géoset 105, géoset 205, géoset 310 |  |
| 190 | variante | géoset 105, géoset 205, géoset 311 |  |
| 191 | variante | géoset 105, géoset 205, géoset 312 |  |
| 192 | variante | géoset 106, géoset 202, géoset 301 |  |
| 193 | variante | géoset 106, géoset 202, géoset 302 |  |
| 194 | variante | géoset 106, géoset 202, géoset 303 |  |
| 195 | variante | géoset 106, géoset 202, géoset 304 |  |
| 196 | variante | géoset 106, géoset 202, géoset 305 |  |
| 197 | variante | géoset 106, géoset 202, géoset 306 |  |
| 198 | variante | géoset 106, géoset 202, géoset 307 |  |
| 199 | variante | géoset 106, géoset 202, géoset 308 |  |
| 200 | variante | géoset 106, géoset 202, géoset 309 |  |
| 201 | variante | géoset 106, géoset 202, géoset 310 |  |
| 202 | variante | géoset 106, géoset 202, géoset 311 |  |
| 203 | variante | géoset 106, géoset 202, géoset 312 |  |
| 204 | variante | géoset 106, géoset 203, géoset 301 |  |
| 205 | variante | géoset 106, géoset 203, géoset 302 |  |
| 206 | variante | géoset 106, géoset 203, géoset 303 |  |
| 207 | variante | géoset 106, géoset 203, géoset 304 |  |
| 208 | variante | géoset 106, géoset 203, géoset 305 |  |
| 209 | variante | géoset 106, géoset 203, géoset 306 |  |
| 210 | variante | géoset 106, géoset 203, géoset 307 |  |
| 211 | variante | géoset 106, géoset 203, géoset 308 |  |
| 212 | variante | géoset 106, géoset 203, géoset 309 |  |
| 213 | variante | géoset 106, géoset 203, géoset 310 |  |
| 214 | variante | géoset 106, géoset 203, géoset 311 |  |
| 215 | variante | géoset 106, géoset 203, géoset 312 |  |
| 216 | variante | géoset 106, géoset 204, géoset 301 |  |
| 217 | variante | géoset 106, géoset 204, géoset 302 |  |
| 218 | variante | géoset 106, géoset 204, géoset 303 |  |
| 219 | variante | géoset 106, géoset 204, géoset 304 |  |
| 220 | variante | géoset 106, géoset 204, géoset 305 |  |
| 221 | variante | géoset 106, géoset 204, géoset 306 |  |
| 222 | variante | géoset 106, géoset 204, géoset 307 |  |
| 223 | variante | géoset 106, géoset 204, géoset 308 |  |
| 224 | variante | géoset 106, géoset 204, géoset 309 |  |
| 225 | variante | géoset 106, géoset 204, géoset 310 |  |
| 226 | variante | géoset 106, géoset 204, géoset 311 |  |
| 227 | variante | géoset 106, géoset 204, géoset 312 |  |
| 228 | variante | géoset 106, géoset 205, géoset 301 |  |
| 229 | variante | géoset 106, géoset 205, géoset 302 |  |
| 230 | variante | géoset 106, géoset 205, géoset 303 |  |
| 231 | variante | géoset 106, géoset 205, géoset 304 |  |
| 232 | variante | géoset 106, géoset 205, géoset 305 |  |
| 233 | variante | géoset 106, géoset 205, géoset 306 |  |
| 234 | variante | géoset 106, géoset 205, géoset 307 |  |
| 235 | variante | géoset 106, géoset 205, géoset 308 |  |
| 236 | variante | géoset 106, géoset 205, géoset 309 |  |
| 237 | variante | géoset 106, géoset 205, géoset 310 |  |
| 238 | variante | géoset 106, géoset 205, géoset 311 |  |
| 239 | variante | géoset 106, géoset 205, géoset 312 |  |

## Zandalari Troll (ID 31)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 155 / 155 | 155 / 155 |
| Visage (`face`) | 6 / 6 | 6 / 6 |
| Coiffure / cornes (`hair_style`) | 12 / 12 | 10 / 10 |
| Couleur de cheveux (`hair_color`) | 16 / 16 | 16 / 16 |
| Pilosité / traits du visage (`facial_style`) | 126 / 126 | 189 / 189 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Zandalari Troll - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris foncé (#404d47) | character/zandalaritroll/male/zandalaritrollmaleskin00_00.blp |  |
| 1 | bleu (#3c4750) | character/zandalaritroll/male/zandalaritrollmaleskin00_01.blp |  |
| 2 | gris foncé (#525158) | character/zandalaritroll/male/zandalaritrollmaleskin00_02.blp |  |
| 3 | gris foncé (#323137) | character/zandalaritroll/male/zandalaritrollmaleskin00_03.blp |  |
| 4 | vert (#3f4e43) | character/zandalaritroll/male/zandalaritrollmaleskin00_04.blp |  |
| 5 | gris (#5c5f60) | character/zandalaritroll/male/zandalaritrollmaleskin00_05.blp |  |
| 6 | brun (#635950) | character/zandalaritroll/male/zandalaritrollmaleskin00_06.blp |  |
| 7 | gris foncé (#444e44) | character/zandalaritroll/male/zandalaritrollmaleskin01_00.blp |  |
| 8 | bleu (#41484d) | character/zandalaritroll/male/zandalaritrollmaleskin01_01.blp |  |
| 9 | gris (#555354) | character/zandalaritroll/male/zandalaritrollmaleskin01_02.blp |  |
| 10 | gris foncé (#373435) | character/zandalaritroll/male/zandalaritrollmaleskin01_03.blp |  |
| 11 | vert (#434f40) | character/zandalaritroll/male/zandalaritrollmaleskin01_04.blp |  |
| 12 | gris (#5f605b) | character/zandalaritroll/male/zandalaritrollmaleskin01_05.blp |  |
| 13 | vert (#474e43) | character/zandalaritroll/male/zandalaritrollmaleskin02_00.blp |  |
| 14 | bleu (#44494b) | character/zandalaritroll/male/zandalaritrollmaleskin02_01.blp |  |
| 15 | gris (#575352) | character/zandalaritroll/male/zandalaritrollmaleskin02_02.blp |  |
| 16 | gris foncé (#3a3534) | character/zandalaritroll/male/zandalaritrollmaleskin02_03.blp |  |
| 17 | vert (#464f3f) | character/zandalaritroll/male/zandalaritrollmaleskin02_04.blp |  |
| 18 | gris (#605f5a) | character/zandalaritroll/male/zandalaritrollmaleskin02_05.blp |  |
| 19 | vert (#464e44) | character/zandalaritroll/male/zandalaritrollmaleskin03_00.blp |  |
| 20 | bleu (#43494c) | character/zandalaritroll/male/zandalaritrollmaleskin03_01.blp |  |
| 21 | gris (#565353) | character/zandalaritroll/male/zandalaritrollmaleskin03_02.blp |  |
| 22 | gris foncé (#393535) | character/zandalaritroll/male/zandalaritrollmaleskin03_03.blp |  |
| 23 | vert (#455040) | character/zandalaritroll/male/zandalaritrollmaleskin03_04.blp |  |
| 24 | gris (#60605b) | character/zandalaritroll/male/zandalaritrollmaleskin03_05.blp |  |
| 25 | vert (#4b4f41) | character/zandalaritroll/male/zandalaritrollmaleskin04_00.blp |  |
| 26 | bleu (#484a48) | character/zandalaritroll/male/zandalaritrollmaleskin04_01.blp |  |
| 27 | gris (#5a534e) | character/zandalaritroll/male/zandalaritrollmaleskin04_02.blp |  |
| 28 | gris foncé (#3f3833) | character/zandalaritroll/male/zandalaritrollmaleskin04_03.blp |  |
| 29 | vert (#4a503d) | character/zandalaritroll/male/zandalaritrollmaleskin04_04.blp |  |
| 30 | gris (#625f56) | character/zandalaritroll/male/zandalaritrollmaleskin04_05.blp |  |
| 31 | gris foncé (#404d47) | character/zandalaritroll/male/zandalaritrollmaleskin00_00.blp |  |
| 32 | bleu (#3c4750) | character/zandalaritroll/male/zandalaritrollmaleskin00_01.blp |  |
| 33 | gris foncé (#525158) | character/zandalaritroll/male/zandalaritrollmaleskin00_02.blp |  |
| 34 | gris foncé (#323137) | character/zandalaritroll/male/zandalaritrollmaleskin00_03.blp |  |
| 35 | vert (#3f4e43) | character/zandalaritroll/male/zandalaritrollmaleskin00_04.blp |  |
| 36 | gris (#5c5f60) | character/zandalaritroll/male/zandalaritrollmaleskin00_05.blp |  |
| 37 | brun (#635950) | character/zandalaritroll/male/zandalaritrollmaleskin00_06.blp |  |
| 38 | gris foncé (#444e44) | character/zandalaritroll/male/zandalaritrollmaleskin01_00.blp |  |
| 39 | bleu (#41484d) | character/zandalaritroll/male/zandalaritrollmaleskin01_01.blp |  |
| 40 | gris (#555354) | character/zandalaritroll/male/zandalaritrollmaleskin01_02.blp |  |
| 41 | gris foncé (#373435) | character/zandalaritroll/male/zandalaritrollmaleskin01_03.blp |  |
| 42 | vert (#434f40) | character/zandalaritroll/male/zandalaritrollmaleskin01_04.blp |  |
| 43 | gris (#5f605b) | character/zandalaritroll/male/zandalaritrollmaleskin01_05.blp |  |
| 44 | vert (#474e43) | character/zandalaritroll/male/zandalaritrollmaleskin02_00.blp |  |
| 45 | bleu (#44494b) | character/zandalaritroll/male/zandalaritrollmaleskin02_01.blp |  |
| 46 | gris (#575352) | character/zandalaritroll/male/zandalaritrollmaleskin02_02.blp |  |
| 47 | gris foncé (#3a3534) | character/zandalaritroll/male/zandalaritrollmaleskin02_03.blp |  |
| 48 | vert (#464f3f) | character/zandalaritroll/male/zandalaritrollmaleskin02_04.blp |  |
| 49 | gris (#605f5a) | character/zandalaritroll/male/zandalaritrollmaleskin02_05.blp |  |
| 50 | vert (#464e44) | character/zandalaritroll/male/zandalaritrollmaleskin03_00.blp |  |
| 51 | bleu (#43494c) | character/zandalaritroll/male/zandalaritrollmaleskin03_01.blp |  |
| 52 | gris (#565353) | character/zandalaritroll/male/zandalaritrollmaleskin03_02.blp |  |
| 53 | gris foncé (#393535) | character/zandalaritroll/male/zandalaritrollmaleskin03_03.blp |  |
| 54 | vert (#455040) | character/zandalaritroll/male/zandalaritrollmaleskin03_04.blp |  |
| 55 | gris (#60605b) | character/zandalaritroll/male/zandalaritrollmaleskin03_05.blp |  |
| 56 | vert (#4b4f41) | character/zandalaritroll/male/zandalaritrollmaleskin04_00.blp |  |
| 57 | bleu (#484a48) | character/zandalaritroll/male/zandalaritrollmaleskin04_01.blp |  |
| 58 | gris (#5a534e) | character/zandalaritroll/male/zandalaritrollmaleskin04_02.blp |  |
| 59 | gris foncé (#3f3833) | character/zandalaritroll/male/zandalaritrollmaleskin04_03.blp |  |
| 60 | vert (#4a503d) | character/zandalaritroll/male/zandalaritrollmaleskin04_04.blp |  |
| 61 | gris (#625f56) | character/zandalaritroll/male/zandalaritrollmaleskin04_05.blp |  |
| 62 | gris foncé (#404d47) | character/zandalaritroll/male/zandalaritrollmaleskin00_00.blp |  |
| 63 | bleu (#3c4750) | character/zandalaritroll/male/zandalaritrollmaleskin00_01.blp |  |
| 64 | gris foncé (#525158) | character/zandalaritroll/male/zandalaritrollmaleskin00_02.blp |  |
| 65 | gris foncé (#323137) | character/zandalaritroll/male/zandalaritrollmaleskin00_03.blp |  |
| 66 | vert (#3f4e43) | character/zandalaritroll/male/zandalaritrollmaleskin00_04.blp |  |
| 67 | gris (#5c5f60) | character/zandalaritroll/male/zandalaritrollmaleskin00_05.blp |  |
| 68 | brun (#635950) | character/zandalaritroll/male/zandalaritrollmaleskin00_06.blp |  |
| 69 | gris foncé (#444e44) | character/zandalaritroll/male/zandalaritrollmaleskin01_00.blp |  |
| 70 | bleu (#41484d) | character/zandalaritroll/male/zandalaritrollmaleskin01_01.blp |  |
| 71 | gris (#555354) | character/zandalaritroll/male/zandalaritrollmaleskin01_02.blp |  |
| 72 | gris foncé (#373435) | character/zandalaritroll/male/zandalaritrollmaleskin01_03.blp |  |
| 73 | vert (#434f40) | character/zandalaritroll/male/zandalaritrollmaleskin01_04.blp |  |
| 74 | gris (#5f605b) | character/zandalaritroll/male/zandalaritrollmaleskin01_05.blp |  |
| 75 | vert (#474e43) | character/zandalaritroll/male/zandalaritrollmaleskin02_00.blp |  |
| 76 | bleu (#44494b) | character/zandalaritroll/male/zandalaritrollmaleskin02_01.blp |  |
| 77 | gris (#575352) | character/zandalaritroll/male/zandalaritrollmaleskin02_02.blp |  |
| 78 | gris foncé (#3a3534) | character/zandalaritroll/male/zandalaritrollmaleskin02_03.blp |  |
| 79 | vert (#464f3f) | character/zandalaritroll/male/zandalaritrollmaleskin02_04.blp |  |
| 80 | gris (#605f5a) | character/zandalaritroll/male/zandalaritrollmaleskin02_05.blp |  |
| 81 | vert (#464e44) | character/zandalaritroll/male/zandalaritrollmaleskin03_00.blp |  |
| 82 | bleu (#43494c) | character/zandalaritroll/male/zandalaritrollmaleskin03_01.blp |  |
| 83 | gris (#565353) | character/zandalaritroll/male/zandalaritrollmaleskin03_02.blp |  |
| 84 | gris foncé (#393535) | character/zandalaritroll/male/zandalaritrollmaleskin03_03.blp |  |
| 85 | vert (#455040) | character/zandalaritroll/male/zandalaritrollmaleskin03_04.blp |  |
| 86 | gris (#60605b) | character/zandalaritroll/male/zandalaritrollmaleskin03_05.blp |  |
| 87 | vert (#4b4f41) | character/zandalaritroll/male/zandalaritrollmaleskin04_00.blp |  |
| 88 | bleu (#484a48) | character/zandalaritroll/male/zandalaritrollmaleskin04_01.blp |  |
| 89 | gris (#5a534e) | character/zandalaritroll/male/zandalaritrollmaleskin04_02.blp |  |
| 90 | gris foncé (#3f3833) | character/zandalaritroll/male/zandalaritrollmaleskin04_03.blp |  |
| 91 | vert (#4a503d) | character/zandalaritroll/male/zandalaritrollmaleskin04_04.blp |  |
| 92 | gris (#625f56) | character/zandalaritroll/male/zandalaritrollmaleskin04_05.blp |  |
| 93 | gris foncé (#404d47) | character/zandalaritroll/male/zandalaritrollmaleskin00_00.blp |  |
| 94 | bleu (#3c4750) | character/zandalaritroll/male/zandalaritrollmaleskin00_01.blp |  |
| 95 | gris foncé (#525158) | character/zandalaritroll/male/zandalaritrollmaleskin00_02.blp |  |
| 96 | gris foncé (#323137) | character/zandalaritroll/male/zandalaritrollmaleskin00_03.blp |  |
| 97 | vert (#3f4e43) | character/zandalaritroll/male/zandalaritrollmaleskin00_04.blp |  |
| 98 | gris (#5c5f60) | character/zandalaritroll/male/zandalaritrollmaleskin00_05.blp |  |
| 99 | brun (#635950) | character/zandalaritroll/male/zandalaritrollmaleskin00_06.blp |  |
| 100 | gris foncé (#444e44) | character/zandalaritroll/male/zandalaritrollmaleskin01_00.blp |  |
| 101 | bleu (#41484d) | character/zandalaritroll/male/zandalaritrollmaleskin01_01.blp |  |
| 102 | gris (#555354) | character/zandalaritroll/male/zandalaritrollmaleskin01_02.blp |  |
| 103 | gris foncé (#373435) | character/zandalaritroll/male/zandalaritrollmaleskin01_03.blp |  |
| 104 | vert (#434f40) | character/zandalaritroll/male/zandalaritrollmaleskin01_04.blp |  |
| 105 | gris (#5f605b) | character/zandalaritroll/male/zandalaritrollmaleskin01_05.blp |  |
| 106 | vert (#474e43) | character/zandalaritroll/male/zandalaritrollmaleskin02_00.blp |  |
| 107 | bleu (#44494b) | character/zandalaritroll/male/zandalaritrollmaleskin02_01.blp |  |
| 108 | gris (#575352) | character/zandalaritroll/male/zandalaritrollmaleskin02_02.blp |  |
| 109 | gris foncé (#3a3534) | character/zandalaritroll/male/zandalaritrollmaleskin02_03.blp |  |
| 110 | vert (#464f3f) | character/zandalaritroll/male/zandalaritrollmaleskin02_04.blp |  |
| 111 | gris (#605f5a) | character/zandalaritroll/male/zandalaritrollmaleskin02_05.blp |  |
| 112 | vert (#464e44) | character/zandalaritroll/male/zandalaritrollmaleskin03_00.blp |  |
| 113 | bleu (#43494c) | character/zandalaritroll/male/zandalaritrollmaleskin03_01.blp |  |
| 114 | gris (#565353) | character/zandalaritroll/male/zandalaritrollmaleskin03_02.blp |  |
| 115 | gris foncé (#393535) | character/zandalaritroll/male/zandalaritrollmaleskin03_03.blp |  |
| 116 | vert (#455040) | character/zandalaritroll/male/zandalaritrollmaleskin03_04.blp |  |
| 117 | gris (#60605b) | character/zandalaritroll/male/zandalaritrollmaleskin03_05.blp |  |
| 118 | vert (#4b4f41) | character/zandalaritroll/male/zandalaritrollmaleskin04_00.blp |  |
| 119 | bleu (#484a48) | character/zandalaritroll/male/zandalaritrollmaleskin04_01.blp |  |
| 120 | gris (#5a534e) | character/zandalaritroll/male/zandalaritrollmaleskin04_02.blp |  |
| 121 | gris foncé (#3f3833) | character/zandalaritroll/male/zandalaritrollmaleskin04_03.blp |  |
| 122 | vert (#4a503d) | character/zandalaritroll/male/zandalaritrollmaleskin04_04.blp |  |
| 123 | gris (#625f56) | character/zandalaritroll/male/zandalaritrollmaleskin04_05.blp |  |
| 124 | gris foncé (#404d47) | character/zandalaritroll/male/zandalaritrollmaleskin00_00.blp |  |
| 125 | bleu (#3c4750) | character/zandalaritroll/male/zandalaritrollmaleskin00_01.blp |  |
| 126 | gris foncé (#525158) | character/zandalaritroll/male/zandalaritrollmaleskin00_02.blp |  |
| 127 | gris foncé (#323137) | character/zandalaritroll/male/zandalaritrollmaleskin00_03.blp |  |
| 128 | vert (#3f4e43) | character/zandalaritroll/male/zandalaritrollmaleskin00_04.blp |  |
| 129 | gris (#5c5f60) | character/zandalaritroll/male/zandalaritrollmaleskin00_05.blp |  |
| 130 | brun (#635950) | character/zandalaritroll/male/zandalaritrollmaleskin00_06.blp |  |
| 131 | gris foncé (#444e44) | character/zandalaritroll/male/zandalaritrollmaleskin01_00.blp |  |
| 132 | bleu (#41484d) | character/zandalaritroll/male/zandalaritrollmaleskin01_01.blp |  |
| 133 | gris (#555354) | character/zandalaritroll/male/zandalaritrollmaleskin01_02.blp |  |
| 134 | gris foncé (#373435) | character/zandalaritroll/male/zandalaritrollmaleskin01_03.blp |  |
| 135 | vert (#434f40) | character/zandalaritroll/male/zandalaritrollmaleskin01_04.blp |  |
| 136 | gris (#5f605b) | character/zandalaritroll/male/zandalaritrollmaleskin01_05.blp |  |
| 137 | vert (#474e43) | character/zandalaritroll/male/zandalaritrollmaleskin02_00.blp |  |
| 138 | bleu (#44494b) | character/zandalaritroll/male/zandalaritrollmaleskin02_01.blp |  |
| 139 | gris (#575352) | character/zandalaritroll/male/zandalaritrollmaleskin02_02.blp |  |
| 140 | gris foncé (#3a3534) | character/zandalaritroll/male/zandalaritrollmaleskin02_03.blp |  |
| 141 | vert (#464f3f) | character/zandalaritroll/male/zandalaritrollmaleskin02_04.blp |  |
| 142 | gris (#605f5a) | character/zandalaritroll/male/zandalaritrollmaleskin02_05.blp |  |
| 143 | vert (#464e44) | character/zandalaritroll/male/zandalaritrollmaleskin03_00.blp |  |
| 144 | bleu (#43494c) | character/zandalaritroll/male/zandalaritrollmaleskin03_01.blp |  |
| 145 | gris (#565353) | character/zandalaritroll/male/zandalaritrollmaleskin03_02.blp |  |
| 146 | gris foncé (#393535) | character/zandalaritroll/male/zandalaritrollmaleskin03_03.blp |  |
| 147 | vert (#455040) | character/zandalaritroll/male/zandalaritrollmaleskin03_04.blp |  |
| 148 | gris (#60605b) | character/zandalaritroll/male/zandalaritrollmaleskin03_05.blp |  |
| 149 | vert (#4b4f41) | character/zandalaritroll/male/zandalaritrollmaleskin04_00.blp |  |
| 150 | bleu (#484a48) | character/zandalaritroll/male/zandalaritrollmaleskin04_01.blp |  |
| 151 | gris (#5a534e) | character/zandalaritroll/male/zandalaritrollmaleskin04_02.blp |  |
| 152 | gris foncé (#3f3833) | character/zandalaritroll/male/zandalaritrollmaleskin04_03.blp |  |
| 153 | vert (#4a503d) | character/zandalaritroll/male/zandalaritrollmaleskin04_04.blp |  |
| 154 | gris (#625f56) | character/zandalaritroll/male/zandalaritrollmaleskin04_05.blp |  |

### Zandalari Troll - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | turquoise (#3f4e4b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_00.blp |  |
| 1 | bleu (#363b4d) | character/zandalaritroll/female/zandalaritrollfemaleskin00_01.blp |  |
| 2 | gris (#4e4d5b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_02.blp |  |
| 3 | gris foncé (#2f3138) | character/zandalaritroll/female/zandalaritrollfemaleskin00_03.blp |  |
| 4 | vert (#354539) | character/zandalaritroll/female/zandalaritrollfemaleskin00_04.blp |  |
| 5 | gris (#5d6062) | character/zandalaritroll/female/zandalaritrollfemaleskin00_05.blp |  |
| 6 | brun (#60574e) | character/zandalaritroll/female/zandalaritrollfemaleskin00_06.blp |  |
| 7 | turquoise (#434f49) | character/zandalaritroll/female/zandalaritrollfemaleskin01_00.blp |  |
| 8 | bleu (#3a3d4a) | character/zandalaritroll/female/zandalaritrollfemaleskin01_01.blp |  |
| 9 | violet (#514e57) | character/zandalaritroll/female/zandalaritrollfemaleskin01_02.blp |  |
| 10 | gris foncé (#343336) | character/zandalaritroll/female/zandalaritrollfemaleskin01_03.blp |  |
| 11 | vert (#384637) | character/zandalaritroll/female/zandalaritrollfemaleskin01_04.blp |  |
| 12 | gris (#5f605e) | character/zandalaritroll/female/zandalaritrollfemaleskin01_05.blp |  |
| 13 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin02_00.blp |  |
| 14 | bleu (#3d3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin02_01.blp |  |
| 15 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin02_02.blp |  |
| 16 | gris foncé (#373436) | character/zandalaritroll/female/zandalaritrollfemaleskin02_03.blp |  |
| 17 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin02_04.blp |  |
| 18 | gris (#61605c) | character/zandalaritroll/female/zandalaritrollfemaleskin02_05.blp |  |
| 19 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin03_00.blp |  |
| 20 | bleu (#3c3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin03_01.blp |  |
| 21 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin03_02.blp |  |
| 22 | gris foncé (#363436) | character/zandalaritroll/female/zandalaritrollfemaleskin03_03.blp |  |
| 23 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin03_04.blp |  |
| 24 | gris (#60605d) | character/zandalaritroll/female/zandalaritrollfemaleskin03_05.blp |  |
| 25 | vert (#495045) | character/zandalaritroll/female/zandalaritrollfemaleskin04_00.blp |  |
| 26 | bleu (#414047) | character/zandalaritroll/female/zandalaritrollfemaleskin04_01.blp |  |
| 27 | violet (#565053) | character/zandalaritroll/female/zandalaritrollfemaleskin04_02.blp |  |
| 28 | olive (#3b3734) | character/zandalaritroll/female/zandalaritrollfemaleskin04_03.blp |  |
| 29 | vert (#404936) | character/zandalaritroll/female/zandalaritrollfemaleskin04_04.blp |  |
| 30 | gris (#636059) | character/zandalaritroll/female/zandalaritrollfemaleskin04_05.blp |  |
| 31 | turquoise (#3f4e4b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_00.blp |  |
| 32 | bleu (#363b4d) | character/zandalaritroll/female/zandalaritrollfemaleskin00_01.blp |  |
| 33 | gris (#4e4d5b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_02.blp |  |
| 34 | gris foncé (#2f3138) | character/zandalaritroll/female/zandalaritrollfemaleskin00_03.blp |  |
| 35 | vert (#354539) | character/zandalaritroll/female/zandalaritrollfemaleskin00_04.blp |  |
| 36 | gris (#5d6062) | character/zandalaritroll/female/zandalaritrollfemaleskin00_05.blp |  |
| 37 | brun (#60574e) | character/zandalaritroll/female/zandalaritrollfemaleskin00_06.blp |  |
| 38 | turquoise (#434f49) | character/zandalaritroll/female/zandalaritrollfemaleskin01_00.blp |  |
| 39 | bleu (#3a3d4a) | character/zandalaritroll/female/zandalaritrollfemaleskin01_01.blp |  |
| 40 | violet (#514e57) | character/zandalaritroll/female/zandalaritrollfemaleskin01_02.blp |  |
| 41 | gris foncé (#343336) | character/zandalaritroll/female/zandalaritrollfemaleskin01_03.blp |  |
| 42 | vert (#384637) | character/zandalaritroll/female/zandalaritrollfemaleskin01_04.blp |  |
| 43 | gris (#5f605e) | character/zandalaritroll/female/zandalaritrollfemaleskin01_05.blp |  |
| 44 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin02_00.blp |  |
| 45 | bleu (#3d3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin02_01.blp |  |
| 46 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin02_02.blp |  |
| 47 | gris foncé (#373436) | character/zandalaritroll/female/zandalaritrollfemaleskin02_03.blp |  |
| 48 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin02_04.blp |  |
| 49 | gris (#61605c) | character/zandalaritroll/female/zandalaritrollfemaleskin02_05.blp |  |
| 50 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin03_00.blp |  |
| 51 | bleu (#3c3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin03_01.blp |  |
| 52 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin03_02.blp |  |
| 53 | gris foncé (#363436) | character/zandalaritroll/female/zandalaritrollfemaleskin03_03.blp |  |
| 54 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin03_04.blp |  |
| 55 | gris (#60605d) | character/zandalaritroll/female/zandalaritrollfemaleskin03_05.blp |  |
| 56 | vert (#495045) | character/zandalaritroll/female/zandalaritrollfemaleskin04_00.blp |  |
| 57 | bleu (#414047) | character/zandalaritroll/female/zandalaritrollfemaleskin04_01.blp |  |
| 58 | violet (#565053) | character/zandalaritroll/female/zandalaritrollfemaleskin04_02.blp |  |
| 59 | olive (#3b3734) | character/zandalaritroll/female/zandalaritrollfemaleskin04_03.blp |  |
| 60 | vert (#404936) | character/zandalaritroll/female/zandalaritrollfemaleskin04_04.blp |  |
| 61 | gris (#636059) | character/zandalaritroll/female/zandalaritrollfemaleskin04_05.blp |  |
| 62 | turquoise (#3f4e4b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_00.blp |  |
| 63 | bleu (#363b4d) | character/zandalaritroll/female/zandalaritrollfemaleskin00_01.blp |  |
| 64 | gris (#4e4d5b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_02.blp |  |
| 65 | gris foncé (#2f3138) | character/zandalaritroll/female/zandalaritrollfemaleskin00_03.blp |  |
| 66 | vert (#354539) | character/zandalaritroll/female/zandalaritrollfemaleskin00_04.blp |  |
| 67 | gris (#5d6062) | character/zandalaritroll/female/zandalaritrollfemaleskin00_05.blp |  |
| 68 | brun (#60574e) | character/zandalaritroll/female/zandalaritrollfemaleskin00_06.blp |  |
| 69 | turquoise (#434f49) | character/zandalaritroll/female/zandalaritrollfemaleskin01_00.blp |  |
| 70 | bleu (#3a3d4a) | character/zandalaritroll/female/zandalaritrollfemaleskin01_01.blp |  |
| 71 | violet (#514e57) | character/zandalaritroll/female/zandalaritrollfemaleskin01_02.blp |  |
| 72 | gris foncé (#343336) | character/zandalaritroll/female/zandalaritrollfemaleskin01_03.blp |  |
| 73 | vert (#384637) | character/zandalaritroll/female/zandalaritrollfemaleskin01_04.blp |  |
| 74 | gris (#5f605e) | character/zandalaritroll/female/zandalaritrollfemaleskin01_05.blp |  |
| 75 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin02_00.blp |  |
| 76 | bleu (#3d3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin02_01.blp |  |
| 77 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin02_02.blp |  |
| 78 | gris foncé (#373436) | character/zandalaritroll/female/zandalaritrollfemaleskin02_03.blp |  |
| 79 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin02_04.blp |  |
| 80 | gris (#61605c) | character/zandalaritroll/female/zandalaritrollfemaleskin02_05.blp |  |
| 81 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin03_00.blp |  |
| 82 | bleu (#3c3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin03_01.blp |  |
| 83 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin03_02.blp |  |
| 84 | gris foncé (#363436) | character/zandalaritroll/female/zandalaritrollfemaleskin03_03.blp |  |
| 85 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin03_04.blp |  |
| 86 | gris (#60605d) | character/zandalaritroll/female/zandalaritrollfemaleskin03_05.blp |  |
| 87 | vert (#495045) | character/zandalaritroll/female/zandalaritrollfemaleskin04_00.blp |  |
| 88 | bleu (#414047) | character/zandalaritroll/female/zandalaritrollfemaleskin04_01.blp |  |
| 89 | violet (#565053) | character/zandalaritroll/female/zandalaritrollfemaleskin04_02.blp |  |
| 90 | olive (#3b3734) | character/zandalaritroll/female/zandalaritrollfemaleskin04_03.blp |  |
| 91 | vert (#404936) | character/zandalaritroll/female/zandalaritrollfemaleskin04_04.blp |  |
| 92 | gris (#636059) | character/zandalaritroll/female/zandalaritrollfemaleskin04_05.blp |  |
| 93 | turquoise (#3f4e4b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_00.blp |  |
| 94 | bleu (#363b4d) | character/zandalaritroll/female/zandalaritrollfemaleskin00_01.blp |  |
| 95 | gris (#4e4d5b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_02.blp |  |
| 96 | gris foncé (#2f3138) | character/zandalaritroll/female/zandalaritrollfemaleskin00_03.blp |  |
| 97 | vert (#354539) | character/zandalaritroll/female/zandalaritrollfemaleskin00_04.blp |  |
| 98 | gris (#5d6062) | character/zandalaritroll/female/zandalaritrollfemaleskin00_05.blp |  |
| 99 | brun (#60574e) | character/zandalaritroll/female/zandalaritrollfemaleskin00_06.blp |  |
| 100 | turquoise (#434f49) | character/zandalaritroll/female/zandalaritrollfemaleskin01_00.blp |  |
| 101 | bleu (#3a3d4a) | character/zandalaritroll/female/zandalaritrollfemaleskin01_01.blp |  |
| 102 | violet (#514e57) | character/zandalaritroll/female/zandalaritrollfemaleskin01_02.blp |  |
| 103 | gris foncé (#343336) | character/zandalaritroll/female/zandalaritrollfemaleskin01_03.blp |  |
| 104 | vert (#384637) | character/zandalaritroll/female/zandalaritrollfemaleskin01_04.blp |  |
| 105 | gris (#5f605e) | character/zandalaritroll/female/zandalaritrollfemaleskin01_05.blp |  |
| 106 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin02_00.blp |  |
| 107 | bleu (#3d3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin02_01.blp |  |
| 108 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin02_02.blp |  |
| 109 | gris foncé (#373436) | character/zandalaritroll/female/zandalaritrollfemaleskin02_03.blp |  |
| 110 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin02_04.blp |  |
| 111 | gris (#61605c) | character/zandalaritroll/female/zandalaritrollfemaleskin02_05.blp |  |
| 112 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin03_00.blp |  |
| 113 | bleu (#3c3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin03_01.blp |  |
| 114 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin03_02.blp |  |
| 115 | gris foncé (#363436) | character/zandalaritroll/female/zandalaritrollfemaleskin03_03.blp |  |
| 116 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin03_04.blp |  |
| 117 | gris (#60605d) | character/zandalaritroll/female/zandalaritrollfemaleskin03_05.blp |  |
| 118 | vert (#495045) | character/zandalaritroll/female/zandalaritrollfemaleskin04_00.blp |  |
| 119 | bleu (#414047) | character/zandalaritroll/female/zandalaritrollfemaleskin04_01.blp |  |
| 120 | violet (#565053) | character/zandalaritroll/female/zandalaritrollfemaleskin04_02.blp |  |
| 121 | olive (#3b3734) | character/zandalaritroll/female/zandalaritrollfemaleskin04_03.blp |  |
| 122 | vert (#404936) | character/zandalaritroll/female/zandalaritrollfemaleskin04_04.blp |  |
| 123 | gris (#636059) | character/zandalaritroll/female/zandalaritrollfemaleskin04_05.blp |  |
| 124 | turquoise (#3f4e4b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_00.blp |  |
| 125 | bleu (#363b4d) | character/zandalaritroll/female/zandalaritrollfemaleskin00_01.blp |  |
| 126 | gris (#4e4d5b) | character/zandalaritroll/female/zandalaritrollfemaleskin00_02.blp |  |
| 127 | gris foncé (#2f3138) | character/zandalaritroll/female/zandalaritrollfemaleskin00_03.blp |  |
| 128 | vert (#354539) | character/zandalaritroll/female/zandalaritrollfemaleskin00_04.blp |  |
| 129 | gris (#5d6062) | character/zandalaritroll/female/zandalaritrollfemaleskin00_05.blp |  |
| 130 | brun (#60574e) | character/zandalaritroll/female/zandalaritrollfemaleskin00_06.blp |  |
| 131 | turquoise (#434f49) | character/zandalaritroll/female/zandalaritrollfemaleskin01_00.blp |  |
| 132 | bleu (#3a3d4a) | character/zandalaritroll/female/zandalaritrollfemaleskin01_01.blp |  |
| 133 | violet (#514e57) | character/zandalaritroll/female/zandalaritrollfemaleskin01_02.blp |  |
| 134 | gris foncé (#343336) | character/zandalaritroll/female/zandalaritrollfemaleskin01_03.blp |  |
| 135 | vert (#384637) | character/zandalaritroll/female/zandalaritrollfemaleskin01_04.blp |  |
| 136 | gris (#5f605e) | character/zandalaritroll/female/zandalaritrollfemaleskin01_05.blp |  |
| 137 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin02_00.blp |  |
| 138 | bleu (#3d3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin02_01.blp |  |
| 139 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin02_02.blp |  |
| 140 | gris foncé (#373436) | character/zandalaritroll/female/zandalaritrollfemaleskin02_03.blp |  |
| 141 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin02_04.blp |  |
| 142 | gris (#61605c) | character/zandalaritroll/female/zandalaritrollfemaleskin02_05.blp |  |
| 143 | turquoise (#455048) | character/zandalaritroll/female/zandalaritrollfemaleskin03_00.blp |  |
| 144 | bleu (#3c3e4a) | character/zandalaritroll/female/zandalaritrollfemaleskin03_01.blp |  |
| 145 | violet (#534f56) | character/zandalaritroll/female/zandalaritrollfemaleskin03_02.blp |  |
| 146 | gris foncé (#363436) | character/zandalaritroll/female/zandalaritrollfemaleskin03_03.blp |  |
| 147 | vert (#3b4737) | character/zandalaritroll/female/zandalaritrollfemaleskin03_04.blp |  |
| 148 | gris (#60605d) | character/zandalaritroll/female/zandalaritrollfemaleskin03_05.blp |  |
| 149 | vert (#495045) | character/zandalaritroll/female/zandalaritrollfemaleskin04_00.blp |  |
| 150 | bleu (#414047) | character/zandalaritroll/female/zandalaritrollfemaleskin04_01.blp |  |
| 151 | violet (#565053) | character/zandalaritroll/female/zandalaritrollfemaleskin04_02.blp |  |
| 152 | olive (#3b3734) | character/zandalaritroll/female/zandalaritrollfemaleskin04_03.blp |  |
| 153 | vert (#404936) | character/zandalaritroll/female/zandalaritrollfemaleskin04_04.blp |  |
| 154 | gris (#636059) | character/zandalaritroll/female/zandalaritrollfemaleskin04_05.blp |  |

### Zandalari Troll - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | character/zandalaritroll/male/zandalaritrollmalefacelower00_00.blp |  |
| 1 | visage | character/zandalaritroll/male/zandalaritrollmalefacelower01_00.blp |  |
| 2 | visage | character/zandalaritroll/male/zandalaritrollmalefacelower02_00.blp |  |
| 3 | visage | character/zandalaritroll/male/zandalaritrollmalefacelower03_00.blp |  |
| 4 | visage | character/zandalaritroll/male/zandalaritrollmalefacelower04_00.blp |  |
| 5 | visage | character/zandalaritroll/male/zandalaritrollmalefacelower05_00.blp |  |

### Zandalari Troll - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | character/zandalaritroll/female/zandalaritrollfemalefacelower00_00.blp |  |
| 1 | visage | character/zandalaritroll/female/zandalaritrollfemalefacelower01_00.blp |  |
| 2 | visage | character/zandalaritroll/female/zandalaritrollfemalefacelower02_00.blp |  |
| 3 | visage | character/zandalaritroll/female/zandalaritrollfemalefacelower03_00.blp |  |
| 4 | visage | character/zandalaritroll/female/zandalaritrollfemalefacelower04_00.blp |  |
| 5 | visage | character/zandalaritroll/female/zandalaritrollfemalefacelower05_00.blp |  |

### Zandalari Troll - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |

### Zandalari Troll - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |

### Zandalari Troll - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rouge (#5b232e) | character/zandalaritroll/male/zandalaritrollmalehair00_00.blp |  |
| 1 | rouge (#491317) | character/zandalaritroll/male/zandalaritrollmalehair00_01.blp |  |
| 2 | rouge foncé (#341a15) | character/zandalaritroll/male/zandalaritrollmalehair00_02.blp |  |
| 3 | brun (#4d3227) | character/zandalaritroll/male/zandalaritrollmalehair00_03.blp |  |
| 4 | orange (#68270d) | character/zandalaritroll/male/zandalaritrollmalehair00_04.blp |  |
| 5 | brun (#644a30) | character/zandalaritroll/male/zandalaritrollmalehair00_05.blp |  |
| 6 | olive (#423718) | character/zandalaritroll/male/zandalaritrollmalehair00_06.blp |  |
| 7 | turquoise (#1d433c) | character/zandalaritroll/male/zandalaritrollmalehair00_07.blp |  |
| 8 | bleu (#4d555c) | character/zandalaritroll/male/zandalaritrollmalehair00_08.blp |  |
| 9 | bleu (#283339) | character/zandalaritroll/male/zandalaritrollmalehair00_09.blp |  |
| 10 | bleu (#40396a) | character/zandalaritroll/male/zandalaritrollmalehair00_10.blp |  |
| 11 | violet (#41254b) | character/zandalaritroll/male/zandalaritrollmalehair00_11.blp |  |
| 12 | rose (#5e2146) | character/zandalaritroll/male/zandalaritrollmalehair00_12.blp |  |
| 13 | bleu (#66686c) | character/zandalaritroll/male/zandalaritrollmalehair00_13.blp |  |
| 14 | bleu (#414048) | character/zandalaritroll/male/zandalaritrollmalehair00_14.blp |  |
| 15 | bleu foncé (#212126) | character/zandalaritroll/male/zandalaritrollmalehair00_15.blp |  |

### Zandalari Troll - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rose (#571f29) | character/zandalaritroll/female/zandalaritrollfemalehair00_00.blp |  |
| 1 | rouge (#521918) | character/zandalaritroll/female/zandalaritrollfemalehair00_01.blp |  |
| 2 | orange foncé (#3c2016) | character/zandalaritroll/female/zandalaritrollfemalehair00_02.blp |  |
| 3 | brun (#544128) | character/zandalaritroll/female/zandalaritrollfemalehair00_03.blp |  |
| 4 | orange (#6e2f0e) | character/zandalaritroll/female/zandalaritrollfemalehair00_04.blp |  |
| 5 | brun (#6a4e30) | character/zandalaritroll/female/zandalaritrollfemalehair00_05.blp |  |
| 6 | olive (#4a421c) | character/zandalaritroll/female/zandalaritrollfemalehair00_06.blp |  |
| 7 | turquoise (#264739) | character/zandalaritroll/female/zandalaritrollfemalehair00_07.blp |  |
| 8 | bleu (#52585a) | character/zandalaritroll/female/zandalaritrollfemalehair00_08.blp |  |
| 9 | turquoise (#323f3d) | character/zandalaritroll/female/zandalaritrollfemalehair00_09.blp |  |
| 10 | bleu (#463f67) | character/zandalaritroll/female/zandalaritrollfemalehair00_10.blp |  |
| 11 | violet (#492b4a) | character/zandalaritroll/female/zandalaritrollfemalehair00_11.blp |  |
| 12 | rose (#652644) | character/zandalaritroll/female/zandalaritrollfemalehair00_12.blp |  |
| 13 | orange (#706e6f) | character/zandalaritroll/female/zandalaritrollfemalehair00_13.blp |  |
| 14 | bleu (#494547) | character/zandalaritroll/female/zandalaritrollfemalehair00_14.blp |  |
| 15 | turquoise (#2e2f2b) | character/zandalaritroll/female/zandalaritrollfemalehair00_15.blp |  |

### Zandalari Troll - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 201, géoset 301 |  |
| 1 | variante | géoset 202, géoset 301 |  |
| 2 | variante | géoset 203, géoset 301 |  |
| 3 | variante | géoset 201, géoset 302 |  |
| 4 | variante | géoset 202, géoset 302 |  |
| 5 | variante | géoset 203, géoset 302 |  |
| 6 | variante | géoset 201, géoset 303 |  |
| 7 | variante | géoset 202, géoset 303 |  |
| 8 | variante | géoset 203, géoset 303 |  |
| 9 | variante | géoset 201, géoset 304 |  |
| 10 | variante | géoset 202, géoset 304 |  |
| 11 | variante | géoset 203, géoset 304 |  |
| 12 | variante | géoset 201, géoset 305 |  |
| 13 | variante | géoset 202, géoset 305 |  |
| 14 | variante | géoset 203, géoset 305 |  |
| 15 | variante | géoset 201, géoset 306 |  |
| 16 | variante | géoset 202, géoset 306 |  |
| 17 | variante | géoset 203, géoset 306 |  |
| 18 | variante | géoset 201, géoset 307 |  |
| 19 | variante | géoset 202, géoset 307 |  |
| 20 | variante | géoset 203, géoset 307 |  |
| 21 | variante | géoset 101, géoset 201, géoset 301 |  |
| 22 | variante | géoset 101, géoset 202, géoset 301 |  |
| 23 | variante | géoset 101, géoset 203, géoset 301 |  |
| 24 | variante | géoset 101, géoset 201, géoset 302 |  |
| 25 | variante | géoset 101, géoset 202, géoset 302 |  |
| 26 | variante | géoset 101, géoset 203, géoset 302 |  |
| 27 | variante | géoset 101, géoset 201, géoset 303 |  |
| 28 | variante | géoset 101, géoset 202, géoset 303 |  |
| 29 | variante | géoset 101, géoset 203, géoset 303 |  |
| 30 | variante | géoset 101, géoset 201, géoset 304 |  |
| 31 | variante | géoset 101, géoset 202, géoset 304 |  |
| 32 | variante | géoset 101, géoset 203, géoset 304 |  |
| 33 | variante | géoset 101, géoset 201, géoset 305 |  |
| 34 | variante | géoset 101, géoset 202, géoset 305 |  |
| 35 | variante | géoset 101, géoset 203, géoset 305 |  |
| 36 | variante | géoset 101, géoset 201, géoset 306 |  |
| 37 | variante | géoset 101, géoset 202, géoset 306 |  |
| 38 | variante | géoset 101, géoset 203, géoset 306 |  |
| 39 | variante | géoset 101, géoset 201, géoset 307 |  |
| 40 | variante | géoset 101, géoset 202, géoset 307 |  |
| 41 | variante | géoset 101, géoset 203, géoset 307 |  |
| 42 | variante | géoset 102, géoset 201, géoset 301 |  |
| 43 | variante | géoset 102, géoset 202, géoset 301 |  |
| 44 | variante | géoset 102, géoset 203, géoset 301 |  |
| 45 | variante | géoset 102, géoset 201, géoset 302 |  |
| 46 | variante | géoset 102, géoset 202, géoset 302 |  |
| 47 | variante | géoset 102, géoset 203, géoset 302 |  |
| 48 | variante | géoset 102, géoset 201, géoset 303 |  |
| 49 | variante | géoset 102, géoset 202, géoset 303 |  |
| 50 | variante | géoset 102, géoset 203, géoset 303 |  |
| 51 | variante | géoset 102, géoset 201, géoset 304 |  |
| 52 | variante | géoset 102, géoset 202, géoset 304 |  |
| 53 | variante | géoset 102, géoset 203, géoset 304 |  |
| 54 | variante | géoset 102, géoset 201, géoset 305 |  |
| 55 | variante | géoset 102, géoset 202, géoset 305 |  |
| 56 | variante | géoset 102, géoset 203, géoset 305 |  |
| 57 | variante | géoset 102, géoset 201, géoset 306 |  |
| 58 | variante | géoset 102, géoset 202, géoset 306 |  |
| 59 | variante | géoset 102, géoset 203, géoset 306 |  |
| 60 | variante | géoset 102, géoset 201, géoset 307 |  |
| 61 | variante | géoset 102, géoset 202, géoset 307 |  |
| 62 | variante | géoset 102, géoset 203, géoset 307 |  |
| 63 | variante | géoset 103, géoset 201, géoset 301 |  |
| 64 | variante | géoset 103, géoset 202, géoset 301 |  |
| 65 | variante | géoset 103, géoset 203, géoset 301 |  |
| 66 | variante | géoset 103, géoset 201, géoset 302 |  |
| 67 | variante | géoset 103, géoset 202, géoset 302 |  |
| 68 | variante | géoset 103, géoset 203, géoset 302 |  |
| 69 | variante | géoset 103, géoset 201, géoset 303 |  |
| 70 | variante | géoset 103, géoset 202, géoset 303 |  |
| 71 | variante | géoset 103, géoset 203, géoset 303 |  |
| 72 | variante | géoset 103, géoset 201, géoset 304 |  |
| 73 | variante | géoset 103, géoset 202, géoset 304 |  |
| 74 | variante | géoset 103, géoset 203, géoset 304 |  |
| 75 | variante | géoset 103, géoset 201, géoset 305 |  |
| 76 | variante | géoset 103, géoset 202, géoset 305 |  |
| 77 | variante | géoset 103, géoset 203, géoset 305 |  |
| 78 | variante | géoset 103, géoset 201, géoset 306 |  |
| 79 | variante | géoset 103, géoset 202, géoset 306 |  |
| 80 | variante | géoset 103, géoset 203, géoset 306 |  |
| 81 | variante | géoset 103, géoset 201, géoset 307 |  |
| 82 | variante | géoset 103, géoset 202, géoset 307 |  |
| 83 | variante | géoset 103, géoset 203, géoset 307 |  |
| 84 | variante | géoset 104, géoset 201, géoset 301 |  |
| 85 | variante | géoset 104, géoset 202, géoset 301 |  |
| 86 | variante | géoset 104, géoset 203, géoset 301 |  |
| 87 | variante | géoset 104, géoset 201, géoset 302 |  |
| 88 | variante | géoset 104, géoset 202, géoset 302 |  |
| 89 | variante | géoset 104, géoset 203, géoset 302 |  |
| 90 | variante | géoset 104, géoset 201, géoset 303 |  |
| 91 | variante | géoset 104, géoset 202, géoset 303 |  |
| 92 | variante | géoset 104, géoset 203, géoset 303 |  |
| 93 | variante | géoset 104, géoset 201, géoset 304 |  |
| 94 | variante | géoset 104, géoset 202, géoset 304 |  |
| 95 | variante | géoset 104, géoset 203, géoset 304 |  |
| 96 | variante | géoset 104, géoset 201, géoset 305 |  |
| 97 | variante | géoset 104, géoset 202, géoset 305 |  |
| 98 | variante | géoset 104, géoset 203, géoset 305 |  |
| 99 | variante | géoset 104, géoset 201, géoset 306 |  |
| 100 | variante | géoset 104, géoset 202, géoset 306 |  |
| 101 | variante | géoset 104, géoset 203, géoset 306 |  |
| 102 | variante | géoset 104, géoset 201, géoset 307 |  |
| 103 | variante | géoset 104, géoset 202, géoset 307 |  |
| 104 | variante | géoset 104, géoset 203, géoset 307 |  |
| 105 | variante | géoset 105, géoset 201, géoset 301 |  |
| 106 | variante | géoset 105, géoset 202, géoset 301 |  |
| 107 | variante | géoset 105, géoset 203, géoset 301 |  |
| 108 | variante | géoset 105, géoset 201, géoset 302 |  |
| 109 | variante | géoset 105, géoset 202, géoset 302 |  |
| 110 | variante | géoset 105, géoset 203, géoset 302 |  |
| 111 | variante | géoset 105, géoset 201, géoset 303 |  |
| 112 | variante | géoset 105, géoset 202, géoset 303 |  |
| 113 | variante | géoset 105, géoset 203, géoset 303 |  |
| 114 | variante | géoset 105, géoset 201, géoset 304 |  |
| 115 | variante | géoset 105, géoset 202, géoset 304 |  |
| 116 | variante | géoset 105, géoset 203, géoset 304 |  |
| 117 | variante | géoset 105, géoset 201, géoset 305 |  |
| 118 | variante | géoset 105, géoset 202, géoset 305 |  |
| 119 | variante | géoset 105, géoset 203, géoset 305 |  |
| 120 | variante | géoset 105, géoset 201, géoset 306 |  |
| 121 | variante | géoset 105, géoset 202, géoset 306 |  |
| 122 | variante | géoset 105, géoset 203, géoset 306 |  |
| 123 | variante | géoset 105, géoset 201, géoset 307 |  |
| 124 | variante | géoset 105, géoset 202, géoset 307 |  |
| 125 | variante | géoset 105, géoset 203, géoset 307 |  |

### Zandalari Troll - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 1 | variante | géoset 201, géoset 301 |  |
| 2 | variante | géoset 202, géoset 301 |  |
| 3 | variante | géoset 203, géoset 301 |  |
| 4 | variante | géoset 204, géoset 301 |  |
| 5 | variante | géoset 205, géoset 301 |  |
| 6 | variante | géoset 206, géoset 301 |  |
| 7 | variante | géoset 207, géoset 301 |  |
| 8 | variante | géoset 201, géoset 302 |  |
| 9 | variante | géoset 202, géoset 302 |  |
| 10 | variante | géoset 203, géoset 302 |  |
| 11 | variante | géoset 204, géoset 302 |  |
| 12 | variante | géoset 205, géoset 302 |  |
| 13 | variante | géoset 206, géoset 302 |  |
| 14 | variante | géoset 207, géoset 302 |  |
| 15 | variante | géoset 201, géoset 303 |  |
| 16 | variante | géoset 202, géoset 303 |  |
| 17 | variante | géoset 203, géoset 303 |  |
| 18 | variante | géoset 204, géoset 303 |  |
| 19 | variante | géoset 205, géoset 303 |  |
| 20 | variante | géoset 206, géoset 303 |  |
| 21 | variante | géoset 207, géoset 303 |  |
| 22 | variante | géoset 101, géoset 201, géoset 301 |  |
| 23 | variante | géoset 101, géoset 202, géoset 301 |  |
| 24 | variante | géoset 101, géoset 203, géoset 301 |  |
| 25 | variante | géoset 101, géoset 204, géoset 301 |  |
| 26 | variante | géoset 101, géoset 205, géoset 301 |  |
| 27 | variante | géoset 101, géoset 206, géoset 301 |  |
| 28 | variante | géoset 101, géoset 207, géoset 301 |  |
| 29 | variante | géoset 101, géoset 201, géoset 302 |  |
| 30 | variante | géoset 101, géoset 202, géoset 302 |  |
| 31 | variante | géoset 101, géoset 203, géoset 302 |  |
| 32 | variante | géoset 101, géoset 204, géoset 302 |  |
| 33 | variante | géoset 101, géoset 205, géoset 302 |  |
| 34 | variante | géoset 101, géoset 206, géoset 302 |  |
| 35 | variante | géoset 101, géoset 207, géoset 302 |  |
| 36 | variante | géoset 101, géoset 201, géoset 303 |  |
| 37 | variante | géoset 101, géoset 202, géoset 303 |  |
| 38 | variante | géoset 101, géoset 203, géoset 303 |  |
| 39 | variante | géoset 101, géoset 204, géoset 303 |  |
| 40 | variante | géoset 101, géoset 205, géoset 303 |  |
| 41 | variante | géoset 101, géoset 206, géoset 303 |  |
| 42 | variante | géoset 101, géoset 207, géoset 303 |  |
| 43 | variante | géoset 102, géoset 201, géoset 301 |  |
| 44 | variante | géoset 102, géoset 202, géoset 301 |  |
| 45 | variante | géoset 102, géoset 203, géoset 301 |  |
| 46 | variante | géoset 102, géoset 204, géoset 301 |  |
| 47 | variante | géoset 102, géoset 205, géoset 301 |  |
| 48 | variante | géoset 102, géoset 206, géoset 301 |  |
| 49 | variante | géoset 102, géoset 207, géoset 301 |  |
| 50 | variante | géoset 102, géoset 201, géoset 302 |  |
| 51 | variante | géoset 102, géoset 202, géoset 302 |  |
| 52 | variante | géoset 102, géoset 203, géoset 302 |  |
| 53 | variante | géoset 102, géoset 204, géoset 302 |  |
| 54 | variante | géoset 102, géoset 205, géoset 302 |  |
| 55 | variante | géoset 102, géoset 206, géoset 302 |  |
| 56 | variante | géoset 102, géoset 207, géoset 302 |  |
| 57 | variante | géoset 102, géoset 201, géoset 303 |  |
| 58 | variante | géoset 102, géoset 202, géoset 303 |  |
| 59 | variante | géoset 102, géoset 203, géoset 303 |  |
| 60 | variante | géoset 102, géoset 204, géoset 303 |  |
| 61 | variante | géoset 102, géoset 205, géoset 303 |  |
| 62 | variante | géoset 102, géoset 206, géoset 303 |  |
| 63 | variante | géoset 102, géoset 207, géoset 303 |  |
| 64 | variante | géoset 103, géoset 201, géoset 301 |  |
| 65 | variante | géoset 103, géoset 202, géoset 301 |  |
| 66 | variante | géoset 103, géoset 203, géoset 301 |  |
| 67 | variante | géoset 103, géoset 204, géoset 301 |  |
| 68 | variante | géoset 103, géoset 205, géoset 301 |  |
| 69 | variante | géoset 103, géoset 206, géoset 301 |  |
| 70 | variante | géoset 103, géoset 207, géoset 301 |  |
| 71 | variante | géoset 103, géoset 201, géoset 302 |  |
| 72 | variante | géoset 103, géoset 202, géoset 302 |  |
| 73 | variante | géoset 103, géoset 203, géoset 302 |  |
| 74 | variante | géoset 103, géoset 204, géoset 302 |  |
| 75 | variante | géoset 103, géoset 205, géoset 302 |  |
| 76 | variante | géoset 103, géoset 206, géoset 302 |  |
| 77 | variante | géoset 103, géoset 207, géoset 302 |  |
| 78 | variante | géoset 103, géoset 201, géoset 303 |  |
| 79 | variante | géoset 103, géoset 202, géoset 303 |  |
| 80 | variante | géoset 103, géoset 203, géoset 303 |  |
| 81 | variante | géoset 103, géoset 204, géoset 303 |  |
| 82 | variante | géoset 103, géoset 205, géoset 303 |  |
| 83 | variante | géoset 103, géoset 206, géoset 303 |  |
| 84 | variante | géoset 103, géoset 207, géoset 303 |  |
| 85 | variante | géoset 104, géoset 201, géoset 301 |  |
| 86 | variante | géoset 104, géoset 202, géoset 301 |  |
| 87 | variante | géoset 104, géoset 203, géoset 301 |  |
| 88 | variante | géoset 104, géoset 204, géoset 301 |  |
| 89 | variante | géoset 104, géoset 205, géoset 301 |  |
| 90 | variante | géoset 104, géoset 206, géoset 301 |  |
| 91 | variante | géoset 104, géoset 207, géoset 301 |  |
| 92 | variante | géoset 104, géoset 201, géoset 302 |  |
| 93 | variante | géoset 104, géoset 202, géoset 302 |  |
| 94 | variante | géoset 104, géoset 203, géoset 302 |  |
| 95 | variante | géoset 104, géoset 204, géoset 302 |  |
| 96 | variante | géoset 104, géoset 205, géoset 302 |  |
| 97 | variante | géoset 104, géoset 206, géoset 302 |  |
| 98 | variante | géoset 104, géoset 207, géoset 302 |  |
| 99 | variante | géoset 104, géoset 201, géoset 303 |  |
| 100 | variante | géoset 104, géoset 202, géoset 303 |  |
| 101 | variante | géoset 104, géoset 203, géoset 303 |  |
| 102 | variante | géoset 104, géoset 204, géoset 303 |  |
| 103 | variante | géoset 104, géoset 205, géoset 303 |  |
| 104 | variante | géoset 104, géoset 206, géoset 303 |  |
| 105 | variante | géoset 104, géoset 207, géoset 303 |  |
| 106 | variante | géoset 105, géoset 201, géoset 301 |  |
| 107 | variante | géoset 105, géoset 202, géoset 301 |  |
| 108 | variante | géoset 105, géoset 203, géoset 301 |  |
| 109 | variante | géoset 105, géoset 204, géoset 301 |  |
| 110 | variante | géoset 105, géoset 205, géoset 301 |  |
| 111 | variante | géoset 105, géoset 206, géoset 301 |  |
| 112 | variante | géoset 105, géoset 207, géoset 301 |  |
| 113 | variante | géoset 105, géoset 201, géoset 302 |  |
| 114 | variante | géoset 105, géoset 202, géoset 302 |  |
| 115 | variante | géoset 105, géoset 203, géoset 302 |  |
| 116 | variante | géoset 105, géoset 204, géoset 302 |  |
| 117 | variante | géoset 105, géoset 205, géoset 302 |  |
| 118 | variante | géoset 105, géoset 206, géoset 302 |  |
| 119 | variante | géoset 105, géoset 207, géoset 302 |  |
| 120 | variante | géoset 105, géoset 201, géoset 303 |  |
| 121 | variante | géoset 105, géoset 202, géoset 303 |  |
| 122 | variante | géoset 105, géoset 203, géoset 303 |  |
| 123 | variante | géoset 105, géoset 204, géoset 303 |  |
| 124 | variante | géoset 105, géoset 205, géoset 303 |  |
| 125 | variante | géoset 105, géoset 206, géoset 303 |  |
| 126 | variante | géoset 105, géoset 207, géoset 303 |  |
| 127 | variante | géoset 106, géoset 201, géoset 301 |  |
| 128 | variante | géoset 106, géoset 202, géoset 301 |  |
| 129 | variante | géoset 106, géoset 203, géoset 301 |  |
| 130 | variante | géoset 106, géoset 204, géoset 301 |  |
| 131 | variante | géoset 106, géoset 205, géoset 301 |  |
| 132 | variante | géoset 106, géoset 206, géoset 301 |  |
| 133 | variante | géoset 106, géoset 207, géoset 301 |  |
| 134 | variante | géoset 106, géoset 201, géoset 302 |  |
| 135 | variante | géoset 106, géoset 202, géoset 302 |  |
| 136 | variante | géoset 106, géoset 203, géoset 302 |  |
| 137 | variante | géoset 106, géoset 204, géoset 302 |  |
| 138 | variante | géoset 106, géoset 205, géoset 302 |  |
| 139 | variante | géoset 106, géoset 206, géoset 302 |  |
| 140 | variante | géoset 106, géoset 207, géoset 302 |  |
| 141 | variante | géoset 106, géoset 201, géoset 303 |  |
| 142 | variante | géoset 106, géoset 202, géoset 303 |  |
| 143 | variante | géoset 106, géoset 203, géoset 303 |  |
| 144 | variante | géoset 106, géoset 204, géoset 303 |  |
| 145 | variante | géoset 106, géoset 205, géoset 303 |  |
| 146 | variante | géoset 106, géoset 206, géoset 303 |  |
| 147 | variante | géoset 106, géoset 207, géoset 303 |  |
| 148 | variante | géoset 107, géoset 201, géoset 301 |  |
| 149 | variante | géoset 107, géoset 202, géoset 301 |  |
| 150 | variante | géoset 107, géoset 203, géoset 301 |  |
| 151 | variante | géoset 107, géoset 204, géoset 301 |  |
| 152 | variante | géoset 107, géoset 205, géoset 301 |  |
| 153 | variante | géoset 107, géoset 206, géoset 301 |  |
| 154 | variante | géoset 107, géoset 207, géoset 301 |  |
| 155 | variante | géoset 107, géoset 201, géoset 302 |  |
| 156 | variante | géoset 107, géoset 202, géoset 302 |  |
| 157 | variante | géoset 107, géoset 203, géoset 302 |  |
| 158 | variante | géoset 107, géoset 204, géoset 302 |  |
| 159 | variante | géoset 107, géoset 205, géoset 302 |  |
| 160 | variante | géoset 107, géoset 206, géoset 302 |  |
| 161 | variante | géoset 107, géoset 207, géoset 302 |  |
| 162 | variante | géoset 107, géoset 201, géoset 303 |  |
| 163 | variante | géoset 107, géoset 202, géoset 303 |  |
| 164 | variante | géoset 107, géoset 203, géoset 303 |  |
| 165 | variante | géoset 107, géoset 204, géoset 303 |  |
| 166 | variante | géoset 107, géoset 205, géoset 303 |  |
| 167 | variante | géoset 107, géoset 206, géoset 303 |  |
| 168 | variante | géoset 107, géoset 207, géoset 303 |  |
| 169 | variante | géoset 108, géoset 201, géoset 301 |  |
| 170 | variante | géoset 108, géoset 202, géoset 301 |  |
| 171 | variante | géoset 108, géoset 203, géoset 301 |  |
| 172 | variante | géoset 108, géoset 204, géoset 301 |  |
| 173 | variante | géoset 108, géoset 205, géoset 301 |  |
| 174 | variante | géoset 108, géoset 206, géoset 301 |  |
| 175 | variante | géoset 108, géoset 207, géoset 301 |  |
| 176 | variante | géoset 108, géoset 201, géoset 302 |  |
| 177 | variante | géoset 108, géoset 202, géoset 302 |  |
| 178 | variante | géoset 108, géoset 203, géoset 302 |  |
| 179 | variante | géoset 108, géoset 204, géoset 302 |  |
| 180 | variante | géoset 108, géoset 205, géoset 302 |  |
| 181 | variante | géoset 108, géoset 206, géoset 302 |  |
| 182 | variante | géoset 108, géoset 207, géoset 302 |  |
| 183 | variante | géoset 108, géoset 201, géoset 303 |  |
| 184 | variante | géoset 108, géoset 202, géoset 303 |  |
| 185 | variante | géoset 108, géoset 203, géoset 303 |  |
| 186 | variante | géoset 108, géoset 204, géoset 303 |  |
| 187 | variante | géoset 108, géoset 205, géoset 303 |  |
| 188 | variante | géoset 108, géoset 206, géoset 303 |  |
| 189 | variante | géoset 108, géoset 207, géoset 303 |  |

## Forest Troll (ID 18)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 6 / 6 | 6 / 6 |
| Visage (`face`) | 6 / 6 | 6 / 6 |
| Coiffure / cornes (`hair_style`) | 10 / 10 | 11 / 11 |
| Couleur de cheveux (`hair_color`) | 7 / 7 | 7 / 7 |
| Pilosité / traits du visage (`facial_style`) | 5 / 5 | 12 / 12 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Forest Troll - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | vert (#3c642d) | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_00.blp |  |
| 1 | vert (#325922) | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_01.blp |  |
| 2 | vert (#487639) | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_02.blp |  |
| 3 | vert (#2c521e) | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_03.blp |  |
| 4 | vert (#38602b) | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_04.blp |  |
| 5 | vert (#556f47) | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_08.blp |  |

### Forest Troll - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | vert (#3f6630) | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_00.blp |  |
| 1 | vert (#3e652f) | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_01.blp |  |
| 2 | vert (#466b3a) | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_02.blp |  |
| 3 | vert (#305621) | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_03.blp |  |
| 4 | vert (#365d28) | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_04.blp |  |
| 5 | vert (#547144) | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_08.blp |  |

### Forest Troll - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower00_00.blp |  |
| 1 | visage | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower01_00.blp |  |
| 2 | visage | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower02_00.blp |  |
| 3 | visage | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower03_00.blp |  |
| 4 | visage | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower04_00.blp |  |
| 5 | visage | Variants/Troll/forest/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower05_00.blp |  |

### Forest Troll - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower00_00.blp |  |
| 1 | visage | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower01_00.blp |  |
| 2 | visage | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower02_00.blp |  |
| 3 | visage | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower03_00.blp |  |
| 4 | visage | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower04_00.blp |  |
| 5 | visage | Variants/Troll/forest/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower05_00.blp |  |

### Forest Troll - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |

### Forest Troll - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |

### Forest Troll - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rose foncé (#3b1930) | Character/DrakkariTroll/DrakkariTrollHair00_00.blp |  |
| 1 | rouge foncé (#3c2119) | Character/DrakkariTroll/DrakkariTrollHair00_01.blp |  |
| 2 | turquoise (#073842) | Character/DrakkariTroll/DrakkariTrollHair00_02.blp |  |
| 3 | bleu foncé (#0c213c) | Character/DrakkariTroll/DrakkariTrollHair00_03.blp |  |
| 4 | bleu (#38487e) | Character/DrakkariTroll/DrakkariTrollHair00_04.blp |  |
| 5 | bleu (#2b3854) | Character/DrakkariTroll/DrakkariTrollHair00_05.blp |  |
| 6 | gris foncé (#50524e) | Character/DrakkariTroll/DrakkariTrollHair00_06.blp |  |

### Forest Troll - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rose foncé (#3b1930) | Character/DrakkariTroll/DrakkariTrollHair00_00.blp |  |
| 1 | rouge foncé (#3c2119) | Character/DrakkariTroll/DrakkariTrollHair00_01.blp |  |
| 2 | turquoise (#073842) | Character/DrakkariTroll/DrakkariTrollHair00_02.blp |  |
| 3 | bleu foncé (#0c213c) | Character/DrakkariTroll/DrakkariTrollHair00_03.blp |  |
| 4 | bleu (#38487e) | Character/DrakkariTroll/DrakkariTrollHair00_04.blp |  |
| 5 | bleu (#2b3854) | Character/DrakkariTroll/DrakkariTrollHair00_05.blp |  |
| 6 | gris foncé (#50524e) | Character/DrakkariTroll/DrakkariTrollHair00_06.blp |  |

### Forest Troll - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102 |  |
| 1 | variante | géoset 103 |  |
| 2 | variante | géoset 104 |  |
| 3 | variante | géoset 105 |  |
| 4 | variante | géoset 106 |  |

### Forest Troll - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102 |  |
| 1 | variante | géoset 103 |  |
| 2 | variante | géoset 104 |  |
| 3 | variante | géoset 105 |  |
| 4 | variante | géoset 106 |  |
| 5 | variante | géoset 107 |  |
| 6 | variante | géoset 102, géoset 301 |  |
| 7 | variante | géoset 103, géoset 301 |  |
| 8 | variante | géoset 104, géoset 301 |  |
| 9 | variante | géoset 105, géoset 301 |  |
| 10 | variante | géoset 106, géoset 301 |  |
| 11 | variante | géoset 107, géoset 301 |  |

## Ice Troll (ID 21)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 6 / 6 | 6 / 6 |
| Visage (`face`) | 6 / 6 | 6 / 6 |
| Coiffure / cornes (`hair_style`) | 10 / 10 | 11 / 11 |
| Couleur de cheveux (`hair_color`) | 7 / 7 | 7 / 7 |
| Pilosité / traits du visage (`facial_style`) | 5 / 5 | 12 / 12 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Ice Troll - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | turquoise (#567984) | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_00.blp |  |
| 1 | turquoise (#476b76) | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_01.blp |  |
| 2 | bleu (#688c9b) | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_02.blp |  |
| 3 | turquoise (#41616c) | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_03.blp |  |
| 4 | bleu (#52727f) | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_04.blp |  |
| 5 | turquoise (#708b90) | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_08.blp |  |

### Ice Troll - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | turquoise (#5a7b87) | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_00.blp |  |
| 1 | turquoise (#587b86) | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_01.blp |  |
| 2 | bleu (#64828d) | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_02.blp |  |
| 3 | turquoise (#456773) | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_03.blp |  |
| 4 | turquoise (#4f6f7b) | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_04.blp |  |
| 5 | turquoise (#708e95) | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_08.blp |  |

### Ice Troll - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower00_00.blp |  |
| 1 | visage | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower01_00.blp |  |
| 2 | visage | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower02_00.blp |  |
| 3 | visage | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower03_00.blp |  |
| 4 | visage | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower04_00.blp |  |
| 5 | visage | Variants/Troll/ice/Character/DrakkariTroll/Male/DrakkariTrollmalefacelower05_00.blp |  |

### Ice Troll - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower00_00.blp |  |
| 1 | visage | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower01_00.blp |  |
| 2 | visage | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower02_00.blp |  |
| 3 | visage | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower03_00.blp |  |
| 4 | visage | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower04_00.blp |  |
| 5 | visage | Variants/Troll/ice/Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower05_00.blp |  |

### Ice Troll - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |

### Ice Troll - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |

### Ice Troll - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rose foncé (#3b1930) | Character/DrakkariTroll/DrakkariTrollHair00_00.blp |  |
| 1 | rouge foncé (#3c2119) | Character/DrakkariTroll/DrakkariTrollHair00_01.blp |  |
| 2 | turquoise (#073842) | Character/DrakkariTroll/DrakkariTrollHair00_02.blp |  |
| 3 | bleu foncé (#0c213c) | Character/DrakkariTroll/DrakkariTrollHair00_03.blp |  |
| 4 | bleu (#38487e) | Character/DrakkariTroll/DrakkariTrollHair00_04.blp |  |
| 5 | bleu (#2b3854) | Character/DrakkariTroll/DrakkariTrollHair00_05.blp |  |
| 6 | gris foncé (#50524e) | Character/DrakkariTroll/DrakkariTrollHair00_06.blp |  |

### Ice Troll - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rose foncé (#3b1930) | Character/DrakkariTroll/DrakkariTrollHair00_00.blp |  |
| 1 | rouge foncé (#3c2119) | Character/DrakkariTroll/DrakkariTrollHair00_01.blp |  |
| 2 | turquoise (#073842) | Character/DrakkariTroll/DrakkariTrollHair00_02.blp |  |
| 3 | bleu foncé (#0c213c) | Character/DrakkariTroll/DrakkariTrollHair00_03.blp |  |
| 4 | bleu (#38487e) | Character/DrakkariTroll/DrakkariTrollHair00_04.blp |  |
| 5 | bleu (#2b3854) | Character/DrakkariTroll/DrakkariTrollHair00_05.blp |  |
| 6 | gris foncé (#50524e) | Character/DrakkariTroll/DrakkariTrollHair00_06.blp |  |

### Ice Troll - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102 |  |
| 1 | variante | géoset 103 |  |
| 2 | variante | géoset 104 |  |
| 3 | variante | géoset 105 |  |
| 4 | variante | géoset 106 |  |

### Ice Troll - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102 |  |
| 1 | variante | géoset 103 |  |
| 2 | variante | géoset 104 |  |
| 3 | variante | géoset 105 |  |
| 4 | variante | géoset 106 |  |
| 5 | variante | géoset 107 |  |
| 6 | variante | géoset 102, géoset 301 |  |
| 7 | variante | géoset 103, géoset 301 |  |
| 8 | variante | géoset 104, géoset 301 |  |
| 9 | variante | géoset 105, géoset 301 |  |
| 10 | variante | géoset 106, géoset 301 |  |
| 11 | variante | géoset 107, géoset 301 |  |

## Drakkari Troll (ID 26)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 9 / 9 | 9 / 9 |
| Visage (`face`) | 6 / 6 | 6 / 6 |
| Coiffure / cornes (`hair_style`) | 10 / 10 | 11 / 11 |
| Couleur de cheveux (`hair_color`) | 7 / 7 | 7 / 7 |
| Pilosité / traits du visage (`facial_style`) | 5 / 5 | 12 / 12 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Drakkari Troll - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#284b6f) | Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_00.blp |  |
| 1 | turquoise (#1b5263) | Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_01.blp |  |
| 2 | bleu (#364383) | Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_02.blp |  |
| 3 | bleu (#18375b) | Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_03.blp |  |
| 4 | bleu (#26386b) | Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_04.blp |  |
| 5 | brun (#4a3624) | Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_05.blp |  |
| 6 | brun (#493825) | Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_06.blp |  |
| 7 | brun (#453b2c) | Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_07.blp |  |
| 8 | turquoise (#487b74) | Character/DrakkariTroll/Male/DrakkariTrollmaleskin00_08.blp |  |

### Drakkari Troll - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#2c4c71) | Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_00.blp |  |
| 1 | bleu (#2a5471) | Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_01.blp |  |
| 2 | bleu (#384877) | Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_02.blp |  |
| 3 | bleu (#1b3d60) | Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_03.blp |  |
| 4 | bleu (#233c67) | Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_04.blp |  |
| 5 | brun (#4f3d26) | Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_05.blp |  |
| 6 | brun (#504128) | Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_06.blp |  |
| 7 | brun (#534932) | Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_07.blp |  |
| 8 | turquoise (#447d74) | Character/DrakkariTroll/Female/DrakkariTrollFemaleskin00_08.blp |  |

### Drakkari Troll - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/DrakkariTroll/Male/DrakkariTrollmalefacelower00_00.blp |  |
| 1 | visage | Character/DrakkariTroll/Male/DrakkariTrollmalefacelower01_00.blp |  |
| 2 | visage | Character/DrakkariTroll/Male/DrakkariTrollmalefacelower02_00.blp |  |
| 3 | visage | Character/DrakkariTroll/Male/DrakkariTrollmalefacelower03_00.blp |  |
| 4 | visage | Character/DrakkariTroll/Male/DrakkariTrollmalefacelower04_00.blp |  |
| 5 | visage | Character/DrakkariTroll/Male/DrakkariTrollmalefacelower05_00.blp |  |

### Drakkari Troll - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower00_00.blp |  |
| 1 | visage | Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower01_00.blp |  |
| 2 | visage | Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower02_00.blp |  |
| 3 | visage | Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower03_00.blp |  |
| 4 | visage | Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower04_00.blp |  |
| 5 | visage | Character/DrakkariTroll/Female/DrakkariTrollfemalefacelower05_00.blp |  |

### Drakkari Troll - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |

### Drakkari Troll - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |

### Drakkari Troll - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rose foncé (#3b1930) | Character/DrakkariTroll/DrakkariTrollHair00_00.blp |  |
| 1 | rouge foncé (#3c2119) | Character/DrakkariTroll/DrakkariTrollHair00_01.blp |  |
| 2 | turquoise (#073842) | Character/DrakkariTroll/DrakkariTrollHair00_02.blp |  |
| 3 | bleu foncé (#0c213c) | Character/DrakkariTroll/DrakkariTrollHair00_03.blp |  |
| 4 | bleu (#38487e) | Character/DrakkariTroll/DrakkariTrollHair00_04.blp |  |
| 5 | bleu (#2b3854) | Character/DrakkariTroll/DrakkariTrollHair00_05.blp |  |
| 6 | gris foncé (#50524e) | Character/DrakkariTroll/DrakkariTrollHair00_06.blp |  |

### Drakkari Troll - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rose foncé (#3b1930) | Character/DrakkariTroll/DrakkariTrollHair00_00.blp |  |
| 1 | rouge foncé (#3c2119) | Character/DrakkariTroll/DrakkariTrollHair00_01.blp |  |
| 2 | turquoise (#073842) | Character/DrakkariTroll/DrakkariTrollHair00_02.blp |  |
| 3 | bleu foncé (#0c213c) | Character/DrakkariTroll/DrakkariTrollHair00_03.blp |  |
| 4 | bleu (#38487e) | Character/DrakkariTroll/DrakkariTrollHair00_04.blp |  |
| 5 | bleu (#2b3854) | Character/DrakkariTroll/DrakkariTrollHair00_05.blp |  |
| 6 | gris foncé (#50524e) | Character/DrakkariTroll/DrakkariTrollHair00_06.blp |  |

### Drakkari Troll - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102 |  |
| 1 | variante | géoset 103 |  |
| 2 | variante | géoset 104 |  |
| 3 | variante | géoset 105 |  |
| 4 | variante | géoset 106 |  |

### Drakkari Troll - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102 |  |
| 1 | variante | géoset 103 |  |
| 2 | variante | géoset 104 |  |
| 3 | variante | géoset 105 |  |
| 4 | variante | géoset 106 |  |
| 5 | variante | géoset 107 |  |
| 6 | variante | géoset 102, géoset 301 |  |
| 7 | variante | géoset 103, géoset 301 |  |
| 8 | variante | géoset 104, géoset 301 |  |
| 9 | variante | géoset 105, géoset 301 |  |
| 10 | variante | géoset 106, géoset 301 |  |
| 11 | variante | géoset 107, géoset 301 |  |

## Fel Orc (ID 12)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 18 / 18 | 14 / 14 |
| Visage (`face`) | 18 / 18 | 18 / 18 |
| Coiffure / cornes (`hair_style`) | 12 / 12 | 13 / 13 |
| Couleur de cheveux (`hair_color`) | 11 / 11 | 11 / 11 |
| Pilosité / traits du visage (`facial_style`) | 11 / 11 | 7 / 7 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Fel Orc - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | brun (#602c25) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_00.blp |  |
| 1 | rouge (#701f17) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_01.blp |  |
| 2 | rouge (#6a1b14) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_02.blp |  |
| 3 | rouge (#531b16) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_03.blp |  |
| 4 | rouge (#591410) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_04.blp |  |
| 5 | rouge (#6d211b) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_05.blp |  |
| 6 | brun (#56362c) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_06.blp |  |
| 7 | brun (#5d322a) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_07.blp |  |
| 8 | brun (#6b3831) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_08.blp |  |
| 9 | brun (#493936) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_100.blp |  |
| 10 | orange (#8d322c) | Character/Orc/Male/OrcMaleSkin00_101.blp |  |
| 11 | brun (#4a3835) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_102.blp |  |
| 12 | rouge (#522d1e) | Character/Orc/Male/OrcMaleSkin00_103.blp |  |
| 13 | brun (#613028) | Variants/Orc/red/Character/Orc/Male/OrcMaleSkin00_104.blp |  |
| 14 | violet (#544648) | Character/Orc/Male/OrcMaleSkin00_105.blp |  |
| 15 | bleu (#64677c) | Character/Orc/Male/OrcMaleSkin00_09.blp |  |
| 16 | brun (#694c34) | Character/Orc/Male/OrcMaleSkin00_10.blp |  |
| 17 | rose (#584749) | Character/Orc/Male/OrcMaleSkin00_11.blp |  |

### Fel Orc - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | brun (#67312a) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_00.blp |  |
| 1 | rouge (#76271e) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_01.blp |  |
| 2 | rouge (#6f211a) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_02.blp |  |
| 3 | rouge (#59221d) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_03.blp |  |
| 4 | rouge (#5d1b16) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_04.blp |  |
| 5 | rouge (#6f2722) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_05.blp |  |
| 6 | brun (#5e3c32) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_06.blp |  |
| 7 | brun (#64372f) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_07.blp |  |
| 8 | brun (#713d36) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_08.blp |  |
| 9 | brun (#4b3e3b) | Variants/Orc/red/Character/Orc/Female/OrcFemaleSkin00_100.blp |  |
| 10 | brun (#593525) | Character/Orc/Female/OrcFemaleSkin00_101.blp |  |
| 11 | bleu (#6a6c7a) | Character/Orc/Female/OrcFemaleSkin00_09.blp |  |
| 12 | brun (#6d5539) | Character/Orc/Female/OrcFemaleSkin00_10.blp |  |
| 13 | rose (#5d4f4e) | Character/Orc/Female/OrcFemaleSkin00_11.blp |  |

### Fel Orc - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower00_00.blp |  |
| 1 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower01_00.blp |  |
| 2 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower02_00.blp |  |
| 3 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower03_00.blp |  |
| 4 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower04_00.blp |  |
| 5 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower05_00.blp |  |
| 6 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower06_00.blp |  |
| 7 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower07_00.blp |  |
| 8 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower08_00.blp |  |
| 9 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower09_00.blp |  |
| 10 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower10_00.blp |  |
| 11 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower11_00.blp |  |
| 12 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower12_00.blp |  |
| 13 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower13_00.blp |  |
| 14 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower14_00.blp |  |
| 15 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower15_00.blp |  |
| 16 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower16_00.blp |  |
| 17 | visage | Variants/Orc/red/Character/Orc/Male/OrcMaleFaceLower17_00.blp |  |

### Fel Orc - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower00_00.blp |  |
| 1 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower01_00.blp |  |
| 2 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower02_00.blp |  |
| 3 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower03_00.blp |  |
| 4 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower04_00.blp |  |
| 5 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower05_00.blp |  |
| 6 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower06_00.blp |  |
| 7 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower07_00.blp |  |
| 8 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower08_00.blp |  |
| 9 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower09_00.blp |  |
| 10 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower10_00.blp |  |
| 11 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower11_00.blp |  |
| 12 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower12_00.blp |  |
| 13 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower13_00.blp |  |
| 14 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower14_00.blp |  |
| 15 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower15_00.blp |  |
| 16 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower16_00.blp |  |
| 17 | visage | Variants/Orc/red/Character/Orc/Female/OrcFemaleFaceLower17_00.blp |  |

### Fel Orc - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |

### Fel Orc - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 002 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | aucune (crâne nu) | géoset 000 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |
| 12 | variante | géoset 013 |  |

### Fel Orc - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | noir (#181725) | Character/Orc/Hair00_00.blp |  |
| 1 | orange foncé (#2b1610) | Character/Orc/Hair00_01.blp |  |
| 2 | rouge foncé (#2f0d11) | Character/Orc/Hair00_02.blp |  |
| 3 | rose foncé (#2b0f29) | Character/Orc/Hair00_03.blp |  |
| 4 | violet foncé (#271431) | Character/Orc/Hair00_04.blp |  |
| 5 | noir (#1c1d1a) | Character/Orc/Hair00_05.blp |  |
| 6 | olive foncé (#393829) | Character/Orc/Hair00_06.blp |  |
| 7 | gris (#696b56) | Character/Orc/Hair00_07.blp |  |
| 8 | bleu foncé (#1b173a) | Character/Orc/Hair00_08.blp |  |
| 9 | turquoise foncé (#273a36) | Character/Orc/Hair00_09.blp |  |
| 10 | vert (#566a5f) | Character/Orc/Hair00_10.blp |  |

### Fel Orc - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | noir (#181725) | Character/Orc/Hair00_00.blp |  |
| 1 | orange foncé (#2b1610) | Character/Orc/Hair00_01.blp |  |
| 2 | rouge foncé (#2f0d11) | Character/Orc/Hair00_02.blp |  |
| 3 | rose foncé (#2b0f29) | Character/Orc/Hair00_03.blp |  |
| 4 | violet foncé (#271431) | Character/Orc/Hair00_04.blp |  |
| 5 | noir (#1c1d1a) | Character/Orc/Hair00_05.blp |  |
| 6 | olive foncé (#393829) | Character/Orc/Hair00_06.blp |  |
| 7 | gris (#696b56) | Character/Orc/Hair00_07.blp |  |
| 8 | bleu foncé (#1b173a) | Character/Orc/Hair00_08.blp |  |
| 9 | turquoise foncé (#273a36) | Character/Orc/Hair00_09.blp |  |
| 10 | vert (#566a5f) | Character/Orc/Hair00_10.blp |  |

### Fel Orc - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | aucun | - |  |
| 2 | variante | géoset 102 |  |
| 3 | variante | géoset 103 |  |
| 4 | variante | géoset 104 |  |
| 5 | variante | géoset 105 |  |
| 6 | variante | géoset 106 |  |
| 7 | variante | géoset 107 |  |
| 8 | variante | géoset 108 |  |
| 9 | variante | géoset 109 |  |
| 10 | variante | géoset 110 |  |

### Fel Orc - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 302 |  |
| 2 | variante | géoset 303 |  |
| 3 | variante | géoset 304 |  |
| 4 | variante | géoset 305 |  |
| 5 | variante | géoset 306 |  |
| 6 | variante | géoset 307 |  |

## Mag'har Orc (ID 29)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 18 / 18 | 14 / 14 |
| Visage (`face`) | 18 / 18 | 18 / 18 |
| Coiffure / cornes (`hair_style`) | 12 / 12 | 13 / 13 |
| Couleur de cheveux (`hair_color`) | 11 / 11 | 11 / 11 |
| Pilosité / traits du visage (`facial_style`) | 11 / 11 | 7 / 7 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Mag'har Orc - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#4a2f1d) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_00.blp |  |
| 1 | orange (#572c12) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_01.blp |  |
| 2 | orange (#53280f) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_02.blp |  |
| 3 | orange (#402211) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_03.blp |  |
| 4 | orange (#45200c) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_04.blp |  |
| 5 | orange (#552c15) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_05.blp |  |
| 6 | brun (#433422) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_06.blp |  |
| 7 | brun (#483221) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_07.blp |  |
| 8 | brun (#533826) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_08.blp |  |
| 9 | brun foncé (#3e332e) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_100.blp |  |
| 10 | orange (#8d322c) | Character/Orc/Male/OrcMaleSkin00_101.blp |  |
| 11 | brun foncé (#3e322d) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_102.blp |  |
| 12 | rouge (#522d1e) | Character/Orc/Male/OrcMaleSkin00_103.blp |  |
| 13 | brun (#4c321f) | Variants/Orc/brown/Character/Orc/Male/OrcMaleSkin00_104.blp |  |
| 14 | violet (#544648) | Character/Orc/Male/OrcMaleSkin00_105.blp |  |
| 15 | bleu (#64677c) | Character/Orc/Male/OrcMaleSkin00_09.blp |  |
| 16 | brun (#694c34) | Character/Orc/Male/OrcMaleSkin00_10.blp |  |
| 17 | rose (#584749) | Character/Orc/Male/OrcMaleSkin00_11.blp |  |

### Mag'har Orc - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | brun (#513421) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_00.blp |  |
| 1 | orange (#5c3117) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_01.blp |  |
| 2 | orange (#572d14) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_02.blp |  |
| 3 | orange (#452716) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_03.blp |  |
| 4 | orange (#482411) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_04.blp |  |
| 5 | orange (#57301b) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_05.blp |  |
| 6 | brun (#493927) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_06.blp |  |
| 7 | brun (#4e3725) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_07.blp |  |
| 8 | brun (#583d2a) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_08.blp |  |
| 9 | brun (#3f3832) | Variants/Orc/brown/Character/Orc/Female/OrcFemaleSkin00_100.blp |  |
| 10 | brun (#593525) | Character/Orc/Female/OrcFemaleSkin00_101.blp |  |
| 11 | bleu (#6a6c7a) | Character/Orc/Female/OrcFemaleSkin00_09.blp |  |
| 12 | brun (#6d5539) | Character/Orc/Female/OrcFemaleSkin00_10.blp |  |
| 13 | rose (#5d4f4e) | Character/Orc/Female/OrcFemaleSkin00_11.blp |  |

### Mag'har Orc - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower00_00.blp |  |
| 1 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower01_00.blp |  |
| 2 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower02_00.blp |  |
| 3 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower03_00.blp |  |
| 4 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower04_00.blp |  |
| 5 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower05_00.blp |  |
| 6 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower06_00.blp |  |
| 7 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower07_00.blp |  |
| 8 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower08_00.blp |  |
| 9 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower09_00.blp |  |
| 10 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower10_00.blp |  |
| 11 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower11_00.blp |  |
| 12 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower12_00.blp |  |
| 13 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower13_00.blp |  |
| 14 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower14_00.blp |  |
| 15 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower15_00.blp |  |
| 16 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower16_00.blp |  |
| 17 | visage | Variants/Orc/brown/Character/Orc/Male/OrcMaleFaceLower17_00.blp |  |

### Mag'har Orc - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower00_00.blp |  |
| 1 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower01_00.blp |  |
| 2 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower02_00.blp |  |
| 3 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower03_00.blp |  |
| 4 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower04_00.blp |  |
| 5 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower05_00.blp |  |
| 6 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower06_00.blp |  |
| 7 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower07_00.blp |  |
| 8 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower08_00.blp |  |
| 9 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower09_00.blp |  |
| 10 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower10_00.blp |  |
| 11 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower11_00.blp |  |
| 12 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower12_00.blp |  |
| 13 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower13_00.blp |  |
| 14 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower14_00.blp |  |
| 15 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower15_00.blp |  |
| 16 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower16_00.blp |  |
| 17 | visage | Variants/Orc/brown/Character/Orc/Female/OrcFemaleFaceLower17_00.blp |  |

### Mag'har Orc - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |

### Mag'har Orc - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 002 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | aucune (crâne nu) | géoset 000 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |
| 12 | variante | géoset 013 |  |

### Mag'har Orc - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | noir (#181725) | Character/Orc/Hair00_00.blp |  |
| 1 | orange foncé (#2b1610) | Character/Orc/Hair00_01.blp |  |
| 2 | rouge foncé (#2f0d11) | Character/Orc/Hair00_02.blp |  |
| 3 | rose foncé (#2b0f29) | Character/Orc/Hair00_03.blp |  |
| 4 | violet foncé (#271431) | Character/Orc/Hair00_04.blp |  |
| 5 | noir (#1c1d1a) | Character/Orc/Hair00_05.blp |  |
| 6 | olive foncé (#393829) | Character/Orc/Hair00_06.blp |  |
| 7 | gris (#696b56) | Character/Orc/Hair00_07.blp |  |
| 8 | bleu foncé (#1b173a) | Character/Orc/Hair00_08.blp |  |
| 9 | turquoise foncé (#273a36) | Character/Orc/Hair00_09.blp |  |
| 10 | vert (#566a5f) | Character/Orc/Hair00_10.blp |  |

### Mag'har Orc - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | noir (#181725) | Character/Orc/Hair00_00.blp |  |
| 1 | orange foncé (#2b1610) | Character/Orc/Hair00_01.blp |  |
| 2 | rouge foncé (#2f0d11) | Character/Orc/Hair00_02.blp |  |
| 3 | rose foncé (#2b0f29) | Character/Orc/Hair00_03.blp |  |
| 4 | violet foncé (#271431) | Character/Orc/Hair00_04.blp |  |
| 5 | noir (#1c1d1a) | Character/Orc/Hair00_05.blp |  |
| 6 | olive foncé (#393829) | Character/Orc/Hair00_06.blp |  |
| 7 | gris (#696b56) | Character/Orc/Hair00_07.blp |  |
| 8 | bleu foncé (#1b173a) | Character/Orc/Hair00_08.blp |  |
| 9 | turquoise foncé (#273a36) | Character/Orc/Hair00_09.blp |  |
| 10 | vert (#566a5f) | Character/Orc/Hair00_10.blp |  |

### Mag'har Orc - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | aucun | - |  |
| 2 | variante | géoset 102 |  |
| 3 | variante | géoset 103 |  |
| 4 | variante | géoset 104 |  |
| 5 | variante | géoset 105 |  |
| 6 | variante | géoset 106 |  |
| 7 | variante | géoset 107 |  |
| 8 | variante | géoset 108 |  |
| 9 | variante | géoset 109 |  |
| 10 | variante | géoset 110 |  |

### Mag'har Orc - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 302 |  |
| 2 | variante | géoset 303 |  |
| 3 | variante | géoset 304 |  |
| 4 | variante | géoset 305 |  |
| 5 | variante | géoset 306 |  |
| 6 | variante | géoset 307 |  |

## Kul Tiran (ID 32)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 6 / 6 | 6 / 6 |
| Visage (`face`) | 7 / 7 | 7 / 7 |
| Coiffure / cornes (`hair_style`) | 6 / 6 | 6 / 6 |
| Couleur de cheveux (`hair_color`) | 13 / 13 | 13 / 13 |
| Pilosité / traits du visage (`facial_style`) | 24 / 24 | 49 / 49 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Kul Tiran - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#8b5335) | Character/kultiran/Male/kultiranmaleskin00_00.blp |  |
| 1 | rouge (#7c4e3e) | Character/kultiran/Male/kultiranmaleskin00_01.blp |  |
| 2 | orange (#8f604d) | Character/kultiran/Male/kultiranmaleskin00_02.blp |  |
| 3 | brun (#42241f) | Character/kultiran/Male/kultiranmaleskin00_03.blp |  |
| 4 | brun foncé (#36211c) | Character/kultiran/Male/kultiranmaleskin00_04.blp |  |
| 5 | orange (#67402d) | Character/kultiran/Male/kultiranmaleskin00_05.blp |  |

### Kul Tiran - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#9a5d3f) | Character/kultiran/Female/kultiranfemaleskin00_00.blp |  |
| 1 | rouge (#8b5749) | Character/kultiran/Female/kultiranfemaleskin00_01.blp |  |
| 2 | rouge (#9f6c5b) | Character/kultiran/Female/kultiranfemaleskin00_02.blp |  |
| 3 | brun (#4f2925) | Character/kultiran/Female/kultiranfemaleskin00_03.blp |  |
| 4 | brun foncé (#35201b) | Character/kultiran/Female/kultiranfemaleskin00_04.blp |  |
| 5 | orange (#764b35) | Character/kultiran/Female/kultiranfemaleskin00_05.blp |  |

### Kul Tiran - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/kultiran/Male/kultiranmalefacelower00_00.blp |  |
| 1 | visage | Character/kultiran/Male/kultiranmalefacelower01_00.blp |  |
| 2 | visage | Character/kultiran/Male/kultiranmalefacelower02_00.blp |  |
| 3 | visage | Character/kultiran/Male/kultiranmalefacelower03_00.blp |  |
| 4 | visage | Character/kultiran/Male/kultiranmalefacelower04_00.blp |  |
| 5 | visage | Character/kultiran/Male/kultiranmalefacelower05_00.blp |  |
| 6 | visage | Character/kultiran/Male/kultiranmalefacelower06_00.blp |  |

### Kul Tiran - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/kultiran/Female/kultiranfemalefacelower00_00.blp |  |
| 1 | visage | Character/kultiran/Female/kultiranfemalefacelower01_00.blp |  |
| 2 | visage | Character/kultiran/Female/kultiranfemalefacelower02_00.blp |  |
| 3 | visage | Character/kultiran/Female/kultiranfemalefacelower03_00.blp |  |
| 4 | visage | Character/kultiran/Female/kultiranfemalefacelower04_00.blp |  |
| 5 | visage | Character/kultiran/Female/kultiranfemalefacelower05_00.blp |  |
| 6 | visage | Character/kultiran/Female/kultiranfemalefacelower06_00.blp |  |

### Kul Tiran - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |

### Kul Tiran - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |

### Kul Tiran - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | noir (#1f1920) | character/kultiran/male/kultiranmalehair00_00.blp |  |
| 1 | gris foncé (#515154) | character/kultiran/male/kultiranmalehair00_01.blp |  |
| 2 | brun foncé (#2c1917) | character/kultiran/male/kultiranmalehair00_02.blp |  |
| 3 | orange foncé (#3f190b) | character/kultiran/male/kultiranmalehair00_03.blp |  |
| 4 | brun (#6a4b37) | character/kultiran/male/kultiranmalehair00_04.blp |  |
| 5 | brun (#5e3729) | character/kultiran/male/kultiranmalehair00_05.blp |  |
| 6 | rouge foncé (#3c1514) | character/kultiran/male/kultiranmalehair00_06.blp |  |
| 7 | bleu foncé (#263137) | character/kultiran/male/kultiranmalehair00_07.blp |  |
| 8 | noir (#201413) | character/kultiran/male/kultiranmalehair00_08.blp |  |
| 9 | rouge (#4c1716) | character/kultiran/male/kultiranmalehair00_09.blp |  |
| 10 | orange (#5b250e) | character/kultiran/male/kultiranmalehair00_10.blp |  |
| 11 | beige (#8b7559) | character/kultiran/male/kultiranmalehair00_11.blp |  |
| 12 | gris (#736d6e) | character/kultiran/male/kultiranmalehair00_12.blp |  |

### Kul Tiran - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | noir (#1b161b) | character/kultiran/female/kultiranfemalehair00_00.blp |  |
| 1 | bleu (#47494f) | character/kultiran/female/kultiranfemalehair00_01.blp |  |
| 2 | gris foncé (#291918) | character/kultiran/female/kultiranfemalehair00_02.blp |  |
| 3 | orange foncé (#3a180c) | character/kultiran/female/kultiranfemalehair00_03.blp |  |
| 4 | brun (#5d4231) | character/kultiran/female/kultiranfemalehair00_04.blp |  |
| 5 | brun (#563026) | character/kultiran/female/kultiranfemalehair00_05.blp |  |
| 6 | rouge foncé (#310b0b) | character/kultiran/female/kultiranfemalehair00_06.blp |  |
| 7 | bleu foncé (#232d32) | character/kultiran/female/kultiranfemalehair00_07.blp |  |
| 8 | noir (#201513) | character/kultiran/female/kultiranfemalehair00_08.blp |  |
| 9 | rouge (#431614) | character/kultiran/female/kultiranfemalehair00_09.blp |  |
| 10 | rouge (#52210e) | character/kultiran/female/kultiranfemalehair00_10.blp |  |
| 11 | jaune (#796a4d) | character/kultiran/female/kultiranfemalehair00_11.blp |  |
| 12 | gris (#6c6265) | character/kultiran/female/kultiranfemalehair00_12.blp |  |

### Kul Tiran - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 301 |  |
| 2 | variante | géoset 302 |  |
| 3 | variante | géoset 303 |  |
| 4 | variante | géoset 101 |  |
| 5 | variante | géoset 101, géoset 301 |  |
| 6 | variante | géoset 101, géoset 302 |  |
| 7 | variante | géoset 101, géoset 303 |  |
| 8 | variante | géoset 102 |  |
| 9 | variante | géoset 102, géoset 301 |  |
| 10 | variante | géoset 102, géoset 302 |  |
| 11 | variante | géoset 102, géoset 303 |  |
| 12 | variante | géoset 103 |  |
| 13 | variante | géoset 103, géoset 301 |  |
| 14 | variante | géoset 103, géoset 302 |  |
| 15 | variante | géoset 103, géoset 303 |  |
| 16 | variante | géoset 104 |  |
| 17 | variante | géoset 104, géoset 301 |  |
| 18 | variante | géoset 104, géoset 302 |  |
| 19 | variante | géoset 104, géoset 303 |  |
| 20 | variante | géoset 105 |  |
| 21 | variante | géoset 105, géoset 301 |  |
| 22 | variante | géoset 105, géoset 302 |  |
| 23 | variante | géoset 105, géoset 303 |  |

### Kul Tiran - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 201 |  |
| 2 | variante | géoset 202 |  |
| 3 | variante | géoset 203 |  |
| 4 | variante | géoset 204 |  |
| 5 | variante | géoset 205 |  |
| 6 | variante | géoset 206 |  |
| 7 | variante | géoset 101 |  |
| 8 | variante | géoset 101, géoset 201 |  |
| 9 | variante | géoset 101, géoset 202 |  |
| 10 | variante | géoset 101, géoset 203 |  |
| 11 | variante | géoset 101, géoset 204 |  |
| 12 | variante | géoset 101, géoset 205 |  |
| 13 | variante | géoset 101, géoset 206 |  |
| 14 | variante | géoset 102 |  |
| 15 | variante | géoset 102, géoset 201 |  |
| 16 | variante | géoset 102, géoset 202 |  |
| 17 | variante | géoset 102, géoset 203 |  |
| 18 | variante | géoset 102, géoset 204 |  |
| 19 | variante | géoset 102, géoset 205 |  |
| 20 | variante | géoset 102, géoset 206 |  |
| 21 | variante | géoset 103 |  |
| 22 | variante | géoset 103, géoset 201 |  |
| 23 | variante | géoset 103, géoset 202 |  |
| 24 | variante | géoset 103, géoset 203 |  |
| 25 | variante | géoset 103, géoset 204 |  |
| 26 | variante | géoset 103, géoset 205 |  |
| 27 | variante | géoset 103, géoset 206 |  |
| 28 | variante | géoset 104 |  |
| 29 | variante | géoset 104, géoset 201 |  |
| 30 | variante | géoset 104, géoset 202 |  |
| 31 | variante | géoset 104, géoset 203 |  |
| 32 | variante | géoset 104, géoset 204 |  |
| 33 | variante | géoset 104, géoset 205 |  |
| 34 | variante | géoset 104, géoset 206 |  |
| 35 | variante | géoset 105 |  |
| 36 | variante | géoset 105, géoset 201 |  |
| 37 | variante | géoset 105, géoset 202 |  |
| 38 | variante | géoset 105, géoset 203 |  |
| 39 | variante | géoset 105, géoset 204 |  |
| 40 | variante | géoset 105, géoset 205 |  |
| 41 | variante | géoset 105, géoset 206 |  |
| 42 | variante | géoset 106 |  |
| 43 | variante | géoset 106, géoset 201 |  |
| 44 | variante | géoset 106, géoset 202 |  |
| 45 | variante | géoset 106, géoset 203 |  |
| 46 | variante | géoset 106, géoset 204 |  |
| 47 | variante | géoset 106, géoset 205 |  |
| 48 | variante | géoset 106, géoset 206 |  |

## Dark Iron Dwarf (ID 30)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 4 / 4 | 4 / 4 |
| Visage (`face`) | 10 / 10 | 10 / 10 |
| Coiffure / cornes (`hair_style`) | 8 / 8 | 11 / 11 |
| Couleur de cheveux (`hair_color`) | 7 / 7 | 7 / 7 |
| Pilosité / traits du visage (`facial_style`) | 8 / 8 | 7 / 7 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Dark Iron Dwarf - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris foncé (#3f363b) | Character/Darkirondwarf/male/darkirondwarfMaleSkin00_00.blp |  |
| 1 | gris (#625851) | Character/Darkirondwarf/male/darkirondwarfMaleSkin00_01.blp |  |
| 2 | gris (#6a6365) | Character/Darkirondwarf/male/darkirondwarfMaleSkin00_02.blp |  |
| 3 | gris foncé (#413f40) | Character/Darkirondwarf/male/darkirondwarfMaleSkin00_03.blp |  |

### Dark Iron Dwarf - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris foncé (#4b404b) | Character/Darkirondwarf/female/darkirondwarfFemaleSkin00_00.blp |  |
| 1 | gris (#746967) | Character/Darkirondwarf/female/darkirondwarfFemaleSkin00_01.blp |  |
| 2 | gris (#80777f) | Character/Darkirondwarf/female/darkirondwarfFemaleSkin00_02.blp |  |
| 3 | gris (#524f56) | Character/Darkirondwarf/female/darkirondwarfFemaleSkin00_03.blp |  |

### Dark Iron Dwarf - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower00_00.blp |  |
| 1 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower01_00.blp |  |
| 2 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower02_00.blp |  |
| 3 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower03_00.blp |  |
| 4 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower04_00.blp |  |
| 5 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower05_00.blp |  |
| 6 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower06_00.blp |  |
| 7 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower07_00.blp |  |
| 8 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower08_00.blp |  |
| 9 | visage | Character/Darkirondwarf/male/darkirondwarfMaleFaceLower09_00.blp |  |

### Dark Iron Dwarf - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower00_00.blp |  |
| 1 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower01_00.blp |  |
| 2 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower02_00.blp |  |
| 3 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower03_00.blp |  |
| 4 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower04_00.blp |  |
| 5 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower05_00.blp |  |
| 6 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower06_00.blp |  |
| 7 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower07_00.blp |  |
| 8 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower08_00.blp |  |
| 9 | visage | Character/Darkirondwarf/female/darkirondwarfFemaleFaceLower09_00.blp |  |

### Dark Iron Dwarf - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 001 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |

### Dark Iron Dwarf - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 001 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |

### Dark Iron Dwarf - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rouge (#5a1712) | Character/Darkirondwarf/darkirondwarfhair00_00.blp |  |
| 1 | gris (#9b9b8d) | Character/Darkirondwarf/darkirondwarfhair00_01.blp |  |
| 2 | bleu foncé (#231c21) | Character/Darkirondwarf/darkirondwarfhair00_02.blp |  |
| 3 | brun (#51443b) | Character/Darkirondwarf/darkirondwarfhair00_03.blp |  |
| 4 | brun (#553822) | Character/Darkirondwarf/darkirondwarfhair00_04.blp |  |
| 5 | orange foncé (#341708) | Character/Darkirondwarf/darkirondwarfhair00_05.blp |  |
| 6 | gris foncé (#1e1c23) | Character/Darkirondwarf/darkirondwarfhair00_06.blp |  |

### Dark Iron Dwarf - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rouge (#5a1712) | Character/Darkirondwarf/darkirondwarfhair00_00.blp |  |
| 1 | gris (#9b9b8d) | Character/Darkirondwarf/darkirondwarfhair00_01.blp |  |
| 2 | bleu foncé (#231c21) | Character/Darkirondwarf/darkirondwarfhair00_02.blp |  |
| 3 | brun (#51443b) | Character/Darkirondwarf/darkirondwarfhair00_03.blp |  |
| 4 | brun (#553822) | Character/Darkirondwarf/darkirondwarfhair00_04.blp |  |
| 5 | orange foncé (#341708) | Character/Darkirondwarf/darkirondwarfhair00_05.blp |  |
| 6 | gris foncé (#1e1c23) | Character/Darkirondwarf/darkirondwarfhair00_06.blp |  |

### Dark Iron Dwarf - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 102, géoset 201 |  |
| 2 | variante | géoset 103, géoset 202 |  |
| 3 | variante | géoset 104, géoset 203 |  |
| 4 | variante | géoset 105, géoset 204 |  |
| 5 | variante | géoset 106, géoset 205 |  |
| 6 | variante | géoset 107 |  |
| 7 | variante | géoset 108 |  |

### Dark Iron Dwarf - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 101 |  |
| 2 | variante | géoset 102 |  |
| 3 | variante | géoset 103 |  |
| 4 | variante | géoset 104 |  |
| 5 | variante | géoset 105 |  |
| 6 | variante | géoset 106 |  |

## Highmountain Tauren (ID 28)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 108 / 108 | 108 / 108 |
| Visage (`face`) | 5 / 5 | 4 / 4 |
| Coiffure / cornes (`hair_style`) | 8 / 8 | 7 / 7 |
| Couleur de cheveux (`hair_color`) | 1 / 1 (masqué) | 1 / 1 (masqué) |
| Pilosité / traits du visage (`facial_style`) | 81 / 81 | 72 / 72 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Highmountain Tauren - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange foncé (#3b2217) | custom/highmountain/native/male/body0.blp |  |
| 1 | orange (#50321b) | custom/highmountain/native/male/body1.blp |  |
| 2 | brun (#462f21) | custom/highmountain/native/male/body2.blp |  |
| 3 | gris foncé (#292727) | custom/highmountain/native/male/body3.blp |  |
| 4 | brun foncé (#382e27) | custom/highmountain/native/male/body4.blp |  |
| 5 | brun foncé (#322121) | custom/highmountain/native/male/body5.blp |  |
| 6 | brun (#4e3128) | custom/highmountain/native/male/body6.blp |  |
| 7 | brun (#442b21) | custom/highmountain/native/male/body7.blp |  |
| 8 | brun (#674d3b) | custom/highmountain/native/male/body8.blp |  |
| 9 | orange foncé (#39241a) | custom/highmountain/native/male/body9.blp |  |
| 10 | orange (#4d331d) | custom/highmountain/native/male/body10.blp |  |
| 11 | brun (#443024) | custom/highmountain/native/male/body11.blp |  |
| 12 | gris foncé (#282829) | custom/highmountain/native/male/body12.blp |  |
| 13 | brun foncé (#372f29) | custom/highmountain/native/male/body13.blp |  |
| 14 | brun foncé (#302323) | custom/highmountain/native/male/body14.blp |  |
| 15 | brun (#4b322a) | custom/highmountain/native/male/body15.blp |  |
| 16 | brun (#422c24) | custom/highmountain/native/male/body16.blp |  |
| 17 | brun (#634d3c) | custom/highmountain/native/male/body17.blp |  |
| 18 | orange foncé (#39241a) | custom/highmountain/native/male/body18.blp |  |
| 19 | orange (#4d331d) | custom/highmountain/native/male/body19.blp |  |
| 20 | brun (#443024) | custom/highmountain/native/male/body20.blp |  |
| 21 | gris foncé (#282829) | custom/highmountain/native/male/body21.blp |  |
| 22 | brun foncé (#372f29) | custom/highmountain/native/male/body22.blp |  |
| 23 | brun foncé (#302323) | custom/highmountain/native/male/body23.blp |  |
| 24 | brun (#4b322b) | custom/highmountain/native/male/body24.blp |  |
| 25 | brun (#422c24) | custom/highmountain/native/male/body25.blp |  |
| 26 | brun (#634d3d) | custom/highmountain/native/male/body26.blp |  |
| 27 | orange foncé (#3a2319) | custom/highmountain/native/male/body27.blp |  |
| 28 | orange (#4e321c) | custom/highmountain/native/male/body28.blp |  |
| 29 | orange (#452f23) | custom/highmountain/native/male/body29.blp |  |
| 30 | gris foncé (#282828) | custom/highmountain/native/male/body30.blp |  |
| 31 | brun foncé (#382e28) | custom/highmountain/native/male/body31.blp |  |
| 32 | brun foncé (#312222) | custom/highmountain/native/male/body32.blp |  |
| 33 | brun (#4c3229) | custom/highmountain/native/male/body33.blp |  |
| 34 | brun (#432c23) | custom/highmountain/native/male/body34.blp |  |
| 35 | brun (#654d3b) | custom/highmountain/native/male/body35.blp |  |
| 36 | orange foncé (#3b2217) | custom/highmountain/native/male/body36.blp |  |
| 37 | orange (#50321b) | custom/highmountain/native/male/body37.blp |  |
| 38 | brun (#462f21) | custom/highmountain/native/male/body38.blp |  |
| 39 | gris foncé (#292727) | custom/highmountain/native/male/body39.blp |  |
| 40 | brun foncé (#382e27) | custom/highmountain/native/male/body40.blp |  |
| 41 | brun foncé (#322121) | custom/highmountain/native/male/body41.blp |  |
| 42 | brun (#4e3128) | custom/highmountain/native/male/body42.blp |  |
| 43 | brun (#442b21) | custom/highmountain/native/male/body43.blp |  |
| 44 | brun (#674d3b) | custom/highmountain/native/male/body44.blp |  |
| 45 | orange foncé (#392417) | custom/highmountain/native/male/body45.blp |  |
| 46 | orange (#4d331b) | custom/highmountain/native/male/body46.blp |  |
| 47 | brun (#443021) | custom/highmountain/native/male/body47.blp |  |
| 48 | gris foncé (#282827) | custom/highmountain/native/male/body48.blp |  |
| 49 | brun foncé (#372f26) | custom/highmountain/native/male/body49.blp |  |
| 50 | brun foncé (#302320) | custom/highmountain/native/male/body50.blp |  |
| 51 | brun (#4b3228) | custom/highmountain/native/male/body51.blp |  |
| 52 | brun (#422c21) | custom/highmountain/native/male/body52.blp |  |
| 53 | brun (#634d3a) | custom/highmountain/native/male/body53.blp |  |
| 54 | orange foncé (#392417) | custom/highmountain/native/male/body54.blp |  |
| 55 | orange (#4d331a) | custom/highmountain/native/male/body55.blp |  |
| 56 | orange (#443021) | custom/highmountain/native/male/body56.blp |  |
| 57 | gris foncé (#282827) | custom/highmountain/native/male/body57.blp |  |
| 58 | brun foncé (#372f26) | custom/highmountain/native/male/body58.blp |  |
| 59 | brun foncé (#302320) | custom/highmountain/native/male/body59.blp |  |
| 60 | brun (#4b3228) | custom/highmountain/native/male/body60.blp |  |
| 61 | brun (#422c21) | custom/highmountain/native/male/body61.blp |  |
| 62 | brun (#634d3a) | custom/highmountain/native/male/body62.blp |  |
| 63 | orange foncé (#3a2317) | custom/highmountain/native/male/body63.blp |  |
| 64 | orange (#4e321b) | custom/highmountain/native/male/body64.blp |  |
| 65 | orange (#452f21) | custom/highmountain/native/male/body65.blp |  |
| 66 | gris foncé (#282827) | custom/highmountain/native/male/body66.blp |  |
| 67 | brun foncé (#382e26) | custom/highmountain/native/male/body67.blp |  |
| 68 | brun foncé (#312220) | custom/highmountain/native/male/body68.blp |  |
| 69 | brun (#4c3228) | custom/highmountain/native/male/body69.blp |  |
| 70 | brun (#432c21) | custom/highmountain/native/male/body70.blp |  |
| 71 | brun (#654d3a) | custom/highmountain/native/male/body71.blp |  |
| 72 | orange foncé (#3b2217) | custom/highmountain/native/male/body72.blp |  |
| 73 | orange (#50321b) | custom/highmountain/native/male/body73.blp |  |
| 74 | brun (#462f21) | custom/highmountain/native/male/body74.blp |  |
| 75 | gris foncé (#292727) | custom/highmountain/native/male/body75.blp |  |
| 76 | brun foncé (#382e27) | custom/highmountain/native/male/body76.blp |  |
| 77 | brun foncé (#322121) | custom/highmountain/native/male/body77.blp |  |
| 78 | brun (#4e3128) | custom/highmountain/native/male/body78.blp |  |
| 79 | brun (#442b21) | custom/highmountain/native/male/body79.blp |  |
| 80 | brun (#674d3b) | custom/highmountain/native/male/body80.blp |  |
| 81 | orange foncé (#3d2116) | custom/highmountain/native/male/body81.blp |  |
| 82 | orange (#51301a) | custom/highmountain/native/male/body82.blp |  |
| 83 | orange (#482d21) | custom/highmountain/native/male/body83.blp |  |
| 84 | gris foncé (#2c2626) | custom/highmountain/native/male/body84.blp |  |
| 85 | brun foncé (#3b2c26) | custom/highmountain/native/male/body85.blp |  |
| 86 | brun foncé (#342020) | custom/highmountain/native/male/body86.blp |  |
| 87 | brun (#4f2f27) | custom/highmountain/native/male/body87.blp |  |
| 88 | orange (#462a21) | custom/highmountain/native/male/body88.blp |  |
| 89 | brun (#674a39) | custom/highmountain/native/male/body89.blp |  |
| 90 | orange foncé (#3e2116) | custom/highmountain/native/male/body90.blp |  |
| 91 | orange (#51301a) | custom/highmountain/native/male/body91.blp |  |
| 92 | orange (#492d21) | custom/highmountain/native/male/body92.blp |  |
| 93 | gris foncé (#2d2626) | custom/highmountain/native/male/body93.blp |  |
| 94 | brun foncé (#3b2c25) | custom/highmountain/native/male/body94.blp |  |
| 95 | brun foncé (#352020) | custom/highmountain/native/male/body95.blp |  |
| 96 | brun (#503027) | custom/highmountain/native/male/body96.blp |  |
| 97 | orange (#462a20) | custom/highmountain/native/male/body97.blp |  |
| 98 | brun (#684a39) | custom/highmountain/native/male/body98.blp |  |
| 99 | orange foncé (#3c2117) | custom/highmountain/native/male/body99.blp |  |
| 100 | orange (#50311a) | custom/highmountain/native/male/body100.blp |  |
| 101 | orange (#472e21) | custom/highmountain/native/male/body101.blp |  |
| 102 | gris foncé (#2b2626) | custom/highmountain/native/male/body102.blp |  |
| 103 | brun foncé (#3a2d26) | custom/highmountain/native/male/body103.blp |  |
| 104 | brun foncé (#332020) | custom/highmountain/native/male/body104.blp |  |
| 105 | brun (#4f3027) | custom/highmountain/native/male/body105.blp |  |
| 106 | brun (#452a21) | custom/highmountain/native/male/body106.blp |  |
| 107 | brun (#674b3a) | custom/highmountain/native/male/body107.blp |  |

### Highmountain Tauren - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange foncé (#3a1f12) | custom/highmountain/native/female/body0.blp |  |
| 1 | orange (#503016) | custom/highmountain/native/female/body1.blp |  |
| 2 | orange (#442a1b) | custom/highmountain/native/female/body2.blp |  |
| 3 | noir (#242223) | custom/highmountain/native/female/body3.blp |  |
| 4 | brun foncé (#362a23) | custom/highmountain/native/female/body4.blp |  |
| 5 | brun foncé (#2e1b1b) | custom/highmountain/native/female/body5.blp |  |
| 6 | brun (#4c2d23) | custom/highmountain/native/female/body6.blp |  |
| 7 | brun (#41261c) | custom/highmountain/native/female/body7.blp |  |
| 8 | brun (#654834) | custom/highmountain/native/female/body8.blp |  |
| 9 | orange foncé (#392014) | custom/highmountain/native/female/body9.blp |  |
| 10 | orange (#4e3118) | custom/highmountain/native/female/body10.blp |  |
| 11 | orange (#432b1d) | custom/highmountain/native/female/body11.blp |  |
| 12 | gris foncé (#242324) | custom/highmountain/native/female/body12.blp |  |
| 13 | brun foncé (#352b24) | custom/highmountain/native/female/body13.blp |  |
| 14 | brun foncé (#2d1c1c) | custom/highmountain/native/female/body14.blp |  |
| 15 | brun (#4a2e25) | custom/highmountain/native/female/body15.blp |  |
| 16 | brun (#3f271d) | custom/highmountain/native/female/body16.blp |  |
| 17 | brun (#624735) | custom/highmountain/native/female/body17.blp |  |
| 18 | orange foncé (#392014) | custom/highmountain/native/female/body18.blp |  |
| 19 | orange (#4e3118) | custom/highmountain/native/female/body19.blp |  |
| 20 | orange (#432b1d) | custom/highmountain/native/female/body20.blp |  |
| 21 | gris foncé (#242325) | custom/highmountain/native/female/body21.blp |  |
| 22 | brun foncé (#342b24) | custom/highmountain/native/female/body22.blp |  |
| 23 | brun foncé (#2d1c1d) | custom/highmountain/native/female/body23.blp |  |
| 24 | brun (#4a2e25) | custom/highmountain/native/female/body24.blp |  |
| 25 | brun (#3f271e) | custom/highmountain/native/female/body25.blp |  |
| 26 | brun (#624835) | custom/highmountain/native/female/body26.blp |  |
| 27 | orange foncé (#3a1f13) | custom/highmountain/native/female/body27.blp |  |
| 28 | orange (#4f3117) | custom/highmountain/native/female/body28.blp |  |
| 29 | orange (#432a1c) | custom/highmountain/native/female/body29.blp |  |
| 30 | gris foncé (#242323) | custom/highmountain/native/female/body30.blp |  |
| 31 | brun foncé (#352a23) | custom/highmountain/native/female/body31.blp |  |
| 32 | brun foncé (#2e1c1b) | custom/highmountain/native/female/body32.blp |  |
| 33 | brun (#4b2d24) | custom/highmountain/native/female/body33.blp |  |
| 34 | brun (#40261c) | custom/highmountain/native/female/body34.blp |  |
| 35 | brun (#644834) | custom/highmountain/native/female/body35.blp |  |
| 36 | orange foncé (#3a1f12) | custom/highmountain/native/female/body36.blp |  |
| 37 | orange (#503016) | custom/highmountain/native/female/body37.blp |  |
| 38 | orange (#442a1b) | custom/highmountain/native/female/body38.blp |  |
| 39 | noir (#242223) | custom/highmountain/native/female/body39.blp |  |
| 40 | brun foncé (#362a23) | custom/highmountain/native/female/body40.blp |  |
| 41 | brun foncé (#2e1b1b) | custom/highmountain/native/female/body41.blp |  |
| 42 | brun (#4c2d23) | custom/highmountain/native/female/body42.blp |  |
| 43 | brun (#41261c) | custom/highmountain/native/female/body43.blp |  |
| 44 | brun (#654834) | custom/highmountain/native/female/body44.blp |  |
| 45 | orange foncé (#392012) | custom/highmountain/native/female/body45.blp |  |
| 46 | orange (#4f3116) | custom/highmountain/native/female/body46.blp |  |
| 47 | orange (#432b1b) | custom/highmountain/native/female/body47.blp |  |
| 48 | gris foncé (#242322) | custom/highmountain/native/female/body48.blp |  |
| 49 | brun foncé (#352b22) | custom/highmountain/native/female/body49.blp |  |
| 50 | brun foncé (#2d1c1b) | custom/highmountain/native/female/body50.blp |  |
| 51 | brun (#4a2e23) | custom/highmountain/native/female/body51.blp |  |
| 52 | brun (#3f271b) | custom/highmountain/native/female/body52.blp |  |
| 53 | brun (#624833) | custom/highmountain/native/female/body53.blp |  |
| 54 | orange foncé (#392012) | custom/highmountain/native/female/body54.blp |  |
| 55 | orange (#4e3116) | custom/highmountain/native/female/body55.blp |  |
| 56 | orange (#432b1b) | custom/highmountain/native/female/body56.blp |  |
| 57 | gris foncé (#242322) | custom/highmountain/native/female/body57.blp |  |
| 58 | brun foncé (#352b22) | custom/highmountain/native/female/body58.blp |  |
| 59 | brun foncé (#2d1c1b) | custom/highmountain/native/female/body59.blp |  |
| 60 | brun (#4a2e23) | custom/highmountain/native/female/body60.blp |  |
| 61 | brun (#3f271b) | custom/highmountain/native/female/body61.blp |  |
| 62 | brun (#624833) | custom/highmountain/native/female/body62.blp |  |
| 63 | orange foncé (#391f12) | custom/highmountain/native/female/body63.blp |  |
| 64 | orange (#4f3116) | custom/highmountain/native/female/body64.blp |  |
| 65 | orange (#432a1b) | custom/highmountain/native/female/body65.blp |  |
| 66 | noir (#242323) | custom/highmountain/native/female/body66.blp |  |
| 67 | brun foncé (#352a22) | custom/highmountain/native/female/body67.blp |  |
| 68 | brun foncé (#2e1c1a) | custom/highmountain/native/female/body68.blp |  |
| 69 | brun (#4b2e23) | custom/highmountain/native/female/body69.blp |  |
| 70 | brun (#40261c) | custom/highmountain/native/female/body70.blp |  |
| 71 | brun (#644834) | custom/highmountain/native/female/body71.blp |  |
| 72 | orange foncé (#3a1f12) | custom/highmountain/native/female/body72.blp |  |
| 73 | orange (#503016) | custom/highmountain/native/female/body73.blp |  |
| 74 | orange (#442a1b) | custom/highmountain/native/female/body74.blp |  |
| 75 | noir (#242223) | custom/highmountain/native/female/body75.blp |  |
| 76 | brun foncé (#362a23) | custom/highmountain/native/female/body76.blp |  |
| 77 | brun foncé (#2e1b1b) | custom/highmountain/native/female/body77.blp |  |
| 78 | brun (#4c2d23) | custom/highmountain/native/female/body78.blp |  |
| 79 | brun (#41261c) | custom/highmountain/native/female/body79.blp |  |
| 80 | brun (#654834) | custom/highmountain/native/female/body80.blp |  |
| 81 | orange foncé (#3c1e12) | custom/highmountain/native/female/body81.blp |  |
| 82 | orange (#512f16) | custom/highmountain/native/female/body82.blp |  |
| 83 | orange (#46291b) | custom/highmountain/native/female/body83.blp |  |
| 84 | gris foncé (#272122) | custom/highmountain/native/female/body84.blp |  |
| 85 | brun foncé (#372922) | custom/highmountain/native/female/body85.blp |  |
| 86 | brun foncé (#301a1a) | custom/highmountain/native/female/body86.blp |  |
| 87 | brun (#4d2c23) | custom/highmountain/native/female/body87.blp |  |
| 88 | orange (#42251b) | custom/highmountain/native/female/body88.blp |  |
| 89 | brun (#654632) | custom/highmountain/native/female/body89.blp |  |
| 90 | orange foncé (#3c1e12) | custom/highmountain/native/female/body90.blp |  |
| 91 | orange (#522f16) | custom/highmountain/native/female/body91.blp |  |
| 92 | orange (#46291b) | custom/highmountain/native/female/body92.blp |  |
| 93 | gris foncé (#272122) | custom/highmountain/native/female/body93.blp |  |
| 94 | brun foncé (#382921) | custom/highmountain/native/female/body94.blp |  |
| 95 | brun foncé (#311a1a) | custom/highmountain/native/female/body95.blp |  |
| 96 | brun (#4e2c22) | custom/highmountain/native/female/body96.blp |  |
| 97 | orange (#43251b) | custom/highmountain/native/female/body97.blp |  |
| 98 | brun (#664532) | custom/highmountain/native/female/body98.blp |  |
| 99 | orange foncé (#3b1f12) | custom/highmountain/native/female/body99.blp |  |
| 100 | orange (#513016) | custom/highmountain/native/female/body100.blp |  |
| 101 | orange (#44291b) | custom/highmountain/native/female/body101.blp |  |
| 102 | gris foncé (#262222) | custom/highmountain/native/female/body102.blp |  |
| 103 | brun foncé (#362922) | custom/highmountain/native/female/body103.blp |  |
| 104 | brun foncé (#2f1b1a) | custom/highmountain/native/female/body104.blp |  |
| 105 | brun (#4c2d23) | custom/highmountain/native/female/body105.blp |  |
| 106 | brun (#41261b) | custom/highmountain/native/female/body106.blp |  |
| 107 | brun (#654733) | custom/highmountain/native/female/body107.blp |  |

### Highmountain Tauren - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | custom/highmountain/native/male/facelower0_0.blp |  |
| 1 | visage | custom/highmountain/native/male/facelower1_0.blp |  |
| 2 | visage | custom/highmountain/native/male/facelower2_0.blp |  |
| 3 | visage | custom/highmountain/native/male/facelower3_0.blp |  |
| 4 | visage | custom/highmountain/native/male/facelower4_0.blp |  |

### Highmountain Tauren - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | custom/highmountain/native/female/facelower0_0.blp |  |
| 1 | visage | custom/highmountain/native/female/facelower1_0.blp |  |
| 2 | visage | custom/highmountain/native/female/facelower2_0.blp |  |
| 3 | visage | custom/highmountain/native/female/facelower3_0.blp |  |

### Highmountain Tauren - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 001 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |

### Highmountain Tauren - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 001 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |

### Highmountain Tauren - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 301 |  |
| 1 | variante | géoset 302 |  |
| 2 | variante | géoset 303 |  |
| 3 | variante | géoset 304 |  |
| 4 | variante | géoset 305 |  |
| 5 | variante | géoset 306 |  |
| 6 | variante | géoset 307 |  |
| 7 | variante | géoset 308 |  |
| 8 | variante | géoset 309 |  |
| 9 | variante | géoset 101, géoset 201, géoset 301 |  |
| 10 | variante | géoset 101, géoset 201, géoset 302 |  |
| 11 | variante | géoset 101, géoset 201, géoset 303 |  |
| 12 | variante | géoset 101, géoset 201, géoset 304 |  |
| 13 | variante | géoset 101, géoset 201, géoset 305 |  |
| 14 | variante | géoset 101, géoset 201, géoset 306 |  |
| 15 | variante | géoset 101, géoset 201, géoset 307 |  |
| 16 | variante | géoset 101, géoset 201, géoset 308 |  |
| 17 | variante | géoset 101, géoset 201, géoset 309 |  |
| 18 | variante | géoset 102, géoset 202, géoset 301 |  |
| 19 | variante | géoset 102, géoset 202, géoset 302 |  |
| 20 | variante | géoset 102, géoset 202, géoset 303 |  |
| 21 | variante | géoset 102, géoset 202, géoset 304 |  |
| 22 | variante | géoset 102, géoset 202, géoset 305 |  |
| 23 | variante | géoset 102, géoset 202, géoset 306 |  |
| 24 | variante | géoset 102, géoset 202, géoset 307 |  |
| 25 | variante | géoset 102, géoset 202, géoset 308 |  |
| 26 | variante | géoset 102, géoset 202, géoset 309 |  |
| 27 | variante | géoset 103, géoset 203, géoset 301 |  |
| 28 | variante | géoset 103, géoset 203, géoset 302 |  |
| 29 | variante | géoset 103, géoset 203, géoset 303 |  |
| 30 | variante | géoset 103, géoset 203, géoset 304 |  |
| 31 | variante | géoset 103, géoset 203, géoset 305 |  |
| 32 | variante | géoset 103, géoset 203, géoset 306 |  |
| 33 | variante | géoset 103, géoset 203, géoset 307 |  |
| 34 | variante | géoset 103, géoset 203, géoset 308 |  |
| 35 | variante | géoset 103, géoset 203, géoset 309 |  |
| 36 | variante | géoset 105, géoset 204, géoset 301 |  |
| 37 | variante | géoset 105, géoset 204, géoset 302 |  |
| 38 | variante | géoset 105, géoset 204, géoset 303 |  |
| 39 | variante | géoset 105, géoset 204, géoset 304 |  |
| 40 | variante | géoset 105, géoset 204, géoset 305 |  |
| 41 | variante | géoset 105, géoset 204, géoset 306 |  |
| 42 | variante | géoset 105, géoset 204, géoset 307 |  |
| 43 | variante | géoset 105, géoset 204, géoset 308 |  |
| 44 | variante | géoset 105, géoset 204, géoset 309 |  |
| 45 | variante | géoset 106, géoset 205, géoset 301 |  |
| 46 | variante | géoset 106, géoset 205, géoset 302 |  |
| 47 | variante | géoset 106, géoset 205, géoset 303 |  |
| 48 | variante | géoset 106, géoset 205, géoset 304 |  |
| 49 | variante | géoset 106, géoset 205, géoset 305 |  |
| 50 | variante | géoset 106, géoset 205, géoset 306 |  |
| 51 | variante | géoset 106, géoset 205, géoset 307 |  |
| 52 | variante | géoset 106, géoset 205, géoset 308 |  |
| 53 | variante | géoset 106, géoset 205, géoset 309 |  |
| 54 | variante | géoset 107, géoset 206, géoset 301 |  |
| 55 | variante | géoset 107, géoset 206, géoset 302 |  |
| 56 | variante | géoset 107, géoset 206, géoset 303 |  |
| 57 | variante | géoset 107, géoset 206, géoset 304 |  |
| 58 | variante | géoset 107, géoset 206, géoset 305 |  |
| 59 | variante | géoset 107, géoset 206, géoset 306 |  |
| 60 | variante | géoset 107, géoset 206, géoset 307 |  |
| 61 | variante | géoset 107, géoset 206, géoset 308 |  |
| 62 | variante | géoset 107, géoset 206, géoset 309 |  |
| 63 | variante | géoset 108, géoset 207, géoset 301 |  |
| 64 | variante | géoset 108, géoset 207, géoset 302 |  |
| 65 | variante | géoset 108, géoset 207, géoset 303 |  |
| 66 | variante | géoset 108, géoset 207, géoset 304 |  |
| 67 | variante | géoset 108, géoset 207, géoset 305 |  |
| 68 | variante | géoset 108, géoset 207, géoset 306 |  |
| 69 | variante | géoset 108, géoset 207, géoset 307 |  |
| 70 | variante | géoset 108, géoset 207, géoset 308 |  |
| 71 | variante | géoset 108, géoset 207, géoset 309 |  |
| 72 | variante | géoset 208, géoset 301 |  |
| 73 | variante | géoset 208, géoset 302 |  |
| 74 | variante | géoset 208, géoset 303 |  |
| 75 | variante | géoset 208, géoset 304 |  |
| 76 | variante | géoset 208, géoset 305 |  |
| 77 | variante | géoset 208, géoset 306 |  |
| 78 | variante | géoset 208, géoset 307 |  |
| 79 | variante | géoset 208, géoset 308 |  |
| 80 | variante | géoset 208, géoset 309 |  |

### Highmountain Tauren - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 301 |  |
| 1 | variante | géoset 302 |  |
| 2 | variante | géoset 303 |  |
| 3 | variante | géoset 304 |  |
| 4 | variante | géoset 305 |  |
| 5 | variante | géoset 306 |  |
| 6 | variante | géoset 307 |  |
| 7 | variante | géoset 308 |  |
| 8 | variante | géoset 101, géoset 201, géoset 301 |  |
| 9 | variante | géoset 101, géoset 201, géoset 302 |  |
| 10 | variante | géoset 101, géoset 201, géoset 303 |  |
| 11 | variante | géoset 101, géoset 201, géoset 304 |  |
| 12 | variante | géoset 101, géoset 201, géoset 305 |  |
| 13 | variante | géoset 101, géoset 201, géoset 306 |  |
| 14 | variante | géoset 101, géoset 201, géoset 307 |  |
| 15 | variante | géoset 101, géoset 201, géoset 308 |  |
| 16 | variante | géoset 102, géoset 202, géoset 301 |  |
| 17 | variante | géoset 102, géoset 202, géoset 302 |  |
| 18 | variante | géoset 102, géoset 202, géoset 303 |  |
| 19 | variante | géoset 102, géoset 202, géoset 304 |  |
| 20 | variante | géoset 102, géoset 202, géoset 305 |  |
| 21 | variante | géoset 102, géoset 202, géoset 306 |  |
| 22 | variante | géoset 102, géoset 202, géoset 307 |  |
| 23 | variante | géoset 102, géoset 202, géoset 308 |  |
| 24 | variante | géoset 103, géoset 203, géoset 301 |  |
| 25 | variante | géoset 103, géoset 203, géoset 302 |  |
| 26 | variante | géoset 103, géoset 203, géoset 303 |  |
| 27 | variante | géoset 103, géoset 203, géoset 304 |  |
| 28 | variante | géoset 103, géoset 203, géoset 305 |  |
| 29 | variante | géoset 103, géoset 203, géoset 306 |  |
| 30 | variante | géoset 103, géoset 203, géoset 307 |  |
| 31 | variante | géoset 103, géoset 203, géoset 308 |  |
| 32 | variante | géoset 204, géoset 301 |  |
| 33 | variante | géoset 204, géoset 302 |  |
| 34 | variante | géoset 204, géoset 303 |  |
| 35 | variante | géoset 204, géoset 304 |  |
| 36 | variante | géoset 204, géoset 305 |  |
| 37 | variante | géoset 204, géoset 306 |  |
| 38 | variante | géoset 204, géoset 307 |  |
| 39 | variante | géoset 204, géoset 308 |  |
| 40 | variante | géoset 205, géoset 301 |  |
| 41 | variante | géoset 205, géoset 302 |  |
| 42 | variante | géoset 205, géoset 303 |  |
| 43 | variante | géoset 205, géoset 304 |  |
| 44 | variante | géoset 205, géoset 305 |  |
| 45 | variante | géoset 205, géoset 306 |  |
| 46 | variante | géoset 205, géoset 307 |  |
| 47 | variante | géoset 205, géoset 308 |  |
| 48 | variante | géoset 206, géoset 301 |  |
| 49 | variante | géoset 206, géoset 302 |  |
| 50 | variante | géoset 206, géoset 303 |  |
| 51 | variante | géoset 206, géoset 304 |  |
| 52 | variante | géoset 206, géoset 305 |  |
| 53 | variante | géoset 206, géoset 306 |  |
| 54 | variante | géoset 206, géoset 307 |  |
| 55 | variante | géoset 206, géoset 308 |  |
| 56 | variante | géoset 207, géoset 301 |  |
| 57 | variante | géoset 207, géoset 302 |  |
| 58 | variante | géoset 207, géoset 303 |  |
| 59 | variante | géoset 207, géoset 304 |  |
| 60 | variante | géoset 207, géoset 305 |  |
| 61 | variante | géoset 207, géoset 306 |  |
| 62 | variante | géoset 207, géoset 307 |  |
| 63 | variante | géoset 207, géoset 308 |  |
| 64 | variante | géoset 208, géoset 301 |  |
| 65 | variante | géoset 208, géoset 302 |  |
| 66 | variante | géoset 208, géoset 303 |  |
| 67 | variante | géoset 208, géoset 304 |  |
| 68 | variante | géoset 208, géoset 305 |  |
| 69 | variante | géoset 208, géoset 306 |  |
| 70 | variante | géoset 208, géoset 307 |  |
| 71 | variante | géoset 208, géoset 308 |  |

## Lightforged Draenei (ID 15)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 224 / 224 | 224 / 224 |
| Visage (`face`) | 10 / 10 | 10 / 10 |
| Coiffure / cornes (`hair_style`) | 7 / 7 | 8 / 8 |
| Couleur de cheveux (`hair_color`) | 120 / 120 | 120 / 120 |
| Pilosité / traits du visage (`facial_style`) | 253 / 253 | 234 / 234 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Lightforged Draenei - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris (#6f656d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_00.blp |  |
| 1 | violet (#625b6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_01.blp |  |
| 2 | gris (#807e8a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_02.blp |  |
| 3 | beige (#837066) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_03.blp |  |
| 4 | brun (#634a47) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_04.blp |  |
| 5 | beige (#947b5f) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_05.blp |  |
| 6 | violet (#60656d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_06.blp |  |
| 7 | gris (#72696e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_00.blp |  |
| 8 | violet (#655e6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_01.blp |  |
| 9 | gris (#82818a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_02.blp |  |
| 10 | beige (#857366) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_03.blp |  |
| 11 | brun (#674e49) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_04.blp |  |
| 12 | beige (#967e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_05.blp |  |
| 13 | violet (#64686e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_06.blp |  |
| 14 | gris (#72686d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_00.blp |  |
| 15 | violet (#655e6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_01.blp |  |
| 16 | gris (#82808a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_02.blp |  |
| 17 | beige (#857266) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_03.blp |  |
| 18 | brun (#674e49) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_04.blp |  |
| 19 | beige (#967e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_05.blp |  |
| 20 | violet (#64686e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_06.blp |  |
| 21 | gris (#71676d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_00.blp |  |
| 22 | violet (#645d6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_01.blp |  |
| 23 | gris (#81808a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_02.blp |  |
| 24 | beige (#847166) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_03.blp |  |
| 25 | brun (#664d48) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_04.blp |  |
| 26 | beige (#957d60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_05.blp |  |
| 27 | violet (#62666d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_06.blp |  |
| 28 | gris (#716467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_00.blp |  |
| 29 | violet (#655b66) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_01.blp |  |
| 30 | gris (#817c82) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_02.blp |  |
| 31 | beige (#846e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_03.blp |  |
| 32 | brun (#674c44) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_04.blp |  |
| 33 | beige (#94795a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_05.blp |  |
| 34 | violet (#646467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_06.blp |  |
| 35 | gris (#736669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_00.blp |  |
| 36 | violet (#665c69) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_01.blp |  |
| 37 | gris (#827d84) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_02.blp |  |
| 38 | beige (#857062) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_03.blp |  |
| 39 | brun (#684d46) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_04.blp |  |
| 40 | beige (#957a5c) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_05.blp |  |
| 41 | violet (#656669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_06.blp |  |
| 42 | gris (#716467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_00.blp |  |
| 43 | violet (#655b67) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_01.blp |  |
| 44 | gris (#817c82) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_02.blp |  |
| 45 | beige (#846e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_03.blp |  |
| 46 | brun (#674c44) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_04.blp |  |
| 47 | beige (#93795a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_05.blp |  |
| 48 | violet (#646467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_06.blp |  |
| 49 | gris (#736669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_00.blp |  |
| 50 | violet (#665c69) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_01.blp |  |
| 51 | gris (#827d84) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_02.blp |  |
| 52 | beige (#857062) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_03.blp |  |
| 53 | brun (#684d46) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_04.blp |  |
| 54 | beige (#957a5c) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_05.blp |  |
| 55 | violet (#656569) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_06.blp |  |
| 56 | gris (#6f656d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_00.blp |  |
| 57 | violet (#625b6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_01.blp |  |
| 58 | gris (#807e8a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_02.blp |  |
| 59 | beige (#837066) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_03.blp |  |
| 60 | brun (#634a47) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_04.blp |  |
| 61 | beige (#947b5f) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_05.blp |  |
| 62 | violet (#60656d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_06.blp |  |
| 63 | gris (#72696e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_00.blp |  |
| 64 | violet (#655e6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_01.blp |  |
| 65 | gris (#82818a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_02.blp |  |
| 66 | beige (#857366) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_03.blp |  |
| 67 | brun (#674e49) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_04.blp |  |
| 68 | beige (#967e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_05.blp |  |
| 69 | violet (#64686e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_06.blp |  |
| 70 | gris (#72686d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_00.blp |  |
| 71 | violet (#655e6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_01.blp |  |
| 72 | gris (#82808a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_02.blp |  |
| 73 | beige (#857266) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_03.blp |  |
| 74 | brun (#674e49) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_04.blp |  |
| 75 | beige (#967e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_05.blp |  |
| 76 | violet (#64686e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_06.blp |  |
| 77 | gris (#71676d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_00.blp |  |
| 78 | violet (#645d6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_01.blp |  |
| 79 | gris (#81808a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_02.blp |  |
| 80 | beige (#847166) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_03.blp |  |
| 81 | brun (#664d48) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_04.blp |  |
| 82 | beige (#957d60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_05.blp |  |
| 83 | violet (#62666d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_06.blp |  |
| 84 | gris (#716467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_00.blp |  |
| 85 | violet (#655b66) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_01.blp |  |
| 86 | gris (#817c82) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_02.blp |  |
| 87 | beige (#846e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_03.blp |  |
| 88 | brun (#674c44) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_04.blp |  |
| 89 | beige (#94795a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_05.blp |  |
| 90 | violet (#646467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_06.blp |  |
| 91 | gris (#736669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_00.blp |  |
| 92 | violet (#665c69) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_01.blp |  |
| 93 | gris (#827d84) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_02.blp |  |
| 94 | beige (#857062) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_03.blp |  |
| 95 | brun (#684d46) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_04.blp |  |
| 96 | beige (#957a5c) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_05.blp |  |
| 97 | violet (#656669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_06.blp |  |
| 98 | gris (#716467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_00.blp |  |
| 99 | violet (#655b67) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_01.blp |  |
| 100 | gris (#817c82) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_02.blp |  |
| 101 | beige (#846e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_03.blp |  |
| 102 | brun (#674c44) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_04.blp |  |
| 103 | beige (#93795a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_05.blp |  |
| 104 | violet (#646467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_06.blp |  |
| 105 | gris (#736669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_00.blp |  |
| 106 | violet (#665c69) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_01.blp |  |
| 107 | gris (#827d84) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_02.blp |  |
| 108 | beige (#857062) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_03.blp |  |
| 109 | brun (#684d46) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_04.blp |  |
| 110 | beige (#957a5c) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_05.blp |  |
| 111 | violet (#656569) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_06.blp |  |
| 112 | gris (#6f656d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_00.blp |  |
| 113 | violet (#625b6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_01.blp |  |
| 114 | gris (#807e8a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_02.blp |  |
| 115 | beige (#837066) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_03.blp |  |
| 116 | brun (#634a47) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_04.blp |  |
| 117 | beige (#947b5f) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_05.blp |  |
| 118 | violet (#60656d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_06.blp |  |
| 119 | gris (#72696e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_00.blp |  |
| 120 | violet (#655e6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_01.blp |  |
| 121 | gris (#82818a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_02.blp |  |
| 122 | beige (#857366) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_03.blp |  |
| 123 | brun (#674e49) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_04.blp |  |
| 124 | beige (#967e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_05.blp |  |
| 125 | violet (#64686e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_06.blp |  |
| 126 | gris (#72686d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_00.blp |  |
| 127 | violet (#655e6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_01.blp |  |
| 128 | gris (#82808a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_02.blp |  |
| 129 | beige (#857266) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_03.blp |  |
| 130 | brun (#674e49) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_04.blp |  |
| 131 | beige (#967e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_05.blp |  |
| 132 | violet (#64686e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_06.blp |  |
| 133 | gris (#71676d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_00.blp |  |
| 134 | violet (#645d6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_01.blp |  |
| 135 | gris (#81808a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_02.blp |  |
| 136 | beige (#847166) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_03.blp |  |
| 137 | brun (#664d48) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_04.blp |  |
| 138 | beige (#957d60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_05.blp |  |
| 139 | violet (#62666d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_06.blp |  |
| 140 | gris (#716467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_00.blp |  |
| 141 | violet (#655b66) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_01.blp |  |
| 142 | gris (#817c82) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_02.blp |  |
| 143 | beige (#846e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_03.blp |  |
| 144 | brun (#674c44) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_04.blp |  |
| 145 | beige (#94795a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_05.blp |  |
| 146 | violet (#646467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_06.blp |  |
| 147 | gris (#736669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_00.blp |  |
| 148 | violet (#665c69) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_01.blp |  |
| 149 | gris (#827d84) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_02.blp |  |
| 150 | beige (#857062) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_03.blp |  |
| 151 | brun (#684d46) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_04.blp |  |
| 152 | beige (#957a5c) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_05.blp |  |
| 153 | violet (#656669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_06.blp |  |
| 154 | gris (#716467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_00.blp |  |
| 155 | violet (#655b67) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_01.blp |  |
| 156 | gris (#817c82) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_02.blp |  |
| 157 | beige (#846e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_03.blp |  |
| 158 | brun (#674c44) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_04.blp |  |
| 159 | beige (#93795a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_05.blp |  |
| 160 | violet (#646467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_06.blp |  |
| 161 | gris (#736669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_00.blp |  |
| 162 | violet (#665c69) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_01.blp |  |
| 163 | gris (#827d84) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_02.blp |  |
| 164 | beige (#857062) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_03.blp |  |
| 165 | brun (#684d46) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_04.blp |  |
| 166 | beige (#957a5c) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_05.blp |  |
| 167 | violet (#656569) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_06.blp |  |
| 168 | gris (#6f656d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_00.blp |  |
| 169 | violet (#625b6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_01.blp |  |
| 170 | gris (#807e8a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_02.blp |  |
| 171 | beige (#837066) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_03.blp |  |
| 172 | brun (#634a47) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_04.blp |  |
| 173 | beige (#947b5f) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_05.blp |  |
| 174 | violet (#60656d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin00_06.blp |  |
| 175 | gris (#72696e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_00.blp |  |
| 176 | violet (#655e6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_01.blp |  |
| 177 | gris (#82818a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_02.blp |  |
| 178 | beige (#857366) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_03.blp |  |
| 179 | brun (#674e49) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_04.blp |  |
| 180 | beige (#967e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_05.blp |  |
| 181 | violet (#64686e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin01_06.blp |  |
| 182 | gris (#72686d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_00.blp |  |
| 183 | violet (#655e6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_01.blp |  |
| 184 | gris (#82808a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_02.blp |  |
| 185 | beige (#857266) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_03.blp |  |
| 186 | brun (#674e49) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_04.blp |  |
| 187 | beige (#967e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_05.blp |  |
| 188 | violet (#64686e) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin02_06.blp |  |
| 189 | gris (#71676d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_00.blp |  |
| 190 | violet (#645d6d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_01.blp |  |
| 191 | gris (#81808a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_02.blp |  |
| 192 | beige (#847166) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_03.blp |  |
| 193 | brun (#664d48) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_04.blp |  |
| 194 | beige (#957d60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_05.blp |  |
| 195 | violet (#62666d) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin03_06.blp |  |
| 196 | gris (#716467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_00.blp |  |
| 197 | violet (#655b66) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_01.blp |  |
| 198 | gris (#817c82) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_02.blp |  |
| 199 | beige (#846e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_03.blp |  |
| 200 | brun (#674c44) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_04.blp |  |
| 201 | beige (#94795a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_05.blp |  |
| 202 | violet (#646467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin04_06.blp |  |
| 203 | gris (#736669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_00.blp |  |
| 204 | violet (#665c69) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_01.blp |  |
| 205 | gris (#827d84) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_02.blp |  |
| 206 | beige (#857062) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_03.blp |  |
| 207 | brun (#684d46) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_04.blp |  |
| 208 | beige (#957a5c) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_05.blp |  |
| 209 | violet (#656669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin05_06.blp |  |
| 210 | gris (#716467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_00.blp |  |
| 211 | violet (#655b67) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_01.blp |  |
| 212 | gris (#817c82) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_02.blp |  |
| 213 | beige (#846e60) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_03.blp |  |
| 214 | brun (#674c44) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_04.blp |  |
| 215 | beige (#93795a) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_05.blp |  |
| 216 | violet (#646467) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin06_06.blp |  |
| 217 | gris (#736669) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_00.blp |  |
| 218 | violet (#665c69) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_01.blp |  |
| 219 | gris (#827d84) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_02.blp |  |
| 220 | beige (#857062) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_03.blp |  |
| 221 | brun (#684d46) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_04.blp |  |
| 222 | beige (#957a5c) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_05.blp |  |
| 223 | violet (#656569) | Character/LightForgedDraenei/Male/lightforgeddraeneimaleskin07_06.blp |  |

### Lightforged Draenei - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | gris (#827e85) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_00.blp |  |
| 1 | gris (#757782) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_01.blp |  |
| 2 | gris (#95979a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_02.blp |  |
| 3 | beige (#9d8e7f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_03.blp |  |
| 4 | beige (#7b6356) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_04.blp |  |
| 5 | beige (#a79470) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_05.blp |  |
| 6 | vert (#718380) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_06.blp |  |
| 7 | gris (#858284) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_00.blp |  |
| 8 | gris (#797a82) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_01.blp |  |
| 9 | gris (#979a9a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_02.blp |  |
| 10 | beige (#a0917f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_03.blp |  |
| 11 | beige (#7e6757) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_04.blp |  |
| 12 | beige (#a99670) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_05.blp |  |
| 13 | gris (#758680) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_06.blp |  |
| 14 | gris (#838084) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_00.blp |  |
| 15 | gris (#777882) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_01.blp |  |
| 16 | gris (#96989a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_02.blp |  |
| 17 | beige (#9e8f7f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_03.blp |  |
| 18 | beige (#7c6556) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_04.blp |  |
| 19 | beige (#a89570) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_05.blp |  |
| 20 | gris (#738480) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_06.blp |  |
| 21 | gris (#858184) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_00.blp |  |
| 22 | gris (#787982) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_01.blp |  |
| 23 | gris (#97999a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_02.blp |  |
| 24 | beige (#9f907f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_03.blp |  |
| 25 | beige (#7e6657) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_04.blp |  |
| 26 | beige (#a99670) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_05.blp |  |
| 27 | gris (#748580) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_06.blp |  |
| 28 | gris (#847b7a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_00.blp |  |
| 29 | gris (#787478) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_01.blp |  |
| 30 | gris (#95928f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_02.blp |  |
| 31 | beige (#9c8975) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_03.blp |  |
| 32 | beige (#7d6250) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_04.blp |  |
| 33 | beige (#a58e67) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_05.blp |  |
| 34 | vert (#747e76) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_06.blp |  |
| 35 | gris (#847c7e) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_00.blp |  |
| 36 | gris (#78757c) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_01.blp |  |
| 37 | gris (#959392) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_02.blp |  |
| 38 | beige (#9c8a78) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_03.blp |  |
| 39 | beige (#7d6353) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_04.blp |  |
| 40 | beige (#a6906b) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_05.blp |  |
| 41 | vert (#74807a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_06.blp |  |
| 42 | gris (#847b7a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_00.blp |  |
| 43 | gris (#787478) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_01.blp |  |
| 44 | gris (#95928f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_02.blp |  |
| 45 | beige (#9c8975) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_03.blp |  |
| 46 | beige (#7d6250) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_04.blp |  |
| 47 | beige (#a58e67) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_05.blp |  |
| 48 | vert (#747e76) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_06.blp |  |
| 49 | gris (#847c7e) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_00.blp |  |
| 50 | gris (#78757c) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_01.blp |  |
| 51 | gris (#959392) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_02.blp |  |
| 52 | beige (#9c8a78) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_03.blp |  |
| 53 | beige (#7d6353) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_04.blp |  |
| 54 | beige (#a6906b) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_05.blp |  |
| 55 | vert (#74807a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_06.blp |  |
| 56 | gris (#827e85) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_00.blp |  |
| 57 | gris (#757782) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_01.blp |  |
| 58 | gris (#95979a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_02.blp |  |
| 59 | beige (#9d8e7f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_03.blp |  |
| 60 | beige (#7b6356) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_04.blp |  |
| 61 | beige (#a79470) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_05.blp |  |
| 62 | vert (#718380) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_06.blp |  |
| 63 | gris (#858284) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_00.blp |  |
| 64 | gris (#797a82) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_01.blp |  |
| 65 | gris (#979a9a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_02.blp |  |
| 66 | beige (#a0917f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_03.blp |  |
| 67 | beige (#7e6757) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_04.blp |  |
| 68 | beige (#a99670) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_05.blp |  |
| 69 | gris (#758680) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_06.blp |  |
| 70 | gris (#838084) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_00.blp |  |
| 71 | gris (#777882) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_01.blp |  |
| 72 | gris (#96989a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_02.blp |  |
| 73 | beige (#9e8f7f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_03.blp |  |
| 74 | beige (#7c6556) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_04.blp |  |
| 75 | beige (#a89570) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_05.blp |  |
| 76 | gris (#738480) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_06.blp |  |
| 77 | gris (#858184) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_00.blp |  |
| 78 | gris (#787982) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_01.blp |  |
| 79 | gris (#97999a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_02.blp |  |
| 80 | beige (#9f907f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_03.blp |  |
| 81 | beige (#7e6657) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_04.blp |  |
| 82 | beige (#a99670) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_05.blp |  |
| 83 | gris (#748580) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_06.blp |  |
| 84 | gris (#847b7a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_00.blp |  |
| 85 | gris (#787478) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_01.blp |  |
| 86 | gris (#95928f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_02.blp |  |
| 87 | beige (#9c8975) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_03.blp |  |
| 88 | beige (#7d6250) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_04.blp |  |
| 89 | beige (#a58e67) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_05.blp |  |
| 90 | vert (#747e76) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_06.blp |  |
| 91 | gris (#847c7e) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_00.blp |  |
| 92 | gris (#78757c) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_01.blp |  |
| 93 | gris (#959392) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_02.blp |  |
| 94 | beige (#9c8a78) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_03.blp |  |
| 95 | beige (#7d6353) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_04.blp |  |
| 96 | beige (#a6906b) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_05.blp |  |
| 97 | vert (#74807a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_06.blp |  |
| 98 | gris (#847b7a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_00.blp |  |
| 99 | gris (#787478) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_01.blp |  |
| 100 | gris (#95928f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_02.blp |  |
| 101 | beige (#9c8975) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_03.blp |  |
| 102 | beige (#7d6250) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_04.blp |  |
| 103 | beige (#a58e67) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_05.blp |  |
| 104 | vert (#747e76) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_06.blp |  |
| 105 | gris (#847c7e) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_00.blp |  |
| 106 | gris (#78757c) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_01.blp |  |
| 107 | gris (#959392) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_02.blp |  |
| 108 | beige (#9c8a78) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_03.blp |  |
| 109 | beige (#7d6353) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_04.blp |  |
| 110 | beige (#a6906b) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_05.blp |  |
| 111 | vert (#74807a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_06.blp |  |
| 112 | gris (#827e85) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_00.blp |  |
| 113 | gris (#757782) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_01.blp |  |
| 114 | gris (#95979a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_02.blp |  |
| 115 | beige (#9d8e7f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_03.blp |  |
| 116 | beige (#7b6356) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_04.blp |  |
| 117 | beige (#a79470) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_05.blp |  |
| 118 | vert (#718380) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_06.blp |  |
| 119 | gris (#858284) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_00.blp |  |
| 120 | gris (#797a82) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_01.blp |  |
| 121 | gris (#979a9a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_02.blp |  |
| 122 | beige (#a0917f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_03.blp |  |
| 123 | beige (#7e6757) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_04.blp |  |
| 124 | beige (#a99670) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_05.blp |  |
| 125 | gris (#758680) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_06.blp |  |
| 126 | gris (#838084) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_00.blp |  |
| 127 | gris (#777882) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_01.blp |  |
| 128 | gris (#96989a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_02.blp |  |
| 129 | beige (#9e8f7f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_03.blp |  |
| 130 | beige (#7c6556) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_04.blp |  |
| 131 | beige (#a89570) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_05.blp |  |
| 132 | gris (#738480) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_06.blp |  |
| 133 | gris (#858184) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_00.blp |  |
| 134 | gris (#787982) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_01.blp |  |
| 135 | gris (#97999a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_02.blp |  |
| 136 | beige (#9f907f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_03.blp |  |
| 137 | beige (#7e6657) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_04.blp |  |
| 138 | beige (#a99670) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_05.blp |  |
| 139 | gris (#748580) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_06.blp |  |
| 140 | gris (#847b7a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_00.blp |  |
| 141 | gris (#787478) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_01.blp |  |
| 142 | gris (#95928f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_02.blp |  |
| 143 | beige (#9c8975) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_03.blp |  |
| 144 | beige (#7d6250) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_04.blp |  |
| 145 | beige (#a58e67) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_05.blp |  |
| 146 | vert (#747e76) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_06.blp |  |
| 147 | gris (#847c7e) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_00.blp |  |
| 148 | gris (#78757c) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_01.blp |  |
| 149 | gris (#959392) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_02.blp |  |
| 150 | beige (#9c8a78) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_03.blp |  |
| 151 | beige (#7d6353) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_04.blp |  |
| 152 | beige (#a6906b) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_05.blp |  |
| 153 | vert (#74807a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_06.blp |  |
| 154 | gris (#847b7a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_00.blp |  |
| 155 | gris (#787478) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_01.blp |  |
| 156 | gris (#95928f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_02.blp |  |
| 157 | beige (#9c8975) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_03.blp |  |
| 158 | beige (#7d6250) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_04.blp |  |
| 159 | beige (#a58e67) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_05.blp |  |
| 160 | vert (#747e76) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_06.blp |  |
| 161 | gris (#847c7e) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_00.blp |  |
| 162 | gris (#78757c) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_01.blp |  |
| 163 | gris (#959392) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_02.blp |  |
| 164 | beige (#9c8a78) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_03.blp |  |
| 165 | beige (#7d6353) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_04.blp |  |
| 166 | beige (#a6906b) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_05.blp |  |
| 167 | vert (#74807a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_06.blp |  |
| 168 | gris (#827e85) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_00.blp |  |
| 169 | gris (#757782) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_01.blp |  |
| 170 | gris (#95979a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_02.blp |  |
| 171 | beige (#9d8e7f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_03.blp |  |
| 172 | beige (#7b6356) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_04.blp |  |
| 173 | beige (#a79470) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_05.blp |  |
| 174 | vert (#718380) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin00_06.blp |  |
| 175 | gris (#858284) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_00.blp |  |
| 176 | gris (#797a82) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_01.blp |  |
| 177 | gris (#979a9a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_02.blp |  |
| 178 | beige (#a0917f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_03.blp |  |
| 179 | beige (#7e6757) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_04.blp |  |
| 180 | beige (#a99670) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_05.blp |  |
| 181 | gris (#758680) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin01_06.blp |  |
| 182 | gris (#838084) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_00.blp |  |
| 183 | gris (#777882) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_01.blp |  |
| 184 | gris (#96989a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_02.blp |  |
| 185 | beige (#9e8f7f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_03.blp |  |
| 186 | beige (#7c6556) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_04.blp |  |
| 187 | beige (#a89570) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_05.blp |  |
| 188 | gris (#738480) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin02_06.blp |  |
| 189 | gris (#858184) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_00.blp |  |
| 190 | gris (#787982) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_01.blp |  |
| 191 | gris (#97999a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_02.blp |  |
| 192 | beige (#9f907f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_03.blp |  |
| 193 | beige (#7e6657) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_04.blp |  |
| 194 | beige (#a99670) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_05.blp |  |
| 195 | gris (#748580) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin03_06.blp |  |
| 196 | gris (#847b7a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_00.blp |  |
| 197 | gris (#787478) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_01.blp |  |
| 198 | gris (#95928f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_02.blp |  |
| 199 | beige (#9c8975) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_03.blp |  |
| 200 | beige (#7d6250) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_04.blp |  |
| 201 | beige (#a58e67) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_05.blp |  |
| 202 | vert (#747e76) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin04_06.blp |  |
| 203 | gris (#847c7e) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_00.blp |  |
| 204 | gris (#78757c) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_01.blp |  |
| 205 | gris (#959392) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_02.blp |  |
| 206 | beige (#9c8a78) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_03.blp |  |
| 207 | beige (#7d6353) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_04.blp |  |
| 208 | beige (#a6906b) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_05.blp |  |
| 209 | vert (#74807a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin05_06.blp |  |
| 210 | gris (#847b7a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_00.blp |  |
| 211 | gris (#787478) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_01.blp |  |
| 212 | gris (#95928f) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_02.blp |  |
| 213 | beige (#9c8975) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_03.blp |  |
| 214 | beige (#7d6250) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_04.blp |  |
| 215 | beige (#a58e67) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_05.blp |  |
| 216 | vert (#747e76) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin06_06.blp |  |
| 217 | gris (#847c7e) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_00.blp |  |
| 218 | gris (#78757c) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_01.blp |  |
| 219 | gris (#959392) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_02.blp |  |
| 220 | beige (#9c8a78) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_03.blp |  |
| 221 | beige (#7d6353) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_04.blp |  |
| 222 | beige (#a6906b) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_05.blp |  |
| 223 | vert (#74807a) | Character/LightForgedDraenei/female/lightforgeddraeneifemaleskin07_06.blp |  |

### Lightforged Draenei - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower00_00.blp |  |
| 1 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower01_00.blp |  |
| 2 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower02_00.blp |  |
| 3 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower03_00.blp |  |
| 4 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower04_00.blp |  |
| 5 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower05_00.blp |  |
| 6 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower06_00.blp |  |
| 7 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower07_00.blp |  |
| 8 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower08_00.blp |  |
| 9 | visage | Character/LightForgedDraenei/Male/lightforgeddraeneimalefacelower09_00.blp |  |

### Lightforged Draenei - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower00_00.blp |  |
| 1 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower01_00.blp |  |
| 2 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower02_00.blp |  |
| 3 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower03_00.blp |  |
| 4 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower04_00.blp |  |
| 5 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower05_00.blp |  |
| 6 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower06_00.blp |  |
| 7 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower07_00.blp |  |
| 8 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower08_00.blp |  |
| 9 | visage | Character/LightForgedDraenei/female/lightforgeddraeneifemalefacelower09_00.blp |  |

### Lightforged Draenei - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 002 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | aucune (crâne nu) | géoset 000 |  |

### Lightforged Draenei - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante, crâne visible | géoset 001 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |

### Lightforged Draenei - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#9a7e5c) | character/lightforgeddraenei/lightforgeddraeneihair00_00.blp |  |
| 1 | orange (#917858) | character/lightforgeddraenei/lightforgeddraeneihair00_01.blp |  |
| 2 | orange (#907552) | character/lightforgeddraenei/lightforgeddraeneihair00_02.blp |  |
| 3 | orange (#926c3e) | character/lightforgeddraenei/lightforgeddraeneihair00_03.blp |  |
| 4 | orange (#9d7b5d) | character/lightforgeddraenei/lightforgeddraeneihair00_04.blp |  |
| 5 | orange (#855e33) | character/lightforgeddraenei/lightforgeddraeneihair00_05.blp |  |
| 6 | orange (#79573e) | character/lightforgeddraenei/lightforgeddraeneihair00_06.blp |  |
| 7 | orange (#986e42) | character/lightforgeddraenei/lightforgeddraeneihair00_07.blp |  |
| 8 | orange (#916a53) | character/lightforgeddraenei/lightforgeddraeneihair00_08.blp |  |
| 9 | orange (#96774d) | character/lightforgeddraenei/lightforgeddraeneihair00_09.blp |  |
| 10 | orange (#9a8469) | character/lightforgeddraenei/lightforgeddraeneihair01_00.blp |  |
| 11 | orange (#907e64) | character/lightforgeddraenei/lightforgeddraeneihair01_01.blp |  |
| 12 | orange (#907c5e) | character/lightforgeddraenei/lightforgeddraeneihair01_02.blp |  |
| 13 | orange (#92734b) | character/lightforgeddraenei/lightforgeddraeneihair01_03.blp |  |
| 14 | orange (#9c826a) | character/lightforgeddraenei/lightforgeddraeneihair01_04.blp |  |
| 15 | orange (#856540) | character/lightforgeddraenei/lightforgeddraeneihair01_05.blp |  |
| 16 | orange (#795e4c) | character/lightforgeddraenei/lightforgeddraeneihair01_06.blp |  |
| 17 | orange (#98754f) | character/lightforgeddraenei/lightforgeddraeneihair01_07.blp |  |
| 18 | orange (#90705f) | character/lightforgeddraenei/lightforgeddraeneihair01_08.blp |  |
| 19 | orange (#967d5a) | character/lightforgeddraenei/lightforgeddraeneihair01_09.blp |  |
| 20 | orange (#937d6a) | character/lightforgeddraenei/lightforgeddraeneihair02_00.blp |  |
| 21 | orange (#8a7765) | character/lightforgeddraenei/lightforgeddraeneihair02_01.blp |  |
| 22 | orange (#8a745f) | character/lightforgeddraenei/lightforgeddraeneihair02_02.blp |  |
| 23 | orange (#8b6b4c) | character/lightforgeddraenei/lightforgeddraeneihair02_03.blp |  |
| 24 | orange (#967a6a) | character/lightforgeddraenei/lightforgeddraeneihair02_04.blp |  |
| 25 | orange (#7e5d40) | character/lightforgeddraenei/lightforgeddraeneihair02_05.blp |  |
| 26 | orange (#72564b) | character/lightforgeddraenei/lightforgeddraeneihair02_06.blp |  |
| 27 | orange (#916d4f) | character/lightforgeddraenei/lightforgeddraeneihair02_07.blp |  |
| 28 | orange (#8a6960) | character/lightforgeddraenei/lightforgeddraeneihair02_08.blp |  |
| 29 | orange (#8f765b) | character/lightforgeddraenei/lightforgeddraeneihair02_09.blp |  |
| 30 | orange (#978773) | character/lightforgeddraenei/lightforgeddraeneihair03_00.blp |  |
| 31 | orange (#8d816e) | character/lightforgeddraenei/lightforgeddraeneihair03_01.blp |  |
| 32 | orange (#8d7e68) | character/lightforgeddraenei/lightforgeddraeneihair03_02.blp |  |
| 33 | beige (#8f7556) | character/lightforgeddraenei/lightforgeddraeneihair03_03.blp |  |
| 34 | orange (#998474) | character/lightforgeddraenei/lightforgeddraeneihair03_04.blp |  |
| 35 | orange (#82674a) | character/lightforgeddraenei/lightforgeddraeneihair03_05.blp |  |
| 36 | beige (#756055) | character/lightforgeddraenei/lightforgeddraeneihair03_06.blp |  |
| 37 | beige (#947759) | character/lightforgeddraenei/lightforgeddraeneihair03_07.blp |  |
| 38 | beige (#8d7369) | character/lightforgeddraenei/lightforgeddraeneihair03_08.blp |  |
| 39 | beige (#938064) | character/lightforgeddraenei/lightforgeddraeneihair03_09.blp |  |
| 40 | beige (#8f8474) | character/lightforgeddraenei/lightforgeddraeneihair04_00.blp |  |
| 41 | beige (#857e6f) | character/lightforgeddraenei/lightforgeddraeneihair04_01.blp |  |
| 42 | beige (#857b69) | character/lightforgeddraenei/lightforgeddraeneihair04_02.blp |  |
| 43 | beige (#877256) | character/lightforgeddraenei/lightforgeddraeneihair04_03.blp |  |
| 44 | beige (#918174) | character/lightforgeddraenei/lightforgeddraeneihair04_04.blp |  |
| 45 | beige (#7a644a) | character/lightforgeddraenei/lightforgeddraeneihair04_05.blp |  |
| 46 | beige (#6d5d56) | character/lightforgeddraenei/lightforgeddraeneihair04_06.blp |  |
| 47 | beige (#8c7459) | character/lightforgeddraenei/lightforgeddraeneihair04_07.blp |  |
| 48 | beige (#856f6a) | character/lightforgeddraenei/lightforgeddraeneihair04_08.blp |  |
| 49 | beige (#8a7c65) | character/lightforgeddraenei/lightforgeddraeneihair04_09.blp |  |
| 50 | jaune (#93876b) | character/lightforgeddraenei/lightforgeddraeneihair05_00.blp |  |
| 51 | jaune (#8a8166) | character/lightforgeddraenei/lightforgeddraeneihair05_01.blp |  |
| 52 | jaune (#897f60) | character/lightforgeddraenei/lightforgeddraeneihair05_02.blp |  |
| 53 | orange (#8b754d) | character/lightforgeddraenei/lightforgeddraeneihair05_03.blp |  |
| 54 | jaune (#96846c) | character/lightforgeddraenei/lightforgeddraeneihair05_04.blp |  |
| 55 | orange (#7e6841) | character/lightforgeddraenei/lightforgeddraeneihair05_05.blp |  |
| 56 | jaune (#72604d) | character/lightforgeddraenei/lightforgeddraeneihair05_06.blp |  |
| 57 | orange (#917751) | character/lightforgeddraenei/lightforgeddraeneihair05_07.blp |  |
| 58 | jaune (#8a7361) | character/lightforgeddraenei/lightforgeddraeneihair05_08.blp |  |
| 59 | jaune (#8f805c) | character/lightforgeddraenei/lightforgeddraeneihair05_09.blp |  |
| 60 | orange (#997c5d) | character/lightforgeddraenei/lightforgeddraeneihair06_00.blp |  |
| 61 | orange (#8f7658) | character/lightforgeddraenei/lightforgeddraeneihair06_01.blp |  |
| 62 | orange (#8f7452) | character/lightforgeddraenei/lightforgeddraeneihair06_02.blp |  |
| 63 | orange (#916a3f) | character/lightforgeddraenei/lightforgeddraeneihair06_03.blp |  |
| 64 | orange (#9b795d) | character/lightforgeddraenei/lightforgeddraeneihair06_04.blp |  |
| 65 | orange (#845d33) | character/lightforgeddraenei/lightforgeddraeneihair06_05.blp |  |
| 66 | orange (#77553e) | character/lightforgeddraenei/lightforgeddraeneihair06_06.blp |  |
| 67 | orange (#966d42) | character/lightforgeddraenei/lightforgeddraeneihair06_07.blp |  |
| 68 | orange (#8f6853) | character/lightforgeddraenei/lightforgeddraeneihair06_08.blp |  |
| 69 | orange (#94754e) | character/lightforgeddraenei/lightforgeddraeneihair06_09.blp |  |
| 70 | orange (#98836a) | character/lightforgeddraenei/lightforgeddraeneihair07_00.blp |  |
| 71 | orange (#8f7d65) | character/lightforgeddraenei/lightforgeddraeneihair07_01.blp |  |
| 72 | orange (#8e7b5f) | character/lightforgeddraenei/lightforgeddraeneihair07_02.blp |  |
| 73 | orange (#90714c) | character/lightforgeddraenei/lightforgeddraeneihair07_03.blp |  |
| 74 | orange (#9b806b) | character/lightforgeddraenei/lightforgeddraeneihair07_04.blp |  |
| 75 | orange (#836340) | character/lightforgeddraenei/lightforgeddraeneihair07_05.blp |  |
| 76 | orange (#775c4b) | character/lightforgeddraenei/lightforgeddraeneihair07_06.blp |  |
| 77 | orange (#96734f) | character/lightforgeddraenei/lightforgeddraeneihair07_07.blp |  |
| 78 | orange (#8f6f60) | character/lightforgeddraenei/lightforgeddraeneihair07_08.blp |  |
| 79 | orange (#947c5a) | character/lightforgeddraenei/lightforgeddraeneihair07_09.blp |  |
| 80 | orange (#927b6a) | character/lightforgeddraenei/lightforgeddraeneihair08_00.blp |  |
| 81 | orange (#897565) | character/lightforgeddraenei/lightforgeddraeneihair08_01.blp |  |
| 82 | orange (#887360) | character/lightforgeddraenei/lightforgeddraeneihair08_02.blp |  |
| 83 | orange (#8a6a4d) | character/lightforgeddraenei/lightforgeddraeneihair08_03.blp |  |
| 84 | orange (#94786b) | character/lightforgeddraenei/lightforgeddraeneihair08_04.blp |  |
| 85 | orange (#7d5c41) | character/lightforgeddraenei/lightforgeddraeneihair08_05.blp |  |
| 86 | orange (#71544c) | character/lightforgeddraenei/lightforgeddraeneihair08_06.blp |  |
| 87 | orange (#906b50) | character/lightforgeddraenei/lightforgeddraeneihair08_07.blp |  |
| 88 | orange (#896760) | character/lightforgeddraenei/lightforgeddraeneihair08_08.blp |  |
| 89 | orange (#8e745b) | character/lightforgeddraenei/lightforgeddraeneihair08_09.blp |  |
| 90 | orange (#958573) | character/lightforgeddraenei/lightforgeddraeneihair09_00.blp |  |
| 91 | orange (#8c7f6f) | character/lightforgeddraenei/lightforgeddraeneihair09_01.blp |  |
| 92 | orange (#8b7d69) | character/lightforgeddraenei/lightforgeddraeneihair09_02.blp |  |
| 93 | beige (#8d7456) | character/lightforgeddraenei/lightforgeddraeneihair09_03.blp |  |
| 94 | orange (#988374) | character/lightforgeddraenei/lightforgeddraeneihair09_04.blp |  |
| 95 | orange (#80664a) | character/lightforgeddraenei/lightforgeddraeneihair09_05.blp |  |
| 96 | beige (#745e55) | character/lightforgeddraenei/lightforgeddraeneihair09_06.blp |  |
| 97 | beige (#937659) | character/lightforgeddraenei/lightforgeddraeneihair09_07.blp |  |
| 98 | beige (#8c716a) | character/lightforgeddraenei/lightforgeddraeneihair09_08.blp |  |
| 99 | beige (#917e65) | character/lightforgeddraenei/lightforgeddraeneihair09_09.blp |  |
| 100 | beige (#8d8274) | character/lightforgeddraenei/lightforgeddraeneihair10_00.blp |  |
| 101 | beige (#847c70) | character/lightforgeddraenei/lightforgeddraeneihair10_01.blp |  |
| 102 | beige (#837a6a) | character/lightforgeddraenei/lightforgeddraeneihair10_02.blp |  |
| 103 | beige (#857057) | character/lightforgeddraenei/lightforgeddraeneihair10_03.blp |  |
| 104 | beige (#907f75) | character/lightforgeddraenei/lightforgeddraeneihair10_04.blp |  |
| 105 | beige (#78634b) | character/lightforgeddraenei/lightforgeddraeneihair10_05.blp |  |
| 106 | brun (#6c5b56) | character/lightforgeddraenei/lightforgeddraeneihair10_06.blp |  |
| 107 | beige (#8b725a) | character/lightforgeddraenei/lightforgeddraeneihair10_07.blp |  |
| 108 | beige (#846e6a) | character/lightforgeddraenei/lightforgeddraeneihair10_08.blp |  |
| 109 | beige (#897b65) | character/lightforgeddraenei/lightforgeddraeneihair10_09.blp |  |
| 110 | orange (#92866b) | character/lightforgeddraenei/lightforgeddraeneihair11_00.blp |  |
| 111 | jaune (#888067) | character/lightforgeddraenei/lightforgeddraeneihair11_01.blp |  |
| 112 | orange (#887d61) | character/lightforgeddraenei/lightforgeddraeneihair11_02.blp |  |
| 113 | orange (#8a744e) | character/lightforgeddraenei/lightforgeddraeneihair11_03.blp |  |
| 114 | jaune (#94836c) | character/lightforgeddraenei/lightforgeddraeneihair11_04.blp |  |
| 115 | orange (#7d6642) | character/lightforgeddraenei/lightforgeddraeneihair11_05.blp |  |
| 116 | jaune (#705f4d) | character/lightforgeddraenei/lightforgeddraeneihair11_06.blp |  |
| 117 | orange (#8f7651) | character/lightforgeddraenei/lightforgeddraeneihair11_07.blp |  |
| 118 | jaune (#887262) | character/lightforgeddraenei/lightforgeddraeneihair11_08.blp |  |
| 119 | jaune (#8d7e5c) | character/lightforgeddraenei/lightforgeddraeneihair11_09.blp |  |

### Lightforged Draenei - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#9a7e5c) | character/lightforgeddraenei/lightforgeddraeneihair00_00.blp |  |
| 1 | orange (#917858) | character/lightforgeddraenei/lightforgeddraeneihair00_01.blp |  |
| 2 | orange (#907552) | character/lightforgeddraenei/lightforgeddraeneihair00_02.blp |  |
| 3 | orange (#926c3e) | character/lightforgeddraenei/lightforgeddraeneihair00_03.blp |  |
| 4 | orange (#9d7b5d) | character/lightforgeddraenei/lightforgeddraeneihair00_04.blp |  |
| 5 | orange (#855e33) | character/lightforgeddraenei/lightforgeddraeneihair00_05.blp |  |
| 6 | orange (#79573e) | character/lightforgeddraenei/lightforgeddraeneihair00_06.blp |  |
| 7 | orange (#986e42) | character/lightforgeddraenei/lightforgeddraeneihair00_07.blp |  |
| 8 | orange (#916a53) | character/lightforgeddraenei/lightforgeddraeneihair00_08.blp |  |
| 9 | orange (#96774d) | character/lightforgeddraenei/lightforgeddraeneihair00_09.blp |  |
| 10 | orange (#9a8469) | character/lightforgeddraenei/lightforgeddraeneihair01_00.blp |  |
| 11 | orange (#907e64) | character/lightforgeddraenei/lightforgeddraeneihair01_01.blp |  |
| 12 | orange (#907c5e) | character/lightforgeddraenei/lightforgeddraeneihair01_02.blp |  |
| 13 | orange (#92734b) | character/lightforgeddraenei/lightforgeddraeneihair01_03.blp |  |
| 14 | orange (#9c826a) | character/lightforgeddraenei/lightforgeddraeneihair01_04.blp |  |
| 15 | orange (#856540) | character/lightforgeddraenei/lightforgeddraeneihair01_05.blp |  |
| 16 | orange (#795e4c) | character/lightforgeddraenei/lightforgeddraeneihair01_06.blp |  |
| 17 | orange (#98754f) | character/lightforgeddraenei/lightforgeddraeneihair01_07.blp |  |
| 18 | orange (#90705f) | character/lightforgeddraenei/lightforgeddraeneihair01_08.blp |  |
| 19 | orange (#967d5a) | character/lightforgeddraenei/lightforgeddraeneihair01_09.blp |  |
| 20 | orange (#937d6a) | character/lightforgeddraenei/lightforgeddraeneihair02_00.blp |  |
| 21 | orange (#8a7765) | character/lightforgeddraenei/lightforgeddraeneihair02_01.blp |  |
| 22 | orange (#8a745f) | character/lightforgeddraenei/lightforgeddraeneihair02_02.blp |  |
| 23 | orange (#8b6b4c) | character/lightforgeddraenei/lightforgeddraeneihair02_03.blp |  |
| 24 | orange (#967a6a) | character/lightforgeddraenei/lightforgeddraeneihair02_04.blp |  |
| 25 | orange (#7e5d40) | character/lightforgeddraenei/lightforgeddraeneihair02_05.blp |  |
| 26 | orange (#72564b) | character/lightforgeddraenei/lightforgeddraeneihair02_06.blp |  |
| 27 | orange (#916d4f) | character/lightforgeddraenei/lightforgeddraeneihair02_07.blp |  |
| 28 | orange (#8a6960) | character/lightforgeddraenei/lightforgeddraeneihair02_08.blp |  |
| 29 | orange (#8f765b) | character/lightforgeddraenei/lightforgeddraeneihair02_09.blp |  |
| 30 | orange (#978773) | character/lightforgeddraenei/lightforgeddraeneihair03_00.blp |  |
| 31 | orange (#8d816e) | character/lightforgeddraenei/lightforgeddraeneihair03_01.blp |  |
| 32 | orange (#8d7e68) | character/lightforgeddraenei/lightforgeddraeneihair03_02.blp |  |
| 33 | beige (#8f7556) | character/lightforgeddraenei/lightforgeddraeneihair03_03.blp |  |
| 34 | orange (#998474) | character/lightforgeddraenei/lightforgeddraeneihair03_04.blp |  |
| 35 | orange (#82674a) | character/lightforgeddraenei/lightforgeddraeneihair03_05.blp |  |
| 36 | beige (#756055) | character/lightforgeddraenei/lightforgeddraeneihair03_06.blp |  |
| 37 | beige (#947759) | character/lightforgeddraenei/lightforgeddraeneihair03_07.blp |  |
| 38 | beige (#8d7369) | character/lightforgeddraenei/lightforgeddraeneihair03_08.blp |  |
| 39 | beige (#938064) | character/lightforgeddraenei/lightforgeddraeneihair03_09.blp |  |
| 40 | beige (#8f8474) | character/lightforgeddraenei/lightforgeddraeneihair04_00.blp |  |
| 41 | beige (#857e6f) | character/lightforgeddraenei/lightforgeddraeneihair04_01.blp |  |
| 42 | beige (#857b69) | character/lightforgeddraenei/lightforgeddraeneihair04_02.blp |  |
| 43 | beige (#877256) | character/lightforgeddraenei/lightforgeddraeneihair04_03.blp |  |
| 44 | beige (#918174) | character/lightforgeddraenei/lightforgeddraeneihair04_04.blp |  |
| 45 | beige (#7a644a) | character/lightforgeddraenei/lightforgeddraeneihair04_05.blp |  |
| 46 | beige (#6d5d56) | character/lightforgeddraenei/lightforgeddraeneihair04_06.blp |  |
| 47 | beige (#8c7459) | character/lightforgeddraenei/lightforgeddraeneihair04_07.blp |  |
| 48 | beige (#856f6a) | character/lightforgeddraenei/lightforgeddraeneihair04_08.blp |  |
| 49 | beige (#8a7c65) | character/lightforgeddraenei/lightforgeddraeneihair04_09.blp |  |
| 50 | jaune (#93876b) | character/lightforgeddraenei/lightforgeddraeneihair05_00.blp |  |
| 51 | jaune (#8a8166) | character/lightforgeddraenei/lightforgeddraeneihair05_01.blp |  |
| 52 | jaune (#897f60) | character/lightforgeddraenei/lightforgeddraeneihair05_02.blp |  |
| 53 | orange (#8b754d) | character/lightforgeddraenei/lightforgeddraeneihair05_03.blp |  |
| 54 | jaune (#96846c) | character/lightforgeddraenei/lightforgeddraeneihair05_04.blp |  |
| 55 | orange (#7e6841) | character/lightforgeddraenei/lightforgeddraeneihair05_05.blp |  |
| 56 | jaune (#72604d) | character/lightforgeddraenei/lightforgeddraeneihair05_06.blp |  |
| 57 | orange (#917751) | character/lightforgeddraenei/lightforgeddraeneihair05_07.blp |  |
| 58 | jaune (#8a7361) | character/lightforgeddraenei/lightforgeddraeneihair05_08.blp |  |
| 59 | jaune (#8f805c) | character/lightforgeddraenei/lightforgeddraeneihair05_09.blp |  |
| 60 | orange (#997c5d) | character/lightforgeddraenei/lightforgeddraeneihair06_00.blp |  |
| 61 | orange (#8f7658) | character/lightforgeddraenei/lightforgeddraeneihair06_01.blp |  |
| 62 | orange (#8f7452) | character/lightforgeddraenei/lightforgeddraeneihair06_02.blp |  |
| 63 | orange (#916a3f) | character/lightforgeddraenei/lightforgeddraeneihair06_03.blp |  |
| 64 | orange (#9b795d) | character/lightforgeddraenei/lightforgeddraeneihair06_04.blp |  |
| 65 | orange (#845d33) | character/lightforgeddraenei/lightforgeddraeneihair06_05.blp |  |
| 66 | orange (#77553e) | character/lightforgeddraenei/lightforgeddraeneihair06_06.blp |  |
| 67 | orange (#966d42) | character/lightforgeddraenei/lightforgeddraeneihair06_07.blp |  |
| 68 | orange (#8f6853) | character/lightforgeddraenei/lightforgeddraeneihair06_08.blp |  |
| 69 | orange (#94754e) | character/lightforgeddraenei/lightforgeddraeneihair06_09.blp |  |
| 70 | orange (#98836a) | character/lightforgeddraenei/lightforgeddraeneihair07_00.blp |  |
| 71 | orange (#8f7d65) | character/lightforgeddraenei/lightforgeddraeneihair07_01.blp |  |
| 72 | orange (#8e7b5f) | character/lightforgeddraenei/lightforgeddraeneihair07_02.blp |  |
| 73 | orange (#90714c) | character/lightforgeddraenei/lightforgeddraeneihair07_03.blp |  |
| 74 | orange (#9b806b) | character/lightforgeddraenei/lightforgeddraeneihair07_04.blp |  |
| 75 | orange (#836340) | character/lightforgeddraenei/lightforgeddraeneihair07_05.blp |  |
| 76 | orange (#775c4b) | character/lightforgeddraenei/lightforgeddraeneihair07_06.blp |  |
| 77 | orange (#96734f) | character/lightforgeddraenei/lightforgeddraeneihair07_07.blp |  |
| 78 | orange (#8f6f60) | character/lightforgeddraenei/lightforgeddraeneihair07_08.blp |  |
| 79 | orange (#947c5a) | character/lightforgeddraenei/lightforgeddraeneihair07_09.blp |  |
| 80 | orange (#927b6a) | character/lightforgeddraenei/lightforgeddraeneihair08_00.blp |  |
| 81 | orange (#897565) | character/lightforgeddraenei/lightforgeddraeneihair08_01.blp |  |
| 82 | orange (#887360) | character/lightforgeddraenei/lightforgeddraeneihair08_02.blp |  |
| 83 | orange (#8a6a4d) | character/lightforgeddraenei/lightforgeddraeneihair08_03.blp |  |
| 84 | orange (#94786b) | character/lightforgeddraenei/lightforgeddraeneihair08_04.blp |  |
| 85 | orange (#7d5c41) | character/lightforgeddraenei/lightforgeddraeneihair08_05.blp |  |
| 86 | orange (#71544c) | character/lightforgeddraenei/lightforgeddraeneihair08_06.blp |  |
| 87 | orange (#906b50) | character/lightforgeddraenei/lightforgeddraeneihair08_07.blp |  |
| 88 | orange (#896760) | character/lightforgeddraenei/lightforgeddraeneihair08_08.blp |  |
| 89 | orange (#8e745b) | character/lightforgeddraenei/lightforgeddraeneihair08_09.blp |  |
| 90 | orange (#958573) | character/lightforgeddraenei/lightforgeddraeneihair09_00.blp |  |
| 91 | orange (#8c7f6f) | character/lightforgeddraenei/lightforgeddraeneihair09_01.blp |  |
| 92 | orange (#8b7d69) | character/lightforgeddraenei/lightforgeddraeneihair09_02.blp |  |
| 93 | beige (#8d7456) | character/lightforgeddraenei/lightforgeddraeneihair09_03.blp |  |
| 94 | orange (#988374) | character/lightforgeddraenei/lightforgeddraeneihair09_04.blp |  |
| 95 | orange (#80664a) | character/lightforgeddraenei/lightforgeddraeneihair09_05.blp |  |
| 96 | beige (#745e55) | character/lightforgeddraenei/lightforgeddraeneihair09_06.blp |  |
| 97 | beige (#937659) | character/lightforgeddraenei/lightforgeddraeneihair09_07.blp |  |
| 98 | beige (#8c716a) | character/lightforgeddraenei/lightforgeddraeneihair09_08.blp |  |
| 99 | beige (#917e65) | character/lightforgeddraenei/lightforgeddraeneihair09_09.blp |  |
| 100 | beige (#8d8274) | character/lightforgeddraenei/lightforgeddraeneihair10_00.blp |  |
| 101 | beige (#847c70) | character/lightforgeddraenei/lightforgeddraeneihair10_01.blp |  |
| 102 | beige (#837a6a) | character/lightforgeddraenei/lightforgeddraeneihair10_02.blp |  |
| 103 | beige (#857057) | character/lightforgeddraenei/lightforgeddraeneihair10_03.blp |  |
| 104 | beige (#907f75) | character/lightforgeddraenei/lightforgeddraeneihair10_04.blp |  |
| 105 | beige (#78634b) | character/lightforgeddraenei/lightforgeddraeneihair10_05.blp |  |
| 106 | brun (#6c5b56) | character/lightforgeddraenei/lightforgeddraeneihair10_06.blp |  |
| 107 | beige (#8b725a) | character/lightforgeddraenei/lightforgeddraeneihair10_07.blp |  |
| 108 | beige (#846e6a) | character/lightforgeddraenei/lightforgeddraeneihair10_08.blp |  |
| 109 | beige (#897b65) | character/lightforgeddraenei/lightforgeddraeneihair10_09.blp |  |
| 110 | orange (#92866b) | character/lightforgeddraenei/lightforgeddraeneihair11_00.blp |  |
| 111 | jaune (#888067) | character/lightforgeddraenei/lightforgeddraeneihair11_01.blp |  |
| 112 | orange (#887d61) | character/lightforgeddraenei/lightforgeddraeneihair11_02.blp |  |
| 113 | orange (#8a744e) | character/lightforgeddraenei/lightforgeddraeneihair11_03.blp |  |
| 114 | jaune (#94836c) | character/lightforgeddraenei/lightforgeddraeneihair11_04.blp |  |
| 115 | orange (#7d6642) | character/lightforgeddraenei/lightforgeddraeneihair11_05.blp |  |
| 116 | jaune (#705f4d) | character/lightforgeddraenei/lightforgeddraeneihair11_06.blp |  |
| 117 | orange (#8f7651) | character/lightforgeddraenei/lightforgeddraeneihair11_07.blp |  |
| 118 | jaune (#887262) | character/lightforgeddraenei/lightforgeddraeneihair11_08.blp |  |
| 119 | jaune (#8d7e5c) | character/lightforgeddraenei/lightforgeddraeneihair11_09.blp |  |

### Lightforged Draenei - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 112, géoset 207, géoset 302 |  |
| 1 | variante | géoset 102, géoset 207, géoset 302 |  |
| 2 | variante | géoset 103, géoset 207, géoset 302 |  |
| 3 | variante | géoset 104, géoset 207, géoset 302 |  |
| 4 | variante | géoset 105, géoset 207, géoset 302 |  |
| 5 | variante | géoset 106, géoset 207, géoset 302 |  |
| 6 | variante | géoset 107, géoset 207, géoset 302 |  |
| 7 | variante | géoset 108, géoset 207, géoset 302 |  |
| 8 | variante | géoset 109, géoset 207, géoset 302 |  |
| 9 | variante | géoset 110, géoset 207, géoset 302 |  |
| 10 | variante | géoset 111, géoset 207, géoset 302 |  |
| 11 | variante | géoset 112, géoset 202, géoset 302 |  |
| 12 | variante | géoset 102, géoset 202, géoset 302 |  |
| 13 | variante | géoset 103, géoset 202, géoset 302 |  |
| 14 | variante | géoset 104, géoset 202, géoset 302 |  |
| 15 | variante | géoset 105, géoset 202, géoset 302 |  |
| 16 | variante | géoset 106, géoset 202, géoset 302 |  |
| 17 | variante | géoset 107, géoset 202, géoset 302 |  |
| 18 | variante | géoset 108, géoset 202, géoset 302 |  |
| 19 | variante | géoset 109, géoset 202, géoset 302 |  |
| 20 | variante | géoset 110, géoset 202, géoset 302 |  |
| 21 | variante | géoset 111, géoset 202, géoset 302 |  |
| 22 | variante | géoset 112, géoset 203, géoset 302 |  |
| 23 | variante | géoset 102, géoset 203, géoset 302 |  |
| 24 | variante | géoset 103, géoset 203, géoset 302 |  |
| 25 | variante | géoset 104, géoset 203, géoset 302 |  |
| 26 | variante | géoset 105, géoset 203, géoset 302 |  |
| 27 | variante | géoset 106, géoset 203, géoset 302 |  |
| 28 | variante | géoset 107, géoset 203, géoset 302 |  |
| 29 | variante | géoset 108, géoset 203, géoset 302 |  |
| 30 | variante | géoset 109, géoset 203, géoset 302 |  |
| 31 | variante | géoset 110, géoset 203, géoset 302 |  |
| 32 | variante | géoset 111, géoset 203, géoset 302 |  |
| 33 | variante | géoset 112, géoset 204, géoset 302 |  |
| 34 | variante | géoset 102, géoset 204, géoset 302 |  |
| 35 | variante | géoset 103, géoset 204, géoset 302 |  |
| 36 | variante | géoset 104, géoset 204, géoset 302 |  |
| 37 | variante | géoset 105, géoset 204, géoset 302 |  |
| 38 | variante | géoset 106, géoset 204, géoset 302 |  |
| 39 | variante | géoset 107, géoset 204, géoset 302 |  |
| 40 | variante | géoset 108, géoset 204, géoset 302 |  |
| 41 | variante | géoset 109, géoset 204, géoset 302 |  |
| 42 | variante | géoset 110, géoset 204, géoset 302 |  |
| 43 | variante | géoset 111, géoset 204, géoset 302 |  |
| 44 | variante | géoset 112, géoset 205, géoset 302 |  |
| 45 | variante | géoset 102, géoset 205, géoset 302 |  |
| 46 | variante | géoset 103, géoset 205, géoset 302 |  |
| 47 | variante | géoset 104, géoset 205, géoset 302 |  |
| 48 | variante | géoset 105, géoset 205, géoset 302 |  |
| 49 | variante | géoset 106, géoset 205, géoset 302 |  |
| 50 | variante | géoset 107, géoset 205, géoset 302 |  |
| 51 | variante | géoset 108, géoset 205, géoset 302 |  |
| 52 | variante | géoset 109, géoset 205, géoset 302 |  |
| 53 | variante | géoset 110, géoset 205, géoset 302 |  |
| 54 | variante | géoset 111, géoset 205, géoset 302 |  |
| 55 | variante | géoset 112, géoset 206, géoset 302 |  |
| 56 | variante | géoset 102, géoset 206, géoset 302 |  |
| 57 | variante | géoset 103, géoset 206, géoset 302 |  |
| 58 | variante | géoset 104, géoset 206, géoset 302 |  |
| 59 | variante | géoset 105, géoset 206, géoset 302 |  |
| 60 | variante | géoset 106, géoset 206, géoset 302 |  |
| 61 | variante | géoset 107, géoset 206, géoset 302 |  |
| 62 | variante | géoset 108, géoset 206, géoset 302 |  |
| 63 | variante | géoset 109, géoset 206, géoset 302 |  |
| 64 | variante | géoset 110, géoset 206, géoset 302 |  |
| 65 | variante | géoset 111, géoset 206, géoset 302 |  |
| 66 | variante | géoset 112, géoset 207, géoset 303 |  |
| 67 | variante | géoset 102, géoset 207, géoset 303 |  |
| 68 | variante | géoset 103, géoset 207, géoset 303 |  |
| 69 | variante | géoset 104, géoset 207, géoset 303 |  |
| 70 | variante | géoset 105, géoset 207, géoset 303 |  |
| 71 | variante | géoset 106, géoset 207, géoset 303 |  |
| 72 | variante | géoset 107, géoset 207, géoset 303 |  |
| 73 | variante | géoset 108, géoset 207, géoset 303 |  |
| 74 | variante | géoset 109, géoset 207, géoset 303 |  |
| 75 | variante | géoset 110, géoset 207, géoset 303 |  |
| 76 | variante | géoset 111, géoset 207, géoset 303 |  |
| 77 | variante | géoset 112, géoset 202, géoset 303 |  |
| 78 | variante | géoset 102, géoset 202, géoset 303 |  |
| 79 | variante | géoset 103, géoset 202, géoset 303 |  |
| 80 | variante | géoset 104, géoset 202, géoset 303 |  |
| 81 | variante | géoset 105, géoset 202, géoset 303 |  |
| 82 | variante | géoset 106, géoset 202, géoset 303 |  |
| 83 | variante | géoset 107, géoset 202, géoset 303 |  |
| 84 | variante | géoset 108, géoset 202, géoset 303 |  |
| 85 | variante | géoset 109, géoset 202, géoset 303 |  |
| 86 | variante | géoset 110, géoset 202, géoset 303 |  |
| 87 | variante | géoset 111, géoset 202, géoset 303 |  |
| 88 | variante | géoset 112, géoset 203, géoset 303 |  |
| 89 | variante | géoset 102, géoset 203, géoset 303 |  |
| 90 | variante | géoset 103, géoset 203, géoset 303 |  |
| 91 | variante | géoset 104, géoset 203, géoset 303 |  |
| 92 | variante | géoset 105, géoset 203, géoset 303 |  |
| 93 | variante | géoset 106, géoset 203, géoset 303 |  |
| 94 | variante | géoset 107, géoset 203, géoset 303 |  |
| 95 | variante | géoset 108, géoset 203, géoset 303 |  |
| 96 | variante | géoset 109, géoset 203, géoset 303 |  |
| 97 | variante | géoset 110, géoset 203, géoset 303 |  |
| 98 | variante | géoset 111, géoset 203, géoset 303 |  |
| 99 | variante | géoset 112, géoset 204, géoset 303 |  |
| 100 | variante | géoset 102, géoset 204, géoset 303 |  |
| 101 | variante | géoset 103, géoset 204, géoset 303 |  |
| 102 | variante | géoset 104, géoset 204, géoset 303 |  |
| 103 | variante | géoset 105, géoset 204, géoset 303 |  |
| 104 | variante | géoset 106, géoset 204, géoset 303 |  |
| 105 | variante | géoset 107, géoset 204, géoset 303 |  |
| 106 | variante | géoset 108, géoset 204, géoset 303 |  |
| 107 | variante | géoset 109, géoset 204, géoset 303 |  |
| 108 | variante | géoset 110, géoset 204, géoset 303 |  |
| 109 | variante | géoset 111, géoset 204, géoset 303 |  |
| 110 | variante | géoset 112, géoset 205, géoset 303 |  |
| 111 | variante | géoset 102, géoset 205, géoset 303 |  |
| 112 | variante | géoset 103, géoset 205, géoset 303 |  |
| 113 | variante | géoset 104, géoset 205, géoset 303 |  |
| 114 | variante | géoset 105, géoset 205, géoset 303 |  |
| 115 | variante | géoset 106, géoset 205, géoset 303 |  |
| 116 | variante | géoset 107, géoset 205, géoset 303 |  |
| 117 | variante | géoset 108, géoset 205, géoset 303 |  |
| 118 | variante | géoset 109, géoset 205, géoset 303 |  |
| 119 | variante | géoset 110, géoset 205, géoset 303 |  |
| 120 | variante | géoset 111, géoset 205, géoset 303 |  |
| 121 | variante | géoset 112, géoset 206, géoset 303 |  |
| 122 | variante | géoset 102, géoset 206, géoset 303 |  |
| 123 | variante | géoset 103, géoset 206, géoset 303 |  |
| 124 | variante | géoset 104, géoset 206, géoset 303 |  |
| 125 | variante | géoset 105, géoset 206, géoset 303 |  |
| 126 | variante | géoset 106, géoset 206, géoset 303 |  |
| 127 | variante | géoset 107, géoset 206, géoset 303 |  |
| 128 | variante | géoset 108, géoset 206, géoset 303 |  |
| 129 | variante | géoset 109, géoset 206, géoset 303 |  |
| 130 | variante | géoset 110, géoset 206, géoset 303 |  |
| 131 | variante | géoset 111, géoset 206, géoset 303 |  |
| 132 | variante | géoset 112, géoset 207, géoset 304 |  |
| 133 | variante | géoset 102, géoset 207, géoset 304 |  |
| 134 | variante | géoset 103, géoset 207, géoset 304 |  |
| 135 | variante | géoset 104, géoset 207, géoset 304 |  |
| 136 | variante | géoset 105, géoset 207, géoset 304 |  |
| 137 | variante | géoset 106, géoset 207, géoset 304 |  |
| 138 | variante | géoset 107, géoset 207, géoset 304 |  |
| 139 | variante | géoset 108, géoset 207, géoset 304 |  |
| 140 | variante | géoset 109, géoset 207, géoset 304 |  |
| 141 | variante | géoset 110, géoset 207, géoset 304 |  |
| 142 | variante | géoset 111, géoset 207, géoset 304 |  |
| 143 | variante | géoset 112, géoset 202, géoset 304 |  |
| 144 | variante | géoset 102, géoset 202, géoset 304 |  |
| 145 | variante | géoset 103, géoset 202, géoset 304 |  |
| 146 | variante | géoset 104, géoset 202, géoset 304 |  |
| 147 | variante | géoset 105, géoset 202, géoset 304 |  |
| 148 | variante | géoset 106, géoset 202, géoset 304 |  |
| 149 | variante | géoset 107, géoset 202, géoset 304 |  |
| 150 | variante | géoset 108, géoset 202, géoset 304 |  |
| 151 | variante | géoset 109, géoset 202, géoset 304 |  |
| 152 | variante | géoset 110, géoset 202, géoset 304 |  |
| 153 | variante | géoset 111, géoset 202, géoset 304 |  |
| 154 | variante | géoset 112, géoset 203, géoset 304 |  |
| 155 | variante | géoset 102, géoset 203, géoset 304 |  |
| 156 | variante | géoset 103, géoset 203, géoset 304 |  |
| 157 | variante | géoset 104, géoset 203, géoset 304 |  |
| 158 | variante | géoset 105, géoset 203, géoset 304 |  |
| 159 | variante | géoset 106, géoset 203, géoset 304 |  |
| 160 | variante | géoset 107, géoset 203, géoset 304 |  |
| 161 | variante | géoset 108, géoset 203, géoset 304 |  |
| 162 | variante | géoset 109, géoset 203, géoset 304 |  |
| 163 | variante | géoset 110, géoset 203, géoset 304 |  |
| 164 | variante | géoset 111, géoset 203, géoset 304 |  |
| 165 | variante | géoset 112, géoset 204, géoset 304 |  |
| 166 | variante | géoset 102, géoset 204, géoset 304 |  |
| 167 | variante | géoset 103, géoset 204, géoset 304 |  |
| 168 | variante | géoset 104, géoset 204, géoset 304 |  |
| 169 | variante | géoset 105, géoset 204, géoset 304 |  |
| 170 | variante | géoset 106, géoset 204, géoset 304 |  |
| 171 | variante | géoset 107, géoset 204, géoset 304 |  |
| 172 | variante | géoset 108, géoset 204, géoset 304 |  |
| 173 | variante | géoset 109, géoset 204, géoset 304 |  |
| 174 | variante | géoset 110, géoset 204, géoset 304 |  |
| 175 | variante | géoset 111, géoset 204, géoset 304 |  |
| 176 | variante | géoset 112, géoset 205, géoset 304 |  |
| 177 | variante | géoset 102, géoset 205, géoset 304 |  |
| 178 | variante | géoset 103, géoset 205, géoset 304 |  |
| 179 | variante | géoset 104, géoset 205, géoset 304 |  |
| 180 | variante | géoset 105, géoset 205, géoset 304 |  |
| 181 | variante | géoset 106, géoset 205, géoset 304 |  |
| 182 | variante | géoset 107, géoset 205, géoset 304 |  |
| 183 | variante | géoset 108, géoset 205, géoset 304 |  |
| 184 | variante | géoset 109, géoset 205, géoset 304 |  |
| 185 | variante | géoset 110, géoset 205, géoset 304 |  |
| 186 | variante | géoset 111, géoset 205, géoset 304 |  |
| 187 | variante | géoset 112, géoset 206, géoset 304 |  |
| 188 | variante | géoset 102, géoset 206, géoset 304 |  |
| 189 | variante | géoset 103, géoset 206, géoset 304 |  |
| 190 | variante | géoset 104, géoset 206, géoset 304 |  |
| 191 | variante | géoset 105, géoset 206, géoset 304 |  |
| 192 | variante | géoset 106, géoset 206, géoset 304 |  |
| 193 | variante | géoset 107, géoset 206, géoset 304 |  |
| 194 | variante | géoset 108, géoset 206, géoset 304 |  |
| 195 | variante | géoset 109, géoset 206, géoset 304 |  |
| 196 | variante | géoset 110, géoset 206, géoset 304 |  |
| 197 | variante | géoset 111, géoset 206, géoset 304 |  |
| 198 | variante | géoset 112, géoset 207, géoset 305 |  |
| 199 | variante | géoset 102, géoset 207, géoset 305 |  |
| 200 | variante | géoset 103, géoset 207, géoset 305 |  |
| 201 | variante | géoset 104, géoset 207, géoset 305 |  |
| 202 | variante | géoset 105, géoset 207, géoset 305 |  |
| 203 | variante | géoset 106, géoset 207, géoset 305 |  |
| 204 | variante | géoset 107, géoset 207, géoset 305 |  |
| 205 | variante | géoset 108, géoset 207, géoset 305 |  |
| 206 | variante | géoset 109, géoset 207, géoset 305 |  |
| 207 | variante | géoset 110, géoset 207, géoset 305 |  |
| 208 | variante | géoset 111, géoset 207, géoset 305 |  |
| 209 | variante | géoset 112, géoset 202, géoset 305 |  |
| 210 | variante | géoset 102, géoset 202, géoset 305 |  |
| 211 | variante | géoset 103, géoset 202, géoset 305 |  |
| 212 | variante | géoset 104, géoset 202, géoset 305 |  |
| 213 | variante | géoset 105, géoset 202, géoset 305 |  |
| 214 | variante | géoset 106, géoset 202, géoset 305 |  |
| 215 | variante | géoset 107, géoset 202, géoset 305 |  |
| 216 | variante | géoset 108, géoset 202, géoset 305 |  |
| 217 | variante | géoset 109, géoset 202, géoset 305 |  |
| 218 | variante | géoset 110, géoset 202, géoset 305 |  |
| 219 | variante | géoset 111, géoset 202, géoset 305 |  |
| 220 | variante | géoset 112, géoset 203, géoset 305 |  |
| 221 | variante | géoset 102, géoset 203, géoset 305 |  |
| 222 | variante | géoset 103, géoset 203, géoset 305 |  |
| 223 | variante | géoset 104, géoset 203, géoset 305 |  |
| 224 | variante | géoset 105, géoset 203, géoset 305 |  |
| 225 | variante | géoset 106, géoset 203, géoset 305 |  |
| 226 | variante | géoset 107, géoset 203, géoset 305 |  |
| 227 | variante | géoset 108, géoset 203, géoset 305 |  |
| 228 | variante | géoset 109, géoset 203, géoset 305 |  |
| 229 | variante | géoset 110, géoset 203, géoset 305 |  |
| 230 | variante | géoset 111, géoset 203, géoset 305 |  |
| 231 | variante | géoset 112, géoset 204, géoset 305 |  |
| 232 | variante | géoset 102, géoset 204, géoset 305 |  |
| 233 | variante | géoset 103, géoset 204, géoset 305 |  |
| 234 | variante | géoset 104, géoset 204, géoset 305 |  |
| 235 | variante | géoset 105, géoset 204, géoset 305 |  |
| 236 | variante | géoset 106, géoset 204, géoset 305 |  |
| 237 | variante | géoset 107, géoset 204, géoset 305 |  |
| 238 | variante | géoset 108, géoset 204, géoset 305 |  |
| 239 | variante | géoset 109, géoset 204, géoset 305 |  |
| 240 | variante | géoset 110, géoset 204, géoset 305 |  |
| 241 | variante | géoset 111, géoset 204, géoset 305 |  |
| 242 | variante | géoset 112, géoset 205, géoset 305 |  |
| 243 | variante | géoset 102, géoset 205, géoset 305 |  |
| 244 | variante | géoset 103, géoset 205, géoset 305 |  |
| 245 | variante | géoset 104, géoset 205, géoset 305 |  |
| 246 | variante | géoset 105, géoset 205, géoset 305 |  |
| 247 | variante | géoset 106, géoset 205, géoset 305 |  |
| 248 | variante | géoset 107, géoset 205, géoset 305 |  |
| 249 | variante | géoset 108, géoset 205, géoset 305 |  |
| 250 | variante | géoset 109, géoset 205, géoset 305 |  |
| 251 | variante | géoset 110, géoset 205, géoset 305 |  |
| 252 | variante | géoset 111, géoset 205, géoset 305 |  |

### Lightforged Draenei - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102, géoset 201, géoset 302 |  |
| 1 | variante | géoset 103, géoset 201, géoset 302 |  |
| 2 | variante | géoset 104, géoset 201, géoset 302 |  |
| 3 | variante | géoset 105, géoset 201, géoset 302 |  |
| 4 | variante | géoset 106, géoset 201, géoset 302 |  |
| 5 | variante | géoset 107, géoset 201, géoset 302 |  |
| 6 | variante | géoset 108, géoset 201, géoset 302 |  |
| 7 | variante | géoset 109, géoset 201, géoset 302 |  |
| 8 | variante | géoset 110, géoset 201, géoset 302 |  |
| 9 | variante | géoset 111, géoset 201, géoset 302 |  |
| 10 | variante | géoset 112, géoset 201, géoset 302 |  |
| 11 | variante | géoset 113, géoset 201, géoset 302 |  |
| 12 | variante | géoset 114, géoset 201, géoset 302 |  |
| 13 | variante | géoset 102, géoset 202, géoset 302 |  |
| 14 | variante | géoset 103, géoset 202, géoset 302 |  |
| 15 | variante | géoset 104, géoset 202, géoset 302 |  |
| 16 | variante | géoset 105, géoset 202, géoset 302 |  |
| 17 | variante | géoset 106, géoset 202, géoset 302 |  |
| 18 | variante | géoset 107, géoset 202, géoset 302 |  |
| 19 | variante | géoset 108, géoset 202, géoset 302 |  |
| 20 | variante | géoset 109, géoset 202, géoset 302 |  |
| 21 | variante | géoset 110, géoset 202, géoset 302 |  |
| 22 | variante | géoset 111, géoset 202, géoset 302 |  |
| 23 | variante | géoset 112, géoset 202, géoset 302 |  |
| 24 | variante | géoset 113, géoset 202, géoset 302 |  |
| 25 | variante | géoset 114, géoset 202, géoset 302 |  |
| 26 | variante | géoset 102, géoset 203, géoset 302 |  |
| 27 | variante | géoset 103, géoset 203, géoset 302 |  |
| 28 | variante | géoset 104, géoset 203, géoset 302 |  |
| 29 | variante | géoset 105, géoset 203, géoset 302 |  |
| 30 | variante | géoset 106, géoset 203, géoset 302 |  |
| 31 | variante | géoset 107, géoset 203, géoset 302 |  |
| 32 | variante | géoset 108, géoset 203, géoset 302 |  |
| 33 | variante | géoset 109, géoset 203, géoset 302 |  |
| 34 | variante | géoset 110, géoset 203, géoset 302 |  |
| 35 | variante | géoset 111, géoset 203, géoset 302 |  |
| 36 | variante | géoset 112, géoset 203, géoset 302 |  |
| 37 | variante | géoset 113, géoset 203, géoset 302 |  |
| 38 | variante | géoset 114, géoset 203, géoset 302 |  |
| 39 | variante | géoset 102, géoset 204, géoset 302 |  |
| 40 | variante | géoset 103, géoset 204, géoset 302 |  |
| 41 | variante | géoset 104, géoset 204, géoset 302 |  |
| 42 | variante | géoset 105, géoset 204, géoset 302 |  |
| 43 | variante | géoset 106, géoset 204, géoset 302 |  |
| 44 | variante | géoset 107, géoset 204, géoset 302 |  |
| 45 | variante | géoset 108, géoset 204, géoset 302 |  |
| 46 | variante | géoset 109, géoset 204, géoset 302 |  |
| 47 | variante | géoset 110, géoset 204, géoset 302 |  |
| 48 | variante | géoset 111, géoset 204, géoset 302 |  |
| 49 | variante | géoset 112, géoset 204, géoset 302 |  |
| 50 | variante | géoset 113, géoset 204, géoset 302 |  |
| 51 | variante | géoset 114, géoset 204, géoset 302 |  |
| 52 | variante | géoset 102, géoset 205, géoset 302 |  |
| 53 | variante | géoset 103, géoset 205, géoset 302 |  |
| 54 | variante | géoset 104, géoset 205, géoset 302 |  |
| 55 | variante | géoset 105, géoset 205, géoset 302 |  |
| 56 | variante | géoset 106, géoset 205, géoset 302 |  |
| 57 | variante | géoset 107, géoset 205, géoset 302 |  |
| 58 | variante | géoset 108, géoset 205, géoset 302 |  |
| 59 | variante | géoset 109, géoset 205, géoset 302 |  |
| 60 | variante | géoset 110, géoset 205, géoset 302 |  |
| 61 | variante | géoset 111, géoset 205, géoset 302 |  |
| 62 | variante | géoset 112, géoset 205, géoset 302 |  |
| 63 | variante | géoset 113, géoset 205, géoset 302 |  |
| 64 | variante | géoset 114, géoset 205, géoset 302 |  |
| 65 | variante | géoset 102, géoset 206, géoset 302 |  |
| 66 | variante | géoset 103, géoset 206, géoset 302 |  |
| 67 | variante | géoset 104, géoset 206, géoset 302 |  |
| 68 | variante | géoset 105, géoset 206, géoset 302 |  |
| 69 | variante | géoset 106, géoset 206, géoset 302 |  |
| 70 | variante | géoset 107, géoset 206, géoset 302 |  |
| 71 | variante | géoset 108, géoset 206, géoset 302 |  |
| 72 | variante | géoset 109, géoset 206, géoset 302 |  |
| 73 | variante | géoset 110, géoset 206, géoset 302 |  |
| 74 | variante | géoset 111, géoset 206, géoset 302 |  |
| 75 | variante | géoset 112, géoset 206, géoset 302 |  |
| 76 | variante | géoset 113, géoset 206, géoset 302 |  |
| 77 | variante | géoset 114, géoset 206, géoset 302 |  |
| 78 | variante | géoset 102, géoset 201, géoset 303 |  |
| 79 | variante | géoset 103, géoset 201, géoset 303 |  |
| 80 | variante | géoset 104, géoset 201, géoset 303 |  |
| 81 | variante | géoset 105, géoset 201, géoset 303 |  |
| 82 | variante | géoset 106, géoset 201, géoset 303 |  |
| 83 | variante | géoset 107, géoset 201, géoset 303 |  |
| 84 | variante | géoset 108, géoset 201, géoset 303 |  |
| 85 | variante | géoset 109, géoset 201, géoset 303 |  |
| 86 | variante | géoset 110, géoset 201, géoset 303 |  |
| 87 | variante | géoset 111, géoset 201, géoset 303 |  |
| 88 | variante | géoset 112, géoset 201, géoset 303 |  |
| 89 | variante | géoset 113, géoset 201, géoset 303 |  |
| 90 | variante | géoset 114, géoset 201, géoset 303 |  |
| 91 | variante | géoset 102, géoset 202, géoset 303 |  |
| 92 | variante | géoset 103, géoset 202, géoset 303 |  |
| 93 | variante | géoset 104, géoset 202, géoset 303 |  |
| 94 | variante | géoset 105, géoset 202, géoset 303 |  |
| 95 | variante | géoset 106, géoset 202, géoset 303 |  |
| 96 | variante | géoset 107, géoset 202, géoset 303 |  |
| 97 | variante | géoset 108, géoset 202, géoset 303 |  |
| 98 | variante | géoset 109, géoset 202, géoset 303 |  |
| 99 | variante | géoset 110, géoset 202, géoset 303 |  |
| 100 | variante | géoset 111, géoset 202, géoset 303 |  |
| 101 | variante | géoset 112, géoset 202, géoset 303 |  |
| 102 | variante | géoset 113, géoset 202, géoset 303 |  |
| 103 | variante | géoset 114, géoset 202, géoset 303 |  |
| 104 | variante | géoset 102, géoset 203, géoset 303 |  |
| 105 | variante | géoset 103, géoset 203, géoset 303 |  |
| 106 | variante | géoset 104, géoset 203, géoset 303 |  |
| 107 | variante | géoset 105, géoset 203, géoset 303 |  |
| 108 | variante | géoset 106, géoset 203, géoset 303 |  |
| 109 | variante | géoset 107, géoset 203, géoset 303 |  |
| 110 | variante | géoset 108, géoset 203, géoset 303 |  |
| 111 | variante | géoset 109, géoset 203, géoset 303 |  |
| 112 | variante | géoset 110, géoset 203, géoset 303 |  |
| 113 | variante | géoset 111, géoset 203, géoset 303 |  |
| 114 | variante | géoset 112, géoset 203, géoset 303 |  |
| 115 | variante | géoset 113, géoset 203, géoset 303 |  |
| 116 | variante | géoset 114, géoset 203, géoset 303 |  |
| 117 | variante | géoset 102, géoset 204, géoset 303 |  |
| 118 | variante | géoset 103, géoset 204, géoset 303 |  |
| 119 | variante | géoset 104, géoset 204, géoset 303 |  |
| 120 | variante | géoset 105, géoset 204, géoset 303 |  |
| 121 | variante | géoset 106, géoset 204, géoset 303 |  |
| 122 | variante | géoset 107, géoset 204, géoset 303 |  |
| 123 | variante | géoset 108, géoset 204, géoset 303 |  |
| 124 | variante | géoset 109, géoset 204, géoset 303 |  |
| 125 | variante | géoset 110, géoset 204, géoset 303 |  |
| 126 | variante | géoset 111, géoset 204, géoset 303 |  |
| 127 | variante | géoset 112, géoset 204, géoset 303 |  |
| 128 | variante | géoset 113, géoset 204, géoset 303 |  |
| 129 | variante | géoset 114, géoset 204, géoset 303 |  |
| 130 | variante | géoset 102, géoset 205, géoset 303 |  |
| 131 | variante | géoset 103, géoset 205, géoset 303 |  |
| 132 | variante | géoset 104, géoset 205, géoset 303 |  |
| 133 | variante | géoset 105, géoset 205, géoset 303 |  |
| 134 | variante | géoset 106, géoset 205, géoset 303 |  |
| 135 | variante | géoset 107, géoset 205, géoset 303 |  |
| 136 | variante | géoset 108, géoset 205, géoset 303 |  |
| 137 | variante | géoset 109, géoset 205, géoset 303 |  |
| 138 | variante | géoset 110, géoset 205, géoset 303 |  |
| 139 | variante | géoset 111, géoset 205, géoset 303 |  |
| 140 | variante | géoset 112, géoset 205, géoset 303 |  |
| 141 | variante | géoset 113, géoset 205, géoset 303 |  |
| 142 | variante | géoset 114, géoset 205, géoset 303 |  |
| 143 | variante | géoset 102, géoset 206, géoset 303 |  |
| 144 | variante | géoset 103, géoset 206, géoset 303 |  |
| 145 | variante | géoset 104, géoset 206, géoset 303 |  |
| 146 | variante | géoset 105, géoset 206, géoset 303 |  |
| 147 | variante | géoset 106, géoset 206, géoset 303 |  |
| 148 | variante | géoset 107, géoset 206, géoset 303 |  |
| 149 | variante | géoset 108, géoset 206, géoset 303 |  |
| 150 | variante | géoset 109, géoset 206, géoset 303 |  |
| 151 | variante | géoset 110, géoset 206, géoset 303 |  |
| 152 | variante | géoset 111, géoset 206, géoset 303 |  |
| 153 | variante | géoset 112, géoset 206, géoset 303 |  |
| 154 | variante | géoset 113, géoset 206, géoset 303 |  |
| 155 | variante | géoset 114, géoset 206, géoset 303 |  |
| 156 | variante | géoset 102, géoset 201, géoset 304 |  |
| 157 | variante | géoset 103, géoset 201, géoset 304 |  |
| 158 | variante | géoset 104, géoset 201, géoset 304 |  |
| 159 | variante | géoset 105, géoset 201, géoset 304 |  |
| 160 | variante | géoset 106, géoset 201, géoset 304 |  |
| 161 | variante | géoset 107, géoset 201, géoset 304 |  |
| 162 | variante | géoset 108, géoset 201, géoset 304 |  |
| 163 | variante | géoset 109, géoset 201, géoset 304 |  |
| 164 | variante | géoset 110, géoset 201, géoset 304 |  |
| 165 | variante | géoset 111, géoset 201, géoset 304 |  |
| 166 | variante | géoset 112, géoset 201, géoset 304 |  |
| 167 | variante | géoset 113, géoset 201, géoset 304 |  |
| 168 | variante | géoset 114, géoset 201, géoset 304 |  |
| 169 | variante | géoset 102, géoset 202, géoset 304 |  |
| 170 | variante | géoset 103, géoset 202, géoset 304 |  |
| 171 | variante | géoset 104, géoset 202, géoset 304 |  |
| 172 | variante | géoset 105, géoset 202, géoset 304 |  |
| 173 | variante | géoset 106, géoset 202, géoset 304 |  |
| 174 | variante | géoset 107, géoset 202, géoset 304 |  |
| 175 | variante | géoset 108, géoset 202, géoset 304 |  |
| 176 | variante | géoset 109, géoset 202, géoset 304 |  |
| 177 | variante | géoset 110, géoset 202, géoset 304 |  |
| 178 | variante | géoset 111, géoset 202, géoset 304 |  |
| 179 | variante | géoset 112, géoset 202, géoset 304 |  |
| 180 | variante | géoset 113, géoset 202, géoset 304 |  |
| 181 | variante | géoset 114, géoset 202, géoset 304 |  |
| 182 | variante | géoset 102, géoset 203, géoset 304 |  |
| 183 | variante | géoset 103, géoset 203, géoset 304 |  |
| 184 | variante | géoset 104, géoset 203, géoset 304 |  |
| 185 | variante | géoset 105, géoset 203, géoset 304 |  |
| 186 | variante | géoset 106, géoset 203, géoset 304 |  |
| 187 | variante | géoset 107, géoset 203, géoset 304 |  |
| 188 | variante | géoset 108, géoset 203, géoset 304 |  |
| 189 | variante | géoset 109, géoset 203, géoset 304 |  |
| 190 | variante | géoset 110, géoset 203, géoset 304 |  |
| 191 | variante | géoset 111, géoset 203, géoset 304 |  |
| 192 | variante | géoset 112, géoset 203, géoset 304 |  |
| 193 | variante | géoset 113, géoset 203, géoset 304 |  |
| 194 | variante | géoset 114, géoset 203, géoset 304 |  |
| 195 | variante | géoset 102, géoset 204, géoset 304 |  |
| 196 | variante | géoset 103, géoset 204, géoset 304 |  |
| 197 | variante | géoset 104, géoset 204, géoset 304 |  |
| 198 | variante | géoset 105, géoset 204, géoset 304 |  |
| 199 | variante | géoset 106, géoset 204, géoset 304 |  |
| 200 | variante | géoset 107, géoset 204, géoset 304 |  |
| 201 | variante | géoset 108, géoset 204, géoset 304 |  |
| 202 | variante | géoset 109, géoset 204, géoset 304 |  |
| 203 | variante | géoset 110, géoset 204, géoset 304 |  |
| 204 | variante | géoset 111, géoset 204, géoset 304 |  |
| 205 | variante | géoset 112, géoset 204, géoset 304 |  |
| 206 | variante | géoset 113, géoset 204, géoset 304 |  |
| 207 | variante | géoset 114, géoset 204, géoset 304 |  |
| 208 | variante | géoset 102, géoset 205, géoset 304 |  |
| 209 | variante | géoset 103, géoset 205, géoset 304 |  |
| 210 | variante | géoset 104, géoset 205, géoset 304 |  |
| 211 | variante | géoset 105, géoset 205, géoset 304 |  |
| 212 | variante | géoset 106, géoset 205, géoset 304 |  |
| 213 | variante | géoset 107, géoset 205, géoset 304 |  |
| 214 | variante | géoset 108, géoset 205, géoset 304 |  |
| 215 | variante | géoset 109, géoset 205, géoset 304 |  |
| 216 | variante | géoset 110, géoset 205, géoset 304 |  |
| 217 | variante | géoset 111, géoset 205, géoset 304 |  |
| 218 | variante | géoset 112, géoset 205, géoset 304 |  |
| 219 | variante | géoset 113, géoset 205, géoset 304 |  |
| 220 | variante | géoset 114, géoset 205, géoset 304 |  |
| 221 | variante | géoset 102, géoset 206, géoset 304 |  |
| 222 | variante | géoset 103, géoset 206, géoset 304 |  |
| 223 | variante | géoset 104, géoset 206, géoset 304 |  |
| 224 | variante | géoset 105, géoset 206, géoset 304 |  |
| 225 | variante | géoset 106, géoset 206, géoset 304 |  |
| 226 | variante | géoset 107, géoset 206, géoset 304 |  |
| 227 | variante | géoset 108, géoset 206, géoset 304 |  |
| 228 | variante | géoset 109, géoset 206, géoset 304 |  |
| 229 | variante | géoset 110, géoset 206, géoset 304 |  |
| 230 | variante | géoset 111, géoset 206, géoset 304 |  |
| 231 | variante | géoset 112, géoset 206, géoset 304 |  |
| 232 | variante | géoset 113, géoset 206, géoset 304 |  |
| 233 | variante | géoset 114, géoset 206, géoset 304 |  |

## Nightborne (ID 17)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 240 / 240 | 240 / 240 |
| Visage (`face`) | 20 / 20 | 20 / 20 |
| Coiffure / cornes (`hair_style`) | 17 / 17 | 17 / 17 |
| Couleur de cheveux (`hair_color`) | 154 / 154 | 154 / 154 |
| Pilosité / traits du visage (`facial_style`) | 224 / 224 | 245 / 245 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Nightborne - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#2d364e) | character/nightborne/male/nightbornemaleskin00_00.blp |  |
| 1 | violet (#332c53) | character/nightborne/male/nightbornemaleskin00_01.blp |  |
| 2 | rose (#574a61) | character/nightborne/male/nightbornemaleskin00_02.blp |  |
| 3 | bleu foncé (#32343e) | character/nightborne/male/nightbornemaleskin00_03.blp |  |
| 4 | bleu foncé (#29283a) | character/nightborne/male/nightbornemaleskin00_04.blp |  |
| 5 | gris foncé (#545453) | character/nightborne/male/nightbornemaleskin00_05.blp |  |
| 6 | gris foncé (#342e34) | character/nightborne/male/nightbornemaleskin00_06.blp |  |
| 7 | gris foncé (#373d41) | character/nightborne/male/nightbornemaleskin00_07.blp |  |
| 8 | bleu foncé (#202a32) | character/nightborne/male/nightbornemaleskin00_08.blp |  |
| 9 | bleu foncé (#252631) | character/nightborne/male/nightbornemaleskin00_09.blp |  |
| 10 | bleu (#2e3651) | character/nightborne/male/nightbornemaleskin01_00.blp |  |
| 11 | violet (#332d55) | character/nightborne/male/nightbornemaleskin01_01.blp |  |
| 12 | violet (#564862) | character/nightborne/male/nightbornemaleskin01_02.blp |  |
| 13 | bleu (#323441) | character/nightborne/male/nightbornemaleskin01_03.blp |  |
| 14 | bleu foncé (#2a293e) | character/nightborne/male/nightbornemaleskin01_04.blp |  |
| 15 | gris foncé (#525255) | character/nightborne/male/nightbornemaleskin01_05.blp |  |
| 16 | gris foncé (#342e38) | character/nightborne/male/nightbornemaleskin01_06.blp |  |
| 17 | gris foncé (#373d44) | character/nightborne/male/nightbornemaleskin01_07.blp |  |
| 18 | bleu foncé (#222b36) | character/nightborne/male/nightbornemaleskin01_08.blp |  |
| 19 | bleu foncé (#272835) | character/nightborne/male/nightbornemaleskin01_09.blp |  |
| 20 | bleu (#2e364f) | character/nightborne/male/nightbornemaleskin02_00.blp |  |
| 21 | violet (#332c54) | character/nightborne/male/nightbornemaleskin02_01.blp |  |
| 22 | rose (#564961) | character/nightborne/male/nightbornemaleskin02_02.blp |  |
| 23 | bleu (#323440) | character/nightborne/male/nightbornemaleskin02_03.blp |  |
| 24 | bleu foncé (#2a283c) | character/nightborne/male/nightbornemaleskin02_04.blp |  |
| 25 | gris foncé (#535354) | character/nightborne/male/nightbornemaleskin02_05.blp |  |
| 26 | gris foncé (#342e36) | character/nightborne/male/nightbornemaleskin02_06.blp |  |
| 27 | gris foncé (#373c42) | character/nightborne/male/nightbornemaleskin02_07.blp |  |
| 28 | bleu foncé (#212a34) | character/nightborne/male/nightbornemaleskin02_08.blp |  |
| 29 | bleu foncé (#262734) | character/nightborne/male/nightbornemaleskin02_09.blp |  |
| 30 | bleu (#2d364f) | character/nightborne/male/nightbornemaleskin03_00.blp |  |
| 31 | violet (#332c54) | character/nightborne/male/nightbornemaleskin03_01.blp |  |
| 32 | rose (#564861) | character/nightborne/male/nightbornemaleskin03_02.blp |  |
| 33 | bleu foncé (#31333f) | character/nightborne/male/nightbornemaleskin03_03.blp |  |
| 34 | bleu foncé (#2a283c) | character/nightborne/male/nightbornemaleskin03_04.blp |  |
| 35 | gris foncé (#525253) | character/nightborne/male/nightbornemaleskin03_05.blp |  |
| 36 | gris foncé (#332e36) | character/nightborne/male/nightbornemaleskin03_06.blp |  |
| 37 | gris foncé (#373c42) | character/nightborne/male/nightbornemaleskin03_07.blp |  |
| 38 | bleu foncé (#212a34) | character/nightborne/male/nightbornemaleskin03_08.blp |  |
| 39 | bleu foncé (#262733) | character/nightborne/male/nightbornemaleskin03_09.blp |  |
| 40 | bleu (#2d364e) | character/nightborne/male/nightbornemaleskin04_00.blp |  |
| 41 | violet (#332c54) | character/nightborne/male/nightbornemaleskin04_01.blp |  |
| 42 | rose (#564961) | character/nightborne/male/nightbornemaleskin04_02.blp |  |
| 43 | bleu foncé (#32333f) | character/nightborne/male/nightbornemaleskin04_03.blp |  |
| 44 | bleu foncé (#29283b) | character/nightborne/male/nightbornemaleskin04_04.blp |  |
| 45 | gris foncé (#535353) | character/nightborne/male/nightbornemaleskin04_05.blp |  |
| 46 | gris foncé (#332e35) | character/nightborne/male/nightbornemaleskin04_06.blp |  |
| 47 | gris foncé (#373c42) | character/nightborne/male/nightbornemaleskin04_07.blp |  |
| 48 | bleu foncé (#212a33) | character/nightborne/male/nightbornemaleskin04_08.blp |  |
| 49 | bleu foncé (#262733) | character/nightborne/male/nightbornemaleskin04_09.blp |  |
| 50 | bleu (#2d364f) | character/nightborne/male/nightbornemaleskin05_00.blp |  |
| 51 | violet (#332c54) | character/nightborne/male/nightbornemaleskin05_01.blp |  |
| 52 | rose (#564961) | character/nightborne/male/nightbornemaleskin05_02.blp |  |
| 53 | bleu foncé (#32343f) | character/nightborne/male/nightbornemaleskin05_03.blp |  |
| 54 | bleu foncé (#2a283b) | character/nightborne/male/nightbornemaleskin05_04.blp |  |
| 55 | gris foncé (#535353) | character/nightborne/male/nightbornemaleskin05_05.blp |  |
| 56 | gris foncé (#332e35) | character/nightborne/male/nightbornemaleskin05_06.blp |  |
| 57 | gris foncé (#373c41) | character/nightborne/male/nightbornemaleskin05_07.blp |  |
| 58 | bleu foncé (#212a33) | character/nightborne/male/nightbornemaleskin05_08.blp |  |
| 59 | bleu foncé (#262733) | character/nightborne/male/nightbornemaleskin05_09.blp |  |
| 60 | bleu (#2e3852) | character/nightborne/male/nightbornemaleskin06_00.blp |  |
| 61 | bleu (#342e57) | character/nightborne/male/nightbornemaleskin06_01.blp |  |
| 62 | violet (#564a64) | character/nightborne/male/nightbornemaleskin06_02.blp |  |
| 63 | bleu (#333543) | character/nightborne/male/nightbornemaleskin06_03.blp |  |
| 64 | bleu (#2b2a3f) | character/nightborne/male/nightbornemaleskin06_04.blp |  |
| 65 | gris foncé (#535356) | character/nightborne/male/nightbornemaleskin06_05.blp |  |
| 66 | gris foncé (#352f39) | character/nightborne/male/nightbornemaleskin06_06.blp |  |
| 67 | gris foncé (#383e45) | character/nightborne/male/nightbornemaleskin06_07.blp |  |
| 68 | bleu foncé (#232c37) | character/nightborne/male/nightbornemaleskin06_08.blp |  |
| 69 | bleu foncé (#272937) | character/nightborne/male/nightbornemaleskin06_09.blp |  |
| 70 | bleu (#2f3851) | character/nightborne/male/nightbornemaleskin07_00.blp |  |
| 71 | violet (#342e57) | character/nightborne/male/nightbornemaleskin07_01.blp |  |
| 72 | rose (#584b64) | character/nightborne/male/nightbornemaleskin07_02.blp |  |
| 73 | bleu (#333642) | character/nightborne/male/nightbornemaleskin07_03.blp |  |
| 74 | bleu foncé (#2b2a3e) | character/nightborne/male/nightbornemaleskin07_04.blp |  |
| 75 | gris foncé (#555556) | character/nightborne/male/nightbornemaleskin07_05.blp |  |
| 76 | gris foncé (#353038) | character/nightborne/male/nightbornemaleskin07_06.blp |  |
| 77 | gris foncé (#393f44) | character/nightborne/male/nightbornemaleskin07_07.blp |  |
| 78 | bleu foncé (#222c36) | character/nightborne/male/nightbornemaleskin07_08.blp |  |
| 79 | bleu foncé (#282935) | character/nightborne/male/nightbornemaleskin07_09.blp |  |
| 80 | bleu (#2d364e) | character/nightborne/male/nightbornemaleskin00_00.blp |  |
| 81 | violet (#332c53) | character/nightborne/male/nightbornemaleskin00_01.blp |  |
| 82 | rose (#574a61) | character/nightborne/male/nightbornemaleskin00_02.blp |  |
| 83 | bleu foncé (#32343e) | character/nightborne/male/nightbornemaleskin00_03.blp |  |
| 84 | bleu foncé (#29283a) | character/nightborne/male/nightbornemaleskin00_04.blp |  |
| 85 | gris foncé (#545453) | character/nightborne/male/nightbornemaleskin00_05.blp |  |
| 86 | gris foncé (#342e34) | character/nightborne/male/nightbornemaleskin00_06.blp |  |
| 87 | gris foncé (#373d41) | character/nightborne/male/nightbornemaleskin00_07.blp |  |
| 88 | bleu foncé (#202a32) | character/nightborne/male/nightbornemaleskin00_08.blp |  |
| 89 | bleu foncé (#252631) | character/nightborne/male/nightbornemaleskin00_09.blp |  |
| 90 | bleu (#2e3651) | character/nightborne/male/nightbornemaleskin01_00.blp |  |
| 91 | violet (#332d55) | character/nightborne/male/nightbornemaleskin01_01.blp |  |
| 92 | violet (#564862) | character/nightborne/male/nightbornemaleskin01_02.blp |  |
| 93 | bleu (#323441) | character/nightborne/male/nightbornemaleskin01_03.blp |  |
| 94 | bleu foncé (#2a293e) | character/nightborne/male/nightbornemaleskin01_04.blp |  |
| 95 | gris foncé (#525255) | character/nightborne/male/nightbornemaleskin01_05.blp |  |
| 96 | gris foncé (#342e38) | character/nightborne/male/nightbornemaleskin01_06.blp |  |
| 97 | gris foncé (#373d44) | character/nightborne/male/nightbornemaleskin01_07.blp |  |
| 98 | bleu foncé (#222b36) | character/nightborne/male/nightbornemaleskin01_08.blp |  |
| 99 | bleu foncé (#272835) | character/nightborne/male/nightbornemaleskin01_09.blp |  |
| 100 | bleu (#2e364f) | character/nightborne/male/nightbornemaleskin02_00.blp |  |
| 101 | violet (#332c54) | character/nightborne/male/nightbornemaleskin02_01.blp |  |
| 102 | rose (#564961) | character/nightborne/male/nightbornemaleskin02_02.blp |  |
| 103 | bleu (#323440) | character/nightborne/male/nightbornemaleskin02_03.blp |  |
| 104 | bleu foncé (#2a283c) | character/nightborne/male/nightbornemaleskin02_04.blp |  |
| 105 | gris foncé (#535354) | character/nightborne/male/nightbornemaleskin02_05.blp |  |
| 106 | gris foncé (#342e36) | character/nightborne/male/nightbornemaleskin02_06.blp |  |
| 107 | gris foncé (#373c42) | character/nightborne/male/nightbornemaleskin02_07.blp |  |
| 108 | bleu foncé (#212a34) | character/nightborne/male/nightbornemaleskin02_08.blp |  |
| 109 | bleu foncé (#262734) | character/nightborne/male/nightbornemaleskin02_09.blp |  |
| 110 | bleu (#2d364f) | character/nightborne/male/nightbornemaleskin03_00.blp |  |
| 111 | violet (#332c54) | character/nightborne/male/nightbornemaleskin03_01.blp |  |
| 112 | rose (#564861) | character/nightborne/male/nightbornemaleskin03_02.blp |  |
| 113 | bleu foncé (#31333f) | character/nightborne/male/nightbornemaleskin03_03.blp |  |
| 114 | bleu foncé (#2a283c) | character/nightborne/male/nightbornemaleskin03_04.blp |  |
| 115 | gris foncé (#525253) | character/nightborne/male/nightbornemaleskin03_05.blp |  |
| 116 | gris foncé (#332e36) | character/nightborne/male/nightbornemaleskin03_06.blp |  |
| 117 | gris foncé (#373c42) | character/nightborne/male/nightbornemaleskin03_07.blp |  |
| 118 | bleu foncé (#212a34) | character/nightborne/male/nightbornemaleskin03_08.blp |  |
| 119 | bleu foncé (#262733) | character/nightborne/male/nightbornemaleskin03_09.blp |  |
| 120 | bleu (#2d364e) | character/nightborne/male/nightbornemaleskin04_00.blp |  |
| 121 | violet (#332c54) | character/nightborne/male/nightbornemaleskin04_01.blp |  |
| 122 | rose (#564961) | character/nightborne/male/nightbornemaleskin04_02.blp |  |
| 123 | bleu foncé (#32333f) | character/nightborne/male/nightbornemaleskin04_03.blp |  |
| 124 | bleu foncé (#29283b) | character/nightborne/male/nightbornemaleskin04_04.blp |  |
| 125 | gris foncé (#535353) | character/nightborne/male/nightbornemaleskin04_05.blp |  |
| 126 | gris foncé (#332e35) | character/nightborne/male/nightbornemaleskin04_06.blp |  |
| 127 | gris foncé (#373c42) | character/nightborne/male/nightbornemaleskin04_07.blp |  |
| 128 | bleu foncé (#212a33) | character/nightborne/male/nightbornemaleskin04_08.blp |  |
| 129 | bleu foncé (#262733) | character/nightborne/male/nightbornemaleskin04_09.blp |  |
| 130 | bleu (#2d364f) | character/nightborne/male/nightbornemaleskin05_00.blp |  |
| 131 | violet (#332c54) | character/nightborne/male/nightbornemaleskin05_01.blp |  |
| 132 | rose (#564961) | character/nightborne/male/nightbornemaleskin05_02.blp |  |
| 133 | bleu foncé (#32343f) | character/nightborne/male/nightbornemaleskin05_03.blp |  |
| 134 | bleu foncé (#2a283b) | character/nightborne/male/nightbornemaleskin05_04.blp |  |
| 135 | gris foncé (#535353) | character/nightborne/male/nightbornemaleskin05_05.blp |  |
| 136 | gris foncé (#332e35) | character/nightborne/male/nightbornemaleskin05_06.blp |  |
| 137 | gris foncé (#373c41) | character/nightborne/male/nightbornemaleskin05_07.blp |  |
| 138 | bleu foncé (#212a33) | character/nightborne/male/nightbornemaleskin05_08.blp |  |
| 139 | bleu foncé (#262733) | character/nightborne/male/nightbornemaleskin05_09.blp |  |
| 140 | bleu (#2e3852) | character/nightborne/male/nightbornemaleskin06_00.blp |  |
| 141 | bleu (#342e57) | character/nightborne/male/nightbornemaleskin06_01.blp |  |
| 142 | violet (#564a64) | character/nightborne/male/nightbornemaleskin06_02.blp |  |
| 143 | bleu (#333543) | character/nightborne/male/nightbornemaleskin06_03.blp |  |
| 144 | bleu (#2b2a3f) | character/nightborne/male/nightbornemaleskin06_04.blp |  |
| 145 | gris foncé (#535356) | character/nightborne/male/nightbornemaleskin06_05.blp |  |
| 146 | gris foncé (#352f39) | character/nightborne/male/nightbornemaleskin06_06.blp |  |
| 147 | gris foncé (#383e45) | character/nightborne/male/nightbornemaleskin06_07.blp |  |
| 148 | bleu foncé (#232c37) | character/nightborne/male/nightbornemaleskin06_08.blp |  |
| 149 | bleu foncé (#272937) | character/nightborne/male/nightbornemaleskin06_09.blp |  |
| 150 | bleu (#2f3851) | character/nightborne/male/nightbornemaleskin07_00.blp |  |
| 151 | violet (#342e57) | character/nightborne/male/nightbornemaleskin07_01.blp |  |
| 152 | rose (#584b64) | character/nightborne/male/nightbornemaleskin07_02.blp |  |
| 153 | bleu (#333642) | character/nightborne/male/nightbornemaleskin07_03.blp |  |
| 154 | bleu foncé (#2b2a3e) | character/nightborne/male/nightbornemaleskin07_04.blp |  |
| 155 | gris foncé (#555556) | character/nightborne/male/nightbornemaleskin07_05.blp |  |
| 156 | gris foncé (#353038) | character/nightborne/male/nightbornemaleskin07_06.blp |  |
| 157 | gris foncé (#393f44) | character/nightborne/male/nightbornemaleskin07_07.blp |  |
| 158 | bleu foncé (#222c36) | character/nightborne/male/nightbornemaleskin07_08.blp |  |
| 159 | bleu foncé (#282935) | character/nightborne/male/nightbornemaleskin07_09.blp |  |
| 160 | bleu (#2d364e) | character/nightborne/male/nightbornemaleskin00_00.blp |  |
| 161 | violet (#332c53) | character/nightborne/male/nightbornemaleskin00_01.blp |  |
| 162 | rose (#574a61) | character/nightborne/male/nightbornemaleskin00_02.blp |  |
| 163 | bleu foncé (#32343e) | character/nightborne/male/nightbornemaleskin00_03.blp |  |
| 164 | bleu foncé (#29283a) | character/nightborne/male/nightbornemaleskin00_04.blp |  |
| 165 | gris foncé (#545453) | character/nightborne/male/nightbornemaleskin00_05.blp |  |
| 166 | gris foncé (#342e34) | character/nightborne/male/nightbornemaleskin00_06.blp |  |
| 167 | gris foncé (#373d41) | character/nightborne/male/nightbornemaleskin00_07.blp |  |
| 168 | bleu foncé (#202a32) | character/nightborne/male/nightbornemaleskin00_08.blp |  |
| 169 | bleu foncé (#252631) | character/nightborne/male/nightbornemaleskin00_09.blp |  |
| 170 | bleu (#2e3651) | character/nightborne/male/nightbornemaleskin01_00.blp |  |
| 171 | violet (#332d55) | character/nightborne/male/nightbornemaleskin01_01.blp |  |
| 172 | violet (#564862) | character/nightborne/male/nightbornemaleskin01_02.blp |  |
| 173 | bleu (#323441) | character/nightborne/male/nightbornemaleskin01_03.blp |  |
| 174 | bleu foncé (#2a293e) | character/nightborne/male/nightbornemaleskin01_04.blp |  |
| 175 | gris foncé (#525255) | character/nightborne/male/nightbornemaleskin01_05.blp |  |
| 176 | gris foncé (#342e38) | character/nightborne/male/nightbornemaleskin01_06.blp |  |
| 177 | gris foncé (#373d44) | character/nightborne/male/nightbornemaleskin01_07.blp |  |
| 178 | bleu foncé (#222b36) | character/nightborne/male/nightbornemaleskin01_08.blp |  |
| 179 | bleu foncé (#272835) | character/nightborne/male/nightbornemaleskin01_09.blp |  |
| 180 | bleu (#2e364f) | character/nightborne/male/nightbornemaleskin02_00.blp |  |
| 181 | violet (#332c54) | character/nightborne/male/nightbornemaleskin02_01.blp |  |
| 182 | rose (#564961) | character/nightborne/male/nightbornemaleskin02_02.blp |  |
| 183 | bleu (#323440) | character/nightborne/male/nightbornemaleskin02_03.blp |  |
| 184 | bleu foncé (#2a283c) | character/nightborne/male/nightbornemaleskin02_04.blp |  |
| 185 | gris foncé (#535354) | character/nightborne/male/nightbornemaleskin02_05.blp |  |
| 186 | gris foncé (#342e36) | character/nightborne/male/nightbornemaleskin02_06.blp |  |
| 187 | gris foncé (#373c42) | character/nightborne/male/nightbornemaleskin02_07.blp |  |
| 188 | bleu foncé (#212a34) | character/nightborne/male/nightbornemaleskin02_08.blp |  |
| 189 | bleu foncé (#262734) | character/nightborne/male/nightbornemaleskin02_09.blp |  |
| 190 | bleu (#2d364f) | character/nightborne/male/nightbornemaleskin03_00.blp |  |
| 191 | violet (#332c54) | character/nightborne/male/nightbornemaleskin03_01.blp |  |
| 192 | rose (#564861) | character/nightborne/male/nightbornemaleskin03_02.blp |  |
| 193 | bleu foncé (#31333f) | character/nightborne/male/nightbornemaleskin03_03.blp |  |
| 194 | bleu foncé (#2a283c) | character/nightborne/male/nightbornemaleskin03_04.blp |  |
| 195 | gris foncé (#525253) | character/nightborne/male/nightbornemaleskin03_05.blp |  |
| 196 | gris foncé (#332e36) | character/nightborne/male/nightbornemaleskin03_06.blp |  |
| 197 | gris foncé (#373c42) | character/nightborne/male/nightbornemaleskin03_07.blp |  |
| 198 | bleu foncé (#212a34) | character/nightborne/male/nightbornemaleskin03_08.blp |  |
| 199 | bleu foncé (#262733) | character/nightborne/male/nightbornemaleskin03_09.blp |  |
| 200 | bleu (#2d364e) | character/nightborne/male/nightbornemaleskin04_00.blp |  |
| 201 | violet (#332c54) | character/nightborne/male/nightbornemaleskin04_01.blp |  |
| 202 | rose (#564961) | character/nightborne/male/nightbornemaleskin04_02.blp |  |
| 203 | bleu foncé (#32333f) | character/nightborne/male/nightbornemaleskin04_03.blp |  |
| 204 | bleu foncé (#29283b) | character/nightborne/male/nightbornemaleskin04_04.blp |  |
| 205 | gris foncé (#535353) | character/nightborne/male/nightbornemaleskin04_05.blp |  |
| 206 | gris foncé (#332e35) | character/nightborne/male/nightbornemaleskin04_06.blp |  |
| 207 | gris foncé (#373c42) | character/nightborne/male/nightbornemaleskin04_07.blp |  |
| 208 | bleu foncé (#212a33) | character/nightborne/male/nightbornemaleskin04_08.blp |  |
| 209 | bleu foncé (#262733) | character/nightborne/male/nightbornemaleskin04_09.blp |  |
| 210 | bleu (#2d364f) | character/nightborne/male/nightbornemaleskin05_00.blp |  |
| 211 | violet (#332c54) | character/nightborne/male/nightbornemaleskin05_01.blp |  |
| 212 | rose (#564961) | character/nightborne/male/nightbornemaleskin05_02.blp |  |
| 213 | bleu foncé (#32343f) | character/nightborne/male/nightbornemaleskin05_03.blp |  |
| 214 | bleu foncé (#2a283b) | character/nightborne/male/nightbornemaleskin05_04.blp |  |
| 215 | gris foncé (#535353) | character/nightborne/male/nightbornemaleskin05_05.blp |  |
| 216 | gris foncé (#332e35) | character/nightborne/male/nightbornemaleskin05_06.blp |  |
| 217 | gris foncé (#373c41) | character/nightborne/male/nightbornemaleskin05_07.blp |  |
| 218 | bleu foncé (#212a33) | character/nightborne/male/nightbornemaleskin05_08.blp |  |
| 219 | bleu foncé (#262733) | character/nightborne/male/nightbornemaleskin05_09.blp |  |
| 220 | bleu (#2e3852) | character/nightborne/male/nightbornemaleskin06_00.blp |  |
| 221 | bleu (#342e57) | character/nightborne/male/nightbornemaleskin06_01.blp |  |
| 222 | violet (#564a64) | character/nightborne/male/nightbornemaleskin06_02.blp |  |
| 223 | bleu (#333543) | character/nightborne/male/nightbornemaleskin06_03.blp |  |
| 224 | bleu (#2b2a3f) | character/nightborne/male/nightbornemaleskin06_04.blp |  |
| 225 | gris foncé (#535356) | character/nightborne/male/nightbornemaleskin06_05.blp |  |
| 226 | gris foncé (#352f39) | character/nightborne/male/nightbornemaleskin06_06.blp |  |
| 227 | gris foncé (#383e45) | character/nightborne/male/nightbornemaleskin06_07.blp |  |
| 228 | bleu foncé (#232c37) | character/nightborne/male/nightbornemaleskin06_08.blp |  |
| 229 | bleu foncé (#272937) | character/nightborne/male/nightbornemaleskin06_09.blp |  |
| 230 | bleu (#2f3851) | character/nightborne/male/nightbornemaleskin07_00.blp |  |
| 231 | violet (#342e57) | character/nightborne/male/nightbornemaleskin07_01.blp |  |
| 232 | rose (#584b64) | character/nightborne/male/nightbornemaleskin07_02.blp |  |
| 233 | bleu (#333642) | character/nightborne/male/nightbornemaleskin07_03.blp |  |
| 234 | bleu foncé (#2b2a3e) | character/nightborne/male/nightbornemaleskin07_04.blp |  |
| 235 | gris foncé (#555556) | character/nightborne/male/nightbornemaleskin07_05.blp |  |
| 236 | gris foncé (#353038) | character/nightborne/male/nightbornemaleskin07_06.blp |  |
| 237 | gris foncé (#393f44) | character/nightborne/male/nightbornemaleskin07_07.blp |  |
| 238 | bleu foncé (#222c36) | character/nightborne/male/nightbornemaleskin07_08.blp |  |
| 239 | bleu foncé (#282935) | character/nightborne/male/nightbornemaleskin07_09.blp |  |

### Nightborne - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#314056) | character/nightborne/female/nightbornefemaleskin00_00.blp |  |
| 1 | bleu (#37355d) | character/nightborne/female/nightbornefemaleskin00_01.blp |  |
| 2 | violet (#5f556c) | character/nightborne/female/nightbornefemaleskin00_02.blp |  |
| 3 | bleu (#383b45) | character/nightborne/female/nightbornefemaleskin00_03.blp |  |
| 4 | bleu (#2e2e41) | character/nightborne/female/nightbornefemaleskin00_04.blp |  |
| 5 | gris (#5e5d5b) | character/nightborne/female/nightbornefemaleskin00_05.blp |  |
| 6 | gris foncé (#3a343b) | character/nightborne/female/nightbornefemaleskin00_06.blp |  |
| 7 | gris foncé (#3f4648) | character/nightborne/female/nightbornefemaleskin00_07.blp |  |
| 8 | bleu (#2b3d46) | character/nightborne/female/nightbornefemaleskin00_08.blp |  |
| 9 | bleu foncé (#2a2c37) | character/nightborne/female/nightbornefemaleskin00_09.blp |  |
| 10 | bleu (#324058) | character/nightborne/female/nightbornefemaleskin01_00.blp |  |
| 11 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin01_01.blp |  |
| 12 | violet (#5d546c) | character/nightborne/female/nightbornefemaleskin01_02.blp |  |
| 13 | bleu (#383b48) | character/nightborne/female/nightbornefemaleskin01_03.blp |  |
| 14 | bleu (#2f2f44) | character/nightborne/female/nightbornefemaleskin01_04.blp |  |
| 15 | gris (#5c5b5d) | character/nightborne/female/nightbornefemaleskin01_05.blp |  |
| 16 | gris foncé (#3a343e) | character/nightborne/female/nightbornefemaleskin01_06.blp |  |
| 17 | gris foncé (#3f454b) | character/nightborne/female/nightbornefemaleskin01_07.blp |  |
| 18 | bleu (#2c3d49) | character/nightborne/female/nightbornefemaleskin01_08.blp |  |
| 19 | bleu foncé (#2b2d3a) | character/nightborne/female/nightbornefemaleskin01_09.blp |  |
| 20 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin02_00.blp |  |
| 21 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin02_01.blp |  |
| 22 | violet (#5d546c) | character/nightborne/female/nightbornefemaleskin02_02.blp |  |
| 23 | bleu (#383b47) | character/nightborne/female/nightbornefemaleskin02_03.blp |  |
| 24 | bleu (#2e2f43) | character/nightborne/female/nightbornefemaleskin02_04.blp |  |
| 25 | gris (#5c5c5c) | character/nightborne/female/nightbornefemaleskin02_05.blp |  |
| 26 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin02_06.blp |  |
| 27 | gris foncé (#3e464a) | character/nightborne/female/nightbornefemaleskin02_07.blp |  |
| 28 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin02_08.blp |  |
| 29 | bleu foncé (#2b2d39) | character/nightborne/female/nightbornefemaleskin02_09.blp |  |
| 30 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin03_00.blp |  |
| 31 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin03_01.blp |  |
| 32 | violet (#5d546c) | character/nightborne/female/nightbornefemaleskin03_02.blp |  |
| 33 | bleu (#383b48) | character/nightborne/female/nightbornefemaleskin03_03.blp |  |
| 34 | bleu (#2f2f44) | character/nightborne/female/nightbornefemaleskin03_04.blp |  |
| 35 | gris (#5c5b5d) | character/nightborne/female/nightbornefemaleskin03_05.blp |  |
| 36 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin03_06.blp |  |
| 37 | gris foncé (#3e454b) | character/nightborne/female/nightbornefemaleskin03_07.blp |  |
| 38 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin03_08.blp |  |
| 39 | bleu foncé (#2b2d3a) | character/nightborne/female/nightbornefemaleskin03_09.blp |  |
| 40 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin04_00.blp |  |
| 41 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin04_01.blp |  |
| 42 | violet (#5e546c) | character/nightborne/female/nightbornefemaleskin04_02.blp |  |
| 43 | bleu (#383b47) | character/nightborne/female/nightbornefemaleskin04_03.blp |  |
| 44 | bleu (#2e2f44) | character/nightborne/female/nightbornefemaleskin04_04.blp |  |
| 45 | gris (#5c5c5c) | character/nightborne/female/nightbornefemaleskin04_05.blp |  |
| 46 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin04_06.blp |  |
| 47 | gris foncé (#3f464a) | character/nightborne/female/nightbornefemaleskin04_07.blp |  |
| 48 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin04_08.blp |  |
| 49 | bleu foncé (#2b2d39) | character/nightborne/female/nightbornefemaleskin04_09.blp |  |
| 50 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin05_00.blp |  |
| 51 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin05_01.blp |  |
| 52 | violet (#5e546c) | character/nightborne/female/nightbornefemaleskin05_02.blp |  |
| 53 | bleu (#383b47) | character/nightborne/female/nightbornefemaleskin05_03.blp |  |
| 54 | bleu (#2e2f43) | character/nightborne/female/nightbornefemaleskin05_04.blp |  |
| 55 | gris (#5c5c5c) | character/nightborne/female/nightbornefemaleskin05_05.blp |  |
| 56 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin05_06.blp |  |
| 57 | gris foncé (#3f464a) | character/nightborne/female/nightbornefemaleskin05_07.blp |  |
| 58 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin05_08.blp |  |
| 59 | bleu foncé (#2b2d39) | character/nightborne/female/nightbornefemaleskin05_09.blp |  |
| 60 | bleu (#33415b) | character/nightborne/female/nightbornefemaleskin06_00.blp |  |
| 61 | bleu (#383662) | character/nightborne/female/nightbornefemaleskin06_01.blp |  |
| 62 | violet (#5d546f) | character/nightborne/female/nightbornefemaleskin06_02.blp |  |
| 63 | bleu (#393d4c) | character/nightborne/female/nightbornefemaleskin06_03.blp |  |
| 64 | bleu (#303048) | character/nightborne/female/nightbornefemaleskin06_04.blp |  |
| 65 | gris (#5c5c60) | character/nightborne/female/nightbornefemaleskin06_05.blp |  |
| 66 | gris foncé (#3c3642) | character/nightborne/female/nightbornefemaleskin06_06.blp |  |
| 67 | gris foncé (#40474f) | character/nightborne/female/nightbornefemaleskin06_07.blp |  |
| 68 | bleu (#2e3e4c) | character/nightborne/female/nightbornefemaleskin06_08.blp |  |
| 69 | bleu foncé (#2d2f3e) | character/nightborne/female/nightbornefemaleskin06_09.blp |  |
| 70 | bleu (#334259) | character/nightborne/female/nightbornefemaleskin07_00.blp |  |
| 71 | bleu (#383660) | character/nightborne/female/nightbornefemaleskin07_01.blp |  |
| 72 | violet (#5f566e) | character/nightborne/female/nightbornefemaleskin07_02.blp |  |
| 73 | bleu (#393d49) | character/nightborne/female/nightbornefemaleskin07_03.blp |  |
| 74 | bleu (#303045) | character/nightborne/female/nightbornefemaleskin07_04.blp |  |
| 75 | gris (#5e5e5e) | character/nightborne/female/nightbornefemaleskin07_05.blp |  |
| 76 | gris foncé (#3c363e) | character/nightborne/female/nightbornefemaleskin07_06.blp |  |
| 77 | gris foncé (#40484c) | character/nightborne/female/nightbornefemaleskin07_07.blp |  |
| 78 | bleu (#2d3e49) | character/nightborne/female/nightbornefemaleskin07_08.blp |  |
| 79 | bleu foncé (#2c2e3a) | character/nightborne/female/nightbornefemaleskin07_09.blp |  |
| 80 | bleu (#314056) | character/nightborne/female/nightbornefemaleskin00_00.blp |  |
| 81 | bleu (#37355d) | character/nightborne/female/nightbornefemaleskin00_01.blp |  |
| 82 | violet (#5f556c) | character/nightborne/female/nightbornefemaleskin00_02.blp |  |
| 83 | bleu (#383b45) | character/nightborne/female/nightbornefemaleskin00_03.blp |  |
| 84 | bleu (#2e2e41) | character/nightborne/female/nightbornefemaleskin00_04.blp |  |
| 85 | gris (#5e5d5b) | character/nightborne/female/nightbornefemaleskin00_05.blp |  |
| 86 | gris foncé (#3a343b) | character/nightborne/female/nightbornefemaleskin00_06.blp |  |
| 87 | gris foncé (#3f4648) | character/nightborne/female/nightbornefemaleskin00_07.blp |  |
| 88 | bleu (#2b3d46) | character/nightborne/female/nightbornefemaleskin00_08.blp |  |
| 89 | bleu foncé (#2a2c37) | character/nightborne/female/nightbornefemaleskin00_09.blp |  |
| 90 | bleu (#324058) | character/nightborne/female/nightbornefemaleskin01_00.blp |  |
| 91 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin01_01.blp |  |
| 92 | violet (#5d546c) | character/nightborne/female/nightbornefemaleskin01_02.blp |  |
| 93 | bleu (#383b48) | character/nightborne/female/nightbornefemaleskin01_03.blp |  |
| 94 | bleu (#2f2f44) | character/nightborne/female/nightbornefemaleskin01_04.blp |  |
| 95 | gris (#5c5b5d) | character/nightborne/female/nightbornefemaleskin01_05.blp |  |
| 96 | gris foncé (#3a343e) | character/nightborne/female/nightbornefemaleskin01_06.blp |  |
| 97 | gris foncé (#3f454b) | character/nightborne/female/nightbornefemaleskin01_07.blp |  |
| 98 | bleu (#2c3d49) | character/nightborne/female/nightbornefemaleskin01_08.blp |  |
| 99 | bleu foncé (#2b2d3a) | character/nightborne/female/nightbornefemaleskin01_09.blp |  |
| 100 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin02_00.blp |  |
| 101 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin02_01.blp |  |
| 102 | violet (#5d546c) | character/nightborne/female/nightbornefemaleskin02_02.blp |  |
| 103 | bleu (#383b47) | character/nightborne/female/nightbornefemaleskin02_03.blp |  |
| 104 | bleu (#2e2f43) | character/nightborne/female/nightbornefemaleskin02_04.blp |  |
| 105 | gris (#5c5c5c) | character/nightborne/female/nightbornefemaleskin02_05.blp |  |
| 106 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin02_06.blp |  |
| 107 | gris foncé (#3e464a) | character/nightborne/female/nightbornefemaleskin02_07.blp |  |
| 108 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin02_08.blp |  |
| 109 | bleu foncé (#2b2d39) | character/nightborne/female/nightbornefemaleskin02_09.blp |  |
| 110 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin03_00.blp |  |
| 111 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin03_01.blp |  |
| 112 | violet (#5d546c) | character/nightborne/female/nightbornefemaleskin03_02.blp |  |
| 113 | bleu (#383b48) | character/nightborne/female/nightbornefemaleskin03_03.blp |  |
| 114 | bleu (#2f2f44) | character/nightborne/female/nightbornefemaleskin03_04.blp |  |
| 115 | gris (#5c5b5d) | character/nightborne/female/nightbornefemaleskin03_05.blp |  |
| 116 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin03_06.blp |  |
| 117 | gris foncé (#3e454b) | character/nightborne/female/nightbornefemaleskin03_07.blp |  |
| 118 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin03_08.blp |  |
| 119 | bleu foncé (#2b2d3a) | character/nightborne/female/nightbornefemaleskin03_09.blp |  |
| 120 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin04_00.blp |  |
| 121 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin04_01.blp |  |
| 122 | violet (#5e546c) | character/nightborne/female/nightbornefemaleskin04_02.blp |  |
| 123 | bleu (#383b47) | character/nightborne/female/nightbornefemaleskin04_03.blp |  |
| 124 | bleu (#2e2f44) | character/nightborne/female/nightbornefemaleskin04_04.blp |  |
| 125 | gris (#5c5c5c) | character/nightborne/female/nightbornefemaleskin04_05.blp |  |
| 126 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin04_06.blp |  |
| 127 | gris foncé (#3f464a) | character/nightborne/female/nightbornefemaleskin04_07.blp |  |
| 128 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin04_08.blp |  |
| 129 | bleu foncé (#2b2d39) | character/nightborne/female/nightbornefemaleskin04_09.blp |  |
| 130 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin05_00.blp |  |
| 131 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin05_01.blp |  |
| 132 | violet (#5e546c) | character/nightborne/female/nightbornefemaleskin05_02.blp |  |
| 133 | bleu (#383b47) | character/nightborne/female/nightbornefemaleskin05_03.blp |  |
| 134 | bleu (#2e2f43) | character/nightborne/female/nightbornefemaleskin05_04.blp |  |
| 135 | gris (#5c5c5c) | character/nightborne/female/nightbornefemaleskin05_05.blp |  |
| 136 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin05_06.blp |  |
| 137 | gris foncé (#3f464a) | character/nightborne/female/nightbornefemaleskin05_07.blp |  |
| 138 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin05_08.blp |  |
| 139 | bleu foncé (#2b2d39) | character/nightborne/female/nightbornefemaleskin05_09.blp |  |
| 140 | bleu (#33415b) | character/nightborne/female/nightbornefemaleskin06_00.blp |  |
| 141 | bleu (#383662) | character/nightborne/female/nightbornefemaleskin06_01.blp |  |
| 142 | violet (#5d546f) | character/nightborne/female/nightbornefemaleskin06_02.blp |  |
| 143 | bleu (#393d4c) | character/nightborne/female/nightbornefemaleskin06_03.blp |  |
| 144 | bleu (#303048) | character/nightborne/female/nightbornefemaleskin06_04.blp |  |
| 145 | gris (#5c5c60) | character/nightborne/female/nightbornefemaleskin06_05.blp |  |
| 146 | gris foncé (#3c3642) | character/nightborne/female/nightbornefemaleskin06_06.blp |  |
| 147 | gris foncé (#40474f) | character/nightborne/female/nightbornefemaleskin06_07.blp |  |
| 148 | bleu (#2e3e4c) | character/nightborne/female/nightbornefemaleskin06_08.blp |  |
| 149 | bleu foncé (#2d2f3e) | character/nightborne/female/nightbornefemaleskin06_09.blp |  |
| 150 | bleu (#334259) | character/nightborne/female/nightbornefemaleskin07_00.blp |  |
| 151 | bleu (#383660) | character/nightborne/female/nightbornefemaleskin07_01.blp |  |
| 152 | violet (#5f566e) | character/nightborne/female/nightbornefemaleskin07_02.blp |  |
| 153 | bleu (#393d49) | character/nightborne/female/nightbornefemaleskin07_03.blp |  |
| 154 | bleu (#303045) | character/nightborne/female/nightbornefemaleskin07_04.blp |  |
| 155 | gris (#5e5e5e) | character/nightborne/female/nightbornefemaleskin07_05.blp |  |
| 156 | gris foncé (#3c363e) | character/nightborne/female/nightbornefemaleskin07_06.blp |  |
| 157 | gris foncé (#40484c) | character/nightborne/female/nightbornefemaleskin07_07.blp |  |
| 158 | bleu (#2d3e49) | character/nightborne/female/nightbornefemaleskin07_08.blp |  |
| 159 | bleu foncé (#2c2e3a) | character/nightborne/female/nightbornefemaleskin07_09.blp |  |
| 160 | bleu (#314056) | character/nightborne/female/nightbornefemaleskin00_00.blp |  |
| 161 | bleu (#37355d) | character/nightborne/female/nightbornefemaleskin00_01.blp |  |
| 162 | violet (#5f556c) | character/nightborne/female/nightbornefemaleskin00_02.blp |  |
| 163 | bleu (#383b45) | character/nightborne/female/nightbornefemaleskin00_03.blp |  |
| 164 | bleu (#2e2e41) | character/nightborne/female/nightbornefemaleskin00_04.blp |  |
| 165 | gris (#5e5d5b) | character/nightborne/female/nightbornefemaleskin00_05.blp |  |
| 166 | gris foncé (#3a343b) | character/nightborne/female/nightbornefemaleskin00_06.blp |  |
| 167 | gris foncé (#3f4648) | character/nightborne/female/nightbornefemaleskin00_07.blp |  |
| 168 | bleu (#2b3d46) | character/nightborne/female/nightbornefemaleskin00_08.blp |  |
| 169 | bleu foncé (#2a2c37) | character/nightborne/female/nightbornefemaleskin00_09.blp |  |
| 170 | bleu (#324058) | character/nightborne/female/nightbornefemaleskin01_00.blp |  |
| 171 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin01_01.blp |  |
| 172 | violet (#5d546c) | character/nightborne/female/nightbornefemaleskin01_02.blp |  |
| 173 | bleu (#383b48) | character/nightborne/female/nightbornefemaleskin01_03.blp |  |
| 174 | bleu (#2f2f44) | character/nightborne/female/nightbornefemaleskin01_04.blp |  |
| 175 | gris (#5c5b5d) | character/nightborne/female/nightbornefemaleskin01_05.blp |  |
| 176 | gris foncé (#3a343e) | character/nightborne/female/nightbornefemaleskin01_06.blp |  |
| 177 | gris foncé (#3f454b) | character/nightborne/female/nightbornefemaleskin01_07.blp |  |
| 178 | bleu (#2c3d49) | character/nightborne/female/nightbornefemaleskin01_08.blp |  |
| 179 | bleu foncé (#2b2d3a) | character/nightborne/female/nightbornefemaleskin01_09.blp |  |
| 180 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin02_00.blp |  |
| 181 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin02_01.blp |  |
| 182 | violet (#5d546c) | character/nightborne/female/nightbornefemaleskin02_02.blp |  |
| 183 | bleu (#383b47) | character/nightborne/female/nightbornefemaleskin02_03.blp |  |
| 184 | bleu (#2e2f43) | character/nightborne/female/nightbornefemaleskin02_04.blp |  |
| 185 | gris (#5c5c5c) | character/nightborne/female/nightbornefemaleskin02_05.blp |  |
| 186 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin02_06.blp |  |
| 187 | gris foncé (#3e464a) | character/nightborne/female/nightbornefemaleskin02_07.blp |  |
| 188 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin02_08.blp |  |
| 189 | bleu foncé (#2b2d39) | character/nightborne/female/nightbornefemaleskin02_09.blp |  |
| 190 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin03_00.blp |  |
| 191 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin03_01.blp |  |
| 192 | violet (#5d546c) | character/nightborne/female/nightbornefemaleskin03_02.blp |  |
| 193 | bleu (#383b48) | character/nightborne/female/nightbornefemaleskin03_03.blp |  |
| 194 | bleu (#2f2f44) | character/nightborne/female/nightbornefemaleskin03_04.blp |  |
| 195 | gris (#5c5b5d) | character/nightborne/female/nightbornefemaleskin03_05.blp |  |
| 196 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin03_06.blp |  |
| 197 | gris foncé (#3e454b) | character/nightborne/female/nightbornefemaleskin03_07.blp |  |
| 198 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin03_08.blp |  |
| 199 | bleu foncé (#2b2d3a) | character/nightborne/female/nightbornefemaleskin03_09.blp |  |
| 200 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin04_00.blp |  |
| 201 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin04_01.blp |  |
| 202 | violet (#5e546c) | character/nightborne/female/nightbornefemaleskin04_02.blp |  |
| 203 | bleu (#383b47) | character/nightborne/female/nightbornefemaleskin04_03.blp |  |
| 204 | bleu (#2e2f44) | character/nightborne/female/nightbornefemaleskin04_04.blp |  |
| 205 | gris (#5c5c5c) | character/nightborne/female/nightbornefemaleskin04_05.blp |  |
| 206 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin04_06.blp |  |
| 207 | gris foncé (#3f464a) | character/nightborne/female/nightbornefemaleskin04_07.blp |  |
| 208 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin04_08.blp |  |
| 209 | bleu foncé (#2b2d39) | character/nightborne/female/nightbornefemaleskin04_09.blp |  |
| 210 | bleu (#324057) | character/nightborne/female/nightbornefemaleskin05_00.blp |  |
| 211 | bleu (#37355e) | character/nightborne/female/nightbornefemaleskin05_01.blp |  |
| 212 | violet (#5e546c) | character/nightborne/female/nightbornefemaleskin05_02.blp |  |
| 213 | bleu (#383b47) | character/nightborne/female/nightbornefemaleskin05_03.blp |  |
| 214 | bleu (#2e2f43) | character/nightborne/female/nightbornefemaleskin05_04.blp |  |
| 215 | gris (#5c5c5c) | character/nightborne/female/nightbornefemaleskin05_05.blp |  |
| 216 | gris foncé (#3a343d) | character/nightborne/female/nightbornefemaleskin05_06.blp |  |
| 217 | gris foncé (#3f464a) | character/nightborne/female/nightbornefemaleskin05_07.blp |  |
| 218 | bleu (#2c3c48) | character/nightborne/female/nightbornefemaleskin05_08.blp |  |
| 219 | bleu foncé (#2b2d39) | character/nightborne/female/nightbornefemaleskin05_09.blp |  |
| 220 | bleu (#33415b) | character/nightborne/female/nightbornefemaleskin06_00.blp |  |
| 221 | bleu (#383662) | character/nightborne/female/nightbornefemaleskin06_01.blp |  |
| 222 | violet (#5d546f) | character/nightborne/female/nightbornefemaleskin06_02.blp |  |
| 223 | bleu (#393d4c) | character/nightborne/female/nightbornefemaleskin06_03.blp |  |
| 224 | bleu (#303048) | character/nightborne/female/nightbornefemaleskin06_04.blp |  |
| 225 | gris (#5c5c60) | character/nightborne/female/nightbornefemaleskin06_05.blp |  |
| 226 | gris foncé (#3c3642) | character/nightborne/female/nightbornefemaleskin06_06.blp |  |
| 227 | gris foncé (#40474f) | character/nightborne/female/nightbornefemaleskin06_07.blp |  |
| 228 | bleu (#2e3e4c) | character/nightborne/female/nightbornefemaleskin06_08.blp |  |
| 229 | bleu foncé (#2d2f3e) | character/nightborne/female/nightbornefemaleskin06_09.blp |  |
| 230 | bleu (#334259) | character/nightborne/female/nightbornefemaleskin07_00.blp |  |
| 231 | bleu (#383660) | character/nightborne/female/nightbornefemaleskin07_01.blp |  |
| 232 | violet (#5f566e) | character/nightborne/female/nightbornefemaleskin07_02.blp |  |
| 233 | bleu (#393d49) | character/nightborne/female/nightbornefemaleskin07_03.blp |  |
| 234 | bleu (#303045) | character/nightborne/female/nightbornefemaleskin07_04.blp |  |
| 235 | gris (#5e5e5e) | character/nightborne/female/nightbornefemaleskin07_05.blp |  |
| 236 | gris foncé (#3c363e) | character/nightborne/female/nightbornefemaleskin07_06.blp |  |
| 237 | gris foncé (#40484c) | character/nightborne/female/nightbornefemaleskin07_07.blp |  |
| 238 | bleu (#2d3e49) | character/nightborne/female/nightbornefemaleskin07_08.blp |  |
| 239 | bleu foncé (#2c2e3a) | character/nightborne/female/nightbornefemaleskin07_09.blp |  |

### Nightborne - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | character/nightborne/male/nightbornemalefacelower00_00.blp |  |
| 1 | visage | character/nightborne/male/nightbornemalefacelower01_00.blp |  |
| 2 | visage | character/nightborne/male/nightbornemalefacelower02_00.blp |  |
| 3 | visage | character/nightborne/male/nightbornemalefacelower03_00.blp |  |
| 4 | visage | character/nightborne/male/nightbornemalefacelower04_00.blp |  |
| 5 | visage | character/nightborne/male/nightbornemalefacelower05_00.blp |  |
| 6 | visage | character/nightborne/male/nightbornemalefacelower06_00.blp |  |
| 7 | visage | character/nightborne/male/nightbornemalefacelower07_00.blp |  |
| 8 | visage | character/nightborne/male/nightbornemalefacelower08_00.blp |  |
| 9 | visage | character/nightborne/male/nightbornemalefacelower09_00.blp |  |
| 10 | visage | character/nightborne/male/nightbornemalefacelower10_00.blp |  |
| 11 | visage | character/nightborne/male/nightbornemalefacelower11_00.blp |  |
| 12 | visage | character/nightborne/male/nightbornemalefacelower12_00.blp |  |
| 13 | visage | character/nightborne/male/nightbornemalefacelower13_00.blp |  |
| 14 | visage | character/nightborne/male/nightbornemalefacelower14_00.blp |  |
| 15 | visage | character/nightborne/male/nightbornemalefacelower15_00.blp |  |
| 16 | visage | character/nightborne/male/nightbornemalefacelower16_00.blp |  |
| 17 | visage | character/nightborne/male/nightbornemalefacelower17_00.blp |  |
| 18 | visage | character/nightborne/male/nightbornemalefacelower18_00.blp |  |
| 19 | visage | character/nightborne/male/nightbornemalefacelower19_00.blp |  |

### Nightborne - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | character/nightborne/female/nightbornefemalefacelower00_00.blp |  |
| 1 | visage | character/nightborne/female/nightbornefemalefacelower01_00.blp |  |
| 2 | visage | character/nightborne/female/nightbornefemalefacelower02_00.blp |  |
| 3 | visage | character/nightborne/female/nightbornefemalefacelower03_00.blp |  |
| 4 | visage | character/nightborne/female/nightbornefemalefacelower04_00.blp |  |
| 5 | visage | character/nightborne/female/nightbornefemalefacelower05_00.blp |  |
| 6 | visage | character/nightborne/female/nightbornefemalefacelower06_00.blp |  |
| 7 | visage | character/nightborne/female/nightbornefemalefacelower07_00.blp |  |
| 8 | visage | character/nightborne/female/nightbornefemalefacelower08_00.blp |  |
| 9 | visage | character/nightborne/female/nightbornefemalefacelower09_00.blp |  |
| 10 | visage | character/nightborne/female/nightbornefemalefacelower10_00.blp |  |
| 11 | visage | character/nightborne/female/nightbornefemalefacelower11_00.blp |  |
| 12 | visage | character/nightborne/female/nightbornefemalefacelower12_00.blp |  |
| 13 | visage | character/nightborne/female/nightbornefemalefacelower13_00.blp |  |
| 14 | visage | character/nightborne/female/nightbornefemalefacelower14_00.blp |  |
| 15 | visage | character/nightborne/female/nightbornefemalefacelower15_00.blp |  |
| 16 | visage | character/nightborne/female/nightbornefemalefacelower16_00.blp |  |
| 17 | visage | character/nightborne/female/nightbornefemalefacelower17_00.blp |  |
| 18 | visage | character/nightborne/female/nightbornefemalefacelower18_00.blp |  |
| 19 | visage | character/nightborne/female/nightbornefemalefacelower19_00.blp |  |

### Nightborne - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 001 |  |
| 2 | variante | géoset 002 |  |
| 3 | variante | géoset 003 |  |
| 4 | variante | géoset 004 |  |
| 5 | variante | géoset 005 |  |
| 6 | variante | géoset 006 |  |
| 7 | variante | géoset 007 |  |
| 8 | variante | géoset 008 |  |
| 9 | variante | géoset 009 |  |
| 10 | variante | géoset 010 |  |
| 11 | variante | géoset 011 |  |
| 12 | variante | géoset 012 |  |
| 13 | variante | géoset 013 |  |
| 14 | variante | géoset 014 |  |
| 15 | variante | géoset 015 |  |
| 16 | variante | géoset 016 |  |

### Nightborne - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 001 |  |
| 2 | variante | géoset 002 |  |
| 3 | variante | géoset 003 |  |
| 4 | variante | géoset 004 |  |
| 5 | variante | géoset 005 |  |
| 6 | variante | géoset 006 |  |
| 7 | variante | géoset 007 |  |
| 8 | variante | géoset 008 |  |
| 9 | variante | géoset 009 |  |
| 10 | variante | géoset 010 |  |
| 11 | variante | géoset 011 |  |
| 12 | variante | géoset 012 |  |
| 13 | variante | géoset 013 |  |
| 14 | variante | géoset 014 |  |
| 15 | variante | géoset 015 |  |
| 16 | variante | géoset 016 |  |

### Nightborne - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#838d9d) | character/nightborne/nightbornehair_00_00.blp |  |
| 1 | bleu (#7b8194) | character/nightborne/nightbornehair_00_01.blp |  |
| 2 | bleu (#778592) | character/nightborne/nightbornehair_00_02.blp |  |
| 3 | bleu (#81868d) | character/nightborne/nightbornehair_00_03.blp |  |
| 4 | bleu (#646b7a) | character/nightborne/nightbornehair_00_04.blp |  |
| 5 | bleu (#666e7f) | character/nightborne/nightbornehair_00_05.blp |  |
| 6 | bleu (#6d7c89) | character/nightborne/nightbornehair_00_06.blp |  |
| 7 | bleu (#5d677d) | character/nightborne/nightbornehair_00_07.blp |  |
| 8 | bleu (#64677a) | character/nightborne/nightbornehair_00_08.blp |  |
| 9 | bleu (#5f6b77) | character/nightborne/nightbornehair_00_09.blp |  |
| 10 | bleu (#616976) | character/nightborne/nightbornehair_00_10.blp |  |
| 11 | bleu (#839190) | character/nightborne/nightbornehair_01_00.blp |  |
| 12 | bleu (#7b8587) | character/nightborne/nightbornehair_01_01.blp |  |
| 13 | turquoise (#778985) | character/nightborne/nightbornehair_01_02.blp |  |
| 14 | vert (#818a7f) | character/nightborne/nightbornehair_01_03.blp |  |
| 15 | bleu (#64706c) | character/nightborne/nightbornehair_01_04.blp |  |
| 16 | bleu (#667371) | character/nightborne/nightbornehair_01_05.blp |  |
| 17 | turquoise (#6d807b) | character/nightborne/nightbornehair_01_06.blp |  |
| 18 | bleu (#5d6b6f) | character/nightborne/nightbornehair_01_07.blp |  |
| 19 | bleu (#646c6c) | character/nightborne/nightbornehair_01_08.blp |  |
| 20 | turquoise (#5f6f69) | character/nightborne/nightbornehair_01_09.blp |  |
| 21 | gris (#616e68) | character/nightborne/nightbornehair_01_10.blp |  |
| 22 | bleu (#8f8e90) | character/nightborne/nightbornehair_02_00.blp |  |
| 23 | bleu (#878287) | character/nightborne/nightbornehair_02_01.blp |  |
| 24 | turquoise (#838685) | character/nightborne/nightbornehair_02_02.blp |  |
| 25 | jaune (#8d8780) | character/nightborne/nightbornehair_02_03.blp |  |
| 26 | bleu (#706d6d) | character/nightborne/nightbornehair_02_04.blp |  |
| 27 | bleu (#726f72) | character/nightborne/nightbornehair_02_05.blp |  |
| 28 | turquoise (#7a7d7c) | character/nightborne/nightbornehair_02_06.blp |  |
| 29 | bleu (#6a686f) | character/nightborne/nightbornehair_02_07.blp |  |
| 30 | bleu (#71686c) | character/nightborne/nightbornehair_02_08.blp |  |
| 31 | turquoise (#6b6c6a) | character/nightborne/nightbornehair_02_09.blp |  |
| 32 | gris (#6e6a68) | character/nightborne/nightbornehair_02_10.blp |  |
| 33 | bleu (#8a869e) | character/nightborne/nightbornehair_03_00.blp |  |
| 34 | bleu (#827a95) | character/nightborne/nightbornehair_03_01.blp |  |
| 35 | bleu (#7e7e93) | character/nightborne/nightbornehair_03_02.blp |  |
| 36 | bleu (#887f8e) | character/nightborne/nightbornehair_03_03.blp |  |
| 37 | bleu (#6b657b) | character/nightborne/nightbornehair_03_04.blp |  |
| 38 | bleu (#6d6780) | character/nightborne/nightbornehair_03_05.blp |  |
| 39 | bleu (#75758a) | character/nightborne/nightbornehair_03_06.blp |  |
| 40 | bleu (#64607e) | character/nightborne/nightbornehair_03_07.blp |  |
| 41 | violet (#6b607a) | character/nightborne/nightbornehair_03_08.blp |  |
| 42 | bleu (#666478) | character/nightborne/nightbornehair_03_09.blp |  |
| 43 | gris (#696277) | character/nightborne/nightbornehair_03_10.blp |  |
| 44 | bleu (#8e8994) | character/nightborne/nightbornehair_04_00.blp |  |
| 45 | bleu (#867d8b) | character/nightborne/nightbornehair_04_01.blp |  |
| 46 | bleu (#828189) | character/nightborne/nightbornehair_04_02.blp |  |
| 47 | bleu (#8c8284) | character/nightborne/nightbornehair_04_03.blp |  |
| 48 | bleu (#6f6871) | character/nightborne/nightbornehair_04_04.blp |  |
| 49 | bleu (#716a76) | character/nightborne/nightbornehair_04_05.blp |  |
| 50 | bleu (#797880) | character/nightborne/nightbornehair_04_06.blp |  |
| 51 | bleu (#696373) | character/nightborne/nightbornehair_04_07.blp |  |
| 52 | bleu (#706470) | character/nightborne/nightbornehair_04_08.blp |  |
| 53 | bleu (#6a676e) | character/nightborne/nightbornehair_04_09.blp |  |
| 54 | bleu (#6d666c) | character/nightborne/nightbornehair_04_10.blp |  |
| 55 | bleu (#838f9f) | character/nightborne/nightbornehair_05_00.blp |  |
| 56 | bleu (#7b8396) | character/nightborne/nightbornehair_05_01.blp |  |
| 57 | bleu (#778794) | character/nightborne/nightbornehair_05_02.blp |  |
| 58 | bleu (#81888f) | character/nightborne/nightbornehair_05_03.blp |  |
| 59 | bleu (#646e7c) | character/nightborne/nightbornehair_05_04.blp |  |
| 60 | bleu (#667081) | character/nightborne/nightbornehair_05_05.blp |  |
| 61 | bleu (#6d7e8b) | character/nightborne/nightbornehair_05_06.blp |  |
| 62 | bleu (#5d697f) | character/nightborne/nightbornehair_05_07.blp |  |
| 63 | bleu (#64697c) | character/nightborne/nightbornehair_05_08.blp |  |
| 64 | bleu (#5e6d79) | character/nightborne/nightbornehair_05_09.blp |  |
| 65 | gris (#616c78) | character/nightborne/nightbornehair_05_10.blp |  |
| 66 | gris (#84928c) | character/nightborne/nightbornehair_06_00.blp |  |
| 67 | bleu (#7c8684) | character/nightborne/nightbornehair_06_01.blp |  |
| 68 | turquoise (#778a82) | character/nightborne/nightbornehair_06_02.blp |  |
| 69 | vert (#818b7c) | character/nightborne/nightbornehair_06_03.blp |  |
| 70 | bleu (#647069) | character/nightborne/nightbornehair_06_04.blp |  |
| 71 | bleu (#66736e) | character/nightborne/nightbornehair_06_05.blp |  |
| 72 | turquoise (#6e8178) | character/nightborne/nightbornehair_06_06.blp |  |
| 73 | bleu (#5e6c6c) | character/nightborne/nightbornehair_06_07.blp |  |
| 74 | bleu (#656c69) | character/nightborne/nightbornehair_06_08.blp |  |
| 75 | turquoise (#5f7066) | character/nightborne/nightbornehair_06_09.blp |  |
| 76 | gris (#626f65) | character/nightborne/nightbornehair_06_10.blp |  |
| 77 | bleu (#8c8c97) | character/nightborne/nightbornehair_07_00.blp |  |
| 78 | bleu (#84808f) | character/nightborne/nightbornehair_07_01.blp |  |
| 79 | turquoise (#80848d) | character/nightborne/nightbornehair_07_02.blp |  |
| 80 | jaune (#8a8687) | character/nightborne/nightbornehair_07_03.blp |  |
| 81 | bleu (#6d6b74) | character/nightborne/nightbornehair_07_04.blp |  |
| 82 | bleu (#6f6e79) | character/nightborne/nightbornehair_07_05.blp |  |
| 83 | bleu (#777b83) | character/nightborne/nightbornehair_07_06.blp |  |
| 84 | bleu (#666777) | character/nightborne/nightbornehair_07_07.blp |  |
| 85 | bleu (#6d6774) | character/nightborne/nightbornehair_07_08.blp |  |
| 86 | bleu (#686b71) | character/nightborne/nightbornehair_07_09.blp |  |
| 87 | bleu (#6a6970) | character/nightborne/nightbornehair_07_10.blp |  |
| 88 | bleu (#8883a5) | character/nightborne/nightbornehair_08_00.blp |  |
| 89 | bleu (#81779d) | character/nightborne/nightbornehair_08_01.blp |  |
| 90 | bleu (#7c7b9b) | character/nightborne/nightbornehair_08_02.blp |  |
| 91 | bleu (#867c95) | character/nightborne/nightbornehair_08_03.blp |  |
| 92 | bleu (#696282) | character/nightborne/nightbornehair_08_04.blp |  |
| 93 | bleu (#6b6487) | character/nightborne/nightbornehair_08_05.blp |  |
| 94 | bleu (#737292) | character/nightborne/nightbornehair_08_06.blp |  |
| 95 | bleu (#635d85) | character/nightborne/nightbornehair_08_07.blp |  |
| 96 | violet (#6a5d82) | character/nightborne/nightbornehair_08_08.blp |  |
| 97 | bleu (#64617f) | character/nightborne/nightbornehair_08_09.blp |  |
| 98 | bleu (#675f7e) | character/nightborne/nightbornehair_08_10.blp |  |
| 99 | bleu (#8b8392) | character/nightborne/nightbornehair_09_00.blp |  |
| 100 | bleu (#837789) | character/nightborne/nightbornehair_09_01.blp |  |
| 101 | bleu (#7f7b87) | character/nightborne/nightbornehair_09_02.blp |  |
| 102 | bleu (#897c82) | character/nightborne/nightbornehair_09_03.blp |  |
| 103 | bleu (#6c616e) | character/nightborne/nightbornehair_09_04.blp |  |
| 104 | bleu (#6e6474) | character/nightborne/nightbornehair_09_05.blp |  |
| 105 | bleu (#76717e) | character/nightborne/nightbornehair_09_06.blp |  |
| 106 | bleu (#655d71) | character/nightborne/nightbornehair_09_07.blp |  |
| 107 | bleu (#6d5d6e) | character/nightborne/nightbornehair_09_08.blp |  |
| 108 | bleu (#67616c) | character/nightborne/nightbornehair_09_09.blp |  |
| 109 | bleu (#695f6a) | character/nightborne/nightbornehair_09_10.blp |  |
| 110 | bleu (#7d88a0) | character/nightborne/nightbornehair_10_00.blp |  |
| 111 | bleu (#757c98) | character/nightborne/nightbornehair_10_01.blp |  |
| 112 | bleu (#718096) | character/nightborne/nightbornehair_10_02.blp |  |
| 113 | bleu (#7b8190) | character/nightborne/nightbornehair_10_03.blp |  |
| 114 | bleu (#5e667d) | character/nightborne/nightbornehair_10_04.blp |  |
| 115 | bleu (#606982) | character/nightborne/nightbornehair_10_05.blp |  |
| 116 | bleu (#67778c) | character/nightborne/nightbornehair_10_06.blp |  |
| 117 | bleu (#576280) | character/nightborne/nightbornehair_10_07.blp |  |
| 118 | bleu (#5e627d) | character/nightborne/nightbornehair_10_08.blp |  |
| 119 | bleu (#58667a) | character/nightborne/nightbornehair_10_09.blp |  |
| 120 | bleu (#5b647a) | character/nightborne/nightbornehair_10_10.blp |  |
| 121 | bleu (#7b8f8e) | character/nightborne/nightbornehair_11_00.blp |  |
| 122 | bleu (#738386) | character/nightborne/nightbornehair_11_01.blp |  |
| 123 | turquoise (#6f8784) | character/nightborne/nightbornehair_11_02.blp |  |
| 124 | vert (#79887e) | character/nightborne/nightbornehair_11_03.blp |  |
| 125 | bleu (#5c6e6b) | character/nightborne/nightbornehair_11_04.blp |  |
| 126 | bleu (#5e7170) | character/nightborne/nightbornehair_11_05.blp |  |
| 127 | bleu (#667e7a) | character/nightborne/nightbornehair_11_06.blp |  |
| 128 | bleu (#55696e) | character/nightborne/nightbornehair_11_07.blp |  |
| 129 | bleu (#5d6a6b) | character/nightborne/nightbornehair_11_08.blp |  |
| 130 | bleu (#576d68) | character/nightborne/nightbornehair_11_09.blp |  |
| 131 | bleu (#596c66) | character/nightborne/nightbornehair_11_10.blp |  |
| 132 | bleu (#898b8e) | character/nightborne/nightbornehair_12_00.blp |  |
| 133 | bleu (#817f85) | character/nightborne/nightbornehair_12_01.blp |  |
| 134 | turquoise (#7d8383) | character/nightborne/nightbornehair_12_02.blp |  |
| 135 | jaune (#87857e) | character/nightborne/nightbornehair_12_03.blp |  |
| 136 | bleu (#6a6a6b) | character/nightborne/nightbornehair_12_04.blp |  |
| 137 | bleu (#6c6d70) | character/nightborne/nightbornehair_12_05.blp |  |
| 138 | turquoise (#747a7a) | character/nightborne/nightbornehair_12_06.blp |  |
| 139 | bleu (#63656e) | character/nightborne/nightbornehair_12_07.blp |  |
| 140 | bleu (#6a666b) | character/nightborne/nightbornehair_12_08.blp |  |
| 141 | bleu (#656968) | character/nightborne/nightbornehair_12_09.blp |  |
| 142 | bleu (#676866) | character/nightborne/nightbornehair_12_10.blp |  |
| 143 | bleu (#85819c) | character/nightborne/nightbornehair_13_00.blp |  |
| 144 | bleu (#7d7693) | character/nightborne/nightbornehair_13_01.blp |  |
| 145 | bleu (#797991) | character/nightborne/nightbornehair_13_02.blp |  |
| 146 | bleu (#827b8c) | character/nightborne/nightbornehair_13_03.blp |  |
| 147 | bleu (#666079) | character/nightborne/nightbornehair_13_04.blp |  |
| 148 | bleu (#68637e) | character/nightborne/nightbornehair_13_05.blp |  |
| 149 | bleu (#6f7088) | character/nightborne/nightbornehair_13_06.blp |  |
| 150 | bleu (#5f5c7c) | character/nightborne/nightbornehair_13_07.blp |  |
| 151 | violet (#665c78) | character/nightborne/nightbornehair_13_08.blp |  |
| 152 | bleu (#606076) | character/nightborne/nightbornehair_13_09.blp |  |
| 153 | bleu (#635e75) | character/nightborne/nightbornehair_13_10.blp |  |

### Nightborne - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#838d9d) | character/nightborne/nightbornehair_00_00.blp |  |
| 1 | bleu (#7b8194) | character/nightborne/nightbornehair_00_01.blp |  |
| 2 | bleu (#778592) | character/nightborne/nightbornehair_00_02.blp |  |
| 3 | bleu (#81868d) | character/nightborne/nightbornehair_00_03.blp |  |
| 4 | bleu (#646b7a) | character/nightborne/nightbornehair_00_04.blp |  |
| 5 | bleu (#666e7f) | character/nightborne/nightbornehair_00_05.blp |  |
| 6 | bleu (#6d7c89) | character/nightborne/nightbornehair_00_06.blp |  |
| 7 | bleu (#5d677d) | character/nightborne/nightbornehair_00_07.blp |  |
| 8 | bleu (#64677a) | character/nightborne/nightbornehair_00_08.blp |  |
| 9 | bleu (#5f6b77) | character/nightborne/nightbornehair_00_09.blp |  |
| 10 | bleu (#616976) | character/nightborne/nightbornehair_00_10.blp |  |
| 11 | bleu (#839190) | character/nightborne/nightbornehair_01_00.blp |  |
| 12 | bleu (#7b8587) | character/nightborne/nightbornehair_01_01.blp |  |
| 13 | turquoise (#778985) | character/nightborne/nightbornehair_01_02.blp |  |
| 14 | vert (#818a7f) | character/nightborne/nightbornehair_01_03.blp |  |
| 15 | bleu (#64706c) | character/nightborne/nightbornehair_01_04.blp |  |
| 16 | bleu (#667371) | character/nightborne/nightbornehair_01_05.blp |  |
| 17 | turquoise (#6d807b) | character/nightborne/nightbornehair_01_06.blp |  |
| 18 | bleu (#5d6b6f) | character/nightborne/nightbornehair_01_07.blp |  |
| 19 | bleu (#646c6c) | character/nightborne/nightbornehair_01_08.blp |  |
| 20 | turquoise (#5f6f69) | character/nightborne/nightbornehair_01_09.blp |  |
| 21 | gris (#616e68) | character/nightborne/nightbornehair_01_10.blp |  |
| 22 | bleu (#8f8e90) | character/nightborne/nightbornehair_02_00.blp |  |
| 23 | bleu (#878287) | character/nightborne/nightbornehair_02_01.blp |  |
| 24 | turquoise (#838685) | character/nightborne/nightbornehair_02_02.blp |  |
| 25 | jaune (#8d8780) | character/nightborne/nightbornehair_02_03.blp |  |
| 26 | bleu (#706d6d) | character/nightborne/nightbornehair_02_04.blp |  |
| 27 | bleu (#726f72) | character/nightborne/nightbornehair_02_05.blp |  |
| 28 | turquoise (#7a7d7c) | character/nightborne/nightbornehair_02_06.blp |  |
| 29 | bleu (#6a686f) | character/nightborne/nightbornehair_02_07.blp |  |
| 30 | bleu (#71686c) | character/nightborne/nightbornehair_02_08.blp |  |
| 31 | turquoise (#6b6c6a) | character/nightborne/nightbornehair_02_09.blp |  |
| 32 | gris (#6e6a68) | character/nightborne/nightbornehair_02_10.blp |  |
| 33 | bleu (#8a869e) | character/nightborne/nightbornehair_03_00.blp |  |
| 34 | bleu (#827a95) | character/nightborne/nightbornehair_03_01.blp |  |
| 35 | bleu (#7e7e93) | character/nightborne/nightbornehair_03_02.blp |  |
| 36 | bleu (#887f8e) | character/nightborne/nightbornehair_03_03.blp |  |
| 37 | bleu (#6b657b) | character/nightborne/nightbornehair_03_04.blp |  |
| 38 | bleu (#6d6780) | character/nightborne/nightbornehair_03_05.blp |  |
| 39 | bleu (#75758a) | character/nightborne/nightbornehair_03_06.blp |  |
| 40 | bleu (#64607e) | character/nightborne/nightbornehair_03_07.blp |  |
| 41 | violet (#6b607a) | character/nightborne/nightbornehair_03_08.blp |  |
| 42 | bleu (#666478) | character/nightborne/nightbornehair_03_09.blp |  |
| 43 | gris (#696277) | character/nightborne/nightbornehair_03_10.blp |  |
| 44 | bleu (#8e8994) | character/nightborne/nightbornehair_04_00.blp |  |
| 45 | bleu (#867d8b) | character/nightborne/nightbornehair_04_01.blp |  |
| 46 | bleu (#828189) | character/nightborne/nightbornehair_04_02.blp |  |
| 47 | bleu (#8c8284) | character/nightborne/nightbornehair_04_03.blp |  |
| 48 | bleu (#6f6871) | character/nightborne/nightbornehair_04_04.blp |  |
| 49 | bleu (#716a76) | character/nightborne/nightbornehair_04_05.blp |  |
| 50 | bleu (#797880) | character/nightborne/nightbornehair_04_06.blp |  |
| 51 | bleu (#696373) | character/nightborne/nightbornehair_04_07.blp |  |
| 52 | bleu (#706470) | character/nightborne/nightbornehair_04_08.blp |  |
| 53 | bleu (#6a676e) | character/nightborne/nightbornehair_04_09.blp |  |
| 54 | bleu (#6d666c) | character/nightborne/nightbornehair_04_10.blp |  |
| 55 | bleu (#838f9f) | character/nightborne/nightbornehair_05_00.blp |  |
| 56 | bleu (#7b8396) | character/nightborne/nightbornehair_05_01.blp |  |
| 57 | bleu (#778794) | character/nightborne/nightbornehair_05_02.blp |  |
| 58 | bleu (#81888f) | character/nightborne/nightbornehair_05_03.blp |  |
| 59 | bleu (#646e7c) | character/nightborne/nightbornehair_05_04.blp |  |
| 60 | bleu (#667081) | character/nightborne/nightbornehair_05_05.blp |  |
| 61 | bleu (#6d7e8b) | character/nightborne/nightbornehair_05_06.blp |  |
| 62 | bleu (#5d697f) | character/nightborne/nightbornehair_05_07.blp |  |
| 63 | bleu (#64697c) | character/nightborne/nightbornehair_05_08.blp |  |
| 64 | bleu (#5e6d79) | character/nightborne/nightbornehair_05_09.blp |  |
| 65 | gris (#616c78) | character/nightborne/nightbornehair_05_10.blp |  |
| 66 | gris (#84928c) | character/nightborne/nightbornehair_06_00.blp |  |
| 67 | bleu (#7c8684) | character/nightborne/nightbornehair_06_01.blp |  |
| 68 | turquoise (#778a82) | character/nightborne/nightbornehair_06_02.blp |  |
| 69 | vert (#818b7c) | character/nightborne/nightbornehair_06_03.blp |  |
| 70 | bleu (#647069) | character/nightborne/nightbornehair_06_04.blp |  |
| 71 | bleu (#66736e) | character/nightborne/nightbornehair_06_05.blp |  |
| 72 | turquoise (#6e8178) | character/nightborne/nightbornehair_06_06.blp |  |
| 73 | bleu (#5e6c6c) | character/nightborne/nightbornehair_06_07.blp |  |
| 74 | bleu (#656c69) | character/nightborne/nightbornehair_06_08.blp |  |
| 75 | turquoise (#5f7066) | character/nightborne/nightbornehair_06_09.blp |  |
| 76 | gris (#626f65) | character/nightborne/nightbornehair_06_10.blp |  |
| 77 | bleu (#8c8c97) | character/nightborne/nightbornehair_07_00.blp |  |
| 78 | bleu (#84808f) | character/nightborne/nightbornehair_07_01.blp |  |
| 79 | turquoise (#80848d) | character/nightborne/nightbornehair_07_02.blp |  |
| 80 | jaune (#8a8687) | character/nightborne/nightbornehair_07_03.blp |  |
| 81 | bleu (#6d6b74) | character/nightborne/nightbornehair_07_04.blp |  |
| 82 | bleu (#6f6e79) | character/nightborne/nightbornehair_07_05.blp |  |
| 83 | bleu (#777b83) | character/nightborne/nightbornehair_07_06.blp |  |
| 84 | bleu (#666777) | character/nightborne/nightbornehair_07_07.blp |  |
| 85 | bleu (#6d6774) | character/nightborne/nightbornehair_07_08.blp |  |
| 86 | bleu (#686b71) | character/nightborne/nightbornehair_07_09.blp |  |
| 87 | bleu (#6a6970) | character/nightborne/nightbornehair_07_10.blp |  |
| 88 | bleu (#8883a5) | character/nightborne/nightbornehair_08_00.blp |  |
| 89 | bleu (#81779d) | character/nightborne/nightbornehair_08_01.blp |  |
| 90 | bleu (#7c7b9b) | character/nightborne/nightbornehair_08_02.blp |  |
| 91 | bleu (#867c95) | character/nightborne/nightbornehair_08_03.blp |  |
| 92 | bleu (#696282) | character/nightborne/nightbornehair_08_04.blp |  |
| 93 | bleu (#6b6487) | character/nightborne/nightbornehair_08_05.blp |  |
| 94 | bleu (#737292) | character/nightborne/nightbornehair_08_06.blp |  |
| 95 | bleu (#635d85) | character/nightborne/nightbornehair_08_07.blp |  |
| 96 | violet (#6a5d82) | character/nightborne/nightbornehair_08_08.blp |  |
| 97 | bleu (#64617f) | character/nightborne/nightbornehair_08_09.blp |  |
| 98 | bleu (#675f7e) | character/nightborne/nightbornehair_08_10.blp |  |
| 99 | bleu (#8b8392) | character/nightborne/nightbornehair_09_00.blp |  |
| 100 | bleu (#837789) | character/nightborne/nightbornehair_09_01.blp |  |
| 101 | bleu (#7f7b87) | character/nightborne/nightbornehair_09_02.blp |  |
| 102 | bleu (#897c82) | character/nightborne/nightbornehair_09_03.blp |  |
| 103 | bleu (#6c616e) | character/nightborne/nightbornehair_09_04.blp |  |
| 104 | bleu (#6e6474) | character/nightborne/nightbornehair_09_05.blp |  |
| 105 | bleu (#76717e) | character/nightborne/nightbornehair_09_06.blp |  |
| 106 | bleu (#655d71) | character/nightborne/nightbornehair_09_07.blp |  |
| 107 | bleu (#6d5d6e) | character/nightborne/nightbornehair_09_08.blp |  |
| 108 | bleu (#67616c) | character/nightborne/nightbornehair_09_09.blp |  |
| 109 | bleu (#695f6a) | character/nightborne/nightbornehair_09_10.blp |  |
| 110 | bleu (#7d88a0) | character/nightborne/nightbornehair_10_00.blp |  |
| 111 | bleu (#757c98) | character/nightborne/nightbornehair_10_01.blp |  |
| 112 | bleu (#718096) | character/nightborne/nightbornehair_10_02.blp |  |
| 113 | bleu (#7b8190) | character/nightborne/nightbornehair_10_03.blp |  |
| 114 | bleu (#5e667d) | character/nightborne/nightbornehair_10_04.blp |  |
| 115 | bleu (#606982) | character/nightborne/nightbornehair_10_05.blp |  |
| 116 | bleu (#67778c) | character/nightborne/nightbornehair_10_06.blp |  |
| 117 | bleu (#576280) | character/nightborne/nightbornehair_10_07.blp |  |
| 118 | bleu (#5e627d) | character/nightborne/nightbornehair_10_08.blp |  |
| 119 | bleu (#58667a) | character/nightborne/nightbornehair_10_09.blp |  |
| 120 | bleu (#5b647a) | character/nightborne/nightbornehair_10_10.blp |  |
| 121 | bleu (#7b8f8e) | character/nightborne/nightbornehair_11_00.blp |  |
| 122 | bleu (#738386) | character/nightborne/nightbornehair_11_01.blp |  |
| 123 | turquoise (#6f8784) | character/nightborne/nightbornehair_11_02.blp |  |
| 124 | vert (#79887e) | character/nightborne/nightbornehair_11_03.blp |  |
| 125 | bleu (#5c6e6b) | character/nightborne/nightbornehair_11_04.blp |  |
| 126 | bleu (#5e7170) | character/nightborne/nightbornehair_11_05.blp |  |
| 127 | bleu (#667e7a) | character/nightborne/nightbornehair_11_06.blp |  |
| 128 | bleu (#55696e) | character/nightborne/nightbornehair_11_07.blp |  |
| 129 | bleu (#5d6a6b) | character/nightborne/nightbornehair_11_08.blp |  |
| 130 | bleu (#576d68) | character/nightborne/nightbornehair_11_09.blp |  |
| 131 | bleu (#596c66) | character/nightborne/nightbornehair_11_10.blp |  |
| 132 | bleu (#898b8e) | character/nightborne/nightbornehair_12_00.blp |  |
| 133 | bleu (#817f85) | character/nightborne/nightbornehair_12_01.blp |  |
| 134 | turquoise (#7d8383) | character/nightborne/nightbornehair_12_02.blp |  |
| 135 | jaune (#87857e) | character/nightborne/nightbornehair_12_03.blp |  |
| 136 | bleu (#6a6a6b) | character/nightborne/nightbornehair_12_04.blp |  |
| 137 | bleu (#6c6d70) | character/nightborne/nightbornehair_12_05.blp |  |
| 138 | turquoise (#747a7a) | character/nightborne/nightbornehair_12_06.blp |  |
| 139 | bleu (#63656e) | character/nightborne/nightbornehair_12_07.blp |  |
| 140 | bleu (#6a666b) | character/nightborne/nightbornehair_12_08.blp |  |
| 141 | bleu (#656968) | character/nightborne/nightbornehair_12_09.blp |  |
| 142 | bleu (#676866) | character/nightborne/nightbornehair_12_10.blp |  |
| 143 | bleu (#85819c) | character/nightborne/nightbornehair_13_00.blp |  |
| 144 | bleu (#7d7693) | character/nightborne/nightbornehair_13_01.blp |  |
| 145 | bleu (#797991) | character/nightborne/nightbornehair_13_02.blp |  |
| 146 | bleu (#827b8c) | character/nightborne/nightbornehair_13_03.blp |  |
| 147 | bleu (#666079) | character/nightborne/nightbornehair_13_04.blp |  |
| 148 | bleu (#68637e) | character/nightborne/nightbornehair_13_05.blp |  |
| 149 | bleu (#6f7088) | character/nightborne/nightbornehair_13_06.blp |  |
| 150 | bleu (#5f5c7c) | character/nightborne/nightbornehair_13_07.blp |  |
| 151 | violet (#665c78) | character/nightborne/nightbornehair_13_08.blp |  |
| 152 | bleu (#606076) | character/nightborne/nightbornehair_13_09.blp |  |
| 153 | bleu (#635e75) | character/nightborne/nightbornehair_13_10.blp |  |

### Nightborne - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 101, géoset 201, géoset 301 |  |
| 1 | variante | géoset 102, géoset 201, géoset 301 |  |
| 2 | variante | géoset 103, géoset 201, géoset 301 |  |
| 3 | variante | géoset 104, géoset 201, géoset 301 |  |
| 4 | variante | géoset 105, géoset 201, géoset 301 |  |
| 5 | variante | géoset 106, géoset 201, géoset 301 |  |
| 6 | variante | géoset 107, géoset 201, géoset 301 |  |
| 7 | variante | géoset 108, géoset 201, géoset 301 |  |
| 8 | variante | géoset 101, géoset 201, géoset 302 |  |
| 9 | variante | géoset 102, géoset 201, géoset 302 |  |
| 10 | variante | géoset 103, géoset 201, géoset 302 |  |
| 11 | variante | géoset 104, géoset 201, géoset 302 |  |
| 12 | variante | géoset 105, géoset 201, géoset 302 |  |
| 13 | variante | géoset 106, géoset 201, géoset 302 |  |
| 14 | variante | géoset 107, géoset 201, géoset 302 |  |
| 15 | variante | géoset 108, géoset 201, géoset 302 |  |
| 16 | variante | géoset 101, géoset 201, géoset 303 |  |
| 17 | variante | géoset 102, géoset 201, géoset 303 |  |
| 18 | variante | géoset 103, géoset 201, géoset 303 |  |
| 19 | variante | géoset 104, géoset 201, géoset 303 |  |
| 20 | variante | géoset 105, géoset 201, géoset 303 |  |
| 21 | variante | géoset 106, géoset 201, géoset 303 |  |
| 22 | variante | géoset 107, géoset 201, géoset 303 |  |
| 23 | variante | géoset 108, géoset 201, géoset 303 |  |
| 24 | variante | géoset 101, géoset 201, géoset 304 |  |
| 25 | variante | géoset 102, géoset 201, géoset 304 |  |
| 26 | variante | géoset 103, géoset 201, géoset 304 |  |
| 27 | variante | géoset 104, géoset 201, géoset 304 |  |
| 28 | variante | géoset 105, géoset 201, géoset 304 |  |
| 29 | variante | géoset 106, géoset 201, géoset 304 |  |
| 30 | variante | géoset 107, géoset 201, géoset 304 |  |
| 31 | variante | géoset 108, géoset 201, géoset 304 |  |
| 32 | variante | géoset 101, géoset 201, géoset 305 |  |
| 33 | variante | géoset 102, géoset 201, géoset 305 |  |
| 34 | variante | géoset 103, géoset 201, géoset 305 |  |
| 35 | variante | géoset 104, géoset 201, géoset 305 |  |
| 36 | variante | géoset 105, géoset 201, géoset 305 |  |
| 37 | variante | géoset 106, géoset 201, géoset 305 |  |
| 38 | variante | géoset 107, géoset 201, géoset 305 |  |
| 39 | variante | géoset 108, géoset 201, géoset 305 |  |
| 40 | variante | géoset 101, géoset 201, géoset 306 |  |
| 41 | variante | géoset 102, géoset 201, géoset 306 |  |
| 42 | variante | géoset 103, géoset 201, géoset 306 |  |
| 43 | variante | géoset 104, géoset 201, géoset 306 |  |
| 44 | variante | géoset 105, géoset 201, géoset 306 |  |
| 45 | variante | géoset 106, géoset 201, géoset 306 |  |
| 46 | variante | géoset 107, géoset 201, géoset 306 |  |
| 47 | variante | géoset 108, géoset 201, géoset 306 |  |
| 48 | variante | géoset 101, géoset 201, géoset 307 |  |
| 49 | variante | géoset 102, géoset 201, géoset 307 |  |
| 50 | variante | géoset 103, géoset 201, géoset 307 |  |
| 51 | variante | géoset 104, géoset 201, géoset 307 |  |
| 52 | variante | géoset 105, géoset 201, géoset 307 |  |
| 53 | variante | géoset 106, géoset 201, géoset 307 |  |
| 54 | variante | géoset 107, géoset 201, géoset 307 |  |
| 55 | variante | géoset 108, géoset 201, géoset 307 |  |
| 56 | variante | géoset 101, géoset 202, géoset 301 |  |
| 57 | variante | géoset 102, géoset 202, géoset 301 |  |
| 58 | variante | géoset 103, géoset 202, géoset 301 |  |
| 59 | variante | géoset 104, géoset 202, géoset 301 |  |
| 60 | variante | géoset 105, géoset 202, géoset 301 |  |
| 61 | variante | géoset 106, géoset 202, géoset 301 |  |
| 62 | variante | géoset 107, géoset 202, géoset 301 |  |
| 63 | variante | géoset 108, géoset 202, géoset 301 |  |
| 64 | variante | géoset 101, géoset 202, géoset 302 |  |
| 65 | variante | géoset 102, géoset 202, géoset 302 |  |
| 66 | variante | géoset 103, géoset 202, géoset 302 |  |
| 67 | variante | géoset 104, géoset 202, géoset 302 |  |
| 68 | variante | géoset 105, géoset 202, géoset 302 |  |
| 69 | variante | géoset 106, géoset 202, géoset 302 |  |
| 70 | variante | géoset 107, géoset 202, géoset 302 |  |
| 71 | variante | géoset 108, géoset 202, géoset 302 |  |
| 72 | variante | géoset 101, géoset 202, géoset 303 |  |
| 73 | variante | géoset 102, géoset 202, géoset 303 |  |
| 74 | variante | géoset 103, géoset 202, géoset 303 |  |
| 75 | variante | géoset 104, géoset 202, géoset 303 |  |
| 76 | variante | géoset 105, géoset 202, géoset 303 |  |
| 77 | variante | géoset 106, géoset 202, géoset 303 |  |
| 78 | variante | géoset 107, géoset 202, géoset 303 |  |
| 79 | variante | géoset 108, géoset 202, géoset 303 |  |
| 80 | variante | géoset 101, géoset 202, géoset 304 |  |
| 81 | variante | géoset 102, géoset 202, géoset 304 |  |
| 82 | variante | géoset 103, géoset 202, géoset 304 |  |
| 83 | variante | géoset 104, géoset 202, géoset 304 |  |
| 84 | variante | géoset 105, géoset 202, géoset 304 |  |
| 85 | variante | géoset 106, géoset 202, géoset 304 |  |
| 86 | variante | géoset 107, géoset 202, géoset 304 |  |
| 87 | variante | géoset 108, géoset 202, géoset 304 |  |
| 88 | variante | géoset 101, géoset 202, géoset 305 |  |
| 89 | variante | géoset 102, géoset 202, géoset 305 |  |
| 90 | variante | géoset 103, géoset 202, géoset 305 |  |
| 91 | variante | géoset 104, géoset 202, géoset 305 |  |
| 92 | variante | géoset 105, géoset 202, géoset 305 |  |
| 93 | variante | géoset 106, géoset 202, géoset 305 |  |
| 94 | variante | géoset 107, géoset 202, géoset 305 |  |
| 95 | variante | géoset 108, géoset 202, géoset 305 |  |
| 96 | variante | géoset 101, géoset 202, géoset 306 |  |
| 97 | variante | géoset 102, géoset 202, géoset 306 |  |
| 98 | variante | géoset 103, géoset 202, géoset 306 |  |
| 99 | variante | géoset 104, géoset 202, géoset 306 |  |
| 100 | variante | géoset 105, géoset 202, géoset 306 |  |
| 101 | variante | géoset 106, géoset 202, géoset 306 |  |
| 102 | variante | géoset 107, géoset 202, géoset 306 |  |
| 103 | variante | géoset 108, géoset 202, géoset 306 |  |
| 104 | variante | géoset 101, géoset 202, géoset 307 |  |
| 105 | variante | géoset 102, géoset 202, géoset 307 |  |
| 106 | variante | géoset 103, géoset 202, géoset 307 |  |
| 107 | variante | géoset 104, géoset 202, géoset 307 |  |
| 108 | variante | géoset 105, géoset 202, géoset 307 |  |
| 109 | variante | géoset 106, géoset 202, géoset 307 |  |
| 110 | variante | géoset 107, géoset 202, géoset 307 |  |
| 111 | variante | géoset 108, géoset 202, géoset 307 |  |
| 112 | variante | géoset 101, géoset 203, géoset 301 |  |
| 113 | variante | géoset 102, géoset 203, géoset 301 |  |
| 114 | variante | géoset 103, géoset 203, géoset 301 |  |
| 115 | variante | géoset 104, géoset 203, géoset 301 |  |
| 116 | variante | géoset 105, géoset 203, géoset 301 |  |
| 117 | variante | géoset 106, géoset 203, géoset 301 |  |
| 118 | variante | géoset 107, géoset 203, géoset 301 |  |
| 119 | variante | géoset 108, géoset 203, géoset 301 |  |
| 120 | variante | géoset 101, géoset 203, géoset 302 |  |
| 121 | variante | géoset 102, géoset 203, géoset 302 |  |
| 122 | variante | géoset 103, géoset 203, géoset 302 |  |
| 123 | variante | géoset 104, géoset 203, géoset 302 |  |
| 124 | variante | géoset 105, géoset 203, géoset 302 |  |
| 125 | variante | géoset 106, géoset 203, géoset 302 |  |
| 126 | variante | géoset 107, géoset 203, géoset 302 |  |
| 127 | variante | géoset 108, géoset 203, géoset 302 |  |
| 128 | variante | géoset 101, géoset 203, géoset 303 |  |
| 129 | variante | géoset 102, géoset 203, géoset 303 |  |
| 130 | variante | géoset 103, géoset 203, géoset 303 |  |
| 131 | variante | géoset 104, géoset 203, géoset 303 |  |
| 132 | variante | géoset 105, géoset 203, géoset 303 |  |
| 133 | variante | géoset 106, géoset 203, géoset 303 |  |
| 134 | variante | géoset 107, géoset 203, géoset 303 |  |
| 135 | variante | géoset 108, géoset 203, géoset 303 |  |
| 136 | variante | géoset 101, géoset 203, géoset 304 |  |
| 137 | variante | géoset 102, géoset 203, géoset 304 |  |
| 138 | variante | géoset 103, géoset 203, géoset 304 |  |
| 139 | variante | géoset 104, géoset 203, géoset 304 |  |
| 140 | variante | géoset 105, géoset 203, géoset 304 |  |
| 141 | variante | géoset 106, géoset 203, géoset 304 |  |
| 142 | variante | géoset 107, géoset 203, géoset 304 |  |
| 143 | variante | géoset 108, géoset 203, géoset 304 |  |
| 144 | variante | géoset 101, géoset 203, géoset 305 |  |
| 145 | variante | géoset 102, géoset 203, géoset 305 |  |
| 146 | variante | géoset 103, géoset 203, géoset 305 |  |
| 147 | variante | géoset 104, géoset 203, géoset 305 |  |
| 148 | variante | géoset 105, géoset 203, géoset 305 |  |
| 149 | variante | géoset 106, géoset 203, géoset 305 |  |
| 150 | variante | géoset 107, géoset 203, géoset 305 |  |
| 151 | variante | géoset 108, géoset 203, géoset 305 |  |
| 152 | variante | géoset 101, géoset 203, géoset 306 |  |
| 153 | variante | géoset 102, géoset 203, géoset 306 |  |
| 154 | variante | géoset 103, géoset 203, géoset 306 |  |
| 155 | variante | géoset 104, géoset 203, géoset 306 |  |
| 156 | variante | géoset 105, géoset 203, géoset 306 |  |
| 157 | variante | géoset 106, géoset 203, géoset 306 |  |
| 158 | variante | géoset 107, géoset 203, géoset 306 |  |
| 159 | variante | géoset 108, géoset 203, géoset 306 |  |
| 160 | variante | géoset 101, géoset 203, géoset 307 |  |
| 161 | variante | géoset 102, géoset 203, géoset 307 |  |
| 162 | variante | géoset 103, géoset 203, géoset 307 |  |
| 163 | variante | géoset 104, géoset 203, géoset 307 |  |
| 164 | variante | géoset 105, géoset 203, géoset 307 |  |
| 165 | variante | géoset 106, géoset 203, géoset 307 |  |
| 166 | variante | géoset 107, géoset 203, géoset 307 |  |
| 167 | variante | géoset 108, géoset 203, géoset 307 |  |
| 168 | variante | géoset 101, géoset 204, géoset 301 |  |
| 169 | variante | géoset 102, géoset 204, géoset 301 |  |
| 170 | variante | géoset 103, géoset 204, géoset 301 |  |
| 171 | variante | géoset 104, géoset 204, géoset 301 |  |
| 172 | variante | géoset 105, géoset 204, géoset 301 |  |
| 173 | variante | géoset 106, géoset 204, géoset 301 |  |
| 174 | variante | géoset 107, géoset 204, géoset 301 |  |
| 175 | variante | géoset 108, géoset 204, géoset 301 |  |
| 176 | variante | géoset 101, géoset 204, géoset 302 |  |
| 177 | variante | géoset 102, géoset 204, géoset 302 |  |
| 178 | variante | géoset 103, géoset 204, géoset 302 |  |
| 179 | variante | géoset 104, géoset 204, géoset 302 |  |
| 180 | variante | géoset 105, géoset 204, géoset 302 |  |
| 181 | variante | géoset 106, géoset 204, géoset 302 |  |
| 182 | variante | géoset 107, géoset 204, géoset 302 |  |
| 183 | variante | géoset 108, géoset 204, géoset 302 |  |
| 184 | variante | géoset 101, géoset 204, géoset 303 |  |
| 185 | variante | géoset 102, géoset 204, géoset 303 |  |
| 186 | variante | géoset 103, géoset 204, géoset 303 |  |
| 187 | variante | géoset 104, géoset 204, géoset 303 |  |
| 188 | variante | géoset 105, géoset 204, géoset 303 |  |
| 189 | variante | géoset 106, géoset 204, géoset 303 |  |
| 190 | variante | géoset 107, géoset 204, géoset 303 |  |
| 191 | variante | géoset 108, géoset 204, géoset 303 |  |
| 192 | variante | géoset 101, géoset 204, géoset 304 |  |
| 193 | variante | géoset 102, géoset 204, géoset 304 |  |
| 194 | variante | géoset 103, géoset 204, géoset 304 |  |
| 195 | variante | géoset 104, géoset 204, géoset 304 |  |
| 196 | variante | géoset 105, géoset 204, géoset 304 |  |
| 197 | variante | géoset 106, géoset 204, géoset 304 |  |
| 198 | variante | géoset 107, géoset 204, géoset 304 |  |
| 199 | variante | géoset 108, géoset 204, géoset 304 |  |
| 200 | variante | géoset 101, géoset 204, géoset 305 |  |
| 201 | variante | géoset 102, géoset 204, géoset 305 |  |
| 202 | variante | géoset 103, géoset 204, géoset 305 |  |
| 203 | variante | géoset 104, géoset 204, géoset 305 |  |
| 204 | variante | géoset 105, géoset 204, géoset 305 |  |
| 205 | variante | géoset 106, géoset 204, géoset 305 |  |
| 206 | variante | géoset 107, géoset 204, géoset 305 |  |
| 207 | variante | géoset 108, géoset 204, géoset 305 |  |
| 208 | variante | géoset 101, géoset 204, géoset 306 |  |
| 209 | variante | géoset 102, géoset 204, géoset 306 |  |
| 210 | variante | géoset 103, géoset 204, géoset 306 |  |
| 211 | variante | géoset 104, géoset 204, géoset 306 |  |
| 212 | variante | géoset 105, géoset 204, géoset 306 |  |
| 213 | variante | géoset 106, géoset 204, géoset 306 |  |
| 214 | variante | géoset 107, géoset 204, géoset 306 |  |
| 215 | variante | géoset 108, géoset 204, géoset 306 |  |
| 216 | variante | géoset 101, géoset 204, géoset 307 |  |
| 217 | variante | géoset 102, géoset 204, géoset 307 |  |
| 218 | variante | géoset 103, géoset 204, géoset 307 |  |
| 219 | variante | géoset 104, géoset 204, géoset 307 |  |
| 220 | variante | géoset 105, géoset 204, géoset 307 |  |
| 221 | variante | géoset 106, géoset 204, géoset 307 |  |
| 222 | variante | géoset 107, géoset 204, géoset 307 |  |
| 223 | variante | géoset 108, géoset 204, géoset 307 |  |

### Nightborne - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 101, géoset 201, géoset 301 |  |
| 1 | variante | géoset 102, géoset 201, géoset 301 |  |
| 2 | variante | géoset 103, géoset 201, géoset 301 |  |
| 3 | variante | géoset 104, géoset 201, géoset 301 |  |
| 4 | variante | géoset 105, géoset 201, géoset 301 |  |
| 5 | variante | géoset 106, géoset 201, géoset 301 |  |
| 6 | variante | géoset 107, géoset 201, géoset 301 |  |
| 7 | variante | géoset 101, géoset 201, géoset 302 |  |
| 8 | variante | géoset 102, géoset 201, géoset 302 |  |
| 9 | variante | géoset 103, géoset 201, géoset 302 |  |
| 10 | variante | géoset 104, géoset 201, géoset 302 |  |
| 11 | variante | géoset 105, géoset 201, géoset 302 |  |
| 12 | variante | géoset 106, géoset 201, géoset 302 |  |
| 13 | variante | géoset 107, géoset 201, géoset 302 |  |
| 14 | variante | géoset 101, géoset 201, géoset 303 |  |
| 15 | variante | géoset 102, géoset 201, géoset 303 |  |
| 16 | variante | géoset 103, géoset 201, géoset 303 |  |
| 17 | variante | géoset 104, géoset 201, géoset 303 |  |
| 18 | variante | géoset 105, géoset 201, géoset 303 |  |
| 19 | variante | géoset 106, géoset 201, géoset 303 |  |
| 20 | variante | géoset 107, géoset 201, géoset 303 |  |
| 21 | variante | géoset 101, géoset 201, géoset 304 |  |
| 22 | variante | géoset 102, géoset 201, géoset 304 |  |
| 23 | variante | géoset 103, géoset 201, géoset 304 |  |
| 24 | variante | géoset 104, géoset 201, géoset 304 |  |
| 25 | variante | géoset 105, géoset 201, géoset 304 |  |
| 26 | variante | géoset 106, géoset 201, géoset 304 |  |
| 27 | variante | géoset 107, géoset 201, géoset 304 |  |
| 28 | variante | géoset 101, géoset 201, géoset 305 |  |
| 29 | variante | géoset 102, géoset 201, géoset 305 |  |
| 30 | variante | géoset 103, géoset 201, géoset 305 |  |
| 31 | variante | géoset 104, géoset 201, géoset 305 |  |
| 32 | variante | géoset 105, géoset 201, géoset 305 |  |
| 33 | variante | géoset 106, géoset 201, géoset 305 |  |
| 34 | variante | géoset 107, géoset 201, géoset 305 |  |
| 35 | variante | géoset 101, géoset 201, géoset 306 |  |
| 36 | variante | géoset 102, géoset 201, géoset 306 |  |
| 37 | variante | géoset 103, géoset 201, géoset 306 |  |
| 38 | variante | géoset 104, géoset 201, géoset 306 |  |
| 39 | variante | géoset 105, géoset 201, géoset 306 |  |
| 40 | variante | géoset 106, géoset 201, géoset 306 |  |
| 41 | variante | géoset 107, géoset 201, géoset 306 |  |
| 42 | variante | géoset 101, géoset 201, géoset 307 |  |
| 43 | variante | géoset 102, géoset 201, géoset 307 |  |
| 44 | variante | géoset 103, géoset 201, géoset 307 |  |
| 45 | variante | géoset 104, géoset 201, géoset 307 |  |
| 46 | variante | géoset 105, géoset 201, géoset 307 |  |
| 47 | variante | géoset 106, géoset 201, géoset 307 |  |
| 48 | variante | géoset 107, géoset 201, géoset 307 |  |
| 49 | variante | géoset 101, géoset 202, géoset 301 |  |
| 50 | variante | géoset 102, géoset 202, géoset 301 |  |
| 51 | variante | géoset 103, géoset 202, géoset 301 |  |
| 52 | variante | géoset 104, géoset 202, géoset 301 |  |
| 53 | variante | géoset 105, géoset 202, géoset 301 |  |
| 54 | variante | géoset 106, géoset 202, géoset 301 |  |
| 55 | variante | géoset 107, géoset 202, géoset 301 |  |
| 56 | variante | géoset 101, géoset 202, géoset 302 |  |
| 57 | variante | géoset 102, géoset 202, géoset 302 |  |
| 58 | variante | géoset 103, géoset 202, géoset 302 |  |
| 59 | variante | géoset 104, géoset 202, géoset 302 |  |
| 60 | variante | géoset 105, géoset 202, géoset 302 |  |
| 61 | variante | géoset 106, géoset 202, géoset 302 |  |
| 62 | variante | géoset 107, géoset 202, géoset 302 |  |
| 63 | variante | géoset 101, géoset 202, géoset 303 |  |
| 64 | variante | géoset 102, géoset 202, géoset 303 |  |
| 65 | variante | géoset 103, géoset 202, géoset 303 |  |
| 66 | variante | géoset 104, géoset 202, géoset 303 |  |
| 67 | variante | géoset 105, géoset 202, géoset 303 |  |
| 68 | variante | géoset 106, géoset 202, géoset 303 |  |
| 69 | variante | géoset 107, géoset 202, géoset 303 |  |
| 70 | variante | géoset 101, géoset 202, géoset 304 |  |
| 71 | variante | géoset 102, géoset 202, géoset 304 |  |
| 72 | variante | géoset 103, géoset 202, géoset 304 |  |
| 73 | variante | géoset 104, géoset 202, géoset 304 |  |
| 74 | variante | géoset 105, géoset 202, géoset 304 |  |
| 75 | variante | géoset 106, géoset 202, géoset 304 |  |
| 76 | variante | géoset 107, géoset 202, géoset 304 |  |
| 77 | variante | géoset 101, géoset 202, géoset 305 |  |
| 78 | variante | géoset 102, géoset 202, géoset 305 |  |
| 79 | variante | géoset 103, géoset 202, géoset 305 |  |
| 80 | variante | géoset 104, géoset 202, géoset 305 |  |
| 81 | variante | géoset 105, géoset 202, géoset 305 |  |
| 82 | variante | géoset 106, géoset 202, géoset 305 |  |
| 83 | variante | géoset 107, géoset 202, géoset 305 |  |
| 84 | variante | géoset 101, géoset 202, géoset 306 |  |
| 85 | variante | géoset 102, géoset 202, géoset 306 |  |
| 86 | variante | géoset 103, géoset 202, géoset 306 |  |
| 87 | variante | géoset 104, géoset 202, géoset 306 |  |
| 88 | variante | géoset 105, géoset 202, géoset 306 |  |
| 89 | variante | géoset 106, géoset 202, géoset 306 |  |
| 90 | variante | géoset 107, géoset 202, géoset 306 |  |
| 91 | variante | géoset 101, géoset 202, géoset 307 |  |
| 92 | variante | géoset 102, géoset 202, géoset 307 |  |
| 93 | variante | géoset 103, géoset 202, géoset 307 |  |
| 94 | variante | géoset 104, géoset 202, géoset 307 |  |
| 95 | variante | géoset 105, géoset 202, géoset 307 |  |
| 96 | variante | géoset 106, géoset 202, géoset 307 |  |
| 97 | variante | géoset 107, géoset 202, géoset 307 |  |
| 98 | variante | géoset 101, géoset 203, géoset 301 |  |
| 99 | variante | géoset 102, géoset 203, géoset 301 |  |
| 100 | variante | géoset 103, géoset 203, géoset 301 |  |
| 101 | variante | géoset 104, géoset 203, géoset 301 |  |
| 102 | variante | géoset 105, géoset 203, géoset 301 |  |
| 103 | variante | géoset 106, géoset 203, géoset 301 |  |
| 104 | variante | géoset 107, géoset 203, géoset 301 |  |
| 105 | variante | géoset 101, géoset 203, géoset 302 |  |
| 106 | variante | géoset 102, géoset 203, géoset 302 |  |
| 107 | variante | géoset 103, géoset 203, géoset 302 |  |
| 108 | variante | géoset 104, géoset 203, géoset 302 |  |
| 109 | variante | géoset 105, géoset 203, géoset 302 |  |
| 110 | variante | géoset 106, géoset 203, géoset 302 |  |
| 111 | variante | géoset 107, géoset 203, géoset 302 |  |
| 112 | variante | géoset 101, géoset 203, géoset 303 |  |
| 113 | variante | géoset 102, géoset 203, géoset 303 |  |
| 114 | variante | géoset 103, géoset 203, géoset 303 |  |
| 115 | variante | géoset 104, géoset 203, géoset 303 |  |
| 116 | variante | géoset 105, géoset 203, géoset 303 |  |
| 117 | variante | géoset 106, géoset 203, géoset 303 |  |
| 118 | variante | géoset 107, géoset 203, géoset 303 |  |
| 119 | variante | géoset 101, géoset 203, géoset 304 |  |
| 120 | variante | géoset 102, géoset 203, géoset 304 |  |
| 121 | variante | géoset 103, géoset 203, géoset 304 |  |
| 122 | variante | géoset 104, géoset 203, géoset 304 |  |
| 123 | variante | géoset 105, géoset 203, géoset 304 |  |
| 124 | variante | géoset 106, géoset 203, géoset 304 |  |
| 125 | variante | géoset 107, géoset 203, géoset 304 |  |
| 126 | variante | géoset 101, géoset 203, géoset 305 |  |
| 127 | variante | géoset 102, géoset 203, géoset 305 |  |
| 128 | variante | géoset 103, géoset 203, géoset 305 |  |
| 129 | variante | géoset 104, géoset 203, géoset 305 |  |
| 130 | variante | géoset 105, géoset 203, géoset 305 |  |
| 131 | variante | géoset 106, géoset 203, géoset 305 |  |
| 132 | variante | géoset 107, géoset 203, géoset 305 |  |
| 133 | variante | géoset 101, géoset 203, géoset 306 |  |
| 134 | variante | géoset 102, géoset 203, géoset 306 |  |
| 135 | variante | géoset 103, géoset 203, géoset 306 |  |
| 136 | variante | géoset 104, géoset 203, géoset 306 |  |
| 137 | variante | géoset 105, géoset 203, géoset 306 |  |
| 138 | variante | géoset 106, géoset 203, géoset 306 |  |
| 139 | variante | géoset 107, géoset 203, géoset 306 |  |
| 140 | variante | géoset 101, géoset 203, géoset 307 |  |
| 141 | variante | géoset 102, géoset 203, géoset 307 |  |
| 142 | variante | géoset 103, géoset 203, géoset 307 |  |
| 143 | variante | géoset 104, géoset 203, géoset 307 |  |
| 144 | variante | géoset 105, géoset 203, géoset 307 |  |
| 145 | variante | géoset 106, géoset 203, géoset 307 |  |
| 146 | variante | géoset 107, géoset 203, géoset 307 |  |
| 147 | variante | géoset 101, géoset 204, géoset 301 |  |
| 148 | variante | géoset 102, géoset 204, géoset 301 |  |
| 149 | variante | géoset 103, géoset 204, géoset 301 |  |
| 150 | variante | géoset 104, géoset 204, géoset 301 |  |
| 151 | variante | géoset 105, géoset 204, géoset 301 |  |
| 152 | variante | géoset 106, géoset 204, géoset 301 |  |
| 153 | variante | géoset 107, géoset 204, géoset 301 |  |
| 154 | variante | géoset 101, géoset 204, géoset 302 |  |
| 155 | variante | géoset 102, géoset 204, géoset 302 |  |
| 156 | variante | géoset 103, géoset 204, géoset 302 |  |
| 157 | variante | géoset 104, géoset 204, géoset 302 |  |
| 158 | variante | géoset 105, géoset 204, géoset 302 |  |
| 159 | variante | géoset 106, géoset 204, géoset 302 |  |
| 160 | variante | géoset 107, géoset 204, géoset 302 |  |
| 161 | variante | géoset 101, géoset 204, géoset 303 |  |
| 162 | variante | géoset 102, géoset 204, géoset 303 |  |
| 163 | variante | géoset 103, géoset 204, géoset 303 |  |
| 164 | variante | géoset 104, géoset 204, géoset 303 |  |
| 165 | variante | géoset 105, géoset 204, géoset 303 |  |
| 166 | variante | géoset 106, géoset 204, géoset 303 |  |
| 167 | variante | géoset 107, géoset 204, géoset 303 |  |
| 168 | variante | géoset 101, géoset 204, géoset 304 |  |
| 169 | variante | géoset 102, géoset 204, géoset 304 |  |
| 170 | variante | géoset 103, géoset 204, géoset 304 |  |
| 171 | variante | géoset 104, géoset 204, géoset 304 |  |
| 172 | variante | géoset 105, géoset 204, géoset 304 |  |
| 173 | variante | géoset 106, géoset 204, géoset 304 |  |
| 174 | variante | géoset 107, géoset 204, géoset 304 |  |
| 175 | variante | géoset 101, géoset 204, géoset 305 |  |
| 176 | variante | géoset 102, géoset 204, géoset 305 |  |
| 177 | variante | géoset 103, géoset 204, géoset 305 |  |
| 178 | variante | géoset 104, géoset 204, géoset 305 |  |
| 179 | variante | géoset 105, géoset 204, géoset 305 |  |
| 180 | variante | géoset 106, géoset 204, géoset 305 |  |
| 181 | variante | géoset 107, géoset 204, géoset 305 |  |
| 182 | variante | géoset 101, géoset 204, géoset 306 |  |
| 183 | variante | géoset 102, géoset 204, géoset 306 |  |
| 184 | variante | géoset 103, géoset 204, géoset 306 |  |
| 185 | variante | géoset 104, géoset 204, géoset 306 |  |
| 186 | variante | géoset 105, géoset 204, géoset 306 |  |
| 187 | variante | géoset 106, géoset 204, géoset 306 |  |
| 188 | variante | géoset 107, géoset 204, géoset 306 |  |
| 189 | variante | géoset 101, géoset 204, géoset 307 |  |
| 190 | variante | géoset 102, géoset 204, géoset 307 |  |
| 191 | variante | géoset 103, géoset 204, géoset 307 |  |
| 192 | variante | géoset 104, géoset 204, géoset 307 |  |
| 193 | variante | géoset 105, géoset 204, géoset 307 |  |
| 194 | variante | géoset 106, géoset 204, géoset 307 |  |
| 195 | variante | géoset 107, géoset 204, géoset 307 |  |
| 196 | variante | géoset 101, géoset 205, géoset 301 |  |
| 197 | variante | géoset 102, géoset 205, géoset 301 |  |
| 198 | variante | géoset 103, géoset 205, géoset 301 |  |
| 199 | variante | géoset 104, géoset 205, géoset 301 |  |
| 200 | variante | géoset 105, géoset 205, géoset 301 |  |
| 201 | variante | géoset 106, géoset 205, géoset 301 |  |
| 202 | variante | géoset 107, géoset 205, géoset 301 |  |
| 203 | variante | géoset 101, géoset 205, géoset 302 |  |
| 204 | variante | géoset 102, géoset 205, géoset 302 |  |
| 205 | variante | géoset 103, géoset 205, géoset 302 |  |
| 206 | variante | géoset 104, géoset 205, géoset 302 |  |
| 207 | variante | géoset 105, géoset 205, géoset 302 |  |
| 208 | variante | géoset 106, géoset 205, géoset 302 |  |
| 209 | variante | géoset 107, géoset 205, géoset 302 |  |
| 210 | variante | géoset 101, géoset 205, géoset 303 |  |
| 211 | variante | géoset 102, géoset 205, géoset 303 |  |
| 212 | variante | géoset 103, géoset 205, géoset 303 |  |
| 213 | variante | géoset 104, géoset 205, géoset 303 |  |
| 214 | variante | géoset 105, géoset 205, géoset 303 |  |
| 215 | variante | géoset 106, géoset 205, géoset 303 |  |
| 216 | variante | géoset 107, géoset 205, géoset 303 |  |
| 217 | variante | géoset 101, géoset 205, géoset 304 |  |
| 218 | variante | géoset 102, géoset 205, géoset 304 |  |
| 219 | variante | géoset 103, géoset 205, géoset 304 |  |
| 220 | variante | géoset 104, géoset 205, géoset 304 |  |
| 221 | variante | géoset 105, géoset 205, géoset 304 |  |
| 222 | variante | géoset 106, géoset 205, géoset 304 |  |
| 223 | variante | géoset 107, géoset 205, géoset 304 |  |
| 224 | variante | géoset 101, géoset 205, géoset 305 |  |
| 225 | variante | géoset 102, géoset 205, géoset 305 |  |
| 226 | variante | géoset 103, géoset 205, géoset 305 |  |
| 227 | variante | géoset 104, géoset 205, géoset 305 |  |
| 228 | variante | géoset 105, géoset 205, géoset 305 |  |
| 229 | variante | géoset 106, géoset 205, géoset 305 |  |
| 230 | variante | géoset 107, géoset 205, géoset 305 |  |
| 231 | variante | géoset 101, géoset 205, géoset 306 |  |
| 232 | variante | géoset 102, géoset 205, géoset 306 |  |
| 233 | variante | géoset 103, géoset 205, géoset 306 |  |
| 234 | variante | géoset 104, géoset 205, géoset 306 |  |
| 235 | variante | géoset 105, géoset 205, géoset 306 |  |
| 236 | variante | géoset 106, géoset 205, géoset 306 |  |
| 237 | variante | géoset 107, géoset 205, géoset 306 |  |
| 238 | variante | géoset 101, géoset 205, géoset 307 |  |
| 239 | variante | géoset 102, géoset 205, géoset 307 |  |
| 240 | variante | géoset 103, géoset 205, géoset 307 |  |
| 241 | variante | géoset 104, géoset 205, géoset 307 |  |
| 242 | variante | géoset 105, géoset 205, géoset 307 |  |
| 243 | variante | géoset 106, géoset 205, géoset 307 |  |
| 244 | variante | géoset 107, géoset 205, géoset 307 |  |

## Illidari Blood Elf (ID 20)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 112 / 112 | 112 / 112 |
| Visage (`face`) | 20 / 20 | 10 / 10 |
| Coiffure / cornes (`hair_style`) | 16 / 16 | 20 / 20 |
| Couleur de cheveux (`hair_color`) | 13 / 13 | 13 / 13 |
| Pilosité / traits du visage (`facial_style`) | 121 / 121 | 99 / 99 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Illidari Blood Elf - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | rouge (#a9644e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_00_HD.blp |  |
| 1 | rouge (#a46449) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_00_HD.blp |  |
| 2 | rouge (#a26447) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_00_HD.blp |  |
| 3 | rouge (#a36349) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_00_HD.blp |  |
| 4 | rouge (#a36448) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_00_HD.blp |  |
| 5 | rouge (#a5644a) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_00_HD.blp |  |
| 6 | rouge (#a46449) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_00_HD.blp |  |
| 7 | rouge (#b26c57) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_01_HD.blp |  |
| 8 | rouge (#a96752) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_01_HD.blp |  |
| 9 | rouge (#a5644f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_01_HD.blp |  |
| 10 | rouge (#a86651) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_01_HD.blp |  |
| 11 | rouge (#a76550) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_01_HD.blp |  |
| 12 | rouge (#ab6852) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_01_HD.blp |  |
| 13 | rouge (#aa6752) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_01_HD.blp |  |
| 14 | beige clair (#c99075) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_02_HD.blp |  |
| 15 | beige clair (#c08870) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_02_HD.blp |  |
| 16 | beige clair (#bd856d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_02_HD.blp |  |
| 17 | beige clair (#bf876e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_02_HD.blp |  |
| 18 | beige clair (#be866e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_02_HD.blp |  |
| 19 | beige clair (#c28970) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_02_HD.blp |  |
| 20 | beige clair (#c18970) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_02_HD.blp |  |
| 21 | rouge (#a25441) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_03_HD.blp |  |
| 22 | rouge (#9b523d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_03_HD.blp |  |
| 23 | rouge (#99513b) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_03_HD.blp |  |
| 24 | rouge (#9a523c) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_03_HD.blp |  |
| 25 | rouge (#9a523c) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_03_HD.blp |  |
| 26 | rouge (#9d533d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_03_HD.blp |  |
| 27 | rouge (#9c523d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_03_HD.blp |  |
| 28 | rouge (#b16852) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_04_HD.blp |  |
| 29 | rouge (#aa624d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_04_HD.blp |  |
| 30 | rouge (#a75f4b) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_04_HD.blp |  |
| 31 | rouge (#a9614c) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_04_HD.blp |  |
| 32 | rouge (#a9604c) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_04_HD.blp |  |
| 33 | rouge (#ac634e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_04_HD.blp |  |
| 34 | rouge (#aa624d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_04_HD.blp |  |
| 35 | orange (#a26c49) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_05_HD.blp |  |
| 36 | orange (#9a6544) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_05_HD.blp |  |
| 37 | orange (#966343) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_05_HD.blp |  |
| 38 | orange (#996444) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_05_HD.blp |  |
| 39 | orange (#986443) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_05_HD.blp |  |
| 40 | orange (#9b6645) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_05_HD.blp |  |
| 41 | orange (#9a6645) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_05_HD.blp |  |
| 42 | orange (#a96f51) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_06_HD.blp |  |
| 43 | orange (#a46e4c) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_06_HD.blp |  |
| 44 | orange (#a16d4a) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_06_HD.blp |  |
| 45 | orange (#a36d4b) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_06_HD.blp |  |
| 46 | orange (#a36e4b) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_06_HD.blp |  |
| 47 | orange (#a56e4d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_06_HD.blp |  |
| 48 | orange (#a46e4c) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_06_HD.blp |  |
| 49 | orange clair (#c38566) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_07_HD.blp |  |
| 50 | orange clair (#ba7f5f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_07_HD.blp |  |
| 51 | orange clair (#b67c5d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_07_HD.blp |  |
| 52 | orange clair (#b97d5f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_07_HD.blp |  |
| 53 | orange clair (#b87d5e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_07_HD.blp |  |
| 54 | orange clair (#bc8060) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_07_HD.blp |  |
| 55 | orange clair (#bb7f60) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_07_HD.blp |  |
| 56 | beige (#ae8666) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_08_HD.blp |  |
| 57 | beige (#a57e61) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_08_HD.blp |  |
| 58 | beige (#a17b5e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_08_HD.blp |  |
| 59 | beige (#a47d60) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_08_HD.blp |  |
| 60 | beige (#a37c5f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_08_HD.blp |  |
| 61 | beige (#a77f61) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_08_HD.blp |  |
| 62 | beige (#a57f61) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_08_HD.blp |  |
| 63 | orange (#9b6244) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_09_HD.blp |  |
| 64 | orange (#955f40) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_09_HD.blp |  |
| 65 | orange (#925e3e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_09_HD.blp |  |
| 66 | orange (#945e3f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_09_HD.blp |  |
| 67 | orange (#945e3f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_09_HD.blp |  |
| 68 | orange (#966041) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_09_HD.blp |  |
| 69 | orange (#955f40) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_09_HD.blp |  |
| 70 | rouge (#875043) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_13_HD.blp |  |
| 71 | rouge (#814a3f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_13_HD.blp |  |
| 72 | rouge (#7e483d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_13_HD.blp |  |
| 73 | rouge (#804a3e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_13_HD.blp |  |
| 74 | rouge (#80493d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_13_HD.blp |  |
| 75 | rouge (#824b3f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_13_HD.blp |  |
| 76 | rouge (#814b3f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_13_HD.blp |  |
| 77 | brun (#683537) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_14_HD.blp |  |
| 78 | brun (#623134) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_14_HD.blp |  |
| 79 | brun (#5f3033) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_14_HD.blp |  |
| 80 | brun (#613134) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_14_HD.blp |  |
| 81 | brun (#603033) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_14_HD.blp |  |
| 82 | brun (#633135) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_14_HD.blp |  |
| 83 | brun (#623134) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_14_HD.blp |  |
| 84 | brun (#6b4744) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_15_HD.blp |  |
| 85 | brun (#6a4840) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_15_HD.blp |  |
| 86 | brun (#68483e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_15_HD.blp |  |
| 87 | brun (#69473f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_15_HD.blp |  |
| 88 | brun (#6a493f) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_15_HD.blp |  |
| 89 | brun (#6a4840) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_15_HD.blp |  |
| 90 | brun (#6a4840) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_15_HD.blp |  |
| 91 | brun (#60322b) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_16_HD.blp |  |
| 92 | brun (#5b3027) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_16_HD.blp |  |
| 93 | brun (#592f26) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_16_HD.blp |  |
| 94 | brun (#5a2f27) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_16_HD.blp |  |
| 95 | brun (#5a2f27) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_16_HD.blp |  |
| 96 | brun (#5c3028) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_16_HD.blp |  |
| 97 | brun (#5c3028) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_16_HD.blp |  |
| 98 | brun (#421f1e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_17_HD.blp |  |
| 99 | brun (#401d1e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_17_HD.blp |  |
| 100 | violet foncé (#3e1c1d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_17_HD.blp |  |
| 101 | brun foncé (#3f1d1d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_17_HD.blp |  |
| 102 | brun foncé (#3e1c1d) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_17_HD.blp |  |
| 103 | brun (#401d1e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_17_HD.blp |  |
| 104 | brun (#401d1e) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_17_HD.blp |  |
| 105 | brun (#4d2e27) | Character/BloodElf_Dh/Male/BloodElfMaleSkin00_18_HD.blp |  |
| 106 | brun (#4c2f25) | Character/BloodElf_Dh/Male/BloodElfMaleSkin01_18_HD.blp |  |
| 107 | brun (#4b2f24) | Character/BloodElf_Dh/Male/BloodElfMaleSkin02_18_HD.blp |  |
| 108 | brun (#4b2e24) | Character/BloodElf_Dh/Male/BloodElfMaleSkin03_18_HD.blp |  |
| 109 | brun (#4b2e24) | Character/BloodElf_Dh/Male/BloodElfMaleSkin04_18_HD.blp |  |
| 110 | brun (#4c2f25) | Character/BloodElf_Dh/Male/BloodElfMaleSkin05_18_HD.blp |  |
| 111 | brun (#4c2f25) | Character/BloodElf_Dh/Male/BloodElfMaleSkin06_18_HD.blp |  |

### Illidari Blood Elf - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange clair (#c28165) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_00_HD.blp |  |
| 1 | orange clair (#b87e61) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_00_HD.blp |  |
| 2 | orange clair (#b97f61) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_00_HD.blp |  |
| 3 | orange clair (#be8063) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_00_HD.blp |  |
| 4 | orange clair (#b57e5f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_00_HD.blp |  |
| 5 | orange clair (#bd8063) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_00_HD.blp |  |
| 6 | orange clair (#bb7f62) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_00_HD.blp |  |
| 7 | orange clair (#ce9172) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_01_HD.blp |  |
| 8 | orange clair (#c0896c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_01_HD.blp |  |
| 9 | orange clair (#c18a6c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_01_HD.blp |  |
| 10 | orange clair (#c88d6f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_01_HD.blp |  |
| 11 | orange clair (#bd876a) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_01_HD.blp |  |
| 12 | orange clair (#c78d6f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_01_HD.blp |  |
| 13 | orange clair (#c58b6e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_01_HD.blp |  |
| 14 | orange clair (#d9a083) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_02_HD.blp |  |
| 15 | orange clair (#cd947f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_02_HD.blp |  |
| 16 | orange clair (#ce9580) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_02_HD.blp |  |
| 17 | orange clair (#d49b82) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_02_HD.blp |  |
| 18 | orange clair (#ca927f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_02_HD.blp |  |
| 19 | orange clair (#d39981) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_02_HD.blp |  |
| 20 | orange clair (#d19881) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_02_HD.blp |  |
| 21 | rouge clair (#b4694e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_03_HD.blp |  |
| 22 | rouge (#a8664c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_03_HD.blp |  |
| 23 | rouge (#a9664c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_03_HD.blp |  |
| 24 | rouge (#af684d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_03_HD.blp |  |
| 25 | rouge (#a5654c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_03_HD.blp |  |
| 26 | rouge (#ad674d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_03_HD.blp |  |
| 27 | rouge (#ab674d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_03_HD.blp |  |
| 28 | orange clair (#c68769) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_04_HD.blp |  |
| 29 | orange clair (#bc7f64) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_04_HD.blp |  |
| 30 | orange clair (#bd7f64) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_04_HD.blp |  |
| 31 | orange clair (#c28367) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_04_HD.blp |  |
| 32 | orange clair (#b97d63) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_04_HD.blp |  |
| 33 | orange clair (#c18266) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_04_HD.blp |  |
| 34 | orange clair (#bf8165) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_04_HD.blp |  |
| 35 | orange clair (#b98763) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_05_HD.blp |  |
| 36 | orange (#ad7f5f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_05_HD.blp |  |
| 37 | orange (#ae8060) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_05_HD.blp |  |
| 38 | orange clair (#b48462) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_05_HD.blp |  |
| 39 | orange (#ab7d5e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_05_HD.blp |  |
| 40 | orange clair (#b38361) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_05_HD.blp |  |
| 41 | orange (#b18160) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_05_HD.blp |  |
| 42 | orange clair (#c38c69) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_06_HD.blp |  |
| 43 | orange clair (#b88864) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_06_HD.blp |  |
| 44 | orange clair (#b98864) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_06_HD.blp |  |
| 45 | orange clair (#be8a67) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_06_HD.blp |  |
| 46 | orange clair (#b58763) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_06_HD.blp |  |
| 47 | orange clair (#bd8a66) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_06_HD.blp |  |
| 48 | orange clair (#bb8966) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_06_HD.blp |  |
| 49 | orange clair (#c88f6d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_07_HD.blp |  |
| 50 | orange clair (#ba8767) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_07_HD.blp |  |
| 51 | orange clair (#bb8868) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_07_HD.blp |  |
| 52 | orange clair (#c28c6a) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_07_HD.blp |  |
| 53 | orange clair (#b78666) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_07_HD.blp |  |
| 54 | orange clair (#c08b6a) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_07_HD.blp |  |
| 55 | orange clair (#be8a69) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_07_HD.blp |  |
| 56 | orange clair (#caa07e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_08_HD.blp |  |
| 57 | orange clair (#bf957b) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_08_HD.blp |  |
| 58 | orange clair (#c0967c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_08_HD.blp |  |
| 59 | orange clair (#c59b7d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_08_HD.blp |  |
| 60 | orange clair (#bc937b) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_08_HD.blp |  |
| 61 | orange clair (#c49a7d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_08_HD.blp |  |
| 62 | orange clair (#c2997c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_08_HD.blp |  |
| 63 | orange (#ab734e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_09_HD.blp |  |
| 64 | orange (#a06f4c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_09_HD.blp |  |
| 65 | orange (#a06f4c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_09_HD.blp |  |
| 66 | orange (#a6714d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_09_HD.blp |  |
| 67 | orange (#9d6e4b) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_09_HD.blp |  |
| 68 | orange (#a5714d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_09_HD.blp |  |
| 69 | orange (#a3704d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_09_HD.blp |  |
| 70 | orange (#7f4a41) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_13_HD.blp |  |
| 71 | orange (#76423c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_13_HD.blp |  |
| 72 | orange (#77433d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_13_HD.blp |  |
| 73 | orange (#7b463f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_13_HD.blp |  |
| 74 | orange (#75413b) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_13_HD.blp |  |
| 75 | orange (#7b453e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_13_HD.blp |  |
| 76 | orange (#79443e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_13_HD.blp |  |
| 77 | brun (#603032) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_14_HD.blp |  |
| 78 | brun (#582c2f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_14_HD.blp |  |
| 79 | brun (#582c2f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_14_HD.blp |  |
| 80 | brun (#5d2f31) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_14_HD.blp |  |
| 81 | brun (#562b2e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_14_HD.blp |  |
| 82 | brun (#5b2e30) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_14_HD.blp |  |
| 83 | brun (#5a2d30) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_14_HD.blp |  |
| 84 | brun (#5f3c3b) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_15_HD.blp |  |
| 85 | brun (#593c36) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_15_HD.blp |  |
| 86 | brun (#593c37) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_15_HD.blp |  |
| 87 | brun (#5c3c39) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_15_HD.blp |  |
| 88 | brun (#583c36) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_15_HD.blp |  |
| 89 | brun (#5c3c38) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_15_HD.blp |  |
| 90 | brun (#5b3c37) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_15_HD.blp |  |
| 91 | brun (#4d2928) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_16_HD.blp |  |
| 92 | brun (#462725) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_16_HD.blp |  |
| 93 | brun (#462725) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_16_HD.blp |  |
| 94 | brun (#4a2827) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_16_HD.blp |  |
| 95 | brun (#442624) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_16_HD.blp |  |
| 96 | brun (#492726) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_16_HD.blp |  |
| 97 | brun (#472725) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_16_HD.blp |  |
| 98 | rouge (#4a1d28) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_17_HD.blp |  |
| 99 | rouge (#461b2c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_17_HD.blp |  |
| 100 | rouge (#461b2b) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_17_HD.blp |  |
| 101 | rouge (#481c2a) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_17_HD.blp |  |
| 102 | rouge (#451a2c) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_17_HD.blp |  |
| 103 | rouge (#481c2a) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_17_HD.blp |  |
| 104 | rouge (#471b2b) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_17_HD.blp |  |
| 105 | rose (#45282f) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin00_18_HD.blp |  |
| 106 | rose (#3f282d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin01_18_HD.blp |  |
| 107 | rose (#3f282d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin02_18_HD.blp |  |
| 108 | rose (#42282e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin03_18_HD.blp |  |
| 109 | rose (#3d272d) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin04_18_HD.blp |  |
| 110 | rose (#42282e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin05_18_HD.blp |  |
| 111 | rose (#40282e) | Character/BloodElf_Dh/Female/BloodElfFemaleSkin06_18_HD.blp |  |

### Illidari Blood Elf - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower00_00_HD.blp |  |
| 1 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower01_00_HD.blp |  |
| 2 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower02_00_HD.blp |  |
| 3 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower03_00_HD.blp |  |
| 4 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower04_00_HD.blp |  |
| 5 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower05_00_HD.blp |  |
| 6 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower06_00_HD.blp |  |
| 7 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower07_00_HD.blp |  |
| 8 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower08_00_HD.blp |  |
| 9 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower09_00_HD.blp |  |
| 10 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower10_00_HD.blp |  |
| 11 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower11_00_HD.blp |  |
| 12 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower12_00_HD.blp |  |
| 13 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower13_00_HD.blp |  |
| 14 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower14_00_HD.blp |  |
| 15 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower15_00_HD.blp |  |
| 16 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower16_00_HD.blp |  |
| 17 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower17_00_HD.blp |  |
| 18 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower18_00_HD.blp |  |
| 19 | visage | Character/BloodElf_Dh/Male/BloodElfMaleFaceLower19_00_HD.blp |  |

### Illidari Blood Elf - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower00_00_HD.blp |  |
| 1 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower01_00_HD.blp |  |
| 2 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower02_00_HD.blp |  |
| 3 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower03_00_HD.blp |  |
| 4 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower04_00_HD.blp |  |
| 5 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower05_00_HD.blp |  |
| 6 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower06_00_HD.blp |  |
| 7 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower07_00_HD.blp |  |
| 8 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower08_00_HD.blp |  |
| 9 | visage | Character/BloodElf_Dh/Female/BloodElfFemaleFaceLower09_00_HD.blp |  |

### Illidari Blood Elf - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | variante | géoset 010 |  |
| 9 | variante | géoset 011 |  |
| 10 | variante | géoset 012 |  |
| 11 | variante | géoset 013 |  |
| 12 | variante | géoset 014 |  |
| 13 | variante | géoset 015 |  |
| 14 | variante | géoset 016 |  |
| 15 | variante | géoset 017 |  |

### Illidari Blood Elf - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | variante | géoset 010 |  |
| 9 | variante | géoset 011 |  |
| 10 | variante | géoset 012 |  |
| 11 | variante | géoset 013 |  |
| 12 | variante | géoset 014 |  |
| 13 | variante | géoset 015 |  |
| 14 | variante | géoset 016 |  |
| 15 | variante | géoset 017 |  |
| 16 | variante | géoset 018 |  |
| 17 | variante | géoset 019 |  |
| 18 | variante | géoset 020 |  |
| 19 | variante | géoset 021 |  |

### Illidari Blood Elf - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#a87a40) | Character/BloodElf_Dh/Hair00_00_HD.blp |  |
| 1 | beige (#8a755e) | Character/BloodElf_Dh/Hair00_01_HD.blp |  |
| 2 | olive (#5c211c) | Character/BloodElf_Dh/Hair00_02_HD.blp |  |
| 3 | orange (#512715) | Character/BloodElf_Dh/Hair00_03_HD.blp |  |
| 4 | orange (#61331c) | Character/BloodElf_Dh/Hair00_04_HD.blp |  |
| 5 | orange (#9a7a5c) | Character/BloodElf_Dh/Hair00_05_HD.blp |  |
| 6 | rouge (#7a3421) | Character/BloodElf_Dh/Hair00_06_HD.blp |  |
| 7 | orange (#8d6633) | Character/BloodElf_Dh/Hair00_07_HD.blp |  |
| 8 | bleu (#392f39) | Character/BloodElf_Dh/Hair00_08_HD.blp |  |
| 9 | orange (#924829) | Character/BloodElf_Dh/Hair00_09_HD.blp |  |
| 10 | bleu (#4a506d) | Character/BloodElf_Dh/Hair00_10_HD.blp |  |
| 11 | jaune (#797271) | Character/BloodElf_Dh/Hair00_11_HD.blp |  |
| 12 | turquoise (#587377) | Character/BloodElf_Dh/Hair00_12_HD.blp |  |

### Illidari Blood Elf - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#a87a40) | Character/BloodElf_Dh/Hair00_00_HD.blp |  |
| 1 | beige (#8a755e) | Character/BloodElf_Dh/Hair00_01_HD.blp |  |
| 2 | olive (#5c211c) | Character/BloodElf_Dh/Hair00_02_HD.blp |  |
| 3 | orange (#512715) | Character/BloodElf_Dh/Hair00_03_HD.blp |  |
| 4 | orange (#61331c) | Character/BloodElf_Dh/Hair00_04_HD.blp |  |
| 5 | orange (#9a7a5c) | Character/BloodElf_Dh/Hair00_05_HD.blp |  |
| 6 | rouge (#7a3421) | Character/BloodElf_Dh/Hair00_06_HD.blp |  |
| 7 | orange (#8d6633) | Character/BloodElf_Dh/Hair00_07_HD.blp |  |
| 8 | bleu (#392f39) | Character/BloodElf_Dh/Hair00_08_HD.blp |  |
| 9 | orange (#924829) | Character/BloodElf_Dh/Hair00_09_HD.blp |  |
| 10 | bleu (#4a506d) | Character/BloodElf_Dh/Hair00_10_HD.blp |  |
| 11 | jaune (#797271) | Character/BloodElf_Dh/Hair00_11_HD.blp |  |
| 12 | turquoise (#587377) | Character/BloodElf_Dh/Hair00_12_HD.blp |  |

### Illidari Blood Elf - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 202, géoset 303 |  |
| 2 | variante | géoset 203, géoset 305 |  |
| 3 | variante | géoset 204, géoset 304 |  |
| 4 | variante | géoset 205, géoset 307 |  |
| 5 | variante | géoset 206, géoset 308 |  |
| 6 | variante | géoset 207, géoset 306 |  |
| 7 | variante | géoset 208, géoset 302 |  |
| 8 | variante | géoset 209, géoset 311 |  |
| 9 | variante | géoset 210, géoset 310 |  |
| 10 | variante | géoset 211, géoset 309 |  |
| 11 | variante | géoset 102 |  |
| 12 | variante | géoset 102, géoset 202, géoset 303 |  |
| 13 | variante | géoset 102, géoset 203, géoset 305 |  |
| 14 | variante | géoset 102, géoset 204, géoset 304 |  |
| 15 | variante | géoset 102, géoset 205, géoset 307 |  |
| 16 | variante | géoset 102, géoset 206, géoset 308 |  |
| 17 | variante | géoset 102, géoset 207, géoset 306 |  |
| 18 | variante | géoset 102, géoset 208, géoset 302 |  |
| 19 | variante | géoset 102, géoset 209, géoset 311 |  |
| 20 | variante | géoset 102, géoset 210, géoset 310 |  |
| 21 | variante | géoset 102, géoset 211, géoset 309 |  |
| 22 | variante | géoset 103 |  |
| 23 | variante | géoset 103, géoset 202, géoset 303 |  |
| 24 | variante | géoset 103, géoset 203, géoset 305 |  |
| 25 | variante | géoset 103, géoset 204, géoset 304 |  |
| 26 | variante | géoset 103, géoset 205, géoset 307 |  |
| 27 | variante | géoset 103, géoset 206, géoset 308 |  |
| 28 | variante | géoset 103, géoset 207, géoset 306 |  |
| 29 | variante | géoset 103, géoset 208, géoset 302 |  |
| 30 | variante | géoset 103, géoset 209, géoset 311 |  |
| 31 | variante | géoset 103, géoset 210, géoset 310 |  |
| 32 | variante | géoset 103, géoset 211, géoset 309 |  |
| 33 | variante | géoset 104 |  |
| 34 | variante | géoset 104, géoset 202, géoset 303 |  |
| 35 | variante | géoset 104, géoset 203, géoset 305 |  |
| 36 | variante | géoset 104, géoset 204, géoset 304 |  |
| 37 | variante | géoset 104, géoset 205, géoset 307 |  |
| 38 | variante | géoset 104, géoset 206, géoset 308 |  |
| 39 | variante | géoset 104, géoset 207, géoset 306 |  |
| 40 | variante | géoset 104, géoset 208, géoset 302 |  |
| 41 | variante | géoset 104, géoset 209, géoset 311 |  |
| 42 | variante | géoset 104, géoset 210, géoset 310 |  |
| 43 | variante | géoset 104, géoset 211, géoset 309 |  |
| 44 | variante | géoset 105 |  |
| 45 | variante | géoset 105, géoset 202, géoset 303 |  |
| 46 | variante | géoset 105, géoset 203, géoset 305 |  |
| 47 | variante | géoset 105, géoset 204, géoset 304 |  |
| 48 | variante | géoset 105, géoset 205, géoset 307 |  |
| 49 | variante | géoset 105, géoset 206, géoset 308 |  |
| 50 | variante | géoset 105, géoset 207, géoset 306 |  |
| 51 | variante | géoset 105, géoset 208, géoset 302 |  |
| 52 | variante | géoset 105, géoset 209, géoset 311 |  |
| 53 | variante | géoset 105, géoset 210, géoset 310 |  |
| 54 | variante | géoset 105, géoset 211, géoset 309 |  |
| 55 | variante | géoset 106 |  |
| 56 | variante | géoset 106, géoset 202, géoset 303 |  |
| 57 | variante | géoset 106, géoset 203, géoset 305 |  |
| 58 | variante | géoset 106, géoset 204, géoset 304 |  |
| 59 | variante | géoset 106, géoset 205, géoset 307 |  |
| 60 | variante | géoset 106, géoset 206, géoset 308 |  |
| 61 | variante | géoset 106, géoset 207, géoset 306 |  |
| 62 | variante | géoset 106, géoset 208, géoset 302 |  |
| 63 | variante | géoset 106, géoset 209, géoset 311 |  |
| 64 | variante | géoset 106, géoset 210, géoset 310 |  |
| 65 | variante | géoset 106, géoset 211, géoset 309 |  |
| 66 | variante | géoset 107 |  |
| 67 | variante | géoset 107, géoset 202, géoset 303 |  |
| 68 | variante | géoset 107, géoset 203, géoset 305 |  |
| 69 | variante | géoset 107, géoset 204, géoset 304 |  |
| 70 | variante | géoset 107, géoset 205, géoset 307 |  |
| 71 | variante | géoset 107, géoset 206, géoset 308 |  |
| 72 | variante | géoset 107, géoset 207, géoset 306 |  |
| 73 | variante | géoset 107, géoset 208, géoset 302 |  |
| 74 | variante | géoset 107, géoset 209, géoset 311 |  |
| 75 | variante | géoset 107, géoset 210, géoset 310 |  |
| 76 | variante | géoset 107, géoset 211, géoset 309 |  |
| 77 | variante | géoset 108 |  |
| 78 | variante | géoset 108, géoset 202, géoset 303 |  |
| 79 | variante | géoset 108, géoset 203, géoset 305 |  |
| 80 | variante | géoset 108, géoset 204, géoset 304 |  |
| 81 | variante | géoset 108, géoset 205, géoset 307 |  |
| 82 | variante | géoset 108, géoset 206, géoset 308 |  |
| 83 | variante | géoset 108, géoset 207, géoset 306 |  |
| 84 | variante | géoset 108, géoset 208, géoset 302 |  |
| 85 | variante | géoset 108, géoset 209, géoset 311 |  |
| 86 | variante | géoset 108, géoset 210, géoset 310 |  |
| 87 | variante | géoset 108, géoset 211, géoset 309 |  |
| 88 | variante | géoset 109 |  |
| 89 | variante | géoset 109, géoset 202, géoset 303 |  |
| 90 | variante | géoset 109, géoset 203, géoset 305 |  |
| 91 | variante | géoset 109, géoset 204, géoset 304 |  |
| 92 | variante | géoset 109, géoset 205, géoset 307 |  |
| 93 | variante | géoset 109, géoset 206, géoset 308 |  |
| 94 | variante | géoset 109, géoset 207, géoset 306 |  |
| 95 | variante | géoset 109, géoset 208, géoset 302 |  |
| 96 | variante | géoset 109, géoset 209, géoset 311 |  |
| 97 | variante | géoset 109, géoset 210, géoset 310 |  |
| 98 | variante | géoset 109, géoset 211, géoset 309 |  |
| 99 | variante | géoset 110 |  |
| 100 | variante | géoset 110, géoset 202, géoset 303 |  |
| 101 | variante | géoset 110, géoset 203, géoset 305 |  |
| 102 | variante | géoset 110, géoset 204, géoset 304 |  |
| 103 | variante | géoset 110, géoset 205, géoset 307 |  |
| 104 | variante | géoset 110, géoset 206, géoset 308 |  |
| 105 | variante | géoset 110, géoset 207, géoset 306 |  |
| 106 | variante | géoset 110, géoset 208, géoset 302 |  |
| 107 | variante | géoset 110, géoset 209, géoset 311 |  |
| 108 | variante | géoset 110, géoset 210, géoset 310 |  |
| 109 | variante | géoset 110, géoset 211, géoset 309 |  |
| 110 | variante | géoset 111 |  |
| 111 | variante | géoset 111, géoset 202 |  |
| 112 | variante | géoset 111, géoset 203 |  |
| 113 | variante | géoset 111, géoset 204 |  |
| 114 | variante | géoset 111, géoset 205 |  |
| 115 | variante | géoset 111, géoset 206 |  |
| 116 | variante | géoset 111, géoset 207 |  |
| 117 | variante | géoset 111, géoset 208 |  |
| 118 | variante | géoset 111, géoset 209 |  |
| 119 | variante | géoset 111, géoset 210 |  |
| 120 | variante | géoset 111, géoset 211 |  |

### Illidari Blood Elf - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 202 |  |
| 1 | variante | géoset 203, géoset 306 |  |
| 2 | variante | géoset 204, géoset 305 |  |
| 3 | variante | géoset 205, géoset 304 |  |
| 4 | variante | géoset 206, géoset 310 |  |
| 5 | variante | géoset 207, géoset 311 |  |
| 6 | variante | géoset 208, géoset 307 |  |
| 7 | variante | géoset 209, géoset 309 |  |
| 8 | variante | géoset 210, géoset 308 |  |
| 9 | variante | géoset 211, géoset 302 |  |
| 10 | variante | géoset 303 |  |
| 11 | variante | géoset 102, géoset 202 |  |
| 12 | variante | géoset 102, géoset 203, géoset 306 |  |
| 13 | variante | géoset 102, géoset 204, géoset 305 |  |
| 14 | variante | géoset 102, géoset 205, géoset 304 |  |
| 15 | variante | géoset 102, géoset 206, géoset 310 |  |
| 16 | variante | géoset 102, géoset 207, géoset 311 |  |
| 17 | variante | géoset 102, géoset 208, géoset 307 |  |
| 18 | variante | géoset 102, géoset 209, géoset 309 |  |
| 19 | variante | géoset 102, géoset 210, géoset 308 |  |
| 20 | variante | géoset 102, géoset 211, géoset 302 |  |
| 21 | variante | géoset 102, géoset 303 |  |
| 22 | variante | géoset 103, géoset 202 |  |
| 23 | variante | géoset 103, géoset 203, géoset 306 |  |
| 24 | variante | géoset 103, géoset 204, géoset 305 |  |
| 25 | variante | géoset 103, géoset 205, géoset 304 |  |
| 26 | variante | géoset 103, géoset 206, géoset 310 |  |
| 27 | variante | géoset 103, géoset 207, géoset 311 |  |
| 28 | variante | géoset 103, géoset 208, géoset 307 |  |
| 29 | variante | géoset 103, géoset 209, géoset 309 |  |
| 30 | variante | géoset 103, géoset 210, géoset 308 |  |
| 31 | variante | géoset 103, géoset 211, géoset 302 |  |
| 32 | variante | géoset 103, géoset 303 |  |
| 33 | variante | géoset 104, géoset 202 |  |
| 34 | variante | géoset 104, géoset 203, géoset 306 |  |
| 35 | variante | géoset 104, géoset 204, géoset 305 |  |
| 36 | variante | géoset 104, géoset 205, géoset 304 |  |
| 37 | variante | géoset 104, géoset 206, géoset 310 |  |
| 38 | variante | géoset 104, géoset 207, géoset 311 |  |
| 39 | variante | géoset 104, géoset 208, géoset 307 |  |
| 40 | variante | géoset 104, géoset 209, géoset 309 |  |
| 41 | variante | géoset 104, géoset 210, géoset 308 |  |
| 42 | variante | géoset 104, géoset 211, géoset 302 |  |
| 43 | variante | géoset 104, géoset 303 |  |
| 44 | variante | géoset 105, géoset 202 |  |
| 45 | variante | géoset 105, géoset 203, géoset 306 |  |
| 46 | variante | géoset 105, géoset 204, géoset 305 |  |
| 47 | variante | géoset 105, géoset 205, géoset 304 |  |
| 48 | variante | géoset 105, géoset 206, géoset 310 |  |
| 49 | variante | géoset 105, géoset 207, géoset 311 |  |
| 50 | variante | géoset 105, géoset 208, géoset 307 |  |
| 51 | variante | géoset 105, géoset 209, géoset 309 |  |
| 52 | variante | géoset 105, géoset 210, géoset 308 |  |
| 53 | variante | géoset 105, géoset 211, géoset 302 |  |
| 54 | variante | géoset 105, géoset 303 |  |
| 55 | variante | géoset 106, géoset 202 |  |
| 56 | variante | géoset 106, géoset 203, géoset 306 |  |
| 57 | variante | géoset 106, géoset 204, géoset 305 |  |
| 58 | variante | géoset 106, géoset 205, géoset 304 |  |
| 59 | variante | géoset 106, géoset 206, géoset 310 |  |
| 60 | variante | géoset 106, géoset 207, géoset 311 |  |
| 61 | variante | géoset 106, géoset 208, géoset 307 |  |
| 62 | variante | géoset 106, géoset 209, géoset 309 |  |
| 63 | variante | géoset 106, géoset 210, géoset 308 |  |
| 64 | variante | géoset 106, géoset 211, géoset 302 |  |
| 65 | variante | géoset 106, géoset 303 |  |
| 66 | variante | géoset 107, géoset 202 |  |
| 67 | variante | géoset 107, géoset 203, géoset 306 |  |
| 68 | variante | géoset 107, géoset 204, géoset 305 |  |
| 69 | variante | géoset 107, géoset 205, géoset 304 |  |
| 70 | variante | géoset 107, géoset 206, géoset 310 |  |
| 71 | variante | géoset 107, géoset 207, géoset 311 |  |
| 72 | variante | géoset 107, géoset 208, géoset 307 |  |
| 73 | variante | géoset 107, géoset 209, géoset 309 |  |
| 74 | variante | géoset 107, géoset 210, géoset 308 |  |
| 75 | variante | géoset 107, géoset 211, géoset 302 |  |
| 76 | variante | géoset 107, géoset 303 |  |
| 77 | variante | géoset 108, géoset 202 |  |
| 78 | variante | géoset 108, géoset 203, géoset 306 |  |
| 79 | variante | géoset 108, géoset 204, géoset 305 |  |
| 80 | variante | géoset 108, géoset 205, géoset 304 |  |
| 81 | variante | géoset 108, géoset 206, géoset 310 |  |
| 82 | variante | géoset 108, géoset 207, géoset 311 |  |
| 83 | variante | géoset 108, géoset 208, géoset 307 |  |
| 84 | variante | géoset 108, géoset 209, géoset 309 |  |
| 85 | variante | géoset 108, géoset 210, géoset 308 |  |
| 86 | variante | géoset 108, géoset 211, géoset 302 |  |
| 87 | variante | géoset 108, géoset 303 |  |
| 88 | variante | géoset 109, géoset 202 |  |
| 89 | variante | géoset 109, géoset 203, géoset 306 |  |
| 90 | variante | géoset 109, géoset 204, géoset 305 |  |
| 91 | variante | géoset 109, géoset 205, géoset 304 |  |
| 92 | variante | géoset 109, géoset 206, géoset 310 |  |
| 93 | variante | géoset 109, géoset 207, géoset 311 |  |
| 94 | variante | géoset 109, géoset 208, géoset 307 |  |
| 95 | variante | géoset 109, géoset 209, géoset 309 |  |
| 96 | variante | géoset 109, géoset 210, géoset 308 |  |
| 97 | variante | géoset 109, géoset 211, géoset 302 |  |
| 98 | variante | géoset 109, géoset 303 |  |

## Void Elf (ID 24)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 9 / 9 | 9 / 9 |
| Visage (`face`) | 8 / 8 | 8 / 8 |
| Coiffure / cornes (`hair_style`) | 13 / 13 | 11 / 11 |
| Couleur de cheveux (`hair_color`) | 72 / 72 | 72 / 72 |
| Pilosité / traits du visage (`facial_style`) | 24 / 24 | 15 / 15 |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Void Elf - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#7a77a2) | Character/VoidElf/Male/VoidElfMaleSkin00_00.blp |  |
| 1 | bleu (#757ba5) | Character/VoidElf/Male/VoidElfMaleSkin00_01.blp |  |
| 2 | violet (#7f7592) | Character/VoidElf/Male/VoidElfMaleSkin00_02.blp |  |
| 3 | bleu (#4c4b75) | Character/VoidElf/Male/VoidElfMaleSkin00_03.blp |  |
| 4 | violet (#4d425c) | Character/VoidElf/Male/VoidElfMaleSkin00_04.blp |  |
| 5 | bleu (#7c7999) | Character/VoidElf/Male/VoidElfMaleSkin00_05.blp |  |
| 6 | bleu (#7e8294) | Character/VoidElf/Male/VoidElfMaleSkin00_06.blp |  |
| 7 | bleu (#7f7f92) | Character/VoidElf/Male/VoidElfMaleSkin00_07.blp |  |
| 8 | bleu (#20135e) | Character/VoidElf/Male/VoidElfMaleSkin00_100.blp |  |

### Void Elf - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#7c78a6) | Character/VoidElf/Female/VoidElfFemaleSkin00_00.blp |  |
| 1 | bleu (#767eaa) | Character/VoidElf/Female/VoidElfFemaleSkin00_01.blp |  |
| 2 | violet (#817798) | Character/VoidElf/Female/VoidElfFemaleSkin00_02.blp |  |
| 3 | bleu (#54527f) | Character/VoidElf/Female/VoidElfFemaleSkin00_03.blp |  |
| 4 | violet (#5e5172) | Character/VoidElf/Female/VoidElfFemaleSkin00_04.blp |  |
| 5 | bleu (#7e7a9d) | Character/VoidElf/Female/VoidElfFemaleSkin00_05.blp |  |
| 6 | bleu (#7f8497) | Character/VoidElf/Female/VoidElfFemaleSkin00_06.blp |  |
| 7 | gris (#818094) | Character/VoidElf/Female/VoidElfFemaleSkin00_07.blp |  |
| 8 | bleu (#170c52) | Character/VoidElf/Female/VoidElfFemaleSkin00_100.blp |  |

### Void Elf - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/VoidElf/Male/VoidElfMaleFaceLower00_00.blp |  |
| 1 | visage | Character/VoidElf/Male/VoidElfMaleFaceLower01_00.blp |  |
| 2 | visage | Character/VoidElf/Male/VoidElfMaleFaceLower02_00.blp |  |
| 3 | visage | Character/VoidElf/Male/VoidElfMaleFaceLower03_00.blp |  |
| 4 | visage | Character/VoidElf/Male/VoidElfMaleFaceLower04_00.blp |  |
| 5 | visage | Character/VoidElf/Male/VoidElfMaleFaceLower05_00.blp |  |
| 6 | visage | Character/VoidElf/Male/VoidElfMaleFaceLower06_00.blp |  |
| 7 | visage | Character/VoidElf/Male/VoidElfMaleFaceLower07_00.blp |  |

### Void Elf - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | Character/VoidElf/Female/VoidElfFemaleFaceLower00_00.blp |  |
| 1 | visage | Character/VoidElf/Female/VoidElfFemaleFaceLower01_00.blp |  |
| 2 | visage | Character/VoidElf/Female/VoidElfFemaleFaceLower02_00.blp |  |
| 3 | visage | Character/VoidElf/Female/VoidElfFemaleFaceLower03_00.blp |  |
| 4 | visage | Character/VoidElf/Female/VoidElfFemaleFaceLower04_00.blp |  |
| 5 | visage | Character/VoidElf/Female/VoidElfFemaleFaceLower05_00.blp |  |
| 6 | visage | Character/VoidElf/Female/VoidElfFemaleFaceLower06_00.blp |  |
| 7 | visage | Character/VoidElf/Female/VoidElfFemaleFaceLower07_00.blp |  |

### Void Elf - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante, crâne visible | géoset 001 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |
| 11 | variante | géoset 012 |  |
| 12 | variante | géoset 013 |  |

### Void Elf - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante, crâne visible | géoset 001 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |
| 7 | variante | géoset 008 |  |
| 8 | variante | géoset 009 |  |
| 9 | variante | géoset 010 |  |
| 10 | variante | géoset 011 |  |

### Void Elf - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#485267) | character/voidelf/voidelfmalehair00_00.blp |  |
| 1 | bleu (#46516a) | character/voidelf/voidelfmalehair00_01.blp |  |
| 2 | bleu (#474e67) | character/voidelf/voidelfmalehair00_02.blp |  |
| 3 | bleu (#465266) | character/voidelf/voidelfmalehair00_03.blp |  |
| 4 | bleu (#4c576c) | character/voidelf/voidelfmalehair00_04.blp |  |
| 5 | bleu (#4b516c) | character/voidelf/voidelfmalehair00_05.blp |  |
| 6 | bleu (#494f63) | character/voidelf/voidelfmalehair00_06.blp |  |
| 7 | bleu (#4e596c) | character/voidelf/voidelfmalehair00_07.blp |  |
| 8 | bleu (#454f6a) | character/voidelf/voidelfmalehair00_08.blp |  |
| 9 | bleu (#505a5f) | character/voidelf/voidelfmalehair01_00.blp |  |
| 10 | bleu (#4e5962) | character/voidelf/voidelfmalehair01_01.blp |  |
| 11 | bleu (#4f565f) | character/voidelf/voidelfmalehair01_02.blp |  |
| 12 | bleu (#4d595e) | character/voidelf/voidelfmalehair01_03.blp |  |
| 13 | bleu (#545e64) | character/voidelf/voidelfmalehair01_04.blp |  |
| 14 | bleu (#525964) | character/voidelf/voidelfmalehair01_05.blp |  |
| 15 | bleu (#51575b) | character/voidelf/voidelfmalehair01_06.blp |  |
| 16 | bleu (#556164) | character/voidelf/voidelfmalehair01_07.blp |  |
| 17 | bleu (#4d5762) | character/voidelf/voidelfmalehair01_08.blp |  |
| 18 | bleu (#5d5258) | character/voidelf/voidelfmalehair02_00.blp |  |
| 19 | bleu (#5b505b) | character/voidelf/voidelfmalehair02_01.blp |  |
| 20 | violet (#5c4d58) | character/voidelf/voidelfmalehair02_02.blp |  |
| 21 | bleu (#5b5157) | character/voidelf/voidelfmalehair02_03.blp |  |
| 22 | violet (#61565d) | character/voidelf/voidelfmalehair02_04.blp |  |
| 23 | violet (#5f505d) | character/voidelf/voidelfmalehair02_05.blp |  |
| 24 | violet (#5e4e54) | character/voidelf/voidelfmalehair02_06.blp |  |
| 25 | bleu (#62585d) | character/voidelf/voidelfmalehair02_07.blp |  |
| 26 | bleu (#5a4e5b) | character/voidelf/voidelfmalehair02_08.blp |  |
| 27 | violet (#545067) | character/voidelf/voidelfmalehair03_00.blp |  |
| 28 | bleu (#524e6a) | character/voidelf/voidelfmalehair03_01.blp |  |
| 29 | violet (#524c67) | character/voidelf/voidelfmalehair03_02.blp |  |
| 30 | bleu (#514f66) | character/voidelf/voidelfmalehair03_03.blp |  |
| 31 | violet (#58546c) | character/voidelf/voidelfmalehair03_04.blp |  |
| 32 | violet (#564f6c) | character/voidelf/voidelfmalehair03_05.blp |  |
| 33 | violet (#554c63) | character/voidelf/voidelfmalehair03_06.blp |  |
| 34 | bleu (#59566c) | character/voidelf/voidelfmalehair03_07.blp |  |
| 35 | bleu (#504d6a) | character/voidelf/voidelfmalehair03_08.blp |  |
| 36 | turquoise (#58535d) | character/voidelf/voidelfmalehair04_00.blp |  |
| 37 | turquoise (#565260) | character/voidelf/voidelfmalehair04_01.blp |  |
| 38 | turquoise (#564f5d) | character/voidelf/voidelfmalehair04_02.blp |  |
| 39 | turquoise (#55535c) | character/voidelf/voidelfmalehair04_03.blp |  |
| 40 | bleu (#5c5862) | character/voidelf/voidelfmalehair04_04.blp |  |
| 41 | bleu (#5a5262) | character/voidelf/voidelfmalehair04_05.blp |  |
| 42 | turquoise (#595059) | character/voidelf/voidelfmalehair04_06.blp |  |
| 43 | turquoise (#5d5a62) | character/voidelf/voidelfmalehair04_07.blp |  |
| 44 | turquoise (#545060) | character/voidelf/voidelfmalehair04_08.blp |  |
| 45 | bleu (#465368) | character/voidelf/voidelfmalehair05_00.blp |  |
| 46 | bleu (#44516b) | character/voidelf/voidelfmalehair05_01.blp |  |
| 47 | bleu (#454f68) | character/voidelf/voidelfmalehair05_02.blp |  |
| 48 | bleu (#435267) | character/voidelf/voidelfmalehair05_03.blp |  |
| 49 | bleu (#4a576d) | character/voidelf/voidelfmalehair05_04.blp |  |
| 50 | bleu (#48526d) | character/voidelf/voidelfmalehair05_05.blp |  |
| 51 | bleu (#474f65) | character/voidelf/voidelfmalehair05_06.blp |  |
| 52 | bleu (#4b596d) | character/voidelf/voidelfmalehair05_07.blp |  |
| 53 | bleu (#434f6b) | character/voidelf/voidelfmalehair05_08.blp |  |
| 54 | turquoise (#485b56) | character/voidelf/voidelfmalehair06_00.blp |  |
| 55 | turquoise (#465a58) | character/voidelf/voidelfmalehair06_01.blp |  |
| 56 | turquoise (#475755) | character/voidelf/voidelfmalehair06_02.blp |  |
| 57 | turquoise (#455a54) | character/voidelf/voidelfmalehair06_03.blp |  |
| 58 | turquoise (#4c605a) | character/voidelf/voidelfmalehair06_04.blp |  |
| 59 | turquoise (#4a5a5a) | character/voidelf/voidelfmalehair06_05.blp |  |
| 60 | turquoise (#495852) | character/voidelf/voidelfmalehair06_06.blp |  |
| 61 | turquoise (#4d625b) | character/voidelf/voidelfmalehair06_07.blp |  |
| 62 | turquoise (#455858) | character/voidelf/voidelfmalehair06_08.blp |  |
| 63 | bleu (#5e5456) | character/voidelf/voidelfmalehair07_00.blp |  |
| 64 | bleu (#5c5358) | character/voidelf/voidelfmalehair07_01.blp |  |
| 65 | violet (#5d5056) | character/voidelf/voidelfmalehair07_02.blp |  |
| 66 | bleu (#5b5355) | character/voidelf/voidelfmalehair07_03.blp |  |
| 67 | violet (#62595a) | character/voidelf/voidelfmalehair07_04.blp |  |
| 68 | violet (#60535a) | character/voidelf/voidelfmalehair07_05.blp |  |
| 69 | violet (#5f5152) | character/voidelf/voidelfmalehair07_06.blp |  |
| 70 | bleu (#635b5b) | character/voidelf/voidelfmalehair07_07.blp |  |
| 71 | bleu (#5b5158) | character/voidelf/voidelfmalehair07_08.blp |  |

### Void Elf - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | bleu (#485267) | character/voidelf/voidelfmalehair00_00.blp |  |
| 1 | bleu (#46516a) | character/voidelf/voidelfmalehair00_01.blp |  |
| 2 | bleu (#474e67) | character/voidelf/voidelfmalehair00_02.blp |  |
| 3 | bleu (#465266) | character/voidelf/voidelfmalehair00_03.blp |  |
| 4 | bleu (#4c576c) | character/voidelf/voidelfmalehair00_04.blp |  |
| 5 | bleu (#4b516c) | character/voidelf/voidelfmalehair00_05.blp |  |
| 6 | bleu (#494f63) | character/voidelf/voidelfmalehair00_06.blp |  |
| 7 | bleu (#4e596c) | character/voidelf/voidelfmalehair00_07.blp |  |
| 8 | bleu (#454f6a) | character/voidelf/voidelfmalehair00_08.blp |  |
| 9 | bleu (#505a5f) | character/voidelf/voidelfmalehair01_00.blp |  |
| 10 | bleu (#4e5962) | character/voidelf/voidelfmalehair01_01.blp |  |
| 11 | bleu (#4f565f) | character/voidelf/voidelfmalehair01_02.blp |  |
| 12 | bleu (#4d595e) | character/voidelf/voidelfmalehair01_03.blp |  |
| 13 | bleu (#545e64) | character/voidelf/voidelfmalehair01_04.blp |  |
| 14 | bleu (#525964) | character/voidelf/voidelfmalehair01_05.blp |  |
| 15 | bleu (#51575b) | character/voidelf/voidelfmalehair01_06.blp |  |
| 16 | bleu (#556164) | character/voidelf/voidelfmalehair01_07.blp |  |
| 17 | bleu (#4d5762) | character/voidelf/voidelfmalehair01_08.blp |  |
| 18 | bleu (#5d5258) | character/voidelf/voidelfmalehair02_00.blp |  |
| 19 | bleu (#5b505b) | character/voidelf/voidelfmalehair02_01.blp |  |
| 20 | violet (#5c4d58) | character/voidelf/voidelfmalehair02_02.blp |  |
| 21 | bleu (#5b5157) | character/voidelf/voidelfmalehair02_03.blp |  |
| 22 | violet (#61565d) | character/voidelf/voidelfmalehair02_04.blp |  |
| 23 | violet (#5f505d) | character/voidelf/voidelfmalehair02_05.blp |  |
| 24 | violet (#5e4e54) | character/voidelf/voidelfmalehair02_06.blp |  |
| 25 | bleu (#62585d) | character/voidelf/voidelfmalehair02_07.blp |  |
| 26 | bleu (#5a4e5b) | character/voidelf/voidelfmalehair02_08.blp |  |
| 27 | violet (#545067) | character/voidelf/voidelfmalehair03_00.blp |  |
| 28 | bleu (#524e6a) | character/voidelf/voidelfmalehair03_01.blp |  |
| 29 | violet (#524c67) | character/voidelf/voidelfmalehair03_02.blp |  |
| 30 | bleu (#514f66) | character/voidelf/voidelfmalehair03_03.blp |  |
| 31 | violet (#58546c) | character/voidelf/voidelfmalehair03_04.blp |  |
| 32 | violet (#564f6c) | character/voidelf/voidelfmalehair03_05.blp |  |
| 33 | violet (#554c63) | character/voidelf/voidelfmalehair03_06.blp |  |
| 34 | bleu (#59566c) | character/voidelf/voidelfmalehair03_07.blp |  |
| 35 | bleu (#504d6a) | character/voidelf/voidelfmalehair03_08.blp |  |
| 36 | turquoise (#58535d) | character/voidelf/voidelfmalehair04_00.blp |  |
| 37 | turquoise (#565260) | character/voidelf/voidelfmalehair04_01.blp |  |
| 38 | turquoise (#564f5d) | character/voidelf/voidelfmalehair04_02.blp |  |
| 39 | turquoise (#55535c) | character/voidelf/voidelfmalehair04_03.blp |  |
| 40 | bleu (#5c5862) | character/voidelf/voidelfmalehair04_04.blp |  |
| 41 | bleu (#5a5262) | character/voidelf/voidelfmalehair04_05.blp |  |
| 42 | turquoise (#595059) | character/voidelf/voidelfmalehair04_06.blp |  |
| 43 | turquoise (#5d5a62) | character/voidelf/voidelfmalehair04_07.blp |  |
| 44 | turquoise (#545060) | character/voidelf/voidelfmalehair04_08.blp |  |
| 45 | bleu (#465368) | character/voidelf/voidelfmalehair05_00.blp |  |
| 46 | bleu (#44516b) | character/voidelf/voidelfmalehair05_01.blp |  |
| 47 | bleu (#454f68) | character/voidelf/voidelfmalehair05_02.blp |  |
| 48 | bleu (#435267) | character/voidelf/voidelfmalehair05_03.blp |  |
| 49 | bleu (#4a576d) | character/voidelf/voidelfmalehair05_04.blp |  |
| 50 | bleu (#48526d) | character/voidelf/voidelfmalehair05_05.blp |  |
| 51 | bleu (#474f65) | character/voidelf/voidelfmalehair05_06.blp |  |
| 52 | bleu (#4b596d) | character/voidelf/voidelfmalehair05_07.blp |  |
| 53 | bleu (#434f6b) | character/voidelf/voidelfmalehair05_08.blp |  |
| 54 | turquoise (#485b56) | character/voidelf/voidelfmalehair06_00.blp |  |
| 55 | turquoise (#465a58) | character/voidelf/voidelfmalehair06_01.blp |  |
| 56 | turquoise (#475755) | character/voidelf/voidelfmalehair06_02.blp |  |
| 57 | turquoise (#455a54) | character/voidelf/voidelfmalehair06_03.blp |  |
| 58 | turquoise (#4c605a) | character/voidelf/voidelfmalehair06_04.blp |  |
| 59 | turquoise (#4a5a5a) | character/voidelf/voidelfmalehair06_05.blp |  |
| 60 | turquoise (#495852) | character/voidelf/voidelfmalehair06_06.blp |  |
| 61 | turquoise (#4d625b) | character/voidelf/voidelfmalehair06_07.blp |  |
| 62 | turquoise (#455858) | character/voidelf/voidelfmalehair06_08.blp |  |
| 63 | bleu (#5e5456) | character/voidelf/voidelfmalehair07_00.blp |  |
| 64 | bleu (#5c5358) | character/voidelf/voidelfmalehair07_01.blp |  |
| 65 | violet (#5d5056) | character/voidelf/voidelfmalehair07_02.blp |  |
| 66 | bleu (#5b5355) | character/voidelf/voidelfmalehair07_03.blp |  |
| 67 | violet (#62595a) | character/voidelf/voidelfmalehair07_04.blp |  |
| 68 | violet (#60535a) | character/voidelf/voidelfmalehair07_05.blp |  |
| 69 | violet (#5f5152) | character/voidelf/voidelfmalehair07_06.blp |  |
| 70 | bleu (#635b5b) | character/voidelf/voidelfmalehair07_07.blp |  |
| 71 | bleu (#5b5158) | character/voidelf/voidelfmalehair07_08.blp |  |

### Void Elf - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 101, géoset 202 |  |
| 1 | variante | géoset 102, géoset 202 |  |
| 2 | variante | géoset 103, géoset 202 |  |
| 3 | variante | géoset 104, géoset 202 |  |
| 4 | variante | géoset 105, géoset 202 |  |
| 5 | variante | géoset 106, géoset 202 |  |
| 6 | variante | géoset 107, géoset 202 |  |
| 7 | variante | géoset 108, géoset 202 |  |
| 8 | variante | géoset 101, géoset 203 |  |
| 9 | variante | géoset 102, géoset 203 |  |
| 10 | variante | géoset 103, géoset 203 |  |
| 11 | variante | géoset 104, géoset 203 |  |
| 12 | variante | géoset 105, géoset 203 |  |
| 13 | variante | géoset 106, géoset 203 |  |
| 14 | variante | géoset 107, géoset 203 |  |
| 15 | variante | géoset 108, géoset 203 |  |
| 16 | variante | géoset 101, géoset 204 |  |
| 17 | variante | géoset 102, géoset 204 |  |
| 18 | variante | géoset 103, géoset 204 |  |
| 19 | variante | géoset 104, géoset 204 |  |
| 20 | variante | géoset 105, géoset 204 |  |
| 21 | variante | géoset 106, géoset 204 |  |
| 22 | variante | géoset 107, géoset 204 |  |
| 23 | variante | géoset 108, géoset 204 |  |

### Void Elf - Pilosité / traits du visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 102 |  |
| 1 | variante | géoset 102, géoset 302 |  |
| 2 | variante | géoset 102, géoset 303 |  |
| 3 | variante | géoset 102, géoset 304 |  |
| 4 | variante | géoset 102, géoset 305 |  |
| 5 | variante | géoset 103 |  |
| 6 | variante | géoset 103, géoset 302 |  |
| 7 | variante | géoset 103, géoset 303 |  |
| 8 | variante | géoset 103, géoset 304 |  |
| 9 | variante | géoset 103, géoset 305 |  |
| 10 | variante | géoset 104 |  |
| 11 | variante | géoset 104, géoset 302 |  |
| 12 | variante | géoset 104, géoset 303 |  |
| 13 | variante | géoset 104, géoset 304 |  |
| 14 | variante | géoset 104, géoset 305 |  |

## Mechagnome (ID 27)

| Type | Homme | Femme |
|---|---|---|
| Couleur de peau (`skin_color`) | 24 / 24 | 24 / 24 |
| Visage (`face`) | 84 / 84 | 14 / 14 |
| Coiffure / cornes (`hair_style`) | 7 / 7 | 9 / 9 |
| Couleur de cheveux (`hair_color`) | 7 / 7 | 7 / 7 |
| Pilosité / traits du visage (`facial_style`) | 6 / 6 | 1 / 1 (masqué) |

Options conservées / disponibles. Un type à une seule option (ou aucune) est masqué dans le menu de création et n'est pas détaillé.

### Mechagnome - Couleur de peau - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#a87156) | custom/mechagnome/native/male/body0.blp |  |
| 1 | orange (#a2674b) | custom/mechagnome/native/male/body1.blp |  |
| 2 | rouge (#a06554) | custom/mechagnome/native/male/body2.blp |  |
| 3 | orange (#8b5c45) | custom/mechagnome/native/male/body3.blp |  |
| 4 | orange (#7f5131) | custom/mechagnome/native/male/body4.blp |  |
| 5 | orange (#683720) | custom/mechagnome/native/male/body5.blp |  |
| 6 | brun foncé (#391b17) | custom/mechagnome/native/male/body6.blp |  |
| 7 | noir (#221210) | custom/mechagnome/native/male/body7.blp |  |
| 8 | orange (#a87156) | custom/mechagnome/native/male/body0.blp |  |
| 9 | orange (#a2674b) | custom/mechagnome/native/male/body1.blp |  |
| 10 | rouge (#a06554) | custom/mechagnome/native/male/body2.blp |  |
| 11 | orange (#8b5c45) | custom/mechagnome/native/male/body3.blp |  |
| 12 | orange (#7f5131) | custom/mechagnome/native/male/body4.blp |  |
| 13 | orange (#683720) | custom/mechagnome/native/male/body5.blp |  |
| 14 | brun foncé (#391b17) | custom/mechagnome/native/male/body6.blp |  |
| 15 | noir (#221210) | custom/mechagnome/native/male/body7.blp |  |
| 16 | orange (#a87156) | custom/mechagnome/native/male/body0.blp |  |
| 17 | orange (#a2674b) | custom/mechagnome/native/male/body1.blp |  |
| 18 | rouge (#a06554) | custom/mechagnome/native/male/body2.blp |  |
| 19 | orange (#8b5c45) | custom/mechagnome/native/male/body3.blp |  |
| 20 | orange (#7f5131) | custom/mechagnome/native/male/body4.blp |  |
| 21 | orange (#683720) | custom/mechagnome/native/male/body5.blp |  |
| 22 | brun foncé (#391b17) | custom/mechagnome/native/male/body6.blp |  |
| 23 | noir (#221210) | custom/mechagnome/native/male/body7.blp |  |

### Mechagnome - Couleur de peau - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | orange (#a67459) | custom/mechagnome/native/female/body0.blp |  |
| 1 | orange (#a47658) | custom/mechagnome/native/female/body1.blp |  |
| 2 | orange (#93634a) | custom/mechagnome/native/female/body2.blp |  |
| 3 | orange (#a17655) | custom/mechagnome/native/female/body3.blp |  |
| 4 | orange (#a36b4b) | custom/mechagnome/native/female/body4.blp |  |
| 5 | orange (#784127) | custom/mechagnome/native/female/body5.blp |  |
| 6 | brun (#42211c) | custom/mechagnome/native/female/body6.blp |  |
| 7 | brun foncé (#291614) | custom/mechagnome/native/female/body7.blp |  |
| 8 | orange (#a67459) | custom/mechagnome/native/female/body0.blp |  |
| 9 | orange (#a47658) | custom/mechagnome/native/female/body1.blp |  |
| 10 | orange (#93634a) | custom/mechagnome/native/female/body2.blp |  |
| 11 | orange (#a17655) | custom/mechagnome/native/female/body3.blp |  |
| 12 | orange (#a36b4b) | custom/mechagnome/native/female/body4.blp |  |
| 13 | orange (#784127) | custom/mechagnome/native/female/body5.blp |  |
| 14 | brun (#42211c) | custom/mechagnome/native/female/body6.blp |  |
| 15 | brun foncé (#291614) | custom/mechagnome/native/female/body7.blp |  |
| 16 | orange (#a67459) | custom/mechagnome/native/female/body0.blp |  |
| 17 | orange (#a47658) | custom/mechagnome/native/female/body1.blp |  |
| 18 | orange (#93634a) | custom/mechagnome/native/female/body2.blp |  |
| 19 | orange (#a17655) | custom/mechagnome/native/female/body3.blp |  |
| 20 | orange (#a36b4b) | custom/mechagnome/native/female/body4.blp |  |
| 21 | orange (#784127) | custom/mechagnome/native/female/body5.blp |  |
| 22 | brun (#42211c) | custom/mechagnome/native/female/body6.blp |  |
| 23 | brun foncé (#291614) | custom/mechagnome/native/female/body7.blp |  |

### Mechagnome - Visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | custom/mechagnome/native/male/facelower0_0.blp |  |
| 1 | visage | custom/mechagnome/native/male/facelower1_0.blp |  |
| 2 | visage | custom/mechagnome/native/male/facelower2_0.blp |  |
| 3 | visage | custom/mechagnome/native/male/facelower3_0.blp |  |
| 4 | visage | custom/mechagnome/native/male/facelower4_0.blp |  |
| 5 | visage | custom/mechagnome/native/male/facelower5_0.blp |  |
| 6 | visage | custom/mechagnome/native/male/facelower6_0.blp |  |
| 7 | visage | custom/mechagnome/native/male/facelower7_0.blp |  |
| 8 | visage | custom/mechagnome/native/male/facelower8_0.blp |  |
| 9 | visage | custom/mechagnome/native/male/facelower9_0.blp |  |
| 10 | visage | custom/mechagnome/native/male/facelower10_0.blp |  |
| 11 | visage | custom/mechagnome/native/male/facelower11_0.blp |  |
| 12 | visage | custom/mechagnome/native/male/facelower12_0.blp |  |
| 13 | visage | custom/mechagnome/native/male/facelower13_0.blp |  |
| 14 | visage | custom/mechagnome/native/male/facelower0_0.blp |  |
| 15 | visage | custom/mechagnome/native/male/facelower1_0.blp |  |
| 16 | visage | custom/mechagnome/native/male/facelower2_0.blp |  |
| 17 | visage | custom/mechagnome/native/male/facelower3_0.blp |  |
| 18 | visage | custom/mechagnome/native/male/facelower4_0.blp |  |
| 19 | visage | custom/mechagnome/native/male/facelower5_0.blp |  |
| 20 | visage | custom/mechagnome/native/male/facelower6_0.blp |  |
| 21 | visage | custom/mechagnome/native/male/facelower7_0.blp |  |
| 22 | visage | custom/mechagnome/native/male/facelower8_0.blp |  |
| 23 | visage | custom/mechagnome/native/male/facelower9_0.blp |  |
| 24 | visage | custom/mechagnome/native/male/facelower10_0.blp |  |
| 25 | visage | custom/mechagnome/native/male/facelower11_0.blp |  |
| 26 | visage | custom/mechagnome/native/male/facelower12_0.blp |  |
| 27 | visage | custom/mechagnome/native/male/facelower13_0.blp |  |
| 28 | visage | custom/mechagnome/native/male/facelower0_0.blp |  |
| 29 | visage | custom/mechagnome/native/male/facelower1_0.blp |  |
| 30 | visage | custom/mechagnome/native/male/facelower2_0.blp |  |
| 31 | visage | custom/mechagnome/native/male/facelower3_0.blp |  |
| 32 | visage | custom/mechagnome/native/male/facelower4_0.blp |  |
| 33 | visage | custom/mechagnome/native/male/facelower5_0.blp |  |
| 34 | visage | custom/mechagnome/native/male/facelower6_0.blp |  |
| 35 | visage | custom/mechagnome/native/male/facelower7_0.blp |  |
| 36 | visage | custom/mechagnome/native/male/facelower8_0.blp |  |
| 37 | visage | custom/mechagnome/native/male/facelower9_0.blp |  |
| 38 | visage | custom/mechagnome/native/male/facelower10_0.blp |  |
| 39 | visage | custom/mechagnome/native/male/facelower11_0.blp |  |
| 40 | visage | custom/mechagnome/native/male/facelower12_0.blp |  |
| 41 | visage | custom/mechagnome/native/male/facelower13_0.blp |  |
| 42 | visage | custom/mechagnome/native/male/facelower0_0.blp |  |
| 43 | visage | custom/mechagnome/native/male/facelower1_0.blp |  |
| 44 | visage | custom/mechagnome/native/male/facelower2_0.blp |  |
| 45 | visage | custom/mechagnome/native/male/facelower3_0.blp |  |
| 46 | visage | custom/mechagnome/native/male/facelower4_0.blp |  |
| 47 | visage | custom/mechagnome/native/male/facelower5_0.blp |  |
| 48 | visage | custom/mechagnome/native/male/facelower6_0.blp |  |
| 49 | visage | custom/mechagnome/native/male/facelower7_0.blp |  |
| 50 | visage | custom/mechagnome/native/male/facelower8_0.blp |  |
| 51 | visage | custom/mechagnome/native/male/facelower9_0.blp |  |
| 52 | visage | custom/mechagnome/native/male/facelower10_0.blp |  |
| 53 | visage | custom/mechagnome/native/male/facelower11_0.blp |  |
| 54 | visage | custom/mechagnome/native/male/facelower12_0.blp |  |
| 55 | visage | custom/mechagnome/native/male/facelower13_0.blp |  |
| 56 | visage | custom/mechagnome/native/male/facelower0_0.blp |  |
| 57 | visage | custom/mechagnome/native/male/facelower1_0.blp |  |
| 58 | visage | custom/mechagnome/native/male/facelower2_0.blp |  |
| 59 | visage | custom/mechagnome/native/male/facelower3_0.blp |  |
| 60 | visage | custom/mechagnome/native/male/facelower4_0.blp |  |
| 61 | visage | custom/mechagnome/native/male/facelower5_0.blp |  |
| 62 | visage | custom/mechagnome/native/male/facelower6_0.blp |  |
| 63 | visage | custom/mechagnome/native/male/facelower7_0.blp |  |
| 64 | visage | custom/mechagnome/native/male/facelower8_0.blp |  |
| 65 | visage | custom/mechagnome/native/male/facelower9_0.blp |  |
| 66 | visage | custom/mechagnome/native/male/facelower10_0.blp |  |
| 67 | visage | custom/mechagnome/native/male/facelower11_0.blp |  |
| 68 | visage | custom/mechagnome/native/male/facelower12_0.blp |  |
| 69 | visage | custom/mechagnome/native/male/facelower13_0.blp |  |
| 70 | visage | custom/mechagnome/native/male/facelower0_0.blp |  |
| 71 | visage | custom/mechagnome/native/male/facelower1_0.blp |  |
| 72 | visage | custom/mechagnome/native/male/facelower2_0.blp |  |
| 73 | visage | custom/mechagnome/native/male/facelower3_0.blp |  |
| 74 | visage | custom/mechagnome/native/male/facelower4_0.blp |  |
| 75 | visage | custom/mechagnome/native/male/facelower5_0.blp |  |
| 76 | visage | custom/mechagnome/native/male/facelower6_0.blp |  |
| 77 | visage | custom/mechagnome/native/male/facelower7_0.blp |  |
| 78 | visage | custom/mechagnome/native/male/facelower8_0.blp |  |
| 79 | visage | custom/mechagnome/native/male/facelower9_0.blp |  |
| 80 | visage | custom/mechagnome/native/male/facelower10_0.blp |  |
| 81 | visage | custom/mechagnome/native/male/facelower11_0.blp |  |
| 82 | visage | custom/mechagnome/native/male/facelower12_0.blp |  |
| 83 | visage | custom/mechagnome/native/male/facelower13_0.blp |  |

### Mechagnome - Visage - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | visage | custom/mechagnome/native/female/facelower0_0.blp |  |
| 1 | visage | custom/mechagnome/native/female/facelower1_0.blp |  |
| 2 | visage | custom/mechagnome/native/female/facelower2_0.blp |  |
| 3 | visage | custom/mechagnome/native/female/facelower3_0.blp |  |
| 4 | visage | custom/mechagnome/native/female/facelower4_0.blp |  |
| 5 | visage | custom/mechagnome/native/female/facelower5_0.blp |  |
| 6 | visage | custom/mechagnome/native/female/facelower6_0.blp |  |
| 7 | visage | custom/mechagnome/native/female/facelower7_0.blp |  |
| 8 | visage | custom/mechagnome/native/female/facelower8_0.blp |  |
| 9 | visage | custom/mechagnome/native/female/facelower9_0.blp |  |
| 10 | visage | custom/mechagnome/native/female/facelower10_0.blp |  |
| 11 | visage | custom/mechagnome/native/female/facelower11_0.blp |  |
| 12 | visage | custom/mechagnome/native/female/facelower12_0.blp |  |
| 13 | visage | custom/mechagnome/native/female/facelower13_0.blp |  |

### Mechagnome - Coiffure / cornes - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucune (crâne nu) | géoset 000 |  |
| 1 | variante | géoset 002 |  |
| 2 | variante | géoset 003 |  |
| 3 | variante | géoset 004 |  |
| 4 | variante | géoset 005 |  |
| 5 | variante | géoset 006 |  |
| 6 | variante | géoset 007 |  |

### Mechagnome - Coiffure / cornes - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | variante | géoset 002 |  |
| 1 | variante | géoset 003 |  |
| 2 | variante | géoset 004 |  |
| 3 | variante | géoset 005 |  |
| 4 | variante | géoset 006 |  |
| 5 | variante | géoset 007 |  |
| 6 | variante | géoset 008 |  |
| 7 | variante | géoset 009 |  |
| 8 | aucune (crâne nu) | géoset 000 |  |

### Mechagnome - Couleur de cheveux - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | noir (#1b161e) | custom/mechagnome/character/mechagnome/hair00_00_2626724.blp |  |
| 1 | gris foncé (#2a2423) | custom/mechagnome/character/mechagnome/hair00_01_2626725.blp |  |
| 2 | noir (#1f1110) | custom/mechagnome/character/mechagnome/hair00_02_2626726.blp |  |
| 3 | gris (#59554d) | custom/mechagnome/character/mechagnome/hair00_03_2626727.blp |  |
| 4 | rouge (#461b13) | custom/mechagnome/character/mechagnome/hair00_04_2626728.blp |  |
| 5 | rouge foncé (#3e1621) | custom/mechagnome/character/mechagnome/hair00_05_2626729.blp |  |
| 6 | rouge (#51291f) | custom/mechagnome/character/mechagnome/hair00_06_2626730.blp |  |

### Mechagnome - Couleur de cheveux - Femme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | noir (#1b161e) | custom/mechagnome/character/mechagnome/hair00_00_2626724.blp |  |
| 1 | gris foncé (#2a2423) | custom/mechagnome/character/mechagnome/hair00_01_2626725.blp |  |
| 2 | noir (#1f1110) | custom/mechagnome/character/mechagnome/hair00_02_2626726.blp |  |
| 3 | gris (#59554d) | custom/mechagnome/character/mechagnome/hair00_03_2626727.blp |  |
| 4 | rouge (#461b13) | custom/mechagnome/character/mechagnome/hair00_04_2626728.blp |  |
| 5 | rouge foncé (#3e1621) | custom/mechagnome/character/mechagnome/hair00_05_2626729.blp |  |
| 6 | rouge (#51291f) | custom/mechagnome/character/mechagnome/hair00_06_2626730.blp |  |

### Mechagnome - Pilosité / traits du visage - Homme

| N° | Description | Texture / géosets | Statut |
|---|---|---|---|
| 0 | aucun | - |  |
| 1 | variante | géoset 102 |  |
| 2 | variante | géoset 103 |  |
| 3 | variante | géoset 104 |  |
| 4 | variante | géoset 105 |  |
| 5 | variante | géoset 106 |  |

