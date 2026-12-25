# Comportamiento antagonista

**17 de diciembre de 2026 · Borrador**

Hay un comportamiento que me interesa analizar en los juegos de mesa competitivos. Supongamos que, en determinado momento de una partida, un jugador tiene la posibilidad de hacer una jugada que perjudica a otro jugador, pero que también lo perjudica a él. ¿En qué circunstancias estaría dispuesto a hacerla?

Habría que distinguir, en primer lugar, dos situaciones. Si al perjudicar a otro jugador mejoro mi posición relativa y, en consecuencia, mis posibilidades de ganar la partida, la decisión puede perfectamente explicarse por mi interés en ganar. Lo que quisiera estudiar es el otro caso: aquel en el cual estoy dispuesto a sacrificar parte de mis propias posibilidades de ganar con tal de que otro pierda. La hipótesis es que el perjuicio ajeno podría tener valor por sí mismo para quien toma la decisión.

## Un modelo sencillo

Supongamos dos jugadores i y j, cuyos resultados en el juego están dados por xᵢ y xⱼ. Podríamos plantear que la función de utilidad del primero es:

<div class="equation" aria-label="U sub i igual a x sub i menos alfa sub i j por x sub j">U<sub>i</sub> = x<sub>i</sub> − α<sub>ij</sub> x<sub>j</sub></div>

donde αᵢⱼ es un parámetro que da cuenta del peso que el jugador i atribuye al resultado del jugador j. Si una acción implica para i un costo c y para j un perjuicio h (ambas magnitudes positivas, y en ausencia de otras consecuencias), entonces:

<div class="equation" aria-label="Delta U sub i igual a menos c más alfa sub i j por h">ΔU<sub>i</sub> = −c + α<sub>ij</sub> h</div>

La utilidad de i aumentaría al realizar la acción cuando:

<div class="equation" aria-label="Alfa sub i j mayor que c dividido por h">α<sub>ij</sub> &gt; c / h</div>

Todavía no sé si tiene sentido pensar en α como un parámetro más o menos estable de cada individuo. Es probable que dependa de quién sea j, de lo que haya sucedido previamente en la partida y de cómo se interprete la situación. Tampoco podríamos determinarlo a partir de una única decisión, ya que habría que descartar, entre otras cosas, la expectativa de futuras ventajas, un interés por compensar una desigualdad o el deseo de sancionar una acción anterior.

Una de las razones por las que me interesa esta cuestión es que me pregunto si existe algún vínculo con otras situaciones, por ejemplo con determinadas decisiones electorales. ¿Podría alguien estar dispuesto a votar a un candidato aun creyendo que sus políticas lo van a perjudicar, en la medida en que espera que perjudiquen también a un grupo de personas al que se opone? Lo planteo como una pregunta, no como una explicación de ese tipo de voto.

Sería interesante diseñar un experimento que nos permitiera distinguir algunas de las motivaciones posibles y ver qué sucede al variar independientemente el costo propio y el perjuicio ajeno. El modelo propuesto es apenas un punto de partida.

[Los juegos como laboratorios sociales](laboratorios-sociales.html)
