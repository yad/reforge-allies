# Integration serveur des races

> Genere par `generate_install.py`. Ne pas modifier a la main.

Base : [README.md](README.md), [merge-config.json](merge-config.json) et DBC effectifs de la fusion (patch differentiel, puis base HD pour les fichiers herites).
Les DBC doivent etre regeneres apres toute modification de configuration.

```powershell
python generate_install.py
```

La pipeline `run_extract.bat` regenere ce guide apres la fusion. Le generateur ne modifie ni le serveur, ni ses bases SQL, ni Wow.exe.

## 1. Perimetre et IDs

**30 races/variantes jouables : 14 Alliance, 16 Horde.** Les variantes utilisent une vraie race serveur, pas un simple morph de leur race parente. Conserver leur ID dans les personnages ; le ramener a celui du parent perdrait le choix de modele.

Le code ci-dessous cible les concepts TrinityCore 3.3.5 du README. Le core cible (notamment ezrothcore/AzerothCore) n'est pas present ici : adapter les emplacements et API a sa revision. Ce guide n'est pas un patch serveur automatiquement applicable, ni une certification de compatibilite.

| ID final | Constante | Faction | Variante de | Classes (IDs) | Donneur de tenue client |
|---|---|---|---|---|---|
| 1 | `RACE_HUMAN` | Alliance | - | 1, 2, 4, 5, 6, 8, 9 | - |
| 2 | `RACE_ORC` | Horde | - | 1, 3, 4, 6, 7, 9 | - |
| 3 | `RACE_DWARF` | Alliance | - | 1, 2, 3, 4, 5, 6 | - |
| 4 | `RACE_NIGHTELF` | Alliance | - | 1, 3, 4, 5, 6, 11 | - |
| 5 | `RACE_UNDEAD_PLAYER` | Horde | - | 1, 4, 5, 6, 8, 9 | - |
| 6 | `RACE_TAUREN` | Horde | - | 1, 3, 6, 7, 11 | - |
| 7 | `RACE_GNOME` | Alliance | - | 1, 4, 6, 8, 9 | - |
| 8 | `RACE_TROLL` | Horde | - | 1, 3, 4, 5, 6, 7, 8 | - |
| 9 | `RACE_GOBLIN` | Horde | - | 1, 3, 4, 5, 6, 7, 8, 9 | 2 |
| 10 | `RACE_BLOODELF` | Horde | - | 2, 3, 4, 5, 6, 8, 9 | - |
| 11 | `RACE_DRAENEI` | Alliance | - | 1, 2, 3, 5, 6, 7, 8 | - |
| 12 | `RACE_FEL_ORC` | Horde | 2 | 1, 3, 4, 6, 7, 9 | 2 |
| 13 | `RACE_NAGA` | Horde | - | 1, 4, 5, 6, 7, 8 | 2 |
| 14 | `RACE_BROKEN` | Horde | - | 1, 2, 3, 5, 6, 7, 8 | 2 |
| 15 | `RACE_LIGHTFORGED_DRAENEI` | Alliance | 11 | 1, 2, 3, 5, 6, 7, 8 | 11 |
| 17 | `RACE_NIGHTBORNE` | Alliance | 4 | 1, 3, 4, 5, 6, 11 | 4 |
| 18 | `RACE_FOREST_TROLL` | Horde | 8 | 1, 3, 4, 5, 6, 7, 8 | 2 |
| 20 | `RACE_ILLIDARI_BLOOD_ELF` | Horde | 10 | 2, 3, 4, 5, 6, 8, 9 | 10 |
| 21 | `RACE_ICE_TROLL` | Horde | 8 | 1, 3, 4, 5, 6, 7, 8 | 2 |
| 22 | `RACE_WORGEN` | Alliance | - | 1, 3, 4, 5, 6, 8, 9, 11 | 1 |
| 23 | `RACE_HIGH_ELF` | Alliance | - | 2, 3, 4, 5, 6, 8, 9 | 1 |
| 24 | `RACE_VOID_ELF` | Alliance | 23 | 2, 3, 4, 5, 6, 8, 9 | 1 |
| 25 | `RACE_PANDAREN` | Alliance | - | 1, 3, 5, 6, 7, 8 | 1 |
| 26 | `RACE_DRAKKARI_TROLL` | Horde | 8 | 1, 3, 4, 5, 6, 7, 8 | 2 |
| 27 | `RACE_MECHAGNOME` | Alliance | 7 | 1, 4, 6, 8, 9 | 7 |
| 28 | `RACE_HIGHMOUNTAIN_TAUREN` | Horde | 6 | 1, 3, 6, 7, 11 | 6 |
| 29 | `RACE_MAGHAR_ORC` | Horde | 2 | 1, 3, 4, 6, 7, 9 | 2 |
| 30 | `RACE_DARK_IRON_DWARF` | Alliance | 3 | 1, 2, 3, 4, 5, 6 | 3 |
| 31 | `RACE_ZANDALARI_TROLL` | Horde | 8 | 1, 3, 4, 5, 6, 7, 8 | 2 |
| 32 | `RACE_KUL_TIRAN` | Alliance | 1 | 1, 2, 4, 5, 6, 8, 9 | 1 |

**Slots natifs non utilisés et remplaçables :** ID 16 (`RACE_VRYKUL`), ID 19 (`RACE_TAUNKA`).
Ils restent dans l'enum comme constantes non jouables ; une nouvelle race peut réutiliser ces IDs après remplacement de toutes les références client et serveur correspondantes.

Classes : 1 = Warrior, 2 = Paladin, 3 = Hunter, 4 = Rogue, 5 = Priest, 6 = Death Knight, 7 = Shaman, 8 = Mage, 9 = Warlock, 11 = Druid.

Le donneur `outfit_from` ne definit QUE la tenue client. `server_data_from` choisit la race WotLK dont sont copies les statistiques et les competences/sorts raciaux. `server_start_from` choisit la race dont sont copies les lieux de depart. Si cette race ne possede pas la classe, ses coordonnees de depart Warrior sont utilisees pour cette classe. `server_actions_from` choisit la race dont sont copiees les barres d'actions initiales et utilise par defaut le donneur de depart effectif. Ces donneurs acceptent les noms anglais, les anciens IDs numeriques et des remplacements par classe. Le donneur d'actions doit posseder la classe. Ce SQL ne cree pas les entrees Spell.dbc manquantes.

## 2. SharedDefines.h : enum et bornes

Fusionner cette definition avec `enum Races` et remplacer l'ancien `MAX_RACES` (ne pas ajouter une seconde definition). Conserver les annotations EnumUtils requises par votre core et regenerer ses metadonnees d'enum si necessaire. Les constantes PNJ natives sont conservees ; elles ne deviennent pas jouables.

```cpp
enum Races
{
    RACE_NONE = 0,
    RACE_HUMAN                 = 1,
    RACE_ORC                   = 2,
    RACE_DWARF                 = 3,
    RACE_NIGHTELF              = 4,
    RACE_UNDEAD_PLAYER         = 5,
    RACE_TAUREN                = 6,
    RACE_GNOME                 = 7,
    RACE_TROLL                 = 8,
    RACE_GOBLIN                = 9,
    RACE_BLOODELF              = 10,
    RACE_DRAENEI               = 11,
    RACE_FEL_ORC               = 12,
    RACE_NAGA                  = 13,
    RACE_BROKEN                = 14,
    RACE_LIGHTFORGED_DRAENEI   = 15,
    RACE_VRYKUL                = 16, // slot libre, non jouable
    RACE_NIGHTBORNE            = 17,
    RACE_FOREST_TROLL          = 18,
    RACE_TAUNKA                = 19, // slot libre, non jouable
    RACE_ILLIDARI_BLOOD_ELF    = 20,
    RACE_ICE_TROLL             = 21,
    RACE_WORGEN                = 22,
    RACE_HIGH_ELF              = 23,
    RACE_VOID_ELF              = 24,
    RACE_PANDAREN              = 25,
    RACE_DRAKKARI_TROLL        = 26,
    RACE_MECHAGNOME            = 27,
    RACE_HIGHMOUNTAIN_TAUREN   = 28,
    RACE_MAGHAR_ORC            = 29,
    RACE_DARK_IRON_DWARF       = 30,
    RACE_ZANDALARI_TROLL       = 31,
    RACE_KUL_TIRAN             = 32,
};

#define MAX_RACES 33
```

`MAX_RACES` est une borne exclusive pour les tableaux indexes par ID, pas le nombre de portraits ni de races jouables. Auditer tableaux, boucles, validations et conversions qui conservaient la borne 12/22.

## 3. Masques de races et factions

Remplacer les definitions existantes, en conservant imperativement le suffixe `u` : l'ID 32 occupe le bit 31. Ne pas utiliser `1 << 32`, `(1 << MAX_RACES) - 1`, ni des masques stockes dans un entier signe 32 bits.

```cpp
#define RACEMASK_ALL_PLAYABLE 0xFFFB7FFFu
#define RACEMASK_ALLIANCE 0xA5E1444Du
#define RACEMASK_HORDE 0x5A1A3BB2u

static_assert(MAX_RACES <= 33, "Race masks support IDs 1..32 only");
static_assert((RACEMASK_ALLIANCE & RACEMASK_HORDE) == 0u, "Overlapping factions");
static_assert((RACEMASK_ALLIANCE | RACEMASK_HORDE) == RACEMASK_ALL_PLAYABLE,
              "Incomplete faction masks");
```

Dans les chemins qui construisent encore un masque a partir d'un ID, utiliser `uint32(1) << (race - 1u)` seulement apres validation de l'ID entre 1 et 32. Une colonne SQL signee peut representer -1 comme sentinelle « toutes races » : auditer sa conversion sans remplacer aveuglement cette sentinelle.

Si votre core calcule la faction par masques, ces definitions suffisent a ce calcul. S'il utilise un switch (par exemple `Player::TeamForRace`), ajouter chaque constante au groupe Alliance/Horde correspondant au tableau. Ne pas deduire la faction de l'ID ou de la race donneuse du modele.

## 4. Validation race/classe

Placer ces fonctions dans un header serveur, apres les definitions ci-dessus. `uint32` est le type entier non signe 32 bits du core.

```cpp
inline bool IsReforgePlayableRace(uint32 race)
{
    if (race == 0u || race >= MAX_RACES)
        return false;
    return (RACEMASK_ALL_PLAYABLE & (uint32(1) << (race - 1u))) != 0u;
}

inline bool IsReforgeRaceClassAllowed(uint32 race, uint32 classId)
{
    if (!IsReforgePlayableRace(race) || classId == 0u || classId > 11u)
        return false;
    uint32 classMask = 0u;
    switch (race)
    {
        case RACE_HUMAN: classMask = 0x000001BBu; break;
        case RACE_ORC: classMask = 0x0000016Du; break;
        case RACE_DWARF: classMask = 0x0000003Fu; break;
        case RACE_NIGHTELF: classMask = 0x0000043Du; break;
        case RACE_UNDEAD_PLAYER: classMask = 0x000001B9u; break;
        case RACE_TAUREN: classMask = 0x00000465u; break;
        case RACE_GNOME: classMask = 0x000001A9u; break;
        case RACE_TROLL: classMask = 0x000000FDu; break;
        case RACE_GOBLIN: classMask = 0x000001FDu; break;
        case RACE_BLOODELF: classMask = 0x000001BEu; break;
        case RACE_DRAENEI: classMask = 0x000000F7u; break;
        case RACE_FEL_ORC: classMask = 0x0000016Du; break;
        case RACE_NAGA: classMask = 0x000000F9u; break;
        case RACE_BROKEN: classMask = 0x000000F7u; break;
        case RACE_LIGHTFORGED_DRAENEI: classMask = 0x000000F7u; break;
        case RACE_NIGHTBORNE: classMask = 0x0000043Du; break;
        case RACE_FOREST_TROLL: classMask = 0x000000FDu; break;
        case RACE_ILLIDARI_BLOOD_ELF: classMask = 0x000001BEu; break;
        case RACE_ICE_TROLL: classMask = 0x000000FDu; break;
        case RACE_WORGEN: classMask = 0x000005BDu; break;
        case RACE_HIGH_ELF: classMask = 0x000001BEu; break;
        case RACE_VOID_ELF: classMask = 0x000001BEu; break;
        case RACE_PANDAREN: classMask = 0x000000F5u; break;
        case RACE_DRAKKARI_TROLL: classMask = 0x000000FDu; break;
        case RACE_MECHAGNOME: classMask = 0x000001A9u; break;
        case RACE_HIGHMOUNTAIN_TAUREN: classMask = 0x00000465u; break;
        case RACE_MAGHAR_ORC: classMask = 0x0000016Du; break;
        case RACE_DARK_IRON_DWARF: classMask = 0x0000003Fu; break;
        case RACE_ZANDALARI_TROLL: classMask = 0x000000FDu; break;
        case RACE_KUL_TIRAN: classMask = 0x000001BBu; break;
        default: return false;
    }
    return (classMask & (uint32(1) << (classId - 1u))) != 0u;
}
```

Dans le gestionnaire de creation de personnage, avant toute indexation par race ou classe, refuser une requete si `!IsReforgeRaceClassAllowed(race, classId)`, avec le code d'erreur et la journalisation habituels du core. Adapter les noms de variables a sa signature. Ce controle complete, sans les supprimer, les controles existants : DBC, PlayerInfo/SQL, extension du compte, classes heroique, limites de compte, noms, sexe et options de personnalisation.

Auditer aussi les validations a la connexion, les changements de race/faction et les restrictions de creation. Les classes activees cote client ne creent pas automatiquement les donnees ni les capacites correspondantes cote serveur.

## 5. DBC, SQL et donnees de jeu indispensables

1. Deployer les DBC effectifs de la meme generation dans le repertoire DBC du serveur. Le patch est differentiel : un DBC absent du patch doit venir de la base HD configuree, pas d'une ancienne extraction. Voir la liste des tables dans le README et le `race-mapping.json` du dossier de sortie.
2. `python generate_server_sql.py` genere le SQL AzerothCore configure dans `server_sql_output`. Il copie statistiques et competences/sorts raciaux depuis `server_data_from`, positions depuis `server_start_from` et barres d'actions depuis `server_actions_from` (ou le donneur de depart effectif par defaut). Verifier le SQL, sauvegarder la base, puis l'appliquer a la base world. Le script `server-races-cleanup.sql` genere a cote supprime ces lignes pour revenir en arriere. Le generateur ne remplit pas `player_levelstats` et ne cree aucun sort absent des DBC serveur.
3. Completer explicitement `player_levelstats`, les classes Death Knight (zone, niveau, sorts et progression de depart), les langues Commun/Orc, les donnees DBC de sorts raciaux et les autres adaptations propres au core. Les descriptions `abilities` du client ne donnent aucun sort.
4. Verifier les masques de race des sorts, objets, quetes, reputations et competences. Ne pas elargir tous les masques globalement : chaque restriction a une intention de gameplay. Les nouvelles races druides/chamanes/paladins necessitent aussi les formes, totems et montures appropries dans le core.
5. Coordonner la migration des anciens IDs avec les personnages existants. Ne pas renumeroter une base de personnages en production sans sauvegarde et plan de migration ; le generateur n'en effectue aucune.

## 6. Compilation et recette

- Recompiler le core et ses outils/generateurs requis par la revision ; resoudre les switch exhaustifs et les tableaux a taille fixe.
- Installer la base HD et le MPQ differentiel correspondant, fermer le client puis appliquer `patch_wow_exe.py` au build compatible. L'extension du cache client est distincte du `MAX_RACES` serveur ; ne pas modifier la limite de masque 32 bits pour les confondre.
- Verifier les logs de chargement DBC/PlayerInfo et creer chaque combinaison race/classe autorisee, dans les deux sexes disponibles. Tester les variantes, deconnexion/reconnexion et sauvegarde de la personnalisation.
- Tester aussi des requetes invalides (race 0, PNJ, ID > 32, classe 10 ou interdite) : rejet propre, sans acces hors limites.
- Verifier faction, langues, depart, equipement, raciaux, transformations, montures, selection de personnage et changements de race/faction.

**Limite de validation :** les blocs generes peuvent etre compiles de facon isolee, mais seul un build et un test sur votre core avec ses DBC/SQL peuvent valider l'integration serveur complete.
