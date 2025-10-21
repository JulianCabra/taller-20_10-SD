# Solución Taller: Trabajo en clase RabbitMQ


## Autores:

Cristian Javier Gómez Pérez , Código: 202310427

Edwar Julian Cabra Coy , Código: 202312577 

## Evidencias:

1. A continuacion se muestra la distribucion equilibrada de tareas entre workers, donde cada worker recibe una tarea conforme va termina la anteriormente asignada, sin sobrecargar de trabajo a un worker que tarda en una tarea, adicionalmente se muestran los logs del producer, donde muestra el envio de cada tarea.

![Evidencia 1](Evidencias/Imagen1.png)

2. Luego, se muestra la asginacion de tareas similar al anterior punto, pero cuando el worker 1 recibe la tarea 13 se mata el contenedor, por ultimo, en la ultima imagen se muestran los logs del worker 2, donde al final se ve que recibe la tarea 13, la cual es la que el worker 1 no pudo completar y se reasigno sin perdida de esta tarea (para este punto se aumento la complejidad de las tareas para poder notar el cambio de manera mas facil).

![Evidencia 2](Evidencias/Imagen2.png)

![Evidencia 3](Evidencias/Imagen3.png)

## Explicaion flujo del sistema:

- El sistema contiene a  un productor (producer) que genera tareas y las publica en una cola de RabbitMQ, cada tarea contiene un identificador y un valor de complejidad que representa el tiempo de procesamiento, los workers van a la cola y procesan las tareas una a una, enviando una confirmación (ack) a RabbitMQ una vez que completan su procesamiento, si un worker falla antes de confirmar una tarea RabbitMQ la vuelve a poner en la cola, permitiendo que otro worker la procese, garantizando así que ninguna tarea se pierda, incluso en caso de fallos en los workers. También se tiene en cuenta que en la cola de RabbitMQ la configuramos como durable, lo que permite que la información de la cola  no se pierda, además se utiliza basic_qos para que los worker solo reciban una tarea a la vez.