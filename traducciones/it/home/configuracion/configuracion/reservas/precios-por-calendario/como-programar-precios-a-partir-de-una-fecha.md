---
icon: calendar-clock
origen: 4eda9c196e02
---
# Come programmare i prezzi a partire da una data

Puoi lasciare pronti dei prezzi nuovi perché inizino ad applicarsi da soli a partire da una data. Per esempio, se il 1° gennaio i prezzi aumentano, li configuri oggi e fino a quel giorno si continuano ad applicare quelli attuali.

Si fa duplicando il calendario prezzi attuale: quello attuale termina il giorno del cambio e la copia, con i prezzi nuovi, inizia quello stesso giorno.

Ecco i passaggi da seguire:

{% stepper %}
{% step %}
### Creare i prezzi nuovi

La prima cosa è creare i prezzi nuovi. Ogni prezzo nuovo deve essere un prodotto di tipo **Service**. Per sapere come crearlo, consulta questo articolo:

<a href="../../ventas/productos/como-crear-un-producto-tipo-servicio.md" class="button primary">Come creare un prodotto di tipo Service</a>

> **Importante:** non cambiare il prezzo dei prodotti che usi già. Il cambio si applicherebbe da subito, non dalla data che vuoi.
{% endstep %}

{% step %}
### Accesso a Tariffe per calendario

* Clicca sull'icona <i class="fa-gear" style="color:blue;">:gear:</i> nell'angolo in alto a destra ed entra in **Impostazioni**.
*   Clicca su **prenotazioni**.

    <div align="left"><figure><img src="../../../.gitbook/assets/image (56).png" alt=""><figcaption></figcaption></figure></div>
*   Clicca sul blocco **Tariffe per calendario**.<br>

    <figure><img src="../../../.gitbook/assets/image (74).png" alt=""><figcaption></figcaption></figure>
{% endstep %}

{% step %}
### Duplicare il calendario attuale

* Nell'elenco, seleziona la casella del calendario prezzi che cambierà.
*   Clicca su **Duplica calendario**, in alto a sinistra.

    <div align="left"><figure><img src="../../../.gitbook/assets/precios-calendario-duplicar.png" alt=""><figcaption></figcaption></figure></div>
* La copia compare alla fine dell'elenco, con lo stesso nome e **(Copia)** alla fine. Porta tutto dall'originale: le fasce di prezzo, le eccezioni e le date.
* Clicca sull'**Id** della copia per aprirla.
* Nella copia, cambia questi campi:
  * **Nome:** uno che indichi i giorni e da quando vale, per esempio _Da lunedì a venerdì 2027_. Così non si confonde con il precedente.
  * **Inizio:** il giorno del cambio alle 00:00. Per esempio, se i prezzi nuovi iniziano il 1° gennaio, metti 01/01/2027 00:00.
  * **FINE:** lascialo vuoto se non è prevista una data di fine.
  * **Priorità:** lascia la stessa del calendario precedente.
* Clicca su **Salva**.
{% endstep %}

{% step %}
### Cambiare i prezzi della copia

Puoi farlo in due modi. Scegli quello che ti è più comodo.

**Opzione 1: cambiare il prodotto di ogni fascia**

* Nella copia, vai alla scheda **Tariffe**.
* Allarga la colonna **Prodotti** trascinandone il bordo verso destra.
*   In ogni fascia, clicca nello spazio bianco indicato.<br>

    <figure><img src="../../../.gitbook/assets/image (2).png" alt=""><figcaption></figcaption></figure>
*   Clicca sulla **X** per togliere il prodotto attuale.<br>

    <div align="left"><figure><img src="../../../.gitbook/assets/image (3).png" alt=""><figcaption></figcaption></figure></div>
* Cerca il prodotto con il prezzo nuovo, selezionalo e premi **Invio**.
* Ripeti per ogni fascia.

**Opzione 2: eliminare le fasce copiate e crearle di nuovo**

* Nella copia, vai alla scheda **Tariffe**.
* Seleziona la casella delle fasce copiate. Per selezionarle tutte insieme, usa la casella dell'intestazione, accanto a **Id**.
* Clicca sul cestino.
*   Si apre la finestra **Elimina**. Clicca su **OK**.

    <div align="left"><figure><img src="../../../.gitbook/assets/precios-franjas-borrar.png" alt=""><figcaption></figcaption></figure></div>
* Crea le fasce con i prezzi nuovi. Si fa come in qualsiasi calendario prezzi: segui il passaggio **Aggiungere le fasce di prezzo** di questo articolo:

  <a href="como-poner-precios-al-horario.md" class="button primary">Come creare un calendario prezzi</a>
{% endstep %}

{% step %}
### Mettere la data di fine al calendario attuale

* Torna a **Tariffe per calendario** e clicca sull'**Id** del calendario prezzi **vecchio**.
* In **FINE**, metti la stessa data e ora dell'**Inizio** della copia.

    <div align="left"><figure><img src="../../../.gitbook/assets/precios-calendario-fin.png" alt=""><figcaption></figcaption></figure></div>
* Clicca su **Salva**.

> **Importante:** il calendario vecchio si applica fino esattamente a quella data e ora. Con **FINE** 01/01/2027 00:00, l'ultimo giorno con i prezzi vecchi è il 31 dicembre.
{% endstep %}
{% endstepper %}

Fino alla data del cambio si continueranno ad applicare i prezzi di sempre. Da quel giorno, quelli nuovi, senza che tu debba fare altro.

Se cambiano i prezzi di più calendari (per esempio, giorni feriali e fine settimana), ripeti i passaggi per ciascuno.

> **Importante:** le prenotazioni già fatte per dopo il cambio restano con il prezzo vecchio.
>
> * Quelle fatte dal pannello del club puoi aggiornarle a mano, aprendo la prenotazione e premendo **Aggiorna prezzo**.
> * Quelle fatte dai giocatori dal sito web o dall'app non si possono aggiornare.

## Se qualcosa non funziona

* **Dal giorno del cambio le prenotazioni risultano a 0 €:** controlla che la copia abbia tutte le fasce e che il suo **Inizio** coincida con la **FINE** del calendario vecchio.
* **Si continua ad applicare il prezzo vecchio:** controlla la data di **FINE** del calendario vecchio e che la copia abbia la stessa priorità.

Per vedere in dettaglio ogni campo del calendario prezzi, consulta questo articolo:

<a href="como-poner-precios-al-horario.md" class="button primary">Come creare un calendario prezzi</a>
