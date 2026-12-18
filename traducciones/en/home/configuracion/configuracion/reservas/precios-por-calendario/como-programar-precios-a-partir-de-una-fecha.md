---
icon: calendar-clock
origen: 4eda9c196e02
---
# How to schedule prices from a date

You can set up new prices in advance so they start being charged automatically from a certain date. For example, if prices go up on 1 January, you set them up today and the current prices keep being charged until that day.

You do it by duplicating the current price calendar: the current one ends on the day of the change and the copy, with the new prices, starts that same day.

Follow these steps:

{% stepper %}
{% step %}
### Create the new prices

The first thing is to create the new prices. Each new price must be a **Service** product. To find out how to create one, see this article:

<a href="../../ventas/productos/como-crear-un-producto-tipo-servicio.md" class="button primary">How to create a Service product</a>

> **Important:** don't change the price of the products you already use. The change would apply straight away, not from the date you want.
{% endstep %}

{% step %}
### Go to Calendar prices

* Click the <i class="fa-gear" style="color:blue;">:gear:</i> icon in the top right corner and go to **Settings**.
*   Click **Bookings**.

    <div align="left"><figure><img src="../../../.gitbook/assets/image (56).png" alt=""><figcaption></figcaption></figure></div>
*   Click the **Calendar prices** block.<br>

    <figure><img src="../../../.gitbook/assets/image (74).png" alt=""><figcaption></figcaption></figure>
{% endstep %}

{% step %}
### Duplicate the current calendar

* In the list, tick the box of the price calendar that is going to change.
*   Click **Duplicate Calendar**, at the top left.

    <div align="left"><figure><img src="../../../.gitbook/assets/precios-calendario-duplicar.png" alt=""><figcaption></figcaption></figure></div>
* The copy appears at the end of the list, with the same name and **(Copy)** at the end. It brings everything from the original: the price time slots, the exceptions and the dates.
* Click the copy's **ID** to open it.
* In the copy, change these fields:
  * **Name:** one that shows the days and when it applies from, for example _Monday to Friday 2027_. That way it won't be mixed up with the previous one.
  * **Start:** the day of the change at 00:00. For example, if the new prices start on 1 January, enter 01/01/2027 00:00.
  * **End:** leave it empty if there's no planned end date.
  * **Priority:** keep the same as the previous calendar.
* Click **Save**.
{% endstep %}

{% step %}
### Change the copy's prices

You can do it in two ways. Choose the one you find easier.

**Option 1: change the product of each time slot**

* In the copy, go to the **Prices** tab.
* Widen the **Products** column by dragging its edge to the right.
*   In each time slot, click the blank space shown.<br>

    <figure><img src="../../../.gitbook/assets/image (2).png" alt=""><figcaption></figcaption></figure>
*   Click the **X** to remove the current product.<br>

    <div align="left"><figure><img src="../../../.gitbook/assets/image (3).png" alt=""><figcaption></figcaption></figure></div>
* Search for the product with the new price, select it and press **Enter**.
* Repeat for each time slot.

**Option 2: delete the copied time slots and create them again**

* In the copy, go to the **Prices** tab.
* Tick the box of the copied time slots. To tick them all at once, use the box in the header, next to **Id**.
* Click the bin.
*   The **Delete** window opens. Click **OK**.

    <div align="left"><figure><img src="../../../.gitbook/assets/precios-franjas-borrar.png" alt=""><figcaption></figcaption></figure></div>
* Create the time slots with the new prices. It works the same as in any price calendar: follow the **Add the price time slots** step in this article:

  <a href="como-poner-precios-al-horario.md" class="button primary">How to create a price calendar</a>
{% endstep %}

{% step %}
### Set an end date on the current calendar

* Go back to **Calendar prices** and click the **ID** of the **old** price calendar.
* In **End**, enter the same date and time as the copy's **Start**.

    <div align="left"><figure><img src="../../../.gitbook/assets/precios-calendario-fin.png" alt=""><figcaption></figcaption></figure></div>
* Click **Save**.

> **Important:** the old calendar charges until exactly that date and time. With **End** 01/01/2027 00:00, the last day with the old prices is 31 December.
{% endstep %}
{% endstepper %}

Until the date of the change, the usual prices keep being charged. From that day on, the new ones, without you having to do anything else.

If the prices of several calendars change (for example, weekdays and weekend), repeat the steps for each one.

> **Important:** bookings already made for after the change keep the old price.
>
> * Those made from the club's panel can be updated manually by opening the booking and clicking **Update price**.
> * Those made by players from the website or the app can't be updated.

## If something doesn't work

* **From the day of the change, bookings come out at €0:** check that the copy has all the time slots and that its **Start** matches the old calendar's **End**.
* **The old price is still being charged:** check the old calendar's **End** date and that the copy has the same priority.

To see each field of the price calendar in detail, see this article:

<a href="como-poner-precios-al-horario.md" class="button primary">How to create a price calendar</a>
