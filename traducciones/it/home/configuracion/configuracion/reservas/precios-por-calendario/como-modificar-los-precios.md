---
icon: money-check-dollar-pen
origen: 305c4b65b3df
---
# Come modificare i prezzi

I prezzi delle prenotazioni dipendono dalle fasce configurate in **Tariffe per calendario**. Per cambiare un prezzo, cambi il prodotto che usa quella fascia. Prima di iniziare, assicurati di modificare il calendario, le strutture e le fasce giuste.

### Video esplicativo

{% embed url="https://youtu.be/Ra_LiCtxGUY" %}

> **Prima di iniziare:** il nuovo prezzo deve esistere come prodotto di tipo Service. Se non l'hai ancora creato, consulta:
>
> <a href="../../ventas/productos/como-crear-un-producto-tipo-servicio.md" class="button primary" data-icon="box">Come creare un prodotto di tipo Service</a>

> **Importante:** il cambio si applica da subito. Se vuoi che i prezzi nuovi inizino in una data precisa, consulta questo articolo:
>
> <a href="como-programar-precios-a-partir-de-una-fecha.md" class="button primary">Come programmare i prezzi a partire da una data</a>

Ecco i passaggi da seguire:

{% stepper %}
{% step %}
### Accesso a Tariffe per calendario

* Clicca sull'icona <i class="fa-gear" style="color:blue;">:gear:</i> nell'angolo in alto a destra ed entra in **Impostazioni**.
*   Clicca su **prenotazioni**.

    <div align="left"><figure><img src="../../../.gitbook/assets/image (56).png" alt=""><figcaption></figcaption></figure></div>
*   Clicca sul blocco **Tariffe per calendario**.<br>

    <figure><img src="../../../.gitbook/assets/image (74).png" alt=""><figcaption></figcaption></figure>
{% endstep %}

{% step %}
### Aprire il calendario dei prezzi

* Cerca il calendario dei prezzi che vuoi cambiare e clicca sul suo **Id**.
*   Vai al blocco **Tariffe**.

    <div align="left"><figure><img src="../../../.gitbook/assets/image (6).png" alt=""><figcaption></figcaption></figure></div>
* Vedrai l'elenco delle fasce con il loro prezzo:

<figure><img src="../../../.gitbook/assets/image.png" alt=""><figcaption></figcaption></figure>
{% endstep %}

{% step %}
### Opzione 1: cambiare il prodotto di una fascia

* Allarga la colonna **Prodotti** trascinandone il bordo verso destra.
*   Clicca nello spazio bianco indicato.<br>

    <figure><img src="../../../.gitbook/assets/image (2).png" alt=""><figcaption></figcaption></figure>
*   Clicca sulla **X** per togliere il prodotto attuale.<br>

    <div align="left"><figure><img src="../../../.gitbook/assets/image (3).png" alt=""><figcaption></figcaption></figure></div>
* Cerca il prodotto con il nuovo prezzo.  ![](<../../../.gitbook/assets/image (5).png>)
* Selezionalo e premi **Invio**. La fascia risulta aggiornata.
{% endstep %}

{% step %}
### Opzione 2: creare una nuova fascia

Puoi anche eliminare le fasce attuali e crearne di nuove.

* Clicca su :heavy\_plus\_sign:.
*   Si apre la finestra **Aggiungi ora**:<br>

    <figure><img src="../../../.gitbook/assets/image (1).png" alt=""><figcaption></figcaption></figure>

    * **Risorsa:** il campo o la risorsa specifica, se il prezzo è solo per uno.
    * **Gruppo di risorse:** il gruppo, se il prezzo è per più strutture dello stesso tipo.
    * **Inizio:** ora in cui inizia ad applicarsi il prezzo.
    * **FINE:** ora in cui smette di applicarsi.
    * **End is next day:** selezionala se la fascia termina il giorno dopo.
    * **Applica questo prezzo nelle sovrapposizioni:** selezionala se questo prezzo deve applicarsi quando due fasce coincidono.
    * **Prodotto:** il prodotto che stabilisce il prezzo delle prenotazioni in questa fascia.
* Clicca su **Salva**.
{% endstep %}

{% step %}
### Verificare le modifiche

Controlla nell'elenco dei prezzi che la fascia sia corretta. Verifica soprattutto:

* Che la risorsa o il gruppo di risorse sia quello giusto.
* Che l'ora di inizio e quella di fine siano corrette.
* Che il prodotto sia quello adatto e il suo prezzo sia quello che vuoi far pagare.
* Che l'opzione delle sovrapposizioni sia selezionata solo se serve.
{% endstep %}
{% endstepper %}
