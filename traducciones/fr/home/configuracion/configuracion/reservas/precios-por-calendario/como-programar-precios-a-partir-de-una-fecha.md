---
icon: calendar-clock
origen: 4eda9c196e02
---
# Comment programmer des prix à partir d'une date

Vous pouvez préparer à l'avance de nouveaux prix pour qu'ils commencent à être facturés automatiquement à partir d'une date. Par exemple, si les prix augmentent le 1er janvier, vous les configurez aujourd'hui et, jusqu'à ce jour-là, ce sont les prix actuels qui continuent d'être facturés.

Pour cela, on duplique le calendrier de prix actuel : l'actuel se termine le jour du changement et la copie, avec les nouveaux prix, commence ce même jour.

Voici les étapes à suivre :

{% stepper %}
{% step %}
### Créer les nouveaux prix

La première chose à faire est de créer les nouveaux prix. Chaque nouveau prix doit être un produit de type **Service**. Pour savoir comment le créer, consultez cet article :

<a href="../../ventas/productos/como-crear-un-producto-tipo-servicio.md" class="button primary">Comment créer un produit de type Service</a>

> **Important :** ne modifiez pas le prix des produits que vous utilisez déjà. Le changement s'appliquerait tout de suite, et non à partir de la date souhaitée.
{% endstep %}

{% step %}
### Accès à Tarifs par calendrier

* Cliquez sur l'icône <i class="fa-gear" style="color:blue;">:gear:</i> en haut à droite et ouvrez **Paramètres**.
*   Cliquez sur **réservations**.

    <div align="left"><figure><img src="../../../.gitbook/assets/image (56).png" alt=""><figcaption></figcaption></figure></div>
*   Cliquez sur le bloc **Tarifs par calendrier**.<br>

    <figure><img src="../../../.gitbook/assets/image (74).png" alt=""><figcaption></figcaption></figure>
{% endstep %}

{% step %}
### Dupliquer le calendrier actuel

* Dans la liste, cochez la case du calendrier de prix qui va changer.
*   Cliquez sur **Dupliquer le calendrier**, en haut à gauche.

    <div align="left"><figure><img src="../../../.gitbook/assets/precios-calendario-duplicar.png" alt=""><figcaption></figcaption></figure></div>
* La copie apparaît à la fin de la liste, avec le même nom et **(Copie)** à la fin. Elle reprend tout l'original : les tranches de prix, les exceptions et les dates.
* Cliquez sur l'**ID** de la copie pour l'ouvrir.
* Dans la copie, modifiez ces champs :
  * **Nom :** un nom qui indique les jours et la date à partir de laquelle il s'applique, par exemple _Du lundi au vendredi 2027_. Ainsi, il ne sera pas confondu avec le précédent.
  * **Début :** le jour du changement à 00:00. Par exemple, si les nouveaux prix commencent le 1er janvier, indiquez 01/01/2027 00:00.
  * **Fin :** laissez vide s'il n'y a pas de date de fin prévue.
  * **Priorité :** gardez la même que le calendrier précédent.
* Cliquez sur **Sauvegarder**.
{% endstep %}

{% step %}
### Changer les prix de la copie

Vous pouvez le faire de deux façons. Choisissez celle qui vous convient le mieux.

**Option 1 : changer le produit de chaque tranche**

* Dans la copie, allez dans l'onglet **Tarifs**.
* Élargissez la colonne **Produits** en faisant glisser son bord vers la droite.
*   Dans chaque tranche, cliquez dans l'espace blanc indiqué.<br>

    <figure><img src="../../../.gitbook/assets/image (2).png" alt=""><figcaption></figcaption></figure>
*   Cliquez sur la **X** pour retirer le produit actuel.<br>

    <div align="left"><figure><img src="../../../.gitbook/assets/image (3).png" alt=""><figcaption></figcaption></figure></div>
* Cherchez le produit avec le nouveau prix, sélectionnez-le et appuyez sur **Entrée**.
* Répétez pour chaque tranche.

**Option 2 : supprimer les tranches copiées et les recréer**

* Dans la copie, allez dans l'onglet **Tarifs**.
* Cochez la case des tranches copiées. Pour toutes les cocher d'un coup, utilisez la case de l'en-tête, à côté de **ID**.
* Cliquez sur la corbeille.
*   La fenêtre **Supprimer** s'ouvre. Cliquez sur **OK**.

    <div align="left"><figure><img src="../../../.gitbook/assets/precios-franjas-borrar.png" alt=""><figcaption></figcaption></figure></div>
* Créez les tranches avec les nouveaux prix. Cela se fait comme dans n'importe quel calendrier de prix : suivez l'étape **Ajouter les tranches de prix** de cet article :

  <a href="como-poner-precios-al-horario.md" class="button primary">Comment créer un calendrier de prix</a>
{% endstep %}

{% step %}
### Mettre une date de fin au calendrier actuel

* Revenez à **Tarifs par calendrier** et cliquez sur l'**ID** de l'**ancien** calendrier de prix.
* Dans **Fin**, indiquez la même date et heure que le **Début** de la copie.

    <div align="left"><figure><img src="../../../.gitbook/assets/precios-calendario-fin.png" alt=""><figcaption></figcaption></figure></div>
* Cliquez sur **Sauvegarder**.

> **Important :** l'ancien calendrier s'applique jusqu'à cette date et heure précises. Avec **Fin** 01/01/2027 00:00, le dernier jour aux anciens prix est le 31 décembre.
{% endstep %}
{% endstepper %}

Jusqu'à la date du changement, les prix habituels continuent d'être facturés. À partir de ce jour, ce sont les nouveaux, sans que vous ayez rien d'autre à faire.

Si les prix de plusieurs calendriers changent (par exemple, semaine et week-end), répétez les étapes pour chacun.

> **Important :** les réservations déjà faites pour après le changement gardent l'ancien prix.
>
> * Celles faites depuis le panneau du club peuvent être mises à jour à la main, en ouvrant la réservation et en cliquant sur **Prix de mise à jour**.
> * Celles faites par les joueurs depuis le site web ou l'application ne peuvent pas être mises à jour.

## Si quelque chose ne fonctionne pas

* **À partir du jour du changement, les réservations sont à 0 € :** vérifiez que la copie a toutes les tranches et que son **Début** coïncide avec la **Fin** de l'ancien calendrier.
* **L'ancien prix est toujours facturé :** vérifiez la date de **Fin** de l'ancien calendrier et que la copie a la même priorité.

Pour voir en détail chaque champ du calendrier de prix, consultez cet article :

<a href="como-poner-precios-al-horario.md" class="button primary">Comment créer un calendrier de prix</a>
